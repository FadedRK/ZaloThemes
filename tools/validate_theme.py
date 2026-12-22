#!/usr/bin/env python3
from __future__ import annotations
import argparse, json, pathlib, sys, tempfile, zipfile
from PIL import Image

BACKGROUNDS=[f"{section}_bg{suffix}@3x.png" for section in ("home","contacts","discover","timeline","me","chat") for suffix in ("","_dark")]
LAUNCH="launch_logo@3x.png"
BUBBLES=["bubble_me@3x.png","bubble_me_dark@3x.png","bubble_me_hl@3x.png","bubble_me_hl_dark@3x.png","bubble_other@3x.png","bubble_other_dark@3x.png","bubble_other_hl@3x.png","bubble_other_hl_dark@3x.png"]
def safe_path(n):
 p=pathlib.PurePosixPath(n)
 return not (p.is_absolute() or ".." in p.parts or "\\" in n or ":" in n or n.startswith("__MACOSX/"))
def validate_dir(root, alias_map=None):
 errors=[]
 def load_json(name):
  p=root/name
  if not p.is_file(): errors.append(f"Missing {name}"); return {}
  try:
   obj=json.loads(p.read_text(encoding="utf-8"))
   if not isinstance(obj,dict): errors.append(f"{name} must be a JSON object"); return {}
   return obj
  except Exception as e: errors.append(f"Invalid {name}: {e}"); return {}
 cfg=load_json("config.json"); colors=load_json("colors.json")
 for key in ("themeId","name","name_zh","author","version","appearance","bubble","pageBackgrounds","particle"):
  if key not in cfg: errors.append(f"config.json missing {key}")
 if cfg.get("appearance") not in ("auto","light","dark"): errors.append("appearance must be auto/light/dark")
 cap=cfg.get("bubble",{}).get("capInsets") if isinstance(cfg.get("bubble"),dict) else None
 if not (isinstance(cap,list) and len(cap)==4 and all(isinstance(x,(int,float)) and 0<=x<=200 for x in cap)): errors.append("bubble.capInsets must be four numbers 0..200")
 particle=cfg.get("particle",{})
 if particle.get("type") not in ("snow","confetti","none"): errors.append("particle.type must be snow/confetti/none")
 for k in ("density","speed","opacity"):
  if k not in particle: errors.append(f"particle missing {k}")
 for key in ("global","navbar","tabbar","bubble"):
  if key not in colors: errors.append(f"colors.json missing group {key}")
 for directory in ("images","icon"):
  if not (root/directory).is_dir(): errors.append(f"Missing {directory}/")
 imgdir=root/"images"; icon_dir=root/"icon"
 for n in BACKGROUNDS+[LAUNCH]+BUBBLES:
  if not (imgdir/n).is_file(): errors.append(f"Missing images/{n}")
 image_count=0
 for p in imgdir.glob("*.png") if imgdir.exists() else []:
  try:
   with Image.open(p) as im: im.verify()
   with Image.open(p) as im:
    image_count+=1
    if p.name in BACKGROUNDS+[LAUNCH] and im.size!=(1179,2556): errors.append(f"{p.name}: expected 1179x2556, got {im.size}")
    if p.name in BUBBLES and (im.size!=(240,180) or im.mode!="RGBA"): errors.append(f"{p.name}: expected 240x180 RGBA, got {im.size} {im.mode}")
  except Exception as e: errors.append(f"Invalid image {p}: {e}")
 icons=sorted(p.name for p in icon_dir.glob("*.png")) if icon_dir.exists() else []
 for p in icon_dir.glob("*.png") if icon_dir.exists() else []:
  try:
   with Image.open(p) as im: im.verify()
  except Exception as e: errors.append(f"Invalid icon {p.name}: {e}")
 print(f"Theme: {cfg.get('name','unknown')} ({cfg.get('themeId','unknown')})")
 print(f"Images: {image_count}; icons: {len(icons)}")
 print(f"Backgrounds: {sum((imgdir/n).is_file() for n in BACKGROUNDS)}/12; bubbles: {sum((imgdir/n).is_file() for n in BUBBLES)}/8")
 print("Particle:",particle)
 if alias_map and alias_map.is_file():
  try:
   amap=json.loads(alias_map.read_text(encoding="utf-8"))
   # Report entries separately unless the map explicitly names an image file.
   mapped=set(); entries=amap.items() if isinstance(amap,dict) else []
   files=set(icons)
   for key,value in entries:
    candidates=[]
    if isinstance(value,str): candidates=[pathlib.PurePosixPath(value).name]
    elif isinstance(value,dict):
     candidates=[pathlib.PurePosixPath(value[k]).name for k in ("file","filename","image","asset") if isinstance(value.get(k),str)]
    for f in candidates:
     if f in files: mapped.add(f)
    if key in files: mapped.add(key)
    if key+".png" in files: mapped.add(key+".png")
   print(f"Alias map entries: {len(amap) if isinstance(amap,dict) else 0}; matched unique icon files: {len(mapped)}/{len(files)} ({(100*len(mapped)/len(files)) if files else 0:.1f}%)")
  except Exception as e: errors.append(f"Invalid alias map: {e}")
 else: print("Alias-map coverage: NOT CHECKED (authoritative spec/zalo_alias_map.json missing)")
 return errors
def main():
 ap=argparse.ArgumentParser(); ap.add_argument("source",type=pathlib.Path); ap.add_argument("--alias-map",type=pathlib.Path,default=pathlib.Path(__file__).resolve().parents[1]/"spec/zalo_alias_map.json")
 a=ap.parse_args(); src=a.source
 if src.is_dir():
  errors=validate_dir(src,a.alias_map)
  for p in src.rglob("*"):
   if p.is_symlink(): errors.append(f"Symlink is forbidden: {p}")
   if "__MACOSX" in p.parts or p.name==".DS_Store": errors.append(f"Mac metadata is forbidden: {p}")
 elif src.is_file() and src.suffix.lower()==".zip":
  errors=[]
  with zipfile.ZipFile(src) as z:
   names=z.namelist()
   for n in names:
    if not safe_path(n): errors.append(f"Unsafe path: {n}")
   if "config.json" not in names: errors.append("config.json must be at ZIP root (no enclosing folder)")
   for n in names:
    parts=pathlib.PurePosixPath(n).parts
    if len(parts)>1 and parts[0] not in ("images","icon"): errors.append(f"Unexpected top-level path: {n}")
   with tempfile.TemporaryDirectory() as td:
    z.extractall(td); errors.extend(validate_dir(pathlib.Path(td),a.alias_map))
 else: ap.error("source must be a theme directory or ZIP file")
 for e in errors: print("ERROR:",e)
 print("RESULT:", "FAIL" if errors else "PASS")
 sys.exit(1 if errors else 0)
if __name__=="__main__": main()
