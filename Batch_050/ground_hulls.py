"""Collision fitted to the surface that is seen.
Every cell of a plan grid is looked at from above through the whole piece. That gives the floor, and in caves and under ledges also the ceiling and the top of the rock.
The plan is then cut into rectangles on which one sloping plane lies within a few centimetres of the surface, and every rectangle becomes one convex column (UCX).
Hollows lower than `gap` count as solid: nobody stands there."""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def _fit(M):
    """Rest of the plane fit for moment rows (n, x, y, z, xx, xy, yy, xz, yz, zz) -> (sse, coefficients)."""
    n, x, y, z, xx, xy, yy, xz, yz, zz = M.T; A = np.stack([np.stack([n, x, y], 1), np.stack([x, xx, xy], 1), np.stack([y, xy, yy], 1)], 1) + np.eye(3) * 1e-6; b = np.stack([z, xz, yz], 1); c = np.linalg.solve(A, b[..., None])[..., 0]
    return np.maximum(zz - (c * b).sum(1), 0), c

def _bodies(V, F, thin=.15):
    """Faces without roots, drips, pebbles and stalks (bodies whose second-longest side is below `thin`), and for every face whether its body is closed."""
    _, pid = np.unique(np.round(V * 1e5).astype(np.int64), axis=0, return_inverse=True); pid = pid.reshape(-1); G = pid[np.where(F >= 0, F, F[:, :1])]; lab = np.arange(pid.max() + 1)
    while True:
        m = lab[G].min(1); new = lab.copy()
        for i in range(4): np.minimum.at(new, G[:, i], m)
        new = new[new]
        if (new == lab).all(): break
        lab = new
    n = len(lab); lo, hi = np.full((n, 3), 1e9), np.full((n, 3), -1e9); np.minimum.at(lo, lab[pid], V); np.maximum.at(hi, lab[pid], V); e = np.sort(hi - lo, 1)[:, 1]; fl = lab[G[:, 0]]
    E = np.stack([G, np.roll(G, -1, 1)], 2).reshape(-1, 2); f = np.repeat(fl, 4); ok = E[:, 0] != E[:, 1]; E, f = np.sort(E[ok], 1), f[ok]; _, inv, cnt = np.unique(E, axis=0, return_inverse=True, return_counts=True); rim = np.bincount(f, (cnt[inv.reshape(-1)] % 2 == 1) * 1., minlength=n) / np.maximum(np.bincount(f, minlength=n), 1); keep = e[fl] >= thin
    return F[keep], (rim < .002)[fl[keep]]

def look(buf, x0, x1, y0, y1, g, gap):
    """-> floor, ceiling, top per cell (nan = nothing there / no ceiling)."""
    V, F = buf.arrays()[:2]; F, shut = _bodies(V, F); T = BVHTree.FromPolygons([tuple(v) for v in V], [tuple(int(i) for i in f if i >= 0) for f in F]); top = float(V[:, 2].max()) + 1; nx, ny = max(2, round((x1 - x0) / g)), max(2, round((y1 - y0) / g)); gx, gy = (x1 - x0) / nx, (y1 - y0) / ny; Z = np.full((3, ny, nx), np.nan); down = Vector((0, 0, -1))
    def spans(x, y):
        """Heights of the free floor, the ceiling over it and the top. n counts the closed bodies around the point; `skin` is true under an open sheet such as the ground."""
        z, n, skin, tp, low, ceil, over = top, 0, False, None, None, None, None
        for _ in range(80):
            p, N, f, _d = T.ray_cast(Vector((x, y, z)), down)
            if p is None: break
            free = n <= 0 and not skin
            if N[2] >= 0:
                if free:
                    if over is not None and over - p[2] >= gap: low, ceil = p[2], over
                    elif low is None: low = p[2] if tp is None else tp
                    tp = p[2] if tp is None else tp
                if shut[f]: n = max(n, 0) + 1
                else: skin = True
            else:
                if shut[f]: n -= 1; skin = skin and n > 0
                else: skin = False
                if n <= 0 and not skin: over = p[2]
                if tp is None: tp = p[2] + .3; n = 0          # the skin of a cave roof without a top of its own
            z = p[2] - 1e-4
        if tp is None: return None
        if n <= 0 and not skin and over is not None and over >= gap and ceil is None: low, ceil = -.12, over          # rock that stands out over the landscape
        return (tp if low is None else low, np.nan if ceil is None else ceil, tp)
    for j in range(ny):
        for i in range(nx):
            s = [spans(x0 + (i + u) * gx, y0 + (j + v) * gy) for u, v in ((.3, .3), (.7, .7), (.3, .7), (.7, .3), (.5, .5))]; s = np.array([q for q in s if q is not None])
            if len(s) > 2: c = np.isfinite(s[:, 1]); s = s[c] if c.sum() > len(s) / 2 else s[~c]; Z[:, j, i] = np.median(s, 0)          # a single pebble does not lift the floor
    return Z, gx, gy

def cut(maps, tol, most, least=2):
    """maps = list of height maps that are fitted together -> [(a, b, c, d, [plane per map])] in cells."""
    ok = np.isfinite(maps[0]); ny, nx = ok.shape; X, Y = np.meshgrid(np.arange(nx) + .5, np.arange(ny) + .5); w = ok * 1.; I = []
    for Z in maps: z = np.where(ok, Z, 0); I.append(np.zeros((ny + 1, nx + 1, 10))); I[-1][1:, 1:] = np.stack([w, X * w, Y * w, z * w, X * X * w, X * Y * w, Y * Y * w, X * z * w, Y * z * w, z * z * w], -1).cumsum(0).cumsum(1)
    mom = lambda I, a, b, c, d: I[d, b] - I[c, b] - I[d, a] + I[c, a]
    def leaf(a, b, c, d):
        if mom(I[0], a, b, c, d)[0] < 1: return None
        s = slice(c, d), slice(a, b); fit = [_fit(mom(J, a, b, c, d)[None]) for J in I]; worst = max(np.percentile(np.abs((co[0][0] + co[0][1] * X[s] + co[0][2] * Y[s] - Z[s]))[ok[s]], 96) for (_, co), Z in zip(fit, maps)); gain, where = 0, None; holes = mom(I[0], a, b, c, d)[0] < .98 * (b - a) * (d - c)
        if worst > tol or holes:
            K = [("x", k) for k in range(a + least, b - least + 1)] + [("y", k) for k in range(c + least, d - least + 1)]
            if K:
                e = np.zeros(len(K))
                for J in I: A = np.array([mom(J, a, k, c, d) if t == "x" else mom(J, a, b, c, k) for t, k in K]); e += _fit(A)[0] + _fit(mom(J, a, b, c, d) - A)[0]
                if holes:                                                     # also cut along the outline of the area
                    f = np.array([A_[0] for A_ in A]); full = np.array([(k - a) * (d - c) if t == "x" else (b - a) * (k - c) for t, k in K]); rest = (b - a) * (d - c) - full; m0 = mom(I[0], a, b, c, d)[0]; p, q = f / full, (m0 - f) / rest; e = e + .02 * (np.minimum(p, 1 - p) * full + np.minimum(q, 1 - q) * rest)
                k = int(e.argmin()); gain, where = float(sum(q[0][0] for q in fit) - e[k]) + .02 * holes * min(mom(I[0], a, b, c, d)[0], (b - a) * (d - c) - mom(I[0], a, b, c, d)[0]) + 1e-9, K[k]
        return dict(box=(a, b, c, d), c=[q[1][0] for q in fit], gain=gain, cut=where)
    L = [q for q in [leaf(0, nx, 0, ny)] if q]
    while L and len(L) < most:
        k = max(range(len(L)), key=lambda i: L[i]["gain"] if L[i]["cut"] else -1)
        if not L[k]["cut"]: break
        a, b, c, d = L[k]["box"]; t, q = L[k]["cut"]; two = [leaf(a, q, c, d), leaf(q, b, c, d)] if t == "x" else [leaf(a, b, c, q), leaf(a, b, q, d)]; L[k:k + 1] = [p for p in two if p]
    out = []
    for p in L:
        a, b, c, d = p["box"]; s = slice(c, d), slice(a, b)
        if ok[s].mean() >= .3: out.append((a, b, c, d, [lambda i, j, co=co, lo=Z[s][ok[s]].min() - .02, hi=Z[s][ok[s]].max() + .02: float(np.clip(co[0] + co[1] * i + co[2] * j, lo, hi)) for co, Z in zip(p["c"], maps)]))
    return out

def ground_hulls(buf, x0, x1, y0, y1, tol=.05, most=56, g=.125, gap=1.2, roof=36, rtol=.10, bottom=None):
    (Z, C, T), gx, gy = look(buf, x0, x1, y0, y1, g, gap); low = (np.nanmin(Z) - .15) if bottom is None else bottom; H = []
    for a, b, c, d, (f,) in cut([Z], tol, most):
        h = [(x0 + i * gx, y0 + j * gy, f(i, j)) for i in (a, b) for j in (c, d)]
        if max(q[2] for q in h) > low + .03: H.append([(x, y, max(z, low + .02)) for x, y, z in h] + [(x, y, low) for x, y, z in h])
    if np.isfinite(C).sum() > 6:                                              # rock over the head
        P = np.pad(C, 1, constant_values=np.nan); near = np.stack([P[1:-1, :-2], P[1:-1, 2:], P[:-2, 1:-1], P[2:, 1:-1]]); n = np.isfinite(near).sum(0); m = np.where(n, np.nansum(near, 0) / np.maximum(n, 1), np.nan)
        C = np.where(np.isfinite(C) | ~(T - m > .10), C, m)                   # one cell into the solid rock, so that no slit is left between the two kinds of hull
        for a, b, c, d, (f, t) in cut([C, np.where(np.isfinite(C), T, np.nan)], rtol, roof): H.append([(x0 + i * gx, y0 + j * gy, z) for i in (a, b) for j in (c, d) for z in (min(f(i, j), t(i, j) - .04), t(i, j))])
    return H
