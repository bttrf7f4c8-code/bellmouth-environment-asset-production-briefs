#!/usr/bin/env python3
"""Compares the finished LOD files of a batch with the mesh they stand in for. Needs bpy.

    python tools/leaf_lod/check_levels.py Batch_083 [part of a name]        writes validation/levels_report.json; exit code 1 = something differs

Read are the FBX files themselves, not the arrays in memory. For every level:
  slots    the same material slots in the same order as level 0 (Unreal takes the materials of level 0 for all levels)
  colour   each vertex colour channel (wetness, moss, grime, random), per material: the faces of the level against the faces of level 0 in the same places, mean over the area, at most .06 apart. A colour conversion too many moves them all at once.
           (Not the means of the whole tree: when bare twigs are left out, the mossy trunk that stays has more moss on average, and nothing is wrong. The random channel is left out on leaves: each leaf has its own number, the nearest one another)
  bounds   the box reaches at most 4 % of the largest dimension (or 12 cm) further in or out than that of level 0
  stones   stones and other compact closed bodies of level 0 that have no solid surface next to their middle any more: none
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import leaf_lod as L
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
LIMIT = dict(colour=.06, bounds=.04, bounds_m=.12)


def by_slot(a):
    """Per material: the faces, their middles, their mean colours and their areas."""
    ar = L._area(a, np.arange(len(a["T"]))); c = a["C"][a["T"]].mean(1); X = a["V"][a["L"][a["T"]]]; return [(X[m], X[m].mean(1), c[m], ar[m]) for m in (a["M"] == k for k in range(len(a["slots"])))]


def trees(a): return [L.BVHTree.FromPolygons(X.reshape(-1, 3).tolist(), np.arange(3 * len(X)).reshape(-1, 3).tolist()) if len(X) else None for X, _, _, _ in by_slot(a)]


def apart(s0, t0, s1, leaves, most=6000):
    """Largest difference of a channel between the level and the nearest faces of level 0, per material with more than 2 % of the surface."""
    whole = sum(x[3].sum() for x in s1); d = 0.
    for (_, _, c0, _), t, (_, P, c1, ar), green in zip(s0, t0, s1, leaves):
        if t is None or ar.sum() < .02 * whole: continue
        k = np.arange(len(P)) if len(P) <= most else np.unique(np.linspace(0, len(P) - 1, most).astype(int)); near = np.array([t.find_nearest(q)[2] for q in P[k].tolist()]); d = max(d, float(np.abs(((c1[k] - c0[near]) * ar[k, None]).sum(0) / ar[k].sum())[:3 if green else 4].max()))
    return d


def box(a): P = a["V"][a["L"][a["T"].ravel()]]; return np.array([P.min(0), P.max(0)])


def middles(a, leaf):
    """Middle and radius of every lump of level 0."""
    p = L.parts(a); lf = np.array([leaf(s) for s in a["slots"]], bool)[a["M"]]; s = np.nonzero(~lf | (np.bincount(p)[p] > 260))[0]; out = []
    if len(s):
        for k in np.nonzero(L.lumps(a, s, p))[0]: X = a["V"][np.unique(a["L"][a["T"][s[p[s] == k]]])]; out.append(((X.min(0) + X.max(0)) / 2, float(np.ptp(X, axis=0).max()) / 2))
    return out


def main():
    b = sys.argv[1].rstrip("/"); part = sys.argv[2] if len(sys.argv) > 2 else ""; m = json.load(open(f"{b}/manifest.json", encoding="utf-8")); rows = []; keep = {}; leafs = {q["name"] for q in m["materials"] if q.get("kind") == "foliage"}
    for e in m["assets"]:
        s = e.get("lod_of")
        if not s or part not in e["name"]: continue
        if s["name"] not in keep: a = L.load(f"{ROOT}/{s['batch']}/meshes/{s['name']}.fbx"); keep = {s["name"]: (a, (by_slot(a), trees(a)), box(a), middles(a, lambda x: x in leafs))}
        a, (s0, t0), b0, st = keep[s["name"]]; q = L.load(f"{b}/{e['files']['fbx']}"); b1 = box(q); why = []
        if q["slots"] != a["slots"]: why.append("slots")
        d = apart(s0, t0, by_slot(q), [x in leafs for x in a["slots"]]) if q["slots"] == a["slots"] else 9.
        if d > LIMIT["colour"]: why.append("colour")
        o = float(np.abs(b1 - b0).max())
        if o > max(LIMIT["bounds"] * float(np.ptp(b0, axis=0).max()), LIMIT["bounds_m"]): why.append("bounds")
        lost = 0
        if st: t = L.BVHTree.FromPolygons(q["V"].tolist(), q["L"][q["T"]].tolist()); lost = sum(t.find_nearest(c.tolist(), r * 1.3)[0] is None for c, r in st)
        if lost: why.append("stones")
        rows.append(dict(name=e["name"], result="FAIL" if why else "PASS", why=why, colour=round(d, 4), bounds_m=round(o, 3), stones=len(st), stones_lost=lost)); print(rows[-1]["result"], e["name"], *why, f"colour {d:.3f} bounds {o:.3f} m stones {len(st)} lost {lost}", flush=True)
    if not part: os.makedirs(f"{b}/validation", exist_ok=True); json.dump(dict(tool="check_levels", limits=LIMIT, levels=rows), open(f"{b}/validation/levels_report.json", "w"), indent=1)
    bad = sum(r["result"] != "PASS" for r in rows); print(f"{b}: {len(rows)} levels, {bad} differ from level 0"); return bool(bad)


if __name__ == "__main__": sys.exit(main())
