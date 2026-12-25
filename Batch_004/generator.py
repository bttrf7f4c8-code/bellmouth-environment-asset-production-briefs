#!/usr/bin/env python3
"""ORRA Batch_004 - Harbor and coastal structures, ORRA-0081 to ORRA-0100 (variant V1, standard harbor module).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 81,97  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR  --assembly

HARBOR DATUM (every asset except the pontoon): z = 0 is the quay and wharf walking surface.
    high water -0.9   mean water -1.6   low water -2.4   seabed reference -4.0
The pontoon floats, so its own z = 0 is the waterline (place it at -1.6 for mean water).
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ASSEMBLY = "--assembly" in sys.argv
if ASSEMBLY: sys.argv.remove("--assembly")
import orra_core as core
from orra_core import *

CAT = "Harbor and coastal structures"
HIGH, MEAN, LOW, BED = -.9, -1.6, -2.4, -4.
X3, Y3, Z3 = np.eye(3)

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
    red = ramp(np.clip(.5 + .35 * lo + .25 * g + .2 * fine, 0, 1), [(0, (.335, .105, .075)), (.5, (.475, .165, .115)), (1, (.585, .255, .18))]); red = mix(red, col(.66, .40, .33), sstep(.1, .6, fbm(n, 5, 7, 4, 417)) * .30)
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

def lathe(b, prof, O=(0, 0, 0), axis=(0, 0, 1), n=24, mat=IRON, seed=0, closed=True, rfn=None, wet=0., moss=0., grime=.5, along=False):
    """Revolve (r, z) points about `axis` through O. List the profile counter-clockwise in the (r, z) plane (outer wall going up).
    rfn(theta, r) -> r lets gear teeth or barrel staves modulate the radius. along=True runs the texture's U along the axis (timber)."""
    P = np.asarray(prof, float); m = len(P); n = max(6, int(round(n * max(DETAIL, .5)))); th = np.arange(n) * 2 * np.pi / n; R = basis(axis); rg = np.random.default_rng(seed); T = TILE_M[mat]
    rr = np.repeat(P[None, :, 0], n, 0); rr = rfn(th[:, None], rr) if rfn is not None else rr; V = np.stack([rr * np.cos(th)[:, None], rr * np.sin(th)[:, None], np.repeat(P[None, :, 1], n, 0)], -1).reshape(-1, 3)
    pole = P[:, 0] < 1e-9; vid = lambda i, j: np.where(pole[j], j, (i % n) * m + j); F, U = [], []; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([P, P[:1]]), axis=0), axis=1))]; rm = max(P[:, 0].mean(), .5 * P[:, 0].max()); o = rg.random(2); i = np.arange(n)
    for j in range(m if closed else m - 1):
        k = (j + 1) % m
        if pole[j] and pole[k]: continue
        q = np.stack([vid(i, np.full(n, j)), vid(i + 1, np.full(n, j)), vid(i + 1, np.full(n, k)), vid(i, np.full(n, k))], 1); c0, c1 = i / n * 2 * np.pi * rm, (i + 1) / n * 2 * np.pi * rm; flat = abs(P[k, 1] - P[j, 1]) < .25 * abs(P[k, 0] - P[j, 0])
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

def fronds(b, P, N, L, W, seed, spread=.5):
    """Hanging weed ribbons rooted at P on surfaces with normals N. Front and back faces are both modelled."""
    P, N = np.asarray(P, float), np.asarray(N, float); n = len(P); rg = np.random.default_rng(seed); m = 5; L = np.broadcast_to(L, (n,)) * rg.uniform(.6, 1.25, n); W = np.broadcast_to(W, (n,)) * rg.uniform(.7, 1.3, n); t = np.linspace(0, 1, m); S = np.cross(N, [0, 0, 1.]); S /= np.maximum(np.linalg.norm(S, axis=1), 1e-6)[:, None]
    drift = rg.uniform(-spread, spread, n)[:, None] * t ** 1.3 + .10 * np.sin(t * 7 + rg.uniform(0, 6, n)[:, None]) * t; out = .012 + .030 * np.sin(np.pi * np.minimum(t * 1.2, 1)) * rg.uniform(.4, 1.5, n)[:, None]; ctr = P[:, None] + N[:, None] * out[..., None] + S[:, None] * (drift * L[:, None])[..., None] - np.array([0, 0, 1.]) * (t * L[:, None])[..., None]
    w = W[:, None] * np.array([.55, 1., .9, .7, .15]) / 2; tw = rg.uniform(-.5, .5, n)[:, None] * t; side = S[:, None] * np.cos(tw)[..., None] + N[:, None] * np.sin(tw)[..., None]; V = np.stack([ctr - side * w[..., None], ctr + side * w[..., None]], 2).reshape(-1, 3)
    i, k = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(m - 1), indexing="ij")]; a = i * m * 2 + k * 2; F = np.stack([a, a + 2, a + 3, a + 1], 1); tl = np.outer(L, t); u = lambda kk, s: np.stack([tl[i, kk], s * W[i]], 1) / TILE_M[WEED] + rg.random(2) * 0 + np.c_[i * .37, i * .61] % 1
    U = np.stack([u(k, 0), u(k + 1, 0), u(k + 1, 1), u(k, 1)], 1); C = np.zeros((len(V), 4)); C[:, 0] = .75; C[:, 2] = .25; C[:, 3] = np.repeat(rg.random(n), m * 2); b.add(V, F, U, C, WEED); b.add(V, F[:, ::-1], U[:, ::-1], C, WEED); return b

def barnacles(b, P, N, seed, r=.010):
    P, N = np.asarray(P, float), np.asarray(N, float); n = len(P); rg = np.random.default_rng(seed); R = r * rg.uniform(.5, 1.3, n); a = np.arange(6) * np.pi / 3; A = np.cross(N, [0, 0, 1.]); A /= np.maximum(np.linalg.norm(A, axis=1), 1e-6)[:, None]; B = np.cross(N, A)
    ring = lambda k, h: (P[:, None] + (A[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None]) * (R * k)[:, None, None] + N[:, None] * (R * h)[:, None, None]); V = np.concatenate([ring(1, -.2), ring(.5, .85), ring(.28, .55)], 1).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(6), indexing="ij")]; k = (j + 1) % 6; Fs = [np.stack([i * 18 + o + j, i * 18 + o + k, i * 18 + o + 6 + k, i * 18 + o + 6 + j], 1) for o in (0, 6)]; F = np.vstack(Fs)
    U = V[F][..., [0, 2]] / 2 + V[F][..., [1]] / 2; C = np.tile([.2, 0, .1, 0], (len(V), 1)).astype(float); C[:, 3] = np.repeat(rg.uniform(.7, 1, n), 18); C[np.arange(len(V)) % 18 >= 12, 2] = 1.; return b.add(V, F, U, C, LIME)

def pile_growth(b, p0, p1, r, seed, n=26, nb=90, lo=LOW - .5, hi=HIGH - .15):
    """Weed and barnacles on a pile, only between the tide levels."""
    rg = np.random.default_rng(seed); p0, p1 = np.asarray(p0, float), np.asarray(p1, float); B = basis(p1 - p0); L = p1 - p0
    def spots(k, za, zb, bias): z = za + (zb - za) * rg.random(k) ** bias; a = rg.uniform(0, 6.283, k); N = np.cos(a)[:, None] * B[:, 0] + np.sin(a)[:, None] * B[:, 1]; t = (z - p0[2]) / L[2]; return p0 + L * t[:, None] + N * r * (1 + .1 * (1 - t))[:, None], N
    P, N = spots(n, lo, hi - .25, .8); P = np.repeat(P, 5, 0) + rg.normal(0, .022, (n * 5, 3)); fronds(b, P, np.repeat(N, 5, 0), .24, .026, seed); P, N = spots(nb, MEAN - .5, hi + .1, .7); return barnacles(b, P, N, seed + 1)

def tide(off=0., bleach=1.):
    """Vertex paint from the harbor datum: wet and dark below high water, algae band between the tides, splash grime above. off is added to z."""
    def fn(V, C):
        z = V[:, 2] + off + .13 * noise3(V * (1.7, 1.7, .6), 77) + .05 * noise3(V * 7, 78); wet = sstep(HIGH + .16, HIGH - .16, z); alg = sstep(HIGH + .12, HIGH - .30, z) * (1 - .7 * sstep(LOW + .3, LOW - .5, z)); C = C.copy()
        C[:, 0] = np.maximum(C[:, 0], wet * .92); C[:, 1] = np.maximum(C[:, 1] * (1 - wet), alg * np.clip(.50 + .55 * noise3(V * 4.5, 79), 0, .9)); C[:, 2] = np.clip(C[:, 2] + .35 * sstep(-.15, HIGH, z) * (1 - .4 * wet), 0, 1); return C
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
    S, P = np.atleast_2d(np.asarray(S, float)), np.atleast_2d(np.asarray(P, float)); n = len(P); S = np.broadcast_to(S, (n, 3)); Rs = np.broadcast_to(np.asarray(Rs, float), (n, 3, 3)); rg = np.random.default_rng(seed); c = np.array([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)])
    L = c[None] * S[:, None] + rg.uniform(-jit, jit, (n, 8, 3)); V = (np.einsum("nij,nkj->nki", Rs, L) + P[:, None]).reshape(-1, 3); f = np.array([(1, 5, 7, 3), (0, 2, 6, 4), (0, 4, 5, 1), (2, 3, 7, 6), (4, 6, 7, 5), (0, 1, 3, 2)]); ax = [(0, 1), (0, 1), (0, 2), (0, 2), (1, 2), (1, 2)]; o = rg.random((n, 1, 1, 2)) * 5
    F = (f[None] + np.arange(n)[:, None, None] * 8).reshape(-1, 4); U = np.stack([L[:, q][..., list(a)] for q, a in zip(f, ax)], 1) / TILE_M[mat] + o; C = np.zeros((n * 8, 4)); C[:, 0], C[:, 1], C[:, 2] = wet, moss, np.clip(grime * rg.uniform(.5, 1.4, n * 8), 0, 1); C[:, 3] = np.repeat(rg.random(n), 8); return b.add(V, F, U.reshape(-1, 4, 2), C, mat)

def shakes(b, O, along, down, width, length, seed, mat=TIMBER, expo=.17, w=(.09, .17), moss=.25):
    """Split-timber roof covering on a slope. O = ridge corner, along = eave direction, down = down-slope direction."""
    a, d = unit(along), unit(down); n = np.cross(a, d); n = n if n[2] > 0 else -n; rg = np.random.default_rng(seed); rows = int(math.ceil(length / expo)); S, P, R = [], [], []; ln = expo * 1.75
    for i in range(rows):
        x = 0.; top = i * expo
        for wd in split_len(width, *w, rg): S.append((ln, wd - .005, .014)); c = np.asarray(O, float) + a * (x + wd / 2) + d * (top + ln / 2 + rg.uniform(-.012, .012)) + n * (.020 + rg.uniform(0, .004)); t = rg.uniform(-.02, .02) + .072; dx = d * math.cos(t) + n * math.sin(t); nz = n * math.cos(t) - d * math.sin(t); P.append(c); R.append(np.stack([dx, np.cross(nz, dx), nz], 1)); x += wd
    return lobox(b, S, P, np.array(R), mat, seed, .003, .55, moss=moss * .8)

def boards(b, p0, p1, up, h, seed, mat=BLEACH, w=(.14, .19), t=.024, zlo=None, zhi=None, skip=None, grime=.45, gap=.004, moss=.0):
    """Vertical boarding from p0 to p1 (bottom line). zlo/zhi(s) give each board's ends in metres above the line; skip(s0, s1) -> list of (z0, z1) pieces."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); L = np.linalg.norm(p1 - p0); e = (p1 - p0) / L; rg = np.random.default_rng(seed); s = 0.
    for i, wd in enumerate(split_len(L, *w, rg)):
        a, c = s, s + wd; m = (a + c) / 2; z0, z1 = (0 if zlo is None else zlo(m)), (h if zhi is None else zhi(m))
        for k, (u, v) in enumerate(skip(a, c, z0, z1) if skip else [(z0, z1)]):
            if v - u < .05: continue
            beam(b, p0 + e * m + (0, 0, u), p0 + e * m + (0, 0, v - rg.uniform(0, .006)), t, wd - gap, mat, key_seed(seed, i, k), up=e, step=(.28, .02, .06), r=.004, amp=.0016, chips=.004, bow=.003, grime=grime, moss=moss)
        s = c
    return b

T_ = dict(step=(.18, .06, .06), r=.008, amp=.002, chips=.007, grime=.5)          # sawn structural timber

def shed_hull(p, q): p, q = np.minimum(p, q), np.maximum(p, q); return box_hull(p[0], q[0], p[1], q[1], p[2], q[2])

def bar_hull(p0, p1, w, h):
    """Oriented box around a bar."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); x = unit(p1 - p0); y = unit(np.cross([0, 0, 1.] if abs(x[2]) < .95 else [1., 0, 0], x)); z = np.cross(x, y); return [tuple(p + y * a * w / 2 + z * c * h / 2) for p in (p0, p1) for a in (-1, 1) for c in (-1, 1)]

def nails(b, P, N=(0, 0, 1), r=.0075, seed=0, mat=IRON):
    """Hand-forged nail heads: 8-sided flat domes, 32 triangles each."""
    P = np.atleast_2d(np.asarray(P, float)); n = len(P); N = np.broadcast_to(np.asarray(N, float), (n, 3)); rg = np.random.default_rng(seed); R = r * rg.uniform(.8, 1.2, n); a = np.arange(8) * np.pi / 4; ref = np.where(np.abs(N[:, 2:]) > .9, [[1., 0, 0]], [[0, 0, 1.]]); A = np.cross(ref, N); A /= np.linalg.norm(A, axis=1)[:, None]; B = np.cross(N, A)
    ring = lambda k, h: P[:, None] + (A[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None]) * (R * k)[:, None, None] + N[:, None] * (R * h)[:, None, None]; V = np.concatenate([ring(1.05, -.4), ring(.95, .22), ring(.5, .42), (P + N * (R * .46)[:, None])[:, None]], 1).reshape(-1, 3); i, j = [q.ravel() for q in np.meshgrid(np.arange(n), np.arange(8), indexing="ij")]; k = (j + 1) % 8; o = i * 25
    F = np.vstack([np.stack([o + s + j, o + s + k, o + s + 8 + k, o + s + 8 + j], 1) for s in (0, 8)] + [np.stack([o + 16 + j, o + 16 + k, o + 24, 0 * o - 1], 1)]); q = np.where(F < 0, F[:, :1], F); U = np.stack([(V[q] * A[q // 25]).sum(-1), (V[q] * B[q // 25]).sum(-1)], -1) * 2 + rg.random((n, 2))[q[:, :1] // 25]; C = np.zeros((len(V), 4)); C[:, 2] = .8; C[:, 3] = np.repeat(rg.random(n), 25); return b.add(V, F, U, C, mat)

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
def wharf_deck(seed):
    b = Buf(); r = np.random.default_rng(seed); L = 4.; jx = [.4, 1.2, 2., 2.8, 3.6]; y = -4.; N = []; last = None
    for i, w in enumerate(split_len(L, .14, .20, r)):
        yc = y + w / 2; y += w; c = None
        if r.random() < .6: c = r.choice([q for q in jx[1:4] if q != last])
        last = c
        for k, (a, e) in enumerate([(0, L)] if c is None else [(0, c), (c, L)]): block(b, (e - a - .008, w - r.uniform(.008, .016), .06), ((a + e) / 2, yc, -.03 + r.uniform(-.004, .002)), rot("x", r.uniform(-.012, .012)), BLEACH, key_seed(seed, i, k), r=.007, step=(.11, .04, .03), amp=.0022, freq=12, chips=.008, bow=.005, grime=.45, moss=.10 if r.random() < .25 else 0.)
        N += [(x + d + r.uniform(-.006, .006), yc + s * w * .27 + r.uniform(-.006, .006), -.001) for x in jx for s in (-1, 1) for d in ((-.03, .03) if x == c else (0,))]
    nails(b, N, seed=seed)
    for x in jx: beam(b, (x, -L + .003, -.16), (x, -.003, -.16), .10, .20, TIMBER, key_seed(seed, "j", x), **T_)
    for yb in (-1., -3.):
        beam(b, (.003, yb, -.39), (L - .003, yb, -.39), .30, .26, TIMBER, key_seed(seed, "cap", yb), step=(.14, .07, .07), r=.014, amp=.004, chips=.016, grime=.65)
        for x in (1., 3.):
            pile(b, (x, yb, BED), (x, yb, -.50), .14, key_seed(seed, "p", x, yb)); pile_growth(b, (x, yb, BED), (x, yb, -.5), .14, key_seed(seed, "g", x, yb))
            for s in (-1, 1): plate(b, [(x - .035, yb + s * .152, -.80), (x + .035, yb + s * .152, -.80), (x + .035, yb + s * .152, -.30), (x - .035, yb + s * .152, -.30)], (0, s, 0), .010, seed=key_seed(seed, "pl", x, yb, s), grime=.8); [bolt(b, (x, yb + s * .152, z), (0, s, 0), .013, key_seed(x, z)) for z in (-.72, -.38)]
        for s, (xa, xc) in ((-1, (1., 3.)), (1, (3., 1.))): beam(b, (xa + (xa - xc) * .06, yb + s * .172, -.92), (xc + (xc - xa) * .06, yb + s * .172, -2.12), .05, .17, TIMBER, key_seed(seed, "br", yb, s), **T_); [bolt(b, (x, yb + s * .197, z), (0, s, 0), .014, 3) for x, z in ((xa, -.98), (xc, -2.06))]
    b.paint(tide()); b.paint(streaks([(x, yb + s * .15, z, .5, .035) for yb in (-1, -3) for x in (1, 3) for s in (-1, 1) for z in (-.72,)]))
    return dict(buf=b, hulls=[box_hull(0, L, -L, 0, -.26, 0)] + [box_hull(0, L, y - .15, y + .15, -.52, -.26) for y in (-1, -3)] + [box_hull(x - .15, x + .15, y - .15, y + .15, BED, -.5) for x in (1, 3) for y in (-1, -3)], module=(4, 4, 0), tiles=("x", "y"), pivot="shore corner: x = 0 start of the run, y = 0 on the quay face, deck extends to y = -4, z = 0 at the plank tops",
        connections=[("shore", (2, 0, 0), (0, 1, 0)), ("sea", (2, -4, 0), (0, -1, 0)), ("x-", (0, -2, 0), (-1, 0, 0)), ("x+", (4, -2, 0), (1, 0, 0))] + [(f"rail {n}{k + 1}", p, d) for n, d, ps in (("x-", (-1, 0, 0), ((0, -1, 0), (0, -3, 0))), ("x+", (1, 0, 0), ((4, -1, 0), (4, -3, 0))), ("sea ", (0, -1, 0), ((1, -4, 0), (3, -4, 0)))) for k, p in enumerate(ps)],
        view=dict(az=-58, eye=3.6, fill=.80), close=dict(at=(2.6, -3.7, -.05), az=-60, pitch=24, dist=2.4), notes="Two pile bents 2 m apart, piles 2 m apart, joists every 0.8 m: the grid carries on unbroken when modules repeat in x and y. Planks butt at x = 0 and x = 4.")

# ------------------------------------------------------------------ 082
def quay_wall(seed):
    b = Buf(); L = 4.; r = np.random.default_rng(seed); coursed(b, frame((0, .05, 0), (0, -1, 0)), 0, L, HARBOR_COURSES, .72, 1.25, 821, BED, periodic=True)
    for a, c, _, _, sid in courses(L, [.30], .8, 1.3, 822, 0, -.30, True, 0.): block(b, (c - a - .009, .62, .298), ((a + c) / 2, .311, -.15), mat=LIME, seed=sid, r=.022, step=.05, amp=.004, freq=6, chips=.022, moss=.10, grime=.45)
    for a, c, _, _, sid in courses(L, [.14], .45, .75, 823, 0, -.14, True, 0.): block(b, (c - a - .010, .374, .14), ((a + c) / 2, .811, -.072), mat=LIME, seed=sid, r=.012, step=.05, amp=.004, chips=.012, moss=.2, grime=.55)
    block(b, (L - .001, .90, 3.88), (L / 2, .55, BED + 1.94), mat=GRIT, r=.004, step=.5, amp=0, seed=1, grime=.9); W = [(1., -.70), (3., -.70)]
    for x, z in W: pipe(b, (x, .20, z + .012), (x, -.035, z), .062, .046, IRON, key_seed(seed, x), 18, grime=.8); rod(b, (x, .10, z + .006), (x, .09, z + .006), .05, GRIT, 3, 12, grime=1.)
    rg = np.random.default_rng(seed + 5); n = 95; P = np.stack([rg.uniform(.16, 3.84, n), 0 * rg.random(n) + .040, LOW - .55 + (HIGH - .12 - LOW + .55) * rg.random(n) ** .8], 1); P = np.repeat(P, 6, 0) + rg.normal(0, .035, (n * 6, 3)) * (1, .1, 1); fronds(b, P, np.tile([0, -1., 0], (n * 6, 1)), .26, .030, seed + 6)
    n = 620; barnacles(b, np.stack([rg.uniform(.05, 3.95, n), 0 * rg.random(n) + .040, rg.uniform(MEAN - .6, HIGH + .02, n)], 1), np.tile([0, -1., 0], (n, 1)), seed + 7)
    b.paint(tide()); b.paint(streaks([(x, 0, z - .03, 1.5, .10) for x, z in W]))
    return dict(buf=b, clips=tile_clips(0, L, cap=True), hulls=[box_hull(0, L, 0, 1., BED, 0)], module=(4, 0, 0), tiles=("x",), pivot="start of the run on the quay edge: y = 0 is the coping face, water on -Y, z = 0 at the walking surface", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0)), ("water side", (2, 0, 0), (0, -1, 0)), ("land side", (2, 1, 0), (0, 1, 0))],
        view=dict(az=-122, eye=3.0, fill=.80), close=dict(at=(1.1, 0, -.7), az=-112, pitch=10, dist=2.5), notes="Four metres high from z = -4 to 0, 0.62 m coping plus a 0.38 m paved strip. Weed, barnacles and the wet mask follow the shared tide levels. Back and base are plain core meant to be buried.")

# ------------------------------------------------------------------ 097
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
    return dict(buf=b, clips=tile_clips(0, L), hulls=[box_hull(0, L, .012, .138, 0, 1.05)], module=(2, 0, 0), tiles=("x",), pivot="start of the run on the deck edge: y = 0 is the edge, the rail stands inside it on +Y, z = 0 at the walking surface", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0)), ("deck edge", (1, 0, 0), (0, 1, 0))],
        view=dict(az=-125, ground_z=0, fill=.85), close=dict(at=(.5, .07, .55), az=-120, pitch=14, dist=1.5), notes="Rail top 1.05 m, posts at 0.5 and 1.5 m so spacing stays 1 m along a chain; two rope runs and a toe board. Posts land 0.1 m from 0081's end joists, on plank, so they are fixed through the shoe plate. Rope and rail ends are open at the module border: finish a free end against a post or wall.")

# ------------------------------------------------------------------ 086
def gangway(seed):
    b = Buf(); r = np.random.default_rng(seed); X1, drop = 11.1, 1.05; L = math.hypot(X1, drop); a = math.atan2(drop, X1); g = Buf(); nb = 8; ps = [.16 + k * (L - .32) / nb for k in range(nb + 1)]; yp = .705
    n = int(round((L - .08) / .158)); w = (L - .08) / n
    for k in range(n): block(g, (1.19, w - r.uniform(.006, .012), .036), (.08 + w * (k + .5), r.uniform(-.003, .003), -.018 + r.uniform(-.002, .002)), rot("z", math.pi / 2) @ rot("x", r.uniform(-.015, .015)), BLEACH, key_seed(seed, "pk", k), r=.005, step=(.17, .05, .03), amp=.0018, freq=13, chips=.006, bow=.004, grime=.5)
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
    return dict(buf=b, hulls=hulls, module=(12, 0, -1.2), tiles=(), pivot="hinge line at the shore end: x = 0 on the wharf or quay edge, z = 0 walking surface; the ramp runs along +X", connections=[("shore", (0, 0, 0), (-1, 0, 0)), ("float", (12, 0, -1.2), (1, 0, 0))], view=dict(az=-72, eye=2.0, ground_z=-1.2, fill=.66), close=dict(at=(.5, -.3, .1), az=-140, pitch=28, dist=2.4),
        notes="Posed for mean water: 1:10.6, falling 1.2 m over 12 m; the 0.9 m apron is 1:6. Turning the main ramp about its hinge gives 1:6 at low water (float deck 2.0 m below the wharf) and about 1:24 at high water. Clear width 1.27 m between mid rails, handrail 1.05 m. One static mesh: apron and wheels do not articulate separately.")

# ------------------------------------------------------------------ 087
def service_stair(seed):
    b = Buf(); r = np.random.default_rng(seed); W, x0, T, H, XE = 1.40, .54, .28, .175, 4.; xr = [x0 + T * k for k in range(8)]; x7 = xr[-1]; land = -1.4; cw = .26; rake = lambda x: float(np.interp(x, [0, x0, x7, XE], [.10, .10, land + .10 + .06, land + .16])); ct = .13
    lim = lambda x: (rake(x) - ct) if x < x7 else land - .18
    def clip(p):
        x = poly_centroid(p)[0]
        if x < x0: return clip_poly(p, (0, 1.), .10 - ct)
        if x >= x7: return clip_poly(p, (0, 1.), land - .18)
        sl = (rake(x7 - 1e-6) - rake(x0)) / (x7 - x0); return clip_poly(p, (-sl, 1.), rake(x0) - ct - sl * x0)
    hs = HARBOR_COURSES + [.30]; coursed(b, frame((0, -W, 0), (0, -1, 0)), 0, XE, hs, .55, 1.0, 871, BED, clip=clip, min_area=.012)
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
    rg = np.random.default_rng(seed + 5); n = 62; q = np.stack([rg.uniform(.1, 3.9, n), 0 * rg.random(n) - W - .006, LOW - .5 + (HIGH - .5 - LOW + .5) * rg.random(n) ** .8], 1); q = q[q[:, 2] < [lim(x) - .1 for x in q[:, 0]]]; q = np.repeat(q, 6, 0) + rg.normal(0, .032, (len(q) * 6, 3)) * (1, .1, 1); fronds(b, q, np.tile([0, -1., 0], (len(q), 1)), .24, .028, seed + 6); n = 420; q = np.stack([rg.uniform(.05, 3.95, n), 0 * rg.random(n) - W - .006, rg.uniform(MEAN - .7, HIGH, n)], 1); q = q[q[:, 2] < [lim(x) - .02 for x in q[:, 0]]]; barnacles(b, q, np.tile([0, -1., 0], (len(q), 1)), seed + 7)
    b.paint(tide()); b.paint(streaks([(3.35, -W, -1.9, .7, .07)] + [(x, -W, z, .5, .04) for x in (.06, .56) for z in (.05,)]))
    hulls = [box_hull(0, x0, -W, 0, BED, 0), [(x, y, z) for y in (-W, 0) for x, z in ((x0, 0), (x7 + T, land), (x7 + T, BED), (x0, BED))], box_hull(x7 + T, XE, -W, 0, BED, land), [(x, y, z) for y in (-W, -W + cw) for x, z in ((0, -.1), (0, 1.0), (x0, 1.0), (x0, -.1))], [(x, y, z) for y in (-W, -W + cw) for x, z in ((x0, -.2), (x0, 1.0), (x7 + .15, top(x7)), (x7 + .15, land))]]
    return dict(buf=b, hulls=hulls, module=(4, 0, 0), tiles=(), pivot="x = 0 start of the flight, y = 0 against the quay face, z = 0 quay level; treads fall along +X", connections=[("quay", (2, 0, 0), (0, 1, 0)), ("top side", (0, -.7, 0), (-1, 0, 0)), ("boat landing", (3.25, -1.4, -1.4), (0, -1, 0))], view=dict(az=-62, eye=3.0, fill=.80), close=dict(at=(1.5, -.8, -.6), az=-50, pitch=34, dist=2.6),
        notes="Eight risers of 0.175 m, treads 0.28 m, 1.14 m between quay and cheek. Landing 1.5 m long at -1.40: 0.2 m above mean water, 0.5 m under at high water. The +Y side is open core and must stand against a quay wall. Walk collision is a 32 degree ramp.")

# ------------------------------------------------------------------ 088
def cask(b, c, R, L, seed, axis=(1, 0, 0), n=22, moss=0., mat=TIMBER):
    """Coopered float: bulged staves with grooves, inset heads, six iron hoops."""
    B = basis(axis); pr = lambda t: R * (.86 + .14 * np.sqrt(np.clip(1 - (2 * t - 1) ** 2, 0, 1)) ** 1.2); ts = np.linspace(0, 1, 13); prof = [(0, .035), (pr(0) - .028, .035), (pr(0) - .022, 0)] + [(pr(t), t * L) for t in ts] + [(pr(0) - .022, L), (pr(0) - .028, L - .035), (0, L - .035)]
    g = lambda th, rr: rr - .006 * (np.abs((th * n / (2 * np.pi)) % 1 - .5) > .42) * (rr > R * .84); O = np.asarray(c, float) - B[:, 2] * L / 2; lathe(b, prof, O, axis, n * 5, mat, seed, closed=False, rfn=g, grime=.7, moss=moss, along=True)
    for t in (.05, .20, .34, .66, .80, .95): w = .038; r0, r1 = float(pr(t - w / 2 / L)) , float(pr(t + w / 2 / L)); lathe(b, [(r0 - .004, t * L - w / 2), (r0 + .005, t * L - w / 2), (r1 + .005, t * L + w / 2), (r1 - .004, t * L + w / 2)], O, axis, 40, IRON, key_seed(seed, t), grime=.8)

def pontoon(seed):
    b = Buf(); r = np.random.default_rng(seed); D = .40; X, Y = 2., 1.5
    n = 25; w = 2 * X / n; jy = (-1.36, -.70, 0, .70, 1.36)
    for k in range(n): block(b, (2 * Y - r.uniform(.0, .02), w - r.uniform(.008, .014), .046), (-X + w * (k + .5), r.uniform(-.006, .006), D - .023 + r.uniform(-.003, .001)), rot("z", math.pi / 2) @ rot("x", r.uniform(-.012, .012)), BLEACH, key_seed(seed, "pk", k), r=.006, step=(.13, .04, .03), amp=.002, freq=12, chips=.007, bow=.005, grime=.5)
    nails(b, [(-X + w * (k + .5) + s * w * .26, y, D - .001) for k in range(n) for y in jy for s in (-1, 1)], seed=seed)
    for y in jy: beam(b, (-X + .01, y, .295), (X - .01, y, .295), .12, .118, TIMBER, key_seed(seed, "fr", y), step=(.14, .05, .05), r=.010, amp=.003, chips=.010, grime=.65)
    for y in (-1.03, -.35 + .0, .35, 1.03): pass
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
