"""ORRA-0024 to 0034, second half of the roof kit."""
from kit_roofs import *

def strip_boards(b, fr, poly, seed, lo=.17, hi=.24, w0=0., w1=.024, mat=TIMBER, batten=None, grime=.5, moss=0., cheap=False):
    """Planks running along v, each cut to a convex outline; optional cover battens over the joints."""
    p = np.asarray(poly, float); p = p if poly_area(p) > 0 else p[::-1]; a, c = p[:, 0].min(), p[:, 0].max(); r = np.random.default_rng(seed); xs = a + np.r_[0, np.cumsum(split_len(c - a, lo, hi, r))]; O, R = fr
    for k, (x0, x1) in enumerate(zip(xs[:-1], xs[1:])):
        q = clip_poly(clip_poly(p, (1, 0), x1 - .002), (-1, 0), -(x0 + .002)); j = r.uniform(-.002, .002)
        if q is not None and poly_area(q) > 1e-3: prism(b, q, (O + R[:, 2] * (w1 + j), R), w1 - w0, mat, key_seed(seed, k), math.pi / 2, grime=grime * r.uniform(.6, 1.3), moss=moss)
        if batten and k:
            q = clip_poly(clip_poly(p, (1, 0), x0 + batten / 2), (-1, 0), -(x0 - batten / 2))
            if q is not None and np.ptp(q[:, 1]) > .1: tb(b, fr, x0 - batten / 2, x0 + batten / 2, q[:, 1].min(), q[:, 1].max(), w1 - .002, w1 + .020, mat, key_seed(seed, "bt", k), "v", checks=0, step=1.1, grime=grime, moss=moss, r=.004)

# ---------------------------------------------------------------- 0024 sawtooth bay
SAW_G0, SAW_G1 = np.array([.36, .17]), np.array([.80, 1.80])          # foot and head of the glazing in the x-z plane
def saw_frame(): v = np.array([SAW_G1[0] - SAW_G0[0], 0, SAW_G1[1] - SAW_G0[1]]); ln = np.linalg.norm(v); v = v / ln; w = np.array([-v[2], 0, v[0]]); return (np.array([SAW_G0[0], 0, SAW_G0[1]]), np.stack([np.cross(v, w), v, w], 1)), ln
SAW_VENTS, SAW_W = (2, 7), .8
def sawtooth(seed):
    ctx = Ctx(seed); b = ctx.b; vg = .10; (O, R), ln = saw_frame(); G = (O, R); zlo = .05; t = (SAW_G1[1] + .02 - zlo) / (L - SAW_G1[0]); cs = 1 / math.hypot(1, t); pl = Plane((L, -vg, zlo), (0, 1), (-1, 0), t); fr = cov(pl); cl = (L - SAW_G1[0] + .10) / cs; W = D + 2 * vg
    boards(b, fr, 0, W, 0, cl - .02, -.036, -.008, "u", key_seed(seed, "un"), .18, .26, cheap=True); strip_boards(b, fr, rect(0, W, -.03, cl), key_seed(seed, "top"), .18, .25, -.006, .020, batten=.055, grime=.75, moss=.12)
    for k in range(11): a = vg + .05 + (D - .10) * k / 10; tb(b, fr, a - .045, a + .045, .02, cl - .06, -DECK - .13, -.036, TIMBER, key_seed(seed, "rf", k), "v", step=1.1)
    for z0, z1, w0, w1, nm in ((-.06, .06, -.10, .035, "sill"), (ln - .10, ln + .03, -.10, .03, "head")): tb(b, G, -D - vg, vg, z0, z1, w0, w1, TIMBER, key_seed(seed, nm), step=.9, checks=1)
    zm = ln * .47; tb(b, G, -D, 0, zm - .035, zm + .035, -.08, .010, TIMBER, key_seed(seed, "mid"), step=1., checks=0)
    for k in range(11): u = -.05 - (D - .10) * k / 10; tb(b, G, u - .035, u + .035, .05, ln - .09, -.09, .02, TIMBER, key_seed(seed, "mu", k), "v", checks=0, step=.8)
    for k in range(10):
        a, c = -.05 - (D - .10) * (k + 1) / 10 + .035, -.05 - (D - .10) * k / 10 - .035
        for q, (z0, z1) in enumerate(((.06, zm - .035), (zm + .035, ln - .10))):
            if q == 1 and k in SAW_VENTS: continue
            gl(b, G, rect(a - .006, c + .006, z0 - .006, z1 + .006), -.030, key_seed(seed, "g", k, q)); [bx(b, G, a + (c - a) * j / 2 - .011, a + (c - a) * j / 2 + .011, z0, z1, -.050, -.014, IRON, key_seed(seed, "gb", k, q), "v", r=0, grime=.6) for j in (1,)]; bx(b, G, a, c, (z0 + z1) / 2 - .008, (z0 + z1) / 2 + .008, -.046, -.018, IRON, key_seed(seed, "gh", k, q), "u", r=0, grime=.6)
            for z in (z0, z1 - .018): tb(b, G, a, c, z, z + .018, -.028, -.006, TIMBER, key_seed(seed, "pt", k, q, z), checks=0, r=.004, wear=.002)
    roll_cap(b, (SAW_G1[0] - .05, -vg - .01, SAW_G1[1] + .095), (SAW_G1[0] - .05, D + vg + .01, SAW_G1[1] + .095), t * .8, LEAD, key_seed(seed, "cr"), wing=.15)
    drape(b, FL, -.02, SAW_G0[0] - .02, -vg, D + vg, .035, LEAD, key_seed(seed, "gt"), nu=6, nv=30, amp=.005, fn=lambda X, Y: .012 * (Y / D) + .10 * np.clip((X - .27) / .07, 0, 1) + .012 * np.clip((.03 - X) / .05, 0, 1)); tb(b, FL, 0, SAW_G0[0] + .02, -vg, D + vg, .002, .024, TIMBER, key_seed(seed, "gbd"), "v", checks=0, step=1.6)
    tb(b, FL, .06, .315, .02, D - .02, -.24, .006, TIMBER, key_seed(seed, "gbm"), "v", step=1.1, checks=2, fix=(.5, 4., 7.5)); xm = .18                 # gutter beam, held up by an iron tension rod
    for s in (0, 1): e = np.array([xm, D / 2 + (D / 2 - .45) * (2 * s - 1), -.20]); m = np.array([xm, D / 2 + .55 * (2 * s - 1), -.66]); rod(b, e, m, .014, IRON, 11 + s, 7); bolt(b, m, (0, 0, -1), .02, 3); tb(b, FL, xm - .06, xm + .06, m[1] - .06, m[1] + .06, -.66, -.23, TIMBER, key_seed(seed, "st", s), "w", checks=0); flat(b, frame(e, (-1, 0, 0)), rect(-.16, .16, -.05, .05), .125, .008, IRON, 5)
    rod(b, (xm, D / 2 - .55, -.66), (xm, D / 2 + .55, -.66), .014, IRON, 15, 7)
    for s, y in ((0, 0.), (1, D)):                         # gable cheeks close the triangle on the side walls
        f = frame((0, y, 0), (0, -1 if s == 0 else 1, 0)); g = 1 if s == 0 else -1; top = lambda x: zlo + (L - x) * t; P = np.array([(SAW_G0[0] - .03, .0), (L, .0), (L, top(L) + .03), (SAW_G1[0], top(SAW_G1[0]) + .02), (SAW_G0[0] - .03, SAW_G0[1])]) * (g, 1); strip_boards(b, f, P, key_seed(seed, "ch", s), .15, .22, -.05, -.026, grime=.6, moss=.1 + .2 * s); strip_boards(b, (f[0], f[1]), P, key_seed(seed, "ci", s), .3, .5, -.09, -.055, grime=.4)
        for (x0, z0), (x1, z1) in ((((SAW_G0[0], SAW_G0[1]), (SAW_G1[0], SAW_G1[1]))), ((SAW_G1[0] - .06, top(SAW_G1[0] - .06) + .02), (L, top(L) + .02))): ts(b, (x0, y - g * vg, z0), (x1, y - g * vg, z1), .026, .17, TIMBER, key_seed(seed, "vb", s, x0), step=.9, checks=0)
    ctx.hulls += [[(x, y, z) for y in (-vg, D + vg) for x, z in ((SAW_G1[0] - .08, SAW_G1[1] - .04), (SAW_G1[0] - .02, SAW_G1[1] + .13), (L, zlo - .02), (L, zlo + .09))], [(x, y, z) for y in (0, D) for x, z in ((SAW_G0[0] - .05, SAW_G0[1]), (SAW_G0[0] + .08, SAW_G0[1] - .05), (SAW_G1[0] - .05, SAW_G1[1]), (SAW_G1[0] + .06, SAW_G1[1]))], box_hull(0, SAW_G0[0], -vg, D + vg, -.24, .05)] + [[(x, y, z) for y in ((-.0, .09) if s == 0 else (D - .09, D)) for x, z in ((SAW_G0[0], 0), (L, 0), (L, .09), (SAW_G1[0], SAW_G1[1]), (SAW_G0[0], .17))] for s in (0, 1)]
    cn = [(f"vent_{q + 1}", tuple(O + R @ np.array([-.05 - (D - .10) * (k + .5) / 10, ln - .10, -.018])), tuple(R[:, 2])) for q, k in enumerate(SAW_VENTS)]
    return done(ctx, module=(L, 0, 0), pivot="front left corner of the bay: x = 0 in the valley gutter, y = 0 front wall face, z = 0 wall head", connections=ROOF_PTS + cn, view=dict(az=-140, eye=4., ground_z=-1.4), close=dict(at=(.6, 2.4, 1.0), az=-160, pitch=14, dist=2.8),
        notes="One tooth, 4 m along +X and 8 m across. Repeats every 4 m along +X: the low edge of each tooth laps over the valley gutter of the next, so the two edges are not meant to match. Steep glazing faces -X, away from the fixed sun; the boarded slope drains into the valley gutter of the next tooth. Two lights are open for the vent sashes. The last tooth of a row needs ORRA-0024 EndEave. Underside is open and boarded; a trussed beam carries the valley.")
def saw_end(seed):
    """Wall plate and fascia that close the slot between the last tooth and the outer wall."""
    ctx = Ctx(seed); b = ctx.b; vg = .10; tb(b, FL, L - .115, L - .012, .02, D - .02, .0, .069, TIMBER, key_seed(seed, "pl"), "v", step=1., checks=1, grime=.7); tb(b, FL, L + .001, L + .029, -vg, D + vg, -.135, .084, TIMBER, key_seed(seed, "fa"), "v", step=.9, checks=2, r=.005, grime=.6, fix=(.6, 2.2, 3.8, 5.4, 7.)); [nail(b, (L + .029, y, z), (1, 0, 0), .006, 3) for y in (.6, 2.2, 3.8, 5.4, 7.) for z in (-.09, .03)]
    ctx.hbox(L - .115, L + .029, -vg, D + vg, -.13, .08); return done(ctx, module=None, pivot="same corner as the last bay, x = 0 in its valley gutter", connections=[("bay", (L, 0, 0), (-1, 0, 0)), ("gutter", (L + .097, 0, .045), (0, -1, 0))], view=dict(az=-40, ground_z=-2.2), close=dict(at=(L, .5, 0), az=-40, pitch=16, dist=1.4), notes="Wall plate and fascia for the outer low side of the last sawtooth bay. Without it a slot 7 cm high stays open over the wall. Gutters ORRA-0028 fit on the `gutter` point, turned by 90 degrees.")

def saw_sash(seed):
    """Vent sash: origin on the hinge line at its top centre, lying in the glazing plane."""
    ctx = Ctx(seed); b = ctx.b; (O, R), ln = saw_frame(); f = (np.zeros(3), R); w = (D - .10) / 10 - .07 - .012; h = ln * .53 - .135 - .012; a = w / 2; z = lambda q: -.006 - q; s = .045
    for k, e in enumerate(((-a, -a + s, z(h), z(0)), (a - s, a, z(h), z(0)))): tb(b, f, *e, -.022, .020, TIMBER, key_seed(seed, k), "v", checks=0, step=.4)
    for k, (q0, q1) in enumerate(((h, h - .055), (s, 0))): tb(b, f, -a + s, a - s, z(q0), z(q1), -.021, .019, TIMBER, key_seed(seed, "r", k), checks=0)
    gl(b, f, rect(-a + .03, a - .03, z(h - .03), z(.03)), .001, 1); bx(b, f, -.010, .010, z(h - .05), z(s), -.016, .014, IRON, 3, "v", r=0); [flat(b, f, [(x - .02, z(-.02)), (x + .02, z(-.02)), (x + .016, z(.14)), (x - .016, z(.14))], .026, .006, IRON, k) for k, x in enumerate((-a + .07, a - .07))]; tube(b, [R @ np.array([x, z(h - .02), y]) for x, y in ((0, .02), (0, .05), (0, .06))] + [R @ np.array([0, z(h + .07), .055])], .006, IRON, 6, 4); ctx.hulls.append([tuple(R @ np.array(p)) for p in box_hull(-a, a, z(h), z(0), -.022, .022)])
    return done(ctx, module=None, pivot="hinge line, middle of the top edge", connections=[("hinge", (0, 0, 0), tuple(-R[:, 2]))], view=dict(az=-160, ground_z=-.8), close=dict(at=(0, 0, -.35), az=-160, pitch=10, dist=1.1), notes="Turns about the Y axis; opening outwards by up to 35 degrees lifts the lower edge towards -X.")

# ---------------------------------------------------------------- 0025 flat parapet roof
PAR_H, PAR_T = .90, .30
def coping(b, f, u0, u1, z, seed, wall=PAR_T, moss=.25, n=None):
    """Weathered coping stones, sloping to the roof side, with a drip outside. f looks outwards."""
    n = n or max(1, int(round((u1 - u0) / .85))); r = np.random.default_rng(seed)
    for k in range(n):
        a, c = u0 + (u1 - u0) * k / n + .003, u0 + (u1 - u0) * (k + 1) / n - .003; q = r.uniform(-.003, .003); O, R = f; m = R @ np.array([(a + c) / 2, z + .045 + q, -wall / 2]) + O; hew(b, (c - a, .085, wall + .11), m, R @ rot("x", math.radians(-3.5) * 1), LIME, key_seed(seed, k), r=.014, amp=.004, chips=.014, grime=.55, moss=moss)
LTX, LTY = L / 13 * 4, (D - 2 * PAR_T - .02) / 24 * 14 + PAR_T + .01 - (D - 2 * PAR_T - .02) / 24 * 2       # middle of the lantern opening, on the paving grid
def flat_roof(seed, hole=False):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); FB = frame((L, D, 0), (0, 1, 0)); zf = lambda y: .13 + .03 * (np.asarray(y, float) - PAR_T) / (D - 2 * PAR_T)
    for s, f in ((0, FR), (1, FB)):
        o = [(L / 2 - .17, L / 2 + .17, .115, .285)] if s == 0 else []; cf = gable_colour(seed + s); surf(ctx, f, 0, L, 0, PAR_H, o, PLASTER, .008, .22, cf); O, R = f; fi = (O + R @ np.array([L, 0, -PAR_T]), R @ np.diag([-1, 1, -1.])); surf(ctx, fi, 0, L, .02, PAR_H, [(L - q[1], L - q[0], q[2], q[3]) for q in o], PLASTER, .006, .25, cf); coping(b, f, 0, L, PAR_H, key_seed(seed, "co", s), moss=.12 + .3 * s, n=5)
        ctx.hull(f, 0, L, 0, PAR_H + .09, -PAR_T, 0); drape(b, fi, 0, L, .10, .30, .006, LEAD, key_seed(seed, "up", s), nu=17, nv=3, amp=.004) if s else [drape(b, fi, a, c, .10, .30, .006, LEAD, key_seed(seed, "up", s, a), nu=9, nv=3, amp=.004) for a, c in ((0, L / 2 - .17), (L / 2 + .17, L))]
        for a, c in (((.002, L / 2 - .18), (L / 2 + .18, L - .002)) if s == 0 else ((.002, L - .002),)): bx(b, f, a, c, .003, PAR_H - .004, -PAR_T + .012, -.012, PLASTER, 4, r=0, grime=.4)
        for q in o: tunnel(b, f, rect(q[0], q[1], q[2], q[3])[::1], 0, -PAR_T, LEAD)
    x0, x1 = L / 2 - .16, L / 2 + .16                      # scupper chute that throws clear of the wall
    tb(b, FL, x0 - .03, x1 + .03, -.30, .34, .085, .118, LIME, key_seed(seed, "chute"), "v", checks=0, r=.010, wear=.006, step=.2, moss=.5, wet=.4); [tb(b, FL, a, a + .035, -.30, .0, .115, .20, LIME, key_seed(seed, "chl", a), "v", checks=0, r=.010, wear=.006, step=.15, moss=.35, wet=.2) for a in (x0 - .03, x1 - .005)]
    ny, nx = 24, 13; ty, tx = (D - 2 * PAR_T - .02) / ny, L / nx; bed = lambda X, Y: zf(Y) - .012 + 0 * X; hx, hy = (2 * tx, 6 * tx), (PAR_T + .01 + 9 * ty, PAR_T + .01 + 15 * ty); y0, y1 = PAR_T - .01, D - PAR_T + .01
    parts = [(0, L, y0, y1)] if not hole else [(0, L, y0, hy[0]), (0, hx[0], hy[0], hy[1]), (hx[1], L, hy[0], hy[1]), (0, L, hy[1], y1)]
    for q in parts: field(b, *q, 2., bed, GRIT, lambda X, Y, Z: np.stack([0 * X + .1, 0 * X + .35, 0 * X + .7, 0 * X + .4], -1))
    for j in range(ny):
        for i in range(nx):
            if hole and 2 <= i < 6 and 9 <= j < 15: continue
            y = PAR_T + .01 + ty * (j + .5); x = tx * (i + .5); m = float(np.clip(.55 * fbm3(np.array([[x * .8, y * .8, 2.]]), 9, 3)[0] + .12, 0, 1)); wet = float(np.clip(.55 - y * .22, 0, .5)); box(b, (tx - .011, ty - .011, .030), (x + r.normal(0, .0012), y + r.normal(0, .0012), float(zf(y)) - .013 + r.uniform(-.0025, .0025)), rot("z", r.normal(0, .004)) @ rot("x", r.normal(0, .004)), CLAY, key_seed(seed, "t", i, j), r=.004, moss=m, wet=wet, grime=.45)
    for y in (2.6, 3.2, 3.8, 4.4, 5.0, 5.6): tb(b, FL, 2.55, 3.45, y - .045, y + .045, float(zf(y)) + .002, float(zf(y)) + .052, TIMBER, key_seed(seed, "dl", y), checks=0)       # duckboard walk
    for k in range(5): tb(b, FL, 2.58 + .172 * k, 2.58 + .172 * k + .145, 2.45, 5.75, .0 + float(zf(4.1)) + .056, float(zf(4.1)) + .080, TIMBER, key_seed(seed, "db", k), "v", checks=0, step=.7, fix=(2.6, 3.8, 5.0), moss=.15)
    for q in parts: e = (q[0], q[1], max(q[2], y0) - .04 * (q[2] == y0), q[3] + .04 * (q[3] == y1)); boards(b, FL, max(e[0], .005), min(e[1], L - .005), *e[2:], -.026, -.0, "v", key_seed(seed, "ce", q), .18, .26, cheap=True, grime=.4); bx(b, FL, q[0], q[1], .02 if q[2] == y0 else q[2], D - .02 if q[3] == y1 else q[3], .0, .085, GRIT, 3, r=0, grime=.8)
    for k in range(6): y = PAR_T + .62 + (D - 2 * PAR_T - 1.24) * k / 5; [tb(b, FL, *e, y - .08, y + .08, -.235, -.026, TIMBER, key_seed(seed, "be", k, e[0]), step=1., checks=1) for e in (((.005, hx[0] - .09), (hx[1] + .09, L - .005)) if hole and hy[0] < y < hy[1] else ((.005, L - .005),))]
    if hole:
        for x in (hx[0] - .045, hx[1] + .045): tb(b, FL, x - .045, x + .045, 2.24, 5.76, -.230, -.026, TIMBER, key_seed(seed, "tm", x), "v", checks=1, step=.8)
        for e, g in (((hx[0] - .022, hx[0], hy[0] - .02, hy[1] + .02), "v"), ((hx[1], hx[1] + .022, hy[0] - .02, hy[1] + .02), "v"), ((hx[0], hx[1], hy[0] - .022, hy[0]), "u"), ((hx[0], hx[1], hy[1], hy[1] + .022), "u")): tb(b, FL, *e, -.245, .150, TIMBER, key_seed(seed, "ln", e[0], e[2]), g, checks=0, step=.8)
        ctx.hbox(LTX - .73, LTX + .73, LTY - 1.04, LTY + 1.04, -.03, .30)
    ctx.hbox(0, L, 0, D, -.03, .145); ctx.hbox(2.55, 3.45, 2.45, 5.75, .145, .225); return done(ctx, module=(L, 0, 0), tiles=("x",), pivot="front left corner: x = 0 bay line, y = 0 front wall face, z = 0 wall head", connections=ROOF_PTS + [("scupper", (L / 2, -.30, .12), (0, -1, 0)), ("roof_deck", (0, PAR_T, .13), (-1, 0, 0))] + ([("lantern", (LTX, LTY, .145), (0, 0, 1))] if hole else []),
        view=dict(az=-62, eye=5.2, ground_z=-1.0), close=dict(at=(2., .3, .2), az=68, pitch=40, dist=2.5), notes="Walkable roof for a 4 x 8 m terrace house: clay paviours falling to a front scupper, lead upstands, parapets 0.90 m high front and back, beams and boarded ceiling below. Repeats every 4 m; ORRA-0025 SideParapet closes the ends." + (" With a trimmed opening of 1.23 x 1.85 m for the lantern ORRA-0032." if hole else ""))
flat_lantern = lambda seed: flat_roof(seed, True)
def flat_side(seed):
    ctx = Ctx(seed); b = ctx.b; f = frame((0, D, 0), (-1, 0, 0)); cf = gable_colour(seed); surf(ctx, f, 0, D, 0, PAR_H, [], PLASTER, .004, .25, cf, w=.010); fi = frame((PAR_T, 0, 0), (1, 0, 0)); surf(ctx, fi, PAR_T - .01, D - PAR_T + .01, .10, PAR_H, [], PLASTER, .006, .25, cf); coping(b, f, PAR_T + .052, D - PAR_T - .052, PAR_H - .004, key_seed(seed, "co"), n=8); drape(b, fi, PAR_T, D - PAR_T, .10, .31, .006, LEAD, key_seed(seed, "up"), nu=28, nv=3, amp=.004)
    bx(b, FL, -.0083, PAR_T - .010, .004, D - .004, .0, PAR_H - .008, PLASTER, 4, r=0, grime=.4); ctx.hbox(0, PAR_T, 0, D, 0, PAR_H + .09); return done(ctx, module=None, pivot="same corner as the bay it closes", connections=[("bay", (0, 0, 0), (1, 0, 0))], view=dict(az=-145, eye=2.6, ground_z=-1.0), close=dict(at=(.1, 1., .9), az=-40, pitch=28, dist=1.8), notes="Side parapet 0.30 m thick on the inside of the bay line. For the other end turn it by 180 degrees and put it at (4 n, 8, 0).")

# ---------------------------------------------------------------- 0026 curved slate roof
CR, CA0, CA1 = 4. / (math.sin(math.radians(62)) - math.sin(math.radians(20))), math.radians(62), math.radians(20)
CV_TOP = CR * (math.cos(CA1) - math.cos(CA0)); CV_LEN = CR * (CA0 - CA1); CV_KICK, CV_KA = .50, math.radians(33)
def curve_pt(s, off=0.):
    """Point (y, z, slope angle) of the underside of the boarding at arc length s from the wall face; off is measured outwards."""
    if s < 0: a = CV_KA; y, z = s * math.cos(a), s * math.sin(a)
    else: a = CA0 - s / CR; y, z = CR * (math.sin(CA0) - math.sin(a)), CR * (math.cos(a) - math.cos(CA0))
    return y - off * math.sin(a), z + off * math.cos(a), a
def curve_frame(s, off, x0=0.): y, z, a = curve_pt(s, off); return np.array([x0, y, z]), np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
def curved_half(seed, x0, x1, ribs, moss):
    b = Buf(); W = x1 - x0; r = np.random.default_rng(seed); n = 32; ss = np.linspace(-CV_KICK, CV_LEN, n + 1)
    for k in range(n):                                    # boards bent over the ribs
        O, R = curve_frame((ss[k] + ss[k + 1]) / 2, .012 + .0008 * (k % 2), x0); h = (ss[k + 1] - ss[k]) / 2; box(b, (W, 2 * h + .004, .024), O + np.array([W / 2, 0, 0]), R, TIMBER, key_seed(seed, "bd", k), r=0, grime=.5)
    m = 30; ex = (CV_LEN + CV_KICK) / m
    for j in range(m):
        s = -CV_KICK - .03 + j * ex; O, R = curve_frame(max(s, -CV_KICK) + .5 * ex, .030, x0); fr = (O - R[:, 1] * (.5 * ex + (.03 if j == 0 else 0)), R); w = split_len(W, .17, .27, r); A = np.cumsum(w) - w / 2; N = len(A); bad = (r.random(N) < .04) & (j > 0); ang = r.normal(0, .010, N) + bad * r.normal(0, .05, N); C = r.normal(0, .004, N) - bad * r.uniform(.008, .035, N); kk = r.choice(4, N, p=(.79, .07, .07, .07)); mo = np.clip(moss * (.3 + 1.4 * fbm3(np.c_[A * .9, 0 * A + s * .9, 0 * A + seed % 97], 5, 3)), 0, 1)
        for v in range(4): q = kk == v; stamp2(b, slate_tpl(v, 1., ex * 1.75, .010, .016), fr, A[q], C[q], SLATE, key_seed(seed, j, v), (w * .985)[q], None, ang[q], 0 * A[q] + .002, moss=mo[q], spread=.20); stamp2(b, under(slate_tpl(v, 1., ex * 1.75, .010, .016)), fr, A[q], C[q], SLATE, key_seed(seed, j, v), (w * .985)[q], None, ang[q], 0 * A[q] + .002, moss=mo[q])
    for k, x in enumerate(ribs):                           # laminated plank ribs: two plies with staggered joints
        for q, dx in ((0, -.026), (1, .026)):
            P = np.array([(x0 + x + dx, *curve_pt(s, -.105)[:2]) for s in np.linspace(.0, CV_LEN - .06, 15)]); sweep(b, P, .049, .19, (1, 0, 0), TIMBER, key_seed(seed, "rib", k, q), .5)
        for s in np.linspace(.35, CV_LEN - .4, 8): y, z, a = curve_pt(s, -.105); rod(b, (x0 + x - .066, y, z), (x0 + x + .066, y, z), .011, TIMBER, 3, 6)
        P = np.array([(x0 + x, *curve_pt(s, -.075)[:2]) for s in (-CV_KICK + .03, -.02, .30)]); sweep(b, P, .07, np.array([.09, .13, .12]), (1, 0, 0), TIMBER, key_seed(seed, "kick", k), .5)
    return b
def curved_bay(seed):
    ctx = Ctx(seed); b = ctx.b; ribs = [L / 12 + L / 6 * k for k in range(6)]; b.merge(curved_half(key_seed(seed, "S"), 0, L, ribs, .25)); b.merge(curved_half(key_seed(seed, "N"), 0, L, ribs, .6).xform(rot("z", math.pi), (L, D, 0)))
    for k, x in enumerate(ribs): z = 2.25; a = math.acos(math.cos(CA0) + (z + .10) / CR); y = CR * (math.sin(CA0) - math.sin(a)) + .10; tb(b, FL, x + .053, x + .098, y, D - y, z, z + .16, TIMBER, key_seed(seed, "col", k), "v", checks=1, step=.9, fix=(y + .15, D - y - .15)); [bolt(b, (x + .098, q, z + .08), (1, 0, 0), .010, k) for q in (y + .15, D - y - .15)]
    for y in (.17, D - .17): tb(b, FL, 0, L, y - .09, y + .09, 0, .10, TIMBER, key_seed(seed, "pl", y), checks=1, step=1.2)
    zt = CV_TOP + .03 / math.cos(CA1) + .035; roll_cap(b, (0, H2, zt), (L, H2, zt), math.tan(CA1), LEAD, key_seed(seed, "rc"), rad=.040, wing=.17); tb(b, FL, 0, L, H2 - .025, H2 + .025, CV_TOP - .24, CV_TOP + .0, TIMBER, key_seed(seed, "rb"), step=1.2)
    y, z, _ = curve_pt(-CV_KICK, .0); [tb(b, FL, 0, L, q - .012, q + .012, z - .09, z + .035, TIMBER, key_seed(seed, "fa", q), checks=0) for q in (y + .008, D - y - .008)]
    ss = [-CV_KICK, 0, .9, 2.1, 3.5, CV_LEN]
    for g in (0, 1):
        for s0, s1 in zip(ss[:-1], ss[1:]): ctx.hulls.append([(x, q if g == 0 else D - q, zz) for x in (0, L) for s, off in ((s0, -.02), (s0, .05), (s1, -.02), (s1, .05)) for q, zz, _ in (curve_pt(s, off),)])
    return done(ctx, module=(L, 0, 0), tiles=("x",), pivot="front left corner of the bay: y = 0 front wall face, z = 0 wall head", connections=ROOF_PTS + [("ridge", (0, H2, zt), (-1, 0, 0))], view=dict(az=-46, eye=4.4, ground_z=-1.4), close=dict(at=(1.6, .5, .9), az=-72, pitch=20, dist=2.5),
        notes="Bow-shaped roof on plank ribs, 8 m deep, 3.5 m high, flared at the eaves. The slope runs from 62 degrees at the wall to 20 degrees at the ridge, so ORRA-0027, 0032 to 0034 do not sit on it. Open underneath: ribs, boards and collars are modelled. Repeats every 4 m.")
def curved_end(seed):
    ctx = Ctx(seed); b = ctx.b; vg = .16; b.merge(curved_half(key_seed(seed, "S"), -vg, 0, [], .25)); b.merge(curved_half(key_seed(seed, "N"), 0, vg, [], .6).xform(rot("z", math.pi), (0, D, 0))); zt = CV_TOP + .03 / math.cos(CA1) + .035; roll_cap(b, (-vg - .02, H2, zt), (0, H2, zt), math.tan(CA1), LEAD, 3, rad=.040, wing=.17); roll_end(b, (-vg - .02, H2, zt), (0, H2, zt), math.tan(CA1), LEAD, rad=.040, wing=.17, drop=.030)
    pts = [curve_pt(s, .010)[:2] for s in np.linspace(0, CV_LEN, 13)]; out = [(-y, z) for y, z in pts] + [(-(D - y), z) for y, z in pts[::-1][1:]]; g = frame((0, 0, 0), (-1, 0, 0)); c = (-H2, 1.75); lp = star_wall(b, g, out, c, .30, .008, BRICK, gable_colour(seed), .004, 6, seed); star_wall(b, frame((.30, 0, 0), (1, 0, 0)), [(-u, v) for u, v in out], (H2, 1.75), .30, 0., PLASTER, gable_colour(seed), .004, 4, seed); tunnel(b, g, lp, .008, -.30, BRICKFACE); tunnel(b, g, ccw(out)[::-1], .008, -.30, GRIT)     # hole and closed rim of the wall
    n = 26
    for k in range(n): a0, a1 = 2 * math.pi * k / n + .010, 2 * math.pi * (k + 1) / n - .010; prism(b, [(c[0] + q * math.cos(t), c[1] + q * math.sin(t)) for q, t in ((.292, a0), (.41, a0), (.41, a1), (.292, a1))], (g[0] + g[1][:, 2] * (.020 + .003 * (k % 3)), g[1]), .10, BRICKFACE, key_seed(seed, "ro", k), back=False)
    for k in range(10):                                   # clay louvre slats in the round vent, dark board behind
        v = -.27 + .06 * k; h = math.sqrt(max(.296 ** 2 - v * v, 2e-3)); box(b, (2 * h, .085, .012), g[0] + g[1] @ np.array([c[0], c[1] + v, -.10]), g[1] @ rot("x", math.radians(42)), CLAY, key_seed(seed, "sl", k), r=0, grime=.5)
    prism(b, [(c[0] + .31 * math.cos(t), c[1] + .31 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 20, endpoint=False)], (g[0] - g[1][:, 2] * .17, g[1]), .03, TIMBER, 3, grime=1.)
    for s in (0, 1): P = np.array([(-vg - .014 + .0025 * s, y if s == 0 else D - y, z) for y, z, _ in (curve_pt(q, -.055) for q in np.r_[-CV_KICK - .02, -.25, 0, np.linspace(.12, CV_LEN, 18)])]); sweep(b, P, .028, np.r_[.13, .16, .19, np.full(18, .20)], (1, 0, 0), TIMBER, key_seed(seed, "bg", s), .5, bevel=.15)
    y, z, _ = curve_pt(-CV_KICK, .0); [tb(b, FL, -vg, 0, q - .012, q + .012, z - .09, z + .035, TIMBER, key_seed(seed, "fa", q), checks=0) for q in (y + .008, D - y - .008)]; f = frame((-vg - .02, H2, 0), (-1, 0, 0)); tb(b, f, -.07, .07, CV_TOP - .30, CV_TOP + .07, -.02, .020, TIMBER, key_seed(seed, "key"), "v", checks=0, fix=(CV_TOP - .1,))
    for g_ in (0, 1): ctx.hulls.append([(x, q if g_ == 0 else D - q, zz) for x in (0, .30) for q, zz in [curve_pt(s)[:2] for s in np.linspace(0, CV_LEN, 7)] + [(H2, 0)]])
    return done(ctx, module=None, pivot="same corner as the bay it closes", connections=[("bay", (0, 0, 0), (1, 0, 0))], view=dict(az=-142, eye=3., ground_z=-1.4), close=dict(at=(-.1, 4., 1.8), az=-165, pitch=6, dist=2.4), notes="Bow-shaped brick gable, 0.30 m thick, with verge boards and a fixed clay louvre. For the other end turn it by 180 degrees and put it at (4 n, 8, 0).")
