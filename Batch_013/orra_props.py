"""ORRA prop library: turned, forged, coopered and boarded parts. Taken over from the harbor kit (Batch_004) so hardware and joinery look the same everywhere."""
import math, numpy as np
import orra_core as core
from orra_core import *
from orra_core import _axis
import orra_flora as flora
BLEACH = TIMBER                                                                  # the harbor kit used a bleached timber as default
class PBuf(flora.FBuf):
    """Mixed buffer: solid parts plus leaves with their own normals and wind data."""
    def merge(s, b):
        if not b.V: return s
        if isinstance(b, flora.FBuf): return super().merge(b)
        k = sum(len(v) for v in b.V); core.Buf.merge(s, b); s.N.append(np.full((k, 3), np.nan)); s.W.append(np.zeros((k, 2))); return s

_block = core.block

def block(*a, **k):
    """Core block, but edge chips never cut deeper than the rounded edge itself: deeper ones fold thin boards over."""
    k["chips"] = min(k.get("chips", 0.), .75 * k.get("r", .012)); return _block(*a, **k)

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

def tex_copper(out, n=1024):
    """Sheet copper after decades of salt air: verdigris over brown metal, run-off along V."""
    lo, mid, fine = fbm(n, 4, 3, 5, 421), fbm(n, 18, 12, 5, 422, .6), fbm(n, 140, 140, 2, 423); run = fbm(n, 60, 3, 4, 424); pat = sstep(-.42, .15, lo * .7 + mid * .45 + run * .45)
    brown = ramp(np.clip(.5 + .5 * mid + .3 * fine, 0, 1), [(0, (.19, .125, .085)), (1, (.40, .27, .185))]); green = ramp(np.clip(.5 + .4 * mid + .35 * run + .25 * fine, 0, 1), [(0, (.235, .39, .345)), (.5, (.375, .545, .485)), (1, (.555, .69, .62))])
    finish(out, "HarborCopperPatina", 1.0, mix(brown, green, pat), lo * .8 + mid * .25 + fine * .08 + pat * .10, .42 + .38 * pat + .06 * fine, np.clip(1 - pat * 1.3, 0, 1), ao_px=(2, 6))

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

def boards(b, p0, p1, up, h, seed, mat=BLEACH, w=(.14, .19), t=.024, zlo=None, zhi=None, skip=None, grime=.45, gap=.004, moss=.0, rake=None, tongue=False):
    """Vertical boarding from p0 to p1 (bottom line). rake(s) = slope of the top edge. zlo/zhi(s) give each board's ends in metres above the line; skip(s0, s1) -> list of (z0, z1) pieces. tongue = a loose tongue closes each joint inside the boards, so no light comes through."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); L = np.linalg.norm(p1 - p0); e = (p1 - p0) / L; rg = np.random.default_rng(seed); s = 0.
    for i, wd in enumerate(split_len(L, *w, rg)):
        a, c = s, s + wd; m = (a + c) / 2; z0, z1 = (0 if zlo is None else zlo(m)), (h if zhi is None else zhi(m))
        for k, (u, v) in enumerate(skip(a, c, z0, z1) if skip else [(z0, z1)]):
            if v - u < .05: continue
            g = Buf(); beam(g, p0 + e * m + (0, 0, u), p0 + e * m + (0, 0, v - rg.uniform(0, .006)), t, wd - gap, mat, key_seed(seed, i, k), up=e, step=(.55, .03, .12), r=.004, amp=.0016, chips=.004, bow=.003, grime=grime * rg.uniform(.5, 1.5), moss=moss)
            if rake and v > z1 - .01: sl = rake(m); g.deform(lambda V: V + np.array([0, 0, 1.]) * (sl * ((V - p0) @ e - m) * np.clip((V[:, 2] - p0[2] - u) / (v - u), 0, 1))[:, None])
            b.merge(g)
        if tongue and c < L - .01: zu = np.array([0, 0, 1.]); lobox(b, [(z1 - z0 - .010, gap + .018, t * .34)], [p0 + e * c + zu * ((z0 + z1) / 2 - .002)], [np.stack([zu, e, np.cross(zu, e)], 1)], mat, key_seed(seed, i, "tg"), 0., grime)
        s = c
    return b

T_ = dict(step=(.18, .06, .06), r=.008, amp=.002, chips=.007, grime=.85)          # sawn structural timber

def shed_hull(p, q): p, q = np.minimum(p, q), np.maximum(p, q); return box_hull(p[0], q[0], p[1], q[1], p[2], q[2])

def bar_hull(p0, p1, w, h):
    """Oriented box around a bar."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); x = unit(p1 - p0); y = unit(np.cross([0, 0, 1.] if abs(x[2]) < .95 else [1., 0, 0], x)); z = np.cross(x, y); return [tuple(p + y * a * w / 2 + z * c * h / 2) for p in (p0, p1) for a in (-1, 1) for c in (-1, 1)]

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

def gear(b, c, N, m, face, seed, phase=0., spokes=0, bore=.03, hub=.055):
    """Spur gear on an X axis. Pitch radius = m N / 2; phase = angle of a tooth centre measured in the YZ plane from +Y."""
    Rp = m * N / 2; Ra, Rf = Rp + m, Rp - 1.2 * m
    def rfn(th, rr): q = np.abs(((th - phase) * N / (2 * np.pi) + .5) % 1 - .5) * 2; h = np.clip((.62 - q) / .24, 0, 1); return np.where(rr > Rf - 1e-6, Rf + (Ra - Rf) * h, rr)
    g = Buf(); ri = Rf - 2.4 * m if spokes else bore; lathe(g, [(ri, 0), (Ra, 0), (Ra, face), (ri, face)], n=N * 8, seed=seed, rfn=rfn, grime=.8)
    if spokes:
        lathe(g, [(bore * .6, -.012), (hub, -.012), (hub, face + .012), (bore * .6, face + .012)], n=24, seed=seed + 1, grime=.7)
        for a in np.arange(spokes) * 2 * math.pi / spokes + .2: d = np.array([math.cos(a), math.sin(a), 0]); t = np.array([-d[1], d[0], 0]); p0, p1 = hub * .8, ri + .4 * m; prism(g, np.array([(p0, -.026), (p1, -.017), (p1, .017), (p0, .026)]), (np.array([0, 0, face * .75]), np.stack([d, t, (0, 0, 1)], 1)), face * .5, IRON, seed + 2, grime=.6)
    return b.merge(g.xform(np.stack([(0, 1, 0), (0, 0, 1), (1, 0, 0)], 1).astype(float), np.array(c, float) - (face / 2, 0, 0)))
core.block = block
COPPER = register_material("M_BM_HarborCopperPatina", 1., tex_copper)
