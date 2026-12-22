#!/usr/bin/env python3
"""Validate a ZTE theme against spec/theme_file_manifest.json."""
from __future__ import annotations
import argparse, json, pathlib, stat, sys, tempfile, zipfile
from typing import Any
from PIL import Image

DEFAULT_MANIFEST = pathlib.Path(__file__).resolve().parents[1] / "spec" / "theme_file_manifest.json"

def load_manifest(path: pathlib.Path) -> dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise ValueError(f"Cannot load theme manifest {path}: {exc}") from exc
    if not isinstance(data, dict) or data.get("manifest_version") != 1:
        raise ValueError("Unsupported or invalid theme_file_manifest.json")
    for key in ("package_layout", "images", "icons"):
        if key not in data:
            raise ValueError(f"Manifest missing section: {key}")
    return data

def expand_groups(value: Any) -> list[dict[str, Any]]:
    groups = value.get("groups", []) if isinstance(value, dict) else value if isinstance(value, list) else []
    out = []
    for group in groups:
        if not isinstance(group, dict):
            continue
        if "files" not in group:
            if isinstance(group.get("path"), str):
                out.append(group)
            continue
        base = {k:v for k,v in group.items() if k != "files"}
        out.extend({"path": name, **base} for name in group.get("files", []))
    return out

def asset_items(manifest: dict[str, Any]) -> list[dict[str, Any]]:
    images = manifest["images"]
    items = expand_groups(images.get("backgrounds", [])) + expand_groups(images.get("bubbles", []))
    if images.get("launch"):
        items.append(images["launch"])
    items += expand_groups(manifest.get("icons", []))
    cover = manifest.get("root_assets", {}).get("cover")
    if cover:
        items.append(cover)
    return items

def expected_paths(manifest: dict[str, Any]) -> set[str]:
    result = set(manifest["package_layout"].get("root_files", []))
    result.update(x["path"] for x in asset_items(manifest))
    return result

def check_png(path: pathlib.Path, spec: dict[str, Any], errors: list[str]) -> None:
    try:
        with Image.open(path) as im:
            im.verify()
        with Image.open(path) as im:
            actual = {"width":im.width,"height":im.height,"mode":im.mode,"format":im.format}
        for key in ("width","height","mode","format"):
            if spec.get(key) is not None and actual[key] != spec[key]:
                errors.append(f"{spec['path']}: {key} expected {spec[key]}, got {actual[key]}")
    except Exception as exc:
        errors.append(f"Unreadable PNG {spec['path']}: {exc}")

def validate_folder(root: pathlib.Path, manifest: dict[str, Any]):
    errors = []
    if not root.is_dir():
        return [f"Not a theme folder: {root}"], {"icons":0,"icon_expected":0,"images":0,"images_expected":0}
    expected = expected_paths(manifest)
    actual = set()
    for p in root.rglob("*"):
        if p.is_symlink():
            errors.append(f"Symlink is not allowed: {p.relative_to(root).as_posix()}")
        elif p.is_file():
            rel = p.relative_to(root).as_posix()
            actual.add(rel)
            if "__MACOSX" in p.relative_to(root).parts or p.name in (".DS_Store","Thumbs.db"):
                errors.append(f"Forbidden metadata file: {rel}")
    missing, extra = sorted(expected-actual), sorted(actual-expected)
    if missing: errors.append("Missing files from manifest: " + ", ".join(missing))
    if extra: errors.append("Unexpected files not listed in manifest: " + ", ".join(extra))

    config = {}
    for name in ("config.json","colors.json"):
        p = root/name
        if not p.is_file(): continue
        try:
            obj = json.loads(p.read_text(encoding="utf-8"))
            if not isinstance(obj,dict):
                errors.append(f"{name} must contain a JSON object")
            elif name == "config.json":
                config = obj
            else:
                for group in ("global","navbar","tabbar","bubble"):
                    if group not in obj: errors.append(f"colors.json missing group: {group}")
        except Exception as exc:
            errors.append(f"Invalid {name}: {exc}")
    for key in ("themeId","name","name_zh","name_vi","author","version","appearance","bubble","pageBackgrounds","particle"):
        if key not in config: errors.append(f"config.json missing required key: {key}")
    if config and config.get("appearance") not in ("auto","light","dark"):
        errors.append("config.json appearance must be auto/light/dark")
    particle = config.get("particle",{})
    if isinstance(particle,dict) and particle.get("type") not in ("snow","confetti","none"):
        errors.append("config.json particle.type must be snow/confetti/none")

    for spec in asset_items(manifest):
        p = root/pathlib.PurePosixPath(spec["path"])
        if p.is_file(): check_png(p,spec,errors)

    images = manifest["images"]
    image_specs = expand_groups(images.get("backgrounds",[])) + expand_groups(images.get("bubbles",[]))
    if images.get("launch"): image_specs.append(images["launch"])
    icon_specs = expand_groups(manifest.get("icons",[]))
    stats = {
        "icons":sum(1 for x in icon_specs if (root/pathlib.PurePosixPath(x["path"])).is_file()),
        "icon_expected":len(icon_specs),
        "images":sum(1 for x in image_specs if (root/pathlib.PurePosixPath(x["path"])).is_file()),
        "images_expected":len(image_specs),
    }
    return errors,stats

def safe_zip_member(info: zipfile.ZipInfo):
    name = info.filename
    p = pathlib.PurePosixPath(name)
    if not name or p.is_absolute() or ".." in p.parts:
        return f"Unsafe path: {name!r}"
    if "\\" in name or ":" in name:
        return f"Unsafe path separator or drive prefix: {name!r}"
    if name.startswith("__MACOSX/") or name == "__MACOSX" or name.endswith("/.DS_Store") or name == ".DS_Store":
        return f"Forbidden Mac metadata: {name}"
    if stat.S_ISLNK((info.external_attr >> 16) & 0xFFFF):
        return f"Symlink is not allowed in ZIP: {name}"
    return None

def validate_source(source: pathlib.Path, manifest: dict[str, Any]):
    if source.is_dir(): return validate_folder(source,manifest)
    if not source.is_file() or source.suffix.lower() != ".zip":
        return ["Source must be a theme folder or .zip archive"], {"icons":0,"icon_expected":0,"images":0,"images_expected":0}
    errors, stats = [], {"icons":0,"icon_expected":0,"images":0,"images_expected":0}
    try:
        with zipfile.ZipFile(source) as archive:
            infos = archive.infolist()
            seen = set()
            for info in infos:
                issue = safe_zip_member(info)
                if issue: errors.append(issue)
                if not info.is_dir():
                    if info.filename in seen: errors.append(f"Duplicate ZIP entry: {info.filename}")
                    seen.add(info.filename)
            expected = expected_paths(manifest)
            missing, extra = sorted(expected-seen), sorted(seen-expected)
            if missing: errors.append("ZIP missing manifest files: " + ", ".join(missing))
            if extra: errors.append("ZIP contains files not listed in manifest: " + ", ".join(extra))
            allowed = set(manifest["package_layout"].get("allowed_asset_directories",["images","icon"]))
            for info in infos:
                if info.is_dir() and info.filename.rstrip("/") not in allowed:
                    errors.append(f"Unexpected ZIP directory: {info.filename}")
            with tempfile.TemporaryDirectory(prefix="zte-validate-") as td:
                if not any(safe_zip_member(info) for info in infos):
                    archive.extractall(td)
                    e,stats = validate_folder(pathlib.Path(td),manifest)
                    errors.extend(e)
    except zipfile.BadZipFile as exc:
        errors.append(f"Invalid ZIP archive: {exc}")
    except Exception as exc:
        errors.append(f"Could not inspect ZIP: {exc}")
    return errors,stats

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=pathlib.Path,help="Theme folder or ZIP archive")
    parser.add_argument("--manifest",type=pathlib.Path,default=DEFAULT_MANIFEST)
    args=parser.parse_args()
    try: manifest=load_manifest(args.manifest)
    except ValueError as exc: parser.error(str(exc))
    errors,stats=validate_source(args.source,manifest)
    print(f"Source: {args.source}")
    print(f"Manifest: {args.manifest}")
    print(f"Images: {stats['images']}/{stats['images_expected']} (backgrounds 12, bubbles 8, launch 1)")
    print(f"Icon filenames: {stats['icons']}/{stats['icon_expected']} exact manifest entries present")
    print("Note: icon filename conformance is not the same as Zalo internal alias-map coverage.")
    for err in errors: print("ERROR:",err)
    print("RESULT:", "FAIL" if errors else "PASS")
    raise SystemExit(1 if errors else 0)

if __name__ == "__main__":
    main()
