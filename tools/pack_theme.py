#!/usr/bin/env python3
"""Validate and package a theme directory with flat ZIP root."""
from __future__ import annotations
import argparse, subprocess, sys, zipfile
from pathlib import Path

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("theme_dir", type=Path)
    ap.add_argument("--output", type=Path, default=Path("dist/theme.zip"))
    ap.add_argument("--alias-map", type=Path, default=Path(__file__).resolve().parents[1] / "spec/zalo_alias_map.json")
    args = ap.parse_args()
    root = args.theme_dir.resolve()
    if not root.is_dir(): ap.error("theme_dir must be a directory")
    validator = Path(__file__).with_name("validate_theme.py")
    check = subprocess.run([sys.executable, str(validator), str(root), "--alias-map", str(args.alias_map)])
    if check.returncode != 0: raise SystemExit(check.returncode)
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for p in sorted(root.rglob("*")):
            if not p.is_file(): continue
            if any(part in {"__MACOSX", "__pycache__"} for part in p.relative_to(root).parts): continue
            if p.name in {".DS_Store", "Thumbs.db"}: continue
            z.write(p, p.relative_to(root).as_posix())
    print(f"Created: {output}")
    # Check root flattening after packaging.
    with zipfile.ZipFile(output) as z:
        names = z.namelist()
        if "config.json" not in names:
            print("WARNING: output lacks root config.json; proposed ZIP importer may reject it.")
        if any(n.startswith("/") or ".." in Path(n).parts for n in names):
            raise SystemExit("Unsafe path detected in output archive")
    print(f"Files: {len(names)}")
if __name__ == "__main__": main()
