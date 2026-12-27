"""Shared parts of the narrow (V2) and wide (V3) doors, windows and shutters. Joinery helpers as in Batch_008 and Batch_018, riveted green iron as in Batch_021.
Origin of a door: middle of the opening on the outer wall face, floor level. Origin of a window: middle of the opening, outer wall face, z = 0 on the sill.
Frames are 40 mm narrower and 15 to 20 mm lower than the opening, because a stone surround may reach 12 mm into it; a mortar packing behind the surround closes that play."""
from orra_joinery import *
from orra_look_materials import *

PLAY, SET = .020, .10                                      # play at each jamb and at the head, depth of a door frame behind the wall face
def frame_parts(b, w, h, seed, fw=.070, dep=.105, mat=TIMBER, rise=0., sill=True, stop=True, fr=None, wfix=()):
    """Timber door frame for a clear opening w x h (outer size): two jambs, head (flat or segmental) and a worn threshold. Returns inner half width and head height."""
    f = fr or (FR[0] - FR[1][:, 2] * SET, FR[1]); a = w / 2 - PLAY; H = h - PLAY; zs = H - rise
    for s in (-1, 1): u = sorted((s * a, s * (a - fw))); tb(b, f, *u, 0, zs + (0 if rise else 0), -dep, 0, mat, key_seed(seed, "j", s), "v", checks=1, step=.35, r=.008, fix=wfix, grime=.5); us = sorted((s * (a - fw + .008), s * (a - fw - .014))); (bx(b, f, *us, .02, zs - (fw if not rise else 0), -dep + .004, -dep + .040, mat, key_seed(seed, "st", s), "v", r=.002, grime=.55) if stop else None)
    if not rise: tb(b, f, -a + fw - .0, a - fw + .0, H - fw, H, -dep + .001, -.001, mat, key_seed(seed, "h"), checks=1, step=.35, r=.008, grime=.45); (bx(b, f, -a + fw, a - fw, H - fw - .014, H - fw + .008, -dep + .0045, -dep + .0395, mat, key_seed(seed, "sh"), r=.002, grime=.55) if stop else None)
    else: arch_ring(b, f, -a, a, zs, rise, fw, -dep, 0., mat, key_seed(seed, "ar"), 22, slim=.012); (arch_ring(b, f, -a + fw, a - fw, zs, rise_in(a, fw, rise), .014, -dep + .004, -dep + .040, mat, key_seed(seed, "as"), 22) if stop else None)
    if sill: t = Buf(); tb(t, f, -a + .004, a - .004, .0, .022, -dep - .02, .050, TIMBER, key_seed(seed, "si"), checks=1, step=.12, r=.007, wear=.004); tb(b, f, -a + fw - .004, a - fw + .004, .008, .036, -dep + .005, -dep + .037, TIMBER, key_seed(seed, "sr"), checks=0, step=.4, r=.007, wear=.003); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .006 * np.exp(-(V[:, 0] / (.30 * w)) ** 2) * (V[:, 2] > .012)]); b.merge(t)
    if fr is None: packing(b, w, h, .166, SET + dep - .007, key_seed(seed, "pk"), rise + PLAY if rise else 0.)
    return a - fw, H - fw
def leaf_frame(sg): return FR if sg > 0 else (np.zeros(3), np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1))
HGX, HGY, HGZ = .005, -.052, .016                          # shutter hinge line: outside the opening edge, in front of a surround up to 30 mm proud; height over the sill
HF = lambda w=0.: (np.array([0, 0, 0.]), FR[1])
WPIV = "middle of the opening width on the outer wall face, z = 0 on the sill"
def shutter(b, f, sg, W, H, seed, kind, mat, w=0., t=.032):
    """Shutter leaf running from the hinge line (u = 0) towards sg; front face w."""
    u = lambda a, c: sorted((sg * a, sg * c)); r = np.random.default_rng(seed)
    if kind == "plank":
        a0, a1 = u(.004, W); cut_planks(b, f, a0, a1, 0, lambda q: H, w - t + .012, w, key_seed(seed, "p"), .11, .16, mat=mat, checks=0, grime=.5)
        for z in ((.12, H - .12) if H < 1 else (.16, H / 2, H - .16)): tb(b, f, *u(.030, W - .030), z - .040, z + .040, w - t - .010, w - t + .013, mat, key_seed(seed, "l", z), checks=0, r=.005, step=.4)
    else:
        st = .055
        for k, (a, c) in enumerate(((.004, .004 + st), (W - st, W))): tb(b, f, *u(a, c), 0, H, w - t, w, mat, key_seed(seed, "s", k), "v", checks=0, step=.35, r=.005, wear=.003)
        rl = (0, .085), (H * .46, H * .46 + .060), (H - .065, H); [tb(b, f, *u(.004 + st, W - st), a, c, w - t + .0007, w - .0007, mat, key_seed(seed, "r", k), checks=0, r=.005) for k, (a, c) in enumerate(rl)]
        for z0, z1 in ((rl[0][1], rl[1][0]), (rl[1][1], rl[2][0])):
            n = int(round((z1 - z0) / .040)); p = (z1 - z0) / n; uu = u(.004 + st - .004, W - st + .004)
            for k in range(n): box(b, (uu[1] - uu[0], .046, .0075), P3(f, (uu[0] + uu[1]) / 2, z0 + p * (k + .5), w - t / 2), f[1] @ rot("x", math.radians(-50) + r.normal(0, .025)), mat, key_seed(seed, "l", z0, k), r=.0018, grime=.5)
def shutter_iron(b, f, sg, W, zs, seed, w=0., L_=None):
    """Strap hinges with the knuckle on the hinge line, plus the pintle eye."""
    for z in zs: strap_hinge(b, f, 0, z, L_ or W * .62, w, key_seed(seed, "h", z) % 999, .0085, .032, sg, 3)
def shutter_pin(b, x, z, seed, dirx): 
    rod(b, (x, HGY, z - .040), (x, HGY, z + .022), .0058, IRON, seed, 7, grime=.8); sweep(b, [(x, HGY, z - .034), (x + dirx * .020, HGY + .012, z - .034), (x + dirx * .030, .004, z - .034)], .012, .010, (0, 0, 1), IRON, seed + 1, .8)
def leaf_blob(b, p, n, seed, R_=.09, size=.030, up=.5, mat=MOSS, shade=.5, ymax=None):
    """Cluster of small closed leaves (8 triangles each); leaves beyond y = ymax are left out."""
    r = np.random.default_rng(seed); d = r.normal(size=(n, 3)); d[:, 2] = np.abs(d[:, 2]) * up + .15; d /= np.linalg.norm(d, axis=1)[:, None]; c = np.asarray(p) + d * R_ * r.uniform(.35, 1, (n, 1)) ** .7; T = np.array([(0, 0, 0), (.45, .32, .10), (1, 0, -.04), (.45, -.32, .10), (.45, 0, .02), (.45, 0, -.05)]); F = np.array([(0, 3, 4), (3, 2, 4), (2, 1, 4), (1, 0, 4), (3, 0, 5), (2, 3, 5), (1, 2, 5), (0, 1, 5)])
    x = d + r.normal(0, .45, (n, 3)); x /= np.linalg.norm(x, axis=1)[:, None]; y = np.cross((0, 0, 1.), x); y /= np.linalg.norm(y, axis=1)[:, None] + 1e-9; z = np.cross(x, y); s = size * r.uniform(.6, 1.3, n)
    if ymax is not None: k = (c[:, None] + s[:, None, None] * (T[None, :, :1] * x[:, None] + T[None, :, 1:2] * y[:, None] + T[None, :, 2:] * z[:, None]))[..., 1].max(1) < ymax; c, x, y, z, s = c[k], x[k], y[k], z[k], s[k]; n = len(c)      # leaves that would grow into the wall
    V = (c[:, None] + s[:, None, None] * (T[None, :, :1] * x[:, None] + T[None, :, 1:2] * y[:, None] + T[None, :, 2:] * z[:, None])).reshape(-1, 3); G = (F[None] + (np.arange(n) * 6)[:, None, None]).reshape(-1, 3); U = (np.tile(T[:, :2] * size, (n, 1)) + np.repeat(r.random((n, 2)), 6, 0)) / TILE_M[mat]; h = np.clip((V[:, 2] - p[2]) / R_, 0, 1); b.add(V, G, U[G], np.stack([0 * h, 0 * h, .55 * (1 - h), np.repeat(np.clip(r.normal(shade, .15, n), 0, 1), 6)], 1), mat)
def _band(b, plan, z, h, t, seed):
    """Flat iron bent on edge along a plan line (x, y), height h, thickness t outwards."""
    P = np.asarray(plan, float); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; n = np.stack([d[:, 1], -d[:, 0]], 1); q = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = len(P); O_, I_ = P + n * t / 2, P - n * t / 2; V = np.vstack([np.c_[X, np.full(m, z + s * h / 2)] for X in (O_, I_) for s in (-1, 1)]); i = np.arange(m - 1); g = lambda a, c: np.stack([a * m + i, a * m + i + 1, c * m + i + 1, c * m + i], 1); F = np.vstack([g(0, 1), g(1, 3), g(3, 2), g(2, 0), [[0, m, 3 * m, 2 * m], [m - 1, 3 * m - 1, 4 * m - 1, 2 * m - 1]]]); U = np.c_[np.tile(q, 4) + np.repeat([0, 0, t, t], m), V[:, 2] + np.repeat([0, 0, t, t], m)] / TILE_M[IRON] + np.random.default_rng(seed).random(2); b.add(V, F, U[F], [.05, 0, .7, .5], IRON)
def _chord(poly, n, c):
    """Ends of the line n . p = c inside a convex polygon."""
    P = []
    for p, q in zip(poly, np.roll(poly, -1, 0)):
        a, b_ = n @ p - c, n @ q - c
        if a * b_ < 0: P.append(p + (q - p) * a / (a - b_))
    return np.array(P[:2]) if len(P) >= 2 else None
LF = (np.array([0, .006, 0.]), FR[1])                      # frame of a hinged leaf: hinge line 6 mm in front of its street face
def gl(b, fr, poly, w, seed=0, t=.004): O, R = fr; return prism(b, ccw(poly), (O + R[:, 2] * w, R), t, PANE, seed, grime=.1)      # clear pane
W = lambda x, z, w=0.: np.array([x, -w, z], float)         # point given by position along the wall, height and distance in front of it
SEE = "Nanite off, 2 automatic LODs: see-through glass (UNREAL_IMPORT.md, 4c)"
def quad(b, p, mat, uv=None, c=(0, 0, .5, .5)): p = np.asarray(p, float); u = p[1] - p[0]; u = u / np.linalg.norm(u); n = np.cross(p[1] - p[0], p[3] - p[0]); v = np.cross(n / np.linalg.norm(n), u); b.add(p, [[0, 1, 2, 3]], np.stack([(p - p[0]) @ u, (p - p[0]) @ v], 1)[None] / TILE_M[mat], list(c), mat)
def T(b, u0, u1, v0, v1, w0, w1, mat, seed, grain="u", f=FR, **k): k.setdefault("checks", 0 if mat != TIMBER else 1); k.setdefault("r", .005); k.setdefault("step", .45); return tb(b, f, u0, u1, v0, v1, w0, w1, mat, seed, grain, **k)
def dnail(b, p, n, r=.007, seed=0): return lathe(b, [(r * .94, -.0065), (r, 0), (r * .8, r * .55), (0, r * .75)], p, n, 6, IRON, seed, grime=.75)      # nail and bolt with a skirt: no gap over a worn board
def dbolt(b, p, n, r=.012, seed=0, mat=IRON): return lathe(b, [(r * 1.62, -.0060), (r * 1.7, 0), (r * 1.7, r * .3), (r, r * .32), (r * .95, r * .9), (0, r * 1.2)], p, n, 7, mat, seed, grime=.7)
def leaf_uv(sg): return lambda a, c: sorted((sg * a, sg * c))
def knuckles(b, zs, seed, h=.05, r=.0085, sg=0, y=.006):
    """Butt hinge barrels on the hinge line x = y = 0, with their flaps on the leaf face at y when sg is given."""
    if sg: [bx(b, FL, *sorted((-sg * .003, sg * .024)), y - .0018, y + .002, z + .002, z + h - .002, IRON, seed + 9, "w", r=.0006, grime=.7) for z in zs]
    for k, z in enumerate(zs): lathe(b, [(0, 0), (r * .7, 0), (r, .003), (r, h - .003), (r, h), (r * .7, h + .001), (0, h + .001)], (0, 0, z), n=8, mat=IRON, seed=seed + k, grime=.7)
def knob(b, f, u, v, w, seed, mat=BRASS, r=.026): O, R = f; lathe(b, [(r * 1.25, 0), (r * 1.25, .004), (r * .55, .009), (r * .42, .022), (r * .8, .032), (r, .044), (r * .86, .056), (r * .4, .063), (0, .064)], P3(f, u, v, w), R[:, 2], 12, mat, seed, grime=.45)
def glazed(b, g, f, u0, u1, v0, v1, mat, seed, cols=2, rows=(.5,), st=.046, rb=.055, rt=.046, t=.044, bar=.020, w=0., tongue=True):
    """Framed shop light: stiles, rails, bars, one pane per field. rows = heights of the horizontal bars as fractions. b takes the timber, g the glass."""
    for k, (a, c) in enumerate(((u0, u0 + st), (u1 - st, u1))): T(b, a, c, v0, v1, w - t, w, mat, key_seed(seed, "s", k), "v", f)
    for k, (a, c) in enumerate(((v0, v0 + rb), (v1 - rt, v1))): T(b, u0 + st, u1 - st, a, c, w - t + .002, w - .002, mat, key_seed(seed, "r", k), "u", f)
    e = .007; q0, q1 = w - t * .78, w - t * .22; tongue and [bx(b, f, a, c, d, h_, q0, q1, mat, 3, gr, r=0, grime=1.) for a, c, d, h_, gr in ((u0 - e, u0 + .012, v0 + .012, v1 - .012, "v"), (u1 - .012, u1 + e, v0 + .012, v1 - .012, "v"), (u0 - e, u1 + e, v0 - e, v0 + .012, "u"), (u0 - e, u1 + e, v1 - .012, v1 + e, "u"))]        # hidden tongue: no light through the joints
    U = np.linspace(u0 + st, u1 - st, cols + 1); V = np.r_[v0 + rb, [v0 + rb + (v1 - rt - v0 - rb) * q for q in rows], v1 - rt]; h = bar / 2
    for k, u in enumerate(U[1:-1]): T(b, u - h, u + h, V[0], V[-1], w - t + .007, w - .006, mat, key_seed(seed, "bv", k), "v", f, step=9., r=.004)
    for j, v in enumerate(V[1:-1]): [T(b, a + (h if a > U[0] else 0), c - (h if c < U[-1] else 0), v - h, v + h, w - t + .0092, w - .0082, mat, key_seed(seed, "bh", j, a), "u", f, step=9., r=.004) for a, c in zip(U[:-1], U[1:])]
    r = np.random.default_rng(seed); pw = w - t * .55
    for i, (a, c) in enumerate(zip(U[:-1], U[1:])):
        for j, (d, e) in enumerate(zip(V[:-1], V[1:])): q = (a + (h - .004 if i else -.005), c - (h - .004 if i < cols - 1 else -.005), d + (h - .004 if j else -.005), e - (h - .004 if j < len(V) - 2 else -.005)); gl(g, f, rect(*q), pw + r.uniform(-.0007, .0007), key_seed(seed, "g", i, j), .004); putty(b, f, a + (h if i else 0), c - (h if i < cols - 1 else 0), d + (h if j else 0), e - (h if j < len(V) - 2 else 0), pw, seed, mat)
def glazed_fill(b, g, f, u0, u1, v0, v1, mat, seed, cols, rows, t, bar=.020):
    """Bars and panes between existing stiles and rails."""
    U = np.linspace(u0, u1, cols + 1); V = np.r_[v0, [v0 + (v1 - v0) * q for q in rows], v1]; h = bar / 2; r = np.random.default_rng(seed); pw = -t * .55
    for k, u in enumerate(U[1:-1]): T(b, u - h, u + h, v0, v1, -t + .007, -.006, mat, key_seed(seed, "bv", k), "v", f, step=9., r=.004)
    for j, v in enumerate(V[1:-1]): [T(b, a + (h if a > U[0] else 0), c - (h if c < U[-1] else 0), v - h, v + h, -t + .0092, -.0082, mat, key_seed(seed, "bh", j, a), "u", f, step=9., r=.004) for a, c in zip(U[:-1], U[1:])]
    n = len(V) - 1
    for i, (a, c) in enumerate(zip(U[:-1], U[1:])):
        for j, (d, e) in enumerate(zip(V[:-1], V[1:])): gl(g, f, rect(a + (h - .004 if i else -.005), c - (h - .004 if i < cols - 1 else -.005), d + (h - .004 if j else -.005), e - (h - .004 if j < n - 1 else -.005)), pw + r.uniform(-.0007, .0007), key_seed(seed, "g", i, j), .004); putty(b, f, a + (h if i else 0), c - (h if i < cols - 1 else 0), d + (h if j else 0), e - (h if j < n - 1 else 0), pw, seed, mat)
def stall(b, f, u0, u1, v0, v1, mat, seed, n=1, w=0., st=.07, t=.045):
    """Panelled stall riser under a shop window: rails, stiles, raised panels with a bead, closed at the back."""
    T(b, u0, u1, v0, v0 + st * 1.2, w - t, w, mat, key_seed(seed, "a"), "u", f); T(b, u0, u1, v1 - st, v1, w - t, w, mat, key_seed(seed, "b"), "u", f); U = np.linspace(u0, u1, n + 1)
    for k, u in enumerate(U): a, c = max(u0, u - st / 2) if k else u0, min(u1, u + st / 2) if k < n else u1; a, c = (u0, u0 + st) if k == 0 else (u1 - st, u1) if k == n else (a, c); T(b, a, c, v0 + st * 1.2, v1 - st, w - t + .002, w - .002, mat, key_seed(seed, "s", k), "v", f)
    for k in range(n): a, c = (U[k] + (st if k == 0 else st / 2)), (U[k + 1] - (st if k == n - 1 else st / 2)); panel(b, f, a - .004, c + .004, v0 + st * 1.2 - .004, v1 - st + .004, w - .020, mat, key_seed(seed, "p", k), bev=min(.045, (c - a) * .2), rise=.010, depth=.018); mould(b, f, a, c, v0 + st * 1.2, v1 - st, w - .012, mat, key_seed(seed, "m", k), .013)
def skin(b, P, mat, seed=0, t=.004, grime=.4, wet=0., moss=0., shade=None, swap=False, uv=None, C=None):
    """Closed thin sheet over a grid of points (nu, nv, 3): cloth, hides, bent metal. Front = side of (dP/du x dP/dv). UV in metres along the grid; swap puts U along v."""
    P = np.asarray(P, float); a, c = P.shape[:2]; du, dv = np.gradient(P, axis=0), np.gradient(P, axis=1); N = np.cross(du, dv); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-12); I = np.arange(a * c).reshape(a, c); r = np.random.default_rng(seed); T_ = TILE_M[mat]
    s = np.cumsum(np.concatenate([np.zeros((1, c)), np.linalg.norm(np.diff(P, axis=0), axis=2)]), 0); q = np.cumsum(np.concatenate([np.zeros((a, 1)), np.linalg.norm(np.diff(P, axis=1), axis=2)], 1), 1); UV = np.stack([s, q], -1).reshape(-1, 2) if uv is None else np.asarray(uv, float).reshape(-1, 2); UV = (UV[:, ::-1] if swap else UV) / T_ + (r.random(2) if uv is None else 0)
    V, B_ = P.reshape(-1, 3), (P - N * t).reshape(-1, 3); n8 = noise3(V * 5 + seed % 41, 5); sh = r.random() if shade is None else shade; K = np.stack([np.full(len(V), wet), np.full(len(V), moss), np.clip(grime * (.6 + .8 * n8), 0, 1), np.full(len(V), sh)], 1) if C is None else np.asarray(C, float).reshape(-1, 4)
    F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); b.add(V, F, UV[F], K, mat); b.add(B_, F[:, ::-1], UV[F[:, ::-1]], K, mat); rim = np.r_[I[:, 0], I[-1, 1:], I[-2::-1, -1], I[0, -2:0:-1]]; m = len(rim); i = np.arange(m); j = (i + 1) % m; b.add(np.vstack([V[rim], B_[rim]]), np.stack([i, i + m, j + m, j], 1), np.stack([UV[rim][i], UV[rim][i] + (t, t), UV[rim][j] + (t, t), UV[rim][j]], 1), np.vstack([K[rim], K[rim]]), mat); return b
def loft(b, rings, mat, seed=0, grime=.4, closed=True, caps=True, along=True, shade=None, moss=0., wet=0.):
    """Closed tube through rings of points (n, m, 3), counter-clockwise seen against the running direction."""
    P = np.asarray(rings, float); n, m = P.shape[:2]; V = P.reshape(-1, 3); T_ = TILE_M[mat]; r = np.random.default_rng(seed); o = r.random(2); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P.mean(1), axis=0), axis=1))]; q = np.r_[0, np.cumsum(np.linalg.norm(np.roll(P[n // 2], -1, 0) - P[n // 2], axis=1))]; i, j = [x.ravel() for x in np.meshgrid(np.arange(n - 1), np.arange(m), indexing="ij")]; j1 = (j + 1) % m
    F = np.stack([i * m + j, i * m + j1, (i + 1) * m + j1, (i + 1) * m + j], 1); U = np.stack([np.c_[s[i], q[j]], np.c_[s[i], q[j + 1]], np.c_[s[i + 1], q[j + 1]], np.c_[s[i + 1], q[j]]], 1); U = U if along else U[..., ::-1]; K = np.stack([np.full(n * m, wet), np.full(n * m, moss), np.clip(grime * (.55 + .8 * noise3(V * 6 + seed % 37, 4)), 0, 1), np.full(n * m, r.random() if shade is None else shade)], 1); b.add(V, F, U / T_ + o, K, mat)
    if caps:
        for e, rev in ((0, True), (n - 1, False)): c = np.vstack([P[e], P[e].mean(0)]); k = np.arange(m); f = np.stack([k, (k + 1) % m, np.full(m, m)], 1); f = f[:, ::-1] if rev else f; d = c - c[-1]; A = basis(np.cross(d[0], d[m // 4])); uv = np.stack([d @ A[:, 0], d @ A[:, 1]], 1) / T_ + o; b.add(c, f, uv[f], np.vstack([K[e * m:(e + 1) * m], K[e * m]]), mat)
    return b
def loft_out(b, rings, *a, **k):
    """loft() for rings of either sense: turned so that the surface faces outwards."""
    P = np.asarray(rings, float); c = P[0].mean(0); A = np.cross(P[0] - c, np.roll(P[0], -1, 0) - c).sum(0); return loft(b, P if A @ (P[1:3].mean((0, 1)) - c) > 0 else P[:, ::-1], *a, **k)
def boss(b, prof, *a, **k): return lathe(b, prof[::-1], *a, **k)      # low round knob, profile given from the top of the middle outwards
def hook(b, p, d, seed, r=.0045, s=.05): d = np.asarray(d, float); z = np.array([0, 0, 1.]); p = np.asarray(p, float); tube(b, [p, p - z * s * .5, p - z * s * .95 + d * s * .15, p - z * s * 1.05 + d * s * .42, p - z * s * .80 + d * s * .62], r, IRON, 6, seed, grime=.7)
def pot(b, p, h, r, mat, seed, kind="jar", n=16, **k):
    """Thrown vessel on its foot at p. Kinds: jar, bottle, bowl, crock, lidded, vase, urn."""
    S = dict(jar=[(.0, .0), (.55, 0), (.60, .02), (.86, .22), (1., .48), (.94, .72), (.62, .90), (.58, .95), (.66, 1.), (.58, 1.), (.50, .95), (.52, .86), (0, .80)], bottle=[(0, 0), (.70, 0), (.78, .02), (1., .18), (1., .46), (.72, .66), (.32, .78), (.27, .92), (.36, .97), (.36, 1.), (.24, 1.), (.20, .94), (0, .93)], bowl=[(0, 0), (.38, 0), (.40, .08), (.62, .22), (.88, .60), (1., .97), (.98, 1.), (.92, .98), (.78, .60), (.50, .26), (0, .18)], crock=[(0, 0), (.86, 0), (.90, .02), (1., .30), (1., .80), (.90, .90), (.94, .95), (.94, 1.), (.84, 1.), (.82, .92), (0, .88)], lidded=[(0, 0), (.70, 0), (.75, .02), (.96, .20), (1., .55), (.90, .74), (.72, .79), (.80, .81), (.80, .85), (.60, .90), (.24, .93), (.15, .95), (.20, .985), (.12, 1.), (0, 1.)], vase=[(0, 0), (.50, 0), (.52, .02), (.70, .16), (1., .42), (.92, .58), (.52, .74), (.40, .84), (.44, .93), (.62, 1.), (.54, 1.), (.36, .93), (.32, .84), (0, .80)], urn=[(0, 0), (.44, 0), (.46, .015), (.44, .05), (.72, .20), (1., .52), (.96, .74), (.70, .88), (.66, .92), (.80, .98), (.80, 1.), (.66, 1.), (.58, .93), (0, .88)])[kind]
    return lathe(b, [(q * r, z * h) for q, z in S], p, n=n, mat=mat, seed=seed, grime=k.pop("grime", .35), **k)
def settle(b, P, n, up=.03, sink=.0008):
    """Moves points along n onto the surface that is really there: worn boards lie a few millimetres lower than their drawn face."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    V, Fc, *_ = b.arrays(); T = [tuple(int(q) for q in f if q >= 0) for f in Fc]; tree = BVHTree.FromPolygons([tuple(v) for v in V], T); n = unit(np.asarray(n, float)); out = []
    for p in P: h = tree.ray_cast(Vector(np.asarray(p, float) + n * up), Vector(-n), up + .05)[0]; out.append(np.asarray(p, float) if h is None else np.array(h[:]) - n * sink)
    return out
def mv(f, u=0., v=0., w=0.): O, R = f; return (O + R @ np.array([u, v, w], float), R)
def peg(b, p, n, seed, r=.012): lathe(b, [(r, -.004), (r, .006), (r * .7, .012), (0, .013)], p, n, 7, TIMBER, seed, grime=.7)
FX = (np.zeros(3), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1))                  # side frame: u = +y, v = z, w = +x
def sf(x): return mv(FX, w=x)

# ---------------------------------------------------------------- riveted green iron
X3 = np.eye(3); X3.setflags(write=False)                                      # no rotation
def lobox(b, S, P, Rs, mat, seed, jit=.002, grime=.5, wet=0., moss=0.):
    """Many simple 12-triangle boards at once (roof shakes, slats). U runs along local X."""
    S, P = np.atleast_2d(np.asarray(S, float)), np.atleast_2d(np.asarray(P, float)); n = len(P); S = np.broadcast_to(S, (n, 3)); Rs = np.broadcast_to(np.asarray(Rs, float), (n, 3, 3)); assert np.allclose(Rs @ Rs.transpose(0, 2, 1), np.eye(3), atol=1e-6) and (np.linalg.det(Rs) > 0).all(), "lobox needs proper rotations"; rg = np.random.default_rng(seed); c = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)])
    L = c[None] * S[:, None] + rg.uniform(-jit, jit, (n, 8, 3)); V = (np.einsum("nij,nkj->nki", Rs, L) + P[:, None]).reshape(-1, 3); f = np.array([(1, 5, 7, 3), (0, 2, 6, 4), (0, 4, 5, 1), (2, 3, 7, 6), (4, 6, 7, 5), (0, 1, 3, 2)]); ax = [(0, 1), (0, 1), (0, 2), (0, 2), (1, 2), (1, 2)]; o = rg.random((n, 1, 1, 2)) * 5
    F = (f[None] + np.arange(n)[:, None, None] * 8).reshape(-1, 4); U = np.stack([L[:, q][..., list(a)] for q, a in zip(f, ax)], 1) / TILE_M[mat] + o; C = np.zeros((n * 8, 4)); C[:, 0], C[:, 1], C[:, 2] = wet, moss, np.clip(grime * rg.uniform(.5, 1.4, n * 8), 0, 1); C[:, 3] = np.repeat(rg.random(n), 8); return b.add(V, F, U.reshape(-1, 4, 2), C, mat)
def nails(b, P, N=(0, 0, 1), r=.0075, seed=0, mat=IRON):
    """Hand-forged nail heads: six-sided flat domes, 18 triangles each."""
    P = np.atleast_2d(np.asarray(P, float)); n = len(P); N = np.broadcast_to(np.asarray(N, float), (n, 3)); rg = np.random.default_rng(seed); R = r * rg.uniform(.8, 1.2, n); a = np.arange(6) * np.pi / 3; ref = np.where(np.abs(N[:, 2:]) > .9, [[1., 0, 0]], [[0, 0, 1.]]); A = np.cross(ref, N); A /= np.linalg.norm(A, axis=1)[:, None]; B = np.cross(N, A)
    ring = lambda k, h: P[:, None] + (A[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None]) * (R * k)[:, None, None] + N[:, None] * (R * h)[:, None, None]; V = np.concatenate([ring(1.05, -.4), ring(.86, .28), (P + N * (R * .46)[:, None])[:, None]], 1).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(6), indexing="ij")]; k = (j + 1) % 6; o = i * 13
    F = np.vstack([np.stack([o + j, o + k, o + 6 + k, o + 6 + j], 1), np.stack([o + 6 + j, o + 6 + k, o + 12, 0 * o - 1], 1)]); q = np.where(F < 0, F[:, :1], F); U = np.stack([(V[q] * A[q // 13]).sum(-1), (V[q] * B[q // 13]).sum(-1)], -1) * 2 + rg.random((n, 2))[q[:, :1] // 13]; C = np.zeros((len(V), 4)); C[:, 2] = .8; C[:, 3] = np.repeat(rg.random(n), 13); return b.add(V, F, U, C, mat)
V3 = lambda *a: np.array(a, float)
def rivets(b, P, N, r=.012, seed=0, mat=GIRON): return nails(b, P, N, r, seed, mat)
def ibar(b, P, side, h, w, seed=0, tw=.012, tf=.016, mat=GIRON, pitch=.0, r=.011, offs=(-.32, .32), heads=(1,)):
    """Riveted I-section along a curve. P = centre line, side = constant direction across the web, h = depth in the plane of the curve, w = flange width."""
    P = np.asarray(P, float); side = unit(side); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; up = np.cross(side, t); hh = np.broadcast_to(np.asarray(h, float), (len(P),))[:, None]
    sweep(b, P, tw, hh[:, 0] - tf, side, mat, seed, .45)
    for s in (-1, 1): sweep(b, P + up * s * (hh / 2 - tf / 2), w, tf, side, mat, seed + s + 2, .45, bevel=tf * .3)
    if pitch:
        s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.arange(pitch / 2, s_[-1], pitch); f = lambda A: np.stack([np.interp(q, s_, A[:, k]) for k in range(3)], 1); C, U_, H = f(P), f(up), np.interp(q, s_, hh[:, 0])[:, None]; U_ /= np.linalg.norm(U_, axis=1)[:, None]
        for e in heads: rivets(b, np.vstack([C + U_ * e * H / 2 + side * o * w for o in offs]), np.vstack([U_ * e] * len(offs)), r, seed)
    return b
def cast_column(b, c, h, seed, r=.065, base=.42, mat=GIRON, cap=.16):
    """Cast-iron column: square plinth, turned base, slender shaft with a slight taper, ring collar and flared capital. h = height to the top of the capital."""
    x, y, z = c; lobox(b, (r * 3.7, r * 3.7, .05), (x, y, z + .025), X3, mat, seed, .0004, .7)
    pr = [(r * 1.72, .05), (r * 1.72, .10), (r * 1.52, .125), (r * 1.52, base * .72), (r * 1.66, base * .76), (r * 1.66, base * .82), (r * 1.22, base * .90), (r * 1.30, base), (r * 1.02, base + .03), (r, base + .10), (r * .86, h - .46), (r * 1.18, h - .445), (r * 1.18, h - .405), (r * .88, h - .39), (r * .88, h - .22), (r * 1.10, h - .20), (r * 1.10, h - .175), (r * 1.6, h - .06), (r * 1.6, h - .045)]
    lathe(b, [(0, .05)] + pr + [(0, h - .045)], (x, y, z), n=18, mat=mat, seed=seed, grime=.5); lobox(b, (r * 3.6, r * 3.6, .045), (x, y, z + h - .0225), X3, mat, seed + 1, .0004, .5)
    for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1)): bolt(b, (x + s * r * 1.60, y + t * r * 1.60, z + .05), (0, 0, 1), .008, seed, mat)
def spandrel(b, p, d, R, seed, w=.045, mat=GIRON, drop=None):
    """Arched bracket in the corner between a post and a beam, with a ring in the angle. p = inner corner, d = horizontal direction away from the post, R = reach, drop = height."""
    d = unit(d); up = V3(0, 0, 1); side = np.cross(up, d); H = drop or R; a = np.linspace(0, math.pi / 2, 13); arc = lambda q: p + d * R * (1 - math.cos(q)) - up * H * (1 - math.sin(q))
    P = np.array([arc(q) for q in a]); sweep(b, P, w, .018, side, mat, seed, .5); sweep(b, P, .010, .046, side, mat, seed + 1, .5); m = min(R, H); c = p + (d - up) * .148 * m; ring(b, c, .137 * m, .0085, side, mat, seed, n=22, seg=6); u = unit(d - up); rod(b, c + u * .137 * m, arc(math.pi / 4), .0085, mat, seed, 6)
def hand_wheel(b, c, R, axis, seed, r=.014, n=5, mat=IRON, hub=.03):
    B = basis(axis); c = V3(*c); ring(b, c, R, r, axis, mat, seed, n=32, seg=8); lathe(b, [(0, -.03), (hub, -.03), (hub, .03), (0, .03)], c, axis, 12, mat, seed); [rod(b, c + (B[:, 0] * math.cos(a) + B[:, 1] * math.sin(a)) * hub * .8, c + (B[:, 0] * math.cos(a) + B[:, 1] * math.sin(a)) * R, r * .8, mat, seed, 8) for a in np.arange(n) * 2 * math.pi / n]

# ---------------------------------------------------------------- tongues behind open joints
def seal(b, step=.001, row=.030, gap=.0075):
    """Looks straight through a finished front, leaf or panel (along y) for joints up to `gap` wide between two flat boards or stones, and puts a thin tongue into the joint, inside the
    thickness that both neighbours share. Without it the sky would shine through as a bright line. Returns the number of tongues."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    V, Fc, _, _, M = b.arrays(); T, own = [], []
    for k, f in enumerate(Fc):
        T.append((int(f[0]), int(f[1]), int(f[2]))); own.append(k)
        if f[3] >= 0: T.append((int(f[0]), int(f[2]), int(f[3]))); own.append(k)
    tree = BVHTree.FromPolygons([tuple(v) for v in V], T); lo, hi = V.min(0), V.max(0); D = Vector((0, 1, 0)); y0 = lo[1] - .05; flat = {m for m in b.mats if m in (TIMBER, P_BLUE, P_RED, P_SAGE, P_CREAM, LIME, BASALT, GRIT, PLASTER) or "Plaster" in str(m) or "Paint" in str(m) or "Brick" in str(m) or "Tile" in str(m) or "Stone" in str(m) or "Glazed" in str(m)}
    def solid(p):                                          # stretches of material along y at (x, z), with the slot of the first face
        out, y, depth, start, mat = [], y0, 0, 0., None
        for _ in range(60):
            h = tree.ray_cast(Vector((p[0], y, p[1])), D, 20.)
            if h[0] is None: break
            if h[1][1] < 0:
                if depth == 0: start, mat, ny = h[0][1], b.mats[M[own[h[2]]]], -h[1][1]
                depth += 1
            elif depth:
                depth -= 1
                if depth == 0 and h[0][1] - start > .004 and mat in flat and ny > .4: out.append((start, h[0][1], mat))
            y = h[0][1] + 2e-5
        return out
    n = 0
    for ax in (0, 1):                                      # 0: upright joints, rows along x; 1: level joints
        ia, ib = (0, 2) if ax == 0 else (2, 0); A = np.arange(lo[ia] - .01, hi[ia] + .01, step); open_, rows = [], np.arange(lo[ib] + .007, hi[ib], row)
        def close(c):
            nonlocal n
            if len(c["rows"]) < 2: return
            a0, a1, s0, s1 = c["a0"], c["a1"], c["s0"], c["s1"]; m = (s0 + s1) / 2; t = min(.006, (s1 - s0) * .6); inside = lambda r: all(any(p[0] < m - t / 2 and p[1] > m + t / 2 for p in solid((a, r) if ax == 0 else (r, a))) for a in (a0, a1))
            r0, r1 = (next((r + sg * row * e for e in (.75, .6, .45, .3, .15) if inside(r + sg * (row * e + .001))), r) for r, sg in ((c["rows"][0], -1), (c["rows"][-1], 1)))      # the ends stay inside both neighbours
            q = [(a0, r0), (a1, r0), (a1, r1), (a0, r1)] if ax == 0 else [(r0, a0), (r1, a0), (r1, a1), (r0, a1)]
            prism(b, q, (np.array([0, m - t / 2, 0]), FR[1]), t, c["mat"], key_seed(7, "tongue", n), math.pi / 2 if ax == 0 else 0., grime=.9); n += 1
        for r in rows:
            miss = np.array([tree.ray_cast(Vector((a, y0, r) if ax == 0 else (r, y0, a)), D, 20.)[0] is None for a in A], int); e = np.diff(np.r_[0, miss, 0]); found = []
            for i, j in zip(np.nonzero(e == 1)[0], np.nonzero(e == -1)[0]):
                if i == 0 or j == len(A) or (j - i) * step > gap: continue
                best = None
                for e0, e1 in ((.006, .006), (.014, .006), (.006, .014), (.014, .014), (.024, .008), (.008, .024), (.024, .024)):     # rounded stone edges: reach further into the neighbours
                    L, R = (solid((a, r) if ax == 0 else (r, a)) for a in (A[i] - e0, A[j - 1] + e1)); t = max(((min(p[1], q[1]) - max(p[0], q[0]), max(p[0], q[0]), min(p[1], q[1]), p[2]) for p in L for q in R), default=None, key=lambda t: t[0])
                    if t and t[0] > .0045: best = dict(a0=A[i] - e0, a1=A[j - 1] + e1, s0=t[1], s1=t[2], mat=t[3], c=(A[i] + A[j - 1]) / 2); break
                if best: found.append(best)
            keep = []
            for c in open_:
                k = next((f for f in found if abs(f["c"] - c["c"]) < .004 and min(f["s1"], c["s1"]) - max(f["s0"], c["s0"]) > .0045 and f["mat"] == c["mat"]), None)
                if k is not None: found.remove(k); c.update(c=k["c"], a0=min(c["a0"], k["a0"]), a1=max(c["a1"], k["a1"]), s0=max(c["s0"], k["s0"]), s1=min(c["s1"], k["s1"]), rows=c["rows"] + [r], last=r); keep.append(c)
                elif r - c["last"] < row * 2.5: keep.append(c)                    # a row or two may hit a rail or a nail
                else: close(c)
            open_ = keep + [dict(f, rows=[r], last=r) for f in found]
        [close(c) for c in open_]
    return n
def sealed(fn):
    def g(seed, **kw): d = fn(seed, **kw); d["tongues"] = seal(d["buf"]); return d
    g.__name__ = fn.__name__; return g

# ---------------------------------------------------------------- new joinery parts of this batch
LB = lambda t: (np.array([0, -.006 - t, 0.]), FR[1])       # frame of a leaf that opens INWARDS: hinge line 6 mm behind its room face, front face at w = 0
def back(f, t): return (f[0] - f[1][:, 2] * t, f[1] @ np.diag([-1., 1, -1]))                  # the other side of a leaf of thickness t; u runs the other way
def strip(b, f, A, B_, t, mat, seed=0, w=0., grime=.45, moss=0., shade=None):
    """Solid between an upper and a lower polyline (u, v) with the same number of points, left to right: curved rails, keel arches, fan bars."""
    A, B_ = np.asarray(A, float), np.asarray(B_, float); n = len(A); O, R = f; r = np.random.default_rng(seed); o = r.random(2); T_ = TILE_M[mat]; V = np.vstack([np.c_[X, np.full(n, z)] for z in (w, w - t) for X in (A, B_)]); i = np.arange(n - 1); a0, b0, a1, b1 = i, i + n, i + 2 * n, i + 3 * n
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff((A + B_) / 2, axis=0), axis=1))]; h = np.linalg.norm(A - B_, axis=1); uv = np.stack([np.tile(s, 4), np.r_[h, 0 * h, h + t, 0 * h - t]], 1) / T_ + o; F = np.vstack([np.stack(q, 1) for q in ((b0, b0 + 1, a0 + 1, a0), (a1, a1 + 1, b1 + 1, b1), (a0, a0 + 1, a1 + 1, a1), (b1, b1 + 1, b0 + 1, b0))])
    E = np.array([[0, 2 * n, 3 * n, n], [2 * n - 1, 4 * n - 1, 3 * n - 1, n - 1]]); q = np.array([[(0, h[k]), (t, h[k]), (t, 0), (0, 0)] for k in (0, -1)]); q[1] = q[1][[3, 2, 1, 0]]; b.add(V @ R.T + O, np.vstack([F, E]), np.concatenate([uv[F], q / T_ + o]), [0, moss, grime * r.uniform(.7, 1.2), r.random() if shade is None else shade], mat); return b
def mitre(P, d):
    """Moves every edge of a convex outline inwards by d (outwards when negative); the number and order of the points stay."""
    P = ccw(P); e = np.roll(P, -1, 0) - P; e /= np.linalg.norm(e, axis=1)[:, None]; n = np.stack([-e[:, 1], e[:, 0]], 1); n0 = np.roll(n, 1, 0); m = n + n0; return P + m * (d / (1 + (n * n0).sum(1)))[:, None]
def tidy(P, e):
    """Drops points of a convex outline until no edge is shorter than e; of two close points the flatter one goes. Short edges would cross over when the outline is moved inwards."""
    P = [np.asarray(q, float) for q in ccw(P)]
    while len(P) > 3:
        n = len(P); L_ = [np.linalg.norm(P[(k + 1) % n] - P[k]) for k in range(n)]; k = int(np.argmin(L_))
        if L_[k] >= e: break
        turn = lambda i: 1 - unit(P[i] - P[i - 1] + 1e-12) @ unit(P[(i + 1) % n] - P[i] + 1e-12); j = (k + 1) % n; P.pop(k if turn(k) < turn(j) else j)
    return np.array(P)
def bead(b, f, poly, w, mat, seed=0, s=.009):
    """Putty or bead all round a convex light, painted like the frame."""
    P = ccw(poly); Q = mitre(P, s); O, R = f; n = len(P); z = np.full(n, 1.); V = np.vstack([np.c_[P, z * (w - .0015)], np.c_[P, z * (w + s * .9)], np.c_[Q, z * (w - .0015)]]); i = np.arange(n); j = (i + 1) % n; L_ = np.r_[0, np.cumsum(np.linalg.norm(np.roll(P, -1, 0) - P, axis=1))]
    F = np.vstack([np.stack([i + n, j + n, j + 2 * n, i + 2 * n], 1), np.stack([i, j, j + n, i + n], 1), np.stack([i + 2 * n, j + 2 * n, j, i], 1)]); u = np.stack([np.c_[L_[i], 0 * i + s], np.c_[L_[i + 1], 0 * i + s], np.c_[L_[i + 1], 0. * i], np.c_[L_[i], 0. * i]], 1); b.add(V @ R.T + O, F, np.concatenate([u] * 3) / TILE_M[mat] + (seed % 97) * .13, [0, 0, .7, .45], mat)
def light(b, f, poly, w, mat, seed=0, glass=GLASS, s=.009, lap=.005, t=.004):
    """One pane with its putty; the outline is the clear opening, the glass reaches 5 mm under the frame."""
    P = tidy(poly, s * 1.6); prism(b, mitre(P, -lap), (f[0] + f[1][:, 2] * w, f[1]), t, glass, seed, grime=.1); bead(b, f, P, w, mat, seed, s)
def under(top, a, c, n=13): u = (a + c) / 2 - (c - a) / 2 * np.cos(np.linspace(0, math.pi, n)); return np.c_[u, [top(q) for q in u]]
def above(top, a, c, d):
    """The part of a..c in which an arch stands higher than the bar at d; the rest of the field is behind the spandrel."""
    u = np.linspace(a, c, 400); k = np.array([top(q) for q in u]) > d + .004; return (float(u[k][0]), float(u[k][-1])) if k.any() else (a, c)
def lites(b, f, U, V, w, t, mat, seed, bar=.020, top=None, glass=GLASS, cross=True):
    """Glazing bars and panes between finished stiles and rails. U, V = edges of the clear field and bar centres; top(u) = curved upper edge instead of V[-1]."""
    h = bar / 2; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); pw = w - t * .55; n, m = len(U) - 1, len(V) - 1
    for k, u in enumerate(U[1:-1]): T(b, u - h, u + h, V[0] - .004, (top(u) + .012) if top else V[-1] + .004, w - t + .006, w - .006, mat, s("v", k), "v", f, step=9., r=.004)
    for j, v in enumerate(V[1:-1]):
        for i in range(n): a, c = U[i] + (h if i else -.004), U[i + 1] - (h if i < n - 1 else -.004); T(b, a, c, v - h, v + h, w - t + .0085, w - .0085, mat, s("h", i, j), "u", f, step=9., r=.004)
    for i in range(n):
        for j in range(m):
            a, c, d = U[i] + (h if i else 0), U[i + 1] - (h if i < n - 1 else 0), V[j] + (h if j else 0); e = V[j + 1] - (h if j < m - 1 else 0); arch = top and j == m - 1; a, c = above(top, a, c, d) if arch else (a, c); P = [(a, d), (c, d)] + ([tuple(p) for p in under(top, a, c)[::-1]] if arch else [(c, e), (a, e)]); light(b, f, P, pw + r.uniform(-.0006, .0006), mat, s("g", i, j), glass)
def arc_fn(a, zs, rise, m=0.): P = arch_pts(a, zs, rise, m, 81); return lambda u: float(np.interp(u, P[:, 0], P[:, 1]))
def core_sheet(b, f, u0, u1, v0, v1, w, mat, t=.005, top=None):
    """Hidden sheet in the middle of a run of boards: no light through the joints."""
    prism(b, ccw([(u0, v0), (u1, v0)] + ([tuple(p) for p in under(top, u0, u1)[::-1] - (0, .004)] if top else [(u1, v1), (u0, v1)])), (f[0] + f[1][:, 2] * w, f[1]), t, mat, 3, math.pi / 2, grime=1.)
def rose(b, f, u, v, w, r=.026, mat=BRASS, seed=0): boss(b, [(0, .006), (r * .8, .0055), (r, .002), (r, -.001)], P3(f, u, v, w), f[1][:, 2], 14, mat, seed)
def lever(b, f, u, v, w, sg, seed=0, mat=BRASS, L_=.105):
    """Lever handle on a long plate; sg = side the lever points to."""
    flat(b, f, rect(u - .021, u + .021, v - .115, v + .060), w + .003, .004, mat, seed); boss(b, [(0, .006), (.015, .005), (.017, 0)], P3(f, u, v, w + .003), f[1][:, 2], 12, mat, seed); rod(b, P3(f, u, v, w + .002), P3(f, u, v, w + .046), .008, mat, seed, 8); sweep(b, [P3(f, u - sg * .012, v, w + .046), P3(f, u + sg * L_ * .45, v + .003, w + .049), P3(f, u + sg * L_ * .8, v, w + .048), P3(f, u + sg * L_, v - .008, w + .044)], .011, np.array([.017, .014, .013, .010]), f[1][:, 2], mat, seed, .4, bevel=.3); boss(b, [(0, .002), (.0055, .0018), (.0065, 0)], P3(f, u, v - .072, w + .003), f[1][:, 2], 10, GRIT, seed); [nail(b, P3(f, u, v + q, w + .003), f[1][:, 2], .0035, 3) for q in (-.105, .050)]
def drop_ring(b, f, u, v, w, seed=0, mat=BRASS, R_=.046):
    boss(b, [(0, .020), (.010, .018), (.014, .011), (.030, .006), (.036, 0)], P3(f, u, v, w), f[1][:, 2], 14, mat, seed); ring(b, P3(f, u, v - R_ + .006, w + .016), R_, .0065, f[1] @ np.array([0, .24, .97]), mat, seed, 20, 6)
def plate(b, f, u0, u1, v0, v1, w, t, seed, mat=GIRON, rv=None, r=.010, edge=.026, both=False):
    """Flat iron with a row of rivets along its longer middle line (rv = spacing) on the front, on request on both sides."""
    bx(b, f, u0, u1, v0, v1, w - t, w, mat, seed, "u" if u1 - u0 > v1 - v0 else "v", r=min(.0025, t * .3), grime=.5)
    if rv:
        L_ = max(u1 - u0, v1 - v0); q = np.linspace(edge, L_ - edge, max(2, int(round((L_ - 2 * edge) / rv)) + 1)); hz = u1 - u0 > v1 - v0; P = np.array([P3(f, u0 + a, (v0 + v1) / 2, w) if hz else P3(f, (u0 + u1) / 2, v0 + a, w) for a in q]); rivets(b, P, f[1][:, 2], r, seed, mat)
        if both: rivets(b, P - f[1][:, 2] * t, -f[1][:, 2], r, seed, mat)
def jambs(b, f, a, H, fw, dep, mat, seed, rise=0., head=None, fix=(), z0=0., step=.35):
    """Two jambs and a flat or segmental head; outer half width a, head height H (crown)."""
    zs = H - rise; hw = head or fw
    for s in (-1, 1): tb(b, f, *sorted((s * a, s * (a - fw))), z0, zs, -dep, 0, mat, key_seed(seed, "j", s), "v", checks=int(mat == TIMBER), step=step, r=.007, wear=.003, fix=fix, grime=.5)
    if rise: arch_ring(b, f, -a, a, zs, rise, hw, -dep, 0., mat, key_seed(seed, "ar"), 22, slim=.012)
    else: tb(b, f, -a + fw - .006, a - fw + .006, H - hw, H, -dep + .0015, -.0015, mat, key_seed(seed, "h"), checks=int(mat == TIMBER), step=step, r=.007, grime=.45)
def rebate(b, f, a, H, w0, w1, mat, seed, rise=0., d=.014, z0=.0, top=True):
    """Stop strips on the inner faces of a frame: clear half width a, clear head height H."""
    zs = H - rise; [bx(b, f, *sorted((s * (a + .006), s * (a - d))), z0, zs - (0 if rise or not top else d), w0, w1, mat, key_seed(seed, "rs", s), "v", r=.002, grime=.55) for s in (-1, 1)]
    if top and not rise: bx(b, f, -a - .004, a + .004, H - d, H + .006, w0 + .0007, w1 - .0007, mat, key_seed(seed, "rt"), r=.002, grime=.55)
    if rise: arch_ring(b, f, -a - .004, a + .004, zs, rise + .004, d + .004, w0, w1, mat, key_seed(seed, "ra"), 22)
def stone_sill(b, w, seed, y0=.0, y1=.30, z=-.002, t=.10, wet=.1): hew(b, (w, y1 - y0, t), (0, (y0 + y1) / 2, z - t / 2), I3, LIME, seed, r=.012, chips=.010, amp=.003, wet=wet, moss=.08)
DPIV = "middle of the opening on the outer wall face, floor level"
def door_hulls(ctx, a, ai, y0, y1, H, hh):
    ctx.hbox(-a, -ai, y0, y1, 0, H); ctx.hbox(ai, a, y0, y1, 0, H); ctx.hbox(-ai, ai, y0, y1, H - hh, H)

def off_arc(w, h, rise, m):
    """Segment arch over an opening w x h, moved inwards by m: half width, crown height, rise of the parallel arch."""
    R = (w * w / 4 + rise * rise) / (2 * rise); a, cz = w / 2 - m, h - R; return a, h - m, h - m - (cz + math.sqrt((R - m) ** 2 - a * a))
def relief_leaf(b, f, u, v, ang, L_, wd, h, mat, seed=0, w=0., fat=.42):
    """Carved leaf: lens outline with a raised middle rib, tip in the direction ang."""
    t = np.linspace(0, 1, 6); k = np.sin(np.pi * t ** (.5 / fat if fat < .5 else 1)) * wd / 2; ca, sa = math.cos(ang), math.sin(ang); pt = lambda x, y, z: (u + x * ca - y * sa, v + x * sa + y * ca, w + z); L0 = [pt(L_ * q, -e, -.002) for q, e in zip(t[1:-1], k[1:-1])]; R0 = [pt(L_ * q, e, -.002) for q, e in zip(t[1:-1], k[1:-1])]; C0 = [pt(L_ * q, 0, h * math.sin(math.pi * q) ** .6) for q in t[1:-1]]; V = np.array([pt(0, 0, -.002), pt(L_, 0, -.002)] + L0 + R0 + C0); m = 4; l, r, c = 2, 2 + m, 2 + 2 * m
    F = [(0, l, c, -1), (0, c, r, -1), (1, c + m - 1, l + m - 1, -1), (1, r + m - 1, c + m - 1, -1)] + [q for i in range(m - 1) for q in ((l + i, l + i + 1, c + i + 1, c + i), (c + i, c + i + 1, r + i + 1, r + i), (r + i, r + i + 1, l + i + 1, l + i))] + [(0, r, l, -1), (1, l + m - 1, r + m - 1, -1)]; F = np.array(F); uv = V[:, :2] / TILE_M[mat]; b.add(V @ f[1].T + f[0], F, uv[F], [0, 0, .45, np.random.default_rng(seed).random()], mat)
