"""Sheltered mounting, first half: ORRA-1981 to 1990 (V4). Signs that stand under a roof of their own, in a niche, below a beam or behind glass."""
from wy_base import *

@lean(.75)
def welcome_bench(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, zt = 1.32, 2.22; g = PBuf()
    for e in (-1, 1): foot(b, e * hx, 0, .34, .16, s("f", e)); post(b, e * hx, 0, .15, zt, .15, s("p", e)); beam(b, (e * hx, -.56, zt + .06), (e * hx, .56, zt + .06), .12, .13, OILED, s("cb", e), **SGK); [beam(b, (e * hx, d * .055, zt - .46), (e * hx, d * .44, zt + .005), .085, .075, OILED, s("kb", e, d), up=X, **SGK) for d in (-1, 1)]; knee(b, e * (hx - .06), zt - .02, -e * .34, .36, .085, s("kn", e))
    beam(b, (-hx - .02, 0, zt + .045), (hx + .02, 0, zt + .045), .11, .10, OILED, s("tb"), **SGK)
    for y in (-.50, 0, .50): z = zt + .165 if y else zt + .43; beam(b, (-hx - .26, y, z), (hx + .26, y, z), .09, .09, OILED, s("pl", y), **SGK)
    for e in (-1, 1): post(b, e * hx, 0, zt + .10, zt + .40, .10, s("kp", e)); [beam(b, (e * (hx + .10), d * .03, zt + .468), (e * (hx + .10), d * .64, zt + .118), .06, .065, OILED, s("rf", e, d), up=X, **SGK) for d in (-1, 1)]
    gable(b, -hx - .32, hx + .32, 0, .74, zt + .535, .58, s("rf"), moss=.40)
    W, H, zc = 2.36, .60, 1.70; sboards(b, W, H, (0, .01, zc), 4, s("bd"), SBLUE, .030); frame4(b, W, H, (0, .005, zc), .055, .068, s("fr")); [beam(b, (e * (hx - .075 - .006), .005, zc + v), (e * (W / 2 + .050), .005, zc + v), .030, .060, IRON, s("lk", e, v), **SI) for e in (-1, 1) for v in (-.2, .2)]
    outline(b, rect(-1.12, 1.12, zc - .245, zc + .245), -.005, s("ol"), WAX, .010, .005)
    if not blank: word(b, "WELCOME TO", (0, -.005, zc + .155), .072, s("w1"), WAX); word(b, "BELLMOUTH", (0, -.005, zc - .055), .235, s("w2"), WAX, fit=1.95)
    for x in (-.86, .86): foot(b, x, -.36, .20, .40, s("bl", x), .34, .08, .25)                    # bench on two stones
    planks(b, -1.16, 1.16, -.54, -.18, .445, .045, 2, s("st"), OILED, SGK); weather(b, .45, .6, .4, seed); g = tufts(b, s("g"), ((-1.55, -.10), (1.50, .16), (-1.12, .24), (.40, .20), (-.90, -.12)), .22)
    return res(b, [box_hull(-hx - .09, -hx + .09, -.09, .09, 0, zt), box_hull(hx - .09, hx + .09, -.09, .09, 0, zt), box_hull(-hx, hx, -.05, .05, zc - .36, zc + .36), box_hull(-1.16, 1.16, -.54, -.18, 0, .45), [(x, y, z) for x in (-hx - .35, hx + .35) for y, z in ((-.78, zt + .06), (.78, zt + .06), (0, zt + .62))]], pivot=GND, view=dict(SV, fill=.92, az=-116), close=dict(at=(-.55, -.02, 1.72), dist=2.1, az=-108, pitch=4),
        notes="Welcome sign as a place to rest on the road into town: a boarded panel between two oak posts under a shake roof 3.3 m long, a bench on two stones in front of it. The roof keeps rain off panel and bench. " + ("Panel without letters." if blank else "Raised letters: WELCOME TO BELLMOUTH."))

@lean(.8)
def coop_hanger(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); L, h, t, zc = 2.10, .40, .040, -.64
    O = [(-L / 2, -h / 2), (L / 2, -h / 2)] + [(L / 2 + .030 + .20 * math.cos(a), .20 * math.sin(a)) for a in np.linspace(-1.42, 1.42, 13)] + [(L / 2, h / 2), (-L / 2, h / 2)] + [(-L / 2 - .030 - .20 * math.cos(a), .20 * math.sin(a)) for a in np.linspace(1.42, -1.42, 13)]
    slab(b, O, FRONT(-t / 2, 0, zc), t, VARN, s("bd"), .005, grime=.2); I = [(x * .975, z * .885) for x, z in O]
    for e in (-1, 1):
        n = (0, e, 0); y = e * t / 2; outline(b, I, y, s("ol", e), BRASS, .007, .004, n, (0, 0, zc)); k = -e
        for x, kind in ((-1.03, "fish"), (1.03, "boat")): sdisc(b, (x, y, zc), n, .150, .010, SBLUE, s("ds", e, x), 40); pict(b, kind, (x, y + e * .010, zc), .185, s("pc", e, x), BRASS, n, w=.070)
        blank or word(b, "HARBOR COOPERATIVE", (0, y, zc), .150, s("w", e), BRASS, n, fit=1.70)
    for x in (-.78, .78):                                                                            # hangers with a ring joint, so the board can give when it is touched
        block(b, (.16, .075, .012), (x, 0, -.006), mat=IRON, seed=s("pt", x), r=.003, step=.05, amp=.0004, grime=.5); [dome_boss(b, (x + d, 0, -.012), -Z, .010, s("bb", x, d), IRON) for d in (-.055, .055)]
        loop(b, (x, 0, -.030), .018, .0055, Y, IRON, s("l1", x), 20, 8); rod(b, (x, 0, -.050), (x, 0, zc + h / 2 + .062), .0075, BRASS, s("rd", x), 14); [lathe(b, [(0, -.012), (.013, -.008), (.013, .008), (0, .012)], (x, 0, z), n=16, mat=BRASS, seed=s("kn", x, z), closed=False) for z in (-.055, zc + h / 2 + .070, -.24)]
        loop(b, (x, 0, zc + h / 2 + .046), .016, .0050, X, IRON, s("l2", x), 20, 8); [beam(b, (x, e * (t / 2 + .003), zc + .10), (x, e * (t / 2 + .003), zc + h / 2 + .040), .006, .034, IRON, s("st", x, e), up=X, **SI) for e in (-1, 1)]; rod(b, (x, -t / 2 - .010, zc + h / 2 + .030), (x, t / 2 + .010, zc + h / 2 + .030), .0065, IRON, s("pn", x), 10); [dome_boss(b, (x, e * (t / 2 + .006), zc + .125), (0, e, 0), .008, s("sb", x, e), BRASS) for e in (-1, 1)]
    return res(b, [box_hull(-L / 2 - .23, L / 2 + .23, -t / 2, t / 2, zc - h / 2, zc + h / 2)], pivot=HUNG, view=dict(SV, **hung(-.42, 50, .92, .10, az=-112)), close=dict(at=(-.86, -.02, -.58), dist=1.25, az=-106, pitch=3), notes="Sign of the harbour cooperative for the arcade: a varnished board 2.6 m long hung on two brass rods, the same on both sides, so people read it from both ends of the walk. Lower edge 0.84 m below the beam: beam at 3.2 m or higher. " + ("Without letters." if blank else "Raised brass letters: HARBOR COOPERATIVE."))

@lean(.8)
def market_awning(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); L, h, t = 1.06, .27, .032; yb = -.075
    [beam(b, (x, -.022, -.30), (x, -.022, .43), .060, .044, OILED, s("br", x), up=Y, **SGK) for x in (-.34, .20)]; arrow_board(b, (0, yb, 0), L, h, t, REDP, s("ab"), .15); y = yb - t / 2; outline(b, [(x * .965, z * .84) for x, z in arrowpts(L, h, .15)], y, s("ol"), WAX, .008, .005)
    sdisc(b, (-.375, y, 0), -Y, .098, .008, WAX, s("ds"), 36, .002); pict(b, "basket", (-.375, y - .008, .004), .125, s("pc"), REDP, w=.085); blank or word(b, "MARKET", (.075, y, 0), .118, s("w"), WAX, fit=.62); [bolt(b, (x, y - .001, z), -Y, .007, s("bo", x, z)) for x in (-.34 + .10, .20) for z in (-.105, .105)]
    awning(b, -.66, .66, -.012, .425, -.46, .245, YELLOW, s("aw"), .015, .085, 27, .125); rod(b, (-.665, -.455, .232), (.665, -.455, .232), .0085, BRASS, s("fb"), 12); beam(b, (-.67, -.014, .432), (.67, -.014, .432), .026, .045, OILED, s("wb"), **SGK)
    for e in (-1, 1): tube(b, path(0, [(e * .650, -.010, .050), (e * .650, -.17, .085), (e * .650, -.36, .165), (e * .650, -.453, .228)], 0, 16), .0075, IRON, 8, s("ar", e), grime=.5); block(b, (.045, .008, .11), (e * .650, -.004, .060), mat=IRON, seed=s("wp", e), r=.003, step=.05, amp=.0004, grime=.5); [bolt(b, (e * .650, -.008, z), -Y, .006, s("wq", e, z)) for z in (.022, .098)]; lathe(b, [(0, 0), (.014, 0), (.017, .010), (.010, .022), (0, .026)], (e * .665, -.455, .232), X * e, 16, BRASS, s("kn", e), closed=False)
    return res(b, [box_hull(-L / 2, L / 2, -.10, 0, -.30, .30), [(x, y, z) for x in (-.67, .67) for y, z in ((0, .45), (0, .40), (-.47, .25), (-.47, .13))]], pivot=WALL + "; the arrow points along +X; middle of the board", view=dict(SV, **hung(.06, 52, .94, .16, az=-116)), close=dict(at=(-.12, -.09, .03), dist=1.05, az=-108, pitch=4), notes="Market arrow for a house wall under its own small striped awning with a scalloped edge. Hang the board at 2.3 m; the awning stands out 0.46 m. The arrow points along +X. " + ("Board without the word." if blank else "Raised letters: MARKET."))

@lean(.8)
def crossing_alcove(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D = .96, .46; K = dict(r=.016, step=.055, amp=.0045, chips=.011)
    block(b, (W + .10, D + .08, .34), (0, 0, .09), mat=LIME, seed=s("pl"), moss=.35, **K); block(b, (W, .12, 1.06), (0, D / 2 - .06, .78), mat=LIME, seed=s("bk"), moss=.1, **K); z = .26
    for i, h in enumerate((.30, .24, .28, .22)):
        for e in (-1, 1): a = .20 if (i + (e > 0)) % 2 else .165; block(b, (a - .005, D - .125, h - .006), (e * (W - a) / 2, -.0625, z + h / 2), mat=LIME, seed=s("jb", i, e), moss=.25 if i < 1 else .08, **K)
        z += h
    zt = z; prism(b, ccw([(-W / 2 - .07, zt), (-.255, zt), (-.19, zt + .085), (0, zt + .125), (.19, zt + .085), (.255, zt), (W / 2 + .07, zt), (W / 2 + .07, zt + .10), (0, zt + .46), (-W / 2 - .07, zt + .10)]), FRONT(-D / 2 - .02), D + .03, LIME, s("hd"), grime=.35)
    for e in (-1, 1): u = unit([e * (W / 2 + .07), 0, -.36]); n = unit([e * .36, 0, W / 2 + .07]); shakes(b, A([0, -D / 2 - .075, zt + .465]), Y, u, D + .13, .66, s("sl", e), SLATER, .15, (.12, .19), .3)
    ridge = A([0, 0, zt + .505]); beam(b, ridge - Y * (D / 2 + .09), ridge + Y * (D / 2 + .07), .15, .045, LEAD, s("rg"), r=.012, step=.06, amp=.0008, grime=.4)
    yf = D / 2 - .12; [block(b, (.128, .014, .128), (-.198 + .132 * i, yf - .006, .505 + .132 * j), mat=GREENGLZ if j in (0, 4) or i in (0, 3) else CREAM, seed=s("tl", i, j), r=.004, step=(.04, .02, .04), amp=.0006, grime=.25) for i in range(4) for j in range(5)]; pict(b, "bridge", (0, yf - .013, .770), .225, s("pc"), GLAZE, w=.075, t=.010)
    block(b, (.60, .27, .030), (0, .03, .415), mat=LIME, seed=s("sf"), r=.008, step=.05, amp=.002, grime=.4); hexlamp(b, (0, .0, .985), .058, .19, s("lp"), fl=.045); rod(b, (0, 0, 1.17), (0, 0, zt + .10), .004, IRON, s("lh"), 8); loop(b, (0, 0, 1.225), .014, .0035, Y, IRON, s("lr"), 16, 6)
    yp = -D / 2 - .04; plate(b, 0, .115, .82, .150, yp, BRASS, s("bp"), .010, .003, BRASS); pict(b, "arrow", (.325, yp - .010, .115), .120, s("ar"), STOVE, w=.12, t=.005); blank or word(b, "RIVER CROSSING", (-.075, yp - .010, .115), .058, s("w"), STOVE, fit=.58, t=.004)
    weather(b, .55, .8, .5, seed); cobbles(b, s("cb"), ((-.60, -.16, .08), (.62, -.10, .07), (.55, .22, .09), (-.58, .20, .07))); tufts(b, s("g"), ((-.66, -.04), (.70, .08), (-.30, -.36), (.20, .32)), .22)
    return res(b, [box_hull(-W / 2 - .05, W / 2 + .05, -D / 2 - .04, D / 2 + .04, 0, .43), box_hull(-W / 2, W / 2, D / 2 - .12, D / 2, .4, zt), box_hull(-W / 2, -W / 2 + .2, -D / 2, D / 2, .4, zt), box_hull(W / 2 - .2, W / 2, -D / 2, D / 2, .4, zt), [(x, y, z) for y in (-.32, .30) for x, z in ((-.60, zt), (.60, zt), (0, zt + .52))]], connections=[("light", (0, 0, 1.05), (0, 0, 1))], pivot=GND + "; the arrow points along +X", view=dict(SV, fill=.86, az=-112), close=dict(at=(0, -.05, .82), dist=1.35, az=-104, pitch=6), notes="Wayside niche of limestone before a crossing: the glazed picture of a bridge is protected in the depth of the niche, a small lantern hangs in front of it, slate covers the head. The arrow on the brass plate points along +X. " + ("Plate without words." if blank else "Letters on the plate: RIVER CROSSING."))

@lean(.8)
def farm_thatch(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); foot(b, 0, 0, .40, .13, s("ft")); lathe(b, [(0, .10), (.074, .10), (.076, .14), (.068, .9), (.064, 1.6), (.060, 2.08), (0, 2.08)], n=22, mat=TIMBER, seed=s("po"), closed=False, along=True, rfn=lambda t, r: r * (1 + .03 * np.sin(3 * t) + .02 * np.sin(7 * t)))
    for i, (z, a, kind, m, L) in enumerate(((1.66, .10, "barley", SGREEN, .66), (1.45, 2.75, "leaf", OCHRE, .60), (1.24, -.55, "drop", SBLUE, .56), (1.03, 3.75, "house", REDP, .58))):
        q = PBuf(); h = .150; arrow_board(q, (L / 2 - .02, 0, 0), L, h, .028, m, s("ab", i), .085); [pict(q, kind, (L / 2 - .10, d * .014, 0), .108, s("pc", i, d), WAX, (0, d, 0), w=.085, t=.005) for d in (-1, 1)]; [outline(q, [(x * .955, zz * .82) for x, zz in arrowpts(L, h, .085)], d * .014, s("ol", i, d), WAX, .006, .003, (0, d, 0), (L / 2 - .02, 0, 0)) for d in (-1, 1)]
        q.xform(t=(0, -.082, 0)); [bolt(q, (x, -.097, 0), -Y, .008, s("bo", i, x)) for x in (.030, .170)]; b.merge(q.xform(rot("z", a), A([0, 0, z]))); wrap(b, (0, 0, z - .096), Z, .0705, .0040, 3, .008, s("rp", i))
    top = straw_cap(b, (0, 0, 1.90), .43, .58, s("cp")); rod(b, (0, 0, top - .05), (0, 0, top + .09), .013, OILED, s("fn"), 12); [beam(b, (0, 0, 1.80), (.30 * math.cos(a), .30 * math.sin(a), 1.925), .030, .026, TIMBER, s("sp", k), up=Z, **SW) for k, a in enumerate(np.arange(4) * math.pi / 2 + .6)]
    weather(b, .45, .7, .4, seed); cobbles(b, s("cb"), ((.27, -.10, .07), (-.25, .13, .08), (.06, .28, .06))); tufts(b, s("g"), ((-.26, -.12), (.28, .10), (0, -.30), (.12, .30)), .24, "grass_dry")
    return res(b, [box_hull(-.2, .2, -.2, .2, 0, .13), disc_hull(.08, .1, 2.0, 8), disc_hull(.72, .92, 1.76, 12), [(*(A([math.cos(t), math.sin(t)]) * .48), 1.86) for t in np.arange(8) * math.pi / 4] + [(0, 0, top)]], pivot=GND + "; four arrows at 6, 158, -32 and 215 degrees (Blender yaw)", view=dict(SV, fill=.92, az=-104), close=dict(at=(.05, -.05, 1.55), dist=1.55, az=-100, pitch=2), notes="Farm road post at a meeting of field tracks: four painted arrows with an ear of barley, a leaf, a drop and a house, kept dry by a thatched straw hat 0.86 m across. No words; the arrows are part of the mesh, turn the whole post to fit the place.")

@lean(.75)
def trail_tent(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zx, fx = 2.12, .98; k = (zx - .10) / fx; u = lambda e: unit([e, 0, -k])
    for y in (-.32, .34):
        for e in (-1, 1): bar(b, (e * fx, y + .02 * e, -.05), (-e * .115, y + .02 * e, zx + .24), .046, s("pl", y, e), TIMBER, 11, .012, .20, 12)
        lash(b, (0, y - .045, zx + .012), (0, y + .045, zx + .012), .075, .070, .0085, s("ls", y), ROPE, X)
    bar(b, (0, -.52, zx + .062), (0, .52, zx + .062), .036, s("rg"), TIMBER, 11, .008, .1, 8)
    for e in (-1, 1):
        n = unit([e * k, 0, 1]); O = A([0, 0, zx + .02]) + n * .055; L = 1.62; [beam(b, O + u(e) * d - Y * .52, O + u(e) * d + Y * .52, .050, .028, TIMBER, s("lt", e, d), up=n, **SW) for d in np.linspace(.14, L - .06, 6)]; shakes(b, O + n * .012 + Y * -.56, Y, u(e), 1.12, L, s("sh", e), TIMBER, .20, (.10, .17), .45)
    c = A([0, -.02, 1.18]); W, H = .60, .74; sboards(b, W, H, tuple(c), 4, s("bd"), OILED, .030, along="y"); y = c[1] - .015; [beam(b, (-.52, .012 + c[1] + .015, z), (.52, .012 + c[1] + .015, z), .040, .055, TIMBER, s("rl", z), **SW) for z in (.93, 1.42)]; pict(b, "peak", (0, y, 1.395), .255, s("pk"), WAX, w=.080); [raised(b, plane((0, y, z)), [(-.255, 0), (.255, 0)], .046, .004, s("bn", z), m, 0., 6, .001) for z, m in ((1.205, WAX), (1.155, REDP), (1.105, WAX))]
    [slotcard(b, 0, 1.030 - .075 * i, y, .47, .050, s("sc", i)) for i in range(3)]
    for i, (x, w, h) in enumerate(((-.42, .40, .24), (0, .42, .27), (.42, .38, .23))): block(b, (w, .34, h), (x, .02, h / 2 - .03), rot("z", .04 * (i - 1)), LIME, s("sn", i), r=.03, step=.055, amp=.010, chips=.016, moss=.4)
    weather(b, .5, .8, .5, seed); cobbles(b, s("cb"), ((-1.02, -.40, .10), (1.04, .30, .09), (-.96, .42, .08), (1.00, -.44, .10))); tufts(b, s("g"), ((-.74, -.20), (.76, .12), (.10, -.34), (-.30, .38)), .22, "grass_dry")
    return res(b, [box_hull(-.64, .64, -.16, .20, 0, .22), box_hull(-.32, .32, -.06, .04, .80, 1.56), *[[(e * a, y, z) for y in (-.56, .56) for a, z in ((.0, zx + .10), (.12, zx + .16), (.72, .66), (.86, .74))] for e in (-1, 1)]], pivot=GND, view=dict(SV, fill=.90, az=-112), close=dict(at=(0, -.05, 1.22), dist=1.55, az=-102, pitch=4), notes="Trail board in a small tent of shakes, 2.4 m high and 2 m across its feet: four crossed poles, roofs that come down to knee height against driving rain, a seat of three field stones. Peak, the pale-red-pale trail band and three empty cards for distances. No words.")

@lean(.8)
def lantern_number(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R, h, zc = .150, .40, -.50; block(b, (.66, .37, .060), (0, -.185, .030), mat=LIME, seed=s("sl"), r=.012, step=.045, amp=.0025, chips=.006, grime=.4)
    for x in (-.24, .24): beam(b, (x, -.006, -.30), (x, -.006, -.002), .012, .036, IRON, s("wb", x), up=X, **SI); beam(b, (x, -.010, -.006), (x, -.30, -.006), .036, .012, IRON, s("tb", x), up=Z, **SI); tube(b, path(0, [(x, -.012, -.27), (x, -.10, -.235), (x, -.20, -.13), (x, -.275, -.014)], 0, 16), .0085, IRON, 9, s("br", x), grime=.5); scroll(b, (x, -.105, -.095), Y, Z, .038, 1.35, .0065, s("sc", x), IRON); [bolt(b, (x, -.012, z), -Y, .008, s("bo", x, z)) for z in (-.04, -.18)]
    y = -.19; rod(b, (-.24, y, -.020), (.24, y, -.020), .0085, IRON, s("cr"), 12); loop(b, (0, y, -.046), .018, .0050, Y, IRON, s("l1"), 20, 8); loop(b, (0, y, zc + h + .030), .016, .0045, Y, IRON, s("l2"), 20, 8)
    q = PBuf(); hexlamp(q, (0, 0, 0), R, h, s("lp"), 4, finial=False); b.merge(q.xform(rot("z", np.pi / 4), A([0, y, zc]))); hw = R * .98 / math.sqrt(2); yf = y - hw - .004
    [beam(b, (-hw * .96, yf, zc + z), (hw * .96, yf, zc + z), .005, .010, IRON, s("st", z), **SI) for z in (h * .20, h * .60)]                       # number on two bars in front of the pane
    blank or word(b, "27", (0, yf - .002, zc + h * .40), h * .335, s("w"), STOVE, fit=.165, w=.17, t=.006)
    return res(b, [box_hull(-.33, .33, -.37, 0, 0, .06), box_hull(-.125, .125, y - .125, y + .125, zc, zc + h + .02), *[box_hull(x - .02, x + .02, -.30, 0, -.30, 0) for x in (-.24, .24)]], connections=[("light", (0, y, zc + h * .36), (0, 0, 1))], pivot="wall line y = 0, underside of the stone shelf above the door; the sign faces -Y (Unreal: +Y)", view=dict(SV, **hung(-.22, 58, .98, .10, az=-116)), close=dict(at=(0, y - .06, zc + .19), dist=.72, az=-108, pitch=4), notes="House number that is lit from behind: a square lantern below a stone shelf over the door, the figures stand on two bars in front of the pane. Underside of the shelf at 2.7 m, clear height 2.2 m. " + ("Lantern without figures." if blank else "Shows the number 27."))

@lean(.8)
def map_cabinet(seed, insert=True, frame=True):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H, D = 1.20, .80, .15
    if insert: card(b, (0, -.026, 0), W - .10, H - .10, s("mp"), mat=MAPSHEET, t=.006)
    if not frame: return res(b, [], pivot="same origin as ORRA-1988_MapCabinet_TwoDoors: put both at the same place", view=dict(SV, **hung(0, 60, .98, .10, az=-102)), close=dict(at=(.15, -.03, .05), dist=.80, az=-98, pitch=4), notes="Loose map sheet on a thin board for the map cabinet, 1.10 x 0.70 m, one material slot, UV 0 to 1. The drawing is a made-up coast, not Bellmouth: swap the texture when the map is final.")
    case(b, W, H, D, (0, 0), s("cs"), VARN); hood(b, -W / 2 - .10, W / 2 + .10, -.004, H / 2 + .20, -D - .15, H / 2 + .095, s("rf"), n=5); [prism(b, [(-.004, H / 2 + .026), (-.004, H / 2 + .194), (-D - .12, H / 2 + .102), (-D - .12, H / 2 + .026)][::-1], SIDE(x + .011), .022, VARN, s("gb", x), np.pi / 2, grime=.25) for x in (-W / 2 - .013, W / 2 + .013)]
    for e in (-1, 1):                                                                                # leaves stand open, inside each: empty cards and a legend of pictograms
        q = PBuf(); w = W / 2 + .010; y = -.0062; sash(q, w, H + .036, s("lf", e), VARN, .050, .024, 0, False); sboards(q, w - .086, H - .050, (w / 2, 0, (H + .036) / 2), 4, s("lp", e), SGREEN, .012, along="y")
        if e < 0: [slotcard(q, w / 2, .115 + .1 * i, y, w - .16, .066, s("sc", i)) for i in range(7)]; knob_(q, (.025, .014, H / 2), Y, s("kn", e), BRASS, .8); q.xform(t=(-w, 0, 0))       # hinge of this leaf is its right edge
        else:
            for i, kd in enumerate(("house", "basket", "drop", "bell", "boat", "leaf")): z = .690 - .112 * i; sdisc(q, (.125, y, z), -Y, .042, .005, WAX, s("dd", i), 28, .002); pict(q, kd, (.125, y - .005, z), .056, s("dp", i), STOVE, w=.10, t=.003); slotcard(q, .345, z, y, .30, .060, s("sd", i))
            knob_(q, (w - .025, .014, H / 2), Y, s("kn", e), BRASS, .8)
        b.merge(q.xform(rot("z", -e * 1.05), A([e * (W / 2 + .014), -D - .016, -H / 2 - .018])))
        [rod(b, (e * (W / 2 + .020), -D - .012, z - .035), (e * (W / 2 + .020), -D - .012, z + .035), .0075, BRASS, s("hg", e, z), 12) for z in (-.28, .28)]
    shade(b, (0, -D - .075, H / 2 + .015), (0, .35, -1), .060, .070, s("sh")); tube(b, path(0, [(0, -D + .02, H / 2 + .040), (0, -D - .04, H / 2 + .062), (0, -D - .078, H / 2 + .050), (0, -D - .078, H / 2 + .020)], 0, 14), .0065, BRASS, 9, s("lt"))
    return res(b, [box_hull(-W / 2 - .03, W / 2 + .03, -D, 0, -H / 2 - .03, H / 2 + .20), *[[(e * (W / 2 + .014 + d * math.cos(1.05) + o), -D - .016 - d * math.sin(1.05), z) for d in (0, .62) for o in (-.015, .015) for z in (-H / 2, H / 2)] for e in (-1, 1)]], connections=[("light", (0, -D - .09, H / 2 - .02), (0, 0, -1))], pivot=WALL + ", middle of the map", view=dict(SV, **hung(.05, 46, 1.0, .20, az=-104)), close=dict(at=(.10, -.10, .02), dist=1.40, az=-100, pitch=5), notes="Town map in a wall cabinet with two doors, for a passage or a station hall. Open, the leaves show seven empty cards on the left and six pictograms with cards on the right; a small lamp sits under the copper hood. Middle of the map at 1.5 m. " + ("With the map sheet." if insert else "Without the sheet; `ORRA-1988_MapCabinet_MapSheet` fits at the same origin."))

@lean(.8)
def berth_roundel(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zc, R = -.74, .255; block(b, (.22, .10, .014), (0, 0, -.007), mat=GIRON, seed=s("pt"), r=.003, step=.05, amp=.0004, grime=.5); [dome_boss(b, (x, y, -.014), -Z, .010, s("bb", x, y), GIRON) for x in (-.085, .085) for y in (-.030, .030)]
    pipe(b, (0, 0, -.012), (0, 0, zc + R + .030), .014, .010, GIRON, s("rd"), 16); [lathe(b, [(0, -.016), (.024, -.012), (.024, .012), (0, .016)], (0, 0, z), n=20, mat=GIRON, seed=s("cl", z), closed=False) for z in (-.026, zc + R + .044)]
    loop(b, (0, 0, zc), R + .012, .0145, Y, GIRON, s("rm"), 64, 10); lathe(b, [(0, -.006), (R - .012, -.006), (R + .002, -.003), (R + .002, .003), (R - .012, .006), (0, .006)], (0, 0, zc), Y, 64, ENAM, s("ds"), closed=False, grime=.2)
    for e in (-1, 1):
        n = (0, e, 0); y = e * .006; M = plane((0, y, zc), n); raised(b, M, ring_pts(R * .87, 61), .012, .003, s("rr", e), GLAZE, 0., 8, .0008); [raised(b, M, [(x, -.128 - .032 * i + .009 * math.sin(x * 48)) for x in np.linspace(-.135 + .03 * i, .135 - .03 * i, 27)], .012, .003, s("wv", e, i), GLAZE, 0., 8, .0008) for i in range(2)]; blank or word(b, "5", (0, y, zc + .045), .215, s("w", e), GLAZE, n, w=.165, t=.004)
    lathe(b, [(0, 0), (.010, 0), (.016, .020), (.020, .046), (.010, .060), (0, .062)], (0, 0, zc - R - .075), n=16, mat=BRASS, seed=s("fn"), closed=False)
    for e in (-1, 1): tube(b, path(0, [(0, e * .012, -.16), (0, e * .13, -.11), (0, e * .245, -.13), (0, e * .275, -.215)], 0, 18), .0080, GIRON, 9, s("ar", e), grime=.45); shade(b, (0, e * .275, -.215), (0, -e * .55, -1), .085, .085, s("sh", e))
    return res(b, [box_hull(-R - .02, R + .02, -.02, .02, zc - R - .08, zc + R + .03), box_hull(-.03, .03, -.35, .35, -.32, 0)], connections=[("light 1", (0, -.29, -.27), (0, 0, -1)), ("light 2", (0, .29, -.27), (0, 0, -1))], pivot=HUNG + "; the two faces look to -Y and +Y", view=dict(SV, **hung(-.50, 56, .96, .10, az=-124)), close=dict(at=(0, -.02, zc + .02), dist=.95, az=-112, pitch=2), notes="Berth number for the roofed part of the harbour: an enamelled disc 0.54 m across on a pipe below the beam, readable from land and water, lit from both sides by two small shades. " + ("Disc without a number." if blank else "Shows the number 5."))

@lean(.8)
def ferry_case(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H, D = 1.62, .84, .115; case(b, W, H, D, (0, 0), s("cs"), GIRON, .030, OILED, dict(r=.004, step=.14, amp=.0004, grime=.4)); yb = -.014; n = 7; h = (H - .12) / (n + .55)
    [beam(b, (-W / 2 + .03, yb - .004, H / 2 - .075 - h * i), (W / 2 - .03, yb - .004, H / 2 - .075 - h * i), .008, .010, BRASS, s("ln", i), **SI) for i in range(1, n + 1)]
    for i in range(n):
        z = H / 2 - .075 - h * (i + .5); [card(b, (x, yb - .006, z), w, h - .024, s("cd", i, x), t=.004) for x, w in ((-.55, .42), (-.13, .36), (.27, .36), (.63, .28))]; [lathe(b, [(0, 0), (.0075, 0), (.0085, .006), (.004, .010), (0, .011)], (x, yb - .009, z + h * .28), -Y, 12, BRASS, s("pn", i, x), closed=False) for x in (-.55, -.13, .27)]
    for x, kd in ((-.55, "ferry"), (-.13, "wave"), (.27, "house"), (.63, "bell")): sdisc(b, (x, yb, H / 2 - .040), -Y, .033, .005, WAX, s("hd", x), 28, .002); pict(b, kd, (x, yb - .005, H / 2 - .040), .046, s("hp", x), STOVE, w=.10, t=.0025)
    for k, (x0, y) in enumerate(((-W / 2 + .004, -.052), (-W / 2 + .30, -.080))):                         # two sashes in two grooves, the right one pushed to the left
        q = PBuf(); sash(q, W / 2 + .020, H - .008, s("sh", k), GIRON, .034, .020, 0, True, dict(r=.003, step=.14, amp=.0004, grime=.4)); b.merge(q.xform(t=(x0, y, -H / 2 + .004))); xk = x0 + W / 2 + .020 - .017; lathe(b, [(0, 0), (.011, 0), (.009, .006), (.013, .014), (0, .017)], (xk, y - .010, 0), -Y, 16, BRASS, s("kn", k), closed=False)
    t = np.linspace(0, np.pi, 25); P = [(-.46, H / 2 + .030), (.46, H / 2 + .030)] + [(.46 * math.cos(a), H / 2 + .030 + .235 * math.sin(a)) for a in t[1:-1]]; prism(b, P, FRONT(-.062), .050, GIRON, s("pd"), grime=.35); pict(b, "ferry", (0, -.062, H / 2 + .135), .190, s("pf"), BRASS, w=.065, t=.008); raised(b, plane((0, -.062, H / 2 + .030)), [(.425 * math.cos(a), .012 + .200 * math.sin(a)) for a in t], .012, .008, s("pr"), BRASS, 0., 8, .001)
    [scroll(b, (e * .555, -.036, H / 2 + .085), X * e, Z, .052, 1.4, .0085, s("sc", e), GIRON) for e in (-1, 1)]; beam(b, (-W / 2 - .02, -.095, -H / 2 - .047), (W / 2 + .02, -.095, -H / 2 - .047), .16, .024, OILED, s("sf"), **SGK); [wall_bracket(b, x, -.002, -H / 2 - .060, .135, .15, s("wb", x), GIRON) for x in (-.62, 0, .62)]
    for i in range(4): book(b, (.42 + .020 * i, -.090, -H / 2 - .035), rot("z", .1), .155, .105, .012, i % 7, s("bk", i))
    block(b, (.10, .075, .050), (.68, -.090, -H / 2 - .010), mat=BRASS, seed=s("bx"), r=.004, step=.05, amp=.0004, grime=.35)
    return res(b, [box_hull(-W / 2 - .03, W / 2 + .03, -D, 0, -H / 2 - .06, H / 2 + .03), box_hull(-.46, .46, -.07, 0, H / 2, H / 2 + .27), box_hull(-W / 2, W / 2, -.18, 0, -H / 2 - .07, -H / 2 - .03)], pivot=WALL + ", middle of the glass", view=dict(SV, **hung(.03, 48, .98, .14, az=-108)), close=dict(at=(-.38, -.08, .16), dist=1.15, az=-102, pitch=3), notes="Ferry timetable behind glass for a waiting room: seven lines with four empty cards each, two sliding sashes in green iron (the right one stands open), a shelf for booklets below. Middle of the glass at 1.55 m. No words and no times: pictures head the columns.")
