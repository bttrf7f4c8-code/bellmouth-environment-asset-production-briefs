"""Shared parts of the courtyard (V4), coast-facing (V5) and repaired (V6) doors, windows and shutters. The first block holds helpers from Batch_022, the second the new ones."""
from kit_openings import *
from orra_trade_glaze import GLAZE, CREAMG
def iron_bars(b, f, U, V, w, seed, bar=.018, dp=.032, top=None, glass=GLASS, skip=(), pane=.018):
    """Iron glazing: slender bars, panes set in putty. U, V = edges of the clear field and bar centres; skip = (column, row) fields left open for a vent."""
    h = bar / 2; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); n, m = len(U) - 1, len(V) - 1
    for k, u in enumerate(U[1:-1]): bx(b, f, u - h, u + h, V[0] - .003, (top(u) + .010) if top else V[-1] + .003, w - dp, w, GIRON, s("v", k), "v", r=.002, grime=.5)
    for j, v in enumerate(V[1:-1]): [bx(b, f, U[i] + (h if i else -.003), U[i + 1] - (h if i < n - 1 else -.003), v - h, v + h, w - dp + .0015, w - .0015, GIRON, s("h", i, j), r=.002, grime=.5) for i in range(n)]
    for i in range(n):
        for j in range(m):
            if (i, j) in skip: continue
            a, c, d, e = U[i] + (h if i else 0), U[i + 1] - (h if i < n - 1 else 0), V[j] + (h if j else 0), V[j + 1] - (h if j < m - 1 else 0); P = [(a, d), (c, d)] + ([tuple(p) for p in under(top, a, c)[::-1]] if top and j == m - 1 else [(c, e), (a, e)]); light(b, f, P, w - pane + r.uniform(-.0006, .0006), GIRON, s("g", i, j), glass, s=.007, lap=.004)
def iron_frame_arc(ctx, W_, H_, R_, seed, fw=.042, dp=.055, set_=WSET, m=.020):
    """Iron window frame of flat bars with an arched head: returns the clear half width and the function of the clear upper edge."""
    b = ctx.b; f = wf(set_); s = lambda *k: key_seed(seed, *k); a, H, r_ = off_arc(W_, H_, R_, m); ai, Hi, ri = off_arc(W_, H_, R_, m + fw); zs = H - r_; z0 = WPT
    for q in (-1, 1): bx(b, f, *sorted((q * a, q * ai)), z0, zs, -dp, 0, GIRON, s("j", q), "v", r=.003, grime=.5)
    A, B_ = arch_pts(a, zs, r_, 0, 25), arch_pts(a, zs, r_, fw, 25); B_[0, 1] = B_[-1, 1] = zs; strip(b, f, A, B_, dp - .001, GIRON, s("ar"), -.0005); bx(b, f, -ai - .001, ai + .001, z0, z0 + fw, -dp + .001, -.001, GIRON, s("si"), r=.003, grime=.6)
    t = Buf(); bx(t, f, -a + .003, a - .003, z0 - .002, z0 + .014, -.010, .080, GIRON, s("sl"), r=.002, grime=.7); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .16 * np.clip(set_ - .004 - V[:, 1], 0, 1)]); b.merge(t)      # drip plate
    packing(b, W_, H_, .166, set_ + .075, s("pk"), R_, bottom=WPT); ctx.hull(f, -a, a, z0, zs, -dp, 0); ctx.hulls.append([tuple(P3(f, *p, w)) for p in arch_pts(a, zs, r_, 0, 9) for w in (0, -dp)]); return ai, arc_fn(ai, Hi - ri, ri), z0 + fw
def came(b, f, P, w, seed, h=.0085, t=.0075, mat=LEAD): sweep(b, [P3(f, *p, w) for p in P], h, t, f[1][:, 2], mat, seed, .5, bevel=.2)
def quarry(b, f, p, w, seed, glass=GLASS, tilt=.010):
    """One pane of a leaded light, leaning a little so that reflections break up."""
    p = ccw(p); r = np.random.default_rng(seed); tl = r.normal(0, tilt, 2); V = np.c_[p, w + (p - p.mean(0)) @ tl]; m = len(p); k = np.arange(1, m - 1); F = np.stack([0 * k, k, k + 1], 1); u = p / TILE_M[glass] + r.random(2); K = [0, 0, .1, r.random()]; b.add(V @ f[1].T + f[0], F, u[F], K, glass); b.add((V - (0, 0, .003)) @ f[1].T + f[0], F[:, ::-1], u[F[:, ::-1]], K, glass)
def lead_frame(ctx, W_, H_, R_, seed, fw=.055, dep=.085):
    b = ctx.b; f = wf(); a, H, r_ = off_arc(W_, H_, R_, WPL); jambs(b, f, a, H, fw, dep, TIMBER, seed, r_, z0=WPT); packing(b, W_, H_, .166, WSET + dep - .007, key_seed(seed, "pk"), R_, bottom=WPT); t = Buf(); tb(t, f, -a + .003, a - .003, WPT, WPT + .070, -dep - .010, .085, TIMBER, key_seed(seed, "si"), checks=1, step=.2, r=.008, grime=.65, moss=.1); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .22 * np.clip(WSET - .01 - V[:, 1], 0, 1) * (V[:, 2] > WPT + .035)]); b.merge(t)
    ctx.hull(f, -a, a, WPT, H - r_, -dep, 0); ctx.hulls.append([tuple(P3(f, *p, w)) for p in arch_pts(a, H - r_, r_, 0, 9) for w in (0, -dep)]); return f, off_arc(W_, H_, R_, WPL + fw), WPT + .070
def hung_sash(ctx, W_, z0, z1, sg, mat, seed, cols=1, rows=2, zs=None, t=.034, st=.040):
    """Casement on side hinges, opens outwards. Pivot on the hinge line, 6 mm in front of its street face; sg = +1 when it reaches towards +X."""
    b = ctx.b; f = LF; u = sorted((sg * .003, sg * W_)); sash(b, f, *u, z0, z1, 0, mat, seed, st=st, rt=st, rb=st + .010, cols=cols, rows=rows, t=t); H = z1 - z0; knuckles(b, zs or (z0 + H * .16, z0 + H * .84 - .05), 3, h=.05, r=.0065, sg=sg); g = back(f, t); x = -sg * (W_ - st / 2)
    zc = (z0 + z1) / 2; bx(b, g, x - .011, x + .011, zc - .040, zc + .040, -.001, .0035, BRASS, 4, "v", r=.001); sweep(b, [P3(g, x, zc, .003), P3(g, x, zc, .020), P3(g, x + sg * .010, zc - .016, .026), P3(g, x + sg * .012, zc - .070, .025)], .010, .008, g[1][:, 0], BRASS, 5, .4, bevel=.2); ctx.hbox(*u, .006, .006 + t, z0, z1)
def leaded(b, f, region, cells, w, seed, border=False):
    """Leaded light: cells = [(convex polygon, glass)], cut to the convex region, with lead cames along every inner edge."""
    region = ccw(region); done_ = set(); E = [(p, q) for p, q in zip(region, np.roll(region, -1, 0))]
    for k, (c, gls) in enumerate(cells):
        p = ccw(c)
        for e0, e1 in E:
            d = e1 - e0; p = clip_poly(p, (d[1], -d[0]), d[1] * e0[0] - d[0] * e0[1]) if p is not None and len(p) > 2 else None
        if p is None or len(p) < 3 or poly_area(ccw(p)) < 4e-5: continue
        quarry(b, f, p, w, key_seed(seed, "q", k), gls); c = ccw(c)
        for a0, a1 in zip(c, np.roll(c, -1, 0)):            # stretch of this edge inside the region
            t0, t1, d = 0., 1., a1 - a0
            for e0, e1 in E:
                g = e1 - e0; n = np.array([-g[1], g[0]]); num, den = n @ (e0 - a0), n @ d
                if abs(den) < 1e-12: t1 = -1. if num > 1e-6 else t1
                elif den > 0: t0 = max(t0, num / den)
                else: t1 = min(t1, num / den)
            if (t1 - t0) * np.linalg.norm(d) < .006: continue
            q0, q1 = a0 + d * t0, a0 + d * t1; key = tuple(np.round((q0 + q1) / 2 / .004).astype(int))
            if key in done_ or any((key[0] + i, key[1] + j) in done_ for i in (-1, 0, 1) for j in (-1, 0, 1)): continue
            done_.add(key); came(b, f, [tuple(q0), tuple(q1)], w - .001 + .0004 * (len(done_) % 3), 5 + len(done_) % 90)
def twist(b, p0, p1, s, turns, mat=GIRON, seed=0, plain=.16, n=9):
    """Square bar, twisted in its middle part, plain at both ends."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); B = basis(p1 - p0); q = np.r_[0, np.linspace(plain, 1 - plain, max(4, int(turns * n))), 1]; a = np.interp(q, [0, plain, 1 - plain, 1], [0, 0, turns * 2 * math.pi, turns * 2 * math.pi]) + math.pi / 4; loft_out(b, [[p0 + (p1 - p0) * t + (B[:, 0] * math.cos(e + k * math.pi / 2) + B[:, 1] * math.sin(e + k * math.pi / 2)) * s / math.sqrt(2) for k in range(4)] for t, e in zip(q, a)], mat, seed, .5)
def plants(b, x0, x1, y0, y1, z, seed, n=8, R_=.10, size=.032, flowers=16, tall=.17, mat=P_CREAM):
    """Low bushes with small pale blossoms on stalks."""
    r = np.random.default_rng(seed)
    for k, x in enumerate(np.linspace(x0, x1, n) if n > 1 else [(x0 + x1) / 2]): leaf_blob(b, (x, r.uniform(y0, y1), z), 44, key_seed(seed, "l", k), R_ * r.uniform(.85, 1.2), size, .9, shade=r.uniform(.25, .75), ymax=-.003)
    for k in range(flowers): p = np.array([r.uniform(x0, x1), r.uniform(y0, y1), z]); t = p + (r.normal(0, .022), r.normal(-.012, .018), tall * r.uniform(.7, 1.15)); tube(b, [p, (p + t) / 2 + (r.normal(0, .006), 0, 0), t], .0017, MOSS, 5, k, caps=False); leaf_blob(b, t, 5, key_seed(seed, "f", k), .010, .016, .5, mat, .6, -.003)

# ---------------------------------------------------------------- new shared parts of this batch
W_LILAC = tint_instance(PAINT, "Wisteria", (.30, .255, .42), True)
LS = lambda sg: (lambda a, c: sorted((sg * a, sg * c)))
PV, OPEN = WPIV, [("opening", (0, 0, 0), (0, 1, 0))]
def boarded(b, f, sg, W_, z0, H, t, mat, seed, lo=.11, hi=.17, ledges=(), braces=(), lt=.028, top=None, e=.004, lmat=None, fix=True):
    """Leaf of upright boards from the hinge line (u = 0) towards sg, with ledges and braces on the back. ledges = [(height, width)], braces = [(u0, z0, u1, z1)]."""
    u = LS(sg); s = lambda *k: key_seed(seed, *k); lm = lmat or mat; fn = (lambda q: top(abs(q))) if top else (lambda q: H); xs = cut_planks(b, f, *u(e, W_), z0, fn, -t, 0, s("p"), lo, hi, mat=mat, checks=0, grime=.5); core_sheet(b, f, *u(e + .003, W_ - .003), z0 + .008, H - .010 if not top else z0 + .5, -t * .42, mat)
    for k, (z, h) in enumerate(ledges):
        T(b, *u(.034, W_ - .030), z - h / 2, z + h / 2, -t - lt, -t + .002, lm, s("l", k), "u", f, r=.007, wear=.003)
        if fix:
            for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])): [dnail(b, P3(f, (a + c) / 2 + d, z + d * .5, -.0004), f[1][:, 2], .0068, 3 + i) for d in (-.022, .022)]
    for k, (a, za, c, zc) in enumerate(braces): ts(b, P3(f, sg * a, za, -t - lt / 2 - .001), P3(f, sg * c, zc, -t - lt / 2 - .001), lt - .003, .085, lm, s("br", k), up=(0, 0, 1), checks=0, r=.006)
    return xs
def framed(b, f, sg, W_, z0, H, t, mat, seed, st=.085, rails=(), top=None, e=.003):
    """Two stiles and rails. rails = [(z0, z1)], the first and last close the leaf. Returns the clear width (u0, u1)."""
    u = LS(sg); s = lambda *k: key_seed(seed, *k)
    for k, (a, c) in enumerate(((e, e + st), (W_ - st, W_))): (cut_planks(b, f, *u(a, c), z0, lambda q: top(abs(q)), -t, 0, s("s", k), 1, 2, mat=mat, checks=0, groove=0) if top else T(b, *u(a, c), z0, H, -t, 0, mat, s("s", k), "v", f, wear=.003))
    a, c = u(e + st, W_ - st); [T(b, a - .006, c + .006, *q, -t + .0015, -.0015, mat, s("r", k), "u", f, wear=.003) for k, q in enumerate(rails)]
    return a, c
def fielded(b, f, t, a, c, z0, z1, mat, seed, deep=.012, bev=.045):
    """Raised panel in both faces of a framed leaf."""
    for g, q in ((f, 1), (back(f, t), -1)): c0, c1 = sorted((q * a, q * c)); panel(b, g, c0 - .004, c1 + .004, z0 - .004, z1 + .004, -deep, mat, key_seed(seed, q), bev=bev, rise=.008, depth=t / 2 - deep + .001); mould(b, g, c0, c1, z0, z1, -deep + .005, mat, key_seed(seed, "m", q), .011)
def strap(b, f, sg, L_, zs, seed, h=.045, r=.0095, n=4):
    """Forged strap hinges on the street face; the knuckle sits on the hinge line."""
    for k, z in enumerate(zs): strap_hinge(b, f, 0, z, L_, 0, key_seed(seed, k) % 991, r, h, sg, n)
def tile_run(b, f, pts, size, seed, mats=(CREAMG, GLAZE), pick=lambda i: 0, t=.012, w=.0, ang=None, gap=.003):
    """Glazed wall tiles centred on pts (u, v) in the frame f, standing t in front of w, with slightly uneven faces."""
    r = np.random.default_rng(seed); by = {}
    for i, p in enumerate(pts): by.setdefault(pick(i), []).append((p, 0. if ang is None else ang[i], size if np.ndim(size[0]) == 0 else size[i]))
    for m, q in by.items():
        S_ = np.array([(a - gap, c - gap, t + .004) for _, _, (a, c) in q]); C_ = np.array([P3(f, *p, w + t / 2 - .002 + r.uniform(-.0008, .0008)) for p, _, _ in q]); R_ = np.array([f[1] @ rot("z", a) @ rot("x", r.normal(0, .006)) @ rot("y", r.normal(0, .006)) for _, a, _ in q]); lobox(b, S_, C_, R_, mats[m], key_seed(seed, m), jit=.0006, grime=.35)
def tile_band(b, W_, H, seed, bw=.146, tl=.146, rise=0., mats=(CREAMG, GLAZE), pick=None, ctx=None):
    """Tiles round an opening on the wall face, on a bed of mortar; for openings without a stone surround."""
    pick = pick or (lambda i: int(i % 3 == 0)); a = W_ / 2 - .004; zs = H - rise; n = int(round(zs / tl)); h = zs / n; bed = .010
    for q in (-1, 1): bx(b, FR, *sorted((q * (a - .001), q * (a + bw + .012))), -.002, zs + (bw + .012 if not rise else 0), -.004, bed, PLASTER, seed + q, "v", r=.003, grime=.6); tile_run(b, FR, [(q * (a + bw / 2 + .002), h * (k + .5)) for k in range(n)], (bw, h), key_seed(seed, "j", q), mats, pick, w=bed - .003)
    if not rise: m = int(round(2 * a / tl)); d = 2 * a / m; bx(b, FR, -a + .001, a - .001, H - .001, H + bw + .012, -.0035, bed - .0004, PLASTER, seed + 5, r=.003, grime=.6); tile_run(b, FR, [(-a + d * (k + .5), H + bw / 2 + .002) for k in range(m)], (d, bw), key_seed(seed, "h"), mats, pick, w=bed - .0032); tile_run(b, FR, [(q * (a + bw / 2 + .002), H + bw / 2 + .002) for q in (-1, 1)], (bw, bw), key_seed(seed, "c"), mats, lambda i: 1, w=bed - .003)
    else:
        P = arch_pts(W_ / 2, zs, rise, .004, 61); O_ = arch_pts(W_ / 2, zs, rise, -bw - .012, 61); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; k_ = int(round(s_[-1] / tl)); strip(b, FR, O_, P, bed + .004, PLASTER, seed + 5, bed - .0004, .6); q_ = np.linspace(0, s_[-1], k_ + 1); X = lambda A_, s: np.array([np.interp(s, s_, A_[:, 0]), np.interp(s, s_, A_[:, 1])]); E = arch_pts(W_ / 2, zs, rise, -bw, 61); I_ = arch_pts(W_ / 2, zs, rise, .002, 61); r = np.random.default_rng(seed)
        for i in range(k_): g = .0016; c = [X(I_, q_[i] + g), X(I_, q_[i + 1] - g), X(E, q_[i + 1] - g), X(E, q_[i] + g)]; prism(b, ccw(c), (P3(FR, 0, 0, bed + .009 + r.uniform(-.0008, .0008)), FR[1]), .012, mats[pick(i)], key_seed(seed, "v", i), grime=.35)
    if ctx is not None: [ctx.hbox(*sorted((q * a, q * (a + bw))), -.02, 0, 0, zs) for q in (-1, 1)]
def tile_reveal(b, W_, H, seed, d0=.0, d1=.10, rise=0., mat=CREAMG, tl=.146):
    """Tiles on the reveal in front of the frame."""
    n = int(round((H - rise) / tl)); h = (H - rise) / n; bw = d1 - d0 - .004
    for q in (-1, 1): f = frame((q * W_ / 2, 0, 0), (-q, 0, 0)); sg = f[1][1, 0]; tile_run(b, f, [(sg * (d0 + d1) / 2, h * (k + .5)) for k in range(n)], (bw, h), key_seed(seed, "r", q), (mat, GLAZE), lambda i: int(i % 5 == 2), t=.007, w=-.003)
    if not rise: m = int(round(W_ / tl)); d = (W_ - .012) / m; f = (np.array([0, 0, H]), np.stack([(1., 0, 0), (0, 1., 0), (0, 0, 1.)], 1) @ np.diag([1., -1, -1])); tile_run(b, f, [(-W_ / 2 + .006 + d * (k + .5), -(d0 + d1) / 2) for k in range(m)], (d, bw), key_seed(seed, "rh"), (mat, GLAZE), lambda i: int(i % 5 == 2), t=.007, w=-.003)
def vine(b, P, seed, r0=.016, n=26, size=.055, R_=.11, bloom=0, mat=MOSS, bmat=None, ymax=-.004, hang=.22):
    """Climber: woody stem along P with leaf clusters and, on request, hanging blossom clusters."""
    P = np.asarray(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; r = np.random.default_rng(seed); q = np.linspace(0, s[-1], max(6, int(s[-1] / .09))); X = np.stack([np.interp(q, s, P[:, k]) for k in range(3)], 1); X[1:-1] += r.normal(0, .010, (len(X) - 2, 3)) * (1, .5, 1); X[:, 1] = np.minimum(X[:, 1], ymax - r0 * .9); tube(b, X, np.linspace(r0, r0 * .35, len(X)), TIMBER, 7, seed, grime=.6)
    for k in range(n): i = r.integers(1, len(X)); p = X[i] + (r.normal(0, .035), -abs(r.normal(.01, .02)), r.normal(0, .035)); leaf_blob(b, p, 16, key_seed(seed, "l", k), R_ * r.uniform(.7, 1.15), size, .8, mat, r.uniform(.3, .8), ymax)
    for k in range(bloom):
        i = r.integers(len(X) // 3, len(X)); p = X[i] + (r.normal(0, .06), -.035 - abs(r.normal(0, .015)), -.02)
        for j in range(7): leaf_blob(b, p - (0, 0, hang * j / 7), 6, key_seed(seed, "b", k, j), .034 * (1 - j / 9), .026, .3, bmat or P_CREAM, .55, ymax)
def seal_rope(b, f, P, seed, r=.0085, mat=ROPE): tube(b, [P3(f, *p) for p in P], r, mat, 7, seed, grime=.6)
def drip_hood(b, f, x0, x1, z, dep, seed, mat=LEAD, fall=.22, t=.004, up=.09, n=9):
    """Sheet hood over an opening: upstand on the wall, slope, rolled front edge, closed cheeks."""
    X = np.linspace(x0, x1, n); r = np.random.default_rng(seed); prof = [(.002, z + up), (.006, z + .004), (dep * .5, z - dep * .5 * fall), (dep, z - dep * fall), (dep + .004, z - dep * fall - .022)]; G = np.array([[P3(f, x, zz + r.normal(0, .0012), w) for w, zz in prof] for x in X]); skin(b, G[:, ::-1], mat, seed, t, grime=.5, swap=True); rod(b, P3(f, x0 - .002, z - dep * fall - .022, dep + .002), P3(f, x1 + .002, z - dep * fall - .022, dep + .002), .0065, mat, seed, 8)
    for q, x in ((-1, x0), (1, x1)): flat(b, (P3(f, x + (0 if q > 0 else t), 0, 0), np.stack([f[1][:, 2], f[1][:, 1], -f[1][:, 0]], 1)), [(.0, z + .010), (.0, z - dep * fall - .020), (dep, z - dep * fall - .020), (dep, z - dep * fall + .003), (dep * .5, z - dep * .5 * fall + .003)], .0, t, mat, seed + q)
def old_new(seed, n, new, old, share=.3): r = np.random.default_rng(seed); return [new if v < share else old for v in r.random(n)]
def scarf(b, f, u0, u1, zc, w0, w1, m_low, m_up, seed, z0, z1, L_=.20):
    """Post of two pieces joined with a slanting scarf at zc: lower piece m_low, upper piece m_up, two pegs."""
    a, c = u0, u1; [prism(b, ccw(p), (f[0] + f[1][:, 2] * w1, f[1]), w1 - w0, m, key_seed(seed, k), math.pi / 2, grime=.5) for k, (p, m) in enumerate((([(a, z0), (c, z0), (c, zc - L_ / 2), (a, zc + L_ / 2)], m_low), ([(a, zc + L_ / 2 + .0016), (c, zc - L_ / 2 + .0016), (c, z1), (a, z1)], m_up)))]
    [peg(b, P3(f, (a + c) / 2 + d, zc + e, w1 - .001), f[1][:, 2], seed, .008) for d, e in ((-(c - a) * .22, .012), ((c - a) * .22, -.012))]
def angle_iron(b, f, u, v, su, sv, seed, L_=.13, h=.024, t=.004, w=0., mat=IRON):
    """Flat iron corner brace with screws."""
    flat(b, f, [(u, v), (u + su * L_, v), (u + su * L_, v + sv * h), (u + su * h, v + sv * h), (u + su * h, v + sv * L_), (u, v + sv * L_)], w + t, t, mat, seed); [dnail(b, P3(f, u + su * a, v + sv * c, w + t), f[1][:, 2], .0045, 3) for a, c in ((h / 2, h / 2), (L_ * .55, h / 2), (L_ * .9, h / 2), (h / 2, L_ * .55), (h / 2, L_ * .9))]
