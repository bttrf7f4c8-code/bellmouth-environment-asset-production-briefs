"""ORRA-1586..1589, 2086..2089, 2586..2589: gangways, stairs to the water, floats and slipways in three conditions."""
from hc_base import *
def deck_edge(g, x0, x1, y, seed, h=.06, w=.07, mat=TIMBER): tb(g, FL, x0, x1, y - w / 2, y + w / 2, .0, h, mat, seed, checks=1, step=.6, r=.014, wear=.008)
def rail_posts(b, xs, y, seed, h=1.0, z=(.52, .98), mat=TIMBER, w=.07, top=(.095, .055), low=-.18):
    """Timber hand rail along x: posts bolted to the string, mid rail, rounded top rail."""
    s = 1 if y > 0 else -1
    for k, x in enumerate(xs): tb(b, FL, x - w / 2, x + w / 2, y - w / 2, y + w / 2, low, h - .03, mat, key_seed(seed, "p", k), "w", checks=1, step=.5, r=.010); [bolt(b, (x, y + s * w / 2, q), (0, s, 0), .012, 3) for q in (low + .05, low + .13)]
    x0, x1 = xs[0] - .10, xs[-1] + .10; tb(b, FL, x0, x1, y - s * .055 - .018, y - s * .055 + .018, z[0] - .045, z[0] + .045, mat, key_seed(seed, "m"), checks=1, step=.8); tb(b, FL, x0, x1, y - top[0] / 2, y + top[0] / 2, h - .03, h - .03 + top[1], mat, key_seed(seed, "t"), checks=1, step=.6, r=.018, wear=.008)
def slip_core(ctx, L_, HW, seed, h=1.25, moss=.25):
    """Side walls and filling of a slipway piece, built flat."""
    b = ctx.b
    for s in (-1, 1): f = frame((0, s * (HW - .02), 0), (0, s, 0)); coursed(b, f, 0, L_, [.36, .34, .325], .7, 1.15, key_seed(seed, "sd", s), -h, us=-s if s > 0 else 1, periodic=True, depth=.26, moss=moss, rr=.026, dome=.020)
    masonry_box(b, .002, L_ - .002, -HW + .24, HW - .24, -h, -.19, 3)
def curbs(b, L_, HW, seed, w=.20, top=.12, h=.34, sides=(-1, 1), **k):
    for s in sides:
        for a, c, _, _, sid in courses(L_, [h], .6, 1.05, key_seed(seed, "cu", s) % 9999, 0, 0, True, 0.): hew(b, (c - a - .010, w, h), ((a + c) / 2, s * (HW - w / 2), top - h / 2), I3, LIME, sid, **{**dict(r=.028, amp=.007, chips=.026, moss=.22, grime=.55), **k})
def pontoon_frame(b, X, Y, zd, seed, joists=(-1.32, -.44, .44, 1.32)):
    for y in joists: tb(b, FL, -X + .02, X - .02, y - .055, y + .055, zd - .20, zd - .046, TIMBER, key_seed(seed, "j", y), checks=1, step=1.1, grime=.8)
    for x in (-X + .06, X - .06): tb(b, FL, x - .05, x + .05, -Y + .01, Y - .01, zd - .24, zd - .046, TIMBER, key_seed(seed, "e", x), "v", checks=1, step=.9, r=.012, grime=.75)
def guides(b, Y, z, seed, xs=(-1.35, 1.35), mat=IRON):
    """Collars for 0.34 m guide posts, at the same places as on ORRA-0088."""
    for x in xs: loop(b, (x, 1.81, z), .225, .020, (0, 0, 1), mat, key_seed(seed, x), 34, 8, grime=.7); [rod(b, (x + e, Y - .02, z), (x + e * .8, 1.81 - .195, z), .017, mat, 4, 8) for e in (-.13, .13)]; lobox(b, (.38, .012, .14), (x, Y + .004, z), hk.X3, mat, 5, .0005, .8)
GUIDEPTS = [("guide post 1", (-1.35, 1.81, 0), (0, 0, 1)), ("guide post 2", (1.35, 1.81, 0), (0, 0, 1))]
def side_weed(b, P, N, seed, L=.17, n=4):
    g = np.random.default_rng(seed); P, N = np.asarray(P, float), np.asarray(N, float); return fronds(b, np.repeat(P, n, 0) + g.normal(0, .025, (len(P) * n, 3)) * (1, .3, .2), np.repeat(N, n, 0), L, .021, seed)

# ================================================================ V4: tide and damp
def gangway_tidal(seed):
    ctx = Ctx(seed); b = ctx.b; g = Buf(); L_, W, xg, rr = 8., .60, 4.9, .085; an = math.asin((1.25 - rr - .20) / (L_ - .15)); r = np.random.default_rng(seed)
    for s in (-1, 1): tb(g, FL, -.02, L_, s * W - .045, s * W + .045, -.26, -.01, TIMBER, key_seed(seed, "st", s), checks=3, step=.45, r=.020, wear=.016, grime=.8); flat(g, frame((0, s * (W + .045), 0), (0, s, 0)), rect(*sorted((s * -(xg - .3), s * -(L_ - .02))), -.21, -.06) if s > 0 else rect(xg - .3, L_ - .02, -.21, -.06), .008, .008, seed=4, grime=.95); [bolt(g, (x, s * (W + .053), -.135), (0, s, 0), .014, 3) for x in np.arange(xg - .15, L_ - .05, .55)]
    planks(g, .0, xg - .01, -W - .075, W + .075, key_seed(seed, "pk"), "v", .036, .045, .15, .20, .012, joists=(-W, W), rag=.012, moss=.25)
    for k in range(10): x = .35 + .45 * k; tb(g, FL, x - .02, x + .02, -.50, .50, .036, .058, TIMBER, key_seed(seed, "bt", k), "v", checks=0, r=.008, wear=.008)
    for y in np.linspace(-W + .055, W - .055, 19): flat(g, frame((xg, y, 0), (0, -1, 0)), rect(.005, L_ - xg - .05, -.020, .020), .003, .006, seed=int(100 + y * 50), grime=.95)                       # grating: bearing bars on edge
    for x in np.arange(xg + .06, L_ - .05, .12): rod(g, (x, -W + .02, .008), (x, W - .02, .008), .0055, IRON, int(x * 100), 6, grime=.95)
    for x in (xg + .02, xg + 1.05, xg + 2.1, L_ - .10): tb(g, FL, x - .04, x + .04, -W + .046, W - .046, -.115, -.024, TIMBER, key_seed(seed, "cb", x), "v", checks=0, step=.6, grime=.9)
    for x in (1.2, 2.6, 3.9): tb(g, FL, x - .045, x + .045, -W + .046, W - .046, -.20, -.10, TIMBER, key_seed(seed, "cd", x), "v", checks=0, step=.6, grime=.9)
    rod(g, (L_ - .15, -W - .02, -.20), (L_ - .15, W + .02, -.20), rr, IRON, 6, 26, grime=.95); [flat(g, frame((L_ - .15, s * (W + .047), -.20), (0, s, 0)), [(-.10, .16), (-.06, -.05), (.06, -.05), (.10, .16)], .010, .010, seed=5) for s in (-1, 1)]
    st = (.25, 1.75, 3.25, 4.75, 6.25, 7.65); tops = []
    for k, x in enumerate(st):
        if k == 4: rod(g, (x, W + .06, -.18), (x + .015, W + .062, .20), .013, IRON, 5, 9, grime=.95); continue                                  # this one has rusted through
        bend = .05 * (k == 5); tube(g, [(x, W + .06, -.18), (x, W + .06, .4), (x + bend, W + .06 + bend, .95)], .014, IRON, 9, key_seed(seed, "sn", k), grime=.85); loop(g, (x + bend, W + .06 + bend, .965), .030, .008, (1, 0, 0), IRON, 4, 16, 6); tops.append((x + bend, W + .06 + bend, .965))
        lobox(g, (.075, .010, .16), (x, W + .053, -.13), hk.X3, IRON, 4, .0004, .9)
    for p, q in zip(tops[:-1], tops[1:]): line(g, p, q, .07 if q[0] - p[0] < 2 else .20, .013, key_seed(seed, p[0]))
    for s in (-1, 1): sweep(g, [(.10, s * .42, .044), (-.10, s * .42, .044), (-.15, s * .42, .02), (-.155, s * .42, -.12)], .07, .012, (0, 1, 0), IRON, 7, .8)
    dz = -.050; tilt(b, g, an, (0, 0, dz)); tilt_hull(ctx, an, (0, 0, dz), 0, L_, -W - .07, W + .07, -.15, .036); tilt_hull(ctx, an, (0, 0, dz), .2, L_ - .2, W + .04, W + .09, .036, .98)
    R = rot("y", an); q = np.array([(x, s * (W + .055), z) for s in (-1, 1) for x, z in zip(r.uniform(5.6, L_ - .1, 46), r.uniform(-.25, -.05, 46))]); side_weed(b, q @ R.T + (0, 0, dz), np.stack([0 * q[:, 0], np.sign(q[:, 1]), 0 * q[:, 0]], 1), seed); q = np.array([(x, y, -.02) for x, y in zip(r.uniform(6.2, L_ - .2, 26), r.uniform(-.5, .5, 26))]); side_weed(b, q @ R.T + (0, 0, dz), np.c_[r.normal(0, 1, (26, 2)), np.zeros(26)] / 1.4, seed + 1, .2, 3)
    return hdone(ctx, off=.12, module=None, pivot="middle of the quay edge, z = 0 at the walking surface; the gangway falls along +X", connections=[("quay", (0, 0, 0), (-1, 0, 0)), ("foot", (round((L_ - .15) * math.cos(an), 3), 0, -1.25), (0, 0, -1))], view=dict(az=-60, eye=1.7, fill=.92, ground_z=-1.25), close=dict(at=(5.4, 0, -.80), az=-62, pitch=28, dist=2.3),
        notes="Gangway of 8 m whose lower 3 m lie in the splash of high water: iron grating there instead of planks, iron cheek plates, one stanchion rusted through, the last one bent. The iron roller stands on the half-tide landing ORRA-1581 (-1.25). Falls 7 degrees, 1.1 m clear, rope on one side.")
def stair_wallsteps(seed):
    ctx = Ctx(seed); b = ctx.b; n, rs, tr, P_ = 7, 1.25 / 7, .33, 1.02; r = np.random.default_rng(seed)
    for k in range(n):
        z = -rs * (k + 1); x0 = tr * k; wd = tr + .07 if k < n - 1 else tr + .45; low = z < HIGH + .12
        _tread(b, x0 - .035, wd - .006, P_, z, key_seed(seed, "s", k), low)
        hew(b, (wd * .62, .46, .20), (x0 + wd * .5 - .035, -.09, z - .185 - .10), rot("x", 0), LIME, key_seed(seed, "c", k), r=.05, amp=.010, chips=.03, moss=.25 if low else .1, grime=.75); ctx.hbox(x0 - .03, x0 + wd - .035, -P_, .0, z - .185, z)
    xs = [(k, tr * k + tr / 2 - .02) for k in (0, 2, 4, 6)]; T = []
    for k, x in xs: z = -rs * (k + 1); e = r.uniform(-.02, .03); tube(b, [(x, -P_ + .085, z - .04), (x, -P_ + .085, z + .5), (x + e, -P_ + .075 - abs(e), z + .90)], .016, IRON, 10, key_seed(seed, "po", k), grime=.85); lathe(b, [(0, 0), (.046, 0), (.040, .012), (.018, .016)], (x, -P_ + .085, z - .012), n=14, mat=LEAD, seed=k); loop(b, (x + e, -P_ + .075 - abs(e), z + .925), .034, .009, (1, 0, 0), IRON, 5, 18, 7); T.append(V(x + e, -P_ + .075 - abs(e), z + .925))
    for p, q in zip(T[:-1], T[1:]): t = np.linspace(0, 1, 9)[:, None]; Q = p * (1 - t) + q * t; Q[:, 2] -= .30 * (t * (1 - t))[:, 0]; chain(b, Q, .0085, 4)
    chain(b, [T[0], T[0] + (-.16, .03, -.20), T[0] + (-.30, .20, -.62)], .0085, 5); ctx.hulls.append([(x, y, z + h) for (x, z) in ((T[0][0], T[0][2] - .9), (T[-1][0], T[-1][2] - .9)) for y in (-P_ + .05, -P_ + .11) for h in (.05, .92)])
    q, N = [], []
    for k in range(4, n):
        z = -rs * (k + 1); m = 26 if k < n - 1 else 50; x1 = tr * k + (tr if k < n - 1 else tr + .40); q += [(x, -P_ - .002, z - .06) for x in r.uniform(tr * k, x1, m // 2)] + [(x1 + .0, y, z - .07) for y in r.uniform(-P_ + .05, -.1, m // 2)]; N += [(0, -1, 0)] * (m // 2) + [(1, 0, 0)] * (m // 2)
    side_weed(b, q, N, seed, .15, 3); return hdone(ctx, module=None, spots=[(x, -P_ + .08, -rs * (k + 1), .2, .06) for k, x in xs], pivot="on the quay edge at the head of the flight: y = 0 quay face, z = 0 walking surface; the steps fall along +X and stand out 1.02 m over the water (-Y)", connections=[("top", (-.03, -.5, 0), (-1, 0, 0)), ("quay", (0, 0, 0), (0, 1, 0)), ("landing", (round(tr * n + .37, 3), -.5, -1.25), (1, 0, 0))], view=dict(az=-52, eye=1.2, fill=.92), close=dict(at=(.75, -.5, -.45), az=-58, pitch=30, dist=1.9),
        notes="Stone steps that stand out of the quay wall, trodden hollow by up to 36 mm, each on a corbel, with a slack chain on iron posts. Seven steps of 0.179 x 0.33 m from the quay to -1.25, the level of the half-tide landing ORRA-1581. The stones bed 0.24 m into ORRA-0082 or ORRA-1582. The lower three are under water at high tide.")
def _tread(b, x0, wd, P_, z, sid, low):
    """One step stone, worn hollow across its length (the stone runs along y)."""
    return dished(b, (P_ + .24, wd, .185), (x0 + wd / 2, -P_ / 2 + .12, z - .0925), .036, sid, R=rot("z", math.pi / 2), cx=.0, wx=.26, front=-1, moss=.4 if low else .12, grime=.6, step=(.075, .06, .06))
def pontoon_tanks(seed):
    ctx = Ctx(seed); b = ctx.b; X, Y, zd, R = 2., 1.5, .40, .40; r = np.random.default_rng(seed); zc = -.12
    for s in (-1, 1):
        y = s * .92; e = .12; pr = [(0, -1.94), (R * .55, -1.925), (R * .88, -1.875), (R, -1.80), (R, 1.80), (R * .88, 1.875), (R * .55, 1.925), (0, 1.94)]; lathe(b, pr, (0, y, zc), (1, 0, 0), 34, GIRON, key_seed(seed, "tk", s), grime=.75)
        for x in (-1.752, -.62, .62, 1.752): lathe(b, [(R, x - .045), (R + .010, x - .045), (R + .010, x + .045), (R, x + .045)], (0, y, zc), (1, 0, 0), 34, GIRON, 5, grime=.85); t = np.arange(20) * math.pi / 10; [rivets(b, np.stack([0 * t + x + q, y + (R + .010) * np.cos(t), zc + (R + .010) * np.sin(t)], 1), np.stack([0 * t, np.cos(t), np.sin(t)], 1), .009, 6, IRON) for q in (-.024, .024)]
        for x in (-1.35, 0, 1.35): t = np.linspace(-.15, math.pi + .15, 17); sweep(b, np.stack([0 * t + x, y + (R + .012) * np.cos(t), zc + (R + .012) * np.sin(t)], 1), .06, .010, (1, 0, 0), IRON, 7, .9); [ts(b, (x, y + e2 * (R + .02), zc - .04), (x, y + e2 * (R + .02), zd - .20), .05, .012, IRON, 8, up=(0, 1, 0), checks=0, r=.003) for e2 in (-1, 1)]
        lathe(b, [(0, 0), (.055, 0), (.055, .03), (.035, .035), (.035, .06), (0, .062)], (-1.1 * s, y, zc + R), (0, 0, 1), 14, BRASS, 9); N = r.uniform(0, 1, 70); a = r.choice([-1, 1], 70) * r.uniform(.05, 1.0, 70) + np.where(r.random(70) < .5, 0, math.pi); a = np.where(np.sin(a) > .35, -a, a); P = np.stack([r.uniform(-1.8, 1.8, 70), y + R * np.cos(a), zc + R * np.sin(a)], 1); Q = np.stack([0 * a, np.cos(a), np.sin(a)], 1); k = P[:, 2] < .0; fronds(b, np.repeat(P[k], 3, 0) + r.normal(0, .02, (k.sum() * 3, 3)) * (1, 0, 0), np.repeat(Q[k], 3, 0), .18, .022, seed); barnacles(b, P + (0.03, 0, 0), Q, 6, .012)
    pontoon_frame(b, X, Y, zd, seed); slats(b, -X, X, -Y, Y, key_seed(seed, "dk"), zd, .046, (.11, .14), .022, "v", moss=.4, joists=(-1.32, -.44, .44, 1.32), rag=.012)
    for y in (-Y + .05,): tb(b, FL, -X, X, y - .05, y + .05, zd, zd + .07, TIMBER, key_seed(seed, "kb"), checks=2, step=.5, r=.022, wear=.014)
    for x in (-1.5, 1.5): cleat(b, (x, -Y + .24, zd), 0, 4)
    for s in (-1, 1): x = np.linspace(-1.9, 1.9, 49); tube(b, np.stack([x, 0 * x + s * (Y + .02), zd - .14 - .10 * np.abs(np.sin(np.pi * (x + 1.9) / .95))], 1), .022, ROPE, 8, 6 + s, wet=.5, grime=.8)
    guides(b, Y, zd - .12, seed); b.paint(tide(FLOAT)); ctx.hbox(-X, X, -Y, Y, zd - .24, zd); [ctx.hbox(-1.9, 1.9, s * .92 - .38, s * .92 + .38, -.50, zd - .24) for s in (-1, 1)]
    return hdone(ctx, wet=False, module=(4, 3, 0), spots=[(x, s * (Y + .01), zd - .12, .4, .1) for x in (-1.35, 1.35) for s in (1,)], pivot="centre of the float, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.40", connections=[("gangway", (-.7, 0, zd), (-1, 0, 0)), ("x-", (-X, 0, zd), (-1, 0, 0)), ("x+", (X, 0, zd), (1, 0, 0)), ("berth", (0, -Y, zd), (0, -1, 0))] + GUIDEPTS, view=dict(az=-56, eye=1.6, fill=.92), close=dict(at=(1.2, -1.2, .1), az=-58, pitch=16, dist=2.1),
        notes="Pontoon on two riveted iron tanks, rusted and overgrown along the waterline, with an open slatted deck. Same size, deck height and guide collars as ORRA-0088, so either can take the other's place. Rough check: the tanks displace about 1.2 t at this draught.")
def _cobbles(b, c, rx, ry, n, seed, z=-.12, lo=.06, hi=.17):
    g = np.random.default_rng(seed)
    for i in range(n): a, q = g.uniform(0, 6.283), math.sqrt(g.random()); s = g.uniform(lo, hi) * V(1.25, 1., .75) * g.uniform(.8, 1.2, 3); hew(b, s, (c[0] + rx * q * math.cos(a), c[1] + ry * q * math.sin(a), z + s[2] * .22), rot("z", g.uniform(0, 3.1)) @ rot("x", g.uniform(-.3, .3)), LIME if g.random() < .6 else BASALT, int(g.integers(1e6)), r=min(s) * .42, amp=.006, chips=.0, moss=.25, grime=g.uniform(.4, .9))
def slip_washed(seed):
    ctx = Ctx(seed); b = ctx.b; L_, HW, S_ = 4., 2., 1 / 8; r = np.random.default_rng(seed); n = 10; w = L_ / n; hole = lambda x, y: ((x - 2.25) / 1.15) ** 2 + ((y - .55) / .85) ** 2 < 1; slip_core(ctx, L_, HW, 1589); curbs(b, L_, HW, 1589, chips=.045, r=.045, amp=.010)
    for k in range(n):
        y = -HW + .205
        for l in split_len(2 * HW - .41, .42, .78, np.random.default_rng(key_seed(1589, k % 9))):
            if not (0 < k < n - 1 and hole(w * (k + .5), y + l / 2)): dz = r.uniform(-.012, .004); grooved_stone(b, w * k + .003, w - .006, y + .004, l - .008, .17, key_seed(1589, k % 9, y), n=3, depth=.010, dz=dz, moss=.3, grime=.6)
            y += l
    xs, ys = np.linspace(.42, L_ - .42, 31), np.linspace(-1.0, 1.72, 25); G = np.array([[(x, y, -.105 - .055 * math.exp(-(((x - 2.25) / .9) ** 2 + ((y - .55) / .6) ** 2)) + .010 * math.sin(x * 9 + y * 5)) for y in ys] for x in xs]); slab_grid(b, G, .05, GRAVEL, 5, grime=.7, moss=.2); _cobbles(b, (2.25, .55), 1.0, .72, 46, seed + 2, -.13)
    for k, (x, y, s, a, e) in enumerate(((1.55, .20, (.52, .36, .15), .5, .22), (2.75, .95, (.60, .38, .16), -.4, -.16), (2.35, 1.35, (.40, .34, .15), 1.0, .26))): hew(b, s, (x, y, -.055), rot("z", a) @ rot("y", e), LIME, key_seed(seed, "lo", k), r=.03, amp=.010, chips=.03, moss=.3, grime=.7)           # loosened slabs
    for y0, y1 in ((-HW, HW),): slope_it(ctx, S_, [box_hull(0, L_, y0, y1, -1.2, 0)] + [box_hull(0, L_, *sorted((s * HW, s * (HW - .2))), 0, .12) for s in (-1, 1)])
    b.paint(wet_paint(True, L_)); g = np.random.default_rng(4); q = [(x, s * HW, .02 - x * S_ - g.uniform(.0, .5)) for s in (-1, 1) for x in g.uniform(.1, L_ - .1, 40)]; side_weed(b, q, [(0, np.sign(p[1]), 0) for p in q], seed, .20, 4)
    return hdone(ctx, wet=False, clips=tile_clips(0, L_, cap=True), module=(L_, 0, -L_ * S_), pivot="upper end on the centre line, z = 0 at the ramp surface; the ramp falls 1:8 along +X", connections=[("upper", (0, 0, 0), (-1, 0, 0)), ("lower", (L_, 0, -L_ * S_), (1, 0, 0))], view=dict(az=-58, eye=2.2, ground_z=-1.69), close=dict(at=(2.2, .4, -.35), az=-64, pitch=32, dist=2.6),
        notes="Slipway piece with a washed-out hole of about 2 x 1.5 m: gravel, cobbles and loosened slabs lie up to 0.16 m below the paving. The rest is worn almost smooth. Same size, fall and ends as ORRA-0089. The collision surface stays flat, so nobody trips; a cart wheel would.")

# ================================================================ V5: repairs
def gangway_trussed(seed):
    ctx = Ctx(seed); b = ctx.b; g = Buf(); L_, W, rr = 9., .62, .085; an = math.asin((1.2 - rr - .20) / (L_ - .15)); r = np.random.default_rng(seed); X = [.12, 1.55, 3.0, 4.45, 5.9, 7.35, 8.75]
    tb(g, FL, 0, L_, W - .045, W + .045, -.27, -.012, TIMBER, key_seed(seed, "s1"), checks=3, step=.6, r=.014, wear=.010, grime=.75)
    for x0, x1, m in ((0, 3.6, TIMBER), (3.606, 6.6, FRESH), (6.606, L_, TIMBER)): tb(g, FL, x0, x1, -W - .045, -W + .045, -.27, -.012, m, key_seed(seed, "s2", x0), checks=0 if m == FRESH else 2, step=.7, r=.006 if m == FRESH else .014, grime=.3 if m == FRESH else .75)
    for x in (3.603, 6.603): [(lobox(g, (.70, .010, .15), (x, -W + s * .050, -.14), hk.X3, IRON, 4, .0005, .8), [bolt(g, (x + e, -W + s * .055, -.14 + q), (0, s, 0), .013, 3) for e in (-.27, -.10, .10, .27) for q in (-.04, .04)]) for s in (-1, 1)]
    for s in (-1, 1):                                                       # truss rods underneath carry what the strings no longer can
        y = s * W; P = [(.25, y, -.30), (L_ / 3, y, -.70), (2 * L_ / 3, y, -.70), (L_ - .35, y, -.30)]; [rod(g, V(*p), V(*q), .015, IRON, key_seed(seed, "tr", s), 10, grime=.6) for p, q in zip(P[:-1], P[1:])]
        for x in (L_ / 3, 2 * L_ / 3): rod(g, (x, y, -.27), (x, y, -.69), .028, GIRON, 6, 12); lobox(g, (.16, .10, .014), (x, y, -.277), hk.X3, GIRON, 5, .0004, .6); lathe(g, [(0, -.03), (.035, -.03), (.035, .03), (0, .03)], (x, y, -.70), (0, 1, 0), 14, GIRON, 5)
        for x in (.25, L_ - .35): lobox(g, (.26, .10, .016), (x, y, -.279), hk.X3, IRON, 5, .0004, .8); [bolt(g, (x + e, y, -.287), (0, 0, -1), .012, 3) for e in (-.09, .09)]
        lathe(g, [(0, -.11), (.026, -.11), (.026, .11), (0, .11)], (L_ / 2, y, -.70), (1, 0, 0), 6, IRON, 5)                 # turnbuckle
    s_ = np.r_[0, np.cumsum(split_len(L_, .15, .20, r))]; N = []
    for k, (a, c) in enumerate(zip(s_[:-1], s_[1:])): new = k in (6, 7, 8, 19, 30, 31, 32, 41); tb(g, FL, a + .003, c - .003, -W - .07, W + .07, -.010, .030 + (.004 if new else r.uniform(-.004, .002)), FRESH if new else BLEACH, key_seed(seed, "pk", k), "v", checks=0, step=.7, r=.005 if new else .008, grime=.25 if new else r.uniform(.4, .8), moss=0. if new else .12); N += [((a + c) / 2 + e * .04, s * W, .033) for s in (-1, 1) for e in (-1, 1)]
    nails(g, N, seed=seed); flat(g, FL, rect(4.55, 5.30, -.52, .30), .040, .006, IRON, 6, .7); [bolt(g, (x, y, .040), (0, 0, 1), .008, 3) for x in (4.60, 4.92, 5.25) for y in (-.48, .26)]
    for k in range(20): x = .35 + .43 * k; (tb(g, FL, x - .018, x + .018, -.48, .48, .032, .054, TIMBER, key_seed(seed, "bt", k), "v", checks=0, r=.006) if not 4.5 < x < 5.35 else None)
    for x in X[1:-1]: tb(g, FL, x - .045, x + .045, -W + .046, W - .046, -.17, -.07, TIMBER, key_seed(seed, "x", x), "v", checks=0, step=.7, grime=.8)
    rail_posts(g, X, W + .085, key_seed(seed, "rl"), low=-.24); q = Buf(); ball_rail(q, (X[0], -W - .02, .032), (X[-1], -W - .02, .032), key_seed(seed, "br"), (.52, .98), 1.45, .021, .024); g.merge(q)
    rod(g, (L_ - .15, -W + .06, -.20), (L_ - .15, W - .06, -.20), rr, IRON, 6, 26, grime=.8); [flat(g, frame((L_ - .15, s * (W - .047), -.20), (0, -s, 0)), [(-.10, .16), (-.06, -.05), (.06, -.05), (.10, .16)], .010, .010, seed=5) for s in (-1, 1)]; [sweep(g, [(.14, s * .40, .038), (-.10, s * .40, .038), (-.15, s * .40, .014), (-.155, s * .40, -.12)], .07, .012, (0, 1, 0), IRON, 7, .8) for s in (-1, 1)]
    dz = -.040; tilt(b, g, an, (0, 0, dz)); tilt_hull(ctx, an, (0, 0, dz), 0, L_, -W - .07, W + .07, -.27, .032); [tilt_hull(ctx, an, (0, 0, dz), X[0], X[-1], *sorted((s * (W + .0), s * (W + .12))), .03, 1.02) for s in (-1, 1)]; tilt_hull(ctx, an, (0, 0, dz), L_ / 3 - .1, 2 * L_ / 3 + .1, -W - .05, W + .05, -.74, -.27)
    return hdone(ctx, wet=False, module=None, spots=[], pivot="middle of the quay edge, z = 0 at the walking surface; the gangway falls along +X", connections=[("quay", (0, 0, 0), (-1, 0, 0)), ("foot", (round((L_ - .15) * math.cos(an), 3), 0, -1.2), (0, 0, -1))], view=dict(az=-60, eye=1.9, fill=.92, ground_z=-1.6), close=dict(at=(3.6, -.6, -.55), az=-66, pitch=8, dist=2.6),
        notes="Gangway of 9 m kept in use: one string has a new middle piece with iron fish plates, truss rods with turnbuckles underneath, fresh planks between grey ones, an iron sheet over a hole, a timber rail on one side and a pipe rail on the other. The roller stands on the pontoon ORRA-0088, 1588 or 2088 at mean water (deck -1.2); pitch the actor for other levels.")
def stair_overbuilt(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); D_, n, rs, tr = 1.52, 8, .175, .28; x1 = tr * n; zl = -rs * n; hs = HARBOR_COURSES[:7]; z = BED; top = [4.0, 4.0, 4.0, 3.9, 3.1, 2.0, 1.15]; HB = []
    for i, h in enumerate(hs):                                           # stump of the old stone stair: whole blocks, stepped where it broke off
        ends = [q for q in np.r_[0, np.cumsum(split_len(top[i], .62, 1.05, np.random.default_rng(key_seed(2087, i))))]]
        for j, (a, c) in enumerate(zip(ends[:-1], ends[1:])):
            for q, (y0, y1) in enumerate(((-D_, -D_ * .5), (-D_ * .5, 0.))): last = i > 2 and j == len(ends) - 2; hew(b, (c - a - .016, y1 - y0 - .012, h - .012), ((a + c) / 2, (y0 + y1) / 2, z + h / 2), rot("z", r.uniform(-.02, .02) * last), LIME, key_seed(2087, i, j, q), r=.034 if last else .024, amp=.010, chips=.05 if last else .022, moss=.22, grime=.65)
        HB.append((top[i], z, z + h)); z += h
    [ctx.hbox(0, t, -D_, 0, a, c) for t, a, c in HB]
    for k, (x, y, s) in enumerate(((3.45, -.55, (.46, .34, .24)), (2.75, -1.05, (.38, .30, .20)))): zt = max(c for t, a, c in HB if t > x + .2); armour(b, (x, y, zt + s[2] * .42), s, rot("z", .7 + k), LIME, key_seed(seed, "lo", k), moss=.5)
    y0, y1 = -1.36, -.10
    for y in (y0, y1): ts(b, (-.02, y, -.115), (x1 + .05, y, -.115 - (x1 + .07) * rs / tr), .060, .27, FRESH, key_seed(seed, "sg", y), checks=0, step=.8, r=.006, grime=.3)
    for k in range(n): zt = -rs * (k + 1); xa = tr * k; tb(b, FL, xa - .035, xa + tr, y0 + .032, y1 - .032, zt - .042, zt, FRESH if k != 5 else BLEACH, key_seed(seed, "t", k), "v", checks=0, step=.6, r=.010, wear=.004, grime=.35); [nail(b, (xa + .12, y + s * .055, zt), (0, 0, 1), .006, k) for y, s in ((y0, 1), (y1, -1))]
    Lx = 4.0; planks(b, x1 + .004, Lx, y0 - .06, y1 + .08, key_seed(seed, "ld"), "v", zl, .045, .15, .19, .006, joists=(y0 + .1, y1 - .1), mat=FRESH, moss=.05); [tb(b, FL, x1 - .04, Lx - .01, y - .05, y + .05, zl - .235, zl - .047, TIMBER, key_seed(seed, "lj", y), checks=1, step=1., grime=.7) for y in (y0 + .10, -.73, y1 - .10)]
    P = [(1.45, y0 + .0, None), (1.45, y1, None), (2.36, y0 + .10, zl - .236), (2.36, y1 - .10, zl - .236), (3.80, y0 + .10, zl - .236), (3.80, y1 - .10, zl - .236)]
    for k, (x, y, zt) in enumerate(P): zt = zt or -.115 - (x + .02) * rs / tr - .16; zb = max([c for t, a, c in HB if t > x + .10] + [BED]); tb(b, FL, x - .06, x + .06, y - .055, y + .055, zb, zt, TIMBER if k % 3 else FRESH, key_seed(seed, "ps", k), "w", checks=1, step=.7, r=.010); lobox(b, (.20, .18, .012), (x, y, zb + .006), hk.X3, IRON, 4, .0004, .9); ctx.hbox(x - .06, x + .06, y - .06, y + .06, zb, zt)
    ts(b, (2.36, y0 + .02, zl - 1.15), (3.80, y0 + .02, zl - .30), .05, .12, TIMBER, 7, up=(0, 0, 1), checks=0)
    for y, s in ((y0 - .012, -1),):                                      # new hand rail on the water side
        ks = [0, 3, 6]; T = []
        for k in ks: x = tr * k + .12; zt = -rs * (k + 1); tb(b, FL, x - .035, x + .035, y - .070, y - .018, zt - .26, zt + .98, FRESH, key_seed(seed, "np", k), "w", checks=0, step=.7, r=.006, grime=.3); T.append((x, y - .044, zt + 1.0)); [bolt(b, (x, y - .070, zt - q), (0, -1, 0), .012, 3) for q in (.10, .20)]
        for x in (2.52, 3.22, 3.90): tb(b, FL, x - .035, x + .035, y - .070 - .05, y - .018 - .05, zl - .20, zl + .98, FRESH, key_seed(seed, "nq", x), "w", checks=0, step=.7, r=.006, grime=.3)
        e = V(tr, 0, -rs) / math.hypot(tr, rs); ts(b, V(*T[0]) - e * .10, V(*T[2]) + e * .18, .085, .050, FRESH, 8, checks=0, r=.014, grime=.3); ts(b, V(*T[0]) - e * .06 - (0, 0, .48), V(*T[2]) + e * .14 - (0, 0, .48), .032, .085, FRESH, 9, checks=0, grime=.3); tb(b, FL, 2.28, Lx, y - .094 - .042, y - .094 + .042, zl + .98, zl + 1.03, FRESH, 10, checks=0, r=.014, grime=.3); tb(b, FL, 2.28, Lx, y - .094 - .016, y - .094 + .016, zl + .47, zl + .555, FRESH, 11, checks=0, grime=.3)
        ctx.hulls.append([(x, y - q, z + h) for x, z in ((T[0][0], T[0][2] - 1.), (T[2][0], T[2][2] - 1.)) for q in (0, .09) for h in (.0, 1.03)]); ctx.hbox(2.28, Lx, y - .14, y - .05, zl, zl + 1.03)
    for k in range(n): ctx.hbox(tr * k - .03, tr * (k + 1), y0, y1, -rs * (k + 1) - .06, -rs * (k + 1))
    ctx.hbox(x1, Lx, y0 - .06, y1 + .08, zl - .24, zl); q = clusters(30, 8, (.10, .02), (.1, LOW - .4), (3.0, HIGH - .3), seed); k = np.array([p[1] < next((c for t, a, c in reversed(HB) if t > p[0] + .1), -9) - .05 for p in q]); q = q[k]; fronds(b, np.c_[q[:, 0], 0 * q[:, 0] - D_ + .004, q[:, 1]], np.tile([0, -1., 0], (len(q), 1)), .24, .025, seed)
    return hdone(ctx, module=(4, 0, 0), pivot="x = 0 start of the flight, y = 0 against the quay face, z = 0 quay level; treads fall along +X", connections=[("quay", (2, 0, 0), (0, 1, 0)), ("top side", (0, -.73, 0), (-1, 0, 0)), ("boat landing", (3.2, y0, round(zl, 3)), (0, -1, 0))], view=dict(az=-58, eye=2.0, fill=.95), close=dict(at=(1.7, -1.2, -1.0), az=-62, pitch=14, dist=2.8),
        notes="A new timber flight stands on posts over the broken stone stair it replaces. Eight steps of 0.175 x 0.28 m, 1.2 m clear, landing 1.7 m long at -1.40: the levels of ORRA-0087. The quay side is open. Old blocks reach down to -4.")
def pontoon_odd(seed):
    ctx = Ctx(seed); b = ctx.b; X, Y, zd = 2., 1.5, .40; r = np.random.default_rng(seed)
    cask(b, (-1.02, -.95, -.06), .33, 1.55, key_seed(seed, "c1"), (1, 0, 0), moss=.3); cask(b, (.95, -.95, -.06), .33, 1.60, key_seed(seed, "c2"), (1, 0, 0), moss=.1); R = .32
    for x in (-1.0, .98): t = np.linspace(0, math.pi, 13); [sweep(b, np.stack([0 * t + x + e, -.95 + .345 * np.cos(t), -.06 + .345 * np.sin(t)], 1), .05, .008, (1, 0, 0), IRON, 5, .9) for e in (-.42, .42)]
    lathe(b, [(0, -.92), (R * .9, -.92), (R, -.88), (R, .88), (R * .9, .92), (0, .92)], (-.98, .95, -.06), (1, 0, 0), 30, GIRON, 6, grime=.6); [lathe(b, [(R, x - .02), (R + .018, x), (R, x + .02)], (-.98, .95, -.06), (1, 0, 0), 30, GIRON, 7) for x in (-.86, -.3, .3, .86)]                    # iron drum in place of a cask
    for k, (y, z) in enumerate(((.78, -.10), (1.14, -.10), (.96, .13))): logwood(b, [(0, -.96), (.15, -.95), (.172, -.90), (.168, .1), (.165, .90), (.145, .95), (0, .96)], key_seed(seed, "lg", k), n=20, checks=2, O=(1.0, y, z - .02), axis=(1, 0, 0))                    # bundle of logs
    for x in (.35, 1.65): t = np.linspace(0, 2 * math.pi, 30, endpoint=False); [tube(b, np.stack([0 * t + x + .03 * q, .96 + .37 * np.cos(t), -.03 + .33 * np.sin(t) * (1 - .10 * np.cos(2 * t))], 1), .014, ROPE, 8, q, closed=True, grime=.8) for q in range(3)]
    pontoon_frame(b, X, Y, zd, seed); tb(b, FL, -X + .02, X - .02, -.385, -.28, zd - .19, zd - .048, FRESH, key_seed(seed, "nj"), checks=0, step=1.2, grime=.3); s = np.r_[-X, -X + np.cumsum(split_len(2 * X, .13, .20, r))]; N = []
    for k, (a, c) in enumerate(zip(s[:-1], s[1:])):
        new = k in (3, 9, 10, 17); seg = [(-Y, Y)] if k not in (13, 14, 15) else [(-Y, -.44), (-.436, Y)]
        for i, (p, q) in enumerate(seg): n2 = new or (len(seg) == 2 and i == 0); e = r.uniform(-.015, .015, 2) * (not n2); tb(b, FL, a + .005, c - .005, p + (e[0] if p == -Y else 0), q + (e[1] if q == Y else 0), zd - .044, zd + (.003 if n2 else r.uniform(-.004, .002)), FRESH if n2 else BLEACH, key_seed(seed, "pk", k, i), "v", checks=0, step=.7, r=.005 if n2 else .008, grime=.25 if n2 else r.uniform(.4, .8), moss=0. if n2 else .2); N += [((a + c) / 2 + g * .035, y, zd + .001) for y in (-1.32, -.44 - .02, .44, 1.32) if p < y < q for g in (-1, 1)]
    nails(b, N, seed=seed); tb(b, FL, -X, .15, -Y - .062, -Y - .004, zd - .20, zd - .02, TIMBER, 7, checks=2, step=.5, r=.02, wear=.012); tb(b, FL, .156, X, -Y - .062, -Y - .004, zd - .20, zd - .02, FRESH, 8, checks=0, step=.8, r=.008, grime=.3)
    for k, x in enumerate((-1.45, -.55, .7, 1.55)): c = V(x, -Y - .12, .12); lathe(b, turned_prof([(0, -.17), (.055, -.17), (.095, -.08), (.095, .08), (.055, .17), (0, .17)]), c, n=16, mat=ROPE if k != 2 else TIMBER, seed=k, grime=.7); line(b, c + (0, 0, .16), (x, -Y + .02, zd + .012), .0, .010, k, 5)                    # fenders: three of rope, one offcut
    cleat(b, (-1.5, -Y + .24, zd), 0, 4); tb(b, FL, 1.12, 1.88, -Y + .20, -Y + .28, zd + .07, zd + .14, FRESH, 6, checks=0, r=.018); [tb(b, FL, x - .05, x + .05, -Y + .18, -Y + .30, zd, zd + .07, FRESH, 7, "v", checks=0, r=.006) for x in (1.30, 1.70)]
    guides(b, Y, zd - .12, seed, mat=IRON); q = []; Nn = []
    for y, z, R_ in ((-.95, -.06, .33), (.95, -.06, .33)):
        for _ in range(46): a = r.choice([r.uniform(180, 240), r.uniform(-60, 0)]) * math.pi / 180; q.append((r.uniform(-1.7, 1.7), y + R_ * math.cos(a), z + R_ * math.sin(a))); Nn.append((0, math.cos(a), math.sin(a)))
    b.paint(tide(FLOAT)); side_weed(b, q, Nn, seed, .16, 3); ctx.hbox(-X, X, -Y - .06, Y, zd - .24, zd); [ctx.hbox(-1.9, 1.9, s * .95 - .34, s * .95 + .34, -.42, zd - .24) for s in (-1, 1)]
    return hdone(ctx, wet=False, module=(4, 3, 0), pivot="centre of the float, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.40", connections=[("gangway", (-.7, 0, zd), (-1, 0, 0)), ("x-", (-X, 0, zd), (-1, 0, 0)), ("x+", (X, 0, zd), (1, 0, 0)), ("berth", (0, -Y - .06, zd), (0, -1, 0))] + GUIDEPTS, view=dict(az=-56, eye=1.6, fill=.92), close=dict(at=(.9, -1.2, .25), az=-58, pitch=20, dist=2.2),
        notes="Pontoon kept afloat with whatever was at hand: two casks, an iron drum, a bundle of logs. Fresh planks and joist, half of the edge timber renewed, one cleat replaced by a timber bar. Same size, deck height and guide collars as ORRA-0088.")
def slip_relaid(seed):
    ctx = Ctx(seed); b = ctx.b; L_, HW, S_ = 4., 2., 1 / 8; r = np.random.default_rng(seed); slip_core(ctx, L_, HW, 2089); curbs(b, L_, HW, 2089, sides=(1,)); n = 20; w = L_ / n
    for a, c in ((.003, 1.86), (1.87, L_ - .003)): tb(b, FL, a, c, -HW + .004, -HW + .20, -.16, .10, TIMBER, key_seed(seed, "ed", a), checks=2, step=.5, r=.022, wear=.012, moss=.2)              # baulks in place of the curb
    for x in (.35, 1.45, 2.3, 3.6): lathe(b, [(0, 0), (.034, 0), (.034, .012), (.020, .022), (0, .024)], (x, -HW + .10, .10), n=12, seed=3, grime=.9)
    for k in range(n):                                                    # +Y half: old setts, uneven
        y = .62
        for l in split_len(HW - .205 - .62, .12, .22, np.random.default_rng(key_seed(2089, k % (n - 1)))): hew(b, (w - .014, l - .012, .15), (w * (k + .5) + r.uniform(-.003, .003), y + l / 2, -.075 + (r.uniform(-.014, .006) if 0 < k < n - 1 else -.004)), rot("x", r.uniform(-.03, .03)), BASALT if key_seed(2089, "m", k % (n - 1), round(y, 3)) % 100 < 80 else LIME, key_seed(2089, k % (n - 1), y), r=.026, amp=.005, chips=.008, grime=r.uniform(.45, .9), moss=.3); y += l
    for k in range(8):                                                    # -Y half: new slabs with clean grooves
        y = -HW + .205
        for l in split_len(HW - .205 - .18, .52, .80, np.random.default_rng(key_seed(2090, k % 7))): grooved_stone(b, .5 * k + .003, .494, y + .004, l - .008, .17, key_seed(2090, k % 7, y), n=5, depth=.018, dz=0., moss=.03, grime=.2); y += l
    for y in (-.09, .53): tb(b, FL, .003, L_ - .003, y - .085, y + .085, -.17, -.004, TIMBER, key_seed(seed, "wy", y), checks=2, step=.7, r=.010, grime=.7); flat(b, FL, rect(.004, L_ - .004, y - .035, y + .035), .008, .012, IRON, 5, .6); [bolt(b, (x, y, .008), (0, 0, 1), .009, 3) for x in np.arange(.25, L_, .5)]                # iron strips for keels
    for k in range(8): y = 0.; hew(b, (.49, .432, .155), (.5 * k + .25, .22, -.080), I3, LIME, key_seed(2091, k % 7), r=.018, amp=.004, chips=.012, moss=.1, grime=.45)
    slope_it(ctx, S_, [box_hull(0, L_, -HW, HW, -1.2, 0), box_hull(0, L_, -HW, -HW + .2, 0, .10), box_hull(0, L_, HW - .2, HW, 0, .12)]); b.paint(wet_paint(False, L_))
    return hdone(ctx, wet=False, clips=tile_clips(0, L_, cap=True), module=(L_, 0, -L_ * S_), pivot="upper end on the centre line, z = 0 at the ramp surface; the ramp falls 1:8 along +X", connections=[("upper", (0, 0, 0), (-1, 0, 0)), ("lower", (L_, 0, -L_ * S_), (1, 0, 0))], view=dict(az=-58, eye=2.2, ground_z=-1.69), close=dict(at=(2.0, .1, -.25), az=-64, pitch=36, dist=2.6),
        notes="Slipway piece relaid on one side: new grooved slabs there, old uneven setts on the other, two iron strips on timber for boat keels between them, baulks in place of one lost curb. Same size, fall and ends as ORRA-0089. The strips stand 8 mm proud and lie 0.62 m apart, 0.22 m off the centre line.")

# ================================================================ V6: calm inlets
def gangway_camber(seed):
    ctx = Ctx(seed); b = ctx.b; L_, W, rise = 5., .62, .42; Rr = (L_ ** 2 / 4 + rise ** 2) / (2 * rise); zc = rise - Rr; z = lambda x: zc + math.sqrt(Rr ** 2 - (x - L_ / 2) ** 2); ang = lambda x: math.asin((x - L_ / 2) / Rr); xs = np.linspace(0, L_, 25); arc = lambda y, dz: np.array([(x, y, z(x) + dz) for x in xs])
    for s in (-1, 1): [sweep(b, arc(s * W, -.075 - .062 * k), .085, .058, (0, 1, 0), TIMBER, key_seed(seed, "st", s, k), .5, bevel=.006) for k in range(3)]; [lobox(b, (.05, .105, .21), (x, s * W, z(x) - .137), rot("y", ang(x)), IRON, 3, .0004, .8) for x in (.55, 1.8, 3.2, 4.45)]           # laminated strings held by iron straps
    n = 32; w = L_ / n * 1.003
    for k in range(n): x = L_ * (k + .5) / n; a = ang(x); c = V(x, 0, z(x)); tim(b, (2 * W + .14, w - .010, .036), c + rot("y", a) @ V(0, 0, -.026), rot("y", a) @ rot("z", math.pi / 2), BLEACH, key_seed(seed, "pk", k), checks=0, r=.006, wear=.004, grime=.45, moss=.1)
    P = [.06, 1.28, 2.5, 3.72, 4.94]; H = .92
    for s in (-1, 1):
        y = s * (W + .080)
        for k, x in enumerate(P):
            end = k in (0, 4); h = H + (.10 if end else -.02); tb(b, FL, x - .04, x + .04, y - .035, y + .035, z(x) - .24, z(x) + h, TIMBER, key_seed(seed, "p", s, k), "w", checks=1, step=.6, r=.008); bolt(b, (x, y + s * .035, z(x) - .13), (0, s, 0), .014, 3)
            if end: lathe(b, turned_prof([(0, 0), (.060, 0), (.060, .018), (.034, .032), (.050, .062), (.040, .095), (0, .108)]), (x, y, z(x) + h), n=18, mat=TIMBER, seed=k, grime=.4)
        for dz, wd, h in ((H + .022, .085, .048), (.12, .035, .07)): sweep(b, np.array([(x, y, z(x) + dz) for x in np.linspace(P[0] + .04, P[-1] - .04, 23)]), wd, h, (0, 1, 0), BLEACH if dz > .5 else TIMBER, key_seed(seed, "r", s, dz), .4, bevel=.010)
        m = 14; e = np.linspace(P[0] + .04, P[-1] - .04, m + 1)
        for i in range(m):                                               # crossed laths under the hand rail
            for d, off in ((1, -.012), (-1, .012)): x0, x1 = (e[i], e[i + 1]) if d > 0 else (e[i + 1], e[i]); ts(b, (x0, y + off * s, z(x0) + .15), (x1, y + off * s, z(x1) + H), .014, .032, TIMBER, key_seed(seed, "l", s, i, d), up=(0, 0, 1), checks=0, r=.003)
    for k in range(10): a, c = L_ * k / 10, L_ * (k + 1) / 10; ctx.hulls.append([(x, y, z(x) + q) for x in (a, c) for y in (-W - .07, W + .07) for q in (-.05, -.008)])
    for s in (-1, 1):
        for a, c in zip(P[:-1], P[1:]): m = (a + c) / 2; ctx.hulls.append([(x, y, z(x) + q) for x in (a, m, c) for y in sorted((s * (W + .04), s * (W + .12))) for q in (0, H + .05)])
    [tb(b, FL, x - .12, x + .12, -W - .16, W + .16, -.36, -.235, TIMBER, 9 + int(x), "v", checks=1, step=.8, r=.012) for x in (.13, L_ - .13)]
    return hdone(ctx, wet=False, module=(L_, 0, 0), pivot="middle of the bank edge, z = 0 at the walking surface; the bridge runs along +X, both ends level", connections=[("bank", (0, 0, 0), (-1, 0, 0)), ("far end", (L_, 0, 0), (1, 0, 0))], view=dict(az=-58, eye=1.5, fill=.92), close=dict(at=(1.3, -.6, .45), az=-62, pitch=12, dist=2.2),
        notes="Arched footbridge, 5 m span, 1.24 m clear, rising 0.42 m in the middle, with crossed laths under the hand rail. Leads over a narrow inlet or to a landing at the same height; ends rest on bearer timbers 0.36 m deep. Steepest 19 degrees at the ends.")
def stair_water(seed):
    ctx = Ctx(seed); b = ctx.b; W, n, rs, tr = 2.4, 10, .17, .33; r = np.random.default_rng(seed); zl = -rs * n; yl = -tr * n
    for x in (.05, W / 2, W - .05): ts(b, (x, .02, -.18), (x, yl + .10, -.18 + (yl + .08) * rs / tr), .08, .24, TIMBER, key_seed(seed, "sg", x), checks=1, step=.8, r=.010, grime=.75)
    for k in range(n):
        zt = -rs * (k + 1); y1 = -tr * k; low = zt < HIGH
        for j in range(2): ya, yb = y1 - tr * (j + 1) / 2 - (.02 if j else 0), y1 - tr * j / 2; tb(b, FL, 0, W, ya + .004, yb - .004, zt - .048, zt, TIMBER if low else BLEACH, key_seed(seed, "t", k, j), checks=0, step=.6, r=.012, wear=.008, grime=.8 if low else .5, moss=.4 if low else .1); [nail(b, (x, (ya + yb) / 2, zt), (0, 0, 1), .007, k) for x in (.05, W / 2, W - .05)]
        for x in (.05, W / 2, W - .05): prism(b, ccw([(y1, zt - .049), (y1 - tr, zt - .049), (y1 - tr + .01, zt - .18), (y1, zt - .10)]), (V(x + .034, 0, 0), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)), .068, TIMBER, key_seed(seed, "ck", k, x), grime=.8)
        ctx.hbox(0, W, y1 - tr - .02, y1, zt - .06, zt)
    for s, x in ((-1, -.075), (1, W + .075)):
        T = []
        for k, (y, h) in enumerate(((-.10, .95), (-1.42, .95), (-2.78, .95))): zt = -rs * (int(-y / tr) + 1); z1 = zt + h; pr = [(0, INLET - .8), (.075, INLET - .8), (.070, zt), (.066, z1 - .20), (.046, z1 - .175), (.046, z1 - .155), (.068, z1 - .14), (.084, z1 - .08), (.064, z1 - .02), (0, z1)]; logwood(b, pr, key_seed(seed, "po", s, k), n=22, checks=2, O=(x, y, 0)); growth(b, (x, y, INLET - .8), (x, y, HIGH), .074, key_seed(seed, "g", s, k), 6, 20, lo=INLET, hi=HIGH - .15); pile_hull(ctx, x, y, .08, INLET - .8, z1); T.append(V(x, y, z1 - .165)); [loop(b, T[-1], .058, .012, (0, .0, 1), ROPE, 5, 20, 7, grime=.5) for _ in (0,)]
        for p, q in zip(T[:-1], T[1:]): line(b, p + (0, -.05, 0), q + (0, .05, 0), .10, .016, key_seed(seed, "rp", s, p[1]), 16)
    q = [(r.uniform(.05, W - .05), -tr * k - tr - .024, -rs * (k + 1) - .02) for k in range(6, n) for _ in range(18)]; side_weed(b, q, np.tile([0, -1., 0], (len(q), 1)), seed, .12, 3)
    return hdone(ctx, module=None, pivot="on the bank edge at the left end: x from 0 to 2.4, y = 0 bank face, z = 0 bank level; the steps fall towards the water (-Y)", connections=[("bank", (W / 2, 0, 0), (0, 1, 0)), ("water", (W / 2, round(yl, 3), round(zl, 3)), (0, -1, 0))], view=dict(az=-60, eye=2.0, fill=.95), close=dict(at=(1.6, -1.2, -.6), az=-62, pitch=24, dist=2.4),
        notes="Broad timber steps down into a calm inlet, 2.4 m wide, ten steps of 0.17 x 0.33 m to -1.70, just under mean water. Six turned posts with rope on both sides. The lower five are under water at high tide. Set posts reach -3.4.")
def pontoon_dock(seed):
    ctx = Ctx(seed); b = ctx.b; X, Yo, zd, a, bk = 2.0, 1.75, .28, .85, .95; r = np.random.default_rng(seed)                                   # opening towards +X, 2 x (1.75 - 0.85) wide
    lg = lambda L_, R: [(0, 0), (R * .8, .0), (R, .10), (R * .98, L_ * .5), (R, L_ - .10), (R * .8, L_), (0, L_)]
    for s in (-1, 1): [logwood(b, lg(2 * X - .1, .15), key_seed(seed, "l", s, y), n=20, checks=2, O=(-X + .05, s * y, -.02), axis=(1, 0, 0)) for y in (1.10, 1.52)]
    logwood(b, lg(1.70, .14), key_seed(seed, "lb"), n=20, checks=2, O=(-X + .30, -.85, -.02), axis=(0, 1, 0)); logwood(b, lg(1.70, .14), key_seed(seed, "lc"), n=20, checks=2, O=(-X + .75, -.85, -.02), axis=(0, 1, 0))
    for s in (-1, 1):
        for y in (1.02, 1.60): tb(b, FL, -X + .02, X - .02, s * y - .045, s * y + .045, .125, zd - .036, TIMBER, key_seed(seed, "j", s, y), checks=1, step=1., grime=.7)
        planks(b, -X + bk, X, *sorted((s * (Yo - a), s * Yo)), key_seed(seed, "d", s), "v", zd, .034, .13, .17, .008, joists=(s * 1.02, s * 1.60), moss=.12)
    for x in (-X + .10, -X + .85): tb(b, FL, x - .045, x + .045, -Yo + .16, Yo - .16, .124, zd - .037, TIMBER, key_seed(seed, "k", x), "v", checks=1, step=1., grime=.7)
    planks(b, -X, -X + bk - .006, -Yo, Yo, key_seed(seed, "db"), "u", zd, .034, .13, .17, .008, joists=(-X + .10, -X + .85), moss=.12)
    P = [(X, -Yo + a - .03, 0), (-X + bk + .03, -Yo + a - .03, 0), (-X + bk + .03, Yo - a + .03, 0), (X, Yo - a + .03, 0)]
    for p, q in zip(P[:-1], P[1:]):                                       # soft edge round the boat: rope on a batten
        p, q = V(*p), V(*q); d = unit(q - p); m = max(3, int(np.linalg.norm(q - p) / .06)); t = np.linspace(0, 1, m)[:, None]; side = np.cross((0, 0, 1), d); c = p * (1 - t) + q * t; tube(b, c - side * .035 * (1) + (0, 0, zd - .055), .034, ROPE, 9, key_seed(seed, "f", p[0], p[1]), grime=.6, amp=.002)
    for s in (-1, 1): cleat(b, (.9, s * (Yo - .16), zd), 0, 5, .22); cleat(b, (-.6, s * (Yo - .16), zd), 0, 6, .22)
    for x, y in ((X - .10, -Yo + .10), (X - .10, Yo - .10)): lathe(b, [(0, zd - .02), (.055, zd - .02), (.052, zd + .42), (.036, zd + .435), (.036, zd + .45), (.056, zd + .465), (.062, zd + .51), (.040, zd + .55), (0, zd + .558)], (x, y, 0), n=20, mat=P_DEEP, along=True, seed=5, grime=.4)
    for y in (-.95, .95): loop(b, (-X - .13, y, zd - .10), .125, .013, (0, 0, 1), IRON, 5, 24, 7, grime=.6); [rod(b, (-X + .05, y + e, zd - .10), (-X - .03, y + e * .8, zd - .10), .011, IRON, 4, 7) for e in (-.07, .07)]
    q, N = [], []
    for s in (-1, 1):
        for _ in range(40): t = math.radians(r.choice([r.uniform(180, 235), r.uniform(-55, 0)])); y = r.choice([1.10, 1.52]); q.append((r.uniform(-1.9, 1.9), s * y + .15 * math.cos(t), -.02 + .15 * math.sin(t))); N.append((0, math.cos(t), math.sin(t)))
    b.paint(tide(FLOAT)); side_weed(b, q, N, seed, .12, 3); [ctx.hbox(-X + bk, X, *sorted((s * (Yo - a), s * Yo)), -.15, zd) for s in (-1, 1)]; ctx.hbox(-X, -X + bk, -Yo, Yo, -.15, zd)
    return hdone(ctx, wet=False, module=None, pivot="centre of the dock, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.28; the boat comes in from +X", connections=[("boat", (.5, 0, 0), (1, 0, 0)), ("bank", (-X, 0, zd), (-1, 0, 0)), ("post 1", (-X - .13, -.95, .18), (0, 0, 1)), ("post 2", (-X - .13, .95, .18), (0, 0, 1))], view=dict(az=-48, eye=1.9, fill=.92), close=dict(at=(-.5, -.9, .25), az=-46, pitch=30, dist=2.2),
        notes="Floating berth for one rowing boat, open towards +X, 1.76 m wide and 3 m deep inside, with a soft rope edge. Arms 0.85 m wide. Two rings at the bank side slide on ORRA-0583 or ORRA-2583 posts (0.19 m clear). For calm water: the deck is only 0.28 m above it.")
def slip_rollers(seed):
    ctx = Ctx(seed); b = ctx.b; L_, HW, S_ = 3., .95, 1 / 6; r = np.random.default_rng(seed)
    xs, ys = np.linspace(0, L_, 25), np.linspace(-HW + .192, HW - .192, 13); G = np.array([[(x, y, -.055 + .012 * math.sin(2 * math.pi * x / L_ * 3 + y * 4) + .008 * math.sin(2 * math.pi * x / L_ * 7 - y * 9)) for y in ys] for x in xs]); slab_grid(b, G, .16, GRAVEL, 5, grime=.5, moss=.12); masonry_box(b, .002, L_ - .002, -HW + .10, HW - .10, -.42, -.13, 3)
    for s in (-1, 1):
        for a, c, _, _, sid in courses(L_, [.36], .22, .48, 2589 + s, 0, 0, True, 0.): hew(b, (c - a - .016, .20, .40), ((a + c) / 2, s * (HW - .10), -.205 + .015 * (sid % 5) / 5), I3, LIME if sid % 4 else BASALT, sid, r=.055, amp=.014, chips=.02, moss=.35, grime=.6)
        tb(b, FL, .003, L_ - .003, s * .46 - .055, s * .46 + .055, -.09, .035, TIMBER, key_seed(seed, "rl", s), checks=2, step=.6, r=.014, wear=.008, grime=.65)
    for k in range(3): x = .5 + k; tb(b, FL, x - .08, x + .08, -.66, .66, -.16, -.045, TIMBER, key_seed(seed, "sl", k), "v", checks=1, step=.6, r=.018, grime=.8); [bolt(b, (x, s * .46, .035), (0, 0, 1), .014, 3) for s in (-1, 1)]
    for k in range(5):
        x = .30 + .60 * k; logwood(b, [(0, -.375), (.062, -.375), (.072, -.355), (.060, -.12), (.054, 0), (.060, .12), (.072, .355), (.062, .375), (0, .375)], key_seed(seed, "ro", k), n=20, checks=1, mat=BLEACH if k % 2 else TIMBER, O=(x, 0, .050), axis=(0, 1, 0), amp=.003)
        for s in (-1, 1): rod(b, (x, s * .37, .050), (x, s * .505, .050), .013, IRON, k, 9); flat(b, frame((x, s * .405, .035), (0, s, 0)), [(-.05, -.07), (.05, -.07), (.05, .0), (.028, .042), (-.028, .042), (-.05, .0)], .012, .012, seed=k, grime=.7)
    slope_it(ctx, S_, [box_hull(0, L_, -HW, HW, -.42, -.03), box_hull(0, L_, -.52, .52, -.03, .05)]); b.paint(wet_paint(False, L_))
    return hdone(ctx, wet=False, clips=tile_clips(0, L_, cap=True), module=(L_, 0, -L_ * S_), pivot="upper end on the centre line, z = 0 at the bank level; the slip falls 1:6 along +X", connections=[("upper", (0, 0, 0), (-1, 0, 0)), ("lower", (L_, 0, -L_ * S_), (1, 0, 0))], view=dict(az=-58, eye=1.9, ground_z=-.95), close=dict(at=(1.5, 0, -.2), az=-60, pitch=26, dist=1.9),
        notes="Garden slip for a rowing boat: five turned rollers on iron pins between two timbers, a gravel bed with field stones along both sides. Same length, fall and width as ORRA-0589, so the two can follow each other. The rollers are part of the mesh and do not turn.")
