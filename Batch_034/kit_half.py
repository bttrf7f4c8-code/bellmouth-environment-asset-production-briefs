"""Construction kit, half-bay pieces (ORRA-0721 to 0740): one metre wide, for closing odd lengths and for narrow lanes. Same grid lines, heights and roof pitch as ORRA-0221 to 0240, other structures."""
from kit_more import *
from kit_build_b import _post
H1 = 1.0; WC1 = wc(1.)

# ---------------------------------------------------------------- 0721 floor panel with a hatch
HX, HY = (.19, .81), (.68, 1.32)
def floor_hatch(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k)
    for y0, y1, k in ((.003, HY[0] - .001, 0), (HY[1] + .001, 1.997, 1)): floor_boards(b, .003, .997, y0, y1, 0., s("bd", k), t=.034, nails=(.07, .93), moss=.05); bx(b, FL, .0006, .9994, y0, y1, -.046, -.036, TIMBER, 3 + k, r=0, grime=1.)
    for x0, x1 in ((.003, HX[0] - .001), (HX[1] + .001, .997)): T(b, x0, x1, HY[0], HY[1], -.034, -.0005, TIMBER, s("sd", x0), "v", FL, r=.004, fix=(.75, 1.25)); bx(b, FL, .0006 if x0 < .5 else x0, x1 if x0 < .5 else .9994, HY[0], HY[1], -.046, -.036, TIMBER, 5, r=0, grime=1.)
    for x in (.070, .930): T(b, x - .045, x + .045, .102, 1.898, -.170, -.044, TIMBER, s("jo", x), "v", FL, r=.006)
    for y0, y1 in ((.042, .106), (1.894, 1.958)): T(b, .026, .974, y0, y1, -.190, -.0345, TIMBER, s("rim", y0), "u", FL, r=.007, wear=.004); [peg(b, (x, .0425 if y0 < 1 else 1.9575, -.112), (0, -1 if y0 < 1 else 1, 0), s("pg", x)) for x in (.055, .085, .915, .945)]
    for y0, y1 in ((HY[0] - .064, HY[0] + .014), (HY[1] - .014, HY[1] + .064)): T(b, .112, .888, y0, y1, -.165, -.0445, TIMBER, s("tr", y0), "u", FL, r=.006)      # trimmers: they carry the lid
    for x0, x1 in ((HX[0] - .05, HX[0] + .016), (HX[1] - .016, HX[1] + .05)): T(b, x0, x1, HY[0] + .012, HY[1] - .012, -.110, -.0445, TIMBER, s("tl", x0), "v", FL, r=.005)
    T(b, .112, .888, .36, .44, -.160, -.045, TIMBER, s("nd"), "u", FL, r=.006); T(b, .112, .888, 1.57, 1.65, -.160, -.045, TIMBER, s("ne"), "u", FL, r=.006)
    ctx.hbox(0, 1., 0, HY[0], -.19, 0); ctx.hbox(0, 1., HY[1], G2, -.19, 0); ctx.hbox(0, HX[0], HY[0], HY[1], -.19, 0); ctx.hbox(HX[1], 1., HY[0], HY[1], -.19, 0)
    return done(ctx, module=(1., G2, 3.), pivot="corner of the panel, walking surface", connections=[("edge_x0", (0, 1, 0), (-1, 0, 0)), ("edge_x1", (1, 1, 0), (1, 0, 0)), ("edge_y0", (.5, 0, 0), (0, -1, 0)), ("edge_y1", (.5, 2, 0), (0, 1, 0)), ("hatch", (.5, HY[1], 0), (0, -1, 0))], view=dict(az=-58, ground_z=-.5), close=dict(at=(.5, .9, -.03), az=-60, pitch=30, dist=1.4), notes="Floor panel 1 x 2 m with a hatch of 0.62 x 0.64 m for goods, cable or a rope ladder. Two of them take the place of one FloorPanel_2m. Same thickness and edge beams. Without the lid a player cannot fall through: the hole is narrower than the capsule.")
def hatch_lid(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); w = HX[1] - HX[0] - .008; d = HY[1] - HY[0] - .008; f = FL; xs = np.r_[-w / 2, -w / 2 + np.cumsum(split_len(w, .14, .17, np.random.default_rng(seed)))]
    for a, c in zip(xs[:-1], xs[1:]): T(b, a + .001, c - .001, -d, 0, -.034, -.0008, TIMBER, s("p", a), "v", f, r=.004, wear=.004, fix=(-.08, -d + .08))
    for y in (-.10, -d + .10): T(b, -w / 2 + .03, w / 2 - .03, y - .04, y + .04, -.062, -.0335, TIMBER, s("l", y), "u", f, r=.005)
    for x in (-w / 2 + .09, w / 2 - .09): T(b, x - .018, x + .018, -.30, -.004, -.0015, .0035, IRON, s("st", x), "v", f, r=.002, checks=0); [bolt(b, (x, y, .0034), (0, 0, 1), .007, s("b", x, y)) for y in (-.05, -.16, -.27)]
    T(b, -.045, .045, -d + .075, -d + .145, -.0022, .0022, IRON, s("pl"), "u", f, r=.002, checks=0); ring(b, (0, -d + .104, .0072), .034, .0048, (0, .12, 1), IRON, 7, 18, 7)
    ctx.hbox(-w / 2, w / 2, -d, 0, -.034, 0); return done(ctx, module=None, pivot="middle of the hinge edge, walking surface", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-60, ground_z=-.1), close=dict(at=(0, -.45, 0), az=-60, pitch=34, dist=.9), notes="Lid of the hatch, flush with the boards, with a ring that lies in a plate. Place it on hatch; it opens upwards round X by 0 to -100 degrees.")

# ---------------------------------------------------------------- 0722 small plinth
def plinth_vent(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); hz = ((.80, 1.20, 1),); plinth(b, 2., 2., s("p"), holes=(hz, (), (), hz)); basket(b, .364, 1.636, .364, 1.636, -.0015, 4, s("bw"))
    for O, U in (((0, 0, 0), (1., 0, 0)), ((0, 2., 0), (0, -1., 0))):
        U = np.array(U); f = (np.array(O, float), np.stack([U, (0, 0, 1.), np.cross(U, (0, 0, 1.))], 1)); I(b, .806, 1.194, -.556, -.530, -.075, -.045, s("g0", O[1]), f=f); I(b, .806, 1.194, -.395, -.369, -.075, -.045, s("g1", O[1]), f=f); [rod(b, P3(f, x, -.545, -.060), P3(f, x, -.38, -.060), .008, GIRON, s("r", x, O[1]), 8) for x in np.linspace(.845, 1.155, 6)]
        [bx(b, f, a, c, -.557, -.368, -.255, -.02, LIME, s("rv", a, O[1]), hewn=True, r=.012, amp=.004, chips=.010, wet=.15, grime=.6) for a, c in ((.782, .8045), (1.1955, 1.218))]
    ctx.hbox(0, 2., 0, 2., -1., 0); return done(ctx, module=(G2, G2, 3.), pivot="corner of the tile, walking surface", connections=[("edge_x0", (0, 1, 0), (-1, 0, 0)), ("edge_x1", (2, 1, 0), (1, 0, 0)), ("edge_y0", (1, 0, 0), (0, -1, 0)), ("edge_y1", (1, 2, 0), (0, 1, 0))], view=dict(az=-128, ground_z=-.7), close=dict(at=(.75, .1, -.35), az=-64, pitch=16, dist=1.7), notes="Plinth of one grid square, 1.00 m deep, for porches, stair feet and single posts. Kerb of limestone, brick in basket weave inside, two iron air grilles (front and left side). Same kerb and courses as FoundationTile_4m.")

# ---------------------------------------------------------------- 0723 barrow ramp
def barrow_ramp(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); RL, RH = 2., .5; th = math.atan2(RH, RL); LN = math.hypot(RL, RH); c_, s_ = math.cos(th), math.sin(th); f = (np.array([0, -RL, -RH]), np.stack([(1., 0, 0), (0, c_, s_), (0, -s_, c_)], 1)); NL = []
    for k, (a, c) in enumerate(((.105, .368), (.374, .628), (.634, .895))): T(b, a, c, .012, LN - .004, -.046, r_ := -.0005 * k, TIMBER, s("p", k), "v", f, r=.007, wear=.007, checks=3, fix=(.20, 1.0, 1.85), moss=.08, wet=.05)      # three heavy planks along the run
    for v in np.arange(.30, LN - .1, .29): T(b, .125, .875, v - .016, v + .016, -.002, .016, TIMBER, s("cl", round(v, 3)), "u", f, r=.006, wear=.006, checks=0, shade=.7)
    for v in (.20, 1.02, 1.86): T(b, .06, .94, v - .05, v + .05, -.130, -.0455, TIMBER, s("tr", v), "u", f, r=.007)                                                                          # cross bearers
    z = lambda y: -RH + (y + RL) * RH / RL
    for x in (.14, .86):
        for y in (-.97, -.18): _post(b, x - .045, x + .045, y - .045, y + .045, -RH - .03, z(y) - .125, s("po", x, y))
        ts(b, (x, -.97, -RH + .06), (x, -.18, z(-.18) - .20), .030, .080, TIMBER, s("br", x), checks=0, r=.005)
    hew(b, (.94, .30, .16), (.5, -RL + .08, -RH - .055), I3, LIME, s("ft"), r=.022, amp=.006, chips=.016, moss=.25, wet=.15)                                                                 # threshold stone at the foot
    x = .050; tube(b, [(x, -1.86, z(-1.86) - .10), (x, -1.86, z(-1.86) + .86), (x, -1.80, z(-1.80) + .94), (x, -.18, z(-.18) + .94), (x, -.10, z(-.10) + .90), (x, -.10, z(-.10) - .10)], .017, GIRON, 10, s("hr")); tube(b, [(x, -1.86, z(-1.86) + .48), (x, -.10, z(-.10) + .48)], .012, GIRON, 8, s("mr")); [T(b, x - .012, x + .055, z(y) - .11, z(y) - .07, -y - .03, -y + .03, GIRON, s("fl", y), r=.003, checks=0) for y in (-1.86, -.10)]
    ctx.hulls.append([(x_, y, q) for x_ in (.06, .94) for y, q in ((-RL, -RH), (-RL, -RH - .05), (0, -RH - .05), (0, 0))]); ctx.hulls.append([(q, y, z(y) + h) for q in (.03, .07) for y in (-1.88, -.08) for h in (0, .95)])
    return done(ctx, module=(1., RL, RH), pivot="left end of the upper edge, level with the floor it leads to", connections=[("floor", (.5, 0, 0), (0, 1, 0)), ("ground", (.5, -RL, -RH), (0, -1, 0))], view=dict(az=-52, ground_z=-RH), close=dict(at=(.35, -.7, -.02), az=-52, pitch=18, dist=1.9), notes="Ramp for one person with a barrow: three planks along the run on bearers and four posts, 0.79 m clear, a green pipe rail on the left (mirror it for the right). Height 0.50 m over 2.00 m like FoundationRamp_2m.")

# ---------------------------------------------------------------- 0724 half wall with lattice
def half_lattice(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); H = 1.495
    for x0, x1 in ((.0008, .075), (.925, .9992)): T(b, x0, x1, .100, 1.442, -TW + .004, -.004, TIMBER, s("st", x0), "v", r=.008, wear=.005)
    T(b, .0006, .9994, -.004, .102, -TW + .004, -.003, TIMBER, s("si"), "u", r=.008, wear=.005, grime=.7, moss=.08); T(b, .072, .928, .44, .53, -TW + .012, -.010, TIMBER, s("mr"), "u", r=.006)
    boards(b, FR, .076, .924, .102, .440, -.095, -.071, "v", s("lb"), .12, .16, grime=.5); lattice(b, FR, .075, .925, .530, 1.440, -.078, s("lt")); [T(b, *q, w0, w1, TIMBER, s("bd", i, w0), g, r=.003, checks=0) for i, (q, g) in enumerate((((.075, .100, .53, 1.44), "v"), ((.900, .925, .53, 1.44), "v"), ((.10, .90, .53, .555), "u"), ((.10, .90, 1.415, 1.44), "u"))) for w0, w1 in ((-.067, -.040), (-.120, -.098))]
    T(b, .0008, .9992, 1.4405, H, -.182, .026, TIMBER, s("cap"), "u", r=.013, wear=.007, checks=1, fix=(.15, .85)); [peg(b, (x, .078, H - .001), (0, 0, 1), s("cp", x), .014) for x in (.15, .85)]
    ctx.hbox(0, 1., 0, TW, 0, 1.5); return done(ctx, module=(1., 0, 1.5), tiles=("x",), pivot=WPIV, connections=WC1[:3] + [("head", (0, 0, 1.5), (0, 0, 1))], view=dict(az=-60), close=dict(at=(.35, 0, 1.05), az=-60, pitch=14, dist=1.3), notes="Half storey, 1.00 m long: boards below, crossed laths above. Lets light and wind through, carries climbers. Same broad rail as HalfWall_2m, so both run in one line.")

# ---------------------------------------------------------------- 0725 full wall with diagonal boards
def wall_diag(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); frame2(b, 1., WH, s("f"), mids=(), knees=False); brace(b, FR, (.075, .13), (.925, 2.84), .03, -.100, s("br"), .085, .080, 12)
    prism(b, [(.02, .02), (.98, .02), (.98, WH - .03), (.02, WH - .03)], mv(FR, w=-.0345), .006, TIMBER, 4, math.pi / 2, grime=1.)
    for v0, v1, a in ((.115, 1.455, math.pi / 4), (1.555, 2.880, -math.pi / 4)): diag_boards(b, FR, [(.055, v0), (.945, v0), (.945, v1), (.055, v1)], s("dg", v0), a, w=-.012)
    for v0, v1 in ((-.004, .115), (1.455, 1.555), (2.880, WH)): T(b, .0008, .9992, v0, v1, -.036, .0, TIMBER, s("rl", v0), "u", r=.006, wear=.004, moss=.06 * (v0 < 1), fix=(.12, .88))
    for x0, x1 in ((.0008, .055), (.945, .9992)):
        for v0, v1 in ((.1155, 1.4545), (1.5555, 2.8795)): T(b, x0, x1, v0, v1, -.036, -.002, TIMBER, s("sr", x0, v0), "v", r=.005, wear=.003)
    ctx.hbox(0, 1., 0, TW, 0, 3.); return done(ctx, module=(1., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC1, view=dict(az=-60), close=dict(at=(.5, 0, 1.5), az=-58, pitch=6, dist=1.6), notes="Full storey, 1.00 m long. The boards lie at 45 degrees in two fields and stiffen the wall, so the panel goes well at the end of a run and beside doors.")

# ---------------------------------------------------------------- 0726 stone wall with a lamp niche
NZ = (1.30, 1.82); NX = (.30, .70)
def stone_niche(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); zs = np.array([0, .28, .54, .80, 1.055, NZ[0], 1.56, NZ[1], 2.075, 2.33, 2.59, 2.845]); hole = lambda z0, z1: [(NX[0] - .085, NX[1] + .085)] if z0 > NZ[0] - .01 and z1 < NZ[1] + .01 else [(NX[0] - .14, NX[1] + .14)] if abs(z0 - NZ[1]) < .01 else [(NX[0] - .10, NX[1] + .10)] if abs(z1 - NZ[0]) < .01 else []
    clipped_courses(b, FR, 1., zs, -ST * .5 + .004, -.001, s("a"), hole, lo=.13, hi=.44); f2 = (np.array([1., ST, 0.]), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1)); clipped_courses(b, f2, 1., zs, -ST * .5 + .004, -.001, s("b"), lambda a, c: [])
    for v0, v1 in ((.01, NZ[0] - .02), (NZ[1] + .03, 2.83)): bx(b, FR, .02, .98, v0, v1, -ST + .05, -.05, GRIT, 3, r=0, grime=1.)
    [bx(b, FR, a, c, NZ[0] - .02, NZ[1] + .03, -ST + .05, -.05, GRIT, 4, r=0, grime=1.) for a, c in ((.02, NX[0] - .04), (NX[1] + .04, .98))]
    K = dict(hewn=True, r=.014, amp=.004, chips=.012, grime=.4); bx(b, FR, NX[0] - .098, NX[1] + .098, NZ[0] - .245, NZ[0] - .002, -.20, .035, LIME, s("sl"), moss=.2, **K); [bx(b, FR, a, c, NZ[0] + .002, NZ[1] - .002, -.20, .006, LIME, s("jb", a), **K) for a, c in ((NX[0] - .083, NX[0]), (NX[1], NX[1] + .083))]
    zb = NZ[1]; q = [(NX[0] - .138, zb + .001), (NX[1] + .138, zb + .001), (NX[1] + .138, zb + .252), (NX[0] - .138, zb + .252)]; bx(b, FR, q[0][0], q[1][0], q[0][1], q[2][1], -.20, .012, LIME, s("li"), **K); bx(b, FR, NX[0] - .03, NX[1] + .03, NZ[0] - .02, NZ[1] + .02, -.232, -.196, LIME, s("bk"), **K)
    tube(b, [(.5, .10, zb + .004), (.5, .10, zb - .035), (.512, .10, zb - .060), (.50, .10, zb - .078), (.487, .10, zb - .062)], .0055, IRON, 8, s("hk"))
    for y0, y1 in ((.012, .130), (.170, .288)): T(b, .0008, .9992, 2.846, WH, -y1, -y0, TIMBER, s("wp", y0), "u", r=.010, wear=.005, checks=1)
    bx(b, FR, .02, .98, 2.82, 2.960, -.20, -.10, GRIT, 5, r=0, grime=1.); T(b, .455, .545, 2.885, WH - .012, -.284, -.016, TIMBER, s("tie"), "w", r=.006, checks=0)
    ctx.hbox(0, 1., 0, ST, 0, NZ[0]); ctx.hbox(0, 1., 0, ST, NZ[1], 3.); ctx.hbox(0, 1., .20, ST, NZ[0], NZ[1]); [ctx.hbox(a, c, 0, .20, *NZ) for a, c in ((0, NX[0]), (NX[1], 1.))]
    return done(ctx, module=(1., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC1 + [("lamp", (.5, .10, zb - .078), (0, 0, -1)), ("shelf", (.5, .08, NZ[0]), (0, 0, 1))], view=dict(az=-60), close=dict(at=(.5, 0, 1.55), az=-62, pitch=8, dist=1.5), notes="Stone wall, 1.00 m long, with a dressed niche of 0.40 x 0.52 m and 0.20 m depth at eye height for a lamp or a small thing. Inside the wall is whole. Courses and wall plates run on into StoneWall_2m.")

# ---------------------------------------------------------------- 0727 slit window with a louvred leaf
SO = dict(type="window", x0=.28, x1=.72, z0=.90, z1=2.20)
def wall_slit(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); o = SO; frame2(b, 1., WH, s("f"), ops=[o], knees=False); prism(b, [(.02, .0), (.98, .0), (.98, .88), (.02, .88)], mv(FR, w=-.0345), .005, TIMBER, 4, 0., grime=1.); prism(b, [(.02, 2.22), (.98, 2.22), (.98, WH - .02), (.02, WH - .02)], mv(FR, w=-.0345), .005, TIMBER, 5, 0., grime=1.); [prism(b, [(a, .87), (c, .87), (c, 2.23), (a, 2.23)], mv(FR, w=-.0345), .005, TIMBER, 6, 0., grime=1.) for a, c in ((.02, o["x0"] - .002), (o["x1"] + .002, .98))]
    n = 17; e = (WH + .004) / n; zs = [-.004 + e * k for k in range(n + 1)]                                                                                     # weatherboards, cut round the opening
    for k, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
        for a, c in ([(.0008, .9992)] if z1 < o["z0"] - .05 or z0 > o["z1"] + .05 else [(.0008, o["x0"] - .05), (o["x1"] + .05, .9992)]): lap_boards(b, FR, a, c, z0, z1, s("lb", k, a), 1)
    T(b, o["x0"] - .085, o["x1"] + .085, o["z1"], o["z1"] + .14, -TW + .008, -.037, TIMBER, s("hd"), r=.006); T(b, o["x0"] - .085, o["x1"] + .085, o["z0"] - .12, o["z0"] - .001, -TW + .008, -.037, TIMBER, s("sl"), r=.006); [T(b, x0, x1, .118, o["z0"] - .118, -TW + .010, -.042, TIMBER, s("cr", x0), "v", r=.006) for x0, x1 in ((.455, .545),)]
    for x0, x1 in ((o["x0"] - .058, o["x0"]), (o["x1"], o["x1"] + .058)): T(b, x0, x1, o["z0"] - .02, o["z1"] + .002, -.040, .016, TIMBER, s("cs", x0), "v", r=.005, wear=.003)                                 # casing
    T(b, o["x0"] - .085, o["x1"] + .085, o["z0"] - .055, o["z0"] + .001, -.10, .055, TIMBER, s("si"), "u", r=.009, wear=.006); T(b, o["x0"] - .075, o["x1"] + .075, o["z1"] + .001, o["z1"] + .080, -.036, .020, TIMBER, s("hc"), "u", r=.005)
    fd = (W(0, o["z1"] + .082, 0), np.stack([(1., 0, 0), (0, math.cos(.35), math.sin(.35)), (0, -math.sin(.35), math.cos(.35))], 1)); T(b, o["x0"] - .12, o["x1"] + .12, -.13, .006, -.002, .020, TIMBER, s("dr"), "u", fd, r=.005, wear=.004)                                   # drip board
    for z in (o["z0"] + .22, o["z1"] - .22): rod(b, W(o["x0"] - .012, z - .02, .024), W(o["x0"] - .012, z + .035, .024), .0055, IRON, 5, 7); T(b, o["x0"] - .045, o["x0"] - .010, z - .015, z + .015, .0155, .0195, IRON, s("pt", z), r=.001, checks=0)
    ctx.hbox(0, .28, 0, TW, 0, 3.); ctx.hbox(.72, 1., 0, TW, 0, 3.); ctx.hbox(.28, .72, 0, TW, 0, .9); ctx.hbox(.28, .72, 0, TW, 2.2, 3.)
    return done(ctx, module=(1., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC1 + [("window", (.5, 0, .90), (0, 1, 0)), ("hinge", (o["x0"] - .012, -.024, .902), (0, 0, 1))], view=dict(az=-60), close=dict(at=(.5, 0, 1.75), az=-58, pitch=6, dist=1.6), notes="Weatherboarded storey, 1.00 m long, with a tall slit window of 0.44 x 1.30 m, sill at 0.90 m like WindowWall_2m. Goes with the louvred leaf of this row.")
def slit_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; f = (np.zeros(3), FR[1]); w_, h_ = .446, 1.292; fl = mv(f, u=.006, w=.015); slat_leaf(b, fl, w_, h_, seed)
    for z in (.218, 1.078): T(b, -.004, .20, z - .012, z + .012, .0142, .0185, IRON, key_seed(seed, z), "u", f, r=.002, checks=0); lathe(b, [(0, -.022), (.0105, -.022), (.0105, .022), (0, .022)], (0, 0, z), (0, 0, 1), 9, IRON, key_seed(seed, "k", z)); [bolt(b, P3(f, x, z, .0184), f[1][:, 2], .005, 7) for x in (.045, .17)]
    ring_pull(b, f, w_ - .025, h_ * .5, .0150, 6, .022); ctx.hbox(0, w_, -.02, .02, 0, h_); return done(ctx, module=None, pivot="hinge line on the left, lower edge", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.9), close=dict(at=(.25, 0, .8), az=-60, pitch=6, dist=1.0), notes="Louvred leaf in the green of the concept pictures, 0.46 x 1.29 m. Place it on hinge of the wall; it opens outwards by 0 to 170 degrees.")

# ---------------------------------------------------------------- 0728 narrow doorway
def door_narrow(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); zh = 2.16
    for x0, x1 in ((.0008, .092), (.908, .9992)): T(b, x0, x1, -.004, WH - .118, -TW + .004, -.0015, TIMBER, s("po", x0), "v", r=.009, wear=.006, checks=2, grime=.55); [peg(b, W((x0 + x1) / 2, z, -.002), (0, -1, 0), s("pg", x0, z), .012) for z in (zh + .07, WH - .06 - .12)]
    T(b, .0006, .9994, WH - .12, WH, -TW + .002, -.001, TIMBER, s("pl"), "u", r=.007, wear=.004); sweep(b, [W(.088, zh + .075, -.080), W(.30, zh + .100, -.080), W(.5, zh + .108, -.080), W(.70, zh + .100, -.080), W(.912, zh + .075, -.080)], .150, .155, (0, 1, 0), TIMBER, s("hd"), .45, bevel=.06)      # lintel from a grown, bent log
    lattice(b, FR, .092, .908, zh + .165, WH - .118, -.085, s("lt"), d=.082, lw=.022, th=.008); [T(b, .092, .908, v0, v1, -.095, -.055, TIMBER, s("lf", v0), "u", r=.003, checks=0) for v0, v1 in ((zh + .160, zh + .190), (WH - .142, WH - .117))]                                          # light over the door
    for x0, x1 in ((.0918, .106), (.894, .9082)): T(b, x0, x1, .0, zh + .012, -.075, -.050, TIMBER, s("sp", x0), "v", r=.003, checks=0)                                                                                                                                  # stop
    for z in (.30, 1.78): T(b, .070, .092, z - .035, z + .035, -.012, .002, IRON, s("pp", z), "v", r=.002, checks=0); rod(b, W(.098, z - .02, .004), W(.098, z + .045, .004), .0065, IRON, 7, 8)
    ctx.hbox(0, .1, 0, TW, 0, 3.); ctx.hbox(.9, 1., 0, TW, 0, 3.); ctx.hbox(.1, .9, 0, TW, zh + .02, 3.); return done(ctx, module=(1., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC1 + [("door", (.5, 0, 0), (0, 1, 0)), ("hinge", (.098, -.004, .012), (0, 0, 1))], view=dict(az=-60), close=dict(at=(.45, 0, 2.3), az=-58, pitch=2, dist=1.5), notes="Doorway over half a grid length: clear 0.80 x 2.15 m between two posts under a bent lintel, laths above for light. One person at a time; no carts. The leaf of this row hangs on the left post.")
def door_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; f = (np.zeros(3), FR[1]); s = lambda *k: key_seed(seed, *k); a, c, H = .012, .800, 2.10; xs = np.r_[a, a + np.cumsum(split_len(c - a, .14, .20, np.random.default_rng(seed)))]
    for p, q in zip(xs[:-1], xs[1:]): T(b, p + .001, q - .001, 0, H, -.040, -.012, P_SAGE, s("p", p), "v", f, r=.004, wear=.003)
    [T(b, x - .012, x + .012, .004, H - .004, -.036, -.016, P_SAGE, s("tg", x), "v", f, r=.0015) for x in xs[1:-1]]
    for z in (.288, 1.768): strap_hinge(b, f, .0, z, .56, -.0115, s("h", z), .011, .040, 1, 4); T(b, a + .02, c - .02, z - .06, z + .06, -.062, -.0395, P_SAGE, s("l", z), "u", f, r=.005, wear=.004)
    ts(b, P3(f, a + .08, .36, -.051), P3(f, c - .10, 1.70, -.051), .095, .022, P_SAGE, s("di"), up=f[1][:, 2], r=.004); ring_pull(b, f, c - .075, 1.02, -.012, 6, .036); fl = np.linspace(0, 2 * np.pi, 9)[:-1]; T(b, c - .105, c - .045, .84, .93, -.0125, -.0085, IRON, s("kh"), "v", f, r=.002, checks=0)
    ctx.hbox(a, c, .008, .065, 0, H); return done(ctx, module=None, pivot="hinge line on the left, lower edge", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60), close=dict(at=(.45, 0, 1.4), az=-60, pitch=6, dist=1.5), notes="Plank door 0.79 x 2.10 m on two long strap hinges. Opens outwards by 0 to 120 degrees.")

# ---------------------------------------------------------------- 0729 gable: tip and upper part
def _gable_part(seed, x0, x1, vent=False):
    """Weatherboarded part of a half gable from x0 to x1 of the slope 3 : 4, moved so that its left end is x = 0."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); L = x1 - x0; top = lambda x: .75 * (x + x0); hx = .5; n = 8 if x0 else 4; e = (top(L) if x0 else .75) / n; r = np.random.default_rng(seed); O, R = FR; a_ = math.atan2(.019, e); q = np.stack([(1., 0, 0), (0, math.cos(a_), -math.sin(a_)), (0, math.sin(a_), math.cos(a_))], 1); nrm = np.array([-SN, CS])
    for k in range(n):
        z0 = k * e - (.060 if k == 0 else 0); fk = (O + R @ np.array([0, z0, -.002]), R @ q); h = (k + 1) * e - z0 + (.022 if k < n - 1 else 0)
        p = clip_poly(np.array([(.0008, .0), (L - .0008, .0), (L - .0008, h), (.0008, h)]), nrm, nrm @ np.array([0, top(0) - z0 - .006]))
        if p is None or len(p) < 3 or poly_area(ccw(p)) < 1e-3: continue
        prism(b, ccw(p), mv(fk, w=r.uniform(-.001, .0005)), .019, TIMBER, s("lb", k), 0., grime=.5 * r.uniform(.7, 1.3), moss=.05); [nail(b, P3(fk, x, .032, -.0006), fk[1][:, 2], .006, s("n", k, x)) for x in (.06, L - .06) if top(x) - z0 > .09]
    lim = [(.02, .004), (L - .0008, .004), (L - .0008, top(L) - .012)] + ([(.02, top(.02) - .012)] if x0 else []); prism(b, ccw(lim), mv(FR, w=-.0250), .012, TIMBER, 4, math.pi / 2, grime=.8)
    T(b, .02 if x0 else .165, L - .0008, -.004, .118, -TW + .006, -.0385, TIMBER, s("sill"), "u", r=.007, grime=.7); a_r = .165 if not x0 else .0008; prism(b, ccw([(a_r, max(top(a_r) - .150 / CS, .118 if x0 else -.003)), (L - .0008, top(L) - .150 / CS), (L - .0008, top(L) - .010), (a_r, top(a_r) - .010)]), mv(FR, w=-.0385), TW - .046, TIMBER, s("raf"), -math.atan2(3, 4), grime=.5)
    for a, c in ((L - .072, L - .0008),) + (((.0008, .072),) if x0 else ()): T(b, a, c, .116, top(a) - .105, -TW + .014, -.0390, TIMBER, s("st", a), "v", r=.006)
    if vent:                                               # round air hole with a turned frame and three slats
        c0 = (.56, .46); lathe(b, [(.150, -.03), (.205, -.03), (.205, .010), (.190, .024), (.165, .024), (.150, .012)], W(c0[0], c0[1], .0), (0, -1, 0), 32, TIMBER, s("rg"), grime=.45); prism(b, [(c0[0] + .156 * math.cos(t), c0[1] + .156 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 25)[:-1]], mv(FR, w=.0025), .004, GRIT, 8, grime=1.)
        for v in (-.095, -.032, .032, .095): w_ = math.sqrt(max(.152 ** 2 - v * v, 0)); tim(b, (2 * w_, .060, .009), W(c0[0], c0[1] + v, .010), FR[1] @ np.stack([(1., 0, 0), (0, math.cos(.7), -math.sin(.7)), (0, math.sin(.7), math.cos(.7))], 1), TIMBER, s("sl", v), r=.002, checks=0)
    P = [(.02, 0), (L, 0), (L, top(L)), (.02, max(top(.02), .02))]; ctx.hulls.append([(x, y, z) for y in (-.02, TW) for x, z in P]); return ctx
def gable_tip(seed): ctx = _gable_part(seed, 0., 1.); return done(ctx, module=(1., 0, .75), pivot="outer wall face, lower left corner, on the wall head", connections=[("eave", (0, 0, 0), (-1, 0, 0)), ("upper", (1, 0, 0), (1, 0, 0)), ("foot", (.5, 0, 0), (0, 0, -1))], view=dict(az=-60, ground_z=-1.), close=dict(at=(.72, 0, .32), az=-60, pitch=6, dist=1.1), notes="The low outer metre of a gable, 1.00 m long and 0.75 m high, slope 3 : 4. Two of them, one mirrored, close a roof over a house 2 m deep. With GableUpper_1m behind it, it makes the half gable of GablePanel_2m in weatherboards.")
def gable_upper(seed): ctx = _gable_part(seed, 1., 2., True); return done(ctx, module=(1., 0, 1.5), pivot="outer wall face, lower left corner, on the wall head", connections=[("tip", (0, 0, 0), (-1, 0, 0)), ("ridge", (1, 0, 1.5), (1, 0, 0)), ("foot", (.5, 0, 0), (0, 0, -1))], view=dict(az=-60, ground_z=-1.), close=dict(at=(.56, 0, .5), az=-60, pitch=6, dist=1.4), notes="The upper metre of a half gable: 0.75 m high on the left, 1.50 m at the ridge, with a round air hole behind slats. Place it at x = 1.00 of the tip.")

# ---------------------------------------------------------------- 0730 small angled corner
DH = math.sqrt(2.); _q = math.sqrt(.5); FE = (np.array([0, 1., 0.]), np.stack([(_q, -_q, 0), (0, 0, 1.), (-_q, -_q, 0)], 1))
def angled_small(seed):
    """Chamfered corner: dressed stone up to 0.9 m, one timber field with a small lamp bracket above."""
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); zs = np.array([0, .24, .47, .69, .90]); L = DH
    bx(b, FE, .10, L - .10, .01, .88, -TW - .02, -.03, GRIT, 3, r=0, grime=1.)
    for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
        x = .03 + .0; ln = split_len(L - .06, .34, .62, r)
        for i, l_ in enumerate(ln): bx(b, FE, x + .003, x + l_ - .003, z0 + .002, z1 - .003, -TW - .035, .020 - r.uniform(0, .006), LIME, s("q", j, i), hewn=True, r=.016, amp=.005, chips=.014, moss=.14 * (j < 2), wet=.12 * (j < 1), grime=.45); x += l_
    bx(b, FE, .02, L - .02, .900, .965, -TW - .02, .055, LIME, s("ws"), hewn=True, r=.014, amp=.003, chips=.012, moss=.2, grime=.4)                                                                          # weathered sill stone
    T(b, .02, L - .02, .966, 1.085, -TW + .004, -.030, TIMBER, s("si"), "u", FE, r=.008); T(b, .02, L - .02, WH - .15, WH, -TW + .002, -.030, TIMBER, s("pl"), "u", FE, r=.008)
    for x0, x1 in ((L / 2 - .05, L / 2 + .05),): T(b, x0, x1, 1.083, WH - .148, -TW + .006, -.040, TIMBER, s("st", x0), "v", FE, r=.007)
    for sg in (-1, 1): brace(b, FE, (L / 2 + sg * .055, 1.55), (L / 2 + sg * .56, WH - .15), .03 * sg, -.10, s("br", sg), .070, .075)
    boards(b, FE, .045, L - .045, .968, WH, -.030, -.008, "v", s("bd"), .13, .18, grime=.5); prism(b, [(.03, .97), (L - .03, .97), (L - .03, WH - .01), (.03, WH - .01)], mv(FE, w=-.0295), .006, TIMBER, 5, grime=.9)
    for c, th in (((1.0325, .0785), math.radians(67.5)), ((.0785, 1.0325), math.radians(22.5))): q = np.array([math.cos(th), math.sin(th), 0]); tim(b, (WH + .004, .205, .215), (*c, WH / 2 - .002), np.stack([(0, 0, 1.), np.cross(q, (0, 0, 1.)), q], 1), TIMBER, s("po", th), r=.012, wear=.007, checks=3, step=.35, grime=.5)
    O, R = FE; u = L / 2; T(b, u - .035, u + .035, 1.93, 2.34, -.0085, .020, GIRON, s("pb"), "v", FE, r=.004, checks=0); [bolt(b, P3(FE, u, z, .0195), R[:, 2], .010, 6, GIRON) for z in (1.97, 2.30)]; tube(b, [P3(FE, u, z, w) for z, w in ((2.27, .015), (2.275, .16), (2.255, .28), (2.215, .335), (2.175, .325), (2.165, .295))], .011, GIRON, 9, s("arm")); tube(b, [P3(FE, u, z, w) for z, w in ((1.99, .015), (2.06, .055), (2.17, .13), (2.265, .20))], .009, GIRON, 8, s("arm2"))
    ctx.hull(FE, 0, L, 0, 3., -TW, .02); return done(ctx, module=(1., 1., 3.), pivot="grid point of the outer corner that is cut off, floor level", connections=[("side_x", (1., 0, 0), (1, 0, 0)), ("side_y", (0, 1., 0), (0, 1, 0)), ("foot", (.5, .5, 0), (0, 0, -1)), ("head", (.5, .5, 3.), (0, 0, 1)), ("lamp", tuple(P3(FE, u, 2.165, .295)), (0, 0, -1))], view=dict(az=-120), close=dict(at=(.35, .35, 1.6), az=-128, pitch=4, dist=2.4), notes="Corner of a house cut off by one metre, 1.41 m wide, so that carts get round it: stone up to 0.96 m, timber above, an iron arm for a lamp. The walls along x start at x = 1, those along y at y = 1.")
def angled_small_floor(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); c0 = 1.006; P_ = [(.994, c0 - .994 + .001), (.994, .994), (c0 - .994 + .001, .994)]; strip_boards(b, FL, P_, s("b"), .13, .19, -.034, .0, grime=.45, moss=.05); prism(b, ccw([(.975, .06), (.975, .975), (.06, .975)]), (np.array([0, 0, -.036]), FL[1]), .010, GRIT, 4, grime=1.)
    T(b, .894, .958, .125, .958, -.190, -.0345, TIMBER, s("r0"), "v", FL, r=.007); T(b, .125, .898, .894, .958, -.190, -.0345, TIMBER, s("r1"), "u", FL, r=.007); n = np.array([_q, _q]) * .053; ts(b, (.045 + n[0], .960 + n[1], -.112), (.960 + n[0], .045 + n[1], -.112), .064, .155, TIMBER, s("r2"), r=.007)
    ctx.hulls.append([(x, y, z) for x, y in ((1., 0), (1., 1.), (0, 1.)) for z in (-.19, 0)]); return done(ctx, module=(1., 1., 3.), pivot="grid point of the cut-off corner, walking surface", connections=[("edge_x1", (1, .5, 0), (1, 0, 0)), ("edge_y1", (.5, 1, 0), (0, 1, 0))], view=dict(az=-100, ground_z=-.5), close=dict(at=(.6, .55, 0), az=-100, pitch=24, dist=1.2), notes="Triangular floor of 1 m behind the small angled corner.")

# ---------------------------------------------------------------- 0731 eave and roof panel
def eave_1m(seed):
    """Boxed eave: closed underneath, on one sawn bracket."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); vE = -.625; tails = [.25 + .084 - .05, .75 + .034]; roof_deck(b, RF, .0008, .9992, vE + .024, .000, s("d"), tails, rv=(vE + .022, .36)); shakes(b, RF, 0, 1., vE, 0, s("sh"))
    fE = (RF[0] + RF[1][:, 1] * vE, np.stack([RF[1][:, 0], RF[1][:, 2], -RF[1][:, 1]], 1)); T(b, .0008, .9992, -.014, .1420, -.024, .0, TIMBER, s("fa"), "u", fE, r=.005, wear=.004, checks=1); [T(b, a, a + .070, -.075, -.0145, -.022, .0, TIMBER, s("dt", a), "v", fE, r=.004, checks=0) for a in np.arange(.02, .95, .125)]      # eave board with a row of teeth
    strip = [(-.480, -.3755), (-.004, -.3755), (-.004, -.350), (-.480, -.350)]; T(b, .0008, .9992, .004, .478, -.0, .020, TIMBER, s("so"), "u", (np.array([0, 0, -.372]), np.stack([(1., 0, 0), (0, -1., 0), (0, 0, -1.)], 1)), r=.004, checks=2)
    x = .5; T(b, x - .055, x + .055, -.93, -.395, .0, .055, TIMBER, s("wp"), "v", r=.008, wear=.005); [bolt(b, W(x, z, .0545), (0, -1, 0), .012, s("b", z)) for z in (-.86, -.46)]; pr = [(.05, -.88), (.10, -.86), (.17, -.74), (.21, -.62), (.32, -.55), (.42, -.50), (.44, -.394), (.05, -.394)]
    fx = (np.array([x - .035, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)); [prism(b, ccw(q), fx if poly_area(np.array(q)) else fx, .070, TIMBER, s("bk"), math.pi / 2, grime=.5) for q in ([(.05, -.88), (.10, -.86), (.17, -.74), (.17, -.394), (.05, -.394)], [(.17, -.74), (.21, -.62), (.32, -.55), (.32, -.394), (.17, -.394)], [(.32, -.55), (.42, -.50), (.44, -.394), (.32, -.394)])]
    ctx.hull(RF, 0, 1., vE, 0, 0, .17); return done(ctx, module=(1., 0, 0), pivot="outer edge of the wall head, left end", connections=[("roof", (.5, 0, 0), (0, .8, .6)), ("side_start", (0, -.25, -.1875), (-1, 0, 0)), ("side_end", (1, -.25, -.1875), (1, 0, 0))], view=dict(az=-60, ground_z=-1.5), close=dict(at=(.5, -.3, -.4), az=-55, pitch=-4, dist=1.4), notes="Eave of 0.50 m over one metre of wall: boxed in underneath, toothed eave board, one sawn bracket that reaches 0.93 m down the wall. The shakes run on into RoofPanel_1m, RoofPanel_2m and EaveExtension_2m.")
def roof_1m(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); roof_deck(b, RF, .0008, .9992, .002, 2.498, s("d"), (.25, .75)); shakes(b, RF, 0, 1., 0, 2.5, s("sh")); [T(b, .0008, .9992, v, v + .10, -.085, .0010, TIMBER, s("pu", v), "u", RF, r=.008, checks=1) for v in (.62, 1.72)]
    ctx.hull(RF, 0, 1., 0, 2.5, 0, .17); return done(ctx, module=(1., G2, 1.5), pivot="outer edge of the wall head, left end", connections=[("eave", (.5, 0, 0), (0, -.8, -.6)), ("ridge", (.5, 2, 1.5), (0, .8, .6)), ("side_start", (0, 1, .75), (-1, 0, 0)), ("side_end", (1, 1, .75), (1, 0, 0))], view=dict(az=-60, ground_z=-1.5), close=dict(at=(.5, .5, .55), az=-60, pitch=28, dist=1.7), notes="Roof panel over half a grid length: 1.00 m along the eave, 2.00 m of depth, 1.50 m of rise, on two rafters and two purlins. Shakes interlock with RoofPanel_2m on both sides.")

# ---------------------------------------------------------------- 0732 ridge with a vent
def ridge_vent(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); e = .0008; x0, x1 = .14, .86; T(b, e, 1 - e, -.235, -.040, -.048, .048, TIMBER, s("rb"), "u", r=.007, checks=1)
    for f, sg in ((RF, 1), (RB, -1)):
        g = (np.zeros(3), f[1]); A_ = lambda a, c: (a, c) if sg > 0 else (-c, -a)
        for a, c in ((e, x0), (x1, 1 - e)):
            u0, u1 = A_(a, c); prism(b, ccw([(-.002, .0), (-.105, .0), (-.105, .1165), (-.002 + .087, .1165)]), (g[1] @ np.array([u1, 0, 0]), np.stack([g[1][:, 1], g[1][:, 2], g[1][:, 0]], 1)), u1 - u0, TIMBER, s("fl", sg, a), grime=.8); T(b, u0, u1, -.250, .150 if sg > 0 else .128, .1900, .2140, TIMBER, s("cb", sg, a), "u", g, r=.006, wear=.005, checks=0)
        T(b, *A_(x0, x1), -.262, -.225, .1405, .2140, TIMBER, s("kb", sg), "u", g, r=.005, checks=0)                                                                                        # kerb under the vent
    zc = .2665; t = np.linspace(0, 2 * np.pi, 11)[:-1]
    for a, c in ((e, x0 - .002), (x1 + .002, 1 - e)): loft_out(b, [np.c_[np.full(10, x), .047 * np.cos(t), zc + .028 + .040 * np.sin(t)] for x in (a, c)], TIMBER, s("ro", a), .5)
    for x in (x0 + .03, x1 - .03, .5):                     # little frames that carry the vent roof
        for sg in (-1, 1): T(b, x - .028, x + .028, -.02, .395, -.026, .026, TIMBER, s("po", x, sg), "v", (np.array([0, sg * .215, 0]), np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1)), r=.005, checks=0)
        T(b, -.24, .24, .392, .455, x - .026, x + .026, TIMBER, s("ti", x), "u", (np.zeros(3), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)), r=.005, checks=0)
    for sg in (-1, 1):
        for k in range(4): z = .115 + k * .072; c_, s_ = math.cos(.75), math.sin(.75); R = np.stack([(1., 0, 0), (0, sg * c_, -s_), (0, sg * s_, c_)], 1); R[:, 0] *= np.linalg.det(R); tim(b, (x1 - x0 - .03, .085, .011), (.5, sg * .215, z), R, TIMBER, s("sl", sg, k), r=.002, checks=0)                # slats let smoke out and keep rain out
    for x in (x0 + .004, x1 - .004): prism(b, ccw([(-.215, .0), (.215, .0), (.215, .40), (0, .565), (-.215, .40)]), (np.array([x + (.010 if x < .5 else .012), 0, 0]), FX[1]), .022, TIMBER, s("ck", x), math.pi / 2, grime=.6)
    for f, sg in ((RF, 1), (RB, -1)): fr_ = (np.array([0, 0, .612]), f[1]); u = (x0 - .06, x1 + .06) if sg > 0 else (-x1 - .06, -x0 + .06); boards(b, fr_, *u, -.375, .012 if sg > 0 else -.006, -.026, -.004, "u", s("vb", sg), .10, .14, grime=.55); shakes(b, fr_, *u, -.395, 0., s("vs", sg), w=-.002, ends=(False, False), ex=.132, moss=.3)
    T(b, x0 - .075, x1 + .075, .612, .668, -.034, .034, TIMBER, s("vr"), "u", r=.012, wear=.005, checks=1)
    ctx.hulls.append([(x, y, z) for x in (0, 1.) for y, z in ((-.24, .0), (.24, .0), (.24, .10), (-.24, .10), (0, .33))]); ctx.hulls.append([(x, y, z) for x in (x0 - .05, x1 + .05) for y, z in ((-.33, .36), (.33, .36), (0, .66), (-.22, .1), (.22, .1))])
    return done(ctx, module=(1., 0, 0), tiles=("x",), pivot="ridge line where the undersides of both roof planes meet", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0)), ("roof_front", (.5, 0, 0), (0, -.8, -.6)), ("roof_back", (.5, 0, 0), (0, .8, -.6))], view=dict(az=-55, ground_z=-1.2), close=dict(at=(.5, 0, .28), az=-42, pitch=10, dist=1.5), notes="One metre of ridge with a smoke vent: slats on both sides under a small shake roof, 0.67 m above the ridge line. For workshops, kitchens and smokehouses. Ends like RidgeJoint_2m; use it between two of those, not at a gable.")

# ---------------------------------------------------------------- 0733 steep stair
SN_, SRI = 12, .25
def stair_steep(seed):
    """Ship's stair: twelve open treads between two strings, one whole storey over one grid square."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); g = 2. / SN_; L = lambda y: y * 1.5; W0, W1 = .125, .875
    for x in (W0, W1 - .050):
        prism(b, ccw([(.0008, L(0) - .0), (.0008, .225), (1.9992 - .15, 3.0 - .0008), (1.9992, 3.0 - .0008), (1.9992, L(2.) - .225), (.150, .0)]), sf(x + .050), .050, TIMBER, s("st", x), -math.atan2(3, 2), grime=.55); [peg(b, (x + (.0505 if x > .5 else -.0005), (k + .5) * g + .02, (k + 1) * SRI - .022), (1 if x > .5 else -1, 0, 0), s("pg", x, k), .010) for k in range(SN_ - 1)]
    for k in range(SN_): z = (k + 1) * SRI; y0 = k * g - .035; y1 = min(y0 + .225, 1.9985); T(b, W0 + .045, W1 - .045, z - .040, z - (.0008 if k == SN_ - 1 else 0), -y1, -y0, TIMBER, s("tr", k), "u", r=.008, wear=.009, checks=int(k % 3 == 0), shade=.45 + .1 * (k % 2)); T(b, W0 + .05, W1 - .05, z - .002, z + .0022, -y0 - .030, -y0 - .006, GIRON, s("nb", k), "u", r=.001, checks=0) if k < SN_ - 1 else None      # iron strip on the edge
    for x, sg in ((W0 - .030, -1), (W1 + .030, 1)):        # pipe rails on both sides
        P = [(x, .02, .42), (x, .02, 1.02), (x, .06, 1.12), (x, 1.80, L(1.80) + 1.03)] + [(x, 1.94 + .03 * math.cos(q), 3.9339 + .03 * math.sin(q)) for q in np.radians((152, 121, 90, 60, 30, 0))] + [(x, 1.97, 3.03)]; tube(b, P, .0175, GIRON, 10, s("hr", x)); tube(b, [(x, .02, .56), (x, 1.97, 3.48)], .012, GIRON, 8, s("mr", x))
        for y in (.02, 1.0, 1.97): z = L(y) + (.0 if y < .1 else .02); zb = {.02: .12, 1.: 1.5, 1.97: 2.86}[y]; T(b, x - .012, x + .012, zb - .06, zb + .06, -y - .030, -y + .030, GIRON, s("fl", x, y), r=.003, checks=0); rod(b, (x, y, zb), (x, y, zb + (.40 if y < .1 else 1.06 if y < 1.5 else .30)), .0125, GIRON, s("sp", x, y), 9); rod(b, (x, y, zb), (x - sg * .05, y, zb), .008, GIRON, 7, 8)
    for y in (.45, 1.45): z = L(y) - .10; rod(b, (W0 + .002, y + .10, z), (W1 - .002, y + .10, z), .0085, IRON, 5, 7)
    ctx.hulls += [[(x, y, z) for x in (W0, W1) for y in (k * g, 2.) for z in ((k + 1) * SRI - .05 - (.10 if k < SN_ - 1 else 0), (k + 1) * SRI)] if k < 0 else [(x, y, z) for x in (W0, W1) for y in (k * g - .03, min((k + 1) * g + .03, 2.)) for z in ((k + 1) * SRI - .16, (k + 1) * SRI)] for k in range(SN_)]; [ctx.hulls.append([(q, y, L(y) + h) for q in (x - .02, x + .02) for y in (0, 2.) for h in (.1, 1.05)]) for x in (W0 - .03, W1 + .03)]
    return done(ctx, module=(1., G2, 3.), pivot="left end of the foot, lower floor", connections=[("foot", (.5, 0, 0), (0, -1, 0)), ("top", (.5, 2, 3.), (0, 1, 0))], view=dict(az=-50), close=dict(at=(.5, .5, 1.0), az=-55, pitch=14, dist=2.0), notes="Steep ship's stair: a whole storey of 3.00 m over one grid square of 2.00 m, twelve treads of 0.25 m rise, 0.75 m wide, open risers, green pipe rails on both sides. 56 degrees: treat it like a ladder (climbing code or a ladder volume); a character that only walks will probably not get up. The collision is one block for each step. For lofts, decks and back rooms; use StairModule_2m where people meet.")

# ---------------------------------------------------------------- 0734 small iron balcony
def balcony_small(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); D = .90; f = (np.array([0, -D + .045, 0.]), FR[1]); boards(b, (np.array([0, 0, 0.]), FL[1]), .055, .945, -D + .055, -.004, -.036, .0, "v", s("bd"), .10, .13, gap=.006, grime=.55)
    for x in (.030, .970): ibar(b, (x, -.002, -.085), (x, -D, -.085), (1, 0, 0), .10, .05, s("ib", x))
    ibar(b, (.0, -D + .02, -.085), (1., -D + .02, -.085), (0, 1, 0), .10, .045, s("ic")); I(b, .055, .945, -.090, -.036, D * .5 - .02, D * .5 + .02, s("id"))
    for x in (.030, .970):                                 # bracket: quarter ring with a smaller ring in its corner
        T(b, x - .030, x + .030, -.86, -.136, .0, .016, GIRON, s("wp", x), "v", r=.003, checks=0); [bolt(b, W(x, z, .0155), (0, -1, 0), .012, 6, GIRON) for z in (-.80, -.48, -.18)]
        a = np.linspace(0, np.pi / 2, 14); tube(b, np.c_[np.full(14, x), -.02 - .74 * np.sin(a), -.84 + .70 * (1 - np.cos(a))], .016, GIRON, 9, s("ar", x)); ring(b, (x, -.185, -.300), .145, .010, (1, 0, 0), GIRON, s("rg", x), 22, 8); ring(b, (x, -.425, -.215), .062, .008, (1, 0, 0), GIRON, s("rh", x), 16, 7)
    for x in (.045, .955): rod(b, (x, -D + .045, -.035), (x, -D + .045, 1.05), .016, GIRON, s("po", x), 10); lathe(b, [(0, 0), (.020, 0), (.016, .012), (.030, .034), (.030, .046), (.016, .068), (0, .074)], (x, -D + .045, 1.05), (0, 0, 1), 14, GIRON, s("kn", x))
    iron_rail(b, f, .045, .955, s("r"), h=1.05); [iron_rail(b, (np.array([x, -.002, 0.]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), .0, D - .045, s("rs", x), h=1.05) for x in (.045, .955)]
    ctx.hbox(0, 1., -D, 0, -.14, 0); ctx.hbox(0, 1., -D + .02, -D + .07, 0, 1.06); [ctx.hbox(x - .025, x + .025, -D + .07, 0, 0, 1.06) for x in (.045, .955)]; [ctx.hulls.append([(x + d, y, z) for d in (-.03, .03) for y, z in ((0, -.86), (-.05, -.86), (0, -.14), (-.78, -.14))]) for x in (.03, .97)]
    return done(ctx, module=(1., 0, 3.), pivot="wall face at the grid point, walking surface level with the floor behind", connections=[("wall", (.5, 0, 0), (0, 1, 0)), ("door", (.5, 0, 0), (0, 1, 0))], view=dict(az=-55, ground_z=-3.), close=dict(at=(.4, -.6, .3), az=-55, pitch=8, dist=2.0), notes="Balcony for one person in front of DoorwayWall_1m: 1.00 m wide, 0.90 m deep, green iron with railing on three sides and plank floor. Stands alone, does not repeat. The brackets reach 0.86 m down the wall.")

# ---------------------------------------------------------------- 0735 garden gate in the fence
def fence_gate(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); h = 2.02
    for x in (0., 1.): T(b, x - .066, x + .066, -.50, h, -.066, .066, TIMBER, s("po", x), "v", r=.012, wear=.008, checks=2, grime=.6, moss=.06); T(b, x - .085, x + .085, h - .002, h + .035, -.085, .085, TIMBER, s("cp", x), "u", r=.010, checks=0)
    a = np.linspace(np.pi, 0, 17); arc = lambda R, dz: [(.5 + R * math.cos(t), 0, 1.86 + dz + .30 * math.sin(t)) for t in a]
    for sy in (-1, 1): sweep(b, [(x, sy * .058, z + .0) for x, _, z in arc(.51, 0.)], .055, .022, (0, 1, 0), TIMBER, s("ac", sy), .5, bevel=.1)                                                                                     # bent hoops front and back
    for k, t in enumerate(np.linspace(np.pi * .93, np.pi * .07, 8)): c = np.array([.5 + .525 * math.cos(t), 0, 1.86 + .33 * math.sin(t)]); T(b, -.12, .12, -.011, .011, -.020, .020, TIMBER, s("lt", k), "u", (c, np.stack([(0, 1., 0), (math.cos(t), 0, math.sin(t)), np.cross((0, 1., 0), (math.cos(t), 0, math.sin(t)))], 1)), r=.004, checks=0)
    hew(b, (.80, .34, .16), (.5, 0, -.072), I3, LIME, s("th"), r=.022, amp=.005, chips=.014, moss=.2, wet=.1); T(b, .905, .936, .30, 1.20, -.030, -.012, TIMBER, s("sp"), "v", r=.003, checks=0)
    for z in (.32, 1.06): rod(b, (.066, -.030, z), (.090, -.030, z), .006, IRON, 5, 7); rod(b, (.088, -.030, z - .008), (.088, -.030, z + .045), .0065, IRON, 6, 8)
    [ctx.hbox(x - .066, x + .066, -.066, .066, -.4, h) for x in (0., 1.)]; ctx.hbox(0, 1., -.12, .12, 2.10, 2.22)
    return done(ctx, module=(1., 0, 0), pivot="middle of the first post, ground level", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0)), ("hinge", (.088, -.030, .312), (0, 0, 1))], view=dict(az=-60, ground_z=0.), close=dict(at=(.5, 0, 1.75), az=-60, pitch=4, dist=1.9), notes="Garden gate for a run of FenceSection: two tall posts 1.00 m apart, hoops with laths above for climbers, threshold stone, clear 0.87 x 2.1 m. Its second post takes in the first post of the next section; the first one takes in the last post of the run before.")
def fence_gate_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); f = (np.zeros(3), FR[1]); w0, w1 = .012, .812; tp = lambda u: .94 + .17 * math.sin(math.pi * (u - w0) / (w1 - w0)); n = 7; d = (w1 - w0) / n
    for k in range(n): a, c = w0 + k * d + .012, w0 + (k + 1) * d - .012; m = (a + c) / 2; prism(b, ccw([(a, -.22), (c, -.22), (c, tp(c) - .03), (m, tp(m) + .02), (a, tp(a) - .03)]), mv(f, w=r.uniform(.0, .0015)), .020, TIMBER, s("p", k), math.pi / 2, grime=.45); [nail(b, P3(f, m, z, .0012), f[1][:, 2], .006, s("n", k, z)) for z in (.012, .752)]
    for z in (.0, .74): T(b, w0, w1, z - .045 + .012, z + .045 + .012, -.052, -.0205, TIMBER, s("r", z), "u", f, r=.005, wear=.004); strap_hinge(b, f, .0, z + .012, .42, .0018, s("h", z), .011, .030, 1, 3)
    ts(b, P3(f, w0 + .05, .06, -.037), P3(f, w1 - .06, .70, -.037), .070, .026, TIMBER, s("di"), up=f[1][:, 2], r=.004); T(b, w1 - .20, w1 + .045, .600, .626, .002, .014, IRON, s("la"), "u", f, r=.002, checks=0); [T(b, x, x + .020, .588, .640, -.001, .018, IRON, s("lk", x), "v", f, r=.002, checks=0) for x in (w1 - .16, w1 - .05)]
    ctx.hbox(w0, w1, -.005, .05, -.22, 1.05); return done(ctx, module=None, pivot="hinge line on the left, at the lower hinge", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.31), close=dict(at=(.5, 0, .6), az=-60, pitch=8, dist=1.3), notes="Leaf of the garden gate: seven pickets with a round top, iron latch. Opens towards the front (-Y) by 0 to -100 degrees.")

# ---------------------------------------------------------------- 0736 wall with a stile
def yard_stile(seed):
    """Dry stone wall with four through stones as steps on both sides."""
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); H = 1.05; t = Buf(); h = np.sort(split_len(H + .30, .15, .26, r))[::-1]; zs = np.r_[0, np.cumsum(h)] - .30; two_faced(t, 1., H, PT, zs + .30, s("m"), core=.06, thr=[int(np.argmin(np.abs(zs - .5)))], moss=.20)
    bat = lambda V: np.c_[V[:, 0], PT / 2 + (V[:, 1] - PT / 2) * (1 - .16 * np.clip(V[:, 2], 0, 1.6) / 1.5) - PT / 2, V[:, 2] - .30]; t.deform(bat); b.merge(t)
    for i, (x, z) in enumerate(((.17, .28), (.40, .55), (.64, .82))): hew(b, (.31, 1.16 - .10 * i, .085), (x, 0, z - .042), I3, LIME, s("sp", i), r=.018, amp=.006, chips=.016, moss=.2, wet=.05); ctx.hbox(x - .15, x + .15, -.57 + .05 * i, .57 - .05 * i, z - .085, z)
    hew(b, (.985, PT * .98, .095), (.5, 0, H + .046), I3, LIME, s("cv"), r=.020, amp=.004, chips=.014, moss=.2)                                                                                   # one big slab to stand on
    for x, y in ((.90, PT / 2 + .03),): T(b, x - .045, x + .045, -.40, 2.02, -y - .045, -y + .045, TIMBER, s("hp"), "v", r=.012, wear=.010, checks=2, moss=.08, grime=.6); lathe(b, [(0, -.004), (.060, -.004), (.060, .012), (.045, .030), (0, .040)], (x, y, 2.02), (0, 0, 1), 12, TIMBER, s("hk"))      # post to hold on to
    ctx.hbox(0, 1., -PT / 2, PT / 2, -.3, H + .09); ctx.hbox(.85, .95, PT / 2 - .02, PT / 2 + .08, 0, 2.02)
    return done(ctx, module=(1., 0, 0), pivot="middle of the wall on the ground line, left end", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0)), ("stand", (.6, 0, H + .094), (0, 0, 1))], view=dict(az=-60, ground_z=0.), close=dict(at=(.45, -.3, .6), az=-60, pitch=16, dist=1.8), notes="One metre of yard wall that people can climb over and sheep cannot: three through stones make steps of 0.28 m on both sides, a slab at 1.14 m to stand on, a post to hold on to. The coping of PerimeterWall_2m stops at its ends, so put it between two of those.")

# ---------------------------------------------------------------- 0737 lych gate
def gate_lych(seed):
    """Roofed gate over one grid length: four posts, a ridge across the wall line, a bench on each side."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); ZP = 2.30; ys = (-.62, .62); px = (.10, 1.90); hx = .085
    for x in px:
        for j, (z0, z1) in enumerate(((-.35, -.02), (-.02, .21), (.21, .44))):
            for i, (y0, y1) in enumerate(((-.84, -.30), (-.296, .24), (.244, .84)) if j % 2 else ((-.84, -.05), (-.046, .84))): bx(b, FL, x - .16, x + .16, y0, y1, z0 + .003, z1 - .003, LIME, s("ft", x, j, i), hewn=True, r=.020, amp=.006, chips=.016, moss=.2, wet=.12 * (j < 2), grime=.45)
        T(b, x - .16, x + .16, .441, .500, -.36, .36, TIMBER, s("be", x), "w", r=.010, wear=.008, checks=2)                                                                                          # bench board
        for y in ys: T(b, x - hx, x + hx, .438, ZP - .148, -y - hx, -y + hx, TIMBER, s("po", x, y), "v", r=.014, wear=.008, checks=3, step=.35, grime=.5); brace(b, sf(x), (y - np.sign(y) * .083, 1.72), (y - np.sign(y) * .46, ZP - .145), .04 * np.sign(y), 0., s("bs", x, y), .075, .080)
        T(b, -.80, .80, ZP - .150, ZP, -.075, .075, TIMBER, s("pl", x), "u", sf(x), r=.010, wear=.005, checks=2)
    for y in ys:
        f = mv(FR, w=-y); T(b, -.12, 2.12, ZP - .002, ZP + .150, -.070, .070, TIMBER, s("tb", y), "u", f, r=.010, wear=.005, checks=2); [brace(b, f, (x + sg * .083, 1.62), (x + sg * .52, ZP + .002), -.05 * sg, 0., s("bf", x, y), .085, .085, 10) for x, sg in ((px[0], 1), (px[1], -1))]
        for sg in (-1, 1): ts(b, (1 + sg * 1.06, y, ZP + .155), (1, y, ZP + .155 + 1.06 * .75), .070, .115, TIMBER, s("rf", y, sg), r=.007, checks=1)
        T(b, .955, 1.045, ZP + .148, ZP + .76, -.045, .045, TIMBER, s("kp", y), "v", f, r=.007); [ts(b, P3(f, 1 + sg * .045, ZP + .20, 0), P3(f, 1 + sg * .545, ZP + .526, 0), .055, .06, TIMBER, s("ks", y, sg), r=.005, checks=0) for sg in (-1, 1)]
    T(b, -.96, .96, ZP + .80, ZP + .92, -.040, .040, TIMBER, s("rb"), "u", sf(1.), r=.007, checks=1)
    for sg in (-1, 1):                                     # roof: ridge along the way through
        v, w = np.array([-sg * CS, 0, SN]), np.array([sg * SN, 0, CS]); f = (np.array([1., 0, ZP + .155 + 1.06 * .75 + .064]), np.stack([np.cross(v, w), v, w], 1)); boards(b, f, -1.0, 1.0, -1.53, -.002 if sg > 0 else -.012, .0, .024, "u", s("bd", sg), .15, .20, grime=.55); shakes(b, f, -1.0, 1.0, -1.56, 0., s("sk", sg), w=.026, ends=(False, False), ex=.195, moss=.35)
        for q in (-1.02, .995): T(b, q, q + .025, -1.565, -.0008 if sg > 0 else -.026, -.075, .062, TIMBER, s("bb", sg, q), "v", f, r=.005, wear=.004)
    zr = ZP + .155 + 1.06 * .75 + .064; [T(b, -1.04, 1.04, -.125, .024 if sg > 0 else .0, .060, .082, TIMBER, s("rc", sg), "u", (np.array([1., 0, zr]), np.stack([np.cross(np.array([-sg * CS, 0, SN]), np.array([sg * SN, 0, CS])), np.array([-sg * CS, 0, SN]), np.array([sg * SN, 0, CS])], 1)), r=.005, checks=1) for sg in (-1, 1)]
    hew(b, (1.62, .42, .20), (1., 0, -.095), I3, LIME, s("th"), r=.022, amp=.005, chips=.016, moss=.15, wet=.1); tube(b, [(1., 0, ZP + .81), (1., 0, ZP + .55), (1.018, 0, ZP + .52), (1., 0, ZP + .50), (.984, 0, ZP + .52)], .007, IRON, 8, s("hk"))
    for x in px: ctx.hbox(x - .16, x + .16, -.84, .84, -.3, .5); [ctx.hbox(x - hx, x + hx, y - hx, y + hx, .4, ZP) for y in ys]
    [ctx.hulls.append([(1 + sg * a, y, z) for y in (-1., 1.) for a, z in ((0, zr), (0, zr + .1), (1.25, zr - .95), (1.25, zr - .83))]) for sg in (-1, 1)]; [ctx.hbox(-.1, 2.1, y - .07, y + .07, ZP, ZP + .15) for y in ys]
    return done(ctx, module=(G2, 0, 0), pivot="ground level, left grid point of the opening", connections=[("side_start", (0, 0, 0), (-1, 0, 0)), ("side_end", (G2, 0, 0), (1, 0, 0)), ("lamp", (1, 0, ZP + .50), (0, 0, -1)), ("bench_left", (.14, 0, .5), (0, 0, 1)), ("bench_right", (1.86, 0, .5), (0, 0, 1))], view=dict(az=-65, ground_z=0.), close=dict(at=(.6, -.5, 2.3), az=-58, pitch=2, dist=2.6), notes="Roofed gate for people on foot, one grid length wide: clear 1.48 m, 2.30 m high, 1.7 m deep, with a bench on both sides and a hook for a lamp. The ridge runs with the path, so its gable faces the street. Fits between PerimeterWall and FenceSection.")

# ---------------------------------------------------------------- 0738 stall bay
def bay_stall(seed):
    """Open workplace of one grid square under a lean roof: standing bench, tool rack on the back wall, sharpening stone."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); Q = 2.; zf, zb = 2.62, 2.14; px, py = (.10, Q - .10), (.10, Q - .10); zt = lambda y: zf + (zb - zf) * (y - .10) / (Q - .20); th = math.atan2(zf - zb, Q - .20)
    for x in px:
        for y in py: _post(b, x - .060, x + .060, y - .060, y + .060, .05, zt(y) - .120, s("po", x, y)); hew(b, (.30, .30, .28), (x, y, -.092), I3, LIME, s("pa", x, y), r=.022, amp=.007, chips=.016, moss=.25, wet=.1)
        f = sf(x); brace(b, f, (.158, 2.02), (.62, zt(.62) - .125), .04, 0., s("bs", x), .060, .065); ts(b, (x, .02, zt(.02) - .012), (x, Q + .10, zt(Q + .10) - .012), .060, .110, TIMBER, s("rf", x), r=.007, checks=1)
    for y in py: T(b, .01, Q - .01, zt(y) - .122, zt(y) - .064, -y - .055, -y + .055, TIMBER, s("pl", y), "u", r=.008, checks=1)
    f = mv(FR, w=-.10); [brace(b, f, (x + sg * .058, 1.92), (x + sg * .46, zf - .118), -.04 * sg, 0., s("bf", x), .065, .070) for x, sg in ((px[0], 1), (px[1], -1))]
    v, w = np.array([0, -math.cos(th), math.sin(th)]), np.array([0, math.sin(th), math.cos(th)]); fr = (np.array([0, Q + .16, zt(Q + .16) + .045]), np.stack([np.cross(v, w), v, w], 1)); L_ = (Q + .52) / math.cos(th); u = sorted((float(fr[1][0, 0]) * -.10, float(fr[1][0, 0]) * (Q + .10)))
    boards(b, fr, *u, .0, L_, .0, .022, "u", s("bd"), .15, .20, grime=.55); ts(b, (1., .02, zt(.02) - .012), (1., Q + .10, zt(Q + .10) - .012), .060, .100, TIMBER, s("rm"), r=.007, checks=1); xs = np.linspace(u[0] - .01, u[1] + .01, 6)
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): drape(b, fr, a + (.012 if k else 0), c + (.0 if k < 4 else 0), -.012, L_ + .012, .0245, LEAD, s("ld", k), nu=5, nv=12, amp=.0035)                                                            # sheet lead with rolls over the joints
    for a in xs[1:-1]: rod(b, P3(fr, a, -.016, .034), P3(fr, a, L_ + .016, .034), .017, LEAD, s("rl", a), 9)
    for q in (u[0] - .022, u[1]): T(b, q, q + .022, -.014, L_ + .014, -.075, .034, TIMBER, s("vb", q), "v", fr, r=.004)
    fB = mv(FR, w=-(Q - .16)); boards(b, fB, .162, Q - .162, .30, 2.0, -.020, .0, "v", s("bk"), .14, .20, grime=.5); prism(b, [(.18, .32), (Q - .18, .32), (Q - .18, 1.98), (.18, 1.98)], mv(fB, w=-.0190), .006, TIMBER, 4, grime=.9); [T(b, .158, Q - .158, z, z + .07, -.066, -.020, TIMBER, s("bl", z), "u", fB, r=.005) for z in (.42, 1.88)]
    # standing bench: thick slab on two frames
    y0, y1 = 1.22, 1.80; T(b, .18, Q - .18, .885, .965, -y1, -y0, TIMBER, s("bt"), "u", r=.014, wear=.010, checks=4, shade=.42)
    for x in (.34, Q - .34): [T(b, x - .045, x + .045, .0, .887, -y - .045, -y + .045, TIMBER, s("lg", x, y), "v", r=.007) for y in (y0 + .08, y1 - .08)]; T(b, y0 + .04, y1 - .04, .16, .24, -.030, .030, TIMBER, s("ls", x), "u", sf(x), r=.006); T(b, y0 + .02, y1 - .02, .80, .886, -.032, .032, TIMBER, s("lt", x), "u", sf(x), r=.006)
    T(b, .30, Q - .30, .165, .235, -(y0 + y1) / 2 - .035, -(y0 + y1) / 2 + .035, TIMBER, s("sr"), "u", r=.006)
    r1 = (1.08, 1.42); T(b, .30, Q - .30, 1.30, 1.36, .0, .030, TIMBER, s("tr"), "u", fB, r=.005); T(b, .30, Q - .30, 1.302, 1.358, .052, .070, TIMBER, s("tr2"), "u", fB, r=.005); [T(b, x - .013, x + .013, 1.306, 1.354, .029, .053, TIMBER, s("ts", x), "u", fB, r=.002, checks=0) for x in np.linspace(.33, Q - .33, 9)]      # rack of two rails for tools with handles
    for i, x in enumerate((.42, .60, .745, .93, 1.10, 1.41)):                                                                                                                                             # chisels, awls and a mallet in it
        z = 1.375 + .004 * i; lathe(b, [(0, .0), (.010, .0), (.012, .015), (.016, .060), (.013, .100), (.011, .120), (0, .124)], P3(fB, x, z, .041), (0, 0, 1), 9, TIMBER, s("hd", i), along=True); T(b, x - (.006 + .003 * (i % 3)), x + (.006 + .003 * (i % 3)), z - .16 - .02 * (i % 2), z + .002, .0385, .0435, STEEL if "STEEL" in globals() else IRON, s("bl", i), "v", fB, r=.001, checks=0)
    rod(b, P3(fB, 1.60, 1.16, .041), P3(fB, 1.60, 1.45, .041), .012, TIMBER, 5, 9); tim(b, (.115, .075, .070), P3(fB, 1.60, 1.475, .041), fB[1], TIMBER, s("ml"), r=.010, checks=0, shade=.6)
    c = np.array([1.60, .56]); [T(b, x - .025, x + .025, .0, .62, -c[1] + sg * .16 - .022, -c[1] + sg * .16 + .022, TIMBER, s("gs", x, sg), "v", r=.005, checks=0) for x in (c[0] - .10, c[0] + .10) for sg in (-1, 1)]; [T(b, c[0] - .17, c[0] + .17, .545, .605, -c[1] + sg * .16 - .030, -c[1] + sg * .16 + .030, TIMBER, s("gr", sg), "u", r=.005, checks=0) for sg in (-1, 1)]
    lathe(b, [(0, -.040), (.225, -.040), (.235, -.030), (.235, .030), (.225, .040), (0, .040)], (c[0], c[1], .625), (0, 1, 0), 34, BASALT if "BASALT" in globals() else LIME, s("wh"), grime=.35, wet=.3); rod(b, (c[0], c[1] - .30, .625), (c[0], c[1] + .22, .625), .012, IRON, 7, 9); T(b, c[0] - .012, c[0] + .012, .480, .640, -c[1] + .275, -c[1] + .29, IRON, s("cr"), "v", r=.002, checks=0); rod(b, (c[0], c[1] - .285, .495), (c[0], c[1] - .40, .495), .013, TIMBER, 8, 9)      # grindstone with a crank
    for x in px: [ctx.hbox(x - .065, x + .065, y - .065, y + .065, 0, zt(y) - .12) for y in py]
    ctx.hbox(.18, Q - .18, y0, y1, 0, .965); ctx.hbox(.16, Q - .16, Q - .19, Q - .09, 0, 2.0); ctx.hbox(c[0] - .24, c[0] + .24, c[1] - .20, c[1] + .20, 0, .86); ctx.hull(fr, *u, 0, L_, -.08, .04)
    return done(ctx, module=(Q, 0, 0), pivot="ground level, front left corner of the plan", connections=[("start", (0, 1., 0), (-1, 0, 0)), ("end", (Q, 1., 0), (1, 0, 0)), ("bench", (1., 1.5, .965), (0, 0, 1)), ("lamp", (1., .10, zf - .13), (0, 0, -1))], view=dict(az=-58, ground_z=0.), close=dict(at=(1.1, 1.5, 1.05), az=-66, pitch=10, dist=1.9), notes="Workplace for one, one grid square: bench to stand at (0.965 m high), tool rack on the back boards, grindstone in front. Lean roof of sheet lead, 2.6 m high in front, 2.1 m at the back. Bays stand side by side every 2 m and in line with WorkshopBay_4m.")

# ---------------------------------------------------------------- 0739 closet
CW_, CD_, CZW, CZF = 1.0, .80, 2.42, 2.12
def closet(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); yf = -CD_; sl = lambda y: CZW + y * (CZW - CZF) / CD_; th = math.atan2(CZW - CZF, CD_); v, w = np.array([0, math.cos(th), math.sin(th)]), np.array([0, -math.sin(th), math.cos(th)]); fr = (np.array([0, 0, CZW]), np.stack([(1., 0, 0), v, w], 1))
    for x in (.0008, .930): T(b, x, x + .0692, .10, CZF - .02, -yf - .075, -yf - .005, TIMBER, s("po", x), "v", r=.008, wear=.005, checks=2); T(b, x + .004, x + .060, .10, CZW - .05, .002, .050, TIMBER, s("wp", x), "v", r=.005)
    for x, sg in ((.0, 1), (1., -1)):                      # board sides, cut to the slope
        f = (np.array([x, 0, 0]), np.stack([(0, -sg * 1., 0), (0, 0, 1.), (-sg * 1., 0, 0)], 1)); q = [(0, .10), (CD_ - .078, .10), (CD_ - .078, sl(-CD_ + .078) - .006), (0, CZW - .006)]; q = np.array(q) * (sg, 1); r = np.random.default_rng(s("sd", x)); us = np.r_[0, np.cumsum(split_len(CD_ - .078, .14, .19, r))]
        for k, (a, c) in enumerate(zip(us[:-1], us[1:])): p_ = [(sg * (a + .001), .10), (sg * (c - .001), .10), (sg * (c - .001), sl(-c) - .006), (sg * (a + .001), sl(-a) - .006)]; prism(b, ccw(p_), mv(f, w=-.004 - .001 * (k % 2)), .022, TIMBER, s("sb", x, k), math.pi / 2, grime=.45)
        prism(b, ccw([(sg * .01, .12), (sg * (CD_ - .09), .12), (sg * (CD_ - .09), CZF - .04), (sg * .01, CZW - .05)]), mv(f, w=-.0255), .005, TIMBER, 5, math.pi / 2, grime=.9); [T(b, *sorted((sg * .02, sg * (CD_ - .08))), z - .035, z + .035, -.062, -.030, TIMBER, s("sr", x, z), "u", f, r=.004) for z in (.42, 1.70)]
    boards(b, FL, .026, .974, yf + .004, -.004, .072, .100, "u", s("fl"), .13, .18, grime=.6); [T(b, x - .035, x + .035, .0, .0725, .01, CD_ - .01, TIMBER, s("sk", x), "w", r=.005, moss=.1, wet=.1) for x in (.06, .94)]
    T(b, .0008, .9992, CZF - .085, CZF + .005, -yf - .078, -yf - .002, TIMBER, s("hd"), "u", r=.006); T(b, .070, .930, .100, .150, -yf - .070, -yf - .015, TIMBER, s("si"), "u", r=.005)
    for z in (.66, 1.18, 1.64): boards(b, FL, .030, .970, -CD_ + .16, -.052, z, z + .024, "u", s("sh", z), .14, .22); [T(b, .055, CD_ - .17, z - .040, z + .001, -.014, .014, TIMBER, s("sl", z, x), "u", (np.array([x, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), r=.003, checks=0) for x in (.046, .954)]
    boards(b, fr, -.045, 1.045, -(CD_ + .13) / math.cos(th), -.002, .0, .022, "v", s("rb"), .15, .20, grime=.55, moss=.2); drape(b, fr, -.052, 1.052, -(CD_ + .14) / math.cos(th), -.002, .0235, LEAD, s("ld"), nu=13, nv=10, amp=.004); drape(b, (np.zeros(3), FR[1]), -.052, 1.052, CZW + .015, CZW + .125, .003, LEAD, s("fl2"), nu=9, nv=2, amp=.0015); [T(b, a, a + .022, -(CD_ + .135) / math.cos(th), -.004, -.050, .030, TIMBER, s("vg", a), "v", fr, r=.004, checks=0) for a in (-.066, 1.044)]
    for x, sg in ((.066, 1), (.934, -1)):
        for z in (.36, 1.74): rod(b, W(x + sg * .008, z - .012, CD_ + .012), W(x + sg * .008, z + .040, CD_ + .012), .0055, IRON, 6, 8); T(b, *sorted((x - sg * .040, x + sg * .006)), z - .018, z + .010, CD_ - .0055, CD_ + .006, IRON, s("pt", x, z), r=.002, checks=0)
    ctx.hbox(0, .07, -CD_, 0, 0, CZF); ctx.hbox(.93, 1., -CD_, 0, 0, CZF); ctx.hbox(0, 1., -CD_, 0, 0, .10); ctx.hbox(.03, .97, -CD_ + .16, 0, .62, .684); ctx.hbox(.03, .97, -CD_ + .16, 0, 1.14, 1.204); ctx.hull(fr, -.05, 1.05, -CD_ - .15, 0, 0, .04)
    return done(ctx, module=(1., 0, 0), pivot="wall face at the grid point, ground level", connections=[("wall", (.5, 0, 0), (0, 1, 0)), ("hinge_left", (.074, -CD_ - .012, .16), (0, 0, 1)), ("hinge_right", (.926, -CD_ - .012, .16), (0, 0, 1)), ("shelf", (.5, -.35, .684), (0, 0, 1))], view=dict(az=-58, ground_z=0.), close=dict(at=(.5, -.6, 1.3), az=-64, pitch=8, dist=1.9), notes="Closet against a wall for tools or lamps: 1.00 m wide, 0.80 m deep, 2.42 m high at the wall, raised floor, three shelves, lead roof. With the two leaves of this row it can be shut. Any wall of the kit behind it.")
def closet_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; f = (np.zeros(3), FR[1]); s = lambda *k: key_seed(seed, *k); w0, w1, H = .006, .423, 1.862; xs = np.r_[w0, w0 + np.cumsum(split_len(w1 - w0, .13, .15, np.random.default_rng(seed)))]
    for a, c in zip(xs[:-1], xs[1:]): T(b, a + .001, c - .001, 0, H, -.012, .010, P_SAGE, s("p", a), "v", f, r=.004, wear=.003)
    [T(b, x - .012, x + .012, .004, H - .004, -.010, .006, P_SAGE, s("tg", x), "v", f, r=.0015) for x in xs[1:-1]]
    for z in (.214, 1.594): T(b, w0 + .012, w1 - .012, z - .045, z + .045, -.033, -.0115, P_SAGE, s("l", z), "u", f, r=.004); strap_hinge(b, f, .0, z, .30, .0105, s("h", z), .010, .032, 1, 3)
    ts(b, P3(f, w0 + .05, .27, -.022), P3(f, w1 - .05, 1.54, -.022), .065, .019, P_SAGE, s("d"), up=f[1][:, 2], r=.003); [prism(b, [(w1 / 2 + .017 * math.cos(t), 1.70 + dy + .017 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 13)[:-1]], mv(f, w=.0112), .001, GRIT, 7, back=False) for dy in (0, .055)]
    boss(b, [(0, .034), (.012, .032), (.017, .024), (.014, .014), (.008, .008), (.008, -.002)], P3(f, w1 - .045, .98, .010), f[1][:, 2], 12, TIMBER, 5); ctx.hbox(w0, w1, -.012, .035, 0, H)
    return done(ctx, module=None, pivot="hinge line on the left, lower edge", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.16), close=dict(at=(.22, 0, 1.5), az=-60, pitch=6, dist=1.1), notes="Left leaf of the closet, 0.42 x 1.86 m. For the right one mirror it (scale X = -1) at hinge_right. Opens by 0 to -155 degrees.")

# ---------------------------------------------------------------- 0740 mast lookout
def mast_lookout(seed):
    """Look-out post for one watcher: a single mast with four raking struts, a round-cornered deck and an iron hoop rail."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); c = np.array([.5, .5]); P = lambda x, y, z: (c[0] + x, c[1] + y, z); z0 = 3.0
    z = np.linspace(-.7, 4.75, 24); tube(b, np.c_[c[0] + .006 * np.sin(z * 2.1), c[1] + .005 * np.cos(z * 1.7), z], .125 - .010 * np.clip(z, 0, 5), TIMBER, 16, s("ma"), amp=.004, freq=5, grime=.55); lathe(b, [(0, 4.745), (.090, 4.745), (.105, 4.775), (.080, 4.815), (.040, 4.85), (0, 4.86)], P(0, 0, 0), (0, 0, 1), 16, LEAD, s("cap"))
    for i in range(4):
        a = math.pi / 4 + i * math.pi / 2; d = np.array([math.cos(a), math.sin(a)]); up = (-d[1], d[0], 0); ts(b, P(*(d * .60), -.12), P(*(d * .115), 1.60), .110, .110, TIMBER, s("st", i), up=up, r=.012, wear=.006, checks=2, moss=.08); hew(b, (.32, .32, .26), P(*(d * .60), -.09), rot("z", a), LIME, s("ft", i), r=.024, amp=.008, chips=.018, moss=.25, wet=.1)
        ts(b, P(*(d * .100), 2.18), P(*(d * .58), z0 - .150), .080, .090, TIMBER, s("bk", i), up=up, r=.009, wear=.005, checks=1)
    for zq in (1.56, 2.20): lathe(b, [(.128, -.030), (.140, -.030), (.140, .030), (.128, .030)][::1], P(0, 0, zq), (0, 0, 1), 20, GIRON, s("bn", zq))                                   # iron hoops where the struts bear
    for q in (-1, 1): T(b, .0 - .02, 1.02, z0 - .150, z0 - .034, -c[1] + q * .165 - .035, -c[1] + q * .165 + .035, TIMBER, s("jx", q), "u", r=.007, checks=1); T(b, .0, 1., z0 - .250, z0 - .148, c[0] - .5 + q * .165 + .465, c[0] - .5 + q * .165 + .535, TIMBER, s("jy", q), "u", sf(0.), r=.007, checks=1)
    R = .60; n = 6; xs = np.linspace(-.585, .585, n + 1)      # deck boards cut to a square with round corners, open round the mast
    def half(x): x = abs(x); return .585 if x < .385 else .385 + math.sqrt(max(.2 ** 2 - (x - .385) ** 2, 0))
    for k, (a, e) in enumerate(zip(xs[:-1], xs[1:])):
        a, e = a + .003, e - .003; ya, ye = half(a), half(e); T_ = [(a, -ya), (e, -ye), (e, ye), (a, ya)]
        for sg, cut in (((-1, 1), (.115, 1.)) if max(-a, e) < .2 or a * e < 0 or abs(a) < .12 or abs(e) < .12 else ((0, 1.),)) if False else ((0, 1),): pass
        if min(abs(a), abs(e)) < .10 or a * e < 0:
            prism(b, ccw([(a, -ya), (e, -ye), (e, -.125), (a, -.125)]), (np.array(P(0, 0, z0)), FL[1]), .034, TIMBER, s("db", k, 0), math.pi / 2, grime=.5); prism(b, ccw([(a, .125), (e, .125), (e, ye), (a, ya)]), (np.array(P(0, 0, z0)), FL[1]), .034, TIMBER, s("db", k, 1), math.pi / 2, grime=.5)
        else: prism(b, ccw(T_), (np.array(P(0, 0, z0)), FL[1]), .034, TIMBER, s("db", k), math.pi / 2, grime=.5)
    t = np.linspace(-np.pi / 2 + .42, 1.5 * np.pi - .42, 45); sq = lambda t, R: (np.sign(np.cos(t)) * R * np.abs(np.cos(t)) ** .62, np.sign(np.sin(t)) * R * np.abs(np.sin(t)) ** .62)
    for h, r_ in ((1.05, .018), (.70, .010), (.38, .010)): x, y = sq(t, .545); tube(b, np.c_[c[0] + x, c[1] + y, np.full(45, z0 + h)], r_, GIRON, 10, s("hp", h))
    for i, a in enumerate(t[[0, 6, 14, 22, 30, 38, 44]]): x, y = (float(q) for q in sq(a, .545)); rod(b, P(x, y, z0 - .05), P(x, y, z0 + 1.05), .014, GIRON, s("rp", i), 10); lathe(b, [(0, 0), (.034, 0), (.034, .008), (.018, .022), (0, .022)], P(x, y, z0 - .001), (0, 0, 1), 12, GIRON, s("rf", i)); lathe(b, [(0, -.024), (.024, -.010), (.027, .004), (.018, .022), (0, .028)], P(x, y, z0 + 1.05), (0, 0, 1), 12, GIRON, s("rk", i))
    for k in range(11):                                    # iron rungs on the front of the mast
        z = .32 + k * .262; [tube(b, [P(-.155, -.06, z), P(-.155, -.235, z), P(.155, -.235, z), P(.155, -.06, z)], .010, GIRON, 8, s("rg", k)) for _ in (0,)]; T(b, -.17, .17, -.012, .012, -.02, .02, GIRON, s("rb", k), "u", (np.array(P(0, -.085, z)), FR[1]), r=.003, checks=0)
    ring(b, P(.0, .16, 4.30), .045, .008, (1, 0, 0), IRON, 6, 14, 7); T(b, -.02, .02, 4.26, 4.34, -.0, .0, IRON, 5) if False else None
    ctx.hbox(c[0] - .13, c[0] + .13, c[1] - .13, c[1] + .13, 0, z0 + 1.7); ctx.hbox(-.085, 1.085, -.085, 1.085, z0 - .12, z0); [ctx.hulls.append([P(*(np.array([math.cos(a), math.sin(a)]) * q + np.array([dx, dy])), zz) for q, zz in ((.60, -.1), (.12, 1.60)) for dx in (-.05, .05) for dy in (-.05, .05)]) for a in np.pi / 4 + np.arange(4) * np.pi / 2]
    for x0, x1, y0, y1 in ((-.575, -.515, -.575, .575), (.515, .575, -.575, .575), (-.575, .575, .515, .575)): ctx.hbox(c[0] + x0, c[0] + x1, c[1] + y0, c[1] + y1, z0, z0 + 1.05)
    return done(ctx, module=(1., 1., 3.), pivot="ground level, front left corner of the plan", connections=[("access", (.5, 0, 3.), (0, -1, 0)), ("ladder", (.5, .22, 0), (0, -1, 0)), ("line", (.5, .66, 4.30), (0, 1, 0))], view=dict(az=-58, ground_z=0.), close=dict(at=(.5, .4, 3.4), az=-62, pitch=4, dist=2.6), notes="Look-out for one watcher on a plan of 1 x 1 m: mast of 0.25 m, four struts, a deck of 1.17 m at 3.00 m around the mast, hoop rail, iron rungs. The rungs need climbing code; without it reach the deck from a floor at 3.00 m or with LookoutDeck_Ladder. The ring at the top is for a signal line. The deck is 0.42 m wide beside the mast.")
