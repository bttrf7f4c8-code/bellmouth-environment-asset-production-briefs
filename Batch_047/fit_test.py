#!/usr/bin/env python3
"""Puts every frame into a wall opening built with the wall code of Batch_005 and moves every moving part through its range.     python fit_test.py [text ...]      Needs bpy.

1. gaps between frame and opening (rays against the plain reveal and against the stone trim), 2. rays that pass through the closed set, 3. moving parts: where do they cut the fixed
part, the wall or a neighbour more than 3 cm away from the hinge line (knuckle and pin may touch)? Works on the finished FBX files, or on fresh meshes with FIT_BUFFERS=1.
Pairs of leaves, boards and bars are also tested against each other. Writes validation/fit_report.json when run without a filter."""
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
CASES = {"CourtDoor_Frame": (1.16, 2.24, D, 0, 0, "none"), "SlattedYardDoor_Frame": (2.04, 2.64, DD, 0, 0, "none"), "TiledArchDoor_Frame": (1.24, 2.44, D, 0, .34, "none"), "GlazedSlidingDoor_Frame": (2.20, 2.50, DD, 0, 0, "none"), "ServingWindow_Frame": (.94, .86, W, 1.10, 0, "none"),
         "LatticeClerestory": (.66, 2.24, W, .60, 0, "none"), "BranchLeadedWindow": (1.14, 1.74, W, .80, .36, "none"), "InwardCasement_Frame": (1.04, 1.34, W, .90, 0, "none"), "FretTransom_Frame": (1.16, .44, W, 2.30, 0, "none"),
         "StormDoor_Frame": (1.20, 2.26, D, 0, 0, "none"), "SeaGateDoors_Frame": (2.30, 2.80, DD, 0, 0, "none"), "SprayArchDoor_Frame": (1.10, 2.36, D, 0, .50, "none"), "HauledShutter_Window": (.80, .90, W, 1.00, 0, "none"), "StormBoardShop_Window": (2.44, 1.90, W, .60, 0, "none"), "FinnedClerestory": (.70, 2.20, W, .60, 0, "none"),
         "GuardedLeadedWindow": (1.00, 1.70, W, .80, .30, "stone"), "StormCasement_Window": (1.00, 1.40, W, .90, 0, "none"), "CopperLouver_Frame": (1.00, 1.20, W, .90, 0, "none"), "HoodedTransom_Frame": (1.20, .46, W, 2.30, 0, "none"),
         "PatchedPlankDoor_Frame": (1.12, 2.24, D, 0, 0, "stone"), "MendedWarehouseDoor_Frame": (2.00, 2.50, DD, 0, 0, "none"), "RestoredArchDoor_Frame": (1.20, 2.40, D, 0, .26, "stone"), "ResizedKitchenWindow_Frame": (.90, .90, W, 1.00, 0, "none"), "ReglazedDisplay": (2.44, 1.90, W, .60, 0, "none"), "SplintedClerestory": (.74, 2.10, W, .60, 0, "none"),
         "MixedLeadedWindow": (1.10, 1.70, W, .80, .36, "none"), "MendedCasement_Frame": (1.04, 1.34, W, .90, 0, "none"), "MendedBlind_Frame": (1.00, 1.30, W, .90, 0, "none"), "RehungTransom_Frame": (1.20, .46, W, 2.30, 0, "none")}
OVER = ("ResizedKitchenWindow_Frame", "MixedLeadedWindow")                                # sill stones let into the wall on purpose
EXTRA = {"TrellisFrame": (1.16, 2.24, D, 0, 0, "none"), "RopeCarvedFrame": (1.16, 2.24, D, 0, 0, "none"), "SplicedCarvedFrame": (1.16, 2.24, D, 0, 0, "none"), "ClinkerSlider_Track": (1.30, 2.30, D, 0, 0, "none"), "HalfRebuiltSlider_Track": (2.00, 2.50, DD, 0, 0, "none"), "PushOutLouver_Head": (.94, 1.24, W, .90, 0, "none"),
         "ClimberGrille": (1.10, 1.40, W, .90, 0, "none"), "BasketGrille": (1.00, 1.30, W, .90, 0, "none"), "CollaredGrille": (1.00, 1.30, W, .90, 0, "none")}      # stand on the wall face
KY = tuple(G.KFR[1][:, 1])
# moving mesh, fixed mesh, number in PARTS, axis, degrees, position at 0 degrees (turned about X)
SWING = [("CourtDoor_LowerLeaf", "CourtDoor_Frame", 0, Z, -110), ("CourtDoor_UpperLeaf", "CourtDoor_Frame", 0, Z, -125), ("SlattedYardDoor_LeafLeft", "SlattedYardDoor_Frame", 0, Z, -105), ("SlattedYardDoor_LeafRight", "SlattedYardDoor_Frame", 0, Z, 105), ("TiledArchDoor_Leaf", "TiledArchDoor_Frame", 0, Z, 100), ("BenchHatch_Lid", "BenchHatch_Box", 0, X, -62),
         ("ServingWindow_Counter", "ServingWindow_Frame", 0, X, 88), ("ServingWindow_ShutterLeft", "ServingWindow_Frame", 0, Z, -174), ("ServingWindow_ShutterRight", "ServingWindow_Frame", 0, Z, 174), ("FoldingShopWindow_FirstLeaf", "FoldingShopWindow_Frame", 0, Z, -90), ("InwardCasement_LeafLeft", "InwardCasement_Frame", 0, Z, 110), ("InwardCasement_LeafRight", "InwardCasement_Frame", 0, Z, -110),
         ("PushOutLouver_Screen", "PushOutLouver_Head", 0, X, -35), ("RoofLantern_Flap", "RoofLantern_Body", 0, X, -50), ("FretTransom_TurnPanel", "FretTransom_Frame", 0, Z, 90),
         ("StormDoor_Leaf", "StormDoor_Frame", 0, Z, -110), ("SeaGateDoors_LeafLeft", "SeaGateDoors_Frame", 0, Z, -118), ("SeaGateDoors_LeafRight", "SeaGateDoors_Frame", 0, Z, 118), ("SprayArchDoor_Leaf", "SprayArchDoor_Frame", 0, Z, -95), ("DeadlightWindow_Lid", "DeadlightWindow_Ring", 0, Z, -165), ("StormCasement_StormSash", "StormCasement_Window", 0, X, -30),
         ("CopperLouver_Blade", "CopperLouver_Frame", 0, X, -75), ("CopperLouver_Blade", "CopperLouver_Frame", 5, X, -75), ("HoodedTransom_Flap", "HoodedTransom_Frame", 0, X, -25),
         ("PatchedPlankDoor_Leaf", "PatchedPlankDoor_Frame", 0, Z, -110), ("MendedWarehouseDoor_LeafLeft", "MendedWarehouseDoor_Frame", 0, Z, -105), ("MendedWarehouseDoor_LeafRight", "MendedWarehouseDoor_Frame", 0, Z, 105), ("RestoredArchDoor_Leaf", "RestoredArchDoor_Frame", 0, Z, 100), ("ReboardedHatch_LeafLeft", "ReboardedHatch_Kerb", 0, KY, -100, G.KDEG), ("ReboardedHatch_LeafRight", "ReboardedHatch_Kerb", 0, KY, 100, G.KDEG),
         ("ResizedKitchenWindow_LeafOld", "ResizedKitchenWindow_Frame", 0, Z, -95), ("ResizedKitchenWindow_LeafNew", "ResizedKitchenWindow_Frame", 0, Z, 95), ("MendedCasement_LeafOld", "MendedCasement_Frame", 0, Z, -95), ("MendedCasement_LeafOther", "MendedCasement_Frame", 0, Z, 95), ("MendedBlind_BladeOld", "MendedBlind_Frame", 0, X, -80), ("MendedBlind_BladeNew", "MendedBlind_Frame", 0, X, -80), ("RehungTransom_Sash", "RehungTransom_Frame", 0, X, -35)]
# moving mesh, fixed mesh, number, way, start relative to PARTS
SLIDE = [("GlazedSlidingDoor_Leaf", "GlazedSlidingDoor_Frame", 0, (2 * G.GI - G.GLW, 0, 0), (-.42, 0, 0)), ("GlazedSlidingDoor_Leaf", "GlazedSlidingDoor_Frame", 1, (-2 * G.GI + G.GLW, 0, 0), (0, 0, 0)), ("ClinkerSlider_Leaf", "ClinkerSlider_Track", 0, (1.50, 0, 0), (-.36, 0, 0)), ("HalfRebuiltSlider_Leaf", "HalfRebuiltSlider_Track", 0, (2.15, 0, 0), (-.55, 0, 0)),
         ("HauledShutter_Leaf", "HauledShutter_Window", 0, (0, 0, G.RSH + .03), (0, 0, -.62)), ("StormBoardShop_Board", "StormBoardShop_Window", 0, (.058, 0, 0), (0, 0, 0)), ("StormBoardShop_Board", "StormBoardShop_Window", 1, (.058, 0, 0), (0, 0, G.UBH)), ("SeaGateDoors_FloodBoard", "SeaGateDoors_Frame", 0, (0, 0, 1.2), (0, 0, 0))]
# hanging shutters against the bare wall opening: mesh, opening width, height, side, degrees, height of the hinge point over HGZ, rise
HANG = [("ArchedLouverPair_Left", 1.04, 1.44, -1, -174, 0, .26), ("ArchedLouverPair_Right", 1.04, 1.44, 1, 174, 0, .26), ("PiercedShutter_Left", .94, 1.24, -1, -170, 0, 0), ("PiercedShutter_Right", .94, 1.24, 1, 170, 0, 0), ("StormShutterPair_Left", 1.0, 1.4, -1, -176, 0, 0), ("StormShutterPair_Right", 1.0, 1.4, 1, 176, 0, 0), ("BarredShutter_Left", 1.0, 1.3, -1, -170, 0, 0), ("BarredShutter_Right", 1.0, 1.3, 1, 170, 0, 0),
        ("OddShutterPair_Left", 1.0, 1.3, -1, -176, 0, 0), ("OddShutterPair_Right", 1.0, 1.3, 1, 176, 0, 0), ("SplintedShutterPair_Left", 1.0, 1.4, -1, -170, 0, 0), ("SplintedShutterPair_Right", 1.0, 1.4, 1, 170, 0, 0)]
# neighbours in the closed position: where do they run into each other? (first mesh carries PARTS)
CLOSED = ["CourtDoor_Frame", "SlattedYardDoor_Frame", "BenchHatch_Box", "GlazedSlidingDoor_Frame", "InwardCasement_Frame", "ArchedLouverPair_Left", "PiercedShutter_Left", "SeaGateDoors_Frame", "StormBoardShop_Window", "StormShutterPair_Left", "BarredShutter_Left", "CopperLouver_Frame", "MendedWarehouseDoor_Frame", "ReboardedHatch_Kerb", "ResizedKitchenWindow_Frame", "MendedCasement_Frame", "OddShutterPair_Left", "SplintedShutterPair_Left", "MendedBlind_Frame"]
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
        cl = [fx] + [put(d, at + p, euler((-8, 0, 0) if "Blade" in d else (G.KDEG, 0, 0) if d.startswith("ReboardedHatch") else 0)) for d, p, y in G.PARTS.get(f, ()) if "Prop" not in d and "Link" not in d]; ba = tree([wl] + cl)[0]; n = miss = 0; where = []; top = G.arc_fn(w / 2, sill + h - rise, rise) if rise else lambda x: 9.
        for x in np.arange(-w / 2 + .004, w / 2, .006):
            for z in np.arange(sill + .004, sill + h, .008):
                if z > top(x) - .004: continue
                n += 1
                if dist(ba, (x, -1.5, z), (0, 1, 0), 4.) is None: miss += 1; where.append((round(float(x), 3), round(float(z - sill), 3)))
        wg = groups(where) if len(where) < 3000 else [(len(where), "open on purpose")]; c = cuts(tree([fx]), tree([wl]), np.zeros(3), Z, 0.) if f not in OVER else []; c = c[(abs(c[:, 0]) < w / 2 - .001) & (c[:, 1] < .160) & (c[:, 2] > sill + .03) & (c[:, 2] < sill + h)] if len(c) else c; hit = [len(c)] + ([np.round(c.min(0) - at, 3).tolist(), np.round(c.max(0) - at, 3).tolist()] if len(c) else [])
        e = dict(mesh=f, opening_m=[w, h, rise], gaps_mm=g, rays=n, through=miss, through_at=wg, frame_wall_contacts=hit); rows.append(e); s = lambda k: " / ".join(str(g[q][k]) if q in g else "-" for q in ("left", "right", "top", "bottom")); print(f"| {f} | {w:.2f} x {h:.2f}{f', rise {rise}' if rise else ''} | {s('opening_min')} | {s('trim_min')} | {miss} of {n} |", "contacts", hit, wg, flush=True)
    def sweep_(d, fixed, at, ax, deg, on, near=.03, n=24, r0=0.):
        bt = tree(fixed); V, T = load(d); V = V @ turn(X, r0).T; res = []
        for k in np.linspace(0, deg, n):
            c = cuts(tree([(V @ turn(ax, k).T + at, T)]), bt, at, ax, near)
            if len(c): res.append((round(float(k)), len(c), np.round((c - at).min(0), 3).tolist(), np.round((c - at).max(0), 3).tolist()))
        note(d, on, f"0 to {deg} degrees", res)
    def around(f):
        if f in CASES or f in EXTRA: w, h, kind, sill, rise, trim = (CASES.get(f) or EXTRA[f]); at = np.array([0, 0, sill]); return at, [opening(w, h, kind, sill, rise, trim), put(f, at)]
        return np.zeros(3), [put(f)]
    for d, f, n, ax, deg, *r0 in SWING:
        if pick(d, f): at, fx = around(f); sweep_(d, fx, at + spot(f, d, n), ax, deg, f, r0=(r0 or [0.])[0])
    for d, f, n, way, back in SLIDE:
        if not pick(d, f): continue
        at, fx = around(f); p = at + (spot(f, d, n) + back); bt = tree(fx); V, T = load(d); res = []
        for k in np.linspace(0, 1, 16):
            c = cuts(tree([(V + p + np.array(way) * k, T)]), bt, p, X, 0)
            if len(c): res.append((round(float(k), 2), len(c), np.round((c - p).min(0), 3).tolist(), np.round((c - p).max(0), 3).tolist()))
        note(d, f, f"slides {way} m", res)
    for d, w, h, sg, deg, up, rise in HANG:
        if pick(d): up = getattr(G, up) if isinstance(up, str) else up; sweep_(d, [opening(w, h, W, .9, rise, "none")], np.array([sg * (w / 2 + G.HGX), G.HGY, .9 + G.HGZ + up]), Z, deg, f"wall opening {w:.2f} x {h:.2f} m", .036)
    for f, (w, h, kind, sill, rise, trim) in EXTRA.items():
        if pick(f): V = put(f)[0]; c = cuts(tree([put(f)]), tree([opening(w, h, kind, sill, rise, "none")]), np.zeros(3), Z, 0.); note(f, "wall face", "rests on it", [(len(c), np.round(c.min(0), 3).tolist(), np.round(c.max(0), 3).tolist())] if len(c) else [])
    for f in CLOSED:
        if not pick(f): continue
        L = [(d, put(d, p, euler((G.KDEG, 0, 0) if d.startswith("ReboardedHatch") else 0))) for d, p, y in G.PARTS[f] if "Link" not in d]; L = [q for i, q in enumerate(L) if not (f == "CourtDoor_Frame" and i > 1)]; res = []
        if "Frame" not in f and "Window" not in f and "Box" not in f and "Kerb" not in f: L = [(f, put(f))] + L
        if f == "GlazedSlidingDoor_Frame": L = [(d, (V - ((.42 if i == 0 else 0), 0, 0), T)) for i, (d, (V, T)) in enumerate(L)]
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                if min((L[i][1][0].max(0) - L[j][1][0].min(0)).min(), (L[j][1][0].max(0) - L[i][1][0].min(0)).min()) < -.001: continue
                c = cuts(tree([L[i][1]]), tree([L[j][1]]), np.zeros(3), Z, 0)
                if len(c): res.append((L[i][0].split("_")[1] + " x " + L[j][0].split("_")[1], len(c), np.round(c.min(0), 3).tolist(), np.round(c.max(0), 3).tolist()))
        note(f, f, "parts against each other, closed", res)
    if not ARG: json.dump(dict(test="fit_test.py", wall="wall() and surround() of orra_arch_parts.py, plaster 0.30 m", frames=rows, moving=moves), open(f"{HERE}/validation/fit_report.json", "w"), indent=1)
if __name__ == "__main__": main()
