#!/usr/bin/env python3
"""Tests the construction kit (0221 to 0240) as assembled in scenes.py: the house, the two-storey building and the yard.     python kit_test.py      Needs bpy. Run from any folder.

1. Same plane: faces of two different pieces that lie in one plane within 0.4 mm and can be seen (they would flicker).
2. Light: rays from inside the assembled houses; none may leave except through windows and doors.
3. Joints: how far the ends of every wall, floor, roof and rail are from their grid lines.
4. Doors and shutters of 0227 and 0228 through their whole range against the wall.
5. Walk: a body 0.72 m wide and 1.92 m high walks through the assembled buildings with the doors open: up the ramp into the house, up two stair modules onto the balcony and into the upper storey,
   through the yard gate and up to the lookout. Once against the visible surface, once against the collision hulls. Needs tools/Q_walk_check of this repository.
Writes validation/kit_report.json."""
import json, math, os, sys
sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.dirname(HERE) + "/tools/A_building_generator", os.path.dirname(HERE) + "/tools/Q_walk_check"]; sys.dont_write_bytecode = True
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import fit_test as F, scenes as S, coplanar as CP
G = S.G
def placed(scene):
    """The pieces of a scene as (name, vertices, triangles), without rendering it."""
    out = []
    def put(desc, at=(0, 0, 0), yaw=0., parts=True, turn=None, mirror=False, roll=0.):
        R = F.turn(F.Z, yaw) @ np.diag([-1. if mirror else 1., 1, 1])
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
    res = {}
    for d, lo, hi, zlo, zhi in (("FullWall_2m", 0, 2, 0, 3), ("WindowWall_2m", 0, 2, 0, 3), ("DoorwayWall_2m", 0, 2, 0, 3), ("HalfWall_2m", 0, 2, 0, 1.5), ("StoneWall_2m", 0, 2, 0, 3), ("FloorPanel_2m", 0, 2, -.19, 0), ("BalconyModule_2m", 0, 2, None, None), ("PerimeterWall_2m", 0, 2, None, None), ("FoundationTile_4m", 0, 4, None, 0), ("StairModule_2m", 0, 1, None, None), ("LeanToStore_2m", 0, 2, None, None), ("RidgeJoint_2m", 0, 2, None, None)):
        V, _ = F.load(d); a, c = V.min(0), V.max(0); res[d] = dict(x_off_mm=[round((a[0] - lo) * 1000, 1), round((c[0] - hi) * 1000, 1)], z_off_mm=[None if zlo is None else round((a[2] - zlo) * 1000, 1), None if zhi is None else round((c[2] - zhi) * 1000, 1)])
    V, _ = F.load("StairModule_2m"); top = F.tree([(V, F.load("StairModule_2m")[1])])[0].ray_cast(Vector((.5, 1.95, 3.)), Vector((0, 0, -1.)))[0][2]; res["StairModule_top_step_mm"] = round((top - 1.5) * 1000, 1); return res
def moves():
    res = {}
    wall = F.tree([F.put("DoorwayWall_2m")])
    for d in ("DoorwayWall_LowerLeaf", "DoorwayWall_UpperLeaf"):
        p = F.at("DoorwayWall_2m", d); V, T = F.load(d); hit = []
        for k in np.linspace(0, -170, 35):
            c = F.cuts(F.tree([(V @ F.turn(F.Z, k).T + p, T)]), wall, p, F.Z)
            if len(c): hit.append((round(float(k)), len(c), np.round((c).min(0), 3).tolist(), np.round((c).max(0), 3).tolist()))
        res[d + " 0 to -170 degrees"] = hit
    wall = F.tree([F.put("WindowWall_2m"), F.put("CornerPost_3m"), F.put("CornerPost_3m", (2., 0, 0), F.turn(F.Z, 90))]); V, T = F.load("WindowWall_SlideShutter")
    for i, (p, w) in enumerate(G.SHUT):
        hit = []
        for t in np.linspace(0, 1, 15):
            c = F.cuts(F.tree([(V + np.array(p) + (w * t, 0, 0), T)]), wall, p, F.X, 0)
            if len(c): hit.append((round(float(t), 2), len(c), np.round(c.min(0), 3).tolist(), np.round(c.max(0), 3).tolist()))
        res[f"shutter {i} slides {w} m"] = hit
    return res
HOUSE = [(1, 0., .5, 1.5, .9, 2.2), (1, 0., 2.44, 3.56, 0, 2.24), (1, 0., 4.5, 5.5, .9, 2.2), (0, 6., 2.5, 3.5, .9, 2.2), (0, 0., 2.5, 3.5, .9, 2.2)]
UPPER = [(1, 0., .44, 1.56, 3., 5.24), (1, 0., 2.5, 3.5, 3.9, 5.2), (0, 4., 2.5, 3.5, 3.9, 5.2)]
WALK = dict(kit_house=(-.5, [("ground floor of the house", (0, 6, 0, 4), 0., 12.)]), kit_upper=(-.01, [("upper storey", (0, 4, 0, 4), 3., 6.), ("balcony", (0, 4, -1.5, 0), 3., 1.5), ("workshop with the cut corner", (4, 8, 0, 4), 0., 6.)]),
            kit_yard=(0., [("inside of the gate", (0, 4, 1, 4), 0., 8.), ("lookout deck", (-5.4, -3.4, 5.2, 7.2), 3., 1.), ("work bay", (5.2, 9.2, 4.2, 7.2), 0., 2.)]))
def walk():
    """Square metres reached per place: visible surface and hulls. Doors stand open (the leaves are left out)."""
    import walk_check as W
    HU, vis, out = {}, F.load, {}
    def hull(d):
        if d not in HU:
            q = W.load(f"{HERE}/meshes/{F.MAN[d]['name']}.fbx")["hulls"]; HU[d] = (np.zeros((3, 3)), np.array([[0, 1, 2]])) if q is None else (q[0], np.array([(f[0], f[i], f[i + 1]) for f in q[1] for i in range(1, len(f) - 1)]))
        return HU[d]
    for sc, (gr, need) in WALK.items():
        for kind, ld in (("visible", vis), ("hulls", hull)):
            F.load = ld
            try: P = [p for p in placed(sc) if "Leaf" not in p[0]]
            finally: F.load = vis
            V, n, T = [], 0, []
            for _, v, t in P: V.append(v); T.append(t + n); n += len(v)
            R = W.flood(np.vstack(V), np.vstack(T).tolist(), .36, 1.92, gr)[0]
            for what, (x0, x1, y0, y1), z, least in need:
                m = round(float(((R[:, 0] > x0) & (R[:, 0] < x1) & (R[:, 1] > y0) & (R[:, 1] < y1) & (abs(R[:, 2] - z) < .12)).sum()) * W.G ** 2, 2); out.setdefault(sc, {}).setdefault(what, {})[kind] = m; print("walk", sc, "|", what, "|", kind, m, "m2", "" if m >= least else f"LESS THAN {least}", flush=True)
    return out
def main():
    rep = dict(test="kit_test.py", joints=joints(), moves=moves()); print(json.dumps(rep["joints"])); [print(k, "free" if not v else v[:4]) for k, v in rep["moves"].items()]; rep["same_plane"] = {}
    for sc in ("kit_house", "kit_upper", "kit_yard"):
        P = placed(sc); rep["same_plane"][sc] = same_plane(P); print(sc, len(P), "pieces, same plane:", len(rep["same_plane"][sc]), flush=True); [print("   ", q) for q in rep["same_plane"][sc][:25]]
        if sc == "kit_house": rep["light_house"] = light(P, ((.25, .25, .1), (5.75, 3.75, 3.3)), HOUSE); print(rep["light_house"], flush=True)
        if sc == "kit_upper": rep["light_upper"] = light(P, ((.25, .25, 3.1), (3.75, 3.75, 6.3)), UPPER); print(rep["light_upper"], flush=True)
    rep["walk_m2"] = walk(); json.dump(rep, open(f"{HERE}/validation/kit_report.json", "w"), indent=1)
if __name__ == "__main__": main()
