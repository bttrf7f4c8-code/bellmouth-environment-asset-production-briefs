"""ORRA-0871 to 0880, V2: what one household brings to the market, second half."""
from food_base import *
from food_small_a import SV
def paper_bag(b, c, w, d, h, seed, yaw=0., mat=WRAPP):
    """Filled paper bag with a rolled top."""
    q = PBuf(); z = np.array([.002, .010, h * .35, h * .72, h * .86, h * .90, h * .985, h]); sweep(q, np.stack([0 * z, 0 * z, z], 1), X, Y, w * A([.94, 1, 1.03, .98, .94, .93, .93, .92]), A([d * .94, d, d * 1.05, d * .80, .030, .014, .016, .010]), mat, seed, 20, 6., .25); q.deform(lambda V: V + np.stack([0 * V[:, 0], .0035 * noise3(V * 26 + seed % 9, 3), 0 * V[:, 0]], 1)); return b.merge(q.xform(rot("z", yaw), A(c, float)))

@lean(.6)
def fish_pegboard(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx = .43; slab(b, superell(hx, .072, 9., 40), (A([0, -.0245, 0]), XZY), .024, OILED, s("bd"), r=.006); [bolt(b, (e * (hx - .045), -.0245, 0), -Y, .0085, s("sc", e)) for e in (-1, 1)]
    xs = (-.275, 0, .275)
    for i, x in enumerate((*xs, .150)):
        d = unit([0, -1, .22]); r = .012 if i < 3 else .008; L = .098 if i < 3 else .060; rnd(b, [(0, -.010), (r * 1.2, -.010), (r * 1.25, .004), (r * .9, .012), (r * .78, L * .6), (r * 1.15, L * .86), (r * 1.05, L * .97), (0, L)], (x, -.024, .010 if i < 3 else .020), OILED, s("pg", i), 18, axis=d)
    for i, x in enumerate(xs):                                                               # three fans, tied at the tails
        y = -.070; L = (.315, .355, .300)[i]; p = A([x, y, -.060]); fish_bundle(b, p, s("fb", i), 6, L, (.05, .24), .62, -math.pi / 2); zt = .024; tube(b, path(0, [p + A([-.016, 0, .0]), p + A([-.013, 0, .040]), (x - .0125, y, zt), (x, y, zt + .0145), (x + .0125, y, zt), p + A([.013, 0, .040]), p + A([.016, 0, .0])], 0, 20), .0030, ROPE, 7, s("lp", i))
    tag(b, (xs[1] + .014, -.074, -.052), s("tg"), .060, .034, unit([.35, -.1, -1]), -Y)
    q = PBuf(); sweep(q, [(0, 0, 0), (.05, .002, 0), (.105, 0, 0)], Y, Z, [.026, .022, .025], [.015, .016, .014], OILED, s("kh"), 10); slab(q, [(.102, -.0115), (.235, -.007), (.262, .003), (.262, .0065), (.102, .0115)], (A([0, 0, .0010]), X3), .0022, IRON, s("kb"), r=.0007); [rnd(q, [(0, 0), (.0032, 0), (0, .0016)], (x, 0, .0076), BRASS, s("kr"), 10) for x in (.03, .075)]
    b.merge(q.xform(np.stack([-Z, X, -Y], 1), (.150, -.052, -.026))); tube(b, path(0, [(.144, -.052, -.030), (.139, -.050, .0), (.142, -.050, .028), (.150, -.050, .0365), (.158, -.050, .028), (.161, -.050, .0), (.156, -.052, -.030)], 0, 20), .0017, LEATHER, 6, s("kl"))
    return res(b, [box_hull(-hx, hx, -.13, 0, -.075, .075), *[box_hull(x - .10, x + .10, -.17, 0, -.44, -.075) for x in xs]], pivot="middle of the board on the wall face (y = 0), room side to -Y (Unreal: +Y)", view=dict(MV, **hung(-.19, 62, .76, .10, az=-112)), close=dict(at=(.03, -.06, -.06), dist=.74, az=-108, pitch=10), notes="Board with four turned pegs for a house wall: three fans of dried fish tied at the tails, a knife on a leather loop and a blank tag. The fish hang down 0.44 m below the board.")

STAR = dict(z=.660, R=.245, n=6)
@lean(.7)
def star_stand(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); z = STAR["z"]
    u, v = unit([1, 1, 0]), unit([-1, 1, 0]); beam(b, Z * .032 - u * .175, Z * .032 + u * .175, .040, .028, OILED, s("x"), **OK); [beam(b, Z * .032 + v * e * .018, Z * .032 + v * e * .175, .040, .028, OILED, s("x", e), **OK) for e in (-1, 1)]          # crossed foot
    for i in range(4): a = .785 + i * math.pi / 2; rnd(b, [(0, 0), (.017, 0), (.020, .006), (.018, .0185), (0, .019)], (.150 * math.cos(a), .150 * math.sin(a), 0), OILED, s("f", i), 14)
    rnd(b, [(0, .043), (.030, .044), (.034, .054), (.026, .070), (.019, .092), (.025, .112), (.019, .135), (.0145, .30), (.0135, .52), (.019, .60), (.021, .625), (.017, z - .012), (.017, z - .001), (0, z - .001)], (0, 0, 0), OILED, s("p"), 28, along=True); rnd(b, [(0, z - .003), (.0052, z - .003), (.0052, z + .034), (0, z + .035)], (0, 0, 0), IRON, s("sp"), 12)
    return res(b, [disc_hull(.19, 0, .05, 8), disc_hull(.03, .05, z + .03, 8)], pivot=TABLE, view=SV(.34, 60, .90, .30, -110), close=dict(at=(.02, -.10, z - .10), dist=.74, az=-108, pitch=14), connections=[("star_pivot", (0, 0, z), (0, 0, 1))], notes="Crossed foot and turned post with an iron pin on top. The six-armed star with the fruit strings is a separate mesh that turns on the pin (star_pivot).")
@lean(.8)
def star_strings(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); R, n = STAR["R"], STAR["n"]; rnd(b, [(.0062, 0), (.034, 0), (.036, .006), (.036, .026), (.030, .031), (.0062, .031)], (0, 0, 0), OILED, s("hub"), 24); rnd(b, [(0, .0345), (.0105, .0345), (.0125, .040), (.009, .050), (0, .053)], (0, 0, 0), BRASS, s("nut"), 14); lathe(b, [(.0056, .0300), (.012, .0300), (.012, .0350), (.0056, .0350)], n=14, mat=BRASS, seed=s("wash"))
    kinds = ("slice", "fig", "apricot", "slice", "plum", "fig"); sag = (.235, .285, .260, .270, .240, .300)
    for i in range(n):
        a = i * 2 * np.pi / n + .2; o = A([math.cos(a), math.sin(a), 0]); sweep(b, [o * .026 + Z * .016, o * R * .6 + Z * .016, o * R + Z * .020, o * (R + .012) + Z * .028], np.cross(Z, o), Z, [.017, .015, .013, .015], [.015, .013, .012, .010], OILED, s("arm", i), 10)
        p0, p1 = o * .075 + Z * .003, o * (R - .012) + Z * .006; [wrap(b, q + Z * .012, o, .0098, .0016, 2, .004, s("w", i, k)) for k, q in enumerate((p0, p1))]; fruit_string(b, catena(p0, p1, sag[i], 29), kinds[i], s("st", i), .0014, .050, .044)
    return res(b, [disc_hull(R + .03, 0, .05, 12), disc_hull(R - .02, -.31, 0, 12)], pivot="on the pin of the stand; it turns round the Z axis", view=dict(MV, **hung(-.14, 62, .92, .20, az=-112)), close=dict(at=(.03, -.13, -.13), dist=.60, az=-112, pitch=16), notes="Star of six arms, each with a loop of dried fruit: apple slices, figs, apricots, plums. Turns freely; the lowest fruit stays 5 cm above the feet of the stand.")

def flour_keg(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); zs, R, L = .300, .172, .400
    slab(b, superell(.198, .198, 2., 40), (A([0, 0, zs]), X3), .030, OILED, s("seat"), r=.006)          # stool
    for i in range(3): a = .5 + i * 2.094; o = A([math.cos(a), math.sin(a), 0]); lathe(b, [(0, .0046), (.013, .0046), (.0145, .011), (.0195, .14), (.015, .24), (.0135, .300), (0, .300)], o * .205, unit(o * -.105 + Z * .285), 16, OILED, s("leg", i), closed=False, along=True)
    for i in range(3): a, a2 = .5 + i * 2.094, .5 + (i + 1) * 2.094; f = lambda t: A([math.cos(t), math.sin(t), 0]) * .163 + Z * (.115 + .018 * i); rod(b, f(a), f(a2), .0075, OILED, s("rung", i), 10)
    _, pr = barrel(b, (0, 0, zs + .0005), R, L, s("keg"), 15, .10, hoops=(.07, .24, .76, .93), hoop=.022, head=(True, False)); zt = zs + L; ri = pr(1.) - .024
    rf = pr(.80) - .0255; lathe(b, [(0, L * .72), (rf, L * .72), (rf, L * .785), (rf * .7, L * .81), (rf * .35, L * .835), (0, L * .84)], (0, 0, zs), n=36, mat=FLOUR, seed=s("fl"), closed=False, grime=.05)
    half = lambda sg: [(x, y) for x, y in halfround(R * .985, 18, 0 if sg > 0 else np.pi, np.pi if sg > 0 else 2 * np.pi)]; slab(b, half(1), (A([0, .0022, zt + .016]), X3), .015, OILED, s("l1"), r=.003)                 # back half of the lid lies fixed, the front half is thrown open on it
    M = rot("x", -2.02); q = PBuf(); slab(q, half(-1), (A([0, 0, .0075]), X3), .015, OILED, s("l2"), r=.003); beam(q, (-.10, -.075, .0195), (.10, -.075, .0195), .030, .012, OILED, s("ba"), **OK); c = A([0, .006, zt + .0225]); b.merge(q.xform(M, c))
    for x in (-.085, .085): rod(b, (x - .018, .002, zt + .0205), (x + .018, .002, zt + .0205), .0048, IRON, s("hg", x), 10); beam(b, (x, .006, zt + .0170), (x, .058, zt + .0170), .022, .0022, IRON, s("hp", x), **IP); [bolt(b, (x, y, zt + .018), Z, .0032, seed) for y in (.026, .046)]
    scoop(b, (.030, -.060, zs + L * .84 + .010), rot("z", 2.5) @ rot("y", .50), s("sc"), OILED, .125, .032)
    q = PBuf(); lathe(q, [(.098, 0), (.101, 0), (.101, .052), (.098, .052)], n=44, mat=PINE, seed=s("sv"), grime=.3); [lathe(q, [(.1005, z), (.1045, z), (.1045, z + .010), (.1005, z + .010)], n=44, mat=PINE, seed=s("sh", z), grime=.3) for z in (0., .042)]; rnd(q, [(0, .010), (.0985, .010), (.0985, .0125), (0, .0115)], (0, 0, 0), CANVAS, s("ms"), 30); rnd(q, [(.055, .0115), (.030, .017), (0, .021)], (.014, .008, 0), FLOUR, s("sf"), 20)      # bentwood sieve
    b.merge(q.xform(rot("x", 1.218), (-.004, -.1905, .0990)))
    paper_bag(b, (-.255, -.115, 0), .125, .080, .215, s("pb"), .35); paper_bag(b, (-.300, .035, 0), .115, .075, .19, s("pb2"), -.5)
    return res(b, [disc_hull(.225, 0, zs, 9), disc_hull(R + .004, zs, zt + .02, 12), box_hull(-.17, .17, .0, .13, zt + .02, zt + .18), box_hull(-.11, .11, -.26, -.17, 0, .205), box_hull(-.37, -.18, -.18, .09, 0, .21)], pivot=FLOOR, view=SV(.44, 55, .94, .50, -114), close=dict(at=(.01, -.04, zt - .01), dist=.70, az=-104, pitch=44), notes="Flour keg on a three-legged stool, front half of the lid folded back on its hinges, wooden scoop in the flour. A bentwood sieve leans against a leg of the stool, two filled paper bags stand ready.")

@lean(.6)
def bread_tray(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, hy, zt = .31, .195, .775; w = .255
    for e in (-1, 1):                                                                         # folding stand: two crossed pairs of legs
        beam(b, (e * w, -.185, 0), (e * w, .172, zt - .014), .022, .032, OILED, s("a", e), up=X, **OK); beam(b, (e * (w - .0235), .185, 0), (e * (w - .0235), -.172, zt - .014), .022, .032, OILED, s("b", e), up=X, **OK); rod(b, (e * (w - .040), .0, .387), (e * (w + .016), 0, .387), .0065, BRASS, s("pv", e), 12)
    for y, z, k in ((-.172, zt - .014, .0235), (.172, zt - .014, 0), (-.143, .090, 0), (.143, .090, .0235)): rod(b, (-(w - k) - .012, y, z), ((w - k) + .012, y, z), .0125, OILED, s("bar", y, z), 14)
    t = .012; block(b, (2 * hx, 2 * hy, .012), (0, 0, zt + .006), mat=PINE, seed=s("bt"), r=.002, step=.12, amp=.0004); z0 = zt + .012; H = .062
    [beam(b, (-hx, e * (hy - t / 2), z0 + H / 2), (hx, e * (hy - t / 2), z0 + H / 2), t, H, OILED, s("sd", e), **OK) for e in (-1, 1)]; [slab(b, [(-hy + t, z0), (hy - t, z0), (hy - t, z0 + H), (.07, z0 + H + .028), (-.07, z0 + H + .028), (-hy + t, z0 + H)], (A([e * hx if e > 0 else -hx + t, 0, 0]), np.stack([Y, Z, X], 1)), t, OILED, s("en", e), r=.003) for e in (-1, 1)]
    zc = z0 + .0035; over(b, -hx + .045, hx - .060, [(hy - .030, zc), (-hy + .030, zc), (-hy + t + .0045, zc + .012), (-hy + t + .0035, z0 + H - .004), (-hy + t / 2 + .003, z0 + H + .0034), (-hy + .003, z0 + H + .002), (-hy - .0035, z0 + H - .006), (-hy - .005, z0 - .070)], STRIPE, s("cl"), .006, free=.09)
    zb = zc + .0020; g = np.random.default_rng(s("g"))
    for i in range(11): x, y = -.232 + .083 * (i % 4) + .04 * ((i // 4) % 2), -.115 + .082 * (i // 4); bread(b, (x, y, zb), .086, .082, .052, s("r", i), g.uniform(0, 3), 1 if i % 3 else 0, 0., True)
    for i in range(4): bread(b, (-.150 + .080 * i, -.070 + .040 * (i % 2), zb + .047), .084, .080, .050, s("r2", i), g.uniform(0, 3), 1, 0., True)
    plaited(b, (.165, -.095, zb), .215, .040, s("p1"), .14); plaited(b, (.172, .0, zb), .205, .038, s("p2"), -.08); [ring_loaf(b, (.142 + .010 * i, .100, zb + .034 * i), .056, .0235, s("rg", i)) for i in range(3)]; bread(b, (-.105, .128, zb), .245, .095, .080, s("lg"), .05, 4)
    a = np.linspace(0, 1, 30); P = np.stack([-(hx + .006) + 2 * (hx + .006) * a, -.030 - .215 * np.sin(a * np.pi) ** .45, z0 + H + .003 - .30 * np.sin(a * np.pi) ** .8], 1); P[0], P[-1] = (-(hx + .0055), -.028, z0 + H + .002), (hx + .0055, -.028, z0 + H + .002); T_ = nrm_rows(np.gradient(P, axis=0)); N = nrm_rows(A([P[:, 0] * .8, P[:, 1] * 3 + .02, 0 * a]).T); ribbon(b, P, N, .026, .0035, BROWNL, s("ns"))      # neck strap falls in front
    [(loop(b, (e * (hx + .0060), -.022, z0 + H - .006), .0130, .0026, X, BRASS, s("rg", e), 18, 6), bolt(b, (e * hx, -.022, z0 + H - .020), X * e, .0060, seed)) for e in (-1, 1)]
    slate(b, (.235, -hy - .0125, z0 + .012), .078, .062, s("sl"), "loaf", 3, XZY, .010, .006) ; tube(b, [(.205, -hy - .0125, z0 + .050), (.235, -hy - .006, z0 + H - .004), (.265, -hy - .0125, z0 + .050)], .0016, ROPE, 6, s("sr")); bolt(b, (.235, -hy, z0 + H - .010), -Y, .0045, seed)
    return res(b, [box_hull(-hx, hx, -hy, hy, zt, z0 + .16), box_hull(-w - .02, w + .02, -.20, .20, 0, zt)], pivot=FLOOR, view=SV(.52, 55, .92, .60), close=dict(at=(-.02, -.05, z0 + .05), dist=.86, az=-108, pitch=42), notes="Neck tray of a bread seller set down on a folding stand: fifteen rolls, two plaited loaves, three rings and one large loaf on a striped cloth. The leather neck strap falls in front; slate with a loaf.")

CHS = dict(z=.142, R=.170)
@lean(.75)
def cheese_stand(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); z, R = CHS["z"], CHS["R"]
    rnd(b, [(0, 0), (.105, 0), (.110, .008), (.098, .020), (.052, .036), (.030, .056), (.034, .074), (.028, .090), (.050, .106), (.110, .116), (.196, .118), (.200, .126), (.196, .136), (R + .012, .1395), (R + .011, .1420), (0, .1420)], (0, 0, 0), OILED, s("st"), 48)
    lathe(b, [(0, z), (.138, z), (.138, z + .0010), (0, z + .0012)], n=9, mat=WRAPP, seed=s("pp"), closed=False, grime=.1); zc = z + .0012
    cheese(b, (-.012, .008, zc), .118, .078, 1, s("ch"), 1.05, -1.35); wedge(b, (.040, -.108, zc), .118 * .62, .036, 1, s("wd"), .60, 2.3)
    k = PBuf(); sweep(k, [(0, 0, .008), (.05, 0, .009), (.092, 0, .008)], Y, Z, [.022, .018, .020], .014, OILED, s("kh"), 10); slab(k, [(.090, -.006), (.200, -.016), (.236, .004), (.226, .008), (.090, .007)], (A([0, 0, .009]), X3), .0022, IRON, s("kb"), r=.0007); b.merge(k.xform(rot("z", .22), (-.110, -.232, 0)))
    return res(b, [disc_hull(.112, 0, .10, 10), disc_hull(.20, .10, z, 12), disc_hull(.125, z, z + .08, 10), box_hull(-.12, .13, -.25, -.16, 0, .017)], pivot=TABLE, view=SV(.17, 62, 1.06, .22, -112), close=dict(at=(0, -.05, z + .06), dist=.60, az=-112, pitch=22), connections=[("bell_seat", (0, 0, z), (0, 0, 1))], notes="Turned cheese stand with a washed-rind wheel, one wedge cut out and lying beside it, knife in front. The glass bell is a separate mesh with its origin in the middle of the rim (bell_seat).")
@lean(.8)
def cheese_bell(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); R = CHS["R"]; t = np.linspace(0, 1, 15); o = [(R + .004, 0), (R + .006, .004), (R + .003, .010)] + [(R * math.cos(a * 1.5708) ** .55 if a < .999 else 0, .045 + .115 * math.sin(a * 1.5708)) for a in t]; o = o[:-1]; i = [(max(r - .0032, 0), max(z - .0032 * k, .0)) for (r, z), k in zip(o, np.interp(np.arange(len(o)), [0, 3, len(o) - 1], [0, 0, 1]))]
    lathe(b, o + [(0, .160)] + [(0, .1568)] + i[::-1], n=52, mat=PANE, seed=s("g"), closed=True, grime=.05); rnd(b, [(0, .1595), (.010, .1595), (.0085, .166), (.012, .173), (.0205, .180), (.0215, .190), (.014, .199), (0, .202)], (0, 0, 0), BRASS, s("k"), 22)
    return res(b, [disc_hull(R + .005, 0, .05, 14), disc_hull(R * .8, .05, .16, 14), disc_hull(.022, .16, .202, 8)], pivot="middle of the rim it stands on", view=dict(MV, **small(.10, 70, .85, up=.10, az=-112)), close=dict(at=(0, 0, .13), dist=.42, az=-112, pitch=22), notes="Glass bell with a brass knob for the cheese stand; 0.17 m inside radius. Uses the glass slot (see UNREAL_IMPORT.md, section 4c).")

TILL = dict(hx=.125, hy=.078, z=.0655)
@lean(.75)
def belt_till(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, hy = TILL["hx"], TILL["hy"]; t, H = .010, .078; K = {**OK, "r": .002}; block(b, (2 * hx, 2 * hy, .008), (0, 0, .004), mat=OILED, seed=s("b"), r=.0012, step=.08, amp=.0002)
    for e in (-1, 1): beam(b, (-hx, e * (hy - t / 2), .008 + .0275), (hx, e * (hy - t / 2), .008 + .0275), t, .055, OILED, s("s", e), **K); beam(b, (-hx, e * (hy - .003), .0675), (hx, e * (hy - .003), .0675), .006, .009, OILED, s("s1", e), **K); beam(b, (-hx, e * (hy - t / 2), .0750), (hx, e * (hy - t / 2), .0750), t, .006, OILED, s("s2", e), **K)          # side walls with the groove
    beam(b, (-hx + t / 2, -hy + t, .008 + .035), (-hx + t / 2, hy - t, .008 + .035), t, .070, OILED, s("e0"), **K); beam(b, (hx - t / 2, -hy + t, .008 + .0275), (hx - t / 2, hy - t, .008 + .0275), t, .055, OILED, s("e1"), **K)
    for x in (-hx + .0025, hx - .0025): [rod(b, (x + (.0025 if x < 0 else -.0025), e * (hy - .001), z), (x + (.0025 if x < 0 else -.0025), e * (hy + .0012), z), .0030, BRASS, s("pn", x, e, z), 10) for e in (-1, 1) for z in (.022, .046)]
    xs = (-hx + t, -.062, -.012, .038, hx - t); [beam(b, (x, -hy + t, .029), (x, .018, .029), .0045, .042, OILED, s("p", x), **K) for x in xs[1:-1]]; beam(b, (-hx + t, .020, .029), (hx - t, .020, .029), .0045, .042, OILED, s("pl"), **K); prism(b, [(-hx + t, -hy + t), (hx - t, -hy + t), (hx - t, hy - t), (-hx + t, hy - t)], (A([0, 0, .0092]), X3), .0016, LEATHER, s("lt")); g = np.random.default_rng(seed)
    for i, (x0, x1) in enumerate(zip(xs[:-1], xs[1:])):
        m, r = ((BRASS, .0120), (KCOP, .0135), (IRON, .0105), (BRASS, .0092))[i]
        for k in range((9, 8, 11, 12)[i]): a = g.uniform(0, 6.28); coin(b, (g.uniform(x0 + r + .003, x1 - r - .003), g.uniform(-hy + t + r + .001, .016 - r), .0105 + .0042 * (k // 4) + g.uniform(0, .001)), r, m, s("c", i, k), unit([.16 * math.cos(a), .16 * math.sin(a), 1]))
    for j in range(5): rod(b, (-.105 + .004 * j, .029 + .0065 * j, .0145), (.060 + .006 * (j % 3), .0295 + .0063 * j, .0145), .0030, PINE, s("ts", j), 8); [beam(b, (-.06 + .012 * k + .004 * j, .0268 + .0065 * j, .0171), (-.06 + .012 * k + .004 * j, .0318 + .0065 * j, .0171), .0014, .0012, STOVE, s("nt", j, k), **IP) for k in range(3 + j % 3)]       # tally sticks
    P = path(0, [(-hx - .0025, 0, .060), (-hx - .006, .0, .030), (-hx - .030, -.020, .0035), (-hx - .055, -.090, .0025), (-.06, -.155, .0025), (.06, -.135, .0025), (.13, -.160, .0025), (.215, -.110, .0025), (.200, -.020, .0025), (hx + .030, .0, .0040), (hx + .006, 0, .030), (hx + .0025, 0, .050)], 0, 60)
    T_ = nrm_rows(np.gradient(P, axis=0)); k = np.clip((P[:, 2] - .004) / .02, 0, 1)[:, None]; ribbon(b, P, nrm_rows(Z * (1 - k) + np.sign(P[:, :1]) * X * k * 1.5 + 1e-6), .022, .0026, BROWNL, s("st")); [bolt(b, (e * (hx + .0040), 0, z), X * e, .0055, seed) for e, z in ((-1, .054), (1, .046))]; buckle(b, P[33] + Z * .0015, P[34] - P[32], Z, .024, s("bk"))
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, H)], pivot=TABLE, view=dict(MV, **small(.04, 70, .92, up=.30, az=-108)), close=dict(at=(-.02, -.010, .04), dist=.42, az=-100, pitch=56), connections=[("lid_slide", (0, 0, TILL["z"]), (1, 0, 0))], notes="Small money box on a belt: four coin compartments with 40 coins in three metals, a long one with notched tally sticks. The lid is a separate mesh that slides out towards +X in its groove (lid_slide). The coins show a plain ring only.")
@lean(.8)
def belt_till_lid(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, hy = TILL["hx"], TILL["hy"]; slab(b, [(-hx + .0105, -hy + .0068), (hx, -hy + .0068), (hx, hy - .0068), (-hx + .0105, hy - .0068)], (A([0, 0, .0062]), X3), .0055, OILED, s("l"), r=.0012); beam(b, (hx - .024, -.030, .0072), (hx - .024, .030, .0072), .010, .006, OILED, s("g"), **{**OK, "r": .002})
    curl(b, [(-.055, -.020, .0064), (-.020, .012, .0064), (.020, -.012, .0064), (.055, .020, .0064)], .0011, s("inlay"), BRASS, 24)
    return res(b, [box_hull(-hx + .01, hx, -hy + .006, hy - .006, 0, .0105)], pivot="middle of the lid underside in the closed position; it slides along +X", view=dict(MV, **small(.0, 75, .85, up=.22, az=-112)), close=dict(at=(.03, 0, .005), dist=.32, az=-112, pitch=40), notes="Sliding lid of the belt money box with a finger strip and one inlaid brass wave. Travel 0.23 m.")

@lean(.7)
def stick_placards(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); sweep(b, [(-.26, 0, .027), (-.255, 0, .027), (.255, 0, .027), (.26, 0, .027)], Y, Z, [.088, .100, .100, .088], [.046, .054, .054, .046], OILED, s("bk"), 12, 7.)
    beam(b, (-.245, .008, .0535), (.245, .008, .0535), .007, .0030, STOVE, s("gr"), **IP)                                                               # dark slot along the block
    for i, (x, h, lean_, w, hh, kd, n) in enumerate(((-.195, .150, -.10, .088, .110, "carrot", 4), (-.095, .235, -.04, .092, .118, "egg", 7), (.010, .155, .02, .090, .112, "pear", 3), (.112, .245, .04, .092, .120, "cheese", 9), (.214, .118, .11, .084, .108, "fish", 6))):
        R = rot("y", lean_) @ rot("x", -.10); q = PBuf(); beam(q, (0, 0, -.026), (0, 0, h + hh * .55), .016, .0062, PINE, s("st", i), up=Y, **{**OK, "r": .0015}); slate(q, (0, -.0165, h + hh / 2), w, hh, s("sl", i), kd, n, XZY, .010, .006); [bolt(q, (0, -.0165 - .002, h + hh / 2 + e * (hh / 2 + .005)), -Y, .0030, seed) for e in (-1, 1)]; b.merge(q.xform(R, (x, .008, .0515)))
    q = PBuf(); [beam(q, (-.045, e * .026, .010), (.045, e * .026, .010), .005, .020, OILED, s("cb", e), **OK) for e in (-1, 1)]; [beam(q, (e * .0425, -.0235, .010), (e * .0425, .0235, .010), .005, .020, OILED, s("ce", e), **OK) for e in (-1, 1)]; block(q, (.085, .050, .004), (0, 0, .002), mat=OILED, seed=s("cf"), r=.001, step=.05, amp=.0002)
    [rod(q, (-.030 + .003 * k, -.016 + .011 * k, .0092), (.012 + .006 * (k % 2), -.014 + .0105 * k, .0092), .0048, WHITE, s("ck", k), 9) for k in range(4)]; b.merge(q.xform(rot("z", .22), (-.145, -.098, 0)))          # chalk box
    q = PBuf(); folded(q, (0, 0, 0), .095, .070, .016, 3, s("rg"), FLAX); b.merge(q.xform(rot("z", -.25), (.115, -.105, 0)))
    return res(b, [box_hull(-.26, .26, -.05, .05, 0, .055), box_hull(-.27, .29, -.055, .035, .055, .40)], pivot=TABLE, view=SV(.19, 60, .92, .16, -106), close=dict(at=(.02, -.03, .27), dist=.58, az=-100, pitch=8), notes="Grooved oak block with five price sticks: chalk pictures of carrot, eggs, pear, cheese and fish with strokes for the price, no letters or figures. Chalk box and wiping cloth.")

@lean(.6)
def umbrella_tray(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); g = np.random.default_rng(seed); a = .16; zt = .70
    for x in (-.34, .34):                                                                    # two saw-horses, the front one of each pair of legs shorter
        beam(b, (x, -.262, zt - .262 * math.sin(a) - .020), (x, .262, zt + .262 * math.sin(a) - .020), .046, .040, PINE, s("h", x), **PK)
        for y, z in ((-.180, zt - .180 * math.sin(a) - .030), (.180, zt + .180 * math.sin(a) - .030)): [beam(b, (x + e * .120, y * 1.12, 0), (x + e * .016, y, z), .030, .024, PINE, s("l", x, y, e), up=Y, **PK) for e in (-1, 1)]; beam(b, (x - .080, y * 1.075, .24), (x + .080, y * 1.075, .24), .022, .034, PINE, s("t", x, y), **PK)
    R = rot("x", a); L, W, H = .92, .52, .095; q = PBuf(); crate(q, (0, 0, 0), L, W, H, s("tray"), 1, floor=5)
    for x in (-.152, .152): beam(q, (x, -W / 2 + .012, H / 2 + .010), (x, W / 2 - .012, H / 2 + .010), .010, H - .026, PINE, s("dv", x), **PK)
    for x0, x1, k in ((-L / 2 + .012, -.157, 0), (-.147, .147, 1), (.157, L / 2 - .012, 2)): straw_bed(q, x0 + .002, x1 - .002, -W / 2 + .014, W / 2 - .014, .0225, .022, s("sb", k))
    pile(q, s("to"), in_rect(-L / 2 + .012, -.157, -W / 2 + .012, W / 2 - .012, .026), (-.45, -.157, -.25, .25), 46, [("tomato", .0300, 1)], .044, .15, cone=.02, c=(-.3, 0), nseg=10)
    for i in range(16):                                                                       # carrots side by side, tips to the front
        x = -.128 + .0365 * (i % 8); r = .0145; y = .055 + .012 * (i % 3) if i < 8 else -.110 + .012 * (i % 3); fruit(q, (x, y - .100, .0435 + r), r, "carrot", s("ca", i), unit([g.normal(0, .05), 1, 0]), 10, True, 1., False)
    [carrots(q, s("cg", i), (-.10 + .066 * i, .135, .062), .11) for i in range(4)]
    for i, (x, y) in enumerate(((.232, -.155), (.375, -.150), (.232, .005), (.378, .010), (.235, .165), (.375, .165))): (cabbage if i % 2 else lettuce)(q, s("lt", i), (x, y, .050), .088)
    b.merge(q.xform(R, (0, 0, zt + .0004)))
    px, py = .0, .420                                                                         # umbrella behind the tray
    top = 2.51; umbrella(b, (px, py, top), .92, .30, s("um"), (YELLOW, CANVAS), 8, .035, pole=None); rod(b, (px, py, .035), (px, py, top), .0165, OILED, s("po"), 16)
    rnd(b, [(0, 0), (.190, 0), (.195, .010), (.190, .055), (.170, .070), (.045, .078), (.036, .120), (.036, .150), (.017, .156), (0, .156)], (px, py, 0), GIRON, s("ft"), 36); rod(b, (px + .030, py, .128), (px + .062, py, .128), .0055, BRASS, s("sc"), 10); block(b, (.008, .034, .012), (px + .064, py, .128), mat=BRASS, seed=s("wg"), r=.003, step=.03, amp=0.)
    beam(b, (-.385, .2055, zt - .045), (.385, .2055, zt - .045), .022, .040, PINE, s("bk"), **PK)
    n = R @ -Y; c = R @ A([0, -W / 2, .040]) + Z * zt; slate(b, c + n * .012, .110, .072, s("sl"), "carrot", 5, np.stack([X, R @ Z, n], 1), .010, .006); tube(b, [c + n * .011 + R @ A([-.045, 0, .044]), c + n * .003 + R @ A([0, 0, .052]), c + n * .011 + R @ A([.045, 0, .044])], .0016, ROPE, 6, s("sr")); bolt(b, c + R @ A([0, 0, .052]), n, .0045, seed)
    return res(b, [box_hull(-.47, .47, -.27, .27, 0, zt + .13), disc_hull(.195, 0, .16, 10, (px, py)), disc_hull(.02, .16, 2.12, 6, (px, py)), disc_hull(.93, 2.12, 2.20, 12, (px, py)), disc_hull(.45, 2.20, 2.50, 12, (px, py))], pivot=FLOOR, view=dict(MV, eye=1.55, fill=.74, az=-116), close=dict(at=(0, -.05, zt + .05), dist=1.12, az=-108, pitch=36), notes="Sloping produce tray on two saw-horses under a market umbrella in striped and plain cloth: tomatoes, carrots, cabbage and lettuce. The umbrella stands in its own iron foot; its edge is 2.10 m above the ground.")

@lean(.6)
def covered_trestle(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, hy, zt = .66, .34, .74
    top_boards(b, -hx, hx, -hy, hy, zt, .024, 4, s("t"), OILED)
    for e in (-1, 1): x = e * .46; beam(b, (x, -.30, zt - .046), (x, .30, zt - .046), .044, .044, OILED, s("cb", e), **TK); [beam(b, (x, k * .335, .0045), (x, k * .110, zt - .060), .040, .034, OILED, s("lg", e, k), up=X, **TK) for k in (-1, 1)]; beam(b, (x, -.262, .22), (x, .262, .22), .026, .040, OILED, s("cr", e), **TK)
    beam(b, (-.46, 0, .22), (.46, 0, .22), .036, .030, OILED, s("st"), **TK)
    sm = lambda v: v * v * (3 - 2 * v); box = lambda x, y, cx, cy, a, c, h: h * float(sm(np.clip((1.28 - abs(x - cx) / a) / .42, 0, 1)) * sm(np.clip((1.28 - abs(y - cy) / c) / .42, 0, 1))); dome = lambda x, y, cx, cy, r, h: h * float(max(0., 1 - ((x - cx) ** 2 + (y - cy) ** 2) / (1.25 * r) ** 2)) ** 1.7
    top = lambda x, y: zt + .006 + max(box(x, y, -.33, .02, .27, .22, .185), dome(x, y, .16, .03, .24, .235), dome(x, y, .46, -.06, .20, .125), box(x, y, .44, .14, .17, .13, .09))      # what is packed below shows as bulges
    r = .030; G = cover(b, hx + .030, hy + .030, top, .300, s("cv"), CANVAS, r, .0036, .020, 9, 69, 57, .055, .014)
    ix = [int(np.argmin(np.abs(G[:, G.shape[1] // 2, 0] - x))) for x in (-.33, .30)]; jy = int(np.argmin(np.abs(G[G.shape[0] // 2, :, 1] - .015)))
    stone = lambda p, k: (boulder(b, (p[0], p[1], .0005), (.085, .068, .066), LIME, s("sn", k)), [tube(b, A([[p[0] + (.088 * math.cos(t) if ax else 0), p[1] + (0 if ax else .071 * math.cos(t)), p[2] + .0560 * math.sin(t)] for t in np.linspace(-.85, np.pi + .85, 23)]), .0045, ROPE, 7, s("sr", k, ax)) for ax in (0, 1)])
    for k, i in enumerate(ix):                                                               # two ropes across, each tied to a stone on either side
        L_ = on_cloth(G, i, 0, .0065); y0, y1 = L_[0], L_[-1]; P = np.vstack([[y0 + A([0, -.012, -.10])], L_, [y1 + A([0, .012, -.10])]]); p0, p1 = A([y0[0], y0[1] - .035, .055]), A([y1[0], y1[1] + .035, .055]); P = np.vstack([[p0 + Z * .055], P, [p1 + Z * .055]]); tube(b, P, .0052, ROPE, 7, s("rp", k)); stone(p0, (k, 0)); stone(p1, (k, 1))
    L_ = on_cloth(G, jy, 1, .0075); P = np.vstack([[L_[0] + A([-.03, 0, -.14])], L_, [L_[-1] + A([.03, 0, -.14])]]); p0, p1 = A([P[0][0] - .02, P[0][1], .055]), A([P[-1][0] + .02, P[-1][1], .055]); tube(b, np.vstack([[p0 + Z * .055], P, [p1 + Z * .055]]), .0052, ROPE, 7, s("rl")); stone(p0, (2, 0)); stone(p1, (2, 1))
    return res(b, [box_hull(-hx - .06, hx + .06, -hy - .06, hy + .06, .28, zt + .02), box_hull(-.60, .62, -.24, .28, zt + .02, zt + .22), box_hull(-.50, .50, -.34, .34, 0, .28)], pivot=FLOOR, view=dict(MV, eye=1.35, fill=.72, az=-116), close=dict(at=(-.25, -.36, .74), dist=1.05, az=-116, pitch=24), notes="Trestle table closed for the night: one canvas over table and goods, which show only as bulges, held by three ropes with a stone at each end. The cloth ends 0.30 m above the ground; the goods below it are not modelled.")

HOODT = dict(p=(-.0195, 0, .98), y=.232)
@lean(.7)
def truck_hood(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); yp = HOODT["y"]; d = unit([-.026, 0, .20]); f = np.cross(Y, d)          # d runs up the rail, f points to the load side
    f = f if f[0] > 0 else -f
    for e in (-1, 1):                                                                         # clamp round each handle rail (0.036 x 0.050) and the pin of the hoops
        c = A([0, e * .2055, 0]); M = np.stack([f, Y, d], 1); [block(b, (.0065, .058, .052), c + f * k * .0300, M, GIRON, s("pl", e, k), r=.002, step=.04, amp=.0003, grime=.4) for k in (-1, 1)]; block(b, (.056, .0060, .052), c + Y * e * .0235, M, GIRON, s("sd", e), r=.002, step=.04, amp=.0003, grime=.4); block(b, (.056, .0045, .052), c - Y * e * .0225, M, LEATHER, s("ls", e), r=.001, step=.04, amp=.0003)
        [rod(b, c - f * .038 + d * z - Y * e * .025, c + f * .040 + d * z - Y * e * .025, .0032, IRON, s("cb", e, z), 8) for z in (-.014, .014)]; [bolt(b, c + f * .0332 + d * z - Y * e * .025, f, .0062, seed) for z in (-.014, .014)]; rod(b, (0, e * .228, 0), (0, e * (yp + .034), 0), .0055, IRON, s("pin", e), 10); rnd(b, [(0, 0), (.013, 0), (.014, .003), (.010, .010), (0, .011)], (0, e * (yp + .030), 0), BRASS, s("nut", e), 14, axis=Y * e)
    R, w = .455, yp + .004; r = .070; th = np.radians((100., 60., 22.)); off = (.0030, .0125, .0220)
    def sect(a, R_, w_, m=33, start=.0):
        """One hoop: up one side, across, down the other; a = angle above the load side."""
        L1 = R_ - r; e = A([math.cos(a), 0, math.sin(a)]); q = np.linspace(0, np.pi / 2, 7)[1:-1]; P = [e * L1 * t - Y * w_ for t in np.linspace(start, 1, 8)] + [e * (L1 + r * math.sin(t)) - Y * (w_ - r + r * math.cos(t)) for t in q] + [e * (R_ + .012 * math.sin(np.pi * u)) + Y * (-(w_ - r) + 2 * (w_ - r) * u) for u in np.linspace(0, 1, 11)] + [e * (L1 + r * math.cos(t)) + Y * (w_ - r + r * math.sin(t)) for t in q] + [e * L1 * t + Y * w_ for t in np.linspace(1, start, 8)]; return A(P)
    for a, o in zip(th, off): P = sect(a, R, w + o - .004); tube(b, P, .0055, GIRON, 9, s("hoop", o), grime=.4); [lathe(b, [(.0052, -.0032), (.0135, -.0032), (.0135, .0032), (.0052, .0032)], (0, e * (w + o - .004), 0), Y, 16, GIRON, s("eye", o, e)) for e in (-1, 1)]
    aa = np.linspace(th[0], th[2], 21); G = []                                                 # cloth over the three hoops, hollow between them
    for a in aa: k = abs(math.sin((a - th[0]) / (th[1] - th[0]) * np.pi)); S = sect(a, R + .0075, w + .0265, start=.30); e = A([math.cos(a), 0, math.sin(a)]); n_ = len(S); hol = .020 * k * np.interp(np.arange(n_), [0, 9, n_ - 10, n_ - 1], [.4, 1, 1, .4]); G.append(S - nrm_rows(S - e * .24) * hol[:, None])
    G = A(G); cloth(b, np.swapaxes(G, 0, 1), YELLOW, s("cl"), .0030, up=Z); E = G[-1][6:-6]; oo = X; valance(b, E, .075, YELLOW, s("va"), oo, .10, .025, .004, 4, .012, .002, float(np.linalg.norm(np.diff(G[-1][:7], axis=0), axis=1).sum()))
    for i, m in ((0, "b"), (-1, "f")): S = G[i]; tube(b, S - nrm_rows(S - Z * .2) * .002, .0038, ROPE, 6, s("hem", m))
    B0 = G[0][np.abs(G[0][:, 1]) < .172]; B0 = B0[B0[:, 2] > .3]; P = [B0 + A([-.006, 0, 0]) - Z * (.20 * v) + X * (.006 * np.sin(B0[:, 1] * 55) * v)[:, None] for v in np.linspace(0, 1, 6)]; cloth(b, np.stack(P, 1), YELLOW, s("bk"), .0030, up=-X)                  # short back curtain
    return res(b, [box_hull(-.09, .20, -yp - .03, yp + .03, .30, .48), box_hull(.10, .46, -yp - .03, yp + .03, .10, .42), box_hull(-.045, .045, -yp - .035, -.18, -.035, .035), box_hull(-.045, .045, .18, yp + .035, -.035, .035)], pivot="middle between the two pins, on the handle rails 0.98 m above the ground", view=dict(MV, **small(.20, 60, .88, up=.32, az=-52)), close=dict(at=(.02, -yp, .10), dist=.62, az=-58, pitch=14), connections=[("rail_clamp_left", (0, -.2055, 0), tuple(np.round(d, 4))), ("rail_clamp_right", (0, .2055, 0), tuple(np.round(d, 4)))], notes="Folding rain hood for the hand truck ORRA-0901: three hoops on two clamps, striped cloth with a scalloped front edge and a short back curtain. Put it at (-0.0195, 0, 0.98) m on the hand truck; +X is the load side. It covers a load up to about 0.95 m high.")
