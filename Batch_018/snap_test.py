#!/usr/bin/env python3
"""Joints between the pieces of this batch and with Batch_005 walls and Batch_008 doors.     python snap_test.py      Needs bpy, and Batch_008 beside this folder.

1. Every shop bay stays inside its 4.00 m and ends at the wall head z = 3.00 with a flat bed for the next storey.   2. Pilasters on both joints of every bay: where do they cut parts that stand in front
of the wall?   3. Doors of Batch_008 in the open doorways of 0066 and 0068.   4. 0063 and 0079 in a wall opening of Batch_005: gap all round.   5. Awnings on the shop bays.
Writes validation/snap_report.json."""
import json, os, sys
import numpy as np
import fit_test as F
from orra_arch_parts import Ctx, wall
from orra_fittings import FR
HERE = F.HERE; BAYS = ("SailMerchant", "ProvisionsStore", "Apothecary", "Tailor", "FishStall", "TeaHouse", "PotteryShop", "CarpenterShop")
bay = lambda n: next(d for d in F.MAN if d.startswith(n + "_") and d.endswith("Front"))
box = lambda P: None if not len(P) else [np.round(P.min(0), 3).tolist(), np.round(P.max(0), 3).tolist()]
def other(batch, desc):
    m = {a["name"].split("_", 1)[1]: a for a in json.load(open(f"{os.path.dirname(HERE)}/{batch}/manifest.json"))["assets"]}; a = dict(m[desc]); a["files"] = dict(fbx=f"../{batch}/{a['files']['fbx']}"); F.MAN[desc] = a; return {c["name"]: c["pos_m"] for c in a["snap"]["connections"]}
def hits(A, B, at=(0, 0, 0)): return F.cuts(F.tree(A), F.tree(B), np.asarray(at, float), (1, 0, 0), 0)
def wall_with(w, h, sill, L=3.):
    ctx = Ctx(5); wall(ctx, FR, L, -.15, 3., "plaster", [dict(type="window", x0=L / 2 - w / 2, x1=L / 2 + w / 2, z0=sill, z1=sill + h)], hulls=False); V, T = [], []
    for v, f in zip(ctx.b.V, ctx.b.F):
        v = np.asarray(v, float); V.append(v)
        for q in np.asarray(f):
            k = [int(i) for i in q if i >= 0]; T += [(k[0], k[j], k[j + 1]) for j in range(1, len(k) - 1)]
    return np.concatenate(V), np.array(T)
def main():
    rep = dict(test="snap_test.py", bays={}, doors={}, openings={}, awnings={}); mid, cor = F.put("StonePilaster_Mid"), F.put("StonePilaster_Corner"); right = F.turn(F.Z, 90)
    for n in BAYS:
        d = bay(n); V, T = F.put(d); face = V[V[:, 1] > .001]; top = V[(V[:, 2] > 2.98) & (V[:, 1] > .02)]; r = dict(wall_x=[round(float(face[:, 0].min()), 4), round(float(face[:, 0].max()), 4)], head_z=[round(float(top[:, 2].min()), 4), round(float(top[:, 2].max()), 4)])
        for k, m in (("pilaster_left", mid), ("pilaster_right", (mid[0] + (4., 0, 0), mid[1])), ("corner_left", cor), ("corner_right", F.put("StonePilaster_Corner", (4., 0, 0), right))):
            P = hits([(V, T)], [m]); P = P[P[:, 1] < -.004] if len(P) else P; r[k] = dict(points=len(P), box=box(P))
        rep["bays"][d] = r; print(d, r, flush=True)
    for d, leaf, b in (("PlankDoor_Frame", "PlankDoor_Leaf", "FishStall"), ("TownDoor_ArchedFrame", "TownDoor_Leaf", "PotteryShop")):
        c = other("Batch_008", d); other("Batch_008", leaf); f = bay(b); at = np.array(next(q["pos_m"] for q in F.MAN[f]["snap"]["connections"] if q["name"] == "door_opening"), float); P = hits([F.put(d, at)], [F.put(f)]); h = at + c["hinge"]; res = []; V, T = F.load(leaf); fx = F.tree([F.put(f), F.put(d, at)]); lo = []
        for k in np.linspace(0, -100, 21):
            q = F.cuts(F.tree([(V @ F.turn(F.Z, k).T + h, T)]), fx, h, F.Z)
            if len(q): res.append((round(float(k)), len(q), box(q)))
        rep["doors"][d + " in " + f] = dict(frame_contacts=len(P), frame_box=box(P), leaf_contacts=res); print(d, "in", f, len(P), box(P), "leaf", res[:4], flush=True)
    for d, w, h, s in (("BakerWindow_Hatch", 1.6, 1.3, .95), ("DisplayShelf_Case", 1., 1.3, .9)):
        W = wall_with(w, h, s); V, T = F.put(d, (1.5, 0, s)); P = hits([(V, T)], [W]); I = V[(V[:, 1] > .03) & (V[:, 1] < .28)]; g = [I[:, 0].min() - (1.5 - w / 2), 1.5 + w / 2 - I[:, 0].max(), s + h - I[:, 2].max(), I[:, 2].min() - s]; rep["openings"][d] = dict(opening_m=[w, h], gap_left_right_head_sill_mm=[round(float(q) * 1000, 1) for q in g], contacts=len(P), box=box(P)); print(d, rep["openings"][d], flush=True)
    for d, z, on in (("RetractAwning_Box", 2.85, BAYS), ("StripedAwning_Dome", 2.62, ("FishStall", "PotteryShop"))):
        for n in on:
            f = bay(n); x = 2. if "Box" in d else next(q["pos_m"][0] for q in F.MAN[f]["snap"]["connections"] if q["name"] == "door_opening"); M = [F.put(d, (x, 0, z))] + ([F.put(q, np.array(p) + (x, 0, z), F.turn(F.X, a[0]) if isinstance(a, tuple) else np.eye(3)) for q, p, a in F.G.PARTS[d]] if d in F.G.PARTS else []); P = hits(M, [F.put(f)]); P = P[P[:, 1] < -.03] if len(P) else P; rep["awnings"][f"{d} on {f}"] = dict(points=len(P), box=box(P)); print(d, "on", f, len(P), box(P), flush=True)
    json.dump(rep, open(f"{HERE}/validation/snap_report.json", "w"), indent=1)
if __name__ == "__main__": main()
