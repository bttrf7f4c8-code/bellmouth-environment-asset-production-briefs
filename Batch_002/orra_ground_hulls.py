"""Collision for ground and rock that people walk on: convex tiles with a sloping top, fitted to the finished mesh.

The surface is read on a grid, from above and through openings under a roof. The footprint is divided where the fit is worst until every tile lies close to the surface or the number of hulls is used up."""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

PLANTS = ("Leaf", "Leaves", "Grass", "Fern", "Ivy", "Kelp", "Weed", "Flower", "Sedge", "Reed", "Moss", "Heather", "Petal", "Thrift", "Lichen")

def columns(V, F, st, head=1.0):
    """For every grid column the solid stretches from top to bottom: [(z top, z underside or -inf, slope)]."""
    T = BVHTree.FromPolygons([tuple(v) for v in V], F); lo, hi = V.min(0), V.max(0); n = np.maximum(1, np.round((hi - lo)[:2] / st).astype(int)); d = (hi - lo)[:2] / n; X = lo[0] + (np.arange(n[0]) + .5) * d[0]; Y = lo[1] + (np.arange(n[1]) + .5) * d[1]; dn = Vector((0, 0, -1)); C = {}
    for i, x in enumerate(X):
        for j, y in enumerate(Y):
            z = hi[2] + 1; dep = 0; S = []; top = None
            for _ in range(24):
                h = T.ray_cast(Vector((x, y, z)), dn)
                if h[0] is None: break
                zz, up = h[0].z, h[1].z
                if up > 0:
                    if dep == 0:
                        if S and S[-1][1] - zz < head: top = S.pop()[::2]                 # a slit, not an opening
                        else: top = (zz, up)
                    dep += 1
                elif dep > 0:
                    dep -= 1
                    if dep == 0: S.append((top[0], zz, top[1]))
                z = zz - 1e-4
            if dep: S.append((top[0], -np.inf, top[1]))
            C[i, j] = S
    return C, X, Y, d, lo, hi

def stand(top, under, d, r=.30, step=.60, head=1.8):
    """Where a person fits (radius r) and at what height the round lower end of the body comes to rest. under = underside of what is above, or nan."""
    nx, ny = top.shape; a, c = int(r / d[0]), int(r / d[1]); Z = np.where(np.isfinite(top), top, -np.inf); R = np.full(top.shape, -np.inf); ok = np.isfinite(top)
    for i in range(-a, a + 1):
        for j in range(-c, c + 1):
            q = r * r - (i * d[0]) ** 2 - (j * d[1]) ** 2
            if q < 0: continue
            N = np.full(top.shape, -np.inf); K = np.full(top.shape, np.inf); s0, s1 = (slice(max(0, i), nx + min(0, i)), slice(max(0, j), ny + min(0, j))), (slice(max(0, -i), nx + min(0, -i)), slice(max(0, -j), ny + min(0, -j))); N[s1] = Z[s0]
            if under is not None: K[s1] = np.where(np.isfinite(under[s0]), under[s0], np.inf)
            ok &= (N - Z < step) & (K - Z > head); R = np.maximum(R, N + np.sqrt(q) - r)
    return ok, R

def closed(R, d, r=.30):
    """The surface the round end can touch: narrow gaps between stones are bridged."""
    nx, ny = R.shape; a, c = int(r / d[0]), int(r / d[1]); C = np.full(R.shape, np.inf); Q = np.where(np.isfinite(R), R, np.inf)
    for i in range(-a, a + 1):
        for j in range(-c, c + 1):
            q = r * r - (i * d[0]) ** 2 - (j * d[1]) ** 2
            if q >= 0: s0, s1 = (slice(max(0, i), nx + min(0, i)), slice(max(0, j), ny + min(0, j))), (slice(max(0, -i), nx + min(0, -i)), slice(max(0, -j), ny + min(0, -j))); C[s1] = np.minimum(C[s1], Q[s0] + r - np.sqrt(q))
    return C

def beside(ok, top, d, r=.42, step=.45):
    """Low strips next to the places where one can stand: a hull that reaches over them would keep the body away from the foot of a wall."""
    nx, ny = top.shape; a, c = int(np.ceil(r / d[0])), int(np.ceil(r / d[1])); M = np.zeros(top.shape, bool)
    for i in range(-a, a + 1):
        for j in range(-c, c + 1):
            if (i * d[0]) ** 2 + (j * d[1]) ** 2 > r * r: continue
            s0, s1 = (slice(max(0, i), nx + min(0, i)), slice(max(0, j), ny + min(0, j))), (slice(max(0, -i), nx + min(0, -i)), slice(max(0, -j), ny + min(0, -j))); M[s1] |= ok[s0] & (np.abs(top[s1] - top[s0]) < step)
    return M & ~ok

def grids(C, X, Y, lo, d, foot=0.):
    """Two layers: the ground (lowest solid) and the rock above an opening. Arrays: height to fit, underside, weight, and where one can stand."""
    sh = (len(X), len(Y)); G = [np.full(sh, np.nan), np.full(sh, np.nan), np.zeros(sh)]; U = [np.full(sh, np.nan), np.full(sh, np.nan), np.zeros(sh)]
    for (i, j), S in C.items():
        S = [(t, u if u - lo[2] > .5 else -np.inf, s) for t, u, s in S]
        for k, (t, u, s) in enumerate(S):
            if k == len(S) - 1 and not np.isfinite(u): G[0][i, j], G[1][i, j] = t, s
            elif not np.isfinite(U[0][i, j]): U[0][i, j], U[1][i, j], U[2][i, j] = t, u, s
            else: U[1][i, j] = u                                                          # more than one shelf: taken as one body
    for L, un, sl in ((G, U[1], G[1]), (U, None, U[2])):
        ok, R = stand(L[0], un, d); L[0] = np.where(ok, np.maximum(closed(R, d), L[0]), L[0]); e = np.isfinite(L[0]); L[2] = np.where(ok, 1., np.where(sl > .707, .25, .12)) * e
        if foot: L[2] = np.where(beside(ok, L[0], d) & e, foot, L[2])
    return G, U

def _fit(x, y, z, w):
    A = np.c_[np.ones(len(x)), x, y]; k = w.copy()
    for _ in range(4):
        M = (A * k[:, None]).T @ A + np.eye(3) * 1e-6 * k.sum(); p = np.linalg.solve(M, (A * k[:, None]).T @ z); r = np.abs(A @ p - z); k = w / np.maximum(r, .03)
    return p

class Tile:
    def __init__(s, L, X, Y, a, c, thick):
        s.a, s.c = a, c; ii, jj = np.meshgrid(np.arange(*a), np.arange(*c), indexing="ij"); t = L[0][ii, jj]; ok = np.isfinite(t); s.n = int(ok.sum()); s.err = 0.; s.top = s.bot = None; s.bad = 0.
        if not s.n: return
        x, y = X[ii[ok]], Y[jj[ok]]; w = L[2][ii, jj][ok]; s.o = (x.mean(), y.mean()); x, y = x - s.o[0], y - s.o[1]; s.top = _fit(x, y, t[ok], w); r = np.c_[np.ones(len(x)), x, y] @ s.top - t[ok]
        s.err = float((w * np.minimum(np.abs(r), .8) ** 2).sum() + (.60 if thick else .10) * (~ok).sum()); s.bad = float(np.abs(r[w > .9]).max()) if (w > .9).any() else 0.
        if thick: s.bot = _fit(x, y, L[1][ii, jj][ok], np.ones(len(x))); q = np.c_[np.ones(len(x)), x, y] @ s.bot - L[1][ii, jj][ok]; s.err += float((1. * np.minimum(np.abs(q), .8) ** 2).sum())

def tiles(L, X, Y, nmax, tol, thick, least=2):
    root = Tile(L, X, Y, (0, len(X)), (0, len(Y)), thick); T = [root] if root.n else []; done = set()
    while T and len(T) < nmax:
        T.sort(key=lambda t: -t.err); t = next((q for q in T if id(q) not in done), None)
        if t is None or t.err < tol: break
        best = None; ln = [t.a[1] - t.a[0], t.c[1] - t.c[0]]
        for ax in (0, 1):
            r = (t.a, t.c)[ax]; m = r[1] - r[0]
            if m < 2 * least: continue
            for k in sorted({int(q) for q in np.linspace(r[0] + least, r[1] - least, min(40, m - 2 * least + 1))}):
                p, q = [Tile(L, X, Y, *((h, t.c) if ax == 0 else (t.a, h)), thick) for h in ((r[0], k), (k, r[1]))]; e = p.err + q.err
                if best is None or e < best[0]: best = (e, p, q)
        if best is None: done.add(id(t)); continue
        if best[0] > t.err * .98:                                                          # no single cut helps: halve the longer side and go on from there
            ax = int(ln[1] > ln[0]); m = ((t.a, t.c)[ax][0] + (t.a, t.c)[ax][1]) // 2; p, q = [Tile(L, X, Y, *((h, t.c) if ax == 0 else (t.a, h)), thick) for h in (((t.a, t.c)[ax][0], m), (m, (t.a, t.c)[ax][1]))]; best = (0., p, q)
        T.remove(t); T += [q for q in best[1:] if q.n]
    return T

_D = np.array([(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if (x, y, z) != (0, 0, 0)], float); _D /= np.linalg.norm(_D, axis=1)[:, None]

def islands(V, F):
    """Loose parts of the mesh as lists of triangle numbers; points at one place count as one."""
    _, u = np.unique(np.round(V, 4), axis=0, return_inverse=True); u = u.ravel(); T = u[np.array(F)]; p = np.arange(u.max() + 1)
    while True:
        m = np.minimum.reduce([p[T[:, 0]], p[T[:, 1]], p[T[:, 2]]]); q = p.copy()
        for k in range(3): np.minimum.at(q, T[:, k], m)
        q = q[q]
        if (q == p).all(): break
        p = q
    r = p[T[:, 0]]; o = np.argsort(r, kind="stable"); return np.split(o, np.nonzero(np.diff(r[o]))[0] + 1)

def blocks(V, F, n, small=.30, large=2.6):
    """The n loose stones that stand out most, each as a hull of its own, and the triangles that remain."""
    T = np.array(F); R = []; lo = V[:, 2].min()
    for I in islands(V, F):
        if len(I) < 8: continue
        A, B_, C_ = V[T[I, 0]], V[T[I, 1]], V[T[I, 2]]; P = np.unique(V[T[I]].reshape(-1, 3), axis=0); e = P.max(0) - P.min(0)
        if np.sort(e)[1] < small or e.max() > large: continue
        c = P.mean(0); vol = abs(np.einsum("ij,ij->i", A - c, np.cross(B_ - c, C_ - c)).sum() / 6); H = P[np.unique((P @ _D.T).argmax(0))]; box = _hullvol(H)
        if box <= 0 or not .55 < vol / box < 1.6: continue
        R.append((vol, I, H))
    R.sort(key=lambda q: -q[0]); R = R[:n]; k = np.ones(len(F), bool)
    for _, I, _ in R: k[I] = False
    return [[tuple(round(float(x), 4) for x in p) for p in H] for _, _, H in R], [F[i] for i in np.nonzero(k)[0]]
def _hullvol(P):
    import bmesh
    b = bmesh.new(); [b.verts.new(p) for p in P]; r = bmesh.ops.convex_hull(b, input=b.verts[:]); bmesh.ops.recalc_face_normals(b, faces=b.faces[:]); v = abs(b.calc_volume()); b.free(); return v

def fit(V, F, nmax=24, stones=0, st=None, foot=0., tol=.05, share=.4):
    """Hulls (lists of points) for the ground and, where there is a roof, for the rock above it; `stones` of them go to loose blocks."""
    H = []
    if stones: H, F = blocks(V, F, stones)
    st = st or max(.08, float((V.max(0) - V.min(0))[:2].max()) / 90); C, X, Y, d, lo, hi = columns(V, F, st); G, U = grids(C, X, Y, lo, d, foot); n = nmax - len(H); up = int(np.isfinite(U[0]).sum()); nu = 0 if up * d[0] * d[1] < .25 else max(3, int(round(n * min(share, 2. * up / max(1, np.isfinite(G[0]).sum())))))
    tl = tol / (st * st) * .01
    for L, n, thick in ((G, n - nu, False), (U, nu, True)):
        if not n: continue
        for t in tiles(L, X, Y, n, tl, thick):
            x0, x1, y0, y1 = X[t.a[0]] - d[0] / 2, X[t.a[1] - 1] + d[0] / 2, Y[t.c[0]] - d[1] / 2, Y[t.c[1] - 1] + d[1] / 2; P = []
            for x in (x0, x1):
                for y in (y0, y1):
                    q = np.array([1., x - t.o[0], y - t.o[1]]); zt = min(float(q @ t.top), hi[2]); zb = float(q @ t.bot) if thick else lo[2]; P += [(x, y, max(zt, lo[2] + .02)), (x, y, max(lo[2], min(zb, zt - .05)))]
            H.append([tuple(round(float(c), 4) for c in p) for p in P])
    return H

def ground_mesh(me):
    """Triangles without plants."""
    me.calc_loop_triangles(); nm = [m.name if m else "" for m in me.materials]; V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", V); return V.reshape(-1, 3), [tuple(t.vertices) for t in me.loop_triangles if not ("Soil" not in nm[t.material_index] and any(k in nm[t.material_index] for k in PLANTS))]
def wrap(B, spec):
    """spec: {name: (number of hulls, of these for loose stones, size of a grid cell, weight of the strip at the foot of a wall)}. The core calls d["hull_fn"](mesh) instead of taking d["hulls"]."""
    for it in B.items:
        if it["desc"] in spec: it["fn"] = (lambda f, n: lambda seed, **k: dict(f(seed, **k), hull_fn=lambda me: fit(*ground_mesh(me), *n)))(it["fn"], spec[it["desc"]])
