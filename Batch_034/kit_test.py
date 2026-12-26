#!/usr/bin/env python3
"""Tests the half-bay and double-width pieces (0721 to 0740, 1221 to 1240) as assembled with the 2 m kit of Batch_018 in scenes.py.     python kit_test.py [scene,scene]      Needs bpy. Run from any folder.

1. Joints: how far the ends of every wall, floor, roof and rail are from their grid lines.
2. Moving parts through their whole range against the piece they belong to.
3. Same plane: faces of two different pieces that lie in one plane within 0.4 mm and can be seen (they would flicker).
4. Light: rays from inside the assembled houses; none may leave except through windows and doors.
5. Walk: a body 0.72 m wide and 1.92 m high walks through the assembled buildings with the doors open, once against the visible surface, once against the collision hulls. Needs tools/Q_walk_check.
Writes validation/kit_report.json."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE) + "/tools/A_building_generator", os.path.dirname(HERE) + "/tools/Q_walk_check"]; sys.dont_write_bytecode = True
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import fit_test as F, scenes as S, coplanar as CP
G = S.G
def placed(scene):
    """The pieces of a scene as (name, vertices, triangles), without rendering it."""
    out = []
    def put(desc, at=(0, 0, 0), yaw=0., parts=True, turn=None, mirror=False, roll=0.):
        R = F.turn(F.Z, yaw) @ np.diag([-1. if mirror else 1., 1, 1]); assert roll == 0
        for d, p, y in [(desc, (0, 0, 0), 0)] + (G.PARTS.get(desc, []) if parts else []):
            V, T = F.load(d); q = np.eye(3)
            for ax, a in zip((F.X, F.Y, F.Z), y if isinstance(y, tuple) else (0, 0, y)): q = F.turn(ax, a) @ q
            out.append((d, (V @ q.T + np.asarray(p, float)) @ R.T + np.asarray(at, float), T[:, ::-1] if mirror else T))
    keep = (S.put, S.start, S.ground, S.shot); S.put, S.start, S.ground, S.shot = put, (lambda *a, **k: None), (lambda z: None), (lambda *a, **k: None)
    try: S.SCENES[scene]()
    finally: S.put, S.start, S.ground, S.shot = keep
    return out
def components(V, T):                                      # parts of a mesh, joined by shared points
    k = np.unique(np.round(V, 4), axis=0, return_inverse=True)[1].ravel(); p = np.arange(k.max() + 1); W = k[T]
    while True:
        o = p.copy(); m = p[W].min(1); [np.minimum.at(p, W[:, c], m) for c in range(3)]; p = p[p]
        if (o == p).all(): return p[W[:, 0]]
class Part: pass
def same_plane(P, tol=4e-4, area=3e-4):
    off = np.cumsum([0] + [len(v) for _, v, _ in P]); V = np.concatenate([v for _, v, _ in P]); T = np.concatenate([t + o for (_, _, t), o in zip(P, off)]); own = np.concatenate([np.full(len(t), i) for i, (_, _, t) in enumerate(P)]); n = np.linalg.norm(np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), axis=1); T, own = T[n > 1e-9], own[n > 1e-9]; lab = components(V, T) + own * 10 ** 8
    order = np.argsort(lab, kind="stable"); TT, ll, oo = T[order], lab[order], own[order]; cut = np.nonzero(np.diff(ll))[0] + 1; b = Part(); b.F = np.split(np.c_[TT, np.full(len(TT), -1)], cut); who = [int(q[0]) for q in np.split(oo, cut)]; b.arrays = lambda: (V, np.c_[TT, np.full(len(TT), -1)], None, None, None)
    tree = BVHTree.FromPolygons([tuple(v) for v in V], [tuple(map(int, t)) for t in T]); D = np.random.default_rng(0).normal(size=(64, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; res = []
    for a, i, j, c in CP.overlaps(b, tol=tol, min_area=area):
        if who[i] == who[j]: continue
        h = tree.find_nearest(Vector(c))
        if h[1] is None: continue
        q, m = np.array(h[0]), np.array(h[1]); see = max(sum(tree.ray_cast(Vector(q + m * g * .0012), Vector(d if (d @ m) * g > 0 else -d), 30.)[0] is None for d in D) for g in (1, -1)) / 64
        if see > .03: res.append((round(a * 1e4, 1), round(see, 2), P[who[i]][0], P[who[j]][0], np.round(c, 3).tolist()))
    return sorted(res, reverse=True)
def light(P, box, holes, n=12000):
    """Rays from inside `box`; an exit counts when it does not pass an opening. holes = (axis, plane, u0, u1, z0, z1)."""
    V = np.concatenate([v for _, v, _ in P]); off = np.cumsum([0] + [len(v) for _, v, _ in P]); T = np.concatenate([t + o for (_, _, t), o in zip(P, off)]); tree = BVHTree.FromPolygons([tuple(v) for v in V], [tuple(map(int, t)) for t in T]); r = np.random.default_rng(1); lo, hi = np.array(box, float); out = []
    O = r.uniform(lo, hi, (n, 3)); D = r.normal(size=(n, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; ok = 0
    for o, d in zip(O, D):
        if tree.ray_cast(Vector(o), Vector(d), 60.)[0] is not None: continue
        for ax, pl, u0, u1, z0, z1 in holes:
            if abs(d[ax]) > 1e-6:
                t = (pl - o[ax]) / d[ax]; q = o + d * t
                if t > 0 and u0 - .03 <= q[1 - ax] <= u1 + .03 and z0 - .03 <= q[2] <= z1 + .03: ok += 1; break
        else:                                              # where does it leave?
            ts = [((hi[k] if d[k] > 0 else lo[k]) - o[k]) / d[k] for k in range(3) if abs(d[k]) > 1e-9]; out.append(np.round(o + d * min(t for t in ts if t >= 0), 2).tolist())
    return dict(rays=n, through_openings=ok, leaks=len(out), where=out[:12])
def joints():
    res = {}; EXTRA = {"FloorPanel_StairWell_4m": 4, "FoundationTile_Cellar_8m": 8, "WorkspaceBay_Hall_8m": None, "SettlementGate_Truss_8m": None}
    for d, a in F.MAN.items():
        n = int(a["name"][5:9]); L = (a["snap"].get("module_m") or [None])[0]
        if n < 700 or not L or d in EXTRA and EXTRA[d] is None: continue
        V, _ = F.load(d); lo, hi = V.min(0), V.max(0); res[d] = dict(start_off_mm=round(float(lo[0]) * 1000, 1), end_off_mm=round(float(hi[0] - L) * 1000, 1), top_m=round(float(hi[2]), 4), foot_m=round(float(lo[2]), 4))
    for d, x, y, z in (("StairModule_Wide_2m", 1., 1.95, 1.5), ("StairModule_Steep_1m", .5, 1.95, 3.)):
        V, T = F.load(d); res[d + " top step mm"] = round((F.tree([(V, T)])[0].ray_cast(Vector((x, y, z + .6)), Vector((0, 0, -1.)))[0][2] - z) * 1000, 1)
    return res
# companion, fixed piece, number of the entry in PARTS, axis, from, to (degrees) or slide (m)
SWING = [("FloorPanel_HatchLid", "FloorPanel_Hatch_1m", 0, F.X, 0, -100), ("SlitWindowWall_Leaf", "SlitWindowWall_1m", 0, F.Z, 0, -100), ("DoorwayWall_Leaf_1m", "DoorwayWall_1m", 0, F.Z, 0, -120), ("FenceSection_GardenGateLeaf", "FenceSection_GardenGate_1m", 0, F.Z, 0, -100), ("ToolCloset_Leaf", "ToolCloset_1m", 0, F.Z, 0, -155),
         ("FoundationTile_CellarDoor", "FoundationTile_Cellar_8m", 0, F.Z, 0, -80), ("IronWindowWall_Sash", "IronWindowWall_4m", 1, F.Z, 0, -80), ("GablePanel_LoftDoor", "GablePanel_Loft_4m", 0, F.Z, 0, -100)]
SLIDES = [("DoorwayWall_SlidingLeaf", "DoorwayWall_Sliding_4m", 0, F.X, -.42, .55), ("WorkspaceBay_CraneTrolley", "WorkspaceBay_Hall_8m", 0, F.X, -2.7, 4.5)]
def moves():
    res = {}
    for part, fixed, k, ax, a, c in SWING + SLIDES:
        wall = F.tree([F.put(fixed)]); p = np.array(G.PARTS[fixed][k][1], float); V, T = F.load(part); hit = []; slide = (part, fixed, k, ax, a, c) in SLIDES
        for q in np.linspace(a, c, 25):
            W_ = V + p + np.array(ax, float) * q if slide else V @ F.turn(ax, q).T + p; x = F.cuts(F.tree([(W_, T)]), wall, p, ax, 0 if slide else .03)
            if len(x): hit.append((round(float(q), 2), len(x), np.round(x.min(0), 3).tolist(), np.round(x.max(0), 3).tolist()))
        res[f"{part} {a} to {c} {'m' if slide else 'degrees'}"] = hit
    return res
# openings of the houses: (axis, plane, u0, u1, z0, z1); inner boxes for the light test
OPEN = dict(works_house=(((.25, .25, .1), (7.75, 3.75, 3.3)), [(1, 0., 1.2, 1.8, .85, 2.3), (1, 0., 2.85, 5.15, 0, 2.45), (1, 0., 6.5, 7.5, .9, 2.2), (0, 0., 0., 4., .8, 2.8), (0, 8., 1.55, 2.45, 3., 4.), (0, 0., 1.55, 2.45, 3., 4.)]),
            cottage=(((.25, .25, .1), (4.75, 3.75, 3.3)), [(1, 0., .2, .8, .85, 2.3), (1, 0., 1.05, 1.95, 0, 2.9), (1, 0., 2.5, 3.5, .9, 2.2), (0, 5., .5, 1.5, .9, 2.2), (0, 0., .5, 1.5, .9, 2.2)]),
            inn=(((.35, .35, 3.1), (3.65, 3.65, 6.3)), [(1, 0., .44, 1.56, 3., 5.24), (1, 0., 2.5, 3.5, 3.9, 5.2), (0, 4., .05, .95, 3., 5.9), (0, 4., 2.5, 3.5, 3.9, 5.2), (0, 0., 2.05, 2.95, 3., 5.9), (0, 0., .5, 1.5, 3.9, 5.2)]))
WALK = dict(works_house=(-.5, [("workshop behind the cart ramp", (0, 8, 0, 4), 0., 18.)]), cottage=(-.5, [("room behind the barrow ramp", (0, 5, 0, 4), 0., 8.)]),
            inn=(-.01, [("gallery", (0, 4, -2, 0), 3., 3.), ("upper storey round the stairwell", (0, 4, 0, 4), 3., 3.), ("iron balcony, standing room for one", (-1., 0, 2, 3), 3., .02)]),
            yard=(0., [("inside of the truss gate", (0, 8, 1, 4), 0., 15.), ("inside of the lych gate", (16, 18, .9, 1.4), 0., .5), ("behind the garden gate", (-5, -4, .5, 1.5), 0., .4), ("roofed lookout", (10, 14, 5.2, 9.2), 3., 5.)]),
            hall=(0., [("under the hall", (0, 16, 0, 4), 0., 25.), ("cart shed", (-11.6, -3.6, 2.6, 5.), 0., 3.), ("workplace, standing room at the bench", (-3.2, -1.2, 2.6, 4.6), 0., .4)]))
def walk():
    """Square metres reached per place: visible surface and hulls. Doors stand open (the leaves are left out)."""
    import walk_check as W
    HU, vis, out = {}, F.load, {}
    def hull(d):
        if d not in HU:
            q = W.load(f"{F.MAN[d]['dir']}/meshes/{F.MAN[d]['name']}.fbx")["hulls"]; HU[d] = (np.zeros((3, 3)), np.array([[0, 1, 2]])) if q is None else (q[0], np.array([(f[0], f[i], f[i + 1]) for f in q[1] for i in range(1, len(f) - 1)]))
        return HU[d]
    for sc, (gr, need) in WALK.items():
        if PICK and sc not in PICK: continue
        for kind, ld in (("visible", vis), ("hulls", hull)):
            F.load = ld
            try: P = [p for p in placed(sc) if not any(k in p[0] for k in ("Leaf", "Lid", "Door_", "CellarDoor", "LoftDoor", "Sash"))]
            finally: F.load = vis
            V, n, T = [], 0, []
            for _, v, t in P: V.append(v); T.append(t + n); n += len(v)
            R = W.flood(np.vstack(V), np.vstack(T).tolist(), .36, 1.92, gr)[0]
            for what, (x0, x1, y0, y1), z, least in need:
                m = round(float(((R[:, 0] > x0) & (R[:, 0] < x1) & (R[:, 1] > y0) & (R[:, 1] < y1) & (abs(R[:, 2] - z) < .12)).sum()) * W.G ** 2, 2); out.setdefault(sc, {}).setdefault(what, {})[kind] = m; print("walk", sc, "|", what, "|", kind, m, "m2", "" if m >= least else f"LESS THAN {least}", flush=True)
    return out
def main():
    rep = dict(test="kit_test.py", joints=joints(), moves=moves()); [print(k, v) for k, v in rep["joints"].items()]; [print(k, "free" if not v else v[:3]) for k, v in rep["moves"].items()]; rep["same_plane"], rep["light"] = {}, {}
    for sc in PICK or S.SCENES:
        P = placed(sc); rep["same_plane"][sc] = same_plane(P); print(sc, len(P), "pieces, same plane:", len(rep["same_plane"][sc]), flush=True); [print("   ", q) for q in rep["same_plane"][sc][:14]]
        if sc in OPEN: rep["light"][sc] = light(P, *OPEN[sc]); print(sc, rep["light"][sc], flush=True)
    rep["walk_m2"] = walk(); json.dump(rep, open(f"{HERE}/validation/kit_report.json", "w"), indent=1)
if __name__ == "__main__": main()
