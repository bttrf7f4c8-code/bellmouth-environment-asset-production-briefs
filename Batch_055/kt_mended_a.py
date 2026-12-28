"""ORRA-2721 to 2730: old kit pieces that have been kept going, part A (floor, plinth, ramp, walls, gable, corner). Every piece shows its own kind of repair."""
from kt_base import *
from kt_base import _post
from kt_coast_a import brick_row, under_boards
from kit_build_a import FD, DG
NEW = {TIMBER: TIMBER_NEW, LIME: LIME_NEW, BRICKFACE: BRICK_NEW, SLATE: SLATE_NEW}
def cramp(b, p0, p1, seed, n=UP):
    """Iron cramp let into two stones and run in with lead."""
    p0, p1 = V(*p0), V(*p1); ts(b, p0, p1, .026, .010, IRON, seed, up=n, checks=0, r=.002, grime=.8); [lathe(b, [(0, 0), (.028, 0), (.026, .004), (0, .005)], p - unit(n) * .002, n, 10, LEAD, seed) for p in (p0, p1)]
def butterfly(b, f, u, v, seed, L=.12, w=.045, along="v", mat=TIMBER_NEW):
    """Butterfly key let into a board across a split; it stands 1.5 mm proud."""
    h = L / 2; q = [(-w * .5, -h), (w * .5, -h), (w * .22, 0), (w * .5, h), (-w * .5, h), (-w * .22, 0)]; q = q if along == "v" else [(p[1], -p[0]) for p in q]; prism(b, ccw([(u + p[0], v + p[1]) for p in q]), mv(f, w=.0016), .004, mat, seed, math.pi / 2 if along == "v" else 0., grime=.3)
def patch(b, f, u0, u1, v0, v1, w, seed, mat=COPPER, n=.07, t=.0025, amp=.0015):
    """Sheet-metal patch with a row of nails round its edge."""
    drape(b, f, u0, u1, v0, v1, w + t, mat, seed, nu=max(4, int((u1 - u0) / .06)), nv=max(4, int((v1 - v0) / .06)), amp=amp, t=t); P_ = []; m = .012
    for a, c, k in ((u0, u1, 0), (v0, v1, 1)):
        q = np.linspace(a + m, c - m, max(2, int(round((c - a) / n)) + 1)); P_ += [(x, y) for x in q for y in ((v0 + m, v1 - m) if k == 0 else ())] + [(x, y) for y in q[1:-1] for x in ((u0 + m, u1 - m) if k else ())]
    [lathe(b, [(.0052, 0), (.0040, .0016), (0, .0022)], P3(f, x, y, w + t + .0004), f[1][:, 2], 7, IRON, key_seed(seed, i)) for i, (x, y) in enumerate(P_)]
def strap(b, f, u0, u1, v0, v1, w, seed, n=2, t=.007, mat=IRON):
    """Flat iron strap with bolts, lying on the plane w."""
    T(b, u0, u1, v0, v1, w - .001, w + t, mat, seed, "u" if u1 - u0 > v1 - v0 else "v", f, r=.002, checks=0); L_ = (u1 - u0, v1 - v0); k = 0 if L_[0] > L_[1] else 1; [bolt(b, P3(f, *((u0 + q, (v0 + v1) / 2) if k == 0 else ((u0 + u1) / 2, v0 + q)), w + t - .0004), f[1][:, 2], min(.012, min(L_) * .30), key_seed(seed, i)) for i, q in enumerate(np.linspace(.035, L_[k] - .035, n))]
def pattress(b, p, n, seed, R=.13, kind="ring"):
    """Cast wall plate at the end of a tie rod: a spoked ring or a cross of flat iron."""
    n = unit(n); B = basis(n); p = V(*p)
    if kind == "ring":
        ring(b, p + n * .012, R, .013, n, IRON, seed, 26, 8); [ts(b, p + n * .010 + (B[:, 0] * math.cos(a) + B[:, 1] * math.sin(a)) * .02, p + n * .010 + (B[:, 0] * math.cos(a) + B[:, 1] * math.sin(a)) * (R - .004), .024, .018, IRON, seed + i, up=n, checks=0, r=.003) for i, a in enumerate(np.arange(6) * math.pi / 3 + .3)]
    else: [ts(b, p + n * (.008 + .009 * i) - (B[:, 0] * math.cos(a) + B[:, 1] * math.sin(a)) * R * 1.25, p + n * (.008 + .009 * i) + (B[:, 0] * math.cos(a) + B[:, 1] * math.sin(a)) * R * 1.25, .050, .012, IRON, seed + i, up=n, checks=0, r=.003) for i, a in enumerate((.785, 2.356))]
    lathe(b, [(0, -.006), (.044, -.006), (.044, .014), (.030, .020), (.030, .046), (.014, .046), (.014, .064), (0, .064)], p + n * .012, n, 6, IRON, seed + 9)

# ---------------------------------------------------------------- 2721 floor with new boards and old repairs
def patched_floor(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); js = (.070, .70, 1.30, 1.930); y = .003; k = 0; edges = split_len(1.994, .14, .19, r); pos = []
    for d in edges:
        a, c = y + .001, y + d - .001; pos.append((a, c)); K = dict(r=.006, wear=.006, grime=.5, moss=.04)
        if k in (3, 4): T(b, .003, .698, a, c, -.034, .0, TIMBER, s("a", k), "u", FL, checks=2, fix=(.07, .66), **K); T(b, .702, 1.997, a, c, -.034, .0012, TIMBER_NEW, s("b", k), "u", FL, checks=0, fix=(.74, 1.30, 1.93), r=.004, wear=.002, grime=.25)       # two boards renewed from joist to edge
        elif k == 8: T(b, .003, 1.298, a, c, -.034, .0010, TIMBER_NEW, s("a", k), "u", FL, checks=0, fix=(.07, .70, 1.26), r=.004, wear=.002, grime=.3); T(b, 1.302, 1.997, a, c, -.034, .0, TIMBER, s("b", k), "u", FL, checks=2, fix=(1.34, 1.93), **K)
        else: T(b, .003, 1.997, a, c, -.034, -.0004 * (k % 3), TIMBER, s("d", k), "u", FL, checks=int(r.random() < .7) + 1, fix=js, **K)
        y += d; k += 1
    a, c = pos[6]; [butterfly(b, FL, x, (a + c) / 2, s("bf", x)) for x in (.42, .92, 1.50)]; tube(b, np.array([(x, (a + c) / 2 + .006 * math.sin(x * 7) + .004 * math.sin(x * 19), .0003) for x in np.linspace(.20, 1.74, 40)]), .0022, GRIT, 5, s("sp"), grime=1.)           # split board held by butterfly keys
    a, c = pos[1]; patch(b, FL, 1.36, 1.66, a + .012, c - .010, .0002, s("cu"), COPPER); a, c = pos[10]; patch(b, FL, .24, .46, a + .010, c - .012, .0002, s("c2"), LEAD)      # knot holes under metal
    bx(b, FL, .0006, 1.9994, .0006, 1.9994, -.046, -.0365, GRIT, 3, r=0, grime=1.)
    for x in js: T(b, x - .045, x + .045, .102, 1.898, -.170, -.044, TIMBER, s("jo", x), "v", FL, r=.006)
    T(b, .748, .796, .104, 1.42, -.168, -.0445, TIMBER_NEW, s("si"), "v", FL, r=.004, checks=0, grime=.25); [bolt(b, (.7965, q, -.106), (1, 0, 0), .013, s("sb", q)) for q in (.22, .56, .90, 1.24)]; [bolt(b, (.6545, q, -.106), (-1, 0, 0), .013, s("sc", q)) for q in (.22, .56, .90, 1.24)]                        # new joist bolted to a cracked one
    for y0, y1, mt in ((.042, .106, TIMBER), (1.894, 1.958, TIMBER)): T(b, .026, 1.974, y0, y1, -.190, -.0345, mt, s("rim", y0), "u", FL, r=.007, wear=.004)
    [strap(b, yf(.042), 1.12, 1.52, z - .020, z + .020, 0., s("ri", z), 4) for z in (-.075, -.150)]                                                  # fished rim beam
    ctx.hbox(0, 2, 0, 2, -.19, 0); return done(ctx, module=(2., 2., 3.), pivot="corner of the panel, walking surface", connections=tedge() + [("footing", (0, 0, -.19), (0, 0, -1))], view=dict(az=-58, ground_z=-.5), close=dict(at=(1.1, .75, 0), az=-58, pitch=30, dist=1.7), notes="Old floor that has been kept going: three boards replaced from joist to joist, a split board held with butterfly keys, knot holes under copper and lead, a new joist bolted to a cracked one below, iron plates on the edge beam. Size and joints of FloorPanel_2m. Repairs stand no more than 4 mm proud.")

# ---------------------------------------------------------------- 2722 underpinned plinth
def underpinned(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); e = .004; L = 4.; zs = [-1.0, -.76, -.53, -.33, -.15]; bx(b, FL, .3, 3.7, .3, 3.7, -1.0, -.05, GRIT, 3, r=0, grime=1.); bx(b, FL, .06, 3.94, .06, 3.94, -.98, -.10, GRIT, 4, r=0, grime=1.)
    for k, (O, U) in enumerate((((0, 0, 0), (1, 0, 0)), ((L, 0, 0), (0, 1, 0)), ((L, L, 0), (-1, 0, 0)), ((0, L, 0), (0, -1, 0)))):
        U = np.array(U, float); f = (np.array(O, float), np.stack([U, (0, 0, 1.), np.cross(U, (0, 0, 1.))], 1))
        for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
            if k == 0 and j < 2:                             # front: brick piers under the middle, old stone at both ends
                rough_course(b, f, e, .88, z0, z1, -.30, -e, s("a", j), .22, .44, moss=.25, wet=.2, first=.22 + .16 * (j % 2)); rough_course(b, f, 3.12, L - e, z0, z1, -.30, -e, s("c", j), .22, .44, moss=.25, wet=.2)
            else: rough_course(b, f, e if j % 2 == 0 else e + .302, L - e - (.302 if j % 2 else 0), z0, z1, -.30, -e, s("f", k, j), .24, .50, moss=.06 + .22 * (j < 2), wet=.18 - .05 * j); j % 2 and bx(b, f, e + .001, e + .300, z0 + .002, z1 - .002, -.20, -e - .002, LIME, s("q", k, j), hewn=True, r=.022, amp=.007, chips=.018, moss=.12)
        x = e
        for i, l_ in enumerate(split_len(L - .34 - e, .60, .95, r)): bx(b, f, x + .003, x + l_ - .003, -.146, -.0008 - r.uniform(0, .002), -.34, -e, LIME_NEW if (k, i) in ((0, 2), (1, 3)) else LIME, s("k", k, i), hewn=True, r=.020, amp=.005, chips=.016, moss=.08, grime=.4); x += l_
    f = (np.zeros(3), FR[1])
    for x0, x1 in ((.90, 1.34), (1.78, 2.22), (2.66, 3.10)):     # underpinning: three brick piers on spread feet, slate wedges packed on top
        n = 5; [brick_row(b, f, x0, x1, -.905 + i * .075, -.12, -.012, s("bp", x0, i), n=1, L=.21 if i % 2 else .14, mat=BRICK_NEW) for i in range(n)]; bx(b, f, x0 - .05, x1 + .05, -1.0, -.91, -.26, .035, LIME_NEW, s("bf", x0), hewn=True, r=.014, amp=.004, chips=.010, moss=.1, wet=.2); bx(b, f, x0 + .02, x1 - .02, -.90, -.55, -.26, -.10, GRIT, 5, r=0, grime=.8)
        for i in range(6): u = x0 + .035 + i * (x1 - x0 - .07) / 5; tb(b, f, u - .032, u + .032, -.5385, -.5315, -.14, -.004 + .012 * (i % 2), SLATE, s("sw", x0, i), checks=0, r=.001)
    for x0, x1 in ((1.345, 1.775), (2.225, 2.655), (3.103, 3.12), (.88, .897)): bx(b, f, x0, x1, -.99, -.535, -.22, -.055, GRIT, 7, r=0, grime=.9, moss=.3) if x1 - x0 < .1 else [rough_course(b, f, x0, x1, a, c, -.22, -.045, s("in", x0, a), .16, .28, moss=.3, wet=.2) for a, c in ((-1.0, -.76), (-.76, -.535))]
    [cramp(b, (x, -.006, z), (x + .24, -.006, z + dz), s("cr", x), (0, -1, 0)) for x, z, dz in ((1.52, -.44, .0), (2.10, -.25, .02), (2.72, -.42, -.01))]; crack = [(1.30, -.146), (1.36, -.24), (1.44, -.33), (1.52, -.40), (1.61, -.53)]; tube(b, np.array([(x, -.0065, z) for x, z in crack]), [.004, .006, .007, .006, .004], GRIT, 5, 5, grime=1.)
    m = L - .68; ys = np.r_[0, np.cumsum(split_len(m, .46, .70, r))] + .34; new = {(1, 1), (1, 2), (2, 2), (4, 0)}
    for j, (a, c) in enumerate(zip(ys[:-1], ys[1:])):
        x = .34
        for i, l_ in enumerate(split_len(m, .48, .90, r)): nw = (j, i) in new; bx(b, FL, x + .003, x + l_ - .003, a + .003, c - .003, -.075, (-.0002 if nw else -.0012 - r.uniform(0, .004)), LIME_NEW if nw else LIME, s("p", j, i), hewn=True, r=.008 if nw else .016, amp=.003 if nw else .006, chips=.006 if nw else .014, moss=.02 if nw else .07, grime=.3 if nw else .5); x += l_
    ctx.hbox(0, 4, 0, 4, -1.0, 0); return done(ctx, module=(4., 4., 3.), pivot="corner of the tile, walking surface", connections=tedge(4., 4.), view=dict(az=-62, ground_z=-1.0), close=dict(at=(1.6, 0, -.55), az=-68, pitch=10, dist=2.4), notes="Plinth that had sunk in the middle and has been underpinned: three brick piers on stone feet with slate wedges packed on top, iron cramps across the crack, some new kerb stones and paving slabs. Size, height and joints of FoundationTile_4m; the repair is on the front (-Y).")

# ---------------------------------------------------------------- 2723 ramp with iron tracks
def track_ramp(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); RL, RH = 2., .5; th = math.atan2(RH, RL); LN = math.hypot(RL, RH); c_, s_ = math.cos(th), math.sin(th); f = (np.array([0, -RL, -RH]), np.stack([(1., 0, 0), (0, c_, s_), (0, -s_, c_)], 1)); v = .012; k = 0
    for d in split_len(LN - .016, .15, .21, r): nw = k in (2, 6, 7); T(b, .05, 1.95, v + .002, v + d - .002, -.046, -.0005 - .001 * (k % 2) + .001 * nw, TIMBER_NEW if nw else TIMBER, s("d", k), "u", f, r=.006, wear=.003 if nw else .010, checks=0 if nw else 2, moss=.0 if nw else .10, wet=.1, grime=.3 if nw else .65); v += d; k += 1
    for u0, u1 in ((.27, .59), (1.41, 1.73)):                # wheel tracks: iron plates in three lengths, one of them newer and thicker
        for i, (a, c, t) in enumerate(((.030, .74, .006), (.744, 1.38, .009), (1.384, LN - .018, .006))): tb(b, f, u0, u1, a, c, -.004, t, IRON, s("pl", u0, i), "v", checks=0, r=.002, step=.3, grime=.45 if i == 1 else .9); [lathe(b, [(.0105, 0), (.0085, .0035), (0, .0050)], P3(f, u, q, t - .0003), f[1][:, 2], 9, IRON, s("rv", u0, i, u, j)) for u in (u0 + .024, u1 - .024) for j, q in enumerate(np.linspace(a + .05, c - .05, 5))]
        for q in np.arange(.14, LN - .1, .115): tb(b, f, u0 + .055, u1 - .055, q - .006, q + .006, .004, .0125, IRON, s("rb", u0, q), "u", checks=0, r=.002, grime=.7)       # ribs for the grip
    for q in (.30, .82, 1.34, 1.84): T(b, .66, 1.34, q - .018, q + .018, -.002, .020, TIMBER_NEW if q in (.82,) else TIMBER, s("cl", q), "u", f, r=.006, checks=0, wear=.006); [nail(b, P3(f, u, q, .0198), f[1][:, 2], .006, s("cn", q, u)) for u in (.72, 1.28)]
    for x0, x1, sg in ((.012, .100, 0), (1.900, 1.988, 1)):
        if sg: T(b, x0, x1, .010, LN - .012, -.004, .075, TIMBER, s("kb"), "v", f, r=.012, wear=.010, checks=3, moss=.1)
        else: ts(b, P3(f, .056, .010, .0355), P3(f, .056, 1.02, .0355), .088, .079, TIMBER, s("k0"), up=tuple(f[1][:, 2]), r=.012, wear=.010, checks=3, moss=.1); ts(b, P3(f, .056, 1.022, .0355), P3(f, .056, LN - .012, .0355), .086, .077, TIMBER_NEW, s("k1"), up=tuple(f[1][:, 2]), r=.005, checks=0, grime=.3); strap(b, f, .036, .076, .86, 1.18, .0745, s("ks"), 4)
        [bolt(b, P3(f, (x0 + x1) / 2, q, .0745), f[1][:, 2], .014, s("kc", x0, q)) for q in (.22, .66, 1.46, 1.90)]
    for x in (.16, 1.0, 1.84): prism(b, ccw([(-RL + .07, -RH - .035), (-.030, -.055), (-.030, -.215), (-RL + .62, -RH - .035)]), sf(x + .045), .09, TIMBER, s("jo", x), -th, grime=.8, moss=.15, wet=.2)
    [brick_row(b, yf(-RL + .008), .06, 1.94, -.655 + .075 * i, -.21, .0, s("ft", i), n=1, L=.22 if i else .11) for i in (0, 1)]
    bx(b, FL, .10, 1.90, -RL + .03, -RL + .20, -.66, -.52, GRIT, 3, r=0, grime=1.); [brick_row(b, yf(-.24), x0, x1, -.66 + .075 * i, -.22, .0, s("pr", x0, i), n=1, L=.21 if i % 2 else .14) for x0, x1 in ((.06, .40), (.83, 1.17), (1.60, 1.94)) for i in range(6)]
    ctx.hulls.append([(x, y, q) for x in (.05, 1.95) for y, q in ((-RL, -RH), (-RL, -RH - .15), (0, -.22), (0, 0))]); [ctx.hull(f, x0, x1, 0, LN, 0, .075) for x0, x1 in ((.012, .10), (1.90, 1.988))]
    return done(ctx, module=(2., RL, RH), pivot="left end of the upper edge, level with the floor it leads to", connections=[("floor", (1, 0, 0), (0, 1, 0)), ("ground", (1, -RL, -RH), (0, -1, 0))], view=dict(az=-52, ground_z=-RH - .02), close=dict(at=(.5, -.9, -.2), az=-52, pitch=26, dist=1.7), notes="Ramp whose worn boards have been covered with two iron wheel tracks 1.14 m apart (middle to middle), ribbed for grip; some boards, a cleat and the end of one kerb are new. Brick piers under the upper end. Length, height and slope of FoundationRamp_2m, 1.80 m clear between the kerbs. The ribs stand 13 mm high.")

# ---------------------------------------------------------------- 2724 half wall of old doors
def door_half(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); T(b, .0006, 1.9994, -.004, .075, -TW + .004, -.012, TIMBER, s("si"), "u", r=.010, wear=.006, checks=2, grime=.75, moss=.1, wet=.1)
    for x0, x1 in ((.0008, .070), (.965, 1.035), (1.930, 1.9992)): T(b, x0, x1, .070, 1.440, -TW + .004, -.064, TIMBER, s("po", x0), "v", r=.007)
    def leaf(v0, v1, mat, k, cols, flip):                    # a door lying on its side: stiles run along the wall
        h = v1 - v0; T(b, .003, 1.997, v0 + .002, v0 + .112, -.056, -.014, mat, s("s0", k), "u", r=.004, wear=.005, checks=1); T(b, .003, 1.997, v1 - .112, v1 - .002, -.056, -.014, mat, s("s1", k), "u", r=.004, wear=.005, checks=1)
        for i, (a, c) in enumerate(cols): T(b, a, c, v0 + .111, v1 - .111, -.055, -.0145, mat, s("r", k, i), "v", r=.003, wear=.004, checks=0)
        for i, (p, q) in enumerate(zip(cols[:-1], cols[1:])):
            a, c = p[1], q[0]; mid = [(v0 + .112, v1 - .112)] if (i + k) % 2 or c - a < .5 else [(v0 + .112, (v0 + v1) / 2 - .035), ((v0 + v1) / 2 + .035, v1 - .112)]; len(mid) == 2 and T(b, a - .001, c + .001, (v0 + v1) / 2 - .036, (v0 + v1) / 2 + .036, -.054, -.0150, mat, s("mu", k, i), "u", r=.003, checks=0)
            for j, (d, e) in enumerate(mid): T(b, a - .004, c + .004, d - .004, e + .004, -.044, -.030, mat, s("p", k, i, j), "u", r=.002, step=.4, checks=0, wear=.003); T(b, a + .055, c - .055, d + .050, e - .050, -.031, -.021, mat, s("pf", k, i, j), "u", r=.006, checks=0, wear=.003)       # raised panels
        return h
    leaf(.078, .755, P_DEEP, 1, ((.003, .115), (.62, .72), (1.26, 1.36), (1.835, 1.997)), 0); leaf(.759, 1.436, P_OCH, 2, ((.003, .165), (.90, 1.02), (1.885, 1.997)), 1)
    [T(b, x - .045, x + .045, z - .030, z + .030, -.0150, -.0105, IRON, s("hg", x, z), "u", r=.002, checks=0) for x, z in ((.42, .108), (1.62, .108), (.50, 1.406), (1.58, 1.406))]                              # old butt hinges
    lathe(b, [(0, 0), (.030, 0), (.030, .004), (.012, .010), (.012, .030), (.026, .040), (.030, .054), (.022, .068), (0, .072)], W(1.06, 1.33, -.0145), (0, -1, 0), 16, COPPER_DARK, s("kn")); T(b, 1.165, 1.215, 1.31, 1.35, -.0150, -.0118, COPPER_DARK, s("ke"), "u", r=.002, checks=0); patch(b, FR, .66, .76, .56, .66, -.0142, s("lk"), COPPER)       # knob left on, lock hole covered
    T(b, .0008, 1.9992, .7495, .7655, -.030, .004, LEAD, s("fl"), "u", r=.002, checks=0); T(b, .0008, 1.9992, 1.4380, 1.495, -.182, .026, TIMBER_NEW, s("cap"), "u", r=.010, wear=.003, checks=0, fix=(.25, 1., 1.75), grime=.3); [T(b, .075, 1.925, *q, -.066 - .032, -.0645 - .001, TIMBER, s("bk", q[0]), "u", r=.004) for q in ((.36, .47), (1.04, 1.15))]
    ctx.hbox(0, 2, 0, TW, 0, 1.5); return done(ctx, module=(2., 0, 1.5), pivot=WPIV, connections=WC[:3] + [edge("head", (0, 0, 1.5))], view=dict(az=-60), close=dict(at=(.75, 0, .85), az=-60, pitch=8, dist=1.7), notes="Half storey made of two old panelled doors laid on their sides, one dark green, one ochre: hinges and a knob are still on them, the lock hole is covered with copper. New cap board, old frame behind. Height, cap line and ends of HalfWall_2m.")

# ---------------------------------------------------------------- 2725 wall with new feet
def scarfed_wall(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); H = WH; frame2(b, 2., H, s("f"), mids=(.68, 1.32), girt=1.42); r = np.random.default_rng(seed); ws = split_len(1.998, .15, .21, r); x = .001; zc = .74; xs = [x]
    for k, d in enumerate(ws):
        nw = k in (4,); T(b, x + .001, x + d - .001, zc + .05, H, -.036, -.014 - r.uniform(0, .002), TIMBER_NEW if nw else TIMBER, s("bd", k), "v", r=.004, wear=.002 if nw else .005, checks=0 if nw else 2, fix=(1.42, 2.90), grime=.3 if nw else .55); x += d; xs.append(x)
    for k, x in enumerate(xs[1:-1]): T(b, x - .026, x + .026, zc + .05 + .012 * (k % 3), H, -.0145, .006, TIMBER_NEW if k in (3, 7) else TIMBER, s("bt", k), "v", r=.004, checks=1, wear=.004)
    [T(b, a, c, zc + .05, H, -.0145, .006, TIMBER, s("be", a), "v", r=.003, checks=0) for a, c in ((.0008, .026), (1.974, 1.9992))]
    lap_boards(b, FR, .0008, 1.9992, -.004, zc, s("lb"), 5, w=-.014, t=.021, mat=TIMBER_NEW); T(b, .0008, 1.9992, zc - .012, zc + .060, -.036, .030, TIMBER_NEW, s("dr"), "u", r=.009, checks=0, grime=.3); bx(b, FR, .001, 1.999, zc + .0590, zc + .0625, -.014, .036, LEAD, 5, r=0)                                                # lower boards renewed under a drip rail
    for x, sg in ((.035, 1), (.68, 1), (1.32, -1), (1.965, -1)):           # new feet beside the rotten posts, bolted through (seen from inside)
        a, c = (x + .036, x + .100) if x < .1 else (x - .100, x - .036) if x > 1.9 else (x + .051, x + .113) if sg > 0 else (x - .113, x - .051); T(b, a, c, .119, 1.10, -TW - .004, -.040, TIMBER_NEW, s("ft", x), "v", r=.005, checks=0, grime=.25); [bolt(b, (( a + c) / 2, TW + .0035, z), (0, 1, 0), .015, s("fb", x, z)) for z in (.34, .62, .92)]
        if .1 < x < 1.9: T(b, x - .049, x + .049, .117, .30, -TW + .003, -.041, GRIT, s("rt", x), "v", r=.010, checks=0, wet=.3, grime=1.)
    patch(b, FR, xs[2] + .030, xs[3] - .028, 1.62, 1.94, -.0135, s("tn"), LEAD); f2 = back(TW - .0025); [strap(b, f2, -x - .055, -x + .055, 2.62, 2.66, .0, s("st", x), 2) for x in (.68, 1.32)]
    ctx.hbox(0, 2, 0, TW, 0, 3.); return done(ctx, module=(2., 0, 3.), tiles=("x",), loose=(TIMBER, TIMBER_NEW, LEAD, IRON, GRIT), pivot=WPIV, connections=WC, view=dict(az=-60), close=dict(at=(.8, 0, .85), az=-60, pitch=8, dist=1.7), notes="Full storey whose foot had rotted: new weatherboards under a drip rail up to 0.80 m, new feet bolted beside the old posts (seen from inside), some new boards and battens, one hole under sheet lead. Frame, size and ends of FullWall_2m.")

# ---------------------------------------------------------------- 2726 stone wall stitched with brick
def stitched_wall(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); hb = .075; n = 38; zs = [i * hb for i in (0, 4, 8, 11, 14, 18, 21, 25, 29, 32, 35, n)]; mid = lambda z: .62 + .30 * z + .06 * math.sin(z * 4.1); cut = lambda a, c: [(round(mid((a + c) / 2) - .17, 3), round(mid((a + c) / 2) + .17, 3))]; stonewall(b, 2., zs, ST, s("w"), cut, moss=.10)
    for a, c in zip(zs[:-1], zs[1:]):                        # a crack that ran up through the wall, taken out and filled with toothed brickwork
        x0, x1 = cut(a, c)[0]
        for i in range(int(round((c - a) / hb))): z = a + i * hb; brick_row(b, FR, x0 + .003, x1 - .003, z, -.13, -.002, s("br", z), n=1, L=.21 if (i % 2) else .105, mat=BRICK_NEW if z > .9 else BRICKFACE); brick_row(b, back(ST), -x1 + .003, -x0 - .003, z, -.13, -.002, s("bi", z), n=1, L=.21 if (i % 2) else .105, mat=BRICK_NEW if z > .9 else BRICKFACE)
        bx(b, FR, x0 - .02, x1 + .02, a - .003, c + (.003 if c < 2.8 else -.03), -ST + .02, -.016, GRIT, 3, r=0, grime=.7)
    for y0, y1 in ((.012, .130), (.170, .288)): T(b, .0008, 1.9992, 2.853, WH, -y1, -y0, TIMBER, s("wp", y0), "u", r=.010, wear=.005, checks=2)
    bx(b, FR, .02, 1.98, 2.82, 2.960, -.20, -.10, GRIT, 5, r=0, grime=1.); [T(b, x - .045, x + .045, 2.885, WH - .012, -.284, -.016, TIMBER, s("tie", x), "w", r=.006, checks=0) for x in (.5, 1.5)]
    for x, z, k in ((.30, 1.18, "ring"), (1.62, 1.18, "ring"), (.36, 2.24, "cross"), (1.70, 2.24, "cross")): pattress(b, (x, .002, z), (0, -1, 0), s("pa", x, z), .13, k); pattress(b, (x, ST - .002, z), (0, 1, 0), s("pb", x, z), .10, k)
    strap(b, FR, .34, 1.66, 1.70, 1.752, .004, s("lg"), 6); [cramp(b, (mid(z) - .30, -.006, z), (mid(z) - .06, -.006, z), s("cr", z), (0, -1, 0)) for z in (.42, 2.52)]
    renew(b, box(1.25, 1.95, z0=.05, z1=.75), .6, 5, NEW)
    ctx.hbox(0, 2, 0, ST, 0, 3.); return done(ctx, module=(2., 0, 3.), tiles=("x",), loose=(LIME, LIME_NEW, BRICKFACE, BRICK_NEW, TIMBER), pivot=WPIV, connections=WC, view=dict(az=-60), close=dict(at=(.9, 0, 1.4), az=-60, pitch=6, dist=2.0), notes="Stone wall that has cracked and been stitched: the crack is cut out and filled with toothed brickwork, older below, newer above; tie rods with cast plates on both faces, one long iron strap, cramps, some new stones at the foot. Size, plates and joints of StoneWall_2m.")
def renew(b, pred, share=1., seed=0, tints=None):
    """Turns whole pieces (stones, boards, slates) into newer ones. pred(centres) -> bool per piece, asked for the centre of each connected part."""
    r = np.random.default_rng(seed); tints = tints or NEW; count = 0
    for k, (V_, F, M) in enumerate(zip(b.V, b.F, b.M)):
        if not len(F): continue
        m = b.mats[int(M[0])]
        if m not in tints: continue
        f = F - F[F >= 0].min(); q = np.where(f < 0, f[:, :1], f); lab = np.arange(len(V_))
        while True:
            l = lab[q].min(1); new = lab.copy(); [np.minimum.at(new, q[:, j], l) for j in range(4)]
            if (new == lab).all(): break
            lab = new
        fl = lab[q[:, 0]]; ids, inv = np.unique(fl, return_inverse=True); c = np.zeros((len(ids), 3)); n = np.bincount(inv); np.add.at(c, inv, V_[q].mean(1)); c /= n[:, None]; hit = pred(c) & (r.random(len(ids)) < share)
        if hit.any():
            t = tints[m]
            if t not in b.mats: b.mats.append(t)
            M2 = M.copy(); M2[hit[inv]] = b.mats.index(t); b.M[k] = M2; count += int(hit.sum())
    return count
box = lambda x0=-9, x1=9, y0=-9, y1=9, z0=-9, z1=9: (lambda c: (c[:, 0] > x0) & (c[:, 0] < x1) & (c[:, 1] > y0) & (c[:, 1] < y1) & (c[:, 2] > z0) & (c[:, 2] < z1))

# ---------------------------------------------------------------- 2727 window wall with two old sashes
def two_sash(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); H = WH; A, B2 = (.14, 1.06, .92, 2.12), (1.26, 1.80, .70, 2.30); w0, w1 = -TW + .004, -.0375
    T(b, .0006, 1.9994, -.004, .120, w0, w1 - .001, TIMBER, s("si"), "u", r=.007, grime=.75, moss=.05); T(b, .0006, 1.9994, H - .15, H, w0 - .003, w1 - .001, TIMBER, s("pl"), "u", r=.007)
    for x0, x1, m in ((.0008, .070, TIMBER), (1.930, 1.9992, TIMBER), (1.115, 1.205, TIMBER_NEW)): T(b, x0, x1, .118, H - .148, w0 + .004, w1 - .002, m, s("st", x0), "v", r=.006, checks=0 if m is TIMBER_NEW else 1)
    for (x0, x1, z0, z1), m in ((A, TIMBER), (B2, TIMBER_NEW)): xa, xc = (.069, 1.116) if x0 < 1 else (1.204, 1.931); T(b, xa, xc, z1, z1 + .13, w0 + .006, w1 - .003, m, s("hd", x0), "u", r=.006); T(b, xa, xc, z0 - .10, z0, w0 + .006, w1 - .003, m, s("sl", x0), "u", r=.006); [T(b, a, c, z0 - .001, z1 + .001, w0 + .008, w1 - .004, m, s("jb", a), "v", r=.005, checks=0) for a, c in ((x0 - .055, x0), (x1, x1 + .055))]; T(b, (x0 + x1) / 2 - .04, (x0 + x1) / 2 + .04, .118, z0 - .098, w0 + .008, w1 - .005, m, s("cr", x0), "v", r=.005, checks=0)
    holes = [(A[0] - .004, A[1] + .004, A[2] - .002, A[3] + .002), (B2[0] - .004, B2[1] + .004, B2[2] - .002, B2[3] + .002)]; r = np.random.default_rng(seed); vs = [0.] + list(np.cumsum(split_len(H, .15, .21, r)))
    for j, (a, c) in enumerate(zip(vs[:-1], vs[1:])):        # horizontal boards of many ages, cut round the two openings
        zz = [(a, c)]; pts = sorted({a, c} | {q for h in holes for q in h[2:] if a + .012 < q < c - .012})
        for d, e in zip(pts[:-1], pts[1:]):
            us = [(.0008, 1.9992)]
            for h in holes:
                if h[2] < (d + e) / 2 < h[3]: us = [q for p in us for q in (((p[0], h[0]), (h[1], p[1])) if p[0] < h[0] and p[1] > h[1] else (p,)) if q[1] - q[0] > .01]
            for i, (p, q) in enumerate(us): cutx = 1.16 if q - p > 1.6 and j % 2 else None; [T(b, x0 + .0006, x1 - .0006, d + .001, e - .001, -.036, -.012 - r.uniform(0, .002), (P_CREAM, TIMBER, P_CREAM, TIMBER_NEW, P_SAGE)[(j * 2 + i + k * 3) % 5], s("bd", j, d, i, k), "u", r=.004, checks=0, wear=.006) for k, (x0, x1) in enumerate([(p, q)] if cutx is None else [(p, cutx), (cutx, q)])]
    wsash(b, FR, *A, 3, 3, s("wa"), P_DEEP, -.085, -.010, .055, True, True); wsash(b, FR, *B2, 2, 5, s("wb"), P_RED, -.085, -.010, .045, True, True, ((1, 1),)); U = np.linspace(1.26 + .045, 1.80 - .045, 3); V2 = np.linspace(.70 + .045, 2.30 - .045, 6); T(b, U[1] + .004, U[2] - .004, V2[1] + .004, V2[2] - .004, -.053, -.044, TIMBER_NEW, s("pn"), "u", r=.001, checks=0, grime=.3)       # one pane replaced by a board
    for (x0, x1, z0, z1), m in ((A, TIMBER), (B2, P_CREAM)): [T(b, *q, -.014, .016, m, s("ar", x0, i), g, r=.005, checks=0, wear=.005) for i, (q, g) in enumerate((((x0 - .080, x0 - .003, z0 - .034, z1 + .002), "v"), ((x1 + .003, x1 + .080, z0 - .034, z1 + .002), "v"), ((x0 - .095, x1 + .095, z1 + .001, z1 + .092), "u")))]; bx(b, FR, x0 - .10, x1 + .10, z1 + .0905, z1 + .094, -.012, .034, LEAD, 5, r=0)
    ctx.hbox(0, 2, 0, TW, 0, .70); ctx.hbox(0, 2, 0, TW, 2.30, 3.); [ctx.hbox(a, c, 0, TW, .70, 2.30) for a, c in ((0, .14), (1.06, 1.26), (1.80, 2.))]; ctx.hbox(.14, 1.06, 0, TW, .70, .92); ctx.hbox(.14, 1.06, 0, TW, 2.12, 2.30); [ctx.hbox(q[0], q[1], .03, .09, q[2], q[3]) for q in (A, B2)]
    return done(ctx, module=(2., 0, 3.), pivot=WPIV, connections=WC, view=dict(az=-60), close=dict(at=(1.15, 0, 1.4), az=-60, pitch=6, dist=1.9), notes="Window wall made with what was at hand: two old sashes of different size, colour and height, one pane replaced by a board, wall boards of several ages and colours. Glazed and closed as one piece: it does not take the standard frame, unlike WindowWall_2m. Frame line, height and ends match the kit. The glass uses M_BM_HallGlass.")

# ---------------------------------------------------------------- 2728 former cart door, closed down to a doorway
def cart_door(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); x0, x1 = .17, 1.83; zl = 2.52; zs = list(np.linspace(0, zl, 10)); r = np.random.default_rng(seed)
    for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])):        # old stone jambs of the cart entrance
        for p, q in ((.001, x0), (x1, 1.999)): bx(b, FR, p + .001, q - .001, a + .002, c - .002, -ST + .001, -.002, LIME, s("jq", j, p), hewn=True, r=.020, amp=.006, chips=.02, moss=.16 * (a < .5) + .03, wet=.15 * (a < .4))
    T(b, .02, 1.98, zl + .001, zl + .235, -.285, .010, TIMBER, s("li"), "u", r=.016, wear=.012, checks=5, step=.3, grime=.6); rough_course(b, FR, .001, 1.999, zl + .236, 2.852, -ST * .5, -.001, s("h0"), .24, .46); rough_course(b, back(ST), -1.999, -.001, zl + .236, 2.852, -ST * .5 + .004, -.001, s("h1"), .24, .46)
    for y0, y1 in ((.012, .130), (.170, .288)): T(b, .0008, 1.9992, 2.853, WH, -y1, -y0, TIMBER, s("wp", y0), "u", r=.010, checks=2)
    fr = yf(.045); bx(b, FR, x0, x1, zl - .001, zl + .02, -.27, -.04, GRIT, 3, r=0)
    # infill: brick on the left, boards on the right, a new head above the smaller door
    n = 29; [brick_row(b, fr, x0 + .003, .352, i * .0775, -.055, -.002, s("bl", i), n=1, h=.0675, L=.17 if i % 2 else .115, mat=BRICKFACE if i < 17 else BRICK_NEW) for i in range(n)]; [brick_row(b, back(.150), -.352, -x0 - .003, i * .0775, -.05, -.002, s("bm", i), n=1, h=.0675, L=.17 if i % 2 else .115) for i in range(n)]; bx(b, fr, x0 + .01, .345, .0, 2.24, -.10, -.012, GRIT, 3, r=0, grime=.7)
    for p, q in ((.3525, .4395), (1.5605, 1.645)): T(b, p, q, .0, 2.330, -.125, .006, TIMBER_NEW if p > 1 else TIMBER, s("po", p), "v", fr, r=.006, checks=0 if p > 1 else 2)
    T(b, x0 + .003, x1 - .003, 2.240, 2.350, -.126, .010, TIMBER, s("hd"), "u", fr, r=.007, checks=2); boards(b, fr, 1.6455, x1 - .003, .002, 2.239, -.040, -.016, "v", s("bd"), .08, .10); T(b, 1.6455, x1 - .003, .85, .95, -.090, -.041, TIMBER, s("bg"), "u", fr, r=.005)
    boards(b, fr, x0 + .003, x1 - .003, 2.3505, zl - .001, -.05, -.022, "u", s("tb"), .15, .20, mat=TIMBER); [T(b, x - .022, x + .022, 2.3505, zl - .001, -.0225, -.004, TIMBER, s("tc", x), "v", fr, r=.004, checks=0) for x in (.55, 1.0, 1.45)]
    for p, q in ((.4395, .452), (1.548, 1.5605)): T(b, p, q, .0, 2.2395, -.122, .003, TIMBER, s("jl", p), "v", fr, r=.003, checks=0)
    bx(b, FR, x0 + .002, x1 - .002, -.134, -.0295, -ST + .03, .035, LIME, s("thr"), hewn=True, r=.022, amp=.005, chips=.018, moss=.08, wet=.15); bx(b, FL, 0.001, x0, .022, ST - .022, -.134, -.0295, LIME, s("t0"), hewn=True, r=.01, amp=.004, chips=.01, moss=.1); bx(b, FL, x1, 1.999, .022, ST - .022, -.134, -.0295, LIME, s("t1"), hewn=True, r=.01, amp=.004, chips=.01, moss=.1)
    for z in (.42, 1.95): lathe(b, [(0, 0), (.016, 0), (.016, .055), (.010, .062), (0, .062)], (.12, -.052, z), UP, 12, IRON, s("pt", z)); T(b, .085, .155, z - .030, z + .004, -.05, .070, IRON, s("pu", z), "w", r=.003, checks=0)                                                          # pintles of the vanished cart doors
    ctx.hbox(0, .44, 0, ST, 0, 3.); ctx.hbox(1.56, 2, 0, ST, 0, 3.); ctx.hbox(.44, 1.56, 0, ST, 2.24, 3.); ctx.hbox(x0, x1, -.03, ST, -.134, -.0295); return done(ctx, module=(2., 0, 3.), pivot=WPIV, connections=WC + [("door", (1., .045, 0), (0, 1, 0)), ("hinge", (.452, .062, .006), (0, 0, 1))], view=dict(az=-60, ground_z=-.02), close=dict(at=(.55, 0, 1.2), az=-58, pitch=6, dist=2.2), notes="Former cart entrance in a stone wall, 1.66 m wide, closed down to a doorway of the standard 1.12 x 2.24 m: brick on one side, boards on the other, a boarded panel under the old lintel. The pintles of the cart doors are still in the jamb; the old sill lies 3 cm below the floor. 0.30 m thick, size and joints of StoneWall_2m and DoorwayWall_2m. Takes DoorwayWall_PatchedLeaf, or the frame and leaf of ORRA-0041 set 4.5 cm back.")
def patched_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); w_, H = 1.090, 2.215; xm = .60
    for k, (a, c, m) in enumerate(((.0, .15, P_DEEP), (.15, .30, P_DEEP), (.30, .45, P_DEEP), (.45, xm, P_DEEP))): T(b, a + .0008, c - .0008, .0, H, -.022, .006, m, s("a", k), "v", r=.004, wear=.007, checks=0)
    f = FR; T(b, xm + .001, xm + .080, .0, H, -.024, .008, HRED, s("s0"), "v", r=.004, wear=.006, checks=0); T(b, w_ - .085, w_, .0, H, -.024, .008, HRED, s("s1"), "v", r=.004, wear=.006, checks=0)                                                      # right part cut from a panelled door
    for z0, z1 in ((.0, .20), (.88, 1.02), (1.46, 1.56), (H - .12, H)): T(b, xm + .079, w_ - .084, z0, z1, -.023, .0072, HRED, s("r", z0), "u", r=.003, wear=.005, checks=0)
    for z0, z1 in ((.195, .885), (1.015, 1.465), (1.555, H - .115)): T(b, xm + .076, w_ - .081, z0, z1, -.014, -.004, HRED if z0 != 1.015 else TIMBER_NEW, s("p", z0), "v", r=.001, checks=0, wear=.004)
    for z in (.36, 1.24, 1.98): T(b, .03, w_ - .03, z - .062, z + .062, -.052, -.0215, TIMBER_NEW if z == 1.24 else TIMBER, s("l", z), "u", r=.006, checks=0); [nail(b, W(x, z + dz, .006), (0, -1, 0), .007, s("n", z, x, dz)) for x in (.075, .225, .375, .525) for dz in (-.03, .03)]
    for z in (.36, 1.98): strap_hinge(b, FR, .0, z, .70, .0062, s("h", z), .012, .042, 1, 5)
    patch(b, FR, .32, .56, .06, .27, .0062, s("cu"), COPPER); T(b, xm - .014, xm + .016, .02, H - .02, .0078, .016, TIMBER_NEW, s("cv"), "v", r=.003, checks=0); ring(b, W(.985, 1.06, .030), .046, .0075, (0, 1, .15), IRON, s("rg"), 20, 7); lathe(b, [(0, 0), (.026, 0), (.026, .008), (.012, .014), (.011, .028), (0, .028)], W(.985, 1.105, .0068), (0, -1, 0), 12, IRON, s("rb")); T(b, 1.0, 1.052, .86, .985, .0070, .0105, IRON, s("lk"), "v", r=.002, checks=0)
    ctx.hbox(0, w_, -.008, .052, 0, H); return done(ctx, module=None, pivot="hinge line on the left, lower edge; the leaf runs along +X when closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.02), close=dict(at=(.6, 0, 1.0), az=-60, pitch=4, dist=1.8), notes="Door leaf put together from a boarded and a panelled door, 1.09 x 2.22 m, on three ledges; copper over the worn corner. Opens outwards by 0 to -100 degrees (Blender angle; positive in Unreal), or inwards by 0 to 90 degrees when no frame stops it.")

# ---------------------------------------------------------------- 2729 gable with a strapped rafter
def strapped_gable(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); fs = (np.zeros(3), FR[1] @ np.stack([(CS, SN, 0), (-SN, CS, 0), (0, 0, 1.)], 1)); top = lambda x: .75 * x - .012; xs = np.r_[.10, .10 + np.cumsum(split_len(1.899, .16, .22, r))]; xs[-1] = 1.9992
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])):        # upright boards, some renewed, one short and pieced
        nw = k in (3, 7); a, c = a + .0008, c - .0008; m = TIMBER_NEW if nw else TIMBER
        if k == 5: zj = .52; prism(b, ccw([(a, -.082), (c, -.082), (c, zj), (a, zj)]), mv(FR, w=-.0195), .0175, TIMBER_NEW, s("b0", k), math.pi / 2, grime=.3); prism(b, ccw([(a, zj + .002), (c, zj + .002), (c, top(c)), (a, top(a))]), mv(FR, w=-.0195), .0175, TIMBER, s("b1", k), math.pi / 2, grime=.6)
        else: prism(b, ccw([(a, -.082), (c, -.082), (c, top(c)), (a, max(top(a), -.02))]), mv(FR, w=-.0195 - .0015 * (k % 2)), .0165, m, s("bd", k), math.pi / 2, grime=.3 if nw else .6)
    for k, x in enumerate(xs[1:-1]): a, c = x - .025, x + .025; prism(b, ccw([(a, -.075 + .008 * (k % 3)), (c, -.075 + .008 * (k % 3)), (c, top(c)), (a, top(a))]), mv(FR, w=.006), .0285, TIMBER_NEW if k in (2, 8) else TIMBER, s("bt", k), math.pi / 2, grime=.55)
    a, c = xs[-2] + .026, 1.9992; [nail(b, W(x, z, .0055), (0, -1, 0), .007, s("nl", x, z)) for x in xs[1:-1] for z in (.05, max(.10, top(x) - .20))]
    patch(b, FR, xs[8] + .032, xs[9] - .030, .50, .74, -.0190, s("cp"), COPPER)
    prism(b, [(.05, -.004), (1.9992, -.004), (1.9992, .118), (.205, .118)], mv(FR, w=-.037), TW - .042, TIMBER, s("sill"), grime=.7); ts(b, P3(fs, .215, -.067, -.092), P3(fs, 1.40, -.067, -.092), .108, .118, TIMBER, s("ra"), up=tuple(fs[1][:, 1]), r=.007, checks=5); ts(b, P3(fs, 1.408, -.067, -.092), P3(fs, 2.44, -.067, -.092), .108, .118, TIMBER, s("rb"), up=tuple(fs[1][:, 1]), r=.007, checks=2)      # broken rafter
    g = (P3(fs, 0, 0, -.1465), np.stack([-fs[1][:, 0], fs[1][:, 1], -fs[1][:, 2]], 1)); T(b, -1.96, -.90, -.128, -.008, .0, .044, TIMBER_NEW, s("sis"), "u", g, r=.005, checks=0, grime=.3); [bolt(b, P3(g, -u, -.067, .0438), g[1][:, 2], .015, s("sb", u)) for u in (1.02, 1.26, 1.58, 1.84)]          # new timber bolted beside it, inside
    for u in (1.13, 1.71): [T(b, -u - .024, -u + .024, *q, IRON, s("cl", u, i), "v", g, r=.002, checks=0) for i, q in enumerate(((-.140, -.002, .0436, .0506), (-.1405, -.1330, -.112, .0500)))]
    T(b, .04, 2.496, -.128, -.004, -.0150, .030, TIMBER, s("fz"), "u", fs, r=.006, checks=3, wear=.006); strap(b, fs, 1.05, 1.62, -.092, -.040, .030, s("fst"), 5); [T(b, x - .045, x + .045, .117, .75 * x - .165, -TW + .012, -.036, TIMBER, s("stu", x), "v", r=.006) for x in (1.05, 1.95)]
    ctx.hulls.append([(x, y, z) for y in (0, TW) for x, z in ((.02, 0), (2, 0), (2, 1.5))]); return done(ctx, module=(2., 0, 1.5), pivot="outer wall face, lower left corner, on the wall head", connections=[("eave", (0, 0, 0), (-1, 0, 0)), ("ridge", (2, 0, 1.5), (1, 0, 0)), edge("foot", (1, 0, 0))], view=dict(az=-60, ground_z=-1.), close=dict(at=(1.45, 0, .62), az=-62, pitch=6, dist=1.6), notes="Left half of a gable whose rafter had broken: a new timber is bolted and clamped beside it (seen from inside), an iron strap holds the verge board outside, some boards are new or pieced, one hole lies under copper. The right half is the same piece mirrored (scale X = -1). Size, slope and foot of GablePanel_2m.")

# ---------------------------------------------------------------- 2730 corner that carts have hit
def guard_corner(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = FD; H = WH; zt = 1.05; frame2(b, DG, H, s("f"), f=FD, mids=(DG / 2 - .62, DG / 2 + .62), girt=1.42, knees=False); r = np.random.default_rng(seed)
    for c, th in (((2.0325, .0785), math.radians(67.5)), ((.0785, 2.0325), math.radians(22.5))): q = np.array([math.cos(th), math.sin(th), 0]); tim(b, (WH + .004, .205, .215), (*c, WH / 2 - .002), np.stack([(0, 0, 1.), np.cross(q, (0, 0, 1.)), q], 1), TIMBER, s("po", th), r=.012, wear=.007, checks=3, step=.35, grime=.5)
    a0, a1 = .125, DG - .125; zs = [0, .235, .455, .665, .865, zt]
    for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])):        # lower part rebuilt in stone and brick
        if j in (1, 3): rough_course(b, f, a0, a1, a, c, -.120, -.006, s("st", j), .22, .40, moss=.14, wet=.12)
        else: rough_course(b, f, a0, DG / 2 - .30, a, c, -.120, -.006, s("su", j), .22, .40, moss=.14, wet=.12); rough_course(b, f, DG / 2 + .32, a1, a, c, -.120, -.006, s("sv", j), .22, .40, moss=.14, wet=.12); n = int(round((c - a) / .072)); h = (c - a) / n; [brick_row(b, f, DG / 2 - .297, DG / 2 + .317, a + i * h, -.115, -.008, s("bk", j, i), n=1, h=h - .009, L=.2 if i % 2 else .1, mat=BRICK_NEW) for i in range(n)]
    bx(b, f, a0 + .01, a1 - .01, .0, zt - .02, -.108, -.028, GRIT, 3, r=0, grime=.8); T(b, .115, DG - .115, zt, zt + .085, -.125, .022, TIMBER_NEW, s("rl"), "u", f, r=.010, checks=0, grime=.35); bx(b, f, .12, DG - .12, zt + .0845, zt + .088, -.036, .028, LEAD, 5, r=0)
    x = a0; k = 0; edges = [x]                                # old boards above with battens
    for d in split_len(a1 - a0, .15, .21, r): nw = k in (5, 6); T(b, x + .001, x + d - .001, zt + .086, H, -.036, -.013 - .0015 * (k % 2), TIMBER_NEW if nw else TIMBER, s("bd", k), "v", f, r=.004, checks=0 if nw else 2, wear=.005, fix=(1.42, 2.90)); x += d; k += 1; edges.append(x)
    [T(b, x - .025, x + .025, zt + .090, H, -.0145, .006, TIMBER, s("bt", k), "v", f, r=.004, checks=1) for k, x in enumerate(edges[1:-1])]
    for z in (1.62, 2.34): strap(b, f, .10, DG - .10, z - .026, z + .026, .0062, s("ib", z), 9)                              # iron bands round the corner
    for c, th, sg in (((2.0325, .0785), math.radians(67.5), 1), ((.0785, 2.0325), math.radians(22.5), -1)): q = np.array([math.cos(th), math.sin(th), 0]); fp = (V(*c, 0) - q * .1075, np.stack([np.cross((0, 0, 1.), -q), (0, 0, 1.), -q], 1)); T(b, -.106, .106, .03, 1.25, -.012, .006, IRON, s("sh", th), "v", fp, r=.003, checks=0, grime=.8); [bolt(b, P3(fp, u, z, .0056), -q, .011, s("sg", th, u, z)) for u in (-.075, .075) for z in (.12, .44, .78, 1.12)]                                                                       # plates on the posts
    n_ = V(-_h, -_h, 0); g_ = V(1., 1., 0) + n_ * .30; round_stone(b, g_, s("gs"))
    for i, u in enumerate((.42, 2.42)): p = P3(f, u, 0, .20); hew(b, (.34, .30, .40), p + V(0, 0, -.02), rot("z", .785 + .2 * i), LIME, s("gt", u), r=.07, amp=.016, chips=.03, moss=.2, wet=.15)
    ctx.hull(FD, 0, DG, 0, 3., -TW, .01); ctx.hbox(g_[0] - .2, g_[0] + .2, g_[1] - .2, g_[1] + .2, -.3, .72); return done(ctx, module=(2., 2., 3.), pivot="grid point of the outer corner that is cut off, floor level", connections=[("side_x", (2., 0, 0), (1, 0, 0)), ("side_y", (0, 2., 0), (0, 1, 0)), edge("foot", (1, 1, 0)), edge("head", (1, 1, 3.))], view=dict(az=-100), close=dict(at=(.95, .95, .65), az=-120, pitch=10, dist=2.6), notes="Cut-off corner of a narrow lane that carts have hit again and again: the lower part rebuilt in stone and brick, iron plates on both posts, two iron bands, a tall guard stone and two kerb stones in front. Diagonal, posts and joints of AngledCorner_Wall; use AngledCorner_Floor behind it. The guard stone stands 0.50 m in front of the wall, still inside the cut-off square.")
_h = math.sqrt(.5)
def round_stone(b, p, seed):
    """Guard stone: a leaning, worn cone of granite with an iron collar."""
    lathe(b, [(.165, -.35), (.185, -.10), (.180, .10), (.150, .40), (.125, .62), (.095, .72), (.050, .765), (0, .775)], p, (.06, .06, 1), 22, BASALT, seed, rfn=lambda th, rr: rr * (1 + .035 * np.sin(2 * th + 1) + .02 * np.sin(5 * th)), moss=.15, grime=.6); ring(b, V(*p) + V(.02, .02, .36), .160, .012, (.06, .06, 1), IRON, seed + 1, 26, 7)
