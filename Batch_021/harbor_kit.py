"""Harbour helpers taken over from ORRA-0081..0100 (Batch_004): tide paint, weed, barnacles, piles, chains, angle iron, block courses, and the harbour materials.

HARBOUR DATUM: z = 0 quay walking surface, high water -0.9, mean water -1.6, low water -2.4, sea bed reference -4.0."""
import orra_core as core
from orra_core import *

_block = core.block

def block(*a, **k):
    """Core block, but edge chips never cut deeper than the rounded edge itself: deeper ones fold thin boards over."""
    k["chips"] = min(k.get("chips", 0.), .75 * k.get("r", .012)); return _block(*a, **k)

core.block = block                                                             # beam() in the core uses it too

HIGH, MEAN, LOW, BED = -.9, -1.6, -2.4, -4.

DEEP = -6.                                                                     # foot of the piles: 6 m below the quay

X3 = np.eye(3); X3.setflags(write=False)                                      # no rotation

def calm(b, k=.5):
    """Halves the brightness spread between single stones (vertex colour A drives the per-piece tint)."""
    if LIME in b.mats:
        n = 0; li = b.mats.index(LIME)
        for V, F, M, C in zip(b.V, b.F, b.M, b.C): q = np.unique(F[M == li]); q = q[q >= 0] - n; C[q, 3] = .5 + (C[q, 3] - .5) * k; n += len(V)
    return b

def lean(detail=1.):
    """Builder wrapper: coarser tessellation and a two-strip instead of a four-strip bevel on every rounded box. Also calms the stone."""
    def deco(fn):
        def build(seed, **k):
            keep = core.DETAIL, core._axis
            def axis2(L, r, step): a = L / 2; r = min(r, a * .49); n = max(1, int(round((L - 2 * r) / (step / core.DETAIL)))); return np.r_[-a, np.linspace(-a + r, a - r, n + 1), a], r
            core.DETAIL = keep[0] * detail; core._axis = axis2 if detail < 1 else keep[1]
            try: d = fn(seed, **k)
            finally: core.DETAIL, core._axis = keep
            calm(d["buf"]); return d
        build.__name__ = fn.__name__; return build
    return deco

def tex_bleached(out, n=2048):
    """Salt-bleached softwood: silver face, raised latewood, dark open checks. Grain along U."""
    dv = (fbm(n, 2, 4, 4, 401) * .014).astype(np.float32); g1, g2 = warp(fbm(n, 2, 110, 4, 402, .6), 0, dv), warp(fbm(n, 4, 460, 2, 403, .6), 0, dv); lo = fbm(n, 3, 9, 5, 404)
    ck = 1 - np.abs(warp(fbm(n, 2, 52, 3, 405, .5), 0, dv)); checks = sstep(.950, .994, ck) * sstep(-.08, .28, warp(fbm(n, 4, 20, 3, 406), 0, dv)); salt = sstep(.05, .55, fbm(n, 6, 16, 5, 407) + .35 * g2)
    H = g1 * 1.5 + g2 * .8 + lo * .5 - checks * 3.4; t = np.clip(.5 + .40 * g1 + .30 * g2 + .25 * lo, 0, 1)
    rgb = ramp(t, [(0, (.36, .335, .30)), (.35, (.51, .485, .445)), (.65, (.635, .61, .57)), (1, (.755, .735, .69))]); rgb = mix(rgb, col(.55, .43, .30), sstep(.05, .6, fbm(n, 3, 12, 4, 408)) * .30); rgb = mix(rgb, col(.80, .79, .755), salt * .30); rgb = mix(rgb, col(.115, .10, .085), checks * .85)
    finish(out, "HarborTimberBleached", 2.0, rgb, H, .86 + .07 * g1 + .06 * checks, ao_px=(2, 6, 14))

def tex_paint(out, n=1024):
    """Iron-oxide red paint, flaked along the grain. Grain along U."""
    dv = (fbm(n, 2, 4, 3, 411) * .02).astype(np.float32); g = warp(fbm(n, 2, 60, 4, 412, .6), 0, dv); f = warp(fbm(n, 3, 220, 2, 413), 0, dv); lo, mid, fine = fbm(n, 3, 5, 5, 414), fbm(n, 10, 34, 5, 415, .6), fbm(n, 150, 150, 2, 416)
    bare = sstep(.10, .20, lo * .55 + mid * .55 + g * .30 + fine * .06); wood = ramp(np.clip(.5 + .4 * g + .35 * f, 0, 1), [(0, (.33, .29, .25)), (.5, (.49, .455, .41)), (1, (.65, .62, .57))])
    red = ramp(np.clip(.5 + .35 * lo + .25 * g + .2 * fine, 0, 1), [(0, (.250, .098, .078)), (.5, (.365, .155, .120)), (1, (.465, .240, .188))]); red = mix(red, col(.555, .385, .325), sstep(.1, .6, fbm(n, 5, 7, 4, 417)) * .30)
    H = g * .8 + f * .4 + (1 - bare) * .55 + fine * .1; finish(out, "HarborPaintRed", 1.0, mix(red, wood, bare), H, .58 + .28 * bare + .08 * mid, ao_px=(2, 5))

def tex_copper(out, n=1024):
    """Sheet copper after decades of salt air: verdigris over brown metal, run-off along V."""
    lo, mid, fine = fbm(n, 4, 3, 5, 421), fbm(n, 18, 12, 5, 422, .6), fbm(n, 140, 140, 2, 423); run = fbm(n, 60, 3, 4, 424); pat = sstep(-.42, .15, lo * .7 + mid * .45 + run * .45)
    brown = ramp(np.clip(.5 + .5 * mid + .3 * fine, 0, 1), [(0, (.19, .125, .085)), (1, (.40, .27, .185))]); green = ramp(np.clip(.5 + .4 * mid + .35 * run + .25 * fine, 0, 1), [(0, (.235, .39, .345)), (.5, (.375, .545, .485)), (1, (.555, .69, .62))])
    finish(out, "HarborCopperPatina", 1.0, mix(brown, green, pat), lo * .8 + mid * .25 + fine * .08 + pat * .10, .42 + .38 * pat + .06 * fine, np.clip(1 - pat * 1.3, 0, 1), ao_px=(2, 6))

def tex_weed(out, n=512):
    """Bladder-weed fronds: ribs along U, olive to brown."""
    a, m, f = fbm(n, 3, 26, 3, 431), fbm(n, 6, 6, 5, 432), fbm(n, 90, 90, 2, 433); F1, _, I = worley(n, 26, 434); bl = sstep(.34, .20, F1) * (I > .6)
    rgb = ramp(np.clip(.45 + .4 * a + .4 * m + .15 * f + .15 * bl, 0, 1), [(0, (.095, .085, .04)), (.5, (.215, .195, .075)), (1, (.40, .365, .15))]); finish(out, "HarborWeed", .5, rgb, a * .6 + m * .5 + bl * 1.4 + f * .1, .38 + .14 * m, ao_px=(2, 6))

BLEACH = register_material("M_BM_HarborTimberBleached", 2., tex_bleached)

PAINT = register_material("M_BM_HarborPaintRed", 1., tex_paint)

COPPER = register_material("M_BM_HarborCopperPatina", 1., tex_copper)

WEED = register_material("M_BM_HarborWeed", .5, tex_weed)

GLASS = register_material("M_BM_HarborGlass", 1., kind="glass", color=(.80, .86, .82))

def unit(v): v = np.asarray(v, float); return v / np.linalg.norm(v)

def basis(axis, ref=(0, 0, 1)):
    """3x3 with columns (a, b, axis), right-handed."""
    w = unit(axis); r = np.asarray(ref, float); r = np.array([1., 0, 0]) if abs(w @ r) > .95 else r; a = unit(np.cross(r, w)); return np.stack([a, np.cross(w, a), w], 1)

def turned_wood(m): return any(w in m for w in ("Timber", "Wood", "Plank", "Pine", "Oak", "Bleach", "Silver")) and "Shingle" not in m

def lathe(b, prof, O=(0, 0, 0), axis=(0, 0, 1), n=24, mat=IRON, seed=0, closed=True, rfn=None, wet=0., moss=0., grime=.5, along=None):
    """Revolve (r, z) points about `axis` through O. List the profile counter-clockwise in the (r, z) plane (outer wall going up).
    rfn(theta, r) -> r lets gear teeth or barrel staves modulate the radius. along=True runs the texture's U along the axis (timber)."""
    if along is None: q_ = np.asarray(prof, float); along = turned_wood(mat) and np.ptp(q_[:, 1]) > 4 * q_[:, 0].max()          # rods, poles and handles: grain runs lengthwise
    P = np.asarray(prof, float); m = len(P); n = max(6, int(round(n * max(DETAIL, .5)))); th = np.arange(n) * 2 * np.pi / n; R = basis(axis); rg = np.random.default_rng(seed); T = TILE_M[mat]
    rr = np.repeat(P[None, :, 0], n, 0); rr = rfn(th[:, None], rr) if rfn is not None else rr; V = np.stack([rr * np.cos(th)[:, None], rr * np.sin(th)[:, None], np.repeat(P[None, :, 1], n, 0)], -1).reshape(-1, 3)
    pole = P[:, 0] < 1e-9; vid = lambda i, j: np.where(pole[j], j, (i % n) * m + j); F, U = [], []; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([P, P[:1]]), axis=0), axis=1))]; rm = max(P[:, 0].mean(), .5 * P[:, 0].max()); o = rg.random(2); i = np.arange(n)
    for j in range(m if closed else m - 1):
        k = (j + 1) % m
        if pole[j] and pole[k]: continue
        q = np.stack([vid(i, np.full(n, j)), vid(i + 1, np.full(n, j)), vid(i + 1, np.full(n, k)), vid(i, np.full(n, k))], 1); fold = lambda a: (1 - np.abs(a / n * 2 - 1)) * np.pi * rm; c0, c1 = fold(i), fold(i + 1); flat = abs(P[k, 1] - P[j, 1]) < .25 * abs(P[k, 0] - P[j, 0])
        if flat: xy = lambda ii, jj: np.stack([P[jj, 0] * np.cos(ii / n * 2 * np.pi), P[jj, 0] * np.sin(ii / n * 2 * np.pi)], 1); u = np.stack([xy(i, j), xy(i + 1, j), xy(i + 1, k), xy(i, k)], 1)
        else: u = np.stack([np.c_[c0, 0 * i + s[j]], np.c_[c1, 0 * i + s[j]], np.c_[c1, 0 * i + s[j + 1]], np.c_[c0, 0 * i + s[j + 1]]], 1)
        if along and not flat: u = u[..., ::-1] * (1, -1)
        if pole[j]: q, u = np.c_[q[:, [0, 2, 3]], np.full(n, -1)], np.concatenate([u[:, [0, 2, 3]], u[:, :1] * 0], 1)
        elif pole[k]: q, u = np.c_[q[:, [0, 1, 2]], np.full(n, -1)], np.concatenate([u[:, [0, 1, 2]], u[:, :1] * 0], 1)
        F.append(q); U.append(u / T + o)
    F, U = np.vstack(F), np.concatenate(U); used, inv = np.unique(F[F >= 0], return_inverse=True); G = np.full(F.shape, -1); G[F >= 0] = inv; V = V[used]
    C = np.stack([np.full(len(V), wet), np.full(len(V), moss), np.clip(grime * (.55 + .6 * noise3(V * 9 + rg.uniform(-9, 9, 3), 3)), 0, 1), np.full(len(V), rg.random())], 1)
    return b.add(V @ R.T + np.asarray(O, float), G, U, C, mat)

def rod(b, p0, p1, r, mat=IRON, seed=0, n=10, bevel=None, **k):
    """Straight round bar with a small end chamfer (closed)."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); L = np.linalg.norm(p1 - p0); e = min(r * .3, L * .2) if bevel is None else bevel; return lathe(b, [(0, 0), (r - e, 0), (r, e), (r, L - e), (r - e, L), (0, L)], p0, p1 - p0, n, mat, seed, closed=False, **k)

def pipe(b, p0, p1, ro, ri, mat=IRON, seed=0, n=16, **k):
    L = np.linalg.norm(np.asarray(p1, float) - np.asarray(p0, float)); e = (ro - ri) * .25; return lathe(b, [(ri, L - e), (ri, 0), (ro, 0), (ro, L - e), (ro - e, L), (ri + e, L)], p0, np.asarray(p1, float) - np.asarray(p0, float), n, mat, seed, **k)

def bolt(b, p, n, r=.013, seed=0, grime=.7):
    """Washer plus domed head standing on a surface at p with normal n."""
    return lathe(b, [(0, 0), (r * 1.7, 0), (r * 1.7, r * .28), (r, r * .30), (r * .95, r * .85), (r * .5, r * 1.2), (0, r * 1.25)], np.asarray(p, float) - unit(n) * r * .1, n, 8, IRON, seed, closed=False, grime=grime)

def loop(b, c, R, r, axis=(0, 1, 0), mat=IRON, seed=0, n=28, seg=8, squash=1., **k):
    B = basis(axis); t = np.arange(n) * 2 * np.pi / n; return tube(b, np.asarray(c, float) + R * (np.cos(t)[:, None] * B[:, 0] + squash * np.sin(t)[:, None] * B[:, 1]), r, mat, seg, seed, closed=True, **k)

def chain(b, path, r=.008, seed=0):
    """Welded oval links strung along a polyline; every other link is turned a quarter."""
    P = np.asarray(path, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; pitch = r * 6.2; n = max(2, int(s[-1] / pitch)); q = lambda d: np.array([np.interp(d, s, P[:, k]) for k in range(3)])
    for i in range(n):
        d = (i + .5) * s[-1] / n; c = q(d); t = unit(q(min(d + .01, s[-1])) - q(max(d - .01, 0))); B = basis(t); side = B[:, i % 2]; a = np.arange(16) * 2 * np.pi / 16; ln, w = r * 4.1, r * 2.3
        tube(b, c + (np.clip(np.cos(a) * 1.35, -1, 1) * ln)[:, None] * t + (np.sin(a) * w)[:, None] * side, r, IRON, 6, key_seed(seed, i), closed=True, grime=.75)

def lbar(b, p0, p1, leg=.06, t=.007, up=(0, 0, 1), seed=0, mat=IRON, grime=.45):
    """Rolled angle iron: legs run along `up` and sideways from the heel line p0-p1."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); x = unit(p1 - p0); up = np.asarray(up, float); up = np.array([1., 0, 0]) if abs(x @ unit(up)) > .99 else up; y = unit(np.cross(up, x)); z = np.cross(x, y); L = np.linalg.norm(p1 - p0); rg = np.random.default_rng(seed); o = rg.random(2)
    e = t * .3; pr = np.array([(0, 0), (leg - e, 0), (leg, e), (leg, t), (t * 1.4, t), (t, t * 1.4), (t, leg), (e, leg), (0, leg - e)]); m = len(pr); ns = max(1, int(L / .5)); xs = np.linspace(0, L, ns + 1); V = np.concatenate([p0 + x * a + pr[:, :1] * y + pr[:, 1:] * z for a in xs])
    i, j = [q.ravel() for q in np.meshgrid(np.arange(ns), np.arange(m), indexing="ij")]; k = (j + 1) % m; F = np.stack([i * m + j, (i + 1) * m + j, (i + 1) * m + k, i * m + k], 1)[:, ::-1]; c = np.r_[0, np.cumsum(np.linalg.norm(np.roll(pr, -1, 0) - pr, axis=1))]
    U = np.stack([np.c_[xs[i], c[j]], np.c_[xs[i + 1], c[j]], np.c_[xs[i + 1], c[j + 1]], np.c_[xs[i], c[j + 1]]], 1)[:, ::-1] + o; C = np.c_[0 * V[:, 0], 0 * V[:, 0], np.clip(grime * (.6 + .8 * noise3(V * 4, seed % 97)), 0, 1), 0 * V[:, 0] + rg.random()]; b.add(V, F, U, C, mat)
    tri = np.array([(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 8), (5, 6, 7), (5, 7, 8)])
    for base, f in ((0, tri[:, ::-1]), (ns * m, tri)): b.add(V[base:base + m], f, (pr[f] + o), C[base:base + m], mat)
    return b

def plate(b, pts, n, t=.008, mat=IRON, seed=0, grime=.5):
    """Flat convex plate from 3D corner points (counter-clockwise seen along -n), thickness t behind the face."""
    pts = np.asarray(pts, float); B = basis(n); O = pts.mean(0); p = (pts - O) @ B[:, :2]; p = p if poly_area(p) > 0 else p[::-1]; return prism(b, p, (O, B), t, mat, seed, grime=grime)

def pile(b, p0, p1, r, seed, mat=TIMBER, seg=16, taper=.10, amp=.010, head=.02, grime=.7):
    """Driven log, thicker end down, slightly crooked, bevelled head. p1 is the head."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); L = np.linalg.norm(p1 - p0); n = max(6, int(L / .16)); t = np.linspace(0, 1, n); rg = np.random.default_rng(seed); ph = rg.uniform(0, 6.28, 2); B = basis(p1 - p0)
    P = p0 + (p1 - p0) * t[:, None] + (.012 * L / 4 * np.sin(t * 3 + ph[0]) * np.sin(np.pi * t))[:, None] * B[:, 0] + (.010 * L / 4 * np.sin(t * 5 + ph[1]) * np.sin(np.pi * t))[:, None] * B[:, 1]; rad = r * (1 + taper * (1 - t))
    if head: P = np.vstack([P[:-1], p0 + (p1 - p0) * (1 - head / L), p1]); rad = np.r_[rad[:-1], r, r - head * .8]
    return tube(b, P, rad, mat, seg, seed, amp=amp, freq=5, grime=grime)

def rooted(b, P, N, reach=.10):
    """Moves roots of weed and shells onto the surface that b already holds at that place (weed left out). Looks from 6 cm in front of the root into the surface, then for the nearest point; a root without a surface within reach stays."""
    P = np.asarray(P, float).copy(); N = np.asarray(N, float)
    if not b.V or not len(P): return P
    from mathutils.bvhtree import BVHTree; from mathutils import Vector
    V, F, _, _, M = b.arrays(); F = F[M != (b.mats.index(WEED) if WEED in b.mats else -1)]
    if not len(F): return P
    t = BVHTree.FromPolygons(V.tolist(), [[i for i in f if i >= 0] for f in F.tolist()])
    for i in range(len(P)):
        h = t.ray_cast(Vector(P[i] + N[i] * .06), Vector(-N[i]), .06 + reach)[0]
        if h is None: h = t.find_nearest(Vector(P[i]), reach)[0]
        if h is not None: P[i] = h
    return P

def fronds(b, P, N, L, W, seed, spread=.28):
    """Hanging weed ribbons rooted at P (18 mm deep) on surfaces with normals N. Front and back faces are both modelled."""
    N = np.asarray(N, float); P = rooted(b, P, N); n = len(P); rg = np.random.default_rng(seed); m = 5; L = np.broadcast_to(L, (n,)) * rg.uniform(.6, 1.25, n); W = np.broadcast_to(W, (n,)) * rg.uniform(.7, 1.3, n); t = np.linspace(0, 1, m); S = np.cross(N, [0, 0, 1.]); S /= np.maximum(np.linalg.norm(S, axis=1), 1e-6)[:, None]
    drift = rg.uniform(-spread, spread, n)[:, None] * t ** 1.6 + .07 * np.sin(t * 6 + rg.uniform(0, 6, n)[:, None]) * t; out = -.018 + .030 * np.minimum(t * 4, 1) + .030 * np.sin(np.pi * np.minimum(t * 1.2, 1)) * rg.uniform(.4, 1.5, n)[:, None]; ctr = P[:, None] + N[:, None] * out[..., None] + S[:, None] * (drift * L[:, None])[..., None] - np.array([0, 0, 1.]) * (t * L[:, None])[..., None]
    w = W[:, None] * np.array([.55, 1., .9, .7, .15]) / 2; tw = rg.uniform(-.5, .5, n)[:, None] * t; side = S[:, None] * np.cos(tw)[..., None] + N[:, None] * np.sin(tw)[..., None]; V = np.stack([ctr - side * w[..., None], ctr + side * w[..., None]], 2).reshape(-1, 3)
    i, k = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(m - 1), indexing="ij")]; a = i * m * 2 + k * 2; F = np.stack([a, a + 2, a + 3, a + 1], 1); tl = np.outer(L, t); u = lambda kk, s: np.stack([tl[i, kk], s * W[i]], 1) / TILE_M[WEED] + rg.random(2) * 0 + np.c_[i * .37, i * .61] % 1
    U = np.stack([u(k, 0), u(k + 1, 0), u(k + 1, 1), u(k, 1)], 1); C = np.zeros((len(V), 4)); C[:, 0] = .75; C[:, 2] = .25; C[:, 3] = np.repeat(rg.random(n), m * 2); b.add(V, F, U, C, WEED); b.add(V, F[:, ::-1], U[:, ::-1], C, WEED); return b

def barnacles(b, P, N, seed, r=.010):
    N = np.asarray(N, float); P = rooted(b, P, N, .06); n = len(P); rg = np.random.default_rng(seed); R = r * rg.uniform(.5, 1.3, n); a = np.arange(6) * np.pi / 3; A = np.cross(N, [0, 0, 1.]); A /= np.maximum(np.linalg.norm(A, axis=1), 1e-6)[:, None]; B = np.cross(N, A)
    ring = lambda k, h: (P[:, None] + (A[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None]) * (R * k)[:, None, None] + N[:, None] * (R * h)[:, None, None]); V = np.concatenate([ring(1.25, -1.0), ring(.5, .85), ring(.28, .55)], 1).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(6), indexing="ij")]; k = (j + 1) % 6; Fs = [np.stack([i * 18 + o + j, i * 18 + o + k, i * 18 + o + 6 + k, i * 18 + o + 6 + j], 1) for o in (0, 6)]; F = np.vstack(Fs)
    U = V[F][..., [0, 2]] / 2 + V[F][..., [1]] / 2; C = np.tile([.2, 0, .1, 0], (len(V), 1)).astype(float); C[:, 3] = np.repeat(rg.uniform(.7, 1, n), 18); C[np.arange(len(V)) % 18 >= 12, 2] = 1.; return b.add(V, F, U, C, LIME)

def clusters(n, k, sig, lo, hi, seed, zs=None):
    """(n clumps x k) points in the (s, z) plane: clump centres sit on course joints zs when given, members scatter sideways more than vertically."""
    rg = np.random.default_rng(seed); c = np.stack([rg.uniform(lo[0], hi[0], n), (rg.choice(zs, n) + rg.normal(0, .02, n)) if zs is not None else rg.uniform(lo[1], hi[1], n)], 1); m = rg.integers(max(2, k // 2), k * 2, n); q = np.repeat(c, m, 0) + rg.normal(0, 1, (m.sum(), 2)) * sig; return q[(q[:, 0] > lo[0]) & (q[:, 0] < hi[0]) & (q[:, 1] < hi[1])]

def wall_growth(b, x0, x1, y, seed, nw=60, nb=34, top=None):
    """Weed fringes on the bed joints and barnacle colonies on a wall plane facing -Y. top(x) -> highest z allowed."""
    top = top or (lambda x: 9.); zs = [z for z in np.cumsum([BED] + HARBOR_COURSES)[1:] if LOW - .35 < z < HIGH - .15]; q = np.vstack([clusters(nw // 2, 9, (.10, .015), (x0, LOW - .4), (x1, HIGH - .12), seed, zs), clusters(nw, 6, (.055, .05), (x0, LOW - .3), (x1, HIGH - .25), seed + 1)]); q = q[q[:, 1] < [top(x) - .06 for x in q[:, 0]]]; P = np.c_[q[:, 0], 0 * q[:, 0] + y, q[:, 1]]; fronds(b, P, np.tile([0, -1., 0], (len(P), 1)), .25, .026, seed + 2)
    q = clusters(nb, 15, (.09, .07), (x0, MEAN - .7), (x1, HIGH + .06), seed + 3); q = q[q[:, 1] < [top(x) - .02 for x in q[:, 0]]]; return barnacles(b, np.c_[q[:, 0], 0 * q[:, 0] + y, q[:, 1]], np.tile([0, -1., 0], (len(q), 1)), seed + 4, .012)

def pile_growth(b, p0, p1, r, seed, n=26, nb=90, lo=LOW - .5, hi=HIGH - .15):
    """Weed and barnacles on a pile, only between the tide levels."""
    rg = np.random.default_rng(seed); p0, p1 = np.asarray(p0, float), np.asarray(p1, float); B = basis(p1 - p0); L = p1 - p0
    def spots(k, za, zb, bias): z = za + (zb - za) * rg.random(k) ** bias; a = rg.uniform(0, 6.283, k); N = np.cos(a)[:, None] * B[:, 0] + np.sin(a)[:, None] * B[:, 1]; t = (z - p0[2]) / L[2]; return p0 + L * t[:, None] + N * r * (1 + .1 * (1 - t))[:, None], N
    P, N = spots(n, lo, hi - .25, .8); N5 = np.repeat(N, 5, 0); J = rg.normal(0, .022, (n * 5, 3)); P = np.repeat(P, 5, 0) + J - N5 * (J * N5).sum(1, keepdims=True); fronds(b, P, N5, .24, .026, seed); P, N = spots(nb, MEAN - .5, hi + .1, .7); return barnacles(b, P, N, seed + 1)

def tide(off=0., bleach=1.):
    """Vertex paint from the harbor datum: wet and dark below high water, algae band between the tides, splash grime above. off is added to z."""
    def fn(V, C):
        z = V[:, 2] + off + .13 * noise3(V * (1.7, 1.7, .6), 77) + .05 * noise3(V * 7, 78); wet = sstep(HIGH + .16, HIGH - .16, z); alg = sstep(HIGH + .12, HIGH - .30, z) * (1 - .7 * sstep(LOW + .3, LOW - .5, z)); C = C.copy()
        C[:, 0] = np.maximum(C[:, 0], wet * .92); C[:, 1] = np.maximum(C[:, 1] * (1 - wet), alg * np.clip(.50 + .55 * noise3(V * 4.5, 79), 0, .9)); C[:, 2] = np.clip(C[:, 2] + .30 * sstep(-.15, HIGH, z) + .55 * wet + .5 * np.exp(-((z - HIGH) / .13) ** 2), 0, 1); C[:, 3] *= 1 - .8 * wet; return C
    return fn

def streaks(spots):
    """Rust and seep runs: spots = [(x, y, z, length, half width)]. Darkens and wets below each one."""
    def fn(V, C):
        C = C.copy()
        for x, y, z, L, w in spots:
            d = z - V[:, 2]; k = np.exp(-(((V[:, 0] - x) / w) ** 2 + ((V[:, 1] - y) / max(w, .06)) ** 2)) * sstep(-.02, .03, d) * sstep(L, L * .2, d); C[:, 2] = np.clip(C[:, 2] + k * 1.1, 0, 1); C[:, 0] = np.clip(C[:, 0] + .35 * k, 0, 1)
        return C
    return fn

def lobox(b, S, P, Rs, mat, seed, jit=.002, grime=.5, wet=0., moss=0.):
    """Many simple 12-triangle boards at once (roof shakes, slats). U runs along local X."""
    S, P = np.atleast_2d(np.asarray(S, float)), np.atleast_2d(np.asarray(P, float)); n = len(P); S = np.broadcast_to(S, (n, 3)); Rs = np.broadcast_to(np.asarray(Rs, float), (n, 3, 3)); assert np.allclose(Rs @ Rs.transpose(0, 2, 1), np.eye(3), atol=1e-6) and (np.linalg.det(Rs) > 0).all(), "lobox needs proper rotations"; rg = np.random.default_rng(seed); c = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)])
    L = c[None] * S[:, None] + rg.uniform(-jit, jit, (n, 8, 3)); V = (np.einsum("nij,nkj->nki", Rs, L) + P[:, None]).reshape(-1, 3); f = np.array([(1, 5, 7, 3), (0, 2, 6, 4), (0, 4, 5, 1), (2, 3, 7, 6), (4, 6, 7, 5), (0, 1, 3, 2)]); ax = [(0, 1), (0, 1), (0, 2), (0, 2), (1, 2), (1, 2)]; o = rg.random((n, 1, 1, 2)) * 5
    F = (f[None] + np.arange(n)[:, None, None] * 8).reshape(-1, 4); U = np.stack([L[:, q][..., list(a)] for q, a in zip(f, ax)], 1) / TILE_M[mat] + o; C = np.zeros((n * 8, 4)); C[:, 0], C[:, 1], C[:, 2] = wet, moss, np.clip(grime * rg.uniform(.5, 1.4, n * 8), 0, 1); C[:, 3] = np.repeat(rg.random(n), 8); return b.add(V, F, U.reshape(-1, 4, 2), C, mat)

def shakes(b, O, along, down, width, length, seed, mat=TIMBER, expo=.17, w=(.09, .17), moss=.25):
    """Split-timber roof covering on a slope. O = ridge corner, along = eave direction, down = down-slope direction."""
    a, d = unit(along), unit(down); n = np.cross(a, d); n = n if n[2] > 0 else -n; rg = np.random.default_rng(seed); rows = int(math.ceil(length / expo)); S, P, R = [], [], []; ln = expo * 1.75
    for i in range(rows):
        x = 0.; top = i * expo
        for wd in split_len(width, *w, rg): S.append((ln, wd - .005, .014)); c = np.asarray(O, float) + a * (x + wd / 2) + d * (top + ln / 2 + rg.uniform(-.012, .012)) + n * (.020 + rg.uniform(0, .004)); t = rg.uniform(-.02, .02) + .072; dx = d * math.cos(t) + n * math.sin(t); nz = n * math.cos(t) - d * math.sin(t); P.append(c); R.append(np.stack([dx, np.cross(nz, dx), nz], 1)); x += wd
    return lobox(b, S, P, np.array(R), mat, seed, .003, .55, moss=moss * .8)

def boards(b, p0, p1, up, h, seed, mat=BLEACH, w=(.14, .19), t=.024, zlo=None, zhi=None, skip=None, grime=.45, gap=.004, moss=.0, rake=None):
    """Vertical boarding from p0 to p1 (bottom line). rake(s) = slope of the top edge. zlo/zhi(s) give each board's ends in metres above the line; skip(s0, s1) -> list of (z0, z1) pieces."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); L = np.linalg.norm(p1 - p0); e = (p1 - p0) / L; rg = np.random.default_rng(seed); s = 0.
    for i, wd in enumerate(split_len(L, *w, rg)):
        a, c = s, s + wd; m = (a + c) / 2; z0, z1 = (0 if zlo is None else zlo(m)), (h if zhi is None else zhi(m))
        for k, (u, v) in enumerate(skip(a, c, z0, z1) if skip else [(z0, z1)]):
            if v - u < .05: continue
            g = Buf(); beam(g, p0 + e * m + (0, 0, u), p0 + e * m + (0, 0, v - rg.uniform(0, .006)), t, wd - gap, mat, key_seed(seed, i, k), up=e, step=(.55, .03, .12), r=.004, amp=.0016, chips=.004, bow=.003, grime=grime * rg.uniform(.5, 1.5), moss=moss)
            if rake and v > z1 - .01: sl = rake(m); g.deform(lambda V: V + np.array([0, 0, 1.]) * (sl * ((V - p0) @ e - m) * np.clip((V[:, 2] - p0[2] - u) / (v - u), 0, 1))[:, None])
            b.merge(g)
        s = c
    return b

T_ = dict(step=(.18, .06, .06), r=.008, amp=.002, chips=.007, grime=.85)          # sawn structural timber

def shed_hull(p, q): p, q = np.minimum(p, q), np.maximum(p, q); return box_hull(p[0], q[0], p[1], q[1], p[2], q[2])

def bar_hull(p0, p1, w, h):
    """Oriented box around a bar."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); x = unit(p1 - p0); y = unit(np.cross([0, 0, 1.] if abs(x[2]) < .95 else [1., 0, 0], x)); z = np.cross(x, y); return [tuple(p + y * a * w / 2 + z * c * h / 2) for p in (p0, p1) for a in (-1, 1) for c in (-1, 1)]

def edge_dirt(b, axis, c, w, k=.75):
    """Darkens the long edges of the plank that was added last, so gaps read from standing height."""
    b.C[-1][:, 2] = np.clip(b.C[-1][:, 2] + k * sstep(w / 2 - .024, w / 2 - .008, np.abs(b.V[-1][:, axis] - c)), 0, 1); return b

def nails(b, P, N=(0, 0, 1), r=.0075, seed=0, mat=IRON):
    """Hand-forged nail heads: six-sided flat domes, 18 triangles each."""
    P = np.atleast_2d(np.asarray(P, float)); n = len(P); N = np.broadcast_to(np.asarray(N, float), (n, 3)); rg = np.random.default_rng(seed); R = r * rg.uniform(.8, 1.2, n); a = np.arange(6) * np.pi / 3; ref = np.where(np.abs(N[:, 2:]) > .9, [[1., 0, 0]], [[0, 0, 1.]]); A = np.cross(ref, N); A /= np.linalg.norm(A, axis=1)[:, None]; B = np.cross(N, A)
    ring = lambda k, h: P[:, None] + (A[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None]) * (R * k)[:, None, None] + N[:, None] * (R * h)[:, None, None]; V = np.concatenate([ring(1.05, -.4), ring(.86, .28), (P + N * (R * .46)[:, None])[:, None]], 1).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(6), indexing="ij")]; k = (j + 1) % 6; o = i * 13
    F = np.vstack([np.stack([o + j, o + k, o + 6 + k, o + 6 + j], 1), np.stack([o + 6 + j, o + 6 + k, o + 12, 0 * o - 1], 1)]); q = np.where(F < 0, F[:, :1], F); U = np.stack([(V[q] * A[q // 13]).sum(-1), (V[q] * B[q // 13]).sum(-1)], -1) * 2 + rg.random((n, 2))[q[:, :1] // 13]; C = np.zeros((len(V), 4)); C[:, 2] = .8; C[:, 3] = np.repeat(rg.random(n), 13); return b.add(V, F, U, C, mat)

def coursed(b, face, a0, L, hs, lo, hi, seed, z0, us=1, var=0, periodic=False, **k):
    """Coursed blockwork on a vertical plane. a0 = start coordinate, us = -1 when the frame's u axis runs against it."""
    st = courses(L, hs, lo, hi, seed, var, z0, periodic, a0); return wall_face(b, face, [(min(us * a, us * c), max(us * a, us * c), p, q, i) for a, c, p, q, i in st], **{**dict(depth=.32, rr=.022, dome=.016, spacing=.045, amp=.007, chips=.018, moss=.12, joint=.012), **k})

def ledge(b, p0, p1, w, h, seed, lo=.7, hi=1.2, mat=LIME, moss=.12, **k):
    """Row of dressed stones; p0-p1 is the centre line of the top face."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; up = np.array([0, 0, 1.]); y = unit(np.cross(up, d)); z = np.cross(d, y); s = 0.
    for i, l in enumerate(split_len(L, lo, hi, np.random.default_rng(seed))): block(b, (l - .008, w, h), p0 + d * (s + l / 2) - z * h / 2, np.stack([d, y, z], 1), mat, key_seed(seed, i), **{**dict(r=.016, step=.055, amp=.004, freq=6, chips=.016, moss=moss, grime=.5), **k}); s += l
    return b

HARBOR_COURSES = [.50, .46, .44, .48, .42, .46, .44, .50]                    # 3.70 m from -4.00 to -0.30: shared by quay, stair and slipway

def cask(b, c, R, L, seed, axis=(1, 0, 0), n=22, moss=0., mat=TIMBER):
    """Coopered float: bulged staves with grooves, inset heads, six iron hoops."""
    B = basis(axis); pr = lambda t: R * (.86 + .14 * np.sqrt(np.clip(1 - (2 * t - 1) ** 2, 0, 1)) ** 1.2); ts = np.linspace(0, 1, 13); prof = [(0, .035), (pr(0) - .028, .035), (pr(0) - .022, 0)] + [(pr(t), t * L) for t in ts] + [(pr(0) - .022, L), (pr(0) - .028, L - .035), (0, L - .035)]
    g = lambda th, rr: rr - .006 * (np.abs((th * n / (2 * np.pi)) % 1 - .5) > .42) * (rr > R * .84); O = np.asarray(c, float) - B[:, 2] * L / 2; lathe(b, prof, O, axis, n * 3, mat, seed, closed=False, rfn=g, grime=.7, moss=moss, along=True)
    for t in (.05, .20, .34, .66, .80, .95): w = .038; r0, r1 = float(pr(t - w / 2 / L)) , float(pr(t + w / 2 / L)); lathe(b, [(r0 - .004, t * L - w / 2), (r0 + .005, t * L - w / 2), (r1 + .005, t * L + w / 2), (r1 - .004, t * L + w / 2)], O, axis, 40, IRON, key_seed(seed, t), grime=.8)

def cleat(b, p, yaw, seed, L=.26):
    """Two-horned iron cleat on a base plate."""
    g = Buf(); lobox(g, (.17, .07, .010), (0, 0, .005), X3, IRON, seed, .0004, .8); [rod(g, (x, 0, .008), (x * .8, 0, .062), .014, IRON, seed, 9) for x in (-.035, .035)]; xs = np.linspace(-L / 2, L / 2, 15); tube(g, np.stack([xs, 0 * xs, .066 + .022 * (np.abs(xs) / (L / 2)) ** 2], 1), .016 * (1 - .42 * (np.abs(xs) / (L / 2)) ** 2), IRON, 9, seed, grime=.35); [bolt(g, (x, 0, .010), (0, 0, 1), .009) for x in (-.068, .068)]; return b.merge(g.xform(rot("z", yaw), p))

def slab_grid(b, G, t, mat, seed=0, wet=0., moss=0., grime=.4, swap=False):
    """Closed sheet of thickness t around a grid of points G[i, j]: bent plates, hull strakes, guards."""
    G = np.asarray(G, float); nu, nv = G.shape[:2]; n = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); n /= np.maximum(np.linalg.norm(n, axis=-1), 1e-9)[..., None]; V = np.concatenate([(G + n * t / 2).reshape(-1, 3), (G - n * t / 2).reshape(-1, 3)]); I = np.arange(nu * nv).reshape(nu, nv); m = nu * nv; rg = np.random.default_rng(seed); o = rg.random(2); T = TILE_M[mat]
    su = np.concatenate([np.zeros((1, nv)), np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=-1), 0)]); sv = np.concatenate([np.zeros((nu, 1)), np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=-1), 1)], 1); uv = np.stack([sv, su] if swap else [su, sv], -1).reshape(-1, 2) / T + o
    F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); q = np.r_[I[:-1, 0], I[-1, :-1], I[:0:-1, -1], I[0, :0:-1]]; k = np.roll(q, -1); S = np.stack([q + m, k + m, k, q], 1); e = np.r_[0, np.cumsum(np.linalg.norm(G.reshape(-1, 3)[k] - G.reshape(-1, 3)[q], axis=1))]
    Us = np.stack([np.c_[e[:-1], 0 * e[1:]], np.c_[e[1:], 0 * e[1:]], np.c_[e[1:], 0 * e[1:] + t], np.c_[e[:-1], 0 * e[1:] + t]], 1) / T + o; C = np.zeros((2 * m, 4)); C[:, 0], C[:, 1], C[:, 2] = wet, moss, np.clip(grime * (.5 + .8 * noise3(V * 5, seed % 89)), 0, 1); C[:, 3] = rg.random(); return b.add(V, np.vstack([F, F[:, ::-1] + m, S]), np.concatenate([uv[F], uv[F[:, ::-1]], Us]), C, mat)

def turned(b, prof, seed, n=64, checks=6, mat=TIMBER, amp=.006, O=(0, 0, 0), axis=(0, 0, 1), dens=.12, depth=.020, spline=False, **k):
    """Round timber from a coarse (r, z) profile: densified, slightly out of round, with drying checks. spline=True rounds the profile."""
    if spline:
        q = np.asarray(prof, float); q, e0, e1 = q[1:-1], q[:1], q[-1:]; p = np.vstack([2 * q[:1] - q[1:2], q, 2 * q[-1:] - q[-2:-1]]); t = np.linspace(0, 1, 5)[:-1, None]; prof = np.vstack([e0] + [.5 * (2 * p[i] + (p[i + 1] - p[i - 1]) * t + (2 * p[i - 1] - 5 * p[i] + 4 * p[i + 1] - p[i + 2]) * t ** 2 + (3 * p[i] - p[i - 1] - 3 * p[i + 1] + p[i + 2]) * t ** 3) for i in range(1, len(q))] + [q[-1:], e1])
    P = [np.asarray(prof[0], float)]
    for q in np.asarray(prof, float)[1:]: m = max(1, int(np.linalg.norm(q - P[-1]) / dens)) if q[0] > 0 and P[-1][0] > 0 else 1; a = P[-1]; P += [a + (q - a) * (i + 1) / m for i in range(m)]
    P = np.array(P); z, R = P[:, 1], P[:, 0].max(); rg = np.random.default_rng(seed); K = [(rg.uniform(0, 6.283), rg.uniform(z.min(), z.max()), rg.uniform(.12, .5) * min(1.2, np.ptp(z)), rg.uniform(.5, 1)) for _ in range(checks)]; off = rg.uniform(-9, 9, 3)
    def rfn(th, rr):
        p = np.stack(np.broadcast_arrays(np.cos(th) * 1.6, np.sin(th) * 1.6, z[None] * 1.3), -1).reshape(-1, 3) + off; d = amp * noise3(p, 3).reshape(rr.shape)
        for a, zc, l, w in K: dt = (th - a + np.pi) % (2 * np.pi) - np.pi; d = d - depth * w * np.exp(-(dt / .05) ** 2) * np.exp(-((z[None] - zc) / l) ** 4)
        return np.where(rr > .55 * R, rr + d, rr)
    return lathe(b, P, O, axis, n, mat, seed, closed=False, rfn=rfn, along=True, **{**dict(grime=.55), **k})

def band(b, r, z0, z1, t=.006, seed=0, O=(0, 0, 0), axis=(0, 0, 1), n=40, mat=IRON, grime=.7):
    e = t * .4; return lathe(b, [(r - .012, z0), (r + t - e, z0), (r + t, z0 + e), (r + t, z1 - e), (r + t - e, z1), (r - .012, z1)], O, axis, n, mat, seed, grime=grime)

def disc_hull(r, z0, z1, n=8, c=(0, 0)): return [(c[0] + r * math.cos(a), c[1] + r * math.sin(a), z) for a in np.arange(n) * 2 * math.pi / n for z in (z0, z1)]

def grooved_stone(b, x0, w, y0, l, h, seed, n=4, depth=.017, dz=0., wet=0., moss=0., grime=.45):
    """Dressed stone with n flat-bottomed grooves across the slope; top at z = dz. Closed shell."""
    rg = np.random.default_rng(seed); g = .006; pr = [(g - .004, -.10), (g, -.012), (g + .004, -.003), (g + .012, 0)]; p = w / n
    for k in range(n): c = p * (k + .5); d = depth * rg.uniform(.65, 1.1); hw = rg.uniform(.011, .015); pr += [(c - p * .27, .0015), (c - hw - .006, 0), (c - hw, -d), (c + hw, -d), (c + hw + .006, 0), (c + p * .27, .0015)]
    pr += [(w - g - .012, 0), (w - g - .004, -.003), (w - g, -.012), (w - g + .004, -.10)]; P = np.array(pr); m = len(P); gy = rg.uniform(.004, .008); ys = np.r_[gy, gy + .008, np.linspace(gy + .05, l - gy - .05, max(3, int(l / .11))), l - gy - .008, l - gy]; ny = len(ys); X, Y = np.meshgrid(P[:, 0], ys, indexing="ij"); Z = np.repeat(P[:, 1:], ny, 1).copy(); q = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1) + rg.uniform(-50, 50, 3); top = Z > -.05
    Z = Z - .006 * top * ((np.arange(ny) == 0) | (np.arange(ny) == ny - 1)) + top * (.0045 * noise3(q * 5, 11) + .0018 * noise3(q * 27, 12)).reshape(X.shape); X = X + top * (.0028 * noise3(q * 13, 13)).reshape(X.shape) * ((X > .02) & (X < w - .02)); V = np.concatenate([np.stack([X, Y, Z], -1).reshape(-1, 3), np.stack([X[:, [0, -1]], Y[:, [0, -1]], 0 * Z[:, :2] - h], -1).reshape(-1, 3)]) + (x0, y0, dz); K = m * ny; I = np.arange(K).reshape(m, ny); J = K + np.arange(2 * m).reshape(m, 2)
    F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); o3 = np.full(ny - 1, -1); e = m - 1; Q = lambda a, c, d, f: np.stack([a, c, d, f], -1)
    S = np.vstack([Q(J[:-1, 0], J[1:, 0], I[1:, 0], I[:-1, 0]), Q(J[1:, 1], J[:-1, 1], I[:-1, -1], I[1:, -1]), Q(I[0, :-1], I[0, 1:], J[0, 0] + 0 * o3, o3), Q(I[e, 1:], I[e, :-1], J[e, 0] + 0 * o3, o3), [(J[0, 0], I[0, -1], J[0, 1], -1), (J[e, 1], I[e, -1], J[e, 0], -1)]]); U = Q(J[:-1, 0], J[:-1, 1], J[1:, 1], J[1:, 0])
    o = rg.random(2); TT = TILE_M[LIME]; s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; UV = np.stack(np.broadcast_arrays(ys[None], s_[:, None]), -1).reshape(-1, 2) / TT + o; pv = lambda q: np.stack([V[q][..., 0] + V[q][..., 1], V[q][..., 2]], -1) / TT + o
    C = np.zeros((len(V), 4)); C[:, 0], C[:, 1], C[:, 2], C[:, 3] = wet, moss, grime, rg.random(); gm = np.tile((P[:, 1] < -.008)[:, None], (1, ny)).ravel(); C[:K, 2] += .5 * gm; C[:K, 1] += .25 * gm; return b.add(V, np.vstack([F, S, U]), np.concatenate([UV[F], pv(np.where(S < 0, S[:, :1], S)), V[U][..., :2] / TT + o]), np.clip(C, 0, 1), LIME)

def gear(b, c, N, m, face, seed, phase=0., spokes=0, bore=.03, hub=.055):
    """Spur gear on an X axis. Pitch radius = m N / 2; phase = angle of a tooth centre measured in the YZ plane from +Y."""
    Rp = m * N / 2; Ra, Rf = Rp + m, Rp - 1.2 * m
    def rfn(th, rr): q = np.abs(((th - phase) * N / (2 * np.pi) + .5) % 1 - .5) * 2; h = np.clip((.62 - q) / .24, 0, 1); return np.where(rr > Rf - 1e-6, Rf + (Ra - Rf) * h, rr)
    g = Buf(); ri = Rf - 2.4 * m if spokes else bore; lathe(g, [(ri, 0), (Ra, 0), (Ra, face), (ri, face)], n=N * 8, seed=seed, rfn=rfn, grime=.8)
    if spokes:
        lathe(g, [(bore * .6, -.012), (hub, -.012), (hub, face + .012), (bore * .6, face + .012)], n=24, seed=seed + 1, grime=.7)
        for a in np.arange(spokes) * 2 * math.pi / spokes + .2: d = np.array([math.cos(a), math.sin(a), 0]); t = np.array([-d[1], d[0], 0]); p0, p1 = hub * .8, ri + .4 * m; prism(g, np.array([(p0, -.026), (p1, -.017), (p1, .017), (p0, .026)]), (np.array([0, 0, face * .75]), np.stack([d, t, (0, 0, 1)], 1)), face * .5, IRON, seed + 2, grime=.6)
    return b.merge(g.xform(np.stack([(0, 1, 0), (0, 0, 1), (1, 0, 0)], 1).astype(float), np.array(c, float) - (face / 2, 0, 0)))

def angle_in(b, p0, p1, d1, d2, leg, t, seed, grime=.5):
    """Angle iron whose legs point along d1 and d2 from the heel line."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); return lbar(b, p0, p1, leg, t, d1, seed, IRON, grime) if np.cross(d1, p1 - p0) @ np.asarray(d2, float) > 0 else lbar(b, p1, p0, leg, t, d1, seed, IRON, grime)

def box_truss(b, C, seed, chord=.09, ct=.010, brace=.05, bt=.006, cross=(), sides=(0, 1, 2, 3), plates=True):
    """Riveted four-chord lattice. C[i, k] = corner k (counter-clockwise seen from the far end) at station i. Bays listed in `cross` get X bracing."""
    C = np.asarray(C, float); ns = len(C); ax = unit(C[-1].mean(0) - C[0].mean(0)); mid = C[ns // 2]
    lin = C[0] + (C[-1] - C[0]) * np.linspace(0, 1, ns)[:, None, None]; bent = np.abs(lin - C).max() > .012       # chords of a bellied jib follow the stations, bar by bar
    for k in range(4):
        for i, j in ([(q, q + 1) for q in range(ns - 1)] if bent else [(0, ns - 1)]): e = unit(C[j, k] - C[i, k]) * (.006 if bent else 0); angle_in(b, C[i, k] - e, C[j, k] + e, unit(mid[(k + 1) % 4] - mid[k]), unit(mid[k - 1] - mid[k]), chord, ct, key_seed(seed, "c", k), .4)
    R, RN = [], []
    for k in range(4):
        k1 = (k + 1) % 4; n = np.cross(mid[k1] - mid[k], ax); n = unit(n if n @ (mid[k] - mid.mean(0)) > 0 else -n)
        for i in range(ns):
            e = C[i, k1] - C[i, k]; L = np.linalg.norm(e); e /= L; a = np.cross(n, e); a = a if a @ ax > 0 else -a
            if k in sides: angle_in(b, C[i, k] + e * .012 - n * (ct + .001), C[i, k1] - e * .012 - n * (ct + .001), a if i < ns - 1 else -a, -n, brace, bt, key_seed(seed, "h", k, i))
            if plates:
                for c, s in ((C[i, k], 1), (C[i, k1], -1)):
                    w, h = min(.17, L * .46), .20; o = c + e * s * (w / 2 + .004) + n * .0005; o = o + a * (h * .5 - .02 if i == 0 else -(h * .5 - .02) if i == ns - 1 else 0); pl = [o - e * w / 2 - a * h / 2, o + e * w / 2 - a * h / 2, o + e * w / 2 + a * h / 2, o - e * w / 2 + a * h / 2]; plate(b, [q + n * .008 for q in pl], n, .008, IRON, key_seed(seed, "g", k, i, s), .7)
                    for u, v in ((-.32, -.34), (-.32, 0), (-.32, .34), (.30, -.25), (.30, .25)): R.append(o + e * s * u * w + a * v * h + n * .0085); RN.append(n)
        if k in sides:
            for i in range(ns - 1):
                for m in range(2 if i in cross else 1):
                    f = (i + k + m) % 2; p, q = (C[i, k], C[i + 1, k1]) if f else (C[i, k1], C[i + 1, k]); d = unit(q - p); sh = n * .0095 if m == 0 else -n * (ct + brace * .12 + .008); angle_in(b, p + d * .05 + sh, q - d * .05 + sh, np.cross(n, d), n if m == 0 else -n, brace, bt, key_seed(seed, "d", k, i, m)); R += [p + d * .085 + sh + n * (bt + .001) + np.cross(n, d) * brace * .55, q - d * .085 + sh + n * (bt + .001) + np.cross(n, d) * brace * .55] if m == 0 else []; RN += [n, n] if m == 0 else []
    return nails(b, R, RN, .013, seed)

def armour(b, c, size, R, mat, seed, wet=0., moss=.2, step=.115):
    """Quarried armour block: rounded box with every corner pushed around, so no two faces stay parallel."""
    g = Buf(); rg = np.random.default_rng(seed); s = np.asarray(size, float); block(g, s, (0, 0, 0), np.eye(3), mat, seed, r=min(s) * .075, step=step, amp=.018, freq=3.4, chips=.045, moss=moss, wet=wet, grime=.55); J = rg.uniform(-.19, .19, (2, 2, 2, 3)) * s
    def warp_(V):
        t = np.clip(V / s + .5, 0, 1); d = 0
        for i in (0, 1):
            for j in (0, 1):
                for k in (0, 1): d = d + ((t[:, 0] if i else 1 - t[:, 0]) * (t[:, 1] if j else 1 - t[:, 1]) * (t[:, 2] if k else 1 - t[:, 2]))[:, None] * J[i, j, k]
        q = V + rg_off; return V + d + (.030 * np.abs(noise3(q * 2.3, 5)) + .012 * noise3(q * 7.3, 6))[:, None] * V / np.maximum(np.linalg.norm(V, axis=1), .05)[:, None]
    rg_off = rg.uniform(-50, 50, 3); return b.merge(g.deform(warp_).xform(R, c))
