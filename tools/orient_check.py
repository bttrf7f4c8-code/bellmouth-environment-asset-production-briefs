#!/usr/bin/env python3
"""Finds faces that are turned inside out, also on open shells, which the closed-shell test of Tool M cannot judge. Needs bpy.

    python tools/orient_check.py Batch_001 [--only NAME] [--jobs 3] [--limit 0.01]      writes validation/orientation_report.json; exit code 1 = something is turned

An asset fails when more than 1 % of its surface or more than 0.02 m2 is turned.

Method: rays come in from all directions above the ground and hit the finished asset. A connected shell that shows (nearly) only its back side is turned.
Single rays that slip into the thin gap between the front and back of a paper sheet do not count: at least 3 % as many hits as rays aimed at one shell are needed.
Two faces back to back on the same three corners count as a front, whichever of them the ray meets: one of them always faces the eye.
Hollow shapes (ditches, ponds, tunnels) are judged correctly. Water, leaves and other two-sided sheets are skipped, and so are shells nobody can see.
A piece with "faces_inward": true in the manifest (a sky dome) has to show its back side to the outside: for it the same test runs the other way round."""
import sys, os, json, math, hashlib, subprocess; import numpy as np, bpy; from mathutils import Vector; from mathutils.bvhtree import BVHTree
def shells(n, F):
    p = np.arange(n)
    def find(a):
        while p[a] != a: p[a] = p[p[a]]; a = p[a]
        return a
    for f in F:
        r = find(f[0])
        for v in f[1:]: q = find(v); p[q] = r
    return np.array([find(f[0]) for f in F])
def check(path, name, two_sided=(), inward=False):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path, use_custom_normals=False); o = next(q for q in bpy.data.objects if q.type == "MESH" and not q.name.startswith("UCX")); me = o.data; me.calc_loop_triangles(); M = np.array(o.matrix_world)
    V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", V); V = V.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; T = np.array([t.vertices[:] for t in me.loop_triangles]); mt = np.array([t.material_index for t in me.loop_triangles])
    if (np.linalg.det(M[:3, :3]) < 0) != inward: T = T[:, ::-1]
    k = np.round(V * 1e5).astype(np.int64); _, inv = np.unique(k, axis=0, return_inverse=True); inv = inv.ravel(); _, sh = np.unique(shells(inv.max() + 1, inv[T]), return_inverse=True); a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; N = np.cross(b - a, c - a); A = np.linalg.norm(N, axis=1) / 2; N /= np.maximum(2 * A, 1e-15)[:, None]
    K = inv[T]; O_ = np.argsort(K, axis=1); odd = (O_[:, 0] > O_[:, 1]) ^ (O_[:, 1] > O_[:, 2]) ^ (O_[:, 0] > O_[:, 2]); _, g_ = np.unique(np.take_along_axis(K, O_, 1), axis=0, return_inverse=True); g_ = g_.ravel(); m_ = g_.max() + 1; twin = (np.bincount(g_[odd], minlength=m_) > 0)[g_] & (np.bincount(g_[~odd], minlength=m_) > 0)[g_]          # the same three corners once each way round: a sheet with a front on both sides
    slot = [m.name.split(".")[0] if m else "" for m in me.materials]; rg = np.random.default_rng(1); far = float(np.ptp(V, axis=0).max()) * 2 + 1; tree = BVHTree.FromPolygons([tuple(q) for q in V], [tuple(int(i) for i in t) for t in T]); ns = sh.max() + 1; front, back = np.zeros(ns), np.zeros(ns); order = np.argsort(sh, kind="stable"); cuts = np.r_[0, np.nonzero(np.diff(sh[order]))[0] + 1, len(T)]; per = int(np.clip(120000 / ns, 24, 600))
    for i, j in zip(cuts[:-1], cuts[1:]):
        t = order[i:j]; w = A[t] + 1e-12; q = rg.choice(t, per, p=w / w.sum()); r = rg.random((per, 2)); f = r.sum(1) > 1; r[f] = 1 - r[f]; P = a[q] + (b[q] - a[q]) * r[:, :1] + (c[q] - a[q]) * r[:, 1:]; D = rg.normal(size=(per, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; D[:, 2] = np.abs(D[:, 2])
        for o_, d in zip(P + D * far, -D):
            h = tree.ray_cast(Vector(o_), Vector(d), 2 * far)
            if h[0] is not None: (front if twin[h[2]] or N[h[2]] @ d < 0 else back)[sh[h[2]]] += 1
    ar = np.bincount(sh, A, ns); mt0 = mt[order[cuts[:-1]]]; turned = [q for q in range(ns) if back[q] >= max(8, .03 * per) and front[q] < .15 * back[q] and slot[mt0[q]] not in two_sided]; worst = {}
    for q in turned: worst[slot[mt0[q]]] = worst.get(slot[mt0[q]], 0) + 1
    return ar[turned].sum() / max(ar.sum(), 1e-12), float(ar[turned].sum()), worst
def main():
    a = sys.argv[1:]; b = a[0].rstrip("/"); opt = lambda k, d: a[a.index(k) + 1] if k in a else d; lim, only, part = float(opt("--limit", .01)), opt("--only", ""), opt("--part", ""); m = json.load(open(f"{b}/manifest.json")); two = {q["name"] for q in m["materials"] if q.get("kind") in ("water", "masked", "foliage")} | set(m.get("two_sided", ())) | {"M_BM_ReedBlade"}; out = f"{b}/validation/orientation_report.json"
    if not part:                                      # split over a few processes, then merge into one report
        n = int(opt("--jobs", 3)); ps = [subprocess.Popen([sys.executable, os.path.abspath(__file__), *a, "--part", f"{k}/{n}"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True) for k in range(n)]; rows = [json.loads(l[4:]) for p in ps for l in p.communicate()[0].splitlines() if l.startswith("ROW ")]; want = [e["name"] for e in m["assets"] if only in e["name"]]; miss = sorted(set(want) - {r["name"] for r in rows})
        if only and os.path.exists(out): old = {r["name"]: r for r in json.load(open(out))["assets"]}; old.update({r["name"]: r for r in rows}); rows = [old[e["name"]] for e in m["assets"] if e["name"] in old]
        rows.sort(key=lambda r: r["name"]); json.dump(dict(tool="orient_check", method="first hit from outside and above, per connected shell", limit_share=lim, assets=rows), open(out, "w"), indent=1); bad = [r["name"] for r in rows if r["result"] != "PASS"]; [print("TURNED", r["name"], f"{r['turned_share']:.2%} of surface", r["shells"]) for r in rows if r["result"] != "PASS"]; print(f"{b}: {len(rows) - len(bad)} of {len(m['assets'])} face outward", f"| NOT CHECKED {miss}" if miss else ""); return 1 if bad or miss else 0
    k, n = map(int, part.split("/"))
    for e in [e for e in m["assets"] if only in e["name"]][k::n]:
        f = f"{b}/{e['files']['fbx']}"; s, ar, w = check(f, e["name"], two, bool(e.get("faces_inward"))); print("ROW " + json.dumps(dict(name=e["name"], sha256=hashlib.sha256(open(f, "rb").read()).hexdigest(), result="FAIL" if s > lim or ar > .02 else "PASS", turned_share=round(float(s), 5), turned_m2=round(ar, 4), shells=w)), flush=True)
    return 0
if __name__ == "__main__": sys.exit(main())
