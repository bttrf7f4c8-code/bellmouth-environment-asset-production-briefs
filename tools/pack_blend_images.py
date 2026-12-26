#!/usr/bin/env python3
"""Makes the .blend of a batch complete.     python tools/pack_blend_images.py Batch_021 [--from DIR] [--check]

Images that a material uses but that are not listed as textures of the batch (the moss overlay of the stone, for example) are stored inside the .blend.
--from DIR   where to look for images that are missing on disk
--check      only report; exit code 1 if an image is neither on disk nor inside the file. Needs bpy."""
import os, sys, bpy

def main(batch, extra=None, check=False):
    p = os.path.abspath(f"{batch}/source/{os.path.basename(os.path.normpath(batch))}.blend"); named = open(f"{batch}/manifest.json", encoding="utf-8").read(); bpy.ops.wm.open_mainfile(filepath=p); bad, packed = [], []
    for im in bpy.data.images:
        if im.source != "FILE" or im.packed_file: continue
        f = os.path.normpath(bpy.path.abspath(im.filepath)); n = os.path.basename(f); there = os.path.exists(f)
        if there and n in named: continue
        src = f if there else (os.path.join(extra, n) if extra and os.path.exists(os.path.join(extra, n)) else None)
        if src is None: bad.append(n); continue
        if check:
            if not there: bad.append(n)
            continue
        rel = im.filepath; im.pack(data=open(src, "rb").read(), data_len=os.path.getsize(src)); im.filepath = rel; packed.append(n)
    if packed: bpy.ops.wm.save_as_mainfile(filepath=p, compress=True); os.path.exists(p + "1") and os.remove(p + "1")
    print(f"{batch}: packed {sorted(packed)}, missing {sorted(bad)}"); return 1 if bad else 0

if __name__ == "__main__":
    a = sys.argv[1:]; x = a[a.index("--from") + 1] if "--from" in a else None; sys.exit(main(a[0].rstrip("/"), x, "--check" in a))
