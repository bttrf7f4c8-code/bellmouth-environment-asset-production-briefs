"""Shared parts of the Bellmouth shop fronts, taken over from Batch_029 (lane and market fronts). The new shared parts of this batch are in kit_front.py.
A lane front is 3.00 m wide, a market front 7.00 m (= one V1 bay of 4.00 m plus one lane front). Both are one storey of 3.00 m, outer wall face y = 0, street side -Y, floor z = 0,
street z = -0.15, wall base and everything that stands on the street down to z = -0.30. The strips of 0.24 m at both ends stay free of projecting parts for the pilasters 0076, 0576 and 1076.
Joinery helpers as in Batch_022, bay shell, leaves, sign board and cloth helpers as in Batch_018 (written for any length here), fish and fruit as in Batch_013."""
from kit_openings import *
from orra_trade_materials import *

L2, L3, HS, ZS, ZB = 3., 7., 3., -.15, -.30                # lane front, market front, storey height, street level, lower edge of everything that stands on the street
BAYPIV = "start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower"
A, PBuf, Z3 = np.array, Buf, np.array([0, 0, 1.])
def vcol(V, seed, grime=.3): g = np.random.default_rng(seed); return np.stack([0 * V[:, 0], 0 * V[:, 0], np.clip(grime * (.5 + .8 * noise3(V * 5, seed % 89)), 0, 1), np.full(len(V), g.random())], 1)

# ---------------------------------------------------------------- bay shell, leaves, sign board, goods (Batch_018)
def shell(ctx, L, style, ops, mat=None, base=.36, gaps=(), seal=GRIT, basemat=LIME, moss=.18):
    """Wall of one shop bay of length L with closed ends, a levelled head and a stone base."""
    b = ctx.b; t = STYLES[style][1]; wall(ctx, FR, L, ZB, HS, style, ops, mat=mat, z_ground=ZS); y = .032 if style == "frame" else .0015; e = .0015
    quad(b, [(e, t, ZB), (e, y, ZB), (e, y, HS), (e, t, HS)], seal); quad(b, [(L - e, y, ZB), (L - e, t, ZB), (L - e, t, HS), (L - e, y, HS)], seal); quad(b, [(0, y, HS - e), (L, y, HS - e), (L, t, HS - e), (0, t, HS - e)], seal); quad(b, [(0, t, ZB + e), (L, t, ZB + e), (L, y, ZB + e), (0, y, ZB + e)], seal)
    if base: plinth(ctx, FR, L, base, ZB, gaps=list(gaps), ends=(-.002, -.002), mat=basemat, moss=moss)
def kerb(ctx, x0, x1, seed, w=.06, depth=.30, z=0., n=None, drop=ZB, moss=.12):
    """Stone threshold under a shop opening, worn in the middle of every stone."""
    r = np.random.default_rng(seed); xs = x0 + np.r_[0, np.cumsum(split_len(x1 - x0, .75, 1.25, r) if n is None else np.full(n, (x1 - x0) / n))]
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): bx(ctx.b, FR, a + .003, c - .003, drop, z + r.uniform(-.0015, .0015), -depth, w + r.uniform(-.004, .004), LIME, key_seed(seed, k), hewn=True, r=.016, amp=.004, chips=.010, moss=moss, wet=.12, grime=.55)
def shop_leaf(ctx, WD, H, mat, seed, sg=1, z0=.008, lock=(.92, 1.06), cols=2, rows=(1 / 3, 2 / 3), low="panel", nlow=1, t=.042, st=.095, top=.10, bot=.20, lockmat=BRASS):
    """Half-glazed shop door. Hinge line x = 0, y = 0; street face at y = 0.006; low = 'panel', 'plank' or 'cross' below the lock rail."""
    b = ctx.b; f = LF; u = leaf_uv(sg); e = .004
    for k, (a, c) in enumerate(((e, e + st), (WD - st, WD))): T(b, *u(a, c), z0, H, -t, 0, mat, key_seed(seed, "s", k), "v", f, wear=.003)
    for k, (a, c) in enumerate(((z0, z0 + bot), lock, (H - top, H))): T(b, *u(e + st - .006, WD - st + .006), a, c, -t + .002, -.002, mat, key_seed(seed, "r", k), "u", f)
    a0, a1 = u(e + st, WD - st); v0, v1 = z0 + bot, lock[0]
    if low == "panel":
        X = np.linspace(a0, a1, nlow + 1); [T(b, x - .035, x + .035, v0, v1, -t + .002, -.002, mat, key_seed(seed, "m", x), "v", f) for x in X[1:-1]]
        for k in range(nlow): p, q = X[k] + (.035 if k else 0), X[k + 1] - (.035 if k < nlow - 1 else 0); [(panel(b, g_, *sorted((s * (p - .004), s * (q + .004))), v0 - .004, v1 + .004, -.014, mat, key_seed(seed, "p", k, s), bev=.04, rise=.008, depth=.005), mould(b, g_, *sorted((s * p, s * q)), v0, v1, -.009, mat, key_seed(seed, "n", k, s), .011)) for s, g_ in ((1, f), (-1, (f[0] - f[1][:, 2] * t, f[1] @ np.diag([-1., 1, -1]))))]
    else:
        cut_planks(b, f, a0 - .003, a1 + .003, v0 - .004, lambda q: v1 + .004, -t + .010, -.012, key_seed(seed, "p"), .09, .14, mat=mat, checks=0); core_sheet(b, f, *sorted((a0, a1)), v0, v1, -.020, mat)
        if low == "cross": [ts(b, P3(f, p, v0 + .03, -.0075 + d), P3(f, q, v1 - .03, -.0075 + d), .060, .010, mat, key_seed(seed, "x", p), up=f[1][:, 2], checks=0, r=.003, step=.5) for p, q, d in ((a0 + .025, a1 - .025, 0), (a1 - .025, a0 + .025, .0025))]
    glazed_fill(b, b, f, a0, a1, lock[1], H - top, mat, key_seed(seed, "gl"), cols, rows, t)
    knuckles(b, (z0 + .16, H * .52, H - .22), 3, sg=sg); x = sg * (WD - st / 2); knob(b, f, x, (lock[0] + lock[1]) / 2, 0, 5, lockmat); knob(b, (f[0] - f[1][:, 2] * t, f[1] @ np.diag([-1., 1, -1])), -x, (lock[0] + lock[1]) / 2, 0, 6, lockmat); flat(b, f, [(x - .016, lock[0] - .10), (x + .016, lock[0] - .10), (x + .016, lock[0] - .03), (x - .016, lock[0] - .03)], .0035, .0035, lockmat, 7)
    ctx.hbox(*u(0, WD), .006, .048, z0, H)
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
def bolt_of_cloth(b, c, d, L_, r, mat, seed):
    """Rolled cloth lying along d with the turns showing at both ends and a loose edge."""
    d = unit(d); B = basis(d, (0, 0, 1)); rg = np.random.default_rng(seed); th = np.linspace(0, 2 * np.pi, 15)[:-1] + rg.uniform(0, 1); k = 1 + .025 * np.sin(2 * th + 1) + rg.normal(0, .008, 14); R_ = [np.asarray(c, float) + d * x + (np.cos(th)[:, None] * B[:, 0] + np.sin(th)[:, None] * B[:, 1]) * (r * k * (1 if abs(x) < L_ / 2 - .004 else .985))[:, None] for x in (-L_ / 2, -L_ / 2 + .006, -L_ / 6, L_ / 6, L_ / 2 - .006, L_ / 2)]; loft(b, R_, mat, seed, .35, along=False)
    for s in (-1, 1): lathe(b, [(r * .93, .0), (r * .86, .004), (r * .74, .0015), (r * .62, .004), (r * .50, .0015), (r * .38, .004), (r * .24, .001), (r * .16, .010), (0, .010)], np.asarray(c, float) + d * s * (L_ / 2 - .0005), d * s, 14, mat, seed + 1, grime=.5)
def glass_mesh(fn):
    """The panes of a shop front as their own mesh, at the same origin."""
    def run(seed): ctx, g, kw = fn(seed); ctx.b = g; ctx.hulls = []; kw = dict(kw); kw.pop("tiles", None); kw["module"] = None; V, F = g.arrays()[:2]; q = np.array([V[f[f >= 0]].mean(0) for f in F]); at = q[np.argmin(np.linalg.norm(q - np.median(q, 0), axis=1))]; kw["close"] = dict(at=tuple(float(v) for v in at), az=-62, pitch=8, dist=2.6); kw["notes"] = "Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c)."; return done(ctx, **kw)
    return run
def front_mesh(fn):
    def run(seed): ctx, g, kw = fn(seed); return done(ctx, **kw)
    return run
def seg(p, q, z=0.): p, q = np.asarray(p, float), np.asarray(q, float); d = (q - p) / np.linalg.norm(q - p); return (np.array([*p, z]), np.stack([(*d, 0), (0, 0, 1), (d[1], -d[0], 0)], 1).astype(float)), float(np.linalg.norm(q - p))
def colonnette(b, p, z0, z1, mat, seed, r=.040):
    h = z1 - z0; lathe(b, [(0, 0), (r, 0), (r, .10), (r * .62, .115), (r * .56, .15), (r * .74, .20), (r * .60, .30), (r * .54, h * .62), (r * .50, h - .22), (r * .74, h - .19), (r * .56, h - .15), (r * .60, h - .11), (r, h - .09), (r, h), (0, h)], (*p, z0), n=10, mat=mat, seed=seed, along=True, ref=(1, 0, 0), grime=.5)
def loaf(b, p, L_, r, seed, ang):
    """Slashed loaf lying on a shelf."""
    rg = np.random.default_rng(seed); th = np.linspace(0, 2 * np.pi, 13)[:-1]; xs = np.array([-1, -.94, -.78, -.52, -.40, -.32, -.12, 0, .08, .28, .40, .48, .74, .93, 1]); c, s_ = math.cos(ang), math.sin(ang); R_ = np.array([(c, -s_, 0), (s_, c, 0), (0, 0, 1.)]); out = []
    for x in xs: q = math.sqrt(max(1 - abs(x) ** 2.6, .015)); cut = .86 if min(abs(x + .36), abs(x - .04), abs(x - .44)) < .05 else 1.; y = np.cos(th) * r * q; z = np.sin(th) * r * .82 * q * np.where(np.sin(th) > .5, cut, 1); z = np.maximum(z, -r * .55 * q) + r * .55; out.append(np.c_[np.full(12, x * L_ / 2), y, z] @ R_.T + p)
    loft(b, out, CRUST, seed, .15)
def curtain(b, f, u0, u1, z0, z1, w, mat, seed, folds=11, amp=.022):
    rg = np.random.default_rng(seed); n = folds * 6 + 1; u = np.linspace(0, 1, n); v = np.linspace(0, 1, 7); ph = np.cumsum(np.r_[0, rg.uniform(.75, 1.25, n - 1)]); ph = ph / ph[-1] * folds * 2 * np.pi; G_ = np.zeros((n, 7, 3)); O, R = f
    for j, q in enumerate(v): k = .55 + .45 * (1 - q) ** .5; G_[:, j] = np.c_[u0 + (u1 - u0) * u + .008 * np.sin(ph * .5 + 3 * q), np.full(n, z0 + (z1 - z0) * q), w + amp * k * np.sin(ph + .5 * (1 - q) * np.sin(ph * .31)) + .006 * np.sin(ph * .5)] @ R.T + O
    skin(b, G_, mat, seed, .003, .3, swap=True)
# ---------------------------------------------------------------- fruit and fish (Batch_013)
PROF = dict(apple=[(0, .10), (.45, .02), (.80, .22), (1., .75), (.98, 1.15), (.72, 1.62), (.35, 1.72), (.10, 1.58), (0, 1.50)], pear=[(0, .06), (.42, 0), (.82, .25), (1., .78), (.90, 1.25), (.58, 1.80), (.38, 2.25), (.26, 2.50), (0, 2.55)], plum=[(0, 0), (.45, .10), (.85, .50), (1., 1.05), (.88, 1.65), (.45, 2.05), (0, 2.08)], onion=[(0, 0), (.30, .02), (.85, .35), (1., .80), (.86, 1.25), (.40, 1.62), (.12, 1.90), (.07, 2.35), (0, 2.40)], potato=[(0, 0), (.50, .10), (.90, .55), (1., 1.20), (.92, 1.85), (.55, 2.40), (0, 2.55)], beet=[(0, -1.0), (.05, -.6), (.18, -.10), (.70, .28), (1., .85), (.88, 1.35), (.45, 1.68), (.18, 1.75), (0, 1.75)], carrot=[(0, 0), (.10, .15), (.40, 2.2), (.75, 5.), (1., 7.4), (.92, 7.95), (.45, 8.15), (0, 8.1)], squash=[(0, .16), (.40, .04), (.85, .22), (1., .62), (.88, 1.02), (.45, 1.24), (.14, 1.16), (0, 1.14)], garlic=[(0, 0), (.55, .03), (.95, .35), (1., .70), (.72, 1.15), (.30, 1.60), (.14, 2.10), (.10, 2.6), (0, 2.65)], pepper=[(0, 0), (.12, .3), (.42, 1.5), (.62, 3.0), (.80, 4.2), (.70, 4.7), (.25, 4.9), (0, 4.9)], slice=[(0, 0), (.95, 0), (1., .08), (.95, .16), (0, .16)])
KIND = dict(apple=("apple", "apple"), greenapple=("apple", "greenapple"), pear=("pear", "pear"), plum=("plum", "plum"), quince=("apple", "quince"), onion=("onion", "onion"), potato=("potato", "potato"), beet=("beet", "beet"), carrot=("carrot", "carrot"), turnip=("beet", "turnip"), squash=("squash", "squash"), fig=("onion", "fig"), garlic=("garlic", "garlic"), pepper=("pepper", "pepper"), tomato=("apple", "tomato"), dried=("slice", "dried"))
def _lathe_uv(q, fn):
    """Rewrites the UVs of the last part of q from the corner positions: fn(points) -> (u, v); faces that cross the back seam are kept in one piece."""
    V, F = q.V[-1], q.F[-1]; P = V[np.where(F >= 0, F, F[:, :1])]; q.U[-1] = fn(P)
def fruit(b, c, r, kind, seed, axis=(0, 0, 1), n=12, stem=True, squash=1., mid=True, fine=False):
    """One fruit or root: r = largest radius, c = its middle (or the lower end with mid=False), axis = towards the stem."""
    shape, skin = KIND[kind]; g = np.random.default_rng(seed); P = A(PROF[shape], float) * r; P = np.vstack([P[:1], np.stack([P[:-1] * .75 + P[1:] * .25, P[:-1] * .25 + P[1:] * .75], 1).reshape(-1, 2)[1:-1], P[-1:]]) if fine else P; n = max(n, 22) if fine else n; k = FOOD.index(skin); q = PBuf(); lathe(q, P, n=n, mat=FOODM, seed=seed, grime=.15, rfn=(lambda t, rr: rr * (1 + .09 * np.abs(np.cos(t * 4.5)) - .05)) if shape == "squash" else None)
    z0, z1 = P[:, 1].min(), P[:, 1].max(); cu, cv = (k % 8 + .5) / 8, 1 - (k // 8) * .5
    if shape == "slice": _lathe_uv(q, lambda Q: np.stack([cu + .045 * Q[..., 0] / r, cv - .25 + .20 * Q[..., 1] / r], -1))
    else:
        def uv(Q): a = np.arctan2(Q[..., 1], Q[..., 0]); a = np.where(a - a[:, :1] > np.pi, a - 2 * np.pi, np.where(a - a[:, :1] < -np.pi, a + 2 * np.pi, a)); rr = np.hypot(Q[..., 0], Q[..., 1]) / r; tri = np.abs(((a + .11) / np.pi) % 2 - 1); return np.stack([cu + (tri - .5) * .10, cv - .485 + .47 * np.clip((Q[..., 2] - z0) / (z1 - z0) * .92 + .04 + .04 * (1 - rr) * np.sign(Q[..., 2] - (z0 + z1) / 2), 0, 1)], -1)
        _lathe_uv(q, uv)
    amp = dict(potato=.16, beet=.05, squash=.03, garlic=.05, slice=.05, carrot=.04).get(shape, .04); o = g.uniform(-9, 9, 3); q.deform(lambda V: V * (1 + amp * noise3(V / r * .9 + o, seed % 53))[:, None] * A([1, squash, 1]))
    if stem and shape in ("apple", "pear", "plum"): t = P[-1, 1]; tube(q, [(0, 0, t - r * .10), (r * .05, 0, t + r * .25), (r * .16, r * .05, t + r * .50)], .045 * r + .0004, TIMBER, 5, seed)
    if stem and shape == "squash": t = P[-1, 1]; tube(q, [(0, 0, t - r * .1), (.02 * r, 0, t + r * .16), (r * .14, 0, t + r * .32)], [.12 * r, .09 * r, .11 * r], TIMBER, 7, seed)
    def skin_(name, v0=.3, v1=.7): c_ = FOOD.index(name); w = q.U[-1]; lo, hi = w.reshape(-1, 2).min(0), w.reshape(-1, 2).max(0); w = (w - lo) / np.maximum(hi - lo, 1e-6); q.U[-1] = np.stack([(c_ % 8 + .5) / 8 + (w[..., 0] - .5) * .08, 1 - (c_ // 8) * .5 - .485 + .47 * (v0 + (v1 - v0) * w[..., 1])], -1)          # stalks take their colour from one field of the texture
    if stem and shape == "beet":
        t = P[-1, 1]
        for i, p in enumerate((.3, 2.4, 4.4)): tube(q, [(0, 0, t - r * .15), (r * .15 * math.cos(p), r * .15 * math.sin(p), t + r * .4), (r * .45 * math.cos(p), r * .45 * math.sin(p), t + r * (.9 + .2 * i))], .06 * r, FOODM, 5, seed + i); skin_("beet" if kind == "beet" else "greenapple")
    if stem and shape == "pepper": t = P[-1, 1]; tube(q, [(0, 0, t - r * .25), (0, 0, t + r * .15), (r * .20, 0, t + r * .50)], [.20 * r, .12 * r, .13 * r], FOODM, 6, seed); skin_("greenapple")
    if stem and shape == "carrot":
        t = P[-1, 1]
        for i, p in enumerate((.5, 3.4)): tube(q, [(0, 0, t - r * .2), (r * .55 * math.cos(p), r * .55 * math.sin(p), t + r * (1.0 + .4 * i))], .16 * r, FOODM, 5, seed + i); skin_("greenapple")
    if mid: q.deform(lambda V: V - A([0, 0, (z0 + z1) / 2]))
    return b.merge(q.xform(basis(unit(axis)) @ rot("z", g.uniform(0, 6.28)), A(c, float)))
def fish(b, p, d, up, L, kind, seed, bend_=.0, n=16, m=10, dry=False):
    """One whole fish: p = nose, d = towards the tail, up = side that shows (it lies on the opposite side). kind 0 mackerel-like, 1 flat, 2 deep-bodied, 3 dried."""
    d, up = unit(d), A(up, float); up = unit(up - d * (up @ d)); s = np.cross(up, d); t = np.linspace(0, 1, n) ** .9; hk = dict([(0, .105), (1, .30), (2, .165), (3, .15)])[kind]; wk = dict([(0, .080), (1, .035), (2, .085), (3, .028)])[kind]; prof = np.interp(t, [0, .04, .12, .28, .5, .75, .88, .95, 1], [.06, .34, .68, .97, 1., .60, .26, .20, .20]); th = np.arange(m) * 2 * np.pi / m; g = np.random.default_rng(seed); q = PBuf()
    cx = np.stack([t * L, bend_ * L * np.sin(t * np.pi * .9) + 0 * t, 0 * t], 1); hs, ws = hk * L * prof / 2 * 1.0, wk * L * prof / 2 * np.interp(t, [0, .8, 1], [1, .8, .35]); V = np.stack([cx[:, None, 0] + 0 * th, cx[:, None, 1] + hs[:, None] * np.sin(th)[None], ws[:, None] * np.cos(th)[None]], -1).reshape(-1, 3); I = np.arange(n * m).reshape(n, m); j = np.roll(I, -1, 1); F = np.stack([I[:-1], I[1:], j[1:], j[:-1]], -1).reshape(-1, 4)
    uv = np.stack([np.repeat(.02 + .96 * t, m), 1 - (kind + .5) / 4 + .115 * np.tile(np.sin(th + .12), n)], 1); caps = [(I[0, 0], I[0, k], I[0, k + 1], -1) for k in range(1, m - 1)] + [(I[-1, 0], I[-1, k + 1], I[-1, k], -1) for k in range(1, m - 1)]; F = np.vstack([F, A(caps)]); Uc = uv[np.where(F >= 0, F, F[:, :1])]; Uc[-len(caps):, :, 0] += .012 * np.cos(np.where(F >= 0, F, F[:, :1])[-len(caps):] % m * 2 * np.pi / m); q.add(V, F, Uc, vcol(V, seed, .1), FISHM)
    def fin(pts, base=.75):                                                                  # flat fin of 1.6 mm, coloured by the darker back
        P = A([(x * L, y * L) for x, y in pts], float); a_ = .5 * sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P))); P = P if a_ > 0 else P[::-1]; w = .0008; k = len(P); V = np.vstack([np.c_[P, np.full(k, w)], np.c_[P, np.full(k, -w)]]); f = [(0, i, i + 1, -1) for i in range(1, k - 1)] + [(k, k + i + 1, k + i, -1) for i in range(1, k - 1)] + [(i, k + i, k + (i + 1) % k, (i + 1) % k) for i in range(k)]; f = A(f); loc = np.stack([.62 + .05 * V[:, 0] / L + .1 * V[:, 2] / w * .02, 1 - (kind + .5) / 4 + .06 + .15 * np.clip(V[:, 1] / L, -.25, .25) + .004 * V[:, 2] / w], 1); q.add(V, f, loc[np.where(f >= 0, f, f[:, :1])], vcol(V, seed, .2), FISHM)
    yb = bend_ * math.sin(np.pi * .9); y_ = lambda x: bend_ * math.sin(x * np.pi * .9); tl = .13 if kind != 1 else .10; fin([(.965, yb - .012), (1.0, yb - .02), (1 + tl, yb - tl * .85), (1 + tl * .72, yb - .01), (1.0, yb + .004), (.965, yb + .004)]); fin([(.965, yb), (1.0, yb), (1 + tl * .72, yb + .01), (1 + tl, yb + tl * .85), (1.0, yb + .02), (.965, yb + .012)])
    hf = lambda x: hk / 2 * np.interp(x, t, prof)
    if kind == 1: fin([(.14, y_(.14) + hf(.14) * .9), (.86, y_(.86) + hf(.86) * .9), (.66, y_(.6) + hf(.6) + .035), (.36, y_(.4) + hf(.4) + .045)]); fin([(.20, y_(.2) - hf(.2) * .9), (.86, y_(.86) - hf(.86) * .9), (.66, y_(.6) - hf(.6) - .035), (.36, y_(.4) - hf(.4) - .045)])
    else: fin([(.36, y_(.36) + hf(.36) * .92), (.50, y_(.5) + hf(.5) * .92), (.49, y_(.5) + hf(.5) + .012), (.39, y_(.4) + hf(.4) + .050)]); fin([(.64, y_(.64) - hf(.64) * .92), (.76, y_(.76) - hf(.76) * .92), (.76, y_(.76) - hf(.76) - .008), (.67, y_(.67) - hf(.67) - .040)]); fin([(.60, y_(.6) + hf(.6) * .92), (.74, y_(.74) + hf(.74) * .92), (.73, y_(.73) + hf(.73) + .010), (.63, y_(.63) + hf(.63) + .032)])
    return b.merge(q.xform(np.stack([d, s, up], 1) if np.linalg.det(np.stack([d, s, up], 1)) > 0 else np.stack([d, -s, up], 1), A(p, float)))

# ---------------------------------------------------------------- bay description, door places
def bay(L, conns=(), **k):
    """Common entries of a shop bay for done()."""
    return dict(dict(module=(L, 0, HS), tiles=("x",), pivot=BAYPIV, connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0)), ("wall_head", (0, 0, HS), (0, 0, 1))] + list(conns), view=dict(az=-68, ground_z=ZS)), **k)
def stops(b, f, x0, x1, H, m, seed, z0=.012, w=-.046):
    """Stop strips behind a leaf that fills the light x0..x1 up to H."""
    [bx(b, f, a, c, z0, H, w - .016, w, m, key_seed(seed, "st", a), "v", r=.002, grime=.5) for a, c in ((x0 - .012, x0 + .014), (x1 - .014, x1 + .012))]; bx(b, f, x0 + .014, x1 - .014, H - .034, H + .012, w - .016, w, m, key_seed(seed, "sh"), r=.002)
def hinge_at(x0, x1, d, sg=1, z=0.): return ((x0 + .002 if sg > 0 else x1 - .002), d - .006, z)      # origin of a leaf in the light x0..x1 of a frame d behind the wall face
def leaf_w(x0, x1): return x1 - x0 - .008
def plank_leaf(ctx, WD, z0, H, mat, seed, sg=1, t=.040, kind="z", hz=None, iron=IRON):
    """Ledged plank leaf, hinge line x = y = 0, street face at y = 0.006; kind 'z' = strap hinges, 'none' = only planks and ledges."""
    b = ctx.b; f = LF; u = leaf_uv(sg); a0, a1 = u(.004, WD); cut_planks(b, f, a0, a1, z0, lambda q: H, -t + .012, 0, key_seed(seed, "p"), .11, .17, mat=mat, checks=0 if mat != TIMBER else .35); core_sheet(b, f, a0 + .006, a1 - .006, z0 + .006, H - .006, -.016, mat)
    bk = (f[0] - f[1][:, 2] * t, f[1] @ np.diag([-1., 1, -1])); n = 2 if H - z0 < 1.3 else 3; zz = np.linspace(z0 + .14, H - .14, n)
    for k, z in enumerate(zz): T(b, -a1 + .02, -a0 - .02, z - .055, z + .055, -.0125, .012, mat, key_seed(seed, "l", k), "u", bk)
    for z in (hz or ((zz[0], zz[-1]) if n == 2 else zz[[0, 2]])): strap_hinge(b, f, 0, z, WD * .72, 0, key_seed(seed, "h", z) % 999, sg=sg); knuckles(b, (z - .025,), 3)
    ctx.hbox(*u(0, WD), .006, .006 + t, z0, H)
def lin(a, c, n): return np.linspace(a, c, n)

# ---------------------------------------------------------------- cloth
def cloth(b, P, mat, seed, t=.003, shade=.55, grime=.35, up=None, **k):
    """Sheet over grid points P (nu along the wall, nv down the slope); its front side is turned towards `up`, stripes run along the second index."""
    P = np.asarray(P, float); n = np.cross(P[1, 0] - P[0, 0], P[0, 1] - P[0, 0]); up = np.asarray((0, -.3, 1.) if up is None else up, float)
    if "uv" in k and n @ up <= 0: k["uv"] = np.asarray(k["uv"])[::-1]
    return skin(b, P if n @ up > 0 else P[::-1], mat, seed % 999, t, grime, shade=shade, swap=True, **k)
def slope_cloth(b, x0, x1, p0, p1, mat, seed, sag=.04, nx=33, nv=11, bays=None, wave=.004, concave=0.):
    """Awning cloth from the line p0 = (y, z) at the wall to p1 at the front bar. bays = ribs along x between which the cloth hangs. Returns the front edge."""
    X_ = np.unique(np.r_[lin(x0, x1, nx), bays if bays is not None else []]); v = lin(0, 1, nv); rib = np.asarray(bays if bays is not None else (x0, x1), float); P = np.zeros((len(X_), nv, 3)); p0, p1 = A(p0, float), A(p1, float)
    for i, x in enumerate(X_):
        k = np.clip(np.searchsorted(rib, x) - 1, 0, len(rib) - 2); e = (x - rib[k]) / (rib[k + 1] - rib[k]); d = math.sin(math.pi * np.clip(e, 0, 1)) ** .8 if len(rib) > 2 else 1 - .5 * abs(2 * e - 1) ** 6
        P[i] = np.c_[np.full(nv, x), p0[0] + (p1[0] - p0[0]) * v, p0[1] + (p1[1] - p0[1]) * v - (sag * d + concave) * np.sin(v * np.pi) + wave * np.sin(x * 19 + 2.2 * v) * np.sin(v * np.pi)]
    cloth(b, P, mat, seed); return P[:, -1]
def valance(b, E, h, mat, seed, out=(0, -1., 0), scal=.32, amp=.05, trim=None, wave=.010, nv=5, off=.004):
    """Hanging edge below a line of points E, with scallops of width scal; trim = cord material along the lower edge."""
    E = np.asarray(E, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(E, axis=0), axis=1))]; n = max(9, int(s[-1] / .030)); q = lin(0, s[-1], n); P0 = np.stack([np.interp(q, s, E[:, k]) for k in range(3)], 1); out = unit(out); m = max(1, round(s[-1] / scal)); hh = h - amp + amp * np.abs(np.sin(q / s[-1] * m * math.pi)) ** .7; V = lin(0, 1, nv)
    G_ = np.stack([P0 + out * (off + (wave * np.sin(q * 17 + seed % 7) * v ** 1.3 + .004 * np.sin(q * 41) * v)[:, None]) - Z3 * ((hh * v) - .004)[:, None] for v in V], 1); o = np.random.default_rng(seed).random(2)
    cloth(b, G_, mat, seed, up=out, uv=np.stack([np.repeat(q[:, None], nv, 1) + o[0], np.outer(hh, V) + o[1]], -1))          # stripes hang straight down: every row takes its U from the upper edge
    if trim: tube(b, G_[:, -1] + out * .0015 + (0, 0, .002), .0045, trim, 5, 5)

# ---------------------------------------------------------------- goods and small iron
def chain(b, path, r=.006, seed=0, mat=IRON):
    """Welded oval links along a polyline; every other link is turned a quarter."""
    P = np.asarray(path, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(2, int(s[-1] / (r * 6.2))); q = lambda d: np.array([np.interp(d, s, P[:, k]) for k in range(3)])
    for i in range(n): d = (i + .5) * s[-1] / n; c = q(d); t = unit(q(min(d + .01, s[-1])) - q(max(d - .01, 0))); side = basis(t)[:, i % 2]; a = np.arange(10) * 2 * np.pi / 10; tube(b, c + (np.clip(np.cos(a) * 1.35, -1, 1) * r * 4.1)[:, None] * t + (np.sin(a) * r * 2.3)[:, None] * side, r, mat, 5, key_seed(seed, i), closed=True, grime=.75)
def crate(b, x0, x1, y0, y1, z0, h, seed, n=2, mat=TIMBER, floor=True):
    """Slatted box with corner posts, standing on z0."""
    s = lambda *k: key_seed(seed, *k); e = .030; hh = h / n
    for k in range(n): a, c = z0 + hh * k + .006, z0 + hh * (k + 1) - .006; [T(b, x0, x1, a, c, w, w + .014, mat, s("f", k, w), "u", (W(0, 0, 0), FR[1])) for w in (-y0 - .014, -y1)]; [T(b, y0 + .014, y1 - .014, a, c, w, w + .014, mat, s("e", k, w), "u", FX) for w in (x0, x1 - .014)]
    for x in (x0 + .014, x1 - .014 - e):
        for y in (y0 + .014, y1 - .014 - e): bx(b, FL, x, x + e, y, y + e, z0, z0 + h + .010, mat, s("p", x, y), "w", r=.003)
    if floor: boards(b, FL, x0 + .014, x1 - .014, y0 + .014, y1 - .014, z0 + .004, z0 + .018, "u", s("b"), .09, .13, mat=mat)
def shelf_pots(b, xs, y, z, seed, h=(.14, .24), mats=(CREAM, GLAZE, TERRA), kinds=("jar", "lidded", "bottle", "crock"), rk=.36, rmax=.075, n=12):
    """Row of vessels on a shelf."""
    r = np.random.default_rng(seed)
    for i, x in enumerate(xs): hh = r.uniform(*h); kd = kinds[(i * 3 + seed) % len(kinds)]; pot(b, (x + r.uniform(-.006, .006), y + r.uniform(-.012, .012), z + .0002), hh, min(rmax, hh * rk * (.8 if kd == "bottle" else 1.)), mats[(i * 5 + seed // 7) % len(mats)], key_seed(seed, i) % 999, kd, n)
def bracket(b, x, z0, z1, dep, seed, mat=GIRON, w=.018, f=FR):
    """Forged wall bracket: upright, arm and curved stay; the arm carries at z1, reach dep."""
    bx(b, f, x - w * .7, x + w * .7, z0, z1, 0, .012, mat, seed, "v", r=.002, grime=.6); bx(b, f, x - w / 2, x + w / 2, z1 - .014, z1, .010, dep, mat, seed + 1, "w", r=.002, grime=.6); P = lambda v, w_: P3(f, x, v, w_)
    sweep(b, curve(P(z0 + .02, .010), P(z0 + (z1 - z0) * .30, dep * .75), P(z1 - .012, dep * .90), 8), w * .8, .010, f[1][:, 0], mat, seed + 2, .6); [dbolt(b, P(z, .012), f[1][:, 2], .007, seed) for z in (z0 + .03, z1 - .05)]
def enamel_lamp(b, c, seed, R_=.17, glass=PANE, glow=True):
    """Hanging lamp: green enamelled reflector, ribbed glass bell, glowing bulb. c = lower edge of the hook eye."""
    c = A(c, float); ring(b, c + (0, 0, .012), .012, .003, (1, 0, 0), IRON, seed, 10, 5); lathe(b, [(0, 0), (R_ * .16, 0), (R_ * .20, .012), (R_ * .20, .060), (R_ * .30, .075), (0, .080)][::1], c, (0, 0, -1), 14, GIRON, seed, grime=.4)
    pr = [(R_ * .28, -.070), (R_ * .42, -.082), (R_ * .78, -.112), (R_, -.150), (R_ * 1.01, -.158), (R_ * .97, -.158), (R_ * .75, -.122), (R_ * .40, -.092), (R_ * .10, -.080)]; lathe(b, [(r, z) for r, z in pr[:6]][::-1], c, n=22, mat=GIRON, seed=seed + 1, grime=.35); lathe(b, pr[5:][::-1], c, n=22, mat=CREAM, seed=seed + 2, grime=.2)
    lathe(b, [(R_ * .10, -.225), (R_ * .30, -.215), (R_ * .44, -.180), (R_ * .46, -.135), (R_ * .42, -.094)], c, n=16, mat=glass, seed=seed + 3); lathe(b, [(0, -.190), (.016, -.184), (.024, -.165), (.022, -.145), (.012, -.125), (.012, -.077)], c, n=10, mat=GLOW if glow else CREAM, seed=seed + 4)

# ---------------------------------------------------------------- stone trims, pent roofs, sign boards, hanging cloth
SIDE = lambda x: (np.array([x, 0, 0.]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1))         # plane across the wall: u = away from the wall, v = up, w = -x
Sd = lambda seed: (lambda *k: key_seed(seed, *k))
def trim(ctx, x0, x1, z0, z1, seed, left=(.17, .26), right=(.17, .26), lint=.24, h=.30, proud=.022, over=(.22, .22), dep=.16):
    """Dressed stones round an opening. left / right = alternating widths beside it (None = no jamb on that side), lint = height of the lintel."""
    b = ctx.b; r = np.random.default_rng(seed); n = max(1, int(round((z1 - z0) / h))); hh = (z1 - z0) / n
    for sd, wd in ((0, left), (1, right)):
        for k in range(n if wd else 0): q = wd[(k + sd) % 2] * r.uniform(.94, 1.06); a, c = (x0 - q, x0 + .012) if sd == 0 else (x1 - .012, x1 + q); bx(b, FR, a, c, z0 + k * hh + .004, z0 + (k + 1) * hh - .004, -dep, proud * r.uniform(.7, 1.25), LIME, key_seed(seed, sd, k), hewn=True, r=.011, amp=.003, chips=.007, moss=.22 if k == 0 and z0 < .1 else 0, grime=.4)
    if lint: bx(b, FR, x0 - over[0], x1 + over[1], z1 - .012, z1 + lint, -dep, proud + .008, LIME, key_seed(seed, "l"), hewn=True, r=.014, grime=.45)
def pier(ctx, x0, x1, z0, z1, seed, h=.32, proud=.022, dep=.16, mat=LIME):
    """Ashlar pier between two openings, one stone per course."""
    r = np.random.default_rng(seed); n = max(1, int(round((z1 - z0) / h))); hh = (z1 - z0) / n; [bx(ctx.b, FR, x0 - .012, x1 + .012, z0 + k * hh + .004, z0 + (k + 1) * hh - .004, -dep, proud * r.uniform(.8, 1.2), mat, key_seed(seed, k), hewn=True, r=.012, amp=.003, chips=.008, moss=.2 if k == 0 and z0 < .1 else 0, grime=.42) for k in range(n)]
def signboard(b, x0, x1, z0, z1, seed, mat, w=0., f=FR, field=P_CREAM):
    """Blank sign field in a painted frame."""
    T(b, x0, x1, z0, z1, w, w + .024, mat, key_seed(seed, "b"), "u", f, r=.004); T(b, x0 + .042, x1 - .042, z0 + .036, z1 - .036, w + .010, w + .036, field, key_seed(seed, "f"), "u", f, r=.004, grime=.25, shade=.6); mould(b, (f[0] + f[1][:, 2] * w, f[1]), x0 + .034, x1 - .034, z0 + .028, z1 - .028, .027, mat, key_seed(seed, "m"), .016)
def sheet(b, f, u0, u1, v0, v1, w, mat, seed, nu, nv, amp=.003, fn=None, **k):
    """drape() with the texture turned, so that the streaks of the metal run down the slope."""
    O, R = f; R = A(R, float); drape(b, (O, np.stack([R[:, 1], -R[:, 0], R[:, 2]], 1)), v0, v1, -u1, -u0, w, mat, seed, nu=nv, nv=nu, amp=amp, fn=(lambda X, Y: fn(-Y, X)) if fn else None, **k)
def pent(ctx, x0, x1, zw, ze, dep, kind, seed, xs=(), mat=TIMBER, wd=.055, brace=.36, moss=.18, lead=LEAD, hull=True, post=True):
    """Small lean-to roof on the wall: top edge at height zw, eave at ze and dep in front of the wall. xs = rafters with curved braces. kind: slate, clay, shingle, copper."""
    b = ctx.b; s = Sd(seed); th = math.atan2(zw - ze, dep); L_ = math.hypot(zw - ze, dep); ov = .06; O = W(0, ze, dep); R = np.stack([(1., 0, 0), (0, math.cos(th), math.sin(th)), (0, -math.sin(th), math.cos(th))], 1); up = lambda c, h: P3((O, R), 0, c, h)
    T(b, x0 + .02, x1 - .02, zw - .135, zw - .060, 0, .050, mat, s("pl"))
    for x in xs:
        a, c = up(-.02, -.052), up(L_ - .03, -.052); ts(b, (x, *a[1:]), (x, *c[1:]), wd, .068, mat, s("rf", x), checks=0, r=.006)
        if post: T(b, x - wd * .6, x + wd * .6, ze - brace - .06, zw - .1355, 0, .042, mat, s("wp", x), "v", r=.006)
        if brace: sweep(b, curve(W(x, ze - brace, .034), W(x, ze - brace * .35, dep * .20), W(x, ze - .085, dep * .80), 8), wd * .8, .046, (1, 0, 0), mat, s("br", x), .5, bevel=.1)
    T(b, x0 + .005, x1 - .005, ze - .118, ze - .040, dep - .070, dep - .030, mat, s("ev"), r=.006)
    boards(b, (O, R), x0, x1, -ov, L_, -.016, .0, "u", s("bd"), .11, .16, mat=mat); cp = kind == "copper"
    if cp:
        n = max(2, int(round((x1 - x0) / .42))); X_ = lin(x0 - .01, x1 + .01, n + 1)
        for k in range(n): sheet(b, (O, R), X_[k] + .001, X_[k + 1] - .001, -ov - .012, L_, .006, COPPER, s("cp", k), 5, 6, .0035, wet=.05)
        for k, x in enumerate(X_): x = min(max(x, x0), x1); sweep(b, [P3((O, R), x, c, .018) for c in (-ov - .012, L_ * .5, L_)], .014, .026, (1, 0, 0), COPPER, s("sm", k), .45, bevel=.3)
        T(b, x0 - .012, x1 + .012, -ov - .016, -ov - .0125, -.030, .012, COPPER, s("cd"), "u", (O, R), r=.0015)
    else: roofing(b, (O + R[:, 2] * .004, R), rect(x0 - .006, x1 + .006, -ov + .012, L_ - .012), kind, s("tl"), moss, .02)
    h0 = .055 if kind == "clay" else .012 if cp else .030; m2 = COPPER if cp else lead; nu = max(9, int((x1 - x0) / .14)); drape(b, (O + R[:, 2] * h0, R), x0 - .008, x1 + .008, L_ - .11, L_ + .004, .0, m2, s("fl"), nu=nu, nv=3, amp=.003); drape(b, FR, x0 - .008, x1 + .008, zw - .01, zw + .085, .006, m2, s("ff"), nu=nu, nv=2, amp=.002)
    if hull: ctx.hulls.append([tuple(P3((O, R), x, c, h)) for x in (x0, x1) for c in (-ov, L_) for h in (-.03, .05)])
    return O, R, L_
def hang(b, x0, x1, y, z, front, behind, mat, seed, r=.010, folds=3, amp=.014):
    """Cloth folded over a rod at (y, z); front and behind = hanging lengths."""
    q = np.r_[-lin(1, 0, 7) * behind, lin(0, 1, 9)[1:-1] * math.pi * r, math.pi * r + lin(0, 1, 9) * front]; X_ = lin(x0, x1, folds * 6 + 1); u = (X_ - x0) / (x1 - x0); P = np.zeros((len(X_), len(q), 3)); g = np.random.default_rng(seed); ph = g.uniform(0, 6)
    for j, d in enumerate(q):
        if d < 0: yy, zz, k, sg = y + r, z + d, -d / behind, 1
        elif d > math.pi * r - 1e-9: yy, zz, k, sg = y - r, z - (d - math.pi * r), (d - math.pi * r) / front, -1
        else: a = d / r; yy, zz, k, sg = y + r * math.cos(a), z + r * math.sin(a), 0, 0
        k = max(k, 0.); w_ = amp * k ** .7 * np.sin(u * folds * 2 * math.pi + ph + .6 * k); P[:, j] = np.c_[X_ + (.5 - u) * .05 * k, yy + sg * (abs(amp) * k ** .7 * 1.05 + w_), np.full(len(X_), zz) + .006 * k * np.sin(u * 5 + ph)]
    n = np.cross(P[1, -1] - P[0, -1], P[0, -1] - P[0, -2]); skin(b, P if n[1] < 0 else P[::-1], mat, seed % 999, .003, .35, shade=.55, swap=True)
def vessel(b, c, seed, R_=.10, h=.30, glass=G_SEA):
    """Big stoppered show bottle of coloured glass on a brass foot."""
    lathe(b, [(0, 0), (R_ * .62, 0), (R_ * .66, .010), (R_ * .30, .022), (R_ * .26, .040), (0, .040)], c, n=14, mat=BRASS, seed=seed, grime=.4); z = .041; lathe(b, [(0, z), (R_ * .30, z), (R_ * .80, z + h * .14), (R_, z + h * .34), (R_ * .86, z + h * .52), (R_ * .40, z + h * .66), (R_ * .26, z + h * .74), (R_ * .26, z + h * .82), (R_ * .36, z + h * .84), (0, z + h * .845)], c, n=18, mat=glass, seed=seed)
    lathe(b, [(0, z + h * .846), (R_ * .20, z + h * .848), (R_ * .16, z + h * .87), (R_ * .30, z + h * .93), (R_ * .22, z + h), (0, z + h * 1.03)], c, n=12, mat=glass, seed=seed + 1)

# ---------------------------------------------------------------- tiles, dress form, cushions, fish slab
def tiles(b, f, u0, u1, v0, v1, w, size, mat, seed, t=.012, gap=.004, r=.0025, keep=None, bed=GRIT, bedt=.02):
    """Wall or floor tiles in a frame on a mortar bed. mat = material or function (column, row, columns, rows); keep(u, v) = False leaves a tile out."""
    n, m = max(1, int(round((u1 - u0) / size))), max(1, int(round((v1 - v0) / size))); a, c = (u1 - u0) / n, (v1 - v0) / m; g = np.random.default_rng(seed)
    if bed: bx(b, f, u0, u1, v0, v1, w - t - bedt, w - t + .004, bed, seed % 99, r=0, grime=.7)
    for i in range(n):
        for j in range(m):
            if keep and not keep(u0 + (i + .5) * a, v0 + (j + .5) * c): continue
            q = g.uniform(-.0012, .0008); bx(b, f, u0 + i * a + gap / 2, u0 + (i + 1) * a - gap / 2, v0 + j * c + gap / 2, v0 + (j + 1) * c - gap / 2, w - t + q, w + q, mat(i, j, n, m) if callable(mat) else mat, key_seed(seed, i, j), r=r, grime=.3)
def dress_form(b, p, yaw, seed, coat=CANVAS, body=LINEN, stand=TIMBER):
    """Tailor's figure of cloth on a turned stand, wearing an unfinished coat. 1.42 m high."""
    q = PBuf(); g = np.random.default_rng(seed); n = 18; th = lin(0, 2 * math.pi, n + 1)[:-1]; Z = [(.60, .160, .122), (.70, .172, .130), (.80, .150, .112), (.88, .132, .100), (.98, .160, .118), (1.08, .178, .122), (1.16, .176, .106), (1.215, .140, .082), (1.25, .075, .062), (1.29, .056, .054), (1.33, .055, .053)]
    loft_out(q, [np.c_[a * np.cos(th), c * np.sin(th), np.full(n, z)] for z, a, c in Z], body, seed % 99, .3); lathe(q, [(0, 0), (.050, 0), (.052, .014), (.026, .022), (.022, .040), (.030, .052), (.020, .070), (0, .074)], (0, 0, 1.33), n=14, mat=stand, seed=3)
    lathe(q, [(0, .10), (.030, .10), (.034, .14), (.020, .17), (.016, .30), (.028, .33), (.016, .36), (.016, .60), (0, .60)], (0, 0, 0), n=12, mat=stand, seed=4, along=True, ref=(1, 0, 0)); [sweep(q, curve((.014 * math.cos(a), .014 * math.sin(a), .150), (.16 * math.cos(a), .16 * math.sin(a), .17), (.215 * math.cos(a), .215 * math.sin(a), .0045), 8), .026, .028, (-math.sin(a), math.cos(a), 0), stand, 5, .4, bevel=.15) for a in (.5, 2.6, 4.7)]
    f = lin(-.28, 2 * math.pi - .10, 34); z_ = np.r_[.36, .46, .58, [z for z, *_ in Z[1:8]], 1.232]; A_ = np.interp(z_, [.36, .58] + [z for z, *_ in Z[1:9]], [.235, .190] + [a + .013 for _, a, _ in Z[1:9]]); C_ = np.interp(z_, [.36, .58] + [z for z, *_ in Z[1:9]], [.190, .150] + [c + .012 for _, _, c in Z[1:9]]); P = np.zeros((34, len(z_), 3))
    for j, z in enumerate(z_): k = max(0., (.75 - z) / .4); r = 1 + .035 * f / 6.28 + k * .07 * np.sin(5 * f + 1.); P[:, j] = np.c_[A_[j] * r * np.sin(f), -C_[j] * r * np.cos(f), np.full(34, z)]
    skin(q, P, coat, seed % 97, .004, .3, shade=.5, swap=True)
    for s in (-1, 1): loft_out(q, [np.array([(s * (.158 + .048 * e) + r * math.cos(a), -.004 - .035 * e ** 2 + r * 1.15 * math.sin(a), 1.165 - .52 * e + .35 * r * math.cos(a) * -s * (1 - e)) for a in lin(0, 2 * math.pi, 11)[:-1]]) for e, r in ((0, .030), (.05, .050), (.2, .054), (.5, .046), (.8, .044), (1., .046))], coat, seed % 89 + s, .35)
    c = lin(.30, 2 * math.pi - .30, 20); skin(q, np.stack([np.c_[r * 1.12 * np.sin(c), -r * np.cos(c), np.full(20, z)] for r, z in ((.086, 1.226), (.072, 1.272), (.092, 1.266), (.118, 1.222))], 1), coat, 7, .004, .3, shade=.5, swap=True); [lathe(q, [(0, -.004), (.011, -.004), (.011, .003), (.007, .005), (0, .004)], (.0 + .012, -np.interp(z, z_, C_) * 1.034 - .003, z), (0, -1, 0), 10, BRASS, 6) for z in (.72, .82, .92, 1.02, 1.12)]
    b.merge(q.xform(rot("z", yaw), A(p, float)))
def cushion(b, x0, x1, y0, y1, z, h, mat, seed):
    """Flat stuffed cushion lying on z."""
    hx, hy, cx, cy = (x1 - x0) / 2, (y1 - y0) / 2, (x0 + x1) / 2, (y0 + y1) / 2; R_ = []; m = 20; th = lin(0, 2 * math.pi, m + 1)[:-1]; pw = lambda v, e: np.sign(v) * np.abs(v) ** e
    for t in lin(-1, 1, 11): k = max(.10, (1 - abs(t) ** 5)) ** .5; R_.append(np.c_[np.full(m, cx + t * hx), cy + hy * (.90 + .10 * k) * pw(np.cos(th), .35), z + h / 2 + h / 2 * k * pw(np.sin(th), .8) * (1 - .15 * np.abs(np.cos(th)) ** 3)])
    loft_out(b, R_, mat, seed, .35)
def ice_bed(b, f, u0, u1, v0, v1, h, seed, mat=ICE, step=.035):
    """Heap of crushed ice on a slab: a closed bumpy sheet that runs out at the edges."""
    nu, nv = int((u1 - u0) / step) + 1, int((v1 - v0) / step) + 1; U, V = np.meshgrid(lin(u0, u1, nu), lin(v0, v1, nv), indexing="ij"); e = np.minimum(np.minimum(U - u0, u1 - U), np.minimum(V - v0, v1 - V)) / .06; k = np.clip(e, 0, 1) ** .6; g = np.random.default_rng(seed); H = k * h * (.72 + .5 * noise3(np.stack([U.ravel() * 7, V.ravel() * 7, 0 * U.ravel() + seed % 31], 1), 3).reshape(U.shape)) + k * g.uniform(-.004, .004, U.shape) - .003 * (1 - k); jit = (e > .3) & (e < 99); U2, V2 = U + jit * g.uniform(-.3, .3, U.shape) * step, V + jit * g.uniform(-.3, .3, U.shape) * step
    skin(b, np.stack([U2, V2, H], -1) @ f[1].T + f[0], mat, seed % 99, .003, .15, shade=.6); hu, hv = lin(u0, u1, nu), lin(v0, v1, nv); return lambda u, v: float(np.interp(u, hu, [np.interp(v, hv, H[i]) for i in range(nu)]))
def lay_fish(b, f, ice, u, v, a, L, kind, seed, bend=0.):
    """Puts a fish on the ice: it sinks 5 mm into the highest spot under its body."""
    t = lin(.05, .9, 14); half = dict([(0, .080), (1, .035), (2, .085), (3, .028)])[kind] / 2 * L * np.interp(t, [0, .04, .12, .28, .5, .75, .88, .95, 1], [.06, .34, .68, .97, 1., .60, .26, .20, .20]) * np.interp(t, [0, .8, 1], [1, .8, .35]); w = np.sort([ice(u + q * L * math.cos(a), v + q * L * math.sin(a)) + h for q, h in zip(t, half)])[-3] - .005; w = max(w, max(ice(u + q * L * math.cos(a) - o * math.sin(a), v + q * L * math.sin(a) + o * math.cos(a)) for q in (lin(.05, 1.1, 16) if kind == 1 else lin(.92, 1.1, 4)) for o in ((-.10 * L, 0, .10 * L) if kind == 1 else (-.03, 0, .03))) + .0015)
    fish(b, f[0] + f[1] @ A([u, v, w]), f[1] @ A([math.cos(a), math.sin(a), 0]), f[1][:, 2], L, kind, seed, bend)
def weed(b, f, u, v, w, L_, ang, seed, n=5, mat=MOSS, sp=.5):
    """Strands of sea weed lying on a slab."""
    g = np.random.default_rng(seed)
    for i in range(n): a = ang + g.uniform(-sp, sp); q = lin(0, 1, 9); l = L_ * g.uniform(.6, 1.1); wv = .018 * np.sin(q * g.uniform(5, 9) + g.uniform(0, 6)); P = np.c_[u + q * l * math.cos(a) - wv * math.sin(a), v + q * l * math.sin(a) + wv * math.cos(a), w + .004 + .0035 * i + .006 * np.sin(q * 11 + i)] @ f[1].T + f[0]; sweep(b, P, .017 * g.uniform(.7, 1.2), .0022, f[1] @ A([-math.sin(a), math.cos(a), 0]), mat, seed % 97 + i, .3)
_pot = pot
def pot(b, p, h, r, mat, seed, kind="jar", n=16, **k): return _pot(b, p, h, r, mat, seed, kind, n, **dict(dict(ref=(-1, 0, 0)), **k))          # texture seam to the wall side (+Y), not to the street
def heap(b, x0, x1, y0, y1, z, r, kind, seed, layers=1, n=8, R=None, **k):
    """Fruit laid in rows, the next layer in the hollows. R turns the whole heap about its corner."""
    q = PBuf(); g = np.random.default_rng(seed); h = r * 1.55
    for l in range(layers):
        nx, ny = max(1, int((x1 - x0) / (2.06 * r)) - l), max(1, int((y1 - y0) / (2.06 * r)) - l); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        for i in range(nx):
            for j in range(ny): fruit(q, (cx + (i - (nx - 1) / 2) * 2.06 * r + g.uniform(-.06, .06) * r, cy + (j - (ny - 1) / 2) * 2.06 * r + g.uniform(-.06, .06) * r, z + r + l * h), r * g.uniform(.90, 1.0), kind, key_seed(seed, l, i, j), axis=(g.uniform(-1, 1), g.uniform(-1, 1), 1.4), n=n, stem=l == layers - 1, **k)
    b.merge(q if R is None else q.xform(*R))
def digit(b, ch, c, h, seed, w, mat=GLAZE, t=.062):
    """Figure drawn with a round brush line in relief on the plane w in front of the wall; c = centre, h = height."""
    arc = lambda cx, cz, rx, rz, a, e, n=11: [(cx + rx * math.cos(q), cz + rz * math.sin(q)) for q in lin(a, e, n)]
    S_ = {"1": [[(-.16, .30), (.02, .49)], [(.03, .50), (.03, 0), (.03, -.50)]], "3": [arc(-.02, .24, .27, .26, 2.6, -1.35), arc(-.02, -.24, .31, .26, 1.35, -2.6)], "6": [[(.20, .50), (-.10, .28), (-.27, -.02), (-.30, -.22)], arc(.0, -.22, .30, .28, math.pi, -math.pi, 19)], "7": [[(-.30, .48), (.0, .47), (.31, .48)], [(.31, .475), (.10, .05), (-.06, -.50)]], "2": [arc(-.0, .20, .29, .29, 2.9, -.45), [(.26, .07), (.02, -.20), (-.28, -.475)], [(-.28, -.48), (.0, -.47), (.32, -.48)]], "4": [[(.10, .50), (-.12, .12), (-.32, -.18)], [(-.32, -.18), (.0, -.175), (.33, -.18)], [(.13, .16), (.125, -.15), (.13, -.50)]], "5": [[(.27, .48), (.0, .47), (-.22, .48)], [(-.22, .48), (-.24, .28), (-.26, .08)], arc(-.01, -.17, .31, .32, 2.45, -2.5, 15)], "8": [arc(0, .25, .23, .24, -math.pi / 2, math.pi * 1.5, 19), arc(0, -.24, .30, .25, math.pi / 2, math.pi * 2.5, 19)], "9": [arc(.0, .22, .28, .27, 0, 2 * math.pi, 19), [(.28, .20), (.26, -.06), (.08, -.34), (-.20, -.50)]]}[ch]
    for i, l in enumerate(S_): P = A([(c[0] + x * h, -w, c[1] + z * h) for x, z in l]); q, k = lin(0, 1, max(9, 3 * len(P))), lin(0, 1, len(P)); tube(b, np.stack([np.interp(q, k, P[:, j]) for j in range(3)], 1), h * t * (1 - .35 * np.abs(2 * q - 1) ** 3), mat, 8, seed + i, grime=.3)

# ---------------------------------------------------------------- parts of the market fronts
def lites2(b, g, f, U, V, w, t, mat, seed, bar=.020, top=None, glass=PANE):
    """lites() with the panes in a buffer of their own. U, V = edges of the clear field and bar centres; top(u) = curved upper edge."""
    q = PBuf(); lites(q, f, U, V, w, t, mat, seed, bar, top, glass); split_to(q, b, g, {glass})
def split_to(q, b, g, names):
    """Faces of q whose material is in names go to g, all others to b."""
    V, F, U_, C, M = q.arrays()
    for k, m in enumerate(q.mats):
        s = M == k
        if not s.any(): continue
        f = F[s]; ix = np.unique(f[f >= 0]); mp = np.full(len(V), -1); mp[ix] = np.arange(len(ix)); (g if m in names else b).add(V[ix], np.where(f >= 0, mp[f], -1), U_[s], C[ix], m)
def girder(b, x0, x1, y, zc, h, w, seed, n=7, pitch=.17, mat=GIRON):
    """Riveted beam along the wall with web stiffeners."""
    P = np.c_[lin(x0, x1, n), np.full(n, y), np.full(n, zc)]; ibar(b, P, (0, 1, 0), h, w, seed, pitch=pitch, heads=(-1, 1), r=.009, mat=mat); f = mv(FR, w=-y + .006)
    for x in np.arange(x0 + .30, x1 - .2, .85): bx(b, f, x - .020, x + .020, zc - h / 2 + .015, zc + h / 2 - .015, -.002, .010, mat, seed + 5, "v", r=.002, grime=.5); [dbolt(b, P3(f, x, z, .010), f[1][:, 2], .0065, 5, mat) for z in (zc - h * .25, zc + h * .25)]
def poly3(b, P, t, mat, seed, up=None, **k):
    """Flat plate through points in space; `up` = side that shows, thickness goes the other way."""
    P = A(P, float); n = unit(np.cross(P[1] - P[0], P[2] - P[0])); n = n if up is None or n @ A(up, float) > 0 else -n; u = unit(P[1] - P[0]); v = np.cross(n, u); R = np.stack([u, v, n], 1); prism(b, ccw((P - P[0]) @ R[:, :2]), (P[0], R), t, mat, seed, **k); return P[0], R
def tri_sail(b, P, Q, S_, mat, seed, sag=.12, hollow=.07, n=17, m=14, cord=ROPE):
    """Three-cornered sun sail between the points P, Q and S_ with hollow edges, cords and rings."""
    P, Q, S_ = (A(p, float) for p in (P, Q, S_)); c = (P + Q + S_) / 3; G_ = np.zeros((n, m, 3)); L_ = lambda a, e, q: a + (e - a) * q[:, None] + (c - (a + e) / 2) * hollow * 2.2 * np.sin(np.pi * q)[:, None]; v = lin(0, .985, m); a_, e_, w_ = L_(P, S_, v), L_(Q, S_, v), lin(0, 1, n)
    for j in range(m): r = a_[j] + (e_[j] - a_[j]) * w_[:, None]; r = r + (c - (P + Q) / 2) * hollow * 2.2 * (np.sin(np.pi * w_) * (1 - v[j]) ** 2)[:, None]; r[:, 2] -= sag * np.sin(np.pi * w_) * np.sin(np.pi * min(1., v[j] * .92 + .06)) ** .8; G_[:, j] = r
    cloth(b, G_, mat, seed, up=(0, 0, 1)); [tube(b, e + (0, 0, .001), .007, cord, 6, 5) for e in (G_[:, 0], G_[0], G_[-1])]
    for p, q in ((P, G_[0, 0]), (Q, G_[-1, 0]), (S_, G_[n // 2, -1])): d = unit(c - p); ring(b, p + d * .022, .022, .0045, np.cross(d, (0, 0, 1)), BRASS, 5, 14, 6)
    return G_
def eye_bolt(b, p, d, seed, r=.017):
    """Ring on a wall plate at p, d = out of the wall."""
    p, d = A(p, float), unit(d); boss(b, [(0, .010), (.022, .010), (.030, .004), (.030, -.003)], p, d, 12, IRON, seed); rod(b, p, p + d * .034, .007, IRON, seed, 7); ring(b, p + d * (.034 + r), r, .0055, (1, 0, 0) if abs(d[0]) < .5 else (0, 1, 0), IRON, seed, 14, 6)
def pair_w(x0, x1): return (x1 - x0) / 2 - .006             # leaf of a pair in the light x0..x1
def cover_strip(b, WD, z0, z1, mat, seed, sg=1): T(b, *sorted((sg * (WD - .014), sg * (WD + .016))), z0, z1, -.001, .010, mat, seed, "v", LF, r=.003)
