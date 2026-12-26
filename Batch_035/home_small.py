"""Compact rooms, ORRA-0801 to 0820: furniture that folds, hangs, stands in a corner or carries two uses in one footprint."""
from home_base import *
from home_base import _boat

# ---------------------------------------------------------------- 0801 captain's bed
CB = dict(L=2.00, W=.90, zp=.36)
@lean(.65)
def captain_bed(seed):
    b = PBuf(); L, W, zp = CB["L"], CB["W"], CB["zp"]; hx, hy = L / 2, W / 2; s = lambda *k: key_seed(seed, *k); mat = GREEN
    for x, h in ((-hx + .03, .96), (hx - .03, .66)):
        for y in (-hy + .03, hy - .03): beam(b, (x, y, 0), (x, y, h), .060, .060, OILED, s("p", x, y), up=X, **{**OK, "r": .008}); rnd(b, [(0, 0), (.024, 0), (.024, .010), (.014, .018), (.030, .038), (.032, .052), (.021, .070), (0, .076)], (x, y, h - .002), OILED, s("f", x, y), 22)
    for x, h, sg in ((-hx + .012, .94, -1), (hx - .012, .62, 1)):                                        # framed ends
        n = 3; w = (W - .12) / n; fr = face((x, 0, 0), (sg, 0, 0)); beam(b, (x - sg * .018, -hy + .055, .10), (x - sg * .018, hy - .055, .10), .030, .12, mat, s("eb", x), **CK); beam(b, (x - sg * .018, -hy + .055, h - .05), (x - sg * .018, hy - .055, h - .05), .032, .10, mat, s("et", x), **CK)
        [beam(b, (x - sg * .018, -hy + .06 + i * w, .15), (x - sg * .018, -hy + .06 + i * w, h - .09), .028, .062, mat, s("em", x, i), up=X, **CK) for i in range(n + 1)]; prism(b, [(-hy + .05, .14), (hy - .05, .14), (hy - .05, h - .09), (-hy + .05, h - .09)], (A([x - sg * .010, 0, 0]), fr[1]), .014, mat, s("ep", x), uvang=np.pi / 2)
        u = np.linspace(-hy + .05, hy - .05, 21); tb = [(q, h - .002) for q in (u[-1], u[0])]; prism(b, tb + [(q, h + .001 + (.060 if sg < 0 else .035) * math.cos(q / (hy - .05) * np.pi / 2) ** 1.1) for q in u], (A([x - sg * .003, 0, 0]), fr[1]), .028, mat, s("ea", x))
    boards(b, (hx - .05, hy - .020, .06), (-hx + .05, hy - .020, .06), Z, .76, s("bk"), mat, (.13, .18), .020); beam(b, (-hx + .05, hy - .060, .83), (hx - .05, hy - .060, .83), .110, .022, OILED, s("sh"), **OK); beam(b, (-hx + .05, hy - .112, .846), (hx - .05, hy - .112, .846), .010, .022, OILED, s("shl"), **OK)      # back with a narrow shelf
    beam(b, (-hx + .05, -hy + .050, .035), (hx - .05, -hy + .050, .035), .030, .070, mat, s("pl"), **CK); fr = face((0, -hy + .022, 0), (0, -1, 0)); n = 3; w = (L - .12) / n
    for i in range(n + 1): beam(b, (-hx + .06 + i * w, -hy + .032, .07), (-hx + .06 + i * w, -hy + .032, .335), .030, .036, mat, s("st", i), up=X, **CK)
    for i in range(n): drawer(b, fr, -hx + .06 + i * w + .021, -hx + .06 + (i + 1) * w - .021, .085, .315, mat, s("dr", i), open_=.12 if i == 1 else 0., fill=FLAX)
    beam(b, (-hx + .05, -hy + .024, .385), (hx - .05, -hy + .024, .385), .034, .130, mat, s("sr"), **CK); beam(b, (-hx + .05, -hy + .024, .457), (hx - .05, -hy + .024, .457), .052, .018, OILED, s("sc"), **OK); m = 11
    [beam(b, (x, -hy + .040, zp - .010), (x, hy - .030, zp - .010), .100, .018, OILED, s("sl", i), **OK) for i, x in enumerate(np.linspace(-hx + .13, hx - .13, m))]; prism(b, [(-hx + .05, -hy + .05), (hx - .05, -hy + .05), (hx - .05, hy - .03), (-hx + .05, hy - .03)], (A([0, 0, .078]), X3), .012, OILED, s("bt"))
    glyph(b, "wave", A([-hx + .055, 0, .915]), .12, seed, OILED, out=(1, 0, 0)); return res(b, [box_hull(-hx, hx, -hy, hy, 0, zp), box_hull(-hx, -hx + .06, -hy, hy, zp, .98), box_hull(hx - .06, hx, -hy, hy, zp, .66), box_hull(-hx, hx, hy - .12, hy, zp, .86)], pivot="centre at floor level; the head end is on -X, the wall side on +Y (Unreal: -Y)", connections=[("bedding", (0, -.025, zp), (0, 0, 1))], view=dict(HV, eye=1.6), close=dict(at=(.1, -.45, .28), dist=1.15, az=-112, pitch=14), notes="Bed for a small room, 2.00 x 0.90 m, with three drawers under it (the middle one stands open with linen in it) and a narrow shelf along the wall. The bedding is a separate mesh.")
@lean(.7)
def captain_bedding(seed):
    b = PBuf(); hx, hy = .92, .385; pillow_body(b, (0, 0, .070), 2 * hx, 2 * hy, .14, seed, STRIPE, power=9., puff=.006); bed_cover(b, hx, hy, .142, .105, seed, QUILT, -.42, foot=False, r=.040, amp=.004, nx=44, ny=30)
    fold = np.linspace(-.42, -.60, 6); G = A([[(x + .006 * math.sin(y * 14), y, .172 + .010 * math.sin(i * .62) + .003 * math.sin(y * 9 + i)) for y in np.linspace(-hy + .008, hy - .008, 22)] for i, x in enumerate(fold)]); sheet(b, G, FLAX, seed + 2, .014); pillow_body(b, (-.70, 0, .205), .40, .62, .125, seed + 3, FLAX, power=2.6, puff=.006, wrinkle=.006)
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .16)], pivot="centre of the underside; the pillow is on -X", view=dict(HV, eye=1.2), close=dict(at=(-.4, -.2, .16), dist=1.0, az=-112, pitch=24), notes="Mattress, patchwork quilt with a turned linen edge and one pillow, 1.84 x 0.77 m, for the captain's bed.")

# ---------------------------------------------------------------- 0802 loft bed
LB = dict(L=2.12, W=1.52, zp=2.06)
@lean(.65)
def loft_bed(seed):
    b = PBuf(); L, W, zp = LB["L"], LB["W"], LB["zp"]; hx, hy = L / 2, W / 2; s = lambda *k: key_seed(seed, *k); K = {**OK, "r": .010}; zt = 2.46
    for x in (-hx + .045, hx - .045):
        for y in (-hy + .045, hy - .045): beam(b, (x, y, 0), (x, y, zt), .090, .090, OILED, s("p", x, y), up=X, **K); rnd(b, [(0, 0), (.050, 0), (.052, .010), (.036, .024), (0, .030)], (x, y, zt - .001), OILED, s("c", x, y), 22)
    for y in (-hy + .045, hy - .045): beam(b, (-hx + .09, y, zp - .105), (hx - .09, y, zp - .105), .045, .190, OILED, s("sr", y), **K); [ts_brace(b, (sx * (hx - .09), y), (sx, 0), zp - .20, .36, s("kb", y, sx)) for sx in (-1, 1)]
    for x in (-hx + .045, hx - .045): beam(b, (x, -hy + .09, zp - .105), (x, hy - .09, zp - .105), .045, .190, OILED, s("er", x), **K); ts_brace(b, (x, hy - .09), (0, 1), zp - .20, .36, s("kx", x)); [beam(b, (x, -hy + .09, z), (x, hy - .09, z), .028, .070, OILED, s("eh", x, z), **OK) for z in (zp + .16, zt - .07)]
    for y in (-hy + .075, hy - .075): beam(b, (-hx + .10, y, zp - .055), (hx - .10, y, zp - .055), .030, .035, OILED, s("cl", y), **OK)
    [beam(b, (x, -hy + .068, zp - .026), (x, hy - .068, zp - .026), .105, .020, OILED, s("sl", i), **OK) for i, x in enumerate(np.linspace(-hx + .17, hx - .17, 12))]
    xg = .42; [beam(b, (-hx + .09, -hy + .045, z), (xg, -hy + .045, z), .030, .060, OILED, s("gr", z), **OK) for z in (zp + .16, zt - .07)]; beam(b, (xg, -hy + .045, zp - .02), (xg, -hy + .045, zt - .02), .045, .050, OILED, s("gp"), up=X, **OK); [bar(b, (x, -hy + .045, zp + .18), (x, -hy + .045, zt - .09), .010, s("gs", x), OILED, 8, .001, 0.) for x in np.linspace(-hx + .22, xg - .13, 9)]
    [beam(b, (-hx + .09, hy - .045, z), (hx - .09, hy - .045, z), .028, .060, OILED, s("wr", z), **OK) for z in (zp + .16, zt - .07)]; p0, p1 = A([0, -hy - .50, 0]), A([0, -hy - .010, zp + .36]); d = unit(p1 - p0); u1 = np.cross(X, d)                # ladder with flat treads
    for x in (.485, .895): beam(b, p0 + X * x + d * .012, p1 + X * x, .034, .078, OILED, s("ls", x), up=u1, **K)
    n = 7
    for i in range(n): z = (i + 1) * (zp - .02) / (n + .55); c = p0 + d * (z / d[2]); beam(b, c + X * .500, c + X * .880, .085, .024, OILED, s("lt", i), up=Z, **OK); [bolt(b, c + X * x + A([0, 0, -.001]), X * g, .0065, s("lb", i, x)) for x, g in ((.4675, -1), (.9125, 1))]
    for i, x in enumerate(np.linspace(-.80, .80, 5)): lathe(b, [(0, 0), (.017, 0), (.018, .007), (.011, .014), (.009, .036), (.011, .062), (.0175, .074), (.018, .082), (.012, .090), (0, .092)], (x, hy - .072, 1.62), unit([0, -1, .30]), 16, OILED, s("pg", i), closed=False, along=True)
    beam(b, (-hx + .09, hy - .058, 1.62), (hx - .09, hy - .058, 1.62), .026, .110, OILED, s("pr"), **OK)
    return res(b, [box_hull(-hx, hx, -hy, hy, zp - .20, zp)] + [box_hull(x - .05, x + .05, y - .05, y + .05, 0, zt) for x in (-hx + .045, hx - .045) for y in (-hy + .045, hy - .045)] + [box_hull(-hx, xg + .03, -hy, -hy + .07, zp, zt), box_hull(-hx, hx, hy - .07, hy, zp, zt), box_hull(-hx, -hx + .07, -hy, hy, zp, zt), box_hull(hx - .07, hx, -hy, hy, zp, zt), [(x, *q) for x in (.46, .92) for q in ((-hy - .55, 0), (-hy - .45, 0), (-hy + .03, zp + .36), (-hy - .06, zp + .36))]], pivot="centre at floor level; the ladder is on -Y (Unreal: +Y), the wall side on +Y", connections=[("bedding", (0, 0, zp - .016), (0, 0, 1))], view=dict(HV, az=-125, eye=1.6, fill=.92), close=dict(at=(.45, -.75, 1.9), dist=1.6, az=-122, pitch=4), notes="Bed for two on posts, 2.12 x 1.52 m, with a free height of 1.86 m under the frame, a ladder of seven treads, rails and a row of clothes pegs. Standing room below for the player (1.92 m) is NOT given under the side frame, only between the slats' underside at 2.02 m; crouch to get in. The room must be at least 2.95 m high.")
def ts_brace(b, p, d, z, L, seed):
    """Curved knee under a frame: p = foot on the post (x, y), d = direction out of the corner (towards the post)."""
    d = A([*d, 0], float); q0 = A([*p, z - L]); q1 = A([*p, z]) - d * L; m = (q0 + q1) / 2; P = path(seed, [q0 + d * .012, m + (d + Z) * .040, q1 + Z * .012], 0, 14); S_ = np.cross(d, Z); sweep(b, P, S_, np.cross(np.gradient(P, axis=0), S_), .040, .050, OILED, seed, 10, 5.)
@lean(.7)
def loft_bedding(seed):
    b = PBuf(); hx, hy = .97, .66; pillow_body(b, (0, 0, .08), 2 * hx, 2 * hy, .16, seed, STRIPE, power=9., puff=.006); bed_cover(b, hx, hy, .162, .10, seed, CHECK, -.46, foot=False, r=.040, amp=.004, puff=.003, nx=46, ny=44); G = A([[(x + .008 * math.sin(y * 11), y, .192 + .012 * math.sin(i * .62) + .003 * math.sin(y * 9 + i)) for y in np.linspace(-hy + .01, hy - .01, 34)] for i, x in enumerate(np.linspace(-.44, -.64, 6))]); sheet(b, G, FLAX, seed + 2, .015)
    for k, y in enumerate((-.33, .33)): pillow_body(b, (-.755 + .01 * k, y, .228), .40, .60, .13, seed + 3 + k, FLAX if k else SAGEL, power=2.6, puff=.006, wrinkle=.006)
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .18)], pivot="centre of the underside; the pillows are on -X", view=dict(HV, eye=1.4), close=dict(at=(-.5, -.3, .18), dist=1.2, az=-112, pitch=26), notes="Mattress for two, check blanket with a turned linen edge, two pillows, 1.94 x 1.32 m, for the loft bed.")

# ---------------------------------------------------------------- 0803 upright mat with a carrying strap
@lean(.7)
def upright_mat(seed):
    b = PBuf(); H = .62; t = .013; turns = 4.6; a = np.linspace(0, turns * 2 * np.pi, 140); r = .020 + (t + .0014) * a / (2 * np.pi); R = r[-1] + t / 2; zz = np.linspace(0, H, 7); G = A([[(q * math.cos(u), q * math.sin(u), z + .006 * math.sin(u * .37 + 1) * (z / H)) for q, u in zip(r, a)] for z in zz]); sheet(b, G, STRAW, seed, t * .84, grime=.35)
    for z in (.004, H - .002): tube(b, np.stack([r * np.cos(a), r * np.sin(a), 0 * a + z + .006 * np.sin(a * .37 + 1) * (z > .1)], 1)[::2], .0072, CANVAS, 6, key_seed(seed, z), grime=.4)
    b.deform(lambda V: V + A([0, 0, .0075])); n = 44; h1 = .40; rf = lambda th, q: q + .0035 * np.sin(5 * th + 1) * (q > .02) + .002 * np.sin(13 * th) * (q > .02); lathe(b, [(0, 0), (R + .004, 0), (R + .010, .008), (R + .011, .12), (R + .009, .26), (R + .011, h1 - .015), (R + .013, h1), (R + .009, h1 + .001), (R + .0055, h1 - .012), (R + .0045, .02), (0, .006)], n=n, mat=SAGEL, seed=seed, closed=False, rfn=rf, grime=.45)
    lathe(b, [(R + .010, h1 - .034), (R + .0165, h1 - .030), (R + .0165, h1 - .018), (R + .010, h1 - .014)], n=n, mat=LEATHER, seed=seed + 1, closed=True); girdle(b, (0, 0, 0), Z, .535, .0018, LEATHER, key_seed(seed, "s"), .08, w=.024)
    p0, p1 = A([0, -R - .012, h1 - .024]), A([0, -R - .001, .535]); st = path(seed, [p0, p0 + A([.004, -.030, .012]), A([.030, -R - .085, .26]), A([.045, -R - .118, .10]), A([.080, -R - .125, .012]), A([.150, -R - .115, .008]), A([.190, -R - .055, .008]), A([.165, -R + .015, .05]), A([.112, -R + .055, .26]), A([.060, -R + .010, .46]), p1 + A([.012, -.010, .0]), p1], 0, 60); T_ = nrm_rows(np.gradient(st, axis=0)); out = nrm_rows(st * [1, 1, .15] + [0, 0, .25]); S_ = np.cross(T_, out); sweep(b, st, S_, np.cross(S_, T_), .026, .0036, LEATHER, seed + 4, 8, 6.)
    buckle(b, p0 + A([.003, -.030, .015]), -Z, -Y, .030, seed); return res(b, [disc_hull(R + .01, 0, H, 10)], pivot="centre of the lower end; it stands upright", view=dict(HV, **small(.30, 62, 1.02)), close=dict(at=(0, -.05, .42), dist=.62), notes="Sleeping mat rolled tight and stood on end, in a sage linen sleeve with a leather carrying strap; 62 cm high, 19 cm thick. Rolled out it would be 62 cm wide.")

# ---------------------------------------------------------------- 0804 blanket ladder
@lean(.65)
def blanket_ladder(seed):
    b = PBuf(); W, L, a = .46, 1.58, math.asin(.36 / 1.58); d = A([0, math.sin(a), math.cos(a)]); nrm = A([0, -math.cos(a), math.sin(a)]); foot = A([0, -.385, .0]); P = lambda v, x=0., o=0.: foot + d * v + X * x + nrm * o; s = lambda *k: key_seed(seed, *k)
    for x in (-W / 2, W / 2): tube(b, [P(v, x * (1 - .10 * v / L)) + Z * .003 for v in np.linspace(0, L, 9)], np.interp(np.linspace(0, 1, 9), [0, .04, .5, .96, 1], [.017, .0195, .0190, .0165, .012]), OILED, 14, s("u", x), amp=.0008, freq=6)
    vs = [.24, .54, .84, 1.14, 1.42]; [bar(b, P(v, -W / 2 * (1 - .10 * v / L)), P(v, W / 2 * (1 - .10 * v / L)), .0120, s("r", v), OILED, 11, .001, 0.) for v in vs]
    def throw(v, w, lf, lb, t, mat, sd, x0=0.):
        r = .012 + t / 2 + .001; k = np.linspace(0, 1, 16); front = [P(v - lf * (1 - q), 0, r + .008 + .010 * math.sin(q * 5 + 1) * (1 - q)) for q in k]; th = np.linspace(0, np.pi - .0 + a * .0, 7)[1:-1]; c = P(v); up = nrm; arc_ = [c + nrm * r * math.cos(q) + d * r * math.sin(q) for q in th]; e = c - nrm * r; back = [e * [1, 1, 0] + A([0, .004 * math.sin(q * 6), e[2] - lb * q]) for q in k]; Q = A(front + arc_ + back); xs = np.linspace(-w / 2, w / 2, 17)
        G = A([[p + X * (x + x0 + .010 * math.sin(i * .35 + sd % 5) * (abs(x) / w)) + (nrm if i < 18 else Y) * .006 * math.sin(x * 34 + i * .10) * min(1, abs(i - 18) / 10) for i, p in enumerate(Q)] for x in xs]); G[..., 1] = np.minimum(G[..., 1], -.012); sheet(b, G[:, ::-1], mat, sd, t); return front[0]
    f0 = throw(vs[3], .34, .60, .42, .016, CHECK, s("a"), .006); f1 = throw(vs[1], .36, .40, .34, .018, WOOL, s("b"), -.008); fringe(b, [f0 + X * -.158, f0 + X * .170], unit(-d + nrm * .02), .065, FLAX, s("f"), 22, .0028); fringe(b, [f1 + X * -.182, f1 + X * .166], unit(-d + nrm * .02), .060, CANVAS, s("g"), 24, .0028)
    return res(b, [[(x, y, z) for x in (-.25, .25) for y, z in ((-.42, 0), (-.34, 0), (-.06, 1.55), (0, 1.55))]], pivot="wall plane at floor level, middle of the ladder; it leans against the wall", view=dict(HV, az=-125, eye=1.3, fill=.98), close=dict(at=(0, -.2, 1.0), dist=1.0, az=-122, pitch=10), notes="Slim leaning ladder, 0.50 m wide and 1.55 m high, with a check throw and a lozenge blanket hung over two rungs. Takes 0.4 m of floor where a chest would take a metre.")

# ---------------------------------------------------------------- 0805 neck roll
@lean(.8)
def neck_roll(seed):
    b = PBuf(); L, R = .60, .082; u = np.linspace(-L / 2, L / 2, 61); e = L / 2 - np.abs(u); r = np.interp(e, [0, .012, .040, .058, .072, .090, .115, .145, .30], [.050, .046, .026, .0205, .024, .050, .070, .080, R]); q = PBuf(); tube(q, np.stack([u, 0 * u, 0 * u + R], 1), r, SAGEL, 48, seed, grime=.25)
    def pleat(V):
        e_ = L / 2 - np.abs(V[:, 0]); th = np.arctan2(V[:, 2] - R, V[:, 1]); k = np.interp(e_, [0, .03, .058, .10, .16, .22], [.26, .24, .12, .10, .02, 0.]); rr = np.hypot(V[:, 1], V[:, 2] - R) * (1 + k * np.sin(th * 13 + np.sign(V[:, 0]) * 1.1)); z = R + rr * np.sin(th); body = .5 + .5 * np.tanh((e_ - .08) * 40); z = z + .006 * np.sin(V[:, 0] * 11 + 1) * body; z = np.where(z < .012, .012 + (z - .012) * .25, z); return np.stack([V[:, 0] + .010 * np.sin(th * 13) * (e_ < .03) * np.sign(V[:, 0]), rr * np.cos(th) * (1 + .05 * body), z], 1)
    q.deform(pleat); b.merge(q); b.deform(lambda V: V - A([0, 0, V[:, 2].min() - .0008]))
    for sx in (-1, 1):
        x = sx * (L / 2 - .058); a = np.arange(24) * 2 * np.pi / 24; [tube(b, np.stack([0 * a + x + o, .0235 * np.cos(a), R + .0235 * np.sin(a)], 1) - A([0, 0, .006]), .0032, LINEN, 6, key_seed(seed, sx, o), closed=True) for o in (-.004, .003)]
        for k, dr in ((-1, .040), (1, .048)): tube(b, path(key_seed(seed, sx, k), [(x, -.024, R), (x + k * .012, -.040, R + .008), (x + k * .030, -.046, R - .010), (x + k * .020, -.036, R - .020), (x, -.026, R - .004)], 0, 16), .0030, LINEN, 6, seed); tube(b, path(seed, [(x, -.026, R - .004), (x + k * .010, -.040, R - .020), (x + k * .016, -.050, R - .050), (x + k * .022, -.056, .006), (x + k * .030, -.072, .0045)], 0, 14), .0030, LINEN, 6, seed + k)
    girdles = [girdle(b, (0, 0, R), X, s_, .0026, LINEN, key_seed(seed, "c", s_), .010, zmin=.0030) for s_ in (-.150, 0, .150)]
    return res(b, [box_hull(-L / 2, L / 2, -R, R, 0, 2 * R)], pivot="centre of the resting line; the roll lies along X", view=dict(HV, **small(.08, 66, .86)), close=dict(at=(-.2, -.04, .09), dist=.45, az=-110), notes="Neck roll filled with husks: sage linen gathered and tied at both ends, three stitched cords, 60 cm long, 17 cm thick.")

# ---------------------------------------------------------------- 0806 corner wardrobe
@lean(.6)
def corner_wardrobe(seed):
    b = PBuf(); D, e, H = .80, .24, 1.96; s = lambda *k: key_seed(seed, *k); mat = GREEN; P5 = lambda o=0.: [(.0, 0.), (0., -D - o), (e + o * .414, -D - o), (D + o, -e - o * .414), (D + o, 0.)]
    fl = lambda z0, z1, o, m, k: slab(b, P5(o), (A([0, 0, z1]), X3), z1 - z0, m, s("k", k), r=.005)
    fl(.09, .115, 0., OILED, 0); fl(1.58, 1.602, -.02, OILED, 1); z = H - .07
    for i, (o, h) in enumerate(((.012, .022), (.034, .026), (.056, .022))): fl(z, z + h, o, mat, 3 + i); z += h - .0004
    dg = A([D - e, D - e, 0]); w = np.linalg.norm(dg); ed = dg / w; nd = A([1, -1, 0]) / math.sqrt(2); f0 = A([e, -D, 0]); fr = (f0, np.stack([ed, Z, nd], 1)); Pd = lambda u, v, q=0.: f0 + ed * u + Z * v + nd * q
    pl = [(A([0, -D + .025, 0]), A([e + .01, -D + .025, 0])), (A([e, -D, 0]) + (-nd) * .025, A([D, -e, 0]) + (-nd) * .025), (A([D - .025, -e - .01, 0]), A([D - .025, 0, 0]))]; [beam(b, p + Z * .046, q + Z * .046, .026, .092, mat, s("pl", i), **CK) for i, (p, q) in enumerate(pl)]
    for (o, n, L) in (((0, -D, .115), (0, -1, 0), e), ((D, -e, .115), (1, 0, 0), e)):                      # narrow framed sides
        F_ = face(o, n); q = lambda u, v, d_=0.: F_[0] + F_[1] @ A([u, v, d_]); h = H - .185; [beam(b, q(u, 0, -.016), q(u, h, -.016), .030, .052, mat, s("sd", n, u), up=F_[1][:, 0], **CK) for u in (.026, L - .026)]; [beam(b, q(.05, v, -.016), q(L - .05, v, -.016), .030, .070, mat, s("sr", n, v), up=Z, **CK) for v in (.035, h * .55, h - .035)]; prism(b, [(.04, .02), (L - .04, .02), (L - .04, h - .02), (.04, h - .02)], (q(0, 0, -.012), F_[1]), .012, mat, s("sp", n), uvang=np.pi / 2)
    prism(b, [(0, .10), (D - .01, .10), (D - .01, H - .06), (0, H - .06)], (A([D - .005, -.006, 0]), np.stack([-X, Z, Y], 1)), .014, OILED, s("b1"), uvang=np.pi / 2); prism(b, [(0, .10), (D - .01, .10), (D - .01, H - .06), (0, H - .06)], (A([.006, -.005, 0]), np.stack([-Y, Z, -X], 1)), .014, OILED, s("b2"), uvang=np.pi / 2)
    z0, z1 = .115, H - .07; st = .056; [beam(b, Pd(u, z0, -.018), Pd(u, z1, -.018), .034, st, mat, s("ds", u), up=ed, **CK) for u in (st / 2 + .001, w - st / 2 - .001)]; beam(b, Pd(st, z1 - .040, -.018), Pd(w - st, z1 - .040, -.018), .034, .080, mat, s("dt"), up=Z, **CK)
    u0, u1, v0, v1 = st + .004, w - st - .004, z0 + .006, z1 - .084; fd = (f0 + nd * .006, fr[1]); vm = v0 + (v1 - v0) * .42; louvre(b, (fd[0], fd[1]), u0, u1, vm, v1, mat, s("lv"), .062, .026, .042); panel_door(b, fd[0] + ed * u0 + Z * v0, u1 - u0, vm - v0 + .002, s("pd"), mat, .062, .026, along=ed, knob=0); prism(b, [(u0 + .05, vm + .05), (u1 - .05, vm + .05), (u1 - .05, v1 - .05), (u0 + .05, v1 - .05)], (f0 - nd * .034, fr[1]), .006, GRIT, s("dk"), grime=1.)
    [rod(b, Pd(u0 - .004, v, .004), Pd(u0 - .004, v + .07, .004), .0055, BRASS, s("h", v), 10) for v in (v0 + .12, vm - .03, v1 - .19)]; c = Pd(u1 - .030, vm - .03, .006); rnd(b, [(0, 0), (.011, 0), (.009, .008), (.008, .016), (.017, .024), (.020, .034), (.014, .042), (0, .044)], c, BRASS, s("kn"), 20, axis=nd); beam(b, Pd(u1 - .030, vm - .115, .0065), Pd(u1 - .030, vm - .070, .0065), .018, .003, BRASS, s("kp"), up=ed, **IK)
    return res(b, [[(x, y, z) for x, y in P5(.0) for z in (0, H)]], pivot="in the corner of the room at floor level: one wall along +X, the other along -Y (Unreal: +Y)", view=dict(HV, az=-52, eye=1.55, fill=.86), close=dict(at=(.55, -.55, 1.05), dist=1.2, az=-50, pitch=6), notes="Wardrobe for a room corner: 0.80 m along each wall, one louvred door across the corner, 1.96 m high, sage green. The door is part of the mesh.")

# ---------------------------------------------------------------- 0807 tall chest
@lean(.65)
def tall_chest(seed):
    b = PBuf(); W, D, H = .48, .40, 1.32; hx, hy = W / 2, D / 2; s = lambda *k: key_seed(seed, *k); mat = BLUE
    for x in (-hx + .011, hx - .011): boards(b, (x, -hy + .016, .09), (x, hy, .09), Z, H - .12, s("s", x), mat, (.12, .17), .022)
    boards(b, (hx - .02, hy - .008, .09), (-hx + .02, hy - .008, .09), Z, H - .12, s("bk"), OILED, (.13, .19), .012); slab(b, [(-hx - .022, -hy - .022), (hx + .022, -hy - .022), (hx + .022, hy + .004), (-hx - .022, hy + .004)], (A([0, 0, H + .026]), X3), .026, OILED, s("tp"), r=.009); slab(b, [(-hx - .010, -hy - .010), (hx + .010, -hy - .010), (hx + .010, hy), (-hx - .010, hy)], (A([0, 0, H + .001]), X3), .020, mat, s("t2"), r=.008)
    fr = face((0, -hy + .014, 0), (0, -1, 0)); hs = [.235, .225, .210, .195, .175, .150]; z = .100 
    beam(b, (-hx + .02, -hy + .022, z - .006), (hx - .02, -hy + .022, z - .006), .030, .012, mat, s("r0"), **CK)
    for i, h in enumerate(hs): drawer(b, fr, -hx + .027, hx - .027, z + .002, z + h - .012, mat, s("d", i), open_=.11 if i == 3 else 0., fill=CHECK); beam(b, (-hx + .02, -hy + .022, z + h - .005), (hx - .02, -hy + .022, z + h - .005), .030, .013, mat, s("r", i), **CK); z += h
    for x in (-hx + .035, hx - .035):
        for y in (-hy + .035, hy - .035): sx, sy = np.sign(x), np.sign(y); tube(b, path(seed, [(x, y, .095), (x + sx * .012, y + sy * .010 * (sy < 0), .065), (x + sx * .006, y + sy * .005 * (sy < 0), .030), (x + sx * .020, y + sy * .016 * (sy < 0), .008)], 0, 10), np.linspace(.027, .016, 10), mat, 12, s("ft", x, y))
    beam(b, (-hx + .01, -hy + .030, .082), (hx - .01, -hy + .030, .082), .030, .030, mat, s("bs"), **CK); return res(b, [box_hull(-hx - .02, hx + .02, -hy - .02, hy, 0, H + .026)], pivot=FLOOR, view=dict(HV, eye=1.5, fill=.86), close=dict(at=(0, -.2, .95), dist=.95, az=-115, pitch=10), notes="Tall narrow chest of six drawers that get lower towards the top, 0.52 x 0.42 m, 1.35 m high, slate blue with brass pulls. The fourth drawer stands open with a folded blanket.")

# ---------------------------------------------------------------- 0808 folding wall table
@lean(.7)
def wall_table(seed):
    b = PBuf(); R, z = .38, .74; s = lambda *k: key_seed(seed, *k); p = [(-R, -.034), (-R, -.060)] + [(R * math.cos(t), -.060 + R * .92 * math.sin(t)) for t in np.linspace(np.pi, 2 * np.pi, 25)[1:-1]] + [(R, -.060), (R, -.034)]; w3 = [-R, -R * .36, R * .30, R]; P2 = A(p)
    for i in range(3):                                                                         # three boards across, cut to the half round
        q = clip_poly(P2, A([1., 0]), w3[i + 1] - .0008); q = clip_poly(q, A([-1., 0]), -(w3[i] + .0008)); slab(b, q, (A([0, 0, z]), X3), .024, OILED, s("t", i), r=.005, uvang=np.pi / 2)
    [beam(b, (-R * .72, y, z - .034), (R * .72, y, z - .034), .045, .020, OILED, s("c", y), **OK) for y in (-.12, -.27)]; beam(b, (-R - .02, -.014, z - .055), (R + .02, -.014, z - .055), .028, .112, OILED, s("wb"), **OK)
    for x in (-.24, .24): [beam(b, (x, -.030, z + .0005), (x, -.075, z + .0005), .034, .003, BRASS, s("h", x), up=Z, **IK)]; rod(b, (x - .020, -.031, z + .003), (x + .020, -.031, z + .003), .0050, BRASS, s("hp", x), 10); [bolt(b, (x + k * .009, -.062, z + .002), Z, .0035, s("hb", x, k)) for k in (-1, 1)]
    xb = .0; beam(b, (xb, -.034, .27), (xb, -.034, z - .115), .034, .040, OILED, s("bp"), up=X, **OK); beam(b, (xb, -.020, z - .064), (xb, -.305, z - .064), .032, .036, OILED, s("bt"), **OK); P = path(seed, [(xb, -.040, .315), (xb, -.075, .47), (xb, -.165, .585), (xb, -.285, z - .078)], 0, 20); T_ = np.gradient(P, axis=0); sweep(b, P, X, np.cross(T_, X), .030, .038, OILED, s("bc"), 10, 5.)            # swinging bracket, turned out
    beam(b, (-.05, -.007, .295), (.05, -.007, .295), .014, .085, OILED, s("wp"), **OK); [rod(b, (xb, -.034, zz - .018), (xb, -.034, zz + .018), .0095, IRON, s("pv", zz), 12) for zz in (.262, z - .116)]; beam(b, (xb, -.002, .250), (xb, -.046, .250), .030, .008, IRON, s("ps"), **IK)
    return res(b, [[(x, y, zz) for x, y in ((-R, 0), (R, 0), (R * .75, -R * .75), (-R * .75, -R * .75), (0, -R)) for zz in (z - .06, z)], box_hull(-.03, .03, -.12, 0, .25, z - .06)], pivot="wall plane at floor level, middle of the table", view=dict(HV, az=-122, eye=1.35, fill=.82), close=dict(at=(0, -.2, .66), dist=.95, az=-120, pitch=14), notes="Half-round table that folds down on two brass hinges, 0.80 m wide, 0.41 m deep, top at 0.74 m. The curved bracket is drawn turned out; there is no folded pose.")

# ---------------------------------------------------------------- 0809 folding stool
@lean(.7)
def folding_stool(seed):
    b = PBuf(); H, D, W = .43, .33, .36; s = lambda *k: key_seed(seed, *k); zr = H - .014
    for sg, x in ((1, W / 2), (-1, W / 2 - .036)):
        for sx in (-1, 1): p0, p1 = A([sx * x, -sg * D / 2, .010]), A([sx * x, sg * D / 2, zr]); d = unit(p1 - p0); beam(b, p0 - d * .012, p1 + d * .010, .024, .040, OILED, s("l", sg, sx), up=np.cross(X, d), **{**OK, "r": .007})
        bar(b, (-W / 2 - .014, sg * D / 2, zr), (W / 2 + .014, sg * D / 2, zr), .0145, s("r", sg), OILED, 14, .0005, 0.); f = .17; y = -sg * D / 2 + sg * D * f; bar(b, (-x, y, .010 + (zr - .010) * f), (x, y, .010 + (zr - .010) * f), .0095, s("st", sg), OILED, 10, .0005, 0.)
    [(rod(b, (sx * (W / 2 - .055), 0, (zr + .010) / 2), (sx * (W / 2 + .016), 0, (zr + .010) / 2), .0065, BRASS, s("pv", sx), 12), rnd(b, [(0, 0), (.012, 0), (.012, .003), (.006, .006), (0, .006)], (sx * (W / 2 + .013), 0, (zr + .010) / 2), BRASS, s("pc", sx), 16, axis=X * sx)) for sx in (-1, 1)]
    R_ = .0145 + .0018; sag = lambda y: .030 * (1 - (2 * y / D) ** 2); n = 6; xs = np.linspace(-W / 2 + .060, W / 2 - .060, n); m = 5; ys = np.linspace(-D / 2 + .050, D / 2 - .050, m)
    for i, x in enumerate(xs):                                                                  # straps front to back, wrapped round the rails
        a = np.linspace(-1.2, np.pi / 2, 7); y = np.linspace(-D / 2 + .012, D / 2 - .012, 23); wv = A([.0032 * math.cos(np.pi * (np.interp(q, ys, np.arange(m)) + i)) if abs(q) < D / 2 - .03 else 0. for q in y]); P = np.vstack([np.stack([0 * a, -D / 2 - R_ * np.cos(a), zr + R_ * np.sin(a)], 1), np.stack([0 * y, y, zr + R_ - sag(y) + sag(D / 2 - .012) + wv], 1), np.stack([0 * a, D / 2 + R_ * np.cos(a[::-1]), zr + R_ * np.sin(a[::-1])], 1)]) + X * x; T_ = np.gradient(P, axis=0); sweep(b, P, X, np.cross(T_, X), .036, .0030, LEATHER, s("a", i), 8, 6.)
    for j, y in enumerate(ys): x = np.linspace(-W / 2 + .034, W / 2 - .034, 33); wv = A([-.0032 * math.cos(np.pi * (np.interp(q, xs, np.arange(n)) + j)) for q in x]); P = np.stack([x, 0 * x + y, zr + R_ - sag(y) + sag(D / 2 - .012) + wv], 1); sweep(b, P, Y, Z, .036, .0030, BROWNL, s("c", j), 8, 6.)
    return res(b, [box_hull(-W / 2 - .015, W / 2 + .015, -D / 2 - .02, D / 2 + .02, 0, H)], pivot="centre between the feet at floor level", view=dict(HV, eye=1.0, fill=.72), close=dict(at=(0, -.05, .36), dist=.72, az=-112, pitch=24), notes="Folding stool with crossed ash legs on brass pins and a seat woven from leather straps, 39 x 36 cm, 45 cm high. Drawn open; there is no folded pose.")
BROWNL = tint_instance(LEATHER, "Dark", (.62, .52, .46), False)

# ---------------------------------------------------------------- 0810 three-legged chair
@lean(.65)
def three_leg_chair(seed):
    b = PBuf(); hs, H = .445, .86; s = lambda *k: key_seed(seed, *k); t = np.linspace(0, 2 * np.pi, 37)[:-1]; r = lambda a: .215 * (1 + .06 * np.cos(3 * (a + np.pi / 2))); sh = np.stack([r(t) * np.cos(t) * 1.02, r(t) * np.sin(t) * .95], 1); slab(b, sh, (A([0, 0, hs]), X3), .040, OILED, s("s"), r=.013, uvang=np.pi / 2, rings=4)
    def leg(p0, p1, r0, r1, k): p0, p1 = A(p0), A(p1); L = np.linalg.norm(p1 - p0); lathe(b, [(0, 0), (r0 * .72, 0), (r0 * .80, .006), (r0 * .86, L * .10), (r0 * 1.12, L * .34), (r0 * .92, L * .46), (r0 * 1.16, L * .48), (r0 * 1.16, L * .50), (r0 * .92, L * .52), (r0 * 1.10, L * .66), (r1, L * .96), (0, L)], p0, unit(p1 - p0), 18, OILED, k, closed=False, along=True, grime=.4)
    feet = [(-.205, -.205, 0), (.205, -.205, 0), (0, .245, 0)]; tops = [(-.115, -.105, hs - .022), (.115, -.105, hs - .022), (0, .125, hs - .022)]; [leg(f, q, .0175, .0150, s("l", i)) for i, (f, q) in enumerate(zip(feet, tops))]; lp = lambda i, z: A(feet[i], float) + (A(tops[i], float) - A(feet[i], float)) * z / (hs - .022)
    m = (lp(0, .17) + lp(1, .17)) / 2; bar(b, lp(0, .17), lp(1, .17), .0105, s("sf"), OILED, 12, .0005, 0.); bar(b, m, lp(2, .17), .0105, s("sb"), OILED, 12, .0005, 0.)
    a = np.linspace(-.92, .92, 19); yb = lambda u: .300 - .085 * (u / .92) ** 2; crest = np.stack([.205 * a / .92, yb(a), H - .012 - .020 * (a / .92) ** 2], 1); T_ = np.gradient(crest, axis=0); T_ = nrm_rows(T_); N = nrm_rows(np.cross(T_, unit([0, .22, 1.]))); sweep(b, crest, np.broadcast_to(unit([0, .22, 1.]), crest.shape), N, np.interp(np.abs(a), [0, .5, .92], [.082, .074, .050]), .020, OILED, s("cr"), 14, 5.)
    for i, u in enumerate((-.78, -.40, 0, .40, .78)): p1 = A([.205 * u / .92, yb(u) - .002, H - .040 - .020 * (u / .92) ** 2]); p0 = A([.150 * u / .92, .150 - .030 * abs(u), hs - .010]); L = np.linalg.norm(p1 - p0); lathe(b, [(0, 0), (.0075, 0), (.0098, L * .30), (.0112, L * .42), (.0085, L * .7), (.0065, L), (0, L)], p0, unit(p1 - p0), 12, OILED, s("sp", i), closed=False, along=True, grime=.35)
    return res(b, [box_hull(-.21, .21, -.21, .22, 0, hs), [(x, y, z) for x in (-.21, .21) for y, z in ((.13, hs), (.18, hs), (.21, H + .03), (.32, H + .03))]], pivot="centre of the seat at floor level; it faces -Y (Unreal: +Y)", view=dict(HV, eye=1.3, fill=.74), close=dict(at=(0, .05, .55), dist=1.0, az=-120, pitch=12), notes="Small three-legged chair with a thick shaped seat and five spindles under a curved crest, 44 cm wide, seat at 44.5 cm. Three legs stand firm on an uneven floor.")

# ---------------------------------------------------------------- 0811 round seat pad
@lean(.8)
def seat_pad(seed):
    b = PBuf(); R, H = .195, .050; n, m = 72, 15; th = np.arange(n) * 2 * np.pi / n; q = np.sin(np.linspace(0, 1, m) * np.pi / 2); s = lambda *k: key_seed(seed, *k); g = 8
    def zt(r, a): seam = np.abs(np.cos(a * g / 2)) ** .55; body = np.sqrt(np.clip(1 - r ** 4, 0, 1)); return H / 2 * body * (.62 + .38 * np.minimum(1, seam * (r + .15) ** .5 * 1.1)) - H * .22 * np.exp(-(r / .13) ** 2)
    V, F, U = [], [], []; T = TILE_M[LINEN]
    for sg in (1, -1):
        o = len(V); V += [(R * r * math.cos(a), R * r * math.sin(a), sg * max(.0012, float(zt(np.array(r), np.array(a)))) * (1. if r < .9999 else 0.)) for r in q for a in th]
        for i in range(m - 1):
            for j in range(n): k = (j + 1) % n; f = (o + i * n + j, o + (i + 1) * n + j, o + (i + 1) * n + k, o + i * n + k); F.append(f if sg > 0 else f[::-1])
    V = A(V); F = A(F); U = V[F][..., :2] / T + .3; b.add(V, F, U, vcol(V, seed, .25), SLATEL)
    z0 = H / 2 + .001; b.deform(lambda V: V + A([0, 0, z0])); a = th; tube(b, np.stack([(R + .002) * np.cos(a), (R + .002) * np.sin(a), 0 * a + z0], 1), .0058, FLAX, 8, s("p"), closed=True)
    for k in range(g): a0 = (k + .5) * 2 * np.pi / g; r = np.linspace(.10, .97, 10); tube(b, np.stack([R * r * math.cos(a0), R * r * math.sin(a0), z0 + np.maximum(zt(r, np.full(10, a0)), .0015) + .0004], 1), .0014, FLAX, 5, s("st", k))
    rnd(b, [(0, 0), (.018, 0), (.0195, .004), (.014, .009), (0, .011)], (0, 0, z0 + H / 2 * .62 - H * .22 - .002), LEATHER, s("bt"), 22)
    for sx in (-1, 1):
        for k in (-1, 1): p = A([sx * .125, .152, z0]); tube(b, path(s(sx, k), [p, p + A([k * .010, .030, -.004]), p + A([k * .022 + sx * .008, .060, -z0 + .0055]), p + A([k * .040 + sx * .012, .100, -z0 + .0036]), p + A([k * .034 + sx * .026, .145, -z0 + .0036])], 0, 14), .0030, FLAX, 6, seed)
    return res(b, [disc_hull(R, 0, H, 10)], pivot="centre of the underside; the ties are on +Y (Unreal: -Y)", view=dict(HV, **small(.03, 64, .86)), close=dict(at=(-.06, -.08, .045), dist=.42, az=-110, pitch=30), notes="Round tie-on seat pad with eight stitched segments, a leather button and a corded edge, 40 cm across, 5 cm thick. Fits the three-legged chair 0810 and the stool ORRA-0309.")

# ---------------------------------------------------------------- 0812 hanging shelf
@lean(.65)
def hanging_shelf(seed):
    b = PBuf(); W, D = .66, .19; hx = W / 2; s = lambda *k: key_seed(seed, *k); zs = [.045, .345]; H = .60
    prof = [(0, .0), (-.045, .0), (-.095, .030), (-D, .045), (-D, .075), (-.150, .130), (-.128, .200), (-.140, .280), (-D, .345), (-D, .375), (-.130, .440), (-.085, .520), (-.040, .580), (0, H)]
    for sx in (-1, 1):                                                                          # sides cut in a double curve, made of convex strips
        P = A(prof); zq = np.unique(P[:, 1]); yy = lambda z: np.interp(z, P[1:, 1], P[1:, 0]); ln = np.linspace(0, H, 25); pr = np.stack([[yy(z) for z in ln], ln], 1); [prism(b, [(-pr[i, 0], ln[i]), (0, ln[i]), (0, ln[i + 1]), (-pr[i + 1, 0], ln[i + 1])], (A([sx * hx - .009, 0, 0]), np.stack([-Y, Z, -X], 1)), .018, GREEN, s("sd", sx), uvang=np.pi / 2, uv_off=(.2, .3)) for i in range(24)]
        tube(b, np.stack([0 * ln + sx * hx, pr[:, 0] - .0005, ln], 1), .0092, GREEN, 8, s("se", sx))
    for i, z in enumerate(zs): beam(b, (-hx + .008, -D / 2, z), (hx - .008, -D / 2, z), D - .008, .020, OILED, s("s", i), **OK); bar(b, (-hx, -D + .012, z + .052), (hx, -D + .012, z + .052), .0050, s("r", i), BRASS, 9, 0., 0.)
    [beam(b, (-hx + .008, -.007, z), (hx - .008, -.007, z), .014, .060, GREEN, s("bk", z), **CK) for z in (.085, .385, .545)]; [(loop(b, (x, -.016, .560), .014, .003, Y, IRON, s("lp", x), 18, 6), bolt(b, (x, -.012, .574), -Y, .006, s("bl", x))) for x in (-.22, .22)]
    y = -D + .026; e = shelf_books(b, -hx + .012, .13, y, zs[0] + .010, .25, s("b0"), depth=.145); vessel(b, (.225, -.095, zs[0] + .010), .040, .13, .004, GLAZE, s("v"), [(0, 0), (.028, 0), (.032, .005), (.046, .04), (.048, .07), (.038, .105), (.024, .122), (.028, .136), (.024, .136), (.020, .122), (.034, .100), (.042, .07), (0, .02)])
    shelf_books(b, -.06, hx - .012, y, zs[1] + .010, .235, s("b1"), False, depth=.145, hs=(.165, .185, .205, .225)); rnd(b, [(0, 0), (.040, 0), (.042, .004), (.036, .008), (.012, .010), (.010, .030), (.015, .034), (.015, .046), (0, .046)], (-.20, -.10, zs[1] + .010), BRASS, s("cs"), 24); rnd(b, [(0, 0), (.0115, 0), (.0115, .085), (.009, .094), (0, .096)], (-.20, -.10, zs[1] + .055), WAX, s("cw"), 14); tube(b, [(-.20, -.10, zs[1] + .150), (-.199, -.10, zs[1] + .162)], .0011, STOVE, 5, seed)
    return res(b, [box_hull(-hx - .01, hx + .01, -D, 0, 0, .46)], pivot="wall plane, lower edge in the middle; hang it with the lower edge at about 1.25 m", view=dict(HV, **hung(.30, 58, .92, .10, az=-112)), close=dict(at=(-.08, -.1, .16), dist=.62, az=-106, pitch=8), notes="Hanging shelf of two boards between curved sides, 0.68 x 0.20 m, 0.60 m high, with about thirty single books, a glazed jar and a brass candlestick. Thin brass rails keep the books in place.")

# ---------------------------------------------------------------- 0813 two-leaf reed screen
@lean(.6)
def reed_screen(seed):
    b = PBuf(); w, H, a = .68, 1.52, .50; hs = []; s = lambda *k: key_seed(seed, *k); P = [A([-w * math.cos(a), -.5 * w * math.sin(a), 0]), A([0, .5 * w * math.sin(a), 0]), A([w * math.cos(a), -.5 * w * math.sin(a), 0])]
    for i in range(2):
        o, e = P[i], unit(P[i + 1] - P[i]); n = np.cross(e, Z); q = lambda u, v, d_=0.: o + e * u + Z * v + n * d_; g = np.random.default_rng(s("g", i))
        for u in (.026, w - .026): tube(b, [q(u, v) for v in np.linspace(0, H + (.03 if (u < .1) != (i == 1) else 0), 8)], .0165, OILED, 14, s(i, u), amp=.0006, freq=5); rnd(b, [(0, 0), (.0175, 0), (.0175, .004), (.010, .010), (0, .011)], q(u, H + (.03 if (u < .1) != (i == 1) else 0) - .001), OILED, s("c", i, u), 16)
        for v in (.10, .52, H - .07): bar(b, q(.030, v), q(w - .030, v), .0125, s("r", i, v), OILED, 12, .0008, 0.); [wrap(b, q(u, v), Z, .0175, .0026, 3.5, .0055, s("w", i, u, v), RUSH) for u in (.026, w - .026)]
        m = 62; us = np.linspace(.050, w - .050, m)
        for k, u in enumerate(us): v0, v1 = .100 - g.uniform(.030, .055), H - .07 + g.uniform(.030, .060); j = .5 * (-1) ** k; tube(b, [q(u + g.uniform(-.0008, .0008), v, .0155 + g.uniform(-.0006, .0006)) for v in (v0, .52, v1)], .0046 * g.uniform(.80, 1.08), REED, 6, s("rd", i, k), grime=.4)
        for v in (.31, .74, .96, 1.18): [tube(b, np.stack([(o + e * u + Z * (v + sg * .0025 * math.cos(np.pi * kk)) + n * (.0155 + sg * .0058 * math.cos(np.pi * kk))) for kk, u in enumerate(np.linspace(.046, w - .046, m + 1))]), .0014, FLAX, 5, s("t", i, v, sg)) for sg in (-1, 1)]
        for v in (.10, .52, H - .07): [tube(b, [q(us[k0] - .004, v - .016, .021), q(us[k0] + .003, v, .0235), q(us[k0] + .010, v + .016, .021)], .0016, FLAX, 5, s("x", i, v, k0)) for k0 in range(1, m, 4)]
        hs.append([tuple(q(u, v, k * .02)) for u in (0, w) for v in (0, H) for k in (-1, 1)])
    for z in (.30, .82, 1.32): c = A([0, P[1][1], z]); a_ = np.linspace(0, 2 * np.pi, 25)[:-1]; [tube(b, np.stack([c[0] + sg * .024 * math.cos(a) + .024 * np.cos(a_), c[1] - .012 + .022 * np.sin(a_), c[2] + sg * .010 + .010 * np.cos(a_ * 2)], 1), .0036, LEATHER, 6, s("h", z, sg), closed=True) for sg in (-1, 1)]
    return res(b, hs, pivot="floor under the middle hinge line, 0.16 m in front of the hinge", view=dict(HV, eye=1.5, az=-108, fill=.90), close=dict(at=(-.25, 0, 1.15), dist=1.0, az=-112, pitch=6), notes="Two-leaf screen of reeds bound with thread on light round frames, 1.20 m wide as it stands, 1.55 m high. Light shows between the reeds. The leaves are one mesh in this position.")
REED = tint_instance(STRAW, "Reed", (.86, .80, .62), False)

# ---------------------------------------------------------------- 0814 half curtain
@lean(.65)
def half_curtain(seed):
    b = PBuf(); W = 1.04; hx = W / 2; y = -.052; s = lambda *k: key_seed(seed, *k); rod(b, (-hx, y, 0), (hx, y, 0), .0062, BRASS, s("r"), 14)
    for sx in (-1, 1): rnd(b, [(0, 0), (.007, 0), (.008, .004), (.014, .014), (.013, .024), (.006, .031), (0, .032)], (sx * (hx - .002), y, 0), BRASS, s("f", sx), 18, axis=X * sx); x = sx * (hx - .035); rnd(b, [(0, 0), (.018, 0), (.018, .003), (.008, .006), (0, .006)], (x, 0, 0), BRASS, s("w", sx), 20, axis=-Y); rod(b, (x, -.004, 0), (x, y - .001, 0), .0045, BRASS, s("a", sx), 10); loop(b, (x, y, 0), .0092, .0026, X, BRASS, s("l", sx), 16, 6)
    for k, (x0, x1) in enumerate(((-hx + .055, -.055), (.050, hx - .055))):
        n = 84; m = 24; u = np.linspace(0, 1, n); G = np.zeros((n, m, 3)); g = np.random.default_rng(s("c", k)); ph = g.uniform(0, 6); nf = 8
        for j, q in enumerate(np.linspace(0, 1, m)):
            z = np.interp(q, [0, .05, .10, 1], [.034, .009, -.012, -.62]); am = np.interp(q, [0, .05, .10, .3, 1], [.010, .0045, .0050, .016, .026]); off = np.interp(q, [0, .04, .06, .10, .2], [0., -.0095, -.0095, -.004, 0.]); f = np.sin(u * nf * 2 * np.pi + ph + .4 * math.sin(3 * q)) + .25 * np.sin(u * nf * 4 * np.pi + 1.2 * q); fine = .0022 * np.sin(u * nf * 6 * np.pi) * np.interp(q, [0, .1, .25], [1, 1, 0]); G[:, j] = np.stack([(x0 + x1) / 2 + (u - .5) * (x1 - x0) * (1 - .02 * q), y + off + am * f * (q > .06) + am * f * .5 * (q <= .06) + fine, 0 * u + z + .004 * np.sin(u * nf * 2 * np.pi) * q], 1)
        G[..., 1] = np.minimum(G[..., 1], -.010); sheet(b, G[:, ::-1], FLAX, s("s", k), .0026); hem = G[:, -3] + A([0, -.0022, 0]); [tube(b, G[:, j] + A([0, -.0020, 0]), .0014, LINEN, 5, s("h", k, j)) for j in (-3, -4, -5)]
    return res(b, [], pivot="wall or window frame plane, at the height of the brass rod; the cloth hangs 0.62 m below it", view=dict(HV, **hung(-.28, 60, .92, .12, az=-106)), close=dict(at=(-.28, -.05, -.08), dist=.55, az=-108, pitch=6), notes="Short linen curtain for the lower half of a window: brass rod 1.04 m long, two cloths with a gathered head and three red threads above the hem. The cloth does not move; no collision.")

# ---------------------------------------------------------------- 0815 bead strips
@lean(.6)
def bead_strips(seed):
    b = PBuf(); W, zt = .88, 2.06; y = -.040; s = lambda *k: key_seed(seed, *k); bar(b, (-W / 2 - .03, y, zt), (W / 2 + .03, y, zt), .0150, s("p"), OILED, 14, .0006, 0.); [(beam(b, (sx * (W / 2 - .01), -.006, zt - .05), (sx * (W / 2 - .01), -.006, zt + .03), .012, .038, OILED, s("k", sx), up=X, **OK), beam(b, (sx * (W / 2 - .01), -.010, zt - .022), (sx * (W / 2 - .01), y - .016, zt - .022), .026, .014, OILED, s("kk", sx), **OK)) for sx in (-1, 1)]
    N = 27; xs = np.linspace(-W / 2 + .045, W / 2 - .045, N); g = np.random.default_rng(seed); units = []; kinds = [OILED, CREAM, BLUE, GREEN, TERRA]
    def bead(r, h, n=8): return [(0, 0), (r * .55, 0), (r, h * .32), (r, h * .68), (r * .55, h), (0, h)]
    tmp = {}
    def inst(key, make, P):
        if key not in tmp: q = PBuf(); make(q); tmp[key] = (q.V[0], q.F[0], q.U[0], q.C[0] if hasattr(q, "C") and len(q.C) else None, q.mats[0])
        V, F, U, C_, m = tmp[key]; k = len(P); VV = (V[None] + A(P)[:, None]).reshape(-1, 3); FF = np.concatenate([np.where(F >= 0, F + i * len(V), -1) for i in range(k)]); UU = np.concatenate([U + g.random(2) for _ in range(k)]); CC = np.tile(C_, (k, 1)); CC[:, 3] = np.repeat(g.random(k), len(V)); b.add(VV, FF, UU, CC, m)
    reeds, beads = [], {k: [] for k in range(5)}; big = {k: [] for k in range(5)}
    for i, x in enumerate(xs):
        u = abs(i - (N - 1) / 2) / ((N - 1) / 2); zb = .62 - .46 * u ** 1.8 ; z = zt - .030; j = 0; tube(b, [(x, y, zt - .012), (x, y - .003, zb + .4), (x, y, zb + .03)], .0014, FLAX, 5, s("t", i)); loop(b, (x, y, zt), .0165, .0016, X, FLAX, s("lp", i), 14, 5)
        while z > zb + .075:
            band_ = int((zt - z + .10 * math.cos(u * np.pi)) / .30); c = [0, 1, 0, 3, 0, 2, 4][(j + band_) % 7]; L = .046; z -= L; reeds.append((x, y, z)); 
            r_big = j % 6 == 5; z -= .0155 if r_big else .0115; (big if r_big else beads)[(band_ * 2 + i // 3) % 5 if r_big else c].append((x, y, z)); z -= .0008; j += 1
        rnd(b, [(0, 0), (.006, -.004), (.0095, -.016), (.0085, -.030), (.003, -.040), (0, -.042)][::-1], (x, y, z - .001), OILED if i % 2 else TERRA, s("e", i), 10)
    inst("reed", lambda q: lathe(q, [(0, 0), (.0040, .0004), (.0043, .023), (.0040, .0456), (0, .046)], n=7, mat=REED, seed=seed, closed=False, along=True), reeds)
    for k in range(5):
        if beads[k]: inst(("s", k), lambda q: lathe(q, bead(.0072, .0112), n=8, mat=kinds[k], seed=seed + k, closed=False), beads[k])
        if big[k]: inst(("b", k), lambda q: lathe(q, bead(.0108, .0152), n=10, mat=kinds[k], seed=seed + 9 + k, closed=False), big[k])
    return res(b, [], pivot="wall plane at floor level, middle of the doorway (the pole is at z = 2.06)", view=dict(HV, az=-104, eye=1.4, refs=False, lens=46, fill=1.12, ground=False), close=dict(at=(-.12, -.04, 1.55), dist=.8, az=-104, pitch=4), notes="Door strips for a narrow opening of 0.80 m: 27 threads with reed pieces and beads of wood, glazed clay and terracotta; the lower edge rises to an arch in the middle. Modelled at rest, no movement, no collision.")

# ---------------------------------------------------------------- 0816 round rug
@lean(.8)
def round_rug(seed):
    b = PBuf(); R, N = .55, 17; n = 96; rr = [0.]; zz = [.0095]; g = np.random.default_rng(seed)
    for k in range(N): rr += [(k + .5) / N, (k + .94) / N]; zz += [.0125, .0078]
    rr[-1] = 1.; zz[-1] = .004; m = len(rr); th = np.arange(n) * 2 * np.pi / n; wob = lambda a: 1 + .006 * np.sin(3 * a + 1) + .004 * np.sin(7 * a); V = A([(R * r * wob(a) * math.cos(a), R * r * wob(a) * math.sin(a), z + (.004 * max(0, noise3(A([[math.cos(a) * r * 1.6, math.sin(a) * r * 1.6, 0]]), 11)[0]))) for r, z in zip(rr[1:], zz[1:]) for a in th]); V = np.vstack([V, [[0, 0, zz[0]]], np.c_[V[-n:, :2], np.full(n, .0002)], [[0, 0, .0002]]]); F = []; mm = m - 1
    for i in range(mm - 1): j = np.arange(n); k = (j + 1) % n; F.append(np.stack([i * n + j, (i + 1) * n + j, (i + 1) * n + k, i * n + k], 1))
    j = np.arange(n); k = (j + 1) % n; c = mm * n; F += [np.stack([0 * j + c, j, k, 0 * j - 1], 1), np.stack([(mm - 1) * n + j, c + 1 + j, c + 1 + k, (mm - 1) * n + k], 1), np.stack([0 * j + c + 1 + n, c + 1 + k, c + 1 + j, 0 * j - 1], 1)]; F = np.vstack(F); uv = V[:, :2] / (2 * R) * .992 + .5; b.add(V, F, uv[np.where(F >= 0, F, F[:, :1])], vcol(V, seed, .3), RUGR)
    tube(b, path(seed, [(R * .985, .02, .0085), (R * 1.01, .05, .0070), (R * 1.015, .085, .0060), (R * .99, .11, .0052)], 0, 9), np.linspace(.0085, .0050, 9), LINEN, 8, seed); return res(b, [], pivot="centre on the floor", view=dict(HV, az=-62, eye=1.3, refs=False, lens=46, fill=.92), close=dict(at=(.25, -.22, 0), dist=.72, az=-60, pitch=40), notes="Round rug of one long plait of cloth strips wound into a disc, 1.10 m across, 1.3 cm thick, 17 turns. One texture shows the whole rug; do not tile it. No collision.")

# ---------------------------------------------------------------- 0817 wall vase
@lean(.75)
def wall_vase(seed):
    b = PBuf(); H = .25; s = lambda *k: key_seed(seed, *k); q = PBuf(); pr = [(0, 0), (.016, .001), (.028, .012), (.040, .045), (.060, .100), (.071, .150), (.068, .195), (.056, .228), (.060, .244), (.068, H), (.063, H + .003), (.055, .242), (.050, .228), (.061, .192), (.064, .150), (.052, .100), (0, .055)]; rnd(q, pr, (0, 0, 0), GLAZE, s("v"), 48); [band(q, r - .0008, z, z + .006, .0022, s("b", z), n=48, mat=GLAZE) for r, z in ((.0705, .148), (.0545, .226))]; q.deform(lambda V: np.stack([V[:, 0], np.where(V[:, 1] > -.004, (V[:, 1] + .004) * .065 - .004, V[:, 1]) - .002, V[:, 2]], 1)); b.merge(q)
    a = np.linspace(0, np.pi, 13); slab(b, [(-.032, H - .030), (.032, H - .030)] + [(.032 * math.cos(t), H + .030 + .034 * math.sin(t)) for t in a], (A([0, -.0115, 0]), XZY), .0105, GLAZE, s("t"), r=.004); rnd(b, [(0, 0), (.007, 0), (.007, .005), (.004, .008), (0, .009)], (0, -.0110, H + .044), IRON, s("n"), 14, axis=-Y); lathe(b, [(.0085, 0), (.0125, 0), (.0125, .003), (.0085, .003)], (0, -.0112, H + .044), -Y, 18, BRASS, s("nw"))
    g = np.random.default_rng(seed)
    for i in range(7):
        az = -np.pi / 2 + (i - 3) * .42 + g.uniform(-.1, .1); l, h = g.uniform(.05, .15) * (1 if i % 2 else .6), g.uniform(.17, .33); d = A([math.cos(az), math.sin(az), 0]); p = path(s("st", i), [d * .008 + A([0, -.020, .06]), d * .014 + A([0, -.021, .20]), d * .020 + A([0, -.021, .262]), d * (.036 + l * .5) + A([0, -.024, H + h * .5]), d * (.05 + l) + A([0, -.026, H + h])], .005, 18); p[:, 1] = np.minimum(p[:, 1], -.012); tube(b, p, np.linspace(.0026, .0014, 18), RUSH, 6, s("sm", i)); e = unit(p[-1] - p[-3])
        if i % 2 == 0:                                                                     # teasel heads: ribbed egg with a collar of bracts
            r, L = g.uniform(.013, .017), g.uniform(.040, .052); lathe(b, [(0, 0), (r * .62, L * .06), (r, L * .32), (r * .96, L * .60), (r * .60, L * .90), (0, L)], p[-1] - e * .004, e, 22, STRAW, s("h", i), closed=False, rfn=lambda th, q: q * (1 + .10 * np.cos(11 * th)), grime=.7); B = basis(e); [tube(b, [p[-1] - e * .002 + (B[:, 0] * math.cos(t) + B[:, 1] * math.sin(t)) * .004, p[-1] + e * L * .22 + (B[:, 0] * math.cos(t) + B[:, 1] * math.sin(t)) * r * 1.6, p[-1] + e * L * g.uniform(.7, 1.15) + (B[:, 0] * math.cos(t) + B[:, 1] * math.sin(t)) * r * 1.75], [.0013, .0014, .0004], RUSH, 5, s("br", i, k)) for k, t in enumerate(np.linspace(0, 2 * np.pi, 9)[:-1])]
        else:                                                                              # round papery seed coins
            for k in range(6): c = p[-1 - k] + (B2 := basis(e))[:, k % 2] * (.017 * (1 if k % 4 < 2 else -1)) + e * .004; c[1] = min(c[1], -.012); n_ = unit(g.normal(0, 1, 3) + A([0, -1.2, 0])); lathe(b, [(0, 0), (.0125, 0), (.0130, .0005), (.0125, .0010), (0, .0010)], c, n_, 16, PAPER, s("c", i, k), closed=False); tube(b, [p[-1 - k], c], .0008, RUSH, 5, s("cs", i, k))
    b.deform(lambda V: np.stack([V[:, 0], np.minimum(V[:, 1], -.0004), V[:, 2]], 1)); return res(b, [], pivot="wall plane at the foot of the vase; hang it with the foot at about 1.35 m", view=dict(HV, **hung(.24, 62, 1.05, .06, az=-112)), close=dict(at=(0, -.05, .20), dist=.52, az=-114, pitch=8), notes="Half-round glazed vase that hangs on one nail, 14 cm wide, 25 cm high, 7 cm deep, with dried teasels and seed coins. No collision.")

# ---------------------------------------------------------------- 0818 three small pictures
@lean(.8)
def small_frames(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); P1 = [(0, 0), (.030, 0), (.030, .008), (.024, .014), (.016, .015), (.009, .010), (.004, .010), (0, .006)]; P2 = [(0, 0), (.036, 0), (.036, .010), (.028, .019), (.018, .020), (.010, .012), (0, .008)]; y0 = -.006
    def back(c, w, h, k): boards(b, (c[0] + w / 2, -.0028, c[1] - h / 2), (c[0] - w / 2, -.0028, c[1] - h / 2), Z, h, s("bk", k), OILED, (.2, .3), .0045)
    def nail_cord(c, zt, w, k): top = c[1] + zt + .075; rod(b, (c[0], 0, top), (c[0], -.018, top + .004), .0024, BRASS, s("n", k), 10); [tube(b, [(c[0], -.012, top + .002), (c[0] + sg * w, -.006, c[1] + zt - .004)], .0011, CANVAS, 5, s("cd", k, sg)) for sg in (-1, 1)]
    c = (-.17, .02); w, h = .26, .26; frame_ring(b, w, h, P2, OILED, s("a"), y0, c); picture(b, rect_(c, w + .006, h + .006), y0 - .001, PICS, (0, .5, .5, 1), s("pa")); back(c, w + .05, h + .05, 0); nail_cord(c, h / 2 + .030, .09, 0)
    c = (.125, .125); a, k = .085, .112; frame_oval(b, a, k, P1, BRASS, s("b"), y0, c); t = np.arange(40) * 2 * np.pi / 40; picture(b, [(c[0] + (a + .003) * math.cos(q), c[1] + (k + .003) * math.sin(q)) for q in t], y0 - .001, PICS, (.55, .5, .95, 1), s("pb")); prism(b, [(c[0] + (a + .020) * math.cos(q), c[1] + (k + .020) * math.sin(q)) for q in t], (A([0, -.0050, 0]), XZY), .0045, OILED, s("bb")); nail_cord(c, k + .024, .05, 1)
    c = (.135, -.165); w, h = .23, .17; frame_ring(b, w, h, P1, GREEN, s("c"), y0, c); picture(b, rect_(c, w + .006, h + .006), y0 - .001, PICS, (0., .06, .5, .44), s("pc")); back(c, w + .04, h + .04, 2); nail_cord(c, h / 2 + .024, .07, 2)
    c = (-.170, -.245); w, h = .15, .15; frame_ring(b, w, h, P1, OILED, s("d"), y0, c); picture(b, rect_(c, w + .006, h + .006), y0 - .001, PICS, (.5, 0, 1, .5), s("pd")); back(c, w + .04, h + .04, 3); nail_cord(c, h / 2 + .024, .05, 3)
    return res(b, [], pivot="wall plane in the middle of the group, which faces -Y (Unreal: +Y); hang it at 1.5 m", view=dict(HV, **hung(-.02, 60, .92, .04, az=-100)), close=dict(at=(-.02, 0, .02), dist=.62, az=-102, pitch=6), notes="Group of four small pictures for a narrow wall, 0.63 x 0.62 m: a red-sailed boat, a fern, evening hills and a jug, in wood, brass and painted frames on nails and cords. All painted for this set.")
def rect_(c, w, h): return [(c[0] - w / 2, c[1] - h / 2), (c[0] + w / 2, c[1] - h / 2), (c[0] + w / 2, c[1] + h / 2), (c[0] - w / 2, c[1] + h / 2)]

# ---------------------------------------------------------------- 0819 hook board
@lean(.7)
def hook_board(seed):
    b = PBuf(); W = .52; s = lambda *k: key_seed(seed, *k); q = [(-W / 2 + .03, -.055), (W / 2 - .03, -.055), (W / 2, -.025), (W / 2, .025), (W / 2 - .03, .055), (-W / 2 + .03, .055), (-W / 2, .025), (-W / 2, -.025)]; slab(b, q, (A([0, -.020, 0]), XZY), .020, GREEN, s("b"), r=.006); xs = (-.17, 0, .17)
    for i, x in enumerate(xs):
        plate(b, [A([x + u, -.0205, v]) for u, v in ((-.014, -.045), (.014, -.045), (.017, 0), (.014, .045), (-.014, .045), (-.017, 0))], -Y, .004, IRON, s("pl", i)); [bolt(b, (x, -.0245, v), -Y, .0045, s("bo", i, v)) for v in (-.034, .034)]
        tube(b, path(s("u", i), [(x, -.022, .012), (x, -.050, .016), (x, -.085, .030), (x, -.105, .062), (x, -.108, .080)], 0, 20), np.linspace(.0062, .0046, 20), IRON, 9, s("hu", i)); blob(b, (x, -.108, .086), (.0095, .0095, .0095), IRON, s("k", i), 2, .02); tube(b, path(s("l", i), [(x, -.022, -.010), (x, -.040, -.030), (x, -.060, -.036), (x, -.074, -.022), (x, -.077, -.008)], 0, 18), np.linspace(.0056, .0042, 18), IRON, 9, s("hl", i)); blob(b, (x, -.077, -.003), (.0080, .0080, .0080), IRON, s("m", i), 2, .02)
    [bolt(b, (sx * (W / 2 - .032), -.0205, 0), -Y, .007, s("w", sx)) for sx in (-1, 1)]; M = rot("x", 1.42) @ rot("z", .3); straw_hat(b, A([xs[0] - .02, -.045, -.015 - .06]), .185, s("hat"), M)            # hat on the first hook, bag on the last
    p = A([xs[2], -.070, -.040]); bw, bh = .27, .30; zt = -.40; u = np.linspace(-1, 1, 25); [tube(b, path(s("bs", k), [(xs[2] + k * bw * .30, -.055 + k * .004, zt + .010), (xs[2] + k * bw * .26, -.056 + k * .004, zt + .16), (xs[2] + k * .030, -.060, -.075), (xs[2], -.064, -.0285)], 0, 18), .0052, FLAX, 7, seed) for k in (-1, 1)]; th = np.linspace(0, 2 * np.pi, 41); lv = [(0., .85, .24), (.03, .97, .30), (.12, 1.02, .36), (.30, 1.00, .34), (.60, .96, .24), (.92, .97, .15), (1., 1., .13), (1., .985, .10), (.90, .95, .11), (.55, .94, .20), (.10, .98, .31)]
    G = A([[(xs[2] + bw / 2 * rx * math.copysign(abs(math.cos(t)) ** .75, math.cos(t)), min(-.012, -.062 + bw * ry * .5 * math.copysign(abs(math.sin(t)) ** .9, math.sin(t))) + .004 * math.sin(6 * t + z * 9), zt - bh + bh * z + .012 * math.cos(2 * t) * (z > .8)) for t in th] for z, rx, ry in lv]); sheet(b, G[:, ::-1], FLAX, s("bag"), .0035); prism(b, [(xs[2] + bw / 2 * .84 * math.cos(t), min(-.014, -.062 + bw * .115 * math.sin(t))) for t in np.linspace(0, 2 * np.pi, 25)[:-1]], (A([0, 0, zt - bh + .004]), X3), .004, FLAX, s("bb")); glyph(b, "wave", A([xs[2], -.062 - bw * .165, zt - bh * .55]), .10, seed, LINEN)
    return res(b, [], pivot="wall plane at the middle of the board, which faces -Y (Unreal: +Y); hang it at 1.65 m", view=dict(HV, **hung(-.26, 58, .94, .12, az=-112)), close=dict(at=(0, -.06, -.02), dist=.62, az=-114, pitch=6), notes="Short board with three forged double hooks, 0.52 m wide, with a straw hat and a linen bag. No collision.")

# ---------------------------------------------------------------- 0820 hanging laundry sack
@lean(.7)
def wall_hamper(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R = .175; yc = -R - .030; H = .66; a = np.arange(48) * 2 * np.pi / 48; tube(b, np.stack([R * np.cos(a), yc + R * np.sin(a), 0 * a], 1), .0062, IRON, 9, s("r"), closed=True)
    for sx in (-1, 1): x = sx * .085; yb = yc + math.sqrt(R * R - x * x); beam(b, (x, -.003, -.055), (x, -.003, .045), .024, .006, IRON, s("wp", sx), up=Y, **IK); [bolt(b, (x, -.0062, z), -Y, .005, s("wb", sx, z)) for z in (-.042, .034)]; tube(b, [(x, -.004, 0), (x, yb - .002, 0)], .0062, IRON, 9, s("wa", sx)); tube(b, path(s("wd", sx), [(x, -.006, -.048), (x, -.020, -.030), (x, yb + .004, -.006)], 0, 8), .0045, IRON, 8, s("wc", sx))
    n = 97; th = np.linspace(0, 2 * np.pi, n); lv = [(0., .10, -.0), (.02, .52, 0), (.06, .80, .0), (.14, .98, 0), (.30, 1.10, 0), (.55, 1.12, 0), (.80, 1.02, 0), (.93, .97, 0), (.985, .995, 0), (1.004, 1.04, 0), (1.0, 1.085, 0), (.97, 1.10, 0), (.90, 1.12, 0)]; rows = []
    for k, (z, r, _) in enumerate(lv): p = np.interp(k, [0, 2, 5, 8, 10, 12], [.02, .05, .045, .030, .035, .065]); rows.append([(R * r * (1 + p * math.sin(9 * t + 1.1 * z) + .4 * p * math.sin(17 * t + 2)) * math.cos(t) * (1 + .05 * math.sin(z * 5)), yc + R * r * (1 + p * math.sin(9 * t + 1.1 * z) + .4 * p * math.sin(17 * t + 2)) * math.sin(t) * .97, -H + H * z + (0. if k < 9 else .003) - (.012 * math.sin(9 * t) if k == 12 else 0)) for t in th])
    G = A(rows); G[..., 1] = np.minimum(G[..., 1], -.010); G[-4:, :, 1] = np.minimum(G[-4:, :, 1], -.009); sheet(b, G[:, ::-1], STRIPE, s("sk"), .0035, swap=True); prism(b, [(R * .12 * math.cos(t), yc + R * .12 * math.sin(t)) for t in th[:-1:6]], (A([0, 0, -H + .003]), X3), .004, STRIPE, s("bt"))
    g = np.random.default_rng(seed); prism(b, [(R * .93 * math.cos(t), min(yc + R * .93 * math.sin(t), -.014)) for t in np.linspace(0, 2 * np.pi, 25)[:-1]], (A([0, 0, -.070]), X3), .01, FLAX, s("in"), grime=.6); [pillow_body(q := PBuf(), (0, 0, 0), .24, .17, .075, s("c", i), m, 2.2, .016, .016) and None or b.merge(q.xform(rot("z", az) @ rot("x", tl), A([x, y, z]))) for i, (x, y, z, az, tl, m) in enumerate(((-.045, yc - .02, -.035, .4, .25, FLAX), (.050, yc + .03, -.020, 1.5, -.3, SLATEL), (.010, yc - .06, .000, -.5, .35, CANVAS)))]
    G = A([[(x + .03 + .006 * math.sin(k * 1.3), yc - R * np.interp(k, [0, 2, 4, 10], [.3, .8, 1.12, 1.20]) + .010 * math.sin(x * 60 + k * .3), np.interp(k, [0, 2, 4, 10], [.030, .034, .012, -.20]) + .012 * x / .06) for k in range(11)] for x in np.linspace(-.055, .055, 12)]); sheet(b, G[:, ::-1], LINEN, s("tw"), .0035)
    return res(b, [], pivot="wall plane at the height of the iron ring; hang it at about 0.95 m", view=dict(HV, **hung(-.28, 58, .98, .16, az=-116)), close=dict(at=(0, -.2, -.04), dist=.72, az=-116, pitch=26), notes="Laundry sack of striped cloth folded over an iron ring on two wall arms, 0.40 m deep, 0.66 m long, full of washing with a towel over the edge. Leaves the floor free. No collision.")
