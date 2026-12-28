#!/usr/bin/env python3
"""layout_check.py compares the collision bodies, and those are coarser than the visible meshes. This looks at the pairs it reported and tests the visible meshes themselves.

    python pair_meshes.py <layout folder> [--all]        --all: also the pairs that may stand in each other (layout.json, "may_touch")

For each pair: how many corner points of one piece lie inside the other (rays in three directions, two of three must say "inside"; open meshes such as cloth can mislead) and how deep the deepest is, but never more than the way one piece must be pushed until both are apart.
"apart" = no corner point more than 5 mm inside. A thin bar that passes right through a board without a corner point in it is not found.
Writes pair_meshes.json. Needs the Blender module (bpy) and numpy."""
import argparse, json, os, sys
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import orra_place as O
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")); DIRS = [Vector(d).normalized() for d in ((.013, .021, 1), (1, .017, .023), (.019, -1, .011))]; CACHE = {}


def mesh(r):
    n = r["asset"]
    if n not in CACHE:
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=os.path.join(ROOT, r["batch"], "meshes", n + ".fbx")); V, F, k = [], [], 0
        for o in bpy.data.objects:
            if o.type != "MESH" or o.name.startswith("UCX"): continue
            M = np.array(o.matrix_world); v = np.array([q.co[:] for q in o.data.vertices]) @ M[:3, :3].T + M[:3, 3]; V.append(v); F += [[i + k for i in p.vertices] for p in o.data.polygons]; k += len(v)
        CACHE[n] = (np.vstack(V), F)
    V, F = CACHE[n]; return V * r["scale"] @ np.array(O.matrix(r["yaw_deg"], r["pitch_deg"], r["roll_deg"])).T + np.array([r["x_m"], r["y_m"], r["z_m"]]), F


def inside(P, T):
    """Depth of every point of P inside the closed mesh T, 0 = outside."""
    out = np.zeros(len(P))
    for i, p in enumerate(P):
        p, n = Vector(p), 0
        for d in DIRS:
            q, k = p, 0
            while k < 60:
                h = T.ray_cast(q, d)
                if h[0] is None: break
                q = h[0] + d * 1e-5; k += 1
            n += k & 1
        if n >= 2: out[i] = T.find_nearest(p)[3] or 0.
    return out


def one(A, FA, B, FB, limit=1500):
    """Points of A inside B: number and greatest depth. Only points within the box of B are tested."""
    lo, hi = B.min(0), B.max(0); P = A[((A > lo) & (A < hi)).all(1)]
    if not len(P): return 0, 0.
    k = max(1, len(P) // limit); d = inside(P[::k], BVHTree.FromPolygons(B.tolist(), FB)); return int((d > .005).sum()) * k, float(d.max())


def outline(P):
    """Convex outline of the points seen from above."""
    P = sorted(map(tuple, np.unique(np.round(P[:, :2], 3), axis=0)))
    def half(P):
        h = []
        for p in P:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0: h.pop()
            h.append(p)
        return h[:-1]
    return np.array(half(P) + half(P[::-1])) if len(P) > 2 else np.array(P)


def limit_(A, B):
    """How far one piece has to be pushed at most until both are apart: no depth can be greater. Needed because rays misjudge open meshes (houses without a floor)."""
    best = min(A[:, 2].max() - B[:, 2].min(), B[:, 2].max() - A[:, 2].min()); P, Q = outline(A), outline(B)
    for W in (P, Q):
        for e in np.roll(W, -1, 0) - W:
            l = np.linalg.norm(e)
            if l > .02: n = np.array([e[1], -e[0]]) / l; u, v = P @ n, Q @ n; best = min(best, u.max() - v.min(), v.max() - u.min())
    return max(float(best), 0.)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("folder"); p.add_argument("--all", action="store_true"); a = p.parse_args(); R = {r["id"]: r for r in json.load(open(os.path.join(a.folder, "layout.json"), encoding="utf-8"))["placements"]}; C = json.load(open(os.path.join(a.folder, "layout_check.json"))); rows = []
    for h in C["stand_in_each_other"] + (C["overlap_on_purpose"] if a.all else []):
        q, r = R[h["a"]], R[h["b"]]; (A, FA), (B, FB) = mesh(q), mesh(r); n, d = one(A, FA, B, FB); m, e = one(B, FB, A, FA); rows.append(dict(h, points=n + m, mesh_depth_m=round(min(max(d, e), limit_(A, B)), 3)))
    rows.sort(key=lambda h: -h["mesh_depth_m"]); json.dump(rows, open(os.path.join(a.folder, "pair_meshes.json"), "w"), indent=1)
    for h in rows: print("%-7s %.3f m, %5d points | hull %.2f | %d %s / %d %s at %s" % ("apart" if h["mesh_depth_m"] <= .005 else "INSIDE", h["mesh_depth_m"], h["points"], h["depth_m"], h["a"], h["a_name"][5:], h["b"], h["b_name"][5:], h["at_m"]))
    print("%d pairs, %d really stand in each other" % (len(rows), sum(h["mesh_depth_m"] > .005 for h in rows)))
