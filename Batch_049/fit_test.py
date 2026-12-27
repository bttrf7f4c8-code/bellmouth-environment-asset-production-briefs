#!/usr/bin/env python3
"""Tests of Batch_049 with the finished FBX files, or with fresh meshes when FIT_BUFFERS=1.     python fit_test.py [text ...]      Needs bpy.

1. moving parts: does a leaf, flap, board or shutter cut the fixed parts of its set more than 3 cm away from its hinge line (knuckle and pin may touch)?
2. props and hanging parts: do they touch what they hold or hang on?      3. joints: does a pier (1576, 2076, 2576) at the end of a bay cut something that stands out from the wall?
4. rays straight through every closed front: gaps?      5. clear widths of the doors and the lowest points over the street.
6. walk: does a body of 0.68 x 1.92 m get from the street through the open doors to a house floor? Once against the collision hulls, once against the visible faces.
Writes validation/fit_report.json when run without a filter. All angles are Blender angles (yaw in Unreal has the opposite sign)."""
import json, math, os, sys
ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import intersect_ray_tri
import generator as G, orra_core as core
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "tools", "Q_walk_check")); import walk_check as WALK
BUF = os.environ.get("FIT_BUFFERS"); CACHE = {}; X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); PARTS = G.PARTS; STREET = -.15
def manifest(folder): p = f"{folder}/manifest.json"; return {a["name"].split("_", 1)[1]: a for a in json.load(open(p))["assets"]} if os.path.exists(p) else {}
MAN = manifest(HERE)
def tris(V, F): q = F[:, 3] >= 0; return V, np.vstack([F[:, :3], F[q][:, [0, 2, 3]]])
def load(desc):
    if desc not in CACHE:
        if BUF: it = next(i for i in G.B.items if i["desc"] == desc); d = it["fn"](core.key_seed(core.catalog_ids(it["num"])[0], desc), **it["kw"]); V, F, *_ = d["buf"].arrays(); CACHE[desc] = tris(V, F)
        else:
            f, m = HERE, MAN[desc]; bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{f}/{m['files']['fbx']}", use_custom_normals=False)
            o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); me = o.data; me.calc_loop_triangles(); M = np.array(o.matrix_world); CACHE[desc] = (np.array([v.co[:] for v in me.vertices]) @ M[:3, :3].T + M[:3, 3], np.array([t.vertices[:] for t in me.loop_triangles]))
    return CACHE[desc]
HULLS = {}
def hull(desc):
    """Collision hulls of one mesh."""
    if desc not in HULLS: d = WALK.load(f"{HERE}/{MAN[desc]['files']['fbx']}")["hulls"]; HULLS[desc] = d and (d[0], d[1])
    return HULLS[desc]
def turn(axis, deg):
    a = np.asarray(axis, float); a = a / np.linalg.norm(a); t = math.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
def euler(y): return turn(Z, y) if not isinstance(y, tuple) else turn(Z, y[2]) @ turn(Y, y[1]) @ turn(X, y[0])
def tree(ms): off = np.cumsum([0] + [len(v) for v, t in ms]); V = np.concatenate([v for v, t in ms]); T = np.concatenate([t + o for (v, t), o in zip(ms, off)]); return BVHTree.FromPolygons([tuple(p) for p in V], [tuple(int(i) for i in t) for t in T]), V, T
def put(desc, at=(0, 0, 0), R=np.eye(3)): V, T = load(desc); return V @ np.asarray(R).T + np.asarray(at, float), T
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
def groups(P, gap=.05, most=6):
    P = [np.array(p) for p in P]; out = []
    while P:
        g = [P.pop()]; k = 0
        while k < len(g):
            near = [i for i, q in enumerate(P) if np.abs(q - g[k]).max() < gap]; g += [P[i] for i in near]; [P.pop(i) for i in reversed(near)]; k += 1
        out.append((len(g), np.min(g, 0).round(3).tolist(), np.max(g, 0).round(3).tolist()))
    return sorted(out, key=lambda q: -q[0])[:most]
# moving mesh, set, number in PARTS, axis, from, to (degrees); angles count from the closed position
SWING = [("SailArcade_DoorLeaf", "SailArcade_Front", 0, Z, 0, -100), ("PantryArcade_Wicket", "PantryArcade_Front", 0, Z, 0, 100), ("HerbArcade_DoorLeaf", "HerbArcade_Front", 0, Z, 0, -100), ("TailorArcade_DoorLeaf", "TailorArcade_Front", 0, Z, 0, 88),
         ("TeaArcade_DoorLeaf", "TeaArcade_Front", 0, Z, 0, 100), ("PotteryArcade_DoorLeaf", "PotteryArcade_Front", 0, Z, 0, -100), ("JoinerArcade_TurnPanel", "JoinerArcade_Front", 0, Z, 0, -90), ("JoinerArcade_TurnPanel", "JoinerArcade_Front", 1, Z, 0, 90),
         *[("CoopArcade_BinLid", "CoopArcade_Counter", k, X, 0, -50) for k in range(3)],
         ("SailQuay_DoorLeaf", "SailQuay_Front", 0, Z, 0, -88), ("StoreQuay_DoorLeaf", "StoreQuay_Front", 0, Z, 0, -92), ("StoreQuay_Flap", "StoreQuay_Front", 0, X, 0, -75), ("StoreQuay_Flap", "StoreQuay_Front", 1, X, 0, -75), ("BreadStorm_Leaf", "BreadStorm_Frame", 0, Z, 0, -90),
         ("HerbQuay_DoorLeaf", "HerbQuay_Front", 0, Z, 0, -100), ("TailorQuay_DoorLeaf", "TailorQuay_Front", 0, Z, 0, -100), ("TeaQuay_DoorLeaf", "TeaQuay_Front", 0, Z, 0, 88), ("PotteryQuay_DoorLeaf", "PotteryQuay_Front", 0, Z, 0, -100),
         ("RepairDeckhouse_Flap", "RepairDeckhouse_Body", 0, X, 0, -84), ("JoinerQuay_GateLeft", "JoinerQuay_Front", 0, Z, 0, -95), ("JoinerQuay_GateRight", "JoinerQuay_Front", 0, Z, 0, 95), ("SeaCase_Shutter", "SeaCase_Body", 0, Z, 0, -100), ("SeaCase_Shutter", "SeaCase_Body", 1, Z, 0, 100),
         ("SailMended_DoorLeaf", "SailMended_Front", 0, Z, 0, -100), ("StoreMended_DoorLeaf", "StoreMended_Front", 0, Z, 0, -100), ("BreadMended_Leaf", "BreadMended_Frame", 0, Z, 0, 178), ("HerbMended_DoorLeaf", "HerbMended_Front", 0, Z, 0, -100),
         ("TailorMended_DoorLeaf", "TailorMended_Front", 0, Z, 0, 100), ("FishMended_Gate", "FishMended_Front", 0, Z, 0, 100), ("TeaMended_DoorLeaf", "TeaMended_Front", 0, Z, 0, 100), ("PotteryMended_DoorLeaf", "PotteryMended_Front", 0, Z, 0, -100),
         ("RepairWagon_Flap", "RepairWagon_Body", 0, X, 0, -100), ("JoinerMended_GateLeaf", "JoinerMended_Front", 0, Z, 0, 88), ("CoopMended_Flap", "CoopMended_Counter", 0, Y, 0, -100), ("SignalArm_Arm", "SignalArm_Lamp", 0, Y, 0, -42)]
# moving mesh, set, number, start (added to the place in PARTS), way in metres
SLIDE = [("BreadCase_SlidingPane", "BreadCase_Bench", 0, (0, 0, 0), (.700, 0, 0)), ("BreadCase_SlidingPane", "BreadCase_Bench", 1, (0, 0, 0), (-.700, 0, 0)), ("TeaArcade_Sash", "TeaArcade_Front", 0, (0, 0, 0), (0, 0, .62)), ("TeaArcade_Sash", "TeaArcade_Front", 1, (0, 0, -.55), (0, 0, .62)),
         ("RepairCabin_DropSash", "RepairCabin_Body", 0, (0, 0, .624), (0, 0, -.84)), ("FishQuay_StormDoor", "FishQuay_Front", 0, (0, 0, 0), (2.24, 0, 0)), ("SignalBall_Ball", "SignalBall_Iron", 0, (0, 0, 0), (0, 0, -.438))]
BASE0 = {"JoinerArcade_TurnPanel", "CoopArcade_BinLid", "StoreQuay_Flap", "RepairDeckhouse_Flap", "JoinerQuay_GateRight", "BreadMended_Leaf", "RepairWagon_Flap", "JoinerMended_GateLeaf", "SignalArm_Arm"}          # shown open in PARTS; the test starts from 0
FLIP = {("SeaCase_Shutter", 1): turn(Y, 180)}              # the right shutter is the left one turned round
MOVE = {q[0] for q in SWING + SLIDE}; LOOSE = {"TeaMended_DoorBench", "PotteryArcade_Ware", "PotteryMended_Ware", "FishQuay_Catch", "FishQuay_StormDoor"}   # not in the way of the walk: movable goods, and the storm door that is slid past the bay end or taken off by day
BAYS = {**{n: 4. for n in ("SailArcade_Front", "PantryArcade_Front", "HerbArcade_Front", "TailorArcade_Front", "FishArcade_Front", "TeaArcade_Front", "PotteryArcade_Front", "JoinerArcade_Front")}, **{n: 5. for n in ("SailQuay_Front", "StoreQuay_Front", "HerbQuay_Front", "TailorQuay_Front", "FishQuay_Front", "TeaQuay_Front",
        "PotteryQuay_Front", "JoinerQuay_Front")}, **{n: 4. for n in ("SailMended_Front", "StoreMended_Front", "HerbMended_Front", "TailorMended_Front", "FishMended_Front", "TeaMended_Front", "PotteryMended_Front", "JoinerMended_Front")}}
PIERS = {"Arcade": ("ArcadePier_Respond",), "Quay": ("QuayPier_Battered",), "Mended": ("MendedPilaster_Brick", "MendedPilaster_Banded")}
def doors():
    """Front, middle and depth of every door opening, taken from the leaves."""
    out = []
    for d, f, n, ax, a, c in SWING:
        if ax != Z or f not in BAYS or not any(k in d for k in ("Door", "Wicket", "Gate")): continue
        p, _ = spot(f, d, n); V = load(d)[0]; out.append((f, float(p[0] + (V[:, 0].min() + V[:, 0].max()) / 2), float(p[1])) if "JoinerQuay" not in f else (f, 2.18, 0.))
    return list(dict.fromkeys(out))
def spot(fixed, part, n=0): return [(np.array(p, float), y) for d, p, y in PARTS[fixed] if d == part][n]
def still(front, skip=()): return [put(front)] + [put(d, p, euler(y)) for d, p, y in PARTS.get(front, ()) if d not in MOVE | LOOSE | set(skip)]
def pick(*names): return not ARG or any(a in n for a in ARG for n in names)
def main():
    out = {k: [] for k in ("moving", "contact", "joints", "through", "doors", "clear", "walk")}
    def note(kind, **k): out[kind].append(k); print(kind, *[f"{q}={v}" for q, v in k.items()], flush=True)
    for d, f, n, ax, a, c in SWING:
        if not pick(d, f): continue
        at, y = spot(f, d, n); base = FLIP.get((d, n), np.eye(3)); bt = tree(still(f)); V, T = load(d); res = []
        for k in np.linspace(a, c, 24):
            q = cuts(tree([(V @ (turn(ax, k) @ base).T + at, T)]), bt, at, ax, .03)
            if len(q): res.append((round(float(k)), len(q), np.round((q - at).min(0), 3).tolist(), np.round((q - at).max(0), 3).tolist()))
        note("moving", mesh=d, on=f, n=n, move=f"{a} to {c} degrees", contacts=res if len(res) < 6 or not ARG else res[:3] + res[-3:])
    for d, f, n, start, way in SLIDE:
        if not pick(d, f): continue
        p, _ = spot(f, d, n); p = p + np.array(start); bt = tree(still(f)); V, T = load(d); res = []
        for k in np.linspace(0, 1, 16):
            q = cuts(tree([(V + p + np.array(way) * k, T)]), bt)
            if len(q): res.append((round(float(k), 2), len(q), np.round((q - p).min(0), 3).tolist(), np.round((q - p).max(0), 3).tolist()))
        note("moving", mesh=d, on=f, n=n, move=f"slides {way} m", contacts=res)
    def gap(a, b):                                          # smallest distance between two placed meshes, 0 = they touch
        A, B = tree([a]), tree([b]); return 0. if A[0].overlap(B[0]) else round(min(min(B[0].find_nearest(Vector(p))[3] for p in a[0]), min(A[0].find_nearest(Vector(p))[3] for p in b[0][::max(1, len(b[0]) // 4000)])), 4)
    for a, b, at in (("CeilingSign_BoardOval", "CeilingSign_Yoke", None), ("SparSign_BoardRound", "SparSign_Bracket", None), ("SparSign_BoardTail", "SparSign_Bracket", "SparSign_BoardRound"), ("KneeSign_BoardCask", "KneeSign_Bracket", None), ("KneeSign_BoardKeys", "KneeSign_Bracket", "KneeSign_BoardCask"),
                     ("SignalBall_Lantern", "SignalBall_Iron", None), ("CoopArcade_BeamScale", "CoopArcade_Counter", None), ("FoldHood_ClothOut", "FoldHood_Irons", None), ("FoldHood_ClothIn", "FoldHood_Irons", None), ("SlideShade_ClothOut", "SlideShade_Frame", None), ("SlideShade_ClothIn", "SlideShade_Frame", None),
                     ("ArcadeBlind_ClothDown", "ArcadeBlind_Head", None), ("ArcadeBlind_ClothUp", "ArcadeBlind_Head", None), ("BellLamp_CopperBell", "BellLamp_Lantern", None), ("RackCase_Goods", "RackCase_Body", None), ("SeaCase_Goods", "SeaCase_Body", None), ("PierCase_Goods", "PierCase_Cabinet", None),
                     ("PatchBooth_Goods", "PatchBooth", None), ("FishMended_Catch", "FishMended_Front", None), ("FishQuay_Catch", "FishQuay_Front", None), ("FishArcade_Catch", "FishArcade_Front", None), ("BreadCase_Bread", "BreadCase_Bench", None), ("PantryArcade_GoodsWall", "PantryArcade_Front", None),
                     ("ArcadeBooth_Goods", "ArcadeBooth_Counter", (0, 0, .775)), ("TeaMended_DoorBench", "TeaMended_Front", None)):
        if not pick(a, b, "contact"): continue
        p, y = (np.zeros(3), 0) if a in ("FoldHood_ClothIn", "SlideShade_ClothIn", "ArcadeBlind_ClothUp") else (np.array(at), 0) if isinstance(at, tuple) else spot(b, at or a); m = put(a, p, euler(y)); fx = put(b); g = gap(m, fx); q = cuts(tree([m]), tree([fx])); note("contact", what=f"{a} on {b}", gap_m=g, cuts=len(q), at=groups(q, most=4))
    for f, L in BAYS.items():
        if not pick(f, "joints"): continue
        fx = tree(still(f))
        for p in next(v for k, v in PIERS.items() if k in f):
            q = np.vstack([cuts(tree([put(p, (x, 0, 0))]), fx) for x in ((-.25, L + .25) if "Quay" in p else (0., L))]); q = q[(q[:, 1] < -.06) & (q[:, 2] > .02)]; note("joints", front=f, pilaster=p, cuts_in_front_of_wall=len(q), at=groups(q))
    for f, L in BAYS.items():
        if not pick(f, "through"): continue
        P = []
        for d, p, y in PARTS.get(f, ()):
            if d in LOOSE: continue
            p = np.array(p, float); s = [q for q in SWING if q[0] == d]; sl = [q for q in SLIDE if q[0] == d]; P.append(put(d, p + (np.array(sl[-1][3]) if sl and "TeaArcade" in d and p[2] > 1.1 else 0), np.eye(3) if d in MOVE else euler(y)))
        bt = tree([put(f)] + P)[0]; n = 0; miss = []
        for x in np.arange(.006, L, .010):
            for z in np.arange(.012, 3., .012):
                n += 1; h = bt.ray_cast(Vector((x, -6., z)), Vector((0, 1, 0)), 12.); miss += [(x, 0., z)] if h[0] is None else []
        note("through", front=f, rays=n, through=len(miss), at=groups(miss, .02) if len(miss) < 6000 else "open on purpose")
    for f, x, y in doors():
        if not pick(f, "doors"): continue
        bt = tree([m for m in still(f)])[0]; w = []; a = []
        for z in (.10, .5, .9, 1.3, 1.7, 1.9):
            for q in np.linspace(y - .10, y + .15, 31):
                l, r = (bt.ray_cast(Vector((x, q, z)), Vector((s, 0, 0)), 4.)[3] for s in (-1, 1)); w.append(l + r) if l and r else None; a += [(l, r)] if l and r else []
        up = [bt.ray_cast(Vector((x + dx, q, 1.2)), Vector((0, 0, 1)), 3.)[3] for dx in (-.3, 0, .3) for q in np.linspace(y - .10, y + .15, 31)]; note("doors", front=f, x=round(x, 3), clear_width=round(min(w), 3) if w else None, clear_height=round(1.2 + min(q for q in up if q), 3) if any(up) else None)
    for f, L in BAYS.items():
        if BUF or not pick(f, "walk"): continue
        ms = [(f, (0, 0, 0), 0)]; seen = []                # the set with its doors open, a house floor behind it, a street in front
        for d, p, y in PARTS.get(f, ()):
            n = seen.count(d); seen.append(d); s = [q for q in SWING if q[0] == d and q[2] in (n, 0)]; w = [q for q in SLIDE if q[0] == d]
            if d in LOOSE and "Glass" not in d: continue
            ms.append((d, tuple(np.add(p, w[0][4])) if w else p, (s[-1][3], s[-1][5]) if s else y))
        res = {}
        for k in ("hulls", "visible"):
            V, F, o = [], [], 0
            for d, p, y in ms:
                if k == "hulls" and not hull(d): continue
                v, t = hull(d) if k == "hulls" else load(d); R = turn(*y) if isinstance(y, tuple) and len(y) == 2 else euler(y); V.append(v @ R.T + np.array(p, float)); F += [[int(i) + o for i in q] for q in t]; o += len(v)
            v = np.array([(x, y, z) for z in (-.05, -.001) for x, y in ((0, .10), (L, .10), (L, 3.), (0, 3.))]); V.append(v); F += [[q + o for q in c] for c in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
            o += 8; V.append(np.array([(x, y, z) for x, y in ((0, .28), (0, 3.), (L, 3.), (L, .28)) for z in (-.5, 3.)])); F += [[o + q, o + q + 1, o + q + 3, o + q + 2] for q in (0, 2, 4)]          # side and back walls: the only way in is the front
            S, _, _ = WALK.flood(np.vstack(V), F, .34, 1.92, STREET, pad=.8); S = S[(S[:, 0] > .3) & (S[:, 0] < L - .3)]; res[k] = [round(float(sum((S[:, 1] > (.9 if "Pantry" in f else 1.9)) & (S[:, 1] < (1.4 if "Pantry" in f else 2.7)) & (abs(S[:, 2]) < .1))) * .01, 2), round(float(sum((S[:, 1] < -.3) & (S[:, 1] > -1.2))) * .01, 2)]
        note("walk", front=f, inside_and_street_m2=res)
    for d in sorted({q["desc"] for q in G.B.items}):
        if any(k in d for k in ("Awning", "Cloth", "Board", "Bracket", "Yoke", "Lamp", "Signal", "Hood", "Fan", "Shade")) and pick(d, "clear"): V = load(d)[0]; note("clear", mesh=d, lowest_over_its_zero=round(float(V[:, 2].min()), 3), reach=round(float(-V[:, 1].min()), 3))
    if not ARG: json.dump(dict(test="fit_test.py", piers=PIERS, **out), open(f"{HERE}/validation/fit_report.json", "w"), indent=1)
if __name__ == "__main__": main()
