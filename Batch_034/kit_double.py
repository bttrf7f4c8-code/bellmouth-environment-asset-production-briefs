"""Construction kit, double-width pieces (ORRA-1221 to 1240): four metres wide and more, for halls, yards and shop fronts. Same grid lines, heights and roof pitch as ORRA-0221 to 0240, other structures."""
from kit_more import *
from kit_build_b import _post
L4_ = 4.0; WC4 = wc(4.); TW_ = TW

# ---------------------------------------------------------------- 1221 floor with a stair opening
OX, OY = (2.0, 3.0), (1.0, 3.0)                             # opening for one steep stair or one light well
def floor_well(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k)
    for (x0, x1, y0, y1), nl in (((.003, 3.997, .003, .999), (.07, 1.33, 2.67, 3.93)), ((.003, 3.997, 3.001, 3.997), (.07, 1.33, 2.67, 3.93)), ((.003, 1.999, 1.001, 2.999), (.07, 1.33, 1.93)), ((3.001, 3.997, 1.001, 2.999), (3.07, 3.93))):
        floor_boards(b, x0, x1, y0, y1, 0., s("bd", x0, y0), t=.034, nails=nl, moss=.05); bx(b, FL, x0 - .002, x1 + .002, y0, y1, -.046, -.036, TIMBER, 3, r=0, grime=1.)
    for y in (.070, 3.930): T(b, .026, 3.974, y - .045, y + .045, -.230, -.044, TIMBER, s("rim", y), "u", FL, r=.007, wear=.004, checks=2)
    for x in (.070, 3.930): T(b, x - .045, x + .045, .118, 3.882, -.230, -.044, TIMBER, s("rx", x), "v", FL, r=.007, checks=2)
    for y in (.955, 3.045): T(b, .118, 3.882, y - .045, y + .045, -.250, -.044, TIMBER, s("tr", y), "u", FL, r=.007, checks=1)                                                                  # trimmers along the opening
    for x in (1.955, 3.045): T(b, x - .045, x + .045, 1.002, 2.998, -.250, -.044, TIMBER, s("ty", x), "v", FL, r=.007, checks=1)
    for y in (1.52, 2.0, 2.48): T(b, .118, 1.908, y - .035, y + .035, -.200, -.044, TIMBER, s("j", y), "u", FL, r=.006); T(b, 3.092, 3.882, y - .035, y + .035, -.200, -.044, TIMBER, s("k", y), "u", FL, r=.006)
    for y in (.50, 3.50): T(b, .118, 3.882, y - .035, y + .035, -.200, -.044, TIMBER, s("m", y), "u", FL, r=.006)
    for u0, u1, v0, v1, g in ((OX[0] - .070, OX[1] + .070, OY[0] - .070, OY[0] - .002, "u"), (OX[0] - .070, OX[1] + .070, OY[1] + .002, OY[1] + .070, "u"), (OX[0] - .070, OX[0] - .002, OY[0] - .002, OY[1] + .002, "v"), (OX[1] + .002, OX[1] + .070, OY[0] - .002, OY[1] + .002, "v")): T(b, u0, u1, v0, v1, -.040, .008, TIMBER, s("nose", u0, v0), g, FL, r=.007, wear=.005, checks=1)      # worn nosing round the opening
    ctx.hbox(0, 4., 0, OY[0], -.25, 0); ctx.hbox(0, 4., OY[1], 4., -.25, 0); ctx.hbox(0, OX[0], OY[0], OY[1], -.25, 0); ctx.hbox(OX[1], 4., OY[0], OY[1], -.25, 0)
    return done(ctx, module=(4., 4., 3.), pivot="corner of the panel, walking surface", connections=[("edge_x0", (0, 2, 0), (-1, 0, 0)), ("edge_x1", (4, 2, 0), (1, 0, 0)), ("edge_y0", (2, 0, 0), (0, -1, 0)), ("edge_y1", (2, 4, 0), (0, 1, 0)), ("stair_top", (2.5, 3., 0), (0, -1, 0)), ("guard", (OX[0], OY[0], 0), (0, 0, 1))], view=dict(az=-58, ground_z=-.9), close=dict(at=(2.4, 1.3, 0), az=-60, pitch=30, dist=2.6), notes="Floor of 4 x 4 m with an opening of 1.00 x 2.00 m for StairModule_Steep_1m (put its foot at (2, 1, -3)); the stair arrives on the edge at y = 3. Takes the place of four FloorPanel_2m; deeper beams, because it spans 4 m. Use the guard rail of this row on the other three sides.")
def well_guard(seed):
    """Rail round three sides of the opening."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); (x0, x1), (y0, y1) = OX, OY; q = .045; P = [(x0 - q, y1 - .06), (x0 - q, y0 - q), (x1 + q, y0 - q), (x1 + q, y1 - .06)]
    for i, (x, y) in enumerate(P + [(x0 - q, 2.), (x1 + q, 2.)]): T(b, x - .035, x + .035, .007, 1.06, -y - .035, -y + .035, TIMBER, s("po", i), "v", r=.007, wear=.005, checks=1); boss(b, [(0, .052), (.024, .046), (.036, .028), (.030, .010), (.022, 0), (.022, -.004)], (x, y, 1.06), (0, 0, 1), 14, TIMBER, s("kn", i))
    for i, (p, c) in enumerate(((P[0], (x0 - q, 2.)), ((x0 - q, 2.), P[1]), (P[1], P[2]), (P[2], (x1 + q, 2.)), ((x1 + q, 2.), P[3]))):
        p, c = np.array(p), np.array(c); d = (c - p) / np.linalg.norm(c - p); a, e = p + d * .034, c - d * .034; W_ = lambda z: ((*a, z), (*e, z))
        for z, w, h in ((1.0, .060, .045), (.62, .026, .070), (.20, .026, .070)): ts(b, *W_(z), w, h, TIMBER, s("r", i, z), checks=int(z > .9), r=.008, wear=.004)
        n = max(2, int(round(np.linalg.norm(e - a) / .24))); [ts(b, (*(a + (e - a) * (k + .5) / n), .225), (*(a + (e - a) * (k + .5) / n), .595), .022, .050, TIMBER, s("b", i, k), up=(*d, 0), checks=0, r=.004) for k in range(n)]
    ctx.hbox(x0 - q - .04, x0 - q + .04, y0 - .08, y1 - .02, 0, 1.06); ctx.hbox(x1 + q - .04, x1 + q + .04, y0 - .08, y1 - .02, 0, 1.06); ctx.hbox(x0 - .08, x1 + .08, y0 - q - .04, y0 - q + .04, 0, 1.06)
    return done(ctx, module=None, pivot="same corner as FloorPanel_StairWell_4m", connections=[("open_side", (2.5, 3., 0), (0, 1, 0))], view=dict(az=-58, ground_z=0.), close=dict(at=(2.2, 1., .8), az=-60, pitch=10, dist=1.8), notes="Guard rail for the stair opening, 1.05 m high, open on the side where the stair arrives. Place it at the origin of the floor.")

# ---------------------------------------------------------------- 1222 plinth with a cellar door
CDX = (2.45, 3.55)
def plinth_cellar(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); X = CDX; vt = ((.90, 1.38, 1), (5.2, 5.68, 1), (6.7, 7.18, 1)); wide = [(X[0] - .16, X[1] + .16, j) for j in (1, 2, 3)]; plinth(b, 8., 4., s("p"), holes=(list(vt) + wide, ((1.76, 2.24, 1),), ((1.0, 1.48, 1), (6.5, 6.98, 1)), ((1.76, 2.24, 1),))); paving(b, .364, 7.636, .364, 3.636, s("pv"))
    f = FR; zt = -.153; K = dict(hewn=True, r=.016, amp=.005, chips=.014, grime=.5)      # low doorway: two jambs, one long lintel, bed at -1.0
    for a, c in ((X[0] - .157, X[0]), (X[1], X[1] + .157)): [bx(b, f, a, c, z0 + .002, z1 - .002, -.44, .004, LIME, s("jb", a, z0), moss=.2, wet=.15, **K) for z0, z1 in ((-1., -.70), (-.70, -.42), (-.42, -.153))]
    bx(b, f, X[0] - .02, X[1] + .02, -.245, zt, -.44, .010, LIME, s("ln"), **K); bx(b, f, X[0] - .1, X[1] + .1, -1.03, -.965, -.50, .10, LIME, s("sl"), wet=.3, moss=.2, **K)
    for i, z0 in enumerate((-.965,)): bx(b, FL, X[0] - .3, X[1] + .3, .43, .47, -1., -.1, GRIT, 7, r=0, grime=1.)
    for (O, U, LN), hs in ((((0, 0, 0), (1, 0, 0), 8.), vt), (((8., 0, 0), (0, 1, 0), 4.), ((1.76, 2.24, 1),)), (((8., 4., 0), (-1, 0, 0), 8.), ((1.0, 1.48, 1), (6.5, 6.98, 1))), (((0, 4., 0), (0, -1, 0), 4.), ((1.76, 2.24, 1),))):
        U = np.array(U, float); g = (np.array(O, float), np.stack([U, (0, 0, 1.), np.cross(U, (0, 0, 1.))], 1))
        for a, c, _ in hs:                                  # air holes with a stone frame, an arched head cut into it and upright bars
            [bx(b, g, p, q, -.558, -.367, -.25, .004, LIME, s("vf", O, a, p), moss=.15, **K) for p, q in ((a, a + .070), (c - .070, c))]; [rod(b, P3(g, x, -.56, -.09), P3(g, x, -.365, -.09), .009, GIRON, s("vb", O, a, x), 8) for x in np.linspace(a + .115, c - .115, 4)]
    ctx.hbox(0, 8., .45, 4., -1., 0); ctx.hbox(0, X[0], 0, .45, -1., 0); ctx.hbox(X[1], 8., 0, .45, -1., 0); ctx.hbox(*X, 0, .45, -.245, 0)
    return done(ctx, module=(8., 4., 3.), pivot="corner of the tile, walking surface", connections=[("edge_x0", (0, 2, 0), (-1, 0, 0)), ("edge_x1", (8, 2, 0), (1, 0, 0)), ("edge_y0", (4, 0, 0), (0, -1, 0)), ("edge_y1", (4, 4, 0), (0, 1, 0)), ("cellar", ((X[0] + X[1]) / 2, .10, -.965), (0, -1, 0))], view=dict(az=-64, ground_z=-.965), close=dict(at=(3.0, 0, -.5), az=-64, pitch=10, dist=2.4), notes="Plinth for a hall, 8 x 4 m, paved, 1.00 m deep, with a cellar hatchway of 1.10 x 0.72 m on the long side and seven barred air holes. Where the ground lies 0.97 m lower the hatchway is at ground level; on flat ground it is buried. The hatchway is 0.45 m deep and closed behind.")
def cellar_doors(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = (np.zeros(3), FR[1]); w, h = .537, .592
    boards(b, f, .004, w, 0, h, -.030, .0, "v", s("bd"), .12, .16, mat=P_SAGE)
    for z in (.13, h - .13): strap_hinge(b, f, .0, z, .40, .0005, s("h", z), .012, .042, 1, 4); T(b, .03, w - .03, z - .04, z + .04, -.054, -.0295, P_SAGE, s("l", z), "u", f, r=.004)
    ring_pull(b, f, w - .070, h * .5, .0, 6, .034); ctx.hbox(0, w, 0, .05, 0, h); return done(ctx, module=None, pivot="hinge line on the left, lower edge", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.2), close=dict(at=(.28, 0, .36), az=-60, pitch=8, dist=1.0), notes="Left leaf of the cellar hatchway, 0.54 x 0.59 m. For the right leaf mirror it (scale X = -1). Opens by 0 to -80 degrees.")

# ---------------------------------------------------------------- 1223 cart ramp
def cart_ramp(seed):
    """Stone ramp with two wheel tracks and a cobbled middle, between low side walls."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); RL, RH = 4., .5; th = math.atan2(RH, RL); LN = math.hypot(RL, RH); c_, s_ = math.cos(th), math.sin(th); f = (np.array([0, -RL, -RH]), np.stack([(1., 0, 0), (0, c_, s_), (0, -s_, c_)], 1))
    bx(b, f, .30, 3.70, .02, LN - .02, -.20, -.052, GRIT, 3, r=0, grime=1.)
    for x0, x1 in ((.92, 1.36), (2.64, 3.08)):              # wheel tracks of long slabs, a little hollow
        v = .004
        for i, l_ in enumerate(split_len(LN - .008, .70, 1.15, r)): bx(b, f, x0 + .003, x1 - .003, v + .003, v + l_ - .003, -.12, -.004 - r.uniform(0, .003), LIME, s("tr", x0, i), hewn=True, r=.016, amp=.004, chips=.012, wet=.1, moss=.05, grime=.45); v += l_
    for x0, x1, w_ in ((.36, .92, (.13, .19)), (1.36, 2.64, (.13, .20)), (3.08, 3.64, (.13, .19))):        # setts on edge across the slope, every fourth course stands up as a tread for hooves
        v = .004
        for j, h in enumerate(split_len(LN - .008, .105, .125, r)):
            x = x0
            for i, l_ in enumerate(split_len(x1 - x0, *w_, r)): bx(b, f, x + .003, x + l_ - .003, v + .003, v + h - .003, -.10, (.010 if j % 4 == 0 else -.002) - r.uniform(0, .005), BASALT, s("st", x0, j, i), hewn=True, r=.014, amp=.004, chips=.012, wet=.1, moss=.10, grime=.5); x += l_
            v += h
    for x0, x1 in ((.0, .355), (3.645, 4.)):                # side walls with a level top
        q = 0.
        for j, l_ in enumerate(split_len(RL - .008, .62, .98, r)): y0 = -RL + .004 + q; bx(b, FL, x0 + .004, x1 - .004, y0 + .003, y0 + l_ - .003, -.140, -.001 - r.uniform(0, .0025), LIME, s("cp", x0, j), hewn=True, r=.022, amp=.005, chips=.016, moss=.12, grime=.45); q += l_
        for m, (z1, z0) in enumerate(((-.145, -.40), (-.40, -.65))):
            q = 0.
            for j, l_ in enumerate(split_len(RL - .02, .40, .75, r)): y0 = -RL + .01 + q; bx(b, FL, x0 + .012, x1 - .012, y0 + .003, y0 + l_ - .003, z0 + .003, z1 - .003, LIME, s("sw", x0, m, j), hewn=True, r=.020, amp=.007, chips=.016, moss=.2, wet=.12, grime=.5); q += l_
        bx(b, FL, x0 + .05, x1 - .05, -RL + .05, -.05, -.64, -.08, GRIT, 5, r=0, grime=1.)
        lathe(b, [(0, .30), (.09, .30), (.135, .26), (.15, .20), (.155, .02), (.165, -.02), (.165, -.10), (0, -.10)][::-1], ((x0 + x1) / 2, -RL + .20, 0), (0, 0, 1), 22, LIME, s("bs", x0), moss=.12)                                                                             # wheel guards at the foot
    ctx.hulls.append([(x, y, z) for x in (.3, 3.7) for y, z in ((-RL, -RH), (-RL, -RH - .15), (0, -RH - .15), (0, 0))]); [ctx.hbox(x0, x1, -RL, 0, -.65, 0) for x0, x1 in ((0, .355), (3.645, 4.))]; [ctx.hbox(x - .15, x + .15, -RL + .05, -RL + .35, 0, .30) for x in (.1775, 3.8225)]
    return done(ctx, module=(4., RL, RH), pivot="left end of the upper edge, level with the floor it leads to", connections=[("floor", (2, 0, 0), (0, 1, 0)), ("ground", (2, -RL, -RH), (0, -1, 0))], view=dict(az=-52, ground_z=-RH), close=dict(at=(1.5, -2.6, -.3), az=-56, pitch=22, dist=2.6), notes="Ramp for carts and animals: 4.00 m wide with side walls (3.29 m clear), 0.50 m of rise over 4.00 m, 7 degrees. Two tracks of slabs for the wheels, setts between them with raised courses for the hooves. Same level difference as FoundationRamp_2m, twice as long and less steep.")

# ---------------------------------------------------------------- 1224 parapet with bench
def half_bench(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); H = .90; zs = np.array([-.0, .235, .46, .66, H]) - .004
    clipped_courses(b, FR, 4., zs, -.150, -.004, s("a"), lambda a, c: [], lo=.24, hi=.56, moss=.2, x0=.001); f2 = (np.array([4., ST, 0.]), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1)); clipped_courses(b, f2, 4., zs, -.150, -.004, s("b"), lambda a, c: [], lo=.24, hi=.56, moss=.1); bx(b, FR, .02, 3.98, .01, H - .02, -ST + .05, -.05, GRIT, 3, r=0, grime=1.)
    x = .001
    for i, l_ in enumerate(split_len(3.998, .82, 1.15, r)): bx(b, FR, x + .003, x + l_ - .003, H - .003, H + .125, -ST - .035, .035, LIME, s("cp", i), hewn=True, r=.022, amp=.005, chips=.016, moss=.15, grime=.4); x += l_
    zb = H + .125
    for x in (.10, 1.05, 2.0, 2.95, 3.90): T(b, x - .040, x + .040, zb - .003, 1.442, -.190, -.110, TIMBER, s("po", x), "v", r=.007, wear=.005, checks=1)
    T(b, .0008, 3.9992, 1.4405, 1.495, -.225, -.075, TIMBER, s("rl"), "u", r=.013, wear=.006, checks=3); T(b, .0008, 3.9992, 1.20, 1.262, -.170, -.130, TIMBER, s("mr"), "u", r=.006, checks=2)
    for x in (.42, 1.42, 2.58, 3.58): hew(b, (.16, .40, .115), (x, ST + .155, .375), I3, LIME, s("co", x), r=.018, amp=.005, chips=.014, moss=.1); hew(b, (.15, .24, .12), (x, ST + .075, .262), I3, LIME, s("cu", x), r=.03, amp=.005, chips=.014, moss=.1)      # corbels carry the bench
    for k, (y0, y1) in enumerate(((ST + .045, ST + .190), (ST + .196, ST + .345))): T(b, .12, 3.88, .432, .482, -y1, -y0, TIMBER, s("bn", k), "u", r=.011, wear=.009, checks=3, shade=.45)
    ctx.hbox(0, 4., 0, ST, 0, 1.03); ctx.hbox(0, 4., .075, .225, 1.03, 1.5); ctx.hbox(.12, 3.88, ST, ST + .35, .32, .485)
    return done(ctx, module=(4., 0, 1.5), tiles=("x",), pivot=WPIV, connections=WC4[:3] + [("head", (0, 0, 1.5), (0, 0, 1)), ("seat", (2., ST + .20, .485), (0, 1, 0))], view=dict(az=120), close=dict(at=(1.3, .3, .8), az=125, pitch=12, dist=2.2), notes="Parapet for a veranda or terrace, 4.00 m long, 1.50 m high like HalfWall_2m: 1.03 m of stone, an open timber rail above, and on the inner side a bench on stone corbels, seat at 0.48 m.")

# ---------------------------------------------------------------- 1225 exposed frame with plaster
def wall_frame(seed):
    ctx = Ctx(seed); b = ctx.b; H = WH; g = 1.50; ps = (1.0, 2.0, 3.0); framed(b, 4., H, key_seed(seed, "f"), ps, ((.068, .942, g), (1.058, 1.942, g), (2.058, 2.942, g), (3.058, 3.932, g)), braces=(((1.945, 1.60), (1.03, 2.86), .06), ((2.055, 1.60), (2.97, 2.86), -.06), ((.072, 2.62), (.60, 1.548), .03), ((3.928, 2.62), (3.40, 1.548), -.03)))
    # two crossed laths under the girt in the middle fields, pegged
    for (a, c), e in (((1.058, 1.942), 0), ((2.058, 2.942), 1)):
        T(b, a, c, .80, .90, -TW + .012, -.007, TIMBER, key_seed(seed, "mr", e), "u", r=.007); [ts(b, W(p, .15, -.052), W(q, .802, -.052), .085, .085, TIMBER, key_seed(seed, "x", e, i), up=(0, -1, 0), r=.007, checks=0) for i, (p, q) in enumerate(((a + .06, (a + c) / 2 - .03), (c - .06, (a + c) / 2 + .03)))]
    ctx.hbox(0, 4., 0, TW, 0, 3.); return done(ctx, module=(4., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC4, view=dict(az=-60), close=dict(at=(2., 0, 1.6), az=-58, pitch=6, dist=2.6), notes="Full storey, 4.00 m long: oak frame that shows outside, bays of 1.00 m, curved braces like a tree in the middle, plaster between. For upper floors and for houses that stand dry; near the ground set it on HalfWall_Bench_4m or a plinth.")

# ---------------------------------------------------------------- 1226 stone wall with relieving arch and buttress
AX, AZ, AR = 1.55, .62, .95                                  # arch: middle, springing height, inner radius
def stone_arch(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); zs = np.r_[np.linspace(0, 2.845, 12)]; Ro = AR + .24
    xw = lambda z: Ro if z <= AZ else math.sqrt(max(Ro ** 2 - (z - AZ) ** 2, 0))      # half width of the arch ring at height z
    def cut(z0, z1, raw=False):
        out = []; bt = [(3.10, 3.62)] if z1 < 2.30 else []
        if z0 < AZ + Ro - .02:
            l, r_ = AX - xw(z0), AX + xw(z0)
            if z1 > AZ and not raw:                         # the last stone on both sides is cut to the arch, see below
                q = .14 if xw(z0) - xw(z1) > .4 else .30; l = l - q if l - q > .22 else .001; m = bt[0][0] if bt else 3.999; r_ = r_ + q if m - r_ - q > .22 else m
            out.append((l, r_))
        return out + bt
    for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
        if z1 > AZ and z0 < AZ + Ro - .02: l, r_ = cut(z0, z1)[0]; cut_stone(b, FR, l, l, AX - xw(z0), AX - xw(z1), z0, z1, -.148, -.006, s("cl", j)); cut_stone(b, FR, AX + xw(z0), AX + xw(z1), r_, r_, z0, z1, -.148, -.006, s("cr", j))
    clipped_courses(b, FR, 4., zs, -.148, -.004, s("a"), cut, lo=.24, hi=.58, moss=.15); f2 = (np.array([4., ST, 0.]), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1)); clipped_courses(b, f2, 4., zs, -.148, -.004, s("b"), lambda a, c: [], lo=.24, hi=.58, moss=.08); bx(b, FR, .02, 3.98, .01, 2.83, -ST + .05, -.152, GRIT, 3, r=0, grime=1.)
    n_ = 15; [bx(b, FR, a, c, z0, z1, -.153, -.045, GRIT, 4, r=0, grime=1.) for z0, z1 in zip(zs[:-1], zs[1:]) for a, c in [(q0, q1) for q0, q1 in zip([.02] + [q[1] + .015 for q in sorted(cut(z0, z1, True))], [q[0] - .015 for q in sorted(cut(z0, z1, True))] + [3.98]) if q1 - q0 > .03]]
    voussoirs(b, FR, AX, AZ, AR, Ro - .006, 0, math.pi, n_, -.148, .020, s("v"))                                                   # arch ring
    for x0, x1 in ((AX - Ro, AX - AR), (AX + AR, AX + Ro)): [bx(b, FR, x0 + .003, x1 - .003, z0 + .002, z1 - .003, -.148, .012, LIME, s("jb", x0, z0), hewn=True, r=.016, amp=.005, chips=.014, moss=.2, wet=.1, grime=.45) for z0, z1 in ((.0, .32), (.32, AZ))]
    r = np.random.default_rng(seed); z = .0; j = 0; t_ = 0                                                                               # field inside the arch: herringbone brick, set back 9 cm
    a_ = np.linspace(0, math.pi, 15); fld = ccw([(AX - AR - .01, .0), (AX + AR + .01, .0)] + [(AX + (AR + .01) * math.cos(t), AZ + (AR + .01) * math.sin(t)) for t in a_]); prism(b, fld, mv(FR, w=-.142), .008, GRIT, 6, grime=1.); bw, bl = .072, .216
    nb = np.array([1., 1.]) / math.sqrt(2); nc = np.array([-1., 1.]) / math.sqrt(2)
    for i in range(-22, 23):
        for k in range(-12, 13):
            for q in (0, 1):                                # classic herringbone: pairs of bricks at right angles, turned by 45 degrees
                base = np.array([i * bw + k * (bl + bw) * 0 + k * 2 * bl * 0, 0.])
                gx, gy = (i * bw + k * 2 * bl, i * bw) if q == 0 else (i * bw + k * 2 * bl + bl, i * bw + 0.)
                w_, h_ = (bl, bw) if q == 0 else (bw, bl); gx, gy = (gx, gy) if q == 0 else (gx, gy - bl + bw)
                p = np.array([(gx + .003, gy + .003), (gx + w_ - .003, gy + .003), (gx + w_ - .003, gy + h_ - .003), (gx + .003, gy + h_ - .003)]); p = np.c_[p @ np.array([1., -1.]) / math.sqrt(2) + AX, p @ np.array([1., 1.]) / math.sqrt(2) + .9]
                if p[:, 0].min() > AX + AR or p[:, 0].max() < AX - AR or p[:, 1].min() > AZ + AR or p[:, 1].max() < 0: continue
                for m in range(0, len(fld)):
                    e0, e1 = fld[m], fld[(m + 1) % len(fld)]; d = np.array(e1) - np.array(e0); nn = np.array([d[1], -d[0]]) / np.linalg.norm(d); p = clip_poly(p, nn, float(nn @ np.array(e0)) - .012)
                    if p is None or len(p) < 3: break
                if p is None or len(p) < 3 or poly_area(ccw(p)) < 6e-4: continue
                prism(b, ccw(p), mv(FR, w=-.090 - r.uniform(0, .005)), .045, BRICK, s("hb", i, k, q), math.pi / 4 if q == 0 else -math.pi / 4, grime=.4)
    for j, (z0, z1, d) in enumerate(((0, .30, .40), (.30, .62, .40), (.62, .92, .36), (.92, 1.22, .36), (1.22, 1.50, .30), (1.50, 1.78, .30), (1.78, 2.04, .22))): bx(b, FR, 3.105, 3.615, z0 + .003, z1 - .003, -.148, d, LIME, s("bt", j), hewn=True, r=.020, amp=.006, chips=.016, moss=.2, wet=.12 * (j < 2), grime=.45)      # stepped buttress
    prism(b, ccw([(-.148, 2.043), (.262, 2.043), (.262, 2.085), (-.148, 2.29)]), (np.array([3.08, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1) @ np.diag([1., 1, 1])), .56, LIME, s("bc"), grime=.4, moss=.3)
    for y0, y1 in ((.012, .130), (.170, .288)): T(b, .0008, 3.9992, 2.846, WH, -y1, -y0, TIMBER, s("wp", y0), "u", r=.010, wear=.005, checks=4)
    bx(b, FR, .02, 3.98, 2.82, 2.960, -.20, -.10, GRIT, 5, r=0, grime=1.); [T(b, x - .045, x + .045, 2.885, WH - .012, -.284, -.016, TIMBER, s("tie", x), "w", r=.006, checks=0) for x in (.5, 1.5, 2.5, 3.5)]
    ctx.hbox(0, 4., 0, ST, 0, 3.); ctx.hbox(3.1, 3.62, -.40, 0, 0, 1.2); ctx.hbox(3.1, 3.62, -.28, 0, 1.2, 2.2)
    return done(ctx, module=(4., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC4, view=dict(az=-60), close=dict(at=(1.6, 0, 1.0), az=-62, pitch=6, dist=2.8), notes="Stone storey, 4.00 m long, with a blind arch of 1.90 m filled with herringbone brick, as if an old opening had been walled up, and a stepped buttress that stands out 0.40 m. Goes with StoneWall_2m on both sides.")

# ---------------------------------------------------------------- 1227 iron window wall
IW = dict(z0=.90, z1=2.72, ps=(.06, 1.0, 2.0, 3.0, 3.94))
def _iw_bays(): p = IW["ps"]; return [(a + (.060 if i else .058), c - (.060 if i < 3 else .058)) for i, (a, c) in enumerate(zip(p[:-1], p[1:]))]
def iron_window(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); z0, z1 = IW["z0"], IW["z1"]; zs = np.array([0, .165, .33, .495, .66, .80]) - .004
    for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])):      # sill wall of brick with two cast air grilles
        for side, (f, U0) in enumerate(((FR, 0), ((np.array([4., TW, 0.]), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1)), 0))):
            for m, (v0, v1) in enumerate(((a, (a + c) / 2), ((a + c) / 2, c))):
                k = 2 * j + m; n = 16; e = 4. / n; off = (k % 2) * e / 2
                for i in range(-1, n + 1):
                    u0, u1 = max(i * e + off, 0.), min((i + 1) * e + off, 4.)
                    if u1 - u0 < .02 or (side == 0 and j == 2 and any(p - .16 < (u0 + u1) / 2 < p + .16 for p in (.5, 3.5))): continue
                    bx(b, f, u0 + .003, u1 - .003, v0 + .003, v1 - .003, -.075, -.004 - r.uniform(0, .003), BRICKFACE, s("br", side, k, i), r=.005, wet=.12 * (j < 1), moss=.10 * (j < 2), grime=.45)
    bx(b, FR, .02, 3.98, .01, .79, -TW + .05, -.030, GRIT, 3, r=0, grime=1.)
    for x in (.5, 3.5): I(b, x - .165, x + .165, .315, .505, -.030, .004, s("ag", x), r=.005); [I(b, u - .011, u + .011, .34, .48, .0035, .010, s("ag", x, u), "v") for u in np.linspace(x - .125, x + .125, 7)]
    bx(b, FR, .0015, 3.9985, .797, z0, -TW - .02, .055, LIME, s("sl"), hewn=True, r=.014, amp=.003, chips=.012, moss=.15, grime=.4)
    for i, x in enumerate(IW["ps"]):                       # H-posts with cast feet, riveted plates at the head
        w_ = .045 if i in (0, 4) else .055; a, c = max(x - w_, .0008), min(x + w_, 3.9992)
        I(b, a, c, z0 - .002, WH - .02, -.040, -.028, s("pf", i), "v"); I(b, a, c, z0 - .002, WH - .02, -.132, -.120, s("pb", i), "v"); I(b, x - .006, x + .006, z0 - .002, WH - .02, -.121, -.039, s("pw", i), "v"); I(b, a - (.0 if i in (0, 4) else .02), c + (.0 if i in (0, 4) else .02), z0 - .002, z0 + .045, -.142, -.018, s("ft", i), r=.006); [bolt(b, W(x + q, v, -.0285), (0, -1, 0), .009, s("rv", i, q, v), GIRON) for q in (-.028, .028) for v in (z1 - .09, z1 - .03, 1.02)]
    for v0, v1, w0, w1 in ((z1, z1 + .014, -.142, -.016), (WH - .016, WH, -.148, -.012), (z1 + .013, WH - .015, -.086, -.074)): I(b, .0008, 3.9992, v0, v1, w0, w1, s("hd", v0))      # riveted head beam
    rivets(b, [W(x, v, -.0745) for x in np.arange(.10, 3.95, .16) for v in (z1 + .040, WH - .042)], (0, -1, 0), s("hr"), .007); [I(b, x - .010, x + .010, z1 + .013, WH - .015, -.120, -.036, s("st", x), "v") for x in (.5, 1., 1.5, 2., 2.5, 3., 3.5)]
    for i, (a, c) in enumerate(_iw_bays()):                # frames; the two middle bays have an arched head
        for p, q, v0, v1, g in ((a - .012, a + .022, z0 - .002, z1 + .002, "v"), (c - .022, c + .012, z0 - .002, z1 + .002, "v"), (a, c, z0 - .002, z0 + .034, "u"), (a, c, z1 - .034, z1 + .002, "u"), (a, c, 1.955, 1.985, "u")): I(b, p, q, v0, v1, -.098, -.062, s("fr", i, p, v0), g)
        mid = (a + c) / 2; [I(b, u - .009, u + .009, z0 + .03, 1.957, -.092, -.068, s("mu", i, u), "v") for u in (a + (c - a) / 3, a + 2 * (c - a) / 3)] if i in (0, 3) else None; [I(b, a, c, v - .009, v + .009, -.092, -.068, s("tr", i, v)) for v in (1.255, 1.605)] if i in (0, 3) else None
        t = np.linspace(math.pi, 0, 15); R_ = (c - a) / 2 - .02; tube(b, [W(mid + R_ * math.cos(q), 1.985 + min(R_, .38) * math.sin(q) * 1.0, -.080) for q in t], .010, GIRON, 7, s("ar", i)); [rod(b, W(mid + u, 1.98, -.080), W(mid + u, 1.985 + .38 * math.sqrt(max(1 - (u / R_) ** 2, 0)), -.080), .008, GIRON, 7, 7) for u in (-.15, .15)]; ring(b, W(mid, 2.54, -.080), .085, .009, (0, 1, 0), GIRON, s("rg", i), 20, 7); [rod(b, W(mid + q * .086, 2.54, -.080), W(mid + q * (R_ + .0), 2.54, -.080), .007, GIRON, 6, 6) for q in (-1, 1)]
    ctx.hbox(0, 4., 0, TW, 0, z0); ctx.hbox(0, 4., .02, .145, z1, 3.); [ctx.hbox(max(x - .06, 0), min(x + .06, 4.), .03, .14, z0, z1) for x in IW["ps"]]
    return done(ctx, module=(4., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC4 + [("sash_left", (_iw_bays()[1][0] + .024, .080, z0 + .036), (0, 0, 1)), ("sash_right", (_iw_bays()[2][0] + .024, .080, z0 + .036), (0, 0, 1)), ("glass", (0, 0, 0), (0, 1, 0))], view=dict(az=-60), close=dict(at=(1.5, 0, 2.2), az=-58, pitch=2, dist=2.4), notes="Window wall for workshops and winter gardens after the owner's pictures: green iron posts and riveted head beam on a brick sill wall, four bays of 1.00 m with arched bars in the top lights. The two middle bays take the opening sash of this row, the panes are a mesh of their own.")
def iron_window_glass(seed):
    ctx = Ctx(seed); b = ctx.b; z0, z1 = IW["z0"], IW["z1"]
    for i, (a, c) in enumerate(_iw_bays()):
        for v0, v1 in (((z0 + .030, 1.959),) if i in (0, 3) else ()) + ((1.981, z1 - .030),): T(b, a + .018, c - .018, v0, v1, -.0820, -.0780, GLASS, key_seed(seed, i, v0), "v", FR, r=.0008, wear=0)
    ctx.hbox(.06, 3.94, .076, .084, z0, z1); return done(ctx, module=None, pivot="same origin as IronWindowWall_4m", connections=[], view=dict(az=-60), close=dict(at=(.6, 0, 1.8), az=-58, pitch=2, dist=2.), notes="Fixed panes of the window wall. Translucent material; place at the origin of the wall.")
def iron_sash(seed):
    """Side-hung iron sash of the middle bays."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); a, c = _iw_bays()[1]; w = c - a - .050; h = 1.955 - (IW["z0"] + .036) - .004; f = (np.zeros(3), FR[1])
    for p, q, v0, v1, g in ((0, .026, 0, h, "v"), (w - .026, w, 0, h, "v"), (.02, w - .02, 0, .030, "u"), (.02, w - .02, h - .028, h, "u")): I(b, p, q, v0, v1, -.014, .014, s(p, v0), g, f)
    for u in (w / 3, 2 * w / 3): I(b, u - .008, u + .008, .026, h - .026, -.010, .010, s("m", u), "v", f)
    for v in (h / 3, 2 * h / 3): I(b, .022, w - .022, v - .008, v + .008, -.010, .010, s("t", v), "u", f)
    T(b, .018, w - .018, .022, h - .020, -.0022, .0022, GLASS, s("g"), "v", f, r=.0008, wear=0); I(b, w - .040, w - .010, h * .5 - .06, h * .5 + .06, .0135, .020, s("lp"), "v", f); tube(b, [P3(f, w - .025, h * .5, .018), P3(f, w - .025, h * .5, .045), P3(f, w - .030, h * .5 - .03, .052), P3(f, w - .030, h * .5 - .11, .050)], .0075, BRASS, 9, s("ha"))
    for z in (.16, h - .16): lathe(b, [(0, -.03), (.010, -.03), (.010, .03), (0, .03)], (-.004, 0, z), (0, 0, 1), 9, GIRON, s("hg", z))
    ctx.hbox(0, w, -.02, .02, 0, h); return done(ctx, module=None, pivot="hinge line on the left, lower edge", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.94), close=dict(at=(w * .6, 0, .55), az=-60, pitch=4, dist=1.1), notes="Glazed iron sash, 0.83 x 1.02 m, brass handle. Opens outwards by 0 to 90 degrees.")

# ---------------------------------------------------------------- 1228 doorway with sliding doors
DD = dict(x0=.88, x1=3.12, z1=2.42)
def door_slide(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); x0, x1, zh = DD["x0"], DD["x1"], DD["z1"]; H = WH; K = dict(r=.010, wear=.007, step=.35)
    for i, (a, c) in enumerate(((x0 - .16, x0), (x1, x1 + .16))): T(b, a, c, -.004, H - .158, -TW + .004, -.0015, TIMBER, s("po", i), "v", checks=3, **K)
    T(b, .0006, 3.9994, H - .16, H, -TW + .002, -.001, TIMBER, s("pl"), "u", checks=3, r=.008, wear=.004); T(b, x0 - .002, x1 + .002, zh, zh + .20, -TW + .008, -.012, TIMBER, s("li"), "u", checks=2, r=.008, wear=.005)
    for sg, x in ((1, x0), (-1, x1)): brace(b, FR, (x + sg * .002, zh - .42), (x + sg * .42, zh + .004), -.03 * sg, -.105, s("br", x), .085, .090)
    for a, c, k in ((.0008, .070, 0), (3.93, 3.9992, 1)): T(b, a, c, .10, H - .158, -TW + .006, -.036, TIMBER, s("es", k), "v", r=.007)
    for a, c, k in ((.0006, x0 - .158, 0), (x1 + .158, 3.9994, 1)):          # boarded sides
        T(b, a, c, -.004, .115, -TW + .004, -.036, TIMBER, s("si", k), "u", r=.007, moss=.08); T(b, a, c, 1.42, 1.52, -TW + .010, -.040, TIMBER, s("gi", k), "u", r=.006); boards(b, FR, a + .0002, c, -.004, H - .16, -.034, -.010, "v", s("bd", k), .15, .20, grime=.5); prism(b, [(a + .02, .0), (c - .01, .0), (c - .01, H - .17), (a + .02, H - .17)], mv(FR, w=-.0335), .005, TIMBER, 5, math.pi / 2, grime=.9)
    boards(b, FR, x0 - .020, x1 + .020, zh + .20, H - .158, -.034, -.012, "u", s("bt"), .10, .14, grime=.5); prism(b, [(x0 - .03, zh + .16), (x1 + .03, zh + .16), (x1 + .03, H - .15), (x0 - .03, H - .15)], mv(FR, w=-.0335), .005, TIMBER, 5, grime=.9)
    zr = zh + .115; I(b, -.0 + .010, 3.990, zr - .030, zr + .030, .058, .070, s("rl"), r=.004)                                                                          # flat iron rail on stand-off brackets
    for x in np.linspace(.18, 3.82, 7): I(b, x - .022, x + .022, zr - .052, zr + .052, -.010 if x0 - .16 < x < x1 + .16 else -.012, .006, s("bk", x), "v"); rod(b, W(x, zr, .003), W(x, zr, .060), .013, GIRON, s("sb", x), 9); bolt(b, W(x, zr, .0695), (0, -1, 0), .012, s("bb", x), GIRON)
    for x in (.030, 3.970): I(b, x - .018, x + .018, zr + .024, zr + .085, .050, .080, s("sp", x), "v", r=.005)                                                                      # stops
    q = [(-.004, H - .165), (.205, H - .270), (.205, H - .245), (-.004, H - .135)]; prism(b, ccw(q), (np.array([.0015, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), 3.997, TIMBER, s("hd"), 0., grime=.5); b.U[-1] = b.U[-1][..., ::-1]                                                        # board that keeps the rain off the rail
    for x in (.5, 1.5, 2.5, 3.5): prism(b, ccw([(.0, H - .345), (.0, H - .171), (.150, H - .246), (.150, H - .270)]), (np.array([x - .025, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), .05, TIMBER, s("hb", x), grime=.5)
    for x in (x0 - .055, x1 + .055): I(b, x - .035, x + .035, -.004, .075, .157, .165, s("gd", x), "v"); I(b, x - .035, x + .035, -.004, .006, .010, .160, s("gf", x))       # iron guides in front of the leaves, beside the opening
    ctx.hbox(0, x0, 0, TW, 0, 3.); ctx.hbox(x1, 4., 0, TW, 0, 3.); ctx.hbox(x0, x1, 0, TW, zh, 3.); ctx.hbox(0, 4., -.21, 0, H - .28, H - .14)
    return done(ctx, module=(4., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC4 + [("door", (2., 0, 0), (0, 1, 0)), ("leaf_left", (x0 - .03, -.064, zr + .032), (1, 0, 0)), ("leaf_right", (x1 + .03, -.064, zr + .032), (-1, 0, 0))], view=dict(az=-60), close=dict(at=(1.0, 0, 2.5), az=-56, pitch=0, dist=2.2), notes="Doorway for carts and boats, 4.00 m long, clear 2.24 x 2.42 m, with a green iron rail above it for the two sliding leaves of this row. When open they stand in front of the boarded sides; keep the wall beside it free for 0.35 m (each leaf is 1.16 m wide, the side is 0.88 m).")
def slide_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = (np.zeros(3), FR[1]); w, zt, zb = 1.155, -.085, -(DD["z1"] + .115 + .030) + .030
    boards(b, f, .10, w - .10, zb + .12, zt - .10, -.010, .012, "v", s("bd"), .13, .17, mat=P_SAGE, gap=.003); prism(b, [(.09, zb + .1), (w - .09, zb + .1), (w - .09, zt - .09), (.09, zt - .09)], mv(f, w=-.0095), .005, P_SAGE, 4, math.pi / 2, grime=.6)
    for a, c in ((0, .115), (w - .115, w)): T(b, a, c, zb, zt, -.020, .020, P_SAGE, s("st", a), "v", f, r=.006, wear=.005)
    for v0, v1 in ((zb, zb + .16), ((zb + zt) / 2 - .06, (zb + zt) / 2 + .06), (zt - .13, zt)): T(b, .113, w - .113, v0, v1, -.018, .0185, P_SAGE, s("rl", v0), "u", f, r=.006, wear=.004)
    m = (zb + zt) / 2
    for v0, v1, sg in ((zb + .16, m - .06, 1), (m + .06, zt - .13, 1)): ts(b, P3(f, .135, v0 + .035, .0145), P3(f, w - .135, v1 - .035, .0145), .105, .028 - .004, P_SAGE, s("d", v0), up=f[1][:, 2], r=.004)
    for x in (.23, w - .23):                               # hangers with a grooved wheel on the rail
        I(b, x - .022, x + .022, zt - .22, .055, .020, .028, s("hg", x), "v", f); I(b, x - .022, x + .022, zt - .22, .055, -.028 + .0, -.020, s("hh", x), "v", f) if False else None; [bolt(b, P3(f, x, v, .0275), f[1][:, 2], .010, s("b", x, v), GIRON) for v in (zt - .19, zt - .06)]; lathe(b, [(0, -.017), (.048, -.017), (.048, -.011), (.036, -.006), (.036, .006), (.048, .011), (.048, .017), (0, .017)], P3(f, x, .036, .000), f[1][:, 2], 22, GIRON, s("wh", x)); rod(b, P3(f, x, .036, -.020), P3(f, x, .036, .034), .009, IRON, 6, 9)
    x = w - .058; tube(b, [P3(f, x, m - .26, .018), P3(f, x, m - .26, .055), P3(f, x, m - .22, .070), P3(f, x, m + .02, .070), P3(f, x, m + .06, .055), P3(f, x, m + .06, .018)], .011, IRON, 9, s("hn"))
    ctx.hbox(0, w, -.03, .03, zb, zt); return done(ctx, module=None, pivot="lower left corner of the wheels' path: top edge of the rail, left edge of the leaf", connections=[("rail", (0, 0, 0), (1, 0, 0))], view=dict(az=-60, ground_z=zb - .01), close=dict(at=(.75, 0, -.35), az=-60, pitch=2, dist=1.5), notes="Left sliding leaf, 1.16 x 2.36 m, hangs from the rail on two wheels. Slides by -0.85 m to open. For the right leaf mirror it (scale X = -1) at leaf_right.")

# ---------------------------------------------------------------- 1229 whole gable
def gable_full(seed):
    """Gable over 4 m: rises to the ridge at x = 2; loft door in the middle and a hoist beam above it."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); top = lambda x: .75 * min(x, 4 - x); O, R = FR; dw, dh = .40, .98; xs = [.0]; r = np.random.default_rng(seed); ws = split_len(2 - dw, .135, .19, r); left = np.r_[0, np.cumsum(ws)]; cols = list(zip(left[:-1], left[1:])); cols += [(4 - c, 4 - a) for a, c in cols[::-1]]
    for i, (a, c) in enumerate(cols):                      # upright boards with battens, cut along the slope, with a saw-tooth foot over the storey below; the boards stand 10.2 to 10.6 mm behind the wall face, where no wall of the kit has a face at its head
        ta, tc = top(a) - .008, top(c) - .008; z0 = -.055; m = (a + c) / 2; q = [(a + .001, z0), (m, z0 - .045), (c - .001, z0), (c - .001, max(tc, z0 + .004)), (a + .001, max(ta, z0 + .004))]; prism(b, ccw(q), mv(FR, w=-.0102 - .2 * r.uniform(0, .002)), .022, TIMBER, s("bd", i), math.pi / 2, grime=.5 * r.uniform(.7, 1.3), moss=.05); [nail(b, W(m, z, -.0100), (0, -1, 0), .006, s("n", i, z)) for z in (.05, .55, 1.05) if z < min(ta, tc) - .06]
        if i and abs(a - 2) > dw - .02: t_ = top(a) - .02; (T(b, a - .021, a + .021, -.052, t_, -.0105, .010, TIMBER, s("bt", i), "v", r=.003, checks=0) if t_ > .05 else None)
    zo = [(-dw, dh + .02), (dw, dh + .02), (dw, top(2 - dw) - .008), (0, 1.492), (-dw, top(2 - dw) - .008)]; prism(b, ccw([(2 + x, z) for x, z in zo]), mv(FR, w=-.0105), .022, TIMBER, s("top"), math.pi / 2, grime=.5)      # board over the loft door
    for x0, x1, flip in ((.16, 2 - dw - .03, 0), (2 + dw + .03, 3.84, 1)): P_ = [(x0, .0), (x1, .0), (x1, top(x1) - .03), (x0, top(x0) - .03)]; prism(b, ccw(P_), mv(FR, w=-.0325), .005, TIMBER, 4, grime=.9)
    T(b, .165, 2 - dw - .001, -.004, .118, -TW + .006, -.038, TIMBER, s("s0"), "u", r=.007); T(b, 2 + dw + .001, 3.835, -.004, .118, -TW + .006, -.038, TIMBER, s("s1"), "u", r=.007); T(b, 2 - dw - .002, 2 + dw + .002, -.004, .050, -TW + .004, .030, TIMBER, s("s2"), "u", r=.008, wear=.006)
    for x, sg in ((2 - dw - .095, 1), (2 + dw, -1)): T(b, x, x + .095, .049, top(x if x < 2 else x + .095) - .115, -TW + .006, -.012, TIMBER, s("dp", x), "v", r=.007, wear=.005)
    T(b, 2 - dw, 2 + dw, dh, dh + .10, -TW + .008, -.034, TIMBER, s("dl"), "u", r=.006); [T(b, x - .035, x + .035, .116, top(x) - .10, -TW + .014, -.040, TIMBER, s("st", x), "v", r=.006) for x in (.72, 3.28)]
    for sg in (1, -1): ts(b, (2 - sg * 1.80, TW / 2 + .015, .75 * .20 - .080), (2 - sg * .0, TW / 2 + .015, 1.5 - .080), TW - .062, .115, TIMBER, s("ra", sg), up=(-sg * SN, 0, CS), r=.007, checks=1)
    T(b, 1.955, 2.045, 1.215, 1.335, -.60, .72, TIMBER, s("ho"), "w", r=.010, wear=.006, checks=2); T(b, 1.948, 2.052, 1.200, 1.345, .725 - .012, .735, IRON, s("hc"), r=.003, checks=0); ts(b, (2., -.012, 1.02), (2., -.42, 1.225), .060, .070, TIMBER, s("hs"), r=.006)                    # hoist beam with strut
    ring(b, (2., -.64, 1.165), .036, .009, (1, 0, 0), IRON, 6, 16, 8); rod(b, (2., -.64, 1.195), (2., -.64, 1.225), .010, IRON, 7, 8)
    [ctx.hulls.append([(x, y, z) for y in (-.02, TW) for x, z in q]) for q in ([(0, 0), (2 - dw, 0), (2 - dw, top(2 - dw)), (0, .02)], [(4, 0), (2 + dw, 0), (2 + dw, top(2 + dw)), (4, .02)], [(2 - dw, dh), (2 + dw, dh), (2 + dw, top(2 - dw)), (2, 1.5), (2 - dw, top(2 - dw))])]
    return done(ctx, module=(4., 0, 1.5), pivot="outer wall face, lower left corner, on the wall head", connections=[("eave_left", (0, 0, 0), (-1, 0, 0)), ("eave_right", (4, 0, 0), (1, 0, 0)), ("ridge", (2, 0, 1.5), (0, 0, 1)), ("foot", (2, 0, 0), (0, 0, -1)), ("loft_door", (2 - dw + .004, -.006, .052), (0, 0, 1)), ("hoist", (2., -.64, 1.13), (0, 0, -1))], view=dict(az=-60, ground_z=-1.2), close=dict(at=(2., 0, .8), az=-56, pitch=2, dist=2.4), notes="Whole gable over a house 4 m deep: loft door of 0.80 x 0.93 m, hoist beam with a ring for the tackle of the harbour sets. Same slope as GablePanel_2m; the boards end in points over the storey below.")
def loft_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = (np.zeros(3), FR[1]); w, h = .774, .922; boards(b, f, 0, w, 0, h, -.022, .0, "v", s("bd"), .14, .18, mat=P_SAGE)
    for z in (.16, h - .16): strap_hinge(b, f, .0, z, .55, .0005, s("h", z), .010, .038, 1, 4); T(b, .04, w - .04, z - .045, z + .045, -.046, -.0215, P_SAGE, s("l", z), "u", f, r=.004)
    ts(b, P3(f, .09, .215, -.034), P3(f, w - .09, h - .215, -.034), .070, .023, P_SAGE, s("d"), up=f[1][:, 2], r=.004); ring_pull(b, f, w - .065, h * .5, .0, 6, .032); ctx.hbox(0, w, -.005, .045, 0, h)
    return done(ctx, module=None, pivot="hinge line on the left, lower edge", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.3), close=dict(at=(.4, 0, .5), az=-60, pitch=4, dist=1.1), notes="Loft door, 0.77 x 0.92 m. Opens outwards by 0 to -100 degrees.")

# ---------------------------------------------------------------- 1230 wide corner with a bay window
DW = 4 * math.sqrt(2.); FG = (np.array([0, 4., 0.]), np.stack([(_h := math.sqrt(.5), -_h, 0), (0, 0, 1.), (-_h, -_h, 0)], 1)); BYH, BYT, BYD = 1.02, .56, .52; BZ = (.74, 2.30)     # bay: half width at the wall, half width in front, depth; sill and head
BPL = [(DW / 2 - BYH, 0.), (DW / 2 - BYT, BYD), (DW / 2 + BYT, BYD), (DW / 2 + BYH, 0.)]
def _bf(k):
    """Frame of bay face k (0 left, 1 front, 2 right): u along the face, v up, w outwards."""
    (u0, w0), (u1, w1) = BPL[k], BPL[k + 1]; O, R = FG; p, q = O + R @ np.array([u0, 0, w0]), O + R @ np.array([u1, 0, w1]); U = (q - p) / np.linalg.norm(q - p); return (p, np.stack([U, (0, 0, 1.), np.cross(U, (0, 0, 1.))], 1)), float(np.linalg.norm(q - p))
def _bay(seed):
    ctx = Ctx(seed); b = ctx.b; g = Buf(); s = lambda *k: key_seed(seed, *k); m = DW / 2; z0, z1 = BZ; o0, o1 = m - BYH - .06, m + BYH + .06
    framed(b, DW, WH, s("f"), (.98, o0 - .06, o1 + .06, DW - .98), ((.068, .922, 1.5), (1.038, o0 - .118, 1.5), (o1 + .118, DW - 1.038, 1.5), (DW - .922, DW - .068, 1.5), (o0 - .002, o1 + .002, 2.55)), braces=(((.10, 2.62), (.86, 1.552), .04), ((DW - .10, 2.62), (DW - .86, 1.552), -.04)), holes=((o0 - .02, o1 + .02, -.01, 2.50),), f=FG)
    for c, th in (((4.0325, .0785), math.radians(67.5)), ((.0785, 4.0325), math.radians(22.5))): q = np.array([math.cos(th), math.sin(th), 0]); tim(b, (WH + .004, .205, .215), (*c, WH / 2 - .002), np.stack([(0, 0, 1.), np.cross(q, (0, 0, 1.)), q], 1), TIMBER, s("po", th), r=.012, wear=.007, checks=3, step=.35, grime=.5)
    for k, (a, c) in enumerate(((m - 1.100, m - 1.029), (m + 1.029, m + 1.100))): T(b, a, c, -.002, 2.506, -.086, -.0125, TIMBER, s("jm", k), "v", FG, r=.008)          # jambs between the wall and the slanting bay posts
    pl = lambda e: [(BPL[0][0] - e * 1.1, -.10), (BPL[0][0] - e * 1.1, .0), (BPL[1][0] - e * .5, BPL[1][1] + e), (BPL[2][0] + e * .5, BPL[2][1] + e), (BPL[3][0] + e * 1.1, 0.), (BPL[3][0] + e * 1.1, -.10)]
    def slab(e, z, h, mat, sd): O, R = FG; prism(b, ccw([(u, -w) for u, w in pl(e)]), (O + np.array([0, 0, z + h]), np.stack([R[:, 0], -R[:, 2], (0, 0, 1.)], 1)), h, mat, sd, 0., grime=.45)
    slab(.045, -.004, .114, TIMBER, s("b0")); slab(-.075, .11, .02, TIMBER, s("fl")); slab(.060, z0 - .001, .052, TIMBER, s("si")); slab(.040, z1, .20, TIMBER, s("hd")); slab(.085, z1 + .20, .040, TIMBER, s("co"))
    for k in range(3):
        f, L = _bf(k)
        for a, c in ((-.036, .036), (L - .036, L + .036)): (T(b, a, c, .108, z0, -.072, .004, TIMBER, s("p", k, a), "v", f, r=.010), T(b, a, c, z0 + .049, z1 + .002, -.072, .004, TIMBER, s("q", k, a), "v", f, r=.010)) if (k == 1 or (k == 0 and a < 0) or (k == 2 and a > 0)) else None
        n = 3 if k == 1 else 2; e = (L - .072) / n; prism(b, [(.03, .10), (L - .03, .10), (L - .03, z0 + .004), (.03, z0 + .004)], mv(f, w=-.030), .024, TIMBER, s("bk", k), math.pi / 2, grime=.6)                   # panelled base
        T(b, .034, L - .034, .108, .195, -.031, -.004, P_SAGE, s("ba", k), "u", f); T(b, .034, L - .034, z0 - .085, z0, -.031, -.004, P_SAGE, s("bb", k), "u", f)
        for i in range(n + 1): x = .036 + i * e; T(b, max(x - .036, .034), min(x + .036, L - .034), .193, z0 - .083, -.031, -.0045, P_SAGE, s("bs", k, i), "v", f)
        if k == 1: [glazed(b, g, f, a, c, z0 + .050, z1 + .001, P_SAGE, s("gl", k, a), cols=2, rows=(.33, .66), w=-.012) for a, c in ((.036, L / 2 - .001), (L / 2 + .001, L - .036))]
        else: glazed(b, g, f, .036, L - .036, z0 + .050, z1 + .001, P_SAGE, s("gl", k), cols=2, rows=(.33, .66), w=-.012)
    e = .11; q = [(BPL[0][0] - e, 0.), (BPL[1][0] - e * .5, BYD + e), (BPL[2][0] + e * .5, BYD + e), (BPL[3][0] + e, 0.)]; O, R = FG; P = lambda u, w, z: O + R @ np.array([u, z, w]); ze, zt = z1 + .238, 2.86; tp = (m - .42, m + .42)      # little roof in lead with rolls on the hips
    for A_, B_, C_, D_ in ((P(*q[0], ze), P(*q[1], ze), P(tp[0], .02, zt), P(tp[0] - .30, .0, zt - .02)), (P(*q[1], ze), P(*q[2], ze), P(tp[1], .02, zt), P(tp[0], .02, zt)), (P(*q[2], ze), P(*q[3], ze), P(tp[1] + .30, 0., zt - .02), P(tp[1], .02, zt))):
        N_ = 9; sx, sy = np.meshgrid(np.linspace(0, 1, N_), np.linspace(0, 1, N_), indexing="ij"); V = (1 - sx)[..., None] * ((1 - sy)[..., None] * A_ + sy[..., None] * D_) + sx[..., None] * ((1 - sy)[..., None] * B_ + sy[..., None] * C_); nn = unit(np.cross(B_ - A_, D_ - A_)); V = V + nn * (.006 * fbm3(V.reshape(-1, 3) * 2.2, 5, 2)).reshape(N_, N_, 1); V2 = V - nn * .012
        i, j = np.meshgrid(np.arange(N_ - 1), np.arange(N_ - 1), indexing="ij"); i, j = i.ravel(), j.ravel(); I_ = lambda a, c: a * N_ + c; F1 = np.stack([I_(i, j), I_(i + 1, j), I_(i + 1, j + 1), I_(i, j + 1)], 1); F2 = F1[:, ::-1] + N_ * N_; rim = np.r_[[I_(k, 0) for k in range(N_)], [I_(N_ - 1, k) for k in range(1, N_)], [I_(k, N_ - 1) for k in range(N_ - 2, -1, -1)], [I_(0, k) for k in range(N_ - 2, 0, -1)]]; rn = np.roll(rim, -1); F3 = np.stack([rn, rim, rim + N_ * N_, rn + N_ * N_], 1); VV = np.r_[V.reshape(-1, 3), V2.reshape(-1, 3)]; FF = np.r_[F1, F2, F3]; uv = np.stack([VV[FF] @ unit(B_ - A_), VV[FF] @ unit(D_ - A_)], -1); C_l = np.c_[np.full(len(VV), .1), np.full(len(VV), .12), np.full(len(VV), .4), np.full(len(VV), .5)]; b.add(VV, FF, uv, C_l, LEAD)
    for p0, p1 in ((P(*q[1], ze), P(tp[0], .02, zt)), (P(*q[2], ze), P(tp[1], .02, zt))): rod(b, p0, p1, .017, LEAD, 7, 9)
    prism(b, ccw([(m - .74, 2.83), (m + .74, 2.83), (m + .74, 2.935), (m - .74, 2.935)]), mv(FG, w=.012), .014, LEAD, s("fl2"), grime=.3)
    ctx.hull(FG, 0, o0, 0, 3., -TW, 0); ctx.hull(FG, o1, DW, 0, 3., -TW, 0); ctx.hull(FG, o0, o1, 2.45, 3., -TW, 0)
    for z_, z__ in ((0, z0 + .05), (z0 + .05, z1), (z1, 2.86)): ctx.hulls.append([tuple(P(u, w, z)) for u, w in pl(.03) for z in (z_, z__)])
    return ctx, g
def corner_bay(seed): ctx, g = _bay(seed); return done(ctx, module=(4., 4., 3.), pivot="grid point of the outer corner that is cut off, floor level", connections=[("side_x", (4., 0, 0), (1, 0, 0)), ("side_y", (0, 4., 0), (0, 1, 0)), ("foot", (2, 2, 0), (0, 0, -1)), ("head", (2, 2, 3.), (0, 0, 1)), ("glass", (0, 0, 0), (-1, -1, 0))], view=dict(az=-128), close=dict(at=(1.65, 1.65, 1.5), az=-124, pitch=4, dist=3.), notes="Corner of a house cut off over 4 x 4 m, 5.66 m long: oak frame with plaster and a glazed bay window in the middle that looks down both streets. Walls along x start at x = 4, those along y at y = 4. The bay stands 0.52 m out; its collision is closed, nobody walks into it.")
def corner_bay_glass(seed): _, g = _bay(seed); ctx = Ctx(seed); ctx.b = g; ctx.hbox(1.2, 1.9, 1.2, 1.9, .8, 2.2); return done(ctx, module=None, pivot="same origin as AngledCorner_BayWindow", connections=[], view=dict(az=-128), close=dict(at=(1.65, 1.65, 1.5), az=-124, pitch=4, dist=2.2), notes="Panes of the bay window. Translucent material; place at the origin of the corner.")
def corner_bay_floor(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); c0 = 4.006; strip_boards(b, FL, [(3.994, c0 - 3.994), (3.994, 3.994), (c0 - 3.994, 3.994)], s("b"), .15, .21, -.034, .0, grime=.45, moss=.05); prism(b, ccw([(3.97, .07), (3.97, 3.97), (.07, 3.97)]), (np.array([0, 0, -.036]), FL[1]), .010, GRIT, 4, grime=1.)
    T(b, 3.885, 3.955, .14, 3.955, -.215, -.0345, TIMBER, s("r0"), "v", FL, r=.007); T(b, .14, 3.888, 3.885, 3.955, -.215, -.0345, TIMBER, s("r1"), "u", FL, r=.007); n = np.array([_h, _h]) * .060; ts(b, (.05 + n[0], 3.955 + n[1], -.124), (3.955 + n[0], .05 + n[1], -.124), .070, .180, TIMBER, s("r2"), r=.007)
    for q in (1.0, 1.95, 2.9): T(b, 4.09 - q, 3.888, q - .035, q + .035, -.195, -.0345, TIMBER, s("jo", q), "u", FL, r=.006) if q < 3.8 else None
    ctx.hulls.append([(x, y, z) for x, y in ((4., 0), (4., 4.), (0, 4.)) for z in (-.215, 0)]); return done(ctx, module=(4., 4., 3.), pivot="grid point of the cut-off corner, walking surface", connections=[("edge_x1", (4, 2, 0), (1, 0, 0)), ("edge_y1", (2, 4, 0), (0, 1, 0))], view=dict(az=-100, ground_z=-.6), close=dict(at=(2.6, 2.4, 0), az=-100, pitch=26, dist=2.6), notes="Triangular floor of 4 m behind the wide corner.")

# ---------------------------------------------------------------- 1231 veranda eave and roof with a skylight
def eave_veranda(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); vE = -6 * EX; RA = [q + k for k in (0, 2) for q in RAF]; tails = [x + .084 for x in RA]; roof_deck(b, RF, .0008, 3.9992, vE + .024, .000, s("d"), tails, rv=(vE + .022, .36)); shakes(b, RF, 0, 4., vE, 0, s("sh"))
    fE = (RF[0] + RF[1][:, 1] * vE, np.stack([RF[1][:, 0], RF[1][:, 2], -RF[1][:, 1]], 1)); T(b, .0008, 3.9992, -.014, .1420, -.024, .0, TIMBER, s("fa"), "u", fE, r=.005, wear=.004, checks=2, fix=tails); T(b, .0008, 3.9992, -.72, -.62, -.090, .0010, TIMBER, s("pu"), "u", RF, r=.008, checks=2)                                                      # eave board; purlin carried by the brackets
    zp = -.66 * SN - .085 * CS; yp = -(.67 * CS) + .045 * SN
    for x in (.334, 2.0, 3.666):                           # wall post, arm and a big curved strut
        T(b, x - .055, x + .055, -1.42, -.105, .0, .070, TIMBER, s("wp", x), "v", r=.009, wear=.005, fix=(-1.28, -.30)); [bolt(b, W(x, z, .0695), (0, -1, 0), .013, s("b", x, z)) for z in (-1.30, -.24)]
        T(b, x - .045, x + .045, -.575, -.475, .055, .62, TIMBER, s("am", x), "w", r=.008); lathe(b, [(0, -.018), (.030, -.012), (.036, .0), (.030, .012), (0, .018)], (x, -.625, -.525), (0, -1, 0), 10, TIMBER, s("ak", x)); sweep(b, curve((x, -.060, -1.24), (x, -.14, -.72), (x, -.545, -.560), 11), .075, .085, (1, 0, 0), TIMBER, s("st", x), .5, bevel=.12); T(b, x - .038, x + .038, -.478, zp - .002, .50, .575, TIMBER, s("kp", x), "v", r=.007)
    yg, zg = -1.128, -.700; xs = np.linspace(0, 4, 13); r = np.random.default_rng(seed); extr(b, np.c_[xs, 0 * xs + yg, zg + np.r_[0, r.normal(0, .0012, 11), 0]], gprof(), COPPER_DARK, s("gu"), .4, .08)                                                        # copper gutter
    for a in (.0, 1.31, 2.62, 3.955): gcollar(b, (a, yg, zg), (a + .045, yg, zg), s("gc", a))
    for x in tails: q = GR + .0045; a = np.linspace(math.pi, 2 * math.pi + .25, 9); sweep(b, [(x + .06, yg - q * math.cos(t) * -1 * -1, zg + q * math.sin(t)) for t in a], .024, .005, (1, 0, 0), IRON, s("gb", x), .7); sweep(b, [(x + .06, yg + q, zg), (x + .06, yg + q + .012, zg + .012), (x + .06, -1.050, zg + .012)], .024, .005, (1, 0, 0), IRON, s("gt", x), .7)
    ctx.hull(RF, 0, 4., vE, 0, 0, .17); [ctx.hbox(x - .055, x + .055, -.60, 0, -1.0, -.45) for x in (.334, 2.0, 3.666)]
    return done(ctx, module=(4., 0, 0), pivot="outer edge of the wall head, left end", connections=[("roof", (2, 0, 0), (0, .8, .6)), ("side_start", (0, -.5, -.375), (-1, 0, 0)), ("side_end", (4, -.5, -.375), (1, 0, 0)), ("gutter_start", (0, yg, zg), (-1, 0, 0)), ("gutter_end", (4, yg, zg), (1, 0, 0))], view=dict(az=-60, ground_z=-2.), close=dict(at=(.9, -.6, -.5), az=-50, pitch=-6, dist=2.2), notes="Deep eave for a shop front or a veranda: carries the roof 1.00 m out over 4.00 m of wall on three arms with big curved struts, copper gutter along the edge. Brackets reach 1.42 m down the wall; free height below the arms 2.4 m on a 3 m storey. The gutter has the section of the rainwater set in Batch_020, so its outlets and end caps fit.")
SKY = (1.40, 2.60, 3, 8)                                    # u0, u1, first and last course
def roof_sky(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); u0, u1 = SKY[:2]; v0, v1 = SKY[2] * EX, SKY[3] * EX; RA = [q + k for k in (0, 2) for q in RAF]
    for a, c, p, q, rf, rv in ((.0008, u0, .002, 2.498, (.335, 1.), None), (u1, 3.9992, .002, 2.498, (3., 3.665), None), (u0, u1, .002, v0, (1.665, 2.335), None), (u0, u1, v1, 2.498, (1.665, 2.335), None)): roof_deck(b, RF, a, c, p, q, s("d", a, p), rf, tongue=True, rv=rv)
    shakes(b, RF, 0, 4., 0, v0, s("s0")); shakes(b, RF, 0, 4., v1, 2.5, s("s1")); shakes(b, RF, 0, u0 - .045, v0, v1, s("s2"), ends=(True, False)); shakes(b, RF, u1 + .045, 4., v0, v1, s("s3"), ends=(False, True))
    for x in (u0 + .0, u1 - .0): sg = 1 if x > 2 else -1; T(b, *sorted((x, x + sg * .042)), v0 - .042, v1 + .042, .0, .245, TIMBER, s("kv", x), "v", RF, r=.005, checks=1)                                                                                                  # upstand round the opening
    for v, a, c in ((v0, v0 - .042, v0), (v1, v1, v1 + .042)): T(b, u0 + .0005, u1 - .0005, a, c, .0, .245, TIMBER, s("kh", v), "u", RF, r=.005, checks=1)
    for a, c, p, q in ((u0 - .16, u0 - .040, v0 - .06, v1 + .02), (u1 + .040, u1 + .16, v0 - .06, v1 + .02)): T(b, a, c, p, q, .172, .1765, LEAD, s("fs", a), "v", RF, r=.001, checks=0, wear=0)                                                              # lead soakers
    T(b, u0 - .16, u1 + .16, v0 - .20, v0 - .040, .176, .1805, LEAD, s("fa"), "u", RF, r=.001, checks=0, wear=0); T(b, u0 - .16, u1 + .16, v1 + .040, v1 + .13, .168, .1725, LEAD, s("fb"), "u", RF, r=.001, checks=0, wear=0)
    a, c, p, q = u0 - .062, u1 + .062, v0 - .070, v1 + .058
    for x0, x1, y0, y1, gr in ((a, a + .062, p, q, "v"), (c - .062, c, p, q, "v"), (a + .06, c - .06, p, p + .050, "u"), (a + .06, c - .06, q - .062, q, "u")): I(b, x0, x1, y0, y1, .246, .282, s("sf", x0, y0), gr, RF, r=.005)
    n = 4; e = (c - a - .124) / n; [I(b, a + .062 + e * k - .011, a + .062 + e * k + .011, p + .048, q - .060, .250, .284, s("sb", k), "v", RF) for k in range(1, n)]
    for k in range(n): T(b, a + .062 + e * k - .004, a + .062 + e * (k + 1) + .004, p + .040, q - .055, .2655, .2700, GLASS, s("gl", k), "v", RF, r=.0008, wear=0)
    for x in (a + .15, c - .15): rod(b, P3(RF, x - .04, q + .010, .262), P3(RF, x + .04, q + .010, .262), .012, GIRON, 6, 9)
    [T(b, .0008, 3.9992, v - .05, v + .05, -.095, .0010, TIMBER, s("pu", v), "u", RF, r=.008, checks=2) for v in (.50, 1.86)]
    ctx.hull(RF, 0, 4., 0, 2.5, 0, .17); ctx.hull(RF, a, c, p, q, .1, .28); return done(ctx, module=(4., G2, 1.5), pivot="outer edge of the wall head, left end", connections=[("eave", (2, 0, 0), (0, -.8, -.6)), ("ridge", (2, 2, 1.5), (0, .8, .6)), ("side_start", (0, 1, .75), (-1, 0, 0)), ("side_end", (4, 1, .75), (1, 0, 0))], view=dict(az=-60, ground_z=-1.5), close=dict(at=(2., .9, .8), az=-50, pitch=26, dist=2.4), notes="Roof panel of 4.00 m along the eave, 2.00 m deep, with a skylight of 1.20 x 1.04 m in green iron on a lead-flashed upstand. Takes the place of two RoofPanel_2m, the shakes run on.")

# ---------------------------------------------------------------- 1232 ridge with a glass lantern
def ridge_lantern(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); e = .0008; x0, x1 = .55, 3.45; hw, zk, zw, zr = .42, .115, .50, .80; T(b, e, 4 - e, -.255, -.040, -.050, .050, TIMBER, s("rb"), "u", r=.007, checks=3)
    for f, sg in ((RF, 1), (RB, -1)):
        g = (np.zeros(3), f[1]); A_ = lambda a, c: (a, c) if sg > 0 else (-c, -a)
        for a, c in ((e, x0), (x1, 4 - e)): u0, u1 = A_(a, c); prism(b, ccw([(-.002, .0), (-.105, .0), (-.105, .1165), (-.002 + .087, .1165)]), (g[1] @ np.array([u1, 0, 0]), np.stack([g[1][:, 1], g[1][:, 2], g[1][:, 0]], 1)), u1 - u0, TIMBER, s("fl", sg, a), grime=.8); T(b, u0, u1, -.250, .150 if sg > 0 else .128, .1900, .2140, TIMBER, s("cb", sg, a), "u", g, r=.006, wear=.005, checks=0)
        T(b, *A_(x0 - .10, x1 + .10), -.70, -.46, .1765, .1815, LEAD, s("ap", sg), "u", g, r=.001, checks=0, wear=0)
    t = np.linspace(0, 2 * np.pi, 11)[:-1]
    for a, c in ((e, x0 - .002), (x1 + .002, 4 - e)): loft_out(b, [np.c_[np.full(10, x), .047 * np.cos(t), .2945 + .040 * np.sin(t)] for x in (a, c)], TIMBER, s("ro", a), .5)
    zt = -.10
    for sg in (-1, 1):                                     # upstand, cut into the roof
        fs = (np.array([0, sg * hw, 0]), np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1)); T(b, x0, x1, -.42, zk, *sorted((-sg * .0, sg * -.045)), TIMBER, s("ku", sg), "u", fs, r=.005, checks=2)
        I(b, x0 - .02, x1 + .02, zk - .002, zk + .018, *sorted((sg * .055, -sg * .050)), s("ci", sg), f=fs); I(b, x0 - .03, x1 + .03, zw - .02, zw + .02, *sorted((sg * .045, -sg * .020)), s("ew", sg), f=fs)                                          # iron cill and eave rail
        n = 8; xs = np.linspace(x0 + .012, x1 - .012, n + 1)
        for k, x in enumerate(xs): I(b, x - .012, x + .012, zk + .016, zw - .018, *sorted((-sg * .030, sg * .008)), s("mu", sg, k), "v", fs)
        for k in range(n): T(b, xs[k] + .009, xs[k + 1] - .009, zk + .014, zw - .015, -.012 - .002, -.012 + .002, GLASS, s("gw", sg, k), "v", fs, r=.0008, wear=0) if sg < 0 else T(b, xs[k] + .009, xs[k + 1] - .009, zk + .014, zw - .015, .010, .014, GLASS, s("gw", sg, k), "v", fs, r=.0008, wear=0)
        d = np.array([0, -sg * (hw + .06), zr - zw]); L_ = np.linalg.norm(d); v = d / L_; w = np.array([0, sg * (zr - zw), hw + .06]) / L_; fr_ = (np.array([0, sg * (hw + .06), zw + .012]), np.stack([np.cross(v, w), v, w], 1)); q = lambda a, c: sorted((float(fr_[1][0, 0]) * a, float(fr_[1][0, 0]) * c))
        for k, x in enumerate(xs): I(b, *q(x - .012, x + .012), .01, L_ - .012, -.006, .024, s("rf", sg, k), "v", fr_)
        for k in range(n): T(b, *q(xs[k] + .009, xs[k + 1] - .009), .0, L_ - .016, .006, .010, GLASS, s("gr", sg, k), "v", fr_, r=.0008, wear=0)
    for x, dx in ((x0, -1), (x1, 1)):                      # ends: board below, glazed gable above
        fe = (np.array([x, 0, 0]), np.stack([(0, dx * 1., 0), (0, 0, 1.), (dx * 1., 0, 0)], 1)); prism(b, ccw([(-hw - .003, -.34), (0, -.02), (hw + .003, -.34), (hw + .003, zk), (-hw - .003, zk)]) if False else ccw([(-hw - .003, -.10), (hw + .003, -.10), (hw + .003, zk), (-hw - .003, zk)]), mv(fe, w=.0), .040, TIMBER, s("eb", x), 0., grime=.6); I(b, -hw - .05, hw + .05, zk - .002, zk + .018, -.030, .012, s("ec", x), f=fe); I(b, -hw - .05, hw + .05, zw - .018, zw + .018, -.024, .006, s("ee", x), f=fe)
        for u in (-hw + .012, -hw / 3, hw / 3, hw - .012): I(b, u - .012, u + .012, zk + .016, zw - .016, -.022, .004, s("em", x, u), "v", fe)
        prism(b, [(-hw + .01, zk + .014), (hw - .01, zk + .014), (hw - .01, zw - .01), (-hw + .01, zw - .01)], mv(fe, w=-.008), .004, GLASS, 5); prism(b, ccw([(-hw - .03, zw + .014), (hw + .03, zw + .014), (0, zr - .012)]), mv(fe, w=-.008), .004, GLASS, 6)
        for sg in (-1, 1): ts(b, P3(fe, sg * (hw + .055), zw + .012, -.008), P3(fe, 0, zr - .006, -.008), .030, .028, GIRON, s("er", x, sg), up=(0, 0, 1), checks=0, r=.003, wear=0)
        lathe(b, [(0, .0), (.030, .0), (.034, .012), (.016, .030), (.014, .055), (.036, .085), (.036, .100), (.014, .130), (.006, .19), (0, .20)], (x - dx * .010, 0, zr + .020), (0, 0, 1), 16, GIRON, s("fi", x))
    tube(b, [(x0 - .02, 0, zr + .004), (2., 0, zr + .004), (x1 + .02, 0, zr + .004)], .026, GIRON, 12, s("rr"))
    ctx.hulls.append([(x, y, z) for x in (0, 4.) for y, z in ((-.24, .0), (.24, .0), (.24, .10), (-.24, .10), (0, .33))]); ctx.hulls.append([(x, y, z) for x in (x0 - .03, x1 + .03) for y, z in ((-hw - .06, -.2), (hw + .06, -.2), (hw + .06, zw), (-hw - .06, zw), (0, zr + .03))])
    return done(ctx, module=(4., 0, 0), tiles=("x",), pivot="ridge line where the undersides of both roof planes meet", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0)), ("roof_front", (2, 0, 0), (0, -.8, -.6)), ("roof_back", (2, 0, 0), (0, .8, -.6))], view=dict(az=-52, ground_z=-1.4), close=dict(at=(.9, 0, .45), az=-44, pitch=8, dist=2.), notes="Four metres of ridge with a green iron lantern light, 2.9 m long and 0.84 m wide, for halls and workshops. The light falls through only where the boarding below is left out: put it over RoofPanel_2m for the look from outside, or leave a gap of 0.4 m at the ridge. Ends like RidgeJoint_2m.")

# ---------------------------------------------------------------- 1233 wide stair
def stair_wide(seed):
    """Two metres wide: stone cheeks, oak treads on three strings, closed risers, a green iron rail in the middle and on both cheeks."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); n = 9; g, h = 2. / n, 1.5 / n; CW = .24; r = np.random.default_rng(seed)
    for x0, x1 in ((.0, CW), (2 - CW, 2.)):                # cheeks: stepped courses of dressed stone with a sloping cap
        for j in range(5):
            z0, z1 = j * .30 - .0, (j + 1) * .30; ya = max(z0 / .75 + .0, .02); y = ya
            if j: prism(b, [(ya - .272, z0 + .004), (ya - .001, z0 + .004), (ya - .001, z0 + .206)], sf(x1 - .009), CW - .018, LIME, s('wd', x0, j), grime=.5)      # wedge stone cut to the slope
            for i, l_ in enumerate(split_len(1.996 - ya, .34, .60, r)): bx(b, FL, x0 + .004, x1 - .004, y + .003, y + l_ - .003, z0 + .003 - (.12 if j == 0 else 0), z1 - .003, LIME, s("ck", x0, j, i), hewn=True, r=.018, amp=.005, chips=.014, moss=.2 * (j < 2), wet=.1 * (j < 1), grime=.45); y += l_
        prism(b, ccw([(.05, -.10), (1.975, -.10), (1.975, 1.485), (1.62, 1.485), (.05, .27)]), sf(x1 - .023), CW - .046, GRIT, s('core', x0), grime=.6)      # mortar bed: no light through the joints
        sx = 1 if x0 < 1 else -1; fc = (np.array([(x0 + x1) / 2 + sx * .018, 0, .335]), np.stack([(1., 0, 0), (0, .8, .6), (0, -.6, .8)], 1)); q = -.02
        for i, l_ in enumerate((.86, .84, .82)): bx(b, fc, -CW / 2 - .018, CW / 2 + .018, q + .003, min(q + l_ - .003, 2.05), -.10, .0, LIME, s("cc", x0, i), hewn=True, r=.018, amp=.004, chips=.012, moss=.15, grime=.4) if q < 1.9 else None; q += l_
        hew(b, (CW + .024, .34, .52), ((x0 + x1) / 2 + sx * .014, .11, .20), I3, LIME, s("np", x0), r=.022, amp=.005, chips=.016, moss=.2, wet=.1); hew(b, (CW + .044, .40, .075), ((x0 + x1) / 2 + sx * .024, .11, .495), I3, LIME, s("nc", x0), r=.022, amp=.004, chips=.014, moss=.15)      # newel stones at the foot
    L = lambda y: .75 * y
    for x in (CW + .001, .955, 2 - CW - .091): prism(b, ccw([(.004, .0), (.30, .0), (1.998, L(1.70)), (1.998, 1.5 - .042), (.004, h - .044)]), sf(x + .090), .090, TIMBER, s("st", x), -math.atan2(3, 4), grime=.6)
    for k in range(n):
        z = (k + 1) * h; y0 = k * g - .030; y1 = min((k + 1) * g + .008, 1.9985)
        for a, c, m in ((y0, (y0 + y1) / 2 - .001, 0), ((y0 + y1) / 2 + .001, y1, 1)): T(b, CW + .002, 2 - CW - .002, z - .042, z - (.0008 if k == n - 1 else r.uniform(0, .001)), -c, -a, TIMBER, s("tr", k, m), "u", r=.008, wear=.008, checks=1, shade=.42 + .12 * ((k + m) % 2))
        T(b, CW + .002, 2 - CW - .002, z - h + (.0 if k else .002), z - .041, -(k * g + .022), -k * g, TIMBER, s("ri", k), "u", r=.003, checks=0)                                                      # riser
        prism(b, [(q_ * .0 + yy, zz) for q_, yy, zz in ((0, k * g + .024, z - h - .045), (0, (k + 1) * g + .02, z - h - .045), (0, (k + 1) * g + .02, z - .040), (0, k * g + .024, z - .040))], sf(1.044 - .003), .084, TIMBER, s("fz", k), grime=.7) if k < n - 1 else None
    y0, y1 = .06, 1.94                                     # middle rail on three standards; rails on the cheeks
    for x, zb in ((1.0, lambda y: math.floor(y / g + .15) * h + h), (CW / 2, lambda y: min(L(y) + .335, 1.494) if y > .28 else .53), (2 - CW / 2, lambda y: min(L(y) + .335, 1.494) if y > .28 else .53)):
        tp = 1.02 if x == 1. else 1.05
        for y in (.11, 1.0, 1.90): lathe(b, [(0, -.004), (.038, -.004), (.038, .010), (.020, .020), (0, .020)], (x, y, zb(y)), (0, 0, 1), 12, GIRON, s("fl", x, y)); rod(b, (x, y, zb(y)), (x, y, L(y) + h + tp - .02), .015, GIRON, s("sd", x, y), 10); lathe(b, [(0, -.030), (.022, -.022), (.030, 0), (.022, .022), (0, .030)], (x, y, L(y) + h + tp - .01), (0, 0, 1), 12, GIRON, s("bl", x, y))
        q = lambda y, d: (x, y, L(y) + h + tp - .01 + d); tube(b, [q(.02, -.10), q(.02, -.02), q(.06, 0.), q(1., 0.), q(1.94, 0.), q(1.98, -.02), q(1.98, -.10)], .019, GIRON, 12, s("hr", x)); tube(b, [q(.11, -.46), q(1., -.46), q(1.90, -.46)], .011, GIRON, 8, s("mr", x))
    [ctx.hbox(x0, x1, .0, .30, 0, .55) for x0, x1 in ((0, CW), (2 - CW, 2.))]; ctx.hulls.append([(x, y, z) for x in (CW, 2 - CW) for y, z in ((0, 0), (0, h * .5), (2., 1.5 - .001), (2., 0))]); [ctx.hulls.append([(x, y, z) for x in q for y, z in ((0, -.1), (2., -.1), (2., 1.84), (0, .34))]) for q in ((0, CW), (2 - CW, 2.))]; [ctx.hulls.append([(x + d, y, L(y) + z) for d in (-.025, .025) for y in (.02, 1.98) for z in (.2, 1.18)]) for x in (CW / 2, 1.0, 2 - CW / 2)]
    return done(ctx, module=(G2, G2, 1.5), pivot="left end of the foot, lower floor", connections=[("foot", (1, 0, 0), (0, -1, 0)), ("top", (1, 2, 1.5), (0, 1, 0))], view=dict(az=-50), close=dict(at=(1., .5, .7), az=-58, pitch=18, dist=2.6), notes="Stair for public buildings and landings, 2.00 m wide with a rail in the middle: two lanes of 0.76 m between stone cheeks, half a storey (1.50 m) over one grid square, nine steps of 0.167 m like StairModule_2m. Two in line with a landing make a whole storey.")

def stair_base(seed):
    """Block under a second wide flight: 2 x 2 x 1.5 m of coursed stone with a passage under a round arch."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); zs = np.r_[-.12, .30, .60, .88, 1.12, 1.325, 1.4985]; e = .012; R_, cz, rg = .60, .52, .20; Ro = R_ + rg; xw = lambda z: Ro if z <= cz else max(.14, math.sqrt(max(Ro ** 2 - (z - cz) ** 2, 0)))
    fs = [(np.array([2. - e, 0, 0]), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)), (np.array([e, 2., 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1))]
    for k, f in enumerate(fs):
        for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
            if z0 > cz + Ro - .02: L = list(split_len(1.996, .30, .56, np.random.default_rng(s("t", k, j)))); [bx(b, f, .002 + sum(L[:i]) + .003, .002 + sum(L[:i + 1]) - .003, z0 + .003, z1 - .003, -.20, -.004, LIME, s("tb", k, j, i), hewn=True, r=.018, amp=.005, chips=.014, moss=.08, grime=.45) for i in range(len(L))]; continue
            l, r_ = 1. - xw(z0), 1. + xw(z0); cut_stone(b, f, .002, .002, l, 1. - xw(z1), z0, z1, -.20, -.006, s("l", k, j), moss=.2 * (j < 2)); cut_stone(b, f, r_, 1. + xw(z1), 1.998, 1.998, z0, z1, -.20, -.006, s("r", k, j), moss=.2 * (j < 2))
        voussoirs(b, f, 1., cz, R_, Ro - .004, 0, math.pi, 11, -.20, .008, s("v", k)); [bx(b, f, a + .003, c - .003, z0 + .002, z1 - .003, -.20, .006, LIME, s("jb", k, a, z0), hewn=True, r=.016, amp=.005, chips=.014, moss=.25, wet=.12, grime=.45) for a, c in ((1 - Ro, 1 - R_), (1 + R_, 1 + Ro)) for z0, z1 in ((-.12, .20), (.20, cz))]
    q = np.linspace(0, math.pi, 13); fm = fs[0]            # stone lining of the passage, three to five stones deep, on a bed of mortar
    ring = lambda a, c, r0, r1: ccw([(1 + r0 * math.cos(a), cz + r0 * math.sin(a)), (1 + r1 * math.cos(a), cz + r1 * math.sin(a)), (1 + r1 * math.cos(c), cz + r1 * math.sin(c)), (1 + r0 * math.cos(c), cz + r0 * math.sin(c))])
    def lengths(*k): L = split_len(1.596, .28, .52, np.random.default_rng(s("ll", *k))); return [(-.19 - sum(L[:i]), l) for i, l in enumerate(L)]
    for i, (a, c) in enumerate(zip(q[:-1], q[1:])):
        g_ = .0035 / R_; prism(b, ring(a, c, R_ + .022, Ro - .05), mv(fm, w=-.19), 1.596, GRIT, s("vm"), grime=.9)
        for j, (w_, l_) in enumerate(lengths("v", i)): prism(b, ring(a + g_, c - g_, R_ + .006 + .005 * (s("vj", i, j) % 100) / 100, Ro - .06), mv(fm, w=w_ - .003), l_ - .006, LIME, s("vl", i, j), grime=.6, moss=.1)
    for sd, (u0, u1) in enumerate(((1 - R_ - .06, 1 - R_ - .022), (1 + R_ + .022, 1 + R_ + .06))):
        prism(b, [(u0, -.12), (u1, -.12), (u1, cz + .004), (u0, cz + .004)], mv(fm, w=-.19), 1.596, GRIT, s("wm"), grime=.9)
        for r_, (z0, z1) in enumerate(((-.12, .18), (.18, cz))):
            for j, (w_, l_) in enumerate(lengths("w", sd, r_)): x0, x1 = (1 - R_ - .055, 1 - R_ - .006) if sd == 0 else (1 + R_ + .006, 1 + R_ + .055); prism(b, [(x0, z0 + .003), (x1, z0 + .003), (x1, z1 - .003), (x0, z1 - .003)], mv(fm, w=w_ - .003), l_ - .006, LIME, s("wl", sd, r_, j), grime=.6, moss=.25)
    for k, f in enumerate(((np.array([0, e, 0.]), FR[1]), (np.array([2., 2. - e, 0]), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1)))): [bx(b, f, u + .003, u + l_ - .003, z0 + .003, z1 - .003, -.20, -.004, LIME, s("fb", k, j, i), hewn=True, r=.018, amp=.005, chips=.014, moss=.15 * (j < 2), grime=.45) for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])) for u, l_, i in (lambda L: [(.215 + sum(L[:i]), L[i], i) for i in range(len(L))])(list(split_len(1.570, .30, .56, np.random.default_rng(s("w", k, j)))))]
    g = .03; [bx(b, FL, .02, 1.98, *yy, -.10, 1.47, GRIT, 3, r=0, grime=1.) for yy in ((g, 1 - Ro + .03), (1 + Ro - .03, 2 - g))]; bx(b, FL, .023, 1.977, .1, 1.9, cz + Ro - .02, 1.480, GRIT, 3, r=0, grime=1.)
    for i, (a, c) in enumerate(zip(q[:-1], q[1:])): z_ = cz + (Ro - .055) * min(math.sin(a), math.sin(c)); u0, u1 = sorted((1 + Ro * math.cos(a), 1 + Ro * math.cos(c))); bx(b, FL, .025, 1.975, u0, u1, z_, 1.475, GRIT, 3, r=0, grime=1.)
    b.deform(lambda V: np.c_[V[:, 0], np.clip(V[:, 1], .0006, 1.9994), np.minimum(V[:, 2], 1.4995)])      # flush with the next module and with the flight on top
    ctx.hbox(0, 2., 0, 1 - R_, -.1, 1.5); ctx.hbox(0, 2., 1 + R_, 2., -.1, 1.5); ctx.hbox(0, 2., 1 - R_, 1 + R_, cz + R_, 1.5); [ctx.hulls.append([(x, 1 + sg * R_, z) for x in (0, 2.) for z in (cz + .25, cz + R_ + .02)] + [(x, 1 + sg * .22, cz + R_ + .02) for x in (0, 2.)]) for sg in (-1, 1)]
    return done(ctx, module=(G2, G2, 1.5), pivot="left end of the foot, ground level", connections=[("flight", (1, 0, 1.5), (0, 1, 0)), ("side_x0", (0, 1, 0), (-1, 0, 0)), ("side_x1", (2, 1, 0), (1, 0, 0))], view=dict(az=-20, ground_z=0.), close=dict(at=(2., 1., .8), az=-22, pitch=4, dist=1.9), notes="Goes under the second StairModule_Wide_2m of a flight that climbs a whole storey: a stone block of 2 x 2 x 1.5 m with a passage of 1.20 m width and 1.12 m height through it, for storage, a dog or a drain. Put the flight on top at z = 1.50.")

# ---------------------------------------------------------------- 1234 gallery on cast posts
GD = 2.0
def gallery(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); D = GD; boards(b, FL, .0008, 3.9992, -D + .035, -.002, -.040, .0, "v", s("bd"), .13, .18, gap=.004, grime=.55, moss=.06); bx(b, FL, .002, 3.998, -D + .04, -.004, -.052, -.041, TIMBER, 3, r=0, grime=1.)
    yb = -D + .16; px = (.0, 2.0, 4.0)
    for y in (yb, -.055): ibar(b, (.0008, y, -.140), (3.9992, y, -.140), (0, 1, 0), .176, .09, s("lb", y))                                                                                        # long beams, at the wall on brackets
    for x in np.linspace(.045, 3.955, 6): ibar(b, (x, -.10, -.115), (x, yb + .045, -.115), (1, 0, 0), .126, .06, s("cb", x))
    I(b, .0008, 3.9992, -.150, .012, D - .034, D - .022, s("fa")); I(b, .0008, 3.9992, .004, .014, D - .060, D - .012, s("fb"), r=.004)                                                             # edge plate
    for x in (2.0,): pass
    for x in (.0, 2.0):                                    # cast posts with arched brackets; the post at x = 4 belongs to the next piece
        cast_post(b, x, yb, -3.0, 2.772, s("cp", x), .050)
        for sg in ((1, -1) if x else (1,)):
            a = np.linspace(0, np.pi / 2, 12); tube(b, np.c_[x + sg * (.055 + .74 * (1 - np.cos(a))), np.full(12, yb), -1.02 + .775 * np.sin(a)], .015, GIRON, 9, s("ar", x, sg)); ring(b, (x + sg * .20, yb, -.375), .115, .009, (0, 1, 0), GIRON, s("rg", x, sg), 20, 7); ring(b, (x + sg * .40, yb, -.300), .055, .007, (0, 1, 0), GIRON, s("rh", x, sg), 16, 6)
    a = np.linspace(0, np.pi / 2, 12); tube(b, np.c_[4. - (.055 + .74 * (1 - np.cos(a))), np.full(12, yb), -1.02 + .775 * np.sin(a)], .015, GIRON, 9, s("ar4")); ring(b, (3.80, yb, -.375), .115, .009, (0, 1, 0), GIRON, s("rg4"), 20, 7); ring(b, (3.60, yb, -.300), .055, .007, (0, 1, 0), GIRON, s("rh4"), 16, 6)
    f = (np.array([0, -D + .035, 0.]), FR[1])
    for k, (a, c) in enumerate(((.045, 1.955), (2.045, 3.999))): iron_rail(b, f, a, c, s("r", k), h=1.05, z=.012)
    for x in (.0, 2.0): I(b, x - .024 if x else .0008, x + .024, .010, 1.12, -.024, .024, s("rp", x), "v", f, r=.004) if x else I(b, .0008, .046, .010, 1.12, -.024, .024, s("rp", x), "v", f, r=.004); lathe(b, [(0, 0), (.024, 0), (.020, .010), (.036, .038), (.030, .062), (0, .078)], P3(f, x if x else .024, 1.118, 0), (0, 0, 1), 14, GIRON, s("kn", x))
    for x in (.5, 2., 3.5): T(b, x - .055, x + .055, -.60, -.052, .0, .012, GIRON, s("wp", x), "v", r=.003, checks=0); prism(b, ccw([(.010, -.235), (.10, -.235), (.10, -.250), (.010, -.52)]), (np.array([x - .006, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), .012, GIRON, s("wb", x)); [bolt(b, W(x + q, z, .0115), (0, -1, 0), .011, 6, GIRON) for z in (-.56, -.28) for q in (-.035, .035)]
    ctx.hbox(0, 4., -D, 0, -.23, 0); ctx.hbox(0, 4., -D + .01, -D + .06, 0, 1.08); [ctx.hbox(max(x - .07, -.07), x + .07, yb - .07, yb + .07, -3., -.2) for x in (.0, 2.)]
    return done(ctx, module=(4., 0, 3.), tiles=("x",), pivot="wall face at the grid point, walking surface level with the floor behind", connections=[("wall", (2, 0, 0), (0, 1, 0)), ("side_start", (0, -1., 0), (-1, 0, 0)), ("side_end", (4, -1., 0), (1, 0, 0)), ("post_start", (0, yb, -3.), (0, 0, -1)), ("post_end", (4, yb, -3.), (0, 0, -1))], view=dict(az=-55, ground_z=-3.), close=dict(at=(1.6, -2., -.2), az=-52, pitch=2, dist=3.), notes="Gallery in front of an upper storey, 4.00 m long, 2.00 m deep, on green cast posts with arched brackets, after the winter garden in the owner's pictures. Makes a covered way below: 2.77 m clear under the beams, 2.0 m at the feet of the arches. Repeats along the wall; close the ends with GalleryEnd and set one GalleryPost at the last end.")
def gallery_end(seed):
    ctx = Ctx(seed); b = ctx.b; f = (np.array([.022, -.004, 0.]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)); iron_rail(b, f, .0, GD - .055, key_seed(seed, "r"), h=1.05, z=.012); I(b, .0, .010, .01, 1.06, -.03, .03, 4, "v", f); ctx.hbox(0, .045, -GD, 0, 0, 1.08)
    return done(ctx, module=None, pivot="wall face at the end of the gallery, walking surface", connections=[], view=dict(az=-40, ground_z=0.), close=dict(at=(.02, -1., .6), az=-30, pitch=8, dist=2.), notes="End rail of the gallery, stands inside the grid line. At the right end turn it by mirroring (scale X = -1).")
def gallery_post(seed):
    ctx = Ctx(seed); b = ctx.b; cast_post(b, 0, 0, 0, 2.772, seed, .050); I(b, -.046, -.0008, 2.752, 4.12, -.024, .024, 5, "v", (np.array([0, -.125, 0.]), FR[1]), r=.004); I(b, -.045, .045, -.02, .148, 2.750, 2.7705, 8, "v", (np.array([0, 0, 0.]), np.stack([(-1., 0, 0), (0, -1., 0), (0, 0, 1.)], 1)), r=.003); lathe(b, [(0, 0), (.024, 0), (.020, .010), (.036, .038), (.030, .062), (0, .078)], (-.024, -.125, 4.118), (0, 0, 1), 14, GIRON, 6)
    ctx.hbox(-.07, .07, -.07, .07, 0, 2.8); return done(ctx, module=None, pivot="foot of the post", connections=[], view=dict(az=-55, ground_z=0.), close=dict(at=(0, 0, 2.6), az=-50, pitch=4, dist=1.2), notes="Last post of a row of galleries with its rail post; place it at post_end.")

# ---------------------------------------------------------------- 1235 wattle fence
def fence_wattle(seed):
    """Field fence: cleft posts, woven rods, a top rail and two raking stays at the back."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); H = 1.16; vx = np.linspace(0, 4, 17)
    for i, x in enumerate(vx[:-1]):
        big = i % 4 == 0; R_ = .052 if big else .021; z1 = 1.30 if big else H + r.uniform(.02, .10); lean = r.normal(0, .006, 2) if i else (0, 0); tube(b, [(x, 0, -.45 if big else -.25), (x + lean[0] * .3, lean[1] * .3, .3), (x + lean[0], lean[1], z1)], R_, TIMBER, 12 if big else 8, s("v", i), amp=.004 if big else .001, wet=.05, moss=.12, grime=.6)
        if big: lathe(b, [(0, -.004), (.050, -.004), (.043, .018), (.022, .032), (0, .036)], (x + lean[0], lean[1], z1), (0, 0, 1), 12, TIMBER, s("vc", i))
    z = .055; k = 0                                         # woven rods: each course runs the other way round the uprights
    while z < H - .03:
        d = r.uniform(.021, .031); t = np.linspace(0, 4, 65); amp = np.array([.038 if (int(round(q / .25)) % 4 == 0) else .022 for q in t]); amp = np.interp(t, vx, np.where(np.arange(17) % 4 == 0, .066, .034)); y = amp * np.cos(np.pi * t / .25) * (1 if k % 2 else -1); per = lambda q: np.sin(2 * np.pi * q / 4 + k) * .006 + np.sin(4 * np.pi * q / 4 + 2 * k) * .004
        tube(b, np.c_[t, y, z + per(t)], d / 2, TIMBER, 6, s("w", k), caps=True, moss=.10 * (z < .3), grime=.55, v_rep=None); z += d * .93; k += 1
    tube(b, [(0, .062, 1.225), (1., .066, 1.218), (2., .062, 1.226), (3., .058, 1.220), (4., .062, 1.225)], .030, TIMBER, 10, s("tr"), amp=0., moss=.1); [tube(b, [(x + dx, -.055, 1.225 + dz) for dx, dz in ((0, 0),)] + [(x, -.050, 1.235)], .006, ROPE, 6, s("lx", x)) if False else ring(b, (x, .035, 1.222), .078, .0075, (1, .15, .12), ROPE, s("ls", x), 18, 6) for x in (.0 + .012, 1., 2., 3.)]                                    # rail tied with cord
    for x in (1., 3.): ts(b, (x, .80, -.10), (x, .070, .98), .060, .060, TIMBER, s("sh", x), up=(1, 0, 0), r=.014, checks=1, moss=.15); tube(b, [(x + .05, .74, -.25), (x + .05, .75, .16)], .024, TIMBER, 8, s("pg", x))
    ctx.hbox(-.05, 4., -.05, .09, -.1, 1.25); [ctx.hulls.append([(x + d, y, zz) for d in (-.035, .035) for y, zz in ((.05, .95), (.05, .85), (.80, -.10), (.86, 0.))]) for x in (1., 3.)]
    return done(ctx, module=(4., 0, 0), tiles=("x",), pivot="middle of the first post, ground level", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0))], view=dict(az=-60, ground_z=0.), close=dict(at=(1.2, 0, .8), az=-60, pitch=10, dist=1.8), notes="Field fence, 4.00 m long and 1.25 m high, woven from hazel rods between cleft posts: keeps sheep in and wind out. Two stays at the back. Ends with FenceSection_EndPost or runs into FenceSection_2m.")

# ---------------------------------------------------------------- 1236 yard wall with iron railing
def wall_rail(seed):
    """Two half piers at the ends, a low wall between them and a green railing; in the middle a niche pier with a small basin of planting."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); t = PT; HL = .74; HP = PH
    for a, c, top_, k in ((.0, .46, HP, 0), (3.54, 4., HP, 1), (1.66, 2.34, HP + .28, 2)):
        zs = np.r_[-.30, np.linspace(0, top_, 6 if k < 2 else 7)]
        for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
            n_ = 1 if j % 2 else 2; hole = k == 2 and .60 < (z0 + z1) / 2 < 1.38
            for i, (p, q) in enumerate(zip(np.linspace(a, c, n_ + 1)[:-1], np.linspace(a, c, n_ + 1)[1:])) if not hole else enumerate(((a, a + .14), (c - .14, c))):
                e0 = .004 if p > 0 else .001; bx(b, FL, p + e0, q - (.004 if q < 4 else .001), -t / 2, t / 2, z0 + .003, z1 - .003, LIME, s("pr", k, j, i), hewn=True, r=.020, amp=.006, chips=.016, moss=.18 * (j < 3), wet=.12 * (j < 2), grime=.45)
            if hole: bx(b, FL, a + .10, c - .10, t / 2 - .16, t / 2 - .004, z0 + .003, z1 - .003, LIME, s("pk", j), hewn=True, r=.016, amp=.005, chips=.012, moss=.1, grime=.55)
        bx(b, FL, a + .05, c - .05, -t / 2 + .05, t / 2 - .05, -.28, .55 if k == 2 else top_ - .02, GRIT, 3, r=0, grime=1.)
        e = .055; hew(b, (c - a + (2 * e if k == 2 else e), t + 2 * e, .10), ((a + c) / 2 + (0 if k == 2 else e / 2 if k == 0 else -e / 2), 0, top_ + .049), I3, LIME, s("cp", k), r=.024, amp=.005, chips=.016, moss=.25)      # caps
    prism(b, ccw([(-.40, 0), (.40, 0), (.34, .05), (.0, .17), (-.34, .05)]), (np.array([2., -t / 2 - .02, HP + .28 + .098]), FR[1]), t + .04, LIME, s("pd"), moss=.25, grime=.4)
    for a, c, k in ((.46, 1.66, 0), (2.34, 3.54, 1)):
        zs = np.array([-.30, -.02, .24, .49, HL]); q = Buf(); two_faced(q, c - a, HL + .3, t - .06, zs + .30, s("m", k), core=.05, moss=.20); q.xform(I3, (a, -t / 2 + .03, -.30)); b.merge(q); x = a
        for i, l_ in enumerate((.60, .60)): hew(b, (l_ - .006, t + .04, .105), (x + l_ / 2, 0, HL + .050), I3, LIME, s("cq", k, i), r=.022, amp=.005, chips=.016, moss=.2); x += l_
        f = (np.zeros(3), FR[1]); zb = HL + .103; I(b, a + .002, c - .002, zb + .06, zb + .085, -.014, .014, s("rb", k), f=f); I(b, a + .002, c - .002, zb + .62, zb + .645, -.014, .014, s("rt", k), f=f); n = 9
        for i in range(n):
            x = a + (c - a) * (i + .5) / n; tl = zb + .74 + .05 * math.cos(math.pi * (i - 4) / 4.5); rod(b, (x, 0, zb + .082), (x, 0, tl), .0085, GIRON, s("bar", k, i), 8); lathe(b, [(0, -.004), (.013, .0), (.019, .020), (.013, .050), (.004, .085), (0, .09)], (x, 0, tl), (0, 0, 1), 9, GIRON, s("tip", k, i))
            if i < n - 1: ring(b, (x + (c - a) / n / 2, 0, zb + .555), .050, .006, (0, 1, 0), GIRON, s("rr", k, i), 16, 6)
        [rod(b, (x, 0, zb - .01), (x, 0, zb + .065), .013, GIRON, 7, 8) for x in (a + .30, c - .30)]
    voussoirs(b, (np.array([0, -t / 2 + .15, 0]), FR[1]), 2., 1.12, .20, .335, 0, math.pi, 7, -.0, .155, s("v")); bx(b, FL, 1.78, 2.22, -t / 2 - .06, t / 2 - .15, .555, .615, LIME, s("sl"), hewn=True, r=.014, amp=.004, chips=.012, moss=.3); lathe(b, [(0, .0), (.10, .0), (.14, .05), (.155, .12), (.165, .13), (.165, .15), (.145, .15), (.135, .13), (.0, .10)], (2., -t / 2 + .10, .612), (0, 0, 1), 22, LIME, s("bw"), moss=.3, wet=.3, arc=None)
    ctx.hbox(0, .46, -t / 2, t / 2, -.3, HP + .1); ctx.hbox(3.54, 4., -t / 2, t / 2, -.3, HP + .1); ctx.hbox(1.66, 2.34, -t / 2, t / 2, -.3, HP + .4); [ctx.hbox(a, c, -t / 2, t / 2, -.3, HL + .1) for a, c in ((.46, 1.66), (2.34, 3.54))]; [ctx.hbox(a, c, -.03, .03, HL, HL + .9) for a, c in ((.46, 1.66), (2.34, 3.54))]
    return done(ctx, module=(4., 0, 0), pivot="middle of the wall on the ground line, left end", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0)), ("lamp", (2., -.10, 1.12), (0, -1, 0))], view=dict(az=-60, ground_z=0.), close=dict(at=(1.9, 0, 1.1), az=-62, pitch=8, dist=2.4), notes="Front garden wall, 4.00 m: end piers as high as PerimeterWall_2m, a low wall with a green railing between them, and a niche with a small bowl in the middle pier. Lets people look in from the street. The ends butt against PerimeterWall_2m.")

# ---------------------------------------------------------------- 1237 wide yard gate with a truss
def gate_truss(seed):
    """Eight metres wide: two stone piers with timber posts, a trussed beam between them and a narrow tiled roof along it."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); LG = 8.; zt = 4.20; zu = 5.00; py = .30
    for x in (.42, LG - .42):
        zs = np.linspace(-.45, 1.35, 7)
        for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
            for i, (y0, y1) in enumerate(((-.55, .0), (.0, .55)) if j % 2 else ((-.55, -.18), (-.18, .26), (.26, .55))): bx(b, FL, x - .40, x + .40, y0 + .003, y1 - .003, z0 + .003, z1 - .003, LIME, s("pr", x, j, i), hewn=True, r=.024, amp=.008, chips=.018, moss=.2 * (j < 4), wet=.12 * (j < 3), grime=.45)
        hew(b, (.92, 1.22, .13), (x, 0, 1.414), I3, LIME, s("cp", x), r=.03, amp=.006, chips=.018, moss=.25); sg = 1 if x < 4 else -1
        for y in (-py, py): T(b, x - .11, x + .11, 1.476, zu + .02, -y - .10, -y + .10, TIMBER, s("po", x, y), "v", r=.016, wear=.009, checks=4, step=.35); [T(b, x - .075, x + .075, 1.470, 1.62, -y - .108, -y - .098, IRON, s("sh", x, y, k), r=.003, checks=0) for k in (0,)]; brace(b, mv(FR, w=-y), (x + sg * .108, 2.95), (x + sg * 1.25, zt + .006), -.07 * sg, 0., s("bg", x, y), .13, .14, 12)
        [T(b, -py + .098, py - .098, z - .06, z + .06, -.045, .045, TIMBER, s("tx", x, z), "u", sf(x), r=.008) for z in (2.2, 3.4)]; ts(b, (x, -py + .10, 2.27), (x, py - .10, 3.33), .06, .07, TIMBER, s("xx", x), r=.006, checks=0)
        lathe(b, [(0, .0), (.10, .0), (.155, .03), (.185, .12), (.18, .20), (.14, .30), (.07, .37), (.0, .39)], (x + sg * .52, -.38, -.02), (0, 0, 1), 20, LIME, s("ws", x), moss=.2, wet=.1)                                       # wheel stone
    for y in (-py, py):
        f = mv(FR, w=-y); T(b, -.02, LG + .02, zt, zt + .22, -.090, .090, TIMBER, s("bc", y), "u", f, r=.012, wear=.006, checks=5); T(b, .10, LG - .10, zu, zu + .17, -.085, .085, TIMBER, s("tc", y), "u", f, r=.012, wear=.006, checks=4)                    # lower and upper chord
        ps = (1.70, 2.85, 4.0, 5.15, 6.30); [T(b, x - .055, x + .055, zt + .218, zu + .002, -.060, .060, TIMBER, s("vp", x, y), "v", f, r=.007) for x in ps]; q = (.53,) + ps + (LG - .53,)
        for i, (a, c) in enumerate(zip(q[:-1], q[1:])): p0, p1 = ((a + .06, zt + .26), (c - .07, zu - .04)) if i < 3 else ((c - .06, zt + .26), (a + .07, zu - .04)); ts(b, P3(f, *p0, 0), P3(f, *p1, 0), .075, .095, TIMBER, s("dg", i, y), up=(0, 0, 1), r=.007, checks=1)
        for x in ps: rod(b, P3(f, x, zt - .012, 0), P3(f, x, zt - .012 - .02, 0), .022, IRON, 6, 8); sgy = -1 if y < 0 else 1; T(b, x - .045, x + .045, zt + .03, zt + .19, *( (.089, .097) if y < 0 else (-.097, -.089)), IRON, s("fp", x, y), r=.003, checks=0); [bolt(b, P3(f, x + u, zt + v, .0965 if y < 0 else -.0965), (0, -1 if y < 0 else 1, 0), .011, s("fb", x, y, u, v)) for u in (-.02, .02) for v in (.065, .155)]
    [T(b, -py + .088, py - .088, z, z + .11, -.05, .05, TIMBER, s("cr", x, z), "u", sf(x), r=.007) for x in (1.70, 4.0, 6.30) for z in (zt + .05, zu + .03)]
    zr = zu + .17; hx = .62                                 # roof: ridge along x, clay tiles on boards
    for x in np.linspace(.12, LG - .12, 7):
        for sg in (-1, 1): ts(b, (x, sg * (hx + .10), zr + .030 - .10 * .75), (x, 0, zr + .030 + hx * .75), .060, .085, TIMBER, s("rf", x, sg), r=.006, checks=0)
        prism(b, ccw([(-.30, .0), (.30, .0), (0, .235 + .19)]), (np.array([x + .025, 0, zr - .001]), FX[1]), .05, TIMBER, s("kt", x), grime=.6)
    for sg in (-1, 1):
        v, w = np.array([0, -sg * CS, SN]), np.array([0, sg * SN, CS]); fr = (np.array([LG / 2, 0, zr + .030 + hx * .75 + .054]), np.stack([np.cross(v, w), v, w], 1)); L_ = (hx + .16) / CS; boards(b, fr, -LG / 2 - .18, LG / 2 + .18, -L_, -.002 if sg > 0 else -.014, .0, .022, "u", s("rb", sg), .14, .19, grime=.55); roofing(b, mv(fr, w=.024), [(-LG / 2 - .20, -L_ - .04), (LG / 2 + .20, -L_ - .04), (LG / 2 + .20, -.01), (-LG / 2 - .20, -.01)], "clay", s("tl", sg), moss=.35)
        for q in (-LG / 2 - .205, LG / 2 + .180): T(b, q, q + .025, -L_ - .03, -.0008 if sg > 0 else -.028, -.11, .060, TIMBER, s("vb", sg, q), "v", fr, r=.005)
        T(b, -LG / 2 - .18, LG / 2 + .18, -L_ - .024, -L_, -.075, .040, TIMBER, s("fa", sg), "u", fr, r=.005, checks=3)
    t = np.linspace(-.35, math.pi + .35, 9); zc = zr + .030 + hx * .75 + .105; n = 20; e = (LG + .40) / n
    for i in range(n): x0 = -.20 + i * e; R_ = .105 + .006 * (i % 2); pr = [(R_ * math.cos(q), R_ * .92 * math.sin(q)) for q in t]; pr += [((R_ - .014) * math.cos(q), (R_ - .014) * .92 * math.sin(q)) for q in t[::-1]]; loft_ring(b, [np.array([(x, y, zc + z) for y, z in pr]) for x in (x0 - .012, x0 + e)], CLAY, s("rt", i))
    T(b, 2.6, 5.4, 3.62, 4.10, -.020, .020, TIMBER, s("nb"), "u", mv(FR, w=.0), r=.008, wear=.006, checks=3); [T(b, 2.68, 5.32, 3.69, 4.03, w, w + .012, P_CREAM, s("nf", w), "u", r=.004, checks=0) for w in (.019, -.031)]
    for x in (3.0, 5.0): [rod(b, (x, 0, 4.09), (x, 0, 4.262), .009, IRON, 7, 8)]; T(b, x - .03, x + .03, 4.03, 4.11, -.034, .034, IRON, s("hc", x), r=.003, checks=0)
    [T(b, -py + .10, py - .10, zt + .05, zt + .13, -.04, .04, TIMBER, s("hb", x), "u", sf(x), r=.006) for x in (3.0, 5.0)]
    for x, sg in ((.42, 1), (LG - .42, -1)): sweep(b, [(x + sg * .105, -py, 2.55), (x + sg * .26, -py, 2.62), (x + sg * .38, -py, 2.61), (x + sg * .41, -py, 2.655)], .026, .016, (0, 1, 0), IRON, s("lh", x), .7)
    for x in (.42, LG - .42): ctx.hbox(x - .42, x + .42, -.58, .58, -.4, 1.48); [ctx.hbox(x - .11, x + .11, y - .1, y + .1, 1.4, zt) for y in (-py, py)]
    ctx.hbox(-.2, LG + .2, -.75, .75, zt, zr + .1); ctx.hbox(2.6, 5.4, -.03, .03, 3.62, 4.2); ctx.hulls.append([(x, y, z) for x in (-.2, LG + .2) for y, z in ((-.8, zr - .05), (.8, zr - .05), (0, zc + .1))])
    return done(ctx, module=(LG, 0, 0), pivot="ground level, left grid point of the opening", connections=[("side_start", (0, 0, 0), (-1, 0, 0)), ("side_end", (LG, 0, 0), (1, 0, 0)), ("board", (4, -.04, 3.86), (0, -1, 0)), ("lamp_left", (.83, -py, 2.65), (0, 0, -1)), ("lamp_right", (LG - .83, -py, 2.65), (0, 0, -1))], view=dict(az=-65, ground_z=0.), close=dict(at=(1.6, 0, 4.2), az=-58, pitch=-2, dist=4.2), notes="Main gate of a settlement or a boat yard, four grid lengths wide: 6.35 m clear between the piers, 4.20 m high under the beam (3.62 m under the name board), so loaded carts, the tram and boats on trailers pass. Two trussed beams under a clay tile roof. The name board is blank; text comes as a decal.")
def loft_ring(b, rings, mat, seed): loft_out(b, rings, mat, seed)

# ---------------------------------------------------------------- 1238 work hall bay with a crane rail
HX_, HY_, HZ = 8.0, 4.0, 3.45
def hall_bay(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); px, py = (.12, 4.0, HX_ - .12), (.12, HY_ - .12)
    for x in px:
        for y in py:
            hew(b, (.46, .46, .42), (x, y, -.055), I3, LIME, s("pa", x, y), r=.026, amp=.008, chips=.018, moss=.2, wet=.1); cast_post(b, x, y, .150, HZ - .300, s("cp", x, y), .062)
            for sg in (-1, 1):
                if (x == px[0] and sg < 0) or (x == px[2] and sg > 0): continue
                a = np.linspace(0, np.pi / 2, 12); tube(b, np.c_[x + sg * (.07 + 1.0 * (1 - np.cos(a))), np.full(12, y), HZ - 1.20 + 1.035 * np.sin(a)], .018, GIRON, 9, s("ar", x, y, sg)); ring(b, (x + sg * .27, y, HZ - .36), .145, .011, (0, 1, 0), GIRON, s("rg", x, y, sg), 22, 7); ring(b, (x + sg * .53, y, HZ - .255), .070, .009, (0, 1, 0), GIRON, s("rh", x, y, sg), 16, 6)
        # iron truss over the depth: rafters, tie rod, two struts
        z0 = HZ + .02; r0 = HZ + 1.5
        for sg in (-1, 1): ye = 2 - sg * 1.96; ibar(b, (x, ye, z0 + .03), (x, 2 - sg * .02, r0 + .02), (1, 0, 0), .12, .075, s("rf", x, sg)); rod(b, (x, 2 - sg * 1.80, z0 + .06), (x, 2 - sg * .75, z0 + .30), .013, GIRON, s("t1", x, sg), 8); rod(b, (x, 2 - sg * .75, z0 + .30), (x, 2 - sg * .92, z0 + .76), .020, GIRON, s("st", x, sg), 9); rod(b, (x, 2 - sg * .75, z0 + .30), (x, 2 - sg * .06, r0 - .08), .012, GIRON, s("t2", x, sg), 8); lathe(b, [(0, -.03), (.045, -.022), (.045, .022), (0, .03)], (x, 2 - sg * .75, z0 + .30), (1, 0, 0), 14, GIRON, s("nd", x, sg))
        rod(b, (x, 1.25, z0 + .30), (x, 2.75, z0 + .30), .013, GIRON, s("t3", x), 8); I(b, 1.80, 2.20, r0 - .20, r0 + .02, -.007, .007, s("gp", x), f=sf(x))
    for y in py: ibar(b, (.0, y, HZ - .070), (HX_, y, HZ - .070), (0, 1, 0), .18, .10, s("bm", y)); rivets(b, [(x, y - .051 if y < 2 else y + .051, HZ - .07) for x in ()], (0, -1, 0), 5)
    for sg in (-1, 1):                                     # purlins, boards, slates; a strip of glass on the street side
        v, w = np.array([0, -sg * CS, SN]), np.array([0, sg * SN, CS]); f = (np.array([0, 2., r0 + .100]), np.stack([np.cross(v, w), v, w], 1)); a, c = sorted((0., float(f[1][0, 0]) * HX_)); L_ = 2.5; E_ = .45
        for q in (-.12, -.95, -1.75, -2.52): T(b, a + .001, c - .001, q - .05, q + .05, -.028, .062, TIMBER, s("pu", sg, q), "u", f, r=.007, checks=3)
        boards(b, f, a, c, -L_ - E_, -.002 if sg > 0 else -.016, .062, .086, "u", s("bd", sg), .16, .22, grime=.6); g = mv(f, w=.088); m = (a + c) / 2
        P_ = lambda u0, u1, v0, v1: [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]; roofing(b, g, P_(a, c, -L_ - E_ - .05, -.01), "slate", s("sl", sg), moss=.25)
        T(b, a + .0005, c - .0005, -L_ - E_ - .022, -L_ - E_, -.03, .095, TIMBER, s("fa", sg), "u", f, r=.005, checks=4)
    tube(b, [(.001, 2., r0 + .235), (4., 2., r0 + .240), (HX_ - .001, 2., r0 + .235)], .045, LEAD, 12, s("rl"))
    for sg in (-1, 1): v, w = np.array([0, -sg * CS, SN]), np.array([0, sg * SN, CS]); f = (np.array([0, 2., r0 + .100]), np.stack([np.cross(v, w), v, w], 1)); a, c = sorted((0., float(f[1][0, 0]) * HX_)); drape(b, f, a, c, -.20, .0 if sg > 0 else -.004, .132, LEAD, s("rs", sg), nu=33, nv=4, amp=.003)
    zb = HZ + .315; ibar(b, (.0, 2., zb - .115), (HX_, 2., zb - .115), (0, 1, 0), .20, .12, s("cr")); [rod(b, (x, 2. + q, zb - .02), (x, 2. + q, zb + .02), .014, GIRON, 6, 8) for x in px for q in (-.07, .07)]; [I(b, 1.90, 2.10, zb - .018, zb - .006, -.06, .06, s("ch", x), f=sf(x)) for x in px]                    # crane rail hung from the trusses
    # back wall: weatherboards up to 2.2 m with a long shelf and a rack for planks
    fB = mv(FR, w=-(HY_ - .08)); boards(b, fB, .20, HX_ - .20, .25, 2.25, -.022, .0, "u", s("bk"), .18, .24, grime=.5); prism(b, [(.22, .28), (HX_ - .22, .28), (HX_ - .22, 2.22), (.22, 2.22)], mv(fB, w=-.0215), .006, TIMBER, 4, grime=.9); [T(b, x - .05, x + .05, .0, HZ - .16 if x in (2.05, 5.95) else 2.32, -.100, -.026, TIMBER, s("bp", x), "v", fB, r=.007) for x in (.25, 2.05, 3.8, 5.95, 7.75)]
    for x in (.70, 1.75, 2.80, 3.60):                      # rack arms with stacked planks
        T(b, x - .040, x + .040, .10, 2.10, .0, .070, TIMBER, s("rp", x), "v", fB, r=.007); [T(b, x - .030, x + .030, z - .05, z + .025, .068, .60, TIMBER, s("ra", x, z), "w", fB, r=.006, checks=0) for z in (.62, 1.18, 1.74)]
    r = np.random.default_rng(seed)
    for z, n, l0 in ((.62, 7, 3.4), (1.18, 5, 3.3), (1.74, 3, 3.2)):
        for i in range(n): lay, k = divmod(i, 3); w_ = .165; x0 = .45 + r.uniform(0, .16); T(b, x0, x0 + l0 - r.uniform(0, .25), z + .026 + lay * .040, z + .026 + lay * .040 + .036, .085 + k * .172, .085 + k * .172 + w_, TIMBER, s("pk", z, i), "u", fB, r=.004, checks=1, shade=.25 + .5 * r.random())
    T(b, 4.3, 7.6, 1.05, 1.09, .0, .34, TIMBER, s("ls"), "u", fB, r=.006, checks=2); [prism(b, ccw([(0, 0), (.30, 0), (0, -.28)]), (P3(fB, x - .015, 1.0505, .0), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), .03, TIMBER, s("lb", x)) for x in (4.5, 5.6, 6.6, 7.45)]; T(b, 4.3, 7.6, 1.56, 1.64, .0, .024, TIMBER, s("pg"), "u", fB, r=.005, checks=2); [rod(b, P3(fB, x, 1.60, .02), P3(fB, x, 1.62, .11), .009, TIMBER, s("pe", x), 8) for x in np.linspace(4.45, 7.45, 14)]
    [ctx.hbox(x - .09, x + .09, y - .09, y + .09, 0, HZ) for x in px for y in py]; ctx.hbox(.2, HX_ - .2, HY_ - .10, HY_ + .02, 0, 2.3); ctx.hbox(.45, 3.95, HY_ - .70, HY_ - .08, .55, 1.95); ctx.hbox(4.3, 7.6, HY_ - .42, HY_ - .08, .8, 1.10)
    [ctx.hulls.append([(x, y, z) for x in (0, HX_) for y, z in ((2., r0 + .25), (2., r0 + .06), (2. + sg * 2.36, HZ - .22), (2. + sg * 2.36, HZ - .04))]) for sg in (-1, 1)]; ctx.hbox(0, HX_, 1.94, 2.06, zb - .22, zb)
    return done(ctx, module=(HX_, 0, 0), pivot="ground level, front left corner of the plan", connections=[("start", (0, 2., 0), (-1, 0, 0)), ("end", (HX_, 2., 0), (1, 0, 0)), ("crane", (2.0, 2., zb - .215), (0, 0, -1)), ("shelf", (5.9, HY_ - .25, 1.09), (0, 0, 1)), ("lamp", (4., .12, HZ - .16), (0, 0, -1))], view=dict(az=-58, ground_z=0.), close=dict(at=(2.4, 2., 2.9), az=-60, pitch=2, dist=4.2), notes="Work hall for boat builders, wagon makers or a market, 8 x 4 m, open in front and at the ends: green cast posts with arched brackets, iron roof trusses under slates, a crane rail under the ridge with the trolley of this row, plank rack and tool shelf at the back. 3.28 m clear under the front beam. Bays stand in a row every 8 m; the crane rail runs on. Close both outer ends of the row with WorkspaceBay_HallVerge.")
def hall_verge(seed):
    """End of a row of hall bays: barge boards under a strip of lead, purlin ends, stop for the crane trolley."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r0 = HZ + 1.5; zb = HZ + .315; e_ = 2.95
    for sg in (-1, 1):
        v, w = np.array([0, -sg * CS, SN]), np.array([0, sg * SN, CS]); f = (np.array([0, 2., r0 + .100]), np.stack([np.cross(v, w), v, w], 1)); ux = float(f[1][0, 0]); X_ = lambda p, q: sorted((ux * p, ux * q)); top = -.0008 if sg > 0 else -.032
        for q in (-.95, -1.75, -2.52): T(b, *X_(-.115, .0), q - .046, q + .046, -.024, .058, TIMBER, s("pu", sg, q), "u", f, r=.008, checks=0)
        T(b, *X_(-.145, -.116), -e_ - .04, top, -.105, .108, TIMBER, s("bb", sg), "v", f, r=.006, wear=.004, checks=4); T(b, *X_(-.118, -.0005), -e_ - .02, top, .062, .086, TIMBER, s("so", sg), "v", f, r=.003, checks=2)
        T(b, *X_(-.162, .070), -e_ - .055, top - (.0 if sg > 0 else .010), .126, .132, LEAD, s("ld", sg), "v", f, r=.002, checks=0); T(b, *X_(-.162, -.156), -e_ - .055, top, .092, .1275, LEAD, s("le", sg), "v", f, r=.002, checks=0); T(b, *X_(-.112, -.002), -e_ - .02, top, .085, .1255, TIMBER, s("fl", sg), "v", f, r=.002, checks=0)
    boss(b, [(0, .032), (.050, .026), (.082, .012), (.090, 0), (.090, -.012)], (-.146, 2., r0 + .045), (-1, 0, 0), 22, GIRON, s("ro")); lathe(b, [(0, -.12), (.030, -.12), (.030, .0), (.052, .012), (.052, .026), (.026, .044), (.018, .22), (.036, .25), (.040, .285), (.022, .320), (.0, .400)], (-.100, 2., r0 + .235), (0, 0, 1), 16, GIRON, s("fi"))
    I(b, .038, .062, zb - .235, zb - .150, -2.075, -1.925, s("se")); [bolt(b, (.050, 2. + sy * .058, zb - .238), (0, 0, -1), .009, s("sb", sy), GIRON) for sy in (-1, 1)]
    for sg in (-1, 1): ctx.hulls.append([(x, y, z) for x in (-.16, 0) for y, z in ((2., r0 + .24), (2., r0), (2. - sg * 2.40, HZ - .24), (2. - sg * 2.40, HZ - .02))])
    return done(ctx, module=None, pivot="same origin as WorkspaceBay_Hall_8m", connections=[("end", (0, 2., 0), (1, 0, 0))], view=dict(az=-120, ground_z=0.), close=dict(at=(0, 1.2, r0 - .3), az=-130, pitch=4, dist=2.0), notes="Finishes the left end of a row of hall bays: barge boards with lead on top, finial, and the stop for the crane trolley, a small iron block that hangs under the crane beam of the hall and is therefore loose in this mesh. For the right end place it at (8, 4, 0) of the last bay, turned by 180 degrees.")
def hall_trolley(seed):
    """Travelling pulley block with chain and hook."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k)
    for sy in (-1, 1): I(b, -.13, .13, -.165, .105, *sorted((-sy * .072, -sy * .082)), s("ck", sy)); [(lathe(b, [(0, -.012), (.045, -.012), (.045, -.0045), (.036, -.0035), (.036, .014), (0, .014)], (x, sy * .058, .0495), (0, -sy, 0), 18, IRON, s("wh", x, sy)), rod(b, (x, sy * .050, .0495), (x, sy * .094, .0495), .010, IRON, 7, 8)) for x in (-.075, .075)]
    rod(b, (0, -.095, -.120), (0, .095, -.120), .016, IRON, s("ax"), 10); sweep(b, [(0, 0, -.105), (0, 0, -.20), (0, 0, -.27)], .05, .016, (0, 1, 0), IRON, s("ha"), .6); lathe(b, [(0, -.035), (.115, -.035), (.120, -.022), (.100, -.010), (.100, .010), (.120, .022), (.115, .035), (0, .035)], (0, 0, -.34), (0, 1, 0), 26, GIRON, s("p0")); [I(b, -.05, .05, -.46, -.225, *sorted((sy * .040, sy * .050)), s("pc", sy), "v") for sy in (-1, 1)]; rod(b, (0, -.056, -.34), (0, .056, -.34), .013, IRON, 9, 9)
    def chain(p0, p1, sd): n = max(2, int(round(np.linalg.norm(np.subtract(p1, p0)) / .044))); P = np.linspace(p0, p1, n + 1); [ring(b, (P[i] + P[i + 1]) / 2, .019, .0045, ((1, 0, 0) if i % 2 else (0, 1, 0)), IRON, key_seed(sd, i), 9, 5) for i in range(n)]
    lz = -1.52; chain((-.110, 0, -.36), (-.060, 0, lz + .06), 3); chain((.110, 0, -.36), (.060, 0, lz + .06), 4); lathe(b, [(0, -.030), (.066, -.030), (.070, -.018), (.056, -.008), (.056, .008), (.070, .018), (.066, .030), (0, .030)], (0, 0, lz), (0, 1, 0), 20, GIRON, s("p1")); [I(b, -.040, .040, lz - .13, lz + .085, *sorted((sy * .034, sy * .042)), s("pd", sy), "v") for sy in (-1, 1)]; rod(b, (0, -.05, lz), (0, .05, lz), .012, IRON, 9, 9); rod(b, (0, -.045, lz - .105), (0, .045, lz - .105), .012, IRON, 9, 9)
    a = np.linspace(math.pi * .5, -math.pi * .95, 16); tube(b, [(0, 0, lz - .10), (0, 0, lz - .17)] + [(.062 * math.cos(q), 0, lz - .235 + .062 * math.sin(q)) for q in a[1:]], np.r_[.013, .015, np.linspace(.016, .017, 9), np.linspace(.016, .007, 6)] if False else .015, IRON, 10, s("hk"))
    chain((.02, .062, -.30), (.02, .062, -2.05), 5); chain((-.05, .062, -.30), (-.05, .062, -2.05), 6); lathe(b, [(0, -.010), (.080, -.010), (.086, 0), (.080, .010), (0, .010)], (-.015, .062, -.30), (0, 1, 0), 22, IRON, s("cw")); ring(b, (-.015, .062, -2.055), .036, .0045, (0, 1, 0), IRON, 8, 12, 5)
    ctx.hbox(-.13, .13, -.1, .1, -.5, .1); ctx.hbox(-.12, .12, -.05, .05, lz - .3, -.5); return done(ctx, module=None, pivot="middle of the lower flange of the crane rail", connections=[("rail", (0, 0, 0), (0, 0, 1)), ("hook", (0, 0, lz - .295), (0, 0, -1))], view=dict(az=-50, ground_z=-3.1), close=dict(at=(0, 0, -.25), az=-55, pitch=4, dist=1.1), notes="Chain hoist on a trolley for the crane rail of the hall. Slides along X from 0.3 to 7.7 m; the hook hangs 1.8 m below the rail.")

# ---------------------------------------------------------------- 1239 cart shed
CSD, CSW, CSF = 2.6, 3.30, 2.42                             # depth, height at the wall, height in front
def cart_shed(seed):
    """Lean-to for a cart and gear: two bays with timber arches, pantile roof, stone kerb, loft poles for ladders and oars."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); D = CSD; yf = -D + .10; px = (.09, 2.0, 3.91); sl = lambda y: CSW + (y + .0) * (CSW - CSF) / (D - .10); th = math.atan2(CSW - CSF, D - .10)
    for x in px:
        hew(b, (.32 if x == 2. else .30, .34, .46), (x if x == 2. else x + (.045 if x < 2 else -.045), yf, .02), I3, LIME, s("pa", x), r=.024, amp=.007, chips=.016, moss=.2, wet=.1); T(b, x - .075, x + .075, .246, CSF - .158, -yf - .075, -yf + .075, TIMBER, s("po", x), "v", r=.012, wear=.008, checks=3)
        T(b, x - .055, x + .055, .02, CSW - .20, .002, .092, TIMBER, s("wp", x), "v", r=.008, checks=1); [bolt(b, W(x, z, .0915), (0, -1, 0), .013, s("wb", x, z)) for z in (.4, 1.6, 2.8)]
        ts(b, (x, -.09, CSF - .30), (x, yf + .07, CSF - .30), .070, .11, TIMBER, s("tb", x), r=.007, checks=1); ts(b, (x, -.09, CSF - .95), (x, -.70, CSF - .355), .060, .075, TIMBER, s("ks", x), r=.006, checks=0)
    T(b, .005, 3.995, CSF - .160, CSF - .020, -yf - .070, -yf + .070, TIMBER, s("pl"), "u", r=.010, wear=.005, checks=3); T(b, .005, 3.995, CSW - .200, CSW - .070, .0, .080, TIMBER, s("wl"), "u", r=.008, checks=3)
    f = mv(FR, w=-yf)
    for x0, x1 in ((px[0], px[1]), (px[1], px[2])):        # each opening gets a segmental arch of two grown knees
        for sg, x in ((1, x0 + .073), (-1, x1 - .073)): sweep(b, [P3(f, x + sg * u, v, 0) for u, v in ((.0, 1.52), (.035, 1.78), (.14, 2.00), (.33, 2.155), (.60, 2.235), (.86, 2.262))], .085, .100, (0, 1, 0), TIMBER, s("kn", x), .5, bevel=.14)
    y1 = yf - .34; vr, wr = np.array([0, math.cos(th), math.sin(th)]), np.array([0, -math.sin(th), math.cos(th)]); fr = (np.array([0, 0, CSW - .07 + .115 / math.cos(th)]), np.stack([(1., 0, 0), vr, wr], 1)); L_ = -y1 / math.cos(th)
    for x in np.linspace(.10, 3.90, 6): T(b, x - .040, x + .040, -L_, -.012, -.115, .0, TIMBER, s("ra", x), "v", fr, r=.007, checks=1)
    boards(b, fr, .0, 4., -L_ + .01, -.004, .0, .022, "u", s("bd"), .16, .22, grime=.6); roofing(b, mv(fr, w=.024), [(-.02, -L_ - .05), (4.02, -L_ - .05), (4.02, -.03), (-.02, -.03)], "clay", s("tl"), moss=.35); T(b, -.02, 4.02, -L_ - .022, -L_, -.060, .040, TIMBER, s("fa"), "u", fr, r=.005, checks=2)
    for q in (-.045, 4.0): T(b, q, q + .045 - .002, -L_ - .03, -.004, -.10, .060, TIMBER, s("vb", q), "v", fr, r=.005, checks=1)
    lap = lambda U, V: .012 * np.clip((U - 3.87) / .16, 0, 1)          # the right end lies over the flashing of the next shed in a row
    drape(b, fr, -.03, 4.03, -.20, .0, .105, LEAD, s("fl"), nu=25, nv=4, amp=.004, fn=lap); drape(b, (np.zeros(3), FR[1]), -.03, 4.03, CSW + .10, CSW + .27, .004, LEAD, s("f2"), nu=25, nv=2, amp=.0015, fn=lap)                                                                   # lead against the wall
    x = .02                                                 # stone kerb in front of the floor, brick inside
    for i, l_ in enumerate(split_len(3.96, .74, 1.05, np.random.default_rng(seed))): (bx(b, FL, x + .003, x + l_ - .003, yf + .19, yf + .42, -.18, .025, LIME, s("kb", i), hewn=True, r=.024, amp=.005, chips=.016, moss=.15, wet=.1), None); x += l_
    basket(b, .02, 3.98, yf + .424, -.10, .020, 11, s("fb")); bx(b, FL, .03, 3.97, yf + .22, -.10, -.20, -.040, GRIT, 3, r=0, grime=1.)
    for x in (.62, 1.38): pass
    for y, z in ((-.62, CSF - .22),):                       # two ladders' worth of poles across the tie beams
        for i, (yy, R_, l0) in enumerate(((-.50, .034, 3.7), (-.62, .030, 3.5), (-.74, .036, 3.75), (-.57, .028, 3.4))): zz = CSF - .245 + R_ + (.060 if i == 3 else 0); tube(b, [(.12 + .05 * i, yy, zz), (2., yy + .01, zz - .002), (.12 + .05 * i + l0, yy, zz)], R_, TIMBER, 10, s("pp", i), amp=.002)
    for i, x in enumerate((.55, 1.1, 2.55, 3.1, 3.55)): rod(b, (x, -.010, 1.72), (x, -.16, 1.76), .013, TIMBER, s("pe", i), 9)
    T(b, .15, 3.85, 1.655, 1.775, .0, .028, TIMBER, s("pr"), "u", r=.006, checks=2)
    ring(b, (1.1, -.075, 1.55), .20, .013, (.0, 1, .12), ROPE, s("rp"), 26, 8); ring(b, (1.1, -.100, 1.545), .205, .013, (.05, 1, .10), ROPE, s("rq"), 26, 8); ring(b, (1.105, -.052, 1.55), .195, .013, (-.04, 1, .10), ROPE, s("rr"), 26, 8)                       # coil of rope on a peg
    for x in px: ctx.hbox(max(x - .15, 0), min(x + .15, 4.), yf - .16, yf + .16, 0, CSF)
    ctx.hull(fr, 0, 4., -L_, 0, -.12, .09); ctx.hbox(0, 4., yf + .19, -.05, -.18, .02); ctx.hbox(0, 4., -.8, -.45, CSF - .36, CSF - .1); return done(ctx, module=(4., 0, 0), tiles=(), pivot="wall face at the grid point, ground level", connections=[("wall", (2, 0, 0), (0, 1, 0)), ("side_start", (0, -1.2, 0), (-1, 0, 0)), ("side_end", (4, -1.2, 0), (1, 0, 0)), ("bay_left", (1.05, -1.2, .02), (0, 0, 1)), ("bay_right", (2.95, -1.2, .02), (0, 0, 1))], view=dict(az=-58, ground_z=0.), close=dict(at=(2., yf, 1.9), az=-56, pitch=2, dist=2.8), notes="Cart shed against a wall, 4.00 m wide and 2.60 m deep, with two arched bays of 1.76 m clear, 2.2 m high in the middle: room for the hand carts, barrows and boats on trolleys of the vehicle sets. Pantile roof, brick floor, poles on the tie beams, pegs along the wall. Needs a wall of 3.60 m height behind it, or two storeys of the kit.")

# ---------------------------------------------------------------- 1240 lookout with a roof
KQ, KT = 4.0, 3.0
def lookout_roof(seed):
    """Deck of 4 x 4 m on four posts with crossed iron rods, hipped slate roof, signal mast in the middle of the roof."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); p = .14; pq = (p, KQ - p); ZR = KT + 2.45
    floor_boards(b, .003, KQ - .003, .003, KQ - .003, KT, s("fb"), nails=(.07, 1.33, 2.67, 3.93), moss=.1); bx(b, FL, .01, KQ - .01, .01, KQ - .01, KT - .046, KT - .036, TIMBER, 3, r=0, grime=1.)
    for x in pq:
        for y in pq: T(b, x - .095, x + .095, .10, ZR - .148, -y - .095, -y + .095, TIMBER, s("po", x, y), "v", r=.014, wear=.009, checks=4, step=.4); hew(b, (.48, .48, .50), (x, y, -.145), I3, LIME, s("pa", x, y), r=.028, amp=.008, chips=.018, moss=.25, wet=.12); [T(b, x - .099, x + .099, z - .03, z + .03, -y - .099, -y + .099, IRON, s("sh", x, y, z), r=.003, checks=0) for z in (.135,)]
    for y in pq: T(b, .010, KQ - .010, KT - .33, KT - .150, -y - .075, -y + .075, TIMBER, s("bm", y), "u", r=.009, wear=.005, checks=3)
    T(b, .010, KQ - .010, KT - .33, KT - .150, -2.075, -1.925, TIMBER, s("bm2"), "u", r=.009, checks=3)
    for x in pq: T(b, p + .07, KQ - p - .07, KT - .33, KT - .152, -.07, .07, TIMBER, s("bs", x), "u", sf(x), r=.009, checks=3)
    for x in np.linspace(.32, KQ - .32, 7): T(b, .02, KQ - .02, KT - .152, KT - .0445, -.040, .040, TIMBER, s("jo", x), "u", sf(x), r=.007, checks=1)
    faces = [(mv(FR, w=-p), -1), (mv(FR, w=-(KQ - p)), 1), (sf(p), -1), (sf(KQ - p), 1)]
    for k, (f, sg) in enumerate(faces):                    # sway rods with a ring in the middle; braces under the deck
        n_ = f[1][:, 2]; c = P3(f, KQ / 2, 1.42, 0)
        if k: [rod(b, P3(f, u, z, 0), c + (P3(f, u, z, 0) - c) / np.linalg.norm(P3(f, u, z, 0) - c) * .085, .0115, GIRON, s("rd", k, u, z), 8) for u, z in ((p + .09, .42), (KQ - p - .09, .42), (p + .09, 2.46), (KQ - p - .09, 2.46))]; ring(b, c, .085, .014, n_, GIRON, s("rr", k), 24, 9)
        for u, s_ in ((p, 1), (KQ - p, -1)): brace(b, f, (u + s_ * .093, KT - 1.02), (u + s_ * .82, KT - .325), -.05 * s_, 0., s("br", k, u), .095, .100, 10)
    for k, (f, sg) in enumerate(faces):                    # railing with an opening of 1.0 m in front
        for a, c in (((p + .094, 1.46), (2.54, KQ - p - .094)) if k == 0 else ((p + .094, KQ / 2 - .040), (KQ / 2 + .040, KQ - p - .094))):
            T(b, a, c, KT + 1.0, KT + 1.052, -.060, .060, TIMBER, s("hr", k, a), "u", f, r=.013, wear=.008, checks=1); T(b, a, c, KT + .09, KT + .15, -.028, .028, TIMBER, s("lr", k, a), "u", f, r=.006); T(b, a, c, KT + .80, KT + .85, -.024, .024, TIMBER, s("mr", k, a), "u", f, r=.006); m = max(2, int(round((c - a) / .13)))
            [T(b, u - .035, u + .035, KT + .148, KT + .802, -.011, .011, TIMBER, s("ba", k, a, i), "v", f, r=.004, checks=0) for i, u in enumerate(np.linspace(a + .075, c - .075, m))]
        for u in ((1.50, 2.50) if k == 0 else (KQ / 2,)): T(b, u - .042, u + .042, KT - .002, KT + 1.10, -.042, .042, TIMBER, s("np", k, u), "v", f, r=.009, checks=1); boss(b, [(0, .056), (.026, .050), (.040, .030), (.034, .010), (.026, 0), (.026, -.004)], P3(f, u, KT + 1.10, 0), (0, 0, 1), 14, TIMBER, s("nk", k, u))
    for k, (f, sg) in enumerate(faces):                    # plates and knees under the roof
        T(b, *((.0, KQ) if k < 2 else (p + .083, KQ - p - .083)), ZR - .150, ZR, -.085, .085, TIMBER, s("pl", k), "u", f, r=.010, wear=.005, checks=3); [brace(b, f, (u + s_ * .093, ZR - .62), (u + s_ * .56, ZR - .145), -.035 * s_, 0., s("kn", k, u), .075, .080, 9) for u, s_ in ((p, 1), (KQ - p, -1))]
    ov = .42; H_ = (KQ / 2 + ov) * .62; ze = ZR + .05; ap = np.array([KQ / 2, KQ / 2, ze + H_])                                               # hipped roof, all four sides alike
    for i in range(4):
        a = i * math.pi / 2; U = np.array([math.cos(a), math.sin(a), 0]); out = np.array([math.sin(a), -math.cos(a), 0]); L_ = KQ / 2 + ov; e0 = np.array([KQ / 2, KQ / 2, ze]) + out * L_; v = unit(ap - e0); w = np.cross(U, v); fr = (e0, np.stack([U, v, w], 1)); sl_ = float(np.linalg.norm(ap - e0))
        c_ = Buf(); strip = [(-L_, .0), (L_, .0), (0, sl_)]; strip_boards(b, mv(fr, w=.0), strip, s("rb", i), .17, .23, .0, .022, grime=.6); roofing(b, mv(fr, w=.024), [(-L_ - .02, -.05), (L_ + .02, -.05), (0, sl_ + .01)], "slate", s("sl", i), moss=.3); T(b, -L_ - .0, L_ + .0, -.020, .002, -.080, .034, TIMBER, s("fa", i), "u", fr, r=.004, checks=3)
        [ts(b, P3(fr, u, .06, -.050), P3(fr, u, sl_ * (1 - abs(u) / L_) - .10, -.050), .060, .098, TIMBER, s("rf", i, u), up=w, r=.006, checks=0) for u in (-1.35, -.45, .45, 1.35)]
        d = np.array([math.cos(a - math.pi / 4), math.sin(a - math.pi / 4), 0]); q0 = np.array([KQ / 2, KQ / 2, ze]) + d * L_ * math.sqrt(2.); ts(b, q0 + (ap - q0) * .02 + (0, 0, -.075), ap + (0, 0, -.085), .075, .125, TIMBER, s("hp", i), up=(0, 0, 1), r=.007, checks=1); tube(b, [q0 + (0, 0, .070) - unit(ap - q0) * .05, (q0 + ap) / 2 + (0, 0, .070), ap + (0, 0, .075)], .034, LEAD, 10, s("hl", i))
    lathe(b, [(0, -.45), (.075, -.45), (.075, -.02), (.16, -.02), (.17, .02), (.11, .10), (.055, .18), (.050, 1.55), (.066, 1.57), (.066, 1.60), (.040, 1.64), (0, 1.66)], ap + (0, 0, .02), (0, 0, 1), 18, LEAD if False else GIRON, s("ms")); [rod(b, ap + np.array([0, sg * .05, 1.42]), ap + np.array([0, sg * .42, 1.42]), .012, GIRON, 5, 8) for sg in (-1, 1)]; [ring(b, ap + np.array([0, sg * .42, 1.38]), .032, .007, (1, 0, 0), IRON, 6, 12, 6) for sg in (-1, 1)]                      # mast with two arms for signal lines
    y = KQ - p - .30; T(b, .42, KQ - .42, KT + .42, KT + .465, -y - .19, -y + .19, TIMBER, s("be"), "u", r=.010, wear=.010, checks=3, shade=.45); [T(b, x - .035, x + .035, KT, KT + .421, -y - .15, -y + .15, TIMBER, s("bl", x), "v", r=.007, checks=0) for x in (.62, 2., KQ - .62)]                                                      # bench at the back
    [ctx.hbox(x - .1, x + .1, y - .1, y + .1, 0, ZR) for x in pq for y in pq]; ctx.hbox(0, KQ, 0, KQ, KT - .33, KT); ctx.hbox(.1, 1.54, p - .06, p + .06, KT, KT + 1.06); ctx.hbox(2.46, KQ - .1, p - .06, p + .06, KT, KT + 1.06); ctx.hbox(.1, KQ - .1, KQ - p - .06, KQ - p + .06, KT, KT + 1.06); [ctx.hbox(x - .06, x + .06, .1, KQ - .1, KT, KT + 1.06) for x in pq]; ctx.hbox(.42, KQ - .42, y - .19, y + .19, KT, KT + .465)
    ctx.hulls.append([(x, y_, ZR - .02) for x in (-ov, KQ + ov) for y_ in (-ov, KQ + ov)] + [tuple(ap + (0, 0, .1))]); return done(ctx, module=(KQ, KQ, 3.), pivot="ground level, front left corner of the plan", connections=[("access", (2., 0, KT), (0, -1, 0)), ("under", (2., 2., 0), (0, 0, 1)), ("signal", tuple(ap + (0, 0, 1.4)), (0, 0, 1)), ("lamp", (2., p, ZR - .15), (0, 0, -1))], view=dict(az=-58, ground_z=0.), close=dict(at=(1.6, .2, 4.0), az=-58, pitch=0, dist=4.0), notes="Watch house over a yard or a quay: deck of 4 x 4 m at 3.00 m with railing, bench and a hipped slate roof, 2.3 m of headroom, crossed iron rods between the posts on three sides, open passage in front, 2.67 m clear below. Way up through the gap in front: two StairModule_2m with a landing, StairModule_Steep_1m or the ladder of LookoutDeck_2m. Signal arms on the mast.")
