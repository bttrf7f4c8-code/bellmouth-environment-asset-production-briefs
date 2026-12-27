#!/usr/bin/env python3
"""Walks a player-sized body through finished FBX buildings, stairs and bridges and reports which floors it reaches.

    python tools/Q_walk_check/walk_check.py Batch_005 [--only ORRA-0009,ORRA-0016] [--radius 0.36] [--height 1.92] [--ground 0.0] [--floors 0,3.1,6.2]

The body starts on the ground all round the piece (or, for pieces sunk into the ground, at the points "start" of walk_floors.json) and spreads in steps of 0.1 m. It climbs at most 0.45 m per step (Unreal's default) and needs room for its whole width and height.
It is done twice: against the UCX collision hulls (what a character meets in Unreal) and against the visible surface. Report: <batch>/validation/walk_report.json.
walk_floors.json may also name points "reach": [[x, y, z], ...] (metres, Blender axes) that the body has to get to, for example the middle of a room; on open ground the floor height alone proves nothing.
"soft": ["FoliageAtlas", ...] names materials (grass, reeds) that are left out of the visible surface, because they have no collision and a body brushes through them.
Limits: grid of 0.1 m, no jumping, no crouching, no slope limit, moving doors are taken as they stand in the file. It does not replace a walk in the engine.
"""
import argparse, collections, glob, json, os, sys
import bpy, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
G = .1

def load(path, soft=()):
    """Render triangles and hull triangles in metres, Blender axes. soft = parts of material names (plants) that a body brushes through."""
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path); out = {"hulls": ([], [], 0), "visible": ([], [], 0)}
    for o in bpy.data.objects:
        if o.type != "MESH": continue
        k = "hulls" if o.name.startswith("UCX") else "visible"; V, F, n = out[k]; M = np.array(o.matrix_world); P = np.array([v.co[:] for v in o.data.vertices]).reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; V.append(P); give = {i for i, m in enumerate(o.data.materials) if k == "visible" and m and any(q in m.name for q in soft)}; F += [[i + n for i in p.vertices] for p in o.data.polygons if p.material_index not in give]; out[k] = (V, F, n + len(P))
    return {k: (np.vstack(V), F) if V else None for k, (V, F, n) in out.items()}

def flood(V, F, r, h, ground, step=.45, pad=1.2, limit=400000, start=None):
    ground = -1e9 if start else ground
    T = BVHTree.FromPolygons([tuple(v) for v in V], F); lo, hi = V.min(0), V.max(0); hs = [step + r - .06 + k for k in np.linspace(0, max(h - r - step - r + .06, .01), max(2, int(np.ceil((h - 2 * r - step) / (r * .9))) + 1))]; down = Vector((0, 0, -1)); cache = {}
    ring = [(r * .6 * np.cos(t), r * .6 * np.sin(t)) for t in np.arange(8) * np.pi / 4]
    def ray(x, y, z):
        q = T.ray_cast(Vector((x, y, z + step + .05)), down, 2 * step + .10); f = None if q[0] is None else q[0][2]; return ground if (f is None or f < ground) and z + step >= ground >= z - step - .05 else f
    def floor(i, j, z):
        x, y = i * G + .0007, j * G + .0011; f = ray(x, y, z)
        if f is None or f < z - .25: q = [v for v in (ray(x + a, y + b, z) for a, b in ring) if v is not None and v <= z + step]; f = max(q + ([f] if f is not None else []), default=None)          # a round body bridges gaps narrower than itself
        return f
    def free(i, j, z):
        k = (i, j, round(z, 2))
        if k not in cache: cache[k] = all(T.find_nearest(Vector((i * G + .0007, j * G + .0011, z + q)), r)[0] is None for q in hs)
        return cache[k]
    i0, i1, j0, j1 = int(np.floor((lo[0] - pad) / G)), int(np.ceil((hi[0] + pad) / G)), int(np.floor((lo[1] - pad) / G)), int(np.ceil((hi[1] + pad) / G)); seen, blocked = {}, collections.Counter(); Q = [(i, j, ground) for i in range(i0, i1 + 1) for j in (j0, j1)] + [(i, j, ground) for j in range(j0, j1 + 1) for i in (i0, i1)]
    if start: Q = [(int(round(p[0] / G)), int(round(p[1] / G)), p[2]) for p in start]      # sunk pieces: no ground plane, the body starts on the piece itself
    Q = collections.deque(Q)
    while Q and len(seen) < limit:
        i, j, z = Q.popleft();        # nearest places first, so that a stop at the limit cuts off only the far ones
        k = (i, j, round(z / .3))
        if k in seen: continue
        seen[k] = z
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = i + di, j + dj
            if not (i0 <= a <= i1 and j0 <= b <= j1): continue
            f = floor(a, b, z)
            if f is None or abs(f - z) > step or (a, b, round(f / .3)) in seen: continue
            if not free(a, b, f): blocked[round(f, 1)] += 1; continue
            Q.append((a, b, f))
    return np.array([(i * G, j * G, z) for (i, j, _), z in seen.items()]).reshape(-1, 3), lo, hi

def levels(S, lo, hi, least=.6):
    """Flat areas inside the piece: height -> square metres."""
    S = S[(S[:, 0] > lo[0]) & (S[:, 0] < hi[0]) & (S[:, 1] > lo[1]) & (S[:, 1] < hi[1])]; z, n = np.unique(np.round(S[:, 2], 1), return_counts=True); return {float(a): round(float(b) * G * G, 2) for a, b in zip(z, n) if b * G * G >= least}

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); a.add_argument("batch"); a.add_argument("--only"); a.add_argument("--radius", type=float, default=.36); a.add_argument("--height", type=float, default=1.92); a.add_argument("--ground", type=float, default=0.); a.add_argument("--least", type=float, default=.6, help="smallest floor area in square metres that counts; .05 for single steps"); a.add_argument("--floors"); a = a.parse_args(); want = a.only.split(",") if a.only else None; rep = {}; p = os.path.join(a.batch, "validation", "walk_report.json")
    if want and os.path.exists(p): rep = json.load(open(p)).get("assets", {})
    exp = {}; f = os.path.join(a.batch, "walk_floors.json")
    if os.path.exists(f): exp = json.load(open(f))
    for path in sorted(glob.glob(os.path.join(a.batch, "meshes", "*.fbx"))):
        n = os.path.basename(path)[:-4]
        if (want and not any(w in n for w in want)) or (not want and exp and n not in exp) or n.startswith("REF"): continue
        e = exp.get(n, {}); need = [float(q) for q in a.floors.split(",")] if a.floors else e.get("floors", []); ground = e.get("ground", a.ground); D = load(path, e.get("soft", ())); rec = dict(needed_floors=need)
        for k in ("hulls", "visible"):
            if D[k] is None: rec[k] = None; continue
            S, lo, hi = flood(*D[k], a.radius, a.height, ground, start=e.get("start")); L = levels(S, lo, hi, e.get("least", a.least)); rec[k] = dict(levels_m2=L, missing=[q for q in need if not any(abs(z - q) <= .11 for z in L)]); far = [p for p in e.get("reach", []) if not (len(S) and (np.abs(S - np.array(p, float)) <= (.16, .16, .30)).all(1).any())]; rec[k]["missing"] += [f"point {p}" for p in far]; rec[k]["points_reached"] = len(e.get("reach", [])) - len(far)
        rec["result"] = "FAIL" if any(rec[k] and rec[k]["missing"] for k in ("hulls", "visible")) else "PASS" if need else "INFO"; rep[n] = rec; print(rec["result"], n, *(f"| {k}: missing {rec[k]['missing']} reached {rec[k]['levels_m2']}" if rec[k] else f"| {k}: none" for k in ("hulls", "visible")), flush=True)
    os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(dict(tool="walk_check 1.0", body=dict(radius_m=a.radius, height_m=a.height, step_m=.45), assets=rep), open(p, "w"), indent=1); bad = [n for n, r in rep.items() if r["result"] == "FAIL"]; print(f"{a.batch}: {len(rep) - len(bad)} of {len(rep)} pieces have no unreachable floor" + (": " + ", ".join(bad) if bad else "")); return 1 if bad else 0

if __name__ == "__main__": sys.exit(main())
