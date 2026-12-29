"""Shared parts of Batch_076 (the town in the distance): one trim sheet for all buildings, light house builder, trees, ground, smoke.

Every building uses the single material M_BM_FarTown. Its sheet is 24 m wide and tiles along U; the rows are listed in ROW (pixels from the top)."""
import math
import numpy as np
import bpy
from orra_core import *
import orra_core as core
A = np.array
def V(*a): return np.array(a, float)
N_ = 2048; WM = 24.                                          # sheet: pixels, metres along U
ROW = dict(lime=(0, 256), cream=(256, 512), rose=(512, 768), grey=(768, 1024), ground=(1024, 1280), clay=(1280, 1472), slate=(1472, 1664), glass=(1664, 1792), p_lime=(1792, 1888), p_cream=(1888, 1968), p_rose=(1968, 2048))
PAINT = dict(timber=(.300, .245, .185), green=(.090, .170, .138), copper=(.150, .112, .088), iron=(.075, .078, .080), verd=(.300, .430, .360), black=(.085, .085, .090), red=(.330, .115, .080), hull=(.080, .185, .145), white=(.660, .620, .520), ochre=(.640, .410, .160), sail=(.400, .200, .120), canvas=(.700, .660, .560), dial=(.780, .755, .670), soil=(.215, .165, .120), blue=(.170, .230, .275), leaf=(.200, .255, .110), straw=(.500, .435, .265), stubble=(.420, .375, .245), vine=(.255, .290, .135), roof=(.235, .325, .275)); PK = list(PAINT)          # flat colours, 8 x 8 fields, the rest is free
PLAINS = ("p_lime", "p_cream", "p_rose"); PLAIN = dict(lime="p_lime", cream="p_cream", rose="p_rose", grey="p_cream")
WIN = (1.00, 1.50, .85)                                      # window: width, height, height of the sill above the floor (one per bay of 3 m)

def _grid(n, h, w, seed, cols, rows, stagger=.5):
    """Bonded pattern: (distance to the joint in pixels, random value of the stone)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); rh = h / rows; r = np.floor(y / rh).astype(int); g = np.random.default_rng(seed); off = g.random(rows) if stagger == "r" else (np.arange(rows) % 2) * stagger; cw = w / cols; X = x + off[r] * cw; c = np.floor(X / cw).astype(int) % cols
    jx = np.minimum(X % cw, cw - X % cw); jy = np.minimum(y % rh, rh - y % rh); return np.minimum(jx, jy), g.random((rows, cols))[r, c].astype(np.float32), (X % cw) / cw, (y % rh) / rh

def tex_far_town(out, n=N_):
    lo, mid, fine, big = fbm(n, 6, 6, 4, 7601), fbm(n, 24, 24, 4, 7602), fbm(n, 150, 150, 2, 7603), fbm(n, 3, 3, 3, 7604); rgb = np.zeros((n, n, 3), np.float32); H = np.zeros((n, n), np.float32); R = np.full((n, n), .85, np.float32); M = np.zeros((n, n), np.float32)
    def put(row, c, h, r, m=0.): y0, y1 = ROW[row]; rgb[y0:y1] = c; H[y0:y1] = h; R[y0:y1] = r; M[y0:y1] = m
    def cut(a, row): y0, y1 = ROW[row]; return a[y0:y1]
    def lime(row, rows, cols, seed):
        y0, y1 = ROW[row]; j, k, _, _ = _grid(n, y1 - y0, n, seed, cols, rows, "r"); t = np.clip(.52 + .36 * (k - .5) + .16 * cut(mid, row) + .10 * cut(fine, row), 0, 1); c = ramp(t, [(0, (.355, .330, .280)), (.5, (.530, .495, .420)), (1, (.680, .640, .550))]); e = sstep(0, 2.6, j); return mix(col(.24, .225, .190) + 0 * c, c, .30 + .70 * e), e * 14 + cut(fine, row) * 3
    def plaster(row, a, b, seed):
        t = np.clip(.5 + .40 * cut(lo, row) + .20 * cut(mid, row) + .10 * cut(fine, row), 0, 1); return ramp(t, [(0, a), (1, b)]), cut(fine, row) * 2 + cut(mid, row) * 3
    PL = dict(cream=((.560, .520, .430), (.740, .700, .600)), rose=((.470, .375, .300), (.625, .520, .425)), grey=((.440, .435, .410), (.620, .610, .575)))
    # floors with one window to every bay of 3 m
    px = n / WM; bay = int(3 * px); yy, xx = np.mgrid[0:256, 0:bay].astype(np.float32); X = (xx + .5) / px - 1.5; Y = 3 - (yy + .5) / px          # metres: X from the middle of the bay, Y above the floor
    SH = [(.085, .160, .130), (.115, .205, .175), (.200, .215, .190), (.105, .150, .175), (.235, .175, .115)]
    def window(row, i, c, h, r, g, stonework, kind=0):
        """Draws the window of bay i on a floor strip."""
        w, hh, s = WIN; x0 = i * bay; S = (slice(None), slice(x0, x0 + bay)); C, Hh, Rr = c[S], h[S], r[S]; f = lambda a, b, d, e: ((X > a) & (X < b) & (Y > d) & (Y < e))
        su = f(-w / 2 - .16, w / 2 + .16, s - .02, s + hh + .24); C[su] = C[su] * .35 + np.array(stonework) * .65; Hh[su] += 8
        sill = f(-w / 2 - .22, w / 2 + .22, s - .16, s); C[sill] = np.array(stonework) * 1.08; Hh[sill] += 30; under = f(-w / 2 - .20, w / 2 + .20, s - .75, s - .16); C[under] *= (.80 + .20 * np.clip((s - .16 - Y[under]) / .59, 0, 1))[:, None]          # rain marks below the sill
        op = f(-w / 2, w / 2, s, s + hh); sky = np.clip((Y - s) / hh, 0, 1)[..., None]; gl = np.array((.030, .036, .046)) * (1 - sky) + np.array((.120, .125, .160)) * sky; C[op] = gl[op]; Hh[op] = -70; Rr[op] = .22
        fr = op & ((np.abs(X) < .035) | (np.abs(np.abs(X) - w / 2 + .03) < .035) | (np.abs(((Y - s) % (hh / 3)) - hh / 6) > hh / 6 - .022) | (Y > s + hh - .06)); C[fr] = np.array((.42, .40, .34)) * (.75 + .3 * g.random()); Hh[fr] = -45; Rr[fr] = .6
        sc = np.array(SH[int(g.integers(len(SH)))]) * (.85 + .35 * g.random()); lv = .78 + .30 * (np.sin(Y * 2 * math.pi / .075) > 0)
        for side in (-1, 1):
            if kind == 2 or (kind == 3 and side < 0): z = f(-w / 2 if side < 0 else .01, -.01 if side < 0 else w / 2, s, s + hh)          # closed leaf
            else: z = f(*(sorted((side * (w / 2 + .03), side * (w / 2 + .50)))), s - .02, s + hh + .02)
            if kind == 1: continue
            edge = np.minimum(np.abs(X - (side * (w / 2 + .03))), np.abs(X - side * (w / 2 + .50))) < .05 if kind == 0 else np.zeros_like(z); C[z] = (sc * np.where(edge, 1.0, lv)[..., None])[z]; Hh[z] = 26 if kind == 0 else -20; Rr[z] = .62
        top = f(-w / 2, w / 2, s + hh - .20, s + hh); C[top & op] *= .62                                             # shadow of the lintel
    for q, row in enumerate(("lime", "cream", "rose", "grey")):
        g = np.random.default_rng(7620 + q); c, h = lime(row, 10, 42, 7611) if row == "lime" else plaster(row, *PL[row], 7612 + q); c = c.copy(); h = h.copy(); r = np.full(h.shape, .88, np.float32)
        if row != "lime":          # places where the plaster has come off
            cs, hs = lime("lime", 10, 42, 7640 + q); hole = sstep(.42, .50, cut(big, row) * .6 + cut(mid, row) * .7)[..., None]; c = c * (1 - hole) + cs * .92 * hole; h = h * (1 - hole[..., 0]) + (hs - 12) * hole[..., 0]
        c *= (1 - .16 * sstep(20, 0, np.mgrid[0:256, 0:n][0].astype(np.float32)))[..., None]                       # dirt under each string course
        kinds = {"lime": (0, 0, 3, 0, 2, 0, 1, 0), "cream": (0, 0, 0, 2, 0, 3, 0, 0), "rose": (0, 2, 0, 0, 0, 1, 0, 3), "grey": (1, 1, 0, 1, 2, 1, 1, 0)}[row]
        for i in range(8): window(row, i, c, h, r, g, (.64, .60, .51) if row != "grey" else (.54, .53, .49), kinds[i])
        put(row, c, h, r)
    # ground floor: doors, shops, passages
    c, h = lime("ground", 9, 34, 7613); c = c.copy(); h = h.copy(); r = np.full(h.shape, .88, np.float32); c *= (1 - .30 * sstep(.9, 0., (256 - np.mgrid[0:256, 0:n][0]) / px))[..., None]; g = np.random.default_rng(7630); PA = [(.090, .165, .135), (.115, .170, .190), (.250, .120, .085), (.200, .150, .100)]
    def door(i, w, hh, kind, paint):
        S = (slice(None), slice(i * bay, i * bay + bay)); C, Hh, Rr = c[S], h[S], r[S]; ax = np.abs(X); arch = kind in ("arch", "gate", "door2"); top = hh + (np.sqrt(np.clip((w / 2) ** 2 - X ** 2, 0, None)) if arch else 0 * X); op = (ax < w / 2) & (Y < top); sur = (ax < w / 2 + .20) & (Y < (hh + np.sqrt(np.clip((w / 2 + .20) ** 2 - X ** 2, 0, None)) if arch else hh + .24)) & ~op; C[sur] = C[sur] * .4 + np.array((.64, .60, .51)) * .6; Hh[sur] += 12; p = np.array(PA[paint])
        if kind == "arch": C[op] = np.array((.030, .026, .022)) + (np.clip(Y, 0, 3)[..., None] * .006)[op]; Hh[op] = -90; return
        C[op] = p * .9; Hh[op] = -40; Rr[op] = .6
        if kind in ("door", "door2", "gate"): pl = op & (np.abs((X + 9) % .22 - .11) > .098); C[pl] *= .6; band = op & ((np.abs(Y - .5) < .05) | (np.abs(Y - 1.7) < .05)); C[band] = (.055, .052, .048); mid_ = op & (ax < .018); C[mid_] = (.03, .03, .03)
        if kind == "door": fl = op & (Y > hh - .42) & (ax < w / 2 - .08); C[fl] = (.055, .06, .075); Rr[fl] = .25
        if kind == "shop":
            gl = (ax < w / 2 - .10) & (Y > .75) & (Y < hh - .55); C[gl] = np.array((.085, .070, .055)) + .07 * np.clip(Y - .8, 0, 2)[..., None][gl]; Rr[gl] = .2; Hh[gl] = -70; bars = gl & (np.abs((X + 9) % .52 - .26) > .235); C[bars] = p; goods = gl & (Y < 1.15) & (g.random(X.shape) > .35); C[goods] = np.array((.36, .24, .12)); fas = op & (Y > hh - .50); C[fas] = p * 1.25; ln = op & (np.abs(Y - hh + .27) < .06) & (ax < w / 2 - .5); C[ln] = (.50, .43, .28)
    for i, (w, hh, k, p) in enumerate(((1.1, 2.2, "door", 0), (2.6, 2.75, "shop", 1), (1.7, 1.55, "arch", 0), (1.15, 2.2, "door", 2), (1.5, 1.7, "door2", 0), (2.1, 1.45, "gate", 3), (2.5, 2.75, "shop", 2), (1.6, 1.6, "arch", 0))): door(i, w, hh, k, p)
    put("ground", c, h, r)
    # roofs: the strip is 4 m of slope
    y0, y1 = ROW["clay"]; j, k, u, v = _grid(n, y1 - y0, n, 7651, 108, 12, 0.); t = np.clip(.5 + .50 * (k - .5) + .28 * cut(mid, "clay") + .12 * cut(lo, "clay"), 0, 1); c = ramp(t, [(0, (.315, .200, .145)), (.45, (.450, .285, .205)), (.8, (.535, .370, .270)), (1, (.560, .470, .380))]); prof = np.abs(np.cos(u * math.pi)); c = c * (.60 + .40 * prof ** .6)[..., None] * (.78 + .22 * v)[..., None]; li = sstep(.20, .55, cut(big, "clay") + .5 * cut(mid, "clay"))[..., None]; put("clay", c * (1 - .45 * li) + np.array((.33, .31, .20)) * .45 * li, prof * 55 + v * 18, .86)
    y0, y1 = ROW["slate"]; j, k, u, v = _grid(n, y1 - y0, n, 7652, 84, 14, .5); t = np.clip(.5 + .70 * (k - .5) + .25 * cut(mid, "slate"), 0, 1); c = ramp(t, [(0, (.200, .220, .240)), (.6, (.315, .335, .355)), (1, (.430, .430, .415))]); c = c * (.55 + .45 * sstep(0, 1.6, j))[..., None]; put("slate", c, v * 9 + k * 5, .62)
    # glass roof and wall: panes 0.75 x 0.5 m in green bars
    y0, y1 = ROW["glass"]; yy2, xx2 = np.mgrid[0:y1 - y0, 0:n].astype(np.float32); ux, uy = xx2 % 64, yy2 % (128 / 3); g = np.random.default_rng(7653); pv = g.random((3, 32))[(yy2 // (128 / 3)).astype(int), (xx2 // 64).astype(int)]; c = np.stack([.155 + .085 * pv, .190 + .085 * pv, .205 + .080 * pv], -1); bar = (ux < 4) | (ux > 61) | (uy < 3); post = (xx2 % 256 < 9); c[bar] = (.075, .150, .120); c[post] = (.065, .135, .108); put("glass", c.astype(np.float32), np.where(bar | post, 30, 0).astype(np.float32), np.where(bar | post, .55, .16).astype(np.float32))
    c, h = lime("p_lime", 4, 27, 7614); put("p_lime", c, h, .88)
    for k in ("cream", "rose"): c, h = plaster("p_" + k, *PL[k], 7615); put("p_" + k, c, h, .88)
    finish(out, "FarTown", WM, np.clip(rgb, 0, 1), H, R, M, ao_k=.6)

def tex_far_paint(out, n=512):
    """Painted, tarred and sun-bleached colours in fields of 64 pixels; fields without a colour repeat the first ones."""
    a, c, f = fbm(n, 12, 12, 4, 7691), fbm(n, 40, 40, 3, 7692), fbm(n, 6, 90, 3, 7693); rgb = np.zeros((n, n, 3), np.float32); R = np.zeros((n, n), np.float32); k = n // 8
    for i in range(64):
        name = PK[i % len(PK)]; S = (slice(i // 8 * k, i // 8 * k + k), slice(i % 8 * k, i % 8 * k + k)); t = np.clip(1 + .22 * a[S] + .14 * c[S] + (.22 if name in ("timber", "soil", "leaf", "straw", "stubble", "vine") else .06) * f[S], .5, 1.5)[..., None]; rgb[S] = np.array(PAINT[name], np.float32) * t; R[S] = .50 if name in ("green", "iron", "black", "red", "hull", "blue", "copper") else .80
    finish(out, "FarPaint", 4., np.clip(rgb, 0, 1), a * 2 + c, R + .06 * c, ao_k=.4)

def tex_far_leaves(out, n=1024):
    """Crowns seen from far: clumps of leaves, 6 m."""
    H = np.zeros((n, n), np.float32); a, b, c = worley(n, 15, 7701), worley(n, 34, 7702), fbm(n, 5, 5, 4, 7703); a = a[0] if isinstance(a, tuple) else a; b = b[0] if isinstance(b, tuple) else b
    h = np.clip(1 - a * 1.25, 0, 1) * .62 + np.clip(1 - b * 1.2, 0, 1) * .38; f = fbm(n, 120, 120, 2, 7704); t = np.clip(h * .95 + .14 * c + .10 * f, 0, 1); finish(out, "FarLeaves", 6., ramp(t, [(0, (.055, .080, .038)), (.42, (.150, .190, .085)), (.75, (.260, .295, .135)), (1, (.380, .390, .200))]), h * 420, .82 + 0 * h, ao_k=.5)

def tex_far_slope(out, n=1024):
    """Coast slope seen from far, 32 m: grass, scrub, sheep paths along the slope, some pale rock."""
    lo, mid, fine, big = fbm(n, 3, 3, 5, 7721), fbm(n, 14, 14, 4, 7722), fbm(n, 110, 110, 2, 7723), fbm(n, 5, 5, 3, 7724); w = worley(n, 26, 7725)[0]; path = np.abs(warp(fbm(n, 2, 22, 2, 7726), 0 * mid, mid * .012))
    g = ramp(np.clip(.5 + .45 * lo + .25 * mid + .14 * fine, 0, 1), [(0, (.175, .205, .095)), (.5, (.290, .310, .150)), (1, (.430, .405, .225))]); sc = sstep(.40, .22, w) * sstep(-.10, .22, big + .3 * mid); g = mix(g, col(.095, .130, .062) * (1 + .5 * fine[..., None]), sc * .85); pa = sstep(.035, .008, path) * .5; g = mix(g, col(.40, .36, .27), pa)
    rk = sstep(.30, .46, big * .55 + mid * .75 + .15 * fine) * (1 - sc); g = mix(g, col(.47, .44, .375) * (1 + .35 * fine[..., None] + .2 * mid[..., None]), rk * .8); finish(out, "FarSlope", 32., np.clip(g, 0, 1), sc * 700 + rk * 260 + mid * 350 + fine * 60, .92 + 0 * lo, ao_k=.5)

def tex_far_smoke(out, n=1024):
    """Chimney smoke: a rising column that bends with the wind, colour and coverage; the edges fade out."""
    y, x = np.mgrid[0:n, 0:n].astype(np.float32) / n; u = 1 - y; f1, f2, f3 = fbm(n, 4, 4, 5, 7711, .6), fbm(n, 9, 9, 4, 7712, .6), fbm(n, 3, 3, 4, 7713); mid = .16 + .62 * u ** 1.7 + .05 * f3 * u; w = .022 + .20 * u ** .9; d = np.abs(x - mid + .07 * f1 * (u + .05)) / w; a = np.clip(1.12 - d, 0, 1) ** 1.2 * np.clip(.62 + .85 * f2 + .25 * f1, 0, 1) * np.clip(1.12 - u * 1.02, 0, 1) ** .8; edge = sstep(0, .03, u) * sstep(0, .05, 1 - u) * sstep(0, .05, 1 - x) * sstep(0, .03, x); a = np.clip(a * 1.05, 0, .92) * edge
    t = np.clip(.45 + .5 * f2 + .35 * (x - mid) / w * .5, 0, 1); rgb = ramp(t, [(0, (.38, .38, .40)), (1, (.80, .79, .78))]); finish(out, "FarSmoke", 30., rgb, f2 * 30, .95 + 0 * a); q = lambda v: (np.clip(v, 0, 1) * 255 + .5).astype(np.uint8); write_png(f"{out}/T_BM_FarSmoke_BC.png", np.dstack([q(rgb), q(a)]))

FT = register_material("M_BM_FarTown", WM, tex_far_town); PT = register_material("M_BM_FarPaint", 4., tex_far_paint); core.PICTURES.add("M_BM_FarPaint"); LEAF = register_material("M_BM_FarLeaves", 6., tex_far_leaves); SMOKE = register_material("M_BM_FarSmoke", 30., tex_far_smoke, kind="masked"); RIDGE = register_material("M_BM_FarSlope", 32., tex_far_slope)
GLOW = register_material("M_BM_LampGlow", 1., kind="emissive", color=(1., .56, .22))                # the same glowing slot as in earlier batches: lit windows and lamps

getattr(core, "PALETTE", set()).add(PT)      # flat colour swatches: the sheet has no size in metres
core.TIMBER = PT          # the core builds a small block to set up its preview scene and looks for a texture of this batch

class Quads:
    """Collects quads in the frame (origin, turn about Z); corners go bottom left, bottom right, top right, top left as seen from outside."""
    def __init__(s): s.v, s.uv, s.c, s.g, s.m = [], [], [], [], []; s.o, s.R = np.zeros(3), np.eye(3)
    def at(s, p, yaw=0.): s.o = np.asarray(p, float); c, k = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); s.R = np.array([[c, -k, 0], [k, c, 0], [0, 0, 1.]]); return s
    def w(s, p): return np.asarray(p, float) @ s.R.T + s.o
    def quad(s, P, row, u0, u1, v0=0., v1=1., tint=.5, grime=.3, moss=0., vs=None):
        """u in metres along the sheet, v 0..1 = foot to top of the row."""
        if row in PAINT:
            i = PK.index(row); L = min(1., abs(u1 - u0) / 3.); o = (u0 * .37) % 1. * (1 - L); x = (i % 8 + .16 + .68 * o) / 8, (i % 8 + .16 + .68 * (o + L)) / 8; y = 1 - (i // 8 + .16) / 8, 1 - (i // 8 + .84) / 8; s.v.append(s.w(P)); s.uv.append([(x[0], y[1]), (x[1], y[1]), (x[1], y[0]), (x[0], y[0])]); s.c.append((0, 0, grime, tint)); s.m.append(1); return s
        a, b = ROW[row]; f = lambda v: 1 - (b - 2.5 - v * (b - a - 5)) / N_; s.v.append(s.w(P)); v = vs or (v0, v0, v1, v1); s.uv.append([(u0 / WM, f(v[0])), (u1 / WM, f(v[1])), (u1 / WM, f(v[2])), (u0 / WM, f(v[3]))]); s.c.append((0, 0, grime, tint)); s.m.append(0); return s
    def tri(s, a, b, c, row, u0, u1, uc, tint=.5, grime=.3, vt=1.): return s.quad([a, b, c, c], row, u0, u1, 0., vt, tint, grime)          # turned into a triangle on output
    def gable(s, a, b, c, row, tint=.5, grime=.3):
        """Gable triangle a, b (foot), c (top) in courses of 1.1 m."""
        a, b, c = (np.asarray(p, float) for p in (a, b, c)); m = max(1, round((c[2] - a[2]) / 1.1)); L = np.linalg.norm(b - a)
        for i in range(m):
            t, u = i / m, (i + 1) / m; o = i * 6.1; P = [a + (c - a) * t, b + (c - b) * t, b + (c - b) * u, a + (c - a) * u]
            if i < m - 1: s.quad(P, row, o, o + L * (1 - t), 0, 1, tint, grime)
            else: s.tri(P[0], P[1], c, row, o, o + L * (1 - t), 0, tint, grime)
        return s
    def gable_tri(s, a, b, c, row, u0, u1, v, front=True, tint=.5):
        """Triangle with its own heights in the row; back = seen from the other side."""
        P, w = ([a, b, c, c], (v[0], v[1], v[2], v[2])) if front else ([b, a, c, c], (v[1], v[0], v[2], v[2])); return s.quad(P, row, u0, u1, 0, 1, tint, vs=w)
    def fan(s, c, R, row, L=1., tint=.5, back=False):
        """Triangles from the point c to the line R (counter-clockwise as seen from outside)."""
        for a, b in zip(R[:-1], R[1:]): s.tri(*((a, b, c) if not back else (b, a, c)), row, 0, L, L / 2, tint)
        return s
    def glow(s, P): s.g.append(s.w(P)); return s
    def box(s, x0, x1, y0, y1, z0, z1, row, tint=.5, grime=.3, top=None, bottom=False, k=1., v=(0., 1.)):
        def q(P, L):
            m = max(1, round((z1 - z0) / 1.1)) if row in PLAINS else 1          # walls keep the size of their stones: courses of 1.1 m
            for i in range(m): a, c = [np.array(P[0]) * (1 - t) + np.array(P[3]) * t for t in (i / m, (i + 1) / m)], [np.array(P[1]) * (1 - t) + np.array(P[2]) * t for t in (i / m, (i + 1) / m)]; o = (z0 + i * 5.3) % 20; s.quad([a[0], c[0], c[1], a[1]], row, o, o + L * k, *v, tint, grime)
        q([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], x1 - x0); q([(x1, y1, z0), (x0, y1, z0), (x0, y1, z1), (x1, y1, z1)], x1 - x0); q([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], y1 - y0); q([(x0, y1, z0), (x0, y0, z0), (x0, y0, z1), (x0, y1, z1)], y1 - y0); s.quad([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top or row, .3, .3 + (x1 - x0) * k, 0, 1, tint, grime)
        if bottom: s.quad([(x0, y1, z0), (x1, y1, z0), (x1, y0, z0), (x0, y0, z0)], row, .3, .3 + (x1 - x0) * k, 0, 1, tint, grime)
        return s
    def beam(s, p, q, w, row="green", tint=.5, h=None):
        """Bar between two points: four sides, no ends."""
        p, q = np.asarray(p, float), np.asarray(q, float); d = (q - p) / np.linalg.norm(q - p); up = V(0, 0, 1) if abs(d[2]) < .95 else V(0, 1, 0); a = np.cross(d, up); a /= np.linalg.norm(a); c = np.cross(a, d); a = a * w / 2; c = c * (h or w) / 2; L = np.linalg.norm(q - p); K = [-a - c, a - c, a + c, -a + c]
        for i in range(4): m, n = K[i], K[(i + 1) % 4]; s.quad([p + n, p + m, q + m, q + n], row, .2, .2 + max(w, .2), 0, 1, tint)
        return s
    def cone(s, p, r0, r1, h, row, n=8, tint=.5, top=True, k=1.):
        a = np.arange(n + 1) * 2 * math.pi / n; p = np.asarray(p, float); c = np.stack([np.cos(a), np.sin(a), 0 * a], 1)
        m = max(1, round(math.hypot(h, r1 - r0) / 1.1)) if row in PLAINS else 1
        for j in range(m):
            ra, rb, za, zb, o = r0 + (r1 - r0) * j / m, r0 + (r1 - r0) * (j + 1) / m, h * j / m, h * (j + 1) / m, j * 4.7
            for i in range(n): s.quad([p + c[i] * ra + (0, 0, za), p + c[i + 1] * ra + (0, 0, za), p + c[i + 1] * rb + (0, 0, zb), p + c[i] * rb + (0, 0, zb)], row, o + i * 2 * math.pi * r0 / n * k, o + (i + 1) * 2 * math.pi * r0 / n * k, 0, 1, tint)
        if top and r1 > .01:
            for i in range(n): s.quad([p + (0, 0, h), p + c[i] * r1 + (0, 0, h), p + c[i + 1] * r1 + (0, 0, h), p + (0, 0, h)], row, .2, .5, 0, 1, tint)
        return s
    def out(s, b):
        P0, U0, C0, M0 = np.array(s.v), np.array(s.uv), np.array(s.c), np.array(s.m)
        for k, mat in enumerate((FT, PT)):
            if not len(M0) or not (M0 == k).any(): continue
            P, U, C = P0[M0 == k], U0[M0 == k], C0[M0 == k]; top, flat0 = np.linalg.norm(P[:, 2] - P[:, 3], axis=1) < 1e-6, np.linalg.norm(P[:, 0] - P[:, 3], axis=1) < 1e-6; q = ~top & ~flat0
            if q.any(): b.add(P[q].reshape(-1, 3), np.arange(q.sum() * 4).reshape(-1, 4), U[q], np.repeat(C[q], 4, 0), mat)
            t = ~q
            if t.any(): uv = U[t][:, :3].copy(); uv[:, 2, 0] = np.where(flat0[t], uv[:, 2, 0], (uv[:, 0, 0] + uv[:, 1, 0]) / 2); b.add(P[t][:, :3].reshape(-1, 3), np.arange(t.sum() * 3).reshape(-1, 3), uv, np.repeat(C[t], 3, 0), mat)
        if s.g: P = np.array(s.g); F = np.arange(len(P) * 4).reshape(-1, 4); b.add(P.reshape(-1, 3), F, np.tile([(0, 0), (1, 0), (1, 1), (0, 1)], (len(P), 1, 1)).astype(float), (0, 0, 0, .5), GLOW)
        return b

def house(q, p, yaw, n, d, fl, wall, roof, seed, drop=3., pitch=.42, hip=False, chim=2, lit=.12, side=(0, 0), bal=.35, sc=1., shop=True, awn=.3, dorm=0):
    """Town house of n bays (3 m each) and fl floors; p = middle of the front at street level, the front looks to -Y before the turn. Returns the tops of the chimneys (world)."""
    g = np.random.default_rng(seed); q.at(p, yaw); w = 3 * n * sc; x0, x1 = -w / 2, w / 2; h0 = 3.2; h = 2.95 * sc; H = h0 + h * (fl - 1); t = .25 + .5 * g.random(); gr = .15 + .35 * g.random(); o = int(g.integers(8)) * 3.; pl = PLAIN[wall]; t2 = .15 if wall == "grey" else t
    lv = [0, h0] + [h0 + h * (i + 1) for i in range(fl - 1)]
    if drop: q.quad([(x0, 0, -drop), (x1, 0, -drop), (x1, 0, 0), (x0, 0, 0)], "p_lime", 0, w, 0, 1, .4, .6); q.quad([(x1, 0, -drop), (x1, d, -drop), (x1, d, 0), (x1, 0, 0)], "p_lime", 0, d, 0, 1, .4, .6); q.quad([(x0, d, -drop), (x0, 0, -drop), (x0, 0, 0), (x0, d, 0)], "p_lime", 0, d, 0, 1, .4, .6)
    W, hh, s = WIN
    for i in range(fl):
        z0, z1 = lv[i], lv[i + 1]; row = "ground" if i == 0 and shop else wall; o_ = o if i % 2 == 0 else o + 3 * int(g.integers(8)); q.quad([(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], row, o_, o_ + 3 * n, 0, 1, t, gr); ob = 3 * int(g.integers(8)); q.quad([(x1, d, z0), (x0, d, z0), (x0, d, z1), (x1, d, z1)], wall, ob, ob + 3 * n, 0, 1, t, gr)
        for e, (xa, ya, yb, X) in enumerate(((x0, d, 0, x0), (x1, 0, d, x1))):
            u = 3 * int(g.integers(8)); m = max(1, round(d / 3)); q.quad([(X, ya, z0), (X, yb, z0), (X, yb, z1), (X, ya, z1)], wall if side[e] else pl, u, u + (3 * m if side[e] else d), 0, 1, t if side[e] else t2, gr)
        if row != "ground":
            zs = z0 + s / 3 * (z1 - z0); zt = z0 + (s + hh) / 3 * (z1 - z0)
            for k in range(n):
                if g.random() < lit: c = x0 + (k + .5) * 3 * sc; q.glow([(c - W / 2 * .82, -.03, zs + .08), (c + W / 2 * .82, -.03, zs + .08), (c + W / 2 * .82, -.03, zt - .12), (c - W / 2 * .82, -.03, zt - .12)])
        elif g.random() < .5: k = int(g.integers(n)); c = x0 + (k + .5) * 3 * sc; q.glow([(c - .35, -.03, 1.0), (c + .35, -.03, 1.0), (c + .35, -.03, 1.9), (c - .35, -.03, 1.9)])
        if 0 < i and g.random() < bal and n > 1:
            k = int(g.integers(n)); c = x0 + (k + .5) * 3 * sc; q.box(c - 1.15, c + 1.15, -.85, 0, z0 - .14, z0, "p_lime", .55, .4, bottom=True)
            for a, e in (((c - 1.12, -.82), (c + 1.12, -.82)), ((c - 1.12, -.82), (c - 1.12, 0)), ((c + 1.12, -.82), (c + 1.12, 0))): q.quad([(a[0], a[1], z0 + .82), (e[0], e[1], z0 + .82), (e[0], e[1], z0 + .95), (a[0], a[1], z0 + .95)], "copper", 0, 2, 0, 1, .2); q.quad([(e[0], e[1], z0 + .82), (a[0], a[1], z0 + .82), (a[0], a[1], z0 + .95), (e[0], e[1], z0 + .95)], "copper", 0, 2, 0, 1, .2)
            for xx in np.linspace(c - 1.12, c + 1.12, 6): q.box(xx - .025, xx + .025, -.845, -.795, z0, z0 + .85, "copper", .2)
    q.box(x0 - .06, x1 + .06, -.10, 0, h0 - .12, h0 + .06, "p_lime", .6, .4, bottom=True)                       # string course
    if shop and g.random() < awn: c = x0 + (int(g.integers(n)) + .5) * 3 * sc; q.quad([(c - 1.45, -1.55, 2.25), (c + 1.45, -1.55, 2.25), (c + 1.45, -.02, 2.95), (c - 1.45, -.02, 2.95)], "p_cream" if g.random() < .7 else "p_rose", 0, 3, 0, 1, .9, .1); q.quad([(c + 1.45, -1.55, 2.24), (c - 1.45, -1.55, 2.24), (c - 1.45, -.02, 2.94), (c + 1.45, -.02, 2.94)], "p_cream", 0, 3, 0, 1, .3, .3)
    # roof
    e, eg = .45, .22; rise = pitch * d / 2; ur = 3 * int(g.integers(8)); T_ = .3 + .5 * g.random(); zc = H + rise; th = .16; sl = math.hypot(d / 2 + e, rise + pitch * e); V1 = min(1.6, sl / 4)
    def cover(P, u0, u1): q.quad(P, roof, u0, u1, 0, 1, T_, .3, .15 * (roof == "slate"))
    ye0, ye1, ze = -e, d + e, H - pitch * e
    if not hip:
        a, c = x0 - eg, x1 + eg; m = d / 2
        cover([(a, ye0, ze + th), (c, ye0, ze + th), (c, m, zc + th), (a, m, zc + th)], ur, ur + c - a); cover([(c, ye1, ze + th), (a, ye1, ze + th), (a, m, zc + th), (c, m, zc + th)], ur, ur + c - a)
        for y, s_ in ((ye0, 1), (ye1, -1)): P = [(a, y, ze), (c, y, ze), (c, y, ze + th), (a, y, ze + th)]; q.quad(P if s_ > 0 else [P[1], P[0], P[3], P[2]], "timber", 0, w, 0, 1, .4); P = [(a, s_ and (d / 2), zc), (c, d / 2, zc), (c, y, ze), (a, y, ze)]; q.quad(P if s_ > 0 else [P[1], P[0], P[3], P[2]], "timber", 0, w, 0, 1, .2)
        for X, s_ in ((a, -1), (c, 1)):
            for y0_, y1_, z0_, z1_ in ((ye0, m, ze, zc), (m, ye1, zc, ze)): P = [(X, y0_, z0_), (X, y1_, z1_), (X, y1_, z1_ + th), (X, y0_, z0_ + th)]; q.quad(P if s_ > 0 else [P[1], P[0], P[3], P[2]], "timber", 0, 3, 0, 1, .5)
        for X, P in ((x0, [(x0, d, H), (x0, 0, H), (x0, m, zc)]), (x1, [(x1, 0, H), (x1, d, H), (x1, m, zc)])): q.gable(*P, pl, t2, gr)
        ridge = (x0 + .8, x1 - .8, m)
    else:
        a, c = x0 - e, x1 + e; m = d / 2; r_ = min(m, w / 2 - .4); A_ = [(a, ye0, ze + th), (c, ye0, ze + th), (c, ye1, ze + th), (a, ye1, ze + th)]; r0, r1 = (x0 + r_, m, zc + th), (x1 - r_, m, zc + th); cover([A_[0], A_[1], r1, r0], ur, ur + c - a); cover([A_[2], A_[3], r0, r1], ur, ur + c - a); q.tri(A_[1], A_[2], r1, roof, 0, d, d / 2, T_); q.tri(A_[3], A_[0], r0, roof, 0, d, d / 2, T_)
        for i in range(4): P, Q = A_[i], A_[(i + 1) % 4]; q.quad([(P[0], P[1], ze), (Q[0], Q[1], ze), Q, P], "timber", 0, 6, 0, 1, .4)
        q.quad([(a, ye1, ze), (c, ye1, ze), (c, ye0, ze), (a, ye0, ze)], "timber", 0, w, 0, 1, .2); ridge = (x0 + r_, x1 - r_, m)
    tops = []
    for i in range(chim):
        x = ridge[0] + (ridge[1] - ridge[0]) * (g.random() if chim > 1 else .5) if hip else (x0 + .55 if i % 2 == 0 else x1 - .55); y = m + (g.random() - .5) * d * .35; zb = zc - pitch * abs(y - m) - .3; zt = zc + .75 + .6 * g.random(); lw = .42 + .2 * g.random(); q.box(x - .32, x + .32, y - lw, y + lw, zb, zt, "p_lime" if g.random() < .6 else "p_rose", .3 + .4 * g.random(), .7); q.box(x - .40, x + .40, y - lw - .08, y + lw + .08, zt - .22, zt - .08, "p_lime", .6, .5, bottom=True)
        for yy in np.linspace(y - lw * .55, y + lw * .55, 2 if lw < .52 else 3): q.box(x - .11, x + .11, yy - .11, yy + .11, zt, zt + .42, "p_rose", .25, .3)
        tops.append(q.w((x, y, zt + .4)))
    for i in range(dorm):
        x = x0 + (i + .5) * w / dorm + (g.random() - .5) * .8; yb = .9; zb = H + pitch * yb + th; dh = 1.25; yk = yb + dh / pitch; q.quad([(x - .6, yb, zb), (x + .6, yb, zb), (x + .6, yb, zb + dh), (x - .6, yb, zb + dh)], pl, 0, 1.2, 0, 1, t2); q.glow([(x - .32, yb - .02, zb + .2), (x + .32, yb - .02, zb + .2), (x + .32, yb - .02, zb + 1.05), (x - .32, yb - .02, zb + 1.05)]) if g.random() < lit * 2 else q.quad([(x - .36, yb - .02, zb + .15), (x + .36, yb - .02, zb + .15), (x + .36, yb - .02, zb + 1.1), (x - .36, yb - .02, zb + 1.1)], "glass", .1, .9, .1, .9, .2)
        q.tri((x + .6, yb, zb), (x + .6, yk, zb + dh), (x + .6, yb, zb + dh), pl, 0, 2, 0, t2); q.tri((x - .6, yk, zb + dh), (x - .6, yb, zb), (x - .6, yb, zb + dh), pl, 0, 2, 0, t2)
        for s_ in (1, -1): P = [(x + s_ * .78, yb - .2, zb + dh - .10), (x + s_ * .78, yk + .3, zb + dh - .10), (x, yk + 1.1, zb + dh + .38), (x, yb - .2, zb + dh + .38)]; q.quad(P if s_ > 0 else [P[1], P[0], P[3], P[2]], roof, 0, 3, 0, .4, T_)
        q.tri((x - .72, yb - .01, zb + dh - .06), (x + .72, yb - .01, zb + dh - .06), (x, yb - .01, zb + dh + .36), pl, 0, 1.4, .7, t2)
    return tops

def tree(b, p, h, r, seed, kind="round", tone=.5):
    """Crown of a few leaf clumps on a short trunk; low count, meant for more than 100 m."""
    g = np.random.default_rng(seed); p = np.asarray(p, float); q = Quads().at(p); q.cone((0, 0, -.6), .022 * h + .06, .012 * h + .04, h * .55 + .6, "timber", 5, .3, top=False); q.out(b); t = np.clip(tone + g.normal() * .16, 0, 1)
    if kind == "poplar": L = [(0, 0, h * .55, r * .55, h * .46), (g.normal() * .1 * r, 0, h * .33, r * .62, h * .24)]
    elif kind == "cypress": L = [(0, 0, h * .50, r * .42, h * .50)]
    else:
        L = [(0, 0, h * .66, r * .72, h * .32)]
        for i in range(4): a = i * 1.571 + g.random(); L.append((math.cos(a) * r * .52, math.sin(a) * r * .52, h * (.42 + .24 * g.random()), r * (.46 + .16 * g.random()), h * .21))
    for i, (x, y, z, rr, rz) in enumerate(L): blob(b, p + (x, y, z), (rr, rr, rz), LEAF, key_seed(seed, i), sub=2 if i == 0 else 1, amp=.34 if kind == "round" else .20, freq=1.9, grime=.2); b.C[-1][:, 3] = np.clip(t + .25 * (b.V[-1][:, 2] - (p[2] + z)) / rz, 0, 1); b.C[-1][:, :2] = 0

def scrub(b, P, seed, r=(.5, 1.1)):
    """Bushes and overgrown corners at the points P."""
    g = np.random.default_rng(seed)
    for i, (x, y, z) in enumerate(P): k = g.uniform(*r); blob(b, (x, y, z + k * .35), (k * g.uniform(1., 1.7), k * .85, k * g.uniform(.7, 1.2)), LEAF, key_seed(seed, i), 1, .36, 1.8, grime=.35); b.C[-1][:, :2] = 0; b.C[-1][:, 3] = .3 + .5 * g.random()

def wood_crown(b, p, h, r, seed, tone):
    """Tree inside a closed wood: one uneven crown, its neighbours hide the trunk."""
    g = np.random.default_rng(seed); blob(b, np.asarray(p, float) + (0, 0, h * .56), (r, r * (.86 + .28 * g.random()), h * .47), LEAF, seed, sub=1, amp=.42, freq=1.7, grime=.2); v = b.V[-1]; t = (v[:, 2] - p[2] - h * .56) / (h * .47); v[:, 2] -= h * .47 * .55 * np.clip(t - .55, 0, None)          # rounded top
    b.C[-1][:, 3] = np.clip(tone + .30 * (v[:, 2] - p[2] - h * .56) / (h * .47), 0, 1); b.C[-1][:, :2] = 0

def ground(b, X, Y, Z, moss=.6, tint=.5, rock=.35):
    """Strip or sheet of ground on the grid X, Y, Z (arrays nx x ny) with the far-ground sheet."""
    P = np.stack([X, Y, Z], -1); nx, ny = X.shape; I = np.arange(nx * ny).reshape(nx, ny); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); Vv = P.reshape(-1, 3); n = np.zeros_like(Vv); f = np.cross(Vv[F[:, 1]] - Vv[F[:, 0]], Vv[F[:, 3]] - Vv[F[:, 0]])
    for k in range(4): np.add.at(n, F[:, k], f)
    nz = n[:, 2] / np.maximum(np.linalg.norm(n, axis=1), 1e-9); m = np.clip((nz - .62) * 3.2, 0, 1) * moss; UV = Vv[:, :2] / TILE_M[RIDGE] + (np.c_[0 * Vv[:, 2], Vv[:, 2] / TILE_M[RIDGE]]); b.add(Vv, F, UV[F], np.stack([0 * m, 0 * m, .25 + 0 * m, np.clip(tint + .3 * (m - .5), 0, 1)], 1), RIDGE); return b

_fp = core.frame_preview
def far_preview(objs, path, pitch=None, az=-125., fill=.80, lens=32, **k):
    """Big pieces: the camera looks down at the given pitch instead of standing at eye level."""
    if pitch is not None:
        P = np.array([o.matrix_world @ core.Vector(c) for o in objs for c in o.bound_box]); lo, hi = P.min(0), P.max(0); ext = hi - lo; a = math.radians(az); d = np.array([math.cos(a), math.sin(a)]); edge = abs(ext[0] / 2 * d[1]) + abs(ext[1] / 2 * d[0]); t = 18 / lens; dist = max((edge + 1.35) / t, ext[2] / 2 / (t * .625)) * fill + abs(ext[0] / 2 * d[0]) + abs(ext[1] / 2 * d[1]); k["eye"] = max(1.65, ext[2] * .3 + dist * math.tan(math.radians(pitch)))
    bpy.data.objects["PV_Cam"].data.clip_end = 3000.; G = bpy.data.objects["PV_Ground"]; old = tuple(G.scale); G.scale = (max(old[0], 40.),) * 2 + (1,); _fp(objs, path, az=az, fill=fill, lens=lens, **k); G.scale = old
core.frame_preview = far_preview
