#!/usr/bin/env python3
"""Puts the finished FBX doors and windows into wall openings built with the wall code of Batch_005 and measures them.     python fit_test.py      Needs bpy.

1. gaps between frame and opening (rays against the reveal and the stone trim), 2. light slits through a closed set, 3. moving parts turned through their range:
where do their surfaces cut the frame or the wall more than 3 cm away from the hinge line (knuckle and pin may touch)? Writes validation/fit_report.json and prints two tables."""
import json, math, os, sys
sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import generator as G
from orra_arch_parts import Ctx, wall, surround, key_seed
from orra_fittings import FR
MAN = {a["name"].split("_", 1)[1]: a for a in json.load(open(f"{HERE}/manifest.json"))["assets"]}; CACHE = {}
def load(desc):
    if desc not in CACHE:
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{HERE}/{MAN[desc]['files']['fbx']}", use_custom_normals=False); o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); me = o.data; me.calc_loop_triangles(); M = np.array(o.matrix_world)
        CACHE[desc] = (np.array([v.co[:] for v in me.vertices]) @ M[:3, :3].T + M[:3, 3], np.array([t.vertices[:] for t in me.loop_triangles]))
    return CACHE[desc]
def turn(axis, deg):
    a = np.asarray(axis, float); a = a / np.linalg.norm(a); t = math.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
def tree(ms): n = 0; V, T = [], []; [(V.append(v), T.append(t)) for v, t in ms]; off = np.cumsum([0] + [len(v) for v in V]); return BVHTree.FromPolygons([tuple(p) for p in np.concatenate(V)], [tuple(int(i) for i in t) for t in np.concatenate([t + o for t, o in zip(T, off)])]), np.concatenate(V), np.concatenate([t + o for t, o in zip(T, off)])
def dist(bv, p, d, far=6.): h = bv.ray_cast(Vector(p), Vector(d), far); return None if h[0] is None else h[3]
def opening(w, h, kind, sill=0., rise=0., trim="stone", up=3.):
    L = w + 2.4; ctx = Ctx(key_seed("fit", w, h, kind)); fr = (np.array([-L / 2, 0, 0]), FR[1]); o = dict(type=kind, x0=L / 2 - w / 2, x1=L / 2 + w / 2, z0=sill, z1=sill + h); o.update({"arch": rise} if rise else {}); wall(ctx, fr, L, 0, up, "plaster", [o])
    if trim != "none": surround(ctx, fr, o, trim)
    V, F, *_ = ctx.b.arrays(); q = F[:, 3] >= 0; return V, np.vstack([F[:, :3], F[q][:, [0, 2, 3]]])
# mesh: (opening width, height, type, sill, arch rise, trim)
D, W = "door", "window"
CASES = {"PlankDoor_Frame": (1.12, 2.24, D, 0, 0, "stone"), "WarehouseDoor_Frame": (2.0, 2.5, "double_door", 0, 0, "stone"), "TownDoor_ArchedFrame": (1.2, 2.4, D, 0, .6, "stone"), "StoneDoorFrame_Recessed": (2.0, 2.5, "double_door", 0, 0, "none"),
         "KitchenWindow": (.8, .8, W, .95, 0, "stone"), "DisplayWindow_Canted": (2.4, 2.15, W, .55, 0, "none"), "ClerestoryWindow": (.6, 2.2, W, .4, 0, "stone"), "ArchedLeadedWindow": (1.1, 1.7, W, .9, .55, "stone"), "CasementWindow_Frame": (1.0, 1.3, W, .9, 0, "stone"),
         "LouverBlind_Frame": (1.0, 1.3, W, .9, 0, "stone"), "TransomWindow_Frame": (1.12, .45, W, 2.35, 0, "none")}
# moving mesh: (fixed mesh, axis, degrees)
X, Z = (1, 0, 0), (0, 0, 1)
SWING = {"PlankDoor_Leaf": ("PlankDoor_Frame", Z, -110), "WarehouseDoor_LeafLeft": ("WarehouseDoor_Frame", Z, -105), "WarehouseDoor_LeafRight": ("WarehouseDoor_Frame", Z, 105), "TownDoor_Leaf": ("TownDoor_ArchedFrame", Z, -105), "KitchenWindow_ShutterLeft": ("KitchenWindow", Z, -175),
         "KitchenWindow_ShutterRight": ("KitchenWindow", Z, 175), "ClerestoryWindow_Vent": ("ClerestoryWindow", X, -35), "CasementWindow_LeafLeft": ("CasementWindow_Frame", Z, -95), "CasementWindow_LeafRight": ("CasementWindow_Frame", Z, 95), "TransomWindow_Sash": ("TransomWindow_Frame", X, -40)}
def cuts(A, B, at, ax, near=.03, pairs=None):
    """Points where the edges of one mesh pass through the other, farther than `near` from the axis. A, B = (tree, vertices, triangles)."""
    from mathutils.geometry import intersect_ray_tri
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
    P = np.array(P); return P[np.linalg.norm(np.cross(P - at, ax), axis=1) > near]
def parts(fixed, skip=()): return [(d, np.array(p, float), y) for d, p, y in G.PARTS.get(fixed, ()) if d not in skip]
def put(desc, at, R=np.eye(3)): V, T = load(desc); return V @ np.asarray(R).T + np.asarray(at, float), T
def main():
    rows, moves, bad = [], [], 0
    for f, (w, h, kind, sill, rise, trim) in CASES.items():
        wl = opening(w, h, kind, sill, rise, trim); bw = tree([wl])[0]; bn = tree([opening(w, h, kind, sill, rise, "none")])[0]; at = np.array([0, 0, sill]); fx = put(f, at); bf = tree([fx])[0]; g = {}
        ys = [.02, .05, .105, .13, .15] if "Canted" not in f else [.0]; far = 4.
        for nm, d, P in (("left", (-1, 0, 0), [(0, y, sill + z) for y in ys for z in np.linspace(.12, h - rise - .12, 9)]), ("right", (1, 0, 0), [(0, y, sill + z) for y in ys for z in np.linspace(.12, h - rise - .12, 9)]), ("top", (0, 0, 1), [(x, y, sill + h * .6) for y in ys for x in np.linspace(-w * .3, w * .3, 7)]), ("bottom", (0, 0, -1), [(x, y, sill + h * .4) for y in ys for x in np.linspace(-w * .4, w * .4, 7)])):
            q = []
            for p in P:
                d_ = np.array(d, float); a = dist(bn, p, d); t = dist(bw, p, d); c = dist(bf, np.array(p) + d_ * far, -d_, far)
                if a is None or a > 2.4 or c is None: continue
                q.append((a - (far - c), (t if t is not None else a) - (far - c)))
            if q: q = np.array(q) * 1000; g[nm] = dict(opening_min=round(float(q[:, 0].min()), 1), opening_max=round(float(q[:, 0].max()), 1), trim_min=round(float(q[:, 1].min()), 1))
        cl = [fx] + [put(d, at + p, turn(Z, 0)) for d, p, y in parts(f)]
        if f == "StoneDoorFrame_Recessed": o = np.array([0, .065, 0]); cl += [put("PlankDoor_Frame", o)] + [put(d, o + p) for d, p, y in parts("PlankDoor_Frame")]
        ba = tree([wl] + cl)[0]; n = miss = 0; where = []
        for x in np.arange(-w / 2 + .004, w / 2, .006):
            for z in np.arange(sill + .004, sill + h, .008):
                if rise and z > sill + h - rise and math.hypot(x, z - sill - h + rise) > rise - .004: continue
                n += 1
                if dist(ba, (x, -1.5, z), (0, 1, 0), 4.) is None: miss += 1; where.append((round(float(x), 3), round(float(z - sill), 3)))
        c = cuts(tree([fx]), tree([wl]), np.zeros(3), Z, 0.); c = c[(abs(c[:, 0]) < w / 2 - .001) & (c[:, 1] < .160) & (c[:, 2] > sill + .03)] if len(c) else c; hit = [len(c)] + ([np.round(c.min(0) - at, 3).tolist(), np.round(c.max(0) - at, 3).tolist()] if len(c) else []); e = dict(mesh=f, opening_m=[w, h], gaps_mm=g, slit_rays=n, slits=miss, slit_at=where[:4], frame_wall_contacts=hit); rows.append(e)
    def sweep_(d, fixed, at, ax, deg, on, R=np.eye(3), near=.03, n=24):
        bt = tree(fixed); V, T = load(d); res = []; V = V @ np.asarray(R).T
        for k in np.linspace(0, deg, n):
            c = cuts(tree([(V @ turn(ax, k).T + at, T)]), bt, at, ax, near)
            if len(c): res.append((round(float(k)), len(c), np.round((c - at).min(0), 3).tolist(), np.round((c - at).max(0), 3).tolist()))
        moves.append(dict(mesh=d, on=on, degrees=deg, contacts=res))
    for d, (f, ax, deg) in SWING.items():
        w, h, kind, sill, rise, trim = CASES[f]; at = np.array([0, 0, sill]); p = next(q for n, q, y in parts(f) if n == d); sweep_(d, [opening(w, h, kind, sill, rise, trim), put(f, at)], at + p, ax, deg, f)
    o = np.array([0, .065, 0]); p = next(q for n, q, y in parts("PlankDoor_Frame")); sweep_("PlankDoor_Leaf", [opening(2., 2.5, "double_door", 0, 0, "none"), put("StoneDoorFrame_Recessed", (0, 0, 0)), put("PlankDoor_Frame", o)], o + p, Z, -95, "StoneDoorFrame_Recessed")
    sweep_("PlankDoor_Leaf", [opening(1.12, 2.24, D, 0, 0, "none"), put("CarvedDoorFrame", (0, 0, 0)), put("PlankDoor_Frame", (0, 0, 0))], p, Z, -110, "CarvedDoorFrame")
    wl = opening(1., 1.3, W, .9, 0, "stone"); at = np.array([0, 0, .9 + G.HGZ])
    for d, sg, deg in (("LouveredShutter_OpenLeft", -1, 180), ("LouveredShutter_OpenRight", 1, -180), ("PlankShutter_ClosedLeft", -1, -170), ("PlankShutter_ClosedRight", 1, 170)): sweep_(d, [wl], at + (sg * (G.CSW / 2 + G.HGX), G.HGY, 0), Z, deg, "wall opening 1.00 x 1.30 m")
    c = {q["name"]: q for q in MAN["CellarHatch_Kerb"]["snap"]["connections"]}
    for d, k, sg in (("CellarHatch_LeafLeft", "hinge_left", -1), ("CellarHatch_LeafRight", "hinge_right", 1)): p = next(q for n, q, y in parts("CellarHatch_Kerb") if n == d); sweep_(d, [put("CellarHatch_Kerb", (0, 0, 0)), opening(1., 1.3, W, 1.2, 0, "none")], p, c[k]["dir"], sg * -115, "CellarHatch_Kerb")
    ps = parts("RoofLantern"); sweep_("RoofLantern_VentSash", [put("RoofLantern", (0, 0, 0))], ps[0][1], (0, 1, 0), -40, "RoofLantern east"); sweep_("RoofLantern_VentSash", [put("RoofLantern", (0, 0, 0))], ps[1][1], (0, 1, 0), 40, "RoofLantern west", turn(Z, 180))
    sweep_("RoundWindow_Sash", [put("RoundWindow_Frame", (0, 0, 0))], parts("RoundWindow_Frame")[0][1], X, -60, "RoundWindow_Frame"); bad = sum(bool(m["contacts"]) for m in moves)
    # sliding door: cover over the opening, clearance to the wall, travel
    wl = opening(2., 2.5, "double_door", 0, 0, "none"); V, T = load("SlidingDoor_Leaf"); p = np.array([0, -.067, G.SLZ]); L = V + p; lf = dict(cover_side_mm=round((abs(L[:, 0]).max() - 1.) * 1000), cover_top_mm=round((L[:, 2][abs(L[:, 1]) < .1].max() - 2.5) * 1000), floor_gap_mm=round(L[:, 2].min() * 1000), wall_gap_mm=round(-L[:, 1].max() * 1000))
    bw = tree([wl, put("SlidingDoor_Track", (0, 0, 0))])[0]; lf["contacts_while_sliding"] = [(round(float(x), 2), len(cuts(tree([(L + (x, 0, 0), T)]), tree([wl, put("SlidingDoor_Track", (0, 0, 0))]), np.zeros(3), Z, 0.))) for x in np.linspace(0, 2.26, 24)]
    # round window in the gable of ORRA-0021
    c = next(q for q in MAN["ClayGableRoof_GableEnd"]["snap"]["connections"] if q["name"] == "round_window"); R = turn(Z, -90); bg = tree([put("ClayGableRoof_GableEnd", (0, 0, 0))])[0]; bf = tree([put("RoundWindow_Frame", c["pos_m"], R)])[0]; q = []
    for t in np.linspace(0, 2 * math.pi, 48, endpoint=False) + .013:
        for x in (.13, .16, .19): o = np.array(c["pos_m"], float) + (x, 0, 0); d = np.array([0, math.cos(t), math.sin(t)]); a, b = dist(bg, o, d), dist(bf, o + d, -d, 1.); q.append((a - (1 - b)) * 1000) if a and b else None
    rnd = dict(gap_min_mm=round(min(q), 1), gap_max_mm=round(max(q), 1))
    # shutters and blind together with the casement window
    pair = {}; wl = opening(1., 1.3, W, .9, 0, "stone"); bw = tree([wl])[0]; at = np.array([0, 0, .9]); hx = G.CSW / 2 + G.HGX
    for nm, ms in (("closed plank shutters", [put("PlankShutter_ClosedLeft", at + (-hx, G.HGY, G.HGZ)), put("PlankShutter_ClosedRight", at + (hx, G.HGY, G.HGZ))]), ("open louvred shutters", [put("LouveredShutter_OpenLeft", at + (-hx, G.HGY, G.HGZ)), put("LouveredShutter_OpenRight", at + (hx, G.HGY, G.HGZ))]), ("casement window behind the blind", [put("CasementWindow_Frame", at)] + [put(d, at + p) for d, p, y in parts("CasementWindow_Frame")]), ("window grille", [put("WindowGrille_Bellied", at)])):
        bb = tree(ms)[0]; pair[nm] = dict(wall_contacts=len(bb.overlap(bw)), blind_contacts=len(bb.overlap(tree([put("LouverBlind_Frame", at)] + [put(d, at + p) for d, p, y in parts("LouverBlind_Frame")])[0])) if "blind" in nm else None, nearest_to_wall_mm=round(-max(float(m[0][:, 1].max()) for m in ms) * 1000, 1))
    rep = dict(test="fit_test.py", wall="wall() and surround() of orra_arch_parts.py, plaster 0.30 m", frames=rows, moving=moves, sliding_door=lf, round_window=rnd, together=pair); json.dump(rep, open(f"{HERE}/validation/fit_report.json", "w"), indent=1)
    print("| Mesh | Opening (m) | Gap left / right / top / bottom to the opening (mm, smallest) | to the stone trim | Light slits |\n|---|---|---|---|---|")
    for e in rows: s = lambda k: " / ".join(str(e["gaps_mm"][q][k]) if q in e["gaps_mm"] else "-" for q in ("left", "right", "top", "bottom")); print(f"| {e['mesh']} | {e['opening_m'][0]} x {e['opening_m'][1]} | {s('opening_min')} | {s('trim_min')} | {e['slits']} of {e['slit_rays']} rays {e['slit_at'][:3] if e['slits'] else ''} |", "contacts", e["frame_wall_contacts"])
    for m in moves: print(m["mesh"], "on", m["on"], "0 to", m["degrees"], "degrees:", "free" if not m["contacts"] else m["contacts"][:4])
    print("sliding", lf); print("round", rnd); print("together", pair)
if __name__ == "__main__": main()
