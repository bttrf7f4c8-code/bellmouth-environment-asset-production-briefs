"""ORRA-2371 to 2380: market goods at the end of a shift, second half: fish, fruit strings, flour, bread, cheese, till, slates, covers and stalls."""
from mk_base import *

# ---------------------------------------------------------------- 2371 last smoked fish, cut up on a block
@lean(.7)
def fish_block(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx = .62; zb = .40
    planks(b, -hx, hx, .08, .42, zb, .028, 2, s("bn"), TIMBER, UW, None, .06, .006)              # bench with a hanging rail behind it
    for x in (-hx + .06, hx - .06): beam(b, (x, .11, 0), (x, .11, zb - .028), .050, .050, TIMBER, s("lf", x), up=X, **UW); beam(b, (x, .405, 0), (x, .405, 1.44), .050, .050, TIMBER, s("lb", x), up=X, **UW); beam(b, (x, .136, .13), (x, .380, .13), .030, .050, TIMBER, s("lr", x), **UW)
    beam(b, (-hx - .02, .405, 1.39), (hx + .02, .405, 1.39), .034, .060, TIMBER, s("rl"), **UW)
    for i in range(8): x = -.49 + .14 * i; tube(b, path(0, [(x, .390, 1.392), (x, .372, 1.392), (x, .356, 1.374), (x, .362, 1.352), (x, .374, 1.356)], 0, 12), .0030, IRON, 6, s("hk", i))
    for i, n in ((0, 4), (1, 3), (4, 2)): x = -.49 + .14 * i; fish_bundle(b, (x, .358, 1.338), s("fb", i), n, .33, (.05, .12), 1.)
    lathe(b, [(0, .0), (.165, .0), (.172, .006), (.172, .150), (.163, .158), (0, .158)], (-.14, -.24, .42), Z, 40, OILED, s("bl"), closed=False, along=True, rfn=lambda t, r: r * (1 + .022 * np.sin(3 * t + 1) + .012 * np.sin(7 * t)))
    for k in range(3): t = .5 + k * 2.094; e = A([math.cos(t), math.sin(t), 0]); c = A([-.14, -.24, 0]); bar(b, c + e * .205, c + e * .115 + Z * .425, .021, s("lg", k), OILED, 10, .002, .12)
    zt = .5795; split_fish(b, (-.425, -.215, zt), (1, .10, 0), .30, s("s1"), Z, .52); split_fish(b, (-.352, -.208, zt), (1, .10, 0), .30, s("s2"), Z, .20)
    knife(b, (-.20, -.315, zt), .25, .19, s("kn"))
    [slab(b, rect(-.13, .13, -.10, .10), (A([.36 + .004 * k, .245, zb + .0006 + .0012 * k]), rot("z", .06 * math.sin(3 * k))), .0010, (BUFF, PAPER)[k % 5 == 4], s("pp", k), .0002) for k in range(9)]; rnd(b, [(0, 0), (.036, 0), (.040, .010), (.040, .052), (.036, .062), (.012, .064), (0, .060)], (.13, .25, zb), ROPE, s("tw"), 24); tube(b, path(0, [(.168, .24, zb + .030), (.19, .20, zb + .004), (.24, .15, zb + .003), (.23, .10, zb + .003)], .004, 16), .0013, ROPE, 5, s("tl"))
    w = PBuf(); blob(w, (0, 0, .027), (.130, .047, .027), BUFF, s("pk"), 3, .06); b.merge(w.xform(rot("z", .2), A([-.22, .25, zb])))
    for x in (-.29, -.15): T_ = np.linspace(0, 2 * np.pi, 25)[:-1]; tube(b, A([(x + .010 * math.cos(t), .252 + (x + .22) * .2 + .050 * math.cos(t), zb + .0275 + .0295 * math.sin(t)) for t in T_]), .0014, ROPE, 5, s("pt", x), closed=True)
    stave_tub(b, (.34, -.22, 0), .125, .150, .20, 14, s("tb"), OILED, .014, (.14, .74)); q = PBuf(); [split_fish(q, (-.03 + .05 * k, .0, .0), (.1 * (k - .5), .2, 1), .16, s("ta", k), (0, -1, .1), .30) for k in range(2)]; b.merge(q.xform(t=A([.34, -.22, .03])))
    return res(b, [box_hull(-hx, hx, .08, .43, 0, zb + .02), box_hull(-hx - .02, hx + .02, .33, .43, 1.0, 1.42), disc_hull(.20, 0, .58, 10, (-.14, -.24)), disc_hull(.15, 0, .20, 10, (.34, -.22))], pivot=FLOOR, view=dict(MV, eye=1.45, fill=.84, az=-112), close=dict(at=(-.10, -.20, .58), dist=.90, az=-104, pitch=38), notes="The smoker's stall in the evening: three bundles are left on a rail with eight hooks. A fish has been cut on the round chopping block, one portion is wrapped and tied, paper and string lie ready, a small tub takes the tails. 1.28 x 0.90 m, 1.44 m high, block 0.58 m high.")

# ---------------------------------------------------------------- 2372 counter stand with shortened fruit strings
@many(.6)
def string_stand(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k)
    rnd(b, [(0, 0), (.150, 0), (.155, .006), (.150, .020), (.040, .030), (.024, .042), (.016, .060), (.0135, .30), (.0135, .610), (.020, .622), (.012, .634), (.020, .650), (0, .664)], (.02, .06, 0), OILED, s("st"), 32, along=True); bar(b, (-.26, .06, .575), (.30, .06, .575), .0105, s("ar"), OILED, 10, .001, .06)
    for i, (x, L, kd) in enumerate(((-.225, .42, "slice"), (-.135, .19, "plum"), (.13, .31, "apricot"), (.20, .10, "fig"), (.265, .38, "slice"))):
        p = A([x, .047, .562]); fruit_string(b, [p, p - Z * L * .5 + X * .003, p - Z * L], kd, s("fs", i), .0015, .035, .010); loop(b, p + A([0, .013, .013]), .0165, .0019, X, ROPE, s("lp", i), 18, 6)
        if i in (1, 2, 3): e = p - Z * L; tube(b, path(0, [e, e - Z * .02 + X * .004, e - Z * .040 - X * .003, e - Z * .055 + X * .006], 0, 8), .0014, ROPE, 5, s("ct", i))      # cut end
    q = PBuf(); beam(q, (-.17, 0, .006), (.17, 0, .006), .22, .010, OILED, s("tr"), up=Z, **OW); [beam(q, (-.17, y, .021), (.17, y, .021), .010, .040, OILED, s("tl", y), **OW) for y in (-.105, .105)]; [beam(q, (x, -.10, .021), (x, .10, .021), .010, .040, OILED, s("te", x), **OW) for x in (-.165, .165)]
    pile(q, s("p1"), in_rect(-.155, -.055, -.095, .095), (-.155, -.055, -.095, .095), 17, [("plum", .0165, 1)], .0125, .06, cone=0., nseg=8, stem=False); pile(q, s("p2"), in_rect(-.045, .050, -.095, .095), (-.045, .050, -.095, .095), 12, [("quince", .0170, 1)], .0125, .06, cone=0., nseg=8, stem=False); pile(q, s("p3"), in_rect(.065, .155, -.095, .095), (.065, .155, -.095, .095), 6, [("fig", .0195, 1)], .0125, .05, cone=0., nseg=8, stem=False)
    [beam(q, (x, -.10, .021), (x, .10, .021), .005, .036, OILED, s("td", x), **OW) for x in (-.050, .058)]; b.merge(q.xform(rot("z", .10), A([-.10, -.23, 0])))
    q = PBuf(); t_shears(q, s("sr"), .20); b.merge(q.xform(rot("z", .9), A([.16, -.32, .004])))
    for k in range(5): z = .0 + .011 * k; lathe(b, [(.0520, z), (.0045, z + .150), (0, z + .151)], (.335, -.12, 0), Z, 26, (BUFF, PAPER)[k % 2], s("cn", k), closed=False)
    return res(b, [disc_hull(.155, 0, .03, 12, (.02, .06)), box_hull(-.27, .31, .02, .09, .12, .66), box_hull(-.28, .08, -.36, -.10, 0, .05)], pivot=TB, view=dict(MV, **small(.30, 62, .84, az=-112, eye=.34)), close=dict(at=(-.06, -.08, .26), dist=.82, az=-106, pitch=14), notes="Turned stand on the counter with five fruit strings at the end of the day: customers bought by the length, three have been cut short and end in a bare cord. Loose plums, apricots and figs in a divided tray, shears, a stack of paper cones. 0.63 x 0.43 m, 0.66 m high.")

# ---------------------------------------------------------------- 2373 barrel tipped forward on a cradle, flour nearly gone
@lean(.8)
def flour_low(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); R, L, a = .245, .66, 1.02; M = rot("x", a); O = A([0, .30, .335]); rb = R * .90
    barrel(b, O, rb, L, s("ba"), 20, .11, head=(True, False), M=M); W_ = lambda p: O + M @ A(p, float)
    ri = lambda z: rb * (1 + .11 * (1 - (2 * z / L - 1) ** 2)) - .026; h = W_([0, -ri(L), L])[2] - .035; y_ = lambda z: (h - O[2] - z * math.cos(a)) / math.sin(a)
    zz = np.array([z for z in np.linspace(.024, L - .02, 200) if -ri(z) * .995 < y_(z) < ri(z) * .995]); zz = np.linspace(zz[0], zz[-1], 26); G = A([[W_([x, y_(z), z]) + Z * (.030 * math.exp(-((z - zz[0]) / .16) ** 2) + .007 * math.sin(13 * x + 2) * math.cos(17 * z) - .022 * math.exp(-((x + .04) ** 2 + (z - zz[14]) ** 2) / .006)) for x in np.linspace(-1, 1, 19) * math.sqrt(max(1e-6, ri(z) ** 2 - y_(z) ** 2)) * .992] for z in zz]); slab_grid(b, G.transpose(1, 0, 2)[::-1], .004, FLOUR, s("fl"), grime=.05)
    sc_ = PBuf(); scoop(sc_, (0, 0, 0), np.eye(3), s("sc"), OILED, .16, .042); p = W_([-.04, y_(zz[14]), zz[14]]); b.merge(sc_.xform(rot("z", -1.25) @ rot("y", .30), p + A([.055, -.150, .062])))
    for x in (-.20, .20): beam(b, (x, -.30, .035), (x, .46, .035), .060, .070, TIMBER, s("sl", x), **UW)
    for zc, w in ((.13, .52), (.50, .52)):
        c = W_([0, 0, zc]); rr = rb * (1 + .11 * (1 - (2 * zc / L - 1) ** 2)) + .004; bot = c - A([0, math.cos(a), math.sin(a)]) * rr; y0 = bot[1]; zt = bot[2]; beam(b, (-w / 2, y0, zt - .034), (w / 2, y0, zt - .034), .060, .064, TIMBER, s("cb", zc), **UW)
        for sx in (-1, 1): beam(b, (sx * .20, y0, .070), (sx * .20, y0, zt - .066), .050, .050, TIMBER, s("cp", zc, sx), up=X, **UW); beam(b, (sx * .245, y0, zt - .002), (sx * (.245 + .001), y0 + .001, zt + .075), .056, .050, TIMBER, s("cw", zc, sx), up=X, **UW)
    q = PBuf(); flid(q, R * .95, .020, 0, s("ld")); b.merge(q.xform(rot("z", .5), A([.50, .22, 0])))
    [paper_bag(b, (.42 + .14 * (i % 2), -.18 - .13 * (i // 2), 0), .125, .088, .20, s("pb", i), .15 * (-1) ** i, True, (PAPER, BUFF)[i % 2]) for i in range(3)]
    q = PBuf(); lathe(q, [(.118, 0), (.123, 0), (.126, .062), (.129, .064), (.126, .067), (.121, .064), (.118, .010)], (0, 0, 0), Z, 40, OILED, s("sv")); lathe(q, [(0, .009), (.118, .009), (.118, .0105), (0, .0105)], (0, 0, 0), Z, 30, GREYL, s("sm"), closed=False); b.merge(q.xform(t=A([-.44, -.16, 0]))); stain(b, (-.42, -.20, 0), .22, .15, s("d1"), FLOUR, .0014, 40); stain(b, (.02, -.40, 0), .26, .13, s("d2"), FLOUR, .0014, 44)
    pts = [W_([rr * math.cos(t), rr * math.sin(t), z]) for z, rr in ((0, rb), (L / 2, rb * 1.11), (L, rb)) for t in np.arange(10) * 2 * np.pi / 10]
    return res(b, [pts, box_hull(-.27, .27, -.30, .46, 0, .20)], pivot=FLOOR, view=dict(MV, eye=1.30, fill=.82, az=-112), close=dict(at=(0, -.10, .52), dist=1.0, az=-104, pitch=30), notes="The flour barrel is nearly empty and has been laid forward on a cradle so that the scoop still reaches the rest. The lid lies on the ground, a sieve and three filled bags stand by, flour dust on the paving. 1.37 x 1.00 m, 0.85 m high.")

# ---------------------------------------------------------------- 2374 bread tray with crumbs, two loaves and a cut one
def bread_slice(b, c, R, w, h, t, seed):
    """One slice: crumb inside, crust round it; R = (across, up, out)."""
    u = np.linspace(0, 2 * np.pi, 33)[:-1]; P = [(w / 2 * np.sign(math.cos(q)) * abs(math.cos(q)) ** .8, h / 2 * (math.sin(q) if math.sin(q) > 0 else .8 * np.sign(math.sin(q)) * abs(math.sin(q)) ** .6)) for q in u]; slab(b, P, (A(c, float) + R[:, 2] * t / 2, R), t, CRUMB, seed, .0012); q3 = A([A(c, float) + R[:, 0] * x * 1.012 + R[:, 1] * y * 1.012 for x, y in P]); N = nrm_rows(A([R[:, 0] * x / w ** 2 + R[:, 1] * y / h ** 2 for x, y in P])); return ribbon(b, q3, N, t * 1.02, .0022, CRUST, seed + 1, True)
@lean(.75)
def bread_rest(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); L, W, H = .74, .44, .095; fcrate(b, (0, 0, 0), L, W, H, s("cr"), 1, OILED); z = .0235
    G = A([[(x + .006 * math.sin(9 * y), y + .008 * math.sin(6 * x + 1), z + .0035 + .0030 * math.sin(11 * x + 7 * y)) for y in np.linspace(-.192, .192, 19)] for x in np.linspace(-.352, .352, 37)]); slab_grid(b, G, .0026, YELLOW, s("cl"), grime=.3); z += .008
    bread(b, (-.215, .060, z + .046), .205, .200, .094, s("l1"), .4, 3, 0., True); bread(b, (.02, .105, z + .029), .43, .075, .062, s("l2"), .06, 5)
    M_ = np.stack([Y, Z, X], 1); bread(b, (.225, -.065, z + .046), .17, .150, .096, s("l3"), .0, 2)                                                    # cut loaf with four slices
    for k in range(4): lean_ = .30 + .24 * k; Rk = np.stack([Y, unit([-math.sin(lean_), 0, math.cos(lean_)]), unit([math.cos(lean_), 0, math.sin(lean_)])], 1); bread_slice(b, (.128 - .036 * k, -.065 + .004 * k, z + .004 + .040 * math.cos(lean_) + .004), Rk, .138, .088, .0095, s("sl", k))
    [crumbs(b, (x, -.115, z + .001), .068, 38, s("c1", x), (.0012, .0050)) for x in (-.24, -.11, .02)]; crumbs(b, (-.02, .01, z + .001), .05, 30, s("c2"), (.0012, .0040)); knife(b, (-.13, -.158, z + .001), .05, .20, s("kn"))
    c = np.linspace(0, 2 * np.pi, 91)[:-1]; S_ = np.stack([.225 * np.cos(c), .165 * np.sin(c)], 1)                                                      # two empty baskets, one in the other
    for i in range(2): q = PBuf(); weave_form(q, S_, lambda t: .78 + .22 * t, .115, s("bk", i), 24, .0072); b.merge(q.xform(rot("z", .05 * i), A([.02 + .006 * i, .415, .044 * i])))
    slate(b, (.20, -W / 2 - .0125, .046), .13, .070, s("st"), "loaf", 1, XZY, .010, .006); [paper_bag(b, (-.36 + .10 * i, .36 + .015 * i, 0), .115, .080, .165, s("pb", i), .3 * i) for i in range(2)]
    return res(b, [box_hull(-L / 2, L / 2, -W / 2 - .01, W / 2, 0, .13), disc_hull(.225, 0, .17, 10, (.02, .415)), box_hull(-.42, -.20, .31, .43, 0, .17)], pivot=TB, view=dict(MV, **small(.10, 62, .84, az=-112, eye=.55)), close=dict(at=(.0, -.05, .07), dist=.80, az=-106, pitch=36), notes="Bread tray in the late afternoon: a round loaf, a long one and a cut loaf with four slices are left among the crumbs on a yellow striped cloth, with a bread knife. Two empty baskets and two bags put by for someone behind it. 0.80 x 0.81 m, 0.17 m high.")

# ---------------------------------------------------------------- 2375 cut cheeses, rinds and a damp cloth
def wet_cloth(u, v, R, H):
    """Square cloth laid over a round body: flat on top, falls down its side in soft folds, the corners lie on the table."""
    r = math.hypot(u, v) + 1e-9; a = math.atan2(v, u); f = r - R; c = .5 + .5 * math.cos(4 * a + math.pi); n = .55 * math.sin(7 * a + .6) + .45 * math.sin(11 * a + 2.)
    if f <= 0: return (u, v, H - .004 * (r / R) ** 6)
    k = min(1., f / H); q = R + .10 * min(f, H) + .010 * k * n; z = max(.0045, H - .004 - .97 * f); g = max(0., f - H); q += g * .92; return (q * math.cos(a), q * math.sin(a), z + (.0045 * (1 + n) * min(1, g / .02) if g > 0 else 0.))
@lean(.8)
def cheese_cuts(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); t = .024
    slab(b, rrect(.36, .20, .05, 6)[0], (A([0, 0, t]), X3), t, OILED, s("bd"), .004)
    cheese(b, (-.20, .035, t), .125, .078, 0, s("c1"), 3.6, 2.2); cheese(b, (.12, .070, t), .105, .070, 1, s("c2"), 4.9, 1.2); wedge(b, (.115, -.115, t), .115, .058, 2, s("w1"), .75, 2.6); wedge(b, (-.055, -.130, t), .10, .070, 0, s("w2"), .42, .4)
    p0 = A([-.24, -.135, t]); slab(b, rect(-.085, .085, -.055, .055), (p0 + Z * .0012, rot("z", .2)), .0010, PAPER, s("pp"), .0002)                                # rinds on paper
    for i in range(6): a0 = g.uniform(0, 6.28); r = .06 + .03 * g.random(); c = p0 + A([.05 * (i % 3 - 1), .028 * (i // 3 - .5) * 2, .0026]); e = A([math.cos(a0), math.sin(a0), 0]); n = np.cross(Z, e); u = np.linspace(-.45, .45, 9); ribbon(b, A([c + e * (r * math.sin(v)) + n * (r * (1 - math.cos(v)) - .004) + Z * .007 for v in u]), A([n * math.cos(v) - e * math.sin(v) for v in u]), .014, .0030, WAX, s("rd", i))
    c1, c2 = A([.265, -.140, t + .011]), A([.340, .080, t + .011]); [bar(b, c - X * .030, c + X * .030, .009, s("wh", k), OILED, 10, 0., .15) for k, c in enumerate((c1, c2))]; tube(b, path(0, [c1 + Y * .008, (c1 + c2) / 2 + A([-.030, -.02, -.008]), (c1 + c2) / 2 + A([.010, .035, -.008]), c2 - Y * .008], 0, 22), .0007, STEELW, 5, s("wr"))
    knife(b, (.03, -.170, t + .0005), 3.0, .13, s("kn"))
    q = PBuf(); H_ = .062; cheese(q, (0, 0, 0), .098, H_, 2, s("c3"), 0., .3); Rc = .107; F_ = lambda u, v: wet_cloth(u * .205, v * .190, Rc, H_ + .005); gsheet(q, F_, np.linspace(-1, 1, 53), np.linspace(-1, 1, 53), GREYL, s("dc"), .0026); b.merge(q.xform(t=A([.0, .345, 0])))                                 # whole one under a damp cloth
    cheese(b, (-.27, .335, 0), .080, .055, 1, s("c4"), 5.3, 4.2); slate(b, (.27, .300, .060), .12, .075, s("st"), "cheese", 2, M3(unit([0, -1, .28]), Z), .010, .007); beam(b, (.27, .345, .001), (.27, .315, .090), .020, .008, OILED, s("sp"), up=X, **OW)
    return res(b, [box_hull(-.36, .36, -.20, .20, 0, t), box_hull(-.33, .23, -.09, .18, t, t + .08), disc_hull(.115, 0, .07, 10, (0, .345))], pivot=TB, view=dict(MV, **small(.06, 64, .84, az=-112, eye=.50)), close=dict(at=(-.04, -.01, .06), dist=.66, az=-106, pitch=36), notes="Cheese board at the end of the market: a red waxed wheel with less than half left, a washed one down to a wedge, two pieces cut off, rinds on paper, a cutting wire and a knife. Behind the board a last piece, and a whole wheel under a damp cloth. 0.73 x 0.69 m, 0.11 m high.")

# ---------------------------------------------------------------- 2376 counting the day's money
@lean(.8)
def coin_count(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed)
    q = PBuf(); beam(q, (-.17, 0, .005), (.17, 0, .005), .24, .010, OILED, s("bd"), up=Z, **OW)                                                   # counting board with a rim on three sides and a spout
    for y in (-.115, .115): beam(q, (-.17, y, .021), (.10, y, .021), .010, .022, OILED, s("rm", y), **OW); beam(q, (.10, y, .021), (.166, y * .50, .021), .010, .022, OILED, s("rs", y), **OW)
    beam(q, (-.165, -.110, .021), (-.165, .110, .021), .010, .022, OILED, s("re"), **OW); [beam(q, (x, -.105, .0112), (x, .105, .0112), .0022, .0024, BRASS, s("ln", x), up=Z, **IK) for x in (-.085, -.005)]
    for i in range(3):
        for j in range(5):
            r = (.0150, .0135, .0120)[i]; n = ((10, 10, 10, 10, 6), (10, 10, 10, 3, 0), (10, 10, 7, 0, 0))[i][j]; c = A([-.146 + .078 * i + (.034 if j > 2 else 0), -.080 + .038 * (j % 3) + (.019 if j > 2 else 0), .0102]); [coin(q, c + A([g.normal() * .0005, g.normal() * .0005, .00222 * k]), r, (KCOP, BRASS, STEELW)[i], s("st", i, j, k)) for k in range(n)]
    P = []
    for i in range(400):
        if len(P) >= 17: break
        p = A([g.uniform(.030, .125), g.uniform(-.075, .075)]); r = (.0150, .0135, .0120)[len(P) % 3]
        if abs(p[1]) + r < .098 - max(0, p[0] - .09) * .9 and all(np.hypot(*(p - k[0])) > r + k[1] + .0006 for k in P): P.append((p, r))
    [coin(q, (p[0], p[1], .0102), r, (KCOP, BRASS, STEELW)[i % 3], s("lo", i)) for i, (p, r) in enumerate(P)]; b.merge(q.xform(rot("z", -.10), A([-.055, -.06, 0])))
    W, D, H, t = .30, .20, .085, .010; bx_ = PBuf()                                                                                              # emptied box with its lift-out tray beside it
    beam(bx_, (-W / 2, 0, t / 2), (W / 2, 0, t / 2), D, t, VARN, s("b0"), up=Z, **VW); [beam(bx_, (-W / 2, y, t + (H - t) / 2), (W / 2, y, t + (H - t) / 2), t, H - t, VARN, s("bl", y), **VW) for y in (-D / 2 + t / 2, D / 2 - t / 2)]; [beam(bx_, (x, -D / 2 + t, t + (H - t) / 2), (x, D / 2 - t, t + (H - t) / 2), t, H - t, VARN, s("be", x), **VW) for x in (-W / 2 + t / 2, W / 2 - t / 2)]
    slab(bx_, rect(-W / 2 + t, W / 2 - t, -D / 2 + t, D / 2 - t), (A([0, 0, t + .0012]), X3), .0012, SAGEL, s("ll"), .0002); [corner_iron(bx_, (sx * W / 2, sy * D / 2, 0), sx, sy, -1, .030, s("ci", sx, sy), BRASS, .0016) for sx in (-1, 1) for sy in (-1, 1)]
    ld = PBuf(); beam(ld, (-W / 2, D / 2, .009), (W / 2, D / 2, .009), D, .018, VARN, s("ld"), up=Z, **VW); [beam(ld, (x, .002, -.0007), (x, D - .002, -.0007), .016, .0016, BRASS, s("lf", x), up=Z, **IK) for x in (-.10, .10)]; bx_.merge(ld.xform(rot("x", 1.20), A([0, D / 2 + .001, H + .003]))); [rod(bx_, (x - .018, D / 2 + .003, H + .001), (x + .018, D / 2 + .003, H + .001), .0036, BRASS, s("hg", x), 10) for x in (-.10, .10)]
    blob(bx_, (-.07, .01, t + .030), (.042, .036, .030), LEATHER, s("pu"), 3, .10); wrap(bx_, (-.07, .01, t + .062), Z, .012, .0020, 3, .004, s("pw")); lathe(bx_, [(0, 0), (.012, 0), (.022, .022), (.020, .023), (.010, .005), (0, .005)], (-.07, .01, t + .060), Z, 16, LEATHER, s("pt"), closed=False); b.merge(bx_.xform(rot("z", .08), A([-.05, .235, 0])))
    q = PBuf(); beam(q, (-.10, 0, .004), (.10, 0, .004), .13, .008, OILED, s("t0"), up=Z, **VW); [beam(q, (-.10, y, .016), (.10, y, .016), .007, .020, OILED, s("t1", y), **VW) for y in (-.0615, .0615)]; [beam(q, (x, -.058, .016), (x, .058, .016), .007, .020, OILED, s("t2", x), **VW) for x in (-.0965, -.032, .032, .0965)]; b.merge(q.xform(rot("z", 1.35), A([.255, .19, 0])))
    q = PBuf(); beam(q, (-.105, 0, .0022), (.105, 0, .0022), .152, .0044, BROWNL, s("lc"), up=Z, **{**VW, "r": .001})                                                              # open account book with strokes only
    for e in (-1, 1): u = np.linspace(0, 1, 9); gsheet(q, lambda a, v, e=e: (e * (.001 + .099 * a), (v - .5) * .142, .0052 + .0085 * math.sin(math.pi * min(1, a * 1.15)) ** .8 * (1 - .3 * a)), u if e > 0 else u[::-1], np.linspace(0, 1, 4), PAPER, s("pg", e), .0008)
    for e, rows in ((-1, 6), (1, 3)):
        for k in range(rows):
            for j in range(2 + (3 * k + 5 + e) % 4): a = .30 + .14 * j; x = e * (.001 + .099 * (a if e > 0 else 1.10 - a)); a2 = abs(x) / .099; zz = .0052 + .0085 * math.sin(math.pi * min(1, a2 * 1.15)) ** .8 * (1 - .3 * a2) + .0008; beam(q, (x, .052 - .018 * k - .006, zz), (x, .052 - .018 * k + .005, zz), .0016, .0004, BLACKP, s("sk", e, k, j), up=Z, **{**IK, "r": .0001, "amp": 0.})
    b.merge(q.xform(rot("z", -.25), A([.225, -.075, 0]))); rod(b, (.10, -.225, .0042), (.265, -.195, .0042), .0036, TNEW, s("pn"), 10); lathe(b, [(0, 0), (.0036, 0), (.0008, .014), (0, .014)], (.10, -.225, .0042), unit([-.165, -.030, 0]), 10, SOOTB, s("pt2"), closed=False)
    (rnd(b, [(0, 0), (.044, 0), (.046, .004), (.040, .010), (.014, .014), (.012, .040), (.016, .044), (0, .046)], (-.29, .17, 0), BRASS, s("cs"), 28), rnd(b, [(0, .040), (.0095, .040), (.0100, .098), (.006, .101), (0, .100)], (-.29, .17, 0), WAX, s("ca"), 18), rod(b, (-.29, .17, .099), (-.29, .17, .107), .0009, CHAR, s("wk"), 6), lathe(b, [(0, 0), (.0042, .006), (.0048, .013), (.0020, .024), (0, .031)], (-.29, .17, .104), Z, 12, GLOW, s("fm"), closed=False))
    return res(b, [box_hull(-.24, .13, -.20, .07, 0, .04), box_hull(-.21, .11, .13, .36, 0, .09), bar_hull((-.055, .335, .09), (-.060, .405, .27), .31, .02), box_hull(.10, .34, -.17, .02, 0, .02)], pivot=TB, view=dict(MV, **small(.08, 66, .84, az=-112, eye=.48)), close=dict(at=(-.04, -.05, .02), dist=.50, az=-104, pitch=44), notes="Counting the day's money: the box stands empty except for one purse, its tray lies beside it. On a counting board with a spout 113 coins are stacked in tens, 17 more wait to be sorted. An open account book holds strokes only, no figures. Candle and pencil. The coins show a plain ring, no portrait and no writing. 0.68 x 0.65 m, 0.28 m high.")

# ---------------------------------------------------------------- 2377 slates wiped and put into a rack
@lean(.8)
def slate_rack(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, hy = .27, .115                                                                          # rack like one for plates, slates stand in it on edge
    for y in (-hy + .012, hy - .012): beam(b, (-hx, y, .020), (hx, y, .020), .024, .040, OILED, s("rl", y), **OW)
    for x in (-hx + .015, hx - .015): beam(b, (x, -hy + .024, .016), (x, hy - .024, .016), .028, .026, OILED, s("cr", x), **OW); [turned_leg(b, x, y, .038, .185, .010, s("tp", x, y), OILED) for y in (-hy + .012, hy - .012)]
    for y in (-hy + .012, hy - .012): beam(b, (-hx, y, .192), (hx, y, .192), .020, .018, OILED, s("rt", y), **OW)
    xs = [-.200 + .050 * i for i in range(9)]
    for i in range(10): x = -.225 + .050 * i; [rod(b, (x, y, .036), (x, y, .186), .0042, OILED, s("dw", i, y), 9) for y in (-hy + .012, hy - .012)]
    for i in (0, 1, 2, 4, 5): q = PBuf(); blank_slate(q, .18 + .008 * (i % 3), (.25, .30, .27, 0, .26, .28)[i], s("sl", i)); b.merge(q.xform(rot("y", .12) @ rot("z", -np.pi / 2), A([xs[i] + .010, 0, .0335])))
    q = PBuf(); blank_slate(q, .30, .24, s("w1")); mark(q, (-.050, -.0052, .125), "loaf", .11, s("wm")); tally(q, (.050, -.0052, .100), 2, s("wt"), .045); smear(q, (.085, .125), .075, .10, s("ws")); b.merge(q.xform(rot("z", .25) @ rot("x", -np.pi / 2), A([-.13, -.44, .0075])))       # one lies flat and is being wiped
    q = PBuf(); blank_slate(q, .30, .24, s("w2")); mark(q, (-.055, -.0052, .125), "pear", .12, s("vm")); tally(q, (.035, -.0052, .105), 4, s("vt"), .045); b.merge(q.xform(rot("z", -.55) @ rot("x", -.30), A([.20, -.215, .0010])))      # one leans on the rack, still to be done
    pillow_body(b, (.005, -.375, .016 + .014), .105, .080, .028, s("cl"), GREYL, power=3.2, puff=.006, wrinkle=.010); lathe(b, [(0, 0), (.085, 0), (.090, .004), (.108, .075), (.112, .077), (.109, .080), (.104, .077), (.086, .008), (0, .008)], (.33, -.42, 0), Z, 40, CREAMW, s("bw"), closed=False); water_disc(b, (.33, -.42, .052), .0975, s("wa"))
    tin = PBuf(); beam(tin, (-.055, 0, .003), (.055, 0, .003), .046, .006, OILED, s("cb"), up=Z, **OW); [beam(tin, (-.055, y, .014), (.055, y, .014), .005, .018, OILED, s("cs", y), **OW) for y in (-.0205, .0205)]; [beam(tin, (x, -.018, .014), (x, .018, .014), .005, .018, OILED, s("ce", x), **OW) for x in (-.0525, .0525)]; [rod(tin, (-.044 + .012 * k, -.010 + .010 * k, .0115), (.012 + .014 * k, -.010 + .010 * k, .0115), .0050, WHITE, s("ck", k), 10) for k in range(3)]; b.merge(tin.xform(rot("z", .35), A([-.37, -.20, 0])))
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .205), box_hull(-.32, .06, -.48, -.18, 0, .03), disc_hull(.112, 0, .08, 10, (.33, -.42))], pivot=TB, view=dict(MV, **small(.14, 66, .84, az=-112, eye=.60)), close=dict(at=(-.05, -.30, .08), dist=.72, az=-104, pitch=36), notes="Price slates at closing time: five are clean and stand in a rack for nine, one lies flat and is half wiped with a damp cloth, one still shows a pear and its strokes. Bowl of water, chalk box. Pictures and strokes only, no letters or figures.")
def blank_slate(b, w, h, seed, f=.018, t=.008):
    """Framed slate without writing: foot at the origin, faces +-Y."""
    slab(b, rect(-w / 2 + f * .6, w / 2 - f * .6, f * .6, h - f * .6), (A([0, -t / 2, 0]), XZY), t, SLATE, seed, .0008); [beam(b, (-w / 2, 0, z), (w / 2, 0, z), t + .006, f, OILED, key_seed(seed, z), up=Z, **{**OW, "r": .002}) for z in (f / 2, h - f / 2)]; return [beam(b, (x, 0, f), (x, 0, h - f), t + .0055, f, OILED, key_seed(seed, "v", x), up=X, **{**OW, "r": .002}) for x in (-w / 2 + f / 2, w / 2 - f / 2)]
def smear(b, c, w, h, seed):
    """Chalk dragged over a slate: thin broken streaks (faces -Y)."""
    g = np.random.default_rng(seed); return [slab(b, ccw([(c[0] + x - .5 * l, c[1] + z), (c[0] + x + .5 * l, c[1] + z + .010), (c[0] + x + .46 * l, c[1] + z + .010 + k), (c[0] + x - .47 * l, c[1] + z + k * .6)]), (A([0, -.00425, 0]), XZY), .0004, WHITE, int(seed + i), .0001) for i, (x, z, l, k) in enumerate((g.uniform(-.012, .012), v + g.uniform(-.002, .002), w * g.uniform(.55, 1.), g.uniform(.0010, .0032)) for v in np.linspace(-h / 2, h / 2, 13))]

# ---------------------------------------------------------------- 2378 rain cover rolled back
@lean(.7)
def rolled_cover(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx, hy, zt, h = .72, .36, .58, .13
    for x in (-hx + .16, hx - .16):                                                                                                             # tray on two A-shaped trestles
        for e in (-1, 1): beam(b, (x, e * .30, 0), (x, e * .075, zt - .055), .042, .046, TIMBER, s("tl", x, e), up=X, **UW)
        beam(b, (x, -.33, zt - .040), (x, .33, zt - .040), .050, .060, TIMBER, s("tt", x), **UW); beam(b, (x + .044, -.235, .20), (x + .044, .235, .20), .040, .050, TIMBER, s("tr", x), **UW) if x < 0 else beam(b, (x - .044, -.235, .20), (x - .044, .235, .20), .040, .050, TIMBER, s("tr", x), **UW)
    planks(b, -hx, hx, -hy, hy, zt + .012, .022, 5, s("fl"), TIMBER, UW, None, .06, .004)
    for y in (-hy + .011, hy - .011): beam(b, (-hx, y, zt + .012 + h / 2), (hx, y, zt + .012 + h / 2), .022, h, TIMBER, s("sd", y), **UW)
    for x in (-hx + .011, hx - .011): beam(b, (x, -hy + .022, zt + .012 + h / 2), (x, hy - .022, zt + .012 + h / 2), .022, h, TIMBER, s("se", x), **UW)
    z1 = zt + .012 + h; xr = .30                                                                                                                # sheet still covers the right third, the rest is wound on a pole
    G = A([[(x, y, z1 + .004 + .055 * (1 - (y / .40) ** 2) * (1 - .25 * math.cos(9 * x)) * sstep(hx + .02, hx - .10, x) + .004 * math.sin(20 * y + 9 * x)) if abs(y) < .385 else (x, np.sign(y) * (.372 + .008 * math.sin(17 * x + 2)), z1 - (abs(y) - .385) * 1.0) for y in np.r_[-.52, -.48, -.44, -.39, np.linspace(-.375, .375, 27), .39, .44, .48, .52]] for x in np.linspace(xr, hx + .03, 21)]); slab_grid(b, G, .0032, WAXED, s("sh"), grime=.3)
    lathe(b, [(0, 0), (.020, 0), (.040, .003), (.057, .001), (.059, .006), (.0585, 1.03), (.057, 1.039), (.040, 1.036), (.020, 1.040), (0, 1.040)], (xr - .012, -.520, z1 + .062), Y, 34, WAXED, s("rl"), closed=False, rfn=lambda t, r: r * (1 + .05 * np.exp(-((t - 4.4) / .5) ** 2) + .012 * np.sin(5 * t))); bar(b, (xr - .012, -.62, z1 + .062), (xr - .012, .62, z1 + .062), .015, s("rp"), OILED, 10, .001)
    for y in (-.30, .30): loop(b, (xr - .012, y, z1 + .062), .0625, .0034, Y, ROPE, s("rt", y), 30, 6)
    for e in (-1, 1): tube(b, path(0, [(xr - .012, e * .585, z1 + .046), (xr + .03, e * .575, z1 - .05), (xr + .05, e * .42, z1 - .18), (xr + .02, e * .372, z1 - .10)], 0, 18), .0034, ROPE, 6, s("tc", e)); knob_(b, (xr + .02, e * .360, z1 - .095), Y * e, s("kb", e), OILED, .9)
    z0 = zt + .014; hd = [(-.535, -.17, .100, 1), (-.33, .10, .096, 0), (-.09, -.14, .104, 0), (.13, .14, .098, 1)]
    for i, (x, y, r, _) in enumerate(hd): cabbage(b, s("cb", i), (x, y, z0 + .046), r, "pale")
    leaves(b, *(lambda P, a: (P, A([[math.cos(t), math.sin(t), .10] for t in a]), np.tile(Z, (len(P), 1))))(A([(-.57, .15, z0 + .003), (-.42, -.27, z0 + .003), (-.15, .20, z0 + .003), (-.02, .06, z0 + .003), (.10, -.24, z0 + .003), (-.27, -.18, z0 + .003)]), g.uniform(0, 6.28, 6)), .15, .11, CELL["shrub"], LEAF4, droop=.2)
    pile(b, s("ca"), in_rect(-.24, .05, .19, .33), (-.24, .05, .19, .33), 6, [("beet", .036, 1)], z0, z0 + .10, cone=0., nseg=11); stain(b, (-.25, -.05, z0 + .0002), .30, .16, s("so"), SOIL, .0012, 44)
    slate(b, (-.42, -hy - .0125, zt + .078), .15, .085, s("s1"), "squash", 2); fcrate(b, (-.26, .02, 0), .52, .36, .20, s("c1"), 2); fcrate(b, (-.245, .035, .1995), .52, .36, .20, s("c2"), 2, TIMBER, rot("z", .04)); cabbage(b, s("cc"), (-.37, .04, .325), .098, "pale")
    stave_tub(b, (.72, -.46, 0), .115, .135, .20, 14, s("tb"), OILED, .013, (.14, .74)); water_disc(b, (.72, -.46, .125), .112, s("wa")); stain(b, (.62, -.60, 0), .16, .09, s("pd"), WATER, .0014, 40)
    return res(b, [box_hull(-hx, hx, -hy, hy, zt - .07, z1), *[[(x + d, y, z) for d in (-.03, .06) for y, z in ((-.32, 0), (.32, 0), (-.33, zt - .02), (.33, zt - .02))] for x in (-hx + .16, hx - .16)], box_hull(xr - .08, hx + .03, -.40, .40, z1, z1 + .13), disc_hull(.135, 0, .20, 10, (.72, -.46))], pivot="centre of the tray at ground level", view=dict(MV, eye=1.35, fill=.84, az=-112), close=dict(at=(-.05, -.08, .72), dist=1.05, az=-104, pitch=34), notes="The shower is over and most is sold: the waxed cover has been wound back on its pole and still shields a third of the tray. Four cabbages, six beets, loose leaves and earth are left, a crate with one more head below, a tub has caught the drips.")

# ---------------------------------------------------------------- 2379 stall being closed
@lean(.6)
def closing_stall(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, hy, zt = 1.10, .55, .78; zb, zf = 2.18, 2.02; K = {**OW}
    for x in (-hx, hx):
        for y in (-hy, hy): beam(b, (x, y, 0), (x, y, zf if y < 0 else zb), .055, .055, OILED, s("po", x, y), up=X, **K); beam(b, (x, y, .03), (x, y, .13), .061, .061, IRON, s("sh", x, y), up=X, **IP)
        beam(b, (x, -hy - .16, zf + .016 - .16 * .145), (x, hy + .10, zb + .036), .040, .050, OILED, s("rf", x), up=Z, **K); beam(b, (x, -hy + .0275, zt - .055), (x, hy - .0275, zt - .055), .036, .060, OILED, s("ts", x), **K); beam(b, (x, -hy + .0275, .22), (x, hy - .0275, .22), .036, .050, OILED, s("lr", x), **K)
    for y, z in ((-hy, zf - .085), (hy, zb - .085)): beam(b, (-hx + .0275, y, z), (hx - .0275, y, z), .034, .055, OILED, s("rl", y), **K)
    beam(b, (-hx + .0275, hy, .24), (hx - .0275, hy, .24), .034, .050, OILED, s("bk"), **K); planks(b, -hx - .02, hx + .02, -hy + .030, hy - .030, zt, .025, 5, s("tp"), OILED, OW, None, .06, .005)
    ya, yb = -hy - .20, hy + .12; zr = lambda y: zf + .044 + (y + hy) * (zb - zf) / (2 * hy); E = roof_cloth(b, ((-hx - .12, yb, zr(yb) + .012), (hx + .12, yb, zr(yb) + .012)), ((-hx - .12, ya, zr(ya) + .012), (hx + .12, ya, zr(ya) + .012)), AWN, s("rc"), 71, 19, .020, 3, .004); valance(b, E, .17, AWN, s("va"), -Y, .24, .05, .010)
    drape(b, -hx + .06, hx - .06, zb - .10, .16, hy + .035, s("bc"), CANVAS, 9, .020, .0036, 1.05, 34)                                              # back wall is down
    q = PBuf(); drape(q, -hy + .05, hy - .05, zf - .06, .14, 0, s("sc"), CANVAS, 5, .018, .0036, 1.05, 34); b.merge(q.xform(rot("z", np.pi / 2), A([hx + .052, 0, 0])))   # right side is down and laced to the front post
    for k in range(7): z = .34 + .24 * k; loop(b, (hx + .012, -hy + .012, z), .050, .0042, unit([.12, .10, 1]), ROPE, s("lc", k), 26, 6)
    bar(b, (-hx + .05, -hy - .050, 1.60), (hx - .04, -hy - .050, 1.60), .016, s("fp"), OILED, 10, .002)                                          # front curtain half down, its pole hangs in two cords
    xs = np.linspace(-hx + .10, hx - .10, 61); G = A([[(x, -hy - .052 + .016 * math.sin(x * 14) * (k / 11) + .004 * math.sin(x * 37), z) for k, z in enumerate(np.linspace(zf - .105, 1.615, 12))] for x in xs]); sheet(b, G, CANVAS, s("fc"), .0036)
    lathe(b, [(.017, 0), (.034, .002), (.046, .006), (.047, .012), (.0465, 2 * hx - .212), (.046, 2 * hx - .206), (.034, 2 * hx - .202), (.017, 2 * hx - .200)], (-hx + .10, -hy - .050, 1.60), X, 30, CANVAS, s("fr"), closed=False, rfn=lambda t, r: r * (1 + .06 * np.exp(-((t - 2.2) / .5) ** 2)))
    for x in (-hx + .22, hx - .22): loop(b, (x, -hy - .050, 1.60), .0515, .0040, X, ROPE, s("fl", x), 30, 6); tube(b, path(s("fd", x), [(x, -hy - .100, 1.61), (x, -hy - .080, 1.80), (x, -hy - .030, zf - .065), (x, -hy + .030, zf - .058)], .003, 18), .0040, ROPE, 6, s("fd", x)); tube(b, path(s("ft", x), [(x, -hy - .098, 1.585), (x + .01, -hy - .105, 1.40), (x - .012, -hy - .100, 1.22), (x + .004, -hy - .102, 1.06)], .008, 24), .0040, ROPE, 6, s("ft", x)); tassel(b, (x + .004, -hy - .102, 1.065), .07, s("fz", x))
    for i in range(3): folded(b, (.52, .10, zt + .001 + .052 * i), .40, .30, .050, 4, s("fo", i), (YELLOW, STRIPE, FLAX)[i])                         # table cleared
    fcrate(b, (-.62, .08, zt), .56, .38, .22, s("k1"), 2); fcrate(b, (-.61, .09, zt + .2195), .56, .38, .22, s("k2"), 2, TIMBER, rot("z", -.03)); [loop(b, (-.05 + .004 * math.sin(2 * k), -.20, zt + .010 + .0185 * (k // 3)), .115 - .022 * (k % 3), .0098, Z, ROPE, s("co", k), 44, 7) for k in range(6)]
    fcrate(b, (-.55, .05, 0), .60, .40, .22, s("k3"), 2); bolt_roll(b, (.12, .16, .062), (1, 0, 0), .76, .055, STRIPE, s("br"))
    q = PBuf(); tag(q, (0, 0, 0), s("tg"), .10, .055, mat=PAPER); b.merge(q.xform(t=A([hx + .010, -hy - .070, 1.44])))
    return res(b, [*[bar_hull((x, y, 0), (x, y, zf), .06, .06) for x in (-hx, hx) for y in (-hy, hy)], box_hull(-hx - .02, hx + .02, -hy, hy, zt - .09, zt + .02), box_hull(-.92, -.32, -.13, .30, zt, zt + .45), box_hull(.32, .74, -.07, .27, zt, zt + .16), box_hull(-.86, -.24, -.16, .26, 0, .23), [(x, y, z) for x in (-hx - .12, hx + .12) for y, z in ((ya, zr(ya) - .02), (ya, zr(ya) + .05), (yb, zr(yb) - .04), (yb, zr(yb) + .03))]], pivot="centre of the stall at ground level; the open side is -Y (Unreal: +Y)", view=dict(MV, eye=1.60, fill=.86, az=-122), close=dict(at=(.25, -.55, 1.45), dist=1.75, az=-108, pitch=0), notes="Market stall while it is being closed: back and right side curtains are down, the right one is laced to the front post, the front curtain hangs half way in two cords and the left side is still open. Table cleared: folded cloths, two crates, a rope. The cloths are rigid meshes and have no collision of their own.")

# ---------------------------------------------------------------- 2380 cart canopy pushed together
def folded_canopy(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx, hy = CART; hyo = hy + .024; H = 1.42; cart_posts(b, (H,) * 4, seed, OILED, OW); xp = hx - .06
    for sy in (-1, 1): rod(b, (-hx - .06, sy * hyo, H + .012), (hx + .06, sy * hyo, H + .012), .0085, IRON, s("rr", sy), 12); [dome_boss(b, (sx * (hx + .058), sy * hyo, H + .012), X * sx, .016, s("rb", sx, sy), IRON) for sx in (-1, 1)]; [loop(b, (sx * xp, sy * hyo, H + .012), .0135, .0045, X, IRON, s("re", sx, sy), 20, 6) for sx in (-1, 1)]
    for sx in (-1, 1): beam(b, (sx * xp, -hyo + .017, H - .055), (sx * xp, hyo - .017, H - .055), .026, .042, OILED, s("rl", sx), **OW)
    n = 8; x0, x1 = -hx + .02, -hx + .46; px = np.linspace(x0, x1, n + 1); vs = np.linspace(-1, 1, 25)                                           # cloth in eight folds on nine cross bars that slide on two rods
    for i, x in enumerate(px): bar(b, (x, -hyo - .045, H + .030), (x, hyo + .045, H + .030), .0075, s("cb", i), OILED, 9, .0004); [loop(b, (x, sy * hyo, H + .0195), .0205, .0028, X, BRASS, s("rg", i, sy), 20, 6) for sy in (-1, 1)]
    nu = 12; G = []
    for i in range(n):
        for j in range(nu + (i == n - 1)): k = j / nu; w2 = math.sin(math.pi * k) ** 2; dp = .20 + .035 * math.sin(2.1 * i + 1) * w2; G.append([(px[i] + (px[i + 1] - px[i]) * (k + .10 * math.sin(2 * math.pi * k)), v * (hyo + .038), H + .042 - dp * (math.sin(math.pi * k) ** .75) * (1 - .10 * w2 * math.cos(5 * v + i)) - .014 * w2 * math.sin(3 * v + i)) for v in vs])
    slab_grid(b, A(G), .0032, YELLOW, s("cl"), grime=.25)
    for sy in (-1, 1): tube(b, path(s("pl", sy), [(x1 + .012, sy * (hyo + .036), H + .028), (x1 + .04, sy * (hyo + .040), H - .10), (x1 + .02, sy * (hyo + .036), H - .30), (x1 + .036, sy * (hyo + .040), H - .46)], .004, 20), .0038, ROPE, 6, s("pl", sy)); tassel(b, (x1 + .036, sy * (hyo + .040), H - .455), .07, s("pt", sy))
    for i in range(9): x = -.16 + .10 * i; y = -hyo; z = H + .0035; tube(b, path(0, [(x, y, z + .018), (x, y - .013, z + .010), (x, y - .013, z - .004), (x, y, z - .020), (x, y, z - .034), (x, y - .013, z - .048), (x, y - .022, z - .036)], 0, 18), .0024, IRON, 6, s("hk", i))        # nine hooks, two still carry goods
    p = A([-.06, -hyo - .013, H - .044]); plait(b, p, s("p1"), 5, .24); p = A([.54, -hyo - .013, H - .044]); peppers(b, p, s("p2"), 9)
    zs = .60; planks(b, -xp + .017, xp - .017, hyo - .24, hyo - .030, zs, .018, 2, s("sh"), OILED, OW, None, .06, .003)
    for sx in (-1, 1): x = sx * xp; beam(b, (x - sx * .024, hyo - .24, zs - .030), (x - sx * .024, hyo + .017, zs - .030), .014, .024, OILED, s("sb", sx), **OW); beam(b, (x - sx * .024, hyo - .225, zs - .040), (x - sx * .024, hyo - .006, zs - .27), .014, .024, OILED, s("sk", sx), up=X, **OW)
    crock(b, (-.50, hyo - .130, zs), .060, .125, s("ck"), GREENGLZ, FLAX); preserve(b, (-.33, hyo - .130, zs), .050, .125, "plum", s("pv"), FLAX); [folded(b, (.38, hyo - .135, zs + .001 + .034 * i), .30, .19, .032, 4, s("fo", i), (FLAX, CHECK)[i]) for i in range(2)]
    P = [(sx * xp, sy * hyo) for sx in (-1, 1) for sy in (-1, 1)]
    return res(b, [*[bar_hull((x, y, -.16), (x, y, H + .02), .045, .045) for x, y in P], box_hull(x0 - .02, x1 + .02, -hyo - .05, hyo + .05, H - .20, H + .05), box_hull(-hx + .08, hx - .08, hyo - .24, hyo, zs - .04, zs + .13)], pivot=CARTPIV, view=dict(MV, eye=1.1, fill=1.06, ground=False, refs=False, az=-112), close=dict(at=(-.40, -.30, 1.34), dist=1.20, az=-108, pitch=4), connections=cart_clamps(), notes="Canopy of a vendor's handcart pushed together at the end of the day: nine cross bars slide with brass rings on two iron rods, the yellow striped cloth hangs between them in eight folds. Nine hooks, on two of them the last plait and a few peppers; two jars and folded cloths on the shelf. Clamps to the side rails of the handcart ORRA-0401 like ORRA-0380.")
