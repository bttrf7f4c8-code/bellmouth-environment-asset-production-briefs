"""Fits the open end of a module to the end outline of the piece it joins, so that no light shows through the joint.

The outlines in end_profiles.json were read from the finished FBX files of the partner modules (Batch_002: ORRA-0121, 0126, 0130, 0138; this batch: ORRA-0621).
Vertices in the end plane go to the partner's outline (they move 1 to 4 cm); the shift fades out over the next 0.7 m of the module.
    python weld.py            reads the partner outlines again (needs the meshes of Batch_002 and of this batch)"""
import json, math, numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent; FILE = HERE / "end_profiles.json"

def near(P, S):
    """Nearest point of the segments S (n, 2, 2) for every point of P."""
    N = np.empty_like(P)
    for i in range(0, len(P), 200):
        p = P[i:i + 200]; a, b = S[:, 0], S[:, 1]; d = b - a; L = np.maximum((d ** 2).sum(1), 1e-12); t = np.clip(((p[:, None] - a) * d).sum(-1) / L, 0, 1); q = a + t[..., None] * d; k = ((p[:, None] - q) ** 2).sum(-1).argmin(1); N[i:i + 200] = q[np.arange(len(p)), k]
    return N

def fit(me, x, y, yaw, segs, fall=.7, cap=.12):
    """Move the end of mesh me at the plane through (x, y) that looks towards yaw onto the outline segs, given as (across, up) in that plane."""
    n = len(me.vertices); V = np.empty(n * 3); me.vertices.foreach_get("co", V); V = V.reshape(-1, 3); me.calc_loop_triangles(); T = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get("vertices", T); T = T.reshape(-1, 3)
    a = math.radians(yaw); d, e = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)]); w = -(V[:, :2] - [x, y]) @ d; U = np.stack([(V[:, :2] - [x, y]) @ e, V[:, 2]], 1); on = np.abs(w) < 4e-4; t = T[on[T].sum(1) == 2]; E = np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]); E = E[on[E].all(1)]; I = np.unique(E)
    P = U[I]; N = near(P, segs); r = np.linalg.norm(N - P, axis=1); D = (N - P) * np.clip((cap - r) / .03, 0, 1)[:, None]                                      # deeper parts without a partner stay where they are
    Q = np.unique(segs.reshape(-1, 2).round(5), axis=0); at = {k: j for j, k in enumerate(I)}; E_ = np.array([[at[p], at[q]] for p, q in E]); used = np.zeros(len(I), bool)
    miss = np.linalg.norm(near(Q, (P + D)[E_]) - Q, axis=1)                                                                                                     # corners of the partner that the first pass cuts off
    for j in np.argsort(-miss):
        if miss[j] < .002 or miss[j] > .06: continue
        c = np.linalg.norm(P + D - Q[j], axis=1) + used; k = int(c.argmin())
        if c[k] < .045: D[k] = Q[j] - P[k]; used[k] = True
    near_ = np.flatnonzero((w > -1e-3) & (w < fall)); M = np.zeros((len(near_), 2))
    for i in range(0, len(near_), 400):
        q = np.linalg.norm(U[near_[i:i + 400], None] - P, axis=2); k = np.argpartition(q, 5, axis=1)[:, :6]; g = 1 / (np.take_along_axis(q, k, 1) + 1e-5) ** 3; M[i:i + 400] = (g[..., None] * D[k]).sum(1) / g.sum(1)[:, None]
    f = np.clip(1 - np.maximum(w[near_], 0) / fall, 0, 1); f = f * f * (3 - 2 * f); M *= f[:, None]; V[near_, :2] += M[:, :1] * e; V[near_, 2] += M[:, 1]; me.vertices.foreach_set("co", V.ravel()); me.update()
    return float(r[r < cap].max()) if (r < cap).any() else 0.

def refill(me, x, y, yaw):
    """Fill the open end again along the finished outline: the strips of the closing sheet would tear where the outline has moved."""
    import bmesh; from mathutils import Vector; from mathutils.geometry import delaunay_2d_cdt
    a = math.radians(yaw); d, e = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)]); bm = bmesh.new(); bm.from_mesh(me); uv, col = bm.loops.layers.uv["UVMap"], bm.loops.layers.float_color["Col"]
    on = {v for v in bm.verts if abs((v.co.x - x) * d[0] + (v.co.y - y) * d[1]) < 4e-4}; sheet = [q for q in bm.faces if all(v in on for v in q.verts) and q.normal.x * d[0] + q.normal.y * d[1] > .9]; at = lambda v: ((v.co.x - x) * e[0] + (v.co.y - y) * e[1], v.co.z); P, ids, nb = [], {}, {}
    ext = sorted((min(at(v)[0] for v in q.verts), max(at(v)[0] for v in q.verts), i) for i, q in enumerate(sheet)); G = []                                      # a gully shows two such ends in one plane: take the one that starts at this joint
    for p, q, i in ext:
        if G and p < G[-1][1] + .10: G[-1][1] = max(G[-1][1], q); G[-1][2].append(i)
        else: G.append([p, q, [i]])
    g0 = min((g for g in G if len(g[2]) > 20), key=lambda g: min(abs(g[0]), abs(g[1]))); sheet = [sheet[i] for i in g0[2]]; old = sum(q.calc_area() for q in sheet); ss = set(sheet)
    def pid(v):
        k = tuple(round(c, 4) for c in at(v))
        if k not in ids: ids[k] = len(P); P.append(at(v))
        return ids[k]
    for q in bm.edges:
        if q.verts[0] in on and q.verts[1] in on and all(g0[0] - .3 < at(v)[0] < g0[1] + .3 for v in q.verts) and any(g not in ss for g in q.link_faces):
            i, j = pid(q.verts[0]), pid(q.verts[1])
            if i != j: nb.setdefault(i, set()).add(j); nb.setdefault(j, set()).add(i)
    best = []; seen = set()
    for s in [i for i in nb if len(nb[i]) == 1]:                                                                                                                # chains from an open end; the longest one is the ground or the cliff itself
        c = [s]
        while True:
            n = [j for j in nb[c[-1]] if j not in c[-2:-1] and j not in seen]
            if not n: break
            c.append(n[0]); seen.add(n[0])
        L = sum(math.dist(P[p], P[q]) for p, q in zip(c, c[1:]))
        if not best or L > best[0]: best = (L, c)
    U = np.array([at(v) for q in sheet for v in q.verts]); lo, hi = U.min(0), U.max(0); C = [P[i] for i in best[1]]
    if C[0][1] > C[-1][1]: C = C[::-1]
    side = lo[0] if abs(C[-1][0] - lo[0]) < abs(C[-1][0] - hi[0]) else hi[0]
    for back in (side, lo[0] + hi[0] - side):                                                                                                                # the outline can end in the middle of a deep piece (ORRA-1128): then the other side is its back
        loop = C + [(back, C[-1][1]), (back, lo[1]), (C[0][0], lo[1])]; loop = [p for p, q in zip(loop, loop[1:] + loop[:1]) if math.dist(p, q) > 1e-4]; n = len(loop)
        co, _, fa, *_ = delaunay_2d_cdt([Vector(p) for p in loop], [(i, (i + 1) % n) for i in range(n)], [], 1, 1e-6); area = sum(abs((co[b] - co[a_]).cross(co[c] - co[a_])) / 2 for a_, b, c in fa)
        if .9 < area / old < 1.12: break
    if not .9 < area / old < 1.12: bm.free(); print(f"  end at {x:g}, {y:g}: outline gives {area:.2f} m2, the old sheet has {old:.2f} m2, kept as it was"); return False
    m, cv = sheet[0].material_index, tuple(sheet[0].loops[0][col]); import orra_core; T = orra_core.TILE_M[me.materials[m].name]; bmesh.ops.delete(bm, geom=sheet, context="FACES"); vs = [bm.verts.new((x + e[0] * p.x, y + e[1] * p.x, p.y)) for p in co]
    for tri in fa:
        q = bm.faces.new([vs[i] for i in tri]); q.normal_update()
        if q.normal.x * d[0] + q.normal.y * d[1] < 0: q.normal_flip()
        q.material_index = m; q.smooth = True
        for l in q.loops: l[uv].uv = (((l.vert.co.x - x) * e[0] + (l.vert.co.y - y) * e[1]) / T, l.vert.co.z / T); l[col] = cv
    loose = [v for v in bm.verts if not v.link_faces]; bmesh.ops.delete(bm, geom=loose, context="VERTS"); bm.to_mesh(me); bm.free(); me.update(); return True

def ends(*jobs):
    """Post step for a build: jobs = (x, y, yaw, [(outline key, shift across, shift up), ...], mirrored)."""
    def run(me):
        J = json.loads(FILE.read_text())
        for x, y, yaw, keys, mir in jobs: S = np.concatenate([np.array(J[k]).reshape(-1, 2, 2) * [-1 if mir else 1, 1] + [du, dz] for k, du, dz in keys]); fit(me, x, y, yaw, S); refill(me, x, y, yaw)
    return run

def extract():
    import sys; sys.argv = [sys.argv[0]]; sys.path.insert(0, str(HERE.parent / "tools" / "seam_check")); import seam_check as C
    src = dict(cliff6_end=("Batch_002", "0121", 8, 0, 0), bank_end=("Batch_002", "0126", 6, 0, 0), terrace_end=("Batch_002", "0130", 8, 0, 0), gully_high_end=("Batch_002", "0138", 6, 0, 0), cliff3_end=("Batch_032", "0621", 4, 0, 0))
    FILE.write_text(json.dumps({k: C.outline(v).reshape(-1, 4).round(5).tolist() for k, v in src.items()}).replace("], [", "],\n[")); print({k: len(v) for k, v in json.loads(FILE.read_text()).items()})
if __name__ == "__main__": extract()
