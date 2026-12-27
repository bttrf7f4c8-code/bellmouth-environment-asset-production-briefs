#!/usr/bin/env python3
"""Measures the free worktop of tables, counters, desks and ranges:   python tools/I_interior_placer/measure_surfaces.py [numbers or families ...]

Rays from above on the finished mesh, 2 cm apart. The worktop is the widest level between 0.30 and 1.30 m; "free" is the largest empty rectangle on it, so goods that are part of the piece stay clear.
Writes surfaces.json next to this file: {full name: {"z": height, "free": [x0, y0, x1, y1]}}. Needs bpy; the placer itself only reads the file."""
import json, os, sys
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, os.path.join(ROOT, "tools", "placement")); sys.dont_write_bytecode = True
import orra_place as O
FAMILIES = (71, 281, 284, 285, 299, 300, 307, 308, 321, 330, 336, 337, 341, 343, 345, 351, 360); STEP = .02


def biggest(M):
    """Largest all-true rectangle: (area, i0, j0, i1, j1), ends not included."""
    best, h = (0, 0, 0, 0, 0), np.zeros(M.shape[1], int)
    for i in range(M.shape[0]):
        h = np.where(M[i], h + 1, 0); st = []
        for j in range(M.shape[1] + 1):
            c = h[j] if j < M.shape[1] else 0; s = j
            while st and st[-1][1] >= c:
                s, k = st.pop(); best = max(best, (k * (j - s), i - k + 1, s, i + 1, j))
            st.append((s, c))
    return best


def measure(path):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path); o = next(o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("UCX")); M = np.array(o.matrix_world); V = np.array([v.co[:] for v in o.data.vertices]) @ M[:3, :3].T + M[:3, 3]; T = BVHTree.FromPolygons([tuple(v) for v in V], [tuple(p.vertices) for p in o.data.polygons]); lo, hi = V.min(0), V.max(0)
    X, Y = (np.arange(a + STEP / 2, b, STEP) for a, b in ((lo[0], hi[0]), (lo[1], hi[1]))); H = np.full((len(X), len(Y)), -9.)
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            h = T.ray_cast(Vector((x, y, hi[2] + .1)), Vector((0, 0, -1)))
            if h[0] is not None: H[i, j] = h[0].z
    c = H[(H > .30) & (H < 1.30)]
    if len(c) < 30: return None
    n, e = np.histogram(c, np.arange(.29, 1.33, .01)); m = n + np.roll(n, 1) + np.roll(n, -1); z = e[m[1:-1].argmax() + 1] + .005; L = abs(H - z) < .02; a, i0, j0, i1, j1 = biggest(L)
    if a * STEP * STEP < .03: return None
    return dict(z=round(float(np.percentile(H[i0:i1, j0:j1], 98)), 3), free=[round(float(v), 2) for v in (X[i0] - STEP / 2, Y[j0] - STEP / 2, X[i1 - 1] + STEP / 2, Y[j1 - 1] + STEP / 2)])


if __name__ == "__main__":
    P = O.Pieces(); want = {int(a) for a in sys.argv[1:]} or set(FAMILIES); f = os.path.join(HERE, "surfaces.json"); D = json.load(open(f)) if os.path.exists(f) and sys.argv[1:] else {}
    for p in sorted(P.values(), key=lambda p: p.name):
        if p.role == "primary" and ((p.number - 1) % 500 + 1 in want or p.number in want):
            r = measure(os.path.join(ROOT, p.fbx))
            if r: D[p.name] = r
            else: D.pop(p.name, None)
            print(p.name, r, flush=True)
    json.dump(dict(sorted(D.items())), open(f, "w"), indent=1)
