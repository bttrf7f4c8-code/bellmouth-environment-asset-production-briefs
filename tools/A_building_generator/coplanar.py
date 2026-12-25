"""Finds faces of different parts that lie in the same plane, look the same way and overlap: they flicker (z-fight) in a game engine."""
import numpy as np
def clip_area(P, Q):
    """Overlap area of two convex polygons (Sutherland-Hodgman, both counter-clockwise)."""
    for a, b in zip(Q, np.roll(Q, -1, 0)):
        n = np.array([a[1] - b[1], b[0] - a[0]]); d = (P - a) @ n; out = []
        for k in range(len(P)):
            j = (k + 1) % len(P)
            if d[k] >= 0: out.append(P[k])
            if d[k] * d[j] < 0: out.append(P[k] + (P[j] - P[k]) * d[k] / (d[k] - d[j]))
        if len(out) < 3: return 0.
        P = np.array(out)
    x, y = P[:, 0], P[:, 1]; return abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))) / 2

def overlaps(buf, tol=4e-4, min_area=4e-4):
    """[(area m2, part i, part j, centre)] for coplanar, same-facing overlaps between parts of a Buf. Faces smaller than min_area are ignored."""
    part = np.concatenate([np.full(len(f), i) for i, f in enumerate(buf.F)]); V, F, *_ = buf.arrays(); q = F[:, 3] >= 0; P = V[np.where(F >= 0, F, F[:, :1])]; N = np.cross(P[:, 2] - P[:, 0], np.where(q[:, None], P[:, 3] - P[:, 1], P[:, 2] - P[:, 1])); A = np.linalg.norm(N, axis=1) / 2; ok = A > min_area; P, N, part, q = P[ok], N[ok], part[ok], q[ok]; N = N / np.linalg.norm(N, axis=1)[:, None]; D = (N * P.mean(1)).sum(1); flat = np.abs(((P - P[:, :1]) * N[:, None]).sum(2)).max(1) < tol; P, N, part, q, D = P[flat], N[flat], part[flat], q[flat], D[flat]; out = []; G = {}
    for i, k in enumerate(map(tuple, np.round(N * 200).astype(int))): G.setdefault(k, []).append(i)
    for g in G.values():
        g = np.array(g); g = g[np.argsort(D[g])]; lo, hi = P[g].min(1) - tol, P[g].max(1) + tol; d = D[g]; up = np.searchsorted(d, d + tol, "right")
        for i in range(len(g)):
            c = np.arange(i + 1, up[i])
            if not len(c): continue
            c = c[(part[g[c]] != part[g[i]]) & (lo[c] < hi[i]).all(1) & (hi[c] > lo[i]).all(1)]
            for j in c:
                n = N[g[i]]; x = np.cross(n, (0, 0, 1.) if abs(n[2]) < .9 else (1., 0, 0)); x /= np.linalg.norm(x); y = np.cross(n, x); B = np.stack([x, y], 1); a, b = (P[g[k]][:4 if q[g[k]] else 3] @ B for k in (i, j))
                if abs((P[g[j]].mean(0) - P[g[i]][0]) @ n) > tol: continue
                s = clip_area(a, b)
                if s > min_area: out.append((s, int(part[g[i]]), int(part[g[j]]), np.round((P[g[i]].mean(0) + P[g[j]].mean(0)) / 2, 2)))
    return sorted(out, key=lambda t: -t[0])
