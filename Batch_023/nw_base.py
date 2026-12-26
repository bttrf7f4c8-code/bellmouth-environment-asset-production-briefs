"""Shared helpers of the narrow (V2) and wide (V3) roof kit. Same axes as ORRA-0021 to 0040: x along the eave, y from the front wall face inwards, z = 0 wall head."""
from kit_galleries import *
from orra_arch_parts import window, surround, wall

tand = lambda a: math.tan(math.radians(a))
def turned(b, L_, D_): return b.xform(rot("z", math.pi), (L_, D_, 0))                 # front half -> back half of a building L_ x D_
def bay_points(L_): return [("bay_start", (0, 0, 0), (-1, 0, 0)), ("bay_end", (L_, 0, 0), (1, 0, 0))]
def rafters(b, fr, xs, c0, c1, seed, hw=.040, dp=.11, step=.9, fix=()):
    for k, a in enumerate(xs): tb(b, fr, a - hw, a + hw, c0, c1, -DECK - dp, -.036, TIMBER, key_seed(seed, "rf", k), "v", step=step, fix=fix)
def fascia(b, x0, x1, y, z0, z1, seed, t=.024): tb(b, FL, x0, x1, y - t / 2, y + t / 2, z0, z1, TIMBER, seed, checks=0, step=1.)

def star_wall2(b, fr, outline, c, rad, w, mat, cfn, amp=.006, rings=5, seed=0, n=56, extra=()):
    """Wall sheet with one hole for a stepped or curved outline: every point of it must be visible from c. rad = radius, or a function of the angle for holes that are not round (extra = angles of its corners)."""
    P = ccw(outline); c = np.asarray(c, float); an = np.sort(np.unique(np.round(np.r_[np.linspace(-np.pi, np.pi, n, endpoint=False), np.arctan2(*(P - c).T[::-1]), list(extra)], 7))); rad = rad(an) if callable(rad) else np.full(len(an), rad); d = np.stack([np.cos(an), np.sin(an)], 1); far = np.full(len(an), 9e9)
    for p, q in zip(P, np.roll(P, -1, 0)):
        e = q - p; nn = np.array([e[1], -e[0]]); den = d @ nn; k = np.flatnonzero(den > 1e-9); s = ((p - c) @ nn) / den[k]; h = ((c + d[k] * s[:, None] - p) @ e) / (e @ e); g = (h > -1e-6) & (h < 1 + 1e-6) & (s > 0); far[k[g]] = np.minimum(far[k[g]], s[g])
    t = np.linspace(0, 1, rings + 1) ** 1.25; m = len(an); X = c + d[None] * (rad + (far - rad)[None] * t[:, None])[..., None]; O, R = fr; nz = fbm3(np.c_[X.reshape(-1, 2) * 1.7, np.full(m * (rings + 1), seed % 77)], 4, 3) * amp; nz[:m] = 0; nz[-m:] = 0; V = np.c_[X.reshape(-1, 2), w + nz]; W = V @ R.T + O; i, j = [q.ravel() for q in np.meshgrid(np.arange(rings), np.arange(m), indexing="ij")]; j1 = (j + 1) % m
    F = np.stack([i * m + j, (i + 1) * m + j, (i + 1) * m + j1, i * m + j1], 1); b.add(W, F, (V[:, :2] / TILE_M[mat])[F], cfn(W), mat); return X[0]
def ring_stones(b, fr, c, seed, r0=.388, r1=.56, n=16, w=.024, mat=LIME, key=4):
    """Dressed stones round a circular opening; every key-th one is longer."""
    for k in range(n): a0, a1 = 2 * math.pi * k / n + .010, 2 * math.pi * (k + 1) / n - .010; ro = r1 + .05 * (k % key == 0); wedge(b, [(c[0] + q * math.cos(t), c[1] + q * math.sin(t)) for q, t in ((r0, a0), (ro, a0), (ro, a1), (r0, a1))], fr, w, .14, mat, key_seed(seed, "vo", k), r=.010, amp=.003, chips=.010, grime=.45)

def seam_sheet(b, fr, a0, a1, cl, n, seed, mat=None, bulge=None, seams=True, ends=True, h=.040, joints=True, w=.004, lip=.035):
    """Standing-seam sheets from the eave (c = -lip) to c = cl. n = whole pans; the module line runs through the middle of a pan. bulge(c) bends the sheet out of the plane."""
    mat = mat or TERNE; O, R = fr; r = np.random.default_rng(seed); p = (a1 - a0) / n; e = np.r_[a0, a0 + p / 2 + p * np.arange(n), a1]; up = bulge or (lambda c: 0 * np.asarray(c, float))
    for i, (a, c) in enumerate(zip(e[:-1], e[1:])):
        g = 0 if i in (0, n) else i; js = [-lip] + ([cl * (.34 + .16 * (g % 3)) + r.uniform(-.06, .06) * (g > 0)] if joints and cl > 1.6 else []) + [cl]
        for k, (q0, q1) in enumerate(zip(js[:-1], js[1:])):
            sh = r.uniform(.25, .75); n0 = len(b.C); drape(b, fr, a, c, q0, q1, w, mat, key_seed(seed, "pan", g, k), nu=3, nv=max(4, int((q1 - q0) / .16)), amp=.005, t=.003, grime=.30 + .25 * r.random(), fn=lambda X, Y: up(Y))
            for q in b.C[n0:]: q[:, 3] = sh if g else .5
            if k: s = np.array([[a + .006, q0 + .013], [c - .006, q0 + .013]]); tb(b, (O + R[:, 2] * float(up(q0 + .013)), R), a + .006, c - .006, q0 - .004, q0 + .030, w + .002, w + .010, mat, key_seed(seed, "we", i, k), checks=0, r=.003, grime=.6)
    if seams:
        for k in range(n):
            x = a0 + p / 2 + p * k; s = np.linspace(-lip + .005, cl - .02, max(5, int(cl / .35) + 2)); hh = np.r_[.018, np.full(len(s) - 1, h)]; P = np.stack([x + r.normal(0, .002, len(s)), s, w + hh / 2 + up(s)], 1) @ R.T + O; sweep(b, P, .013, hh, (R[:, 0]), mat, key_seed(seed, "seam", k), .5, bevel=.35); Q = P + R[:, 2] * (hh / 2 - .004)[:, None]; tube(b, Q[1:], .0098, mat, 5, key_seed(seed, "roll", k), grime=.55)

def ring_wall(seed, L_, D_, h, front=(), back=(), trims="stone", sill=True, paint=P_BLUE, title="", house="", string=(), plates=(), look=None):
    """Low wall ring for the plan of a house: lifts the roof so that the stair of the house has headroom in the attic. front/back = window openings."""
    ctx = Ctx(seed); b = ctx.b; t = .30
    for q, (o, n, ln) in enumerate((((0, 0, 0), (0, -1, 0), L_), ((L_, 0, 0), (1, 0, 0), D_), ((L_, D_, 0), (0, 1, 0), L_), ((0, D_, 0), (-1, 0, 0), D_))):
        f = frame(o, n); ops = [dict(type="window", x0=x - w / 2, x1=x + w / 2, z0=z, z1=z + hh) for x, w, z, hh in ((front, (), back, ())[q])]; wall(ctx, f, ln, .0, h, "plaster", ops, il=t, ir=t, z_ground=-3., z_eave=h + .2)
        for op in ops: surround(ctx, f, op, trims, sill); window(ctx, f, op, paint)
        for z0, z1, g in ((h - .012, h, -.004), (0., .10, .014)): prism(b, [(g, g), (ln - g, g), (ln - t + g, t - g), (t - g, t - g)], (np.asarray(o, float) + (0, 0, z1), np.stack([f[1][:, 0], -np.asarray(n, float), np.array([0, 0, 1.])], 1)), z1 - z0, GRIT, key_seed(seed, "hd", q, z0), grime=.6)
        if q in (0, 2):                                    # string course over the joint, tie plates over the floor beams
            r = np.random.default_rng(key_seed(seed, "sc", q)); m = max(2, int(round(ln / 1.0))); e = np.r_[0, ln * np.arange(1, m) / m + r.uniform(-.12, .12, m - 1), ln]; [hew(b, (x1 - x0 - .006, .13, .10), f[0] + f[1] @ np.array([(x0 + x1) / 2, .045, -.020]), I3, LIME, key_seed(seed, "st", q, k), r=.012, chips=.012, amp=.003, grime=.5, moss=.10 + .25 * (q == 2)) for k, (x0, x1) in enumerate(zip(e[:-1], e[1:]))]
            for x in plates: lathe(b, [(.105, .0), (.105, .010), (.094, .015), (.034, .018), (.034, .032), (.012, .040), (0, .041)], f[0] + f[1] @ np.array([x, .22, .0]), n, 20, IRON, 7, grime=.6)
    return ctx
