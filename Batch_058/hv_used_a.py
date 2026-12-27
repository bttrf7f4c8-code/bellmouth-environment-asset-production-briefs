"""Rooms in daily use, ORRA-2301 to 2310: the same furniture types as people leave them in the morning."""
from hv_base import *
from hv_soft_a import garment

# ---------------------------------------------------------------- shared
def thrown(b, us, vs, hx, hy, z, mat, seed, folds_=(), amp=.012, t=.012, ridge=(5., 3.), over=.016, floor=None, edge=None):
    """Blanket on a mattress with half sizes hx, hy and top z: ridges, corners turned over along lines (px, py, nx, ny, lift), the rest hanging over the edges."""
    g = np.random.default_rng(seed); o = g.uniform(-9, 9, 3); ex, ey = hx, hy; rows = []
    for u in us:
        line_ = []
        for v in vs:
            x, y, up = u, v, 0.
            for px, py, nx, ny, lf in folds_:
                d = (x - px) * nx + (y - py) * ny
                if d > 0: x -= 2 * d * nx; y -= 2 * d * ny; up += lf * (1 - math.exp(-d / .028)) + .010 * math.exp(-((d - .02) / .03) ** 2)
            n1 = float(noise3(A([[u * ridge[0], v * ridge[1], o[0]]]), seed % 97)[0]); n2 = float(noise3(A([[u * 13 + o[1], v * 7, 2.]]), seed % 89)[0]); h = amp * (1.25 * (1 - abs(n1) * 2.2) + .55 * n2) + amp * .35
            ox, oy = max(0., x - ex), math.copysign(max(0., abs(y) - ey), y); dr = math.hypot(ox, oy)
            if dr <= 1e-9: line_.append((x, y, z + max(h, .002) + up)); continue
            w = over + .010 * n1 + .020 * math.sin(7 * (u if oy else v) * np.pi + o[2]) * min(1, dr / .12) + up; e = min(1., dr / .035); a = e * np.pi / 2; fall = max(0., dr - .035); out_ = 0. if floor is None else max(0., fall - (z - .022 - floor)); fall -= out_; w += out_; line_.append((min(x, ex) + (ox / dr) * (.022 * math.sin(a) + w * e), math.copysign(min(abs(y), ey), y) + (oy / dr) * (.022 * math.sin(a) + w * e), z + (max(h, .002) + up) * (1 - e) - .022 * (1 - math.cos(a)) - fall + (max(h, 0.) * .8 if out_ > 0 else 0.)))
        rows.append(line_)
    G = A(rows); sheet(b, G, mat, seed, t)
    if edge: [tube(b, G[:, j], t * .62, edge, 7, seed + 3 + j) for j in (0, -1)]; [tube(b, G[i], t * .62, edge, 7, seed + 9 + i) for i in (0, -1)]
    return G
def dented(b, c, L, W, H, seed, mat, M=None, dent=(0., 0., .13, .06), trim=None):
    """Pillow with the hollow a head has left in it."""
    q = PBuf(); pillow_body(q, (0, 0, 0), L, W, H, seed, mat, 2.6, .010, .011); x, y, r_, d_ = dent; q.deform(lambda V: V - np.c_[0 * V[:, 0], 0 * V[:, 0], d_ * np.exp(-((V[:, 0] - x) ** 2 + ((V[:, 1] - y) / 1.35) ** 2) / r_ ** 2) * (V[:, 2] > 0)])
    if trim: E = superell(L / 2 * .985, W / 2 * .985, 2.6, 64); tube(q, np.c_[E, 0 * E[:, 0]], .0048, trim, 7, seed + 1, closed=True)
    return b.merge(q.xform(np.eye(3) if M is None else M, A(c, float)))
def slipper(b, p, yaw, seed, mat=WOOL):
    """Felt slipper standing at p, toe towards local -Y."""
    q = PBuf(); a = np.arange(28) * 2 * np.pi / 28; so = [(.040 * math.cos(t) * (1.08 if math.sin(t) < 0 else .92), .125 * math.sin(t)) for t in a]; prism(q, so, (A([0, 0, .010]), X3), .010, LEATHER, seed); G = A([[(.041 * k_x * math.cos(t), -.010 - .112 * s_, .010 + (.052 - .022 * s_) * math.sin(t)) for t in np.linspace(0, np.pi, 13)] for s_, k_x in zip(np.linspace(0, 1, 9), [1.02, 1.04, 1.05, 1.05, 1.03, .97, .84, .60, .22])])
    sheet(q, G[:, ::-1], mat, seed + 1, .004); h = A([(.0385 * math.cos(t), .100 * math.sin(t) + .008, .010) for t in np.linspace(-.12, np.pi + .12, 19)]); G = A([[p_ + A([0, 0, dz]) for dz in (0, .012, .022 + .008 * math.sin(i / 18 * np.pi))] for i, p_ in enumerate(h)]); sheet(q, G, mat, seed + 2, .004); lay(q, lambda x, y: .0135, np.linspace(-.030, .030, 5), np.linspace(-.09, .10, 9), FLAX, seed + 3, .003); return b.merge(q.xform(rot("z", yaw), A(p, float)))
def specs(b, p, yaw, seed):
    """Folded wire spectacles lying down."""
    q = PBuf(); a = np.arange(22) * 2 * np.pi / 22
    for s in (-1, 1): c = A([s * .031, 0, .0165]); tube(q, c + np.stack([.0205 * np.cos(a), 0 * a, .0150 * np.sin(a)], 1), .0011, BRASS, 5, seed + s, closed=True); rnd(q, [(0, -.0004), (.0202, -.0004), (.0202, .0004), (0, .0004)], (c[0], 0, .0165), PANE, seed + 4 + s, 20, axis=Y); tube(q, [(s * .052, .001, .018), (s * .051, .006, .015), (s * .020, .011 + .003 * s, .0045), (-s * .040, .012 + .003 * s, .0030), (-s * .052, .012 + .003 * s, .0018)], .0010, BRASS, 5, seed + 7 + s)
    tube(q, [(-.0110, 0, .018), (0, -.001, .0225), (.0110, 0, .018)], .0011, BRASS, 5, seed); return b.merge(q.xform(rot("z", yaw), A(p, float)))
def oil_lamp(b, c, seed, H=.34, lit=True):
    """Brass table lamp with a glass chimney and a small opal shade ring."""
    k = H / .34; rnd(b, [(0, 0), (.058 * k, 0), (.060 * k, .006 * k), (.046 * k, .014 * k), (.020 * k, .030 * k), (.016 * k, .055 * k), (.022 * k, .068 * k), (.050 * k, .088 * k), (.058 * k, .112 * k), (.050 * k, .134 * k), (.026 * k, .146 * k), (.024 * k, .160 * k), (.032 * k, .166 * k), (.032 * k, .172 * k), (0, .172 * k)], c, BRASS, seed, 32)
    lathe(b, [(.030 * k, .172 * k), (.041 * k, .200 * k), (.036 * k, .230 * k), (.023 * k, .265 * k), (.021 * k, .340 * k), (.0198 * k, .340 * k), (.0218 * k, .264 * k), (.0348 * k, .230 * k), (.0398 * k, .200 * k), (.0288 * k, .1722 * k)], c, Z, 26, GLASS, seed + 1); rod(b, A(c) + Z * .170 * k, A(c) + Z * .186 * k, .009 * k, BRASS, seed + 2, 12); rod(b, A(c) + A([.026 * k, 0, .154 * k]), A(c) + A([.050 * k, 0, .154 * k]), .0022, BRASS, seed + 3, 8); rnd(b, [(0, 0), (.0085, 0), (.0085, .003), (0, .003)], A(c) + A([.049 * k, 0, .154 * k]), BRASS, seed + 4, 14, axis=X)
    if lit: flame(b, A(c) + Z * .186 * k, .034 * k, seed + 5)
def open_book(b, p, yaw, seed, down=True, s=1.):
    """Book left open; down = face down like a small roof, otherwise lying open."""
    q = PBuf(); w, h = .125 * s, .195 * s
    if down: G = A([[(x, y, z) for y in np.linspace(-h / 2, h / 2, 5)] for x, z in ((-w, .003), (-w * .5, .030 * s), (-.010, .054 * s), (0, .056 * s), (.010, .054 * s), (w * .5, .030 * s), (w, .003))]); sheet(q, G, LEATHER, seed, .003); [sheet(q, A([[(sg * x, y, z) for y in np.linspace(-h / 2 + .004, h / 2 - .004, 5)[::sg]] for x, z in ((.006, .043 * s), (w * .5, .021 * s), (w - .010, .0055))]), PAPER, seed + 2 + sg, .009 * s) for sg in (-1, 1)]
    else:
        lay(q, lambda x, y: .0022, np.linspace(-w - .004, w + .004, 3), np.linspace(-h / 2 - .004, h / 2 + .004, 3), LEATHER, seed, .0030); f = lambda x, y: .004 + .016 * s * (1 - (abs(x) / w) ** 3) * (1 - math.exp(-abs(x) / (.010 * s))); lay(q, f, np.linspace(-w, w, 27), np.linspace(-h / 2, h / 2, 5), PAPER, seed + 1, .0030); [beam(q, (sg * w * .50, -h / 2 + .001, .009 * s), (sg * w * .50, h / 2 - .001, .009 * s), w * .94, .010 * s, PAPER, seed + 3 + sg, up=Z, r=.002, step=.2, amp=0, chips=0) for sg in (-1, 1)]
    return b.merge(q.xform(rot("z", yaw), A(p, float)))

def rail_cloth(b, x, yc, z, w, L1, L2, mat, seed, r=.030, t=.006, **k):
    """Cloth over a rail along Y at (x, z): L1 hangs on the +X side."""
    q = PBuf(); over(q, -w / 2, w / 2, 0., 0., L1, L2, mat, seed, r, t, **k); return b.merge(q.xform(rot("z", np.pi / 2), A([x, yc, z])))

# ---------------------------------------------------------------- 2301 single bed, slept in
SB = dict(L=2.02, W=.94, zp=.335)
@lean(.7)
def slept_bed(seed):
    b = PBuf(); L, W, zp = (SB[k] for k in ("L", "W", "zp")); hx, hy = L / 2, W / 2; s = lambda *k: key_seed(seed, *k); m = BLUE
    for x, H in ((-hx + .024, .98), (hx - .024, .70)):
        for y in (-hy + .024, hy - .024): rnd(b, [(0, 0), (.017, 0), (.021, .010), (.024, .05), (.024, H - .10), (.017, H - .092), (.021, H - .080), (.017, H - .068), (.026, H - .045), (.028, H - .025), (.020, H - .006), (0, H)], (x, y, 0), m, s("po", x, y), 22, along=True)
        for z, w in ((H - .135, .058), (.40, .050)): beam(b, (x, -hy + .030, z), (x, hy - .030, z), .028, w, m, s("ra", x, z), **CK)
        z0, z1 = .424, H - .163; h_ = z1 - z0
        for i, y in enumerate(np.linspace(-hy, hy, 9)[1:-1]): rnd(b, [(0, 0), (.008, 0), (.009, h_ * .15), (.0125, h_ * .40), (.0135, h_ * .5), (.0125, h_ * .60), (.009, h_ * .85), (.008, h_), (0, h_)], (x, y, z0), m, s("sp", x, i), 14, along=True)
    for y in (-hy + .024, hy - .024): beam(b, (-hx + .040, y, zp - .045), (hx - .040, y, zp - .045), .030, .130, m, s("sr", y), **CK); beam(b, (-hx + .040, y - np.sign(y) * .026, zp - .070), (hx - .040, y - np.sign(y) * .026, zp - .070), .022, .030, OILED, s("cl", y), **OK)
    [beam(b, (x, -hy + .040, zp - .046), (x, hy - .040, zp - .046), .090, .018, OILED, s("sl", i), **OK) for i, x in enumerate(np.linspace(-hx + .13, hx - .13, 12))]
    rail_cloth(b, hx - .024, .06, .565, .56, .30, .12, CHECK, s("bl"), .034, .008, amp=.010, folds=2.2); fringe(b, [(hx + .024, y, .262) for y in (-.215, .335)], (0, 0, -1), .035, OCHL, s("fg"), 18, .0022)
    slipper(b, (-.34, -hy - .06, 0), .30, s("s0"), WOOL); slipper(b, (-.17, -hy - .10, 0), -.45, s("s1"), WOOL)
    x0, x1, zt, y = -.62, -.36, zp + .030, -hy + .006; G = A([[(u, y - .006 - .010 * math.sin((u - x0) / (x1 - x0) * np.pi) * (v > .1) * math.sin(v * np.pi), zt - .235 * v) for v in np.linspace(0, 1, 9)] for u in np.linspace(x0, x1, 15)]); sheet(b, G, FLAX, s("pk"), .004)                          # pocket for a book on the side rail
    G2 = A([[(u, y - .012 - .024 * math.sin((u - x0) / (x1 - x0) * np.pi) ** .6 * math.sin((.15 + .85 * v) * np.pi) ** .5, zt - .105 - .130 * v) for v in np.linspace(0, 1, 9)] for u in np.linspace(x0, x1, 15)]); sheet(b, G2, SLATEL, s("pf"), .004); tube(b, G2[:, 0], .0036, OCHL, 6, s("pe")); book(b, (-.575, y - .022, zt - .070), np.stack([-Y, -Z, X], 1), .17, .11, .022, 3, s("pb"))
    return res(b, [box_hull(-hx, hx, -hy, hy, .14, zp), box_hull(-hx, -hx + .05, -hy, hy, 0, .98), box_hull(hx - .05, hx, -hy, hy, 0, .70)], pivot="centre at floor level; the head end is on -X, the open side on -Y (Unreal: +Y)", connections=[("bedding", (0, 0, zp - .036), (0, 0, 1))], view=dict(HV, eye=1.4, fill=.86), close=dict(at=(-.40, -.45, .35), dist=1.05, az=-110, pitch=16), notes="Single bed with turned posts and spindles in slate-blue paint, 2.05 x 0.96 m, headboard 0.98 m high, as somebody left it: a check blanket over the foot rail, a cloth pocket with a book on the side rail, slippers on the floor. The bedding is a separate mesh.")
@lean(.6)
def slept_bedding(seed):
    b = PBuf(); hx, hy = .935, .405; s = lambda *k: key_seed(seed, *k); pillow_body(b, (0, 0, .080), 2 * hx, 2 * hy, .16, s("m"), STRIPE, power=9., puff=.006); thrown(b, np.linspace(-hx + .02, hx - .02, 84), np.linspace(-hy - .075, hy + .055, 48), hx - .02, hy - .004, .160, FLAX, s("sh"), (), .010, .0035, (4.2, 5.), .010)
    thrown(b, np.linspace(-.40, .955, 72), np.linspace(-hy - .20, hy + .14, 54), hx - .012, hy + .012, .176, QSLATE, s("bl"), ((-.12, -.20, -.80, -.60, .050),), .018, .020, (3.2, 2.6), .012, None, SLATEL)
    dented(b, (-.68, .03, .226), .42, .64, .15, s("p"), GREYL, rot("z", .10) @ rot("y", .16), (.0, -.03, .10, .055)); rumple(b, (.62, .05, .205), .20, .24, .070, s("ns"), SPRIG, 30, .003, 1.1, .7, .4)
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .22)], pivot="centre of the underside; the pillow is on -X", view=dict(HV, eye=1.4), close=dict(at=(-.35, -.15, .2), dist=1.15, az=-108, pitch=28), notes="Mattress, rumpled sheet, a quilted slate cover thrown back, a pillow with a dent and a crumpled nightshirt, 1.9 x 0.85 m, for the slept-in bed.")

# ---------------------------------------------------------------- 2302 double bed with a bench at its foot
DB = dict(L=2.08, W=1.56, zp=.345)
@lean(.6)
def shared_bed(seed):
    b = PBuf(); L, W, zp = (DB[k] for k in ("L", "W", "zp")); hx, hy = L / 2, W / 2; s = lambda *k: key_seed(seed, *k); H = 1.06; fr = face((-hx + .048, 0, 0), (1, 0, 0))
    for y in (-hy + .030, 0., hy - .030): beam(b, (-hx + .026, y, 0 if y else .30), (-hx + .026, y, H - .034), .052, .060, OILED, s("po", y), up=Y, **OK)
    for z, h in ((H - .085, .10), (.68, .060), (.30, .08)): beam(b, (-hx + .026, -hy + .058, z), (-hx + .026, hy - .058, z), .040, h, OILED, s("rl", z), **OK)
    boards(b, (-hx + .018, -hy + .050, .33), (-hx + .018, hy - .050, .33), Z, .62, s("pn"), WHITE, (.10, .14), .014); beam(b, (-hx + .040, -hy - .014, H - .018), (-hx + .040, hy + .014, H - .018), .130, .028, OILED, s("cp"), **OK)      # wide cap that serves as a shelf
    for y, d in ((-.52, 1), (-.47, 5)): book(b, (-hx + .052, y, H - .0035 + .030 * (y > -.5)), rot("z", (.1 if d == 1 else -.12)), .19, .12, .029, d, s("bk", y))
    rnd(b, [(0, 0), (.029, 0), (.032, .010), (.034, .085), (.0315, .085), (.029, .012), (0, .010)], (-hx + .045, .50, H - .004), CREAM, s("cu"), 24); oil_lamp(b, (-hx + .042, .30, H - .004), s("la"), .25, False)
    for y in (-hy + .026, hy - .026): beam(b, (-hx + .050, y, zp - .050), (hx - .05, y, zp - .050), .032, .140, OILED, s("sr", y), **OK); beam(b, (-hx + .050, y - np.sign(y) * .027, zp - .072), (hx - .05, y - np.sign(y) * .027, zp - .072), .022, .030, OILED, s("cl", y), **OK)
    beam(b, (hx - .034, -hy + .010, zp - .030), (hx - .034, hy - .010, zp - .030), .036, .180, OILED, s("ft"), **OK); [beam(b, (hx - .046, y, 0), (hx - .046, y, zp - .115), .060, .060, OILED, s("fl", y), up=X, **OK) for y in (-hy + .045, hy - .045)]; [beam(b, (x, -hy + .042, zp - .048), (x, hy - .042, zp - .048), .092, .018, OILED, s("sl", i), **OK) for i, x in enumerate(np.linspace(-hx + .15, hx - .13, 12))]; beam(b, (-hx + .05, 0, zp - .095), (hx - .05, 0, zp - .095), .050, .070, OILED, s("mb"), **OK); beam(b, (0, 0, 0), (0, 0, zp - .13), .05, .05, OILED, s("ml"), up=X, **OK)
    bx0, bx1, zb = hx + .030, hx + .41, .430                                                                                # bench across the foot
    for y in (-.60, .60): beam(b, (bx0 + .030, y, 0), (bx0 + .030, y, zb - .026), .046, .050, OILED, s("b0", y), up=X, **OK); beam(b, (bx1 - .035, y, 0), (bx1 - .035, y, zb - .026), .046, .050, OILED, s("b1", y), up=X, **OK); beam(b, (bx0 + .053, y, .12), (bx1 - .058, y, .12), .030, .040, OILED, s("b2", y), **OK); beam(b, (bx0 + .053, y, zb - .060), (bx1 - .058, y, zb - .060), .030, .066, OILED, s("b3", y), **OK)
    [beam(b, (x, -.70, zb - .013), (x, .70, zb - .013), .122, .026, OILED, s("bt", i), **OK) for i, x in enumerate(np.linspace(bx0 + .064, bx1 - .064, 3))]; [beam(b, (x, -.575, .150), (x, .575, .150), .050, .018, OILED, s("bs", i), **OK) for i, x in enumerate(np.linspace(bx0 + .075, bx1 - .080, 4))]
    q = PBuf(); folded(q, (0, 0, 0), .46, .32, .11, 3, s("fb"), CHECK, .004); b.merge(q.xform(rot("z", np.pi / 2 + .05), A([bx0 + .19, .40, zb]))); rumple(b, (bx0 + .19, -.30, zb), .15, .20, .055, s("tw"), KSAGE, 30, .004, 1., .3, .4)
    for k, (y, yaw) in enumerate(((-.46, 1.50), (-.34, 1.66), (.16, 1.62), (.27, 1.45))): boot(b, (bx0 + .20, y, .1605), yaw, .23 if k < 2 else .19, s("bo", k), LEATHER)
    return res(b, [box_hull(-hx, hx, -hy, hy, .14, zp), box_hull(-hx, -hx + .06, -hy, hy, 0, H), box_hull(-hx, -hx + .11, -hy, hy, H - .035, H), box_hull(bx0, bx1, -.70, .70, zb - .03, zb), box_hull(bx0, bx1, -.63, .63, 0, .17)], pivot="centre of the bed at floor level; the head end is on -X, the bench on +X", connections=[("bedding", (.02, 0, zp - .038), (0, 0, 1))], view=dict(HV, az=-50, eye=1.45, fill=.86), close=dict(at=(hx + .2, -.25, .42), dist=1.35, az=-52, pitch=18), notes="Double bed with a wide cap on the headboard for books, a lamp and a cup, and a bench at its foot with a folded blanket, a jumper and two pairs of boots under it. 2.50 x 1.59 m with the bench, headboard 1.06 m high. The bedding is a separate mesh; the bench is part of this one.")
@lean(.55)
def shared_bedding(seed):
    b = PBuf(); hx, hy = .960, .705; s = lambda *k: key_seed(seed, *k); pillow_body(b, (0, 0, .090), 2 * hx, 2 * hy, .18, s("m"), STRIPE, power=9., puff=.006); thrown(b, np.linspace(-hx + .02, hx - .02, 88), np.linspace(-hy - .09, hy + .09, 74), hx - .02, hy - .004, .180, GREYL, s("sh"), (), .008, .0035, (4., 3.6), .010)
    thrown(b, np.linspace(-.42, .985, 84), np.linspace(-hy - .22, hy + .22, 92), hx - .012, hy + .012, .194, QCLAY, s("bl"), ((-.10, -.36, -.72, -.69, .050),), .014, .020, (3., 2.3), .012, None, CLAYL)
    M = rot("y", .22); dented(b, (-.70, .36, .258), .44, .62, .16, s("p0"), FLAX, rot("z", -.05) @ M, (.02, 0., .10, .030)); dented(b, (-.69, -.33, .254), .44, .62, .16, s("p1"), FLAX, rot("z", .20) @ M, (.0, .02, .11, .060)); open_book(b, (-.18, .36, .246), .5, s("ob"), True, 1.05)
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .24)], pivot="centre of the underside; the pillows are on -X", view=dict(HV, az=-52, eye=1.45), close=dict(at=(-.45, -.25, .22), dist=1.35, az=-62, pitch=26), notes="Bedding for two, 1.95 x 1.45 m: one side turned back, the other still smooth with a book left face down, two pillows with different dents.")

# ---------------------------------------------------------------- 2303 mattress on the floor
@lean(.6)
def mat_on_floor(seed):
    b = PBuf(); hx, hy = .950, .400; s = lambda *k: key_seed(seed, *k); E = superell(hx, hy, 9., 90); pads(b, E, .085, s("m"), STRIPE, (0, 0, 0), .010, .034, SLATEL, [(x, y, .05, .010) for x in (-.55, -.18, .2, .55) for y in (-.16, .16)] + [(-.10, -.02, .30, .012)], 150, 14)
    thrown(b, np.linspace(-hx + .03, hx - .06, 78), np.linspace(-hy - .06, hy + .09, 46), hx - .02, hy - .006, .096, GREYL, s("sh"), (), .008, .0035, (4.4, 5.), .008, .004)
    q = PBuf(); thrown(q, np.linspace(-.30, .80, 58), np.linspace(-.56, .50, 56), hx + .01, .30, .110, WOOL, s("bl"), ((.02, -.10, -.70, -.71, .040),), .020, .011, (3., 3.4), .014, .006, CLAYL); b.merge(q.xform(t=(.10, -.09, 0)))
    dented(b, (-.70, .06, .166), .38, .58, .13, s("p"), SPRIG, rot("z", -.22) @ rot("y", .10), (.01, .02, .10, .045), SAGEL)
    c = A([-.70, .66, 0]); slab(b, [(c[0] + x, c[1] + y) for x, y in superell(.17, .115, 5., 40)], (A([0, 0, .016]), X3), .014, OILED, s("ty"), r=.004); a = np.arange(44) * 2 * np.pi / 44; tube(b, [(c[0] + x, c[1] + y, .020) for x, y in superell(.163, .108, 5., 44)], .0062, OILED, 7, s("tr"), closed=True)               # tray with candle and cup
    rnd(b, [(0, 0), (.042, 0), (.045, .006), (.045, .012), (.040, .012), (.038, .006), (.014, .005), (.013, .020), (.010, .020), (0, .016)], c + A([-.08, .01, .0165]), BRASS, s("cd"), 28); rod(b, c + A([-.08, .01, .030]), c + A([-.08, .01, .088]), .0098, WAX, s("wx"), 14); rod(b, c + A([-.08, .01, .087]), c + A([-.08, .01, .095]), .0011, STOVE, s("wk"), 6); cup(b, c + A([.07, -.02, .0165]), .037, .070, s("cp"), GREENGLZ, .8, None, 26); book(b, c + A([.255, .05, .0145]), rot("z", .5) @ np.stack([Z, X, Y], 1), .19, .125, .026, 6, s("bk"))
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .10)], pivot="centre of the mattress on the floor; the pillow is on -X", view=dict(HV, az=-124, eye=1.4, fill=.84), close=dict(at=(-.50, .20, .12), dist=1.10, az=-128, pitch=26), notes="Guest mattress laid out on the floor and slept in: striped tick 1.90 x 0.80 m, 9 cm thick, crumpled sheet, a wool blanket thrown back that runs out on the floor, a dented pillow, a tray with a candle and a cup, a book. Collision only for the mattress, 10 cm high, so the player can step on it.")

# ---------------------------------------------------------------- 2304 blankets thrown in a heap
@lean(.7)
def rumpled_pile(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); folded(b, (0, .02, 0), .80, .56, .105, 3, s("f0"), WOOL, .012); q = PBuf(); folded(q, (0, 0, 0), .62, .46, .085, 2, s("f1"), QOCH, .010); b.merge(q.xform(rot("z", .16), A([-.03, .00, .104]))); rumple(b, (.02, .0, .178), .33, .29, .165, s("r0"), CHECK, 56, .006, .85, .3, .42)
    q = PBuf(); thrown(q, np.linspace(-.24, .24, 26), np.linspace(-.44, .10, 34), 9., .10, .0, KSLATE, s("t0"), (), .012, .011, (4., 3.), .012, -.256, SLATEL); b.merge(q.xform(rot("z", -.24), A([.24, -.16, .262]))); return res(b, [box_hull(-.38, .38, -.27, .30, 0, .19), box_hull(-.28, .30, -.24, .26, .19, .30)], pivot=LIE, view=dict(HV, **small(.17, 58, .82, .42, az=-118)), close=dict(at=(.05, -.18, .22), dist=.85, az=-116, pitch=22), notes="Blankets as they are left after a cold night: two folded in haste, a check one thrown on top, a knitted one slipping off. 0.85 x 0.65 m, about 0.35 m high. For a bed, a bench or a chest.")

# ---------------------------------------------------------------- 2305 pillow slipping out of its case
@lean(.8)
def dented_pillow(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); L, W, H = .70, .47, .17; th = np.linspace(0, 2 * np.pi, 61); g = np.random.default_rng(seed); o = g.uniform(-9, 9, 3)
    def sec(x, e, k=1.):
        """Closed cross section at x, e = distance outside the filling."""
        q = min(1., abs(2 * x / L)); w = W / 2 * (1 - q ** 4.2) ** (1 / 3.2) * k + e; h = H / 2 * (1 - q ** 2.6) ** .62 * k + e; r = []
        for t in th: c_, s_ = math.cos(t), math.sin(t); y = w * math.copysign(abs(c_) ** .72, c_); z = h * math.copysign(abs(s_) ** 1.15, s_); d = .062 * math.exp(-((x + .04) / .13) ** 2 - ((y - .02) / .15) ** 2) * (s_ > 0) * abs(s_); n_ = float(noise3(A([[x * 9 + o[0], y * 9, z * 6]]), seed % 89)[0]); r.append((x, y, max(z - d + .004 * n_ * abs(s_), -H / 2 * .86)))
        return r
    xs = np.r_[-L / 2 + .0005, np.linspace(-L / 2 + .012, L / 2 - .012, 45), L / 2 - .0005]; G = A([sec(x, .0) for x in xs]); sheet(b, G, STRIPE, s("in"), .002)
    x1 = .13; rows = [sec(-L / 2 + .002, .010)] + [sec(x, .0065) for x in np.linspace(-L / 2 + .012, x1 - .06, 27)]; wv = lambda t, k: 1 + .012 * k * math.sin(9 * t + 1) + .008 * k * math.sin(17 * t)                                    # case pulled back, its open end hangs loose in folds
    for x, e, k in ((x1 - .03, .010, .6), (x1, .014, 1.2), (x1 + .035, .021, 2.0), (x1 + .070, .026, 2.8)): rows.append([(x + .016 * math.sin(3 * t + 1) * (k / 2.8), y * wv(t, k), max(z * wv(t, k) - .010 * (k / 2.8) * (z > 0), -H / 2 * .90)) for (_, y, z), t in zip(sec(min(x, L / 2 - .04), e), th)])
    G = A(rows); sheet(b, G, FLAX, s("cs"), .0026); tube(b, G[-1, :-1], .0034, FLAX, 6, s("he"), closed=True); tube(b, A(rows[-3])[:-1] * [1, 1.004, 1.02], .0016, LINEN, 5, s("st"), closed=True)
    for k in range(3): i = 12 + k * 8; p = A(rows[-2][i]); n = unit(A([0, p[1] * .3, p[2] + .02])); rnd(b, [(0, 0), (.0085, 0), (.0095, .0018), (.0070, .0038), (0, .0032)], p + n * .001, OILED, s("bt", k), 14, axis=n)
    lo = min(float(v[:, 2].min()) for v in b.V); b.deform(lambda V: V - [0, 0, lo]); q = PBuf(); rumple(q, (0, 0, 0), .11, .09, .030, s("hk"), SPRIG, 24, .0022, 1.6, .5, .5); b.merge(q.xform(t=(-.40, -.22, 0)))
    return res(b, [box_hull(-L / 2, L / 2, -W / 2, W / 2, 0, H * .9)], pivot=LIE, view=dict(HV, **small(.09, 58, .82, .38, az=-116)), close=dict(at=(.08, -.10, .10), dist=.62, az=-108, pitch=26), notes="Pillow with a striped tick that has half slipped out of its linen case, with the hollow of a head in the middle and three buttons on the open end, a handkerchief beside it. 0.72 x 0.50 m. One mesh.")

# ---------------------------------------------------------------- 2306 wardrobe standing open
OW = dict(W=1.02, D=.56, H=1.96, z0=.330, z1=1.835, dw=.473)
def ward_leaf(b, w, h, seed, side, inside=True):
    """Panelled leaf, front plane y = 0, x from 0 to w; side = +1 knob at +X."""
    s = lambda *k: key_seed(seed, *k); panel_door(b, (0, 0, 0), w, h, s("d"), OILED, .070, .024, None, knob=0); x = w - .036 if side > 0 else .036; plate(b, [A([x + u, -.0005, h * .47 + v]) for u, v in ((-.011, -.045), (.011, -.045), (.011, .045), (0, .056), (-.011, .045))], -Y, .0022, BRASS, s("es")); knob_(b, (x, -.0025, h * .47 + .018), (0, -1, 0), s("kn"), BRASS, .85); rnd(b, [(0, 0), (.0032, 0), (.0032, .0010), (0, .0010)], (x, -.0026, h * .47 - .020), STOVE, s("kh"), 12, axis=-Y)
    if inside: rod(b, (.075, .0465, h * .80), (w - .075, .0465, h * .80), .0045, BRASS, s("tr"), 9); [rod(b, (x_, .024, h * .80), (x_, .0465, h * .80), .0040, BRASS, s("te", x_), 8) for x_ in (.080, w - .080)]
    return b
@lean(.55)
def open_wardrobe(seed):
    b = PBuf(); W, D, H, z0, z1, dw = (OW[k] for k in ("W", "D", "H", "z0", "z1", "dw")); hx, hy = W / 2, D / 2; s = lambda *k: key_seed(seed, *k); yf = -hy
    for x in (-hx + .012, hx - .012): boards(b, (x, yf + .040, .06), (x, hy, .06), Z, H - .13, s("s", x), OILED, (.13, .19), .024); beam(b, (x + (.010 if x < 0 else -.010), yf + .022, 0), (x + (.010 if x < 0 else -.010), yf + .022, H - .070), .044, .044, OILED, s("p", x), up=X, **OK)
    boards(b, (hx - .010, hy - .008, .06), (-hx + .010, hy - .008, .06), Z, H - .13, s("bk"), PINE, (.12, .18), .012); slab(b, [(-hx + .02, yf + .012), (hx - .02, yf + .012), (hx - .02, hy - .014), (-hx + .02, hy - .014)], (A([0, 0, z0 - .004]), X3), .020, OILED, s("fl"), r=.003)
    fr = face((0, yf + .008, 0), (0, -1, 0)); rail(b, fr, -hx + .044, hx - .044, z1 + .020, .036, .026, OILED, s("rt")); rail(b, fr, -hx + .044, hx - .044, .062, .056, .026, OILED, s("rb")); drawer(b, fr, -hx + .048, hx - .048, .094, z0 - .034, OILED, s("dr"), "cup", True, .022, .075, .30, None); rumple(b, (.18, yf + .010, z0 - .090), .16, .045, .040, s("dw"), SPRIG, 26, .003, 1.4, 0., .6)
    for k, (o, z, h) in enumerate(((.012, H - .070, .040), (.034, H - .030, .030))): slab(b, [(-hx - o, yf - o), (hx + o, yf - o), (hx + o, hy), (-hx - o, hy)], (A([0, 0, z + h]), X3), h, OILED, s("co", k), r=.007)
    zr = 1.700; bar(b, (-hx + .022, .02, zr), (hx - .022, .02, zr), .0125, s("rl"), OILED, 14, .0003, 0.)
    for x, W_, H_, m in ((-.40, .42, 1.02, WOOL), (-.325, .38, .84, CLAYL), (-.245, .40, .98, SLATEL), (-.165, .36, .72, STRIPE), (.02, .40, 1.05, SAGEL), (.10, .38, .88, WAXED), (.30, .36, .80, GREYL)): garment(b, (x, .02, zr), W_, H_, s("g", x), m, .068)
    q = PBuf(); tube(q, path(1, [(0, 0, -.045), (0, .012, -.010), (0, .010, .012), (0, 0, .0165), (0, -.012, .008)], 0, 14), .0022, IRON, 6, s("eh")); tube(q, [(0, y, -.050 - .045 * abs(y / .19) ** 1.5) for y in np.linspace(-.19, .19, 9)], .0080, OILED, 8, s("ew")); b.merge(q.xform(rot("z", .5) @ rot("x", .10), A([.205, .02, zr])))      # one empty hanger, askew
    for k, (x, y, yaw) in enumerate(((-.33, -.06, .1), (-.23, -.05, -.05), (.08, .06, 1.2))): boot(b, (x, y, z0 - .003), yaw, .15 if k < 2 else .24, s("bo", k), LEATHER)
    lobox(b, [(.25, .20, .155)], [(.32, .06, z0 + .0755)], [np.eye(3)], SPRIG, s("hb"), .006, .2); lobox(b, [(.258, .208, .040)], [(.32, .06, z0 + .152)], [np.eye(3)], SAGEL, s("hl"), .005, .2)
    q = PBuf(); lobox(q, [(.62, .36, .17)], [(0, 0, .086)], [np.eye(3)], LEATHER, s("cs"), .016, .4); [tube(q, [(x, -.181, .004), (x, -.1835, .09), (x, -.181, .172), (x, 0, .1755), (x, .181, .172)], .0045, WAXED, 6, s("cb", x)) for x in (-.20, .20)]; tube(q, path(2, [(-.06, -.181, .115), (-.05, -.205, .125), (.05, -.205, .125), (.06, -.181, .115)], 0, 12), .0065, LEATHER, 8, s("ch")); b.merge(q.xform(rot("z", .07), A([-.12, .02, H + .001])))
    h = z1 - z0; q = PBuf(); ward_leaf(q, dw, h - .008, s("dl"), 1); xh = -hx + .034; M = rot("z", -1.78); b.merge(q.xform(M, A([xh, yf - .003, z0 + .004]))); p = lambda u, w, z: M @ A([u, w, 0]) + A([xh, yf - .003, z]); zc = z0 + .004 + (h - .008) * .80
    for u, m, L in ((.17, SAGEL, .42), (.29, OCHL, .34)): q = PBuf(); over(q, -.042, .042, 0., 0., L, L * .8, m, s("sc", u), .0055, .0032, amp=.004, folds=1.2, nx=11); b.merge(q.xform(M @ rot("z", np.pi), p(u, .0465, zc)))
    [rod(b, (sx * (hx - .034), yf - .003, z), (sx * (hx - .034), yf - .003, z + .07), .0060, BRASS, s("hg", sx, z), 10) for sx in (-1, 1) for z in (z0 + .14, z1 - .22)]
    return res(b, [box_hull(-hx, -hx + .044, -hy, hy, 0, H), box_hull(hx - .044, hx, -hy, hy, 0, H), box_hull(-hx, hx, hy - .02, hy, 0, H), box_hull(-hx, hx, -hy, hy, 0, z0), box_hull(-hx - .03, hx + .03, -hy - .03, hy, z1 + .02, H + .18), [tuple(p(u, w, z)) for u in (0, dw) for w in (0, .03) for z in (z0, z1)]], pivot=FLOOR, connections=[("right door hinge", (hx - .034, yf - .003, z0 + .004), (0, 0, 1))], view=dict(HV, az=-104, eye=1.5, fill=.88), close=dict(at=(-.05, -.3, 1.15), dist=1.45, az=-98, pitch=4), notes="Oak wardrobe standing open in the morning: seven garments and an empty hanger, boots and a hat box inside, the drawer pulled out a little, a suitcase on top, two scarves on the inside of the left door. 1.09 x 0.59 m, 1.96 m high without the suitcase; the open left door reaches 0.47 m into the room. The right door is a separate mesh.")
@lean(.8)
def open_wardrobe_door(seed):
    b = PBuf(); dw, h = OW["dw"], OW["z1"] - OW["z0"] - .008; q = PBuf(); ward_leaf(q, dw, h, seed, -1); b.merge(q.xform(t=(-dw, 0, 0)))
    return res(b, [box_hull(-dw, 0, 0, .026, 0, h)], pivot="hinge line at the lower edge; the leaf runs to -X and opens towards -Y (Unreal: turn yaw 0 to -110)", view=dict(HV, eye=1.2, fill=.80, az=-116), close=dict(at=(-.40, 0, .72), dist=.75, az=-108, pitch=4), notes="Right door of the wardrobe, 0.47 x 1.50 m, two panels, brass knob, a tie rail inside. Hinge on the point 'right door hinge'.")

# ---------------------------------------------------------------- 2307 chest in use
@lean(.6)
def used_chest(seed):
    b = PBuf(); W, D, H = .90, .46, 1.00; hx, hy = W / 2, D / 2; s = lambda *k: key_seed(seed, *k); mat = WHITE; yf = -hy + .010; fr = face((0, yf, 0), (0, -1, 0))
    for x in (-hx + .013, hx - .013): boards(b, (x, -hy + .010, .09), (x, hy, .09), Z, H - .125, s("s", x), mat, (.15, .23), .026)
    boards(b, (hx - .010, hy - .007, .09), (-hx + .010, hy - .007, .09), Z, H - .125, s("bk"), PINE, (.13, .2), .012); slab(b, [(-hx - .024, -hy - .022), (hx + .024, -hy - .022), (hx + .024, hy + .002), (-hx - .024, hy + .002)], (A([0, 0, H]), X3), .030, OILED, s("tp"), r=.010); slab(b, [(-hx - .010, -hy - .008), (hx + .010, -hy - .008), (hx + .010, hy), (-hx - .010, hy)], (A([0, 0, H - .030]), X3), .016, mat, s("tm"), r=.005)
    slab(b, [(-hx, 0), (-hx + .10, 0), (-hx + .13, .045), (hx - .13, .045), (hx - .10, 0), (hx, 0), (hx, .092), (-hx, .092)], (A([0, -hy + .004, 0]), XZY), .024, mat, s("pl"), r=.004); [beam(b, (x, hy - .03, 0), (x, hy - .03, .092), .05, .05, mat, s("fb", x), up=X, **CK) for x in (-hx + .030, hx - .030)]
    z = .100; rows = ((.215, ((-1, 1),), (0.,)), (.200, ((-1, 1),), (.105,)), (.180, ((-1, 1),), (.045,)), (.150, ((-1, 0), (0, 1)), (0., .165))); xm = hx - .032
    for i, (h, cols, op) in enumerate(rows):
        for (a, c), o in zip(cols, op): drawer(b, fr, a * xm + .003 * (a == 0), c * xm - .003 * (c == 0), z + .003, z + h - .015, mat, s("d", i, a), "wood", False, .022, o, .36, None)
        z += h; rail(b, face((0, yf + .004, 0), (0, -1, 0)), -xm, xm, z - .006, .013, .020, mat, s("r", i))
    zd = lambda i: .100 + sum(r_[0] for r_ in rows[:i]); y1 = yf - .105                                                                                                            # clothes that did not go back in properly
    q = PBuf(); over(q, -.30, -.06, 0., 0., .15, .06, SAGEL, s("c0"), .013, .005, amp=.006, folds=1.6, nx=19); b.merge(q.xform(t=(0, y1 + .010, zd(1) + .176))); rumple(b, (.12, y1 + .070, zd(1) + .150), .20, .050, .040, s("c1"), GREYL, 28, .0035, 1.3, 0., .6); rumple(b, (.22, yf - .100, zd(3) + .108), .17, .055, .038, s("c2"), SPRIG, 28, .003, 1.4, 0., .6); q = PBuf(); over(q, .02, .13, 0., 0., .22, .05, OCHL, s("c3"), .013, .004, amp=.005, folds=1.3, nx=13); b.merge(q.xform(t=(.22, yf - .155, zd(3) + .126)))
    bowl(b, (-.30, .02, H), .072, .040, s("bw"), GREENGLZ); [rnd(b, [(0, 0), (.0085, 0), (.0090, .0012), (.0085, .0024), (0, .0024)], (-.30 + x, .02 + y, H + .012 + z_), (BRASS, OILED, CREAM)[k % 3], s("tk", k), 14, axis=unit(A([.2 * (k % 3 - 1), .3, 1.]))) for k, (x, y, z_) in enumerate(((0, 0, 0), (.02, .015, .001), (-.02, .01, .002), (.005, -.02, .002), (-.012, -.008, .004)))]
    q = PBuf(); E = superell(.058, .075, 2.2, 40); slab(q, E, (A([0, 0, .012]), X3), .011, OILED, s("mf"), r=.003); picture_ = PBuf(); picture(picture_, [(x * .86, y * .86) for x, y in E], -.001, MIRROR, (0, 0, 1, 1), s("mg"), .0012); q.merge(picture_.xform(rot("x", -np.pi / 2), A([0, 0, .0125]))); bar(q, (0, -.070, .0065), (0, -.180, .0065), .0068, s("mh"), OILED, 12, 0., .1); b.merge(q.xform(rot("z", .9), A([.03, .04, H])))      # hand mirror and brush
    q = PBuf(); slab(q, superell(.030, .062, 2.4, 34), (A([0, 0, .024]), X3), .009, OILED, s("hb"), r=.003); g = np.random.default_rng(seed); [rod(q, (x, y, .016), (x * 1.04, y * 1.02, .0008), .0022, STRAW, s("br", x, y), 5) for x in np.linspace(-.020, .020, 6) for y in np.linspace(-.048, .048, 13)]; bar(q, (0, -.058, .0195), (0, -.150, .0170), .0070, s("bh"), OILED, 12, 0., .1); b.merge(q.xform(rot("z", -.5), A([.25, .06, H])))
    jug(b, (.36, .12, H), .052, .17, s("jg"), SLATEB, 2.4)
    return res(b, [box_hull(-hx - .02, hx + .02, -hy - .02, hy, 0, H), box_hull(-.42, .42, -hy - .10, -hy, zd(1), zd(1) + .18)], pivot=FLOOR, view=dict(HV, eye=1.4, fill=.84), close=dict(at=(.05, -.32, .74), dist=1.05, az=-116, pitch=14), notes="Painted chest with five drawers, three of them not quite shut and clothes hanging out, 0.95 x 0.49 m, 1.00 m high. On its top a bowl with small things, a hand mirror, a brush and a jug. The drawers are part of the mesh.")

# ---------------------------------------------------------------- 2308 bedside table at night
@lean(.75)
def night_table(seed):
    b = PBuf(); W, D, H = .44, .37, .62; hx, hy = W / 2, D / 2; s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed)
    for sx in (-1, 1):
        for sy in (-1, 1): x, y = sx * (hx - .036), sy * (hy - .036); beam(b, (x, y, H - .200), (x, y, H - .022), .040, .040, OILED, s("lt", sx, sy), up=X, **OK); beam(b, (x, y, 0), (x, y, H - .200), .026, .026, OILED, s("ll", sx, sy), up=X, **OK)
    slab(b, superell(hx, hy, 7., 60), (A([0, 0, H]), X3), .022, OILED, s("tp"), r=.007); [beam(b, (x, -hy + .058, H - .110), (x, hy - .058, H - .110), .020, .165, OILED, s("sd", x), **OK) for x in (-hx + .034, hx - .034)]; beam(b, (-hx + .058, hy - .034, H - .110), (hx - .058, hy - .034, H - .110), .020, .165, OILED, s("bk"), **OK); fr = face((0, -hy + .018, 0), (0, -1, 0)); rail(b, fr, -hx + .058, hx - .058, H - .184, .022, .022, OILED, s("rl")); rail(b, fr, -hx + .058, hx - .058, H - .032, .016, .022, OILED, s("ru")); drawer(b, fr, -hx + .060, hx - .060, H - .170, H - .043, OILED, s("dr"), "other", True, .020, .070, .24, None)
    slab(b, [(-hx + .026, -hy + .026), (hx - .026, -hy + .026), (hx - .026, hy - .026), (-hx + .026, hy - .026)], (A([0, 0, .150]), X3), .018, OILED, s("sh"), r=.004)
    [book(b, (.045 + .010 * i, .055 - .006 * i, .150 + .0325 * i), rot("z", .10 * (1 - i)) @ np.stack([Z, X, Y], 1), .20 - .01 * i, .14, .032, d, s("sb", i)) for i, d in enumerate((2, 5, 0))]; q = PBuf(); folded(q, (0, 0, 0), .15, .20, .06, 3, s("hk"), KSAGE, .003); b.merge(q.xform(t=(-.095, .0, .150)))
    oil_lamp(b, (-.105, .065, H), s("lp"), .33, True); open_book(b, (.080, -.050, H), .35, s("ob"), False, .92); specs(b, (.095, -.045, H + .0185), 1.1, s("sp")); lathe(b, [(0, 0), (.028, 0), (.031, .085), (.0295, .085), (.0266, .008), (0, .008)], (.150, .110, H), Z, 26, GLASS, s("gl"), closed=False); water_disc(b, (.150, .110, H + .052), .0278, s("wt")); rnd(b, [(0, 0), (.0195, 0), (.0195, .018), (.0170, .022), (0, .022)], (-.02, -.125, H), BRASS, s("wc"), 22); rnd(b, [(0, 0), (.0168, 0), (.0168, .0008), (0, .0008)], (-.02, -.125, H + .0221), PAPER, s("wf"), 20)
    return res(b, [box_hull(-hx, hx, -hy, hy, H - .2, H), box_hull(-hx + .02, hx - .02, -hy + .02, hy - .02, 0, H - .2)], pivot=FLOOR, view=dict(HV, eye=1.15, fill=.80), close=dict(at=(.01, -.06, .70), dist=.62, az=-118, pitch=24), notes="Bedside table at night: a burning brass oil lamp, an open book with spectacles on it, a glass of water, a pocket watch, books and a folded jumper on the shelf below, the drawer a hand's width open. 0.44 x 0.37 m, top at 0.62 m. The lamp has no light source of its own: set a small warm point light at 0.84 m. Glass and flame are separate material slots.")

# ---------------------------------------------------------------- 2309 stool with a sagged seat
@lean(.8)
def sagged_stool(seed):
    b = PBuf(); W, D, z = .42, .35, .420; s = lambda *k: key_seed(seed, *k); lx, ly = W / 2 - .020, D / 2 - .020; q = PBuf(); rush_seat(q, -lx, lx, -ly, ly, z, s("se"), .0050, .0120); q.deform(lambda V: V - np.c_[0 * V[:, 0], 0 * V[:, 0], .034 * np.exp(-((V[:, 0] - .01) / .115) ** 2 - ((V[:, 1] + .01) / .095) ** 2)]); b.merge(q)
    g = np.random.default_rng(seed); r_ = .0180
    for sx in (-1, 1):
        for sy in (-1, 1): rnd(b, [(0, 0), (.013, 0), (.0165, .008), (r_, .05), (r_, .14), (.0205, .150), (r_, .160), (r_, .27), (.0205, .280), (r_, .290), (r_, z + .010), (.0195, z + .022), (.0150, z + .036), (0, z + .041)], (sx * lx, sy * ly, 0), OILED, s("lg", sx, sy), 24, along=True)
    for sy in (-1, 1): rod(b, (-lx, sy * ly, z), (lx, sy * ly, z), .0110, OILED, s("rx", sy), 12)
    for sx in (-1, 1): rod(b, (sx * lx, -ly, z), (sx * lx, ly, z), .0110, OILED, s("ry", sx), 12)
    def rung(p0, p1, sd, worn):
        """Round rung; worn = depth of the flat that feet have rubbed into its upper side, bare pale wood."""
        p0, p1 = A(p0, float), A(p1, float); n = 25; u = np.linspace(0, 1, n); P = p0 + (p1 - p0) * u[:, None]; k = np.exp(-((u - .5) / .24) ** 2) * worn; tube(b, P, .0112 + .0012 * np.sin(u * np.pi), OILED, 12, sd) if worn == 0 else tube(b, P - Z * k[:, None] * .5, .0116 - k * .55, OILED, 12, sd)
        if worn: d = unit(p1 - p0); sd_ = np.cross(Z, d); G = A([[P[i] - Z * k[i] * .5 + sd_ * w * (.0100 - .3 * k[i]) + Z * ((.0116 - k[i] * .55) * math.sqrt(max(0., 1 - (w * .86) ** 2)) + .0006) for w in np.linspace(-1, 1, 7)] for i in range(4, n - 4)]); slab_grid(b, G if np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0])[2] > 0 else G[:, ::-1], .0008, SCRUB, sd + 1, grime=.1)
    for sy, w in ((-1, .0062), (1, 0)): rung((-lx, sy * ly, .115), (lx, sy * ly, .115), s("r0", sy), w); rung((-lx, sy * ly, .235), (lx, sy * ly, .235), s("r1", sy), 0)
    for sx, w in ((-1, .0040), (1, 0)): rung((sx * lx, -ly, .085), (sx * lx, ly, .085), s("r2", sx), w); rung((sx * lx, -ly, .205), (sx * lx, ly, .205), s("r3", sx), 0)
    for k in range(9): a = g.uniform(0, 6.28); x, y = g.uniform(-.10, .10), g.uniform(-.075, .075); tube(b, [(x, y, z - .013), (x + .010 * math.cos(a), y + .010 * math.sin(a), z - .045 - .01 * (k % 3)), (x + .018 * math.cos(a), y + .018 * math.sin(a), z - .085 - .012 * (k % 4))], .0014, RUSH, 5, s("fr", k))                    # broken strands under the seat
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, z + .008)], pivot="centre at floor level", view=dict(HV, **small(.21, 58, .78, .36, az=-118)), close=dict(at=(0, -.05, .32), dist=.72, az=-118, pitch=24), notes="Low rush stool in everyday use: the seat has sagged 3 cm, the rungs are rubbed flat and pale where feet rest, a few strands hang down below. 0.44 x 0.37 m, seat at 0.42 m.")

# ---------------------------------------------------------------- 2310 armchair with an apron
@lean(.65)
def apron_chair(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zs, za = .445, .690; E = superell(.245, .220, 3.4, 60)
    def seat_z(x, y): return zs - .013 * math.exp(-(((abs(x) - .085) / .085) ** 2 + ((y + .01) / .13) ** 2)) - .003
    slab(b, E, (A([0, 0, zs - .012]), X3), .026, OILED, s("se"), r=.007); us = np.linspace(-1, 1, 33); G = A([[(u * .238 * (1 - .05 * abs(v) ** 6), v * .213 * (1 - abs(u) ** 5) ** .28 if abs(u) < 1 else 0., 0) for v in np.linspace(-1, 1, 27)] for u in us * .985]); G[..., 2] = [[seat_z(*p[:2]) for p in r_] for r_ in G]; slab_grid(b, G, .012, OILED, s("sd"), grime=.45)
    lg = [(0, 0), (.0125, 0), (.0150, .012), (.0180, .10), (.0215, .20), (.0160, .212), (.0205, .226), (.0225, .30), (.0180, .40), (.0130, .455), (0, .455)]
    for sx in (-1, 1):
        for sy in (-1, 1): p1 = A([sx * .165, sy * .135 + .005, zs - .030]); p0 = A([sx * .235, sy * .205 + (.02 if sy > 0 else 0), 0.]); d = p1 - p0; L_ = float(np.linalg.norm(d)); rnd(b, [(r, h * L_ / .455) for r, h in lg], p0 + A([0, 0, .002]), OILED, s("lg", sx, sy), 20, axis=unit(d), along=True)
    f = lambda sx, sy, k: A([sx * (.235 - .070 * k), sy * (.205 - .070 * k) + (.02 * (1 - k) if sy > 0 else 0) + .005 * k, (zs - .030) * k]); [rnd(b, [(0, 0), (.008, 0), (.0135, .16), (.008, .32), (0, .32)], f(sx, -1, .42), OILED, s("sr", sx), 14, axis=f(sx, 1, .42) - f(sx, -1, .42), along=True) for sx in (-1, 1)]; m0, m1 = (f(-1, -1, .42) + f(-1, 1, .42)) / 2, (f(1, -1, .42) + f(1, 1, .42)) / 2; rod(b, m0, m1, .0110, OILED, s("sx"), 14)
    a = np.linspace(-.30, np.pi + .30, 61); B_ = lambda t: A([.262 * math.cos(t), .020 + (.205 if math.sin(t) > 0 else .62) * math.sin(t), za + .006 * math.sin(t)]); P = A([B_(t) for t in a]); T_ = nrm_rows(np.gradient(P, axis=0)); S_ = nrm_rows(np.cross(T_, Z)); w = np.interp(np.linspace(0, 1, 61), [0, .05, .18, .5, .82, .95, 1], [.052, .060, .044, .040, .044, .060, .052]); sweep(b, P, S_, np.broadcast_to(Z, P.shape), w, .026, OILED, s("ar"), 14, 4.)                                # arm bow
    a2 = np.linspace(.30, np.pi - .30, 37); P = A([B_(t) + A([0, .004, .036 + .010 * math.sin(t)]) for t in a2]); T_ = nrm_rows(np.gradient(P, axis=0)); sweep(b, P, nrm_rows(np.cross(T_, Z)), np.broadcast_to(Z, P.shape), .030, np.interp(np.linspace(0, 1, 37), [0, .12, .5, .88, 1], [.030, .060, .075, .060, .030]), OILED, s("cr"), 12, 4.)      # raised back piece
    for i, t in enumerate(np.linspace(.02, np.pi - .02, 11)): p1 = B_(t) - Z * .008; q = A([p1[0] * .86, .012 + (p1[1] - .020) * .90 + .005, zs - .016]); L_ = float(np.linalg.norm(p1 - q)); rnd(b, [(0, 0), (.0075, 0), (.0085, L_ * .2), (.0125, L_ * .42), (.0085, L_ * .62), (.0070, L_), (0, L_)], q, OILED, s("sp", i), 14, axis=p1 - q, along=True)
    for sx in (-1, 1): p1 = B_(-.17 if sx > 0 else np.pi + .17) - Z * .010; q = A([p1[0] * .84, p1[1] + .025, zs - .016]); L_ = float(np.linalg.norm(p1 - q)); rnd(b, [(0, 0), (.011, 0), (.0125, L_ * .15), (.019, L_ * .40), (.011, L_ * .52), (.0165, L_ * .60), (.011, L_), (0, L_)], q, OILED, s("ap", sx), 16, axis=p1 - q, along=True)
    pads(b, superell(.185, .175, 3., 50), .036, s("cu"), CHECK, (0, -.012, zs - .008), .008, .016, SLATEL, ((-.07, 0, .07, .014), (.07, .01, .07, .014)), 84, 10)
    q = PBuf(); G = over(q, -.17, .15, 0., 0., .30, .40, FLAX, s("ap"), .024, .0032, amp=.010, folds=2.4, nx=33); b.merge(q.xform(rot("x", -.02), A([.02, .230, za + .058]))); [tube(b, path(s("at", sg), [(.02 + sg * .150, .262, za - .06), (.02 + sg * .166, .275, za - .20), (.02 + sg * .150, .280, za - .36), (.02 + sg * .172, .285, za - .47)], .004, 14), .0032, FLAX, 6, s("as", sg)) for sg in (-1, 1)]; q = PBuf(); rows = A([[(x, -.0035 - .004 * math.sin(z * 30) * math.sin((x + .07) / .14 * np.pi), z) for z in np.linspace(-.20, -.09, 6)] for x in np.linspace(-.07, .07, 9)]); sheet(q, rows, SPRIG, s("pk"), .003); b.merge(q.xform(rot("z", np.pi), A([.01, .262, za + .02])))
    return res(b, [box_hull(-.24, .24, -.22, .22, 0, zs), [(x, y, z) for x in (-.27, .27) for y, z in ((.10, zs), (.26, zs), (.10, za + .02), (.26, za + .02))], box_hull(-.29, -.23, -.17, .12, zs, za + .015), box_hull(.23, .29, -.17, .12, zs, za + .015)], pivot=FC, view=dict(HV, az=-50, eye=1.2, fill=.80), close=dict(at=(0, .10, .68), dist=.92, az=-46, pitch=16), notes="Low-backed kitchen armchair with a turned bow, a flat check cushion with two hollows and an apron thrown over the back. 0.58 x 0.52 m, 0.77 m high, seat at 0.47 m. Turn it 20 to 40 degrees away from the table to show that somebody has just got up.")
