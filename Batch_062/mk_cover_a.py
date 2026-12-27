"""ORRA-2861 to 2870: market goods covered against rain and salt wind, first half: crate, fish baskets, scale, fruit, roots, pots, cloth, sacks, jars, herbs."""
from mk_base import *

def mesh_net(b, fn, us, vs, r, mat, seed, fine=46):
    """Net of cords laid on the surface fn(u, v)."""
    uu, vv = np.linspace(us[0], us[-1], fine), np.linspace(vs[0], vs[-1], fine); [tube(b, A([fn(u, v) for v in vv]), r, mat, 4, key_seed(seed, "u", i)) for i, u in enumerate(us)]; [tube(b, A([fn(u, v) for u in uu]), r, mat, 4, key_seed(seed, "v", i)) for i, v in enumerate(vs)]; return b
def peg_line(b, p, d, seed, L=.45, sag=.02, r=.0045):
    """Guy rope from p down to a wooden peg in direction d (horizontal) at distance L."""
    p, d = A(p, float), unit(d); q = A([p[0] + d[0] * L, p[1] + d[1] * L, .030]); rope_line(b, p, q, sag, r, key_seed(seed, "r")); e = A([d[0], d[1], 0]); bar(b, q * A([1, 1, 0]) - e * .030 - Z * .09, q * A([1, 1, 0]) + e * .022 + Z * .070, .0135, key_seed(seed, "p"), OILED, 8, 0., .1); return loop(b, q, .019, r * .9, unit(e * .3 + Z), ROPE, key_seed(seed, "l"), 18, 6)
def lapped_lid(b, W, L, n, seed, mat, K, t=.012, lap=.016):
    """Lid of overlapping boards in the plane z = 0, from the hinge at y = 0 to y = -L; the upper board laps over the lower one."""
    w = L / n; [beam(b, (-W / 2, -w * (i + .5) - lap / 2 + .002, .012 + t / 2 + .003), (W / 2, -w * (i + .5) - lap / 2 + .002, .012 + t / 2 + .003), w + lap, t, mat, key_seed(seed, i), up=unit([0, t / w, 1]), **K) for i in range(n)]; return [beam(b, (x, -.010, .001), (x, -L + .012, .001), .034, .020, mat, key_seed(seed, "l", x), up=Z, **K) for x in (-W / 2 + .06, W / 2 - .06)]

# ---------------------------------------------------------------- 2861 wayside crate with a weather lid
@many(.7)
def lid_crate(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, zf, zb, z0, t = .84, .50, .21, .38, .16, .018; hx, hy = W / 2, D / 2
    for x in (-.28, .28): block(b, (.13, .46, .115), (x, 0, .0575), mat=LIME, seed=s("st", x), r=.014, step=.05, amp=.004, grime=.5, moss=.4); beam(b, (x, -.25, .137), (x, .25, .137), .060, .045, TIMBER, s("sk", x), **UW)
    for sx in (-1, 1): slab(b, ccw([(-hy, z0), (hy, z0), (hy, z0 + zb), (-hy, z0 + zf)]), (A([sx * hx + (0 if sx > 0 else t), 0, 0]), YZX), t, TIMBER, s("sd", sx), .003)
    for i, z in enumerate((.052, .157)): beam(b, (-hx + t, -hy + t / 2, z0 + z), (hx - t, -hy + t / 2, z0 + z), t, .103, TIMBER, s("fr", i), **UW)
    for i, z in enumerate((.063, .190, .317)): beam(b, (-hx + t, hy - t / 2, z0 + z), (hx - t, hy - t / 2, z0 + z), t, .125, TIMBER, s("bk", i), **UW)
    planks(b, -hx + t, hx - t, -hy + t, hy - t, z0 + .020, .018, 3, s("fl"), TIMBER, UW, None, .06, .004); beam(b, (.05, -hy + t, z0 + .110), (.05, hy - t, z0 + .110), .012, .180, TIMBER, s("dv"), up=Z, **UW)
    [straw_bed(b, x0, x1, -hy + t, hy - t, z0 + .020, .055, s("sb", x0), fn=lambda x, y: .10 * (y + hy) / D) for x0, x1 in ((-hx + t, .044), (.056, hx - t))]
    pile(b, s("p1"), in_rect(-hx + t + .004, .040, -hy + t + .004, hy - t - .004), (-hx + t, .044, -hy + t, hy - t), 44, [("apple", .037, 3), ("apple", .033, 1)], z0 + .085, z0 + .34, cone=.10, c=(-.19, .10), nseg=12, lie=.4); pile(b, s("p2"), in_rect(.060, hx - t - .004, -hy + t + .004, hy - t - .004), (.056, hx - t, -hy + t, hy - t), 34, [("pear", .034, 1)], z0 + .085, z0 + .34, cone=.10, c=(.22, .10), nseg=12, lie=.7)
    q = PBuf(); L = .60; lapped_lid(q, W + .10, L, 5, s("ld"), TIMBER, UW); [beam(q, (x, .004, .0335), (x, -.20, .0335), .030, .004, IRON, s("sh", x), up=Z, **IP) for x in (-.28, .28)]
    a = .42; hz = z0 + zb + .004; b.merge(q.xform(rot("x", -a), A([0, hy + .004, hz]))); [rod(b, (x - .024, hy + .012, hz + .012), (x + .024, hy + .012, hz + .012), .007, IRON, s("hg", x), 12) for x in (-.28, .28)]
    d = A([0, -math.cos(a), math.sin(a)]); p1 = A([.33, hy + .004, hz]) + d * .50 - A([0, math.sin(a), math.cos(a)]) * .012; bar(b, (.33, -hy + .030, z0 + zf - .06), tuple(p1), .0105, s("pr"), OILED, 9, .002)
    box = PBuf(); lobox(box, [(.085, .070, .12)], [(0, 0, .06)], np.eye(3), GREEN, s("tn"), 0., .4); beam(box, (0, 0, .1215), (0, 0, .1245), .096, .081, GREEN, s("tl"), up=Y, **IK); beam(box, (-.017, 0, .1250), (.017, 0, .1250), .0035, .0012, SOOTB, s("ts"), up=Z, **IK); [bolt(box, (0, -.035, z), -Y, .004, s("tb", z)) for z in (.03, .09)]; b.merge(box.xform(t=A([hx + .0435, -.10, z0 + .06])))
    slate(b, (-.20, -hy - .0125, z0 + .105), .17, .095, s("s1"), "apple", 3); slate(b, (.24, -hy - .0125, z0 + .105), .17, .095, s("s2"), "pear", 5); stain(b, (.05, hy + .22, 0), .34, .10, s("pd"), WATER, .0014, 48)
    ye = hy + .004 - math.cos(a) * L; ze = hz + math.sin(a) * L; return res(b, [[(x, y, z) for x in (-hx, hx) for y, z in ((-hy, .12), (hy, .12), (hy, z0 + zb), (-hy, z0 + zf))], [(x, y, z) for x in (-hx - .05, hx + .05) for y, z in ((hy + .02, hz), (hy + .02, hz + .05), (ye, ze - .02), (ye, ze + .05))], box_hull(-.36, .36, -.25, .25, 0, .16)], pivot=FLOOR, view=dict(MV, eye=1.30, fill=.82, az=-112), close=dict(at=(-.03, -.12, .42), dist=1.05, az=-104, pitch=26), notes="Wayside crate for a wet day, nobody has to stand beside it: apples and pears lie on straw under a hinged lid of lapped boards, which is propped open and sheds the rain to the back. A tin box with a slot takes the money, two slates show picture and price. It stands on two stones.")

# ---------------------------------------------------------------- 2862 fish baskets under wet sailcloth and net
def draped(R, H, u, v, out=0., k_=.05, amp=.030, n=7):
    """Point of a heavy cloth over a round stack: (u, v) = its plan position when laid flat."""
    r = math.hypot(u, v) + 1e-9; a = math.atan2(v, u); f = r - R
    if f <= 0: return (u, v, H + out + .016 * math.cos(1.57 * r / R) * (1 + .2 * math.sin(3 * a)))
    k = min(1., f / .45); w = .6 * math.sin(n * a + .7) + .4 * math.sin((n + 4) * a + 2.1); q = R + out + .010 * min(1, f / .03) + k_ * k + amp * k * w; return (q * math.cos(a), q * math.sin(a), H + out - .985 * f + .012 * math.exp(-f / .02) - .012)
def netted_baskets(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); R = .265; c = np.linspace(0, 2 * np.pi, 91)[:-1]; S_ = np.stack([R * np.cos(c), R * np.sin(c)], 1)
    [beam(b, (-.33, y, .030), (.33, y, .030), .070, .060, TIMBER, s("sk", y), **UW) for y in (-.15, .15)]
    for i in range(3): q = PBuf(); weave_form(q, S_, lambda t: .84 + .16 * t ** .8, .27, s("bk", i), 26, .0085); b.merge(q.xform(rot("z", 1.1 * i), A([.008 * (i - 1), -.006 * (i - 1), .060 + .245 * i])))
    H = .060 + .245 * 2 + .285; w = .600; F_ = lambda u, v: draped(R + .012, H, u, v); gsheet(b, F_, np.linspace(-w, w, 61), np.linspace(-w, w, 61), SAIL, s("sc"), .0040)
    N_ = lambda u, v: draped(R + .012, H, u, v, .0075); m = np.linspace(-.575, .575, 17); mesh_net(b, N_, m, m, .0021, ROPETAR, s("nt"), 44)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):                                                                          # a stone hangs at each corner of the net
        p = A(N_(sx * .575, sy * .575)); e = unit(A([p[0], p[1], 0])); q = A([p[0], p[1], 0]) + e * .10; r = .062 + .008 * (i % 3); boulder(b, q, (r * 1.15, r, r * .85), (BASALT, LIME, BALLAST, BASALT)[i], s("so", i), .08, 3); top = q + Z * (r * .85 * 1.52); tube(b, path(s("rp", i), [p, p * .6 + top * .4 - Z * .03, top + Z * .012], .003, 12), .0040, ROPE, 6, s("rp", i)); T_ = np.linspace(0, 2 * np.pi, 25)[:-1]; n = unit(A([-e[1], e[0], 0])); tube(b, A([q + Z * r * .72 + (e * math.cos(t) * r * 1.19 + Z * math.sin(t) * r * .80) for t in T_ if math.sin(t) > -.86]), .0036, ROPE, 6, s("rs", i))
    weed(b, .05, .02, H + .020, .20, 1.1, s("w1"), 5, .05); stain(b, (.12, -.42, 0), .20, .10, s("p1"), WATER, .0014, 40); stain(b, (-.34, .30, 0), .14, .10, s("p2"), WATER, .0014, 40)
    return res(b, [disc_hull(R + .03, 0, H + .02, 14)], pivot=FLOOR, view=dict(MV, eye=1.35, fill=.82, az=-112), close=dict(at=(-.06, -.24, .48), dist=1.05, az=-104, pitch=8), notes="Three round fish baskets kept cool and dry in bad weather: a tanned sailcloth lies over the stack, a net over it is weighed down by a stone at each corner. The lowest basket shows below the hem. The cloth is a rigid mesh.")

# ---------------------------------------------------------------- 2863 balance in a glazed weather house
def scale_house(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); K = {**VW, "r": .003}; hx, hy, z0, z1, p = .33, .19, .055, .545, .030
    [rnd(b, [(0, 0), (.020, 0), (.026, .010), (.024, .020), (.014, .026), (0, .026)], (x, y, 0), VARN, s("ft", x, y), 20) for x in (-hx + .04, hx - .04) for y in (-hy + .04, hy - .04)]
    beam(b, (-hx - .020, 0, .040), (hx + .020, 0, .040), 2 * hy + .040, .030, VARN, s("bs"), up=Z, **K); [beam(b, (x, y, z0), (x, y, z1), p, p, VARN, s("po", x, y), up=X, **K) for x in (-hx + p / 2, hx - p / 2) for y in (-hy + p / 2, hy - p / 2)]
    for y in (-hy + p / 2, hy - p / 2): beam(b, (-hx + p, y, z1 - .014), (hx - p, y, z1 - .014), p - .004, .028, VARN, s("ry", y), **K)
    for x in (-hx + p / 2, hx - p / 2): [beam(b, (x, -hy + p, z), (x, hy - p, z), p - .004, .026, VARN, s("rx", x, z), **K) for z in (z0 + .013, z1 - .015)]; prism(b, rect(-hy + p - .004, hy - p + .004, z0 + .022, z1 - .024), (A([x + .0015, 0, 0]), YZX), .003, PANE, s("gx", x))
    [beam(b, (-hx + p + .1005 * (i + .5) - .002, hy - .012, z0), (-hx + p + .1005 * (i + .5) - .002, hy - .012, z1 - .026), .104, .012, PINE, s("bb", i), up=Y, **{**PK, "r": .002}) for i in range(6)]
    beam(b, (-hx + p, -hy + p / 2, z0 + .012), (hx - p, -hy + p / 2, z0 + .012), p - .006, .024, VARN, s("rf"), **K)                             # two glazed doors, the right one ajar
    for sx, a in ((-1, 0.), (1, 1.15)):
        q = PBuf(); w, h = hx - p - .001, z1 - z0 - .056; f = .024; [beam(q, (0, 0, z), (-sx * w, 0, z), .018, f, VARN, s("dh", sx, z), up=Z, **K) for z in (f / 2, h - f / 2)]; [beam(q, (-sx * x, 0, f), (-sx * x, 0, h - f), .0175, f, VARN, s("dv", sx, x), up=X, **K) for x in (f / 2, w - f / 2)]
        x0, x1 = sorted((-sx * (f - .004), -sx * (w - f + .004))); prism(q, rect(x0, x1, f - .004, h - f + .004), (A([0, -.0015, 0]), XZY), .003, PANE, s("dg", sx)); knob_(q, (-sx * (w - f / 2), -.009, h * .48), -Y, s("dk", sx), BRASS, .55) if sx > 0 else None; [rod(q, (0, -.010, z - .022), (0, -.010, z + .022), .0042, BRASS, s("hg", sx, z), 10) for z in (.07, h - .07)]; b.merge(q.xform(rot("z", sx * a), A([sx * (hx - p), -hy + .011, z0 + .026])))
    zr = z1; frustum(b, zr, hx + .060, hy + .060, zr + .165, .050, .028, .0025, COPPER, s("rf2"), nu=10); beam(b, (-hx - .035, 0, zr + .003), (hx + .035, 0, zr + .003), 2 * hy + .07, .014, VARN, s("cl"), up=Z, **K); beam(b, (-.052, 0, zr + .167), (.052, 0, zr + .167), .060, .008, COPPER, s("rt"), up=Z, **IP); rnd(b, [(0, 0), (.020, 0), (.012, .012), (.010, .024), (.022, .040), (.022, .054), (.008, .068), (0, .070)], (0, 0, zr + .170), COPPER, s("fi"), 24)
    zc = .435; rnd(b, [(0, 0), (.070, 0), (.074, .005), (.060, .016), (.020, .024), (.010, .040), (.0085, .20), (.012, .21), (.0085, .22), (.0075, zc - z0), (.012, zc - z0 + .006), (.006, zc - z0 + .022), (0, zc - z0 + .026)], (0, .020, z0), BRASS, s("co"), 28)                                       # small balance with hanging pans
    th = .055; e = A([math.cos(th), 0, -math.sin(th)]); c0 = A([0, .006, zc]); sweep(b, A([c0 + e * x for x in np.linspace(-.175, .175, 15)]), Y, np.cross(e, Y), .005, [.007 + .011 * (1 - abs(x)) for x in np.linspace(-1, 1, 15)], BRASS, s("be"), 8); rod(b, tuple(c0 - Y * .008), tuple(c0 + Y * .010), .0045, BRASS, s("pv"), 10); rod(b, tuple(c0 - A([0, .004, 0])), tuple(c0 + A([-math.sin(th), -.0666, -math.cos(th)]) * .06), .0014, IRON, s("nd"), 6)
    for k in (-1, 1):
        h = c0 + e * k * .172 - Z * .006; zp = h[2] - .215; loop(b, h - Z * .004, .008, .0016, Y, BRASS, s("lk", k), 16, 6); lathe(b, [(0, .0), (.040, .002), (.066, .012), (.076, .022), (.079, .0225), (.077, .0255), (.066, .0155), (.040, .0050), (0, .003)], (h[0], h[1], zp), Z, 40, BRASS, s("pn", k), closed=False)
        for j in range(3): t = 1.57 + j * 2.094; chain(b, [h - Z * .011, A([h[0] + .076 * math.cos(t), h[1] + .076 * math.sin(t), zp + .024])], .0016, s("ch", k, j))
        if k > 0: weight(b, (h[0], h[1], zp + .003), .0185, s("w0")); weight(b, (h[0] - .036, h[1] + .016, zp + .004), .010, s("w1"))
        else: pile(b, s("nu"), in_oval(.05, .05, h[0], h[1]), (h[0] - .06, h[0] + .06, h[1] - .06, h[1] + .06), 14, [("plum", .013, 1)], zp + .010, zp + .07, cone=.4, c=(h[0], h[1]), nseg=8, stem=False)
    [weight(b, (-.07 + .040 * i, -.120, z0), (.0165, .0135, .011, .009)[i], s("w", i)) for i in range(4)]
    return res(b, [box_hull(-hx - .02, hx + .02, -hy - .02, hy + .02, 0, zr), [(x, y, zr) for x in (-hx - .06, hx + .06) for y in (-hy - .06, hy + .06)] + [(x, y, zr + .17) for x in (-.05, .05) for y in (-.03, .03)]], pivot=TB, view=dict(MV, **small(.36, 62, .84, az=-112, eye=.62)), close=dict(at=(-.02, -.08, .32), dist=.82, az=-106, pitch=8), notes="Balance of a stall that trades in all weathers: it stands in a small varnished house with glass on three sides, a hipped copper roof and two glazed doors, the right one ajar, so that neither rain nor wind reaches the pans. Dried plums on one side, two brass weights on the other, four more in front. The beam does not move.")

# ---------------------------------------------------------------- 2864 fruit basket with a waxed hood
@many(.7)
def hood_basket(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); a, c, H = .285, .36, .185; t = np.linspace(0, 2 * np.pi, 97)[:-1]; S_ = np.stack([a * np.cos(t), c * np.sin(t)], 1); weave_form(b, S_, lambda k: .84 + .16 * k ** .8, H, s("bk"), 26, .0085)
    hz = lambda v: (max(0., 1 - max(0., (v - .30) / .70) ** 2)) ** .5; yv = lambda v: -.03 + .375 * v; nw = lambda v: math.sqrt(max(.02, 1 - (yv(v) / (c + .006)) ** 2)); P_ = lambda v, th, o=0.: A([(a * nw(v) + .006 + o) * math.cos(th), yv(v), H - .012 + (.275 * hz(v) + o) * math.sin(th)])
    vs = np.r_[np.linspace(0, .9, 19), .95, .985, .9995]; T_ = np.linspace(-.02, np.pi + .02, 41); G = A([[P_(v, th, .010 + .0035 * math.sin(14 * v) * math.sin(th) + .003 * math.sin(9 * th + 4 * v)) for th in T_] for v in vs]); slab_grid(b, G[:, ::-1], .0032, WAXED, s("hd"), grime=.35)
    [tube(b, A([P_(v, th) for th in np.linspace(0, np.pi, 25)]), .0075, WILLOW, 8, s("hp", v)) for v in (.02, .34, .66)]; tube(b, A([P_(0, th, .012) for th in np.linspace(0, np.pi, 33)]), .0052, ROPE, 7, s("he")); [[wrap(b, P_(v, th) - Z * .004, Z, .0115, .0026, 4, .0052, s("tw", v, th)) for th in (0., np.pi)] for v in (.02, .34)]
    straw_bed(b, -.15, .15, -.20, .20, .024, .050, s("sb")); f = in_oval(a * .93, c * .93)
    pile(b, s("p1"), lambda x, y, r: f(x, y, r) and x < .015 - r, (-a, .02, -c, c), 60, [("quince", .038, 2), ("quince", .033, 1)], .078, .30, cone=.04, c=(-.10, 0), nseg=12, lie=.4); pile(b, s("p2"), lambda x, y, r: f(x, y, r) and x > .015 + r, (.01, a, -c, c), 120, [("plum", .0245, 1)], .078, .29, cone=.04, c=(.12, 0), nseg=9, stem=False)
    q = PBuf(); slate(q, (0, -.006, .070), .12, .075, s("st"), "pear", 4, frame=.012, t=.007); b.merge(q.xform(rot("x", -.16), A([-.02, -c - .045, .0])))
    for sx in (-1, 1): T3 = np.linspace(-.9, .9, 15); tube(b, A([(sx * (a + .014 + .050 * math.cos(t_)), .02 + .085 * math.sin(t_) / .8, H * .62 - .014 * math.cos(t_)) for t_ in T3 * 1.5]), .0088, ROPE, 8, s("hn", sx))
    stain(b, (.10, .43, 0), .24, .06, s("wd"), WATER, .0014, 40)
    return res(b, [[(x * k, y * k, z) for t_ in np.arange(12) * np.pi / 6 for x, y in ((a * math.cos(t_), c * math.sin(t_)),) for k, z in ((.86, 0), (1.02, H))], [(x, y, z) for x in (-a, a) for y, z in ((-.04, H), (.30, H))] + [(x, y, H + .285) for x in (-.12, .12) for y in (-.04, .16)]], pivot=TB, view=dict(MV, **small(.20, 64, .84, az=-112, eye=.62)), close=dict(at=(-.02, -.16, .20), dist=.82, az=-104, pitch=24), notes="Fruit basket with a hood like a cradle: three willow hoops carry a waxed cloth, so quinces and plums stay dry while the front stays open for the buyers. Rope handles at both sides, a small slate with picture and price leans in front.")

# ---------------------------------------------------------------- 2865 root vegetables bedded in straw
@many(.7)
def straw_nest(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); a, c, H, z0 = .40, .30, .30, .070
    [beam(b, (-.46, y, .018), (.46, y, .018), .070, .036, TIMBER, s("db", y), **UW) for y in (-.24, 0, .24)]; [beam(b, (x, -.33, .053), (x, .33, .053), .082, .032, TIMBER, s("dc", x), **UW) for x in np.linspace(-.40, .40, 8)]
    q = PBuf(); weave_box(q, a, c, H, s("bk"), 5., .90, .0085, 32); b.merge(q.xform(t=(0, 0, z0))); inn = lambda x, y, k=1.: (abs(x) / (a * .955 * k)) ** 5 + (abs(y) / (c * .945 * k)) ** 5
    straw_bed(b, -.355, .355, -.262, .262, z0 + .03, .20, s("sb"), fn=lambda x, y: .075 * np.clip((np.maximum(np.abs(x) / .36, np.abs(y) / .265) - .62) / .30, 0, 1)); fr = in_rect(-.285, .285, -.195, .195)
    pile(b, s("p1"), lambda x, y, r: fr(x, y, r) and x < -.02 - r, (-.30, -.02, -.2, .2), 26, [("potato", .036, 2), ("potato", .030, 1)], z0 + .205, z0 + .42, cone=.16, c=(-.14, .02), nseg=12); pile(b, s("p2"), lambda x, y, r: fr(x, y, r) and x > .0 + r and y > .02, (.0, .30, .0, .2), 9, [("beet", .040, 1)], z0 + .205, z0 + .40, cone=.1, c=(.15, .10), nseg=12)
    for i in range(3): root_bunch(b, (.255 - .012 * i, -.150 + .062 * i, z0 + .262 + .006 * i), (-1, .05 * (i - 1), -.05), "carrot", 5, s("cr", i), .0150, .15)
    P = []                                                                                                                                       # straw hangs over the rim
    for i in range(170):
        t = g.uniform(0, 2 * np.pi); e = superell(a, c, 5., 72)[int(t / 2 / np.pi * 72) % 72]; n = unit(A([e[0], e[1] * 1.3, 0])); w = A([-n[1], n[0], 0]) * g.uniform(-.09, .09); L = g.uniform(.06, .17); p0 = A([e[0], e[1], 0]) - n * g.uniform(.05, .10); tube(b, path(0, [p0 + Z * (z0 + H - .035 + g.uniform(0, .03)), A([e[0], e[1], z0 + H + .014 + g.uniform(0, .012)]) + w * .5, A([e[0], e[1], z0 + H + .012 - L * .3]) + n * g.uniform(.018, .034) + w, A([e[0], e[1], z0 + H - L]) + n * g.uniform(.022, .050) + w * 1.3], 0, 8), .0017, STRAW, 4, s("sw", i), caps=False)
    ys = np.r_[np.linspace(.372, .345, 8), .335, .31, np.linspace(.28, .02, 11)]; zs = np.r_[np.linspace(z0 + .04, z0 + H - .02, 8), z0 + H + .012, z0 + H + .030, z0 + H + .038 + .072 * np.sin(np.linspace(.3, 2.6, 11))]                                      # wet sack over the back half
    G = A([[(x * (1 + .03 * math.sin(3 * k)), y - .020 * math.sin(x * 7 + 1) * (j / 20), z + .012 * math.sin(x * 11 + j * .5) * (.35 + j / 24) - .035 * sstep(.33, .42, abs(x)) * (j > 9) + .008) for j, (y, z) in enumerate(zip(ys, zs))] for k, x in enumerate(np.linspace(-.40, .40, 33))]); slab_grid(b, G[::-1], .0045, JUTE, s("sk"), grime=.5); [boulder(b, (x, .315, z0 + H + .035), (.052, .040, .032), BALLAST, s("bw", x), .08, 3) for x in (-.27, .25)]
    slate(b, (.20, -c - .024, z0 + .16), .15, .085, s("st"), "carrot", 3); stain(b, (-.34, -.42, 0), .16, .07, s("pd"), WATER, .0014, 40)
    return res(b, [box_hull(-.46, .46, -.33, .33, 0, z0), box_hull(-a, a, -c, c, z0, z0 + H + .05)], pivot=FLOOR, view=dict(MV, eye=1.25, fill=.82, az=-112), close=dict(at=(-.04, -.14, .42), dist=.90, az=-104, pitch=34), notes="Hamper of roots on a cold wet morning: potatoes, beets and three bunches of carrots lie in a thick nest of straw that hangs over the rim, a wet sack with two stones covers the back half. The duckboard keeps the hamper out of the puddles.")

# ---------------------------------------------------------------- 2866 pots left out in the rain
@many(.8)
def drain_rack(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); K = {**UW}; hx = .62
    for x in (-hx, hx):                                                                                                                         # sloping rack like the ones for drying bottles
        beam(b, (x, -.30, 0), (x, .10, 1.06), .050, .050, TIMBER, s("a", x), up=X, **K); beam(b, (x, .42, 0), (x, .125, .92), .044, .044, TIMBER, s("c", x), up=X, **K); beam(b, (x, -.215, .24), (x, .335, .24), .036, .050, TIMBER, s("d", x), **K)
    d_ = unit([0, .40, 1.06]); n_ = unit([0, -1.06, .40]); y_ = lambda z: -.30 + .40 * z / 1.06
    for j, z in enumerate((.34, .66, .98)): beam(b, (-hx - .06, y_(z), z), (hx + .06, y_(z), z), .040, .070, TIMBER, s("r", j), up=tuple(d_), **K)
    R_ = lambda d: M3(-d, X)
    rows = ((.34, ((-.46, "crock", 1.25, TERRA), (-.16, "crock", 1.15, GREENGLZ), (.14, "crock", 1.25, SLATEB), (.45, "crock", 1.2, TERRA))), (.66, ((-.48, "jug", 1.15, CREAM), (-.24, "jug", 1.05, TERRA), (0., "jug", 1.15, GREENGLZ), (.24, "jug", 1.05, SLATEB), (.48, None, 1, None))), (.98, ((-.50, "cup", 1.2, TERRA), (-.34, "cup", 1.2, CREAM), (-.18, "cup", 1.2, GREENGLZ), (-.02, None, 1, None), (.14, "cup", 1.2, SLATEB), (.30, "cup", 1.2, TERRA), (.46, "cup", 1.2, CREAM))))
    Hk = dict(jug=.197, crock=.152, cup=.08); dp = unit([0, -.62, .78])
    for j, (z, row) in enumerate(rows):
        for i, (x, kd, k, m) in enumerate(row):
            p0 = A([x, y_(z) - .012, z + .010]); L = .15 if kd is None else Hk[kd] * k + .006; rod(b, tuple(p0), tuple(p0 + dp * L), .0105 if j < 2 else .0080, OILED, s("pg", j, i), 10)
            if kd: pot(b, kd, tuple(p0 + dp * (L + .004)), k, s("pt", j, i), m, 32, R_(dp))
    planks(b, -.56, .56, -.72, -.44, .115, .028, 2, s("lo"), TIMBER, UW, None, .06, .004); [block(b, (.10, .24, .087), (x, -.58, .0435), mat=LIME, seed=s("bl", x), r=.012, step=.05, amp=.004, grime=.5, moss=.5) for x in (-.42, .42)]
    for i, (x, R, H, m) in enumerate(((-.42, .115, .085, TERRA), (-.14, .100, .075, GREENGLZ), (.12, .125, .090, SLATEB), (.41, .105, .080, CREAM))):                    # bowls the right way up have filled with rain
        lathe(b, [(0, 0), (R * .46, 0), (R * .50, .006), (R * .80, H * .45), (R, H * .96), (R * .985, H), (R * .95, H * .97), (R * .76, H * .50), (R * .44, .012), (0, .010)], (x, -.58, .1155), Z, 40, m, s("bw", i), closed=False, wet=.6); water_disc(b, (x, -.58, .1155 + H * .80), R * .895, s("bwa", i), 32)
    [stain(b, (x, y, 0), rx, ry, s("pu", x), WATER, .0014, 44) for x, y, rx, ry in ((-.20, -.92, .30, .11), (.38, -.30, .16, .09))]; slate(b, (.48, y_(.98) - .044, .885), .13, .080, s("sl"), "jug", 5, np.stack([X, d_, n_], 1))
    return res(b, [[(x, y, z) for x in (-hx - .06, hx + .06) for y, z in ((-.33, 0), (.45, 0), (.12, 1.07), (.02, 1.07), (-.36, .52))], box_hull(-.56, .56, -.72, -.44, 0, .20)], pivot=FLOOR, view=dict(MV, eye=1.40, fill=.82, az=-112), close=dict(at=(-.12, -.24, .62), dist=1.20, az=-104, pitch=12), notes="The potter does not mind the rain: jugs, crocks and cups hang upside down on the pegs of a sloping rack and drain, two pegs are free. Four bowls stand the right way up on a low plank and have filled with rainwater. Water in the bowls and on the ground uses the project's still-water material.")

# ---------------------------------------------------------------- 2867 cloth rolls in a ridge tent
def cloth_tent(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, zr = .62, .82; yb, zb = .50, .06
    [beam(b, (x, -.33, .045), (x, .33, .045), .060, .090, TIMBER, s("sk", x), **UW) for x in (-.40, .40)]; planks(b, -.52, .52, -.34, .34, .115, .025, 5, s("pl"), TIMBER, UW, None, .06, .006)
    r = .062
    for j, (n, z) in enumerate(((4, .115 + r), (3, .115 + r + .1085), (2, .115 + r + .217))):
        for i in range(n): m = (OCHL, STRIPE, SAGEL, CLAYL, SLATEL, FLAX, YELLOW, CHECK, SPRIG)[(4 * j + i + (j > 1)) % 9]; y = (i - (n - 1) / 2) * .1265; k = .012 * math.sin(3 * i + 5 * j); bolt_roll(b, (-.42 + k, y, z), (1, 0, 0), .84, r, m, s("br", j, i), .025)
    for x in (-hx + .05, hx - .05):                                                                                                            # crossed poles at both ends carry the ridge pole
        for e in (-1, 1): bar(b, (x + e * .013, -e * .40, 0), (x + e * .013, e * .062, zr + .075), .0135, s("po", x, e), OILED, 9, .002)
        lash(b, (x - .030, 0, zr - .024), (x + .030, 0, zr - .024), .016, .017, .0030, s("la", x), ROPE, Y)
    bar(b, (-hx - .04, 0, zr), (hx + .04, 0, zr), .0135, s("rp"), OILED, 9, .002)
    xs = np.linspace(-hx, hx, 41); Pb = [(.004, zr + .017), (.030, zr - .004)] + [(yb * t + .030 * (1 - t), zb * t + (zr - .004) * (1 - t)) for t in np.linspace(.07, 1, 15)]
    G = A([[(x, y, z + .017 - .030 * math.sin(math.pi * min(1, j / 16)) * (1 - (x / hx) ** 2) + .005 * math.sin(x * 21 + 1.3 * j) * (j / 16)) for j, (y, z) in enumerate(Pb)] for x in xs]); slab_grid(b, G, .0032, WAXED, s("cb"), grime=.35)                                    # back slope reaches the ground pegs
    tf = .34; Pf = [(-.004, zr + .017), (-.030, zr - .004)] + [(-(yb * t + .030 * (1 - t)), zb * t + (zr - .004) * (1 - t)) for t in np.linspace(.05, tf, 6)]; G = A([[(x, y, z + .017 - .008 * math.sin(math.pi * j / 7) * (1 - (x / hx) ** 2)) for j, (y, z) in enumerate(Pf)] for x in xs]); slab_grid(b, G[::-1], .0032, WAXED, s("cf"), grime=.35)
    ye, ze = -(yb * tf + .030 * (1 - tf)), zb * tf + (zr - .004) * (1 - tf); c = (-hx, ye - .020, ze - .004); lathe(b, [(0, 0), (.030, .001), (.038, .004), (.039, .010), (.0385, 2 * hx - .010), (.038, 2 * hx - .004), (.030, 2 * hx - .001), (0, 2 * hx)], c, X, 28, WAXED, s("fr"), closed=False, rfn=lambda t, r_: r_ * (1 + .07 * np.exp(-((t - 1.2) / .5) ** 2)))          # front slope is rolled up and tied
    for x in (-.40, 0, .40): loop(b, (x, c[1], c[2]), .0425, .0034, X, ROPE, s("ft", x), 28, 6); tube(b, path(0, [(x, c[1] - .040, c[2] - .012), (x + .012, c[1] - .046, c[2] - .06), (x + .006, c[1] - .044, c[2] - .115)], 0, 10), .0032, ROPE, 6, s("fe", x))
    for x in (-hx + .02, 0, hx - .02): loop(b, (x, yb + .006, zb + .012), .013, .0026, X, IRON, s("rg", x), 18, 6); bar(b, (x, yb + .055, -.10), (x, yb + .085, .065), .0135, s("pg", x), OILED, 8, 0., .1); tube(b, path(0, [(x, yb + .010, zb + .012), (x, yb + .045, zb - .004), (x, yb + .078, .035)], 0, 8), .0036, ROPE, 6, s("pr", x))
    for sx in (-1, 1): peg_line(b, (sx * (hx + .02), 0, zr + .008), (sx, 0, 0), s("gy", sx), .42, .012)
    q = PBuf(); beam(q, (-.30, 0, .009), (.30, 0, .009), .030, .018, VARN, s("ys"), up=Z, **VW); [beam(q, (x, 0, .0186), (x, 0, .0192), .0030, .030, BRASS, s("yt", x), up=Y, **IK) for x in np.linspace(-.25, .25, 6)]; b.merge(q.xform(rot("z", .10), A([.05, -.285, .1155]))); slate(b, (-.34, -.355, .070), .13, .070, s("sl"), "cloth", 6)
    return res(b, [box_hull(-.52, .52, -.34, .34, 0, .12), box_hull(-.45, .45, -.26, .26, .12, .47), [(x, y, z) for x in (-hx, hx) for y, z in ((0, zr + .03), (yb, zb), (yb + .01, zb + .02), (.02, zr - .03))]], pivot="centre of the platform at ground level; the open side is -Y (Unreal: +Y)", view=dict(MV, eye=1.25, fill=.84, az=-112), close=dict(at=(-.08, -.16, .36), dist=1.10, az=-104, pitch=10), notes="Cloth on a rainy market day: nine rolls lie on a raised platform under a small ridge tent of waxed cloth. Crossed poles at both ends carry it, the back slope is pegged down, the front slope is rolled up and tied so that people can choose. Yard stick and slate. The tent is a rigid mesh; its open ends have no cloth.")

# ---------------------------------------------------------------- 2868 sacks on a raised deck with a board roof
@lean(.75)
def sack_deck(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, hy, zd = .78, .44, .42
    for x in (-hx + .16, hx - .16):
        for y in (-hy + .14, hy - .14): lathe(b, [(0, 0), (.105, 0), (.108, .010), (.080, .235), (.078, .245), (0, .245)], (x, y, 0), Z, 20, LIME, s("sf", x, y), closed=False, grime=.5, moss=.5); lathe(b, [(0, .238), (.120, .240), (.142, .252), (.140, .268), (.100, .300), (0, .306)], (x, y, 0), Z, 24, LIME, s("sc", x, y), closed=False, grime=.5, moss=.6)         # stones with a cap keep mice out
        beam(b, (x, -hy, zd - .070), (x, hy, zd - .070), .080, .088, TIMBER, s("jo", x), **UW)
    planks(b, -hx, hx, -hy, hy, zd, .028, 6, s("dk"), TIMBER, UW, None, .06, .006); zf, zk = 1.72, 1.46
    for x in (-hx + .035, hx - .035):
        for y, z in ((-hy - .030, zf), (hy + .030, zk)): beam(b, (x, y, zd - .11), (x, y, z), .060, .060, TIMBER, s("po", x, y), up=X, **UW); bolt(b, (x, y + np.sign(y) * .032, zd - .055), Y * float(np.sign(y)), .011, s("bo", x, y))
        m = (zf - zk) / (2 * hy + .06); beam(b, (x, -hy - .20, zf + .17 * m + .030), (x, hy + .15, zk - .12 * m + .030), .050, .060, TIMBER, s("rf", x), up=Z, **UW)
    for y, z in ((-hy - .030, zf - .055), (hy + .030, zk - .055)): beam(b, (-hx + .065, y, z), (hx - .065, y, z), .046, .070, TIMBER, s("pl", y), **UW)
    m = (zf - zk) / (2 * hy + .06); dn = unit([0, 1, -m]); nn = unit([0, m, 1]); L = 2 * hy + .42; k = 7; w = L / k                                    # lapped boards, the drip falls behind the deck
    for i in range(k): c = A([0, -hy - .22, zf + .19 * m + .062]) + dn * w * (i + .5) + nn * .016; beam(b, tuple(c - X * (hx + .10)), tuple(c + X * (hx + .10)), w + .030, .020, TIMBER if i % 3 else SILVER, s("rb", i), up=tuple(unit(nn - dn * .085)), **UW)
    [open_sack(b, (x, -.13, zd), r, h, s("os", i), m_, JUTE, .03) for i, (x, r, h, m_) in enumerate(((-.56, .150, .34, GRAIN), (-.22, .140, .30, LENTIL), (.11, .150, .33, BEAN)))]; q = PBuf(); scoop(q, (0, 0, 0), np.eye(3), s("sp"), OILED, .15, .040); b.merge(q.xform(rot("z", .5) @ rot("y", .30), A([-.62, -.16, zd + .395])))
    for i, (x, y, z, yw) in enumerate(((-.42, .26, 0, .04), (.16, .26, 0, -.03), (-.14, .255, .170, .05))): sack(b, (x, y, zd + z), .54, .28, .18, s("ls", i), yw)
    for i, z in enumerate((0, .150)): sack(b, (.54, -.06 + .02 * i, zd + z), .52, .30, .17, s("lt", i), 1.57 + .06 * i)
    slate(b, (-.22, -hy - .0125, zd - .065), .16, .080, s("sl"), "ear", 4); stain(b, (0, hy + .36, 0), .60, .085, s("pd"), WATER, .0014, 60)
    lathe(b, [(0, 0), (.036, .001), (.044, .005), (.0445, 1.32), (.036, 1.327), (0, 1.328)], (-.664, -hy - .115, zf - .075), X, 28, WAXED, s("rl"), closed=False, rfn=lambda t, r: r * (1 + .07 * np.exp(-((t - 1.5) / .5) ** 2))); [loop(b, (x, -hy - .095, zf - .062), .068, .0036, X, ROPE, s("rt", x), 30, 6) for x in (-.45, .45)]            # rain curtain, rolled up
    return res(b, [box_hull(-hx, hx, -hy - .06, hy + .06, 0, zd), box_hull(-.72, .72, -.29, .40, zd, zd + .40), *[bar_hull((x, y, zd), (x, y, z), .06, .06) for x in (-hx + .035, hx - .035) for y, z in ((-hy - .030, zf), (hy + .030, zk))], [(x, y, z) for x in (-hx - .1, hx + .1) for y, z in ((-hy - .23, zf + .05), (-hy - .23, zf + .13), (hy + .21, zk - .06), (hy + .21, zk + .04))]], pivot=FLOOR, view=dict(MV, eye=1.45, fill=.86, az=-114), close=dict(at=(-.18, -.22, .72), dist=1.30, az=-106, pitch=16), notes="Grain seller's deck for wet weather: four stones with projecting caps keep damp and mice away, a roof of lapped boards drops the rain behind the deck. Three open sacks with wheat, lentils and beans in front, five closed ones behind and beside them. A waxed rain curtain hangs rolled up under the front edge.")

# ---------------------------------------------------------------- 2869 oil jars in waxed wraps
@lean(.8)
def wrapped_jars(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx = .66
    block(b, (2 * hx, .56, .16), (0, 0, .08), mat=LIME, seed=s("sl"), r=.018, step=.05, amp=.004, grime=.45, moss=.45); lx, ly = .60, .23; slab(b, rect(-lx, lx, -ly, ly), (A([0, 0, .1665]), X3), .010, LEAD, s("dr"), .002)
    for p, q_ in (((-lx, -ly), (lx, -ly)), ((-lx, ly), (lx, ly)), ((-lx, -ly), (-lx, ly)), ((lx, -ly), (lx, ly))): beam(b, (*p, .172), (*q_, .172), .012, .026, LEAD, s("le", p, q_), up=Z, **IP)                  # lead tray with a lip
    for j, (x, r, H, m, tie) in enumerate(((-.40, .165, .60, WAXED, Y_RED), (-.02, .150, .50, CANVAS, Y_BLUE))):                                                    # cloth drawn up round the jar and tied at the neck
        pr = [(0, .002), (.55, .002), (.66, .010), (.86, .18), (1.02, .42), (1.0, .58), (.74, .76), (.46, .86), (.40, .895), (.50, .935), (.70, .985), (.735, .995), (.70, .992), (.47, .930), (.36, .900), (0, .895)]; n = 15; amp = lambda z: .010 + .055 * sstep(.45, .85, z) + .05 * sstep(.90, .99, z)
        q = PBuf(); a = np.linspace(0, 2 * np.pi, 121); zz = np.interp(np.linspace(0, 1, 44), np.linspace(0, 1, len(pr)), [p[1] for p in pr]); rr = np.interp(np.linspace(0, 1, 44), np.linspace(0, 1, len(pr)), [p[0] for p in pr]); g = np.random.default_rng(s("ph", j)); ph = g.uniform(0, 6, 3)
        G = A([[((rr[i] * (1 + amp(zz[i]) * (math.sin(n * t + ph[0] + 2 * zz[i]) + .45 * math.sin(2 * n * t + ph[1])) * (rr[i] > .3)) * r + .0006) * math.cos(t), (rr[i] * (1 + amp(zz[i]) * (math.sin(n * t + ph[0] + 2 * zz[i]) + .45 * math.sin(2 * n * t + ph[1])) * (rr[i] > .3)) * r + .0006) * math.sin(t), (zz[i] + .012 * math.sin(3 * t + ph[2]) * (zz[i] > .95)) * H) for t in a] for i in range(44)]); sheet(q, G[:, ::-1], m, s("wr", j), .0024, grime=.4); wrap(q, (0, 0, .893 * H), Z, r * .445, .0042, 4, .0080, s("wt", j), tie); tube(q, path(0, [(r * .44, -.01, .89 * H), (r * .62, -.03, .84 * H), (r * .92, -.045, .72 * H), (r * 1.05, -.04, .60 * H)], .004, 14), .0036, tie, 6, s("we", j)); b.merge(q.xform(rot("z", .8 * j), A([x, .02, .168])))
    x, r, H = .36, .160, .54; c = A([x, .02, .168]); pr = [(0, 0), (.52, 0), (.60, .02), (.88, .20), (1., .44), (.97, .62), (.72, .80), (.42, .89), (.38, .94), (.46, 1.), (.40, 1.005), (.30, .99), (0, .985)]; rnd(b, [(u * r, v * H) for u, v in pr], tuple(c), GREENGLZ, s("jr"), 46)               # third jar is in use
    for sx in (-1, 1): t = np.linspace(0, 1, 13); tube(b, np.stack([c[0] + sx * r * (.42 + .52 * np.sin(np.pi * t) ** .8 * (1 - .15 * t)), 0 * t + c[1] + .0, c[2] + H * (.92 - .24 * t)], 1), np.interp(t, [0, .5, 1], [r * .085, r * .062, r * .085]), GREENGLZ, 9, s("jh", sx))
    q = PBuf(); a = np.linspace(0, 2 * np.pi, 81); G = A([[((rk * r + (.006 * math.sin(11 * t) + .004 * math.sin(7 * t + 1)) * (rk > .5)) * math.cos(t), (rk * r + (.006 * math.sin(11 * t) + .004 * math.sin(7 * t + 1)) * (rk > .5)) * math.sin(t), z) for t in a] for rk, z in ((.02, .010), (.30, .010), (.46, .006), (.505, -.010), (.500, -.026), (.62, -.052), (.70, -.066))]); sheet(q, G, LEATHER, s("cp"), .0022, grime=.4); wrap(q, (0, 0, -.022), Z, r * .520, .0024, 3, .0046, s("cw")); b.merge(q.xform(t=tuple(c + Z * H)))                  # leather cap
    tap(b, tuple(c + A([0, -r * .885, .10])), (0, -1, 0), s("tp"), BRASS, .75); lathe(b, [(0, 0), (.040, 0), (.043, .004), (.062, .055), (.064, .058), (.061, .061), (.058, .057), (.038, .008), (0, .007)], (x, -.222 + .015, .168), Z, 30, KCOP, s("dc"), closed=False)
    q = PBuf(); lathe(q, [(.012, 0), (.014, .055), (.082, .115), (.087, .118), (.085, .121), (.079, .118), (.011, .058), (.009, 0)], (0, 0, 0), Z, 32, KCOP, s("fn")); b.merge(q.xform(rot("x", np.pi), A([-.21, -.150, .1675 + .121]))); q = PBuf(); slate(q, (0, 0, 0), .14, .08, s("st"), "jug", 6); b.merge(q.xform(t=A([-.02, -.2925, .085])))
    return res(b, [box_hull(-hx, hx, -.28, .28, 0, .18), *[disc_hull(rr_, .16, .168 + h, 10, (xx, .02)) for xx, rr_, h in ((-.40, .175, .60), (-.02, .16, .50), (.36, .165, .55))]], pivot=FLOOR, view=dict(MV, eye=1.20, fill=.82, az=-112), close=dict(at=(-.12, -.10, .50), dist=1.05, az=-104, pitch=12), notes="Three oil jars that stand outside in any weather: two are wrapped in waxed cloth and sailcloth, drawn up and tied at the neck, the third is in use and wears a leather cap; its brass tap drips into a small copper pan. Stone block with a lead tray, upturned funnel, slate.")

# ---------------------------------------------------------------- 2870 herbs under a round shake roof
def herb_roof(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); Hp, R = 1.86, .60; zr = 1.54
    lathe(b, [(0, 0), (.260, 0), (.266, .010), (.262, .060), (.250, .072), (.200, .078), (.192, .086), (.188, .130), (.176, .142), (0, .145)], (0, 0, 0), Z, 8, LIME, s("ft"), closed=False, grime=.5, moss=.45); octa(b, .045, .135, Hp, s("po"), OILED); band(b, .0485, .150, .190, .004, s("bn"), mat=IRON)
    shake_cone(b, R, Hp - .16, Hp + .26, s("rf"), 4, .115, .03, TIMBER, .6); rnd(b, [(0, 0), (.060, 0), (.064, .006), (.040, .035), (.016, .060), (.024, .080), (.024, .094), (.010, .112), (0, .114)], (0, 0, Hp + .255), COPPER, s("fi"), 28)
    n = 6; Rr = .43; loop(b, (0, 0, zr), Rr, .0115, Z, WILLOW, s("rg"), 72, 9)
    for i in range(n): a = i * 2 * np.pi / n + .3; e = A([math.cos(a), math.sin(a), 0]); beam(b, tuple(e * .040 + Z * (zr - .300)), tuple(e * .50 + Z * (Hp - .185)), .030, .034, OILED, s("br", i), up=tuple(unit(np.cross(e, Z))), **OW); lash(b, tuple(e * (Rr - .001) + Z * (zr + .012) - A([-e[1], e[0], 0]) * .018), tuple(e * (Rr - .001) + Z * (zr + .012) + A([-e[1], e[0], 0]) * .018), .020, .020, .0028, s("ls", i), ROPE, Z)
    for i in range(12):
        a = (i + .5) * 2 * np.pi / 12 + .3; e = A([math.cos(a), math.sin(a), 0]); p = e * Rr + Z * (zr - .012); tube(b, path(0, [p + Z * .030 - e * .004, p + Z * .030 + e * .014, p + Z * .004 + e * .018, p - Z * .012 + e * .004, p - Z * .004 - e * .008], 0, 12), .0026, IRON, 6, s("hk", i))
        if i == 7: continue
        bundle(b, tuple(p - Z * .012), s("bd", i), .30 + .03 * (i % 3), ("green", "purple", "dry", "broad")[i % 4], 11, 4)
    q = PBuf(); slate(q, (0, 0, 0), .15, .20, s("sl"), "herb", 5); b.merge(q.xform(t=A([0, -.0585, 1.00]))); [rod(b, (x, -.052, 1.115), (0, -.050, 1.185), .0018, ROPE, s("sr", x), 6) for x in (-.06, .06)]; bolt(b, (0, -.043, 1.185), -Y, .0055, s("sn"))
    stave_tub(b, (.02, .42, 0), .115, .135, .20, 14, s("tb"), OILED, .013, (.14, .74)); [bundle_up(b, (.02 + .05 * math.cos(k * 2.1), .42 + .05 * math.sin(k * 2.1), .05), s("bu", k), .34, ("green", "broad", "purple")[k]) for k in range(3)]
    return res(b, [disc_hull(.27, 0, .145, 8), bar_hull((0, 0, .14), (0, 0, Hp), .09, .09), [(R * math.cos(t), R * math.sin(t), Hp - .19) for t in np.arange(12) * np.pi / 6] + [(0, 0, Hp + .36)], disc_hull(.135, 0, .20, 10, (.02, .42))], pivot=FLOOR, view=dict(MV, eye=1.45, fill=.86, az=-112), close=dict(at=(-.08, -.25, 1.32), dist=1.30, az=-104, pitch=-2), notes="Herb seller's round roof: a cone of split shakes on an eight-sided post keeps the rain off eleven bundles that hang on a willow ring with twelve hooks, one hook is free. A tub with fresh herbs stands behind it. Slate with picture and price at the post. The bundles have no collision.")
def bundle_up(b, p, seed, H, kind): q = PBuf(); bundle(q, (0, 0, 0), seed, H, kind, 11, 4); return b.merge(q.xform(rot("x", np.pi), A(p, float)))
