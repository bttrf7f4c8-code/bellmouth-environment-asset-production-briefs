#!/usr/bin/env python3
"""ORRA Batch_002 - Terrain and geological formations, ORRA-0121 to ORRA-0140 (variant V1, primary naturally eroded formation).

    python generator.py --previews                                   # bpy as a module (pip install bpy==5.2.6)
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 121,128  --skip-textures  --detail 0.5  --samples 40  --threads 2  --closeups  --out DIR

Rock is modelled as implicit solids: a table of sedimentary beds (shared with the cliff texture) sets how far each layer
stands proud, joint sets break the beds into blocks with their own recession, and a surface-nets mesher turns the field
into geometry. Basalt columns, talus and clay plates are built as explicit fractured pieces.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orra_core import *
import orra_core as core

CAT = "Terrain and geological formations"

# =====================================================================================
# A. STRATIGRAPHY shared by geometry and texture: (thickness m, hardness 0..1), 4 m cycle
# =====================================================================================
CYCLE = 4.0
BEDS = [(.62, .95), (.16, .15), (.34, .60), (.22, .05), (.48, .85), (.26, .50), (.12, .10), (.74, 1.0), (.20, .20), (.30, .65), (.14, .05), (.42, .70)]
_B0 = np.r_[0, np.cumsum([b[0] for b in BEDS])]; _BH = np.array([b[1] for b in BEDS])

def bed_lookup(z):
    """World bed height -> (absolute bed index, position 0..1 inside the bed, hardness, thickness)."""
    c = np.floor(z / CYCLE); f = z - c * CYCLE; i = np.clip(np.searchsorted(_B0, f, side="right") - 1, 0, len(BEDS) - 1); th = _B0[i + 1] - _B0[i]
    return (c * len(BEDS) + i).astype(np.int64), (f - _B0[i]) / th, _BH[i], th

# =====================================================================================
# B. BATCH TEXTURES
# =====================================================================================
def strokes(n, count, lmin, lmax, seed, curl=.03):
    """Vectorised short curved strokes: (stroke id, x px, y px, position 0..1 along the stroke)."""
    r = np.random.default_rng(seed); k = int(lmax); t = np.arange(k)[None]; L = r.uniform(lmin, lmax, (count, 1)); a = r.uniform(0, 6.283, (count, 1)) + r.uniform(-curl, curl, (count, 1)) * t
    x = (r.random((count, 1)) * n + np.cumsum(np.cos(a), 1)).astype(int) % n; y = (r.random((count, 1)) * n + np.cumsum(np.sin(a), 1)).astype(int) % n; m = t < L; i = np.broadcast_to(np.arange(count)[:, None], m.shape); return i[m], x[m], y[m], (t / L)[m]

def cool(rgb, k):
    """Pull stone and clay towards muted grey: damp Atlantic coast, not desert."""
    return (rgb * (1 - k) + rgb.mean(-1, keepdims=True) * col(1.0, 1.0, .965) * k) * .90

def tex_cliff(out, n=2048):
    lo, mid, fine = fbm(n, 3, 3, 5, 201), fbm(n, 16, 16, 6, 202, .58), fbm(n, 220, 220, 2, 203); hi = fbm(n, 56, 56, 4, 204, .6)
    zz = np.broadcast_to(((1 - (np.arange(n) + .5) / n) * CYCLE)[:, None], (n, n)).astype(np.float32) + .022 * mid + .008 * hi
    i, t, h, th = bed_lookup(zz % CYCLE); i %= len(BEDS); rb = np.random.default_rng(205).random(len(BEDS)).astype(np.float32)[i]; edge = np.minimum(t, 1 - t) * th
    lam = warp(fbm(n, 2, 230, 3, 206, .6), 0 * mid, mid * .006); lamc = warp(fbm(n, 2, 60, 4, 207, .6), 0 * mid, lo * .012 + mid * .008)
    yy, xx = np.meshgrid(np.arange(n), np.arange(n), indexing="ij"); cross = warp(fbm(n, 6, 90, 3, 208, .6), (0 * xx).astype(np.float32), (((xx * .5) % n) / n).astype(np.float32) * 0 + .02 * lo)   # low-angle cross-lamination
    grain = np.where(h > .8, cross * .55 + lamc * .45, lam * .7 + lamc * .6); wx, wy = fbm(n, 60, 60, 3, 209) * .006, fbm(n, 60, 60, 3, 210) * .006
    F1, _, I = worley(n, 150, 211); hon = sstep(.46, .12, warp(F1, wx * 1.4, wy * 1.4)) * sstep(.12, .5, fbm(n, 6, 9, 4, 212)) * (h > .45)          # honeycomb weathering patches
    cr = 1 - np.abs(warp(fbm(n, 7, 3, 5, 213, .55), mid * .02, lo * .03)); crack = sstep(.990, .999, cr) * (h > .4) * sstep(-.1, .4, fbm(n, 5, 5, 3, 216)); part = sstep(.014, .0, edge)
    H = h * 5 + mid * 3.2 + hi * 1.8 + grain * (2.4 - h * .8) + fine * .35 - hon * 4.5 - crack * 4 - part * 4
    tone = np.clip(.5 + .40 * grain + .26 * mid + .22 * lo + .15 * hi + (rb - .5) * .30, 0, 1)
    hard = ramp(tone, [(0, (.45, .375, .28)), (.4, (.595, .515, .40)), (.7, (.695, .62, .50)), (1, (.79, .725, .61))]); soft = ramp(tone, [(0, (.30, .262, .21)), (.5, (.43, .378, .30)), (1, (.545, .485, .39))])
    rgb = mix(soft, hard, np.clip(.12 + 1.0 * h, 0, 1)); rgb = mix(rgb, col(.52, .31, .17), sstep(.15, .6, lamc + .5 * lo) * (rb > .55) * .42)          # iron-rich laminae
    seep = sstep(.12, .55, warp(fbm(n, 34, 2, 4, 214, .55), mid * .01, 0 * mid)) * sstep(-.2, .3, lo); rgb = mix(rgb, rgb * col(.56, .55, .53), seep * .55)
    lf = sstep(.20, .36, warp(fbm(n, 12, 12, 6, 215, .62), wx, wy) + .1 * hi) * (h > .4); rgb = mix(rgb, col(.70, .71, .655), lf * .34); rgb = rgb * (1 + fine * .11)[..., None]
    dirt = np.clip(hon * .34 + crack * .55 + part * .75 + sstep(0, -.6, mid + .4 * hi) * .35, 0, 1); rgb = mix(rgb, col(.20, .17, .135), dirt * .72)
    bt = np.array([0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0], np.float32)[i]; rgb = (rgb * .34 + rgb.mean(-1, keepdims=True) * mix(np.broadcast_to(col(1.0, .985, .945), rgb.shape), col(.90, .965, 1.0), bt) * .66) * (.86 - .05 * bt)[..., None]          # muted grey stone, cool slate beds between warmer ones
    finish(out, "CliffStrata", 4.0, rgb, H, .84 + .08 * mid - .05 * h + .06 * dirt, ao_px=(2, 8, 24))

def tex_basaltrock(out, n=2048):
    lo, mid, hi, fine = fbm(n, 3, 3, 5, 221), fbm(n, 14, 14, 6, 222, .58), fbm(n, 60, 60, 4, 223, .6), fbm(n, 230, 230, 2, 224); wx, wy = fbm(n, 24, 24, 4, 225) * .010, fbm(n, 24, 24, 4, 226) * .010
    def facets(f, seed):                                                     # conchoidal chips: each cell is a tilted plane
        r = np.random.default_rng(seed); px, py, a, b = (r.random((f, f)).astype(np.float32) for _ in range(4)); x = np.arange(n, dtype=np.float32) * f / n; xi = x.astype(int); xf = x - xi; best = np.full((n, n), 9., np.float32); Hh = np.zeros((n, n), np.float32)
        for oy in (-1, 0, 1):
            for ox in (-1, 0, 1):
                ix = np.ix_((xi + oy) % f, (xi + ox) % f); dx, dy = xf[None] - px[ix] - ox, xf[:, None] - py[ix] - oy; d = dx * dx + dy * dy; m = d < best; best = np.where(m, d, best); Hh = np.where(m, dx * (a[ix] - .5) + dy * (b[ix] - .5) - d * .25, Hh)
        return warp(Hh, wx, wy)
    f1, f2 = facets(9, 227), facets(31, 228); cr = 1 - np.abs(warp(fbm(n, 5, 5, 5, 229, .55), wx * 2, wy * 2)); crack = sstep(.982, .998, cr)
    H = f1 * 16 + f2 * 5 + mid * 2.2 + hi * 1.0 + fine * .3 - crack * 1.8
    tone = np.clip(.5 + .5 * f1 + .35 * f2 + .30 * mid + .22 * lo + .18 * hi, 0, 1); rgb = ramp(tone, [(0, (.155, .16, .17)), (.45, (.245, .25, .26)), (.75, (.335, .337, .335)), (1, (.44, .435, .42))]) * (1 + fine * .16)[..., None]
    rgb = mix(rgb, col(.40, .27, .17), sstep(.12, .6, fbm(n, 5, 5, 5, 230)) * .42); lf = sstep(.17, .33, warp(fbm(n, 10, 10, 6, 231, .62), wx, wy) + .1 * hi)
    rgb = mix(rgb, mix(np.broadcast_to(col(.60, .61, .57), rgb.shape), col(.66, .52, .24), sstep(.05, .2, fbm(n, 5, 5, 3, 232))), lf * .50); rgb = mix(rgb, col(.09, .09, .095), np.clip(crack * .42 + sstep(0, -.6, mid) * .3, 0, 1))
    finish(out, "BasaltRock", 2.0, rgb, H, .74 + .10 * mid + .10 * lf, ao_px=(2, 8, 24))

def tex_silt(out, n=1024):
    lo, mid, hi, fine = fbm(n, 3, 3, 5, 241), fbm(n, 12, 12, 5, 242), fbm(n, 50, 50, 3, 243), fbm(n, 180, 180, 2, 244); rip = np.sin(2 * np.pi * (np.arange(n)[:, None] / n * 26 + 1.6 * lo + .5 * mid)).astype(np.float32); F1, _, I = worley(n, 46, 245); cast = sstep(.26, .06, F1) * (I > .86)
    H = lo * 6 + mid * 3 + rip * 1.3 * sstep(-.2, .3, lo) + hi * .9 + fine * .2 + cast * 2.0; ID = np.full((n, n), -1., np.float32); hpx = H * n / 2000; hpx, ID = pebble_layer(n, 260, 2, 6, 246, hpx, ID, .5); st = ID >= 0
    rgb = ramp(np.clip(.5 + .4 * lo + .35 * mid + .15 * rip + .15 * fine, 0, 1), [(0, (.145, .13, .11)), (.5, (.225, .205, .175)), (1, (.325, .30, .255))]); rgb = mix(rgb, col(.20, .22, .12), sstep(.1, .5, fbm(n, 5, 5, 4, 247)) * .4); rgb = np.where(st[..., None], ramp(ID, [(0, (.30, .29, .27)), (1, (.48, .44, .38))]), rgb)
    finish(out, "WetSilt", 2.0, rgb, hpx * 2000 / n, np.where(st, .5, .40 + .18 * mid + .10 * hi), ao_k=.6)

def tex_shingle(out, n=2048):
    lo, mid, fine = fbm(n, 3, 3, 4, 251), fbm(n, 20, 20, 5, 252), fbm(n, 240, 240, 2, 253); H = lo * 8 + mid * 4; ID = np.full((n, n), -1., np.float32); H, ID = pebble_layer(n, 9000, 5, 13, 254, H, ID, .25, .6); H, ID = pebble_layer(n, 3600, 12, 27, 255, H, ID, .30, .55); H, ID = pebble_layer(n, 700, 24, 44, 256, H, ID, .34, .5); st = ID >= 0
    peb = ramp(np.clip(ID, 0, 1), [(0, (.27, .28, .295)), (.22, (.40, .405, .41)), (.42, (.52, .50, .455)), (.60, (.62, .575, .49)), (.74, (.72, .70, .655)), (.84, (.50, .40, .31)), (.93, (.46, .30, .235)), (1, (.33, .35, .33))]) * (1 + fine * .10 + mid * .10)[..., None]
    sand = ramp(np.clip(.5 + .5 * mid + .4 * fine, 0, 1), [(0, (.23, .205, .17)), (1, (.41, .37, .305))]); finish(out, "CoastalShingle", 2.0, cool(np.where(st[..., None], peb, sand), .30), blur(H, .6) * 2000 / n * .8, np.where(st, .58, .9) + .04 * mid, ao_k=.8)

def tex_grasssoil(out, n=2048):
    lo, mid, hi, fine = fbm(n, 3, 3, 5, 261), fbm(n, 14, 14, 6, 262), fbm(n, 70, 70, 3, 263), fbm(n, 240, 240, 2, 264); H = lo * 9 + mid * 8 + hi * 2 + fine * .6
    rgb = ramp(np.clip(.5 + .4 * lo + .4 * mid + .2 * hi, 0, 1), [(0, (.15, .125, .085)), (.5, (.235, .20, .14)), (1, (.335, .29, .205))]); r = np.random.default_rng(265); lush = np.clip(.5 + 1.1 * fbm(n, 5, 5, 5, 266), 0, 1)
    for cnt, l0, l1, sd, pal, hgt in ((26000, 14, 46, 267, ((.36, .30, .19), (.52, .45, .29)), 2.0), (52000, 12, 40, 268, ((.13, .175, .06), (.27, .325, .115)), 3.4), (26000, 14, 44, 269, ((.22, .275, .09), (.40, .43, .19)), 4.6)):
        i, x, y, t = strokes(n, cnt, l0, l1, sd); ok = (r.random(cnt) < (lush[y[np.r_[0, np.flatnonzero(np.diff(i)) + 1]], x[np.r_[0, np.flatnonzero(np.diff(i)) + 1]]] * 1.25 if hgt > 2.1 else 2))[i]; i, x, y, t = i[ok], x[ok], y[ok], t[ok]; c = (col(*pal[0]) + (col(*pal[1]) - col(*pal[0])) * r.random((cnt, 1))).astype(np.float32); prof = hgt * np.sin(np.pi * np.clip(t * .9 + .08, 0, 1)); base = H[y, x] + prof
        for oy in (0, 1): rgb[(y + oy) % n, x] = c[i] * (.72 + .4 * t)[:, None]; H[(y + oy) % n, x] = np.minimum(base, lo[(y + oy) % n, x] * 9 + mid[(y + oy) % n, x] * 8 + 9)
    finish(out, "GrassSoil", 2.0, rgb, blur(H, .8), .92 - .05 * lush, ao_k=.6)

def tex_clay(out, n=1024):
    lo, mid, hi, fine = fbm(n, 3, 3, 5, 271), fbm(n, 12, 12, 5, 272), fbm(n, 60, 60, 3, 273), fbm(n, 200, 200, 2, 274); wx, wy = fbm(n, 16, 16, 4, 275) * .014, fbm(n, 16, 16, 4, 276) * .014; F1, F2, I = worley(n, 34, 277); hair = sstep(.05, .012, warp(F2 - F1, wx, wy)) * sstep(.05, .4, fbm(n, 5, 5, 4, 278)); H = lo * 3 + mid * 2 + hi * .9 + fine * .25 - hair * 1.6
    rgb = ramp(np.clip(.5 + .45 * lo + .35 * mid + .2 * hi + .1 * fine, 0, 1), [(0, (.355, .315, .26)), (.5, (.475, .43, .365)), (1, (.60, .56, .485))]); finish(out, "ClayCrust", 2.0, mix(cool(rgb, .50) * .78, col(.24, .205, .165), hair * .7), H, .86 + .07 * mid)

def tex_ridge(out, n=1024):
    """Distant coastal ridge, 64 m tile, V = height above the waterline. Only for far backdrop meshes."""
    lo, mid, hi = fbm(n, 4, 4, 5, 281), fbm(n, 16, 16, 5, 282, .6), fbm(n, 80, 80, 3, 283, .6); st = warp(fbm(n, 2, 26, 4, 284, .6), 0 * mid, mid * .02); gull = warp(fbm(n, 22, 3, 5, 285, .6), mid * .02, 0 * mid); rgb = ramp(np.clip(.5 + .5 * st + .35 * gull + .2 * hi, 0, 1), [(0, (.27, .24, .20)), (.5, (.455, .405, .33)), (1, (.62, .565, .47))])
    veg = sstep(.02, .35, lo + .5 * mid - .25 * gull); g = ramp(np.clip(.5 + .5 * mid + .4 * hi, 0, 1), [(0, (.115, .145, .07)), (1, (.285, .31, .15))]); finish(out, "DistantRidge", 64.0, mix(cool(rgb, .60), g, veg * .8), (st * 500 + gull * 1600 + mid * 900 + hi * 350), .92 + .04 * mid, ao_k=.5)

CLIFF = register_material("M_BM_CliffStrata", CYCLE, tex_cliff); BROCK = register_material("M_BM_BasaltRock", 2., tex_basaltrock); SILT = register_material("M_BM_WetSilt", 2., tex_silt)
SHINGLE = register_material("M_BM_CoastalShingle", 2., tex_shingle); GRASS = register_material("M_BM_GrassSoil", 2., tex_grasssoil); CLAY = register_material("M_BM_ClayCrust", 2., tex_clay); RIDGE = register_material("M_BM_DistantRidge", 64., tex_ridge)

# =====================================================================================
# C. IMPLICIT ROCK TOOLKIT (fields are distance-like: negative inside)
# =====================================================================================
def surface_nets(D, lo, vox):
    """Naive surface nets, fully vectorised. Returns vertices and outward quads; open where the solid leaves the grid."""
    S = D < 0; c = S[:-1, :-1, :-1].astype(np.int8)
    for o in ((0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)): c = c + S[tuple(slice(1, None) if k else slice(None, -1) for k in o)]
    act = (c > 0) & (c < 8); I = np.full(act.shape, -1, np.int64); cells = np.stack(np.nonzero(act), 1); I[act] = np.arange(len(cells)); i, j, k = cells.T; P = np.zeros((len(cells), 3)); W = np.zeros(len(cells))
    cor = [(a, b, d) for a in (0, 1) for b in (0, 1) for d in (0, 1)]; val = {o: D[i + o[0], j + o[1], k + o[2]] for o in cor}
    for a in cor:
        for ax in range(3):
            if a[ax]: continue
            e = tuple(1 if q == ax else a[q] for q in range(3)); va, vb = val[a], val[e]; m = (va < 0) != (vb < 0); t = np.where(m, va / np.where(m, va - vb, 1), 0); p = np.tile(np.array(a, float), (len(cells), 1)); p[:, ax] += t; P += p * m[:, None]; W += m
    V = (cells + P / W[:, None]) * vox + np.asarray(lo, float); Q = []
    for ax in range(3):
        b, d = (ax + 1) % 3, (ax + 2) % 3; s0 = np.moveaxis(S, ax, 0); chg = s0[:-1] != s0[1:]; sg = s0[:-1]; n0, n1, n2 = np.nonzero(chg); ins = sg[n0, n1, n2]; rest = [q for q in range(3) if q != ax]; g = np.empty((len(n0), 3), np.int64); g[:, ax] = n0; g[:, rest[0]] = n1; g[:, rest[1]] = n2
        ok = (g[:, b] > 0) & (g[:, d] > 0) & (g[:, b] < S.shape[b] - 1) & (g[:, d] < S.shape[d] - 1); g, ins = g[ok], ins[ok]
        def cell(db, dd): h = g.copy(); h[:, b] -= db; h[:, d] -= dd; return I[h[:, 0], h[:, 1], h[:, 2]]
        q = np.stack([cell(1, 1), cell(0, 1), cell(0, 0), cell(1, 0)], 1); Q.append(np.where(ins[:, None], q, q[:, ::-1]))
    return V, np.concatenate(Q)

def vnormals(V, F):
    f3 = np.where(F[:, 3] >= 0, F[:, 3], F[:, 2]) if F.shape[1] == 4 else F[:, 2]; n = np.cross(V[F[:, 2]] - V[F[:, 0]], V[f3] - V[F[:, 1]] if F.shape[1] == 4 else V[F[:, 2]] - V[F[:, 1]]); N = np.zeros_like(V)
    for c in range(F.shape[1]):
        m = F[:, c] >= 0
        for a in range(3): N[:, a] += np.bincount(F[m, c], n[m, a], len(V))
    return N / np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None], n / np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]

def neighbour_mean(V, F, it=1):
    P = V.copy(); a = np.concatenate([F[:, k] for k in range(4)]); b = np.concatenate([F[:, (k + 1) % 4] for k in range(4)]); a, b = np.r_[a, b], np.r_[b, a]; w = np.bincount(a, minlength=len(V))
    for _ in range(it): P = np.stack([np.bincount(a, P[b, c], len(V)) for c in range(3)], 1) / np.maximum(w, 1)[:, None]
    return P

def pn(V, f, seed, octs=2, per=None, gain=.5):
    """fbm on points; with per the noise repeats in x with that period."""
    if per is None: return fbm3(V * f, seed, octs, gain)
    k = max(1, int(round(f * per))); return fbm3(V * np.array([k / per, f, f]), seed, octs, gain, wrap=(k, None, None))

def pn2(x, z, f, seed, octs=2, per=None):
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); return pn(np.stack([x.ravel(), 0 * x.ravel() + .41, z.ravel()], 1), f, seed, octs, per).reshape(x.shape)

def add_multi(b, V, F, U, C, mi, mats):
    """Welded mesh with one material index per face."""
    idx = []
    for m in mats:
        if m not in b.mats: b.mats.append(m)
        idx.append(b.mats.index(m))
    b.V.append(V); b.F.append(F + b.n); b.U.append(U); b.C.append(np.clip(C, 0, 1)); b.M.append(np.array(idx)[mi]); b.n += len(V); return b

def mended(f):
    """The visible shape with tame(), the collision of the shape before."""
    def g(seed, **k):
        global TAME; H = f(seed, **k)["hulls"]; TAME = True
        try: d = f(seed, **k)
        finally: TAME = False
        d["hulls"] = H; return d
    return g

def main_parts(F, nV, share=.02):
    """Faces of shells that hold at least `share` of the biggest shell; erosion noise otherwise leaves chips floating in the air."""
    p = np.arange(nV)
    while True:
        q = p.copy(); np.minimum.at(q, F.ravel(), np.repeat(p[F].min(1), F.shape[1])); q = q[q]; q = q[q]
        if (q == p).all(): break
        p = q
    c = np.bincount(p[F[:, 0]], minlength=nV); return c[p[F[:, 0]]] >= share * c.max()

def smooth_labels(V, F, lab, N, it=2, mv=3):
    """Face labels (material, UV projection) come out of the mesher in grid steps. Majority-filter them, then slide the vertices on
    label borders along the surface until the border is a smooth curve. Open edges and junctions stay put. Reaches it + mv rings."""
    K, lab = np.unique(lab, return_inverse=True); nV = len(V)
    if len(K) < 2: return V, K[lab]
    deg = np.maximum(np.bincount(F.ravel(), minlength=nV), 1)
    for _ in range(it):
        S = np.stack([(np.bincount(F.ravel(), np.repeat(lab == k, F.shape[1]).astype(float), nV) / deg)[F].mean(1) + .12 * (lab == k) for k in range(len(K))], 1); lab = S.argmax(1)
    a, c = F.ravel(), np.roll(F, -1, 1).ravel(); f = np.repeat(np.arange(len(F)), F.shape[1]); key = np.minimum(a, c).astype(np.int64) * nV + np.maximum(a, c); o = np.argsort(key, kind="stable"); key, f = key[o], f[o]; same = np.r_[key[1:] == key[:-1], False]; second = np.r_[False, same[:-1]]
    diff = np.flatnonzero(same & (lab[f] != lab[np.r_[f[1:], 0]])); E = np.stack([key[diff] // nV, key[diff] % nV], 1); op = key[~same & ~second]; fixed = np.zeros(nV, bool); fixed[op // nV] = True; fixed[op % nV] = True
    d2 = np.bincount(E.ravel(), minlength=nV); move = (d2 == 2) & ~fixed; V = V.copy()
    for _ in range(mv):
        A = np.zeros_like(V); np.add.at(A, E[:, 0], V[E[:, 1]]); np.add.at(A, E[:, 1], V[E[:, 0]]); d = (A[move] / 2 - V[move]) * .6; d -= N[move] * (d * N[move]).sum(1)[:, None]; V[move] += d
    return V, K[lab]

TAME = False                   # set by the generator for the pieces whose thin bed edges were mended later; the collision of those is still taken from the shape before
def tame(V, F, N, dv, hold=()):
    """Limit the roughness where it would push a thin bed edge through its own far side or turn a face over: such faces show their back, which is a hole in the engine.
    Per vertex at most 30 % of the rock behind it, then up to twelve rounds that halve the offset round every corner that has turned over. hold = x positions of module ends that keep their outline."""
    from mathutils.bvhtree import BVHTree
    tr = BVHTree.FromPolygons(V.tolist(), F.tolist()); hit = [tr.ray_cast((p - n * .002).tolist(), (-n).tolist(), .30)[3] for p, n in zip(V, N)]; t = np.array([9. if h is None else h + .002 for h in hit]); d = np.maximum(dv, -.30 * t); fr = np.zeros(len(V), bool)
    for x in hold: fr |= np.abs(V[:, 0] - x) < .12
    d[fr] = dv[fr]; q = [(0, 1, 2), (1, 2, 3), (2, 3, 0), (3, 0, 1)]
    def corners(P): return np.stack([np.cross(P[F[:, b]] - P[F[:, a]], P[F[:, c]] - P[F[:, b]]) for a, b, c in q], 1)
    n0 = corners(V); m = n0.sum(1, keepdims=True); m /= np.maximum(np.linalg.norm(m, axis=2, keepdims=True), 1e-12)
    for _ in range(12):
        c = corners(V + N * d[:, None]); bad = ((c * m).sum(2) < .12 * np.linalg.norm(c, axis=2)).any(1)
        if not bad.any(): break
        k = np.zeros(len(V), bool); k[F[bad].ravel()] = True; k &= ~fr; d[k] *= .5
    return d

def solid(b, fn, lo, hi, vox, mats=(CLIFF,), matfn=None, bedz=None, disp=None, colour=None, keep=None, seed=0, blur=0, hold=()):
    """Mesh the implicit solid fn(X,Y,Z) (broadcastable grids) and add it with height-true strata UVs.
    disp(V,N)->offset along normals, bedz(V)->stratigraphic height for V coordinates, matfn(centroid,normal)->index into mats, keep(centroid,normal)->bool. blur > 0 for fields built from a height map with sheer steps: they alias into ribs on vertical walls otherwise."""
    vox = vox / DETAIL; lo, hi = np.asarray(lo, float), np.asarray(hi, float); n = [int(round((hi[a] - lo[a]) / vox)) + 1 for a in range(3)]; ax = [lo[a] + np.arange(n[a]) * vox for a in range(3)]
    D = np.broadcast_to(np.asarray(fn(ax[0][:, None, None], ax[1][None, :, None], ax[2][None, None, :]), np.float32), n)
    if TAME and not len(hold):                                                  # free-standing pieces: the rock ends inside the working box, so no side is cut open by it
        D = np.array(D); q = .06 * vox; D = np.maximum(D, .8 * np.maximum(np.maximum(np.maximum(lo[0] + q - ax[0], ax[0] - ax[0][-1] + q)[:, None, None], np.maximum(lo[1] + q - ax[1], ax[1] - ax[1][-1] + q)[None, :, None]), (ax[2] - ax[2][-1] + q)[None, None, :])).astype(np.float32)
    if blur:
        D = np.clip(D, -1.6 * vox, 1.6 * vox)
        for _ in range(blur):
            for q in (0, 1): P = np.pad(D, [(1, 1) if k == q else (0, 0) for k in range(3)], mode="edge"); D = (np.take(P, range(0, n[q]), q) + 2 * D + np.take(P, range(2, n[q] + 2), q)) / 4
    V, F = surface_nets(D, lo, vox); ok = main_parts(F, len(V)); used, inv = np.unique(F[ok], return_inverse=True); F, V = inv.reshape(-1, 4), V[used]; N, _ = vnormals(V, F)
    if disp is not None: dv = disp(V, N); V = V + N * (tame(V, F, N, dv, hold) if TAME else dv)[:, None]
    N, fnm = vnormals(V, F); cen = V[F].mean(1)
    if keep is not None: k = keep(cen, fnm); F = F[k]; used, inv = np.unique(F, return_inverse=True); F = inv.reshape(-1, 4); V, N, fnm, cen = V[used], N[used], fnm[k], cen[k]
    mi = np.zeros(len(F), int) if matfn is None else np.asarray(matfn(cen, fnm), int); a = np.abs(fnm); top = a[:, 2] > np.where(np.array([m == CLIFF for m in mats])[mi], .80, .62); sidex = ~top & (a[:, 0] > a[:, 1] * 1.25); V, lab = smooth_labels(V, F, mi * 3 + top + 2 * sidex, N); mi, top, sidex = lab // 3, lab % 3 == 1, lab % 3 == 2; zb = V[:, 2] if bedz is None else bedz(V); r = np.random.default_rng(key_seed(seed, "uv")); o = r.random(2); T = np.array([TILE_M[m] for m in mats])[mi][:, None]; strat = np.array([m == CLIFF for m in mats])[mi]
    x, y, z, zz = V[F, 0], V[F, 1], V[F, 2], zb[F]
    u = np.where(sidex[:, None], y + .37, x); v = np.where(top[:, None], np.where(strat[:, None], zz + .3 * y, y), zz); U = np.stack([u / T + o[0], v / T + np.where(strat[:, None], 0, o[1])], -1)
    cav = np.clip(((neighbour_mean(V, F, 6) - V) * N).sum(1) / (vox * .55), -1, 1); sky = np.clip(N[:, 2], 0, 1); g = np.clip(.22 + .7 * np.clip(cav, 0, 1) - .15 * np.clip(-cav, 0, 1) + .35 * np.clip(-N[:, 2], 0, 1), 0, 1)
    C = np.stack([0 * g, sky * .5, g, np.full(len(V), .45)], 1)
    if colour is not None: C = colour(V, N, cav, C)
    return add_multi(b, V, F, U, C, mi, list(mats))

def joints(lo, hi, sp, r, per=None):
    if per: n = max(2, int(round(per / sp))); return np.sort((np.arange(n) + .5 + r.uniform(-.32, .32, n)) * per / n)
    n = int((hi - lo) / sp) + 2; return lo + np.cumsum(np.r_[0, r.uniform(.55, 1.45, n) * sp])

def ijoints(per, lo, hi, r):
    """Periodic joints with uneven gaps between lo and hi."""
    g = r.uniform(lo, hi, max(2, int(round(2 * per / (lo + hi))))); return np.sort((np.cumsum(g) / g.sum() * per + r.uniform(0, lo)) % per)

def bed_relief(s, zb, seed, per=None, v=None, amp=.34, fallen=.10, recess=.20, rnd=.045, sp=(2.6, 6.0), extra=None, open_=.20):
    """How far the face stands proud of the mean cliff line. Hard beds project, soft beds are eaten back, and both vary along their length.
    Joints are mostly hairlines (open_ = share that gape) and split each bed into blocks that recede individually or have dropped out;
    arrises are crushed unevenly and block corners spall. s = position along the face, v = optional second joint direction."""
    s, zb = np.broadcast_arrays(np.asarray(s, float), np.asarray(zb, float)); v_ = None if v is None else np.broadcast_to(v, s.shape); k, t, h, th = bed_lookup(zb); out = np.zeros(s.shape)
    n1 = pn2(s, zb * .35, .45, key_seed(seed, "lat") % 9973, 2, per); n2 = pn2(s, zb, 1.7, key_seed(seed, "arr") % 9973, 2, per)
    for kk in np.unique(k):
        m = k == kk; r = np.random.default_rng(key_seed(seed, "bed", int(kk))); hh, T = h[m][0], th[m][0]; spc = float(np.clip(T * r.uniform(*sp), .6, 3.6)); ss = s[m]; blocks = 0; groove = np.zeros(ss.shape); dj = np.full(ss.shape, 9.); slant = r.uniform(-.30, .30)
        for q, coord in enumerate((ss, None if v is None else v_[m])):
            if coord is None: continue
            pq = per if q == 0 else None; J = joints(-14, 14, spc * (1 if q == 0 else .8), r, pq); c = coord + slant * (t[m] - .5) * T + .05 * n2[m]; c = c % pq if pq else c; i = np.searchsorted(J, c); n = len(J); a, bb = J[(i - 1) % n], J[i % n]; da, db = np.abs(c - a), np.abs(bb - c)
            if pq: da, db = np.minimum(da, np.abs(c - a + pq)), np.minimum(db, np.abs(bb + pq - c))
            ji = np.where(da < db, i - 1, i) % n; d = np.minimum(da, db); gape = np.random.default_rng(key_seed(seed, "gape", int(kk), q)).random(4096)[ji % 4096] < open_; groove = np.maximum(groove, np.where(gape, .13, .022) * np.exp(-(d / np.where(gape, .034, .022)) ** 2) + np.where(gape, .05, .0) * np.exp(-d / .10)); i = i % n; blocks = blocks * 131 + i; dj = np.minimum(dj, d)
            if q == 0: w = (bb - a) % pq if pq else bb - a; mid = ((c - a) % pq if pq else c - a) - .5 * w; yaw = np.random.default_rng(key_seed(seed, "yaw", int(kk))).uniform(-.13, .13, 4096)[i % 4096] * mid
        tab = np.random.default_rng(key_seed(seed, "rec", int(kk))); R1, R2, R3, R4 = tab.random(8192), tab.random(8192), tab.uniform(.22, .55, 8192), tab.random(8192); bi = (blocks * 7919 + 13) % 8192; rec = R1[bi] ** 2.2 * recess * 1.5 + np.where(R2[bi] < fallen, R3[bi], 0); up, dn = (1 - t[m]) * T, t[m] * T; e = np.minimum(up, dn); nn = n2[m]; rl = rnd * np.clip(.55 + 1.5 * nn, .15, 2.2)
        spall = np.where(R4[bi] < .35, .22, .05) * np.exp(-(dj + np.where(R1[bi] > .5, up, dn)) / .16)
        o = amp * hh * r.uniform(.8, 1.15) * (.82 + .75 * n1[m]) - (rec + rl * 1.7 * np.exp(-e / rl) + groove + spall) * (.2 + .8 * hh) + yaw * hh - .05 * (1 - hh) * (1 + 2 * nn)
        out[m] = o if extra is None else o + extra(int(kk), hh, ss, None if v is None else v_[m])
    return out

def add_tris(b, V, F, U, C, mat):
    if mat not in b.mats: b.mats.append(mat)
    F4 = np.c_[F + b.n, np.full(len(F), -1)]; b.V.append(V); b.F.append(F4); b.U.append(np.concatenate([U, 0 * U[:, :1]], 1)); b.C.append(np.clip(C, 0, 1)); b.M.append(np.full(len(F), b.mats.index(mat))); b.n += len(V)

def rock(b, pos, dims, seed, mat=CLIFF, R=None, planes=9, bevel=.05, edge=.16, amp=.012, tilt=.25, wet=0., moss=.3, strat_z=None, sink=.22, grime=.5):
    """Freshly broken block: a box cut by random fracture planes, arrises lightly crushed, faces subdivided and roughened."""
    r = np.random.default_rng(seed); d = np.asarray(dims, float); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.); bmesh.ops.scale(bm, vec=Vector(d), verts=bm.verts[:])
    for q in range(planes):
        n = r.normal(size=3); n[2] *= .55; n /= np.linalg.norm(n); sup = np.abs(n * d / 2).sum(); g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=Vector(n * sup * r.uniform(.58, .90)), plane_no=Vector(n), clear_outer=True); ed = [e for e in g["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
        if len(ed) > 2: bmesh.ops.edgeloop_fill(bm, edges=ed)
    bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=.01 * d.min()); bmesh.ops.dissolve_limit(bm, angle_limit=.09, verts=bm.verts[:], edges=bm.edges[:])
    for w in (.75, .22):                                                  # arrises are cut off with planes: a convex block stays convex, so nothing can fold over itself
        bm.normal_update(); cuts = [((e.verts[0].co + e.verts[1].co) / 2, (e.link_faces[0].normal + e.link_faces[1].normal).normalized()) for e in bm.edges if len(e.link_faces) == 2 and e.link_faces[0].normal.dot(e.link_faces[1].normal) < .985]
        for co, no in cuts:
            g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co - no * bevel * d.min() * w, plane_no=no, clear_outer=True); ed = [e for e in g["geom_cut"] if isinstance(e, bmesh.types.BMEdge)]
            if len(ed) > 2: bmesh.ops.edgeloop_fill(bm, edges=ed)
        bmesh.ops.remove_doubles(bm, verts=bm.verts[:], dist=.004 * d.min()); bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bmesh.ops.triangulate(bm, faces=bm.faces[:])
    for _ in range(4):
        L = [e for e in bm.edges if e.calc_length() > edge / DETAIL]
        if not L: break
        bmesh.ops.subdivide_edges(bm, edges=L, cuts=1); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); bm.verts.ensure_lookup_table(); bm.verts.index_update(); V = np.array([v.co[:] for v in bm.verts]); F = np.array([[v.index for v in f.verts] for f in bm.faces]); bm.free(); F = F[np.unique(np.sort(F, 1), axis=0, return_index=True)[1]]
    if np.einsum("ij,ij->i", V[F[:, 0]], np.cross(V[F[:, 1]], V[F[:, 2]])).sum() < 0: F = F[:, ::-1]          # bmesh can leave a heavily cut block inside out
    off = r.uniform(-40, 40, 3); N, fn = vnormals(V, F); sc = d.min(); V = V + N * (noise3(V * 2.2 / sc + off, 1) * amp * 1.6 + noise3(V * 6 / sc + off, 2) * amp)[:, None] * sc / .35; Rm = rot("z", r.uniform(0, 6.283)) @ rot("x", r.uniform(-tilt, tilt)) @ rot("y", r.uniform(-tilt, tilt)) if R is None else R
    k = np.abs(fn).argmax(1); T = TILE_M[mat]; tri = V[F]; bed = [(.31, .50), (2.57, .60), (1.58, .36), (3.79, .30)][r.integers(0, 4 if d[2] < .28 else 2)]; z0 = (bed[0] if d[2] < .58 else r.uniform(0, CYCLE)) if strat_z is None else strat_z; topv = min(1., bed[1] / max(np.ptp(V[:, 1]), 1e-3));  uu = np.where((k == 0)[:, None], tri[..., 1], tri[..., 0]); vv = np.where((k == 2)[:, None], tri[..., 1] * topv + bed[0], tri[..., 2] * min(1., bed[1] / max(np.ptp(V[:, 2]), 1e-3) if d[2] < .58 else 1.) + z0) if mat == CLIFF else np.where((k == 2)[:, None], tri[..., 1], tri[..., 2]) + z0; U = np.stack([uu, vv], -1) / T; U[..., 0] += r.random(); W = V @ Rm.T; WN = N @ Rm.T
    lowest = W[:, 2].min(); W[:, 2] -= lowest + sink * (W[:, 2].max() - lowest); hz = np.clip(W[:, 2] / max(W[:, 2].max(), 1e-3), 0, 1); C = np.stack([np.full(len(V), wet), moss * np.clip(WN[:, 2], 0, 1) * (.7 + noise3(V * 5 + off, 5)), grime * (1 - hz) + .25 * np.clip(-WN[:, 2], 0, 1) + .1 * noise3(V * 7 + off, 6), np.full(len(V), r.random())], 1)
    W = W + np.asarray(pos, float); add_tris(b, W, F, U, C, mat); return W

_PEB = {}
def pebbles(b, pos, size, seed, mat=LIME, sub=2, flat=(.45, .8), wet=0., sink=.3, grime=.35, per=None):
    """Many water-worn stones at once: 12 displaced prototypes, instanced with random spin, tilt, flattening and size. Buried undersides are dropped."""
    pos = np.asarray(pos, float); size = np.broadcast_to(np.asarray(size, float), (len(pos),)); r = np.random.default_rng(seed); sub = max(1, sub - (DETAIL < .6))
    if sub not in _PEB:
        P0, F0 = core._ico(sub); L = []
        for q in range(12):
            rr = np.random.default_rng(key_seed("peb", q)); off = rr.uniform(-30, 30, 3); V = P0 * (1 + .16 * noise3(P0 * 1.1 + off, 1) + .05 * noise3(P0 * 2.6 + off, 2))[:, None]; V = np.sign(V) * np.abs(V) ** .92 * (1, rr.uniform(.62, .95), 1); f = F0[(V[F0][:, :, 2] > -.42).any(1)]; u, inv = np.unique(f, return_inverse=True); L.append((V[u], inv.reshape(-1, 3)))
        _PEB[sub] = L
    pick = r.integers(0, 12, len(pos)); T = TILE_M[mat]; wet = np.broadcast_to(np.asarray(wet, float), (len(pos),))
    for q, (V, F) in enumerate(_PEB[sub]):
        m = np.flatnonzero(pick == q)
        if not len(m): continue
        s, a = size[m], r.uniform(0, 6.283, len(m)); fl = r.uniform(*flat, len(m)); P = V[None] * np.stack([s, s, s * fl], 1)[:, None]; tx, ty = r.uniform(-.25, .25, (2, len(m))); P[..., 2] += P[..., 0] * tx[:, None] + P[..., 1] * ty[:, None]; ca, sa = np.cos(a)[:, None], np.sin(a)[:, None]
        W = np.stack([P[..., 0] * ca - P[..., 1] * sa, P[..., 0] * sa + P[..., 1] * ca, P[..., 2] + (s * fl * (1 - 2 * sink))[:, None]], -1) + pos[m][:, None]; tri = P[:, F]; uv = (tri[..., :2] + tri[..., 2:] * .4) / T + r.random((len(m), 1, 1, 2)); n = len(V)
        C = np.stack([np.broadcast_to(wet[m][:, None], (len(m), n)), np.zeros((len(m), n)), np.broadcast_to(np.clip(grime * (.9 - V[:, 2]), 0, 1), (len(m), n)), np.repeat(r.random((len(m), 1)), n, 1)], -1)
        if per: lo, hi = W[..., 0].min(1) < 0, W[..., 0].max(1) > per; W = np.concatenate([W, W[lo] + (per, 0, 0), W[hi] - (per, 0, 0)]); uv, C = (np.concatenate([q, q[lo], q[hi]]) for q in (uv, C))          # stones on the module border come back on the other side
        FF = (F[None] + np.arange(len(W))[:, None, None] * n).reshape(-1, 3); add_tris(b, W.reshape(-1, 3), FF, uv.reshape(-1, 3, 2), C.reshape(-1, 4), mat)
    return b

_DIRS = np.array([(a, c, d) for a in (-1, 0, 1) for c in (-1, 0, 1) for d in (-1, 0, 1) if (a, c, d) != (0, 0, 0)], float); _DIRS /= np.linalg.norm(_DIRS, axis=1)[:, None]
def support(P):
    """Reduce a point set to its extreme points in 26 directions: compact convex collision."""
    P = np.asarray(P, float); return [tuple(p) for p in P[np.unique((P @ _DIRS.T).argmax(0))]]

def cells_hulls(V, edges_x, edges_z, yback, front=8):
    """Slice a cliff face into convex cells. The front line of each cell is a low percentile, not the most proud point."""
    H = []
    for x0, x1 in zip(edges_x[:-1], edges_x[1:]):
        for z0, z1 in zip(edges_z[:-1], edges_z[1:]):
            m = (V[:, 0] >= x0) & (V[:, 0] <= x1) & (V[:, 2] >= z0) & (V[:, 2] <= z1)
            if m.sum() < 8: continue
            def yy(x, z): q = m & (np.abs(V[:, 0] - x) < (x1 - x0) * .3) & (np.abs(V[:, 2] - z) < (z1 - z0) * .5); return float(np.percentile(V[q if q.any() else m, 1], front))
            H.append([p for x in (x0, x1) for z in (z0, z1) for p in ((x, yy(x, z), z), (x, yback, z))])
    return H

def rough(V, per=None, k=1., seed=1214):
    """Broken-rock displacement: planar-ish chips (folded noise) plus finer pitting."""
    a = pn(V, 1.1, seed, 2, per); c = pn(V * (1, 1, 1.6), 2.6, seed + 1, 2, per); return k * (.055 * (np.abs(a) * 1.6 - .35) - .040 * np.abs(c) + .016 * pn(V, 6., seed + 2, 2, per))

def verts(b): return np.concatenate(b.V)

# =====================================================================================
# D. CLIFF FAMILY: 0121 module, 0128 cave mouth (same end profiles, so they interchange)
# =====================================================================================
CL_L, CL_H, CL_D = 8., 6., 3.
def cliff_bed(x, z): return z + .13 * pn2(x, 0 * np.asarray(x, float), .25, 1210, 1, CL_L) + .035 * pn2(x, z, .9, 1211, 2, CL_L)

def cliff_front(x, z, seed=121):
    """y of the cliff face at (x, z); identical at x = 0 and x = 8."""
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); zb = cliff_bed(x, z); J = np.array([.95, 2.5, 3.75, 5.6, 7.1]); o = np.array([.0, .46, -.05, .36, .10]); xp = x % CL_L; B = np.full(x.shape, .10)
    for a, s in zip(J, np.diff(np.r_[.10, o])): B = B + s * (.5 + .5 * np.tanh((xp - a - .10 * np.sin(z * 1.7 + a)) / .05))
    back = .13 * np.maximum(z, 0) + .34 * sstep(2.90, 2.98, zb) + .42 * sstep(4.60, 4.68, zb)                      # benches where thick beds have been stripped
    return .30 + B + back - bed_relief(x, zb, seed, CL_L) + .10 * pn2(x, z, .6, 1212, 2, CL_L)

def cliff_top(x, y, yf): return CL_H - .30 * np.exp(-np.maximum(y - yf, 0) / .22) + .05 * pnoise_xy(x + 0 * y, y + 0 * x, CL_L, 6, 1213) * sstep(CL_D, CL_D - .8, y)

def cliff_finish(b, field_, lo_y, hi_y, vox, seed, colour=None):
    bz = lambda V: cliff_bed(V[:, 0], V[:, 2])
    disp = lambda V, N: rough(V, CL_L)
    def paint(V, N, cav, C):
        n = pn(V, 1.1, 1216, 3, CL_L); up = np.clip(N[:, 2], 0, 1); C[:, 0] = np.clip(.45 - V[:, 2] * .35, 0, .5) + .35 * sstep(.15, .5, pn(V * (1, 1, .12), 1.5, 1217, 2, CL_L)); C[:, 1] = up * (.42 + .9 * n) + .22 * sstep(.05, .5, n) * (V[:, 2] < 1.4); return C if colour is None else colour(V, N, cav, C)
    return solid(b, field_, (-7 * vox, lo_y, -.44), (CL_L + 7 * vox, hi_y, CL_H + .28), vox, (CLIFF, GRASS), lambda c, n: ((n[:, 2] > .55) & (c[:, 2] > CL_H - .42)) | ((n[:, 2] > .86) & (pn(c, .8, 1218, 2, CL_L) > .06) & (c[:, 2] > 2.2)), bz, disp, paint, seed=seed, hold=(0., CL_L))

def cliff_backing(b, fn, yb):
    """Back sheet and end sheets so a free end or a light from behind never shows a hollow shell."""
    end_sheets(b, fn, [(0., -1), (CL_L, 1)], (-.56, -.44), (yb, CL_H + .2), CLIFF); return prism(b, rect(0, CL_L, -.44, CL_H - .02), frame((CL_L, yb, 0), (0, 1, 0)), .01, CLIFF, back=False)

def cave_lid(b, yb):
    """Closes the shell round the chamber behind the crest of a cave module: a top from the last 10 cm of the crest to the back sheet and the two sides behind y = 3, 2 cm inside the module ends. Without them one looks into the hollow shell where no terrain covers it."""
    x = np.linspace(0, CL_L, 5); V = np.array([(p, y, CL_H - .015) for p in x for y in (CL_D - .10, yb)]); i = np.arange(4) * 2; F = np.stack([i, i + 2, i + 3, i + 1], 1); b.add(V, F, (V[:, :2] / TILE_M[GRASS])[F], (.12, .55, .6, .45), GRASS)
    for x, q in ((.02, (0, 3, 2, 1)), (CL_L - .02, (0, 1, 2, 3))): V = np.array([(x, y, z) for y, z in ((CL_D - .05, -.42), (yb, -.42), (yb, CL_H - .015), (CL_D - .05, CL_H - .015))]); F = np.array([q]); b.add(V, F, (V[:, 1:] / TILE_M[CLIFF])[F], (.1, 0, .6, .45), CLIFF)
    return b

def end_sheets(b, fn, ends, lo, hi, mat, step=.03, margin=.035):
    """Close the open module ends of an implicit solid so a free end never shows a hollow shell. ends = [(x, outward sign)], lo / hi = (y, z).
    Horizontal strips over the cells that lie at least `margin` inside the rock, so nothing can poke through the face or a ledge at a join."""
    y, z = np.arange(lo[0], hi[0] + step / 2, step), np.arange(lo[1], hi[1] + step / 2, step)
    for x, sg in ends:
        S = np.broadcast_to(fn(np.array([[[x]]]), y[None, :, None], z[None, None, :]), (1, len(y), len(z)))[0] < -margin; S = S[:-1, :-1] & S[1:, :-1] & S[:-1, 1:] & S[1:, 1:]; Q = []
        for k in range(S.shape[1]): e = np.flatnonzero(np.diff(np.r_[0, S[:, k].astype(int), 0])); Q += [(y[i], y[j], z[k], z[k + 1]) for i, j in zip(e[::2], e[1::2])]
        Q = np.array(Q); V = np.stack([np.stack([0 * Q[:, 0] + x, Q[:, i], Q[:, j]], 1) for i, j in ((0, 2), (1, 2), (1, 3), (0, 3))], 1).reshape(-1, 3); F = np.arange(len(V)).reshape(-1, 4); F = F if sg > 0 else F[:, ::-1]; uv = V[:, 1:] / TILE_M[mat]; b.add(V, F, uv[F], (.1, 0, .6, .45), mat)
    return b

def cliff_module(seed):
    b = Buf(); vox = .04
    def fld(X, Y, Z): f = cliff_front(X[:, 0], Z[0], 121)[:, None, :]; return np.maximum((f - Y) * .8, Z - cliff_top(X, Y, f))
    cliff_finish(b, fld, -.56, CL_D, vox, seed); cliff_backing(b, fld, CL_D - .01); r = np.random.default_rng(seed); V = verts(b)
    for q in range(17):                                                        # blocks that dropped out of the hard beds
        s = [1.05, .85, .72][q] if q < 3 else r.uniform(.16, .5); x = [2.0, 6.35, 4.5][q] if q < 3 else r.uniform(.9, 7.1); y = -.35 - r.uniform(0, .35) - (.55 - s * .4) * r.random(); rock(b, (x, y, -.02), (s, s * r.uniform(.6, .85), s * r.uniform(.38, .62)), key_seed(seed, q), planes=6, tilt=.22, moss=.35, wet=.15, bevel=.045, edge=.14)
    H = cells_hulls(V, np.linspace(0, CL_L, 5), [-.4, 1.5, 2.95, 4.65, 6.0], CL_D)
    return dict(buf=b, clips=tile_clips(0, CL_L), hulls=H, module=(8, 0, 0), tiles=("x",), sharp=80., grid=1., pivot="start of the run (x = 0), z = 0 at the foot; cliff line at about y = 0.3, rock runs back to y = 3 and 0.4 m below grade", connections=[("start", (0, .5, 0), (-1, 0, 0)), ("end", (8, .5, 0), (1, 0, 0)), ("cliff top", (4, 3, 6), (0, 1, 0))], view=dict(az=-112, fill=.98, target_z=2.9, ground_z=0.), close=dict(at=(3, .2, 1.6), dist=3.2, pitch=6, az=-110),
        notes="End profiles match ORRA-0128 and itself, so runs can mix both. Meets terrain at z = 6 along y = 3. Not walkable except the top (about 0-5 deg).")

def cave_void(X, Y, Z, yf):
    """Sea-cave style void along a master joint: soft beds are eaten wider than hard ones, flat roof under a harder bed."""
    x, z = np.broadcast_arrays(X[:, 0], Z[0]); zb = cliff_bed(x, z); _, t, h, _ = bed_lookup(zb); xc = 4.05 + .10 * np.sin(Y * 1.3)
    w = (1.42 + .26 * (.55 - h) + .16 * pn2(x, z, .8, 1281, 2))[:, None, :] - .05 * np.maximum(Y - 1, 0); roof = 3.02 - .07 * np.maximum(Y - .8, 0) + .10 * pnoise_xy(X + 0 * Y, Y + 0 * X, 16., 12, 1282)
    r = .55; dx, dz = np.abs(X - xc) - (w - r), Z - (roof - r); q = np.hypot(np.maximum(dx, 0), np.maximum(dz, 0)) + np.minimum(np.maximum(dx, dz), 0) - r
    floor = .05 + .02 * np.maximum(Y, 0) + .03 * pnoise_xy(X + 0 * Y, Y + 0 * X, 16., 20, 1283); back = Y - (4.85 - .5 * (np.abs(X - xc) / 1.3) ** 2 - .35 * np.maximum(Z - 1.2, 0)); return np.maximum(np.maximum(q, floor - Z), back)

def cliff_cave(seed):
    b = Buf(); vox = .04; YB = 5.6
    def fld(X, Y, Z):
        f = cliff_front(X[:, 0], Z[0], 121)[:, None, :]; d = np.maximum((f - Y) * .8, Z - cliff_top(X, np.minimum(Y, CL_D), f)); crack = np.maximum(np.maximum(np.abs(X - 4.05 - .07 * np.sin(Z * 2.1)) - .015 - .035 * np.clip(5.4 - Z, 0, 2), Y - f - .55), Z - 5.3); return np.maximum(d, -np.minimum(cave_void(X, Y, Z, f), np.maximum(crack, 2.6 - Z)))
    def paint(V, N, cav, C): ins = sstep(.9, 2.2, V[:, 1]) * (V[:, 2] < 3.4) * (np.abs(V[:, 0] - 4) < 2); C[:, 0] = np.maximum(C[:, 0], ins * .55); C[:, 1] *= 1 - ins; C[:, 2] = np.clip(C[:, 2] + .25 * ins, 0, 1); return C
    n0 = len(b.V); bz = lambda V: cliff_bed(V[:, 0], V[:, 2]); base = (-7 * vox, -.56, -.44)
    def pc(V, N, cav, C):
        n = pn(V, 1.1, 1216, 3, CL_L); up = np.clip(N[:, 2], 0, 1); C[:, 0] = np.clip(.45 - V[:, 2] * .35, 0, .5) + .35 * sstep(.15, .5, pn(V * (1, 1, .12), 1.5, 1217, 2, CL_L)); C[:, 1] = up * (.42 + .9 * n) + .22 * sstep(.05, .5, n) * (V[:, 2] < 1.4); return paint(V, N, cav, C)
    isfloor = lambda c, n: (n[:, 2] > .75) & (c[:, 2] < .42) & (np.abs(c[:, 0] - 4.05) < 1.8) & (c[:, 1] > .1)
    solid(b, fld, base, (CL_L + 7 * vox, YB, CL_H + .28), vox, (CLIFF, GRASS, GRAVEL), lambda c, n: np.where(isfloor(c, n), 2, ((n[:, 2] > .55) & (c[:, 2] > CL_H - .42)) | ((n[:, 2] > .86) & (pn(c, .8, 1218, 2, CL_L) > .06) & (c[:, 2] > 3.2))), bz, lambda V, N: rough(V, CL_L), pc, keep=lambda c, n: (c[:, 1] < 3.06) | (c[:, 2] < 4.), seed=121, hold=(0., CL_L))
    V = verts(b); cliff_backing(b, fld, YB - .01); cave_lid(b, YB - .01); r = np.random.default_rng(seed)
    for q in range(15):
        s = [.95, .7][q] if q < 2 else r.uniform(.14, .42); x = [1.5, 6.6][q] if q < 2 else [r.uniform(.8, 2.3), r.uniform(5.8, 7.2)][q % 2]; rock(b, (x, -.30 - r.uniform(0, .5), -.02), (s, s * r.uniform(.6, .85), s * r.uniform(.4, .62)), key_seed(seed, q), planes=6, tilt=.22, moss=.35, wet=.2, bevel=.045, edge=.14)
    for q in range(9): s = r.uniform(.10, .24); sd = r.choice([-1, 1]); rock(b, (4.05 + sd * r.uniform(1.14, 1.32), r.uniform(1.2, 3.9), .06), (s, s * .8, s * .5), key_seed(seed, "in", q), planes=6, wet=.5, moss=0, edge=.1)
    F = V[V[:, 1] < 2.6]; H = cells_hulls(F[F[:, 0] < 2.6], [0, 1.3, 2.55], [-.4, 1.5, 3.0], YB) + cells_hulls(F[F[:, 0] > 5.4], [5.6, 6.8, 8.], [-.4, 1.5, 3.0], YB) + cells_hulls(F, [0, 2.6, 5.5, 8.], [3.15, 4.65, 6.0], YB)
    H += [[(x, y, z) for z in (-.1, 3.1) for x, y in ((2.5, .75), (2.68, .75), (3.02, 4.6), (3.02, YB), (2.5, YB))], [(x, y, z) for z in (-.1, 3.1) for x, y in ((5.6, .75), (5.42, .75), (5.02, 4.6), (5.02, YB), (5.6, YB))], box_hull(2.9, 5.2, 4.75, YB, -.1, 3.1), [(x, y, z) for x in (2.6, 5.5) for y, z in ((.9, 3.0), (4.8, 2.62), (YB, 2.62), (.9, 3.2), (YB, 3.2))], [(x, y, z) for x in (2.6, 5.5) for y, z in ((-.1, -.2), (-.1, .04), (4.8, .14), (4.8, -.2))]]
    return dict(buf=b, clips=tile_clips(0, CL_L), hulls=H, module=(8, 0, 0), tiles=("x",), sharp=80., grid=1., pivot="start of the run (x = 0), z = 0 at the foot; same line and end profiles as ORRA-0121, chamber runs back to about y = 4.8, shell to y = 5.6", connections=[("start", (0, .5, 0), (-1, 0, 0)), ("end", (8, .5, 0), (1, 0, 0)), ("cave mouth", (4.05, .4, .05), (0, -1, 0)), ("cliff top", (4, 3, 6), (0, 1, 0))], view=dict(az=-100, fill=.98, target_z=2.7, ground_z=0.), close=dict(at=(4.05, 1.5, 1.5), dist=5.2, pitch=3, az=-92, lens=30),
        notes="Dead-end chamber, floor about 1.5 deg on average. Corridor kept clear and measured: 1.8 m wide x 2.2 m high from the mouth to y = 4.0 (validation/site_checks.json).")

# =====================================================================================
# E. FREE-STANDING BEDROCK: 0123, 0127, 0129, 0132, 0137
# =====================================================================================
def superell(X, Y, a, b_, p=3.): return ((np.abs(X) / a) ** p + (np.abs(Y) / b_) ** p) ** (1 / p) * np.minimum(a, b_) - np.minimum(a, b_)

def strata_paint(seed, wet_top=.5, moss=.45):
    def f(V, N, cav, C):
        n = pn(V, 1.2, seed % 991, 3); up = np.clip(N[:, 2], 0, 1); C[:, 0] = np.clip(wet_top - V[:, 2] * .5, 0, .6); C[:, 1] = up * moss * (.8 + 1.8 * n) + .2 * sstep(.05, .5, n) * (V[:, 2] < .8); return C
    return f

def boulder(seed):
    b = Buf(); pits = []
    pl = [((.35, -.85, .40), .56), ((-.8, -.3, .5), .70), ((.2, .3, .93), .55), ((.9, .35, .3), .82), ((-.3, .9, .35), .62), ((-.55, -.72, -.1), .70)]
    def fld(X, Y, Z):
        zc = Z - .43; X, Y = X + .10 * zc, Y - .06 * zc; P = np.stack(np.broadcast_arrays(X, Y, Z), -1); q = np.sqrt((X / .98) ** 2 + (Y / .76) ** 2 + (zc / .66) ** 2); d = (q - 1) * .72
        for n, o in pl: n = np.array(n) / np.linalg.norm(n); e = X * n[0] + Y * n[1] + zc * n[2] - o * .90; k = .055; h = np.clip(.5 + .5 * (e - d) / k, 0, 1); d = d + (e - d) * h + k * h * (1 - h)
        m = np.abs(d) < .3; w = np.zeros(d.shape); Q = P[m]; lee = sstep(.05, -.35, Q[:, 1]) * sstep(.10, .28, Q[:, 2]) * sstep(1.05, .80, Q[:, 2]); w[m] = .05 * fbm3(Q * (1.3, 1.3, 2.2), 1231, 2) + .030 * np.abs(noise3(Q * (.8, .8, 9.), 1232)) + .10 * lee * sstep(.02, .38, fbm3(Q * (2.6, 2.6, 5.5), 1236, 3)) + sum(.045 * np.exp(-((Q[:, 2] - zc_ - .05 * Q[:, 0] - .02 * noise3(Q * 1.5, 1237)) / .014) ** 2) for zc_ in (.30, .74)); d = d + w + .06 * np.exp(-((Z - .10) / .13) ** 2)          # bedding etched by wind, sand-blasted waist at the foot
        for x, y, z, R in pits: e = R - np.sqrt((X - x) ** 2 + (Y - y) ** 2 * .8 + ((Z - z) * 1.25) ** 2); k = .035; h = np.clip(.5 + .5 * (e - d) / k, 0, 1); d = d + (e - d) * h + k * h * (1 - h)
        return d
    def paint(V, N, cav, C): n = pn(V, 2.2, 1233, 3); C[:, 1] = np.clip(N[:, 2], 0, 1) * .55 * sstep(-.05, .45, n) + .3 * (V[:, 2] < .15); C[:, 2] = np.clip(C[:, 2] * 1.1 + .25 * (V[:, 2] < .18), 0, 1); C[:, 3] = .62; return C
    solid(b, fld, (-1.2, -1.0, -.34), (1.2, 1.0, 1.36), .024, (LIME,), None, None, lambda V, N: .010 * pn(V, 7, 1234, 2) + .012 * pn(V, 2.6, 1235, 2), paint, seed=seed); V = verts(b)
    return dict(buf=b, hulls=[support(V)], sharp=85., grid=.5, pivot="base centre at ground, buried 0.34 m", view=dict(ground_z=0., az=-118, fill=.72), close=dict(at=(-.1, -.5, .75), dist=1.9, pitch=8, az=-105), notes="Wind polish and hollows face -Y and +X; turn that side to the prevailing sea wind.")

def ledge(seed):
    b = Buf(); off = .40; mats = (CLIFF, GRASS); LJ = np.array([-1.42, -.55, .72, 1.40]); LX = np.r_[-9, LJ, 9]; LO = np.array([-.45, -1.02, -1.38, -1.22, -.30]); LW = np.array([-.03, .14, -.10, .22, .06]); LB = np.array([.12, .0, -.04, .05, .20])          # joint-bounded roof blocks: front line, yaw, underside
    def fld(X, Y, Z):
        zb = Z + off + .05 * X + .03 * pn2(X[:, :, 0], 0 * X[:, :, 0], .5, 1271, 2)[:, :, None]; X3, Y3, Z3 = np.broadcast_arrays(X, Y, zb); u, v = X3 * .96 + Y3 * .28, -X3 * .28 + Y3 * .96
        body = superell(X3 - .62 - .10 * Y3, Y3 - 1.45, 2.25 + .24 * np.clip(1.1 - Z, -.6, 1), 1.45 + .36 * np.clip(1.1 - Z, -.6, 1), 3.2) + (.12 + .45 * pn2(X[:, :, 0], 0 * X[:, :, 0], .8, 1278, 2)[:, :, None]) * sstep(2.90, 2.98, zb) + .10 * sstep(3.12, 3.18, zb) + .28 * sstep(3.42, 3.50, zb); j = np.searchsorted(LJ, u) ; c0, c1 = LX[j], LX[j + 1]; mid = u - (c0 + c1) / 2; yf = LO[j] + LW[j] * mid + .07 * pn2(u[:, :, 0], 0 * u[:, :, 0], 1.1, 1276, 2)[:, :, None]; gap = np.minimum(u - c0, c1 - u)
        zlo = 2.20 + .10 * np.clip(-v, 0, 1.5) + LB[j] * sstep(.4, -.1, v); zhi = 2.94 - .03 * np.clip(-v, 0, 2.); lam = .05 * np.exp(-((zb - 2.62 - .05 * noise3(np.stack([u, v, 0 * u], -1).reshape(-1, 3) * .9, 1277).reshape(u.shape)) / .022) ** 2); crack = np.where(v < 1.4, .045 * np.exp(-(gap / .016) ** 2), 0); plan = np.maximum(np.maximum(yf - v, np.abs(u - .15) - 2.45 - .12 * np.sin(2.3 * v + 1) + .22 * (v - .6) * (u < 0)), v - 2.7); ex, ez = plan, np.maximum(zlo - zb, zb - zhi); rr_ = .05; slab = np.hypot(np.maximum(ex + rr_, 0), np.maximum(ez + rr_, 0)) + np.minimum(np.maximum(ex + rr_, ez + rr_), 0) - rr_ + lam + crack
        d = np.array(body, float); near = np.abs(body) < .95; d[near] -= bed_relief(u[near], Z3[near], 127, None, v[near], amp=.26, fallen=.10, sp=(2.2, 5.0)); d = np.minimum(d, slab); return np.maximum(d * .85, Z - 3.50 + .05 * Y - .03 * X + .06 * pnoise_xy(X[:, :, 0] + 0 * Y[:, :, 0], Y[:, :, 0] + 0 * X[:, :, 0], 12., 14, 1272)[:, :, None])
    solid(b, fld, (-3.5, -2.1, -.36), (3.7, 3.4, 3.70), .040, mats, lambda c, n: (n[:, 2] > .72) & (c[:, 2] > 2.2) & (pn(c, .7, 1273, 3) > -.12) & (c[:, 1] > -.6), lambda V: V[:, 2] + off + .05 * V[:, 0], lambda V, N: rough(V, None, .8, 1274), strata_paint(1275), seed=seed); V = verts(b); r = np.random.default_rng(seed)
    for q in range(11): s = [1.15, .8][q] if q < 2 else r.uniform(.12, .34); x, y = [(-1.55, -1.05), (2.1, -.85)][q] if q < 2 else (r.uniform(-2.2, 2.2), r.uniform(-1.6, -.1)); rock(b, (x, y, 0), (s, s * .8, s * r.uniform(.36, .55)), key_seed(seed, q), planes=6, moss=.3, edge=.12)
    top = V[V[:, 2] > 1.80]; low = V[(V[:, 2] <= 1.72) & (V[:, 1] > -.4)]; H = [support(top[top[:, 0] < 0] if k == 0 else top[top[:, 0] >= 0]) for k in (0, 1)] + [support(low)]
    return dict(buf=b, hulls=H, sharp=80., grid=.5, pivot="base centre of the pedestal at ground (slab projects towards -Y), buried 0.36 m", view=dict(ground_z=0., az=-140, target_z=1.35, fill=.72), close=dict(at=(-.5, -.8, 1.7), dist=3.2, pitch=-4, az=-140), notes="Slab projects about 1.4 m beyond its support; measured headroom 1.5 m at the lowest, about 1.85 m typically: a crouch shelter, not a doorway. Slab top about 4 deg.")

def shelter(seed):
    b = Buf(); off = .12
    def fld(X, Y, Z):
        zb = Z + off - .03 * X; X3, Y3, Z3 = np.broadcast_arrays(X, Y, zb); u, v = X3 * .985 - Y3 * .17, X3 * .17 + Y3 * .985; up = np.maximum(zb - 2.94, 0); d0 = superell(X3, Y3 - 2.05, 3.5, 2.05, 3.2) + .45 * np.ceil(up / .32) * .8 * (up > 0)
        hol = 1.75 * np.clip(1 - ((Z - .95) / 1.22) ** 2, 0, 1) ** .6 * np.clip(1 - (np.abs(X + .15) / 2.75) ** 3.2, 0, 1) * (Y < 2.6); y0 = 2.05 - 2.05 * np.maximum(1 - (np.abs(X) / 3.5) ** 3.2, 0) ** (1 / 3.2); d0h = np.where(hol > 0, np.maximum(d0, (y0 + hol * (1 + .16 * pn2(X[:, :, 0], 0 * X[:, :, 0], .9, 1297, 2)[:, :, None]) - Y) * .8), d0); near = np.abs(d0h) < 1.
        rel = np.zeros(near.shape); rel[near] = bed_relief(u[near], Z3[near], 129, None, v[near], amp=.30, fallen=.10, sp=(2.6, 5.5)); d = d0h - rel * np.where(hol > .15, .55, 1.); fl = np.maximum(d0 + .1, Z - .05 - .03 * pnoise_xy(X[:, :, 0] + 0 * Y[:, :, 0], Y[:, :, 0] + 0 * X[:, :, 0], 12., 16, 1292)[:, :, None]); top = Z - 3.55 + .10 * pnoise_xy(X[:, :, 0] + 0 * Y[:, :, 0], Y[:, :, 0] + 0 * X[:, :, 0], 12., 8, 1293)[:, :, None]; return np.maximum(np.minimum(d * .85, fl), top)
    def paint(V, N, cav, C): C = strata_paint(1295)(V, N, cav, C); ins = (V[:, 1] > .5) & (V[:, 1] < 2.6) & (V[:, 2] < 2.2) & (np.abs(V[:, 0]) < 2.7); C[ins, 1] *= .15; C[ins, 0] *= .4; return C
    solid(b, fld, (-4.1, -.62, -.36), (4.1, 4.6, 3.76), .05, (CLIFF, GRASS, EARTH), lambda c, n: np.where((n[:, 2] > .72) & (c[:, 2] < .3), 2, (n[:, 2] > .72) & (c[:, 2] > 2.3) & (pn(c, .7, 1294, 3) > -.10)), lambda V: V[:, 2] + off - .03 * V[:, 0], lambda V, N: rough(V, None, .85, 1296), paint, seed=seed); V = verts(b); r = np.random.default_rng(seed)
    for q in range(16): s = [.8, .55, .5][q] if q < 3 else r.uniform(.10, .30); x, y = [(-2.75, -.35), (2.6, -.45), (1.9, .1)][q] if q < 3 else (r.uniform(-2.8, 2.8), r.uniform(-.7, 1.3)); rock(b, (x, y, .03), (s, s * .8, s * r.uniform(.25, .45)), key_seed(seed, q), planes=6, moss=.15, edge=.12)
    hi = V[V[:, 2] > 2.2]; H = [support(hi[(hi[:, 0] >= a) & (hi[:, 0] <= c)]) for a, c in ((-4.1, -1.2), (-1.2, 1.2), (1.2, 4.1))]; lo = V[V[:, 2] < 2.25]; H += [support(lo[lo[:, 0] < -2.75]), support(lo[lo[:, 0] > 2.65]), support(lo[lo[:, 1] > 2.75]), box_hull(-3.1, 3.1, .15, 3.6, -.2, .04)]
    return dict(buf=b, hulls=H, sharp=80., grid=.5, pivot="centre of the brow line (x = 0, y = 0) at ground, rock extends to +Y, buried 0.36 m", connections=[("shelter floor", (0, 0, .05), (0, -1, 0))], view=dict(ground_z=0., az=-108, target_z=1.6), close=dict(at=(0, 1.2, 1.3), dist=4.2, pitch=3, az=-100, lens=30), notes="Open-fronted hollow about 5 m wide and 1.7 m deep, headroom about 1.9 m at the brow, sinking towards the back and the ends. Floor nearly flat.")

def pavement(seed):
    """Limestone pavement: flat clints cut by grikes, with runnels and solution pans."""
    b = Buf(); r = np.random.default_rng(seed); th = (.22, 1.72); sets = []
    for q, a in enumerate(th): J = joints(-4, 4, (1.05, .92)[q], r); sets.append((math.cos(a), math.sin(a), J, r.uniform(.025, .085, len(J) + 1), r.uniform(.14, .42, len(J) + 1)))
    pans = [(r.uniform(-1.8, 1.8), r.uniform(-1.1, 1.1), r.uniform(.09, .22), r.uniform(.025, .06)) for _ in range(12)]
    def hz(X, Y):
        w1, w2 = pnoise_xy(X, Y, 8., 10, 1321, 3), pnoise_xy(X, Y, 8., 9, 1322, 3); Hh = .34 - .045 * X - .02 * Y + .035 * pnoise_xy(X, Y, 8., 7, 1323, 3); dmin = np.full(X.shape, 9.); cut = np.zeros(X.shape); key = np.zeros(X.shape, int)
        for q, (c, s, J, W, D) in enumerate(sets):
            t = X * c + Y * s + (.09 * w1 if q == 0 else .09 * w2); i = np.searchsorted(J, t); i = np.clip(i, 1, len(J) - 1); da, db = t - J[i - 1], J[i] - t; k = np.where(da < db, i - 1, i); d = np.minimum(da, db) - W[k] * (.7 + .9 * np.abs(w2 if q == 0 else w1)); along = np.sin((-X * s + Y * c) * (1.3 + .4 * (k % 3)) + k) > -.75; d = np.where(along | (W[k] > .06), d, np.maximum(d, .05)); cut = np.where(d < dmin, D[k], cut); dmin = np.minimum(dmin, d); key = key * 53 + i
        tab = np.random.default_rng(1324); lvl = tab.uniform(-.05, .045, 4096)[key % 4096]; gx, gy = tab.uniform(-.05, .05, 4096)[(key * 7) % 4096], tab.uniform(-.05, .05, 4096)[(key * 13) % 4096]; Hh = Hh + lvl + gx * (X % 1 - .5) + gy * (Y % 1 - .5)
        run = np.clip(1 - np.abs(((X * .97 + Y * .24) * 3.1 + 1.2 * w2) % 1 - .5) * 5., 0, 1); Hh = Hh - .045 * run * np.exp(-np.maximum(dmin, 0) / .28) - .055 * np.exp(-np.maximum(dmin, 0) / .035)
        for x, y, R, dp in pans: q = np.hypot(X - x, (Y - y) * 1.2) / R + .3 * w1; Hh = Hh - dp * sstep(1.05, .75, q)
        Hh = Hh - np.where(dmin < 0, cut * sstep(0, -.02, dmin), 0); ed = superell(X, Y, 2.62, 1.80, 2.6) + tab.uniform(-.42, .42, 4096)[(key * 31) % 4096] + .10 * w2; low = .10 + .03 * w1 + .5 * lvl; hard = superell(X, Y, 2.72, 1.92, 5.); return np.where(ed > .10, -.5, np.where(ed > -.16, np.minimum(Hh, low), Hh)) - .9 * sstep(-.06, .02, hard)
    def fld(X, Y, Z): return (Z - hz(*np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]))[:, :, None]) * .75
    def paint(V, N, cav, C): deep = sstep(.16, -.02, V[:, 2]); n = pn(V, 1.6, 1325, 3); C[:, 1] = np.clip(deep * .75 * (.6 + n) + .30 * sstep(.12, .5, n), 0, 1); C[:, 0] = deep * .35; C[:, 3] = .45 + .5 * pn(V, .6, 1326, 1); return C
    solid(b, fld, (-2.95, -2.1, -.30), (2.95, 2.1, .62), .025, (LIME,), None, None, lambda V, N: .007 * pn(V, 8, 1327, 2) + .012 * pn(V, 2.5, 1328, 2), paint, seed=seed, blur=2); V = verts(b)
    return dict(buf=b, hulls=[support(V[(V[:, 0] >= a) & (V[:, 0] <= c)] - (0, 0, .02)) for a, c in ((-3, -.8), (-.8, .9), (.9, 3))], sharp=80., grid=.5, pivot="centre at ground, about 0.35 m proud, skirt buried 0.3 m", view=dict(ground_z=0., az=-115, eye=1.75), close=dict(at=(-.3, -.6, .3), dist=2.2, pitch=28, az=-115), notes="Walkable, 2-4 deg overall. Grikes are 5-17 cm wide: collision is flat over them on purpose so feet do not catch.")

TS_L = 8.
def shelf_fronts():
    r = np.random.default_rng(1370); out = []
    for k, (yb, top) in enumerate(((-.9, -.98), (.95, -.68), (2.25, -.34), (3.75, -.02))): J = ijoints(TS_L, *((.8, 2.6), (.4, 1.9), (.6, 2.3), (.9, 2.8))[k], r); out.append((yb, top, J, r.uniform(-.55, .50, len(J)), r.uniform(-.30, .30, len(J))))
    return out

def tidal_shelf(seed):
    b = Buf(); r = np.random.default_rng(seed); FR = shelf_fronts(); JX = ijoints(TS_L, .6, 2.4, np.random.default_rng(1373)); JW, JD = np.random.default_rng(1374).uniform(.018, .055, len(JX)), np.random.default_rng(1375).uniform(.04, .15, len(JX)); pots = [(r.uniform(.8, 7.2), r.uniform(.4, 4.4), r.uniform(.12, .40), r.uniform(.14, .34)) for _ in range(13)]
    def hz(X, Y):
        w = pnoise_xy(X, Y, TS_L, 10, 1371, 3); w2 = pnoise_xy(X, Y, TS_L, 26, 1372, 2); Hh = np.full(X.shape, -1.35)
        for k, (yb, top, J, o, yaw) in enumerate(FR):
            c = X % TS_L; i = np.searchsorted(J, c); n = len(J); a, bb = J[(i - 1) % n], J[i % n]; mid = ((c - a) % TS_L) - .5 * ((bb - a) % TS_L); fr = yb + o[i % n] + yaw[i % n] * mid + .10 * w + .05 * w2; t = top + .035 * (Y - yb - 1) + .030 * w + .012 * w2; Hh = np.where(Y > fr, np.maximum(Hh, t - .07 * np.exp(-np.maximum(Y - fr, 0) / .05)), Hh)
        c = (X + .22 * w) % TS_L; n = len(JX); i = np.searchsorted(JX, c); da, db = (c - JX[(i - 1) % n]) % TS_L, (JX[i % n] - c) % TS_L; k = np.where(da < db, (i - 1) % n, i % n)     # unevenly spaced joints, opened by the swash, dying out along their length
        Hh = Hh - JD[k] * np.exp(-(np.minimum(da, db) / JW[k]) ** 2) * sstep(-.22, .0, pnoise_xy(X, Y, TS_L, 6, 1373, 2))
        for q, (y0, am, ph) in enumerate(((.55, .55, .4), (1.9, .35, 2.2), (3.1, .50, 4.))): d = np.abs(Y - y0 - am * np.sin(2 * np.pi * X / TS_L + ph) - .16 * w - .05 * w2); Hh = Hh - .07 * np.exp(-(d / .035) ** 2) * sstep(-.05, .15, pnoise_xy(X, Y, TS_L, 4, 1374 + q, 2))
        Hh = Hh + .035 * pnoise_xy(X, Y, TS_L, 14, 1378, 2) - .028 * sstep(.0, .25, pnoise_xy(X, Y, TS_L, 36, 1379, 2)) * sstep(3.6, 2.2, Y)                                   # swells, and pitting in the splash zone
        for x, y, R, dp in pots: q = np.hypot(X - x, Y - y) / R + .12 * w2; Hh = Hh - dp * sstep(1.08, .82, q)
        return np.where(Y > 4.55, Hh + (0. - Hh) * sstep(4.55, 5., Y), Hh)
    def fld(X, Y, Z): return (Z - hz(*np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]))[:, :, None]) * .75
    def paint(V, N, cav, C): n = pn(V, 1.2, 1375, 3, TS_L); low = sstep(-.10, -.75, V[:, 2]); C[:, 0] = np.clip(.34 + .55 * low + .3 * np.clip(cav, 0, 1), 0, 1); C[:, 1] = np.clip(low * .55 * (.7 + 1.6 * n) * np.clip(N[:, 2] + .3, 0, 1), 0, .8); C[:, 3] = .30 + .3 * (1 - low); return C
    vox = .04; solid(b, fld, (-7 * vox, -.04, -1.36), (TS_L + 7 * vox, 5., .32), vox, (CLIFF, LIME), lambda c, n: n[:, 2] > .70, lambda V: V[:, 2] + 1.6, lambda V, N: .010 * pn(V, 6, 1376, 2, TS_L) + .014 * pn(V, 2, 1377, 2, TS_L), paint, seed=seed, blur=2); V = verts(b); end_sheets(b, fld, [(0., -1), (TS_L, 1)], (-.04, -1.34), (4.98, .28), CLIFF)
    P, S = [], []
    for x, y, R, dp in pots:
        n = int(5 + R * 40); a, q = r.uniform(0, 6.283, n), np.sqrt(r.random(n)) * R * .7; px, py = x + q * np.cos(a), y + q * np.sin(a); P.append(np.c_[px, py, hz(px[:, None], py[:, None])[:, 0] + .004]); S.append(r.uniform(.015, .055, n) * (.6 + R))
    pebbles(b, np.concatenate(P), np.concatenate(S), seed, LIME, wet=.8); H = []
    for k, (yb, top, *_ ) in enumerate(FR): y1 = FR[k + 1][0] if k < 3 else 5.; H.append(box_hull(0, TS_L, max(yb, 0), 5. if k == 3 else y1 + .45, -1.35, top + .02))
    return dict(buf=b, clips=tile_clips(0, TS_L), hulls=H, module=(8, 0, 0), tiles=("x",), sharp=80., grid=1., pivot="start of the run at the seaward edge (x = 0, y = 0); z = 0 at the landward edge y = 5, lowest bench about z = -1.0", connections=[("start", (0, 2.5, -.4), (-1, 0, 0)), ("end", (8, 2.5, -.4), (1, 0, 0)), ("land", (4, 5, 0), (0, 1, 0))], view=dict(ground_z=-1.02, az=-118, eye=2.7, fill=.62), close=dict(at=(3.2, 2.2, -.4), dist=2.8, pitch=24, az=-112), notes="Four benches with 0.3 m risers (climbable), treads about 5 deg. Mean water around z = -0.75; potholes hold no water plane, use ORRA-0147/0151 for that.")

# =====================================================================================
# F. BASALT AND BROKEN ROCK: 0122, 0124, 0125
# =====================================================================================
def column(b, poly, z0, z1, seed, mat=BROCK, shear=(0, 0), bottom=False, wet=0., moss=.35, R=None, t=(0, 0, 0), top_tilt=.14):
    """One polygonal basalt column: planar sides, crushed corners, cross-joints that offset it into drums, dished broken top."""
    r = np.random.default_rng(seed); c = poly_centroid(poly); st = .10 / DETAIL; pts = []
    for k in range(len(poly)):
        a, e = poly[k], poly[(k + 1) % len(poly)] - poly[k]; L = np.hypot(*e); bv = min(.018, L * .2) / L; n = max(1, int(round(L * (1 - 2 * bv) / st))); pts += [a + e * q for q in np.linspace(bv, 1 - bv, n + 1)]
    O = np.array(pts); N = len(O); zs, ins, off = [z0], [0.], [np.zeros(2)]; z = z0; cur = np.zeros(2)
    if bottom: ins[0] = .014
    while z < z1 - 1e-6:
        h = min(r.uniform(.55, 1.70), z1 - z); h = z1 - z if z1 - z - h < .22 else h; nn = max(1, int(round(h / (.24 / DETAIL))))
        if z > z0: zs += [z + .001]; ins += [.007]; off += [cur]
        for q in np.linspace(.010, h - .010, nn + 1): zs.append(z + q); ins.append(0.); off.append(cur)
        zs.append(z + h); ins.append(.007 if z + h < z1 - 1e-6 else .012); off.append(cur); z += h; cur = r.uniform(-.009, .009, 2)
    d = O - c; Rr = np.hypot(*d.T); e = d / Rr[:, None]; nz = np.array(zs); nR = len(zs); sh = r.uniform(-30, 30, 3)
    P = c + e[None] * (Rr[None] - np.array(ins)[:, None])[..., None] + np.array(off)[:, None]; V = np.concatenate([P, np.broadcast_to(nz[:, None, None], (nR, N, 1))], 2).reshape(-1, 3); nrm = np.c_[np.tile(e, (nR, 1)), np.zeros(nR * N)]; V = V + nrm * (.011 * noise3(V * (2.2, 2.2, 1.4) + sh, 1) + .005 * noise3(V * (7, 7, 5) + sh, 2))[:, None]
    tx, ty = r.uniform(-top_tilt, top_tilt, 2); topz = lambda p: (p[:, 0] - c[0]) * tx + (p[:, 1] - c[1]) * ty; w = np.clip((V[:, 2] - (z1 - .12)) / .12, 0, 1); V[:, 2] += topz(V) * w
    s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(O, -1, 0) - O, axis=1))]; i, j = np.meshgrid(np.arange(nR - 1), np.arange(N), indexing="ij"); i, j = i.ravel(), j.ravel(); j1 = (j + 1) % N; F = np.stack([i * N + j, i * N + j1, (i + 1) * N + j1, (i + 1) * N + j], 1); T = TILE_M[mat]; o = r.random(2); U = np.stack([np.c_[s[j], nz[i]], np.c_[s[j + 1], nz[i]], np.c_[s[j + 1], nz[i + 1]], np.c_[s[j], nz[i + 1]]], 1) / T + o
    parts, uv, FF, n = [V], [None], [F], len(V); caps = [(nR - 1, 1)] + ([(0, -1)] if bottom else []); ucap = np.zeros((0, 4, 2)); UC = []
    for ring, sg in caps:
        base = V[ring * N:(ring + 1) * N]; cz = base[:, 2].mean(); ids = [np.arange(ring * N, (ring + 1) * N)]
        for f in (.62, .28): p = np.c_[c + (base[:, :2] - c) * f, base[:, 2] * f + cz * (1 - f)]; p[:, 2] += sg * (.018 * noise3(p * 6 + sh, 4) - .016 * (1 - f)); ids.append(np.arange(n, n + N)); parts.append(p); n += N
        parts.append(np.array([[c[0], c[1], cz - sg * .016]])); cen = n; n += 1
        for a, bb in zip(ids[:-1], ids[1:]): q = np.stack([a, np.roll(a, -1), np.roll(bb, -1), bb], 1); FF.append(q if sg > 0 else q[:, ::-1])
        a = ids[-1]; q = np.stack([a, np.roll(a, -1), np.full(N, cen), np.full(N, -1)], 1); FF.append(q if sg > 0 else np.stack([np.roll(a, -1), a, np.full(N, cen), np.full(N, -1)], 1))
    A = np.concatenate(parts); Fc = np.concatenate(FF[1:]); Uc = A[np.where(Fc >= 0, Fc, 0)][..., :2] / T + o[::-1]; F = np.concatenate(FF); U = np.concatenate([U, Uc]); N_, _ = vnormals(A, F); zz = np.clip((A[:, 2] - z0) / max(z1 - z0, .1), 0, 1); rowcav = np.r_[np.repeat(np.array(ins) > .005, N), np.zeros(len(A) - len(V), bool)]
    C = np.stack([np.full(len(A), wet), moss * np.clip(N_[:, 2], 0, 1) * (.8 + noise3(A * 3 + sh, 5)) + .15 * (1 - zz) * moss, .55 * (1 - zz) + .45 * rowcav + .12 * noise3(A * 5 + sh, 6), np.full(len(A), r.random())], 1); A[:, 0] += (A[:, 2] - z0) * shear[0]; A[:, 1] += (A[:, 2] - z0) * shear[1]
    if R is not None: A = (A - (c[0], c[1], (z0 + z1) / 2)) @ np.asarray(R).T + np.asarray(t, float)
    if mat not in b.mats: b.mats.append(mat)
    b.V.append(A); b.F.append(np.where(F >= 0, F + b.n, -1)); b.U.append(U); b.C.append(np.clip(C, 0, 1)); b.M.append(np.full(len(F), b.mats.index(mat))); b.n += len(A); return A

def basalt(seed):
    b = Buf(); r = np.random.default_rng(seed); cells = periodic_cells(6.4, .46, 122, relax=4); hull = []; big = []
    def hgt(x, y): return 2.62 + .10 * x - 1.05 * max(0, -x - .10 + .35 * math.sin(2.1 * y)) - 1.75 * max(0, -(y + .28 + .30 * math.sin(1.9 * x + .6))) - .25 * max(0, y - .8) - .9 * max(0, x - 1.55) + .16 * math.sin(4.1 * x + 1.) * math.cos(3.3 * y)
    for poly, i in cells:
        c = poly_centroid(poly); h = hgt(*c); rr = np.random.default_rng(key_seed(122, i)); h = math.floor(h / .46) * .46 + rr.uniform(-.13, .13) + .12; e = (abs(c[0] + .1) / 2.35) ** 2.6 + (abs(c[1] - .05) / 1.65) ** 2.6
        if e > 1 + rr.uniform(-.18, .18) or h < -.02: continue
        q = inset_poly(poly, rr.uniform(.003, .010)); A = column(b, q, -.4, max(h, .10), key_seed(122, i, "c"), shear=(.05 + .045 * c[0], .11), wet=.25 if h < .5 else 0.); hull.append(A)
    lays = [(-1.75, -1.75, .20, .9, .25), (.35, -2.05, .21, .75, 1.25), (1.65, -1.8, .19, 1.15, 2.6), (2.65, -.75, .20, .6, .9), (-2.75, -.55, .19, .7, 2.1), (-.75, -2.3, .18, .42, .5)]
    for q, (x, y, rad, L, a) in enumerate(lays):
        k = r.integers(5, 7); an = np.sort(np.arange(k) * 2 * np.pi / k + r.uniform(-.25, .25, k)); poly = np.c_[np.cos(an), np.sin(an)] * rad * r.uniform(.9, 1.15, (k, 1)); column(b, poly, 0, L, key_seed(seed, "lay", q), bottom=True, R=rot("z", a) @ rot("y", math.pi / 2 + r.uniform(-.12, .12)) @ rot("z", r.uniform(0, 6)), t=(x, y, rad * .62), moss=.3)
    for q in range(22): s = r.uniform(.10, .34); a = r.uniform(3.3, 6.2); rock(b, (2.35 * math.cos(a) * r.uniform(.95, 1.3), 1.85 * math.sin(a) * r.uniform(.9, 1.3), 0), (s, s * .8, s * .65), key_seed(seed, q), BROCK, planes=9, moss=.3, edge=.12, bevel=.05)
    A = np.concatenate(hull); H = []
    for x0, x1 in ((-2.7, -1.), (-1., .2), (.2, 1.4), (1.4, 3.2)):
        for y0, y1 in ((-2, -.55), (-.55, 2.4)):
            m = (A[:, 0] >= x0) & (A[:, 0] <= x1) & (A[:, 1] >= y0) & (A[:, 1] <= y1)
            if m.sum() > 60: H.append(support(A[m]))
    return dict(buf=b, hulls=H, sharp=40., grid=.5, pivot="base centre at ground, columns buried 0.4 m", view=dict(ground_z=0., az=-118, target_z=1.2, fill=.72), close=dict(at=(.3, -.6, 1.3), dist=2.8, pitch=16, az=-115), notes="Columnar outcrop with drum joints; stepped tops 0.3 m apart are climbable from -Y. Real joints stay as 1-2 cm gaps.")

def rock_cluster(seed):
    b = Buf(); r = np.random.default_rng(seed); big = []; spec = [(0, .08, .62, .52), (.50, -.22, .40, .58), (-.46, -.14, .44, .42), (.12, -.52, .30, .5), (-.18, .50, .36, .6), (.62, .30, .27, .5)]
    for q, (x, y, s, fl) in enumerate(spec): W = rock(b, (x, y, 0), (s * 1.05, s * .80, s * fl * 1.35), key_seed(seed, q), LIME, planes=11, edge=.09, bevel=.035, amp=.010, moss=.35, tilt=.35); big.append(W)
    for q in range(20): a, d = r.uniform(0, 6.283), r.uniform(.35, .98); s = r.uniform(.05, .17) * (1.25 - .5 * d); rock(b, (math.cos(a) * d, math.sin(a) * d * .8, 0), (s, s * .75, s * r.uniform(.4, .8)), key_seed(seed, "s", q), LIME, planes=8, edge=.07, bevel=.05, moss=.2)
    return dict(buf=b, hulls=[support(w) for w in big[:5]], sharp=38., grid=.25, pivot="cluster centre at ground, stones sunk about a fifth", view=dict(ground_z=0., az=-120), close=dict(at=(0, 0, .2), dist=1.5, pitch=22, az=-120), notes="Fresh angular debris: use at cliff feet and beside paths. Companions A-C are single stones for hand placement.")

def single_rock(seed, dims=(.5, .4, .3), mat=LIME, planes=11, edge=.06, bevel=.035, moss=.3):
    b = Buf(); W = rock(b, (0, 0, 0), dims, seed, mat, planes=planes, edge=edge, bevel=bevel, amp=.010, tilt=.12, moss=moss, sink=.16); return dict(buf=b, hulls=[support(W)], sharp=38., grid=.25, pivot="base centre at ground, sunk about a sixth", view=dict(ground_z=0., az=-120), close=dict(dist=max(dims) * 2.6, pitch=22, az=-120), notes="Single stone of the kit.")

def talus(seed):
    b = Buf(); r = np.random.default_rng(seed); A0 = math.tan(math.radians(33))
    def hz(X, Y): fan = np.clip(1 - (np.abs(X) / (2.2 + .42 * (4.4 - Y))) ** 2.6, 0, 1); w = pnoise_xy(X, Y, 9., 9, 1251, 3); return (np.maximum(Y - .35 - .35 * w, -.3) * A0) * fan - .30 * (1 - fan) + .08 * w - .06
    terrain(b, -3.6, 3.6, -.3, 4.4, .09, hz, (GRAVEL,), None, lambda V, N, cav, C: np.stack([.15 + 0 * cav, .2 * sstep(.1, .5, pn(V, .8, 1252, 2)), .35 + .3 * cav, .4 + 0 * cav], 1), skirt=.25); placed = []; big = []; tries = 0
    while len(placed) < 165 and tries < 6000:
        tries += 1; y = r.uniform(-.1, 4.25) if tries > 60 else r.uniform(-.1, 1.4); f = np.clip(y / 4.2, 0, 1); s = (1.15 - .95 * f ** .7) * r.random() ** (1.3 if tries > 60 else .35) + .11; hw = 2.0 + .42 * (4.4 - y); x = r.uniform(-hw, hw)
        if any((x - q[0]) ** 2 + (y - q[1]) ** 2 < (.44 * (s + q[2])) ** 2 for q in placed): continue
        placed.append((x, y, s)); z = float(hz(np.array([[x]]), np.array([[y]]))[0, 0]); R = rot("x", .50 + r.uniform(-.28, .28)) @ rot("y", r.uniform(-.28, .28)) @ rot("z", r.uniform(0, 6.283)); W = rock(b, (x, y, max(z, -.05)), (s, s * r.uniform(.62, .9), s * r.uniform(.30, .60)), key_seed(seed, tries), CLIFF, R=R, planes=5 + int(s < .4) * 2, bevel=.04, edge=max(.12, s * .20), moss=.22 if f < .5 else .05, sink=.30)
        if s > .85: big.append(W)
    H = [[(x, y, z) for x, y, z in ((-3.2, 0, -.2), (3.2, 0, -.2), (-2.4, 4.4, -.2), (2.4, 4.4, -.2), (-1.9, 4.4, 2.6), (1.9, 4.4, 2.6), (-2.6, .35, .05), (2.6, .35, .05))]] + [support(w) for w in big[:8]]
    return dict(buf=b, hulls=H, sharp=42., grid=1., pivot="centre of the toe line at ground (x = 0, y = 0), slope climbs towards +Y to about z = 2.7 at y = 4.4", connections=[("toe", (0, 0, 0), (0, -1, 0)), ("cliff contact", (0, 4.4, 2.6), (0, 1, 0))], view=dict(ground_z=0., az=-112, target_z=1.0), close=dict(at=(-.3, .8, .5), dist=3., pitch=14, az=-112), notes="33 deg angle of repose, coarse at the toe and fine at the top. Too steep and loose to be a route: treat as blocking or slow.")

# =====================================================================================
# G. SOIL, SILT AND GROUND: 0126, 0130, 0131, 0133-0136, 0138, 0139
# =====================================================================================
def terrain(b, x0, x1, y0, y1, step, zfn, mats, matfn=None, colour=None, skirt=0., soil=None):
    """Heightfield with one material index per face and curvature-aware vertex colour."""
    xs, ys = (np.linspace(p, q, max(2, int(round((q - p) / step * DETAIL)) + 1)) for p, q in ((x0, x1), (y0, y1))); X, Y = np.meshgrid(xs, ys, indexing="ij"); Z = zfn(X, Y); nx, ny = X.shape; V = np.stack([X, Y, Z], -1).reshape(-1, 3); I = np.arange(nx * ny).reshape(nx, ny); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); N, fn = vnormals(V, F); cen = V[F].mean(1)
    lap = np.zeros(X.shape); lap[1:-1, 1:-1] = (Z[:-2, 1:-1] + Z[2:, 1:-1] + Z[1:-1, :-2] + Z[1:-1, 2:] - 4 * Z[1:-1, 1:-1]) / step; cav = np.clip(lap.ravel() * 1.2, -1, 1); C = np.stack([0 * cav, 0 * cav, np.clip(.25 + .5 * cav, 0, 1), 0 * cav + .5], 1)
    if colour is not None: C = colour(V, N, cav, C)
    mi = np.zeros(len(F), int) if matfn is None else np.asarray(matfn(cen, fn), int); V, mi = smooth_labels(V, F, mi, N); T = np.array([TILE_M[m] for m in mats])[mi][:, None, None]; add_multi(b, V, F, V[F][..., :2] / T, C, mi, list(mats))
    if skirt:
        for e in (I[:, 0], I[-1, :], I[::-1, -1], I[0, ::-1]):
            top = V[e]; m = len(e); t = np.r_[0, np.cumsum(np.hypot(*np.diff(top[:, :2], axis=0).T))]; k = np.arange(m - 1); f = np.stack([k + m, k + m + 1, k + 1, k], 1); cut = np.zeros(m) if soil is None else .045 + .022 * noise3(np.c_[top[:, :2] * 7, 0 * t], 31)
            for za, zb, mt in ((0 * t, cut, mats[0]), (cut, 0 * t + skirt, soil or mats[0])):
                if zb.max() > 0: uu = np.vstack([np.c_[t, top[:, 2] - za], np.c_[t, top[:, 2] - zb]]) / TILE_M[mt]; b.add(np.vstack([top - np.c_[0 * t, 0 * t, za], top - np.c_[0 * t, 0 * t, zb]]), f, uu[f], np.vstack([C[e], C[e]]), mt)
    return b

def square_fade(X, Y, hx, hy, w):
    """1 inside, exactly 0 on the border of a 2hx x 2hy rectangle."""
    return sstep(0, w, hx - np.abs(X)) * sstep(0, w, hy - np.abs(Y))

def root(b, path, r0, r1, seed, branches=2, depth=0, wet=.1):
    """Woody root: tapered, knotty sweep with side rootlets."""
    r = np.random.default_rng(seed); P = np.asarray(path, float); n = max(6, int(np.linalg.norm(np.diff(P, axis=0), axis=1).sum() / .06)); t = np.linspace(0, 1, len(P)); tt = np.linspace(0, 1, n); Q = np.stack([np.interp(tt, t, P[:, k]) for k in range(3)], 1)
    for _ in range(4): Q[1:-1] = .25 * Q[:-2] + .5 * Q[1:-1] + .25 * Q[2:]
    Q = Q + np.stack([noise3(np.c_[tt * n * .22, 0 * tt, 0 * tt + k] + r.uniform(-20, 20, 3), 9) for k in range(3)], 1) * np.array([1, 1, .6]) * (.25 + r0 * 2.2) * .22 * np.minimum(tt * 6, 1)[:, None]; rad = (r0 + (r1 - r0) * tt ** .8) * (1 + .22 * noise3(np.c_[tt * n * .5, 0 * tt, 0 * tt] + r.uniform(-9, 9, 3), 4)); tube(b, Q, rad, TIMBER, 10 if r0 > .03 else 6, seed, amp=r0 * .34, freq=9., wet=wet, moss=.12, grime=1.)
    if depth < 2:
        for q in range(branches): i = int(r.uniform(.25, .85) * n); d = Q[min(i + 2, n - 1)] - Q[max(i - 2, 0)]; d = d / max(np.linalg.norm(d), 1e-6); L = r.uniform(.25, .7) * (.6 + 5 * r0); s = r.normal(size=3) * (.7, .5, .35); s[2] -= .5; root(b, [Q[i] + (d * .5 + s * .55 + (0, 0, -.25 * k * L)) * L * k / 4 for k in range(5)], rad[i] * .5, .004, key_seed(seed, q), max(0, branches - 1), depth + 1, wet)
    return b

RB_L = 6.
def bluff(seed):
    """Undercut river bank: silt toe, scoured hollow, gravel lens, fluted loam, overhanging turf mat, slumped sods."""
    b = Buf(); vox = .04; top = 2.4; per = RB_L
    lz = lambda x: .80 + .17 * np.sin(2 * np.pi * x / per + 1.2) + .10 * pn2(x, 0 * x, .5, 1263, 1, per); lt = lambda x: .015 + .19 * sstep(-.35, .55, np.sin(2 * np.pi * x / per - .5) + .8 * pn2(x, 0 * x, .7, 12620, 2, per)); sc = lambda x: np.exp(-((x - 1.75) / .72) ** 4)      # lens height and thickness, slump scar
    def yf(x, z):
        x, z = np.broadcast_arrays(x, z); w = pn2(x, 0 * z, .34, 1261, 2, per); s1 = np.sin(2 * np.pi * x / per + 2.6); fl = pn2(x, z * .10, 1.9, 1262, 2, per); S = sc(x); f = .62 + .30 * w + .20 * s1 + .13 * np.maximum(z, 0) + .13 * np.abs(fl) * sstep(.9, 1.3, z) * sstep(2.1, 1.9, z) + .40 * (1 - .6 * S) * np.exp(-((z - .42) / .24) ** 2) * (1 + .8 * w) + .10 * sstep(.02, .10, lt(x)) * np.exp(-((z - lz(x)) / np.maximum(lt(x), .05)) ** 4)
        scar = sstep(.08, .18, pn2(x, z, .55, 1264, 2, per)) * sstep(1., 1.2, z) * .16; f = f + scar + S * (.34 * sstep(.8, 1.5, z) + .22 * sstep(1.7, 2.3, z) - .25 * sstep(.9, .1, z)); lip = (.26 + .16 * w - .10 * s1) * (1 - .8 * S)
        return f - lip * sstep(2.02, 2.14, z + .06 * fl) - .25 * sstep(.22, -.05, z) + .045 * pn2(x, z, 2.2, 1265, 2, per) + .03 * pn2(x, z, 5., 12640, 2, per)
    ztop = lambda x, y, f: top - .12 * np.exp(-np.maximum(y - f, 0) / .10) + .05 * pnoise_xy(x + 0 * y, y + 0 * x, per, 7, 1266) * sstep(2.6, 2.0, y)
    def fld(X, Y, Z): f = yf(X[:, 0], Z[0])[:, None, :]; return np.maximum((f - Y) * .85, Z - ztop(X, Y, f))
    lens = lambda V: lz(V[:, 0])
    def paint(V, N, cav, C): z = V[:, 2]; C[:, 0] = np.clip(.95 - z * 1.1, .05, .9) + .3 * (np.abs(z - lens(V)) < lt(V[:, 0])); C[:, 1] = .35 * sstep(.05, .4, pn(V, 1.4, 1267, 3, per)) * (z < 1.6) + .3 * (z > 2.1); C[:, 2] = np.clip(C[:, 2] + .35 * (z > 1.95) * (N[:, 2] < .4), 0, 1); return C
    solid(b, fld, (-7 * vox, -.24, -.40), (per + 7 * vox, 2.6, top + .16), vox, (EARTH, GRASS, GRAVEL, SILT), lambda c, n: np.select([(c[:, 2] > 2.02) & (n[:, 2] > .35), np.abs(c[:, 2] - lens(c)) < lt(c[:, 0]) * .95, c[:, 2] < .46 + .10 * pn2(c[:, 0], 0 * c[:, 0], .8, 12641, 2, per)], [1, 2, 3], 0), None, lambda V, N: .012 * pn(V, 5, 1268, 2, per) + .018 * np.abs(pn(V, 2.2, 1269, 2, per)), paint, seed=seed); V = verts(b); end_sheets(b, fld, [(0., -1), (per, 1)], (-.24, -.40), (2.58, top + .12), EARTH); r = np.random.default_rng(seed)
    n = 620; x = r.uniform(0, per, n); z = lz(x) + r.uniform(-.85, .85, n) * lt(x); ok = (x > .12) & (x < per - .12) & (lt(x) > .06); x, z = x[ok], z[ok]; q = r.random(len(x)) < .5; sz = .016 + .040 * r.random(len(x)) ** 2.2; P = np.c_[x, yf(x, z) + .012, z - .02]; pebbles(b, P[q], sz[q], seed, LIME, wet=.55, flat=(.7, 1.), sink=.5, grime=.9); pebbles(b, P[~q], sz[~q], seed + 7, BROCK, wet=.4, flat=(.7, 1.), sink=.5, grime=.5)
    toe = lambda X, Y: -.30 + .34 * sstep(-1.35, .9, Y) + .035 * pnoise_xy(X, Y, per, 9, 12610, 3); terrain(b, -.42, per + .42, -1.4, 1.2, .06, toe, (SILT, SHINGLE), lambda c, n: pn(c, .9, 12611, 2, per) > .10, lambda V, N, cav, C: np.stack([np.clip(.8 - (V[:, 1] + .6) * .3, .3, 1), .15 * sstep(0, .4, pn(V, 1, 12612, 2, per)), .4 + .3 * cav, .5 + 0 * cav], 1))
    n = 260; x, y = r.uniform(.12, per - .12, n), r.uniform(-1.3, .5, n); P = np.c_[x, y, toe(x[:, None], y[:, None])[:, 0]]; sz = .014 + .055 * r.random(n) ** 2; q = r.random(n) < .45; pebbles(b, P[q], sz[q], seed + 1, LIME, wet=.7, grime=.8); pebbles(b, P[~q], sz[~q], seed + 2, BROCK, wet=.6, grime=.4)
    for q, (x, y, s, m) in enumerate(((1.45, .02, .85, GRASS), (2.15, -.25, .55, GRASS), (1.9, -.62, .36, EARTH), (4.35, .0, .42, GRASS), (3.75, -.25, .30, EARTH), (4.9, -.45, .24, EARTH), (.8, -.35, .22, EARTH))): rock(b, (x, y, toe(np.array([[x]]), np.array([[y]]))[0, 0]), (s, s * .75, s * .5), key_seed(seed, "sod", q), m, planes=9, amp=.04, bevel=.09, edge=.09, tilt=.45, moss=.5, wet=.35, grime=.8)
    for q in range(15): x = r.uniform(.4, per - .4); f = float(yf(np.array([x]), np.array([2.0]))[0]); L = r.uniform(.2, .55); root(b, [(x, f + .15, 2.08), (x + r.uniform(-.05, .05), f - .10, 2.02), (x + r.uniform(-.12, .12), f - .16, 2.0 - L * .5), (x + r.uniform(-.2, .2), f - .12 - .05 * r.random(), 2.0 - L)], r.uniform(.008, .020), .003, key_seed(seed, "rt", q), 1, 1)
    H = cells_hulls(V, np.linspace(0, per, 5), [-.4, 1.0, top], 2.6, 10) + [[(x, y, z) for x in (0, per) for y, z in ((-1.4, -.45), (-1.4, -.28), (.9, .02), (.9, -.45))]]
    return dict(buf=b, clips=tile_clips(0, per), hulls=H, module=(6, 0, 0), tiles=("x",), sharp=80., grid=1., pivot="start of the run (x = 0), z = 0 at the bank foot, face near y = 0.6, bank top z = 2.4 from about y = 1 to 2.6; silt toe reaches y = -1.4 at z = -0.3", connections=[("start", (0, .6, 0), (-1, 0, 0)), ("end", (6, .6, 0), (1, 0, 0)), ("bank top", (3, 2.6, 2.4), (0, 1, 0))], view=dict(ground_z=-.30, az=-118, target_z=1.1, fill=.66), close=dict(at=(2., .6, 1.2), dist=2.9, pitch=4, az=-108), notes="Set the river surface at about z = -0.15. Foot strip about 11 deg; the top is flat. The undercut edge should not carry gameplay weight closer than 0.4 m.")

def silt_bank(seed):
    b = Buf(); r = np.random.default_rng(seed); Hh = lambda x: 1.52 * sstep(-3.3, -.75, x) * (1 - sstep(.0, 3.35, x)) * (1 + .30 * pn2(x, 0 * x, .55, 1340, 2)) - .30 * sstep(2.5, 3.2, np.abs(x)); lip = lambda x: -.05 + .035 * x * x + .22 * pn2(x, 0 * x, .55, 1341, 2)
    def fld(X, Y, Z):
        x, z = np.broadcast_arrays(X[:, 0], Z[0]); h = Hh(x); q = np.clip(z / np.maximum(h, .2), -.4, 1.2); lam = .008 * np.sin(z * 34 + 2.5 * pn2(x, z, .5, 1342, 2)) * sstep(.1, .3, q) + .055 * pn2(x * .22, z, 3., 1343, 3); f = lip(x) + .36 * np.exp(-((q - .30) / .20) ** 2) + .10 * q - .13 * sstep(.88, .95, q) - .35 * sstep(.14, -.1, q) + lam + .05 * pn2(x, z, 1.6, 1344, 2)
        t = Hh(X) + .05 * pnoise_xy(X + 0 * Y, Y + 0 * X, 7., 9, 1345) - .10 * np.exp(-np.maximum(Y - lip(X), 0) / .10); return np.maximum((f[:, None, :] - Y) * .85, Z - t)
    def paint(V, N, cav, C): q = V[:, 2] / np.maximum(Hh(V[:, 0]), .2); C[:, 0] = np.clip(1. - q * 1.25, .05, .9); C[:, 1] = .3 * (q > .85) + .25 * sstep(.1, .4, pn(V, 1.5, 1346, 3)) * (q < .5); return C
    solid(b, fld, (-3.24, -.72, -.36), (3.24, 2.3, 1.72), .036, (SILT, EARTH, GRASS), lambda c, n: np.select([(n[:, 2] > .45) & (c[:, 1] > lip(c[:, 0]) - .15) & (c[:, 2] > .55 * Hh(c[:, 0])), c[:, 2] > .26 * Hh(c[:, 0]) + .12 * pn(c, 1.2, 1347, 2)], [2, 1], 0), None, lambda V, N: .010 * pn(V, 5, 1348, 2) + .012 * pn(V, 2, 1349, 2), paint, seed=seed); V = verts(b)
    cx, cy = .15, .85                                                                         # root plate of a tree that is placed separately
    for q in range(13):
        x1 = float(np.clip([-1.05, .10, .95][q % 3] + r.normal(0, .30), -1.7, 1.55)); h1, l1 = float(Hh(np.array([x1]))[0]), float(lip(np.array([x1]))[0]); big = q % 3 == 1; r0 = r.uniform(.070, .115) if big else r.uniform(.022, .050); a = (cx + .22 * (x1 - cx), cy - .10); drop = r.uniform(.55, 1.05) * h1; out = r.uniform(.05, .26); h0 = float(Hh(np.array([a[0]]))[0]); mx = (a[0] + x1) / 2
        root(b, [(a[0], a[1], h0 + .03), (mx, (a[1] + l1) / 2, float(Hh(np.array([mx]))[0]) + .01), (x1 * .97, l1 + .05, h1 + .01), (x1, l1 - .08, h1 - .10), (x1 + r.uniform(-.1, .1), l1 - out, h1 - drop * .45), (x1 + r.uniform(-.2, .2), l1 - out * r.uniform(.4, 1.3), h1 - drop)], r0, .010, key_seed(seed, "r", q), 3 if big else 2, 0, .45)
    for q in range(22): x = float(np.clip([-1.2, .0, .9][q % 3] + r.normal(0, .35), -1.8, 1.7)); h1, l1 = float(Hh(np.array([x]))[0]), float(lip(np.array([x]))[0]); z = h1 * r.uniform(.60, .86); L = r.uniform(.12, .40); root(b, [(x, l1 + .25, z + .03), (x, l1 - .02, z), (x + r.uniform(-.07, .07), l1 - .09, z - L * .5), (x + r.uniform(-.12, .12), l1 - .10, z - L)], r.uniform(.005, .011), .002, key_seed(seed, "f", q), 1, 1)
    H = [support(V[(V[:, 0] >= a) & (V[:, 0] <= c)]) for a, c in ((-3.3, -1.2), (-1.2, 0), (0, 1.2), (1.2, 3.3))]
    return dict(buf=b, hulls=H, sharp=75., grid=.5, pivot="centre of the bank lip at the foot (x = 0, y = 0, z = 0), bank body to +Y, buried 0.36 m", view=dict(ground_z=0., az=-112, target_z=.6, fill=.64), close=dict(at=(-.2, -.05, .75), dist=2.2, pitch=6, az=-105), notes="Roots spread from (0.15, 0.85, 1.4): put a tree from the foliage batch there. Ends die into the ground, so it drops into any bank line.")

TE_L = 8.
def terrace_field(X, Y, Z):
    d = None
    for k, (y0, z0) in enumerate(((.42, 0.), (2.40, 1.))):
        x, z = np.broadcast_arrays(X[:, 0], Z[0]); zz = z - z0; w = pn2(x, 0 * z, .32, 1301 + k, 2, TE_L); zb = z + 1.25 + .06 * w; f = y0 + .34 * w + .22 * np.clip(zz, -.4, 1.1) - .62 * bed_relief(x + k * 3.1, zb, 130 + k, TE_L, amp=.30, fallen=.12, sp=(2.2, 5.)) * sstep(1.0, .75, zz) - .10 * sstep(.78, .90, zz + .05 * pn2(x, z, 1.4, 1305, 1, TE_L)); f = f[:, None, :]
        t = z0 + 1.0 + (.05 if k == 0 else 0.) * (Y - 1.4) * (Y < 2.7) - .12 * np.exp(-np.maximum(Y - f, 0) / .12) + .045 * pnoise_xy(X + 0 * Y, Y + 0 * X, TE_L, 9, 1306) * sstep(4., 3.4, Y); e = np.maximum((f - Y) * .85, Z - t); d = e if d is None else np.minimum(d, e)
    return d

def terrace_mats(c, n): return np.where((n[:, 2] > .50) & ((c[:, 2] > .72)), 1, np.where((c[:, 2] % 1.0 > .74 + .10 * pn(c, 1.5, 1307, 2, TE_L)), 2, 0))
def terrace_paint(V, N, cav, C):
    n = pn(V, 1.2, 1308, 3, TE_L); up = np.clip(N[:, 2], 0, 1); C[:, 0] = .12 + .25 * sstep(.35, .0, V[:, 2] % 1.) * (up < .6); C[:, 1] = np.where(up > .5, .25 + .5 * n, .35 * sstep(-.05, .4, n)); return C

def hill_terrace(seed):
    b = Buf(); vox = .04; solid(b, terrace_field, (-7 * vox, -.12, -.40), (TE_L + 7 * vox, 4., 2.2), vox, (CLIFF, GRASS, EARTH), terrace_mats, lambda V: V[:, 2] + 1.25, lambda V, N: rough(V, TE_L, .55, 1309), terrace_paint, seed=seed); V = verts(b); end_sheets(b, terrace_field, [(0., -1), (TE_L, 1)], (-.12, -.40), (3.98, 2.16), EARTH); r = np.random.default_rng(seed)
    for q in range(20): k = q % 2; s = r.uniform(.12, .42); x = r.uniform(.6, 7.4); rock(b, (x, (.18, 2.02)[k] - r.uniform(0, .25), (0., 1.02)[k]), (s, s * .8, s * .55), key_seed(seed, q), planes=7, moss=.5, edge=.12, wet=.1)
    H = [box_hull(x0, x0 + 4, .55, 4., -.4, .98) for x0 in (0, 4)] + [box_hull(x0, x0 + 4, 2.62, 4., .9, 2.) for x0 in (0, 4)]
    return dict(buf=b, clips=tile_clips(0, TE_L), hulls=H, module=(8, 0, 0), tiles=("x",), sharp=80., grid=1., pivot="start of the run at the lower grade (x = 0, y = 0, z = 0); climbs 2 m over 4 m towards +Y", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (8, 0, 0), (1, 0, 0)), ("upper grade", (4, 4, 2), (0, 1, 0))], view=dict(ground_z=0., az=-115, target_z=.9), close=dict(at=(3., .5, .8), dist=2.6, pitch=14, az=-112), notes="Two 1.0 m risers (blocking), treads about 3 deg. Stack the next flight at (0, 4, 2). End profiles match ORRA-0139.")

def terrace_end(seed):
    """Terrace that dies out into an even 26 degree hillside over 4 m; its x = 0 side is the ORRA-0130 profile."""
    b = Buf(); vox = .04; W = 4.
    def fld(X, Y, Z): d = terrace_field(X, Y, Z); w = sstep(.35, 3.5, X + .25 * pnoise_xy(X + 0 * Y, Y + 0 * X, TE_L, 5, 1391)); sl = (Z - (Y * .5 + .07 * pnoise_xy(X + 0 * Y, Y + 0 * X, TE_L, 8, 1392) * np.sin(np.pi * np.clip(Y / 4, 0, 1)))) * .9; return np.minimum(d + 1.2 * w, sl + .9 * (1 - w))          # the hillside swallows the terrace bit by bit
    slope = lambda c, n: np.where((c[:, 0] > .8) & (n[:, 2] > .62), 1, terrace_mats(c, n)); solid(b, fld, (-7 * vox, -.12, -.40), (W + 7 * vox, 4., 2.2), vox, (CLIFF, GRASS, EARTH), slope, lambda V: V[:, 2] + 1.25, lambda V, N: rough(V, TE_L, .55, 1309), terrace_paint, seed=130); V = verts(b); end_sheets(b, fld, [(0., -1), (W, 1)], (-.12, -.40), (3.98, 2.16), EARTH); r = np.random.default_rng(seed)
    for q in range(11): s = r.uniform(.14, .40); x = r.uniform(.6, 2.6); k = q % 2; y = (.25, 2.1)[k] - r.uniform(0, .2); rock(b, (x, y, np.interp(x, [.4, 3.4], [k * 1.02, y * .5])), (s, s * .8, s * .55), key_seed(seed, q), planes=7, moss=.5, edge=.12)
    H = [box_hull(0, 1.3, .55, 4, -.4, .98), box_hull(0, 1.3, 2.62, 4, .9, 2.), [(1.3, .4, -.4), (4, 0, -.4), (1.3, 4, -.4), (4, 4, -.4), (1.3, .45, .12), (4, 0, 0), (1.3, 4, 2), (4, 4, 2)], [(1.3, .55, .9), (1.3, .55, 0), (2.6, .9, .45), (2.6, 3., 1.5), (1.3, 2.6, 1.3), (1.3, 1.9, .98)]]
    return dict(buf=b, clips=tile_clips(0, W), hulls=H, module=(4, 0, 0), tiles=(), sharp=80., grid=1., pivot="terrace side at the lower grade (x = 0, y = 0, z = 0)", connections=[("terrace", (0, 0, 0), (-1, 0, 0)), ("plain slope", (4, 2, 1), (1, 0, 0)), ("upper grade", (2, 4, 2), (0, 1, 0))], view=dict(ground_z=0., az=-105, target_z=.9), close=dict(at=(1.6, 1.2, .9), dist=3., pitch=18, az=-100), notes="Right-hand end: x = 0 mates with the x = 8 end of ORRA-0130, x = 4 is a plain 26.6 deg slope (z = y/2). For the left-hand end scale X by -1 in Unreal. The slope side measures 26.5 deg.")

def gully(seed):
    b = Buf(); vox = .042; L = 6.; topz = lambda x: 1.05 + 2.35 * sstep(.2, 5.8, x); rl = [(.75, .20), (1.65, .30), (2.5, .22), (3.35, .38), (4.35, .28), (5.2, .36)]
    def yf(x, z):
        x, z = np.broadcast_arrays(x, z); T = topz(x); q = np.clip(z / T, -.2, 1.1); f = .30 + .50 * np.maximum(z, 0) + .10 * pn2(x, z, .7, 1381, 2)
        for k, (xr, dp) in enumerate(rl): c = xr + .16 * np.sin(z * 2.2 + k * 2) + .06 * pn2(x, z, 1.4, 1382, 1); wd = .20 + .26 * (1 - q); f = f + dp * np.clip(1 - np.abs(x - c) / wd, 0, 1) ** 1.2 * sstep(1.02, .72, q) * sstep(-.1, .30, q); f = f - .16 * dp * np.exp(-((np.abs(x - c) - wd) / .10) ** 2)
        rock_ = sstep(.62, .48, q + .08 * pn2(x, z, .8, 1383, 2)); return f - .85 * bed_relief(x, z + .10, 138, None, amp=.26, fallen=.12, sp=(2., 4.5)) * rock_ - .10 * sstep(.86, .95, q)
    def fld(X, Y, Z): f = yf(X[:, 0], Z[0])[:, None, :]; T = topz(X) + .05 * pnoise_xy(X + 0 * Y, Y + 0 * X, 8., 9, 1384) - .16 * np.exp(-np.maximum(Y - f, 0) / .16); return np.maximum((f - Y) * .75, Z - T)
    qq = lambda c: c[:, 2] / topz(c[:, 0]) + .08 * pn2(c[:, 0], c[:, 2], .8, 1383, 2)
    def paint(V, N, cav, C): C[:, 0] = np.clip(.35 - .12 * V[:, 2], 0, 1) + .35 * np.clip(cav, 0, 1); C[:, 1] = np.clip(N[:, 2], 0, 1) * .4 * sstep(-.1, .4, pn(V, 1.2, 1385, 3)); return C
    solid(b, fld, (-7 * vox, -.42, -.42), (L + 7 * vox, 4., 3.6), vox, (CLIFF, EARTH, GRASS), lambda c, n: np.select([(c[:, 2] > topz(c[:, 0]) - .30) & (n[:, 2] > .55), qq(c) > .55], [2, 1], 0), lambda V: V[:, 2] + .10, lambda V, N: rough(V, None, .6, 1386), paint, seed=seed); V = verts(b); end_sheets(b, fld, [(0., -1), (L, 1)], (-.42, -.42), (3.98, 3.56), EARTH); r = np.random.default_rng(seed)
    fan = lambda X, Y: -.10 + sum(.34 * dp / .3 * np.clip(1 - np.hypot(X - xr, (Y - .55) * .85) / (.75 + dp), 0, 1) for xr, dp in rl) + .03 * pnoise_xy(X, Y, 8., 20, 1387, 2) - .2 * sstep(-.35, -.75, Y); terrain(b, 0, L, -.8, 1.0, .06, fan, (EARTH, GRAVEL), lambda c, n: pn(c, 1.2, 1388, 2) > .02, lambda V, N, cav, C: np.stack([.3 + 0 * cav, 0 * cav, .4 + .3 * cav, .45 + 0 * cav], 1)); n = 210; k = r.integers(0, 6, n); x = np.clip(np.array(rl)[k, 0] + r.normal(0, .28, n), .1, L - .1); y = r.uniform(-.6, .45, n); pebbles(b, np.c_[x, y, fan(x[:, None], y[:, None])[:, 0]], r.uniform(.015, .065, n), seed, LIME, flat=(.6, .95), wet=.15)
    for q in range(14): s = r.uniform(.12, .42); x = r.uniform(.4, 5.6); y = r.uniform(-.5, .1); rock(b, (x, y, max(0, float(fan(np.array([[x]]), np.array([[y]]))[0, 0]))), (s, s * .8, s * .5), key_seed(seed, q), planes=7, moss=.25, edge=.12)
    H = []
    for x0 in np.arange(0, 6, 1.5): x1 = x0 + 1.5; H.append([p for x in (x0, x1) for p in ((x, .25, -.4), (x, .35, .1), (x, .40 + .50 * topz(x), topz(x)), (x, 4., topz(x)), (x, 4., -.4))])
    return dict(buf=b, clips=tile_clips(0, L), hulls=H, sharp=80., grid=1., module=(6, 0, 0), tiles=(), pivot="low end of the wall (x = 0), z = 0 at the gully floor; face leans back from y = 0.3, land behind to y = 4", connections=[("low end, wall 1.05 m", (0, .5, 0), (-1, 0, 0)), ("high end, wall 3.4 m", (6, .5, 0), (1, 0, 0)), ("top", (3, 4, 2.2), (0, 1, 0))], view=dict(ground_z=-.02, az=-112, target_z=1.4), close=dict(at=(3.4, .8, 1.2), dist=3.2, pitch=8, az=-108), notes="Wall height grows from 1.05 m to 3.4 m along +X. Face 55-63 deg (blocking), rim path along the top rises at about 23 deg. Mirror in X for the opposite gully side.")

def mound(seed):
    b = Buf(); hx, hy = 3., 2.5
    def hz(X, Y):
        w = pnoise_xy(X, Y, 8., 7, 1311, 3); q = np.sqrt((X / 2.65) ** 2 + ((Y + .15 * X * .3) / 2.05) ** 2) + .16 * w; h = .84 * sstep(1.02, .05, q); steep = sstep(.25, .6, q) * sstep(1., .7, q); h = h + steep * .026 * (np.abs(((h + .02 * pnoise_xy(X, Y, 8., 22, 1312, 2)) / .15) % 1 - .5) * -2 + .5) * 2.   # sheep tracks along the contour
        tus = np.maximum(pnoise_xy(X, Y, 8., 34, 1313, 2), 0) * .055 + .010 * pnoise_xy(X, Y, 8., 80, 1314, 2); s = np.hypot((X + .75) / .62, (Y + 1.02) / .36) + .22 * w; h = h + tus * sstep(1.05, .8, q) * (s > 1.) - .15 * sstep(1.05, .75, s) + .05 * np.exp(-((s - 1.12) / .10) ** 2); return h * square_fade(X, Y, hx, hy, .30)
    scr = lambda V: np.hypot((V[:, 0] + .75) / .62, (V[:, 1] + 1.02) / .36) + .22 * pnoise_xy(V[:, 0], V[:, 1], 8., 7, 1311, 3)
    def paint(V, N, cav, C): n = pn(V, .9, 1315, 3); C[:, 1] = np.clip(.45 + .8 * n, 0, .9) * (scr(V) > 1.05); C[:, 0] = np.clip(.25 * (1 - V[:, 2]), 0, 1); C[:, 3] = .5 + .4 * n; return C
    terrain(b, -hx, hx, -hy, hy, .045, hz, (GRASS, EARTH), lambda c, n: scr(c) < 1.02, paint, skirt=.3, soil=EARTH); V = verts(b); V = V[(np.abs(V[:, 0]) < 2.6) & (np.abs(V[:, 1]) < 2.1) & (V[:, 2] > -.05)]; r = np.random.default_rng(seed); big = rock(b, (1.35, -.62, float(hz(np.array([[1.35]]), np.array([[-.62]]))[0, 0]) - .02), (.95, .70, .52), key_seed(seed, "erratic"), LIME, planes=9, edge=.09, bevel=.06, moss=.6, sink=.35)
    for q, (x, y, s) in enumerate(((-.35, -1.15, .16), (-1.0, -1.18, .22), (1.95, -.9, .24), (-1.9, .6, .3), (.4, 1.3, .2))): rock(b, (x, y, float(hz(np.array([[x]]), np.array([[y]]))[0, 0])), (s, s * .8, s * .6), key_seed(seed, q), LIME, planes=9, edge=.08, moss=.4, sink=.4)
    return dict(buf=b, hulls=[support(V[V[:, 0] < .2]), support(V[V[:, 0] > -.2]), support(big)], sharp=60., grid=.5, pivot="centre at ground; all four edges of the 6 x 5 m footprint lie at z = 0 with a 0.3 m skirt", view=dict(ground_z=-.004, az=-112, target_z=.35), close=dict(at=(-.6, -1., .35), dist=2.4, pitch=20, az=-110), notes="Flanks 15-30 deg with small sheep-track steps that are locally steeper; the hulls are smooth. Grass blades are not modelled: scatter the ground-cover batch over the green channel.")

SB_L = 8.
def shingle_bank(seed):
    b = Buf(); r = np.random.default_rng(seed)
    def hz(X, Y): cusp = .28 * np.sin(2 * np.pi * X * 2 / SB_L) + .15 * pnoise_xy(X, Y, SB_L, 6, 1331, 2); y = Y - cusp * sstep(0, .8, Y) * sstep(4., 3.2, Y); crest = .74 + .07 * pnoise_xy(X, 0 * Y, SB_L, 5, 1332, 2); berm = .05 * np.exp(-((y - .95) / .10) ** 2) + .04 * np.exp(-((y - 1.55) / .12) ** 2); up = sstep(-.1, 2.55, y) ** .9; dn = 1 - .985 * sstep(2.45, 3.95, y); return (crest * np.minimum(up, dn) + berm + .022 * pnoise_xy(X, Y, SB_L, 30, 1333, 2)) * sstep(0, .35, Y) * sstep(4., 3.7, Y)
    terrain(b, 0, SB_L, 0, 4., .08, hz, (SHINGLE,), None, lambda V, N, cav, C: np.stack([np.clip(.9 - V[:, 1] * .7, 0, .9), .25 * sstep(3., 4., V[:, 1]) + 0 * cav, .3 + .4 * cav, .5 + 0 * cav], 1), skirt=.25); n = 2500; y = r.beta(1.6, 1.5, n) * 3.75 + .1; x = r.uniform(0, SB_L, n); g = np.interp(y, [0, .8, 1.6, 2.6, 4], [.022, .030, .042, .060, .040]); s = g * np.exp(r.normal(0, .38, n)); s = np.minimum(s, .13); z = hz(x[:, None], y[:, None])[:, 0]; dark = r.random(n) < .24; wet = np.clip(.95 - y * .75, 0, .9)
    pebbles(b, np.c_[x, y, z][~dark], s[~dark], seed, LIME, wet=wet[~dark], grime=.25, per=SB_L); pebbles(b, np.c_[x, y, z][dark], s[dark], seed + 1, BROCK, wet=wet[dark], grime=.25, per=SB_L)
    zz = lambda x, y: float(hz(np.array([[x]]), np.array([[y]]))[0, 0]); P = [(2.7 + 1.9 * t, 2.35 + .35 * math.sin(3 * t) - .2 * t, zz(2.7 + 1.9 * t, 2.35 + .35 * math.sin(3 * t) - .2 * t) + .06 + .10 * t * t) for t in np.linspace(0, 1, 12)]; tube(b, P, np.linspace(.105, .055, 12) * (1 + .12 * np.sin(np.arange(12) * 2.1)), TIMBER, 14, key_seed(seed, "drift"), amp=.012, freq=6, grime=.3); root(b, [np.array(P[7]) + d for d in ((0, 0, 0), (.08, .16, .12), (.20, .30, .20))], .035, .012, 3, 0, 2, 0.)
    H = [[(x, y, z) for x in (a, a + 2) for y, z in ((0, -.2), (0, 0), (1.2, .42), (2.4, .74), (2.9, .66), (4., 0), (4., -.2))] for a in (0, 2, 4, 6)]
    return dict(buf=b, clips=tile_clips(0, SB_L), hulls=H, module=(8, 0, 0), tiles=("x",), sharp=60., grid=1., pivot="start of the run at the seaward toe (x = 0, y = 0, z = 0); landward toe at y = 4, z = 0; crest 0.75 m near y = 2.5", connections=[("start", (0, 2, 0), (-1, 0, 0)), ("end", (8, 2, 0), (1, 0, 0))], view=dict(ground_z=-.004, az=-112, target_z=.3), close=dict(at=(3.6, 1.9, .55), dist=1.9, pitch=24, az=-108), notes="Stones coarsen from the swash line to the storm crest; two beach cusps per module. Mean slope about 13 deg seaward, 21 deg landward; single stones are steeper, so walk on the hulls (complex collision would be bumpy).")

def split_cell(p, r):
    """Break a large clay plate once more with a straight secondary crack."""
    c = poly_centroid(p) + r.uniform(-.05, .05, 2); a = r.uniform(0, 6.283); n = np.array([math.cos(a), math.sin(a)]); return [q for q in (clip_poly(p, n, c @ n), clip_poly(p, -n, -(c @ n))) if q is not None]

def clay_patch(seed):
    b = Buf(); L = 4.; und = lambda X, Y: .012 * pnoise_xy(X, Y, L, 4, 1351, 2, L); terrain(b, -2, 2, -2, 2, .05, lambda X, Y: -.040 + und(X, Y) + .010 * pnoise_xy(X, Y, L, 22, 1352, 2, L), (SILT,), None, lambda V, N, cav, C: np.stack([.95 + 0 * cav, 0 * cav, .75 + 0 * cav, .4 + 0 * cav], 1), skirt=.10)
    for poly, i in periodic_cells(L, .33, 135, relax=2):
        r = np.random.default_rng(key_seed(135, i)); c0 = poly_centroid(poly); cw = (c0 + L / 2) % L - L / 2; parts = [poly - c0]
        if r.random() < .38: parts = split_cell(parts[0], r)
        if len(parts) > 1 and r.random() < .30: parts = split_cell(parts[0], r) + parts[1:]
        wet = float(np.clip(.42 + 1.5 * pnoise_xy(cw[:1], cw[1:], L, 3, 1353, 2, L)[0], .06, .9)); curl = (.040 - .034 * wet) * r.uniform(.55, 1.35); h0 = float(und(cw[:1], cw[1:])[0])
        for k, p in enumerate(parts):
            q = inset_poly(p, r.uniform(.003, .010) * (1 - .3 * wet))
            if q is None or poly_area(q) < .004: continue
            stone(b, q + c0, GROUND, h0 + r.uniform(-.004, .004), .065 + curl, CLAY, key_seed(135, i, k), .032, rr=.0045, dome=-.004, amp=.0035, freq=9, corner=.006, tilt=.022, wob=.05, wet=wet, moss=.10 * (wet > .5), grime=r.uniform(.25, .75), chips=.010); A = b.V[-1]; low = A[:, 2] < h0 - .055; Q = q + c0; e = np.roll(Q, -1, 0) - Q; ln = np.hypot(*e.T); nn = np.stack([-e[:, 1], e[:, 0]], 1) / ln[:, None]; dd = np.abs(((A[:, None, :2] - Q[None]) * nn[None]).sum(-1)); dm = -np.log(np.exp(-dd / .02).sum(1)) * .02; lob = 1 + .7 * noise3(np.c_[A[:, :2] - c0, 0 * A[:, 0] + i] * 5, 1354); A[:, 2] += curl * lob * np.clip(1 - dm / .105, 0, 1) ** 2.2; A[low, 2] = h0 - .065          # drying curls the rim up, unevenly; the sides and the underside stay in the ground, so that no crack looks under a plate
    return dict(buf=b, clips=tile_clips(-2, 2, -2, 2), hulls=[box_hull(-2, 2, -2, 2, -.16, 0)], module=(4, 4, 0), tiles=("x", "y"), sharp=50., grid=1., pivot="centre of the 4 x 4 m tile, z = 0 at the mean plate surface", connections=[("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0)), ("y-", (0, -2, 0), (0, -1, 0)), ("y+", (0, 2, 0), (0, 1, 0))], view=dict(ground_z=-.03, az=-115, eye=1.75, fill=.7), close=dict(at=(-.4, -.6, 0), dist=1.6, pitch=26, az=-115), notes="Tiles with itself on all four sides without rotation. Plate rims curl up to about 4 cm; damp plates (vertex R) lie flatter. Flat to walk on.")

def depression(seed):
    b = Buf(); r = np.random.default_rng(seed); q0 = lambda X, Y: np.sqrt(((X - .1) / 1.45) ** 2 + ((Y + .08) / 1.15) ** 2) + .20 * pnoise_xy(X, Y, 8., 9, 1361, 3)
    def hz(X, Y): q = q0(X, Y); n = pnoise_xy(X, Y, 8., 44, 1362, 3); bowl = -.27 * sstep(1.15, .42, q); rim = .045 * np.exp(-((q - 1.16) / .12) ** 2); stepz = -.028 * sstep(.86, .82, q) - .02 * sstep(.62, .59, q); return (bowl + rim + stepz + n * (.030 * sstep(.8, 1.2, q) + .005)) * square_fade(X, Y, 2., 2., .35)
    qv = lambda V: q0(V[:, 0], V[:, 1])
    def paint(V, N, cav, C): q = qv(V); C[:, 0] = np.clip(.78 - .60 * q + .25 * pn(V, 1.3, 1367, 2), .05, .85); C[:, 1] = np.clip(.25 + .6 * pn(V, 1., 1363, 3), 0, .7) * sstep(.75, 1.1, q) + .22 * sstep(.1, .4, pn(V, 1.8, 1364, 2)) * (q < .75); return C
    terrain(b, -2, 2, -2, 2, .034, hz, (GRASS, SILT, EARTH), lambda c, n: np.select([qv(c) < .80 + .05 * pn(c, 3, 1365, 2), qv(c) < 1.02 + .08 * pn(c, 3, 1366, 2)], [1, 2], 0), paint, skirt=.42, soil=EARTH); zz = lambda x, y: float(hz(np.array([[x]]), np.array([[y]]))[0, 0]); V = verts(b)
    for poly, i in periodic_cells(4., .17, 136, relax=3):
        c = poly_centroid(poly); q = float(q0(c[:1], c[1:])[0])
        if not .66 < q < .86 or np.abs(c).max() > 1.7: continue
        rr = np.random.default_rng(key_seed(136, i)); p = inset_poly(poly, rr.uniform(.006, .014)); 
        if p is None or rr.random() < .12: continue
        stone(b, p, GROUND, zz(*c) + .006, .035, SILT, key_seed(136, i, "p"), .030, rr=.004, dome=-.006, amp=.002, corner=.008, tilt=.03, back=False, wet=.15, grime=.35)
    n = 46; a, d = r.uniform(0, 6.283, n), r.uniform(.35, 1.45, n); x, y = .1 + d * np.cos(a), -.08 + d * .8 * np.sin(a); pebbles(b, np.c_[x, y, hz(x[:, None], y[:, None])[:, 0]], r.uniform(.018, .05, n) * (1 + 1.1 * (r.random(n) > .85)), seed, LIME, wet=.45, sink=.45, grime=.5)
    for q in range(4): a = r.uniform(0, 6.283); x, y = r.uniform(-.8, .8, 2); P = [(x + math.cos(a) * t, y + math.sin(a) * t + .04 * math.sin(6 * t), zz(x + math.cos(a) * t, y + math.sin(a) * t) + .012 + .02 * math.sin(5 * t) ** 2) for t in np.linspace(0, r.uniform(.4, .8), 8)]; tube(b, P, np.linspace(.013, .005, 8), TIMBER, 6, key_seed(seed, "tw", q), amp=.003, wet=.5)
    ring = lambda a0, a1: [(x, y, z) for k in np.linspace(a0, a1, 4) for x, y, z in ((2 * np.clip(1.42 * math.cos(k), -1, 1), 2 * np.clip(1.42 * math.sin(k), -1, 1), 0.), (.1 + 1.2 * math.cos(k), -.08 + .95 * math.sin(k), -.10))]; H = [box_hull(-2, 2, -2, 2, -.42, -.27)] + [[*ring(a, a + math.pi / 4), *[(p[0], p[1], -.40) for p in ring(a, a + math.pi / 4)]] for a in np.arange(8) * math.pi / 4]
    return dict(buf=b, hulls=H, sharp=60., grid=1., pivot="centre of the 4 x 4 m footprint; all edges at z = 0, hollow 0.3 m deep", module=(4, 4, 0), tiles=(), view=dict(ground_z=-.42, az=-115, eye=2.3, fill=.62), close=dict(at=(.1, -.3, -.2), dist=2.0, pitch=30, az=-115), notes="Cut a hole in the landscape or lower it by 0.35 m under the footprint. For standing water put a puddle plane at z = -0.22. Sides about 20 deg, locally up to 40.")

# =====================================================================================
# H. BACKDROP: 0140
# =====================================================================================
def far_ridge(seed):
    b = Buf(); nx = max(40, int(200 * DETAIL)); xs = np.linspace(-200, 200, nx + 1); u = xs / 200; n1 = lambda f, sd, o=3: fbm3(np.c_[xs * f, 0 * xs, 0 * xs] + .37, sd, o)
    ends = sstep(1., .72, np.abs(u)); top = (24 + 15 * n1(.013, 1401) + 7 * n1(.045, 1402) + 13 * np.exp(-((xs + 62) / 48) ** 2) + 8 * np.exp(-((xs - 105) / 30) ** 2) - 9 * np.exp(-((xs - 28) / 22) ** 2)) * ends - 1.5; yc = -12 + 13 * n1(.016, 1403) + 4 * n1(.06, 1404); stack = np.exp(-((xs - 28) / 14) ** 2)
    prof = [(0, -.10, 0), (.5, .02, .3), (1.2, .10, .8), (2.2, .24, 1), (2.6, .26, 1), (3.8, .42, 1), (4.8, .55, 1), (5.6, .57, 1), (6.4, .72, 1), (7.2, .86, .8), (8.6, .93, .5), (11, .97, .3), (15, 1.02, .3), (20, 1.10, .4), (25, 1.16, .4), (30, 1.13, .4), (36, 1.0, .4), (42, .78, .3), (48, .5, .2), (54, .15, 0)]
    R = []
    for k, (dy, f, a) in enumerate(prof): g = fbm3(np.c_[xs * .055, 0 * xs + k * .35, 0 * xs], 1405, 3); gu = np.abs(fbm3(np.c_[xs * .075, 0 * xs + k * .10, 0 * xs + 5], 1406, 2)); y = yc + dy * (.55 + .45 * ends) * (1 + .15 * stack) + a * (5.5 * gu + 2.2 * g) * (1 if k < 11 else .4); z = np.maximum(top, -1.5) * f + a * 1.1 * g * ends - (3. if k == 0 else 0); R.append(np.c_[xs, y, np.where(top < 0, np.minimum(z, -.5), z)])
    P = np.stack(R, 1); m = len(prof); V = P.reshape(-1, 3); I = np.arange(len(V)).reshape(nx + 1, m); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); arc = np.concatenate([np.zeros((nx + 1, 1)), np.cumsum(np.linalg.norm(np.diff(P[..., 1:], axis=1), axis=2), 1)], 1); UV = np.stack([np.repeat(xs, m), arc.ravel()], 1) / TILE_M[RIDGE]; N, _ = vnormals(V, F); C = np.stack([np.clip(.5 - V[:, 2] * .2, 0, .6), np.clip((N[:, 2] - .55) * 1.8, 0, .9), np.clip(.45 - N[:, 2] * .4, 0, 1), np.full(len(V), .4)], 1); b.add(V, F, UV[F], C, RIDGE); r = np.random.default_rng(seed)
    for q, (x, y, h, w) in enumerate(((33, -26, 10, 8.), (43, -33, 5, 6.), (-128, -30, 4.5, 7.))):                    # sea stacks left standing off the headland
        W = rock(b, (x, y, -1.5), (w, w * .8, h * 1.7), key_seed(seed, q), RIDGE, R=rot("z", q * 1.3), planes=9, edge=3.2, bevel=.06, amp=.05, moss=.4, sink=.20)
    return dict(buf=b, hulls=[], sharp=38., grid=10., pivot="centre of the ridge at the waterline (z = 0); seaward cliffs face -Y", module=None, view=dict(az=-92), lod="No Nanite needed; one LOD, cull never, no collision, cast shadow off", notes="Backdrop only: keep it at least 600 m from the player. The 64 m texture tile is deliberate (16 px/m).")

_frame_preview = core.frame_preview
def _framed(*a, **k):
    """orra_core 1.0.2 moves objects without a depsgraph update, so the first preview of a run is framed off-centre."""
    bpy.context.view_layer.update(); return _frame_preview(*a, **k)
core.frame_preview = _framed

if __name__ == "__main__":
    B = Batch("Batch_002", "Terrain and geological formations", __file__, grid=1.); LITE = "Nanite on; fallback error 1.0 is enough at this size"
    B.add(121, "SandstoneCliff", "Layered coastal sandstone cliff module", CAT, cliff_module)
    B.add(122, "BasaltOutcrop", "Fractured basalt outcrop", CAT, basalt)
    B.add(123, "LimestoneBoulder", "Wind-rounded limestone boulder", CAT, boulder)
    B.add(124, "AngularRockCluster", "Small angular rock cluster", CAT, rock_cluster)
    B.add(124, "AngularRock_A", "Small angular rock cluster", CAT, single_rock, role="companion", lod=LITE, dims=(.62, .46, .40))
    B.add(124, "AngularRock_B", "Small angular rock cluster", CAT, single_rock, role="companion", lod=LITE, dims=(.42, .30, .34))
    B.add(124, "AngularRock_C", "Small angular rock cluster", CAT, single_rock, role="companion", lod=LITE, dims=(.46, .36, .13), planes=8)
    B.add(125, "TalusSlope", "Large talus slope scatter kit", CAT, talus)
    B.add(125, "TalusBlock_A", "Large talus slope scatter kit", CAT, single_rock, role="companion", lod=LITE, dims=(1.5, 1.1, .85), mat=CLIFF, planes=7, edge=.12)
    B.add(125, "TalusBlock_B", "Large talus slope scatter kit", CAT, single_rock, role="companion", lod=LITE, dims=(1.35, .95, .38), mat=CLIFF, planes=6, edge=.12)
    B.add(126, "RiverbankBluff", "Riverbank eroded bluff", CAT, bluff)
    B.add(127, "OverhangingLedge", "Overhanging rock ledge", CAT, mended(ledge))
    B.add(128, "CliffCaveMouth", "Weathered cliff cave mouth", CAT, mended(cliff_cave))
    B.add(129, "RockShelter", "Shallow rock shelter", CAT, mended(shelter))
    B.add(130, "HillsideTerrace", "Stepped hillside terrace", CAT, hill_terrace)
    B.add(131, "GrassyMound", "Low grassy mound", CAT, mound)
    B.add(132, "BedrockPavement", "Exposed bedrock slab", CAT, pavement)
    B.add(133, "ShingleBank", "Coastal shingle bank", CAT, shingle_bank)
    B.add(134, "SiltBankRoots", "Silt bank with exposed roots", CAT, silt_bank)
    B.add(135, "CrackedClayTile", "Hexagonal cracked clay patch", CAT, clay_patch)
    B.add(136, "DampDepression", "Damp soil depression", CAT, depression)
    B.add(137, "TidalRockShelf", "Tidal rock shelf", CAT, tidal_shelf)
    B.add(138, "GullyWall", "Gully wall transition module", CAT, gully)
    B.add(139, "TerraceEndTransition", "Terraced slope edge transition", CAT, terrace_end)
    B.add(140, "FarCoastalRidge", "Far-distance coastal ridge silhouette", CAT, far_ridge, lod="No Nanite needed, single LOD")
    import orra_ground_hulls; orra_ground_hulls.wrap(B, {"SandstoneCliff": (48, 0, .10, 1.), "TalusSlope": (40, 20), "GrassyMound": (16, 0), "ShingleBank": (12, 0), "TidalRockShelf": (18, 0), "GullyWall": (20, 0), "TerraceEndTransition": (18, 0)})      # collision fitted to the finished surface
    import cut_caps; cut_caps.wrap(B, ("ShingleBank", "TidalRockShelf", "CrackedClayTile"), sections=("SandstoneCliff", "CliffCaveMouth", "TidalRockShelf", "GullyWall", "HillsideTerrace", "TerraceEndTransition"), settle=("SandstoneCliff", "CliffCaveMouth", "TidalRockShelf", "GullyWall"))
    # 0121: thin bed edges mended later (tame); its collision is still fitted to the surface before
    def cliff_mended(seed, f=next(i for i in B.items if i["desc"] == "SandstoneCliff")["fn"], **k):
        d0 = f(seed, **k); d = mended(f)(seed, **k); fit0 = d0["hull_fn"]
        def hulls(me): m0 = core.to_mesh(me.name, d0["buf"], f"{B.out}/textures", d0.get("clips", ()), d0.get("sharp", 52.)); H = fit0(m0); core.bpy.data.meshes.remove(m0); return H
        d["hull_fn"] = hulls; return d
    next(i for i in B.items if i["desc"] == "SandstoneCliff")["fn"] = cliff_mended
    import orra_core, orra_dock, dock_list
    orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
    B.run()
