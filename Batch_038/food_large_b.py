"""ORRA-1371 to 1380, V3: what the whole town shares on the market, second half."""
from food_base import *
from food_small_a import SV
from food_large_a import GV, TKL
KL = {**KG, "step": .5}

@lean(.6)
def fish_press(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); g = np.random.default_rng(seed); xc = -.42; R = .50
    for y in (-.46, 0, .46): beam(b, (-1.08, y, .055), (1.10, y, .055), .085, .110, TIMBER, s("ru", y), **TM)          # floor on three runners
    for i in range(12): x = -1.03 + i * .1885; beam(b, (x, -.56, .125), (x, .56, .125), .168, .030, TIMBER, s("dk", i), **TM)
    z0 = .140; n, m = 11, 13; dz = .052; lathe(b, [(0, z0), (R - .16, z0), (R - .16, z0 + n * dz), (0, z0 + n * dz)], (xc, 0, 0), n=26, mat=STRAW, seed=s("core"))          # the inside of the stack
    for l in range(n):                                                                        # split fish laid like spokes, tails inwards
        for k in range(m): a = (k + .5 * (l % 2)) * 2 * np.pi / m + g.normal(0, .02); d = A([math.cos(a), math.sin(a), 0]); L = .52 * g.uniform(.94, 1.03); z = z0 + dz * l + .022 + .016 * (k % 2); split_fish(b, A([xc, 0, z]) + d * (R - L), unit(d + Z * g.normal(-.02, .02)), L, s("f", l, k), Z, .56, .012, 6, 7) if (k + l) % 3 else split_fish(b, A([xc, 0, z + .004]) + d * (R + .05), unit(-d), L, s("f", l, k), Z, -.60, .012, 8, 5)
    zt = z0 + n * dz + .014; q = PBuf(); u = np.linspace(-1, 1, 7)
    for i, (x0, x1) in enumerate(zip(u[:-1], u[1:])): h = lambda x: math.sqrt(max(1 - x * x, .0)) * R * .93; xs = np.linspace(x0, x1, 6) * R * .93; P = [(x + (.0015 if j == 0 else -.0015 if j == 5 else 0), -h(x / R / .93)) for j, x in enumerate(xs)] + [(x + (.0015 if j == 5 else -.0015 if j == 0 else 0), h(x / R / .93)) for j, x in list(enumerate(xs))[::-1]]; P = [p for j, p in enumerate(P) if math.dist(p, P[j - 1]) > .004]; prism(q, P, (A([0, 0, .026]), X3), .026, TIMBER, s("lb", i), np.pi / 2)
    [beam(q, (-R * .62, y, .040), (R * .62, y, .040), .075, .028, TIMBER, s("lt", y), **TM) for y in (-.30, .30)]; b.merge(q.xform(rot("z", .5), (xc, 0, zt)))                 # press board
    for i, (dx, dy, rr) in enumerate(((-.15, -.10, .150), (.17, .04, .135), (-.02, .17, .120))): p = A([xc + dx, dy, zt + .0262 + .55 * rr * .66]); boulder(b, p - Z * .55 * rr * .66, (rr, rr * .84, rr * .66), LIME, s("st", i)); [tube(b, A([[p[0] + (rr * 1.04 * math.cos(t) if ax else 0), p[1] + (0 if ax else rr * .88 * math.cos(t)), p[2] + rr * .69 * max(math.sin(t), -.53)] for t in np.linspace(-.6, np.pi + .6, 21)]), .0070, ROPE, 7, s("sr", i, ax)) for ax in (0, 1)]; loop(b, p + Z * (rr * .69 + .034), .030, .0062, X, IRON, s("si", i), 20, 7)
    bx = .62; zb = .42                                                                        # bench with roped bundles beside the stack
    top_boards(b, bx - .30, bx + .36, -.50, .50, zb, .032, 4, s("bt"), TIMBER); [beam(b, (bx + x, y, z0), (bx + x, y, zb - .03), .055, .055, TIMBER, s("bl", x, y), up=X, **TM) for x in (-.24, .30) for y in (-.42, .42)]; [beam(b, (bx - .24, y, zb - .062), (bx + .30, y, zb - .062), .040, .060, TIMBER, s("bc", y), **TM) for y in (-.42, .42)]
    for i, (x, y, z, n_) in enumerate(((bx - .13, -.02, zb, 6), (bx + .19, .01, zb, 5), (bx + .03, -.01, zb + .118, 5))):        # flat fish in packs of five or six, tied twice
        L = .74
        for k in range(n_): e = 1 if k % 2 else -1; split_fish(b, (x + g.normal(0, .004), y - e * L / 2, z + .017 + .0165 * k), unit([g.normal(0, .02), e, 0]), L, s("bf", i, k), Z, .92, .012, 8, 7)
        hz = .0165 * n_ + .020
        for yy in (-.17, .17): th = np.linspace(0, 2 * np.pi, 33)[:-1]; tube(b, A([[x + .152 * np.sign(math.cos(t)) * abs(math.cos(t)) ** .55, y + yy, z + hz / 2 + .003 + (hz / 2 + .003) * np.sign(math.sin(t)) * abs(math.sin(t)) ** .55] for t in th]), .0058, ROPE, 7, s("br", i, yy), closed=True)
        rope_line(b, (x, y - .17, z + hz + .009), (x, y + .17, z + hz + .009), -.018, .0055, s("bh", i))
    slate(b, (bx + .03, -.52, .30), .240, .170, s("sl"), "fish", 8); [tube(b, [(bx + .03 + e * .09, -.516, .395), (bx + .03 + e * .09, -.508, zb - .020)], .0024, ROPE, 6, s("sr2", e)) for e in (-1, 1)]
    return res(b, [box_hull(-1.09, 1.11, -.56, .56, 0, z0), disc_hull(R + .02, z0, zt + .05, 14, (xc, 0)), disc_hull(.30, zt + .03, zt + .15, 10, (xc, 0)), box_hull(bx - .30, bx + .36, -.53, .50, z0, zb + .22)], pivot=FLOOR, view=dict(GV, eye=1.40), close=dict(at=(xc + .05, -.34, .58), dist=1.35, az=-104, pitch=20), notes="Press stack of split dried fish: 143 fish laid like spokes, every third one with the tail outwards, a board and three roped stones on top. Beside it a bench with three roped packs and a slate. The middle of the stack is not modelled fish.")

@many(.6)
def fruit_garlands(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, zr, y0, y1 = 1.18, 1.98, -.40, .26
    for x in (-hx, hx):                                                                       # turned posts on long feet, joined by two rails
        rnd(b, [(0, .06), (.036, .06), (.040, .075), (.030, .10), (.034, .14), (.026, .17), (.030, .62), (.036, .66), (.036, .70), (.028, .74), (.024, 1.40), (.024, 1.90), (.032, 1.93), (.032, 2.01), (.020, 2.03), (.030, 2.07), (.022, 2.11), (0, 2.12)], (x, .08, 0), OILED, s("po", x), 26, along=True); beam(b, (x, y0 - .10, .035), (x, y1 + .24, .035), .060, .070, OILED, s("ft", x), **TM)
        [beam(b, (x, .08 + e * .30, .070), (x, .08 + e * .026, .50), .030, .040, OILED, s("br", x, e), up=X, **TKL) for e in (-1, 1)]; beam(b, (x, -.225, zr), (x, .36, zr), .030, .046, OILED, s("ar", x), **TKL)
    YR = (-.20, .08, .335); [beam(b, (-hx - .05, y, zr + .036), (hx + .05, y, zr + .036), .030, .036, OILED, s("rl", y), **TKL) for y in YR]
    kinds = ("slice", "apricot", "fig", "slice", "plum", "slice", "fig", "apricot"); hk = lambda p, k: tube(b, path(0, [p + A([0, 0, .034]), p + A([0, 0, .012]), p + A([0, -.011, -.004]), p + A([0, 0, -.015]), p + A([0, .010, -.006])], 0, 12), .0028, IRON, 7, s("hk", k))
    for i in range(4):                                                                        # garlands in deep loops along the front rail
        x0, x1 = -hx + .10 + i * .545, -hx + .10 + (i + 1) * .545; p0, p1 = A([x0 + .003, YR[0], zr - .0135]), A([x1 - .003, YR[0], zr - .0135]); fruit_string(b, catena(p0, p1, (.42, .55, .47, .58)[i], 33), kinds[i], s("g", i), .0018, .035, .03)
    [hk(A([-hx + .10 + i * .545, YR[0], zr]), ("a", i)) for i in range(5)]
    for i in range(3): x0, x1 = -hx + .20 + i * .72, -hx + .20 + i * .72 + .56; p0, p1 = A([x0, YR[1], zr - .0135]), A([x1, YR[1], zr - .0135]); [hk(A([x, YR[1], zr]), ("b", i, x)) for x in (x0, x1)]; fruit_string(b, catena(p0, p1, (.60, .52, .64)[i], 33), kinds[4 + i], s("h", i), .0018, .035, .03)
    a = .20; zt = .74                                                                         # sloping trays under the garlands
    for x in (-hx, hx): beam(b, (x, y0, zt - .10), (x, y1 + .06, zt - .10 + (y1 + .06 - y0) * math.tan(a)), .050, .060, OILED, s("tb", x), **TKL); beam(b, (x, y0 + .03, .07), (x, y0 + .03, zt - .125), .046, .046, OILED, s("tl", x), up=X, **TKL)
    for y in (y0 + .04, y1): beam(b, (-hx, y, zt - .056 + (y - y0) * math.tan(a)), (hx, y, zt - .056 + (y - y0) * math.tan(a)), .046, .036, OILED, s("tr", y), **TKL)
    R = rot("x", a); W = .66; H = .085; L = .565; g = np.random.default_rng(s("tray"))
    for i, (kd, r_, n) in enumerate((("dried", .029, 60), ("fig", .0225, 62), ("quince", .0215, 70), ("plum", .0205, 76))):
        q = PBuf(); crate(q, (0, 0, 0), L, W, H, s("cr", i), 1, floor=5); mound = lambda x, y: .012 * math.cos(x * 5) * math.cos(y * 4.2); bed = straw_bed(q, -L / 2 + .013, L / 2 - .013, -W / 2 + .013, W / 2 - .013, .0225, .020, s("bd", i), CANVAS, .06, mound)
        if kd == "dried":
            for k in range(n): x, y = -L / 2 + .068 + (k % 7) * .0715 + g.normal(0, .004), -W / 2 + .050 + (k // 7) * .0690 + g.normal(0, .004); fruit(q, (x, min(y, W / 2 - .046), bed(x, y) + .016), r_ * g.uniform(.92, 1.08), "dried", s("d", i, k), unit([g.normal(0, .08), -.55, 1]), 12, False, 1.)
        else: pile(q, s("p", i), in_rect(-L / 2 + .013, L / 2 - .013, -W / 2 + .013, W / 2 - .013, .027), (-L / 2, L / 2, -W / 2, W / 2), n, [(kd, r_, 1)], bed, H + .06, cone=.05, nseg=7, lie=.6, stem=False)
        c = A([-.8775 + i * .585, (y0 + y1) / 2 + .02, zt - .036 + (y1 - y0 + .04) / 2 * math.tan(a)]); b.merge(q.xform(R, c)); n_ = R @ -Y; f = c + R @ A([0, -W / 2, H * .52]); slate(b, f + n_ * .010, .120, .062, s("sl", i), ("apple", "onion", "pear", "apple")[i], 2 + i, np.stack([X, R @ Z, n_], 1), .010, .006)
    return res(b, [box_hull(-hx - .05, hx + .05, y0 - .04, y1 + .12, 0, zt + .22), box_hull(-hx - .05, hx + .05, -.24, .36, 1.35, 2.05), *[box_hull(x - .04, x + .04, -.05, .20, zt + .2, 2.12) for x in (-hx, hx)]], pivot=FLOOR, view=GV, close=dict(at=(-.30, -.28, 1.46), dist=1.50, az=-106, pitch=4), notes="Stand for dried fruit: seven garlands in deep loops on two rails, four sloping trays with loose apple slices, figs, apricots and plums below. No fruit rests on the sellers' side.")

@lean(.65)
def flour_cask(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); zc, R, L = 1.02, .385, .86; w = .40
    for x in (-w, w):                                                                         # heavy timber stand
        for y in (-w, w): beam(b, (x * 1.06, y * 1.06, 0), (x, y, zc - .10), .085, .085, OILED, s("lg", x, y), up=X, **TM)
        beam(b, (x, -w - .06, zc - .060), (x, w + .06, zc - .060), .080, .085, OILED, s("t1", x), **TM); beam(b, (x * 1.045, -w, .30), (x * 1.045, w, .30), .050, .070, OILED, s("t2", x), **TM); [beam(b, (x * 1.01, e * w * .92, zc - .36), (x * 1.0, e * w * .30, zc - .11), .040, .055, OILED, s("bc", x, e), up=X, **TM) for e in (-1, 1)]
    beam(b, (-w, w * 1.045, .30), (w, w * 1.045, .30), .050, .070, OILED, s("t3"), **TM); [beam(b, (-w - .07, y, zc - .012), (w + .07, y, zc - .012), .100, .036, OILED, s("bd", y), **TM) for y in (-.335, -.225, .225, .335)]
    barrel(b, (0, 0, zc + .0065), R, L, s("ca"), 22, .10, hoops=(.05, .16, .30, .70, .84, .95), hoop=.040, head=(False, True), chime=.040)
    q = PBuf(); lid(q, R * .80, .022, 0, s("ld")); b.merge(q.xform(rot("z", .4), (0, 0, zc + .0065 + L - .040)))
    frustum(b, zc + .055, .165, .165, zc - .165, .070, .070, .010, GIRON, s("hp")); [beam(b, (e * .172, -.180, zc + .040), (e * .172, .180, zc + .040), .030, .008, GIRON, s("hf", e), **KG) for e in (-1, 1)]; [beam(b, (-.180, e * .172, zc + .040), (.180, e * .172, zc + .040), .030, .008, GIRON, s("hg", e), **KG) for e in (-1, 1)]           # chute under the cask
    zg = zc - .176; [beam(b, (e * .083, -.150, zg), (e * .083, .100, zg), .020, .030, GIRON, s("gr", e), **KG) for e in (-1, 1)]; beam(b, (0, -.225, zg), (0, .080, zg), .142, .009, OILED, s("gt"), **OK); rnd(b, [(0, 0), (.010, 0), (.009, .020), (.016, .034), (.015, .044), (0, .048)], (0, -.224, zg), BRASS, s("gk"), 18, axis=-Y)          # slide gate
    frustum(b, zg - .012, .066, .066, zg - .090, .066, .066, .006, GIRON, s("sp"))
    zh = zg - .040; a = np.linspace(0, 2 * np.pi, 37)[:-1]; Rk = .165                           # sack hangs on four hooks under the spout
    for e in (-1, 1): beam(b, (-w, e * .150, zh + .040), (w, e * .150, zh + .040), .036, .036, OILED, s("sb", e), **TM)
    prof = [(Rk * 1.00, zh - .012), (Rk * .97, zh - .06), (Rk * .92, zh - .13), (Rk * .98, zh - .26), (Rk * 1.12, zh - .40), (Rk * 1.18, zh - .54), (Rk * 1.02, zh - .625), (Rk * .55, zh - .650), (0, zh - .655)]
    G = A([[(r * math.cos(t) * (1 + .05 * math.sin(4 * t + .8) * (z > zh - .3)), r * math.sin(t) * (1 + .05 * math.sin(4 * t + .8) * (z > zh - .3)), z + (.014 * math.cos(4 * t) - .010 if j == 0 else 0)) for j, (r, z) in enumerate(prof[:-1])] for t in np.linspace(0, 2 * np.pi, 37)]); cloth(b, G, JUTE, s("sk"), .0040, up=-Y); rnd(b, [(0, zh - .660), (Rk * .56, zh - .650), (Rk * .56, zh - .646), (0, zh - .652)], (0, 0, 0), JUTE, s("sb2"), 24); rnd(b, [(Rk * .985, zh - .290), (Rk * .5, zh - .235), (0, zh - .215)], (0, 0, 0), FLOUR, s("sf"), 26)
    for i in range(4): t = i * np.pi / 2 + np.pi / 4; d = A([math.cos(t), math.sin(t), 0]); p = d * Rk * 1.03 + Z * (zh - .032); y_ = math.copysign(.150, d[1]); tube(b, path(0, [(p[0], y_, zh + .040), p + Z * .042 + d * .004, p + d * .012 + Z * .008, p - Z * .006, p - d * .016 + Z * .004], 0, 14), .0036, IRON, 7, s("hk", i))
    for i in range(3):                                                                        # three steps for filling
        z = .27 * (i + 1); y = .98 - .165 * i; top_boards(b, -.279, .279, y - .115, y + .115, z, .028, 2, s("sd", i), TIMBER)
    for e in (-1, 1):                                                                         # frame of the steps: three posts and a bearer under every tread on each side
        x = e * .250; [beam(b, (x, y, 0), (x, y, z), .040, .040, TIMBER, s("sg", e, y), up=X, **TM) for y, z in ((.560, .738), (.915, .468), (1.075, .198))]
        [beam(b, (x, .540, z - .0225), (x, y, z - .0225), .040, .045, TIMBER, s("sr", e, y), **TM) for y, z in ((.765, .783), (.935, .513), (1.095, .243))]
    beam(b, (-.23, .560, .40), (.23, .560, .40), .030, .045, TIMBER, s("sx"), **TM)
    scoop(b, (.30, -.36, zc + .012), rot("z", 2.6), s("sc"), OILED, .17, .044); slate(b, (-w, -w - .0665, zc - .058), .120, .070, s("sl"), "loaf", 0, XZY, .010, .006)
    return res(b, [disc_hull(R + .005, zc, zc + L + .03, 14), box_hull(-w - .08, w + .08, -w - .07, w + .07, zc - .11, zc + .01), *[box_hull(x * 1.03 - .05, x * 1.03 + .05, y * 1.03 - .05, y * 1.03 + .05, 0, zc - .1) for x in (-w, w) for y in (-w, w)], disc_hull(Rk * 1.15, zh - .66, zh + .02, 10), box_hull(-.275, .275, .54, 1.10, 0, .27), box_hull(-.275, .275, .54, .93, .27, .54), box_hull(-.275, .275, .54, .765, .54, .81)], pivot=FLOOR, view=dict(GV, eye=1.55), close=dict(at=(0, -.10, zg - .02), dist=1.25, az=-112, pitch=4), notes="Common flour cask of the bakers: it stands on a timber frame, an iron chute with a wooden slide gate fills a sack that hangs on four hooks. Three steps at the back for refilling.")

@lean(.65)
def bread_cart(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); g = np.random.default_rng(seed); hx, hy, zb = .80, .42, .60
    for y in (-hy + .05, hy - .05): beam(b, (-hx, y, zb - .035), (hx + .62, y * .80, zb + .10), .050, .070, HULLG, s("ch", y), **TM); rod(b, (hx + .44, y * .835, zb + .060), (hx + .66, y * .79, zb + .108), .0195, OILED, s("hn", y), 14)
    for x in (-hx + .04, -.10, hx - .04): beam(b, (x, -hy + .05, zb - .035 + (x + hx) * .0945), (x, hy - .05, zb - .035 + (x + hx) * .0945), .050, .060, HULLG, s("cr", x), **TM)
    xw = -.12; RW = .43; [spoked_wheel(b, (xw, e * (hy + .085), RW), RW, s("w", e), 12, .042, HULLG, .050, .062, .150, Y * e, .010, .022) for e in (-1, 1)]; rod(b, (xw, -hy - .14, RW), (xw, hy + .14, RW), .0175, IRON, s("ax"), 14); [beam(b, (xw, y, RW), (xw, y, zb + .01), .050, .045, HULLG, s("ab", y), up=X, **TM) for y in (-hy + .05, hy - .05)]
    for y in (-hy + .09, hy - .09): beam(b, (hx - .06, y, 0), (hx - .10, y, zb + .06), .040, .040, OILED, s("lg", y), up=X, **TM)
    beam(b, (hx - .075, -hy + .09, .25), (hx - .075, hy - .09, .25), .030, .036, OILED, s("lb"), **TM)
    z0 = zb + .150; boards(b, (-hx, -hy, zb + .03), (hx, -hy, zb + .03), Z, z0 - zb - .02 + .10, s("bf"), HULLG, (.12, .16), .018); boards(b, (-hx, hy, zb + .03), (hx, hy, zb + .03), Z, z0 - zb - .02 + .42, s("bk"), HULLG, (.12, .16), .018)
    for e in (-1, 1): [beam(b, (e * (hx - .010), ya, (za + zc_) / 2), (e * (hx - .010), hy - .008, (za + zc_) / 2), .020, zc_ - za - .0015, HULLG, s("sd", e, za), **TM) for ya, za, zc_ in ((-hy + .008, zb + .03, z0 + .08), (hy - .556, z0 + .08, z0 + .24), (hy - .291, z0 + .24, z0 + .40))]          # stepped side boards
    ST = ((-.265, z0, .290), (.010, z0 + .150, .270), (.265, z0 + .300, .250)); hi = hx - .025                     # three steps, each with a cloth
    for i, (y, z, d) in enumerate(ST):
        beam(b, (-hi, y, z - .010), (hi, y, z - .010), d, .020, PINE, s("st", i), **TKL)
        if i: beam(b, (-hi, y - d / 2 + .010, z - .095), (hi, y - d / 2 + .010, z - .095), .016, .152, PINE, s("rs", i), **TKL)
        yf = y - d / 2 if i else -hy + .012; m = (CANVAS, YELLOW, CANVAS)[i]; edge = [(y + d / 2 - .030, z + .0025), (yf + .010, z + .0025), (yf - .0035, z - .004), (yf - .0055, z - .075)] if i else [(y + d / 2 - .030, z + .0025), (yf + .012, z + .0025), (yf + .0085, z + .012), (yf + .0070, z + .0665), (yf + .001, z + .0855), (yf - .012, z + .0865), (yf - .0245, z + .080), (yf - .0255, z - .020)]
        over(b, -hi + .010, hi - .010, edge, m, s("cl", i), .004, 49, free=.06)
    T0 = [z + .0045 for _, z, _ in ST]
    for i in range(5): bread(b, (-.62 + .268 * i, -.276 + .012 * (i % 2), T0[0]), .225, .125, .092, s("a", i), 1.45 + .10 * (-1) ** i, 4) if i != 2 else [bread(b, (-.62 + .268 * i + dx, -.340 + dy, T0[0] + dz), .094, .090, .068, s("r", dx, dy, dz), g.uniform(0, 3), 0, 0., True) for dx, dy, dz in ((-.050, 0, 0), (.050, .004, 0), (-.052, .096, 0), (.048, .100, 0), (.0, .050, .0455))]
    for i in range(6): bread(b, (-.63 + .235 * i, .000 + .010 * (i % 2), T0[1]), .195, .188, .098, s("b", i), g.uniform(0, 3), 2 + i % 2, 0., True) if i % 3 != 1 else plaited(b, (-.63 + .235 * i, -.010, T0[1]), .215, .046, s("p", i), 1.35)
    [ring_loaf(b, (-.625 + .200 * (i % 4), .262, T0[2] + .040 * (i // 4)), .068, .0280, s("c", i), 0., g.uniform(0, 3)) for i in range(7)]
    xb = .50; q = PBuf(); c = np.linspace(0, 2 * np.pi, 73)[:-1]; weave_form(q, np.stack([.182 * np.cos(c), .116 * np.sin(c)], 1), lambda t: .84 + .16 * t, .19, s("bk2"), 14, .0085, step=2.05); b.merge(q.xform(t=(xb, .262, T0[2])))          # basket with long loaves standing in it
    for i in range(7): x, y = (-.075 + .025 * i), (-.034 if i % 2 else .034); d = unit([(i - 3) * .030 + g.normal(0, .006), -.03 + .06 * (i % 2 == 0), 1]); L = .40 + .05 * (i % 3); bread(b, A([xb + x, .262 + y, T0[2] + .024]) + d * L / 2, L, .050, .048, s("l", i), 0., 5, 0., False, np.stack([d, unit(np.cross(d, np.cross(Y, d))), unit(np.cross(d, unit(np.cross(d, np.cross(Y, d)))))], 1))
    slate(b, (.56, -hy - .0165, zb + .125), .170, .110, s("sl"), "loaf", 4); [bolt(b, (.56 + e * .094, -hy - .012, zb + .180), -Y, .005, seed) for e in (-1, 1)]
    return res(b, [box_hull(-hx, hx, -hy - .02, hy + .02, zb - .02, z0 + .10), box_hull(-hx, hx, -.13, hy + .02, z0 + .10, z0 + .25), box_hull(-hx, hx, .13, hy + .02, z0 + .25, z0 + .42), *[box_hull(xw - RW, xw + RW, e * (hy + .085) - .06, e * (hy + .085) + .06, .10, RW * 1.75) for e in (-1, 1)], box_hull(hx - .10, hx - .04, -hy + .07, hy - .07, 0, zb), box_hull(hx, hx + .66, -.33, .33, zb + .02, zb + .13)], pivot="centre of the box at ground level; the front is on -Y (Unreal: +Y), the handles point to +X", view=dict(GV, eye=1.60, az=-114), close=dict(at=(-.10, -.20, z0 + .10), dist=1.35, az=-108, pitch=30), notes="Bread cart with three cloth-covered steps: large loaves and rolls in front, round and plaited loaves in the middle, ring loaves and a basket of long loaves at the back. Two spoked wheels and a leg; the wheels do not turn.")

@lean(.65)
def cheese_wall(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); g = np.random.default_rng(seed); hx, H = 1.00, 1.92; yb, yf = .52, .12; ZS = (.60, 1.02, 1.44)
    for x in (-hx, 0, hx): [beam(b, (x, y, 0), (x, y, H), .050, .050, OILED, s("po", x, y), up=X, **TKL) for y in (yb, yf)]; [beam(b, (x, yf, z), (x, yb, z), .034, .050, OILED, s("cr", x, z), **TKL) for z in (.16, *[z - .048 for z in ZS], H - .03)]
    for y in (yb, yf): beam(b, (-hx - .03, y, H - .025), (hx + .03, y, H - .025), .044, .050, OILED, s("tp", y), **TKL)
    top_boards(b, -hx - .05, hx + .05, yf - .06, yb + .04, H + .020, .020, 3, s("rf"), OILED); boards(b, (-hx, yb + .030, .14), (hx, yb + .030, .14), Z, H - .20, s("bk"), PINE, (.14, .18), .014)
    top_boards(b, -hx + .025, hx - .025, yf - .02, yb + .015, .205, .022, 3, s("fl"), OILED)
    for z in ZS:                                                                              # two rails per row; the wheels stand on edge between them
        for y in (yf + .075, yb - .110): beam(b, (-hx, y, z), (hx, y, z), .046, .050, OILED, s("ra", z, y), **TKL)
    for r_, z in enumerate(ZS):
        x = -hx + .05; k = 0
        while x < hx - .10:
            t, Rw = (.082, .078, .095, .070)[(k + r_) % 4], (.168, .160, .172, .150)[(k * 2 + r_) % 4]
            if x < 0 < x + t + .040: x = .040; continue
            d = (yb - .110 - yf - .075) / 2; ys = (yf + yb - .035) / 2; zc = z + .025 + math.sqrt((Rw + .002) ** 2 - (d - .023) ** 2)
            if not (r_ == 1 and k in (4, 5)): q = PBuf(); cheese(q, (0, 0, 0), Rw, t, (0, 1, 2, 1)[(k + r_) % 4], s("w", r_, k), 0., 0., .05); b.merge(q.xform(rot("x", (k * 1.7) % 6.28) @ np.stack([Y, Z, X], 1), (x, ys, zc)))
            x += t + .022 + .010 * (k % 3); k += 1
    for i, x in enumerate((-.74, -.30, .28, .74)):                                             # big wheels lie flat at the bottom
        for j in range(2 if i != 1 else 1): cheese(b, (x + .01 * j, (yb + yf) / 2 - .03 + .008 * j, .205 + .118 * j), .185 - .008 * j, .115, (2, 1, 0, 2)[(i + j) % 4], s("f", i, j), 0., g.uniform(0, 6), .05)
    tx, ty, tz = .02, -.40, .86; top_boards(b, -.78, .82, ty - .27, ty + .25, tz, .036, 4, s("tt"), OILED); [beam(b, (tx + e * .68, ty + k * .20, 0), (tx + e * .68, ty + k * .20, tz - .036), .058, .058, OILED, s("tl", e, k), up=X, **TKL) for e in (-1, 1) for k in (-1, 1)]; [beam(b, (tx - .68, ty + k * .20, tz - .080), (tx + .68, ty + k * .20, tz - .080), .028, .085, OILED, s("ta", k), **TKL) for k in (-1, 1)]; [beam(b, (tx + e * .68, ty - .20, tz - .080), (tx + e * .68, ty + .20, tz - .080), .028, .085, OILED, s("te", e), **TKL) for e in (-1, 1)]; beam(b, (tx - .68, ty, .22), (tx + .68, ty, .22), .040, .050, OILED, s("ts"), **TKL); [beam(b, (tx + e * .68, ty - .20, .22), (tx + e * .68, ty + .20, .22), .036, .050, OILED, s("tz", e), **TKL) for e in (-1, 1)]
    bx, by = -.38, ty - .02; lathe(b, [(0, 0), (.225, 0), (.230, .005), (.230, .022), (.225, .027), (0, .027)], (bx, by, tz), Z, 40, PINE, s("bo"), closed=False)                                 # wire cutter: board, slotted post, wire with two grips
    cheese(b, (bx, by, tz + .027), .178, .098, 1, s("hc"), np.pi, -np.pi / 2, .05); wedge(b, (bx + .010, by - .060, tz + .027), .165, .092, 1, s("wd"), .50, -1.15)
    rod(b, (bx, by + .212, tz + .020), (bx, by + .212, tz + .155), .0060, BRASS, s("wr"), 10); tube(b, path(0, [(bx, by + .212, tz + .150), (bx + .13, by + .165, tz + .115), (bx + .235, by + .030, tz + .060), (bx + .262, by - .10, tz + .020)], 0, 20), .0011, IRON, 5, s("wi")); rod(b, (bx + .225, by - .128, tz + .0125), (bx + .30, by - .072, tz + .0125), .0120, OILED, s("wg"), 14)
    for i, (x, y, Rr, h, k, cut) in enumerate(((.12, ty + .06, .120, .075, 0, .9), (.40, ty - .06, .125, .082, 2, 1.3), (.66, ty + .08, .100, .070, 1, 0.))): lathe(b, [(0, 0), (Rr + .030, 0), (Rr + .030, .0008), (0, .0010)], (x, y, tz), Z, 9, WRAPP, s("pp", i), closed=False, grime=.1); cheese(b, (x, y, tz + .0010), Rr, h, k, s("tc", i), cut, -1.4 + .3 * i, .05)
    k = PBuf(); [rod(k, (e * .098, 0, .030), (e * .222, 0, .030), .0110, OILED, s("kg", e), 12) for e in (-1, 1)]; slab(k, [(-.115, .004), (.115, .004), (.108, .034), (.094, .040), (-.094, .040), (-.108, .034)], (A([0, .0014, 0]), XZY), .0028, IRON, s("kb"), r=.0008); b.merge(k.xform(rot("z", .15) @ rot("x", 1.45), (.185, ty - .175, tz + .0082)))                 # two-handled cheese knife lies flat
    for i, (x, kd, n) in enumerate(((-.50, "cheese", 6), (.50, "cheese", 9))): slate(b, (x, yf - .0400, H - .115), .170, .120, s("sl", i), kd, n); [tube(b, [(x + e * .07, yf - .036, H - .040), (x + e * .07, yf - .030, H - .012)], .0024, ROPE, 6, s("sr", i, e)) for e in (-1, 1)]
    return res(b, [box_hull(-hx - .05, hx + .05, yf - .06, yb + .045, 0, H + .02), box_hull(-.78, .82, ty - .27, ty + .25, tz - .13, tz + .13), *[box_hull(tx + e * .68 - .03, tx + e * .68 + .03, ty - .23, ty + .23, 0, tz - .13) for e in (-1, 1)]], pivot=FLOOR, view=dict(GV, eye=1.60, az=-114), close=dict(at=(-.05, -.30, .98), dist=1.45, az=-106, pitch=18), notes="Cheese seller's wall: three rows of wheels standing on edge, big wheels lying at the bottom, cutting table in front with a wire cutter on a round board and three cheeses on paper. Table and rack are one mesh.")

DESK = dict(z=.905, y=.286, w=.46, h=.110, L=.40)
@lean(.6)
def cash_desk(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, hy, zt = .58, .31, 1.05; yf = -hy + .030; dz, dw, dh = DESK["z"], DESK["w"], DESK["h"]
    for x in (-hx + .030, hx - .030): [beam(b, (x, y, 0), (x, y, zt - .035), .060, .060, HULLG, s("po", x, y), up=X, **TKL) for y in (yf, hy - .030)]
    top_boards(b, -hx - .045, hx + .045, -hy - .060, hy + .035, zt, .035, 4, s("tp"), OILED)
    for z, h in ((.075, .15), (zt - .080, .09)): beam(b, (-hx + .055, yf - .002, z), (hx - .055, yf - .002, z), .046, h, HULLG, s("rf", z), **TKL)
    for i in range(3):                                                                        # panelled front: three fields with raised middle
        x0, x1 = -hx + .060 + i * .3467, -hx + .060 + (i + 1) * .3467; prism(b, [(.14, -x0), (.14, -x1), (zt - .115, -x1), (zt - .115, -x0)][::-1], (A([0, yf + .012, 0]), np.stack([Z, -X, -Y], 1)), .014, HULLG, s("pn", i)); xa, xb_ = x0 + (.026 if i else .012), x1 - (.026 if i < 2 else .012); m = .038
        hull_panel(b, xa + m, xb_ - m, .15 + m, zt - .125 - m, yf - .003, s("pr", i))
        if i: beam(b, (x0, yf - .002, .15), (x0, yf - .002, zt - .125), .050, .046, HULLG, s("st", i), up=Y, **TKL)
    for e in (-1, 1): boards(b, (e * (hx - .018), yf + .028, .03), (e * (hx - .018), hy - .058, .03), Z, zt - .070, s("sd", e), HULLG, (.13, .17), .016)
    beam(b, (-hx + .058, -hy - .012, .018), (hx - .058, -hy - .012, .018), .034, .036, OILED, s("ft"), **TKL); rod(b, (-hx + .02, -hy - .095, .165), (hx - .02, -hy - .095, .165), .0135, BRASS, s("fr"), 14); [strut(b, [(x, -hy + .012, .238), (x, -hy - .060, .222), (x, -hy - .095, .174)], .0085, s("fb", x), BRASS, 10) for x in (-.545, -.1733, .1733, .545)]          # foot rail
    top_boards(b, -hx + .03, hx - .03, yf + .03, hy - .03, .32, .020, 3, s("sh"), PINE); z0, z1 = dz - dh / 2 - .012, dz + dh / 2 + .010              # seller's side: opening for the drawer, open shelf below
    beam(b, (-hx + .055, hy - .030, z0 - .016), (hx - .055, hy - .030, z0 - .016), .046, .032, HULLG, s("db"), **TKL); beam(b, (-hx + .055, hy - .030, zt - .045), (hx - .055, hy - .030, zt - .045), .046, .020, HULLG, s("dt"), **TKL)
    for e in (-1, 1): prism(b, [(e * (dw / 2 + .006), z0), (e * (hx - .058), z0), (e * (hx - .058), z1 + .008), (e * (dw / 2 + .006), z1 + .008)][::e], (A([0, hy - .012, 0]), XZY), .030, HULLG, s("ds", e)); beam(b, (e * (dw / 2 + .006), yf + .04, z0 - .010), (e * (dw / 2 + .006), hy - .05, z0 - .010), .036, .020, PINE, s("dr", e), **TKL)
    yg = -.150; W = .50; zg, ze, H = zt, zt + .36, .20; arch = lambda x: ze + H * math.sqrt(max(1 - (x / W) ** 2, 0)); a = np.linspace(np.pi, 0, 33)          # brass grille with an arched head
    for e in (-1, 1): lathe(b, [(0, 0), (.026, 0), (.026, .008), (.016, .018), (.0125, .036), (.0125, ze - zt), (0, ze - zt)], (e * W, yg, zt), Z, 20, BRASS, s("gp", e), closed=False)
    tube(b, A([[W * math.cos(t), yg, ze + H * math.sin(t)] for t in a]), .0115, BRASS, 11, s("ga")); rod(b, (-W, yg, zt + .185), (W, yg, zt + .185), .0065, BRASS, s("g1"), 10); rod(b, (-W, yg, ze), (W, yg, ze), .0065, BRASS, s("g2"), 10)
    for i in range(1, 16): x = -W + i * W / 8; rod(b, (x, yg, zt + (.185 if abs(x) < .145 else 0)), (x, yg, arch(x)), .0042, BRASS, s("gb", i), 8)
    for i in range(-3, 4): x = i * W / 4; loop(b, (x, yg, zt + .272), .0420, .0032, Y, BRASS, s("gr", i), 24, 6)
    beam(b, (-.145, yg, zt + .185), (.145, yg, zt + .185), .030, .018, BRASS, s("gl"), **KG); lathe(b, [(0, 0), (.115, 0), (.125, .010), (.119, .013), (.108, .005), (0, .004)], (0, yg - .010, zt), Z, 34, BRASS, s("ps"), closed=False); [coin(b, (x, yg - .010 + y, zt + .0040), .012, m, s("pc", x), unit([.02, .03, 1])) for x, y, m in ((-.045, -.055, BRASS), (-.010, -.072, IRON), (.035, -.050, KCOP))]          # pay dish
    q = PBuf(); prism(q, [(-.160, -.085), (.160, -.085), (.160, .085), (-.160, .085)], (A([0, 0, .010]), X3), .010, OILED, s("ct")); [beam(q, (-.165, e * .088, .016), (.165, e * .088, .016), .010, .032, OILED, s("c1", e), **OK) for e in (-1, 1)]; [beam(q, (x, -.083, .016), (x, .083, .016), .008, .028, OILED, s("c2", x), **OK) for x in (-.161, -.083, 0, .083, .161)]          # tray with four troughs of coins on edge
    for i, (x, m, r) in enumerate(((-.122, BRASS, .0145), (-.0415, KCOP, .0170), (.0415, IRON, .0150), (.122, BRASS, .0170))): n = (24, 17, 27, 13)[i]; [coin(q, (x, -.079 + .0058 * j, .0105 + r), r, m, s("co", i, j), unit([0, 1, .10])) for j in range(n)]
    b.merge(q.xform(rot("z", .08), (-.29, .070, zt))); bk = PBuf()                               # open book with blank pages
    for e in (-1, 1): G = A([[(e * (.004 + .150 * u), y, .006 + .016 * math.sin(np.pi * min(u * 1.15, 1)) ** .8 * (1 - .35 * u) + .002) for u in np.linspace(0, 1, 9)] for y in (-.105, 0, .105)]); slab_grid(bk, G if e < 0 else G[::-1], .0075, CREAM, s("pg", e), grime=.12); prism(bk, [(e * .002, -.111), (e * .160, -.111), (e * .160, .111), (e * .002, .111)][::e], (A([0, 0, .0045]), X3), .0045, LEATHER, s("cv", e))
    b.merge(bk.xform(rot("z", -.06), (.135, .095, zt))); rod(b, (.03, .240, zt + .0045), (.20, .262, zt + .0045), .0042, OILED, s("pen"), 8)
    P = [(W + .012, yg + .012, zt + .30), (W + .045, yg + .05, zt + .42), (W + .02, yg + .13, zt + .545), (W - .09, yg + .20, zt + .575), (W - .15, yg + .225, zt + .530)]; strut(b, P, .0070, s("la"), BRASS, 26, 9); block(b, (.034, .030, .040), (W + .006, yg + .004, zt + .300), mat=BRASS, seed=s("lc"), r=.003, step=.03, amp=.0002, grime=.4); lampshade(b, P[-1], (-.20, .10, -1), .085, .070, s("ls"))          # lamp over the book
    xb = .43; loop(b, (xb, -hy + .015, zt + .118), .014, .0030, X, BRASS, s("bl"), 16, 6); strut(b, [(xb, -hy - .010, zt), (xb, -hy - .012, zt + .09), (xb, -hy + .002, zt + .134), (xb, -hy + .015, zt + .1325)], .0060, s("bh"), BRASS, 18); bell(b, (xb, -hy + .015, zt + .1040), .036, s("be"), 28); rnd(b, [(0, 0), (.026, 0), (.026, .005), (.010, .010), (0, .010)], (xb, -hy - .010, zt), BRASS, s("bf"), 20)
    return res(b, [box_hull(-hx - .045, hx + .045, -hy - .06, hy + .035, 0, zt), box_hull(-W - .02, W + .05, yg - .03, yg + .03, zt, ze + H + .02), box_hull(-.46, .30, -.03, .20, zt, zt + .045)], pivot=FLOOR, view=dict(GV, eye=1.60, az=-116), close=dict(at=(.02, -.02, zt + .16), dist=1.12, az=-64, pitch=30), connections=[("drawer", (0, DESK["y"], dz), (0, 1, 0))], notes="Pay desk of the market hall, customers stand at the front: panelled front with a foot rail, arched brass grille with a gap for the money, pay dish, coin tray, blank account book, lamp and bell. The drawer on the seller's side is a separate mesh.")
def hull_panel(b, x0, x1, z0, z1, y, seed):
    """Raised field of a panel."""
    return block(b, (z1 - z0, .022, x1 - x0), ((x0 + x1) / 2, y + .005, (z0 + z1) / 2), np.stack([Z, Y, -X], 1), HULLG, seed=seed, r=.006, step=.2, amp=.0005, grime=.35)
@lean(.7)
def cash_drawer(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); w, h, L = DESK["w"], DESK["h"], DESK["L"]; fr = (A([0, 0, 0]), np.stack([-X, Z, Y], 1)); drawer(b, fr, -w / 2, w / 2, -h / 2, h / 2, HULLG, s("fr"), "cup"); wi, zb, hs = w - .030, -h / 2 + .012, h - .032
    for e in (-1, 1): beam(b, (e * (wi / 2 - .006), -.010, zb + hs / 2), (e * (wi / 2 - .006), -L, zb + hs / 2), .012, hs, PINE, s("sd", e), **OK)
    beam(b, (-wi / 2 + .012, -L + .006, zb + hs / 2), (wi / 2 - .012, -L + .006, zb + hs / 2), .012, hs, PINE, s("bk"), **OK); block(b, (wi - .024, L - .022, .008), (0, -L / 2 - .001, zb + .010), mat=PINE, seed=s("bt"), r=.0015, step=.12, amp=.0003)
    zf = zb + .014; yy = -.225; beam(b, (-wi / 2 + .013, yy, zf + .022), (wi / 2 - .013, yy, zf + .022), .008, .044, PINE, s("d0"), **OK); [beam(b, (x, -.012, zf + .022), (x, yy + .004, zf + .022), .008, .044, PINE, s("d", x), **OK) for x in (-.105, 0, .105)]
    g = np.random.default_rng(seed)
    for i, (x, m, r, n) in enumerate(((-.158, BRASS, .0125, 16), (-.0525, KCOP, .0145, 14), (.0525, IRON, .0130, 15), (.158, BRASS, .0150, 9))):          # coins lie in low heaps, each on its own height
        for k in range(n): q = math.sqrt((k + .5) / n); t = k * 2.4; coin(b, (x + .034 * q * math.cos(t), -.112 + .078 * q * math.sin(t), zf + .0010 + .0008 * (n - 1 - k)), r, m, s("c", i, k), unit([g.normal(0, .10), g.normal(0, .10), 1]))
    for i, (x, m) in enumerate(((-.11, LINEN), (.09, FLAX))): purse(b, (x, -.310, zf), .046 - .004 * i, m, s("pu", i))
    return res(b, [box_hull(-w / 2, w / 2, -.012, .032, -h / 2, h / 2), box_hull(-wi / 2, wi / 2, -L, 0, zb, zb + .02), *[box_hull(e * (wi / 2 - .006) - .007, e * (wi / 2 - .006) + .007, -L, 0, zb, zb + hs) for e in (-1, 1)]], pivot="middle of the closed front; it slides along +Y by up to 0.30 m (Unreal: -Y)", view=dict(SV(-.01, 55, .92, .62), az=62, ground_z=-.0605), close=dict(at=(0, -.15, 0), dist=.62, az=66, pitch=46), notes="Drawer of the pay desk with four coin compartments and two tied purses behind.")
def purse(b, c, r, mat, seed):
    """Small tied bag standing on its base."""
    rnd(b, [(0, 0), (r * .70, .002), (r, r * .45), (r * .96, r * .85), (r * .52, r * 1.35), (r * .24, r * 1.55), (r * .30, r * 1.75), (r * .50, r * 2.02), (r * .44, r * 2.04), (r * .20, r * 1.80), (0, r * 1.75)], c, mat, seed, 22); return wrap(b, A(c, float) + Z * r * 1.55, Z, r * .235, .0019, 3, .0036, seed)

@lean(.6)
def price_board(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); xp, H = 1.06, 2.62; w, z0, z1 = .985, .92, 2.20
    for x in (-xp, xp): cast_post(b, x, 0, 0, H - .16, s("po", x), .040); rnd(b, [(0, 0), (.050, 0), (.056, .020), (.040, .036), (.020, .050), (.028, .070), (.014, .098), (0, .105)], (x, 0, H - .162), GIRON, s("fi", x), 20)
    for z in (z0 + .035, z1 - .035): beam(b, (-w, 0, z), (w, 0, z), .058, .070, OILED, s("fr", z), **TKL)
    for x in (-w + .035, w - .035): beam(b, (x, 0, z0 + .07), (x, 0, z1 - .07), .070, .058, OILED, s("fv", x), up=Y, **TKL)
    for z in (z0 + .14, z1 - .14): [(beam(b, (e * (w - .012), 0, z), (e * (xp - .028), 0, z), .012, .050, GIRON, s("lg", e, z), **KG), beam(b, (e * (w - .11), -.0325, z), (e * (w + .002), -.0325, z), .006, .050, GIRON, s("lh", e, z), **KG), [bolt(b, (e * (w - x), -.0355, z), -Y, .0075, seed) for x in (.030, .080)]) for e in (-1, 1)]
    boards(b, (-w + .07, .010, z0 + .068), (w - .07, .010, z0 + .068), Z, z1 - z0 - .136, s("bk"), PINE, (.13, .17), .014)
    KN = (("apple", 6), ("pear", 9), ("carrot", 3), ("onion", 4), ("fish", 12), ("loaf", 7), ("cheese", 11), ("egg", 5), ("herb", 2), ("squash", 8), ("jug", 10), ("sack", 14))
    for k, (kd, n) in enumerate(KN):                                                          # twelve slates hang on brass hooks, three rows of four
        i, j = k % 4, k // 4; x, z = -.660 + .440 * i, z1 - .265 - .372 * j; c = A([x, -.0205, z]); slate(b, c, .340, .250, s("sl", k), kd, n, XZY, .022, .009)
        for e in (-1, 1): p = A([x + e * .13, -.0215, z + .1535]); loop(b, p, .0085, .0022, Y, BRASS, s("rg", k, e), 14, 6); rod(b, p + A([0, .025, .0062 - .0022]), p + A([0, -.010, .0062 - .0022]), .0028, BRASS, s("pn", k, e), 8); blob(b, p + A([0, -.011, .0040]), (.0052, .0045, .0052), BRASS, s("pk", k, e), 1, 0.)
    zs = z0 + .070; beam(b, (-w + .02, -.098, zs - .012), (w - .02, -.098, zs - .012), .135, .024, OILED, s("sf"), **TKL); beam(b, (-w + .02, -.168, zs + .004), (w - .02, -.168, zs + .004), .014, .044, OILED, s("sl"), **TKL); [(beam(b, (x, -.032, z0 + .006), (x, -.032, zs - .026), .022, .006, GIRON, s("sa", x), up=Y, **KG), strut(b, [(x, -.034, z0 + .014), (x, -.075, z0 + .022), (x, -.125, zs - .030), (x, -.150, zs - .024)], .0060, s("sb", x), n=10)) for x in (-.78, 0, .78)]          # chalk shelf
    q = PBuf(); tray(q, .17, .085, .045, s("cb")); g = np.random.default_rng(seed); [rod(q, (-.070 + .012 * k, -.028 + g.normal(0, .002), .0140), (-.070 + .012 * k + g.normal(0, .003), .024, .0140), .0055, WHITE, s("ck", k), 9) for k in range(12)]; b.merge(q.xform(rot("z", .05), (-.52, -.095, zs)))
    folded(b, (.40, -.095, zs), .15, .10, .030, 3, s("rag"), FLAX); block(b, (.120, .055, .024), (.62, -.098, zs + .031), mat=OILED, seed=s("eb"), r=.005, step=.03, amp=.0004); block(b, (.112, .050, .018), (.62, -.098, zs + .0095), mat=WOOL, seed=s("ew"), r=.004, step=.03, amp=.0008)          # wiping cloth and felt block
    zr, ya, ze = 2.50, .36, 2.36                                                              # small copper roof on two iron brackets
    for x in (-xp, xp): strut(b, [(x, -.05, 2.06), (x, -.16, 2.12), (x, -.27, 2.24), (x, -ya + .03, ze - .018)], .0090, s("rb", x), n=16); strut(b, [(x, .05, 2.06), (x, .16, 2.12), (x, .27, 2.24), (x, ya - .03, ze - .018)], .0090, s("rc", x), n=16); [beam(b, (x, 0, zr - .020), (x, e * ya, ze - .020), .030, .020, GIRON, s("rf", x, e), **KG) for e in (-1, 1)]
    for e in (-1, 1): ang(b, (-xp - .10, e * ya, ze - .012), (xp + .10, e * ya, ze - .012), s("pu", e), .024, .020)
    L = xp + .16
    for e in (-1, 1):
        n = unit([0, e * (zr - ze), ya]); P0, P1 = A([0, e * .004, zr]), A([0, e * (ya + .050), ze - (zr - ze) * .05 / ya]); G = A([[P0 + (P1 - P0) * v + X * x for v in (0, .33, .66, 1)] for x in (np.linspace(-L, L, 7) if e < 0 else np.linspace(L, -L, 7))]); slab_grid(b, G, .0022, COPPER, s("rs", e), grime=.4); [beam(b, P0 + X * x + n * .010, P1 + X * x + n * .010, .0065, .020, COPPER, s("sm", e, x), up=n, r=.0015, step=.12, amp=.0002, grime=.4) for x in np.linspace(-L + .01, L - .01, 7)]
    tube(b, [(-L - .01, 0, zr + .006), (0, 0, zr + .006), (L + .01, 0, zr + .006)], .0165, COPPER, 14, s("rg"), grime=.4)
    for x in (-.50, .50): strut(b, [(x, -ya + .02, ze - .024), (x, -ya - .06, ze - .010), (x, -ya - .19, ze - .010), (x, -ya - .260, ze - .050), (x, -ya - .260, ze - .080)], .0085, s("ln", x), n=22); lampshade(b, (x, -ya - .260, ze - .076), (0, .42, -1), .120, .085, s("ls", x))          # two enamel lamps throw light back on the board
    return res(b, [*[box_hull(x - .07, x + .07, -.07, .07, 0, H - .06) for x in (-xp, xp)], box_hull(-w, w, -.035, .035, z0, z1), box_hull(-w, w, -.175, -.03, z0, z0 + .10), box_hull(-L, L, -ya - .06, ya + .06, ze - .06, zr + .02)], pivot=FLOOR, view=GV, close=dict(at=(-.22, -.05, 1.62), dist=1.55, az=-104, pitch=2), notes="Market price board: twelve slates with chalk pictures and strokes instead of words and figures, each on two brass hooks; copper roof, two lamps, chalk shelf. The lamps have 2.10 m of clear height. The back is plain board.")
def tray(b, w, d, h, seed):
    """Small open box of thin boards."""
    prism(b, [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)], (A([0, 0, .008]), X3), .008, PINE, seed)
    for e in (-1, 1): beam(b, (-w / 2, e * (d / 2 + .003), h / 2), (w / 2, e * (d / 2 + .003), h / 2), .006, h, PINE, key_seed(seed, "l", e), **OK); beam(b, (e * (w / 2 - .003), -d / 2, h / 2), (e * (w / 2 - .003), d / 2, h / 2), .006, h - .001, PINE, key_seed(seed, "s", e), **OK)
    return b

@many(.55)
def butterfly_stall(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); g = np.random.default_rng(seed); hx, hy, zt = 1.80, .56, .78; xc, zg = 1.25, 2.26; Lr, yo, zo = 1.98, 1.30, 2.62
    for x in (-xc, xc):                                                                       # columns through the table, Y arms under the wings
        cast_post(b, x, 0, 0, zg - .055, s("po", x), .044, n=18)
        for e in (-1, 1): beam(b, (x, e * .055, zg - .050), (x, e * yo, zo - .052), .030, .044, GIRON, s("ar", x, e), **KL); strut(b, [(x, e * .040, 1.72), (x, e * .16, 1.86), (x, e * .42, 2.12), (x, e * .72, 2.36)], .0110, s("br", x, e), n=18); curl(b, [(x, e * .045, 2.03), (x, e * .13, 2.06), (x, e * .16, 2.135), (x, e * .115, 2.165), (x, e * .085, 2.125), (x, e * .115, 2.105)], .0075, s("cu", x, e), GIRON, 18, .7)
    for e in (-1, 1): ang(b, (-Lr, e * yo, zo - .020), (Lr, e * yo, zo - .020), s("pu", e), .030, .036); ang(b, (-Lr, e * .115, zg + .020), (Lr, e * .115, zg + .020), s("pi", e), .022, .030); ang(b, (-Lr, e * .70, 2.4195), (Lr, e * .70, 2.4195), s("pm", e), .020, .030)
    G = A([[(x, .105 * math.sin(t), zg + .040 - .080 * math.cos(t)) for t in np.linspace(-1.75, 1.75, 11)] for x in np.linspace(-Lr - .04, Lr + .04, 9)]); slab_grid(b, G, .0030, COPPER, s("gu"), grime=.45)                                                    # gutter in the middle
    for e in (-1, 1): prism(b, [(.105 * math.sin(t), -.080 * math.cos(t)) for t in np.linspace(-1.75, 1.75, 11)][::e], (A([e * (Lr + .038), 0, zg + .040]), YZX if e > 0 else np.stack([Y, Z, X], 1)), .003, COPPER, s("ge", e))
    for e, m in ((-1, YELLOW), (1, CANVAS)):                                                   # two wings of cloth fall to the gutter
        E = roof_cloth(b, ((-e * -Lr, e * yo, zo + .008), (-e * Lr, e * yo, zo + .008)), ((-e * -Lr, e * .085, zg + .042), (-e * Lr, e * .085, zg + .042)), m, s("cl", e), 45, 9, .020, 2, .003); T = A([[x, e * (yo + .001), zo + .010] for x in np.linspace(-Lr, Lr, 45)]) if e < 0 else A([[x, e * (yo + .001), zo + .010] for x in np.linspace(Lr, -Lr, 45)]); valance(b, T, .19, m, s("va", e), Y * e, .24, .045, .008, 5, .036, .004)
    xk = Lr - .10; lathe(b, [(.026, 0), (.030, 0), (.030, -.060), (.026, -.060)][::-1], (xk, 0, zg - .038), Z, 18, COPPER, s("ou")); chain(b, [(xk, 0, zg - .070), (xk, 0, 1.7), (xk, 0, 1.2), (xk, 0, .52)], .0085, s("ch")); stave_tub(b, (xk + .02, 0, 0), .165, .190, .36, 16, s("tb"), OILED, .018, (.08, .28))          # rain chain into a tub
    top_boards(b, -hx, hx, -hy, hy, zt, .030, 6, s("tt"), PINE)                                # one long table, goods on both sides
    for x in (-1.62, -.54, .54, 1.62): [beam(b, (x, e * (hy - .07), 0), (x, e * (hy - .07), zt - .03), .060, .060, OILED, s("lg", x, e), up=X, **TKL) for e in (-1, 1)]; beam(b, (x, -hy + .07, zt - .070), (x, hy - .07, zt - .070), .040, .080, OILED, s("tc", x), **TKL); beam(b, (x, -hy + .07, .16), (x, hy - .07, .16), .034, .056, OILED, s("tl", x), **TKL)
    for e in (-1, 1): beam(b, (-hx, e * (hy + .010), zt + .035), (hx, e * (hy + .010), zt + .035), .020, .130, HULLG, s("rm", e), **TKL); beam(b, (e * (hx + .010), -hy, zt + .035), (e * (hx + .010), hy, zt + .035), .020, .128, HULLG, s("re", e), **TKL)
    beam(b, (-hx, 0, zt + .065), (hx, 0, zt + .065), .022, .130, OILED, s("md"), **TKL)
    XB = np.linspace(-hx, hx, 6); [beam(b, (x, e * .011, zt + .045), (x, e * hy, zt + .045), .018, .090, OILED, s("dv", x, e), **TKL) for x in XB[1:-1] for e in (-1, 1)]; fr = [("cabbage",), ("onion", .042), ("leek",), ("beetroot",), ("squash", .085)]; ba = [("potato", .042), ("lettuce",), ("carrot",), ("turnip", .050), ("tomato", .036)]
    for e, row in ((-1, fr), (1, ba)):
        for i, f in enumerate(row):
            x0, x1 = XB[i] + .012, XB[i + 1] - .012; xm = (x0 + x1) / 2; y0, y1 = (-hy + .012, -.022) if e < 0 else (.022, hy - .012); sd = lambda *q: s("g", e, i, *q)
            if f[0] in ("cabbage", "lettuce"): R = .098 if f[0] == "cabbage" else .105; [(cabbage if f[0] == "cabbage" else lettuce)(b, sd(k), (x0 + .105 + .2125 * (k % 3) + g.normal(0, .004) + .02 * (k > 5), y0 + .115 + .27 * (k // 3) + g.normal(0, .006), zt + .009), R) for k in range(6)]
            elif f[0] == "leek":
                for k in range(6): x = x0 + .062 + .112 * k; q = PBuf(); leeks(q, sd(k), (0, 0, .20), .24, 7); [lathe(q, [(0, 0), (.018, .004), (.0165, .06), (.0150, .21), (0, .212)], (dx, dy, 0), Z, 10, CREAM, sd(k, dx), closed=False, grime=.15) for dx, dy in ((-.019, -.010), (.019, -.008), (0, .019))]; wrap(q, (0, 0, .15), Z, .038, .0028, 2, .006, sd("t", k)); b.merge(q.xform(rot("x", -1.46) @ rot("z", k), (x, y0 + .030, zt + .042)))
            elif f[0] in ("beetroot", "carrot"):
                bt = f[0] == "beetroot"
                for k in range(4):                                                            # bunches lie with the leaves to the middle
                    x = x0 + .095 + .160 * k; q = PBuf(); (chard if bt else carrots)(q, sd(k), (0, 0, 0), .17); b.merge(q.xform(rot("x", 1.36 * e), (x, (y0 + .17) if e < 0 else (y1 - .17), zt + .040)))
                    for j in range(4): d = unit([(j - 1.5) * .16, e, 0]); r = .036 if bt else .0160; z = zt + r + (.030 if j % 2 and not bt else 0); fruit(b, A([x + (j - 1.5) * .040, ((y0 + .125) if e < 0 else (y1 - .125)) - e * .012 * (j % 2), z]) if bt else A([x + (j - 1.5) * .018, ((y0 + .17) if e < 0 else (y1 - .17)), z]) + d * r * 4.5, r, "beet" if bt else "carrot", sd("r", k, j), -d, 10, False)
            else: r = f[1]; straw_bed(b, x0, x1, y0, y1, zt - .012, .022, sd("st"), step=.09); pile(b, sd("p"), in_rect(x0, x1, y0, y1), (x0, x1, y0, y1), int(.68 * .52 / (r * r * 3.9)) + 4, [(f[0], r, 1)], zt + (.020 if f[0] == "squash" else .012), zt + .24, cone=.14, c=(xm, (y0 + y1) / 2), nseg=8 if f[0] != "squash" else 18, lie=.8)
            c = A([xm, e * (hy + .0215), zt + .035]); slate(b, c, .130, .080, s("sl", e, i), {"beetroot": "onion", "leek": "herb", "cabbage": "herb", "lettuce": "herb", "potato": "onion", "turnip": "onion", "tomato": "apple"}.get(f[0], f[0]), 0, XZY if e < 0 else np.stack([-X, Z, Y], 1), .009, .006)
    for i, x in enumerate((-1.08, 1.06)): crate(b, (x, .02, 0), .60, .40, .26, s("uc", i), 3); crate(b, (x + .02, .01, .262), .60, .40, .26, s("ud", i), 3) if not i else None          # empty crates and sacks below
    [sack_body(b, (.10 + .02 * k, .02, .19 * k), .80, .42, .205, .05 - .1 * k, s("sk", k), JUTE) for k in range(2)]
    for x in (-.70, .70): lampshade(b, (x, 0, zg - .040), -Z, .150, .100, s("ls", x))
    return res(b, [box_hull(-hx - .02, hx + .02, -hy - .03, hy + .03, zt - .11, zt + .14), *[box_hull(x - .05, x + .05, -hy, hy, 0, zt - .1) for x in (-1.62, -.54, .54, 1.62)], *[box_hull(x - .06, x + .06, -.06, .06, zt, zg) for x in (-xc, xc)], disc_hull(.20, 0, .36, 10, (xk + .02, 0)), box_hull(-Lr, Lr, -yo - .02, -.05, zg - .04, zo + .03), box_hull(-Lr, Lr, .05, yo + .02, zg - .04, zo + .03)], pivot=FLOOR, view=dict(GV, eye=1.65), close=dict(at=(-.55, -.42, .92), dist=1.75, az=-112, pitch=26), notes="Long market table for two sellers under a butterfly roof: both canvas wings slope to a copper gutter in the middle, a chain leads the rain into a tub. Ten bins of vegetables, five on each side. Clear height under the edge 2.40 m.")

@lean(.6)
def double_stall(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); hx, hy, ze, zr = 2.50, .92, 2.16, 2.86; xr = 1.62; ov = .14
    for x in (-hx, 0, hx):                                                                    # six posts and the roof frame
        for y in (-hy, hy): beam(b, (x, y, 0), (x, y, ze + .02), .050, .050, OILED, s("po", x, y), up=X, **TKL); block(b, (.074, .074, .050), (x, y, .025), mat=GIRON, seed=s("sh", x, y), r=.004, step=.05, amp=.0004)
    for y in (-hy, hy): beam(b, (-hx, y, ze + .040), (hx, y, ze + .040), .046, .046, OILED, s("pl", y), **TKL)
    for x in (-hx, -xr, 0, xr, hx): beam(b, (x, -hy, ze + .040), (x, hy, ze + .040), .044, .044, OILED, s("cr", x), **TKL)
    for x in (-xr, xr): rod(b, (x, 0, ze + .04), (x, 0, zr + .13), .0165, GIRON, s("kp", x), 14); rnd(b, [(0, 0), (.040, 0), (.036, .012), (.020, .020), (.026, .044), (.030, .060), (.014, .086), (0, .096)], (x, 0, zr + .012), GIRON, s("fi", x), 20)
    beam(b, (-xr, 0, zr - .034), (xr, 0, zr - .034), .040, .050, OILED, s("rg"), **TKL)
    a_, c_ = hx + ov, hy + ov; zl = ze + .02                                                    # hipped roof of two cloths, a cream and a striped half, laced in the middle
    for e in (-1, 1):
        for k, m in ((-1, CANVAS), (1, YELLOW)):
            P0, P1 = ((0, 0, zr), (k * xr, 0, zr)), ((0, e * c_, zl), (k * a_, e * c_, zl)); fl = (e < 0) == (k > 0); P0, P1 = (P0, P1) if fl else (P0[::-1], P1[::-1]); E = roof_cloth(b, P0, P1, m, s("r", e, k), 33, 11, .030, 1, .004); valance(b, E, .20, m, s("v", e, k), Y * e, .26, .05, .010, 5, .04, .003, float(np.linalg.norm(A(P1[0]) - A(P0[0]))))
        P0, P1 = ((e * xr, e * -.001, zr), (e * xr, e * .001, zr)), ((e * a_, -e * c_, zl), (e * a_, e * c_, zl)); m = YELLOW if e > 0 else CANVAS; E = roof_cloth(b, P0, P1, m, s("h", e), 25, 11, .022, 1, .003); valance(b, E, .20, m, s("w", e), X * e, .26, .05, .010, 5, .04, .003, .9)
        for k in (-1, 1): P = [(k * xr, 0, zr + .010), (k * (xr + a_) / 2, e * c_ / 2, (zr + zl) / 2 + .006), (k * a_, e * c_, zl + .006)]; tube(b, P, .0070, ROPE, 7, s("hp", e, k))
    tube(b, [(-xr, 0, zr + .009), (0, 0, zr + .009), (xr, 0, zr + .009)], .0085, ROPE, 8, s("rr"))
    def wall(O, u, L, out, m, sd, bump=0., nf=5., gap=.0):
        """Roll-down wall: hangs from the eaves to 0.07 m above the ground, folds open downwards, a counter behind pushes it out."""
        O, u, out = A(O, float), unit(u), unit(out); nu, nv = max(33, int(L / .052)), 17; G = np.zeros((nu, nv, 3)); H = ze - .02 - .07
        for i, p in enumerate(np.linspace(0, 1, nu)):
            for j, v in enumerate(np.linspace(0, 1, nv)): z = ze - .02 - H * v; ed = math.sin(np.pi * p) ** .5; f = (.040 * math.sin(p * nf * 2 * np.pi + sd % 6 + .5 * v) + .014 * math.sin(p * nf * 5.1 + 2 * v + sd % 5)) * (.12 + .88 * v ** .7) * ed; bz = bump * ed * (math.exp(-((z - .92) / .10) ** 2) if z > .92 else 1 - .55 * min((.92 - z) / .85, 1)); G[i, j] = O + u * (gap + (L - 2 * gap) * p) + Z * (z + .010 * math.sin(p * 9 + sd % 7) * v) + out * (.034 + f + bz)
        cloth(b, G, m, sd, .0040, out); j = nv - 1; tube(b, G[:, j] + out * .001, .0060, ROPE, 6, key_seed(sd, "hem")); return G
    def lace(Ga, Gb, out, sd, n=11):
        """Cord through brass eyelets on both sides of a gap: Ga = right edge of the left cloth, Gb = left edge of the right one."""
        t = np.linspace(.05, .93, n); at_ = lambda G, q: A([np.interp(q, np.linspace(0, 1, len(G)), G[:, k]) for k in range(3)]); P = [[], []]; o = unit(out)
        for k, q in enumerate(t):
            a, c = at_(Ga, q), at_(Gb, q); d = unit(c - a); a, c = a - d * .026 + o * .0030, c + d * .026 + o * .0030
            for p in (a, c): lathe(b, [(.0050, -.0002), (.0100, -.0002), (.0095, .0022), (.0050, .0022)], p, o, 14, BRASS, key_seed(sd, k, "e"), closed=True)
            [P[h].append((a, c)[(k + h) % 2] + o * (.0050 + .0035 * h)) for h in (0, 1)]
        [tube(b, A(P[h]), .0036, ROPE, 6, key_seed(sd, "c", h)) for h in (0, 1)]
    F = [wall((-hx, -hy, 0), X, hx, -Y, CANVAS, s("f0"), .070, 9, .022), wall((0, -hy, 0), X, hx, -Y, YELLOW, s("f1"), .070, 9, .022)]; R_ = wall((hx, -hy, 0), Y, 2 * hy, X, YELLOW, s("s1"), 0., 7, .022); K = [wall((hx, hy, 0), -X, hx, Y, YELLOW, s("b1"), 0., 9, .022), wall((0, hy, 0), -X, hx, Y, CANVAS, s("b0"), 0., 9, .022)]; L_ = wall((-hx, hy, 0), -Y, 2 * hy, -X, CANVAS, s("s0"), 0., 7, .022)
    lace(F[0][-1], F[1][0], -Y, s("l0")); lace(K[0][-1], K[1][0], Y, s("l1")); lace(F[1][-1], R_[0], unit([1, -1, 0]), s("l2")); lace(R_[-1], K[0][0], unit([1, 1, 0]), s("l3")); lace(K[1][-1], L_[0], unit([-1, 1, 0]), s("l4")); lace(L_[-1], F[0][0], unit([-1, -1, 0]), s("l5"))
    for i, x in enumerate((-1.90, -.72, .66, 1.96)):                                            # leather straps over the roof edge down to iron weights
        for e in (-1, 1): zt_ = zl - .006; p = A([x, e * (c_ + .034), zt_ - .20]); q = A([x + .04 * (-1) ** i, e * (c_ + .115), .150]); P = [A([x, e * (c_ - .10), zt_ + .067]), A([x, e * (c_ + .008), zt_ + .016]), A([x, e * (c_ + .030), zt_ - .02]), p, (p + q) / 2, q]; N = [unit([0, e * .5, 1]), unit([0, e, .9]), unit([0, e, .1])] + [Y * e] * 3; ribbon(b, P, N, .032, .0036, LEATHER, s("st", i, e)); loop(b, q - Z * .018, .022, .0045, X, IRON, s("rg", i, e), 18, 7); strap_weight(b, (q[0], q[1], 0), s("wt", i, e)); buckle(b, P[4] + Y * e * .0040, Z, Y * e, .036, s("bk", i, e))
    return res(b, [box_hull(-hx - .06, hx + .06, -hy - .12, hy + .08, 0, ze), hull_roof(a_, c_, zl - .02, xr, zr + .02)], pivot=FLOOR, view=dict(GV, eye=1.65), close=dict(at=(.10, -hy - .10, 1.42), dist=2.05, az=-108, pitch=6), notes="Closed double stall, 5.0 x 1.9 m, for two sellers: hipped canvas roof in a cream and a striped half, walls rolled down and laced at the corners and in the middle, eight straps with iron weights. Nothing is modelled inside; the collision is closed.")
def hull_roof(a, c, z0, xr, z1): return A([(sx * a, sy * c, z0) for sx in (-1, 1) for sy in (-1, 1)] + [(-xr, 0, z1), (xr, 0, z1)])
def strap_weight(b, c, seed):
    """Cast weight with an eye on top, stands on the ground."""
    c = A(c, float); lathe(b, [(0, 0), (.066, 0), (.070, .005), (.070, .060), (.062, .070), (.034, .074), (.022, .086), (0, .088)], c, Z, 24, IRON, seed, closed=False, grime=.5); return loop(b, c + Z * .098, .0170, .0055, Y, IRON, seed + 1, 18, 7)

CANO = dict(x=1.15, y=.487, eave=1.40, crown=1.75)
@lean(.6)
def dray_canopy(seed):
    b = PBuf(); s = lambda *q: key_seed(seed, *q); xs = (-CANO["x"], 0, CANO["x"]); yp, ze, zc = CANO["y"], CANO["eave"], CANO["crown"]; yo = .60; Lx = 1.32
    arch = lambda t, o=0.: A([0, (yo + o) * math.sin(t), ze + (zc - ze + o) * math.cos(t)]); T = np.linspace(-np.pi / 2, np.pi / 2, 25)
    for x in xs:                                                                              # three bows of green iron on posts inside the side boards
        for e in (-1, 1):
            yb_ = e * yp; strut(b, [(x, yb_, .004), (x, yb_, .60), (x, yb_ + e * .010, 1.02), (x, e * (yo - .012), ze - .06), (x, e * yo, ze)], .0150, s("po", x, e), n=22, seg=11); rnd(b, [(0, 0), (.030, 0), (.030, .008), (.019, .014), (.018, .026), (0, .026)], (x, yb_, 0), GIRON, s("ft", x, e), 18)
            block(b, (.056, .0060, .066), (x, e * .5755, .016), mat=GIRON, seed=s("co", x, e), r=.0015, step=.04, amp=.0002, grime=.4); block(b, (.056, .0730, .0060), (x, e * .5420, .0505), mat=GIRON, seed=s("ct", x, e), r=.0015, step=.04, amp=.0002, grime=.4); band(b, .0152, .040, .061, .0048, s("cr", x, e), (x, yb_, 0), n=18, mat=GIRON); [bolt(b, (x + dx, e * .5785, .004), Y * e, .0060, seed) for dx in (-.016, .016)]          # hook over the side board with a clamp plate outside
        tube(b, A([arch(t) + X * x for t in T]), .0125, GIRON, 10, s("bw", x), grime=.45); strut(b, [(x, -yo + .010, ze + .055), (x, 0, ze + .115), (x, yo - .010, ze + .055)], .0075, s("ti", x), n=16)
    for t in (-1.45, -.75, 0, .75, 1.45): p = arch(t, .018); rod(b, p - X * Lx, p + X * Lx, .0085 if abs(t) < 1.4 else .0105, OILED, s("la", t), 10)
    TT = np.linspace(-np.pi / 2 + .02, np.pi / 2 - .02, 29); G = A([[arch(t, .0295 + .0035 * math.cos(x * 5.4) * math.cos(t)) + X * x for t in TT] for x in np.linspace(-Lx - .03, Lx + .03, 33)]); cloth(b, G, YELLOW, s("rf"), .0034, up=Z)          # striped vault, seams run across
    EB = G[:, -1]; valance(b, EB, .13, YELLOW, s("vb"), Y, .22, .035, .006, 4, .035, .002, float(np.linalg.norm(np.diff(G[0], axis=0), axis=1).sum()))
    for e in (-1, 1): Ed = G[0 if e < 0 else -1]; tube(b, Ed + X * e * .001, .0055, ROPE, 7, s("he", e)); m = Ed[3:-3]; end = np.stack([m - Z * (.105 * v * (.35 + .65 * np.cos(TT[3:-3])))[:, None] + X * e * .004 for v in np.linspace(0, 1, 4)], 1); cloth(b, end if e > 0 else end[::-1], YELLOW, s("ev", e), .0032, up=X * e)
    zh = ze + .004; yw, zw = -1.36, 1.397                                                       # wing on the front side: hinged at the eaves, propped by two stays
    for x in xs: beam(b, (x, -yo - .012, zh), (x, yw, zw), .020, .024, OILED, s("wb", x), **TKL); loop(b, (x, -yo - .004, zh), .0150, .0045, X, IRON, s("wh", x), 16, 6)
    rod(b, (-Lx, yw, zw + .001), (Lx, yw, zw + .001), .0125, OILED, s("we"), 12)
    for x in (-CANO["x"], CANO["x"]): strut(b, [(x, -yp - .020, 1.05), (x, -.72, 1.20), (x, yw + .26, zw - .008)], .0080, s("ws", x), n=14); loop(b, (x, -yp - .011, 1.05), .0200, .0045, Z, IRON, s("wr", x), 18, 6)
    E = roof_cloth(b, ((-Lx, -yo - .020, zh + .040), (Lx, -yo - .020, zh + .040)), ((-Lx, yw - .004, zw + .0165), (Lx, yw - .004, zw + .0165)), YELLOW, s("wc"), 33, 9, .012, 2, .003, vo=.4); valance(b, E, .118, YELLOW, s("wv"), -Y, .22, .035, .008, 4, .035, .003, 1.2)
    [roll(b, A([[(x, .530 + .031 * math.cos(t) * (1 + .05 * math.sin(x * 9)), ze - .100 + .031 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 17)] for x in np.linspace(e * .54 - .48, e * .54 + .48, 13)]), s("ro", e)) for e in (-1, 1)]          # side curtain rolled up at the back
    for x in (-.88, -.30, .30, .88): strap_round(b, (x, .530, ze - .100), .0370, .0370, .036, X, .024, .0028, LEATHER, s("rs", x)); ribbon(b, [(x, .533, ze - .062), (x, .556, ze - .020), (x, .603, ze + .034)], [Y, unit([0, 1, -.8]), unit([0, 1, -1])], .024, .0028, LEATHER, s("rt", x))
    lant_hung(b, (.40, 0, zc + .018), .0085, .058, .190, s("lt"), GIRON, 6, .022, X)
    return res(b, [*[box_hull(x - .025, x + .025, e * yp - .03, e * yp + .09, 0, ze) if e > 0 else box_hull(x - .025, x + .025, -yp - .09, -yp + .03, 0, ze) for x in xs for e in (-1, 1)], A([(sx * (Lx + .03), y, z) for sx in (-1, 1) for y, z in ((-yo - .03, ze), (-.42, ze + .28), (0, zc + .03), (.42, ze + .28), (yo + .03, ze))]), box_hull(-Lx, Lx, yw - .02, -yo, zw - .15, zh + .045)], pivot="middle of the cart bed, on its boards (0.86 m above the ground on the long dray)", view=dict(GV, eye=1.10), close=dict(at=(-.55, -.62, ze + .02), dist=1.50, az=-116, pitch=6), connections=[("bed", (0, 0, 0), (0, 0, -1))], notes="Market canopy for the long four-person dray (ORRA-1401): three iron bows inside the side boards carry a striped vault, a wing folds out over the buyers on the front side, a curtain is rolled up at the back. Clear height under the wing 2.15 m above the ground.")
def roll(b, G, seed):
    """Rolled cloth: a closed tube of slightly uneven section with both ends closed by a spiral edge."""
    slab_grid(b, G, .0034, CANVAS, seed, grime=.3)
    for i, e in ((0, -1), (-1, 1)): c = G[i][:-1].mean(0); lathe(b, [(0, 0), (.031, 0), (.031, .004), (0, .004)], c - X * e * .003, X * e, 20, CANVAS, key_seed(seed, e), closed=False); [lathe(b, [(r, 0), (r + .0022, 0), (r + .0022, .0045), (r, .0045)], c - X * e * .0005, X * e, 20, FLAX, key_seed(seed, e, r)) for r in (.010, .017, .024)]
    return b
