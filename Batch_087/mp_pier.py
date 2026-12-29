"""Old timber pier of the market picture. It fits the footbridge ORRA-1115_TrestleWalk of Batch_072: same deck height, width, cap height and length of 5 m. Runs along +X, z = 0 is the deck.

Harbour datum: high water -0.90, low water -2.40, sea bed -4.0."""
from mp_fish import *
from orra_core import blob
CAT = "Roads, stairs, bridges and paths"
OLD = tint_instance(TIMBER, "PierGrey", (.60, .63, .66)); WETT = tint_instance(TIMBER, "PileDark", (.34, .335, .30)); [core.TILE_M.setdefault(k, TILE_M[TIMBER]) for k in (OLD, WETT)]
LS, ZB, ZC, YR = 5.0, -.055, -.325, 1.62
K = dict(step=(.14, .06, .06), r=.010, amp=.004, chips=.010, grime=.62)
def hull_of(p0, p1, w, h): return bar_hull(A(p0, float), A(p1, float), w, h)
def tone(b, seed, lo=.25, hi=.75):
    """The part added last gets its own brightness."""
    b.C[-1][:, 3] = np.random.default_rng(seed).uniform(lo, hi); return b
def deck(b, seed, x0=0., x1=LS, broken=()):
    """Worn cross boards: uneven ends, a few set a little higher, gaps that let the light through."""
    g = np.random.default_rng(seed); n = int(round((x1 - x0) / .205)); w = g.uniform(.17, .24, n); w *= (x1 - x0) / w.sum(); x = x0
    for i, q in enumerate(w):
        gap = g.uniform(.010, .022); a, c = x + gap / 2, x + q - gap / 2; x += q; e0, e1 = 1.73 + g.uniform(-.05, .05), 1.73 + g.uniform(-.05, .05); dz = g.uniform(-.005, .003); t = .050
        if i in broken: e1 = -.35 + g.uniform(-.05, .05)                                   # a short length and a paler new one beside it
        beam(b, ((a + c) / 2, -e0, -t / 2 + dz), ((a + c) / 2, e1, -t / 2 + dz + g.uniform(-.004, .004)), c - a, t, OLD, key_seed(seed, i), up=Z, **{**K, "step": (.22, .06, .05), "moss": .10}); tone(b, key_seed(seed, "t", i), .18, .82)
        if i in broken: beam(b, ((a + c) / 2, e1 + .012, -t / 2 + dz), ((a + c) / 2, 1.70, -t / 2 + dz), c - a - .012, t, OLD, key_seed(seed, "n", i), up=Z, **{**K, "grime": .2}); tone(b, 1, .97, 1.)
        for y in (-1.38, -.46, .46, 1.38): nails(b, [((a + c) / 2 + s * (c - a) * .27, y + g.uniform(-.015, .015), dz + .001) for s in (-1, 1)], Z, .008, key_seed(seed, "nl", i, y), IRON)
def stringers(b, seed, x0=0., x1=LS):
    for y in (-1.38, -.46, .46, 1.38): beam(b, (x0 + .003, y, (ZC - .049) / 2), (x1 - .003, y, (ZC - .049) / 2), .19, -.051 - ZC, OLD, key_seed(seed, y), up=Z, **{**K, "moss": .2, "step": (.25, .06, .07)})
def railing(b, seed, s, posts, x0=0., x1=LS, split=False):
    """Thick square posts bolted to the outer stringer, one heavy rail near their heads, one plank half way down."""
    g = np.random.default_rng(seed)
    for i, x in enumerate(posts):
        t = g.uniform(-.018, .018, 2); h = 1.17 + g.uniform(-.03, .05); beam(b, (x, s * YR, -.42), (x + t[0], s * YR + t[1], h), .145, .145, OLD, key_seed(seed, "p", i), up=X, **{**K, "r": .014, "chips": .018, "moss": .12}); tone(b, key_seed(seed, "pt", i)); [bolt(b, (x, s * (YR + .075), z), (0, s, 0), .017, key_seed(seed, i, z)) for z in (-.14, -.28)]
    yi = s * (YR - .096)                                                                       # rails let 1 to 2 cm into the walking side of the posts, which lean a little
    ends = [x0 + .004, 2.5 + .30, x1 - .004] if split else [x0 + .004, x1 - .004]
    for a, c in zip(ends[:-1], ends[1:]): beam(b, (a, yi, .985), (c - (.006 if split else 0), yi, .985 + g.uniform(-.006, .006)), .15, .080, OLD, key_seed(seed, "r", a), up=Y, **{**K, "r": .012}); tone(b, key_seed(seed, "rt", a))
    beam(b, (x0 + .004, yi + s * .012, .52), (x1 - .004, yi + s * .012, .52 + g.uniform(-.008, .008)), .135, .052, OLD, key_seed(seed, "m"), up=Y, **K); tone(b, key_seed(seed, "mt")); [bolt(b, (x, yi - s * d, z), (0, -s, 0), .014, key_seed(seed, "b", i, z)) for i, x in enumerate(posts) for z, d in ((.985, .040), (.52, .014))]
    return [box_hull(x0, x1, *sorted((s * 1.48, s * 1.70)), -.05, 1.12)]
CN = [("start", (0, 0, 0), (-1, 0, 0)), ("end", (LS, 0, 0), (1, 0, 0))]
def _span(seed, mended):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); deck(b, s("d"), broken=(6, 15) if mended else ()); stringers(b, s("s")); H = [box_hull(0, LS, -1.72, 1.72, ZC, 0)]
    for e in (-1, 1): H += railing(b, s("r", e), e, (1.25, 3.75), split=mended and e < 0)
    if mended:                                                                                 # splint and rope over the joint of the broken rail
        beam(b, (2.35, -1.470, .985), (3.25, -1.470, .985), .115, .030, OLD, s("sp"), up=Y, **{**K, "grime": .25}); tone(b, 2, .95, 1.); [wrap(b, (x, -1.510, .985), X, .092, .0085, 5.2, .0185, s("w", x)) for x in (2.46, 3.14)]
    b.lay_uv() if hasattr(b, "lay_uv") else None
    return res(b, H, pivot="start of the span on the centre line, z = 0 on the deck; runs along +X", connections=CN, module=(LS, 0, 0), view=dict(az=-58, eye=1.65, ground_z=ZC - .1, fill=1.0, ground=False), close=dict(at=(2.6, -1.4, .55), dist=1.9, az=-118, pitch=20), notes=("Mended span: two boards pieced together with new timber, the left-hand rail splinted and bound with rope. " if mended else "Span of the old pier: uneven grey boards, thick square posts, heavy hand rail. ") + "5 m long, 2.97 m clear between the rails. Stand a bent under every joint. Same height, width and length as ORRA-1115_TrestleWalk_Span5m of Batch_072, so both kinds join; turn every second span by 180 degrees.")
def span(seed): return _span(seed, False)
def span_mended(seed): return _span(seed, True)

# ------------------------------------------------------------------ bents with weed
def pile_(b, p0, p1, r, seed, n=20):
    """Driven trunk, not quite straight, worn thin between the tides. Returns the point and the radius at a height."""
    g = np.random.default_rng(seed); p0, p1 = A(p0, float), A(p1, float); L = p1[2] - p0[2]; m = int(L / .11); t = np.linspace(0, 1, m); z = p0[2] + L * t; ph = g.uniform(0, 6.283, 4); ax = p0 + (p1 - p0) * t[:, None]; ax[:, 0] += .020 * np.sin(z * 1.1 + ph[0]) * np.sin(np.pi * t); ax[:, 1] += .020 * np.sin(z * .9 + ph[1]) * np.sin(np.pi * t); R = r * (1.06 - .10 * t) * (1 - .13 * np.exp(-((z + 1.45) / .55) ** 2)); a = np.arange(n) * 2 * np.pi / n
    chk = sum(np.exp(-(((a[None] - g.uniform(0, 6.283) - .10 * z[:, None] + np.pi) % (2 * np.pi) - np.pi) / .10) ** 2) for _ in range(3)) * .035; rr = R[:, None] * (1 + .035 * np.sin(3 * a + ph[2] + .3 * z[:, None]) + .02 * np.sin(5 * a + ph[3] - .4 * z[:, None])) * (1 - chk)
    V = np.stack([ax[:, :1] + rr * np.cos(a), ax[:, 1:2] + rr * np.sin(a), np.broadcast_to(z[:, None], rr.shape)], -1); I = np.arange(m * n).reshape(m, n); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4); T = TILE_M[WETT]; u = np.broadcast_to(np.arange(n + 1) * 2 * np.pi * r / n, (m, n + 1)); w = np.broadcast_to(z[:, None], (m, n + 1)); G = np.stack([w, u], -1) / T; UV = np.stack([G[:-1, :-1], G[:-1, 1:], G[1:, 1:], G[1:, :-1]], 2).reshape(-1, 4, 2)
    wet = sstep(-.7, -1.5, V[..., 2]).ravel(); C = np.stack([.75 * wet, wet * (.30 + .45 * noise3(V.reshape(-1, 3) * 4, 5)), .55 + 0 * wet, .35 + 0 * wet + .2 * g.random()], 1); b.add(V.reshape(-1, 3), F, UV, C, WETT)
    for k, up in ((m - 1, 1), (0, 0)): P = V[k]; c = len(P); q = np.vstack([P, P.mean(0)[None]]); i = np.arange(c); f = np.stack([i, np.roll(i, -1), np.full(c, c)], 1); f = f if up else f[:, ::-1]; f = np.c_[f, np.full(c, -1)]; uv = q[:, :2] / T; b.add(q, f, uv[np.where(f >= 0, f, f[:, :1])], np.tile(A([.1 + .6 * (1 - up), 0, .6, .5], float), (c + 1, 1)), WETT)
    return lambda h: (A([np.interp(h, z, ax[:, 0]), np.interp(h, z, ax[:, 1]), h]), float(np.interp(h, z, R)))
def straps(b, P, N, L, W, seed, bulge=.05, m=6):
    """Hanging fronds: flat ribbons rooted at P on faces with normals N; both sides are modelled. One quarter of the picture across a ribbon."""
    P, N = A(P, float), A(N, float); n = len(P); g = np.random.default_rng(seed); L, W = np.broadcast_to(L, n) * g.uniform(.6, 1.3, n), np.broadcast_to(W, n) * g.uniform(.7, 1.3, n); t = np.linspace(0, 1, m); S = np.cross(N, [0, 0, 1.]); S /= np.maximum(np.linalg.norm(S, axis=1), 1e-6)[:, None]
    dr = g.uniform(-.30, .30, n)[:, None] * t ** 1.4 + .10 * np.sin(t * 7 + g.uniform(0, 6, n)[:, None]) * t; out = .004 + bulge * np.sin(np.pi * np.minimum(t * 1.05, 1)) * g.uniform(.3, 1.5, n)[:, None]; D = P[:, None] + N[:, None] * out[..., None] + S[:, None] * (dr * L[:, None])[..., None] - A([0, 0, 1.]) * (t * L[:, None])[..., None]
    w = W[:, None] * np.interp(t, [0, .2, .6, .88, 1], [.55, 1., .95, .72, .18]) / 2; tw = g.uniform(-.8, .8, n)[:, None] * t; Q = S[:, None] * np.cos(tw)[..., None] + N[:, None] * np.sin(tw)[..., None]; V = np.stack([D - Q * w[..., None], D + Q * w[..., None]], 2).reshape(-1, 3); i, k = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(m - 1), indexing="ij")]; a = i * m * 2 + k * 2; F = np.stack([a, a + 2, a + 3, a + 1], 1); q4 = g.integers(0, 4, n) / 4; v0 = g.random(n); tl = np.outer(L, t) / .20
    uv = lambda kk, s: np.stack([q4[i] + (.02 + .21 * s), v0[i] + tl[i, kk]], 1); U = np.stack([uv(k, 0), uv(k + 1, 0), uv(k + 1, 1), uv(k, 1)], 1); C = np.zeros((len(V), 4)); C[:, 0] = .55; C[:, 2] = .15; C[:, 3] = np.repeat(g.random(n), m * 2); return both_sides(b, V, F, U, C, WRACK)
def sleeve(b, at, z0, z1, seed, n=26, thick=.045, top=-.7):
    """Matted weed that grips the pile: a bumpy sleeve under the hanging fronds, its rims run out on the wood."""
    m = max(6, int((z1 - z0) / .055)); z = np.linspace(z0, z1, m); a = np.arange(n) * 2 * np.pi / n; g = np.random.default_rng(seed); ph = g.uniform(0, 6.283, 3); V = np.zeros((m, n, 3)); e = np.minimum(np.linspace(0, 1, m) / .16, (1 - np.linspace(0, 1, m)) / .22).clip(0, 1) ** .7
    for i, h in enumerate(z): c, r = at(h); q = np.stack([np.cos(a) * 3, np.sin(a) * 3, 0 * a + h * 5], 1); d = r - .012 + (thick * (1 + .8 * noise3(q * 1.3, seed % 97)) + .016 * noise3(q * 5, 7)) * e[i]; zz = h + (.17 * np.sin(2 * a + ph[0]) + .11 * np.sin(5 * a + ph[1]) + .05 * np.sin(11 * a + ph[2])) * (min(1.5, max(0., top - .03 - h) / .33) if i > m / 2 else 1.); V[i] = np.stack([c[0] + d * np.cos(a), c[1] + d * np.sin(a), zz], 1)
    I = np.arange(m * n).reshape(m, n); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4); u = np.linspace(0, 6, n + 1); G = np.stack(np.broadcast_arrays(u[None], z[:, None] / .20), -1); UV = np.stack([G[:-1, :-1], G[:-1, 1:], G[1:, 1:], G[1:, :-1]], 2).reshape(-1, 4, 2); b.add(V.reshape(-1, 3), F, UV, np.tile(A([.6, 0, .6, .15], float), (m * n, 1)), WRACK)
def weeds(b, at, seed, z0=-2.85, z1=-1.50, n=210, top=-.7):
    """Matted sleeve with a ragged rim, fronds over it, loose tufts above and below, a crust of barnacles. Nothing grows above top, the height where the pile ends or stays dry."""
    g = np.random.default_rng(seed); sleeve(b, at, z0, z1, seed, top=top); P, N = [], []; tuft_ = [(g.uniform(0, 6.283), g.uniform(z1, z1 + .42)) for _ in range(7)] + [(g.uniform(0, 6.283), g.uniform(z0 - .5, z0 + .1)) for _ in range(8)]
    for i in range(n):
        if i % 3 == 0: q, h = tuft_[int(g.integers(len(tuft_)))]; h = min(h + g.normal(0, .04), top - .03); q += g.normal(0, .28); c, r = at(h); d = A([math.cos(q), math.sin(q), 0]); P.append(c + d * (r + .004)); N.append(d); continue
        h = min(g.uniform(z0 + .10, z1 + .12), top - .03)
        q = g.uniform(0, 6.283); c, r = at(h); d = A([math.cos(q), math.sin(q), 0]); P.append(c + d * (r + .018)); N.append(d)
    straps(b, P, N, .40, .055, key_seed(seed, "f"), .07); P = []
    for i in range(46): h = z1 + abs(g.normal(0, .22)); h = h if h < top - .02 else g.uniform(min(z1, top - .25), top - .02); q = g.uniform(0, 6.283); c, r = at(h); d = A([math.cos(q), math.sin(q), 0]); P.append((c + d * r * .985, d))
    for i, (p, d) in enumerate(P): k = g.uniform(.008, .017); lathe(b, [(k * 1.15, -.004), (k * .55, k * .9), (k * .30, k * .55), (0, k * .5)], p, d, 6, LIME, key_seed(seed, "b", i), closed=False, grime=.25)
def cap(b, seed):
    for x in (-.135, .135): beam(b, (x, -2.02, ZC - .17), (x, 2.02, ZC - .17), .135, .335, OLD, key_seed(seed, x), up=Z, **{**K, "moss": .25, "chips": .02, "r": .014, "step": (.22, .07, .08)}); tone(b, key_seed(seed, "t", x), .2, .6)
def brace(b, p, q, seed, w=.085, h=.20): beam(b, p, q, h, w, WETT, seed, up=X if abs(q[0] - p[0]) < .3 else Y, **{**K, "moss": .35, "wet": .35, "chips": .018, "step": (.22, .06, .06)}); return hull_of(p, q, w * 1.2, h * 1.1)
LEGS = ((-1.42, -.115), (0., .0), (1.42, .115))
def _bent(seed, raked):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = [box_hull(-.21, .21, -2.02, 2.02, ZC - .34, ZC)]; cap(b, s("c")); at = []
    for y, bt in LEGS: p1, p0 = (0, y, ZC - .345), (0, y + bt * 4.86, -5.2); at.append(pile_(b, p0, p1, .185, s("p", y))); weeds(b, at[-1], s("w", y)); H.append(hull_of(p0, p1, .36, .36))
    for e, x in ((1, .215), (-1, -.215)):                                                        # crossed braces, one on each face
        p, q = at[0 if e > 0 else 2](-2.75)[0], at[2 if e > 0 else 0](-.98)[0]; H.append(brace(b, (x, p[1] - e * .16, p[2] - .05), (x, q[1] + e * .20, q[2] + .06), s("x", e))); [bolt(b, (x + math.copysign(.044, x), c[1], c[2]), (math.copysign(1, x), 0, 0), .024, s("bo", e, i)) for i, c in enumerate((p, q))]
    if raked:                                                                                    # struts along the pier, up to the outer stringers of both spans
        for e in (-1, 1):
            for y in (-1.38, 1.38): p = A([e * .16, y * 1.13, -2.15]); q = A([e * 1.60, y, ZC - .115]); H.append(brace(b, p, q, s("r", e, y), .15, .17)); beam(b, (e * 1.30, y, ZC - .058), (e * 1.92, y, ZC - .058), .17, .110, OLD, s("cl", e, y), up=Z, **K); bolt(b, q + A([0, math.copysign(.080, y), -.02]), (0, math.copysign(1, y), 0), .022, 3)
        for x in (-.245, .245): beam(b, (x, -2.0, -2.28), (x, 2.0, -2.28), .10, .22, WETT, s("wl", x), up=Z, **{**K, "moss": .5, "wet": .6, "chips": .02}); H.append(box_hull(x - .05, x + .05, -2., 2., -2.39, -2.17)); g = np.random.default_rng(s("wf", x)); P = np.c_[np.full(70, x + math.copysign(.052, x)), g.uniform(-1.95, 1.95, 70), -2.20 + g.uniform(-.05, .05, 70)]; straps(b, P, np.tile(X * math.copysign(1, x), (70, 1)), .34, .045, s("ws", x))
    return res(b, H, pivot="under the joint of two spans, on the centre line at deck height", connections=[("spans", (0, 0, ZC), (0, 0, 1)), ("sea bed", (0, 0, -4.), (0, 0, -1))], view=dict(az=-52, eye=1.7, ground=False, ground_z=-5.2, fill=.98), close=dict(at=(.1, -1.6, -1.75), dist=2.3, az=-55, pitch=4), notes=("Strong bent: double waling just above low water and four struts that hold up both neighbouring spans 1.6 m from the joint. For every third or fourth joint. " if raked else "Plain bent: three thick crooked piles under a double cap beam, crossed braces. ") + "Between the tides the piles are eaten thin and wrapped in bladder weed, barnacles above. Piles reach -5.2 m; on the beach they may disappear in the sand. Fits the spans of this batch and those of ORRA-1115_TrestleWalk.")
def bent(seed): return _bent(seed, False)
def bent_raked(seed): return _bent(seed, True)
def stump(seed):
    """Row of old piles without a deck."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); H = []
    for i, (x, y, z, l) in enumerate(((-1.3, .12, -.85, .06), (-.35, -.10, -1.35, -.05), (.62, .16, -1.10, .10), (1.45, -.06, -1.72, -.14))): at = pile_(b, (x, y, -4.2), (x + l, y + g.uniform(-.05, .05), z), .165, s("p", i)); weeds(b, at, s("w", i), -2.75, min(-1.45, z - .22), 110, top=z); H.append(hull_of((x, y, -4.2), (x + l, y, z), .32, .32))
    return res(b, H, pivot="middle of the row at the height of the pier deck (z = 0), so it takes the same height as the pier", view=dict(az=-60, eye=1.6, ground=False, ground_z=-4.2, fill=.98), close=dict(at=(-.3, -.2, -1.7), dist=2.0, az=-70, pitch=6), notes="Four stumps of an older pier with weed and barnacles, tops between -0.85 and -1.72 m. For the shallows beside the pier.")
ROWS = [(1115, "OldPier_Span5m", span), (1115, "OldPier_Span5mMended", span_mended), (1115, "OldPier_BentWeedPiles", bent), (1115, "OldPier_BentRakedStruts", bent_raked), (1115, "OldPier_PileStumps", stump)]
