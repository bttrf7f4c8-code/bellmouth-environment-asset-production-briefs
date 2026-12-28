"""Rooms for a family or a shared house, ORRA-1301 to 1320: more places, more doors, more drawers, wider cloths."""
from home_base import *
from orra_flora import limb, leaves, sprigs, arc, CELL, BARK_OAK, ATLAS
from home_small import REED, BROWNL, rect_
P_BIG = [(0, 0), (.046, 0), (.046, .012), (.038, .024), (.026, .027), (.016, .017), (.007, .016), (0, .009)]
def on_face(b, q, fr): return b.merge(q.xform(np.stack([A(fr[1])[:, 0], -A(fr[1])[:, 2], A(fr[1])[:, 1]], 1), A(fr[0], float)))    # built facing -Y, set on a front
def castor(b, x, y, z1, R, seed, yaw=0.):
    """Small brass-forked castor wheel standing on the floor under the point (x, y), stem up to z1."""
    q = PBuf(); lathe(q, [(0, -.011), (R * .92, -.011), (R, -.007), (R, .007), (R * .92, .011), (0, .011)], (0, .018, R), X, 24, STOVE, seed, closed=False, grime=.6)
    for s in (-1, 1): beam(q, (s * .0155, .018, R - .004), (s * .0155, .002, 2 * R + .008), .004, .020, IRON, key_seed(seed, s), up=Y, **IK)
    rod(q, (-.018, .018, R), (.018, .018, R), .0045, IRON, seed, 10); beam(q, (-.018, .001, 2 * R + .008), (.018, .001, 2 * R + .008), .024, .005, IRON, seed + 3, **IK); rod(q, (0, 0, 2 * R + .006), (0, 0, z1), .0075, IRON, seed + 4, 12); return b.merge(q.xform(rot("z", yaw), A([x, y, 0.])))
def cushion(b, c, L, W, H, seed, mat, cord=None, M=None, power=4.6, puff=.012, tufts=None, r=.0052):
    """Stuffed cushion with a corded seam all round; c = centre of the underside, M turns it about that point."""
    q = PBuf(); pillow_body(q, (0, 0, H / 2), L, W, H, seed, mat, power=power, puff=puff, wrinkle=.004); a = np.arange(72) * 2 * np.pi / 72; E = superell(L / 2 + .001, W / 2 + .001, power, 72); tube(q, np.c_[E, 0 * a + H / 2 + .0015 * np.sin(5 * a)], r, cord or FLAX, 7, seed + 1, closed=True)
    for i, (x, y) in enumerate(tufts or []): rnd(q, [(0, 0), (.012, 0), (.013, .003), (.009, .007), (0, .008)], (x, y, H - .010), cord or FLAX, key_seed(seed, "t", i), 14)
    return b.merge(q.xform(np.eye(3) if M is None else M, A(c, float)))
def grid_sheet(b, fn, us, vs, mat, seed, t=.004, **k): return sheet(b, A([[fn(u, v) for v in vs] for u in us]), mat, seed, t, **k)

# ---------------------------------------------------------------- 1301 bunk bed
BB = dict(L=2.00, W=.92, z0=.34, z1=1.30, H=1.78)
@lean(.65)
def bunk_bed(seed):
    b = PBuf(); L, W, H = BB["L"], BB["W"], BB["H"]; hx, hy = L / 2, W / 2; s = lambda *k: key_seed(seed, *k); K = {**OK, "r": .009}
    for x in (-hx + .035, hx - .035):
        for y in (-hy + .035, hy - .035): beam(b, (x, y, 0), (x, y, H), .070, .070, OILED, s("p", x, y), up=X, **K); rnd(b, [(0, 0), (.030, 0), (.031, .010), (.018, .020), (.033, .042), (.033, .058), (.020, .076), (0, .082)], (x, y, H - .002), OILED, s("f", x, y), 22)
    for x in (-hx + .035, hx - .035):
        for z0, z1 in ((.16, .78), (1.08, 1.70)):                                                    # panelled ends for both berths
            for z in (z0 + .05, z1 - .05): beam(b, (x, -hy + .065, z), (x, hy - .065, z), .030, .100, GREEN, s("er", x, z), **CK)
            n = 5; [beam(b, (x, y, z0 + .09), (x, y, z1 - .09), .020, .094, GREEN, s("es", x, z0, i), up=X, **{**CK, "r": .004}) for i, y in enumerate(np.linspace(-hy + .145, hy - .145, n))]
    for i, z in enumerate((BB["z0"], BB["z1"])):
        for y in (-hy + .030, hy - .030): beam(b, (-hx + .065, y, z - .055), (hx - .065, y, z - .055), .034, .150, OILED, s("sr", i, y), **K)
        [beam(b, (-hx + .068, y, z - .070), (hx - .068, y, z - .070), .022, .030, OILED, s("cl", i, y), **OK) for y in (-hy + .058, hy - .058)]; [beam(b, (x, -hy + .048, z - .046), (x, hy - .048, z - .046), .090, .018, OILED, s("sl", i, j), **OK) for j, x in enumerate(np.linspace(-hx + .15, hx - .15, 11))]
    xg = .44; zt = 1.62; [beam(b, (-hx + .068, -hy + .030, z), (xg, -hy + .030, z), .026, .055, OILED, s("g", z), **OK) for z in (1.46, zt)]; beam(b, (xg, -hy + .030, 1.30), (xg, -hy + .030, zt + .045), .046, .040, OILED, s("gp"), up=X, **OK)          # guard rail, open at the ladder
    [beam(b, (-hx + .068, hy - .030, z), (hx - .068, hy - .030, z), .026, .090, OILED, s("wr", z), **OK) for z in (.62, 1.58)]
    for x in (xg + .045, hx - .092): beam(b, (x, -hy - .012, .004), (x, -hy - .012, 1.66), .042, .034, OILED, s("ld", x), up=X, **OK)
    [beam(b, (xg + .050, -hy - .014, z), (hx - .096, -hy - .014, z), .052, .024, OILED, s("rg", z), **OK) for z in (.30, .56, .82, 1.08, 1.34)]; [bolt(b, (x, -hy - .034, z), -Y, .008, s("lb", x, z)) for x in (xg + .045, hx - .092) for z in (.24, 1.22)]
    beam(b, (-.55, hy - .085, .80), (.45, hy - .085, .80), .075, .018, OILED, s("sh"), **OK); beam(b, (-.55, hy - .120, .818), (.45, hy - .120, .818), .008, .030, OILED, s("sl2"), **OK); [beam(b, (x, hy - .0545, .585), (x, hy - .0545, .792), .024, .034, OILED, s("sb", x), up=X, **OK) for x in (-.45, .35)]
    glyph(b, "wave", A([-hx + .040 - .0155 - .010, 0, 1.41]), .10, seed, OILED, out=(-1, 0, 0)); H_ = [box_hull(-hx, hx, -hy, hy, z - .13, z - .036) for z in (BB["z0"], BB["z1"])] + [box_hull(x - .04, x + .04, -hy, hy, 0, H) for x in (-hx + .035, hx - .035)] + [box_hull(-hx, xg + .03, -hy, -hy + .06, 1.42, 1.66), box_hull(xg + .02, hx - .07, -hy - .04, -hy + .01, 0, 1.36)]
    return res(b, H_, pivot="centre at floor level; the ladder is on -Y (Unreal: +Y), the wall side on +Y", connections=[("lower bedding", (0, 0, BB["z0"] - .036), (0, 0, 1)), ("upper bedding", (0, 0, BB["z1"] - .036), (0, 0, 1))], view=dict(HV, az=-122, eye=1.5, fill=.86), close=dict(at=(.35, -.5, 1.35), dist=1.25, az=-118, pitch=8), notes="Bunk bed for two, 2.00 x 0.96 m, 1.86 m high: slatted green ends, guard rail, fixed ladder, a small shelf by the lower berth. The bedding is one separate mesh that is placed twice.")
@lean(.7)
def bunk_bedding(seed):
    b = PBuf(); hx, hy = .925, .385; pillow_body(b, (0, 0, .060), 2 * hx, 2 * hy, .12, seed, STRIPE, power=9., puff=.006); bed_cover(b, hx, hy, .122, .070, seed, WOOL, -.38, foot=False, r=.036, amp=.003, puff=.003, nx=42, ny=28); G = A([[(x + .006 * math.sin(y * 13), y, .152 + .010 * math.sin(i * .62) + .003 * math.sin(y * 9 + i)) for y in np.linspace(-hy + .008, hy - .008, 22)] for i, x in enumerate(np.linspace(-.36, -.54, 6))]); sheet(b, G, FLAX, seed + 2, .013)
    pillow_body(b, (-.70, 0, .182), .38, .60, .12, seed + 3, SLATEL, power=2.6, puff=.006, wrinkle=.006); return res(b, [box_hull(-hx, hx, -hy, hy, 0, .14)], pivot="centre of the underside; the pillow is on -X", view=dict(HV, eye=1.2), close=dict(at=(-.4, -.2, .14), dist=1.0, az=-112, pitch=24), notes="Mattress, lozenge blanket with a linen edge and one slate pillow, 1.85 x 0.77 m; used for both berths of the bunk bed.")

# ---------------------------------------------------------------- 1302 family bed with curtains
FB = dict(L=2.16, W=1.86, zp=.40, H=2.12)
@lean(.55)
def family_bed(seed):
    b = PBuf(); L, W, zp, H = FB["L"], FB["W"], FB["zp"], FB["H"]; hx, hy = L / 2, W / 2; s = lambda *k: key_seed(seed, *k); ps = [(x, y) for x in (-hx + .045, hx - .045) for y in (-hy + .045, hy - .045)]
    for x, y in ps:
        beam(b, (x, y, 0), (x, y, .62), .090, .090, OILED, s("p", x, y), up=X, **{**OK, "r": .010}); h = H - .62; lathe(b, [(.0, 0), (.040, 0), (.044, .012), (.030, .035), (.046, .075), (.050, .110), (.036, .160), (.027, .185), (.034, .200), (.034, .215), (.027, .230), (.0315, .42), (.0325, .70), (.027, h - .20), (.033, h - .185), (.033, h - .170), (.024, h - .155), (.026, h - .06), (.034, h - .045), (.034, h), (0, h)], (x, y, .618), Z, 26, OILED, s("t", x, y), closed=False, along=True, grime=.35)
        rnd(b, [(0, 0), (.030, 0), (.034, .008), (.018, .020), (.034, .048), (.038, .070), (.026, .098), (0, .108)], (x, y, H + .038), OILED, s("f", x, y), 24)
    for y in (-hy + .045, hy - .045): beam(b, (-hx + .02, y, H + .018), (hx - .02, y, H + .018), .050, .040, OILED, s("tr", y), **OK); beam(b, (-hx + .085, y, zp - .075), (hx - .085, y, zp - .075), .040, .190, OILED, s("sr", y), **OK)
    for x in (-hx + .045, hx - .045): beam(b, (x, -hy + .02, H + .018), (x, hy - .02, H + .018), .050, .036, OILED, s("te", x), **OK); beam(b, (x, -hy + .085, zp - .075), (x, hy - .085, zp - .075), .040, .190, OILED, s("er", x), **OK)
    [beam(b, (x, -hy + .062, zp - .030), (x, hy - .062, zp - .030), .105, .020, OILED, s("sl", i), **OK) for i, x in enumerate(np.linspace(-hx + .16, hx - .16, 13))]
    for x, h, sg in ((-hx + .045, 1.20, 1), (hx - .045, .76, -1)):                                      # panelled ends with a curved top
        fr = face((x + sg * .016, 0, 0), (sg, 0, 0)); beam(b, (x, -hy + .086, zp + .06), (x, hy - .086, zp + .06), .034, .100, OILED, s("hb", x), **OK); n = 4; w = (W - .172) / n; y0 = -hy + .086; zt = h - .14
        for i in range(n + 1): y = np.clip(y0 + i * w, y0 + .04, -y0 - .04); beam(b, (x, y, zp + .10), (x, y, zt), .032, .075, OILED, s("hm", x, i), up=X, **OK)
        prism(b, [(y0, zp + .08), (-y0, zp + .08), (-y0, zt), (y0, zt)], (A([x + sg * .006, 0, 0]), fr[1]), .012, OILED, s("hp", x), uvang=np.pi / 2); u = np.linspace(y0, -y0, 25); top = lambda q: h - .035 + (.10 if h > 1 else .05) * (.5 + .5 * np.cos(q / y0 * np.pi)); P = [(q, zt - .02) for q in (u[-1], u[0])]; prism(b, P + [(q, top(q)) for q in u], (fr[0], fr[1]), .032, OILED, s("ht", x)); tube(b, np.stack([0 * u + x, u * sg * 1., top(u) + .002], 1), .022, OILED, 12, s("hc", x))
    for sg in (-1, 1):                                                                                # curtains gathered to the head posts, on a brass rod under the top rail
        y = sg * (hy - .045); rod(b, (-hx + .07, y, H - .040), (hx - .07, y, H - .040), .0065, BRASS, s("rd", sg), 12); q = PBuf(); tied(q, -hx + .085, -hx + .70, -hx + .130, H - .055, .055, .52, 0, s("cu", sg), SAGEL, .15, .34, 8, .0042, .030, 9.); b.merge(q.xform(np.eye(3), A([0, y, 0]))); a = np.arange(28) * 2 * np.pi / 28; zc = H - .055 - (H - .11) * .52
        tube(b, np.stack([-hx + .092 + .118 * np.cos(a), y + .064 * np.sin(a), zc + .016 * np.cos(a)], 1), .0085, ROPE, 7, s("tb", sg), closed=True); tassel(b, (-hx + .165, y + sg * .068, zc - .004), .15, s("ts", sg), ROPE)
        for i, x in enumerate(np.linspace(-hx + .095, -hx + .690, 9)): loop(b, (x, y, H - .046), .0125, .0020, X, BRASS, s("rg", sg, i), 16, 6)
    m = 150; run = [(-hx + .02, -hy + .012), (hx - .012, -hy + .012), (hx - .012, hy - .012), (-hx + .02, hy - .012)]; run = A(run); ln = np.r_[0, np.cumsum(np.linalg.norm(np.diff(run, axis=0), axis=1))]; t = np.linspace(0, ln[-1], 261); xy = np.stack([np.interp(t, ln, run[:, k]) for k in (0, 1)], 1); xy = np.stack([np.convolve(np.pad(xy[:, k], 3, mode="edge"), np.ones(7) / 7, "valid") for k in (0, 1)], 1); d = nrm_rows(np.c_[np.gradient(xy, axis=0), 0 * t])[:, :2]; o = np.stack([d[:, 1], -d[:, 0]], 1); sc = np.abs(np.sin(t * np.pi / .205))
    G = np.stack([np.stack([xy[:, 0] + o[:, 0] * (.004 + q * (.014 + .010 * np.sin(t * 62))), xy[:, 1] + o[:, 1] * (.004 + q * (.014 + .010 * np.sin(t * 62))), H + .030 - q * (.135 + .055 * sc ** .8)], 1) for q in np.linspace(0, 1, 7)], 1); sheet(b, G[:, ::-1], SAGEL, s("va"), .0036); tube(b, G[:, -1] - A([0, 0, .001]), .0042, OCHL, 6, s("vh"))
    hs = [box_hull(-hx, hx, -hy, hy, .20, zp)] + [box_hull(x - .05, x + .05, y - .05, y + .05, 0, H) for x, y in ps] + [box_hull(-hx, -hx + .09, -hy, hy, zp, 1.20), box_hull(hx - .09, hx, -hy, hy, zp, .74), box_hull(-hx, hx, -hy, hy, H - .10, H + .05)]
    return res(b, hs, pivot="centre at floor level; the head end is on -X", connections=[("bedding", (0, 0, zp - .020), (0, 0, 1))], view=dict(HV, az=-52, eye=1.6, fill=.88), close=dict(at=(-.85, -.75, 1.1), dist=1.35, az=-60, pitch=6), notes="Wide bed for parents and a small child, 2.16 x 1.86 m, with four turned posts 2.27 m high, a scalloped cloth border and sage curtains tied to the head posts. The curtains are part of the mesh and do not move. The bedding is a separate mesh.")
@lean(.6)
def family_bedding(seed):
    b = PBuf(); hx, hy = .975, .815; pillow_body(b, (0, 0, .10), 2 * hx, 2 * hy, .20, seed, STRIPE, power=9., puff=.006); bed_cover(b, hx, hy, .202, .150, seed, QUILT, -.42, foot=False, r=.048, amp=.004, nx=52, ny=60); G = A([[(x + .008 * math.sin(y * 9), y, .234 + .013 * math.sin(i * .62) + .003 * math.sin(y * 9 + i)) for y in np.linspace(-hy + .010, hy - .010, 44)] for i, x in enumerate(np.linspace(-.40, -.62, 7))]); sheet(b, G, FLAX, seed + 2, .016)
    for k, (y, m) in enumerate(((-.43, FLAX), (.30, FLAX))): pillow_body(b, (-.760, y, .272), .44, .68, .14, seed + 3 + k, m, power=2.6, puff=.006, wrinkle=.006)
    pillow_body(b, (-.590, -.06, .335), .28, .40, .11, seed + 7, OCHL, power=2.4, puff=.005, wrinkle=.006); q = PBuf(); folded(q, (0, 0, 0), .50, 1.20, .085, 3, seed + 8, CHECK); b.merge(q.xform(rot("z", .04), A([.62, .02, .216]))); return res(b, [box_hull(-hx, hx, -hy, hy, 0, .22)], pivot="centre of the underside; the pillows are on -X", view=dict(HV, eye=1.5), close=dict(at=(-.5, -.4, .22), dist=1.35, az=-112, pitch=26), notes="Mattress, wide patchwork quilt, two large pillows, a small ochre one and a folded check blanket at the foot, 1.95 x 1.63 m, for the family bed.")

# ---------------------------------------------------------------- 1303 rack of rolled mats
@lean(.5)
def mat_rack(seed):
    b = PBuf(); W, H, D = .98, 1.42, .34; s = lambda *k: key_seed(seed, *k); xs = (-.34, .34)
    for x in xs: beam(b, (x, 0, .052), (x, 0, H), .055, .050, OILED, s("p", x), up=X, **OK); [beam(b, (x, -.205, .040), (x, .205, .040), .056, .046, OILED, s("f", x), **OK), [beam(b, (x, y - .035, .010), (x, y + .035, .010), .060, .020, OILED, s("fp", x, y), **OK) for y in (-.165, .165)]]; beam(b, (x, -.13, .070), (x, -.030, .235), .034, .034, OILED, s("bf", x), up=X, **OK); beam(b, (x, .13, .070), (x, .030, .235), .034, .034, OILED, s("bb", x), up=X, **OK); rnd(b, [(0, 0), (.022, 0), (.024, .008), (.014, .016), (.026, .034), (.020, .052), (0, .058)], (x, 0, H - .002), OILED, s("c", x), 20)
    for z in (.11, H - .06): beam(b, (xs[0] + .024, 0, z), (xs[1] - .024, 0, z), .026, .060, OILED, s("r", z), **OK)
    zs = [.255, .495, .735, .975, 1.215]; col_ = [(STRAW, CANVAS), (REED, LINEN), (STRAW, SAGEL), (REED, SLATEL), (STRAW, OCHL)]; g = np.random.default_rng(seed)
    for i, z in enumerate(zs):
        sg = -1 if i % 2 == 0 else 1
        for x in xs: arm = [(x, 0, z - .006), (x, sg * .10, z - .008), (x, sg * .170, z - .002), (x, sg * .200, z + .030), (x, sg * .205, z + .062)]; tube(b, path(s("a", i, x), arm, 0, 16), np.linspace(.0155, .0115, 16), OILED, 12, s("a", i, x))
        q = PBuf(); R = mat_roll(q, W - .04 * (i % 3), s("m", i), 3.2 + .25 * (i % 3), .016, *col_[i], .05); b.merge(q.xform(rot("z", 0 if sg < 0 else np.pi), A([g.uniform(-.02, .02), sg * (R + .034), z + .0085])))
    return res(b, [box_hull(-W / 2, W / 2, -.21, .21, .24, H - .02), box_hull(-.40, .40, -.21, .21, 0, .24)], pivot="centre at floor level; the rolls lie on both sides", view=dict(HV, az=-122, eye=1.4, fill=.86), close=dict(at=(-.3, -.1, .98), dist=.95, az=-138, pitch=8), notes="Stand with five rolled sleeping mats on curved pegs, three on one side and two on the other, 0.98 m wide and 1.48 m high. The mats have cloth edges in five colours so that everyone finds their own.")

# ---------------------------------------------------------------- 1304 crate of blankets
@lean(.65)
def blanket_crate(seed):
    b = PBuf(); L, W, H = .98, .52, .40; hx, hy = L / 2, W / 2; s = lambda *k: key_seed(seed, *k)
    for x in (-hx + .022, hx - .022):
        for y in (-hy + .022, hy - .022): beam(b, (x, y, .0), (x, y, H), .036, .036, OILED, s("p", x, y), up=X, **OK)
        for k, z in enumerate((.085, .200, .345)): beam(b, (x + math.copysign(.024, x), -hy, z), (x + math.copysign(.024, x), hy, z), .015, .085, OILED, s("e", x, z), **OK); [bolt(b, (x + math.copysign(.0315, x), y, z), X * np.sign(x), .0042, s("n", x, y, z)) for y in (-hy + .022, hy - .022)]
        tube(b, path(seed, [(x + math.copysign(.034, x), -.075, .345), (x + math.copysign(.050, x), -.060, .322), (x + math.copysign(.058, x), 0, .305), (x + math.copysign(.050, x), .060, .322), (x + math.copysign(.034, x), .075, .345)], 0, 14), .0078, ROPE, 8, s("h", x))
    for y in (-hy + .022, hy - .022): [beam(b, (-hx - .009, y + math.copysign(.026, y), z), (hx + .009, y + math.copysign(.026, y), z), .015, .085, OILED, s("sd", y, z), **OK) for z in (.085, .200, .345)]; [bolt(b, (x, y + math.copysign(.0335, y), z), Y * np.sign(y), .0042, s("m", x, y, z)) for x in (-hx + .022, hx - .022) for z in (.085, .200, .345)]
    [beam(b, (x, -hy + .03, .058), (x, hy - .03, .058), .110, .014, OILED, s("b", i), **OK) for i, x in enumerate(np.linspace(-hx + .09, hx - .09, 8))]
    z = .068; [folded(b, (-.235, .0, z + i * .108), .42, .41, .104, 3, s("l", i), m) for i, m in enumerate((CHECK, FLAX, WOOL, SAGEL))]; [folded(b, (.225, .0, z + i * .092), .43, .41, .088, 2, s("r", i), m) for i, m in enumerate((SLATEL, WOOL, CANVAS, CHECK))]; mat_ = OCHL
    P = path(seed, [(0, -.17, .4475), (0, -.255, .4470), (0, -hy - .008, .428), (0, -hy - .024, .395), (0, -hy - .026, .30), (0, -hy - .030, .16), (0, -hy - .034, .075)], 0, 24); G = A([[(p[0] + .225 + x + .006 * math.sin(i * .5 + x * 9), p[1] - .006 * math.sin(x * 40 + i * .12) * min(1, max(0, i - 8) / 8), p[2] + .003 * math.sin(x * 25) + (.010 * x if i > 15 else 0)) for i, p in enumerate(P)] for x in np.linspace(-.19, .19, 25)]); sheet(b, G[:, ::-1], mat_, s("t"), .010); fringe(b, A([G[0, -1] + A([.006, 0, 0]), G[-1, -1] - A([.006, 0, 0])]), (0, -.03, -1), .045, FLAX, s("fr"), 24, .0026)
    return res(b, [box_hull(-hx - .03, hx + .03, -hy - .035, hy + .035, 0, .48)], pivot="centre of the crate at floor level", view=dict(HV, eye=1.2, fill=.82), close=dict(at=(.1, -.2, .36), dist=.92, az=-114, pitch=20), notes="Slatted crate with rope handles and eight folded blankets in two stacks, an ochre one hanging over the front, 1.04 x 0.59 m, 0.51 m high.")

# ---------------------------------------------------------------- 1305 three floor cushions
@lean(.7)
def floor_cushions(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); z = 0.
    for i, (L, H, m, cd, a, dx, dy) in enumerate(((.78, .165, SLATEL, FLAX, .05, 0, 0), (.74, .155, CHECK, LINEN, -.14, .02, -.015), (.70, .150, OCHL, SLATEL, .22, -.015, .01))):
        M = rot("z", a) @ rot("x", (.0, .012, -.018)[i]); t = [(0, 0)] if i == 2 else None; cushion(b, (dx, dy, z), L, L * .97, H, s("c", i), m, cd, M, 5.2, .014, t, .0060); q = PBuf(); yh = -L * .97 / 2 - .004; tube(q, path(s("h", i), [(-.075, yh + .012, H / 2), (-.066, yh - .018, H / 2 + .002), (-.03, yh - .034, H / 2 - .004), (.03, yh - .034, H / 2 - .005), (.066, yh - .018, H / 2 + .002), (.075, yh + .012, H / 2)], 0, 18), .0072, LEATHER, 8, s("t", i)); b.merge(q.xform(M, A([dx, dy, z]))); z += H * .925
    return res(b, [box_hull(-.40, .40, -.40, .40, 0, .45)], pivot="centre of the pile at floor level", view=dict(HV, eye=1.0, fill=.78), close=dict(at=(0, -.3, .30), dist=.90, az=-116, pitch=18), notes="Three big floor cushions with corded seams and leather handles, piled up out of the way, 0.80 x 0.80 m, 0.45 m high. Slate, check and ochre.")

# ---------------------------------------------------------------- 1306 wardrobe with three bays
FW = dict(W=2.06, D=.58, H=2.10, xh=1.005, z0=.150, w=.640, h=1.830)
@lean(.5)
def family_wardrobe(seed):
    b = PBuf(); W, D, H = FW["W"], FW["D"], FW["H"]; hx, hy = W / 2, D / 2; s = lambda *k: key_seed(seed, *k); yf = -hy; xm = .345; z0, z1 = .15, H - .10
    for x in (-hx + .012, hx - .012): boards(b, (x, yf + .0005, .02), (x, hy, .02), Z, H - .10, s("s", x), OILED, (.13, .19), .024)
    for x in (-xm, xm): boards(b, (x, yf + .0005, z0), (x, hy - .012, z0), Z, z1 - z0, s("m", x), OILED, (.14, .20), .022)
    boards(b, (hx - .02, hy - .008, .06), (-hx + .02, hy - .008, .06), Z, H - .14, s("bk"), OILED, (.13, .20), .014); beam(b, (-hx + .02, .004, z0 - .012), (hx - .02, .004, z0 - .012), D - .03, .024, OILED, s("fl"), **OK); beam(b, (-hx + .02, .004, z1 + .012), (hx - .02, .004, z1 + .012), D - .03, .022, OILED, s("ce"), **OK); beam(b, (-hx, yf + .022, .070), (hx, yf + .022, .070), .032, .138, OILED, s("pl"), **OK)
    for i, (o, z, h) in enumerate(((.004, H - .080, .034), (.024, H - .049, .028), (.050, H - .022, .026), (.030, H + .002, .022))): slab(b, [(-hx - o, yf - o), (hx + o, yf - o), (hx + o, hy), (-hx - o, hy)], (A([0, 0, z + h / 2]), X3), h, OILED, s("co", i), r=.007)
    u = np.linspace(-.52, .52, 27); prism(b, [(q, H + .012 + .105 * math.cos(q / .52 * np.pi / 2) ** 1.4) for q in u][::-1], (A([0, yf - .012, 0]), XZY), .026, OILED, s("cr")); glyph(b, "wave", A([0, yf - .014, H + .062]), .13, s("gl"), OILED); w = FW["w"]; hd = FW["h"]
    panel_door(b, (-FW["xh"], yf - .028, z0 + .004), w, hd, s("dl"), OILED, .080, .027, along=X, knob=0); [rod(b, (-FW["xh"] - .004, yf - .016, z), (-FW["xh"] - .004, yf - .016, z + .075), .0060, BRASS, s("hg", z), 10) for z in (.36, 1.62)]; x = -FW["xh"] + w - .040; rnd(b, [(0, 0), (.013, 0), (.010, .009), (.020, .026), (.023, .036), (.015, .045), (0, .047)], (x, yf - .028, 1.02), BRASS, s("kl"), 20, axis=-Y); beam(b, (x, yf - .0285, .925), (x, yf - .0285, .975), .020, .003, BRASS, s("kp"), up=Y, **IK)
    fr = face((0, yf + .002, 0), (0, -1, 0)); [drawer(b, fr, -xm + .015, xm - .015, za, zb, OILED, s("d", i), open_=.16 if i == 1 else 0., fill=FLAX) for i, (za, zb) in enumerate(((.156, .356), (.368, .548), (.560, .720)))]; [beam(b, (-xm + .011, yf + .02, z), (xm - .011, yf + .02, z), .030, .012, OILED, s("dr", z), **OK) for z in (.362, .554)]
    for i, z in enumerate((.732, 1.04, 1.34, 1.64)): beam(b, (-xm + .011, .004, z), (xm - .011, .004, z), D - .05, .020, OILED, s("sh", i), **OK)
    g = np.random.default_rng(seed)
    for i, (z, ms) in enumerate(((.742, (FLAX, SLATEL, FLAX)), (1.05, (CHECK, SAGEL)), (1.35, (FLAX, OCHL, FLAX)))): 
        for k, xx in enumerate((-.165, .165)): zz = z; [(folded(b, (xx + g.uniform(-.01, .01), -.03 + g.uniform(-.012, .012), zz + j * .070), .27, .36, .067, 2, s("fo", i, k, j), ms[(j + k) % len(ms)])) for j in range(3 if (i + k) % 3 else 2)]
    basket_oval(b, (0, -.02, 1.652), .21, .62, .17, s("bs")); [folded(b, (dx, -.02, 1.672), .16, .20, .13, 2, s("bw", dx), m) for dx, m in ((-.085, FLAX), (.085, STRIPE))]
    xr0, xr1 = xm + .011, hx - .024; rod(b, (xr0, .02, 1.76), (xr1, .02, 1.76), .0115, BRASS, s("rl"), 14)                                   # open right bay: clothes on a rail
    for i, (x, m, W_, H_) in enumerate(((.44, WOOL, .30, 1.02), (.56, SLATEL, .28, .96), (.68, FLAX, .28, 1.10), (.80, SAGEL, .30, 1.0), (.91, CHECK, .28, .90))): garment(b, (x, .02, 1.76), W_, H_, s("ga", i), m, .06 + .02 * (i % 2)) 
    beam(b, (xr0, .004, 1.86), (xr1, .004, 1.86), D - .05, .018, OILED, s("rs"), **OK); straw_hat(b, (.69, -.02, 1.873), .165, s("ht")); [boot(b, (x, -.06 + .02 * k, z0 + .0005), .10 * k - .05, .30, s("bo", k)) for k, x in enumerate((.50, .61))]
    return res(b, [box_hull(-hx, -xm, yf - .03, hy, 0, H), box_hull(-xm, xm, yf, hy, 0, H), box_hull(xm, hx, hy - .06, hy, 0, H), box_hull(hx - .03, hx, yf, hy, 0, H), box_hull(xm, hx, yf, hy, 0, .15), box_hull(xm, hx, yf, hy, 1.85, H)], pivot=FLOOR, connections=[("right door hinge", (FW["xh"], yf, z0 + .004), (0, 0, 1))], view=dict(HV, eye=1.5, fill=.86), close=dict(at=(.45, -.3, 1.25), dist=1.35, az=-104, pitch=5), notes="Wardrobe for a whole family, 2.06 x 0.58 m, 2.2 m high: a shut left bay, a middle bay with three drawers and shelves of folded linen, a right bay with clothes on a brass rail, boots and a hat. The right door is a separate mesh.")
def garment(b, p, W, H, seed, mat, D=.07):
    """Coat or shirt on a wooden hanger seen from its side: hangs across the rail (width along Y)."""
    p = A(p, float); g = np.random.default_rng(seed); tube(b, path(seed, [p + A([0, 0, -.075]), p + A([0, 0, -.040]), p + A([0, .014, -.012]), p + A([0, .012, .010]), p + A([0, 0, .0155]), p + A([0, -.012, .010])], 0, 16), .0024, IRON, 6, seed); y = np.linspace(-W / 2, W / 2, 9); tube(b, np.stack([0 * y, y, -.078 - .055 * np.abs(y / (W / 2)) ** 1.5], 1) + p, .0085, OILED, 8, seed + 1)
    n = 41; th = np.linspace(0, 2 * np.pi, n); lv = [(.066, .16, .20), (.075, .34, .30), (.100, .72, .42), (.130, 1.02, .55), (.20, 1.05, .80), (.45, .98, .95), (.75, 1.05, 1.05), (1.0, 1.12, 1.15)]; rows = []
    for k, (z, ry, rx) in enumerate(lv): f = .10 + .20 * (z > .3) * z; rows.append([(p[0] + D / 2 * rx * math.copysign(abs(math.cos(t)) ** .8, math.cos(t)) * (1 + f * math.sin(6 * t + 1.3 * z)) + .008 * math.sin(z * 5 + seed % 7), p[1] + W / 2 * ry * math.sin(t) * (1 + .3 * f * math.sin(9 * t + 1)), p[2] - z * H / 1.0 - (.018 * math.sin(3 * t + 1) if k == len(lv) - 1 else 0)) for t in th])
    G = A(rows); sheet(b, G, mat, seed + 2, .0045)
    for s_ in (-1, 1): y1 = s_ * W / 2 * .96; q = path(seed + s_, [(p[0], p[1] + y1 * .92, p[2] - .155), (p[0] - .012, p[1] + y1 * 1.06, p[2] - .30), (p[0] - .016, p[1] + y1 * 1.05, p[2] - .52), (p[0] - .010, p[1] + y1 * .98, p[2] - .64)], 0, 12); tube(b, q, np.interp(np.linspace(0, 1, 12), [0, .3, 1], [.034, .036, .030]) * D / .07 * .9, mat, 12, key_seed(seed, s_))
@lean(.6)
def family_wardrobe_door(seed):
    b = PBuf(); w, h = FW["w"], FW["h"]; panel_door(b, (-w, -.028, 0), w, h, seed, OILED, .080, .027, along=X, knob=0); [rod(b, (.004, -.016, z), (.004, -.016, z + .075), .0060, BRASS, key_seed(seed, z), 10) for z in (.206, 1.466)]; x = -w + .040
    rnd(b, [(0, 0), (.013, 0), (.010, .009), (.020, .026), (.023, .036), (.015, .045), (0, .047)], (x, -.028, .866), BRASS, seed + 1, 20, axis=-Y); beam(b, (x, -.0285, .771), (x, -.0285, .821), .020, .003, BRASS, seed + 2, up=Y, **IK); [beam(b, (-w + .06, .004, z), (-.06, .004, z), .010, .050, OILED, key_seed(seed, "b", z), **OK) for z in (.30, 1.50)]; tube(b, [(-w + .09, .012, 1.50), (-w / 2, .014, 1.488), (-.09, .012, 1.50)], .0024, ROPE, 6, seed); G = A([[(x_ + .004 * math.sin(k), .017 + .006 * math.sin(x_ * 70 + k * .2) * k / 10, 1.494 - .030 * k) for k in range(11)] for x_ in np.linspace(-w / 2 - .11, -w / 2 + .09, 21)]); sheet(b, G, LINEN, seed + 4, .0035)
    return res(b, [box_hull(-w, 0, -.028, .012, 0, h)], pivot="hinge line at the lower edge; the leaf runs to -X and opens towards -Y (Unreal: turn yaw 0 to -110)", view=dict(HV, fill=.86), close=dict(at=(-w / 2, -.03, .95), dist=1.1, az=-110, pitch=4), notes="Right door of the family wardrobe, 0.64 x 1.83 m, with a scarf on a cord inside. Hinge on the point 'right door hinge'.")

# ---------------------------------------------------------------- 1307 low chest with nine drawers
@lean(.6)
def low_chest(seed):
    b = PBuf(); W, D, H = 1.52, .47, .82; hx, hy = W / 2, D / 2; s = lambda *k: key_seed(seed, *k); mat = GREEN; yf = -hy
    for x in (-hx + .012, hx - .012): boards(b, (x, yf + .016, .115), (x, hy, .115), Z, H - .145, s("s", x), mat, (.13, .18), .024)
    boards(b, (hx - .02, hy - .008, .115), (-hx + .02, hy - .008, .115), Z, H - .145, s("bk"), OILED, (.13, .19), .012); slab(b, [(-hx - .026, yf - .026), (hx + .026, yf - .026), (hx + .026, hy + .004), (-hx - .026, hy + .004)], (A([0, 0, H]), X3), .032, OILED, s("tp"), r=.011); slab(b, [(-hx - .010, yf - .010), (hx + .010, yf - .010), (hx + .010, hy), (-hx - .010, hy)], (A([0, 0, H - .031]), X3), .018, mat, s("t2"), r=.008)
    fr = face((0, yf + .014, 0), (0, -1, 0)); xs = np.linspace(-hx + .014, hx - .014, 4); zs = [.135, .375, .590, .770]
    for x in xs[1:-1]: beam(b, (x, yf + .024, .12), (x, yf + .024, .775), .030, .024, mat, s("v", x), up=Y, **CK)
    for z in zs: beam(b, (-hx + .02, yf + .023, z - .004), (hx - .02, yf + .023, z - .004), .030, .014, mat, s("h", z), **CK)
    for j in range(3):
        for i in range(3): drawer(b, fr, xs[i] + .015, xs[i + 1] - .015, zs[j] + .005, zs[j + 1] - .013, mat, s("d", i, j), open_=(.14 if (i, j) == (2, 2) else .05 if (i, j) == (0, 1) else 0.), depth=.38, fill=SLATEL if (i, j) == (2, 2) else FLAX)
    beam(b, (-hx, yf + .030, .100), (hx, yf + .030, .100), .044, .050, mat, s("bs"), **CK); beam(b, (-hx, hy - .03, .100), (hx, hy - .03, .100), .044, .050, mat, s("bb"), **CK)
    for x in (-hx + .06, 0, hx - .06):
        for y in (yf + .045, hy - .045): lathe(b, [(0, 0), (.020, 0), (.024, .006), (.040, .030), (.042, .050), (.030, .072), (.034, .080), (0, .080)], (x, y, 0), Z, 24, mat, s("f", x, y), closed=False, along=True)
    [beam(b, (xs[i] + .02, yf + .003, .118), (xs[i + 1] - .02, yf + .003, .118), .010, .012, OILED, s("bd", i), **OK) for i in range(3)]
    return res(b, [box_hull(-hx - .02, hx + .02, yf - .02, hy, 0, H)], pivot=FLOOR, view=dict(HV, az=-112, eye=1.4, fill=.84), close=dict(at=(.45, -.25, .62), dist=1.05, az=-116, pitch=14), notes="Low chest with nine drawers in three rows that get lower towards the top, 1.57 x 0.50 m, 0.82 m high, sage green with an oiled top and brass pulls. One drawer stands open, one is not quite shut.")

# ---------------------------------------------------------------- 1308 long side table
@lean(.6)
def long_side_table(seed):
    b = PBuf(); W, D, H = 1.72, .38, .80; hx, hy = W / 2, D / 2; s = lambda *k: key_seed(seed, *k); slab(b, [(-hx, -hy), (hx, -hy), (hx, hy), (-hx, hy)], (A([0, 0, H]), X3), .030, OILED, s("tp"), r=.010); xl = [-hx + .075, -.27, .27, hx - .075]; yl = [-hy + .055, hy - .055]
    for x in xl:
        for y in yl: beam(b, (x, y, H - .175), (x, y, H - .030), .056, .056, GREEN, s("lt", x, y), up=X, **CK); turned_leg(b, x, y, .20, H - .175, .026, s("tl", x, y), GREEN); beam(b, (x, y, .110), (x, y, .200), .052, .052, GREEN, s("lb", x, y), up=X, **CK); rnd(b, [(0, 0), (.017, 0), (.024, .012), (.026, .050), (.020, .090), (.022, .112), (0, .112)], (x, y, 0), GREEN, s("lf", x, y), 20)
    fr = face((0, yl[0] - .014, 0), (0, -1, 0))
    for i in range(3): beam(b, (xl[i] + .026, yl[0], H - .040), (xl[i + 1] - .026, yl[0], H - .040), .030, .022, GREEN, s("fr", i), **CK); beam(b, (xl[i] + .026, yl[0], H - .163), (xl[i + 1] - .026, yl[0], H - .163), .030, .022, GREEN, s("fb", i), **CK); drawer(b, fr, xl[i] + .031, xl[i + 1] - .031, H - .150, H - .053, GREEN, s("d", i), "cream", open_=.08 if i == 0 else 0., depth=.27, fill=FLAX)
    beam(b, (xl[0], yl[1], H - .10), (xl[3], yl[1], H - .10), .020, .135, GREEN, s("bk"), **CK); [beam(b, (x, yl[0], H - .10), (x, yl[1], H - .10), .020, .135, GREEN, s("e", x), **CK) for x in (xl[0], xl[3])]
    [beam(b, (xl[0], y, .150), (xl[3], y, .150), .030, .040, GREEN, s("sr", y), **CK) for y in yl]; top_boards(b, xl[0] - .02, xl[3] + .02, yl[0] - .026, yl[1] + .026, .186, .016, 2, s("sh"), OILED); zs = .187
    basket_oval(b, (-.52, 0, zs), .19, .70, .20, s("b1"), .06); [folded(b, (-.52 + dx, 0, zs + .03), .118, .135, .17, 3, s("bw", dx), m) for dx, m in ((-.061, CHECK), (.061, FLAX))]; basket_oval(b, (.0, 0, zs), .18, .72, .15, s("b2"), -.05); [mat_ball(b, (x, y, zs + .085 + z), .058, s("yb", i), m) for i, (x, y, z, m) in enumerate(((-.075, -.03, 0, SAGEL), (.045, -.035, 0, OCHL), (.0, .045, .01, SLATEL), (-.015, .0, .085, FLAX)))]
    zz = zs; [(book(b, (.52 + dx, -.115, zz + dz), rot("z", az) @ np.stack([Z, Y, -X], 1), h, .20, t, dye, s("bk", i))) for i, (dx, dz, az, h, t, dye) in enumerate(((-.13, .021, .04, .27, .040, 0), (-.12, .060, -.06, .25, .036, 4), (-.115, .092, .10, .23, .026, 2)))]
    return res(b, [box_hull(-hx, hx, -hy, hy, H - .17, H), box_hull(-hx + .04, hx - .04, -hy + .02, hy - .02, 0, .38)], pivot=FLOOR, view=dict(HV, az=-114, eye=1.4, fill=.84), close=dict(at=(-.35, -.1, .42), dist=1.1, az=-116, pitch=10), notes="Long narrow table for a hall or behind a sofa, 1.72 x 0.38 m, 0.80 m high: three drawers, eight turned legs and a shelf with two baskets and three books.")
def mat_ball(b, c, r, seed, mat):
    """Ball of yarn: a core with great-circle windings in three directions."""
    blob(b, c, (r * .97, r * .97, r * .97), mat, seed, 2, .01); g = np.random.default_rng(seed); a = np.arange(26) * 2 * np.pi / 26
    for k in range(9): B = basis(unit(g.normal(0, 1, 3))); h = g.uniform(-.45, .45) * r; q = math.sqrt((r * .99) ** 2 - h * h); tube(b, A(c, float) + B[:, 2] * h + np.cos(a)[:, None] * B[:, 0] * q + np.sin(a)[:, None] * B[:, 1] * q, .0026, mat, 5, key_seed(seed, k), closed=True)

# ---------------------------------------------------------------- 1309 rush bench for two
@lean(.75)
def rush_bench(seed):
    b = PBuf(); W, D, z = 1.00, .40, .425; hx, hy = W / 2 - .022, D / 2 - .022; s = lambda *k: key_seed(seed, *k)
    for x in (-hx, 0, hx):
        for y in (-hy, hy): lathe(b, [(0, 0), (.0150, 0), (.0185, .006), (.0195, .10), (.0215, .22), (.0215, z + .010), (.016, z + .026), (0, z + .030)], (x * 1.012, y * 1.02, 0), Z, 16, OILED, s("l", x, y), closed=False, along=True, grime=.4)
        for zz in (.12, .27): bar(b, (x, -hy, zz + .02), (x, hy, zz + .02), .0098, s("e", x, zz), OILED, 11, .0005, 0.)
        bar(b, (x, -hy, z), (x, hy, z), .0118, s("ry", x), OILED, 11, 0., 0.)
    for y in (-hy, hy): [bar(b, (-hx, y, zz), (hx, y, zz), .0105, s("f", y, zz), OILED, 12, .0008, 0.) for zz in (.11, .24)]; bar(b, (-hx, y, z), (hx, y, z), .0118, s("rx", y), OILED, 11, 0., 0.)
    for x0, x1 in ((-hx, 0), (0, hx)): rush_seat(b, x0 + (.013 if x0 > -.1 else 0), x1 - (.013 if x1 < .1 else 0), -hy, hy, z, s("r", x0))
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, z + .03)], pivot="centre between the feet at floor level", view=dict(HV, eye=1.0, fill=.80), close=dict(at=(-.12, -.1, .42), dist=.70, az=-112, pitch=30), notes="Bench for two on six turned legs with two rush seats, 1.00 x 0.40 m, 0.45 m high. Each strand of rush runs over the rail and ends at the diagonal seam, as in a real seat.")

# ---------------------------------------------------------------- 1310 rocking chair
@lean(.65)
def rocking_chair(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); wf, wb = .270, .225; yf, yb = -.235, .225; R = 1.05; zr = lambda y: R - math.sqrt(R * R - (y - .015) ** 2)
    for sx in (-1, 1):
        ys = np.linspace(-.40, .56, 25); x = lambda y: sx * np.interp(y, [yf, yb], [wf, wb]); P = A([[x(y), y, zr(y) + .022] for y in ys]); T_ = nrm_rows(np.gradient(P, axis=0)); S_ = np.broadcast_to(X, P.shape); sweep(b, P, S_, np.cross(T_, S_), .026, np.interp(np.linspace(0, 1, 25), [0, .08, .5, .92, 1], [.026, .042, .044, .042, .026]), OILED, s("rk", sx), 10, 5.)
        lathe(b, [(0, 0), (.0150, 0), (.0170, .03), (.0215, .16), (.0200, .38), (.0190, .42), (.0165, .47), (.0215, .53), (.0215, .57), (.0140, .60), (.0140, .618), (0, .618)], (sx * wf, yf, zr(yf) + .036), Z, 18, OILED, s("fl", sx), closed=False, along=True, grime=.4)
        p = path(s("bp", sx), [(sx * wb, yb, zr(yb) + .036), (sx * wb, yb + .002, .40), (sx * (wb + .002), yb + .055, .72), (sx * (wb + .006), yb + .165, 1.115)], 0, 22); tube(b, p, np.interp(np.linspace(0, 1, 22), [0, .06, .4, .9, 1], [.0165, .0195, .0205, .0165, .0150]), OILED, 14, s("bp", sx)); e = unit(p[-1] - p[-2]); rnd(b, [(0, -.004), (.016, -.004), (.018, .004), (.011, .012), (.020, .032), (.016, .050), (0, .056)], p[-1], OILED, s("fn", sx), 20, axis=e)
        a = path(s("am", sx), [(sx * (wb + .003), yb + .030, .655), (sx * (wb + .035), .05, .668), (sx * (wf + .018), yf + .04, .662), (sx * (wf + .022), yf - .030, .650), (sx * (wf + .022), yf - .052, .632)], 0, 24); T_ = nrm_rows(np.gradient(a, axis=0)); S_ = nrm_rows(np.cross(T_, Z)); sweep(b, a, S_, np.cross(S_, T_), np.interp(np.linspace(0, 1, 24), [0, .1, .5, .8, 1], [.026, .034, .046, .064, .050]), .022, OILED, s("ar", sx), 12, 4.)
        [bar(b, (sx * np.interp(yf, [yf, yb], [wf, wb]), yf, z), (sx * wb, yb + .002, z + dz), .0098, s("sr", sx, z), OILED, 11, .0005, 0.) for z, dz in ((.16, -.01), (.27, -.01))]
    [bar(b, (-wf, yf, z), (wf, yf, z), .0112, s("fr", z), OILED, 12, .0005, 0.) for z in (.20, .30)]; bar(b, (-wb, yb, .22), (wb, yb, .22), .0098, s("br"), OILED, 11, .0005, 0.); zs = .425
    q = PBuf(); m = (wf + wb) / 2; rush_seat(q, -m, m, yf, yb, zs, s("seat")); [bar(q, (-m, y, zs), (m, y, zs), .0118, s("sx", y), OILED, 11, 0., 0.) for y in (yf, yb)]; [bar(q, (x, yf, zs), (x, yb, zs), .0118, s("sy", x), OILED, 11, 0., 0.) for x in (-m, m)]; q.deform(lambda V: np.stack([V[:, 0] * np.interp(V[:, 1], [yf, yb], [wf, wb]) / m, V[:, 1], V[:, 2] - .030 * (V[:, 1] - yf) / (yb - yf)], 1)); b.merge(q)
    for i, z in enumerate((.56, .71, .86, 1.01)): yy = float(np.interp(z, [.40, .72, 1.115], [yb + .002, yb + .055, yb + .165])); wz = wb + .004; u = np.linspace(-1, 1, 19); P = np.stack([u * wz, yy + .030 * (1 - u ** 2), z + .010 * (1 - u ** 2)], 1); T_ = nrm_rows(np.gradient(P, axis=0)); U_ = np.broadcast_to(unit([0, .27, 1.]), P.shape); sweep(b, P, U_, np.cross(T_, U_), np.interp(np.abs(u), [0, .8, 1], [.078 + .006 * i, .064, .044]), .0100, OILED, s("ld", i), 10, 5.)
    cushion(b, (0, .155, .462), .38, .33, .11, s("cu"), CHECK, LINEN, rot("x", 1.28), 3.0, .010); return res(b, [box_hull(-.30, .30, -.26, .27, .10, .45), [(x, y, z) for x in (-.24, .24) for y, z in ((.20, .42), (.27, .42), (.34, 1.14), (.42, 1.14))], box_hull(-.30, .30, -.38, .50, 0, .12)], pivot="floor contact line of the rockers, in the middle; it faces -Y (Unreal: +Y). For rocking, roll the chair about this line by 8 degrees each way", view=dict(HV, eye=1.3, fill=.80), close=dict(at=(0, -.05, .62), dist=1.05, az=-124, pitch=12), notes="Rocking chair with a ladder back, bent arms and a rush seat, 0.62 m wide, 1.17 m high, with a check cushion. One mesh.")

# ---------------------------------------------------------------- 1311 settle cushions
@lean(.75)
def settle_cushions(seed):
    b = PBuf(); L = 1.50; s = lambda *k: key_seed(seed, *k); xs = np.linspace(-.56, .56, 5); cushion(b, (0, -.25, 0), L, .50, .085, s("se"), STRIPE, SLATEL, None, 9., .008, [(x, y) for x in xs for y in (-.10, .10)], .0055)
    M = rot("x", np.pi / 2 - .16); cushion(b, (0, -.012, .275), L, .40, .095, s("bk"), STRIPE, SLATEL, M, 9., .008, [(x, 0.) for x in xs], .0055)
    for sx, m, cd, sz, tl in ((-1, OCHL, SLATEL, .42, .20), (1, SAGEL, OCHL, .38, -.12)): cushion(b, (sx * .53, -.125, .088 + sz * .46), sz, sz * .94, .15, s("sc", sx), m, cd, rot("y", tl) @ rot("x", np.pi / 2 - .30), 2.8, .012, None, .0050)
    for x in (-.60, .60):
        for y in (-.475,): [tube(b, path(s("t", x, k), [(x, y - .022, .030), (x + k * .012, y - .034, .016), (x + k * .020, y - .038, -.040), (x + k * .030, y - .036, -.105)], 0, 12), .0030, FLAX, 6, seed) for k in (-1, 1)]
    return res(b, [box_hull(-L / 2, L / 2, -.50, 0, 0, .09), box_hull(-L / 2, L / 2, -.17, 0, .09, .48)], pivot="on the seat of the bench, in the middle of the back edge; the back cushion leans on the backrest", view=dict(HV, ground=False, eye=1.0, fill=.82), close=dict(at=(-.4, -.2, .22), dist=.95, az=-112, pitch=18), notes="Cushion set for a bench or settle of 1.5 m: a buttoned seat cushion, a back cushion and two loose ones, striped cloth with slate cord. Needs a backrest behind it (leaning 9 degrees).")

# ---------------------------------------------------------------- 1312 library wall
LW = dict(W=2.52, D=.36, H=2.42, zr=2.06, yr=-.36 - .055)
@lean(.45)
def library_wall(seed):
    b = PBuf(); W, D, H = LW["W"], LW["D"], LW["H"]; hx = W / 2; s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); xs = np.linspace(-hx + .014, hx - .014, 4); zc = .76; yu = -.27
    for i, x in enumerate(xs): boards(b, (x, -D + .004, .0), (x, -.004, .0), Z, zc, s("lo", i), GREEN, (.14, .20), .026); boards(b, (x, yu, zc + .03), (x, -.004, zc + .03), Z, H - zc - .13, s("up", i), GREEN, (.12, .17), .026)
    boards(b, (hx - .01, -.007, .02), (-hx + .01, -.007, .02), Z, H - .08, s("bk"), GREEN, (.15, .22), .012); beam(b, (-hx, -D + .020, .050), (hx, -D + .020, .050), .030, .100, GREEN, s("pl"), **CK); slab(b, [(-hx - .018, -D - .022), (hx + .018, -D - .022), (hx + .018, 0), (-hx - .018, 0)], (A([0, 0, zc + .032]), X3), .034, OILED, s("ct"), r=.010)
    for i, (o, z, h) in enumerate(((.006, H - .080, .040), (.026, H - .046, .030), (.050, H - .016, .032))): slab(b, [(-hx - o, yu - o), (hx + o, yu - o), (hx + o, 0), (-hx - o, 0)], (A([0, 0, z + h / 2]), X3), h, GREEN, s("co", i), r=.008)
    for i in range(3):
        x0, x1 = xs[i] + .013, xs[i + 1] - .013; w = (x1 - x0) / 2; beam(b, (x0, -D / 2, .112), (x1, -D / 2, .112), D - .04, .018, GREEN, s("fl", i), **CK)
        for k in (0, 1): panel_door(b, (x0 + k * w + .002, -D + .002, .124), w - .004, zc - .134, s("d", i, k), GREEN, .062, .024, along=X, knob=0); kx = x0 + w + (-.030 if k == 0 else .030); rnd(b, [(0, 0), (.009, 0), (.008, .010), (.017, .018), (.020, .026), (.014, .033), (0, .035)], (kx, -D + .002, .52), BRASS, s("k", i, k), 18, axis=-Y)
        zz = [zc + .033, 1.135, 1.435, 1.730, 2.010]; hs = [.30, .28, .275, .26, .27]
        for j, z in enumerate(zz):
            if j: beam(b, (x0 - .003, (yu - .012) / 2, z - .011), (x1 + .003, (yu - .012) / 2, z - .011), abs(yu) - .014, .022, GREEN, s("sh", i, j), **CK)
            y = yu + .026; k = (i + j) % 5; m = (x0 + x1) / 2
            if k == 0: shelf_books(b, x0 + .004, m - .06, y, z, hs[j], s("b", i, j), depth=.20); st_ = m + .17; [(book(b, (st_ + g.uniform(-.01, .01), y + .004, z + .0205 + .038 * q), rot("z", g.uniform(-.08, .08)) @ np.stack([Z, Y, -X], 1), h, .19, .036, dye, s("st", i, j, q))) for q, (h, dye) in enumerate(((.27, 1), (.25, 4), (.24, 0)))]
            elif k == 3: shelf_books(b, m - .10, x1 - .004, y, z, hs[j], s("b", i, j), False, depth=.20); vessel(b, (x0 + .13, yu + .125, z), .070, .20, .005, (GLAZE, TERRA, CREAM)[i], s("v", i, j), [(0, 0), (.044, 0), (.050, .006), (.076, .06), (.080, .10), (.062, .15), (.036, .178), (.042, .20), (.036, .20), (.030, .178), (.055, .148), (.072, .10), (0, .03)])
            else: shelf_books(b, x0 + .004, x1 - (.06 * (k == 1)) - .004, y, z, hs[j], s("b", i, j), k != 2, depth=.20)
    yr, zr = LW["yr"], LW["zr"]; rod(b, (-hx + .02, yr, zr), (hx - .02, yr, zr), .0125, BRASS, s("rl"), 16)                           # ladder rail
    for x in list(xs[[0, 3]] + A([.05, -.05])) + list(xs[1:3]): rod(b, (x, yu + .004, zr), (x, yr, zr), .0085, BRASS, s("ra", x), 12); rnd(b, [(0, 0), (.024, 0), (.024, .004), (.012, .008), (0, .008)], (x, yu + .001, zr), BRASS, s("rp", x), 20, axis=-Y); loop(b, (x, yr, zr), .0165, .0045, X, BRASS, s("rq", x), 18, 7)
    [rnd(b, [(0, 0), (.0125, 0), (.018, .006), (.018, .014), (.010, .022), (0, .024)], (sx * (hx - .021), yr, zr), BRASS, s("re", sx), 18, axis=X * sx) for sx in (-1, 1)]
    return res(b, [box_hull(-hx, hx, -D, 0, 0, zc + .03), box_hull(-hx, hx, yu, 0, zc + .03, H)], pivot="wall plane at floor level, middle of the unit; it opens to -Y (Unreal: +Y)", connections=[("ladder rail left end", (-hx + .33, yr, zr), (1, 0, 0)), ("ladder rail right end", (hx - .33, yr, zr), (1, 0, 0))], view=dict(HV, az=-112, eye=1.55, fill=.88), close=dict(at=(-.2, -.2, 1.45), dist=1.35, az=-106, pitch=4), notes="Built-in library, 2.52 m wide, 0.36 m deep, 2.42 m high: six cupboard doors below, three bays with five shelves of single modelled books above, a brass rail for the rolling ladder, which is a separate mesh. The doors do not open.")
@lean(.65)
def library_ladder(seed):
    b = PBuf(); W = .44; s = lambda *k: key_seed(seed, *k); y1 = 0.; zt = LW["zr"]; yb = -.52; f = A([0, yb, .040]); d = unit(A([0, y1 - .040, zt + .16]) - f); L = np.linalg.norm(A([0, y1 - .040, zt + .16]) - f); n = np.cross(X, d); P = lambda v, x=0., o=0.: f + d * v + X * x + n * o
    for x in (-W / 2 + .015, W / 2 - .015): beam(b, P(0, x), P(L, x), .028, .074, OILED, s("s", x), up=n, **{**OK, "r": .008}); rnd(b, [(0, -.002), (.016, -.002), (.018, .006), (.010, .014), (0, .016)], P(L, x), OILED, s("c", x), 16, axis=d)
    zs = np.arange(1, 8) * .262 + .03
    for i, z in enumerate(zs): c = P((z - f[2]) / d[2]); beam(b, c - X * (W / 2 - .028), c + X * (W / 2 - .028), .090, .024, OILED, s("t", i), up=Z, **OK); [bolt(b, c + X * x_ * (W / 2 - .001), X * x_, .006, s("b", i, x_)) for x_ in (-1, 1)]
    for sx in (-1, 1):
        x = sx * (W / 2 - .015); c = A([x + sx * .024, yb - .004, .036]); lathe(b, [(0, -.010), (.032, -.010), (.036, -.006), (.036, .006), (.032, .010), (0, .010)], c, X, 26, LEATHER, s("w", sx), closed=False); rod(b, c - X * sx * .030, c + X * sx * .014, .0060, BRASS, s("wa", sx), 12); beam(b, (x + sx * .0145, yb - .004, .030), P(.13, x + sx * .0165), .028, .004, BRASS, s("wp", sx), up=Y, **IK)
        p = [P((zt - .020 - f[2]) / d[2], x, .030), (x, -.026, zt + .012), (x, -.014, zt + .024), (x, 0, zt + .0285), (x, .016, zt + .020), (x, .0225, zt + .002), (x, .019, zt - .016)]; tube(b, path(s("h", sx), p, 0, 20), .0062, BRASS, 9, s("h", sx)); rnd(b, [(0, 0), (.0095, 0), (.0095, .003), (.004, .005), (0, .005)], P((zt - .040 - f[2]) / d[2], x, .037), BRASS, s("hp", sx), 14, axis=n)
    return res(b, [[(x, y, z) for x in (-W / 2, W / 2) for y, z in ((yb - .05, 0), (yb + .04, 0), (-.07, zt + .16), (0., zt + .16))]], pivot="floor level under the ladder rail, middle of the ladder; slide it along X between the two rail points", view=dict(HV, az=-122, eye=1.5, fill=.86), close=dict(at=(0, -.05, 1.95), dist=.95, az=-60, pitch=4), notes="Rolling ladder of seven treads for the library wall, 0.44 m wide, with leather-tyred wheels and brass hooks over the rail. Set its pivot under the rail: 0.055 m in front of the cupboards.")

# ---------------------------------------------------------------- 1313 painted screen with five leaves
@lean(.6)
def five_leaf_screen(seed):
    b = PBuf(); w, H = .52, 1.74; s = lambda *k: key_seed(seed, *k); an = [.42, -.36, .40, -.38, .44]; p = [A([0., 0, 0])]; hs = []
    for a in an: p.append(p[-1] + A([math.cos(a), math.sin(a), 0]) * w)
    c = (p[0] + p[-1]) / 2; p = [q - c * [1, 1, 0] for q in p]
    for i in range(5):
        o, e = p[i], unit(p[i + 1] - p[i]); fr = (o, np.stack([e, Z, np.cross(e, Z)], 1)); q = lambda u, v, d_=0.: fr[0] + fr[1] @ A([u, v, d_]); K = {**OK, "r": .006}
        for u in (.0205, w - .0205): beam(b, q(u, .0, -.012), q(u, H, -.012), .024, .037, OILED, s(i, u), up=e, **K); lathe(b, [(0, 0), (.015, 0), (.017, .006), (.009, .013), (.015, .026), (0, .036)], q(u, H - .001, -.012), Z, 14, OILED, s("f", i, u), closed=False)
        for v, h in ((.110, .045), (.470, .040), (H - .030, .050)): beam(b, q(.038, v, -.012), q(w - .038, v, -.012), .022, h, OILED, s("r", i, v), up=Z, **K)
        z0, z1 = .490, H - .055; ph = PBuf(); picture(ph, rect_((w / 2, (z0 + z1) / 2), w - .070, z1 - z0 + .008), .012, SCREEN, (i / 5 + .004, .0, (i + 1) / 5 - .004, 1.), s("p", i), .006); on_face(b, ph, (o, fr[1])); prism(b, [(.034, z0), (w - .034, z0), (w - .034, z1), (.034, z1)], (q(0, 0, -.021), fr[1]), .003, FLAX, s("bk", i))
        prism(b, [(.034, .13), (w - .034, .13), (w - .034, .455), (.034, .455)], (q(0, 0, -.007), fr[1]), .010, GREEN, s("lp", i)); slab(b, [(.075, .175), (w - .075, .175), (w - .075, .410), (.075, .410)], (q(0, 0, .0005), fr[1]), .018, GREEN, s("lf", i), r=.006); glyph(b, "wave", q(w / 2, .2925, .001), .085, s("g", i), OILED, out=tuple(fr[1][:, 2]))
        if i: 
            for z in (.30, .95, 1.55): m = p[i] - .012 * unit(np.cross(unit(p[i + 1] - p[i]), Z) + np.cross(unit(p[i] - p[i - 1]), Z)); rod(b, m + Z * (z - .035), m + Z * (z + .035), .0056, BRASS, s("h", i, z), 12)
        hs.append([tuple(q(u, v, d_)) for u in (0, w) for v in (0, H) for d_ in (-.024, 0)])
    return res(b, hs, pivot="floor level in the middle; the painting faces -Y (Unreal: +Y)", view=dict(HV, az=-98, eye=1.45, fill=.90), close=dict(at=(-.35, 0, 1.05), dist=1.35, az=-100, pitch=4), notes="Folding screen with five leaves, 2.4 m wide as it stands, 1.77 m high, with one painting across all leaves: a coastal marsh with reeds, grey waders and a low sun over the water. Plain linen behind. Original painting made for this set; the leaves are one mesh in this position.")

# ---------------------------------------------------------------- 1314 wide curtain with pelmet
@lean(.6)
def wide_curtain(seed):
    b = PBuf(); W, zt, zb = 2.70, 2.42, .018; hx = W / 2; s = lambda *k: key_seed(seed, *k); y = -.105
    beam(b, (-hx, -.095, zt + .075), (hx, -.095, zt + .075), .190, .022, GREEN, s("pt"), **CK); [slab(b, [(-hx - o, -.190 - o), (hx + o, -.190 - o), (hx + o, -.0005), (-hx - o, -.0005)], (A([0, 0, z]), X3), h, GREEN, s("pc", i), r=.006) for i, (o, z, h) in enumerate(((.016, zt + .102, .018), (.034, zt + .122, .021)))]
    u = np.linspace(-hx, hx, 73); low = lambda q: zt - .075 - .050 * abs(math.cos(q / (W / 6) * np.pi / 2 + np.pi / 2)) ** 1.5; [prism(b, [(u[i], low(u[i])), (u[i + 1], low(u[i + 1])), (u[i + 1], zt + .066), (u[i], zt + .066)], (A([0, -.190, 0]), XZY), .020, GREEN, s("pf"), uv_off=(.1, .2)) for i in range(72)]; tube(b, A([(q, -.1905, low(q) + .003) for q in u]), .0088, OILED, 9, s("pe")); [glyph(b, "wave", A([x, -.192, zt - .010]), .13, s("g", x), OILED) for x in (-.90, 0, .90)]
    prism(b, [(-.189, zt - .080), (-.001, zt - .080), (-.001, zt + .066), (-.189, zt + .066)], (A([hx, 0, 0]), np.stack([Y, Z, X], 1)), .018, GREEN, s("ps", 1)); prism(b, [(.001, zt - .080), (.189, zt - .080), (.189, zt + .066), (.001, zt + .066)], (A([-hx, 0, 0]), np.stack([-Y, Z, -X], 1)), .018, GREEN, s("ps", -1))
    rod(b, (-hx + .02, y, zt + .010), (hx - .02, y, zt + .010), .0125, BRASS, s("rd"), 14)
    for sx in (-1, 1):
        x0, x1 = (-hx + .035, -.72) if sx < 0 else (.72, hx - .035); n, m = 130, 30; uu = np.linspace(0, 1, n); G = np.zeros((n, m, 3)); g = np.random.default_rng(s("c", sx)); ph = g.uniform(0, 6); nf = 9
        for j, q in enumerate(np.linspace(0, 1, m)): am = np.interp(q, [0, .04, .10, .4, 1], [.020, .022, .030, .036, .042]); f = np.sin(uu * nf * 2 * np.pi + ph + .5 * math.sin(2.2 * q)) + .22 * np.sin(uu * nf * 4 * np.pi + 1.4 * q); w_ = (x1 - x0) * np.interp(q, [0, .5, 1], [1, .96, 1.04]); xc = (x0 + x1) / 2 + sx * .012 * q; G[:, j] = np.stack([xc + (uu - .5) * w_, y + am * f + .004 * np.sin(uu * 37 + q * 6), 0 * uu + zt + .000 + (zb - zt) * q + .008 * q * np.sin(uu * nf * 2 * np.pi + ph)], 1)
        G[..., 1] = np.clip(G[..., 1], -.172, -.012); sheet(b, G[:, ::-1], SLATEL, s("s", sx), .0050); j = -2; tube(b, G[:, -2] + A([0, -.0045, 0]), .0030, OCHL, 5, s("e", sx)); tube(b, G[:, -3] + A([0, -.0045, 0]), .0022, OCHL, 5, s("e2", sx))
        for k in range(nf + 1): i = int(np.clip((k + .25 - ph / (2 * np.pi) % 1) / nf * (n - 1), 0, n - 1)); loop(b, (G[i, 0, 0], y, zt + .010), .0205, .0028, X, BRASS, s("r", sx, k), 18, 6)
    return res(b, [], pivot="wall plane at floor level, middle of the window", view=dict(HV, az=-102, eye=1.45, fill=.92, ground=False), close=dict(at=(-.75, -.1, 2.15), dist=1.25, az=-104, pitch=-8), notes="Curtains for a wide window or a glazed garden door: a painted wooden pelmet 2.70 m wide with a scalloped lower edge, two heavy slate-blue cloths on brass rings, 2.55 m high. Leaves an opening of 1.44 m. The cloth does not move; no collision.")

# ---------------------------------------------------------------- 1315 pair of tied door curtains
@lean(.6)
def double_portiere(seed):
    b = PBuf(); hx, zt = .98, 2.26; y = -.085; s = lambda *k: key_seed(seed, *k); bar(b, (-hx - .05, y, zt), (hx + .05, y, zt), .0170, s("p"), OILED, 16, .0004, 0.)
    for sx in (-1, 1):
        lathe(b, [(0, 0), (.017, 0), (.022, .006), (.022, .012), (.014, .018), (.030, .044), (.030, .058), (.016, .078), (0, .084)], (sx * (hx + .046), y, zt), X * sx, 22, OILED, s("f", sx), closed=False, along=True); x = sx * (hx + .015); beam(b, (x, -.006, zt - .07), (x, -.006, zt + .04), .012, .050, OILED, s("w", sx), up=X, **OK); beam(b, (x, -.010, zt - .026), (x, y - .020, zt - .026), .026, .018, OILED, s("a", sx), **OK); x0, x1 = (-hx + .02, -.03) if sx < 0 else (.03, hx - .02)
        xt = sx * (hx - .105); kt = .56; tied(b, x0, x1, xt, zt - .030, .015, kt, y, s("c", sx), OCHL, .150, .42, 10, .0048, .034, -.010, nz_=46); zc = zt - .030 - (zt - .045) * kt; tieback(b, xt, y, zc, .092, .066, s("t", sx), ROPE, sx, .0095)
        for k in range(8): loop(b, (x0 + (x1 - x0) * (k + .5) / 8, y, zt - .008), .0275, .0045, X, OILED, s("r", sx, k), 20, 7)
    return res(b, [], pivot="wall plane at floor level, middle of the opening", view=dict(HV, az=-102, eye=1.45, fill=.90, ground=False), close=dict(at=(.72, -.1, 1.25), dist=1.25, az=-100, pitch=4), notes="Pair of ochre door curtains for an opening of 1.6 to 1.8 m, on wooden rings and a pole at 2.26 m, held back with cords and tassels on brass hooks. A person can walk through the middle: 0.80 m free width at the hem, 1.3 m at the cords. No movement, no collision.")

# ---------------------------------------------------------------- 1316 hall rug
@lean(.8)
def hall_rug(seed):
    b = PBuf(); L, W = 3.20, 2.30; nx, ny = 66, 48; x, y = np.linspace(-L / 2, L / 2, nx), np.linspace(-W / 2, W / 2, ny); X_, Y_ = np.meshgrid(x, y, indexing="ij"); e = np.minimum(L / 2 - np.abs(X_), W / 2 - np.abs(Y_)); z = .0065 + .0035 * np.clip(noise3(np.stack([X_ * 1.1, Y_ * 1.1, 0 * X_ + 3], -1).reshape(-1, 3), 7).reshape(X_.shape), 0, 1) * np.clip(e / .12, 0, 1); cor = np.exp(-(((X_ - L / 2) ** 2 + (Y_ + W / 2) ** 2) / .030)); z = z + .020 * cor; X2 = X_ + .006 * np.sin(Y_ * 3.1) * (np.abs(X_) / (L / 2)) ** 2; Y2 = Y_ + .005 * np.sin(X_ * 2.3 + 1) * (np.abs(Y_) / (W / 2)) ** 2; G = np.stack([X2, Y2, z], -1); slab_grid(b, G, .0105, RUGH, seed, grime=.3)
    uv = np.stack([(X_ + L / 2) / L * .996 + .002, (Y_ + W / 2) / W * .996 + .002], -1).reshape(-1, 2); uv = np.vstack([uv, uv]); F_ = b.F[-1]; b.U[-1] = uv[F_ - F_.min()]
    for sx in (-1, 1): i = -1 if sx > 0 else 0; fringe(b, G[i, 1:-1:1][[0, 12, 24, 36, -1]] - A([0, 0, .003]), (sx, 0, -.045), .075, FLAX, key_seed(seed, sx), 128, .0022)
    return res(b, [], pivot="centre on the floor; the short ends have fringes (X axis)", view=dict(HV, az=-62, eye=2.0, fill=.96), close=dict(at=(1.0, -.7, 0), dist=1.15, az=-60, pitch=36), notes="Large rug for a hall or a family room, 3.35 x 2.30 m with the fringes: rows of tide shells on slate, a border of sails. One texture shows the whole rug; do not tile it. One corner is lifted 2 cm. No collision.")

# ---------------------------------------------------------------- 1317 floor jar with branches
@lean(.7)
def floor_jar(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = .60; vessel(b, (0, 0, 0), .215, H, .012, GLAZE, s("j"), [(0, .006), (.095, .006), (.110, 0), (.128, .004), (.134, .020), (.172, .120), (.208, .250), (.215, .345), (.196, .435), (.150, .510), (.112, .548), (.108, .565), (.128, .588), (.136, H - .004), (.130, H), (.120, .592), (.096, .566), (.100, .545), (.138, .505), (.184, .430), (.203, .345), (.196, .250), (.120, .035), (0, .028)], n=64)
    band(b, .2140, .318, .330, .003, s("b1"), n=64, mat=GLAZE); band(b, .1985, .415, .426, .003, s("b2"), n=64, mat=GLAZE)
    for k in range(3): a = .5 + k * 2 * np.pi / 3; c, t = A([math.cos(a), math.sin(a), 0]), A([-math.sin(a), math.cos(a), 0]); tube(b, path(s("h", k), [c * .185 + Z * .452, c * .232 + Z * .478, c * .220 + Z * .528, c * .150 + Z * .520], 0, 16), np.interp(np.linspace(0, 1, 16), [0, .5, 1], [.016, .0115, .014]), GLAZE, 12, s("hh", k))
    b.merge(terrain_fill(.098, .500, s("sand"))); g = np.random.default_rng(seed)
    for k in range(7):
        az = k * 2.399 + g.uniform(-.2, .2); tilt = g.uniform(.05, .34); L = g.uniform(.85, 1.30); r0 = .040 * (k > 0); p = arc(A([r0 * math.cos(az + 2.6), r0 * math.sin(az + 2.6), .47]), az, tilt, g.uniform(.05, .35), L, 12); rr = np.linalg.norm(p[:, :2], axis=1); m = (p[:, 2] < H + .03) & (rr > .088); p[m, :2] *= (.088 / rr[m])[:, None]; g2 = np.random.default_rng(s("w", k)); p[3:] += np.cumsum(g2.normal(0, .010, (9, 3)), 0); limb(b, p, np.linspace(.0085, .0026, 12), BARK_OAK, s("br", k), sway=(0, .15))
        for j in range(4 + k % 3):
            i = int(g.integers(4, 11)); d = unit(p[i] - p[i - 1]); a2 = g.uniform(0, 6.28); o = unit(np.cross(d, [math.cos(a2), math.sin(a2), .3])); l = g.uniform(.12, .34) * (1.2 - i / 14); q = path(s("tw", k, j), [p[i], p[i] + (o * .55 + d * .6) * l * .5, p[i] + (o * .8 + d * .7 + Z * .12) * l], .006, 7); limb(b, q, np.linspace(.0038, .0016, 7), BARK_OAK, s("tl", k, j), sway=(.1, .3)); n = int(g.integers(2, 5)); ii = g.integers(2, 7, n); dd = nrm_rows(g.normal(0, .8, (n, 3)) + (q[-1] - q[0]) / l * .8 - Z * .35); leaves(b, q[ii] + g.normal(0, .002, (n, 3)), dd, np.tile(Z, (n, 1)), g.uniform(.055, .085, n), g.uniform(.040, .058, n), CELL["beech_a"] if "beech_a" in CELL else CELL["dead_tan"], droop=.25)
    return res(b, [disc_hull(.22, 0, .60, 10)], pivot="centre of the foot at floor level", view=dict(HV, eye=1.4, fill=.86), close=dict(at=(0, -.05, .55), dist=.95, az=-114, pitch=10), notes="Large glazed floor jar with three handles, 0.44 m across and 0.60 m high, with seven dry branches that still hold a few brown leaves, 1.8 m in all. Collision only for the jar.")
def terrain_fill(r, z, seed):
    q = PBuf(); lathe(q, [(0, 0), (r * 1.18, 0), (r * 1.18, .012), (r * .6, .018), (0, .020)], (0, 0, z - .02), Z, 28, GRIT, seed, closed=False, grime=.6); return q

# ---------------------------------------------------------------- 1318 harbour panorama in three panels
@lean(.8)
def triptych(seed):
    b = PBuf(); w, h, gap = .78, .78, .145; s = lambda *k: key_seed(seed, *k); y0 = -.008
    for i in range(3):
        c = ((i - 1) * (w + gap), 0.); frame_ring(b, w, h, P_BIG, OILED, s("f", i), y0, c); picture(b, rect_(c, w + .010, h + .010), y0 - .0015, PANO, (i / 3 + .002, .0, (i + 1) / 3 - .002, 1.), s("p", i)); boards(b, (c[0] + w / 2 + .036, -.0045, -h / 2 - .036), (c[0] - w / 2 - .036, -.0045, -h / 2 - .036), Z, h + .072, s("bk", i), OILED, (.18, .26), .007); top = h / 2 + .13
        [rod(b, (c[0] + k * .24, 0, top), (c[0] + k * .24, -.024, top + .005), .0034, BRASS, s("n", i, k), 10) for k in (-1, 1)]; [tube(b, [(c[0] + k * .24, -.015, top + .003), (c[0] + k * .24, -.007, h / 2 + .036)], .0018, CANVAS, 6, s("c", i, k)) for k in (-1, 1)]
        for sx in (-1, 1):
            for sz in (-1, 1): p = A([c[0] + sx * (w / 2 + .023), y0 - .0255, sz * (h / 2 + .023)]); prism(b, [(-.026, -.026), (.026, -.026), (.026, .026), (-.026, .026)], (p, XZY), .004, BRASS, s("cb", i, sx, sz)); bolt(b, p + A([0, -.001, 0]), -Y, .006, s("cn", i, sx, sz))
    return res(b, [], pivot="wall plane in the middle of the centre panel; hang it at 1.55 m", view=dict(HV, **hung(0, 58, .96, .04, az=-100)), close=dict(at=(0, 0, 0), dist=1.35, az=-98, pitch=4), notes="One painted view of a bay across three framed panels, 2.72 x 1.0 m in all: a town on a headland, a bridge, boats with red sails and a low sun. Painted for this set. No collision.")

# ---------------------------------------------------------------- 1319 hall stand with bench
@lean(.5)
def hall_stand(seed):
    b = PBuf(); W, D, H = 1.34, .42, 1.98; hx = W / 2; s = lambda *k: key_seed(seed, *k); zs = .455; mat = BLUE
    for x in (-hx + .024, hx - .024): beam(b, (x, -.028, 0), (x, -.028, H), .048, .050, mat, s("p", x), up=X, **CK); beam(b, (x, -D + .028, 0), (x, -D + .028, .66), .048, .048, mat, s("pf", x), up=X, **CK); beam(b, (x, -D + .010, .675), (x, -.030, .675), .062, .030, OILED, s("ar", x), **OK); beam(b, (x, -D + .05, zs - .055), (x, -.05, zs - .055), .034, .095, mat, s("sr", x), **CK); beam(b, (x, -D + .05, .120), (x, -.05, .120), .030, .045, mat, s("sl", x), **CK); [beam(b, (x, y, zs), (x, y, .665), .022, .060, mat, s("sp", x, y), up=X, **CK) for y in (-.14, -.24)]
    beam(b, (-hx + .048, -D + .030, zs - .055), (hx - .048, -D + .030, zs - .055), .034, .095, mat, s("fr"), **CK); beam(b, (-hx + .048, -.030, zs - .055), (hx - .048, -.030, zs - .055), .034, .095, mat, s("br"), **CK); [beam(b, (-hx + .050, y, zs + .004), (hx - .050, y, zs + .004), .132, .024, OILED, s("sb", i), **OK) for i, y in enumerate((-D + .058, -D + .194, -D + .330))]
    n = 7; [beam(b, (x, -D + .035, .130), (x, -.035, .130), .030, .016, OILED, s("bs", i), **OK) for i, x in enumerate(np.linspace(-hx + .09, hx - .09, 13))]; [beam(b, (-hx + .048, y, .110), (hx - .048, y, .110), .026, .030, OILED, s("bl", y), **OK) for y in (-D + .06, -.06)]
    for z, h in ((zs + .065, .10), (1.06, .075), (1.52, .12), (H - .04, .08)): beam(b, (-hx + .048, -.026, z), (hx - .048, -.026, z), .030, h, mat, s("h", z), **CK)
    ms = np.linspace(-hx + .048, hx - .048, 5)
    for x in ms[1:-1]: beam(b, (x, -.026, zs + .11), (x, -.026, 1.03), .028, .060, mat, s("m", x), up=X, **CK); beam(b, (x, -.026, 1.09), (x, -.026, 1.47), .028, .060, mat, s("m2", x), up=X, **CK)
    prism(b, [(-hx + .04, zs + .05), (hx - .04, zs + .05), (hx - .04, H - .04), (-hx + .04, H - .04)], (A([0, -.022, 0]), XZY), .012, mat, s("bp"), uvang=np.pi / 2); beam(b, (-hx - .02, -.125, H + .010), (hx + .02, -.125, H + .010), .262, .024, OILED, s("ts"), **OK); [ts_bracket(b, x, H, s("tb", x), mat) for x in (-hx + .024, 0, hx - .024)]; rod(b, (-hx, -.235, H + .050), (hx, -.235, H + .050), .0055, BRASS, s("tr"), 10); [rod(b, (x, -.235, H + .02), (x, -.235, H + .052), .0055, BRASS, s("tq", x), 10) for x in (-hx, 0, hx)]
    xs = np.linspace(-.525, .525, 6)
    for i, x in enumerate(xs): plate(b, [A([x + u, -.0415, 1.52 + v]) for u, v in ((-.014, -.045), (.014, -.045), (.017, 0), (.014, .045), (-.014, .045), (-.017, 0))], -Y, .004, BRASS, s("hp", i)); tube(b, path(s("hu", i), [(x, -.044, 1.532), (x, -.075, 1.536), (x, -.105, 1.550), (x, -.124, 1.580), (x, -.127, 1.598)], 0, 18), np.linspace(.0062, .0046, 18), BRASS, 9, s("hv", i)); blob(b, (x, -.127, 1.604), (.0095,) * 3, BRASS, s("hk", i), 2, .02); tube(b, path(s("hl", i), [(x, -.044, 1.510), (x, -.062, 1.490), (x, -.080, 1.486), (x, -.092, 1.500), (x, -.094, 1.514)], 0, 16), np.linspace(.0056, .0042, 16), BRASS, 9, s("hm", i)); blob(b, (x, -.094, 1.518), (.0080,) * 3, BRASS, s("hn", i), 2, .02)
    cloak(b, (xs[0] + .02, -.090, 1.505), .36, .86, s("c1"), SAGEL); cloak(b, (xs[2], -.090, 1.505), .34, .78, s("c2"), WOOL, False); straw_hat(b, (xs[4] - .01, -.090, 1.520 - .055), .180, s("ht"), rot("x", 1.36) @ rot("z", .4)); basket_oval(b, (-.33, -.125, H + .023), .20, .55, .17, s("bk")); folded(b, (-.33, -.125, H + .05), .24, .15, .14, 3, s("bw"), CHECK); q = PBuf(); folded(q, (0, 0, 0), .34, .20, .12, 3, s("sc"), OCHL); b.merge(q.xform(rot("z", .08), A([.28, -.12, H + .023])))
    for k, (x, yaw) in enumerate(((-.42, .06), (-.30, -.04), (.20, .10), (.31, .02))): boot(b, (x, -.13, .1385), yaw, .27 if k < 2 else .21, s("bo", k), LEATHER if k < 2 else BROWNL)
    cushion(b, (.10, -D / 2 - .01, zs + .017), .86, .34, .060, s("cu"), STRIPE, SLATEL, None, 9., .007, [(x, 0.) for x in (-.26, 0, .26)], .0050)
    return res(b, [box_hull(-hx, hx, -D, 0, 0, zs + .016), box_hull(-hx, hx, -.05, 0, zs, H), box_hull(-hx - .02, hx + .02, -.256, 0, H - .01, H + .022)] + [box_hull(x - .03, x + .03, -D, 0, zs, .69) for x in (-hx + .024, hx - .024)], pivot="wall plane at floor level, middle of the stand; it faces -Y (Unreal: +Y)", view=dict(HV, az=-114, eye=1.5, fill=.86), close=dict(at=(-.2, -.15, 1.30), dist=1.25, az=-108, pitch=4), notes="Hall stand for a family: a bench 1.34 m wide with a slatted shelf for boots, a panelled back with six brass double hooks and a hat shelf, 2.0 m high, slate blue. Two cloaks, a hat, two pairs of boots, a basket and a cushion are part of the mesh.")
def ts_bracket(b, x, z, seed, mat): P = path(seed, [(x, -.050, z - .165), (x, -.070, z - .090), (x, -.130, z - .030), (x, -.215, z - .010)], 0, 14); T_ = np.gradient(P, axis=0); sweep(b, P, X, np.cross(T_, X), .024, .030, mat, seed, 10, 5.)

# ---------------------------------------------------------------- 1320 laundry trolley with three sacks
@lean(.6)
def hamper_trolley(seed):
    b = PBuf(); L, W, zt = 1.08, .46, .80; hx, hy = L / 2, W / 2; s = lambda *k: key_seed(seed, *k); zb = .125
    for x in (-hx + .018, hx - .018):
        for y in (-hy + .018, hy - .018): beam(b, (x, y, zb), (x, y, zt), .036, .036, OILED, s("p", x, y), up=X, **OK); castor(b, x, y, zb + .004, .034, s("c", x, y), .5 * np.sign(x) + y)
        beam(b, (x, -hy, zt + .013), (x, hy, zt + .013), .044, .028, OILED, s("te", x), **OK); beam(b, (x, -hy + .036, zb + .035), (x, hy - .036, zb + .035), .026, .050, OILED, s("be", x), **OK)
    for y in (-hy + .018, hy - .018): beam(b, (-hx + .04, y, zt + .013), (hx - .04, y, zt + .013), .036, .028, OILED, s("ts", y), **OK); beam(b, (-hx + .036, y, zb + .035), (hx - .036, y, zb + .035), .026, .050, OILED, s("bs", y), **OK)
    for x in (-hx / 3, hx / 3): beam(b, (x, -hy + .03, zt + .013), (x, hy - .03, zt + .013), .030, .026, OILED, s("tm", x), **OK)
    [beam(b, (x, -hy + .03, zb + .066), (x, hy - .03, zb + .066), .055, .012, OILED, s("sl", i), **OK) for i, x in enumerate(np.linspace(-hx + .06, hx - .06, 13))]; P = path(seed, [(hx - .010, -.17, zt + .010), (hx + .070, -.165, zt + .075), (hx + .100, -.12, zt + .105), (hx + .100, .12, zt + .105), (hx + .070, .165, zt + .075), (hx - .010, .17, zt + .010)], 0, 26); tube(b, P, .0125, OILED, 12, s("h")); n = 81; th = np.linspace(0, 2 * np.pi, n); wx = L / 3 / 2 - .030; wy = hy - .040; se = lambda t, p: (math.copysign(abs(math.cos(t)) ** (2 / p), math.cos(t)), math.copysign(abs(math.sin(t)) ** (2 / p), math.sin(t)))
    for i, (m, m2) in enumerate(((FLAX, LINEN), (SAGEL, FLAX), (STRIPE, SLATEL))):
        cx = (i - 1) * L / 3; g = np.random.default_rng(s("g", i)); H = zt - zb - .085; rows = []; lv = [(0, .30, 0), (.015, .72, 0), (.07, .90, 0), (.22, .98, .5), (.50, .97, .8), (.80, .95, .6), (.94, .97, .2), (1.0, 1.0, 0), (1.030, 1.05, 0), (1.040, 1.16, 0), (1.028, 1.27, 0), (.985, 1.30, .2), (.90, 1.315, .7), (.815, 1.32, 1.)]
        for k, (z, r, f) in enumerate(lv):
            row = []
            for t in th: c, d = se(t, 5.); w_ = 1 + f * (.045 * math.sin(11 * t + i) + .022 * math.sin(19 * t + 2)); rx = (wx * r if r <= 1 else wx + (r - 1) * .17) * w_; ry = (wy * r if r <= 1 else wy + (r - 1) * .17) * w_; row.append((cx + c * min(rx, L / 6 - .004 if r > 1 else 9), d * ry, zt - H + H * z + (.006 * math.sin(7 * t + i) if k == 13 else 0)))
            rows.append(row)
        sheet(b, A(rows)[:, ::-1], m, s("s", i), .0036, swap=True); prism(b, [(cx + wx * .33 * se(t, 5.)[0], wy * .33 * se(t, 5.)[1]) for t in th[:-1:5]], (A([0, 0, zt - H + .004]), X3), .004, m, s("sb", i)); hh = (.62, .30, .90)[i]; zf = zt - H + H * hh; prism(b, [(cx + wx * .93 * se(t, 4.)[0], wy * .93 * se(t, 4.)[1]) for t in th[:-1:4]], (A([0, 0, zf]), X3), .01, FLAX, s("in", i), grime=.7)
        for k in range(3): q = PBuf(); pillow_body(q, (0, 0, 0), .20, .16, .08, s("w", i, k), (m2, FLAX, CHECK)[k], 2.2, .016, .016); b.merge(q.xform(rot("z", g.uniform(0, 3)) @ rot("x", g.uniform(-.35, .35)), A([cx + (k - 1) * .055, (k % 2 * 2 - 1) * .065, zf + .026 + .010 * k])))
        c = (cx, -hy - .012, zt - .20); prism(b, [(c[0] - .045, c[2] - .028), (c[0] + .045, c[2] - .028), (c[0] + .045, c[2] + .028), (c[0] - .045, c[2] + .028)], (A([0, -hy - .040, 0]), XZY), .003, LEATHER, s("tg", i)); glyph(b, "wave", A([c[0], -hy - .0405, c[2]]), .055, s("gl", i), FLAX)
        tube(b, [(c[0], -hy - .040, c[2] + .024), (c[0], -hy - .034, c[2] + .10), (c[0], -hy - .010, zt + .034)], .0022, ROPE, 6, s("tc", i))
    return res(b, [box_hull(-hx, hx, -hy - .04, hy + .04, 0, zt + .04)], pivot="centre between the wheels at floor level; the handle is on +X", view=dict(HV, az=-122, eye=1.3, fill=.84), close=dict(at=(.1, -.2, .74), dist=1.05, az=-118, pitch=22), notes="Laundry trolley on four castors with three hanging sacks for sorting, 1.18 x 0.54 m, 0.91 m high, handle at one end, a leather tag on each sack.")
