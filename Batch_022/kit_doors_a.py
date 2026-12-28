"""ORRA-0541 to 0547: doors, hatch and door frames for narrow bays (V2). Openings are the narrow ones of the town houses in Batch_005 and Batch_019."""
from kit_openings import *

# ---------------------------------------------------------------- 0541 plank door on a turning post, 1.12 x 2.20 m, opens inwards
PDW, PDH = 1.12, 2.20; PDX, PDY = -.486, .212; PDL, PDZ = 1.009, 2.062                       # post axis, leaf length from the axis, height of the leaf
SPK = dict(u0=.392, u1=.620, v0=1.50, v1=1.690)            # speak hole in the leaf
def pivot_frame(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); a = PDW / 2 - PLAY; H = PDH - PLAY
    stone_sill(b, PDW - .012, s("sill")); f = wf(.120)
    for q in (-1, 1): T(b, *sorted((q * a, q * (a - .058))), .001, H - .128, -.042, 0, TIMBER, s("st", q), "v", f, r=.007, wear=.004, fix=(.35, 1.05, 1.75)); [nail(b, P3(f, q * (a - .030), z, -.001), f[1][:, 2], .011, 5) for z in (.35, 1.05, 1.75)]
    T(b, -a, a, H - .128, H, -.0415, .0005, TIMBER, s("sh"), "u", f, r=.007, wear=.004); T(b, -a, a, H - .092, H, -.170, -.0445, TIMBER, s("hb"), "u", f, r=.008, wear=.004)                     # stop at the head and the beam that holds the upper pin
    packing(b, PDW, PDH, .166, .284, s("pk")); y = PDY; boss(b, [(0, .005), (.042, .005), (.050, .001), (.050, -.004)], (PDX, y, 0), (0, 0, 1), 16, IRON, 3); ring(b, (PDX, y, H - .0935), .030, .006, (0, 0, 1), IRON, 4, 14, 5); [bolt(b, (PDX + d, y - .010, H - .092), (0, 0, -1), .008, 5) for d in (.075, .115)]; bx(b, FR, PDX - .02, PDX + .135, H - .0955, H - .0915, -y - .020, -y + .040, IRON, 6, r=.001, grime=.7)
    bx(b, FR, .5312, .5372, .985, 1.105, -.262, -.180, IRON, 7, "v", r=.001, grime=.8); bx(b, f, -a + .057, a - .057, -.004, .0245, -.022, -.016, IRON, 8, r=.001, grime=.7); footed(b); door_hulls(ctx, a, a - .058, .120, .290, H, .128)
    return done(ctx, module=None, pivot=DPIV, connections=[("hinge", (PDX, PDY, .006), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60), close=dict(at=(0, .1, 1.05), az=-62, pitch=8, dist=2.0), notes="For an opening of 1.12 x 2.20 m. No side posts: only stops, a head beam with the upper socket and a stone sill with the lower one. The leaf turns on its own post, stands in the inner half of the wall and leaves 0.93 m of clear width; ORRA-0041 leaves 0.89 m.")
def pivot_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); H = PDZ; t = .036; f = wf(-.040); g = back(f, t); W_ = PDL
    lathe(b, [(0, .010), (.040, .010), (.044, .016), (.044, H - .006), (.040, H), (0, H)], n=16, mat=P_DEEP, seed=s("post") % 999, along=True, grime=.5); rod(b, (0, 0, -.004), (0, 0, .014), .015, IRON, 3, 10); rod(b, (0, 0, H - .004), (0, 0, H + .030), .015, IRON, 4, 10)
    for z in (.035, 1.02, H - .085): lathe(b, [(.0435, 0), (.047, .002), (.047, .046), (.0435, .048)], (0, 0, z), n=16, mat=IRON, seed=5, grime=.7)
    q = SPK; X = [.028, .3905, .6215, W_]; R_ = [(0, 1, .010, H), (1, 2, .010, q["v0"] - .001), (1, 2, q["v1"] + .001, H), (2, 3, .010, H)]; [bx(b, f, x - .009, x + (.009 if (a, x) != (.014, X[2]) else .009), a, c, -t * .62, -t * .38, P_DEEP, 9, "v", r=0) for x in X[1:3] for a, c in ((.014, q["v0"] - .002), (q["v1"] + .002, H - .004))]
    for k, (i, j, z0, z1) in enumerate(R_): T(b, X[i] + .001, X[j] - .001, z0, z1 - .002 * (k % 2), -t, .001 * (k % 2), P_DEEP, s("p", k), "v", f, r=.005, wear=.003, step=.3)
    for k, (z, h) in enumerate(((.235, .105), (1.235, .095), (1.905, .095))): T(b, .050, W_ - .030, z - h / 2, z + h / 2, -t - .030, -t + .002, P_DEEP, s("l", k), "u", f, r=.012, wear=.004); [dnail(b, P3(f, u, z + d, .000), f[1][:, 2], .0085, 3) for u, d in ((.09, .02), (.21, -.02), (.33, .02), (.45, -.02), (.56, .02), (.70, -.02), (.82, .02), (.94, -.02))]
    ts(b, P3(f, .085, .300, -t - .014), P3(f, W_ - .075, 1.180, -t - .014), .026, .090, P_DEEP, s("br"), up=(0, 0, 1), checks=0, r=.008)      # brace, foot at the post
    e = .026; [T(b, *r_, w0, w1, P_DEEP, s("fr", k), gr, f, r=.005) for k, (r_, gr) in enumerate((((q["u0"] - e, q["u1"] + e, q["v1"], q["v1"] + e), "u"), ((q["u0"] - e, q["u1"] + e, q["v0"] - e, q["v0"]), "u"), ((q["u0"] - e, q["u0"], q["v0"], q["v1"]), "v"), ((q["u1"], q["u1"] + e, q["v0"], q["v1"]), "v"))) for w0, w1 in ((-.002, .014),)]
    [rod(b, P3(f, u, q["v0"] - .012, -.012), P3(f, u, q["v1"] + .012, -.012), .0065, IRON, 6, 8) for u in np.linspace(q["u0"], q["u1"], 5)[1:-1]]      # iron bars in the hole
    for z0, z1 in ((q["v0"] - .040, q["v0"] - .012), (q["v1"] + .012, q["v1"] + .040)): T(b, q["u0"] - .03, W_ - .040, z0, z1, -t - .024, -t + .002, P_DEEP, s("rl", z0), "u", f, r=.004)
    for z0, z1 in ((q["v0"] - .024, q["v0"] - .006), (q["v1"] + .006, q["v1"] + .024)): T(b, q["u0"] - .03, W_ - .040, z0, z1, -t - .034, -t - .0225, P_DEEP, s("rk", z0), "u", f, r=.003)      # lips that hold the slide
    T(b, .560, W_ - .006, 1.025, 1.068, -t - .030, -t - .008, TIMBER, s("lb"), "u", f, r=.005); [bx(b, f, u, u + .022, 1.015, 1.078, -t - .038, -t + .002, IRON, 7, "v", r=.002, grime=.8) for u in (.62, .87)]; rod(b, P3(f, .745, 1.047, -t - .028), P3(f, .745, 1.047, -t - .060), .009, TIMBER, 8, 8)      # wooden sliding bolt of the room side
    drop_ring(b, f, W_ - .125, 1.050, .001, 5); lock_plate(b, f, W_ - .085, .900, .001, 6); footed(b, .5, .5); ctx.hbox(0, W_, -.042, .030, .012, H); ctx.hbox(-.044, .044, -.044, .044, .012, H)
    return done(ctx, module=None, pivot="axis of the turning post at floor level; the leaf runs along +X when closed", connections=[("hinge", (0, 0, 0), (0, 0, 1)), ("slide", (q["u0"] - .012, .0, q["v0"] - .010), (1, 0, 0))], view=dict(az=-60), close=dict(at=(.52, -.04, 1.45), az=-65, pitch=6, dist=1.5), notes="Three broad planks on a round post with iron pins. Opens inwards, into the house, by up to 105 degrees about Z. Speak hole with bars.")
def speak_slide(seed):
    ctx = Ctx(seed); b = ctx.b; f = wf(.0); H = SPK["v1"] - SPK["v0"] + .020; W_ = SPK["u1"] - SPK["u0"] + .024; T(b, 0, W_, .0008, H - .0008, -.0205, -.0010 - .0015, P_DEEP, key_seed(seed, "p"), "u", f, r=.003); lathe(b, [(0, 0), (.007, 0), (.006, .010), (.012, .018), (.012, .024), (0, .027)], P3(f, W_ * .5, H / 2, -.0195), (0, 1, 0), 10, BRASS, 4); ctx.hbox(0, W_, .0025, .021, 0, H)
    return done(ctx, module=None, pivot="lower left corner, front of the board", connections=[("slide", (0, 0, 0), (1, 0, 0))], view=dict(az=60, ground_z=-1.4, pad=1.5), close=dict(at=(W_ / 2, 0, H / 2), az=60, pitch=10, dist=.6), notes="Slide of the speak hole, on the room side. Moves 0.27 m along +X of the leaf to open.")

# ---------------------------------------------------------------- 0542 unequal pair in riveted iron, 1.70 x 2.18 m, opens outwards
IWW, IWH = 1.70, 2.18; IWA, IWT = IWW / 2 - PLAY, IWH - PLAY; IWF = .052; IWI = IWA - IWF; IWX = IWI - .003; IWB = .985; IWN = 2 * IWX - IWB - .006      # inner half width, hinge x, width of the two leaves
def iron_frame(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = wf(SET); a, H, w = IWA, IWT, IWF
    for q in (-1, 1):                                      # channel jambs: web against the wall, two flanges
        u = lambda c, d: sorted((q * c, q * d)); bx(b, f, *u(a, a - .008), 0, H, -.100, 0, GIRON, s("w", q), "v", r=.002); bx(b, f, *u(a - .008, a - w), 0, H - .008, -.0085, .0005, GIRON, s("f", q), "v", r=.002); bx(b, f, *u(a - .008, a - w + .014), 0, H - .008, -.1005, -.0925, GIRON, s("g", q), "v", r=.002)
        rivets(b, [P3(f, q * (a - .026), z, .0005) for z in np.arange(.10, H - .05, .155)], f[1][:, 2], .0085, 3)
        for z in (.30, 1.09, 1.86): bx(b, f, *u(a - .006, a - w - .001), z - .050, z - .032, -.006, .010, GIRON, s("lug", z), r=.002); rod(b, P3(f, q * IWX, z - .050, .010), P3(f, q * IWX, z + .036, .010), .0075, IRON, 4, 8, grime=.7)
    bx(b, f, -a + .0076, a - .0076, H - .008, H - .0006, -.0994, -.0006, GIRON, s("hw"), r=.002); bx(b, f, -a + .008, a - .008, H - w, H - .008, -.0083, .0003, GIRON, s("hf"), r=.002); rivets(b, [P3(f, x, H - .026, .0003) for x in np.linspace(-a + .10, a - .10, 10)], f[1][:, 2], .0085, 4); bx(b, f, -a + .008, a - .008, H - w + .014, H - .008, -.1003, -.0923, GIRON, s("hg"), r=.002)
    packing(b, IWW, IWH, .166, .203, s("pk")); stone_sill(b, IWW - .012, s("sill")); bx(b, FR, -a + .010, a - .010, -.0015, .003, -.178, -.138, IRON, 8, r=.001, grime=.8); [bx(b, f, *q, -.0525, -.0445, GIRON, s("sp", k), g, r=.0015, grime=.7) for k, (q, g) in enumerate((((-a + .0085, -a + w + .012, .003, H - .0085), "v"), ((a - w - .012, a - .0085, .003, H - .0085), "v"), ((-a + w + .012, a - w - .012, .002, .030), "u"), ((-a + w + .012, a - w - .012, H - w - .012, H - .0085), "u")))]; cx = IWX - IWN - .003; boss(b, [(0, .0045), (.014, .0045), (.016, .003)], (cx + .060, .137, 0), (0, 0, 1), 10, IRON, 5); footed(b, .5, .4)
    door_hulls(ctx, a, IWI, SET, SET + .100, H, IWF); return done(ctx, module=None, pivot=DPIV, connections=[("hinge_left", (-IWX, SET - .010, .010), (0, 0, 1)), ("hinge_right", (IWX, SET - .010, .010), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60), close=dict(at=(-.6, .1, 1.7), az=-58, pitch=4, dist=1.5), notes="Rolled-iron frame for an opening of 1.70 x 2.18 m, 52 mm wide in front: ORRA-0042 needs 85 mm of timber.")
def _iron_leaf(seed, sg, WD):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); H = IWT - IWF - .012; f = (np.array([0, .010, 0.]), FR[1]); u = lambda a, c: sorted((sg * a, sg * c)); e = .004; aw = .062; t = .040
    rim = [(*u(e, e + aw), .010, H, "v"), (*u(WD - aw, WD), .010, H, "v"), (*u(e + aw, WD - aw), .010, .010 + aw + .02, "u"), (*u(e + aw, WD - aw), H - aw, H, "u")]      # edge frame of angle iron, bolted through the boards
    rows = [1.02]
    for k, (a, c, z0, z1, g) in enumerate(rim): plate(b, f, a, c, z0, z1, .0005 * (k < 2), .006, s("r", k), rv=.115, r=.0085, both=False)
    a, c = u(e + aw, WD - aw); [plate(b, f, a, c, z - .032, z + .032, .0, .006, s("m", z), rv=.115, r=.0085) for z in rows]
    for k, (x0, x1) in enumerate((u(e, e + .006), u(WD - .006, WD))): bx(b, f, x0, x1, .0105, H - .0005, -t, -.0055, GIRON, s("e", k), "v", r=.001)
    bx(b, f, *u(e + .006, WD - .006), .0105, .0165, -t, -.0062, GIRON, 3, r=.001); bx(b, f, *u(e + .006, WD - .006), H - .0065, H - .0005, -t, -.0062, GIRON, 4, r=.001)
    A0, A1 = u(e + .0065, WD - .0065); mid = (A0 + A1) / 2; Z0, Z1 = .017, H - .007; bw = .092; c_ = math.sqrt(.5); core_sheet(b, f, A0 + .001, A1 - .001, Z0 + .001, Z1 - .001, -.0190, TIMBER)
    for side, (p0, p1, sl) in enumerate(((A0, mid, 1), (mid, A1, -1)) if WD > .7 else ((A0, A1, sg),)):      # herringbone boarding rising to the middle
        box_ = np.array([(p0 + .001, Z0), (p1 - .001, Z0), (p1 - .001, Z1), (p0 + .001, Z1)]); n = np.array([-sl * c_, c_]); d = box_ @ n
        for k in range(int((d.max() - d.min()) / bw) + 1):
            p = clip_poly(clip_poly(box_, n, d.min() + bw * (k + 1) - .0012), -n, -(d.min() + bw * k + .0012))
            if p is None or poly_area(p) < 4e-4: continue
            r = np.random.default_rng(s("h", side, k)); prism(b, p, (f[0] + f[1][:, 2] * (-.0068 + r.uniform(-.0012, .0012)), f[1]), .026, P_DEEP if WD > 9 else TIMBER, s("h", side, k), math.radians(-45 * sl), grime=r.uniform(.3, .6))
    plate(b, f, *u(e + aw + .010, WD - aw - .010), .105, .335, -.0035, .003, s("kick"), rv=None)      # kicking plate
    [rivets(b, [P3(f, x, z, -.0035) for x in np.linspace(*u(e + aw + .035, WD - aw - .035), 6 if WD > .7 else 3)], f[1][:, 2], .0075, 5) for z in (.125, .315)]
    for z in (.30, 1.09, 1.86): bx(b, f, *u(-.002, .150), z - .024, z + .024, .0002, .0052, GIRON, s("hi", z), r=.0015); lathe(b, [(.0085, -.027), (.0135, -.026), (.0135, .026), (.0085, .027)], (0, 0, z), n=10, mat=GIRON, seed=5, grime=.6); [bolt(b, P3(f, sg * x, z, .0052), f[1][:, 2], .0080, 6, GIRON) for x in (.050, .085, .125)]
    x = WD - aw / 2
    if sg > 0: lever(b, f, x, 1.020, .0065, -1, 5); lever(b, back(f, t), -x, 1.02, .0, 1, 6); bx(b, f, WD - .010, WD + .030, .012, H - .002, .0008, .0060, GIRON, 7, "v", r=.001)
    else:
        g = back(f, t); [bx(b, g, x - .014, x + .014, z, z + .050, -.001, .022, IRON, 6, "v", r=.002, grime=.7) for z in (.10, .30, H - .16, H - .36)]; [rod(b, P3(g, x, z0, .012), P3(g, x, z1, .012), .007, IRON, 7, 8) for z0, z1 in ((.025, .42), (H - .42, H - .017))]; [boss(b, [(0, .014), (.011, .012), (.012, .004), (.006, 0)], P3(g, x, z, .018), g[1][:, 2], 10, BRASS, 8) for z in (.40, H - .40)]      # two bolts hold the narrow leaf
    footed(b, .5, .45); ctx.hbox(*u(0, WD), .008, .052, .010, H); return done(ctx, module=None, pivot="hinge axis, 10 mm above the floor", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60), close=dict(at=(sg * WD * .55, 0, 1.0), az=-64, pitch=6, dist=1.6), notes=("Wide leaf for every day, left seen from the street, with lever and cover strip; opens first. " if sg > 0 else "Narrow leaf for goods, bolted at head and foot on the room side. ") + "Opens outwards by up to 110 degrees.")
iron_wide, iron_narrow = (lambda seed: _iron_leaf(seed, 1, IWB)), (lambda seed: _iron_leaf(seed, -1, IWN))

# ---------------------------------------------------------------- 0543 slim pair of half-glazed leaves under a segment arch, 1.15 x 2.45 m, rise 0.20, opens inwards
FDW, FDH, FDR = 1.15, 2.45, .20; FDF = .055; FDA = off_arc(FDW, FDH, FDR, PLAY); FDI = FDA[0] - FDF; FDX = FDI - .003; FDY = SET + .098; FDT = .042
_fdt = off_arc(FDW, FDH, FDR, PLAY + FDF + .005); FTOP = arc_fn(_fdt[0], _fdt[1] - _fdt[2], _fdt[2])                                     # upper edge of the leaves
def french_frame(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = wf(SET); a, H, r_ = FDA; jambs(b, f, a, H, FDF, .105, P_DEEP, seed, r_); i_ = off_arc(FDW, FDH, FDR, PLAY + FDF); rebate(b, f, i_[0], i_[1], -.044, -.006, P_DEEP, s("rb"), i_[2])      # stops on the street side
    stone_sill(b, FDW - .012, s("sill")); T(b, -i_[0] - .002, i_[0] + .002, -.004, .022, -.044, .020, TIMBER, s("th"), "u", f, r=.007, wear=.005); packing(b, FDW, FDH, .166, SET + .098, s("pk"), FDR)
    footed(b); door_hulls(ctx, a, FDI, SET, SET + .105, H - r_, .002); ctx.hulls.append([tuple(P3(f, *p, w)) for p in arch_pts(a, H - r_, r_, 0, 9).tolist() + [[-a, H - r_ - .055], [a, H - r_ - .055]] for w in (0, -.105)])
    return done(ctx, module=None, pivot=DPIV, connections=[("hinge_left", (-FDX, FDY, 0), (0, 0, 1)), ("hinge_right", (FDX, FDY, 0), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60), close=dict(at=(0, .1, 1.7), az=-62, pitch=4, dist=1.9), notes="Frame for a segment-arched opening of 1.15 x 2.45 m, rise 0.20 m, as in the narrow merchant house and the narrow apartments. No transom: the leaves follow the arch.")
def _french(seed, sg):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = LB(FDT); t = FDT; W_ = FDX - .0015; top = lambda q: FTOP(-FDX + abs(q)); u = lambda a, c: sorted((sg * a, sg * c)); st = .078; z0 = .016
    e = .003
    for k, (a, c) in enumerate(((e, e + st), (W_ - st, W_))): cut_planks(b, f, *u(a, c), z0, top, -t, 0, s("s", k), 1, 2, mat=P_DEEP, checks=0, groove=0)
    a0, a1 = u(e + st, W_ - st); xs = np.linspace(a0, a1, 9); rt = .082; strip(b, f, [(x, top(x)) for x in xs], [(x, top(x) - rt) for x in xs], t - .003, P_DEEP, s("rt"), -.0015)
    for k, (c, d) in enumerate(((z0, .185), (.690, .790))): T(b, a0 - .008, a1 + .008, c, d, -t + .0015, -.0015, P_DEEP, s("r", k), "u", f)
    for g, q in ((f, 1), (back(f, t), -1)): c0, c1 = sorted((q * a0, q * a1)); panel(b, g, c0 - .004, c1 + .004, .181, .694, -.013, P_DEEP, s("p", q), bev=.045, rise=.009, depth=.006); mould(b, g, c0, c1, .185, .690, -.008, P_DEEP, s("m", q), .012)
    lites(b, f, np.linspace(a0, a1, 3), np.linspace(.790, 2.30, 6), 0, t, P_DEEP, s("l"), .020, lambda q: top(q) - rt)
    T(b, *u(.026, W_ - .004 if sg > 0 else W_ + .005), .030, .078, -.002, .026, P_DEEP, s("wb"), "u", f, r=.011, wear=.005)      # weather board
    knuckles(b, (.22, 1.12, 1.98), 3, h=.062, r=.0075, sg=sg, y=-.006)
    if sg > 0:
        g = back(f, t); x = W_ - .034; knob(b, f, x, .985, 0, 5); flat(b, f, rect(x - .017, x + .017, .860, .935), .003, .003, BRASS, 6); rod(b, P3(g, -x, .06, .012), P3(g, -x, top(W_ - .03) - .03, .012), .0065, BRASS, 7, 8); [lathe(b, [(.012, 0), (.012, .020)], P3(g, -x, z, .012) - (0, 0, .01), (0, 0, 1), 10, BRASS, 8) for z in (.12, .60, 1.30, 1.95)]; [bx(b, g, -x - .014, -x + .014, z - .006, z + .006, -.001, .012, BRASS, 9, r=.001) for z in (.12, .60, 1.30, 1.95)]; sweep(b, [P3(g, -x, 1.02, .014), P3(g, -x, 1.02, .034), P3(g, -x + .055, 1.012, .042), P3(g, -x + .105, 1.0, .040)], .014, .011, f[1][:, 1], BRASS, 10, .4, bevel=.3)      # turning rod bolt inside
    else: cut_planks(b, f, *u(W_ - .022, W_ + .020), .0795, lambda q: top(min(abs(q), W_)) - .010, -.001, .012, s("cv"), 1, 2, mat=P_DEEP, checks=0, groove=0)      # cover strip on the leaf that opens second
    footed(b, .4, .5); ctx.hbox(*u(0, W_), -.048, -.006, z0, top(W_ if sg else 0)); return done(ctx, module=None, pivot="hinge axis at floor level, on the room side; modelled closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-62), close=dict(at=(sg * W_ * .5, -.03, 1.25), az=-64, pitch=6, dist=1.5), notes=("Left leaf seen from the street, with knob and rod bolt; opens first. " if sg > 0 else "Right leaf with the cover strip; opens second. ") + "Ten small panes. Opens inwards by up to 100 degrees.")
french_left, french_right = (lambda seed: _french(seed, 1)), (lambda seed: _french(seed, -1))

# ---------------------------------------------------------------- 0544 single hatch flush with the paving, 0.90 x 0.90 m clear
FHC, FHO = .90, 1.20; FHY = FHC / 2 - .006; FHP = (.200, -.092); FHL = .477; FHX = -.405; FHA = 75.5                  # clear width, outer stone ring, hinge y, pivot of the prop (y, z), length of the prop
def flush_frame(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); h = FHC / 2; o = FHO / 2
    for k, (x0, x1, y0, y1) in enumerate(((-o, o, -o, -h - .010), (-o, o, h + .010, o), (-o, -h - .010, -h - .008, h + .008), (h + .010, o, -h - .008, h + .008))): hew(b, (x1 - x0 - .003, y1 - y0 - .003, .16), ((x0 + x1) / 2, (y0 + y1) / 2, -.081), I3, LIME, s("rim", k), r=.010, chips=.012, amp=.003, wet=.12, moss=.12)
    for k, (p, q, n) in enumerate((((-h, -h), (h, -h), 0), ((h, -h), (h, h), 1), ((h, h), (-h, h), 2), ((-h, h), (-h, -h), 3))):      # angle-iron rim: upright leg and ledge the flap lies on
        R = rot("z", n * math.pi / 2); fr = (np.zeros(3), R @ np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1)); bx(b, fr, -h - .009 * (n % 2 == 0), h + .009 * (n % 2 == 0), -.075, .0005, h, h + .009, GIRON, s("a", k), r=.002, grime=.6); bx(b, fr, -h + (.0 if n % 2 == 0 else .030), h - (.0 if n % 2 == 0 else .030), -.056, -.048, h - .030, h + .001, GIRON, s("b", k), r=.002, grime=.7)
        for r_ in range(3):                                    # lining of the shaft
            xs = np.r_[-h - .10, np.sort(np.random.default_rng(s("x", k, r_)).uniform(-.12, .16, 1)), h + .0]; [hew(b, (c - a - .008, .12, .150), *((lambda P: (P, R @ np.eye(3)))(R @ np.array([(a + c) / 2, -h - .072, -.245 - .158 * r_]))), LIME, s("st", k, r_, a), r=.014, chips=.010, amp=.005, wet=.15, moss=.12, grime=.75) for a, c in zip(xs[:-1], xs[1:])]
    [bx(b, FL, x - .016, x + .016, FHY - .070, FHY + .012, -.057, -.0478, IRON, 3, r=.001) for x in (-.27, .27)]; [rod(b, (x - .030, FHY, .004), (x + .030, FHY, .004), .0065, IRON, 4, 8) for x in (-.27, .27)]
    for z in (-.22, -.47): sweep(b, [(-.17, -h - .012, z), (-.17, -h + .085, z), (-.155, -h + .10, z), (.155, -h + .10, z), (.17, -h + .085, z), (.17, -h - .012, z)], .018, .018, (0, 0, 1), IRON, 6, .8, bevel=.25)      # climbing irons
    bx(b, FL, -h - .014, -h - .003, FHP[0] - .038, FHP[0] + .038, -.128, -.0756, IRON, 9, r=.002, grime=.7); boss(b, [(0, .010), (.010, .008), (.013, 0)], (FHX + .008, *FHP), (1, 0, 0), 10, IRON, 7); rod(b, (-h - .006, *FHP), (FHX + .009, *FHP), .007, IRON, 8, 8); ctx.hbox(-o, o, -o, -h, -.62, 0); ctx.hbox(-o, o, h, o, -.62, 0); ctx.hbox(-o, -h, -h, h, -.62, 0); ctx.hbox(h, o, -h, h, -.62, 0)
    return done(ctx, module=None, pivot="middle of the hatch on the paving surface", connections=[("hinge", (0, FHY, .004), (1, 0, 0)), ("prop", (FHX, *FHP), (1, 0, 0)), ("paving", (0, 0, 0), (0, 0, 1))], view=dict(az=-56, eye=2.0, ground_z=-.64), close=dict(at=(0, .05, .05), az=-58, pitch=34, dist=1.9), notes="Needs a hole of 1.22 x 1.22 m in the paving. Stone rim, angle-iron ledge, stone-lined shaft 0.62 m deep with two climbing irons; the cellar below is not part of it. The ORRA-0044 hatch stands 0.22 to 0.62 m above the street, this one can be walked over.")
def flush_flap(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); h = FHC / 2 - .005; y1 = .0; y0 = -FHY - h + .001; f = (np.zeros(3), I3); xs = -h + np.r_[0, np.cumsum(split_len(2 * h, .14, .19, np.random.default_rng(seed)))]
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): T(b, a + .001, c - .001, y0, y1 - .012, -.046, -.004 + .0012 * (k % 2), TIMBER, s("p", k), "v", FL, r=.005, wear=.004, step=.2, grime=.65, moss=.06)
    core_sheet(b, FL, -h + .002, h - .002, y0 + .002, y1 - .014, -.022, TIMBER); [T(b, -h + .05, h - .05, y - .040, y + .040, -.072, -.044, TIMBER, s("l", y), "u", FL, r=.006) for y in (y0 + .16, y1 - .20)]
    for k, (q, e) in enumerate(((-h, .034), (h - .034, .034))): plate(b, FL, q, q + e, y0, y1 - .013, .0005, .006, s("e", k), rv=.10, r=.0075)
    for k, (c, d) in enumerate(((y0, y0 + .034), (y1 - .047, y1 - .013))): plate(b, FL, -h + .034, h - .034, c, d, .0005, .006, s("g", k), rv=.10, r=.0075)
    for x in (-.27, .27): plate(b, FL, x - .026, x + .026, y0 + .034, y1 - .047, .0008, .006, s("st", x), rv=.095, r=.0085); bx(b, FL, x - .026, x + .026, y1 - .047, y1 - .002, -.005, .0042, GIRON, 5, "v", r=.001); lathe(b, [(.0068, -.0245), (.0115, -.0240), (.0115, .0240), (.0068, .0245)], (x, 0, 0), (1, 0, 0), 10, GIRON, 6)
    c = np.array([0, y0 + .155]); prism(b, circ(c, .056, 18), (np.array([0, 0, .0006]), I3), .006, GIRON, 7); ring(b, (*c, .0050), .040, .0052, (0, 0, 1), BRASS, 8, 22, 6); bx(b, FL, c[0] - .010, c[0] + .010, c[1] + .030, c[1] + .050, .0, .0125, GIRON, 9, r=.002)
    bx(b, FL, FHX - .013, FHX + .013, y1 - .432, y1 - .4115, -.070, -.045, IRON, 10, r=.002); ctx.hbox(-h, h, y0, y1 - .012, -.046, .001)
    return done(ctx, module=None, pivot="hinge axis at the back edge; modelled closed, 4 mm above the paving", connections=[("hinge", (0, 0, 0), (1, 0, 0)), ("prop", (FHX, -.398, -.046), (1, 0, 0))], view=dict(az=-56, eye=1.7, ground_z=-.9), close=dict(at=(0, -.55, 0), az=-60, pitch=40, dist=1.2), notes="Iron-bound flap. Turn it about X by -78 degrees to open it; the prop then stands under it. Ring and rivets rise 10 mm at most.")
def flush_prop(seed):
    ctx = Ctx(seed); b = ctx.b; L_ = FHL; sweep(b, [(0, 0, 0), (0, L_ * .5, .0), (0, L_ - .03, 0)], .010, .024, (1, 0, 0), IRON, 3, .7, bevel=.2); lathe(b, [(.0085, -.007), (.017, -.006), (.017, .006), (.0085, .007)], (0, 0, 0), (1, 0, 0), 12, IRON, 4); sweep(b, [(0, L_ - .035, 0), (0, L_ - .010, .002), (0, L_ + .010, .012)], .010, np.array([.024, .018, .010]), (1, 0, 0), IRON, 5, .7); ctx.hbox(-.006, .006, -.015, L_ + .01, -.014, .016)
    return done(ctx, module=None, pivot="axis on the iron rim; modelled level, pointing to +Y", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-30, ground_z=-1.0, pad=1.3), close=dict(at=(0, L_ * .6, 0), az=-25, pitch=18, dist=.75), notes="Prop: 180 degrees about X = folded away under the closed flap, 75.5 degrees = holds the open flap.")

# ---------------------------------------------------------------- 0545 two telescoping sliding leaves, 1.80 x 2.20 m
TSW, TSH = 1.80, 2.20; TLW = .965; TSB, TSA = .062, .124; TSZ = 2.318; TLH = 2.262                 # opening, leaf width, distance of the inner and outer leaf from the wall, underside of the rails, leaf height
def tele_track(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); x0, x1 = -.985, 1.955; f = FR; T(b, x0 + .02, x1 - .02, TSZ - .010, TSZ + .125, 0, .030, TIMBER, s("bd"), "u", f, r=.006, wear=.004, fix=np.linspace(x0 + .2, x1 - .2, 6))
    for w in (TSB, TSA):                                    # two box rails with a slot below
        for k, (d0, d1, z0, z1) in enumerate(((-.023, .023, .044, .050), (-.023, -.018, 0, .044), (.018, .023, 0, .044), (-.018, -.007, .0005, .0055), (.007, .018, .0005, .0055))): bx(b, f, x0, x1, TSZ + z0, TSZ + z1, w + d0, w + d1, GIRON, s("r", w, k), r=.0012, grime=.55)
        for e in (x0 + .004, x1 - .012): bx(b, f, e, e + .008, TSZ + .001, TSZ + .044, w - .018, w + .018, GIRON, 5, "v", r=.001)
    for x in np.linspace(x0 + .10, x1 - .10, 6):          # brackets over both rails
        bx(b, f, x - .022, x + .022, TSZ + .010, TSZ + .120, .030, .0375, GIRON, s("bp", x), "v", r=.002); bx(b, f, x - .020, x + .020, TSZ + .0502, TSZ + .0585, .0375, TSA + .024, GIRON, s("ba", x), "w", r=.002); sweep(b, [P3(f, x, TSZ + .112, .037), P3(f, x, TSZ + .100, .070), P3(f, x, TSZ + .058, TSA + .012)], .012, .010, f[1][:, 0], GIRON, 6, .5); [bolt(b, P3(f, x, z, .0375), f[1][:, 2], .0075, 7, GIRON) for z in (TSZ + .027, TSZ + .0745)]; [bolt(b, P3(f, x, TSZ + .0585, w), (0, 0, 1), .0065, 8, GIRON) for w in (TSB, TSA)]
    z = TSZ + .125; prism(b, ccw([(.0, z), (.175, z - .022), (.175, z - .008), (.0, z + .022)]), sf(x1 + .025), x1 - x0 + .05, TIMBER, s("hd"), 0., grime=.6, moss=.12); b.U[-1] = b.U[-1][..., ::-1]; drape(b, frame((0, -.002, 0), (0, -1, 0)), x0 - .025, x1 + .025, z + .018, z + .085, .004, LEAD, 9, nu=17, nv=3, amp=.002); prism(b, ccw([(.0, z + .0225), (.182, z - .0075), (.182, z - .0035), (.0, z + .0265)]), sf(x1 + .032), x1 - x0 + .064, LEAD, s("hl"), 0., grime=.5)      # weather board with lead
    bx(b, f, TSW / 2 + .012, TSW / 2 + .060, .0, .052, .0900, .0960, GIRON, 9, "v", r=.002); bx(b, f, TSW / 2 + .006, TSW / 2 + .066, -.004, .006, .030, .150, GIRON, 10, "w", r=.002); hew(b, (.24, .20, .30), (TSW / 2 + .036, -.090, -.153), I3, LIME, s("gs"), r=.012, chips=.01, amp=.003, wet=.1, moss=.1)      # floor guide between the leaves
    ctx.hbox(x0, x1, -.18, 0, TSZ, TSZ + .15); return done(ctx, module=None, pivot=DPIV, connections=[("leaf_inner", (-.025, -TSB, 0), (1, 0, 0)), ("leaf_outer", (-.940, -TSA, 0), (1, 0, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=0.), close=dict(at=(.75, -.1, 2.25), az=-58, pitch=-6, dist=1.7), notes="Double box rail over an opening of 1.80 x 2.20 m. Both leaves run to the right and stand behind each other, so 1.05 m of free wall is enough; ORRA-0045 needs 2.2 m. The rail hangs 2.32 m above the floor. The guide stone reaches 0.30 m below the floor.")
def tele_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); W_, H, t = TLW, TLH, .038; f = wf(-t / 2); z0 = .014; st = .100; e = .001
    for k, (a, c) in enumerate(((0, st), (W_ - st, W_))): T(b, a + e, c - e, z0, H, -t, 0, P_DEEP, s("s", k), "v", f, wear=.004, r=.006)
    zr = ((z0, .165), (1.420, 1.520), (H - .110, H)); [T(b, st, W_ - st, a, c, -t + .0015, -.0015, P_DEEP, s("r", k), "u", f, wear=.003, r=.006) for k, (a, c) in enumerate(zr)]
    cut_planks(b, f, st - .004, W_ - st + .004, .161, lambda q: 1.424, -t + .009, -.009, s("p"), .105, .14, mat=P_DEEP, checks=0); core_sheet(b, f, st - .003, W_ - st + .003, .162, 1.423, -t / 2 + .002, P_DEEP)
    for p, q, d in (((st + .012, .185), (W_ - st - .012, 1.400), 0.),): ts(b, P3(f, *p, -.0045), P3(f, *q, -.0045), .013, .080, P_DEEP, s("br"), checks=0, r=.005, step=.4)
    lites(b, f, np.linspace(st, W_ - st, 5), np.array([1.520, 1.840, H - .110]), 0, t, P_DEEP, s("l"), .022)
    for x in (0, W_):                                        # riveted corner plates
        q = 1 if x == 0 else -1
        for z, r_ in ((z0, 1), (H, -1)): flat(b, f, [(x + q * .004, z + r_ * .004), (x + q * .185, z + r_ * .004), (x + q * .185, z + r_ * .050), (x + q * .050, z + r_ * .050)], .0045, .005, GIRON, 5); flat(b, f, [(x + q * .004, z + r_ * .004), (x + q * .050, z + r_ * .050), (x + q * .050, z + r_ * .185), (x + q * .004, z + r_ * .185)], .0045, .005, GIRON, 6); rivets(b, [P3(f, x + q * a_, z + r_ * c_, .0045) for a_, c_ in ((.027, .027), (.10, .027), (.160, .027), (.027, .10), (.027, .160))], f[1][:, 2], .0085, 7)
    for x in (.17, W_ - .17):                                # hangers: plate on the leaf edge, rod into the box rail, wheel inside it
        bx(b, f, x - .040, x + .040, H - .0005, H + .008, -t + .004, -.004, GIRON, 8, r=.001); rod(b, (x, 0, H + .004), (x, 0, TSZ + .022), .0060, IRON, 9, 8); lathe(b, [(0, -.0105), (.013, -.0105), (.0150, -.006), (.0150, .006), (.013, .0105), (0, .0105)], (x, 0, TSZ + .0210), (0, 1, 0), 14, IRON, 10)
    flat(b, f, rect(.028, .076, .900, 1.170), .0035, .004, BRASS, 11); bx(b, f, .061, .068, .925, 1.145, .003, .0150, BRASS, 12, "v", r=.002); [rivets(b, [P3(f, .044, z, .0035) for z in (.92, 1.035, 1.15)], f[1][:, 2], .007, 5)]      # low pull: the outer leaf has to pass over it
    footed(b, .5, .5); ctx.hbox(0, W_, -t / 2, t / 2, z0, H); return done(ctx, module=None, pivot="lower left corner on the middle plane of the leaf, floor level", connections=[("slide", (0, 0, 0), (1, 0, 0))], view=dict(az=-60), close=dict(at=(.45, 0, 1.6), az=-64, pitch=4, dist=1.9), notes="Use the mesh twice. Inner leaf: slides 0.965 m along +X. Outer leaf: slides 1.88 m along +X and takes the inner one along after half the way. Eight small panes, one diagonal brace.")

# ---------------------------------------------------------------- 0546 shouldered stone door frame for a 1.50 x 2.75 m arch, door place 1.12 x 2.20 m
SHW, SHH, SHR = 1.50, 2.75, .45; SHI, SHZ = .560, 2.200
def shoulder_portal(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); o = SHW / 2 - .006; P0 = -.018; D_ = .30; arc = arc_fn(SHW / 2, SHH - SHR, SHR, .006); K = dict(amp=.004, chips=.008, moss=.08); z1 = 2.030
    for q in (-1, 1):
        X = lambda a, c: sorted((q * a, q * c)); a, c = X(SHI, o); xm, wd = (a + c) / 2, c - a
        hew(b, (wd + .014, D_ - P0 + .010, .340), (xm, (D_ + P0 - .010) / 2, .168), I3, LIME, s("ba", q), r=.016, wet=.12, **K)      # base stone
        for k, (z0, zz) in enumerate(((.340, 1.300), (1.300, z1))): hew(b, (wd, D_ - P0, zz - z0 - .004), (xm, (D_ + P0) / 2, (z0 + zz) / 2), I3, LIME, s("sh", q, k), r=.010, **K)
        hew(b, (wd, D_ - .088, SHZ - z1 - .004), (xm, (D_ + .088) / 2, (z1 + SHZ) / 2), I3, LIME, s("be", q), r=.008, **K)
        t = np.linspace(0, math.pi / 2, 7); p = [(q * o, z1 + .002), (q * (SHI + .004), z1 + .002)] + [(q * (SHI - .165 * math.sin(e)), z1 + .118 * (1 - math.cos(e)) + .004) for e in t[1:]] + [(q * (SHI - .165), SHZ - .002), (q * o, SHZ - .002)]; stone(b, ccw(p), (np.array([0, P0, 0]), FR[1]), 0., .104, LIME, s("co", q), .030, rr=.010, dome=.004, amp=.003, chips=.006, tilt=.0, moss=.06)      # corbel: narrows only the front 9 cm
        ctx.hbox(a, c, P0, D_, 0, SHZ); ctx.hbox(*X(SHI - .165, SHI), P0, .088, SHZ - .10, SHZ)
    zl = 2.445; edge = [tuple(p) for p in under(arc, -o, o, 41)]; right = [p for p in edge if p[0] > 0 and p[1] < zl][::-1]; left = [p for p in edge if p[0] < 0 and p[1] < zl][::-1]; hx = max(p[0] for p in edge if p[1] >= zl)
    stone(b, ccw([(-o, SHZ + .002), (o, SHZ + .002)] + right + [(hx, zl), (-hx, zl)] + left), (np.array([0, P0 - .006, 0]), FR[1]), 0., D_ - P0 + .004, LIME, s("lin"), .045, rr=.012, dome=.005, amp=.004, chips=.010, tilt=0., moss=.08)      # lintel
    cr = [p for p in edge if p[1] >= zl + .006]; third = (cr[0][0] + (cr[-1][0] - cr[0][0]) / 3, cr[0][0] + 2 * (cr[-1][0] - cr[0][0]) / 3)
    for k, (a, c) in enumerate(((cr[0][0], third[0]), (third[0], third[1]), (third[1], cr[-1][0]))): pts = [(a + .002 * (k > 0), zl + .005), (c - .002 * (k < 2), zl + .005)] + [(x, arc(x)) for x in np.linspace(c - .002 * (k < 2), a + .002 * (k > 0), 9)]; pts = [p for i, p in enumerate(pts) if i == 0 or math.dist(p, pts[i - 1]) > 1e-4]; stone(b, ccw(pts), (np.array([0, .030, 0]), FR[1]), 0., .24, LIME, s("ty", k), .040, rr=.008, dome=.003, amp=.003, chips=.006, tilt=0., moss=.05)
    for k, e in enumerate(np.radians(np.linspace(24, 156, 7))):      # shell fan in low relief over the lintel
        d = np.array([math.cos(e), math.sin(e)]); L_ = next(q for q in np.arange(.60, .05, -.005) if (d * q)[1] + zl + .012 < arc((d * q)[0]) - .035); P = [P3(wf(.030), *(d * q + (0, zl + .012)), .002) for q in np.linspace(.045, L_, 8)]; loft_out(b, [[p + (np.r_[-d[1], 0, d[0]] * math.cos(h) * w_ + np.array([0, -1, 0]) * (math.sin(h) * .012 - .003)) for h in np.linspace(0, math.pi, 6)] for p, w_ in zip(P, np.linspace(.008, .024, 8))], LIME, s("fan", k), .45, shade=.5)
    boss(b, [(0, .022), (.020, .019), (.034, .010), (.040, -.004)], (0, .029, zl + .035), (0, -1, 0), 16, LIME, s("hub") % 99)
    packing(b, SHW, SHH, .050, .280, s("pk"), SHR, play=.006); footed(b, .5, .45); ctx.hbox(-hx, hx, P0, D_, SHZ, zl); ctx.hulls.append([(x, y, z) for x, z in [(o, SHZ), (-o, SHZ)] + edge[::5] for y in (0, .27)])
    return done(ctx, module=None, pivot=DPIV, connections=[("door", (0, 0, 0), (0, 1, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62), close=dict(at=(.35, 0, 2.2), az=-64, pitch=-2, dist=1.9), notes="Fills an arched opening of 1.50 x 2.75 m, rise 0.45 m, and leaves a door place of 1.12 x 2.20 m behind the shoulders, for ORRA-0041 or ORRA-0541. The shoulders narrow the way to 0.79 m only above 2.03 m. Square reveals, no splay: ORRA-0046 is splayed and 2.00 m wide.")

# ---------------------------------------------------------------- 0547 flat carved frame with a keel-shaped head for 1.12 x 2.20 m
def flat_carved(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = FR; x0, x1 = .552, .664; t = .026; hz = 2.186; mb, mr = P_DEEP, P_CREAM
    for q in (-1, 1):
        a, c = sorted((q * x0, q * x1)); T(b, a, c, .300, hz + .0, 0, t, mb, s("j", q), "v", f, r=.004, wear=.003, step=.25); T(b, *sorted((q * (x0 - .004), q * (x1 + .016))), .0, .302, 0, .042, mb, s("pl", q), "v", f, r=.008, wear=.005); T(b, *sorted((q * (x0 - .002), q * (x1 + .008))), .302, .324, 0, .036, mb, s("pm", q), "u", f, r=.007); xm = q * (x0 + x1) / 2
        z = np.linspace(.375, hz - .020, 61); wv = lambda y: .019 * np.sin((y - .375) * 2 * math.pi / .30); sweep(b, [P3(f, xm + q * wv(y), y, t + .001) for y in z], .010, .009, f[1][:, 2], mr, s("vi", q), .4, bevel=.3)      # running tendril with leaves
        for k in range(12):
            y = .375 + .15 * k + .075; g = q * (1 if k % 2 == 0 else -1)
            if y < hz - .10: relief_leaf(b, f, xm + g * .018, y, math.pi / 2 + g * .92, .060, .028, .010, mr, s("lf", q, k), t); relief_leaf(b, f, xm + g * .020, y + .012, math.pi / 2 - g * .22, .052, .022, .009, mr, s("lg", q, k), t)
        for e in (x0 + .007, x1 - .007): T(b, q * e - .005, q * e + .005, .330, hz - .002, t - .002, t + .008, mr, s("be", q, e), "v", f, r=.003, step=9.)
        T(b, *sorted((q * (x0 + .018), q * (x1 - .004))), .060, .245, .040, .049, mr, s("pf", q), "v", f, r=.004); relief_leaf(b, f, q * (x0 + x1 + .014) / 2, .085, math.pi / 2, .135, .062, .014, mb, s("pp", q), .049)
        ctx.hbox(a, c, -t - .01, 0, 0, hz)
    X = np.linspace(-x1 - .030, x1 + .030, 49); k_ = np.abs(X) / (x1 + .030); keel = hz + .150 + .055 * (1 - k_ ** 1.6) + .135 * np.exp(-(np.abs(X) / .115) ** 1.05); lens = .030 * np.cos(np.minimum(np.abs(X) / .50, 1) * math.pi / 2).clip(0) ** .8; m = hz + .098 + .034 * (1 - k_ ** 2)
    strip(b, f, np.c_[X, m - lens], np.c_[X, np.full(49, hz)], t, mb, s("h0"), t); strip(b, f, np.c_[X, keel], np.c_[X, m + lens], t, mb, s("h1"), t + .0004)      # pierced head: two boards with a long eye between them
    P = [P3(f, x, y - .006, t + .012) for x, y in zip(X, keel)]; sweep(b, P, .036, .014, f[1][:, 2], mr, s("cap"), .45, bevel=.2); sweep(b, [P3(f, x, y + .012, t + .001) for x, y in zip(X[3:-3], (m + lens)[3:-3])], .008, .008, f[1][:, 2], mr, s("e1"), .4); sweep(b, [P3(f, x, y - .012, t + .001) for x, y in zip(X[3:-3], (m - lens)[3:-3])], .008, .008, f[1][:, 2], mr, s("e2"), .4)
    mid = (m + lens + keel - .012) / 2; sl = np.gradient(mid, X)
    for q in (-1, 1):
        for i, x in enumerate((.115, .235, .355, .475, .595)): an = math.atan(float(np.interp(q * x, X, sl))); relief_leaf(b, f, q * x, float(np.interp(q * x, X, mid)), an + (math.pi if q > 0 else 0), .098, .034 - .003 * i, .012, mr, s("hl", q, i), t + .0004)
    relief_leaf(b, f, 0, hz + .170, math.pi / 2, .120, .050, .016, mr, s("top"), t + .0004); lathe(b, [(0, 0), (.020, .002), (.026, .014), (.014, .030), (.010, .040), (.017, .054), (.012, .070), (0, .078)], P3(f, 0, keel.max() - .004, .0275), (0, 0, 1), 12, mr, 5)
    [nail(b, P3(f, q * (x0 + .056), z, t), f[1][:, 2], .005, 3) for q in (-1, 1) for z in (.355, 2.150)]; footed(b, .4, .45); ctx.hbox(-x1, x1, -t - .01, 0, hz, hz + .24)
    return done(ctx, module=None, pivot=DPIV, connections=[("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-64), close=dict(at=(.30, 0, 2.22), az=-66, pitch=0, dist=1.35), notes="Flat boards nailed round an opening of 1.12 x 2.20 m in place of a stone surround: 11 cm wide and 4 cm deep, so it fits beside a neighbouring pilaster. ORRA-0047 is a deep moulded surround, 24 cm wide. Tendril and leaves in low relief, long eye-shaped piercing in the head.")
