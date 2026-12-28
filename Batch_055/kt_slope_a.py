"""ORRA-1721 to 1730: kit pieces for raised floors and sloping ground, part A (floor, plinth, ramp, walls, gable, corner)."""
from kt_base import *
from orra_vault import arch_block, lining

# ---------------------------------------------------------------- 1721 floor on one pole
def pole_floor(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); floor_struct(b, seed)
    for i, (p, q) in enumerate((((.16, 1., -.255), (1.84, 1., -.255)), ((1., .16, -.257), (1., 1.84, -.257)))): B_(b, p, q, .13, .165 if i == 0 else .161, s("ch", i), checks=2, r=.012)
    for x in (.14, 1.86): B_(b, (x, .14, -.2205), (x, 1.86, -.2205), .10, .098, s("ed", x), r=.010)                           # edge bearers on the ends of the raking struts
    P(b, 1., 1., -1.462, -.338, .20, s("po"), r=.020, wear=.012, checks=4, step=.3, moss=.06); d = .5 ** .5
    for sx in (-1, 1):
        for sy in (-1, 1):
            p, q = np.array([1 + sx * .045, 1 + sy * .045, -1.17]), np.array([1 + sx * .80, 1 + sy * .80, -.285]); B_(b, p, q, .095, .105, s("st", sx, sy), checks=2, r=.012, moss=.05); peg(b, (1 + sx * .1005, 1 + sy * .045, -1.02), (sx, 0, 0), s("pg", sx, sy), .013)
    T(b, .885, 1.115, -1.50, -1.38, -1.115, -.885, IRON, s("sh"), r=.004, checks=0); [bolt(b, (1 + dx * .1145, 1 + dy * .1145, -1.42), (dx, dy, 0), .013, s("sb", dx, dy)) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]      # iron shoe round the foot
    ctx.hbox(0, 2, 0, 2, -.19, 0); ctx.hbox(.88, 1.12, .88, 1.12, -1.5, -.19); ctx.hbox(.1, 1.9, .1, 1.9, -.34, -.19)
    return done(ctx, module=(2., 2., 3.), pivot="corner of the panel, walking surface", connections=tedge() + [("pole_foot", (1, 1, -1.5), (0, 0, -1))], view=dict(az=-55, ground_z=-1.56), close=dict(at=(1.0, .85, -.75), az=-55, pitch=-6, dist=2.4), notes="Floor panel 2 x 2 m on a single post with four raking struts, for houses that stand clear of a slope. Each panel has its own foot, so neighbours may stand on ground of different height: put FloorPanel_PoleStone under the post at -1.50 m, or first one or more FloorPanel_PoleExtension of 1.50 m each. Free height under the edge beams 1.23 m, with one extension 2.73 m.")
def pole_ext(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); P(b, 0, 0, -1.462, -.006, .205, s("po"), r=.020, wear=.012, checks=4, step=.3, moss=.1)
    for z0, z1 in ((-1.50, -1.38), (-.115, .0)): T(b, -.115, .115, z0, z1, -.115, .115, IRON, s("sh", z0), r=.004, checks=0); [bolt(b, (dx * .1145, dy * .1145, (z0 + z1) / 2), (dx, dy, 0), .013, s("sb", dx, dy, z0)) for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    for i, (dx, dy) in enumerate(((1, 0), (-1, 0), (0, 1), (0, -1))): lathe(b, [(.010, 0), (.010, .05), (.026, .05), (.026, .062), (0, .062)], (dx * .102, dy * .102, -.74), (dx, dy, 0), 10, IRON, s("ey", i)); ring(b, (dx * .185, dy * .185, -.755), .030, .007, (dy, dx, .2), IRON, s("er", i), 14, 6)      # eyes for tie rods or for a net
    ctx.hbox(-.115, .115, -.115, .115, -1.5, 0); return done(ctx, module=(0, 0, 1.5), pivot="middle of the post, upper end", connections=[("panel", (0, 0, 0), (0, 0, 1)), ("pole_foot", (0, 0, -1.5), (0, 0, -1))], view=dict(az=-55, ground_z=-1.5), close=dict(at=(0, 0, -.25), az=-55, pitch=8, dist=1.1), notes="Lengthens the post of FloorPanel_PoleFoot by 1.50 m, half a storey. Iron shoes at both ends, four eyes at mid height for tie rods.")
def pole_stone(seed):
    ctx = Ctx(seed); b = ctx.b; pad(b, 0, 0, -.115, .62, .60, seed, moss=.3); hew(b, (.40, .38, .115), (.006, -.004, -.0575), I3, LIME, seed + 1, r=.020, amp=.005, chips=.014, moss=.15); r = np.random.default_rng(seed)
    for i in range(9): a = i * 2 * math.pi / 9 + r.uniform(-.2, .2); q = r.uniform(.13, .22); block(b, (q, q * .8, q * .7), (math.cos(a) * r.uniform(.38, .46), math.sin(a) * r.uniform(.38, .46), -.20), rot("z", a), LIME, key_seed(seed, i), r=.045, amp=.012, chips=.02, moss=.35, wet=.15)
    ctx.hbox(-.31, .31, -.30, .30, -.7, -.115); ctx.hbox(-.2, .2, -.19, .19, -.115, 0); return done(ctx, module=None, pivot="upper face, middle", connections=[("post", (0, 0, 0), (0, 0, 1))], view=dict(az=-55, ground_z=-.24), close=dict(at=(0, 0, -.1), az=-50, pitch=22, dist=1.3), notes="Foundation stone for one post, wedged with field stones. Stands about 0.24 m out of the ground, reaches 0.70 m down.")

# ---------------------------------------------------------------- 1722 plinth with a vault on the downhill side
def vault_plinth(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); e = .004; KW = .36; L = 4.; zs = [-2.5, -2.26, -2.0, -1.76, -1.52, -1.27, -1.03, -.82, -.60, -.38, -.15]; cx, zc, Ri, Ro = 2.0, -1.03, .75, .875; D = 2.1
    fc = [(np.array(O, float), np.stack([np.array(U, float), (0, 0, 1.), np.cross(U, (0, 0, 1.))], 1)) for O, U in (((0, 0, 0), (1, 0, 0)), ((L, 0, 0), (0, 1, 0)), ((L, L, 0), (-1, 0, 0)), ((0, L, 0), (0, -1, 0)))]
    for k, f in enumerate(fc):
        for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
            ln = split_len(L - 2 * e - .264, .36, .70, r); xs = np.r_[0, np.cumsum(ln)] + e + .264 * (j % 2)
            if k == 0:                                       # front: opening below the springing, ring above it
                if j >= 6: continue
                if j >= 2: xs = np.r_[xs[xs < cx - Ri - .18], cx - Ri, cx + Ri, xs[xs > cx + Ri + .18]]
            for i, (x0, x1) in enumerate(zip(xs[:-1], xs[1:])):
                if k == 0 and j >= 2 and x0 > cx - Ri - .01 and x1 < cx + Ri + .01: continue
                bx(b, f, x0 + .003, x1 - .003, z0 + .003, z1 - .003, -.264, -e + r.uniform(-.006, 0), LIME, s("f", k, j, i), hewn=True, r=.022, amp=.008, chips=.018, moss=.10 + .02 * (9 - j), wet=.05 + .03 * (9 - j), grime=.5)
        x = e
        for i, l_ in enumerate(split_len(L - KW - e, .66, 1.02, r)): bx(b, f, x + .003, x + l_ - .003, -.147, -.0008 - r.uniform(0, .0015), -KW, .022, LIME, s("k", k, i), hewn=True, r=.020, amp=.004, chips=.014, moss=.10, grime=.45); x += l_
    f = fc[0]; arch_cut(b, f, cx, zc, Ro, e, L - e, zs[6:], -.264, -e, s("ac"))
    [arch_block(b, cx, zc, Ri, Ro, math.pi * (i + .5) / 12, math.pi / 12, -.008, .292, s("vs", i), moss=.08, grime=.45) for i in range(12)]; lining(b, cx, zc, Ri, 0, math.pi, .294, 2.12, s("vl"), 11, front=(.001, None, .125), moss=.08, grime=.45)      # ring and barrel
    zj = zs[2:7]; fl, fr_ = (np.array([cx - Ri, 0, 0.]), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)), (np.array([cx + Ri, 0, 0.]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1))
    for j, (z0, z1) in enumerate(zip(zj[:-1], zj[1:])):
        rough_course(b, fl, .268, D, z0, z1, -.20, -.001, s("jl", j), .34, .62, .006, .15, .2); rough_course(b, fr_, -D, -.268, z0, z1, -.20, -.001, s("jr", j), .34, .62, .006, .15, .2); rough_course(b, yf(D), cx - Ri, cx + Ri, z0, z1, -.20, -.001, s("jb", j), .30, .55, .006, .15, .25)
    q = np.linspace(0, math.pi, 13)
    for j, (z0, z1) in enumerate(zip([zc, zc + .26, zc + .50], [zc + .26, zc + .50, zc + .76])): h = math.sqrt(max(Ri ** 2 - (z0 - zc) ** 2, 0)) + .04; rough_course(b, yf(D), cx - h, cx + h, z0, z1, -.20, -.001, s("jt", j), .30, .50, .006, .1, .2)
    [bx(b, FL, cx - Ri + .002, cx + Ri - .002, .004 + k * .42, .004 + (k + 1) * .42 - .006, -2.12, -2.0 + .012, LIME, s("pf", k), hewn=True, r=.018, amp=.006, chips=.016, moss=.2, wet=.3) for k in range(5)]
    for x0, x1 in ((.2, cx - Ri - .12), (cx + Ri + .12, 3.8)): bx(b, FL, x0, x1, .2, 3.8, -2.5, -.04, GRIT, 3, r=0, grime=1.)
    bx(b, FL, cx - Ri - .14, cx + Ri + .14, D + .15, 3.8, -2.5, -.04, GRIT, 5, r=0, grime=1.); bx(b, FL, cx - Ri - .14, cx + Ri + .14, .20, D + .17, -.158, -.044, GRIT, 7, r=0, grime=1.); bx(b, FL, cx - Ri - .14, cx + Ri + .14, .02, D + .17, -2.5, -2.11, GRIT, 8, r=0, grime=1.)
    paving(b, KW + .004, L - KW - .004, KW + .004, L - KW - .004, s("pg"))
    for x in (cx - .38, cx + .38): lathe(b, [(.026, 0), (.024, .05), (0, .052)], (x, .30, zc + math.sqrt(Ri ** 2 - .38 ** 2) - .045), (0, 0, 1), 10, IRON, s("hk", x)); ring(b, (x, .30, zc + math.sqrt(Ri ** 2 - .38 ** 2) - .085), .042, .008, (0, 1, 0), IRON, s("hr", x), 18, 7)                   # two rings under the vault
    ctx.hbox(0, cx - Ri, 0, D, -2.5, -.15); ctx.hbox(cx + Ri, L, 0, D, -2.5, -.15); ctx.hbox(0, L, D, L, -2.5, -.15); ctx.hbox(-.02, L + .02, -.02, L + .02, -.15, 0); ctx.hbox(cx - Ri, cx + Ri, 0, D, -2.5, -2.)
    for sg in (-1, 1): [ctx.hulls.append([(cx + sg * u, y, z) for y in (0, D) for u, z in ((Ri * math.cos(a0), zc + Ri * math.sin(a0)), (Ri * math.cos(a1), zc + Ri * math.sin(a1)), (Ri + .1 if a0 < .5 else Ri * math.cos(a0), -.15), (Ri * math.cos(a1), -.15))]) for a0, a1 in ((0, math.pi / 4), (math.pi / 4, math.pi / 2))]
    return done(ctx, module=(4., 4., 3.), pivot="corner of the tile, walking surface", connections=tedge(4., 4.) + [("vault", (2, 0, -2.), (0, -1, 0))], view=dict(az=-52, ground_z=-2.), close=dict(at=(2.0, .2, -1.05), az=-68, pitch=2, dist=3.4), notes="Plinth 4 x 4 m for a site that falls towards the front: 2.50 m deep, so the downhill side may show up to 2.0 m. A barrel vault of 1.50 m width, 1.77 m height and 2.10 m depth opens there as a store or boat cellar; it is lower than the player, so treat it as something to look into. Kerb with a drip edge of 2 cm; paving, height and joints as in FoundationTile_4m. All four sides are faced.")

# ---------------------------------------------------------------- 1723 long ramp on trestles
def trestle_ramp(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); RL, RH = 4., 1.; th = math.atan2(RH, RL); LN = math.hypot(RL, RH); c_, s_ = math.cos(th), math.sin(th); f = (np.array([0, -RL, -RH]), np.stack([(1., 0, 0), (0, c_, s_), (0, -s_, c_)], 1)); z = lambda y: y * RH / RL; xs = np.r_[0, np.cumsum(split_len(LN - .010, .14, .20, r))]
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): T(b, .012, 1.988, a + .006, c - .006, -.045, r.uniform(-.0015, .001), TIMBER, s("pl", k), "u", f, r=.007, wear=.006, checks=int(r.random() < .35), fix=(.20, 1.80), moss=.10, wet=.05)
    for k, v in enumerate(np.arange(.20, LN - .1, .34)): T(b, .20, 1.80, v - .018, v + .018, -.002, .018, TIMBER, s("cl", k), "u", f, r=.006, wear=.006, checks=0, shade=.7)
    for x in (.20, 1.80): B_(b, (x, -RL + .22, z(-RL + .22) - .125), (x, -.012, z(-.012) - .125), .11, .155, s("st", x), checks=3, r=.010, moss=.06)
    ys = (-.17, -1.45, -2.75)
    for i, y in enumerate(ys):                               # three bents
        zt = z(y) - .205; T(b, .02, 1.98, zt - .15, zt, -y - .065, -y + .065, TIMBER, s("cap", i), "u", r=.010, wear=.005, checks=1)
        for x in (.20, 1.80): P(b, x, y, -RH - .10, zt - .148, .125, s("po", i, x), moss=.1, wet=.05); pad(b, x, y, -RH - .02, .34, .30, s("ps", i, x))
        if zt - .15 + RH > .28: [B_(b, (x0, y + d * .078, -RH + .12), (x1, y + d * .078, zt - .22), .030, .10, s("xb", i, d), up=(0, 1, 0), checks=0) for x0, x1, d in ((.17, 1.83, -1), (1.83, .17, 1))]
    for x, sg in ((.055, 1), (1.945, -1)):                   # guard on both sides, posts bolted outside the ends of the bent caps
        for i, y in enumerate((-.10, -1.38, -2.68, -3.86)): T(b, x - .035, x + .035, z(y) - .30 if i < 3 else z(y) - .16, z(y) + .98, -y - .040, -y + .040, TIMBER, s("gp", x, i), "v", r=.008, wear=.005)
        B_(b, (x, -3.95, z(-3.95) + 1.005), (x, -.012, z(-.012) + 1.005), .095, .055, s("hr", x), r=.014, wear=.007, checks=2)
        for h in (.30, .64): B_(b, (x + sg * .046, -3.90, z(-3.90) + h), (x + sg * .046, -.02, z(-.02) + h), .024, .10, s("mr", x, h), checks=1, r=.005)
    hew(b, (1.96, .34, .20), (1., -RL + .11, -RH - .085), I3, LIME, s("ft"), r=.024, amp=.007, chips=.018, moss=.25, wet=.15); prism(b, ccw([(-RL + .012, -RH + .006), (-RL + .26, -RH - .05), (-RL + .26, z(-RL + .26) - .046)]), sf(1.98), 1.96, TIMBER, s("wd"), grime=.7); b.U[-1] = b.U[-1][..., ::-1]      # sill stone and wedge where the planks touch the ground
    ctx.hulls.append([(x, y, q) for x in (0, 2) for y, q in ((-RL, -RH), (-RL + .3, -RH - .05), (0, -.25), (0, 0))]); [ctx.hulls.append([(q, y, z(y) + h) for q in (x - .04, x + .04) for y in (-3.92, -.02) for h in (0, 1.03)]) for x in (.055, 1.945)]; [ctx.hbox(x - .07, x + .07, y - .07, y + .07, -RH, z(y) - .2) for x in (.2, 1.8) for y in ys[:2]]
    return done(ctx, module=(2., RL, RH), pivot="left end of the upper edge, level with the floor it leads to", connections=[("floor", (1, 0, 0), (0, 1, 0)), ("ground", (1, -RL, -RH), (0, -1, 0))], view=dict(az=-52, ground_z=-RH), close=dict(at=(.35, -1.4, -.30), az=-52, pitch=10, dist=2.4), notes="Ramp on three trestles: 4.00 m long, 1.00 m high, slope 1 : 4 like FoundationRamp_2m, which continues it at the foot when the floor lies 1.50 m above the ground. Grip battens, guard 1.03 m high on both sides, 1.79 m clear between the rails.")

# ---------------------------------------------------------------- 1724 half wall that takes up the slope
def slope_half(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); skirt(b, -.95, .30, s("sk"), moss=.30, lo=.24, hi=.52); zs = zsplit(.0, .335, .15, .19, s("h")); stonewall(b, 2., zs, .30, s("m"), moss=.28, lo=.24, hi=.52)
    x = 0
    for i, l_ in enumerate(split_len(2., .55, .85, np.random.default_rng(seed))): bx(b, FR, x + .0015, x + l_ - .0015, .334, .400, -.315, .030, LIME, s("cv", i), hewn=True, r=.014, amp=.004, chips=.012, moss=.2, grime=.5); x += l_          # drip course
    T(b, .0006, 1.9994, .398, .505, -TW + .004, -.030, TIMBER, s("si"), "u", r=.007, wear=.004, grime=.7, moss=.08); T(b, .0006, 1.9994, 1.335, 1.440, -TW + .004, -.021, TIMBER, s("tp"), "u", r=.007, wear=.002)
    for a, c in ((.0008, .070), (.62, .72), (1.28, 1.38), (1.93, 1.9992)): T(b, a, c, .503, 1.337, -TW + .008, -.032, TIMBER, s("st", a), "v", r=.006)
    r = np.random.default_rng(s("b")); xs = np.r_[0, np.cumsum(split_len(2., .115, .165, r))]
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): T(b, a + (.0008 if k == 0 else .009), c - (.0008 if k == len(xs) - 2 else .009), .412 + r.uniform(0, .008), 1.437, -.0305, -.004 + r.uniform(-.001, .001), TIMBER, s("p", k), "v", r=.005, wear=.004, checks=int(r.random() < .4), fix=(.46, 1.39), moss=.07 * (k % 2)); [nail(b, W((a + c) / 2, z, -.0045), (0, -1, 0), .006, s("n", k, z)) for z in (.455, 1.385)]
    T(b, .0008, 1.9992, 1.4385, 1.495, -.182, .026, TIMBER, s("cap"), "u", r=.013, wear=.007, checks=2, fix=(.25, 1.75)); [peg(b, (x, .078, 1.494), (0, 0, 1), s("cp", x), .014) for x in (.25, 1., 1.75)]
    ctx.hbox(0, 2, 0, .30, -.95, .40); ctx.hbox(0, 2, 0, TW, .40, 1.5); return done(ctx, module=(2., 0, 1.5), tiles=("x",), pivot=WPIV, connections=WC[:3] + [edge("head", (0, 0, 1.5))], view=dict(az=-60, ground_z=-.30), close=dict(at=(.6, 0, .55), az=-60, pitch=12, dist=1.7), notes="Half storey for a slope: a stone base that goes 0.95 m below the floor, there as a plinth 8 mm in front of the wall, takes up the fall of the ground, so the wall head stays level while the ground beside it drops by up to 0.80 m. Above it boards with 18 mm of air between them, for a store that has to stay dry. Same cap and height as HalfWall_2m.")

# ---------------------------------------------------------------- 1725 full wall against the hill
def hill_wall(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); skirt(b, -.62, .30, s("sk"), moss=.28); zs = zsplit(.0, 1.045, .18, .30, s("h")); weep = lambda a, c: [(.455, .52), (1.455, 1.52)] if a <= .30 < c else []; stonewall(b, 2., zs, .30, s("m"), cut=weep, moss=.25); r = np.random.default_rng(seed)
    x = 0
    for i, l_ in enumerate(split_len(2., .60, .90, r)): bx(b, FR, x + .0015, x + l_ - .0015, 1.044, 1.115, -.315, .045, LIME, s("cv", i), hewn=True, r=.016, amp=.004, chips=.012, moss=.25, grime=.5); x += l_
    H = WH; T(b, .0006, 1.9994, 1.113, 1.230, -TW + .004, -.0375, TIMBER, s("si"), "u", r=.007, wear=.004, grime=.7); T(b, .0006, 1.9994, H - .15, H, -TW + .001, -.0520, TIMBER, s("pl"), "u", r=.007, wear=.002)
    for a, c in ((.0008, .070), (.48, .57), (1.43, 1.52), (1.93, 1.9992)): T(b, a, c, 1.228, H - .148, -TW + .006, -.0395, TIMBER, s("st", a), "v", r=.006); pegs(b, [((a + c) / 2, TW - .007, z) for z in (1.17, H - .07)], (0, 1, 0), s("pg", a))
    [brace(b, FR, p, q, .03 * sg, -.100, s("br", sg), .075, .08) for p, q, sg in (((.565, 1.24), (.98, 2.84), 1), ((1.435, 1.24), (1.02, 2.84), -1))]
    v0, v1 = .62, 1.38                                       # louvred vent under the wall head
    n = 9; e = (2.40 - 1.125) / n; lap_boards(b, FR, .0008, 1.9992, 1.125, 2.40, s("lb"), n, w=-.014, t=.0225); [lap_boards(b, FR, *q, 2.380, H - .004, s("lc", q[0]), 4, w=-.014, t=.0225) for q in ((.0008, v0 - .002), (v1 + .002, 1.9992))]
    for q, g in (((v0 - .045, v1 + .045, 2.385, 2.435), "u"), ((v0 - .045, v1 + .045, H - .065, H - .006), "u"), ((v0 - .045, v0 + .012, 2.43, H - .062), "v"), ((v1 - .012, v1 + .045, 2.43, H - .062), "v")): T(b, *q, -.036, .024, TIMBER, s("vf", *q[:1], q[2]), g, r=.005, wear=.003, checks=0)
    for k in range(6): z = 2.462 + k * .079; ts(b, (v0 + .010, .006, z), (v1 - .010, .006, z), .062, .009, TIMBER, s("sl", k), up=(0, .62, .78), checks=0, r=.002)
    ctx.hbox(0, 2, 0, .30, -.62, 1.115); ctx.hbox(0, 2, 0, TW, 1.115, 3.); return done(ctx, module=(2., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC, view=dict(az=-60, ground_z=-.02), close=dict(at=(.75, 0, 1.15), az=-60, pitch=8, dist=2.0), notes="Full storey for the uphill side of a house: stone up to 1.12 m, where the ground may stand against the wall, with two weep slots of 6 cm and a projecting drip course; weatherboards above, a louvred vent of 0.74 x 0.50 m under the wall head. The stone goes 0.62 m below the floor, there as a plinth 8 mm in front of the wall. Timber part 0.16 m thick on the grid line like FullWall_2m, stone part 0.30 m like StoneWall_2m.")

# ---------------------------------------------------------------- 1726 stone wall with a battered base
def battered_wall(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); zs = zsplit(.075, 2.845, .16, .29, s("h")); k = [int(np.argmin(np.abs(zs - z))) for z in (1.05, 2.05)]; stonewall(b, 2., zs, ST, s("m"), thr=k, moss=.08); r = np.random.default_rng(seed)
    x = 0
    for i, l_ in enumerate(split_len(2., .60, .95, r)): bx(b, FR, x + .0015, x + l_ - .0015, -.012, .076, -.30, .040, LIME, s("sc", i), hewn=True, r=.022, amp=.004, chips=.014, moss=.2, grime=.5); x += l_                                 # string course at floor level
    q = Buf(); z1 = zsplit(-1.80, -.012, .22, .36, s("hb")); wp = lambda a, c: [(.93, 1.05)] if a <= -.55 < c else []
    stonewall(q, 2., z1, .46, s("mb"), cut=wp, moss=.3, lo=.28, hi=.60); q.deform(lambda V_: np.c_[V_[:, 0], V_[:, 1] - np.where(V_[:, 1] < .24, np.clip(-V_[:, 2], 0, 2.) * .20, 0), V_[:, 2]]); b.merge(q)      # foot spreads 0.20 m per metre
    hew(b, (.20, .60, .07), (.99, -.02, -.70), rot("x", .10), LIME, s("sp"), r=.012, amp=.003, chips=.01, moss=.3, wet=.5)                                             # spout stone under the drain
    for y0, y1 in ((.012, .130), (.170, .288)): T(b, .0008, 1.9992, 2.846, WH, -y1, -y0, TIMBER, s("wp", y0), "u", r=.010, wear=.005, checks=2)
    bx(b, FR, .02, 1.98, 2.82, 2.960, -.20, -.10, GRIT, 5, r=0, grime=1.); [T(b, x - .045, x + .045, 2.885, WH - .012, -.284, -.016, TIMBER, s("tie", x), "w", r=.006, checks=0) for x in (.5, 1.5)]
    ctx.hbox(0, 2, 0, ST, 0, 3.); ctx.hulls.append([(x, y, z) for x in (0, 2) for y, z in ((0, 0), (.46, 0), (-.36, -1.8), (.46, -1.8))]); return done(ctx, module=(2., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC, view=dict(az=-60, ground_z=-1.5), close=dict(at=(1.0, -.1, -.35), az=-58, pitch=8, dist=2.2), notes="Stone storey for the downhill side: below the floor the wall goes on for 1.80 m, thicker and with a sloping face that stands 0.30 m out at 1.50 m depth. String course at floor level, a drain with a spout stone at -0.55 m for the space under the floor. Above the floor it is as thick as StoneWall_2m and takes the same plates, floors and roofs.")
def battered_pier(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); a, c = -.024, ST + .026
    for zlo, zhi, bat, tag in ((.075, WH, 0., "u"), (-1.80, -.012, .20, "l")):
        q = Buf(); c1 = c if bat == 0 else .50; bx(q, FL, a + .034, c1 - .034, a + .034, c1 - .034, zlo + .01, zhi - .02, GRIT, 3, r=0, grime=1.)
        for j, (z0, z1) in enumerate(zip(*(lambda z: (z[:-1], z[1:]))(zsplit(zlo, zhi, .24, .36, s("h", tag))))):
            m = (a + c1) / 2 - .03 * (j % 3)
            for i, (x0, x1, y0, y1) in enumerate(((a, c1, a, m), (a, c1, m, c1)) if j % 2 else ((a, m, a, c1), (m, c1, a, c1))): bx(q, FL, x0 + .0015, x1 - .0015, y0 + .0015, y1 - .0015, z0 + .002, z1 - .002, LIME, s(tag, j, i), hewn=True, r=.018, amp=.006, chips=.016, moss=.25 if bat else .06, wet=.1 if bat else 0, grime=.45)
        if bat: q.deform(lambda V_: np.c_[V_[:, 0] - np.where(V_[:, 0] < .24, np.clip(-V_[:, 2], 0, 2) * bat, 0), V_[:, 1] - np.where(V_[:, 1] < .24, np.clip(-V_[:, 2], 0, 2) * bat, 0), V_[:, 2]])
        b.merge(q)
    bx(b, FL, -.066, .52, -.066, .52, -.012, .0765, LIME, s("sc"), hewn=True, r=.024, amp=.004, chips=.014, moss=.2, grime=.5); ctx.hbox(a, c, a, c, 0, 3.); ctx.hulls.append([(x, y, z) for z, l_ in ((0, -.06), (-1.8, -.39)) for x in (l_, .5) for y in (l_, .5)])
    return done(ctx, module=None, pivot="grid point, floor level", connections=[edge("foot", (0, 0, 0)), edge("head", (0, 0, 3.))], view=dict(az=-52, ground_z=-1.5), close=dict(at=(.1, 0, -.2), az=-50, pitch=8, dist=1.9), notes="Corner of the battered stone wall: pier 0.35 m square above the floor, spreading on both outer sides below it. As built for walls along +x and +y; turn it in steps of 90 degrees for the other corners.")

# ---------------------------------------------------------------- 1727 window band above a high stone wall
WB = dict(x0=.17, x1=1.83, z0=1.62, z1=2.52)
def band_window(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); skirt(b, -.62, ST, s("sk"), moss=.26); zs = zsplit(.0, 1.445, .19, .31, s("h")); stonewall(b, 2., zs, ST, s("m"), moss=.22); r = np.random.default_rng(seed); x = 0; o = WB
    for i, l_ in enumerate((.98, 1.02)): bx(b, FR, x + .0015, x + l_ - .0015, 1.444, 1.545, -.315, .060, LIME, s("cv", i), hewn=True, r=.018, amp=.004, chips=.013, moss=.15, grime=.5); x += l_                                                # sill course of two long stones
    w0, w1 = -TW + .004, -.004; T(b, .0006, 1.9994, 1.543, o["z0"], w0, w1, TIMBER, s("si"), "u", r=.008, wear=.005, checks=2); T(b, .0006, 1.9994, o["z1"], WH, w0 - .002, -.0145, TIMBER, s("pl"), "u", r=.008, wear=.002, checks=3)
    xs = np.linspace(o["x0"], o["x1"], 4); mm = [(.0008, o["x0"])] + [(q - .045, q + .045) for q in xs[1:-1]] + [(o["x1"], 1.9992)]
    for i, (a, c) in enumerate(mm): T(b, a, c, o["z0"] - .002, o["z1"] + .002, w0 + .004, -.0170, TIMBER, s("mu", i), "v", r=.008, wear=.005, checks=1); [peg(b, W((a + c) / 2, z, w), (0, -1, 0), s("mp", i, z), .011) for z, w in ((o["z0"] - .035, -.0055), (o["z1"] + .05, -.0160))]
    for i in range(3): wsash(b, FR, mm[i][1], mm[i + 1][0], o["z0"], o["z1"], 2, 3, s("ws", i), P_SAGE, w0=-.095, w1=-.050, sill=False)
    boards(b, (W(0, 2.70, 0), np.stack([(1., 0, 0), (0, math.cos(.5), math.sin(.5)), (0, -math.sin(.5), math.cos(.5))], 1)), .0008, 1.9992, -.20, .018, 0, .022, "u", s("db"), .09, .11, moss=.15); [T(b, x - .025, x + .025, 2.565, 2.695, -.018, .080, TIMBER, s("bk", x), "w", r=.005, checks=0) for x in (.09, .72, 1.28, 1.91)]                      # drip boards on brackets
    import orra_settle; orra_settle.settle(b, rounds=12)          # the mortar cores of the courses end in planes of their own
    ctx.hbox(0, 2, 0, ST, -.62, 1.545); ctx.hbox(0, 2, 0, TW, 1.545, 3.); return done(ctx, module=(2., 0, 3.), tiles=("x",), pivot=WPIV, connections=WC + [("window", (1., 0, o["z0"]), (0, 1, 0))], view=dict(az=-60, ground_z=-.02), close=dict(at=(.75, 0, 1.75), az=-60, pitch=6, dist=2.0), notes="Window wall for a room that lies half in the ground: stone up to 1.55 m and, as a plinth 8 mm in front of the wall, 0.62 m below the floor, above it a band of three glazed lights, each 0.49 x 0.90 m, between oak posts. Placed next to each other the panels make one long band. The lights do not open; the glass is a slot of its own.")

# ---------------------------------------------------------------- 1728 doorway with outside steps
def step_door(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); o = DO; frame2(b, 2., WH, s("f"), ops=[o], knees=False); batten_skin(b, 2., -.004, WH, s("s"), ops=[o], fix=(.07, 2.92)); r = np.random.default_rng(seed)
    T(b, .355, 1.645, 2.24, 2.420, -TW - .012, -.0370, TIMBER, s("hd"), r=.010, wear=.006, checks=2); T(b, .95, 1.05, 2.418, WH - .148, -TW + .010, -.042, TIMBER, s("cr"), "v", r=.006); [T(b, *q, 1.36, 1.47, -TW + .016, -.041, TIMBER, s("g", q[0]), r=.006) for q in ((.075, .358), (1.642, 1.925))]
    for x0, x1 in ((.4395, .452), (1.548, 1.5605)): T(b, x0, x1, .0, 2.2395, -TW + .006, -.012, TIMBER, s("jl", x0), "v", r=.003, checks=0)
    T(b, .4525, 1.5475, 2.2275, 2.2405, -TW + .007, -.013, TIMBER, s("jh"), r=.003, checks=0)
    for q, g in (((.345, .4375, .002, 2.2385), "v"), ((1.5625, 1.655, .002, 2.2385), "v"), ((.32, 1.68, 2.2395, 2.345), "u")): T(b, *q, -.021, .022, TIMBER, s("ar", q[0], q[2]), g, r=.006, wear=.004, checks=1)
    # stone platform and three steps, 0.50 m of fall
    zs = [-1.0, -.72, -.46, -.17]
    for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])):
        for f, L_, e in ((mv(FR, u=.20, w=.95), 1.60, 0), ((np.array([1.80, -.95, 0]), sf(0)[1]), .95, 1), ((np.array([.20, 0., 0]), sf2(0)[1]), .95, 1)): d = .20 if (j + e) % 2 else 0.; rough_course(b, f, d if not e else (d if f[0][0] > 1 else 0), L_ - (d if not e or f[0][0] < 1 else 0), a, c, -.21, -.002, s("pf", j, L_, f[0][0]), .30, .52, moss=.2, wet=.15)
    bx(b, FL, .26, 1.74, -.90, -.02, -1.0, -.10, GRIT, 3, r=0, grime=1.)
    for i, (a, c) in enumerate(((.17, .72), (.725, 1.27), (1.275, 1.83))): bx(b, FL, a, c, -.985, -.003, -.168, -.004 - .001 * i, LIME, s("ld", i), hewn=True, r=.018, amp=.005, chips=.016, moss=.1, grime=.45)
    for k, (y1, zt) in enumerate(((-.955, -.170), (-1.265, -.335))): [bx(b, FL, a, c, y1 - .335, y1, zt - .30, zt, LIME, s("sp", k, a), hewn=True, r=.020, amp=.005, chips=.018, moss=.15, wet=.1, grime=.5) for a, c in ((.30, 1.02), (1.024, 1.70))]
    x = .245; Pp = [(x, -.11, -.05), (x, -.11, .92), (x, -.86, .92), (x, -.93, .90), (x, -1.52, .45), (x, -1.52, -.36)]; hand_rail_iron(b, Pp, s("hr"), .019); rod(b, (x, -.90, -.03), (x, -.90, .905), .014, GIRON, s("rp"), 10); tube(b, [(x, -.11, .46), (x, -.90, .46), (x, -1.52, .02)], .011, GIRON, 8, s("mr")); [lathe(b, [(.042, 0), (.042, .010), (.026, .022), (0, .022)], p, UP, 14, GIRON, s("fl", p[1])) for p in ((x, -.11, -.006), (x, -.90, -.006))]
    # pent roof on two curved brackets
    for x in (.24, 1.76): T(b, x - .045, x + .045, 1.93, 2.72, .0, .055, TIMBER, s("wp", x), "v", r=.008); sweep(b, curve((x, -.05, 2.02), (x, -.18, 2.36), (x, -.70, 2.50), 9), .065, .075, (1, 0, 0), TIMBER, s("br", x), .5, bevel=.13); B_(b, (x, -.010, 2.665), (x, -.86, 2.485), .065, .08, s("ra", x))
    a = math.atan2(.18, .85); fr = (np.array([.10, -.90, 2.522]), np.stack([(1., 0, 0), (0, math.cos(a), math.sin(a)), (0, -math.sin(a), math.cos(a))], 1)); boards(b, fr, 0, 1.80, 0, .92, 0, .022, "u", s("rb"), .13, .18, grime=.6); shakes(b, fr, 0, 1.80, -.03, .93, s("rs"), w=.024, ends=(False, False), ex=.16, moss=.35); T(b, .10, 1.90, 2.71, 2.80, -.002, .026, LEAD, s("fl"), r=.004, checks=0)
    ctx.hbox(0, .44, 0, TW, 0, 3.); ctx.hbox(1.56, 2, 0, TW, 0, 3.); ctx.hbox(.44, 1.56, 0, TW, 2.24, 3.); ctx.hbox(.17, 1.83, -.985, 0, -1., 0); ctx.hulls.append([(x, y, z) for x in (.3, 1.7) for y, z in ((-.985, 0), (-.985, -.8), (-1.6, -.5), (-1.6, -.8), (-1.60, -.335))]); ctx.hbox(.22, .27, -.95, -.1, 0, .94); ctx.hbox(.1, 1.9, -.9, 0, 2.5, 2.75)
    return done(ctx, module=(2., 0, 3.), pivot=WPIV, connections=WC + [("door", (1., 0, 0), (0, 1, 0)), ("hinge", (.452, .062, .006), (0, 0, 1)), ("ground", (1., -1.6, -.5), (0, -1, 0))], view=dict(az=-58, ground_z=-.5), close=dict(at=(.8, -.6, .15), az=-58, pitch=14, dist=2.6), notes="Door for a floor that lies 0.50 m above the ground: stone platform and steps of 17 cm in front of the wall, an iron hand rail on the left and a small pent roof on curved brackets. Doorway 1.12 x 2.24 m as in DoorwayWall_2m: it takes DoorwayWall_HillLeaf or the frame and leaf of ORRA-0041. Ends on the grid on both sides; the steps reach 1.60 m out.")
def hill_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); w_, H = 1.090, 2.212; f = FR; wx = (.385, .705, 1.52, 1.90); r = np.random.default_rng(seed); xs = [.003, .195, .385, .545, .705, .895, w_]
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])):
        for p, q in ([(0, H)] if c <= wx[0] + .001 or a >= wx[1] - .001 else [(0, wx[2]), (wx[3], H)]): T(b, a + .001, c - .001, p, q, -.024, .0, P_DEEP, s("p", k, p), "v", r=.004, wear=.003)
    [T(b, x - .010, x + .010, .003, H - .003 if x not in (.545,) else wx[2] - .003, -.022, -.004, P_DEEP, s("tg", x), "v", r=.0015) for x in xs[1:-1] if x != .545]; T(b, .535, .555, wx[3] + .003, H - .003, -.022, -.004, P_DEEP, s("tt"), "v", r=.0015); T(b, .535, .555, .003, wx[2] - .003, -.022, -.004, P_DEEP, s("tu"), "v", r=.0015)
    for z in (.20, 1.06, 2.04): T(b, .035, w_ - .03, z - .065, z + .065, -.050, -.0235, P_DEEP, s("l", z), "u", r=.006, wear=.004)
    for (p, q) in (((.10, .275), (w_ - .10, .985)), ((.10, 1.135), (.34, 1.965))): ts(b, W(*p, -.037), W(*q, -.037), .024, .10, P_DEEP, s("di", p[1]), up=(0, 0, 1), r=.004)
    for z in (.20, 2.04): strap_hinge(b, f, .0, z, .70, .0005, s("sh", z), .011, .042, 1, 4)
    wsash(b, FR, wx[0], wx[1], wx[2], wx[3], 1, 1, s("li"), P_DEEP, w0=-.036, w1=.010, s=.034, sill=False); ring_pull(b, f, w_ - .085, 1.05, .0005, 6, .036); ring_pull(b, (np.array([0, .050, 0]), FB[1]), -w_ + .085, 1.05, .0005, 7, .030)
    ctx.hbox(0, w_, 0, .05, 0, H); footed(b, .4, .4); return done(ctx, module=None, pivot="hinge line on the left, lower edge; the leaf runs along +X when closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=0.), close=dict(at=(.65, 0, 1.6), az=-60, pitch=6, dist=1.5), notes="Boarded leaf in deep green with a small light at eye height, 1.09 x 2.21 m. Opens inwards: turn it by 0 to 100 degrees (Blender angle, positive is inwards; in Unreal the sign is reversed).")

# ---------------------------------------------------------------- 1729 gable on a raised heel
def heel_gable(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); top = lambda x: 1.5 + .75 * x; w0, w1 = -TW + .004, -.0015; K = dict(r=.008, wear=.006, step=.3)
    T(b, .0006, 1.9994, -.004, .150, w0, w1, TIMBER, s("si"), "u", checks=2, moss=.05, **K)
    r_ = .135; q = lambda x: top(x) - r_ / CS
    prism(b, ccw([(.0006, q(0) - .004), (1.9994, q(1.9994) - .004), (1.9994, top(1.9994) - .006), (.0006, top(.0006) - .006)]), mv(FR, w=w1), w1 - w0 + .002, TIMBER, s("raf"), -math.atan2(3, 4), grime=.5)
    for i, (a, c) in enumerate(((.0008, .110), (.94, 1.06), (1.905, 1.9992))): prism(b, ccw([(a, .148), (c, .148), (c, q(c) + .004), (a, q(a) + .004)]), mv(FR, w=w1 - .002), w1 - w0 - .005, TIMBER, s("p", i), math.pi / 2, grime=.5); pegs(b, [W((a + c) / 2, z, w1 - .0035) for z in (.085, q((a + c) / 2) - .055)], (0, -1, 0), s("pg", i), .011)
    for a, c, z in ((.108, .942, 1.19), (1.058, 1.907, 1.19)): T(b, a, c, z - .058, z + .058, w0 + .006, w1 - .004, TIMBER, s("g", a), "u", checks=1, **K)
    brace(b, FR, (.13, .19), (.92, 1.14), .05, w1 - .062, s("b0"), .115, .115, 11); brace(b, FR, (1.88, .19), (1.08, 1.14), -.05, w1 - .062, s("b1"), .115, .115, 11); vx, vz, vr = 1.482, 1.52, .235                                   # vent with a round head
    for poly in ([(.05, .10), (1.95, .10), (1.95, 1.25), (.05, 1.25)], [(.05, 1.24), (1.0, 1.24), (1.0, top(1.) - .10), (.05, top(.05) - .10)], [(1., 1.24), (vx - vr, 1.24), (vx - vr, top(vx - vr) - .10), (1., top(1.) - .10)], [(vx + vr, 1.24), (1.95, 1.24), (1.95, top(1.95) - .10), (vx + vr, top(vx + vr) - .10)], [(vx - vr, vz + .30 + vr * .9), (vx + vr, vz + .30 + vr * .9), (vx + vr, top(vx + vr) - .10), (vx - vr, top(vx - vr) - .10)], *[[(vx + sg * vr * math.cos(q_), vz + .30 + vr * math.sin(q_)) for q_ in np.linspace(0, math.asin(.9), 8)] + [(vx + sg * vr, vz + .3005 + vr * .9)] for sg in (-1, 1)]):
        plaster_fill(b, FR, poly, s("pl", poly[0][0], poly[0][1])); g = mv(FR, w=w0 + .040); prism(b, ccw([(-u, v) for u, v in poly]), (np.array([0, -(w0 + .040), 0.]), FB[1]), .02, PLASTER, s("pi", poly[0][0], poly[0][1]), grime=.35)
    sweep(b, [W(vx + vr * math.cos(a), vz + .30 + vr * math.sin(a), -.027) for a in np.linspace(math.pi, 0, 15)], .066, .070, (0, 1, 0), TIMBER, s("ar"), .5, bevel=.1)
    for x in (vx - vr, vx + vr): T(b, x - .035, x + .035, 1.245, vz + .31, -.060, .006, TIMBER, s("vj", x), "v", r=.005, checks=0)
    for k in range(9): z = 1.300 + k * .073; hw = vr - .030 if z < vz + .30 else math.sqrt(max((vr - .03) ** 2 - (z + .03 - vz - .30) ** 2, .0004)); hw > .07 and ts(b, (vx - hw, .040, z), (vx + hw, .040, z), .058, .010, TIMBER, s("vs", k), up=(0, .62, .78), checks=0, r=.002)
    ctx.hulls.append([(x, y, z) for y in (0, TW) for x, z in ((0, 0), (2, 0), (2, 3), (0, 1.5))]); return done(ctx, module=(2., 0, 3.), pivot="outer wall face, lower left corner, on the wall head", connections=[("eave", (0, 0, 1.5), (-1, 0, 0)), ("ridge", (2, 0, 3.), (1, 0, 0)), edge("foot", (1, 0, 0)), ("side_start", (0, 0, 0), (-1, 0, 0))], view=dict(az=-60, ground_z=-.02), close=dict(at=(1.45, 0, 1.55), az=-62, pitch=4, dist=1.9), notes="Left half of a gable that starts half a storey above the wall head, for the uphill half of a house or an attic one can stand in: 1.50 m high at the eave, 3.00 m at the ridge, slope 3 : 4. It replaces a HalfWall with a GablePanel on top. Exposed frame with plaster on both sides and a vent with a round head. Mirror it (scale X = -1) for the right half.")

# ---------------------------------------------------------------- 1730 cut corner on a bastion
def bastion_corner(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); zs = zsplit(-1.80, 1.04, .22, .34, s("h")); q = Buf()
    for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])): rough_course(q, FD, .001, DG - .001, a, c, -.34, -.002, s("c", j), .30, .62, first=.18 + .20 * (j % 2), moss=.28 * max(0, 1 - (a + 1.8) / 2.6) + .04, wet=.12 * (a < -.9))
    bx(q, FD, .03, DG - .03, -1.80, 1.02, -.36, -.06, GRIT, 3, r=0, grime=1.); n = FD[1][:, 2]; O = FD[0]
    def bat(V_): w = (V_ - O) @ n; return V_ + np.outer(np.where(w > -.25, np.clip(.9 - V_[:, 2], 0, 3) * .13, 0), n)
    q.deform(bat); b.merge(q); u = 0
    for i, l_ in enumerate(split_len(DG, .62, .92, r)): bx(b, FD, u + .002, u + l_ - .002, 1.036, 1.120, -.36, .045, LIME, s("cv", i), hewn=True, r=.018, amp=.004, chips=.014, moss=.15, grime=.5); u += l_
    m = DG / 2; ws = [(m - .86, m - .42), (m + .42, m + .86)]; w0, w1 = -TW + .004, -.0375                                               # two narrow lights with shutters that slide apart
    T(b, .0006, DG - .0006, 1.118, 1.235, w0, w1, TIMBER, s("si"), "u", FD, r=.007); T(b, .0006, DG - .0006, WH - .15, WH, w0 - .002, w1, TIMBER, s("pl"), "u", FD, r=.007)
    for a, c in [(.0008, .07), (DG - .07, DG - .0008), (m - .05, m + .05)] + [q for p in ws for q in ((p[0] - .075, p[0]), (p[1], p[1] + .075))]: T(b, a, c, 1.233, WH - .148, w0 + .004, w1 - .002, TIMBER, s("st", a), "v", FD, r=.006)
    for a, c in ws: [T(b, a, c, z, z + .08, w0 + .006, w1 - .002, TIMBER, s("tr", a, z), "u", FD, r=.005) for z in (1.42, 2.40)]; wsash(b, FD, a, c, 1.50, 2.40, 1, 3, s("ws", a), P_CREAM, w0=-.110, w1=-.060, sill=False)
    spans = [(0, ws[0][0]), (ws[0][1], ws[1][0]), (ws[1][1], DG)]; n0 = 13; e = (WH - 1.128) / n0; lv = [1.128 + k * e for k in range(n0 + 1)]; ks = [k for k in range(n0 + 1) if lv[k] >= 1.499][0]; ke = [k for k in range(n0 + 1) if lv[k] <= 2.401][-1]
    lap_boards(b, FD, .0008, DG - .0008, lv[0], lv[ks], s("l0"), ks, w=-.014, t=.022, nails=(.04, m, DG - .04)); lap_boards(b, FD, .0008, DG - .0008, lv[ke], lv[-1] - .004, s("l2"), n0 - ke, w=-.014, t=.022, nails=(.04, m, DG - .04)); [lap_boards(b, FD, a + .0008, c - .0008, lv[ks], lv[ke], s("l1", a), ke - ks, w=-.014, t=.022) for a, c in spans]
    for a, c in ws:
        for q, g in (((a - .05, c + .05, 1.455, lv[ks] + .012), "u"), ((a - .05, c + .05, lv[ke] - .012, 2.445), "u"), ((a - .05, a + .006, lv[ks] - .01, lv[ke] + .01), "v"), ((c - .006, c + .05, lv[ks] - .01, lv[ke] + .01), "v")): T(b, *q, -.060, .020 if g == "v" else .030, P_CREAM, s("tm", *q[:1], q[2]), g, FD, r=.005, checks=0)
    for c, th in (((2.0325, .0785), math.radians(67.5)), ((.0785, 2.0325), math.radians(22.5))):
        d = np.array([math.cos(th), math.sin(th), 0]); tim(b, (WH - 1.12, .205, .215), (*c, (WH + 1.12) / 2), np.stack([(0, 0, 1.), np.cross(d, (0, 0, 1.)), d], 1), TIMBER, s("po", th), r=.012, wear=.007, checks=3, step=.35, grime=.5)
        q = Buf(); zz = zsplit(-1.80, 1.12, .26, .38, s("qh", th)); [hew(q, (.36 if j % 2 else .31, .31 if j % 2 else .36, z1 - z0 - .004), (*c, (z0 + z1) / 2), np.stack([np.cross(d, (0, 0, 1.)), d, (0, 0, 1.)], 1), LIME, s("q", th, j), r=.020, amp=.006, chips=.016, moss=.12, wet=.08) for j, (z0, z1) in enumerate(zip(zz[:-1], zz[1:]))]; q.deform(lambda V_: V_ + np.outer(np.clip(.9 - V_[:, 2], 0, 3) * .10, n)); b.merge(q)
    ctx.hull(FD, 0, DG, 1.1, 3., -TW, 0); ctx.hulls.append([tuple(O + FD[1] @ np.array([u, z, w])) for u in (0, DG) for z, w in ((1.12, 0), (1.12, -.36), (-1.8, -.36), (-1.8, .35))])
    return done(ctx, module=(2., 2., 3.), pivot="grid point of the outer corner that is cut off, floor level", connections=[("side_x", (2., 0, 0), (1, 0, 0)), ("side_y", (0, 2., 0), (0, 1, 0)), edge("foot", (1, 1, 0)), edge("head", (1, 1, 3.))], view=dict(az=-78, ground_z=-1.4), close=dict(at=(1.2, .8, 1.35), az=-78, pitch=5, dist=2.8), notes="Diagonal wall over one grid square for the downhill corner of a house: a stone bastion that goes 1.80 m below the floor and leans inwards as it rises, weatherboards above with two narrow lights. Meets the same walls as AngledCorner_Wall; floor of the cut square: AngledCorner_Floor.")
