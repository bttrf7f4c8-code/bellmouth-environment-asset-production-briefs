"""Iron arch bridge across the harbour mouth (concept art): riveted arch span, stone tower with road passage, tower foot in the tide, stone land arch. z = 0 is the road, the quay lies 8 m lower."""
from lm_base import *
HS = 12.0; TX, TY = 2.5, 4.3; RW = 2.0; WW = 3.1             # half span between the tower faces; half depth and half width of the tower; half width of the roadway and of the whole deck
QZ = -8.0; FOOT = -12.4                                     # quay level and foot of the piers under the road
RIBS = (-2.35, 0., 2.35); XE, ZS, ZC = 11.62, -6.60, -1.22; AR = (XE ** 2 + (ZC - ZS) ** 2) / (2 * (ZC - ZS)); AZ = ZC - AR
def arc_z(x): return AZ + np.sqrt(AR ** 2 - np.asarray(x, float) ** 2)
def rect_frames(dx, dy): return dict(f=(frame((0, -dy, 0), (0, -1, 0)), dx), r=(frame((dx, 0, 0), (1, 0, 0)), dy), b=(frame((0, dy, 0), (0, 1, 0)), dx), l=(frame((-dx, 0, 0), (-1, 0, 0)), dy))
def fill(b, fr, r, w=0., t=.02): a, c, d, e = r; (c - a > .01 and e - d > .01) and prism(b, [(a, d), (c, d), (c, e), (a, e)], (at(fr, 0, 0, w), fr[1]), t, GRIT, 7, grime=.95)
def road_setts(b, x0, x1, seed, y0=-RW, y1=RW, rise=.05):
    """Basalt setts laid across the road, slightly cambered, on grit."""
    n = int(round((y1 - y0) / .165)); g = Buf(); st = courses(y1 - y0, [(x1 - x0) / round((x1 - x0) / .17)] * int(round((x1 - x0) / .17)), .20, .34, seed, 0, 0., False, y0); R = np.stack([V(0, 1, 0), V(-1, 0, 0), V(0, 0, 1)], 1)
    low_setts(g, st, seed, R=R, O=(x1, 0, 0))
    for Q in g.V: Q[:, 2] += -rise * (Q[:, 1] / RW) ** 2
    b.merge(g); slab_grid(b, np.array([[(x, y, -.018 - rise * (y / RW) ** 2) for y in np.linspace(y0, y1, 9)] for x in (x0, x1)]), .012, GRIT, 5, grime=.9)
def lamp_post(b, x, y, seed, h=3.1, z=0.):
    cast_column(b, (x, y, z), h - .75, seed, .045, .26, GIRON, .12); rod(b, (x, y, z + h - .78), (x, y, z + h - .60), .02, GIRON, 3, 10); lathe(b, [(0, 0), (.10, 0), (.12, .03), (.05, .06), (0, .06)], (x, y, z + h - .64), UP, 18, GIRON, 4); street_lantern(b, (x, y, z + h + .02), .19, .66, key_seed(seed, "l"))

def panel_rail(b, x0, x1, y, seed, z=.0, h=1.10, bay=1.5):
    """Iron railing along X with a ring in every bay."""
    n = int(round((x1 - x0) / bay)); X = np.linspace(x0, x1, n + 1); out = 1 if y > 0 else -1
    for x in X: ts(b, (x, y, z - .02), (x, y, z + h - .02), .05, .05, GIRON, key_seed(seed, x), up=(1, 0, 0), checks=0, r=.004); lobox(b, (.13, .13, .02), (x, y, z + .01), X3, GIRON, 3, .0002, .6); lathe(b, [(0, 0), (.038, .0), (.046, .030), (.030, .062), (0, .070)], (x, y, z + h + .015), UP, 14, GIRON, 4)
    rod(b, (x0 - .0, y, z + h), (x1 + .0, y, z + h), .030, GIRON, key_seed(seed, "t"), 12); [sweep(b, [(x0, y, z + q), (x1, y, z + q)], .040, .014, (0, 1, 0), GIRON, key_seed(seed, "m", q), .5) for q in (.14, h - .20)]
    zc, r = z + (.14 + h - .20) / 2, (h - .34) / 2 - .012
    for a, c in zip(X[:-1], X[1:]):
        m = (a + c) / 2; ring(b, (m, y, zc), r, .011, (0, 1, 0), GIRON, 5, 24, 5); ring(b, (m, y, zc), r * .42, .010, (0, 1, 0), GIRON, 5, 14, 5); [tube(b, [V(m, y, zc) + V(math.cos(q), 0, math.sin(q)) * r * .42, V(m, y, zc) + V(math.cos(q), 0, math.sin(q)) * r], .009, GIRON, 5, 6, caps=False) for q in np.arange(8) * math.pi / 4 + math.pi / 8]
        [tube(b, [(q, y, z + .14), (q, y, z + h - .20)], .010, GIRON, 5, 7, caps=False) for s in (-1, 1) for q in m + s * (r + np.linspace(.03, (c - a) / 2 - r - .05, 3))]

def arch_span(seed):
    ctx = Ctx(seed); b = ctx.b; X = np.linspace(-XE, XE, 41); N = 16; xs = np.linspace(-HS + .15, HS - .15, N + 1); zt = -.70; zb = -.88
    for iy, y in enumerate(RIBS):
        P = np.c_[X, np.full(41, y), arc_z(X)]; h = .56 + .34 * (np.abs(X) / XE) ** 2; ibar(b, P, (0, 1, 0), h, .40, key_seed(seed, "rb", iy), tw=.016, tf=.024, mat=BLACKP, pitch=.30, r=.017, offs=(-.36, .36), heads=(1, -1))
        ibar(b, [(x, y, zt) for x in np.linspace(-HS + .05, HS - .05, 9)], (0, 1, 0), .30, .26, key_seed(seed, "tc", iy), tw=.012, tf=.018, mat=BLACKP, pitch=.38, r=.014, heads=(-1,))
        for i, x in enumerate(xs):
            z0 = float(arc_z(np.clip(x, -XE, XE))) + .30 + .16 * (abs(x) / XE) ** 2; e = np.sign(-x) or 1
            if zb - z0 < .06: continue
            [lbar(b, (x + s * .008, y + q, z0 - .05), (x + s * .008, y + q, zb + .02), .075, .010, (0, 1 if q > 0 else -1, 0), key_seed(seed, "v", iy, i, s, q), BLACKP) for s in (-1, 1) for q in (.010, -.010)]
            if i in (0, N) or i + 1 > N: continue
        for i in range(N):                                   # crossed ties in the open bays, one ring where they meet
            xa, xc = xs[i], xs[i + 1]; za, zc_ = [float(arc_z(np.clip(q, -XE, XE))) + .30 + .16 * (abs(q) / XE) ** 2 for q in (xa, xc)]
            if zb - max(za, zc_) < .42: continue
            for k, (p, q) in enumerate((((xa, za + .06), (xc, zb - .04)), ((xa, zb - .04), (xc, zc_ + .06)))): sweep(b, np.array([(p[0], y + .022 * (1 - 2 * k), p[1]), (q[0], y + .022 * (1 - 2 * k), q[1])]), .012, .070, (0, 1, 0), BLACKP, key_seed(seed, "x", iy, i, k), .5)
            m = (zb - .04 - za - .06) / ((zb - .04 - za - .06) + (zb - .04 - zc_ - .06)); c = V(xa + (xc - xa) * m, y, zb - .04 - (zb - .10 - zc_) * m); c = V(*_cross((xa, za + .06), (xc, zb - .04), (xa, zb - .04), (xc, zc_ + .06), y)); lathe(b, [(0, -.034), (.075, -.034), (.075, .034), (0, .034)], c, (0, 1, 0), 18, BLACKP, 5); [bolt(b, c + V(0, s * .034, 0), (0, s, 0), .022, 5, BLACKP) for s in (-1, 1)]
        for s in (-1, 1):                                    # shoe on the springing stone
            t = unit(V(-s * (AZ - ZS), 0, -s * s * XE)) ; g = float(math.atan2(XE, ZS - AZ)); R_ = np.stack([V(-math.cos(g) * s, 0, math.sin(g)), V(0, 1, 0), np.cross(V(-math.cos(g) * s, 0, math.sin(g)), V(0, 1, 0))], 1); c = V(s * XE, y, ZS); lobox(b, (.06, .62, 1.04), c, R_, BLACKP, key_seed(seed, "sh", iy, s), .0004, .7); [bolt(b, c + R_ @ V(.030, p, q), R_[:, 0], .030, 5, BLACKP) for p in (-.24, .24) for q in (-.42, 0, .42)]
    for i, x in enumerate(xs):                               # cross beams under the deck, wind bracing between the ribs
        ibar(b, [(x, y, -.42) for y in np.linspace(-WW + .02, WW - .02, 4)], (1, 0, 0), .26, .15, key_seed(seed, "cb", i), tw=.010, tf=.014, mat=BLACKP)
        z0 = float(arc_z(np.clip(x, -XE, XE)))
        for y0, y1 in zip(RIBS[:-1], RIBS[1:]):
            if i % 2 == 0 and zb - z0 > .8: [lbar(b, (x, y0 + .02, p), (x, y1 - .02, q), .065, .008, (1, 0, 0), key_seed(seed, "wb", i, y0, p), BLACKP) for p, q in ((z0 + .34, zb + .02), (zb + .02, z0 + .34))]
            if i % 2 == 0: [lbar(b, (x, y0 + .02, z0 + q), (x, y1 - .02, z0 + q), .08, .010, (0, 0, 1 if q > 0 else -1), key_seed(seed, "ws", i, y0, q), BLACKP) for q in (-.20, .16)]
            if i < N: x1 = xs[i + 1]; z1 = float(arc_z(np.clip(x1, -XE, XE))); a, c = ((y0, y1) if i % 2 else (y1, y0)); sweep(b, [(x, a, z0 - .02), (x1, c, z1 - .02)], .07, .010, unit(np.cross(V(x1 - x, c - a, z1 - z0), V(0, 0, 1))), BLACKP, key_seed(seed, "wd", i, y0), .5)
    for y in (-2.9, -2.05, -1.2, -.4, .4, 1.2, 2.05, 2.9): sweep(b, [(-HS + .01, y, -.21), (HS - .01, y, -.21)], .12, .16, (0, 1, 0), TIMBER, key_seed(seed, "st", y), .7)
    r = np.random.default_rng(seed); e = np.r_[0, np.cumsum(split_len(2 * HS, .20, .26, r))] - HS                                  # planks across the road, footways one step higher
    for i, (a, c) in enumerate(zip(e[:-1], e[1:])): tb(b, FL, a + .004, c - .004, -RW - .06, RW + .06, -.128, -.060 + r.uniform(-.003, .003), TIMBER, key_seed(seed, "pl", i), "v", checks=0, r=.007, wear=.005, step=.8, wet=.15, moss=.05)
    for y in (-.92, .92): [sweep(b, [(a + .003, y + q, -.052), (c - .003, y + q, -.052)], .16, .012, (0, 1, 0), IRON, key_seed(seed, "wt", y, q, a), .4) for q in (-.0,) for a, c in zip(np.linspace(-HS, HS, 9)[:-1], np.linspace(-HS, HS, 9)[1:])]
    for s in (-1, 1):
        ks = np.r_[0, np.cumsum(split_len(2 * HS, 2.6, 3.4, r))] - HS; [tb(b, FL, a + .003, c - .003, *sorted((s * (RW + .02), s * (RW + .20))), -.12, .10, TIMBER, key_seed(seed, "kb", s, a), "u", checks=1, r=.014, wear=.010, moss=.1) for a, c in zip(ks[:-1], ks[1:])]
        for j in range(4): y0 = RW + .206 + j * .206; ks = np.r_[0, np.cumsum(split_len(2 * HS, 2.2, 3.6, r))] - HS; [tb(b, FL, a + .003, c - .003, *sorted((s * y0, s * (y0 + .200))), .046, .092 + r.uniform(-.002, .002), TIMBER, key_seed(seed, "fw", s, j, a), "u", checks=0, r=.005, step=1.0) for a, c in zip(ks[:-1], ks[1:])]
        [tb(b, FL, x - .05, x + .05, *sorted((s * (RW + .20), s * WW)), -.12, .044, TIMBER, key_seed(seed, "fb", s, x), "v", checks=0) for x in xs]; ibar(b, [(x, s * (WW + .02), -.20) for x in np.linspace(-HS + .01, HS - .01, 9)], (0, 1, 0), .50, .12, key_seed(seed, "fg", s), tw=.012, tf=.016, mat=BLACKP, pitch=.5, r=.012)
        panel_rail(b, -HS + .06, HS - .06, s * (WW + .02), key_seed(seed, "ra", s), .055, 1.10, 1.5); [lamp_post(b, x, s * (WW - .20), key_seed(seed, "la", s, x), 3.2, .09) for x in (-6., 6.)]
        ctx.hbox(-HS, HS, *sorted((s * (WW - .02), s * (WW + .06))), .09, 1.16); ctx.hbox(-HS, HS, *sorted((s * (RW + .02), s * (WW + .08))), -.45, .096); [ctx.hbox(x - .10, x + .10, *sorted((s * (WW - .30), s * (WW - .10))), .09, 3.2) for x in (-6., 6.)]
    ctx.hbox(-HS, HS, -RW - .02, RW + .02, -.45, -.055); q = np.linspace(-XE, XE, 11)
    for y in RIBS: [ctx.hulls.append([(x, y + s * .2, float(arc_z(x)) + d) for x in (a, c) for s in (-1, 1) for d in (-.42, .42)]) for a, c in zip(q[:-1], q[1:])]
    return udone(ctx, module=None, pivot="middle of the bridge, z = 0 at road level", connections=[("tower left", (-HS, 0, 0), (-1, 0, 0)), ("tower right", (HS, 0, 0), (1, 0, 0))], view=dict(az=-66, eye=1.9, ground_z=QZ, fill=.92), close=dict(at=(-7.6, -2.9, -1.8), az=-62, pitch=-12, dist=8.), notes="Iron arch of 24 m between the faces of two ArchBridge_TowerFoot pieces: three riveted ribs, crossed ties, timber road 4 m wide with iron wheel strips, raised footways, ring railing and four lanterns. Road 8 m above the quay; under the crown there is a clear height of 7.3 m above high water.")
def _cross(a, b_, c, d, y):
    a, b_, c, d = (np.array(q, float) for q in (a, b_, c, d)); r, s = b_ - a, d - c; t = ((c - a)[0] * s[1] - (c - a)[1] * s[0]) / (r[0] * s[1] - r[1] * s[0]); p = a + r * t; return p[0], y, p[1]

def road_top(ctx, b, x0, x1, seed, kerb=True, wmax=WW):
    """Road of setts with kerb stones and flagged footways, level with the deck of the span."""
    road_setts(b, x0, x1, key_seed(seed, "s"))
    for q in b.V[-2:]: q[:, 2] -= .055
    for s in (-1, 1):
        x = x0
        for i, l in enumerate(split_len(x1 - x0, .7, 1.2, np.random.default_rng(key_seed(seed, "k", s)))): hew(b, (l - .006, .20, .30), (x + l / 2, s * (RW + .11), -.052), I3, LIME, key_seed(seed, "k", s, i), r=.022, amp=.004, chips=.016, moss=.15); x += l
        a, c = sorted((s * (RW + .215), s * wmax)); m = max(1, round((c - a) / .45)); low_setts(b, courses(x1 - x0, [(c - a) / m] * m, .5, .95, key_seed(seed, "f", s), 0, a, False, x0), key_seed(seed, "f", s), .010, .07, .018, .004, LIME, .15, O=(0, 0, .094)); fill(b, (V(0, 0, 0), I3), (x0, x1, a, c), .02)
        ctx.hbox(x0, x1, *sorted((s * (RW + .01), s * wmax)), -.5, .096)
    ctx.hbox(x0, x1, -RW - .01, RW + .01, -.5, -.058)

PW, PS = 3.1, 2.30                                          # half width of the passage and height of its springing
def tower_head(seed):
    ctx = Ctx(seed); b = ctx.b; ch = .46; zs = [round(i * ch, 4) for i in range(23)]; H = zs[-1]; r = PW; zc = PS; C_ = np.arange(1)
    rise = 2.15; Ra = (r * r + rise * rise) / (2 * rise); ac = zc + rise - Ra; a0 = math.asin(r / Ra)          # segmental arch over road and footways
    win = [(TX - .45, TX + .45, 6.90, 8.28, .3)]; ashlar(b, -TX, TX, -TY, TY, zs, key_seed(seed, "a"), .70, 1.25, dict(f=win, b=win), clip={s: arc_clip(TY, ac, Ra + .20, r + .20, zc) for s in "rl"}, depth=.26, core=False, moss=.12, spacing=.24, amp=.006, chips=.020, rr=.022, dome=.018)
    F = rect_frames(TX, TY); t = .23
    for k, (fr, hw) in F.items():
        f2 = (at(fr, 0, 0, -t), fr[1]); w = hw - t - .004
        if k in "fb": fill(b, f2, (-w, w, 0, 6.90)); fill(b, f2, (-w, -.45, 6.90, 8.28)); fill(b, f2, (.45, w, 6.90, 8.28)); fill(b, f2, (-w, w, 8.28, H)); win_light(b, fr, 7.59, key_seed(seed, "w", k))
        else:
            fill(b, f2, (-w, -r - .1, 0, zc + rise + .2)); fill(b, f2, (r + .1, w, 0, zc + rise + .2)); fill(b, f2, (-w, w, zc + rise + .2, H)); g = np.linspace(-a0, a0, 13); P = [((Ra + .12) * math.sin(q), ac + (Ra + .12) * math.cos(q)) for q in g]; prism(b, ccw([*P, (r + .12, zc + rise + .25), (-r - .12, zc + rise + .25)]), f2, .02, GRIT, 6, grime=.95)
            slit_disc(b, fr, 7.62, key_seed(seed, "o", k))
    n = 15; a = np.linspace(-a0, a0, n + 1)                  # five rings of arch stones make the vault, walls of coursed stone below
    Y = np.linspace(-TX - .07, TX + .07, 6); f = (V(0, 0, ac), F["r"][0][1])
    for j in range(5):
        for i in range(n):
            q = np.linspace(a[i] + .0008, a[i + 1] - .0008, 4); o = Ra + ((.42 if i % 2 else .34) if j in (0, 4) else .30); o += .08 * (i == n // 2 and j in (0, 4)); out = [(Ra * math.sin(p), Ra * math.cos(p)) for p in q] + [(o * math.sin(p), o * math.cos(p)) for p in q[::-1]]; bracket(b, (V(Y[j + 1] - .002, 0, ac), f[1]), out, Y[j + 1] - Y[j] - .004, key_seed(seed, "v", j, i), LIME)
    for s in (-1, 1):
        fi = frame((0, s * r, 0), (0, -s, 0)); coursed(b, fi, -TX + .03, 2 * TX - .06, [zc / 5] * 5, .6, 1.1, key_seed(seed, "pw", s), 0., us=1, depth=.22, spacing=.24, moss=.15); fill(b, (at(fi, 0, 0, -.19), fi[1]), (-TX + .24, TX - .24, 0, zc + .3))
        jz = np.linspace(0, zc, 6)
        for e in (-1, 1):
            fr = F["r" if e > 0 else "l"][0]
            for i, (p, q) in enumerate(zip(jz[:-1], jz[1:])): L_ = .38 if i % 2 else .56; u = s * e; hewf(b, fr, *sorted((u * r, u * (r + L_))), p, q, -.40, .035, key_seed(seed, "ja", s, e, i), r=.024)
            hewf(b, fr, *sorted((s * e * (r - .05), s * e * (r + .56))), zc - .02, zc + .16, -.44, .10, key_seed(seed, "im", s, e), r=.022)
        p = V(0, s * (r - .02), 2.75); q = spline([p, p + V(0, -s * .22, .14), p + V(0, -s * .46, .08), p + V(0, -s * .50, -.06)], 14); lathe(b, [(0, 0), (.09, 0), (.09, .016), (0, .03)], p, (0, -s, 0), 14, GIRON, 3); tube(b, q, .016, GIRON, 8, 4); street_lantern(b, tuple(q[-1]), .17, .60, key_seed(seed, "la", s))
        ctx.hbox(-TX, TX, *sorted((s * r, s * TY)), 0, zc + .02)
    road_top(ctx, b, -TX, TX, key_seed(seed, "rd"), wmax=PW - .01)
    z = H
    for i, (hh, o) in enumerate(((.24, .12), (.28, .26))): rect_band(b, TX, TY, z, z + hh, o, key_seed(seed, "c", i)); z += hh
    rect_band(b, TX - .02, TY - .02, z, z + .62, .10, key_seed(seed, "pa"), .30, .7, 1.2); rect_band(b, TX - .02, TY - .02, z + .62, z + .76, .15, key_seed(seed, "pc"), .42, .8, 1.3)
    zr = z + .10; slab_grid(b, np.array([[(x, y, zr) for y in np.linspace(-TY + .2, TY - .2, 7)] for x in np.linspace(-TX + .2, TX - .2, 5)]), .012, LEAD, 6, grime=.7, moss=.2); [rod(b, (-TX + .2, y, zr + .012), (TX - .2, y, zr + .012), .028, LEAD, 6, 8, grime=.6) for y in np.arange(-5, 6) * .72]; fill(b, (V(0, 0, 0), I3), (-TX + .1, TX - .1, -TY + .1, TY - .1), zr - .07)
    for s in (-1, 1): lathe(b, [(0, 0), (.055, 0), (.055, .42), (.045, .42), (0, .40)], (s * 1.2, -TY - .26, z + .06), (0, -1, 0), 12, COPPER_DARK, 4)
    q = np.linspace(-a0, a0, 7); [ctx.hulls.append([(x, (Ra + d) * math.sin(p), ac + (Ra + d) * math.cos(p)) for x in (-TX, TX) for d in (0, .4) for p in (p0, p1)]) for p0, p1 in zip(q[:-1], q[1:])]; ctx.hbox(-TX, TX, -TY, TY, zc + rise + .30, z + .1); [ctx.hbox(-TX, TX, *sorted((s * (r - .0), s * TY)), zc, zc + rise + .3) for s in (-1, 1)]
    for s in (-1, 1): ctx.hbox(s * TX - .3 if s > 0 else -TX - .1, TX + .1 if s > 0 else -TX + .3, -TY, TY, z, z + .76); ctx.hbox(-TX, TX, *sorted((s * (TY - .3), s * (TY + .1))), z, z + .76)
    return udone(ctx, pivot="centre of the tower, z = 0 at road level", connections=[("bridge", (TX, 0, 0), (1, 0, 0)), ("land", (-TX, 0, 0), (-1, 0, 0)), ("foot", (0, 0, 0), (0, 0, -1))], view=dict(az=-32, eye=1.7, ground_z=-.06, fill=1.0), close=dict(at=(TX, 0, 2.6), az=-28, pitch=2, dist=8.), notes="Upper part of the bridge tower: a passage 6.2 m wide for the road and both footways, vaulted over, with lanterns, a window on each side and a flat lead-drained top. The top cannot be reached.")
def rect_band(b, dx, dy, z0, z1, out, seed, depth=.30, lo=.8, hi=1.3, moss=.18):
    for k, (fr, hw) in rect_frames(dx, dy).items():
        e = hw + out if k in "fb" else hw - depth - .004; x = -e
        for i, l in enumerate(split_len(2 * e, lo, hi, np.random.default_rng(key_seed(seed, k)))): hewf(b, fr, x, x + l, z0, z1, -depth, out, key_seed(seed, k, i), moss=moss, r=.026); x += l
def win_light(b, fr, zc, seed, w=.45, h=1.38):
    z0, z1 = zc - h / 2, zc + h / 2; hewf(b, fr, -w - .26, w + .26, z0 - .18, z0, -.36, .09, key_seed(seed, "s"), r=.03); hewf(b, fr, -w - .22, w + .22, z1, z1 + .28, -.36, .035, key_seed(seed, "h")); jambs(b, fr, w, .15, np.linspace(z0, z1, 4), key_seed(seed, "j"), .36, .03)
    D = (at(fr, 0, 0, -.20), fr[1]); prism(b, [(-w, z0), (w, z0), (w, z1), (-w, z1)], (at(fr, 0, 0, -.225), fr[1]), .008, HGLASS, 3); [tb(b, D, *q, -.035, .025, P_DEEP, key_seed(seed, i), g, checks=0, r=.004) for i, (q, g) in enumerate((((-w, -w + .07, z0, z1), "v"), ((w - .07, w, z0, z1), "v"), ((-w + .07, w - .07, z0, z0 + .08), "u"), ((-w + .07, w - .07, z1 - .07, z1), "u"), ((-.035, .035, z0 + .08, z1 - .07), "v"), ((-w + .07, w - .07, zc - .02, zc + .02), "u")))]
def slit_disc(b, fr, zc, seed, R=.52):
    """Round light over the arch, blind: stone ring, dark glass set back."""
    arch_ring(b, (at(fr, 0, zc, .05), fr[1]), R, R + .26, .10, 12, seed, 0, 2 * math.pi); prism(b, [(R * 1.05 * math.cos(q), zc + R * 1.05 * math.sin(q)) for q in np.linspace(0, 2 * math.pi, 33)[:-1]], (at(fr, 0, 0, .022), fr[1]), .02, HGLASS, 4); [rod(b, at(fr, -R * math.cos(q), zc - R * math.sin(q), .034), at(fr, R * math.cos(q), zc + R * math.sin(q), .034), .014, GIRON, 5, 8) for q in np.arange(4) * math.pi / 4]; ring(b, at(fr, 0, zc, .034), R * .42, .014, fr[1][:, 2] + V(0, 0, 1e-3), GIRON, 5, 24, 6)

def tower_foot(seed):
    ctx = Ctx(seed); b = ctx.b; n = 25; zs = [round(FOOT + .62 + i * (-FOOT - .62 - .34) / n, 4) for i in range(n + 1)]; zs[-1] = -.34; p0 = [FOOT, FOOT + .62]; dp = .35
    ashlar(b, -TX - dp, TX + dp, -TY - dp, TY + dp, p0, key_seed(seed, "p"), .9, 1.4, depth=.5, core=False, spacing=.24, amp=.010, chips=.03, rr=.03, dome=.02); ashlar(b, -TX, TX, -TY, TY, zs, key_seed(seed, "b"), .75, 1.30, depth=.28, core=False, moss=.14, spacing=.24, amp=.008, chips=.026, rr=.026, dome=.022)
    for k, (fr, hw) in rect_frames(TX - .25, TY - .25).items(): fill(b, fr, (-hw + .004, hw - .004, FOOT + .1, -.05))
    fill(b, (V(0, 0, FOOT + .56), I3), (-TX - .3, TX + .3, -TY - .3, TY + .3)); rect_band(b, TX, TY, -.34, 0, .16, key_seed(seed, "c"), .6)
    fill(b, (V(0, 0, 0), I3), (-TX + .1, TX - .1, -TY + .1, TY - .1), -.03)
    g = float(math.atan2(XE, ZS - AZ)); fr = frame((TX, 0, 0), (1, 0, 0))                        # sloping springing stones for the three ribs, with a corbel course below
    for i, y in enumerate(RIBS):
        c = np.array([HS - XE, ZS]); lo_, hi_ = c + .58 * np.array([math.sin(g), -math.cos(g)]), c + .58 * np.array([-math.sin(g), math.cos(g)]); q = ccw([(-.45, ZS - 1.05), (lo_[0] - .30, ZS - 1.05), (lo_[0], ZS - .72), tuple(lo_), tuple(hi_), (-.45, hi_[1] + .10)]); F_ = (V(TX, y - .52, 0), np.stack([V(1, 0, 0), V(0, 0, 1), V(0, -1, 0)], 1)); bracket(b, F_, q, 1.04, key_seed(seed, "sp", i), LIME)
        ctx.hulls.append([(TX + u, y + s * .52, v) for u, v in q for s in (-1, 1)])
        [hewf(b, fr, y - w, y + w, ZS - 1.05 - h1, ZS - 1.05 - h0, -.3, o, key_seed(seed, "co", i, h0), r=.03) for w, h0, h1, o in ((.60, 0, .34, .36), (.52, .34, .66, .18))]
    for s in (-1, 1):                                        # mooring rings and a ladder of iron rungs down to low water
        ff = rect_frames(TX, TY)["f" if s < 0 else "b"][0]; [(ring(b, at(ff, u, QZ + .35, .11), .15, .021, ff[1][:, 2] * .35 + V(0, 0, 1), IRON, 4, 24, 8), lathe(b, [(0, 0), (.09, 0), (.09, .02), (0, .035)], at(ff, u, QZ + .50, .02), ff[1][:, 2], 14, IRON, 5), ring(b, at(ff, u, QZ + .50, .055), .045, .016, (0, 0, 1), IRON, 6, 14, 6)) for u in (-1.5, 1.5)]
        [tube(b, [at(ff, -.21, z, -.03), at(ff, -.21, z, .15), at(ff, -.19, z, .17), at(ff, .19, z, .17), at(ff, .21, z, .15), at(ff, .21, z, -.03)], .013, IRON, 7, 5) for z in np.arange(QZ - 2.6, QZ + 1.4, .30)]
    [tide_growth(b, f_, -h_ + .1, h_ - .1, QZ, key_seed(seed, "wd", k), zs) for k, (f_, h_) in rect_frames(TX, TY).items()]
    ctx.hbox(-TX, TX, -TY, TY, FOOT, 0.); ctx.hbox(-TX - dp, TX + dp, -TY - dp, TY + dp, FOOT, FOOT + .62)
    sp = [(TX * 0 + u * (1 if s < 0 else -1), s * TY, QZ + .4, 1.2, .10) for s in (-1, 1) for u in (-1.5, 1.5)]
    return hdone(ctx, off=-QZ, spots=sp, pivot="centre of the tower, z = 0 at road level, 8 m above the quay", connections=[("head", (0, 0, 0), (0, 0, 1)), ("bridge", (TX, 0, 0), (1, 0, 0)), ("land", (-TX, 0, 0), (-1, 0, 0))], view=dict(az=-38, eye=2.4, ground_z=FOOT, fill=1.0), close=dict(at=(TX, -1.2, ZS), az=-40, pitch=-6, dist=6.5), notes="Lower part of the bridge tower, from the sea bed (12.4 m below the road) to the road, with weed and tide marks for a quay 8 m below the road, three springing stones for the iron ribs on +X, mooring rings and iron rungs. For the other bank turn it by 180 degrees.")

LA, LY = 8.0, 3.58                                          # length and half width of the land arch
def land_arch(seed):
    ctx = Ctx(seed); b = ctx.b; r = 3.05; zc = -4.30; ch = .46; top = -.30; n = int(round((top - FOOT) / ch)); zs = [round(FOOT + i * (top - FOOT) / n, 4) for i in range(n + 1)]; xm = LA / 2
    for s in (-1, 1):
        fr = frame((0 if s < 0 else LA, s * LY, 0), (0, s, 0)); st = [q for i, (a, c) in enumerate(zip(zs[:-1], zs[1:])) for q in courses(LA, [c - a], .75, 1.30, key_seed(seed, s, i), 0, a, True, 0.)]; wall_face(b, fr, st, clip=arc_clip(xm, zc, r + .20, r + .20, zc), depth=.28, joint=.010, rr=.024, dome=.020, amp=.007, chips=.024, spacing=.24, moss=.15, mat=LIME)
        f2 = (at(fr, 0, 0, -.25), fr[1]); g = np.linspace(0, math.pi, 25); P = [(xm + (r + .1) * math.cos(q), zc + (r + .1) * math.sin(q)) for q in g]; prism(b, ccw([(LA - .001, FOOT), (LA - .001, top + .1), (.001, top + .1), (.001, FOOT), (xm - r - .1, FOOT), *P[::-1], (xm + r + .1, FOOT)]), f2, .02, GRIT, 7, grime=.95)
        [tide_growth(b, fr, a, c, QZ, key_seed(seed, "wf", s, a), zs) for a, c in ((.03, xm - r - .05), (xm + r + .05, LA - .03))]
        x = 0.                                               # string course and parapet
        for i, l in enumerate(split_len(LA, .8, 1.2, np.random.default_rng(key_seed(seed, "sc", s)))): hewf(b, fr, x, x + l, -.30, -.006, -.45, .14, key_seed(seed, "sc", s, i), r=.026, moss=.2); x += l
        for o, d in ((0., 1), (-.42, -1)): f3 = frame((0 if s * d < 0 else LA, s * (LY + o + .02), 0), (0, s * d, 0)); coursed(b, f3, 0, LA, [.30, .28, .27], .5, .95, key_seed(seed, "pp", s, d), 0. if d > 0 else .0, periodic=True, depth=.20, spacing=.24, moss=.2)
        x = 0.
        for i, l in enumerate(split_len(LA, .8, 1.25, np.random.default_rng(key_seed(seed, "cp", s)))): hewf(b, fr, x, x + l, .855, .985, -.47, .09, key_seed(seed, "cp", s, i), r=.030, moss=.35); x += l
        ctx.hbox(0, LA, *sorted((s * (LY - .42), s * (LY + .04))), 0, .985)
    k = 17; a = np.linspace(0, math.pi, k + 1); Y = np.linspace(-LY - .05, LY + .05, 8); R_ = np.stack([V(1, 0, 0), V(0, 0, 1), V(0, -1, 0)], 1)       # barrel vault in seven rings
    for j in range(7):
        for i in range(k):
            q = np.linspace(a[i] + .0012, a[i + 1] - .0012, 4); o = r + ((.46 if i % 2 else .38) + .10 * (i == k // 2) if j in (0, 6) else .30); out = [(r * math.cos(p), r * math.sin(p)) for p in q] + [(o * math.cos(p), o * math.sin(p)) for p in q[::-1]]; bracket(b, (V(xm, Y[j] + .002, zc), R_), out, Y[j + 1] - Y[j] - .004, key_seed(seed, "v", j, i), LIME)
    for s in (-1, 1):                                        # inner faces of the two half piers
        fi = frame((xm + s * r, 0, 0), (-s, 0, 0)); coursed(b, fi, -LY + .02, 2 * LY - .04, [(zc - FOOT) / 8 * .5] * 16, .75, 1.3, key_seed(seed, "in", s), FOOT, depth=.26, spacing=.24, moss=.18); fill(b, (at(fi, 0, 0, -.22), fi[1]), (-LY + .24, LY - .24, FOOT, zc + .4)); hewf(b, fi, -LY - .06, -LY / 3, zc - .22, zc - .01, -.3, .09, key_seed(seed, "i0", s), r=.026); hewf(b, fi, -LY / 3, LY / 3, zc - .22, zc - .01, -.3, .09, key_seed(seed, "i1", s), r=.026); hewf(b, fi, LY / 3, LY + .06, zc - .22, zc - .01, -.3, .09, key_seed(seed, "i2", s), r=.026)
        tide_growth(b, fi, -LY + .1, LY - .1, QZ, key_seed(seed, "wi", s), [FOOT + (zc - FOOT) / 16 * i for i in range(17)], .012)
        ctx.hbox(*sorted((xm + s * r, xm + s * xm)), -LY, LY, FOOT, zc)
    for e_, q_ in ((V(0, 0, 0), (-1, 0, 0)), (V(LA, 0, 0), (1, 0, 0))): fill(b, frame(tuple(e_ - V(*q_) * .006), q_), (-LY + .24, LY - .24, FOOT, -.20), .0, .02)       # rubble face of the joint
    road_top(ctx, b, 0, LA, key_seed(seed, "rd"), wmax=LY - .40); fill(b, (V(0, 0, 0), I3), (0.001, LA - .001, -LY + .2, LY - .2), -.16)
    q = np.linspace(0, math.pi, 9)
    for q0, q1 in zip(q[:-1], q[1:]): x0, x1 = sorted((xm + r * math.cos(q0), xm + r * math.cos(q1))); z = zc + r * min(math.sin(q0), math.sin(q1)); ctx.hulls.append([(xm + r * math.cos(p), y, zc + r * math.sin(p)) for p in (q0, q1) for y in (-LY, LY)] + [(x, y, -.45) for x in (x0, x1) for y in (-LY, LY)])
    [ctx.hbox(*sorted((xm + s * r, xm + s * xm)), -LY, LY, zc, -.45) for s in (-1, 1)]
    return hdone(ctx, off=-QZ, module=(LA, 0, 0), clips=tile_clips(0, LA, cap=True), pivot="start of the bay on the centre line of the road, z = 0 at road level", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (LA, 0, 0), (1, 0, 0))], view=dict(az=-62, eye=2.4, ground_z=FOOT, fill=1.0), close=dict(at=(LA / 2, -LY, -1.6), az=-70, pitch=-6, dist=7.), notes="Stone bay that carries the road from the bridge tower to the bank: arch of 6.1 m, road of setts, flagged footways and parapets. Bays butt at x = 0 and 8, each brings half a pier. The foot reaches 12.4 m below the road; on rising ground it simply disappears in the slope.")
