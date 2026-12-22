#!/usr/bin/env python3
"""Validate and package a ZolaRK theme folder into a flat-root ZIP archive."""
from __future__ import annotations

import argparse
import pathlib
import subprocess
import sys
import zipfile

from validate_theme import DEFAULT_MANIFEST, _configure_stdio, load_manifest, validate_folder


def main() -> None:
    _configure_stdio()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme_dir", type=pathlib.Path, help="Theme source folder (flat root)")
    parser.add_argument("--output", type=pathlib.Path, default=pathlib.Path("dist/theme.zip"))
    parser.add_argument("--manifest", type=pathlib.Path, default=DEFAULT_MANIFEST)
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Enforce 100% coverage of all 153 core manifest files before packaging",
    )
    args = parser.parse_args()

    root = args.theme_dir.resolve()
    if not root.is_dir():
        parser.error("theme_dir must be an existing directory")

    manifest = load_manifest(args.manifest)
    errors, warnings, stats = validate_folder(root, manifest, strict=args.strict)
    for warn in warnings:
        print("WARN :", warn)
    if errors:
        for err in errors:
            print("ERROR:", err)
        raise SystemExit("Theme validation failed; no ZIP was created.")

    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    file_count = 0
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for path in sorted(root.rglob("*")):
            if path.is_file():
                rel = path.relative_to(root).as_posix()
                archive.write(path, rel)
                file_count += 1

    validator = pathlib.Path(__file__).with_name("validate_theme.py")
    cmd = [sys.executable, str(validator), str(output), "--manifest", str(args.manifest.resolve())]
    if args.strict:
        cmd.append("--strict")
    result = subprocess.run(cmd)
    if result.returncode:
        output.unlink(missing_ok=True)
        raise SystemExit("Packed ZIP failed post-package validation and was removed.")

    zip_mb = output.stat().st_size / (1024 * 1024)
    print(
        f"Created : {output} ({zip_mb:.2f} MB, {file_count} files, "
        f"icons {stats['icons']}/{stats['icon_expected']})"
    )


if __name__ == "__main__":
    main()
