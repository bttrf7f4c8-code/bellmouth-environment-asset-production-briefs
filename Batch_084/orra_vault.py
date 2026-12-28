"""Stones on the inside of an arch. Every face lies on the curve; it leaves it by 1 to 3 mm only. A line of points just inside the worn edge keeps the smooth shading of the edge off the face,
so that raking light shows one even vault with fine joints and not a row of tilted slabs. Mortar stands 18 mm behind the faces."""
import math
import numpy as np
from orra_core import GRIT, LIME, TILE_M, key_seed, noise3, split_len, sstep

def _cuts(L, r, s, step):
    a = L / 2; r = min(r, a * .25); s = min(s, a * .25); n = max(1, int(math.ceil((L - 2 * r - 2 * s) / step - .05))); return np.r_[-a + r, np.linspace(-a + r + s, a - r - s, n + 1), a - r], r

def face_stone(lx, wy, depth, seed, mat=LIME, r=.011, rim=.022, step=(.42, .20), amp=.0014, chips=.007, lift=.0012, wet=0., moss=0., grime=.6):
    """Flat stone, x = long side, y = across, face at z = 0 looking along +z, without a back. Returns V, F, U, C."""
    g = np.random.default_rng(seed); r *= g.uniform(.8, 1.3); X, r = _cuts(lx, r, rim, step[0]); Y, r = _cuts(wy, r, rim, step[1]); nx, ny = len(X), len(Y); off = g.uniform(-50, 50, 3)
    P = np.stack(np.meshgrid(X, Y, indexing="ij"), -1).reshape(-1, 2); gid = lambda i, j: i * ny + j
    per = np.array([gid(i, 0) for i in range(nx)] + [gid(nx - 1, j) for j in range(1, ny)] + [gid(i, ny - 1) for i in range(nx - 2, -1, -1)] + [gid(0, j) for j in range(ny - 2, 0, -1)]); Q = P[per]
    d = np.stack([np.where(np.abs(Q[:, 0]) > X[-1] - 1e-9, np.sign(Q[:, 0]), 0.), np.where(np.abs(Q[:, 1]) > Y[-1] - 1e-9, np.sign(Q[:, 1]), 0.)], 1); corner = np.abs(d).sum(1) > 1.5
    q3 = np.c_[Q, 0 * Q[:, 0]]; worn = chips * sstep(.05, .55, noise3(q3 * 6 + off, 5) + .4 * noise3(q3 * 17 + off, 6)) + corner * g.uniform(.001, .007, len(Q)) + .0012 * (1 + noise3(q3 * 5 + off, 4)); worn = np.minimum(worn, rim * .75)
    z = amp * (noise3(np.c_[P, 0 * P[:, 0]] * 5 + off, 1) + .5 * noise3(np.c_[P, 0 * P[:, 0]] * 13 + off, 2)) + g.uniform(-lift, lift)
    F3 = np.c_[P, z]; F3[per, :2] -= d * worn[:, None]; e = F3[per]                              # face with its rim, then bevel, edge and side
    ring = [np.c_[e[:, :2] + d * (r * .71), e[:, 2] - r * .29], np.c_[Q + d * r - d * (worn * .35)[:, None], e[:, 2] - r - worn * .5], np.c_[Q + d * r - d * (worn * .35)[:, None], np.full(len(Q), -depth)]]
    V = np.vstack([F3] + ring); uv = np.vstack([P] + [Q + d * k for k in (r * .77, r * 1.57, r * .57 + depth)]) / TILE_M[mat] + g.random(2); n = len(per); base = nx * ny
    i, j = np.meshgrid(np.arange(nx - 1), np.arange(ny - 1), indexing="ij"); F = [np.stack([gid(i, j), gid(i + 1, j), gid(i + 1, j + 1), gid(i, j + 1)], -1).reshape(-1, 4)]; a = per
    for k in range(3): c = base + k * n + np.arange(n); F.append(np.stack([np.roll(a, -1), a, c, np.roll(c, -1)], 1)); a = c
    F = np.vstack(F); edge = np.r_[np.where(np.isin(np.arange(base), per), .25, 0.), np.full(n, .7), np.full(2 * n, 1.)]; p3 = V * [1, 1, 0]
    C = np.stack([np.full(len(V), wet), np.clip(moss * (.6 + .8 * noise3(p3 * 6 + off, 7)), 0, 1), np.clip(grime * (.35 + .6 * noise3(p3 * 5 + off, 8) + .5 * edge), 0, 1), np.full(len(V), g.random())], 1)
    return V, F, uv[F], np.clip(C, 0, 1)

def on_arch(V, cx, cz, R, t, y):
    """Flat stone (x along the vault, y along the curve, z towards the middle) -> its place at angle t (from +x) and y."""
    a = t - V[:, 1] / R; return np.stack([cx + (R - V[:, 2]) * np.cos(a), y + V[:, 0], cz + (R - V[:, 2]) * np.sin(a)], 1)

def runs(y0, y1, off, shift, lo, hi, least, seed):
    """Stones of one row: (number, start, end). A rest shorter than `least` goes to its neighbour, so no hole stays."""
    y, Q = y0 - off, []
    for j, l in enumerate(split_len(y1 - y0 + shift, lo, hi, np.random.default_rng(seed))):
        ya, yb = max(y, y0), min(y + l, y1); y += l
        if yb - ya > 1e-6: Q.append([j, ya, yb])
    if len(Q) > 1 and Q[0][2] - Q[0][1] <= least: Q[1][1] = y0; Q = Q[1:]
    if len(Q) > 1 and Q[-1][2] - Q[-1][1] <= least: Q[-2][2] = y1; Q = Q[:-1]
    return Q

def ring_bed(b, P, yf, yb, rise, mat=GRIT, lift=.009, slope=.036, wet=0., lap=.012):
    """Mortar in the joints of a ring of arch stones, so that nobody sees the sky through them. P = arch line (x, z) from left to right over the crown, yf = just behind the front of the ring stones, yb = where the lining begins, rise = height of the ring.
    It lies `lift` above the faces, comes close to the front at the lower edge and slopes back behind the joints further up. A small step closes its rear end against the mortar of the lining. lap = how far it reaches beyond the first and the last stone: one figure or (left, right)."""
    P = np.asarray(P, float); q = np.hypot(*np.diff(P, axis=0).T).mean(); P = P[np.r_[0:len(P) - 1:max(1, int(.10 / q)), len(P) - 1]] if q < .05 else P                                # a finely divided line needs a point every 10 cm only
    for i, (e, l) in enumerate(zip((P[0] - P[1], P[-1] - P[-2]), lap if np.ndim(lap) else (lap, lap))):                      # l > 0: beyond the end, l < 0: short of it
        e = P[-i] + e / np.hypot(*e) * l; P = P if l == 0 else np.vstack([P, e] if i else [e, P]) if l > 0 else np.vstack([P[:-1], e] if i else [e, P[1:]])
    T = np.gradient(P, axis=0); T /= np.hypot(*T.T)[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; sg = 1. if yb > yf else -1.; rise = max(rise - .02, lift + .06)
    Q = [(lift + .015, yb), (lift, yb), (lift, yf), (lift + .045, yf + sg * slope * .8), (rise, yf + sg * slope)]; m, n = len(P), len(Q); V = np.array([(P[i, 0] + N[i, 0] * o, y, P[i, 1] + N[i, 1] * o) for i in range(m) for o, y in Q]); r = np.r_[0, np.cumsum([math.hypot(c[0] - a[0], c[1] - a[1]) for a, c in zip(Q[:-1], Q[1:])])]
    i, j = (q.ravel() for q in np.meshgrid(np.arange(m - 1), np.arange(n - 1), indexing="ij")); a = i * n + j; F = np.stack([a, a + 1, a + n + 1, a + n], 1); F = F if sg < 0 else F[:, ::-1]; uv = np.stack([np.tile(r, m), np.repeat(s, n)], 1) / TILE_M[mat]; b.add(V, F, uv[F], np.tile([wet, 0., .9, .5], (len(V), 1)), mat)
    for i, t in ((0, -T[0]), (m - 1, T[-1])):                                                 # ends: the bed under the first stone on either side
        C = np.array([(P[i, 0] + N[i, 0] * o, y, P[i, 1] + N[i, 1] * o) for o, y in Q + [(rise, yb)]]); k = [(1, 2, 3), (1, 3, 5), (3, 4, 5)]; c = np.cross(C[2] - C[1], C[3] - C[1]); k = np.array(k if c[0] * t[0] + c[2] * t[1] > 0 else [q[::-1] for q in k])
        w = np.array([(o, y) for o, y in Q + [(rise, yb)]]) / TILE_M[mat]; b.add(C, k, w[k], np.tile([wet, 0., .9, .5], (len(C), 1)), mat)

def arc(cx, cz, R, a0, a1, err=.0012):
    a = np.linspace(a1, a0, max(8, int(math.ceil((a1 - a0) / (2 * math.acos(1 - err / R))))) + 1); return np.stack([cx + R * np.cos(a), cz + R * np.sin(a)], 1)

def fronts(b, P, y0, y1, front, bed, wet):
    """front = (yf, yb or None, height of the ring[, lap]): rings of arch stones stand in front of the lining at one or both ends."""
    if front and bed: [ring_bed(b, P, q, e, front[2], bed, wet=wet, lap=front[3] if len(front) > 3 else .012) for q, e in ((front[0], y0 + .03), (front[1], y1 - .03)) if q is not None]

def lining(b, cx, cz, R, a0, a1, y0, y1, seed, n=None, w=.50, lo=.60, hi=1.05, shift=.25, joint=.007, depth=.07, mat=LIME, bed=GRIT, back=.018, lap=.03, least=.08, front=None, ring=None, **k):
    """Vault along Y between the angles a0 and a1: n rows of stones in bond, narrow joints, mortar behind them. front = rings of separate stones before the lining, see fronts(). ring = thickness, for whole stones with backs where the vault can be seen from above."""
    n = n or max(5, int(round((a1 - a0) * R / w)) | 1); wd = (a1 - a0) * R / n; fine = min(.24, math.sqrt(8 * R * .0016))
    for i in range(n):
        t = a0 + (a1 - a0) * (i + .5) / n
        for j, ya, yb in runs(y0, y1, shift if i % 2 else 0, shift, lo, hi, least, key_seed(seed, i)):
            if ring: arch_block(b, cx, cz, R, R + ring, t, wd / R, ya, yb, key_seed(seed, i, j), mat, joint, fine=fine, **k); continue
            V, F, U, C = face_stone(yb - ya - joint, wd - joint, depth, key_seed(seed, i, j), mat, step=(.45, fine), **k); b.add(on_arch(V, cx, cz, R, t, (ya + yb) / 2), F, U, C, mat)
    if bed: mortar(b, cx, cz, R + back, a0 - lap / R, a1 + lap / R, y0 + .004, y1 - .004, bed, k.get("wet", 0.))
    fronts(b, arc(cx, cz, R, a0, a1), y0, y1, front, bed, k.get("wet", 0.))

def lining_on(b, P, n, y0, y1, seed, lo=.60, hi=1.05, shift=.25, joint=.007, depth=.07, mat=LIME, bed=GRIT, back=.018, least=.08, front=None, **k):
    """The same on any arch line P, points (x, z) from left to right over the crown."""
    L, put = along(P); wd = L / n
    for i in range(n):
        for j, ya, yb in runs(y0, y1, shift if i % 2 else 0, shift, lo, hi, least, key_seed(seed, i)): V, F, U, C = face_stone(yb - ya - joint, wd - joint, depth, key_seed(seed, i, j), mat, step=(.45, .11), **k); b.add(put(V, (i + .5) * wd, (ya + yb) / 2), F, U, C, mat)
    fronts(b, P, y0, y1, front, bed, k.get("wet", 0.))
    for y0, y1 in [(y0 + .004, y1 - .004)] if bed else []: s = np.linspace(0, L, int(L / .09) + 2); m = len(s) - 1; q = put(np.c_[0 * s, s, 0 * s - back], 0., 0.); V = np.array([(p[0], y, p[2]) for p in q for y in (y0, y1)]); i = np.arange(m) * 2; F = np.stack([i, i + 1, i + 3, i + 2], 1); uv = np.stack([np.tile([y0, y1], m + 1), np.repeat(s, 2)], 1) / TILE_M[bed]; b.add(V, F, uv[F], np.tile([k.get("wet", 0.), 0., .9, .5], (len(V), 1)), bed)

def mortar(b, cx, cz, R, a0, a1, y0, y1, mat=GRIT, wet=0., err=.002):
    m = max(6, int(math.ceil((a1 - a0) / (2 * math.acos(1 - err / R))))); a = np.linspace(a1, a0, m + 1); q = np.stack([cx + R * np.cos(a), cz + R * np.sin(a)], 1); V = np.array([(p[0], y, p[1]) for p in q for y in (y0, y1)]); i = np.arange(m) * 2; F = np.stack([i, i + 1, i + 3, i + 2], 1)
    uv = np.stack([np.tile([y0, y1], m + 1), np.repeat(np.arange(m + 1) * (a1 - a0) * R / m, 2)], 1) / TILE_M[mat]; b.add(V, F, uv[F], np.tile([wet, 0., .9, .5], (len(V), 1)), mat)

def along(P):
    """Any arch line, points (x, z) from left to right over the crown -> length and function that puts flat stones on it."""
    P = np.asarray(P, float); d = np.diff(P, axis=0); s = np.r_[0, np.cumsum(np.hypot(*d.T))]; T = np.gradient(P, s, axis=0); T /= np.hypot(*T.T)[:, None]
    def put(V, sm, y):
        q = sm + V[:, 1]; x, z = (np.interp(q, s, P[:, k]) for k in (0, 1)); tx, tz = (np.interp(q, s, T[:, k]) for k in (0, 1)); return np.stack([x + tz * V[:, 2], y + V[:, 0], z - tx * V[:, 2]], 1)
    return s[-1], put

def arch_block(b, cx, cz, R0, R1, t, dt, y0, y1, seed, mat=LIME, joint=.007, r=.013, rim=.022, fine=.20, amp=.0014, rough=.005, chips=.012, lift=.0012, wet=0., moss=0., grime=.5):
    """Whole arch stone with all six sides, for rings and vaults whose ends or backs can be seen. The inner face lies on the curve like that of `lining`."""
    g = np.random.default_rng(seed); S = (y1 - y0 - joint, dt * R0 - joint, R1 - R0); A = np.array(S) / 2; r = min(r * g.uniform(.85, 1.2), A.min() * .4); cs = []
    for a, st in zip(A, (.45, fine, .4)): s_ = min(rim, a * .25); n = max(1, int(math.ceil((2 * a - 2 * r - 2 * s_) / st - .05))); cs.append(np.r_[-a, -a + r, np.linspace(-a + r + s_, a - r - s_, n + 1), a - r, a])
    N = [len(c) for c in cs]; I = np.stack(np.meshgrid(*[np.arange(n) for n in N], indexing="ij"), -1).reshape(-1, 3); on = ((I == 0) | (I == np.array(N) - 1)).any(1); idx = np.full(len(I), -1); idx[on] = np.arange(on.sum()); J = I[on]; gid = lambda i: idx[(i[..., 0] * N[1] + i[..., 1]) * N[2] + i[..., 2]]
    P = np.stack([cs[k][J[:, k]] for k in range(3)], 1); Q = np.clip(P, r - A, A - r); d = P - Q; nr = d / np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]; V = Q + nr * r; F, W = [], []
    for ax in range(3):
        u, v = (ax + 1) % 3, (ax + 2) % 3; i, j = (q.ravel() for q in np.meshgrid(np.arange(N[u] - 1), np.arange(N[v] - 1), indexing="ij"))
        for sd in (0, 1):
            q = np.zeros((len(i), 4, 3), int); q[..., ax] = sd * (N[ax] - 1)
            for c, (a, e) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)) if sd else ((0, 0), (0, 1), (1, 1), (1, 0))): q[:, c, u] = i + a; q[:, c, v] = j + e
            k = gid(q); F.append(k); p = P[k]; x, y, z = p[..., 0], p[..., 1], p[..., 2]; W.append(np.stack({0: (z + 1.7, y), 1: (x, y + (A[2] - z) * (1 if sd else -1)), 2: (x, y)}[ax], -1))
    off = g.uniform(-50, 50, 3); e = 1 - np.abs(nr).max(1); inner = sstep(-A[2] * .2, A[2] * .85, V[:, 2]); V = V + nr * (noise3(V * 6 + off, 1) * (rough + (amp - rough) * inner))[:, None]; V = V - nr * (sstep(.10, .6, noise3(V * 9 + off, 5)) * np.clip(e * 2.4, 0, 1) * chips)[:, None]
    C = np.stack([np.full(len(V), wet), np.clip(moss * (.6 + .9 * noise3(V * 6 + off, 7)), 0, 1), np.clip(grime * (.35 + .7 * noise3(V * 5 + off, 8) + .5 * e), 0, 1), np.full(len(V), g.random())], 1); V[:, 2] += g.uniform(-lift, lift) - A[2]
    b.add(on_arch(V, cx, cz, R0, t, (y0 + y1) / 2), np.vstack(F), np.vstack(W) / TILE_M[mat] + g.random(2), np.clip(C, 0, 1), mat)
