"""Shared parts of the landmark set (Batch_070): walls with arched and round openings, copper skins, big iron arches."""
from uc_base import *
import orra_core as core

def fr_side(k, d):
    """Frame of one side of a square body with half width d; k = 0 front (-Y), 1 right (+X), 2 back (+Y), 3 left (-X). Origin on the centre line of the face, z = 0."""
    a = k * math.pi / 2; n = V(math.sin(a), -math.cos(a), 0); return frame(tuple(n * d), tuple(n))
def at(fr, u, v, w=0.): return fr[0] + fr[1] @ V(u, v, w)
def arch_holes(uc, zc, rm, zs, z0=None, full=False):
    """Rectangles, one per course, that leave room for an arch ring (or a full round) whose middle line has the radius rm. z0 = floor of an opening with upright sides."""
    H = []
    for a, c in zip(zs[:-1], zs[1:]):
        lo, hi = a - zc, c - zc
        if hi <= 0: h = rm if not full else math.sqrt(max(rm ** 2 - min(abs(hi), rm) ** 2, 0))
        elif lo >= 0: h = math.sqrt(max(rm ** 2 - min(lo, rm) ** 2, 0))
        else: h = rm
        if h > .06 and c > (z0 if z0 is not None else -99): H.append((uc - h, uc + h, max(a, z0) if z0 is not None else a, c))
    return H
def arc_clip(uc, zc, r, hw=None, zs=None, z0=None, least=.012):
    """Cuts wall stones along a round opening with the centre (uc, zc) and radius r; below zs the opening has upright sides at uc -+ hw, below z0 it is closed."""
    def fn(p):
        p = np.asarray(p, float); c = p.mean(0)
        if z0 is not None and c[1] < z0: return p
        if zs is not None and c[1] < zs: n = np.array([1. if c[0] > uc else -1., 0.]); d = hw + n[0] * uc
        else: q = c - (uc, zc); n = q / max(np.linalg.norm(q), 1e-9); d = r + n @ (uc, zc)
        s = p @ n - d
        if (s >= 0).all(): return p
        if (s <= 1e-6).all(): return None
        out = []
        for i in range(len(p)):
            j = (i + 1) % len(p)
            if s[i] >= 0: out.append(p[i])
            if (s[i] >= 0) != (s[j] >= 0): out.append(p[i] + (p[j] - p[i]) * s[i] / (s[i] - s[j]))
        out = np.array(out); return out if len(out) > 2 and abs(poly_area(out)) > least and np.ptp(out[:, 0]) > .05 and np.ptp(out[:, 1]) > .05 else None
    return fn
def tide_growth(b, fr, u0, u1, zq, seed, joints, w=.014, nw=4, nb=2):
    """Weed hanging from the bed joints and barnacles between the tides. zq = height of the quay in this piece, joints = heights of the bed joints."""
    L_ = u1 - u0; J = [z for z in joints if LOW - .5 < z - zq < HIGH - .1]
    if not J: return
    q = clusters(int(nw * L_), 9, (.11, .015), (u0, zq + LOW - .5), (u1, zq + HIGH - .08), seed, J); P = q[:, :1] * fr[1][:, 0] + q[:, 1:] * fr[1][:, 1] + fr[0] + fr[1][:, 2] * (w - .004); fronds(b, P, np.tile(fr[1][:, 2], (len(P), 1)), .27, .028, seed + 2)
    q = clusters(int(nb * L_), 14, (.09, .07), (u0, zq + MEAN - .7), (u1, zq + HIGH + .06), seed + 3); P = q[:, :1] * fr[1][:, 0] + q[:, 1:] * fr[1][:, 1] + fr[0] + fr[1][:, 2] * (w - .004); barnacles(b, P, np.tile(fr[1][:, 2], (len(P), 1)), seed + 4, .012)
def jambs(b, fr, u, w, zs, seed, depth=.55, proud=.03, mat=LIME):
    """Upright door or window stones left and right of an opening, long and short in turn. u = half width of the opening, w = width on the face."""
    for i, (a, c) in enumerate(zip(zs[:-1], zs[1:])):
        for s in (-1, 1): q = w + (.10 if (i + (s > 0)) % 2 else 0.); tb(b, fr, *sorted((s * u, s * (u + q))), a + .003, c - .003, -depth, proud, mat, key_seed(seed, i, s), "u", checks=0, r=.018, wear=.006, step=.3, moss=.1)
def shell(b, C, seed, rad, mat, m=28, t=.012, roll=None, grime=.45, close=True):
    """Closed skin round a centre line C (n points). rad(i, a) -> (across, along Y) offset of the outline in the plane square to the line, a = angle."""
    C = np.asarray(C, float); T_ = np.gradient(C, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; N_ = np.cross(V(0, 1, 0), T_); N_ /= np.linalg.norm(N_, axis=1)[:, None]; a = np.linspace(0, 2 * math.pi, m + 1)
    G = np.array([[C[i] + N_[i] * rad(i, q)[0] + V(0, 1, 0) * rad(i, q)[1] for q in a] for i in range(len(C))]); slab_grid(b, G, t, mat, seed, grime=grime, swap=True); return G
def spline(P, n):
    """Even points on a smooth curve through P."""
    P = np.asarray(P, float); Q = bez(P, 24); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; q = np.linspace(0, s[-1], n); return np.stack([np.interp(q, s, Q[:, k]) for k in range(Q.shape[1])], 1)
def hewf(b, fr, u0, u1, v0, v1, w0, w1, seed, mat=LIME, gap=.006, **k):
    """Dressed stone given by its extents in a frame."""
    return hew(b, (u1 - u0 - gap, v1 - v0 - gap, w1 - w0), at(fr, (u0 + u1) / 2, (v0 + v1) / 2, (w0 + w1) / 2), fr[1], mat, seed, **{**dict(r=.020, amp=.005, chips=.016, moss=.1, grime=.5), **k})
def band_course(b, d, z0, z1, out, seed, lo=.8, hi=1.3, moss=.15, chamfer=0., depth=.30):
    """Projecting course round a square body of half width d; corner stones run through on front and back."""
    for k in range(4):
        fr = fr_side(k, d); e = d + out if k % 2 == 0 else d - depth - .004; x = -e
        for i, l in enumerate(split_len(2 * e, lo, hi, np.random.default_rng(key_seed(seed, k)))): hewf(b, fr, x, x + l, z0, z1, -depth, out, key_seed(seed, k, i), moss=moss, r=.024 + chamfer); x += l
def clock_dial(b, fr, zc, R, seed):
    """Dark enamelled plate with raised brass marks and a brass rim; the hands are separate meshes."""
    c = at(fr, 0, zc, 0); n = fr[1][:, 2]; B = np.stack([fr[1][:, 0], fr[1][:, 1]], 1); p = lambda r, a: B @ np.array([r * math.sin(a), r * math.cos(a)])
    lathe(b, [(0, .020), (R * .62, .020), (R * .62, .012), (R * .985, .012), (R * .985, .0)][::-1], c, n, 72, BLACKP, seed, grime=.35)
    for r0, r1, h in ((R * .97, R * 1.055, .055), (R * .615, R * .635, .026), (R * .925, R * .935, .017)): lathe(b, [(r0, 0), (r1, 0), (r1, h * .8), ((r0 + r1) / 2, h), (r0, h * .8), (r0, 0)], c, n, 72, BRASS, seed + 1)
    P, Rs, S = [], [], []
    for i in range(60):
        a = i * math.pi / 30; big = i % 5 == 0; q = i % 15 == 0; l, w = (R * (.24 if q else .19), R * (.060 if q else .034)) if big else (R * .030, R * .012); rm = R * .905 - l / 2 if big else R * .952
        P.append(c + p(rm, a) + n * (.018 if big else .015)); u = p(1., a); Rs.append(np.stack([u, np.cross(n, u), n], 1)); S.append((l, w, .014 if big else .008))
    lobox(b, S, P, Rs, BRASS, seed + 2, .0004, .35); lathe(b, [(R * .075, .02), (R * .075, .040), (R * .05, .055), (0, .055)], c, n, 28, BRASS, seed + 3)

def low_setts(b, st, seed, joint=.012, depth=.09, r=.022, dome=.010, mat=BASALT, moss=.12, R=I3, O=(0, 0, 0)):
    """Paving setts at 26 triangles each: rounded shoulders, cushion top, small differences in height and slope. st = (x0, x1, y0, y1, id) in the plane of R."""
    rg = np.random.default_rng(seed); T = TILE_M[mat]; q = np.array([(-1, -1), (1, -1), (1, 1), (-1, 1)], float); f = [(8, 9, 12, -1), (9, 10, 12, -1), (10, 11, 12, -1), (11, 8, 12, -1)] + [(4 + i, 4 + (i + 1) % 4, 8 + (i + 1) % 4, 8 + i) for i in range(4)] + [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)]; f = np.array(f); Vs, Fs, Us, Cs = [], [], [], []
    for k, (x0, x1, y0, y1, _) in enumerate(st):
        h = np.array([(x1 - x0) / 2 - joint / 2, (y1 - y0) / 2 - joint / 2]); c = np.array([(x0 + x1) / 2, (y0 + y1) / 2]); sl = rg.normal(0, .012, 2); up = rg.uniform(-.004, .003); j = rg.uniform(-.004, .004, (4, 2)); p = [q * h * [1, 1] + j, q * h + j, q * (h - r * 1.3) + j]; z = [np.full(4, -depth), np.full(4, -r), np.zeros(4)]
        v = np.vstack([np.c_[a, d + (a @ sl if i else 0)] for i, (a, d) in enumerate(zip(p, z))] + [np.array([[0, 0, dome * rg.uniform(.5, 1.2)]])]); v[:, 2] += up; o = rg.random(2) * 3; w = v[:, :2].copy(); w[:4] *= 1.25; Vs.append(v + [*c, 0]); Fs.append(np.where(f < 0, -1, f + 13 * k)); g = np.where(f < 0, f[:, :1], f); Us.append(w[g] / T + o); cc = np.zeros((13, 4)); cc[:, 1] = np.r_[np.full(8, min(1, moss * 3.5)), np.full(5, moss * rg.uniform(0, 1.2))]; cc[:, 2] = np.r_[np.full(8, .8), np.full(5, rg.uniform(.2, .5))]; cc[:, 3] = rg.random(); Cs.append(cc)
    b.add(np.vstack(Vs) @ np.asarray(R, float).T + np.asarray(O, float), np.vstack(Fs), np.vstack(Us), np.vstack(Cs), mat); return b

# ---- extra surfaces of the airfield
def tex_concrete(out, n=1024):
    """Old poured concrete: fine sand, exposed pebbles, water stains and hair cracks."""
    w, lo, mid, fine = canvas(n, 1741); peb = fbm(n, 90, 90, 2, 1742); s = sstep(.26, .42, peb); crack = np.abs(fbm(n, 4, 4, 5, 1743)); cr = sstep(.012, .002, crack) * sstep(-.05, .18, fbm(n, 3, 3, 2, 1744)); st = sstep(.05, .45, fbm(n, 3, 3, 4, 1745))
    t = np.clip(.5 + .22 * lo + .22 * mid + .18 * fine, 0, 1); rgb = ramp(t, [(0, (.150, .140, .125)), (.5, (.250, .235, .210)), (1, (.340, .322, .290))]); rgb = mix(rgb, col(.36, .33, .28), s * .45); rgb = mix(rgb, col(.115, .105, .092), st * .38); rgb = mix(rgb, col(.045, .042, .036), cr * .85)
    finish(out, "RunwayConcrete", 2., rgb, mid * .25 + fine * .35 + s * .35 - cr * 1.2, .88 - .12 * st * .4 + .04 * fine, ao_px=(2, 5))
CONC = register_material("M_BM_RunwayConcrete", 2., tex_concrete)
def tex_lane(out, n=512):
    """Lime paint on concrete, chalky and rubbed."""
    w, lo, mid, fine = canvas(n, 1751); r = sstep(.12, .42, fbm(n, 9, 9, 5, 1752)); t = np.clip(.55 + .3 * lo + .2 * mid, 0, 1); rgb = ramp(t, [(0, (.52, .50, .44)), (1, (.72, .70, .63))]); rgb = mix(rgb, col(.29, .27, .235), r * .55); finish(out, "RunwayPaint", 1., rgb, mid * .3 + fine * .3 - r * .5, .84 + .08 * r, ao_px=(2, 4))
LANE = register_material("M_BM_RunwayPaint", 1., tex_lane)
SOCK = tint_instance(CANVAS, "SignalOrange", (.90, .30, .075), False)

def corrugated(b, fn, x0, x1, s0, s1, seed, pitch=.125, amp=.018, ns=None, mat=GIRON, t=.003, grime=.5, seg=6):
    """Corrugated sheet, waves along x. fn(s) -> (y, z, ny, nz) of the surface line at arc length s. seg = straight pieces per wave."""
    n = int(round((x1 - x0) / pitch * seg)); xs = np.linspace(x0, x1, n + 1); S_ = np.linspace(s0, s1, ns or max(2, int((s1 - s0) / .35) + 2)); lift = np.linspace(.0, .010, len(S_))[::-1]; G = np.zeros((n + 1, len(S_), 3)); w = amp * np.cos(xs / pitch * 2 * math.pi)
    for j, q in enumerate(S_): y, z, ny, nz = fn(q); G[:, j] = np.stack([xs, y + ny * (w + lift[j]), z + nz * (w + lift[j])], 1)
    return slab_grid(b, G, t, mat, seed, grime=grime)

class Vault:
    """Arched hall: straight walls to SPZ, a round arch above. The cross-section lies in the y-z plane, the hall runs along +X."""
    def __init__(s, HY, SPZ, RISE): s.HY, s.SPZ, s.RISE = HY, SPZ, RISE; s.R = (HY ** 2 + RISE ** 2) / (2 * RISE); s.zc = SPZ + RISE - s.R; s.a0 = math.asin(HY / s.R)
    def line(s, z0=0., off=0., n=49, m=8):
        a = np.linspace(-s.a0, s.a0, n); P = np.stack([s.R * np.sin(a), s.zc + s.R * np.cos(a)], 1); N_ = np.stack([np.sin(a), np.cos(a)], 1); zl = np.linspace(z0, s.SPZ, m, endpoint=False); k = math.cos(s.a0) if s.a0 < 1.5 else 1.
        P = np.vstack([np.c_[np.full(m, -s.HY), zl], P, np.c_[np.full(m, s.HY), zl[::-1]]]); N_ = np.vstack([np.tile((-1., 0), (m, 1)), N_, np.tile((1., 0), (m, 1))]); P = P + N_ * off; return P, N_, np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    def on(s, q, z0=0., off=0.): P, N_, L = s.line(z0, off); f = lambda A: np.stack([np.interp(q, L, A[:, k]) for k in (0, 1)], -1); n = f(N_); return f(P), n / np.linalg.norm(n, axis=-1, keepdims=True)
    def top(s, y, off=0.):
        """Height of the arch line above y."""
        return s.zc + np.sqrt(np.maximum((s.R + off) ** 2 - np.asarray(y, float) ** 2, 0))
    def outline(s, off, z0, n=41): P = s.line(z0, off, n)[0]; return P
def turn_front(ctx):
    """The hall is built along +X; turn it so that its front looks towards -Y and the bays run towards +Y."""
    M = np.array([[0, -1., 0], [1., 0, 0], [0, 0, 1.]]); ctx.b.xform(M); ctx.hulls = [[tuple(M @ np.asarray(p, float)) for p in h] for h in ctx.hulls]; return ctx
def pt(p): return tuple(round(float(q), 4) + 0. for q in (-p[1], p[0], p[2]))
