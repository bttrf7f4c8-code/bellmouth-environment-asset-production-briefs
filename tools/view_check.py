#!/usr/bin/env python3
"""Can a player ever see the back of a surface?   python tools/view_check.py <batch folder> [--only TEXT] [--rays N]      Needs bpy.

Two sets of eyes look at every finished FBX:
  standing: 0.5 m and 1.65 m above the walkable top of the asset, looking in all directions (streets, terrain, rooms),
  around:   on circles round the asset at 0.4 m, 1.65 m and above its top, looking at it (props, buildings).
Eyes that end up inside a solid part are dropped.
A ray that first meets the BACK of a face is a hole for the player: engines do not draw it. Two-sided materials (leaves, glass, water) are left out.
Open rims are normal for terrain pieces: "around" sees behind them, a neighbour or the landscape closes them. "standing" should be near 0.
"""
import json, math, os, sys
import numpy as np, bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def load(path):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path, use_custom_normals=False); o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); me = o.data; me.calc_loop_triangles(); V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", V); W = np.array(o.matrix_world); return V.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3], np.array([t.vertices[:] for t in me.loop_triangles]), np.array([t.material_index for t in me.loop_triangles]), [m.name.split(".")[0] for m in me.materials]

def look(V, T, M, names, skip, rays=6000, seed=3):
    keep = ~np.isin(M, [i for i, n in enumerate(names) if n in skip]); T, M = T[keep], M[keep]
    if not len(T): return {}
    P = V[T]; N = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); A = np.linalg.norm(N, axis=1) / 2; lo, hi = V.min(0), V.max(0); ext = hi - lo; tree = BVHTree.FromPolygons([tuple(v) for v in V], [tuple(map(int, t)) for t in T]); r = np.random.default_rng(seed); out = {}
    def run(name, O, D):
        hit = back = 0; W = {}
        for o, d in zip(O, D):
            loc, n, i, _ = tree.ray_cast(Vector(o), Vector(d))
            if loc is None: continue
            hit += 1
            if N[i] @ d > 1e-9 and A[i] > 1e-8: back += 1; q = W.setdefault(names[M[i]], [0, [round(float(v), 2) for v in loc]]); q[0] += 1
        out[name] = (back, hit, W)
    def inside(o):                                                       # crossings with their sign along 9 rays: more ways out than in = the eye is inside a solid part
        c = []
        for q in r.normal(size=(9, 3)):
            q /= np.linalg.norm(q); p, n = Vector(o), 0
            for _ in range(60):
                h = tree.ray_cast(p, Vector(q))
                if h[0] is None: break
                n += 1 if N[h[2]] @ q > 0 else -1; p = h[0] + Vector(q) * 2e-5
            c.append(n)
        return np.median(c) > 0
    def under(o):                                                        # a sheet of ground overhead and backs all around = the eye is below the terrain, on the buried part of a stone
        up = tree.ray_cast(Vector(o), Vector((0, 0, 1)))
        if up[0] is None or N[up[2]][2] <= 0: return False
        H = [(N[h[2]] @ q > 0) for q in r.normal(size=(80, 3)) for h in (tree.ray_cast(Vector(o), Vector(q / np.linalg.norm(q))),) if h[0] is not None]; return np.mean(H) > .35
    ok = N[:, 2] / np.maximum(2 * A, 1e-12) > .6; O = []
    if (A * ok).sum() > .25 * max(ext[0] * ext[1], 1e-6) and min(ext[0], ext[1]) > .9:                                                    # something to stand on
        for k in r.choice(len(T), 90, p=A * ok / (A * ok).sum()):
            q = P[k].mean(0)
            for h in (.5, 1.65):
                if tree.ray_cast(Vector(q + [0, 0, .01]), Vector((0, 0, 1)), h + .15)[0] is None: O.append(q + [0, 0, h])
        O = [o for o in O if not inside(o)]
        n0 = len(O); O = [o for o in O if not under(o)]; out["_under"] = n0 - len(O)
    if O: O = np.array(O)[r.integers(0, len(O), rays)]; d = r.normal(size=(rays, 3)); run("standing", O, d / np.linalg.norm(d, axis=1)[:, None])
    c = (lo + hi) / 2; R = np.hypot(ext[0], ext[1]) / 2; n = rays; a = r.uniform(0, 2 * np.pi, n); g = lo[2]; z = np.choose(r.integers(0, 3, n), [np.full(n, max(g, 0.) + .4), np.full(n, max(g, 0.) + 1.65), np.full(n, hi[2] + .3 * R + .3)]); rr = R * r.uniform(1.15, 2.2, n) + .3; O = np.stack([c[0] + rr * np.cos(a), c[1] + rr * np.sin(a), z], 1); k = r.choice(len(T), n, p=A / A.sum()); q = P[k].mean(1); d = q - O; run("around", O, d / np.linalg.norm(d, axis=1)[:, None]); return out

def main():
    a = sys.argv[1:]; b = a[0]; only = a[a.index("--only") + 1].split(",") if "--only" in a else [""]; rays = int(a[a.index("--rays") + 1]) if "--rays" in a else 6000; m = json.load(open(os.path.join(b, "manifest.json"))); skip = {q["name"] for q in m["materials"] if q.get("kind") in ("masked", "foliage", "glass", "water", "emissive")}; bad = 0
    for e in m["assets"]:
        if not any(t in e["name"] for t in only): continue
        R = look(*load(os.path.join(b, e["files"]["fbx"])), skip, rays); L = []
        u = R.pop("_under", 0)
        for k, (bk, h, W) in R.items():
            s = bk / max(h, 1); bad += k == "standing" and s > .004; L.append(f"{k} {100 * s:.2f} %" + ("" if s < .002 else " " + ", ".join(f"{n} {w[0]} at {w[1]}" for n, w in sorted(W.items(), key=lambda q: -q[1][0])[:3])))
        print(f"{e['name']}: " + " | ".join(L) + (f" | {u} viewpoints dropped as underground (on open rooms: look there yourself)" if u else ""), flush=True)
    return 1 if bad else 0

if __name__ == "__main__": sys.exit(main())
