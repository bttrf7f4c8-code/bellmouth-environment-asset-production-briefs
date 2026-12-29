"""Keeps parts from flickering: overlapping faces in one plane.  settle(buf) runs on every piece right before the mesh is made.

1. Faces that were drawn twice at exactly the same place are kept once.
2. Where two bodies have faces in the same plane or less than 0.6 mm apart, looking the same way and covering each other, the smaller body is moved outwards by up to 1 mm.
   1 mm, because Nanite rounds positions and closer layers can fall together again.
overlaps(V, T) is the measurement; tools/coplanar_check uses the same function on finished FBX files."""
import numpy as np

def _sat(A, B, eps):
    """Pairs of triangles (n, 3, 2): True where they overlap by more than eps in every edge direction."""
    ok = np.ones(len(A), bool)
    for P in (A, B):
        for i in range(3):
            e = P[:, (i + 1) % 3] - P[:, i]; n = np.stack([-e[:, 1], e[:, 0]], 1); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
            a, b = np.einsum("nij,nj->ni", A, n), np.einsum("nij,nj->ni", B, n); ok &= (np.minimum(a.max(1), b.max(1)) - np.maximum(a.min(1), b.min(1))) > eps
    return ok

def _clip(a, b):
    """Overlap polygon of two triangles in the plane."""
    P = [tuple(p) for p in a]; s = np.sign((b[1][0] - b[0][0]) * (b[2][1] - b[0][1]) - (b[1][1] - b[0][1]) * (b[2][0] - b[0][0])) or 1
    for i in range(3):
        p, q = b[i], b[(i + 1) % 3]; side = lambda r: s * ((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])); out = []
        for k in range(len(P)):
            c, d = P[k], P[(k + 1) % len(P)]; sc, sd = side(c), side(d)
            if sc >= 0: out.append(c)
            if (sc > 0 > sd) or (sc < 0 < sd): t = sc / (sc - sd); out.append((c[0] + t * (d[0] - c[0]), c[1] + t * (d[1] - c[1])))
        P = out
        if len(P) < 3: return None, 0.
    X = np.array(P); return X.mean(0), .5 * abs(float((X[:, 0] * np.roll(X[:, 1], -1) - X[:, 1] * np.roll(X[:, 0], -1)).sum()))

def overlaps(V, T, depth=2e-4, eps=4e-4, cap=400000, loose=.0015):
    """-> list of (area m2, point, normal, triangle a, triangle b). Faces that look the same way within half a degree are compared; the distance between
    the two is measured in the middle of the place where they overlap, so slightly wavy or tilted boards far from the origin are judged correctly."""
    P = V[T]; n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); L = np.linalg.norm(n, axis=1); ok = L > 2e-7; idx = np.flatnonzero(ok); n = n[ok] / L[ok][:, None]; P = P[ok]; mid = P.mean(1); seen, res = set(), []
    for sh in (0., .5):
        kn = np.floor(n * 150 + sh + .25); nq = (kn + .25 - sh) / 150; nq /= np.linalg.norm(nq, axis=1)[:, None]; d = (mid * nq).sum(1); key = np.c_[kn, np.floor(d / (loose * 2) + sh)].astype(np.int64); o = np.lexsort(key.T[::-1]); k = key[o]; new = np.r_[True, (k[1:] != k[:-1]).any(1)]; st = np.flatnonzero(new); en = np.r_[st[1:], len(o)]
        for a, b in zip(st, en):
            if b - a < 2: continue
            g = o[a:b]; N = nq[g[0]]; u = np.cross(N, [0, 0, 1.] if abs(N[2]) < .9 else [1., 0, 0]); u /= np.linalg.norm(u); w = np.cross(N, u); Q = np.stack([P[g] @ u, P[g] @ w], 2); lo, hi = Q.min(1), Q.max(1); q = np.argsort(lo[:, 0]); lo, hi, Q, g = lo[q], hi[q], Q[q], g[q]; m = len(g)
            last = np.searchsorted(lo[:, 0], hi[:, 0] - eps); cnt = np.maximum(last - np.arange(m) - 1, 0)
            if cnt.sum() == 0: continue
            for c0 in range(0, m, 2000):
                cc = cnt[c0:c0 + 2000]; i = np.repeat(np.arange(c0, min(m, c0 + 2000)), cc)
                if not len(i) or len(i) > cap * 20: continue
                j = i + 1 + (np.arange(len(i)) - np.repeat(np.r_[0, np.cumsum(cc)[:-1]], cc)); t = (np.minimum(hi[i, 1], hi[j, 1]) - np.maximum(lo[i, 1], lo[j, 1])) > eps; i, j = i[t], j[t]
                if not len(i): continue
                t = _sat(Q[i], Q[j], eps); i, j = i[t], j[t]
                for x, y in zip(i, j):
                    gx, gy = g[x], g[y]; pr = (min(gx, gy), max(gx, gy))
                    if pr in seen: continue
                    seen.add(pr); c, ar = _clip(Q[x], Q[y])
                    if ar <= 1e-6: continue
                    q0 = u * c[0] + w * c[1]; hx, hy = [((P[t][0] - q0) @ n[t]) / (N @ n[t]) for t in (gx, gy)]
                    if abs(hx - hy) < depth: res.append((ar, q0 + N * hx, N, int(idx[gx]), int(idx[gy])))
    return res

def _spread(lab, A, B):
    """Joins the labels of A[k] and B[k] until nothing changes."""
    while True:
        new = lab.copy(); m = np.minimum(lab[A], lab[B]); np.minimum.at(new, A, m); np.minimum.at(new, B, m); new = new[new]
        if (new == lab).all(): return lab
        lab = new

def _bodies(V, F, M, near=400):
    """Body number per face: faces joined through shared vertices, and faces of one material, close together in the list, that have an edge at the same place."""
    n = len(F); G = np.where(F >= 0, F, F[:, :1]); lab = _spread(np.arange(len(V)), np.repeat(G[:, 0], 3), G[:, 1:].reshape(-1)); _, pid = np.unique(np.round(V * 1e5).astype(np.int64), axis=0, return_inverse=True); pid = pid.reshape(-1); H = pid[G]
    E = np.stack([H, np.roll(H, -1, 1)], 2).reshape(-1, 2); E.sort(1); f = np.repeat(np.arange(n), 4); ok = E[:, 0] != E[:, 1]; E, f = E[ok], f[ok]; o = np.lexsort((f, M[f], E[:, 1], E[:, 0])); E, f = E[o], f[o]
    same = (E[1:] == E[:-1]).all(1) & (M[f[1:]] == M[f[:-1]]) & (f[1:] - f[:-1] < near); lab = _spread(lab, G[f[:-1][same], 0], G[f[1:][same], 0]); return np.unique(lab[G[:, 0]], return_inverse=True)[1].reshape(-1)

def settle(buf, step=.001, rounds=4, log=None, edges=()):
    """edges = [(axis 0 to 2, value in m), ...]: module ends. Bodies that reach them keep their place, so that the next module still fits; the other body gives way."""
    V, F, U, C, M = buf.arrays(); V = V.copy(); G = np.where(F >= 0, F, F[:, :1]); P = V[G]; n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]) + np.cross(P[:, 2] - P[:, 0], P[:, 3] - P[:, 0]); L = np.linalg.norm(n, axis=1); n = n / np.maximum(L, 1e-15)[:, None]
    q = np.round(P * 2e5).astype(np.int64); q = np.take_along_axis(q, np.lexsort((q[..., 2], q[..., 1], q[..., 0]), axis=1)[..., None], 1).reshape(len(F), -1); key = np.c_[q, np.round(n * 20).astype(np.int64), M]; _, one = np.unique(key, axis=0, return_index=True); keep = np.zeros(len(F), bool); keep[one] = True; keep |= L < 1e-12; twice = int((~keep).sum()); moved = 0
    if twice: F, U, M = F[keep], U[keep], M[keep]
    body = _bodies(V, F, M); t0 = F[:, :3]; two = F[:, 3] >= 0; T = np.r_[t0, F[two][:, [0, 2, 3]]]; tb = np.r_[body, body[two]]; tm = np.r_[M, M[two]]; e = V[T]; ar = np.linalg.norm(np.cross(e[:, 1] - e[:, 0], e[:, 2] - e[:, 0]), axis=1) / 2; size = np.bincount(tb, ar, minlength=body.max() + 1); vb = np.full(len(V), -1); vb[F[:, 0]] = body
    for i in range(1, 4): k = F[:, i] >= 0; vb[F[k, i]] = body[k]
    fast = np.zeros(body.max() + 1, bool)
    for ax, v in edges: fast[np.unique(vb[(np.abs(V[:, ax] - v) < .002) & (vb >= 0)])] = True
    for r in range(rounds):
        R = [x for x in overlaps(V, T, depth=6e-4) if tb[x[3]] != tb[x[4]]]
        if not R: break
        from mathutils.bvhtree import BVHTree; from mathutils import Vector
        bv = BVHTree.FromPolygons([tuple(p) for p in V], [tuple(map(int, t)) for t in T]); W = {}
        for a, p, N, i, j in R:
            if bv.ray_cast(Vector(p + N * 4e-4), Vector(N), .006)[0] is not None: continue
            x, y = tb[i], tb[j]; s, l = (x, y) if (size[x], x) < (size[y], y) else (y, x)
            if fast[s] and fast[l]: continue
            if fast[s]: s, l, N = l, s, -N
            W.setdefault((s, l), []).append((a, N, tm[i] == tm[j]))
        if not W: break
        best = {}
        for (s, l), H in W.items():
            tot = sum(h[0] for h in H)
            if tot < (1e-4 if all(h[2] for h in H) else 2e-5): continue          # a spot of one paint on the same paint does not show
            N = max(H, key=lambda h: h[0])[1]
            if s not in best or tot > best[s][0]: best[s] = (tot, N)
        if not best: break
        for s, (_, N) in best.items(): sel = vb == s; ext = float(np.ptp(V[sel], axis=0).max()); V[sel] += N * step * (1. if ext > .25 else .6 if ext > .06 else .35) * (1 + .13 * r); moved += 1
    if twice or moved:
        used = np.zeros(len(V), bool); used[F[F >= 0]] = True; new = np.cumsum(used) - 1; F = np.where(F >= 0, new[np.maximum(F, 0)], -1)
        for k in ("N", "W"):
            if getattr(buf, k, None): setattr(buf, k, [np.concatenate(getattr(buf, k))[used]])
        buf.V, buf.F, buf.U, buf.C, buf.M, buf.n = [V[used]], [F], [U], [C[used]], [M], int(used.sum())
        if log: print(f"{log}: {twice} faces drawn twice removed, {moved} parts moved by up to {step * 1000:.0f} mm", flush=True)
    return buf
