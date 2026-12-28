"""ORRA-0021 to 0034: roof bays, ridge, rainwater goods, truss, lantern, chimney, cowl.
Roof grid: x runs along the eave in 4 m bays, the building is 8 m deep (y = 0 front wall face, y = 8 back wall face), z = 0 is the wall head."""
from orra_fittings import *

L, D, H2 = 4., 8., 4.
PITCH, EAVE = math.radians(38), .38; T38, C38 = math.tan(PITCH), math.cos(PITCH)     # same pitch and overhang as the building generator's default roof
RIDGE38 = H2 * T38 + DECK / C38 + .01                      # height of the ridge line above the wall head
GUT_Y, GUT_Z = EAVE + .068, -EAVE * T38 + .015             # gutter axis: outward from the wall face, height above the wall head

def cov(pl): return pl.O + pl.R[:, 2] * DECK, pl.R         # frame of the covering: w = 0 on top of the deck

def roll_cap(b, p0, p1, fall, mat=LEAD, seed=0, rad=.034, wing=.13, ln=1.1, dh=.0):
    """Lead (or clay) roll over a ridge or hip: round top, dressed wings, lapped joints. fall = slope beside the line."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); Lg = np.linalg.norm(p1 - p0); d = (p1 - p0) / Lg; y = unit(np.cross((0, 0, 1), d)); z = np.cross(d, y); n = max(1, int(round(Lg / ln))); R = np.stack([d, y, z], 1); th = np.linspace(-.35, math.pi + .35, 7); T = TILE_M[mat]
    pr = np.array([(wing, -wing * fall), (rad * 1.5, -rad * 1.5 * fall + .004)] + [(rad * math.cos(t), rad * (.55 + math.sin(t))) for t in th] + [(-rad * 1.5, -rad * 1.5 * fall + .004), (-wing, -wing * fall)]); m = len(pr); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pr, axis=0), axis=1))]
    for k in range(n):
        r = np.random.default_rng(key_seed(seed, k)); a, c = Lg * k / n, Lg * (k + 1) / n + (.05 if k < n - 1 else 0); xs = np.linspace(a, c, 5); lift = np.linspace(.007 if k else 0., 0., 5) + dh; V = np.concatenate([np.c_[np.full(m, x), pr + r.normal(0, .0016, (m, 2)) + (0, q)] for x, q in zip(xs, lift)]); rim = np.c_[np.full(m, a + .003), pr + (0, lift[0] - .006)]; i, j = [q.ravel() for q in np.meshgrid(np.arange(4), np.arange(m - 1), indexing="ij")]
        F = np.stack([i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1], 1); U = np.stack([np.c_[xs[i], s[j]], np.c_[xs[i + 1], s[j]], np.c_[xs[i + 1], s[j + 1]], np.c_[xs[i], s[j + 1]]], 1) / T + r.random(2); col_ = [.05, .05, .4, r.uniform(.35, .65)]; b.add(V @ R.T + p0, F[:, ::-1], U[:, ::-1], col_, mat)
        j = np.arange(m - 1); q = np.vstack([V[:m], rim]); b.add(q @ R.T + p0, np.stack([j + m, j + 1 + m, j + 1, j], 1), np.stack([np.c_[s[j], 0 * j + .006], np.c_[s[j + 1], 0 * j + .006], np.c_[s[j + 1], 0 * j], np.c_[s[j], 0 * j]], 1) / T, col_, mat)
        for e in (0, m - 1):                              # dressed edges
            q = np.vstack([V[e::m], V[e::m] - (0, 0, .006)]); i = np.arange(4); f = np.stack([i, i + 5, i + 6, i + 1], 1); f = f if e else f[:, ::-1]; b.add(q @ R.T + p0, f, (np.c_[q[:, 0], q[:, 2]] / T)[f], col_, mat)

def roll_end(b, p, q, fall, mat=LEAD, rad=.034, wing=.13, drop=.024):
    """Lead dressed down over the open end of a roll_cap at p, from the profile to the slates; q = its other end."""
    p, q = np.asarray(p, float), np.asarray(q, float); d = unit(q - p); y = unit(np.cross((0, 0, 1), d)); z = np.cross(d, y); th = np.linspace(-.35, math.pi + .35, 7)
    top = np.array([(wing, -wing * fall), (rad * 1.5, -rad * 1.5 * fall + .004)] + [(rad * math.cos(t), rad * (.55 + math.sin(t))) for t in th] + [(-rad * 1.5, -rad * 1.5 * fall + .004), (-wing, -wing * fall)]) + (0, .001); u = np.array([wing, rad * 1.5, .9 * rad, .6 * rad, .3 * rad, 0, -.3 * rad, -.6 * rad, -.9 * rad, -rad * 1.5, -wing]); low = np.c_[u, -np.abs(u) * fall - drop]
    m = len(top); V = np.vstack([top, low]); i = np.arange(m - 1); F = np.stack([i, i + 1, i + 1 + m, i + m], 1); W = p + d * .002 + V[:, :1] * y + V[:, 1:] * z; F = F if np.cross(W[1] - W[0], W[m] - W[0]) @ d < 0 else F[:, ::-1]; b.add(W, F, (V / TILE_M[mat])[F], [.05, .05, .5, .5], mat)
def tunnel(b, fr, loop, w0, w1, mat, seed=0, grime=.45):
    """Inner face of an opening between depths w0 (front) and w1 (back)."""
    O, R = fr; P = np.asarray(loop, float); n = len(P); V = np.vstack([np.c_[P, np.full(n, w0)], np.c_[P, np.full(n, w1)]]); i = np.arange(n); j = (i + 1) % n; s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(P, -1, 0) - P, axis=1))]; T = TILE_M[mat]; F = np.stack([i, j, j + n, i + n], 1); U = np.stack([np.c_[s[i], 0 * i], np.c_[s[i + 1], 0 * i], np.c_[s[i + 1], 0 * i + w0 - w1], np.c_[s[i], 0 * i + w0 - w1]], 1) / T; b.add(V @ R.T + O, F, U, [0, 0, grime, .5], mat)
def gable_colour(seed, zt=3.):
    def fn(P): n = fbm3(P * 1.3 + 5.1, seed % 991, 3); s = noise3(P * (4., 4., .4), seed % 97); return np.clip(np.stack([.04 + 0 * n, .10 * (n > .2), .20 + .25 * n + .25 * np.clip(s, 0, 1), 0 * n + .52], 1), 0, 1)
    return fn

def slab_hull(ctx, pl, poly): O, R = cov(pl); ctx.hulls.append([tuple(np.array([a, c, w]) @ R.T + O) for a, c in poly for w in (-DECK, .05)])

# ---------------------------------------------------------------- 0021 clay gable roof
ROOF_PTS = [("bay_start", (0, 0, 0), (-1, 0, 0)), ("bay_end", (L, 0, 0), (1, 0, 0))]

# ---------------------------------------------------------------- 0023 shallow hipped roof with flared eaves
HP1, HP2, HU, HE = math.tan(math.radians(12)), math.tan(math.radians(22)), .7, .50
hipz = lambda u: u * HP1 if u < HU else HU * HP1 + (u - HU) * HP2
def hip_eave(b, p0, p1, seed, ext=(0., 0.), sof=None):
    """Boxed eave: fascia, soffit and small shaped blocks. p0 -> p1 runs along the wall face with the outside on the right; ext = overhang at both ends."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = unit(p1 - p0); f = frame((*p0, 0), (d[1], -d[0], 0)); Lg = np.linalg.norm(p1 - p0); ze = hipz(-HE); a0, a1 = -ext[0], Lg + ext[1]
    tb(b, f, a0, a1, ze - .075, ze + .035, HE - .028, HE - .002, TIMBER, key_seed(seed, "f"), checks=0, step=1.2, r=.005); s0, s1 = sof or (a0 + .02, a1 - .02); boards(b, (f[0], f[1]), s0, s1, ze - .070, ze - .050, -.01, HE - .03, "u", key_seed(seed, "s"), cheap=True, lo=1., hi=2.); n = max(2, int(round(Lg / .5)))
    for k in range(n): x = Lg * (k + .5) / n; tb(b, f, x - .045, x + .045, ze - .17, ze - .068, -.01, HE - .13, TIMBER, key_seed(seed, "m", k), "w", checks=0, r=.010)
    bx(b, f, 0, Lg, ze - .30, ze - .17, -.01, .045, TIMBER, key_seed(seed, "fr"), "u", r=.008, grime=.45)
def hip_ceiling(b, x0, x1, seed): boards(b, FL, x0, x1, .30, D - .30, -.022, 0., "v", seed, .18, .26, cheap=True, grime=.35)
