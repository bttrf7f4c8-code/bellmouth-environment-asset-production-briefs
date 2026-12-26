"""Shared parts of the Bellmouth shopfronts: 4 m bay shell, shop glazing, door leaves, fascia, cloth, pots.
A shop bay is 4.00 m wide and 3.00 m high (one storey), outer wall face y = 0, street side -Y, floor z = 0, street z = -0.15, wall base down to z = -0.30.
The strips x < 0.24 and x > 3.76 stay free of projecting parts, so that the pilaster ORRA-0076 can cover the joint between two shops."""
from orra_joinery import *
from orra_shop_materials import *

L4, HS, ZS, ZB = 4., 3., -.15, -.30                        # bay width, storey height, street level, lower edge of the wall base
LF = (np.array([0, .006, 0.]), FR[1])                      # frame of a hinged leaf: hinge line 6 mm in front of its street face
BAYPIV = "start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower"
def gl(b, fr, poly, w, seed=0, t=.004): O, R = fr; return prism(b, ccw(poly), (O + R[:, 2] * w, R), t, PANE, seed, grime=.1)      # clear pane
W = lambda x, z, w=0.: np.array([x, -w, z], float)         # point given by position along the wall, height and distance in front of it
SEE = "Nanite off, 2 automatic LODs: see-through glass (UNREAL_IMPORT.md, 4c)"

def quad(b, p, mat, uv=None, c=(0, 0, .5, .5)): p = np.asarray(p, float); u = p[1] - p[0]; u = u / np.linalg.norm(u); n = np.cross(p[1] - p[0], p[3] - p[0]); v = np.cross(n / np.linalg.norm(n), u); b.add(p, [[0, 1, 2, 3]], np.stack([(p - p[0]) @ u, (p - p[0]) @ v], 1)[None] / TILE_M[mat], list(c), mat)
def shell(ctx, style, ops, mat=None, base=.36, gaps=(), seal=GRIT, basemat=LIME, moss=.18):
    """Wall of one shop bay with closed ends, a levelled head and a stone base."""
    b = ctx.b; t = STYLES[style][1]; wall(ctx, FR, L4, ZB, HS, style, ops, mat=mat, z_ground=ZS); y = .032 if style == "frame" else .0015; e = .0015
    quad(b, [(e, t, ZB), (e, y, ZB), (e, y, HS), (e, t, HS)], seal); quad(b, [(L4 - e, y, ZB), (L4 - e, t, ZB), (L4 - e, t, HS), (L4 - e, y, HS)], seal); quad(b, [(0, y, HS - e), (L4, y, HS - e), (L4, t, HS - e), (0, t, HS - e)], seal); quad(b, [(0, t, ZB + e), (L4, t, ZB + e), (L4, y, ZB + e), (0, y, ZB + e)], seal)
    if base: plinth(ctx, FR, L4, base, ZB, gaps=list(gaps), ends=(-.002, -.002), mat=basemat, moss=moss)
def kerb(ctx, x0, x1, seed, w=.06, depth=.30, z=0., n=None, drop=ZB, moss=.12):
    """Stone threshold under a shop opening, worn in the middle of every stone."""
    r = np.random.default_rng(seed); xs = x0 + np.r_[0, np.cumsum(split_len(x1 - x0, .75, 1.25, r) if n is None else np.full(n, (x1 - x0) / n))]
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): bx(ctx.b, FR, a + .003, c - .003, drop, z + r.uniform(-.0015, .0015), -depth, w + r.uniform(-.004, .004), LIME, key_seed(seed, k), hewn=True, r=.016, amp=.004, chips=.010, moss=moss, wet=.12, grime=.55)
def T(b, u0, u1, v0, v1, w0, w1, mat, seed, grain="u", f=FR, **k): k.setdefault("checks", 0 if mat != TIMBER else 1); k.setdefault("r", .005); k.setdefault("step", .45); return tb(b, f, u0, u1, v0, v1, w0, w1, mat, seed, grain, **k)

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

def stall(b, f, u0, u1, v0, v1, mat, seed, n=1, w=0., st=.07, t=.045):
    """Panelled stall riser under a shop window: rails, stiles, raised panels with a bead, closed at the back."""
    T(b, u0, u1, v0, v0 + st * 1.2, w - t, w, mat, key_seed(seed, "a"), "u", f); T(b, u0, u1, v1 - st, v1, w - t, w, mat, key_seed(seed, "b"), "u", f); U = np.linspace(u0, u1, n + 1)
    for k, u in enumerate(U): a, c = max(u0, u - st / 2) if k else u0, min(u1, u + st / 2) if k < n else u1; a, c = (u0, u0 + st) if k == 0 else (u1 - st, u1) if k == n else (a, c); T(b, a, c, v0 + st * 1.2, v1 - st, w - t + .002, w - .002, mat, key_seed(seed, "s", k), "v", f)
    for k in range(n): a, c = (U[k] + (st if k == 0 else st / 2)), (U[k + 1] - (st if k == n - 1 else st / 2)); panel(b, f, a - .004, c + .004, v0 + st * 1.2 - .004, v1 - st + .004, w - .020, mat, key_seed(seed, "p", k), bev=min(.045, (c - a) * .2), rise=.010, depth=.018); mould(b, f, a, c, v0 + st * 1.2, v1 - st, w - .012, mat, key_seed(seed, "m", k), .013)

def leaf_uv(sg): return lambda a, c: sorted((sg * a, sg * c))
def knuckles(b, zs, seed, h=.05, r=.0085, sg=0, y=.006):
    """Butt hinge barrels on the hinge line x = y = 0, with their flaps on the leaf face at y when sg is given."""
    if sg: [bx(b, FL, *sorted((-sg * .003, sg * .024)), y - .0018, y + .002, z + .002, z + h - .002, IRON, seed + 9, "w", r=.0006, grime=.7) for z in zs]
    for k, z in enumerate(zs): lathe(b, [(0, 0), (r * .7, 0), (r, .003), (r, h - .003), (r, h), (r * .7, h + .001), (0, h + .001)], (0, 0, z), n=8, mat=IRON, seed=seed + k, grime=.7)
def knob(b, f, u, v, w, seed, mat=BRASS, r=.026): O, R = f; lathe(b, [(r * 1.25, 0), (r * 1.25, .004), (r * .55, .009), (r * .42, .022), (r * .8, .032), (r, .044), (r * .86, .056), (r * .4, .063), (0, .064)], P3(f, u, v, w), R[:, 2], 12, mat, seed, grime=.45)
def shop_leaf(ctx, WD, H, mat, seed, sg=1, z0=.008, lock=(.92, 1.06), cols=2, rows=(1 / 3, 2 / 3), low="panel", nlow=1, t=.042, st=.095, top=.10, bot=.20, lockmat=BRASS):
    """Half-glazed shop door. Hinge line x = 0, y = 0; street face at y = 0.006; low = 'panel', 'plank' or 'cross' below the lock rail."""
    b = ctx.b; f = LF; u = leaf_uv(sg); e = .004
    for k, (a, c) in enumerate(((e, e + st), (WD - st, WD))): T(b, *u(a, c), z0, H, -t, 0, mat, key_seed(seed, "s", k), "v", f, wear=.003)
    for k, (a, c) in enumerate(((z0, z0 + bot), lock, (H - top, H))): T(b, *u(e + st, WD - st), a, c, -t + .002, -.002, mat, key_seed(seed, "r", k), "u", f)
    a0, a1 = u(e + st, WD - st); v0, v1 = z0 + bot, lock[0]
    if low == "panel":
        X = np.linspace(a0, a1, nlow + 1); [T(b, x - .035, x + .035, v0, v1, -t + .002, -.002, mat, key_seed(seed, "m", x), "v", f) for x in X[1:-1]]
        for k in range(nlow): p, q = X[k] + (.035 if k else 0), X[k + 1] - (.035 if k < nlow - 1 else 0); [(panel(b, g_, *sorted((s * (p - .004), s * (q + .004))), v0 - .004, v1 + .004, -.014, mat, key_seed(seed, "p", k, s), bev=.04, rise=.008, depth=.005), mould(b, g_, *sorted((s * p, s * q)), v0, v1, -.009, mat, key_seed(seed, "n", k, s), .011)) for s, g_ in ((1, f), (-1, (f[0] - f[1][:, 2] * t, f[1] @ np.diag([-1., 1, -1]))))]
    else:
        cut_planks(b, f, a0 - .003, a1 + .003, v0 - .004, lambda q: v1 + .004, -t + .010, -.012, key_seed(seed, "p"), .09, .14, mat=mat, checks=0)
        if low == "cross": [ts(b, P3(f, p, v0 + .03, -.0075 + d), P3(f, q, v1 - .03, -.0075 + d), .060, .010, mat, key_seed(seed, "x", p), up=f[1][:, 2], checks=0, r=.003, step=.5) for p, q, d in ((a0 + .025, a1 - .025, 0), (a1 - .025, a0 + .025, .0025))]
    glazed_fill(b, b, f, a0, a1, lock[1], H - top, mat, key_seed(seed, "gl"), cols, rows, t)
    knuckles(b, (z0 + .16, H * .52, H - .22), 3, sg=sg); x = sg * (WD - st / 2); knob(b, f, x, (lock[0] + lock[1]) / 2, 0, 5, lockmat); knob(b, (f[0] - f[1][:, 2] * t, f[1] @ np.diag([-1., 1, -1])), -x, (lock[0] + lock[1]) / 2, 0, 6, lockmat); flat(b, f, [(x - .016, lock[0] - .10), (x + .016, lock[0] - .10), (x + .016, lock[0] - .03), (x - .016, lock[0] - .03)], .0035, .0035, lockmat, 7)
    ctx.hbox(*u(0, WD), .006, .048, z0, H)
def glazed_fill(b, g, f, u0, u1, v0, v1, mat, seed, cols, rows, t, bar=.020):
    """Bars and panes between existing stiles and rails."""
    U = np.linspace(u0, u1, cols + 1); V = np.r_[v0, [v0 + (v1 - v0) * q for q in rows], v1]; h = bar / 2; r = np.random.default_rng(seed); pw = -t * .55
    for k, u in enumerate(U[1:-1]): T(b, u - h, u + h, v0, v1, -t + .007, -.006, mat, key_seed(seed, "bv", k), "v", f, step=9., r=.004)
    for j, v in enumerate(V[1:-1]): [T(b, a + (h if a > U[0] else 0), c - (h if c < U[-1] else 0), v - h, v + h, -t + .0092, -.0082, mat, key_seed(seed, "bh", j, a), "u", f, step=9., r=.004) for a, c in zip(U[:-1], U[1:])]
    n = len(V) - 1
    for i, (a, c) in enumerate(zip(U[:-1], U[1:])):
        for j, (d, e) in enumerate(zip(V[:-1], V[1:])): gl(g, f, rect(a + (h - .004 if i else -.005), c - (h - .004 if i < cols - 1 else -.005), d + (h - .004 if j else -.005), e - (h - .004 if j < n - 1 else -.005)), pw + r.uniform(-.0007, .0007), key_seed(seed, "g", i, j), .004); putty(b, f, a + (h if i else 0), c - (h if i < cols - 1 else 0), d + (h if j else 0), e - (h if j < n - 1 else 0), pw, seed, mat)

def console(b, x, z0, z1, dep, wd, mat, seed):
    """Scrolled bracket under a cornice, back on the wall."""
    T(b, x - wd / 2, x + wd / 2, z0, z1, 0, .030, mat, key_seed(seed, "p"), "v", r=.006); sweep(b, curve(W(x, z0 + .03, .024), W(x, z0 + (z1 - z0) * .55, dep * .25), W(x, z1 - .035, dep - .02), 9), wd * .72, np.linspace(.035, .070, 9), (1, 0, 0), mat, key_seed(seed, "c"), .5, bevel=.12); T(b, x - wd * .56, x + wd * .56, z1 - .040, z1, -.0, dep, mat, key_seed(seed, "t"), "w", r=.005); T(b, x - wd * .42, x + wd * .42, z0 - .045, z0 + .002, 0, .040, mat, key_seed(seed, "f"), "v", r=.010)
def cornice(b, x0, x1, z, dep, mat, seed, h=.075, lead=LEAD):
    """Small moulded cornice with a dressed metal flashing on top; back edge on the wall."""
    extr(b, [(x0, 0, z), (x1, 0, z)], [(0, 0), (dep * .45, 0), (dep * .50, h * .18), (dep * .66, h * .34), (dep * .86, h * .48), (dep, h * .52), (dep, h * .92), (0, h)], mat, seed, .45)
    if lead: prof = [(-.0, h + .055), (.006, h + .055), (.012, h + .016), (dep + .010, h * .92 + .006), (dep + .014, h * .62), (dep + .010, h * .62), (dep + .006, h * .92 + .002), (.004, h + .010), (0, h + .012)]; extr(b, [(x0 - .006, 0, z), (x1 + .006, 0, z)], prof, lead, seed + 1, .45, wet=.08)
def fascia(b, x0, x1, z0, z1, seed, mat, field=P_CREAM, w=0., dep=.13, cons=True, lead=LEAD):
    """Blank sign board between brackets, with bead, cornice and flashing. The field carries no lettering."""
    T(b, x0, x1, z0, z1, w, w + .022, mat, key_seed(seed, "bk"), r=.004); T(b, x0 + .055, x1 - .055, z0 + .045, z1 - .035, w + .010, w + .034, field, key_seed(seed, "f"), step=.6, r=.004, grime=.25, shade=.6); f = (FR[0] + FR[1][:, 2] * w, FR[1]); mould(b, f, x0 + .045, x1 - .045, z0 + .035, z1 - .025, .026, mat, key_seed(seed, "m"), .018)
    if cons: [console(b, x, z0 - .05, z1 + .002, dep * .92, .085, mat, key_seed(seed, "c", x)) for x in (x0 - .030, x1 + .030)]
    cornice(b, x0 - .085, x1 + .085, z1, dep, mat, key_seed(seed, "k") % 999, lead=lead)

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
def bolt_of_cloth(b, c, d, L_, r, mat, seed):
    """Rolled cloth lying along d with the turns showing at both ends and a loose edge."""
    d = unit(d); B = basis(d, (0, 0, 1)); rg = np.random.default_rng(seed); th = np.linspace(0, 2 * np.pi, 15)[:-1] + rg.uniform(0, 1); k = 1 + .025 * np.sin(2 * th + 1) + rg.normal(0, .008, 14); R_ = [np.asarray(c, float) + d * x + (np.cos(th)[:, None] * B[:, 0] + np.sin(th)[:, None] * B[:, 1]) * (r * k * (1 if abs(x) < L_ / 2 - .004 else .985))[:, None] for x in (-L_ / 2, -L_ / 2 + .006, -L_ / 6, L_ / 6, L_ / 2 - .006, L_ / 2)]; loft(b, R_, mat, seed, .35, along=False)
    for s in (-1, 1): lathe(b, [(r * .93, .0), (r * .86, .004), (r * .74, .0015), (r * .62, .004), (r * .50, .0015), (r * .38, .004), (r * .24, .001), (r * .16, .010), (0, .010)], np.asarray(c, float) + d * s * (L_ / 2 - .0005), d * s, 14, mat, seed + 1, grime=.5)
def pot(b, p, h, r, mat, seed, kind="jar", n=16, **k):
    """Thrown vessel on its foot at p. Kinds: jar, bottle, bowl, crock, lidded, vase, urn."""
    S = dict(jar=[(.0, .0), (.55, 0), (.60, .02), (.86, .22), (1., .48), (.94, .72), (.62, .90), (.58, .95), (.66, 1.), (.58, 1.), (.50, .95), (.52, .86), (0, .80)], bottle=[(0, 0), (.70, 0), (.78, .02), (1., .18), (1., .46), (.72, .66), (.32, .78), (.27, .92), (.36, .97), (.36, 1.), (.24, 1.), (.20, .94), (0, .93)], bowl=[(0, 0), (.38, 0), (.40, .08), (.62, .22), (.88, .60), (1., .97), (.98, 1.), (.92, .98), (.78, .60), (.50, .26), (0, .18)], crock=[(0, 0), (.86, 0), (.90, .02), (1., .30), (1., .80), (.90, .90), (.94, .95), (.94, 1.), (.84, 1.), (.82, .92), (0, .88)], lidded=[(0, 0), (.70, 0), (.75, .02), (.96, .20), (1., .55), (.90, .74), (.72, .79), (.80, .81), (.80, .85), (.60, .90), (.24, .93), (.15, .95), (.20, .985), (.12, 1.), (0, 1.)], vase=[(0, 0), (.50, 0), (.52, .02), (.70, .16), (1., .42), (.92, .58), (.52, .74), (.40, .84), (.44, .93), (.62, 1.), (.54, 1.), (.36, .93), (.32, .84), (0, .80)], urn=[(0, 0), (.44, 0), (.46, .015), (.44, .05), (.72, .20), (1., .52), (.96, .74), (.70, .88), (.66, .92), (.80, .98), (.80, 1.), (.66, 1.), (.58, .93), (0, .88)])[kind]
    return lathe(b, [(q * r, z * h) for q, z in S], p, n=n, mat=mat, seed=seed, grime=k.pop("grime", .35), **k)
def hook(b, p, d, seed, r=.0045, s=.05): d = np.asarray(d, float); z = np.array([0, 0, 1.]); p = np.asarray(p, float); tube(b, [p, p - z * s * .5, p - z * s * .95 + d * s * .15, p - z * s * 1.05 + d * s * .42, p - z * s * .80 + d * s * .62], r, IRON, 6, seed, grime=.7)
def glass_mesh(fn):
    """The panes of a shop front as their own mesh, at the same origin."""
    def run(seed): ctx, g, kw = fn(seed); ctx.b = g; ctx.hulls = []; kw = dict(kw); kw.pop("tiles", None); kw["module"] = None; kw["notes"] = "Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c)."; return done(ctx, **kw)
    return run
def front_mesh(fn):
    def run(seed): ctx, g, kw = fn(seed); return done(ctx, **kw)
    return run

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

def settle(b, P, n, up=.03, sink=.0008):
    """Moves points along n onto the surface that is really there: worn boards lie a few millimetres lower than their drawn face."""
    from mathutils import Vector
    from mathutils.bvhtree import BVHTree
    V, Fc, *_ = b.arrays(); T = [tuple(int(q) for q in f if q >= 0) for f in Fc]; tree = BVHTree.FromPolygons([tuple(v) for v in V], T); n = unit(np.asarray(n, float)); out = []
    for p in P: h = tree.ray_cast(Vector(np.asarray(p, float) + n * up), Vector(-n), up + .05)[0]; out.append(np.asarray(p, float) if h is None else np.array(h[:]) - n * sink)
    return out
