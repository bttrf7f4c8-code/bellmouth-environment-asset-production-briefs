"""ORRA-1861 to 1870: market goods in the morning, everything filled up and set in order."""
from mk_base import *

# ---------------------------------------------------------------- 1861 sloping tray on crossed legs, five fruits in rows
@many(.6)
def x_tray(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); L, W, H, a, zc = 1.36, .80, .112, .32, .76; R = rot("x", a); t0 = A([0, 0, zc]); q = PBuf(); fcrate(q, (0, 0, 0), L, W, H, s("tr"), 1, floor=6)
    w = (L - .052) / 5; K = (("tomato", .0305, "apple", 4), ("pear", .0290, "pear", 3), ("greenapple", .0350, "apple", 5), ("onion", .0330, "onion", 2), ("plum", .0245, "lens", 4))
    for i, (kd, r, pic, n) in enumerate(K):
        x0 = -L / 2 + .026 + i * w; straw_bed(q, x0 + .008, x0 + w - .008, -W / 2 + .015, W / 2 - .015, .0225, .024, s("sb", i)); fruit_rows(q, x0 + .008, x0 + w - .008, -W / 2 + .020, W / 2 - .020, .046, r, kd, s("f", i), axis=(0, -.25, 1))
        if i: beam(q, (x0, -W / 2 + .014, H / 2 + .011), (x0, W / 2 - .014, H / 2 + .011), .010, H - .026, PINE, s("dv", i), **PK)
    b.merge(q.xform(R, t0)); n = R @ -Y
    for i, (kd, r, pic, k) in enumerate(K): c = R @ A([-L / 2 + .026 + (i + .5) * w, -W / 2 - .0125, .052]) + t0; slate(b, c, .125, .074, s("sl", i), pic, k, np.stack([X, R @ Z, n], 1), .010, .006)
    for y in (-.27, .27): c = R @ A([0, y, -.024]) + t0; beam(b, c - X * (L / 2 - .02), c + X * (L / 2 - .02), .050, .044, PINE, s("rl", y), up=R @ Z, **PK)
    for x in (-.52, .52):
        for k, y in enumerate((-.27, .27)): top = R @ A([0, y, -.044]) + t0; beam(b, (x + (k - .5) * .044, -y * 1.36, 0), (x + (k - .5) * .044, top[1], top[2] + .004), .038, .058, PINE, s("lg", x, k), up=X, **PK)
        bolt(b, (x + np.sign(x) * .040, 0, .395), X * np.sign(x), .011, s("bt", x))
    beam(b, (-.60, .235, .22), (.60, .235, .22), .030, .056, PINE, s("st"), up=Y, **PK)
    fcrate(b, (-.02, -.02, 0), .66, .44, .27, s("cr"), 3); [gourd(b, (-.19 + .185 * (i % 3), -.105 + .20 * (i // 3), .115), .088, s("g", i), (.2 * (i % 2), .1, 1)) for i in range(6)]
    [gourd(b, (-.10 + .18 * i, -.01, .235), .080, s("h", i), (.1, .3, 1)) for i in range(2)]
    pts = [R @ A(p) + t0 for p in box_hull(-L / 2, L / 2, -W / 2 - .02, W / 2, -.04, H + .01)]
    return res(b, [pts, box_hull(-.60, .60, -.38, .38, 0, .46)], pivot=FLOOR, view=dict(MV, eye=1.55, fill=.82, az=-114), close=dict(at=(-.20, -.12, .80), dist=1.15, az=-106, pitch=34), notes="Sloping display tray on crossed legs, filled for the morning: tomatoes, pears, green apples, onions and plums laid out one by one in rows on straw, a chalk slate for each. A crate of ribbed squashes stands below. 1.36 x 0.80 m, front edge at 0.66 m, back edge at 0.98 m. Slates carry pictures and strokes, no letters.")

# ---------------------------------------------------------------- 1862 four round fish baskets on a step of wet planks
@lean(.6)
def fish_step(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx = .66
    for z, y0, y1, k in ((.34, -.52, -.03, 0), (.64, .02, .51, 1)):
        planks(b, -hx, hx, y0, y1, z, .032, 4, s("top", k), TIMBER, {**UW, "wet": .5}, None, .06, .010)
        for x in (-hx + .06, 0, hx - .06): beam(b, (x, y0 + .02, z - .058), (x, y1 - .02, z - .058), .050, .052, TIMBER, s("br", k, x), **UW); [beam(b, (x, y, 0), (x, y, z - .084), .050, .050, TIMBER, s("lg", k, x, y), up=X, **UW) for y in (y0 + .05, y1 - .05)]
        for y in (y0 + .05, y1 - .05): beam(b, (-hx + .06, y, .13), (hx - .06, y, .13), .026, .050, TIMBER, s("rl", k, y), **UW)
    c = np.linspace(0, 2 * np.pi, 91)[:-1]; S_ = np.stack([.265 * np.cos(c), .265 * np.sin(c)], 1)
    for i, (x, y, z, kd, L, n) in enumerate(((-.345, -.285, .34, 0, .285, 8), (.345, -.285, .34, 1, .235, 5), (-.345, .275, .64, 2, .270, 6), (.345, .275, .64, 0, .240, 9))):
        q = PBuf(); weave_form(q, S_, lambda t: .80 + .20 * t, .125, s("bk", i), 24, .0080); ice = ice_round(q, .222, .030, .066, s("ic", i), .032); g = np.random.default_rng(s("g", i))
        for j in range(n):
            u = (j - (n - 1) / 2) / ((n - 1) / 2); a = math.pi / 2 + (.10 if i % 2 else -.12) + .10 * g.normal(); xf = u * .165; yn = -.150 + .055 * u * u; (lay_fish(q, ice, xf, yn, a, L * (1 - .10 * abs(u)), kd, s("f", i, j), .02 * g.normal()) if kd != 1 else lay_fish(q, ice, xf * .75, yn + .02, a + .5 * u, L, 1, s("f", i, j)))
        weed(q, -.20, .05, .118, .22, .3, s("w", i), 4, .5); weed(q, .19, -.05, .115, .18, 2.7, s("v", i), 3, .4)
        tilt = .26; b.merge(q.xform(rot("x", tilt), (x, y, z + .212 * math.sin(tilt)))); beam(b, (x - .16, y + .215, z + .054), (x + .16, y + .215, z + .054), .044, .108, TIMBER, s("wg", i), **UW)
    slate(b, (0, -.533, .275), .150, .090, s("sl"), "fish", 6, XZY, .012, .007); tube(b, path(0, [(-.055, -.530, .325), (0, -.527, .345), (.055, -.530, .325)], 0, 9), .0020, ROPE, 6, s("sr"))
    [stain(b, (x, y, 0), .16, .09, s("wt", x), WATER, .0015, 30) for x, y in ((-.30, -.36), (.38, -.40))]
    return res(b, [box_hull(-hx, hx, -.52, -.01, 0, .34), box_hull(-hx, hx, .01, .52, 0, .64), *[bar_hull((x, y - .20, z + .10), (x, y + .20, z + .20), .52, .20) for x, y, z in ((-.345, -.285, .34), (.345, -.285, .34), (-.345, .275, .64), (.345, .275, .64))]], pivot=FLOOR, view=dict(MV, eye=1.6, fill=.82, az=-112), close=dict(at=(-.30, -.30, .48), dist=1.05, az=-108, pitch=38), notes="Fishmonger's step early in the morning: four round baskets tilted towards the buyers, filled with crushed ice, twenty-eight fish in three kinds and weed. The planks are wet, water has dripped on the ground. 1.32 x 1.11 m, steps at 0.34 and 0.64 m, 0.93 m high. The puddles use the project's still-water material. No real species is shown.")

# ---------------------------------------------------------------- 1863 counter scale with two plates above the beam
@lean(.8)
def twin_scale(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); E = superell(.205, .072, 3.4, 56)
    slab(b, E * 1.05, (A([0, 0, .016]), X3), .016, GIRON, s("f0"), .003); slab(b, E, (A([0, 0, .060]), X3), .044, GIRON, s("f1"), .004); slab(b, E * .90, (A([0, 0, .070]), X3), .010, GIRON, s("f2"), .003)
    ribbon(b, np.c_[E * 1.002, np.full(len(E), .040)], np.c_[E / np.linalg.norm(E, axis=1)[:, None], 0 * E[:, 0]], .0045, .0014, BRASS, s("ln"), True)
    rnd(b, [(0, 0), (.026, 0), (.028, .006), (.016, .016), (.013, .050), (.018, .062), (.013, .070), (0, .074)], (0, 0, .070), BRASS, s("co"), 24); P = A([(-.052, 0, .144), (-.046, 0, .185), (0, 0, .214), (.046, 0, .185), (.052, 0, .144)]); tube(b, path(0, P, 0, 25), .0042, BRASS, 8, s("ar")); rod(b, (-.050, 0, .146), (.050, 0, .146), .0045, BRASS, s("ab"), 10)
    rod(b, (0, -.006, .144), (.004, -.006, .200), .0021, IRON, s("nd"), 8); [rod(b, (x, 0, .150), (x, 0, .158), .0016, BRASS, s("tk", x), 6) for x in (-.02, 0, .02)]
    zl, zr = .148, .154                                                                      # the loaded pan stands a little lower
    for x, z in ((-.150, zl), (.150, zr)): rnd(b, [(0, .062), (.017, .062), (.019, .068), (.0085, .074), (.0085, z - .012), (.022, z - .004), (.022, z), (0, z)], (x, 0, 0), IRON, s("ps", x), 18)
    lathe(b, [(0, .0), (.050, .0), (.085, .008), (.122, .030), (.140, .060), (.146, .061), (.144, .066), (.137, .0655), (.119, .034), (.084, .012), (.050, .004), (0, .004)], (-.150, 0, zl), Z, 52, BRASS, s("pn"), closed=False)
    pile(b, s("pl"), in_oval(.118, .118, -.150, 0.), (-.27, -.03, -.12, .12), 16, [("potato", .030, 2), ("potato", .024, 1)], zl + .018, .34, cone=.10, c=(-.150, 0), nseg=14)
    rnd(b, [(0, 0), (.082, 0), (.086, .003), (.086, .010), (.082, .012), (.078, .009), (0, .008)], (.150, 0, zr), BRASS, s("pr"), 48); weight(b, (.135, .012, zr + .008), .030, s("w1")); weight(b, (.192, -.018, zr + .008), .017, s("w2")); weight(b, (.168, .052, zr + .008), .013, s("w3"))
    x0, y0 = .0, -.150; slab(b, rect(-.165, .165, -.030, .030), (A([x0, y0, .030]), X3), .030, OILED, s("bk"), .003)
    for i, r in enumerate((.026, .0215, .017, .0135, .0105)): xw = x0 - .128 + .062 * i; loop(b, (xw, y0, .0306), r * 1.18, .0012, Z, IRON, s("rg", i), 26, 6); weight(b, (xw, y0, .030), r, s("wt", i))
    cloth_ = PBuf(); folded(cloth_, (0, 0, 0), .15, .11, .018, 3, s("fc"), CHECK); b.merge(cloth_.xform(rot("z", .3), A([-.285, -.125, 0])))
    return res(b, [box_hull(-.215, .215, -.075, .075, 0, .15), disc_hull(.14, zl, zl + .13, 12, (-.150, 0)), disc_hull(.086, zr, zr + .07, 10, (.150, 0)), box_hull(-.165, .165, -.18, -.12, 0, .085)], pivot=TB, view=dict(MV, **small(.13, 66, .84, az=-112, eye=.44)), close=dict(at=(-.02, -.04, .17), dist=.62, az=-104, pitch=24), notes="Counter scale with the pans above the beam, so nothing hangs in the way: green cast foot with a brass line, pointer in a brass arch, a deep pan of potatoes against three brass weights. Five more weights stand in their block by size. 0.62 x 0.33 m with the block and the folded cloth, 0.35 m high. The pans do not move.")

# ---------------------------------------------------------------- 1864 shallow round basket, fruit heaped to a point
@many(.65)
def fruit_crown(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); R = .275; c = np.linspace(0, 2 * np.pi, 97)[:-1]; weave_form(b, np.stack([R * np.cos(c), R * np.sin(c)], 1), lambda t: .74 + .26 * t ** .7, .115, s("bk"), 30, .0078)
    G = A([[(r * math.cos(t), r * math.sin(t), z + .006 * math.sin(5 * t + 2)) for r, z in ((.03, .032), (.12, .036), (.19, .050), (.225, .085), (.262, .124), (.290, .132), (.306, .118), (.312, .088 + .012 * math.sin(7 * t)))] for t in np.linspace(0, 2 * np.pi, 73)]); slab_grid(b, G[:, ::-1], .0026, CHECK, s("cl"), grime=.25)
    ring_ = lambda n, rr, z, kd, r, ph, ax=.4: [ffruit(b, (rr * math.cos(t), rr * math.sin(t), z), r * g.uniform(.96, 1.03), kd, s(kd, z, i), unit([ax * math.cos(t), ax * math.sin(t), 1]), 14, i % 2 == 0) for i, t in enumerate(np.arange(n) * 2 * np.pi / n + ph)]
    ring_(17, .208, .124, "apple", .0365, .1); ring_(11, .132, .112, "quince", .036, .3); ring_(12, .150, .176, "greenapple", .0345, .0); ring_(6, .070, .165, "quince", .036, .2); ring_(8, .098, .226, "pear", .0300, .2, .9); ring_(4, .042, .262, "fig", .026, .4); ring_(1, 0., .292, "pear", .031, 0., .05)
    [ffruit(b, (.182 * math.cos(t), .182 * math.sin(t), .172), .0215, "plum", s("pm", i), g.normal(0, 1, 3), 11, False) for i, t in enumerate(np.arange(12) * 2 * np.pi / 12 + .25)]
    for i, t in enumerate((-2.1, -1.0, .6)):                                                   # bunches of small dark berries hang over the rim
        o = A([math.cos(t), math.sin(t), 0]); p = o * .268 + Z * .160; e = np.cross(Z, o); tube(b, path(0, [o * .20 + Z * .188, p + Z * .018, p + o * .040 - Z * .02, p + o * .048 - Z * .10], 0, 12), .0022, OILED, 6, s("st", i))
        for j in range(30): u = j / 30; rr = .030 * (1 - u) ** .6 + .004; k = j * 2.4; q = p + o * (.044 + .012 * math.sin(k)) + e * (rr * math.cos(k)) - Z * (.006 + .105 * u) + o * rr * .55 * math.sin(k); ffruit(b, q, .0102 * g.uniform(.9, 1.1), "plum", s("b", i, j), Z, 8, False)
    pts = A([(o_ * math.cos(t), o_ * math.sin(t), z) for o_, t, z in ((.19, .2, .172), (.18, 1.9, .185), (.20, 3.1, .170), (.11, 4.4, .245), (.05, 1., .305))]); leaves(b, pts, nrm_rows(g.normal(0, 1, (5, 3)) * (1, 1, .3)), Z + 0 * pts, .085, .040, CELL["orchard"], LEAF4, droop=.25)
    return res(b, [disc_hull(R + .035, 0, .15, 12), disc_hull(.19, .15, .32, 10)], pivot=TB, view=dict(MV, **small(.15, 62, .84, az=-116, eye=.50)), close=dict(at=(-.02, -.10, .19), dist=.68, az=-110, pitch=24), notes="Shallow round basket for the middle of a stall: apples, quinces, green apples, pears and figs built up in rings to a point, plums in the gaps, three bunches of dark berries over the rim, a checked cloth below. Willow, 0.61 m across, 0.33 m high. The fruit is one mesh with the basket.")

# ---------------------------------------------------------------- 1865 low square basket with tied bunches
@lean(.6)
def bunch_basket(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); a, c, H, z0 = .355, .245, .185, .245
    fcrate(b, (0, 0, 0), .66, .44, z0 - .004, s("cr"), 2, TIMBER, None, .016)                 # upturned crate as a stand
    planks(b, -.33, .33, -.22, .22, z0, .014, 4, s("cl"), TIMBER, UW, None, .06, .006); weave_box(b, a, c, H, s("bk"), 5., .90, .0085, 34, z0)
    for sx in (-1, 1): twist_handle(b, path(s("h", sx), [(sx * (a - .004), -.085, z0 + H - .02), (sx * (a + .020), -.070, z0 + H + .055), (sx * (a + .030), 0, z0 + H + .085), (sx * (a + .020), .070, z0 + H + .055), (sx * (a - .004), .085, z0 + H - .02)], 0, 26), s("ht", sx), .0060, .0062)
    straw_bed(b, -a + .045, a - .045, -c + .040, c - .040, z0 + .012, .125, s("sb")); zf = z0 + .150
    for i in range(5): x = -.262 + .062 * i; root_bunch(b, (x, .040 + .02 * (i % 2), zf + .030), (0, -1, -.05), "carrot", 5, s("c", i), .0150, .15, .5)          # carrots with the tips to the buyer
    for i in range(3): root_bunch(b, (.095 + .088 * i, .055 - .015 * (i % 2), zf + .040), (.06 * (i - 1), -1, -.12), "beet", 4, s("b", i), .031, .17, .6)
    for i in range(10): ffruit(b, (.055 + .058 * (i % 5) + .025 * (i // 5), -.150 + .050 * (i // 5), zf + .018 + .010 * (i // 5)), .0255, "turnip", s("t", i), (.2, -.9, .3), 14)
    [ffruit(b, (-.255 + .086 * i, .178, zf + .022 + .006 * (i % 2)), .034, "onion", s("on", i), (.15 * (-1) ** i, .2, 1), 14) for i in range(7)]
    slate(b, (0, -c - .022, z0 + .110), .150, .085, s("sl"), "carrot", 5, XZY, .012, .007)
    return res(b, [box_hull(-.34, .34, -.23, .23, 0, z0), box_hull(-a - .03, a + .03, -c - .03, c + .02, z0, z0 + H + .05)], pivot=FLOOR, view=dict(MV, eye=1.15, fill=.80, az=-114), close=dict(at=(-.02, -.10, z0 + .20), dist=.92, az=-108, pitch=36), notes="Low basket with two handles on an upturned crate: five bunches of carrots and three of beet with fresh leaves, tips to the front, ten small turnips beside them and a row of onions behind. 0.81 x 0.59 m, rim at 0.43 m, leaves up to 0.65 m. Slate with a carrot and five strokes.")

# ---------------------------------------------------------------- 1866 potter's tree over a round table
@lean(.6)
def pot_tree(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); zt, RT = .58, .62
    c_ = np.linspace(0, 2 * np.pi, 65)[:-1]; xs = np.linspace(-RT, RT, 8)                       # round table of seven boards
    for x0, x1 in zip(xs[:-1], xs[1:]): u = np.linspace(x0 + .0015, x1 - .0015, 9); h = np.sqrt(np.clip(RT * RT - u * u, 0, None)); P = [(x, -k) for x, k in zip(u, h) if k > .001] + [(x, k) for x, k in zip(u[::-1], h[::-1]) if k > .001]; slab(b, P, (A([0, 0, zt]), X3), .032, OILED, s("tb", x0), .002, uvang=np.pi / 2)
    [beam(b, (-math.sqrt(RT ** 2 - y * y) + .04, y, zt - .056), (math.sqrt(RT ** 2 - y * y) - .04, y, zt - .056), .055, .046, OILED, s("bt", y), **OW) for y in (-.33, .33)]
    for k in range(4): t = math.pi / 4 + k * math.pi / 2; e = A([math.cos(t), math.sin(t), 0]); beam(b, e * .50, e * .425 + Z * (zt - .034), .050, .050, OILED, s("lg", k), up=np.cross(Z, e), **OW)
    for k in range(2): t = math.pi / 4 + k * math.pi / 2; e = A([math.cos(t), math.sin(t), 0]); beam(b, -e * .47 + Z * (.17 + .042 * k), e * .47 + Z * (.17 + .042 * k), .042, .042, OILED, s("cr", k), **OW)
    H = 1.86; rnd(b, [(0, zt - .16), (.030, zt - .16), (.030, zt + .02), (.040, zt + .035), (.026, zt + .06), (.024, 1.0), (.021, 1.5), (.019, H - .06), (.028, H - .045), (.016, H - .025), (.024, H + .005), (0, H + .030)], (0, 0, 0), OILED, s("po"), 20, along=True)
    L3 = ((1.06, 8, .265), (1.36, 7, .215), (1.64, 6, .160)); cups = (GREENGLZ, CREAM, TERRA, SLATEB)
    for j, (z, n, r) in enumerate(L3):
        for i in range(n):
            t = i * 2 * math.pi / n + .3 * j; e = A([math.cos(t), math.sin(t), 0]); bar(b, e * .012 + Z * z, e * r + Z * (z + r * .22), .0075, s("pg", j, i), OILED, 9, 0., .15); m = cups[(i + j) % 4]
            tip = e * (r - .020) + Z * (z + (r - .02) * .22 + .008)
            v = PBuf()
            if j == 0: body = POTS["jug"]; rnd(v, [(r_ * .78, z_ * .78) for r_, z_ in body], (0, 0, 0), m, s("jb", i), 26); a_ = np.linspace(0, 1, 13); tube(v, np.stack([(.060 + .040 * np.sin(np.pi * a_)) * .78, 0 * a_, (.115 + .075 * a_) * .78], 1), .0058, m, 8, s("jh", i)); grab = A([.078, 0, .121])
            else: rnd(v, [(0, 0), (.030, 0), (.034, .006), (.041, .050), (.042, .082), (.039, .083), (.037, .050), (.029, .010), (0, .009)], (0, 0, 0), m, s("cb", j, i), 26); a_ = np.linspace(-1.25, 1.25, 12); tube(v, np.stack([.036 + .032 * np.cos(a_), 0 * a_, .046 + .028 * np.sin(a_)], 1), .0050, m, 8, s("ch", j, i)); grab = A([.066, 0, .054])
            f = np.cross(Z, e); Rm = np.stack([Z, f, np.cross(Z, f)], 1); b.merge(v.xform(Rm, tip - Rm @ grab - Z * .0135))                 # hangs by its handle
    for i in range(10):                                                                       # on the table: stacks in a ring
        t = i * 2 * math.pi / 10 - .3; e = A([math.cos(t), math.sin(t), 0]); m = (CREAM, SLATEB, GREENGLZ, TERRA)[i % 4]; p = e * .465 + Z * zt
        if i % 3 == 0: [pot(b, "bowl", p + Z * (.0225 * k), .92, s("bw", i, k), m, 26) for k in range(5)]
        elif i % 3 == 1: [pot(b, "plate", p + Z * (.0125 * k), .98, s("pl", i, k), m, 28) for k in range(8)]
        else: pot(b, "crock", p, 1.05, s("ck", i), m, 26)
    for i in range(5): t = i * 2 * math.pi / 5; e = A([math.cos(t), math.sin(t), 0]); pot(b, ("bottle", "crock")[i % 2], e * .20 + Z * zt, .95, s("in", i), (GREENGLZ, TERRA, CREAM, SLATEB, TERRA)[i], 24)
    for i, (x, y, k) in enumerate(((-.17, -.18, 2.1), (.19, -.14, 1.8), (.02, .22, 2.0))): pot(b, ("crock", "jug", "crock")[i], (x * 1.1, y * 1.1, .0), k, s("fl", i), (TERRA, GREENGLZ, TERRA)[i], 34)
    return res(b, [disc_hull(RT, zt - .08, zt + .02, 14), disc_hull(RT - .02, zt + .02, zt + .20, 12), disc_hull(.30, zt + .20, 1.52, 8), disc_hull(.20, 1.52, 1.90, 8), disc_hull(.44, 0, zt - .08, 8)], pivot=FLOOR, view=dict(MV, eye=1.60, fill=.84, az=-112), close=dict(at=(-.06, -.24, 1.02), dist=1.45, az=-106, pitch=12), notes="Potter's tree: a turned post through a round table, eight jugs and thirteen mugs hang on its pegs by their handles, bowls, plates and crocks stand in a ring below, three big pots on the ground between the legs. Four glazes. Table 1.24 m across at 0.58 m, 1.89 m high. Made to be seen from all sides.")

# ---------------------------------------------------------------- 1867 cloth rolls standing in a trough by colour
@lean(.7)
def upright_bolts(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx = .74; zs = .40
    for x in (-hx + .03, hx - .03): P = [(-.30, 0), (-.24, 0), (.20, 0), (.26, 0), (.26, .98), (.21, 1.01), (.16, .98), (.12, .62), (-.02, .50), (-.27, .46), (-.30, .43)]; slab(b, ccw([(y, z) for y, z in P]), (A([x + .014, 0, 0]), YZX), .028, OILED, s("sd", x), .004, uvang=np.pi / 2)
    planks(b, -hx + .044, hx - .044, -.27, .02, zs, .024, 2, s("sh"), OILED, OW, None, .06, .002); planks(b, -hx + .044, hx - .044, .00, .24, .135, .024, 2, s("fl"), OILED, OW, None, .06, .002)
    beam(b, (-hx + .044, .240, .86), (hx - .044, .240, .86), .022, .070, OILED, s("b1"), **OW); beam(b, (-hx + .044, .245, .46), (hx - .044, .245, .46), .022, .070, OILED, s("b2"), **OW); beam(b, (-hx + .044, .030, .455), (hx - .044, .030, .455), .022, .080, OILED, s("b3"), **OW); beam(b, (-hx + .044, -.262, .345), (hx - .044, -.262, .345), .022, .078, OILED, s("b4"), **OW); beam(b, (-hx + .044, -.284, .424), (hx - .044, -.284, .424), .016, .036, OILED, s("b5"), **OW)
    mats = (LINEN, CLAYL, OCHL, CHECK, SAGEL, SLATEL, SPRIG, FLAX, LINEN, OCHL)
    for i in range(10): x = -hx + .118 + i * .1340; L = 1.02 + .10 * g.uniform(-1, 1); bolt_roll(b, (x, .104, .162), (.02 * g.normal(), .085, 1), L, .0565 + .003 * g.normal(), mats[i], s("r", i), .030)
    for i, (x, n, m2) in enumerate(((-.50, 4, (SLATEL, FLAX, SAGEL, CHECK)), (0, 5, (OCHL, CLAYL, SPRIG, FLAX, LINEN)), (.50, 4, (CHECK, SAGEL, OCHL, SLATEL)))):
        z = zs + .001
        for k in range(n): h = .040 + .008 * g.random(); folded(b, (x + .006 * g.normal(), -.128 + .004 * g.normal(), z), .37, .235, h, 4, s("f", i, k), m2[k % len(m2)]); z += h + .002
    beam(b, (-.36, -.286, .447), (.62, -.286, .447), .024, .008, OILED, s("yd"), **VW); [rod(b, (-.36 + .098 * k, -.297, .4515), (-.36 + .098 * k, -.276, .4515), .0010, BRASS, s("tk", k), 6) for k in range(11)]
    return res(b, [box_hull(-hx, hx, -.30, .26, 0, .43), box_hull(-hx, hx, -.02, .26, .43, 1.02), box_hull(-hx + .05, hx - .05, .03, .28, 1.02, 1.26), box_hull(-.70, .70, -.25, 0, .43, .65)], pivot=FLOOR, view=dict(MV, eye=1.50, fill=.82, az=-116), close=dict(at=(-.10, -.12, .70), dist=1.25, az=-108, pitch=20), notes="Cloth dealer's trough: ten rolls stand upright behind a rail, ordered by colour, and lean a little backwards; on the bench in front three piles of folded lengths and a yard stick with brass marks. 1.48 x 0.58 m, bench at 0.40 m, rolls up to 1.30 m. Six cloth materials of the home sets.")

# ---------------------------------------------------------------- 1868 five open sacks in a sloping frame
@lean(.75)
def slant_sacks(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx = .82; a = .20
    for y0, y1, z0, z1, k in ((-.50, -.06, .10, .19, 0), (-.04, .40, .33, .42, 1)):               # two sloping floors, one behind the other
        for x in (-hx + .04, 0, hx - .04): beam(b, (x, y0, z0 - .040), (x, y1, z1 - .040), .060, .052, TIMBER, s("br", k, x), **UW)
        d = unit([0, y1 - y0, z1 - z0]); nn = np.cross(X, d); q = PBuf(); planks(q, -hx, hx, 0, math.hypot(y1 - y0, z1 - z0), 0, .024, 4, s("pl", k), TIMBER, UW, None, .06, .006); b.merge(q.xform(np.stack([X, d, nn], 1), A([0, y0, z0 + .010]))); beam(b, (-hx, y0 - .011, z0 + .020), (hx, y0 - .011, z0 + .020), .022, .090, TIMBER, s("lp", k), **UW)
        for x in (-hx + .04, 0, hx - .04): [beam(b, (x, y, 0), (x, y, z - .062), .056, .050, TIMBER, s("lg", k, x, y), up=X, **UW) for y, z in ((y0 + .030, z0 + .006), (y1 - .030, z1 - .006)) if z > .12]
    Rx = rot("x", a); fills = ((-.53, 0, PEAS, "pod"), (0, 0, LENTIL, "lens"), (.53, 0, BEAN, "pod"), (-.29, 1, GRAIN, "ear"), (.29, 1, DARKBEAN, "lens"))
    for i, (x, k, m, pic) in enumerate(fills):
        q = PBuf(); open_sack(q, (0, 0, 0), .178 + .004 * g.normal(), .36, s("sk", i), m, JUTE, .085); sc_ = PBuf(); scoop(sc_, (0, 0, 0), np.eye(3), s("sc", i), (OILED, KCOP)[i == 3], .13, .034); q.merge(sc_.xform(rot("z", (-2.2, -1.2, -2.6, -.7, -1.9)[i]) @ rot("y", .30), A([.035, .010, .418])))
        slate(q, (0, -.196, .245), .105, .066, s("sl", i), pic, 2 + i % 4, M3(unit([0, -1, .10]), Z), .009, .006); c0 = A([x, -.285 if k == 0 else .175, (.142 if k == 0 else .372) + .012]); b.merge(q.xform(Rx, c0))
    x = hx - .16; [paper_bag(b, (x + .010 * (i % 2), .130 + .115 * i, .372 + .012 + .026 * i), .150, .095, .200, s("pb", i), .1 * (-1) ** i) for i in range(2)]
    q = PBuf(); lathe(q, [(0, 0), (.070, 0), (.072, .004), (.072, .118), (.069, .118), (.068, .006), (0, .006)], (0, 0, 0), Z, 36, OILED, s("ms"), closed=False); [band(q, .0725, z, z + .012, .0012, s("mb", z)) for z in (.012, .092)]; b.merge(q.xform(Rx, A([-hx + .115, .16, .384])))
    return res(b, [box_hull(-hx, hx, -.52, -.05, 0, .52), box_hull(-hx, hx, -.05, .42, 0, .80)], pivot=FLOOR, view=dict(MV, eye=1.50, fill=.82, az=-114), close=dict(at=(-.20, -.32, .50), dist=1.15, az=-108, pitch=32), notes="Dry goods in two sloping rows so that every buyer looks into the sacks: green peas, red lentils and white beans in front, wheat and dark beans behind, filled to a cone, a scoop in each and a slate with a picture on every sack. Corn measure and two filled paper bags at the ends. 1.64 x 0.92 m, 0.84 m high.")

# ---------------------------------------------------------------- 1869 sealed jars on a step bench
@lean(.7)
def sealed_jars(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx = .72; z1, z2 = .20, .46
    for x in (-hx + .02, 0, hx - .02): slab(b, ccw([(-.40, 0), (.30, 0), (.30, z2 - .030), (-.05, z2 - .030), (-.05, z1 - .030), (-.40, z1 - .030)]), (A([x + .017, 0, 0]), YZX), .034, OILED, s("sd", x), .003)
    planks(b, -hx, hx, -.42, -.05, z1, .030, 2, s("p1"), OILED, OW, None, .06, .003); planks(b, -hx, hx, -.07, .32, z2, .030, 2, s("p2"), OILED, OW, None, .06, .003)
    def jar(c, r, H, m, k, sleeve):
        c = A(c, float); pr = [(0, 0), (.52, 0), (.60, .02), (.86, .22), (1., .46), (.97, .62), (.72, .80), (.42, .88), (.38, .94), (.46, 1.), (.40, 1.005), (.30, .99), (0, .985)]; rnd(b, [(x * r, z * H) for x, z in pr], c, m, s("j", k), 44)
        for sx in (-1, 1): t = np.linspace(0, 1, 13); tube(b, np.stack([c[0] + sx * r * (.42 + .52 * np.sin(np.pi * t) ** .8 * (1 - .15 * t)), 0 * t + c[1], c[2] + H * (.92 - .24 * t)], 1), np.interp(t, [0, .5, 1], [r * .085, r * .062, r * .085]), m, 9, s("e", k, sx))
        zc = c[2] + H
        rnd(b, [(0, -.002), (r * .47, -.002), (r * .505, -.022), (r * .56, -.034), (r * .60, -.032), (r * .565, -.010), (r * .52, .006), (r * .30, .013), (0, .015)], (c[0], c[1], zc), (WAX, FLAX, CANVAS)[k % 3], s("cp", k), 30); wrap(b, (c[0], c[1], zc - .020), Z, r * .535, .0020, 3, .0040, s("cw", k), Y_RED if k % 3 == 0 else ROPE)
        if sleeve:
            q = PBuf(); prof = lambda t: r * float(np.interp(t, [0, .05, .22, .46, .60], [.60, .66, .90, 1.035, 1.010])); n = 46; [tube(q, A([(prof(u) * math.cos(a_ + .05 * math.sin(9 * u)) + .0, prof(u) * math.sin(a_ + .05 * math.sin(9 * u)), .004 + H * u) for u in np.linspace(.0, .58, 8)]), .0062, STRAW, 5, s("sv", k, i)) for i, a_ in enumerate(np.arange(n) * 2 * np.pi / n)]
            [tube(q, A([((prof(u) + .0075) * math.cos(a_), (prof(u) + .0075) * math.sin(a_), H * u + .002 * math.sin(6 * a_)) for a_ in np.linspace(0, 2 * np.pi, 49)[:-1]]), .0034, ROPE, 6, s("sb", k, u), closed=True) for u in (.08, .22, .38, .55)]; b.merge(q.xform(t=c))
    for i, x in enumerate((-.46, 0, .46)): jar((x, .125, z2), .168, .62, (TERRA, CREAM, TERRA)[i], i, True)
    for i, x in enumerate((-.56, -.30, -.04)): jar((x, -.235, z1), .098, .335, (GREENGLZ, TERRA, SLATEB)[i], 4 + i, False)
    q = PBuf(); lathe(q, [(.012, 0), (.014, .055), (.082, .115), (.087, .118), (.085, .121), (.079, .118), (.011, .058), (.009, 0)], (0, 0, 0), Z, 32, KCOP, s("fn")); b.merge(q.xform(rot("x", np.pi), A([.225, -.24, z1 + .121])))
    for k, (x, r, h) in enumerate(((.385, .052, .135), (.505, .043, .108), (.605, .034, .082))): lathe(b, [(0, 0), (r, 0), (r * 1.02, .003), (r * .92, h * .5), (r * .80, h), (r * .84, h + .003), (r * .77, h + .003), (r * .77, h), (r * .89, h * .5), (r * .97, .005), (0, .005)], (x, -.24, z1), Z, 32, KCOP, s("ms", k), closed=False); t = np.linspace(-1.2, 1.2, 11); tube(b, np.stack([x + r * .84 + .026 * np.cos(t), 0 * t - .24, z1 + h * .52 + h * .34 * np.sin(t)], 1), .0030, KCOP, 7, s("mh", k))
    slate(b, (.0, -.4275, z1 - .070), .150, .078, s("sl"), "jug", 7, XZY, .011, .006)
    return res(b, [box_hull(-hx, hx, -.42, -.05, 0, z1), box_hull(-hx, hx, -.05, .32, 0, z2), *[disc_hull(.175, z2, z2 + .64, 10, (x, .125)) for x in (-.46, 0, .46)], *[disc_hull(.10, z1, z1 + .35, 8, (x, -.235)) for x in (-.56, -.30, -.04)]], pivot=FLOOR, view=dict(MV, eye=1.45, fill=.82, az=-114), close=dict(at=(-.24, -.10, .62), dist=1.30, az=-108, pitch=16), notes="Oil seller's bench at the start of the day: three tall jars in straw sleeves behind, three small ones in front, every mouth closed with wax or tied cloth, an upturned copper funnel and three copper measures ready. 1.44 x 0.74 m, steps at 0.20 and 0.46 m, 1.10 m high.")

# ---------------------------------------------------------------- 1870 rope ladder with fresh herbs
@lean(.6)
def herb_ladder(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); w = .46; Zs = (-.17, -.60, -1.03)
    loop(b, (0, 0, -.022), .019, .0042, Y, IRON, s("rg"), 24, 8)
    for sx in (-1, 1):
        P = [(sx * .008, 0, -.040), (sx * w * .55, 0, -.105), (sx * w, 0, Zs[0]), (sx * w, 0, Zs[1]), (sx * w, 0, Zs[2]), (sx * w, 0, Zs[2] - .075)]; tube(b, path(s("rp", sx), P, 0, 60), .0062, ROPE, 8, s("rt", sx)); tassel(b, (sx * w, 0, Zs[2] - .068), .055, s("ts", sx), ROPE, .010)
        for z in Zs: blob(b, (sx * w, 0, z - .024), (.0135, .0135, .0125), ROPE, s("kn", sx, z), 2, .10); wrap(b, (sx * w, 0, z + .022), Z, .0085, .0024, 4, .005, s("wk", sx, z))
    blob(b, (0, 0, -.047), (.014, .012, .012), ROPE, s("tk"), 2, .1)
    for j, z in enumerate(Zs): bar(b, (-w - .050, 0, z), (w + .050, 0, z), .0135, s("rn", j), WILLOW if j == 1 else OILED, 12, .002, .04)
    kinds = (("green", "purple", "broad", "green", "purple", "broad"), ("purple", "green", "purple", "broad", "green"), ("broad", "green", "purple", "green", "broad", "purple"))
    for j, (z, ks) in enumerate(zip(Zs, kinds)):
        n = len(ks)
        for i, kd in enumerate(ks): x = (i - (n - 1) / 2) * (.80 / n); loop(b, (x, 0, z - .004), .0195, .0022, X, ROPE, s("lp", j, i), 18, 6); bundle(b, (x, 0, z - .022), s("b", j, i), .30 + .03 * ((i + j) % 3), kd, 13, 5)
    slate(b, (0, -.032, Zs[2] - .012), .115, .070, s("sl"), "herb", 3, XZY, .010, .006)
    return res(b, [box_hull(-.52, .52, -.12, .12, -1.40, -.14)], pivot="at the hook or beam it hangs from; everything is below it", view=dict(MV, **hung(-.70, 60, .84, .10, az=-112)), close=dict(at=(-.12, -.10, -.42), dist=.86, az=-108, pitch=6), notes="Rope ladder with three rungs, full of freshly cut herbs: seventeen bundles in three kinds, green, purple and broad-leaved, each on its own loop so that it can be taken off. 1.02 m wide, 1.54 m long, hangs from one hook; behind a counter 2.5 m is enough, over a walkway hang it at 3.7 m. No price is written, the slate shows a sprig and three strokes.")
