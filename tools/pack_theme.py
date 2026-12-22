#!/usr/bin/env python3
"""Validate and package a theme folder using the repository's exact file manifest."""
from __future__ import annotations
import argparse, pathlib, subprocess, sys, zipfile
from validate_theme import DEFAULT_MANIFEST, load_manifest, validate_folder

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme_dir",type=pathlib.Path)
    parser.add_argument("--output",type=pathlib.Path,default=pathlib.Path("dist/theme.zip"))
    parser.add_argument("--manifest",type=pathlib.Path,default=DEFAULT_MANIFEST)
    args=parser.parse_args()
    root=args.theme_dir.resolve()
    if not root.is_dir(): parser.error("theme_dir must be an existing directory")
    manifest=load_manifest(args.manifest)
    errors,_=validate_folder(root,manifest)
    if errors:
        for error in errors: print("ERROR:",error)
        raise SystemExit("Theme validation failed; no ZIP was created")
    output=args.output.resolve()
    output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,"w",compression=zipfile.ZIP_DEFLATED,compresslevel=9) as archive:
        for path in sorted(root.rglob("*")):
            if path.is_file(): archive.write(path,path.relative_to(root).as_posix())
    validator=pathlib.Path(__file__).with_name("validate_theme.py")
    result=subprocess.run([sys.executable,str(validator),str(output),"--manifest",str(args.manifest.resolve())])
    if result.returncode:
        output.unlink(missing_ok=True)
        raise SystemExit("Packed ZIP failed manifest validation and was removed")
    print("Created:",output)

if __name__ == "__main__":
    main()
