#!/usr/bin/env python3
"""Validate a ZolaRK Global Theme Engine folder or ZIP archive.

Default mode supports lightweight/partial themes (checks flat root, JSON validity,
image integrity, bubble luminance guards, and prints coverage without blocking).
Pass --strict to enforce 100% coverage of all 153 core manifest entries.
"""
from __future__ import annotations

import argparse
import json
import math
import pathlib
import stat
import sys
import tempfile
import zipfile
from typing import Any

from PIL import Image

DEFAULT_MANIFEST = pathlib.Path(__file__).resolve().parents[1] / "spec" / "theme_file_manifest.json"
DEFAULT_MAX_UNCOMPRESSED = 64 * 1024 * 1024  # 64 MB engine unzip limit
FORBIDDEN_META_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
SUPPORTED_IMG_EXTS = {".png", ".jpg", ".jpeg", ".pdf"}


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconf = getattr(stream, "reconfigure", None)
        if callable(reconf):
            try:
                reconf(encoding="utf-8", errors="replace")
            except Exception:
                pass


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


def _expand_groups(value: Any) -> list[dict[str, Any]]:
    groups = value.get("groups", []) if isinstance(value, dict) else value if isinstance(value, list) else []
    out: list[dict[str, Any]] = []
    for group in groups:
        if not isinstance(group, dict):
            continue
        if "files" not in group:
            if isinstance(group.get("path"), str):
                out.append(group)
            continue
        base = {k: v for k, v in group.items() if k != "files"}
        out.extend({"path": name, **base} for name in group.get("files", []))
    return out


def _slot_key(rel_path: str) -> str:
    """Normalize 'images/chat_bg@3x.jpg' -> 'images/chat_bg@3x' so PNG/JPG match the same slot."""
    p = pathlib.PurePosixPath(rel_path)
    return p.with_suffix("").as_posix()


def _build_spec_index(manifest: dict[str, Any]) -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    """Return (core_specs_by_slot, optional_specs_by_slot)."""
    core: dict[str, dict[str, Any]] = {}
    optional: dict[str, dict[str, Any]] = {}

    images = manifest["images"]
    for item in _expand_groups(images.get("backgrounds", [])):
        core[_slot_key(item["path"])] = {**item, "_kind": "background"}
    if images.get("launch"):
        item = images["launch"]
        core[_slot_key(item["path"])] = {**item, "_kind": "launch"}
    for item in _expand_groups(images.get("bubbles", [])):
        core[_slot_key(item["path"])] = {**item, "_kind": "bubble"}
    for item in _expand_groups(manifest.get("icons", [])):
        core[_slot_key(item["path"])] = {**item, "_kind": "icon"}
    cover = manifest.get("root_assets", {}).get("cover")
    if cover:
        core[_slot_key(cover["path"])] = {**cover, "_kind": "cover"}

    for item in _expand_groups(images.get("optional_backgrounds", [])):
        optional[_slot_key(item["path"])] = {**item, "_kind": "background_optional"}
    for item in manifest.get("icons", {}).get("optional_files", []):
        if isinstance(item, dict) and isinstance(item.get("path"), str):
            optional[_slot_key(item["path"])] = {**item, "_kind": "icon_optional"}

    return core, optional


def compute_bubble_center_luminance(image: Image.Image) -> float:
    """Match ZTEPackStore.m ZTEComputeBubbleCenterLuminance (center 40% x 40%)."""
    im = image.convert("RGBA")
    w, h = im.size
    if w < 4 or h < 4:
        return -1.0
    x0 = int(math.floor(w * 0.30))
    y0 = int(math.floor(h * 0.30))
    cw = max(2, int(math.floor(w * 0.40)))
    ch = max(2, int(math.floor(h * 0.40)))
    sub = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((8, 8), Image.BILINEAR)
    total = 0.0
    count = 0
    for r, g, b, a in sub.getdata():
        if a < 128:
            continue
        total += (0.299 * r + 0.587 * g + 0.114 * b) / 255.0
        count += 1
    return (total / count) if count > 0 else -1.0


def _check_image_file(
    path: pathlib.Path,
    rel: str,
    spec: dict[str, Any] | None,
    strict: bool,
    errors: list[str],
    warnings: list[str],
) -> None:
    ext = path.suffix.lower()
    if ext == ".pdf":
        # PDF icons are supported by engine; verify non-empty header.
        try:
            head = path.read_bytes()[:5]
            if head != b"%PDF-":
                errors.append(f"Invalid PDF header: {rel}")
        except Exception as exc:
            errors.append(f"Unreadable PDF {rel}: {exc}")
        return

    try:
        with Image.open(path) as im:
            im.verify()
        with Image.open(path) as im:
            w, h = im.size
            mode = im.mode
            fmt = (im.format or "").upper()
            if w <= 0 or h <= 0:
                errors.append(f"Empty image dimensions: {rel}")
                return

            if not spec:
                return

            kind = spec.get("_kind", "")
            allowed_formats = [f.upper() for f in spec.get("allowed_formats", [])]
            if not allowed_formats and spec.get("format"):
                allowed_formats = [str(spec["format"]).upper()]
            if allowed_formats and fmt not in allowed_formats:
                errors.append(f"{rel}: format expected {'/'.join(allowed_formats)}, got {fmt}")

            allowed_modes = spec.get("allowed_modes", [])
            if not allowed_modes and spec.get("mode"):
                allowed_modes = [str(spec["mode"])]
            if allowed_modes and mode not in allowed_modes:
                if kind in ("bubble", "icon", "icon_optional"):
                    errors.append(f"{rel}: mode expected {'/'.join(allowed_modes)}, got {mode}")
                else:
                    warnings.append(f"{rel}: mode {mode} (recommended {'/'.join(allowed_modes)})")

            if kind == "bubble":
                min_w = spec.get("min_width", 96)
                min_h = spec.get("min_height", 72)
                max_w = spec.get("max_width", 480)
                max_h = spec.get("max_height", 360)
                if not (min_w <= w <= max_w and min_h <= h <= max_h):
                    errors.append(f"{rel}: bubble size {w}x{h} outside {min_w}x{min_h}..{max_w}x{max_h}")
                # Check ZTEPackStore.m bubble center luminance contrast guards
                lum = compute_bubble_center_luminance(im)
                stem = pathlib.PurePosixPath(rel).stem.lower()
                if lum >= 0.0:
                    if "bubble_other" in stem and "_dark" not in stem and lum < 0.45:
                        errors.append(f"{rel}: Light receiver bubble center luminance {lum:.2f} < 0.45 (engine will reject)")
                    elif "bubble_other" in stem and "_dark" in stem and lum >= 0.58:
                        errors.append(f"{rel}: Dark receiver bubble center luminance {lum:.2f} >= 0.58 (engine will reject)")
                    elif "bubble_me" in stem and "_dark" in stem and lum >= 0.68:
                        errors.append(f"{rel}: Dark sender bubble center luminance {lum:.2f} >= 0.68 (engine will reject)")
            else:
                exp_w = spec.get("width")
                exp_h = spec.get("height")
                if exp_w is not None and exp_h is not None and (w != exp_w or h != exp_h):
                    if strict and kind in ("background", "launch", "cover"):
                        errors.append(f"{rel}: dimensions expected {exp_w}x{exp_h}, got {w}x{h}")
                    elif kind in ("icon", "icon_optional"):
                        # Allow reasonable @3x square icons (e.g. 48..192px) while flagging huge/tiny mismatches
                        if w != h or w < 36 or w > 256:
                            errors.append(f"{rel}: icon size {w}x{h} invalid (expected square 36..256 px, ref {exp_w}x{exp_h})")
                        elif strict and (w < int(exp_w * 0.75) or w > int(exp_w * 1.6)):
                            warnings.append(f"{rel}: icon size {w}x{h} differs from reference {exp_w}x{exp_h}")
                    else:
                        warnings.append(f"{rel}: dimensions {w}x{h} (recommended {exp_w}x{exp_h})")
    except Exception as exc:
        errors.append(f"Unreadable image {rel}: {exc}")


def validate_folder(
    root: pathlib.Path,
    manifest: dict[str, Any],
    strict: bool = False,
) -> tuple[list[str], list[str], dict[str, int]]:
    errors: list[str] = []
    warnings: list[str] = []
    empty_stats = {
        "icons": 0, "icon_expected": 0, "icons_optional": 0,
        "images": 0, "images_expected": 0, "images_optional": 0,
        "total_bytes": 0,
    }
    if not root.is_dir():
        return [f"Not a theme folder: {root}"], warnings, empty_stats

    core_specs, optional_specs = _build_spec_index(manifest)
    all_specs = {**core_specs, **optional_specs}
    allowed_dirs = set(manifest["package_layout"].get("allowed_asset_directories", ["images", "icon"]))
    max_bytes = int(manifest["package_layout"].get("max_uncompressed_bytes", DEFAULT_MAX_UNCOMPRESSED))

    actual_files: list[str] = []
    total_bytes = 0
    for p in sorted(root.rglob("*")):
        rel_parts = p.relative_to(root).parts
        rel = p.relative_to(root).as_posix()
        if p.is_symlink():
            errors.append(f"Symlink is not allowed: {rel}")
            continue
        if p.is_file():
            if "__MACOSX" in rel_parts or p.name in FORBIDDEN_META_NAMES:
                errors.append(f"Forbidden OS metadata file: {rel}")
                continue
            actual_files.append(rel)
            total_bytes += p.stat().st_size

    if total_bytes >= max_bytes:
        errors.append(
            f"Uncompressed size {total_bytes / (1024 * 1024):.2f} MB exceeds 64 MB engine limit"
        )

    # Detect nested wrapper directory mistake (e.g. MyTheme/config.json instead of config.json at root)
    top_entries = {pathlib.PurePosixPath(f).parts[0] for f in actual_files}
    if "config.json" not in actual_files:
        nested_cfg = [f for f in actual_files if f.endswith("/config.json")]
        if nested_cfg:
            errors.append(
                f"Nested root directory detected ({nested_cfg[0]!r}); "
                "place config.json, colors.json, images/, and icon/ directly at the root"
            )
        else:
            errors.append("Missing required root file: config.json")

    # Validate directory placement and detect unknown paths
    seen_slots: dict[str, str] = {}
    for rel in actual_files:
        parts = pathlib.PurePosixPath(rel).parts
        if len(parts) > 2:
            errors.append(f"Deeply nested file is not allowed: {rel}")
            continue
        if len(parts) == 2 and parts[0] not in allowed_dirs:
            errors.append(f"Unexpected asset directory '{parts[0]}/' in: {rel}")
            continue
        if len(parts) == 2:
            ext = pathlib.PurePosixPath(rel).suffix.lower()
            if ext not in SUPPORTED_IMG_EXTS:
                errors.append(f"Unsupported asset extension in {rel} (allowed: png, jpg, jpeg, pdf)")
                continue
            stem_low = pathlib.PurePosixPath(rel).stem.lower()
            if stem_low.startswith(("tabbar_bg", "navbar_bg")):
                warnings.append(f"{rel}: avoid overriding tabbar_bg/navbar_bg to preserve Liquid Glass")
            slot = _slot_key(rel)
            if slot in seen_slots:
                errors.append(f"Duplicate asset slot with different extensions: {seen_slots[slot]} vs {rel}")
            seen_slots[slot] = rel
            if strict and slot not in all_specs:
                errors.append(f"Unexpected asset not in manifest (--strict): {rel}")
        else:
            if rel in ("config.json", "colors.json"):
                continue
            slot = _slot_key(rel)
            if slot == "cover":
                seen_slots[slot] = rel
            elif strict:
                errors.append(f"Unexpected root file (--strict): {rel}")
            else:
                warnings.append(f"Extra root file ignored by engine: {rel}")

    # Validate config.json & colors.json
    config: dict[str, Any] = {}
    cfg_path = root / "config.json"
    if cfg_path.is_file():
        try:
            obj = json.loads(cfg_path.read_text(encoding="utf-8"))
            if not isinstance(obj, dict):
                errors.append("config.json must contain a JSON object")
            else:
                config = obj
        except Exception as exc:
            errors.append(f"Invalid config.json: {exc}")

    if config:
        basic_keys = ("themeId", "name")
        strict_keys = (
            "themeId", "name", "name_zh", "name_vi", "author", "version",
            "appearance", "bubble", "pageBackgrounds", "particle",
        )
        for key in (strict_keys if strict else basic_keys):
            if key not in config:
                errors.append(f"config.json missing required key: {key}")
        if "appearance" in config and config.get("appearance") not in ("auto", "light", "dark"):
            errors.append("config.json appearance must be 'auto', 'light', or 'dark'")
        particle = config.get("particle")
        allowed_particles = set(manifest.get("particle_types", ["none", "snow", "confetti"]))
        if isinstance(particle, dict):
            ptype = particle.get("type", "none")
            if ptype not in allowed_particles:
                errors.append(f"config.json particle.type must be one of {sorted(allowed_particles)}, got {ptype!r}")
        elif isinstance(particle, str) and particle not in allowed_particles:
            errors.append(f"config.json particle must be one of {sorted(allowed_particles)}, got {particle!r}")

    colors_path = root / "colors.json"
    if colors_path.is_file():
        try:
            cobj = json.loads(colors_path.read_text(encoding="utf-8"))
            if not isinstance(cobj, dict):
                errors.append("colors.json must contain a JSON object")
            elif strict:
                for group in ("global", "navbar", "tabbar", "bubble"):
                    if group not in cobj:
                        errors.append(f"colors.json missing group (--strict): {group}")
        except Exception as exc:
            errors.append(f"Invalid colors.json: {exc}")
    elif strict:
        errors.append("Missing required root file (--strict): colors.json")

    if strict and "cover" not in seen_slots:
        errors.append("Missing required root file (--strict): cover.png")

    # Validate every image file present on disk
    for slot, rel in sorted(seen_slots.items()):
        _check_image_file(root / pathlib.PurePosixPath(rel), rel, all_specs.get(slot), strict, errors, warnings)

    # Compute coverage stats
    core_icon_slots = [k for k, v in core_specs.items() if v["_kind"] == "icon"]
    opt_icon_slots = [k for k, v in optional_specs.items() if v["_kind"] == "icon_optional"]
    core_img_slots = [k for k, v in core_specs.items() if v["_kind"] in ("background", "launch", "bubble")]
    opt_img_slots = [k for k, v in optional_specs.items() if v["_kind"] == "background_optional"]

    if strict:
        missing_core = sorted(k for k in core_specs if k != "cover" and k not in seen_slots)
        if missing_core:
            preview = ", ".join(missing_core[:12])
            tail = f" ... (+{len(missing_core) - 12} more)" if len(missing_core) > 12 else ""
            errors.append(f"Missing {len(missing_core)} required manifest assets (--strict): {preview}{tail}")

    stats = {
        "icons": sum(1 for k in core_icon_slots if k in seen_slots),
        "icon_expected": len(core_icon_slots),
        "icons_optional": sum(1 for k in opt_icon_slots if k in seen_slots),
        "images": sum(1 for k in core_img_slots if k in seen_slots),
        "images_expected": len(core_img_slots),
        "images_optional": sum(1 for k in opt_img_slots if k in seen_slots),
        "total_bytes": total_bytes,
    }
    return errors, warnings, stats


def safe_zip_member(info: zipfile.ZipInfo) -> str | None:
    name = info.filename
    p = pathlib.PurePosixPath(name)
    if not name or p.is_absolute() or ".." in p.parts:
        return f"Unsafe ZIP path: {name!r}"
    if "\\" in name or ":" in name:
        return f"Unsafe path separator or drive prefix in ZIP: {name!r}"
    parts = p.parts
    if "__MACOSX" in parts or (parts and parts[-1] in FORBIDDEN_META_NAMES):
        return f"Forbidden OS metadata in ZIP: {name}"
    if stat.S_ISLNK((info.external_attr >> 16) & 0xFFFF):
        return f"Symlink is not allowed in ZIP: {name}"
    return None


def validate_source(
    source: pathlib.Path,
    manifest: dict[str, Any],
    strict: bool = False,
) -> tuple[list[str], list[str], dict[str, int]]:
    if source.is_dir():
        return validate_folder(source, manifest, strict=strict)
    empty_stats = {
        "icons": 0, "icon_expected": 0, "icons_optional": 0,
        "images": 0, "images_expected": 0, "images_optional": 0,
        "total_bytes": 0,
    }
    if not source.is_file() or source.suffix.lower() not in (".zip", ".ztheme"):
        return ["Source must be a theme folder or .zip/.ztheme archive"], [], empty_stats

    errors: list[str] = []
    warnings: list[str] = []
    stats = empty_stats
    max_bytes = int(manifest["package_layout"].get("max_uncompressed_bytes", DEFAULT_MAX_UNCOMPRESSED))
    allowed_dirs = set(manifest["package_layout"].get("allowed_asset_directories", ["images", "icon"]))

    try:
        with zipfile.ZipFile(source) as archive:
            infos = archive.infolist()
            seen: set[str] = set()
            total_uncomp = 0
            unsafe = False
            for info in infos:
                issue = safe_zip_member(info)
                if issue:
                    errors.append(issue)
                    unsafe = True
                if not info.is_dir():
                    total_uncomp += info.file_size
                    if info.filename in seen:
                        errors.append(f"Duplicate ZIP entry: {info.filename}")
                    seen.add(info.filename)
                else:
                    dname = info.filename.rstrip("/")
                    if dname and dname not in allowed_dirs:
                        errors.append(f"Unexpected ZIP directory: {info.filename}")

            if total_uncomp >= max_bytes:
                errors.append(
                    f"ZIP uncompressed size {total_uncomp / (1024 * 1024):.2f} MB exceeds 64 MB engine limit"
                )

            if not unsafe and total_uncomp < max_bytes:
                with tempfile.TemporaryDirectory(prefix="zte-validate-") as td:
                    archive.extractall(td)
                    e_sub, w_sub, stats = validate_folder(pathlib.Path(td), manifest, strict=strict)
                    errors.extend(e_sub)
                    warnings.extend(w_sub)
    except zipfile.BadZipFile as exc:
        errors.append(f"Invalid ZIP archive: {exc}")
    except Exception as exc:
        errors.append(f"Could not inspect ZIP: {exc}")

    return errors, warnings, stats


def main() -> None:
    _configure_stdio()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=pathlib.Path, help="Theme folder or .zip/.ztheme archive")
    parser.add_argument("--manifest", type=pathlib.Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Enforce 100% coverage of all 153 core manifest files (for full themes and AI workflows)",
    )
    args = parser.parse_args()

    try:
        manifest = load_manifest(args.manifest)
    except ValueError as exc:
        parser.error(str(exc))

    errors, warnings, stats = validate_source(args.source, manifest, strict=args.strict)
    mode_label = "strict (100% full coverage)" if args.strict else "default (lightweight-compatible)"
    size_mb = stats["total_bytes"] / (1024 * 1024)

    print(f"Source  : {args.source}")
    print(f"Mode    : {mode_label}")
    print(f"Size    : {size_mb:.2f} MB uncompressed (limit 64.00 MB)")
    print(
        f"Images  : {stats['images']}/{stats['images_expected']} core"
        + (f" (+{stats['images_optional']} optional)" if stats["images_optional"] else "")
    )
    print(
        f"Icons   : {stats['icons']}/{stats['icon_expected']} core"
        + (f" (+{stats['icons_optional']} optional)" if stats["icons_optional"] else "")
    )
    for warn in warnings:
        print("WARN :", warn)
    for err in errors:
        print("ERROR:", err)
    print("RESULT  :", "FAIL" if errors else "PASS")
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
