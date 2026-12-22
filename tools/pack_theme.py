#!/usr/bin/env python3
from __future__ import annotations
import argparse, pathlib, sys, zipfile, subprocess
from validate_theme import validate_dir

def main():
 ap=argparse.ArgumentParser(description="Validate and package a flat-root ZTE theme")
 ap.add_argument("theme_dir",type=pathlib.Path)
 ap.add_argument("--output",type=pathlib.Path,default=pathlib.Path("dist/theme.zip"))
 ap.add_argument("--alias-map",type=pathlib.Path,default=pathlib.Path(__file__).resolve().parents[1]/"spec/zalo_alias_map.json")
 a=ap.parse_args(); root=a.theme_dir.resolve()
 if not root.is_dir(): ap.error("theme_dir must be an existing directory")
 errors=validate_dir(root,a.alias_map)
 if errors:
  for e in errors: print("ERROR:",e)
  raise SystemExit("Theme validation failed; no ZIP produced")
 out=a.output.resolve(); out.parent.mkdir(parents=True,exist_ok=True)
 with zipfile.ZipFile(out,"w",zipfile.ZIP_DEFLATED,compresslevel=9) as z:
  for p in sorted(root.rglob("*")):
   if not p.is_file(): continue
   rel=p.relative_to(root)
   if any(x in ("__MACOSX","__pycache__") for x in rel.parts) or p.name in (".DS_Store","Thumbs.db"): continue
   z.write(p,rel.as_posix())
 cmd=[sys.executable,str(pathlib.Path(__file__).with_name("validate_theme.py")),str(out),"--alias-map",str(a.alias_map)]
 result=subprocess.run(cmd)
 if result.returncode:
  out.unlink(missing_ok=True); raise SystemExit("Packed archive failed validation and was removed")
 print("Created:",out)
if __name__=="__main__": main()
