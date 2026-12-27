"""ORRA-0524 to 0526 and 1024 to 1026: sawtooth, flat and curved roofs, narrow and wide."""
from nw_base import *

# ---------------------------------------------------------------- 0524 / 1024 sawtooth bays
class Saw:
    """Cross-section of one tooth in the x-z plane: g0 foot and g1 head of the glazing, zlo height of the slope at the next valley."""
    def __init__(s, L_, D_, g0, g1, zlo=.05): s.L, s.D, s.g0, s.g1, s.zlo = L_, D_, np.array(g0, float), np.array(g1, float), zlo; s.t = (s.g1[1] + .02 - zlo) / (L_ - s.g1[0]); s.cs = 1 / math.hypot(1, s.t); s.cl = (L_ - s.g1[0] + .10) / s.cs; v = np.array([s.g1[0] - s.g0[0], 0, s.g1[1] - s.g0[1]]); s.ln = np.linalg.norm(v); v = v / s.ln; w = np.array([-v[2], 0, v[0]]); s.G = (np.array([s.g0[0], 0, s.g0[1]]), np.stack([np.cross(v, w), v, w], 1)); s.top = lambda x: zlo + (L_ - x) * s.t
SN, SW = Saw(2.5, 6., (.30, .17), (.52, 1.42)), Saw(6., 12., (.52, .22), (1.35, 2.90))

# ---------------------------------------------------------------- 0525 roof terrace 3 x 9.5 m with stair hood
def para_wall(ctx, o, n, ln, h, t, seed, holes=(), z0=.0, ends=(0., 0.)):
    """Plastered parapet: outer and inner sheet, mortar bed on top; openings are lined."""
    b = ctx.b; f = frame(o, n); cf = gable_colour(seed); surf(ctx, f, 0, ln, 0, h, holes, PLASTER, .006, .24, cf); O, R = f; fi = (O + R @ np.array([ln, 0, -t]), R @ np.diag([-1, 1, -1.])); surf(ctx, fi, ends[1], ln - ends[0], z0, h, [(ln - q[1], ln - q[0], q[2], q[3]) for q in holes], PLASTER, .005, .26, cf)
    for q in holes: tunnel(b, f, rect(*q), 0, -t, PLASTER)
    return f, fi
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

