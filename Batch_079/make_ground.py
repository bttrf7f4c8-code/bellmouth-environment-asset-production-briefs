#!/usr/bin/env python3
"""Measures where trees can stand on the rock and hillside pieces of the gorge layout: rays from above on to the real meshes, 1.5 m apart.   python make_ground.py
Reads validation/scenes/gorge/placements.csv, writes gorge_ground.json = [[x, y, z], ...] (metres): open, fairly level spots at least 3 m from pipes, bridge and water."""
import bpy, csv, glob, json, math, os
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); ST = 1.5; X0, X1, Y0, Y1 = -58., 92., -62., 62.
def mesh(name, memo={}):
    if name not in memo:
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=glob.glob(ROOT + "/Batch_*/meshes/" + name + ".fbx")[0]); o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); V = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", V); M = np.array(o.matrix_world); V = V.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; o.data.calc_loop_triangles(); T = np.empty(len(o.data.loop_triangles) * 3, np.int32); o.data.loop_triangles.foreach_get("vertices", T); memo[name] = V, T.reshape(-1, 3)
    return memo[name]
rows = [r for r in csv.DictReader(open(HERE + "/validation/scenes/gorge/placements.csv")) if r["group"] in ("north", "south", "main", "bridge", "river", "rocks")]
xs, ys = np.arange(X0, X1, ST), np.arange(Y0, Y1, ST); Z = np.full((len(xs), len(ys)), -99.); ok = np.zeros(Z.shape, bool); block = np.zeros(Z.shape, bool)
for r in rows:
    V, T = mesh(r["asset"]); a, s = math.radians(float(r["yaw_deg"])), float(r["scale"]); R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    if float(r["pitch_deg"]) or float(r["roll_deg"]): R = R @ np.array((Matrix.Rotation(math.radians(float(r["pitch_deg"])), 3, "Y") @ Matrix.Rotation(math.radians(float(r["roll_deg"])), 3, "X")))
    W = V * s @ R.T + [float(r["x_m"]), float(r["y_m"]), float(r["z_m"])]; lo, hi = W.min(0), W.max(0); bvh = BVHTree.FromPolygons(W.tolist(), T.tolist()); ground = r["group"] in ("north", "south") and "Ledge" not in r["asset"] and "Path" not in r["asset"]
    for i in np.flatnonzero((xs > lo[0]) & (xs < hi[0])):
        for j in np.flatnonzero((ys > lo[1]) & (ys < hi[1])):
            p, n, _, _ = bvh.ray_cast(Vector((xs[i], ys[j], hi[2] + 1)), Vector((0, 0, -1)))
            if p is None: continue
            if not ground: block[i, j] = True
            elif p.z > Z[i, j]: Z[i, j] = p.z; ok[i, j] = abs(n.z) > .72
q = block.copy()
for di in range(-2, 3):
    for dj in range(-2, 3): q |= np.roll(np.roll(block, di, 0), dj, 1)
out = [[round(float(xs[i]), 2), round(float(ys[j]), 2), round(float(Z[i, j]), 2)] for i, j in np.argwhere(ok & ~q)]; json.dump(out, open(HERE + "/gorge_ground.json", "w"), separators=(",", ":")); print(len(rows), "pieces,", int((Z > -50).sum()), "spots hit,", len(out), "open and level")
