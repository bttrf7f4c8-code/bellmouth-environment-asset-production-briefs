"""ORRA-0524 to 0526 and 1024 to 1026: sawtooth, flat and curved roofs, narrow and wide."""
from nw_base import *

# ---------------------------------------------------------------- 0524 / 1024 sawtooth bays
class Saw:
    """Cross-section of one tooth in the x-z plane: g0 foot and g1 head of the glazing, zlo height of the slope at the next valley."""
    def __init__(s, L_, D_, g0, g1, zlo=.05): s.L, s.D, s.g0, s.g1, s.zlo = L_, D_, np.array(g0, float), np.array(g1, float), zlo; s.t = (s.g1[1] + .02 - zlo) / (L_ - s.g1[0]); s.cs = 1 / math.hypot(1, s.t); s.cl = (L_ - s.g1[0] + .10) / s.cs; v = np.array([s.g1[0] - s.g0[0], 0, s.g1[1] - s.g0[1]]); s.ln = np.linalg.norm(v); v = v / s.ln; w = np.array([-v[2], 0, v[0]]); s.G = (np.array([s.g0[0], 0, s.g0[1]]), np.stack([np.cross(v, w), v, w], 1)); s.top = lambda x: zlo + (L_ - x) * s.t
VG = .10
def saw_shell(ctx, S, seed, sheet):
    """Valley gutter, gable cheeks, crest and hulls: common to every sawtooth bay."""
    b = ctx.b; L_, D_, g0, g1 = S.L, S.D, S.g0, S.g1; roll_cap(b, (g1[0] - .05, -VG - .01, g1[1] + .095), (g1[0] - .05, D_ + VG + .01, g1[1] + .095), S.t * .8, LEAD, key_seed(seed, "cr"), wing=.15)
    drape(b, FL, -.02, g0[0] - .02, -VG, D_ + VG, .035, LEAD, key_seed(seed, "gt"), nu=6, nv=max(9, int(D_ * 3.5)), amp=.005, wet=.35, grime=.6, fn=lambda X, Y: .012 * (Y / D_) + .10 * np.clip((X - g0[0] + .09) / .07, 0, 1) + .012 * np.clip((.03 - X) / .05, 0, 1)); tb(b, FL, 0, g0[0] + .02, -VG, D_ + VG, .002, .024, TIMBER, key_seed(seed, "gbd"), "v", checks=0, step=1.6)
    for s, y in ((0, 0.), (1, D_)):
        f = frame((0, y, 0), (0, -1 if s == 0 else 1, 0)); g = 1 if s == 0 else -1; P = np.array([(g0[0] - .03, .0), (L_, .0), (L_, S.top(L_) + .03), (g1[0], S.top(g1[0]) + .02), (g0[0] - .03, g0[1])]) * (g, 1); strip_boards(b, f, P, key_seed(seed, "ch", s), .15, .22, -.05, -.026, grime=.6, moss=.1 + .2 * s); strip_boards(b, f, P, key_seed(seed, "ci", s), .3, .5, -.09, -.052, cheap=True)
        for (x0, z0), (x1, z1) in (((g0[0], g0[1]), (g1[0], g1[1])), ((g1[0] - .06, S.top(g1[0] - .06) + .02), (L_, S.top(L_) + .02))): ts(b, (x0, y - g * VG, z0), (x1, y - g * VG, z1), .026, .17, TIMBER, key_seed(seed, "vb", s, x0), step=.9, checks=0)
        ctx.hulls.append([(x, q, z) for q in ((.0, .09) if s == 0 else (D_ - .09, D_)) for x, z in ((g0[0], 0), (L_, 0), (L_, S.top(L_)), (g1[0], g1[1]), (g0[0], g0[1]))])
    ctx.hulls += [[(x, y, z) for y in (-VG, D_ + VG) for x, z in ((g1[0] - .08, g1[1] - .04), (g1[0] - .02, g1[1] + .13), (L_, S.zlo - .02), (L_, S.zlo + .09))], [(x, y, z) for y in (0, D_) for x, z in ((g0[0] - .05, g0[1]), (g0[0] + .08, g0[1] - .05), (g1[0] - .05, g1[1]), (g1[0] + .06, g1[1]))], box_hull(0, g0[0], -VG, D_ + VG, -.24, .05)]
def saw_lights(b, S, seed, us, rows, bars, vent=()):
    """Glass between the posts at u = us (frame of the glazing), rows = heights of the rails, bars = upright iron bars per light."""
    for k, (c, a) in enumerate(zip(us[:-1], us[1:])):
        a, c = a + .035, c - .035
        for q, (z0, z1) in enumerate(zip(rows[:-1], rows[1:])):
            gl(b, S.G, rect(a - .006, c + .006, z0 - .006, z1 + .006), -.030, key_seed(seed, "g", k, q))
            for j in range(1, bars + 1): bx(b, S.G, a + (c - a) * j / (bars + 1) - .010, a + (c - a) * j / (bars + 1) + .010, z0, z1, -.050, -.014, IRON, key_seed(seed, "gb", k, q, j), "v", r=0, grime=.6)
            for z in (z0, z1 - .018): tb(b, S.G, a, c, z, z + .018, -.028, -.006, TIMBER, key_seed(seed, "pt", k, q, z), checks=0, r=.004, wear=.002)
SN, SW = Saw(2.5, 6., (.30, .17), (.52, 1.42)), Saw(6., 12., (.52, .22), (1.35, 2.90))
def saw_narrow(seed):
    ctx = Ctx(seed); b = ctx.b; S = SN; O, R = G = S.G; L_, D_, ln = S.L, S.D, S.ln; pl = Plane((L_, -VG, S.zlo), (0, 1), (-1, 0), S.t); fr = cov(pl); W = D_ + 2 * VG; saw_shell(ctx, S, seed, "clay")
    boards(b, fr, 0, W, 0, S.cl - .02, -.036, -.006, "u", key_seed(seed, "un"), .16, .22, cheap=True); roofing(b, fr, rect(0, W, -.045, S.cl - .03), "clay", key_seed(seed, "ti"), .35, .03); n = 12
    rafters(b, fr, [VG + .06 + (D_ - .12) * k / n for k in range(n + 1)], .02, S.cl - .06, key_seed(seed, "r"), .036, .11)
    xr, zr = S.g1[0] - .05, S.g1[1] + .095; bx(b, FL, xr - .026, xr + .030, -VG - .004, D_ + VG + .004, zr - .075, zr + .040, TIMBER, key_seed(seed, "cc"), "v", r=0, grime=.7); [roll_end(b, (xr, *e), (xr, 3., e[1]), S.t * .8, LEAD, wing=.15) for e in ((-VG - .01, zr), (D_ + VG + .01, zr))]      # batten under the lead of the ridge, ends of the roll closed
    nc = int(round(W / .235)); cw = W / nc; a = np.linspace(-.008, W + .014, 9 * nc); top_ = lambda x: np.where((x > -cw / 2 - .0081) & (x < cw / 2 + .0141), -.012 * np.sin(np.pi * np.clip((x + cw / 2) / cw / .58, 0, 1)) + .043 * np.sin(np.pi * np.clip(((x + cw / 2) / cw - .55) / .47, 0, 1)) ** .8, -1.); w_ = np.max([top_(a - (k + .5) * cw) for k in range(nc)], 0) + .0165; O_, R_ = fr; c_ = S.cl - .011; k = np.arange(len(a) - 1); m = len(a)
    V_ = np.vstack([np.c_[a, 0 * a + c_, 0 * a - .012], np.c_[a, 0 * a + c_, w_], np.c_[a, 0 * a + c_ - .030, w_ - .008]]); F_ = np.vstack([np.stack([k + 1, k, k + m, k + m + 1], 1), np.stack([k + 1, k, k + m, k + m + 1], 1) + m]); b.add(V_ @ R_.T + O_, F_, np.c_[V_[:, 0], V_[:, 2] - V_[:, 1]][F_] / TILE_M[CLAY], [.05, .25, .6, .45], CLAY)      # clay closers under the ends of the top tiles
    for z0, z1, w0, w1, nm in ((-.06, .06, -.10, .035, "sill"), (ln - .10, ln + .03, -.10, .03, "head")): tb(b, G, -D_ - VG, VG, z0, z1, w0, w1, TIMBER, key_seed(seed, nm), step=.9, checks=1)
    us = np.linspace(-.05, -D_ + .05, 9); [tb(b, G, u - .035, u + .035, .05, ln - .09, -.09, .02, TIMBER, key_seed(seed, "mu", k), "v", checks=0, step=.8) for k, u in enumerate(us)]; saw_lights(b, S, seed, us, (.06, ln - .10), 3)
    tb(b, FL, .05, .27, .02, D_ - .02, -.22, .006, TIMBER, key_seed(seed, "gbm"), "v", step=1.1, checks=2, fix=(.5, 3., 5.5))
    return done(ctx, module=(L_, 0, 0), pivot="front left corner of the bay: x = 0 in the valley gutter, y = 0 front wall face, z = 0 wall head", connections=bay_points(L_), view=dict(az=-140, eye=3.2, ground_z=-1.4), close=dict(at=(.4, 1.6, .8), az=-160, pitch=12, dist=2.4),
        notes="Short tooth, 2.5 m along +X and 6 m across, for small workshops: tiled slope, almost upright glazing with eight lights, rafters every 0.49 m. Repeats every 2.5 m along +X; the low edge laps over the valley gutter of the next tooth, so the two edges are not meant to match. The glazing faces -X, away from the fixed sun. The last tooth needs ORRA-0524 EndEave. All lights are fixed. Underside open and modelled.")
def saw_wide(seed):
    ctx = Ctx(seed); b = ctx.b; S = SW; O, R = G = S.G; L_, D_, ln = S.L, S.D, S.ln; pl = Plane((L_, -VG, S.zlo), (0, 1), (-1, 0), S.t); fr = cov(pl); W = D_ + 2 * VG; saw_shell(ctx, S, seed, "metal")
    boards(b, fr, 0, W, 0, S.cl - .02, -.040, -.006, "v", key_seed(seed, "un"), .18, .26, cheap=True); seam_sheet(b, fr, 0, W, S.cl - .02, 20, key_seed(seed, "ss"))
    [tb(b, fr, a, a + .024, .0, S.cl - .03, -DECK - .02, .004, TIMBER, key_seed(seed, "ve", a), "v", checks=0, step=1.2) for a in (0, W - .024)]
    ys = np.linspace(.10, D_ - .10, 7); cs = [.35, S.cl * .36, S.cl * .68]      # principal rafters 1.97 m apart, purlins on top of them
    for k, c in enumerate(cs): tb(b, fr, .05, W - .05, c - .07, c + .07, -DECK - .135, -.040, TIMBER, key_seed(seed, "pu", k), step=1.1, checks=2)
    for k, y in enumerate(ys): tb(b, fr, y + VG - .075, y + VG + .075, .06, S.cl - .16, -DECK - .135 - .24, -DECK - .134, TIMBER, key_seed(seed, "pr", k), "v", step=.9, checks=2)
    for z0, z1, w0, w1, nm in ((-.09, .10, -.20, .035, "sill"), (ln - .19, ln + .03, -.20, .03, "head")): tb(b, G, -D_ - VG, VG, z0, z1, w0, w1, TIMBER, key_seed(seed, nm), step=.9, checks=2)
    us = -ys; h0, h1 = .10, ln - .19                       # girder behind the glass: posts, falling struts and iron rods carry the crest over 12 m
    for k, u in enumerate(us): tb(b, G, u - .070, u + .070, h0 - .02, h1 + .02, -.20, .015, TIMBER, key_seed(seed, "po", k), "v", checks=2, step=.6)
    P = lambda u, v, w: O + R @ np.array([u, v, w])
    for k in range(6):
        u0, u1 = us[k], us[k + 1]; up_ = k < 3; a, c = (P(u0 - .07, h1 - .10, -.135), P(u1 + .07, h0 + .10, -.135)) if not up_ else (P(u0 - .07, h0 + .10, -.135), P(u1 + .07, h1 - .10, -.135)); ts(b, a, c, .11, .13, TIMBER, key_seed(seed, "dg", k), up=R[:, 2], step=.5, checks=1); a, c = (P(u0, h0, -.125), P(u1, h1, -.125)) if not up_ else (P(u0, h1, -.125), P(u1, h0, -.125)); a, c = a + (0, 0, 0) - R[:, 2] * .085, c - R[:, 2] * .085; rod(b, a, c, .012, IRON, 5 + k, 7)
    z1_, z2_ = h0 + (h1 - h0) * .36, h0 + (h1 - h0) * .68; fine = []
    for k in range(6):
        u0, u1 = us[k] - .07, us[k + 1] + .07; mid = [u0 + (u1 - u0) * j / 3 for j in (1, 2)]; [tb(b, G, m - .030, m + .030, h0, h1, -.075, .012, TIMBER, key_seed(seed, "mu", k, m), "v", checks=0, step=.8) for m in mid]; [tb(b, G, u1, u0, z - .030, z + .030, -.068, .008, TIMBER, key_seed(seed, "tr", k, z), checks=0, step=.8) for z in (z1_, z2_)]; e = [u0 + .035] + mid + [u1 - .035]
        for q, (r0, r1) in enumerate(((h0, z1_ - .03), (z1_ + .03, z2_ - .03), (z2_ + .03, h1))): saw_lights(b, S, key_seed(seed, k, q), e, (r0, r1), 1)
    tb(b, FL, .08, .42, .02, D_ - .02, -.34, .006, TIMBER, key_seed(seed, "gbm"), "v", step=1.1, checks=3, fix=(.5, 4., 8., 11.5))
    return done(ctx, module=(L_, 0, 0), pivot="front left corner of the bay: x = 0 in the valley gutter, y = 0 front wall face, z = 0 wall head", connections=bay_points(L_), view=dict(az=-140, eye=5.0, ground_z=-1.4), close=dict(at=(.8, 4.2, 1.6), az=-165, pitch=6, dist=4.4),
        notes="Large tooth, 6 m along +X and 12 m across, for a shipyard hall: a timber girder with iron rods stands behind the glass and carries the crest from wall to wall, so the hall needs no posts under it; principal rafters every 1.97 m, sheet-metal slope. Repeats every 6 m along +X. The glazing faces -X, away from the fixed sun. The last tooth needs ORRA-1024 EndEave. All lights are fixed. Underside open and modelled.")
def _saw_end(seed, S, num, y_fix):
    ctx = Ctx(seed); b = ctx.b; L_, D_ = S.L, S.D; tb(b, FL, L_ - .115, L_ - .012, .02, D_ - .02, .0, .069, TIMBER, key_seed(seed, "pl"), "v", step=1., checks=1, grime=.7); tb(b, FL, L_ + .001, L_ + .029, -VG, D_ + VG, -.135, .084, TIMBER, key_seed(seed, "fa"), "v", step=.9, checks=2, r=.005, grime=.6, fix=y_fix); [nail(b, (L_ + .029, y, z), (1, 0, 0), .006, 3) for y in y_fix for z in (-.09, .03)]
    ctx.hbox(L_ - .115, L_ + .029, -VG, D_ + VG, -.13, .08); return done(ctx, module=None, pivot="same corner as the last bay, x = 0 in its valley gutter", connections=[("bay", (L_, 0, 0), (-1, 0, 0)), ("gutter", (L_ + .097, 0, .045), (0, -1, 0))], view=dict(az=-40, ground_z=-2.2), close=dict(at=(L_, .5, 0), az=-40, pitch=16, dist=1.4), notes=f"Wall plate and fascia for the outer low side of the last bay of {num}; without it a slot stays open under the boards. A gutter fits on the point `gutter`.")
saw_narrow_end = lambda seed: _saw_end(seed, SN, "ORRA-0524", (.5, 1.75, 3., 4.25, 5.5))
saw_wide_end = lambda seed: _saw_end(seed, SW, "ORRA-1024", (.6, 2.4, 4.2, 6., 7.8, 9.6, 11.4))

# ---------------------------------------------------------------- 0525 roof terrace 3 x 9.5 m with stair hood
def para_wall(ctx, o, n, ln, h, t, seed, holes=(), z0=.0, ends=(0., 0.)):
    """Plastered parapet: outer and inner sheet, mortar bed on top; openings are lined."""
    b = ctx.b; f = frame(o, n); cf = gable_colour(seed); surf(ctx, f, 0, ln, 0, h, holes, PLASTER, .006, .24, cf); O, R = f; fi = (O + R @ np.array([ln, 0, -t]), R @ np.diag([-1, 1, -1.])); surf(ctx, fi, ends[1], ln - ends[0], z0, h, [(ln - q[1], ln - q[0], q[2], q[3]) for q in holes], PLASTER, .005, .26, cf)
    for q in holes: tunnel(b, f, rect(*q), 0, -t, PLASTER)
    return f, fi
def pierced(b, f, hole, t, seed, n=5):
    """Opening filled with rows of half-round clay tiles set on edge."""
    x0, x1, z0, z1 = hole; w = (x1 - x0) / n; m = int((z1 - z0) / (w * .52)); h = (z1 - z0) / m; O, R = f
    for j in range(m):
        for i in range(n + (j % 2)):
            c = x0 + w * (i + .5 - .5 * (j % 2)); a = np.linspace(0, math.pi, 9); u = c + (w / 2 - .007) * np.cos(a); z = z0 + h * j + .004 + (h - .012) * np.sin(a); k = (u > x0 + .002) & (u < x1 - .002)
            if k.sum() < 3: continue
            sweep(b, np.stack([u[k], z[k], 0 * u[k] - t / 2], 1) @ R.T + O, t * .62, .014, R[:, 2], CLAY, key_seed(seed, i, j), .5)
def clay_coping(ctx, p0, p1, seed, t): p0, p1 = np.asarray(p0, float), np.asarray(p1, float); ridge(ctx, p0 + (0, 0, .030), p1 + (0, 0, .030), "clay", .72)
def deck_tiles(b, x0, x1, y0, y1, nx, ny, zf, seed, mat, hole=None, th=.030, gap=.010, moss=.12, wet=.2):
    """Paving on a mortar bed; tiles inside hole = (x0, x1, y0, y1) are left out and cut at its edge."""
    tx, ty = (x1 - x0) / nx, (y1 - y0) / ny; r = np.random.default_rng(seed); parts = [(x0, x1, y0, y1)] if hole is None else [(x0, x1, y0, hole[2]), (x0, hole[0], hole[2], hole[3]), (hole[1], x1, hole[2], hole[3]), (x0, x1, hole[3], y1)]; parts = [q for q in parts if q[1] - q[0] > .02 and q[3] - q[2] > .02]
    for q in parts: field(b, *q, 1.5, lambda X, Y: zf(Y) - .012 + 0 * X, GRIT, lambda X, Y, Z: np.stack([0 * X + .1, 0 * X + .35, 0 * X + .7, 0 * X + .4], -1)); bx(b, FL, *q, .004, float(min(zf(q[2]), zf(q[3]))) - .030, GRIT, 3, r=0, grime=.8)
    for j in range(ny):
        for i in range(nx):
            for a0, a1, c0, c1 in parts:
                u0, u1, v0, v1 = max(x0 + tx * i, a0), min(x0 + tx * (i + 1), a1), max(y0 + ty * j, c0), min(y0 + ty * (j + 1), c1)
                if u1 - u0 < .05 or v1 - v0 < .05: continue
                x, y = (u0 + u1) / 2, (v0 + v1) / 2; m = float(np.clip(.55 * fbm3(np.array([[x * .8, y * .8, 2.]]), 9, 3)[0] + moss, 0, 1)); box(b, (u1 - u0 - gap, v1 - v0 - gap, th), (x + r.normal(0, .001), y + r.normal(0, .001), float(zf(y)) - .013 + r.uniform(-.0025, .0025)), rot("x", r.normal(0, .004)), mat, key_seed(seed, "t", i, j), r=.004, moss=m, wet=wet * float(np.clip(1 - abs(y - y1) / 2.5, 0, 1)), grime=.45)
    return parts
TPH, TPT = .95, .22
HOOD = (1.52, 2.78, 2.72, 7.00)                            # outside of the stair hood of ORRA-0507: x0, x1, y0, y1
HZ0, HZ1 = 1.00, 2.42                                      # underside of its roof at the low and the high end
HDX, HDZ = 1.70, 2.02                                      # hinge side of the door, height of the opening
def terrace_narrow(seed):
    ctx = Ctx(seed); b = ctx.b; X, Y = 3., 9.5; t = TPT; zf = lambda y: .155 - .040 * (np.asarray(y, float) - t) / (Y - 2 * t); hx0, hx1, hy0, hy1 = HOOD; hole = (hx0 + .10, X - t - .002, hy0 + .10, hy1 - .13)
    H = [(.42, 1.32, .30, .76), (1.68, 2.58, .30, .76)]; para = [((0, 0, 0), (0, -1, 0), X, H), ((X, 0, 0), (1, 0, 0), Y, []), ((X, Y, 0), (0, 1, 0), X, [(X / 2 - .11, X / 2 + .11, .11, .27)]), ((0, Y, 0), (-1, 0, 0), Y, [])]
    for q, (o, n, ln, hs) in enumerate(para):
        f, fi = para_wall(ctx, o, n, ln, TPH, t, key_seed(seed, "p", q), hs, .06, (t, t))
        if q == 0: [pierced(b, f, h, t, key_seed(seed, "pc", k)) for k, h in enumerate(H)]
        a, c = f[0] + f[1] @ np.array([.0 if q % 2 else -.02, TPH, -t / 2]), f[0] + f[1] @ np.array([ln if q % 2 else ln + .02, TPH, -t / 2]); d = f[1][:, 0]; e = t if q % 2 else 0; clay_coping(ctx, a + d * e, c - d * e, key_seed(seed, "cc", q), t); ctx.hull(f, 0, ln, 0, TPH + .12, -t, 0)
        drape(b, fi, t, ln - t, .10, .26, .006, LEAD, key_seed(seed, "up", q), nu=max(9, int(ln * 4)), nv=3, amp=.004) if not hs or q == 0 else [drape(b, fi, a_, c_, .10, .26, .006, LEAD, key_seed(seed, "up", q, a_), nu=7, nv=3, amp=.004) for a_, c_ in ((t, ln / 2 - .11), (ln / 2 + .11, ln - t))]
    parts = deck_tiles(b, t - .01, X - t + .01, t - .01, Y - t + .01, 9, 32, zf, key_seed(seed, "dk"), CLAY, (hole[0], X - t + .01, hole[2], hole[3])); [ctx.hbox(*q, .0, float(zf((q[2] + q[3]) / 2)) + .004) for q in parts]
    tb(b, FL, X / 2 - .14, X / 2 + .14, Y - .26, Y + .24, .075, .108, LIME, key_seed(seed, "ch"), "v", checks=0, r=.010, wear=.006, step=.2, moss=.5, wet=.4); [tb(b, FL, a, a + .035, Y - .0, Y + .24, .105, .185, LIME, key_seed(seed, "cl", a), "v", checks=0, r=.010, wear=.006, step=.15, moss=.35) for a in (X / 2 - .14, X / 2 + .105)]
    # stair hood: three boarded walls on a timber frame, lean-to roof in sheet copper, door opening at the high end
    zr = lambda y: HZ0 + (HZ1 - HZ0) * (y - hy0) / (hy1 - hy0); z0 = .02; fw = frame((hx0, 0, 0), (-1, 0, 0)); fe = frame((hx1, 0, 0), (1, 0, 0)); fs = frame((0, hy0, 0), (0, -1, 0)); fn_ = frame((0, hy1, 0), (0, 1, 0)); ys = np.linspace(hy0 + .045, hy1 - .045, 6)
    for f, g in ((fw, -1), (fe, 1)):
        P = np.array([(g * hy0, z0), (g * hy1, z0), (g * hy1, zr(hy1)), (g * hy0, zr(hy0))]); strip_boards(b, f, P, key_seed(seed, "hw", g), .15, .21, -.026, .0, batten=.045, moss=.10, grime=.5)
        for k, y in enumerate(ys): tb(b, f, g * y - .04, g * y + .04, z0, zr(y) - .02, -.095, -.027, TIMBER, key_seed(seed, "hp", g, k), "v", checks=0, step=.7)
        ts(b, f[0] + f[1] @ np.array([g * hy0, zr(hy0) - .045, -.06]), f[0] + f[1] @ np.array([g * hy1, zr(hy1) - .045, -.06]), .066, .08, TIMBER, key_seed(seed, "ht", g), step=.8, checks=0)
        ctx.hulls.append([tuple(f[0] + f[1] @ np.array([g * y, z, w])) for w in (-.095, .02) for y, z in ((hy0, 0), (hy1, 0), (hy0, zr(hy0)), (hy1, zr(hy1)))])
    strip_boards(b, fs, rect(hx0, hx1, z0, zr(hy0)), key_seed(seed, "hs"), .15, .21, -.026, .0, batten=.045, moss=.15); ctx.hbox(hx0, hx1, hy0, hy0 + .1, 0, HZ0)
    dx0, dx1 = HDX, HDX + .86; zd = HDZ
    for u0, u1, k in ((-hx1, -dx1, 0), (-dx0, -hx0, 1)): strip_boards(b, fn_, rect(u0, u1, z0, zr(hy1)), key_seed(seed, "hn", k), .12, .20, -.026, .0, batten=.045); tb(b, fn_, *((u1 - .001, u1 + .06) if k == 0 else (u0 - .06, u0 + .001)), .14, zd + .06, -.10, .012, P_SAGE, key_seed(seed, "dj", k), "v", checks=0, step=.5)
    strip_boards(b, fn_, rect(-dx1, -dx0, zd + .06, zr(hy1)), key_seed(seed, "hl"), .15, .21, -.026, .0, batten=.045); tb(b, fn_, -dx1 + .06, -dx0 - .06, zd, zd + .06, -.10, .012, P_SAGE, key_seed(seed, "dh"), checks=0, step=.5); tb(b, FL, dx0 - .02, dx1 + .02, hy1 - .13, hy1 + .06, .03, .170, LIME, key_seed(seed, "ds"), checks=0, r=.012, wear=.010, step=.25, moss=.2)
    ctx.hbox(hx0, dx0 + .05, hy1 - .1, hy1, 0, HZ1); ctx.hbox(dx1 - .05, hx1, hy1 - .1, hy1, 0, HZ1); ctx.hbox(dx0, dx1, hy1 - .1, hy1, zd, HZ1); ctx.hbox(dx0, dx1, hy1 - .13, hy1 + .06, 0, .17)
    tt = (HZ1 - HZ0) / (hy1 - hy0); pl = Plane((hx0 - .10, hy0 - .16, zr(hy0 - .16)), (1, 0), (0, 1), tt); fr = cov(pl); W = hx1 - hx0 + .20; cl = (hy1 - hy0 + .16 + .22) / pl.c; boards(b, fr, 0, W, 0, cl, -DECK, -.028, "u", key_seed(seed, "hb"), .16, .22, cheap=True); boards(b, fr, 0, W, 0, cl, -.027, -.006, "v", key_seed(seed, "hc"), .2, .3, cheap=True); seam_sheet(b, fr, 0, W, cl + .02, 4, key_seed(seed, "hm"), COPPER, h=.03)
    [tb(b, fr, a, a + .022, -.01, cl + .01, -DECK - .03, .002, TIMBER, key_seed(seed, "hv", a), "v", checks=0, step=.8) for a in (-.001, W - .021)]; tb(b, fr, .022, W - .022, cl - .012, cl + .010, -DECK - .03, .002, TIMBER, key_seed(seed, "he"), checks=0, step=.6); slab_hull(ctx, pl, rect(0, W, 0, cl))
    fm = np.array([0, 0, 0.]); [drape(b, f, u0, u1, .14, .30, .010, LEAD, key_seed(seed, "hf", u0), nu=n_, nv=3, amp=.004) for f, u0, u1, n_ in ((fw, -hy1 - .01, -hy0 + .01, 17), (fs, hx0 - .01, hx1, 7))]
    return done(ctx, module=None, pivot="front left corner of the house: x = 0, y = 0 on the wall faces, z = 0 on the wall head (3.0 m above the floor of ORRA-0507)", connections=[("house", (0, 0, 0), (0, 0, -1)), ("scupper", (X / 2, Y + .24, .11), (0, 1, 0)), ("hood_door", (HDX + .062, hy1 + .012, .175), (0, 0, 1)), ("walk_height", (.8, 5., float(zf(5.))), (0, 0, 1))], view=dict(az=-60, eye=6.0, ground_z=-1.0), close=dict(at=(1.0, .2, .6), az=-70, pitch=26, dist=2.6),
        notes="Roof terrace for the row house ORRA-0507 (3 x 9.5 m), an alternative to its steep roof. A boarded hood with a copper roof covers the stair and lets out to the back; the passage beside it is 1.2 m wide. Clay paving falling to a scupper at the back, parapet 0.95 m plus tile coping, with two panels of half-round tiles set on edge at the front. Lies on the board floor of the house: no ceiling of its own. The door leaf is ORRA-0525 HoodDoor.")
def hood_door(seed):
    ctx = Ctx(seed); b = ctx.b; W, H = .73, 1.835; f = frame((0, 0, 0), (0, 1, 0)); f = (f[0], f[1]); u = lambda x: -x                    # leaf runs from the hinge towards +X, its outside looks to +Y
    r = np.random.default_rng(seed); xs = np.r_[0, np.cumsum(split_len(W, .14, .19, r))]
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): tb(b, f, -c + .0015, -a - .0015, .0, H, -.026, .0, P_SAGE, key_seed(seed, k), "v", checks=0, step=.5, r=.004, grime=.55)
    for k, z in enumerate((.22, .95, 1.62)): tb(b, f, -W + .02, -.02, z - .055, z + .055, -.050, -.027, P_SAGE, key_seed(seed, "l", k), checks=0, step=.4, r=.006)
    for z in (.22, 1.62): strap_hinge(b, f, -.012, z, .52, .0, key_seed(seed, "h", z), sg=-1)
    ring(b, f[0] + f[1] @ np.array([-W + .09, .98, .020]), .045, .006, (0, 1, 0), IRON, 5, 16, 6); lathe(b, [(.030, 0), (.028, .005), (.012, .008), (.010, .020), (0, .022)], f[0] + f[1] @ np.array([-W + .09, 1.02, .0]), (0, 1, 0), 10, IRON, 6)
    ctx.hbox(0, W, -.05, .0, 0, H); return done(ctx, module=None, pivot="hinge line at the bottom edge", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=125), close=dict(at=(.35, 0, 1.4), az=125, pitch=6, dist=1.3), notes="Turns about Z, opens outwards (0 to 100 degrees). Place it on the point `hood_door` of ORRA-0525.")

# ---------------------------------------------------------------- 1025 roof terrace 7 x 8 m with pergola
def terrace_wide(seed):
    ctx = Ctx(seed); b = ctx.b; X, Y, t = 7., 8., .30; hp = .98; zf = lambda y: .165 - .045 * (np.asarray(y, float) - t) / (Y - 2 * t); hole = (5.46, X - t + .01, 2.80, 6.98)
    for q, (o, n, ln, hs) in enumerate((((X, 0, 0), (1, 0, 0), Y, []), ((X, Y, 0), (0, 1, 0), X, [(1.45, 1.75, .11, .29), (5.25, 5.55, .11, .29)]), ((0, Y, 0), (-1, 0, 0), Y, []))):
        f, fi = para_wall(ctx, o, n, ln, hp, t, key_seed(seed, "p", q), hs, .06, (t if q == 1 else (.0 if q == 0 else t), t if q == 1 else (t if q == 0 else .0))); coping(b, f, .0 if q == 1 else (.36 if q == 0 else .30), ln if q == 1 else (ln - .30 if q == 0 else ln - .36), hp, key_seed(seed, "co", q), wall=t, moss=.25); ctx.hull(f, 0, ln, 0, hp + .09, -t, 0)
        cuts = [t] + [z for h in hs for z in (ln - h[1], ln - h[0])] + [ln - t]; cuts = sorted(cuts); [drape(b, fi, a, c, .11, .29, .006, LEAD, key_seed(seed, "up", q, a), nu=max(5, int((c - a) * 4)), nv=3, amp=.004) for a, c in zip(cuts[::2], cuts[1::2])]
    f = FR; lw = .42; fl, fil = para_wall(ctx, (0, 0, 0), (0, -1, 0), X, lw, t, key_seed(seed, "pf"), [], .06, (t, t)); px = [.17, 2.39, 4.61, 6.83]      # front: low wall, four piers, iron rails between them
    for k, x in enumerate(px): hew(b, (.36, .36, hp + .05), (x + (.01 if k == 0 else -.01 if k == 3 else 0), .165, (hp + .05) / 2 + .001), I3, PLASTER, key_seed(seed, "pi", k), r=.018, amp=.004, chips=.008, grime=.45); hew(b, (.46, .46, .085), (x, .165, hp + .092), I3, LIME, key_seed(seed, "pc", k), r=.018, amp=.003, chips=.014, grime=.6, moss=.3); hew(b, (.34, .34, .06), (x, .165, hp + .162), I3, LIME, key_seed(seed, "pd", k), r=.022, amp=.003, chips=.010, grime=.6, moss=.3); ctx.hbox(x - .18, x + .18, -.02, .35, 0, hp + .15)
    for k in range(3):
        a, c = px[k] + .19, px[k + 1] - .19; coping(b, f, a, c, lw, key_seed(seed, "cf", k), wall=t, n=2); y = t / 2; [sweep(b, [(a - .02, y, z), ((a + c) / 2, y, z), (c + .02, y, z)], .036 if z > .9 else .026, .014, (0, 1, 0), IRON, 4 + k, .7, bevel=.2) for z in (.60, 1.00)]; m = 13
        for i in range(m): x = a + (c - a) * (i + .5) / m; rod(b, (x, y, .60), (x, y, 1.0), .008, IRON, 5, 6); (ring(b, (x, y, .80), .048, .0055, (0, 1, 0), IRON, 6, 14, 5) if i % 3 == 1 else None)
        for x in (a + (c - a) * .25, a + (c - a) * .75): rod(b, (x, y, .48), (x, y, .62), .012, IRON, 5, 7)
        ctx.hbox(a, c, 0, t, 0, 1.02)
    cuts = [t, X - t]; drape(b, fil, *cuts, .11, .29, .006, LEAD, key_seed(seed, "upf"), nu=25, nv=3, amp=.004)
    parts = deck_tiles(b, t - .01, X - t + .01, t - .01, Y - t + .01, 11, 13, zf, key_seed(seed, "dk"), LIME, hole, .034, .014, .10, .25); [ctx.hbox(*q, .0, float(zf((q[2] + q[3]) / 2)) + .004) for q in parts]
    for x in (1.60, 5.40): x = X - x; tb(b, FL, x - .19, x + .19, Y - .33, Y + .26, .075, .110, LIME, key_seed(seed, "ch", x), "v", checks=0, r=.010, wear=.006, step=.2, moss=.5, wet=.4); [tb(b, FL, a, a + .035, Y, Y + .26, .107, .19, LIME, key_seed(seed, "cl", a), "v", checks=0, r=.010, wear=.006, step=.15, moss=.35) for a in (x - .19, x + .155)]
    kx0, ky0, ky1 = hole[0], hole[2], hole[3]              # low stone kerb round the stair, open at the head of the stair
    for k, (x0, x1, y0, y1) in enumerate(((kx0 - .14, kx0, ky0 - .14, ky1 - 1.02), (kx0, X - t, ky0 - .14, ky0))):
        L_ = max(x1 - x0, y1 - y0); m = int(round(L_ / .75)); [hew(b, ((x1 - x0) if k == 0 else L_ / m - .006, L_ / m - .006 if k == 0 else (y1 - y0), .30), ((x0 + x1) / 2 if k == 0 else x0 + L_ * (i + .5) / m, y0 + L_ * (i + .5) / m if k == 0 else (y0 + y1) / 2, .19), I3, LIME, key_seed(seed, "kb", k, i), r=.016, amp=.003, chips=.012, grime=.5, moss=.15) for i in range(m)]; ctx.hbox(x0, x1, y0, y1, 0, .34)
    P = [(1.0, 1.5), (4.45, 1.5), (1.0, 6.1), (4.45, 6.1)]; zt = 2.52                                      # pergola: four posts 3.45 x 4.6 m apart
    for k, (x, y) in enumerate(P):
        z = float(zf(y)); hew(b, (.34, .34, .22), (x, y, z + .10), I3, LIME, key_seed(seed, "pb", k), r=.022, amp=.004, chips=.014, grime=.55, moss=.2); tb(b, FL, x - .075, x + .075, y - .075, y + .075, z + .20, zt, TIMBER, key_seed(seed, "pp", k), "w", checks=2, step=.3, r=.018, fix=(.45,)); ctx.hbox(x - .17, x + .17, y - .17, y + .17, 0, z + .21); ctx.hbox(x - .08, x + .08, y - .08, y + .08, z + .2, zt)
        s = 1 if y < 3 else -1; sx = 1 if x < 3 else -1; sweep(b, curve((x, y + s * .07, zt - .62), (x, y + s * .16, zt - .18), (x, y + s * .68, zt + .01), 9), .085, .09, (1, 0, 0), TIMBER, key_seed(seed, "pk", k), .5, bevel=.14)
    for k, x in enumerate((1.0, 4.45)):
        g = (np.array([x + .07, 0, 0]), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)); y0, y1 = .78, 6.82; pr = [(y0 + .30, zt), (y1 - .30, zt), (y1 - .12, zt + .045), (y1 - .05, zt + .11), (y1, zt + .125), (y1, zt + .20), (y0, zt + .20), (y0, zt + .125), (y0 + .05, zt + .11), (y0 + .12, zt + .045)]; bracket_(b, g, pr, .14, key_seed(seed, "bm", k))
    for k in range(12): y = 1.0 + 5.6 * k / 11; g = (np.array([0, y - .032, 0]), np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1)); x0, x1 = .38, 5.07; z = zt + .165; pr = [(x0 + .24, z), (x1 - .24, z), (x1 - .08, z + .04), (x1, z + .095), (x1, z + .15), (x0, z + .15), (x0, z + .095), (x0 + .08, z + .04)]; bracket_(b, g, pr, .064, key_seed(seed, "rf", k))
    for k in range(9): x = .55 + 4.35 * k / 8; tb(b, FL, x - .022, x + .022, .85, 6.75, zt + .316, zt + .350, TIMBER, key_seed(seed, "la", k), "v", checks=0, step=1.2, fix=(1., 3., 5., 6.6))
    ctx.hbox(.9, 1.1, .78, 6.82, zt, zt + .2); ctx.hbox(4.35, 4.55, .78, 6.82, zt, zt + .2)
    bx(b, FL, .32, 1.95, Y - t - .50, Y - t - .01, .03, .50, PLASTER, key_seed(seed, "be"), r=.02, grime=.5); [tb(b, FL, .30, 1.97, Y - t - .52 + .125 * k, Y - t - .52 + .125 * k + .112, .505, .540, TIMBER, key_seed(seed, "bs", k), checks=1, step=.5, r=.010) for k in range(4)]; ctx.hbox(.3, 1.97, Y - t - .52, Y - t, 0, .54)
    return done(ctx, module=None, pivot="front left corner of the house: x = 0, y = 0 on the wall faces, z = 0 on the wall head (3.0 m above the floor of ORRA-1007)", connections=[("house", (0, 0, 0), (0, 0, -1)), ("scupper_1", (1.6, Y + .26, .11), (0, 1, 0)), ("scupper_2", (5.4, Y + .26, .11), (0, 1, 0)), ("walk_height", (2., 4., float(zf(4.))), (0, 0, 1))], view=dict(az=-58, eye=6.2, ground_z=-1.0), close=dict(at=(1.1, 1.3, 1.9), az=-60, pitch=8, dist=3.2),
        notes="Roof terrace for the row house ORRA-1007 (7 x 8 m), an alternative to its gable roof. Four posts 3.45 x 4.6 m apart carry a pergola; front with four piers and iron rails, solid parapets on the other sides, stone flags falling to two scuppers at the back, masonry bench. The stair opening has a low stone kerb; the guard rail of the house stands inside it. Lies on the board floor of the house: no ceiling of its own.")
def bracket_(b, g, pr, t, seed):
    """Beam with shaped ends: as one board, faces cut into strips so that the shading stays even."""
    from nw_roofs import bracket
    bracket(b, (g[0], g[1]), pr, t, seed, ang=0.)

# ---------------------------------------------------------------- 0526 / 1026 curved slate roofs
class Bow:
    """Arc from the wall face to the ridge: slope a0 at the wall and a1 at the ridge, kick = flared eave."""
    def __init__(s, D_, a0, a1, kick, ka): s.D, s.H, s.a0, s.a1, s.kick, s.ka = D_, D_ / 2, math.radians(a0), math.radians(a1), kick, math.radians(ka); s.R = s.H / (math.sin(s.a0) - math.sin(s.a1)); s.top = s.R * (math.cos(s.a1) - math.cos(s.a0)); s.ln = s.R * (s.a0 - s.a1)
    def pt(s, q, off=0.):
        if q < 0: c = (s.a0 - s.ka) / s.kick; a = s.a0 + c * q; y, z = -(math.sin(s.a0) - math.sin(a)) / c, -(math.cos(a) - math.cos(s.a0)) / c      # the flare is an arc too, so no slate has to bridge a corner
        else: a = s.a0 - q / s.R; y, z = s.R * (math.sin(s.a0) - math.sin(a)), s.R * (math.cos(a) - math.cos(s.a0))
        return y - off * math.sin(a), z + off * math.cos(a), a
    def fr(s, q, off, x0=0.): y, z, a = s.pt(q, off); return np.array([x0, y, z]), np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    def at_height(s, z, off=0.): q = np.linspace(0, s.ln, 200); y = np.array([s.pt(k, off)[:2] for k in q]); return float(np.interp(z, y[:, 1], y[:, 0]))
BN, BW = Bow(4., 80, 34, .36, 20), Bow(10., 44, 5, .45, 18)
def bow_cover(b, B_, x0, x1, seed, moss, s1, ex=.20, wid=(.17, .27), nb=24):
    """Bent boarding and slates from the eave up to arc length s1."""
    W = x1 - x0; r = np.random.default_rng(seed); ss = np.linspace(-B_.kick, B_.ln, nb + 1)
    for k in range(nb): O, R = B_.fr((ss[k] + ss[k + 1]) / 2, .012 + .0008 * (k % 2), x0); h = (ss[k + 1] - ss[k]) / 2; box(b, (W, 2 * h + .004, .024), O + np.array([W / 2, 0, 0]), R, TIMBER, key_seed(seed, "bd", k), r=0, grime=.5)
    m = int(round((s1 + B_.kick) / ex)); ex = (s1 + B_.kick) / m
    for j in range(m):
        s = -B_.kick - .03 + j * ex; O, R = B_.fr(max(s, -B_.kick) + .5 * ex, .030, x0); fr = (O - R[:, 1] * (.5 * ex + (.03 if j == 0 else 0)), R); w = split_len(W, *wid, r); A = np.cumsum(w) - w / 2; N = len(A); bad = (r.random(N) < .04) & (j > 0); ang = r.normal(0, .010, N) + bad * r.normal(0, .05, N); C = r.normal(0, .004, N) - bad * r.uniform(.008, .035, N); kk = r.choice(4, N, p=(.79, .07, .07, .07)); mo = np.clip(moss * (.35 + 1.3 * fbm3(np.c_[A * .8, 0 * A + s * .8, 0 * A + seed % 97], 5, 3) + .6 * (r.random(N) < .12)), 0, 1)
        for v in range(4): q = kk == v; [stamp2(b, g(slate_tpl(v, 1., ex * 1.75, .010, .016)), fr, A[q], C[q], SLATE, key_seed(seed, j, v), (w * .985)[q], None, ang[q], 0 * A[q] + .002, moss=mo[q], spread=.20) for g in (lambda x: x, under)]
def bow_eave(b, B_, x0, x1, seed): y, z, _ = B_.pt(-B_.kick); [fascia(b, x0, x1, q, z - .09, z + .035, key_seed(seed, "fa", q)) for q in (y + .008, B_.D - y - .008)]
def bow_hulls(ctx, B_, x0, x1, n):
    ss = np.r_[-B_.kick, -B_.kick / 2, np.linspace(0, B_.ln, n)]
    for g in (0, 1):
        for s0, s1 in zip(ss[:-1], ss[1:]): ctx.hulls.append([(x, q if g == 0 else B_.D - q, z) for x in (x0, x1) for s, off in ((s0, -.02), (s0, .05), (s1, -.02), (s1, .05)) for q, z, _ in (B_.pt(s, off),)])
def curved_narrow(seed):
    ctx = Ctx(seed); b = ctx.b; B_ = BN; L_, D_ = 2., B_.D; ribs = [.2 + .4 * k for k in range(5)]
    for g in (0, 1):
        h = Buf(); s = key_seed(seed, g); bow_cover(h, B_, 0, L_, s, (.20, .50)[g], B_.ln)
        for k, x in enumerate(ribs): P = np.array([(x, *B_.pt(q, -.085)[:2]) for q in np.linspace(.0, B_.ln - .05, 13)]); sweep(h, P, .060, .15, (1, 0, 0), TIMBER, key_seed(s, "rib", k), .5); P = np.array([(x, *B_.pt(q, -.060)[:2]) for q in (*np.linspace(-B_.kick + .03, 0, 5), .22)]); sweep(h, P, .055, np.array([.07, .085, .10, .10, .10, .10]), (1, 0, 0), TIMBER, key_seed(s, "kick", k), .5)
        tb(h, FL, 0, L_, .09, .25, 0, .09, TIMBER, key_seed(s, "pl"), checks=1, step=1.); b.merge(h if g == 0 else turned(h, L_, D_))
    for k, x in enumerate(ribs): z = 2.28; y = B_.at_height(z, -.16) - .02; tb(b, FL, x + .031, x + .070, y - .02, D_ - y + .02, z - .055, z + .055, TIMBER, key_seed(seed, "col", k), "v", checks=0, step=.5); [bolt(b, (x + .070, q, z), (1, 0, 0), .010, k) for q in (y + .07, D_ - y - .07)]
    zt = B_.top + .03 / math.cos(B_.a1) + .035; roll_cap(b, (0, B_.H, zt), (L_, B_.H, zt), math.tan(B_.a1), LEAD, key_seed(seed, "rc"), rad=.036, wing=.14); tb(b, FL, 0, L_, B_.H - .022, B_.H + .022, B_.top - .24, B_.top, TIMBER, key_seed(seed, "rb"), step=1.); bow_eave(b, B_, 0, L_, seed); bow_hulls(ctx, B_, 0, L_, 5)
    return done(ctx, module=(L_, 0, 0), tiles=("x",), pivot="front left corner of the bay: y = 0 front wall face, z = 0 wall head", connections=bay_points(L_) + [("ridge", (0, B_.H, zt), (-1, 0, 0))], view=dict(az=-46, eye=3.6, ground_z=-1.4), close=dict(at=(1., .3, 1.0), az=-72, pitch=16, dist=2.2),
        notes="Tall pointed bow roof for a building 4 m deep, 3.1 m high, bent ribs every 0.40 m with a collar at 2.28 m: a full attic storey under a narrow roof. The slope runs from 80 degrees at the wall to 34 at the ridge. Repeats every 2 m along +X; ORRA-0526 GableEnd closes it. Underside open and modelled.")
def crown(b, P, x0, x1, mat, seed):
    """Closes the top of a gable wall between its two faces x0 and x1 along the points P = (y, z), y rising."""
    P = np.asarray(P, float); n = len(P); V = np.concatenate([np.c_[np.full(n, x0), P], np.c_[np.full(n, x1), P]]); i = np.arange(n - 1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))] / TILE_M[mat]; w = (x1 - x0) / TILE_M[mat]
    U = np.stack([np.c_[s[:-1], 0 * i], np.c_[s[:-1], 0 * i + w], np.c_[s[1:], 0 * i + w], np.c_[s[1:], 0 * i]], 1); C = np.zeros((2 * n, 4)); C[:, 2] = .5; C[:, 3] = (seed % 97) / 97; b.add(V, np.stack([i, i + n, i + n + 1, i + 1], 1), U, C, mat)
def curved_narrow_end(seed):
    ctx = Ctx(seed); b = ctx.b; B_ = BN; D_, H = B_.D, B_.H; vg = .15
    for g in (0, 1): h = Buf(); bow_cover(h, B_, -vg if g == 0 else 0, 0 if g == 0 else vg, key_seed(seed, g), (.2, .5)[g], B_.ln); b.merge(h if g == 0 else h.xform(rot("z", math.pi), (0, D_, 0)))
    zt = B_.top + .03 / math.cos(B_.a1) + .035; roll_cap(b, (-vg - .02, H, zt), (0, H, zt), math.tan(B_.a1), LEAD, 3, rad=.036, wing=.14); pts = [B_.pt(s, .010)[:2] for s in np.linspace(0, B_.ln, 13)]; out = [(-y, z) for y, z in pts] + [(-(D_ - y), z) for y, z in pts[::-1][1:]]; g = frame((0, 0, 0), (-1, 0, 0)); c = (-H, 1.30); cf = gable_colour(seed)
    a_, h_, w_ = .42, .55, .34                              # tall window with a round head: half circle on a rectangle
    def rad(an): cs, sn = np.cos(an), np.sin(an); k = np.where(np.abs(cs) > 1e-9, w_ / np.maximum(np.abs(cs), 1e-9), 9e9); y = k * sn; circ_ = (a_ * sn + np.sqrt(np.maximum(w_ ** 2 - (a_ * cs) ** 2, 0))); q = np.where((sn > 0) & (y > a_), circ_, k); return np.where(sn < 0, np.minimum(q, h_ / np.maximum(-sn, 1e-9)), q)
    ex = [math.atan2(-h_, w_), math.atan2(-h_, -w_), math.atan2(a_, w_), math.atan2(a_, -w_)]; lp = star_wall2(b, g, out, c, rad, .008, BRICK, cf, .004, 6, seed, 64, ex); star_wall2(b, frame((.30, 0, 0), (1, 0, 0)), [(-u, v) for u, v in out], (H, c[1]), rad, .0, PLASTER, cf, .003, 4, seed, 64, ex); tunnel(b, g, lp, .008, -.30, BRICK); crown(b, [(-u, v) for u, v in out], -.006, .30, PLASTER, seed)
    n = 15
    for k in range(n): t0, t1 = math.pi * k / n + .012, math.pi * (k + 1) / n - .012; prism(b, [(c[0] + q * math.cos(t), c[1] + a_ + q * math.sin(t)) for q, t in ((w_ - .008, t0), (w_ + .13, t0), (w_ + .13, t1), (w_ - .008, t1))], (g[0] + g[1][:, 2] * (.022 + .003 * (k % 3)), g[1]), .10, BRICKFACE, key_seed(seed, "ar", k), back=False)
    hew(b, (.16, 2 * w_ + .26, .09), (-.0, H, c[1] - h_ - .040), I3, LIME, key_seed(seed, "sill"), r=.014, amp=.003, chips=.012, grime=.5, moss=.2)
    x = -.13; fw = (g[0] + g[1][:, 2] * x, g[1]); th = np.linspace(0, math.pi, 13); P = lambda q: [g[0] + g[1] @ np.array([c[0] + q * math.cos(t), c[1] + a_ + q * math.sin(t), x - .025]) for t in th]; sweep(b, [g[0] + g[1] @ np.array([c[0] + w_ - .03, c[1] - h_ + .01, x - .025])] + P(w_ - .03) + [g[0] + g[1] @ np.array([c[0] - w_ + .03, c[1] - h_ + .01, x - .025])], .05, .06, g[1][:, 2], P_RED, 5, .5, bevel=.12)
    tb(b, fw, c[0] - w_ + .06, c[0] + w_ - .06, c[1] - h_, c[1] - h_ + .065, -.05, .0, P_RED, 6, checks=0); tb(b, fw, c[0] - .022, c[0] + .022, c[1] - h_ + .06, c[1] + a_ + w_ - .06, -.045, -.004, P_RED, 7, "v", checks=0, step=.5); [tb(b, fw, c[0] - w_ + .06, c[0] + w_ - .06, z - .014, z + .014, -.040, -.010, P_RED, 8, checks=0, step=.4) for z in (c[1] - .16, c[1] + .15, c[1] + a_ + .02)]
    gl(b, fw, [(c[0] - w_ + .02, c[1] - h_ + .02), (c[0] + w_ - .02, c[1] - h_ + .02)] + [(c[0] + (w_ - .02) * math.cos(t), c[1] + a_ + (w_ - .02) * math.sin(t)) for t in th], -.024, 9)
    for s in (0, 1): P = np.array([(-vg - .014 + .0025 * s, y if s == 0 else D_ - y, z) for y, z, _ in (B_.pt(q, -.050) for q in np.r_[-B_.kick - .02, np.linspace(-.27, 0, 4), np.linspace(.12, B_.ln, 16)])]); sweep(b, P, .026, np.r_[.11, .13, .15, .16, .17, np.full(16, .18)], (1, 0, 0), TIMBER, key_seed(seed, "bg", s), .5, bevel=.15)
    bow_eave(b, B_, -vg, 0, seed); f = frame((-vg - .02, H, 0), (-1, 0, 0)); tb(b, f, -.05, .05, B_.top - .42, B_.top + .12, -.02, .020, TIMBER, key_seed(seed, "key"), "v", checks=0)
    for g_ in (0, 1): ctx.hulls.append([(x, q if g_ == 0 else D_ - q, z) for x in (0, .30) for q, z in [B_.pt(s)[:2] for s in np.linspace(0, B_.ln, 6)] + [(H, 0)]])
    return done(ctx, module=None, pivot="same corner as the bay it closes", connections=[("bay", (0, 0, 0), (1, 0, 0))], view=dict(az=-142, eye=2.8, ground_z=-1.4), close=dict(at=(-.05, 2., 1.5), az=-162, pitch=4, dist=2.4), notes="Pointed brick gable 0.30 m thick with a round-headed window (fixed) and bent verge boards. For the other end turn it by 180 degrees and put it at (2 n, 4, 0).")
SLT = 3.35                                                 # arc length up to which the wide bow carries slates; above it lies lead
def curved_wide(seed):
    ctx = Ctx(seed); b = ctx.b; B_ = BW; L_, D_ = 5., B_.D; arches = (1.25, 3.75)
    for g in (0, 1):
        h = Buf(); s = key_seed(seed, g); bow_cover(h, B_, 0, L_, s, (.22, .5)[g], SLT, .24, (.24, .38), 26); bow_lead(h, B_, 0, L_, s, 5)
        for k, q in enumerate((.10, 1.25, 2.45, 3.65, 4.85)): O, R = B_.fr(q, -.075); tb(h, (O, R), 0, L_, -.06, .06, -.075, .075, TIMBER, key_seed(s, "pu", k), step=1.2, checks=2)
        tb(h, FL, 0, L_, .07, .27, 0, .10, TIMBER, key_seed(s, "pl"), checks=1, step=1.2)
        for k, x in enumerate(arches if g == 0 else [L_ - a for a in arches]):       # laminated arch: four bent layers, bolted
            for j in range(4): P = np.array([(x, *B_.pt(q, -.150 - .045 - .090 * j)[:2]) for q in np.linspace(.02 + .10 * j, B_.ln + .01, 17)]); sweep(h, P, .16 - .004 * (j % 2), .088, (1, 0, 0), TIMBER, key_seed(s, "ar", k, j), .5)
            for q in np.linspace(.6, B_.ln - .45, 6): O, R = B_.fr(q, -.33); [bx(h, (O + np.array([x, 0, 0]), R), -.086, .086, -.03, .03, w_ - .004, w_ + .004, IRON, 5, r=.002, grime=.8) for w_ in (.186, -.186)]; [bx(h, (O + np.array([x + e * .084, 0, 0]), R), -.004, .004, -.03, .03, -.186, .186, IRON, 6, r=.002, grime=.8) for e in (-1, 1)]
            hew(h, (.40, .34, .16), (x, .22, -.082), I3, LIME, key_seed(s, "pad", k), r=.02, amp=.004, chips=.014)
            flat(h, frame((x, .25, .13), (0, -1, 0)), rect(-.10, .10, -.09, .09), .19, .012, IRON, 7)
        b.merge(h if g == 0 else turned(h, L_, D_))
    for x in arches:                                       # iron tie with three hangers
        for e in (-1, 1): rod(b, (x + e * .055, .07, .13), (x + e * .055, D_ - .07, .13), .013, IRON, 5, 8)
        for y in (2.5, 5., 7.5): zt_ = float(np.interp(min(y, D_ - y), *zip(*[B_.pt(q, -.50)[:2] for q in np.linspace(.3, B_.ln, 40)]))); rod(b, (x, y, .14), (x, y, zt_), .011, IRON, 6, 7); bx(b, FL, x - .08, x + .08, y - .035, y + .035, .112, .148, IRON, 7, r=.004, grime=.8)
    tb(b, FL, 0, L_, B_.H - .05, B_.H + .05, B_.top - .15, B_.top - .006, TIMBER, key_seed(seed, "rb"), step=1.2); bow_eave(b, B_, 0, L_, seed); bow_hulls(ctx, B_, 0, L_, 5); [ctx.hulls.append([(x + e * .1, y, z) for e in (-1, 1) for y, z in ((.1, .1), (D_ - .1, .1), (.1, .17), (D_ - .1, .17))]) for x in arches]
    return done(ctx, module=(L_, 0, 0), tiles=("x",), pivot="front left corner of the bay: y = 0 front wall face, z = 0 wall head", connections=bay_points(L_) + [("ridge", (0, B_.H, B_.top + .07), (-1, 0, 0))], view=dict(az=-52, eye=4.6, ground_z=-1.4), close=dict(at=(2.2, .9, 1.0), az=-72, pitch=24, dist=3.2),
        notes="Low segmental roof for halls and boat sheds 10 m deep, 2.2 m high: laminated timber arches 2.5 m apart with iron ties, slates on the steeper part and lead sheet with rolls over the flat crown. The iron ties hang 0.13 m above the wall head. Repeats every 5 m along +X; ORRA-1026 GableEnd closes it. Underside open and modelled.")
def bow_lead(b, B_, x0, x1, seed, n):
    """Lead sheets with rolls over the flat crown."""
    ss = np.linspace(SLT - .10, B_.ln + .02, 6); p = (x1 - x0) / n; e = np.r_[x0, x0 + p / 2 + p * np.arange(n), x1] if n > 1 else np.array([x0, x1])
    for k, (s0, s1) in enumerate(zip(ss[:-1], ss[1:])):
        O, R = B_.fr((s0 + s1) / 2, .030)
        for i, (a, c) in enumerate(zip(e[:-1], e[1:])): h = (s1 - s0) / 2; drape(b, (O, R), a, c, -h - .004, h + .004, .034, LEAD, key_seed(seed, "ld", k, i), nu=4, nv=4, amp=.004, grime=.35)
    if n > 1:
        for i in range(n): x = x0 + p / 2 + p * i; P = np.array([(x, *B_.pt(q, .078)[:2]) for q in np.linspace(SLT - .10, B_.ln, 9)]); sweep(b, P, .058, .052, (1, 0, 0), LEAD, key_seed(seed, "lr", i), .5, bevel=.28)
def curved_wide_end(seed):
    ctx = Ctx(seed); b = ctx.b; B_ = BW; D_, H = B_.D, B_.H; vg = .20
    for g in (0, 1): h = Buf(); x0, x1 = (-vg, 0) if g == 0 else (0, vg); bow_cover(h, B_, x0, x1, key_seed(seed, g), (.2, .5)[g], SLT, .24, (.18, .22), 26); bow_lead(h, B_, x0, x1, key_seed(seed, g), 1); b.merge(h if g == 0 else h.xform(rot("z", math.pi), (0, D_, 0)))
    pts = [B_.pt(s, .010)[:2] for s in np.linspace(0, B_.ln, 13)]; out = [(-y, z) for y, z in pts] + [(-(D_ - y), z) for y, z in pts[::-1][1:]]; g = frame((0, 0, 0), (-1, 0, 0)); c = (-H, .62); cf = gable_colour(seed); rw, bs = 1.22, .34      # fan window: half circle on a low base
    def rad(an): sn = np.sin(an); return np.where(sn < 0, np.minimum(bs / np.maximum(-sn, 1e-9), rw / np.maximum(np.abs(np.cos(an)), 1e-9)), rw)
    ex = [math.atan2(-bs, rw), math.atan2(-bs, -rw), 0, math.pi]; lp = star_wall2(b, g, out, c, rad, .008, PLASTER, cf, .006, 7, seed, 72, ex); star_wall2(b, frame((.30, 0, 0), (1, 0, 0)), [(-u, v) for u, v in out], (H, c[1]), rad, .0, PLASTER, cf, .003, 4, seed, 72, ex); tunnel(b, g, lp, .008, -.30, LIME); crown(b, [(-u, v) for u, v in out], -.006, .30, PLASTER, seed); n = 17
    for k in range(n): t0, t1 = math.pi * k / n + .006, math.pi * (k + 1) / n - .006; ro = rw + (.30 if k == n // 2 else .23 if k % 2 else .20); wedge(b, [(c[0] + q * math.cos(t), c[1] + q * math.sin(t)) for q, t in ((rw - .012, t0), (ro, t0), (ro, t1), (rw - .012, t1))], g, .024, .14, LIME, key_seed(seed, "vo", k), r=.010, amp=.003, chips=.010, grime=.45)
    for s in (-1, 1): hew(b, (.16, .20, bs - .01), (.055, H + s * (rw + .088), c[1] - bs / 2), I3, LIME, key_seed(seed, "jb", s), r=.012, amp=.003, chips=.010)
    for k in range(4): w = (2 * rw + .5) / 4; hew(b, (.18, w - .005, .10), (.0, H - rw - .25 + w * (k + .5), c[1] - bs - .045), I3, LIME, key_seed(seed, "si", k), r=.014, amp=.003, chips=.012, moss=.2)
    x = -.12; fw = (g[0] + g[1][:, 2] * x, g[1]); th = np.linspace(0, math.pi, 21); Q = lambda q, t, w=-.03: g[0] + g[1] @ np.array([c[0] + q * math.cos(t), c[1] + q * math.sin(t), x + w])
    sweep(b, [g[0] + g[1] @ np.array([c[0] + rw - .035, c[1] - bs, x - .03])] + [Q(rw - .035, t) for t in th] + [g[0] + g[1] @ np.array([c[0] - rw + .035, c[1] - bs, x - .03])], .06, .07, g[1][:, 2], P_BLUE, 5, .5, bevel=.12); tb(b, fw, c[0] - rw + .07, c[0] + rw - .07, c[1] - bs, c[1] - bs + .07, -.06, .0, P_BLUE, 6, checks=0); tb(b, fw, c[0] - rw + .07, c[0] + rw - .07, c[1] - .035, c[1] + .035, -.055, -.004, P_BLUE, 7, checks=0)
    sweep(b, [Q(.36, t) for t in th], .045, .045, g[1][:, 2], P_BLUE, 8, .5); [ts(b, Q(.38, t), Q(rw - .07, t), .036, .040, P_BLUE, key_seed(seed, "ra", k), up=g[1][:, 2], checks=0, step=.5) for k, t in enumerate(np.linspace(0, math.pi, 8)[1:-1])]; [tb(b, fw, u - .018, u + .018, c[1] - bs + .07, c[1] - .035, -.050, -.010, P_BLUE, 9, "v", checks=0) for u in (c[0] - .72, c[0] - .24, c[0] + .24, c[0] + .72)]
    gl(b, fw, [(c[0] - rw + .02, c[1] - bs + .02), (c[0] + rw - .02, c[1] - bs + .02)] + [(c[0] + (rw - .02) * math.cos(t), c[1] + (rw - .02) * math.sin(t)) for t in th], -.028, 9)
    for s in (0, 1): P = np.array([(-vg - .016 + .0025 * s, y if s == 0 else D_ - y, z) for y, z, _ in (B_.pt(q, -.070) for q in np.r_[-B_.kick - .02, np.linspace(-.34, 0, 4), np.linspace(.15, B_.ln, 18)])]); sweep(b, P, .030, np.r_[.14, .165, .19, .21, .22, np.full(18, .24)], (1, 0, 0), TIMBER, key_seed(seed, "bg", s), .5, bevel=.15)
    bow_eave(b, B_, -vg, 0, seed)
    for g_ in (0, 1): ctx.hulls.append([(x, q if g_ == 0 else D_ - q, z) for x in (0, .30) for q, z in [B_.pt(s)[:2] for s in np.linspace(0, B_.ln, 6)] + [(H, 0)]])
    return done(ctx, module=None, pivot="same corner as the bay it closes", connections=[("bay", (0, 0, 0), (1, 0, 0))], view=dict(az=-142, eye=3.2, ground_z=-1.4), close=dict(at=(-.05, 5., 1.0), az=-162, pitch=6, dist=3.6), notes="Plastered gable 0.30 m thick with a fan window 2.4 m wide (fixed) and bent verge boards. For the other end turn it by 180 degrees and put it at (5 n, 10, 0).")
