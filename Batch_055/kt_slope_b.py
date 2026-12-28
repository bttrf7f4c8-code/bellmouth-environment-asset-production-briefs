"""ORRA-1731 to 1740: kit pieces for raised floors and sloping ground, part B (eave, ridge, stair, bridge, fence, yard wall, gate, work bay, store, lookout)."""
from kt_base import *
FE = lambda v: (RF[0] + RF[1][:, 1] * v, np.stack([RF[1][:, 0], RF[1][:, 2], -RF[1][:, 1]], 1))          # plane across the rafter tails at v

# ---------------------------------------------------------------- 1731 eave with a log gutter, step cheek
def log_eave(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); vE = -.625; tails = [x + .084 for x in RAF]; roof_deck(b, RF, .0008, 1.9992, vE + .012, .000, s("d"), tails, rv=(vE - .015, .36)); shakes(b, RF, 0, 2., vE, 0, s("sh"))
    yg, zg = -.625, -.462; n = 13; a = np.linspace(math.pi, 2 * math.pi, 9)                          # hollowed log on crooked arms
    out = [(.100 * math.cos(q), .100 * math.sin(q)) for q in a]; inn = [(.066 * math.cos(q), .070 * math.sin(q) + .004) for q in a][::-1]; prof = out + [(.100, .012), (.066, .012)] + inn[1:-1] + [(-.066, .012), (-.100, .012)]
    q = Buf(); extr(q, [(.0006, yg, zg), (1.9994, yg, zg)], prof, TIMBER, s("lg"), grime=.6, moss=.12, wet=.25, caps=True); b.merge(q)
    for x in tails:                                          # crooked arm under every rafter tail
        sweep(b, [(x, -.055, -.52), (x, -.20, -.585), (x, -.42, -.600), (x, -.625, -.592), (x, -.735, -.545), (x, -.765, -.470)], .070, [.075, .078, .070, .062, .055, .040], (1, 0, 0), TIMBER, s("ar", x), .5, bevel=.16)
        T(b, x - .055, x + .055, -.84, -.105, .0, .062, TIMBER, s("wp", x), "v", r=.008, wear=.005, fix=(-.75, -.20)); [bolt(b, W(x, z, .0615), (0, -1, 0), .012, s("bt", x, z)) for z in (-.77, -.20)]; sweep(b, curve((x, -.055, -.74), (x, -.17, -.66), (x, -.30, -.585), 6), .055, .060, (1, 0, 0), TIMBER, s("kn", x), .5, bevel=.13)
        ts(b, (x, -.46, -.60), (x, -.46, -.345), .050, .055, TIMBER, s("po", x), up=(0, 1, 0), checks=0, r=.005)
    ctx.hull(RF, 0, 2, vE, 0, 0, .17); ctx.hbox(0, 2, yg - .11, yg + .11, zg - .11, zg + .02)
    return done(ctx, module=(2., 0, 0), pivot="outer edge of the wall head, left end", connections=[("roof", (1, 0, 0), (0, .8, .6)), ("side_start", (0, -.25, -.1875), (-1, 0, 0)), ("side_end", (2, -.25, -.1875), (1, 0, 0)), ("gutter_start", (0, yg, zg), (-1, 0, 0)), ("gutter_end", (2, yg, zg), (1, 0, 0))], view=dict(az=-60, ground_z=-1.5), close=dict(at=(.6, -.5, -.42), az=-50, pitch=16, dist=1.7), notes="Eave with a gutter made of a hollowed log, 0.20 m wide, on crooked arms: on a slope it keeps the roof water away from the uphill wall. Overhang and roof line as in EaveExtension_2m; arms and posts reach 0.84 m down the wall. The gutter is level: let it run out into a RainChain or a barrel at the end of the row.")
def step_cheek(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); f = (np.array([.026, 0, 0]), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)); ys = np.r_[-.50, -.50 + np.cumsum(split_len(2.50, .14, .20, r))]; top = lambda y: .75 * y + .105; bot = lambda y: .75 * y - .335
    for k, (a, c) in enumerate(zip(ys[:-1], ys[1:])): a, c = a + .0012, c - .0012; prism(b, ccw([(a, bot(a)), (c, bot(c)), (c, top(c)), (a, top(a))]), mv(f, w=r.uniform(-.0015, .0010)), .022, TIMBER, s("p", k), math.pi / 2, grime=.5, moss=.08); [nail(b, P3(f, (a + c) / 2, .75 * (a + c) / 2 + z, -.0004), (1, 0, 0), .006, s("n", k, z)) for z in (-.02, -.25)]
    for z0, z1, w0, w1, t in ((.045, .150, .0, .024, "cb"), (-.090, -.010, -.055, -.0235, "in")): prism(b, ccw([(-.52, .75 * -.52 + z0), (2., 1.5 + z0), (2., 1.5 + z1), (-.52, .75 * -.52 + z1)]), mv(f, w=w1), w1 - w0, TIMBER, s(t), -math.atan2(3, 4), grime=.5)      # cap under the shakes, ledger behind
    n = 9
    for i in range(n): y0 = -.50 + i * 2.5 / n; y1 = y0 + 2.5 / n + .05; prism(b, ccw([(y0, bot(y0) - .004), (min(y1, 2.), bot(min(y1, 2.)) - .004), (min(y1, 2.), bot(min(y1, 2.)) + .115), (y0, bot(y0) + .115)]), mv(f, w=.0052 + .0022 * (i % 2)), .004, LEAD, s("so", i), grime=.4)      # stepped lead soakers
    ctx.hulls.append([(x, y, q(y)) for x in (0, .05) for y in (-.5, 2.) for q in (top, bot)]); return done(ctx, module=(0, 2., 1.5), pivot="outer edge of the wall head of the higher roof, on the grid line between the two houses", connections=[("eave", (0, -.5, -.375), (0, -.8, -.6)), ("ridge", (0, 2, 1.5), (0, .8, .6)), ("upper_roof", (0, 1, .75), (-1, 0, 0)), ("lower_roof", (0, 1, .25), (1, 0, 0))], view=dict(az=-50, ground_z=-1.), close=dict(at=(0, .6, .35), az=-40, pitch=12, dist=1.6), notes="Closes the side of a roof where the next house of the row stands one site step (0.50 m) lower: upright boards, cap and lead soakers, 0.44 m high. As built the lower roof is on the right; mirror it (scale X = -1) for a lower roof on the left. Covers the eave and one RoofPanel_2m; the shakes of both roofs run against it.")

# ---------------------------------------------------------------- 1732 ridge that ends over a lower roof
def ridge_step(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); e = .0008; T(b, e, 2.030, -.235, -.040, -.050, .050, TIMBER, s("rb"), "u", r=.008, checks=2)
    for f, sg in ((RF, 1), (RB, -1)):
        u0, u1 = (e, 2. - e) if sg > 0 else (-2. + e, -e); g1 = f[1]; prism(b, ccw([(-.002, .0), (-.105, .0), (-.105, .1165), (-.002 + .087, .1165)]), (g1 @ np.array([u1, 0, 0]), np.stack([g1[:, 1], g1[:, 2], g1[:, 0]], 1)), u1 - u0, TIMBER, s("fl", sg), grime=.8); b.U[-1] = b.U[-1][..., ::-1]
    n = 5; L_ = 2. / n; th = math.atan2(3, 4)                 # ridge slabs of stone: five caps, each lapping the next downhill one
    for i in range(n):
        x0, x1 = i * L_ + (.0008 if i == 0 else .003), (i + 1) * L_ + (.050 if i < n - 1 else .045); up = .010 * (0 if i % 2 else 1)
        for sg in (-1, 1): v_ = np.array([0, -sg * CS, -SN]) * -1; O = np.array([(x0 + x1) / 2, 0, .262 + up]); d = np.array([0, sg * CS, -SN]); nn = np.array([0, sg * SN, CS]); hew(b, (x1 - x0, .285 if sg > 0 else .268, .036), O + d * (.137 if sg > 0 else .152) + nn * .0, np.stack([(1., 0, 0), np.cross(nn, (1., 0, 0)), nn], 1), LIME, s("cp", i, sg), r=.012, amp=.004, chips=.012, moss=.25, wet=.05)
    f = (np.array([2.036, 0, 0]), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)); w_ = lambda z: max(.0, (.205 - z) / .75)                                    # boarded triangle that stands on the lower ridge
    ys = np.linspace(-.42, .42, 6)
    for k, (a, c) in enumerate(zip(ys[:-1], ys[1:])): zt = lambda y: .205 - .75 * abs(y); zb = lambda y: -.225 - .75 * abs(y) * .72; pts = [(a + .001, zb(a))] + ([(0, zb(0))] if a < 0 < c else []) + [(c - .001, zb(c)), (c - .001, zt(c))] + ([(0, zt(0))] if a < 0 < c else []) + [(a + .001, zt(a))]; prism(b, ccw(pts if k != 2 else [(a + .001, zb(a)), (c - .001, zb(c)), (c - .001, zt(c)), (0, zt(0)), (a + .001, zt(a))]), f, .024, TIMBER, s("tb", k), math.pi / 2, grime=.5)
    for sg in (-1, 1): prism(b, ccw([(0, .115), (0, .235), (sg * .46, .235 - .345), (sg * .46, .115 - .345)]), mv(f, w=.024), .0235, TIMBER, s("bb", sg), -sg * -th, grime=.5)
    T(b, -.050, .050, -.40, .46, .0235, .072, TIMBER, s("fi"), "v", f, r=.010, wear=.006, checks=2); lathe(b, [(0, 0), (.030, 0), (.034, .010), (.022, .024), (.030, .042), (.052, .075), (.054, .100), (.040, .128), (.016, .150), (0, .156)], P3(f, 0, .458, .048), UP, 16, TIMBER, s("kn")); boss(b, [(0, .050), (.022, .046), (.040, .028), (.046, .010), (.046, -.012)], P3(f, 0, -.405, .048), (0, 0, -1), 14, TIMBER, s("dr"))
    [peg(b, P3(f, y, z, .0725), (1, 0, 0), s("pg", y, z), .012) for y, z in ((-.022, .10), (.022, .10), (0, -.20), (0, -.33))]
    ctx.hulls.append([(x, y, z) for x in (0, 2.05) for y, z in ((-.24, .0), (.24, .0), (.24, .10), (-.24, .10), (0, .31))]); ctx.hbox(2., 2.11, -.42, .42, -.5, .2); return done(ctx, module=(2., 0, 0), pivot="ridge line where the undersides of both roof planes meet", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0)), ("lower_ridge", (2, 0, -.5), (1, 0, 0)), ("roof_front", (1, 0, 0), (0, -.8, -.6)), ("roof_back", (1, 0, 0), (0, .8, -.6))], view=dict(az=-42, ground_z=-1.2), close=dict(at=(1.95, 0, .05), az=-38, pitch=8, dist=1.6), notes="Last ridge piece of a house whose neighbour in the row stands one site step (0.50 m) lower: cap of lapped stone slabs, boarded end with a turned knob over the lower ridge. The other end joins RidgeJoint_2m. Below the boards RoofPanel_StepCheek closes the slope on both sides. Turn it by 180 degrees when the lower house is on the left.")

# ---------------------------------------------------------------- 1733 terrace stair
def terrace_stair(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); g, h = 2. / 3, .5 / 3; bx(b, FL, .10, 1.90, .10, 1.98, -.55, -.14, GRIT, 3, r=0, grime=1.)
    for i in range(3):
        y0 = i * g; zt = (i + 1) * h; x = .004                # riser stones, then a tread of setts laid in rows
        for j, l_ in enumerate(split_len(1.992, .50, .82, r)): bx(b, FL, x + .002, x + l_ - .002, y0 + .001, y0 + .205, zt - .40, zt - .001 - r.uniform(0, .004), LIME, s("r", i, j), hewn=True, r=.022, amp=.006, chips=.02, moss=.14, wet=.08, grime=.5); x += l_
        y = y0 + .210; bx(b, FL, .2, 1.8, y0 + .20, y0 + g + .04, zt - .30, zt - .035, GRIT, 5 + i, r=0, grime=1.)
        for j, d in enumerate(split_len(g - .214, .105, .125, r)):
            x = .172
            for k, l_ in enumerate(split_len(2 - .344, .11, .20, np.random.default_rng(s("w", i, j)))): bx(b, FL, x + .004, x + l_ - .004, y + .004, y + d - .004, zt - .10, zt - .006 - r.uniform(0, .006), BASALT, s("t", i, j, k), hewn=True, r=.018, amp=.004, chips=.012, moss=.12 * (r.random() < .5), wet=.05, grime=.5); x += l_
            y += d
        for x0, x1 in ((.004, .168), (1.832, 1.996)): bx(b, FL, x0, x1, y0 + .209, y0 + g - .003, zt - .40, zt - .002, LIME, s("ed", i, x0), hewn=True, r=.020, amp=.005, chips=.016, moss=.2, wet=.08, grime=.5)
    [ctx.hbox(0, 2, i * g, 2. if i == 2 else (i + 1) * g, -.24 + i * h, (i + 1) * h) for i in range(3)]
    return done(ctx, module=(2., 2., .5), pivot="left end of the foot, lower level", connections=[("foot", (1, 0, 0), (0, -1, 0)), ("top", (1, 2, .5), (0, 1, 0)), edge("side_start", (0, 1, .25)), edge("side_end", (2, 1, .25))], view=dict(az=-52, ground_z=0.), close=dict(at=(.6, .5, .25), az=-58, pitch=24, dist=1.8), notes="Garden stair for the site slope 1 : 4: three broad steps of 16.7 cm rise and 66.7 cm going climb one site step of 0.50 m over one grid length. Riser stones, treads of small basalt setts between edge stones. Repeats up the hill and sideways. The last tread is level with the foot of the next module, with FoundationTile_4m or a floor.")

# ---------------------------------------------------------------- 1734 bridge from an upper floor to the hill
def hill_bridge(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); y = -1.997; k = 0
    for d in split_len(1.994, .15, .21, r): T(b, .02, 1.98, y + .004, y + d - .004, -.052 + r.uniform(-.0015, .001), .0 + r.uniform(-.0015, .001), TIMBER, s("d", k), "u", FL, r=.008, wear=.007, checks=int(r.random() < .5), fix=(.32, 1.68), moss=.1, wet=.04); y += d; k += 1
    for x in (.32, 1.68): q = turned_log(b, (x, -1.9994, -.158), (x, -.0006, -.158), .105, s("lg", x)); [bolt(b, (x + dx, -1.99 + .33 + i * .55, .0005), UP, .011, s("bo", x, i, dx)) for i in range(3) for dx in (.0,)]
    for i, y in enumerate((-.42, -1.58)): T(b, .06, 1.94, y - .05, y + .05, -.345, -.255, TIMBER, s("tr", i), "u", FL, r=.009, checks=1); [T(b, x - .012, x + .012, y - .022, y + .022, -.36, -.06, IRON, s("sb", i, x), "w", FL, r=.003, checks=0) for x in (.20, .44, 1.56, 1.80)]      # cross pieces hung on iron straps
    for x, sg in ((.075, 1), (1.925, -1)):
        f = sf(x)
        for u in (-1.58, -.42): T(b, u - .040, u + .040, -.30, 1.02, -.034, .034, TIMBER, s("p", x, u), "v", f, r=.009, wear=.006)
        T(b, -1.9992, -.0008, 1.015, 1.068, -.050, .050, TIMBER, s("h", x), "u", f, r=.015, wear=.008, checks=2)
        lattice(b, f, -1.9992, -.0008, .14, .93, -.012, s("lt", x), d=.232, lw=.036, th=.012); [T(b, -1.9992, -.0008, *q, -.024, .024, TIMBER, s("m", x, q[0]), "u", f, r=.006, checks=1) for q in ((.075, .145), (.905, .965))]
    ctx.hbox(0, 2, -2, 0, -.26, 0); [ctx.hbox(x - .05, x + .05, -2, 0, 0, 1.07) for x in (.075, 1.925)]
    return done(ctx, module=(2., 2., 0), pivot="wall face at the left grid point, walking surface level with the floor behind", connections=[("wall", (1, 0, 0), (0, 1, 0)), ("outer_end", (1, -2, 0), (0, -1, 0))], view=dict(az=-48, ground_z=-1.5), close=dict(at=(.3, -.7, .05), az=-46, pitch=8, dist=2.2), notes="Footbridge, 2.00 m long and 1.79 m clear between lattice railings, from the door of an upper floor to the hill behind the house. Two logs carry the deck; modules follow each other every 2 m, up to two between supports. The far end rests on BalconyModule_HillAbutment or on another wall.")
def turned_log(b, p0, p1, r, seed, mat=TIMBER, n=14, **k):
    """Peeled log between two points, slightly uneven, saw cuts at the ends."""
    p0, p1 = V(*p0), V(*p1); d = p1 - p0; L_ = np.linalg.norm(d); d = d / L_; u, v = perp(d); t = np.linspace(0, 2 * np.pi, n + 1)[:-1]; m = max(4, int(L_ / .35)); R_ = []; rg = np.random.default_rng(seed); ph = rg.uniform(0, 6, 3)
    for i in range(m + 1): q = i / m; w = math.sin(math.pi * q); rr = r * (1 + w * (.035 * np.sin(2 * t + ph[0] + q * 3) + .025 * np.sin(3 * t + ph[1] - q * 4))); o = p0 + d * L_ * q + u * .010 * w * math.sin(ph[2]); R_.append(o + np.outer(rr * np.cos(t), u) + np.outer(rr * np.sin(t), v))
    loft_out(b, R_, mat, seed, k.get("grime", .5), caps=False, moss=k.get("moss", .06)); [prism(b, np.c_[r * np.cos(t), r * np.sin(t)], (o, np.stack([u, v * (1 if s_ > 0 else -1), d * s_], 1)), .003, ENDG, seed + 1, grime=.4) for o, s_ in ((p0, -1), (p1, 1))]
def hill_abutment(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); zs = zsplit(-1.45, -.268, .20, .30, s("h"))
    for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])): rough_course(b, back(-.665), -1.998, -.002, a, c, -.40, -.001, s("f", j), .28, .56, first=.18 + .2 * (j % 2), moss=.25, wet=.1)      # bank seat, face towards the house
    bx(b, FL, .02, 1.98, -1.0, -.705, -1.45, -.30, GRIT, 3, r=0, grime=1.); x = 0
    for i, l_ in enumerate((.96, 1.04)): bx(b, FL, x + .003, x + l_ - .003, -1.003, -.640, -.350, -.263, LIME, s("bs", i), hewn=True, r=.018, amp=.004, chips=.014, moss=.15, grime=.5); x += l_
    x = 0
    for i, l_ in enumerate(split_len(2., .55, .80, r)): bx(b, FL, x + .003, x + l_ - .003, -1.42, -1.006, -.60, -.001 - r.uniform(0, .003), LIME, s("sl", i), hewn=True, r=.024, amp=.006, chips=.02, moss=.2, grime=.5); x += l_                                    # threshold on the hill side
    for x0, x1 in ((-.36, -.004), (2.004, 2.36)):            # wing walls along the bank, stepped down
        for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])): rough_course(b, back(-.665), -x1, -x0, a, c, -.62, -.001, s("w", j, x0), .30, .40, moss=.3, wet=.1)
        hew(b, (.40, .70, .10), ((x0 + x1) / 2, -.975, -.215), I3, LIME, s("wc", x0), r=.022, amp=.006, chips=.018, moss=.35)
    b.xform(I3, V(0, 1., 0)); ctx.hbox(-.36, 2.36, -.285, .335, -1.45, -.263); ctx.hbox(0, 2, -.42, -.006, -.6, 0); return done(ctx, module=None, pivot="outer end of the last bridge module, left grid point, walking surface", connections=[("bridge", (1, 0, 0), (0, 1, 0)), ("path", (1, -.42, 0), (0, -1, 0))], view=dict(az=128, ground_z=-1.15), close=dict(at=(1.0, .2, -.2), az=128, pitch=18, dist=2.4), notes="Bank seat for the far end of BalconyModule_HillBridge: the bridge logs lie on two slabs behind the face, a threshold stone meets the path. Stands in the slope; the face reaches 1.45 m below the path. Place its pivot at the outer end of the last bridge module (2.00 m in front of the pivot of that module): the last 0.36 m of the logs then rest on the slabs.")

# ---------------------------------------------------------------- 1735 fence with raked rails
FALL = .25
def _rail_post(b, seed, h=1.30): P(b, 0, 0, -.55, h, .135, seed, r=.016, wear=.010, checks=3, moss=.12); prism(b, ccw([(-.080, 0), (.080, 0), (.050, .055), (-.050, .055)]), (np.array([0, -.068, h - .002]), FR[1]), .136, TIMBER, seed + 2, grime=.6)
def raked_fence(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); _rail_post(b, s("p"))
    for i, z in enumerate((.22, .56, .90, 1.18)):            # cleft rails: thick butt to thin tip in turn, ends tapered into the posts
        th = (.052, .036) if i % 2 else (.036, .052); n = 9; X = np.linspace(-.060, 2.060, n); path = [(x, .006 * math.sin(x * 2.3 + i), z - FALL * x + .012 * math.sin(math.pi * x / 2 + i)) for x in X]; k = np.interp(X, [-.06, .10, 1.90, 2.06], [.55, 1., 1., .55]); hh = np.interp(X, [0, 2], th) * 2 * k; ww = np.interp(X, [0, 2], (.042, .034) if i % 2 else (.034, .042)) * 1.35 * k
        q = [np.array([(x, y + w * c1, zz + h_ * c2) for c1, c2 in ((-.5, -.36), (0, -.52), (.5, -.30), (.46, .30), (.05, .5), (-.44, .34))]) for (x, y, zz), h_, w in zip(path, hh, ww)]; loft_out(b, q, TIMBER, s("r", i), .5, moss=.10)
    B_(b, (.10, -.052, .10), (1.90, -.052, .10 + .92 - FALL * 1.9 + .13), .030, .070, s("d"), checks=1, r=.006); [nail(b, (x, -.0675, z), (0, -1, 0), .008, s("n", x)) for x, z in ((.55, .335), (1.42, .775))]
    ctx.hulls.append([(x, y, z - FALL * x) for x in (-.06, 1.94) for y in (-.05, .05) for z in (0, 1.25)]); return done(ctx, module=(2., 0, .5), pivot="middle of the first post, ground level", connections=[edge("start", (0, 0, 0)), edge("end", (2, 0, -.5))], view=dict(az=-60, ground_z=-.5), close=dict(at=(.1, 0, .75), az=-62, pitch=12, dist=1.5), notes="Post-and-rail fence of cleft oak for sloping ground: four rails and a brace, 1.30 m high, falling one site step (0.50 m) per grid length. The rails run into the next post; end a run with FenceSection_RakedEndPost. Mirror it (scale X = -1) for ground that rises to the right. Each following module is placed 0.50 m lower.")
def raked_post(seed):
    ctx = Ctx(seed); _rail_post(ctx.b, seed); ctx.hbox(-.068, .068, -.068, .068, -.55, 1.35); B_(ctx.b, (.0, .09, .92), (.0, .78, -.18), .075, .085, seed + 5, checks=2, r=.010, moss=.1); return done(ctx, module=None, pivot="middle of the post, ground level", connections=[("fence", (0, 0, 0), (-1, 0, 0))], view=dict(az=-140, ground_z=0.), close=dict(at=(0, 0, .95), az=-140, pitch=14, dist=1.2), notes="Last post of a raked fence, held by a raking strut that goes into the ground 0.7 m behind it. Turn it so that the strut stands uphill.")

# ---------------------------------------------------------------- 1736 stepped yard wall
def stepped_wall(seed):
    import orra_settle
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); t = .40
    for i in range(2):
        x0, dz = i * 1.0, -.25 * i; zs = zsplit(-.62, 1.10, .17, .27, s("h", i)); q = Buf(); stonewall(q, 1., zs, t, s("m", i), moss=.22, y0=-t / 2, lo=.20, hi=.42)
        bat = lambda V_: np.c_[V_[:, 0], V_[:, 1] * (1 + .13 * np.clip(1.10 - V_[:, 2], 0, 1.8)), V_[:, 2]]; q.deform(bat); q.xform(I3, (x0, 0, dz)); b.merge(q)
        for sg in (-1, 1): hew(b, (1.028 if i == 0 else .985, .262, .085), (x0 + (.514 if i == 0 else .505), sg * .130, 1.148 + dz), rot("x", -sg * .10), LIME, s("cp", i, sg), r=.018, amp=.005, chips=.016, moss=.3, grime=.5)      # coping of two slabs that shed the rain to both sides
        x = x0
        for k, l_ in enumerate(split_len(1.0, .30, .40, np.random.default_rng(s("rl", i)))): hew(b, (l_ - .006, .215, .115), (x + l_ / 2, 0, 1.228 + dz), I3, LIME, s("rr", i, k), r=.045, amp=.006, chips=.016, moss=.35, grime=.5); x += l_
        ctx.hbox(x0, x0 + 1., -.27, .27, -.62 + dz, 1.27 + dz)
    orra_settle.settle(b, rounds=12)          # mortar cores in one plane move apart
    return done(ctx, module=(2., 0, .5), pivot="middle of the wall on the ground line, left end", connections=[edge("start", (0, 0, 0)), edge("end", (2, 0, -.5))], view=dict(az=-60, ground_z=-.42), close=dict(at=(1., -.2, 1.0), az=-60, pitch=14, dist=1.7), notes="Yard wall for the site slope: two level lengths of 1.00 m, each 0.25 m lower than the one before, 1.29 m high above the upper ground line. Mortared field stone, coping of paired slabs under a round ridge stone. Goes 0.62 m into the ground, so the ground beside it may be sloped or stepped. Place each following module 0.50 m lower; mirror it for a slope that rises to the right. Piers: PerimeterWall_EndPier.")

# ---------------------------------------------------------------- 1737 iron hoop gate on steps
def hoop_gate(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); xa, xb = .32, 3.68; f = FR
    for x, sx in ((xa, -1), (xb, 1)):                        # piers, their outer side on the grid line; the front stones are 5 mm narrower on each side, so that the pier of a second gate one step higher does not share their planes
        lo_, hi_ = (x - .3185, x + .27) if sx < 0 else (x - .27, x + .3185)
        zs = zsplit(-.75, 1.36, .24, .34, s("h", x)); bx(b, FL, lo_ + .07, hi_ - .07, -.55, .55, -.74, 1.33, GRIT, 3, r=0, grime=1.)
        for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])):
            m = (.26, -.18, .10)[j % 3]
            for i, (y0, y1) in enumerate(((-.62, m), (m, .62))): [bx(b, FL, p + .002 + .005 * (i == 0), q - .002 - .005 * (i == 0), y0 + .002, y1 - .002, a + .002, c - .002, LIME, s("q", x, j, i, p), hewn=True, r=.022, amp=.006, chips=.018, moss=.22 * (a < .4) + .06, wet=.12 * (a < 0), grime=.48) for p, q in (((lo_, hi_),) if (i + j) % 2 else ((lo_, x + .02), (x + .02, hi_)))]
        hew(b, (.64, 1.36, .10), (x, 0, 1.41), I3, LIME, s("cp", x), r=.022, amp=.005, chips=.018, moss=.25); hew(b, (.46, .46, .10), (x, 0, 1.508), I3, LIME, s("cq", x), r=.024, amp=.005, chips=.016, moss=.2); lathe(b, [(0, 0), (.115, 0), (.115, .022), (.070, .040), (.062, .16), (.078, .175), (.078, .20), (0, .20)], (x, 0, 1.555), UP, 20, GIRON, s("sh", x)); [bolt(b, (x + dx, dy, 1.577), UP, .011, s("b", x, dx, dy), GIRON) for dx in (-.075, .075) for dy in (-.045, .045)]
    for i in range(3):                                       # three steps between the piers, 0.50 m of rise
        z = (i + 1) / 6.; y0 = -.4985 + i / 3.; x = xa + .27
        for j, l_ in enumerate(split_len(xb - xa - .54, .62, 1.0, r)): bx(b, FL, x + .002, x + l_ - .002, y0, .4985 if i == 2 else y0 + .36, z - .34, z - .001 * j - .006 * (i == 2), LIME, s("st", i, j), hewn=True, r=.024, amp=.006, chips=.02, moss=.12, wet=.08, grime=.5); x += l_
    cx, R, zc = 2., (xb - xa) / 2, 1.74; K = [math.pi * (1 - t) for t in np.linspace(0, 1, 33)]        # double hoop of flat iron with rings between, in the green of the conservatories
    arc = lambda rr, dz=0.: [(cx + rr * math.cos(a), 0, zc + dz + (rr * .92) * math.sin(a)) for a in K]; [sweep(b, arc(rr), w, t, (0, 1, 0), GIRON, s("hp", rr), .45, bevel=.12) for rr, w, t in ((R, .070, .026), (R - .20, .055, .022))]
    n = 15
    for i in range(n): a = math.pi * (i + .5) / n; m = R - .10; ring(b, (cx + m * math.cos(a), 0, zc + m * .92 * math.sin(a)), .078, .0085, (0, 1, 0), GIRON, s("rg", i), 20, 7)
    for x, sg in ((xa, 1), (xb, -1)): sweep(b, [(x, 0, 1.75), (x, 0, 1.66)], .070, .026, (0, 1, 0), GIRON, s("f0", x), .45); rod(b, (x + sg * .20, 0, zc + .02), (x + sg * .02, 0, 1.70), .013, GIRON, s("f1", x), 8); sweep(b, [(x + sg * .20, 0, 1.76), (x + sg * .20, 0, 2.02)][::-1], .05, .02, (0, 1, 0), GIRON, s("f2", x), .45)
    zt = zc + R * .92; [sweep(b, [(cx + sg * p[0], 0, zt + p[1]) for p in ((.0, .33), (.05, .345), (.12, .30), (.17, .21), (.27, .105), (.40, .030), (.52, -.075))], .034, .014, (0, 1, 0), GIRON, s("sc", sg), .45) for sg in (-1, 1)]; lathe(b, [(0, 0), (.022, 0), (.024, .30), (.036, .31), (.052, .355), (.046, .395), (.020, .43), (.012, .50), (0, .52)], (cx, 0, zt + .010), UP, 14, GIRON, s("fn"))
    zl = zt - .20 * .92; rod(b, (cx, 0, zl), (cx, 0, zl - .12), .010, GIRON, 5, 8); ring(b, (cx, 0, zl - .145), .026, .006, (0, 1, 0), GIRON, 6, 14, 6)
    for x, sx in ((xa, -1), (xb, 1)): ctx.hbox(*((x - .32, x + .27) if sx < 0 else (x - .27, x + .32)), -.62, .62, -.75, 1.36); ctx.hbox(x - .32, x + .32, -.68, .68, 1.36, 1.76)
    [ctx.hbox(xa + .27, xb - .27, -.5 + i / 3., -.5 + (i + 1) / 3., -.2, (i + 1) / 6.) for i in range(3)]; q = [math.pi * i / 8 for i in range(9)]
    for a0, a1 in zip(q[:-1], q[1:]): ctx.hulls.append([(cx + rr * math.cos(a), y, zc + rr * .92 * math.sin(a)) for a in (a0, a1) for rr in (R + .02, R - .22) for y in (-.04, .04)])
    return done(ctx, module=(4., 0, .5), pivot="ground level in front, left grid point of the opening", connections=[edge("side_start", (0, 0, 0)), edge("side_end", (4., 0, 0)), ("lower_path", (2, -.5, 0), (0, -1, 0)), ("upper_path", (2, .5, .5), (0, 1, 0)), ("lamp", (2, 0, round(zl - .17, 3)), (0, 0, -1))], view=dict(az=-68, ground_z=0.), close=dict(at=(.6, 0, 1.9), az=-55, pitch=4, dist=2.6), notes="Open gate where a path climbs one site step: two stone piers 1.56 m high, three steps of 16.7 cm between them and a double hoop of green iron with rings, with a ring for a lantern in the middle. Clear way 2.82 m wide; headroom above the top step 2.4 m in the middle and at least 1.9 m over the middle 2 m. Takes two grid lengths in a run of yard wall; the piers reach the grid lines on both sides. A fence ends at the pier without an end post. The steps run from -0.50 to 0.50 m, the piers stand 0.12 m further out in front and behind.")

# ---------------------------------------------------------------- 1738 work bay on stilts
def stilt_bay(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); L_, D = 4., 3.; px, py = (.12, 2., 3.88), (.14, 2.86); g = lambda y: -1.5 + y / 3.                     # ground falls from -0.5 behind to -1.5 in front
    roofz = lambda y: 2.36 + (y - .14) * (.66 / 2.72)
    y = .003; k = 0
    for d in split_len(D - .006, .17, .23, r): T(b, .003, 3.997, y + .003, y + d - .003, -.045, r.uniform(-.0015, .001), TIMBER, s("d", k), "u", FL, r=.007, wear=.007, checks=int(r.random() < .6), fix=(.12, 1.06, 2., 2.94, 3.88), moss=.05, shade=.5); y += d; k += 1
    for x in (.12, 1.06, 2., 2.94, 3.88): T(b, x - .05, x + .05, .02, D - .02, -.205, -.0445, TIMBER, s("jo", x), "v", FL, r=.008)
    for y in py: T(b, .02, 3.98, y - .07, y + .07, -.375, -.203, TIMBER, s("bm", y), "u", FL, r=.010, checks=2)
    for x in px:
        for y in py: z = g(y); P(b, x, y, z - .04, -.373, .16, s("lp", x, y), r=.015, checks=3, moss=.12, wet=.05); pad(b, x, y, z + .02, .40, .42, s("ps", x, y)); P(b, x, y, -.02, roofz(y) - .10, .13, s("up", x, y), checks=2)
        if x != 2.: B_(b, (x, .24, g(.2) + .16), (x, 2.70, -.44), .055, .13, s("xb", x), checks=2)
        f = sf(x); brace(b, f, (.21, 1.78), (.78, roofz(.78) - .11), -.03, 0., s("k0", x), .065, .075); brace(b, f, (2.79, 2.20), (2.20, roofz(2.2) - .11), .03, 0., s("k1", x), .065, .075)
        B_(b, (x, -.42, roofz(-.42) - .055), (x, 3.32, roofz(3.32) - .055), .075, .115, s("rf", x), checks=2)
    for x in (1.06, 2.94): B_(b, (x, -.42, roofz(-.42) - .055), (x, 3.32, roofz(3.32) - .055), .065, .10, s("rg", x), checks=1)
    for y in py: T(b, .03, 3.97, roofz(y) - .235, roofz(y) - .10, -y - .055, -y + .055, TIMBER, s("wp", y), "u", r=.008, checks=2)
    a = math.atan2(.66, 2.72); fr = (np.array([-.22, -.46, roofz(-.46) + .003]), np.stack([(1., 0, 0), (0, math.cos(a), math.sin(a)), (0, -math.sin(a), math.cos(a))], 1)); LL = 3.82 / math.cos(a)
    xs = np.linspace(0, 4.44, 21)                            # board-and-cover roof running down the slope
    for k in range(20): T(b, xs[k] + .004, xs[k + 1] - .004, 0, LL, .0, .022, TIMBER, s("rb", k), "v", fr, r=.004, wear=.003, checks=int(k % 3 == 0), moss=.2, wet=.05)
    for k in range(21): T(b, max(xs[k] - .05, 0), min(xs[k] + .05, 4.44), .006, LL - .006, .0215, .042, TIMBER, s("rc", k), "v", fr, r=.004, wear=.003, checks=0, moss=.25, wet=.05)
    T(b, -.01, 4.45, LL - .02, LL + .03, .040, .075, TIMBER, s("rt"), "u", fr, r=.006, checks=1)
    rail_run(b, yf(.05), .20, 3.80, 0., (1.06, 2.94), s("rl"), bars=(.30, .60)); [rail_run(b, sf(x), .22, 2.10, 0., (1.15,), s("rs", x), bars=(.30, .60)) for x in (.12,)]                                                        # guard in front and on the left; the right end is the way in
    T(b, .30, 2.80, .800, .858, -.66, -.17, TIMBER, s("bt"), "u", r=.010, wear=.009, checks=3, shade=.4); T(b, .30, 2.80, .800, .856, -.90, -.664, TIMBER, s("bu"), "u", r=.010, wear=.008, checks=2, shade=.5)                                                                # bench along the view, light from the open front
    for x in (.46, 1.55, 2.64): [P(b, x, y, .0, .801, .085, s("bl", x, y), checks=0) for y in (.26, .80)]; T(b, .28, .78, .690, .800, x - .03, x + .03, TIMBER, s("bb", x), "u", (np.zeros(3), sf(0)[1]), r=.006)
    boards(b, FL, .40, 2.70, .30, .78, .235, .258, "u", s("sh"), .14, .18, grime=.6); [T(b, .28, .78, .165, .236, x - .025, x + .025, TIMBER, s("bs", x), "u", (np.zeros(3), sf(0)[1]), r=.005, checks=0) for x in (.46, 1.55, 2.64)]
    for k, x in enumerate((3.05, 3.42)): lathe(b, [(0, .432), (.150, .432), (.160, .446), (.156, .474), (.140, .480), (0, .480)], (x, 1.55 + .3 * k, 0), UP, 22, TIMBER, s("so", k)); [rod(b, (x + .16 * math.cos(q + k), 1.55 + .3 * k + .16 * math.sin(q + k), .0), (x + .075 * math.cos(q + k), 1.55 + .3 * k + .075 * math.sin(q + k), .436), .016, TIMBER, s("sl", k, q), 9, along=True) for q in (0, 2.09, 4.19)]
    fB = yf(2.80); boards(b, fB, .20, 1.92, .92, 1.98, -.018, .0, "u", s("bk"), .15, .21, grime=.5); T(b, .20, 1.92, 1.55, 1.625, -.0008, .022, TIMBER, s("pr"), "u", fB, r=.005); [rod(b, P3(fB, x, 1.588, .015), P3(fB, x, 1.606, .095), .0085, TIMBER, s("pe", x), 8) for x in np.linspace(.32, 1.80, 7)]
    ctx.hbox(0, 4, 0, 3, -.375, 0); [ctx.hbox(x - .08, x + .08, y - .08, y + .08, g(y) - .3, -.375) for x in px for y in py]; [ctx.hbox(x - .065, x + .065, y - .065, y + .065, 0, 2.3) for x in px for y in py]; ctx.hbox(.1, 3.9, 0, .10, 0, 1.05); ctx.hbox(.07, .17, .2, 2.12, 0, 1.05); ctx.hbox(.3, 2.8, .17, .9, .69, .86); ctx.hbox(.2, 1.92, 2.78, 2.93, .9, 2.0); ctx.hull(fr, 0, 4.44, 0, LL, -.115, .045)
    return done(ctx, module=(4., 3., 0), pivot="front left corner of the plan, walking surface", connections=[("start", (0, 1.5, 0), (-1, 0, 0)), ("end", (4., 1.5, 0), (1, 0, 0)), ("back", (3., 3., 0), (0, 1, 0)), ("bench", (1.55, .5, .86), (0, 0, 1)), ("lamp", (2., .14, 2.0), (0, 0, -1))], view=dict(az=-55, ground_z=-1.5), close=dict(at=(1.4, .5, .75), az=-50, pitch=14, dist=3.0), notes="Roofed work deck of 4 x 3 m for a slope that falls by 1.00 m towards the front: six legs on stones, the front ones 1.5 m high, a boarded lean roof that rises to the back, bench 2.50 m long at the railing, two stools, peg rail. The way in is on the right side and at the back right. Free height 2.1 m at the front plate, 2.7 m behind. For a different fall sink the leg stones deeper.")

# ---------------------------------------------------------------- 1739 store on two levels
def two_tier_store(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); yf_ = -1.40; zG = -1.5; th = math.atan2(.50, 1.5); v_, w_ = np.array([0, math.cos(th), math.sin(th)]), np.array([0, -math.sin(th), math.cos(th)]); f = (np.array([0, 0, 2.55]), np.stack([(1., 0, 0), v_, w_], 1)); zr = lambda y: 2.55 + y / 3.
    for x in (.055, 1.945):
        P(b, x, yf_, zG + .02, zr(yf_) - .10, .11, s("p", x), checks=3, moss=.08, step=.35); hew(b, (.108, .32, .40), (x, yf_, zG - .18), I3, LIME, s("ps", x), r=.014, amp=.004, chips=.012, moss=.25, wet=.15)
        T(b, x - .035, x + .035, zG + .05, zr(0) - .06, .0, .055, TIMBER, s("wp", x), "v", r=.007, checks=1); B_(b, (x, .0, zr(0) - .045), (x, -1.72, zr(-1.72) - .045), .075, .09, s("ra", x))
        for z in (-1.02, -.095): B_(b, (x, -.05, z), (x, yf_ - .052, z), .060, .10, s("br", x, z), checks=1)
        B_(b, (x, -.10, zG + .16), (x, yf_ + .06, -.20), .035, .09, s("dg", x), checks=1)
    B_(b, (1., .0, zr(0) - .045), (1., -1.72, zr(-1.72) - .045), .07, .09, s("rm")); T(b, .0008, 1.9992, zr(yf_) - .215, zr(yf_) - .098, -yf_ - .05, -yf_ + .05, TIMBER, s("fp"), "u", r=.008, checks=2)
    for y0, y1, z, t in ((-1.44, -.02, -1.0, "lo"), (-1.345, -.01, .0, "up")): boards(b, FL, .0025, 1.9975, y0, y1, z - .028, z, "u", s("fl", t), .15, .20, grime=.55, moss=.06)        # rack floor below, cupboard floor at house level
    for x in (.70, 1.32): B_(b, (x, -.02, -.075), (x, -1.34, -.075), .06, .09, s("fj", x)); B_(b, (x, -.02, -1.075), (x, -1.43, -1.075), .06, .09, s("fk", x))
    T(b, .0008, 1.9992, -.15, -.03, -yf_ - .048, -yf_ + .040, TIMBER, s("fe"), "u", r=.008, checks=2)
    n = 0                                                     # split logs, a third of the rack left empty
    for row in range(5):
        x = .14 + .055 * (row % 2)
        while x < 1.32 - .13 * row: q = r.uniform(.055, .070); z = -.935 + row * .118; pts = [(0, -.8), (.9, -.45), (.95, .35), (.1, .95), (-.85, .5), (-.95, -.35)]; prism(b, ccw([(p[0] * q, p[1] * q * .92) for p in pts]), (np.array([x, -.10 - r.uniform(0, .05), z]), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1) @ rz_(r.uniform(-.4, .4))), r.uniform(1.10, 1.22), BARK if n % 3 == 0 else TIMBER, s("lg", n), grime=.5); b.U[-1] = b.U[-1][..., ::-1]; x += .128; n += 1
    fc = yf(yf_ + .052)
    for x0, x1 in ((.108, .150), (1.850, 1.892)): T(b, x0, x1, .0, zr(yf_) - .21, -.030, .012, TIMBER, s("jb", x0), "v", fc, r=.004, checks=0)
    for x, F_ in ((.030, sf2(.020)), (1.970, sf(1.980))): pts = [(.05, -.03), (1.35, -.03), (1.35, zr(-1.35) - .10), (.05, zr(-.05) - .10)]; pts = [(-u if F_[1][1, 0] > 0 else u, z) for u, z in pts]; strip_boards(b, F_, ccw(pts), s("sb", x), .15, .21, .0, .020, grime=.5)      # cheeks of the cupboard
    for k in range(3): boards(b, FL, .055, 1.945, -.62, -.03, .52 + .46 * k, .545 + .46 * k, "u", s("s", k), .14, .20, grime=.55); [B_(b, (x, -.04, .495 + .46 * k), (x, -.61, .495 + .46 * k), .035, .05, s("sc", x, k), checks=0) for x in (.055, 1.945)]
    xs = np.linspace(0, 2., 12)
    for k in range(11): T(b, xs[k] + (.0008 if k == 0 else .003), xs[k + 1] - (.0008 if k == 10 else .003), -1.88, -.004, .0, .022, TIMBER, s("rb", k), "v", f, r=.004, checks=int(k % 3 == 0), moss=.15)
    shakes(b, f, 0, 2., -1.92, -.0, s("rs"), w=.024, step=.0, ends=(False, False), ex=.192, moss=.3); drape(b, (np.zeros(3), FR[1]), .001, 1.999, 2.60, 2.74, .003, LEAD, 9, nu=9, nv=2, amp=.0015); drape(b, f, .001, 1.999, -.17, -.002, .068, LEAD, 8, nu=9, nv=3, amp=.002)
    ctx.hbox(0, 2, -1.44, 0, -1.03, -.95); ctx.hbox(.1, 1.3, -1.35, -.1, -.95, -.40); ctx.hbox(0, 2, -1.42, 0, -.15, 0); [ctx.hbox(a, c, -1.35, 0, 0, 2.05) for a, c in ((0, .05), (1.95, 2.))]; [ctx.hbox(x - .055, x + .055, yf_ - .055, yf_ + .055, zG - .3, 2.0) for x in (.055, 1.945)]; ctx.hbox(.05, 1.95, -.62, 0, .5, 1.47); ctx.hull(f, 0, 2, -1.92, 0, -.09, .06)
    return done(ctx, module=(2., 0, 0), pivot="wall face at the grid point, level of the house floor", connections=[("wall", (1, 0, 0), (0, 1, 0)), ("side_start", (0, -.75, 0), (-1, 0, 0)), ("side_end", (2, -.75, 0), (1, 0, 0)), ("leaf", (.152, yf_ + .052 - .012, .02), (0, 0, 1)), edge("ground", (1, -.75, -1.5))], view=dict(az=-52, ground_z=-1.5), close=dict(at=(.6, -1.2, .1), az=-58, pitch=8, dist=2.9), notes="Store against the wall of a raised house: a dry cupboard at floor level with three shelves, below it a rack for split logs, 0.95 m high, on the ground 1.50 m lower. Close the cupboard with two LeanToStore_TierLeaf, the second one mirrored. Same width, depth and roof line as LeanToStore_2m, but it needs the ground 1.5 m below the floor.")
def rz_(a): c, s_ = math.cos(a), math.sin(a); return np.array([(c, -s_, 0), (s_, c, 0), (0, 0, 1.)])
def tier_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; w_, H = .844, 1.79; slat_leaf(b, FR, w_, H, seed, P_SAGE, t=.034, st=.075, slat=.075, tilt=.55); [strap_hinge(b, FR, .0, z, .30, .0005, key_seed(seed, z), .010, .034, 1, 3) for z in (.24, 1.55)]; T(b, w_ - .055, w_ - .020, .84, .98, .0, .024, TIMBER, key_seed(seed, "h"), "v", r=.006, checks=0)
    ctx.hbox(0, w_, 0, .034, 0, H); return done(ctx, module=None, pivot="hinge line on the left, lower edge; the leaf runs along +X when closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.02), close=dict(at=(.6, 0, 1.0), az=-60, pitch=6, dist=1.2), notes="Louvred leaf of the upper cupboard, 0.84 x 1.79 m. Opens outwards by 0 to -150 degrees (Blender angle; positive in Unreal). Mirror it (scale X = -1) at x = 1.848 for the right leaf.")

# ---------------------------------------------------------------- 1740 lookout hung out from the slope
def cantilever_deck(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed)
    for x in (.30, 1.70):                                    # two beams run back into the anchor stones; long struts go down to a footing in the slope
        B_(b, (x, .02, -.245), (x, 2.86, -.245), .16, .22, s("bm", x), checks=4, r=.016, moss=.06); p, q = V(x, 1.98, -2.52), V(x, .30, -.36); B_(b, p, q, .15, .17, s("st", x), checks=3, r=.014, moss=.08); T(b, x - .085, x + .085, -.42, -.350, -.42, -.20, TIMBER, s("cb", x), "w", r=.008, checks=0)
        hew(b, (.46, .62, .50), (x, 2.04, -2.70), rot("x", -.35), LIME, s("ft", x), r=.035, amp=.010, chips=.02, moss=.35, wet=.15); [T(b, x - .100, x + .100, -.365, -.125, -y - .025, -y + .025, IRON, s("sp", x, y), "u", r=.003, checks=0) for y in (1.05, 2.05)]
    B_(b, (.24, 1.18, -1.60), (1.76, 1.18, -1.60), .10, .12, s("cr"), checks=2); B_(b, (.30, .70, -.95), (1.70, 1.62, -2.10), .045, .11, s("x0"), up=(0, .77, .64)); B_(b, (1.70, .76, -.90), (.30, 1.68, -2.05), .045, .11, s("x1"), up=(0, .77, .64))
    zs = [-1.10, -.80, -.49, -.36]                           # anchor block that holds the beams down
    for j, (a, c) in enumerate(((-1.15, -.80), (-.80, -.47), (-.47, -.36))): rough_course(b, yf(2.10), -.10, 2.10, a, c, -.86, -.001, s("an", j), .42, .70, moss=.25, wet=.1)
    for i, (x0, x1) in enumerate(((-.10, .215), (.385, 1.0), (1.004, 1.615), (1.785, 2.10))): bx(b, FL, x0 + .003, x1 - .003, 2.11, 2.998, -.362, -.003, LIME, s("at", i), hewn=True, r=.026, amp=.007, chips=.02, moss=.25, grime=.5)
    for x in (.30, 1.70): bx(b, FL, x - .082, x + .082, 2.12, 2.997, -.128, -.004, LIME, s("ak", x), hewn=True, r=.018, amp=.005, chips=.016, moss=.2, grime=.5); bx(b, FL, x - .08, x + .08, 2.922, 2.997, -.36, -.13, LIME, s("al", x), hewn=True, r=.01, amp=.003, chips=.01, moss=.2)
    for y in (.12, .74, 1.36, 1.96): T(b, .012, 1.988, y - .05, y + .05, -.136, -.0442, TIMBER, s("jo", y), "u", FL, r=.008)
    x = .003; k = 0
    for d in split_len(1.994, .13, .19, r): T(b, x + .004, x + d - .004, .004, 2.096, -.045, r.uniform(-.0015, .001), TIMBER, s("d", k), "v", FL, r=.007, wear=.007, checks=int(r.random() < .5), fix=(.12, .74, 1.36, 1.96), moss=.06); x += d; k += 1
    for f, u0, u1, ps in ((yf(.045), .0, 2., (.045, 1.0, 1.955)), (sf(.045), .02, 2.08, (.745, 1.36, 2.02)), (sf(1.955), .02, 2.08, (.745, 1.36, 2.02))): rail_run(b, f, u0, u1, 0., ps, s("rl", f[0][0], f[0][1]), h=1.06, bars=(), zfoot=-.20); [T(b, u0 + .06, u1 - .06, z, z + .125, -.012, .012, TIMBER, s("rb", z, f[0][0], f[0][1]), "u", f, r=.005, checks=int(z > .3)) for z in (.055, .21, .365, .52)]; T(b, u0 + .06, u1 - .06, .78, .835, -.018, .018, TIMBER, s("rm", f[0][0], f[0][1]), "u", f, r=.006)
    T(b, .11, 1.89, .425, .470, -.52, -.12, TIMBER, s("be"), "u", r=.012, wear=.010, checks=3, shade=.4)                                                                           # bench facing the hill or, kneeling, the view
    for x in (.24, 1.0, 1.76): T(b, x - .03, x + .03, .0, .426, -.46, -.18, TIMBER, s("bl", x), "v", r=.008, checks=1)
    P(b, 1.955, .045, 1.0, 2.20, .085, s("mp"), r=.010); sweep(b, [(1.955, .045, 2.06), (1.955, -.10, 2.15), (1.955, -.26, 2.16), (1.955, -.31, 2.11)], .024, .014, (1, 0, 0), IRON, s("lh"), .7); boss(b, [(0, .045), (.026, .040), (.046, .022), (.052, .0), (.052, -.004)], (1.955, .045, 2.20), UP, 12, TIMBER, s("kn"))                       # taller corner post with a lantern hook
    ctx.hbox(0, 2, 0, 2.1, -.36, 0); ctx.hbox(-.1, 2.1, 2.1, 3.0, -1.15, 0); ctx.hbox(0, 2, 0, .09, 0, 1.06); [ctx.hbox(x - .045, x + .045, .02, 2.08, 0, 1.06) for x in (.045, 1.955)]; ctx.hbox(.11, 1.89, .12, .52, 0, .47); [ctx.hulls.append([(x + d, y + e, z) for d in (-.08, .08) for y, z in ((2.0, -2.55), (.3, -.36)) for e in (-.09, .09)]) for x in (.3, 1.7)]; [ctx.hbox(x - .25, x + .25, 1.75, 2.35, -3., -2.45) for x in (.3, 1.7)]
    return done(ctx, module=(2., 2., 0), pivot="front left corner of the deck, walking surface; the hill is on +Y", connections=[("access", (1, 3., 0), (0, 1, 0)), ("floor_y1", (1, 2.1, 0), (0, 1, 0)), ("lamp", (1.955, -.31, 2.09), (0, 0, -1))], view=dict(az=-48, ground_z=-2.6), close=dict(at=(1.2, .4, .3), az=-48, pitch=14, dist=2.8), notes="Lookout that hangs out from a steep slope: deck of 2.0 x 2.1 m, level with the path behind it, on two beams held down by an anchor of stone; two struts go down to footings 2.5 m below. Railing 1.06 m on three sides, a bench, a taller corner post with a lantern hook. Needs ground that falls by about 2.5 m within 2 m, or a cliff edge.")
