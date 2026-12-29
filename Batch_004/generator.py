#!/usr/bin/env python3
"""ORRA Batch_004 - Harbor and coastal structures, ORRA-0081 to ORRA-0100 (variant V1, standard harbor module).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 81,97  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR  --assembly

HARBOR DATUM (every asset except the pontoon): z = 0 is the quay and wharf walking surface.
    high water -0.9   mean water -1.6   low water -2.4   seabed reference -4.0
The pontoon floats, so its own z = 0 is the waterline (place it at -1.6 for mean water).
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ASSEMBLY = "--assembly" in sys.argv
if ASSEMBLY: sys.argv.remove("--assembly")
import orra_core as core
from orra_core import *

_block = core.block
def block(*a, **k):
    """Core block, but edge chips never cut deeper than the rounded edge itself: deeper ones fold thin boards over."""
    k["chips"] = min(k.get("chips", 0.), .75 * k.get("r", .012)); return _block(*a, **k)
core.block = block                                                             # beam() in the core uses it too

CAT = "Harbor and coastal structures"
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

# =====================================================================================
# Batch materials
# =====================================================================================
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

# =====================================================================================
# Harbor helpers
# =====================================================================================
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
    P, N = spots(n, lo, hi - .25, .8); P = np.repeat(P, 5, 0) + rg.normal(0, .022, (n * 5, 3)); fronds(b, P, np.repeat(N, 5, 0), .24, .026, seed); P, N = spots(nb, MEAN - .5, hi + .1, .7); return barnacles(b, P, N, seed + 1)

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

# ------------------------------------------------------------------ 081
@lean(0.6)
def wharf_deck(seed):
    b = Buf(); r = np.random.default_rng(seed); L = 4.; jx = [.4, 1.2, 2., 2.8, 3.6]; y = -4.; N = []; last = None
    for i, w in enumerate(split_len(L, .14, .20, r)):
        yc = y + w / 2; y += w; c = None
        if r.random() < .6: c = r.choice([q for q in jx[1:4] if q != last])
        last = c
        for k, (a, e) in enumerate([(0, L)] if c is None else [(0, c), (c, L)]): wd = w - r.uniform(.011, .021); block(b, (e - a - .009, wd, .06), ((a + e) / 2, yc, -.03 + r.uniform(-.005, .002)), rot("x", r.uniform(-.014, .014)), BLEACH, key_seed(seed, i, k), r=.008, step=(.11, .04, .03), amp=.0024, freq=12, chips=.009, bow=.005, grime=r.uniform(.2, .8), moss=.12 if r.random() < .25 else 0.); edge_dirt(b, 1, yc, wd)
        N += [(x + d + r.uniform(-.006, .006), yc + s * w * .27 + r.uniform(-.006, .006), -.001) for x in jx for s in (-1, 1) for d in ((-.03, .03) if x == c else (.022 * (-1) ** i,))]
    nails(b, N, seed=seed)
    for x in jx: beam(b, (x, -L + .003, -.16), (x, -.003, -.16), .10, .20, TIMBER, key_seed(seed, "j", x), **T_)
    for yb in (-1., -3.):
        beam(b, (.003, yb, -.39), (L - .003, yb, -.39), .30, .26, TIMBER, key_seed(seed, "cap", yb), step=(.14, .07, .07), r=.014, amp=.004, chips=.016, grime=.65)
    b.paint(tide())
    return dict(buf=b, hulls=[box_hull(0, L, -L, 0, -.26, 0)] + [box_hull(0, L, y - .15, y + .15, -.52, -.26) for y in (-1, -3)], module=(4, 4, 0), tiles=("x", "y"), pivot="shore corner: x = 0 start of the run, y = 0 on the quay face, deck extends to y = -4, z = 0 at the plank tops",
        connections=[("shore", (2, 0, 0), (0, 1, 0)), ("sea", (2, -4, 0), (0, -1, 0)), ("x-", (0, -2, 0), (-1, 0, 0)), ("x+", (4, -2, 0), (1, 0, 0))] + [(f"rail {n}{k + 1}", p, d) for n, d, ps in (("x-", (-1, 0, 0), ((0, -1, 0), (0, -3, 0))), ("x+", (1, 0, 0), ((4, -1, 0), (4, -3, 0))), ("sea ", (0, -1, 0), ((1, -4, 0), (3, -4, 0)))) for k, p in enumerate(ps)] + [("bent 1", (2, -1, 0), (0, 0, -1)), ("bent 2", (2, -3, 0), (0, 0, -1))],
        view=dict(az=-58, eye=2.6, fill=.92), close=dict(at=(2.6, -3.7, -.05), az=-60, pitch=24, dist=2.4), notes="Deck, joists and cap beams. The piles are a separate mesh: put ORRA-0081_TimberWharfDeck_PileBent at 'bent 1' and 'bent 2'. The 2 m pile grid carries on unbroken when modules repeat in x and y. Planks butt at x = 0 and x = 4.")

@lean(.8)
def pile_bent(seed):
    """Two loose piles with cross braces for 0081: origin at deck level, so it needs no height offset."""
    b = Buf()
    for x in (-1., 1.):
        pile(b, (x, 0, DEEP), (x, 0, -.50), .14, key_seed(seed, "p", x), taper=.14); pile_growth(b, (x, 0, DEEP), (x, 0, -.5), .14, key_seed(seed, "g", x), n=30, nb=120); band(b, .1605, DEEP + .02, DEEP + .22, .006, seed + 4, (x, 0, 0))
        for s in (-1, 1): plate(b, [(x - .035, s * .152, -.80), (x + .035, s * .152, -.80), (x + .035, s * .152, -.30), (x - .035, s * .152, -.30)], (0, s, 0), .010, seed=key_seed(seed, "pl", x, s), grime=.8); [bolt(b, (x, s * .152, z), (0, s, 0), .013, key_seed(x, z)) for z in (-.72, -.38)]
    for s, xa in ((-1, -1.), (1, 1.)): beam(b, (xa * 1.12, s * .172, -.92), (-xa * 1.12, s * .172, -2.12), .05, .17, TIMBER, key_seed(seed, "br", s), **T_); [bolt(b, (x, s * .197, z), (0, s, 0), .014, 3) for x, z in ((xa, -.98), (-xa, -2.06))]
    b.paint(tide()); b.paint(streaks([(x, s * .15, -.72, .5, .035) for x in (-1, 1) for s in (-1, 1)]))
    return dict(buf=b, hulls=[[(x + u, y, z) for u, y, z in disc_hull(.16, DEEP, -.5, 8)] for x in (-1., 1.)], module=None, pivot="middle between the two piles, z = 0 at deck level; heads at -0.50 under the cap beam, feet at -6.0", connections=[("deck", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, eye=2.6, fill=.95), close=dict(at=(0, 0, -1.35), az=-62, pitch=12, dist=3.0), notes="Adjusting the length: keep the origin on the 'bent' point and let the feet run into the sea bed; they reach 6 m below the quay. For deeper water put a second copy 3.5 m lower on the same axis. Do not scale Z, because weed and barnacles are placed for the tide levels. Turn copies by 180 degrees for variety. Braces do not collide.")

# ------------------------------------------------------------------ 082
@lean(0.62)
def quay_wall(seed):
    b = Buf(); L = 4.; r = np.random.default_rng(seed); coursed(b, frame((0, .05, 0), (0, -1, 0)), 0, L, HARBOR_COURSES, .72, 1.25, 821, BED, periodic=True)
    for a, c, _, _, sid in courses(L, [.30], .8, 1.3, 822, 0, -.30, True, 0.): block(b, (c - a - .009, .62, .298), ((a + c) / 2, .311, -.15), mat=LIME, seed=sid, r=.022, step=.05, amp=.004, freq=6, chips=.022, moss=.10, grime=.45)
    for a, c, _, _, sid in courses(L, [.14], .45, .75, 823, 0, -.14, True, 0.): block(b, (c - a - .010, .374, .14), ((a + c) / 2, .811, -.072), mat=LIME, seed=sid, r=.012, step=.05, amp=.004, chips=.012, moss=.2, grime=.55)
    block(b, (L - .001, .90, 3.88), (L / 2, .55, BED + 1.94), mat=GRIT, r=.004, step=.5, amp=0, seed=1, grime=.9); W = [(1., -.70), (3., -.70)]
    for x, z in W: pipe(b, (x, .20, z + .012), (x, -.035, z), .062, .046, IRON, key_seed(seed, x), 18, grime=.8); rod(b, (x, .10, z + .006), (x, .09, z + .006), .05, GRIT, 3, 12, grime=1.)
    wall_growth(b, .12, 3.88, .040, seed + 5)
    b.paint(tide()); b.paint(streaks([(x, 0, z - .03, 1.5, .10) for x, z in W]))
    return dict(buf=b, clips=tile_clips(0, L, cap=True), hulls=[box_hull(0, L, 0, 1., BED, 0)], module=(4, 0, 0), tiles=("x",), pivot="start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0)), ("water side", (2, 0, 0), (0, -1, 0)), ("land side", (2, 1, 0), (0, 1, 0))],
        view=dict(az=-122, eye=3.6, fill=1.0), close=dict(at=(1.1, 0, -.7), az=-112, pitch=10, dist=2.5), notes="Four metres high from z = -4 to 0, 0.62 m coping plus a 0.38 m paved strip. Weed, barnacles and the wet mask follow the shared tide levels. Back and base are plain core meant to be buried.")

# ------------------------------------------------------------------ 097
@lean(1)
def pier_railing(seed):
    b = Buf(); L = 2.; r = np.random.default_rng(seed); yp = .075
    for x in (.5, 1.5):
        beam(b, (x, yp, .012), (x, yp, .985), .095, .095, BLEACH, key_seed(seed, "post", x), up=(0, 1, 0), step=(.10, .04, .04), r=.010, amp=.002, chips=.009, grime=.5); block(b, (.17, .15, .012), (x, yp, .006), mat=IRON, seed=key_seed(seed, "sh", x), r=.003, step=.06, amp=.001, grime=.8)
        for s in (-1, 1):
            plate(b, [(x + s * .049, yp - .035, .01), (x + s * .049, yp + .035, .01), (x + s * .049, yp + .035, .17), (x + s * .049, yp - .035, .17)], (s, 0, 0), .008, seed=key_seed(seed, x, s), grime=.8); bolt(b, (x + s * .049, yp, .125), (s, 0, 0), .010); [bolt(b, (x + s * .068, yp + t * .052, .012), (0, 0, 1), .009) for t in (-1, 1)]
        for z in (.36, .68): [loop(b, (x + s * .0475, yp, z), .021, .005, (1, 0, 0), IRON, 5, 16, 6) for s in (-1, 1)]
    beam(b, (.002, yp, 1.0145), (L - .002, yp, 1.0145), .125, .071, BLEACH, key_seed(seed, "top"), step=(.09, .035, .03), r=.013, amp=.0022, chips=.007, bow=.003, grime=.4); beam(b, (.002, yp + .001, .115), (L - .002, yp + .001, .115), .034, .15, BLEACH, key_seed(seed, "toe"), step=(.12, .03, .04), r=.006, amp=.002, chips=.008, bow=.0, grime=.6)
    nails(b, [(x + s * .025, yp + t * .02, 1.049) for x in (.5, 1.5) for s, t in ((-1, -1), (1, 1))], seed=seed)
    xs = np.linspace(-.1, L + .1, 45)
    for z in (.36, .68): tube(b, np.stack([xs, 0 * xs + yp, z - .028 * np.sin(np.pi * (xs - .5)) ** 2], 1), .0135, ROPE, 9, key_seed("rope", z), caps=False, grime=.5)
    b.paint(lambda V, C: C + np.stack([0 * V[:, 0], .25 * sstep(.2, .0, V[:, 2]) * (V[:, 1] < yp), .25 * sstep(.25, 0, V[:, 2]), 0 * V[:, 0]], 1))
    return dict(buf=b, clips=tile_clips(0, L, cap=True), hulls=[box_hull(0, L, .012, .138, 0, 1.05)], module=(2, 0, 0), tiles=("x",), pivot="start of the run on the deck edge: y = 0 is the edge, the rail stands inside it on +Y, z = 0 at the walking surface", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0)), ("deck edge", (1, 0, 0), (0, 1, 0))],
        view=dict(az=-125, ground_z=0, fill=.85), close=dict(at=(.5, .07, .55), az=-120, pitch=14, dist=1.5), notes="Rail top 1.05 m, posts at 0.5 and 1.5 m so spacing stays 1 m along a chain; two rope runs and a toe board. Posts land 0.1 m from 0081's end joists, on plank, so they are fixed through the shoe plate. Rope ends are cut flat at the module border: finish a free end against a post or wall.")

# ------------------------------------------------------------------ 086
@lean(0.6)
def gangway(seed):
    b = Buf(); r = np.random.default_rng(seed); X1, drop = 11.1, 1.05; L = math.hypot(X1, drop); a = math.atan2(drop, X1); g = Buf(); nb = 8; ps = [.16 + k * (L - .32) / nb for k in range(nb + 1)]; yp = .705
    n = int(round((L - .08) / .158)); w = (L - .08) / n
    for k in range(n): block(g, (1.19, w - r.uniform(.006, .012), .036), (.08 + w * (k + .5), r.uniform(-.003, .003), -.018 + r.uniform(-.002, .002)), rot("z", math.pi / 2) @ rot("x", r.uniform(-.015, .015)), BLEACH, key_seed(seed, "pk", k), r=.005, step=(.24, .08, .04), amp=.0018, freq=13, chips=.006, bow=.004, grime=.5)
    nails(g, [(.08 + w * (k + .5) + s * w * .25, t * .555, -.0005) for k in range(n) for s in (-1, 1) for t in (-1, 1)], seed=seed)
    for k in range(int((L - .4) / .42)): block(g, (1.10, .036, .024), (.32 + k * .42, 0, .011), rot("z", math.pi / 2), TIMBER, key_seed(seed, "bt", k), r=.005, step=(.2, .02, .02), amp=.001, chips=.005, grime=.7)
    for s in (-1, 1):
        for q0, q1, k in ((.05, L * .36, 0), (L * .36, L * .70, 1), (L * .70, L, 2)): beam(g, (q0 + .002, s * .635, -.02), (q1 - .002, s * .635, -.02), .07, .20, TIMBER, key_seed(seed, "st", s, k), step=(.16, .04, .05), r=.008, amp=.002, chips=.010, grime=.55); beam(g, (q0 + .002, s * yp, 1.0175), (q1 - .002, s * yp, 1.0175), .10, .065, BLEACH, key_seed(seed, "tr", s, k), step=(.14, .035, .03), r=.013, amp=.002, chips=.006, grime=.4)
        for q in (L * .36, L * .70): lobox(g, (.44, .008, .13), (q, s * .675, -.02), X3, IRON, 4, .0005, .8); [bolt(g, (q + e, s * .679, -.02), (0, s, 0), .011) for e in (-.17, -.06, .06, .17)]; lobox(g, (.30, .07, .006), (q, s * yp, .982), X3, IRON, 5, .0004, .7)
        beam(g, (.08, s * .580, -.057), (L, s * .580, -.057), .04, .042, TIMBER, key_seed(seed, "cl", s), r=.004, step=(.3, .03, .03), amp=.001, grime=.8); beam(g, (ps[0], s * .652, .54), (ps[-1], s * .652, .54), .035, .09, BLEACH, key_seed(seed, "mr", s), step=(.16, .03, .04), r=.006, amp=.002, chips=.006, grime=.45)
        for k, x in enumerate(ps):
            beam(g, (x, s * yp, -.13), (x, s * yp, .986), .07, .08, TIMBER, key_seed(seed, "po", s, k), up=(0, 1, 0), step=(.14, .04, .04), r=.008, amp=.002, chips=.007, grime=.5); [bolt(g, (x, s * (yp + .036), z), (0, s, 0), .012) for z in (.02, -.07)]; bolt(g, (x, s * .6345, .54), (0, -s, 0), .009)
        for k in range(nb):
            lo, hi = (ps[k + 1], ps[k]) if k < nb / 2 else (ps[k], ps[k + 1]); rod(g, (hi, s * yp, .965), (lo, s * yp, .10), .008, IRON, key_seed(seed, "rd", s, k), 8, grime=.6); m = (lo + hi) / 2; d = unit((lo - hi, 0, -.865)); c = np.array([m, s * yp, .5325]); rod(g, c - d * .07, c + d * .07, .015, IRON, 6, 6, grime=.8)
    for k, x in enumerate(ps[1:-1]): beam(g, (x, -.745, -.105), (x, .745, -.105), .08, .066, TIMBER, key_seed(seed, "cb", k), r=.007, step=(.16, .04, .04), amp=.002, grime=.7)
    for x in (.12, L - .10): beam(g, (x, -.60, -.085), (x, .60, -.085), .09, .09, TIMBER, key_seed(seed, "eb", x), r=.007, step=(.16, .04, .04), amp=.002, grime=.7)
    b.merge(g.xform(rot("y", a))); wx = X1 - .22; rod(b, (wx, -.83, -1.105), (wx, .83, -1.105), .016, IRON, 7, 10)
    for s in (-1, 1):
        lathe(b, [(0, -.028), (.030, -.028), (.034, -.012), (.070, -.010), (.074, -.026), (.090, -.026), (.095, -.018), (.095, .018), (.090, .026), (.074, .026), (.070, .010), (.034, .012), (.030, .028), (0, .028)], (wx, s * .79, -1.105), (0, 1, 0), 26, IRON, 8, closed=False, grime=.6); rod(b, (wx, s * .826, -1.105), (wx, s * .845, -1.105), .026, IRON, 3, 6); plate(b, [(wx - .10, s * .6715, -1.16), (wx + .10, s * .6715, -1.16), (wx + .10, s * .6715, -.96), (wx - .10, s * .6715, -.96)], (0, s, 0), .008, seed=3, grime=.8)
    pipe(b, (.045, -.60, -.045), (.045, .60, -.045), .034, .016, IRON, 9, 16, grime=.7); rod(b, (.045, -.70, -.045), (.045, .70, -.045), .0155, IRON, 10, 10); [pipe(b, (.045, s * .605, -.045), (.045, s * .675, -.045), .040, .0156, IRON, 11, 16, grime=.8) for s in (-1, 1)]
    lobox(b, (.010, 1.40, .15), (.005, 0, -.105), X3, IRON, 12, .0005, .8); [bolt(b, (.010, y, -.145), (1, 0, 0), .012) for y in (-.6, -.3, 0, .3, .6)]; block(b, (.34, 1.16, .008), (.05, 0, .0065), rot("y", a * .5), IRON, 13, r=.002, step=.05, amp=.0006, grime=.5); [block(b, (.012, 1.06, .004), (.05 + x, 0, .012 - x * .03), rot("y", a * .5), IRON, 14, r=.0012, step=.2, amp=0, grime=.2) for x in (-.12, -.06, 0, .06, .12)]
    sl = math.atan2(.15, .9); Ra = rot("y", sl); c = np.array([X1 + .45, 0, -1.125]); Q = lambda x, z: c + Ra @ np.array([x, 0, z]); block(b, (.905, 1.16, .012), Q(0, -.004), Ra, IRON, 15, r=.003, step=.05, amp=.0008, grime=.5); [block(b, (.016, 1.06, .008), Q(x, .004), Ra, IRON, 16, r=.002, step=.2, amp=0, grime=.2) for x in np.arange(-.38, .40, .10)]; pipe(b, (X1 + .004, -.56, -1.066), (X1 + .004, .56, -1.066), .017, .006, IRON, 17, 12, grime=.7)
    b.paint(lambda V, C: C + np.stack([.25 * sstep(X1 * .6, X1, V[:, 0]), .30 * sstep(X1 * .55, X1, V[:, 0]) * (V[:, 2] < -.6), .2 * sstep(X1 * .5, X1, V[:, 0]), 0 * V[:, 0]], 1))
    P = lambda s, y, z: tuple(np.array([s * math.cos(a) + z * math.sin(a), y, -s * math.sin(a) + z * math.cos(a)])); hulls = [[P(s, y, z) for s in (0, L) for y in (-.67, .67) for z in (-.12, 0)]] + [[P(s, y * q, z) for s in (.1, L - .1) for q in (.64, .755) for z in (-.12, 1.05)] for y in (-1, 1)] + [[(X1, y, z) for y in (-.58, .58) for z in (-1.05, -1.11)] + [(12., y, z) for y in (-.58, .58) for z in (-1.19, -1.2)]]
    return dict(buf=b, hulls=hulls, module=(12, 0, -1.2), tiles=(), pivot="hinge line at the shore end: x = 0 on the wharf or quay edge, z = 0 walking surface; the ramp runs along +X", connections=[("shore", (0, 0, 0), (-1, 0, 0)), ("float", (12, 0, -1.2), (1, 0, 0))], view=dict(az=-72, eye=2.4, ground_z=-1.2, fill=.84), close=dict(at=(.5, -.3, .1), az=-140, pitch=28, dist=2.4),
        notes="Posed for mean water: 1:10.6, falling 1.2 m over 12 m; the 0.9 m apron is 1:6. Turning the main ramp about its hinge gives 1:6 at low water (float deck 2.0 m below the wharf) and about 1:24 at high water. Clear width 1.27 m between mid rails, handrail 1.05 m. One static mesh: apron and wheels do not articulate separately.")

# ------------------------------------------------------------------ 087
@lean(0.55)
def service_stair(seed):
    b = Buf(); r = np.random.default_rng(seed); W, x0, T, H, XE = 1.40, .54, .28, .175, 4.; xr = [x0 + T * k for k in range(8)]; x7 = xr[-1]; land = -1.4; cw = .26; rake = lambda x: float(np.interp(x, [0, x0, x7, XE], [.10, .10, land + .10 + .06, land + .16])); ct = .13
    lim = lambda x: (rake(x) - ct) if x < x7 else land - .18
    def clip(p):
        x = poly_centroid(p)[0]
        if x < x0: return clip_poly(p, (0, 1.), .10 - ct)
        if x >= x7: return clip_poly(p, (0, 1.), land - .18)
        sl = (rake(x7 - 1e-6) - rake(x0)) / (x7 - x0); return clip_poly(p, (-sl, 1.), rake(x0) - ct - sl * x0)
    st = []
    for q0, q1, z0, z1, i in courses(XE, HARBOR_COURSES + [.30], .55, 1.0, 871, 0, BED, False, 0.):
        cut = [c for c in (x0, x7) if q0 + .02 < c < q1 - .02 and z1 > lim(q1 - .01) - .05]; e = [q0] + cut + [q1]; st += [(p, q, z0, z1, i + k) for k, (p, q) in enumerate(zip(e[:-1], e[1:]))]
    wall_face(b, frame((0, -W, 0), (0, -1, 0)), st, clip=clip, depth=.32, rr=.022, dome=.016, spacing=.045, amp=.007, chips=.018, moss=.12, min_area=.006)
    coursed(b, frame((0, 0, 0), (-1, 0, 0)), 0, W - .02, HARBOR_COURSES, .5, .8, 872, BED, us=1); coursed(b, frame((XE, 0, 0), (1, 0, 0)), -W + .02, W - .02, HARBOR_COURSES[:5], .5, .8, 873, BED, us=1, clip=lambda p: clip_poly(p, (0, 1.), land - .18))
    core = [np.array([(.05, BED), (XE - .05, BED), (XE - .05, land - .12), (.05, land - .12)]), np.array([(.05, land - .13), (x7 - .02, land - .13), (x0 - .02, -.16), (.05, -.16)])]; [prism(b, p, frame((0, -W + .06, 0), (0, -1, 0)), W - .06, GRIT, 3, grime=.95, wet=.4) for p in core]
    y0, y1 = -W + cw - .03, -.004; ym, wd = (y0 + y1) / 2, y1 - y0
    for k in range(7):                                                         # worn treads, one stone each, tailed under the next
        g = Buf(); z = -H * (k + 1); block(g, (wd, T + .06, H + .05), (xr[k] + T / 2 - .012, ym, z - (H + .05) / 2), rot("z", math.pi / 2), LIME, key_seed(seed, "t", k), r=.013, step=.04, amp=.003, freq=7, chips=.013, grime=.5); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .014 * np.exp(-((V[:, 1] - ym) / .33) ** 2) * sstep(z - .05, z, V[:, 2]) * sstep(xr[k] + .05, xr[k] + T, V[:, 0])]))
    block(b, (wd, x0 + .02, .22), (x0 / 2 + .004, ym, -.11), rot("z", math.pi / 2), LIME, key_seed(seed, "top"), r=.015, step=.05, amp=.003, chips=.014, grime=.45)
    x = x7
    for k, l in enumerate(split_len(XE - x7, .42, .62, r)): block(b, (W - .004, l - .007, .18), (x + l / 2, -W / 2 - .002, land - .09), rot("z", math.pi / 2), LIME, key_seed(seed, "l", k), r=.016, step=.05, amp=.004, chips=.018, grime=.5); x += l
    yc = -W + cw / 2 - .012; ledge(b, (0.004, yc, .10), (x0 + .03, yc, .10), cw + .03, ct, key_seed(seed, "c0"), .4, .7); ledge(b, (x0 + .03, yc, .10), (x7 - .01, yc, rake(x7 - 1e-6)), cw + .03, ct, key_seed(seed, "c1"), .55, .85); block(b, (.24, cw + .06, .34), (x7 + .06, yc, land + .17), mat=LIME, seed=key_seed(seed, "nw"), r=.02, step=.045, amp=.004, chips=.018, grime=.5)
    P = [(.06, .10), (x0 + .02, .10), (1.18, rake(1.18)), (1.82, rake(1.82)), (x7 + .04, land + .34)]; top = lambda x: float(np.interp(x, [0, x0, x7], [1.0, 1.0, land + H + 1.0]))
    for x, z in P:
        zt = top(x); rod(b, (x, yc, z - .03), (x, yc, zt), .015, IRON, key_seed(seed, "rp", x), 10); lathe(b, [(0, 0), (.045, 0), (.045, .010), (.024, .018), (.017, .040), (0, .040)], (x, yc, z - .003 if x != P[2][0] and x != P[3][0] else z - .012), (0, 0, 1), 14, IRON, 5, closed=False, grime=.8); lathe(b, [(0, -.028), (.018, -.022), (.027, 0), (.018, .022), (0, .028)], (x, yc, zt), (0, 0, 1), 12, IRON, 6, closed=False)
    xs = np.r_[np.linspace(.0, x0, 5), np.linspace(x0 + .15, x7 + .04, 13)]; R = [(x, yc, top(x)) for x in xs]; e = R[-1]; tube(b, [(-.02, yc, .93), (-.035, yc, .97)] + R + [(e[0] + .07, yc, e[2] - .06), (e[0] + .10, yc, e[2] - .13), (e[0] + .08, yc, e[2] - .19), (e[0] + .03, yc, e[2] - .20)], .019, IRON, 12, seed + 3, grime=.35); tube(b, [(x, yc, top(x) - .46) for x in np.r_[np.linspace(.06, x0, 5), np.linspace(x0 + .15, x7 + .04, 11)]], .011, IRON, 8, seed + 4, grime=.6)
    for x in (2.95, 3.75):                                                    # rubbing timbers for boats coming alongside
        beam(b, (x, -W - .072, -3.3), (x, -W - .072, land + .02), .16, .13, TIMBER, key_seed(seed, "fd", x), up=(0, 1, 0), step=(.12, .05, .05), r=.018, amp=.004, chips=.014, grime=.7); [bolt(b, (x, -W - .137, z), (0, -1, 0), .017) for z in (-1.7, -2.5, -3.1)]
    eye = (3.35, -W - .02, -1.78); lathe(b, [(0, 0), (.055, 0), (.055, .012), (.020, .020), (0, .020)], (3.35, -W + .012, -1.78), (0, -1, 0), 14, IRON, 7, closed=False, grime=.9); loop(b, (3.35, -W - .040, -1.78), .026, .010, (1, 0, 0), IRON, 8, 18, 8); loop(b, (3.35, -W - .052, -1.885), .085, .011, (0, 1, .10), IRON, 9, 30, 8)
    wall_growth(b, .1, 3.9, -W - .006, seed + 5, 46, 28, lim)
    b.paint(tide()); b.paint(streaks([(3.35, -W, -1.9, .7, .07)] + [(x, -W, z, .5, .04) for x in (.06, .56) for z in (.05,)]))
    hulls = [box_hull(0, x0, -W, 0, BED, 0), [(x, y, z) for y in (-W, 0) for x, z in ((x0, 0), (x7 + T, land), (x7 + T, BED), (x0, BED))], box_hull(x7 + T, XE, -W, 0, BED, land), [(x, y, z) for y in (-W, -W + cw) for x, z in ((0, -.1), (0, 1.0), (x0, 1.0), (x0, -.1))], [(x, y, z) for y in (-W, -W + cw) for x, z in ((x0, -.2), (x0, 1.0), (x7 + .15, top(x7)), (x7 + .15, land))]]
    return dict(buf=b, hulls=hulls, module=(4, 0, 0), tiles=(), pivot="x = 0 start of the flight, y = 0 against the quay face, z = 0 quay level; treads fall along +X", connections=[("quay", (2, 0, 0), (0, 1, 0)), ("top side", (0, -.7, 0), (-1, 0, 0)), ("boat landing", (3.25, -1.4, -1.4), (0, -1, 0))], view=dict(az=-62, eye=3.6, fill=1.05), close=dict(at=(1.5, -.8, -.6), az=-50, pitch=34, dist=2.6),
        notes="Eight risers of 0.175 m, treads 0.28 m, 1.14 m between quay and cheek. Landing 1.5 m long at -1.40: 0.2 m above mean water, 0.5 m under at high water. The +Y side is open core and must stand against a quay wall. Walk collision is a 32 degree ramp.")

# ------------------------------------------------------------------ 088
def cask(b, c, R, L, seed, axis=(1, 0, 0), n=22, moss=0., mat=TIMBER):
    """Coopered float: bulged staves with grooves, inset heads, six iron hoops."""
    B = basis(axis); pr = lambda t: R * (.86 + .14 * np.sqrt(np.clip(1 - (2 * t - 1) ** 2, 0, 1)) ** 1.2); ts = np.linspace(0, 1, 13); prof = [(0, .035), (pr(0) - .028, .035), (pr(0) - .022, 0)] + [(pr(t), t * L) for t in ts] + [(pr(0) - .022, L), (pr(0) - .028, L - .035), (0, L - .035)]
    g = lambda th, rr: rr - .006 * (np.abs((th * n / (2 * np.pi)) % 1 - .5) > .42) * (rr > R * .84); O = np.asarray(c, float) - B[:, 2] * L / 2; lathe(b, prof, O, axis, n * 3, mat, seed, closed=False, rfn=g, grime=.7, moss=moss, along=True)
    for t in (.05, .20, .34, .66, .80, .95): w = .038; r0, r1 = float(pr(t - w / 2 / L)) , float(pr(t + w / 2 / L)); lathe(b, [(r0 - .004, t * L - w / 2), (r0 + .005, t * L - w / 2), (r1 + .005, t * L + w / 2), (r1 - .004, t * L + w / 2)], O, axis, 40, IRON, key_seed(seed, t), grime=.8)

@lean(0.6)
def pontoon(seed):
    b = Buf(); r = np.random.default_rng(seed); D = .40; X, Y = 2., 1.5
    n = 25; w = 2 * X / n; jy = (-1.36, -.70, 0, .70, 1.36)
    for k in range(n): xc, wd = -X + w * (k + .5), w - r.uniform(.011, .019); block(b, (2 * Y - r.uniform(.0, .02), wd, .046), (xc, r.uniform(-.006, .006), D - .023 + r.uniform(-.004, .001)), rot("z", math.pi / 2) @ rot("x", r.uniform(-.014, .014)), BLEACH, key_seed(seed, "pk", k), r=.007, step=(.13, .04, .03), amp=.002, freq=12, chips=.008, bow=.005, grime=r.uniform(.25, .8)); edge_dirt(b, 0, xc, wd)
    nails(b, [(-X + w * (k + .5) + s * w * .26, y, D - .001) for k in range(n) for y in jy for s in (-1, 1)], seed=seed)
    for y in jy: beam(b, (-X + .01, y, .295), (X - .01, y, .295), .12, .118, TIMBER, key_seed(seed, "fr", y), step=(.14, .05, .05), r=.010, amp=.003, chips=.010, grime=.65)
    for y in (-1.03, 1.03):
        for i, x in enumerate((-1.47, -.49, .49, 1.47)):
            cask(b, (x, y, -.065), .30, .90, key_seed(seed, "ck", x, y), moss=.1)
            for dx in (-.26, .26):                                              # iron saddle straps hang each cask from the two frame timbers
                a = np.linspace(math.radians(-28), math.radians(208), 22) + math.pi; tube(b, np.vstack([[(x + dx, y + .285, .27)], np.stack([0 * a + x + dx, y - .312 * np.cos(a + math.pi) * 1., -.065 + .312 * np.sin(a)], 1)[:0], [(x + dx, y + .312 * math.cos(t), -.065 + .312 * math.sin(t)) for t in np.linspace(math.radians(22), math.radians(-202), 22)], [(x + dx, y - .285, .27)]]), .011, IRON, 7, key_seed(seed, "sp", x, dx), grime=.9)
    for x in (-X + .02, -.98, 0, .98, X - .02): beam(b, (x if abs(x) < 1.9 else math.copysign(X - .07, x), -Y + .02, .185), (x if abs(x) < 1.9 else math.copysign(X - .07, x), Y - .02, .185), .10, .10, TIMBER, key_seed(seed, "cb", x), step=(.14, .05, .05), r=.010, amp=.003, chips=.010, grime=.75)
    for s in (-1, 1):
        beam(b, (-X, s * (Y + .035), .30), (X, s * (Y + .035), .30), .07, .20, TIMBER, key_seed(seed, "rb", s), step=(.13, .04, .05), r=.016, amp=.003, chips=.014, grime=.55); [bolt(b, (x, s * (Y + .07), .30), (0, s, 0), .014) for x in (-1.8, -.9, 0, .9, 1.8)]
        xs = np.linspace(-1.85, 1.85, 61); tube(b, np.stack([xs, 0 * xs + s * (Y + .098), .225 - .10 * np.abs(np.sin(np.pi * (xs + 1.85) / .925))], 1), .030, ROPE, 10, key_seed(seed, "fend", s), wet=.5, grime=.7, moss=.15)
        for x in np.arange(-1.85, 1.86, .925): tube(b, [(x, s * (Y + .045), .345), (x, s * (Y + .115), .335), (x, s * (Y + .138), .235), (x, s * (Y + .105), .175), (x, s * (Y + .05), .180)], .009, ROPE, 6, key_seed(seed, "tie", s, x))
    for x, y in ((-1.62, -1.24), (1.62, -1.24), (-1.62, 1.24), (1.62, 1.24)): cleat(b, (x, y, D), 0, key_seed(seed, "cl", x, y))
    for s, y in ((1, Y),):                                                       # guide collars ride up and down two mooring posts
        for x in (-1.35, 1.35): yy = y + .07 + .24; loop(b, (x, yy, .30), .225, .017, (0, 0, 1), IRON, key_seed(seed, "gd", x), 36, 9); [rod(b, (x + e, y + .06, .30), (x + e * .75, yy - .205, .30), .014, IRON, 4, 8) for e in (-.10, .10)]; lobox(b, (.32, .010, .14), (x, y + .075, .30), X3, IRON, 5, .0005, .8); [bolt(b, (x + e, y + .080, .30), (0, 1, 0), .012) for e in (-.14, .14)]
    b.paint(tide(off=MEAN - .28)); b.paint(lambda V, C: np.c_[np.maximum(C[:, 0] * (V[:, 2] < .16), .0), C[:, 1] * (V[:, 2] < .10), C[:, 2:]])
    rg = np.random.default_rng(seed + 3); q, N = [], []
    for y in (-1.03, 1.03):
        for x in (-1.47, -.49, .49, 1.47):
            for _ in range(12): t = math.radians(rg.choice([rg.uniform(165, 215), rg.uniform(-35, 15)])); q.append((x + rg.uniform(-.38, .38), y + .295 * math.cos(t), -.065 + .295 * math.sin(t))); N.append((0, math.cos(t), math.sin(t)))
    q, N = np.repeat(q, 5, 0) + rg.normal(0, .018, (len(q) * 5, 3)) * (1, 0, 0), np.repeat(N, 5, 0); fronds(b, q, N, .20, .024, seed + 4)
    return dict(buf=b, hulls=[box_hull(-X, X, -Y - .07, Y + .07, .13, D), box_hull(-1.95, 1.95, -1.33, -.73, -.365, .235), box_hull(-1.95, 1.95, .73, 1.33, -.365, .235)], module=(4, 3, 0), tiles=(), pivot="centre of the float, z = 0 at the WATERLINE (place at -1.6 for mean water); deck at +0.40", connections=[("gangway", (-.70, 0, .40), (-1, 0, 0)), ("x-", (-2, 0, .40), (-1, 0, 0)), ("x+", (2, 0, .40), (1, 0, 0)), ("berth", (0, -1.57, .40), (0, -1, 0)), ("guide post 1", (-1.35, 1.81, 0), (0, 0, 1)), ("guide post 2", (1.35, 1.81, 0), (0, 0, 1))], view=dict(az=-118, eye=1.9, fill=.80), close=dict(at=(-1.3, -1.5, .2), az=-115, pitch=16, dist=2.0),
        notes="Deck 4 x 3 m, 0.40 m above water, on eight strapped casks. Rough buoyancy check: about 1.0 t displaced at this draught against roughly 0.75 t of timber and iron. The two collars (0.45 m) take 0083 mooring posts and let the float follow the tide.")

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

def rail_run(b, p0, p1, seed, posts, h=1.05, rope=True, mids=(.36, .68), foot=0., toe=False):
    """Railing in the 0097 pattern along any line, level or raking. p0-p1 = walking level on the rail's centre line, posts = fractions."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); at = lambda t: p0 + (p1 - p0) * t; d = p1 - p0; L = np.linalg.norm(d); e = d / L; side = unit((d[0], d[1], 0)); Z = np.array([0, 0, 1.])
    for i, t in enumerate(posts): beam(b, at(t) - Z * foot, at(t) + Z * (h - .060), .090, .090, BLEACH, key_seed(seed, "p", i), up=side, step=(.12, .04, .04), r=.010, amp=.002, chips=.009, grime=.5)
    beam(b, at(0) + Z * (h - .0355), at(1) + Z * (h - .0355), .115, .071, BLEACH, key_seed(seed, "t"), step=(.12, .035, .03), r=.013, amp=.002, chips=.007, bow=.002, grime=.4)
    if toe: beam(b, at(0) + Z * .09, at(1) + Z * .09, .030, .14, BLEACH, key_seed(seed, "toe"), step=(.16, .03, .04), r=.006, amp=.002, chips=.007, grime=.6)
    for z in mids:
        if rope:
            t = np.linspace(posts[0], posts[-1], int(L / .07) + 2); q = np.array(posts); j = np.clip(np.searchsorted(q, t, "right") - 1, 0, len(q) - 2); f = (t - q[j]) / (q[j + 1] - q[j]); sag = .11 * (q[j + 1] - q[j]) * L * f * (1 - f); tube(b, np.array([at(a) + Z * (z - s) for a, s in zip(t, sag)]), .0135, ROPE, 8, key_seed(seed, z), grime=.5)
        else: beam(b, at(posts[0]) + Z * z, at(posts[-1]) + Z * z, .034, .085, BLEACH, key_seed(seed, z), step=(.16, .03, .04), r=.006, amp=.002, chips=.006, grime=.5)
    q = np.cross(Z, side) * .055; return [tuple(p + q * s + Z * z) for p in (p0, p1) for s in (-1, 1) for z in (0, h)]

# ------------------------------------------------------------------ 083
@lean(1)
def mooring_post(seed):
    b = Buf(); turned(b, [(0, DEEP), (.192, DEEP), (.188, -4.), (.184, -2.6), (.177, -1.2), (.171, .12), (.158, .30), (.153, .42), (.157, .56), (.168, .70), (.169, .85), (0, .85)], seed, n=72, checks=11, dens=.13, amp=.010, grime=.9)
    lathe(b, [(0, .835), (.182, .835), (.186, .845), (.187, .892), (.178, .905), (.060, .962), (.020, .972), (0, .974)], n=36, mat=COPPER, seed=seed + 1, closed=False, grime=.35); nails(b, [(.187 * math.cos(a), .187 * math.sin(a), .866) for a in np.arange(12) * math.pi / 6], [(math.cos(a), math.sin(a), 0) for a in np.arange(12) * math.pi / 6], .007, seed, COPPER)
    band(b, .172, .715, .765, .008, seed + 2); band(b, .180, -.42, -.36, .008, seed + 3)
    a = np.linspace(0, 2 * math.pi * 3.6, 120); rr = np.interp(.335 + a / 6.283 * .038, [.30, .42, .56], [.158, .153, .157]) + .019; H = np.stack([rr * np.cos(a - 1.9), rr * np.sin(a - 1.9), .335 + a / 6.283 * .038], 1); e = H[-1]; o = np.array([e[0], e[1], 0]) / np.hypot(e[0], e[1]); t = np.array([-o[1], o[0], 0])
    tail = [e + t * .07 + o * .012 + (0, 0, -.004), e + t * .13 + o * .022 + (0, 0, -.045), e + t * .150 + o * .022 + (0, 0, -.13)] + [np.array([*(e + t * .15 + o * (.022 + .010 * math.sin(q * 4)))[:2], e[2] - .13 - q]) for q in np.linspace(.08, .86, 11)]; tube(b, np.vstack([H, tail]), .018, ROPE, 10, seed + 4, grime=.55)
    end = tail[-1]; [tube(b, [end, end + (.010 * math.cos(q), .010 * math.sin(q), -.05), end + (.026 * math.cos(q), .026 * math.sin(q), -.12)], .0055, ROPE, 5, key_seed(seed, "fr", q)) for q in (0, 2.1, 4.2)]; tube(b, [end + (.0195 * math.cos(q), .0195 * math.sin(q), .012) for q in np.arange(10) * .628], .005, ROPE, 5, 3, closed=True)
    pile_growth(b, (0, 0, DEEP), (0, 0, .85), .172, seed + 5, n=30, nb=170); b.paint(tide()); b.paint(streaks([(.18 * math.cos(q), .18 * math.sin(q), z, .55, .05) for q in (-2.4, -1.2, .3, 2.) for z in (.71, -.42)]))
    return dict(buf=b, hulls=[disc_hull(.19, DEEP, .97)], module=None, pivot="post axis, z = 0 at quay level: head at +0.97, foot at -6.0 (let it run into the sea bed)", connections=[("guide collar", (0, 0, 0), (0, 0, -1))], view=dict(az=-60, eye=2.0, ground_z=BED, fill=.92, target_z=-1.45), close=dict(at=(0, 0, .52), az=-62, pitch=14, dist=1.5), notes="Driven pile 0.34 m across with a copper weather cap, worn rope waist and one old line. Fits the 0.45 m guide collars of the 0088 pontoon.")

# ------------------------------------------------------------------ 084
@lean(1)
def mooring_ring(seed):
    b = Buf(); block(b, (.56, .235, .80), (0, .0825, -.15), mat=LIME, seed=seed, r=.022, step=.032, amp=.005, freq=6, chips=.018, moss=.10, grime=.5); yp = -.062
    p = np.array([(.15, -.12), (.15, .12), (.093, .19), (-.093, .19), (-.15, .12), (-.15, -.12), (-.093, -.19), (.093, -.19)]); fr = frame((0, yp, -.03), (0, -1, 0)); prism(b, p, fr, .030, IRON, seed + 1, grime=.6); prism(b, p * .86, (fr[0] + (0, -.006, 0), fr[1]), .008, IRON, seed + 2, grime=.4)
    hd = np.array([(.048 * math.cos(q), .048 * math.sin(q) - .125) for q in np.linspace(0, math.pi, 13)]); prism(b, hd, (fr[0] + (0, -.013, 0), fr[1]), .010, IRON, 3, grime=.25); lobox(b, (.20, .006, .009), (0, yp - .009, -.163), X3, IRON, 4, .0002, .3)
    for q in np.linspace(.35, math.pi - .35, 5): c, s = math.cos(q), math.sin(q); lobox(b, (.030, .006, .008), (.071 * c, yp - .009, -.155 + .071 * s), np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]]), IRON, 5, .0002, .3)
    [bolt(b, (sx * .112, yp - .006, -.03 + sz * .100), (0, -1, 0), .015, key_seed(sx, sz)) for sx in (-1, 1) for sz in (-1, 1)]
    ez = .035; lathe(b, [(0, 0), (.046, 0), (.044, .012), (.030, .020), (0, .022)], (0, yp - .004, ez), (0, -1, 0), 20, IRON, 6, closed=False, grime=.6); loop(b, (0, yp - .058, ez), .045, .0155, (1, 0, 0), IRON, 7, 30, 12, grime=.6); yr = yp - .058; zr = ez - .045 + .0155 + .0145
    loop(b, (0, yr, zr - .125), .125, .0145, (0, 1, 0), IRON, 8, 48, 12, grime=.55); zt = zr - .25 - .0145
    chain(b, [(0, yr, zt + .022), (0, yr, zt - .20)], .0075, 9); loop(b, (0, yr, zt - .235), .040, .009, (0, 1, 0), IRON, 10, 24, 8)
    b.paint(streaks([(0, yp, -.22, .36, .10), (-.11, -.03, -.17, .30, .03), (.11, -.03, -.17, .30, .03)])); b.paint(lambda V, C: C + np.stack([.15 * sstep(-.2, -.55, V[:, 2]), .4 * sstep(-.3, -.6, V[:, 2]) * (V[:, 1] > -.05), 0 * V[:, 0], 0 * V[:, 0]], 1))
    return dict(buf=b, hulls=[box_hull(-.28, .28, -.035, .2, -.55, .25)], module=None, pivot="wall plane y = 0, water on -Y, z = 0 about the eye of the ring", connections=[("wall", (0, 0, 0), (0, 1, 0))], lod="Nanite on, or plain mesh with 2 auto LODs", view=dict(az=-68, eye=.75, ground_z=-.553, fill=.50, target_z=-.15), close=dict(at=(0, -.06, -.09), az=-66, pitch=12, dist=.95), notes="Ring stone (0.56 x 0.80 m) stands 35 mm proud of the wall and beds 0.20 m into it, so it can be pushed into quay wall 0082 or any flat wall. Ring 0.28 m outside, 29 mm bar. Useful heights on the quay: pivot at z = -0.4 and -1.3.")

# ------------------------------------------------------------------ 085
@lean(1)
def timber_bollard(seed):
    b = Buf(); turned(b, [(0, -.03), (.166, -.03), (.166, .10), (.152, .20), (.141, .32), (.139, .40), (.146, .47), (.170, .535), (.194, .575), (.200, .62), (.193, .675), (.160, .712), (.090, .735), (0, .738)], seed, n=72, checks=8, dens=.035, amp=.005, depth=.016, grime=.95, spline=True)
    lathe(b, [(.160, 0), (.288, 0), (.293, .008), (.290, .026), (.282, .032), (.222, .040), (.192, .058), (.184, .108), (.178, .114), (.160, .114)], n=48, seed=seed + 1, grime=.6); [bolt(b, (.252 * math.cos(q), .252 * math.sin(q), .035), (0, 0, 1), .019, 3) for q in np.arange(8) * math.pi / 4 + .39]
    for q in np.arange(4) * math.pi / 2 + .78: c, s = math.cos(q), math.sin(q); prism(b, np.array([(.176, .034), (.236, .034), (.186, .098), (.176, .098)]), (np.array([-s, c, 0]) * -.007, np.stack([(c, s, 0), (0, 0, 1), (s, -c, 0)], 1)), .014, IRON, 5, grime=.5)
    band(b, .197, .592, .640, .008, seed + 2); nails(b, [(.205 * math.cos(q), .205 * math.sin(q), .616) for q in np.arange(6) * math.pi / 3], [(math.cos(q), math.sin(q), 0) for q in np.arange(6) * math.pi / 3], .010, 4)
    for s in (-1, 1): lathe(b, [(0, 0), (.0165, 0), (.0165, .185), (.022, .196), (.024, .210), (.020, .224), (0, .230)], (s * .115, 0, .445), (s, 0, 0), 16, IRON, 6, closed=False, grime=.35); lathe(b, [(0, 0), (.040, 0), (.038, .010), (.022, .016), (0, .016)], (s * .138, 0, .445), (s, 0, 0), 18, IRON, 7, closed=False, grime=.7)
    b.paint(streaks([(s * .15, 0, .42, .3, .05) for s in (-1, 1)] + [(.2 * math.cos(q), .2 * math.sin(q), .59, .25, .05) for q in (-2.2, -.7, 1.4)])); b.paint(lambda V, C: C + np.stack([.25 * sstep(.05, 0, V[:, 2]), .35 * sstep(.14, .02, V[:, 2]), .2 * sstep(.2, 0, V[:, 2]), 0 * V[:, 0]], 1))
    return dict(buf=b, hulls=[disc_hull(.29, 0, .035), disc_hull(.19, .035, .74)], module=None, pivot="axis of the bollard, z = 0 on the quay or deck", lod="Nanite on, or plain mesh with 2 auto LODs", view=dict(az=-62, eye=1.2, ground_z=0, fill=.50), close=dict(at=(0, 0, .42), az=-60, pitch=20, dist=1.25), notes="0.74 m high, 0.40 m head, worn waist, cross pin 0.69 m tip to tip. On the coping keep the axis at least 0.45 m from the quay edge.")

# ------------------------------------------------------------------ 089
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

@lean(0.55)
def slipway(seed, tidal=False):
    b = Buf(); L, HW, S = 4., 2., .125; var = 5 if tidal else 0; kw = .30; n = 8; w = L / n; g = Buf()
    for k in range(n):
        y = -HW + kw
        for j, l in enumerate(split_len(2 * (HW - kw), .50, .82, np.random.default_rng(key_seed(89, k, var)))):
            sd = key_seed(89, k, j, var); rr = np.random.default_rng(sd); grooved_stone(g, w * k, w, y, l, .20, sd, dz=rr.uniform(-.004, .004), wet=.1, moss=.08, grime=rr.uniform(.3, .6)); y += l
    for s in (-1, 1):
        for a, c, _, _, sid in courses(L, [.30], .75, 1.3, 892 + s, var, 0, True, 0.): block(g, (c - a - .010, kw - .006, .42), ((a + c) / 2, s * (HW - kw / 2), .12 - .21), mat=LIME, seed=sid, r=.024, step=.055, amp=.005, freq=6, chips=.020, moss=.15, grime=.5)
        us = 1 if s < 0 else -1; hs = [.32, .30, .28]; wall_face(g, frame((0, s * (HW - .03), 0), (0, s, 0)), [(min(us * a, us * c), max(us * a, us * c), p, q, i) for a, c, p, q, i in courses(L, hs, .55, .95, 894 + s, var, -1.2, True, 0.)], depth=.25, rr=.022, dome=.016, spacing=.05, amp=.007, chips=.016, moss=.15, joint=.012)
    block(g, (L - .001, 2 * HW - .40, 1.10), (L / 2, 0, -.63), mat=BASALT, r=.004, step=.25, amp=0, seed=1, grime=.9, wet=.1)
    x = 2.
    for s in (-1, 1): y = s * (HW - kw - .012); lobox(g, (.16, .012, .10), (x, y, .062), X3, IRON, 3, .0004, .8); loop(g, (x, y - s * .020, .070), .020, .008, (1, 0, 0), IRON, 4, 18, 8); loop(g, (x, y - s * .045, .030), .052, .0085, (0, 1, .55 * s), IRON, 5, 30, 8); [bolt(g, (x + e, y - s * .006, .062), (0, -s, 0), .012) for e in (-.06, .06)]
    if tidal:
        rg = np.random.default_rng(seed + 5); k = 90; c = np.repeat(np.stack([rg.uniform(.25, 3.75, k), rg.choice([-1, 1], k) * (HW + .002), rg.uniform(-.95, .05, k)], 1), 7, 0); P = c + rg.normal(0, 1, c.shape) * (.05, 0, .015); fronds(g, P, np.c_[0 * P[:, 0], np.sign(P[:, 1]), 0 * P[:, 0]], .24, .026, seed + 6)
    def paint(V, C):
        m = pnoise_xy(V[:, 0], V[:, 1], 4., 6, 896, 3, 4.); C = C.copy()
        if tidal: C[:, 0] = np.maximum(C[:, 0], .85); C[:, 1] = np.clip(C[:, 1] + .40 + .7 * m, 0, .9); C[:, 2] = np.clip(C[:, 2] + .4, 0, 1)
        else: C[:, 0] = np.clip(C[:, 0] + .12 + .3 * m, 0, 1); C[:, 1] = np.clip(C[:, 1] + .05 + .5 * m, 0, .7); C[:, 2] = np.clip(C[:, 2] + .15, 0, 1)
        return C
    g.paint(paint); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] - V[:, 0] * S])); Z = lambda x, z: z - x * S
    return dict(buf=b, clips=tile_clips(0, L, cap=True), hulls=[[(x, y, Z(x, z)) for x in (0, L) for y in (-HW + kw, HW - kw) for z in (-1.2, 0)]] + [[(x, y, Z(x, z)) for x in (0, L) for y in ys for z in (-1.2, .12)] for ys in ((-HW, -HW + kw), (HW - kw, HW))], module=(4, 0, -.5), tiles=("x",), pivot="upper end on the centre line, z = 0 at the ramp surface; the ramp falls 1:8 along +X", connections=[("upper", (0, 0, 0), (-1, 0, 0)), ("lower", (4, 0, -.5), (1, 0, 0))], view=dict(az=-38, eye=2.3, ground_z=-1.72, fill=.72), close=dict(at=(2.2, -1.0, -.22), az=-60, pitch=30, dist=2.0),
        notes=("Tidal module with its own stone layout (borders match the upper one), hanging weed, and wet and algae masks all over. Use it from the third module down (z = -1.0 and lower)." if tidal else "Upper, mostly dry copy for z = 0 to about -1.0.") + " Place the next module at (4, 0, -0.5). Five modules reach -2.5, just below low water. Clear width 3.4 m between 0.12 m curbs, cross grooves every 0.125 m.")

# ------------------------------------------------------------------ 090
@lean(0.8)
def boat_cradle(seed):
    b = Buf(); K = lambda *k: dict(seed=key_seed(seed, *k), **{**T_, "step": (.09, .045, .045), "r": .012, "chips": .012, "amp": .003})
    for s in (-1, 1):                                                         # skids with upturned noses
        beam(b, (-1.22, s * .62, .075), (1.22, s * .62, .075), .15, .15, TIMBER, **K("sk", s))
        for e in (-1, 1): beam(b, (e * 1.20, s * .62, .078), (e * 1.52, s * .62, .165), .146, .13, TIMBER, **K("nose", s, e))
        rod(b, (-.98, s * .30, .235), (.98, s * .30, .235), .011, IRON, 4, 10, grime=.7)
    for x in (-.82, .82):
        beam(b, (x, -.98, .225), (x, .98, .225), .17, .15, TIMBER, **K("bk", x)); block(b, (.40, .20, .17), (x, 0, .385), mat=TIMBER, seed=key_seed(seed, "keel", x), r=.014, step=.04, amp=.003, chips=.014, grime=.6); lobox(b, (.36, .10, .008), (x, 0, .473), X3, IRON, 5, .0004, .7)
        for s in (-1, 1): block(b, (.30, .035, .12), (x, s * .085, .50), mat=TIMBER, seed=key_seed(seed, "cheek", x, s), r=.007, step=.05, amp=.002, chips=.008, grime=.5)
        for s in (-1, 1):
            p0, p1 = np.array([x, s * .13, .46]), np.array([x, s * .92, .93]); d = unit(p1 - p0); nn = np.array([0, -s * d[2], abs(d[1])]); beam(b, p0, p1, .13, .11, TIMBER, **K("bol", x, s)); beam(b, (x, s * .84, .29), (x, s * .84, .845), .12, .11, TIMBER, **K("post", x, s)); beam(b, (x, s * .30, .30), (x, s * .50, .635), .10, .08, TIMBER, **K("st", x, s))
            hw, hh, cr = .059, .049, .026; ring = [(sx * hw + cr * math.cos(t), sy * hh + cr * math.sin(t)) for sx, sy, t0 in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)) for t in (t0 + np.array([.12, .5, .88])) * math.pi / 2]
            for q in np.linspace(.26, .80, 16): c = p0 + (p1 - p0) * q; tube(b, np.array([c + X3[0] * u + nn * v + d * .007 * math.cos(k * math.pi / 6) for k, (u, v) in enumerate(ring)]), .0140, ROPE, 7, key_seed(seed, "wr", x, s, q), closed=True, grime=.9)
            [bolt(b, (x + e * .061, s * .84, z), (e, 0, 0), .012) for e in (-1, 1) for z in (.40, .74)]
        for e in (-1, 1): lobox(b, (.012, .24, .10), (x + e * .092, e * -.62, .19), X3, IRON, 6, .0004, .8); [bolt(b, (x + e * .098, e * -.62 + q, .20), (e, 0, 0), .011) for q in (-.08, .08)]
        for s in (-1, 1): lathe(b, [(0, 0), (.024, 0), (.024, .014), (0, .014)], (x + math.copysign(.086, x), s * .30, .235), (math.copysign(1, x), 0, 0), 6, IRON, 8, closed=False, grime=.8)
    for s in (-1, 1): beam(b, (-.70, s * .80, .32), (.70, s * .80, .80), .035, .10, TIMBER, **{**K("dg", s), "r": .006}); beam(b, (-.76, s * .915, .72), (.76, s * .915, .72), .045, .11, BLEACH, **{**K("rl", s), "r": .008})
    loop(b, (1.46, 0, .235), .060, .012, (0, .25, 1), IRON, 9, 26, 8); beam(b, (1.30, -.70, .205), (1.30, .70, .205), .10, .10, TIMBER, **K("tow")); lobox(b, (.10, .07, .012), (1.375, 0, .235), X3, IRON, 10, .0004, .7); beam(b, (-1.30, -.70, .205), (-1.30, .70, .205), .10, .10, TIMBER, **K("tow2"))
    b.paint(lambda V, C: C + np.stack([.2 * sstep(.1, 0, V[:, 2]), .3 * sstep(.16, 0, V[:, 2]), .25 * sstep(.2, 0, V[:, 2]), 0 * V[:, 0]], 1))
    return dict(buf=b, hulls=[box_hull(-1.5, 1.5, s * .62 - .08, s * .62 + .08, 0, .16) for s in (-1, 1)] + [box_hull(x - .09, x + .09, -.98, .98, .15, .47) for x in (-.82, .82)] + [[(x + e, s * y, z) for e in (-.08, .08) for y, z in ((.10, .40), (.10, .52), (.95, .98), (.95, .40))] for x in (-.82, .82) for s in (-1, 1)], module=None, pivot="centre of the cradle, z = 0 under the skids; bow end and tow ring on +X", view=dict(az=-52, eye=1.6, ground_z=0, fill=.74), close=dict(at=(.82, -.45, .62), az=-50, pitch=22, dist=1.6), notes="For open boats of about 4 to 6 m: keel block 0.47 m up, bolsters at 31 degrees with rope padding. Skids slide on the 0089 slipway (outer width 1.96 m).")

# ------------------------------------------------------------------ 091
@lean(0.8)
def net_rack(seed):
    b = Buf(); X, ZP, RZ = 1.80, 1.92, 2.62; K = lambda *k: dict(seed=key_seed(seed, *k), **{**T_, "step": (.12, .05, .05)})
    for sx in (-1, 1):                                                        # trestles
        x = sx * X
        for s in (-1, 1): beam(b, (x, s * .78, .0), (x, s * .075, RZ - .12), .10, .10, TIMBER, up=(1, 0, 0), **K("leg", sx, s)); block(b, (.24, .24, .07), (x, s * .775, .005), mat=LIME, seed=key_seed(seed, "pad", sx, s), r=.014, step=.05, amp=.004, chips=.014, moss=.25, grime=.7)
        beam(b, (x, -.60, .52), (x, .60, .52), .055, .11, TIMBER, **K("tie", sx)); beam(b, (x, -.37, 1.42), (x, .37, 1.42), .055, .11, TIMBER, **K("tie2", sx)); [bolt(b, (x + sx * .050, s * (.78 - .705 * z / (RZ - .12)), z), (sx, 0, 0), .013) for s in (-1, 1) for z in (.52, 1.42)]
        beam(b, (x - sx * .055, 0, 1.38), (x - sx * .055, 0, RZ - .10), .06, .13, TIMBER, up=(0, 1, 0), **K("king", sx))
        for s in (-1, 1): beam(b, (x, s * .02, RZ - .015), (x, s * .72, RZ - .34), .07, .09, TIMBER, **K("raf", sx, s)); beam(b, (x, s * .27, 1.93), (x, s * .55, RZ - .30), .055, .06, TIMBER, **K("rs", sx, s))
        beam(b, (x - sx * .06, 0, 1.66), (x - sx * .60, 0, RZ - .13), .05, .07, TIMBER, **K("kb", sx))
    beam(b, (-X - .22, 0, RZ - .045), (X + .22, 0, RZ - .045), .06, .10, TIMBER, **K("ridge"))
    pit = math.atan2(.325, .70); W = 2 * X + .44
    for s in (-1, 1):
        for q in (.10, .30, .50, .70): beam(b, (-X - .20, s * q, RZ + .038 - q * math.tan(pit)), (X + .20, s * q, RZ + .038 - q * math.tan(pit)), .07, .022, TIMBER, up=(0, s * math.sin(pit), math.cos(pit)), **{**K("bat", s, q), "r": .004})
        shakes(b, (-X - .22, 0, RZ + .055), (1, 0, 0), (0, s * math.cos(pit), -math.sin(pit)), W, .80, key_seed(seed, "sh", s), BLEACH, expo=.155, moss=.10); x = -X - .24
        for l in split_len(W + .04, .4, .55, np.random.default_rng(3)): lobox(b, (l - .004, .16, .018), (x + l / 2, s * .062, RZ + .083), rot("x", -s * pit), TIMBER, key_seed(seed, "cap", s, x), .002, .7); x += l
    turned(b, [(0, 0), (.046, 0), (.050, .9), (.047, 2.6), (.044, 3.88), (0, 3.88)], seed + 2, n=20, checks=3, amp=.004, O=(-1.94, 0, ZP), axis=(1, 0, 0), depth=.006); [lobox(b, (.09, .16, .05), (sx * X, 0, ZP - .068), X3, TIMBER, 4, .002, .7) for sx in (-1, 1)]
    # real netting: diamond mesh hung over the pole, gathered in soft folds, cork line at both hems
    U, m = 2.9, .115; nu = int(U / m); half = 13; vs = np.arange(-half, half + 1) * m * .56; pr = .052
    def drape(u, v):
        s = np.abs(v); sg = np.sign(v); arc = pr * math.pi / 2; k = np.clip(s / arc, 0, 1) * math.pi / 2; y = np.where(s < arc, pr * np.sin(k), pr + .10 * np.clip((s - arc) / 1.4, 0, 1) ** .8 + (.055 * np.sin(u * 7.1 + sg * 1.3) + .03 * np.sin(u * 15 + sg)) * np.clip((s - arc) / .8, 0, 1)); hem = 1 + .055 * np.sin(u * 3.1 + sg) + .03 * np.sin(u * 8 + 2 * sg)
        z = np.where(s < arc, pr * np.cos(k), -(s - arc) * hem); x = u * (1 - .055 * np.clip(s / 1.4, 0, 1)) + .012 * np.sin(v * 9 + u * 4); return np.stack([x, sg * y, ZP + z], -1)
    kn = []; j = np.arange(len(vs))
    for i in range(-1, nu + 1):
        for e in (0, 1):                                                       # zigzag strands that meet their neighbours at every knot
            u = -U / 2 + (i + 1 + .4925 * np.where((j + e) % 2 == 0, 1, -1)) * m
            if u.min() < -U / 2 - .01 or u.max() > U / 2 + .01: continue
            tube(b, drape(u, vs), .0033, ROPE, 5, key_seed(seed, "st", i, e), grime=.75); kn += list(drape(u, vs))
    kn = np.array(kn); _, k = np.unique(np.round(kn / .02).astype(int), axis=0, return_index=True); P = kn[k]; o = np.array([(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]) * .0078; f = np.array([(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)]); V = (P[:, None] + o).reshape(-1, 3); F = (f[None] + np.arange(len(P))[:, None, None] * 6).reshape(-1, 3); b.add(V, F, V[F][..., [0, 2]] * 8, [0, 0, .7, .4], ROPE)
    for s in (-1, 1):
        ue = np.linspace(-U / 2, U / 2, 70); e = drape(ue, np.full(70, s * vs[-1])); tube(b, e, .0075, ROPE, 7, key_seed(seed, "hem", s), grime=.6)
        for q in np.linspace(3, 66, 10).astype(int): d = unit(e[q + 1] - e[q - 1]); lathe(b, [(0, 0), (.022, 0), (.030, .012), (.031, .055), (.022, .068), (0, .068)], e[q] - d * .034, d, 12, BLEACH, key_seed(seed, "cork", s, q), closed=False, grime=.9)
    rl = np.linspace(0, 2 * math.pi, 40, endpoint=False); beam(b, (X, -.44, 1.05), (X, .44, 1.05), .055, .09, TIMBER, **K("tie3")); rod(b, (X + .02, .20, 1.075), (X + .16, .20, 1.09), .013, TIMBER, 5, 8)
    for k in range(5): tube(b, np.stack([X + .070 + .016 * (k % 3) + 0 * rl, .20 + (.080 + .006 * k) * np.cos(rl), 1.087 + .013 - (.16 + .010 * k) + (.16 + .010 * k) * np.sin(rl)], 1), .0095, ROPE, 7, key_seed(seed, "coil", k), closed=True)   # spare line on a peg
    b.paint(lambda V, C: C + np.stack([.2 * sstep(.15, 0, V[:, 2]), .3 * sstep(.35, 0, V[:, 2]) * (V[:, 2] > .02), .2 * sstep(.3, 0, V[:, 2]), 0 * V[:, 0]], 1))
    return dict(buf=b, hulls=[[(sx * X + e, s * y, z) for e in (-.06, .06) for y, z in ((.84, 0), (.70, 0), (.02, RZ - .1), (.14, RZ - .1))] for sx in (-1, 1) for s in (-1, 1)] + [box_hull(-1.42, 1.42, -.17, .17, 1.05, 2.0), [(x, y, z) for x in (-X - .22, X + .22) for y, z in ((-.78, RZ - .33), (.78, RZ - .33), (0, RZ + .10), (0, RZ - .1))]], module=(4, 0, 0), tiles=(), pivot="centre of the rack, z = 0 at grade; ridge along X", view=dict(az=-66, eye=1.65, ground_z=0, fill=1.12), close=dict(at=(.75, -.15, 1.35), az=-70, pitch=8, dist=1.5), notes="Diamond net with real openings (knots 115 mm apart), knots and cork line. The net is static: cloth would need its own mesh. Net collision is one box so characters do not snag.")

# ------------------------------------------------------------------ 092
def gear(b, c, N, m, face, seed, phase=0., spokes=0, bore=.03, hub=.055):
    """Spur gear on an X axis. Pitch radius = m N / 2; phase = angle of a tooth centre measured in the YZ plane from +Y."""
    Rp = m * N / 2; Ra, Rf = Rp + m, Rp - 1.2 * m
    def rfn(th, rr): q = np.abs(((th - phase) * N / (2 * np.pi) + .5) % 1 - .5) * 2; h = np.clip((.62 - q) / .24, 0, 1); return np.where(rr > Rf - 1e-6, Rf + (Ra - Rf) * h, rr)
    g = Buf(); ri = Rf - 2.4 * m if spokes else bore; lathe(g, [(ri, 0), (Ra, 0), (Ra, face), (ri, face)], n=N * 8, seed=seed, rfn=rfn, grime=.8)
    if spokes:
        lathe(g, [(bore * .6, -.012), (hub, -.012), (hub, face + .012), (bore * .6, face + .012)], n=24, seed=seed + 1, grime=.7)
        for a in np.arange(spokes) * 2 * math.pi / spokes + .2: d = np.array([math.cos(a), math.sin(a), 0]); t = np.array([-d[1], d[0], 0]); p0, p1 = hub * .8, ri + .4 * m; prism(g, np.array([(p0, -.026), (p1, -.017), (p1, .017), (p0, .026)]), (np.array([0, 0, face * .75]), np.stack([d, t, (0, 0, 1)], 1)), face * .5, IRON, seed + 2, grime=.6)
    return b.merge(g.xform(np.stack([(0, 1, 0), (0, 0, 1), (1, 0, 0)], 1).astype(float), np.array(c, float) - (face / 2, 0, 0)))

@lean(1)
def cargo_winch(seed):
    b = Buf(); K = lambda *k: dict(seed=key_seed(seed, *k), **{**T_, "step": (.09, .04, .04), "r": .011, "chips": .011}); D, C = np.array([.10, .56]), np.array([-.16, .872]); XF, XG = .44, .335
    for s in (-1, 1):
        x = s * XF; beam(b, (x, -.56, .08), (x, .56, .08), .13, .16, TIMBER, **K("sill", s)); beam(b, (x, -.43, .15), (x, -.215, .985), .10, .12, TIMBER, up=(1, 0, 0), **K("l1", s)); beam(b, (x, .45, .15), (x, -.105, .985), .10, .12, TIMBER, up=(1, 0, 0), **K("l2", s)); beam(b, (x, -.30, .445), (x, .30, .445), .085, .11, TIMBER, **K("mid", s)); block(b, (.24, .13, .05), (x, -.16, 1.005), rot("z", math.pi / 2), TIMBER, key_seed(seed, "hd", s), r=.010, step=.04, amp=.002, chips=.010, grime=.8)
        for (y, z), rs, low in ((D, .034, True), (C, .026, False)):           # bearings
            lathe(b, [(.017, 0), (rs + .020, 0), (rs + .020, .115), (.017, .115)], (x - .0575, y, z), (1, 0, 0), 22, IRON, 3, grime=.8)
            if low: lobox(b, (.10, .19, .016), (x, y, z - rs - .022), X3, IRON, 4, .0005, .8); [bolt(b, (x, y + e, z - rs - .014), (0, 0, 1), .012) for e in (-.078, .078)]
            else: lobox(b, (.012, .21, .115), (x + s * .056, y, z), X3, IRON, 4, .0005, .8); [bolt(b, (x + s * .062, y + e, z + q), (s, 0, 0), .010) for e in (-.085, .085) for q in (-.04, .04)]
        for y in (-.50, .50): bolt(b, (x, y, .160), (0, 0, 1), .020)
        for y in (-.37, .36): bolt(b, (x + s * .05, y, .30), (s, 0, 0), .014)
    for y in (-.47, .47): beam(b, (-XF + .066, y, .085), (XF - .066, y, .085), .11, .12, TIMBER, **K("x", y))
    rod(b, (-.53, *D), (.53, *D), .024, IRON, 6, 14, grime=.4); rod(b, (-.60, *C), (.60, *C), .0172, IRON, 7, 14, grime=.4)
    lathe(b, [(0, 0), (.098, 0), (.098, .505), (0, .505)], (-.265, *D), (1, 0, 0), 96, TIMBER, 8, closed=False, along=True, rfn=lambda th, rr: rr - .005 * (np.abs((th * 12 / (2 * np.pi)) % 1 - .5) > .45) * (rr > .05), grime=.9)
    for x, pr in ((-.283, [(.022, 0), (.196, 0), (.200, .005), (.200, .019), (.196, .024), (.120, .024), (.105, .034), (.022, .034)]), (.240, [(.022, -.010), (.105, -.010), (.120, 0), (.196, 0), (.200, .005), (.200, .019), (.196, .024), (.022, .024)])): lathe(b, pr, (x, *D), (1, 0, 0), 48, IRON, 9, grime=.6)
    tw = 17; a = np.linspace(0, 2 * math.pi * tw, tw * 22); rr = .098 + .0128; H = np.stack([-.232 + a / 6.2832 * .0258, D[0] + rr * np.cos(a - 1.2), D[1] + rr * np.sin(a - 1.2)], 1); i = len(H) - 1
    while abs(((a[i] - 1.2) % (2 * math.pi)) - math.pi * 1.5) > .16: i -= 1
    H = H[:i + 1]; e = H[-1]; hx = e[0] + .01; lead = [e + (.003, .05, .001), (hx, .24, .400), (hx, .36, .325), (hx, .47, .262), (hx, .55, .205), (hx, .60, .13), (hx, .625, .058)]; tube(b, np.vstack([H, lead]), .0125, ROPE, 8, seed + 3, grime=.7)
    lathe(b, [(.017, 0), (.034, .006), (.034, .018), (.017, .024)], (hx, .458, .270), (0, .86, -.5), 20, IRON, 10); lobox(b, (.09, .03, .11), (hx, .475, .190), X3, IRON, 10, .0006, .8); loop(b, (hx, .628, .043), .020, .006, (1, 0, 0), IRON, 11, 20, 8); tube(b, [(hx, .632, .022), (hx, .66, .016), (hx, .705, .014), (hx, .745, .022), (hx, .762, .046), (hx, .748, .068), (hx, .722, .070)], [.010, .011, .013, .013, .011, .008, .004], IRON, 10, 12, grime=.4)
    m = .0125; aa = math.atan2(C[1] - D[1], C[0] - D[0]); gear(b, (XG, *D), 52, m, .050, 13, aa, 6); gear(b, (XG, *C), 13, m, .062, 14, aa + math.pi + math.pi / 13, 0, .016)
    XR = -.352; Nr, Rr = 20, .120; g = Buf(); lathe(g, [(.022, 0), (Rr, 0), (Rr, .026), (.022, .026)], n=Nr * 10, seed=15, rfn=lambda th, r_: np.where(r_ > .09, Rr - .021 * ((th * Nr / (2 * np.pi)) % 1), r_), grime=.7); b.merge(g.xform(np.stack([(0, 1, 0), (0, 0, 1), (1, 0, 0)], 1).astype(float), (XR - .013, *D)))
    at = 2 * math.pi * 5 / Nr; tip = D + (Rr - .017) * np.array([math.cos(at + .03), math.sin(at + .03)]); pv = np.array([-.045, .800]); Lp = np.linalg.norm(tip - pv); d = (tip - pv) / Lp; nrm = np.array([-d[1], d[0]]); q = np.array([pv + nrm * .016 - d * .012, pv - nrm * .016 - d * .012, pv + d * Lp * .8 - nrm * .011, tip - nrm * .002, tip + nrm * .010, pv + d * Lp * .75 + nrm * .013]); prism(b, q if poly_area(q) > 0 else q[::-1], frame((XR + .011, 0, 0), (1, 0, 0)), .022, IRON, 16, grime=.4); rod(b, (-XF + .03, *pv), (XR + .024, *pv), .010, IRON, 17, 10); bolt(b, (XR + .022, *pv), (1, 0, 0), .010)
    # gear guard: one rolled sheet over both wheels, on two straps
    R1, R2, dist = .352, .108, .406; ph = math.acos((R1 - R2) / dist); P = np.array([D + R1 * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(math.radians(-42), aa - ph, 26)] + [C + R2 * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(aa - ph + .02, aa + ph, 16)]); gx = np.linspace(XG - .048, XG + .048, 4); slab_grid(b, np.array([[(x, y, z) for x in gx] for y, z in P]), .003, IRON, 18, grime=.45)
    for x in (XG - .048, XG + .048): tube(b, np.c_[0 * P[:, 0] + x, P], .0045, IRON, 6, 19, grime=.3)
    for t in (math.radians(-36), math.radians(38)): p = D + (R1 - .004) * np.array([math.cos(t), math.sin(t)]); yl = float(np.interp(p[1], [.15, .985], [.45, -.105])); beam(b, (XF - .054, yl, p[1]), (XF - .054, p[0] + .01, p[1]), .030, .006, IRON, 20, up=(1, 0, 0), r=.0015, step=.1, amp=.0004, grime=.6)
    for s, t in ((-1, math.radians(205)), (1, math.radians(25))):              # cranks a half turn apart
        x = s * .585; d = np.array([0, math.cos(t), math.sin(t)]); c0 = np.array([x, *C]); tube(b, [c0 - d * .035, c0, c0 + d * .12 + (s * .012, 0, 0), c0 + d * .33 + (s * .040, 0, 0)], [.016, .021, .015, .015], IRON, 10, 22, grime=.35); lathe(b, [(0, 0), (.034, 0), (.034, .034), (0, .034)], (x - s * .017, *C), (s, 0, 0), 16, IRON, 23, closed=False, grime=.5); h = c0 + d * .33 + (s * .040, 0, 0); rod(b, h - (s * .018, 0, 0), h + (s * .27, 0, 0), .009, IRON, 24, 10); turned(b, [(0, 0), (.015, 0), (.020, .03), (.0225, .11), (.019, .19), (.021, .215), (.012, .225), (0, .225)], 25, n=18, checks=1, mat=BLEACH, amp=.0008, O=h + (s * .030, 0, 0), axis=(s, 0, 0), dens=.03, depth=.002, grime=.8)
    b.paint(lambda V, C_: C_ + np.stack([0 * V[:, 0], .2 * sstep(.12, 0, V[:, 2]), .25 * sstep(.2, 0, V[:, 2]), 0 * V[:, 0]], 1))
    return dict(buf=b, hulls=[box_hull(-.52, .52, -.57, .57, 0, .17), [(x, y, z) for x in (-.51, .51) for y, z in ((-.46, .17), (.50, .17), (-.24, 1.03), (.10, 1.03), (.46, .56))]], module=None, sharp=38., pivot="centre of the base, z = 0 at grade; the rope leaves toward +Y", view=dict(az=-48, eye=1.5, ground_z=0, fill=.60), close=dict(at=(.12, -.05, .70), az=-42, pitch=24, dist=1.35), notes="52:13 gear pair with one tooth size and the teeth meshed, 20 tooth ratchet with the pawl seated, guard over both wheels, cranks 0.33 m at 0.87 m height. One static mesh: drum, gears and cranks are not separate parts yet.")

# ------------------------------------------------------------------ 093
def angle_in(b, p0, p1, d1, d2, leg, t, seed, grime=.5):
    """Angle iron whose legs point along d1 and d2 from the heel line."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); return lbar(b, p0, p1, leg, t, d1, seed, IRON, grime) if np.cross(d1, p1 - p0) @ np.asarray(d2, float) > 0 else lbar(b, p1, p0, leg, t, d1, seed, IRON, grime)

def box_truss(b, C, seed, chord=.09, ct=.010, brace=.05, bt=.006, cross=(), sides=(0, 1, 2, 3), plates=True):
    """Riveted four-chord lattice. C[i, k] = corner k (counter-clockwise seen from the far end) at station i. Bays listed in `cross` get X bracing."""
    C = np.asarray(C, float); ns = len(C); ax = unit(C[-1].mean(0) - C[0].mean(0)); mid = C[ns // 2]
    for k in range(4): angle_in(b, C[0, k], C[-1, k], unit(mid[(k + 1) % 4] - mid[k]), unit(mid[k - 1] - mid[k]), chord, ct, key_seed(seed, "c", k), .4)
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

@lean(0.8)
def crane_frame(seed):
    b = Buf(); zs = np.array([.30, 1.45, 2.50, 3.45, 4.30, 5.05, 5.72, 6.32]); hw = lambda z: .80 - .50 * (z - .30) / 6.02; mast = np.array([[(sx * hw(z), sy * hw(z), z) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for z in zs]); box_truss(b, mast, key_seed(seed, "m"), .10, .011, .055, .007, cross=(0, 1))
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        x, y = sx * .80, sy * .80; block(b, (.62, .62, .27), (x, y, .135), mat=LIME, seed=key_seed(seed, "ft", sx, sy), r=.024, step=.055, amp=.006, chips=.022, moss=.3, grime=.6, wet=.1); lobox(b, (.40, .40, .020), (x - sx * .03, y - sy * .03, .280), X3, IRON, 3, .0006, .8); [bolt(b, (x - sx * .03 + e * .155, y - sy * .03 + f * .155, .290), (0, 0, 1), .020, 4) for e in (-1, 1) for f in (-1, 1)]
    A = np.array([0, 0, 7.92]); ap = lambda c: c + (A - c) * .985
    for k in range(4): c = mast[-1, k]; i = np.array([-np.sign(c[0]), 0, 0]); j = np.array([0, -np.sign(c[1]), 0]); angle_in(b, c, ap(c) + (c - (0, 0, c[2])) * .10, i, j, .075, .009, key_seed(seed, "kp", k))
    zk = 7.0; q = [mast[-1, k] + (A - mast[-1, k]) * (zk - 6.32) / (A[2] - 6.32) for k in range(4)]; [angle_in(b, q[k] * (1, 1, 1), q[(k + 1) % 4], (0, 0, 1), unit(-(q[k] + q[(k + 1) % 4]) * (1, 1, 0)), .045, .006, k) for k in range(4)]; lobox(b, (.24, .20, .022), A - (0, 0, .02), X3, IRON, 5, .0006, .7); lobox(b, (.30, .022, .20), A + (0, 0, .06), X3, IRON, 5, .0006, .7)
    tip = np.array([4.95, 0, 7.42]); n = 8; t = 1 - (1 - np.linspace(0, 1, n)) ** 1.15; r0 = [np.array([hw(5.05) + .02, -.40, 5.05]), np.array([hw(5.05) + .02, .40, 5.05]), np.array([hw(6.32) + .02, .29, 6.30]), np.array([hw(6.32) + .02, -.29, 6.30])]; r1 = [tip + (0, -.09, -.12), tip + (0, .09, -.12), tip + (-.06, .09, .12), tip + (-.06, -.09, .12)]
    jib = np.array([[a + (c - a) * u for a, c in zip(r0, r1)] for u in t]); box_truss(b, jib, key_seed(seed, "j"), .075, .009, .042, .006, cross=(), sides=(0, 1, 2, 3))
    for s in (-1, 1): plate(b, [tip + q + (0, s * .105, 0) for q in ((-.20, 0, -.16), (.17, 0, -.13), (.22, 0, .03), (.12, 0, .16), (-.20, 0, .16))], (0, s, 0), .012, IRON, 6, .6); bolt(b, tip + (.06, s * .105, 0), (0, s, 0), .028); nails(b, [tip + (x, s * .106, z) for x, z in ((-.15, -.11), (-.15, .11), (-.05, -.11), (-.05, .12), (.13, -.08), (.12, .09))], (0, s, 0), .014, 7)
    def sheave(c, R): g = Buf(); lathe(g, [(.02, -.022), (.045, -.028), (.045, -.012), (R - .05, -.010), (R - .035, -.028), (R, -.030), (R, -.022), (R - .024, 0), (R, .022), (R, .030), (R - .035, .028), (R - .05, .010), (.045, .012), (.045, .028), (.02, .022)], c, (0, 1, 0), 40, IRON, 8, grime=.6); rod(g, np.array(c) - (0, .10, 0), np.array(c) + (0, .10, 0), .021, IRON, 9, 12); b.merge(g)
    hd = tip + (.06, 0, 0); sheave(hd, .165); top = A + (0, 0, -.30) + (.10, 0, 0); sheave(top, .13)
    for s in (-1, 1): plate(b, [top + q + (0, s * .055, 0) for q in ((-.06, 0, -.07), (.07, 0, -.07), (.05, 0, .30), (-.10, 0, .30))], (0, s, 0), .010, IRON, 10, .7)
    rs = .165 - .012; a = np.linspace(math.radians(115), math.radians(0), 14); fall = [hd + (rs * math.cos(q), 0, rs * math.sin(q)) for q in a]; hx, hz = hd[0] + rs, 4.72; a2 = np.linspace(math.radians(195), math.radians(68), 14); back = [top + ((.13 - .012) * math.cos(q), 0, (.13 - .012) * math.sin(q)) for q in a2]; tube(b, np.vstack([[(top[0] - .118, 0, 1.12), (top[0] - .119, 0, 3.0), (top[0] - .119, 0, 5.4)], back, fall, [(hx, 0, 6.5), (hx, 0, 5.6), (hx, 0, hz)]]), .0135, ROPE, 9, 11, grime=.6)
    # swivel and hook
    turned(b, [(0, 0), (.040, 0), (.075, .03), (.085, .10), (.070, .19), (.030, .23), (0, .23)], 12, n=26, checks=0, mat=IRON, amp=.001, O=(hx, 0, hz - .22), dens=.04, depth=0, grime=.5, spline=True); hk = [(0, 0, 0), (0, 0, -.06), (.01, 0, -.11), (.052, 0, -.150), (.080, 0, -.205), (.066, 0, -.262), (.010, 0, -.292), (-.050, 0, -.270), (-.078, 0, -.222), (-.076, 0, -.190)]; tube(b, np.array(hk) + (hx, 0, hz - .21), [.017, .017, .019, .023, .026, .027, .026, .021, .014, .006], IRON, 12, 13, grime=.4)
    xb = top[0] - .118; th = np.arange(16) * math.pi / 8                       # fall made fast on a belaying pin inside the mast
    beam(b, (xb, -.76, 1.40), (xb, .76, 1.40), .09, .12, TIMBER, key_seed(seed, "bel"), step=(.12, .04, .04), r=.010, amp=.002, chips=.010, grime=.9); rod(b, (xb, -.02, 1.26), (xb, -.02, 1.60), .016, IRON, 14, 10)
    for k in range(3): tube(b, np.stack([xb + .070 * np.cos(th), .04 * (k - 1) + .012 * np.sin(th), 1.40 + .090 * np.sin(th)], 1), .0135, ROPE, 8, k, closed=True, grime=.6)
    for s in (-1, 1):                                                         # tie rods to the jib head, stays to the anchor stones
        for p, q in ((A + (.10, s * .014, .09), tip + (-.10, s * .10, .13)), (A + (-.10, s * .014, .09), np.array([-2.75, s * 1.55, .42]))):
            d = unit(q - p); L = np.linalg.norm(q - p); rod(b, p, q, .014, IRON, 15, 10, grime=.45); m = p + d * L * .5; rod(b, m - d * .15, m + d * .15, .024, IRON, 16, 8, grime=.6); [loop(b, e, .032, .012, unit(np.cross(d, (0, 0, 1))), IRON, 17, 16, 7) for e in (p, q)]
        x, y = -2.80, s * 1.58; block(b, (.80, .70, .56), (x, y, .19), rot("z", s * .06), LIME, key_seed(seed, "an", s), r=.035, step=.06, amp=.010, freq=5, chips=.03, moss=.4, grime=.6, wet=.1); lobox(b, (.24, .16, .016), (x + .02, y, .475), X3, IRON, 18, .0006, .8); loop(b, (x + .05, y - s * .03, .47), .045, .016, (0, 1, 0), IRON, 19, 20, 8); [bolt(b, (x + .02 + e * .09, y + f * .05, .483), (0, 0, 1), .014) for e in (-1, 1) for f in (-1, 1)]
    b.paint(streaks([(sx * hw(z), sy * hw(z), z, .6, .07) for z in zs[1:5] for sx in (-1, 1) for sy in (-1, 1)] + [(sx * .8, sy * .8, .27, .3, .12) for sx in (-1, 1) for sy in (-1, 1)])); b.paint(lambda V, C: C + np.stack([.15 * sstep(.4, 0, V[:, 2]), .25 * sstep(.35, 0, V[:, 2]), .2 * sstep(1., 0, V[:, 2]), 0 * V[:, 0]], 1))
    hu = [[(sx * hw(z), sy * hw(z), z) for z in (za, zb) for sx in (-1, 1) for sy in (-1, 1)] for za, zb in ((.0, 3.2), (3.2, 6.32))]; hu += [[tuple(p) for i in (0, -1) for p in jib[i]], [(-3.2, s * 1.58 - .36, z) for s in (1,) for z in (0, .48)] + [(-2.4, s * 1.58 + e, z) for s in (1,) for e in (-.36, .36) for z in (0, .48)] + [(-3.2, 1.94, z) for z in (0, .48)], box_hull(-3.2, -2.4, -1.94, -1.22, 0, .48)]
    return dict(buf=b, hulls=hu, module=None, pivot="centre of the mast base, z = 0 on the quay; jib over the water on +X", connections=[("winch", (-1.6, 0, 0), (-1, 0, 0)), ("hook", (round(hx, 3), 0, round(hz - .5, 3)), (0, 0, -1))], view=dict(az=-72, eye=1.7, ground_z=0, fill=1.02), close=dict(at=(.25, -.35, 5.4), az=-58, pitch=2, dist=2.6), lod="Nanite on; thin bars alias at distance, check a far proxy in Unreal",
        notes="Angle-iron lattice with gusset plates and rivets, 8.0 m to the head of the king post, hook reach 5.2 m from the mast. The lower mast collides as a solid, so nobody walks through the legs. Fixed jib: slewing would need a separate turntable mesh. Pair with winch 0092 behind the mast.")

# ------------------------------------------------------------------ 094
@lean(0.6)
def storage_shed(seed):
    b = Buf(); K = lambda *k: dict(seed=key_seed(seed, *k), **{**T_, "step": (.16, .06, .06)}); X0, X1, Y0, Y1, EV, RG = .12, 3.88, .12, 3.88, 2.42, 4.06; tn = (RG - EV) / 2.; zr = lambda x: EV + tn * (2 - abs(x - 2.)); ZF = .06
    # stone sill wall, broken at the door
    for p0, p1, k in (((X0 - .08, Y0, .30), (1.12, Y0, .30), 0), ((2.88, Y0, .30), (X1 + .08, Y0, .30), 1), ((X0 - .08, Y1, .30), (X1 + .08, Y1, .30), 2), ((X0, Y0 + .12, .30), (X0, Y1 - .12, .30), 3), ((X1, Y0 + .12, .30), (X1, Y1 - .12, .30), 4)): ledge(b, p0, p1, .26, .18, key_seed(seed, "sl", k), .42, .78, moss=.3, grime=.6, step=.11); ledge(b, np.add(p0, (0, 0, -.18)), np.add(p1, (0, 0, -.18)), .28, .34, key_seed(seed, "sm", k), .42, .78, moss=.45, grime=.7, step=.15)
    block(b, (1.74, .40, .16), (2., Y0 - .02, -.02), mat=LIME, seed=seed + 2, r=.016, step=.05, amp=.004, chips=.014, grime=.6, wet=.1)          # threshold
    y = Y0 + .14
    for i, w in enumerate(split_len(Y1 - Y0 - .28, .17, .24, np.random.default_rng(seed))): block(b, (X1 - X0 - .26, w - .008, .04), (2., y + w / 2, ZF - .02), mat=TIMBER, seed=key_seed(seed, "fl", i), r=.005, step=(.32, .09, .05), amp=.002, chips=.006, grime=.9); y += w
    P = .15; Z0 = .30                                                         # frame
    for x in (X0 + .02, X1 - .02):
        for yy in (Y0 + .05, 2., Y1 - .05): beam(b, (x, yy, Z0), (x, yy, EV - .12), P, P, TIMBER, **K("po", x, yy))
        beam(b, (x, Y0 - .02, EV - .05), (x, Y1 + .02, EV - .05), P, .15, TIMBER, **K("pl", x)); s = 1 if x < 2 else -1
        for yy in (.12 + .14, Y1 - .14): d = .62 if yy < 2 else -.62; beam(b, (x, yy, EV - .75), (x, yy + d, EV - .13), .09, .11, TIMBER, **K("br", x, yy))
    for yy in (Y0 + .05, 2., Y1 - .05):
        beam(b, (X0, yy, EV + .09), (X1, yy, EV + .09), .13, .15, TIMBER, **K("tb", yy)); beam(b, (2., yy, EV + .17), (2., yy, RG - .16), .12, .12, TIMBER, **K("kg", yy)); [beam(b, (2. + s * .06, yy, EV + .22), (2. + s * .86, yy, zr(2.86) - .15), .08, .10, TIMBER, **K("st", yy, s)) for s in (-1, 1)]
    for x in (1.05, 2.95): beam(b, (x, Y0 + .05, .0), (x, Y0 + .05, EV + .02), .15, .15, TIMBER, **K("dj", x))
    beam(b, (.98, Y0 + .05, 2.19), (3.02, Y0 + .05, 2.19), .15, .15, TIMBER, **K("dl"))
    sl = lambda x: tn if x < 2 else -tn; th = .024; yf = Y0 - .040; yb = Y1 + .040; top = lambda x: zr(x) + .030
    def gable(yw, x0, x1, z0, z1, k): boards(b, (x0, yw, 0), (x1, yw, 0), None, 3., key_seed(seed, "gb", yw, k), zlo=lambda s: z0, zhi=(lambda s: top(x0 + s)) if z1 is None else (lambda s: z1), rake=(lambda s: sl(x0 + s)) if z1 is None else None, grime=.55)
    for q in ((X0 - .04, 1.125, .30, None, 0), (1.125, 1.62, 2.115, None, 1), (1.62, 2., 2.115, 2.74, 2), (2., 2.38, 2.115, 2.74, 3), (1.62, 2., 3.40, None, 4), (2., 2.38, 3.40, None, 5), (2.38, 2.875, 2.115, None, 6), (2.875, X1 + .04, .30, None, 7)): gable(yf, *q)
    for q in ((X0 - .04, 1.40, .30, None, 0), (1.40, 2., .30, 1.10, 1), (2., 2.60, .30, 1.10, 2), (1.40, 2., 1.86, None, 3), (2., 2.60, 1.86, None, 4), (2.60, X1 + .04, .30, None, 5)): gable(yb, *q)
    for x in (X0 - .055, X1 + .055): boards(b, (x, Y0 - .03, 0), (x, Y1 + .03, 0), None, 3., key_seed(seed, "sd", x), zlo=lambda s: .30, zhi=lambda s: EV - .02, grime=.55)
    for s in (-1, 1): beam(b, (2. + s * .925, yf - .024, .10), (2. + s * .925, yf - .024, 2.16), .15, .028, PAINT, key_seed(seed, "ar", s), up=(0, 1, 0), step=(.2, .05, .03), r=.005, amp=.002, chips=.007, grime=.4)
    beam(b, (.94, yf - .026, 2.20), (3.06, yf - .026, 2.20), .030, .17, PAINT, key_seed(seed, "ah"), step=(.2, .05, .03), r=.005, amp=.002, chips=.007, grime=.4)
    for yy, z0, z1, x0, x1, sg in ((yf, 2.74, 3.40, 1.62, 2.38, -1), (yb, 1.10, 1.86, 1.40, 2.60, 1)):     # hatch and window casings
        for z in (z0 - .035, z1 + .035): beam(b, (x0 - .08, yy + sg * .024, z), (x1 + .08, yy + sg * .024, z), .028, .09, PAINT, key_seed(seed, "cs", z), step=(.2, .05, .03), r=.004, amp=.0015, chips=.006, grime=.4)
        for x in (x0 - .035, x1 + .035): beam(b, (x, yy + sg * .024, z0), (x, yy + sg * .024, z1), .09, .028, PAINT, key_seed(seed, "cv", x, yy), up=(0, 1, 0), step=(.2, .05, .03), r=.004, amp=.0015, chips=.006, grime=.4)
    for k in range(5): z = 1.17 + k * .155; beam(b, (1.41, yb, z), (2.59, yb, z), .13, .016, BLEACH, key_seed(seed, "lv", k), up=(0, -.55, .84), step=(.2, .05, .03), r=.003, amp=.0012, grime=.6)
    def leaf(hinge, w, h, z0, ang, sg, tag, face=PAINT):                       # boarded leaf, closed along +X * sg from the hinge, swung outwards by ang
        g = Buf(); boards(g, (.006, 0, 0), (w - .006, 0, 0), None, h, key_seed(seed, tag), mat=face, w=(.12, .17), t=.028, grime=.4)
        for z in (.18 * h ** .5, h - .18 * h ** .5): beam(g, (.03, .029, z), (w - .03, .029, z), .030, .13, TIMBER, key_seed(seed, tag, "l", z), step=(.16, .04, .03), r=.005, amp=.0016, grime=.8); lobox(g, (w * .72, .006, .045), (w * .36, -.018, z), X3, IRON, 3, .0006, .7); nails(g, [(w * q, -.021, z) for q in (.08, .26, .44, .64)], (0, -1, 0), .010, 4); rod(g, (0, -.018, z - .035), (0, -.018, z + .035), .014, IRON, 5, 10)
        p0, p1 = np.array([.07, .029, .18 * h ** .5 + .08]), np.array([w - .07, .029, h - .18 * h ** .5 - .08]); beam(g, p0, p1, .028, .12, TIMBER, key_seed(seed, tag, "z"), step=(.16, .04, .03), r=.005, amp=.0016, grime=.8); g.xform(np.diag([sg, 1., 1.])); b.merge(g.xform(rot("z", -ang * sg), (*hinge, z0)))
    leaf((1.14, yf - .045), .855, 1.98, .12, math.radians(158), 1, "dA"); leaf((2.86, yf - .045), .855, 1.98, .12, math.radians(112), -1, "dB"); leaf((1.62, yf - .055), .37, .64, 2.75, math.radians(150), 1, "hA"); leaf((2.38, yf - .055), .37, .64, 2.75, math.radians(128), -1, "hB")
    beam(b, (2., 2.05, RG - .24), (2., -.92, RG - .24), .13, .17, TIMBER, **K("cat")); beam(b, (2., yf - .02, 3.10 + .50), (2., -.55, RG - .33), .08, .10, TIMBER, **K("cb")); loop(b, (2., -.80, RG - .385), .040, .012, (0, 1, 0), IRON, 6, 18, 8); w_ = np.array([2., -.80, RG - .53]); lathe(b, [(.012, -.020), (.065, -.022), (.070, -.016), (.052, 0), (.070, .016), (.065, .022), (.012, .020)], w_, (0, 1, 0), 24, IRON, 7); [plate(b, [w_ + (x, s * .032, z) for x, z in ((-.035, -.09), (.035, -.09), (.035, .10), (-.035, .10))], (0, s, 0), .008, IRON, 8) for s in (-1, 1)]; rod(b, w_ - (0, .045, 0), w_ + (0, .045, 0), .012, IRON, 9, 10); rod(b, w_ + (0, -.034, .092), w_ + (0, .034, .092), .010, IRON, 9, 8)
    pit = math.atan(tn); cs, sn = math.cos(pit), math.sin(pit); SL = 2. / cs
    for yy in np.linspace(Y0 + .05, Y1 - .05, 6):
        for s in (-1, 1): beam(b, (2. + s * .03, yy, RG - .02), (2. + s * 1.985, yy, zr(2. + s * 1.985) - .005), .08, .11, TIMBER, **K("rf", yy, s))
    OY0, OY1 = -.24, 4.; beam(b, (2., OY0 + .03, RG - .04), (2., OY1 - .01, RG - .04), .05, .18, TIMBER, **K("rb"))
    for s in (-1, 1):
        nq = 9; R = np.stack([(0, 1, 0), (s * cs, 0, -sn), (s * sn, 0, cs)], 1); R = R if np.linalg.det(R) > 0 else R * (-1, 1, 1)
        for k in range(nq): q = (k + .5) / nq * SL; c = np.array([2. + s * q * cs, (OY0 + OY1) / 2, RG + .062 - q * sn]); block(b, (OY1 - OY0 - .01, SL / nq - .012, .022), c, R, TIMBER, key_seed(seed, "bt", s, k), r=.004, step=(.8, .12, .05), amp=.0015, grime=.9)
        shakes(b, (2., OY0, RG + .075), (0, 1, 0), (s * cs, 0, -sn), OY1 - OY0, SL - .012, key_seed(seed, "sh", s), BLEACH, expo=.185, w=(.11, .20), moss=.35)
        beam(b, (2. + s * .01, OY0 - .012, RG - .01), (2. + s * 1.985, OY0 - .012, zr(3.985) - .01), .030, .19, PAINT, key_seed(seed, "bg", s), step=(.2, .05, .03), r=.005, amp=.002, chips=.008, grime=.4); y = OY0 - .02
        for l in split_len(OY1 - OY0 + .02, .45, .7, np.random.default_rng(5)): lobox(b, (l - .004, .19, .020), (2. + s * .075, y + l / 2, RG + .084), np.stack([(0, 1, 0), (-s * cs, 0, sn), (sn * s, 0, cs)], 1) if s > 0 else np.stack([(0, 1, 0), (-cs, 0, -sn), (-sn, 0, cs)], 1), TIMBER, key_seed(seed, "cp", s, y), .002, .8); y += l
    for yy, n_ in ((OY0 - .034, -1), (OY1 - .001, 1)): prism(b, np.array([(-.11, -.13), (.11, -.13), (.11, .025), (0, .115), (-.11, .025)]), frame((2., yy, RG), (0, n_, 0)), .030, PAINT, key_seed(seed, "pk", n_), uvang=math.pi / 2, grime=.4)      # board that closes the peak
    b.paint(lambda V, C: C + np.stack([.25 * sstep(.35, 0, V[:, 2]), .35 * sstep(.45, .05, V[:, 2]), .30 * sstep(.9, .2, V[:, 2]), 0 * V[:, 0]], 1))
    W = lambda x0, x1, y0, y1, z0, z1: box_hull(x0, x1, y0, y1, z0, z1); hulls = [W(0, 4, .0, 4., -.2, ZF), W(0, 1.125, .06, .24, 0, EV + .1), W(2.875, 4, .06, .24, 0, EV + .1), W(1.125, 2.875, .06, .24, 2.10, EV + .1), W(0, 4, 3.80, 3.96, 0, EV + .1), W(.02, .22, .1, 3.9, 0, EV), W(3.78, 3.98, .1, 3.9, 0, EV)] + [[(x, yy, z) for yy in (OY0, OY1) for x, z in ((2., RG + .1), (2., RG - .1), (2. + s * 2., EV + .1), (2. + s * 2., EV - .08))] for s in (-1, 1)]
    return dict(buf=b, hulls=hulls, module=(4, 4, 0), tiles=(), pivot="front left corner of the 4 x 4 m plot, z = 0 at grade; gable and doors face the water on -Y", connections=[("left neighbour", (0, 2, 0), (-1, 0, 0)), ("right neighbour", (4, 2, 0), (1, 0, 0)), ("door", (2, 0, 0), (0, -1, 0))], view=dict(az=-66, eye=1.65, ground_z=0, fill=.98), close=dict(at=(1.3, 0, 1.9), az=-70, pitch=4, dist=3.2),
        notes="Net shed with a real interior: doorway 1.75 m wide and 2.1 m high, loft hatch with a hoist beam, louvred rear window. Roof edges stop on the plot line, so sheds stand side by side every 4 m as a row of gables. Doors are modelled open in the same mesh. No loft floor.")

# ------------------------------------------------------------------ 095
@lean(0.6)
def ferry_shelter(seed):
    """Lee-side open shelter under an upturned clinker hull. Low sun comes from -Y / +X: louvres there, open side on +Y."""
    b = Buf(); K = lambda *k: dict(seed=key_seed(seed, *k), **{**T_, "step": (.12, .05, .05)}); xa, xb = -2.30, 2.62; ZG = 2.42
    Wd = lambda x: 1.30 * np.where(x < 0, 1 - .20 * (x / xa) ** 2, 1 - np.clip(x / xb, 0, 1) ** 3.6 * .985); Kz = lambda x: 3.26 - .02 * x - .12 * np.clip((x - 1.2) / 1.42, 0, 1) ** 2.2; Gz = lambda x: ZG + .05 * (x / 2.4) ** 2 - .10 * np.clip((x - .8) / 1.8, 0, 1) ** 2
    def hull(x, t, off=0.): x, t = np.broadcast_arrays(np.asarray(x, float), np.asarray(t, float)); a = t * math.pi / 2; w, k, g = Wd(x), Kz(x), Gz(x); return np.stack([x, (w + off) * np.sin(a) ** .92, g + (k + off - g) * np.cos(a) ** .86], -1)
    ns = 8; xs = np.linspace(xa, xb - .03, 34); tt = np.linspace(.035, 1, ns + 1)
    for s in (-1, 1):
        for i in range(ns):
            t0, t1 = tt[i] - .006, tt[i + 1] + (.022 if i < ns - 1 else 0); m = 4; tv = np.linspace(t0, t1, m); G = np.array([hull(xs, tv[j], .030 * j / (m - 1)) for j in range(m)]).transpose(1, 0, 2) * (1, s, 1); slab_grid(b, G if s < 0 else G[:, ::-1], .017, BLEACH if i % 5 else TIMBER, key_seed(seed, "sk", s, i), moss=.25 if i < 3 else .1, grime=.6)
            P = hull(np.linspace(xa + .06, xb - .35, 9), tv[-1] - .012, .040) * (1, s, 1); q = hull(np.linspace(xa + .06, xb - .35, 9), tv[-1] + .05 if tv[-1] < .95 else .999, .040) * (1, s, 1); nails(b, P + (0, 0, .004), (0, s * math.sin(tv[-1] * 1.5), math.cos(tv[-1] * 1.5)), .008, key_seed(seed, "nv", s, i), COPPER)
    for x in (-2.0, -1.5, -1.0, -.5, 0, .5, 1.0, 1.5, 2.0): u = np.linspace(-.97, .97, 21); R = hull(x, np.abs(u), -.040) * np.stack([1 + 0 * u, np.sign(u), 1 + 0 * u], 1); tube(b, R, .024, TIMBER, 8, key_seed(seed, "rib", x), grime=.9)
    kx = np.linspace(xa - .04, xb + .02, 13); [beam(b, (p, 0, float(Kz(p)) + .035), (q + .004, 0, float(Kz(q)) + .035), .075, .10, TIMBER, key_seed(seed, "kl", p), step=(.14, .04, .04), r=.010, amp=.002, chips=.008, grime=.8) for p, q in zip(kx[:-1], kx[1:])]; st = np.array([(xb + .0, float(Kz(xb)) + .06), (xb + .075, float(Kz(xb)) - .16), (xb + .10, 2.68), (xb + .07, 2.42), (xb - .02, 2.27)]); [beam(b, (p[0], 0, p[1]), (q[0], 0, q[1]), .08, .09, TIMBER, key_seed(seed, "stem", p[1]), up=(1, 0, 0), step=(.1, .04, .04), r=.010, amp=.002, grime=.8) for p, q in zip(st[:-1], st[1:])]
    sk = np.stack([np.linspace(xa + .25, xa + .95, 6), 0 * np.arange(6), 0 * np.arange(6)], 1); slab_grid(b, np.array([[(x, 0, float(Kz(x)) + .07 + z * np.interp(x, [xa + .25, xa + .95], [.22, .03])) for z in (0, 1)] for x in sk[:, 0]]), .035, TIMBER, 5, grime=.8)
    tr = [(y, z) for _, y, z in hull(xa + .02, np.linspace(.0, 1, 12), -.01)]; pts = np.array([(-y, z) for y, z in tr[::-1][:-1]] + tr); us = np.arange(-1.02, 1.03, .17)
    for k, (p, q) in enumerate(zip(us[:-1], us[1:])): m = (p + q) / 2; zt = float(np.interp(abs(m), [y for y, _ in tr], [z for _, z in tr])); zt > ZG + .10 and beam(b, (xa + .015, m, ZG - .03), (xa + .015, m, zt - .01), .026, .163, PAINT, key_seed(seed, "tr", k), up=(0, 1, 0), step=(.2, .03, .06), r=.004, amp=.0010, chips=.002, grime=.4)
    # posts, plates, floor
    F = .10; PX, PY = (-2.02, -.60, .82, 1.92), (-1.02, 1.02); px = lambda x, y: (x, math.copysign(min(abs(y), float(Wd(x)) - .11), y))
    for x in PX:
        for y in PY: X_, Y_ = px(x, y); beam(b, (X_, Y_, F - .02), (X_, Y_, float(Gz(x)) - .045), .13, .13, TIMBER, **K("po", x, y)); block(b, (.26, .26, .16), (X_, Y_, .045), mat=LIME, seed=key_seed(seed, "pd", x, y), r=.014, step=.045, amp=.004, chips=.012, moss=.3, grime=.6) if y > 0 else None
        beam(b, (*px(x, -1.02), float(Gz(x)) - .06), (*px(x, 1.02), float(Gz(x)) - .06), .10, .11, TIMBER, **K("tie", x)) if x < 1.5 else None
    for s in (-1, 1):
        q = np.linspace(xa + .03, 2.30, 9); g = [(x, s * (float(Wd(x)) - .03), float(Gz(x)) - .0) for x in q]; [beam(b, p, r_, .07, .13, TIMBER, key_seed(seed, "gw", s, i), step=(.14, .04, .04), r=.010, amp=.002, chips=.008, grime=.8) for i, (p, r_) in enumerate(zip(g[:-1], g[1:]))]
        for x, d in ((-2.02, 1), (-.60, -1), (-.60, 1), (.82, -1)): X_, Y_ = px(x, s * 1.02); beam(b, (X_ + d * .05, Y_, 1.86 if s < 0 else 2.0), (X_ + d * (.42 if s < 0 else .26), Y_ + s * .10, float(Gz(x)) - .06), .06, .08, TIMBER, **K("kn", x, s, d))
    yy = -1.16
    for i, w in enumerate(split_len(2.20, .15, .20, np.random.default_rng(seed))): block(b, (4.36, w - .012, .05), (-.02, yy + w / 2, F - .025), mat=BLEACH, seed=key_seed(seed, "fl", i), r=.007, step=(.24, .08, .05), amp=.002, chips=.007, bow=.004, grime=.7); edge_dirt(b, 1, yy + w / 2, w - .012); yy += w
    for x in (-1.9, -.65, .6, 1.85): beam(b, (x, -1.14, F - .095), (x, 1.02, F - .095), .12, .09, TIMBER, **K("jo", x))
    # louvres on the sun side and the sun end, boarded back below
    def louvre(p, q, n_out, z0, z1, k):
        p, q = np.asarray(p, float), np.asarray(q, float); m = int((z1 - z0) / .105)
        for i in range(m): z = z0 + (i + .5) * (z1 - z0) / m; beam(b, (*p, z), (*q, z), .135, .018, BLEACH, key_seed(seed, "lv", k, i), up=unit(np.array([*n_out, 0]) * .62 + (0, 0, .78)), step=(.2, .05, .03), r=.004, amp=.0014, chips=.0025, bow=.002, grime=.6)
        for z in (z0 - .02, z1 + .02): beam(b, (*p, z), (*q, z), .10, .05, TIMBER, **K("lr", k, z))
    fp = [px(x, -1.02) for x in PX]
    for i in range(3): p, q = np.array(fp[i]), np.array(fp[i + 1]); d = unit(q - p); n_ = np.array([d[1], -d[0]]); louvre(p + d * .068, q - d * .068, n_, 1.12, 2.10, i); boards(b, (*(p + d * .066 + n_ * .03), 0), (*(q - d * .066 + n_ * .03), 0), None, 1.09, key_seed(seed, "bb", i), mat=PAINT, zlo=lambda s: F, zhi=lambda s: 1.09, grime=.5)
    p, q = np.array(px(1.92, -1.02)), np.array(px(1.92, 1.02)); q = p + (q - p) * .56; beam(b, (*q, F), (*q, 2.32), .10, .10, TIMBER, **K("ep")); d = unit(q - p); n_ = np.array([d[1], -d[0]]); louvre(p + d * .068, q - d * .052, n_, 1.12, 2.10, 7); boards(b, (*(p + d * .066 + n_ * .03), 0), (*(q - d * .05 + n_ * .03), 0), None, 1.09, key_seed(seed, "bb", 7), mat=PAINT, zlo=lambda s: F, zhi=lambda s: 1.09, grime=.5)
    p, q = np.array((-2.02, -1.02)), np.array((-2.02, .30)); beam(b, (*q, F), (*q, 2.37), .10, .10, TIMBER, **K("wp")); boards(b, (p[0] - .03, p[1] + .066, 0), (q[0] - .03, q[1] - .05, 0), None, 2.2, key_seed(seed, "wb"), mat=PAINT, zlo=lambda s: F, zhi=lambda s: 2.2, grime=.5)
    by = -.70                                                                  # bench: three slats on bracket frames, reclined back
    for i, y in enumerate((-.155, 0, .155)): beam(b, (-1.93, by + y, F + .445), (1.62, by + y, F + .445), .142, .036, BLEACH, key_seed(seed, "be", i), step=(.16, .04, .03), r=.009, amp=.0018, chips=.006, grime=.5)
    for i, z in enumerate((.68, .84)): beam(b, (-1.93, by - .215 - .03 * i, F + z), (1.60, by - .215 - .03 * i, F + z), .030, .115, BLEACH, key_seed(seed, "bk", i), step=(.16, .04, .03), r=.008, amp=.0018, chips=.006, grime=.5)
    for x in (-1.80, -.65, .50, 1.50): beam(b, (x, by + .16, F), (x, by + .16, F + .425), .07, .07, TIMBER, **K("bl", x)); beam(b, (x, by - .17, F), (x, by - .255, F + .92), .06, .07, TIMBER, up=(1, 0, 0), **K("bb", x)); beam(b, (x, by - .20, F + .395), (x, by + .20, F + .395), .06, .062, TIMBER, **K("br", x))
    ax, ay = px(.82, 1.02); tube(b, [(ax, ay - .06, 2.02), (ax, ay - .16, 2.06), (ax, ay - .26, 2.05), (ax, ay - .30, 1.99)], .010, IRON, 9, 6); lathe(b, [(0, 0), (.030, 0), (.075, -.09), (.088, -.105), (.088, -.112), (.072, -.108), (.024, -.012), (0, -.010)][::-1], (ax, ay - .30, 1.975), (0, 0, 1), 28, COPPER, 7, closed=False, grime=.4); tube(b, [(ax, ay - .30, 1.975), (ax, ay - .30, 1.82)], [.004, .013], IRON, 8, 8); loop(b, (ax, ay - .30, 1.985), .012, .004, (1, 0, 0), IRON, 9, 12, 6)
    b.paint(lambda V, C: C + np.stack([.2 * sstep(.2, 0, V[:, 2]), .3 * sstep(.35, .05, V[:, 2]) * (V[:, 1] < -.9), .25 * sstep(.45, .05, V[:, 2]), 0 * V[:, 0]], 1))
    sl = [hull(x, np.linspace(0, 1, 5), .04) for x in (xa, 0., 1.6, xb - .03)]; hulls = [box_hull(-2.20, 2.16, -1.16, 1.06, 0, F), box_hull(-2.08, .88, -1.12, -.95, F, 2.2), [(x + e, y + f, z) for (x, y), e in ((fp[2], 0), (fp[3], .05)) for f in (-.06, .06) for z in (F, 2.2)], [(1.86 + e, y, z) for e in (0, .12) for y in (fp[3][1], fp[3][1] + (px(1.92, 1.02)[1] - fp[3][1]) * .56) for z in (F, 2.2)], box_hull(-2.10, -1.96, -1.08, .36, F, 2.2), box_hull(-1.93, 1.62, -.99, -.46, F, F + .465)] + [box_hull(px(x, 1.02)[0] - .07, px(x, 1.02)[0] + .07, px(x, 1.02)[1] - .07, px(x, 1.02)[1] + .07, 0, 2.25) for x in PX]
    hulls += [[(x, y, z) for x in (sl[i][0, 0], sl[i + 1][0, 0]) for y, z in [(v[1] * q, v[2]) for v in hull(x, np.linspace(0, 1, 5), .04) for q in (-1, 1)]] for i in range(3)]
    return dict(buf=b, hulls=hulls, module=(4, 0, 0), tiles=(), pivot="centre of the floor, z = 0 at grade, floor 0.10 m up; open lee side on +Y, sun and louvres on -Y and +X", connections=[("entrance", (0, 1.06, .10), (0, 1, 0))], view=dict(az=52, eye=1.65, ground_z=0, fill=.95), close=dict(at=(.2, -.6, 1.05), az=62, pitch=8, dist=3.0),
        notes="Roof is an old clinker hull turned over: strakes, ribs, keel, skeg and transom are modelled. Headroom 2.2 m under the tie beams, bench 3.55 m long. Turn the asset so that -Y faces the low sun: the louvres then throw bars of light over the bench.")

# ------------------------------------------------------------------ 096
LAMP_Z = 4.86                                                                  # lamp floor of the marker, shared with its glass
@lean(0.8)
def nav_marker(seed):
    """Day-mark: a slatted half disc standing on a horizon bar, built as four wings so it reads the same from every bearing."""
    b = Buf(); K = lambda *k: dict(seed=key_seed(seed, *k), **{**T_, "step": (.14, .05, .05)}); r = np.random.default_rng(seed)
    for z0, z1, R, k, n in ((-.10, .34, 1.02, 0, 8), (.34, .64, .74, 1, 8)):   # two rings of wedge stones
        for i in range(n):
            a0, a1 = (i + .5 * k) * 2 * math.pi / n, (i + 1 + .5 * k) * 2 * math.pi / n; p = np.array([(.16 * math.cos(a0), .16 * math.sin(a0)), (R * math.cos(a0), R * math.sin(a0)), (R * math.cos(a1), R * math.sin(a1)), (.16 * math.cos(a1), .16 * math.sin(a1))]); stone(b, inset_poly(p, .005), GROUND, z1 + r.uniform(-.004, .004), z1 - z0, LIME, key_seed(seed, "st", k, i), .045, rr=.022, dome=.006, amp=.005, freq=7, corner=.02, chips=.018, tilt=.006, wob=.01, moss=.30, wet=.12, grime=.55)
    turned(b, [(0, .30), (.150, .30), (.146, .9), (.130, 2.4), (.112, 4.2), (.108, 4.80), (0, 4.80)], seed + 1, n=56, checks=9, dens=.12, amp=.007, grime=.9); lathe(b, [(.145, .62), (.225, .62), (.225, .645), (.180, .665), (.168, .74), (.145, .745)], n=36, seed=3, grime=.8)
    for a in np.radians([90, 210, 330]):                                       # raking braces in iron shoes
        d = np.array([math.cos(a), math.sin(a), 0]); p0, p1 = d * .60 + (0, 0, .66), d * .10 + (0, 0, 2.05); beam(b, p0, p1, .11, .11, TIMBER, **K("rk", a)); R_ = rot("z", a); lobox(b, (.22, .20, .018), d * .60 + (0, 0, .648), R_, IRON, 4, .0005, .8); [plate(b, [p0 + d * u + R_[:, 1] * s * .062 + (0, 0, z) for u, z in ((-.09, -.01), (.08, -.01), (.045, .17), (-.10, .17))], R_[:, 1] * s, .008, IRON, 5, .8) for s in (-1, 1)]; [bolt(b, d * .60 + R_[:, 1] * s * .085 + d * u + (0, 0, .656), (0, 0, 1), .013) for s in (-1, 1) for u in (-.06, .06)]; bolt(b, p1 + d * .10 + (0, 0, -.02), d, .016)
    for z0 in np.arange(.95, 2.62, .30): x = .145 + .012 * (2.6 - z0) / 2; tube(b, [(-.150, -.06, z0), (-.150, -.21, z0), (-.140, -.232, z0), (.140, -.232, z0), (.150, -.21, z0), (.150, -.06, z0)], .011, IRON, 8, key_seed(seed, "rg", z0), grime=.6); [lobox(b, (.05, .008, .06), (s * .150, -.075, z0), rot("z", s * 1.1), IRON, 6, .0004, .8) for s in (-1, 1)]
    ZB, RD = 2.86, .92
    for a in np.radians([0, 90, 180, 270]):                                    # wings
        d = np.array([math.cos(a), math.sin(a), 0]); t = np.array([-d[1], d[0], 0]); P = lambda u, z, w=0.: d * u + t * w + np.array([0, 0, z])
        beam(b, P(.10, ZB), P(RD + .10, ZB), .075, .13, TIMBER, **K("hz", a)); beam(b, P(.10, ZB - .52), P(.66, ZB - .06), .07, .08, TIMBER, **K("wb", a))
        for u, zt in ((.20, ZB + .80), (.56, ZB + .66)): beam(b, P(u, ZB + .06), P(u, zt), .055, .055, TIMBER, up=d, **K("bt", a, u))
        beam(b, P(.115, ZB + .72), P(.30, ZB + .72), .07, .07, TIMBER, **K("ha", a)); bolt(b, P(.20, ZB, .038), t, .013); bolt(b, P(.56, ZB, .038), t, .013); zz = np.arange(.145, RD - .04, .148)
        for i, z in enumerate(zz): L = math.sqrt(max(RD ** 2 - (z + .02) ** 2, 0)); u1 = L * (1 + r.uniform(-.012, .006)); (u1 > .24) and (beam(b, P(.150, ZB + z, .040), P(u1, ZB + z + r.uniform(-.004, .004), .040), .022, .118, PAINT, key_seed(seed, "sl", a, i), step=(.10, .02, .03), r=.004, amp=.0016, chips=.008, bow=.002, grime=.45), nails(b, [P(u, ZB + z + q, .0515) for u in (.20, .56) if u < u1 - .02 for q in (-.03, .03)], t, .008, 7))
        beam(b, P(.10, ZB - .005, .050), P(RD + .13, ZB - .005, .050), .024, .15, PAINT, key_seed(seed, "hb", a), step=(.10, .02, .03), r=.004, amp=.0016, chips=.008, grime=.45)
    z = LAMP_Z; lathe(b, [(0, -.09), (.150, -.09), (.330, -.020), (.352, -.018), (.352, .012), (.330, .014), (0, .014)], (0, 0, z), n=40, seed=8, closed=False, grime=.6)
    for a in np.arange(4) * math.pi / 2 + .785: d = np.array([math.cos(a), math.sin(a), 0]); tube(b, [d * .105 + (0, 0, z - .34), d * .20 + (0, 0, z - .22), d * .29 + (0, 0, z - .03)], .012, IRON, 8, 9, grime=.6)
    for a in np.arange(8) * math.pi / 4 + .39: d = np.array([math.cos(a), math.sin(a), 0]); tube(b, [d * .300 + (0, 0, z), d * .306 + (0, 0, z + .16), d * .306 + (0, 0, z + .38), d * .290 + (0, 0, z + .56)], .0085, IRON, 8, 10, grime=.5)
    for zz_, R in ((.17, .306), (.38, .306)): loop(b, (0, 0, z + zz_), R, .0075, (0, 0, 1), IRON, 11, 40, 7)
    lathe(b, [(0, .545), (.318, .545), (.336, .535), (.342, .545), (.322, .565), (.205, .640), (.120, .720), (.082, .735), (.082, .790), (.105, .800), (.060, .860), (.018, .885), (.030, .915), (.020, .940), (0, .948)], (0, 0, z), n=40, mat=COPPER, seed=12, closed=False, grime=.35)
    lathe(b, [(0, .014), (.125, .014), (.130, .024), (.130, .085), (.112, .110), (.040, .125), (.032, .165), (.012, .170), (0, .170)], (0, 0, z), n=30, mat=COPPER, seed=13, closed=False, grime=.5); lathe(b, [(.168, .012), (.196, .012), (.196, .030), (.168, .030)], (0, 0, z), n=36, mat=COPPER, seed=14); lathe(b, [(.168, .505), (.196, .505), (.196, .530), (.168, .530)], (0, 0, z), n=36, mat=COPPER, seed=15); [rod(b, (.188 * math.cos(a), .188 * math.sin(a), z + .025), (.188 * math.cos(a), .188 * math.sin(a), z + .548), .006, COPPER, 16, 7) for a in np.arange(4) * math.pi / 2]
    b.paint(streaks([(.15 * math.cos(q), .15 * math.sin(q), LAMP_Z - .1, .7, .05) for q in (-2.2, -.6, 1.2)])); b.paint(lambda V, C: C + np.stack([.2 * sstep(.5, 0, V[:, 2]), .25 * sstep(.7, 0, V[:, 2]), .2 * sstep(1., 0, V[:, 2]), 0 * V[:, 0]], 1))
    return dict(buf=b, hulls=[disc_hull(1.02, -.10, .34), disc_hull(.74, .34, .64), disc_hull(.16, .64, 4.8), box_hull(-1.05, 1.05, -.10, .10, 2.78, 3.78), box_hull(-.10, .10, -1.05, 1.05, 2.78, 3.78), disc_hull(.35, 4.78, 5.8)], module=None, pivot="axis of the mast, z = 0 at grade (quay, breakwater crest or rock)", connections=[("lamp", (0, 0, LAMP_Z), (0, 0, 1))], view=dict(az=-78, eye=1.65, ground_z=0, fill=1.0), close=dict(at=(0, 0, 4.0), az=-74, pitch=2, dist=4.4),
        notes="5.8 m high. The day-mark is a red half disc over a horizon bar, a shape made for this world, not a real navigation code. Put ORRA-0096_NavigationMarker_LampGlass at the same transform; the light itself has to be added in Unreal at the 'lamp' connection.")

def nav_glass(seed):
    b = Buf(); z = LAMP_Z; lathe(b, [(.172, .030), (.180, .030), (.180, .505), (.172, .505)], (0, 0, z), n=36, mat=GLASS, seed=1, grime=0.); h = np.linspace(.19, .47, 15); prof = [(.060, h[0])] + [(.105 + .022 * math.sin(math.pi * (q - h[0]) / (h[-1] - h[0])) + (.010 if i % 2 else 0), q) for i, q in enumerate(h)] + [(.060, h[-1])]; lathe(b, prof, (0, 0, z), n=36, mat=GLASS, seed=2, grime=0.)
    return dict(buf=b, module=None, pivot="same origin as ORRA-0096_NavigationMarker", view=dict(az=-60, eye=.55, ground_z=LAMP_Z - .2, fill=1.25, refs=False, ground=False), close=dict(at=(0, 0, LAMP_Z + .27), az=-60, pitch=12, dist=.9), notes="Outer cylinder and ribbed lens on the M_BM_HarborGlass slot. No collision by design.")

# ------------------------------------------------------------------ 098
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

@lean(0.62)
def breakwater(seed):
    b = Buf(); L = 4.; r = np.random.default_rng(seed); g = Buf()
    # sea slope on -Y, crest, lee slope; rows are spaced along this line and staggered so blocks sit in the hollows
    line = np.array([(-5.35, BED), (-1.15, .42), (.95, .42), (4.90, BED)]); seg = np.linalg.norm(np.diff(line, axis=0), axis=1); s = np.r_[0, np.cumsum(seg)]; rows = np.linspace(.30, s[-1] - .30, 15)
    for i, q in enumerate(rows):
        k = min(int(np.searchsorted(s, q, "right")) - 1, 2); p = line[k] + (line[k + 1] - line[k]) * (q - s[k]) / seg[k]; tn = (line[k + 1] - line[k]) / seg[k]; nrm = np.array([-tn[1], tn[0]]); n = 3 if i % 3 != 1 else 4; ph = r.uniform(0, L / n) + (i % 2) * L / n / 2
        for j in range(n):
            sd = key_seed(seed, i, j); q_ = np.random.default_rng(sd); w = L / n * q_.uniform(.97, 1.12); d = q_.uniform(1.0, 1.26); h = q_.uniform(.72, 1.0); out = q_.uniform(-.10, .16) - (.32 if q_.random() < .10 else 0); x = (ph + (j + .5) * L / n + q_.uniform(-.08, .08)) % L; c2 = p + nrm * (out - h * .42) + tn * q_.uniform(-.07, .07); B = np.stack([(1, 0, 0), (0, tn[0], tn[1]), (0, nrm[0], nrm[1])], 1); R = B @ rot("z", q_.uniform(-.22, .22)) @ rot("x", q_.uniform(-.16, .16)) @ rot("y", q_.uniform(-.16, .16)); m = LIME
            armour(g, (x, c2[0], c2[1]), (w, d, h), R, m, sd, moss=.18)          # every block once: it juts out where the next copy leaves a pocket
    from mathutils.bvhtree import BVHTree
    tree = lambda q: (lambda V, F: BVHTree.FromPolygons(V.tolist(), [[int(i) for i in f if i >= 0] for f in F]))(*q.arrays()[:2]); bv = tree(g); W = []
    for k in range(400):                                                      # smaller rock, only where a ray finds a real hollow between the blocks
        q = r.uniform(.5, s[-1] - .5); x = r.uniform(.35, L - .35); i = min(int(np.searchsorted(s, q, "right")) - 1, 2); p = line[i] + (line[i + 1] - line[i]) * (q - s[i]) / seg[i]; tn = (line[i + 1] - line[i]) / seg[i]; nrm = np.array([-tn[1], tn[0]]); o = p + nrm * 1.5; hit = bv.ray_cast((x, *o), (0, *-nrm)); dep = (hit[3] if hit[0] is not None else 2.4) - 1.5
        if dep < .22 or len(W) >= 22 or any(np.hypot(x - a, q - c) < .55 for a, c in W): continue
        W.append((x, q)); z = min(r.uniform(.30, .46), dep + .12); c2 = p - nrm * (min(dep, .7) - z * .30); armour(g, (x, c2[0], c2[1]), (z * 1.3, z, z * .9), rot("z", r.uniform(0, 3.1)) @ rot("x", r.uniform(-.5, .5)), LIME, key_seed(seed, "w", k), moss=.18, step=.09)
    core_ = [np.array(q, float) for q in ([(-4.55, BED), (-.95, BED), (-.95, -.32)], [(-.95, BED), (.80, BED), (.80, -.32), (-.95, -.32)], [(.80, BED), (4.10, BED), (.80, -.32)])]; [prism(g, p, frame((L - .001, 0, 0), (1, 0, 0)), L - .002, BASALT, 3, grime=1., wet=.6) for p in core_]
    def sea(V, C):
        C = tide()(V, C); z = V[:, 2]; k = sstep(1.2, -1.2, V[:, 1]); C[:, 0] = np.maximum(C[:, 0], k * sstep(.45, -.35, z + .25 * noise3(V * 2.3, 31)) * .75); return C      # spray reaches higher on the sea side
    g.paint(sea); q = clusters(46, 8, (.09, .05), (.3, LOW - .2), (L - .3, HIGH - .2), seed + 9); yz = lambda z, sg: np.interp(z, line[:2, 1], line[:2, 0]) if sg < 0 else np.interp(z, line[:1:-1, 1], line[:1:-1, 0]); b.merge(g)
    bv = tree(b); P, N = [], []
    for k, (x, z) in enumerate(q):                                            # weed is rooted by ray on the real block faces
        sg = -1 if k % 4 else 1; hit = bv.ray_cast((float(x), sg * 9., float(z)), (0, -sg, 0))
        if hit[0] is not None and hit[1].y * sg > .25: P.append(np.array(hit[0]) + np.array(hit[1]) * .004); N.append(unit(np.array(hit[1]) * (1, 1, .3)))
    fronds(b, P, N, .26, .030, seed + 10); lx = np.random.default_rng(seed + 11); P, N = [], []
    for x, z in clusters(40, 14, (.10, .08), (.1, MEAN - .7), (L - .1, HIGH + .1), seed + 12):
        hit = bv.ray_cast((float(x), -9., float(z)), (0, 1, 0))
        if hit[0] is not None: P.append(np.array(hit[0])); N.append(np.array(hit[1]))
    barnacles(b, P, N, seed + 13, .014)
    hulls = [[(x, y, z) for x in (0, L) for y, z in q] for q in ([(-5.6, BED), (-1.25, .52), (-1.25, BED)], [(-1.25, BED), (-1.25, .52), (1.05, .52), (1.05, BED)], [(1.05, .52), (1.05, BED), (5.15, BED)])]
    return dict(buf=b, hulls=hulls, module=(4, 0, 0), tiles=("x",), pivot="start of the run on the crest line, z = 0 at quay level; open sea on -Y, harbour on +Y", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0))], view=dict(az=-60, eye=3.4, ground_z=BED, fill=.92), close=dict(at=(2., -1.6, -.1), az=-75, pitch=20, dist=4.), notes="Quarried armour blocks of about 1.0 to 1.5 m on a dark core. Nothing is cut at the border: blocks jut out of one end and the next copy leaves pockets for them, so the mesh is longer than its 4 m step and free ends look natural but show the dark core. Crest at about +0.45, about 2 m wide, sloped collision: not a comfortable path. The repeat shows after three or four copies in a row; turn or bury some.")

# ------------------------------------------------------------------ 099
@lean(0.5)
def observation_platform(seed):
    b = Buf(); D, S, H2 = 3., 14, 2.5; K = lambda *k: dict(seed=key_seed(seed, *k), **{**T_, "step": (.14, .06, .06)}); hy = 1.5; rs = H2 / S; tr = .28; run = (S - 1) * tr; r = np.random.default_rng(seed)
    n = split_len(D, .15, .20, r); x = 0.
    for i, w in enumerate(n): wd = w - r.uniform(.011, .019); block(b, (2 * hy - r.uniform(0, .02), wd, .05), (x + w / 2, r.uniform(-.006, .006), H2 - .025 + r.uniform(-.004, .001)), rot("z", math.pi / 2) @ rot("x", r.uniform(-.012, .012)), BLEACH, key_seed(seed, "pk", i), r=.008, step=(.13, .04, .03), amp=.0022, freq=12, chips=.008, bow=.005, grime=r.uniform(.25, .8)); edge_dirt(b, 0, x + w / 2, wd); nails(b, [(x + w / 2 + s * w * .26, y, H2 - .001) for y in (-1.36, -.70, 0, .70, 1.36) for s in (-1, 1)], seed=i); x += w
    for y in (-1.36, -.70, 0, .70, 1.36): beam(b, (.01, y, H2 - .135), (D - .01, y, H2 - .135), .09, .17, TIMBER, **K("jo", y))
    LX, LY = (.26, D - .26), (-1.24, 1.24)
    for x in LX: beam(b, (x, -hy + .02, H2 - .335), (x, hy - .02, H2 - .335), .18, .23, TIMBER, **K("gd", x))
    for x in LX:
        for y in LY: beam(b, (x, y, .24), (x, y, H2 - .44), .20, .20, TIMBER, **K("lg", x, y)); block(b, (.50, .50, .56), (x, y, -.02), mat=LIME, seed=key_seed(seed, "ft", x, y), r=.024, step=.055, amp=.006, chips=.022, moss=.4, grime=.6, wet=.1); [lobox(b, (.010, .07, .34), (x + s * .105, y, .40), X3, IRON, 3, .0005, .8) for s in (-1, 1)]; [bolt(b, (x + s * .110, y, z), (s, 0, 0), .013) for s in (-1, 1) for z in (.36, .50)]
        for s in (-1, 1): beam(b, (x, s * 1.12, H2 - 1.10), (x, s * .52, H2 - .45), .10, .11, TIMBER, **K("kb", x, s))
    for y in LY:                                                              # cross bracing on both flanks only, so one can walk through below
        s = math.copysign(1, y)
        for q, (za, zb) in ((.125, (.42, 1.96)), (-.125, (1.96, .42))): beam(b, (LX[0] - .10, y + s * q, za), (LX[1] + .10, y + s * q, zb), .045, .14, TIMBER, **K("xb", y, q)); [bolt(b, (xx, y + s * q + math.copysign(.023, s * q), zz), (0, math.copysign(1, s * q), 0), .014) for xx, zz in ((LX[0], za + (zb - za) * .04), (LX[1], za + (zb - za) * .96))]
    # stair on -X, open risers
    sy = .56; p0, p1 = np.array([-run - .26, 0, .0 - .02]), np.array([.0, 0, H2 - .02]); sl = (H2) / (run + tr); f = lambda x: H2 + x * sl
    for s in (-1, 1):
        beam(b, (-run - tr + .02, s * sy, .035), (-.005, s * sy, H2 - .185), .06, .27, TIMBER, **K("str", s)); block(b, (.42, .24, .16), (-run - tr + .10, s * sy, -.03), mat=LIME, seed=key_seed(seed, "sp", s), r=.016, step=.05, amp=.004, chips=.016, moss=.4, grime=.6)
    for k in range(1, S):
        z = H2 - k * rs; xc = -(k - .5) * tr; block(b, (2 * sy - .05, tr + .015, .045), (xc, 0, z - .0225), rot("z", math.pi / 2), BLEACH, key_seed(seed, "td", k), r=.009, step=(.10, .04, .03), amp=.002, chips=.008, bow=.003, grime=r.uniform(.3, .8)); [beam(b, (xc - .11, s * (sy - .048), z - .066), (xc + .11, s * (sy - .048), z - .066), .036, .042, TIMBER, key_seed(seed, "cl", k, s), step=(.2, .03, .03), r=.005, amp=.001, grime=.9) for s in (-1, 1)]; nails(b, [(xc + u, s * (sy - .10), z - .0005) for u in (-.07, .07) for s in (-1, 1)], seed=k)
    hulls = [box_hull(0, D, -hy, hy, H2 - .22, H2)] + [box_hull(x - .11, x + .11, y - .11, y + .11, -.3, H2 - .2) for x in LX for y in LY] + [[(x, y, z) for y in (-sy, sy) for x, z in ((-run - tr, .0), (0, H2), (0, H2 - .30), (-run - tr + .30, -.05))]]
    e = .075
    for i, (q0, q1, ps) in enumerate((((D - e, -hy + .002, H2), (D - e, hy - .002, H2), (.024, .345, .655, .976)), ((.0, -hy + e, H2), (D - .14, -hy + e, H2), (.027, .345, .69)), ((.0, hy - e, H2), (D - .14, hy - e, H2), (.027, .345, .69)), ((e, -hy + .14, H2), (e, -sy - .035, H2), (.93,)), ((e, sy + .035, H2), (e, hy - .14, H2), (.07,)))):
        if len(ps) > 1: hulls.append(rail_run(b, q0, q1, key_seed(seed, "r", i), ps, toe=True))
        if i in (1, 2): q0, q1 = np.array(q0), np.array(q1); ra = q0 + (q1 - q0) * .69; rb = np.array([D - .10, q0[1], H2]); fr_ = np.linspace(0, 1, 13)[:, None]; [tube(b, ra + (rb - ra) * fr_ + np.array([0, 0, 1.]) * (z - .11 * np.linalg.norm(rb - ra) * fr_ * (1 - fr_)), .0135, ROPE, 8, 5, grime=.5) for z in (.36, .68)]
        if len(ps) == 1: q0, q1 = np.array(q0), np.array(q1); pc = q0 + (q1 - q0) * ps[0]; beam(b, pc, pc + (0, 0, .99), .09, .09, BLEACH, up=(1, 0, 0), **{**K("gp", i), "grime": .5}); beam(b, q0 + (0, 0, 1.0145), q1 + (0, 0, 1.0145), .115, .071, BLEACH, **{**K("gt", i), "grime": .4}); o = q0 if i == 3 else q1; [tube(b, [o + (0, 0, z), (o + pc) / 2 + (0, 0, z - .02), pc + (0, 0, z)], .0135, ROPE, 8, 6, grime=.5) for z in (.36, .68)]; hulls.append([tuple(p + (u, 0, z)) for p in (q0, q1) for u in (-.05, .05) for z in (0, 1.05)])
    for s in (-1, 1):
        q0, q1 = np.array([-run - tr + .10, s * (sy + .078), f(-run - tr + .10)]), np.array([.035, s * (sy + .078), H2 + .01]); hulls.append(rail_run(b, q0, q1, key_seed(seed, "sr", s), (.03, .34, .66, .955), h=1.0, rope=False, mids=(.50,), foot=.24))
    lx = D - .46; beam(b, (lx, 0, H2), (lx, 0, H2 + .92), .13, .13, TIMBER, up=(1, 0, 0), **K("lp")); [beam(b, (lx + u * .05, v * .05, H2 + .05), (lx + u * .24, v * .24, H2 + .035), .06, .07, TIMBER, **K("lf", u, v)) for u, v in ((1, 0), (-1, 0), (0, 1), (0, -1))]; T = rot("y", -.42); c = np.array([lx - .02, 0, H2 + .965]); block(b, (.62, .46, .045), c, rot("z", math.pi / 2) @ np.eye(3) if False else np.stack([(0, 1, 0), -T[:, 0], T[:, 2]], 1), BLEACH, key_seed(seed, "lt"), r=.010, step=(.08, .04, .03), amp=.002, chips=.008, grime=.5)
    nz = T[:, 2]; lathe(b, [(0, 0), (.165, 0), (.170, .004), (.168, .010), (.150, .012), (.146, .009), (0, .009)], c + nz * .022, nz, 48, COPPER, 9, closed=False, grime=.4); pc = c + nz * .032; [lobox(b, (.095, .007, .004), pc + T @ np.array([math.cos(a) * .092, math.sin(a) * .092, 0]), T @ rot("z", a), COPPER, 10, .0002, .1) for a in np.linspace(-1.2, 1.2, 7)]; prism(b, np.array([(0, 0), (.13, 0), (.005, .075)]), (pc + T @ np.array([-.03, -.004, -.003]) + T[:, 1] * .006, np.stack([T[:, 0], T[:, 2], -T[:, 1]], 1)), .008, COPPER, 11, grime=.2)
    b.paint(lambda V, C: C + np.stack([.2 * sstep(.3, 0, V[:, 2]), .35 * sstep(.5, .1, V[:, 2]), .25 * sstep(.9, .1, V[:, 2]), 0 * V[:, 0]], 1))
    return dict(buf=b, hulls=hulls, module=None, pivot="stair-side edge of the deck on the centre line, z = 0 at grade; stair falls along -X, view side is +X", connections=[("stair foot", (-round(run + tr, 3), 0, 0), (-1, 0, 0)), ("deck", (0, 0, 2.5), (-1, 0, 0))], view=dict(az=-68, eye=1.65, ground_z=0, fill=.90), close=dict(at=(2.2, -.6, 3.1), az=-125, pitch=16, dist=3.), notes="Deck 3 x 3 m at 2.5 m, 14 risers of 0.179 m, treads 0.28 m, stair 1.12 m wide, rail 1.05 m. A copper sighting dial on a lectern marks the fixed sun; its rays carry no letters or figures. Headroom under the deck 2.05 m at the girders.")

# ------------------------------------------------------------------ 100
@lean(1)
def fish_station(seed):
    b = Buf(); K = lambda *k: dict(seed=key_seed(seed, *k), **{**T_, "step": (.12, .045, .045)}); H = .90; r = np.random.default_rng(seed)
    for x in (-.80, .12): block(b, (.18, .62, .80), (x, .02, .39), mat=LIME, seed=key_seed(seed, "ch", x), r=.020, step=.045, amp=.006, chips=.018, moss=.25, grime=.6, wet=.15)
    q = Buf(); block(q, (1.24, .80, .095), (-.36, 0, H - .0475), mat=BASALT, seed=seed + 1, r=.013, step=(.045, .035, .04), amp=.0022, freq=7, chips=.012, grime=.35, wet=.5); gut = lambda V: np.exp(-((V[:, 1] + .30) / .030) ** 2) * (V[:, 0] > -.90); b.merge(q.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .016 * gut(V) * sstep(H - .05, H - .01, V[:, 2]) - .010 * np.exp(-(((V[:, 0] + .45) / .28) ** 2 + ((V[:, 1] + .04) / .17) ** 2)) * sstep(H - .05, H - .01, V[:, 2])]))
    x0, x1, y0, y1, z0, z1, w = .27, 1.0, -.40, .40, .56, .93, .075                # cut-stone trough: four walls, sloped floor, copper strainer and waste pipe
    for a, c, d in (((x0 + x1) / 2, y0 + w / 2, (x1 - x0, w, z1 - z0)), ((x0 + x1) / 2, y1 - w / 2, (x1 - x0, w, z1 - z0))): block(b, d, (a, c, (z0 + z1) / 2), mat=LIME, seed=key_seed(seed, "tw", c), r=.013, step=.035, amp=.0028, chips=.012, moss=.2, grime=.5, wet=.45)
    for a in (x0 + w / 2, x1 - w / 2): block(b, (y1 - y0 - 2 * w + .012, w, z1 - z0 - .004), (a, 0, (z0 + z1) / 2 - .002), rot("z", math.pi / 2), LIME, key_seed(seed, "tx", a), r=.013, step=.035, amp=.0028, chips=.012, moss=.2, grime=.5, wet=.45)
    q = Buf(); cx = .64; block(q, (x1 - x0 - .06, y1 - y0 - .06, .10), ((x0 + x1) / 2, 0, z0 + .055), mat=LIME, seed=seed + 2, r=.006, step=.035, amp=.002, grime=.7, wet=.9, moss=.2); b.merge(q.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .020 * np.exp(-((V[:, 0] - cx) ** 2 + V[:, 1] ** 2) / .03) * (V[:, 2] > z0 + .07)]))
    lathe(b, [(.0, -.012), (.052, -.012), (.056, -.004), (.050, .002), (0, .004)], (cx, 0, z0 + .092), n=26, mat=COPPER, seed=3, closed=False, grime=.5); [rod(b, (cx + .030 * math.cos(a), .030 * math.sin(a), z0 + .0935), (cx + .030 * math.cos(a), .030 * math.sin(a), z0 + .0965), .0065, GRIT, 4, 8, grime=1.) for a in np.arange(6) * math.pi / 3]
    tube(b, [(cx, 0, z0 + .05), (cx, 0, .34), (cx, -.004, .30), (cx, -.03, .265), (cx, -.075, .250), (cx, -.40, .215)], .024, COPPER, 14, 5, grime=.5); [lathe(b, [(.020, -.012), (.031, -.012), (.031, .012), (.020, .012)], c, ax, 18, COPPER, 6) for c, ax in (((cx, 0, z0 - .010), (0, 0, 1)), ((cx, -.10, .2473), (0, 1, .108)), ((cx, 0, .37), (0, 0, 1)))]; block(b, (.62, .60, .56), (cx, .06, .28), mat=LIME, seed=seed + 4, r=.02, step=.05, amp=.006, chips=.018, moss=.3, grime=.6, wet=.2) if False else [block(b, (.13, .56, .57), (x, .05, .275), mat=LIME, seed=key_seed(seed, "tp", x), r=.018, step=.045, amp=.005, chips=.016, moss=.3, grime=.6, wet=.2) for x in (x0 + .085, x1 - .085)]
    for a, c, _, _, sid in courses(2.1, [.30], .45, .7, key_seed(seed, "gt"), 0, 0, False, -1.05): g = Buf(); block(g, (c - a - .008, .30, .14), ((a + c) / 2, -.60, -.028), mat=LIME, seed=sid, r=.012, step=(.05, .024, .05), amp=.003, chips=.012, moss=.35, grime=.6, wet=.6); b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .038 * np.clip(1 - ((V[:, 1] + .60) / .105) ** 2, 0, 1) * (V[:, 2] > 0)]))   # floor gutter that carries the waste away
    block(b, (.68, .42, .038), (-.45, -.02, H + .0135), mat=BLEACH, seed=seed + 5, r=.008, step=(.05, .03, .03), amp=.0014, chips=.006, grime=.55, wet=.2); [lobox(b, (.030, .40, .012), (-.45 + s * .28, -.02, H + .035), X3, TIMBER, 6, .0006, .8) for s in ()]
    for x in (-.93, .95): beam(b, (x, .455, -.05), (x, .455, 1.70), .085, .085, TIMBER, up=(0, 1, 0), **K("ps", x))
    for i, z in enumerate((.985, 1.125, 1.265)): beam(b, (-.98, .400, z), (1.0, .400, z), .026, .132, BLEACH, key_seed(seed, "bb", i), step=(.14, .03, .04), r=.005, amp=.002, chips=.007, bow=.003, grime=.6)
    nails(b, [(x + u, .386, z) for x in (-.93, .95) for u in (-.015, .02) for z in (.985, 1.125, 1.265)], (0, -1, 0), .008, 7); beam(b, (-1.06, .455, 1.70), (1.08, .455, 1.70), .10, .075, TIMBER, **K("hd"))
    ry, rz = .345, 1.30                                                       # slotted rack, left empty; wooden scrapers and a brush hang beside it
    for y in (ry - .030, ry + .026): beam(b, (-.82, y, rz), (-.06, y, rz), .018, .055, TIMBER, key_seed(seed, "rk", y), step=(.12, .02, .03), r=.004, amp=.001, chips=.004, grime=.8)
    [lobox(b, (.020, .040, .050), (x, ry - .002, rz), X3, TIMBER, 8, .0008, .8) for x in np.linspace(-.81, -.07, 9)]; lobox(b, (.78, .072, .014), (-.44, ry - .002, rz - .165), X3, TIMBER, 9, .001, .8); [beam(b, (x, ry + .030, rz - .18), (x, ry + .030, rz + .03), .030, .020, TIMBER, key_seed(seed, "ru", x), up=(0, 1, 0), step=.1, r=.003, amp=.0008, grime=.8) for x in (-.80, -.08)]
    for x, L, k in ((.10, .27, 0), (.205, .23, 1)):
        rod(b, (x, .388, 1.300), (x, .335, 1.306), .007, TIMBER, 10, 8); p = np.array([(-.012, 0), (.012, 0), (.013, -L * .5), (.040, -L * .62), (.043, -L), (-.043, -L), (-.040, -L * .62), (-.013, -L * .5)]); [prism(b, z_, frame((x, .352, 1.318), (0, -1, 0)), .012, BLEACH, key_seed(seed, "sc", k), uvang=math.pi / 2, grime=.6) for z_ in (np.array([p[2], p[1], p[0], p[7]])[::1], np.array([p[6], p[5], p[4], p[3], p[2], p[7]]))]
    rod(b, (.33, .388, 1.300), (.33, .335, 1.306), .007, TIMBER, 11, 8); block(b, (.23, .055, .026), (.33, .352, 1.185), rot("y", math.pi / 2), BLEACH, seed + 8, r=.008, step=.04, amp=.001, grime=.6); br = np.random.default_rng(4); [lobox(b, (.004, .030, .004), (.33 + u, .326, 1.10 + v), X3, ROPE, 12, .0008, .7) for u in np.linspace(-.020, .020, 6) for v in np.linspace(-.03, .10, 14)]; loop(b, (.33, .345, 1.306), .012, .002, (0, 1, 0), ROPE, 13, 12, 5)
    sx = .68; tube(b, [(sx, .52, -.05), (sx, .52, .7), (sx, .52, 1.30), (sx, .515, 1.36), (sx, .49, 1.41), (sx, .44, 1.435), (sx, .24, 1.435), (sx, .17, 1.425), (sx, .115, 1.385), (sx, .095, 1.33), (sx, .092, 1.23)], .0185, COPPER, 14, 14, grime=.4)       # spout and screw valve
    lathe(b, [(.015, 0), (.0275, 0), (.0275, .035), (.022, .042), (.015, .042)], (sx, .092, 1.205), n=20, mat=COPPER, seed=15); lathe(b, [(0, -.032), (.032, -.030), (.036, -.012), (.036, .012), (.032, .030), (0, .032)], (sx, .30, 1.435), (0, 1, 0), 20, COPPER, 16, closed=False, grime=.5); rod(b, (sx, .30, 1.45), (sx, .30, 1.545), .008, COPPER, 17, 10); loop(b, (sx, .30, 1.540), .048, .007, (0, 0, 1), IRON, 18, 26, 8); [rod(b, (sx - .046 * math.cos(a), .30 - .046 * math.sin(a), 1.540), (sx + .046 * math.cos(a), .30 + .046 * math.sin(a), 1.540), .0045, IRON, 19, 6) for a in (.3, 1.35, 2.4)]
    for z in (.34, 1.16): lobox(b, (.075, .008, .030), (sx, .5465, z), X3, IRON, 20, .0004, .8) if z < .5 else lobox(b, (.075, .008, .030), (sx, .4965, z), X3, IRON, 20, .0004, .8)
    bx, by = -.33, -.02; pr = [(0, .030), (.128, .030), (.128, .0), (.142, .0), (.165, .290), (.153, .290), (.139, .045), (0, .045)]; lathe(b, pr, (bx, by, -.012 + .012), n=66, mat=TIMBER, seed=21, closed=False, along=True, rfn=lambda th, rr: rr - .003 * (np.abs((th * 11 / math.pi) % 1 - .5) > .42) * (rr > .135), grime=.9, wet=.2); band(b, .1455, .045, .072, .004, 22, (bx, by, 0)); band(b, .1595, .215, .242, .004, 23, (bx, by, 0)); tube(b, [(bx - .163, by, .262), (bx - .178, by - .01, .30), (bx - .150, by - .055, .345), (bx, by - .115, .372), (bx + .150, by - .055, .345), (bx + .178, by - .01, .30), (bx + .163, by, .262)], .0075, ROPE, 8, 24)
    b.paint(streaks([(cx, -.40, .20, .2, .06), (sx, .48, 1.1, .5, .04)])); b.paint(lambda V, C: C + np.stack([.35 * sstep(.35, 0, V[:, 2]), .35 * sstep(.45, 0, V[:, 2]), .2 * sstep(.4, 0, V[:, 2]), 0 * V[:, 0]], 1))
    return dict(buf=b, hulls=[box_hull(-.99, 1.0, -.40, .40, 0, .93), box_hull(-1.0, 1.02, .38, .54, 0, 1.74), box_hull(-1.05, 1.05, -.75, -.45, -.098, .04)], module=(2, 0, 0), tiles=(), pivot="centre of the bench, z = 0 at grade; the worker stands on -Y", connections=[("waste", (1.05, -.60, .0), (1, 0, 0))], view=dict(az=-68, eye=1.6, ground_z=0, fill=.74), close=dict(at=(.25, -.05, 1.0), az=-78, pitch=26, dist=1.7), notes="Basalt slab with a drip groove, stone trough with strainer and waste pipe into a floor gutter, spout with a screw valve, empty slotted rack, wooden scrapers and a brush. No blades. Bucket is part of the mesh.")

# =====================================================================================
# Assembly pictures: every piece is placed from the connection points in the manifest, nothing by eye
# =====================================================================================
class Yard:
    def __init__(s, objs, man): s.o = {k.split("_", 1)[1]: v for k, v in objs.items()}; s.c = {e["name"].split("_", 1)[1]: {c["name"]: (np.array(c["pos_m"], float), np.array(c["dir"], float)) for c in e["snap"]["connections"]} for e in man["assets"]}; s.placed = []
    def put(s, n, yaw=0., at=(0, 0, 0)):
        o = bpy.data.objects.new("ASM", s.o[n].data); o.location = at; o.rotation_euler = (0, 0, yaw); bpy.context.scene.collection.objects.link(o); s.placed.append(o); return n, yaw, np.array(at, float)
    def point(s, h, conn): n, yaw, at = h; p, d = s.c[n][conn]; R = rot("z", yaw); return at + R @ p, R @ d
    def snap(s, h, conn, n, own):
        """Places n so that its connection `own` meets connection `conn` of the placed piece h: same point, opposite direction."""
        P, D = s.point(h, conn); p, d = s.c[n][own]; yaw = 0. if abs(D[2]) > .9 else math.atan2(-D[1], -D[0]) - math.atan2(d[1], d[0]); return s.put(n, yaw, P - rot("z", yaw) @ p)
    def shoot(s, path, cam, look, lens=30, land=None):
        for o in bpy.context.scene.objects:
            if o.type == "MESH": o.hide_render = o not in s.placed
        def plane(x0, x1, y0, y1, z, m): me = bpy.data.meshes.new("ASM_P"); me.from_pydata([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [], [(0, 1, 2, 3)]); me.materials.append(m); o = bpy.data.objects.new("ASM_P", me); bpy.context.scene.collection.objects.link(o); return o
        def wall(x0, x1, y, z, m): o = plane(x0, x1, y, y, z, m); o.data.vertices[0].co.z = o.data.vertices[1].co.z = -4.5; return o
        w = bpy.data.materials.get("ASM_Water") or bpy.data.materials.new("ASM_Water"); w.use_nodes = True; nt = w.node_tree; P = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"); P.inputs["Base Color"].default_value = (.03, .06, .065, 1); P.inputs["Roughness"].default_value = .12; P.inputs["Alpha"].default_value = .88
        if not P.inputs["Normal"].links: nz, bp = nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeBump"); nz.inputs["Scale"].default_value = 60.; nz.inputs["Detail"].default_value = 3.; bp.inputs["Strength"].default_value = .25; bp.inputs["Distance"].default_value = .05; nt.links.new(nz.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs[0], P.inputs["Normal"])
        ex = [plane(-70, 70, -70, 70, MEAN, w), plane(-70, 70, -70, 70, -4.4, bpy.data.materials["PV_Grey"])] + ([plane(*land, bpy.data.materials["PV_Grey"]), wall(*land[:3], land[4], bpy.data.materials["PV_Grey"])] if land else []); f = bpy.data.objects["PV_Figure"]; f.hide_render = False
        c = bpy.data.objects["PV_Cam"]; c.data.lens = lens; c.location = cam; c.rotation_euler = (core.Vector(look) - core.Vector(cam)).to_track_quat("-Z", "Y").to_euler(); bpy.context.scene.render.filepath = path; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("assembly", os.path.basename(path), len(s.placed), "pieces", flush=True); [bpy.data.objects.remove(o) for o in ex]
    def clear(s): [bpy.data.objects.remove(o) for o in s.placed]; s.placed = []

def assemble(objs, B):
    man = B.manifest; Y = Yard(objs, man); out = f"{B.out}/previews"; core.setup_render(960, 600, 14, B.a.threads) if "PV_Cam" not in bpy.data.objects else None; fig = bpy.data.objects["PV_Figure"]
    need = {"TimberWharfDeck", "TimberWharfDeck_PileBent", "QuayWall", "AccessGangway", "ServiceStaircase", "FloatingPontoon", "PierRailing", "MooringPost"}
    if need <= set(Y.o):
        q0 = Y.put("QuayWall", 0, (0, 0, 0)); q1 = Y.snap(q0, "end", "QuayWall", "start"); q2 = Y.snap(q1, "end", "QuayWall", "start"); Y.snap(q0, "start", "QuayWall", "end")
        d = Y.snap(q0, "water side", "TimberWharfDeck", "shore"); [Y.snap(d, f"bent {k}", "TimberWharfDeck_PileBent", "deck") for k in (1, 2)]; [Y.snap(d, k, "PierRailing", "deck edge") for k in ("rail x-1", "rail x-2", "rail x+1", "rail x+2")]
        g = Y.snap(d, "sea", "AccessGangway", "shore"); p = Y.snap(g, "float", "FloatingPontoon", "gangway"); [Y.put("MooringPost", .7 * k, (*Y.point(p, f"guide post {k}")[0][:2], 0)) for k in (1, 2)]; Y.snap(q1, "water side", "ServiceStaircase", "quay"); fig.location = (1.2, -2.2, 0)
        assert abs(p[2][2] - MEAN) < 1e-6, "the pontoon does not float at mean water level"
        Y.shoot(f"{out}/_assembly_harbor.png", (17.5, -21., 5.0), (2.0, -8.6, -1.6), 30, (-4, 12, .96, 30, -.015)); Y.shoot(f"{out}/_assembly_harbor_eye.png", (5.6, 2.6, 1.7), (1.6, -8., -.7), 24, (-4, 12, .96, 30, -.015)); Y.clear()
    if {"SlipwayRamp_Upper", "SlipwayRamp_Tidal", "BreakwaterSegment", "NavigationMarker"} <= set(Y.o):
        s0 = Y.put("SlipwayRamp_Upper", -math.pi / 2, (0, 0, 0)); s1 = Y.snap(s0, "lower", "SlipwayRamp_Upper", "upper"); s2 = Y.snap(s1, "lower", "SlipwayRamp_Tidal", "upper"); s3 = Y.snap(s2, "lower", "SlipwayRamp_Tidal", "upper"); Y.snap(s3, "lower", "SlipwayRamp_Tidal", "upper")
        b0 = Y.put("BreakwaterSegment", math.pi / 2, (12, -20, 0)); b1 = Y.snap(b0, "end", "BreakwaterSegment", "start"); b2 = Y.snap(b1, "end", "BreakwaterSegment", "start"); Y.snap(b2, "end", "BreakwaterSegment", "start"); Y.put("NavigationMarker", 0, (11.9, -17.2, .30)); fig.location = (.6, -3, -.375)
        Y.shoot(f"{out}/_assembly_shore.png", (-9., -23., 4.4), (4.5, -9.5, -.9), 28, (-30, 40, -.2, 30, -.02)); Y.clear()

class HarborBatch(Batch):
    def write(s, entries, partial):
        super().write(entries, partial); s.manifest["two_sided"] = [WEED]; json.dump(s.manifest, open(f"{s.out}/manifest.json", "w", encoding="utf-8"), indent=1)

import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
def main():
    B = HarborBatch("Batch_004", CAT, __file__); A = "alternate"; C = "companion"
    B.add(81, "TimberWharfDeck", "Modular timber wharf deck", CAT, wharf_deck)
    B.add(81, "TimberWharfDeck_PileBent", "Modular timber wharf deck", CAT, pile_bent, role=C)
    B.add(82, "QuayWall", "Cut-stone quay wall", CAT, quay_wall)
    B.add(83, "MooringPost", "Weathered mooring post", CAT, mooring_post)
    B.add(84, "MooringRing", "Iron mooring ring assembly", CAT, mooring_ring)
    B.add(85, "TimberBollard", "Timber bollard", CAT, timber_bollard)
    B.add(86, "AccessGangway", "Harbor access gangway", CAT, gangway)
    B.add(87, "ServiceStaircase", "Harbor service staircase", CAT, service_stair)
    B.add(88, "FloatingPontoon", "Small floating pontoon", CAT, pontoon)
    B.add(89, "SlipwayRamp_Upper", "Stone slipway ramp", CAT, slipway)
    B.add(89, "SlipwayRamp_Tidal", "Stone slipway ramp", CAT, slipway, role=A, tidal=True)
    B.add(90, "BoatCradle", "Wooden boat cradle", CAT, boat_cradle)
    B.add(91, "NetDryingRack", "Covered net-drying rack", CAT, net_rack)
    B.add(92, "CargoWinch", "Hand-powered cargo winch", CAT, cargo_winch)
    B.add(93, "CraneLatticeFrame", "Harbor crane lattice frame", CAT, crane_frame)
    B.add(94, "StorageShed", "Harbor storage shed module", CAT, storage_shed)
    B.add(95, "FerryShelter", "Ferry waiting shelter", CAT, ferry_shelter)
    B.add(96, "NavigationMarker", "Harbor navigation marker", CAT, nav_marker)
    B.add(96, "NavigationMarker_LampGlass", "Harbor navigation marker", CAT, nav_glass, role=C, lod="No Nanite (translucent). 1 LOD, cull with the marker.")
    B.add(97, "PierRailing", "Pier safety railing", CAT, pier_railing)
    B.add(98, "BreakwaterSegment", "Wave-battered breakwater segment", CAT, breakwater)
    B.add(99, "ObservationPlatform", "Coastal observation platform", CAT, observation_platform)
    B.add(100, "FishCleaningStation", "Fish-cleaning station", CAT, fish_station)
    objs = B.run()
    if ASSEMBLY: assemble(objs, B)
    return objs

if __name__ == "__main__": main()
