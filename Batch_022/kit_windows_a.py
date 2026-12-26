"""ORRA-0548 to 0553: windows for narrow bays (V2). Openings are the narrow ones of the town houses in Batch_005 and Batch_019."""
from kit_openings import *

def iron_bars(b, f, U, V, w, seed, bar=.018, dp=.032, top=None, glass=GLASS, skip=(), pane=.018):
    """Iron glazing: slender bars, panes set in putty. U, V = edges of the clear field and bar centres; skip = (column, row) fields left open for a vent."""
    h = bar / 2; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); n, m = len(U) - 1, len(V) - 1
    for k, u in enumerate(U[1:-1]): bx(b, f, u - h, u + h, V[0] - .003, (top(u) + .010) if top else V[-1] + .003, w - dp, w, GIRON, s("v", k), "v", r=.002, grime=.5)
    for j, v in enumerate(V[1:-1]): [bx(b, f, U[i] + (h if i else -.003), U[i + 1] - (h if i < n - 1 else -.003), v - h, v + h, w - dp + .0015, w - .0015, GIRON, s("h", i, j), r=.002, grime=.5) for i in range(n)]
    for i in range(n):
        for j in range(m):
            if (i, j) in skip: continue
            a, c, d, e = U[i] + (h if i else 0), U[i + 1] - (h if i < n - 1 else 0), V[j] + (h if j else 0), V[j + 1] - (h if j < m - 1 else 0); P = [(a, d), (c, d)] + ([tuple(p) for p in under(top, a, c)[::-1]] if top and j == m - 1 else [(c, e), (a, e)]); light(b, f, P, w - pane + r.uniform(-.0006, .0006), GIRON, s("g", i, j), glass, s=.007, lap=.004)
def iron_frame_arc(ctx, W_, H_, R_, seed, fw=.042, dp=.055, set_=WSET, m=.020):
    """Iron window frame of flat bars with an arched head: returns the clear half width and the function of the clear upper edge."""
    b = ctx.b; f = wf(set_); s = lambda *k: key_seed(seed, *k); a, H, r_ = off_arc(W_, H_, R_, m); ai, Hi, ri = off_arc(W_, H_, R_, m + fw); zs = H - r_; z0 = WPT
    for q in (-1, 1): bx(b, f, *sorted((q * a, q * ai)), z0, zs, -dp, 0, GIRON, s("j", q), "v", r=.003, grime=.5)
    A, B_ = arch_pts(a, zs, r_, 0, 25), arch_pts(a, zs, r_, fw, 25); B_[0, 1] = B_[-1, 1] = zs; strip(b, f, A, B_, dp - .001, GIRON, s("ar"), -.0005); bx(b, f, -ai - .001, ai + .001, z0, z0 + fw, -dp + .001, -.001, GIRON, s("si"), r=.003, grime=.6)
    t = Buf(); bx(t, f, -a + .003, a - .003, z0 - .002, z0 + .014, -.010, .080, GIRON, s("sl"), r=.002, grime=.7); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .16 * np.clip(set_ - .004 - V[:, 1], 0, 1)]); b.merge(t)      # drip plate
    packing(b, W_, H_, .166, set_ + .075, s("pk"), R_, bottom=WPT); ctx.hull(f, -a, a, z0, zs, -dp, 0); ctx.hulls.append([tuple(P3(f, *p, w)) for p in arch_pts(a, zs, r_, 0, 9) for w in (0, -dp)]); return ai, arc_fn(ai, Hi - ri, ri), z0 + fw

# ---------------------------------------------------------------- 0548 kitchen window with a sideways sliding sash and an awning shutter, 0.80 x 0.70 m
SKW, SKH = .80, .70; SKA = (SKW / 2 - WPL - .046); SKZ = (WPT + .052, SKH - WPT - .046); AWH = (-.076, SKH + .042); AWL, AWB = .698, .900; AWP = (-.0440, .060); AWR, AWG = .620, 50.      # shutter hinge (y, z), length, width; stay foot (y, z); catch radius, opening angle
_ap = np.array([AWH[0] - AWR * math.sin(math.radians(AWG)) + .024 * math.cos(math.radians(AWG)), AWH[1] - AWR * math.cos(math.radians(AWG)) - .024 * math.sin(math.radians(AWG))]); AWS = float(np.linalg.norm(_ap - AWP)); AWQ = math.degrees(math.atan2(_ap[1] - AWP[1], -(_ap[0] - AWP[0])))
def slide_frame(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); a, z0, z1 = wframe(ctx, SKW, SKH, seed, P_DEEP, fw=.046, stop=False); f = wf(); sash(b, mv(f, w=-.008), -a - .003, .021, z0 - .003, z1 + .003, 0, P_DEEP, s("fx"), st=.040, rt=.040, rb=.045, cols=1, rows=2, t=.026)
    for k, (v0, v1) in enumerate(((z0 - .002, z0 + .010), (z1 - .010, z1 + .002))): bx(b, f, .021, a, v0, v1, -.0345, -.008, P_DEEP, s("g", k), r=.002, grime=.6); bx(b, f, -a, a, v0, v1, -.0745, -.0680, P_DEEP, s("h", k), r=.002, grime=.6)      # guides of the sliding sash
    bx(b, f, a - .010, a + .002, z0, z1, -.0345, -.008, P_DEEP, s("i"), "v", r=.002, grime=.6)
    for q in (-1, 1):
        x = q * .30; bx(b, FR, x - .030, x + .030, AWH[1] - .040, AWH[1] + .052, .0, .0350, IRON, 3, "v", r=.002, grime=.8); [sweep(b, [(x + e, -.033, AWH[1] - .024), (x + e, -.052, AWH[1] - .020), (x + e, AWH[0], AWH[1])], .010, .012, (1, 0, 0), IRON, 4, .7) for e in (-.020, .020)]; rod(b, (x - .030, *AWH), (x + .030, *AWH), .0062, IRON, 5, 8)
        x = q * (SKW / 2 + .024); bx(b, FR, x - .016, x + .016, AWP[1] - .035, AWP[1] + .035, 0, .0340, IRON, 6, "v", r=.002, grime=.8); rod(b, (x - .014, *AWP), (x + .014, *AWP), .0050, IRON, 7, 8); [bx(b, FR, x + e - .003, x + e + .003, AWP[1] - .012, AWP[1] + .012, .033, .0525, IRON, 8, r=.002) for e in (-.014, .014)]
    return done(ctx, module=None, pivot=WPIV, connections=[("sash", (.150, WSET + .0365, z0), (-1, 0, 0)), ("shutter_hinge", (0, *AWH), (1, 0, 0)), ("stay_left", (-SKW / 2 - .024, *AWP), (1, 0, 0)), ("stay_right", (SKW / 2 + .024, *AWP), (1, 0, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-58, ground_z=-.95), close=dict(at=(0, 0, .42), az=-62, pitch=8, dist=1.6), notes="For an opening of 0.80 x 0.70 m. The left half is fixed, the right sash slides behind it, so nothing swings into a narrow lane or over a worktop.")
def slide_sash(seed):
    ctx = Ctx(seed); b = ctx.b; H = SKZ[1] - SKZ[0] - .0245; w = SKA + .019; f = (np.array([0, 0, 0.]), FR[1]); sash(b, f, -w / 2, w / 2, .0125, .0125 + H, 0, P_DEEP, seed, st=.040, rt=.040, rb=.045, cols=1, rows=2, t=.028); g = back(f, .028); boss(b, [(0, .016), (.009, .014), (.011, .007), (.006, .004), (.010, 0)], P3(g, -w / 2 + .020, H * .5, 0), g[1][:, 2], 12, BRASS, 4); ctx.hbox(-w / 2, w / 2, 0, .028, .0125, H)
    return done(ctx, module=None, pivot="middle of the lower edge, front face", connections=[("slide", (0, 0, 0), (-1, 0, 0))], view=dict(az=-62, ground_z=-1.0, pad=1.25), close=dict(at=(0, 0, .28), az=-64, pitch=8, dist=.95), notes="Slides 0.31 m to the left (-X).")
def awning_shutter(seed):
    ctx = Ctx(seed); b = ctx.b; f = mv(HF(), -AWB / 2, -AWL - .022, -.016); shutter(b, f, 1, AWB, AWL, seed, "louvre", P_DEEP, w=.016 + .016, t=.032); g = HF()
    for x in (-.30, .30): flat(b, g, [(x - .017, -.30), (x + .017, -.30), (x + .017, -.014), (x - .017, -.014)], .0205, .0048, IRON, 3); [bolt(b, P3(g, x, v, .0205), g[1][:, 2], .0065, 4) for v in (-.045, -.27)]; lathe(b, [(.0066, -.0125), (.0115, -.012), (.0115, .012), (.0066, .0125)], (x, 0, 0), (1, 0, 0), 10, IRON, 5); bx(b, g, x - .0125, x + .0125, -.024, -.004, .004, .0150, IRON, 6, "v", r=.002)
    for q in (-1, 1): x = q * (SKW / 2 + .024); bx(b, g, x - .012, x + .012, -AWR - .016, -AWR + .016, -.0205, -.0150, IRON, 7, "v", r=.002)
    ctx.hbox(-AWB / 2, AWB / 2, -.016, .016, -AWL - .022, -.022); return done(ctx, module=None, pivot="hinge line above the opening, modelled closed (hanging straight down)", connections=[("hinge", (0, 0, 0), (1, 0, 0)), ("stay", (0, .024, -AWR), (1, 0, 0))], view=dict(az=-60, ground_z=-1.6), close=dict(at=(.15, 0, -.35), az=-64, pitch=8, dist=1.15), notes=f"Top-hung louvred shutter. Turn it about X by -{AWG:.0f} degrees: it then stands off as a sun roof on the two stays.")
def awning_stay(seed):
    ctx = Ctx(seed); b = ctx.b; sweep(b, [(0, 0, 0), (0, -AWS * .5, 0), (0, -AWS + .010, 0)], .008, .014, (1, 0, 0), IRON, 3, .75, bevel=.2); lathe(b, [(.0054, -.0042), (.0125, -.004), (.0125, .004), (.0054, .0042)], (0, 0, 0), (1, 0, 0), 12, IRON, 4); lathe(b, [(0, -.0042), (.0110, -.004), (.0110, .004), (0, .0042)], (0, -AWS, 0), (1, 0, 0), 12, IRON, 5); ctx.hbox(-.006, .006, -AWS - .01, .01, -.012, .012)
    return done(ctx, module=None, pivot="axis on the wall; modelled level, pointing to the street", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-20, ground_z=-1.0, pad=1.3), close=dict(at=(0, -AWS * .4, 0), az=-15, pitch=14, dist=.8), notes=f"Stay of the awning shutter, two per window. {AWQ:.0f} degrees about -X = shutter open; upright against the wall when it is shut.")

# ---------------------------------------------------------------- 0549 flush display window with three round-headed lights, 2.30 x 1.95 m, sill 0.50 m
def arched_display(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); W_, H_ = 2.30, 1.95; a, z0, z1 = wframe(ctx, W_, H_, seed, P_DEEP, fw=.068, sillp=.105, stop=False, hull=False); f = wf(); d = WDEP; mw = .058; fw_ = (2 * a - 2 * mw) / 3; rad = fw_ / 2 - .012; zs = z1 - .030 - rad
    X = [(-a + k * (fw_ + mw), -a + k * (fw_ + mw) + fw_) for k in range(3)]
    for k in (0, 1): u = X[k][1]; T(b, u - .005, u + mw + .005, z0 - .004, z1 + .004, -d + .002, -.004, P_DEEP, s("m", k), "v", f, r=.006)
    for k, (c, e) in enumerate(X):
        xm = (c + e) / 2; T(b, c - .003, e + .003, z0 - .003, z0 + .085, -d + .012, -.014, P_DEEP, s("br", k), "u", f, r=.006); th = np.linspace(math.pi, 0, 19); xs = xm + rad * np.cos(th); strip(b, f, np.c_[np.r_[c - .002, xs[1:-1], e + .002], np.full(19, z1 + .002)], np.c_[np.r_[c - .002, xs[1:-1], e + .002], zs + rad * np.sin(th)], .044, P_DEEP, s("sp", k), -.014)      # board cut to a round arch
        [T(b, *sorted((q, q + g)), z0 + .083, zs + .006, -d + .013, -.0145, P_DEEP, s("sd", k, q), "v", f, r=.004) for q, g in ((c - .002, .014), (e + .002, -.014))]; sweep(b, [P3(f, xm + (rad + .012) * math.cos(q), zs + (rad + .012) * math.sin(q), -.012) for q in th], .012, .014, f[1][:, 2], P_DEEP, s("ho", k), .5, bevel=.25)
        g = mv(f, w=-.016); lites(b, g, np.array([xm - rad, xm, xm + rad]), np.array([z0 + .085, z0 + .085 + (zs - z0 - .085) / 2, zs]), 0, .042, P_DEEP, s("l", k), .022, glass=PANE); T(b, xm - rad - .004, xm + rad + .004, zs - .012, zs + .030, -.040, -.004, P_DEEP, s("sb", k), "u", g, r=.004); hub = .085
        P, top = fan_polys_(rad, zs + .014, (xm, zs + .014), np.radians([2, 60, 120, 178]), hub, .020); [light(b, g, p, -.023, P_DEEP, s("f", k, i), PANE) for i, p in enumerate(P)]; c0 = np.array([xm, zs + .014]); [ts(b, P3(g, *(c0 + hub * .95 * np.array([math.cos(q), math.sin(q)])), -.023), P3(g, *(c0 + (rad - .010) * np.array([math.cos(q), math.sin(q)])), -.023), .020, .034, P_DEEP, s("fb", k, q), up=f[1][:, 2], checks=0, r=.004, step=9.) for q in np.radians((60, 120))]
        t2 = np.linspace(math.pi, 0, 11); strip(b, g, np.c_[xm + (hub + .010) * np.cos(t2), c0[1] - .002 + (hub + .010) * np.sin(t2)], np.c_[xm + (hub - .010) * np.cos(t2), c0[1] - .002 + (hub - .010) * np.sin(t2)], .034, P_DEEP, s("hb", k), -.006); light(b, g, ccw(np.c_[xm + (hub - .010) * np.cos(t2), c0[1] + (hub - .010) * np.sin(t2)]), -.023, P_DEEP, s("hg", k), PANE)
    for x in (X[0][1] + mw / 2, X[1][1] + mw / 2, -a - .020, a + .020):      # slender turned columns in front of the posts
        zt = zs + .020; bx(b, f, x - .034, x + .034, z0 - .012, z0 + .030, -.010, .052, P_DEEP, s("cb", x), r=.004, grime=.5); lathe(b, [(0, 0), (.029, 0), (.031, .010), (.026, .022), (.029, .034), (.022, .046), (.0235, .30), (.0190, zt - z0 - .080), (.0255, zt - z0 - .074), (.0255, zt - z0 - .062), (.019, zt - z0 - .056), (.031, zt - z0 - .012), (.031, zt - z0)], P3(f, x, z0 + .030, .020), n=14, mat=P_DEEP, seed=s("cl", x) % 999, grime=.4, along=True); bx(b, f, x - .035, x + .035, zt + .029, zt + .055, -.010, .054, P_DEEP, s("cc", x), r=.004, grime=.5)
    T(b, -a - .06, a + .06, z1 + .012, z1 + .064, -.004, .040, P_DEEP, s("fr"), "u", f, r=.010); T(b, -W_ / 2 + .05, W_ / 2 - .05, .046, .078, -.560, -.066, TIMBER, s("bd"), "u", FR, step=.5); [T(b, x - .020, x + .020, -.12, .047, -.540, -.420, TIMBER, s("bl", x), "v", FR, r=.004) for x in (-.95, 0, .95)]; T(b, -.95, .95, .076, .200, -.540, -.360, TIMBER, s("st"), "u", FR, step=.5)      # display board and step behind the glass
    ctx.hbox(-W_ / 2 + .02, W_ / 2 - .02, WSET, WSET + d, WPT, H_ - WPT); ctx.hbox(-W_ / 2 + .05, W_ / 2 - .05, .200, .560, .046, .078); return done(ctx, module=None, pivot=WPIV, connections=[("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.50), close=dict(at=(.38, .1, 1.35), az=-62, pitch=2, dist=1.9), notes="Shop window for an opening of 2.30 x 1.95 m, sill 0.50 m. Stands flat in the wall, for lanes where the canted ORRA-0049 would stick out 0.46 m. Display board and one step behind the glass. Clear glass: Nanite off, 2 automatic LODs.")
def fan_polys_(rad, zt, c, angs, hub, bar):
    """Fields of a half-round light between rays from its centre."""
    t = np.linspace(0, math.pi, 25); big = np.c_[c[0] + rad * np.cos(t), zt + rad * np.sin(t)]; out = []; c = np.asarray(c, float); h = bar / 2
    for a0, a1 in zip(angs[:-1], angs[1:]): n0, n1 = np.array([math.sin(a0), -math.cos(a0)]), np.array([-math.sin(a1), math.cos(a1)]); p = clip_poly(clip_poly(big, n0, n0 @ c - h), n1, n1 @ c - h); m = (a0 + a1) / 2; d = np.array([math.cos(m), math.sin(m)]); out.append(clip_poly(p, -d, -(d @ c + hub + .010)))
    return out, None

# ---------------------------------------------------------------- 0550 slim iron clerestory with a turning light, 0.55 x 1.90 m, round head
SCW, SCH, SCR = .55, 1.90, .275; SCF = .040; SCZ = (.440, 1.160)                             # rows of the turning light
def slim_clere(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); ai, top, z0 = iron_frame_arc(ctx, SCW, SCH, SCR, seed, SCF, .055); f = wf(); g = mv(f, w=-.010); iron_bars(b, g, np.array([-ai, ai]), np.array([z0, SCZ[0], SCZ[1], 1.500, 9.]), 0, s("b"), .024, .036, top, skip={(0, 1)})
    for z, e in ((SCZ[0] + .012, 1), (SCZ[1] - .012, -1)): boss(b, [(0, .0045), (.013, .0045), (.015, 0)], P3(g, 0, z, -.018), (0, 0, e), 12, IRON, 4)
    for q in (-1, 1): u = sorted((q * (ai + .002), q * (ai - .009))); bx(b, g, *u, SCZ[0] + .013, SCZ[1] - .013, *((-.0410, -.0325) if q < 0 else (-.0030, .0055)), GIRON, s("st", q), "v", r=.001, grime=.6)      # stops: one side in front, the other behind
    return done(ctx, module=None, pivot=WPIV, connections=[("pivot", (0, WSET + .028, SCZ[0] + .0165), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.4), close=dict(at=(0, .1, 1.15), az=-60, pitch=4, dist=1.5), notes="Riveted-iron look, 40 mm bars, for a round-headed opening of 0.55 x 1.90 m as in the narrow chapel. One column of lights; the middle one turns on upright pins. ORRA-0050 is a timber window with two columns and a hopper on top.")
def turn_sash(seed):
    ctx = Ctx(seed); b = ctx.b; w = SCW / 2 - .020 - SCF - .0035; H = SCZ[1] - SCZ[0] - .033; f = (np.array([0, -.014, 0.]), FR[1]); e = .024; s = lambda *k: key_seed(seed, *k); [bx(b, f, *q, -.028, 0, GIRON, s("r", k), gr, r=.002, grime=.5) for k, (q, gr) in enumerate((((-w, -w + e, 0, H), "v"), ((w - e, w, 0, H), "v")))]; [bx(b, f, -w + e, w - e, *q, -.0275, -.0005, GIRON, s("s", k), r=.002, grime=.5) for k, q in enumerate(((0, e), (H - e, H)))]
    iron_bars(b, f, np.array([-w + e, w - e]), np.array([e, H / 2, H - e]), -.001, s("b"), .018, .026, pane=.013); [rod(b, (0, 0, z0), (0, 0, z1), .0065, BRASS, 4, 9) for z0, z1 in ((-.004, .002), (H - .002, H + .004))]; g = back(f, .028); bx(b, g, -w + .004, -w + .020, H / 2 - .035, H / 2 + .035, -.001, .004, BRASS, 5, "v", r=.001); sweep(b, [P3(g, -w + .012, H / 2, .003), P3(g, -w + .012, H / 2, .022), P3(g, -w + .012, H / 2 - .050, .028)], .010, .008, g[1][:, 0], BRASS, 6, .4, bevel=.2); ctx.hbox(-w, w, -.014, .014, 0, H)
    return done(ctx, module=None, pivot="upright axis through the middle, lower edge", connections=[("pivot", (0, 0, 0), (0, 0, 1))], view=dict(az=-62, ground_z=-1.0, pad=1.25), close=dict(at=(0, 0, .36), az=-64, pitch=6, dist=1.15), notes="Turns about Z by up to +80 degrees: right edge into the room, left edge to the street. The other direction is blocked by the stops.")

# ---------------------------------------------------------------- 0551 side-hung round light in iron and brass, 0.70 m
PRO = .35; PRI = .262; PRX = -.294                                                               # radius of the opening, clear radius, hinge x
def port_frame(seed):
    ctx = Ctx(seed); b = ctx.b; O = (0, WSET, 0); ro = PRO - .016; lathe(b, [(PRI, -.072), (ro, -.072), (ro, -.004), (ro - .004, 0), (PRI + .034, .000), (PRI + .030, -.004), (PRI + .030, -.0195), (PRI + .004, -.0195), (PRI, -.0235), (PRI, -.072)], O, (0, -1, 0), 40, GIRON, seed, grime=.5); lathe(b, [(ro - .006, -.069), (PRO + .003, -.069), (PRO + .003, -.044), (ro - .006, -.044), (ro - .006, -.069)], O, (0, -1, 0), 40, PLASTER, seed + 1, grime=.7)      # iron ring with a rebate, mortar packing
    y = WSET - .008; [bx(b, FR, PRX - .030, PRX + .006, *z, -WSET - .001, -WSET + .012, GIRON, 3, r=.002, grime=.6) for z in ((-.082, -.050), (.050, .082))]; rod(b, (PRX, y, -.084), (PRX, y, .084), .0060, BRASS, 4, 9)
    x = .314; bx(b, FR, x - .012, x + .014, -.026, .026, -WSET - .001, -WSET + .012, GIRON, 5, "v", r=.002); boss(b, [(0, .010), (.008, .009), (.011, 0)], (x + .002, WSET - .012, 0), (0, -1, 0), 10, BRASS, 6)
    n = 14; ctx.hulls += [[(q * math.cos(t), y_, q * math.sin(t)) for q in (PRI, ro) for t in (2 * math.pi * k / n, 2 * math.pi * (k + 1) / n) for y_ in (WSET, WSET + .072)] for k in range(n)]
    return done(ctx, module=None, pivot="centre of the round opening on the outer wall face", connections=[("hinge", (PRX, y, 0), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-1.0, pad=1.15), close=dict(at=(0, .1, 0), az=-62, pitch=6, dist=1.05), notes="Cast ring for a round opening of 0.70 m, as in the narrow town houses. ORRA-0051 is a timber ring for 0.80 m whose light turns on a level axle.")
def port_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; c = np.array([-PRX, 0, 0]); r1 = PRI + .026; ri = r1 - .044; f = (c + (0, -.002, 0), FR[1]); lathe(b, [(ri, -.012), (r1 - .003, -.012), (r1, -.009), (r1, .010), (r1 - .004, .014), (ri + .010, .014), (ri, .006), (ri, -.012)], c + (0, -.002, 0), (0, -1, 0), 40, BRASS, seed, grime=.4)
    hub = .062; h = .008; t = np.linspace(0, 2 * math.pi, 65)[:-1]; big = np.c_[ri * np.cos(t), ri * np.sin(t)]
    for k in range(4):                                      # four fields between crossed bars and a middle ring
        a0, a1 = math.pi / 4 + k * math.pi / 2, math.pi / 4 + (k + 1) * math.pi / 2; n0, n1 = np.array([math.sin(a0), -math.cos(a0)]), np.array([-math.sin(a1), math.cos(a1)]); p = clip_poly(clip_poly(big, n0, -h), n1, -h); m = (a0 + a1) / 2; d = np.array([math.cos(m), math.sin(m)]); p = clip_poly(p, -d, -.0585); light(b, f, p, -.001, BRASS, key_seed(seed, "g", k), s=.006, lap=.004)
        dr = np.array([math.cos(a0), math.sin(a0)]); ts(b, P3(f, *(dr * (hub - .002)), .001), P3(f, *(dr * (ri + .004)), .001), .016, .020, BRASS, key_seed(seed, "b", k), up=f[1][:, 2], checks=0, r=.003, step=9.)
    oct_ = np.array([((hub + .019) * math.cos(e), (hub + .019) * math.sin(e)) for e in np.linspace(0, 2 * math.pi, 25)[:-1]]); ringplate(b, (f[0] + f[1][:, 2] * .010, f[1]), oct_, oct_ * ((hub - .008) / (hub + .019)), .019, BRASS, 5, .4); light(b, f, oct_ * ((hub - .008) / (hub + .019)), -.001, BRASS, 6, s=.006, lap=.004)
    [bx(b, FR, -.006, -PRX - r1 + .012, z - .014, z + .014, -.003, .0085, BRASS, 8, r=.002, grime=.4) for z in (-.030, .030)]; lathe(b, [(.0064, -.046), (.0105, -.045), (.0105, .045), (.0064, .046)], (0, 0, 0), n=12, mat=BRASS, seed=9)
    x = -PRX + r1; bx(b, FR, x - .010, x + .010, -.011, .011, -.001, .012, BRASS, 10, r=.002); sweep(b, [(x + .000, -.011, 0), (x + .002, -.026, 0), (x + .000, -.030, -.020), (x - .002, -.030, -.070)], .012, .008, (1, 0, 0), BRASS, 11, .4, bevel=.2)      # turning catch
    m = 12; ctx.hulls.append([(c[0] + r1 * math.cos(2 * math.pi * k / m), y_, r1 * math.sin(2 * math.pi * k / m)) for k in range(m) for y_ in (-.016, .010)]); return done(ctx, module=None, pivot="hinge axis on the left side", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-1.0, pad=1.2), close=dict(at=(-PRX, 0, 0), az=-62, pitch=8, dist=.85), notes="Brass light with crossed bars. Opens outwards about Z by up to -140 degrees.")

# ---------------------------------------------------------------- 0552 single tall leaded light with a coloured border, 0.75 x 2.10 m, round head
def came(b, f, P, w, seed, h=.0085, t=.0075, mat=LEAD): sweep(b, [P3(f, *p, w) for p in P], h, t, f[1][:, 2], mat, seed, .5, bevel=.2)
def quarry(b, f, p, w, seed, glass=GLASS, tilt=.010):
    """One pane of a leaded light, leaning a little so that reflections break up."""
    p = ccw(p); r = np.random.default_rng(seed); tl = r.normal(0, tilt, 2); V = np.c_[p, w + (p - p.mean(0)) @ tl]; m = len(p); k = np.arange(1, m - 1); F = np.stack([0 * k, k, k + 1], 1); u = p / TILE_M[glass] + r.random(2); K = [0, 0, .1, r.random()]; b.add(V @ f[1].T + f[0], F, u[F], K, glass); b.add((V - (0, 0, .003)) @ f[1].T + f[0], F[:, ::-1], u[F[:, ::-1]], K, glass)
def lead_frame(ctx, W_, H_, R_, seed, fw=.055, dep=.085):
    b = ctx.b; f = wf(); a, H, r_ = off_arc(W_, H_, R_, WPL); jambs(b, f, a, H, fw, dep, TIMBER, seed, r_, z0=WPT); packing(b, W_, H_, .166, WSET + dep - .007, key_seed(seed, "pk"), R_, bottom=WPT); t = Buf(); tb(t, f, -a + .003, a - .003, WPT, WPT + .070, -dep - .010, .085, TIMBER, key_seed(seed, "si"), checks=1, step=.2, r=.008, grime=.65, moss=.1); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .22 * np.clip(WSET - .01 - V[:, 1], 0, 1) * (V[:, 2] > WPT + .035)]); b.merge(t)
    ctx.hull(f, -a, a, WPT, H - r_, -dep, 0); ctx.hulls.append([tuple(P3(f, *p, w)) for p in arch_pts(a, H - r_, r_, 0, 9) for w in (0, -dep)]); return f, off_arc(W_, H_, R_, WPL + fw), WPT + .070
def tall_leaded(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); W_, H_, R_ = .75, 2.10, .375; f, (ai, Hi, ri), zb = lead_frame(ctx, W_, H_, R_, seed); w0 = -.045; bw = .052; zs = Hi - ri; top = arc_fn(ai, zs, ri); a2, H2, r2 = off_arc(2 * ai, Hi, ri, bw); ins = np.array([(-a2, zb + bw), (a2, zb + bw)] + [tuple(p) for p in arch_pts(a2, H2 - r2, r2, 0, 21)[::-1]])
    ph, pw_ = .150, 2 * a2 / 4                              # quarries in a running bond
    rows = int(math.ceil((H2 - zb - bw) / ph))
    for j in range(rows):
        for i in range(-3, 4):
            c0 = i * pw_ + (pw_ / 2 if j % 2 else 0); q = rect(c0 - 0, c0 + pw_, zb + bw + j * ph, zb + bw + (j + 1) * ph)
            for e0, e1 in zip(ins, np.roll(ins, -1, 0)):
                d = e1 - e0; q = clip_poly(q, (d[1], -d[0]), d[1] * e0[0] - d[0] * e0[1]) if q is not None else None
                if q is None or len(q) < 3: break
            if q is None or len(q) < 3 or poly_area(q) < 2e-5: continue
            quarry(b, f, q, w0, s("q", i, j)); x = c0
            if abs(x) < a2 - .006:                          # upright cames of this course
                v0, v1 = zb + bw + j * ph, min(zb + bw + (j + 1) * ph, float(np.interp(x, ins[2:][::-1, 0], ins[2:][::-1, 1]))); v1 - v0 > .012 and came(b, f, [(x, v0), (x, v1)], w0 - .001, s("cv", i, j) % 997)
        if j: z = zb + bw + j * ph; e = a2 if z < H2 - r2 else math.sqrt(max(r2 * r2 - (z - H2 + r2) ** 2, 0)); e > .02 and came(b, f, [(-e, z), (e, z)], w0 - .0004, s("ch", j) % 997)
    n = 11; zz = np.linspace(zb + bw, zs, n + 1); th = np.linspace(math.pi, 0, 14); Cc = (0, zs)
    for q in (-1, 1):
        for k, (c, d) in enumerate(zip(zz[:-1], zz[1:])): quarry(b, f, rect(*sorted((q * a2, q * (ai + .006))), c, d), w0, s("b", q, k), G_AMBER if (k % 4) == 3 else G_SEA, .006); k and came(b, f, [(q * a2, c), (q * (ai + .004), c)], w0 - .001, 5)
    for k, (c, d) in enumerate(zip(th[:-1], th[1:])): P = [(r_ * math.cos(e), zs + r_ * math.sin(e)) for r_, es in ((r2, (c, d)), (ri + .006, (d, c))) for e in es]; quarry(b, f, P, w0, s("ba", k), G_AMBER if k in (4, 8) else G_SEA, .006); came(b, f, [(r2 * math.cos(c), zs + r2 * math.sin(c)), ((ri + .004) * math.cos(c), zs + (ri + .004) * math.sin(c))], w0 - .001, 6)
    xb = np.linspace(-ai - .006, ai + .006, 7); [quarry(b, f, rect(c, d, zb - .006, zb + bw), w0, s("bb", k), G_AMBER if k in (0, 5) else G_SEA, .006) for k, (c, d) in enumerate(zip(xb[:-1], xb[1:]))]; [came(b, f, [(c, zb), (c, zb + bw)], w0 - .001, 7) for c in xb[1:-1]]
    came(b, f, [(-a2, zb + bw), (a2, zb + bw)], w0 + .001, 8, .011, .009); came(b, f, [(-a2, zb + bw), (-a2, zs)] + [(r2 * math.cos(e), zs + r2 * math.sin(e)) for e in np.linspace(math.pi, 0, 21)[1:-1]] + [(a2, zs), (a2, zb + bw)], w0 + .001, 9, .011, .009)
    for z in (.46, .86, 1.26, 1.66): h = ai if z < zs else math.sqrt(max(ri ** 2 - (z - zs) ** 2, 0)); rod(b, P3(f, -h - .006, z, w0 - .014), P3(f, h + .006, z, w0 - .014), .0055, IRON, 5, 6, grime=.7)
    return done(ctx, module=None, pivot=WPIV, connections=[("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.9), close=dict(at=(0, .1, 1.45), az=-64, pitch=4, dist=1.5), notes="Fixed light for the round-headed opening of 0.75 x 2.10 m in the stone chapel. No mullion: one tall field of oblong panes in a running bond, a border of sea-green and amber glass, four saddle bars. ORRA-0052 has two lights with diamond panes.")

# ---------------------------------------------------------------- 0553 box sash window, 0.90 x 1.10 m
BSW, BSH = .90, 1.10; BSF = .058; BSA = BSW / 2 - WPL - BSF; BZ0, BZ1 = WPT + BSF + .006, BSH - WPT - BSF; BZM = (BZ0 + BZ1) / 2; BSD = .110
def box_frame(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); a, z0, z1 = wframe(ctx, BSW, BSH, seed, P_CREAM, fw=BSF, dep=BSD, stop=False); f = wf()
    for q in (-1, 1):
        for k, (w0, w1, d) in enumerate(((-.0085, -.001, .016), (-.0520, -.0445, .012), (-.0960, -.0880, .014))): bx(b, f, *sorted((q * (a + .004), q * (a - d))), z0, z1, w0, w1, P_CREAM, s("b", q, k), "v", r=.002, grime=.55)      # beads that guide the two sashes
        lathe(b, [(.0045, -.0065), (.021, -.0065), (.018, 0), (.021, .0065), (.0045, .0065)], P3(f, q * (a - .001), z1 - .070, -.070), (1, 0, 0), 14, BRASS, 4);
    for k, (w0, w1, v0, v1) in enumerate(((-.0084, -.0011, z1 - .014, z1 + .004), (-.0959, -.0881, z1 - .014, z1 + .004), (-.0959, -.0881, z0 - .012, z0 + .010))): bx(b, f, -a + .014, a - .014, v0, v1, w0, w1, P_CREAM, s("t", k), r=.002, grime=.55)
    return done(ctx, module=None, pivot=WPIV, connections=[("upper_sash", (0, WSET + .0095, BZM - .018), (0, 0, -1)), ("lower_sash", (0, WSET + .0530, BZ0 + .001), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.9), close=dict(at=(0, .1, .60), az=-62, pitch=6, dist=1.5), notes="Box frame for the most common narrow opening, 0.90 x 1.10 m. Two sashes slide up and down past each other: nothing swings, so it works behind closed shutters and above a flower box. ORRA-0053 has two side-hung casements.")
def upper_sash(seed):
    ctx = Ctx(seed); b = ctx.b; a = BSA - .0025; H = BZ1 - BZM + .018 - .003; f = (np.zeros(3), FR[1]); sash(b, f, -a, a, 0, H, 0, P_CREAM, seed, st=.040, rt=.042, rb=.034, cols=2, rows=2, t=.033); ctx.hbox(-a, a, 0, .033, 0, H); [sweep(b, curve((q * (a - .020), .0165, .002), (q * (a - .020), .0165, -.030), (q * (a - .032), .0165, -.046), 5), .030, np.linspace(.040, .014, 5), (0, 1, 0), P_CREAM, 4, .45, bevel=.1) for q in (-1, 1)]
    return done(ctx, module=None, pivot="middle of the lower edge, street face", connections=[("slide", (0, 0, 0), (0, 0, -1))], view=dict(az=-62, ground_z=-1.3, pad=1.2), close=dict(at=(0, 0, .24), az=-64, pitch=8, dist=1.1), notes="Outer sash with four panes and small horns. Slides down by up to 0.40 m.")
def lower_sash(seed):
    ctx = Ctx(seed); b = ctx.b; a = BSA - .0025; H = BZM - BZ0 + .016; f = (np.zeros(3), FR[1]); sash(b, f, -a, a, 0, H, 0, P_CREAM, seed, st=.040, rt=.034, rb=.066, cols=2, rows=1, t=.033); ctx.hbox(-a, a, 0, .033, 0, H); g = back(f, .033); [sweep(b, [P3(g, x, .046, .0), P3(g, x, .042, .014), P3(g, x, .028, .018)], .050, .005, g[1][:, 0], BRASS, 4, .4, bevel=.2) for x in (-.16, .16)]; boss(b, [(0, .008), (.016, .007), (.018, 0)], (0, .017, H), (0, 0, 1), 14, BRASS, 5); sweep(b, [(0, .017, H + .008), (0, .000, H + .012), (0, -.018, H + .010)], .016, .006, (1, 0, 0), BRASS, 6, .4)
    return done(ctx, module=None, pivot="middle of the lower edge, street face", connections=[("slide", (0, 0, 0), (0, 0, 1))], view=dict(az=-62, ground_z=-.95, pad=1.2), close=dict(at=(0, 0, .26), az=-64, pitch=8, dist=1.1), notes="Inner sash with two panes, two brass lifts and a brass fastener. Slides up by up to 0.36 m.")
