#!/usr/bin/env python3
"""Validate a theme folder or ZIP. Schema-specific checks are configurable."""
from __future__ import annotations
import argparse, json, sys, zipfile
from pathlib import Path, PurePosixPath
from PIL import Image

DEFAULT_BACKGROUNDS = [
    "home_bg.png", "home_bg_dark.png",
    "contacts_bg.png", "contacts_bg_dark.png",
    "discover_bg.png", "discover_bg_dark.png",
    "timeline_bg.png", "timeline_bg_dark.png",
    "me_bg.png", "me_bg_dark.png",
    "chat_bg.png", "chat_bg_dark.png",
]
DEFAULT_LAUNCH = "launch_logo@3x.png"

def inspect_folder(root: Path, alias_file: Path | None, expected_size: tuple[int,int] | None):
    errors, warnings = [], []
    if not (root / "config.json").is_file():
        warnings.append("config.json missing (required by proposed ZIP spec)")
    else:
        try: json.loads((root / "config.json").read_text(encoding="utf-8"))
        except Exception as e: errors.append(f"Invalid config.json: {e}")
    if (root / "colors.json").exists():
        try: json.loads((root / "colors.json").read_text(encoding="utf-8"))
        except Exception as e: errors.append(f"Invalid colors.json: {e}")
    else: warnings.append("colors.json missing (optional in proposed ZIP spec)")
    images = root / "images"
    missing = [n for n in DEFAULT_BACKGROUNDS + [DEFAULT_LAUNCH] if not (images / n).is_file()]
    if missing: warnings.append("Missing proposed background/launch files: " + ", ".join(missing))
    checked = 0
    for p in (images.glob("*.png") if images.exists() else []):
        try:
            with Image.open(p) as im:
                im.verify()
            if expected_size:
                with Image.open(p) as im:
                    if p.name in DEFAULT_BACKGROUNDS + [DEFAULT_LAUNCH] and im.size != expected_size:
                        warnings.append(f"{p.name}: {im.size}, expected {expected_size}")
            checked += 1
        except Exception as e: errors.append(f"Invalid image {p}: {e}")
    for folder in (root / "icon",):
        if folder.exists():
            for p in folder.rglob("*"):
                if p.is_file() and p.suffix.lower() == ".png":
                    try:
                        with Image.open(p) as im: im.verify()
                        checked += 1
                    except Exception as e: errors.append(f"Invalid image {p}: {e}")
    if alias_file and alias_file.exists():
        try:
            mapping = json.loads(alias_file.read_text(encoding="utf-8"))
            keys = list(mapping.keys()) if isinstance(mapping, dict) else []
            files = {p.stem for p in (root / "icon").glob("*.png")} if (root / "icon").exists() else set()
            covered = sum(1 for k in keys if k in files)
            ratio = (covered / len(keys) * 100) if keys else 0
            print(f"Icon coverage: {covered}/{len(keys)} ({ratio:.1f}%)")
        except Exception as e: errors.append(f"Cannot read alias map: {e}")
    else:
        warnings.append("Icon coverage not checked: authoritative spec/zalo_alias_map.json unavailable")
    print(f"Valid PNG files checked: {checked}")
    return errors, warnings

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source", type=Path, help="theme folder or .zip archive")
    ap.add_argument("--alias-map", type=Path, default=Path(__file__).resolve().parents[1] / "spec/zalo_alias_map.json")
    ap.add_argument("--expected-size", default="", help="Optional WxH, e.g. 1179x2556")
    args = ap.parse_args()
    exp = None
    if args.expected_size:
        try: exp = tuple(map(int, args.expected_size.lower().split("x")))
        except Exception: ap.error("--expected-size must look like 1179x2556")
        if len(exp) != 2: ap.error("--expected-size must look like 1179x2556")
    import tempfile
    if args.source.is_dir():
        errors, warns = inspect_folder(args.source, args.alias_map, exp)
    elif args.source.is_file() and args.source.suffix.lower() == ".zip":
        with zipfile.ZipFile(args.source) as z:
            names = z.namelist()
            bad = [n for n in names if n.startswith("/") or ".." in PurePosixPath(n).parts or n.startswith("__MACOSX/")]
            roots = {PurePosixPath(n).parts[0] for n in names if n and not n.endswith("/")}
            has_root_config = "config.json" in names
            if bad: print("Unsafe/forbidden paths:", bad)
            if not has_root_config: print("ERROR: config.json is not at archive root")
            if len(roots) > 1 and not has_root_config:
                print("Archive may contain an enclosing top-level folder:", sorted(roots))
            with tempfile.TemporaryDirectory() as td:
                z.extractall(td)
                base = Path(td)
                if not has_root_config and len(roots) == 1: base = base / next(iter(roots))
                errors, warns = inspect_folder(base, args.alias_map, exp)
            errors.extend([f"Unsafe ZIP path: {n}" for n in bad])
            if not has_root_config: errors.append("config.json missing at ZIP root")
    else:
        ap.error("source must be an existing folder or .zip file")
    for w in warns: print("WARNING:", w)
    for e in errors: print("ERROR:", e)
    print("Validation:", "FAILED" if errors else "PASSED WITH WARNINGS" if warns else "PASSED")
    sys.exit(1 if errors else 0)

if __name__ == "__main__": main()
