"""ORRA-1361 to 1370, V3: what the whole town shares on the market."""
from food_base import *
TKL = {**TK, "step": .4}
GV = dict(MV, eye=1.60, fill=.70, az=-118)
def bushel(b, c, R, H, seed, M=None, t=(0, 0, 0), mat=PINE):
    """Round splint basket: upright strips over and under three hoops, bent rim, two wire grips."""
    q = PBuf(); n = 22; f = lambda z: R * (.80 + .20 * z / H); lathe(q, [(f(0) - .004, .006), (f(0), 0), (f(H), H - .004), (f(H) - .004, H - .004)], n=n * 3, mat=mat, seed=seed, grime=.45, along=True, rfn=lambda th, r: r - .0030 * (np.abs((th * n / (2 * np.pi)) % 1 - .5) > .36))
    rnd(q, [(0, .004), (f(0) - .003, .004), (f(0) - .003, .010), (0, .010)], (0, 0, 0), mat, seed, 28)
    for z, w in ((H * .24, .012), (H * .60, .012), (H - .010, .018)): lathe(q, [(f(z - w / 2) - .001, z - w / 2), (f(z - w / 2) + .0042, z - w / 2), (f(z + w / 2) + .0042, z + w / 2), (f(z + w / 2) - .001, z + w / 2)], n=34, mat=mat, seed=key_seed(seed, z), grime=.4)
    lathe(q, [(f(H) - .0085, H - .019), (f(H) - .0035, H - .019), (f(H) - .0035, H - .001), (f(H) - .0085, H - .001)], n=34, mat=mat, seed=key_seed(seed, "in"), grime=.4)
    for e in (-1, 1): x = f(H) + .004; tube(q, path(0, [(e * (x - .0085), -.045, H - .008), (e * (x + .012), -.043, H - .014), (e * (x + .034), -.030, H - .042), (e * (x + .034), .030, H - .042), (e * (x + .012), .043, H - .014), (e * (x - .0085), .045, H - .008)], 0, 15), .0028, IRON, 7, key_seed(seed, "g", e))
    return b.merge(q.xform(np.eye(3) if M is None else M, A(c, float) + A(t, float)))
def leaf_rows(b, xs, ys, z, kinds, r, seed):
    """Heads of cabbage and lettuce in rows."""
    for i, x in enumerate(xs):
        for j, y in enumerate(ys): {"cabbage": cabbage, "lettuce": lettuce}[kinds[(i + j) % len(kinds)]](b, key_seed(seed, i, j), (x, y, z), r)
def roots_bed(b, x0, x1, y, z, kind, r, n, seed, layers=1, top=True):
    """Long roots side by side, stalk end to +Y, tips to the front."""
    g = np.random.default_rng(seed)
    for l in range(layers):
        m = n - l
        for i in range(m): x = x0 + (i + .5 + .5 * l) * (x1 - x0) / n; fruit(b, (x, y + g.normal(0, .006) + .012 * l, z + r * (1 + 1.72 * l)), r * g.uniform(.94, 1.03), kind, key_seed(seed, l, i), unit([g.normal(0, .045), 1, 0]), 10, top and l == layers - 1, 1., False)

@many(.6)
def terrace(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); a = .24; TI = ((.545, .395), (.225, .705)); L, W, H = .735, .31, .105; X_ = (-1.17, -.39, .39, 1.17); top = 1.03
    for x in X_:                                                                              # four frames of angle iron, open to both sides
        for g in (-1, 1): ang(b, (x, g * .690, .010), (x, g * .690, .335), s("f", x, g), .036, .036, X); ang(b, (x, g * .690, .325), (x, g * .045, .325 + .645 * 1.08), s("sl", x, g), .036, .008, X); block(b, (.085, .085, .010), (x, g * .690, .005), mat=GIRON, seed=s("ft", x, g), r=.002, step=.05, amp=.0002); bolt(b, (x + .026, g * .690 + g * .026, .010), Z, .007, seed)
        ang(b, (x, -.690, .120), (x, .690, .120), s("lo", x), .030, .030); ang(b, (x, 0, .120), (x, 0, top - .02), s("mid", x), .034, .034, X)
        for g in (-1, 1):
            for y, z in TI: ang(b, (x, g * (y - .155), z + .155 * math.tan(a) - .014), (x, g * (y + .167), z - .167 * math.tan(a) - .014), s("ti", x, g, y), .028, .010); ang(b, (x, g * (y - .150), z + .155 * math.tan(a) - .018), (x, 0, z + .155 * math.tan(a) - .018), s("tk", x, g, y), .024, .008)
    for g in (-1, 1):                                                                         # long rails with a stop lip in front of each row
        for y, z in TI: yo, zo = y + .170, z - .170 * math.tan(a); ang(b, (-1.20, g * yo, zo + .012), (1.20, g * yo, zo + .012), s("lp", g, y), .008, .050); ang(b, (-1.20, g * (y - .150), z + .150 * math.tan(a) - .006), (1.20, g * (y - .150), z + .150 * math.tan(a) - .006), s("bk", g, y), .030, .008); riv_line(b, (-1.17, g * (yo + .0045), zo + .012), (1.17, g * (yo + .0045), zo + .012), Y * g, s("rv", g, y), .39)
        ang(b, (-1.17, g * .690, .120), (1.17, g * .690, .120), s("lg", g), .030, .030)
    top_boards(b, -1.22, 1.22, -.105, .105, top, .022, 2, s("tb"), OILED)
    fills = [[("squash", .070), None, ("turnip", .042), ("apple", .039), ("pear", .036), ("tomato", .034)], [("potato", .037), ("beet", .040), ("onion", .038), ("greenapple", .039), ("carrot", .017), ("quince", .038)]]
    for g_, g in enumerate((-1, 1)):
        for t_, (y, z) in enumerate(TI):
            for i, x in enumerate((-.78, 0, .78)):
                q = PBuf(); k = s("c", g, t_, i); crate(q, (0, 0, 0), L, W, H, k, 1, floor=3); bed = straw_bed(q, -L / 2 + .013, L / 2 - .013, -W / 2 + .013, W / 2 - .013, .0225, .028, k); f = fills[g_][t_ * 3 + i]; zf = .0225 + .0275; bx = (-L / 2 + .013, L / 2 - .013, -W / 2 + .013, W / 2 - .013)
                if f is None: leaf_rows(q, (-.265, -.088, .088, .265), (-.072, .072), zf - .018, ("cabbage", "lettuce"), .096, k)
                elif f[0] == "carrot": roots_bed(q, bx[0] + .02, bx[1] - .02, -.115, zf, "carrot", f[1], 17, k, 2); [carrots(q, key_seed(k, j), (-.27 + .108 * j, .112, zf + .012), .10) for j in range(6)]
                else: r = f[1]; n = {"squash": 11}.get(f[0], int(.70 * .28 / (r * r * 4.3)) + 3); pile(q, k, in_rect(*bx, .028), bx, n, [(f[0], r, 1)], zf, H + r * 1.5, nseg=8 if f[0] != "squash" else 18, lie=.8)
                R = rot("x", a) if g < 0 else rot("z", np.pi) @ rot("x", a); b.merge(q.xform(R, (x, g * y, z)))
    for i, x in enumerate((-.92, .92)): punnets = [punnet(b, (x + dx, 0, top), .120, .070, s("pn", i, dx)) for dx in (-.135, 0, .135)]; [pile(b, s("pf", i, j), in_rect(-.054, .054, -.054, .054), (-.054, .054, -.054, .054), 14, [(("plum", "fig")[(i + j) % 2], .0180, 1)], .008, .10, cone=.25, nseg=8, t=(x + dx, 0, top)) for j, dx in enumerate((-.135, 0, .135))]
    for x in (-1.17, 1.17): beam(b, (x, 0, top - .02), (x, 0, 2.30), .036, .036, GIRON, s("po", x), up=X, **KG); strut(b, [(x, 0, 2.02), (x - math.copysign(.05, x), 0, 2.17), (x - math.copysign(.22, x), 0, 2.27)], .0075, s("br", x)); rnd(b, [(0, 0), (.022, 0), (.026, .010), (.014, .022), (.018, .040), (0, .052)], (x, 0, 2.298), GIRON, s("fi", x), 16)
    ang(b, (-1.17, 0, 2.285), (1.17, 0, 2.285), s("lb"), .036, .036); lamps = []
    for x in (-.52, .52): rod(b, (x, 0, 2.268), (x, 0, 2.13), .0065, GIRON, s("lr", x), 10); lampshade(b, (x, 0, 2.135), (0, 0, -1), .170, .10, s("la", x)); lamps.append((x, 0, 2.02))
    for i, (x, kd, n) in enumerate(((-.42, "squash", 6), (0, "carrot", 3), (.42, "apple", 5))):   # price slates on the ridge, for both sides
        for g in (-1, 1): R = np.stack([X * -g, unit([0, -g * .22, 1]), unit([0, g, .22])], 1); slate(b, (x * -g if g > 0 else x, g * .040, top + .085), .150, .125, s("sl", i, g), kd if g < 0 else ("onion", "pear", "apple")[i], n + (g > 0), R)
        beam(b, (x - .06, 0, top + .010), (x + .06, 0, top + .010), .075, .018, OILED, s("sf", i), **OK)
    return res(b, [box_hull(-1.22, 1.22, -.74, .74, 0, .42), box_hull(-1.22, 1.22, -.42, .42, .42, .86), box_hull(-1.22, 1.22, -.11, .11, .86, top + .17), box_hull(-1.20, 1.20, -.03, .03, top + .17, 2.34), box_hull(-.72, .72, -.17, .17, 2.0, 2.15)], pivot=FLOOR, view=GV, close=dict(at=(-.35, -.42, .66), dist=1.55, az=-112, pitch=28), connections=[(f"lamp_{i + 1}", p, (0, 0, -1)) for i, p in enumerate(lamps)], notes="Communal produce stand of green angle iron, open to both sides: twelve crates lie loosely on two sloping rows a side, soft fruit in splint punnets on the ridge, price slates to the front and the back, two enamel lamps above.")

def cran(b, c, R, H, seed, M=None, t=(0, 0, 0), n=11, r=.0120):
    """Herring basket: straight round wicker with two rope grips. Returns nothing; the rim lies at H + 0.01."""
    q = PBuf(); a = np.linspace(0, 2 * np.pi, 91)[:-1]; weave_form(q, np.stack([R * np.cos(a), R * np.sin(a)], 1), lambda u: .90 + .10 * u ** .7, H, seed, n, r, step=2.05)
    for e in (-1, 1): d = A([0, e, 0.]); tube(q, path(0, [d * (R - .006) + X * -.055 + Z * (H - .055), d * (R + .022) + X * -.055 + Z * (H - .050), d * (R + .040) + X * -.030 + Z * (H - .095), d * (R + .040) + X * .030 + Z * (H - .095), d * (R + .022) + X * .055 + Z * (H - .050), d * (R - .006) + X * .055 + Z * (H - .055)], 0, 19), .0078, ROPE, 8, key_seed(seed, "g", e))
    return b.merge(q.xform(np.eye(3) if M is None else M, A(c, float) + A(t, float)))
def ice_round(b, R, z, h, dome, seed):
    """Round bed of crushed ice in a basket; returns its height function."""
    rnd(b, [(0, z), (R, z), (R, z + h * .75), (R * .93, z + h), (R * .6, z + h + dome * .60), (R * .3, z + h + dome * .92), (0, z + h + dome)], (0, 0, 0), ICE, seed, 30, grime=.1); return lambda x, y: z + float(np.interp(math.hypot(x, y) / R, [0, .3, .6, .93, 1.], [h + dome, h + dome * .92, h + dome * .60, h, h * .75]))
def cran_fish(q, R, z, seed, n=6, kinds=(0, 2, 0)):
    """Ice and fish on top of a full basket: a layer across, heads to both sides, and one or two over it."""
    g = np.random.default_rng(seed); ice = ice_round(q, R * .90, z - .05, .05, .020, seed)
    for i in range(n): y = (i - (n - 1) / 2) * R * 1.50 / n; h = math.sqrt(max((R * .86) ** 2 - (abs(y) + .02) ** 2, .01)); e = 1 if i % 2 else -1; L = min(2 * h / 1.14, .33); k = kinds[i % len(kinds)]; L = min(L, .24) if k == 2 else L; lay_fish(q, ice, -e * h * .98, y, g.normal(0, .06) + (0 if e > 0 else np.pi), L, k, key_seed(seed, i), 0., 12, 8)
    up = lambda x, y: ice(x, y) + .0185; lay_fish(q, up, -R * .62, -R * .30, .50, .285, 0, key_seed(seed, "u"), 0., 12, 8)
@lean(.6)
def cran_stack(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); R, H = .235, .34; hx, hy, zd = .80, .60, .148
    for y in (-.50, 0, .50): beam(b, (-hx, y, .050), (hx, y, .050), .085, .100, TIMBER, s("ru", y), **TM)          # drained skid
    for i in range(10): x = -hx + .070 + i * (2 * hx - .14) / 9; beam(b, (x, -hy, .1235), (x, hy, .1235), .128, .048, TIMBER, s("dk", i), **TM); nails(b, [(x + dx, y, zd) for y in (-.50, 0, .50) for dx in (-.03, .03)], Z, .0045, s("na", i), IRON)
    yb = .295; Xs = (-.525, 0, .525)
    for i, x in enumerate(Xs): q = PBuf(); cran(q, (0, 0, 0), R, H, s("lo", i)); cran_fish(q, R, H - .055, s("lf", i), 5); b.merge(q.xform(rot("z", (.06, -.04, .10)[i]), (x, yb, zd)))
    z1 = zd + H + .024; [beam(b, (-.78, yb + e * .115, z1 + .014), (.78, yb + e * .115, z1 + .014), .150, .028, TIMBER, s("pl", e), **TM) for e in (-1, 1)]; z2 = z1 + .028          # two planks over the rims carry the upper baskets
    q = PBuf(); cran(q, (0, 0, 0), R, H, s("up")); cran_fish(q, R, H - .012, s("uf"), 6, (0, 0, 2)); b.merge(q.xform(rot("z", -.08), (.285, yb, z2)))
    q = PBuf(); cran(q, (0, 0, 0), R, H, s("up2")); th = np.linspace(0, 2 * np.pi, 61)                    # one basket with a cover tied down under the rim
    G = A([[((rr + (.006 * math.sin(9 * t) if k > 3 else 0)) * math.cos(t), (rr + (.006 * math.sin(9 * t) if k > 3 else 0)) * math.sin(t), z) for k, (rr, z) in enumerate(((.004, H + .030), (R * .5, H + .028), (R * .92, H + .024), (R + .018, H + .012), (R + .024, H - .020), (R + .016, H - .052), (R + .034, H - .100)))] for t in th]); cloth(q, G, WAXED, s("cv"), .0030); tube(q, np.stack([(R + .0225) * np.cos(th[:-1]), (R + .0225) * np.sin(th[:-1]), 0 * th[:-1] + H - .052], 1), .0050, ROPE, 7, s("cr"), closed=True); tube(q, path(0, [(.03, -R - .024, H - .052), (.05, -R - .036, H - .085), (.045, -R - .040, H - .135)], 0, 9), .0045, ROPE, 7, s("ce")); b.merge(q.xform(rot("z", .1), (-.270, yb, z2)))
    q = PBuf(); cran(q, (0, 0, 0), R, H, s("fr")); cran_fish(q, R, H - .010, s("ff"), 6, (0, 2, 0)); b.merge(q.xform(rot("z", .15), (-.42, -.315, zd)))
    a = .62; q = PBuf(); cran(q, (0, 0, 0), R, H, s("ti")); cran_fish(q, R, H - .012, s("tf"), 6, (2, 0, 0)); M = rot("z", -.20) @ rot("x", a); y0 = -.330; b.merge(q.xform(M, A([.33, y0 + .115, zd + R * .90 * math.sin(a) + .0055])))                          # one leans forward on a block, to show the catch
    beam(b, (.12, y0 + .215, zd + .055), (.56, y0 + .130, zd + .055), .110, .110, TIMBER, s("bl"), **TM)
    for x in (-.45, .45): tube(b, path(0, [(x - .10, -hy + .010, .062), (x - .09, -hy - .050, .055), (x, -hy - .085, .045), (x + .09, -hy - .050, .055), (x + .10, -hy + .010, .062)], 0, 17), .0105, ROPE, 9, s("dr", x)); [beam(b, (x + e * .10, -hy + .004, .062), (x + e * .10, -hy + .004, .1), .040, .010, IRON, s("dp", x, e), up=Y, **IP) for e in (-1, 1)]
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, zd), box_hull(-.78, .78, yb - .25, yb + .25, zd, z2), box_hull(-.52, .54, yb - .25, yb + .25, z2, z2 + H + .03), disc_hull(R + .03, zd, zd + H, 10, (-.42, -.315)), box_hull(.08, .60, -.62, -.05, zd, zd + .36)], pivot=FLOOR, view=dict(GV, eye=1.55), close=dict(at=(.10, -.22, .52), dist=1.45, az=-112, pitch=34), notes="Seven round herring baskets on a drained timber skid: three below, two on planks across their rims, one of them under a tied cover; in front an open one and one tipped forward on a block. Fish lie on crushed ice.")

PSC = dict(p=(0, .395, 1.235), x0=-.120)
@lean(.7)
def platform_scale(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, y0, y1, zt = .48, -.46, .30, .170; px, py, pz = PSC["p"]
    for y in (y0 + .035, y1 + .160): beam(b, (-hx, y, .060), (hx, y, .060), .070, .085, OILED, s("sl", y), **TM)          # frame on four little wheels
    for x in (-hx + .035, hx - .035): beam(b, (x, y0, .060), (x, y1 + .195, .060), .070, .084, OILED, s("sb", x), **TM); [iron_wheel(b, (x * 1.10, y, .045), .045, .026, s("w", x, y), 5, X, GIRON, .014, .005) for y in (y0 + .10, y1 + .10)]; [rod(b, (x * .98, y, .045), (x * 1.14, y, .045), .0085, IRON, s("ax", x, y), 9) for y in (y0 + .10, y1 + .10)]
    top_boards(b, -hx + .012, hx - .012, y0 + .012, y1, zt, .030, 6, s("pf"), OILED); [beam(b, (-hx + .004, y, zt - .015), (hx - .004, y, zt - .015), .008, .040, GIRON, s("e", y), **KG) for y in (y0 + .006, y1 + .006)]; [beam(b, (e * (hx - .006), y0 + .004, zt - .015), (e * (hx - .006), y1 + .008, zt - .015), .008, .040, GIRON, s("ee", e), **KG) for e in (-1, 1)]
    nails(b, [(x, y, zt) for x in (-.36, 0, .36) for y in np.linspace(y0 + .07, y1 - .05, 6)], Z, .0055, s("na"), IRON); [block(b, (.05, .05, .044), (x, y, .122), mat=IRON, seed=s("kn", x, y), **IRF) for x in (-hx + .06, hx - .06) for y in (y0 + .06, y1 - .06)]          # four knife-edge blocks carry the platform
    ys = py + .045                                                                            # column: a boarded case with an iron fork on top
    for e in (-1, 1): beam(b, (e * .075, ys, .100), (e * .066, ys, pz - .13), .028, .150, OILED, s("cs", e), up=Y, **TK)
    boards(b, (-.075, ys - .060, .105), (.075, ys - .060, .105), Z, pz - .235, s("cf"), OILED, (.07, .08), .018); boards(b, (-.075, ys + .060, .105), (.075, ys + .060, .105), Z, pz - .235, s("cb"), OILED, (.07, .08), .018); slab(b, superell(.088, .100, 6., 28), (A([0, ys, pz - .108]), X3), .024, OILED, s("cap"), r=.006)
    for e in (-1, 1): beam(b, (px, py + e * .024, pz - .110), (px, py + e * .024, pz + .022), .034, .008, GIRON, s("fk", e), up=Y, **KG)
    block(b, (.090, .090, .012), (px, py + .010, pz - .104), mat=GIRON, seed=s("fb"), r=.003, step=.05, amp=.0002); rod(b, (px, py - .033, pz), (px, py + .033, pz), .0050, IRON, s("pin"), 10); [bolt(b, (e * .034, py + .010 + g * .034, pz - .098), Z, .0055, seed) for e in (-1, 1) for g in (-1, 1)]
    strut(b, [(.080, ys, pz - .150), (.300, py + .02, pz - .125), (.380, py, pz - .070), (.380, py, pz - .036)], .0085, s("ga")); loop(b, (.380, py, pz), .036, .0050, X, GIRON, s("gl"), 26, 8)       # guide ring limits the swing of the arm
    for e in (-1, 1): strut(b, [(e * .30, y1 + .160, .100), (e * .25, y1 + .175, .30), (e * .095, ys + .005, .62)], .0105, s("st", e))
    rod(b, (-.24, ys + .115, .88), (.24, ys + .115, .88), .0135, OILED, s("ph"), 16); [strut(b, [(e * .080, ys + .02, .86), (e * .100, ys + .075, .87), (e * .150, ys + .115, .88)], .0080, s("pb", e)) for e in (-1, 1)]          # push bar
    rack = A([0, ys - .115, .60]); slab(b, [(-.150, -.055), (.150, -.055), (.150, .045), (-.150, .045)], (rack, X3), .018, OILED, s("rk")); [beam(b, rack + A([e * .11, .040, -.016]), rack + A([e * .055, .050, -.120]), .018, .020, OILED, s("rb", e), up=X, **OK) for e in (-1, 1)]; [weight(b, rack + A([x, -.008, 0]), r, s("we", x)) for x, r in ((-.112, .026), (-.045, .024), (.012, .020), (.060, .017), (.098, .014))]
    slate(b, (0, ys - .0705, .905), .105, .135, s("sl"), "sack", 5, XZY, .012, .006)
    return res(b, [box_hull(-hx, hx, y0, y1 + .195, 0, zt), box_hull(-.10, .10, ys - .07, ys + .075, zt, pz + .03), box_hull(-.15, .15, ys - .17, ys - .07, .58, .66)], pivot=FLOOR, view=dict(GV, eye=1.50, az=-122), close=dict(at=(.12, py, pz - .06), dist=1.05, az=-116, pitch=12), connections=[("arm_pivot", PSC["p"], (0, -1, 0)), ("load_plate", (0, (y0 + y1) / 2, zt), (0, 0, 1))], notes="Platform scale for sacks and crates: board floor 0.93 x 0.75 m, 0.17 m high, on an oak frame with small iron wheels, boarded column with weights and slate, push bar behind. The arm is a separate mesh with its origin on the pin (arm_pivot).")
@lean(.8)
def platform_arm(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); x0 = PSC["x0"]; sweep(b, [(x0 - .015, 0, 0), (x0 + .02, 0, 0), (0, 0, .002), (.10, 0, .002), (.58, 0, 0), (.60, 0, 0)], Y, Z, [.014, .018, .022, .018, .012, .012], [.022, .030, .046, .034, .024, .020], OILED, s("a"), 10, 6.)
    beam(b, (.050, 0, .0195), (.575, 0, .0155), .0100, .0040, BRASS, s("sc"), **IP); [beam(b, (x, 0, .0208 - (x - .05) * .0076), (x, 0, .0255 - (x - .05) * .0076), .0022, .0098 if k % 5 else .0140, BRASS, s("n", k), up=Y, **IP) for k, x in enumerate(np.linspace(.070, .560, 21))]
    [lathe(b, [(.0055, -.0125), (.0150, -.0125), (.0150, .0125), (.0055, .0125)], (x, 0, 0), Y, 20, BRASS, s("bs", x)) for x in (0, x0)]
    rod(b, (x0, 0, -.012), (x0, 0, -1.02), .0055, IRON, s("dr"), 9); beam(b, (x0, 0, -.040), (x0, 0, -.012), .012, .012, IRON, s("dl"), up=X, **IP)          # draw rod down to the levers under the platform
    xe = .590; loop(b, (xe, 0, -.020), .0130, .0026, Y, BRASS, s("el"), 20, 7); tube(b, path(0, [(xe, 0, -.031), (xe, 0, -.060), (xe, 0, -.150)], 0, 6), .0030, BRASS, 8, s("er")); rnd(b, [(0, -.152), (.046, -.152), (.050, -.147), (.046, -.143), (0, -.143)], (xe, 0, 0), BRASS, s("pl"), 30); [lathe(b, [(.0045, z), (r, z), (r + .001, z + .003), (r + .001, z + .017), (r, z + .020), (.0045, z + .020)], (xe, 0, 0), Z, 26, mt, s("wt", z)) for z, r, mt in ((-.1428, .040, IRON), (-.1226, .034, BRASS))]
    xp = .285; zt = .0225 - (xp - .05) * .0076; loop(b, (xp, 0, -.004), .0275, .0030, X, BRASS, s("pp"), 26, 7); rnd(b, [(0, -.092), (.006, -.090), (.020, -.080), (.024, -.066), (.018, -.050), (.008, -.040), (.006, -.0315), (0, -.031)], (xp, 0, 0), BRASS, s("po"), 26)
    return res(b, [box_hull(x0 - .015, .60, -.012, .012, -.02, .028), disc_hull(.05, -.152, -.10, 10, (xe, 0)), disc_hull(.024, -.092, -.03, 8, (xp, 0)), box_hull(x0 - .006, x0 + .006, -.006, .006, -1.02, -.02)], pivot="on the pin of the column; it swings round the Y axis", view=dict(MV, **hung(-.03, 70, .80, .18, az=-108)), close=dict(at=(.30, 0, -.02), dist=.70, az=-104, pitch=16), notes="Arm of the platform scale: notched brass rule, sliding weight, plate with two weights at the end, draw rod down to the platform. Level at 0 degrees; 1.5 degrees either way are free inside the guide ring.")

@many(.6)
def basket_rack(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); X_ = (-1.04, 0, 1.04); xs = (-.78, -.265, .265, .78); R, H = .205, .200; k = 0
    kinds = (("apple", .0385), ("potato", .0370), ("quince", .0385), ("onion", .0370), ("pear", .0355), ("tomato", .0340), ("greenapple", .0385), ("plum", .0240)); rails = []
    for y, z, tl in ((-.255, .175, .50), (-.075, .665, .55)):                                  # two rows; every basket hangs tilted in its own ring
        M = rot("x", tl); rr = R * .945 + .012; u = A([0, y, z]) + M @ A([0, 0, H * .72 + .010]); fr, bk = u - M @ Y * rr, u + M @ Y * rr; rails.append((fr, bk))
        for x in xs:
            q = PBuf(); bushel(q, (0, 0, 0), R, H, s("b", k)); rnd(q, [(0, H - .085), (R * .915 - .010, H - .085), (R * .915 - .010, H - .075), (0, H - .070)], (0, 0, 0), STRAW, s("sb", k), 24); kd, r = kinds[k]
            pile(q, s("p", k), in_oval(R - .012, R - .012), (-R, R, -R, R), int(25 * (.037 / r) ** 1.4), [(kd, r, 1)], H - .070, H + .12, cone=.42, nseg=8, lie=.8); b.merge(q.xform(M, (x, y, z)))
            a = np.linspace(0, 2 * np.pi, 33)[:-1]; tube(b, A([u + X * x + M @ A([rr * math.cos(t), rr * math.sin(t), 0]) for t in a]), .0062, GIRON, 8, s("rg", k), closed=True); k += 1
        for p, e in ((fr, -1), (bk, 1)): c = p + M @ A([0, e * .010, -.012]); beam(b, c - X * 1.055, c + X * 1.055, .030, .010, GIRON, s("ra", y, e), up=M @ Z, **KG); [bolt(b, c + X * (x + dx) + M @ Z * .005, M @ Z, .0050, seed) for x in xs for dx in (-.03, .03)]
    (f0, b0), (f1, b1) = rails
    for x in X_:                                                                              # bowed green iron sides
        P = [(x, -.600, .010), (x, -.565, .100), (x, f0[1] - .018, f0[2] - .018), (x, (f0[1] + f1[1]) / 2 - .035, (f0[2] + f1[2]) / 2), (x, f1[1] - .018, f1[2] - .018), (x, f1[1] + .10, f1[2] + .24), (x, .10, 1.015), (x, .34, 1.030)]; strut(b, P, .0130, s("bow", x), n=36, seg=10); beam(b, (x, .355, 0), (x, .355, 1.62), .034, .014, GIRON, s("bk", x), up=X, **KG)
        for c in (b0, b1): t = c[2] - .022; yf = np.interp(t, [p[2] for p in P], [p[1] for p in P]); ang(b, (x, yf, t), (x, .355, t), s("ti", x, t), .012, .030)
        ang(b, (x, -.565, .100), (x, .355, .100), s("lo", x), .012, .030); curl(b, [(x, .355, 1.60), (x, .345, 1.68), (x, .285, 1.705), (x, .245, 1.665), (x, .275, 1.630), (x, .300, 1.650)], .0100, s("cu", x), GIRON, 20, .7); [rnd(b, [(0, 0), (.032, 0), (.032, .008), (.018, .014), (.014, .022), (0, .022)], (x, y, 0), GIRON, s("ft", x, y), 18) for y in (-.602, .355)]
    top_boards(b, -1.06, 1.06, .075, .345, 1.064, .020, 2, s("sh"), OILED); ang(b, (-1.06, .074, 1.072), (1.06, .074, 1.072), s("lip"), .006, .036); ang(b, (-1.04, .355, .100), (1.04, .355, .100), s("lb"), .012, .030); ang(b, (-1.04, .355, 1.560), (1.04, .355, 1.560), s("tb"), .012, .034); ang(b, (-1.04, -.565, .100), (1.04, -.565, .100), s("lf"), .012, .030)
    beam(b, (-1.04, .366, .12), (-.02, .366, 1.52), .006, .026, GIRON, s("d1"), up=Y, **KG); beam(b, (1.04, .366, .12), (.02, .366, 1.52), .006, .026, GIRON, s("d2"), up=Y, **KG)
    for i in range(9):                                                                        # splint punnets on the top shelf
        x = -.90 + i * .225; punnet(b, (x, .215 - .012 * (i % 2), 1.064), .132, .078, s("pn", i), .06 * (-1) ** i); kd, r = (("plum", .0180), ("fig", .0195), ("tomato", .0160), ("greenapple", .0180))[i % 4]; pile(b, s("pp", i), in_rect(-.058, .058, -.058, .058), (-.058, .058, -.058, .058), 14, [(kd, r, 1)], .030, .125, cone=.30, nseg=8, t=(x, .215 - .012 * (i % 2), 1.064), lie=.5)
    for i, (x, kd, n) in enumerate(((-.78, "apple", 4), (-.265, "onion", 2), (.265, "pear", 6), (.78, "carrot", 3))):          # price slates on the rail above
        c = A([x, .340, 1.440]); slate(b, c, .150, .125, s("sl", i), kd, n); [tube(b, [c + A([e * .055, .004, .078]), (x + e * .055, .3465, 1.548), (x + e * .055, .352, 1.579), (x + e * .055, .3630, 1.572)], .0020, ROPE, 6, s("sr", i, e)) for e in (-1, 1)]
    return res(b, [box_hull(-1.07, 1.07, -.62, .37, 0, .52), box_hull(-1.07, 1.07, -.42, .37, .52, 1.02), box_hull(-1.07, 1.07, .07, .37, 1.02, 1.16), box_hull(-1.05, 1.05, .33, .37, 1.16, 1.70)], pivot=FLOOR, view=dict(GV, eye=1.50), close=dict(at=(-.40, -.22, .86), dist=1.45, az=-108, pitch=22), notes="Fruit stand of bowed green iron: eight round splint baskets hang tilted in iron rings, nine punnets of soft fruit on the shelf above, four price slates. The stand is meant to back onto a wall or a second one.")

@many(.6)
def root_hamper(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, hy, zd = .60, .375, .250; g = np.random.default_rng(seed)
    for e in (-1, 1): beam(b, (-hx, e * (hy - .045), zd - .052), (hx, e * (hy - .045), zd - .052), .060, .060, OILED, s("fr", e), **TM)
    for x in (-hx + .035, 0, hx - .035): beam(b, (x, -hy + .075, zd - .052), (x, hy - .075, zd - .052), .060, .058, OILED, s("cr", x), **TM)
    top_boards(b, -hx, hx, -hy, hy, zd, .022, 5, s("dk"), OILED); [beam(b, (-hx, e * (hy + .003), zd - .011), (hx, e * (hy + .003), zd - .011), .006, .034, GIRON, s("ed", e), **KG) for e in (-1, 1)]
    for y in (-1, 1):                                                                         # two big wheels on an axle, two castors behind
        iron_wheel(b, (-.36, y * (hy + .040), .165), .165, .038, s("w", y), 7, Y, GIRON, .026, .0075); beam(b, (-.36, y * (hy - .045), .165 - .02), (-.36, y * (hy - .045), zd - .080), .060, .030, IRON, s("br", y), up=X, **IP); castor(b, (.46, y * (hy - .075), .115), s("c", y), .048, .4 * y); block(b, (.10, .10, .062), (.46, y * (hy - .075), .143), mat=OILED, seed=s("cb", y), **TM)
    rod(b, (-.36, -hy - .072, .165), (-.36, hy + .072, .165), .0125, IRON, s("ax"), 12)
    for y in (-1, 1): strut(b, [(hx - .10, y * (hy - .045), zd - .070), (hx + .030, y * (hy - .045), zd - .060), (hx + .075, y * (hy - .045), zd + .12), (hx + .13, y * (hy - .050), .76), (hx + .20, y * (hy - .065), .98)], .0120, s("ha", y), n=24)
    rod(b, (hx + .197, -hy + .035, .975), (hx + .197, hy - .035, .975), .0165, OILED, s("hb"), 18); strut(b, [(hx + .100, -hy + .046, .50), (hx + .100, hy - .046, .50)], .0085, s("hc"), n=6)
    a, c, H = .475, .300, .400; weave_box(b, a, c, H, s("hm"), 5., .92, .0115, 24, zd, step=2.05); zi = zd + H - .105
    for x0, x1 in ((-a * .945, -.062), (.062, a * .945)): q = PBuf(); straw_bed(q, x0, x1, -c * .90, c * .90, zi - .02, .026, s("st", x0), step=.07); b.merge(q)
    for e in (-1, 1): block(b, (.012, 2 * c * .93, H - .03), (e * .056, 0, zd + .02 + (H - .03) / 2), mat=PINE, seed=s("pt", e), r=.002, step=.12, amp=.0004); tube(b, path(0, [(e * (a - .020), -.085, zd + H - .070), (e * (a + .022), -.082, zd + H - .072), (e * (a + .045), 0, zd + H - .115), (e * (a + .022), .082, zd + H - .072), (e * (a - .020), .085, zd + H - .070)], 0, 19), .0090, ROPE, 9, s("rh", e))
    pile(b, s("tu"), in_rect(-a * .915, -.066, -c * .855, c * .855, .035), (-a, 0, -c, c), 36, [("turnip", .0470, 1)], zi + .004, zd + H + .13, cone=.30, c=(-.24, 0), nseg=11, lie=.6, squeeze=.84); pile(b, s("po"), in_rect(.066, a * .915, -c * .855, c * .855, .035), (0, a, -c, c), 58, [("potato", .0390, 1)], zi + .004, zd + H + .13, cone=.30, c=(.24, 0), nseg=9, lie=1.)
    block(b, (.102, 2 * c * .92, .012), (0, 0, zd + H - .121), mat=PINE, seed=s("ld"), r=.002, step=.12, amp=.0004)      # board the leeks stand on
    for i, y in enumerate(np.linspace(-.215, .215, 6)): leeks(b, s("lk", i), (0, y, zd + H + .010), .40, 9); [lathe(b, [(0, 0), (.015, .004), (.0145, .08), (.0125, .19), (0, .192)], (g.normal(0, .003) + dx, y + dy, zd + H - .115), (dx * 4, dy * 4, 1), 10, CREAM, s("ls", i, dx), closed=False, grime=.15) for dx, dy in ((-.017, 0), (.017, .012), (.0, -.022))]
    for i, (x, kd) in enumerate(((-.26, "beet"), (.20, "carrot"))):                            # two bunches hang over the front edge
        p = A([x, -c - .052, zd + H - .040]); wrap(b, p, Z, .014, .0030, 3, .006, s("tw", i)); tube(b, path(0, [p + Z * .012, (x, -c - .030, zd + H + .024), (x, -c + .020, zd + H + .016)], 0, 9), .0036, ROPE, 7, s("tr", i)); q = PBuf(); (chard if kd == "beet" else carrots)(q, s("lf", i), (0, 0, 0), .16); b.merge(q.xform(rot("x", .9), p + A([0, -.010, .006])))
        for j in range(4): d = unit([(j - 1.5) * .22, -.10 - .16 * (j % 2), -1]); r = .031 if kd == "beet" else .0155; fruit(b, p + d * (.012 if kd == "carrot" else .046), r, kd, s("rt", i, j), -d, 12, False, 1., kd != "carrot") if kd == "beet" else fruit(b, p + d * (r * 9.), r, kd, s("rt", i, j), -d, 12, False, 1., False)
    c_ = A([0, -hy - .0065, zd - .012]); slate(b, c_ + A([.0, -.006, -.040]), .170, .085, s("sl"), "carrot", 5, XZY, .014, .007)
    return res(b, [box_hull(-hx, hx, -hy, hy, .08, zd), box_hull(-a - .04, a + .04, -c - .03, c + .03, zd, zd + H + .09), box_hull(hx, hx + .22, -hy + .03, hy - .03, .18, 1.0), *[box_hull(-.525, -.195, e * (hy + .04) - .022, e * (hy + .04) + .022, 0, .33) for e in (-1, 1)], box_hull(.40, .53, -hy + .02, hy - .02, 0, .12)], pivot=FLOOR, view=dict(GV, eye=1.35, az=-122), close=dict(at=(-.02, -.10, zd + H + .04), dist=1.20, az=-112, pitch=36), notes="Big wicker hamper on a push trolley: turnips on one side, potatoes on the other, leeks standing between two boards, bunches of beet and carrot tied to the rim. Wheels do not turn.")

def cup_hung(b, p, s_, seed, mat, yaw):
    """Cup hung by its handle: p = lowest point inside the hook."""
    q = PBuf(); rnd(q, [tuple(v) for v in A(POTS["cup"]) * s_], (0, 0, 0), mat, seed, 26); t = np.linspace(0, 1, 11); x = (.039 + .026 * np.sin(np.pi * t)) * s_; tube(q, np.stack([x, 0 * t, (.022 + .044 * t) * s_], 1), np.interp(t, [0, .5, 1], [.0070, .0055, .0065]) * s_, mat, 9, seed + 1)
    M = rot("z", yaw) @ np.stack([Z, Y, -X], 1) @ rot("y", -.22); return b.merge(q.xform(M, A(p, float) - M @ A([(.065 - .0050) * s_, 0, .044 * s_])))
@lean(.6)
def pottery_rack(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); g = np.random.default_rng(seed); hx, hy = 1.10, .265; X_ = (-hx, 0, hx); top = 2.00; ZS = (.64, 1.06, 1.46); M_ = (TERRA, GLAZE, CREAM)
    for x in X_:
        for e in (-1, 1): beam(b, (x, e * hy, 0), (x, e * hy, top - .02), .046, .046, OILED, s("po", x, e), up=X, **TKL); block(b, (.054, .054, .070), (x, e * hy, .035), mat=GIRON, seed=s("sh", x, e), r=.003, step=.05, amp=.0002, grime=.5)
        for z in (.10, *[z - .046 for z in ZS], top - .045): beam(b, (x, -hy, z), (x, hy, z), .036, .046, OILED, s("cr", x, z), **TKL)
    for e in (-1, 1):
        for z in (*[z - .046 for z in ZS], top - .045): beam(b, (-hx, e * hy, z), (hx, e * hy, z), .036, .046, OILED, s("lo", e, z), **TKL)
        for z in ZS: beam(b, (-hx, e * (hy + .021), z + .022), (hx, e * (hy + .021), z + .022), .006, .040, GIRON, s("lip", e, z), **KG)
    for z in ZS: top_boards(b, -hx - .02, hx + .02, -hy - .018, hy + .018, z, .022, 4, s("bd", z), OILED)
    top_boards(b, -hx - .06, hx + .06, -hy - .06, hy + .06, top + .002, .022, 4, s("tp"), OILED)
    for i, x in enumerate((-.83, -.29, .27, .82)):                                            # store jars stand on the ground, seen from both sides
        r, h = (.205, .190, .215, .180)[i], (.47, .50, .44, .49)[i]; mat = M_[(0, 1, 0, 2)[i]]; rnd(b, [(0, .004), (r * .60, 0), (r * .66, .008), (r * .93, h * .26), (r, h * .50), (r * .92, h * .72), (r * .66, h * .87), (r * .58, h * .92), (r * .64, h * .985), (r * .62, h), (r * .54, h), (r * .50, h * .93), (r * .60, h * .86), (0, h * .80)], (x, 0, 0), mat, s("j", i), 48)
        for a in (0, np.pi): d = A([math.cos(a + .4 * i), math.sin(a + .4 * i), 0]); tube(b, path(0, [(x, 0, h * .84) + d * r * .70, (x, 0, h * .86) + d * r * .98, (x, 0, h * .74) + d * r * 1.10, (x, 0, h * .62) + d * r * .95], 0, 13), .0110, mat, 9, s("je", i, a))
        if i % 2 == 0: lid(b, r * .64, .014, h + .0005, s("jl", i), (x, 0), rot("z", .5 + i))
    for e in (-1, 1):                                                                         # two rows on every shelf, one for each side
        y = e * .140; z = ZS[0]
        for i, x in enumerate(np.linspace(-.95, .95, 8)):
            if i % 3 == 0: [pot(b, "bowl", (x, y, z + .0245 * j), 1.06 - .02 * j, s("bo", e, i, j), M_[(i + (e > 0)) % 3], 26) for j in range(3)]
            elif i % 3 == 1: pot(b, "crock", (x, y, z), 1.18, s("cr", e, i), M_[(i // 3 + (e > 0)) % 3], 28); rnd(b, [(0, .001), (.078, .001), (.080, .006), (.060, .016), (.014, .022), (.015, .034), (.020, .042), (0, .050)], (x, y, z + .152 * 1.175), M_[(i // 3 + (e > 0)) % 3], s("cl", e, i), 24)
            else: pot(b, "jug", (x, y, z), .98, s("ju", e, i), M_[(i // 3 + 1 + (e > 0)) % 3], 26)
        z = ZS[1]
        for i, x in enumerate(np.linspace(-.96, .96, 9)):
            if i % 4 in (0, 1): pot(b, "bottle", (x, y, z), 1.05 + .15 * (i % 2), s("bt", e, i), M_[(1, 2, 0)[(i + (e > 0)) % 3]], 24)
            elif i % 4 == 2: [pot(b, "plate", (x, y, z + .0105 * j), .80, s("pl", e, i, j), M_[(i // 4 + (e > 0)) % 3], 26) for j in range(4)]
            else: [pot(b, "cup", (x + dx, y + dy, z), 1.0, s("cu", e, i, dx), M_[(i // 4 + 2) % 3], 20) for dx, dy in ((-.045, -.045), (.050, -.030), (-.005, .055))]
        z = ZS[2]; beam(b, (-hx + .02, e * .030, z + .125), (hx - .02, e * .030, z + .125), .018, .024, OILED, s("pr", e), **{**OK, "step": .4})           # big plates lean on a rail
        for i, x in enumerate(np.linspace(-.96, .96, 9)): sc = 1.08 + .10 * (i % 2); r = .113 * sc; q = PBuf(); pot(q, "plate", (0, 0, 0), sc, s("bp", e, i), M_[(i + (e > 0)) % 3], 32); tl = 1.5708 - .24; R = rot("x", tl) if e < 0 else rot("z", np.pi) @ rot("x", tl); b.merge(q.xform(R, (x, e * (.050 + .024 * sc + r * math.sin(.24)), z + r * math.cos(.24) + .002)))
        [beam(b, (-hx + .02, e * .160, z + .008), (hx - .02, e * .160, z + .008), .012, .016, OILED, s("ps", e), **{**OK, "step": .4})]
        for i, x in enumerate(np.linspace(-.90, .90, 6)):                                       # cups on hooks under the top
            if abs(x) < .05: continue
            zc = top - .068; yh = e * hy; P = [(x, yh, zc + .004), (x, yh, zc - .012), (x + .009, yh, zc - .026), (x, yh, zc - .036), (x - .010, yh, zc - .028)]; tube(b, path(0, P, 0, 14), .0026, BRASS, 7, s("hk", e, i)); cup_hung(b, (x, yh, zc - .0335 + .0026), 1.0, s("hc", e, i), M_[i % 3], 0. if e < 0 else np.pi)
    [beam(b, (x, 0, ZS[2]), (x, 0, ZS[2] + .137), .024, .050, OILED, s("pp", x), up=Y, **OK) for x in (-hx + .04, 0, hx - .04)]          # the two rails stand on three posts
    [slate(b, (0, e * (hy + .038), .800), .150, .120, s("sl", e), "jug", 7, XZY if e < 0 else np.stack([-X, Z, Y], 1)) for e in (-1, 1)]
    return res(b, [box_hull(-hx - .06, hx + .06, -hy - .06, hy + .06, 0, top)], pivot=FLOOR, view=GV, close=dict(at=(-.38, -.22, 1.28), dist=1.55, az=-108, pitch=10), notes="Pottery stand open to both sides, 2.3 m long and 2.0 m high: store jars on the ground, three shelves with bowls, crocks, jugs, bottles, cups and plates in terracotta, blue and cream glaze, plates leaning on a rail, cups on brass hooks. Front and back carry different goods.")

def hang_cloth(b, x0, x1, y, zr, rr, zf, zb, mat, seed, folds=6, amp=.030, nx=34, nj=11, t=.0034):
    """Length of cloth thrown over a rail (centre y, zr, radius rr): it falls to zf in front and to zb behind, folds open downwards."""
    a = np.linspace(0, np.pi, 7); R = rr + t / 2 + .0006; P = [(y + R, z, 1) for z in np.linspace(zb, zr, nj)[:-1]] + [(y + R * math.cos(q), zr + R * math.sin(q), 0) for q in a] + [(y - R, z, -1) for z in np.linspace(zr, zf, nj)[1:]]; G = np.zeros((nx, len(P), 3))
    for i, u in enumerate(np.linspace(0, 1, nx)):
        for j, (yy, z, sd) in enumerate(P): k = np.clip((zr - z) / .75, 0, 1) ** .75; w = math.sin(u * folds * 2 * np.pi + seed % 7 + .6 * k) * amp * k; G[i, j] = (x0 + (x1 - x0) * u + (u - .5) * .05 * k * (1 if sd else 0), yy + w + (sd * .004 * k), z + .006 * k * math.sin(u * 9 + seed % 5))
    return cloth(b, G, mat, seed, t, up=-Y)
def bolt_roll(b, p, d, L, r, mat, seed, stick=.05):
    """Length of cloth rolled on a pole: p = lower end of the roll, d = direction; the loose end lies along it."""
    q = PBuf(); k = np.linspace(.30, 1, 5); prof = [(.012, 0)] + [(r * v, (.004 if i % 2 else 0)) for i, v in enumerate(k)] + [(r, L)] + [(r * v, L - (.004 if i % 2 else 0)) for i, v in list(enumerate(k))[::-1][1:]] + [(.012, L)]
    lathe(q, prof, n=26, mat=mat, seed=seed, closed=False, grime=.25); rod(q, (0, 0, -stick), (0, 0, L + stick), .0125, OILED, seed + 1, 12); a = np.linspace(.0, .55, 5); slab_grid(q, A([[((r + .0012 + .006 * v * v) * math.cos(t), (r + .0012 + .006 * v * v) * math.sin(t), z) for v, t in zip(np.linspace(0, 1, 5), a)] for z in np.linspace(.002, L - .002, 6)]), .0022, mat, seed + 2, grime=.25)
    return b.merge(q.xform(basis(unit(d)) @ rot("z", (seed % 60) / 10), A(p, float)))
@lean(.6)
def cloth_gantry(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, zr, zl = 1.32, 2.08, 1.62; ys = (-.17, .17)
    for x in (-hx, hx):                                                                       # two green iron portal ends with spread feet
        lathe(b, [(0, 0), (.032, 0), (.032, .02), (.026, .05), (.022, .40), (.020, 1.9), (.026, 1.93), (.026, 1.96), (.018, 1.98), (.018, 2.30), (0, 2.30)], (x, 0, .055), Z, 18, GIRON, s("po", x), closed=False); rnd(b, [(0, 0), (.024, 0), (.030, .014), (.018, .030), (.022, .050), (.012, .072), (0, .080)], (x, 0, 2.352), GIRON, s("fi", x), 18)
        for e in (-1, 1): strut(b, [(x, e * .012, .62), (x, e * .10, .36), (x, e * .24, .15), (x, e * .40, .045), (x, e * .52, .022)], .0125, s("fo", x, e), n=20); rnd(b, [(0, 0), (.032, 0), (.032, .012), (.016, .018), (.014, .030), (0, .030)], (x, e * .525, 0), GIRON, s("pd", x, e), 16)
        beam(b, (x, -.50, .062), (x, .50, .062), .034, .012, GIRON, s("sb", x), **KG)
        for y, z in ((ys[0], zr), (ys[1], zr)): strut(b, [(x, 0, z - .26), (x, y * .45, z - .20), (x, y * .95, z - .09), (x, y, z - .012)], .0090, s("ar", x, y), n=16)
        beam(b, (x, ys[0], zr - .010), (x, ys[1], zr - .010), .022, .010, GIRON, s("tb", x), **KG)
    ang(b, (-hx, 0, .52), (hx, 0, .52), s("lt"), .012, .040); ang(b, (-hx, 0, 2.27), (hx, 0, 2.27), s("ht"), .012, .040); r_ = .0165
    for y in ys: rod(b, (-hx - .05, y, zr + .008), (hx + .05, y, zr + .008), r_, OILED, s("rl", y), 16); [rnd(b, [(0, 0), (.0215, .001), (.0225, .012), (.012, .024), (0, .027)], (e * (hx + .048), y, zr + .008), BRASS, s("kn", y, e), 16, axis=X * e) for e in (-1, 1)]
    F = ((-1.20, -.76, STRIPE, .92), (-.70, -.20, SLATEL, 1.05), (-.12, .30, LINEN, .88), (.36, .80, OCHL, 1.10), (.86, 1.20, FLAX, .96)); K = ((-1.22, -.62, SAGEL, .90), (-.54, .10, YELLOW, 1.02), (.18, .66, WOOL, .94), (.74, 1.21, SLATEL, 1.08))
    for i, (x0, x1, m, zf) in enumerate(F): hang_cloth(b, x0, x1, ys[0], zr + .008, r_, zf, 1.38 + .05 * (i % 2), m, s("f", i), 3 + (i % 3), .024)
    for i, (x0, x1, m, zf) in enumerate(K): q = PBuf(); hang_cloth(q, -x1, -x0, ys[0], zr + .008, r_, zf, 1.36 + .05 * (i % 2), m, s("k", i), 4 + (i % 2), .024); b.merge(q.xform(rot("z", np.pi)))          # the other side
    for g in (-1, 1):                                                                         # bolts stand in a trough on either side
        yt = g * .36; beam(b, (-hx + .03, yt, .105), (hx - .03, yt, .105), .150, .018, OILED, s("tf", g), **TKL); [beam(b, (-hx + .03, yt + e * .082, .140), (hx - .03, yt + e * .082, .140), .016, .090, OILED, s("ts", g, e), **TKL) for e in (-1, 1)]; [beam(b, (x, yt - .076, .085), (x, yt + .076, .085), .040, .024, GIRON, s("tb", g, x), **KG) for x in (-1.0, 0, 1.0)]; [beam(b, (e * (hx - .10), yt + .02 * -g, .076), (e * (hx - .004), 0, .076), .030, .010, GIRON, s("tj", g, e), **KG) for e in (-1, 1)]
        mats = ((OCHL, SLATEL, FLAX, SAGEL, LINEN, WOOL, STRIPE, CANVAS), (WOOL, STRIPE, SAGEL, CANVAS, SLATEL, OCHL, LINEN, FLAX))[g > 0]
        for i, m in enumerate(mats):
            x = -1.12 + .32 * i; r = (.056, .064, .050, .060)[i % 4]; L = (.66, .72, .60)[i % 3]; p = A([x, yt + g * (.076 - r), .152]); q = A([x + .02 * (-1) ** i, g * (.030 + r), .52]); d = unit(q - p); bolt_roll(b, p, d, L, r, m, s("bo", g, i), .034)
    rod(b, (hx + .062, -.30, 1.30), (hx + .062, .30, 1.30), .0085, OILED, s("yd"), 10); [band(b, .0085, z, z + .012, .0012, s("yb", z), (hx + .062, 0, 1.30), Y, 12, BRASS) for z in (-.30, -.10, .10, .288)]
    for e in (-1, 1): tube(b, path(0, [(hx + .016, e * .10, 1.296), (hx + .045, e * .10, 1.284), (hx + .062, e * .10, 1.2885), (hx + .078, e * .10, 1.300)], 0, 12), .0034, IRON, 7, s("yk", e))
    beam(b, (hx + .012, -.12, 1.296), (hx + .012, .12, 1.296), .010, .026, GIRON, s("yp"), **KG)
    return res(b, [box_hull(-hx - .06, hx + .08, -.56, .56, 0, .22), box_hull(-hx, hx, -.42, .42, .22, .86), box_hull(-hx - .05, hx + .05, -.24, .24, .86, 2.14), box_hull(-hx - .03, hx + .03, -.03, .03, 2.14, 2.43)], pivot=FLOOR, view=GV, close=dict(at=(-.35, -.30, .72), dist=1.65, az=-110, pitch=12), notes="Cloth gantry of green iron for two or three sellers: nine lengths thrown over two rails, sixteen rolls in troughs, a measuring stick at the end. Both sides are finished.")

@lean(.6)
def sack_store(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, hy, zd = .90, .47, .20; g = np.random.default_rng(seed)
    for y in (-hy + .06, 0, hy - .06): beam(b, (-hx, y, .091), (hx, y, .091), .080, .182, TIMBER, s("ru", y), **TM)
    top_boards(b, -hx, hx, -hy, hy, zd + .010, .030, 7, s("dk"), TIMBER); z = zd + .010
    for l in range(3):                                                                        # brick bond: across, along, across
        if l % 2 == 0: C = [(-.645 + .43 * i, 0, np.pi / 2 + (np.pi if i % 2 else 0)) for i in range(4)]
        else: C = [(e * .43, k * .215, 0 if e > 0 else np.pi) for e in (-1, 1) for k in (-1, 1)]
        for i, (x, y, yaw) in enumerate(C): sack_body(b, (x + g.normal(0, .008), y + g.normal(0, .008), z), .86, .45, .215, yaw + g.normal(0, .02), s("s", l, i), JUTE if (i + l) % 4 else CANVAS)
        z += .196
    for i, (x, y, yaw) in enumerate(((-.40, .10, .06), (.12, .06, 1.66))): sack(b, (x, y, z), .84, .42, .22, s("t", i), yaw, JUTE)
    ye = -hy - .275; top_boards(b, -.90, .90, ye - .20, ye + .235, .155, .026, 3, s("st"), OILED); [beam(b, (x, ye - .17, .064), (x, ye + .20, .064), .050, .128, OILED, s("sl", x), **TM) for x in (-.76, 0, .76)]          # step with open sacks
    beam(b, (-.90, ye - .206, .160), (.90, ye - .206, .160), .014, .050, GIRON, s("lp"), **KG)
    for i, (x, fill, m, R, H) in enumerate(((-.70, GRAIN, JUTE, .150, .34), (-.35, PEAS, CANVAS, .155, .30), (.0, LENTIL, JUTE, .150, .36), (.35, GRAIN, CANVAS, .155, .31), (.70, PEAS, JUTE, .150, .35))): open_sack(b, (x, ye + .015, .155), R, H, s("o", i), fill, m, .045); slate(b, (x, ye - .2175, .160), .115, .060, s("p", i), ("ear", "pod", "lens", "ear", "pod")[i], 0, XZY, .010, .006)
    scoop(b, (-.02, ye - .02, .155 + .36 * .93 + .052), rot("z", -1.9) @ rot("y", .40), s("sc"), OILED, .17, .042); scoop(b, (.66, ye - .01, .155 + .35 * .93 + .052), rot("z", -1.1) @ rot("y", .40), s("sc2"), KCOP, .17, .042)
    for x in (-hx - .012, hx + .012): beam(b, (x, hy - .03, 0), (x, hy - .03, 1.28), .040, .040, OILED, s("up", x), up=X, **TM)          # tool rail behind the stack
    beam(b, (-hx - .03, hy - .03 + .028, 1.20), (hx + .03, hy - .03 + .028, 1.20), .018, .075, OILED, s("rl"), **TM); beam(b, (-hx - .03, hy - .002, .70), (hx + .03, hy - .002, .70), .018, .060, OILED, s("r2"), **TM)
    yp = hy - .012; pegs = (-.55, -.10, .22, .62); [rnd(b, [(0, 0), (.0095, 0), (.0085, .055), (.0120, .066), (.010, .078), (0, .080)], (x, yp, 1.20), OILED, s("pg", x), 14, axis=(0, -1, .18)) for x in pegs]
    q = PBuf(); rod(q, (-.055, 0, 0), (.055, 0, 0), .0145, OILED, s("hh"), 14); tube(q, path(0, [(0, 0, 0), (0, 0, -.060), (.004, 0, -.10), (.050, 0, -.142), (.090, 0, -.110), (.088, 0, -.070)], 0, 18), np.interp(np.linspace(0, 1, 18), [0, .8, 1], [.0062, .0058, .0015]), IRON, 8, s("hk")); b.merge(q.xform(rot("z", .1), (.62, yp - .040, 1.2275)))                       # sack hook
    for i, (x, r, m) in enumerate(((-.55, .070, OILED), (.22, .055, KCOP))): lathe(b, [(0, 0), (r * .92, 0), (r, .004), (r, r * 1.5), (r * .94, r * 1.5), (r * .92, .010), (0, .010)], (x, yp - .045 - r * .4, 1.185 - r * 2.55), (0, .10, 1), 26, m, s("cm", i), closed=False); tube(b, path(0, [(x - r * .96, yp - .040 - r * .3, 1.185 - r * 1.12), (x - r * .7, yp - .045, 1.196), (x, yp - .045, 1.2215), (x + r * .7, yp - .045, 1.196), (x + r * .96, yp - .040 - r * .3, 1.185 - r * 1.12)], 0, 19), .0030, IRON, 7, s("cb", i))          # measures on bails
    [loop(b, (-.10 + .004 * k, yp - .030 - .015 * k, 1.108), .092 - .003 * k, .0062, Y, ROPE, s("co", k), 30, 7) for k in range(3)]
    return res(b, [box_hull(-hx - .04, hx + .04, -hy, hy, 0, z), box_hull(-.85, .55, -.36, .42, z, z + .22), box_hull(-.90, .90, ye - .22, ye + .235, 0, .50), box_hull(-hx - .04, hx + .04, hy - .06, hy + .02, z, 1.28)], pivot=FLOOR, view=GV, close=dict(at=(.10, ye, .50), dist=1.45, az=-110, pitch=30), notes="Sack store of the grain sellers: twelve sacks in three layers laid crosswise on a timber floor, two more on top, five open sacks on a step in front, measures, rope and sack hook on a rail behind.")

JAR = dict(z=.700, x=(-.72, 0, .72))
def jar_profile(): return [(0, -.340), (.095, -.340), (.108, -.330), (.150, -.265), (.206, -.150), (.226, -.030), (.224, .060), (.196, .160), (.140, .230), (.104, .262), (.098, .290), (.118, .312), (.124, .324), (.118, .332), (.096, .330), (.082, .300), (.088, .262), (0, .240)]
@lean(.7)
def oil_cradles(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); z = JAR["z"]; hx = 1.12; hy = .30; xs = [-1.08, -.36, .36, 1.08]
    for y in (-hy, hy): beam(b, (-hx, y, .105), (hx, y, .105), .070, .080, OILED, s("lo", y), **TM)
    for x in xs:                                                                              # trestles with an iron bearing on top
        beam(b, (x, -hy, .105), (x, hy, .105), .060, .078, OILED, s("cr", x), **TM); [beam(b, (x, e * (hy - .015), .13), (x, e * .042, z - .075), .055, .050, OILED, s("lg", x, e), up=X, **TM) for e in (-1, 1)]; block(b, (.080, .170, .070), (x, 0, z - .085), mat=OILED, seed=s("hd", x), **TM); beam(b, (x, -.165, .40), (x, .165, .40), .030, .050, OILED, s("tie", x), **TM)
        block(b, (.070, .105, .034), (x, 0, z - .036), mat=GIRON, seed=s("bg", x), r=.004, step=.05, amp=.0003); lathe(b, [(.0125, -.030), (.030, -.030), (.030, .030), (.0125, .030)], (x, 0, z), X, 22, GIRON, s("bs", x)); [bolt(b, (x + dx, e * .041, z - .019), Z, .0065, seed) for dx in (-.018, .018) for e in (-1, 1)]
        [block(b, (.085, .085, .066), (x, e * hy, .033), mat=OILED, seed=s("ft", x, e), **TM) for e in (-1, 1)]
    G = A([[(x, -.355 - .105 * math.sin(t), .285 - .075 * math.cos(t)) for t in np.linspace(-1.75, 1.75, 11)] for x in np.linspace(-hx + .04, hx - .04, 9)]); slab_grid(b, G, .0035, KCOP, s("tr"), grime=.5)          # copper drip trough in front
    for x in (-hx + .04, hx - .04): prism(b, [(-.105 * math.sin(t), -.075 * math.cos(t)) for t in np.linspace(1.75, -1.75, 11)][::-1], (A([x + .0015, -.355, .285]), YZX), .003, KCOP, s("te", x))
    for x in xs: beam(b, (x, -.24, .205), (x, -.455, .205), .034, .010, GIRON, s("th", x), **KG)
    tube(b, path(0, [(hx - .16, -.355, .212), (hx - .16, -.355, .180), (hx - .16, -.375, .160), (hx - .16, -.400, .150)], 0, 10), .0130, KCOP, 12, s("sp"))
    q = PBuf(); lathe(q, [(0, 0), (.060, 0), (.064, .004), (.064, .115), (.060, .115), (.059, .008), (0, .008)], n=30, mat=KCOP, seed=s("can"), closed=False); tube(q, path(0, [(.062, 0, .100), (.100, 0, .095), (.100, 0, .035), (.062, 0, .025)], 0, 14), .0045, KCOP, 8, s("ch")); b.merge(q.xform(rot("z", -.6), (hx - .16, -.420, .0)))          # measuring can under the spout
    beam(b, (-hx - .02, hy + .062, .157), (hx - .02, hy + .062, .157), .090, .022, OILED, s("sh"), **TM); [beam(b, (x, hy - .02, .131), (x, hy + .100, .131), .044, .030, OILED, s("sk", x), **TM) for x in xs]
    for i, (x, m) in enumerate(((-.90, GLAZE), (-.52, TERRA), (-.15, CREAM), (.24, GLAZE), (.60, TERRA), (.92, CREAM))): pot(b, "bottle" if i % 2 else "jug", (x, hy + .066, .168), .90, s("sj", i), m, 24)
    slate(b, (-.36, -hy - .044, .108), .150, .060, s("sl"), "jug", 0, XZY, .010, .006)
    return res(b, [box_hull(-hx, hx, -hy - .04, hy + .04, 0, .15), *[box_hull(x - .045, x + .045, -.20, .20, .15, z + .03) for x in xs], box_hull(-hx + .04, hx - .04, -.47, -.25, .15, .32), box_hull(-hx - .02, hx, hy + .01, hy + .11, .10, .41)], pivot=FLOOR, view=dict(GV, eye=1.40, az=-116), close=dict(at=(.36, -.10, .56), dist=1.35, az=-112, pitch=22), connections=[(f"jar_{i + 1}", (x, 0, z), (1, 0, 0)) for i, x in enumerate(JAR["x"])], notes="Oil seller's stand: three cradles with iron bearings, copper drip trough with spout and measuring can, low shelf with bottles and jugs behind. The jars are separate meshes that tip forward round the X axis (jar_1 to jar_3).")
@lean(.8)
def oil_jar(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); P = jar_profile(); lathe(b, P, n=48, mat=TERRA, seed=s("j"), closed=False, grime=.35); lathe(b, [(.2262, -.060), (.2312, -.060), (.2312, .030), (.2262, .030)], n=48, mat=GIRON, seed=s("ri"))
    for e in (-1, 1): rod(b, (e * .222, 0, 0), (e * .392, 0, 0), .0118, GIRON, s("tr", e), 14); block(b, (.014, .080, .078), (e * .2345, 0, -.015), mat=GIRON, seed=s("pl", e), r=.003, step=.04, amp=.0002); [bolt(b, (e * .2415, y, z), X * e, .0060, seed) for y in (-.026, .026) for z in (-.038, .010)]
    for a in (0, np.pi): d = A([math.cos(a), math.sin(a), 0]); tube(b, path(0, [d * .098 + Z * .270, d * .165 + Z * .285, d * .190 + Z * .235, d * .168 + Z * .190], 0, 13), .0110, TERRA, 9, s("e", a))
    strut(b, [(0, .100, -.330), (0, .150, -.350), (0, .215, -.330), (0, .250, -.285)], .0085, s("hd"), IRON, 14); rod(b, (-.055, .250, -.284), (.055, .250, -.284), .0125, OILED, s("hg"), 14); lathe(b, [(.0985, -.341), (.1115, -.328), (.1185, -.314), (.1160, -.312), (.108, -.327), (.096, -.338)], n=40, mat=IRON, seed=s("shoe"))          # iron shoe with a grip to tip the jar
    rnd(b, [(0, .300), (.080, .302), (.086, .334), (.112, .336), (.114, .350), (.040, .356), (.014, .360), (.013, .372), (.022, .384), (.018, .394), (0, .396)], (0, 0, 0), OILED, s("ld"), 30)
    tube(b, path(0, [(.012, 0, .366), (.075, .0, .350), (.110, .020, .335), (.128, .030, .290), (.106, .022, .272)], 0, 16), .0022, ROPE, 6, s("lc"))
    return res(b, [disc_hull(.232, -.16, .10, 12), disc_hull(.15, -.35, -.16, 10), disc_hull(.15, .10, .33, 10), disc_hull(.05, .33, .396, 8), box_hull(-.392, .392, -.013, .013, -.013, .013)], pivot="on the axis of the two iron pins; it tips round the X axis, neck towards -Y", view=dict(MV, **hung(.02, 65, .86, .22, az=-112)), close=dict(at=(.10, -.10, .16), dist=.86, az=-100, pitch=16), notes="Oil jar for the tilting cradle: belly ring with two pins, iron shoe with a grip at the foot, wooden stopper on a cord. Upright at 0 degrees; it can tip forward by 75 degrees before the neck reaches the trough.")

@lean(.55)
def herb_grid(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, hy, z = 1.05, .60, -.62
    for e in (-1, 1): ang(b, (-hx, e * hy, z), (hx, e * hy, z), s("lo", e), .010, .040); ang(b, (e * hx, -hy, z), (e * hx, hy, z), s("cr", e), .010, .040)
    xs = np.linspace(-.84, .84, 5); [rod(b, (x, -hy, z), (x, hy, z), .0085, GIRON, s("ba", x), 9) for x in xs]; rod(b, (-hx, 0, z + .0175), (hx, 0, z + .0175), .0085, GIRON, s("mb"), 9)
    for ex in (-1, 1):                                                                        # chains to two ceiling plates
        c = A([ex * .62, 0, 0]); rnd(b, [(0, 0), (.058, 0), (.058, -.008), (.040, -.014), (.012, -.018), (0, -.018)][::-1], c, GIRON, s("pl", ex), 24); [bolt(b, c + A([.040 * math.cos(a), .040 * math.sin(a), -.0090]), -Z, .0065, seed) for a in (.8, 2.4, 3.9, 5.5)]; loop(b, c - Z * .034, .0180, .0045, X, IRON, s("er", ex), 20, 7)
        for ey in (-1, 1): p1 = A([ex * (hx - .030), ey * hy, z + .036]); p0 = c + A([ex * .004, ey * .008, -.046]); chain(b, [p0 + (p1 - p0) * t for t in np.linspace(0, 1, 9)], .0042, s("ch", ex, ey)); loop(b, p1 - Z * .008, .0120, .0036, Y, IRON, s("el", ex, ey), 16, 6)
    kd = ("green", "dry", "purple", "broad"); g = np.random.default_rng(seed)
    for i, x in enumerate(xs):
        for j, y in enumerate((-.47, -.235, .0, .235, .47)):
            k = i * 5 + j; p = A([x, y, z - .0085])
            if (i, j) in ((1, 0), (3, 4)): plait(b, p - Z * .012, s("ga", k), 12, .50)
            elif (i, j) in ((3, 0), (1, 4)): peppers(b, p - Z * .012, s("pe", k), 26)
            else: bundle(b, p - Z * .016, s("b", k), .30 + .05 * ((i + 2 * j) % 3), kd[(i + j * 2 + (i * j) % 3) % 4], 9, 4)
            tube(b, path(0, [p + A([.0030, 0, -.022]), p + A([.0105, 0, -.006]), p + A([.0115, 0, .010]), p + A([0, 0, .0195]), p + A([-.0115, 0, .010]), p + A([-.0105, 0, -.006]), p + A([-.0030, 0, -.022])], 0, 11), .0024, ROPE, 6, s("l", k))
    return res(b, [box_hull(-hx, hx, -hy, hy, z - .55, z + .02), box_hull(-.70, -.54, -.08, .08, z + .02, 0), box_hull(.54, .70, -.08, .08, z + .02, 0)], pivot="on the ceiling between the two plates; everything is below it", view=dict(MV, **hung(-.62, 50, .84, -.10, az=-116)), close=dict(at=(.42, -.55, -.86), dist=1.20, az=-112, pitch=4), notes="Drying grid of the herb sellers, 2.1 x 1.2 m, on chains from two ceiling plates: twenty-one bundles of herbs, two plaits of garlic and two strings of peppers. The lowest leaves hang 1.22 m under the ceiling: use it from 3.35 m room height if people walk below it.")
