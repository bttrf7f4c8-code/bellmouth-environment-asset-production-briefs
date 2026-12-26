#!/usr/bin/env python3
"""Look for open slits under thresholds and for missing floors behind walkable openings, in the FBX files of a batch (needs bpy).

    python tools/threshold_check/threshold_check.py Batch_044 [--only 2012,2013]

Every connection point of the manifest that names a door, an arch or an opening stands in the middle of its threshold on the outer wall face and
points out of the building. Around it two tests are made on the visible mesh (collision left out):
  slit      level rays from 0.6 m outside, 2 to 9 cm below the threshold, at seven places across 60 cm: each must meet stone, wood or a step before
            it is 6 cm inside the wall
  no floor  rays straight down, 5 to 60 cm behind the face, from 0.5 m above the threshold: each must meet a surface at most 0.25 m below it
Points without a wall underneath (open sheds, fences) can be listed although nothing is wrong: look at the picture before changing anything."""
import json, os, sys
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
WORDS = ("door", "arch_open", "opening", "entrance", "entry")

def soup(path):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path); V, F = [], []
    for o in bpy.data.objects:
        if o.type != "MESH" or o.name.startswith(("UCX_", "UBX_", "UCP_", "USP_")): continue
        k = len(V); V += [o.matrix_world @ v.co for v in o.data.vertices]; F += [[k + i for i in p.vertices] for p in o.data.polygons]
    return BVHTree.FromPolygons(V, F)

def test(tree, p, d):
    p, d = Vector(p), Vector(d).normalized(); side = Vector((-d.y, d.x, 0)); bad = []; S = [q * .1 for q in range(-3, 4)]
    slit = [(round(s, 1), dz) for s in S for dz in (.02, .04, .06, .09) if (lambda h: h[0] is None or (h[0] - p).dot(d) < -.06)(tree.ray_cast(p + d * .6 + side * s - Vector((0, 0, dz)), -d, .9))]
    if len({s for s, _ in slit}) >= 3: bad.append(f"slit {min(z for _, z in slit) * 100:.0f} to {max(z for _, z in slit) * 100:.0f} cm below the threshold")
    hole = [w for w in (.05, .15, .30, .45, .60) if sum(tree.ray_cast(p - d * w + side * s + Vector((0, 0, .5)), Vector((0, 0, -1)), .75)[0] is None for s in (-.2, 0, .2)) >= 2]
    if hole: bad.append(f"no floor {min(hole):.2f} to {max(hole):.2f} m behind the face")
    return bad

if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); b = sys.argv[1]; only = sys.argv[3].split(",") if "--only" in sys.argv else None; b = b if os.path.isdir(b) else os.path.join(root, b); n = f = 0
    for a in json.load(open(os.path.join(b, "manifest.json"), encoding="utf-8"))["assets"]:
        C = [c for c in (a.get("snap") or {}).get("connections") or [] if any(w in c["name"].lower() for w in WORDS) and abs(c["dir"][2]) < .1]
        if not C or (only and not any(o in a["name"] for o in only)): continue
        tree = soup(os.path.join(b, a["files"]["fbx"]))
        for c in C:
            n += 1; x = test(tree, c["pos_m"], c["dir"])
            if x: f += 1; print(a["name"], "|", c["name"], "|", "; ".join(x), flush=True)
    print(f"{os.path.basename(os.path.abspath(b))}: {n} openings tested, {f} to look at", flush=True)
