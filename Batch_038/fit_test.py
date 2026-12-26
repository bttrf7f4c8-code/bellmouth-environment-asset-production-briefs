#!/usr/bin/env python3
"""Tests of Batch_038 with the finished FBX files, or with fresh meshes when FIT_BUFFERS=1.     python fit_test.py [text ...]      Needs bpy.

1. moving parts: does a beam, star, lid, jar or drawer cut the fixed part of its set farther than a given distance from its axis (pin and bearing may touch)?
2. do the hanging parts and lids touch what carries them?      3. rain hood 0880 on the hand truck 0901 and canopy 1380 on the long dray 1401 (Batch_024): cuts and contact.
4. lowest points over places where people walk.      5. does everything that stands on the ground reach exactly to it?
Writes validation/fit_report.json when run without a filter."""
import json, math, os, sys
ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import intersect_ray_tri
import generator as G, orra_core as core
BUF = os.environ.get("FIT_BUFFERS"); CACHE = {}; X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); CARTS = os.path.join(os.path.dirname(HERE), "Batch_024"); PARTS = G.PARTS
def manifest(folder): p = f"{folder}/manifest.json"; return {a["name"].split("_", 1)[1]: a for a in json.load(open(p))["assets"]} if os.path.exists(p) else {}
MAN, OLD = manifest(HERE), manifest(CARTS)
def load(desc):
    """Vertices and triangles of one mesh, collision left out."""
    if desc not in CACHE:
        if BUF and desc not in OLD: it = next(i for i in G.B.items if i["desc"] == desc); d = it["fn"](core.key_seed(core.catalog_ids(it["num"])[0], desc), **it["kw"]); V, F, *_ = d["buf"].arrays(); q = F[:, 3] >= 0; CACHE[desc] = V, np.vstack([F[:, :3], F[q][:, [0, 2, 3]]])
        else:
            f, m = (CARTS, OLD[desc]) if desc in OLD else (HERE, MAN[desc]); bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{f}/{m['files']['fbx']}", use_custom_normals=False)
            o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); me = o.data; me.calc_loop_triangles(); M = np.array(o.matrix_world); CACHE[desc] = np.array([v.co[:] for v in me.vertices]) @ M[:3, :3].T + M[:3, 3], np.array([t.vertices[:] for t in me.loop_triangles])
    return CACHE[desc]
def turn(axis, deg):
    a = np.asarray(axis, float); a = a / np.linalg.norm(a); t = math.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
def tree(V, T): return BVHTree.FromPolygons([tuple(p) for p in V], [tuple(int(i) for i in t) for t in T]), V, T
def cuts(A, B, at=(0, 0, 0), ax=Z, near=0.):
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
def gap(A, B):
    """Smallest distance between two meshes, 0 = they touch."""
    return 0. if A[0].overlap(B[0]) else round(float(min(min(B[0].find_nearest(Vector(p))[3] for p in A[1]), min(A[0].find_nearest(Vector(p))[3] for p in B[1]))), 4)
def box(P): return [np.round(P.min(0), 3).tolist(), np.round(P.max(0), 3).tolist()] if len(P) else []
# moving mesh, fixed mesh, axis, from, to (degrees), radius round the axis that may touch
SWING = [("Steelyard_Beam", "Steelyard_Stand", Y, -8, 8, .035), ("StringStar_Star", "StringStar_Stand", Z, 0, 360, .030), ("PlatformScale_Arm", "PlatformScale_Body", Y, -1.5, 1.5, .040), ("OilCradles_Jar", "OilCradles_Stand", X, 0, 75, .034)]
SLIDE = [("BeltTill_Lid", "BeltTill_Box", (.25, 0, 0)), ("CashDesk_Drawer", "CashDesk_Grille", (0, .30, 0)), ("CheeseStand_Bell", "CheeseStand_Turned", (0, 0, .25))]
CLEAR = [("UmbrellaTray_Produce", (-.95, .95, -1.3, -.33), 0.), ("ProduceTerrace_TwoSided", (-.8, .8, -.2, .2), 0.), ("PriceBoard_TwelveSlates", (-1., 1., -.8, -.25), 0.), ("ButterflyStall_LongTable", (-2., 2., -1.4, -.65), 0.), ("DrayCanopy_FoldingWing", (-1.4, 1.4, -1.5, -.90), .86)]
HANG = {"HerbHoop_Hanging", "HerbGrid_Ceiling", "FishPegboard_Wall", "HandTruck_RainHood", "DrayCanopy_FoldingWing"}
def pick(*names): return not ARG or any(a in n for a in ARG for n in names)
def main():
    out = {k: [] for k in ("moving", "contact", "carts", "clear", "ground")}
    def note(kind, **k): out[kind].append(k); print(kind, *[f"{q}={v}" for q, v in k.items()], flush=True)
    for d, f, ax, a, c, near in SWING:
        if not pick(d, f): continue
        p = np.array(next(q[1] for q in PARTS[f] if q[0] == d), float); B = tree(*load(f)); V, T = load(d); res = []
        for k in np.linspace(a, c, 17):
            q = cuts(tree(V @ turn(ax, k).T + p, T), B, p, ax, near)
            if len(q): res.append((round(float(k)), len(q), *box(q - p)))
        note("moving", mesh=d, on=f, move=f"{a} to {c} degrees", contacts=res); note("contact", mesh=d, on=f, gap_m=gap(tree(V + p, T), B))
    for d, f, way in SLIDE:
        if not pick(d, f): continue
        p = {"BeltTill_Box": np.array([0, 0, G.TILL["z"] - .0025])}.get(f, np.array(next(q[1] for q in PARTS[f] if q[0] == d), float)); B = tree(*load(f)); V, T = load(d); res = []
        for k in np.linspace(0, 1, 11):
            q = cuts(tree(V + p + np.array(way) * k, T), B)
            if len(q): res.append((round(float(k), 2), len(q), *box(q - p)))
        note("moving", mesh=d, on=f, move=f"slides {way} m", contacts=res); note("contact", mesh=d, on=f, gap_m=gap(tree(V + p, T), B))
    for d, cart, at in (("HandTruck_RainHood", "HandTruck_ToePlate", G.HOODT["p"]), ("DrayCanopy_FoldingWing", "LongDray_FourPerson", (0, 0, .86))):
        if not pick(d, cart) or cart not in OLD: continue
        V, T = load(d); A, B = tree(V + np.array(at), T), tree(*load(cart)); q = cuts(A, B); note("carts", mesh=d, on=cart, at=list(at), gap_m=gap(A, B), cuts=len(q), where=box(q), lowest_over_ground=round(float((V[:, 2] + at[2]).min()), 3), highest=round(float((V[:, 2] + at[2]).max()), 3))
    for d, (x0, x1, y0, y1), dz in CLEAR:
        if not pick(d): continue
        V, T = load(d); P = np.vstack([V, V[T].mean(1)]); m = (P[:, 0] > x0) & (P[:, 0] < x1) & (P[:, 1] > y0) & (P[:, 1] < y1) & (P[:, 2] + dz > 1.2); note("clear", mesh=d, zone=[x0, x1, y0, y1], lowest_overhead_m=round(float(P[m][:, 2].min() + dz), 3) if m.any() else None)
    for i in G.B.items:
        if i["role"] == "primary" and i["desc"] not in HANG and pick(i["desc"]): z = float(load(i["desc"])[0][:, 2].min()); note("ground", mesh=i["desc"], lowest_z_mm=round(z * 1e3, 1), ok=abs(z) < .004)
    if not ARG: json.dump(out, open(f"{HERE}/validation/fit_report.json", "w"), indent=1); print("written validation/fit_report.json; not on the ground:", [q["mesh"] for q in out["ground"] if not q["ok"]])
if __name__ == "__main__": main()
