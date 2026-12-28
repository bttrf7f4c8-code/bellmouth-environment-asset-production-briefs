#!/usr/bin/env python3
"""Tests a finished layout with the real collision hulls of the pieces:   python tools/placement/layout_check.py <layout folder> [--tol 0.04]

1. Do hulls of two pieces stand in each other by more than --tol metres? Pairs that were joined or allowed on purpose (layout.json, "may_touch") do not count as faults, but the ones that really overlap are counted and written to layout_check.json with their depth; --strict lists them on the screen. Look at them: a pair allowed by a careless rule hides a real collision.
2. Can a player-sized body (radius 0.36 m, height 1.92 m, step 0.45 m, as in tool Q) walk from "walk": {"start": [[x, y, z], ...]} to every {"reach": [{"name": ..., "at": [x, y, z]}]}? "cell": 0.25 in "walk" makes the search coarser and faster for large open ground.
   Stand-in ground comes from "view": {"ground": [{"points": [[x, y], ...], "z": 0}]} or, if it is uneven, from "ground_file"; "walk": false keeps a wide polygon out of the walk. Generated pieces without hulls (land) are walked on as they are.
Writes layout_check.json. Needs Blender's Python module (bpy). This is not a test in Unreal."""
import argparse, json, os, sys
import bpy, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, "tools", "Q_walk_check")]; sys.dont_write_bytecode = True
import orra_place as O
import walk_check as WALK


def hulls(path):
    """Convex hulls of an FBX: [(points, faces)], metres, Blender axes."""
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path); H = []
    for o in bpy.data.objects:
        if o.type == "MESH" and o.name.startswith("UCX"): M = np.array(o.matrix_world); H.append((np.array([v.co[:] for v in o.data.vertices]) @ M[:3, :3].T + M[:3, 3], [tuple(p.vertices) for p in o.data.polygons]))
    return H


def surface(path):
    """Triangles of a generated piece without hulls (land), water left out: it is walked on as it is."""
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path); V, F, n = [], [], 0
    for o in bpy.data.objects:
        if o.type == "MESH" and not o.name.startswith("UCX"): M = np.array(o.matrix_world); wet = [bool(m) and "Water" in m.name for m in o.data.materials]; V.append(np.array([v.co[:] for v in o.data.vertices]) @ M[:3, :3].T + M[:3, 3]); F += [tuple(i + n for i in p.vertices) for p in o.data.polygons if not (wet and wet[p.material_index])]; n += len(V[-1])
    return (np.vstack(V), F) if F else None


def normals(V, F):
    N = np.array([np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]) for f in F]); l = np.linalg.norm(N, axis=1); N = N[l > 1e-12] / l[l > 1e-12, None]; return np.unique(np.round(N * np.sign(N[np.arange(len(N)), abs(N).argmax(1)])[:, None], 4), axis=0)


def depth(A, B):
    """How far two convex bodies stand in each other, measured along their face normals (0 = apart)."""
    (V, N), (W, M) = A, B; X = np.vstack([N, M]); a, b = V @ X.T, W @ X.T; return float(np.minimum(a.max(0) - b.min(0), b.max(0) - a.min(0)).min())


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("folder"); p.add_argument("--tol", type=float, default=.04); p.add_argument("--no-walk", action="store_true"); p.add_argument("--strict", action="store_true", help="list the overlapping pairs that were allowed on purpose as well"); a = p.parse_args(); D = json.load(open(os.path.join(a.folder, "layout.json"), encoding="utf-8")); R = D["placements"]; free = {tuple(x) for x in D.get("may_touch", [])}; lib = {}
    own = {}
    for n, b in sorted({(r["asset"], r["batch"]) for r in R}):
        f = os.path.join(a.folder, "generated", n + ".fbx") if b == "generated" else os.path.join(ROOT, b, "meshes", n + ".fbx"); lib[n] = hulls(f)
        if b == "generated" and not lib[n]: own[n] = surface(f)
    S = []
    for r in R:
        M = np.array(O.matrix(r["yaw_deg"], r["pitch_deg"], r["roll_deg"])); T = np.array([r["x_m"], r["y_m"], r["z_m"]]); h = [(V * r["scale"] @ M.T + T, F) for V, F in lib[r["asset"]]]; S.append((r, [(V, normals(V, F), F) for V, F in h], np.min([V.min(0) for V, _ in h], 0) if h else None, np.max([V.max(0) for V, _ in h], 0) if h else None))
    hits, meant = [], []
    for i, (r, A, l0, h0) in enumerate(S):
        for q, B, l1, h1 in S[i + 1:]:
            if not A or not B or (np.minimum(h0, h1) - np.maximum(l0, l1) <= a.tol).any(): continue
            d, at = 0., None
            for V, N, _ in A:
                for W, M, _ in B:
                    lo, hi = np.maximum(V.min(0), W.min(0)), np.minimum(V.max(0), W.max(0))
                    if (hi - lo > a.tol).all(): e = depth((V, N), (W, M)); d, at = (e, (lo + hi) / 2) if e > d else (d, at)
            if d > a.tol: (meant if (r["id"], q["id"]) in free or (q["id"], r["id"]) in free else hits).append(dict(a=r["id"], b=q["id"], a_name=r["asset"], b_name=q["asset"], depth_m=round(d, 3), at_m=[round(float(v), 2) for v in at]))
    out = dict(layout=D["name"], pieces=len(R), without_hulls=sorted(n for n, h in lib.items() if not h), hulls=sum(len(x[1]) for x in S), stand_in_each_other=hits, overlap_on_purpose=meant, walk=None); W = D.get("walk")
    if W and not a.no_walk:
        V, F, n = [], [], 0
        for _, H, _, _ in S:
            for P, _, f in H: V.append(P); F += [[i + n for i in t] for t in f]; n += len(P)
        for r in R:
            if own.get(r["asset"]): P, f = own[r["asset"]]; V.append(P * r["scale"] @ np.array(O.matrix(r["yaw_deg"], r["pitch_deg"], r["roll_deg"])).T + np.array([r["x_m"], r["y_m"], r["z_m"]])); F += [tuple(i + n for i in t) for t in f]; n += len(P)
        for g in D.get("view", {}).get("ground", []):
            if g.get("walk") is False: continue
            P = np.array([(x, y, g.get("z", 0.)) for x, y in g["points"]]); V.append(P); F.append([i + n for i in range(len(P))]); n += len(P)
        GV, GF, _ = O.ground_file(a.folder, D.get("view", {}))
        if GV: V.append(np.array(GV)); F += [tuple(i + n for i in f) for f in GF]
        WALK.G = W.get("cell", WALK.G); way, _, _ = WALK.flood(np.vstack(V), F, .36, 1.92, -1e9, limit=1500000, start=W["start"]); res = []
        for q in W["reach"]: d = way - np.array(q["at"]); near = (np.hypot(d[:, 0], d[:, 1]) < .45) & (abs(d[:, 2]) < .5); res.append(dict(name=q["name"], at=q["at"], reached=bool(near.any())))
        out["walk"] = dict(cells=len(way), stopped_at_limit=len(way) >= 1500000, reach=res)
    blanket = O.everything_allowed(len(R), len(free)); out["everything_allowed"] = blanket          # a layout that allows every pair has not been tested
    out["passed"] = not hits and not blanket and all(q["reached"] for q in (out["walk"] or {}).get("reach", [])); json.dump(out, open(os.path.join(a.folder, "layout_check.json"), "w"), indent=1)
    if blanket: print("%s: NOT TESTED, the layout allows all pairs to stand in each other. Name the intended ones with allow_named() and run this again." % D["name"])
    print("%s: %d pieces, %d hulls, %d pairs stand in each other (%d more overlap on purpose)%s" % (D["name"], len(R), out["hulls"], len(hits), len(meant), "" if not out["walk"] else ", %d of %d places reached on foot" % (sum(q["reached"] for q in res), len(res)))); [print("  ", h["a"], h["a_name"], "/", h["b"], h["b_name"], h["depth_m"], "m at", h["at_m"]) for h in sorted(hits, key=lambda h: -h["depth_m"])[:40]]
    if a.strict: [print("   on purpose:", h["a"], h["a_name"], "/", h["b"], h["b_name"], h["depth_m"], "m at", h["at_m"]) for h in sorted(meant, key=lambda h: -h["depth_m"])]
    if out["walk"]: [print("   not reached:", q["name"], q["at"]) for q in res if not q["reached"]]
    if out["walk"] and out["walk"]["stopped_at_limit"] and any(not q["reached"] for q in res): print("   the search stopped at its limit of 1,500,000 cells: \"not reached\" proves nothing here. Set a larger \"cell\" in \"walk\" or a start closer by.")
    sys.exit(0 if out["passed"] else 1)


if __name__ == "__main__": main()
