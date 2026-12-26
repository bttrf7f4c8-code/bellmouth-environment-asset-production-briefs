#!/usr/bin/env python3
"""Puts the finished roof, gutter, gallery and stair FBX together on their connection points and measures them.     python snap_test.py      Needs bpy.

1. steps over the joints of repeating modules, 2. rays from inside a closed test house: does any reach the sky, 3. a 0.60 m wide, 1.80 m tall walker on the simple
collision of stairs, balconies, gallery and doorways. Writes validation/snap_report.json."""
import json, math, os, sys
sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
import fit_test as T
from fit_test import load, tree, turn, dist, MAN, G
from orra_arch_parts import Ctx, wall, key_seed
from orra_fittings import frame
rz = lambda a: turn((0, 0, 1), a)
def put(d, at=(0, 0, 0), yaw=0., mirror=False):
    V, F = load(d); V = V * ((-1, 1, 1) if mirror else (1, 1, 1)); return V @ rz(yaw).T + np.asarray(at, float), F[:, ::-1] if mirror else F
def step(a, b, at, n, line, reach=.012, z=9., k=120, floor=None, inner=.0005):
    """Height on both sides of a joint. at + line * s runs along it, n points across it."""
    bv = tree([a, b])[0]; at, n, line = (np.array(q, float) for q in (at, n, line)); S = []; hole = 0
    for s in np.linspace(.01, .99, k):
        p = at + line * s; h = [bv.ray_cast(Vector((*(p + n * e)[:2], z)), Vector((0, 0, -1)))[0] for e in (-reach, -inner, inner, reach)]
        if any(q is None or (floor is not None and q[2] < floor(*q[:2])) for q in h): hole += 1; continue
        S.append(abs(h[3][2] - h[0][2]) * 1000)
    return dict(samples=k, holes=hole, median_step_mm=round(float(np.median(S)), 1) if S else None, p95_step_mm=round(float(np.percentile(S, 95)), 1) if S else None)
def house(x0, x1, y0, y1, H, sides="flrb", floor=True):
    ctx = Ctx(key_seed("house", x0, H)); W = {"f": ((x0, y0, 0), (0, -1, 0), x1 - x0), "r": ((x1, y0, 0), (1, 0, 0), y1 - y0), "l": ((x0, y1, 0), (-1, 0, 0), y1 - y0), "b": ((x1, y1, 0), (0, 1, 0), x1 - x0)}
    for s in sides: o, n, L = W[s]; wall(ctx, frame(o, n), L, 0, H, "plaster", [])
    V, F, *_ = ctx.b.arrays(); q = F[:, 3] >= 0; m = [(V, np.vstack([F[:, :3], F[q][:, [0, 2, 3]]]))]
    if floor: m.append((np.array([(x0 - 1, y0 - 1, 0), (x1 + 1, y0 - 1, 0), (x1 + 1, y1 + 1, 0), (x0 - 1, y1 + 1, 0)], float), np.array([(0, 1, 2), (0, 2, 3)])))
    return m
def closed(name, ms, eyes, rays=12000):
    bv = tree(ms)[0]; r = np.random.default_rng(5); out = []; d = r.normal(size=(rays, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
    for k, q in enumerate(d):
        o = eyes[k % len(eyes)]
        if bv.ray_cast(Vector(o), Vector(q))[0] is None: out.append(((np.array(o) + q * 4).round(2)).tolist())
    return dict(building=name, rays=rays, rays_to_the_sky=len(out), towards=out[:4])
def walk(name, parts, path, ground=None):
    """parts = [(mesh, position, yaw, mirror)]. The walker follows the floor below him; a hull inside the body from 0.46 m upwards blocks him."""
    P = []
    for d, at, yaw, mir in parts:
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{HERE}/{MAN[d]['files']['fbx']}")
        for o in [q for q in bpy.data.objects if q.name.startswith("UCX")]:
            M = np.array(o.matrix_world); V = np.array([v.co[:] for v in o.data.vertices]) @ M[:3, :3].T + M[:3, 3]; V = V * ((-1, 1, 1) if mir else (1, 1, 1)); V = V @ rz(yaw).T + np.asarray(at, float); c = V.mean(0); A, B = [], []
            for p in o.data.polygons:
                q = V[list(p.vertices)[:3]]; n = np.cross(q[1] - q[0], q[2] - q[0]); l = np.linalg.norm(n)
                if l < 1e-10: continue
                n = n / l; n = n if (c - q[0]) @ n < 0 else -n; A.append(n); B.append(n @ q[0])
            P.append((np.array(A), np.array(B)))
    r, h = .30, 1.80; ring = np.array([(r * math.cos(t), r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 12, endpoint=False)] + [(0, 0)]); path = np.array(path, float); z = path[0][2]; bad, up, zz = [], 0., []
    def floor(x, y, z0):
        zs = np.arange(z0 + .45, z0 - 1.2, -.01); Q = np.stack([0 * zs + x, 0 * zs + y, zs], 1); i = np.nonzero(np.any([((Q @ A.T) <= B + 1e-6).all(1) for A, B in P], 0))[0]; f = float(zs[i[0]]) if len(i) else None; g = ground if ground is not None and ground <= z0 + .45 else None; return max([v for v in (f, g) if v is not None], default=None)
    for p, q in zip(path[:-1], path[1:]):
        for t in np.linspace(0, 1, max(2, int(np.linalg.norm(q[:2] - p[:2]) / .05))):
            x, y = p[:2] + (q[:2] - p[:2]) * t; f = floor(x, y, z)
            if f is None: bad.append(("no floor", round(float(x), 2), round(float(y), 2))); continue
            up = max(up, f - z); z = f; zz.append(z); Q = np.array([(x + u, y + v, z + k) for u, v in ring for k in np.linspace(.46, h, 12)])
            if any(((Q @ A.T) < B - 1e-4).all(1).any() for A, B in P): bad.append(("blocked", round(float(x), 2), round(float(y), 2), round(float(z), 2)))
    return dict(route=name, passable=not bad, problems=bad[:4], z_from=round(zz[0], 2) if zz else None, z_to=round(zz[-1], 2) if zz else None, largest_step_up_m=round(up, 3))
def door_on(d, z, mirror):
    """Plank door ORRA-0041 on a platform or balcony: how far does the leaf swing before it touches anything."""
    h = MAN["PlankDoor_Frame"]["snap"]["connections"][0]["pos_m"]; s = -1 if mirror else 1; bv = tree([put(d)])[0]; free = None
    for a in range(0, 111, 5):
        if bv.overlap(tree([put("PlankDoor_Leaf", (s * h[0], h[1], h[2] + z), -a * s, mirror)])[0]): break
        free = a
    return dict(platform=d, door="mirrored, leaf opens to the right" if mirror else "as built, leaf opens to the left", free_up_to_degrees=free)
def on_house(name, roof):
    """Roof parts on the finished row house ORRA-0007 of Batch_005: does a player-sized body get from the street into the attic (tools/Q_walk_check), and does light get in."""
    root = os.path.dirname(HERE); f = f"{root}/Batch_005/meshes/ORRA-0007_NarrowRowhouse.fbx"
    if not os.path.exists(f): return dict(roof=name, result="not run: Batch_005 is not here")
    sys.path.insert(0, f"{root}/tools/Q_walk_check"); import walk_check as W
    A = W.load(f); P = [(W.load(f"{HERE}/{MAN[d]['files']['fbx']}"), at, yaw) for d, at, yaw in roof]; r = dict(roof=name)
    for k in ("hulls", "visible"):
        V, F = [A[k][0]], list(A[k][1]); n = len(V[0])
        for q, at, yaw in P: v = q[k][0] @ rz(yaw).T + np.asarray(at, float); V.append(v); F += [[i + n for i in p] for p in q[k][1]]; n += len(v)
        V = np.vstack(V); S = W.flood(V, F, .36, 1.92, -.15)[0]; r[f"attic_floor_reached_m2_{k}"] = round(float((S[:, 2] > 2.9).sum()) * .01, 2)
    T = [(V, np.array([(p[0], p[i], p[i + 1]) for p in F for i in range(1, len(p) - 1)]))]; c = closed(name, T, [(1.2, 3., 4.4), (3.0, 3.6, 4.6), (1.2, 5., 4.5)]); return dict(r, attic_rays=c["rays"], attic_rays_to_the_sky=c["rays_to_the_sky"], towards=c["towards"])
def flicker(ms, names, tol=.0025, cell=.018, detail=False):
    """Visible faces of DIFFERENT pieces in one plane (within tol, facing the same way) flicker in an engine. Returns area per pair in cm2 and one place."""
    from mathutils.bvhtree import BVHTree
    B = [BVHTree.FromPolygons([tuple(p) for p in V], [tuple(int(i) for i in f) for f in F]) for V, F in ms]; out = {}; names = list(names); r = np.random.default_rng(2)
    for i, (V, F) in enumerate(ms):
        T = V[F]; N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); A = np.linalg.norm(N, axis=1) / 2; ok = A > 1e-6; T, N, A = T[ok], N[ok] / (2 * A[ok])[:, None], A[ok]; lim = [(W.min(0) - .01, W.max(0) + .01) for W, _ in ms]
        for j in range(len(ms)):
            if j == i: continue
            s = ((T.max(1) > lim[j][0]) & (T.min(1) < lim[j][1])).all(1)
            if not s.any(): continue
            n = np.maximum(1, np.minimum(400, (A[s] / cell ** 2)).astype(int)); k = np.repeat(np.nonzero(s)[0], n); w = np.repeat(A[s] / n, n); u = r.random((len(k), 2)); m = u.sum(1) > 1; u[m] = 1 - u[m]; P = T[k, 0] + (T[k, 1] - T[k, 0]) * u[:, :1] + (T[k, 2] - T[k, 0]) * u[:, 1:]; b = ((P > lim[j][0]) & (P < lim[j][1])).all(1)
            for p, nn, a in zip(P[b], N[k[b]], w[b]):
                h = B[j].ray_cast(Vector(p + nn * tol), Vector(-nn), 2 * tol)          # a face of the other piece right above or below this spot, not just an edge beside it
                if h[0] is None or h[1].dot(Vector(nn)) < .985 or (abs(nn[2]) > .9 and nn[2] < 0): continue          # undersides rest on wall heads
                o = Vector(p + nn * .004)
                if any(q.ray_cast(o, Vector(nn), .04)[0] is not None for q in B): continue
                e = out.setdefault(tuple(sorted((names[i], names[j]))) + ((f"n {np.round(nn, 1)} at {float(p @ nn):.2f}",) if detail else ()), [0., None]); e[0] += a * 1e4 / 2; e[1] = [round(float(v), 2) for v in p]
    return {" + ".join(k): (round(v[0], 1), v[1]) for k, v in out.items() if v[0] >= 4.}
def neighbours():
    """Sets of pieces as they stand together in a building: (name, wall meshes, [(piece, position, yaw, mirrored)])."""
    p = lambda d, at=(0, 0, 0), yaw=0., mir=False: (d, at, yaw, mir); w = lambda *a, **k: house(*a, floor=False, **k)
    yield "clay gable roof", w(0, 8, 0, 8, 3.), [p("ClayGableRoof_Bay4m", (0, 0, 3)), p("ClayGableRoof_Bay4m", (4, 0, 3)), p("ClayGableRoof_GableEnd", (0, 0, 3)), p("ClayGableRoof_GableEnd", (8, 8, 3), 180)]
    yield "clay gable roof on the attic wall ring", w(0, 4, 0, 8, 3.), [p("ClayGableRoof_AtticWall4x8", (0, 0, 3)), p("ClayGableRoof_Bay4m", (0, 0, 3.75)), p("ClayGableRoof_GableEnd", (0, 0, 3.75)), p("ClayGableRoof_GableEnd", (4, 8, 3.75), 180)]
    yield "lean-to", w(0, 8, 0, 3, 3., sides="flr"), [p("SeamMetalRoof_LeanTo4m", (0, 0, 3)), p("SeamMetalRoof_LeanTo4m", (4, 0, 3)), p("SeamMetalRoof_EndInfill", (.05, 0, 3)), p("SeamMetalRoof_EndInfill", (7.95, 0, 3))]
    yield "hipped roof", w(0, 12, 0, 8, 3.), [p("ShallowHipRoof_End", (0, 0, 3)), p("ShallowHipRoof_Mid4m", (4, 0, 3)), p("ShallowHipRoof_End", (12, 8, 3), 180)]
    yield "sawtooth roof", w(0, 8, 0, 8, 3.), [p("SawtoothRoof_Bay4m", (0, 0, 3)), p("SawtoothRoof_Bay4m", (4, 0, 3)), p("SawtoothRoof_EndEave", (4, 0, 3)), p("SawtoothRoof_VentSash", (.791, 2.025, 4.699))]
    yield "flat parapet roof with lantern", w(0, 8, 0, 8, 3.), [p("FlatParapetRoof_Bay4m", (0, 0, 3)), p("FlatParapetRoof_LanternBay4m", (4, 0, 3)), p("FlatParapetRoof_SideParapet", (0, 0, 3)), p("FlatParapetRoof_SideParapet", (8, 8, 3), 180), p("RoofLantern", (4 + G.LTX, G.LTY, 3.145))]
    yield "curved slate roof", w(0, 8, 0, 8, 3.), [p("CurvedSlateRoof_Bay4m", (0, 0, 3)), p("CurvedSlateRoof_Bay4m", (4, 0, 3)), p("CurvedSlateRoof_GableEnd", (0, 0, 3)), p("CurvedSlateRoof_GableEnd", (8, 8, 3), 180)]
    yield "gutters", [], [p("RainGutter_OutsideCorner", (2.5, 0, 0)), p("RainGutter_Straight2m"), p("RainGutter_Outlet", (-.5, 0, 0))]
    yield "timber gallery", w(0, 8, 0, 8, 3.2, sides="f"), [p("TimberGallery_Bay4m"), p("TimberGallery_Bay4m", (4, 0, 0)), p("TimberGallery_End"), p("TimberGallery_End", (8, 0, 0), 0, True), p("GalleryScreen_Louvered", (2, -1.86, 0))]
    yield "stairs and balconies against a wall", w(-7, 7, 0, 8, 4., sides="f"), [p("TimberStair_QuarterTurn", (-2., 0, 0)), p("StoneStair_WallFlight", (6., 0, 0)), p("StoneCorbelBalcony", (-5, 0, 3)), p("TimberBalcony_3m", (0.6, 0, 3))]
    hx = G.CSW / 2 + G.HGX
    for f, (ow, oh, kind, sill, rise, trim) in T.CASES.items():
        at = (0, 0, sill); ps = [p(f, at)] + [p(d, tuple(np.array(at) + q), y) for d, q, y in G.PARTS.get(f, ())]
        if f == "StoneDoorFrame_Recessed": ps += [p("PlankDoor_Frame", (0, .065, 0))] + [p(d, tuple(np.array(q) + (0, .065, 0)), y) for d, q, y in G.PARTS["PlankDoor_Frame"]]
        if f == "PlankDoor_Frame": ps += [p("CarvedDoorFrame")]
        if f == "CasementWindow_Frame": ps += [p("PlankShutter_ClosedLeft", (-hx, G.HGY, sill + G.HGZ)), p("PlankShutter_ClosedRight", (hx, G.HGY, sill + G.HGZ)), p("WindowPlanterLedge", (0, 0, sill - .30))]
        yield f"{f} in its opening", [T.opening(ow, oh, kind, sill, rise, "none" if f == "PlankDoor_Frame" else trim)], ps
def main():
    J = {}; f = lambda x, y: -1.; I = (1, 0, 0)
    for n, d, y0, y1 in (("clay gable bay", "ClayGableRoof_Bay4m", -.40, 8.4), ("curved slate bay", "CurvedSlateRoof_Bay4m", -.40, 8.4), ("flat parapet bay", "FlatParapetRoof_Bay4m", .02, 7.98), ("hip middle bay", "ShallowHipRoof_Mid4m", -.45, 8.45), ("lean-to bay", "SeamMetalRoof_LeanTo4m", -.28, 2.95)): J[n] = step(put(d), put(d, (4, 0, 0)), (4, y0, 0), I, (0, y1 - y0, 0), floor=f)
    J["hip end to middle bay"] = step(put("ShallowHipRoof_End"), put("ShallowHipRoof_Mid4m", (4, 0, 0)), (4, -.45, 0), I, (0, 8.9, 0), floor=f); J["hip end to turned hip end"] = step(put("ShallowHipRoof_End"), put("ShallowHipRoof_End", (8, 8, 0), 180), (4, -.45, 0), I, (0, 8.9, 0), floor=f); J["flat bay to lantern bay"] = step(put("FlatParapetRoof_Bay4m"), put("FlatParapetRoof_LanternBay4m", (4, 0, 0)), (4, .02, 0), I, (0, 7.96, 0), floor=f)
    J["sawtooth lap (tooth over the gutter of the next)"] = step(put("SawtoothRoof_Bay4m"), put("SawtoothRoof_Bay4m", (4, 0, 0)), (4.03, .1, 0), I, (0, 7.8, 0), reach=.004, floor=f); J["clay bay to gable end"] = step(put("ClayGableRoof_GableEnd"), put("ClayGableRoof_Bay4m"), (0, -.40, 0), I, (0, 8.8, 0), floor=f); J["curved bay to gable end"] = step(put("CurvedSlateRoof_GableEnd"), put("CurvedSlateRoof_Bay4m"), (0, -.40, 0), I, (0, 8.8, 0), floor=f)
    J["gutter to gutter"] = step(put("RainGutter_Straight2m"), put("RainGutter_Straight2m", (2, 0, 0)), (2, -.055, 0), I, (0, .11, 0), k=30); J["gutter to corner"] = step(put("RainGutter_Straight2m"), put("RainGutter_OutsideCorner", (2.5, 0, 0)), (2, -.055, 0), I, (0, .11, 0), k=30); J["ridge strip to ridge strip"] = step(put("RidgeCap_CrestedStrip2m"), put("RidgeCap_CrestedStrip2m", (2, 0, 0)), (2, -.2, 0), I, (0, .4, 0), k=40)
    J["gallery bay to bay (roof)"] = step(put("TimberGallery_Bay4m"), put("TimberGallery_Bay4m", (4, 0, 0)), (4, -2.25, 0), I, (0, 2.15, 0), floor=f); J["gallery bay to bay (floor)"] = step(put("TimberGallery_Bay4m"), put("TimberGallery_Bay4m", (4, 0, 0)), (4, -1.95, 0), I, (0, 1.8, 0), z=1.8, floor=f, inner=.006); J["steps gallery bay to end"] = step(put("TimberGallery_End"), put("TimberGallery_Bay4m"), (0, -2.25, 0), I, (0, 2.15, 0), floor=f)
    C = []; h2 = lambda d, e, H=3.: [put(d, (0, 0, H)), put(d, (4, 0, H))] + ([put(e, (0, 0, H)), put(e, (8, 8, H), 180)] if e else [])
    E = [(1.3, 2.5, 4.3), (4.3, 4., 5.), (6.9, 5.2, 4.2), (2.2, 6.3, 1.6), (6., 1.5, 1.6)]; c = MAN["ClayGableRoof_GableEnd"]["snap"]["connections"][1]["pos_m"]
    win = [put("RoundWindow_Frame", (0, 4, 3 + c[2]), -90), (lambda m: (m[0] @ rz(-90).T + (.148, 4, 3 + c[2]), m[1]))(load("RoundWindow_Sash")), put("RoundWindow_Frame", (8, 4, 3 + c[2]), 90), (lambda m: (m[0] @ rz(90).T + (8 - .148, 4, 3 + c[2]), m[1]))(load("RoundWindow_Sash"))]
    C.append(closed("clay gable roof, 2 bays, 2 gable ends, 2 round windows", house(0, 8, 0, 8, 3.) + h2("ClayGableRoof_Bay4m", "ClayGableRoof_GableEnd") + win, E)); C.append(closed("curved slate roof, 2 bays, 2 gable ends", house(0, 8, 0, 8, 3.) + h2("CurvedSlateRoof_Bay4m", "CurvedSlateRoof_GableEnd"), E))
    C.append(closed("hipped roof, 2 ends", house(0, 8, 0, 8, 3.) + [put("ShallowHipRoof_End", (0, 0, 3)), put("ShallowHipRoof_End", (8, 8, 3), 180)], E[3:])); C.append(closed("sawtooth roof, 2 teeth with vents", house(0, 8, 0, 8, 3.) + h2("SawtoothRoof_Bay4m", None) + [put("SawtoothRoof_EndEave", (4, 0, 3))] + [put("SawtoothRoof_VentSash", (4 * k + .791, y, 4.699)) for k in (0, 1) for y in (2.025, 5.975)], [(2.4, 4, 1.7), (6.2, 2, 1.7), (6.8, 6, 3.4)]))
    C.append(closed("flat roof with lantern, seen from the room", house(0, 8, 0, 8, 3.) + [put("FlatParapetRoof_Bay4m", (0, 0, 3)), put("FlatParapetRoof_LanternBay4m", (4, 0, 3)), put("RoofLantern", (4 + G.LTX, G.LTY, 3.145))] + [put("RoofLantern_VentSash", (4 + G.LTX + s * .73, G.LTY, 3.985), 0 if s > 0 else 180) for s in (-1, 1)], [(5.2, 4, 1.7), (2, 4, 1.7), (5.3, 3.5, 3.0)]))
    C.append(closed("lean-to, 2 bays, 2 end infills", house(0, 8, 0, 3, 2.4, "flr") + house(-1, 9, 3, 3.6, 5., "f", False) + [put("SeamMetalRoof_LeanTo4m", (4 * k, 0, 2.4)) for k in (0, 1)] + [put("SeamMetalRoof_EndInfill", (x, 0, 2.4)) for x in (.05, 7.95)], [(2, 1.5, 1.6), (6, 1.8, 1.6)]))
    ro = lambda z, *x: [("ClayGableRoof_Bay4m", (0, 0, z), 0), ("ClayGableRoof_GableEnd", (0, 0, z), 0), ("ClayGableRoof_GableEnd", (4, 8, z), 180), ("RoundWindow_Frame", (0, 4, z + c[2]), -90), ("RoundWindow_Sash", (.148, 4, z + c[2]), -90), ("RoundWindow_Frame", (4, 4, z + c[2]), 90), ("RoundWindow_Sash", (4 - .148, 4, z + c[2]), 90), *x]
    H = [on_house("clay gable roof straight on the wall heads", ro(3.)), on_house("clay gable roof on the attic wall ring", ro(3.75, ("ClayGableRoof_AtticWall4x8", (0, 0, 3.), 0))), on_house("curved slate roof straight on the wall heads", [("CurvedSlateRoof_Bay4m", (0, 0, 3.), 0), ("CurvedSlateRoof_GableEnd", (0, 0, 3.), 0), ("CurvedSlateRoof_GableEnd", (4, 8, 3.), 180)])]; [print(q) for q in H]
    D = [door_on("TimberStair_QuarterTurn", 3., True), door_on("StoneStair_WallFlight", 3., True), door_on("TimberBalcony_3m", 0., False), door_on("StoneCorbelBalcony", 0., False), door_on("TimberGallery_Bay4m", 0., False)]; [print(q) for q in D]; leaf = lambda z, a: ("PlankDoor_Leaf", (.466, .112, z + .006), a, True)
    K = []
    for name, walls, ps in neighbours():
        q = flicker([put(*x) for x in ps] + walls, [x[0] for x in ps] + ["wall"] * len(walls)); K.append(dict(group=name, area_cm2=round(sum(v[0] for v in q.values()), 1), pairs={k: list(v) for k, v in q.items()})); print("shared planes", K[-1], flush=True)
    N = lambda *a: [(d, at, 0, False) for d, at in a]; O = (0, 0, 0)
    W = [walk("ORRA-0039 up", N(("TimberStair_QuarterTurn", O)), [(-3.27, -3.6, -.15), (-3.27, -.55, 1.4), (-.1, -.55, 3.)], -.15), walk("ORRA-0040 up", N(("StoneStair_WallFlight", O)), [(-5.9, -.60, -.15), (0, -.60, 3.)], -.15), walk("ORRA-0039 up and in, mirrored door open 90 degrees", N(("TimberStair_QuarterTurn", O), ("PlankDoor_Frame", (0, 0, 3.))) + [leaf(3., 90)], [(-3.27, -3.6, -.15), (-3.27, -.55, 1.4), (-.05, -.55, 3.), (-.05, -.02, 3.)], -.15), walk("ORRA-0040 up and in, mirrored door open 90 degrees", N(("StoneStair_WallFlight", O), ("PlankDoor_Frame", (0, 0, 3.))) + [leaf(3., 90)], [(-5.9, -.60, -.15), (-.05, -.60, 3.), (-.05, -.02, 3.)], -.15), walk("ORRA-0040 storage niche", N(("StoneStair_WallFlight", O)), [(-.285, -2., -.15), (-.285, -.70, -.15)], -.15), walk("ORRA-0035 along the balcony", N(("TimberBalcony_3m", O)), [(0, -.40, 0), (-1.05, -.60, 0), (1.05, -.60, 0)]), walk("ORRA-0036 along the balcony", N(("StoneCorbelBalcony", O)), [(0, -.40, 0), (-.80, -.50, 0), (.80, -.50, 0)]),
         walk("ORRA-0037 along two bays", N(("TimberGallery_Bay4m", O), ("TimberGallery_Bay4m", (4, 0, 0))), [(.4, -.9, 0), (7.6, -.9, 0)]), walk("ORRA-0037 in from the street", N(("TimberGallery_Bay4m", O)), [(2., -3., -.15), (2., -.6, 0)], -.15), walk("ORRA-0041 doorway (leaf removed)", N(("PlankDoor_Frame", O)), [(0, -.8, 0), (0, 1., 0)], 0), walk("ORRA-0042 doorway (leaves removed)", N(("WarehouseDoor_Frame", O)), [(0, -.8, 0), (0, 1., 0)], 0), walk("ORRA-0043 doorway (leaf removed)", N(("TownDoor_ArchedFrame", O)), [(0, -.8, 0), (0, 1., 0)], 0), walk("ORRA-0046 with ORRA-0041", N(("StoneDoorFrame_Recessed", O), ("PlankDoor_Frame", (0, .065, 0))), [(0, -.8, 0), (0, 1., 0)], 0), walk("ORRA-0025 across the roof", N(("FlatParapetRoof_Bay4m", O), ("FlatParapetRoof_Bay4m", (4, 0, 0))), [(1., 2., .15), (7., 6., .15)])]
    json.dump(dict(test="snap_test.py", joints=J, closed=C, on_row_house_0007=H, doors=D, shared_visible_planes=K, walks=W), open(f"{HERE}/validation/snap_report.json", "w"), indent=1)
    print("| Joint | Samples | Holes | Median step (mm) | 95 % below (mm) |\n|---|---|---|---|---|"); [print(f"| {k} | {v['samples']} | {v['holes']} | {v['median_step_mm']} | {v['p95_step_mm']} |") for k, v in J.items()]; [print(c) for c in C]; [print(w) for w in W]
if __name__ == "__main__": main()
