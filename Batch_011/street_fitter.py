#!/usr/bin/env python3
"""Cuts street sections to measured lengths and pitches, with bevelled joints, and writes a placement list for Unreal.

    python street_fitter.py examples/uphill_street.json --out fitted/uphill
    python street_fitter.py my_street.json --out fitted/mine --walk-left 1.2 --walk-right 0.6 --bend-above 5
    python street_fitter.py my_street.json --out fitted/mine --dry-run          # placements and report only, no FBX

Input, in Unreal centimetres and degrees (exactly what a level shows for each street piece):
    {"name": "UphillStreet", "segments": [{"start": [-2959.82, 0, 147.17], "yaw": 0, "pitch": -19.7151, "length": 105.46, "type": "street"}, ...]}
or  {"name": "UphillStreet", "points": [[X, Y, Z], ...]}      joints along the crown of the road; pitch, yaw and length follow from them
type: street, grip, grate, cross_edge, cross_walk, cross_edge_end, taper_start, taper_end   (default street)

Output: meshes/*.fbx, placements.csv, placements.json, report.json. Nothing is written into an Unreal project: it only makes files.
Joints: a pitch change up to --bend-above degrees is cut as a bevel on both pieces; above it both pieces are shortened and an arc of 0.5 m is put between them.
"""
import argparse, csv, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np
import orra_core as core
from orra_core import *
import street_parts as P
from mathutils.bvhtree import BVHTree

FIXED = {"cross_edge": 1., "cross_walk": 1., "cross_edge_end": 1., "taper_start": P.TL, "taper_end": P.TL}
ARC = .5

def axes(pitch, yaw):
    """Unreal axes of a placed piece (left-handed, +Y to the right)."""
    p, y = math.radians(pitch), math.radians(yaw); return np.array([math.cos(p) * math.cos(y), math.cos(p) * math.sin(y), math.sin(p)]), np.array([-math.sin(y), math.cos(y), 0.]), np.array([-math.sin(p) * math.cos(y), -math.sin(p) * math.sin(y), math.cos(p)])

def read(path):
    d = json.load(open(path, encoding="utf-8")); S = []
    if "points" in d:
        for a, b in zip(d["points"][:-1], d["points"][1:]): a, b = np.array(a, float), np.array(b, float); v = b - a; S.append(dict(start=list(a), yaw=math.degrees(math.atan2(v[1], v[0])), pitch=math.degrees(math.atan2(v[2], math.hypot(v[0], v[1]))), length=float(np.linalg.norm(v)), type="street"))
    for s in d.get("segments", []): S.append(dict(dict(yaw=0., pitch=0., type="street"), **s))
    return d.get("name", "Street"), S

def plan(S, bend_above):
    """Joints, bevels and arcs. Lengths in metres, positions in Unreal cm."""
    out, notes = [], []; S = [dict(s, start=np.array(s["start"], float), L=s["length"] / 100, h0=0., h1=0., bend=0.) for s in S]
    for i, s in enumerate(S):
        n = FIXED.get(s["type"])
        if n and abs(s["L"] / n - 1) > .10: notes.append(f"segment {i}: a {s['type']} piece is {n:.2f} m long, {s['L']:.3f} m asked: stretched by {100 * (s['L'] / n - 1):+.0f} %")
    for i, (a, b) in enumerate(zip(S[:-1], S[1:])):
        end = a["start"] + axes(a["pitch"], a["yaw"])[0] * a["L"] * 100; gap = float(np.linalg.norm(end - b["start"])); d = b["pitch"] - a["pitch"]; turn = abs((b["yaw"] - a["yaw"] + 180) % 360 - 180); a["gap_cm"] = round(gap, 3); a["break_deg"] = round(d, 4)
        if gap > 1.: notes.append(f"joint {i}/{i + 1}: end and next start are {gap:.2f} cm apart, not joined"); continue
        if turn > .05: notes.append(f"joint {i}/{i + 1}: the street turns by {turn:.2f} degrees in plan; bevels are for pitch only"); continue
        th = math.radians(d)
        if abs(d) > bend_above and a["type"] in ("street", "grip") and b["type"] in ("street", "grip"):
            T = ARC / abs(th) * math.tan(abs(th) / 2)
            if a["L"] - T > .3 and b["L"] - T > .3:
                a["L"] -= T; m = a["start"] + axes(a["pitch"], a["yaw"])[0] * a["L"] * 100; a["after"] = dict(start=m, yaw=a["yaw"], pitch=a["pitch"], L=ARC, h0=0., h1=0., bend=th, type="street", break_deg=0.); b["start"] = b["start"] + axes(b["pitch"], b["yaw"])[0] * T * 100; b["L"] -= T; continue
            notes.append(f"joint {i}/{i + 1}: {d:+.2f} degrees, pieces too short for an arc: bevelled instead")
        a["h1"], b["h0"] = th / 2, th / 2
    for s in S:
        out.append(s)
        if "after" in s: out.append(s["after"])
    return out, notes

def base(kind, var, L):
    if kind in ("street", "grip", "grate"): return P.rise_street(key_seed("fit", kind), L=L, var=var, grip=kind == "grip", grate=kind == "grate" and L > .6), L, False
    if kind.startswith("cross"): return P.rise_cross(key_seed("fit", "cross"), edge="edge" in kind), 1., kind.endswith("_end")
    return P.rise_taper(key_seed("fit", "taper")), P.TL, kind == "taper_start"

def walk(kind, var, L, W, side):
    s = key_seed("fit", "walk", side)
    if kind.startswith("cross"): k = 0 if kind == "cross_walk" else (1 if kind.endswith("_end") else -1); return P.walk_ramp(s, side=k * side, W=max(W, 1.2)), 1.
    if kind.startswith("taper"): return P.walk_taper(s, W=W), P.TL
    return P.rise_walk(s, W=W, L=L, var=var), L

def shape(d, L0, L, turned, h0, h1, bend, dz):
    b, H = d["buf"], [np.array(h, float) for h in d["hulls"]]
    if turned: f = lambda V: np.c_[L0 - V[:, 0], -V[:, 1], V[:, 2]]; b.deform(f); H = [f(h) for h in H]
    if abs(L / L0 - 1) > 1e-6: f = lambda V: V * [L / L0, 1, 1]; b.deform(f); H = [f(h) for h in H]
    H, e, dr = P.fitted(b, H, L, h0, h1, bend, dz); return b, H

def main():
    a = argparse.ArgumentParser(); a.add_argument("profile"); a.add_argument("--out", required=True); a.add_argument("--walk-left", type=float, default=0.); a.add_argument("--walk-right", type=float, default=0.); a.add_argument("--bend-above", type=float, default=5.); a.add_argument("--dry-run", action="store_true"); a = a.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else None)
    name, S = read(a.profile); segs, notes = plan(S, a.bend_above); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; os.makedirs(a.out + "/meshes", exist_ok=True); rows, seen, world = [], {}, []; V, F, n = [], [], 0
    for i, s in enumerate(segs):
        X_, Y_, Z_ = axes(s["pitch"], s["yaw"]); jobs = [("road", 0, 0.)] + [(k, sd, w) for k, sd, w in (("walkL", 1, a.walk_left), ("walkR", -1, a.walk_right)) if w > 0]
        for part, sd, W in jobs:
            kind = s["type"]; key = (part, kind, round(s["L"], 4), round(math.degrees(s["h0"]), 3), round(math.degrees(s["h1"]), 3), round(math.degrees(s["bend"]), 3), i % 3 if kind in ("street", "grip") else 0, W)
            if key not in seen:
                if part == "road": d, L0, turned = base(kind, i % 3, s["L"]); dz = 0.
                else:
                    d, L0 = walk(kind, i % 3, s["L"], W, sd); dz = P.KT; turned = sd < 0
                    if kind.startswith("taper"): turned = kind == "taper_start"
                b, H = shape(d, L0, s["L"], turned, s["h0"], s["h1"], s["bend"], dz)
                sy = W if (kind, sd) == ("taper_start", 1) else -W if (kind, sd) == ("taper_end", -1) else 0.                         # tapers keep to their own side
                if sy: sh = np.array([0, sy, 0]); b.deform(lambda V: V + sh); H = [h + sh for h in H]
                nm = f"ORRA-1101_Fit_{name}_{len(seen):03d}_{part}_{kind}_L{s['L'] * 1000:.0f}"; me = to_mesh(nm, b, HERE + "/textures", (), d.get("sharp", 52.)); o = bpy.data.objects.new(nm, me); sc.collection.objects.link(o); hs = []
                for k, h in enumerate(H): hm = hull_mesh(f"UCX_{nm}_{k:02d}", h); q = bpy.data.objects.new(hm.name, hm); sc.collection.objects.link(q); hs.append(q)
                if not a.dry_run: export_fbx(f"{a.out}/meshes/{nm}.fbx", [o] + hs)
                seen[key] = (nm, me)
            nm, me = seen[key]; loc = s["start"] + (0 if part == "road" else -Y_ * sd * P.HALF * 100 + Z_ * P.KT * 100)
            rows.append(dict(index=i, part=part, type=s["type"] if not s["bend"] else "bend", mesh=nm, x=round(float(loc[0]), 3), y=round(float(loc[1]), 3), z=round(float(loc[2]), 3), pitch=round(s["pitch"], 5), yaw=round(s["yaw"], 5), roll=0., scale=1., length_cm=round(s["L"] * 100, 3), bevel_start_deg=round(math.degrees(s["h0"]), 4), bevel_end_deg=round(math.degrees(s["h1"]), 4), bend_deg=round(math.degrees(s["bend"]), 4)))
            co = np.array([v.co for v in me.vertices]) * 100; w = loc + np.outer(co[:, 0], X_) - np.outer(co[:, 1], Y_) + np.outer(co[:, 2], Z_); V += [Vector(p) for p in w]; F += [[v + n for v in p.vertices] for p in me.polygons]; n += len(w); world.append((i, part, loc, (X_, Y_, Z_), nm))
    # joint test: rays straight down, every 2 mm from 4 cm before to 4 cm after each joint, along eight lines
    T = BVHTree.FromPolygons(V, F); lines = [("crown", .03), ("left wheel", 1.0), ("right wheel", -1.0), ("left gutter", P.RH + .07), ("right gutter", -P.RH - .07), ("left kerb", P.FACE + .10), ("right kerb", -P.FACE - .10)] + ([("left pavement", P.HALF + .3)] if a.walk_left else []) + ([("right pavement", -P.HALF - .3)] if a.walk_right else []); J = []
    for i, (s, t) in enumerate(zip(segs[:-1], segs[1:])):
        end = t["start"]; X0, Y0, Z0 = axes(s["pitch"], s["yaw"]); X1 = axes(t["pitch"], t["yaw"])[0]; rec = dict(joint=f"{i}/{i + 1}", pieces=f"{s['type']} to {t['type']}", holes=0, deepest_cm=0., deepest_at="")
        for ln, y in lines:
            u = np.arange(-4, 4.01, .2) + .013; base_z = []; hz = []
            for q in u: p = end + (X0 if q < 0 else X1) * q - Y0 * y * 100; h = T.ray_cast(Vector((p[0], p[1], p[2] + 60)), Vector((0, 0, -1)), 200); hz.append(h[0].z - p[2] if h[0] else np.nan)
            hz = np.array(hz); rec["holes"] += int(np.isnan(hz).sum())
            dp = round(float(np.nanmedian(hz) - np.nanmin(hz)), 2) if (~np.isnan(hz)).any() else 0.
            if np.isnan(hz).any(): rec.setdefault("holes_at", []).append([ln, [round(float(q), 2) for q in u[np.isnan(hz)]]])
            if dp > rec["deepest_cm"]: rec["deepest_cm"], rec["deepest_at"] = dp, f"{ln} {u[int(np.nanargmin(hz))]:+.1f} cm"
        J.append(rec)
    with open(a.out + "/placements.csv", "w", newline="", encoding="utf-8") as fh: w = csv.DictWriter(fh, list(rows[0])); w.writeheader(); w.writerows(rows)
    json.dump(dict(schema="orra-street-placements/1", name=name, units="cm, degrees, Unreal axes", rows=rows), open(a.out + "/placements.json", "w"), indent=1)
    ok = all(j["holes"] == 0 for j in J); rep = dict(result="PASS" if ok else "FAIL", segments_in=len(S), pieces_out=len(segs), meshes=len(seen), joints=J, notes=notes, joint_test="rays every 2 mm within 4 cm of each joint along " + ", ".join(l[0] for l in lines) + "; deepest_cm = depth of the joint below the surface beside it"); json.dump(rep, open(a.out + "/report.json", "w"), indent=1)
    print(rep["result"], len(segs), "pieces,", len(seen), "different meshes,", sum(j["holes"] for j in J), "holes, deepest joint", max([j["deepest_cm"] for j in J] or [0]), "cm"); [print("note:", x) for x in notes]; return world, seen, segs

if __name__ == "__main__": main()
