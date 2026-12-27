"""Softer rooms, ORRA-1801 to 1810: more cloth, padding and rounded joinery for a sheltered room."""
from hv_base import *

# ---------------------------------------------------------------- 1801 box bed
XB = dict(L=2.12, D=1.00, H=2.12, zp=.42)
@lean(.55)
def box_bed(seed):
    b = PBuf(); L, D, H, zp = (XB[k] for k in ("L", "D", "H", "zp")); hx = L / 2; s = lambda *k: key_seed(seed, *k); mat = WHITE; yf = -D
    for x in (-hx + .012, hx - .012): boards(b, (x, yf + .05, .03), (x, -.022, .03), Z, H - .10, s("e", x), mat, (.13, .19), .024)
    boards(b, (hx - .010, -.012, .03), (-hx + .010, -.012, .03), Z, H - .10, s("bk"), mat, (.13, .19), .022)
    for x in (-hx + .032, hx - .032): beam(b, (x, yf + .030, 0), (x, yf + .030, H - .072), .060, .064, mat, s("p", x), up=X, **CK)
    fr = face((0, yf + .008, 0), (0, -1, 0)); rail(b, fr, -hx + .062, hx - .062, .075, .09, .034, mat, s("r0")); rail(b, fr, -hx + .062, hx - .062, .455, .10, .034, mat, s("r1")); w = (L - .124) / 4
    for i in range(1, 4): upright(b, fr, -hx + .062 + i * w, .115, .410, .070, .030, mat, s("m", i))
    prism(b, [(-hx + .06, .10), (hx - .06, .10), (hx - .06, .43), (-hx + .06, .43)], (pt(fr, 0, 0, -.014), fr[1]), .012, mat, s("pn")); beam(b, (-hx + .062, yf + .018, .512), (hx - .062, yf + .018, .512), .062, .018, OILED, s("sl"), **OK)              # smooth sill to sit on
    x0 = .80; arch_plate(b, yf + .012, -hx + .064, hx - .064, .522, H - .075, 0., x0, .522, 1.60, .225, .026, mat, s("ar")); arch_rim(b, yf + .009, 0., x0, .522, 1.60, .225, .045, .016, mat, s("am"), foot=False)
    glyph(b, "leaf", A([0, yf + .012, 1.925]), .13, seed, OILED)
    for k, (o, z0, h) in enumerate(((.010, H - .080, .030), (.034, H - .052, .026), (.054, H - .028, .028))): slab(b, [(-hx - o, yf + .002 - o), (hx + o, yf + .002 - o), (hx + o, 0), (-hx - o, 0)], (A([0, 0, z0 + h]), X3), h, mat, s("co", k), r=.007)
    [beam(b, (x, yf + .05, zp - .011), (x, -.03, zp - .011), .100, .020, OILED, s("s", i), **OK) for i, x in enumerate(np.linspace(-hx + .13, hx - .13, 11))]; [beam(b, (-hx + .03, y, zp - .045), (hx - .03, y, zp - .045), .030, .045, OILED, s("sb", y), **OK) for y in (yf + .062, -.045)]
    beam(b, (-hx + .115, yf + .10, 1.20), (-hx + .115, -.030, 1.20), .170, .020, OILED, s("sh"), **OK); beam(b, (-hx + .196, yf + .10, 1.222), (-hx + .196, -.030, 1.222), .010, .028, OILED, s("shl"), **OK); [book(b, (-hx + .180, -.20 - .034 * i, 1.2105), rot("z", np.pi / 2), .20 + .012 * (i % 2), .13, .028, d, s("bk", i)) for i, d in enumerate((1, 4, 2))]
    c = A([-hx + .115, -.52, 1.2105]); rnd(b, [(0, 0), (.040, 0), (.043, .006), (.018, .012), (.013, .020), (.013, .050), (.017, .055), (.0125, .058), (0, .050)], c, BRASS, s("cs"), 24); rod(b, c + Z * .050, c + Z * .118, .0105, WAX, s("cn"), 14); rod(b, c + Z * .117, c + Z * .126, .0012, STOVE, s("wk"), 6)
    bar(b, (-hx + .026, yf + .085, 1.845), (hx - .026, yf + .085, 1.845), .0125, s("rod"), BRASS, 14, 0., 0.)
    for sg in (-1, 1): xs = (-.94, -.03) if sg < 0 else (.03, .94); tied(b, *xs, sg * .87, 1.832, .545, .52, yf + .088, s("cu", sg), SPRIG, .110, .20, 8, .0040, .020, -.030, nz_=36); tieback(b, sg * .87, yf + .088, 1.832 - 1.287 * .52, .072, .046, s("tb", sg), ROPE, sg, .0075); [loop(b, (xs[0] + (xs[1] - xs[0]) * (k + .5) / 7, yf + .085, 1.841), .0195, .0026, X, BRASS, s("rg", sg, k), 16, 6) for k in range(7)]
    return res(b, [box_hull(-hx, hx, yf, 0, 0, zp), box_hull(-hx, hx, yf, yf + .06, zp, .52), box_hull(-hx, -hx + .05, yf, 0, zp, H), box_hull(hx - .05, hx, yf, 0, zp, H), box_hull(-hx, hx, -.04, 0, zp, H), box_hull(-hx, hx, yf, 0, 1.83, H), box_hull(-hx, -x0, yf, yf + .06, .5, 1.83), box_hull(x0, hx, yf, yf + .06, .5, 1.83)], pivot=WF, connections=[("bedding", (0, -.485, zp), (0, 0, 1))], view=dict(HV, eye=1.5, fill=.88), close=dict(at=(-.55, -.9, 1.10), dist=1.45, az=-100, pitch=4), notes="Bed in a cupboard of its own for a sheltered room, 2.12 x 1.00 m, 2.12 m high: boarded all round, a rounded opening 1.60 m wide, printed curtains tied back on a brass rod, a shelf for a candle at the head end (-X). The curtains are part of the mesh.")
@lean(.65)
def box_bedding(seed):
    b = PBuf(); hx, hy = .960, .405; pillow_body(b, (0, 0, .075), 2 * hx, 2 * hy, .15, seed, STRIPE, power=9., puff=.006); bed_cover(b, hx, hy, .152, .070, seed, FLAX, -.90, foot=False, r=.040, amp=.003, puff=0., nx=48, ny=26)
    def q(x, y): u, v = (x - .20) / .66, y / .425; e = np.clip(min(1 - abs(u), 1 - abs(v)) * 5, 0, 1); return .172 + (.075 * math.sin(e * np.pi / 2) ** .7) * (.72 + .28 * abs(math.sin((x - .20) * np.pi / .33) * math.sin(y * np.pi / .2125)) ** .45) + .006 * float(noise3(A([[x * 5, y * 5, 2.]]), seed % 89)[0])
    lay(b, q, np.linspace(-.46, .86, 49), np.linspace(-.425, .425, 33), QSAGE, seed + 1, .016); E = superell(.655, .420, 9., 80) + [.20, 0]; tube(b, np.c_[E, 0 * E[:, 0] + .178], .0062, SAGEL, 7, seed + 2, closed=True)
    G = A([[(x + .005 * math.sin(y * 12), y, .182 + .055 * math.sin(np.clip(i / 4, 0, 1) * np.pi / 2) ** .8 + .003 * math.sin(y * 11 + i)) for y in np.linspace(-hy + .006, hy - .006, 28)] for i, x in enumerate(np.linspace(-.60, -.36, 8))]); sheet(b, G, GREYL, seed + 3, .010)
    pillow_body(b, (-.76, 0, .225), .40, .66, .15, seed + 4, GREYL, 2.6, .006, .007); M = rot("y", .55); cushion(b, (-.545, .06, .248), .13, .42, .13, seed + 5, OCHL, FLAX, M, 2.6, .006)
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .24)], pivot="centre of the underside; the pillow is on -X", view=dict(HV, eye=1.2), close=dict(at=(-.4, -.2, .2), dist=1.05, az=-112, pitch=24), notes="Mattress, washed linen and a thick quilted sage eiderdown with pillow and roll, 1.92 x 0.85 m, for the box bed.")

# ---------------------------------------------------------------- 1802 padded double bed
PB = dict(L=2.10, W=1.56, zp=.36)
def top_(u): return .80 + .40 * math.sqrt(max(0., 1 - (abs(u) / .80) ** 2.6))
@lean(.7)
def padded_bed(seed):
    b = PBuf(); L, W, zp = PB["L"], PB["W"], PB["zp"]; hx, hy = L / 2, W / 2; s = lambda *k: key_seed(seed, *k); xb = -hx + .040; us = np.linspace(-hy, hy, 41); fr = face((xb, 0, 0), (1, 0, 0))
    out_ = [(-hy, .16)] + [(hy, .16)] + [(q, top_(q)) for q in us[::-1]]; slab(b, out_, (A([xb, 0, 0]), fr[1]), .030, OILED, s("hb"), r=.008)                        # board behind the padding
    in_ = lambda q: top_(q / (hy - .035) * hy) - .040; T = [(u, v) for k, v in enumerate((.46, .64, .82, 1.0)) for u in (np.linspace(-.54, .54, 5) if k % 2 == 0 else np.linspace(-.405, .405, 4)) if v < in_(u) - .09]
    def pad(u, t):
        v = .30 + (in_(u) - .30) * t; e = min(u + hy - .035, hy - .035 - u, v - .30, in_(u) - v); h = .062 * math.sin(min(1, max(0, e) / .055) * np.pi / 2) ** .7
        for x, y in T: d = math.hypot(u - x, v - y); h -= .030 * math.exp(-(d / .030) ** 2) * (h > .02)
        for (x, y), (p, q) in SE: L2 = (p - x) ** 2 + (q - y) ** 2; k = np.clip(((u - x) * (p - x) + (v - y) * (q - y)) / L2, 0, 1); d = math.hypot(u - x - k * (p - x), v - y - k * (q - y)); h -= .013 * math.exp(-(d / .013) ** 2) * (h > .02)
        return pt(fr, u, v, max(h, .003))
    SE = [(p, q) for i, p in enumerate(T) for q in T[i + 1:] if .15 < math.hypot(p[0] - q[0], p[1] - q[1]) < .245 and abs(p[1] - q[1]) > .05]
    G = A([[pad(u, t) for t in np.linspace(0, 1, 51)] for u in np.linspace(-hy + .035, hy - .035, 85)]); sheet(b, G, SAGEL, s("pd"), .005); [rnd(b, [(0, 0), (.0125, 0), (.0135, .003), (.009, .007), (0, .008)], pt(fr, x, y, .026), SAGEL, s("bt", i), 14, axis=X) for i, (x, y) in enumerate(T)]
    rim_ = [pt(fr, q, in_(q) + .004, .006) for q in np.linspace(-hy + .035, hy - .035, 41)]; tube(b, [pt(fr, -hy + .035, .30, .006)] + rim_ + [pt(fr, hy - .035, .30, .006)], .0060, OCHL, 8, s("cd"))
    for y in (-hy + .028, hy - .028): slab(b, [(-hx + .05, zp - .20), (hx - .10, zp - .20), (hx - .05, zp - .15), (hx - .05, zp - .02), (-hx + .05, zp - .02)], (A([0, y - .018, 0]), XZY), .036, OILED, s("sr", y), r=.010)
    slab(b, [(-hy + .07, zp - .20), (hy - .07, zp - .20), (hy - .02, zp - .15), (hy, zp - .06)] + [(q, zp + .015 + .055 * math.cos(q / hy * np.pi / 2)) for q in np.linspace(hy, -hy, 25)] + [(-hy, zp - .06), (-hy + .02, zp - .15)], (A([hx, 0, 0]), face((0, 0, 0), (1, 0, 0))[1]), .044, OILED, s("ft"), r=.014)
    for x in (-hx + .07, hx - .10):
        for y in (-hy + .075, hy - .075): rnd(b, [(0, 0), (.017, 0), (.022, .008), (.026, .045), (.036, .095), (.040, .120), (.030, .135), (.030, zp - .16), (0, zp - .16)], (x, y, 0), OILED, s("lg", x, y), 26, along=True)
    [beam(b, (-hx + .06, y, zp - .062), (hx - .05, y, zp - .062), .034, .050, OILED, s("cl", y), **OK) for y in (-hy + .066, 0., hy - .066)]; [beam(b, (x, -hy + .05, zp - .028), (x, hy - .05, zp - .028), .095, .018, OILED, s("s", i), **OK) for i, x in enumerate(np.linspace(-hx + .14, hx - .14, 12))]; bar(b, (0, 0, 0), (0, 0, zp - .085), .024, s("mid"), OILED, 14, 0., 0.)
    return res(b, [box_hull(-hx + .04, hx, -hy, hy, .12, zp), box_hull(-hx, -hx + .11, -hy, hy, 0, .86), [(x, y, z) for x in (-hx, -hx + .11) for y, z in ((-.72, .8), (.72, .8), (-.55, 1.08), (.55, 1.08), (-.2, 1.2), (.2, 1.2))], box_hull(hx - .16, hx - .04, -hy + .02, hy - .02, 0, .13)], pivot="centre at floor level; the head end is on -X", connections=[("bedding", (.02, 0, zp - .018), (0, 0, 1))], view=dict(HV, az=-52, eye=1.4, fill=.86), close=dict(at=(-.95, -.35, .85), dist=1.35, az=-40, pitch=6), notes="Double bed with a rounded headboard padded in sage linen and buttoned in diamonds, soft rounded rails and turned feet, 2.10 x 1.56 m, headboard 1.20 m high. The bedding is a separate mesh.")
@lean(.6)
def padded_bedding(seed):
    b = PBuf(); hx, hy = .960, .720; pillow_body(b, (0, 0, .095), 2 * hx, 2 * hy, .19, seed, STRIPE, power=9., puff=.006); bed_cover(b, hx, hy, .192, .150, seed, FLAX, -.88, foot=True, r=.045, amp=.010, puff=0., nx=54, ny=56)
    pu = lambda x, y: abs(math.sin((x + .30) * np.pi / .26) * math.sin(y * np.pi / .26)) ** .45; m = len(b.V); bed_cover(b, hx + .012, hy + .012, .204, .105, seed + 1, QOCH, -.34, foot=True, r=.055, t=.020, amp=.008, puff=.016, patch=.26, nx=66, ny=72)
    G = A([[(x + .007 * math.sin(y * 9), y, .240 + .016 * math.sin(i * .62) + .003 * math.sin(y * 9 + i)) for y in np.linspace(-hy - .012, hy + .012, 44)] for i, x in enumerate(np.linspace(-.33, -.56, 7))]); sheet(b, G, GREYL, seed + 2, .014)
    for k, y in enumerate((-.36, .36)): pillow_body(b, (-.765, y, .275), .42, .64, .15, seed + 3 + k, GREYL, 2.6, .006, .007); M = rot("z", (-.12, .16)[k]) @ rot("y", 1.02); cushion(b, (-.60 + .01 * k, y * .82, .30), .40, .42, .13, seed + 6 + k, (SPRIG, SAGEL)[k], (SAGEL, OCHL)[k], M, 2.8, .010)
    f = lambda x, y: .262 + .014 * math.sin(y * 7 + 1) * math.sin(x * 9) + .010 * math.sin(x * 31 + y * 3); lay(b, f, np.linspace(.36, .84, 22), np.linspace(-.60, .58, 40), KNIT, seed + 9, .014, R=rot("z", .05))
    return res(b, [box_hull(-hx - .02, hx + .04, -hy - .05, hy + .05, 0, .24)], pivot="centre of the underside; the pillows are on -X", view=dict(HV, az=-52, eye=1.4), close=dict(at=(-.5, -.3, .28), dist=1.35, az=-60, pitch=24), notes="Mattress, washed linen, a thick ochre quilt with large puffs, two pillows, two cushions and a knitted throw at the foot, 2.0 x 1.55 m, for the padded bed.")

# ---------------------------------------------------------------- 1803 thick mat folded in three
@lean(.75)
def folded_mat(seed):
    b = PBuf(); W, D, t = .74, .66, .078; r = t / 2 + .003; g = np.random.default_rng(seed); P = []                            # one thick quilt that runs back and forth
    for k in range(3):
        z = t / 2 + .002 + k * (t + .006); y = np.linspace(D / 2 - r, -D / 2 + r, 15) * (1 if k % 2 == 0 else -1); P += [(q, z + .004 * math.sin(q * 9 + k * 2) * (k > 0)) for q in y]
        if k < 2: sg = -1 if k % 2 == 0 else 1; P += [(sg * (D / 2 - r + r * .9 * math.cos(q)), z + r + r * math.sin(q)) for q in np.linspace(-np.pi / 2, np.pi / 2, 9)[1:-1]]
    P = A(P); q = PBuf(); xs = np.linspace(-1, 1, 25); T_ = np.gradient(P, axis=0); N_ = np.stack([-T_[:, 1], T_[:, 0]], 1); N_ /= np.linalg.norm(N_, axis=1)[:, None]; o = lambda x: (1 - abs(x) ** 9) ** .5; pf = lambda x, j: .006 * abs(math.sin(x * W / .2 * np.pi) * math.sin(j * np.pi / 5)) ** .6
    up_ = A([[(x * W / 2, *(P[j] + N_[j] * (max(.010, t * .47 * o(x)) + pf(x, j) * (abs(x) < .95)))) for j in range(len(P))] for x in xs]); lo = A([[(x * W / 2, *(P[j] - N_[j] * (max(.010, t * .47 * o(x)) + pf(x, j) * (abs(x) < .95)))) for j in range(len(P))] for x in xs]); lo[..., 2] = np.maximum(lo[..., 2], .001)
    ring_ = np.concatenate([up_, lo[::-1]], 0); ring_ = np.concatenate([ring_, ring_[:1]], 0); sheet(q, ring_, QUILTED, seed, .003)
    for j, sx, F_ in ((0, -1, np.stack([-X, Z, Y], 1)), (len(P) - 1, 1, XZY)): c = np.concatenate([up_[:, j], lo[::-1, j]]); prism(q, ccw([(sx * v[0], v[2]) for v in c]), (A([0, c[0, 1] - sx * .001, 0]), F_), .004, QUILTED, seed + j)
    for sx in (0, 24): tube(q, up_[sx] * .5 + lo[sx] * .5, .0105, OCHL, 8, seed + sx)
    b.merge(q); zt = 3 * t + .018; pillow_body(b, (.02, .01, zt + .058), .54, .38, .125, seed + 3, SPRIG, 2.6, .007, .008)
    girdle(b, (0, 0, 0), X, .0, .0016, LINEN, seed + 4, .06, 64, w=.030, zmin=.0018); top = max(float(v[np.abs(v[:, 0]) < .05, 2].max()) for v in b.V if (np.abs(v[:, 0]) < .05).any()); tie_bow(b, (0, -.03, top - .001), (0, 1, .02), (0, 0, 1), seed + 5, LINEN, 1.5, .017, .10) 
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, zt), box_hull(-.25, .29, -.18, .20, zt, zt + .12)], pivot=LIE, view=dict(HV, **small(.18, 58, .82, .42, az=-122)), close=dict(at=(.1, -.2, .22), dist=.72, az=-118, pitch=22), notes="Guest mat, 1.9 m long and 8 cm thick when open, quilted linen folded in three, with a printed pillow on top and a cloth band with a bow. One mesh, it does not unfold.")

# ---------------------------------------------------------------- 1804 stand with three soft throws
@lean(.6)
def quilt_stand(seed):
    b = PBuf(); W = .86; s = lambda *k: key_seed(seed, *k); rails = [(-.115, .66), (.115, .66), (0., .93)]
    for x in (-W / 2, W / 2):
        fr = face((x, 0, 0), (np.sign(x), 0, 0)); y = lambda v: v * np.sign(x); slab(b, [(-.030, .10), (.030, .10), (.026, .40), (.052, .55), (.150, .635), (.150, .690), (.120, .700), (.055, .665), (.030, .74), (.034, .90), (.036, .960), (0, .985), (-.036, .960), (-.034, .90), (-.030, .74), (-.055, .665), (-.120, .700), (-.150, .690), (-.150, .635), (-.052, .55), (-.026, .40)], (A([x + np.sign(x) * .012, 0, 0]), fr[1]), .024, OILED, s("e", x), r=.007, uvang=np.pi / 2)
        slab(b, [(-.190, 0), (-.110, 0), (-.090, .022), (.090, .022), (.110, 0), (.190, 0), (.195, .035), (.110, .075), (.050, .112), (-.050, .112), (-.110, .075), (-.195, .035)], (A([x + np.sign(x) * .017, 0, 0]), fr[1]), .034, OILED, s("f", x), r=.007)
    [bar(b, (-W / 2, y, z), (W / 2, y, z), .0125, s("r", i), OILED, 14, .0003, 0.) for i, (y, z) in enumerate(rails)]; beam(b, (-W / 2, 0, .200), (W / 2, 0, .200), .020, .060, OILED, s("st"), up=Z, **OK)
    G0 = over(b, -.36, .30, *rails[0], .44, .28, KNIT, s("a"), .0125, .013, .008, 1.7); G1 = over(b, -.27, .37, *rails[1], .30, .42, CHECK, s("b"), .0125, .008, .007, 2.); G2 = over(b, -.33, .33, *rails[2], .23, .22, QOCH, s("c"), .0125, .018, .006, 1.4)
    for G, j, m, L, k in ((G0, 0, FLAX, .055, 24), (G1, -1, OCHL, .050, 26)): fringe(b, G[:, j], (0, 0, -1), L, m, s("fr", L), k, .0028)
    return res(b, [box_hull(-W / 2 - .02, W / 2 + .02, -.20, .20, 0, .10), box_hull(-W / 2 - .02, W / 2 + .02, -.15, .15, .10, .70), box_hull(-W / 2 - .02, W / 2 + .02, -.05, .05, .70, .985)], view=dict(HV, eye=1.1, fill=.84), pivot="centre at floor level; both long sides can be seen", close=dict(at=(-.1, -.15, .72), dist=.95, az=-118, pitch=12), notes="Wooden stand with shaped ends for the blankets of a room: a thick knitted throw, a check blanket and a quilted one over three rails. 0.90 x 0.39 m, 0.99 m high; about 11 cm stay free under the lowest hem.")

# ---------------------------------------------------------------- 1805 two pillows with a frill
@lean(.8)
def frilled_pillows(seed):
    b = PBuf(); g = np.random.default_rng(seed)
    def one(L, W, H, mat, fr_, sd, pw=2.6):
        q = PBuf(); pillow_body(q, (0, 0, 0), L, W, H, sd, mat, pw, .008, .008); E = superell(L / 2 * .985, W / 2 * .985, pw, 72); T_ = np.roll(E, -1, 0) - np.roll(E, 1, 0); N = np.stack([T_[:, 1], -T_[:, 0], 0 * T_[:, 0]], 1); N /= np.linalg.norm(N, axis=1)[:, None]; frill(q, np.c_[E, 0 * E[:, 0]], N, .050, sd + 1, fr_, 46, .0085); return q
    q = one(.70, .46, .17, GREYL, FLAX, seed + 1); b.merge(q.xform(rot("z", .04), A([0, 0, .078]))); q = one(.46, .40, .15, SPRIG, SAGEL, seed + 5, 3.0); q.deform(lambda V: V + np.c_[0 * V[:, 0], 0 * V[:, 0], -.12 * V[:, 0] ** 2]); b.merge(q.xform(rot("z", -.22) @ rot("y", -.06), A([.02, -.01, .216]))); lo = min(float(v[:, 2].min()) for v in b.V); b.deform(lambda V: V - [0, 0, lo])
    return res(b, [box_hull(-.36, .36, -.25, .25, 0, .15), box_hull(-.22, .26, -.21, .19, .15, .30)], pivot=LIE, view=dict(HV, **small(.13, 58, .84, .40, az=-122)), close=dict(at=(.1, -.15, .16), dist=.62, az=-118, pitch=24), notes="Large washed-linen pillow, 0.70 x 0.46 m, with a small printed one on top, both with a gathered frill. One mesh.")

# ---------------------------------------------------------------- 1806 wardrobe with a curtain front
@lean(.55)
def curtain_wardrobe(seed):
    b = PBuf(); W, D, H = 1.16, .58, 2.00; hx, hy = W / 2, D / 2; s = lambda *k: key_seed(seed, *k); mat = GREEN; z0, z1 = .335, 1.86
    for x in (-hx + .012, hx - .012): boards(b, (x, -hy + .05, .07), (x, hy, .07), Z, H - .16, s("s", x), mat, (.12, .18), .024)
    boards(b, (hx - .010, hy - .008, .07), (-hx + .010, hy - .008, .07), Z, H - .16, s("bk"), OILED, (.13, .19), .014)
    for x in (-hx + .034, hx - .034): rnd(b, [(0, 0), (.030, 0), (.034, .012), (.030, .030), (.026, .036), (.031, .060), (.031, .32), (.027, .335), (.027, 1.70), (.031, 1.715), (.031, H - .115), (0, H - .115)], (x, -hy + .034, 0), mat, s("p", x), 26, along=True)
    slab(b, [(-hx + .02, -hy + .03), (hx - .02, -hy + .03), (hx - .02, hy - .015), (-hx + .02, hy - .015)], (A([0, 0, z0]), X3), .022, OILED, s("fl"), r=.004); fr = face((0, -hy + .020, 0), (0, -1, 0)); rail(b, fr, -hx + .06, hx - .06, .090, .050, .030, mat, s("pl")); drawer(b, fr, -hx + .066, hx - .066, .120, .306, mat, s("dr"), "wood")
    u = np.linspace(-hx - .020, hx + .020, 33); slab(b, [(-hx - .020, 1.80), (-hx + .070, 1.80), (-hx + .110, 1.770)] + [(q, 1.770 + .045 * math.sin((q + hx - .11) / (W - .22) * np.pi)) for q in np.linspace(-hx + .11, hx - .11, 19)[1:-1]] + [(hx - .110, 1.770), (hx - .070, 1.80), (hx + .020, 1.80)] + [(q, H - .055 + .125 * math.cos(q / (hx + .02) * np.pi / 2) ** 1.2) for q in u[::-1]], (A([0, -hy - .002, 0]), XZY), .030, mat, s("hd"), r=.008); glyph(b, "leaf", A([0, -hy - .002, 1.945]), .12, seed, OILED)
    P_ = [(q, H - .050 + .125 * math.cos(q / (hx + .02) * np.pi / 2) ** 1.2) for q in u]; q = A([(x, z) for x, z in P_]); [sweep(b, np.c_[q[:, 0], 0 * q[:, 0] + y, q[:, 1] + dz], np.broadcast_to(Y, (33, 3)), nrm_rows(np.cross(np.gradient(np.c_[q[:, 0], 0 * q[:, 0], q[:, 1]], axis=0), Y)), w, h, mat, s("mo", k), 10, 6.) for k, (y, dz, w, h) in enumerate(((-hy - .016, .008, .060, .020), (-hy - .026, .026, .078, .018)))]
    slab(b, [(-hx, -hy + .012), (hx, -hy + .012), (hx, hy), (-hx, hy)], (A([0, 0, H - .085]), X3), .020, OILED, s("tp"), r=.004)
    xs, xp = -.05, .285; beam(b, (-hx + .02, .03, 1.74), (hx - .02, .03, 1.74), D - .12, .018, OILED, s("hs"), up=Z, **OK); [beam(b, (.03, .03, z), (hx - .024, .03, z), D - .12, .018, OILED, s("sh", z), up=Z, **OK) for z in (.70, 1.06, 1.40)]; beam(b, (.022, .03, z0), (.022, .03, 1.735), .018, D - .12, OILED, s("dv"), up=Y, **OK)
    for k, (x, z, w, h, n, m) in enumerate(((.17, .7095, .24, .15, 4, FLAX), (.42, .7095, .22, .11, 3, CHECK), (.18, 1.0695, .26, .12, 3, GREYL), (.43, 1.0695, .20, .16, 4, SAGEL), (.30, 1.4095, .34, .14, 3, WOOL), (.18, z0 + .001, .25, .12, 3, SLATEL))): q = PBuf(); folded(q, (0, 0, 0), w, .34, h, n, s("fo", k), m, .003); b.merge(q.xform(np.eye(3), A([x, -.02, z])))
    bar(b, (-hx + .022, .03, 1.655), (.018, .03, 1.655), .011, s("rl"), BRASS, 12, 0., 0.); [garment(b, (x, .03, 1.655), W_, H_, s("ga", x), m) for x, m, W_, H_ in ((-.13, WOOL, .40, .98), (-.24, OCHL, .38, .86), (-.35, SLATEL, .40, 1.04))]; yr = -hy + .062; bar(b, (-hx + .030, yr, 1.835), (hx - .030, yr, 1.835), .0085, s("cr"), BRASS, 12, 0., 0.)
    drape(b, -hx + .055, -.03, 1.822, z0 + .012, yr, s("c0"), SPRIG, 9, .016, .0036, 1.15, hem=.004); tied(b, .02, hx - .055, hx - .115, 1.822, z0 + .012, .55, yr, s("c1"), SPRIG, .100, .19, 8, .0036, .016, 9., nz_=40); tieback_(b, hx - .115, yr, 1.822 - 1.475 * .55, .060, .040, s("tb"))
    for k in range(14): x = np.interp(k, [0, 6, 7, 13], [-hx + .09, -.06, .06, hx - .09]); loop(b, (x, yr, 1.831), .0140, .0022, X, BRASS, s("rg", k), 14, 5)
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, H - .08), box_hull(-.40, .40, -hy - .03, -hy + .04, H - .08, H + .06)], pivot=FLOOR, view=dict(HV, eye=1.5, fill=.88), close=dict(at=(.28, -.3, 1.15), dist=1.3, az=-104, pitch=5), notes="Wardrobe without doors for a sheltered bedroom: rounded corner posts, an arched head with a carved leaf, printed curtains on a brass rod, the right one tied back in front of shelves with folded linen. 1.20 x 0.61 m, 2.10 m high, one drawer. Curtains and drawer are part of the mesh.")
def tieback_(b, x, y, z, wx, wy, seed, mat=ROPE):
    """Cord round a gathered curtain, tied in front, with a tassel; needs no hook."""
    a = np.arange(26) * 2 * np.pi / 26; tube(b, np.stack([x + wx * np.cos(a), y + wy * np.sin(a), z + .010 * np.cos(a)], 1), .0065, mat, 7, seed, closed=True); tassel(b, (x - wx * .25, y - wy - .008, z), .12, seed, mat)
def garment(b, p, W, H, seed, mat, D=.07):
    """Coat or shirt on a wooden hanger seen from its side: hangs across the rail (width along Y)."""
    p = A(p, float); tube(b, path(seed, [p + A([0, 0, -.075]), p + A([0, 0, -.040]), p + A([0, .014, -.012]), p + A([0, .012, .010]), p + A([0, 0, .0155]), p + A([0, -.012, .010])], 0, 16), .0024, IRON, 6, seed); y = np.linspace(-W / 2, W / 2, 9); tube(b, np.stack([0 * y, y, -.078 - .055 * np.abs(y / (W / 2)) ** 1.5], 1) + p, .0085, OILED, 8, seed + 1)
    th = np.linspace(0, 2 * np.pi, 41); rows = []
    for k, (z, ry, rx) in enumerate([(.066, .16, .20), (.075, .34, .30), (.100, .72, .42), (.130, 1.02, .55), (.20, 1.05, .80), (.45, .98, .95), (.75, 1.05, 1.05), (1.0, 1.12, 1.15)]): f = .10 + .20 * (z > .3) * z; rows.append([(p[0] + D / 2 * rx * math.copysign(abs(math.cos(t)) ** .8, math.cos(t)) * (1 + f * math.sin(6 * t + 1.3 * z)) + .008 * math.sin(z * 5 + seed % 7), p[1] + W / 2 * ry * math.sin(t) * (1 + .3 * f * math.sin(9 * t + 1)), p[2] - z * H - (.018 * math.sin(3 * t + 1) if k == 7 else 0)) for t in th])
    sheet(b, A(rows), mat, seed + 2, .0045)
    for s_ in (-1, 1): y1 = s_ * W / 2 * .96; q = path(seed + s_, [(p[0], p[1] + y1 * .92, p[2] - .155), (p[0] - .012, p[1] + y1 * 1.06, p[2] - .30), (p[0] - .016, p[1] + y1 * 1.05, p[2] - .52), (p[0] - .010, p[1] + y1 * .98, p[2] - .64)], 0, 12); tube(b, q, np.interp(np.linspace(0, 1, 12), [0, .3, 1], [.034, .036, .030]) * D / .07 * .9, mat, 12, key_seed(seed, s_))

# ---------------------------------------------------------------- 1807 bow-fronted chest
@lean(.65)
def bow_chest(seed):
    b = PBuf(); W, D, H = 1.00, .46, .84; hx, hy = W / 2, D / 2; s = lambda *k: key_seed(seed, *k); mat = OILED; bw = lambda x, o=0.: -hy - o - .085 * (1 - (x / hx) ** 2); us = np.linspace(-1, 1, 25)
    def plan(o, xm): return [(x, bw(x, o)) for x in us * xm]
    top_ = lambda z, t, o, k, r=.008: slab(b, plan(o, hx + o) + [(hx + o, hy), (-hx - o, hy)], (A([0, 0, z]), X3), t, OILED, s("t", k), r=r)
    for x in (-hx + .012, hx - .012): boards(b, (x, -hy + .004, .10), (x, hy - .012, .10), Z, H - .13, s("s", x), mat, (.14, .22), .024, tongue=False)
    boards(b, (hx - .010, hy - .008, .10), (-hx + .010, hy - .008, .10), Z, H - .13, s("bk"), OILED, (.14, .2), .012); hs = [.205, .180, .160, .140]; z = .116; xm = hx - .030
    bands = lambda z0, t, o0, o1, k, r=.004: slab(b, plan(o1, xm) + plan(-o0, xm)[::-1], (A([0, 0, z0 + t]), X3), t, mat, s("b", k), r=r)
    for x in (-hx + .024, hx - .024): beam(b, (x, bw(x) + .017, .10), (x, bw(x) + .017, H - .03), .030, .036, mat, s("st", x), up=X, **OK)
    bands(z - .016, .014, .030, .002, "r0")
    for i, h in enumerate(hs):
        o = .012 if i != 2 else .115; bands(z + .003, h - .018, .012 if i != 2 else -.095, o, ("d", i), .005); z += h; bands(z - .013, .012, .030, .002, ("r", i))
        if i == 2: [beam(b, (x, bw(x, o) + .02, z - .10), (x, bw(x) + .03, z - .10), .012, h - .045, OILED, s("ds", x), up=Z, **OK) for x in (-xm + .015, xm - .015)]; q = PBuf(); folded(q, (0, 0, 0), .60, .11, .085, 3, s("fo"), GREYL, .002); b.merge(q.xform(np.eye(3), A([.03, -.310, z - h + .0175]))); slab(b, plan(.098, xm - .008) + plan(-.05, xm - .008)[::-1], (A([0, 0, z - h + .017]), X3), .012, PINE, s("db"), r=.002)
        for x in (-.27, .27): n = unit(A([.17 * x / hx ** 2, -1., 0])); knob_(b, (x, bw(x, o) + .001, z - h / 2 - .004), n, s("k", i, x), BRASS, 1.05)
    bands(z - .003, H - .020 - z, .030, .002, "rt")                                                                                # rail under the top
    for x in (-hx + .05, hx - .05): [rnd(b, [(0, 0), (.026, 0), (.034, .010), (.036, .030), (.028, .046), (.024, .052), (.030, .066), (.030, .104), (0, .104)], (x, y, 0), OILED, s("f", x, y), 24) for y in (-hy - .004, hy - .05)]
    slab(b, plan(.006, hx + .004) + [(hx + .004, hy - .004), (-hx - .004, hy - .004)], (A([0, 0, .102]), X3), .036, mat, s("bs"), r=.008); top_(H - .002, .020, .004, "u"); top_(H + .022, .025, .022, "v", .010); zt = H + .022
    w = .30; ex = hx + .024; X_ = np.r_[np.linspace(-ex - .19, -ex - .012, 7), np.linspace(-ex, ex, 23), np.linspace(ex + .012, ex + .19, 7)]; f = lambda q: (q, zt + .0022) if abs(q) <= ex else (math.copysign(ex + .006 + .010 * min(1, (abs(q) - ex) / .06), q), zt - (abs(q) - ex) + .004); G = A([[(f(q)[0], -.055 + v + .003 * math.sin(q * 30), f(q)[1] + .0016 * math.sin(q * 26 + v * 20) * (abs(q) < ex - .05)) for v in np.linspace(-w / 2, w / 2, 13)] for q in X_]); sheet(b, G, FLAX, s("ru"), .0026); [fringe(b, G[e], (0, 0, -1), .05, FLAX, s("fg", e), 20, .0022) for e in (0, -1)]
    c = A([0, .10, zt]); slab(b, [(p[0], p[1]) for p in superell(.150, .070, 2.6, 32)], (c + Z * .024, X3), .020, OILED, s("mb"), r=.007)                                    # small swing mirror
    for x in (-.128, .128): rnd(b, [(0, 0), (.013, 0), (.013, .010), (.008, .018), (.0085, .10), (.011, .17), (.0075, .20), (.0075, .215), (.011, .226), (.010, .238), (0, .246)], c + A([x, 0, .022]), OILED, s("mp", x), 18, along=True); rod(b, c + A([x, 0, .195]), c + A([x * .84, -.002, .195]), .0035, BRASS, s("mv", x), 10)
    q = PBuf(); fp = [(0, 0), (.016, 0), (.018, .006), (.014, .013), (.005, .013), (0, .008)]; frame_oval(q, .092, .128, fp, OILED, s("mf"), 0., (0, 0), 44); picture(q, [(p[0], p[1]) for p in superell(.0935, .1295, 2., 44)], .004, MIRROR, (0, 0, 1, 1), s("mg")); b.merge(q.xform(rot("x", -.14), c + A([0, .004, .215])))
    return res(b, [[(x, y, z_) for z_ in (0, H + .022) for x, y in ((-hx - .02, hy), (hx + .02, hy), (-hx - .02, -hy - .02), (hx + .02, -hy - .02), (-.25, bw(.25, .02)), (.25, bw(.25, .02)))], box_hull(-.15, .15, .03, .17, H + .02, H + .39)], pivot=FLOOR, view=dict(HV, eye=1.35, fill=.84), close=dict(at=(.05, -.3, .72), dist=1.05, az=-112, pitch=14), notes="Chest with a softly curved front, 1.04 x 0.57 m, 0.86 m high, with brass knobs, a linen runner and a small oval swing mirror. The third drawer stands open with folded linen. Set the mirror slot to a reflective material if the project has one.")

# ---------------------------------------------------------------- 1808 round table with a cloth to the floor
@lean(.7)
def cloth_table(seed):
    b = PBuf(); R, zt = .36, .70; s = lambda *k: key_seed(seed, *k); rnd(b, [(0, 0), (R - .008, 0), (R, .008), (R, .020), (R - .008, .026), (0, .026)], (0, 0, zt - .028), OILED, s("tp"), 56); rnd(b, [(0, 0), (.045, 0), (.040, .06), (.030, .12), (.026, .40), (.034, .56), (.050, .60), (0, .60)], (0, 0, .070), OILED, s("co"), 26, along=True); [beam(b, (0, 0, .085), (.27 * math.cos(a), .27 * math.sin(a), .030), .044, .050, OILED, s("ft", a), **OK) for a in np.arange(3) * 2.0944 + .5]
    a = np.linspace(2 * np.pi, 0, 169); g = np.random.default_rng(seed); ph = g.uniform(0, 6)
    def skirt(rmax, hz, folds, am, mat, sd, off, edge=None):
        r_ = R + off + .003; rows = []
        for q in a:
            L = rmax(q); ks = np.r_[np.linspace(.02, 1, 9) * min(R, L), R + np.linspace(.12, 1, 18) * max(L - R, .001)] ; line_ = []
            for d in ks:
                if d <= R: line_.append((d * math.cos(q), d * math.sin(q), zt + off)); continue
                k = min(1, (d - R) / .62); dz = min(d - R, hz); f = math.sin(folds * q + ph + .6 * math.sin(2 * q)) + .30 * math.sin(2 * folds * q + 1); rr = r_ + min(d - R, .010) * .4 + .010 + am * k ** .8 * (1 + f) + .030 * k; line_.append((rr * math.cos(q), rr * math.sin(q), zt + off - dz))
            rows.append(line_)
        G = A(rows); sheet(b, G, mat, sd, .0034); tube(b, G[:-1, -1], .0040, edge or mat, 6, sd + 1, closed=True); return G
    skirt(lambda q: R + zt - .008, 9., 13, .026, SAGEL, s("un"), .0025); G = skirt(lambda q: min(.485 / max(abs(math.cos(q)), abs(math.sin(q))), .485 * 1.36), 9., 13, .023, FLAX, s("ov"), .0075, LINEN)
    fringe(b, np.vstack([G[:-1, -1]]), (0, 0, -1), .040, FLAX, s("fr"), 92, .0022)
    return res(b, [disc_hull(R + .055, 0, zt + .008, 14)], pivot="centre at floor level", view=dict(HV, eye=1.15, fill=.80), close=dict(at=(.05, -.25, .62), dist=.85, az=-116, pitch=20), notes="Small round table, 0.72 m across and 0.71 m high, under a sage cloth that reaches the floor and a square linen cloth with fringes. The table itself is there under the cloth. The top is free for a lamp or a bowl.")

# ---------------------------------------------------------------- 1809 woven hassock
@lean(.6)
def hassock(seed):
    b = PBuf(); R, H = .215, .36; s = lambda *k: key_seed(seed, *k); r = .0135; n = 8; prof = lambda z: R * (.90 + .10 * math.sin(np.pi * z / H) ** .7)
    def plait(c, m, mat, sd, closed=True, r=r, flat=.95):                       # three soft strands plaited along a curve: c = points, n = outward, z up
        P = A(c, float); k = len(P); T_ = nrm_rows(np.roll(P, -1, 0) - np.roll(P, 1, 0)) if closed else nrm_rows(np.gradient(P, axis=0)); O_ = nrm_rows(np.cross(T_, UP_)) ; V_ = np.cross(O_, T_); t = np.arange(k) / k * m * 2 * np.pi
        for j in range(3): p_ = t + j * 2 * np.pi / 3; tube(b, P + V_ * (r * .92 * np.sin(p_))[:, None] + O_ * (r * .50 * np.sin(2 * p_))[:, None], r * .74, mat[j % len(mat)], 7, key_seed(sd, j), closed=closed, amp=.0010, freq=60)
    UP_ = Z; rows = np.arange(n) * (H - .046) / (n - 1) + .023
    for i, z in enumerate(rows): rr = prof(z) - r * .4; a = np.arange(120) * 2 * np.pi / 120 * (1 if i % 2 else -1) + i; m = [KNIT, KNIT, KSAGE] if i in (2, 5) else [KNIT]; plait(np.stack([rr * np.cos(a), rr * np.sin(a), 0 * a + z], 1), 15, m, s("s", i))
    zt = H - .010; tn = 6.; q = np.linspace(0, 1, 330); rr = .022 + (prof(H - .02) - .026) * q; a = q * tn * 2 * np.pi; P = np.stack([rr * np.cos(a), rr * np.sin(a), zt + .020 * np.cos(q * np.pi / 2) ** .8], 1); T_ = nrm_rows(np.gradient(P, axis=0)); O_ = nrm_rows(np.cross(T_, Z)); V_ = np.cross(O_, T_); t = np.cumsum(np.r_[0, np.linalg.norm(np.diff(P, axis=0), axis=1)]) / .086 * 2 * np.pi
    for j in range(3): p_ = t + j * 2 * np.pi / 3; tube(b, P + O_ * (r * .92 * np.sin(p_))[:, None] + V_ * (r * .50 * np.sin(2 * p_))[:, None], r * .74, KNIT, 7, s("t", j), amp=.0010, freq=60)
    rnd(b, [(0, .006), (R * .86, .006), (R * .93, .04), (R * .96, H * .5), (R * .90, H - .03), (R * .80, H - .010), (0, H + .004)], (0, 0, 0), WOOL, s("co"), 40, grime=.7); rnd(b, [(0, 0), (.026, 0), (.028, .005), (.018, .012), (0, .014)], (0, 0, H + .006), SAGEL, s("bt"), 20); prism(b, [(R * .88 * math.cos(q), R * .88 * math.sin(q)) for q in np.arange(32) * np.pi / 16], (A([0, 0, .0065]), X3), .006, LEATHER, s("ba"))
    q = path(seed, [(-.05, -prof(H * .7) - .010, H * .70), (-.035, -prof(H * .7) - .030, H * .66), (.035, -prof(H * .7) - .030, H * .66), (.05, -prof(H * .7) - .010, H * .70)], 0, 16); T_ = nrm_rows(np.gradient(q, axis=0)); sweep(b, q, np.broadcast_to(Z, q.shape), nrm_rows(np.cross(T_, Z)), .022, .004, LEATHER, s("hd"), 8, 5.)
    return res(b, [disc_hull(R + .006, 0, H + .012, 14)], pivot="centre at floor level", view=dict(HV, **small(.18, 58, .78, .36, az=-118)), close=dict(at=(.05, -.1, .30), dist=.62, az=-118, pitch=30), notes="Soft woven seat of thick plaited wool wound round a stuffed core, 0.45 m across, 0.37 m high, with a leather handle. Takes the place of the wooden stool in a sheltered room.")

# ---------------------------------------------------------------- 1810 chair with a rounded back
@lean(.7)
def balloon_chair(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zs = .435; wf, wb = .225, .185; yf, yb = -.215, .205
    for sx in (-1, 1):
        rnd(b, [(0, 0), (.0125, 0), (.0135, .010), (.0165, .06), (.0205, .27), (.0225, .325), (.0165, .338), (.0205, .350), (.0215, .362), (.0205, .374), (0, .374)], (sx * wf, yf, 0), OILED, s("fl", sx), 24, along=True); beam(b, (sx * wf, yf, .372), (sx * wf, yf, zs - .002), .046, .046, OILED, s("fb", sx), up=X, **OK)
        p = path(s("bl", sx), [(sx * (wb + .012), yb + .095, 0), (sx * (wb + .002), yb + .035, .20), (sx * wb, yb + .004, .40), (sx * wb, yb + .008, .47)], 0, 18); T_ = nrm_rows(np.gradient(p, axis=0)); sweep(b, p, np.broadcast_to(X, p.shape), np.cross(T_, X), np.interp(np.linspace(0, 1, 18), [0, .5, 1], [.026, .034, .040]), np.interp(np.linspace(0, 1, 18), [0, .5, 1], [.026, .036, .040]), OILED, s("bl", sx), 12, 5.)
    lean_ = lambda z: yb + .010 + .17 * max(0, z - .47) + .16 * max(0, z - .47) ** 2; a = np.linspace(-.28 * np.pi, 1.28 * np.pi, 49); H = A([(.208 * math.cos(t) * (1. if math.sin(t) > 0 else (1 - .16 * math.sin(t) ** 2)), .715 + .205 * math.sin(t)) for t in a]); ends = [(-wb, .47)], [(wb, .47)]; hp = path(0, [(wb, 0, .465), (wb + .004, 0, .515)] + [(x, 0, z) for x, z in H] + [(-wb - .004, 0, .515), (-wb, 0, .465)], 0, 90); hp[:, 1] = [lean_(z) for z in hp[:, 2]]
    T_ = nrm_rows(np.gradient(hp, axis=0)); bk = nrm_rows(np.stack([0 * hp[:, 0], 1 + 0 * hp[:, 0], -.17 - .32 * np.maximum(0, hp[:, 2] - .47)], 1)); S_ = nrm_rows(np.cross(T_, bk)); wz = np.interp(hp[:, 2], [.46, .52, .72, .93], [.038, .030, .034, .052]); sweep(b, hp, S_, np.cross(S_, T_), wz, .024, OILED, s("hoop"), 12, 3.6)
    cz, rx, rz = .728, .128, .128; n0 = unit([0, -1, .26]); fr = (A([0, lean_(cz), cz]), np.stack([X, np.cross(n0, X), n0], 1)); E = superell(rx + .020, rz + .020, 2.2, 48)
    rg = np.stack([pt(fr, q[0], q[1], 0) for q in E]); q = np.vstack([rg, rg[:1]]); T2 = nrm_rows(np.roll(rg, -1, 0) - np.roll(rg, 1, 0)); T2 = np.vstack([T2, T2[:1]]); S2 = np.cross(T2, n0); sweep(b, q, S2, np.broadcast_to(n0, q.shape), .022, .022, OILED, s("ov"), 10, 3.5)
    for sd in (1, -1): M = fr[1] @ (np.eye(3) if sd > 0 else rot("x", np.pi)); pads(b, superell(rx + .012, rz + .012, 2.2, 48), .030, s("bp", sd), SAGEL, pt(fr, 0, 0, sd * .0005), .014, .016, SAGEL, ((0, 0, .018, .014),) if sd > 0 else (), 72, 9, M, "top")
    rnd(b, [(0, 0), (.010, 0), (.011, .003), (.007, .006), (0, .007)], pt(fr, 0, 0, .028), OCHL, s("bb"), 14, axis=n0)
    for sx in (-1, 1): [bar(b, pt(fr, sx * (rx + .022) * math.cos(t), (rz + .022) * math.sin(t), 0), A([sx * .206 * math.cos(t) * (1 if t > 0 else .97), 0, .715 + .205 * math.sin(t) * (1 if t > 0 else 1.0)]) * [1, 0, 1] + Y * lean_(.715 + .205 * math.sin(t)), .0085, s("sp", sx, t), OILED, 10, 0., 0.) for t in (-.45, .45)]
    y0, y1 = yf, yb; [beam(b, (-wf + .02, y0 - .006, zs - .038), (wf - .02, y0 - .006, zs - .038), .024, .066, OILED, s("af"), **OK), beam(b, (-wb + .015, y1 + .004, zs - .038), (wb - .015, y1 + .004, zs - .038), .024, .066, OILED, s("ab"), **OK)]; [beam(b, (sx * (wf + .004), y0 + .02, zs - .038), (sx * (wb + .004), y1 - .012, zs - .038), .024, .066, OILED, s("as", sx), **OK) for sx in (-1, 1)]
    sp_ = ccw([(-wf - .028, y0 - .030), (wf + .028, y0 - .030), (wb + .022, y1 - .028), (-wb - .022, y1 - .028)]); slab(b, sp_, (A([0, 0, zs + .006]), X3), .012, OILED, s("sb"), r=.004); pads(b, sp_, .062, s("se"), SAGEL, (0, 0, zs + .005), .016, .030, OCHL, [(x, y, .020, .013) for x, y in ((-.10, -.12), (.10, -.12), (0, -.01), (-.09, .10), (.09, .10))]); [rnd(b, [(0, 0), (.010, 0), (.011, .003), (.007, .006), (0, .007)], (x, y, zs + .068), OCHL, s("sbt", x, y), 14) for x, y in ((-.10, -.12), (.10, -.12), (0, -.01), (-.09, .10), (.09, .10))]
    bar(b, (-wf + .01, -.01, .175), (wf - .01, -.01, .175), .0085, s("h0"), OILED, 11, 0., 0.); [bar(b, (sx * wf, yf, .175), (sx * (wb + .002), yb + .040, .175), .0095, s("h1", sx), OILED, 11, 0., 0.) for sx in (-1, 1)]
    return res(b, [box_hull(-.25, .25, -.25, .20, 0, zs + .07), [(x, y, z) for x in (-.23, .23) for y, z in ((.18, .5), (.24, .5), (.26, .95), (.32, .95))], box_hull(-.21, .21, .18, .32, 0, .46)], pivot=FC, view=dict(HV, eye=1.25, fill=.78), close=dict(at=(0, -.05, .62), dist=.95, az=-124, pitch=12), notes="Dining chair with a rounded back, padded and buttoned in sage linen, 0.51 m wide, 0.95 m high, seat at 0.50 m. Fits tables of 0.75 m.")
