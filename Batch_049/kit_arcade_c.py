"""V4 under the arcade, third part: ORRA-1571 supply counter, 1572 booth, 1573 roll-down blind, 1574 arch-head awning, 1575 ceiling sign, 1576 free pier, 1577 tiled dado, 1578 keystone number, 1579 pier show case, 1580 lamp with a copper bell."""
from kit_front import *

# ---------------------------------------------------------------- 1571 supply counter with round corners and three staved bins
Q4 = dict(a=1.50, d=.62, R=.34, H=.96, xs=(-.98, -.36, .26), r=.265, hz=.80)
def _round_plan(a, d, R, o=0., n=7):
    """Half plan of the counter seen from above: from the back left round the front to the back right; o = outward offset."""
    t = lin(math.pi, math.pi * 1.5, n); L_ = [(-a + R + (R + o) * math.cos(q), -d + R + (R + o) * math.sin(q)) for q in t]; return A([(-a - o, 0.)] + L_ + [(-x, y) for x, y in L_[::-1]] + [(a + o, 0.)])
def acoop_counter(seed):
    """Origin: middle of the keeper's side, floor level; customers stand at -Y."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); a, d, R, H = Q4["a"], Q4["d"], Q4["R"], Q4["H"]; m = P_TEAL; r = np.random.default_rng(seed)
    def band(o0, o1, z0, z1, mat, k, gr=.45): P0, P1 = _round_plan(a, d, R, o0), _round_plan(a, d, R, o1); loft_out(b, [np.array([(*p1, z0), (*p1, z1), (*p0, z1), (*p0, z0)]) for p0, p1 in zip(P0, P1)], mat, s("bd", k) % 97, gr)
    band(-.05, .0, .0, .10, m, 0); band(-.05, .010, .10, .125, BRASS, 1); band(-.045, .0, H - .16, H - .052, m, 2); band(-.05, .012, H - .172, H - .155, m, 3)
    P = _round_plan(a, d, R, -.006, 9)                       # upright tongue boards round the plan
    S_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = int(round(S_[-1] / .088)); at = lambda q: A([np.interp(q, S_, P[:, 0]), np.interp(q, S_, P[:, 1])]); e = lin(0, S_[-1], n + 1)
    for k in range(n): fr, L_ = seg(at(e[k]), at(e[k + 1])); bx(b, fr, .0012, L_ - .0012, .10, H - .15, -.026, .0, m, s("tb", k), "v", r=.005, grime=.5)
    PT = [(x, y) for x, y in _round_plan(a, d, R, .045, 9)]; back = .02          # top in four planks, cut to the plan
    pl = ccw([(PT[0][0], back)] + PT[1:-1] + [(PT[-1][0], back)]); ys = lin(-d - .046, back, 5)
    for k in range(4): q = cut_between(pl, 1, ys[k] + .0010, ys[k + 1] - .0010); prism(b, ccw(q), (A([0, 0, H]), I3), .050, TIMBER, s("tp", k), 0, grime=.45)
    zb = .02; boards(b, FL, -a + .02, a - .02, -d + .06, -.02, .10, .125, "u", s("bf"), .12, .16); [bx(b, FR, x - .015, x + .015, .0, H - .05, .012, d - .05, TIMBER, s("dv", x), "v", r=.004, grime=.5) for x in (-a + .025, -.5, .5, a - .025)]; [boards(b, FL, p + .016, q - .016, -.42, -.03, .50, .524, "u", s("sf", p), .12, .16) for p, q in ((-a + .025, -.5), (-.5, .5), (.5, a - .025))]
    for k in range(3): p = -.48 + .32 * k; T(b, p + .006, p + .314, H - .175, H - .055, -.005 + 0, .012, TIMBER, s("dw", k), "u", (A([0, .004, 0]), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1))); boss(b, [(0, .020), (.012, .017), (.015, .009), (.006, .003), (.006, -.002)], (-p - .16, .016, H - .115), (0, 1, 0), 10, BRASS, 5)
    [shelf_pots(b, xs, -.20, z, 13 + i, (.16, .26), rmax=.07, n=10) for i, (xs, z) in enumerate((((-1.3, -1.1, -.9, -.7), .5243), ((.75, .95, 1.2), .5243)))]; [crate(b, x0, x1, -.42, -.06, .1255, .24, s("cr", x0), 2) for x0, x1 in ((-1.40, -.98), (-.92, -.56), (.62, 1.10))]
    for i, x in enumerate(Q4["xs"]):                        # bins: staves, two hoops, brass rim
        rb = Q4["r"]; hz = Q4["hz"]; nst = 15; cy = -d - .02
        for k in range(nst): t0, t1 = math.pi + math.pi * k / nst - .10 * (k == 0), math.pi + math.pi * (k + 1) / nst + .10 * (k == nst - 1); fr, L_ = seg(V3(x + rb * math.cos(t0), cy + rb * math.sin(t0), 0)[:2], V3(x + rb * math.cos(t1), cy + rb * math.sin(t1), 0)[:2]); bx(b, fr, .001, L_ - .001, .03, hz, -.026, .0, TIMBER, s("sv", i, k), "v", r=.004, grime=.55)
        for z in (.16, .62): loft_out(b, [np.array([(x + (rb + o) * math.cos(t), cy + (rb + o) * math.sin(t), z_) for o, z_ in ((.0045, z - .016), (.0045, z + .016), (-.003, z + .016), (-.003, z - .016))]) for t in lin(math.pi, 2 * math.pi, 17)], IRON, 5, .6)
        loft_out(b, [np.array([(x + (rb + o) * math.cos(t), cy + (rb + o) * math.sin(t), z_) for o, z_ in ((.006, hz - .012), (.006, hz + .010), (-.030, hz + .010), (-.030, hz - .012))]) for t in lin(math.pi, 2 * math.pi, 17)], BRASS, 6, .4)
        kd, rr, col_ = (("onion", .034, 0), ("potato", .036, 0), ("pear", .038, 0))[i]; fill_round(b, (x, cy), rb - .030, cy, hz - .096, rr, kd, s("hp", i)); prism(b, ccw([(x + (rb - .02) * math.cos(t), cy + (rb - .02) * math.sin(t)) for t in lin(math.pi, 2 * math.pi, 13)]), (A([0, 0, hz - .085]), I3), .02, TIMBER, 5, grime=.9)
        T(b, x - rb - .01, x + rb + .01, hz - .02, H - .165, -(cy - .004) - .024, -cy + .012, m, s("bb", i), "u")
    lathe(b, [(0, 0), (.07, 0), (.075, .01), (.075, .10), (.066, .10), (.062, .012), (0, .012)], (.62, -.34, H), n=18, mat=COPPER, seed=5); T(b, .86, 1.16, H, H + .018, .16, .44, TIMBER, s("sl"), "u"); T(b, .875, 1.145, H + .018, H + .021, .175, .425, CANVAS, 6, "u", r=0)
    footed(b, .4, .5); ctx.hbox(-a, a, -d, 0, 0, H - .05); ctx.hulls.append([(x, y, z) for x, y in _round_plan(a, d, R, .045) for z in (H - .05, H)]); [ctx.hulls.append([(x + Q4["r"] * math.cos(t), -d - .02 + Q4["r"] * math.sin(t), z) for t in lin(math.pi, 2 * math.pi, 7) for z in (0, Q4["hz"])]) for x in Q4["xs"]]
    return done(ctx, module=None, pivot="middle of the keeper's side, floor level", connections=[(f"lid_{k + 1}", (x, -d - .035, Q4["hz"] + .012), (0, 0, 1)) for k, x in enumerate(Q4["xs"])] + [("scale", (.95, -.30, H), (0, 0, 1))], view=dict(az=-60), close=dict(at=(-.2, -.6, .8), az=-62, pitch=22, dist=2.2), notes="Supply counter of the co-operative for the arcade, 3.00 x 0.62 m, 0.96 m high: round corners with upright boards, three staved bins on the customers' side with loose lids, drawers and shelves on the keeper's side. Stands in the walk in front of any V4 shop; leave 0.75 m behind it for the keeper.")
def fill_round(b, c, R_, y1, z, r, kind, seed):
    """Fruit in offset rows inside a circle, only up to the line y = y1."""
    g = np.random.default_rng(seed); h = r * 1.80
    for j in range(-9, 10):
        y = c[1] + j * h
        for i in range(-9, 10):
            x = c[0] + (i + .5 * (j % 2)) * 2.08 * r
            if math.hypot(x - c[0], y - c[1]) < R_ - r and y < y1 - r * .8: fruit(b, (x + g.uniform(-.06, .06) * r, y + g.uniform(-.06, .06) * r, z + r + g.uniform(0, .35) * r), r * g.uniform(.90, 1.), kind, key_seed(seed, i, j), axis=(g.uniform(-1, 1), g.uniform(-1, 1), 1.4), n=9)
def acoop_lid(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); R_ = Q4["r"] + .012; P = ccw([(R_ * math.cos(t), R_ * math.sin(t)) for t in lin(math.pi, 2 * math.pi, 21)]); xs = lin(-R_ - .001, R_ + .001, 5)
    for k in range(4): prism(b, ccw(cut_between(P, 0, xs[k] + .0008, xs[k + 1] - .0008)), (A([0, 0, .024]), I3), .024, TIMBER, s("p", k), math.pi / 2, grime=.45)
    [T(b, -w_, w_, .0245, .044, y - .022, y + .022, TIMBER, s("l", y), "u") for y, w_ in ((.05, .235), (.185, .165))]; lathe(b, [(0, 0), (.012, 0), (.014, .012), (.024, .022), (.020, .034), (0, .038)], (0, -.115, .0238), n=12, mat=TIMBER, seed=5, along=True); [flat(b, FL, [(x - .012, -.05), (x + .012, -.05), (x + .012, .0), (x - .012, .0)], .0275, .003, BRASS, 5) for x in (-.15, .15)]; [rod(b, (x - .022, .004, .026), (x + .022, .004, .026), .006, BRASS, 5, 8) for x in (-.15, .15)]
    ctx.hulls.append([(x, y, z) for x, y in P for z in (0, .03)]); return done(ctx, module=None, pivot="middle of the hinge line, underside", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-60, pad=1.2), close=dict(at=(0, -.12, .02), az=-60, pitch=30, dist=.9), notes="Lid of a bin, used three times. Closed at 0; opens to -50 degrees about X, then it leans on the edge of the counter top.")
def acoop_scale(seed):
    """Beam scale under an iron hoop."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); [T(b, x - .055, x + .055, .0, .022, -.055, .055, TIMBER, s("f", x)) for x in (-.27, .27)]; T(b, -.27, .27, .004, .020, -.018, .018, TIMBER, s("f1")); t = lin(math.pi, 0, 19); sweep(b, np.vstack([[(-.27, 0, .018), (-.27, 0, .22)], [(.27 * math.cos(q), 0, .30 + .27 * math.sin(q)) for q in t], [(.27, 0, .22), (.27, 0, .018)]]), .024, .008, (0, 1, 0), GIRON, 5, .45)
    ring(b, (0, 0, .545), .014, .0035, (0, 1, 0), BRASS, 5, 12, 6); T(b, -.006, .006, .45, .535, -.004, .004, BRASS, 6, "v", r=.001); splat(b, FR, 0, [(.435, .010), (.445, .018), (.462, .010), (.47, .004)], .010, .005, BRASS, 5); c = curve(V3(-.20, 0, .425), V3(0, 0, .475), V3(.20, 0, .425), 13); sweep(b, c, .010, .014, (0, 1, 0), BRASS, 7, .4); T(b, -.0025, .0025, .33, .44, -.0065, -.0035, IRON, 7, "v", r=0)
    for q in (-1, 1):
        x = q * .198; tube(b, [(x, 0, .428), (x + .006, 0, .418), (x, 0, .405), (x - .005, 0, .412)], .0022, BRASS, 5, 5); zp = .118; lathe(b, [(0, 0), (.055, .004), (.080, .020), (.086, .032), (.082, .032), (.074, .022), (.052, .008), (0, .005)], (x * 1.0, 0, zp), n=20, mat=BRASS, seed=6 + q, grime=.35); [rod(b, (x + .080 * math.cos(a_), .080 * math.sin(a_), zp + .030), (x, 0, .406), .0016, BRASS, 5, 5) for a_ in (.3, .3 + 2 * math.pi / 3, .3 + 4 * math.pi / 3)]
    [lathe(b, [(0, 0), (r_, 0), (r_, h * .7), (r_ * .5, h * .78), (r_ * .55, h), (0, h)], (x, y, .0), n=12, mat=BRASS, seed=9) for x, y, r_, h in ((-.10, -.09, .024, .055), (-.04, -.10, .020, .045), (.01, -.10, .016, .036), (.05, -.10, .013, .030))]
    ctx.hbox(-.30, .30, -.09, .09, 0, .58); return done(ctx, module=None, pivot="middle, on the counter", connections=[("stand", (0, 0, 0), (0, 0, -1))], view=dict(az=-64, ground_z=-.96), close=dict(at=(0, 0, .28), az=-64, pitch=10, dist=1.1), notes="Beam scale with two brass pans under an iron hoop, with four weights. For any counter.")

# ---------------------------------------------------------------- 1572 booth that fills an arcade bay: three hinged screens, two chests with a board, goods
def _screen(b, f, W_, H, s, k):
    [T(b, a, c, .0, H, -.030, 0, P_MUST, s("ss", k, a), "v", f, r=.005) for a, c in ((0, .05), (W_ - .05, W_))]; [T(b, .048, W_ - .048, a, c, -.028, -.002, P_MUST, s("sr", k, a), "u", f) for a, c in ((.10, .16), (.80, .855), (H - .065, H - .005))]; nu, nv = 5, 7
    for q in (-1, 1):                                       # crossed laths in the upper field
        x0, x1, z0, z1 = .05, W_ - .05, .85, H - .062; p = .135
        for i in range(-12, 24):
            c = x0 + i * p; pts = []
            for x, z in ((x0, z0 + (x0 - c) * q), (x1, z0 + (x1 - c) * q)): pts.append((x, z))
            (xa, za), (xb, zb_) = pts; t0, t1 = 0., 1.
            for lo, hi, a_, d_ in ((z0, z1, za, zb_ - za),):
                ta, tb_ = (lo - a_) / d_, (hi - a_) / d_; t0, t1 = max(t0, min(ta, tb_)), min(t1, max(ta, tb_))
            if t1 - t0 < .05: continue
            P0, P1 = (xa + (xb - xa) * t0, za + (zb_ - za) * t0), (xa + (xb - xa) * t1, za + (zb_ - za) * t1); w = -.009 if q > 0 else -.018; ts(b, P3(f, *P0, w), P3(f, *P1, w), .009, .020, P_MUST, s("lt", k, q, i), up=f[1] @ A(unit((-(P1[1] - P0[1]), P1[0] - P0[0], 0))), checks=0, r=.002, step=2.)
    O, R = f; sheet(b, f, .052, W_ - .052, .162, .798, -.016, LINEN, s("cl", k), 9, 5, .006); T(b, .05, W_ - .05, .158, .170, -.020, -.010, P_MUST, 5, "u", f)
def abooth_screen(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); H, W1, W2 = 1.86, 1.30, .86; ang = math.radians(24); c, q = math.cos(ang), math.sin(ang)
    fm = (A([-W1 / 2, 0, 0]), FR[1]); _screen(b, fm, W1, H, s, 0); _screen(b, (A([W1 / 2 + .004, -.002, 0]), np.stack([(c, -q, 0), (0, 0, 1.), (-q, -c, 0)], 1)), W2, H, s, 1); _screen(b, (A([-W1 / 2 - .004 - c * W2, -.002 - q * W2, 0]), np.stack([(c, q, 0), (0, 0, 1.), (q, -c, 0)], 1)), W2, H, s, 2)
    [rod(b, (x, -.008, z - .04), (x, -.008, z + .04), .008, IRON, 5, 8) for x in (-W1 / 2 - .002, W1 / 2 + .002) for z in (.30, 1.55)]; r = np.random.default_rng(seed)
    footed(b, .3, .5); ctx.hbox(-W1 / 2, W1 / 2, -.01, .03, 0, H); [ctx.hulls.append([(sg * (W1 / 2 + d * c) + 0, -d * q + e, z) for d in (0, W2) for e in (-.02, .02) for z in (0, H)]) for sg in (-1, 1)]
    return done(ctx, module=None, pivot="middle of the back, floor level", connections=[("counter", (0, -.95, 0), (0, -1, 0))], view=dict(az=-62), close=dict(at=(.2, 0, 1.2), az=-62, pitch=6, dist=1.9), notes="Folding screen of three leaves, 2.87 m wide when open and 1.86 m high: lattice above, linen below. It closes the back of a vendor's place between two arcade piers; no roof is needed under the arcade.")
def abooth_counter(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed)
    for k, x in enumerate((-.62, .62)):                     # two travelling chests stand on end as trestles
        w, d, h = .52, .46, .74; f0 = (A([x, -d / 2, 0]), FR[1])
        for j, (fr, L_) in enumerate(((f0, w), ((A([x, d / 2, 0]), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1)), w), (POSTF(x + w / 2, 0, 1, 0), d), (POSTF(x - w / 2, 0, -1, 0), d))): boards(b, fr, -L_ / 2, L_ / 2, .03, h, -.022, .0, "v", s("ch", k, j), .10, .15, mat=(P_BLUE, P_RED)[k]); [T(b, -L_ / 2 - .0, L_ / 2 + .0, z, z + .035, .0, .003, IRON, 5 + j, "u", fr, r=.001) for z in (.10, .62)]; [T(b, *sorted((q * L_ / 2, q * (L_ / 2 - .035))), .03, h, .0002, .0045, IRON, 6, "v", fr, r=.001) for q in (-1, 1)]; [dnail(b, P3(fr, q * (L_ / 2 - .018), z, .0045), fr[1][:, 2], .006, 5) for q in (-1, 1) for z in (.06, .24, .42, .58, .71)]
        bx(b, FL, x - w / 2 + .01, x + w / 2 - .01, -d / 2 + .01, d / 2 - .01, .03, h - .01, (P_BLUE, P_RED)[k], 5, r=0); [T(b, x - w / 2 + .02, x + w / 2 - .02, .0, .032, y - .03, y + .03, TIMBER, s("ft", k, y)) for y in (-.16, .16)]; [tube(b, [P3(POSTF(x + q * w / 2, 0, q, 0), u, .44 - .05 * math.sin(math.pi * (u + .08) / .16), .012 + .02 * math.sin(math.pi * (u + .08) / .16)) for u in lin(-.08, .08, 9)], .008, ROPE, 6, 5) for q in (-1, 1)]
    boards(b, FL, -1.10, 1.10, -.36, .30, .741, .775, "u", s("tp"), .15, .20); [T(b, x - .03, x + .03, .712, .7405, -.28, .34, TIMBER, s("tl", x), "w") for x in (-.98, .0, .98)]; [boards(b, FL, -1.02, 1.02, y0, y1, z - .022, z, "u", s("st", z), .10, .14) for y0, y1, z in ((-.10, .12, .90), (.12, .30, 1.03))]; [T(b, x - .012, x + .012, .7755, z, y - .10, y + .09, TIMBER, s("sp", x, z), "v") for x in (-1.0, .0, 1.0) for y, z in ((-.0, .877), (-.21, 1.007))]
    P = np.array([[(x, -.365 - .004, .775 - v * .50) for v in lin(0, 1, 9)] for x in lin(-1.08, 1.08, 49)]); x_ = P[:, :, 0]; v_ = (.775 - P[:, :, 2]) / .50; P[:, :, 1] -= .010 + .020 * v_ ** .7 * (1 + np.sin(x_ * 22 + 1.2 * np.sin(x_ * 5))); skin(b, P, YELLOW, s("sk"), .003, .4, shade=.55, swap=True); T(b, -1.095, 1.095, .745, .772, .358, .372, TIMBER, s("sb"))
    footed(b, .3, .5); ctx.hbox(-1.1, 1.1, -.36, .30, .70, .78); [ctx.hbox(x - .26, x + .26, -.23, .23, 0, .72) for x in (-.62, .62)]; ctx.hbox(-1.02, 1.02, -.10, .30, .78, 1.03)
    return done(ctx, module=None, pivot="middle of the counter, floor level", connections=[("goods", (0, 0, .775), (0, 0, 1))], view=dict(az=-62), close=dict(at=(.3, -.3, .7), az=-60, pitch=14, dist=1.9), notes="Travelling counter: a board of 2.20 x 0.66 m with two steps lies on two chests that hold the goods on the way. Place it 0.95 m in front of the screen.")
def _abgoods(ctx, b, s, r):
    z = .0003; n = 6
    for i in range(6): x = -.92 + .13 * i; [T(b, x - .055, x + .055, z + .012 * j, z + .012 * j + .0115, .20, .34, (LINEN, CANVAS, YELLOW, STRIPE)[(i + j) % 4], s("f", i, j), "u", r=.004) for j in range(2 + (i * 2) % 3)]
    for i in range(7): bolt_of_cloth(b, (.02 + .135 * i, -.255, z + .034), (.0, 1, 0), .17, .032, (YELLOW, LINEN, CANVAS, LINEN, YELLOW, CANVAS, LINEN)[i], s("b", i))
    shelf_pots(b, lin(-.92, -.10, 6), .01, .125, 31, (.10, .16), (CREAM, GLAZE, TERRA), ("vase", "bowl", "jar", "bottle"), rmax=.05, n=12); [spool(b, (x, .005, .1253), s("sp", i), (LINEN, CANVAS, YELLOW, STRIPE)[i % 4]) for i, x in enumerate(lin(.14, .94, 8))]
    [vessel(b, (x, .21, .2553), s("v", i) % 99, .045, .17, gm) for i, (x, gm) in enumerate(((-.90, G_SEA), (-.74, G_AMBER), (-.58, G_SEA)))]; crate(b, -.42, .02, .125, .295, .255, .07, s("cr"), 1); heap(b, -.40, .0, .145, .275, .27, .026, "plum", s("h"), 2, 8); [bolt_of_cloth(b, (x, .21, .2553 + h / 2), (.0, .06, 1), h, .036, mt, s("u", i)) for i, (x, h, mt) in enumerate(((.20, .34, CANVAS), (.32, .30, LINEN), (.46, .36, STRIPE), (.60, .28, YELLOW), (.72, .33, LINEN), (.86, .30, CANVAS)))]
    ctx.hulls.append([(x, y, z_) for x in (-1.0, 1.0) for y, z_ in ((-.35, 0), (-.35, .08), (.27, .60), (.27, .26))]); return dict(view=dict(az=-62, ground_z=-.775), close=dict(at=(.2, -.1, .15), az=-62, pitch=24, dist=1.4))
abooth_goods = goods(_abgoods, "middle of the counter, z = 0 on the board (0.775 m above the floor)", "Cloths, thread, small jars and a crate of plums for the steps of the booth counter. Hide it when the vendor has gone.")

# ---------------------------------------------------------------- 1573 roll-down blind between two arcade piers
D4 = dict(w=3.0, up=.10, drop=2.18, y=-.05)
def ablind_head(seed):
    """Origin: middle of the head board, underside of the ceiling beams."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); a = D4["w"] / 2; T(b, -a - .10, a + .10, -.075, -.001, -.05, .10, TIMBER, s("hb"), r=.008, checks=2)
    for x in (-a * .62, a * .62):                           # two pulley blocks, ropes lead to the cleat on the right
        T(b, x - .030, x + .030, -.175, -.0755, .035, .042, IRON, 5, "v", r=.002); T(b, x - .030, x + .030, -.175, -.0755, .070, .077, IRON, 5, "v", r=.002); [lathe(b, [(0, -.011), (.030, -.011), (.030, -.007), (.022, -.002), (.022, .002), (.030, .007), (.030, .011), (0, .011)], (x, -.056, -.135), (0, 1, 0), 16, TIMBER, 5, along=True)]; rod(b, (x, -.030, -.135), (x, -.082, -.135), .006, IRON, 5, 8)
    for x in (-a - .04, a + .04): T(b, x - .012, x + .012, -.30, -.076, -.01, .05, IRON, 5, "v", r=.003); lathe(b, [(0, 0), (.019, 0), (.019, .012), (.010, .014), (.010, .03), (0, .03)], (x - np.sign(x) * .012, -.022, -.245), (-np.sign(x), 0, 0), 12, IRON, 6)
    xr = a + .02; P = [(-a * .62, -.056, -.104), (0, -.056, -.115), (a * .62, -.056, -.102), (a - .05, -.058, -.108), (xr + .02, -.062, -.20), (xr + .03, -.060, -.9), (xr + .03, -.055, -1.36)]; tube(b, P, .0065, ROPE, 6, 5); tube(b, [(a * .62 + .001, -.066, -.104), (a - .06, -.070, -.112), (xr + .005, -.076, -.21), (xr + .012, -.074, -.9), (xr + .012, -.066, -1.38)], .0065, ROPE, 6, 6)
    T(b, xr - .010, xr + .054, -1.56, -1.30, .010, .034, TIMBER, s("cb"), "v", r=.005); T(b, xr + .010, xr + .034, -1.455, -1.425, .034, .062, IRON, 6, "w", r=.002) ; ts(b, (xr + .018, -.066, -1.52), (xr + .026, -.066, -1.36), .012, .018, IRON, 6, up=(0, -1, 0), checks=0, r=.004); [tube(b, [(xr + .022 + .020 * math.cos(q), -.055 - .004 * (k % 2) + .003 * math.sin(2 * q), -1.44 + .055 * math.sin(q) + .004 * k) for q in lin(0, 2 * math.pi, 15)[:-1]], .0065, ROPE, 6, 7 + k, closed=True) for k in range(3)]
    ctx.hbox(-a - .10, a + .10, -.10, .05, -.18, 0); return done(ctx, module=None, pivot="middle of the head board, on the underside of the ceiling beams (2.72 m)", connections=[("cloth", (0, 0, -.18), (0, 0, -1)), ("ceiling", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-2.72), close=dict(at=(.9, -.05, -.12), az=-60, pitch=-8, dist=1.4), notes="Head of a roll-down blind between two arcade piers, 3.20 m: oak board under the first ceiling beam, two pulleys, ropes down to a cleat on the right pier. The cloth is separate and comes in two states: down and rolled up. Place it 0.30 m behind the inner face of the arcade.")
def ablind_down(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); a = D4["w"] / 2 - .03; z1, z0 = -.18, -D4["drop"]; n, mm = 61, 15; X_, V = lin(-a, a, n), lin(0, 1, mm); P = np.zeros((n, mm, 3))
    for j, v in enumerate(V): P[:, j] = np.c_[X_ * (1 - .010 * math.sin(math.pi * v)), .012 * np.sin(X_ * 4.1 + 2 * v) * v + .018 * math.sin(math.pi * v) * np.cos(X_ * 1.1) - .010 * np.abs(np.sin(X_ * 3.3)) * v, np.full(n, z1 + (z0 - z1) * v)]
    skin(b, P, STRIPE, s("cl"), .003, .4, shade=.6, swap=True); [lathe(b, [(0, -a - .015), (r_, -a - .015), (r_, a + .015), (0, a + .015)], (0, .0, z), (1, 0, 0), 10, TIMBER, 5 + k, along=True) for k, (r_, z) in enumerate(((.020, z1 + .004), (.017, z0 + .006)))]; [T(b, x - .012, x + .012, z1 - .014, -.0745, .0195, .0235, IRON, 5, "v", FR, r=.001) for x in (-a * .84, -a * .30, a * .30, a * .84)]
    for x in (-a, -a / 3, a / 3, a): x = x * .985; ring(b, (x, -.004, z0 - .020), .016, .003, (0, 1, 0), BRASS, 5, 12, 6); q = lin(0, 1, 9); tube(b, np.c_[x + .015 * np.sin(q * 6), -.006 + .010 * np.sin(q * 5), z0 - .034 - q * .22], .004, ROPE, 5, 6)
    ctx.hbox(-a, a, -.03, .03, z0, z1); return done(ctx, module=None, pivot="same origin as the head", connections=[("head", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-2.72), close=dict(at=(.8, 0, -1.7), az=-60, pitch=6, dist=1.8), notes="Striped cloth of the blind, let down: 2.94 m wide, lower edge 0.54 m above the walk, four tie lines for windy evenings. Swap it with ArcadeBlind_ClothUp; do not show both.")
def ablind_up(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); a = D4["w"] / 2 - .03; r = np.random.default_rng(seed); X_ = lin(-a, a, 41); t = lin(0, 2 * math.pi, 17); zc = -.268; P = np.zeros((41, 17, 3))
    for i, x in enumerate(X_): rr = .066 + .004 * math.sin(x * 7) - .008 * max(math.exp(-((x - .55 * a) / .05) ** 2), math.exp(-((x + .55 * a) / .05) ** 2)); P[i] = np.c_[np.full(17, x), rr * np.cos(t) * .96, zc - .010 * math.sin(math.pi * (x + a) / (2 * a)) + rr * np.sin(t)]
    P[:, -1] = P[:, 0]; skin(b, P[:, ::-1], STRIPE, s("rl"), .003, .4); [lathe(b, [(0, 0), (.064, 0), (.064, .004), (0, .010)], (q * a, 0, zc), (q, 0, 0), 16, STRIPE, 6) for q in (-1, 1)]; sheet(b, (A([0, -.066, 0]), FR[1]), -a, a, zc, -.180, .0, STRIPE, s("tp"), 15, 3, .003); [lathe(b, [(0, 0), (.017, 0), (.017, .03), (0, .03)], (q * (a + .010), 0, zc), (q, 0, 0), 10, TIMBER, 5, along=True) for q in (-1, 1)]
    for x in (-a * .62, a * .62): tube(b, [(x, -.076 * math.sin(q) * .96, zc - .008 - .079 * math.cos(q)) for q in lin(-2.6, 2.6, 17)], .0065, ROPE, 6, 5); tube(b, [(x, -.052, -.112), (x + .003, -.060, -.150), (x, -.040, -.200)], .0065, ROPE, 6, 6)
    lathe(b, [(0, -a - .015), (.020, -a - .015), (.020, a + .015), (0, a + .015)], (0, 0, -.176), (1, 0, 0), 10, TIMBER, 5, along=True)
    ctx.hbox(-a, a, -.08, .08, -.35, -.16); return done(ctx, module=None, pivot="same origin as the head", connections=[("head", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-2.72), close=dict(at=(.8, 0, -.27), az=-60, pitch=-8, dist=1.3), notes="The same cloth rolled up under the head board in two rope slings. Lowest point 2.36 m above the walk.")

# ---------------------------------------------------------------- 1574 pleated striped fan in the head of the arch
def afan(seed):
    """Origin: middle of the opening at the spring line, inner face of the arch."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); a, rise = 1.60, .77; A_ = arch_pts(a, 0, rise, 0, 57); n = 14; hub = .16; f = FR
    S_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A_, axis=0), axis=1))]; e = lin(0, S_[-1], n + 1); at = lambda q, k=1.: (np.interp(q, S_, A_[:, 0]) * k, np.interp(q, S_, A_[:, 1]) * k); T(b, -a - .02, a + .02, -.040, .010, -.030, .030, P_DEEP, s("bar"), r=.008); sweep(b, [(x, 0, z) for x, z in A_], .044, .034, (0, 1, 0), P_DEEP, s("rim"), .45, bevel=.2)
    hp = lambda t: (hub * math.cos(t), hub * math.sin(t) + .004)
    for k in range(n):                                      # each pleat: from valley to ridge to valley
        G_ = np.zeros((5, 9, 3)); q5 = lin(e[k], e[k + 1], 5); t5 = lin(math.pi * (1 - k / n), math.pi * (1 - (k + 1) / n), 5)
        for i in range(5):
            x1, z1 = at(q5[i], .985); x0, z0 = hp(t5[i]); dp = (0, .55, 1, .55, 0)[i]
            for j, v in enumerate(lin(0, 1, 9)): G_[i, j] = (x0 + (x1 - x0) * v, -(.004 + .050 * dp * math.sin(math.pi * (.12 + .80 * v)) ** .8), max(.012, z0 + (z1 - z0) * v - .010 * math.sin(math.pi * v) * dp))
        skin(b, G_, (CANVAS, YELLOW)[k % 2], s("pl", k), .003, .35, shade=.6, swap=True)
    for k in range(1, n): x1, z1 = at(e[k]); x0, z0 = hp(math.pi * (1 - k / n)); rod(b, (x0, .004, z0), (x1, .004, z1), .006, IRON, s("rd", k) % 97, 7)
    prism(b, ccw([(hub * 1.12 * math.cos(t), hub * 1.12 * math.sin(t) + .008) for t in lin(0, math.pi, 17)]), mv(FR, w=.034), .060, P_DEEP, s("hb"), grime=.45); [sweep(b, [(.030 * math.cos(t), -.035, .012 + .030 * math.sin(t)), (hub * .98 * math.cos(t), -.038, .012 + hub * .98 * math.sin(t))], .010, .010, (0, 1, 0), P_CREAM, 5, .4, bevel=.3) for t in lin(.22, math.pi - .22, 7)]
    valance(b, np.c_[lin(-a + .01, a - .01, 41), np.full(41, -.032), np.full(41, -.034)], .16, STRIPE, s("va"), scal=.267, amp=.05, trim=ROPE); [T(b, q * a - .035, q * a + .035, -.10, .03, -.045, -.030, IRON, 5, "v", r=.002) for q in (-1, 1)]
    pts = [(x, z) for x, z in A_[::7]]; ctx.hulls.append([(x, y, z) for x, z in pts for y in (-.06, .03)]); ctx.hbox(-a, a, -.05, .03, -.20, .02); return done(ctx, module=None, pivot="middle of the opening at the spring line of the arch (x = 2.00, z = 1.77 of ArcadeStone_4m)", connections=[("arch", (0, 0, 0), (0, 1, 0))], view=dict(az=-64, ground_z=-1.92), close=dict(at=(.35, 0, .25), az=-64, pitch=2, dist=1.7), notes="Fixed awning for the head of the wide stone arch: fourteen pleats in cream and yellow between a timber hub and the arch, scalloped edge below. It keeps the low sun out of the walk. Place it with the spring line at z = 1.77 m in bays with a counter or a bench; the scallops hang down to 1.57 m, too low for a way through.")

# ---------------------------------------------------------------- 1575 sign across the walk, hung from the ceiling beams
def ayoke(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); T(b, -.44, .44, -.135, -.060, -.030, .030, TIMBER, s("y"), r=.012, checks=1)
    for q in (-1, 1): x = q * .34; T(b, x - .016, x + .016, -.145, .0, .030, .036, IRON, 5, "v", r=.001); T(b, x - .016, x + .016, -.145, .0, -.036, -.030, IRON, 5, "v", r=.001); T(b, x - .016, x + .016, -.146, -.1355, -.036, .036, IRON, 6, r=.001); T(b, x - .045, x + .045, -.0085, -.0005, -.055, .055, IRON, 6, r=.002); [dbolt(b, (x + d, 0.045 * e, -.0085), (0, 0, -1), .006, 5) for d, e in ((-.03, 1), (.03, -1))]; T(b, x - .012, x + .012, -.060, -.008, -.028, .028, IRON, 7, "v", r=.001); [dbolt(b, (x, -.036 * e, -.098), (0, -e, 0), .008, 5) for e in (-1, 1)]; ring(b, (q * .27, 0, -.150), .017, .0045, (0, 1, 0), IRON, 5, 14, 6)
    [lathe(b, [(0, 0), (.030, .004), (.036, .018), (.026, .034), (.012, .044), (0, .046)], (q * .44, 0, -.0975), (q, 0, 0), 12, TIMBER, 5, along=True) for q in (-1, 1)]
    ctx.hbox(-.48, .48, -.036, .036, -.146, 0); return done(ctx, module=None, pivot="middle, underside of the ceiling beams (2.72 m)", connections=[("board", (0, 0, -.150), (0, 0, -1)), ("beam", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-2.72), close=dict(at=(0, 0, -.08), az=-60, pitch=-10, dist=1.2), notes="Timber yoke on two iron straps for a sign that hangs crosswise over the arcade walk, so that people who walk along read it. Turn it by 90 degrees: the beams run across the walk, the yoke hangs from two neighbouring ones or from one beam lengthwise.")
def _sign(seed, kind):
    """Board with a frame, both faces blank. Origin on the swing axis."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed)
    if kind == 0: P = [(.40 * math.copysign(abs(math.cos(t)) ** .82, math.cos(t)), -.265 + .185 * math.copysign(abs(math.sin(t)) ** .82, math.sin(t))) for t in lin(0, 2 * math.pi, 41)[:-1]]
    else: h = [(-.40, -.10), (-.43, -.16), (-.40, -.22), (-.40, -.37), (-.30, -.395), (-.12, -.40), (0, -.445), (.12, -.40), (.30, -.395), (.40, -.37), (.40, -.22), (.43, -.16), (.40, -.10), (.20, -.085), (.0, -.060), (-.20, -.085)]; P = h
    P = A(ccw(P)); d_ = np.roll(P, -1, 0) - np.roll(P, 1, 0); Q = P + np.stack([-d_[:, 1], d_[:, 0]], 1) / np.linalg.norm(d_, axis=1)[:, None] * .038 if kind == 0 else A([(x * .905, -.245 + (z + .245) * .80) for x, z in P]); ringplate(b, mv(FR, w=.019), P, Q, .038, P_BLUE if kind == 0 else P_PLUM, s("rp"), .45)
    xs = lin(P[:, 0].min(), P[:, 0].max(), 6)               # ground of upright boards cut to the inner outline
    if kind == 0:
        for k in range(5): q = cut_between(ccw(A([(x * 1.02, -.265 + (z + .265) * 1.02) for x, z in Q])), 0, xs[k] + .0008, xs[k + 1] - .0008); prism(b, ccw(q), mv(FR, w=.011), .022, P_CREAM, s("g", k), math.pi / 2, grime=.45)
    else:
        for x0, x1 in zip(xs[:-1], xs[1:]): up_ = lambda x: float(np.interp(x, [-.44, -.40, -.20, 0, .20, .40, .44], [-.12, -.115, -.100, -.080, -.100, -.115, -.12])); dn = lambda x: float(np.interp(x, [-.44, -.30, -.12, 0, .12, .30, .44], [-.36, -.370, -.380, -.415, -.380, -.370, -.36])); a0, a1 = max(x0, -.394) + .0008, min(x1, .394) - .0008; mid = [0.] if a0 < 0 < a1 else []; prism(b, ccw([(a0, dn(a0)), *[(m, dn(m)) for m in mid], (a1, dn(a1)), (a1, up_(a1)), *[(m, up_(m)) for m in mid], (a0, up_(a0))]), mv(FR, w=.011), .022, P_CREAM, s("g", x0), math.pi / 2, grime=.45)
    zt = lambda x: max(z for (xa, za), (xb, zb) in zip(P, np.roll(P, -1, 0)) if min(xa, xb) - 1e-9 <= x <= max(xa, xb) + 1e-9 for z in ([za + (zb - za) * (x - xa) / (xb - xa)] if abs(xb - xa) > 1e-9 else [max(za, zb)]))
    for q in (-1, 1): x = q * .27; z = zt(x); T(b, x - .013, x + .013, z - .075, z + .006, .019, .023, IRON, 5, "v", r=.001); T(b, x - .013, x + .013, z - .075, z + .006, -.023, -.019, IRON, 5, "v", r=.001); T(b, x - .013, x + .013, z + .001, z + .008, -.023, .023, IRON, 5, r=.001); [dbolt(b, (x, -.023 * e, z - .045), (0, -e, 0), .005, 5) for e in (-1, 1)]; chain(b, [(x, 0, z + .010), (x, 0, -.008)], .0036, 5) if z < -.045 else ring(b, (x, 0, (z + .0) / 2), abs(z) / 2 + .003, .0036, (1, 0, 0), IRON, 5, 12, 6)
    ctx.hulls.append([(x, y, z) for x, z in P[::2] for y in (-.02, .02)]); return done(ctx, module=None, pivot="swing axis: middle between the two rings", connections=[("ring", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-2.57), close=dict(at=(0, 0, -.25), az=-64, pitch=2, dist=1.2), notes=("Oval board, 0.80 x 0.37 m" if kind == 0 else "Shaped board, 0.86 x 0.39 m") + ", " + ("blue" if kind == 0 else "plum") + " frame, both faces blank and light for lettering. Lower edge about 2.12 m above the walk. May swing by a few degrees about X.")
asign_oval = lambda seed: _sign(seed, 0)
asign_shape = lambda seed: _sign(seed, 1)

# ---------------------------------------------------------------- 1576 free-standing pier for the corner of an arcade, and its respond at the wall
def _chamf(a, c): return [(a, -a + c), (a, a - c), (a - c, a), (-a + c, a), (-a, a - c), (-a, -a + c), (-a + c, -a), (a - c, -a)]
def _pier4(seed, half):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); r = np.random.default_rng(seed); cut = (lambda P: ccw(clip_poly(ccw(P), (0, 1.), -.0005))) if half else ccw
    def blk(a, z0, z1, c, k, moss=0.): P = cut(_chamf(a, c)); prism(b, P, (A([0, 0, z1]), I3), z1 - z0, LIME, s("bl", k), 0, moss=moss, grime=.5)
    def sq(a, z0, z1, k, moss=0., **q): bx(b, FL, -a, a, -a, (-.0005 if half else a), z0, z1, LIME, s("sq", k), **dict(dict(hewn=True, r=.013, amp=.003, chips=.009, moss=moss, grime=.5), **q))
    sq(.31, ZB, .16, 0, .25); sq(.275, .163, .30, 1, .12); zs = [.303, .62, .96, 1.28, 1.62, 1.94, 2.16]
    for k in range(6): z0, z1 = zs[k], zs[k + 1] - .004; c = .012 if k in (0, 5) else .055; hewn_oct(b, .225, c, z0, z1, s("sh", k), half)
    sq(.255, 2.16, 2.235, 2); sq(.31, 2.239, 2.33, 3)       # necking, abacus; corbels on every free side carry the beams
    for k, (dx, dy) in enumerate(((0, -1), (1, 0), (-1, 0)) + (() if half else ((0, 1),))):
        f = POSTF(dx * .255, dy * .255, dx, dy); w0 = .0
        if half and dx: f = (f[0] + f[1][:, 0] * (-.155 if dx > 0 else .155) * 1., f[1])
    sq(.235, 2.334, 2.60, 4); footed(b); ctx.hulls.append([(x, y, z) for x in (-.31, .31) for y in (-.31, 0 if half else .31) for z in (ZB, .16)]); ctx.hulls.append([(x, y, z) for x in (-.235, .235) for y in (-.235, 0 if half else .235) for z in (.16, 2.6)]); ctx.hulls.append([(x, y, z) for x in (-.31, .31) for y in (-.31, 0 if half else .31) for z in (2.16, 2.33)])
    return done(ctx, module=None, pivot=("middle of the back on the wall face" if half else "middle of the pier") + ", floor level", connections=[("head", (0, 0, 2.60), (0, 0, 1))], view=dict(az=-60, ground_z=ZS), close=dict(at=(0, -.1, 2.0), az=-60, pitch=-4, dist=1.6), notes=("Respond: the front half of the same pier, against a wall where an arcade begins or ends." if half else "Free-standing limestone pier for the corner of an arcade, shaft 0.45 m square with chamfered corners, foot and head 0.62 m, head at 2.60 m to carry a beam or girder of the arcade slices. The foot reaches 0.30 m below the floor. All four sides are dressed."))
def hewn_oct(b, a, c, z0, z1, seed, half=False):
    """Block of the shaft with chamfered corners: four faces and four chamfers, slightly uneven."""
    r = np.random.default_rng(seed); P = A(_chamf(a, c)); P = ccw(clip_poly(ccw(P), (0, 1.), -.0005)) if half else ccw(P); e = .007; Q = A(inset_poly(P, e)); j = r.uniform(-.002, .002, 2); rings = [np.c_[Q + j, np.full(len(Q), z0)], np.c_[P + j, np.full(len(P), z0 + e)], np.c_[P + j, np.full(len(P), z0 + (z1 - z0) * .35)], np.c_[P + j, np.full(len(P), z0 + (z1 - z0) * .7)], np.c_[P + j, np.full(len(P), z1 - e)], np.c_[Q + j, np.full(len(Q), z1)]]; loft_out(b, rings, LIME, seed % 97, .5)
apier_free = lambda seed: _pier4(seed, False)
apier_wall = lambda seed: _pier4(seed, True)

# ---------------------------------------------------------------- 1577 tiled dado: plain field on the slant, border of overlapping rings, moulded cap
TD = dict(H=.98, v0=.115, v1=.705, b0=.720, b1=.925)
def _dado_part(b, f, u0, u1, seed, ends=(0, 0)):
    """u0..u1 must be a multiple of 0.25 m."""
    s = Sd(seed); bx(b, f, u0 + .0005, u1 - .0005, .002, TD["H"] - .012, .0, .010, GRIT, 3, r=0, grime=.7); n = int(round((u1 - u0) / .25)); h = (TD["v1"] - TD["v0"]) / 5
    for k in range(n):                                      # skirting
        a, c = u0 + .25 * k, u0 + .25 * (k + 1); bx(b, f, a + .0012, c - .0012, .0, TD["v0"] - .003, .006, .024, GLAZE, s("sk", k), r=.004, grime=.45)
        for j in range(5):                                  # half-offset field in two whites with single green tiles
            o = .0625 if j % 2 else 0.
            for i in range(2):
                p, q = a + .125 * i + o, a + .125 * (i + 1) + o
                for p_, q_ in (((p, q),) if q <= u1 + 1e-6 else ((p, u1), (u0, u0 + q - u1))): col_ = GLAZE if (2 * k + i + 3 * j) % 7 == 0 else (CREAMG if (i + j + k) % 3 else CREAM); bx(b, f, p_ + .0012, q_ - .0012, TD["v0"] + h * j + .0012, TD["v0"] + h * (j + 1) - .0012, .008, .0195 + .0006 * ((i + j) % 2), col_, s("f", k, i, j) if q <= u1 + 1e-6 else s("f", 0, 1, j), r=.0022, grime=.3)
        cu, cv = (a + c) / 2, (TD["b0"] + TD["b1"]) / 2; bx(b, f, a + .0012, c - .0012, TD["b0"] - .012, TD["b0"], .008, .026, TERRA, s("l0", k), r=.003); bx(b, f, a + .0012, c - .0012, TD["b1"], TD["b1"] + .012, .008, .026, TERRA, s("l1", k), r=.003); bx(b, f, a + .0012, c - .0012, TD["b0"] + .0012, TD["b1"] - .0012, .008, .0185, GLAZE, s("bg", k), r=.0022, grime=.3)
        R_ = .078; [tube(b, [P3(f, cu + R_ * math.cos(q), cv + R_ * math.sin(q), .0200) for q in lin(0, 2 * math.pi, 25)[:-1]], .0072, CREAM, 6, s("rg", k) % 97, closed=True)]; boss(b, [(0, .013), (.014, .012), (.022, .007), (.027, .0)], P3(f, cu, cv, .0185), f[1][:, 2], 16, TERRA, 5)
        [tube(b, [P3(f, e + d * R_ * math.cos(q), cv + R_ * math.sin(q), .0200 + .0065 * (abs(math.sin(q)) < .75)) for q in lin(-math.pi / 2, math.pi / 2, 11)], .0072, CREAMG, 6, 5, caps=True) for e, d in ((a, 1), (c, -1))]
    pr = [(.0, TD["H"] - .042), (.024, TD["H"] - .042), (.030, TD["H"] - .034), (.030, TD["H"] - .026), (.044, TD["H"] - .018), (.048, TD["H"] - .009), (.044, TD["H"]), (.0, TD["H"])]
    for k in range(n * 1): e0, e1 = (ends[0] if k == 0 else 0), (ends[1] if k == n - 1 else 0); loft_out(b, [[P3(f, u + e * w_, v_, w_) for w_, v_ in pr] for u, e in ((u0 + .25 * k + (.0007 if not e0 else 0), e0), (u0 + .25 * (k + 1) - (.0007 if not e1 else 0), e1))], GLAZE, s("cp", k) % 97, .3)
def dado_1m(seed):
    ctx = Ctx(seed); b = ctx.b; _dado_part(b, FR, 0., 1., seed); ctx.hbox(0, 1, -.03, 0, 0, TD["H"]); return done(ctx, module=(1., 0, TD["H"]), tiles=("x",), pivot="lower left corner on the wall face, floor level", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0))], view=dict(az=-64, pad=1.05), close=dict(at=(.5, 0, .75), az=-62, pitch=8, dist=1.1), notes="Glazed dado for arcade walls, 1.00 x 0.98 m, up to 48 mm deep: skirting, five rows of field tiles, a border of linked rings and a moulded cap. Tiles in x; the ring border repeats every 0.25 m.")
def dado_corner(seed):
    ctx = Ctx(seed); b = ctx.b; _dado_part(b, (A([-.25, 0, 0]), FR[1]), 0., .25, seed, (0, 1)); _dado_part(b, FX, 0., .25, seed + 1, (-1, 0)); [bx(b, (A([0, 0, 0]), np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1)), .0005, .0215, v0, v1, .0005, .0215, m_, 5 + k, "v", r=.006, grime=.35) for k, (v0, v1, m_) in enumerate(((.0, TD["v0"] - .003, GLAZE), (TD["v0"], .41, CREAMG), (.413, TD["b0"] - .014, CREAMG), (TD["b0"] - .012, TD["b1"] + .012, TERRA)))]
    ctx.hbox(-.25, 0, -.03, 0, 0, TD["H"]); ctx.hbox(0, .03, 0, .25, 0, TD["H"]); return done(ctx, module=None, pivot="outer wall corner, floor level", connections=[("left", (-.25, 0, 0), (-1, 0, 0)), ("right", (0, .25, 0), (0, 1, 0))], view=dict(az=-50, pad=1.05), close=dict(at=(0, 0, .8), az=-48, pitch=10, dist=.9), notes="Outer corner of the dado, 0.25 m to either side, with rounded corner pieces and a mitred cap.")
def dado_end(seed, sg=1):
    ctx = Ctx(seed); b = ctx.b; _dado_part(b, FR, *((0., .25) if sg > 0 else (-.25, 0.)), seed); x0 = .25 if sg > 0 else -.25 - .036; bx(b, FR, x0 + .001, x0 + .035, .0, TD["H"] - .001, .0, .040, GLAZE, 5, "v", r=.010, grime=.35); ctx.hbox(*sorted((0, sg * .286)), -.04, 0, 0, TD["H"])
    return done(ctx, module=None, pivot="joint to the strip, wall face, floor level", connections=[("joint", (0, 0, 0), (-sg, 0, 0))], view=dict(az=-60, pad=1.05), close=dict(at=(sg * .15, 0, .8), az=-58, pitch=8, dist=.9), notes=f"{'Right' if sg > 0 else 'Left'} end of the dado with an upright glazed nosing, 0.29 m wide.")
dado_end_left = lambda seed: dado_end(seed, -1)

# ---------------------------------------------------------------- 1578 number on a keystone
def _keystone(ctx, seed):
    b = ctx.b; s = Sd(seed); P = ccw([(-.105, -.20), (.105, -.20), (.150, .21), (-.150, .21)]); bx_ = .022; R0 = [(x, z) for x, z in P]
    f_ = lambda k, w: [P3(FR, x * k, .005 + (z - .005) * k, w) for x, z in P]; loft_out(b, [f_(1., .0), f_(1., .050), f_(.955, .066)], LIME, s("ks"), .5); bx(b, FR, -.175, .175, .213, .262, .0, .096, LIME, s("cp"), hewn=True, r=.008, amp=.0015, chips=.005, grime=.5, moss=.1); prism(b, ccw([(-.085, -.236), (.085, -.236), (.102, -.202), (-.102, -.202)]), mv(FR, w=.048), .048, LIME, s("bt"), grime=.5)
    E_ = [(.092 * math.cos(t), .018 + .118 * math.sin(t)) for t in lin(0, 2 * math.pi, 33)[:-1]]; tube(b, [P3(FR, x, z, .068) for x, z in E_], .0095, LIME, 8, 5, closed=True, grime=.5); return [(x * .93, .018 + (z - .018) * .93) for x, z in E_]
def key52(seed):
    ctx = Ctx(seed); b = ctx.b; E_ = _keystone(ctx, seed); O = [0, .35, .7, 1.]; loft_out(b, [[P3(FR, x * k, .018 + (z - .018) * k, .0655 + h) for x, z in E_] for k, h in ((1.03, -.004), (1.0, .003), (.75, .0085), (.40, .0115), (.05, .0125))], CREAM, 6, .3); digit(b, "5", (-.036, .018), .098, 5, .0765, t=.070); digit(b, "2", (.036, .018), .098, 8, .0765, t=.070)
    ctx.hbox(-.15, .15, -.09, 0, -.236, .262); return done(ctx, module=None, pivot="middle of the keystone, on the wall face", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-64, ground_z=-2.6, pad=1.5), close=dict(at=(0, 0, .01), az=-66, pitch=4, dist=.85), notes="Number on a keystone: wedge-shaped stone, 0.30 x 0.50 m, with an oval glazed disc, number 52 in relief. Set it over the crown of an arch, for ArcadeStone_4m at x = 2.00, z = 2.76 m. KeystoneNumber_Blank has the disc without figures.")
def key_blank(seed):
    ctx = Ctx(seed); b = ctx.b; E_ = _keystone(ctx, seed); loft_out(b, [[P3(FR, x * k, .018 + (z - .018) * k, .0655 + h) for x, z in E_] for k, h in ((1.03, -.004), (1.0, .003), (.75, .0085), (.40, .0115), (.05, .0125))], CREAM, 6, .3)
    ctx.hbox(-.15, .15, -.09, 0, -.236, .262); return done(ctx, module=None, pivot="middle of the keystone, on the wall face", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-64, ground_z=-2.6, pad=1.5), close=dict(at=(0, 0, .01), az=-66, pitch=4, dist=.85), notes="The same keystone with an empty glazed disc for your own figures.")

# ---------------------------------------------------------------- 1579 show case round a free pier
V4C = dict(i=.265, o=.52, z0=.0, zb=.72, zt=1.86)
def _acase(seed):
    """Glazed on all four sides; the hollow in the middle takes the shaft of ArcadePier_Free (0.45 m)."""
    ctx = Ctx(seed); b = ctx.b; g = Buf(); s = Sd(seed); m = P_DEEP; o, i_, zb, zt = V4C["o"], V4C["i"], V4C["zb"], V4C["zt"]; F4_ = [POSTF(0, -o, 0, -1), POSTF(o, 0, 1, 0), POSTF(0, o, 0, 1), POSTF(-o, 0, -1, 0)]
    for x in (-1, 1):
        for y in (-1, 1): T(b, *sorted((x * (o - .052), x * o)), .165, zt + .06, *sorted((y * (o - .052), y * o)), m, s("p", x, y), "v", r=.007, wear=.003)
    for k, f in enumerate(F4_):
        q = o - .054; T(b, -o - .02, o + .02, .163, .235, -.06 + (.0012 if k % 2 else 0), .020 - (.0015 if k % 2 else 0), m, s("b", k), "u", f) if k % 2 == 0 else T(b, -o + .06, o - .06, .163, .235, -.06, .0185, m, s("b", k), "u", f); stall(b, f, -q, q, .235, zb - .045, m, s("st", k), 2, -.004, .055, .038); T(b, *((-o - .022, o + .022) if k % 2 == 0 else (-o + .062, o - .062)), zb - .045, zb, -.062, .022, m, s("sl", k), "u", f, r=.007); glazed(b, g, f, -q, q, zb - .002, zt + .002, m, s("g", k), 2, (.5,), .034, .040, .036, .034, .016, w=-.005); T(b, -q, q, zt, zt + .06, -.05, -.002, m, s("h", k), "u", f)
    pr = [(.0, .0), (.030, .0), (.042, .020), (.066, .034), (.070, .055), (.0, .058)]
    for k, f in enumerate(F4_): loft_out(b, [[P3(f, e * (o + w_), zt + .060 + v_, w_ - .03 * (w_ == 0)) for w_, v_ in pr] for e in (-1, 1)], m, s("co", k) % 97, .4); quad(b, [P3(f, -o - .064, zt + .1175, .064), P3(f, o + .064, zt + .1175, .064), P3(f, i_, zt + .150, i_ - o), P3(f, -i_, zt + .150, i_ - o)], COPPER)
    for z in (zb + .010, zb + .40, zb + .77):               # shelves round the hollow
        for y0, y1, x0, x1 in ((-o + .045, -i_, -o + .045, o - .045), (i_, o - .045, -o + .045, o - .045)): boards(b, FL, x0, x1, y0, y1, z - .018, z, "u", s("sh", z, y0), .10, .14)
        for x0, x1 in ((-o + .045, -i_), (i_, o - .045)): boards(b, FL, x0, x1, -i_ + .001, i_ - .001, z - .018, z, "v", s("si", z, x0), .10, .14)
    for k, f in enumerate([POSTF(0, -i_, 0, -1), POSTF(i_, 0, 1, 0), POSTF(0, i_, 0, 1), POSTF(-i_, 0, -1, 0)]): boards(b, f, -i_ + (.0 if k % 2 else .014), i_ - (.0 if k % 2 else .014), .30, zt + .145, -.013, .0, "v", s("in", k), .09, .13, mat=P_CREAM)
    f = F4_[0]; [hinge_leaf(b, F4_[k], o, zb, zt, s) for k in (0, 2)]; bx(b, FL, -o + .03, o - .03, -o + .03, -i_, .165, .19, m, 5, r=0); footed(b, .5, .4)
    for x0, x1, y0, y1 in ((-o, o, -o, -i_), (-o, o, i_, o), (-o, -i_, -i_, i_), (i_, o, -i_, i_)): ctx.hbox(x0, x1, y0, y1, .163, zt + .15)
    return ctx, g, dict(module=None, pivot="middle of the pier, floor level", connections=[("goods", (0, 0, zb + .010), (0, 0, 1))], view=dict(az=-60), close=dict(at=(0, -.5, 1.25), az=-62, pitch=8, dist=1.8), notes="Glazed show case that goes round the free-standing arcade pier like a collar: 1.04 m square, 2.01 m high, stands on the foot of the pier (0.16 m). Three shelf levels, seen from all sides. In reality it comes in two halves; here it is one mesh.")
def hinge_leaf(b, f, o, zb, zt, s): [rod(b, P3(f, -o + .056, z - .03, .002), P3(f, -o + .056, z + .03, .002), .006, BRASS, 5, 8) for z in (zb + .2, zt - .2)]; knob(b, f, o - .072, (zb + zt) / 2, -.004, 5, BRASS, .012)
acase_body, acase_glass = front_mesh(_acase), glass_mesh(_acase)
def _acgoods(ctx, b, s, r):
    o, i_ = V4C["o"] - .07, V4C["i"]; m_ = (o + i_) / 2 + .02; kinds = ("jar", "vase", "bottle", "lidded", "urn", "bowl", "crock"); mats = (GLAZE, CREAM, TERRA, CREAMG)
    for j, z in enumerate((.0003, .3903, .7603)):
        for k in range(4):
            c, q = ((0, -1), (1, 0), (0, 1), (-1, 0))[k]; t = (-q, c)
            for i, u in enumerate(lin(-.36, .24, 4)):
                x, y = c * m_ + t[0] * u, q * m_ + t[1] * u; kd = (i + 2 * k + 3 * j) % 7
                if (i + j + k) % 5 == 4: bolt_of_cloth(b, (x, y, z + .034), (t[0], t[1], 0), .13, .033, (YELLOW, LINEN, CANVAS)[(j + k) % 3], s("bc", j, k, i))
                elif (i + j + k) % 5 == 2 and j < 2: vessel(b, (x, y, z), s("vs", j, k, i) % 97, .052, .19, (G_SEA, G_AMBER)[(j + k) % 2])
                else: h = r.uniform(.12, .20) * (1 if j < 2 else .85); pot(b, (x, y, z), h * (.45 if kinds[kd] == "bowl" else 1), .058, mats[(i + j + k) % 4], s("pt", j, k, i) % 997, kinds[kd], 14)
    ctx.hulls += [core.box_hull(*q, 0, .95) for q in ((-.46, .46, -.46, -.27), (-.46, .46, .27, .46))]; return dict(view=dict(az=-60, ground_z=-.73), close=dict(at=(0, -.4, .45), az=-62, pitch=12, dist=1.5))
acase_goods = goods(_acgoods, "middle of the pier, z = 0 on the lowest shelf (0.73 m above the floor)", "Goods for the three shelf levels of the pier case: jars, small bottles, rolled cloth.")

# ---------------------------------------------------------------- 1580 lamp whose glass is covered by a copper bell
def abell_lamp(seed):
    """Origin: ceiling fixing, underside of the beams."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); lathe(b, [(0, -.022), (.060, -.022), (.066, -.012), (.066, .0), (0, 0)], (0, 0, 0), n=20, mat=TIMBER, seed=5); [rod(b, (q * .040, 0, -.02), (q * .040, 0, -.10), .006, IRON, 5, 8) for q in (-1, 1)]; T(b, -.055, .055, -.112, -.098, -.010, .010, IRON, 6, r=.003); lathe(b, [(0, -.008), (.028, -.008), (.028, -.005), (.020, -.001), (.020, .001), (.028, .005), (.028, .008), (0, .008)], (0, 0, -.072), (0, 1, 0), 16, BRASS, 6); rod(b, (-.044, 0, -.072), (.044, 0, -.072), .004, IRON, 5, 7)
    for q in (0, 1, 2): t = q * 2 * math.pi / 3 + .5; c = V3(math.cos(t), math.sin(t), 0); rod(b, c * .040 + (0, 0, -.106), c * .127 + (0, 0, -.135), .0045, IRON, 5, 7); rod(b, c * .127 + (0, 0, -.133), c * .127 + (0, 0, -.640), .0045, BRASS, 6 + q, 8); dbolt(b, c * .127 + (0, 0, -.640), (0, 0, -1), .006, 5, BRASS)
    z = -.625; lathe(b, [(0, z - .020), (.050, z - .018), (.090, z - .006), (.134, z), (.134, z + .008), (.088, z + .012), (.088, z + .022), (0, z + .022)], (0, 0, 0), n=26, mat=BRASS, seed=7, grime=.4); lathe(b, [(0, z + .022), (.080, z + .022), (.080, z + .230), (.074, z + .238), (0, z + .238)], (0, 0, 0), n=26, mat=GLOW, seed=5, grime=.1); [ring(b, (0, 0, z + h), .0815, .0032, (0, 0, 1), BRASS, 5, 26, 6) for h in (.026, .130, .234)]
    lathe(b, [(0, z - .045), (.008, z - .042), (.012, z - .030), (.008, z - .018), (0, z - .018)], (0, 0, 0), n=10, mat=BRASS, seed=5); tube(b, [(.0285, 0, -.076), (.075, .035, -.112), (.150, .070, -.150), (.158, .073, -.40), (.158, .073, -.80)], .0028, ROPE, 6, 5); lathe(b, [(0, 0), (.010, .003), (.013, .018), (.007, .036), (0, .038)], (.158, .073, -.836), n=10, mat=TIMBER, seed=6)
    lathe(b, [(0, 0), (.007, 0), (.007, .012), (0, .012)], (.150, .070, -.158), n=8, mat=IRON, seed=5)
    ctx.hbox(-.135, .135, -.135, .135, -.67, 0); return done(ctx, module=None, pivot="ceiling fixing, underside of the beams (2.72 m)", connections=[("bell", (0, 0, 0), (0, 0, -1)), ("light", (0, 0, z + .13), (0, 0, -1))], view=dict(az=-60, ground_z=-2.72, pad=1.3), close=dict(at=(0, 0, -.42), az=-60, pitch=0, dist=1.1), notes="Night-shift lamp for the arcade ceiling, seen from both ends of the walk: an amber glass between three guide rods. The copper bell (separate) hangs above it while the night shift is open and is lowered over the glass when the shop is closed. Put a point light at the connection 'light'. Lowest point of the lamp 2.04 m, pull cord 1.88 m above the floor.")
def abell_shade(seed):
    ctx = Ctx(seed); b = ctx.b; lathe(b, [(.108, -.392), (.112, -.388), (.106, -.180), (.093, -.156), (.050, -.142), (.012, -.137), (.012, -.128), (0, -.128)], (0, 0, 0), n=28, mat=COPPER, seed=5, grime=.45); lathe(b, [(0, -.146), (.049, -.147), (.090, -.161), (.102, -.182), (.108, -.392)], (0, 0, 0), n=28, mat=COPPER, seed=6, grime=.6); ring(b, (0, 0, -.120), .010, .0025, (0, 1, 0), BRASS, 5, 12, 6); tube(b, [(0, 0, -.112), (-.004, 0, -.100), (-.018, 0, -.090)], .0028, ROPE, 6, 5)
    for q in (0, 1, 2): t = q * 2 * math.pi / 3 + .5; c = V3(math.cos(t), math.sin(t), 0); [ring(b, c * .127 + (0, 0, z), .0085, .0025, (0, 0, 1), BRASS, 5, 12, 6) for z in (-.200, -.365)]; [rod(b, c * .1055 + (0, 0, z), c * .1185 + (0, 0, z), .0030, BRASS, 6, 6) for z in (-.200, -.365)]
    ctx.hulls.append([(.112 * math.cos(t), .112 * math.sin(t), z) for t in lin(0, 2 * math.pi, 9)[:-1] for z in (-.39, -.14)]); return done(ctx, module=None, pivot="same origin as the lamp", connections=[("cord", (0, 0, -.11), (0, 0, 1))], view=dict(az=-60, ground_z=-2.72, pad=1.4), close=dict(at=(0, 0, -.27), az=-60, pitch=-4, dist=.8), notes="Copper bell. At 0 the glass is open; move it down by 0.225 m along Z to cover the glass.")
