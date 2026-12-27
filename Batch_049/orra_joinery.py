"""Joinery and sheet-metal helpers shared with the roofs, doors and windows of Batch_008 (same code, collected in one file). Frames: see orra_fittings.py."""
from orra_fittings import *
WPL, WPT, WSET, WDEP = .020, .015, .12, .075               # play at jambs, play at head and sill, window frame depth behind the wall face, frame thickness
circ = lambda c, r, n=20, a0=0.: np.stack([c[0] + r * np.cos(a0 + np.arange(n) * 2 * np.pi / n), c[1] + r * np.sin(a0 + np.arange(n) * 2 * np.pi / n)], 1)
wf = lambda set_=WSET: (FR[0] - FR[1][:, 2] * set_, FR[1])
P3 = lambda f, *q: f[0] + f[1] @ np.array(q, float)

def roll_cap(b, p0, p1, fall, mat=LEAD, seed=0, rad=.034, wing=.13, ln=1.1, dh=.0):
    """Lead (or clay) roll over a ridge or hip: round top, dressed wings, lapped joints. fall = slope beside the line."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); Lg = np.linalg.norm(p1 - p0); d = (p1 - p0) / Lg; y = unit(np.cross((0, 0, 1), d)); z = np.cross(d, y); n = max(1, int(round(Lg / ln))); R = np.stack([d, y, z], 1); th = np.linspace(-.35, math.pi + .35, 7); T = TILE_M[mat]
    pr = np.array([(wing, -wing * fall), (rad * 1.5, -rad * 1.5 * fall + .004)] + [(rad * math.cos(t), rad * (.55 + math.sin(t))) for t in th] + [(-rad * 1.5, -rad * 1.5 * fall + .004), (-wing, -wing * fall)]); m = len(pr); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pr, axis=0), axis=1))]
    for k in range(n):
        r = np.random.default_rng(key_seed(seed, k)); a, c = Lg * k / n, Lg * (k + 1) / n + (.05 if k < n - 1 else 0); xs = np.linspace(a, c, 5); lift = np.linspace(.007 if k else 0., 0., 5) + dh; V = np.concatenate([np.c_[np.full(m, x), pr + r.normal(0, .0016, (m, 2)) + (0, q)] for x, q in zip(xs, lift)]); rim = np.c_[np.full(m, a + .003), pr + (0, lift[0] - .006)]; i, j = [q.ravel() for q in np.meshgrid(np.arange(4), np.arange(m - 1), indexing="ij")]
        F = np.stack([i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1], 1); U = np.stack([np.c_[xs[i], s[j]], np.c_[xs[i + 1], s[j]], np.c_[xs[i + 1], s[j + 1]], np.c_[xs[i], s[j + 1]]], 1) / T + r.random(2); col_ = [.05, .05, .4, r.uniform(.35, .65)]; b.add(V @ R.T + p0, F[:, ::-1], U[:, ::-1], col_, mat)
        j = np.arange(m - 1); q = np.vstack([V[:m], rim]); b.add(q @ R.T + p0, np.stack([j + m, j + 1 + m, j + 1, j], 1), np.stack([np.c_[s[j], 0 * j + .006], np.c_[s[j + 1], 0 * j + .006], np.c_[s[j + 1], 0 * j], np.c_[s[j], 0 * j]], 1) / T, col_, mat)
        for e in (0, m - 1):                              # dressed edges
            q = np.vstack([V[e::m], V[e::m] - (0, 0, .006)]); i = np.arange(4); f = np.stack([i, i + 5, i + 6, i + 1], 1); f = f if e else f[:, ::-1]; b.add(q @ R.T + p0, f, (np.c_[q[:, 0], q[:, 2]] / T)[f], col_, mat)

def strip_boards(b, fr, poly, seed, lo=.17, hi=.24, w0=0., w1=.024, mat=TIMBER, batten=None, grime=.5, moss=0., cheap=False):
    """Planks running along v, each cut to a convex outline; optional cover battens over the joints."""
    p = np.asarray(poly, float); p = p if poly_area(p) > 0 else p[::-1]; a, c = p[:, 0].min(), p[:, 0].max(); r = np.random.default_rng(seed); xs = a + np.r_[0, np.cumsum(split_len(c - a, lo, hi, r))]; O, R = fr
    for k, (x0, x1) in enumerate(zip(xs[:-1], xs[1:])):
        q = clip_poly(clip_poly(p, (1, 0), x1 - .002), (-1, 0), -(x0 + .002)); j = r.uniform(-.002, .002)
        if q is not None and poly_area(q) > 1e-3: prism(b, q, (O + R[:, 2] * (w1 + j), R), w1 - w0, mat, key_seed(seed, k), math.pi / 2, grime=grime * r.uniform(.6, 1.3), moss=moss)
        if batten and k:
            q = clip_poly(clip_poly(p, (1, 0), x0 + batten / 2), (-1, 0), -(x0 - batten / 2))
            if q is not None and np.ptp(q[:, 1]) > .1: tb(b, fr, x0 - batten / 2, x0 + batten / 2, q[:, 1].min(), q[:, 1].max(), w1 - .002, w1 + .020, mat, key_seed(seed, "bt", k), "v", checks=0, step=1.1, grime=grime, moss=moss, r=.004)

def extr(b, path, prof, mat, seed=0, grime=.4, wet=0., moss=0., caps=True, shade=None):
    """Closed profile (right-hand side, up) swept along a horizontal polyline with mitred corners."""
    P = np.asarray(path, float); Q = np.asarray(prof, float); Q = Q if poly_area(Q) > 0 else Q[::-1]; n, m = len(P), len(Q); d = np.diff(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; rt = np.stack([d[:, 1], -d[:, 0], 0 * d[:, 0]], 1); S = np.empty((n, 3)); S[0], S[-1] = rt[0], rt[-1]
    for i in range(1, n - 1): v = rt[i - 1] + rt[i]; S[i] = v / (v @ rt[i])
    V = np.concatenate([P[i] + Q[:, :1] * S[i] + Q[:, 1:] * (0, 0, 1.) for i in range(n)]); s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(Q, -1, 0) - Q, axis=1))]; a = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; T = TILE_M[mat]; r = np.random.default_rng(seed); o = r.random(2); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(m), indexing="ij")]; j1 = (j + 1) % m
    F = np.stack([i * m + j, i * m + j1, (i + 1) * m + j1, (i + 1) * m + j], 1); F = F[:, ::-1]; U = np.stack([np.c_[a[i + 1], s[j]], np.c_[a[i + 1], s[j + 1]], np.c_[a[i], s[j + 1]], np.c_[a[i], s[j]]], 1) / T + o; col_ = np.stack([np.full(n * m, wet), np.full(n * m, moss), np.clip(grime * (.5 + noise3(V * 6 + 3.3, seed % 97)), 0, 1), np.full(n * m, r.random() if shade is None else shade)], 1); b.add(V, F, U, col_, mat)
    if caps:                                               # both ends closed: the profile is hollow and concave, so it is cut into triangles
        from mathutils.geometry import tessellate_polygon
        from mathutils import Vector
        t = np.array([w for w in tessellate_polygon([[Vector((*q, 0)) for q in Q]])]); e = Q[t]; k = (e[:, 1, 0] - e[:, 0, 0]) * (e[:, 2, 1] - e[:, 0, 1]) - (e[:, 1, 1] - e[:, 0, 1]) * (e[:, 2, 0] - e[:, 0, 0]); t[k < 0] = t[k < 0][:, ::-1]; t = t[np.abs(k) > 1e-10]; uc = Q / T + o
        for q, w, c in ((t, V[:m], col_[:m]), (t[:, ::-1], V[-m:], col_[-m:])): b.add(w, q, uc[q], c, mat)
    return V[:m], V[-m:]

def ringplate(b, fr, outer, inner, t, mat, seed=0, grime=.5, moss=0.):
    """Flat plate with one hole; both loops need the same number of points, counter-clockwise, starting at the same side."""
    O, R = fr; A, B_ = np.asarray(outer, float), np.asarray(inner, float); n = len(A); i = np.arange(n); j = (i + 1) % n; T = TILE_M[mat]; o = np.random.default_rng(seed).random(3); V = np.vstack([np.c_[A, 0 * i], np.c_[B_, 0 * i], np.c_[A, 0 * i - t], np.c_[B_, 0 * i - t]]); uv = V[:, :2] / T + o[:2]; C = [0, moss, grime, o[2]]
    f = np.stack([i, j, j + n, i + n], 1); g = np.stack([i + 2 * n, i + 3 * n, j + 3 * n, j + 2 * n], 1); W = V @ R.T + O; b.add(W, np.vstack([f, g]), uv[np.vstack([f, g])], C, mat)
    for X, off, rv in ((A, 0, False), (B_, n, True)): s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(X, -1, 0) - X, axis=1))]; h = np.stack([i + off, i + off + 2 * n, j + off + 2 * n, j + off], 1); u = np.stack([np.c_[s[i], 0 * i], np.c_[s[i], 0 * i + t], np.c_[s[i + 1], 0 * i + t], np.c_[s[i + 1], 0 * i]], 1) / T + o[:2]; h, u = (h[:, ::-1], u[:, ::-1]) if rv else (h, u); b.add(W, h, u, C, mat)
    return b

def _turned(P, n=2):
    """Corner cutting: turns a few key points into a smooth turned profile; both ends stay."""
    P = np.asarray(P, float)
    for _ in range(n): P = np.vstack([P[:1], np.stack([P[:-1] * .75 + P[1:] * .25, P[:-1] * .25 + P[1:] * .75], 1).reshape(-1, 2), P[-1:]])
    return [tuple(p) for p in P]

def splat(b, fr, u, prof, t, w=0., mat=TIMBER, seed=0, grime=.45, moss=0.):
    """Board sawn to a symmetrical outline. prof = [(height, half width)] from bottom to top, front face at w, thickness t."""
    O, R = fr; P = np.asarray(prof, float); n = len(P); r = np.random.default_rng(seed); o = r.random(2); L_ = np.c_[u - P[:, 1], P[:, 0]]; Q = np.c_[u + P[:, 1], P[:, 0]]; V = np.vstack([np.c_[X, np.full(n, z)] for z in (w, w - t) for X in (L_, Q)]); i = np.arange(n - 1); T = TILE_M[mat]; g = lambda a, c: np.stack([a * n + i, c * n + i, c * n + i + 1, a * n + i + 1], 1)
    F = np.vstack([g(0, 1), g(3, 2), g(2, 0), g(1, 3), [[2 * n, 3 * n, n, 0], [n - 1, 2 * n - 1, 4 * n - 1, 3 * n - 1]]]); U = np.stack([V[:, 1] + V[:, 2] * .7, V[:, 0] + V[:, 2]], 1) / T + o; b.add(V @ R.T + O, F, U[F], [0, moss, grime * r.uniform(.6, 1.3), r.random()], mat); return b

def curve(p0, p1, p2, n=9): t = np.linspace(0, 1, n)[:, None]; p0, p1, p2 = (np.asarray(p, float) for p in (p0, p1, p2)); return p0 * (1 - t) ** 2 + 2 * p1 * t * (1 - t) + p2 * t ** 2

def rail_hull(ctx, p0, p1, h, t=.05): p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = unit((p1 - p0) * (1, 1, 0)); n = np.array([-d[1], d[0], 0]) * t; ctx.hulls.append([tuple(p + s * n + (0, 0, z)) for p in (p0, p1) for s in (-1, 1) for z in (0, h)])

def handrail(b, p0, p1, seed, w=.075, h=.050, **k): ts(b, p0, p1, w, h, TIMBER, seed, checks=1, r=.014, wear=.006, step=.35, **k)

def floor_boards(b, x0, x1, y0, y1, z, seed, along="u", t=.034, nails=(), moss=.1):
    """Deck boards with open joints and iron stains where they are nailed."""
    r = np.random.default_rng(seed); A, B_ = (y0, y1) if along == "u" else (x0, x1); xs = np.r_[A, A + np.cumsum(split_len(B_ - A, .13, .19, r))]
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])): j = r.uniform(-.0015, .0015); e = (x0, x1, a + .003, c - .003) if along == "u" else (a + .003, c - .003, y0, y1); tb(b, FL, *e, z - t, z + j, TIMBER, key_seed(seed, i), along, checks=int(r.random() < .3), step=.6, fix=nails, r=.005, wear=.004, moss=moss * r.uniform(.2, 1.6), grime=.45)

def painted(col_): return {"blue": P_BLUE, "red": P_RED, "sage": P_SAGE, "cream": P_CREAM}[col_]

def packing(b, w, h, y0, y1, seed, rise=0., bottom=None, mat=PLASTER, play=.020):
    """Mortar between frame and wall: closes the mounting play behind the stone surround and reaches 2 mm into the wall, so no light comes through."""
    K = dict(r=0, grime=.7); zs = h - rise if rise else h + .002; e = .002
    for s in (-1, 1): bx(b, FR, *sorted((s * (w / 2 - play - .004), s * (w / 2 + e))), 0 if bottom is None else -e, zs, -y1, -y0, mat, key_seed(seed, s), "v", **K)
    if rise: arch_ring(b, FR, -w / 2 - e, w / 2 + e, zs, rise + e, .040, -y1, -y0, mat, seed, 22, .7)
    else: bx(b, FR, -w / 2 + play + .004, w / 2 - play - .004, h - play - .004, h + e, -y1, -y0, mat, key_seed(seed, 5), **K)
    if bottom is not None: bx(b, FR, -w / 2 + play + .004, w / 2 - play - .004, -e, bottom + .004, -y1, -y0, mat, key_seed(seed, 6), **K)

def rise_in(a, fw, rise):
    """Rise of the arch that runs parallel to an outer arch (half width a, given rise) at distance fw, counted from the same springing line."""
    R = (a * a + rise * rise) / (2 * rise); return rise - fw if R - fw >= a - fw else rise

def arch_pts(a, zs, rise, m=0., n=15):
    """Outline of a segmental or round arch over half width a, springing at zs, moved inwards by m."""
    R = (a * a + rise * rise) / (2 * rise); cz = zs + rise - R; ai = a - m; t = math.atan2(ai, zs - cz) if zs - cz > 1e-9 else math.pi / 2; Rm = R - m; t = math.asin(min(1., ai / Rm)); an = np.linspace(-t, t, n); return np.stack([Rm * np.sin(an), cz + Rm * np.cos(an)], 1)

def arch_ring(b, f, u0, u1, zs, rise, fw, w0, w1, mat, seed, n=14, grime=.45, slim=0.):
    """Curved head: outer arch over u0..u1, thickness fw, built from two jointed halves. slim = taken off the outer edge, because the straight voussoirs of a surround cut the corner."""
    a = (u1 - u0) / 2; c = (u0 + u1) / 2; A, I = arch_pts(a, zs, rise, slim, n + 1), arch_pts(a, zs, rise, fw, n + 1); O, R = f; T = TILE_M[mat]
    for h, (i0, i1) in enumerate(((0, n // 2), (n // 2, n))):
        r = np.random.default_rng(key_seed(seed, h)); k = np.arange(i0, i1 + 1); m = len(k); L_ = [np.c_[c + I[k, 0], I[k, 1], np.full(m, w1)], np.c_[c + A[k, 0], A[k, 1], np.full(m, w1)], np.c_[c + A[k, 0], A[k, 1], np.full(m, w0)], np.c_[c + I[k, 0], I[k, 1], np.full(m, w0)]]; V = np.vstack(L_); i = np.arange(m - 1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A[k], axis=0), axis=1))]; F, U = [], []; o = r.random(2); wd = [fw, w1 - w0, fw, w1 - w0]; acc = np.r_[0, np.cumsum(wd)]
        for q in range(4): p = (q + 1) % 4; F.append(np.stack([q * m + i, p * m + i, p * m + i + 1, q * m + i + 1], 1)[:, ::-1]); U.append(np.stack([np.c_[s[i + 1], 0 * i + acc[q]], np.c_[s[i + 1], 0 * i + acc[q + 1]], np.c_[s[i], 0 * i + acc[q + 1]], np.c_[s[i], 0 * i + acc[q]]], 1))
        F, U = np.vstack(F), np.concatenate(U) / T + o; e = [[0, m, 2 * m, 3 * m], [4 * m - 1, 3 * m - 1, 2 * m - 1, m - 1]]; ue = np.array([[(0, 0), (fw, 0), (fw, w1 - w0), (0, w1 - w0)]] * 2, float) / T + o; b.add(V @ R.T + O, np.vstack([F, e]), np.concatenate([U, ue]), [0, 0, grime, r.random()], mat)

def cut_planks(b, f, a0, a1, z0, top, w0, w1, seed, lo=.12, hi=.19, mat=TIMBER, groove=.0016, fix=(), grime=.5, checks=.35, stain=None):
    """Vertical planks with worn edges, each cut to the outline top(u)."""
    r = np.random.default_rng(seed); xs = a0 + np.r_[0, np.cumsum(split_len(a1 - a0, lo, hi, r))]
    for k, (x0, x1) in enumerate(zip(xs[:-1], xs[1:])):
        t0, t1 = top(x0 + groove / 2), top(x1 - groove / 2); zt = min(t0, t1); t = Buf(); tb(t, f, x0 + groove / 2, x1 - groove / 2, z0 + r.uniform(0, .004), zt, w0, w1 + r.uniform(-.0015, .0015), mat, key_seed(seed, k), "v", checks=int(r.random() < checks), step=.32, r=.0045, wear=.0014, fix=fix, grime=grime, wet=0.)
        if abs(t1 - t0) > .004 or max(top((x0 + x1) / 2) - zt, 0) > .004:                                           # follow the curve at the upper end
            O, R = f; zc = top((x0 + x1) / 2); xm = (x0 + x1) / 2; hw = (x1 - x0) / 2
            def fn(V):
                q = (V - O) @ R; u, v = q[:, 0], q[:, 1]; g = np.clip((v - (zt - .12)) / .12, 0, 1); q[:, 1] = v + g * (np.array([top(x) for x in np.clip(u, x0 + groove / 2, x1 - groove / 2)]) - zt); return q @ R.T + O
            t.deform(fn)
        b.merge(t)
    return xs

def footed(b, zmax=.45, k=.55):
    """Splash zone: darker, damp and a little green towards the ground."""
    def fn(V, C): h = np.clip(1 - V[:, 2] / zmax, 0, 1) ** 1.5; C = C.copy(); C[:, 2] = np.clip(C[:, 2] + k * h, 0, 1); C[:, 0] = np.clip(C[:, 0] + .25 * h, 0, 1); C[:, 1] = np.clip(C[:, 1] + .22 * h * (noise3(V * 9, 5) > .1), 0, 1); return C
    return b.paint(fn)

def ring_pull(b, f, u, v, w, seed, R_=.045):
    O, R = f; P = lambda *q: R @ np.array(q, float) + O; lathe(b, [(.036, 0), (.036, .004), (.028, .010), (.012, .014), (.012, .022), (0, .026)], P(u, v, w), R[:, 2], 12, IRON, seed, grime=.7); ring(b, P(u, v - R_ + .004, w + .020), R_, .0065, R @ np.array([0, .28, .96]), IRON, seed + 1, 18, 6)

def lock_plate(b, f, u, v, w, seed): O, R = f; flat(b, f, [(u - .022, v - .060), (u + .022, v - .060), (u + .026, v - .02), (u + .026, v + .045), (u, v + .070), (u - .026, v + .045), (u - .026, v - .02)], w + .004, .005, IRON, seed); flat(b, f, [(u - .004, v - .028), (u + .004, v - .028), (u + .0035, v + .002), (u - .0035, v + .002)], w + .0045, .001, GRIT, seed, grime=1.); prism(b, circ((u, v + .004), .0065, 8), (O + R[:, 2] * (w + .0046), R), .001, GRIT, 3, grime=1.); [nail(b, O + R @ np.array([u + x, v + y, w + .004]), R[:, 2], .0045, 3) for x, y in ((-.014, -.050), (.014, -.050), (0, .056))]

def thumb_latch(b, f, u, v, w, seed): O, R = f; P = lambda *q: R @ np.array(q, float) + O; flat(b, f, [(u - .018, v - .10), (u + .018, v - .10), (u + .024, v + .05), (u, v + .085), (u - .024, v + .05)], w + .004, .005, IRON, seed); sweep(b, [P(u, v - .085, w + .004), P(u, v - .07, w + .030), P(u, v - .02, w + .045), P(u, v + .015, w + .032), P(u, v + .026, w + .004)], .016, np.array([.007, .008, .010, .008, .007]), R[:, 0], IRON, seed + 1, .7, bevel=.25); sweep(b, [P(u, v + .042, w + .002), P(u, v + .044, w + .030), P(u, v + .036, w + .048)], .024, .005, R[:, 0], IRON, seed + 2, .7)

def panel(b, f, u0, u1, v0, v1, w, mat, seed, bev=.05, rise=.010, depth=.018):
    """Raised and fielded panel lying behind its frame."""
    O, R = f; q = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]; i = [(u0 + bev, v0 + bev), (u1 - bev, v0 + bev), (u1 - bev, v1 - bev), (u0 + bev, v1 - bev)]; m = [(u0 + bev - .006, v0 + bev - .006), (u1 - bev + .006, v0 + bev - .006), (u1 - bev + .006, v1 - bev + .006), (u0 + bev - .006, v1 - bev + .006)]; V = np.array([(*p, w) for p in q] + [(*p, w + rise * .55) for p in m] + [(*p, w + rise) for p in i] + [(*p, w - depth) for p in q]); F = np.array([[k + s, (k + 1) % 4 + s, (k + 1) % 4 + s + 4, k + s + 4] for s in (0, 4) for k in range(4)] + [[8, 9, 10, 11], [15, 14, 13, 12]]); uv = V[:, [1, 0]] / TILE_M[mat] + np.random.default_rng(seed).random(2); b.add(V @ R.T + O, F, uv[F], [0, 0, .5, np.random.default_rng(seed).random()], mat)

def mould(b, f, u0, u1, v0, v1, w, mat, seed, t=.014):
    """Small bead around a panel."""
    O, R = f; P = lambda *q: R @ np.array(q, float) + O
    for k, (a, c) in enumerate((((u0, v0), (u1, v0)), ((u1, v0), (u1, v1)), ((u1, v1), (u0, v1)), ((u0, v1), (u0, v0)))): a, c = np.array(a), np.array(c); d = (c - a) / np.linalg.norm(c - a); n = np.array([-d[1], d[0]]) * t / 2; ts(b, P(*(a + n), w), P(*(c + n), w), t, t, mat, key_seed(seed, k), up=R[:, 2], checks=0, r=.005, step=2., wear=.001, grime=.6)

def putty(b, f, u0, u1, v0, v1, w, seed, mat, t=.009):
    """Old putty fillet around a pane, painted over in the colour of the frame."""
    for k, (a, c, d) in enumerate((((u0, v0), (u1, v0), (0, 1)), ((u0, v1), (u1, v1), (0, -1)), ((u0, v0), (u0, v1), (1, 0)), ((u1, v0), (u1, v1), (-1, 0)))):
        a, c, d = np.array(a, float), np.array(c, float), np.array(d, float); V = np.array([(*a, w - .0015), (*c, w - .0015), (*(c + d * t), w - .0015), (*(a + d * t), w - .0015), (*a, w + t * .9), (*c, w + t * .9)]); F = np.array([(0, 3, 2, 1), (4, 5, 2, 3), (0, 1, 5, 4), (0, 4, 3, -1), (1, 2, 5, -1)]); e = c - a; F = F if e[0] * d[1] - e[1] * d[0] > 0 else np.array([(1, 2, 3, 0), (3, 2, 5, 4), (4, 5, 1, 0), (3, 4, 0, -1), (5, 2, 1, -1)]); l = np.linalg.norm(e); s_ = np.array([0, l, l, 0, 0, l]); p_ = np.array([0, 0, 1, 1, -.9, -.9]) * t; U = np.stack([s_, p_], 1)[F]; U[3:] = np.array([(0, 0), (t, 0), (0, t), (0, 0)]); b.add(V @ f[1].T + f[0], F, U / TILE_M[mat] + (seed % 97) * .13 + k * .31, [0, 0, .7, .45], mat)

def sash(b, f, u0, u1, v0, v1, w, mat, seed, st=.042, rt=.042, rb=.060, cols=2, rows=3, t=.034, bar=.018, grime=.5, crack=None):
    """Glazed leaf: stiles through, rails between, glazing bars and one pane per light. w = front face."""
    for k, (a, c) in enumerate(((u0, u0 + st), (u1 - st, u1))): tb(b, f, a, c, v0, v1, w - t, w, mat, key_seed(seed, "s", k), "v", checks=0, step=.4, r=.004, wear=.002, grime=grime)
    for k, (a, c) in enumerate(((v0, v0 + rb), (v1 - rt, v1))): tb(b, f, u0 + st, u1 - st, a, c, w - t + .0006, w - .0006, mat, key_seed(seed, "r", k), checks=0, step=.4, r=.004, wear=.002, grime=grime)
    U, V = np.linspace(u0 + st, u1 - st, cols + 1), np.linspace(v0 + rb, v1 - rt, rows + 1)
    for u in U[1:-1]: tb(b, f, u - bar / 2, u + bar / 2, V[0], V[-1], w - t + .006, w - .004, mat, key_seed(seed, "bv", u), "v", checks=0, step=9., r=.004, wear=.001, grime=grime)
    for v in V[1:-1]:
        for a, c in zip(U[:-1], U[1:]): tb(b, f, a + (bar / 2 if a > U[0] else 0), c - (bar / 2 if c < U[-1] else 0), v - bar / 2, v + bar / 2, w - t + .0065, w - .0045, mat, key_seed(seed, "bh", v, a), checks=0, step=9., r=.004, wear=.001, grime=grime)
    r = np.random.default_rng(seed)
    for i, (a, c) in enumerate(zip(U[:-1], U[1:])):
        for j, (d, e) in enumerate(zip(V[:-1], V[1:])): g = bar / 2 - .002; o = -.007; q = (a + (g if i else o), c - (g if i < cols - 1 else o), d + (g if j else o), e - (g if j < rows - 1 else o)); p = (a + (g if i else -.003), c - (g if i < cols - 1 else -.003), d + (g if j else -.003), e - (g if j < rows - 1 else -.003)); gl(b, f, rect(*q), w - t * .55 + r.uniform(-.0006, .0006), key_seed(seed, "g", i, j), .003); putty(b, f, p[0] + .003, p[1] - .003, p[2] + .003, p[3] - .003, w - t * .55, seed, mat)

def wframe(ctx, W, H, seed, mat, fw=.048, sillp=.075, f=None, dep=WDEP, mullion=False, stop=True, hull=True):
    """Fixed window frame with a sloping sill board. Returns half width and height range of the clear light."""
    b = ctx.b; wall = f is None; f = f or wf(); a = W / 2 - WPL; z0, z1 = WPT, H - WPT
    for s in (-1, 1): tb(b, f, *sorted((s * a, s * (a - fw))), z0, z1, -dep, 0, mat, key_seed(seed, "j", s), "v", checks=0, step=.35, r=.005, wear=.003)
    tb(b, f, -a + fw, a - fw, z1 - fw, z1, -dep + .001, -.001, mat, key_seed(seed, "h"), checks=0, step=.4, r=.005); t = Buf(); tb(t, f, -a + .002, a - .002, z0, z0 + fw + .006, -dep - .012, sillp, mat, key_seed(seed, "s"), checks=0, step=.2, r=.006, wear=.004); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .20 * np.clip(WSET - .010 - V[:, 1], 0, 1) * (V[:, 2] > z0 + fw * .5)]); b.merge(t)
    if mullion: tb(b, f, -.024, .024, z0 + fw + .006, z1 - fw, -dep + .001, -.001, mat, key_seed(seed, "m"), "v", checks=0, r=.005)
    if stop: [bx(b, f, *q, -dep + .003, -dep + .020, mat, key_seed(seed, "st", k), g, r=.002, grime=.55) for k, (q, g) in enumerate((((-a + fw - .006, -a + fw + .012, z0 + fw, z1 - fw), "v"), ((a - fw - .012, a - fw + .006, z0 + fw, z1 - fw), "v"), ((-a + fw + .012, a - fw - .012, z1 - fw - .012, z1 - fw + .006), "u"), ((-a + fw + .012, a - fw - .012, z0 + fw, z0 + fw + .018), "u")))]
    if wall: packing(b, W, H, .166, WSET + dep - .007, key_seed(seed, "pk"), bottom=WPT)
    if hull: ctx.hull(f, -a, a, z0, z1, -dep, 0)
    return a - fw, z0 + fw + .006, z1 - fw
