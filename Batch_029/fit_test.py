#!/usr/bin/env python3
"""Tests of Batch_029 with the finished FBX files, or with fresh meshes when FIT_BUFFERS=1.     python fit_test.py [text ...]      Needs bpy.

1. moving parts: does a leaf, flap, board or shade cut the fixed parts of its set more than 3 cm away from its hinge line (knuckle and pin may touch)?
2. props, stays and awning arms: do they touch what they hold?      3. joints: does a pilaster (0076 of Batch_018, 0576, 1076) at the end of a bay cut something that stands out from the wall?
4. rays straight through every closed front: gaps?      5. clear widths of the doors and the lowest points over the street.
6. walk: does a body of 0.68 x 1.92 m get from the street through the open doors to a house floor? Once against the collision hulls, once against the visible faces.
Writes validation/fit_report.json when run without a filter."""
import json, math, os, sys
ARG = sys.argv[1:]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import intersect_ray_tri
import generator as G, orra_core as core
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "tools", "Q_walk_check")); import walk_check as WALK
BUF = os.environ.get("FIT_BUFFERS"); CACHE = {}; X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); V1 = os.path.join(os.path.dirname(HERE), "Batch_018"); PARTS = G.PARTS; STREET = -.15
def manifest(folder): p = f"{folder}/manifest.json"; return {a["name"].split("_", 1)[1]: a for a in json.load(open(p))["assets"]} if os.path.exists(p) else {}
MAN, OLD = manifest(HERE), manifest(V1)
def tris(V, F): q = F[:, 3] >= 0; return V, np.vstack([F[:, :3], F[q][:, [0, 2, 3]]])
def load(desc):
    if desc not in CACHE:
        if BUF and desc not in OLD: it = next(i for i in G.B.items if i["desc"] == desc); d = it["fn"](core.key_seed(core.catalog_ids(it["num"])[0], desc), **it["kw"]); V, F, *_ = d["buf"].arrays(); CACHE[desc] = tris(V, F)
        else:
            f, m = (HERE, MAN[desc]) if desc in MAN and desc not in OLD else (V1, OLD[desc]); bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{f}/{m['files']['fbx']}", use_custom_normals=False)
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
# moving mesh, set, number in PARTS, axis, from, to (degrees)
SWING = [("SailLane_DoorLower", "SailLane_Front", 0, Z, 0, -85), ("SailLane_DoorUpper", "SailLane_Front", 0, Z, 0, -100), ("SailLane_Davit", "SailLane_Front", 0, Z, -10, -170), ("PantryLane_DoorLeaf", "PantryLane_Front", 0, Z, 0, -85), ("BreadHatch_LeafLeft", "BreadHatch_Frame", 0, Z, 0, -110), ("BreadHatch_LeafRight", "BreadHatch_Frame", 0, Z, 0, 110),
         ("BreadHatch_Flap", "BreadHatch_Frame", 0, X, 0, 90), ("BreadHatch_GateBracket", "BreadHatch_Frame", 0, Z, 0, -90), ("BreadHatch_GateBracket", "BreadHatch_Frame", 1, Z, -180, -90), ("HerbLane_DoorLeaf", "HerbLane_Front", 0, Z, 0, 90), ("TailorLane_DoorLeaf", "TailorLane_Front", 0, Z, 0, 84), ("TeaLane_DoorLeaf", "TeaLane_Front", 0, Z, 0, -100),
         ("PotteryLane_DoorLeaf", "PotteryLane_Front", 0, Z, 0, -110), ("GrinderCabin_DoorLeft", "GrinderCabin_Body", 0, Z, 0, -105), ("GrinderCabin_DoorRight", "GrinderCabin_Body", 0, Z, 0, 105), ("TurnShade_Shade", "TurnShade_Lamp", 0, Z, 0, 180),
         ("SailMarket_DoorLeft", "SailMarket_Front", 0, Z, 0, -85), ("SailMarket_DoorRight", "SailMarket_Front", 0, Z, 0, 85), ("MarketStore_DoorLeaf", "MarketStore_Front", 0, Z, 0, -85), ("MarketStore_DoorLeaf", "MarketStore_Front", 1, Z, 0, -85), ("BakeryFront_DoorLeaf", "BakeryFront_Front", 0, Z, 0, -100), ("Dispensary_DoorLeaf", "Dispensary_Front", 0, Z, 0, -85),
         ("Drapery_DoorLeft", "Drapery_Front", 0, Z, 0, -85), ("Drapery_DoorRight", "Drapery_Front", 0, Z, 0, 85), ("TeaConservatory_DoorLeft", "TeaConservatory_Wall", 0, Z, 0, -100), ("TeaConservatory_DoorRight", "TeaConservatory_Wall", 0, Z, 0, 100), ("PotteryYard_GateLeft", "PotteryYard_Front", 0, Z, 0, -100), ("PotteryYard_GateRight", "PotteryYard_Front", 0, Z, 0, 100),
         ("RepairPavilion_DoorLeaf", "RepairPavilion_Body", 0, Z, 180, 10), ("RepairPavilion_Flap", "RepairPavilion_Body", 0, X, 0, -78), ("JoineryYard_Flap", "JoineryYard_Front", 0, X, 0, -68), ("JoineryYard_Flap", "JoineryYard_Front", 1, X, 0, -68), ("JoineryYard_GateLeaf", "JoineryYard_Front", 0, Z, 0, -80),
         ("SupplyHall_TopFlap", "SupplyHall_Counter", 0, Y, 0, 90), ("SupplyHall_Gate", "SupplyHall_Counter", 0, Z, 0, 85), ("TripleShift_Flap", "TripleShift_Lamp", 0, X, 0, -100), ("TripleShift_Flap", "TripleShift_Lamp", 1, X, 0, -100), ("TripleShift_Flap", "TripleShift_Lamp", 2, X, 0, -100)]
# moving mesh, set, number, way in metres
SLIDE = [("FishNiche_RisingBoard", "FishNiche_Front", 0, (0, 0, .70)), ("FishNiche_RisingBoard", "FishNiche_Front", 1, (0, 0, 1.355)), ("JoinerLane_SlidingLeaf", "JoinerLane_Front", 0, (1.04, 0, 0)), ("CoopHutch_Tambour", "CoopHutch_Counter", 0, (0, 0, .465)), ("LiftCase_Sash", "LiftCase_Case", 0, (0, 0, .66)),
         ("StepVitrine_PaneLeft", "StepVitrine_Cabinet", 0, (1.20, 0, 0)), ("StepVitrine_PaneRight", "StepVitrine_Cabinet", 0, (-1.20, 0, 0)), ("StepVitrine_Drawer", "StepVitrine_Cabinet", 0, (0, -.34, 0)), ("StepVitrine_Drawer", "StepVitrine_Cabinet", 2, (0, -.34, 0))]
MOVE = {q[0] for q in SWING + SLIDE}; LOOSE = {"RepairPavilion_Stay", "JoineryYard_Prop"}
BAYS = {**{n: 3. for n in ("SailLane_Front", "PantryLane_Front", "HerbLane_Front", "TailorLane_Front", "FishNiche_Front", "TeaLane_Front", "PotteryLane_Front", "JoinerLane_Front")}, **{n: 7. for n in ("SailMarket_Front", "MarketStore_Front", "BakeryFront_Front", "Dispensary_Front", "Drapery_Front", "FishHall_Front", "TeaConservatory_Wall", "PotteryYard_Front", "JoineryYard_Front")}}
# front, x of the middle of the door, depth and heights for the measurement
def doors():
    m = lambda q: (q["x0"] + q["x1"]) / 2; n = lambda q: sum(q) / 2
    return [("SailLane_Front", m(G.SV), G.SV["set"]), ("PantryLane_Front", m(G.PV), G.PV["set"]), ("HerbLane_Front", m(G.HB), G.HB["set"]), ("TailorLane_Front", m(G.TV), G.TV["set"]), ("TeaLane_Front", m(G.TE), G.TE["set"]), ("PotteryLane_Front", m(G.PO), G.PO["set"]), ("SailMarket_Front", m(G.SM), G.SM["set"]), ("MarketStore_Front", n(G.MS["doors"][0]), G.MS["set"]), ("MarketStore_Front", n(G.MS["doors"][1]), G.MS["set"]),
            ("BakeryFront_Front", n(G.BK["door"]), G.BK["set"]), ("Dispensary_Front", n(G.DS["door"]), G.DS["set"]), ("Drapery_Front", n(G.DR["doors"][0]), G.DR["yb"]), ("Drapery_Front", n(G.DR["doors"][1]), G.DR["yb"]), ("PotteryYard_Front", n(G.PY["gate"]), G.PY["set"]), ("JoineryYard_Front", n(G.JY["door"]), G.JY["set"]), ("TeaConservatory_WinterGarden", sum(G.CW) / 2, G._cy)]
def spot(fixed, part, n=0): return [(np.array(p, float), y) for d, p, y in PARTS[fixed] if d == part][n]
def still(front, skip=()): return [put(front)] + [put(d, p, euler(y)) for d, p, y in PARTS.get(front, ()) if d not in MOVE | LOOSE | set(skip)]
def pick(*names): return not ARG or any(a in n for a in ARG for n in names)
def main():
    out = {k: [] for k in ("moving", "contact", "joints", "through", "doors", "clear", "walk")}
    def note(kind, **k): out[kind].append(k); print(kind, *[f"{q}={v}" for q, v in k.items()], flush=True)
    for d, f, n, ax, a, c in SWING:
        if not pick(d, f): continue
        at, y = spot(f, d, n); base = turn(Z, y[2]) if isinstance(y, tuple) else np.eye(3); bt = tree(still(f)); V, T = load(d); res = []
        for k in np.linspace(a, c, 24):
            q = cuts(tree([(V @ (base @ turn(ax, k)).T + at, T)]), bt, at, base @ np.array(ax, float), .03)
            if len(q): res.append((round(float(k)), len(q), np.round((q - at).min(0), 3).tolist(), np.round((q - at).max(0), 3).tolist()))
        note("moving", mesh=d, on=f, n=n, move=f"{a} to {c} degrees", contacts=res if len(res) < 6 or not ARG else res[:3] + res[-3:])
    for d, f, n, way in SLIDE:
        if not pick(d, f): continue
        p, _ = spot(f, d, n); bt = tree(still(f)); V, T = load(d); res = []
        for k in np.linspace(0, 1, 16):
            q = cuts(tree([(V + p + np.array(way) * k, T)]), bt)
            if len(q): res.append((round(float(k), 2), len(q), np.round((q - p).min(0), 3).tolist(), np.round((q - p).max(0), 3).tolist()))
        note("moving", mesh=d, on=f, n=n, move=f"slides {way} m", contacts=res)
    def gap(a, b):                                          # smallest distance between two placed meshes, 0 = they touch
        A, B = tree([a]), tree([b]); return 0. if A[0].overlap(B[0]) else round(min(min(B[0].find_nearest(Vector(p))[3] for p in a[0]), min(A[0].find_nearest(Vector(p))[3] for p in b[0][::max(1, len(b[0]) // 4000)])), 4)
    if pick("RepairPavilion"):
        fl = [put(d, p, euler(y)) for d, p, y in PARTS["RepairPavilion_Body"] if d == "RepairPavilion_Flap"]; st = [put(d, p, euler(y)) for d, p, y in PARTS["RepairPavilion_Body"] if d == "RepairPavilion_Stay"]; note("contact", what="RepairPavilion stays on the open flaps", gap_m=[min(gap(s, q) for q in fl) for s in st]); body = put("RepairPavilion_Body"); note("contact", what="RepairPavilion stays on the posts", gap_m=[gap(s, body) for s in st])
        note("contact", what="RepairPavilion open flaps against each other, cuts", cuts=[len(cuts(tree([fl[i]]), tree([fl[j]]))) for i in range(4) for j in range(i)])
    if pick("JoineryYard"):
        fl = [put(d, p, euler(y)) for d, p, y in PARTS["JoineryYard_Front"] if d == "JoineryYard_Flap"]; st = [put(d, p, euler(y)) for d, p, y in PARTS["JoineryYard_Front"] if d == "JoineryYard_Prop"]; note("contact", what="JoineryYard props on the open flaps", gap_m=[min(gap(s, q) for q in fl) for s in st]); body = put("JoineryYard_Front"); note("contact", what="JoineryYard props on the sill", gap_m=[gap(s, body) for s in st])
    if pick("ShaftAwning"):
        for k, cl in (("out", "ShaftAwning_ClothOut"), ("in_", "ShaftAwning_ClothIn")):
            E = G.ELB(k); P = {}; [P.setdefault(n, []).append(put("ShaftAwning_" + n, p, euler(r))) for n, p, r in E]; F = G._elb(k)[-1]; bar = put("ShaftAwning_FrontBar", F); rail = put("ShaftAwning_Rail"); note("contact", what=f"ShaftAwning arms, {k}", upper_on_rail=[gap(a, rail) for a in P["UpperArm"]], fore_on_upper=[min(gap(f, a) for a in P["UpperArm"]) for f in P["ForeArm"]], bar_on_fore=[gap(f, bar) for f in P["ForeArm"]], cloth_on_bar=gap(put(cl), bar))
            ms = [m for q in P.values() for m in q] + [bar, put(cl)]; note("clear", mesh=f"ShaftAwning {k}", lowest_over_its_zero=round(float(min(m[0][:, 2].min() for m in ms)), 3), reach=round(float(-min(m[0][:, 1].min() for m in ms)), 3)); q = cuts(tree([m for m in P["UpperArm"] + P["ForeArm"]]), tree([put(cl)])); note("contact", what=f"ShaftAwning arms cut the cloth, {k}", cuts=len(q), at=groups(q))
    if pick("LatticeAwning"): note("contact", what="LatticeAwning", arms_out_on_box=gap(put("LatticeAwning_ArmsOut"), put("LatticeAwning_Box")), arms_in_on_box=gap(put("LatticeAwning_ArmsIn"), put("LatticeAwning_Box")), cloth_on_arms=gap(put("LatticeAwning_ClothOut"), put("LatticeAwning_ArmsOut")))
    for f, L in BAYS.items():
        if not pick(f, "joints"): continue
        fx = tree(still(f, skip=("SailMarket_Mast", "SailMarket_SunSails")))
        for p in ("StonePilaster_Mid", "RoundPilaster_Mid", "PanelPier_Mid"):
            q = np.vstack([cuts(tree([put(p, (x, 0, 0))]), fx) for x in (0., L)]); q = q[(q[:, 1] < -.06) & (q[:, 2] > .02)]; note("joints", front=f, pilaster=p, cuts_in_front_of_wall=len(q), at=groups(q))
    for f, L in BAYS.items():
        if not pick(f, "through"): continue
        P = []
        for d, p, y in PARTS.get(f, ()):
            if d in LOOSE: continue
            s = [q for q in SWING if q[0] == d]; P.append(put(d, p, euler(y) if d not in MOVE else (turn(s[0][3], s[0][4]) if s else np.eye(3))))
        bt = tree([put(f)] + P)[0]; n = 0; miss = []
        for x in np.arange(.006, L, .010):
            for z in np.arange(.012, 3., .012):
                n += 1; h = bt.ray_cast(Vector((x, -6., z)), Vector((0, 1, 0)), 12.); miss += [(x, 0., z)] if h[0] is None else []
        note("through", front=f, rays=n, through=len(miss), at=groups(miss, .02) if len(miss) < 6000 else "open on purpose")
    for f, x, y in doors():
        if not pick(f, "doors"): continue
        bt = tree([m for m in still(f)])[0]; w = []; a = []
        for z in (.10, .5, .9, 1.3, 1.7, 1.9):
            for q in np.linspace(y - .10, y + .15, 11):
                l, r = (bt.ray_cast(Vector((x, q, z)), Vector((s, 0, 0)), 4.)[3] for s in (-1, 1)); w.append(l + r) if l and r else None; a += [(l, r)] if l and r else []
        up = [bt.ray_cast(Vector((x + dx, y + .02, 1.2)), Vector((0, 0, 1)), 3.)[3] for dx in (-.3, 0, .3)]; note("doors", front=f, x=round(x, 3), clear_width=round(min(w), 3) if w else None, clear_height=round(1.2 + min(q for q in up if q), 3) if any(up) else None)
    for f, L in BAYS.items():
        if BUF or not pick(f, "walk"): continue
        ms = [(f, (0, 0, 0), 0)]; seen = []                # the set with its doors open, a house floor behind it, a street in front
        for d, p, y in PARTS.get(f, ()):
            n = seen.count(d); seen.append(d); s = [q for q in SWING if q[0] == d and q[2] in (n, 0)]; w = [q for q in SLIDE if q[0] == d]
            if d in LOOSE and "Glass" not in d: continue
            ms.append((d, tuple(np.add(p, w[0][3])) if w and "Board" not in d else p, (s[-1][3], s[-1][5]) if s else y))
        res = {}
        for k in ("hulls", "visible"):
            V, F, o = [], [], 0
            for d, p, y in ms:
                if k == "hulls" and not hull(d): continue
                v, t = hull(d) if k == "hulls" else load(d); R = turn(*y) if isinstance(y, tuple) and len(y) == 2 else euler(y); V.append(v @ R.T + np.array(p, float)); F += [[int(i) + o for i in q] for q in t]; o += len(v)
            v = np.array([(x, y, z) for z in (-.05, -.001) for x, y in ((0, .10), (L, .10), (L, 3.), (0, 3.))]); V.append(v); F += [[q + o for q in c] for c in ((0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))]
            o += 8; V.append(np.array([(x, y, z) for x, y in ((0, .28), (0, 3.), (L, 3.), (L, .28)) for z in (-.5, 3.)])); F += [[o + q, o + q + 1, o + q + 3, o + q + 2] for q in (0, 2, 4)]          # side and back walls: the only way in is the front
            S, _, _ = WALK.flood(np.vstack(V), F, .34, 1.92, STREET, pad=.8); S = S[(S[:, 0] > .3) & (S[:, 0] < L - .3)]; res[k] = [round(float(sum((S[:, 1] > 1.9) & (S[:, 1] < 2.7) & (abs(S[:, 2]) < .1))) * .01, 2), round(float(sum((S[:, 1] < -.3) & (S[:, 1] > -1.2))) * .01, 2)]
        note("walk", front=f, inside_and_street_m2=res)
    for d in sorted({q["desc"] for q in G.B.items}):
        if any(k in d for k in ("Awning", "Cloth", "Canopy", "Sails", "Davit", "Boards", "BladeSign", "Lamp", "Scale", "Hoist")) and pick(d, "clear"): V = load(d)[0]; note("clear", mesh=d, lowest_over_its_zero=round(float(V[:, 2].min()), 3), reach=round(float(-V[:, 1].min()), 3))
    if not ARG: json.dump(dict(test="fit_test.py", pilasters="0076 from Batch_018, 0576, 1076", **out), open(f"{HERE}/validation/fit_report.json", "w"), indent=1)
if __name__ == "__main__": main()
