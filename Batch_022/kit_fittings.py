"""ORRA-0554 to 0560 and ORRA-1054 to 1060: shutters, blinds, ledges, roof lights, grilles and transom lights for narrow and wide bays."""
from kit_windows_b import *
from kit_doors_b import fan_polys

def twist(b, p0, p1, s, turns, mat=GIRON, seed=0, plain=.16, n=9):
    """Square bar, twisted in its middle part, plain at both ends."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); B = basis(p1 - p0); q = np.r_[0, np.linspace(plain, 1 - plain, max(4, int(turns * n))), 1]; a = np.interp(q, [0, plain, 1 - plain, 1], [0, 0, turns * 2 * math.pi, turns * 2 * math.pi]) + math.pi / 4; loft_out(b, [[p0 + (p1 - p0) * t + (B[:, 0] * math.cos(e + k * math.pi / 2) + B[:, 1] * math.sin(e + k * math.pi / 2)) * s / math.sqrt(2) for k in range(4)] for t, e in zip(q, a)], mat, seed, .5)
def plants(b, x0, x1, y0, y1, z, seed, n=8, R_=.10, size=.032, flowers=16, tall=.17, mat=P_CREAM):
    """Low bushes with small pale blossoms on stalks."""
    r = np.random.default_rng(seed)
    for k, x in enumerate(np.linspace(x0, x1, n) if n > 1 else [(x0 + x1) / 2]): leaf_blob(b, (x, r.uniform(y0, y1), z), 44, key_seed(seed, "l", k), R_ * r.uniform(.85, 1.2), size, .9, shade=r.uniform(.25, .75), ymax=-.003)
    for k in range(flowers): p = np.array([r.uniform(x0, x1), r.uniform(y0, y1), z]); t = p + (r.normal(0, .022), r.normal(-.012, .018), tall * r.uniform(.7, 1.15)); tube(b, [p, (p + t) / 2 + (r.normal(0, .006), 0, 0), t], .0017, MOSS, 5, k, caps=False); leaf_blob(b, t, 5, key_seed(seed, "f", k), .010, .016, .5, mat, .6, -.003)

# ---------------------------------------------------------------- 0554 shutters in four narrow leaves that fold up beside the window, 0.90 x 1.10 m
FSW, FSH = .90 / 2 + HGX - .002, 1.10 - .030; FSL = FSW / 2; FSY = .0185; FST = .028               # half the opening, height; width of one leaf; fold line behind the middle plane
def _fold(seed, sg, outer):
    """First leaf (outer = 0) hangs on the wall, second leaf (outer = 1) on the first. sg = +1: left side of the window, reaches towards +X when closed.
    The first leaf is turned to its open position (flat on the wall) at the end."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); W_ = FSL; H = FSH; t = FST; y0 = -FSY if outer else 0.; f = (np.array([0, y0, 0.]), FR[1]); w = t / 2; u = lambda a, c: sorted((sg * a, sg * c)); st = .038; e = .0015 if outer else .004; x1 = W_ - .0015
    for k, (a, c) in enumerate(((e, e + st), (x1 - st, x1))): T(b, *u(a, c), 0, H, -w, w, P_DEEP, s("s", k), "v", f, r=.004, wear=.003)
    R_ = ((0, .070), (.300, .345), (H - .052, H)); a, c = u(e + st, x1 - st); [T(b, a, c, *q, -w + .0007, w - .0007, P_DEEP, s("r", k), "u", f, r=.004) for k, q in enumerate(R_)]; T(b, a - .004, c + .004, .066, .304, -.007, .007, P_DEEP, s("p"), "v", f, r=.002)
    n = 18; z = np.linspace(.345, H - .052, n + 1); p = z[1] - z[0]; [box(b, (c - a + .008, .040, .007), P3(f, (a + c) / 2, q + p / 2, 0), f[1] @ rot("x", math.radians(-50)), P_DEEP, s("l", k), r=.0016, grime=.5) for k, q in enumerate(z[:-1])]
    if not outer:
        for q in (.15, H - .15): strap_hinge(b, f, 0, q, W_ * .66, w, s("h", q) % 97, .0085, .028, sg, 2)
        [lathe(b, [(.0045, 0), (.0070, .001), (.0070, .021), (.0045, .022)], (sg * W_, FSY, q + d), n=9, mat=IRON, seed=5, grime=.7) for q in (.12, H / 2, H - .16) for d in (0., .046)]; [bx(b, FL, *u(W_ - .022, W_ - .002), w - .0012, w + .0026, q + d + .002, q + d + .020, IRON, 6, r=.0008) for q in (.12, H / 2, H - .16) for d in (0., .046)]
    else:
        for q in (.12, H / 2, H - .16): lathe(b, [(0, .0225), (.0068, .0232), (.0068, .0448), (0, .0455)], (0, 0, q), n=9, mat=IRON, seed=5, grime=.7); bx(b, FL, *u(.002, .024), -FSY + w - .0012, -FSY + w + .0026, q + .0245, q + .0435, IRON, 6, r=.0008)
        x = sg * (W_ - .020); g = back(f, w); ring(b, P3(f, x, .62, w + .012), .017, .003, f[1][:, 2], BRASS, 7, 14, 6); boss(b, [(0, .013), (.005, .012), (.008, .003), (.010, 0)], P3(f, x, .62 + .016, w), f[1][:, 2], 9, BRASS, 8)
    if not outer: b.deform(lambda V: V * (-1, -1, 1))
    ctx.hbox(*(u(0, W_) if outer else sorted((0, -sg * W_))), y0 - w, y0 + w, 0, H); side = "left" if sg > 0 else "right"
    return done(ctx, module=None, pivot="fold line on the back of the first leaf" if outer else "hinge line, lower edge; modelled open, flat on the wall", connections=[("hinge", (0, 0, 0), (0, 0, 1))] + ([] if outer else [("fold", (-sg * W_, -FSY, 0), (0, 0, 1)), ("pin_low", (0, 0, .15), (0, 0, 1)), ("pin_high", (0, 0, H - .15), (0, 0, 1))]), view=dict(az=-60, ground_z=-.9), close=dict(at=(sg * .11, 0, .62), az=-62, pitch=6, dist=1.05), notes=(f"Second leaf of the {side} side. Attach it to the `fold` point of the first leaf: 0 degrees = folded onto it, {'-' if sg > 0 else '+'}180 degrees = closed." if outer else f"First leaf of the {side} side, hangs on two wall pins ORRA-0554_FoldShutter_WallPin. Modelled open; {'+' if sg > 0 else '-'}180 degrees about Z closes it. Folded up, one side needs 0.24 m of wall beside the window; the undivided leaf ORRA-0054 needs 0.50 m."))
fold_l1, fold_r1, fold_l2, fold_r2 = (lambda s: _fold(s, 1, 0)), (lambda s: _fold(s, -1, 0)), (lambda s: _fold(s, 1, 1)), (lambda s: _fold(s, -1, 1))
def wall_pin(seed):
    ctx = Ctx(seed); b = ctx.b; f = frame((0, -HGY, 0), (0, -1, 0)); flat(b, f, [(-.018, -.075), (.018, -.075), (.018, .030), (.010, .042), (-.010, .042), (-.018, .030)], .006, .006, GIRON, 3); [bolt(b, P3(f, 0, v, .006), f[1][:, 2], .0078, 4, GIRON) for v in (-.060, .022)]
    sweep(b, [P3(f, 0, -.034, .004), P3(f, 0, -.034, -HGY + .008)], .015, np.array([.022, .013]), (1, 0, 0), GIRON, 5, .5, bevel=.2); lathe(b, [(0, -.043), (.0095, -.043), (.0095, -.0245), (.0058, -.0235), (.0058, .021), (.0035, .025), (0, .026)], (0, 0, 0), n=10, mat=IRON, seed=6, grime=.6); ctx.hbox(-.018, .018, -.010, -HGY, -.075, .042)
    return done(ctx, module=None, pivot="hinge line, at the height of the strap hinge", connections=[("wall", (0, -HGY, 0), (0, 1, 0)), ("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-55, ground_z=-.4, pad=1.6), close=dict(at=(0, .02, -.01), az=-50, pitch=16, dist=.40), notes="Screwed plate with a hinge pin 52 mm in front of the wall, two per hanging leaf; fits every shutter of rows 0554, 0555, 1054 and 1055. Strap heights: see the `pin` rows of the README.")

# ---------------------------------------------------------------- 0555 closed pair of riveted sheet iron with a turning rod lock, 0.90 x 1.10 m
ISW, ISH = .90 / 2 + HGX - .003, 1.10 - .030
def _sheet(seed, sg):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = HF(); W_, H = ISW, ISH; u = lambda a, c: sorted((sg * a, sg * c)); e = .004; bw = .036
    bx(b, f, *u(e, W_), 0, H, -.0025, .0010, GIRON, s("sh"), "v", r=.0008, grime=.5); mid = (.355, .391); rw = [(0, bw), mid, (H - bw, H)]
    for k, (a, c) in enumerate(((e, e + bw), (W_ - bw, W_))): bx(b, f, *u(a, c), .0002, H - .0002, .0005, .0075, GIRON, s("v", k), "v", r=.0015, grime=.5); rivets(b, [P3(f, sg * (a + c) / 2, z, .0075) for z in np.linspace(.018, H - .018, 11)], f[1][:, 2], .0070, 3)
    for k, (c, d) in enumerate(rw): bx(b, f, *u(e + bw, W_ - bw), c + .0004, d - .0004, .0005, .0068, GIRON, s("h", k), r=.0015, grime=.5); rivets(b, [P3(f, sg * x, (c + d) / 2, .0068) for x in np.linspace(e + bw + .040, W_ - bw - .040, 4)], f[1][:, 2], .0070, 4)
    a, c = u(e + bw, W_ - bw); xm = (a + c) / 2                                            # raised field above, pressed cross ribs below
    q = rect(a + .035, c - .035, mid[1] + .035, H - bw - .035); prism(b, q, (f[0] + f[1][:, 2] * .0050, f[1]), .0045, GIRON, s("f"), math.pi / 2, grime=.45); prism(b, mitre(q, .030), (f[0] + f[1][:, 2] * .0085, f[1]), .0040, GIRON, s("g"), math.pi / 2, grime=.4)
    for k, (p0, p1) in enumerate((((a + .012, bw + .014), (c - .012, mid[0] - .014)), ((a + .012, mid[0] - .014), (c - .012, bw + .014)))): d = unit(np.array(p1) - p0); n_ = np.array([-d[1], d[0]]) * .013; flat(b, f, [np.array(p0) - n_, np.array(p1) - n_, np.array(p1) + n_, np.array(p0) + n_], .0034 + .0026 * k, .0032, GIRON, 5 + k)
    boss(b, [(0, .014), (.018, .012), (.026, .005), (.028, 0)], P3(f, xm, (bw + mid[0]) / 2, .0050), f[1][:, 2], 14, GIRON, 7)
    for z in (.16, H - .16): strap_hinge(b, f, 0, z, W_ * .72, .0072, s("st", z) % 97, .0085, .034, sg, 3)
    if sg > 0: bx(b, f, W_ - .016, W_ + .026, .010, H - .010, .0074, .0110, GIRON, 8, "v", r=.001); rivets(b, [P3(f, W_ - .008, z, .0110) for z in np.linspace(.06, H - .06, 7)], f[1][:, 2], .0065, 9)
    else:
        x = -(W_ - .055); rod(b, P3(f, x, -.022, .0175), P3(f, x, H + .010, .0175), .0070, IRON, 9, 9); [bx(b, f, x - .016, x + .016, z - .012, z + .012, .0066, .0275, GIRON, 10, r=.003) for z in (.10, .44, .70, H - .10)]; boss(b, [(0, .016), (.016, .014), (.018, 0)], P3(f, x, .57, .0165), f[1][:, 2], 12, BRASS, 11); sweep(b, [P3(f, x, .57, .028), P3(f, x + .050, .568, .032), P3(f, x + .115, .562, .030)], .012, np.array([.018, .013, .011]), f[1][:, 2], BRASS, 12, .4, bevel=.3)      # rod lock with a lever
    ctx.hbox(*u(0, W_), -.004, .012, 0, H); return done(ctx, module=None, pivot="hinge line, lower edge; modelled closed", connections=[("hinge", (0, 0, 0), (0, 0, 1)), ("pin_low", (0, 0, .16), (0, 0, 1)), ("pin_high", (0, 0, H - .16), (0, 0, 1))], view=dict(az=-60, ground_z=-.9), close=dict(at=(sg * .28, 0, .62), az=-60, pitch=8, dist=1.25), notes=("Left leaf with the cover strip." if sg > 0 else "Right leaf with the rod lock: it closes first, the rod reaches 22 mm below the leaf into the sill and 10 mm above it.") + " Sheet iron on flat bars, for stores and boiler rooms. ORRA-0055 is a pair of plank leaves with a loose bar.")
sheet_left, sheet_right = (lambda seed: _sheet(seed, 1)), (lambda seed: _sheet(seed, -1))

# ---------------------------------------------------------------- 0556 blind with upright turning fins, 0.90 x 1.10 m
VFN = 9; VFA = .45 - WPL - .046; VFW = .0478; VFP = 2 * (VFA - VFW - .0017) / (VFN - 1); VFX = [-VFA + VFW + .0017 + VFP * k for k in range(VFN)]; VFY = .024; VFZ = (WPT + .064, 1.10 - WPT - .064); VFR = .030      # pitch of the fins, axle depth, clear height, radius of the crank
def fin_frame(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = wf(-.004); a, H = .45 - WPL, 1.10 - WPT; d = .060
    for q in (-1, 1): T(b, *sorted((q * a, q * (a - .046))), WPT, H, -d, 0, P_DEEP, s("j", q), "v", f)
    T(b, -a + .046, a - .046, WPT, VFZ[0], -d + .001, -.001, P_DEEP, s("b"), "u", f); T(b, -a + .046, a - .046, VFZ[1], H, -d + .001, -.001, P_DEEP, s("t"), "u", f); T(b, -a - .004, a + .004, H - .032, H - .002, -.010, .026, P_DEEP, s("dr"), "u", f, r=.007)      # drip board
    for x in VFX: [boss(b, [(0, .004), (.0075, .004), (.0095, 0)], (x, VFY, z), (0, 0, e), 9, BRASS, 3) for z, e in ((VFZ[0], 1), (VFZ[1], -1))]
    [bolt(b, P3(f, q * (a - .023), z, 0), f[1][:, 2], .0065, 4) for q in (-1, 1) for z in (.10, .55, 1.00)]; ctx.hbox(-a, -a + .046, -.004, d, WPT, H); ctx.hbox(a - .046, a, -.004, d, WPT, H); ctx.hbox(-a, a, -.004, d, WPT, VFZ[0]); ctx.hbox(-a, a, -.004, d, VFZ[1], H)
    return done(ctx, module=None, pivot=WPIV, connections=[(f"fin_{k + 1}", (x, VFY, VFZ[0] + .004), (0, 0, 1)) for k, x in enumerate(VFX)] + [("link_bar", (0, VFY, VFZ[0] + .040), (1, 0, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62, ground_z=-.9), close=dict(at=(-.08, .0, .50), az=-60, pitch=10, dist=1.2), notes="Frame in the plane of the wall for an opening of 0.90 x 1.10 m; the window sits behind it. Nine upright fins turn on brass pins: they shut out the low sun and still let you look along the street. ORRA-0056 has 17 level blades.")
def fin(seed):
    ctx = Ctx(seed); b = ctx.b; H = VFZ[1] - VFZ[0] - .008; w = VFW; t = .0065; p = np.array([(-w, 0), (-w * .72, -t * .8), (0, -t), (w * .72, -t * .8), (w, 0), (w * .72, t * .8), (0, t), (-w * .72, t * .8)]); loft_out(b, [np.c_[p * (.97 if z in (0, H) else 1), np.full(8, z)] for z in (0, .003, H * .33, H * .66, H - .003, H)], P_DEEP, seed, .45); [rod(b, (0, 0, a), (0, 0, c), .0045, BRASS, 3, 8) for a, c in ((-.006, .004), (H - .004, H + .006))]
    boss(b, [(0, .005), (.005, .004), (.006, 0)], (0, t * .9, .036), (0, 1, 0), 8, BRASS, 4); sweep(b, [(0, t * .8, .036), (0, VFR, .036)], .008, .004, (1, 0, 0), BRASS, 5, .4); rod(b, (0, VFR, .030), (0, VFR, .0425), .0035, BRASS, 6, 7); ctx.hbox(-w, w, -t, t, 0, H)
    return done(ctx, module=None, pivot="upright axis, lower edge of the fin", connections=[("axis", (0, 0, 0), (0, 0, 1)), ("crank", (0, VFR, .040), (0, 0, 1))], view=dict(az=-50, ground_z=-1.0, pad=1.2), close=dict(at=(0, 0, .10), az=60, pitch=16, dist=.75), notes="Use it nine times. Modelled at 0 degrees; turn all fins by the same angle about Z: 8 degrees = closed, neighbours lap by 11 mm, 80 degrees = open, either way. At less than 5 degrees they would touch. The crank points into the room.")
def fin_link(seed):
    ctx = Ctx(seed); b = ctx.b; L_ = VFX[-1] + .012; bx(b, FL, -L_, L_, -.006, .006, .0, .0045, BRASS, 3, r=.001, grime=.45); [lathe(b, [(0, .0), (.0055, .0), (.0055, .0026), (0, .0030)], (x, 0, .0044), n=8, mat=BRASS, seed=4) for x in VFX]; boss(b, [(0, .026), (.007, .024), (.009, .017), (.005, .009), (.007, 0)], (VFX[4] + VFP / 2, 0, .004), (0, 0, 1), 12, BRASS, 5); ctx.hbox(-L_, L_, -.006, .006, 0, .03)
    return done(ctx, module=None, pivot="middle of the bar, on the line of the cranks", connections=[("cranks", (0, 0, 0), (1, 0, 0))], view=dict(az=60, ground_z=-1.0, pad=1.15), close=dict(at=(0, 0, .01), az=60, pitch=24, dist=.75), notes=f"Joins the nine fins. When the fins stand at angle a it moves from the pin line by -{VFR * 1000:.0f} mm x sin a along X and {VFR * 1000:.0f} mm x cos a into the room.")

# ---------------------------------------------------------------- 0557 half-round iron basket, 0.60 m wide
def basket(seed):
    ctx = Ctx(seed); b = ctx.b; X, Y, H = .300, .262, .235; pl = lambda q, k=1., dz=0.: np.array([X * k * math.cos(q), -.012 - Y * k * math.sin(q), dz]); A = np.linspace(0, math.pi, 25); prof = np.array([(1., 0), (1.03, -.05), (1.0, -.11), (.84, -.18), (.50, -.228), (.26, -.240)])
    for z, k, h, m in ((.008, 1.0, .030, 4), (-.110, 1.012, .016, 5)): P = [pl(q, k, z) for q in A]; sweep(b, P, h, .0065, (0, 0, 1), GIRON, m, .5)
    q9 = np.linspace(.10, math.pi - .10, 13)
    for k, q in enumerate(q9): n = unit(pl(q) - pl(q, .5)); side = np.cross((0, 0, 1.), n); sweep(b, [pl(q, r_, z) - n * .0062 for r_, z in np.r_[[(1., .020)], prof]], .012, .006, side, GIRON, 6 + k, .5); rivets(b, [pl(q, 1., .008) + n * .0032], n, .0068, 7)
    sweep(b, [(-X - .002, -.0065, .008), (X + .002, -.0065, .008)], .030, .0065, (0, 0, 1), GIRON, 8, .5); sweep(b, [(-X * .5, -.0065, -.238), (X * .5, -.0065, -.238)], .022, .0065, (0, 0, 1), GIRON, 9, .5); [sweep(b, [(x, -.0062, .010), (x, -.0062, -.240)], .012, .006, (1, 0, 0), GIRON, 10, .5) for x in (-.18, 0, .18)]
    for x in (-.24, .24): flat(b, FR, [(x - .020, -.010), (x + .020, -.010), (x + .020, .060), (x + .010, .074), (x - .010, .074), (x - .020, .060)], .0052, .0052, GIRON, 11); bolt(b, (x, -.0052, .050), (0, -1, 0), .0080, 12, GIRON)
    prf = np.r_[[(.955, .012)], prof[:-1] * (.955, 1) + (0, .008), [(.02, -.232)]]; G = np.array([[pl(q, r_, z) + (0, -.004, 0) for r_, z in prf[::-1]] for q in np.linspace(0, math.pi, 23)]); skin(b, G, ROPE, 13, .010, .7, moss=.35, shade=.25); skin(b, np.array([[(X * j * k_, -.0185, z) for k_, z in ((.95, .012), (.97, -.045), (.945, -.105), (.79, -.172), (.47, -.222), (.12, -.232))] for j in np.linspace(-1, 1, 5)])[::-1], ROPE, 14, .006, .8, shade=.25)      # coir lining
    th = np.linspace(0, math.pi, 17); prism(b, ccw([(X * .93 * math.cos(q), -.014 - Y * .93 * math.sin(q)) for q in th]), (np.array([0, 0, -.018]), I3), .02, MOSS, 15, grime=1.); plants(b, -.20, .20, -.17, -.07, -.015, key_seed(seed, "p"), 6, .105, .034, 16, .16)
    r = np.random.default_rng(seed)
    for k, q in enumerate(np.linspace(.35, math.pi - .35, 7)): leaf_blob(b, pl(q, 1.03, -.02 - r.uniform(0, .05)), 15, key_seed(seed, "t", k), .06, .026, -.6, shade=.35, ymax=-.003)
    ctx.hulls.append([tuple(pl(q, r_, z)) for q in np.linspace(0, math.pi, 7) for r_, z in ((1., .02), (1., -.11), (.4, -.24))]); return done(ctx, module=None, pivot="wall face in the middle, z = 0 at the upper band", connections=[("wall", (0, 0, 0), (0, 1, 0)), ("sill", (0, 0, .12), (0, 0, 1))], view=dict(az=-56, ground_z=-.9, pad=1.1), close=dict(at=(0, -.15, -.04), az=-52, pitch=20, dist=1.0), notes="Fits under narrow windows from 0.70 m: hang it 0.12 m below the sill. Bolted to the wall, 0.28 m deep, coir lining. ORRA-0057 is a wooden box of 1.00 m on a ledge.")

# ---------------------------------------------------------------- 0558 small roof light with a hinged sash, 0.50 x 1.00 m
RLW, RLD, RLK, RLT = .50, 1.00, .105, .034                                                       # clear width and length, kerb height and thickness
def light_kerb(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); W_, D_, t, K = RLW, RLD, RLT, RLK
    for x0, x1 in ((-t, 0), (W_, W_ + t)): T(b, x0, x1, -t, D_ + t, -.16, K, TIMBER, s("a", x0), "v", FL, r=.004)
    for y0, y1 in ((-t, 0), (D_, D_ + t)): T(b, 0, W_, y0, y1, -.159, K - .001, TIMBER, s("b", y0), "u", FL, r=.004)
    o = t + .0032; h = .072                                 # lead: upstands and aprons lying on the covering
    for x0, x1, n_ in ((-o, -t + .0004, -1), (W_ + t - .0004, W_ + o, 1)): bx(b, FL, x0, x1, -o, D_ + o, .002, h, LEAD, s("u", x0), "v", r=.0012, grime=.5)
    for y0, y1 in ((-o, -t + .0004), (D_ + t - .0004, D_ + o)): bx(b, FL, -t, W_ + t, y0, y1, .002, h - .001, LEAD, s("v", y0), "u", r=.0012, grime=.5)
    r = np.random.default_rng(seed); wav = lambda x, y: .0035 + .0025 * math.sin(x * 21 + 1) * math.sin(y * 17)
    def apron(x0, x1, y0, y1, k, dz): X, Y = np.linspace(x0, x1, max(4, int((x1 - x0) / .05))), np.linspace(y0, y1, max(4, int((y1 - y0) / .05))); skin(b, np.array([[(x, y, wav(x, y) + dz) for y in Y] for x in X]), LEAD, k, .003, .5)
    apron(-o - .15, -o + .001, -o - .002, D_ + o + .002, 3, .0); apron(W_ + o - .001, W_ + o + .15, -o - .002, D_ + o + .002, 4, .0); apron(-o - .17, W_ + o + .17, -o - .19, -o + .001, 5, .0045); apron(-o - .17, W_ + o + .17, D_ + o - .001, D_ + o + .17, 6, .0045)
    for x in (.09, W_ - .09): bx(b, FL, x - .018, x + .018, D_ + t - .002, D_ + t + .012, h + .002, K + .004, GIRON, 7, r=.002)
    ctx.hbox(-t, 0, -t, D_ + t, -.16, K); ctx.hbox(W_, W_ + t, -t, D_ + t, -.16, K); ctx.hbox(0, W_, -t, 0, -.16, K); ctx.hbox(0, W_, D_, D_ + t, -.16, K)
    return done(ctx, module=None, pivot="lower left corner of the clear opening on top of the roof covering; +Y runs up the slope", connections=[("sash", (W_ / 2, D_ + t + .006, K + .010), (1, 0, 0)), ("roof", (0, 0, 0), (0, 0, -1))], view=dict(az=-58, eye=1.6, ground_z=-.17), close=dict(at=(.25, .1, .08), az=-60, pitch=32, dist=1.5), notes="Timber kerb with lead aprons for a roof opening of 0.50 x 1.00 m between two rafters. Turn the whole piece to the pitch of the roof (about X). Aprons cover 0.15 m at the sides, 0.19 m below.")
def light_sash(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); w = RLW / 2 + RLT + .016; L_ = RLD + 2 * RLT + .026; e = .034
    for q in (-1, 1): bx(b, FL, *sorted((q * w, q * (w - e))), -L_, -.004, -.006, .006, GIRON, s("s", q), "v", r=.002, grime=.5); bx(b, FL, *sorted((q * (w + .003), q * (w - .003))), -L_, -.004, -.040, .0045, GIRON, s("d", q), "v", r=.001, grime=.5)
    for k, (y0, y1) in enumerate(((-.040, -.004), (-L_, -L_ + .036))): bx(b, FL, -w + e, w - e, y0, y1, -.0055, .0052, GIRON, s("r", k), r=.002, grime=.5)
    bx(b, FL, -w + .003, w - .003, -L_ - .003, -L_ + .003, -.040, .004, GIRON, s("f"), r=.001, grime=.5); xs = np.linspace(-w + e, w - e, 3); [bx(b, FL, x - .007, x + .007, -L_ + .030, -.036, -.0085, .0125, GIRON, s("b", x), "v", r=.002, grime=.5) for x in xs[1:-1]]; ys = np.linspace(-L_ + .020, -.030, 4)
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])):
        for j, (y0, y1) in enumerate(zip(ys[:-1], ys[1:])): tl = math.atan2(.0048, y1 - y0 + .03); f = (np.array([0, y0 - (.018 if j else 0), .0105]), rot("x", -tl)); prism(b, rect(a + (.002 if i == 0 else .009) - (.012 if i == 0 else 0), c - (.002 if i == 1 else .009) + (.012 if i == 1 else 0), 0, y1 - y0 + (.018 if j else 0)), f, .004, PANE, s("g", i, j), grime=.1)
        for q, x in ((1, a + (0 if i == 0 else .007)), (-1, c - (0 if i == 1 else .007))): ts(b, (x + q * .004, -L_ + .034, .0128), (x + q * .004, -.036, .0128), .009, .009, GIRON, s("p", i, q), checks=0, r=.003, step=.5)
    rivets(b, [(q * (w - .009), y, .006) for q in (-1, 1) for y in np.linspace(-L_ + .05, -.05, 6)], (0, 0, 1), .0068, 3)
    for x in (-w + .108, w - .108): lathe(b, [(0, -.019), (.0065, -.0185), (.0065, .0185), (0, .019)], (x, 0, 0), (1, 0, 0), 9, IRON, 4); bx(b, FL, x - .016, x + .016, -.060, -.001, .0058, .0095, IRON, 5, "v", r=.001)
    a = np.linspace(0, .62, 9); R_ = L_ - .10; sweep(b, [(0, -R_ * math.cos(q) - .0, -.004 - R_ * math.sin(q) * .75) for q in a], .004, .020, (1, 0, 0), GIRON, 6, .5); boss(b, [(0, .010), (.008, .009), (.010, 0)], (.002, -R_ * math.cos(.60), -.004 - R_ * math.sin(.60) * .75), (1, 0, 0), 9, BRASS, 7)      # curved arm that holds it open
    ctx.hbox(-w, w, -L_, 0, -.040, .012); return done(ctx, module=None, pivot="hinge axis at the upper edge", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-58, eye=1.5, ground_z=-.5), close=dict(at=(0, -.55, 0), az=-60, pitch=34, dist=1.4), notes="Iron sash with six lapped panes. Turn it about X by up to -35 degrees to open: the lower edge rises, the curved arm holds it. Clear glass: Nanite off, 2 automatic LODs.")

# ---------------------------------------------------------------- 0559 flat grille of twisted bars in the reveal, 0.90 x 1.10 m
def twist_grille(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); a, H = .45 - .014, 1.10 - .012; f = wf(.052); bw = .036; z0 = .010
    for q in (-1, 1): bx(b, f, *sorted((q * a, q * (a - .010))), z0, H, -.018, .018, GIRON, s("j", q), "v", r=.002, grime=.5)
    for k, (c, d) in enumerate(((z0, z0 + .010), (H - .010, H))): bx(b, f, -a + .0105, a - .0105, c, d, -.0175, .0175, GIRON, s("h", k), r=.002, grime=.5)
    X = np.linspace(-a, a, 7)[1:-1]; Z = (.215, .545, .875)
    for z in Z: bx(b, f, -a + .009, a - .009, z - .016, z + .016, -.0045, .0045, GIRON, s("c", z), r=.0015, grime=.5)
    zz = [z0 + .009, *Z, H - .009]
    for k, x in enumerate(X):
        for j, (c, d) in enumerate(zip(zz[:-1], zz[1:])): c1, d1 = c + (.015 if j else 0), d - (.015 if j < 3 else 0); (twist(b, P3(f, x, c1, 0), P3(f, x, d1, 0), .0145, 1.5 * (1 if k % 2 == 0 else -1), GIRON, s("t", k, j) % 97) if j in (1, 2) else sweep(b, [P3(f, x, c1, 0), P3(f, x, d1, 0)], .0145, .0145, (1, 0, 0), GIRON, s("t", k, j) % 97, .5, bevel=.12))
        for z in Z: bx(b, f, x - .014, x + .014, z - .0225, z + .0225, -.0120, .0120, GIRON, s("k", k, z), "v", r=.003, grime=.6)      # collars over the crossings
    for k in range(6):                                      # one ring in each lower and upper field
        c = (([-a + .005] + list(X) + [a - .005])[k] + ([-a + .005] + list(X) + [a - .005])[k + 1]) / 2; r_ = (X[1] - X[0]) / 2 - .012
        for zc in ((z0 + .010 + Z[0] - .016) / 2, (H - .010 + Z[2] + .016) / 2): ring(b, P3(f, c, zc, 0), r_, .0055, f[1][:, 2], GIRON, s("r", k) % 97, 20, 6); [bx(b, f, c - .004, c + .004, *sorted((zc + q * (r_ + .003), zc + q * ((Z[0] - z0) / 2 - .012))), -.004, .004, GIRON, 5, "v", r=.001) for q in (-1, 1)]; boss(b, [(0, .010), (.009, .008), (.013, 0)], P3(f, c, zc + r_, 0), f[1][:, 2], 8, BRASS, 6)
    for q in (-1, 1): [sweep(b, [P3(f, q * (a - .006), z, .0), P3(f, q * (a + .030), z, .0)], .020, .012, f[1][:, 2], IRON, 7, .7) for z in (.13, .96)]
    ctx.hbox(-a, a, .034, .070, z0, H); return done(ctx, module=None, pivot=WPIV, connections=[("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62, ground_z=-.9), close=dict(at=(.05, .05, .50), az=-60, pitch=6, dist=1.15), notes="Flat grille inside the reveal, 0.05 m behind the wall face: nothing sticks out into a narrow lane and shutters can still close in front of it. Clear gaps 0.13 m. ORRA-0059 is a bellied basket in front of the wall.")

# ---------------------------------------------------------------- 0560 row of five lights over a narrow door, 1.12 x 0.30 m
TRW, TRH = 1.12, .30; TRA = TRW / 2 - WPL - .036; TR0, TR1 = WPT + .042, TRH - WPT - .036
def row_frame(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); a, z0, z1 = wframe(ctx, TRW, TRH, seed, P_DEEP, fw=.036, sillp=.034, stop=False); f = wf(); [bx(b, f, *q, P_DEEP, s("s", k), g, r=.002, grime=.6) for k, (q, g) in enumerate((((-a - .003, -a + .009, z0, z1, -.058, -.043), "v"), ((a - .009, a + .003, z0, z1, -.058, -.043), "v"), ((-a + .009, a - .009, z0 - .012, z0 + .009, -.058, -.043), "u"), ((-a + .009, a - .009, z1 - .009, z1 + .002, -.058, -.043), "u")))]
    return done(ctx, module=None, pivot=WPIV, connections=[("sash", (0, WSET + .002, z1 - .002), (1, 0, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-1.2, pad=1.1), close=dict(at=(.12, .05, .15), az=-60, pitch=4, dist=1.0), notes="Fits over the doors of 1.12 m width. One sash across the whole width hangs on the head. ORRA-0060 has three parts and turns in the middle.")
def row_sash(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); a = TRA - .003; H = TR1 - TR0 - .006; f = LF; t = .034; st = .032
    for k, q in enumerate(((-a, -a + st), (a - st, a))): T(b, *q, -H - .002, -.002, -t, 0, P_DEEP, s("s", k), "v", f)
    for k, q in enumerate(((-H - .002, -H + .034), (-.032, -.002))): T(b, -a + st, a - st, *q, -t + .0007, -.0007, P_DEEP, s("r", k), "u", f)
    U = np.linspace(-a + st, a - st, 6); lites(b, f, U, np.array([-H + .034, -.032]), 0, t, P_DEEP, s("l"), .024)
    for u in (-.36, .36): lathe(b, [(0, -.022), (.0065, -.0215), (.0065, .0215), (0, .022)], (u, 0, 0), (1, 0, 0), 9, IRON, 3); bx(b, f, u - .020, u + .020, -.026, -.001, -.001, .0022, IRON, 4, r=.0008)
    g = back(f, t); boss(b, [(0, .017), (.007, .016), (.0095, .012), (.007, .006), (.010, .002), (.011, 0)], P3(g, 0, -H + .022, 0), g[1][:, 2], 10, BRASS, 6); q = np.linspace(.262, 1.15, 9); R_ = (H - .016) / math.cos(q[0]); w0 = R_ * math.sin(q[0]) + .001; sweep(b, [P3(g, .30, -R_ * math.cos(e), R_ * math.sin(e) - w0) for e in q], .004, .012, g[1][:, 0], BRASS, 7, .4)      # quadrant stay
    ctx.hbox(-a, a, .006, .006 + t, -H, 0); return done(ctx, module=None, pivot="hinge axis under the head", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-60, ground_z=-1.4, pad=1.1), close=dict(at=(.10, 0, -.10), az=-62, pitch=4, dist=.95), notes="Five small lights in one sash. Turn it about X by up to -40 degrees: the lower edge swings out into the street, rain runs off outside.")

# ---------------------------------------------------------------- 1054 wide open pair with push-out flaps, 1.40 x 1.30 m
WSW, WSH = 1.40 / 2 + HGX - .002, 1.30 - .030; WSF = (.115, .560)                                 # leaf; height range of the flap opening
def _flap_shutter(seed, sg):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = HF(); W_, H = WSW, WSH; u = lambda a, c: sorted((sg * a, sg * c)); st = .066; w = .017
    for k, (a, c) in enumerate(((.004, .004 + st), (W_ - st, W_))): T(b, *u(a, c), 0, H, -w, w, P_DEEP, s("s", k), "v", f, wear=.003)
    a, c = u(.004 + st, W_ - st); xm = (a + c) / 2
    for k, q in enumerate(((0, WSF[0]), (WSF[1], .635), (H - .072, H))): T(b, a, c, *q, -w + .0007, w - .0007, P_DEEP, s("r", k), "u", f)
    T(b, xm - .020, xm + .020, .632, H - .069, -w + .002, w - .002, P_DEEP, s("m"), "v", f)
    for q, (x0, x1) in enumerate(((a, xm - .020), (xm + .020, c))): n = 14; z = np.linspace(.635, H - .072, n + 1); p = z[1] - z[0]; [box(b, (x1 - x0 + .008, .048, .0078), P3(f, (x0 + x1) / 2, e + p / 2, 0), f[1] @ rot("x", math.radians(-50)), P_DEEP, s("l", q, k), r=.0018, grime=.5) for k, e in enumerate(z[:-1])]
    for z in (.060, .600, H - .040): strap_hinge(b, f, 0, z, W_ * .62, w, s("h", z) % 97, .0095, .036, sg, 3)
    for x in (a + .10, c - .10): bx(b, f, x - .018, x + .018, WSF[1] - .001, WSF[1] + .042, w - .001, w + .0040, IRON, 5, "v", r=.001)
    ctx.hbox(*u(0, .004 + st), -w, w, 0, H); ctx.hbox(*u(W_ - st, W_), -w, w, 0, H); ctx.hbox(*u(0, W_), -w, w, .560, H); ctx.hbox(*u(0, W_), -w, w, 0, WSF[0])
    return done(ctx, module=None, pivot="hinge line, lower edge; modelled closed", connections=[("hinge", (0, 0, 0), (0, 0, 1)), ("flap", (xm, -w - .004, WSF[1] - .002), (1, 0, 0))] + [(f"pin_{k + 1}", (0, 0, z), (0, 0, 1)) for k, z in enumerate((.060, .600, H - .040))], view=dict(az=-60, ground_z=-.9), close=dict(at=(sg * .35, 0, .70), az=-62, pitch=6, dist=1.6), notes=f"{'Left' if sg > 0 else 'Right'} leaf for an opening of 1.40 m, three straps. Open: {'-' if sg > 0 else '+'}176 degrees about Z. The lower field holds a separate flap that can be pushed out while the leaf is shut.")
flap_left, flap_right = (lambda seed: _flap_shutter(seed, 1)), (lambda seed: _flap_shutter(seed, -1))
FLPW = WSW - .004 - 2 * .066
def push_flap(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); w = FLPW / 2 - .003; H = WSF[1] - WSF[0] - .006; f = (np.array([0, .006, 0.]), FR[1]); t = .026; st = .044
    for k, q in enumerate(((-w, -w + st), (w - st, w))): T(b, *q, -H, 0, -t, 0, P_DEEP, s("s", k), "v", f)
    for k, q in enumerate(((-H, -H + st), (-.045, 0))): T(b, -w + st, w - st, *q, -t + .0007, -.0007, P_DEEP, s("r", k), "u", f)
    n = 9; z = np.linspace(-H + st, -.045, n + 1); p = z[1] - z[0]; [box(b, (2 * (w - st) + .008, .040, .0075), P3(f, 0, e + p / 2, -t / 2), f[1] @ rot("x", math.radians(-50)), P_DEEP, s("l", k), r=.0018, grime=.5) for k, e in enumerate(z[:-1])]
    for x in (-w + .10 - .003, w - .10 + .003): lathe(b, [(0, -.0165), (.0068, -.016), (.0068, .016), (0, .0165)], (x, 0, .002), (1, 0, 0), 9, IRON, 3); bx(b, f, x - .015, x + .015, -.055, -.001, -.001, .0042, IRON, 4, "v", r=.001)
    g = back(f, t); boss(b, [(0, .013), (.005, .012), (.008, .003), (.010, 0)], P3(g, 0, -H + .022, 0), g[1][:, 2], 9, BRASS, 6); sweep(b, [P3(g, -w + .020, -.20, .001), P3(g, -w + .020, -.21, .012), P3(g, -w + .020, -H + .010, .014)], .010, .006, g[1][:, 0], IRON, 5, .6); ctx.hbox(-w, w, .006, .006 + t, -H, 0)
    return done(ctx, module=None, pivot="hinge axis at the upper edge", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-60, ground_z=-1.1, pad=1.1), close=dict(at=(0, 0, -.20), az=-62, pitch=8, dist=1.05), notes="Louvred flap in the lower field of the shutter, used twice. Turn it about X by up to -45 degrees relative to the leaf: the lower edge swings out for a look down into the street.")

# ---------------------------------------------------------------- 1055 closed set of four leaves, 1.40 x 1.30 m
DLW = 1.40 / 2 + HGX - .003; DLS = .560; DLH = 1.270                                               # leaf width, dividing line, total height
def _half_shutter(seed, sg, upper):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = HF(); W_ = DLW; H = DLH - DLS - .004 if upper else DLS - .004; u = lambda a, c: sorted((sg * a, sg * c)); w = .016
    if upper:
        st = .060; a, c = u(.004 + st, W_ - st); xs = [a, a + (c - a) / 2, c]
        for k, (p, q) in enumerate(((.004, .004 + st), (W_ - st, W_))): T(b, *u(p, q), 0, H, -w, w, P_DEEP, s("s", k), "v", f, wear=.003)
        for k, q in enumerate(((0, .060), (H - .062, H))): T(b, a, c, *q, -w + .0007, w - .0007, P_DEEP, s("r", k), "u", f)
        T(b, xs[1] - .022, xs[1] + .022, .057, H - .059, -w + .002, w - .002, P_DEEP, s("m"), "v", f)
        for q, (x0, x1) in enumerate(((xs[0], xs[1] - .022), (xs[1] + .022, xs[2]))): n = 15; z = np.linspace(.060, H - .062, n + 1); p = z[1] - z[0]; [box(b, (x1 - x0 + .008, .046, .0075), P3(f, (x0 + x1) / 2, e + p / 2, 0), f[1] @ rot("x", math.radians(-50)), P_DEEP, s("l", q, k), r=.0018, grime=.5) for k, e in enumerate(z[:-1])]
    else:                                                   # lower pair: closed, two raised panels
        st = .070; a, c = u(.004 + st, W_ - st); xm = (a + c) / 2
        for k, (p, q) in enumerate(((.004, .004 + st), (W_ - st, W_))): T(b, *u(p, q), 0, H, -w, w, P_DEEP, s("s", k), "v", f, wear=.003)
        for k, q in enumerate(((0, .085), (H - .070, H))): T(b, a, c, *q, -w + .0007, w - .0007, P_DEEP, s("r", k), "u", f)
        T(b, xm - .030, xm + .030, .082, H - .067, -w + .002, w - .002, P_DEEP, s("m"), "v", f)
        for q, (x0, x1) in enumerate(((a, xm - .030), (xm + .030, c))): panel(b, f, x0 - .004, x1 + .004, .081, H - .066, .004, P_DEEP, s("p", q), bev=.055, rise=.010, depth=.012); mould(b, f, x0, x1, .085, H - .070, .008, P_DEEP, s("mo", q), .012); g = back(f, w); g = (g[0], g[1]); prism(b, rect(*sorted((-x0, -x1)), .083, H - .068), (g[0] - g[1][:, 2] * .010, g[1]), .006, P_DEEP, s("bk", q), math.pi / 2)
    for z in (.085, H - .085): strap_hinge(b, f, 0, z, W_ * .56, w, s("h", z) % 97, .0090, .034, sg, 3)
    if sg > 0: T(b, W_ - .014, W_ + .024, .003, H - .003, w - .001, w + .012, P_DEEP, s("cv"), "v", f, r=.004)
    else:
        x = -(W_ - .034); z = H * .5; bx(b, f, x - .014, x + .014, z - .050, z + .050, w - .001, w + .004, BRASS, 5, "v", r=.001); knob(b, f, x, z + .012, w + .0035, 6, r=.013)
    if not upper: T(b, *u(.0, W_ + (.0 if sg < 0 else .0)), H - .004, H + .018, w - .007, w + .016, P_DEEP, s("dr"), "u", f, r=.004)      # drip strip covers the dividing line
    ctx.hbox(*u(0, W_), -w, w, 0, H); return done(ctx, module=None, pivot="hinge line, lower edge of this leaf; modelled closed", connections=[("hinge", (0, 0, 0), (0, 0, 1)), ("pin_low", (0, 0, .085), (0, 0, 1)), ("pin_high", (0, 0, H - .085), (0, 0, 1))], view=dict(az=-60, ground_z=-.9 - (DLS if upper else 0)), close=dict(at=(sg * .40, 0, H * .55), az=-62, pitch=6, dist=1.25), notes=f"{'Upper' if upper else 'Lower'} {'left' if sg > 0 else 'right'} leaf, {'louvred: open it alone and the room stays screened from the street' if upper else 'closed panels with a drip strip on top'}. Open: {'-' if sg > 0 else '+'}176 degrees about Z.")
quad_ul, quad_ur, quad_ll, quad_lr = (lambda s: _half_shutter(s, 1, 1)), (lambda s: _half_shutter(s, -1, 1)), (lambda s: _half_shutter(s, 1, 0)), (lambda s: _half_shutter(s, -1, 0))

# ---------------------------------------------------------------- 1056 roller blind of wooden slats on cords, 1.40 x 1.30 m
RBW, RBN, RBP = 1.340, 36, .0365; RBC = (-.50, 0, .50); RBY = -.040                             # slat length, number, pitch; cord positions; plane of the hanging blind in front of the wall
def slat(b, y, z, a, seed, k): r = np.random.default_rng(key_seed(seed, k)); box(b, (RBW + r.uniform(-.003, .003), .0085, .0315), (r.normal(0, .0012), y, z), rot("x", a), P_DEEP, key_seed(seed, "s", k), r=.0030, grime=.5)
def roll_head(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); X = RBW / 2 + .035; T(b, -X, X, -.165, -.001, .150, .172, P_DEEP, s("t"), "u", FL, r=.005); T(b, -X, X, .010, .1505, -.0, .018, P_DEEP, s("bk"), "u", FR, r=.004)
    lo = lambda x: -.060 + .040 * abs(math.sin((x + X) / (2 * X) * math.pi * 7)); xs = np.linspace(-X, X, 85); strip(b, wf(-.166), np.c_[xs, np.full(85, .172)], np.c_[xs, [lo(x) for x in xs]], .018, P_DEEP, s("fr"), .0); T(b, -X - .012, X + .012, .150, .184, .1655, .182, P_DEEP, s("cn"), "u", FR, r=.006)      # valance with a scalloped edge
    for q in (-1, 1): prism(b, ccw([(q * -.165, -.020), (q * -.165, .151), (q * -.001, .151), (q * -.001, -.090)]), (np.array([q * X, 0, 0.]), frame((0, 0, 0), (q, 0, 0))[1]), .018, P_DEEP, s("e", q), math.pi / 2, grime=.5)
    for x in RBC: bx(b, FL, x - .009, x + .009, -.060, -.020, .118, .151, IRON, 3, r=.002); lathe(b, [(0, -.006), (.017, -.006), (.012, 0), (.017, .006), (0, .006)], (x, RBY, .112), (1, 0, 0), 14, BRASS, 4)
    x = X - .070; bx(b, FR, x - .010, x + .010, -.62, -.54, 0, .008, P_DEEP, 5, "v", r=.002); sweep(b, [(x, -.018, -.545), (x, -.024, -.560), (x, -.024, -.600), (x, -.018, -.615)], .010, .008, (1, 0, 0), BRASS, 6, .4, bevel=.2); lathe(b, [(0, 0), (.006, 0), (.005, .020), (0, .020)], (x, -.006, -.58), (0, -1, 0), 8, BRASS, 7)      # cleat
    tube(b, [(x - .003, -.040, .152), (x - .002, -.036, -.20), (x - .004, -.030, -.555), (x + .006, -.030, -.60), (x - .006, -.030, -.60), (x + .005, -.032, -.552), (x - .004, -.034, -.59), (x + .012, -.030, -.70), (x + .010, -.022, -.86)], .0032, ROPE, 6, 8, grime=.4); lathe(b, [(0, 0), (.004, .002), (.010, .014), (.009, .030), (.004, .038), (0, .038)], (x + .010, -.022, -.895), n=10, mat=TIMBER, seed=9)
    ctx.hbox(-X, X, -.168, 0, -.060, .184); return done(ctx, module=None, pivot="middle of the opening on the wall face, z = 0 at the lower edge of the lintel", connections=[("wall", (0, 0, 0), (0, 1, 0)), ("blind", (0, RBY, .095), (0, 0, -1))], view=dict(az=-60, ground_z=-2.0), close=dict(at=(.40, -.1, .02), az=-56, pitch=2, dist=1.5), notes="Head box with a scalloped valance for a window of 1.40 m, cord and brass cleat on the right. Hang ONE of the two blinds on the `blind` point: let down or rolled up.")
def cords(b, z0, z1, seed):
    for x in RBC: [tube(b, [(x + e, -d, z0), (x + e, -d, (z0 + z1) / 2), (x + e, -d, z1)], .0022, ROPE, 5, seed, grime=.4) for e, d in ((-.004, .0062), (.004, -.0062))]
def roll_down(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); [slat(b, r.normal(0, .0006), -.020 - RBP * k, r.normal(0, .035), seed, k) for k in range(RBN)]; zb = -.020 - RBP * RBN - .006; T(b, -RBW / 2 - .004, RBW / 2 + .004, -.013, .013, zb - .016, zb + .016, P_DEEP, key_seed(seed, "b"), "u", FL, r=.007); cords(b, .014, zb + .014, 3); [lathe(b, [(0, -.005), (.007, -.004), (.007, .004), (0, .005)], (x, 0, zb - .019), n=8, mat=ROPE, seed=4) for x in RBC]
    ctx.hbox(-RBW / 2, RBW / 2, -.013, .013, zb - .016, 0); return done(ctx, module=None, pivot="upper edge of the hanging blind, middle", connections=[("head", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-2.1), close=dict(at=(.42, 0, -.95), az=-56, pitch=8, dist=1.2), notes=f"State let down: {RBN} slats on three pairs of cords, 1.36 m high, hangs 40 mm in front of the wall. Do not show it together with the rolled-up state.")
def roll_up(seed):
    ctx = Ctx(seed); b = ctx.b; n0 = 2; [slat(b, 0, -.020 - RBP * k, 0, seed, k) for k in range(n0)]; zt = -.020 - RBP * n0; m = RBN - n0; d = .0105; q = 2 * math.pi * 1.0; a = [math.sqrt(2 * RBP * .92 * k / (d / (2 * math.pi)) + 9.) for k in range(m, 0, -1)]; rr = [d / (2 * math.pi) * e for e in a]; R_ = rr[0]; c = np.array([0., -R_, zt + .014])      # spiral of slats, the outermost one hangs straight under the last free slat
    for k, (e, ro) in enumerate(zip(a, rr)): t = -(a[0] - e); p = c + ro * np.array([0, math.cos(t), math.sin(t)]); slat(b, p[1], p[2], t, seed, 100 + k)
    for x in RBC: tube(b, [(x, .0062, .014), (x, .0062, zt + .02)] + [tuple(c + (x, 0, 0) + (R_ + .0085) * np.array([0, math.cos(t), math.sin(t)])) for t in np.linspace(0, -math.pi, 9)] + [(x, -2 * R_ - .009, zt + .05), (x, -.0062 - .008, .014)], .0024, ROPE, 6, 3, grime=.4)
    ctx.hbox(-RBW / 2, RBW / 2, -2 * R_ - .012, .012, zt - R_ - .004, 0); return done(ctx, module=None, pivot="upper edge of the hanging blind, middle", connections=[("head", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, ground_z=-2.1), close=dict(at=(.50, -.05, -.09), az=-40, pitch=4, dist=.95), notes="State rolled up: the same slats as a roll that hangs in the loops of the cords under the head box.")

# ---------------------------------------------------------------- 1057 planter ledge with two steps, 1.60 m
def step_ledge(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); X = .80; T(b, -X, X, -.375, -.185, -.036, 0, TIMBER, s("l"), "u", FL, r=.007, wear=.005); T(b, -X, X, -.196, -.001, .110, .146, TIMBER, s("u"), "u", FL, r=.007, wear=.005); T(b, -X + .012, X - .012, -.186, -.168, -.030, .111, P_DEEP, s("r"), "u", FL, r=.004)      # lower board, upper board, riser
    for x in (-.66, 0, .66): spandrel(b, np.array([x, -.0240, -.050]), (0, -1, 0), .290, s("b", x) % 97, w=.040, drop=.290); plate(b, FR, x - .028, x + .028, -.370, .109, .012, .012, 4, rv=.16); bx(b, FL, x - .024, x + .024, -.362, -.010, -.050, -.0355, GIRON, 5, "v", r=.002); bx(b, FL, x - .022, x + .022, -.170, -.012, .096, .1105, GIRON, 6, "v", r=.002)
    for q in (-1, 1): prism(b, ccw([(-q * .170, -.037), (-q * .170, .109), (-q * .004, .109), (-q * .004, -.037)]), (np.array([q * (X - .020), 0, 0]), frame((0, 0, 0), (q, 0, 0))[1]), .016, P_DEEP, s("e", q), 0.)
    Y = -.362; xs = np.linspace(-X + .020, X - .020, 5)     # rail with small balls
    for x in xs: rod(b, (x, Y, -.004), (x, Y, .130), .0065, GIRON, 7, 8); lathe(b, [(.0065, -.017), (.0135, -.011), (.016, 0), (.0135, .011), (.0065, .017)], (x, Y, .060), n=10, mat=GIRON, seed=8); lathe(b, [(0, -.004), (.010, 0), (.0165, .010), (.0165, .018), (.009, .029), (0, .031)], (x, Y, .130), n=12, mat=BRASS, seed=9); boss(b, [(0, .005), (.012, .004), (.015, 0)], (x, Y, 0), (0, 0, 1), 9, GIRON, 10)
    [rod(b, (-X + .020, Y, z), (X - .020, Y, z), .0055, GIRON, 11, 8) for z in (.060, .118)]; [rod(b, (q * (X - .020), Y, z), (q * (X - .020), -.190, z), .0055, GIRON, 12, 8) for q in (-1, 1) for z in (.060, .118)]; r = np.random.default_rng(seed)
    for k, (x, y, z, h, rr, kind) in enumerate(((-.62, -.275, 0, .135, .078, "crock"), (-.36, -.272, 0, .105, .070, "bowl"), (-.08, -.276, 0, .150, .080, "crock"), (.24, -.272, 0, .120, .074, "crock"), (.56, -.275, 0, .110, .082, "bowl"), (-.68, -.098, .146, .150, .078, "crock"), (-.30, -.098, .146, .135, .074, "crock"), (.10, -.098, .146, .160, .080, "crock"), (.42, -.098, .146, .120, .070, "bowl"), (.70, -.098, .146, .150, .076, "crock"))):
        pot(b, (x, y, z - .0008), h, rr, TERRA, s("p", k) % 997, kind); m = z + h * (.90 if kind == "crock" else .92); prism(b, circ((x, y), rr * (.83 if kind == "crock" else .90), 14), (np.array([0, 0, m]), I3), .012, MOSS, 13, grime=1.)
        if k % 3 == 1: [tube(b, [(x + r.normal(0, .012), y, m), (x + r.normal(0, .03), y - .01, m + .10), (x + r.normal(0, .05), y - .015 + r.normal(0, .02), m + r.uniform(.17, .26))], .0022, MOSS, 5, j, caps=False) for j in range(9)]; [leaf_blob(b, (x + r.normal(0, .035), y + r.normal(-.01, .02), m + r.uniform(.05, .24)), 16, s("h", k, j), .045, .022, .4, shade=.6, ymax=-.003) for j in range(6)]
        else: plants(b, x - rr * .35, x + rr * .35, y - rr * .3, y + rr * .3, m, s("q", k), 2, rr * 1.12, .030, 7 if k % 3 == 0 else 0, .15, P_CREAM if k % 2 else BRASS)
    ctx.hbox(-X, X, -.375, 0, -.036, 0); ctx.hbox(-X, X, -.196, 0, 0, .146); ctx.hbox(-X, X, -.375, -.350, 0, .16); [ctx.hulls.append([(x + e, y, z) for e in (-.028, .028) for y, z in ((0, -.05), (-.32, -.05), (0, -.37))]) for x in (-.66, 0, .66)]
    return done(ctx, module=None, pivot="wall face in the middle, z = 0 on top of the lower board", connections=[("wall", (0, 0, 0), (0, 1, 0)), ("sill", (0, 0, .30), (0, 0, 1))], view=dict(az=-58, ground_z=-.75), close=dict(at=(.40, -.25, .10), az=-54, pitch=18, dist=1.4), notes="Ledge with two steps for the wide windows from 1.30 m: hang it so that the upper board lies about 0.15 m below the sill. Ten clay pots, riveted iron brackets, rail on three sides, 0.38 m deep.")

# ---------------------------------------------------------------- 1058 roof field with riveted ribs and a raised vent, 2.00 x 2.00 m
RFN, RFV = 4, (.500, 1.500, 1.300, 1.930); RFZ = .100                                              # bays; vent opening x0, x1, y0, y1; height of its kerb
def roof_field(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); L_ = 2.0; vx0, vx1, vy0, vy1 = RFV; X = np.linspace(.0, L_, RFN + 1); X[0], X[-1] = .024, L_ - .024
    for k, x in enumerate(X): e = L_ if x < vx0 - .01 or x > vx1 + .01 or abs(x - vx0) < .02 or abs(x - vx1) < .02 else vy0 - .022; ibar(b, [(x, .0, -.055), (x, e / 2, -.055), (x, e, -.055)], (1, 0, 0), .100, .044, s("r", k) % 97, .008, .009, GIRON, .20, .0075, (-.32, .32), (-1,)); bx(b, FL, x - .0225, x + .0225, .0, e, .0125, .0185, GIRON, s("c", k), "v", r=.002, grime=.5); rivets(b, [(x, y, .0185) for y in np.arange(.08, e - .02, .24)], (0, 0, 1), .0085, 3)
    for y in (.006, .990, L_ - .018): [bx(b, FL, a + .0045, c - .0045, y, y + .012, -.095, -.006, GIRON, s("p", y, a), r=.001, grime=.6) for a, c in zip(X[:-1], X[1:])]
    n = 4
    for i, (a, c) in enumerate(zip(X[:-1], X[1:])):         # lapped panes
        vb = a > vx0 - .03 and c < vx1 + .03; top = vy0 - .012 if vb else L_ - .004; m = 3 if vb else n
        for j in range(m): y0, y1 = top * j / m - (.020 if j else 0), top * (j + 1) / m; tl = math.atan2(.0050, y1 - y0); prism(b, rect(a + .006, c - .006, 0, y1 - y0), (np.array([0, y0 + .002, .0095]), rot("x", -tl)), .004, PANE, s("g", i, j), grime=.1)
        for q, x in ((1, a + .010), (-1, c - .010)): bx(b, FL, x - .005, x + .005, .004, top, -.001, .004, GIRON, s("st", i, q), "v", r=0, grime=.7)
    t = .008; [bx(b, FL, *q, .0190 if k < 2 else .0010, RFZ, GIRON, s("k", k), "u", r=.002, grime=.5) for k, q in enumerate(((vx0 - .004, vx0 + .004, vy0 - .012, vy1 + .012), (vx1 - .004, vx1 + .004, vy0 - .012, vy1 + .012), (vx0 + .004, vx1 - .004, vy0 - .010, vy0 - .002), (vx0 + .004, vx1 - .004, vy1 + .002, vy1 + .010)))]; bx(b, FL, vx0 + .004, vx1 - .004, vy1 + .010, L_ - .004, .0090, .0140, GIRON, s("ap"), r=.001); [bx(b, FL, vx0 + .020, vx1 - .020, y0, y1, -.060, .002, GIRON, s("hd", y0), r=.002) for y0, y1 in ((vy0 - .016, vy0 + .006), (vy1 - .004, vy1 + .018))]      # kerb of the vent
    rivets(b, np.vstack([[(x, vy0 - .010, z) for x in np.linspace(vx0 + .06, vx1 - .06, 6)] for z in (.075,)]), (0, -1, 0), .0085, 4); bx(b, FL, -.0, L_, -.010, .0, -.070, .0060, GIRON, s("ed"), r=.002)
    for x in (vx0 + .18, vx1 - .18): bx(b, FL, x - .022, x + .022, vy1 + .009, vy1 + .024, .060, RFZ + .004, IRON, 5, r=.002)
    ctx.hbox(0, L_, 0, L_, -.105, .02); return done(ctx, module=None, pivot="lower left corner on the underside of the glass; +Y runs up the slope", connections=[("vent", ((vx0 + vx1) / 2, vy1 + .016, RFZ + .010), (1, 0, 0)), ("next_right", (L_, 0, 0), (1, 0, 0)), ("next_up", (0, L_, 0), (0, 1, 0))], view=dict(az=-58, eye=2.1, ground_z=-.8), close=dict(at=(1.0, 1.25, .05), az=-60, pitch=34, dist=2.0), notes="Field of 2.00 x 2.00 m for greenhouses, market halls and yard roofs: riveted ribs every 0.50 m, lapped panes, raised kerb for a vent of 1.00 x 0.63 m. Turn it to the roof pitch about X; it also works from 15 degrees. ORRA-0058 is a light panel of 1.00 x 2.00 m without a vent. Clear glass: Nanite off, 2 automatic LODs.")
def roof_vent(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); w = (RFV[1] - RFV[0]) / 2 + .022; L_ = RFV[3] - RFV[2] + .060; e = .040
    for q in (-1, 1): bx(b, FL, *sorted((q * w, q * (w - e))), -L_, -.004, -.006, .006, GIRON, s("s", q), "v", r=.002, grime=.5); bx(b, FL, *sorted((q * (w + .003), q * (w - .003))), -L_, -.004, -.046, .0045, GIRON, s("d", q), "v", r=.001, grime=.5)
    for k, (y0, y1) in enumerate(((-.046, -.004), (-L_, -L_ + .042))): bx(b, FL, -w + e, w - e, y0, y1, -.0055, .0052, GIRON, s("r", k), r=.002, grime=.5)
    bx(b, FL, -w + .003, w - .003, -L_ - .003, -L_ + .003, -.046, .004, GIRON, s("f"), r=.001, grime=.5); xs = np.linspace(-w + e, w - e, 4); [bx(b, FL, x - .008, x + .008, -L_ + .036, -.042, -.0085, .0125, GIRON, s("b", x), "v", r=.002, grime=.5) for x in xs[1:-1]]
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])): prism(b, rect(a - (.010 if i == 0 else -.009), c + (.010 if i == 2 else -.009), -L_ + .026, -.030), (np.array([0, 0, .0104]), I3), .004, PANE, s("g", i), grime=.1); [ts(b, (x + q * .0045, -L_ + .040, .0128), (x + q * .0045, -.044, .0128), .009, .009, GIRON, s("p", i, q), checks=0, r=.003, step=.5) for q, x in ((1, a + (0 if i == 0 else .008)), (-1, c - (0 if i == 2 else .008)))]
    rivets(b, [(q * (w - .011), y, .006) for q in (-1, 1) for y in np.linspace(-L_ + .06, -.06, 4)] + [(x, -L_ + .012, .0052) for x in np.linspace(-w + .12, w - .12, 5)], (0, 0, 1), .0078, 3)
    for x in (-w + .202, w - .202): lathe(b, [(0, -.024), (.0085, -.0235), (.0085, .0235), (0, .024)], (x, 0, 0), (1, 0, 0), 10, IRON, 4); bx(b, FL, x - .020, x + .020, -.110, -.001, .0056, .0100, IRON, 5, "v", r=.001); bolt(b, (x, -.085, .010), (0, 0, 1), .0075, 6)
    q = np.linspace(.0, .70, 11); R_ = .600; [sweep(b, [(x, -R_ * math.cos(e), -.006 - R_ * math.sin(e)) for e in q], .006, .024, (1, 0, 0), GIRON, 7, .5) for x in xs[1:-1]]; [boss(b, [(0, .009), (.007, .008), (.009, 0)], (x + d * .0028, -R_ * math.cos(e), -.006 - R_ * math.sin(e)), (d, 0, 0), 8, BRASS, 9) for x in xs[1:-1] for d in (-1, 1) for e in (.22, .37, .52)]; e = .675; rod(b, (xs[1] - .012, -R_ * math.cos(e), -.006 - R_ * math.sin(e)), (xs[-2] + .012, -R_ * math.cos(e), -.006 - R_ * math.sin(e)), .0075, BRASS, 10, 9)      # two curved arms round the hinge line and the bar to push
    ctx.hbox(-w, w, -L_, 0, -.046, .012); return done(ctx, module=None, pivot="hinge axis at the upper edge", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-58, eye=1.5, ground_z=-.6), close=dict(at=(0, -.35, 0), az=-60, pitch=30, dist=1.4), notes="Vent flap with three panes; two curved arms with pins and a bar to push it up. Turn it about X by up to -35 degrees to open. Clear glass: Nanite off, 2 automatic LODs.")

# ---------------------------------------------------------------- 1059 half-height iron railing in front of a wide window, 1.40 m
def balconet(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); X, Y, H = .800, -.170, .620; f = wf(Y); z0 = -.060
    P = lambda z, k=0.: [(-X, .0, z), (-X, Y + .060, z), (-X + .018, Y + .018, z), (-X + .060, Y, z), (0, Y, z), (X - .060, Y, z), (X - .018, Y + .018, z), (X, Y + .060, z), (X, .0, z)]
    for z, h, m in ((z0, .032, 3), (.400, .026, 4), (H - .030, .026, 5)): sweep(b, P(z), h, .008, (0, 0, 1), GIRON, m, .5)
    sweep(b, [np.array(p) + (0, 0, .002) for p in P(H)], .030, .052, (0, 0, 1), TIMBER, 6, .4, bevel=.3)      # varnished handrail
    xs = np.linspace(-X + .075, X - .075, 13)
    for k, x in enumerate(xs): (twist(b, (x, Y, z0 + .012), (x, Y, .390), .0130, 1.25 * (1 if k % 2 else -1), GIRON, k + 7, .2) if k % 2 == 0 else sweep(b, [(x, Y, z0 + .012), (x, Y, .390)], .0130, .0130, (1, 0, 0), GIRON, k + 7, .5, bevel=.15)); lathe(b, [(0, -.008), (.0075, -.007), (.0125, .004), (.0125, .012), (.0060, .024), (0, .025)], (x, Y, z0 - .022), (0, 0, -1), 9, GIRON if k % 2 else BRASS, 8)
    for x0, x1 in zip(xs[:-1], xs[1:]): c = ((x0 + x1) / 2, Y, .491); ring(b, c, .0555, .0065, (0, 1, 0), GIRON, 9, 22, 6)      # row of plain rings under the handrail
    [rod(b, (x, Y, .410), (x, Y, H - .040), .0060, GIRON, 10, 8) for x in xs]; [lathe(b, [(.006, -.014), (.012, -.008), (.0135, 0), (.012, .008), (.006, .014)], (x, Y, .491), n=10, mat=BRASS, seed=11) for x in xs]
    for q in (-1, 1):
        for y in (Y + .085,): rod(b, (q * X, y, z0), (q * X, y, H - .02), .0075, GIRON, 12, 8)
        for z in (z0, .400, H - .030): boss(b, [(0, .010), (.020, .009), (.028, .004), (.030, 0)], (q * X, 0, z), (0, -1, 0), 12, GIRON, 13)
        T(b, *sorted((q * (X + .034), q * (X - .034))), H - .038, H + .044, .0, .016, P_DEEP, s("ro", q), "v", FR, r=.006)
        spandrel(b, np.array([q * (X - .20), -.0240, z0 - .022]), (0, -1, 0), -Y - .034, s("sp", q) % 97, w=.030, drop=.20); plate(b, FR, q * (X - .20) - .022, q * (X - .20) + .022, -.310, z0 + .020, .010, .010, 14, rv=.15); bx(b, FL, *sorted((q * (X - .185), q * (X - .215))), Y - .003, -.006, z0 - .022, z0 - .012, GIRON, 15, "v", r=.002)
    ctx.hbox(-X, X, Y - .026, Y + .026, z0 - .05, H + .02); [ctx.hbox(*sorted((q * (X - .01), q * (X + .026))), Y, 0, z0, H + .02) for q in (-1, 1)]
    return done(ctx, module=None, pivot=WPIV, connections=[("wall", (0, 0, 0), (0, 1, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-.9), close=dict(at=(.45, -.17, .35), az=-52, pitch=10, dist=1.5), notes="Railing for a window of 1.40 m that opens inwards or slides; handrail 0.63 m above the sill, 0.20 m deep. Guards the opening without bars over the glass. Casements that open outwards do not fit behind it.")

# ---------------------------------------------------------------- 1060 segment fan over a wide double door, 1.90 x 0.60 m, rise 0.40 m
SFW, SFH, SFR = 1.90, .60, .40; SFF, SFD = .056, .090; SFO = off_arc(SFW, SFH, SFR, WPL); SFI = off_arc(SFW, SFH, SFR, WPL + SFF); SFZ = WPT + .062; SFC = (0., -.150); SFA = np.radians([20, 44, 63, 80, 100, 117, 136, 160]); SFHUB, SFB = .330, .024
def _fan_field(m=0.):
    """Outline of the middle field, moved inwards by m."""
    P, top = fan_polys(SFI, SFZ, SFC, SFA, SFHUB + .012, SFB); return mitre(tidy(P[3], .034), m), top
def fan_window(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = wf(); a, H, r_ = SFO; ai = SFI[0]; jambs(b, f, a, H, SFF, SFD, P_DEEP, seed, r_, z0=WPT); T(b, -a + .003, a - .003, WPT, SFZ, -SFD - .006, .030, P_DEEP, s("si"), "u", f, r=.008, wear=.004); P, top = fan_polys(SFI, SFZ, SFC, SFA, SFHUB, SFB); c = np.array(SFC)
    for k, p in enumerate(P):
        if k != 3 and p is not None: light(b, f, p, -.040, P_DEEP, s("g", k))
    [prism(b, ccw([(q * .598, SFZ - .004), (q * (ai + .006), SFZ - .004), (q * (ai + .006), c[1] + (ai + .006) * math.tan(SFA[0]) + .012)]), (f[0] - f[1][:, 2] * .024, f[1]), .030, P_DEEP, s("wd", q), grime=.6) for q in (-1, 1)]      # solid corners under the lowest rays
    for k, q in enumerate(SFA[1:-1]): d = np.array([math.cos(q), math.sin(q)]); t0 = max(SFHUB - .006, (SFZ - c[1]) / d[1] - .004); L_ = next(e for e in np.arange(1.6, .1, -.004) if (c + d * e)[1] < top((c + d * e)[0]) and abs((c + d * e)[0]) < ai) + .012; ts(b, P3(f, *(c + d * t0), -.036), P3(f, *(c + d * L_), -.036), SFB, .048, P_DEEP, s("b", k), up=f[1][:, 2], checks=0, r=.005, step=9.)
    t0 = math.asin((SFZ - c[1]) / (SFHUB + .004)); t = np.linspace(math.pi - t0, t0, 17); hub = lambda r_: np.array([(c[0] + r_ * math.cos(q), max(c[1] + r_ * math.sin(q), SFZ - .003)) for q in t]); strip(b, f, hub(SFHUB + .010), hub(SFHUB - .016), .046, P_DEEP, s("h"), -.0135); hp = [tuple(q) for q in hub(SFHUB - .016) if q[1] > SFZ]; light(b, f, [(hp[0][0], SFZ), (hp[-1][0], SFZ)] + hp[::-1], -.040, P_DEEP, s("hg"))
    m, _ = _fan_field(); Q = mitre(m, .010); W = mitre(m, -.008); n = len(m)      # bead in front of the opening field, the stop of the sash
    for i in range(n): j = (i + 1) % n; prism(b, ccw([W[i], W[j], Q[j], Q[i]]), (f[0] - f[1][:, 2] * .0012, f[1]), .0103, P_DEEP, s("st", i), -math.atan2(W[j][1] - W[i][1], W[j][0] - W[i][0]), grime=.6)
    for k, q in enumerate((SFA[1:-1])): p = c + np.array([math.cos(q), math.sin(q)]) * (SFHUB + .002); boss(b, [(0, .010), (.012, .008), (.018, .003), (.020, 0)], P3(f, *p, -.0137), f[1][:, 2], 10, P_DEEP, 3)
    packing(b, SFW, SFH, .166, WSET + SFD - .007, s("pk"), SFR, bottom=WPT); ctx.hulls += [[tuple(P3(f, *p, w)) for p in arch_pts(a, H - r_, r_, 0, 13).tolist() + [[-a, WPT], [a, WPT]] for w in (0, -SFD)]]
    return done(ctx, module=None, pivot=WPIV, connections=[("sash", (0, WSET + .042, float(m[:, 1].min()) + .003), (1, 0, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-2.2, pad=1.05), close=dict(at=(.10, .1, .32), az=-62, pitch=0, dist=1.35), notes="Stands over double doors of 1.90 m under a segment arch, rise 0.40 m. Seven rays around a half disc; the middle ray opens. ORRA-1043 has its fan light in one frame with the door.")
def fan_sash(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); m, _ = _fan_field(.0035); z0 = float(_fan_field()[0][:, 1].min()) + .003; m = m - (0, z0); f = (np.array([0, -.030, 0.]), FR[1]); I_ = mitre(m, .026); n = len(m); t = .030
    for i in range(n): j = (i + 1) % n; prism(b, ccw([m[i], m[j], I_[j], I_[i]]), f, t, P_DEEP, s("f", i), math.atan2(*(m[j] - m[i])[::-1]), grime=.5)
    light(b, f, I_, -.016, P_DEEP, s("g"), s=.007); g = back(f, t); zt = float(m[:, 1].max()); ring(b, P3(g, 0, zt - .014 - .012, .014), .015, .003, g[1][:, 2], BRASS, 5, 14, 6); boss(b, [(0, .012), (.005, .011), (.008, .003), (.010, 0)], P3(g, 0, zt - .013, 0), g[1][:, 2], 9, BRASS, 6)
    for x in (-.026, .026): lathe(b, [(0, -.011), (.0055, -.0105), (.0055, .0105), (0, .011)], (x, .001, .001), (1, 0, 0), 8, BRASS, 3)
    ctx.hulls.append([tuple(P3(f, *p, w)) for p in m for w in (0, -t)]); return done(ctx, module=None, pivot="level axis at the lower edge, back face", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-60, ground_z=-2.0, pad=1.3), close=dict(at=(0, 0, .14), az=-62, pitch=4, dist=.65), notes="Middle ray of the fan. Turn it about X by up to -25 degrees: the upper edge leans into the room.")
