#!/usr/bin/env python3
"""Puts every frame into a wall opening built with the wall code of Batch_005 and moves every moving part through its range.     python fit_test.py [text ...]      Needs bpy.

1. gaps between frame and opening (rays against the plain reveal and against the stone trim), 2. rays that pass through the closed set, 3. moving parts: where do they cut the fixed
part, the wall or a neighbour more than 3 cm away from the hinge line (knuckle and pin may touch)? Works on the finished FBX files, or on fresh meshes with FIT_BUFFERS=1.
Writes validation/fit_report.json when run without a filter."""
import json, math, os, sys
ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import intersect_ray_tri
import generator as G, orra_core as core
from orra_arch_parts import Ctx, wall, surround, key_seed
from orra_fittings import FR
BUF = os.environ.get("FIT_BUFFERS"); CACHE = {}; X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
MAN = {} if BUF else {a["name"].split("_", 1)[1]: a for a in json.load(open(f"{HERE}/manifest.json"))["assets"]}
def tris(V, F): q = F[:, 3] >= 0; return V, np.vstack([F[:, :3], F[q][:, [0, 2, 3]]])
def load(desc):
    if desc not in CACHE:
        if BUF: it = next(i for i in G.B.items if i["desc"] == desc); d = it["fn"](core.key_seed(core.catalog_ids(it["num"])[0], desc), **it["kw"]); V, F, *_ = d["buf"].arrays(); CACHE[desc] = tris(V, F)
        else:
            bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{HERE}/{MAN[desc]['files']['fbx']}", use_custom_normals=False); o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); me = o.data; me.calc_loop_triangles(); M = np.array(o.matrix_world)
            CACHE[desc] = (np.array([v.co[:] for v in me.vertices]) @ M[:3, :3].T + M[:3, 3], np.array([t.vertices[:] for t in me.loop_triangles]))
    return CACHE[desc]
def turn(axis, deg):
    a = np.asarray(axis, float); a = a / np.linalg.norm(a); t = math.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
def tree(ms): off = np.cumsum([0] + [len(v) for v, t in ms]); V = np.concatenate([v for v, t in ms]); T = np.concatenate([t + o for (v, t), o in zip(ms, off)]); return BVHTree.FromPolygons([tuple(p) for p in V], [tuple(int(i) for i in t) for t in T]), V, T
def dist(bv, p, d, far=6.): h = bv.ray_cast(Vector(p), Vector(d), far); return None if h[0] is None else h[3]
def opening(w, h, kind="window", sill=0., rise=0., trim="stone", up=3.7):
    key = (w, h, kind, sill, rise, trim)
    if key not in CACHE:
        L = w + 3.4; ctx = Ctx(key_seed("fit", w, h, kind)); fr = (np.array([-L / 2, 0, 0]), FR[1]); o = dict(type=kind, x0=L / 2 - w / 2, x1=L / 2 + w / 2, z0=sill, z1=sill + h); o.update({"arch": rise} if rise else {}); wall(ctx, fr, L, 0, up, "plaster", [o])
        if trim != "none": surround(ctx, fr, o, trim)
        V, F, *_ = ctx.b.arrays(); CACHE[key] = tris(V, F)
    return CACHE[key]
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
def euler(y): return turn(Z, y) if not isinstance(y, tuple) else turn(Z, y[2]) @ turn(Y, y[1]) @ turn(X, y[0])
def spot(fixed, part, n=0): return np.array([p for d, p, y in G.PARTS[fixed] if d == part][n], float)
D, W, DD = "door", "window", "double_door"
# frame: (opening width, height, type, sill, arch rise, trim)
CASES = {"PivotDoor_Stops": (1.12, 2.20, D, 0, 0, "stone"), "IronWarehouseDoor_Frame": (1.70, 2.18, DD, 0, 0, "stone"), "FrenchDoor_ArchedFrame": (1.15, 2.45, D, 0, .20, "stone"), "SlideKitchenWindow_Frame": (.80, .70, W, 1.10, 0, "stone"),
         "ArchedDisplayWindow": (2.30, 1.95, W, .50, 0, "none"), "SlimClerestory_Frame": (.55, 1.90, W, .60, .275, "stone"), "TallLeadedWindow": (.75, 2.10, W, .90, .375, "stone"), "BoxSashWindow_Frame": (.90, 1.10, W, .90, 0, "stone"), "FinBlind_Frame": (.90, 1.10, W, .90, 0, "stone"),
         "TwistGrille": (.90, 1.10, W, .90, 0, "stone"), "RowTransom_Frame": (1.12, .30, W, 2.35, 0, "none"), "SideLightDoor_Frame": (1.50, 2.20, DD, 0, 0, "stone"), "CartDoor_Frame": (2.50, 2.75, DD, 0, 0, "stone"), "FanLightDoor_Frame": (1.90, 2.70, DD, 0, .40, "stone"),
         "OffsetKitchenWindow_Frame": (1.10, 1.20, W, .95, 0, "stone"), "GlassCaseWindow": (2.60, 1.95, W, .55, 0, "none"), "BroadClerestory_Frame": (1.30, 2.30, W, .50, .45, "stone"), "SunriseLeadedWindow": (1.40, 2.50, W, .60, .50, "stone"), "TripleCasement_Frame": (1.40, 1.30, W, .90, 0, "stone"),
         "RayTransom_Frame": (1.90, .60, W, 2.20, .40, "stone"), "ShoulderedStoneFrame": (1.50, 2.75, DD, 0, .45, "none"), "SeatPortal": (2.50, 2.95, DD, 0, .35, "none")}
OVER = ("GlassCaseWindow", "ShoulderedStoneFrame", "SeatPortal")                              # built over or into the wall on purpose
EXTRA = {"FlatCarvedFrame": (1.12, 2.20, D, 0, 0, "none"), "PostHoodFrame": (1.90, 2.35, DD, 0, 0, "none"), "TelescopeDoor_Track": (1.80, 2.20, DD, 0, 0, "none"), "PartingDoor_Rail": (2.50, 2.75, DD, 0, 0, "none")}      # stand on the wall face
# moving mesh, fixed mesh, number in PARTS, axis, degrees
SWING = [("PivotDoor_Leaf", "PivotDoor_Stops", 0, Z, 105), ("IronWarehouseDoor_LeafWide", "IronWarehouseDoor_Frame", 0, Z, -110), ("IronWarehouseDoor_LeafNarrow", "IronWarehouseDoor_Frame", 0, Z, 110), ("FrenchDoor_LeafLeft", "FrenchDoor_ArchedFrame", 0, Z, 100), ("FrenchDoor_LeafRight", "FrenchDoor_ArchedFrame", 0, Z, -100),
         ("FlushHatch_Flap", "FlushHatch_Rim", 0, X, -78), ("SlideKitchenWindow_AwningShutter", "SlideKitchenWindow_Frame", 0, X, -50), ("SlimClerestory_TurnSash", "SlimClerestory_Frame", 0, Z, 80), ("PortLight_Leaf", "PortLight_Ring", 0, Z, -140), ("RoofLight_Sash", "RoofLight_Kerb", 0, X, -35), ("RowTransom_Sash", "RowTransom_Frame", 0, X, -40),
         ("SideLightDoor_Leaf", "SideLightDoor_Frame", 0, Z, -110), ("CartDoor_LeafLeft", "CartDoor_Frame", 0, Z, -105), ("CartDoor_LeafRight", "CartDoor_Frame", 0, Z, 105), ("CartDoor_Wicket", "CartDoor_Frame", 0, Z, 100), ("CartDoor_Wicket", "CartDoor_LeafRight", 0, Z, 100), ("FanLightDoor_Leaf", "FanLightDoor_Frame", 0, Z, -110), ("BarrelHatch_Lid", "BarrelHatch_Kerb", 0, Y, 78),
         ("OffsetKitchenWindow_Casement", "OffsetKitchenWindow_Frame", 0, Z, 95), ("OffsetKitchenWindow_ShutterLeft", "OffsetKitchenWindow_Frame", 0, Z, -176), ("OffsetKitchenWindow_ShutterRight", "OffsetKitchenWindow_Frame", 0, Z, 176), ("BroadClerestory_Vent", "BroadClerestory_Frame", 0, X, -30), ("BroadClerestory_Vent", "BroadClerestory_Frame", 1, X, -30),
         ("HalfRoundWindow_LeafLeft", "HalfRoundWindow_Frame", 0, Z, 82), ("HalfRoundWindow_LeafRight", "HalfRoundWindow_Frame", 0, Z, -82), ("TripleCasement_LeafLeft", "TripleCasement_Frame", 0, Z, -95), ("TripleCasement_LeafRight", "TripleCasement_Frame", 0, Z, 95), ("GlassRoofField_VentFlap", "GlassRoofField_Vented", 0, X, -35), ("RayTransom_Sash", "RayTransom_Frame", 0, X, -25),
         ("FlapShutter_PushFlap", "FlapShutter_Left", 0, X, -45), ("FlapShutter_PushFlap", "FlapShutter_Right", 0, X, -45), ("FinBlind_Fin", "FinBlind_Frame", 0, Z, 80), ("FinBlind_Fin", "FinBlind_Frame", 8, Z, -80)]
# moving mesh, fixed mesh, number, way, start relative to PARTS
SLIDE = [("SlideKitchenWindow_Sash", "SlideKitchenWindow_Frame", 0, (-.31, 0, 0), (0, 0, 0)), ("BoxSashWindow_Upper", "BoxSashWindow_Frame", 0, (0, 0, -.40), (0, 0, 0)), ("BoxSashWindow_Lower", "BoxSashWindow_Frame", 0, (0, 0, .36), (0, 0, 0)), ("TelescopeDoor_Leaf", "TelescopeDoor_Track", 0, (1.88, 0, 0), (-.40, 0, 0)), ("TelescopeDoor_Leaf", "TelescopeDoor_Track", 1, (.965, 0, 0), (-.40, 0, 0)),
         ("PartingDoor_LeafLeft", "PartingDoor_Rail", 0, (-1.30, 0, 0), (.35, 0, 0)), ("PartingDoor_LeafRight", "PartingDoor_Rail", 0, (1.30, 0, 0), (-.35, 0, 0)), ("PivotDoor_SpeakSlide", "PivotDoor_Leaf", None, (.27, 0, 0), None)]
# hanging shutters against the wall opening 0.90 x 1.10 or 1.40 x 1.30, with stone trim: mesh, opening width, height, side, degrees, height of the hinge point over HGZ
HANG = [("IronShutter_Left", .9, 1.1, -1, -176, 0), ("IronShutter_Right", .9, 1.1, 1, 176, 0), ("FoldShutter_LeftFirst", .9, 1.1, -1, 180, 0), ("FoldShutter_RightFirst", .9, 1.1, 1, -180, 0), ("FlapShutter_Left", 1.4, 1.3, -1, -176, 0), ("FlapShutter_Right", 1.4, 1.3, 1, 176, 0),
        ("QuarterShutter_LowerLeft", 1.4, 1.3, -1, -176, 0), ("QuarterShutter_LowerRight", 1.4, 1.3, 1, 176, 0), ("QuarterShutter_UpperLeft", 1.4, 1.3, -1, -176, "DLS"), ("QuarterShutter_UpperRight", 1.4, 1.3, 1, 176, "DLS")]
def groups(P, gap=.03):
    """Bunches of points: number, lowest and highest corner."""
    P = [np.array(p) for p in P]; out = []
    while P:
        g = [P.pop()]; k = 0
        while k < len(g):
            near = [i for i, q in enumerate(P) if np.abs(q - g[k]).max() < gap]; g += [P[i] for i in near]; [P.pop(i) for i in reversed(near)]; k += 1
        out.append((len(g), np.min(g, 0).round(3).tolist(), np.max(g, 0).round(3).tolist()))
    return sorted(out, key=lambda q: -q[0])[:6]
def pick(*names): return not ARG or any(a in n for a in ARG for n in names)
def main():
    rows, moves = [], []
    def note(d, on, what, res): moves.append(dict(mesh=d, on=on, move=what, contacts=res)); print(d, "on", on, what + ":", "free" if not res else res[:4], flush=True)
    for f, (w, h, kind, sill, rise, trim) in CASES.items():
        if not pick(f): continue
        at = np.array([0, 0, sill]); wl = opening(w, h, kind, sill, rise, trim); bw = tree([wl])[0]; bn = tree([opening(w, h, kind, sill, rise, "none")])[0]; fx = put(f, at); bf = tree([fx])[0]; g = {}; far = 4.; ys = [.02, .05, .105, .13, .15]
        for nm, d, P in (("left", (-1, 0, 0), [(0, y, sill + z) for y in ys for z in np.linspace(.12, h - rise - .12, 9)]), ("right", (1, 0, 0), [(0, y, sill + z) for y in ys for z in np.linspace(.12, h - rise - .12, 9)]), ("top", (0, 0, 1), [(x, y, sill + h * .6) for y in ys for x in np.linspace(-w * .3, w * .3, 7)]), ("bottom", (0, 0, -1), [(x, y, sill + h * .4) for y in ys for x in np.linspace(-w * .4, w * .4, 7)])):
            q = []
            for p in P:
                d_ = np.array(d, float); a = dist(bn, p, d); t = dist(bw, p, d); c = dist(bf, np.array(p) + d_ * far, -d_, far)
                if a is None or a > 2.4 or c is None: continue
                q.append((a - (far - c), (t if t is not None else a) - (far - c)))
            if q: q = np.array(q) * 1000; g[nm] = dict(opening_min=round(float(q[:, 0].min()), 1), trim_min=round(float(q[:, 1].min()), 1))
        cl = [fx] + [put(d, at + p, euler(8 if d == "FinBlind_Fin" else 0)) for d, p, y in G.PARTS.get(f, ()) if "Stay" not in d and "LinkBar" not in d]; ba = tree([wl] + cl)[0]; n = miss = 0; where = []; top = G.arc_fn(w / 2, sill + h - rise, rise) if rise else lambda x: 9.
        for x in np.arange(-w / 2 + .004, w / 2, .006):
            for z in np.arange(sill + .004, sill + h, .008):
                if z > top(x) - .004: continue
                n += 1
                if dist(ba, (x, -1.5, z), (0, 1, 0), 4.) is None: miss += 1; where.append((round(float(x), 3), round(float(z - sill), 3)))
        wg = groups(where) if len(where) < 3000 else [(len(where), "open on purpose")]; c = cuts(tree([fx]), tree([wl]), np.zeros(3), Z, 0.) if f not in OVER else []; c = c[(abs(c[:, 0]) < w / 2 - .001) & (c[:, 1] < .160) & (c[:, 2] > sill + .03) & (c[:, 2] < sill + h)] if len(c) else c; hit = [len(c)] + ([np.round(c.min(0) - at, 3).tolist(), np.round(c.max(0) - at, 3).tolist()] if len(c) else [])
        e = dict(mesh=f, opening_m=[w, h, rise], gaps_mm=g, rays=n, through=miss, through_at=wg, frame_wall_contacts=hit); rows.append(e); s = lambda k: " / ".join(str(g[q][k]) if q in g else "-" for q in ("left", "right", "top", "bottom")); print(f"| {f} | {w:.2f} x {h:.2f}{f', rise {rise}' if rise else ''} | {s('opening_min')} | {s('trim_min')} | {miss} of {n} |", "contacts", hit, wg, flush=True)
    def sweep_(d, fixed, at, ax, deg, on, near=.03, n=24):
        bt = tree(fixed); V, T = load(d); res = []
        for k in np.linspace(0, deg, n):
            c = cuts(tree([(V @ turn(ax, k).T + at, T)]), bt, at, ax, near)
            if len(c): res.append((round(float(k)), len(c), np.round((c - at).min(0), 3).tolist(), np.round((c - at).max(0), 3).tolist()))
        note(d, on, f"0 to {deg} degrees", res)
    def around(f):
        if f in CASES or f in EXTRA: w, h, kind, sill, rise, trim = (CASES.get(f) or EXTRA[f]); at = np.array([0, 0, sill]); return at, [opening(w, h, kind, sill, rise, trim), put(f, at)]
        return np.zeros(3), [put(f)]
    for d, f, n, ax, deg in SWING:
        if pick(d, f): at, fx = around(f); sweep_(d, fx, at + spot(f, d, n), ax, deg, f)
    for d, f, n, way, back in SLIDE:
        if not pick(d, f): continue
        at, fx = around(f); p = at + (spot(f, d, n) + back if n is not None else spot("PivotDoor_Stops", d) - spot("PivotDoor_Stops", "PivotDoor_Leaf")); bt = tree(fx); V, T = load(d); res = []
        for k in np.linspace(0, 1, 16):
            c = cuts(tree([(V + p + np.array(way) * k, T)]), bt, p, X, 0)
            if len(c): res.append((round(float(k), 2), len(c), np.round((c - p).min(0), 3).tolist(), np.round((c - p).max(0), 3).tolist()))
        note(d, f, f"slides {way} m", res)
    for d, w, h, sg, deg, up in HANG:
        if pick(d): up = getattr(G, up) if isinstance(up, str) else up; sweep_(d, [opening(w, h, W, .9, 0, "stone")], np.array([sg * (w / 2 + G.HGX), G.HGY, .9 + G.HGZ + up]), Z, deg, f"wall opening {w:.2f} x {h:.2f} m", .036)
    for f, (w, h, kind, sill, rise, trim) in EXTRA.items():
        if pick(f): V = put(f)[0]; c = cuts(tree([put(f)]), tree([opening(w, h, kind, sill, rise, "none")]), np.zeros(3), Z, 0.); note(f, "wall face", "rests on it", [(len(c), np.round(c.min(0), 3).tolist(), np.round(c.max(0), 3).tolist())] if len(c) else [])
    if pick("FinBlind_LinkBar"):                            # nine fins, bar and neighbours at several angles
        res = []; F = [p for d, p, y in G.PARTS["FinBlind_Frame"] if d == "FinBlind_Fin"]
        for a in (-80, -40, -8, 8, 40, 80):
            fs = [put("FinBlind_Fin", p, turn(Z, a)) for p in F]; c = sum(len(cuts(tree([fs[i]]), tree([fs[i + 1]]), np.zeros(3), Z, 0)) for i in range(8)); m = math.radians(a); v = np.array([-G.VFR * math.sin(m), G.VFY + G.VFR * math.cos(m), G.VFZ[0] + .040]); q = cuts(tree([put("FinBlind_LinkBar", v)]), tree([put("FinBlind_Frame")]), np.zeros(3), Z, 0); res += [(a, c, len(q))] if c or len(q) else []
        note("FinBlind set", "FinBlind_Frame", "fins against each other, bar against the frame at -80 to 80 degrees", res)
    if not ARG: json.dump(dict(test="fit_test.py", wall="wall() and surround() of orra_arch_parts.py, plaster 0.30 m", frames=rows, moving=moves), open(f"{HERE}/validation/fit_report.json", "w"), indent=1)
if __name__ == "__main__": main()
