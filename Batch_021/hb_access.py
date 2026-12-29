"""ORRA-0586 to 0589 and 1086 to 1089: gangways, stairs down to the water, floats and slipways."""
from harbor_base import *
FLOAT = HIGH - .05                                         # tide paint for floating pieces: the wet line sits at z = +0.05
def tilt(b, g, ang, p=(0, 0, 0)): return b.merge(g.xform(rot("y", ang), p))
def tilt_hull(ctx, ang, p, x0, x1, y0, y1, z0, z1): R = rot("y", ang); ctx.hulls.append([tuple(R @ np.array(q) + np.asarray(p, float)) for q in box_hull(x0, x1, y0, y1, z0, z1)])

# ---------------------------------------------------------------- gangways
def boarding_plank(seed):
    ctx = Ctx(seed); b = ctx.b; g = Buf(); ln, an = 4.1, math.asin(1.26 / 4.1); r = np.random.default_rng(seed)
    for s in (-1, 1): tb(g, FL, -.10, ln, s * .150 - .143, s * .150 + .143, -.050, .0, BLEACH, key_seed(seed, "pl", s), checks=0, step=.35, r=.008, wear=.006, grime=.5)
    for k in range(5): x = .18 + (ln - .42) * k / 4; tb(g, FL, x - .05, x + .05, -.32, .32, -.105, -.052, TIMBER, key_seed(seed, "bt", k), "v", checks=0, r=.008); [bolt(g, (x, y, 0), (0, 0, 1), .009, k) for y in (-.21, -.08, .08, .21)]
    for k in range(11): x = .32 + .335 * k; tb(g, FL, x - .019, x + .019, -.24, .24, .0, .022, TIMBER, key_seed(seed, "cl", k), "v", checks=0, r=.006); [nail(g, (x, y, .022), (0, 0, 1), .006, k) for y in (-.18, .18)]
    for s in (-1, 1): sweep(g, [(-.02, s * .21, -.056), (-.13, s * .21, -.056), (-.165, s * .21, -.075), (-.17, s * .21, -.17)], .06, .010, (0, 1, 0), IRON, key_seed(seed, "hk", s), .75); flat(g, FL, rect(-.02, .30, s * .21 - .03, s * .21 + .03), -.052, .008, seed=5)
    for s in (-1, 1): bracket(g, frame((ln - .13, s * .28 + s * .012, -.06), (0, s, 0)), ccw([(q * s, v) for q, v in ((-.07, .055), (.07, .055), (.045, -.075), (.0, -.10), (-.045, -.075))]), .024, 5, IRON)
    logwood(g, [(0, -.30), (.052, -.30), (.058, -.27), (.058, .27), (.052, .30), (0, .30)], key_seed(seed, "ro"), n=20, checks=0, O=(ln - .13, 0, -.115), axis=(0, 1, 0))
    st = (.35, 1.45, 2.55, 3.70); tops = []
    for x in st: rod(g, (x, .345, -.09), (x, .345, .92), .014, IRON, key_seed(seed, x), 8, grime=.6); tb(g, FL, x - .035, x + .035, .284, .302, -.045, -.005, IRON, 3, checks=0, r=.002); tb(g, FL, x - .015, x + .015, .298, .350, -.036, -.014, IRON, 3, checks=0, r=.002); loop(g, (x, .345, .945), .030, .008, (1, 0, 0), IRON, 4, 16, 6); loop(g, (x, .345, .50), .030, .007, (1, 0, 0), IRON, 4, 16, 6); tops.append(x)
    for z in (.945, .50): [line(g, (p, .345, z - .015), (q, .345, z - .015), .055, .011, key_seed(z, p)) for p, q in zip(st[:-1], st[1:])]; tube(g, [(st[-1], .345, z - .015), (st[-1] + .05, .345, z - .06), (st[-1] + .045, .35, z - .20)], .011, ROPE, 7, 3)
    tilt(b, g, an, (0, 0, .055)); tilt_hull(ctx, an, (0, 0, .055), -.1, ln, -.30, .30, -.10, .0); tilt_hull(ctx, an, (0, 0, .055), .35, 3.7, .33, .36, 0, .95); e = rot("y", an) @ V(ln - .13, 0, -.17) + (0, 0, .055)
    return hdone(ctx, wet=False, module=None, pivot="middle of the quay edge, z = 0 at the walking surface; the plank falls along +X", connections=[("quay", (0, 0, 0), (-1, 0, 0)), ("foot", tuple(np.round(e, 3)), (1, 0, 0))], view=dict(az=-58, eye=1.5, fill=.95), close=dict(at=(1.2, 0, -.1), az=-60, pitch=24, dist=2.),
        notes="Boarding plank, 4.1 m long and 0.59 m wide, with foot cleats, a rope on one side and a roller at the foot. Falls 1.2 m over 3.9 m (18 degrees). The two hooks rest on the quay edge and the roller stands on the raft ORRA-0588 at mean water; turn the piece about its pivot for other heights.")
def cargo_bridge(seed):
    ctx = Ctx(seed); b = ctx.b; g = Buf(); L_, W = 12., 1.38; xw, zw, rw, deck = 11.6, -.39, .105, -.84; an = math.asin((-deck + zw - rw) / xw);          # wheels stand on the float deck at mean water
    P = [L_ * k / 8 for k in range(9)]; zt = 1.32; zb = -.12; zc = -.36
    for s in (-1, 1):
        y = s * W; tb(g, FL, -.10, L_ + .10, y - .10, y + .10, zb - .15, zb + .15, TIMBER, key_seed(seed, "bc", s), checks=2, step=.9, r=.012, fix=P); tb(g, FL, P[1] - .12, P[7] + .12, y - .09, y + .09, zt - .09, zt + .09, TIMBER, key_seed(seed, "tc", s), checks=2, step=.9, r=.012, fix=P[1:8])
        for a, c in ((P[0] + .05, P[1] - .02), (P[8] - .05, P[7] + .02)): ts(g, (a, y, zb + .14), (c, y, zt - .02), .17, .19, TIMBER, key_seed(seed, "ep", s, a), up=(0, 0, 1), checks=1, r=.010)
        for k in range(1, 7): lo, hi = ((P[k], P[k + 1]) if k >= 4 else (P[k + 1], P[k])); ts(g, (hi if k < 4 else lo, y, zt - .09), (lo if k < 4 else hi, y, zb + .15), .12, .13, TIMBER, key_seed(seed, "dg", s, k), up=(0, 0, 1), checks=0, r=.008)
        for k in range(1, 8):
            for d in (-.125, .125): rod(g, (P[k], y + d, zc - .13), (P[k], y + d, zt + .13), .014, IRON, k, 8, grime=.6); bolt(g, (P[k], y + d, zt + .105), (0, 0, 1), .017, k)
            bx(g, FL, P[k] - .05, P[k] + .05, y - .165, y + .165, zt + .090, zt + .104, IRON, k, r=0, grime=.7); bx(g, FL, P[k] - .05, P[k] + .05, y - .165, y + .165, zc - .135, zc - .121, IRON, k, r=0, grime=.7)
    for k in range(9): tb(g, FL, P[k] - .09, P[k] + .09, -W - .20, W + .20, zc - .12, zc + .09, TIMBER, key_seed(seed, "xb", k), "v", checks=1, step=.8, r=.010)
    for y in (-.95, -.32, .32, .95): tb(g, FL, -.05, L_ + .05, y - .055, y + .055, zc + .09, -.06, TIMBER, key_seed(seed, "st", y), checks=0, step=1.5)
    planks(g, -.08, L_ + .08, -W + .115, W - .115, key_seed(seed, "dk"), "v", 0., .058, .20, .27, .008, joists=(-.95, -.32, .32, .95), moss=.1); tread = [.5 + .62 * k for k in range(19)]
    for x in tread: [tb(g, FL, x - .025, x + .025, a, c, 0, .026, TIMBER, key_seed(seed, "tr", x, a), "v", checks=0, r=.007) for a, c in ((-.98, -.10), (.10, .98))]
    for s in (-1, 1): tb(g, FL, .0, L_, s * (W - .16) - .04, s * (W - .16) + .04, .0, .11, TIMBER, key_seed(seed, "wh", s), checks=1, step=.9, r=.012)
    for s in (-1, 1):                                                                 # hinge at the quay, iron wheels at the foot
        y = s * .95; flat(g, FL, rect(-.40, .55, y - .10, y + .10), .012, .012, seed=4); [bolt(g, (x, y + e, .012), (0, 0, 1), .012, 3) for x in (.18, .42) for e in (-.05, .05)]
        k_ = rw / .158; lathe(g, [(.0, -.055), (.05, -.055), (.05, -.040), (.150 * k_, -.040), (rw, -.030), (rw, .030), (.150 * k_, .040), (.05, .040), (.05, .055), (0, .055)], (xw, s * W, zw), (0, 1, 0), 26, IRON, 6, grime=.6); [flat(g, frame((xw, s * W + e * .075, zw), (0, e, 0)), [(-.10, .115), (-.045, -.045), (.045, -.045), (.10, .115)], .010, .010, seed=5) for e in (-1, 1)]; rod(g, (xw, s * W - .11, zw), (xw, s * W + .11, zw), .022, IRON, 5); bx(g, FL, xw - .16, xw + .16, s * W - .095, s * W + .095, -.282, -.268, IRON, 6, r=0, grime=.7)
    rod(g, (-.02, -1.12, -.03), (-.02, 1.12, -.03), .026, IRON, 7, 10); tilt(b, g, an); tl = lambda *q: tilt_hull(ctx, an, (0, 0, 0), *q); tl(-.08, L_ + .08, -W + .1, W - .1, -.3, 0); [tl(-.1, L_ + .1, *sorted((s * (W - .12), s * (W + .17))), -.5, 1.42) for s in (-1, 1)]
    a = Buf(); ze = -L_ * math.sin(an); xe = L_ * math.cos(an); zf = deck; la = 2.4; an2 = math.asin((ze - zf - .013) / (la + .16))                # apron from the bridge end to the deck of the float
    planks(a, 0, la, -W + .14, W - .14, key_seed(seed, "ap"), "v", 0., .035, .16, .22, .006, joists=(-.95, .95)); [flat(a, FL, rect(.0, la - .40, y - .05, y + .05), -.036, .014, seed=5) for y in (-.95, -.32, .32, .95)]; flat(a, FL, rect(la - .08, la + .16, -W + .14, W - .14), .0, .010, seed=6); [rod(a, (-.0, y - .12, -.02), (0, y + .12, -.02), .022, IRON, 3) for y in (-.9, 0, .9)]
    b.merge(a.xform(rot("y", an2), (xe + .10, 0, ze))); R = rot("y", an2); ctx.hulls.append([tuple(R @ np.array(q) + (xe + .10, 0, ze)) for q in box_hull(0, la + .16, -W + .14, W - .14, -.045, 0)])
    return hdone(ctx, wet=False, module=None, pivot="middle of the quay edge, z = 0 at the walking surface; the bridge falls along +X", connections=[("quay", (0, 0, 0), (-1, 0, 0)), ("wheels", (round(xw * math.cos(an), 3), 0, round(zf, 3)), (0, 0, -1)), ("landing", (round(xe + .1 + la, 3), 0, round(zf, 3)), (1, 0, 0))], view=dict(az=-60, eye=2.6, fill=.92, ground_z=round(zf, 3)), close=dict(at=(3.2, -1.3, .5), az=-62, pitch=12, dist=3.6),
        notes="Cargo bridge, 12 m, 2.5 m clear between two timber trusses with iron tie rods; it rolls on two iron wheels. Built for mean water: the wheels stand on the deck of the cargo float ORRA-1088 (0.84 m below the quay), the float centre is 15.7 m from the hinge. The hinged apron falls 1 in 5. For other water levels pitch the actor about its pivot (low water 4.0 degrees further down, high water 3.5 degrees up) and set the float to the water level; the apron tip then stands a few centimetres off the deck.")

# ---------------------------------------------------------------- stairs to the water
def quay_ladder(seed):
    ctx = Ctx(seed); b = ctx.b; n, rise = 11, .252; run = .098; w = .31; r = np.random.default_rng(seed); f = lambda z: -.10 + z * run / rise                       # y of the string axis at height z
    zb = -rise * n - .10
    for s in (-1, 1):
        ts(b, (s * w, f(zb), zb), (s * w, f(.04), .04), .055, .20, TIMBER, key_seed(seed, "st", s), up=(0, -1, 0), checks=1, r=.012); d = unit(V(0, run, rise)); q = V(s * w, f(.0), .0); nrm = V(0, -d[2], d[1])
        tube(b, [q + d * -.9 + nrm * .02 + V(s * .045, 0, 0), q + d * .0 + V(s * .045, 0, 0), q + V(s * .045, .06, .55), q + V(s * .045, .13, .86), q + V(s * .045, .26, 1.0), q + V(s * .045, .44, .98), q + V(s * .045, .55, .84), q + V(s * .045, .57, .004)], .019, IRON, 9, key_seed(seed, "hr", s), grime=.5)       # hand rail bent over the coping
        lathe(b, [(.05, 0), (.05, .008), (0, .009)], q + V(s * .045, .57, .0), n=14, seed=3); sweep(b, [(s * w, f(-.30) + .10, -.30), (s * w, -.022, -.10), (s * w, -.018, .012), (s * w, .06, .012), (s * w, .30, .012)], .055, .012, (1, 0, 0), IRON, key_seed(seed, "hk", s), .75); [bolt(b, (s * w, y, .018), (0, 0, 1), .012, 4) for y in (.12, .24)]
        ts(b, (s * w, f(zb + .35) + .06, zb + .35), (s * w, -.01, zb + .35), .07, .09, TIMBER, key_seed(seed, "sp", s), checks=0); bx(b, FL, s * w - .034, s * w + .034, f(zb) - .13, f(zb) + .09, zb - .012, zb + .06, IRON, 5, r=.004, grime=.8)
    for k in range(n):
        z = -rise * (k + 1); y = f(z); tb(b, FL, -w + .0275, w - .0275, y - .125, y + .055, z - .038, z, BLEACH if z > -1.3 else TIMBER, key_seed(seed, "tr", k), checks=0, r=.010, wear=.008, grime=.6); [flat(b, frame((s * (w - .028), y - .035, z - .038), (-s, 0, 0)), [(-.06, -.045), (.06, -.045), (.06, 0), (-.06, 0)], .006, .006, seed=k) for s in (-1, 1)]
    P = np.array([(s * (w + .03), f(z) - .02 + r.normal(0, .05), z) for s in (-1, 1) for z in r.uniform(zb + .25, HIGH - .2, 40)]); fronds(b, P, np.c_[np.sign(P[:, 0]), 0 * P[:, 0], 0 * P[:, 0]], .18, .022, seed); P = np.array([(r.uniform(-.27, .27), f(-rise * k) - .127, -rise * k - .02) for k in (5, 6, 7, 8, 9, 10, 11) for _ in range(9)]); fronds(b, P, np.tile([0, -1., 0], (len(P), 1)), .15, .02, seed + 1)
    ctx.hulls.append([(x, y, z) for x in (-w - .04, w + .04) for y, z in ((f(0) - .13, 0), (f(0) + .06, 0), (f(zb) - .13, zb), (f(zb) + .06, zb))])
    return hdone(ctx, module=None, pivot="on the quay edge, middle of the ladder: y = 0 quay face, z = 0 walking surface", connections=[("quay", (0, 0, 0), (0, 1, 0)), ("foot", (0, round(f(zb), 3), round(zb, 3)), (0, -1, 0))], view=dict(az=-52, eye=1.9, fill=.95), close=dict(at=(0, -.3, -.4), az=-58, pitch=22, dist=1.9),
        notes=f"Steep stair ladder for small boats, 0.62 m wide, 11 treads with a rise of {rise:.3f} m, 69 degrees. It hangs on two iron hooks over the quay edge and stands off the wall on two struts. The foot is at {zb:.2f}, 0.5 m under low water. **For climbing, not for walking:** the character needs a ladder volume here. Fits ORRA-0082 and ORRA-1082.")
def grand_landing(seed):
    ctx = Ctx(seed); b = ctx.b; W, sw, n, rs, tr = 6., .62, 14, .175, .33; r = np.random.default_rng(seed); yt = .30 + tr * (n - 1); zl = -rs * n; D_ = yt + .55
    for k in range(n):                                                                # step k has its top at z = -rs (k + 1); the lowest one is the landing
        z = -rs * (k + 1); y1 = yt - tr * k; y0 = y1 - tr if k < n - 1 else .0; x = sw; low = z < HIGH + .1
        for i, l in enumerate(split_len(W - 2 * sw, .85, 1.45, np.random.default_rng(key_seed(seed, "sp", k)))): dz = r.uniform(-.004, .002); hew(b, (l - .006, y1 - y0 + .05, rs + .02), (x + l / 2, (y0 + y1) / 2 + .025, z - rs / 2 + .010 - .010 + dz), I3, LIME, key_seed(seed, "s", k, i), r=.020, amp=.004, chips=.020, moss=.25 if low else .06, grime=r.uniform(.4, .7)); x += l
    coursed(b, frame((0, .0, 0), (0, -1, 0)), 0, W, [.46, .44, .46], .8, 1.3, 1871, BED, periodic=False, depth=.3)
    hs = [.45, .42, .46, .44, .43]; z0 = zl - rs - .013; top = -.36; hs = [h * (top - (BED + 1.36)) / sum(hs) for h in hs]
    for s in (0, 1):
        x0, x1 = (0, sw) if s == 0 else (W - sw, W); coursed(b, frame((0, 0, 0), (0, -1, 0)), x0, sw, hs, .5, .7, 1872 + s, BED + 1.36, periodic=False, depth=.3); us = 1 if s == 0 else -1; xf = sw if s == 0 else W - sw; sg = 1 if s == 0 else -1; fr = frame((xf, 0, 0), (sg, 0, 0))
        cut = lambda p, sg=sg: clip_poly(np.asarray(p, float), (sg * rs, -tr) / np.hypot(rs, tr), (rs * (.30) + tr * -(zl - .30)) / np.hypot(rs, tr) + .0)
        st = [(min(sg * a, sg * c), max(sg * a, sg * c), p, q, i) for a, c, p, q, i in courses(D_, hs, .55, 1.0, 1874 + s, 0, BED + 1.36, False, 0.)]; wall_face(b, fr, st, depth=.28, rr=.020, dome=.014, amp=.006, chips=.016, spacing=.06, moss=.15, joint=.012, clip=lambda p: (lambda q: q if q is not None and len(q) > 2 and abs(poly_area(q)) > .012 else None)(cut(p)))
        cap_row(b, ((x0 + x1) / 2 + sg * .015, .0, 0), ((x0 + x1) / 2 + sg * .015, D_, 0), sw + .03, .34, key_seed(seed, "cp", s), .7, 1.15, r=.035); masonry_box(b, x0 + .04, x1 - .04, .05, D_ - .01, BED, -.34, 3)
        O = V((x0 + x1) / 2, -.0, -.85); lathe(b, [(0, 0), (.075, 0), (.075, .014), (.03, .024), (.028, .075), (0, .08)], O, (0, -1, 0), 16, IRON, 4, grime=.7); loop(b, O + (0, -.062, -.115), .115, .017, (0, 1, .12), IRON, 5, 30, 8, grime=.6)
        ctx.hbox(x0, x1, 0, D_, BED, 0)
    masonry_box(b, sw - .1, W - sw + .1, .12, D_ - .01, BED, zl - rs - .03, 2); masonry_box(b, sw - .05, W - sw + .05, yt + .04, D_ - .01, zl - .3, -.17, 4)
    for i, (a, c) in enumerate(((sw, 2.2), (2.2, 3.9), (3.9, W - sw))): hew(b, (c - a - .008, D_ - yt - .0, .17), ((a + c) / 2, (yt + D_) / 2, -.085), I3, LIME, key_seed(seed, "tp", i), r=.02, amp=.004, chips=.016, grime=.5, moss=.08)
    for q in (0,):                                                                    # iron hand rail down the middle
        x = W / 2; ky = [yt + .10, yt - tr * 3.5, yt - tr * 7.5, yt - tr * 11.5]; kz = [0, -rs * 4, -rs * 8, -rs * 12]; [(rod(b, (x, y, z - .01), (x, y, z + .92), .021, IRON, 5, 10, grime=.7), lathe(b, [(.055, 0), (.055, .012), (.03, .022), (0, .023)], (x, y, z), n=14, seed=6)) for y, z in zip(ky, kz)]
        P = [(x, ky[0] + .30, .10), (x, ky[0] + .42, .45), (x, ky[0] + .30, .85), (x, ky[0], .94)] + [(x, y, z + .94) for y, z in zip(ky[1:], kz[1:])] + [(x, ky[-1] - .22, kz[-1] + .82), (x, ky[-1] - .30, kz[-1] + .62)]; tube(b, P, .024, IRON, 10, 7, grime=.4); [ctx.hulls.append([(x + e, y, z) for e in (-.03, .03) for y, z in ((ky[k], kz[k]), (ky[k], kz[k] + .95), (ky[k + 1], kz[k + 1]), (ky[k + 1], kz[k + 1] + .95))]) for k in range(3)]
    wg = clusters(30, 8, (.10, .015), (.05, BED + .4), (W - .05, HIGH - .15), seed); wg = wg[(wg[:, 0] < sw - .04) | (wg[:, 0] > W - sw + .04) | (wg[:, 1] < zl - .1)]; fronds(b, np.c_[wg[:, 0], 0 * wg[:, 0] - .004, wg[:, 1]], np.tile([0, -1., 0], (len(wg), 1)), .25, .026, seed)
    P = np.array([(r.uniform(sw + .05, W - sw - .05), yt - tr * k - .026 if k < n else 0, -rs * (k + 1) + .0) for k in range(6, n - 1) for _ in range(20)]); P = P - (0, tr - .02, .012); fronds(b, P, np.tile([0, -1., 0], (len(P), 1)), .12, .02, seed + 1)
    for k in range(n): z = -rs * (k + 1); y1 = yt - tr * k; ctx.hbox(sw, W - sw, 0. if k == n - 1 else y1 - tr, y1 if k else yt, z - .4, z)
    ctx.hbox(sw, W - sw, yt, D_, -.5, 0); ctx.hbox(sw, W - sw, 0, yt, BED, zl - .3)
    return hdone(ctx, module=(W, 0, 0), pivot="start of the run on the quay edge: y = 0 water face, z = 0 at the walking surface; the stair is cut into the land side", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (W, 0, 0), (1, 0, 0)), ("land side", (W / 2, round(D_, 3), 0), (0, 1, 0)), ("landing", (W / 2, 0, round(zl, 3)), (0, -1, 0))], view=dict(az=-68, eye=5.2, fill=.95), close=dict(at=(2.2, 1.6, -1.6), az=-66, pitch=20, dist=3.4),
        notes=f"Broad landing stair, 4.76 m clear, {n} steps of 0.175 x 0.33 m from the quay down to {zl:.2f}, just below low water. It takes the place of 6 m of quay wall and needs a gap {D_:.2f} m deep behind the edge. Rings for boats on both cheeks, hand rail in the middle.")

# ---------------------------------------------------------------- floats
def skiff_raft(seed):
    ctx = Ctx(seed); b = ctx.b; X, Y, zd = 1.35, .85, .27; r = np.random.default_rng(seed)
    for s in (-1, 1): L_ = 2.95; logwood(b, [(0, 0), (.05, .0), (.12, .06), (.185, .22), (.21, .5), (.20, 1.5), (.205, 2.4), (.17, 2.78), (.10, 2.93), (0, 2.95)], key_seed(seed, "lg", s), n=22, checks=2, O=(-L_ / 2, s * .55, -.02), axis=(1, 0, 0), spline=False)
    for k, x in enumerate((-1.05, 0, 1.05)): logwood(b, [(0, -Y + .04), (.055, -Y + .04), (.060, 0), (.055, Y - .04), (0, Y - .04)], key_seed(seed, "cr", k), n=12, checks=0, O=(x, 0, .185), axis=(0, 1, 0)); [wraps(b, (x - .03, s * .55, -.02), .20, .013, 2, key_seed(k, s), (1, 0, 0), 2.2) for s in (-1, 1)]
    [bx(b, FL, -1.27, 1.27, s * .56 - .045, s * .56 + .045, .172, zd - .029, TIMBER, key_seed(seed, "bt", s), r=.008, grime=.7) for s in (-1, 1)]        # battens on the logs carry the boards between the cross poles
    planks(b, -X, X, -Y, Y, seed, "v", zd, .032, .14, .21, .016, joists=(-.60, .60), rag=.02, moss=.2)
    for s in (-1, 1): x = np.linspace(-1.22, 1.22, 41); tube(b, np.stack([x, 0 * x + s * (Y + .035), .215 - .075 * np.abs(np.sin(np.pi * (x + 1.22) / .61))], 1), .024, ROPE, 9, key_seed(seed, "fe", s), wet=.5, grime=.7); [wraps(b, (q, s * (Y + .0), .235), .024, .008, 1.2, 4, (1, 0, 0)) for q in (-1.2, -.6, 0, .6, 1.2)]
    loop(b, (X + .105, 0, .23), .115, .013, (0, 0, 1), IRON, 5, 24, 7, grime=.7); flat(b, frame((X - .0, 0, .235), (1, 0, 0)), rect(-.09, .09, -.03, .03), .010, .010, seed=4); [ring(b, (x, y, zd + .02), .035, .007, (1, 0, .3), IRON, 6) for x in (-1.1, 1.1) for y in (-.62, .62)]; coil(b, (-.62, -.32, zd), .16, .012, 6, key_seed(seed, "co"))
    q, N = [], []
    for s in (-1, 1):
        for _ in range(34): t = r.choice([r.uniform(165, 230), r.uniform(-50, 15)]) * math.pi / 180; q.append((r.uniform(-1.2, 1.2), s * .55 + .20 * math.cos(t), -.02 + .20 * math.sin(t))); N.append((0, math.cos(t), math.sin(t)))
    b.paint(tide(FLOAT)); fronds(b, np.repeat(q, 4, 0) + r.normal(0, .02, (len(q) * 4, 3)) * (1, 0, 0), np.repeat(N, 4, 0), .16, .02, seed); ctx.hbox(-X, X, -Y, Y, .12, zd); ctx.hbox(-1.4, 1.4, -.76, -.34, -.22, .15); ctx.hbox(-1.4, 1.4, .34, .76, -.22, .15)
    return hdone(ctx, wet=False, module=None, pivot="centre of the raft, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.27", connections=[("x-", (-X, 0, zd), (-1, 0, 0)), ("post", (round(X + .105, 3), 0, .23), (0, 0, 1))], view=dict(az=-56, eye=1.8, fill=.9), close=dict(at=(.5, -.6, .2), az=-60, pitch=24, dist=1.8),
        notes="Landing raft for one skiff, 2.7 x 1.7 m, on two hewn logs lashed to cross poles. The iron loop at the +X end slides on ORRA-0583. Rough check: 0.34 m3 of timber under water carries about 0.15 t beside its own weight, so one or two people, no cargo.")
def cargo_float(seed):
    ctx = Ctx(seed); b = ctx.b; X, Y, zd, zb = 4.5, 2.25, .76, -.72; r = np.random.default_rng(seed); rk = lambda z: X - .85 * np.clip((.25 - z) / (.25 - zb), 0, 1)        # raked ends below z = 0.25
    zs = [zb, -.47, -.23, .01, .25, .47, .665]
    for s in (-1, 1):
        for k, (a, c) in enumerate(zip(zs[:-1], zs[1:])): x = rk((a + c) / 2) - .012; cut = r.uniform(-1.4, 1.4); [tb(b, FL, p, q, s * Y - .035, s * Y + .035 + .002 * (k % 2), a + .004, c - .004, TIMBER, key_seed(seed, "sk", s, k, p), checks=1, step=1., r=.008, grime=.9) for p, q in ((-x, cut - .004), (cut + .004, x))]
        fr = frame((s * X, 0, .25), (s, 0, 0)); 
        for a, c in ((.25, .47), (.47, .665)): tb(b, FL, s * X - .035, s * X + .035, -Y - .03, Y + .03, a + .004, c - .004, TIMBER, key_seed(seed, "en", s, a), "v", checks=1, step=1., grime=.9)
        d = unit(V(-s * .85, 0, -.97)); nrm = V(s * .97, 0, -.85) / math.hypot(.97, .85); f2 = (V(s * X, 0, .25), np.stack([np.cross(-d, nrm), -d, nrm], 1)); ln = math.hypot(.85, .97); e = np.linspace(-ln, 0, 6); [tb(b, f2, -Y - .03, Y + .03, a + .004, c - .004, -.035, .035, TIMBER, key_seed(seed, "rk", s, a), checks=1, step=1., grime=.9) for a, c in zip(e[:-1], e[1:])]
        for z, w, h in ((.565, .13, .17), (.10, .09, .12)): L2 = rk(z) + .01; tb(b, FL, -L2, L2, *sorted((s * (Y + .034), s * (Y + .034 + w))), z - h / 2, z + h / 2, TIMBER, key_seed(seed, "wl", s, z), checks=2, step=.9, r=.028, wear=.010); [bolt(b, (x, s * (Y + .034 + w), z), (0, s, 0), .018, 3) for x in np.arange(-3.6, 3.7, 1.2)]
        tb(b, FL, s * (X + .036), s * (X + .036) + s * .12 if s > 0 else s * (X + .036), -Y - .16, Y + .16, .48, .65, TIMBER, key_seed(seed, "we", s), "v", checks=1, r=.028) if s > 0 else tb(b, FL, -X - .156, -X - .036, -Y - .16, Y + .16, .48, .65, TIMBER, key_seed(seed, "we", s), "v", checks=1, r=.028)
        for e2 in (-1, 1): bx(b, FL, e2 * X - .045 if e2 > 0 else -X - .045, X + .045 if e2 > 0 else -X + .045, *sorted((s * (Y - .02), s * (Y + .045))), .26, .66, IRON, 4, r=.004, grime=.8)
    prism(b, rect(-X + .86, X - .86, -Y, Y), (V(0, 0, zb + .04), np.eye(3)), .05, TIMBER, 3, grime=1.); planks(b, -X - .02, X + .02, -Y - .02, Y + .02, seed, "v", zd, .070, .19, .26, .008, joists=(-1.7, -.6, .6, 1.7), moss=.1)
    bx(b, FL, -X + .05, X - .05, -Y + .05, Y - .05, .60, .685, TIMBER, 6, r=0, grime=1.)
    for s in (-1, 1):
        for a, c in ((-X + .15, -1.6), (-1.35, 1.35), (1.6, X - .15)): tb(b, FL, a, c, s * (Y - .10) - .06, s * (Y - .10) + .06, zd + .035, zd + .155, TIMBER, key_seed(seed, "tr", s, a), checks=1, step=.8, r=.018, fix=(a, c)); [tb(b, FL, q - .10, q + .10, s * (Y - .10) - .055, s * (Y - .10) + .055, zd, zd + .035, TIMBER, 4, checks=0) for q in np.linspace(a + .2, c - .2, 3)]
    for x, y in ((-3.6, -1.72), (3.6, -1.72), (-3.6, 1.72), (3.6, 1.72)):                       # double bitts through the deck
        for e in (-.21, .21): tb(b, FL, x + e - .075, x + e + .075, y - .075, y + .075, zd - .02, zd + .46, TIMBER, key_seed(seed, "bi", x, y, e), "w", checks=1, step=.2, r=.020, wear=.008); prism(b, rect(-.082, .082, -.082, .082), (V(x + e, y, zd + .476), np.eye(3)), .018, IRON, 4, grime=.6)
        rod(b, (x - .36, y, zd + .31), (x + .36, y, zd + .31), .022, IRON, 5, 10); ctx.hbox(x - .3, x + .3, y - .09, y + .09, zd, zd + .48)
    wraps(b, (3.39, -1.72, zd + .08), .088, .020, 3, 7); coil(b, (2.55, -1.35, zd), .30, .020, 8, key_seed(seed, "co"))
    for k, x in enumerate((-2.9, 0, 2.9)):                                                 # rope fenders on the water side
        P = [(0, -.02), (.05, .0), (.105, .05), (.12, .18), (.12, .42), (.105, .56), (.05, .60), (0, .62)]; O = V(x, -Y - .30, .02); lathe(b, P, O, n=14, mat=ROPE, seed=key_seed(seed, "fd", k), grime=.7, wet=.3); [loop(b, O + (0, 0, z), .121, .014, (0, 0, 1), ROPE, k, 20, 6, grime=.7) for z in np.arange(.06, .56, .055)]; line(b, O + (0, 0, .60), (x, -Y + .05, zd + .16), .0, .014, 8, 6)
    hx, hy = 0., .55; [tb(b, FL, *q, zd, zd + .12, TIMBER, key_seed(seed, "hc", k), a, checks=1, r=.012) for k, (q, a) in enumerate((((hx - .72, hx + .72, hy - .62, hy - .54), "u"), ((hx - .72, hx + .72, hy + .54, hy + .62), "u"), ((hx - .72, hx - .64, hy - .54, hy + .54), "v"), ((hx + .64, hx + .72, hy - .54, hy + .54), "v")))]
    planks(b, hx - .70, hx + .70, hy - .60, hy + .60, key_seed(seed, "hl"), "v", zd + .16, .038, .20, .25, .004, joists=(hy - .4, hy + .4)); [ring(b, (hx, hy + s * .42, zd + .175), .045, .008, (1, 0, .4), IRON, 6) for s in (-1, 1)]; ctx.hbox(hx - .72, hx + .72, hy - .62, hy + .62, zd, zd + .16)
    for x in (-2.6, 2.6): yy = Y + .17 + .27; loop(b, (x, yy, .565), .235, .024, (0, 0, 1), IRON, key_seed(seed, "gd", x), 36, 9); [rod(b, (x + e, Y + .10, .565), (x + e * .75, yy - .215, .565), .020, IRON, 4, 8) for e in (-.13, .13)]; lobox(b, (.40, .012, .16), (x, Y + .170, .565), hk.X3, IRON, 5, .0005, .8)
    b.paint(tide(FLOAT)); q, N = [], []
    for s in (-1, 1): z = r.uniform(-.62, -.02, 70); x = r.uniform(-3.6, 3.6, 70); q += [(a, s * (Y + .037), c) for a, c in zip(x, z)]; N += [(0, s, 0)] * 70
    fronds(b, np.repeat(q, 5, 0) + r.normal(0, .03, (len(q) * 5, 3)) * (1, 0, .2), np.repeat(N, 5, 0), .20, .025, seed); ctx.hbox(-X, X, -Y - .16, Y + .16, .25, zd); ctx.hulls.append([(x, y, z) for y in (-Y, Y) for x, z in ((-X, .25), (X, .25), (-X + .85, zb), (X - .85, zb))]); [ctx.hbox(-X + .15, X - .15, *sorted((s * (Y - .16), s * (Y - .04))), zd, zd + .155) for s in (-1, 1)]
    return hdone(ctx, wet=False, module=None, pivot="centre of the float, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.76", connections=[("bridge wheels", (-4.1, 0, zd), (-1, 0, 0)), ("x-", (-X, 0, zd), (-1, 0, 0)), ("x+", (X, 0, zd), (1, 0, 0)), ("berth", (0, -Y - .16, zd), (0, -1, 0)), ("post 1", (-2.6, round(Y + .44, 3), .565), (0, 0, 1)), ("post 2", (2.6, round(Y + .44, 3), .565), (0, 0, 1))], view=dict(az=-56, eye=2.6, fill=.92), close=dict(at=(2.9, -2., .7), az=-58, pitch=22, dist=2.8),
        notes="Box-built cargo float, 9 x 4.5 m, hull 1.4 m deep with raked ends, planked and tarred. Double bitts at the corners, rope fenders on the water side (-Y), hatch to the hold, two guide rings (0.45 m) on the land side for ORRA-0083 posts. Displaces about 24 t at this draught. The cargo bridge ORRA-1086 comes in along +X at the x- end; its wheels stand at `bridge wheels`.")

# ---------------------------------------------------------------- slipways: built flat, then tilted by z -= x * slope
def _slope(ctx, S_, hulls):
    ctx.b.deform(lambda Q: np.c_[Q[:, :2], Q[:, 2] - Q[:, 0] * S_]); ctx.hulls = [[(x, y, z - x * S_) for x, y, z in h] for h in hulls]
def _wet_paint(tidal, L_):
    def fn(Q, C):
        m = pnoise_xy(Q[:, 0], Q[:, 1], L_, 6, 896, 3, 4.); C = C.copy()
        if tidal: C[:, 0] = np.maximum(C[:, 0], .85); C[:, 1] = np.clip(C[:, 1] + .35 + .7 * m, 0, .9); C[:, 2] = np.clip(C[:, 2] + .4, 0, 1)
        else: C[:, 0] = np.clip(C[:, 0] + .12 + .3 * m, 0, 1); C[:, 1] = np.clip(C[:, 1] + .05 + .4 * m, 0, .7); C[:, 2] = np.clip(C[:, 2] + .15, 0, 1)
        return C
    return fn
def hand_launch(seed, tidal=False):
    ctx = Ctx(seed); b = ctx.b; L_, HW, S_ = 3., .95, 1 / 6; r = np.random.default_rng(seed + tidal); n = 20; w = L_ / n
    for s in (-1, 1):
        for a, c, _, _, sid in courses(L_, [.20], .45, .80, 881 + s, 7 * tidal, 0, True, 0.): hew(b, (c - a - .010, .15, .32), ((a + c) / 2, s * (HW - .075), .055 - .16), I3, LIME, sid, r=.022, amp=.006, chips=.02, moss=.2, grime=.5)
        for k in range(n):
            y = .30; 
            for l in split_len(HW - .155 - .30, .10, .16, np.random.default_rng(key_seed(88, k, s, 7 * tidal))): hew(b, (w - .012, l - .010, .14), (w * (k + .5) + r.uniform(-.003, .003), s * (y + l / 2), -.072 + r.uniform(-.006, .004)), I3, BASALT, key_seed(88, k, s, y, tidal), r=.022, amp=.004, chips=.006, grime=r.uniform(.4, .8), moss=.15); y += l
    for k in range(6):                                                                   # greased half logs across the middle
        x = .25 + .5 * k; logwood(b, [(0, -.285), (.060, -.285), (.068, -.24), (.064, 0), (.068, .24), (.060, .285), (0, .285)], key_seed(seed, "sk", k), n=16, checks=0, O=(x, 0, -.022), axis=(0, 1, 0), amp=.004)
        for q in (-1, 1): hew(b, (.40, .275, .10), (x + .25, q * .141, -.062 + r.uniform(-.004, .004)), I3, LIME, key_seed(seed, "fl", k, q, tidal), r=.018, amp=.006, chips=.012, grime=.6, moss=.2) if k < 5 else [hew(b, (.19, .275, .10), (x0, q * .141, -.062), I3, LIME, key_seed(seed, "fe", q, x0, tidal), r=.018, amp=.006, chips=.012, grime=.6, moss=.2) for x0 in (.10, 2.90)]
    bx(b, FL, .001, L_ - .001, -HW + .05, HW - .05, -.62, -.045, GRIT, 1, r=0, grime=.9)
    if tidal: P = np.repeat(np.stack([r.uniform(.1, 2.9, 60), r.choice([-1, 1], 60) * (HW + .002), r.uniform(-.10, .03, 60)], 1), 6, 0); P = P + r.normal(0, 1, P.shape) * (.04, 0, .01); fronds(b, P, np.c_[0 * P[:, 0], np.sign(P[:, 1]), 0 * P[:, 0]], .18, .022, seed)
    b.paint(_wet_paint(tidal, L_)); _slope(ctx, S_, [box_hull(0, L_, -HW + .15, HW - .15, -.6, 0)] + [box_hull(0, L_, *sorted((s * (HW - .15), s * HW)), -.6, .055) for s in (-1, 1)])
    return hdone(ctx, wet=False, clips=tile_clips(0, L_, cap=True), module=(L_, 0, -L_ * S_), pivot="upper end on the centre line, z = 0 at the ramp surface; falls 1 in 6 along +X", connections=[("upper", (0, 0, 0), (-1, 0, 0)), ("lower", (L_, 0, -L_ * S_), (1, 0, 0))], view=dict(az=-38, eye=1.8, ground_z=-.95, fill=.8), close=dict(at=(1.5, -.3, -.2), az=-60, pitch=32, dist=1.7),
        notes=("Tidal copy with its own stones, weed and a wet surface: use it from z = -1.0 down." if tidal else "Upper, mostly dry copy.") + " Hand launch for skiffs, 1.9 m wide: small basalt setts for the feet, greased half logs every 0.5 m for the keel. Place the next module at (3, 0, -0.5); five modules reach -2.5.")
def rail_incline(seed, tidal=False):
    ctx = Ctx(seed); b = ctx.b; L_, HW, S_, G_ = 6., 2.9, .1, 1.30; r = np.random.default_rng(seed + tidal); v = 5 * tidal; n = 8; w = L_ / n
    lanes = ((-HW + .36, -G_ - .19), (-G_ + .19, -.23), (.23, G_ - .19), (G_ + .19, HW - .36))
    for q, (y0, y1) in enumerate(lanes):
        for k in range(n):
            y = y0
            for j, l in enumerate(split_len(y1 - y0, .85, 1.3, np.random.default_rng(key_seed(189, k, q, v)))): rr = np.random.default_rng(key_seed(189, k, q, j, v)); grooved_stone(b, w * k, w, y, l, .24, key_seed(189, k, q, j, v), n=3, depth=.020, dz=rr.uniform(-.004, .004), wet=.1, moss=.08, grime=rr.uniform(.3, .6)); y += l
    for s in (-1, 1):
        for a, c, _, _, sid in courses(L_, [.3], .9, 1.5, 892 + s, v, 0, True, 0.): hew(b, (c - a - .010, .352, .50), ((a + c) / 2, s * (HW - .178), .20 - .25), I3, LIME, sid, r=.035, amp=.006, chips=.026, moss=.15, grime=.5)
        tb(b, FL, .003, L_ - .003, s * G_ - .165, s * G_ + .165, -.24, -.012, TIMBER, key_seed(seed, "bk", s), checks=2, step=.9, r=.012, grime=.8); pr = [(-.055, 0), (.055, 0), (.055, .012), (.013, .020), (.013, .058), (.030, .068), (.030, .090), (-.030, .090), (-.030, .068), (-.013, .058), (-.013, .020), (-.055, .012)]
        extr(b, [(.004, s * G_, -.012), (L_ - .004, s * G_, -.012)], pr, IRON, key_seed(seed, "rl", s), .35); [(flat(b, FL, rect(x - .05, x + .05, s * G_ + e * .085 - .035, s * G_ + e * .085 + .035), .004, .016, seed=3), bolt(b, (x, s * G_ + e * .095, .004), (0, 0, 1), .012, 3)) for x in np.arange(.375, L_, .75) for e in (-1, 1)]
        tb(b, FL, .003, L_ - .003, *sorted((s * .165, s * .225)), -.22, .0, TIMBER, key_seed(seed, "tr", s), checks=1, step=.9)
    bx(b, FL, .001, L_ - .001, -HW + .06, HW - .06, -1.15, -.235, BASALT, 1, r=0, grime=.9, hewn=False); xs = (1., 3., 5.)
    for x in xs: lathe(b, [(0, -.12), (.055, -.12), (.050, 0), (.055, .12), (0, .12)], (x, 0, -.062), (0, 1, 0), 18, IRON, 5, grime=.5); rod(b, (x, -.17, -.062), (x, .17, -.062), .016, IRON, 4)
    x = np.linspace(.015, L_ - .015, 90); chain(b, np.stack([x, 0 * x + .015 * np.sin(x * math.pi / 3), -.075 + .062 * np.exp(-(np.min([np.abs(x - q) for q in xs], 0) / .22) ** 2)], 1), .013, seed)
    if tidal: P = np.repeat(np.stack([r.uniform(.2, 5.8, 110), r.choice([-1, 1], 110) * (HW + .001), r.uniform(-.25, .12, 110)], 1), 7, 0); P = P + r.normal(0, 1, P.shape) * (.05, 0, .015); fronds(b, P, np.c_[0 * P[:, 0], np.sign(P[:, 1]), 0 * P[:, 0]], .24, .026, seed)
    b.paint(_wet_paint(tidal, L_)); _slope(ctx, S_, [box_hull(0, L_, -HW + .35, HW - .35, -1.1, 0)] + [box_hull(0, L_, *sorted((s * (HW - .355), s * HW)), -1.1, .20) for s in (-1, 1)] + [box_hull(0, L_, s * G_ - .03, s * G_ + .03, 0, .078) for s in (-1, 1)])
    return hdone(ctx, wet=False, clips=tile_clips(0, L_, cap=True), module=(L_, 0, -L_ * S_), pivot="upper end on the centre line, z = 0 at the ramp surface; falls 1 in 10 along +X", connections=[("upper", (0, 0, 0), (-1, 0, 0)), ("lower", (L_, 0, -L_ * S_), (1, 0, 0)), ("rails", (0, 0, .078), (-1, 0, 0))], view=dict(az=-38, eye=2.8, ground_z=-1.8, fill=.8), close=dict(at=(2.6, -1.1, -.2), az=-60, pitch=30, dist=2.6),
        notes=("Tidal copy with its own stones, weed and a wet surface: use it from z = -1.2 down." if tidal else "Upper, mostly dry copy.") + " Slip railway for hauling out cargo boats, 5.8 m wide: grooved slabs, two iron rails 2.60 m apart, haulage chain on rollers in a middle channel. The carriage ORRA-1090 runs on it. Place the next module at (6, 0, -0.6); five modules reach -3.0.")
