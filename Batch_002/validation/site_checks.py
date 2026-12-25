"""Batch_002 checks that the generic FBX validator does not cover. Reads the exported FBX files, writes site_checks.json next to this file.
    python validation/site_checks.py
1 seams between neighbouring modules, also between two different assets (cliff to cave: only the front 2.6 m, the cave shell runs deeper into the hill)   2 walk corridor of the cave, against render mesh and collision
3 headroom under the ledge and the shelter   4 slope of the surfaces meant for walking, against the figures quoted in the manifest notes"""
import bpy, json, math, os, sys, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); M = {a["name"]: a for a in json.load(open(f"{R}/manifest.json", encoding="utf-8"))["assets"]}; C = {}

def load(num, hull=False):
    nm = next(n for n, a in M.items() if a["asset_id"] == f"ORRA-{num:04d}" and a["role"] == "primary")
    if nm not in C:
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{R}/meshes/{nm}.fbx"); out = {"render": [], "ucx": []}
        for o in bpy.data.objects:
            if o.type != "MESH": continue
            me = o.data; W = np.array(o.matrix_world); v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3) @ W[:3, :3].T + W[:3, 3]; me.calc_loop_triangles(); t = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get("vertices", t); out["ucx" if o.name.startswith("UCX_") else "render"].append((v, t.reshape(-1, 3)))
        C[nm] = out
    L = C[nm]["ucx" if hull else "render"]; n = np.cumsum([0] + [len(v) for v, _ in L]); return np.concatenate([v for v, _ in L]), np.concatenate([t + k for (_, t), k in zip(L, n)])

def end_profile(num, x):
    """Welded cut line at the module end: vertices of open edges lying in the plane."""
    v, t = load(num); u, inv = np.unique(np.round(v * 1e5).astype(np.int64), axis=0, return_inverse=True); t = inv.ravel()[t]; p = u / 1e5; e = np.sort(np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), 1); e = e[e[:, 0] != e[:, 1]]; q, c = np.unique(e, axis=0, return_counts=True); q = q[c == 1]; q = q[(np.abs(p[q][:, :, 0] - x) < 1e-3).all(1)]; return p[np.unique(q)][:, 1:]

def seam(a, xa, b, xb, front=None):
    P, Q = end_profile(a, xa), end_profile(b, xb)
    if front: P, Q = P[P[:, 0] < front], Q[Q[:, 0] < front]
    def far(A, B): return np.array([np.hypot(*(B - p).T).min() for p in A])
    if not len(P) or not len(Q): return dict(ok=False, points=[len(P), len(Q)])
    d = np.r_[far(P, Q), far(Q, P)] * 1000; return dict(ok=bool((d > 1.).mean() < .01), points=[len(P), len(Q)], max_mm=round(float(d.max()), 2), share_over_1mm=round(float((d > 1.).mean()), 4))

def bvh(num, hull=False): v, t = load(num, hull); return BVHTree.FromPolygons([Vector(p) for p in v], t.tolist())
def box(x0, x1, y0, y1, z0, z1):
    p = [Vector((x, y, z)) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; return BVHTree.FromPolygons(p, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
def slopes(num, x, y, z, nmin=.5):
    v, t = load(num); a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; n = np.cross(b - a, c - a); A = np.linalg.norm(n, axis=1); ok = A > 1e-12; n, A, m = n[ok] / A[ok][:, None], A[ok] / 2, ((a + b + c) / 3)[ok]
    k = (n[:, 2] > nmin) & (m[:, 0] > x[0]) & (m[:, 0] < x[1]) & (m[:, 1] > y[0]) & (m[:, 1] < y[1]) & (m[:, 2] > z[0]) & (m[:, 2] < z[1]); s = (n[k] * A[k][:, None]).sum(0); s /= np.linalg.norm(s); d = np.degrees(np.arccos(np.clip(n[k][:, 2], -1, 1))); o = np.argsort(d); cw = np.cumsum(A[k][o]) / A[k].sum()
    return dict(mean_plane_deg=round(math.degrees(math.acos(s[2])), 1), local_median_deg=round(float(d[o][np.searchsorted(cw, .5)]), 1), local_p90_deg=round(float(d[o][np.searchsorted(cw, .9)]), 1))
def headroom(num, xs, ys, floor=0.):
    T = bvh(num); H = []
    for x in xs:
        for y in ys:
            f = T.ray_cast(Vector((x, y, floor + .9)), Vector((0, 0, -1)))[0]; r = T.ray_cast(Vector((x, y, floor + .9)), Vector((0, 0, 1)))[0]; fz = f.z if f is not None else floor
            if r is not None: H.append(r.z - fz)
    return dict(samples=len(H), min_m=round(min(H), 2), p10_m=round(float(np.percentile(H, 10)), 2), median_m=round(float(np.median(H)), 2)) if H else dict(samples=0)

if __name__ == "__main__":
    out = dict(seams={}, corridor={}, headroom={}, slopes={})
    for k, a in (("0121|0121", (121, 8, 121, 0)), ("0121|0128", (121, 8, 128, 0, 2.6)), ("0128|0121", (128, 8, 121, 0, 2.6)), ("0128|0128", (128, 8, 128, 0)), ("0126|0126", (126, 6, 126, 0)), ("0130|0130", (130, 8, 130, 0)), ("0130|0139", (130, 8, 139, 0)), ("0133|0133", (133, 8, 133, 0)), ("0137|0137", (137, 8, 137, 0))): out["seams"][k] = seam(*a)
    c = (3.15, 4.95, -.6, 4.0, .20, 2.40); B = box(*c); V = load(128)[0]; inside = lambda V: int(((V[:, 0] > c[0]) & (V[:, 0] < c[1]) & (V[:, 1] > c[2]) & (V[:, 1] < c[3]) & (V[:, 2] > c[4]) & (V[:, 2] < c[5])).sum())
    out["corridor"]["ORRA-0128"] = dict(box_m=c, render_hits=len(B.overlap(bvh(128))) + inside(V), collision_hits=len(B.overlap(bvh(128, True))) + inside(load(128, True)[0]))
    out["headroom"]["ORRA-0127"] = headroom(127, np.linspace(-1.6, .9, 9), np.linspace(-1.0, -.35, 4)); out["headroom"]["ORRA-0129"] = headroom(129, np.linspace(-2., 2., 9), np.linspace(.35, 1.3, 5))
    for k, a in {"ORRA-0126 foot": (126, (0, 6), (-1.3, .3), (-1, .3)), "ORRA-0127 top": (127, (-2, 2), (-1.1, 1.), (2.3, 3.)), "ORRA-0130 lower tread": (130, (0, 8), (1.1, 2.0), (.8, 1.4)), "ORRA-0131 mound": (131, (-2.4, 2.4), (-2, 2), (.05, 2)), "ORRA-0132 top": (132, (-1.8, 1.8), (-1.2, 1.2), (.2, 1)), "ORRA-0133 seaward": (133, (0, 8), (.3, 2.2), (-1, 2)), "ORRA-0133 landward": (133, (0, 8), (2.9, 3.8), (-1, 2)), "ORRA-0136 sides": (136, (-1.5, 1.5), (-1.3, 1.3), (-.25, -.02)), "ORRA-0137 treads": (137, (0, 8), (0, 5), (-1.2, .2)), "ORRA-0138 rim": (138, (.3, 5.7), (2.6, 3.9), (.5, 4)), "ORRA-0139 slope side": (139, (3.4, 4), (.3, 3.7), (-.1, 2.3)), "ORRA-0125 slope": (125, (-1.5, 1.5), (.8, 4.1), (0, 4)), "ORRA-0128 floor": (128, (3.1, 5.), (.8, 4.2), (-.2, .4))}.items(): out["slopes"][k] = slopes(*a, nmin=.7 if "tread" in k or "top" in k else .3)
    json.dump(out, open(f"{R}/validation/site_checks.json", "w"), indent=1); print(json.dumps(out, indent=1)); sys.exit(0 if all(s["ok"] for s in out["seams"].values()) and not sum(out["corridor"]["ORRA-0128"][k] for k in ("render_hits", "collision_hits")) else 1)
