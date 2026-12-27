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

# ---------------------------------------------------------------- 0025 flat parapet roof
PAR_H, PAR_T = .90, .30
def coping(b, f, u0, u1, z, seed, wall=PAR_T, moss=.25, n=None):
    """Weathered coping stones, sloping to the roof side, with a drip outside. f looks outwards."""
    n = n or max(1, int(round((u1 - u0) / .85))); r = np.random.default_rng(seed)
    for k in range(n):
        a, c = u0 + (u1 - u0) * k / n + .003, u0 + (u1 - u0) * (k + 1) / n - .003; q = r.uniform(-.003, .003); O, R = f; m = R @ np.array([(a + c) / 2, z + .045 + q, -wall / 2]) + O; hew(b, (c - a, .085, wall + .11), m, R @ rot("x", math.radians(-3.5) * 1), LIME, key_seed(seed, k), r=.014, amp=.004, chips=.014, grime=.55, moss=moss)

# ---------------------------------------------------------------- 0026 curved slate roof
CR, CA0, CA1 = 4. / (math.sin(math.radians(62)) - math.sin(math.radians(20))), math.radians(62), math.radians(20)
CV_TOP = CR * (math.cos(CA1) - math.cos(CA0)); CV_LEN = CR * (CA0 - CA1); CV_KICK, CV_KA = .50, math.radians(33)
def curve_pt(s, off=0.):
    """Point (y, z, slope angle) of the underside of the boarding at arc length s from the wall face; off is measured outwards."""
    if s < 0: a = CV_KA; y, z = s * math.cos(a), s * math.sin(a)
    else: a = CA0 - s / CR; y, z = CR * (math.sin(CA0) - math.sin(a)), CR * (math.cos(a) - math.cos(CA0))
    return y - off * math.sin(a), z + off * math.cos(a), a
