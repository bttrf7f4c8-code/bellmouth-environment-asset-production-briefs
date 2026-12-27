#!/usr/bin/env python3
"""Zip validated batches for hand-off (stdlib only): python tools/pack_batch.py OUT_DIR Batch_001 [Batch_002 ...]
Per batch: <batch>_assets.zip (meshes, textures, manifest, previews, reports, generator) and <batch>_blend_source.zip (editable .blend).
Refuses a batch with an asset that is not "validated" or with a file missing from disk; --allow-partial packs it anyway and says so."""
import json, os, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); args = [a for a in sys.argv[1:] if not a.startswith("--")]; out = args[0]; os.makedirs(out, exist_ok=True)
SKIP = ("__pycache__", ".pyc", ".blend1", "README_head.md", "README_tail.md")
for b in args[1:]:
    d = os.path.join(ROOT, b); m = json.load(open(f"{d}/manifest.json", encoding="utf-8")); bad = [e["name"] for e in m["assets"] if e["status"] != "validated"]; miss = [e["name"] for e in m["assets"] if not all(os.path.exists(f"{d}/{f}") for f in (e["files"]["fbx"], e["files"].get("preview")) if f)]
    if bad or miss:
        print(b, "NOT READY: not validated", bad, "| files missing", miss)
        if "--allow-partial" not in sys.argv: sys.exit(1)
    for kind, pick in (("assets", lambda r: not r.startswith("source/")), ("blend_source", lambda r: r.startswith("source/"))):
        z = f"{out}/Orra_Bellmouth_{b}_{kind}.zip"; n = 0
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as h:
            for p, _, fs in sorted(os.walk(d)):
                for f in sorted(fs):
                    r = os.path.relpath(os.path.join(p, f), d).replace(os.sep, "/")
                    if pick(r) and not any(k in r for k in SKIP): h.write(os.path.join(p, f), f"{b}/{r}"); n += 1
            if kind == "assets": h.write(f"{ROOT}/shared/UNREAL_IMPORT.md", f"{b}/UNREAL_IMPORT.md"); h.write(f"{ROOT}/shared/MATERIAL_TINTS.csv", f"{b}/MATERIAL_TINTS.csv"); n += 2
        assert zipfile.ZipFile(z).testzip() is None; print(z, n, "files", round(os.path.getsize(z) / 1e6, 1), "MB")
