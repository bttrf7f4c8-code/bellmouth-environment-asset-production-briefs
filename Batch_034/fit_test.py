#!/usr/bin/env python3
"""Helpers for kit_test.py: load the finished FBX files of this batch and of Batch_018, turn them, find places where two meshes cut each other. Needs bpy."""
import json, math, os, sys
sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import intersect_ray_tri
import generator as G
MAN = {}
for _d in ("Batch_018", "Batch_034"):
    for _a in json.load(open(f"{os.path.dirname(HERE)}/{_d}/manifest.json"))["assets"]:
        if int(_a["name"][5:9]) > 220: MAN[_a["name"].split("_", 1)[1]] = {**_a, "dir": f"{os.path.dirname(HERE)}/{_d}"}
CACHE = {}; X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
def load(desc):
    if desc not in CACHE:
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{MAN[desc]['dir']}/{MAN[desc]['files']['fbx']}", use_custom_normals=False); o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); me = o.data; me.calc_loop_triangles(); M = np.array(o.matrix_world)
        CACHE[desc] = (np.array([v.co[:] for v in me.vertices]) @ M[:3, :3].T + M[:3, 3], np.array([t.vertices[:] for t in me.loop_triangles]))
    return CACHE[desc]
def turn(axis, deg):
    a = np.asarray(axis, float); a = a / np.linalg.norm(a); t = math.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
def tree(ms): off = np.cumsum([0] + [len(v) for v, t in ms]); V = np.concatenate([v for v, t in ms]); T = np.concatenate([t + o for (v, t), o in zip(ms, off)]); return BVHTree.FromPolygons([tuple(p) for p in V], [tuple(int(i) for i in t) for t in T]), V, T
def cuts(A, B, at, ax, near=.03):
    """Points where the edges of one mesh pass through the other, farther than `near` from the axis."""
    P = []; ax = np.asarray(ax, float) / np.linalg.norm(ax)
    for i, j in A[0].overlap(B[0]):
        t, u = A[1][A[2][i]], B[1][B[2][j]]
        for p, q in ((t, u), (u, t)):
            for k in range(3):
                a, d = p[k], p[(k + 1) % 3] - p[k]; L = np.linalg.norm(d)
                if L < 1e-7: continue
                h = intersect_ray_tri(*[Vector(v) for v in q], Vector(d / L), Vector(a), True)
                if h is not None and 0 <= (np.array(h) - a) @ d / L <= L: P.append(np.array(h))
    if not P: return np.zeros((0, 3))
    P = np.array(P); return P[np.linalg.norm(np.cross(P - at, ax), axis=1) > near] if near else P
def put(desc, at=(0, 0, 0), R=np.eye(3)): V, T = load(desc); return V @ np.asarray(R).T + np.asarray(at, float), T
def at(fixed, part, n=0): return np.array([p for d, p, y in G.PARTS[fixed] if d == part][n], float)
