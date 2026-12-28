"""ORRA-0571 to 0580, compact versions: supply counter, lean-to booth, lattice awning, wedge awning, blade sign, round pilaster, tile band, niche plaque, lift-sash case, turning night-shift lamp."""
from kit_base import *

# ---------------------------------------------------------------- 0571 supply counter with pigeonholes and a tambour
def coop2_body(seed):
    """Origin: middle of the clerk's side on the floor, customers stand at -Y."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); m = P_TEAL; a = .90; f = mv(FR, w=.62)
    for x in (-1, 1): T(b, *sorted((x * a, x * (a - .038))), .0, .932, .0, .619, m, s("sd", x), "v", r=.006); T(b, *sorted((x * (a - .022), x * (a - .060))), .970, 2.04, .030, .340, m, s("su", x), "v", r=.005); panel(b, SIDE(-a) if x < 0 else sf(a), *((.07, .55) if x < 0 else (-.55, -.07)), .10, .85, -.0005, m, s("sp", x), bev=.05, rise=.009, depth=.008)
    stall(b, f, -a + .038, a - .038, .075, .932, m, s("st"), 3, -.002, .075); T(b, -a + .038, a - .038, .0, .080, .530, .558, m, s("tk"), "u"); T(b, -a + .038, a - .038, .44, .47, .05, .575, TIMBER, s("is"), "u"); T(b, -a + .038, a - .038, .04, .066, .05, .56, TIMBER, s("ib"), "u")
    e = lin(-.02, .73, 5); [T(b, -.965, .965, .932, .972, e[k] + .001, e[k + 1] - .001, TIMBER, s("wt", k), "u", r=.007, wear=.004) for k in range(4)]
    q = a - .060; n = 6; X_ = lin(-q, q, n + 1); Z_ = (1.480, 1.655, 1.830, 2.005); [T(b, -q - .004, q + .004, z - .018, z, .095, .336, TIMBER, s("ps", z), "u", r=.004) for z in Z_]; [T(b, x - .007, x + .007, Z_[0] - .002, Z_[-1] - .016, .097, .331, TIMBER, s("pv", x), "v", r=.003) for x in X_[1:-1]]; boards(b, FR, -q - .004, q + .004, 1.462, 2.03, .078, .096, "u", s("pb"), .13, .19); boards(b, FR, -q - .004, q + .004, 1.470, 2.03, .028, .044, "u", s("pc"), .13, .19, mat=m); core_sheet(b, FR, -q, q, 1.47, 2.02, .088, TIMBER); core_sheet(b, FR, -q, q, 1.475, 2.02, .038, m)
    T(b, -a - .035, a + .035, 2.035, 2.072, .005, .385, m, s("co"), "u", r=.012); T(b, -a + .02, a - .02, 2.004, 2.036, .315, .352, m, s("cm"), "u", r=.008)
    for x in (-1, 1): [T(b, *sorted((x * (q + .001), x * (q - .020))), .972, 1.480, w, w + .011, m, s("gr", x, w), "v", r=.002) for w in (.045, .078)]                   # grooves of the tambour
    r = np.random.default_rng(seed)
    for i in range(n):
        for j in range(3): x = (X_[i] + X_[i + 1]) / 2; bx(b, FR, x - .040, x + .040, Z_[j] - .0165, Z_[j] - .0015, .330, .3385, BRASS, 5, r=.001, grime=.35); bx(b, FR, x - .034, x + .034, Z_[j] - .0135, Z_[j] - .0045, .336, .3397, P_CREAM, 6, r=0, grime=.15)
    for (i, j, kd) in ((0, 0, 0), (0, 2, 1), (1, 1, 2), (2, 0, 1), (2, 2, 0), (3, 1, 0), (4, 0, 2), (4, 2, 1), (5, 1, 0), (5, 0, 1)):
        x, z = (X_[i] + X_[i + 1]) / 2, Z_[j]
        if kd == 0: [rod(b, (x + dx, -.105, z + .022 + dz), (x + dx + .004, -.32, z + .022 + dz), .0205, (LINEN, CANVAS, LINEN)[k], k, 9) for k, (dx, dz) in enumerate(((-.045, 0), (.0, .0), (-.022, .036)))]
        elif kd == 1: w_, h_ = r.uniform(.16, .20), r.uniform(.08, .11); lobox(b, (w_, .17, h_), (x, -.215, z + h_ / 2 + .0005), rot("z", r.uniform(-.1, .1)), CANVAS, 5 + i, .002, .35); bx(b, FR, x - .004, x + .004, z + .001, z + h_ + .004, .126, .304, ROPE, 6, r=.001)
        else: crate(b, x - .10, x + .10, -.31, -.13, z, .085, s("cr", i), 1)
    lathe(b, [(0, 0), (.050, 0), (.050, .008), (.044, .012), (.042, .030), (.030, .046), (.010, .054), (.008, .064), (0, .066)], (.62, -.52, .9722), n=18, mat=BRASS, seed=7); T(b, -.30, .10, .972, .985, .42, .66, TIMBER, 8, "u", r=.003); [T(b, a_, c_, .984, .998, d_, e_, TIMBER, 9, g_, r=.002) for a_, c_, d_, e_, g_ in ((-.30, .10, .42, .434, "u"), (-.30, .10, .646, .66, "u"), (-.30, -.286, .434, .646, "w"), (.086, .10, .434, .646, "w"))]
    ctx.hbox(-.965, .965, -.73, .02, .0, .972); ctx.hbox(-.94, .94, -.385, -.005, 1.46, 2.072); [ctx.hbox(*sorted((x * .878, x * .84)), -.34, -.03, .97, 1.46) for x in (-1, 1)]
    return done(ctx, module=None, pivot="middle of the clerk's side, on the floor", connections=[("slide", (0, -.066, .974), (0, 0, 1)), ("clerk", (0, .5, 0), (0, 1, 0)), ("customer", (0, -1.2, 0), (0, -1, 0))], view=dict(az=-60, ground_z=0.), close=dict(at=(.1, -.3, 1.5), az=-64, pitch=6, dist=1.9), notes="Small supply counter for one clerk: panelled cabinet with a 1.93 m top, a hatch 0.48 m high and eighteen pigeonholes with blank label holders. The hatch closes with a slatted tambour that runs up behind the pigeonholes. Indoor piece.")
def coop2_tambour(seed):
    ctx = Ctx(seed); b = ctx.b; m = TIMBER; a = .836; n = 13; h = .036; [T(b, -a, a, z + .0008, z + h - .0008, -.006, .0088, m, key_seed(seed, k), "u", r=.005, step=9.) for k, z in enumerate(.036 + h * np.arange(n - 1))]; core_sheet(b, FR, -a + .004, a - .004, .02, .036 + h * (n - 1), -.0055, CANVAS, .0025)
    T(b, -a, a, .0, .036, -.009, .0095, m, key_seed(seed, "b"), "u", r=.003); [(tube(b, curve(W(x - .045, .018, .008), W(x, .018, .040), W(x + .045, .018, .008), 7), .0045, BRASS, 6, 5), rose(b, FR, x - .045, .018, .009, .009), rose(b, FR, x + .045, .018, .009, .009)) for x in (-.45, .45)]
    ctx.hbox(-a, a, -.010, .010, 0, .47); return done(ctx, module=None, pivot="middle of the lower edge", connections=[("slide", (0, 0, 0), (0, 0, 1))], view=dict(az=-64, ground_z=-.97, pad=1.1), close=dict(at=(.4, 0, .15), az=-60, pitch=14, dist=.9), notes="Tambour of the hatch. Closed at 0, open when raised by 0.465 m.")

# ---------------------------------------------------------------- 0572 lean-to booth against a wall
LB = dict(a=1.05, y=-1.28, zw=2.80, zf=2.44, top=.880)
def booth2_frame(seed):
    """Origin: middle of the back on the wall face, z = 0 on the street."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); a, y, m = LB["a"], LB["y"], TIMBER; zw, zf = LB["zw"], LB["zf"]
    for x in (-a, a): T(b, x - .040, x + .040, -.15, zf - .092, -y - .040, -y + .040, m, s("po", x), "v", r=.008); ts(b, (x, -.046, zw - .050), (x, y - .055, zf - .036), .055, .070, m, s("ra", x), checks=0, r=.006); sg = np.sign(x); sweep(b, curve((x - sg * .030, y, 1.92), (x - sg * .045, y, 2.24), (x - sg * .38, y, zf - .085), 9), .042, .050, (0, 1, 0), m, s("bx", x), .5, bevel=.12); sweep(b, curve((x, y + .035, 1.90), (x, y + .055, 2.24), (x, y + .46, zf + .02), 9), .040, .046, (1, 0, 0), m, s("by", x), .5, bevel=.12)
    T(b, -a - .13, a + .13, zf - .092, zf - .012, -y - .036, -y + .036, m, s("fb"), "u", r=.007); T(b, -a - .13, a + .13, zw - .105, zw - .012, .0, .048, m, s("wp"), "u", r=.006); [dbolt(b, W(x, zw - .06, .048), (0, -1, 0), .011, 5) for x in (-.95, -.32, .32, .95)]; rod(b, (0, -.03, zw - .02), (0, y - .03, zf - .012), .012, IRON, 5, 8)
    y0, y1 = 1.30, .66; e = lin(y1, y0 + .05, 5); [T(b, -a - .02, a + .02, LB["top"] - .036, LB["top"], e[k] + .001, e[k + 1] - .001, m, s("tb", k), "u", r=.006, wear=.004) for k in range(4)]; T(b, -a + .040, a - .040, .755, .845, -y - .025, -y + .010, m, s("ap"), "u"); T(b, -a + .040, a - .040, .10, .18, -y - .025, -y + .010, m, s("a2"), "u")
    cut_planks(b, mv(FR, w=-y + .032), -a + .042, a - .042, .12, lambda u: .842, -.0205, 0, s("fp"), .12, .18, mat=P_BLUE, checks=0); core_sheet(b, FR, -a + .05, a - .05, .13, .83, -y + .014, P_BLUE)
    for x in (-a + .02, a - .02): T(b, x - .032, x + .032, -.15, .845, .69, .75, m, s("bl", x), "v"); T(b, x - .020, x + .020, .765, .843, .75, -y - .040, m, s("cr", x), "w"); T(b, x - .020, x + .020, .20, .27, .75, -y - .040, m, s("cs", x), "w")
    boards(b, FL, -a - .02, a + .02, y + .045, -.68, .271, .295, "u", s("sh"), .13, .18); bolt_of_cloth(b, (-.45, -.92, .295 + .075), (1, .05, 0), .72, .075, CANVAS, s("rl")); crate(b, .20, .74, -1.16, -.78, .295, .24, s("cb"), 2)
    [hook(b, (x, y + .040, zf - .055), (0, 1, 0), 5, .005, .07) for x in (-.5, .5)]; tube(b, [(.5 + .045 * math.sin(q), y + .062 + .010 * math.sin(2 * q), zf - .185 + .085 * math.cos(q)) for q in lin(0, 2 * math.pi, 21)[:-1]], .008, ROPE, 6, 5, closed=True); footed(b, .25, .5)
    [ctx.hbox(x - .04, x + .04, y - .04, y + .04, -.15, zf - .01) for x in (-a, a)]; ctx.hbox(-a - .02, a + .02, y - .07, -.66, .75, .88); ctx.hbox(-a, a, y - .035, y + .03, .10, .85); ctx.hbox(-a - .13, a + .13, -.05, 0, zw - .11, zw); ctx.hbox(-a - .13, a + .13, y - .04, y + .04, zf - .092, zf)
    return done(ctx, module=None, pivot="middle of the back on the wall face, z = 0 on the street", connections=[("cloth", (0, 0, 0), (0, 0, 1)), ("wall", (0, 0, zw), (0, 1, 0)), ("counter", (0, -.98, LB["top"]), (0, 0, 1))], view=dict(az=-60, ground_z=0.), close=dict(at=(.7, -1.1, 1.0), az=-52, pitch=12, dist=1.9), notes="Lean-to booth for a lane, 2.36 x 1.36 m: two posts, a wall plate, a boarded counter with a low shelf. The seller stands between counter and wall (0.66 m). Feet reach 0.15 m below the street. Clear height under the cloth 2.27 m.")
def booth2_cloth(seed):
    ctx = Ctx(seed); b = ctx.b; a, y = LB["a"] + .13, LB["y"]; E = slope_cloth(b, -a, a, (-.012, LB["zw"] + .012), (y - .060, LB["zf"] + .006), YELLOW, seed, .040, 41, 13, bays=(-a, -LB["a"], 0, LB["a"], a)); valance(b, E - (0, .003, .003), .17, YELLOW, key_seed(seed, "v"), scal=.24, amp=.05, trim=ROPE)
    for sg in (-1, 1): Y = lin(-.02, y - .058, 25); valance(b, np.c_[np.full(25, sg * a), Y, np.interp(Y, [y - .06, -.012], [LB["zf"] + .004, LB["zw"] + .010])], .14, YELLOW, key_seed(seed, "s", sg), out=(sg, 0, 0), scal=.24, amp=.04, trim=ROPE)
    ctx.hulls.append([(x, y_, z) for x in (-a, a) for y_, z in ((0, LB["zw"]), (0, LB["zw"] + .02), (y - .07, LB["zf"] - .03), (y - .07, LB["zf"] + .02))]); return done(ctx, module=None, pivot="same origin as the frame", connections=[("frame", (0, 0, 0), (0, 0, -1))], view=dict(az=-60, ground_z=0.), close=dict(at=(.7, -1.2, 2.4), az=-52, pitch=10, dist=1.7), notes="Yellow and white cloth with a scalloped edge on three sides.")
def booth2_goods(seed):
    """Three tilted crates of fruit and roots; origin on the counter, middle of its front edge."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed)
    for k, (x, w, kd, r, l) in enumerate(((-.66, .52, "pear", .040, 1), (-.02, .56, "onion", .038, 2), (.62, .50, "beet", .042, 1))):
        q = PBuf(); th = .24; R = rot("x", th); crate(q, -w / 2, w / 2, 0, .40, 0, .125, s("c", k), 2); heap(q, -w / 2 + .03, w / 2 - .03, .03, .37, .022 if l > 1 else .055, r, kd, s("h", k), l); b.merge(q.xform(R, V3(x, .055, .0025))); [T(b, x + e - .02, x + e + .02, .0, .40 * math.sin(th) + .002, -.055 - .40 * math.cos(th), -.055 - .40 * math.cos(th) + .03, TIMBER, s("l", k, e), "v") for e in (-w / 2 + .05, w / 2 - .05)]
        bx(b, (V3(x, .040, .075), rot("x", -.25) @ FR[1]), -.05, .05, -.03, .035, -.003, .004, P_CREAM, 6, r=.001, grime=.2); rod(b, (x, .046, .0), (x, .046, .07), .003, IRON, 4, 6)
        ctx.hulls.append([tuple(R @ V3(e, y, z) + (x, .055, 0)) for e in (-w / 2, w / 2) for y in (0, .4) for z in (0, .14)])
    return done(ctx, module=None, pivot="middle of the front edge of the counter top", connections=[("counter", (0, 0, 0), (0, 0, -1))], view=dict(az=-60, ground_z=-.88, pad=1.1), close=dict(at=(-.1, .2, .1), az=-64, pitch=34, dist=1.4), notes="Three tilted crates with pears, onions and beets and blank price boards.")

# ---------------------------------------------------------------- 0573 awning on lattice arms, 1.90 m
LT = dict(a=.86, L=.44, n=3, up=(-.140, -.075), tilt=math.radians(15.), out=.352, in_=.052)
def _lat(k): d = V3(0, -math.cos(LT["tilt"]), -math.sin(LT["tilt"])); e = V3(0, -math.sin(LT["tilt"]), math.cos(LT["tilt"])); c = LT[k]; h = math.sqrt(LT["L"] ** 2 - c * c); return d, e, c, h, V3(0, *LT["up"])
def _lat_front(k): d, e, c, h, U = _lat(k); return U + d * (c * LT["n"] + .040) + V3(0, 0, -.012)
def lattice_box(seed):
    """Origin: middle, on the wall face, z = 0 at the axis of the roller."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); W2 = .98; T(b, -W2, W2, -.105, .115, .0, .030, P_DEEP, s("bk"), "u", r=.005); th = lin(-.35, math.pi * .62, 14); X_ = lin(-W2 + .004, W2 - .004, 9)
    skin(b, np.stack([np.c_[np.full(14, x), -.078 - .098 * np.cos(th[::-1]) * 1. * (1), .098 * np.sin(th[::-1])] for x in X_], 0), COPPER, 5, .003, .35, wet=.05, swap=True)
    for x in (-W2, W2): prism(b, [(.030 + .0, -.07), (.150, -.07), (.176, -.02), (.170, .05), (.130, .095), (.078, .106), (.030, .100)], (V3(x - (.008 if x > 0 else 0), 0, 0), SIDE(0)[1]), .008, GIRON, s("ep", x), grime=.4); lathe(b, [(0, 0), (.022, 0), (.022, .008), (.012, .012), (.012, .020), (0, .022)], (x, -.078, 0), (np.sign(x), 0, 0), 12, BRASS, 6)
    rod(b, (-W2 + .008, -.078, 0), (W2 - .008, -.078, 0), .040, YELLOW, 6, 16); ring(b, (W2 + .034, -.078, -.018), .018, .005, (0, 1, 0), BRASS, 5, 14, 6)
    d, e, c, h, U = _lat("in_")
    for x in (-LT["a"], LT["a"]):                           # slotted side plates: upper pin fixed, lower pin slides
        lo = U - e * .47; hi = U + e * .035; prism(b, ccw([(.0, lo[2] - .02), (-lo[1] + .012, lo[2] - .004), (-hi[1] + .014, hi[2]), (.0, hi[2] + .02)]), (V3(x - .010, 0, 0), SIDE(0)[1]), .006, GIRON, s("sl", x), grime=.45); bx(b, FR, x - .032, x + .032, lo[2] - .035, hi[2] + .03 - .0, .0, .008, GIRON, 7, "v", r=.002); [dbolt(b, W(x + q, z, .008), (0, -1, 0), .008, 6) for q in (.020,) for z in (lo[2] + .02, lo[2] + .24)]; lathe(b, [(0, -.012), (.010, -.012), (.010, .014), (0, .014)], U + (x, 0, 0), (1, 0, 0), 9, IRON, 6)
    ctx.hbox(-W2, W2, -.178, 0, -.10, .115); [ctx.hbox(x - .032, x + .032, -.13, 0, -.56, -.05) for x in (-LT["a"], LT["a"])]
    return done(ctx, module=None, pivot="middle of the width on the wall face, z = 0 at the roller axis (mount 2.65 to 2.90 m above the street)", connections=[("arms", (0, 0, 0), (0, -1, 0)), ("crank", (W2 + .034, -.078, -.018), (1, 0, 0)), ("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-2.70, pad=1.1), close=dict(at=(.75, -.05, -.1), az=-50, pitch=4, dist=1.4), notes="Copper-covered roller box with slotted side plates for an awning of 1.90 m on lattice arms. With the roller axis 2.70 m above the street the cloth edge hangs 2.19 m and the arms close to the wall 2.08 m above it.")
def _lattice_arms(seed, k):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); d, e, c, h, U = _lat(k); n = LT["n"]; F = _lat_front(k)
    for x in (-LT["a"], LT["a"]):
        P = [U + d * c * i + (x, 0, 0) for i in range(n + 1)]; Q = [p - e * h for p in P]
        for i in range(n): [ts(b, p + (o, 0, 0) - (q - p) / LT["L"] * .012, q + (o, 0, 0) + (q - p) / LT["L"] * .012, .005, .020, GIRON, s(x, i, o), up=np.cross((1, 0, 0), q - p), checks=0, r=.001, step=2.) for p, q, o in ((P[i], Q[i + 1], -.0035), (Q[i], P[i + 1], .0035))]
        for p in P + Q + [(P[i] + Q[i + 1]) / 2 for i in range(n)]: lathe(b, [(0, -.011), (.007, -.010), (.008, -.006), (.008, .006), (.007, .010), (0, .011)], p, (1, 0, 0), 8, IRON, 5)
        ts(b, P[-1] + (0, .006, .002), F + (x, 0, 0), .012, .024, GIRON, s("en", x), up=(1, 0, 0), checks=0, r=.001, step=2.); ts(b, P[-1] + e * .02, Q[-1] - e * .02, .006, .022, GIRON, s("ev", x), up=(1, 0, 0), checks=0, r=.001, step=2.)
    rod(b, F + (-.955, 0, 0), F + (.955, 0, 0), .015, IRON, 5, 12); [lathe(b, [(0, 0), (.017, 0), (.021, .008), (.017, .020), (0, .024)], F + (x, 0, 0), (np.sign(x), 0, 0), 10, BRASS, 6) for x in (-.953, .953)]
    if k == "in_": E = slope_cloth(b, -.93, .93, (-.105, .044), (F[1] - .012, F[2] + .018), YELLOW, s("cl"), .004, 31, 4); valance(b, E - (0, .003, .004), .15, YELLOW, s("va"), scal=.21, amp=.045, trim=ROPE)
    ys = sorted((F[1] - .02, U[1])); [ctx.hulls.append([(x + o, *(p)) for o in (-.012, .012) for p in ((U + e * .02)[1:], (U - e * (h + .02))[1:], (U + d * c * n + e * .02)[1:], (U + d * c * n - e * (h + .02))[1:])]) for x in (-LT["a"], LT["a"])]; ctx.hbox(-.955, .955, F[1] - .017, F[1] + .017, F[2] - .017, F[2] + .017)
    return done(ctx, module=None, pivot="same origin as the roller box", connections=[("box", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-2.70, pad=1.1), close=dict(at=(.8, F[1] * .6, -.3), az=-28, pitch=4, dist=1.3), notes=("Lattice arms pushed out, reach %.2f m. Use with LatticeAwning_ClothOut." if k == "out" else "Lattice arms folded, reach %.2f m, with the short end of the cloth. Exchange for ArmsOut and ClothOut when the awning is open.") % -F[1])
lattice_out, lattice_in = (lambda seed: _lattice_arms(seed, "out")), (lambda seed: _lattice_arms(seed, "in_"))
def lattice_cloth(seed):
    ctx = Ctx(seed); b = ctx.b; F = _lat_front("out"); E = slope_cloth(b, -.93, .93, (-.105, .044), (F[1] - .012, F[2] + .018), YELLOW, seed, .030, 35, 11); valance(b, E - (0, .003, .004), .15, YELLOW, key_seed(seed, "v"), scal=.21, amp=.045, trim=ROPE); ctx.hulls.append([(x, y, z) for x in (-.93, .93) for y, z in ((-.10, .03), (-.10, .05), (F[1] - .02, F[2] - .02), (F[1] - .02, F[2] + .02))])
    return done(ctx, module=None, pivot="same origin as the roller box", connections=[("box", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-2.70, pad=1.1), close=dict(at=(.6, -.9, -.25), az=-54, pitch=8, dist=1.4), notes="Cloth of the open awning with a scalloped edge.")

# ---------------------------------------------------------------- 0574 fixed wedge awning with closed cheeks, 1.50 m
def wedge2(seed):
    """Origin: middle of the width on the wall face, z = 0 at the lower frame line."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); a = .75; n = 13; c = curve((0, -.030, .66), (0, -.150, .135), (0, -.80, .022), n)[:, 1:]; T(b, -a - .03, a + .03, .615, .690, .0, .030, P_DEEP, s("wb"), "u", r=.005); [T(b, x - .024, x + .024, -.05, .616, .0, .026, P_DEEP, s("ws", x), "v", r=.004) for x in (-a - .004, a + .004)]
    for x in lin(-a + .010, a - .010, 5): tube(b, np.c_[np.full(n, x), c - (0, .010)], .0065, IRON, 6, 5); abs(x) > a * .9 and rod(b, (x, -.02, .012), (x, -.80, .012), .0075, IRON, 6, 8)
    rod(b, (-a + .010, -.800, .012), (a - .010, -.800, .012), .009, IRON, 6, 9); X_ = lin(-a, a, 25); skin(b, np.stack([np.c_[np.full(n, x), c[:, 0], c[:, 1] + .003 * math.sin(9 * x)] for x in X_], 0)[::-1], STRIPE, 5, .003, .35, shade=.55, swap=True)
    for sg in (-1, 1): V = lin(0, 1, 6); skin(b, np.stack([np.stack([np.r_[sg * (a + .0035), y, z * (1 - v) + .004 * v] for v in V]) for y, z in c], 0)[::sg], STRIPE, 6, .003, .35, shade=.55, swap=True)          # closed cheeks
    valance(b, np.c_[lin(-a - .009, a + .009, 25), np.full(25, -.806), np.full(25, .024)], .15, STRIPE, s("v0"), scal=.215, amp=.045, trim=ROPE); [valance(b, np.c_[np.full(21, sg * (a + .004)), lin(-.811, -.035, 21), np.linspace(.024, .010, 21)], .15, STRIPE, s("v", sg), out=(sg, 0, 0), scal=.215, amp=.045, trim=ROPE) for sg in (-1, 1)]
    ctx.hulls.append([(x, y, z) for x in (-a - .01, a + .01) for y, z in ((0, -.13), (-.82, -.13), (0, .69), (-.82, .03), (-.12, .42))]); return done(ctx, module=None, pivot="middle of the width on the wall face, z = 0 at the lower frame line (mount at least 2.30 m above the ground)", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-2.40, pad=1.05), close=dict(at=(.5, -.5, .1), az=-50, pitch=8, dist=1.5), notes="Fixed striped awning over a single door or small window: hollow curve, closed cheeks, reach 0.80 m. The scalloped edge hangs 0.13 m below z = 0.")

# ---------------------------------------------------------------- 0575 upright blade sign between two short arms
def blade2(seed):
    """Origin: middle of the height on the wall face."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); y0, y1, H = .13, .56, .50; ym = (y0 + y1) / 2; w = (y1 - y0) / 2; pr = [(-H, w * .55), (-H + .035, w * .80), (-H + .085, w), (H - .09, w), (H - .045, w * .80), (H - .02, w * .42), (H, w * .30)]; t = .040
    f0 = (V3(.5 * t, 0, 0), sf(0)[1]); splat(b, f0, -ym, pr, t, 0, P_DEEP, s("bd"), .45)
    for fr in ((V3(.5 * t, 0, 0), sf(0)[1]), (V3(-.5 * t, 0, 0), SIDE(0)[1])): u0, u1 = (-y1, -y0) if fr[1][1, 0] > 0 else (y0, y1); T(b, u0 + .050, u1 - .050, -H + .125, H - .125, -.004, .0055, P_CREAM, s("fd", u0), "v", fr, r=.002, grime=.25, shade=.6); mould(b, fr, u0 + .044, u1 - .044, -H + .119, H - .119, .003, P_DEEP, s("mo", u0), .015); [relief_leaf(b, fr, (u0 + u1) / 2, z, a, .085, .030, .009, P_DEEP, 5, .0) for z, a in ((H - .108, math.pi / 2 + .9), (H - .108, math.pi / 2 - .9), (-H + .108, -math.pi / 2 + .9), (-H + .108, -math.pi / 2 - .9))]
    for z, sg in ((H - .075, 1), (-H + .075, -1)):          # forged arms with a clip round the board
        [bx(b, sf(0), -y0 - .10, -.012, z - .006, z + .006, o - .003, o + .003, IRON, 6, r=.001) for o in (-t / 2 - .0035, t / 2 + .0035)]; bx(b, FR, -.030, .030, z - .055, z + .055, 0, .010, IRON, 7, "v", r=.002); [dbolt(b, W(0, z + q, .010), (0, -1, 0), .008, 5) for q in (-.036, .036)]; bx(b, FR, -t / 2 - .0065, t / 2 + .0065, z - .006, z + .006, .008, .016, IRON, 8, r=.001); [dbolt(b, (o, -y0 - .07, z), (np.sign(o), 0, 0), .007, 5) for o in (-t / 2 - .0065, t / 2 + .0065)]
        P = scroll(.048, 1.35, -math.pi / 2 if sg > 0 else math.pi / 2, 20, .22); P = P * (1, 1) if sg > 0 else P * (1, 1); c0 = A([-.070, z - sg * .006 + (.048 if sg > 0 else -.048) * -1 * 0]); pts = [(0, -.070 + q[0] * (1 if sg > 0 else 1), z - sg * .058 + q[1] * -1 * 1) for q in P]; tube(b, pts, lin(.0055, .0035, 20), IRON, 6, 9); e = max(pts, key=lambda q: sg * q[2]); rod(b, (-t / 2 - .0065, e[1], e[2] + sg * .005), (t / 2 + .0065, e[1], e[2] + sg * .005), .006, IRON, 6, 8)
    q = A([(0, -ym + sg_ * hw, z) for sg_, L_ in ((-1, pr[3:]), (1, pr[3:][::-1])) for z, hw in L_]); sweep(b, q + (0, 0, .004), t + .020, .004, (1, 0, 0), COPPER, 5, .4)
    ctx.hbox(-t / 2 - .01, t / 2 + .01, -y1, -y0, -H, H + .01); ctx.hbox(-.03, .03, -y0, 0, -H + .02, -H + .13); ctx.hbox(-.03, .03, -y0, 0, H - .13, H - .02)
    return done(ctx, module=None, pivot="middle of the height on the wall face", connections=[("wall", (0, 0, 0), (0, 1, 0)), ("board_left", (-t / 2 - .0055, -ym, 0), (-1, 0, 0)), ("board_right", (t / 2 + .0055, -ym, 0), (1, 0, 0))], view=dict(az=-40, ground_z=-2.85, pad=1.1), close=dict(at=(0, -.3, .25), az=-32, pitch=4, dist=1.2), notes="Upright board, 0.43 x 1.00 m, held between two short forged arms: for lanes where a hanging board would be too wide. Both faces are blank. Copper strip on the shaped head. Mount the middle at 2.75 m or higher.")

# ---------------------------------------------------------------- 0576 round pilaster
def _drum(b, a0, a1, z0, z1, r0, r1, seed, corner, n=17, amp=.0035, chip=.007, mat=LIME, moss=0.):
    """One stone of a round shaft: part of a disc between the angles a0..a1, closed towards the wall."""
    t = lin(a0, a1, n); zz = [(z0, -chip), (z0 + chip, 0), (z0 + (z1 - z0) * .35, 0), (z0 + (z1 - z0) * .7, 0), (z1 - chip, 0), (z1, -chip)]; g = np.random.default_rng(seed); o = g.uniform(-9, 9, 3); R_ = []
    for z, d in zz:
        r = r0 + (r1 - r0) * (z - z0) / (z1 - z0) + d; P = np.c_[r * np.cos(t), r * np.sin(t), np.full(n, z)]; P[1:-1, :2] *= (1 - amp / r * 2 * noise3(P * 7 + o, 3))[1:-1, None]; R_.append(np.vstack([P, [(0, 0, z)]]) if corner else P)
    loft_out(b, R_, mat, seed, .45, moss=moss)
def _roundpil(seed, corner):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); a0, a1 = (math.pi / 2, 2 * math.pi) if corner else (math.pi, 2 * math.pi); e = .285; r = np.random.default_rng(seed)
    def block(z0, z1, h, k, moss=0., **q):                  # square stones of foot and head
        bx(b, FR, -h, h, z0 + .003, z1 - .003, .0, h, LIME, s("bl", k), hewn=True, moss=moss, grime=.5, **q)
        if corner: bx(b, SIDE(0), -.30, -.004, z0 + .003, z1 - .003, .0, h - .002, LIME, s("bs", k), hewn=True, moss=moss, grime=.5, **q)
    block(ZB, .12, e, 0, .25, r=.016, amp=.005, chips=.012); block(.12, .335, e - .022, 1, .1, r=.014, amp=.004, chips=.010)
    for z0, z1, p in ((.335, .425, (.236, .250, .236)), (.425, .455, (.212, .206, .212))): t = lin(a0, a1, 21); loft_out(b, [np.vstack([np.c_[q * np.cos(t), q * np.sin(t), np.full(21, z)]] + ([[(0, 0, z)]] if corner else [])) for z, q in zip(lin(z0, z1, 7), (p[0] + (p[1] - p[0]) * np.sin(lin(0, math.pi, 7))))], LIME, s("to", z0), .45)
    zz = lin(.455, 2.565, 6); rr = lambda z: .200 - .018 * ((z - .455) / 2.11) ** 1.6
    for k in range(5): _drum(b, a0, a1, zz[k] + .003, zz[k + 1] - .003, rr(zz[k]), rr(zz[k + 1]), s("dr", k), corner)
    prof = [(2.565, .196), (2.580, .208), (2.600, .208), (2.615, .190), (2.660, .190), (2.690, .200), (2.740, .232), (2.780, .258), (2.796, .262)]; t = lin(a0, a1, 21); loft_out(b, [np.vstack([np.c_[q * np.cos(t), q * np.sin(t), np.full(21, z)]] + ([[(0, 0, z)]] if corner else [])) for z, q in prof], LIME, s("ca"), .4)
    be = .50; fl = lambda q: (V3(.190 * math.cos(q), .190 * math.sin(q), 2.655), np.stack([(-math.sin(q), math.cos(q), 0), (math.sin(be) * math.cos(q), math.sin(be) * math.sin(q), math.cos(be)), (math.cos(be) * math.cos(q), math.cos(be) * math.sin(q), -math.sin(be))], 1)); [relief_leaf(b, fl(q), 0, .002, math.pi / 2, .118, .082, .020, LIME, k, -.0035) for k, q in enumerate(np.arange(a0 + math.pi / 12, a1, math.pi / 6))]          # plain leaves on the bell
    block(2.796, 2.90, e - .012, 2, r=.012, amp=.003, chips=.008); block(2.90, HS, e, 3, r=.012, amp=.003, chips=.008); footed(b, .5, .5)
    ctx.hbox(-e, e, -e, 0, ZB, .335); ctx.hbox(-.20, .20, -.20, 0, .335, 2.62); ctx.hbox(-e, e, -e, 0, 2.62, HS); corner and [ctx.hbox(-q, 0, 0, .30 if q > .25 else .20, z0, z1) for q, z0, z1 in ((e, ZB, .335), (.20, .335, 2.62), (e, 2.62, HS))]
    return done(ctx, module=None, pivot="on the joint between two bays, wall face, floor level" if not corner else "outer corner of the wall, floor level", connections=[("wall", (0, 0, 0), (0, 1, 0))] + ([("side", (0, 0, 0), (1, 0, 0))] if corner else []), view=dict(az=-60 if not corner else -118, ground_z=ZS), close=dict(at=(0, -.1, 2.55), az=-60 if not corner else -118, pitch=-2, dist=1.5), notes=("Half-round stone pilaster, shaft 0.40 m, foot and head 0.57 m broad, 3.00 m high with a foot to 0.30 m below the floor. Covers the joint between two bays." if not corner else "Three-quarter round pilaster for the end of a row; wraps the corner and covers the end of a 0.30 m wall."))
roundpil_mid, roundpil_corner = (lambda seed: _roundpil(seed, False)), (lambda seed: _roundpil(seed, True))

# ---------------------------------------------------------------- 0577 slim tile band, 0.13 m
TBH = .130
def _band_tile(b, f, u0, u1, kind, seed):
    """One tile of the band: kind 0 = raised lozenge, 1 = shallow bowl with a bead."""
    v0, v1 = .0215, .1085; m = CREAM if kind else GLAZE; bx(b, f, u0 + .001, u1 - .001, v0, v1, .003, .0155, m, seed, r=.002, grime=.3); cu, cv, a, c = (u0 + u1) / 2, (v0 + v1) / 2, (u1 - u0) / 2 - .009, (v1 - v0) / 2 - .008
    if kind == 0:
        q = A([(cu - a, cv, .0145), (cu, cv - c, .0145), (cu + a, cv, .0145), (cu, cv + c, .0145), (cu - .006, cv, .0265), (cu, cv - .006, .0265), (cu + .006, cv, .0265), (cu, cv + .006, .0265)]); F = A([(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)]); uv = q[:, :2] / TILE_M[CREAM]; b.add(q @ f[1].T + f[0], F, uv[F], [.05, 0, .2, .5], CREAM)
    else: boss(b, [(0, .0235), (.007, .0225), (.010, .0165), (.024, .0170), (.031, .0205), (.036, .0195), (.0385, .0145)], P3(f, cu, cv, 0), f[1][:, 2], 18, GLAZE, seed)
def _band_bars(b, f, u0, u1, seed, e0=0., e1=0.):
    """Rounded nosings above and below the tiles; e0, e1 = mitres at the ends."""
    for k, v in enumerate((.0105, .1195)): n = 7; th = lin(-math.pi / 2, math.pi / 2, n); R_ = [[P3(f, u + e * (.0225 * math.cos(q)), v + .0100 * math.sin(q), .0225 * math.cos(q) + .002) for q in th] for u, e in ((u0, e0), (u1, e1))]; loft_out(b, R_, GLAZE, seed + k, .3)
def band2_1m(seed):
    ctx = Ctx(seed); b = ctx.b; bx(b, FR, .0005, .9995, .002, TBH - .002, .0, .006, GRIT, 3, r=0, grime=.6); [_band_tile(b, FR, k * .1, (k + 1) * .1, k % 2, key_seed(seed, k) % 999) for k in range(10)]; [_band_bars(b, FR, k * .25 + .0007, (k + 1) * .25 - .0007, 5 + 3 * k) for k in range(4)]
    ctx.hbox(0, 1, -.025, 0, 0, TBH); return done(ctx, module=(1., 0, TBH), tiles=("x",), pivot="lower left corner on the wall face", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0))], view=dict(az=-64, ground_z=-1.2, pad=1.05), close=dict(at=(.35, 0, .065), az=-60, pitch=14, dist=.7), notes="Slim glazed band, 0.13 m high and 26 mm thick: raised lozenges and round bowls in turn between two rounded nosings. Repeats every 0.20 m, tiles in x.")
def band2_corner(seed):
    ctx = Ctx(seed); b = ctx.b; fx = SIDE(0); bx(b, FR, -.002, .1, .002, TBH - .002, .0, .006, GRIT, 3, r=0, grime=.6); bx(b, fx, -.1, .0, .002, TBH - .002, .0, .0058, GRIT, 3, r=0, grime=.6); _band_tile(b, FR, .012, .1, 0, 5); _band_tile(b, fx, -.1, -.012, 0, 6); _band_bars(b, FR, .0, .0993, 5, e0=-1.); _band_bars(b, fx, -.0993, .0, 7, e1=1.)
    c = lin(math.pi, 1.5 * math.pi, 9); P = np.stack([np.c_[.012 + .0275 * np.cos(c), .012 + .0275 * np.sin(c), np.full(9, z)] for z in (.0215, .0235, .1065, .1085)], 1); loft_out(b, [np.vstack([np.c_[.012 + q * np.cos(c), .012 + q * np.sin(c), np.full(9, z)], [(.012, .002, z), (.002, .002, z), (.002, .012, z)]]) for z, q in ((.0215, .0255), (.0235, .0275), (.1065, .0275), (.1085, .0255))], CREAM, 8, .3)
    ctx.hbox(-.025, .1, -.025, 0, 0, TBH); ctx.hbox(-.025, 0, 0, .1, 0, TBH); return done(ctx, module=None, pivot="outer corner of the wall, lower edge", connections=[("run_x", (.1, 0, 0), (1, 0, 0)), ("run_y", (0, .1, 0), (0, 1, 0))], view=dict(az=-120, ground_z=-1.2, pad=1.6), close=dict(at=(0, 0, .065), az=-128, pitch=14, dist=.5), notes="Outer corner, 0.10 m on either wall, with a rounded edge tile.")
def band2_end(seed):
    ctx = Ctx(seed); b = ctx.b; bx(b, FR, .0005, .044, .002, TBH - .002, .0, .006, GRIT, 3, r=0, grime=.6); bx(b, FR, .001, .030, .0215, .1085, .003, .0155, CREAM, 5, r=.002, grime=.3); th = lin(-math.pi / 2, math.pi / 2, 7); path = [(.0007, .0105, 0.), (.0355, .0105, -1.), (.0355, .1195, -1.), (.0007, .1195, 0.)]
    _band_bars(b, FR, .0007, .0245, 5); bx(b, FR, .0245, .0445, .0008, TBH - .0008, .002, .0235, GLAZE, 6, "v", r=.008, grime=.3)
    ctx.hbox(0, .045, -.025, 0, 0, TBH); return done(ctx, module=None, pivot="lower corner on the wall face, joins the end of a run", connections=[("start", (0, 0, 0), (-1, 0, 0))], view=dict(az=-60, ground_z=-1.2, pad=2.2), close=dict(at=(.02, 0, .065), az=-50, pitch=12, dist=.45), notes="End piece, 4.5 cm. Turn it by 180 degrees about Y for the left end.")

# ---------------------------------------------------------------- 0578 number plaque in an arched niche
def _niche_stone(b, seed, w=.30, h=.42, aw=.175, z0=-.155, zs=.055):
    s = Sd(seed); r = aw / 2; P = [(-r, z0), (0, z0), (r, z0), (r, (z0 + zs) / 2)] + [(r * math.cos(t), zs + r * math.sin(t)) for t in lin(0, math.pi, 13)] + [(-r, (z0 + zs) / 2)]; P = A(P); O_ = []
    for x, z in P: k = max(abs(x) / (w / 2), (z - .0) / (h / 2) if z > 0 else -z / (h / 2)); O_.append((x / k, z / k))
    O_ = A(O_)
    for c in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)): O_[np.argmin(((O_ - c) ** 2).sum(1))] = c
    ringplate(b, mv(FR, w=.060), O_, P, .060, LIME, s("rp"), .45, .05); sweep(b, [W((r + .017) * math.cos(t), zs + (r + .017) * math.sin(t), .061) for t in lin(math.pi, 0, 15)], .016, .020, (0, 1, 0), LIME, s("hm"), .5, bevel=.25); bx(b, FR, -r - .040, r + .040, z0 - .030, z0 + .002, .0, .082, LIME, s("sl"), hewn=True, r=.007, amp=.0015, chips=.004, grime=.55); [bx(b, FR, *sorted((q * (r + .008), q * (r + .028))), zs - .022, zs + .002, .050, .073, LIME, 6, r=.003, grime=.5) for q in (-1, 1)]
    return P
def niche2(seed):
    ctx = Ctx(seed); b = ctx.b; P = _niche_stone(b, seed); prism(b, P * (1.004, 1.0), mv(FR, w=.018), .016, CREAM, 5, grime=.35); Q = A(inset_poly(ccw(P), .010)); tube(b, [(x, -.0185, z) for x, z in Q], .0028, GLAZE, 6, 6, closed=True); digit(b, "7", (.002, -.012), .122, 6, .0195, t=.062)
    ctx.hbox(-.15, .15, -.082, 0, -.21, .21); return done(ctx, module=None, pivot="middle of the back, on the wall face", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-64, ground_z=-1.7, pad=1.6), close=dict(at=(0, 0, 0), az=-68, pitch=8, dist=.8), notes="Upright stone, 0.30 x 0.42 m, with an arched niche 4 cm deep, a small ledge and one figure in raised glaze: number 7. NichePlaque_Blank takes one loose number tile of ORRA-0487.")
def niche2_blank(seed):
    ctx = Ctx(seed); b = ctx.b; P = _niche_stone(b, seed); prism(b, P * (1.004, 1.0), mv(FR, w=.0145), .013, PLASTER, 5, grime=.5); [bx(b, FR, a, c, d, e, .010, .022, GLAZE, 6 + k, "u" if k < 2 else "v", r=.002) for k, (a, c, d, e) in enumerate(((-.060, .060, -.093, -.084), (-.060, .060, .069, .078), (-.0605, -.0515, -.0835, .0685), (.0515, .0605, -.0835, .0685)))]
    ctx.hbox(-.15, .15, -.082, 0, -.21, .21); return done(ctx, module=None, pivot="middle of the back, on the wall face", connections=[("wall", (0, 0, 0), (0, 1, 0)), ("tile", (0, -.0145, -.0075), (0, -1, 0))], view=dict(az=-64, ground_z=-1.7, pad=1.6), close=dict(at=(0, 0, 0), az=-68, pitch=8, dist=.8), notes="Same stone with an empty glazed edging, 10.3 x 15.3 cm inside, for one loose number tile of ORRA-0487 (9.4 x 15 cm).")

# ---------------------------------------------------------------- 0579 tall slim show case with a lift sash
LC = dict(a=.30, H=1.50, d=.215, zs=.055, sh=.735)
def lift_case(seed):
    """Origin: middle of the width on the wall face, z = 0 at the lower edge."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); a, H, d, m = LC["a"], LC["H"], LC["d"], P_DEEP; boards(b, FR, -a + .02, a - .02, .02, H - .02, .002, .014, "v", s("bk"), .11, .16, mat=P_CREAM); core_sheet(b, FR, -a + .02, a - .02, .02, H - .02, .008, P_CREAM)
    [T(b, *sorted((q * (a - .0008), q * (a - .026))), .0, H, .0, d - .0175, m, s("sd", q), "v", r=.004) for q in (-1, 1)]; T(b, -a + .026, a - .026, .0, .030, .0, d - .004, m, s("bt"), "u"); T(b, -a + .026, a - .026, H - .030, H, .0, d - .004, m, s("tp"), "u"); T(b, -a - .030, a + .030, -.030, .003, .0, d + .034, m, s("sl"), "u", r=.010)
    [T(b, *sorted((q * a, q * (a - .050))), .001, H, d - .0235, d, m, s("st", q), "v", r=.004) for q in (-1, 1)]; [T(b, *sorted((q * (a - .026), q * (a - .044))), .03, H - .03, d - .062, d - .055, m, s("gd", q), "v", r=.002) for q in (-1, 1)]
    f = mv(FR, w=d); u = a - .050; zm = LC["zs"] + LC["sh"] - .020; T(b, -u, u, .0305, LC["zs"] - .002, -.0225, -.001, m, s("r0"), "u", f); T(b, -u, u, H - .075, H - .001, -.0225, -.001, m, s("r1"), "u", f); T(b, -u, u, zm, zm + .034, -.0225, -.001, m, s("rm"), "u", f); glazed_fill(b, b, f, -u, u, zm + .034, H - .075, m, s("gf"), 2, (.5,), .022, .016)
    for k, z in enumerate((.42, .79, 1.16)): T(b, -a + .026, a - .026, z - .016, z, .014, .125, m, s("sh", k), "u", r=.003); [T(b, x - .009, x + .009, z - .06, z - .0155, .013, .09, m, s("sb", k, x), "w", r=.002) for x in (-.22, .22)]
    O = W(0, H + .012, d + .050); th = math.atan2(.085, d + .050); R = np.stack([(1., 0, 0), (0, math.cos(th), math.sin(th)), (0, -math.sin(th), math.cos(th))], 1); T(b, -a - .035, a + .035, .0, math.hypot(.085, d + .05) - .004, -.016, .0, m, s("rf"), "u", (O, R)); sheet(b, (O, R), -a - .045, a + .045, -.012, math.hypot(.085, d + .05), .004, COPPER, 6, 9, 4, .0015); prism(b, ccw([(.0, H - .002), (d - .004, H - .002), (d - .004, H + .012), (.0, H + .080)]), SIDE(-a + .004), 2 * a - .008, m, s("rg"), grime=.45)
    [console(b, x, -.235, -.0265, d - .03, .055, m, s("co", x)) for x in (-a + .06, a - .06)]
    [ctx.hbox(*sorted((q * a, q * (a - .026))), -d, 0, 0, H) for q in (-1, 1)]; ctx.hbox(-a, a, -.02, 0, 0, H); ctx.hbox(-a - .03, a + .03, -d - .034, 0, -.03, .03); ctx.hbox(-a - .04, a + .04, -d - .05, 0, H - .03, H + .09); ctx.hbox(-u, u, -d, -d + .024, zm, H)
    return done(ctx, module=None, pivot="middle of the width on the wall face, z = 0 at the lower edge (mount 0.75 m above the floor)", connections=[("slide", (0, -d + .0255, LC["zs"]), (0, 0, 1)), ("wall", (0, 0, .75), (0, 1, 0)), ("goods", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.90, pad=1.05), close=dict(at=(0, -.1, .85), az=-62, pitch=8, dist=1.5), notes="Tall slim wall case, 0.60 x 1.50 m, 0.22 m deep, on two scrolled brackets under a small copper roof. The lower sash lifts behind the fixed upper light. Four shelf levels.")
def lift_sash(seed):
    ctx = Ctx(seed); b = ctx.b; u, h = LC["a"] - .029, LC["sh"]; glazed(b, b, FR, -u, u, .0, h, P_DEEP, seed, 2, (.5,), .032, .042, .030, .024, .016, tongue=False); [(rose(b, FR, x, .021, 0, .014), tube(b, curve(W(x - .022, .021, 0), W(x, .021, .030), W(x + .022, .021, 0), 7), .004, BRASS, 6, 5)) for x in (-.12, .12)]
    ctx.hbox(-u, u, .0, .024, 0, h); return done(ctx, module=None, pivot="middle of the lower edge on the front face", connections=[("slide", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.95, pad=1.05), close=dict(at=(0, 0, .2), az=-60, pitch=10, dist=.9), notes="Lower sash. Slides up by up to 0.66 m behind the fixed light.")
def lift_goods(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); y = -.075; pot(b, (-.13, y, .0302), .27, .062, GLAZE, 5, "bottle", 16); pot(b, (.02, y - .01, .0302), .19, .058, CREAM, 6, "lidded", 16); pot(b, (.16, y, .0302), .30, .055, TERRA, 7, "vase", 16)
    [lobox(b, (.17 - .01 * k, .085, .024), (-.12 + .004 * k, y + .004, .4205 + .012 + .0242 * k), rot("z", .04 * k), (LINEN, CANVAS, STRIPE, LINEN)[k], 5 + k, .0015, .3) for k in range(4)]; bolt_of_cloth(b, (.12, y + .004, .4205 + .036), (1, 0, 0), .20, .035, YELLOW, 6); bolt_of_cloth(b, (.12, y + .004, .4205 + .105), (1, .03, 0), .20, .033, CANVAS, 7)
    shelf_pots(b, (-.18, -.06, .06, .18), y, .790, 5, (.10, .16), (CREAM, GLAZE, TERRA), ("bowl", "jar", "crock", "bottle"), rmax=.045); shelf_pots(b, (-.15, .0, .15), y, 1.160, 8, (.15, .21), (TERRA, GLAZE, CREAM), ("urn", "lidded", "jar"), rmax=.055)
    ctx.hbox(-.22, .22, -.13, -.02, .03, .34); ctx.hbox(-.22, .22, -.13, -.02, .79, .96); return done(ctx, module=None, pivot="same origin as the case", connections=[("case", (0, 0, 0), (0, 0, -1))], view=dict(az=-60, ground_z=-.90, pad=1.05), close=dict(at=(0, -.07, .55), az=-66, pitch=8, dist=1.2), notes="Pottery and folded cloth for the four levels of the case.")

# ---------------------------------------------------------------- 0580 night-shift lamp with a turning half shade
TL2 = dict(y=-.165, R=.092, h=.215)
def turn_body(seed):
    """Origin: wall face at the middle of the lamp."""
    ctx = Ctx(seed); b = ctx.b; y = TL2["y"]; c = V3(0, y, 0); z0 = -.108
    boss(b, [(0, .016), (.030, .015), (.044, .010), (.052, .004), (.052, -.002), (0, -.002)], (0, 0, -.165), (0, -1, 0), 20, GIRON, 5); sweep(b, curve((0, -.010, -.165), (0, y * 1.02, -.172), (0, y, -.125), 9), .018, .016, (1, 0, 0), GIRON, 6, .5, bevel=.25); bx(b, FR, -.026, .026, .090, .205, .0, .008, GIRON, 7, "v", r=.002); sweep(b, curve((0, -.006, .185), (0, y * .9, .215), (0, y, .172), 9), .014, .012, (1, 0, 0), GIRON, 8, .5, bevel=.25); [dbolt(b, W(0, z, .008), (0, -1, 0), .007, 5) for z in (.108, .150)]
    lathe(b, [(0, -.130), (.034, -.130), (.060, -.122), (.082, -.116), (.084, -.108), (.070, -.106), (0, -.106)], c, n=24, mat=GIRON, seed=5); lathe(b, [(0, -.1062), (.058, -.1062), (.0585, .105), (0, .105)], c, n=20, mat=GLOW, seed=6)          # burning glass
    lathe(b, [(0, .1048), (.074, .1048), (.100, .106), (.104, .110), (.098, .118), (.070, .138), (.040, .155), (.028, .160), (.028, .172), (.016, .180), (0, .182)], c, n=24, mat=COPPER, seed=7, along=True, ref=(1, 0, 0)); [rod(b, c + (.066 * math.cos(q), .066 * math.sin(q), -.107), c + (.066 * math.cos(q), .066 * math.sin(q), .106), .0032, BRASS, 5, 6) for q in np.arange(4) * math.pi / 2 + .4]; [ring(b, c + (0, 0, z), .066, .003, (0, 0, 1), BRASS, 5, 24, 5) for z in (-.035, .035)]
    ctx.hbox(-.105, .105, y - .105, y + .105, -.13, .18); ctx.hbox(-.03, .03, y + .1, 0, -.21, .21)
    return done(ctx, module=None, pivot="wall face at the middle of the lamp (mount 2.0 to 2.3 m above the floor)", connections=[("axis", (0, y, 0), (0, 0, 1)), ("light", (0, y, 0), (0, -1, 0)), ("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-2.1, pad=1.5), close=dict(at=(0, y, 0), az=-60, pitch=6, dist=.85), notes="Small wall lamp that shows whether a shop works at night. The burning glass is its own slot (M_BM_LampGlow, emissive). Place a point light at the connection 'light' and switch it with the shade.")
def turn_shade(seed):
    """Half shell; the closed side lies towards +Y (the wall) at 0 degrees."""
    ctx = Ctx(seed); b = ctx.b; r = TL2["R"] - .010; t = lin(-.10, math.pi + .10, 21); Z_ = lin(-.1045, .1035, 7); skin(b, np.stack([np.c_[np.full(7, r * math.cos(q)), np.full(7, r * math.sin(q)), Z_] for q in t], 0), GIRON, 5, .0025, .4); [tube(b, [(r * math.cos(q), r * math.sin(q), z) for q in lin(-.10, math.pi + .10, 21)], .0036, BRASS, 6, 6) for z in (-.1005, .0995)]
    [tube(b, [(r * math.cos(q), r * math.sin(q), z) for z in (-.1005, .0995)], .0036, BRASS, 6, 6) for q in (-.10, math.pi + .10)]; q = -.10; tube(b, [(r * math.cos(q), r * math.sin(q), .0), (r * 1.22, -.012, .0), (r * 1.42, -.014, -.012)], .0034, BRASS, 6, 7); lathe(b, [(0, -.010), (.007, -.008), (.010, 0), (.007, .008), (0, .010)], (r * 1.46, -.014, -.014), (1, 0, -.6), 10, BRASS, 8)
    ctx.hulls += [[(r * math.cos(q) * k, r * math.sin(q) * k, z) for q in lin(a, c, 4) for k in (.97, 1.05) for z in (-.105, .104)] for a, c in ((-.1, 1.0), (1.0, 2.14), (2.14, math.pi + .1))]
    return done(ctx, module=None, pivot="vertical axis of the lamp, middle of the height", connections=[("axis", (0, 0, 0), (0, 0, 1))], view=dict(az=-120, ground_z=-2.1, pad=1.5), close=dict(at=(0, 0, 0), az=-130, pitch=10, dist=.7), notes="Turning half shade with a small lever. 0 degrees = lamp open to the street (night shift works), 180 degrees about Z = lamp covered.")
