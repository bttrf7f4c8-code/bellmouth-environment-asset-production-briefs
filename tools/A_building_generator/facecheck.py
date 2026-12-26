#!/usr/bin/env python3
"""Per-face orientation test on finished FBX files. Needs bpy.

    python facecheck.py <batch folder> [--only TEXT]        exit code 1 = turned faces found

A gate that judges whole connected shells misses single turned faces welded to a correct wall (a door jamb, for example). This looks at every sampled face
from both sides, with ground under the asset so that open wall bottoms do not count.
turned = open space can be seen from its back but not from its front.   thin = open space can be seen from both sides (a sheet that vanishes from behind)."""
import sys, os, json
import numpy as np, bpy            # bpy first: it provides mathutils
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def faces(V, T, M, names, samples=6000, rays=48, seed=1, skip=(), ground=None):
    """V vertices, T triangles, M material index per triangle, names per index. Limits shrink with meshes under 1 m. Returns rows (kind, material, centre, area m2 represented, back view share)."""
    P = V[T]; N = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); A = np.linalg.norm(N, axis=1) / 2; q = min(1., float(np.ptp(V, axis=0).max())); ok = A > 1e-6 * q * q; T, P, N, A, M = T[ok], P[ok], N[ok], A[ok], np.asarray(M)[ok]; N = N / (2 * A[:, None])
    lo, hi = V.min(0), V.max(0); z = (lo[2] if ground is None else ground) - 2e-3; g = len(V); GV = [(lo[0] - 90, lo[1] - 90, z), (hi[0] + 90, lo[1] - 90, z), (hi[0] + 90, hi[1] + 90, z), (lo[0] - 90, hi[1] + 90, z)]
    tree = BVHTree.FromPolygons([tuple(v) for v in V] + GV, [tuple(int(i) for i in t) for t in T] + [(g, g + 1, g + 2), (g, g + 2, g + 3)]); r = np.random.default_rng(seed); D = r.normal(size=(rays, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; far = float((hi - lo).max()) * 2 + 1; out = []; w = A.sum() / samples
    for k in r.choice(len(T), samples, p=A / A.sum()):
        if names[M[k]] in skip: continue
        a, b = r.random(2); a, b = (1 - a, 1 - b) if a + b > 1 else (a, b); c = P[k, 0] + (P[k, 1] - P[k, 0]) * a + (P[k, 2] - P[k, 0]) * b; n = N[k]; s = []
        for sg in (1, -1):
            o = Vector(c + n * sg * 6e-4 * q); s.append(sum(tree.ray_cast(o, Vector(d if (d @ n) * sg > 0 else -d), far)[0] is None for d in D) / rays)
        if s[1] >= .06: out.append(("turned" if s[0] == 0 else "thin", names[M[k]], np.round(c, 2), w, s[1]))
    return out

def load(path):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path, use_custom_normals=False); o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); me = o.data; me.calc_loop_triangles(); W = np.array(o.matrix_world); V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", V)
    return V.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3], np.array([t.vertices[:] for t in me.loop_triangles]), [t.material_index for t in me.loop_triangles], [m.name.split(".")[0] for m in me.materials]

def main():
    a = sys.argv[1:]; b = a[0]; only = a[a.index("--only") + 1] if "--only" in a else ""; m = json.load(open(os.path.join(b, "manifest.json"))); two = set(m.get("two_sided", ())) | {q["name"] for q in m["materials"] if q.get("kind") in ("masked", "foliage", "water")}; bad = 0
    for e in m["assets"]:
        if only not in e["name"]: continue
        R = faces(*load(os.path.join(b, e["files"]["fbx"])), skip=two); t = sum(r[3] for r in R if r[0] == "turned"); n = sum(r[3] for r in R if r[0] == "thin"); bad += t > .02; share = lambda k: 100 * sum(r[0] == k for r in R) / 6000; bad += t <= .02 and share("turned") > 2; print(f"{e['name']}: turned {t:.2f} m2 ({share('turned'):.1f} %), thin {n:.2f} m2 ({share('thin'):.1f} %)", flush=True); G = {}
        for k, mt, c, ar, s in R: q = G.setdefault((k, mt), [0, c]); q[0] += ar
        for (k, mt), (ar, c) in sorted(G.items(), key=lambda q: -q[1][0])[:5]: print(f"    {k} {mt} {ar:.2f} m2, for example at {c.tolist()}")
    return 1 if bad else 0

if __name__ == "__main__": sys.exit(main())
