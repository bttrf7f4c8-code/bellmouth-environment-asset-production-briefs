#!/usr/bin/env python3
"""Measures where shrubs can stand on the ledges of the gorge walls of Batch_078: places with rock below them, almost level, 1.2 to 14 m above the foot. Writes gorge_ledges.json: piece -> [x, y, z] in its own axes.     python make_ledges.py"""
import json, os, random, sys
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, "..", "Batch_078", "meshes"); out = {}
for f in sorted(os.listdir(D)):
    if "_Wall" not in f: continue
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=os.path.join(D, f)); o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); me = o.data; M = np.array(o.matrix_world); V = np.array([v.co[:] for v in me.vertices]) @ M[:3, :3].T + M[:3, 3]; T = BVHTree.FromPolygons(V.tolist(), [p.vertices[:] for p in me.polygons]); lo, hi = V.min(0), V.max(0); r, Q = random.Random(f), []
    for _ in range(9000):
        x, y = r.uniform(lo[0], hi[0]), r.uniform(lo[1], hi[1]); q = [T.ray_cast(Vector((x + a, y + b, 40)), Vector((0, 0, -1))) for a, b in ((0, 0), (.35, 0), (-.35, 0), (0, .35), (0, -.35))]
        if any(k[0] is None for k in q): continue
        z = [k[0][2] for k in q]
        if not 1.2 < z[0] < 14. or q[0][1][2] < .72 or max(z) - min(z) > .75 or any((x - a) ** 2 + (y - b) ** 2 < 1.1 for a, b, _ in Q): continue
        Q.append((round(x, 2), round(y, 2), round(min(z), 2)))
    out[f[10:-4]] = Q; print(f, len(Q))
json.dump(out, open(os.path.join(HERE, "gorge_ledges.json"), "w"))
