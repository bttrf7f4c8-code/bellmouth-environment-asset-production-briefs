#!/usr/bin/env python3
"""Moves every moving part of the batch through its full range and looks for places where it cuts the fixed part.     python fit_test.py      Needs bpy.

Works on the finished FBX files. Contacts closer than 3 cm to the hinge line (pins, knuckles) do not count. Writes validation/fit_report.json."""
import json, math, os, sys
sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import intersect_ray_tri
import generator as G
MAN = {a["name"].split("_", 1)[1]: a for a in json.load(open(f"{HERE}/manifest.json"))["assets"]}; CACHE = {}; X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
def load(desc):
    if desc not in CACHE:
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{HERE}/{MAN[desc]['files']['fbx']}", use_custom_normals=False); o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); me = o.data; me.calc_loop_triangles(); M = np.array(o.matrix_world)
        CACHE[desc] = (np.array([v.co[:] for v in me.vertices]) @ M[:3, :3].T + M[:3, 3], np.array([t.vertices[:] for t in me.loop_triangles]))
    return CACHE[desc]
def turn(axis, deg):
    a = np.asarray(axis, float); a = a / np.linalg.norm(a); t = math.radians(deg); K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]]); return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K
def tree(ms): off = np.cumsum([0] + [len(v) for v, t in ms]); V = np.concatenate([v for v, t in ms]); T = np.concatenate([t + o for (v, t), o in zip(ms, off)]); return BVHTree.FromPolygons([tuple(p) for p in V], [tuple(int(i) for i in t) for t in T]), V, T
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
def at(fixed, part, n=0): return np.array([p for d, p, y in G.PARTS[fixed] if d == part][n], float)
# moving mesh: (fixed mesh, axis, degrees) for hinges
SWING = [("SailMerchant_DoorLeaf", "SailMerchant_Front", Z, -110), ("ProvisionsStore_DoorLeft", "ProvisionsStore_Front", Z, -75), ("ProvisionsStore_DoorRight", "ProvisionsStore_Front", Z, 75), ("Apothecary_DoorLeaf", "Apothecary_Front", Z, -100), ("Tailor_DoorLeaf", "Tailor_Front", Z, -100), ("FishStall_Flap", "FishStall_Front", X, -96),
         ("ToolKiosk_Flap", "ToolKiosk_Body", X, -100), ("CoopCounter_Flap", "CoopCounter_Body", Y, -100), ("DisplayShelf_Door", "DisplayShelf_Case", Z, -110), ("SignBracket_Board", "SignBracket_Timber", Y, 12), ("SignBracket_Board", "SignBracket_Timber", Y, -12), ("RetractAwning_Arms", "RetractAwning_Box", X, 62)]
SLIDE = [("TeaHouse_Screen", "TeaHouse_Front", 0, (-.66, 0, 0), (.30, 0, 0)), ("TeaHouse_Screen", "TeaHouse_Front", 1, (.66, 0, 0), (0, 0, 0)), ("BakerWindow_Sash", "BakerWindow_Hatch", 0, (0, 0, .54), (0, 0, 0)), ("ShiftIndicator_Blind", "ShiftIndicator_Box", 0, (0, 0, .146), (0, 0, 0))]
def main():
    rows = []
    def note(part, on, what, res): rows.append(dict(mesh=part, on=on, move=what, contacts=res)); print(part, "on", on, what + ":", "free" if not res else res[:5], flush=True)
    for d, f, ax, deg in SWING:
        for n in range(sum(q[0] == d for q in G.PARTS[f])):
            fx = [put(f)] + ([put(f.split("_")[0] + "_Glass")] if f.split("_")[0] + "_Glass" in MAN else []) + ([put("DisplayShelf_Goods")] if "DisplayShelf" in f else []); bt = tree(fx); p = at(f, d, n); V, T = load(d); res = []
            for k in np.linspace(0, deg, 24):
                c = cuts(tree([(V @ turn(ax, k).T + p, T)]), bt, p, ax)
                if len(c): res.append((round(float(k)), len(c), np.round((c - p).min(0), 3).tolist(), np.round((c - p).max(0), 3).tolist()))
            note(d, f, f"0 to {deg} degrees", res)
    for d, f, n, way, back in SLIDE:
        bt = tree([put(f)]); p = at(f, d, n) + back; V, T = load(d); res = []
        for k in np.linspace(0, 1, 16):
            c = cuts(tree([(V + p + np.array(way) * k, T)]), bt, p, X, 0)
            if len(c): res.append((round(float(k), 2), len(c), np.round((c - p).min(0), 3).tolist(), np.round((c - p).max(0), 3).tolist()))
        note(d, f, f"slides {way} m", res)
    bt = tree([put("CarpenterShop_Front")])                # folding doors: both leaves of a pair together
    for sg, nm in ((1, "Left"), (-1, "Right")):
        res = []; other = tree([put(q, p, turn(Z, a)) for q, p, a in G.fold_parts(0, -sg)])
        for th in np.linspace(0, 84, 22):
            L = [(put(q, p, turn(Z, a)), np.array(p)) for q, p, a in G.fold_parts(th, sg)]; h = L[1][1]
            for (m, p), who in zip(L, ("first", "second")):
                for b2, wh in ((bt, "front"), (other, "other pair")):
                    c = cuts(tree([m]), b2, p, Z)
                    if len(c): res.append((round(float(th)), who, wh, len(c), np.round(c.min(0), 3).tolist(), np.round(c.max(0), 3).tolist()))
            c = cuts(tree([L[0][0]]), tree([L[1][0]]), h, Z)
            if len(c): res.append((round(float(th)), "first and second", len(c), np.round(c.min(0), 3).tolist(), np.round(c.max(0), 3).tolist()))
        note(f"CarpenterShop_{nm}First and {nm}Second", "CarpenterShop_Front", "0 to 84 degrees, folding", res)
    # open flaps, stays and the awning in their end position
    def rest(fixed, moving, what):
        c = [(q[0], len(cuts(tree([put(q[0], q[1], euler(q[2]))]), tree([put(fixed)]), np.zeros(3), X, 0))) for q in moving]; note(" + ".join(sorted({q[0] for q in moving})), fixed, what, [q for q in c if q[1]])
    euler = lambda y: turn(X, y[0]) if isinstance(y, tuple) else turn(Z, y)
    rest("ToolKiosk_Body", [q for q in G.PARTS["ToolKiosk_Body"] if "Stay" in q[0]], "open position"); rest("FishStall_Front", [q for q in G.PARTS["FishStall_Front"] if "Stay" in q[0]], "open position"); rest("RetractAwning_Box", [q for q in G.PARTS["RetractAwning_Box"] if "Cloth" in q[0] or "Valance" in q[0]], "awning out")
    json.dump(dict(test="fit_test.py", moving=rows), open(f"{HERE}/validation/fit_report.json", "w"), indent=1); print(sum(not r["contacts"] for r in rows), "of", len(rows), "movements free")
if __name__ == "__main__": main()
