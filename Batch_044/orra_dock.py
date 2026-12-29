"""Parts that hung in the air are brought to where they belong.

Every part is named by hand in PARTS (dock_list.py): piece -> [(middle of the part, what to do, ...)]. Nothing moves that is not in the list.
  "to" [, sink]      the shortest way to the nearest surface, and `sink` metres into it (.004)
  "down" [, sink]    straight down until it rests
  "rest" [, share]   a stone on a slope: straight down until `share` (.4) of its underside is in the ground, at most 45 % of its height
  "up" [, sink]      straight up until it touches
  "along", (x, y, z) [, sink]  in this direction until it touches
  "by", (x, y, z)    this far
  "reach" [, over]   its near end is drawn out to the nearest surface (`over` = .006 into it), its far end stays
  "both" [, over]    the same at both ends
  "out"              left out
(None, "rod", p, q, radius, material [, sides])  a round bar from p to q that carries something
"by" and "rest" also take a single body that touches something already.
A part is free when it crosses nothing, touches nothing, is not inside another part and does not stand on the ground."""
import numpy as np
from mathutils.bvhtree import BVHTree

def _join(n, A, B):
    """Connected groups of 0..n-1 with the links A[i]-B[i]."""
    lab = np.arange(n)
    while True:
        new = lab.copy(); m = np.minimum(lab[A], lab[B]); np.minimum.at(new, A, m); np.minimum.at(new, B, m); np.minimum.at(new, lab[A], m); np.minimum.at(new, lab[B], m); new = new[new]
        if (new == lab).all(): return lab
        lab = new

def _inside(bv, own, tl, r, x):
    """Body that holds the point x, or None."""
    j_ = None
    for d in ((0., 0., 1.), (1., 0., 0.)):
        o = np.array(x, float); hit = None
        for _ in range(12):
            c, n, j, _ = bv.ray_cast(o.tolist(), d)
            if j is None: return None
            if r[tl[j]] != own: hit = j; ok = n[0] * d[0] + n[1] * d[1] + n[2] * d[2] > 0; break
            o = np.array(c) + np.array(d) * 1e-5
        if hit is None or not ok: return None
        j_ = tl[hit]
    return j_

def loose(V, T, area_main=True, gap=.003, ground=.015):
    """(body of every triangle, group of every body, loose groups, tree)"""
    _, inv = np.unique(np.round(V, 5), axis=0, return_inverse=True); W = inv.reshape(-1)[T]; lab = _join(inv.max() + 1, np.r_[W[:, 0], W[:, 0]], np.r_[W[:, 1], W[:, 2]]); _, tl = np.unique(lab[W[:, 0]], return_inverse=True); tl = tl.reshape(-1); n = tl.max() + 1; P = V[T]; bv = BVHTree.FromPolygons(V.tolist(), T.tolist()); A, B = [], []
    for s in range(0, len(T), 20000):
        pr = BVHTree.FromPolygons(V.tolist(), T[s:s + 20000].tolist()).overlap(bv)
        if pr: pr = np.array(pr); q = np.unique(np.stack([tl[pr[:, 0] + s], tl[pr[:, 1]]], 1), axis=0); q = q[q[:, 0] != q[:, 1]]; A.append(q[:, 0]); B.append(q[:, 1])
    A, B = (list(np.concatenate(A)), list(np.concatenate(B))) if A else ([], []); ar = np.bincount(tl, np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) / 2, minlength=n); zmin = V[:, 2].min(); done = set()
    for _ in range(4):
        r = _join(n, np.array(A, int), np.array(B, int)); main = np.bincount(r, ar, minlength=n).argmax(); new = False
        for q in np.unique(r):
            if q == main or q in done: continue
            p = P[np.flatnonzero(r[tl] == q)]; X = np.unique(np.round(np.vstack([p.reshape(-1, 3), p.mean(1), ((p + p[:, [1, 2, 0]]) / 2).reshape(-1, 3)]), 4), axis=0)
            if len(X) > 1500: X = X[np.linspace(0, len(X) - 1, 1500).astype(int)]
            hit = next((tl[j] for x in X for _, _, j, _ in bv.find_nearest_range(x.tolist(), gap) if r[tl[j]] != q), None)
            if hit is None: hit = _inside(bv, q, tl, r, X[len(X) // 2])
            if hit is not None: A.append(q); B.append(hit); new = True
            elif ground is not None and p[..., 2].min() < max(zmin + .02, ground): done.add(q)
        if not new: break
    r = _join(n, np.array(A, int), np.array(B, int)); main = np.bincount(r, ar, minlength=n).argmax(); return tl, r, [q for q in np.unique(r) if q != main and q not in done], bv, ar

def _pts(V, T, s=.025, top=4000):
    """Points on the triangles T, `s` apart, corners included."""
    P = V[T]; L = np.linalg.norm(P[:, [1, 2, 0]] - P, axis=2).max(1); n = np.clip(np.ceil(L / s), 1, 14).astype(int); out = [P.reshape(-1, 3), P.mean(1)]
    for m in np.unique(n[n > 1]): i, j = np.meshgrid(np.arange(m + 1), np.arange(m + 1), indexing="ij"); k = i + j <= m; w = np.stack([i[k], j[k], m - i[k] - j[k]], 1) / m; out.append(np.einsum("kc,tcx->tkx", w, P[n == m]).reshape(-1, 3))
    X = np.unique(np.round(np.vstack(out), 4), axis=0); return X if len(X) <= top else X[np.linspace(0, len(X) - 1, top).astype(int)]

def _span(bv, tl, r, q, X, d, reach):
    """Shortest way from the points X along d to another part."""
    best = None
    for x in X:
        o = x.copy()
        for _ in range(8):
            c, n, j, _ = bv.ray_cast(o.tolist(), tuple(d), reach)
            if j is None: break
            if r[tl[j]] != q: h = float((np.array(c) - x) @ d); best = h if best is None or h < best else best; break
            o = np.array(c) + np.array(d) * 1e-5
    return best

def _near(bv, tl, r, q, X, reach):
    best = (reach, None, None)
    for x in X:
        for c, _, j, dd in bv.find_nearest_range(x.tolist(), best[0]):
            if r[tl[j]] != q and dd < best[0]: best = (dd, x, np.array(c))
    return best

def rod(buf, p, q, rad, mat, n=8):
    p, q = np.array(p, float), np.array(q, float); L = np.linalg.norm(q - p); d = (q - p) / L; a = np.cross(d, (0, 0, 1.) if abs(d[2]) < .9 else (1., 0, 0)); a /= np.linalg.norm(a); c = np.cross(d, a); t = np.arange(n) * 2 * np.pi / n
    R = rad * (np.cos(t)[:, None] * a + np.sin(t)[:, None] * c); V = np.vstack([p + R, q + R, p[None], q[None]]); i = np.arange(n); j = (i + 1) % n; u = 2 * np.pi * rad / n
    buf.add(V[:2 * n], np.stack([i, j, j + n, i + n], 1), np.stack([np.c_[i * u, 0 * i], np.c_[(i + 1) * u, 0 * i], np.c_[(i + 1) * u, 0 * i + L], np.c_[i * u, 0 * i + L]], 1), (0, 0, .5, .5), mat)
    for k, (m, e) in enumerate(((p, R + p), (q, R + q))): f = np.stack([0 * i, j + 1, i + 1] if k == 0 else [0 * i, i + 1, j + 1], 1); W = np.vstack([m, e]); buf.add(W, f, np.stack([(W - m) @ a, (W - m) @ c], 1)[f], (0, 0, .5, .5), mat)

def dock(buf, parts, log="", tol=.03, reach=1.):
    """Moves the named parts of the buffer, in the order of the list. A part that hung in the air at first and touches one that was moved before it stays where it is. A long list of small parts (straw) is measured once, not after every part."""
    mem = first = None; many = len(parts) > 40 and all(w[1] in ("to", "down", "rest", "up", "along", "by") for w in parts)
    for w in parts:
        if w[0] is None: rod(buf, *w[2:]); continue
        V, F, _, _, M = buf.arrays()[:5]; V = V.copy(); two = F[:, 3] >= 0; T = np.r_[F[:, :3], F[two][:, [0, 2, 3]]]; at = np.array(w[0], float)
        if mem is None or not many:
            tl, r, L, bv, ar = loose(V, T, ground=None); mid = []
            for q in L: X = V[np.unique(T[r[tl] == q])]; mid.append((X.min(0) + X.max(0)) / 2)
            mem = tl, r, L, bv, ar, mid
        tl, r, L, bv, ar, mid = mem; hit = [(float(np.abs(m - at).max()), q) for m, q in zip(mid, L)]
        d, q = min(hit, default=(9., None)); first = mid if first is None else first
        own = r[tl] == q
        if d > tol and w[1] in ("by", "rest"):                                          # a single body that touches something already
            lo, hi = np.full((tl.max() + 1, 3), 9e9), np.full((tl.max() + 1, 3), -9e9); np.minimum.at(lo, tl, V[T].min(1)); np.maximum.at(hi, tl, V[T].max(1)); e = np.abs((lo + hi) / 2 - at).max(1)
            if e.min() <= tol: own, d = tl == e.argmin(), 0.
        if d > tol and any(np.abs(m - at).max() <= tol for m in first): print("dock", log, w[0], "touches a part that was moved before, left"); continue
        if d > tol: print("dock", log, w[0], f"NO FREE PART here, nearest {d:.3f}; entry not used"); continue
        k = np.flatnonzero(own); I = np.unique(T[k]); X = V[I]; Y = _pts(V, T[k]); how, a = w[1], list(w[2:]); mv = None
        if how == "by": mv = np.array(a[0], float)
        elif how in ("down", "up", "along"):
            e = np.array([0, 0, -1. if how == "down" else 1.]) if how != "along" else np.array(a.pop(0), float); e /= np.linalg.norm(e); h = _span(bv, tl, r, q, Y, e, reach)
            if h is None: print("dock", log, w[0], "NOTHING THERE to touch; entry not used"); continue
            mv = e * (h + (a[0] if a else .004))
        elif how == "rest":
            me, rest = BVHTree.FromPolygons(V.tolist(), T[own].tolist()), BVHTree.FromPolygons(V.tolist(), T[~own].tolist()); lo, hi = X.min(0), X.max(0); H = []
            for i in range(13):
                for j in range(13):
                    x, y = lo[0] + (hi[0] - lo[0]) * (i + .5) / 13, lo[1] + (hi[1] - lo[1]) * (j + .5) / 13; u = me.ray_cast((x, y, lo[2] - .01), (0, 0, 1.))[0]; g = rest.ray_cast((x, y, hi[2] + .02), (0, 0, -1.))[0]
                    if u is not None and g is not None: H.append(u[2] - g[2])
            if not H: print("dock", log, w[0], "NOTHING THERE to touch; entry not used"); continue
            z = min(float(np.quantile(H, a[0] if a else .4)), min(H) + .45 * (hi[2] - lo[2])); mv = np.array([0, 0, -max(z, 0.)])
        elif how == "to": h, x, c = _near(bv, tl, r, q, Y, reach); mv = (c - x) * (1 + (a[0] if a else .004) / max(h, 1e-6))
        elif how in ("reach", "both"):
            h, x, c = _near(bv, tl, r, q, Y, reach); e = c - x; e = np.eye(3)[np.abs(e).argmax()] * np.sign(e[np.abs(e).argmax()]); o = a[0] if a else .006; s = X @ e; lo, hi = s.min(), s.max(); g1 = _span(bv, tl, r, q, Y[Y @ e > hi - .02], e, reach) + o; g0 = _span(bv, tl, r, q, Y[Y @ e < lo + .02], -e, reach) + o if how == "both" else 0.
            V[I] = X + ((s - lo) / (hi - lo) * (g1 + g0) - g0)[:, None] * e; print("dock", log, w[0], how, "%.0f mm" % ((g1 + g0) * 1000))
        elif how == "out":
            n = 0
            for m, f in enumerate(buf.F): z = ~np.isin(f[:, 0], I); buf.F[m], buf.U[m], buf.M[m] = f[z], buf.U[m][z], buf.M[m][z]; n += int((~z).sum())
            print("dock", log, w[0], "left out,", n, "faces"); continue
        else: raise ValueError(how)
        if mv is not None: V[I] += mv; print("dock", log, w[0], how, "%.0f mm" % (np.linalg.norm(mv) * 1000), mv.round(3).tolist())
        s = np.cumsum([len(v) for v in buf.V])[:-1]; buf.V = [v.copy() for v in np.split(V, s)]
    return buf

def named(core, table):
    """The pieces in `table` go through dock() just before their meshes are made."""
    def key(nm): return nm.split("_", 1)[1] if nm.startswith("ORRA-") else nm
    if hasattr(core, "settle"):
        old = core.settle
        def settle(buf, *a, log="", **k): return old(dock(buf, table[key(log)], log) if log and key(log) in table else buf, *a, log=log, **k)
        core.settle = settle
    else:
        old = core.to_mesh
        def to_mesh(name, buf, *a, **k): return old(name, dock(buf, table[key(name)], name) if key(name) in table else buf, *a, **k)
        core.to_mesh = to_mesh
