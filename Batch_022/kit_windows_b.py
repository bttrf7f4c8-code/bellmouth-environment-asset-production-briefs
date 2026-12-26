"""ORRA-1048 to 1053: windows for wide bays with an altered frame layout (V3). Openings are the wide ones of the town houses in Batch_005 and Batch_019."""
from kit_windows_a import *

def hung_sash(ctx, W_, z0, z1, sg, mat, seed, cols=1, rows=2, zs=None, t=.034, st=.040):
    """Casement on side hinges, opens outwards. Pivot on the hinge line, 6 mm in front of its street face; sg = +1 when it reaches towards +X."""
    b = ctx.b; f = LF; u = sorted((sg * .003, sg * W_)); sash(b, f, *u, z0, z1, 0, mat, seed, st=st, rt=st, rb=st + .010, cols=cols, rows=rows, t=t); H = z1 - z0; knuckles(b, zs or (z0 + H * .16, z0 + H * .84 - .05), 3, h=.05, r=.0065, sg=sg); g = back(f, t); x = -sg * (W_ - st / 2)
    zc = (z0 + z1) / 2; bx(b, g, x - .011, x + .011, zc - .040, zc + .040, -.001, .0035, BRASS, 4, "v", r=.001); sweep(b, [P3(g, x, zc, .003), P3(g, x, zc, .020), P3(g, x + sg * .010, zc - .016, .026), P3(g, x + sg * .012, zc - .070, .025)], .010, .008, g[1][:, 0], BRASS, 5, .4, bevel=.2); ctx.hbox(*u, .006, .006 + t, z0, z1)

# ---------------------------------------------------------------- 1048 kitchen window with an off-centre post, 1.10 x 1.20 m
OKW, OKH = 1.10, 1.20; OKA = OKW / 2 - WPL - .048; OKZ = (WPT + .054, OKH - WPT - .048); OKM = (.140, .186); OKL = OKA - OKM[1] - .003; OKS = (.695, .395); OKH2 = OKH - .030      # mullion; casement width; shutter widths (left, right)
def offset_frame(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); a, z0, z1 = wframe(ctx, OKW, OKH, seed, P_DEEP, fw=.048, stop=False); f = wf(); T(b, *OKM, z0 - .003, z1 + .003, -WDEP + .002, -.002, P_DEEP, s("m"), "v", f); sash(b, mv(f, w=-.010), -a - .003, OKM[0] + .003, z0 - .012, z1 + .003, 0, P_DEEP, s("fx"), st=.042, rt=.042, rb=.050, cols=2, rows=3, t=.036)
    for u0, u1, v0, v1, g in ((OKM[1] - .003, OKM[1] + .010, z0, z1, "v"), (a - .010, a + .003, z0, z1, "v"), (OKM[1] + .010, a - .010, z0 - .012, z0 + .010, "u"), (OKM[1] + .010, a - .010, z1 - .010, z1 + .002, "u")): bx(b, f, u0, u1, v0, v1, -.062, -.046, P_DEEP, s("st", u0, v0), g, r=.002, grime=.6)
    [shutter_pin(b, q * (OKW / 2 + HGX), HGZ + z, 3 + k, q) for q in (-1, 1) for k, z in enumerate((.15, OKH2 - .15))]
    return done(ctx, module=None, pivot=WPIV, connections=[("casement", (a - .003, WSET + .002, 0), (0, 0, 1)), ("shutter_left", (-OKW / 2 - HGX, HGY, HGZ), (0, 0, 1)), ("shutter_right", (OKW / 2 + HGX, HGY, HGZ), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.9), close=dict(at=(.12, .05, .62), az=-60, pitch=6, dist=1.7), notes="For an opening of 1.10 x 1.20 m. The post stands off the middle: a big fixed light with six panes for the worktop, a narrow casement beside it for steam. ORRA-0048 is a small fixed window of 0.70 x 0.70 m with an even pair of shutters.")
def offset_casement(seed): ctx = Ctx(seed); hung_sash(ctx, OKL - .003, OKZ[0] + .003, OKZ[1] - .003, -1, P_DEEP, seed, 1, 3); return done(ctx, module=None, pivot="hinge line, z = 0 at sill level", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.95), close=dict(at=(-.15, 0, .62), az=-62, pitch=6, dist=1.15), notes="Narrow casement, opens outwards about Z by up to +95 degrees while the right shutter is open.")
def _offset_shutter(seed, sg):
    ctx = Ctx(seed); b = ctx.b; W_ = OKS[0 if sg > 0 else 1]; f = HF(); u = lambda a, c: sorted((sg * a, sg * c)); st = .055; t = .032; s = lambda *k: key_seed(seed, *k); H = OKH2
    if sg > 0:                                              # wide leaf: louvres in two columns over a closed foot
        for k, (a, c) in enumerate(((.004, .004 + st), (W_ / 2 - .024, W_ / 2 + .024), (W_ - st, W_))): T(b, *u(a, c), 0 if k != 1 else .30, H if k != 1 else H - .065, -.016 + .0007 * (k == 1), .016 - .0007 * (k == 1), P_DEEP, s("s", k), "v", f, wear=.003)
        for k, (a, c) in enumerate(((0, .085), (.250, .310), (H - .065, H))): T(b, *u(.004 + st, W_ - st), a, c, -.0153, .0153, P_DEEP, s("r", k), "u", f)
        a, c = u(.004 + st, W_ - st); panel(b, f, a - .004, c + .004, .081, .254, .004, P_DEEP, s("p"), bev=.040, rise=.008, depth=.014); mould(b, f, a, c, .085, .250, .008, P_DEEP, s("m"), .010); F = [(u(.004 + st, W_ / 2 - .024), .310), (u(W_ / 2 + .024, W_ - st), .310)]
        for q, ((a, c), z) in enumerate(F): n = int(round((H - .065 - z) / .040)); p = (H - .065 - z) / n; [box(b, (c - a + .008, .046, .0075), P3(f, (a + c) / 2, z + p * (k + .5), 0), f[1] @ rot("x", math.radians(-50)), P_DEEP, s("l", q, k), r=.0018, grime=.5) for k in range(n)]
    else: shutter(b, f, sg, W_, H, seed, "louvre", P_DEEP, w=.016, t=t)
    shutter_iron(b, f, sg, W_, (.15, H - .15), s("i") % 97, .016, W_ * .55); x = sg * (W_ - .028); (ring(b, P3(f, x, .60, -.0215), .022, .0035, f[1][:, 2], BRASS, 4, 14, 6), rod(b, P3(f, x, .622, -.010), P3(f, x, .622, -.0275), .0048, BRASS, 5, 8)) if sg > 0 else sweep(b, [P3(f, x, .60, -.016), P3(f, x, .60, -.030), P3(f, x - .06, .60, -.030)], .010, .006, f[1][:, 1], BRASS, 4, .4); ctx.hbox(*u(0, W_), -.016, .016, 0, H)
    return done(ctx, module=None, pivot="hinge line, lower edge of the shutter; modelled closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.9), close=dict(at=(sg * W_ * .5, 0, .72), az=-62, pitch=6, dist=1.3), notes=("Wide left leaf over the fixed light, louvres in two columns. " if sg > 0 else "Narrow right leaf over the casement. ") + f"Opens flat against the wall ({'-' if sg > 0 else '+'}176 degrees about Z).")
offset_shut_left, offset_shut_right = (lambda seed: _offset_shutter(seed, 1)), (lambda seed: _offset_shutter(seed, -1))

# ---------------------------------------------------------------- 1049 iron and glass case in front of the wall, for an opening of 2.60 x 1.95 m, sill 0.55 m
GCX, GCY, GCH, GCW = 1.380, -.430, 1.860, 2.130                                                   # half width, front plane, underside of the front head, height at the wall
def glass_case(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); X, Y, H = GCX, GCY, GCH; f = wf(Y); fr = sf(X); fl = frame((-X, 0, 0), (-1, 0, 0))
    T(b, -X - .030, X + .030, Y - .032, -.001, -.020, .030, P_DEEP, s("tr"), "u", FL, r=.009, wear=.004); T(b, -1.272, 1.272, -.004, .285, .003, .027, TIMBER, s("in"), "u", FL)      # tray and inner board
    plate(b, f, -X, X, -.105, -.018, .006, .010, 3, rv=.22); plate(b, fr, Y, -.002, -.105, -.018, .004, .010, 4, rv=.13); plate(b, fl, .002, -Y, -.105, -.018, .004, .010, 5, rv=.13)
    for x in (-X + .10, 0, X - .10): bx(b, FL, x - .016, x + .016, Y - .004, -.0015, -.1085, -.0185, GIRON, s("sj", x), "v", r=.003, grime=.5); spandrel(b, np.array([x, -.0240, -.104]), (0, -1, 0), -Y - .047, s("sp", x) % 97, w=.040, drop=.335); plate(b, FR, x - .030, x + .030, -.470, -.104, .014, .014, 6, rv=.15)
    C = (-X + .012, -X / 3, X / 3, X - .012)
    for x in C:                                             # slender cast columns
        bx(b, f, x - .036, x + .036, .028, .075, -.030, .042, GIRON, 7, r=.003); lathe(b, [(0, 0), (.032, 0), (.032, .012), (.025, .026), (.029, .040), (.0215, .058), (.0205, 1.40), (.0275, 1.412), (.0275, 1.436), (.0205, 1.45), (.0205, 1.62), (.033, 1.70), (.033, H - .073)], P3(f, x, .074, .006), n=14, mat=GIRON, seed=s("c", x) % 97, grime=.5); boss(b, [(0, .062), (.013, .058), (.021, .042), (.021, .030), (.012, .014), (.020, .006), (.022, 0)], P3(f, x, H + .0635, .006), (0, 0, 1), 12, BRASS if abs(x) > 1 else GIRON, 8)
    bx(b, f, -X - .010, X + .010, H, H + .064, -.034, .040, GIRON, 9, r=.004); rivets(b, [P3(f, x, H + .032, .040) for x in np.linspace(-X + .06, X - .06, 19)], (0, -1, 0), .010, 10)      # head beam
    V = np.array([.066, .420, 1.440, H])
    for k in range(3): a, c = C[k] + .024, C[k + 1] - .024; bx(b, f, a - .004, c + .004, .028, .066, -.026, .004, GIRON, s("sl", k), r=.003, grime=.6); iron_bars(b, f, np.linspace(a - .006, c + .006, 3 if k != 1 else 4), V if k != 1 else np.array([.066, 1.440, H]), 0, s("g", k), glass=PANE)
    for q, g in ((1, fr), (-1, fl)):                        # sides
        a, c = sorted((q * (Y + .030), q * -.036)); iron_bars(b, mv(g, w=-.014), np.array([a, (a + c) / 2, c]), V, 0, s("s", q), glass=PANE); bx(b, g, a - .02, c + .034, .028, .066, -.040, -.010, GIRON, s("sb", q), r=.003, grime=.6); bx(b, g, *sorted((q * -.0365, 0)), .029, GCW - .030, -.036, .004, GIRON, s("wp", q), "v", r=.003); bx(b, g, a - .01, c + .034, H + .001, H + .046, -.038, .0035, GIRON, s("hb", q), r=.003); rivets(b, [P3(g, u, H + .023, .0035) for u in np.linspace(a + .05, c - .03, 3)], g[1][:, 2], .010, 11); tri = [(q * (Y + .012), H + .046), (q * -.0365, H + .046), (q * -.0365, GCW - .042)]; prism(b, ccw(tri), (g[0] - g[1][:, 2] * .006, g[1]), .006, GIRON, s("tr", q))
    y0, y1 = Y - .058, -.004; z0, z1 = H + .070, GCW; L_ = math.hypot(y1 - y0, z1 - z0); v = np.array([0, (y1 - y0) / L_, (z1 - z0) / L_]); g = (np.array([0, y0, z0]), np.stack([(1., 0, 0), v, np.cross((1., 0, 0), v)], 1)); xs = np.linspace(-X + .008, X - .008, 7)      # glass roof
    for k, x in enumerate(xs): e = .010 if k in (0, 6) else .016; bx(b, g, x - e, x + e, 0, L_, .0055, .0115, GIRON, s("rc", k), "v", r=.002, grime=.6); bx(b, g, x - .004, x + .004, .030, L_, -.034, .006, GIRON, s("rb", k), "v", r=.001, grime=.6); rivets(b, [P3(g, x, q, .0115) for q in np.linspace(.05, L_ - .06, 4)], g[1][:, 2], .0085, 12)
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): prism(b, rect(a + .005, c - .005, .012, L_ - .002), (g[0] + g[1][:, 2] * .0050, g[1]), .004, PANE, s("rp", k), grime=.1)
    bx(b, g, -X - .004, X + .004, -.004, .010, -.012, .0125, GIRON, 13, r=.002); skin(b, np.array([[P3(g, x, L_ - .075, .0165), P3(g, x, L_ - .012, .0170), (x, -.0045, GCW + .020), (x, -.0045, GCW + .095)] for x in np.linspace(-X - .02, X + .02, 9)]), LEAD, 14, .003, .5)
    for q in (-1, 1): T(b, *sorted((q * 1.278, q * 1.256)), .028, 1.932, -.284, .0, P_DEEP, s("l", q), "v", FR)
    T(b, -1.254, 1.254, 1.910, 1.931, -.283, .0, P_DEEP, s("lh"), "u", FR); packing(b, 2.60, 1.95, .020, .280, s("pk"), bottom=.004); T(b, -1.24, 1.24, -.150, .150, .165, .189, TIMBER, s("st"), "u", FL); [T(b, x - .012, x + .012, -.140, .140, .028, .166, TIMBER, s("sl2", x), "v", FL, r=.003) for x in (-1.10, 0, 1.10)]
    ctx.hbox(-X, X, Y, 0, -.105, GCH + .06); ctx.hulls.append([(x, y, z) for x in (-X, X) for y, z in ((Y, GCH), (0, GCH), (0, GCW + .02), (Y, GCH + .08))]); [ctx.hulls.append([(x + e, y, z) for e in (-.03, .03) for y, z in ((0, -.105), (-.35, -.105), (0, -.47))]) for x in (-X + .10, 0, X - .10)]; ctx.hbox(-1.28, 1.28, 0, .285, .0, .19)
    return done(ctx, module=None, pivot=WPIV, connections=[("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-56, ground_z=-.55), close=dict(at=(.95, -.35, 1.55), az=-50, pitch=10, dist=2.0), notes="Show case of riveted green iron and glass in front of an opening of 2.60 x 1.95 m, sill 0.55 m. It is 2.76 m wide, stands 0.49 m out into the street and carries its own sloping glass roof; needs 0.30 m of plain wall above the opening. Clear glass: Nanite off, 2 automatic LODs.")

# ---------------------------------------------------------------- 1050 broad iron clerestory with two vents, 1.30 x 2.30 m, rise 0.45 m
BCW, BCH, BCR = 1.30, 2.30, .45; BCF = .044; BCI = off_arc(BCW, BCH, BCR, .020 + BCF)[0]; BCM = .200; BCV = np.array([WPT + BCF, .480, .920, 1.360, 1.800, 9.]); BCX = (BCI + BCM + .009) / 2; BCHW = (BCI - BCM - .009) / 2
def broad_clere(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); ai, top, z0 = iron_frame_arc(ctx, BCW, BCH, BCR, seed, BCF, .060); f = wf(); g = mv(f, w=-.012); iron_bars(b, g, np.array([-ai, -BCM, BCM, ai]), BCV, 0, s("b"), .018, .036, top, skip={(0, 2), (2, 2)})
    for q in (-1, 1):
        x = q * BCM; h = min(top(x - .026), top(x + .026)) - .002; plate(b, f, x - .024, x + .024, z0 + .001, h, .006, .019, 4, rv=.22); bx(b, f, x - .034, x + .034, z0 - .002, z0 + .050, -.012, .016, GIRON, 5, r=.003); bx(b, f, x - .032, x + .032, 1.780, 1.822, -.012, .0135, GIRON, 6, r=.003)      # flat columns
        for u0, u1, v0, v1, gr in ((BCX - BCHW - .001, BCX - BCHW + .008, BCV[2] + .009, BCV[3] - .009, "v"), (BCX + BCHW - .008, BCX + BCHW + .001, BCV[2] + .009, BCV[3] - .009, "v"), (BCX - BCHW + .008, BCX + BCHW - .008, BCV[3] - .017, BCV[3] - .008, "u")): bx(b, g, *sorted((q * u0, q * u1)), v0, v1, -.0065, .0020, GIRON, s("s", q, u0, v0), gr, r=.001, grime=.6)      # stops in front of the vents
    return done(ctx, module=None, pivot=WPIV, connections=[(n, (q * BCX, WSET + .026, BCV[2] + .0105), (1, 0, 0)) for n, q in (("vent_left", -1), ("vent_right", 1))] + [("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.5), close=dict(at=(.2, .1, 1.35), az=-62, pitch=4, dist=1.9), notes="Iron window for the segment-arched opening of 1.30 x 2.30 m, rise 0.45 m, of the hall and workshop fronts: three columns, five rows, two riveted flat columns. The outer lights of the third row are vents that lean into the room.")
def hopper(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); w = BCHW - .003; H = BCV[3] - BCV[2] - .021; f = (np.array([0, -.004, 0.]), FR[1]); e = .024; t = .026
    for k, q in enumerate(((-w, -w + e), (w - e, w))): bx(b, f, *q, 0, H, -t, 0, GIRON, s("r", k), "v", r=.002, grime=.5)
    for k, q in enumerate(((0, e), (H - e, H))): bx(b, f, -w + e, w - e, *q, -t + .0005, -.0005, GIRON, s("s", k), r=.002, grime=.5)
    iron_bars(b, f, np.array([-w + e, 0, w - e]), np.array([e, H - e]), -.001, s("b"), .016, .024, pane=.013); rod(b, (-w - .002, .013, .006), (w + .002, .013, .006), .0055, BRASS, 4, 8); g = back(f, t); ring(b, P3(g, 0, H - .012, .016), .020, .0035, g[1][:, 2], BRASS, 5, 14, 6); boss(b, [(0, .014), (.006, .013), (.009, .004), (.011, 0)], P3(g, 0, H - .012 + .018, 0), g[1][:, 2], 10, BRASS, 6)
    for q in (-1, 1): sweep(b, [P3(g, q * (w - .010), H * .62, .002), P3(g, q * (w - .010), H * .62 - .005, .030), P3(g, q * (w - .010), H * .30, .060)], .004, .014, g[1][:, 0], IRON, 7, .6)      # side arms that stop it
    ctx.hbox(-w, w, .004, .004 + t, 0, H); return done(ctx, module=None, pivot="level axis through the lower edge", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-62, ground_z=-1.0, pad=1.25), close=dict(at=(0, 0, .21), az=-64, pitch=8, dist=.95), notes="Bottom-hung vent, used twice. Turn it about X by up to -30 degrees: the upper edge leans into the room. A pole with a hook reaches the ring.")

# ---------------------------------------------------------------- 1051 round window with a middle post and two half-round casements, 0.90 m
RQ = .45; RQI = RQ - .016 - .052; RQM = .028; RQP = RQM + .0035; RQL = RQI - .006                    # opening radius, clear radius, half post, hinge x, radius of the leaves
def half_frame(seed):
    ctx = Ctx(seed); b = ctx.b; O = (0, WSET, 0); ro = RQ - .016; f = wf(); lathe(b, [(RQI, -.075), (ro, -.075), (ro, -.003), (ro - .005, .001), (RQI + .012, .001), (RQI + .008, -.003), (RQI, -.003), (RQI, -.075)], O, (0, -1, 0), 40, P_DEEP, seed, grime=.45); lathe(b, [(ro - .006, -.068), (RQ + .003, -.068), (RQ + .003, -.044), (ro - .006, -.044), (ro - .006, -.068)], O, (0, -1, 0), 40, PLASTER, seed + 1, grime=.7)
    h = math.sqrt(RQI ** 2 - RQM ** 2) + .010; T(b, -RQM, RQM, -h, h, -.0735, .004, P_DEEP, key_seed(seed, "m"), "v", f, r=.006, wear=.003)
    for q in (-1, 1): t0 = math.acos((RQM + .010) / RQI); t = np.linspace(t0, -t0, 21) if q > 0 else np.linspace(math.pi + t0, math.pi - t0, 21); strip(b, f, np.c_[(RQI + .003) * np.cos(t), (RQI + .003) * np.sin(t)], np.c_[(RQI - .012) * np.cos(t), (RQI - .012) * np.sin(t)], .016, P_DEEP, 3 + q, -.048); u = sorted((q * (RQM - .003), q * (RQM + .010))); bx(b, f, *u, -h + .03, h - .03, -.0635, -.0485, P_DEEP, 6, "v", r=.002, grime=.6)      # stops behind the leaves
    n = 14; ctx.hulls += [[(q * math.cos(t), y_, q * math.sin(t)) for q in (RQI, ro) for t in (2 * math.pi * k / n, 2 * math.pi * (k + 1) / n) for y_ in (WSET, WSET + .075)] for k in range(n)]; ctx.hbox(-RQM, RQM, WSET, WSET + .073, -RQI, RQI)
    return done(ctx, module=None, pivot="centre of the round opening on the outer wall face", connections=[("hinge_left", (-RQP, WSET - .002, 0), (0, 0, 1)), ("hinge_right", (RQP, WSET - .002, 0), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-1.1, pad=1.1), close=dict(at=(0, .1, 0), az=-62, pitch=6, dist=1.25), notes="For a round opening of 0.90 m. A straight post in the middle makes it possible to hang two half-round casements: they open like the wings of a book. ORRA-0051 turns on a level axle, ORRA-0551 hangs on one side.")
def _half_leaf(seed, sg):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = LF; t = .034; e = RQP; r1, r2 = RQL, RQL - .040; x0, x1 = .003 + e, .043 + e; hh = lambda r_, x: math.sqrt(r_ * r_ - x * x); pt = lambda x, z: (sg * (x - e), z)      # x measured from the middle of the window
    prism(b, ccw([pt(x0, -hh(r1, x1)), pt(x1, -hh(r1, x1)), pt(x1, hh(r1, x1)), pt(x0, hh(r1, x1))]), f, t, P_DEEP, s("st"), math.pi / 2, grime=.5); a1, a2 = math.acos(x1 / r1), math.acos(x1 / r2); n = 23; g1, g2 = np.linspace(a1, -a1, n), np.linspace(a2, -a2, n); A = np.array([pt(r1 * math.cos(q), r1 * math.sin(q)) for q in g1]); B_ = np.array([pt(r2 * math.cos(q), r2 * math.sin(q)) for q in g2]); (A, B_) = (A, B_) if sg > 0 else (A[::-1], B_[::-1]); strip(b, f, A, B_, t - .0016, P_DEEP, s("rim"), -.0008)
    big = np.array([pt(x1, -hh(r2, x1)), pt(x1, hh(r2, x1))] + [pt(r2 * math.cos(q), r2 * math.sin(q)) for q in g2[1:-1]]); big = ccw(big); zz = (-9., -.118, .118, 9.); h = .009
    for k, (c, d) in enumerate(zip(zz[:-1], zz[1:])): p = clip_poly(clip_poly(big, (0, 1.), d - h), (0, -1.), -(c + h)); light(b, f, p, -.019, P_DEEP, s("g", k))
    for z in zz[1:-1]: T(b, *sorted((sg * (x1 - e - .004), sg * (hh(r2, z) - e + .008))), z - h, z + h, -t + .006, -.006, P_DEEP, s("b", z), "u", f, step=9., r=.004)
    knuckles(b, (-.225, .175), 3, h=.05, r=.0065, sg=sg); g = back(f, t); x = -sg * (r1 - e - .029); sweep(b, [P3(g, x, .010, .0), P3(g, x, .010, .022), P3(g, x, -.050, .028)], .010, .008, g[1][:, 0], BRASS, 4, .4, bevel=.2); bx(b, g, x - .011, x + .011, -.030, .040, -.001, .0035, BRASS, 5, "v", r=.001)
    ctx.hulls.append([(*np.array(pt(r1 * math.cos(q), 0))[:1], y_, r1 * math.sin(q)) for q in np.linspace(math.acos(x0 / r1), -math.acos(x0 / r1), 11) for y_ in (.006, .006 + t)]); return done(ctx, module=None, pivot="hinge line on the post, middle of the window", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-1.1, pad=1.15), close=dict(at=(sg * .18, 0, 0), az=-62, pitch=8, dist=.95), notes=f"Half-round casement, three panes. Opens outwards about Z by up to {'-' if sg > 0 else '+'}82 degrees; then both leaves stand back to back in front of the post.")
half_left, half_right = (lambda seed: _half_leaf(seed, -1)), (lambda seed: _half_leaf(seed, 1))

# ---------------------------------------------------------------- 1052 leaded window with three lights under one sunrise, 1.40 x 2.50 m, rise 0.50 m
def leaded(b, f, region, cells, w, seed, border=False):
    """Leaded light: cells = [(convex polygon, glass)], cut to the convex region, with lead cames along every inner edge."""
    region = ccw(region); done_ = set(); E = [(p, q) for p, q in zip(region, np.roll(region, -1, 0))]
    for k, (c, gls) in enumerate(cells):
        p = ccw(c)
        for e0, e1 in E:
            d = e1 - e0; p = clip_poly(p, (d[1], -d[0]), d[1] * e0[0] - d[0] * e0[1]) if p is not None and len(p) > 2 else None
        if p is None or len(p) < 3 or poly_area(ccw(p)) < 4e-5: continue
        quarry(b, f, p, w, key_seed(seed, "q", k), gls); c = ccw(c)
        for a0, a1 in zip(c, np.roll(c, -1, 0)):            # stretch of this edge inside the region
            t0, t1, d = 0., 1., a1 - a0
            for e0, e1 in E:
                g = e1 - e0; n = np.array([-g[1], g[0]]); num, den = n @ (e0 - a0), n @ d
                if abs(den) < 1e-12: t1 = -1. if num > 1e-6 else t1
                elif den > 0: t0 = max(t0, num / den)
                else: t1 = min(t1, num / den)
            if (t1 - t0) * np.linalg.norm(d) < .006: continue
            q0, q1 = a0 + d * t0, a0 + d * t1; key = tuple(np.round((q0 + q1) / 2 / .004).astype(int))
            if key in done_ or any((key[0] + i, key[1] + j) in done_ for i in (-1, 0, 1) for j in (-1, 0, 1)): continue
            done_.add(key); came(b, f, [tuple(q0), tuple(q1)], w - .001 + .0004 * (len(done_) % 3), 5 + len(done_) % 90)
def sunrise_window(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); W_, H_, R_ = 1.40, 2.50, .50; f, (ai, Hi, ri), zb = lead_frame(ctx, W_, H_, R_, seed, .062, .095); zt = 1.640; tw = .056; m = .052; X = [(-ai, -ai / 3 - m / 2), (-ai / 3 + m / 2, ai / 3 - m / 2), (ai / 3 + m / 2, ai)]; w0 = -.048; top = arc_fn(ai, Hi - ri, ri)
    T(b, -ai - .004, ai + .004, zt, zt + tw, -.093, .004, TIMBER, s("t"), "u", f, r=.009, wear=.004); [T(b, q * ai / 3 - m / 2, q * ai / 3 + m / 2, zb - .010, zt + .003, -.0925, -.002, TIMBER, s("m", q), "v", f, r=.007) for q in (-1, 1)]
    p, h, c = .118, .118, .038; hexa = lambda x, z: [(x, z - h / 2 - c), (x + p / 2, z - h / 2), (x + p / 2, z + h / 2), (x, z + h / 2 + c), (x - p / 2, z + h / 2), (x - p / 2, z - h / 2)]
    for k, (a, e) in enumerate(X):
        xm = (a + e) / 2; cells = []                        # long hexagons, a few coloured ones
        for j in range(-1, 12): [cells.append((hexa(xm + (i + (.5 if j % 2 else 0)) * p, zb + .07 + j * (h + c)), G_AMBER if (j == 5 and i in (-1, 0)) else G_SEA if (j in (4, 6) and i == 0) else GLASS)) for i in range(-3, 4)]
        leaded(b, f, rect(a - .003, e + .003, zb - .003, zt + .002), cells, w0, s("l", k)); [rod(b, P3(f, a - .004, z, w0 - .014), P3(f, e + .004, z, w0 - .014), .0055, IRON, 5, 6, grime=.7) for z in (.50, .92, 1.34)]
    z0 = zt + tw; O = np.array([0, z0 - .030]); an = np.radians(np.linspace(0, 180, 12)); P = lambda r_, q: O + r_ * np.array([math.cos(q), math.sin(q)]); R3 = (.150, .390, 1.4); cells = [([tuple(P(.150, q)) for q in an], G_AMBER)]
    for k, (q0, q1) in enumerate(zip(an[:-1], an[1:])): cells += [([P(R3[0], q0), P(R3[1], q0), P(R3[1], q1), P(R3[0], q1)], G_SEA if k % 2 else GLASS), ([P(R3[1], q0), P(R3[2], q0), P(R3[2], q1), P(R3[1], q1)], GLASS)]
    leaded(b, f, [(-ai - .003, z0 - .002), (ai + .003, z0 - .002)] + [tuple(q + (0, .003)) for q in under(top, -ai, ai, 25)[::-1]], cells, w0, s("s")); [rod(b, P3(f, -ai * .99, z, w0 - .014), P3(f, ai * .99, z, w0 - .014), .0055, IRON, 6, 6, grime=.7) for z in (z0 + .235,)]
    return done(ctx, module=None, pivot=WPIV, connections=[("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.6), close=dict(at=(0, .1, 1.85), az=-64, pitch=2, dist=1.9), notes="Fixed window for the arched opening of 1.40 x 2.50 m, rise 0.50 m. Three equal lights with long hexagonal panes under a strong transom; above it one fan of leaded rays around an amber half disc. ORRA-0052 has two lights with diamond panes, ORRA-0552 one with a coloured border.")

# ---------------------------------------------------------------- 1053 casement window with a fixed middle and a row of top lights, 1.40 x 1.30 m
TCW, TCH = 1.40, 1.30; TCA = TCW / 2 - WPL - .050; TCZ = (WPT + .056, .930); TCM = (.232, .278); TCL = TCA - TCM[1] - .003
def triple_frame(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); a, z0, z1 = wframe(ctx, TCW, TCH, seed, TIMBER, fw=.050, stop=False); f = wf(); zt = TCZ[1]; T(b, -a - .003, a + .003, zt, zt + .050, -WDEP + .002, .010, TIMBER, s("t"), "u", f, r=.008, wear=.004)
    for q in (-1, 1): T(b, *sorted((q * TCM[0], q * TCM[1])), z0 - .003, zt + .002, -WDEP + .003, -.002, TIMBER, s("m", q), "v", f); [bx(b, f, *sorted((q * u0, q * u1)), v0, v1, -.062, -.046, TIMBER, s("st", q, u0, v0), g, r=.002, grime=.6) for u0, u1, v0, v1, g in ((TCM[1] - .003, TCM[1] + .010, z0, zt, "v"), (a - .010, a + .003, z0, zt, "v"), (TCM[1] + .010, a - .010, z0 - .012, z0 + .010, "u"), (TCM[1] + .010, a - .010, zt - .010, zt + .014, "u"))]
    sash(b, mv(f, w=-.012), -TCM[0] - .009, TCM[0] + .009, z0 - .012, zt + .003, 0, TIMBER, s("fx"), st=.040, rt=.040, rb=.048, cols=2, rows=2, t=.036); lites(b, mv(f, w=-.014), np.linspace(-a, a, 8), np.array([zt + .050, z1]), 0, .044, TIMBER, s("tl"), .024)      # seven small top lights
    return done(ctx, module=None, pivot=WPIV, connections=[("casement_left", (-a + .003, WSET + .002, 0), (0, 0, 1)), ("casement_right", (a - .003, WSET + .002, 0), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.9), close=dict(at=(.15, .1, .85), az=-62, pitch=6, dist=1.7), notes="For an opening of 1.40 x 1.30 m: fixed light in the middle, a casement on each side, seven small lights above the transom. Bare weathered timber.")
def _triple_leaf(seed, sg): ctx = Ctx(seed); hung_sash(ctx, TCL - .003, TCZ[0] + .003, TCZ[1] - .003, sg, TIMBER, seed, 1, 2); return done(ctx, module=None, pivot="hinge line, z = 0 at sill level", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-.95), close=dict(at=(sg * .17, 0, .50), az=-62, pitch=6, dist=1.15), notes=f"{'Left' if sg > 0 else 'Right'} casement. Opens outwards about Z by up to {'-' if sg > 0 else '+'}95 degrees.")
triple_left, triple_right = (lambda seed: _triple_leaf(seed, 1)), (lambda seed: _triple_leaf(seed, -1))
