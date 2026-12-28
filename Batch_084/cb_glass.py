"""Long glasshouse of the farm picture: stone foot wall, tall green sash walls, curved glass roof, raised ridge vents, sliding door, copper down pipe with verdigris collars.

Built in bays of 3 m along +X. The front is at y = 0 and looks to -Y, the back wall stands at y = 5.4, the ridge runs at y = 2.7. A bay owns the posts and ribs at its start (x = 0); the gable closes a row at either end."""
from np_base import *
CAT = "Farms and gardens"
L, W, ZS, ZT, ZE = 3.0, 5.4, .74, 2.04, 2.56                                                 # bay, width, top of the foot wall, transom, eaves
YR = W / 2
_a = np.radians(np.linspace(56, 17, 40)); _p = np.r_[[[0, 0]], np.cumsum(np.stack([np.cos(_a), np.sin(_a)], 1), 0)]; _p *= (YR + .05) / _p[-1, 0]; ZRI = ZE + .06 + _p[-1, 1]
def prof(u, off=0.):
    """Roof line from the eaves (u = 0) to the ridge (u = 1): y measured from the outer face, z; off = distance outwards."""
    u = np.asarray(u, float); k = np.linspace(0, 1, len(_p)); y, z = np.interp(u, k, _p[:, 0]) - .05, np.interp(u, k, _p[:, 1]) + ZE + .06; a = np.interp(u, k[:-1], _a); return np.stack([y - np.sin(a) * off, z + np.cos(a) * off], -1)
zroof = lambda y, off=0.: float(np.interp(min(y, W - y), *prof(np.linspace(0, 1, 200), off).T))
def side(e): return (lambda y: y) if e < 0 else (lambda y: W - y)                              # e = -1 front, +1 back
def ribs(b, x, e, w, d, off, mat, seed, u1=1., n=26): u = np.linspace(0, u1, n); q = prof(u, off); P = np.stack([np.full(n, x), side(e)(q[:, 0]), q[:, 1]], 1); T = nrm_rows(np.gradient(P, axis=0)); N = np.cross(T, X); N = N * np.sign(N[:, 2:3] + 1e-9); return sweep(b, P, np.repeat(X[None], n, 0), N, w, d, mat, seed, 8, 7., .5)
def pane(b, G, seed): return slab_grid(b, G, .005, PANE, seed, grime=.25)
def foot(b, x0, x1, e, seed, lo=-.18):
    """Foot wall of squared field stones in four courses, bedded in mortar."""
    f = side(e); zz = [lo, .10, .33, .55, ZS - .03]; g = np.random.default_rng(seed)
    y0, y1 = sorted((f(-.055), f(.235))); block(b, (x1 - x0 - .004, y1 - y0, ZS - .06 - lo), ((x0 + x1) / 2, (y0 + y1) / 2, (lo + ZS - .06) / 2), mat=LIME, seed=seed, r=.004, step=.25, amp=.002, grime=.95)
    for k, (z0, z1) in enumerate(zip(zz[:-1], zz[1:])):
        n = max(1, int(round((x1 - x0) / .43))); w = g.uniform(.75, 1.25, n + (k % 2 if n > 2 else 0)); c = np.r_[0, np.cumsum(w)] / w.sum() * (x1 - x0) + x0
        for i, (a, d) in enumerate(zip(c[:-1], c[1:])): out = g.uniform(.0, .016); y_ = sorted((f(-.085 - out), f(.260))); block(b, (d - a - .014, y_[1] - y_[0], z1 - z0 - .014), ((a + d) / 2, (y_[0] + y_[1]) / 2, (z0 + z1) / 2), mat=LIME, seed=key_seed(seed, k, i), r=.028, step=.11, amp=.007, freq=7., chips=.020, moss=.30 if k < 2 else .10, grime=.55)
    beam(b, (x0 + .002, f(.080), ZS), (x1 - .002, f(.080), ZS), .40, .060, GIRON, seed + 5, **KG)                                            # iron sill plate
def sash(b, x0, x1, e, seed, cols=6, z0=ZS + .03, low=True):
    """Glazed field between two posts: upright bars, cross bars, a transom and top lights with curved bars."""
    f = side(e); s = lambda *k: key_seed(seed, *k); w = x1 - x0; bm = lambda p, q, a, d, *k: beam(b, p, q, a, d, GIRON, s(*k), **KG)
    if low:
        bm((x0, f(.0), z0 + .022), (x1, f(.0), z0 + .022), .050, .044, "b"); [bm((x0, f(.0), z), (x1, f(.0), z), .028, .022, "h", z) for z in (z0 + (ZT - z0) * .36, z0 + (ZT - z0) * .70)]
        [beam(b, (x0 + w * i / cols, f(.0), z0), (x0 + w * i / cols, f(.0), ZT), .030 if i != cols // 2 else .050, .022 if i != cols // 2 else .046, GIRON, s("v", i), up=X, **KG) for i in range(1, cols)]; pane(b, [[(x, f(.004), z) for z in (z0, ZT)] for x in (x0, x1)][::1 if e < 0 else -1], s("g"))
    bm((x0, f(.0), ZT), (x1, f(.0), ZT), .062, .064, "t"); zt = ZE - .055; pane(b, [[(x, f(.004), z) for z in (ZT, zt)] for x in (x0, x1)][::1 if e < 0 else -1], s("gt")); [beam(b, (x0 + w * i / cols, f(.0), ZT), (x0 + w * i / cols, f(.0), zt), .030, .020, GIRON, s("w", i), up=X, **KG) for i in range(1, cols)]
    m = (x0 + x1) / 2
    for a, c, k in ((x0, m, 1), (m, x1, -1)): t = np.linspace(0, np.pi / 2, 14); o = a if k > 0 else c; P = np.stack([o + k * (c - a) * np.sin(t), np.full(14, f(.0)), ZT + .03 + (zt - ZT - .045) * (1 - np.cos(t[::-1])) ** 0 * np.cos(t) * 1.0], 1); sweep(b, P, Y, nrm_rows(np.cross(np.gradient(P, axis=0), Y)), .030, .020, GIRON, s("a", k), 8, 7., .5)
def post(b, x, e, seed, z0=ZS + .02):
    f = side(e); beam(b, (x, f(.0), z0), (x, f(.0), ZE + .02), .085, .085, GIRON, seed, up=X, **KG); [beam(b, (x - .035, f(.0 + .0435), z), (x + .035, f(.0435), z), .010, .05, GIRON, key_seed(seed, z), **KG) for z in (ZT - .12, ZE - .12)]
    c = A([x, f(.03), ZE - .50]); P = path(seed, [c, c + A([0, -e * .06 * 1., .26]), c + A([0, -e * .32, .50 + (zroof(.35) - ZE) - .08])], 0, 14); sweep(b, P, X, nrm_rows(np.cross(np.gradient(P, axis=0), X)), .018, .040, GIRON, key_seed(seed, "k"), 8, 7., .5)              # knee
    [bolt(b, (x + o, f(-.044), z), A([0, e, 0]), .009, seed) for o in (-.022, .022) for z in (ZS + .10, ZT, ZE - .06)]
def eaves(b, x0, x1, e, seed):
    """Eaves beam and half round gutter on brackets."""
    f = side(e); s = lambda *k: key_seed(seed, *k); beam(b, (x0, f(.0), ZE), (x1, f(.0), ZE), .090, .110, GIRON, s("e"), **KG); a = np.linspace(np.pi, 2 * np.pi, 13); R = .068; c = A([0, f(-.128), ZE + .062]); X_ = np.linspace(x0, x1, 7)
    G = [[(x, c[1] + R * math.cos(t), c[2] + R * math.sin(t)) for t in a] for x in X_]; n_ = np.cross(A(G[1][6]) - A(G[0][6]), A(G[0][7]) - A(G[0][6])); G = G if n_[2] < 0 else [g[::-1] for g in G]; slab_grid(b, G, .006, GIRON, s("g"), grime=.6)
    for k in (-1, 1): tube(b, [(x, c[1] + k * (R + .001), c[2] + .002) for x in (x0, x1)], .0095, GIRON, 8, s("l", k))
    for x in np.arange(x0 + .02, x1 + .001, (x1 - x0) / 2)[:2]: tb = np.linspace(np.pi, 2 * np.pi, 13); P = A([(x + .0, c[1] + (R + .012) * math.cos(t), c[2] + (R + .012) * math.sin(t)) for t in tb]); sweep(b, P, X, nrm_rows(P - c * [0, 1, 1] - X * x), .055, .012, GIRON, s("j", x), 8, 7., .6); beam(b, (x, f(-.050), ZE - .020), (x, f(-.105), ZE - .012), .030, .022, GIRON, s("k", x), **KG)
def roof(b, x0, x1, e, seed, u1=1., bars=10, vent=False):
    """One slope: main rib at x0, sash bars, glass sheet, two purlins."""
    s = lambda *k: key_seed(seed, *k); f = side(e); u = np.linspace(.0, u1, 22); G = [[(x, f(q[0]), q[1]) for q in prof(u, .012)] for x in (x0, x1)]; pane(b, G if e < 0 else G[::-1], s("g")); ribs(b, x0, e, .052, .100, -.030, GIRON, s("r"))
    for i in range(1, bars): ribs(b, x0 + (x1 - x0) * i / bars, e, .020, .040, .006, GIRON, s("b", i), u1, 20)
    for v in (.33, .68): y, z = prof(v, -.055); tube(b, [(x0, f(y), z), (x1, f(y), z)], .019, GIRON, 10, s("p", v))
    if u1 < 1: y, z = prof(u1, .015); beam(b, (x0, f(y), z), (x1, f(y), z), .050, .085, GIRON, s("cu"), **KG)
def ridge(b, x0, x1, seed): beam(b, (x0, YR, ZRI - .045), (x1, YR, ZRI - .045), .060, .130, GIRON, seed, **KG); [beam(b, (x0, YR + e * .062, ZRI + .024), (x1, YR + e * .062, ZRI + .024), .135, .010, GIRON, key_seed(seed, e), up=unit([0, e * .30, 1]), **KG) for e in (-1, 1)]; tube(b, [(x0, YR, ZRI + .050), (x1, YR, ZRI + .050)], .024, GIRON, 10, seed + 3)
def tie(b, x, seed):
    """Tie rod at eaves height with a king rod and turnbuckle."""
    zt = ZE - .02; [rod(b, (x, YR + e * .10, zt), (x, YR + e * (YR - .05), zt), .011, STEELW, key_seed(seed, e), 9) for e in (-1, 1)]; rod(b, (x, YR, zt), (x, YR, ZRI - .10), .010, STEELW, seed, 9); rod(b, (x, YR - .11, zt), (x, YR + .11, zt), .021, GIRON, seed + 1, 10); [lathe(b, [(.0, 0), (.030, 0), (.030, .020), (0, .020)], (x, YR + e * (YR - .055), zt), Y * -e, 6, GIRON, seed, closed=False) for e in (-1, 1)]
def body(seed, front=True, vent=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k)
    for e in (-1, 1):
        if front or e > 0: foot(b, 0, L, e, s("f", e)); sash(b, .0425, L - .0425, e, s("s", e)); post(b, 0, e, s("p", e))
        eaves(b, 0, L, e, s("e", e)); roof(b, 0, L, e, s("r", e), .80 if vent else 1.)
    ridge(b, 0, L, s("ri")); tie(b, 0, s("ti")); return b, s
def hulls(front=True, x0=0., x1=L):
    H = []
    for e in (-1, 1):
        f = side(e)
        if front or e > 0: H += [box_hull(x0, x1, *sorted((f(-.10), f(.28))), -.18, ZS + .03), box_hull(x0, x1, *sorted((f(-.03), f(.03))), ZS + .03, ZE)]
        u = np.linspace(0, 1, 5); H += [[(x, f(q[0]), q[1]) for x in (x0, x1) for v in (a, c) for o in (-.07, .03) for q in [prof(v, o)]] for a, c in zip(u[:-1], u[1:])]
    return H
JOIN = [("next bay", (L, 0, 0), (1, 0, 0)), ("previous bay", (0, 0, 0), (-1, 0, 0)), ("down pipe front", (0, -.128, ZE - .02), (0, -1, 0))]
SHOT = dict(ground_z=0., az=-124, eye=1.65)
NOTE = "Long glasshouse after the farm picture, 5.4 m wide, 2.56 m to the eaves, %.2f m to the ridge, bays of 3 m. Rows start with a gable at x = 0; the last gable is turned by 180 degrees around the middle of the house (x = end, y = 5.4). " % ZRI
def bay(seed): b, s = body(seed); return res(b, hulls(), pivot="start of the bay on the outer face line of the front wall, on the ground; the bay runs to x = +3", view=SHOT, close=dict(at=(.6, 0, 2.2), dist=2.6, az=-118, pitch=4), connections=JOIN, notes=NOTE + "Plain bay: foot wall of squared stones, sash walls on both sides, curved roof with ribs, gutters, tie rod.")
def vent_bay(seed):
    b, s = body(seed, vent=True); zv = ZRI + .44; y1 = .80; sl = math.tan(math.radians(17)); hd = [(x, YR) for x in (.22, L - .22)]
    beam(b, (.16, YR, zv), (L - .16, YR, zv), .060, .070, GIRON, s("vr"), **KG); tube(b, [(.12, YR, zv + .052), (L - .12, YR, zv + .052)], .022, GIRON, 10, s("vt"))
    for e in (-1, 1):
        p = lambda x, y, o=0.: A([x, YR + e * y, zv - y * sl + o]); up = unit([0, e * sl, 1]); beam(b, p(.18, y1), p(L - .18, y1), .050, .060, GIRON, s("ve", e), up=up, **KG); tube(b, [p(.14, y1 + .035, .010), p(L - .14, y1 + .035, .010)], .021, GIRON, 10, s("vg", e))
        [beam(b, p(x, .02), p(x, y1), .044 if j in (0, 6) else .022, .050 if j in (0, 6) else .034, GIRON, s("vb", e, j), up=up, **KG) for j, x in enumerate(np.linspace(.20, L - .20, 7))]
        G = [[tuple(p(x, y, .012)) for y in np.linspace(.0, y1, 4)[::e * -1]] for x in (.18, L - .18)]; n_ = np.cross(A(G[1][0]) - A(G[0][0]), A(G[0][1]) - A(G[0][0])); pane(b, G if n_[2] > 0 else G[::-1], s("vp", e))
        yc = YR - prof(.80, .06)[0]; zc = prof(.80, .06)[1]
        for j, x in enumerate((.20, L / 2, L - .20)): beam(b, (x, YR + e * yc, zc - .03), p(x, y1 - .05, -.02), .034, .034, GIRON, s("vs", e, j), up=X, **KG)
        for x0, x1 in ((.20, L / 2), (L / 2, L - .20)): a, c = A([x0, YR + e * yc, zc + .02]), p(x1, y1 - .05, -.05); rod(b, a, c, .008, STEELW, s("vd", e, x0), 8); rod(b, A([x1, YR + e * yc, zc + .02]), p(x0, y1 - .05, -.05), .008, STEELW, s("vq", e, x0), 8)
    [beam(b, (x, YR, ZRI + .02), (x, YR, zv - .03), .040, .040, GIRON, s("vk", x), up=X, **KG) for x in (.20, L / 2, L - .20)]
    H = [q for q in hulls()] + [[(x, YR + e * y, zv - y * sl + o) for x in (.12, L - .12) for y in (0, y1 + .04) for o in (-.04, .06)] for e in (-1, 1)]
    return res(b, H, pivot="start of the bay on the outer face line of the front wall, on the ground; the bay runs to x = +3", view=dict(SHOT, eye=2.6), close=dict(at=(1.5, 1.7, ZRI + .1), dist=3.6, az=-122, pitch=8), connections=JOIN, notes=NOTE + "Bay with an open strip along the ridge and a raised glazed vent on struts over it.")
DX = (.13, 1.50)                                                                             # clear door opening
def door_bay(seed):
    b, s = body(seed, front=False); f = side(-1); x0, x1 = DX; post(b, 0, -1, s("p", -1), .0); [beam(b, (x, 0, -.02), (x, 0, ZT + .02), .085, .080, GIRON, s("dj", x), up=X, **KG) for x in (x0 - .040, x1 + .040)]; foot(b, x1 + .09, L, -1, s("f")); sash(b, x1 + .075, L - .0425, -1, s("s"), 4)
    ZT_ = ZT; sash(b, .0425, x1 + .045, -1, s("s2"), 4, low=False); block(b, (x1 - x0 + .16, .52, .20), ((x0 + x1) / 2, .02, -.055), mat=LIME, seed=s("st"), r=.022, step=.07, amp=.005, chips=.02, moss=.15, grime=.6)                                  # threshold
    beam(b, (.06, -.165, ZT + .085), (L - .06, -.165, ZT + .085), .022, .070, GIRON, s("rl"), **KG); [beam(b, (x, -.03, ZT + .085), (x, -.170, ZT + .085), .040, .030, GIRON, s("rb", x), **KG) for x in (.10, 1.0, 1.9, 2.88)]; beam(b, (x0 - .02, -.165, .040), (L - .08, -.165, .040), .030, .012, STEELW, s("gr"), **KG); [bolt(b, (x, -.177, ZT + .085), (0, -1, 0), .010, seed) for x in (.10, 1.0, 1.9, 2.88)]
    H = hulls(front=False) + [box_hull(x1 + .04, L, -.10, .28, -.18, ZS + .03), box_hull(x1 + .04, L, -.03, .03, ZS + .03, ZE), box_hull(0, x1 + .04, -.03, .03, ZT - .03, ZE), box_hull(-.03, x0, -.05, .05, 0, ZT), box_hull(x0 - .1, x1 + .1, -.24, .28, -.155, .045), box_hull(.06, L - .06, -.19, -.03, ZT + .04, ZT + .13)]
    return res(b, H, pivot="start of the bay on the outer face line of the front wall, on the ground; the bay runs to x = +3", view=SHOT, close=dict(at=(.9, 0, 1.3), dist=3.0, az=-112, pitch=3), connections=JOIN + [("door leaf shut", (x0 - .035, -.165, .050), (0, -1, 0)), ("door leaf open", (x1 + .020, -.165, .050), (0, -1, 0))], notes=NOTE + "Bay with a doorway 1.37 m wide and 1.96 m high, threshold 4.5 cm. The sliding leaf is a separate mesh: hang it at 'door leaf open' or 'door leaf shut'.")
def door_leaf(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); w, h, zp = 1.44, ZT - .02, .74; bm = lambda p, q, a, d, *k, **o: beam(b, p, q, a, d, GIRON, s(*k), **{**KG, **o})
    [bm((x, 0, 0), (x, 0, h), .046, .085, "st", x, up=X) for x in (.0425, w - .0425)]; [bm((.0, 0, z), (w, 0, z), .044, t, "r", z) for z, t in ((.060, .12), (zp, .09), (h - .045, .09))]
    n = 9; [beam(b, (.085 + (w - .17) * (i + .5) / n, 0, .11), (.085 + (w - .17) * (i + .5) / n, 0, zp - .04), (w - .17) / n - .003, .024, GIRON, s("pl", i), up=Y, **KG) for i in range(n)]
    [bm((.085 + (w - .17) * i / 4, 0, zp), (.085 + (w - .17) * i / 4, 0, h - .05), .028, .022, "v", i, up=X) for i in (1, 2, 3)]; bm((.05, 0, zp + (h - zp) * .52), (w - .05, 0, zp + (h - zp) * .52), .026, .022, "h"); pane(b, [[(x, .004, z) for z in (zp, h - .05)] for x in (.07, w - .07)], s("g"))
    for x in (.20, w - .20): beam(b, (x, -.026, h - .16), (x, -.026, h + .115), .036, .008, GIRON, s("hg", x), up=Y, **KG); lathe(b, [(0, -.012), (.040, -.012), (.032, -.005), (.032, .005), (.040, .012), (0, .012)], (x, -.004, h + .125), Y, 20, STEELW, s("wh", x), closed=False); rod(b, (x, -.034, h + .125), (x, .014, h + .125), .009, STEELW, seed, 10); [bolt(b, (x, -.030, z), (0, -1, 0), .008, seed) for z in (h - .13, h - .05)]
    tube(b, path(seed, [(.045, -.022, .94), (.045, -.075, .96), (.045, -.075, 1.14), (.045, -.022, 1.16)], 0, 16), .010, STEELW, 9, s("ph")); tube(b, path(seed, [(.045, .022, .94), (.045, .060, .96), (.045, .060, 1.14), (.045, .022, 1.16)], 0, 16), .010, STEELW, 9, s("pi"))
    return res(b, [box_hull(0, w, -.03, .03, 0, h)], pivot="lower front corner (start of the leaf), middle of its thickness", view=dict(small(.4, 50, .84, .40), az=-112), close=dict(at=(.4, 0, 1.0), dist=1.5, az=-112, pitch=6), connections=[("hang", (0, 0, 0), (0, 1, 0))], notes="Sliding door of the long glasshouse, 1.44 x 2.02 m, boarded panel below, six lights above, two rollers for the rail over the doorway.")
def gable(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); zz = [-.18, .10, .33, .55, ZS - .03]; y0, y1 = .262, W - .262
    block(b, (.29, y1 - y0, ZS + .12), (.090, YR, (ZS - .24) / 2), mat=LIME, seed=seed, r=.004, step=.3, amp=.002, grime=.95)
    for k, (z0, z1) in enumerate(zip(zz[:-1], zz[1:])):
        w = g.uniform(.75, 1.25, 11 + k % 2); c = np.r_[0, np.cumsum(w)] / w.sum() * (y1 - y0) + y0
        for i, (a, d) in enumerate(zip(c[:-1], c[1:])): o = g.uniform(0, .016); block(b, (.345 + o, d - a - .014, z1 - z0 - .014), (.0875 - o / 2, (a + d) / 2, (z0 + z1) / 2), mat=LIME, seed=s(k, i), r=.028, step=.11, amp=.007, freq=7., chips=.02, moss=.30 if k < 2 else .10, grime=.55)
    beam(b, (.080, .30, ZS), (.080, W - .30, ZS), .40, .058, GIRON, s("sl"), **KG); yy = np.linspace(.0, W, 13)
    P = np.vstack([prof(np.linspace(0, 1, 26), -.010), (prof(np.linspace(0, 1, 26), -.010) * [-1, 1] + [W, 0])[::-1][1:]]); poly = [(.03, ZS + .03)] + [(W - .03, ZS + .03)] + [(W - .03, ZE + .02)] + [tuple(q) for q in P[::-1] if .03 < q[0] < W - .03] + [(.03, ZE + .02)]; prism(b, [(W - y, z) for y, z in poly][::-1], (A([.004, W, 0]), np.stack([-Y, Z, -X], 1)), .005, PANE, s("g"), grime=.25)
    for i, y in enumerate(yy[1:-1]): main = i in (3, 7); beam(b, (0, y, ZS + .02), (0, y, zroof(y, -.03)), .052 if main else .030, .050 if main else .022, GIRON, s("v", i), up=Y, **KG)
    for z, t in ((ZS + .052, .044), (1.40, .022), (ZT, .060), (ZE, .070), (3.30, .024)): yl = .0 if z < ZE + .1 else float(np.interp(z, prof(np.linspace(0, 1, 200))[:, 1], prof(np.linspace(0, 1, 200))[:, 0])) + .02; beam(b, (0, yl + .03, z), (0, W - yl - .03, z), .050 if t > .04 else .028, t, GIRON, s("h", z), **KG)
    for e in (-1, 1): ribs(b, -.012, e, .075, .130, .000, GIRON, s("r", e), n=30); f = side(e); beam(b, (0, f(0), -.10), (0, f(0), ZE + .02), .100, .100, GIRON, s("p", e), up=X, **KG)
    lathe(b, [(0, 0), (.040, 0), (.040, .02), (.022, .04), (.022, .10), (.046, .13), (.050, .16), (.030, .20), (.010, .30), (0, .31)], (-.012, YR, ZRI + .045), Z, 18, GIRON, s("fi"), closed=False)
    n = 12; H = [box_hull(-.10, .27, .24, W - .24, -.18, ZS + .03), box_hull(-.05, .05, -.05, W + .05, 0, ZE)] + [[(x, y, z) for x in (-.05, .05) for y, z in ((a, ZE), (c, ZE), (a, zroof(a, .06)), (c, zroof(c, .06)))] for a, c in zip(np.linspace(0, W, 7)[:-1], np.linspace(0, W, 7)[1:])]
    return res(b, H, pivot="corner of the house at the start of the row, on the ground; the gable looks to -X and lies at x = 0", view=dict(SHOT, az=-150), close=dict(at=(0, 1.2, 2.6), dist=3.2, az=-165, pitch=2), connections=[("bay", (0, 0, 0), (1, 0, 0))], notes=NOTE + "End wall: foot wall, sash bars up to the roof line, closing rib and finial. At the far end of the row place it at (end, 5.4) and turn it by 180 degrees.")
def down_pipe(seed):
    """Copper pipe with a swan neck from the gutter to the ground, verdigris collars."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zt = 0.; H_ = ZE + .0; r = .062
    P = path(seed, [(0, 0, .0), (0, .0, -.09), (0, -.045, -.21), (0, -.035, -.36), (0, .0, -.50), (0, .0, -.62)], 0, 34); zb = -(H_ - .34); tube(b, P, r, CUP, 20, s("n"), caps=True, grime=.6); tube(b, [(0, 0, -.60), (0, 0, zb + .52)], r, CUP, 20, s("p"), grime=.6); Q = path(seed, [(0, 0, zb + .54), (0, 0, zb + .46), (0, -.030, zb + .34), (0, -.055, zb + .20), (0, -.055, zb - .02)], 0, 26); tube(b, Q, r, CUP, 20, s("q"), grime=.65)
    lathe(b, [(r - .004, -.075), (.115, -.0), (.122, .010), (.105, .012), (r - .010, -.060)], (0, 0, .0), Z, 24, CUP, s("fu"))
    for z, y, h, m in ((-.115, -.008, .045, CUP), (-.55, 0, .040, CUP), (-1.35, 0, .034, CUP), (-1.55, 0, .034, CUP), (zb + .44, -.004, .046, CUP), (zb + .13, -.055, .26, COPPER), (zb + .02, -.055, .06, COPPER)): w = .006 if h == .06 else 0.; lathe(b, [(r - .004 - w / 2, -h / 2), (r + .012 + w, -h / 2), (r + .014 + w, -h * .3), (r + .009 + w, 0), (r + .014 + w, h * .3), (r + .012 + w, h / 2), (r - .004 - w / 2, h / 2)], (0, y, z), Z, 24, m, s("c", z))
    rnd(b, [(0, 0), (.120, 0), (.125, .02), (.085, .05), (.070, .07), (0, .07)], (0, -.055, zb - .03), COPPER, s("ft"), 24)
    for z in (-1.0, -1.72): lathe(b, [(r - .002, -.016), (r + .010, -.016), (r + .010, .016), (r - .002, .016)], (0, 0, z), Z, 22, GIRON, s("b", z)); beam(b, (0, r + .004, z), (0, .124, z), .030, .012, GIRON, s("a", z), **KG); [bolt(b, (e * (r + .008), 0, z), X * e, .008, seed) for e in (-1, 1)]
    return res(b, [box_hull(-.08, .08, -.12, .08, zb - .02, -.02)], pivot="centre of the outlet under the gutter", view=dict(small(-1.1, 55, .84, .10), az=-118, ground=False), close=dict(at=(0, 0, -.25), dist=1.1, az=-115, pitch=4), connections=[("gutter", (0, 0, 0), (0, 0, 1)), ("wall", (0, .128, -1.0), (0, 1, 0))], notes="Copper down pipe of the long glasshouse: funnel, swan neck, collars, a sleeve gone green at the foot. Place it at 'down pipe front' of a bay; it ends %.2f m lower, 0.30 m above the ground." % -zb)
ROWS = ((1216, "LongGlasshouse_Bay3m", bay), (1216, "LongGlasshouse_VentBay3m", vent_bay), (1216, "LongGlasshouse_DoorBay3m", door_bay), (1216, "LongGlasshouse_DoorLeaf", door_leaf), (1216, "LongGlasshouse_Gable", gable), (1216, "LongGlasshouse_DownPipe", down_pipe))
