"""ORRA-1871 to 1880: market goods in the morning, second half: fish, dried fruit, flour, bread, cheese, till, signs, covered trays and stalls."""
from mk_base import *
from orra_vehicle import RED as REDP

# ---------------------------------------------------------------- 1871 smoked fish laid as a wheel on a barrel
@lean(.6)
def fish_wheel(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); H = .66; R = .56
    barrel(b, (0, 0, 0), .235, H, s("ba"), 18, .13, M=np.eye(3))
    zt = H + .034; xs = np.linspace(-R, R, 7)
    for x0, x1 in zip(xs[:-1], xs[1:]): u = np.linspace(x0 + .0015, x1 - .0015, 9); h = np.sqrt(np.clip(R * R - u * u, 0, None)); P = [(x, -k) for x, k in zip(u, h) if k > .001] + [(x, k) for x, k in zip(u[::-1], h[::-1]) if k > .001]; slab(b, P, (A([0, 0, zt]), X3), .024, PINE, s("tb", x0), .002, uvang=np.pi / 2)
    [beam(b, (-math.sqrt(R * R - y * y) + .05, y, H + .002), (math.sqrt(R * R - y * y) - .05, y, H + .002), .046, .018, PINE, s("bt", y), **PK) for y in (-.31, .31)]
    for lay_, n, L, z, o in ((0, 20, .37, zt + .007, 0.), (1, 20, .335, zt + .024, .157), (2, 14, .27, zt + .040, .05)):
        for i in range(n): t = i * 2 * math.pi / n + o; e = A([math.cos(t), math.sin(t), 0]); split_fish(b, e * (.155 - .02 * lay_) + Z * (z + .003 * (i % 2)), e + Z * (.02 if lay_ else 0), L, s("sf", lay_, i))
    p = A([0, 0, zt + .37]); fish_bundle(b, p, s("mid"), 11, .315, (.36, .46), 1.); tube(b, path(0, [p + Z * .008, p + X * .02 + Z * .05, p + Z * .075, p - X * .02 + Z * .05, p + Z * .008], 0, 18), .0042, ROPE, 7, s("lp"))
    for i in range(8): t = i * math.pi / 4 + .2; e = A([math.cos(t), math.sin(t), 0]); hk = e * (R - .006) + Z * (zt - .012); tube(b, path(0, [hk - e * .004, hk + e * .022, hk + e * .032 - Z * .018, hk + e * .024 - Z * .034, hk + e * .012 - Z * .026], 0, 14), .0026, IRON, 6, s("hk", i)); fish_bundle(b, hk + e * .024 - Z * .050, s("fb", i), 4, .245, (.05, .13), 1.)
    q = PBuf(); slate(q, (0, 0, 0), .13, .08, s("sl"), "fish", 4, XZY, .011, .006); b.merge(q.xform(t=(0, -.268, .40)))
    return res(b, [disc_hull(.27, 0, H, 10), disc_hull(R, H, zt + .06, 14), disc_hull(.16, zt + .06, zt + .42, 8), disc_hull(R + .10, .34, H, 12)], pivot=FLOOR, view=dict(MV, eye=1.45, fill=.82, az=-112), close=dict(at=(0, -.18, zt + .10), dist=1.25, az=-106, pitch=30), notes="A barrel with a round board becomes the smoker's counter: fifty-four split fish laid like the spokes of a wheel in three rings, a standing bundle in the middle, eight small bundles on hooks round the edge. Board 1.12 m across at 0.69 m, 1.15 m high. No real species is shown. Smoked fish needs no ice, so the piece can stand anywhere under a roof.")

# ---------------------------------------------------------------- 1872 arch with a curtain of dried fruit
@many(.55)
def fruit_curtain(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx = .52; zs = 1.50
    for sx in (-1, 1):
        beam(b, (sx * hx, 0, .05), (sx * hx, 0, zs), .046, .046, OILED, s("po", sx), up=X, **OW); beam(b, (sx * hx, -.24, .028), (sx * hx, .24, .028), .056, .056, OILED, s("ft", sx), **OW)
        [beam(b, (sx * hx, e * .20, .058), (sx * hx, e * .022, .33), .030, .036, OILED, s("bc", sx, e), up=X, **OW) for e in (-1, 1)]
    a = np.linspace(np.pi, 0, 33); P = np.stack([hx * np.cos(a), 0 * a, zs + .30 * np.sin(a)], 1); T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; sweep(b, P, np.broadcast_to(Y, P.shape), np.cross(T_, Y), .046, .040, OILED, s("ar"), 8, 6.); emblem(b, (0, -.0235, zs + .30), .040, -Y, s("em"))
    beam(b, (-hx + .023, 0, zs - .02), (hx - .023, 0, zs - .02), .030, .036, OILED, s("rl"), **OW); beam(b, (-hx + .023, 0, .40), (hx - .023, 0, .40), .030, .046, OILED, s("lr"), **OW)
    planks(b, -hx - .02, hx + .02, -.17, .17, .440, .018, 2, s("sh"), OILED, OW, None, .06, .002)
    kinds = ("slice", "plum", "apricot", "fig", "slice", "apricot", "plum", "slice", "fig", "apricot", "slice")
    for i, kd in enumerate(kinds): x = -.45 + .090 * i; y = -.020 if i % 2 else .020; L = .84 - .05 * (i % 3); peg_ = A([x, y, zs - .040]); fruit_string(b, [peg_ + Z * .004, peg_ - Z * L * .5 + X * .004 * (-1) ** i, peg_ - Z * L], kd, s("fs", i), .0015, .05, .012); loop(b, peg_ + A([0, -y * .55, .018]), .023, .0022, X, ROPE, s("lp", i), 18, 6); blob(b, peg_ - Z * (L + .004), (.006, .006, .006), ROPE, s("kn", i), 1, .1)
    for i, (x, kd, r, sk) in enumerate(((-.33, "plum", .0165, "plum"), (.0, "apricot", .0170, "quince"), (.33, "fig", .0195, "fig"))): bowl(b, (x, -.045, .440), .115, .062, s("bw", i), (GREENGLZ, CREAM, TERRA)[i], n=40); pile(b, s("pl", i), in_oval(.088, .088, x, -.045), (x - .09, x + .09, -.135, .045), 34, [(sk, r, 1)], .455, .55, cone=.12, c=(x, -.045), nseg=8, stem=False)
    slate(b, (0, -.180, .392), .15, .075, s("sl"), "apple", 5, XZY, .011, .006)
    return res(b, [box_hull(-hx - .03, hx + .03, -.24, .24, 0, .46), *[box_hull(sx * hx - .03, sx * hx + .03, -.03, .03, .46, zs + .10) for sx in (-1, 1)], box_hull(-hx + .03, hx - .03, -.05, .05, .60, zs)], pivot=FLOOR, view=dict(MV, eye=1.45, fill=.84, az=-112), close=dict(at=(-.08, -.05, 1.02), dist=1.05, az=-106, pitch=6), notes="Wooden arch with eleven strings of dried fruit that hang like a curtain: apple rings, plums, apricots and figs, 0.74 to 0.84 m long, each on a loop over the rail. Three bowls of loose fruit on the shelf below. 1.10 x 0.48 m, 1.82 m high. The leaf in the arch is the brass mark used on the other sets, not a sign of a group.")

# ---------------------------------------------------------------- 1873 flour barrel with a ring shelf of filled bags
@lean(.75)
def flour_ring(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); H, R = .84, .275; zr = .50
    barrel(b, (0, 0, .06), R * .90, H, s("ba"), 22, .11, head=(True, False)); [beam(b, (-.22, y, .030), (.22, y, .030), .070, .060, TIMBER, s("sk", y), **UW) for y in (-.13, .13)]; top = H + .06
    lathe(b, [(R * .80, top - .055), (R * .72, top - .040), (R * .45, top + .030), (R * .16, top + .090), (0, top + .100)], (0, 0, 0), Z, 44, FLOUR, s("fl"), closed=False, grime=.05, rfn=lambda t, r: r * (1 + .03 * np.sin(3 * t + 1)))
    sc_ = PBuf(); scoop(sc_, (0, 0, 0), np.eye(3), s("sc"), OILED, .16, .042); b.merge(sc_.xform(rot("z", -2.3) @ rot("y", .55), A([.085, .085, top + .115])))
    n = 10; r0, r1 = R * 1.07, .50                                                             # shelf ring of ten boards on five iron brackets
    for i in range(n): a0, a1 = i * 2 * np.pi / n + .004, (i + 1) * 2 * np.pi / n - .004; slab(b, [(r0 * math.cos(a0), r0 * math.sin(a0)), (r1 * math.cos(a0), r1 * math.sin(a0)), (r1 * 1.04 * math.cos((a0 + a1) / 2), r1 * 1.04 * math.sin((a0 + a1) / 2)), (r1 * math.cos(a1), r1 * math.sin(a1)), (r0 * math.cos(a1), r0 * math.sin(a1)), (r0 * .98 * math.cos((a0 + a1) / 2), r0 * .98 * math.sin((a0 + a1) / 2))], (A([0, 0, zr]), X3), .024, OILED, s("sh", i), .002, uvang=-(a0 + a1) / 2 - np.pi / 2)
    for i in range(5): t = i * 2 * math.pi / 5 + .314; e = A([math.cos(t), math.sin(t), 0]); beam(b, e * (R + .010) + Z * (zr - .030), e * .485 + Z * (zr - .030), .030, .010, IRON, s("b1", i), up=Z, **IK); beam(b, e * (R + .004) + Z * (zr - .035), e * (R + .004) + Z * (zr - .24), .030, .009, IRON, s("b2", i), up=e, **IK); bar(b, e * (R + .012) + Z * (zr - .22), e * .455 + Z * (zr - .038), .0065, s("b3", i), IRON, 8); [bolt(b, e * (R + .009) + Z * z, e, .008, s("bo", i, z)) for z in (zr - .07, zr - .20)]
    for i in range(12): t = i * 2 * math.pi / 12 + .13; e = A([math.cos(t), math.sin(t), 0]); m = (BUFF, PAPER, BUFF, BUFF)[i % 4]; paper_bag(b, e * .400 + Z * zr, .125, .092, .205 + .012 * g.normal(), s("pb", i), t + np.pi / 2 + .08 * g.normal(), True, m)
    q = PBuf(); flid(q, R * .86, .020, 0, s("ld")); b.merge(q.xform(rot("x", 1.30), A([.0, -.60, .232])))
    return res(b, [disc_hull(R * 1.03, 0, top, 12), disc_hull(.51, zr - .03, zr + .22, 14), bar_hull((0, -.67, .01), (0, -.545, .46), .46, .05)], pivot="centre of the barrel at ground level; the lid leans at -Y (Unreal: +Y)", view=dict(MV, eye=1.45, fill=.84, az=-116), close=dict(at=(0, -.10, .84), dist=1.10, az=-108, pitch=30), notes="Flour barrel filled to a cone, with a ring shelf on iron brackets round its belly: twelve filled paper bags ready to hand out, all closed with a rolled top. Wooden scoop in the flour, the lid leans against the shelf. Shelf 1.04 m across at 0.50 m, 1.05 m high. The barrel stands on two skids and stays dry.")

# ---------------------------------------------------------------- 1874 three crates of bread in steps
@lean(.6)
def bread_steps(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx = .43
    ST = ((-.36, .24, 0), (0., .46, 1), (.36, .68, 2))
    for x in (-hx + .02, hx - .02):
        P = [(-.56, 0), (.55, 0), (.55, .656), (.17, .656), (.17, .436), (-.19, .436), (-.19, .216), (-.56, .216)]; slab(b, P, (A([x + .014, 0, 0]), YZX), .028, PINE, s("sd", x), .003)
    for y, z, k in ST: planks(b, -hx, hx, y - .19, y + .18, z, .022, 3, s("pl", k), PINE, PK, None, .06, .003); fcrate(b, (0, y - .005, z), .80, .345, .125, s("cr", k), 1, OILED)
    for y, z, k in ST:                                                                        # a cloth in every crate, folded over its front edge
        yf = y - .005 - .1725; E = [(y + .13, z + .026), (yf + .020, z + .026), (yf + .0165, z + .060), (yf + .0155, z + .124), (yf + .006, z + .1295), (yf - .007, z + .1275), (yf - .0085, z + .070)]; fover(b, -.375, .375, E, (CHECK, FLAX, YELLOW)[k], s("cl", k), .003, 45, free=.03)
    M_ = lambda d, w: np.stack([unit(d), unit(np.cross(np.cross(unit(d), unit(w)), unit(d))), np.cross(unit(d), unit(np.cross(np.cross(unit(d), unit(w)), unit(d))))], 1)
    y, z, _ = ST[0]
    for r_ in range(2):
        for i in range(12): a_ = .16 + .03 * g.normal(); d = A([0, math.sin(a_) * .9, 1]); L = .165 + .01 * g.normal(); x = -.345 + .0625 * i; bread(b, A([x, y - .075 + .145 * r_, z + .024]) + unit(d) * L / 2, L, .118, .056, s("a", r_, i), 0, 2, 0., False, M_(d, Y))
    y, z, _ = ST[1]
    for i in range(7): d = A([.10 * g.normal(), .30, 1]); L = .215; bread(b, A([-.315 + .105 * i, y - .020, z + .026]) + unit(d) * L / 2, L, .205, .095, s("b", i), 0, 3, 0., True, M_(d, Y))
    y, z, _ = ST[2]
    for i in range(11): d = unit([.02 * g.normal(), .20, 1]); L = .40 + .03 * g.normal(); bread(b, A([-.345 + .069 * i, y + (.035 if i % 2 else -.045), z + .026]) + d * L / 2, L, .062, .056, s("c", i), 0, 5, 0., False, M_(d, Y))
    slate(b, (-.20, -.5615, .115), .15, .085, s("s1"), "loaf", 3); slate(b, (.20, -.5615, .115), .15, .085, s("s2"), "ear", 2)
    return res(b, [box_hull(-hx, hx, -.56, -.18, 0, .42), box_hull(-hx, hx, -.18, .18, 0, .68), box_hull(-hx, hx, .18, .55, 0, .92)], pivot=FLOOR, view=dict(MV, eye=1.50, fill=.84, az=-116), close=dict(at=(0, -.12, .60), dist=1.35, az=-108, pitch=28), notes="The first baking of the day in three low crates on a stepped stand: twenty-four small loaves on end like books in front, seven round loaves on edge in the middle, eleven long ones standing behind, every crate lined with another cloth. 0.86 x 1.11 m, long loaves up to 1.12 m. Forty-two loaves, each with its own shape.")

# ---------------------------------------------------------------- 1875 turned stand with whole cheeses on two floors
@lean(.75)
def cheese_tiers(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed)
    rnd(b, [(0, 0), (.150, 0), (.156, .006), (.150, .026), (.060, .034), (.040, .050), (.040, .058), (0, .058)], (0, 0, 0), OILED, s("ft"), 44); lathe(b, [(0, .056), (.345, .056), (.352, .062), (.352, .076), (.345, .082), (.330, .082), (.326, .078), (0, .078)], (0, 0, 0), Z, 72, OILED, s("t1"), closed=False)
    rnd(b, [(0, .076), (.052, .076), (.054, .086), (.030, .100), (.022, .150), (.030, .190), (.022, .225), (.034, .262), (.060, .272), (0, .274)], (0, 0, 0), OILED, s("cl"), 32); lathe(b, [(0, .270), (.205, .270), (.211, .276), (.211, .288), (.205, .293), (.193, .293), (.189, .290), (0, .290)], (0, 0, 0), Z, 60, OILED, s("t2"), closed=False)
    disc = lambda R_, z, k: [tube(b, np.stack([rr * np.cos(t_), rr * np.sin(t_), 0 * t_ + z], 1), .0042, RUSH, 5, s("mt", k, rr), closed=True) for t_ in (np.linspace(0, 2 * np.pi, 49)[:-1],) for rr in np.arange(.02, R_, .0085)]
    disc(.180, .294, 0)
    for i in range(8): t = i * 2 * math.pi / 8 + .2; e = A([math.cos(t), math.sin(t), 0]); k = (0, 2, 1, 2)[i % 4]; R_ = .078 if i % 2 else .084; q = PBuf(); rnd(b, [(0, 0), (R_ + .012, 0), (R_ + .012, .0012), (0, .0012)], e * .238 + Z * .0785, PAPER, s("pp", i), 30); cheese(b, e * .238 + Z * .080, R_, .068 + .010 * (i % 3), k, s("ch", i), 0., t)
    cheese(b, (0, 0, .2985), .150, .080, 1, s("c1"), 0., .4); cheese(b, (0, 0, .3790), .108, .064, 0, s("c2"), 0., 1.2); cheese(b, (0, 0, .4435), .070, .052, 2, s("c3"), 0., 2.); sprigs(b, A([(0, 0, .497), (.01, .006, .497), (-.008, .008, .497)]), nrm_rows(A([(.4, -.3, 1), (-.5, .2, 1), (.1, .6, 1)])), 5, .05, .026, .012, ("orchard", "succulent"), s("lf"), None, LEAF4, shade=.2, sway=.2)
    for i in range(4): t = i * math.pi / 2 + .98; e = A([math.cos(t), math.sin(t), 0]); p = e * .318 + Z * .079; q = PBuf(); slab(q, rect(-.026, .026, .012, .050), (A([0, .002, 0]), XZY), .004, SLATE, s("tg", i), .001); lathe(q, [(0, 0), (.012, 0), (.012, .010), (.008, .014), (0, .014)], (0, 0, 0), Z, 16, OILED, s("tf", i), closed=False); mark(q, (0, -.0021, .034), "cheese", .026, s("tm", i)); tally(q, (-.013, -.0021, .017), 2 + i % 3, s("tt", i), .008, k_=.7); b.merge(q.xform(rot("z", t + np.pi / 2), p))
    return res(b, [disc_hull(.35, 0, .17, 14), disc_hull(.21, .17, .39, 12), disc_hull(.11, .39, .51, 10)], pivot=TB, view=dict(MV, **small(.24, 62, .84, az=-114, eye=.50)), close=dict(at=(-.04, -.12, .22), dist=.86, az=-108, pitch=22), notes="Turned stand with two floors for the middle of a cheese counter: eight whole small cheeses in a ring on paper, above them a tower of three wheels on a rush mat, a green sprig on top. Nothing has been cut yet. 0.70 m across, 0.55 m high. Four little slates show a cheese and strokes.")

# ---------------------------------------------------------------- 1876 sloping till with sorted coins
@lean(.6)
def coin_till(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); W, D, zf, zb = .42, .32, .070, .150; hx, hy = W / 2, D / 2; t = .012; a = math.atan2(zb - zf, D)
    for sx in (-1, 1): slab(b, ccw([(-hy, 0), (hy, 0), (hy, zb), (-hy, zf)]), (A([sx * hx + (0 if sx > 0 else t), 0, 0]), YZX), t, VARN, s("sd", sx), .0015)
    beam(b, (-hx + t, -hy + t / 2, zf / 2), (hx - t, -hy + t / 2, zf / 2), t, zf, VARN, s("fr"), **VW); beam(b, (-hx + t, hy - t / 2, zb / 2), (hx - t, hy - t / 2, zb / 2), t, zb, VARN, s("bk"), **VW); beam(b, (-hx + t, 0, .006), (hx - t, 0, .006), D - 2 * t, .012, OILED, s("fl"), **VW)
    R = rot("x", a); q = PBuf(); Ld = .215; n = 8; w = (W - 2 * t) / n; ys = -hy + t                 # board with eight grooves, coins on edge in it
    zt = lambda y: zf + (y + hy) * math.tan(a) - .020
    prof = []; r = .0165
    for i in range(n): xc = -hx + t + (i + .5) * w; prof += [(xc - r * math.cos(u), -r * math.sin(u)) for u in np.linspace(0, np.pi, 9)]
    top = [(-hx + t, 0)] + prof + [(hx - t, 0)]; P = [(-hx + t, -.026), (hx - t, -.026)] + top[::-1]; slab(q, P, (A([0, 0, 0]), np.stack([X, Z, -Y], 1)), Ld, OILED, s("gb"), .0008)
    cnt = (24, 22, 19, 23, 14, 21, 17, 12)
    for i in range(n):
        xc = -hx + t + (i + .5) * w; rc = (.0150, .0150, .0150, .0135, .0135, .0120, .0120, .0120)[i]; m = (KCOP, KCOP, KCOP, BRASS, BRASS, STEELW, STEELW, STEELW)[i]; k = cnt[i]; [rnd(q, [(0, 0), (rc, 0), (rc, .0019), (rc * .84, .0019), (rc * .80, .0014), (0, .0014)], (xc, .012 + .0044 * j + .0002 * g.normal(), -r + rc + .0004), m, s("co", i, j), 14, axis=unit([.02 * g.normal(), -1, .24])) for j in range(k)]
    b.merge(q.xform(R, A([0, ys + .001, zt(ys)])))
    yb = ys + Ld * math.cos(a) + .004; beam(b, (-hx + t, yb + .005, .056), (hx - t, yb + .005, .056), .010, .100, OILED, s("dv"), **VW)               # behind it: purses and rolls of coins in paper
    beam(b, (-hx + t, (yb + .010 + hy - t) / 2, .0485), (hx - t, (yb + .010 + hy - t) / 2, .0485), hy - t - yb - .010, .009, OILED, s("d2"), **VW)
    for i, x in enumerate((-.145, -.085)): blob(b, (x, yb + .042, .088), (.030, .026, .034), (LEATHER, CLAYL)[i], s("pu", i), 3, .10); wrap(b, (x, yb + .042, .120), Z, .012, .0020, 3, .004, s("pw", i)); lathe(b, [(0, .078), (.012, .078), (.020, .100), (.018, .101), (.010, .084), (0, .084)], (x, yb + .042, .042), Z, 16, (LEATHER, CLAYL)[i], s("pt", i), closed=False)
    for i in range(9): rnd(b, [(0, 0), (.0135, 0), (.0138, .004), (.0138, .056), (.0135, .060), (0, .060)], (-.030 + .0290 * (i % 7) + .0145 * (i // 7), yb + .020 + .0145, .0690 + .0245 * (i // 7)), (BUFF, SAGEP, ROSEP)[i % 3], s("rl", i), 18, axis=Y)
    Dl = D / math.cos(a); ql = PBuf(); beam(ql, (-hx, Dl / 2, .006), (hx, Dl / 2, .006), Dl + .010, .012, VARN, s("ld"), up=Z, **VW); slab(ql, rect(-hx + .02, hx - .02, .02, Dl - .02), (A([0, 0, .0134]), X3), .0014, SAGEL, s("ln"), .0004)
    beam(ql, (-.03, Dl + .0065, .004), (.03, Dl + .0065, .004), .003, .030, BRASS, s("lp"), up=Z, **IK)
    b.merge(ql.xform(rot("x", 1.24), A([0, hy - .002, zb + .003])))
    [rod(b, (x - .022, hy + .004, zb + .003), (x + .022, hy + .004, zb + .003), .0042, BRASS, s("hg", x), 10) for x in (-.13, .13)]
    [beam(b, (x, -hy - .0012, .012), (x, -hy - .0012, zf - .004), .020, .0024, BRASS, s("bs", x), up=-Y, **IK) for x in (-hx + .012, hx - .012)]; rnd(b, [(0, 0), (.013, 0), (.013, .002), (.004, .004), (0, .004)], (0, -hy, .046), BRASS, s("kh"), 22, axis=-Y); beam(b, (0, -hy - .0045, .038), (0, -hy - .0045, .047), .0030, .0010, SOOTB, s("ks"), up=-Y, **IK)
    return res(b, [[*A(box_hull(-hx, hx, -hy, hy, 0, zf)), *A([(x, hy, zb) for x in (-hx, hx)])], bar_hull((0, hy + .005, zb), (0, hy + .11, zb + .31), W, .02)], pivot="centre of the underside; the merchant sits at -Y (Unreal: +Y)", view=dict(MV, **small(.16, 66, .84, az=-112, eye=.52)), close=dict(at=(0, -.03, .11), dist=.56, az=-104, pitch=42), notes="Till box made ready for the day: a sloping board with eight grooves holds 152 coins on edge, sorted by metal and size, behind it nine rolls of coins in coloured paper and two purses. Lid open, lined with green cloth. 0.42 x 0.32 m, 0.15 m high, 0.47 m with the open lid. The coins show a plain ring, no portrait and no writing.")

# ---------------------------------------------------------------- 1877 post with six sawn signs
def sign_post(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = 2.34
    lathe(b, [(0, .0), (.235, .0), (.240, .015), (.225, .075), (.165, .165), (.110, .200), (0, .205)], (0, 0, 0), Z, 40, LIME, s("ft"), closed=False, grime=.45); octa(b, .043, .12, H, s("po"), OILED); band(b, .0465, .205, .245, .004, s("bn"), mat=IRON); knob_(b, (0, 0, H), Z, s("kn"), BRASS, 1.9)
    T_ = ((2.13, .54, ("fish", "loaf"), (.34, .30)), (1.64, .47, ("jug", "apple"), (.29, .29)), (1.15, .40, ("cheese", "carrot"), (.29, .30)))
    for j, (z, L, kinds, sz) in enumerate(T_):
        beam(b, (-L - .06, -.052, z), (L + .06, -.052, z), .022, .052, OILED, s("am", j), **OW); beam(b, (-L - .06, .052, z), (L + .06, .052, z), .022, .052, OILED, s("an", j), **OW); [bolt(b, (0, e * .063, z), Y * e, .011, s("bo", j, e)) for e in (-1, 1)]
        for sx in (-1, 1):
            k = (sx + 1) // 2; x = sx * (L - .115); [rod(b, (x + d, -.068, z - .010), (x + d, .068, z - .010), .0042, IRON, s("rd", j, sx, d), 8) for d in (-.062, .062)]; q = sz[k]; zt = {"fish": .24, "loaf": .30, "jug": .45, "apple": .46, "cheese": .26, "carrot": .44}[kinds[k]] * q; zc = z - .055 - zt; m = (BLUE, OCHRE, GREEN, REDP, OCHRE, WHITE)[2 * j + k]
            cut_sign(b, kinds[k], (x, 0, zc), q, s("sg", j, k), m, WHITE if m in (BLUE, GREEN, REDP) else BLACKP)
            for d in (-.062, .062): t = {"fish": .19, "loaf": .27, "jug": .43, "apple": .30, "cheese": .20, "carrot": .40}[kinds[k]] * q; loop(b, (x + d, 0, zc + t - .004), .0105, .0018, X, IRON, s("lo", j, k, d), 16, 6); tube(b, path(0, [(x + d, 0, z - .012), (x + d, .003, (z - .012 + zc + t) / 2), (x + d, 0, zc + t + .004)], 0, 8), .0021, ROPE, 6, s("cd", j, k, d))
            lo = {"fish": -.28, "loaf": -.25, "jug": -.42, "apple": -.41, "cheese": -.24, "carrot": -.46}[kinds[k]] * q + zc; pr = PBuf(); slab(pr, rect(-.088, .088, -.080, 0), (A([0, -.005, 0]), XZY), .010, SLATE, s("sl", j, k), .001); tally(pr, (-.055, -.005, -.056), 2 + (3 * j + 2 * k) % 5, s("tl", j, k), .034); b.merge(pr.xform(t=(x, 0, lo - .030))); [rod(b, (x + d, 0, lo - .034), (x + d * .55, 0, lo + .012), .0016, ROPE, s("sc", j, k, d), 6) for d in (-.060, .060)]
    return res(b, [disc_hull(.24, 0, .21, 10), box_hull(-.05, .05, -.05, .05, .2, H), *[box_hull(-L - .06, L + .06, -.07, .07, z - .46, z + .03) for z, L, _, _ in T_]], pivot=FLOOR, view=dict(MV, eye=1.60, fill=.99, az=-108), close=dict(at=(-.10, 0, 1.80), dist=1.35, az=-100, pitch=2), notes="Price post for the market: six signs sawn out in the shape of the goods, fish, loaf, jug, apple, cheese wheel and carrot, painted in five colours on both sides, below each a slate with strokes for the price. They hang on cords from three pairs of arms. Stone foot 0.48 m across, 1.20 m wide, 2.41 m high; the lowest signs hang at 0.7 m. Pictures only, no letters.")

# ---------------------------------------------------------------- 1878 full tray under a rain cloth on two poles
@lean(.55)
def rain_flap(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx, hy, zt = .80, .42, .70; K = {**PK}
    for x in (-hx + .05, hx - .05):
        for y in (-hy + .05, hy - .05): beam(b, (x, y, 0), (x, y, zt - .024 if y < 0 else 1.62), .048, .048, PINE, s("lg", x, y), up=X, **K)
        beam(b, (x, -hy + .074, .20), (x, hy - .074, .20), .030, .050, PINE, s("rl", x), **K); beam(b, (x + (.044 if x < 0 else -.044), -hy, zt - .046), (x + (.044 if x < 0 else -.044), hy - .02, zt - .046), .040, .044, PINE, s("rt", x), **K)
    beam(b, (-hx + .074, hy - .05, .20), (hx - .074, hy - .05, .20), .030, .050, PINE, s("bk"), **K); planks(b, -hx, hx, -hy, hy - .078, zt, .024, 5, s("tp"), PINE, PK, None, .06, .006)
    for y in (-hy + .011, hy - .090): beam(b, (-hx, y, zt + .050), (hx, y, zt + .050), .022, .100, PINE, s("sd", y), **K)
    for x in (-hx + .011, hx - .011): beam(b, (x, -hy + .022, zt + .050), (x, hy - .101, zt + .050), .022, .100, PINE, s("se", x), **K)
    xs = (-hx + .022, -.262, .262, hx - .022)
    [beam(b, (x, -hy + .022, zt + .040), (x, hy - .101, zt + .040), .012, .080, PINE, s("dv", x), **K) for x in xs[1:3]]
    for i in range(6): cabbage(b, s("cb", i), (-.655 + .245 * (i % 2), -.285 + .200 * (i // 2), zt + .050), .098, "pale")
    for i in range(4): lettuce(b, s("lt", i), (-.125 + .250 * (i % 2), -.235 + .285 * (i // 2), zt + .012), .128)
    pile(b, s("tm"), in_rect(xs[2] + .010, xs[3] - .006, -hy + .026, hy - .105), (xs[2], xs[3], -hy + .02, hy - .1), 74, [("tomato", .034, 3), ("tomato", .029, 1)], zt + .002, zt + .22, cone=.04, c=(.52, -.04), nseg=11)
    zb, zf = 1.56, 1.40; yb, yf = hy - .05, -hy - .16                                            # rain cloth: high at the back, propped in front on two poles
    beam(b, (-hx - .10, yb - .036, zb - .02), (hx + .10, yb - .036, zb - .02), .030, .050, PINE, s("rg"), **K)
    for sx in (-1, 1): bar(b, (sx * (hx + .05), yf - .10, 0), (sx * (hx + .02), yf + .012, zf + .030), .015, s("pp", sx), OILED, 9, .003); ring_ = A([sx * (hx + .02), yf + .010, zf - .004]); loop(b, ring_, .024, .0034, Z, IRON, s("rn", sx), 20, 6); rope_line(b, ring_ + A([sx * .02, -.016, .010]), (sx * (hx + .28), yf - .46, .035), .03, .0045, s("gy", sx)); peg_ = A([sx * (hx + .28), yf - .46, 0]); bar(b, peg_ + A([-sx * .02, .03, -.10]), peg_ + A([sx * .012, -.018, .075]), .014, s("pg", sx), OILED, 8, 0., .1)
    E = roof_cloth(b, ((-hx - .06, yb - .036, zb + .014), (hx + .06, yb - .036, zb + .014)), ((-hx - .06, yf, zf), (hx + .06, yf, zf)), CANVAS, s("rc"), 61, 15, .035, 3, .004); valance(b, E, .13, CANVAS, s("vl"), -Y, .24, .035, .008); rope_line(b, (-hx - .02, yf + .010, zf + .004), (hx + .02, yf + .010, zf + .004), .010, .0045, s("fr"))
    slate(b, (-.52, -hy - .0125, zt + .048), .15, .085, s("s1"), "squash", 3); slate(b, (.0, -hy - .0125, zt + .048), .15, .085, s("s2"), "herb", 4); slate(b, (.52, -hy - .0125, zt + .048), .15, .085, s("s3"), "apple", 6)
    fcrate(b, (-.36, .02, 0), .52, .36, .20, s("c1"), 2); [cabbage(b, s("cc", i), (-.48 + .235 * i, .02, .125), .100, "pale") for i in range(2)]; fcrate(b, (.34, .02, 0), .52, .36, .20, s("c2"), 2); pile(b, s("t2"), in_rect(.10, .58, -.14, .18), (.10, .58, -.14, .18), 58, [("tomato", .033, 1)], .024, .26, cone=.02, c=(.34, .02), nseg=9)
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, zt + .20), [(x, y, z) for x in (-hx - .1, hx + .1) for y, z in ((yf, zf - .02), (yf, zf + .03), (yb, zb - .04), (yb, zb + .03))], *[bar_hull((sx * (hx - .05), hy - .05, zt), (sx * (hx - .05), hy - .05, 1.62), .05, .05) for sx in (-1, 1)], *[bar_hull((sx * (hx + .05), yf - .10, 0), (sx * (hx + .02), yf + .01, zf), .04, .04) for sx in (-1, 1)]], pivot="centre of the table at ground level; the open side is -Y (Unreal: +Y)", view=dict(MV, eye=1.50, fill=.84, az=-112), close=dict(at=(-.05, -.15, .86), dist=1.30, az=-104, pitch=26), notes="Greengrocer's tray under a rain cloth on a showery morning: cabbages, salad heads and a heap of tomatoes in three compartments, two more crates below. The cloth falls from the back to the front so that the rain drips clear of the goods; two poles, cords and pegs hold it. Tray 1.60 x 0.84 m at 0.70 m, the cloth ends 1.27 m above the ground in front, so buyers stand outside. 1.62 m high; pegs reach 1.04 m in front of the middle.")

# ---------------------------------------------------------------- 1879 closed stall, bulging with goods
@lean(.6)
def bulging_stall(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, hy, zt = .95, .46, .62
    bumps = ((-.70, -.08, .20, .34), (-.30, .10, .27, .38), (.10, -.10, .17, .32), (.38, .10, .22, .30), (.70, -.02, .29, .36))        # soft heaps, the cloth is stretched from one to the next
    def top(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float); q = sum(np.exp(18 * h * np.exp(-1.5 * (((x - a) / r) ** 2 + ((y - c) / (r * .92)) ** 2) ** 1.35)) for a, c, h, r in bumps); return zt + .030 + np.log(q - len(bumps) + 1) / 18
    for x in (-hx + .06, hx - .06): [beam(b, (x, y, 0), (x, y, zt - .024), .055, .055, TIMBER, s("lg", x, y), up=X, **UW) for y in (-hy + .06, hy - .06)]; beam(b, (x, -hy + .08, .16), (x, hy - .08, .16), .030, .060, TIMBER, s("rl", x), **UW)
    planks(b, -hx, hx, -hy, hy, zt, .024, 5, s("tp"), TIMBER, UW, None, .06, .005)
    for i, (x, L, kd) in enumerate(((-.60, .52, 0), (0, .50, 1), (.60, .52, 2))):
        fcrate(b, (x, -.05, 0), L, .60, .24, s("cr", i), 2, (PINE, TIMBER, PINE)[i])
        if kd == 0: pile(b, s("p0"), in_rect(x - .24, x + .24, -.33, .23), (x - .24, x + .24, -.33, .23), 44, [("potato", .040, 1)], .024, .30, cone=.02, c=(x, -.05), nseg=10)
        elif kd == 1: [gourd(b, (x - .14 + .28 * (k % 2), -.20 + .28 * (k // 2), .135), .118, s("gd", k), (.1, .1, 1)) for k in range(4)]
        else: pile(b, s("p2"), in_rect(x - .24, x + .24, -.33, .23), (x - .24, x + .24, -.33, .23), 70, [("onion", .034, 1)], .024, .30, cone=.02, c=(x, -.05), nseg=9)
    G = cover(b, hx + .035, hy + .035, top, .30, s("cv"), YELLOW, .045, .0038, .024, 10, 85, 65, .06, .016)
    n = G.shape[0]
    for k in (int(n * .36), int(n * .64)): P = on_cloth(G, k, 0, .008); tube(b, P, .0062, ROPE, 7, s("rp", k)); [tube(b, path(0, [P[i], P[i] + A([0, e * .012, -.05]), A([P[i][0], e * (hy - .02), .165])], 0, 10), .0062, ROPE, 7, s("rq", k, i)) for i, e in ((0, -1), (-1, 1))]
    Q = on_cloth(G, G.shape[1] // 2, 1, .013); tube(b, Q, .0062, ROPE, 7, s("rl2"))
    for i, e in ((0, -1), (-1, 1)): p = Q[i]; q0 = A([p[0] + e * .03, p[1], .135]); tube(b, path(0, [p, (p + q0) / 2 + X * e * .01, q0], 0, 10), .0062, ROPE, 7, s("we", e)); strap_weight(b, (q0[0], q0[1], .0), s("sw", e))
    return res(b, [box_hull(-hx - .05, hx + .05, -hy - .06, hy + .06, 0, zt + .06), [(x, y, z) for x, y, z in ((-.85, -.30, zt + .05), (.85, -.30, zt + .05), (-.85, .35, zt + .05), (.85, .35, zt + .05), (-.70, 0, zt + .30), (.70, 0, zt + .38), (-.2, .1, zt + .34))]], pivot=FLOOR, view=dict(MV, eye=1.50, fill=.82, az=-116), close=dict(at=(-.30, -.40, .42), dist=1.50, az=-108, pitch=14), notes="Closed stall that is still full: the yellow striped cloth bulges over heaps of goods, and below its hem stand crates of potatoes, squashes and onions. Two ropes across and one along hold it, with cast weights at the ends. The shapes under the cloth are closed; there is nothing on the table inside, so do not open it. 2.28 x 1.16 m with the ropes, 0.96 m high.")

# ---------------------------------------------------------------- 1880 cart canopy hung with goods
@lean(.6)
def loaded_canopy(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, hy = CART; hyo = hy + .024; Hf, Hb = 1.46, 1.16; cart_posts(b, (Hf, Hb, Hf, Hb), seed)
    for sx in (-1, 1): x = sx * (hx - .06); beam(b, (x + sx * .029, -hyo - .22, Hf + .066 - .001), (x + sx * .029, hyo + .10, Hb - .034), .024, .044, OILED, s("rf", sx), up=Z, **OW)
    for y, z in ((-hyo, Hf - .055), (hyo, Hb - .055)): beam(b, (-hx + .077, y, z), (hx - .077, y, z), .026, .042, OILED, s("rl", y), **OW)
    m_ = (Hf - Hb) / (2 * hyo); zr = lambda y: (Hf + Hb) / 2 - y * m_ + .012
    for y in (-hyo - .19, 0, hyo + .07): beam(b, (-hx - .10, y, zr(y) + .022), (hx + .10, y, zr(y) + .022), .030, .022, OILED, s("pu", y), **OW)
    ya, yb = -hyo - .22, hyo + .12; E = roof_cloth(b, ((-hx - .10, yb, zr(yb) + .036), (hx + .10, yb, zr(yb) + .036)), ((-hx - .10, ya, zr(ya) + .036), (hx + .10, ya, zr(ya) + .036)), YELLOW, s("cl"), 61, 21, .012, 3, .003); valance(b, E, .15, YELLOW, s("va"), -Y, .225, .045, .008)
    zf = Hf - .076                                                                             # goods on hooks along the front rail
    hk = lambda x, y, z: (tube(b, path(0, [(x, y, z + .030), (x, y - .022, z + .018), (x, y - .024, z - .002), (x, y - .012, z - .016), (x, y - .002, z - .008)], 0, 12), .0026, IRON, 6, s("hk", x, y)), A([x, y - .012, z - .014]))[1]
    for i, (x, kd) in enumerate(((-.60, "plait"), (-.42, "pep"), (-.26, "herb"), (-.08, "plait"), (.10, "pep"), (.27, "herb2"), (.44, "plait"), (.61, "pep"))):
        p = hk(x, -hyo - .013, zf)
        if kd == "plait": plait(b, p, s("pl", i), 10, .40)
        elif kd == "pep": peppers(b, p, s("pp", i), 22)
        else: bundle(b, p - Z * .012, s("hb", i), .34, ("green", "purple")[kd == "herb2"], 12, 5)
    zs = .62; planks(b, -hx + .077, hx - .077, hyo - .24, hyo - .030, zs, .018, 2, s("sh"), OILED, OW, None, .06, .003)     # shelf at the back with jars
    for sx in (-1, 1): x = sx * (hx - .06); beam(b, (x - sx * .024, hyo - .24, zs - .030), (x - sx * .024, hyo + .017, zs - .030), .014, .024, OILED, s("sb", sx), **OW); beam(b, (x - sx * .024, hyo - .225, zs - .040), (x - sx * .024, hyo - .006, zs - .27), .014, .024, OILED, s("sk", sx), up=X, **OW)
    beam(b, (-hx + .077, hyo - .240, zs + .030), (hx - .077, hyo - .240, zs + .030), .010, .022, OILED, s("sl"), **OW)
    for i in range(9): x = -.605 + .151 * i; k = i % 3; (preserve(b, (x, hyo - .130, zs), .050, .125, ("plum", "apple", "quince")[(i // 3) % 3], s("pv", i), FLAX) if k != 1 else crock(b, (x, hyo - .130, zs), .056, .120, s("ck", i), (TERRA, GREENGLZ, CREAM)[(i // 3) % 3], FLAX))
    P = [(sx * (hx - .06), sy * hyo) for sx in (-1, 1) for sy in (-1, 1)]
    return res(b, [*[bar_hull((x, y, -.16), (x, y, Hf if y < 0 else Hb), .045, .045) for x, y in P], [(x, y, z) for x in (-hx - .1, hx + .1) for y, z in ((ya, zr(ya) - .15), (ya, zr(ya) + .05), (yb, zr(yb) - .02), (yb, zr(yb) + .05))], box_hull(-hx + .08, hx - .08, hyo - .24, hyo, zs - .04, zs + .14)], pivot=CARTPIV, view=dict(MV, eye=1.1, fill=1.06, ground=False, refs=False, az=-112), close=dict(at=(-.10, -.30, 1.16), dist=1.25, az=-104, pitch=4), connections=cart_clamps(), notes="Sloping yellow striped roof for the vendor's handcart ORRA-0401, high in front and low at the back, hung full of goods: three plaits of bulbs, three strings of peppers, two bundles of herbs, and a shelf with nine jars at the back. It clamps to the outside of the side rails like ORRA-0380 and needs a bed of 1.60 x 0.86 m with rails up to 5 cm thick. 1.80 x 1.25 m, roof 1.60 m above the rails in front.")
