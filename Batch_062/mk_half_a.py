"""ORRA-2361 to 2370: market goods at the end of a shift: partly sold, partly packed, nothing spoiled for show."""
from mk_base import *

# ---------------------------------------------------------------- 2361 last apples in a tipped crate on a stack of empties
@lean(.8)
def tipped_crate(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); L, W, H = .60, .40, .23
    for i, (dx, yw) in enumerate(((0, .0), (.012, .035), (-.008, -.02))): q = PBuf(); fcrate(q, (0, 0, 0), L, W, H, s("e", i), 2, (PINE, TIMBER, PINE)[i]); b.merge(q.xform(rot("z", yw), (dx, .01 * i, i * (H + .003)))); [straw_bed(b, dx - .24, dx + .20, -.14, .15, i * (H + .003) + .022, .018, s("es", i))] if i < 2 else None
    z0 = 3 * (H + .003); beam(b, (-.24, .150, z0 + .040), (.24, .150, z0 + .040), .060, .080, TIMBER, s("bl"), **UW); a = .262; q = PBuf(); fcrate(q, (0, 0, 0), L, W, .16, s("tp"), 1, PINE); straw_bed(q, -L / 2 + .02, L / 2 - .02, -W / 2 + .02, W / 2 - .02, .0225, .020, s("sb"))
    for j, (n, y, x0) in enumerate(((7, -.146, -.250), (5, -.080, -.215), (2, -.016, -.180))):       # rolled down to the front edge
        for i in range(n): r = .0355 * g.uniform(.94, 1.04); ffruit(q, (x0 + .0765 * i, y + .003 * g.normal(), .046 + r), r, "apple", s("ap", j, i), unit(g.normal(0, 1, 3) + (0, 0, .4)), 14, i % 2 == 0)
    slate(q, (.12, -W / 2 - .0125, .085), .12, .07, s("sl"), "apple", 2, XZY, .010, .006); leaves(q, A([(.10, .06, .047), (-.12, .10, .047), (.20, .12, .047)]), nrm_rows(A([(1, .4, .1), (-.6, 1, .1), (.3, -1, .1)])), Z + np.zeros((3, 3)), .075, .036, CELL["orchard"], LEAF4, droop=.2)
    b.merge(q.xform(rot("x", a), A([0, -.200 + .200 * math.cos(a) + .004, z0 + .200 * math.sin(a) + .003]))); r = .036
    ffruit(b, (.44, -.30, r), r, "apple", s("fl"), (.6, .2, .4), 14, True)
    q = PBuf(); fcrate(q, (0, 0, -H / 2), L, W, H, s("ln"), 2, TIMBER); b.merge(q.xform(rot("y", np.pi / 2), A([L / 2 + H / 2 + .024, .05, L / 2])))
    return res(b, [box_hull(-.32, .32, -.21, .22, 0, z0), [A([x, y, z0 + z]) for x in (-.30, .30) for y, z in ((-.21, .0), (-.22, .16), (.20, .08), (.17, .27))], box_hull(.32, .56, -.15, .25, 0, .61)], pivot=FLOOR, view=dict(MV, eye=1.45, fill=.82, az=-112), close=dict(at=(-.04, -.10, z0 + .12), dist=.95, az=-106, pitch=36), notes="Late in the day: the last fourteen apples have been shaken to the front of a crate that is propped up on a block, three empties below it and a fourth stands on end beside them. One apple has rolled to the ground. 0.87 x 0.59 m, 0.96 m high. The crates are nailed boxes of 0.60 x 0.40 m and stack with the ones of the other batches of this family.")

# ---------------------------------------------------------------- 2362 last three fish in a tub of melted ice
@lean(.75)
def melted_tub(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); R, H = .34, .30
    stave_tub(b, (0, 0, .055), R * .90, R, H, 22, s("tb"), OILED, .022, (.14, .78)); [beam(b, (-.27, y, .0275), (.27, y, .0275), .060, .055, TIMBER, s("sk", y), **UW) for y in (-.14, .14)]
    zw = .055 + .195; water_disc(b, (0, 0, zw), R * .955 - .022, s("wt"), 44)
    for i in range(30): t, r = g.uniform(0, 6.28), .28 * math.sqrt(g.random()); k = .012 + .016 * g.random(); px, py = r * math.cos(t), r * math.sin(t); px = px if abs(px) > .17 or abs(py) > .20 else np.sign(px) * .21; blob(b, (px, py, zw + .002), (k * 1.3, k, k * .7), ICE, s("ic", i), 2, .35)
    for i in range(3): x = -.10 + .10 * i; y = -.15 + .03 * i; d = unit([.10 * (i - 1), 1, .02]); fish(b, A([x, y, zw + .008]), d, unit([.25 * (-1) ** i, 0, 1]), (.28, .26, .30)[i], (2, 1, 2)[i], s("f", i), .02)
    weed(b, .14, .13, zw + .012, .20, 2.2, s("w"), 5, .5); q = PBuf(); scoop(q, (0, 0, 0), np.eye(3), s("sc"), OILED, .17, .046); b.merge(q.xform(rot("z", 2.5) @ rot("y", .35), A([.175, .02, zw + .075])))
    c = np.linspace(0, 2 * np.pi, 81)[:-1]; S_ = np.stack([.25 * np.cos(c), .25 * np.sin(c)], 1)                              # empty baskets, turned over and stacked to drip
    for i in range(4): q = PBuf(); weave_form(q, S_, lambda t: .80 + .20 * t, .135, s("bk", i), 22, .0080); b.merge(q.xform(rot("x", np.pi) @ rot("z", .4 * i), A([.70 + .006 * (-1) ** i, .02 + .008 * i, .146 + .042 * i])))
    [stain(b, (x, y, 0), rx, ry, s("pd", x), WATER, .0015, 36) for x, y, rx, ry in ((.60, -.30, .24, .13), (-.10, -.42, .16, .08))]
    towel(b, -.12, .08, -R - .004, .055 + H + .001, .16, .13, FLAX, s("tw"), .015, .005, 2.2)
    return res(b, [disc_hull(R + .01, 0, .055 + H, 14), disc_hull(.27, 0, .30, 12, (.70, .02))], pivot="centre of the tub at ground level; the baskets stand at +X", view=dict(MV, eye=1.35, fill=.82, az=-114), close=dict(at=(0, -.02, zw + .02), dist=.88, az=-106, pitch=44), notes="What is left at the fishmonger's in the evening: three fish and a few lumps of ice in a tub of cold water, a wooden scoop, a cloth over the rim. Four empty baskets are stacked upside down and drip. 1.32 x 0.84 m with the puddles, tub 0.68 m across, 0.40 m high with the scoop. Water and puddles use the project's still-water material.")

# ---------------------------------------------------------------- 2363 balance packed into its case
@lean(.85)
def packed_balance(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H, t = .46, .27, .085, .011; hx, hy = W / 2, D / 2
    beam(b, (-hx, 0, .005), (hx, 0, .005), D, .010, OILED, s("bt"), **VW)
    for y in (-hy + t / 2, hy - t / 2): beam(b, (-hx, y, .010 + (H - .010) / 2), (hx, y, .010 + (H - .010) / 2), t, H - .010, VARN, s("sd", y), **VW)
    for x in (-hx + t / 2, hx - t / 2): beam(b, (x, -hy + t, .010 + (H - .010) / 2), (x, hy - t, .010 + (H - .010) / 2), t, H - .010, VARN, s("se", x), **VW)
    zb = .052                                                                                  # lined bed with places for the parts
    beam(b, (-hx + t, 0, .010 + (zb - .010) / 2), (hx - t, 0, .010 + (zb - .010) / 2), D - 2 * t, zb - .010, SAGEL, s("ln"), step=(.05, .05, .02), r=.004, amp=.0010, chips=0., grime=.25)
    # two pans, one inside the other, turned over
    for i in range(2): lathe(b, [(0, .0275), (.029, .0265), (.054, .020), (.068, .005), (.0715, .0), (.074, .0), (.070, .006), (.056, .022), (.030, .029), (0, .030)], (-.132, .034, zb + .0005 + .0045 * i), Z, 44, BRASS, s("pn", i), closed=False)
    tube(b, path(0, [(-.190, .034, zb + .030), (-.15, .06, zb + .038), (-.105, .02, zb + .036), (-.07, .05, zb + .020)], .002, 20), .0014, BRASS, 5, s("ch0"))
    yb = -.078; sweep(b, [(-.195, yb, zb + .007), (-.10, yb, zb + .0085), (0, yb, zb + .010), (.10, yb, zb + .0085), (.195, yb, zb + .007)], Y, Z, [.012, .018, .026, .018, .012], .008, BRASS, s("bm"), 6, 3.); [loop(b, (x, yb, zb + .006), .010, .0018, Z, BRASS, s("lp", x), 18, 6) for x in (-.203, .203)]; rod(b, (0, yb + .010, zb + .010), (0, yb + .078, zb + .006), .0022, BRASS, s("pt"), 8); loop(b, (0, yb - .018, zb + .006), .008, .0017, Z, BRASS, s("lq"), 18, 6)
    for i, (x, y) in enumerate(((.010, .064), (.036, .050), (.060, .066))): wrap(b, (x, y, zb + .006), Z, .013, .0016, 3, .0034, s("cc", i), BRASS)                   # chains, rolled up
    rnd(b, [(0, 0), (.012, 0), (.0135, .004), (.0135, .010), (.0085, .015), (.0085, .150), (.0125, .158), (.006, .166), (0, .167)], (.115, .102, zb + .0135), BRASS, s("po"), 20, axis=-Y)      # the stand unscrewed
    for i, r in enumerate((.0215, .0180, .0145, .0118, .0095)): y = .096 - (0, .046, .085, .117, .143)[i]; x = .182; loop(b, (x, y, zb + .001), r * 1.12, .0014, Z, OILED, s("rg", i), 24, 6); (weight(b, (x, y, zb - .004), r, s("w", i)) if i != 2 else rnd(b, [(0, .0), (r, 0), (r, .0008), (0, .0008)], (x, y, zb + .0004), SOOTB, s("ho"), 20))
    weight(b, (hx + .060, -.070, 0), .0145, s("w3"))                                             # one weight still stands beside the case
    a = 1.86; q = PBuf(); beam(q, (-hx, D / 2, .006), (hx, D / 2, .006), D, .012, VARN, s("ld"), up=Z, **VW); [beam(q, (-hx, y, -.008), (hx, y, -.008), t, .016, VARN, s("lr", y), **VW) for y in (t / 2, D - t / 2)]; [beam(q, (x, t, -.008), (x, D - t, -.008), t, .016, VARN, s("ls", x), **VW) for x in (-hx + t / 2, hx - t / 2)]; slab(q, rect(-hx + t, hx - t, -D + t, -t), (A([0, 0, -.0016]), np.stack([X, -Y, -Z], 1)), .0016, SAGEL, s("ll"), .0004); beam(q, (-.022, D + .0020, .004), (.022, D + .0020, .004), .0035, .022, BRASS, s("lt"), up=Z, **IK); [strap(q, (-hx + .050 + .30 * k, .055, -.0035), (-hx + .115 + .30 * k, .055, -.0035), -Z, .014, s("bd", k), .0015, LEATHER) for k in (0, 1)]
    b.merge(q.xform(rot("x", a), A([0, hy + .004, H + .012]))); [rod(b, (x - .020, hy + .005, H + .004), (x + .020, hy + .005, H + .004), .0040, BRASS, s("hg", x), 10) for x in (-.14, .14)]; loop(b, (0, -hy - .004, H - .024), .0065, .0016, X, BRASS, s("ct"), 14, 6)
    q = PBuf(); folded(q, (0, 0, 0), .16, .10, .016, 3, s("fc"), CHECK); b.merge(q.xform(rot("z", -.35), A([-hx - .110, -.050, 0])))
    pts = [A([x, hy + .004, H + .012]) + rot("x", a) @ A([0, y, z]) for x in (-hx, hx) for y in (0, D) for z in (-.016, .012)]
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, zb + .03), pts], pivot="centre of the underside of the case; the merchant sits at -Y (Unreal: +Y)", view=dict(MV, **small(.12, 66, .84, az=-112, eye=.55)), close=dict(at=(-.02, -.02, .07), dist=.60, az=-104, pitch=46), notes="The market is over and the scale goes home: beam, two brass pans, rolled chains, unscrewed stand and four weights lie in a lined case, the fifth weight still stands beside it, its place is empty. The lid is open. Case 0.46 x 0.27 m, 0.085 m high, 0.36 m with the open lid. It is the travelling version of the scales in this family, not the same parts as ORRA-1863.")

# ---------------------------------------------------------------- 2364 basket lying on its side with the last fruit
@lean(.75)
def tipped_basket(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); c = np.linspace(0, 2 * np.pi, 91)[:-1]; R, H = .205, .19; q = PBuf(); weave_form(q, np.stack([R * np.cos(c), R * np.sin(c)], 1), lambda t: .72 + .28 * t ** .8, H, s("bk"), 26, .0072)
    P = [(0, R * math.cos(t), H + .22 * math.sin(t)) for t in np.linspace(0, np.pi, 15)]; twist_handle(q, path(0, P, 0, 30), s("hd"), .0062, .0064)
    G = A([[(r * math.cos(t), r * math.sin(t), z + .005 * math.sin(4 * t)) for r, z in ((.02, .018), (.10, .020), (.140, .030), (.168, .10), (.192, .175))] for t in np.linspace(0, 2 * np.pi, 55)]); slab_grid(q, G[:, ::-1], .0024, CHECK, s("cl"), grime=.3); tl = math.pi / 2 - math.atan2(R * .28, H) + .02; b.merge(q.xform(rot("x", tl) , A([0, .17, R * .74])))
    b_ = [((-.03, .02), "apple", .036), ((.055, .035), "apple", .035), ((.01, -.045), "quince", .036), ((-.105, -.075), "pear", .031), ((.145, -.105), "apple", .036)]
    for i, ((x, y), kd, r) in enumerate(b_): h = r * (.93 if kd != "pear" else .95) + (.018 if y > .0 else 0); ffruit(b, (x, y, h), r, kd, s("f", i), unit(g.normal(0, 1, 3) * (1, 1, .5)) if kd != "pear" else (.9, -.4, .12), 14, True)
    slab(b, rect(-.125, .125, -.075, .075), (A([.02, -.225, .016]), X3), .016, OILED, s("bd"), .004); z = .016                      # board with halved apples and a knife
    for i, (x, y, yw) in enumerate(((-.050, -.235, .4), (.022, -.200, 1.9))):
        w = PBuf(); r = .034; ffruit(w, (0, 0, 0), r, "apple", s("hf", i), Z, 18, False); V = w.V[-1]; V[:, 1] = np.maximum(V[:, 1], 0.); h = V[V[:, 1] < 1e-6]; t = np.linspace(0, 2 * np.pi, 29)[:-1]; rim = A([h[np.argmax(h[:, 0] * math.cos(q) + h[:, 2] * math.sin(q))][[0, 2]] * .95 for q in t]); rim = [p for k, p in enumerate(rim) if np.linalg.norm(p - rim[k - 1]) > .002]; slab(w, ccw([tuple(p) for p in rim]), (A([0, -.0012, 0]), XZY), .0016, CRUMB, s("fs", i), .0003)
        [blob(w, (dx, -.0014, .002), (.0022, .0010, .0046), CHAR, s("pp", i, dx), 1, .1) for dx in (-.005, .005)]; b.merge(w.xform(rot("z", yw) @ rot("x", -np.pi / 2), A([x, y, z + r * .93])))
    knife(b, (.085, -.262, z + .002), 2.0, .115, s("kn")); leaves(b, A([(-.16, .04, .004), (.17, .02, .004), (-.06, -.13, .004)]), nrm_rows(A([(-1, .4, .1), (1, .5, .1), (.2, -1, .1)])), Z + np.zeros((3, 3)), .070, .034, CELL["orchard"], LEAF4, droop=.15)
    return res(b, [[A([0, .17, R * .74]) + rot("x", tl) @ A([r * math.cos(t), r * math.sin(t), h]) for r, h in ((.155, 0), (.215, H)) for t in np.arange(10) * 2 * np.pi / 10], box_hull(-.105, .145, -.30, -.15, 0, .05)], pivot=TB, view=dict(MV, **small(.10, 62, .84, az=-112, eye=.45)), close=dict(at=(.02, -.10, .05), dist=.62, az=-106, pitch=34), notes="Fruit basket laid on its side to show that it is nearly empty: two apples and a quince in its mouth, a pear and an apple in front, a board with pieces to taste and a knife. The checked cloth has slipped. 0.46 x 0.57 m, 0.42 m high.")

# ---------------------------------------------------------------- 2365 long trug with the last roots and a heap of leaves
@lean(.7)
def soily_trug(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); L, W, H = .66, .36, .15; n = 7
    a = np.linspace(-1.18, 1.18, n + 1)                                                          # trug of bent willow boards on two feet
    pt = lambda u: A([0, (W / 2) * math.sin(u) / math.sin(1.18), H * (1 - math.cos(u)) / (1 - math.cos(1.18)) + .030])
    for i in range(n):
        p, q_ = pt(a[i]), pt(a[i + 1]); out = unit(np.cross(X, q_ - p)); out *= -np.sign(out[2]); lap = unit(q_ - p) * .009; p, q_ = p - lap + out * .0072 * (i > n // 2), q_ + lap + out * .0072 * (i < n // 2); G = A([[p + (q_ - p) * v + X * x + Z * .10 * (abs(x) / (L / 2)) ** 2.6 for v in (0, .5, 1)] for x in np.linspace(-L / 2, L / 2, 21)]); slab_grid(b, G, .0065, OILED, s("sl", i), grime=.5)
    lift = lambda x: Z * .10 * (abs(x) / (L / 2)) ** 2.6; xe = np.linspace(-L / 2, L / 2, 17)
    for e in (-1, 1): tube(b, path(0, [pt(e * 1.18) + X * x + lift(x) for x in xe], 0, 40), .0105, WILLOW, 9, s("rm", e)); tube(b, path(0, [pt(u) + X * e * L / 2 + lift(L / 2) for u in np.linspace(-1.18, 1.18, 13)], 0, 30), .0105, WILLOW, 9, s("re", e)); [wrap(b, pt(k * 1.18) + X * e * L / 2 + lift(L / 2), unit(A([e, 0, .7])), .0125, .0032, 4, .0062, s("rw", e, k)) for k in (-1, 1)]
    P = [A([0, y, z]) for y, z in ((W / 2 + .010, H - .01), (W / 2 + .012, H + .09), (W / 2 * .72, H + .20), (0, H + .245), (-W / 2 * .72, H + .20), (-W / 2 - .012, H + .09), (-W / 2 - .010, H - .01))]; sweep(b, path(0, P, 0, 25), X, np.stack([np.cross(q_, X) for q_ in nrm_rows(np.gradient(path(0, P, 0, 25), axis=0))]) * -1, .028, .009, WILLOW, s("hd"), 6, 5.); [nails(b, A([(0, e * (W / 2 + .0165), H + .028)]), A([(0, e, 0)]), .0045, s("nl", e)) for e in (-1, 1)]
    for x in (-.17, .17): beam(b, (x, -.12, .015), (x, .12, .015), .036, .030, OILED, s("ft", x), **OW)
    zt = lambda x, y: pt(math.asin(y * math.sin(1.18) / (W / 2)))[2] + lift(x)[2] + .012; G = A([[(x, y, max(zt(x, y), .056 + .010 * math.sin(9 * x + 2) * math.cos(14 * y))) for x in np.linspace(-.25, .22, 25)] for y in np.linspace(-.085, .085, 13)]); slab_grid(b, G.transpose(1, 0, 2), .008, SOIL, s("so"), grime=.6)
    for i, (x, y, r) in enumerate(((-.19, .02, .036), (-.12, -.035, .030), (-.13, .05, .034), (-.05, .01, .031), (-.23, -.04, .026))): ffruit(b, (x, y, .062 + r * .72), r, "potato", s("p", i), g.normal(0, 1, 3), 13, False)
    q = PBuf(); root_bunch(q, (.13, -.005, .095), (-1, .25, -.10), "carrot", 2, s("ca"), .0165, .16, .4); low = lambda P: np.array([zt(float(np.clip(x, -.33, .33)), float(np.clip(y, -.165, .165))) - .002 for x, y in P[:, :2]]); b.merge(q.deform(lambda P: np.c_[P[:, 0], np.clip(P[:, 1], -.17, .17), np.maximum(P[:, 2], low(P))]));          # the greens lie on the boards
    ffruit(b, (.055, -.055, .090), .033, "beet", s("bt"), (.3, -.6, .5), 14)
    c0 = A([.50, -.05, 0]); m = 26; t = g.uniform(0, 6.28, m); r_ = .13 * np.sqrt(g.random(m)); pp = np.stack([c0[0] + r_ * np.cos(t), c0[1] + r_ * np.sin(t), .012 + .075 * (1 - r_ / .13) * g.random(m)], 1); dd = nrm_rows(np.stack([np.cos(t) + .5 * g.normal(size=m), np.sin(t) + .5 * g.normal(size=m), .25 + .2 * g.random(m)], 1)); lv = PBuf(); leaves(lv, pp, dd, Z + .25 * g.normal(size=(m, 3)), .17, .060, CELL["creeper"], LEAF4, droop=.5); b.merge(lv.deform(lambda P: np.c_[P[:, :2], np.where(P[:, 2] < .006, .006 + .15 * (P[:, 2] - .006).clip(-.03, 0), P[:, 2])]))          # cut-off leaves
    q = PBuf(); t_brush(q, s("br"), .20, .050); b.merge(grounded(q).xform(rot("z", .5), A([-.10, -.345, .0]))); q = PBuf(); folded(q, (0, 0, 0), .20, .13, .020, 2, s("cl"), GREYL, .008); b.merge(q.xform(rot("z", -.3), A([.20, -.335, 0]))); knife(b, (.40, -.27, .002), .4, .11, s("kn"))
    return res(b, [box_hull(-L / 2, L / 2, -W / 2, W / 2, .0, H + .05), [(x, y, z) for x in (-.02, .02) for y, z in ((-W / 2, H), (W / 2, H), (-.10, H + .25), (.10, H + .25))]], pivot=FLOOR, view=dict(MV, **small(.16, 60, .84, az=-112, eye=.85)), close=dict(at=(-.04, -.03, .10), dist=.82, az=-106, pitch=42), notes="Boat-shaped trug of willow boards at closing time: earth on its bottom, five potatoes, two carrots and a beet are all that is left. Cut leaves, a knife, a scrubbing brush and a damp cloth beside it. Trug 0.66 x 0.38 m, 0.40 m high with the handle, 1.11 x 0.63 m with everything.")

# ---------------------------------------------------------------- 2366 unsold pots going back into the straw
@lean(.65)
def pot_packing(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); L, W, H, t = .92, .54, .44, .020; hx, hy = L / 2, W / 2; zb = .045
    for y in (-hy + t / 2, hy - t / 2):
        for k in range(3): h = H / 3; beam(b, (-hx, y, zb + h * (k + .5)), (hx, y, zb + h * (k + .5)), t, h - .003, PINE, s("sd", y, k), **PK)
    for x in (-hx + t / 2, hx - t / 2):
        for k in range(3): h = H / 3; beam(b, (x, -hy + t, zb + h * (k + .5)), (x, hy - t, zb + h * (k + .5)), t, h - .003, PINE, s("se", x, k), **PK)
        e = np.sign(x); beam(b, (x + e * .020, -hy + .02, zb + H * .74), (x + e * .020, hy - .02, zb + H * .74), .020, .050, PINE, s("ct", x), **PK); rope_grip(b, (hx * e + e * .020, 0, zb + H * .74), X * e, s("rg", x), .14, .06)
    planks(b, -hx, hx, -hy, hy, zb, .018, 4, s("bt"), PINE, PK, None, .06, .004); [beam(b, (x, -hy, .0135), (x, hy, .0135), .060, .027, PINE, s("ft", x), **PK) for x in (-.33, .33)]
    straw_bed(b, -hx + t, hx - t, -hy + t, hy - t, zb + .22, .090, s("st"), step=.035); zs = zb + .285                 # straw two thirds up, the first pots already in it
    for i, (x, y, kd, k, m, ax, an) in enumerate(((-.31, -.10, "bowl", 1.25, GREENGLZ, "y", 1.25), (-.25, .12, "jug", .95, TERRA, "x", 1.35), (-.02, -.09, "crock", 1.0, CREAM, "y", 1.45), (.03, .13, "bowl", 1.15, SLATEB, "x", -1.2), (.28, .10, "bottle", 1.0, GREENGLZ, "y", 1.50))): q = PBuf(); pot(q, kd, (0, 0, 0), k, s("p", i), m, 28); b.merge(q.xform(rot("z", .5 * i) @ rot(ax, an), A([x, y, zs + (.02 if kd == "bowl" else .055)])))
    g = np.random.default_rng(seed)
    for i in range(130): x, y = g.uniform(-hx + .06, hx - .06), g.uniform(-hy + .05, hy - .05); a, tl = g.uniform(0, 6.28), g.uniform(-.1, .55); d = A([math.cos(a) * math.cos(tl), math.sin(a) * math.cos(tl), math.sin(tl)]); p = A([x, y, zs + .012 * g.random()]); l = g.uniform(.07, .15); p1 = p + d * l; p1[0] = np.clip(p1[0], -hx + .03, hx - .03); p1[1] = np.clip(p1[1], -hy + .03, hy - .03); tube(b, path(0, [p, (p + p1) / 2 + Z * .010, p1], 0, 5), .0022, STRAW, 4, s("tf", i))
    for i in range(26): a = g.uniform(0, 6.28); p = A([.10 + .62 * g.random(), -hy - .10 - .30 * g.random(), .004]); d = A([math.cos(a), math.sin(a), 0]); tube(b, [p, p + d * .06 + Z * .006, p + d * .12], .0021, STRAW, 4, s("gr", i))                  # straw that fell on the ground
    [pot(b, "bowl", (.16, -hy - .24, .0225 * k), .95, s("bw", k), CREAM, 28) for k in range(4)]; pot(b, "jug", (.43, -hy - .26, 0), 1.25, s("jg"), SLATEB, 30); pot(b, "crock", (.62, -hy - .10, 0), 1.5, s("ck"), TERRA, 32)
    q = PBuf(); pot(q, "crock", (0, 0, 0), 1.05, s("wr"), GREENGLZ, 24); b.merge(q.xform(t=A([-.12, -hy - .22, .004]))); G = A([[(r * math.cos(a) * (1 + .08 * math.sin(3 * a)), r * math.sin(a) * (1 + .08 * math.sin(3 * a)), z + .012 * math.sin(5 * a + r * 20) * (r > .10)) for r, z in ((.02, .0030), (.075, .0030), (.095, .010), (.110, .055), (.118, .088), (.150, .070), (.190, .020), (.215, .008))] for a in np.linspace(0, 2 * np.pi, 49)]); slab_grid(b, G[:, ::-1] + A([-.12, -hy - .22, .0]), .0028, SAGEL, s("wc"), grime=.3)          # one pot sits in a cloth
    q = PBuf(); [beam(q, (-hx, -hy + W / 4 * (k + .5), .010), (hx, -hy + W / 4 * (k + .5), .010), W / 4 - .003, .018, PINE, s("ld", k), up=Z, **PK) for k in range(4)]; [beam(q, (x, -hy + .03, -.010), (x, hy - .03, -.010), .060, .020, PINE, s("lb", x), up=Z, **PK) for x in (-.30, .30)]
    b.merge(q.xform(rot("x", 1.36), A([0, hy + .125, .262])))
    return res(b, [box_hull(-hx - .04, hx + .04, -hy, hy, 0, zb + H), box_hull(-hx, hx, hy + .02, hy + .22, 0, .55), box_hull(-.24, .74, -hy - .38, -.02 - hy, 0, .22)], pivot=FLOOR, view=dict(MV, eye=1.45, fill=.82, az=-114), close=dict(at=(-.06, -.05, zb + .34), dist=1.05, az=-108, pitch=44), notes="The potter packs up: a crate on two battens, straw two thirds up, five pots already bedded in it, four bowls, a jug, a crock and one pot half wrapped in a cloth still wait on the ground. The lid leans behind the crate. Rope handles at both ends. Crate 0.92 x 0.54 m, 0.49 m high, 1.32 x 1.20 m with everything, 0.53 m to the edge of the leaning lid.")

# ---------------------------------------------------------------- 2367 cloth being measured, shelf half empty
@lean(.75)
def cloth_measuring(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, hy, zt = .80, .38, .82
    planks(b, -hx, hx, -hy, hy, zt, .028, 4, s("tp"), OILED, OW, None, .06, .002)
    for x in (-hx + .16, hx - .16): [beam(b, (x, y * 1.05, 0), (x, y * .72, zt - .078), .052, .048, OILED, s("lg", x, y), up=X, **OW) for y in (-hy + .05, hy - .05)]; beam(b, (x, -hy + .03, zt - .053), (x, hy - .03, zt - .053), .052, .050, OILED, s("hd", x), **OW); beam(b, (x, -hy + .115, .19), (x, hy - .115, .19), .028, .050, OILED, s("rg", x), **OW)
    planks(b, -hx + .08, hx - .08, -.215, .215, .240, .024, 3, s("sh"), OILED, OW, None, .06, .002); m = CLAYL
    yr = .16; r = .064; zc = zt + r + .002; bolt_roll(b, (-.36, yr, zc), X, .72, r, m, s("rl"), .040)                          # the roll, its cloth runs over the table and down in front
    P = [(yr - .002, zc + r + .0035), (yr - r * .72, zc + r * .72 + .003), (yr - r - .004, zc - .012), (yr - r - .030, zt + .010), (yr - r - .075, zt + .0045), (-.10, zt + .0045), (-hy + .030, zt + .0048), (-hy - .004, zt - .001), (-hy - .013, zt - .022), (-hy - .017, zt - .20), (-hy - .020, zt - .345)]; fover(b, -.335, .335, P, m, s("cl"), .006, 45, free=.24)
    q = PBuf(); beam(q, (-.50, 0, .004), (.50, 0, .004), .028, .008, VARN, s("yd"), up=Z, **VW); [beam(q, (x, 0, .0084), (x, .013 if k % 5 else .0, .0084), .0016, .0008, SOOTB, s("ym", k), up=Z, **IK) if k % 5 else beam(q, (x, -.014, .0084), (x, .014, .0084), .0020, .0008, SOOTB, s("ym", k), up=Z, **IK) for k, x in enumerate(np.linspace(-.48, .48, 21))]; b.merge(q.xform(rot("z", .02), A([.03, -.205, zt + .0085])))
    q = PBuf(); t_shears(q, s("sr"), .27); b.merge(q.xform(rot("z", 2.45), A([.62, -.20, zt + .004]))); blob(b, (.42, -.29, zt + .008), (.022, .011, .008), LIME, s("ck"), 2, .15)
    bolt_roll(b, (.44, .185, zt + .052), X, .32, .050, SAGEL, s("sm"), .02)
    for k, (mm, h) in enumerate(((OCHL, .022), (SPRIG, .026), (FLAX, .020))): folded(b, (-.62 + .006 * k, .14 - .004 * k, zt + .001 + (0, .024, .052)[k]), .24, .30, h, 3, s("fd", k), mm)
    x = -.58; [folded(b, (x, -.01, .241 + .046 * k), .30, .34, .044, 4, s("s1", k), (LINEN, CHECK, SAGEL)[k]) for k in range(3)]; bolt_roll(b, (-.24, .06, .241 + .052), X, .80, .050, OCHL, s("s2"), .03); bolt_roll(b, (-.20, -.075, .241 + .046), X, .74, .044, SLATEL, s("s3"), .03)          # little is left on the shelf below
    for i in range(7): g = np.random.default_rng(s("t", i)); a = g.uniform(0, 6.28); p = A([.05 + .5 * g.random(), -hy - .06 - .22 * g.random(), .002]); ps = path(0, [p, p + A([math.cos(a), math.sin(a), 0]) * .05, p + A([math.cos(a + 1), math.sin(a + 1), 0]) * .09], .012, 9); tube(b, ps, .0012, (CLAYL, FLAX, SLATEL)[i % 3], 5, s("th", i))
    return res(b, [box_hull(-hx, hx, -hy, hy, zt - .08, zt + .03), box_hull(-hx + .08, hx - .08, -.36, .36, 0, .40), bar_hull((-.40, yr, zc), (.40, yr, zc), .13, .13)], pivot=FLOOR, view=dict(MV, eye=1.60, fill=.84, az=-114), close=dict(at=(.05, -.12, zt + .06), dist=1.10, az=-108, pitch=34), notes="A length is being measured off: the red-clay cloth runs from its roll over the table and hangs down in front, a yard stick lies on it, shears and chalk are ready. Only a few pieces are left on the shelf and on the table, thread ends on the floor. 1.60 x 1.04 m with the thread ends on the floor, table 0.82 m high. The hanging cloth is a rigid mesh.")

# ---------------------------------------------------------------- 2368 three sacks rolled down low
@lean(.7)
def rolled_sacks(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hx, hy = .70, .30
    planks(b, -hx, hx, -hy, hy, .115, .022, 4, s("pl"), TIMBER, UW, None, .06, .014); [beam(b, (x, -hy, .0465), (x, hy, .0465), .080, .093, TIMBER, s("br", x), **UW) for x in (-hx + .06, 0, hx - .06)]
    for i, (x, y, R, H, m) in enumerate(((-.44, .02, .185, .30, GRAIN), (.0, -.01, .180, .21, LENTIL), (.44, .02, .175, .15, BEAN))):
        q = PBuf(); lathe(q, [(0, 0), (R * .80, 0), (R * .96, .022), (R * 1.03, H * .45), (R * .985, H - .020), (R * 1.055, H - .030), (R * 1.115, H - .008), (R * 1.09, H + .022), (R * 1.00, H + .030), (R * .925, H + .012), (R * .90, H - .030), (R * .905, H * .5)], (0, 0, 0), Z, 48, JUTE, s("sk", i), closed=False, grime=.45, rfn=lambda t, r: r * (1 + .018 * np.sin(3 * t + i) + .012 * np.sin(8 * t + 2 * i)))
        for k in range(2): tt = np.linspace(0, 2 * np.pi, 61)[:-1]; rr = R * (1.095 + .012 * k) * (1 + .018 * np.sin(3 * tt + i) + .012 * np.sin(8 * tt + 2 * i)); tube(q, np.stack([rr * np.cos(tt), rr * np.sin(tt), H + .004 - .016 * k + .003 * np.sin(5 * tt)], 1), .0048, JUTE, 6, s("fo", i, k), closed=True)     # rolled rim
        zf = H * .72; tt = np.linspace(0, 2 * np.pi, 49); rr = np.linspace(.02, 1, 12); F_ = lambda r, t: zf - .035 + .055 * r * r - .020 * math.exp(-((r * math.cos(t) - .3) ** 2 + (r * math.sin(t) + .2) ** 2) / .08); G = A([[(R * .915 * r * math.cos(t), R * .915 * r * math.sin(t), F_(r, t) + .0025 * math.sin(23 * r * math.cos(t)) * math.cos(19 * r * math.sin(t))) for r in rr] for t in tt]); slab_grid(q, G[:, ::-1], .006, m, s("fl", i), grime=.1)
        b.merge(q.xform(t=(x, y, .1152)))
    sc = PBuf(); scoop(sc, (0, 0, 0), np.eye(3), s("sc"), OILED, .15, .040); b.merge(sc.xform(rot("z", -2.2) @ rot("y", .42), A([-.36, .09, .1152 + .30 * .72 + .070])))
    q = PBuf(); lathe(q, [(0, 0), (.070, 0), (.072, .004), (.072, .118), (.069, .118), (.068, .006), (0, .006)], (0, 0, 0), Z, 36, OILED, s("ms"), closed=False); [band(q, .0725, z, z + .012, .0012, s("mb", z)) for z in (.012, .092)]; b.merge(q.xform(rot("z", .5) @ rot("x", np.pi / 2), A([.23, -.22, .115 + .0735])))
    n = 220; r = .16 * np.sqrt(g.random(n)); a = g.uniform(0, 6.28, n); [blob(b, (-.24 + 1.5 * r[i] * math.cos(a[i]), -hy - .16 + .7 * r[i] * math.sin(a[i]), .003 + .016 * max(0, 1 - r[i] / .10) * g.random()), (.0052, .0028, .0026), GRAIN, s("g", i), 0, .1) for i in range(n)]
    q = PBuf(); t_brush(q, s("br"), .24, .055); b.merge(q.xform(rot("z", 2.6), A([.18, -hy - .13, 0]))); P = [(-.10, -.085), (.10, -.085), (.125, .10), (-.125, .10)]; q = PBuf(); slab(q, P, (A([0, 0, .0045]), X3), .003, LEAD, s("dp"), .0006); [beam(q, (p0[0], p0[1], .018), (p1[0], p1[1], .018), .003, .030, LEAD, s("dw", k), up=Z, **IK) for k, (p0, p1) in enumerate((((-.10, -.085), (-.125, .10)), ((.10, -.085), (.125, .10)), ((-.10, -.085), (.10, -.085))))]; bar(q, (0, -.085, .022), (0, -.215, .038), .010, s("dh"), OILED, 9, 0., .1); b.merge(q.xform(rot("z", 1.9), A([.50, -hy - .17, 0])))
    [folded(b, (-hx - .22, -.05 + .012 * k, .001 + .014 * k), .34, .30, .013, 2, s("em", k), JUTE, .006) for k in range(4)]                              # empty sacks, folded
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .12), *[disc_hull(R * 1.1, .11, .13 + H, 10, (x, y)) for x, y, R, H in ((-.44, .02, .185, .30), (.0, -.01, .180, .21), (.44, .02, .175, .15))]], pivot=FLOOR, view=dict(MV, eye=1.35, fill=.82, az=-112), close=dict(at=(-.10, -.04, .30), dist=1.05, az=-106, pitch=36), notes="Three sacks at the end of the day, their rims rolled down as they were emptied: wheat, lentils and beans, each lower than the last. The corn measure has been laid down, spilled grain waits for brush and pan, four empty sacks are folded beside the platform. 1.80 x 0.92 m, 0.48 m high.")

# ---------------------------------------------------------------- 2369 oil jars tipped to pour out the last
@lean(.75)
def pouring_jars(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); r, H = .150, .56
    prof = [(0, 0), (.52, 0), (.60, .02), (.86, .22), (1., .46), (.97, .62), (.72, .80), (.42, .88), (.38, .94), (.46, 1.), (.40, 1.005), (.33, .99), (.33, .93), (.36, .87), (.30, .84), (0, .83)]
    def jar(q, m, k, sc=1.):
        rnd(q, [(x * r * sc, z * H * sc) for x, z in prof], (0, 0, 0), m, s("j", k), 44)
        for sx in (-1, 1): t = np.linspace(0, 1, 13); tube(q, np.stack([0 * t, sx * r * sc * (.42 + .52 * np.sin(np.pi * t) ** .8 * (1 - .15 * t)), H * sc * (.92 - .24 * t)], 1), np.interp(t, [0, .5, 1], [r * .085, r * .062, r * .085]) * sc, m, 9, s("e", k, sx))
    a = 1.86                                                                                    # cradle of beams with a hollow, jar lies in it mouth down
    for x, z, w in ((-.36, .56, .30), (-.07, .455, .32)):
        beam(b, (x, -w / 2, z - .040), (x, w / 2, z - .040), .046, .070, OILED, s("cb", x), **OW); [beam(b, (x, e * w / 2 * .94, z + .012), (x, e * (w / 2 * .94 + .045), z + .085), .046, .044, OILED, s("cc", x, e), up=X, **OW) for e in (-1, 1)]; [beam(b, (x, e * (w / 2 + .06), 0), (x, e * (w / 2 - .035), z - .075), .046, .046, OILED, s("cl", x, e), up=X, **OW) for e in (-1, 1)]
    [beam(b, (-.36, e * .180, .17), (-.07, e * .185, .17), .024, .046, OILED, s("cs", e), **OW) for e in (-1, 1)]
    q = PBuf(); jar(q, TERRA, 0); M = rot("y", a); o = A([-.475, 0, .635 + .058]); b.merge(q.xform(M, o)); mouth = o + M @ A([0, 0, H]); d = M @ Z
    for x, z in ((-.36, .56), (-.07, .455)): c = o + d * ((x - o[0]) / d[0]); h = float(np.interp((x - o[0]) / d[0], [0, H * .22, H * .46, H * .62, H * .80, H], [r * .6, r * .86, r, r * .97, r * .72, r * .4])); T_ = np.linspace(-1.9, 1.9, 21); tube(b, A([c + A([0, math.sin(u) * (h + .006), math.cos(u) * (h + .006)]) for u in T_]), .0058, ROPE, 7, s("rp", x))
    lip = mouth - Z * r * .40; tube(b, path(0, [lip - d * .012 + Z * .004, lip + d * .004 - Z * .012, lip + A([.010, 0, -.05]), A([lip[0] + .012, 0, .205])], 0, 14), np.linspace(.0045, .0016, 14), AMBER, 7, s("oil"))                                  # thread of oil
    q = PBuf(); lathe(q, [(.012, 0), (.014, .050), (.078, .105), (.083, .108), (.081, .111), (.075, .108), (.011, .053), (.009, 0)], (0, 0, 0), Z, 32, KCOP, s("fn")); jx = lip[0] + .012; pot(b, "bottle", (jx, 0, 0), 1.15, s("bt"), GREENGLZ, 30); hb = .224 * 1.15; b.merge(q.xform(t=A([jx, 0, hb - .040])))
    q = PBuf(); jar(q, CREAM, 1, .92); b.merge(q.xform(rot("z", .5) @ rot("x", np.pi), A([.0, .52, .115 + .545 * .92 + .017])))                            # an empty one drains upside down in a frame
    for e in (-1, 1): beam(b, (-.24, .52 + e * .155, .400), (.24, .52 + e * .155, .400), .036, .042, OILED, s("fb", e), **OW); beam(b, (e * .155, .52 - .19, .358), (e * .155, .52 + .19, .358), .036, .042, OILED, s("fa", e), **OW); [beam(b, (e * .155, .52 + f * .172, 0), (e * .155, .52 + f * .172, .337), .040, .040, OILED, s("fl", e, f), up=X, **OW) for f in (-1, 1)]
    lathe(b, [(0, 0), (.10, 0), (.135, .012), (.150, .050), (.154, .051), (.151, .055), (.140, .046), (.118, .014), (.09, .006), (0, .006)], (0, .52, 0), Z, 40, KCOP, s("dp"), closed=False); lathe(b, [(0, .0165), (.112, .0165), (.1165, .0185), (0, .0190)], (0, .52, 0), Z, 32, AMBER, s("ol"), closed=False)
    q = PBuf(); jar(q, TERRA, 2, .88); b.merge(q.xform(t=A([-.42, .56, 0]))); rnd(b, [(0, -.03), (r * .27, -.03), (r * .30, .012), (r * .26, .022), (0, .024)], (-.42, .56, H * .88), WAX, s("cp"), 22)
    [pot(b, "bottle", (x, y, 0), k, s("eb", x), m, 26) for x, y, k, m in ((.40, .14, 1.0, TERRA), (.50, .03, 1.1, SLATEB))]; towel_ = PBuf(); folded(towel_, (0, 0, 0), .20, .14, .02, 3, s("cl"), GREYL, .008); b.merge(towel_.xform(rot("z", .4), A([.34, -.20, 0])))
    return res(b, [box_hull(-.52, .02, -.26, .26, 0, .62), bar_hull(o, mouth, 2 * r, 2 * r), disc_hull(.09, 0, .36, 8, (jx, 0)), box_hull(-.24, .24, .33, .72, 0, .70), disc_hull(.14, 0, .52, 8, (-.42, .56))], pivot=FLOOR, view=dict(MV, eye=1.35, fill=.82, az=-108), close=dict(at=(.0, -.02, .46), dist=1.05, az=-100, pitch=14), notes="The oil seller empties the jars before going home: one lies tied in a cradle and lets the last thread of oil run through a funnel into a bottle, one drains upside down in its frame over a copper dish, the third is corked again. Two filled bottles, a cloth. 1.12 x 1.02 m, 0.80 m high. The thread of oil is a separate part of the mesh with its own amber material; hide it when nobody is at work.")

# ---------------------------------------------------------------- 2370 folding horse, most bundles sold
@many(.7)
def herb_horse(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); hw, H, D = .50, 1.42, .34
    for e in (-1, 1):
        for x in (-hw, hw): beam(b, (x + (.020 if e > 0 else -.020) * np.sign(x), e * D, 0), (x + (.020 if e > 0 else -.020) * np.sign(x), -e * .035, H + .04), .036, .026, OILED, s("lg", e, x), up=X, **OW)
    for x in (-hw, hw): rod(b, (x - np.sign(x) * .042, 0, H - .098), (x + np.sign(x) * .046, 0, H - .098), .0065, IRON, s("pv", x), 10)
    y_ = lambda e, z: e * D + (-e * .035 - e * D) * z / (H + .04); rails = [(-1, 1.30), (-1, .84), (1, 1.18), (1, .56), (-1, .24)]
    for k, (e, z) in enumerate(rails): bar(b, (-hw - .045, y_(e, z), z), (hw + .045, y_(e, z), z), .0105, s("rl", k), OILED, 10, .0, .03)
    left = {0: ((-.34, "purple"), (.16, "green"), (.27, "green")), 1: ((-.05, "broad"),), 2: ((.33, "dry"),)}
    for k, hs in left.items():
        e, z = rails[k]; y = y_(e, z); used = [x for x, _ in hs]
        for x, kd in hs: loop(b, (x, y, z - .005), .0165, .0020, X, ROPE, s("lp", k, x), 18, 6); bundle(b, (x, y, z - .020), s("b", k, x), .31, kd, 13, 5)
        for x in np.arange(-.40, .41, .113):
            if min(abs(x - u) for u in used) > .075: tube(b, path(0, [(x - .004, y, z + .0125), (x + .009, y + .0125, z), (x + .006, y + .002, z - .020), (x - .004, y - .003, z - .045), (x + .003, y - .010, z - .066 - .012 * g.random())], 0, 11), .0019, ROPE, 5, s("em", k, x))       # empty strings
    c = np.linspace(0, 2 * np.pi, 81)[:-1]; q = PBuf(); weave_form(q, np.stack([.21 * np.cos(c), .15 * np.sin(c)], 1), lambda t: .84 + .16 * t, .115, s("bk"), 22, .0065); m = 46; t = g.uniform(0, 6.28, m); r_ = np.sqrt(g.random(m)); leaves(q, np.stack([.13 * r_ * np.cos(t), .085 * r_ * np.sin(t), .055 + .065 * (1 - r_ ** 2) * g.random(m)], 1), nrm_rows(np.stack([np.cos(t) + g.normal(size=m), np.sin(t) + g.normal(size=m), .3 * g.random(m)], 1)), Z + .4 * g.normal(size=(m, 3)), .060, .022, CELL["shrub"], LEAF4, droop=.3); b.merge(q.xform(rot("z", .3), A([.10, -D - .32, 0])))
    G = A([[(x + .010 * math.sin(7 * y + 1), y + .012 * math.sin(6 * x), .0035 + .004 * abs(math.sin(5 * x + 3 * y))) for y in np.linspace(-.24, .24, 15)] for x in np.linspace(-.42, .42, 25)]); slab_grid(b, G, .003, FLAX, s("sh"), grime=.4)                                              # sheet that catches what falls
    n = 34; p = np.stack([g.uniform(-.38, .38, n), g.uniform(-.22, .22, n), np.full(n, .012)], 1); a = g.uniform(0, 6.28, n); leaves(b, p, np.stack([np.cos(a), np.sin(a), .05 + 0 * a], 1), Z + .15 * g.normal(size=(n, 3)), .046, .017, CELL["shrub"], LEAF4, droop=.2)
    for i in range(16): a = g.uniform(0, 6.28); p0 = A([g.uniform(-.30, .30), g.uniform(-.17, .17), .0115]); d = A([math.cos(a), math.sin(a), 0]); tube(b, [p0, p0 + d * .05 + Z * .002, p0 + d * .10], .0014, OILED, 5, s("sk", i))
    q = PBuf(); t_shears(q, s("sr"), .21); b.merge(q.xform(rot("z", 1.0), A([-.26, -D - .20, .003])))
    return res(b, [[(x, y, z) for x in (-hw - .05, hw + .05) for y, z in ((-D - .02, 0), (D + .02, 0), (-.05, H + .04), (.05, H + .04))], disc_hull(.20, 0, .13, 10, (.10, -D - .32))], pivot=FLOOR, view=dict(MV, eye=1.45, fill=.84, az=-116), close=dict(at=(.05, -.18, 1.12), dist=1.05, az=-108, pitch=6), notes="Folding wooden horse for herbs at closing time: five bundles are left, empty strings hang where the others were. A sheet below has caught leaves and stalks, the trimmings lie in an oval basket, shears beside it. 1.09 m wide, 0.73 m deep between the feet, 1.46 m high.")
