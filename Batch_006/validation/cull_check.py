#!/usr/bin/env python3
"""Proves that hidden-face removal takes nothing visible away. Builds each asset with and without it, sends random rays in from all sides
and compares the first hit. Usage: python validation/cull_check.py [NAME,NAME ...]   Writes validation/cull_report.json"""
import sys, os, json, tempfile, shutil; B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, B); sys.dont_write_bytecode = True; names = sys.argv[1] if len(sys.argv) > 1 else ""; tmp = tempfile.mkdtemp(); shutil.copytree(f"{B}/textures", f"{tmp}/textures")
sys.argv = ["g", "--skip-textures", "--no-fbx", "--out", tmp] + (["--only", names] if names else []); import generator as G, orra_core as C; from orra_core import *; from mathutils.bvhtree import BVHTree
keep = {}; f = C.to_mesh
def spy(name, *a, **k):
    me = f(name, *a, **k)
    if name in G.CULL: full = G._to_mesh(name + "_full", *a, **k); keep[name] = [(np.array([v.co[:] for v in q.vertices]), [p.vertices[:] for p in q.polygons]) for q in (full, me)]
    return me
C.to_mesh = spy; G.main(); out = {}; n = 40000
def first_front(t, o, d, far):
    """Distance to the first surface that faces the viewer; backs are looked through, as a one-sided Unreal material does."""
    s = 0.
    for _ in range(24):
        h = t.ray_cast(o + d * s, d, far - s)
        if h[0] is None: return None
        if h[1].dot(d) < 0: return s + h[3]
        s += h[3] + 1e-5
    return None
for nm, (a, b) in keep.items():
    T = [BVHTree.FromPolygons(v.tolist(), p) for v, p in (a, b)]; lo, hi = a[0].min(0), a[0].max(0); c, r = (lo + hi) / 2, float(np.linalg.norm(hi - lo)) / 2 + .5; g = np.random.default_rng(3); O = g.normal(size=(n, 3)); O = O / np.linalg.norm(O, axis=1)[:, None] * r + c; P = lo + (hi - lo) * g.random((n, 3)); D = P - O; D /= np.linalg.norm(D, axis=1)[:, None]; res = dict(above=[0, 0], below=[0, 0]); worst = 0.
    for o, d in zip(O, D):
        o, d = Vector(o), Vector(d); x, y = (first_front(t, o, d, 4 * r) for t in T); k = res["above" if d.z < 0 else "below"]
        if x is None: continue
        k[0] += 1
        if y is None or abs(x - y) > 1e-3: k[1] += 1; worst = max(worst, 9. if y is None else abs(x - y)) if d.z < 0 else worst
    out[nm] = dict(rays_from_above=res["above"][0], changed_from_above=res["above"][1], worst_change_from_above_m=round(worst, 4), rays_from_below=res["below"][0], changed_from_below=res["below"][1], faces_before=len(a[1]), faces_after=len(b[1])); print("CULL", nm, out[nm], flush=True)
R = f"{B}/validation/cull_report.json"; old = json.load(open(R)) if names and os.path.exists(R) else {}; old.update(out); json.dump(old, open(R, "w"), indent=1); shutil.rmtree(tmp)
