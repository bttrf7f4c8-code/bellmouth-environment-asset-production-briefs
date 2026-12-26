"""ORRA-0861 to 0870, V2: what one household brings to the market."""
from food_base import *
SV = lambda zm, lens=65, fill=.85, up=.42, az=-116: dict(MV, **small(zm, lens, fill, up=up, az=az))

@lean(.6)
def step_crates(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); L, W, H = .58, .36, .30; RB = rot("x", math.pi / 2); crate(b, (0, H / 2, W / 2), L, W, H, s("low"), 2, floor=4, R=RB)     # lower box on its long side, open to the front
    beam(b, (-L / 2 + .012, -H / 2 + .008, .046), (L / 2 - .012, -H / 2 + .008, .046), .011, .068, PINE, s("lip"), **PK)
    pile(b, s("on"), in_rect(-.250, .250, -.134, .118), (-.27, .27, -.13, .11), 40, [("onion", .034, 1)], .0200, .30, cone=-.35, c=(0, -.13), nseg=10)
    q = PBuf(); L2, W2, H2 = .56, .37, .135; crate(q, (0, 0, 0), L2, W2, H2, s("up"), 2, floor=4); straw_bed(q, -L2 / 2 + .014, L2 / 2 - .014, -W2 / 2 + .014, W2 / 2 - .014, .0225, .034, s("st")); g = np.random.default_rng(s("ap"))
    for j, y in enumerate((-.122, -.052, .018, .088)):
        n = 7 if j % 2 == 0 else 6
        for i in range(n):
            if (j, i) in ((3, 5), (3, 4)): continue                                              # two are sold already
            x = (i - (n - 1) / 2) * .0725; r = .0345 * g.uniform(.95, 1.04); fruit(q, (x, y + g.normal(0, .002), .055 + r * .94), r, "apple" if (i + j) % 5 else "greenapple", s("a", j, i), unit([g.normal(0, .25), g.normal(0, .25), 1]), 14)
    for e in (-1, 1): tube(q, path(1, [(e * (L2 / 2 - .012), -.055, .098), (e * (L2 / 2 + .016), -.052, .096), (e * (L2 / 2 + .022), 0, .070), (e * (L2 / 2 + .016), .052, .096), (e * (L2 / 2 - .012), .055, .098)], 0, 15), .0062, ROPE, 8, s("h", e)); [blob(q, (e * (L2 / 2 - .016), k * .055, .098), (.009, .011, .011), ROPE, s("k", e, k), 1, .08) for k in (-1, 1)]
    a = .235; R = rot("x", a); y0 = -.165; b.merge(q.xform(R, A([0, y0 + W2 / 2 * math.cos(a), W + .0005 + W2 / 2 * math.sin(a)])))
    for x in (-.17, .17): beam(b, (x, H / 2 - .035, W), (x, H / 2 - .035, W + .0005 + (y0 * -1 + H / 2 - .035) * math.tan(a) + .0095), .050, .040, PINE, s("w", x), up=Y, **PK)
    beam(b, (-.24, H / 2 - .035, W + .013), (.24, H / 2 - .035, W + .013), .060, .020, PINE, s("wb"), **PK)
    c = R @ A([.0, -W2 / 2, .070]) + A([0, y0 + W2 / 2 * math.cos(a), W + .0005 + W2 / 2 * math.sin(a)]); n = R @ -Y; slate(b, c + n * .010 + R @ A([.13, 0, -.028]), .105, .080, s("sl"), "apple", 4, np.stack([X, R @ Z, n], 1)); tube(b, [c + n * .008 + R @ A([.075, 0, .032]), c + n * .0035 + R @ A([.13, 0, .056]), c + n * .008 + R @ A([.185, 0, .032])], .0022, ROPE, 6, s("sc")); bolt(b, c + R @ A([.13, 0, .056]), n, .0050, seed)
    return res(b, [box_hull(-L / 2, L / 2, -H / 2, H / 2, 0, W), box_hull(-L2 / 2, L2 / 2, y0, y0 + W2, W, W + .24)], pivot=FLOOR, view=SV(.29, 60, .92, .55), close=dict(at=(.02, -.10, .46), dist=.74, az=-112, pitch=38), notes="Doorstep sale from two boxes: the lower one lies on its long side and holds onions behind a strip of board, the upper one leans on a wedge board and shows 24 apples in rows on straw; two are sold. Rope grips, a small slate with an apple and four strokes.")

def creel(b, a, H, seed, r=.0076, n=16, dome=.028, lid_=None, k=.74):
    """Pot-bellied oval fish creel with a hinged woven lid and two leather loops; lid_ = opening angle."""
    s = lambda *q: key_seed(seed, *q); f = lambda t: float(np.interp(t, [0, .12, .35, .62, .84, 1.], [.86, 1.02, 1.17, 1.16, 1.02, .97])); weave_form(b, superell(a, a * k, 2.3, 90), f, H, s("w"), n, r, step=2.05)
    M = np.eye(3) if not lid_ else rot("x", -lid_); h = A([0, a * k * .985, H + .010]); wicker_lid(b, a * 1.01, k, s("l"), dome, .0060, 14, 5, M, h - M @ A([0, a * k, 0]))
    for e in (-1, 1): loop(b, h + A([e * a * .28, .006, 0]), .014, .0036, X, BROWNL, s("h", e), 16, 6)
    return f

@lean(.55)
def creel_stack(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); a, H = .235, .235; creel(b, a, H, s("low"));
    top = H + .010 + .028 + .010; a2, H2, k = .180, .200, .74; q = PBuf(); f = creel(q, a2, H2, s("up"), .0070, 15, .024, 1.92)
    ice = straw_bed(q, -a2 * .66, a2 * .66, -a2 * k * .66, a2 * k * .66, H2 - .064, .020, s("bed"), MOSS, .03)     # weed under the fish
    weed(q, -.115, .035, H2 - .050, .13, .9, s("we"), 4, .5); weed(q, .115, -.045, H2 - .050, .13, 3.6, s("we2"), 4, .5)
    for i, (x, y, an, L, kd) in enumerate(((-.112, -.036, .12, .225, 0), (.112, .000, 3.02, .215, 0), (-.108, .044, -.10, .210, 0), (-.030, -.072, .08, .12, 2))): lay_fish(q, ice, x, y, an, L, kd, s("f", i), .0)
    b.merge(q.xform(rot("z", .10), (0, 0, top)))
    R = rot("z", .10); P = [(-a2 * 1.10, 0, top + .112), (-a2 * 1.36, -.02, top + .085), (-a * 1.18, -.050, top + .012), (-a * 1.22, -.085, H * .62), (-a * 1.16, -.115, H * .26), (-a * 1.04, -.175, .010), (-.120, -.262, .0045), (.030, -.275, .0045), (.135, -.235, .0045)]      # shoulder strap hangs down to the ground
    P = path(0, P, 0, 44); P[:, 2] = np.maximum(P[:, 2], .0042); N = nrm_rows(np.cross(np.cross(np.gradient(P, axis=0), A([0, 0, 1.])), np.gradient(P, axis=0)) + A([-1e-3, 0, 1e-4])); N[:] = nrm_rows(N + (P[:, 2] > .02)[:, None] * A([-1.6, -.5, 0])); ribbon(b, P, N, .030, .0034, BROWNL, s("strap")); buckle(b, P[-6] + Z * .002, P[-5] - P[-7], Z, .032, s("bu"))
    loop(b, R @ A([-a2 * 1.135, 0, .112]) + Z * top, .015, .0030, Y, BRASS, s("ring"), 18, 6)
    for e, z in ((-1, top + .078), (1, .110)): x = a2 * 1.18 if z > H else a * 1.15; strap = [(x * math.cos(t), x * k * math.sin(t), z) for t in np.linspace(-2.2, -.94, 15)]; o = nrm_rows(A([[math.cos(t), math.sin(t) / k, 0] for t in np.linspace(-2.2, -.94, 15)])); ribbon(b, A(strap) @ (R if z > H else np.eye(3)).T + o * .010, o, .020, .003, BROWNL, s("b", e))
    b.deform(lambda V: np.c_[V[:, :2], np.maximum(V[:, 2], -.002)])
    return res(b, [disc_hull(a * 1.17, 0, H + .03, 10), disc_hull(a2 * 1.18, top, top + H2, 10), box_hull(-.17, .17, .10, .20, top + H2, top + H2 + .24)], pivot=FLOOR, view=SV(.37, 62, 1.02, .42), close=dict(at=(0, -.02, top + H2 - .01), dist=.70, az=-108, pitch=46), notes="Two pot-bellied fisher's creels on top of each other. The lower one is shut, the lid of the upper one stands open: three sea fish and a small deep-bodied one on wet weed. Leather hinges, straps with buckle.")

STEEL = dict(z=.470, y=-.055, x=.0)
def steelyard_stand(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); z, y = STEEL["z"], STEEL["y"]; yp = .070
    slab(b, superell(.200, .125, 5., 36) + A([.050, 0]), (A([0, 0, .026]), X3), .020, OILED, s("base"), r=.006); [rnd(b, [(0, 0), (.015, 0), (.018, .004), (.014, .007), (0, .007)], (x, u * .085, 0), OILED, s("f", x, u), 14) for x in (-.105, .205) for u in (-1, 1)]
    rnd(b, [(0, .025), (.030, .026), (.032, .034), (.024, .050), (.020, .080), (.026, .100), (.020, .125), (.017, .240), (.018, .400), (.025, .420), (.025, .436), (.018, .448), (.018, z + .062), (.022, z + .070), (.014, z + .092), (0, z + .096)], (0, yp, 0), OILED, s("post"), 30, along=True)
    arm = [(0, yp - .008, z + .040), (0, yp - .05, z + .052), (0, y + .010, z + .049), (0, y - .022, z + .046)]; sweep(b, path(0, arm, 0, 14), X, Z, np.interp(np.linspace(0, 1, 14), [0, .7, 1], [.026, .022, .014]), np.interp(np.linspace(0, 1, 14), [0, .7, 1], [.034, .026, .016]), OILED, s("arm")); curl(b, [(0, yp - .012, z - .060), (0, yp - .058, z - .022), (0, y + .030, z + .038)], .0050, s("br"), BRASS, 14)
    loop(b, (0, y, z + .0395), .0150, .0030, X, BRASS, s("ring"), 20, 7, squash=1.); rod(b, (0, y, z + .024), (0, y, z + .016), .0030, BRASS, s("rd"), 8); [beam(b, (0, y + e * .0125, z + .018), (0, y + e * .0125, z - .010), .014, .0032, BRASS, s("fork", e), up=Y, **IP) for e in (-1, 1)]; beam(b, (0, y - .014, z + .017), (0, y + .014, z + .017), .014, .004, BRASS, s("yoke"), **IP); rod(b, (0, y - .0165, z), (0, y + .0165, z), .0030, IRON, s("pin"), 10)
    slate(b, (.215, .010, .072), .085, .064, s("sl"), "pear", 3, np.stack([X, unit([0, .35, 1]), unit([0, -1, .35])], 1)); beam(b, (.215, .042, .026), (.215, .020, .088), .012, .008, OILED, s("sp"), up=Y, **OK)
    for i, (x, r) in enumerate(((.090, .016), (.135, .012), (.168, .009))): weight(b, (x, .052, .026), r, s("w", i))
    return res(b, [box_hull(-.15, .25, -.125, .125, 0, .028), box_hull(-.03, .03, y - .03, yp + .03, .028, z + .096), box_hull(.16, .27, 0, .06, .028, .13)], pivot=TABLE, view=SV(.29, 62, .92, .22, -112), close=dict(at=(.02, y, z), dist=.46, az=-114, pitch=18), connections=[("beam_pivot", (0, y, z), (0, -1, 0))], notes="Table stand of a wooden steelyard: foot, turned post, carved arm with a brass brace and fork. The beam with basket and sliding weight is a separate mesh, its origin sits on the pin (beam_pivot). Three brass weights and a slate with a pear.")
def steelyard_beam(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); xl = -.092; t = np.linspace(0, 1, 26); x = xl - .020 + (.405 + .020 - xl) * t; h = np.interp(x, [xl - .02, xl, 0, .08, .39, .405], [.012, .020, .030, .022, .013, .016]); sweep(b, np.stack([x, 0 * x, h / 2 - .012], 1), Y, Z, np.interp(x, [xl, 0, .40], [.013, .0165, .011]), h, OILED, s("beam"), 10, 5.)
    [beam(b, (q, 0, np.interp(q, [0, .08, .39], [.018, .010, .0010]) - .0002), (q, 0, np.interp(q, [0, .08, .39], [.018, .010, .0010]) + .0022), .0024, .0135 if (i % 5) else .0165, BRASS, s("n", i), up=Y, **IP) for i, q in enumerate(np.linspace(.050, .375, 14))]
    [lathe(b, [(.006, -.0092), (.0125, -.0092), (.0125, .0092), (.006, .0092)], (q, 0, 0 if q == 0 else -.003), Y, 18, BRASS, s("b", q)) for q in (0, xl)]; loop(b, (xl, 0, -.0145), .0125, .0020, Y, BRASS, s("rg"), 20, 6); zc = -.340; R = .100
    q = PBuf(); prof = lambda t: R * (.62 + .38 * np.sqrt(np.clip(A(t, float), 0, 1))); oval_weave(q, prof, .062, 14, s("bk"), 1., .0042, layers=7); b.merge(q.xform(t=(xl, 0, zc)))
    for i in range(3): a = .5 + i * 2.094; p = A([xl + R * math.cos(a), R * math.sin(a), zc + .062]); tube(b, [(xl + .002 * math.cos(a), .002 * math.sin(a), -.0275), on_line((xl, 0, -.0275), p, .5) + Z * .001, p + A([0, 0, .006]), p + A([.006 * math.cos(a), .006 * math.sin(a), -.010])], .0016, ROPE, 6, s("c", i))
    blob(b, (xl, 0, -.030), (.005, .005, .006), ROPE, s("kn"), 1, .05); pile(b, s("p"), in_oval(.068, .068), (-.066, .066, -.066, .066), 6, [("pear", .0250, 1)], .018, .14, cone=.4, nseg=12, t=(xl, 0, zc), lie=.7)
    xp = .215; hb = np.interp(xp, [0, .08, .39], [.018, .010, .0010]); tube(b, path(0, [(xp - .004, 0, -.046), (xp - .009, 0, -.020), (xp - .006, 0, hb + .002), (xp, 0, hb + .0052), (xp + .006, 0, hb + .002), (xp + .009, 0, -.020), (xp + .004, 0, -.046)], 0, 24), .0020, BRASS, 7, s("lp")); rnd(b, [(0, -.098), (.004, -.097), (.010, -.090), (.0195, -.075), (.0205, -.066), (.014, -.054), (.006, -.047), (.006, -.043), (0, -.042)], (xp, 0, 0), BRASS, s("po"), 26)
    return res(b, [box_hull(xl - .02, .405, -.009, .009, -.012, .020), disc_hull(R * 1.02, zc, zc + .10, 10, (xl, 0)), disc_hull(.021, -.098, -.042, 8, (xp, 0))], pivot="on the pin of the stand; it swings round the Y axis", view=dict(MV, **hung(-.13, 70, .95, .20, az=-112)), close=dict(at=(.02, 0, -.02), dist=.44, az=-106, pitch=22), notes="Beam of the steelyard with brass pins as marks, a woven load basket with pears on three cords and a sliding brass weight. It hangs level at 0 degrees; about 8 degrees either way are free.")

@lean(.6)
def splint_trug(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); a, c, D = .265, .165, .125; z0 = .022; g = np.random.default_rng(seed)
    f = lambda x, y: z0 + D * min(1.02, abs(x / a) ** 2.5 + abs(y / c) ** 2.5)                                          # hull of the trug
    rim_ = superell(a, c, 2.5, 60); yy = np.linspace(-1, 1, 8)
    for i in range(7):                                                                       # seven bent boards, each laps over the next
        v0, v1 = yy[i] - .025, yy[i + 1] + .025; m = 17; G = np.zeros((m, 4, 3))
        for j, v in enumerate(np.linspace(v0, v1, 4)):
            v_ = np.clip(v, -.985, .985); xe = a * (1 - abs(v_) ** 2.5) ** (1 / 2.5) * .985; xs = np.linspace(-xe, xe, m); o = .0032 * (1 if i % 2 == 0 else 0)
            for k, x in enumerate(xs): G[k, j] = (x, v_ * c, f(x, v_ * c) - o)
        slab_grid(b, G, .0032, PINE, s("b", i), grime=.35)
    for r_, w, mt in ((1.0, .020, OILED), (.965, .016, OILED)): P = rim_ * r_; N = np.c_[unit_rows(np.stack([P[:, 0] / a ** 2, P[:, 1] / c ** 2], 1)), 0 * P[:, 0]]; S = np.c_[P, np.full(60, z0 + D - .001)]; sweep(b, np.vstack([S, S[:1]]), Z, np.vstack([N, N[:1]]), w, .0062, mt, s("rim", w), 6, 5.)
    hw = c * 1.045; yu = np.linspace(-1, 1, 25); lo = np.stack([0 * yu, yu * hw * .985, [f(0, y) - .0095 for y in np.clip(yu * hw * .985, -c, c)]], 1); t = np.linspace(0, np.pi, 25); hi = np.stack([0 * t, hw * np.cos(t), z0 + D + .012 + .185 * np.sin(t)], 1); P = np.vstack([lo, hi[:-1], lo[:1]]); T_ = nrm_rows(np.gradient(P, axis=0)); sweep(b, P, X, np.cross(T_, X), .026, .0065, OILED, s("bow"), 8, 5.)          # flat bow, passes under the hull
    [bolt(b, (x, e * (hw + .0030), z0 + D - .002), Y * e, .0038, seed) for e in (-1, 1) for x in (-.007, .007)]; [beam(b, (x, -.052, f(x, 0) / 2 - .0018), (x, .052, f(x, 0) / 2 - .0018), .024, f(x, 0) - .0036, OILED, s("ft", x), **OK) for x in (-.115, .115)]
    ins = lambda sg: (lambda x, y, r: abs(x / (a - .008 - r * .9)) ** 2.3 + abs(y / (c - .010 - r * .9)) ** 2.3 <= 1 and sg * x > r + .012)
    pile(b, s("pe"), ins(-1), (-a, 0, -c, c), 16, [("pear", .0310, 1)], f, .32, cone=.55, c=(-.11, 0), nseg=12, lie=.8); pile(b, s("pl"), ins(1), (0, a, -c, c), 58, [("plum", .0195, .72), ("greenapple", .0185, .28)], f, .30, cone=.55, c=(.11, 0), nseg=9)
    slab_grid(b, A([[(.004 * math.sin(y * 40 + z * 30), y, f(0, y) + z * max(.003, .152 - .022 * abs(y / c) - f(0, y))) for z in np.linspace(0, 1, 5)] for y in np.linspace(-c * .93, c * .93, 17)]), .0022, WRAPP, s("pp"), grime=.2)        # paper between the two kinds
    pts = A([(-.17, -.05, .161), (.16, .05, .146), (-.07, .08, .184)]); leaves(b, pts, nrm_rows(g.normal(0, 1, (3, 3)) * (1, 1, .2)), Z + 0 * pts, .055, .026, CELL["orchard"], LEAF4, droop=.2)
    return res(b, [box_hull(-a, a, -c, c, 0, z0 + D), box_hull(-.014, .014, -c, c, z0 + D, z0 + D + .195)], pivot=TABLE, view=SV(.17, 62, .76, .38), close=dict(at=(.05, -.02, .17), dist=.56, az=-112, pitch=42), notes="Trug of bent split boards on two runners with a flat bow handle: pears on one side, plums and small green apples on the other, paper between them. Not woven, unlike the willow basket of the first set.")

@lean(.55)
def back_pannier(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); H = .50; t = np.linspace(0, 2 * np.pi, 91)[:-1]; S = np.stack([.225 * np.cos(t), np.where(np.sin(t) > 0, .125 * np.abs(np.sin(t)) ** .55, .195 * np.sin(t))], 1)      # flat towards the back
    f = lambda q: float(np.interp(q, [0, .5, 1.], [.56, .80, 1.])); weave_form(b, S, f, H, s("w"), 20, .0095, step=2.05)
    zb = H - .115; k = f(zb / H) * .90; prism(b, [tuple(p) for p in S[::3] * k], (A([0, 0, zb]), X3), .014, STRAW, s("bed"))
    ins = lambda x, y, r: (x / (.190 - r)) ** 2 + ((y + .032) / (.133 - r * .9)) ** 2 <= 1 and y < .095 - r
    pile(b, s("pi"), ins, (-.2, .2, -.19, .10), 34, [("turnip", .0400, .45), ("potato", .0320, .55)], zb + .004, H + .13, cone=.45, c=(0, -.03), nseg=11, lie=.7)
    leeks(b, s("lk"), (-.085, .060, H + .020), .36, 16); [lathe(b, [(0, 0), (.015, .004), (.014, .06), (.012, .150), (0, .152)], (-.085 + .019 * math.cos(a), .058 + .019 * math.sin(a), H - .075), (.10 * math.cos(a), .10 * math.sin(a), 1), 10, CREAM, s("ls", i), closed=False, grime=.15) for i, a in enumerate(np.arange(5) * 1.257)]
    # beets tied to the side
    pb = A([.262, -.050, .315]); [fruit(b, pb + A([.012 * i, -.048 + .048 * i, -.035 - .014 * (i % 2)]), .0340, "beet", s("be", i), (.10, .1 * (i - 1), 1), 14, False) for i in range(3)]; chard(b, s("ch"), pb + A([.010, 0, .000]), .22); wrap(b, pb + A([.012, 0, .008]), Z, .020, .0036, 3, .007, s("tw")); tube(b, path(0, [pb + A([-.006, 0, .012]), (.232, -.045, .345), (.213, -.040, .350)], 0, 8), .0034, ROPE, 7, s("tr"))
    for e in (-1, 1):                                                                         # two shoulder straps on the flat back
        P = path(0, [(e * .078, .108, H * .90), (e * .085, .150, H * .88), (e * .098, .215, H * .66), (e * .100, .190, H * .36), (e * .078, .092, H * .13), (e * .070, .062, H * .12)], 0, 26); N = nrm_rows(np.cross(X * e, np.gradient(P, axis=0))); ribbon(b, P, N, .036, .0045, BROWNL, s("st", e)); pq = P[16]; buckle(b, pq + N[16] * .003, P[17] - P[15], N[16], .038, s("bk", e))
    [beam(b, (x, -.10, .007), (x, .07, .007), .022, .014, OILED, s("ru", x), **OK) for x in (-.07, .07)]
    return res(b, [disc_hull(.150, 0, H * .5, 10, (0, -.03)), disc_hull(.215, H * .5, H, 10, (0, -.03)), box_hull(-.15, .15, -.15, .08, H, H + .11)], pivot=FLOOR, view=SV(.38, 55, .92, .55, -126), close=dict(at=(0, -.05, H + .03), dist=.78, az=-116, pitch=40), notes="Pannier to carry on the back, flat behind, with two leather straps: turnips and potatoes heaped on straw, leeks standing at the back, three beets tied to the side.")

@lean(.65)
def pedlar_pots(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); g = np.random.default_rng(seed); hx, hy = .56, .40; n1, n2 = 45, 33
    G = A([[(x + .008 * math.sin(y * 14), y + .006 * math.sin(x * 11), .0030 + .0055 * max(0, noise3(A([[x * 7, y * 7, 1.3]]), 4)[0]) * min(1, (hx - abs(x)) / .1 + .4)) for y in np.linspace(-hy, hy, n2)] for x in np.linspace(-hx, hx, n1)]); cloth(b, G, STRIPE, s("cl"), .003); fringe(b, G[0], A([-1, 0, 0]), .035, LINEN, s("f0"), 26, .0022); fringe(b, G[-1], A([1, 0, 0]), .035, LINEN, s("f1"), 26, .0022)
    z = .0085; put_ = lambda kind, x, y, sc, k, mat, dz=0.: pot(b, kind, (x, y, z + dz), sc, s(kind, k), mat, 30)
    [put_("jug", x, .245 + .01 * (i % 2), sc, i, m) for i, (x, sc, m) in enumerate(((-.42, 1.30, TERRA), (-.235, 1.08, GLAZE), (-.075, 1.20, CREAM)))]
    crate(b, (.285, .175, z - .003), .44, .27, .125, s("cr"), 2, floor=3); bed = straw_bed(b, .085, .485, .060, .290, z + .018, .040, s("sb"))        # crate with straw and plates on edge
    for i in range(9): x = .110 + .030 * i; q = PBuf(); pot(q, "plate", (0, 0, 0), .98 if i % 3 else .90, s("pl", i), (CREAM, GLAZE)[i // 5], 30); R = rot("y", -1.36); r = .113 * (.98 if i % 3 else .90); b.merge(q.xform(R, (x, .170, z + .040 + r * .93)))
    for i, (x, y) in enumerate(((.415, .115), (.415, .215), (.455, .165))): pot(b, "cup", (x, y, bed(x, y) - .006), .92, s("cu", i), TERRA, 24)
    for k in range(4): put_("bowl", -.33, -.060, 1.32 - .02 * k, k, (TERRA, TERRA, CREAM, TERRA)[k], dz=.0265 * k)                                                        # nested bowls
    for k in range(5): put_("plate", -.075, -.040, 1.05, 10 + k, GLAZE, dz=.0105 * k)
    [put_("cup", .07 + .098 * i, -.085 - .012 * (i % 2), 1.0, 5 + i, (CREAM, GLAZE)[i % 2]) for i in range(4)]; put_("bottle", .455, -.045, 1.15, 0, GLAZE)
    q = PBuf(); pot(q, "cup", (0, 0, 0), 1.0, s("ov"), TERRA, 26); b.merge(q.xform(rot("z", .7) @ rot("x", -math.pi / 2 - .13), (-.17, -.235, z + .0425)))                          # one lies on its side
    [put_("bowl", x, -.255, .80, 20 + i, (GLAZE, TERRA, CREAM)[i]) for i, x in enumerate((-.42, .11, .28))]; slate(b, (-.02, -.300, .072), .10, .078, s("sl"), "jug", 6, np.stack([X, unit([0, .42, 1]), unit([0, -1, .42])], 1)); beam(b, (-.02, -.245, z), (-.02, -.290, .092), .010, .007, OILED, s("sp"), up=X, **OK)
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .012), box_hull(-.50, .02, .15, .34, .012, .24), box_hull(.065, .505, .04, .31, .012, .24), box_hull(-.47, .50, -.35, .03, .012, .10)], pivot=FLOOR, view=SV(.12, 50, .68, .75, -110), close=dict(at=(-.02, .0, .10), dist=1.02, az=-108, pitch=42), notes="A pedlar's pottery on a striped cloth on the ground, 1.2 x 0.8 m: jugs, nested bowls, plates stacked and standing on edge in a straw-lined crate, cups. Slate with a jug and six strokes.")

@lean(.6)
def cloth_packframe(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, H, yb = .215, 1.06, .115; zl = .20
    for e in (-1, 1): sweep(b, path(0, [(e * hx, yb - .025, 0), (e * hx, yb, .30), (e * hx, yb + .012, .70), (e * (hx - .012), yb + .045, H)], 0, 16), X, Y, .032, .026, OILED, s("po", e), 10, 4.); beam(b, (e * hx, yb - .010, zl - .014), (e * hx, -.175, zl - .014), .030, .028, OILED, s("ar", e), **OK); beam(b, (e * hx, -.150, 0), (e * hx, -.150, zl - .010), .028, .028, OILED, s("fl", e), up=X, **OK); beam(b, (e * hx, yb - .006, .070), (e * hx, -.150, .070), .018, .022, OILED, s("lo", e), **OK)
    for z in (.44, .70, .955): y = float(np.interp(z, [0, .3, .7, H], [yb - .025, yb, yb + .012, yb + .045])); beam(b, (-hx, y, z), (hx, y, z), .020, .030, OILED, s("ru", z), **OK)
    beam(b, (-hx, -.150, .070), (hx, -.150, .070), .018, .022, OILED, s("fr"), **OK); [beam(b, (-hx - .010, y, zl + .006), (hx + .010, y, zl + .006), .046, .012, OILED, s("sl", y), **OK) for y in (-.155, -.105, -.055, -.005, .045, .090)]
    z = zl + .012; hs = (.052, .046, .060, .044, .050, .040); mats = (SLATEL, FLAX, WOOL, OCHL, STRIPE, SAGEL)
    for i, (h, m) in enumerate(zip(hs, mats)): folded(b, (.004 * (-1) ** i, -.045 + .004 * (i % 2), z), .355 - .008 * (i % 3), .205, h, 4 + i % 2, s("fo", i), m); z += h + .001
    for x in (-.095, .095): strap_round(b, (x, -.045, (zl - .004 + z) / 2 + .001), .1085, (z - zl) / 2 + .0085, .016, X, .026, .0035, BROWNL, s("st", x), YZX); buckle(b, (x, -.045 - .1105, z - .10), Z, -Y, .028, s("bu", x))
    zb = .985; yb2 = -.030                                                                     # bar with ribbons in front of the frame
    for e in (-1, 1): beam(b, (e * (hx - .006), yb + .040, .985), (e * (hx - .006), yb2 - .018, zb), .020, .024, OILED, s("ba", e), **OK)
    rod(b, (-hx - .012, yb2, zb), (hx + .012, yb2, zb), .0085, OILED, s("bar"), 14); [rnd(b, [(0, 0), (.015, .001), (.016, .010), (0, .016)], (e * (hx + .010), yb2, zb), OILED, s("kn", e), 14, axis=X * e) for e in (-1, 1)]
    for i, (x, w, m) in enumerate(zip((-.150, -.090, -.032, .030, .090, .148), (.040, .030, .046, .034, .042, .030), (OCHL, SLATEL, LINEN, SAGEL, BROWNL, STRIPE))):       # ribbon rolls with a loose end
        r = .034 + .004 * (i % 3); lathe(b, [(.0080, -w / 2), (r, -w / 2), (r, w / 2), (.0080, w / 2)], (x, yb2, zb), X, 26, m, s("ri", i), grime=.25); [lathe(b, [(.0080, e * (w / 2 + .0045) - .003), (r + .008, e * (w / 2 + .0045) - .003), (r + .008, e * (w / 2 + .0045) + .003), (.0080, e * (w / 2 + .0045) + .003)], (x, yb2, zb), X, 26, OILED, s("rf", i, e)) for e in (-1, 1)]
        L = (.20, .15, .24, .17, .22, .14)[i]; zz = np.linspace(0, 1, 13); P = np.stack([0 * zz + x, yb2 - r - .0012 - .006 * np.sin(zz * 5) * zz, zb - L * zz], 1); sweep(b, P, X, Y, w * .94, .0014, m, s("rl", i), 4, 9., .25)
    for e in (-1, 1): P = path(0, [(e * .10, yb + .030, .955), (e * .105, yb + .085, .92), (e * .115, yb + .125, .72), (e * .125, yb + .100, .52), (e * .13, yb + .020, .435)], 0, 22); ribbon(b, P, nrm_rows(np.cross(X * e, np.gradient(P, axis=0))), .040, .005, BROWNL, s("sh", e))       # shoulder straps
    return res(b, [box_hull(-hx - .02, hx + .02, -.18, .14, 0, zl + .012), box_hull(-.18, .18, -.16, .07, zl, z), box_hull(-hx - .02, hx + .02, .09, .175, 0, H), box_hull(-hx - .02, hx + .02, yb2 - .05, .10, .93, 1.03)], pivot=FLOOR, view=SV(.54, 55, 1.02, .35), close=dict(at=(0, -.06, .92), dist=.86, az=-112, pitch=14), notes="Carrying frame of a cloth pedlar set down on its own feet: six folded lengths strapped to the ledge, six ribbon rolls with loose ends on a bar, shoulder straps at the back.")

@lean(.85)
def grain_bench(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); g = np.random.default_rng(seed)
    # low bench with a raised edge for three open sacks, two full sacks one on the other behind it
    top_boards(b, -.52, .52, -.27, .035, .150, .022, 3, s("t"), OILED); [beam(b, (x, -.245, .064), (x, .010, .064), .036, .128, OILED, s("l", x), **TK) for x in (-.44, .44)]; beam(b, (-.44, -.115, .075), (.44, -.115, .075), .024, .060, OILED, s("st"), **TK); beam(b, (-.52, -.277, .158), (.52, -.277, .158), .016, .050, OILED, s("ed"), **OK); [beam(b, (e * .528, -.285, .158), (e * .528, .035, .158), .016, .050, OILED, s("ee", e), **OK) for e in (-1, 1)]
    for i, (x, fill, R, H) in enumerate(((-.345, PEAS, .118, .265), (.000, LENTIL, .126, .235), (.345, GRAIN, .118, .280))): open_sack(b, (x, -.118, .150), R, H, s("os", i), fill, JUTE if i != 1 else CANVAS, .036)
    scoop(b, (.030, -.150, .150 + .235 * .93 + .046), rot("z", -2.2) @ rot("y", .42), s("sc"), OILED, .13, .032)
    sack(b, (-.02, .235, 0), .92, .40, .21, s("s1"), .04, JUTE); sack(b, (.02, .225, .195), .82, .37, .20, s("s2"), 3.10, JUTE)
    stave_tub(b, (-.255, .215, .388), .070, .076, .100, 14, s("tb"), OILED, .010, (.16, .82)); rnd(b, [(.066, .072), (.045, .078), (0, .082)], (-.255, .215, .388), GRAIN, s("tg"), 24); beam(b, (-.330, .215, .489), (-.180, .215, .489), .022, .006, OILED, s("strike"), **OK)       # corn measure with its strike
    for i, (x, kd, n) in enumerate(((-.345, "pod", 3), (.0, "lens", 4), (.345, "ear", 5))): slate(b, (x, -.2862 - .002, .118), .110, .062, s("p", i), kd, 0, XZY, .010, .006)
    return res(b, [box_hull(-.535, .535, -.285, .035, 0, .183), *[disc_hull(.13, .15, .42, 8, (x, -.118)) for x in (-.345, 0, .345)], box_hull(-.48, .46, .04, .43, 0, .39), disc_hull(.08, .388, .49, 8, (-.255, .215))], pivot=FLOOR, view=SV(.24, 55, .90, .62, -114), close=dict(at=(.03, -.13, .40), dist=.86, az=-110, pitch=38), notes="Low bench with three open sacks of peas, red lentils and wheat, a carved scoop, and two full sacks lying on each other behind it. On top a corn measure with its strike board.")

@lean(.65)
def oil_carrier(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, hy, H = .165, .150, .115; t = .014; [beam(b, (-hx, e * (hy - t / 2), .012 + H / 2), (hx, e * (hy - t / 2), .012 + H / 2), t, H, OILED, s("s", e), **OK) for e in (-1, 1)]
    for e in (-1, 1): slab(b, [(-hy + t, .012), (hy - t, .012), (hy - t, .012 + H), (.060, .165), (.034, .305), (.030, .385), (-.030, .385), (-.034, .305), (-.060, .165), (-hy + t, .012 + H)], (A([e * hx if e > 0 else -hx + t, 0, 0]), np.stack([Y, Z, X], 1)), t, OILED, s("e", e), r=.003, uvang=math.pi / 2)
    rod(b, (-hx - .014, 0, .360), (hx + .014, 0, .360), .0135, OILED, s("h"), 18); block(b, (2 * hx - 2 * t, 2 * hy - 2 * t, .012), (0, 0, .020), mat=OILED, seed=s("fl"), r=.002, step=.1, amp=.0003); beam(b, (-hx + t, 0, .070), (hx - t, 0, .070), .010, .090, OILED, s("m"), **OK); [beam(b, (0, -hy + t, .070) if e < 0 else (0, .005, .070), (0, -.005, .070) if e < 0 else (0, hy - t, .070), .010, .090, OILED, s("m2", e), **OK) for e in (-1, 1)]
    for i, (x, y, m) in enumerate(((-.076, -.070, GLAZE), (.076, -.070, CREAM), (-.076, .070, CREAM), (.076, .070, TERRA))):       # four oil jars with shoulders and two ears
        r, h = .058, .200 + .012 * (i % 2); c = A([x, y, .0262]); q = PBuf(); rnd(q, [(0, 0), (r * .70, 0), (r * .76, .006), (r * .96, h * .28), (r, h * .55), (r * .92, h * .72), (r * .55, h * .86), (r * .38, h * .91), (r * .38, h * .965), (r * .52, h * .985), (r * .50, h), (r * .34, h), (r * .30, h * .96), (0, h * .955)], (0, 0, 0), m, s("j", i), 32)
        for e in (-1, 1): tube(q, path(0, [(e * r * .40, 0, h * .945), (e * r * .82, 0, h * .955), (e * r * 1.02, 0, h * .86), (e * r * .90, 0, h * .715)], 0, 11), .0052, m, 8, s("ear", i, e))
        rnd(q, [(0, h * .955), (r * .33, h * .960), (r * .36, h + .013), (r * .30, h + .018), (0, h + .018)], (0, 0, 0), OILED, s("co", i), 16); G = A([[(r * k * math.cos(a), r * k * math.sin(a), h + z) for k, z in ((.02, .0215), (.32, .0205), (.40, .012), (.55, .000), (.62 + .05 * math.sin(5 * a), -.012))] for a in np.linspace(0, 2 * np.pi, 21)]) if i in (0, 3) else None
        if G is not None: sheet(q, G, CANVAS, s("cap", i), .0016); wrap(q, (0, 0, h + .0040), Z, r * .575, .0018, 2, .003, s("cw", i))
        b.merge(q.xform(rot("z", (.5, 2.5, -.6, .7)[i]), c))
    q = PBuf(); lathe(q, [(.0050, 0), (.0066, 0), (.0072, .040), (.041, .074), (.043, .084), (.0405, .0845), (.0385, .076), (.0055, .043)], n=30, mat=KCOP, seed=s("fu")); tube(q, path(0, [(.041, 0, .080), (.058, 0, .074), (.056, 0, .052), (.030, 0, .060)], 0, 11), .0022, KCOP, 7, s("fh")); b.merge(q.xform(rot("x", math.pi), (hx + .062, -.060, .0845)))                       # funnel upside down on the table
    [rod(b, (x, 0, .3735), (x, 0, .381), .0040, OILED, seed, 8) for x in (-hx + .007, hx - .007)]
    q = PBuf(); folded(q, (0, 0, 0), .13, .090, .020, 4, s("rag"), FLAX); b.merge(q.xform(rot("z", 1.3), (hx + .062, .070, 0)))
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .24), box_hull(-hx - .015, hx + .015, -.032, .032, .24, .386), disc_hull(.045, 0, .085, 8, (hx + .062, -.06))], pivot=TABLE, view=SV(.19, 62, .90, .30, -112), close=dict(at=(-.02, -.05, .20), dist=.60, az=-116, pitch=30), notes="Carrier with a round grip and four partitions for small oil jars with two ears, two of them with a tied cloth cap; copper funnel and a folded wiping cloth beside it.")

@lean(.6)
def herb_hoop(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); R, z = .235, -.40; a = np.linspace(0, 2 * np.pi, 41); P = np.stack([R * np.cos(a), R * np.sin(a), 0 * a + z], 1); N = np.stack([np.cos(a), np.sin(a), 0 * a], 1); sweep(b, P, Z, N, .024, .007, OILED, s("hoop"), 6, 5.); wrap(b, (R * .985, 0, z), Y, .015, .0024, 5, .005, s("jo"))
    loop(b, (0, 0, -.030), .016, .0036, Y, IRON, s("ring"), 22, 8); tube(b, path(0, [(0, 0, -.0140), (0, 0, .000), (.004, 0, .0125), (.016, 0, .017), (.026, 0, .008), (.025, 0, -.002)], 0, 17), .0034, IRON, 8, s("hk"))
    for i in range(3): t = .35 + i * 2.094; p = A([R * math.cos(t), R * math.sin(t), z]); tube(b, path(0, [(.003 * math.cos(t), .003 * math.sin(t), -.049), on_line((0, 0, -.049), p, .5) + Z * -.002, p + Z * .022, p + unit([math.cos(t), math.sin(t), 0]) * .0065 + Z * .0, p - Z * .014], 0, 16), .0028, ROPE, 7, s("c", i)); blob(b, p - Z * .016, (.007, .007, .006), ROPE, s("ck", i), 1, .1)
    blob(b, (0, 0, -.050), (.0085, .0085, .010), ROPE, s("kn"), 1, .1); kinds = ("green", "purple", "broad", "dry", "green", "purple", "dry", "broad", "green")
    for i, kd in enumerate(kinds): t = i * 2 * np.pi / 9 + .06; bundle(b, (R * math.cos(t) , R * math.sin(t), z - .010), s("b", i), .27 + .05 * (i % 3), kd, 12, 4)
    for i in range(9): t = i * 2 * np.pi / 9 + .06; o = A([math.cos(t), math.sin(t), 0]); tube(b, path(0, [o * (R + .0065) + Z * (z - .012), o * (R + .0065) + Z * (z + .010), o * R + Z * (z + .0155), o * (R - .0065) + Z * (z + .010), o * (R - .0065) + Z * (z - .012)], 0, 13), .0024, ROPE, 6, s("l", i))
    tube(b, [(0, 0, -.050), (0, 0, -.20), (0, 0, z + .03)], .0028, ROPE, 7, s("mid")); plait(b, (0, 0, z + .035), s("ga"), 11, .42)
    return res(b, [disc_hull(R + .09, z - .36, z + .02, 10)], pivot="at the hook it hangs from; everything is below it", view=dict(MV, **hung(-.44, 62, .78, .10, az=-112)), close=dict(at=(-.05, -.16, -.50), dist=.76, az=-114, pitch=8), notes="Wooden hoop on three cords: nine bundles of green, purple, broad-leaved and dry herbs around a plait of garlic. Hangs from one hook; needs 0.90 m below it.")
