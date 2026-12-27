"""V4 fronts under the arcade, first part: ORRA-1561 sailcloth merchant, 1562 provisions, 1563 baker's window, 1564 apothecary, 1565 tailor."""
from kit_front import *

# ---------------------------------------------------------------- 1561 sailcloth merchant: joinery in one wide stone arch, long bench behind the window
S4 = dict(set=.12, x0=.60, x1=1.50, zd=2.00, a=.50, c=3.50, z1=2.40, rise=.36)
def _asail(seed):
    ctx = Ctx(seed); b = ctx.b; g = Buf(); s = Sd(seed); m = P_BLUE; o = dict(type="opening", x0=S4["a"], x1=S4["c"], z0=0., z1=S4["z1"], arch=S4["rise"]); shell(ctx, L4, "rubble", [o], None, .34, [(.48, 3.52)]); surround(ctx, FR, o, "stone"); kerb(ctx, .50, 3.50, s("k"), n=3)
    f = wf(S4["set"]); xc, hw = 2.0, 1.5; zs = S4["z1"] - S4["rise"]; arch_ring(b, f, .496, 3.504, zs, S4["rise"] + .002, .072, -.12, 0, m, s("ar"), n=20, slim=.0); top = lambda u: arc_fn(hw, zs, S4["rise"], .072)(u - xc)
    for a, c in ((.496, .60), (3.40, 3.504)): T(b, a, c, .0, zs + .004, -.12, 0, m, s("po", a), "v", f, wear=.004)
    T(b, 1.50, 1.58, .0, zd := S4["zd"] + .07, -.12, 0, m, s("po", 2), "v", f, wear=.004); T(b, .595, 3.405, S4["zd"], zd, -.118, .014, m, s("tr"), "u", f, r=.008); stops(b, f, .60, 1.50, S4["zd"], m, s("sp"))
    U = lin(.748, 3.252, 8); q = Buf(); lites(q, f, U, [zd, S4["z1"]], -.008, .044, m, s("fan"), .022, top, PANE); split_to(q, b, g, {PANE})
    wins(b, g, f, 1.58, 3.40, .84, S4["zd"] + .002, m, s, 3, 1, (1 / 3, 2 / 3), low=.0, np_=3)
    r = np.random.default_rng(seed); boards(b, FL, 1.52, 3.46, .24, .86, .775, .812, "u", s("bn"), .14, .20); [T(b, x, x + .07, .0, .776, -.80, -.73, TIMBER, s("lg", x), "v") for x in (1.60, 3.30)]; T(b, 1.54, 3.42, .62, .775, -.815, -.79, TIMBER, s("ap"))
    n, mm = 26, 11; G_ = np.zeros((n, mm, 3))                 # sail lying over the bench, one edge hangs down in front of the window
    for i, u in enumerate(lin(1.66, 3.02, n)):
        for j, v in enumerate(lin(0, 1, mm)): G_[i, j] = (u + .03 * math.sin(5 * v + u * 3), .245 + .50 * v, .817 + .010 * abs(math.sin(u * 13 + 4 * v)) + .012 * math.sin(math.pi * v) * (1 + math.sin(u * 7)))
    cloth(b, G_, CANVAS, s("sl"), up=(0, 0, 1)); [bolt_of_cloth(b, (x, .52, .812 + h / 2), (r.uniform(-.02, .02), .04, 1), h, .072, mt, s("rl", x)) for x, h, mt in ((3.10, .80, YELLOW), (3.27, .92, CANVAS))]; bolt_of_cloth(b, (2.05, .66, .93), (1, .03, 0), .80, .085, CANVAS, s("r2")); tube(b, [(2.62 + .085 * math.cos(q) * (1 + .05 * q / 6), .50 + .085 * math.sin(q), .842 + .006 * q / 2) for q in lin(0, 5 * math.pi, 40)], .007, ROPE, 6, 5)
    footed(b); dhull(ctx, .60, 1.50, S4["zd"], 2.4, .12, .10); ctx.hbox(1.5, 3.5, .10, .30, 0, 2.4)
    return ctx, g, bay(L4, [("hinge", hinge_at(.60, 1.50, S4["set"]), (0, 0, 1)), ("arcade", (0, 0, 0), (0, -1, 0))], close=dict(at=(2.4, 0, 1.2), az=-64, pitch=7, dist=2.6), notes="Shop front of a sailcloth merchant under the arcade, 4.00 m: joinery in one flat stone arch, door on the left, three narrow lights over a long sewing bench. Door 0.87 m clear between the stop strips. Combine it with any V4 arcade slice.")
asail_front, asail_glass = front_mesh(_asail), glass_mesh(_asail)
asail_leaf = lambda seed: leafmesh(.60, 1.50, S4["zd"], P_BLUE, seed, note="Half-glazed leaf with a cross-braced lower half. Opens outwards by up to -100 degrees about Z.", low="cross", cols=2, rows=(.5,))
def _hungrolls(ctx, b, s, r):
    """Zero point under the ceiling beams; the rolls run along the walk."""
    for k, (y, z, L_, mt, rr) in enumerate(((-.17, -.24, 2.30, CANVAS, .085), (.02, -.25, 2.05, LINEN, .075), (.19, -.235, 2.42, CANVAS, .080))): bolt_of_cloth(b, (.03 * (k - 1), y, z), (1, .006 * (k - 1), 0), L_, rr, mt, s("r", k))
    for x in (-.72, .74):
        P = [(x, -.262, -.20), (x, -.245, -.295), (x, -.17, -.334), (x, .02, -.337), (x, .19, -.325), (x, .262, -.285), (x, .275, -.20), (x, .10, -.03), (x, .012, .0), (x, -.10, -.045)]; tube(b, P, .008, ROPE, 6, 5, closed=True); lathe(b, [(0, 0), (.030, 0), (.026, .010), (.010, .020), (0, .020)], (x, .012, .026), (0, 0, -1), 10, IRON, 6); ring(b, (x, .012, -.004), .016, .0045, (1, 0, 0), IRON, 7, 12, 5)
    ctx.hulls.append(core.box_hull(-1.2, 1.2, -.28, .28, -.34, -.14)); return dict(view=dict(az=-60, ground_z=-2.72), close=dict(at=(-.9, -.05, -.2), az=-140, pitch=-6, dist=1.5))
asail_rolls = goods(_hungrolls, "middle, underside of the ceiling beams (2.72 m)", "Three long rolls of sailcloth in rope loops under the arcade ceiling. Lowest point 2.38 m above the walk.")

# ---------------------------------------------------------------- 1562 provisions: open counter with a rail of hanging goods, passage with a wicket, boards that stack
P4 = dict(set=.10, a=.34, c=3.66, z1=2.46, x0=2.78, x1=3.58, cz=.94)
def _apantry(seed):
    ctx = Ctx(seed); b = ctx.b; g = Buf(); s = Sd(seed); m = P_DEEP; shell(ctx, L4, "plaster", [dict(type="opening", x0=P4["a"], x1=P4["c"], z0=0., z1=P4["z1"])], W_OCHRE, .40, [(.32, 3.68)]); kerb(ctx, .34, 3.66, s("k"), n=4); f = wf(P4["set"]); zh = P4["z1"]
    for a, c in ((.334, .43), (2.68, 2.78), (3.58, 3.666)): T(b, a, c, .0, zh + .006, -.16, 0, m, s("po", a), "v", f, wear=.004)
    T(b, .334, 3.666, 2.20, 2.30, -.158, .020, m, s("h1"), "u", f, r=.008); T(b, .334, 3.666, 2.39, zh + .006, -.158, .002, m, s("h2"), "u", f); X_ = lin(.43, 3.58, 8)
    [T(b, x - .020, x + .020, 2.30, 2.39, -.12, -.02, m, s("vt", k), "v", f) for k, x in enumerate(X_[1:-1])]; [crossbars(b, f, p + .06, q - .06, 2.295, 2.395, -.07, s("vb", k) % 99, 3, IRON, .006) for k, (p, q) in enumerate(zip(X_[:-1], X_[1:]))]
    z = P4["cz"]; stall(b, f, .43, 2.68, .0, z - .05, m, s("st"), 4, -.020, .080); boards(b, FL, .425, 2.685, .02, .56, z - .046, z, "u", s("ct"), .16, .22); T(b, .425, 2.685, z - .075, z + .012, .0, .028 + .0, TIMBER, s("ce"), "u", (W(0, 0, -.02), FR[1]), r=.010, wear=.006)
    T(b, .43, 2.68, z - .06, z - .046, -.14, -.02, m, s("cl"), "u", f)
    fr = np.random.default_rng(seed); rod(b, (.40, .235, 2.10), (2.71, .235, 2.10), .013, IRON, 5, 9); [bx(b, FR, x - .010, x + .010, 2.09, 2.21, -.245, -.225, IRON, 6, "v", r=.002) for x in (.95, 1.56, 2.16)]                                    # rail with onions, garlic, dried fish
    for k, x in enumerate((.60, .80, 1.10, 1.32, 1.76, 1.98, 2.32, 2.52)):
        kd = ("onion", "fish", "garlic", "pepper")[k % 4]; n = 9 if kd != "fish" else 0; tube(b, [(x, .235, 2.112), (x + .004, .222, 2.09), (x, .232, 1.98), (x + .004, .236, 1.62 if n else 1.86)], .0045, ROPE, 5, k); ring(b, (x, .235, 2.103), .018, .0042, (1, 0, 0), ROPE, 5, 12, 5)
        for i in range(n): q = i * 2.3; fruit(b, (x + .036 * math.cos(q), .235 + .036 * math.sin(q), 1.64 + .036 * i), .031 if kd != "garlic" else .026, kd, s("on", k, i), axis=(-.5 * math.cos(q), -.5 * math.sin(q), .9), n=9, stem=False)
        if not n: [fish(b, (x + d, .235 + .02 * j, 1.88 - .02 * j), (.06 * (j - 1), 0, -1), (0, -1, 0), .30, 3, s("fi", k, j)) for j, d in enumerate((-.045, 0, .045))]
    for k, (x0, x1, kd, r_, ly) in enumerate(((.50, .90, "apple", .040, 2), (.96, 1.36, "potato", .036, 2), (2.26, 2.62, "quince", .043, 1))): crate(b, x0, x1, .10, .42, z, .11, s("cr", k), 1); heap(b, x0 + .03, x1 - .03, .13, .39, z + .020, r_, kd, s("hp", k), ly, 8)
    for k, (x, h, mt, kd) in enumerate(((1.50, .20, CREAM, "crock"), (1.66, .26, GLAZE, "jar"), (1.82, .22, TERRA, "lidded"))): pot(b, (x, .36, z + .0003), h, .078, mt, 5 + k, kd, 14)
    lathe(b, [(0, 0), (.055, 0), (.050, .014), (.014, .022), (.012, .20), (0, .20)], (2.03, .24, z), n=14, mat=BRASS, seed=5); rod(b, (1.88, .24, z + .205), (2.18, .24, z + .205), .006, BRASS, 6, 8); [(lathe(b, [(0, 0), (.055, .002), (.075, .014), (.077, .016), (.055, .006), (0, .004)], (x, .24, z + .055), n=16, mat=BRASS, seed=7), [rod(b, (x + .07 * math.cos(q), .24 + .07 * math.sin(q), z + .070), (x, .24, z + .203), .0014, BRASS, 8, 5) for q in (0, 2.1, 4.2)]) for x in (1.895, 2.165)]          # scales
    footed(b); ctx.hbox(.334, 2.78, .02, .58, 0, z); ctx.hbox(.334, .43, .08, .28, 0, zh); ctx.hbox(2.68, 2.78, .08, .28, 0, zh); ctx.hbox(3.58, 3.666, .08, .28, 0, zh); ctx.hbox(.334, 3.666, .08, .28, 2.2, zh)
    return ctx, g, bay(L4, [("wicket", (P4["x1"] - .002, P4["set"] - .006, 0), (0, 0, 1)), ("shelves", (2.0, 0, 0), (0, 1, 0)), ("boards", (.47, .064, P4["cz"] + .02), (1, 0, 0)), ("arcade", (0, 0, 0), (0, -1, 0))], close=dict(at=(1.3, .1, 1.35), az=-62, pitch=8, dist=2.3), notes="Open front of a provisions store under the arcade, 4.00 m: long counter with a scale, a rail of onions, garlic, peppers and dried fish above it, passage of 0.80 m on the right. No glass; five loose boards close the counter at night.")
apantry_front = front_mesh(_apantry)
def apantry_wicket(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); WD = .80 - .010; f = LF; m = P_DEEP; u = leaf_uv(-1)
    for a, c in ((.004, .074), (WD - .070, WD)): T(b, *u(a, c), .06, .94, -.040, 0, m, s("s", a), "v", f)
    for a, c in ((.06, .15), (.86, .94)): T(b, *u(.070, WD - .066), a, c, -.038, -.002, m, s("r", a), "u", f)
    for k, x in enumerate(lin(.10, WD - .10, 6)): T(b, *u(x - .022, x + .022), .148, .862, -.030, -.012, m, s("b", k), "v", f)
    knuckles(b, (.22, .74), 3, sg=-1); lever(b, f, -(WD - .036), .80, 0, 1, 5); footed(b, .5, .4); ctx.hbox(-WD, 0, .006, .046, .06, .94)
    return done(ctx, module=None, pivot="hinge line at floor level, gate runs along -X when closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60), close=dict(at=(-.4, 0, .6), az=-60, pitch=10, dist=1.4), notes="Low slatted gate for the passage. Opens outwards by up to 100 degrees about Z.")
def apantry_board(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); W_, H = .444, 1.235; cut_planks(b, FR, -W_ / 2, W_ / 2, 0, lambda q: H, -.024, 0, s("p"), .13, .16, mat=P_DEEP, checks=0); core_sheet(b, FR, -W_ / 2 + .004, W_ / 2 - .004, .004, H - .004, -.012, P_DEEP)
    [T(b, -W_ / 2 + .03, W_ / 2 - .03, z - .04, z + .04, -.046, -.0235, P_DEEP, s("l", z)) for z in (.18, 1.05)]; [T(b, x - .012, x + .012, .55, .72, .0, .024, P_DEEP, s("g", x), "v") for x in (-.07, .07)]; ctx.hbox(-W_ / 2, W_ / 2, .0, .046, 0, H)
    return done(ctx, module=None, pivot="middle of the lower edge, front face", connections=[("groove", (0, 0, 0), (0, 0, 1))], view=dict(az=-62), close=dict(at=(0, 0, .7), az=-60, pitch=8, dist=1.5), notes="Night board for the counter of the provisions store, five side by side, 0.45 m apart, first middle at x = 0.655 m. By day they stand in the corner of the arcade.")
def apantry_shelves(seed):
    """Wall behind the counter, 1.60 m behind the wall face."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); y1 = 1.98; Z_ = (.02, .46, .90, 1.32, 1.74, 2.14); bx(b, FL, .02, 3.98, y1, y1 + .06, 0, 2.70, W_OCHRE, 5, r=0, grime=.4); shelves(b, .10, 3.90, 1.64, y1 - .002, Z_[1:], s, (.10, 1.04, 1.98, 2.92, 3.876)); r = np.random.default_rng(seed)
    for j, z in enumerate(Z_[1:]):
        for k in range(4):
            x0, x1 = .15 + .94 * k, 1.01 + .94 * k
            if (j + k) % 4 == 3: crate(b, x0 + .10, x1 - .08, 1.67, y1 - .03, z, .17, s("c", j, k), 2); heap(b, x0 + .13, x1 - .11, 1.70, y1 - .06, z + .10, .036, ("beet", "turnip", "carrot", "squash")[(j * 2 + k) % 3], s("h", j, k), 1, 8)
            else: shelf_pots(b, lin(x0 + .09, x1 - .09, 5), 1.81, z, s("p", j, k) % 9999, (.20, .32) if j < 3 else (.16, .24), rmax=.080, n=10)
    ctx.hulls.append(core.box_hull(.02, 3.98, 1.62, y1 + .06, 0, 2.7)); footed(b); return done(ctx, module=None, pivot="same origin as the front", connections=[("front", (0, 0, 0), (0, -1, 0))], view=dict(az=-68), close=dict(at=(1.5, 1.7, 1.4), az=-64, pitch=6, dist=2.4), notes="Goods wall seen behind the open counter: back wall with five shelves of jars and crates. Leave it out when you build a room behind the front.")

# ---------------------------------------------------------------- 1563 baker's window: glazed bread case that stands out into the walk on a stone bench
B4 = dict(a=.80, sill=.86, H=1.34, d=.46)
def _abaker(seed):
    """Origin: middle of the opening on the wall face, floor level."""
    ctx = Ctx(seed); b = ctx.b; g = Buf(); s = Sd(seed); m = P_CREAM; a, z0, d = B4["a"], B4["sill"], B4["d"]; z1 = z0 + B4["H"]
    hew(b, (2 * a + .34, d + .13, .13), (0, -(d - .05) / 2 + .015, z0 - .070), I3, LIME, s("sl"), r=.018, amp=.004, chips=.010, grime=.45); [hew(b, (.22, d - .06, .78), (q * (a - .10), -(d - .06) / 2 - .001, z0 - .135 - .39), I3, LIME, s("lg", q), r=.016, amp=.004, chips=.010, moss=.12, grime=.5) for q in (-1, 1)]
    bx(b, FR, -a - .02, a + .02, ZB, .06, .001, d + .02, LIME, s("ft"), hewn=True, r=.018, moss=.2, grime=.6); tiles(b, FR, -a + .012, a - .012, .065, z0 - .14, .030, .145, lambda i, j, n, k: GLAZE if j in (0, k - 1) else CREAM, s("tl"), bed=GRIT, bedt=.03)
    ff = (A([0, -d, 0]), FR[1]); X_ = (-a, -a / 3, a / 3, a); [T(b, x - .028, x + .028, z0 - .006, z1, -.056, 0, m, s("p", x), "v", ff, wear=.003) for x in (-a + .028, a - .028)]; T(b, -a, a, z1 - .001, z1 + .075, -.060, .010, m, s("h"), "u", ff); T(b, -a, a, z0 - .004, z0 + .046, -.075, .006, m, s("b"), "u", ff)
    [bx(b, ff, -a + .056, a - .056, z, z + .008, w - .003, w + .003, BRASS, 5, r=.001, grime=.4) for z in (z0 + .046, z1 - .009) for w in (-.008, -.030, -.052)]
    for q in (-1, 1):                                       # glazed cheeks
        fs = (A([q * (a - .004), 0, 0]), np.stack([(0, q * 1., 0), (0, 0, 1.), (q * 1., 0, 0)], 1)); u = sorted((-q * (d - .056), -q * .002)); glazed(b, g, fs, u[0], u[1], z0 + .0, z1, m, s("ck", q), 1, (.5,), .044, .055, .046, .044, w=0, tongue=False)
    cornice(b, -a - .02, a + .02, z1 + .074, d + .075, m, s("co") % 999, .085, COPPER); boards(b, FL, -a + .05, a - .05, -d + .07, .30, z0 - .004, z0 + .012, "u", s("fb"), .12, .16); [boards(b, FL, -a + .05, a - .05, -d + .15, .28, z - .018, z, "u", s("sh", z), .12, .16) for z in (z0 + .45, z0 + .87)]
    [T(b, x - .011, x + .011, z0 + .01, z0 + .87, -.278, -.255, TIMBER, s("up", x), "v") for x in (-a + .062, a - .062)]; [bx(b, FR, x - .008, x + .008, z - .034, z - .0185, -.255, d - .16, BRASS, 6, "w", r=.002) for x in (-a + .062, a - .062) for z in (z0 + .45, z0 + .87)]
    frame_ = [(-a - .001, -a + .05), (a - .05, a + .001)]; [T(b, *p, z0, z1 + .07, .0, .055, m, s("wj", k), "v", (W(0, 0, -.058), FR[1])) for k, p in enumerate(frame_)]
    footed(b); ctx.hbox(-a - .15, a + .15, -d - .07, .06, z0 - .14, z0); ctx.hbox(-a, a, -d, 0, z0, z1 + .16); [ctx.hbox(q * (a - .10) - .11, q * (a - .10) + .11, -d + .06, 0, ZB, z0 - .13) for q in (-1, 1)]; ctx.hbox(-a, a, -.05, 0, ZB, z0 - .13)
    return ctx, g, dict(module=None, pivot="middle of the opening on the wall face, floor level", connections=[("pane_front", (0, -d + .020, z0 + .055), (0, 0, 1)), ("pane_back", (0, -d + .042, z0 + .055), (0, 0, 1)), ("bread", (0, 0, z0), (0, 0, 1)), ("opening", (0, 0, z0), (0, 1, 0))], view=dict(az=-62, ground_z=ZS), close=dict(at=(-.3, -d, 1.4), az=-60, pitch=8, dist=1.9), notes="Bread case that stands 0.46 m out into the arcade on a stone bench with a tiled back, for a wall opening of 1.50 x 1.30 m with its sill at 0.88 m. Two panes slide in brass rails; the baker fills the shelves from the room.")
abaker_case, abaker_glass = front_mesh(_abaker), glass_mesh(_abaker)
def abaker_pane(seed):
    ctx = Ctx(seed); b = ctx.b; a = B4["a"] - .056; W_ = a + .03; H = B4["H"] - .068; gl(b, FR, rect(-W_ / 2, W_ / 2, .004, H), .003, 5, .006); [bx(b, FR, -W_ / 2, W_ / 2, z, z + .014, -.0055, .0055, BRASS, 5, r=.001, grime=.4) for z in (.0, H - .012)]; [bx(b, FR, *sorted((q * W_ / 2, q * (W_ / 2 - .010))), .013, H - .011, -.0055, .0055, BRASS, 6, "v", r=.001, grime=.4) for q in (-1, 1)]; knob(b, FR, W_ / 2 - .06, .50, .004, 5, BRASS, .015); ctx.hbox(-W_ / 2, W_ / 2, -.006, .006, 0, H)
    return done(ctx, module=None, pivot="middle of the lower edge", connections=[("rail", (0, 0, 0), (1, 0, 0))], view=dict(az=-62), close=dict(at=(.2, 0, .6), az=-60, pitch=6, dist=1.4), notes="Sliding pane, used twice: at x = -0.357 m in the front rail and x = +0.357 m in the back rail; each slides 0.70 m behind the other. Clear glass, Nanite off.")
def _abread(ctx, b, s, r):
    a = B4["a"]
    for k, (z, n, y) in enumerate(((.013, 5, -.22), (.4502, 6, -.06), (.8702, 5, -.04))):
        for i, x in enumerate(lin(-a + .17, a - .17, n)):
            if (i + k) % 3 == 2 and k: [loaf(b, (x + .085 * (j - .5), y, z), .24, .036, s("r", k, i, j), 1.5 + r.uniform(-.1, .1)) for j in range(2)]
            else: loaf(b, (x, y + r.uniform(-.02, .02), z), r.uniform(.20, .25), .062, s("l", k, i), r.uniform(-.25, .25) + (.0 if k else 1.4))
    ctx.hulls.append(core.box_hull(-a + .06, a - .06, -.40, .20, 0, 1.0)); return dict(view=dict(az=-62, ground_z=-.86), close=dict(at=(-.2, -.1, .5), az=-62, pitch=12, dist=1.6))
abaker_bread = goods(_abread, "middle of the opening on the wall face, z = 0 on the stone sill", "Bread for the three shelves of the case. Hide it when the bakery is sold out.")

# ---------------------------------------------------------------- 1564 apothecary: dark panelled front with a drawer cabinet and a round-headed window
H4 = dict(set=.09, x0=.50, x1=1.40, zd=2.06)
def _aherb(seed):
    ctx = Ctx(seed); b = ctx.b; g = Buf(); s = Sd(seed); m = P_TEAL; zt = 2.50; shell(ctx, L4, "plaster", [dict(type="opening", x0=.34, x1=3.66, z0=0., z1=zt)], None, .40, [(.32, 3.68)]); kerb(ctx, .34, 3.66, s("k"), n=4); f = wf(H4["set"]); r = np.random.default_rng(seed)
    dframe(b, g, f, .50, 1.40, 2.06, zt + .006, m, s, jw=.10, tl=3); T(b, .334, .402, .0, zt + .006, -.12, 0, m, s("e0"), "v", f); T(b, 3.594, 3.666, .0, zt + .006, -.12, 0, m, s("e1"), "v", f)
    a, c = 1.50, 2.62; stall(b, f, a, c, .0, .60, m, s("st"), 2, -.004, .070); T(b, a - .004, c + .004, .592, .655, -.12, .058, m, s("sl"), "u", f, r=.009, wear=.004); [T(b, p, q, .655, zt + .006, -.12, 0, m, s("wj", p), "v", f) for p, q in ((a, a + .07), (c - .07, c))]; hw = (c - a) / 2 - .07; xc = (a + c) / 2; zs = 2.36 - hw
    A_ = [(xc + hw * math.cos(q), zs + hw * math.sin(q)) for q in lin(math.pi, 0, 25)]
    for i in range(24): (p0, z0_), (p1, z1_) = A_[i], A_[i + 1]; prism(b, ccw([(p0, z0_), (p1, z1_), (p1, zt + .002), (p0, zt + .002)]), (f[0] - f[1][:, 2] * .010, f[1]), .040, m, s("sp") if i % 8 else s("sp", i), grime=.45)
    arch_ring(b, f, xc - hw - .030, xc + hw + .030, zs, hw + .030, .052, -.050, .008, m, s("ar"), n=24); top = lambda u: arc_fn(hw - .022, zs, hw - .022)(u - xc); q = Buf(); lites(q, f, lin(xc - hw + .002, xc + hw - .002, 5), [.655, 1.10, 1.55, 2.0, 2.36], -.012, .040, m, s("lt"), .020, top, PANE); split_to(q, b, g, {PANE})
    for j, z in enumerate((.66, 1.16, 1.62)): boards(b, FL, a + .02, c - .02, .235, .50, z - .024, z, "u", s("sh", j), .12, .16)
    [T(b, x, x + .024, .62, 1.62, -.505, -.24, TIMBER, s("up", x), "v") for x in (a + .022, c - .046)]; [vessel(b, (x, .36, .6603), s("v", k) % 99, .105, .36, gm) for k, (x, gm) in enumerate(((1.80, G_SEA), (2.30, G_AMBER)))]; pot(b, (2.055, .34, .6603), .24, .10, CREAM, 5, "lidded", 18); shelf_pots(b, lin(1.66, 2.46, 6), .36, 1.16, 41, (.16, .25), (CREAM, GLAZE, CREAM), ("jar", "lidded", "bottle"), rmax=.062); shelf_pots(b, lin(1.70, 2.42, 5), .36, 1.62, 77, (.15, .22), (CREAM, CREAM, GLAZE), ("lidded", "jar"), rmax=.060)
    x0, x1 = 2.66, 3.60; T(b, c - .002, x0 + .002, .0, zt + .006, -.12, .012, m, s("pl"), "v", f, r=.007); n, k_ = 4, 6; dz0, dz1 = .12, 1.62; W_, H_ = (x1 - x0) / n, (dz1 - dz0) / k_          # drawer cabinet
    bx(b, f, x0, x1, .10, dz1 + .01, -.10, -.030, m, 3, **NOPE); T(b, x0, x1, .0, dz0, -.12, -.004, m, s("cf"), "u", f); [T(b, x0 + i * W_ - .011, x0 + i * W_ + .011, dz0, dz1, -.08, -.004, m, s("cv", i), "v", f) for i in range(1, n)]; [T(b, x0, x1, dz0 + j * H_ - .010, dz0 + j * H_ + .010, -.08, -.0055, m, s("ch", j), "u", f) for j in range(1, k_)]
    for i in range(n):
        for j in range(k_):
            u0, u1, v0, v1 = x0 + i * W_ + (.014 if i else .003), x0 + (i + 1) * W_ - (.014 if i < n - 1 else .003), dz0 + j * H_ + .013, dz0 + (j + 1) * H_ - .013; o = -.004 + (.055 if (i, j) == (2, 3) else 0); T(b, u0, u1, v0, v1, -.075, o, P_CREAM if (i + j) % 7 == 3 else TIMBER, s("dr", i, j), "u", f, r=.004, checks=0); uc = (u0 + u1) / 2; boss(b, [(0, .017), (.009, .015), (.012, .008), (.005, .003), (.005, -.002)], P3(f, uc, v0 + .075, o), f[1][:, 2], 10, BRASS, 5); bx(b, f, uc - .040, uc + .040, v1 - .062, v1 - .026, o - .001, o + .003, BRASS, 6, r=.001); bx(b, f, uc - .034, uc + .034, v1 - .057, v1 - .031, o + .002, o + .0042, P_CREAM, 7, r=0, grime=.2)
    T(b, x0 - .004, x1 + .004, dz1, dz1 + .045, -.12, .210, TIMBER, s("wt"), "u", f, r=.009, wear=.004); [sweep(b, curve(W(x, 1.36, -.09), W(x, 1.50, .02), W(x, 1.618, .10), 8), .026, .034, (1, 0, 0), m, s("wb", x), .5, bevel=.1) for x in (x0 + .05, x1 - .05)]; mortar(b, (2.98, -.03, dz1 + .0452), 5); wins(b, g, f, x0, x1, dz1 + .10, zt - .02, m, s, 1, 4, (.5,), sill=None); T(b, x0, x1, dz1 + .044, dz1 + .102, -.10, -.004, m, s("wr"), "u", f); T(b, x0, x1, zt - .022, zt + .006, -.12, 0, m, s("wh"), "u", f)
    footed(b); dhull(ctx, .50, 1.40, 2.06, zt, .09, .10); ctx.hbox(1.5, 3.66, .06, .50, 0, zt)
    return ctx, g, bay(L4, [("hinge", hinge_at(.50, 1.40, .09), (0, 0, 1)), ("arcade", (0, 0, 0), (0, -1, 0))], close=dict(at=(2.9, 0, 1.3), az=-62, pitch=8, dist=2.0), notes="Apothecary under the arcade, 4.00 m: dark blue-green joinery, round-headed window with coloured vessels, a cabinet of 24 drawers with a writing shelf that faces the walk. The drawers are fixed; one stands a little open. Door 0.87 m clear.")
def mortar(b, p, seed):
    """Stone bowl with a pestle."""
    lathe(b, [(0, 0), (.045, 0), (.048, .012), (.036, .024), (.062, .060), (.074, .105), (.066, .105), (.050, .060), (0, .040)], p, n=18, mat=LIME, seed=seed, grime=.3); q = A(p, float); lathe(b, [(0, 0), (.014, .004), (.018, .018), (.009, .040), (.008, .130), (.012, .145), (0, .150)], q + (0, 0, .048), (.38, .20, 1), 10, TIMBER, seed, along=True)
aherb_front, aherb_glass = front_mesh(_aherb), glass_mesh(_aherb)
aherb_leaf = lambda seed: leafmesh(.50, 1.40, 2.06, P_TEAL, seed, note="Leaf with one tall light over two panels. Opens outwards by up to -100 degrees about Z.", low="panel", nlow=2, cols=1, rows=(.5,), lock=(.80, .94))

# ---------------------------------------------------------------- 1565 tailor: windows curve with the glass into a door set back
T4 = dict(a=.36, c=3.64, dep=.92, R=.50, z0=.42, zt=2.44, x0=1.56, x1=2.44, zd=2.08)
def _curve4(sg):
    """Plan of one window: along the street, round the corner, back to the door."""
    R, y0, y1 = T4["R"], .08, T4["dep"]; x_ = T4["x0"] - .075 if sg < 0 else T4["x1"] + .075; xo = T4["a"] + .06 if sg < 0 else T4["c"] - .06; q = lin(0, math.pi / 2, 9); P = [(xo, y0)] + [(x_ + sg * R * (1 - math.sin(t)) , y0 + R * (1 - math.cos(t))) for t in q] + [(x_, y1)]; return A(P, float)
def _atailor(seed):
    ctx = Ctx(seed); b = ctx.b; g = Buf(); s = Sd(seed); m = P_PLUM; zt = T4["zt"]; a, c = T4["a"], T4["c"]; shell(ctx, L4, "plaster", [dict(type="opening", x0=a, x1=c, z0=0., z1=zt)], None, .42, [(a - .02, c + .02)]); d = T4["dep"]; z0 = T4["z0"]; r = np.random.default_rng(seed)
    flags(b, a - .02, c + .02, -.05, d + .16, .0, s("fl"), .52, .42, .28); T(b, a - .006, c + .006, zt - .11, zt + .006, -.13, .0, m, s("hd"), "u", wf(.05)); boards(b, FL, a - .004, c + .004, .16, d + .15, zt - .022, zt + .0, "u", s("cl"), .12, .17, mat=P_CREAM)
    for sg in (-1, 1):
        P = _curve4(sg); K = P if sg > 0 else P; out = -1 if sg > 0 else 1; path = [(x, y, 0) for x, y in P]; side = lambda e: [(x, y, e) for x, y in P]
        n_ = np.gradient(P, axis=0); n_ = np.c_[n_[:, 1], -n_[:, 0]] * (1 if sg < 0 else -1); n_ /= np.linalg.norm(n_, axis=1)[:, None]; off = lambda k: P + n_ * k                                                        # outwards = towards the customer
        def band(z_0, z_1, o0, o1, mat, sd, back=True):      # wall of constant section that follows the plan
            O_, I_ = off(o1), off(o0); lo, hi = [np.c_[q, np.full(len(q), z)] for q in (O_,) for z in (z_0, z_1)]; li, ui = [np.c_[q, np.full(len(q), z)] for q in (I_,) for z in (z_0, z_1)]; loft_out(b, [np.array([lo[i], hi[i], ui[i], li[i]]) for i in range(len(P))], mat, sd % 97, .45)
        band(.0, z0 - .05, -.050, .0, m, s("st", sg)); band(z0 - .052, z0, -.085, .045, m, s("sl", sg)); band(.0, .10, -.02, .016, m, s("sk", sg)); band(z0 - .16, z0 - .12, -.01, .010, m, s("bd", sg)); band(zt - .20, zt - .10, -.050, .004, m, s("hb", sg)); band(z0, z0 + .038, -.028, .0, BRASS, s("b0", sg)); band(zt - .235, zt - .198, -.028, .0, BRASS, s("b1", sg))
        fl = A([(x, y) for x, y in off(-.05)] + [((a + .02) if sg < 0 else (c - .02), d + .12)] + ([((a + .02), .13)] if sg < 0 else [((c - .02), .13)])); cz = fl.mean(0)
        for i in range(len(fl)): p, q = fl[i], fl[(i + 1) % len(fl)]; tri = ccw([cz, p, q]); prism(b, tri, (A([0, 0, z0 - .002]), I3), .022, TIMBER, 7, grime=.3)
        Q = off(-.013); H0, H1 = z0 + .030, zt - .228
        gp = A([Q[0], *Q[1:]]); [gl(g, *_facet(gp[i], gp[i + 1], H0, H1), 0, s("g", sg, i) % 97, .005) for i in range(len(gp) - 1)]
        for i in (0, 1, 9, 10): p = Q[i]; rod(b, (*p, z0 + .03), (*p, zt - .23), .011, BRASS, 5 + i, 9, grime=.4)
        xw = a if sg < 0 else c; bx(b, FR, *sorted((xw, xw - sg * .06)), .0, zt - .10, -.13, -.05, m, s("wp", sg), "v", r=.004); stc = (.92 if sg < 0 else 3.08)
        dress_form(b, (stc - sg * .0, .52, z0 + .020), -.35 * sg, s("df", sg), LINEN if sg < 0 else CANVAS, LINEN); bx(b, FL, *sorted((xw - sg * .012, xw - sg * .03)), .10, d + .10, z0, zt - .10, P_CREAM, 5, "w", r=0)
        ctx.hulls += [[(x, y, z) for x, y in ((P[0][0], .05), (P[1][0], .05), (P[10][0], .60), (P[10][0], d), (P[0][0], d)) for z in (0, zt)]]
    fd = wf(d); x0, x1 = T4["x0"], T4["x1"]; dframe(b, g, fd, x0, x1, T4["zd"], zt - .02, m, s, jw=.080, tl=2); T(b, a, x0 - .08, .0, zt, -.12, -.09, P_CREAM, s("bw"), "v", fd, r=0) ; T(b, x1 + .08, c, .0, zt, -.12, -.09, P_CREAM, s("bw2"), "v", fd, r=0)
    signboard(b, 1.10, 2.90, 2.475, 2.595, s("sg"), m); footed(b); dhull(ctx, x0, x1, T4["zd"], zt, d, .08); ctx.hulls.append(core.box_hull(a, c, -.05, d + .15, ZB, 0))
    return ctx, g, bay(L4, [("hinge", hinge_at(x0, x1, d), (0, 0, 1)), ("arcade", (0, 0, 0), (0, -1, 0))], close=dict(at=(1.3, .2, 1.3), az=-58, pitch=6, dist=2.6), notes="Tailor under the arcade, 4.00 m: two windows whose glass bends round the corner into a dry lobby 0.90 m deep, brass sash bars, tailor's figures. Door 0.85 m clear. The lobby floor lies level with the walk.")
def _facet(p, q, z0, z1): d = np.append(q - p, 0.); L_ = np.linalg.norm(d); u = d / L_; n = np.cross(u, (0, 0, 1.)); return (A([*p, 0.]), np.stack([u, (0, 0, 1.), n], 1)), rect(-.0006, L_ + .0006, z0, z1)
atailor_front, atailor_glass = front_mesh(_atailor), glass_mesh(_atailor)
atailor_leaf = lambda seed: leafmesh(T4["x0"], T4["x1"], T4["zd"], P_PLUM, seed, sg=-1, note="Glazed leaf with one big light. Opens into the lobby by up to 88 degrees about Z, then it lies along the curved window.", low="panel", nlow=1, cols=1, rows=(), lock=(.50, .62), bot=.20)
