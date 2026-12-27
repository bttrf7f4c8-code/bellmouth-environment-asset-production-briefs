"""ORRA-1891 to 1900: containers that stand open so that their goods can be seen and reached, second half."""
from cg_base import *

# ---------------------------------------------------------------- 1891 canvas sack held open on a tripod
@lean(.75)
def tripod_sack(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zr, R = .84, .235; top = A([0, 0, 1.02]); FT = [A([.46 * math.cos(a), .46 * math.sin(a), 0]) for a in (-2.45, -.69, 1.571)]
    for i, p in enumerate(FT): q0 = p + Z * .012; q1 = p * .52 + Z * 1.0; bar(b, tuple(q0), tuple(q1), .0165, s("lg", i), OILED, 10, .003, .04); rnd(b, [(0, 0), (.019, 0), (.019, .035), (0, .035)], (p[0], p[1], 0), IRON, s("sh", i), 16)
    ir = PBuf(); loop(ir, (0, 0, zr), R, .0075, Z, IRON, s("rg"), 48, 9); b.merge(ir)
    for i, p in enumerate(FT): k = (1.0 - zr) / .988; q = p * (.52 + .48 * k) + Z * zr; e = unit(A([p[0], p[1], 0])); rod(b, tuple(e * (R - .004) + Z * zr), tuple(q), .0075, IRON, s("ar", i), 12); lash(b, tuple(q - Z * .03), tuple(q + Z * .03), .018, .018, .0030, s("la", i), ROPE, unit(np.cross(Z, e)))
    rows = [(.03, .003), (.55, 0.), (.80, .012), (.95, .08), (1.02, .24), (.99, .48), (.94, .74), (.93, .93), (.955, 1.)]; G = bagform(b, R, R, zr - .060, s("bg"), CANVAS, 1., .0036, 2.0, rows, 64, 0., .006); H = zr - .060
    b2 = PBuf(); C_ = lambda r, z: A([[(r * math.cos(t), r * math.sin(t), z + .006 * math.sin(6 * t) * (z < zr - .05))] for t in np.linspace(0, 2 * np.pi, 65)])[:, 0]; Gm = np.stack([C_(R * .955, H - .02), C_(R - .012, zr - .02), C_(R - .006, zr + .0095), C_(R, zr + .013), C_(R + .008, zr + .0095), C_(R + .013, zr - .03), C_(R + .016, zr - .080), C_(R + .013, zr - .135)], 1); slab_grid(b2, Gm, .0034, CANVAS, s("mo"), grime=.4); b.merge(b2)
    [lathe(b, [(.0075, 0), (.0115, 0), (.0115, .0022), (.0075, .0022)], tuple(A([(R + .0145) * math.cos(t), (R + .0145) * math.sin(t), zr - .105])), (math.cos(t), math.sin(t), 0), 16, BRASS, s("ey", t)) for t in np.arange(8) * np.pi / 4 + .2]
    zt = zr - .115; rng = np.random.default_rng(seed)
    for i, (x, y, tilt, m) in enumerate(((-.085, -.05, .5, ROPE), (.080, -.075, -.45, ROPETAR), (.02, .095, .3, ROPE))): coil_flat(b, (x, y, zt + .012 * (i % 2)), .082, .0080, 4, s("co", i), m, rot("y", tilt) @ rot("x", .35 * (1 - i)), 2)
    A_ = np.linspace(0, 2 * np.pi, 41); rr = np.linspace(.004, R * .925, 8); F = A([[(r * math.cos(t), r * math.sin(t), zt - .055 + .012 * math.sin(5 * t + 20 * r)) for r in rr] for t in A_]); slab_grid(b, F[:, ::-1], .004, JUTE, s("in"), grime=.5)                # sacking that lies under the coils
    bundle_label(b, (.0, -(R + .018), zr - .085), s("tg"), .062)
    return res(b, [disc_hull(R + .02, 0, zr + .015, 14), [tuple(p * k + Z * z) for p in FT for k, z in ((1.02, 0), (.52, 1.0))]], pivot=FLOOR, view=dict(CV, eye=1.40, fill=.84, az=-104), close=dict(at=(0, -.04, .84), dist=.95, az=-100, pitch=30), notes="Canvas sack hung in an iron ring between three legs, its mouth turned down over the ring, so that it can be filled and emptied with one hand. Three coils of line lie on top. Opening 0.45 m wide at 0.85 m height.")

# ---------------------------------------------------------------- 1892 rack with parcels ready for collection
@lean(.75)
def parcel_rack(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D = .94, .36; g = np.random.default_rng(seed); zf = .11
    for x in (-W / 2, W / 2): beam(b, (x, -D / 2, .030), (x, D / 2, .030), .044, .060, OILED, s("ft", x), up=Z, **OW); [beam(b, (x, y, .060), (x, y, .52), .034, .034, OILED, s("ps", x, y), up=Y, **OW) for y in (-D / 2 + .03, D / 2 - .03)]; beam(b, (x, -D / 2 - .010, .535), (x, D / 2 + .010, .535), .046, .032, OILED, s("tr", x), up=Z, **OW)
    [beam(b, (-W / 2 + .017, y, zf - .011), (W / 2 - .017, y, zf - .011), .048, .022, OILED, s("sl", y), up=Z, **OW) for y in (-.125, -.042, .042, .125)]; [rod(b, (-W / 2, y, .50), (W / 2, y, .50), .010, OILED, s("tb", y), 12) for y in (-D / 2 + .03, D / 2 - .03)]
    n = 8; px = (W - .034) / n
    for i in range(1, n): x = -W / 2 + .017 + px * i; [rod(b, (x, y, zf - .004), (x, y, .50), .0065, BRASS, s("d", i, y), 10) for y in (-D / 2 + .03, D / 2 - .03)]
    P_ = ((.32, .40, .055, WRAPP, 0), (.29, .30, .080, BUFF, 1), None, (.34, .36, .045, WRAPP, 0), (.31, .43, .070, WRAPP, 1), (.33, .33, .060, SAGEP, 0), (.28, .46, .050, WRAPP, 0), (.34, .29, .085, BUFF, 1))
    for i, p in enumerate(P_):
        if p is None: continue
        w, h, t, m, seal = p; q = PBuf(); parcel(q, w, h, t, s("p", i), m, (.03 * g.normal(), .05 * h), bool(seal), True, ROPE)
        x = -W / 2 + .017 + px * (i + .5); lean_ = (px - .013 - t) / .39 * .9; M = rot("y", lean_) @ np.stack([-Y, Z, -X], 1); b.merge(q.xform(M, A([x + t / 2 - lean_ * h * .45, .0, zf + h / 2 + .006])))
        tag(b, (x - .012, -w / 2 - .004, zf + h * .62), s("tg", i), .052, .030, (0, 0, -1), (0, -1, 0), (PAPER, BUFF)[i % 2])
    return res(b, [box_hull(-W / 2 - .025, W / 2 + .025, -D / 2 - .012, D / 2 + .012, 0, .56)], pivot=FLOOR, view=small_(.32, 52, .84, .42, az=-128), close=dict(at=(-.10, -.12, .34), dist=.90, az=-118, pitch=24), notes="Rack with eight slots for flat parcels ready for collection; seven are filled, one is free. The parcels stand on edge, each with its own size, paper, cord and a blank label at the front. Brass rods part the slots.")

# ---------------------------------------------------------------- 1893 blanket rolls in a cradle, one spread for show
@lean(.75)
def blanket_cradle(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D = 1.10, .48; zt = .92
    for x in (-W / 2, W / 2):
        [beam(b, (x, y, 0), (x, y * .86, zt), .050, .044, OILED, s("ps", x, y), up=Y, **OW) for y in (-D / 2, D / 2)]; beam(b, (x, -D / 2 * .985, .085), (x, D / 2 * .985, .085), .034, .060, OILED, s("r0", x), up=Z, **OW)
        poly = [(-.205, .34), (.205, .34), (.205, .50)] + [(.205 * .92 * math.cos(t), .50 - .115 * math.sin(t)) for t in np.linspace(.0, np.pi, 17)] + [(-.205, .50)]; slab(b, ccw(poly), (A([x + .013, 0, 0]), YZX), .026, OILED, s("cr", x), .003)
    beam(b, (-W / 2, D / 2 * .985, .085), (W / 2, D / 2 * .985, .085), .034, .060, OILED, s("r1"), up=Z, **OW); [bar(b, (-W / 2, y, z), (W / 2, y, z), .0135, s("rl", y), OILED, 12, .001, 0.) for y, z in ((-.12, .432), (0, .392), (.12, .432))]; bar(b, (-W / 2 - .05, 0, zt - .022), (W / 2 + .05, 0, zt - .022), .019, s("tp"), OILED, 14, .001, 0.); [beam(b, (x, -D / 2 * .87, zt - .020), (x, D / 2 * .87, zt - .020), .052, .040, OILED, s("tc", x), up=Z, **OW) for x in (-W / 2, W / 2)]
    for i, (x, y, z, r, m) in enumerate(((-.27, -.075, .518, .080, KSLATE), (-.27, .082, .515, .076, KCLAY), (.27, -.078, .515, .078, KSAGE), (.27, .080, .517, .080, "M_BM_WoolKnit"), (-.26, .004, .650, .080, KSAGE), (.27, .002, .648, .077, KSLATE))):
        q = PBuf(); cloth_roll(q, (0, 0, 0), .46, s("ro", i), m, 4, .0155, .016, X); lo = float(np.vstack(q.V)[:, 2].min()); hi = float(np.vstack(q.V)[:, 2].max()); b.merge(q.xform(t=(x, y, z - (hi + lo) / 2))); [loop(b, (x + e * .13, y, z), r + .008, .0042, X, ROPE, s("cd", i, e), 26, 6) for e in (-1, 1)]
    over(b, -.40, .40, 0, zt - .002, .30, .26, KCLAY, s("ov"), .022, .0065, .006, 3, .008, 30)
    bundle_label(b, (-.50, -.236, .54), s("tg"), .062)
    return res(b, [box_hull(-W / 2 - .03, W / 2 + .03, -D / 2 - .03, D / 2 + .03, 0, .74), box_hull(-W / 2 - .05, W / 2 + .05, -.23, .23, .74, zt + .03)], pivot=FLOOR, view=dict(CV, eye=1.35, fill=.84, az=-112), close=dict(at=(.02, -.12, .64), dist=1.10, az=-104, pitch=14), notes="Cradle for rolled blankets: six rolls lie in two hollows on wooden rails, two cords each, and one blanket hangs unrolled over the top rail so that its size and pattern can be judged. 1.20 m wide over the top rail.")

# ---------------------------------------------------------------- 1894 tool caddy that folds out into four trays
@lean(.8)
def foldout_caddy(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H, t = .52, .24, .17, .012; K = OK
    def tray(q, w, d, h, sd):
        planks(q, -w / 2, w / 2, -d / 2, d / 2, .009, .009, 2, s(sd, "f"), OILED, K, None, .06, .001); [beam(q, (-w / 2, e * (d / 2 - t / 2), .009 + h / 2), (w / 2, e * (d / 2 - t / 2), .009 + h / 2), h, t, OILED, s(sd, "s", e), up=Y, **K) for e in (-1, 1)]; [beam(q, (e * (w / 2 - t / 2), -d / 2 + t, .009 + h / 2), (e * (w / 2 - t / 2), d / 2 - t, .009 + h / 2), h, t, OILED, s(sd, "e", e), up=X, **K) for e in (-1, 1)]; [corner_iron(q, (ex * w / 2, ey * d / 2, 0), ex, ey, -1, .030, s(sd, "c", ex, ey), BRASS, .0014) for ex in (-1, 1) for ey in (-1, 1)]
    q = PBuf(); tray(q, W, D, H, "m"); b.merge(q); z1, z2 = .235, .350; y1, y2 = .185, .305                                                        # two trays on each side, carried by iron links
    for e in (-1, 1):
        for j, (y, z, d) in enumerate(((y1, z1, .165), (y2, z2, .165))): q = PBuf(); tray(q, W, d, .062, ("t", e, j)); b.merge(q.xform(t=(0, e * y, z)))
        for x in (-W / 2 - .004, W / 2 + .004): [(beam(b, (x, a0, h0), (x, a1, h1), .016, .0035, IRON, s("lk", e, x, i), up=X, **IP), [dome_boss(b, (x + math.copysign(.0018, x), yy, zz), (math.copysign(1, x), 0, 0), .0055, s("pv", e, x, i, zz), BRASS) for yy, zz in ((a0, h0), (a1, h1))]) for i, (a0, h0, a1, h1) in enumerate(((e * .035, H - .015, e * (y1 - .040), z1 + .030), (e * .095, H - .040, e * (y1 + .045), z1 + .024), (e * (y1 - .020), z1 + .036, e * (y2 - .045), z2 + .030), (e * (y1 + .055), z1 + .040, e * (y2 + .040), z2 + .024)))]
    for x in (-W / 2 + .03, W / 2 - .03): beam(b, (x, 0, H * .3), (x, 0, .455), .042, .016, OILED, s("hp", x), up=X, **K)
    bar(b, (-W / 2 + .03, 0, .435), (W / 2 - .03, 0, .435), .0145, s("hb"), OILED, 14, .001, 0.); T_ = [(t_saw, (-.22, .01, .034), 0.), (t_plane, (-.21, -.062, .010), 0.), (t_mallet, (-.19, .062, .012), 0.)]
    for i, (fn, p, a) in enumerate(T_): q = PBuf(); fn(q, s("tl", i)); b.merge(grounded(q).xform(rot("z", a), A([p[0], p[1], .0095])))
    small_t = lambda fn, x, y, z, a, sc=1.: b.merge(grounded((lambda q: (fn(q, s("st", x, y)), q)[1])(PBuf())).xform(rot("z", a) * sc, A([x, y, z + .0095])))
    small_t(t_chisel, -.23, -y1 - .030, z1, .0); small_t(t_chisel, -.225, -y1 + .015, z1, .04, .9); small_t(t_file, .03, -y1 - .015, z1, .02, .72); small_t(t_pliers, -.22, y1, z1, .05); small_t(t_brush, .02, y1 - .01, z1, -.03); small_t(t_pliers, .04, y2 + .01, z2, -.1, .85)
    g = np.random.default_rng(seed); [beam(b, (x, -y2 - .0705, z2 + .030), (x, -y2 + .0705, z2 + .030), .042, .006, OILED, s("dv", x), up=X, **K) for x in (-.13, .0, .13)]
    for i in range(46): c = i % 4; x0 = (-.24, -.115, .015, .145)[c]; p = A([x0 + .095 * g.random(), -y2 + g.uniform(-.055, .055), z2 + .0125 + .004 * g.random()]); a = g.uniform(0, 6.28); (rod(b, tuple(p), tuple(p + A([.032 * math.cos(a) * .6, .032 * math.sin(a), .002])), .0016, STEELW, s("nl", i), 6) if c % 2 == 0 else bolt(b, p - Z * .003, unit([.4 * math.cos(a), .4 * math.sin(a), 1]), .007, s("bt", i)))
    [spool(b, (-.17 + .085 * i, y2 - .02, z2 + .0095), (2, 4, 0)[i], .62, s("sp", i)) for i in range(3)]; folded(b, (.10, .0, .0095), .16, .15, .05, 4, s("rg"), GREYL, .005)
    return res(b, [box_hull(-W / 2 - .01, W / 2 + .01, -D / 2, D / 2, 0, .46), box_hull(-W / 2 - .01, W / 2 + .01, -.39, .39, .235, .425)], pivot=FLOOR, view=small_(.24, 56, .84, .80, az=-118), close=dict(at=(0, -.06, .32), dist=.80, az=-108, pitch=48), notes="Tool caddy that opens to both sides: four trays swing out on flat iron links and leave the main box free. Chisels, files, pliers, brush, nails, bolts and thread in the trays; saw, plane, mallet and a rag below. 0.73 x 0.78 m open. The links are part of the mesh and do not move.")

# ---------------------------------------------------------------- 1895 leather satchel with its flap thrown back
@lean(.75)
def open_satchel(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H = .36, .13, .27; tl = .0045
    def shell_(w, d, h, sd, mat, cut=.0, t_=tl):                                                                                                  # stiff leather box, front wall lower
        q = PBuf(); bagform(q, w / 2, d / 2, h, s(sd), mat, 1.02, t_, 6.0, [(.03, .003), (.85, 0.), (.97, .02), (1., .10), (1.01, .5), (1., .85), (1.02, 1.)], 60, 0., .0035); q.deform(lambda P: np.stack([P[:, 0], P[:, 1], P[:, 2] * (1 - cut * np.clip(-P[:, 1] / (d / 2), 0, 1) * np.clip(P[:, 2] / h, 0, 1))], 1)) if cut else None; return q
    back = rot("x", -.09); b0 = PBuf(); b0.merge(shell_(W, D, H, "m", LEATHER, .10)); pk = shell_(W * .82, .055, H * .60, "p", LEATHER, .06); b0.merge(pk.xform(t=(0, -D / 2 - .030, .012)))
    [stitch(b0, [(x, -D / 2 - .0595, z) for z in np.linspace(.035, H * .52, 9)], -Y, s("st", x), .012, .007, .0007) for x in (-.135, .135)]
    F = [(0, D / 2 - .002, H - .030), (0, D / 2 + .003, H + .004), (0, D / 2 + .016, H + .020), (0, D / 2 + .040, H - .004), (0, D / 2 + .052, H - .080), (0, D / 2 + .060, H - .180), (0, D / 2 + .066, .035)]; pf = path(0, F, 0, 30); xs = np.linspace(-1, 1, 15); w_ = W / 2 * np.interp(np.linspace(0, 1, 30), [0, .75, .93, 1], [.99, 1.0, .93, .74]); G = A([[(x * w, p[1] + .003 * x * x, p[2]) for p, w in zip(pf, w_)] for x in xs]); slab_grid(b0, G[::-1], tl, BROWNL, s("fl"), grime=.35)      # flap hangs down behind, lining outwards
    [strip(b0, [(x, -D / 2 - .061, .030), (x, -D / 2 - .063, .12), (x, -D / 2 - .066, .165), (x, -D / 2 - .090, .150), (x, -D / 2 - .100, .085)], .022, .0026, BROWNL, s("sp", x), X, 20) for x in (-.09, .09)]; [buckle(b0, (x, -D / 2 - .0660, .110), Z, -Y, .026, s("bk", x), BRASS) for x in (-.09, .09)]
    book(b0, (-.115, -.028, .012), np.eye(3), .235, .10, .030, 2, s("b1")); book(b0, (-.075, -.030, .012), np.eye(3), .250, .105, .024, 5, s("b2")); folded(b0, (.06, .015, .012), .16, .085, .20, 9, s("sc"), KSLATE, .004)
    for i, (x, m) in enumerate(((-.10, PAPER), (-.055, BUFF), (.0, PAPER))): q = PBuf(); lathe(q, [(.0125, 0), (.0135, 0), (.0135, .20 + .02 * i), (.0125, .20 + .02 * i)], (0, 0, 0), Z, 18, m, s("pr", i)); b0.merge(q.xform(rot("x", .06) @ rot("y", .05 * (i - 1)), A([x, -D / 2 - .030, .022])))
    [rod(b0, (x, -D / 2 - .030, .03), (x + .008, -D / 2 - .034, .205 + .01 * i), .0036, (Y_RED, Y_BLUE, OILED)[i], s("pn", i), 8) for i, x in enumerate((.065, .083, .104))]; b.merge(b0.xform(back))
    P = path(0, [(W / 2 - .005, .02, H - .05), (W / 2 + .030, .030, H - .010), (W / 2 + .075, .020, .18), (W / 2 + .085, -.03, .035), (W / 2 + .050, -.13, .006), (.10, -.215, .005), (-.09, -.235, .005), (-W / 2 - .04, -.15, .006), (-W / 2 - .075, -.03, .04), (-W / 2 - .060, .025, .18), (-W / 2 - .020, .030, H - .012), (-W / 2 + .005, .02, H - .05)], 0, 90); T_ = nrm_rows(np.gradient(P, axis=0)); S_ = nrm_rows(np.cross(T_, np.where(np.abs(T_[:, 2:]) > .6, Y, Z))); sweep(b, P, S_, nrm_rows(np.cross(T_, S_)), .032, .0034, BROWNL, s("sh"), 8, 5.)
    return res(b, [box_hull(-W / 2 - .01, W / 2 + .01, -.135, .15, 0, H + .025)], pivot=FLOOR, view=small_(.15, 62, .84, .36, az=-108), close=dict(at=(0, -.04, .20), dist=.62, az=-102, pitch=28), notes="Leather satchel standing open: the flap is thrown back, two books and a scarf inside, rolled papers and three pencils in the front pocket, the strap laid out before it. 0.36 x 0.19 x 0.27 m. All papers and book covers are blank.")

# ---------------------------------------------------------------- 1896 upright instrument case with two doors
@lean(.8)
def instrument_case(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H, t = .50, .26, .62, .012; z0 = .022; K = {**OK, "grime": .30}
    [beam(b, (e * (W / 2 - t / 2), 0, z0), (e * (W / 2 - t / 2), 0, z0 + H), D, t, WAXED, s("sd", e), up=X, **K) for e in (-1, 1)]; [beam(b, (-W / 2 + t, 0, z), (W / 2 - t, 0, z), D, t, WAXED, s("tb", z), up=Z, **K) for z in (z0 + t / 2, z0 + H - t / 2)]; beam(b, (0, D / 2 - .004, z0 + t), (0, D / 2 - .004, z0 + H - t), W - 2 * t, .008, WAXED, s("bk"), up=Y, **K)
    [corner_iron(b, (ex * W / 2, ey * D / 2, z0 if ez < 0 else z0 + H), ex, ey, ez, .045, s("ci", ex, ey, ez), BRASS, .0018) for ex in (-1, 1) for ey in (-1, 1) for ez in (-1, 1)]; [lathe(b, [(0, 0), (.014, 0), (.017, .006), (.017, z0 - .001), (0, z0 - .001)], (x, y, 0), Z, 18, BRASS, s("ft", x, y), closed=False) for x in (-.20, .20) for y in (-.09, .09)]
    tube(b, path(0, [(-.075, 0, z0 + H - .002), (-.070, 0, z0 + H + .030), (0, 0, z0 + H + .042), (.070, 0, z0 + H + .030), (.075, 0, z0 + H - .002)], 0, 22), .0088, BROWNL, 10, s("hd")); [lathe(b, [(0, 0), (.017, 0), (.017, .005), (.010, .008), (0, .008)], (x, 0, z0 + H), Z, 18, BRASS, s("hp", x), closed=False) for x in (-.075, .075)]
    beam(b, (0, D / 2 - .011, z0 + t + .001), (0, D / 2 - .011, z0 + H - t - .001), W - 2 * t - .002, .004, KSAGE, s("li"), up=Y); yb = D / 2 - .013                 # green felt behind the instruments
    zs = z0 + .245; beam(b, (-W / 2 + t, .008, zs), (W / 2 - t, .008, zs), D - .040, .010, OILED, s("sh"), up=Z, **K); beam(b, (-W / 2 + t, -D / 2 + .034, zs + .012), (W / 2 - t, -D / 2 + .034, zs + .012), .006, .024, OILED, s("sl"), up=Z, **K)
    dial(b, (-.125, yb, z0 + .465), -Y, .068, s("d1"), 1.4); dial(b, (.045, yb, z0 + .485), -Y, .050, s("d2"), 8.2)
    x = .175; beam(b, (x, yb - .004, z0 + .285), (x, yb - .004, z0 + .585), .042, .008, OILED, s("tm"), up=Y, **K); rod(b, (x, yb - .012, z0 + .305), (x, yb - .012, z0 + .565), .0028, GLASS, s("tg"), 10); rod(b, (x, yb - .0121, z0 + .305), (x, yb - .0121, z0 + .43), .0012, REDP, s("tr"), 6); rnd(b, [(0, -.007), (.004, -.006), (.006, 0), (.004, .006), (0, .007)], (x, yb - .012, z0 + .302), BRASS, s("tk"), 14); [beam(b, (x + .010, yb - .0084, z0 + .32 + .02 * i), (x + (.018 if i % 5 else .021), yb - .0084, z0 + .32 + .02 * i), .0008, .0008, BLACKP, s("tl", i), up=Z) for i in range(12)]
    q = PBuf(); lathe(q, [(0, 0), (.026, 0), (.028, .004), (.028, .055), (.024, .060), (.024, .125), (.021, .129), (.021, .185), (.0235, .186), (.0235, .196), (.018, .197), (0, .194)], (0, 0, 0), X, 26, BRASS, s("te"), closed=False); band(q, .0245, .062, .122, .0016, s("tb"), (0, 0, 0), X, mat=BROWNL); b.merge(q.xform(t=(-.20, .035, zs + .033)))                                  # telescope on the shelf
    rnd(b, [(0, 0), (.045, 0), (.048, .006), (.048, .024), (.045, .028), (.040, .028), (.039, .021), (0, .021)], (.095, .015, zs + .005), BRASS, s("co"), 34); beam(b, (.067, .015, zs + .029), (.123, .015, zs + .029), .006, .0015, REDP, s("cn"), up=Z)
    zb = z0 + t
    for i in range(3):
        beam(b, (-W / 2 + t + .001, -D / 2 + .040, zb + .037 + .074 * i), (W / 2 - t - .001, -D / 2 + .040, zb + .037 + .074 * i), .070, .012, OILED, s("df", i), up=Y, **K); [knob_(b, (x, -D / 2 + .034, zb + .037 + .074 * i), -Y, s("kn", i, x), BRASS, .55) for x in (-.11, .11)]; beam(b, (-W / 2 + t, .012, zb + .0735 + .074 * i), (W / 2 - t, .012, zb + .0735 + .074 * i), D - .07, .003, OILED, s("dv", i), up=Z, **K)
    for e in (-1, 1):                                                                                                                             # doors, hinged at the outer edges
        q = PBuf(); w = W / 2 - .001; u = -e; beam(q, (u * w / 2, -.007, 0), (u * w / 2, -.007, H - .002), w, .012, WAXED, s("do", e), up=Y, **K); beam(q, (u * w / 2, .0005, .012), (u * w / 2, .0005, H - .014), w - .03, .003, KSAGE, s("dl", e), up=Y)
        if e < 0: [(rod(q, (x, .010, .10), (x, .010, .10 + L), .0052, BRASS, s("dt", x), 12), rod(q, (x, .010, .10 + L), (x, .010, .13 + L), .0022, STEELW, s("du", x), 8)) for x, L in ((.055, .20), (.085, .24), (.115, .17), (.145, .22))]; [strip(q, [(.030, .001, z), (.045, .014, z), (.10, .018, z), (.155, .014, z), (.172, .001, z)], .016, .0022, LEATHER, s("ds", z), Z, 24, (.10, -.2, z)) for z in (.15, .235)]; q2 = PBuf(); beam(q2, (0, 0, 0), (.16, 0, 0), .020, .003, BRASS, s("ru"), up=Y); q.merge(q2.xform(t=(.035, .006, .47)))
        else: beam(q, (-.125, .004, .33), (-.125, .004, .50), .13, .0012, PAPER, s("pn"), up=Y); book(q, (-.06, .024, .085), rot("z", np.pi / 2), .19, .13, .030, 3, s("lb")); strip(q, [(-.030, .001, .19), (-.040, .044, .19), (-.125, .047, .19), (-.205, .044, .19), (-.215, .001, .19)], .020, .0024, LEATHER, s("d3"), Z, 28, (-.125, -.2, .19))
        a = 1.95 * e
        b.merge(q.xform(rot("z", a), A([e * W / 2, -D / 2 - .001, z0 + .001]))); [rod(b, (e * W / 2, -D / 2 - .004, z), (e * W / 2, -D / 2 - .004, z + .05), .0048, BRASS, s("hg", e, z), 12) for z in (z0 + .07, z0 + H - .12)]
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, z0 + H)] + [[(x, y, z) for x, y in ((e * W / 2, -D / 2), (e * (W / 2 + .025), -D / 2 + .01), (e * (W / 2 + .10), -D / 2 - .245), (e * (W / 2 + .060), -D / 2 - .255)) for z in (z0, z0 + H)] for e in (-1, 1)], pivot=FLOOR, view=small_(.36, 50, .84, .26, az=-100), close=dict(at=(0, 0, .42), dist=.85, az=-96, pitch=10), notes="Weatherproof case standing upright with both doors open, a small measuring station: air-pressure gauge, second dial, thermometer, telescope and compass, three shallow drawers, dividers and a log book strapped into the doors. Waxed cloth outside, green felt inside, brass corners. 0.50 x 0.26 x 0.65 m closed.")

# ---------------------------------------------------------------- 1897 stepped stand with five specimen jars
@lean(.75)
def specimen_step(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W = .62
    beam(b, (-W / 2, -.075, .0225), (W / 2, -.075, .0225), .150, .045, VARN, s("s0"), up=Z, **VW); beam(b, (-W / 2, .070, .0525), (W / 2, .070, .0525), .140, .105, VARN, s("s1"), up=Z, **VW); beam(b, (-W / 2, .155, .080), (W / 2, .155, .080), .030, .160, VARN, s("s2"), up=Z, **VW)
    J = ((-.205, -.075, .045, .062, .150, "shell"), (0, -.078, .045, .070, .135, "sand"), (.205, -.075, .045, .060, .155, "feather"), (-.11, .070, .105, .062, .200, "crystal"), (.11, .070, .105, .064, .190, "cones"))
    for i, (x, y, z, r, H, kd) in enumerate(J):
        lathe(b, [(0, 0), (r * .96, 0), (r, .005), (r, H - .012), (r * .985, H - .004), (r * .955, H), (r * .945, H - .012), (r * .945, .007), (0, .007)], (x, y, z), Z, 34, GLASS, s("g", i), closed=False)
        rnd(b, [(0, 0), (r * .94, 0), (r * .94, .001), (r * 1.03, .001), (r * 1.03, .008), (r * .98, .013), (r * .30, .016), (r * .24, .024), (r * .30, .034), (r * .20, .042), (0, .043)], (x, y, z + H), VARN if i % 2 else BRASS, s("l", i), 34); zf = z + .0075
        if kd == "shell": [sea_shell(b, (x + dx, y + dy, zf + h0), R_, s("sh", i, dx), rot("x", ax) @ rot("z", az), CREAM) for dx, dy, h0, R_, ax, az in ((-.014, .006, .018, .0185, 1.35, .4), (.022, -.012, .011, .0120, 1.5, 2.0), (.006, .010, .048, .0140, 1.2, 3.6))]
        elif kd == "sand":
            hs = [0, .022, .040, .064, .078, .100]; [rnd(b, [(0, h0), (r * .938, h0), (r * .938, h1), (0, h1 + .002)], (x, y, zf), m, s("la", k), 34) for k, (h0, h1, m) in enumerate(zip(hs[:-1], hs[1:], (GRIT, SOIL, TERRA, GRIT, CREAMW)))]
        elif kd == "feather": [feather(b, (x + .010 * math.cos(a), y + .010 * math.sin(a), zf + .002), unit([.28 * math.cos(a), .28 * math.sin(a), 1]), .118 - .012 * k, .020, s("f", k), unit([-math.sin(a), math.cos(a), .1])) for k, a in enumerate((.5, 2.4, 4.2))]
        elif kd == "crystal": [rock(b, (x + dx, y + dy, zf + rr * .7), rr, c_, s("cr", k), 2, .8, .6) for k, (dx, dy, rr, c_) in enumerate(((-.018, .010, .024, 3), (.022, .012, .020, 6), (.004, -.022, .021, 10), (.004, .006, .019, 1)))]; rock(b, (x + .002, y, zf + .058), .024, 13, s("cq"), 2, .9, .7)
        else:
            for k in range(7): a = 2.4 * k; rr = .034 * math.sqrt((k % 4 + .4) / 4); c = A([x + rr * math.cos(a), y + rr * math.sin(a), zf + .018 + .032 * (k // 4)]); ax = unit([math.cos(a + 1), math.sin(a + 1), .5]); q = PBuf(); lathe(q, [(0, -.018), (.010, -.016), (.0145, -.004), (.012, .010), (.005, .020), (0, .022)], (0, 0, 0), Z, 16, BARK_PINE, s("cn", k), closed=False); q.deform(lambda P: np.stack([P[:, 0] * (1 + .16 * np.sin(8 * np.arctan2(P[:, 1], P[:, 0]) + 260 * P[:, 2])), P[:, 1] * (1 + .16 * np.sin(8 * np.arctan2(P[:, 1], P[:, 0]) + 260 * P[:, 2])), P[:, 2]], 1)); b.merge(q.xform(basis(ax), c))
        yl = (-.1492, .0002)[i > 2]; beam(b, (x - .035, yl - .0006, (.0225, .075)[i > 2]), (x + .035, yl - .0006, (.0225, .075)[i > 2]), .022, .0012, PAPER, s("lb", i), up=Y) if i < 3 else tag(b, (x, y - r - .004, z + H + .004), s("tg", i), .045, .028)
    return res(b, [box_hull(-W / 2, W / 2, -.15, .17, 0, .16), box_hull(-.27, .27, -.145, 0, .045, .245), box_hull(-.18, .18, 0, .135, .105, .350)], pivot=TB, view=small_(.17, 62, .82, .30, az=-104), close=dict(at=(0, -.02, .16), dist=.62, az=-100, pitch=12), notes="Stepped stand with five glass jars for a school window: spiral shells, sand in five layers, feathers, minerals and cones. Turned lids of varnished wood and brass, blank labels. 0.62 m wide. For a table or a shelf.")

# ---------------------------------------------------------------- 1898 sloping mineral case with a raised glass lid
@lean(.75)
def mineral_case(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, h0, h1, t = .80, .50, .075, .165, .014; sl = math.atan2(h1 - h0, D); L = math.hypot(D, h1 - h0)
    [slab(b, ccw([(-D / 2, 0), (D / 2, 0), (D / 2, h1), (-D / 2, h0)]), (A([x + t / 2, 0, 0]), YZX), t, VARN, s("sd", x), .002) for x in (-W / 2 + t / 2, W / 2 - t / 2)]; beam(b, (-W / 2 + t, -D / 2 + t / 2, h0 / 2 - .001), (W / 2 - t, -D / 2 + t / 2, h0 / 2 - .001), h0 - .004, t, VARN, s("fr"), up=Y, **VW); beam(b, (-W / 2 + t, D / 2 - t / 2, h1 / 2 - .001), (W / 2 - t, D / 2 - t / 2, h1 / 2 - .001), h1 - .005, t, VARN, s("bk"), up=Y, **VW); beam(b, (-W / 2 + t, 0, .006), (W / 2 - t, 0, .006), D - 2 * t, .010, OILED, s("bo"), up=Z, **OK)
    q = PBuf(); nx, ny = 7, 4; w, l = W - 2 * t, L - 2.2 * t; beam(q, (0, .0, -.050), (0, l, -.050), w, .006, FLAX, s("fl"), up=Z); [beam(q, (-w / 2 + w * i / nx, 0, -.032), (-w / 2 + w * i / nx, l, -.032), .005, .032, OILED, s("dx", i), up=Z, **OK) for i in range(1, nx)]; [beam(q, (-w / 2, l * j / ny, -.0325), (w / 2, l * j / ny, -.0325), .005, .030, OILED, s("dy", j), up=Z, **OK) for j in range(1, ny)]
    g = np.random.default_rng(seed)
    for i in range(nx):
        for j in range(ny):
            c = A([-w / 2 + w * (i + .5) / nx, l * (j + .5) / ny, -.047]); k = i + nx * j; big = .030 + .010 * g.random(); beam(q, (c[0] - .024, c[1] - l / ny / 2 + .0115, -.0455), (c[0] + .024, c[1] - l / ny / 2 + .0115, -.0455), .015, .0008, PAPER, s("la", k), up=Z)
            if k != 16: rock(q, tuple(c + A([g.uniform(-.004, .004), .008, big * .62])), big, k % 16, s("rk", k), 2, .72, .55)
    M = rot("x", sl); b.merge(q.xform(M, A([0, -D / 2 + 1.1 * t * math.cos(sl), h0 + 1.1 * t * math.sin(sl)])))
    ld = PBuf(); fw = .036; [beam(ld, (e * (W / 2 - fw / 2), 0, 0), (e * (W / 2 - fw / 2), L, 0), fw, .016, VARN, s("ls", e), up=Z, **VW) for e in (-1, 1)]; [beam(ld, (-W / 2 + fw, y, 0), (W / 2 - fw, y, 0), fw, .016, VARN, s("lr", y), up=Z, **VW) for y in (fw / 2, L - fw / 2)]; beam(ld, (0, fw - .004, 0), (0, L - fw + .004, 0), W - 2 * fw + .008, .003, PANE, s("gl"), up=Z); knob_(ld, (0, fw / 2, .008), Z, s("kn"), BRASS, .7); a = .86
    ld.xform(t=(0, -L, 0)); b.merge(ld.xform(rot("x", sl - a), A([0, D / 2, h1 + .011]))); [rod(b, (x, D / 2 + .002, h1 + .010), (x + .06, D / 2 + .002, h1 + .010), .0048, BRASS, s("hg", x), 12) for x in (-.30, .24)]
    ye = -L * math.cos(sl - a) * .62; ze = -L * math.sin(sl - a) * .62; q0 = A([W / 2 - t / 2, -D / 2 + .20, h0 + .20 * math.tan(sl) + .001]); q1 = A([W / 2 - fw / 2, D / 2 + ye, h1 + .003 + ze]); rod(b, tuple(q0), tuple(q1), .0040, BRASS, s("sy"), 10); lathe(b, [(0, 0), (.0075, 0), (.0075, .004), (0, .004)], tuple(q0), Z, 14, BRASS, s("sp"), closed=False)
    q = PBuf(); lathe(q, [(.034, -.004), (.040, -.004), (.040, .004), (.034, .004)], (0, 0, 0), Z, 34, BRASS, s("mr")); rnd(q, [(0, -.002), (.0345, -.001), (.0345, .001), (0, .004)], (0, 0, 0), GLASS, s("ml"), 30); bar(q, (.040, 0, 0), (.13, 0, 0), .0062, s("mh"), VARN, 8, 0., .15); b.merge(q.xform(rot("z", .5), A([-.26, -D / 2 - .09, .0065])))                         # hand lens in front
    return res(b, [[(x, y, z) for x in (-W / 2, W / 2) for y, z in ((-D / 2, 0), (D / 2, 0), (D / 2, h1), (-D / 2, h0))], [(x, y, z) for x in (-W / 2, W / 2) for y, z in ((D / 2, h1), (D / 2, h1 + .03), (D / 2 - L * math.cos(sl - a), h1 - L * math.sin(sl - a)), (D / 2 - L * math.cos(sl - a), h1 + .03 - L * math.sin(sl - a)))]], pivot=TB, view=small_(.24, 58, .84, .40, az=-112), close=dict(at=(0, -.05, .12), dist=.75, az=-104, pitch=40), notes="Sloping show case for minerals: twenty-seven samples and one free place in twenty-eight cells with blank labels, the glazed lid raised on a brass stay, a hand lens in front. 0.80 x 0.50 m. For a counter or table; the lid does not move.")

# ---------------------------------------------------------------- 1899 stand with rolls of cloth on three spindles
@lean(.8)
def spindle_stand(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, hx = 1.24, .60; S_ = ((-.10, .44), (.02, .80), (.14, 1.16))
    for x in (-hx, hx): beam(b, (x, -.24, .032), (x, .30, .032), .052, .064, OILED, s("ft", x), up=Z, **OW); beam(b, (x, -.205, .060), (x, .215, 1.32), .070, .040, OILED, s("up", x), up=X, **OW); beam(b, (x, .262, .060), (x, .222, 1.26), .055, .036, OILED, s("bk", x), up=X, **OW)
    [beam(b, (-hx, y, z), (hx, y, z), .070, .028, OILED, s("ra", z), up=Y, **OW) for y, z in ((.255, .20), (.226, 1.21))]
    M_ = ((STRIPE, .092), (CHECK, .078), (SAGEL, .088)); L = 1.02
    for i, ((y, z), (m, R)) in enumerate(zip(S_, M_)):
        bar(b, (-hx - .05, y, z), (hx + .05, y, z), .0145, s("sp", i), VARN, 14, 0., 0.); [lathe(b, [(0, 0), (.026, 0), (.028, .006), (.026, .026), (0, .026)], (e * (hx + .046) - .013 * e, y, z), X * e, 22, VARN, s("kn", i, e), closed=False) for e in (-1, 1)]; q = PBuf(); cloth_roll(q, (0, 0, 0), L, s("ro", i), m, (4, 3, 4)[i], .0145, .018, X, .02); V = np.vstack(q.V); c = (V[:, 2].min() + V[:, 2].max()) / 2; b.merge(q.xform(t=(0, y, z - c)))
        hang = (.24, .22, .23)[i]; u = np.linspace(0, 1, 22); g_ = A([[(x, y - R - .002 - .010 * w * (1 + .8 * math.sin(9 * x + 2 * i)) * .6, z + .02 - w * hang) for w in u] for x in np.linspace(-L / 2, L / 2, 41)]); slab_grid(b, g_[::-1], .0034, m, s("ha", i), grime=.2)                    # loose end hangs down in front
    beam(b, (-.52, .175, .092), (.52, .175, .092), .11, .018, OILED, s("sh"), up=Z, **OW); q = PBuf(); t_shears(q, s("sr"), .26); b.merge(grounded(q).xform(rot("z", .15), A([-.35, .172, .101]))); beam(b, (.02, .172, .1045), (.50, .172, .1045), .028, .007, VARN, s("ms"), up=Z, **VW)
    bundle_label(b, (-hx, -.170, .30), s("tg"), .062)
    return res(b, [box_hull(-hx - .07, hx + .07, -.24, .30, 0, 1.34)], pivot=FLOOR, view=dict(CV, eye=1.45, fill=.84, az=-112), close=dict(at=(-.10, -.16, .84), dist=1.15, az=-104, pitch=8), notes="Stand for cloth sold by the length: three rolls, striped, checked and plain green, turn on wooden spindles, one above and behind the other, each with a loose end to feel. Shears and a wooden measure on the lower board. 1.32 m wide, 1.33 m high.")

# ---------------------------------------------------------------- 1900 stand with four tilted bins of tagged parts
@lean(.65)
def tilted_bins(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); W, hx = 1.16, .55; a = math.radians(24)
    for x in (-hx, hx): beam(b, (x, -.30, .030), (x, .26, .030), .050, .060, OILED, s("ft", x), up=Z, **UW); beam(b, (x, -.26, .060), (x, .20, .98), .058, .040, OILED, s("up", x), up=X, **UW); beam(b, (x, .235, .060), (x, .205, .92), .058, .040, OILED, s("bk", x), up=X, **UW)
    [beam(b, (-hx, y, z), (hx, y, z), .060, .028, OILED, s("ra", z), up=Y, **UW) for y, z in ((.215, .30), (.200, .86))]; F_ = ((-.215, .30), (.030, .66)); bw, bd, bh, t = .50, .33, .15, .012
    for j, (y, z) in enumerate(F_):
        [beam(b, (-hx, y + dy * math.cos(a), z + dy * math.sin(a) - .014), (hx, y + dy * math.cos(a), z + dy * math.sin(a) - .014), .038, .024, OILED, s("rl", j, dy), up=Z, **UW) for dy in (.03, .27)]
        for i in range(2):
            q = PBuf(); K = PK; planks(q, -bw / 2, bw / 2, 0, bd, .012, .012, 2, s("bf", j, i), PINE, K, None, .06, .002); beam(q, (-bw / 2, t / 2, .012 + bh * .42), (bw / 2, t / 2, .012 + bh * .42), bh * .84, t, PINE, s("b0", j, i), up=Y, **K); beam(q, (-bw / 2, bd - t / 2, .012 + bh / 2), (bw / 2, bd - t / 2, .012 + bh / 2), bh, t, PINE, s("b1", j, i), up=Y, **K); [beam(q, (e * (bw / 2 - t / 2), t, .012 + bh * .46), (e * (bw / 2 - t / 2), bd - t, .012 + bh * .46), bh * .92, t, PINE, s("b2", j, i, e), up=X, **K) for e in (-1, 1)]
            kind = 2 * j + i; x0, x1, y0, y1 = -bw / 2 + t, bw / 2 - t, t, bd - t
            if kind == 0:
                for k in range(9): c = A([x0 + .075 + .078 * (k % 5) + .035 * (k // 5), .085 + .115 * (k // 5) + g.uniform(-.01, .01), .052 + .012 * (k % 2)]); ax = unit([g.uniform(-.35, .35), g.uniform(-.8, -.3), 1.]); cog(q, c, ax, .044 + .010 * (k % 3), (12, 14, 18)[k % 3], .016, s("cg", k), (IRON, BRASS, RIRON)[k % 3], .012)
            elif kind == 1:
                for k in range(6): stop_valve(q, (x0 + .070 + .068 * k, .10 + .09 * (k % 2), .040), rot("z", g.uniform(-.6, .6) + 1.57) @ rot("x", g.uniform(.2, .9)), s("va", k), 1.15, (REDP, GREEN, BLUE)[k % 3])
            elif kind == 2:
                for k in range(11): d0 = unit([g.uniform(-1, 1), g.uniform(-1, 1), .25]); d1 = unit(np.cross(d0, [g.uniform(-.4, .4), g.uniform(-.4, .4), 1])); elbow(q, (x0 + .055 + .073 * (k % 6) + .03 * (k // 6), .085 + .12 * (k // 6), .055 + .016 * (k % 2)), d0, d1, .0125 + .003 * (k % 3), s("el", k), (KCOP, BROWNCOP, BRASS)[k % 3])
            else:
                for k in range(13): c = A([x0 + .035 + .066 * (k % 6) + .02 * (k // 6), .060 + .085 * (k // 6), .040 + .014 * (k % 3)]); spring(q, c, unit([g.uniform(-.7, .7), g.uniform(.2, 1), g.uniform(.0, .4)]), .013 + .004 * (k % 3), .062 + .016 * (k % 2), 7, s("sg", k), .0019 + .0006 * (k % 3), (STEELW, IRON, BRASS)[k % 3])
            tag(q, (0, -.002, .012 + bh * .80), s("tg", j, i), .058, .034, (0, 0, -1), (0, -1, 0), (PAPER, BUFF, SAGEP, ROSEP)[kind]); b.merge(q.xform(rot("x", a), A([(-1) ** (i + 1) * .262, y, z])))
    beam(b, (-hx, .175, .955), (hx, .175, .955), .050, .028, OILED, s("tr"), up=Z, **UW)
    return res(b, [[(x, y, z) for x in (-hx - .03, hx + .03) for y, z in ((-.30, 0), (.27, 0), (.24, .98), (.15, .98), (-.28, .44), (-.22, .50))]], pivot=FLOOR, view=dict(CV, eye=1.45, fill=.84, az=-112), close=dict(at=(0, -.10, .60), dist=1.15, az=-102, pitch=26), notes="Sales stand for salvaged parts: four pine bins tilted towards the customer hold gear wheels, valves with painted hand wheels, copper pipe elbows and springs; every bin has a coloured blank tag. 1.16 m wide, 0.98 m high.")
