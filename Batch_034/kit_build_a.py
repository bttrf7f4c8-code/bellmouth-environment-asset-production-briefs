"""Settlement construction kit, part A: floors, foundation, ramp, walls, gable, corner and roof pieces (ORRA-0221 to 0232).

Grid 2.00 m, storey 3.00 m, half storey 1.50 m. The outer wall face lies on the grid line (y = 0), the wall body behind it, as in Batch_005. Roof pitch 3 : 4, so 2 m of depth rise by
exactly 1.50 m. Floors and wall heads meet at z = 0 and z = 3.00."""
from kit_shop import *
G2, WH, TW = 2.0, 2.995, .16                               # grid, height of a wall body, thickness of a timber wall
CS, SN = .8, .6                                            # roof pitch 3 : 4
RF = (np.zeros(3), np.stack([(1., 0, 0), (0, CS, SN), (0, -SN, CS)], 1))              # roof plane: u along the eave, v up the slope, w outwards; origin on the outer edge of the wall head
RB = (np.zeros(3), np.stack([(-1., 0, 0), (0, -CS, SN), (0, SN, CS)], 1))             # the opposite slope
EX = 2.5 / 12                                              # exposure of the shakes
def mv(f, u=0., v=0., w=0.): O, R = f; return (O + R @ np.array([u, v, w], float), R)
def peg(b, p, n, seed, r=.012): lathe(b, [(r, -.004), (r, .006), (r * .7, .012), (0, .013)], p, n, 7, TIMBER, seed, grime=.7)
def brace(b, f, p0, p1, bulge, w, seed, wd=.075, h=.080, n=8):
    """Naturally curved brace in a wall plane from p0 to p1 (u, v); bulge moves its middle sideways, away from the corner when positive."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = p1 - p0; q = np.array([-d[1], d[0]]) / np.linalg.norm(d); m = (p0 + p1) / 2 + q * bulge * 2; P = curve(np.r_[p0, 0], np.r_[m, 0], np.r_[p1, 0], n); sweep(b, [P3(f, x, z, w) for x, z, _ in P], wd, h, f[1][:, 2], TIMBER, seed, .55, bevel=.12)
def frame2(b, L, H, seed, ops=(), f=FR, mids=None, girt=None, knees=True, z0=-.004, head=.15, ends=(True, True)):
    """Timber frame of a wall panel behind its boarding: sill, wall plate, studs, girt and knee braces, pegged."""
    s = lambda *k: key_seed(seed, "fr", *k); o = ops[0] if ops else None; w0, w1 = -TW + .004, -.0375
    for a, c in ([(.0006, L - .0006)] if not o or o["z0"] > .2 else [(.0006, o["x0"]), (o["x1"], L - .0006)]): T(b, a, c, z0, .120, w0, w1 - .001, TIMBER, s("sill", a), "u", f, r=.007, wear=.004, grime=.75, moss=.05)
    T(b, .0006, L - .0006, H - head, H, w0 - .003, w1 - .001, TIMBER, s("plate"), "u", f, r=.007, wear=.004); st = ([(.0008, .070)] if ends[0] else []) + ([(L - .070, L - .0008)] if ends[1] else [])
    if o: st += [(o["x0"] - .085, o["x0"]), (o["x1"], o["x1"] + .085)]
    else: st += [(x - .05, x + .05) for x in (mids if mids is not None else [L / 2])]
    for a, c in st: T(b, a, c, .118, H - head + .002, w0 + .004, w1 - .002, TIMBER, s("st", a), "v", f, r=.006, wear=.003); [peg(b, P3(f, (a + c) / 2, z, w0 + (.004 if z > .5 else .001) - (.007 if z > .5 else 0)), -f[1][:, 2], s("pg", a, z)) for z in (.075, H - head / 2)]
    if girt and not o:
        xs = sorted(st)
        for (a0, a1), (c0, c1) in zip(xs[:-1], xs[1:]): T(b, a1 - .003, c0 + .003, girt - .055, girt + .055, w0 + .012, w1 - .004, TIMBER, s("gt", a0), "u", f, r=.006)
    if knees: k = .52; [brace(b, f, (e + sg * .055, H - head - k), (e + sg * (.055 + k), H - head + .010), -.035 * sg, (w0 + w1) / 2 - .002, s("kn", e)) for e, sg in ((0., 1), (L, -1))]
def batten_skin(b, L, z0, z1, seed, ops=(), f=FR, mat=TIMBER, lo=.17, hi=.235, fix=()):
    """Upright boards with battens over the joints; the battens end on the grid line w = 0. Half a batten at both ends, so the rhythm runs on from panel to panel."""
    r = np.random.default_rng(seed); xs = np.r_[0, np.cumsum(split_len(L, lo, hi, r))]; o = ops[0] if ops else None; s = lambda *k: key_seed(seed, "sk", *k)
    if o:                                                  # joints of the boarding on both jambs
        xs = np.unique(np.round(np.r_[0, np.cumsum(split_len(o["x0"], lo, hi, r)), o["x0"] + np.cumsum(split_len(o["x1"] - o["x0"], lo, hi, r)), o["x1"] + np.cumsum(split_len(L - o["x1"], lo, hi, r))], 5)); xs = xs[np.r_[True, np.diff(xs) > .02]]; xs[-1] = L
    def spans(a, c): return [(z0, z1)] if not o or c <= o["x0"] + .001 or a >= o["x1"] - .001 else [(p, q) for p, q in ((z0, o["z0"]), (o["z1"], z1)) if q - p > .05]
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])):
        for p, q in spans(a, c): T(b, a + (.0008 if k == 0 else .0015), c - (.0008 if k == len(xs) - 2 else .0015), p, q, -.036, -.014 + r.uniform(-.0012, .0008), mat, s(k, p), "v", f, r=.004, wear=.002, fix=[z for z in fix if p < z < q], grime=.5, checks=int(r.random() < .45))
    for k, x in enumerate(xs):
        a, c = (.0008, .023) if k == 0 else (L - .023, L - .0008) if k == len(xs) - 1 else (x - .022, x + .022)
        if o and abs(x - o["x0"]) < .01: a, c = x - .040, x
        elif o and abs(x - o["x1"]) < .01: a, c = x, x + .040
        for p, q in spans(a + .012 if k else a, c - .012 if k < len(xs) - 1 else c): T(b, a, c, p + .002, q - .002, -.0155, .0, mat, s("b", k, p), "v", f, r=.004, wear=.002, checks=0, grime=.55); [nail(b, P3(f, (a + c) / 2, z, -.0005), f[1][:, 2], .0055, s("n", k, z)) for z in fix if p + .03 < z < q - .03]
    return xs
WC = [("side_start", (0, 0, 0), (-1, 0, 0)), ("side_end", (G2, 0, 0), (1, 0, 0)), ("foot", (0, 0, 0), (0, 0, -1)), ("head", (0, 0, 3.), (0, 0, 1))]
WPIV = "outer wall face on the grid line, left end, floor level"

# ---------------------------------------------------------------- 0221 floor panel
def floor_panel(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); floor_boards(b, .003, 1.997, .003, 1.997, 0., s("bd"), t=.034, nails=(.07, .70, 1.30, 1.93), moss=.05); bx(b, FL, .0006, 1.9994, .0006, 1.9994, -.046, -.036, TIMBER, 3, r=0, grime=1.)                 # layer under the boards: closes the joints between panels
    for x in (.070, .70, 1.30, 1.930): T(b, x - .045, x + .045, .102, 1.898, -.170, -.044, TIMBER, s("jo", x), "v", FL, r=.006)
    for y0, y1 in ((.042, .106), (1.894, 1.958)): T(b, .026, 1.974, y0, y1, -.190, -.0345, TIMBER, s("rim", y0), "u", FL, r=.007, wear=.004); [peg(b, (x, .0425 if y0 < 1 else 1.9575, -.112), (0, -1 if y0 < 1 else 1, 0), s("pg", x)) for x in (.055, .085, .70, 1.30, 1.915, 1.945)]
    [nail(b, (x + dx, y, -.0012), (0, 0, 1), .0055, s("nl", x, y)) for x in (.07, .70, 1.30, 1.93) for dx in (-.018,) for y in np.arange(.08, 1.95, .155)]
    ctx.hbox(0, G2, 0, G2, -.19, 0); return done(ctx, module=(G2, G2, 3.), pivot="corner of the panel, walking surface", connections=[("edge_x0", (0, 1, 0), (-1, 0, 0)), ("edge_x1", (2, 1, 0), (1, 0, 0)), ("edge_y0", (1, 0, 0), (0, -1, 0)), ("edge_y1", (1, 2, 0), (0, 1, 0)), ("footing", (0, 0, -.19), (0, 0, -1))], view=dict(az=-58, ground_z=-.5), close=dict(at=(.35, .1, -.03), az=-60, pitch=22, dist=1.5), notes="Floor panel 2 x 2 m, 0.19 m thick, for the ground floor on footings and for every upper storey. Its edge beams disappear in the wall plates of the storey below. Turn neighbours by 90 degrees to break up the boards: then the pivot moves to the next corner.")
def footing(seed):
    ctx = Ctx(seed); b = ctx.b; hew(b, (.44, .42, .62), (0, 0, -.79), I3, LIME, seed, r=.03, amp=.010, chips=.02, moss=.25, wet=.15); hew(b, (.32, .33, .10), (.004, 0, -.436), I3, LIME, seed + 1, r=.018, amp=.005, chips=.012, moss=.15); tim(b, (.205, .19, .19), (0, 0, -.2895), np.stack([(0, 0, 1.), (0, 1., 0), (-1., 0, 0)], 1), TIMBER, seed + 2, r=.012, wear=.006, checks=2, moss=.1)
    ctx.hbox(-.22, .22, -.21, .21, -1.1, -.386); ctx.hbox(-.1, .1, -.1, .1, -.386, -.19); return done(ctx, module=None, pivot="grid point at floor level; its top is 0.19 m lower", connections=[("floor", (0, 0, -.19), (0, 0, 1))], view=dict(ground_z=-.55), close=dict(at=(0, 0, -.35), az=-50, pitch=16, dist=1.1), notes="Footing for a raised timber floor: oak block on two stones, one under every grid point. Reaches 1.10 m below the floor, for ground 0.45 to 0.95 m lower.")

# ---------------------------------------------------------------- 0222 foundation tile
FG = 4.0
def foundation(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); e = .004; bx(b, FL, .05, FG - .05, .05, FG - .05, -1.0, -.035, GRIT, 3, r=0, grime=1.); KW = .36
    for k, (O, U) in enumerate((((0, 0, 0), (1, 0, 0)), ((FG, 0, 0), (0, 1, 0)), ((FG, FG, 0), (-1, 0, 0)), ((0, FG, 0), (0, -1, 0)))):      # four faces of coursed stone, broad kerb stones on top
        U = np.array(U, float); f = (np.array(O, float), np.stack([U, (0, 0, 1.), np.cross(U, (0, 0, 1.))], 1)); z = -.150; zs = [-.150, -.365, -.560, -.785, -1.0]
        for j, (z1, z0) in enumerate(zip(zs[:-1], zs[1:])):
            ln = split_len(FG - 2 * e - .264, .34, .66, r); x = e + .264 * (j % 2)      # corner stones belong to the two faces in turn
            for i, l_ in enumerate(ln): bx(b, f, x + .003, x + l_ - .003, z0 + .003, z1 - .003, -.26, -e + r.uniform(-.006, 0), LIME, s("f", k, j, i), hewn=True, r=.020, amp=.007, chips=.016, moss=.10 + .12 * (j > 1), wet=.08 + .10 * j, grime=.5); x += l_
        ln = split_len(FG - KW - e, .62, .98, r); x = e
        for i, l_ in enumerate(ln): bx(b, f, x + .003, x + l_ - .003, -.147, -.0008 - r.uniform(0, .0015), -KW, -e, LIME, s("k", k, i), hewn=True, r=.018, amp=.004, chips=.014, moss=.08, grime=.45); x += l_
    y = KW + .004                                          # paving inside the kerb, in rows of different width
    for j, h in enumerate(split_len(FG - 2 * KW - .008, .46, .62, r)):
        x = KW + .004
        for i, l_ in enumerate(split_len(FG - 2 * KW - .008, .44, .92, r)): bx(b, FL, x + .004, x + l_ - .004, y + .004, y + h - .004, -.060, -.001 - r.uniform(0, .003), LIME, s("p", j, i), hewn=True, r=.012, amp=.003, chips=.012, moss=.06, grime=.4); x += l_
        y += h
    ctx.hbox(0, FG, 0, FG, -1.0, 0); return done(ctx, module=(FG, FG, 3.), pivot="corner of the tile, walking surface", connections=[("edge_x0", (0, 2, 0), (-1, 0, 0)), ("edge_x1", (4, 2, 0), (1, 0, 0)), ("edge_y0", (2, 0, 0), (0, -1, 0)), ("edge_y1", (2, 4, 0), (0, 1, 0))], view=dict(az=-58, ground_z=-.5), close=dict(at=(.3, .15, -.1), az=-55, pitch=18, dist=1.9), notes="Stone plinth 4 x 4 m, 1.00 m deep, paved on top: finished floor and base for walls of this kit and of Batch_005 in one. All four sides are faced, so any side can lie open. Sink it until 0.15 to 0.6 m shows.")

# ---------------------------------------------------------------- 0223 ramp
RL, RH = 2.0, .50
def ramp(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); th = math.atan2(RH, RL); LN = math.hypot(RL, RH); c_, s_ = math.cos(th), math.sin(th); f = (np.array([0, -RL, -RH]), np.stack([(1., 0, 0), (0, c_, s_), (0, -s_, c_)], 1))
    xs = np.r_[0, np.cumsum(split_len(LN - .010, .13, .19, r))]; NL = []
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): T(b, .012, 1.988, a + .003, c - .003, -.040, .0 + r.uniform(-.0015, .001), TIMBER, s("pl", k), "u", f, r=.006, wear=.005, checks=int(r.random() < .35), fix=(.10, 1., 1.90), moss=.10, wet=.05); [NL.append(P3(f, x, (a + c) / 2, 0)) for x in (.10, 1.0, 1.90)]
    for k, q in enumerate(settle(b, NL, f[1][:, 2])): nail(b, q, f[1][:, 2], .0065, s("n", k))
    for v in np.arange(.22, LN - .1, .30): T(b, .16, 1.84, v - .020, v + .020, -.002, .020, TIMBER, s("cl", round(v, 3)), "u", f, r=.007, wear=.006, checks=0, shade=.7)                                                    # grip battens
    for x in (.055, 1.0, 1.945):                           # stringers cut to a wedge, resting on the ground along their length
        fs = (np.array([x + .045, 0, 0]), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)); g = lambda y: -RH + (y + RL) * RH / RL - .040 / c_ + .002; prism(b, ccw([(-RL + .17, -RH - .045), (-.012, -RH - .045), (-.012, -RH + .085), (-RL + .20, g(-RL + .20))]), fs, .09, TIMBER, s("sw", x), grime=.7, moss=.12, wet=.12); ts(b, (x, -RL + .30, g(-RL + .30) - .058), (x, -.012, g(-.012) - .058), .088, .112, TIMBER, s("st", x), r=.007, checks=1)
        [T(b, x - .040, x + .040, -RH + .08, g(y) - .02, -y - .045, -y + .045, TIMBER, s("po", x, y), "v", r=.006) for y in (-.070, -.80)]
    for x0, x1 in ((.012, .082), (1.918, 1.988)): T(b, x0, x1, .10, LN - .004, .0005, .085, TIMBER, s("kb", x0), "v", f, r=.012, wear=.007, checks=1, fix=(.4, 1.0, 1.7)); [bolt(b, P3(f, (x0 + x1) / 2, v, .084), f[1][:, 2], .011, s("bo", x0, v)) for v in (.4, 1.0, 1.7)]          # wheel kerbs
    for x in (.055, 1.945): ts(b, (x + (.052 if x < 1 else -.052), -.86, -RH + .02), (x + (.052 if x < 1 else -.052), -.05, -.20), .024, .085, TIMBER, s("br", x), checks=0, r=.004)
    ctx.hulls.append([(x, y, z) for x in (0, G2) for y, z in ((-RL, -RH), (-RL, -RH - .05), (0, -RH - .05), (0, 0))]); [ctx.hull(f, a, c, .1, LN, 0, .085) for a, c in ((.012, .082), (1.918, 1.988))]
    return done(ctx, module=(G2, RL, RH), pivot="left end of the upper edge, level with the floor it leads to", connections=[("floor", (1, 0, 0), (0, 1, 0)), ("ground", (1, -RL, -RH), (0, -1, 0))], view=dict(az=-52, ground_z=-RH), close=dict(at=(.35, -.7, -.12), az=-52, pitch=16, dist=1.9), notes="Ramp from the ground up to a floor 0.50 m higher: 2.00 m long, 2.00 m wide, slope 1 : 4 (14 degrees). Grip battens and wheel kerbs, 1.83 m clear between the kerbs. Two ramps side by side serve a gate of 4 m.")

# ---------------------------------------------------------------- 0224 half wall, 0225 full wall and corner post
def lap_boards(b, f, u0, u1, z0, z1, seed, n, t=.019, w=-.002, mat=TIMBER, nails=None):
    """Weatherboards, each leaning out over the one below."""
    e = (z1 - z0) / n; nx = nails if nails is not None else (u0 + .035, *([(u0 + u1) / 2] if u1 - u0 > .7 else []), u1 - .035); r = np.random.default_rng(seed); a = math.atan2(t, e); O, R = f; q = np.stack([(1., 0, 0), (0, math.cos(a), -math.sin(a)), (0, math.sin(a), math.cos(a))], 1)
    for k in range(n): fk = (O + R @ np.array([0, z0 + k * e, w]), R @ q); T(b, u0, u1, .0005, (e + .022) / math.cos(a) if k < n - 1 else e / math.cos(a), -t, r.uniform(-.0012, .0005), mat, key_seed(seed, k), "u", fk, r=.004, wear=.003, checks=int(r.random() < .5), fix=tuple(q for q in nx), grime=.5, moss=.08 * (k < 2)); [nail(b, P3(fk, x, .032, -.0008), fk[1][:, 2], .006, key_seed(seed, "n", k, x)) for x in nx]
def half_wall(seed):
    ctx = Ctx(seed); b = ctx.b; H = 1.495; s = lambda *k: key_seed(seed, *k); frame2(b, G2, H - .055, s("f"), head=.10, knees=False); lap_boards(b, FR, .0008, G2 - .0008, -.004, 1.437, s("lb"), 10); brace(b, FR, (.07, .118), (.95, 1.30), .02, -.095, s("br"), .07, .085); brace(b, FR, (1.93, .118), (1.05, 1.30), -.02, -.095, s("br2"), .07, .085)
    T(b, .0008, G2 - .0008, 1.4385, H, -.182, .026, TIMBER, s("cap"), "u", r=.013, wear=.007, checks=2, fix=(.25, 1.75)); [peg(b, (x, .078, H - .001), (0, 0, 1), s("cp", x), .014) for x in (.25, 1., 1.75)]
    ctx.hbox(0, G2, 0, TW, 0, 1.5); return done(ctx, module=(G2, 0, 1.5), tiles=("x",), pivot=WPIV, connections=WC[:3] + [("head", (0, 0, 1.5), (0, 0, 1))], view=dict(az=-60), close=dict(at=(.35, 0, 1.2), az=-60, pitch=14, dist=1.5), notes="Half storey, 1.50 m high, weatherboarded, with a broad rail on top: pen, veranda parapet or the lower half of an open workshop front. Two of them make a full storey; one under a gable panel raises a roof by one step of the kit.")
def full_wall(seed):
    ctx = Ctx(seed); b = ctx.b; frame2(b, G2, WH, key_seed(seed, "f"), girt=1.42); batten_skin(b, G2, -.004, WH, key_seed(seed, "s"), fix=(.07, 1.42, 2.92))
    ctx.hbox(0, G2, 0, TW, 0, 3.); return done(ctx, module=(G2, 0, 3.), tiles=("x",), pivot=WPIV, connections=WC, view=dict(az=-60), close=dict(at=(1.0, 0, 1.5), az=-58, pitch=6, dist=1.8), notes="Full storey, 3.00 m: upright boards with battens outside, open frame with girt and grown knee braces inside. Boards and battens run on from panel to panel. Put a CornerPost on corners, T joints and free ends.")
def _post(b, x0, x1, y0, y1, z0, z1, seed): T(b, x0, x1, z0, z1, -y1, -y0, TIMBER, seed, "v", r=.012, wear=.007, checks=3, step=.35, grime=.5)
def corner_post(seed, H=WH):
    ctx = Ctx(seed); b = ctx.b; _post(b, -.024, TW + .026, -.024, TW + .026, -.004, H, seed); [peg(b, p, n, seed + i, .015) for i, (p, n) in enumerate([((.05 + .035 * k, -.0225, z), (0, -1, 0)) for k, z in enumerate((.10, .10, H - .09, H - .09)) if k in (0, 2)] + [((-.0225, .02 + .035 * k, z), (-1, 0, 0)) for k, z in enumerate((.14, .14, H - .13, H - .13)) if k in (1, 3)])]
    ctx.hbox(-.024, TW + .026, -.024, TW + .026, 0, 3. if H > 2 else 1.5); return done(ctx, module=None, pivot="grid point, floor level", connections=[("foot", (0, 0, 0), (0, 0, -1)), ("head", (0, 0, 3. if H > 2 else 1.5), (0, 0, 1))], view=dict(az=-55), close=dict(at=(.06, 0, H * .5), az=-50, pitch=8, dist=1.0), notes="Post 0.21 m square for the outer corner of two walls, for T joints and for the free end of a wall. It takes in the ends of both walls. Outer corners: as built for walls along +x and +y; turn it in steps of 90 degrees for the others." + ("" if H > 2 else " Half storey, 1.50 m."))
def corner_post_half(seed): return corner_post(seed, 1.496)

# ---------------------------------------------------------------- 0226 stone wall
ST = .30
def rough_course(b, f, x0, x1, z0, z1, w0, w1, seed, lo=.20, hi=.46, amp=.010, moss=0., wet=0., first=None):
    """One course of field stones of uneven length, height and face."""
    r = np.random.default_rng(seed); ln = split_len(x1 - x0, lo, hi, r); x = x0
    if first: ln = np.r_[first, split_len(x1 - x0 - first, lo, hi, r)]
    for i, l_ in enumerate(ln):
        bx(b, f, x + .003, x + l_ - .003, z0 + .002, z1 - .002 - r.uniform(0, .008), w0, w1 + r.uniform(-.012, .0), LIME, key_seed(seed, i), hewn=True, r=.026, amp=amp, chips=.016, moss=moss * r.uniform(.7, 1.3), wet=wet, grime=.45); x += l_
def two_faced(b, L, H, t, zs, seed, core=.05, thr=(), ends=(False, False), moss=.12):
    """Double-faced masonry of single stones round a dark core; courses in thr are bond stones right through the wall."""
    f2 = (np.array([L, t, 0.]), np.stack([(-1., 0, 0), (0, 0, 1.), (0, 1., 0)], 1)); r = np.random.default_rng(seed); a = .02 if not ends[0] else core; c = L - (.02 if not ends[1] else core); bx(b, FR, a, c, zs[0] + .01, zs[-1] - .03, -t + core, -core, GRIT, 3, r=0, grime=1.)
    for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
        m = moss * max(0., 1 - z0 / 1.2) + .03; wt = max(0., .18 - z0 * .15)
        if j in thr: rough_course(b, FR, .001, L - .001, z0, z1, -t + .001, -.001, key_seed(seed, j), .34, .62, .006, m, wt); continue
        q = .16 + .22 * (j % 2) if j else None
        rough_course(b, FR, .001, L - .001, z0, z1, -t * .5 + .004, -.001, key_seed(seed, j, "a"), first=q, moss=m, wet=wt); rough_course(b, f2, .001, L - .001, z0, z1, -t * .5 + .004, -.001, key_seed(seed, j, "b"), first=q, moss=m, wet=wt)
def stone_wall(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); h = split_len(2.845, .15, .29, r); h = np.sort(h)[::-1] * .6 + h * .4; h *= 2.845 / h.sum(); zs = np.r_[0, np.cumsum(h)]; k = [int(np.argmin(np.abs(zs - z))) for z in (.95, 1.95)]; two_faced(b, G2, WH, ST, zs, key_seed(seed, "m"), thr=k)
    for y0, y1 in ((.012, .130), (.170, .288)): T(b, .0008, G2 - .0008, 2.846, WH, -y1, -y0, TIMBER, key_seed(seed, "wp", y0), "u", r=.010, wear=.005, checks=2)                                                          # wall plates on a mortar bed
    bx(b, FR, .02, 1.98, 2.82, 2.960, -.20, -.10, GRIT, 5, r=0, grime=1.); [T(b, x - .045, x + .045, 2.885, WH - .012, -.284, -.016, TIMBER, key_seed(seed, "tie", x), "w", r=.006, checks=0) for x in (.5, 1.5)]
    ctx.hbox(0, G2, 0, ST, 0, 3.); return done(ctx, module=(G2, 0, 3.), tiles=("x",), pivot=WPIV, connections=WC, view=dict(az=-60), close=dict(at=(.9, 0, 1.2), az=-58, pitch=8, dist=1.8), notes="Full storey of field stone, 0.30 m thick, both faces laid stone by stone, with two courses of bond stones that go right through and double timber plates on top. Takes the same floors, gables and roofs as the timber walls. Close corners and free ends with StoneWall_CornerPier.")
def corner_pier(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); zs = np.r_[0, np.cumsum(split_len(WH, .24, .36, r))]; a, c = -.024, ST + .026; bx(b, FL, a + .04, c - .04, a + .04, c - .04, .01, WH - .02, GRIT, 3, r=0, grime=1.)
    for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
        L_ = .215 if j % 3 else .35
        for i, (x0, x1, y0, y1) in enumerate(((a, c, a, a + .172), (a, c, a + .172, c)) if j % 2 else ((a, a + .172, a, c), (a + .172, c, a, c))): bx(b, FL, x0 + .0015, x1 - .0015, y0 + .0015, y1 - .0015, z0 + .002, z1 - .002, LIME, key_seed(seed, j, i), hewn=True, r=.016, amp=.005, chips=.014, moss=.12 * (z0 < .8), wet=.12 * (z0 < .3), grime=.45)
    ctx.hbox(a, c, a, c, 0, 3.); return done(ctx, module=None, pivot="grid point, floor level", connections=[("foot", (0, 0, 0), (0, 0, -1)), ("head", (0, 0, 3.), (0, 0, 1))], view=dict(az=-55), close=dict(at=(.12, 0, 1.4), az=-50, pitch=8, dist=1.4), notes="Pier of dressed quoins, 0.35 m square, for corners, T joints and free ends of the stone wall. Also takes in the end of a timber wall that meets the stone wall.")

# ---------------------------------------------------------------- 0227 window wall
WO = dict(type="window", x0=.50, x1=1.50, z0=.90, z1=2.20); SHW, SHH, SHZ = .515, 1.392, .858
def window_wall(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); frame2(b, G2, WH, s("f"), ops=[WO], knees=False); batten_skin(b, G2, -.004, WH, s("s"), ops=[WO], fix=(.07, 2.92)); o = WO
    T(b, .415, 1.585, 2.2, 2.340, -TW + .008, -.0370, TIMBER, s("hd"), r=.006); T(b, .415, 1.585, .775, .8985, -TW + .008, -.0372, TIMBER, s("sl"), r=.006); T(b, .0750, .418, 1.36, 1.47, -TW + .016, -.041, TIMBER, s("g0"), r=.006); T(b, 1.582, 1.925, 1.36, 1.47, -TW + .016, -.041, TIMBER, s("g1"), r=.006); T(b, .95, 1.05, .118, .777, -TW + .010, -.042, TIMBER, s("cr"), "v", r=.006); T(b, .95, 1.05, 2.338, WH - .148, -TW + .010, -.042, TIMBER, s("cr2"), "v", r=.006)
    for x0, x1 in ((.4995, .512), (1.488, 1.5005)): T(b, x0, x1, .8990, 2.1995, -TW + .006, -.012, TIMBER, s("jl", x0), "v", r=.003, checks=0)                                                                              # thin linings: cover the ends of the boards
    # runners for the sliding shutters, over the full panel so that both leaves clear the opening
    T(b, .003, 1.997, .796, .852, -.001, .072, TIMBER, s("rb"), r=.006, fix=(.2, 1., 1.8)); T(b, .003, 1.997, .8515, .876, .0605, .0715, TIMBER, s("rl"), r=.003, checks=0); T(b, .003, 1.997, 2.256, 2.318, -.001, .080, TIMBER, s("tb"), r=.006, fix=(.2, 1., 1.8)); T(b, .003, 1.997, 2.222, 2.2565, .0605, .0720, TIMBER, s("tl"), r=.003, checks=0); T(b, .003, 1.997, 2.3175, 2.331, -.001, .104, LEAD, s("dr"), r=.003, checks=0)
    [bolt(b, W(x, z, .0715 if z < 1 else .0795), (0, -1, 0), .011, s("bt", x, z)) for x in (.2, 1.0, 1.8) for z in (.826, 2.287)]
    ctx.hbox(0, .5, 0, TW, 0, 3.); ctx.hbox(1.5, G2, 0, TW, 0, 3.); ctx.hbox(.5, 1.5, 0, TW, 0, .9); ctx.hbox(.5, 1.5, 0, TW, 2.2, 3.); return done(ctx, module=(G2, 0, 3.), tiles=("x",), pivot=WPIV, connections=WC + [("window", (1., 0, .90), (0, 1, 0)), ("slide_left", (.742, -.044, SHZ), (-1, 0, 0)), ("slide_right", (1.258, -.044, SHZ), (1, 0, 0))], view=dict(az=-60), close=dict(at=(.6, 0, 1.0), az=-58, pitch=10, dist=1.5), notes="Full storey with a window opening of 1.00 x 1.30 m, sill 0.90 m, the standard size of Batch_005: it takes the frames ORRA-0053, 0056, 0079. Two WindowWall_SlideShutter run in wooden rails outside and close it without glass; they stand far enough out to pass in front of a corner post. With ORRA-0053 leave the shutters off or its casements shut.")
def slide_shutter(seed):
    ctx = Ctx(seed); b = ctx.b; w2 = SHW / 2; f = FR; s = lambda *k: key_seed(seed, *k); xs = np.r_[-w2, -w2 + np.cumsum(split_len(SHW, .11, .15, np.random.default_rng(seed)))]
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): T(b, a + .001, c - .001, 0, SHH, -.013, .011, P_BLUE, s("p", k), "v", f, r=.003, wear=.003)
    [T(b, x - .012, x + .012, .004, SHH - .004, -.0125, .0085, P_BLUE, s("tg", x), "v", f, r=.0015) for x in xs[1:-1]]
    for z in (.22, 1.11): T(b, -w2 + .012, w2 - .012, z - .045, z + .045, .0105, .031, P_BLUE, s("l", z), "u", f, r=.005, wear=.005); [nail(b, P3(f, (a + c) / 2, z, .0305), f[1][:, 2], .006, s("n", z, a)) for a, c in zip(xs[:-1], xs[1:])]
    ts(b, P3(f, -w2 + .06, .27, .021), P3(f, w2 - .06, 1.06, .021), .070, .020, P_BLUE, s("di"), up=f[1][:, 2], r=.004); boss(b, [(0, .046), (.016, .043), (.021, .034), (.017, .024), (.010, .016), (.010, -.002)], P3(f, 0, .70, .030), f[1][:, 2], 12, TIMBER, 5)
    ctx.hbox(-w2, w2, -.031, .013, 0, SHH); return done(ctx, module=None, pivot="middle of the lower edge", connections=[("slide", (0, 0, 0), (1, 0, 0))], view=dict(az=-60, ground_z=-.86), close=dict(at=(0, 0, .8), az=-60, pitch=8, dist=1.2), notes="Sliding shutter leaf, 0.515 x 1.39 m. Two for each window: place them on slide_left and slide_right (closed) and push them 0.48 m outwards to open.")

# ---------------------------------------------------------------- 0228 doorway wall
DO = dict(type="door", x0=.44, x1=1.56, z0=-.02, z1=2.24); DLX, DLW = .400, 1.196
def door_wall(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); frame2(b, G2, WH, s("f"), ops=[DO], knees=False); batten_skin(b, G2, -.004, WH, s("s"), ops=[DO], fix=(.07, 2.92))
    T(b, .355, 1.645, 2.24, 2.420, -TW - .012, -.0370, TIMBER, s("hd"), r=.010, wear=.006, checks=2); [T(b, *q, 1.36, 1.47, -TW + .016, -.041, TIMBER, s("g", q[0]), r=.006) for q in ((.075, .358), (1.642, 1.925))]; T(b, .95, 1.05, 2.418, WH - .148, -TW + .010, -.042, TIMBER, s("cr"), "v", r=.006)
    for x0, x1 in ((.4395, .452), (1.548, 1.5605)): T(b, x0, x1, .0, 2.2395, -TW + .006, -.012, TIMBER, s("jl", x0), "v", r=.003, checks=0)
    T(b, .4525, 1.5475, 2.2275, 2.2405, -TW + .007, -.013, TIMBER, s("jh"), r=.003, checks=0)
    sweep(b, [W(.30, 2.405, .036), W(.42, 2.430, .036), W(1., 2.448, .036), W(1.58, 2.430, .036), W(1.70, 2.405, .036)], .075, [.045, .060, .072, .060, .045], (0, 1, 0), TIMBER, s("ca"), .45, bevel=.15)      # cambered rail under the drip board
    boards(b, (W(0, 2.478, 0), np.stack([(1., 0, 0), (0, math.cos(.42), math.sin(.42)), (0, -math.sin(.42), math.cos(.42))], 1)), .29, 1.71, -.165, .004, .0, .022, "u", s("db"), .08, .10); [T(b, x - .025, x + .025, 2.36, 2.49, -.001, .070, TIMBER, s("bk", x), "w", r=.005, checks=0) for x in (.36, 1.64)]
    for x0, x1 in ((.345, .4375), (1.5625, 1.690)): T(b, x0, x1, .002, 2.2385, -.021, .0026, TIMBER, s("ar", x0), "v", r=.005, wear=.003, checks=1)      # flat boards beside the opening: they carry the pintles and the keeper
    for x in (.40, 1.0, 1.60): T(b, x - .020, x + .020, -.158, -.006, -.020, .0010, TIMBER, s("dc", x), "v", (W(0, 2.478, 0), np.stack([(1., 0, 0), (0, math.cos(.42), math.sin(.42)), (0, -math.sin(.42), math.cos(.42))], 1)), r=.004, checks=0)      # cleats under the drip boards
    for z in (.26, .90, 1.36, 2.05): T(b, DLX - .032, DLX - .012, z - .035, z + .035, -.002, .010, IRON, s("pp", z), "v", r=.002, checks=0); rod(b, W(DLX - .022, z - .004, .006), W(DLX - .022, z - .004, .047), .007, IRON, 5, 7); rod(b, W(DLX - .024, z - .004, .0465), W(DLX + .004, z - .004, .0465), .006, IRON, 6, 7); rod(b, W(DLX, z - .012, .0465), W(DLX, z + .050, .0465), .0065, IRON, 7, 8)                      # pintles for the two leaves
    T(b, 1.605, 1.665, .98, 1.10, -.001, .058, TIMBER, s("kp"), "v", r=.005, checks=0)                                                                                                                                      # keeper of the latch
    ctx.hbox(0, .44, 0, TW, 0, 3.); ctx.hbox(1.56, G2, 0, TW, 0, 3.); ctx.hbox(.44, 1.56, 0, TW, 2.24, 3.); return done(ctx, module=(G2, 0, 3.), tiles=("x",), pivot=WPIV, connections=WC + [("door", (1., 0, 0), (0, 1, 0)), ("hinge_lower", (DLX, -.0465, .02), (0, 0, 1)), ("hinge_upper", (DLX, -.0465, 1.13), (0, 0, 1))], view=dict(az=-60), close=dict(at=(.45, 0, 2.2), az=-58, pitch=4, dist=1.6), notes="Full storey with a doorway of 1.12 x 2.24 m, the standard size of Batch_005. It takes the frame and leaf of ORRA-0041, or the two half leaves of this row, which hang outside on four pintles. Do not use both.")
def _half_leaf(seed, H, top):
    ctx = Ctx(seed); b = ctx.b; f = (np.zeros(3), FR[1]); s = lambda *k: key_seed(seed, *k); a, c = .012, DLW; xs = np.r_[a, a + np.cumsum(split_len(c - a, .13, .19, np.random.default_rng(seed)))]
    for k, (p, q) in enumerate(zip(xs[:-1], xs[1:])): T(b, p + .001, q - .001, .0, H, -.040, -.016, P_SAGE, s("p", k), "v", f, r=.004, wear=.003)
    [T(b, x - .012, x + .012, .004, H - .004, -.039, -.019, P_SAGE, s("tg", x), "v", f, r=.0015) for x in xs[1:-1]]; hz = (.236, .876) if not top else (.226, .916)
    for z in hz: T(b, a + .02, c - .02, z - .055, z + .055, -.0165, .0035, P_SAGE, s("l", z), "u", f, r=.005, wear=.005); strap_hinge(b, f, .0, z, .62, .0035, 5, .011, .036, 1, 4)
    ts(b, P3(f, a + .10, hz[0] + .05, -.006), P3(f, c - .12, hz[1] - .05, -.006), .085, .0185, P_SAGE, s("di"), up=f[1][:, 2], r=.004)
    if top: ring_pull(b, f, c - .060, .40, -.016, 6, .032)
    else: T(b, c - .34, c + .050, H - .125, H - .085, .0030, .026, TIMBER, s("bt"), "u", f, r=.006, checks=0); [T(b, x, x + .035, H - .150, H - .060, -.0170, .036, IRON, s("bs", x), "v", f, r=.003, checks=0) for x in (c - .28, c - .10)]                       # wooden bolt
    ctx.hbox(a, c, -.004, .040, 0, H); footed(b, .4, .4) if not top else None
    return done(ctx, module=None, pivot="hinge line on the left, lower edge; the leaf runs along +X when closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=0. if not top else -1.1), close=dict(at=(.85, 0, H * .75), az=-60, pitch=8, dist=1.3), notes=("Upper" if top else "Lower") + " half of a stable door, hangs outside in front of the opening. Opens outwards by 0 to 170 degrees, " + ("alone for light and air." if top else "with or without the upper half."))
def half_low(seed): return _half_leaf(seed, 1.100, False)
def half_top(seed): return _half_leaf(seed, 1.146, True)

# ---------------------------------------------------------------- 0229 gable panel
def gable(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); top = lambda x: .75 * x - .004; xs = np.r_[0, np.cumsum(split_len(G2, .15, .20, r))]; f = mv(FR, w=.021)
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])):      # boards with cut points hang 7 cm over the wall below
        a, c = a + .0010, c - .0010; m = (a + c) / 2; prism(b, [(a, -.045), (m, -.085), (c, -.045), (c, max(top(c), -.03)), (a, max(top(a), -.035))], mv(f, w=r.uniform(-.0015, .001)), .021, TIMBER, s("p", k), math.pi / 2, grime=.45 * r.uniform(.6, 1.3)); [nail(b, P3(f, m, z, -.0005), f[1][:, 2], .006, s("n", k, z)) for z in ((.055, top(m) - .075) if m > .45 else (.055,)) if z < top(m) - .02]
    prism(b, [(.10, .004), (1.9992, .004), (1.9992, top(1.9992) - .012), (.10, top(.10) - .012)], mv(FR, w=-.0008), .010, TIMBER, 4, math.pi / 2, grime=.8)                                                      # inner boarding behind the joints
    prism(b, [(.02, -.004), (1.9992, -.004), (1.9992, .118), (.165, .118)], mv(FR, w=-.0105), TW - .016, TIMBER, s("sill"), grime=.7); a = math.atan2(3, 4); fs = (np.zeros(3), FR[1] @ np.stack([(CS, SN, 0), (-SN, CS, 0), (0, 0, 1.)], 1)); T(b, .200, 2.495, -.128, -.006, -TW + .008, -.0110, TIMBER, s("raf"), "u", fs, r=.007, checks=2)
    for x0, x1 in ((.96, 1.06), (1.928, 1.9992)): T(b, x0, x1, .116, top(x0) - .10, -TW + .014, -.0115, TIMBER, s("st", x0), "v", r=.006); [peg(b, W((x0 + x1) / 2, z, -TW + (.0045 if z < .1 else .0085)), (0, 1, 0), s("pg", x0, z)) for z in (.06, top((x0 + x1) / 2) - .07)]
    brace(b, FR, (1.05, .118), (1.60, 1.02), .03, -.085, s("br"), .07, .08)
    ctx.hulls.append([(x, y, z) for y in (-.02, TW) for x, z in ((.02, 0), (G2, 0), (G2, 1.5))]); return done(ctx, module=(G2, 0, 1.5), pivot="outer wall face, lower left corner, on the wall head", connections=[("eave", (0, 0, 0), (-1, 0, 0)), ("ridge", (2, 0, 1.5), (1, 0, 0)), ("foot", (1, 0, 0), (0, 0, -1))], view=dict(az=-60, ground_z=-1.5), close=dict(at=(1.55, 0, .6), az=-60, pitch=6, dist=1.6), notes="Left half of a gable, 2.00 m long and 1.50 m high, slope 3 : 4 like the roof of this kit. The right half is the same piece mirrored (scale X = -1). Two halves close a house 4 m deep; for 8 m put HalfWall panels under the inner halves. The boards end in points that hang 8 cm over the wall below.")

# ---------------------------------------------------------------- 0230 angled corner
DG = 2 * math.sqrt(2); _a = math.sqrt(.5); FD = (np.array([0, G2, 0.]), np.stack([(_a, -_a, 0), (0, 0, 1.), (-_a, -_a, 0)], 1))      # diagonal wall plane from (0, 2) to (2, 0)
def angled(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); frame2(b, DG, WH, s("f"), f=FD, mids=(DG / 2 - .62, DG / 2 + .62), girt=1.42, knees=False); batten_skin(b, DG, -.004, WH, s("s"), f=FD, fix=(.07, 1.42, 2.92))
    [brace(b, FD, p, q, bu, -.099, s("br", i), .075, .08) for i, (p, q, bu) in enumerate((((DG / 2 - .56, 1.47), (DG / 2 + .56, 2.848), .05), ((.10, 1.47), (DG / 2 - .67, 2.848), .04), ((DG - .10, 1.47), (DG / 2 + .67, 2.848), -.04)))]
    for c, th in (((2.0325, .0785), math.radians(67.5)), ((.0785, 2.0325), math.radians(22.5))):
        q = np.array([math.cos(th), math.sin(th), 0]); tim(b, (WH + .004, .205, .215), (*c, WH / 2 - .002), np.stack([(0, 0, 1.), np.cross(q, (0, 0, 1.)), q], 1), TIMBER, s("po", th), r=.012, wear=.007, checks=3, step=.35, grime=.5)
    ctx.hull(FD, 0, DG, 0, 3., -TW, 0); return done(ctx, module=(G2, G2, 3.), pivot="grid point of the outer corner that is cut off, floor level", connections=[("side_x", (G2, 0, 0), (1, 0, 0)), ("side_y", (0, G2, 0), (0, 1, 0)), ("foot", (1, 1, 0), (0, 0, -1)), ("head", (1, 1, 3.), (0, 0, 1))], view=dict(az=-72), close=dict(at=(1.7, .3, 2.4), az=-75, pitch=4, dist=1.8), notes="Diagonal wall over one grid square, 2.83 m long, with the two posts that turn the corner by 45 degrees each. Replaces the square corner of a house: the walls along x start at x = 2, those along y at y = 2. Floor of the cut square: AngledCorner_Floor.")
def angled_floor(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); c0 = 2.006; P_ = [(1.994, c0 - 1.994 + .001), (1.994, 1.994), (c0 - 1.994 + .001, 1.994)]; strip_boards(b, FL, P_, s("b"), .13, .19, -.034, .0, grime=.45, moss=.05); q = [(1.975, .06), (1.975, 1.975), (.06, 1.975)]; prism(b, ccw(q), (np.array([0, 0, -.036]), FL[1]), .010, GRIT, 4, grime=1.)
    T(b, 1.894, 1.958, .125, 1.958, -.190, -.0345, TIMBER, s("r0"), "v", FL, r=.007); T(b, .125, 1.898, 1.894, 1.958, -.190, -.0345, TIMBER, s("r1"), "u", FL, r=.007); n = np.array([_a, _a]) * .053; ts(b, (.045 + n[0], 1.960 + n[1], -.112), (1.960 + n[0], .045 + n[1], -.112), .064, .155, TIMBER, s("r2"), r=.007); [T(b, x - .045, x + .045, 2.10 - x, 1.898, -.170, -.047, TIMBER, s("j", x), "v", FL, r=.006) for x in (.75, 1.35)]
    ctx.hulls.append([(x, y, z) for x, y in ((G2, 0), (G2, G2), (0, G2)) for z in (-.19, 0)]); return done(ctx, module=(G2, G2, 3.), pivot="grid point of the cut-off corner, walking surface", connections=[("edge_x1", (2, 1, 0), (1, 0, 0)), ("edge_y1", (1, 2, 0), (0, 1, 0))], view=dict(az=-100, ground_z=-.5), close=dict(at=(1.1, 1.0, 0), az=-100, pitch=24, dist=1.6), notes="Triangular floor for the square behind the angled wall. Also serves as the ceiling and as the floor above.")

# ---------------------------------------------------------------- 0231 eave extension, roof panel, verge
def shakes(b, f, u0, u1, v0, v1, seed, w=.1425, step=.05, ends=(True, True), moss=.25, ex=EX):
    """Split shakes in courses. Every other course is moved by `step` along the eave on the ends given as True, so neighbouring panels interlock like laid roofs do."""
    n = int(round((v1 - v0) / ex)); r = np.random.default_rng(seed); A, C, S = [], [], []; j0 = int(round(v0 / ex))
    for j in range(n):
        d = step * (1 if (j + j0) % 2 else -1); a, c = u0 + d * ends[0], u1 + d * ends[1]; l_ = split_len(c - a, .10, .22, r); A += list(a + np.cumsum(l_) - l_ / 2); C += [v0 + j * ex] * len(l_); S += list(l_ - .003)
    A, C, S = map(np.array, (A, C, S)); N = len(A); ln = ex * 2.05; sy = np.clip((v1 + .012 - C) / ln, .12, 1); ang = r.normal(0, .007, N); dz = np.abs(r.normal(0, .0022, N)); C2 = C + r.normal(0, .005, N) * (C > v0 + .02); mo = np.clip(moss * (.35 + 1.3 * fbm3(np.c_[A * .8, C * .8, 0 * A + seed % 97], 5, 3)), 0, 1); k = r.choice([0, 3], N, p=(.7, .3))
    for v in (0, 3):
        q = k == v; [stamp2(b, g(slate_tpl(v, 1., ln, .016, .018)), mv(f, w=w), A[q], C2[q], TIMBER, seed + v, S[q], sy[q], ang[q], dz[q], moss=mo[q], uvrot=True, spread=.16) for g in (lambda t: t, under)]
def roof_deck(b, f, u0, u1, v0, v1, seed, rafters, w=(.118, .1415), rv=None, tongue=True):
    """Rafters with open boarding above them, seen from the room."""
    s = lambda *k: key_seed(seed, "dk", *k); [T(b, x - .040, x + .040, *(rv or (v0 + .004, v1 - .004)), .0015, .1185, TIMBER, s("rf", x), "v", f, r=.007, wear=.003, checks=1, grime=.6) for x in rafters]; boards(b, f, u0, u1, v0, v1, *w, "u", s("bd"), .15, .22, grime=.6); tongue and prism(b, [(u0 + .001, v0 + .01), (u1 - .001, v0 + .01), (u1 - .001, v1 - .01), (u0 + .001, v1 - .01)], mv(f, w=.1425), .006, GRIT, 3, grime=1.)
RAF = (.335, 1.0, 1.665)
def roof_panel(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); roof_deck(b, RF, .0008, G2 - .0008, .002, 2.498, s("d"), RAF); shakes(b, RF, 0, G2, 0, 2.5, s("sh")); T(b, .0008, G2 - .0008, 1.18, 1.30, -.095, .0010, TIMBER, s("pu"), "u", RF, r=.008, checks=2)                                                                     # purlin under the rafters
    ctx.hull(RF, 0, G2, 0, 2.5, 0, .17); return done(ctx, module=(G2, G2, 1.5), pivot="outer edge of the wall head, left end", connections=[("eave", (1, 0, 0), (0, -.8, -.6)), ("ridge", (1, 2, 1.5), (0, .8, .6)), ("side_start", (0, 1, .75), (-1, 0, 0)), ("side_end", (2, 1, .75), (1, 0, 0))], view=dict(az=-60, ground_z=-1.5), close=dict(at=(.5, .5, .55), az=-60, pitch=28, dist=1.9), notes="Roof panel over one grid square: 2.00 m along the eave, 2.00 m of depth, 1.50 m of rise. Rafters, boarding and split shakes. Repeats along the eave and up the slope. The other side of the roof is the same piece turned by 180 degrees. Every second course sticks out 5 cm and fits into the neighbour; close free ends with RoofVerge_Left and RoofVerge_Right.")
def eave(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); vE = -.625; tails = [x + .084 for x in RAF]; roof_deck(b, RF, .0008, G2 - .0008, vE + .024, .000, s("d"), tails, rv=(vE + .022, .36)); shakes(b, RF, 0, G2, vE, 0, s("sh"))        # the tails lie beside the rafters of the roof panel
    fE = (RF[0] + RF[1][:, 1] * vE, np.stack([RF[1][:, 0], RF[1][:, 2], -RF[1][:, 1]], 1)); T(b, .0008, G2 - .0008, -.014, .1420, -.024, .0, TIMBER, s("fa"), "u", fE, r=.005, wear=.004, checks=1, fix=tails); [nail(b, P3(fE, x, z, -.0008), fE[1][:, 2], .0065, s("n", x, z)) for x in tails for z in (.03, .10)]                                    # eave board across the rafter tails
    for x in (tails[0], tails[2]):                             # strut from the wall to the rafter tail
        T(b, x - .050, x + .050, -.80, -.105, .0, .060, TIMBER, s("wp", x), "v", r=.008, wear=.005, fix=(-.70, -.22)); [bolt(b, W(x, z, .0595), (0, -1, 0), .012, s("b", x, z)) for z in (-.72, -.20)]; sweep(b, curve((x, -.055, -.655), (x, -.16, -.40), (x, -.385, -.297), 8), .070, .072, (1, 0, 0), TIMBER, s("st", x), .5, bevel=.13)
    ctx.hull(RF, 0, G2, vE, 0, 0, .17); return done(ctx, module=(G2, 0, 0), pivot="outer edge of the wall head, left end", connections=[("roof", (1, 0, 0), (0, .8, .6)), ("side_start", (0, -.25, -.1875), (-1, 0, 0)), ("side_end", (2, -.25, -.1875), (1, 0, 0))], view=dict(az=-60, ground_z=-1.5), close=dict(at=(.5, -.3, -.3), az=-55, pitch=-2, dist=1.5), notes="Carries the roof 0.50 m out over the wall, with rafter tails, eave board and two curved struts that rest on the wall 0.80 m below the wall head. Lowest point 0.42 m below the wall head. Goes on every panel of an eave wall; the shakes run on into RoofPanel_2m.")
def _verge(seed, v0, v1, side):
    """Overhang beside the left (side -1) or right (+1) end of a roof. The two are not mirror images: their shakes follow the rhythm of the panel they join."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); L = lambda a, c: (a, c) if side < 0 else (-c, -a); u0 = -.25; e0, e1 = v0 + (.024 if v0 < 0 else .002), v1 - .002; boards(b, RF, *L(u0 + .026, -.0008), e0, e1, .1175, .1410, "u", s("bd"), .15, .22, grime=.6); a, c = L(u0 + .02, -.002); prism(b, [(a, v0 + .03), (c, v0 + .03), (c, v1 - .01), (a, v1 - .01)], mv(RF, w=.1425), .006, GRIT, 3, grime=1.)
    a, c = L(u0 - .012, 0.); shakes(b, RF, a, c, v0, v1, s("sh"), ends=(side > 0, side < 0)); T(b, *L(u0, u0 + .028), v0 + .0008, v1 - .0008, -.028, .1420, TIMBER, s("bb"), "v", RF, r=.006, wear=.005, checks=2, fix=(v0 + .3, v1 - .3)); [T(b, *L(u0 + .024, .26), v - .035, v + .035, .035, .1180, TIMBER, s("lo", v), "u", RF, r=.005, checks=0) for v in np.arange(v0 + .22, v1 - .1, .55)]      # barge board on lookouts that reach the first rafter
    if v0 < 0: fE = (RF[0] + RF[1][:, 1] * v0, np.stack([RF[1][:, 0], RF[1][:, 2], -RF[1][:, 1]], 1)); T(b, *L(u0 + .0285, -.0008), -.014, .1405, -.024, .0, TIMBER, s("fa"), "u", fE, r=.005, wear=.004, checks=0)
    ctx.hull(RF, *L(u0, 0.), v0, v1, -.02, .17); return ctx
def _verge_done(ctx, side, v0):
    w = "left" if side < 0 else "right"; d = (1, 0, 0) if side < 0 else (-1, 0, 0); az = -120 if side < 0 else -60
    if v0 < 0: return done(ctx, module=(0, 0, 0), pivot="outer edge of the wall head at the gable wall", connections=[("side", (0, -.25, -.1875), d), ("verge", (0, 0, 0), (0, .8, .6))], view=dict(az=az, ground_z=-1.5), close=dict(at=(side * .15, -.3, -.15), az=az, pitch=10, dist=1.2), notes=f"The overhang beside EaveExtension_2m: closes the lower {w} corner of the roof. Turned by 180 degrees it serves the back.")
    return done(ctx, module=(0, G2, 1.5), pivot="outer edge of the wall head at the gable wall", connections=[("side", (0, 1, .75), d), ("ridge", (0, 2, 1.5), (0, .8, .6))], view=dict(az=az, ground_z=-1.5), close=dict(at=(side * .2, 1., .85), az=az, pitch=10, dist=1.7), notes=f"Overhang of the roof over the gable, 0.25 m, with a barge board: closes the {w} end of a row of RoofPanel_2m, as seen from the eave. Turned by 180 degrees it serves the back slope at the other end. Do not mirror it: the shakes would not fit into the panel.")
def verge(seed): return _verge_done(_verge(seed, 0., 2.5, -1), -1, 0)
def verge_eave(seed): return _verge_done(_verge(seed, -.625, 0., -1), -1, -1)
def verge_r(seed): return _verge_done(_verge(seed, 0., 2.5, 1), 1, 0)
def verge_eave_r(seed): return _verge_done(_verge(seed, -.625, 0., 1), 1, -1)

# ---------------------------------------------------------------- 0232 ridge
def ridge_joint(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); e = .0008
    for a, c, z0, z1 in ((e, .86, -.235, -.040), (1.14, G2 - e, -.235, -.040), (.86, 1.14, -.235, -.1385), (.86, 1.14, -.1365, -.0405)): T(b, a, c, z0, z1, -.048 + (.0008 if .8 < a < 1. else 0), .048 - (.0008 if .8 < a < 1. else 0), TIMBER, s("rb", a, z0), "u", r=.004 if .8 < a < 1. else .007, checks=1)           # ridge beam with a halved joint
    for x in (.90, 1.10): [peg(b, (x, sg * .0475, -.1375), (0, sg, 0), s("pg", x, sg), .014) for sg in (-1, 1)]
    [[T(b, x - .020, x + .020, *q, IRON, s("cl", x, i), "u", r=.002, checks=0) for i, q in enumerate(((-.243, -.235, -.056, .056), (-.243, -.033, .0478, .0555), (-.243, -.033, -.0555, -.0478)))] for x in (.80, 1.20)]                                                # iron straps left and right of the joint
    for f, sg in ((RF, 1), (RB, -1)):                      # filling between the ends of the two decks, and one cap board on each slope
        g = (np.zeros(3), f[1]); u0, u1 = (e, G2 - e) if sg > 0 else (-G2 + e, -e); prism(b, ccw([(-.002, .0), (-.105, .0), (-.105, .1165), (-.002 + .087, .1165)]), (g[1] @ np.array([u1, 0, 0]), np.stack([g[1][:, 1], g[1][:, 2], g[1][:, 0]], 1)), u1 - u0, TIMBER, s("fl", sg), grime=.8)
        T(b, u0, u1, -.250, .150 if sg > 0 else .128, .1900, .2140, TIMBER, s("cb", sg), "u", g, r=.006, wear=.005, checks=2, fix=[sg * q for q in (.25, .75, 1.25, 1.75)]); [nail(b, P3(g, sg * q, -.215, .2132), g[1][:, 2], .0065, s("n", sg, q)) for q in (.25, .75, 1.25, 1.75)]
    zc = .2665; t = np.linspace(0, 2 * np.pi, 11)[:-1]; loft_out(b, [np.c_[np.full(10, x), .047 * np.cos(t), zc + .028 + .040 * np.sin(t)] for x in (e, .5, 1., 1.5, G2 - e)], TIMBER, s("ro"), .5)                                                                       # half-round log on the joint
    for x in (.5, 1.5):                                    # yokes that hold the cap down
        sweep(b, [(x, -.291, .071), (x, -.095, .218), (x, -.050, .322), (x, 0, .353), (x, .050, .322), (x, .095, .218), (x, .291, .071)], .060, .034, (1, 0, 0), TIMBER, s("yk", x), .5, bevel=.12); [peg(b, (x, sg * .2288, .1384), (0, sg * SN, CS), s("yp", x, sg), .013) for sg in (-1, 1)]
    ctx.hulls.append([(x, y, z) for x in (0, G2) for y, z in ((-.24, .0), (.24, .0), (.24, .10), (-.24, .10), (0, .33))]); return done(ctx, module=(G2, 0, 0), tiles=("x",), pivot="ridge line where the undersides of both roof planes meet", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0)), ("roof_front", (1, 0, 0), (0, -.8, -.6)), ("roof_back", (1, 0, 0), (0, .8, -.6))], view=dict(az=-55, ground_z=-1.2), close=dict(at=(1.0, 0, .05), az=-40, pitch=6, dist=1.3), notes="Joins two RoofPanel_2m at the ridge: ridge beam with a pegged halved joint under the rafters, filling between the decks, cap boards over the shakes, half-round log and yokes. Place it 1.50 m above the wall head for a house 4 m deep, 3.00 m for 8 m.")
def ridge_end(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); u0 = -.25
    for f, sg in ((RF, 1), (RB, -1)):
        u = (u0 - .016, -.0008) if sg > 0 else (.0008, -u0 + .016); T(b, *u, -.250, .150 if sg > 0 else .128, .1900, .2140, TIMBER, s("cb", sg), "u", f, r=.006, wear=.005, checks=0); u = (u0 - .0145, u0 + .0275) if sg > 0 else (-u0 - .0275, -u0 + .0145); T(b, *u, -.300, .0900 if sg > 0 else .066, .036, .1895, TIMBER, s("bb", sg), "v", f, r=.006, wear=.005, checks=0)
    prism(b, ccw([(0, .06), (.10, .10), (.10, .155), (0, .234), (-.10, .155), (-.10, .10)]), (np.array([-.001, 0, 0]), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)), .22, TIMBER, 5, grime=.8)
    t = np.linspace(0, 2 * np.pi, 11)[:-1]; loft_out(b, [np.c_[np.full(10, x), k * .047 * np.cos(t), .2665 + .028 + k * .040 * np.sin(t)] for x, k in ((-.0008, 1), (u0 - .02, 1), (u0 - .035, .82))], TIMBER, s("ro"), .5)
    x = u0 - .034; T(b, -.052, .052, -.30, .50, .0, .050, TIMBER, s("fi"), "v", (np.array([x + .018, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), r=.010, wear=.006, checks=1); lathe(b, [(0, 0), (.030, .0), (.034, .010), (.024, .026), (.030, .044), (.046, .070), (.050, .094), (.040, .122), (.018, .142), (0, .148)], (x - .007, 0, .498), (0, 0, 1), 14, TIMBER, s("kn")); [peg(b, (x - .0315, y, z), (-1, 0, 0), s("pg", y, z), .013) for y, z in ((0, .34), (-.022, .06), (.022, .06))]
    ctx.hbox(u0 - .08, 0, -.12, .12, -.28, .5); return done(ctx, module=None, pivot="ridge line at the gable wall", connections=[("ridge", (0, 0, 0), (1, 0, 0))], view=dict(az=-140, ground_z=-1.2), close=dict(at=(-.25, 0, .2), az=-145, pitch=6, dist=1.3), notes="Left end of the ridge over the gable overhang: cap, crossing barge boards and a post with a turned knob. Turn it by 180 degrees for the right end.")
