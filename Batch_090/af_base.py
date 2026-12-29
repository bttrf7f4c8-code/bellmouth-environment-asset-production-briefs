"""Shared parts of Batch_090, the airfield by the town: weathered sheet metal, concrete, helpers for skins and bodies.

z = 0 is the ground. Buildings face -Y (Unreal: +Y); aeroplanes and vehicles point to +X."""
import math
import numpy as np
import orra_core as core
from np_base import *
from orra_core import key_seed, noise3, fbm3, fbm, warp, worley, sstep, ramp, mix, col, finish, box_hull, TILE_M, register_material
from kit_tint import tint_instance
def V(*p): return np.asarray(p, float)
from ak_fittings import sweep, bolt, ring          # rectangular bar along a line; np_base brings another function of this name (elliptic section), here called osweep
from orra_textiles import sweep as osweep
def rivets(b, P, N, r=.016, seed=0, mat=GIRON):
    """Low round heads, many at once: a ring of six points and a middle point per rivet."""
    P, N = np.atleast_2d(A(P, float)), np.atleast_2d(A(N, float)); n = len(P); N = np.broadcast_to(N, (n, 3)); N = nrm_rows(N); h = np.where(np.abs(N[:, 2:]) < .9, A([[0, 0, 1.]]), A([[1., 0, 0]])); u = nrm_rows(np.cross(h, N)); v = np.cross(N, u); a = np.arange(6) * np.pi / 3
    R0 = P[:, None] + r * (np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * v[:, None]) - N[:, None] * .001; R1 = P[:, None] + .62 * r * (np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * v[:, None]) + N[:, None] * r * .42; T = P[:, None] + N[:, None] * r * .55; V_ = np.concatenate([R0, R1, T], 1).reshape(-1, 3); i = np.arange(6); j = (i + 1) % 6
    f = np.concatenate([np.stack([i, j, j + 6, i + 6], 1), np.stack([i + 6, j + 6, 0 * i + 12, 0 * i - 1], 1)]); F = (f[None] + np.where(f[None] >= 0, np.arange(n)[:, None, None] * 13, 0)).reshape(-1, 4); T_ = TILE_M[mat]; rg = np.random.default_rng(seed); o = rg.random((n, 1, 1, 2)); c = np.stack([np.cos(a), np.sin(a)], 1) * r / T_; w = np.vstack([c, c * .62, [[0, 0]]]); U = (w[np.maximum(f, 0)][None] + o).reshape(-1, 4, 2)
    C = np.tile([.05, 0, .5, .5], (len(V_), 1)); C[:, 3] = np.repeat(rg.random(n), 13); return b.add(V_, F, U, C, mat)
def spline(P, n):
    """Even points on a smooth curve through P (Catmull-Rom)."""
    P = A(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(Q) - 2):
        t = np.linspace(0, 1, 24, endpoint=False)[:, None]; p0, p1, p2, p3 = Q[i - 1:i + 3]; out.append(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    D = np.vstack([*out, P[-1:]]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(D, axis=0), axis=1))]; q = np.linspace(0, s[-1], n); return np.stack([np.interp(q, s, D[:, k]) for k in range(P.shape[1])], 1)
I3 = np.eye(3)
def tex_hangar(out, n=2048):
    """Green painted sheet metal after decades by the sea, 2 m: chalked grey-green, paler runs down the sheet (V), patches of bare brown metal, rust at the laps."""
    lo, mid, fine = fbm(n, 3, 3, 5, 9001), fbm(n, 12, 9, 5, 9002), fbm(n, 150, 150, 2, 9003); run = fbm(n, 46, 3, 4, 9004); run2 = fbm(n, 110, 5, 3, 9005); blot = fbm(n, 7, 5, 6, 9006); t = np.clip(.5 + .30 * lo + .20 * run + .12 * mid, 0, 1)
    rgb = ramp(t, [(0, (.225, .290, .235)), (.35, (.305, .380, .310)), (.65, (.400, .470, .390)), (1, (.530, .580, .490))]); rgb = mix(rgb, col(.63, .655, .56), .45 * sstep(.18, .55, run2 * .6 + run * .6))
    bare = sstep(.30, .46, blot + .20 * run + .10 * mid); edge = sstep(.24, .32, blot + .20 * run + .10 * mid) * (1 - bare); rgb = mix(rgb, col(.300, .205, .130), .80 * bare); rgb = mix(rgb, col(.390, .230, .115), .60 * edge); drip = sstep(.22, .50, warp(run, mid * .01, lo * .03)) * sstep(.05, .45, fbm(n, 5, 2, 4, 9007)); rgb = mix(rgb, col(.345, .215, .120), .50 * drip)
    finish(out, "HangarSheet", 2., rgb, .35 * mid - .5 * bare + .12 * fine + .25 * lo, np.clip(.60 + .10 * mid + .22 * bare, .4, .95), .10 + .0 * lo, ao_px=(3, 14, 40))
HSHEET = register_material("M_BM_HangarSheet", 2., tex_hangar)
def tex_runway(out, n=2048):
    """Old runway concrete, 5 m: grey-brown, trowel shading, dark tyre dust, pale worn grains and thin cracks filled with tar."""
    lo, mid, fine = fbm(n, 2, 3, 5, 9011), fbm(n, 11, 11, 5, 9012), fbm(n, 240, 240, 2, 9013); f1, f2, idn = worley(n, 150, 9014)[:3]; grain = sstep(.10, .02, f1) * (idn > .45); tyre = fbm(n, 2, 26, 4, 9015); t = np.clip(.52 + .30 * lo + .16 * mid + .05 * fine, 0, 1)
    rgb = ramp(t, [(0, (.175, .165, .152)), (.4, (.240, .228, .210)), (.75, (.305, .292, .268)), (1, (.380, .364, .336))]); rgb = mix(rgb, col(.105, .100, .096), .48 * sstep(-.05, .75, tyre * .8 + .45 * lo + .25 * mid)); rgb = mix(rgb, col(.46, .445, .415), .50 * grain)
    d1, d2 = worley(n, 3, 9016)[:2]; w = np.abs(d2 - d1) + .030 * mid; crack = sstep(.010, .002, w) * sstep(-.1, .25, fbm(n, 3, 3, 4, 9017)); rgb = mix(rgb, col(.050, .046, .042), .85 * crack)
    finish(out, "OldRunwaySlab", 5., rgb, .8 * mid + .5 * grain - 1.6 * crack + .3 * fine, np.clip(.82 + .08 * mid - .10 * crack, .5, 1.), 0., ao_px=(2, 8, 30))
RUNW = register_material("M_BM_OldRunwaySlab", 5., tex_runway)
class Arch:
    """Outline of the hangar: upright wall, round shoulder, flat arch. hw = half width of the wall line, ze = height where the arch would meet the wall, zt = crown, r = shoulder radius."""
    def __init__(s, hw, ze, zt, r, z0=0.):
        h = zt - ze; s.hw, s.zt, s.z0 = hw, zt, z0; s.R = (hw * hw + h * h) / (2 * h); s.zc = zt - s.R; s.r = r; s.sz = s.zc + math.sqrt((s.R - r) ** 2 - (hw - r) ** 2); s.a1 = math.asin((hw - r) / (s.R - r)); q = math.pi / 2 - s.a1
        s.L1, s.L2, s.L3 = s.sz - z0, r * q, s.R * s.a1; s.L = 2 * (s.L1 + s.L2 + s.L3)
    def at(s, u, d=0.):
        """Point (x, z) and outward normal at the length u from the left foot, moved out by d."""
        u = np.asarray(u, float); m = u > s.L / 2; v = np.where(m, s.L - u, u); a = np.where(v < s.L1, 0., np.where(v < s.L1 + s.L2, (v - s.L1) / s.r, (math.pi / 2 - s.a1) + (v - s.L1 - s.L2) / s.R)); nx, nz = -np.cos(a), np.sin(a)
        wall = v < s.L1; sh = ~wall & (v < s.L1 + s.L2); cx, cz, rr = np.where(wall, -s.hw + 1., np.where(sh, -s.hw + s.r, 0.)), np.where(wall, s.z0 + v, np.where(sh, s.sz, s.zc)), np.where(wall, 1., np.where(sh, s.r, s.R)); x, z = cx + nx * (rr + d), cz + nz * (rr + d); g = np.where(m, -1., 1.)
        return np.stack([x * g, z], -1), np.stack([nx * g, nz], -1)
    def path(s, u0, u1, d=0., step=.45):
        """Points along the outline with every change of curvature on a point."""
        K = [k for k in (s.L1, s.L1 + s.L2, s.L / 2, s.L - s.L1 - s.L2, s.L - s.L1) if u0 + 1e-6 < k < u1 - 1e-6]; U = [u0]
        for a, c in zip([u0, *K], [*K, u1]):
            fine = step if not (s.L1 - 1e-6 <= a and c <= s.L1 + s.L2 + 1e-6 or s.L - s.L1 - s.L2 - 1e-6 <= a and c <= s.L - s.L1 + 1e-6) else .16; U += list(np.linspace(a, c, max(2, int(math.ceil((c - a) / fine)) + 1))[1:])
        return np.array(U), *s.at(U, d)
    def top(s, x, d=0.):
        """Height of the outline above x."""
        x = np.abs(np.asarray(x, float)); R, r = s.R + d, s.r + d; c = s.hw - s.r; lim = c + r * math.sin(s.a1); return np.where(x <= lim, s.zc + np.sqrt(np.maximum(R * R - x * x, 0)), s.sz + np.sqrt(np.maximum(r * r - np.clip(x - c, 0, r) ** 2, 0)))
def along(b, prof, y0, y1, u0, u1, d, t, mat, seed, step=.45, ny=2, **k):
    """Sheet over the outline from u0 to u1, y0 to y1. Outer side out."""
    U, P, N = prof.path(u0, u1, d, step); Y_ = np.linspace(y0, y1, ny); G = np.stack([np.c_[P[:, 0], np.full(len(P), y), P[:, 1]] for y in Y_], 0); n = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); w = V(N[0][0], 0, N[0][1]); return slab_grid(b, G if n @ w > 0 else G[::-1], t, mat, seed, **k)
def hoop_bar(b, prof, y, w, h, d, mat, seed, u0=0., u1=None, step=.45, **k):
    """Flat bar bent over the outline: w wide along Y, h thick, its middle d outside the outline."""
    U, P, N = prof.path(u0, prof.L if u1 is None else u1, d, step); return sweep(b, np.c_[P[:, 0], np.full(len(P), y), P[:, 1]], w, h, (0, 1, 0), mat, seed, **k)
def hoop_hulls(prof, y0, y1, d0, d1, k=9):
    """Convex collision blocks along the arched part of the outline."""
    q = np.linspace(prof.L1, prof.L - prof.L1, k + 1); return [[(*(lambda p: (p[0], y, p[1]))(prof.at(u, d)[0]),) for u in (a, c) for d in (d0, d1) for y in (y0, y1)] for a, c in zip(q[:-1], q[1:])]
FBOX, FBAT = tint_instance(PINE, "FreightBoard", (.98, .94, .90), False), tint_instance(PINE, "FreightBatten", (.80, .75, .70), False)
def fcrate(b, c, L, W, H, yaw, seed, brace=None):
    """Closed freight crate: boards on a dark core, battens round every side, braces, iron corners, nails. c = middle of the underside."""
    q = PBuf(); K = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); t, e = .016, .018; n = max(3, round((H - 2 * e) / .115)); h = (H - 2 * e) / n; brace = g.random() < .55 if brace is None else brace; lw, ld = L - 2 * e, W - 2 * e
    lobox(q, (lw - 2 * t, ld - 2 * t, H - 2 * e - .012), (0, 0, H / 2), I3, STOVE, K("core"), .0, .9)
    for s in (-1, 1):
        for i in range(n):
            z = e + h * (i + .5); lobox(q, (lw - .002 * g.integers(1, 5), t, h - .004), (0, s * (ld / 2 - t / 2 - .0015 * g.random()), z), I3, FBOX, K("a", s, i), .0010, .45); lobox(q, (ld - 2 * t, t, h - .004), (s * (lw / 2 - t / 2 - .0015 * g.random()), 0, z), rot("z", math.pi / 2), FBOX, K("b", s, i), .0010, .45)
        for z in (e + .035, H - e - .035): lobox(q, (L, e, .070), (0, s * (W / 2 - e / 2), z), I3, FBAT, K("c", s, z), .0010, .5); lobox(q, (W - 2 * e, e, .070), (s * (L / 2 - e / 2), 0, z), rot("z", math.pi / 2), FBAT, K("d", s, z), .0010, .5)
        for x in (-1, 1): lobox(q, (H - 2 * e - .140, e, .062), (x * (L / 2 - .031), s * (W / 2 - e / 2), H / 2), rot("y", math.pi / 2), FBAT, K("e", s, x), .0010, .5); lobox(q, (H - 2 * e - .140, e, .058), (s * (L / 2 - e / 2), x * (W / 2 - e - .029), H / 2), rot("y", math.pi / 2) @ rot("x", math.pi / 2), FBAT, K("f", s, x), .0010, .5)
        if brace: u, v = L - .15, H - 2 * e - .155; a = math.atan2(v, u); lobox(q, (math.hypot(u, v) - .075, e * .8, .060), (0, s * (W / 2 - e * .62), H / 2), rot("y", a * s), FBAT, K("g", s), .0010, .5)
        for x in (-1, 1):
            for z in (e + .040, H - e - .040): lobox(q, (.055, .0022, .055), (x * (L / 2 - .0275), s * (W / 2 + .0006), z), I3, IRON, K("i", s, x, z), .0, .6); lobox(q, (.0022, .055, .055), (x * (L / 2 + .0006), s * (W / 2 - .0275), z), I3, IRON, K("j", s, x, z), .0, .6)
    m = max(3, round(W / .13)); w = W / m
    for i in range(m): y = -W / 2 + w * (i + .5); [lobox(q, (L - .002 * g.integers(0, 5), w - .004, e), (0, y, z), I3, FBOX, K("t", i, z), .0010, .5) for z in (e / 2, H - e / 2)]
    [lobox(q, (.062, W - .02, .014), (x * (L / 2 - .10), 0, H + .0068), I3, FBAT, K("l", x), .0010, .5) for x in (-1, 1)]
    P = [(x * (L / 2 - .10) + d, y, H + .0140) for x in (-1, 1) for y in np.linspace(-W / 2 + w / 2, W / 2 - w / 2, m) for d in (-.014, .014)]; rivets(q, P, np.tile(Z, (len(P), 1)), .0030, K("n"), IRON)
    return b.merge(q.xform(rot("z", yaw), A(c, float)))
