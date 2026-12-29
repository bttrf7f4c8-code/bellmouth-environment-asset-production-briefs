#!/usr/bin/env python3
"""ORRA Batch_001 - Roads, pathways and circulation, ORRA-0101 to ORRA-0120 (variant V1, street/path standard).

    python generator.py --previews                                   # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 101,107  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from orra_core import *
from orra_vault import lining

CAT = "Roads, pathways and circulation"
KERB_W, KERB_H = .16, .12          # kerb width, exposed height: shared by every kerb piece and the pavement level

def bed_colour(L, seed):
    def fn(X, Y, Z):
        m = pnoise_xy(X, Y, L, 6, seed, 3, L); return np.stack([.15 + .2 * pnoise_xy(X, Y, L, 4, seed + 1, 2, L), np.clip(.35 + .9 * m, 0, 1), 0 * X + .45, 0 * X + .5], -1)
    return fn

# ------------------------------------------------------------------ 101
def road_undulation(X, Y, L=4.): return .011 * pnoise_xy(X, Y, L, 4, 901, 2, L)

def cobble_road(seed, var=None):
    b = Buf(); L = 4.; field(b, -2, 2, -2, 2, .05, lambda X, Y: -.024 + road_undulation(X, Y) + .007 * pnoise_xy(X, Y, L, 24, 902, 2, L), GRIT, bed_colour(L, 903), skirt=.09)
    for poly, i in periodic_cells(L, .150, 101, relax=1, var_seed=var):
        c = poly_centroid(poly); r = np.random.default_rng(key_seed(101, i)); h = float(road_undulation(*np.array(((c + 2) % 4 - 2))[:, None])[0]) + r.uniform(-.007, .005); q = inset_poly(poly, r.uniform(.003, .007))
        if q is None or poly_area(q) < .002: continue
        w = float(np.clip(.22 - h * 14, 0, 1)); ms = .45 if r.random() < .3 else .12
        stone(b, q, GROUND, h, .085, BASALT if r.random() < .16 else LIME, key_seed(101, i, "s"), .026, rr=r.uniform(.014, .026), dome=r.uniform(.002, .007), amp=.0032, freq=17, corner=.024, tilt=.06, back=False, moss=ms, wet=w)
    return dict(buf=b, clips=tile_clips(-2, 2, -2, 2), hulls=[box_hull(-2, 2, -2, 2, -.15, 0)], module=(4, 4, 0), tiles=("x", "y"), pivot="centre of the 4 x 4 m tile, z = 0 at the mean walking surface",
        connections=[("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0)), ("y-", (0, -2, 0), (0, -1, 0)), ("y+", (0, 2, 0), (0, 1, 0))], view=dict(ground_z=-.05, fill=.66), close=dict(at=(0, 0, 0), dist=1.6),
        notes="Stones cross the tile border and are cut exactly on it, so copies and the A/B layouts interlock on all four sides. Do not rotate a tile next to an unrotated one.")

# ------------------------------------------------------------------ 113
def coping(b, L, y0, y1, z, h, seed, var=0, lo=.5, hi=.8, x0=0., mat=LIME, chips=.012, moss=.4, periodic=True):
    for a, c, _, _, sid in courses(L, [h], lo, hi, seed, var, z, periodic, x0):
        r = np.random.default_rng(sid); block(b, (c - a - r.uniform(.006, .012), y1 - y0, h), ((a + c) / 2, (y0 + y1) / 2 + r.uniform(-.006, .006), z + h / 2 + r.uniform(-.004, .004)), np.eye(3), mat, sid, r=.014, step=.055, amp=.005, chips=chips, moss=moss)

def low_wall(seed, var=0):
    b = Buf(); L = 2.; hs = [.20, .17, .15, .18, .13, .16]; z0 = -.20
    wall_face(b, frame((0, 0, 0), (0, -1, 0)), courses(L, hs, .22, .46, 113, var, z0), depth=.22, moss=.35)
    block(b, (L - .001, .30, .98), (L / 2, .035 + .15, z0 + .49), mat=GRIT, r=.004, step=.5, amp=0, seed=1, grime=.8); coping(b, L, -.045, .40, .79, .09, 1131, var)
    b.paint(lambda V, C: C + np.stack([np.clip(.55 - V[:, 2] * 1.1, 0, .6), np.clip(.35 - V[:, 2], 0, .4), 0 * V[:, 0], 0 * V[:, 0]], 1))
    return dict(buf=b, clips=tile_clips(0, L, cap=True), hulls=[box_hull(0, L, -.03, .40, -.2, .88)], module=(2, 0, 0), tiles=("x",), pivot="start of the run (x = 0), front face line y = 0, z = 0 at the lower grade; retained earth on +Y at z = 0.8",
        connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], view=dict(az=-115), notes="One-sided: the +Y side is plain core meant to be buried. Cut stone ends are capped, so a free end is closed.")

# ------------------------------------------------------------------ 115
def boardwalk(seed):
    b = Buf(); L = 2.; n = 13; p = L / n; r = np.random.default_rng(seed)
    for k in range(n):
        ln = 2.0 + r.uniform(-.03, .015); block(b, (ln, p - r.uniform(.008, .016), .042), (p * (k + .5), r.uniform(-.012, .012), -.021 + r.uniform(-.003, .003)), rot("z", math.pi / 2) @ rot("x", r.uniform(-.012, .012)), TIMBER, key_seed(seed, k), r=.006, step=(.07, .035, .03), amp=.0018, freq=14, chips=.006, bow=.006, grime=.5, moss=.18 if r.random() < .4 else .05)
        for y in (-.72, 0, .72):
            for dx in (-.03, .03): blob(b, (p * (k + .5) + dx + r.uniform(-.004, .004), y + r.uniform(-.008, .008), .0005), (.006, .006, .0025), IRON, key_seed(seed, k, y, dx), 1, amp=.05, grime=.8)
    for y in (-.72, 0, .72): block(b, (L, .09, .17), (L / 2, y, -.042 - .087), mat=TIMBER, seed=key_seed(seed, "j", y), r=.006, step=(.14, .05, .05), amp=.002, grime=.8)
    beam(b, (1., -1.0, -.30), (1., 1.0, -.30), .16, .17, seed=key_seed(seed, "cap"), grime=.8, chips=.01)
    for y in (-.80, .80):
        tube(b, [(1 + .012 * math.sin(z * 2 + y), y, z) for z in np.linspace(-1.5, -.385, 12)], np.linspace(.115, .10, 12), TIMBER, 14, key_seed(seed, "pile", y), amp=.010, freq=5, grime=.8)
        beam(b, (.02, y * 1.19, .125), (1.98, y * 1.19, .125), .09, .09, seed=key_seed(seed, "kick", y), chips=.008, bow=.004); [beam(b, (x, y * 1.19, 0), (x, y * 1.19, .08), .09, .09, seed=key_seed(seed, "kb", x, y)) for x in (.35, 1.65)]
    b.paint(lambda V, C: C + np.stack([sstep(-.55, -1.2, V[:, 2]) * .9, sstep(-.4, -.8, V[:, 2]) * sstep(-1.5, -.9, V[:, 2]) * .6, 0 * V[:, 0], 0 * V[:, 0]], 1))
    return dict(buf=b, hulls=[box_hull(0, L, -1, 1, -.22, 0)] + [box_hull(0, L, y - .05, y + .05, 0, .17) for y in (-.952, .952)], module=(2, 0, 0), tiles=("x",), pivot="start of the run on the centre line, z = 0 at the deck surface; piles reach 1.5 m below", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], view=dict(az=-140, ground_z=-1.3, eye=2.6), notes="Joists butt at x = 0 and x = 2; one pile bent per module.")


# ------------------------------------------------------------------ 102
def slab_layout(L, seed, var=0):
    """Random-coursed flagstones, periodic over L x L; border stones are shared by all variants."""
    r = np.random.default_rng(key_seed(seed, "h")); hs = split_len(L, .26, .46, r); y = -L / 2 + .11; out = []
    for ci, h in enumerate(hs):
        edge = ci in (0, len(hs) - 1)
        for a, c, _, _, sid in courses(L, [h], .34, .78, key_seed(seed, ci), 0 if edge else var, 0, True, -L / 2):
            for oy in (0, -L):
                if y + h + oy > -L / 2 and y + oy < L / 2: out.append((rect(a, c, y + oy, y + h + oy), sid))
        y += h
    return out

def lay_slabs(b, polys, z=0., thick=.07, joint=.012, moss=.35, wet=.05, mat=LIME, zfn=None, clip=None, rr=.010, chips=.012, amp=.0032):
    for p, sid in polys:
        r = np.random.default_rng(sid)
        if clip is not None: p = clip(p)
        if p is None: continue
        p = inset_poly(p, joint / 2 * r.uniform(.6, 1.6))
        if p is None or poly_area(p) < .004: continue
        g = Buf(); stone(g, p, GROUND, 0, thick, mat, sid, .034, rr=rr * r.uniform(.7, 1.4), dome=-.002 * r.random(), amp=amp, freq=7, corner=.014, tilt=.010, wob=.018, chips=chips, back=False, moss=moss * r.uniform(.4, 1.4), wet=wet * r.uniform(0, 2))
        dz = z + r.uniform(-.004, .004)
        b.merge(g.deform(lambda V: V + np.c_[0 * V[:, :2], (0 * V[:, 0] if zfn is None else zfn(V[:, 0], V[:, 1])) + dz]))
    return b

def flag_path(seed, var=0):
    b = Buf(); L = 2.; field(b, -1, 1, -1, 1, .05, lambda X, Y: -.020 + .006 * pnoise_xy(X, Y, L, 12, 911, 2, L), GRIT, bed_colour(L, 912), skirt=.08); lay_slabs(b, slab_layout(L, 102, var))
    return dict(buf=b, clips=tile_clips(-1, 1, -1, 1), hulls=[box_hull(-1, 1, -1, 1, -.12, 0)], module=(2, 2, 0), tiles=("x", "y"), pivot="centre of the 2 x 2 m tile, z = 0 at the walking surface (place at z = +0.12 behind a curb)",
        connections=[("x-", (-1, 0, 0), (-1, 0, 0)), ("x+", (1, 0, 0), (1, 0, 0)), ("y-", (0, -1, 0), (0, -1, 0)), ("y+", (0, 1, 0), (0, 1, 0))], view=dict(ground_z=-.03, fill=.68), close=dict(dist=1.6), notes="Border stones are cut on the tile edge and match on all sides and between A and B.")

def flag_quarter(seed, R=2.):
    b = Buf(); xs = np.linspace(0, R, 21)
    def zf(X, Y): return -.020 + 0 * X
    # polar bed so the arc edge is smooth
    n, m = 25, 21; th = np.linspace(0, math.pi / 2, n); rd = np.linspace(.0, R - .004, m)[1:]; T, D = np.meshgrid(th, rd, indexing="ij"); V = np.vstack([np.stack([D * np.cos(T), D * np.sin(T), 0 * T - .02], -1).reshape(-1, 3), [[0, 0, -.02]]]); I = np.arange(n * (m - 1)).reshape(n, m - 1)
    F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); b.add(V[:-1], F, V[:, :2][F], [.1, .4, .5, .5], GRIT); f = np.stack([0 * I[:-1, 0], I[:-1, 0] + 1, I[1:, 0] + 1], 1); W = np.vstack([V[-1:], V[:-1]]); b.add(W, f, W[:, :2][f], [.1, .4, .5, .5], GRIT)
    def clip(p):
        for a in np.linspace(0, math.pi / 2, 15): p = clip_poly(p, (math.cos(a), math.sin(a)), (R - .006) * math.cos(math.pi / 56)) if p is not None else None
        return p
    lay_slabs(b, [(p + 1., sid) for p, sid in slab_layout(2., 102, 7)], clip=clip)
    return dict(buf=b, clips=tile_clips(x0=0, y0=0), hulls=[[(0, 0, z) for z in (-.12, 0)] + [(R * math.cos(a), R * math.sin(a), z) for a in np.linspace(0, math.pi / 2, 7) for z in (-.12, 0)]], module=None, pivot="arc centre, z = 0 at the walking surface", view=dict(ground_z=-.03, az=60, fill=.68),
        notes="Pavement infill for a street corner built from two ORRA-0107_CurvedCurb_R2Outer pieces (arc radius 2.0 m). Straight edges match the 0102 tile borders in height only, not stone by stone.")

# ------------------------------------------------------------------ 103
def sett_und(X, Y): return -.016 * np.exp(-(((X - 1.25) / .42) ** 2 + ((Y + .55) / .75) ** 2)) - .014 * np.exp(-(((X + 1.30) / .36) ** 2 + ((Y - .95) / .55) ** 2)) + .004 * pnoise_xy(X, Y, 4., 5, 931, 2, 4.)

def setts_crossing(seed):
    b = Buf(); field(b, -2, 2, -2, 2, .05, lambda X, Y: -.020 + sett_und(X, Y), GRIT, lambda X, Y, Z: np.stack([0 * X + .85, .35 + .5 * pnoise_xy(X, Y, 4., 7, 933, 2, 4.), 0 * X + .7, 0 * X + .5], -1), skirt=.09)
    wetness = lambda x, y: float(np.clip(.45 - sett_und(np.array([x]), np.array([y]))[0] * 34, 0, 1))
    def sett_rows(x0, x1, tag):
        n = int(round((x1 - x0) / .112)); w = (x1 - x0) / n
        for k in range(n):
            for a, c, _, _, sid in courses(4., [w], .15, .23, key_seed(103, tag, k), 0, 0, True, -2.):
                r = np.random.default_rng(sid); p = inset_poly(rect(x0 + k * w, x0 + (k + 1) * w, a, c), r.uniform(.0025, .0055)); cx, cy = poly_centroid(p); yy = (cy + 2) % 4 - 2
                stone(b, p, GROUND, float(sett_und(np.array([cx]), np.array([yy]))[0]) + r.uniform(-.004, .004), .08, BASALT, sid, .026, rr=r.uniform(.009, .015), dome=r.uniform(.002, .005), amp=.0022, freq=18, corner=.012, tilt=.03, wob=.03, back=False, wet=wetness(cx, yy), moss=.10)
    def flag_row(x0, x1, lo, hi, tag):
        for a, c, _, _, sid in courses(4., [x1 - x0], lo, hi, key_seed(103, tag), 0, 0, True, -2.):
            r = np.random.default_rng(sid); p = inset_poly(rect(x0, x1, a, c), r.uniform(.003, .006)); cx, cy = poly_centroid(p); yy = (cy + 2) % 4 - 2
            stone(b, p, GROUND, float(sett_und(np.array([cx]), np.array([yy]))[0]) + r.uniform(-.002, .003), .08, LIME, sid, .034, rr=.010, dome=-.002, amp=.0028, freq=8, corner=.012, tilt=.008, wob=.014, back=False, wet=wetness(cx, yy) * .8, moss=.12, chips=.010)
    flag_row(-2, -1.82, .45, .8, "e0"); sett_rows(-1.82, -.80, "a"); flag_row(-.80, -.62, .5, .9, "b0"); [flag_row(-.62 + k * .31, -.31 + k * .31, .42, .75, f"w{k}") for k in range(4)]; flag_row(.62, .80, .5, .9, "b1"); sett_rows(.80, 1.82, "c"); flag_row(1.82, 2, .45, .8, "e1")
    return dict(buf=b, clips=tile_clips(-2, 2, -2, 2), hulls=[box_hull(-2, 2, -2, 2, -.15, 0)], module=(4, 4, 0), tiles=("y",), pivot="centre of the 4 x 4 m tile, z = 0 at the road surface", connections=[("road-", (-2, 0, 0), (-1, 0, 0)), ("road+", (2, 0, 0), (1, 0, 0)), ("walk-", (0, -2, 0), (0, -1, 0)), ("walk+", (0, 2, 0), (0, 1, 0))], view=dict(ground_z=-.03, fill=.66), close=dict(at=(1.2, -.5, 0), dist=1.7),
        notes="Drops into a road run in place of one 0101/0104 tile. Straight stone edging at x = +/-2 m hides the change of paving; the pale flagged strip (x = +/-0.8 m) is the walking line. Two worn hollows match the puddle companion.")

def puddle_sheet(seed):
    b = Buf(); n = 81; xs = np.linspace(-2, 2, n); X, Y = np.meshgrid(xs, xs, indexing="ij"); d = -sett_und(X, Y).ravel(); lvl = .0085; e = d - (lvl - .0015); P = np.stack([X.ravel(), Y.ravel()], 1); vid, V, D, T = {}, [], [], []
    def vert(key, xy, dep):
        if key not in vid: vid[key] = len(V); V.append((xy[0], xy[1], -lvl)); D.append(dep)
        return vid[key]
    for a in range(n - 1):                                                  # cells cut along the waterline, so the edge is a smooth contour and not grid steps
        for c in range(n - 1):
            q = a * n + c
            for tri in ((q, q + n, q + n + 1), (q, q + n + 1, q + 1)):
                if e[list(tri)].max() <= 0: continue
                poly = []
                for u, v in zip(tri, tri[1:] + tri[:1]):
                    if e[u] > 0: poly.append(vert(u, P[u], d[u]))
                    if (e[u] > 0) != (e[v] > 0): lo, hi = min(u, v), max(u, v); t = e[lo] / (e[lo] - e[hi]); poly.append(vert((lo, hi), P[lo] + (P[hi] - P[lo]) * t, lvl - .0015))
                T += [(poly[0], poly[k], poly[k + 1]) for k in range(1, len(poly) - 1)]
    V, T, D = np.array(V), np.array(T), np.array(D); e1, e2 = V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]; ar = e1[:, 0] * e2[:, 1] - e1[:, 1] * e2[:, 0]; T = T[ar > 1e-8]; used, inv = np.unique(T, return_inverse=True); V, D, T = V[used], D[used], inv.reshape(-1, 3); dd = np.clip((D - lvl + .0015) / .0095, 0, 1); b.add(V, T, V[:, :2][T], np.stack([dd, 0 * dd, 0 * dd, 0 * dd + .5], 1), WATER)
    return dict(buf=b, module=None, pivot="same origin as ORRA-0103_WetSettsCrossing", lod="No Nanite (translucent). 1 LOD, cull at about 25 m.", view=dict(az=-125, refs=False, ground_z=-.02), notes="Place at the crossing's exact transform. R = puddle depth 0..1. No collision by design.")

# ------------------------------------------------------------------ 104
def gravel_z(X, Y):
    wv = .06 * pnoise_xy(X, 0 * X, 4., 2, 941, 1); win = 1 - np.clip(np.abs(Y) / 2, 0, 1) ** 6; rut = lambda c: np.exp(-((Y - c - wv) / .17) ** 2)
    return win * (.035 * np.cos(np.pi * Y / 4) - (.040 + .012 * pnoise_xy(X, 0 * X, 4., 5, 942, 2)) * (rut(.74) + rut(-.74)) + .012 * np.exp(-((np.abs(Y - wv) - 1.02) / .10) ** 2) + .010 * pnoise_xy(X, Y, 4., 6, 943, 3, 4.) + .004 * pnoise_xy(X, Y, 4., 26, 944, 2, 4.))

def scatter_pebbles(b, n, L, W, zf, seed, rmin=.008, rmax=.030, mat=LIME, dens=None, sink=.35, basalt=.25, moss=0.):
    """Half-buried loose stones on an x-periodic strip: copies are emitted across the seam and cut by the tile clip."""
    r = np.random.default_rng(seed); k = 0
    while k < n:
        x, y = r.uniform(-L / 2, L / 2), r.uniform(-W / 2, W / 2)
        if dens is not None and r.random() > dens(x, y): continue
        s = rmin + (rmax - rmin) * r.random() ** 2.6; sd = key_seed(seed, k); k += 1; z = float(zf(np.array([x]), np.array([y]))[0]); mt = BASALT if r.random() < basalt else mat; rad = (s * r.uniform(.8, 1.25), s * r.uniform(.7, 1.05), s * r.uniform(.5, .8))
        for ox in (-L, 0, L):
            if abs(x + ox) < L / 2 + s * 1.4: blob(b, (x + ox, y, z + rad[2] * (1 - 2 * sink)), rad, mt, sd, 3 if s > .032 else 2, amp=.16, freq=1.4, flat_bottom=-.45, grime=.95, moss=moss, facet=.26)

def gravel_lane(seed):
    b = Buf(); wet = lambda X, Y: np.exp(-((np.abs(Y) - .74) / .2) ** 2)
    field(b, -2, 2, -2, 2, .04, gravel_z, GRAVEL, lambda X, Y, Z: np.stack([.65 * wet(X, Y) * np.clip(.5 + pnoise_xy(X, Y, 4., 5, 945, 2, 4.), 0, 1), .55 * np.clip(np.exp(-(Y / .32) ** 2) + sstep(1.35, 1.95, np.abs(Y)), 0, 1) * np.clip(.6 + pnoise_xy(X, Y, 4., 9, 946, 2, 4.), 0, 1), .15 + .3 * wet(X, Y), 0 * X + .5], -1), skirt=.10)
    scatter_pebbles(b, 640, 4., 3.9, gravel_z, 104, dens=lambda x, y: .25 + .75 * (1 - math.exp(-((abs(y) - .74) / .22) ** 2)))
    return dict(buf=b, clips=tile_clips(-2, 2, -2, 2), hulls=[box_hull(-2, 2, -2, 2, -.12, .005)], module=(4, 4, 0), tiles=("x",), pivot="centre of the 4 x 4 m tile, z = 0 at both side edges, crown +0.035", connections=[("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0))], view=dict(ground_z=-.05, az=-160, fill=.66), close=dict(at=(0, -.75, 0), dist=1.6), notes="Two cart ruts 1.48 m apart, mossy crown. Side edges run out at z = 0 so it can lie in landscape or against a curb.")

# ------------------------------------------------------------------ 105
def earth_z(X, Y):
    mv = .10 * pnoise_xy(X, 0 * X, 2., 1, 951, 1); win = 1 - np.clip(np.abs(Y), 0, 1) ** 8; t = np.exp(-np.abs((Y - mv) / .42) ** 3)
    return win * (-.045 * t + .022 * np.exp(-((np.abs(Y - mv) - .62) / .14) ** 2) + .012 * pnoise_xy(X, Y, 2., 4, 952, 3, 2.) + .006 * pnoise_xy(X, Y, 2., 13, 953, 2, 2.) - .010 * t * np.clip(pnoise_xy(X, Y, 2., 7, 954, 1, 2.) - .15, 0, 1) * 2)

def earth_path(seed, roots=False):
    b = Buf(); tr = lambda Y: np.exp(-np.abs(Y / .42) ** 3)
    field(b, -1, 1, -1, 1, .025, earth_z, EARTH, lambda X, Y, Z: np.stack([.45 * tr(Y) * np.clip(.4 + 1.2 * pnoise_xy(X, Y, 2., 4, 955, 2, 2.), 0, 1), .75 * sstep(.45, .95, np.abs(Y)) * np.clip(.55 + pnoise_xy(X, Y, 2., 7, 956, 3, 2.), 0, 1), .15 + .2 * tr(Y), 0 * X + .5], -1), skirt=.10)
    scatter_pebbles(b, 150, 2., 1.94, earth_z, 105, .006, .030, dens=lambda x, y: .25 + .75 * min(1, abs(y) / .6), moss=.2)
    if roots:
        r = np.random.default_rng(seed)
        for k, (p0, p1, rad) in enumerate((((-.62, .98, 0), (.35, -.80, 0), .030), ((-.10, .35, 0), (.72, -.10, 0), .018), ((-.45, .72, 0), (-.80, -.35, 0), .016), ((.12, -.35, 0), (-.40, -.92, 0), .013))):
            t = np.linspace(0, 1, 34); p0, p1 = np.array(p0), np.array(p1); P = p0 + (p1 - p0) * t[:, None]; P[:, :2] += np.stack([.10 * np.sin(t * 7 + k) + .03 * np.sin(t * 19 + k), .06 * np.sin(t * 9 + 2 * k)], 1) * np.sin(np.pi * t)[:, None]; P[:, 2] = earth_z(P[:, 0], P[:, 1]) + rad * (.55 + .45 * np.sin(t * 11 + k * 2)) * np.sin(np.pi * np.clip(t * 1.05, 0, 1)) - rad * (.62 + .9 * (1 - np.sin(np.pi * t))); tube(b, P, rad * (1.25 - .75 * t) * (1 + .12 * np.sin(t * 23 + k)), TIMBER, 11, key_seed(seed, k), amp=.007, freq=24, grime=1., moss=.35)
    return dict(buf=b, clips=tile_clips(-1, 1, -1, 1), hulls=[box_hull(-1, 1, -1, 1, -.12, -.02)], module=(2, 2, 0), tiles=("x",), pivot="centre of the 2 x 2 m tile, z = 0 at both side edges", connections=[("x-", (-1, 0, 0), (-1, 0, 0)), ("x+", (1, 0, 0), (1, 0, 0))], view=dict(ground_z=-.13, az=-150, fill=.68), close=dict(dist=1.7, at=(0, 0, 0)), notes="Trodden line 0.85 m wide between soft mossy shoulders. " + ("Surface roots stay inside the tile, so it swaps freely with A." if roots else "Swaps freely with the B_Roots tile."))

# ------------------------------------------------------------------ 106
def moss_pads(b, pts, seed, smin=.02, smax=.075):
    r = np.random.default_rng(seed)
    for k, p in enumerate(pts): s = smin + (smax - smin) * r.random() ** 1.8; blob(b, np.asarray(p) + (0, 0, -.004), (s * r.uniform(.9, 1.7), s * r.uniform(.7, 1.1), s * r.uniform(.28, .5)), MOSS, key_seed(seed, k), 3, amp=.35, freq=1.9, flat_bottom=-.35, grime=.35)

def mossy_steps(seed):
    b = Buf(); r = np.random.default_rng(seed); n, T, H = 5, .40, .16; pads = []
    for i in range(n):
        ws = split_len(2.0, .5, .95, r); y = -1. + r.uniform(-.04, .04); z = (i + 1) * H
        for k, w in enumerate(ws):
            fx = r.uniform(-.015, .02); d = T + .13; block(b, (w - r.uniform(.008, .02), d, H + .07), (i * T + fx + d / 2, y + w / 2, z - (H + .07) / 2 + r.uniform(-.006, .004)), rot("z", math.pi / 2 + r.uniform(-.02, .02)) @ rot("x", r.uniform(-.018, .010)), LIME, key_seed(seed, i, k), r=.020, step=.042, amp=.009, freq=6, chips=.022, moss=r.uniform(.45, .8), wet=.28, grime=.7); y += w
            for _ in range(5): pads.append((i * T + T + r.uniform(-.035, .0), y - w * r.random(), z))
            if k: pads += [(i * T + r.uniform(.05, .35), y - w + r.uniform(-.01, .01), z) for _ in range(3)]
        for sg in (-1, 1): pads += [(i * T + r.uniform(.02, .38), sg * r.uniform(.82, .97), z) for _ in range(4)]
    moss_pads(b, pads, seed)
    for i in range(9):
        for sg in (-1, 1): x = i * .235 + r.uniform(-.05, .05) + .05; s = r.uniform(.11, .19); blob(b, (x, sg * (1.06 + r.uniform(0, .05)), max(.0, x / T * H * .96) + r.uniform(-.04, .05)), (s * 1.2, s * .85, s * .9), LIME, key_seed(seed, "edge", i, sg), 4, amp=.12, freq=1.2, facet=.32, moss=.75, wet=.2)
    prism(b, np.array([(0, -.35), (2., -.35), (2., n * H - .22), (.0, -.10)]), frame((0, -.98, 0), (0, -1, 0)), 1.96, EARTH, 5, grime=.6)
    return dict(buf=b, hulls=[[(x, y, z) for y in (-1.05, 1.05) for x, z in ((-.40, 0), (0, H), (1.6, n * H), (2.0, n * H), (2.0, -.3), (-.40, -.05))]], module=(2, 0, .8), tiles=(), pivot="foot of the flight on the centre line: x = 0 is the first riser, z = 0 lower grade", connections=[("bottom", (0, 0, 0), (-1, 0, 0)), ("top", (2, 0, .8), (1, 0, 0))], view=dict(az=-155, ground_z=-.02), close=dict(at=(.9, 0, .4), az=-160, dist=1.7), notes="5 risers of 0.16 m, treads 0.40 m, clear width 1.9 m. Chain by placing the next pivot at (2.0, 0, 0.8). Collision is one ramp through the nosings that starts 0.40 m before the first riser.")

# ------------------------------------------------------------------ 107 / 108 / 109
def curb_stones(b, lens, seed, x0=0., R=None, topfn=None, mat=LIME):
    """Curb laid along +X: stones fill y -KERB_W..0 (they cover the outer 0.16 m of the road tile), top at +KERB_H."""
    x = x0
    for k, l in enumerate(lens):
        r = np.random.default_rng(key_seed(seed, k)); h = .30; g = Buf(); block(g, (l - r.uniform(.006, .010), KERB_W, h), (x + l / 2, -KERB_W / 2 + r.uniform(-.003, .003), KERB_H - h / 2 + r.uniform(-.003, .003)), mat=mat, seed=key_seed(seed, k, "b"), r=.016, step=(.045, .035, .05), amp=.0035, freq=8, chips=.016, moss=.22, grime=.55, wet=.08)
        if topfn is not None: g.deform(lambda V: np.c_[V[:, :2], V[:, 2] + (topfn(V[:, 0]) - KERB_H) * np.clip((V[:, 2] + .18) / .30, 0, 1)])
        b.merge(g); x += l
    return b.paint(lambda V, C: C + np.stack([.25 * sstep(.05, -.02, V[:, 2]), .35 * sstep(.05, .0, V[:, 2]) * (V[:, 1] < -.1), .3 * sstep(.06, 0, V[:, 2]), 0 * V[:, 0]], 1)) if len(b.V) else b

def curb_straight(seed):
    b = curb_stones(Buf(), split_len(2., .55, .85, np.random.default_rng(seed)), seed)
    return dict(buf=b, hulls=[box_hull(0, 2, -KERB_W, 0, -.18, KERB_H)], module=(2, 0, 0), tiles=("x",), pivot="start of the run, back edge (pavement side) on y = 0, z = 0 road level; road on -Y", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], view=dict(ground_z=0, az=-115), notes="Companion: the catalog lists only curved and corner curbs, but neither is usable without a straight run.")

def curb_curved(seed, R=2., outer=True):
    """45 degree arc. outer: pavement inside the bend (street corner); else pavement outside (turning court)."""
    a = math.pi / 4; Lm = (R + (KERB_W / 2 if outer else -KERB_W / 2)) * a; b = curb_stones(Buf(), split_len(Lm, .38, .62, np.random.default_rng(seed)), seed)
    def bend(V):
        t = V[:, 0] / Lm * a
        if outer: rad = R - V[:, 1]; return np.c_[rad * np.sin(t), R - rad * np.cos(t), V[:, 2]]
        rad = R + V[:, 1]; return np.c_[rad * np.sin(t), -R + rad * np.cos(t), V[:, 2]]
    b.deform(bend); hulls = []
    for k in range(4): t = np.array([k, k, k + 1, k + 1]) / 4 * Lm; y = np.array([-KERB_W, 0, 0, -KERB_W]); hulls.append(np.vstack([bend(np.c_[t, y, 0 * t + z]) for z in (-.18, KERB_H)]))
    e = bend(np.array([[Lm, 0, 0.]]))[0]; dr = (math.cos(a), math.sin(a) * (1 if outer else -1), 0); s = "inside" if outer else "outside"
    return dict(buf=b, hulls=hulls, module=None, pivot=f"start of the arc, back edge on y = 0, tangent along +X, z = 0 road level", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", tuple(np.round(e, 4)), tuple(np.round(dr, 4)))], view=dict(ground_z=0, az=-110),
        notes=f"45 degree arc, back-edge radius {R} m, pavement {s} the bend. Two pieces make 90 degrees: place the second at the 'end' connection turned by {'+' if outer else '-'}45 degrees." + (" The corner is filled by ORRA-0102_FlagPath_QuarterR2." if outer else ""))

def curb_corner(seed):
    b = Buf(); r = np.random.default_rng(seed); curb_stones(b, split_len(1., .42, .6, r), seed); g = curb_stones(Buf(), split_len(1., .42, .6, r), seed + 1).xform(rot("z", math.pi / 2), (1., 0, 0)); b.merge(g)
    # rounded quoin: quarter disc around the pavement corner (1, 0)
    a = np.linspace(-math.pi / 2, 0, 12); p = np.vstack([[[1.004, -.004]], np.c_[1 + KERB_W * np.cos(a), KERB_W * np.sin(a)] + np.array([.004, -.004])]); p = np.vstack([p]); g = Buf(); stone(g, p, (np.array([0, 0, KERB_H]), np.eye(3)), 0, .30, LIME, seed + 5, .016, rr=.016, dome=.001, amp=.003, freq=10, corner=.004, wob=0, chips=.012, moss=.22, grime=.55); b.merge(g)
    q = [(1 + KERB_W * math.cos(t), KERB_W * math.sin(t), z) for t in np.linspace(-math.pi / 2, 0, 5) for z in (-.18, KERB_H)] + [(1, 0, z) for z in (-.18, KERB_H)]
    return dict(buf=b, hulls=[box_hull(0, 1, -KERB_W, 0, -.18, KERB_H), box_hull(1, 1 + KERB_W, 0, 1, -.18, KERB_H), q], module=None, pivot="start of the first leg, back edge on y = 0, z = 0 road level; the pavement corner is at (1, 0)", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 1, 0), (0, 1, 0))], view=dict(ground_z=0, az=-50), notes="Tight 90 degree corner around a square pavement tile, legs 1.0 m, rounded quoin stone of 0.16 m radius.")

def curb_ramp(seed):
    W, D, run, fl = 4., 2., 1.44, 1.2; b = Buf()
    def zf(X, Y):
        s = np.clip(Y / run, 0, 1) * KERB_H; side = np.clip((np.abs(np.asarray(X) - W / 2) - (W / 2 - fl)) / fl, 0, 1); return np.maximum(s, side * KERB_H)
    ramp = lambda X, Y: np.minimum(np.maximum(zf(X, Y), 0), KERB_H)
    field(b, 0, W, 0, D, .10, lambda X, Y: ramp(X, Y) - .020, GRIT, lambda X, Y, Z: np.stack([0 * X + .1, .4 + .5 * pnoise_xy(X, Y, 4., 9, 971, 2), 0 * X + .5, 0 * X + .5], -1), skirt=.10)
    flat, y = [], .46                                             # flags follow the ramp planes: joints on the hinge lines keep each slab flat
    for ci, h in enumerate([.33, .33, .32, .28, .28]):
        for tag, xa, xb in (("l", 0., fl), ("c", fl, W - fl), ("r", W - fl, W)):
            x = xa
            for k, l in enumerate(split_len(xb - xa, .36, .62, np.random.default_rng(key_seed(seed, ci, tag)))): flat.append((rect(x, x + l, y, y + h), key_seed(seed, ci, tag, k))); x += l
        y += h
    for tag, xa, xb in (("l", 0., fl), ("r", W - fl, W)):
        x = xa
        for k, l in enumerate(split_len(xb - xa, .36, .62, np.random.default_rng(key_seed(seed, "f", tag)))): flat.append((rect(x, x + l, .0, .46), key_seed(seed, "f", tag, k))); x += l
    lay_slabs(b, flat, zfn=ramp, moss=.2)
    n = 4; w = (W - 2 * fl) / n                                    # ribbed warning strip at the road edge
    for k in range(n):
        lay_slabs(b, [(rect(fl + k * w, fl + (k + 1) * w, .0, .46), key_seed(seed, "t", k))], zfn=ramp, moss=.05, chips=.006)
        for j in range(7): yy = .05 + j * .06; block(b, (w - .06, .026, .012), (fl + (k + .5) * w, yy, float(ramp(np.array([W / 2]), np.array([yy]))[0]) + .003), rot("x", math.atan(KERB_H / run)), LIME, key_seed(seed, "rib", k, j), r=.005, step=(.06, .02, .02), amp=.0008, chips=.004, grime=.25)
    top = lambda x: np.maximum(.008, np.clip((np.abs(x - W / 2) - (W / 2 - fl)) / fl, 0, 1) * KERB_H)
    b.merge(curb_stones(Buf(), [.6, .6, .8, .8, .6, .6], seed + 9, topfn=top))
    P = lambda x, y: (x, y, float(ramp(np.array([x]), np.array([y]))[0])); lo = lambda pts: pts + [(p[0], p[1], -.12) for p in pts]
    hulls = [lo([P(fl, 0), P(W - fl, 0), P(fl, run), P(W - fl, run)]), lo([(0, 0, KERB_H), (fl, 0, 0), (fl, run, KERB_H), (0, run, KERB_H)]), lo([(W, 0, KERB_H), (W - fl, 0, 0), (W - fl, run, KERB_H), (W, run, KERB_H)]), box_hull(0, W, run, D, -.12, KERB_H), lo([(0, -KERB_W, KERB_H), (0, 0, KERB_H), (fl, -KERB_W, 0), (fl, 0, 0)]), lo([(W, -KERB_W, KERB_H), (W, 0, KERB_H), (W - fl, -KERB_W, 0), (W - fl, 0, 0)]), box_hull(fl, W - fl, -KERB_W, 0, -.12, .008)]
    return dict(buf=b, hulls=hulls, module=(4, 2, 0), tiles=(), pivot="start of the curb run, back edge on y = 0, z = 0 road level", connections=[("curb start", (0, 0, 0), (-1, 0, 0)), ("curb end", (4, 0, 0), (1, 0, 0)), ("pavement", (2, 2, .12), (0, 1, 0)), ("road", (2, -.16, 0), (0, -1, 0))], view=dict(ground_z=0, az=-105), close=dict(at=(2, .3, .02), az=-100, dist=1.7), notes="Ramp 1:12 (0.12 m over 1.44 m), 1.6 m wide, flares 1:10, 0.56 m level strip behind, 8 mm upstand at the road. Replaces 4 m of curb and two 0102 pavement tiles.")

# ------------------------------------------------------------------ 110 / 111
def channel(seed):
    b = Buf(); L = 2.; r = np.random.default_rng(seed); W, LD = .34, .16; dish = lambda y: .070 * np.clip(np.sin(np.pi * np.clip(y / W, 0, 1)), 0, 1) ** .85
    x = 0
    for k, l in enumerate(split_len(L, .44, .6, r)):
        g = Buf(); block(g, (l - .007, W - .004, .18), (x + l / 2, W / 2, -.09), mat=LIME, seed=key_seed(seed, k), r=.010, step=(.04, .022, .06), amp=.0028, freq=9, chips=.010, grime=.5); g.deform(lambda V: np.c_[V[:, :2], V[:, 2] - dish(V[:, 1]) * np.clip((V[:, 2] + .18) / .18, 0, 1)]); b.merge(g); x += l
    x = 0
    for k, l in enumerate(split_len(L, .5, .8, r)): block(b, (l - .008, LD - .006, .16), (x + l / 2, W + LD / 2, -.08 + r.uniform(-.002, .002)), mat=LIME, seed=key_seed(seed, "l", k), r=.010, step=(.05, .04, .06), amp=.003, chips=.010, grime=.45, moss=.3); x += l
    prism(b, rect(0, L, .004, .496), (np.array([0, 0, -.080]), np.eye(3)), .10, GRIT, 7, grime=1., wet=.6)          # bedding, closes the open joints from below
    silt = lambda X, Y: -.0665 + .010 * pnoise_xy(X, Y, 2., 7, 981, 2) - .06 * ((Y - W / 2) / .12) ** 2 * .35
    field(b, 0, L, W / 2 - .085, W / 2 + .085, .025, silt, GRIT, lambda X, Y, Z: np.stack([0 * X + .95, .25 + .5 * pnoise_xy(X, Y, 2., 9, 982, 2), 0 * X + .6, 0 * X + .4], -1))
    b.paint(lambda V, C: C + np.stack([.95 * sstep(-.020, -.058, V[:, 2]) * (V[:, 1] < W) * (V[:, 2] > -.085), .45 * sstep(-.012, -.045, V[:, 2]) * (V[:, 1] < W), .25 * sstep(-.02, -.06, V[:, 2]), 0 * V[:, 0]], 1))
    ys = [0, .06, .12, .22, .28, W]; hulls = [[(x, y, z) for x in (0, L) for y, z in ((a, -.18), (c, -.18), (a, -float(dish(np.array(a)))), (c, -float(dish(np.array(c)))))] for a, c in zip(ys[:-1], ys[1:])] + [box_hull(0, L, W, W + LD, -.18, 0)]
    return dict(buf=b, clips=tile_clips(0, L), hulls=hulls, module=(2, 0, 0), tiles=("x",), pivot="start of the run on the road edge (y = 0), z = 0 road level", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], view=dict(ground_z=-.24, az=-105, fill=.7), close=dict(at=(1, .17, 0), az=-100, dist=1.2), notes="0.5 m wide strip: 0.34 m dish, 70 mm deep, plus a 0.16 m ledge that the curb stands on (put the curb pivot at y = 0.5).")

def drain_grate(seed):
    """Fixed sun on the horizon: concentric arcs and rays, all slots 22-30 mm so a cart wheel or heel cannot drop in."""
    b = Buf(); LX, LY, z = .5, .34, -.012; t = .030; fr = .034
    for y in (fr / 2, LY - fr / 2): beam(b, (.002, y, z - .025), (LX - .002, y, z - .025), fr - .002, .05, IRON, key_seed(seed, "f", y), step=(.05, .02, .02), r=.004, amp=.0008, chips=.002)
    for x in (fr / 2, LX - fr / 2): beam(b, (x, fr - .002, z - .025), (x, LY - fr + .002, z - .025), fr - .002, .05, IRON, key_seed(seed, "g", x), step=(.05, .02, .02), r=.004, amp=.0008, chips=.002)
    cx, cy, zt = LX / 2, fr, z - .005; x0, x1, y1 = fr - .004, LX - fr + .004, LY - fr + .004; k = 0
    def bar(P, w=.016):                                         # flat-topped bar swept along a polyline
        P = np.asarray(P, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.c_[-T[:, 1], T[:, 0]]; prof = [(-w / 2, -t), (w / 2, -t), (w / 2, -.004), (w / 2 - .004, 0), (-w / 2 + .004, 0), (-w / 2, -.004)]
        n, m = len(P), len(prof); V = np.array([[*(P[i] + N[i] * a), zt + c] for i in range(n) for a, c in prof]); i, j = [q.ravel() for q in np.meshgrid(np.arange(n - 1), np.arange(m), indexing="ij")]; F = np.stack([i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j], 1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; c = np.r_[0, np.cumsum([math.dist(prof[q], prof[(q + 1) % m]) for q in range(m)])]
        U = np.stack([np.c_[s[i + (q in (2, 3))], c[j + (q in (1, 2))]] for q in (0, 1, 2, 3)], 1); b.add(V, F, U + np.random.default_rng(key_seed(seed, "bar", k)).random(2), [.15, 0, .35, .5], IRON)
    hub = .052; prev = hub
    for R in (hub, .098, .144, .190, .236, .282):
        a = np.linspace(0, math.pi, 40); P = np.c_[cx + R * np.cos(a), cy + R * np.sin(a)]; ok = (P[:, 0] > x0) & (P[:, 0] < x1) & (P[:, 1] < y1); run = []
        for q, g in zip(P, ok):
            if g: run.append(q)
            elif len(run) > 2: bar(run); k += 1; run = []
            else: run = []
        if len(run) > 2: bar(run); k += 1
    for a in np.linspace(0, math.pi, 13)[1:-1]:
        d = np.array([math.cos(a), math.sin(a)]); e = min((x1 - cx) / abs(d[0]) if abs(d[0]) > 1e-6 else 9, (y1 - cy) / d[1]); s0 = hub if round(a / math.pi * 12) % 2 == 0 else .098; bar([(cx, cy) + d * q for q in np.linspace(s0, e, 5)], .013); k += 1
    p = [(cx + hub * math.cos(a), cy + hub * math.sin(a)) for a in np.linspace(0, math.pi, 14)]; prism(b, np.array(p), (np.array([0, 0, zt + .001]), np.eye(3)), t, IRON, 3, grime=.2)
    block(b, (LX - .01, LY - .01, .01), (LX / 2, LY / 2, -.125), mat=GRIT, seed=9, r=.002, step=.06, amp=.006, freq=16, wet=1., grime=1.)
    for y0 in (.006, LY - .006): beam(b, (.0, y0, -.09), (LX, y0, -.09), .008, .09, IRON, 7, r=.002, step=.2, grime=1., wet=.6)
    for x_ in (.006, LX - .006): beam(b, (x_, 0, -.09), (x_, LY, -.09), .008, .09, IRON, 8, r=.002, step=.2, grime=1., wet=.6)
    return dict(buf=b, hulls=[box_hull(0, LX, 0, LY, -.13, z)], module=(.5, 0, 0), tiles=(), pivot="start corner on the road edge (y = 0), z = 0 road level; grate face 12 mm below", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (.5, 0, 0), (1, 0, 0))], sharp=35., lod="Nanite on or plain mesh with 2 auto LODs; cull at about 40 m", view=dict(ground_z=-.30, az=-100, eye=1.3, refs=False, fill=1.25), close=dict(dist=.75, pitch=55, az=-95), notes="Real through-slots of 22-30 mm. Sits in a 0.5 m gap left in an 0110 channel run; shallow dark sump included, so no hole in the ground is needed.")

# ------------------------------------------------------------------ 112
def tangent_clip(cx, cz, r):
    """Trim a wall stone so it stops behind an arch ring of radius r around (cx, cz)."""
    def fn(p):
        c = poly_centroid(p); d = c - (cx, cz); L = np.hypot(*d)
        if L < r * .55: return None
        n = d / L; return clip_poly(p, -n, -(np.array([cx, cz]) @ n + r))
    return fn

def arch_ring(b, fr, cx, cz, ri, ro, a0, a1, n, depth, seed, proud=.03, **k):
    """Voussoirs on a wall plane between angles a0..a1 (radians, 0 = +u)."""
    for i in range(n):
        t0, t1 = a0 + (a1 - a0) * i / n, a0 + (a1 - a0) * (i + 1) / n; key = i == n // 2; r1 = ro + (.05 if key else 0)
        p = np.array([(cx + ri * math.cos(t0), cz + ri * math.sin(t0)), (cx + r1 * math.cos(t0), cz + r1 * math.sin(t0)), (cx + r1 * math.cos(t1), cz + r1 * math.sin(t1)), (cx + ri * math.cos(t1), cz + ri * math.sin(t1))]); p = inset_poly(p if poly_area(p) > 0 else p[::-1], .005)
        stone(b, p, fr, proud + (.02 if key else 0), depth, LIME, key_seed(seed, "v", i), .030, rr=.014, dome=.006, amp=.004, freq=10, corner=.010, chips=.010, wob=.02, **k)

def barrel(b, cx, cz, ri, y0, y1, seed, ring=.24, na=9, a0=0., a1=math.pi, **k):
    """Vault lining stones, long axis along +Y."""
    for i in range(na):
        t = a0 + (a1 - a0) * (i + .5) / na; w = ri * (a1 - a0) / na; y = y0 - (.15 if i % 2 else 0)
        for j, l in enumerate(split_len(y1 - y0 + .15, .42, .62, np.random.default_rng(key_seed(seed, i)))):
            ya, yb = max(y, y0), min(y + l, y1); y += l
            if yb - ya > .06: R = np.stack([(0, 1, 0), (math.sin(t), 0, -math.cos(t)), (-math.cos(t), 0, -math.sin(t))], 1); R[:, 1] *= np.sign(np.linalg.det(R)); block(b, (yb - ya - .008, w + .012, ring), (cx + (ri + ring / 2) * math.cos(t), (ya + yb) / 2, cz + (ri + ring / 2) * math.sin(t)), R, LIME, key_seed(seed, i, j), r=.012, step=(.07, .05, .12), amp=.005, chips=.010, **k)

def culvert(seed):
    b = Buf(); ri, ro, sp, hw, top = .60, .88, .60, 1.60, 1.80; fr = frame((0, 0, 0), (0, -1, 0)); tc = tangent_clip(0, sp, .74)
    def clip(p):
        c = poly_centroid(p)
        if c[1] < sp and abs(c[0]) < ri + .5: return clip_poly(p, (-np.sign(c[0]), 0), -(ri + .02)) if abs(c[0]) > ri - .1 else None
        return tc(p) if np.hypot(c[0], c[1] - sp) < 1.25 else p
    left = [s for s in courses(2 * hw, [.27, .25, .24, .22, .19, .22, .20, .20, .20], .28, .52, seed, 0, -.16, False, -hw)]
    # courses beside the opening are laid from the jambs outwards so no sliver stones appear
    out = []
    for x0, x1, z0, z1, sid in left:
        if z1 <= sp + .04: continue
        out.append((x0, x1, z0, z1, sid))
    z = -.16
    for ci, h in enumerate([.27, .25, .24]):
        for sg in (-1, 1):
            x = ri
            for k, l in enumerate(split_len(hw - ri, .30, .55, np.random.default_rng(key_seed(seed, "j", ci, sg)))): a, c = sg * x, sg * (x + l); out.append((min(a, c), max(a, c), z, z + h, key_seed(seed, "j", ci, sg, k))); x += l
        z += h
    wall_face(b, fr, out, depth=.30, clip=clip, moss=.45, rr=.020, dome=.014); arch_ring(b, fr, 0, sp, ri, ro, 0, math.pi, 13, .36, seed, moss=.3)
    lining(b, 0, sp, ri, 0, math.pi, .336, 1.995, key_seed(seed, "v"), 9, lo=.42, hi=.62, shift=.15, least=.06, front=(-.021, None, .28), ring=.24, moss=.3, wet=.5, grime=.95)
    for sg in (-1, 1): wall_face(b, frame((sg * ri, 0, 0), (-sg, 0, 0)), [(a if sg < 0 else -c, c if sg < 0 else -a, z0, z1, i) for a, c, z0, z1, i in courses(1.75, [.27, .25, .24], .35, .6, key_seed(seed, "in", sg), 0, -.16, False, .25)], depth=.22, moss=.4, wet=.6)
    for sg in (-1, 1): prism(b, rect(*sorted((sg * (ri + .05), sg * (hw - .03))), -.3, top - .02), frame((0, .04, 0), (0, -1, 0)), .42, GRIT, 3, grime=.9)
    for sg in (-1, 1): prism(b, rect(*sorted((sg * (ri + .056), sg * (ri + .19))), -.29, sp + .03), frame((0, .44, 0), (0, -1, 0)), 1.54, GRIT, 7, grime=.9, wet=.5)      # mortar behind the side walls
    prism(b, rect(-hw + .03, hw - .03, sp + ro - .06, top - .02), frame((0, .05, 0), (0, -1, 0)), .42, GRIT, 4, grime=.9); prism(b, rect(-ri - .25, ri + .25, -.3, sp + ro), frame((0, 2.0, 0), (0, -1, 0)), .05, GRIT, 5, grime=1., wet=.8)
    for sg in (-1, 1):                                                 # splayed wing walls with raking copings
        d = np.array([sg * math.sin(math.radians(35)), -math.cos(math.radians(35)), 0]); O = np.array([sg * (hw - .22), .02, 0.]); nrm = np.array([-sg * d[1], sg * d[0], 0]) * 1.; nrm = -nrm if nrm[0] * sg > 0 else nrm; Lw = 1.7; topz = lambda u: 1.62 - .92 * u / Lw
        fw = frame(O, nrm); us = 1 if fw[1][:, 0] @ d > 0 else -1; sl = .92 / Lw; nn = np.array([us * sl, 1.]) / math.hypot(sl, 1)
        st = [(min(us * a, us * c), max(us * a, us * c), z0, z1, i) for a, c, z0, z1, i in courses(Lw, [.24, .22, .20, .22, .18, .20, .20, .20, .2], .26, .5, key_seed(seed, "w", sg), 0, -.2, False, 0)]
        wall_face(b, fw, st, depth=.24, clip=lambda p: clip_poly(p, nn, 1.62 / math.hypot(sl, 1)), moss=.5, min_area=.008); Pq = np.array([(0, -.3), (us * (Lw - .02), -.3), (us * (Lw - .02), topz(Lw) - .02), (0, 1.60)]); Pq = Pq if poly_area(Pq) > 0 else Pq[::-1]; prism(b, Pq, (O - nrm * .05, fw[1]), .30, GRIT, 6, grime=.9)
        n = 4; a_ = math.hypot(Lw, .92) / n
        for k in range(n): p0, p1 = [O - nrm * .15 + d * (Lw * q) + np.array([0, 0, topz(Lw * q) + .05]) for q in ((k + .01) / n, (k + .99) / n)]; beam(b, p0, p1, .44, .11, LIME, key_seed(seed, "wc", sg, k), r=.014, step=.055, amp=.005, chips=.012, moss=.55)
        block(b, (.46, .50, 1.05), O - nrm * .15 + d * (Lw + .16) + np.array([0, 0, .28]), np.stack([d, np.cross((0, 0, 1), d), (0, 0, 1)], 1), LIME, key_seed(seed, "pier", sg), r=.025, step=.06, amp=.008, chips=.02, moss=.3, wet=.2)
    x = -hw - .05
    for k, l in enumerate(split_len(2 * hw + .1, .6, .9, np.random.default_rng(seed + 9))): block(b, (l - .008, .62, .14), (x + l / 2, .24, top + .07), mat=LIME, seed=key_seed(seed, "cop", k), r=.016, step=.055, amp=.005, chips=.014, moss=.5); x += l
    fl = [(p + (0., .55), i) for p, i in slab_layout(2., 1121)]; bedz = lambda X, Y: -.02 - .05 * np.exp(-(X / .32) ** 2)
    def cf(p): 
        for n_, d_ in (((1, 0), .60), ((-1, 0), .60)): p = clip_poly(p, n_, d_) if p is not None else None
        return p
    lay_slabs(b, [(p + (0, 0.), i) for p, i in fl], z=0, zfn=bedz, clip=cf, wet=.45, moss=.3); field(b, -.64, .64, -.02, 2.0, .10, lambda X, Y: bedz(X, Y) - .022, GRIT, lambda X, Y, Z: np.stack([0 * X + .8, 0 * X + .3, 0 * X + .9, 0 * X + .5], -1))
    r = np.random.default_rng(seed + 4)                               # rough stone apron, spread by the flow
    for k in range(46): y = -r.uniform(.05, 1.75); hw_ = .55 + .62 * -y * .75; x = r.uniform(-hw_, hw_); s = r.uniform(.10, .22); blob(b, (x, y - .35, -.10 - .04 * math.exp(-(x / .3) ** 2) + r.uniform(-.02, .02)), (s * 1.15, s, s * .62), LIME if r.random() < .75 else BASALT, key_seed(seed, "ap", k), 4, amp=.12, facet=.30, wet=.85 * math.exp(-(x / .45) ** 2) + .1, moss=r.uniform(.1, .5), grime=.6)
    field(b, -1.75, 1.75, -2.1, .25, .08, lambda X, Y: -.10 - .06 * np.exp(-(X / .4) ** 2) + .02 * noise3(np.stack([X.ravel() * 3, Y.ravel() * 3, 0 * X.ravel()], 1), 9).reshape(X.shape), GRIT, lambda X, Y, Z: np.stack([.95 * np.exp(-(X / .5) ** 2), .22 + .35 * noise3(np.stack([X.ravel() * 2, Y.ravel() * 2, 0 * X.ravel()], 1), 4).reshape(X.shape), 0 * X + .7, 0 * X + .4], -1), skirt=.45)
    b.paint(lambda V, C: C + np.stack([.5 * sstep(.55, .0, V[:, 2]), .18 * sstep(.6, .0, V[:, 2]), .15 * sstep(.6, 0, V[:, 2]), 0 * V[:, 0]], 1)); b.deform(lambda V: V)
    hulls = [box_hull(-hw, -ri, 0, .45, -.3, 1.94), box_hull(ri, hw, 0, .45, -.3, 1.94), box_hull(-ri, ri, 0, .45, sp + ri, 1.94), box_hull(-ri - .2, -ri, .45, 2, -.3, sp + ro), box_hull(ri, ri + .2, .45, 2, -.3, sp + ro), box_hull(-ri, ri, .45, 2, sp + ri, sp + ro), box_hull(-ri, ri, 1.96, 2.04, -.3, sp + ro), box_hull(-ri, ri, -.1, 2, -.25, -.03), box_hull(-1.7, 1.7, -2.1, 0, -.3, -.09)]
    for sg in (-1, 1): d = np.array([sg * math.sin(math.radians(35)), -math.cos(math.radians(35)), 0]); q = np.array([sg * math.cos(math.radians(35)), math.sin(math.radians(35)), 0]); O = np.array([sg * (hw - .22), 0, 0]); hulls.append([tuple(O + d * u + q * w + np.array([0, 0, z])) for w in (0, .32) for u, zt in ((0, 1.72), (1.95, .72)) for z in (-.3, zt)])
    return dict(buf=b, hulls=hulls, module=None, pivot="centre of the opening at the face of the headwall, z = 0 water invert; channel leaves along -Y", connections=[("stream out", (0, -2.1, -.1), (0, -1, 0)), ("road surface", (0, .24, 1.94), (0, 0, 1))], view=dict(az=-78, ground_z=-.20, fill=.72), close=dict(at=(0, 0, .9), az=-80, pitch=12, dist=2.6),
        notes="Opening 1.2 m wide x 1.2 m high, vault 2.0 m deep with a closed dark back wall (scenery, not a passage). Bank soil goes behind the wing walls; road level is the coping top at 1.94 m.")

# ------------------------------------------------------------------ 114
def terraced_wall(seed):
    b = Buf(); L = 4.; h1, h2, st, th = [.26, .22, .20, .23, .18, .21, .19], [.22, .20, .18, .21, .17, .20], 1.20, .40; z0 = -.25; za = z0 + sum(h1); zb0 = za - .12; zb = zb0 + sum(h2)
    wall_face(b, frame((0, 0, 0), (0, -1, 0)), courses(L, h1, .28, .62, 1141, 0, z0), depth=.24, moss=.45, rr=.022, dome=.018); block(b, (L - .001, .32, za - z0), (L / 2, .20, (z0 + za) / 2), mat=GRIT, seed=1, r=.004, step=.8, amp=0, grime=.9); coping(b, L, -.05, .40, za, .10, 1142, lo=.6, hi=.95, moss=.55)
    wall_face(b, frame((0, st, 0), (0, -1, 0)), courses(L, h2, .24, .52, 1143, 0, zb0), depth=.24, moss=.3); block(b, (L - .001, st + .04 - .35, za - .03 - z0), (L / 2, (st + .04 + .35) / 2, (z0 + za - .03) / 2), mat=EARTH, seed=3, r=.004, step=.8, amp=0, grime=.85); block(b, (L - .001, .32, zb - z0), (L / 2, st + .20, (zb + z0) / 2), mat=GRIT, seed=2, r=.004, step=.8, amp=0, grime=.8); coping(b, L, st - .05, st + .40, zb, .10, 1144, lo=.55, hi=.9, moss=.35)
    soil = lambda X, Y: za + .015 + .045 * pnoise_xy(X, Y, 4., 7, 1145, 3) + .05 * sstep(.75, 1.2, Y); field(b, 0, L, .36, st + .06, .045, soil, EARTH, lambda X, Y, Z: np.stack([.35 + .3 * pnoise_xy(X, Y, 4., 5, 1146, 2), .55 + .6 * pnoise_xy(X, Y, 4., 9, 1147, 3), 0 * X + .3, 0 * X + .5], -1)); g = Buf(); scatter_pebbles(g, 70, 4., .66, lambda x, y: soil(x + 2, y + .76), 1148, .01, .04, moss=.5); b.merge(g.xform(t=(2, .76, 0)))
    for x in (.75, 2.05, 3.35):
        P = [(x, .10, .30), (x, -.055, .285)]; n = 14; a = np.arange(n) * 2 * math.pi / n                              # hollow clay weep pipe
        for rad, flip in ((.050, 1), (.038, 0)):
            V = np.array([[x + rad * math.cos(t), y, z + rad * math.sin(t)] for _, y, z in P for t in a]); i = np.arange(n); j = (i + 1) % n; F = np.stack([i, j, j + n, i + n], 1); F = F if flip else F[:, ::-1]; b.add(V, F, np.stack([V[F][:, :, 1], V[F][:, :, 2]], -1) * 2, [.6, .2, .8, .5], IRON)
        V = np.array([[x + rr_ * math.cos(t), -.055, .285 + rr_ * math.sin(t)] for rr_ in (.038, .050) for t in a]); b.add(V, np.stack([i, i + n, j + n, j], 1), V[np.stack([i, i + n, j + n, j], 1)][:, :, (0, 2)] * 2, [.5, .1, .6, .5], IRON); prism(b, np.array([(x + .04 * math.cos(t), .285 + .04 * math.sin(t)) for t in a]), frame((0, -.02, 0), (0, -1, 0)), .01, GRIT, 1, grime=1., wet=1.)
    def paint(V, C):
        s = np.zeros(len(V))
        for x in (.75, 2.05, 3.35): s += np.exp(-((V[:, 0] - x) / .07) ** 2) * (V[:, 2] < .29) * (V[:, 1] < .05)
        return C + np.stack([np.clip(s * .8 + sstep(.35, -.1, V[:, 2]) * .4, 0, 1), np.clip(s * .35 + sstep(.3, -.05, V[:, 2]) * .3, 0, 1), .3 * s, 0 * s], 1)
    b.paint(paint)
    return dict(buf=b, clips=tile_clips(0, L, cap=True), hulls=[box_hull(0, L, -.04, .40, z0, za + .10), box_hull(0, L, .40, st, z0, za + .02), box_hull(0, L, st - .04, st + .40, z0, zb + .10)], module=(4, 0, 0), tiles=("x",), pivot="start of the run, lower face on y = 0, z = 0 lower grade; retained earth beyond y = 1.6", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0)), ("upper grade", (2, 1.6, round(zb + .1, 3)), (0, 1, 0))], view=dict(az=-115, fill=.72), notes=f"Lower wall {za + .1:.2f} m, 0.8 m planting ledge (soil surface included, plants are not), upper grade at {zb + .1:.2f} m. Three weep pipes with stain masks.")

# ------------------------------------------------------------------ 116
def footbridge(seed):
    b = Buf(); X1, W, PT, rise = 6., 2.0, .30, .55; hw = W / 2 + PT; zd = lambda x: rise * .5 * (1 - np.cos(2 * np.pi * np.clip(np.asarray(x, float), 0, X1) / X1)); dz = lambda x: rise * .5 * math.sin(2 * math.pi * x / X1) * 2 * math.pi / X1
    s, crown = 4., rise - .48; ah = .95; R = (s * s / 4 + ah * ah) / (2 * ah); cz = crown - R; ha = math.asin(s / 2 / R); cx = 3.; spz = crown - ah; bot = -1.7; ring = .30; band = .16
    for sg in (-1, 1):
        fr = frame((0, sg * hw, 0), (0, sg, 0)); us = -1 if sg > 0 else 1; flip = lambda st: [(min(us * a, us * c), max(us * a, us * c), z0, z1, i) for a, c, z0, z1, i in st]
        tc = tangent_clip(us * cx, cz, R + ring * .5)
        def clip(p, us=us, tc=tc):
            c = poly_centroid(p); x = us * c[0]; sl = dz(x); n = np.array([-us * sl, 1.]); p = clip_poly(p, n, float(zd(x)) - band - sl * x * 1. + 0.) if True else p
            if p is None: return None
            c = poly_centroid(p); x = us * c[0]
            if c[1] < spz + .12: 
                if .92 < x < 5.08: return None
                return clip_poly(p, (us, 0), .755) if x < 3 else clip_poly(p, (-us, 0), -5.245)
            return tc(p) if math.hypot(x - cx, c[1] - cz) < R + 1.2 else p
        hs = [.26, .24, .22, .25, .22, .24, .22, .22, .22, .22, .2, .2]; wall_face(b, fr, flip([q for q in courses(X1, hs, .32, .62, key_seed(seed, sg), 0, bot, False)]), depth=.30, clip=clip, moss=.35, rr=.020, dome=.014, min_area=.008)
        g = Buf(); arch_ring(g, fr, us * cx, cz, R, R + ring, math.pi / 2 - ha, math.pi / 2 + ha, 17, .46, key_seed(seed, "r", sg), proud=.035, moss=.25); b.merge(g)
        for x0, x1 in ((0, .95), (5.05, 6.0)): prism(b, (lambda p: p if poly_area(p) > 0 else p[::-1])(np.array([(us * x0, bot), (us * x1, bot), (us * x1, float(zd(min(x1, 5.))) - .09 if x0 == 0 else -.05), (us * x0, -.05 if x0 == 0 else .10)])), (fr[0] - np.array([0, sg * .04, 0]), fr[1]), .30, GRIT, 3, grime=.9)
        n = 24; t = np.linspace(math.pi / 2 + ha, math.pi / 2 - ha, n)                                       # spandrel backing above the ring
        for t0, t1 in zip(t[:-1], t[1:]):
            a_, c_ = [(cx + (R + .12) * math.cos(q), cz + (R + .12) * math.sin(q)) for q in (t0, t1)]; p = np.array([(us * a_[0], a_[1]), (us * c_[0], c_[1]), (us * c_[0], float(zd(c_[0])) - .10), (us * a_[0], float(zd(a_[0])) - .10)]); prism(b, p if poly_area(p) > 0 else p[::-1], (fr[0] - np.array([0, sg * .05, 0]), fr[1]), .2, GRIT, 2, grime=.9)
        shear = lambda V: np.c_[V[:, :2], V[:, 2] + zd(V[:, 0])]
        g = Buf(); yc = sg * (hw - PT / 2)
        x = 0
        for k, l in enumerate(split_len(X1, .6, .9, np.random.default_rng(key_seed(seed, "band", sg)))): block(g, (l - .008, PT + .12, band), (x + l / 2, sg * (hw - PT / 2 + .03), -band / 2 + .012), mat=LIME, seed=key_seed(seed, "band", sg, k), r=.014, step=(.08, .06, .05), amp=.004, chips=.012, moss=.4); x += l
        ph = [.24, .22, .20]
        z = .01
        for ci, h in enumerate(ph):
            x = 0
            for k, l in enumerate(split_len(X1, .34, .66, np.random.default_rng(key_seed(seed, "p", sg, ci)))): q = key_seed(seed, "p", sg, ci, k); rr = np.random.default_rng(q); block(g, (l - .010, PT - .02 + rr.uniform(-.012, .012), h - .009), (x + l / 2, yc + rr.uniform(-.005, .005), z + h / 2), mat=LIME, seed=q, r=.018, step=(.07, .07, .06), amp=.0055, chips=.014, moss=.3, freq=7); x += l
            z += h
        x = -.04
        for k, l in enumerate(split_len(X1 + .08, .6, .95, np.random.default_rng(key_seed(seed, "c", sg)))): block(g, (l - .008, PT + .10, .11), (x + l / 2, yc, z + .055), mat=LIME, seed=key_seed(seed, "c", sg, k), r=.020, step=(.08, .06, .05), amp=.005, chips=.014, moss=.45); x += l
        block(g, (X1 - .012, PT - .10, z + .05), (X1 / 2, yc, z / 2 + .01), mat=GRIT, seed=4, r=.004, step=(.15, .2, .3), amp=0, grime=.9); b.merge(g.deform(shear))
    lining(b, cx, cz, R, math.pi / 2 - ha, math.pi / 2 + ha, -hw + .43, hw - .43, key_seed(seed, "s"), 17, lo=.38, hi=.6, shift=.2, least=.06, front=(-hw - .026, hw + .026, .30), moss=.2, wet=.35, grime=.9)      # soffit
    for x_, d in ((1., 1), (5., -1)): wall_face(b, frame((x_, 0, 0), (d, 0, 0)), [(a, c, z0, z1, i) for a, c, z0, z1, i in courses(2 * hw + .02, [.26, .24, .22, .25], .38, .66, key_seed(seed, "ab", d), 0, bot, False, -hw - .01)], depth=.25, moss=.55, wet=.45); 
    bed = lambda X, Y: zd(X) - .020; field(b, 0, X1, -W / 2 - .02, W / 2 + .02, .06, bed, GRIT, lambda X, Y, Z: np.stack([0 * X + .1, .45 + .5 * pnoise_xy(X, Y, 6., 14, 1161, 2), 0 * X + .5, 0 * X + .5], -1))
    lay = [(p + (x_, 0.), i) for x_ in (1., 3., 5.) for p, i in slab_layout(2., 1162, int(x_))]
    seen = {}; lay = [(p, i) for p, i in lay if seen.setdefault((round(float(p[:, 0].mean()), 3), round(float(p[:, 1].mean()), 3)), i) == i]
    def cl(p):
        for n_, d_ in (((0, 1), W / 2 + .01), ((0, -1), W / 2 + .01)): p = clip_poly(p, n_, d_) if p is not None else None
        return p
    keep, pos = [], set()
    for p, i in lay:
        k = (round(float(p[:, 0].mean()), 2), round(float(p[:, 1].mean()), 2))
        if k not in pos: pos.add(k); keep.append((p, i))
    lay_slabs(b, keep, zfn=lambda x, y: zd(x), clip=cl, moss=.45, thick=.06)
    for x_, d in ((.012, -1), (X1 - .012, 1)): prism(b, rect(-hw + .05, hw - .05, bot, -.03), frame((x_, 0, 0), (d, 0, 0)), .02, GRIT, 8, grime=.9)
    b.paint(lambda V, C: C + np.stack([.6 * sstep(-.9, -1.5, V[:, 2]), .5 * sstep(-.6, -1.4, V[:, 2]), .2 * sstep(-.8, -1.5, V[:, 2]), 0 * V[:, 0]], 1))
    xs = np.linspace(0, X1, 9); hulls = [[(x, y, float(zd(x)) - q) for x in (a, c) for y in (-W / 2, W / 2) for q in (0, .30)] for a, c in zip(xs[:-1], xs[1:])] + [[(x, y, float(zd(x)) + q) for x in (a, c) for y in ys for q in (-.30, .78)] for a, c in zip(xs[:-1], xs[1:]) for ys in ((-hw, -W / 2), (W / 2, hw))] + [box_hull(0, 1, -hw, hw, bot, -.28), box_hull(5, 6, -hw, hw, bot, -.28)]
    return dict(buf=b, clips=tile_clips(0, X1, cap=True), hulls=hulls, module=(6, 0, 0), tiles=(), pivot="start of the span on the centre line, z = 0 path level at both ends", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (6, 0, 0), (1, 0, 0))], view=dict(az=-118, ground_z=-1.55, eye=2.2, fill=.74), close=dict(at=(3, -1.3, .1), az=-95, pitch=8, dist=3.),
        notes=f"Clear deck 2.0 m, parapet 0.77 m, deck rises {rise} m (steepest slope {math.degrees(math.atan(rise * math.pi / X1)):.0f} degrees). Arch opening 4.0 m wide, soffit crown at z = {crown:.2f}, abutments reach z = {bot}. Headroom depends on how deep the water is set.")

# ------------------------------------------------------------------ 117
def rope_deck(seed, span=2.0, sag=0., posts=False):
    b = Buf(); n = int(round(span / .20)); z = lambda x: sag * ((2 * np.asarray(x, float) / span - 1) ** 2 - 1); r = np.random.default_rng(seed); HW, HR = .62, 1.02; hr = lambda x: HR + (.22 * (2 * np.asarray(x, float) / span - 1) ** 2 if posts else 0) + z(x); hyp = lambda x: .68 + 0 * np.asarray(x, float)
    for k in range(n):
        x = (k + .5) * span / n; zz = float(z(x)); sl = math.atan(4 * sag * (2 * x / span - 1) / span) if sag else 0; block(b, (1.24 + r.uniform(-.04, .03), .165 + r.uniform(-.012, .006), .036), (x, r.uniform(-.015, .015), zz - .018 + r.uniform(-.002, .002)), rot("y", -sl) @ rot("z", math.pi / 2 + r.uniform(-.02, .02)) @ rot("x", r.uniform(-.03, .03)), TIMBER, key_seed(seed, k), r=.007, step=(.08, .035, .03), amp=.002, freq=13, chips=.007, bow=.008, moss=.12, grime=.55)
        for y in (-.44, .44):                                            # lashings around plank and foot rope
            for dx in (-.03, .03): a = np.linspace(0, 2 * math.pi, 9, endpoint=False); tube(b, np.stack([x + dx + 0 * a, y + .036 * np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .7, zz - .036 + .046 * np.sin(a)], 1), .0055, ROPE, 5, key_seed(seed, k, y, dx), closed=True)
    xs = np.linspace(0, span, max(5, int(span / .125) + 1))
    for y in (-.44, .44): tube(b, np.stack([xs, 0 * xs + y, z(xs) - .054], 1), .018, ROPE, 10, key_seed(seed, "foot", y), caps=posts)
    for sg in (-1, 1):
        tube(b, np.stack([xs, sg * hyp(xs), hr(xs)], 1), .021, ROPE, 10, key_seed(seed, "hand", sg), caps=posts); tube(b, np.stack([xs, sg * (hyp(xs) - .02), hr(xs) * .5 + z(xs) * .5], 1), .010, ROPE, 7, key_seed(seed, "mid", sg), caps=posts)
        for x in np.arange(span / n, span + .01, 2 * span / n) - span / n * .5:
            zz = float(z(x)); zt = float(hr(x)); tube(b, [(x, sg * .44, zz - .054), (x, sg * .60, zz - .046), (x, sg * .645, zz + .05), (x, sg * .66, (zz + zt) / 2), (x, sg * .68, zt)], .008, ROPE, 6, key_seed(seed, "h", sg, x)); a = np.linspace(0, 2 * math.pi, 8, endpoint=False)
            for q in (-.012, 0, .012): tube(b, np.stack([x + q + 0 * a, sg * .68 + .027 * np.cos(a), zt + .027 * np.sin(a)], 1), .006, ROPE, 5, key_seed(seed, "w", sg, x, q), closed=True)
    hulls = []; m = max(1, int(span / 1.)); e = np.linspace(0, span, m + 1); hulls += [[(x, y, float(z(x)) - q) for x in (a, c) for y in (-.62, .62) for q in (0, .07)] for a, c in zip(e[:-1], e[1:])]
    hulls += [[(x, sg * w, float(z(x)) + q) for x in (a, c) for w in (.64, .72) for q in (0, 1.04)] for sg in (-1, 1) for a, c in zip(e[:-1], e[1:])]
    if posts:
        for x, d in ((-.16, -1), (span + .16, 1)):
            for sg in (-1, 1):
                tube(b, [(x + .006 * math.sin(q * 3), sg * .74, q) for q in np.linspace(-.7, 1.42, 14)], np.linspace(.105, .088, 14), TIMBER, 14, key_seed(seed, "post", x, sg), amp=.008, freq=5, grime=.7, moss=.15); xe = 0 if d < 0 else span; tube(b, [(xe, sg * .68, float(hr(xe))), (x, sg * .72, float(hr(xe)) + .02), (x + d * .55, sg * .80, .45), (x + d * .95, sg * .86, -.12)], .021, ROPE, 9, key_seed(seed, "back", x, sg)); blob(b, (x + d * 1.0, sg * .86, -.05), (.26, .22, .20), LIME, key_seed(seed, "anch", x, sg), 4, amp=.10, facet=.30, moss=.5)
                for q in range(5): a = np.linspace(0, 2 * math.pi, 12, endpoint=False); tube(b, np.stack([x + .104 * np.cos(a), sg * .74 + .104 * np.sin(a), float(hr(xe)) - .03 + q * .026 + .008 * a / 6.28], 1), .013, ROPE, 6, key_seed(seed, "wr", x, sg, q), closed=True)
                hulls.append(box_hull(x - .1, x + .1, sg * .74 - .1, sg * .74 + .1, -.7, 1.42))
            block(b, (1.7, .30, .20), (x + d * .02, 0, -.10), rot("z", math.pi / 2), TIMBER, key_seed(seed, "sill", x), r=.012, step=(.1, .06, .05), amp=.004, chips=.014, moss=.2, grime=.7); hulls.append(box_hull(x - .17, x + .17, -.85, .85, -.2, 0))
    return dict(buf=b, hulls=hulls, module=None if posts else (2, 0, 0), tiles=() if posts else ("x",), pivot="start of the span on the centre line, z = 0 at the plank tops", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (span, 0, 0), (1, 0, 0))], view=dict(az=-128, eye=2.0, ground_z=-.8 if posts else -.35, fill=.78), close=dict(at=(span / 2, .5, 0), dist=1.4),
        notes=(f"Complete {span:.0f} m crossing with {sag} m sag, end posts, sills and stone anchors." if posts else "Straight repeatable 2 m bay for spline meshes or long crossings; bend it with the spline to get sag.") + " Clear width 1.2 m, hand rope at 1.0 m. Static mesh: sway needs a material offset or rig in Unreal.")

# ------------------------------------------------------------------ 118
def bridge_portal(seed):
    b = Buf(); r = np.random.default_rng(seed); D, Y, ZP = 2., 1.65, 3.0; ridge, eave, ye = 4.95, 3.22, 2.30; pitch = math.atan((ridge - eave) / ye); T = lambda *k: dict(seed=key_seed(seed, *k), chips=.012, grime=.55, r=.012, step=(.14, .07, .07), amp=.003)
    n = 13
    for k in range(n): p = D / n; block(b, (3.02 + r.uniform(-.02, .02), p - .012, .06), (p * (k + .5), 0, -.03 + r.uniform(-.003, .003)), rot("z", math.pi / 2), TIMBER, key_seed(seed, "deck", k), r=.007, step=(.10, .04, .04), amp=.002, chips=.007, bow=.006, grime=.65)
    for y in (-1.2, 0, 1.2): block(b, (D, .16, .24), (D / 2, y, -.18), mat=TIMBER, **T("st", y))
    for sg in (-1, 1):
        for x in (.24, 1.76):
            block(b, (.52, .52, .55), (x, sg * Y, .115), mat=LIME, seed=key_seed(seed, "pl", x, sg), r=.022, step=.055, amp=.007, chips=.02, moss=.45, grime=.6); beam(b, (x, sg * Y, .39), (x, sg * Y, ZP + .02), .26, .26, **T("post", x, sg))
            beam(b, (x, sg * (Y - .10), ZP - .74), (x, sg * (Y - 1.02), ZP + .25), .13, .17, **T("kb", x, sg))
        beam(b, (-.30, sg * Y, ZP + .13), (D, sg * Y, ZP + .13), .26, .24, **T("plate", sg)); beam(b, (.37, sg * Y, 1.02), (1.63, sg * Y, 1.02), .12, .14, **T("rail", sg)); beam(b, (.37, sg * Y, .38), (1.63, sg * Y, .38), .12, .14, **T("sole", sg))
        for k in range(8): x = .44 + k * .16; beam(b, (x, sg * (Y + .02), .44), (x, sg * (Y + .02), .97), .135, .028, up=(0, 1, 0), seed=key_seed(seed, "bd", sg, k), r=.005, chips=.006, grime=.6, moss=.15)
    for x in (.24, 1.76): beam(b, (x, -Y - .35, ZP + .34), (x, Y + .35, ZP + .34), .22, .24, **T("tie", x)); beam(b, (x, 0, ZP + .46), (x, 0, ridge - .20), .18, .18, **T("king", x)); [beam(b, (x, sg * .08, ZP + .62), (x, sg * .95, ZP + .62 + .52), .12, .13, **T("strut", x, sg)) for sg in (-1, 1)]
    cs, sn = math.cos(pitch), math.sin(pitch); slope = ye / cs; up = lambda s, sg, off=0.: np.array([sg * (ye - s * cs) + sg * off * sn, eave + s * sn + off * cs])
    for x in (-.24, .24, .75, 1.25, 1.76):
        for sg in (-1, 1): a, c = up(.02, sg, -.09), up(slope - .03, sg, -.09); beam(b, (x + .001 * sg, *a), (x + .001 * sg, *c), .11, .15, **T("raf", x, sg))
    beam(b, (-.42, 0, ridge - .16), (D, 0, ridge - .16), .10, .22, **T("ridge"))
    for sg in (-1, 1):
        R = np.stack([(1, 0, 0), (0, -sg * cs, sn), (0, sg * sn, cs)], 1); R = R if np.linalg.det(R) > 0 else R * np.array([-1, 1, 1])
        for k in range(12): s_ = (k + .5) * slope / 12; c = up(s_, sg, 0.); block(b, (D + .42, slope / 12 - .014, .022), ((D - .42) / 2, *c), R, TIMBER, key_seed(seed, "bat", sg, k), r=.004, step=(.3, .08, .05), amp=.001, grime=.7)
        nr = 16; ex = slope / nr
        for i in range(nr + 0):
            x = -.46 - r.uniform(0, .08)
            while x < D - .01:
                w = min(r.uniform(.10, .19), D - x); e_ = .0015 * (i % 3)                                # the cut ends of rows that lie on each other are never in one plane
                if w > .03:
                    g = min(D - e_, x + w); xa = max(x, -.452 + e_); ln = ex * 1.75; c = up(i * ex - .045 + ln / 2 + r.uniform(-.012, .012), sg, .030 + .006); lift = .075 + r.uniform(-.012, .018); Rl = R @ rot("x", -lift); sr = np.random.default_rng(key_seed(seed, "sh", sg, i, x)); hw_ = max(.01, (g - xa) / 2 - .0035); hl = ln / 2
                    p = np.array([(-hw_, -hl + sr.uniform(-.008, .008)), (sr.uniform(-.4, .4) * hw_, -hl + sr.uniform(-.010, .006)), (hw_, -hl + sr.uniform(-.008, .008)), (hw_, hl), (-hw_, hl)]); prism(b, p, (np.array([(xa + g) / 2, *c]) + Rl[:, 2] * .008, Rl @ rot("x", sr.uniform(-.012, .012)) @ rot("y", sr.uniform(-.02, .02))), .016, TIMBER, key_seed(seed, "shu", sg, i, x), uvang=math.pi / 2, moss=.55 if (sg > 0 and sr.random() < .6) else .12, grime=sr.uniform(.2, .7))
                x += w
    for j, x0 in enumerate(np.arange(-.46, D, .41)): x1 = min(x0 + .43, D); [beam(b, (x0, sg * .075, ridge + .045 + .003 * (j % 2) + .0012 * (sg > 0)), (x1, sg * .075, ridge + .045 + .003 * (j % 2) + .0012 * (sg > 0)), .20, .024, up=(0, sg * sn, cs), seed=key_seed(seed, "cap", sg, x0), r=.004, step=(.1, .06, .05), chips=.006, moss=.2) for sg in (-1, 1)]
    yy = np.arange(-2.02, 2.03, .155)                                     # gable boarding with a shallow arched lower edge and an open sun vent
    for k, y in enumerate(yy[:-1]):
        yc = y + .0775; zt = eave + (ye - abs(yc)) * math.tan(pitch) - .10; zb = ZP + .16 + .20 * (1 - (yc / 2.0) ** 2) * (abs(yc) < 1.6); 
        if abs(yc) < .40: zt = min(zt, 4.12)
        if zt - zb > .12: g = Buf(); beam(g, (.085, yc, zb), (.085, yc, zt), .146, .026, up=(-1, 0, 0), seed=key_seed(seed, "gb", k), r=.004, chips=.008, bow=.004, grime=.5); sl = -math.copysign(math.tan(pitch), yc) if zt > 4.2 or abs(yc) > .4 else 0; b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] + sl * (V[:, 1] - yc) * np.clip((V[:, 2] - zb) / (zt - zb), 0, 1)]))
    for k in range(5): z_ = 4.17 + k * .085; hw_ = min(.40, (eave + ye * math.tan(pitch) - .14 - z_) / math.tan(pitch)); beam(b, (.09, -hw_, z_), (.09, hw_, z_), .07, .014, up=(.6, 0, .8), seed=key_seed(seed, "lv", k), r=.003, grime=.6) if hw_ > .06 else None
    for sg in (-1, 1): a, c = up(-.06, sg, -.02), up(slope + .02, sg, -.02); beam(b, (-.440 - .002 * (sg > 0), *a), (-.440 - .002 * (sg > 0), *c), .035, .21, **{**T("barge", sg), "r": .006})
    b.paint(lambda V, C: C + np.stack([.35 * sstep(.4, -.1, V[:, 2]), .2 * sstep(.6, 0, V[:, 2]), .2 * sstep(.5, 0, V[:, 2]), 0 * V[:, 0]], 1))
    hulls = [box_hull(0, D, -1.52, 1.52, -.30, 0)] + [box_hull(-.02 if x < 1 else 1.5, .5 if x < 1 else 2.02, sg * Y - .26, sg * Y + .26, -.16, ZP + .25) for x in (.24, 1.76) for sg in (-1, 1)] + [box_hull(.4, 1.6, sg * Y - .08, sg * Y + .08, .3, 1.1) for sg in (-1, 1)] + [[(x, *up(s_, sg, o)) for x in (-.46, D) for s_ in (-.04, slope) for o in (-.12, .06)] for sg in (-1, 1)] + [[(x, y, z) for x in (.05, .36) for y, z in ((-1.9, 3.4), (1.9, 3.4), (0, 4.85))]]
    return dict(buf=b, hulls=hulls, module=(2, 0, 0), tiles=(), pivot="front of the deck on the centre line, z = 0 road level; the bridge continues along +X", connections=[("road", (0, 0, 0), (-1, 0, 0)), ("bridge bay", (2, 0, 0), (1, 0, 0))], view=dict(az=-152, eye=1.65, ground_z=-.16, fill=1.0), close=dict(at=(0, 0, 3.6), az=-160, pitch=4, dist=3.4),
        notes="Clear opening 2.78 m wide between the plinths, 3.0 m high. Back end (x = 2.0) is open and square so roof, plates and deck can continue in a later bridge bay module. Shingled roof, louvred gable vent.")

# ------------------------------------------------------------------ 119
def sw_height(X, Y):
    px = 1.9; ang = np.arctan2(Y, -(np.minimum(X, px) - px) + 1e-6); t = np.clip(ang / math.pi + .5, 0, 1); t = np.where(X > px, np.where(Y > 0, 1., 0.), t); t = t * t * (3 - 2 * t)
    base = .16 + .48 * t; leg = np.clip((X - px) / (4 - px), 0, 1); return base + np.where(Y > 0, .16 * leg, -.16 * leg)

def sw_ground(X, Y):
    px = 1.9; k = sstep(-.16, .10, Y); z = np.where(X > px - .35, sw_height(X, -np.maximum(np.abs(Y), .1)) * (1 - k) + sw_height(X, np.maximum(np.abs(Y), .1)) * k, sw_height(X, Y)); d = np.where(X > px, np.abs(np.abs(Y) - 1.0), np.abs(np.hypot(X - px, Y) - 1.0)); out = np.where(X > px, np.abs(Y) > 1, np.hypot(X - px, Y) > 1)
    p = np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], 1); lump = (.030 * fbm3(p * 1.7, 21, 3) + .012 * fbm3(p * 6, 22, 2)).reshape(X.shape); shoulder = sstep(.55, .85, d); return z - .025 * np.exp(-(d / .42) ** 4) + shoulder * out * .07 + lump * (.35 + .65 * shoulder)

def switchback(seed):
    b = Buf(); r = np.random.default_rng(seed); path = lambda X, Y: np.where(X > 1.9, np.abs(np.abs(Y) - 1.0), np.abs(np.hypot(X - 1.9, Y) - 1.0))
    field(b, 0, 4, -2, 2, .04, sw_ground, EARTH, lambda X, Y, Z: np.stack([.15 + .3 * np.exp(-(path(X, Y) / .4) ** 4), .85 * sstep(.45, .9, path(X, Y)) * np.clip(.6 + noise3(np.stack([X.ravel() * 2.2, Y.ravel() * 2.2, 0 * X.ravel()], 1), 5).reshape(X.shape), 0, 1), 0 * X + .25, 0 * X + .5], -1), skirt=1.0)
    zf = lambda x, y: float(sw_ground(np.array([x]), np.array([y]))[0])
    for ci in range(4):                                                    # dry stone face between the two legs
        x = 1.95 + .1 * (ci % 2)
        while x < 3.98:
            l = min(r.uniform(.22, .42), 4 - x); h = .17; lo = zf(x + l / 2, -.35) - .06; top = zf(x + l / 2, .35) + .10
            if l > .08 and lo + ci * h * .98 < top: block(b, (l - .008, r.uniform(.24, .32), h), (x + l / 2, -.12 + ci * .022 + r.uniform(-.015, .015), lo + (ci + .5) * h * .97), rot("z", r.uniform(-.05, .05)) @ rot("x", r.uniform(-.03, .03)), LIME, key_seed(seed, "dw", ci, x), r=.028, step=.045, amp=.010, freq=6, chips=.022, moss=.45, wet=.12)
            x += l
    z = zf(1.62, 0) - .10                                                  # way-marking cairn on the pivot of the turn
    for k, (s, h) in enumerate(((.34, .17), (.29, .15), (.25, .15), (.20, .13), (.15, .11), (.10, .08))): blob(b, (1.68 + r.uniform(-.025, .025), r.uniform(-.03, .03), z + h * .6), (s, s * r.uniform(.78, .95), h * .72), LIME if k != 3 else BASALT, key_seed(seed, "cairn", k), 4, amp=.10, facet=.26, moss=.35 if k < 3 else .12); z += h * 1.06
    for t in (-52, -18, 18, 52):                                           # log risers across the turn
        a = math.radians(180 - t); d = np.array([math.cos(a), math.sin(a)]); p0, p1 = [np.array([1.9, 0]) + d * q for q in (.42, 1.62)]; zz = zf(*(np.array([1.9, 0]) + d * 1.0)) + .035; tn = np.array([-d[1], d[0]])
        tube(b, [(*(p0 + (p1 - p0) * q), zz + .008 * math.sin(q * 5)) for q in np.linspace(0, 1, 12)], np.linspace(.062, .054, 12), TIMBER, 12, key_seed(seed, "log", t), amp=.006, freq=8, moss=.3, grime=.7); [tube(b, [(*(np.array([1.9, 0]) + d * q + tn * .075), zz + e) for e in np.linspace(-.25, .045, 5)], .024, TIMBER, 9, key_seed(seed, "peg", t, q), amp=.003, grime=.8) for q in (.62, 1.42)]
    for k in range(30):                                                    # rough kerb stones holding the outer edge
        u = k / 29; L1, L2 = 2.05, math.pi * 1.72; s_ = u * (2 * L1 + L2)
        if s_ < L1: x, y = 4 - s_, -1.76
        elif s_ < L1 + L2: a = -math.pi / 2 - (s_ - L1) / 1.72; x, y = 1.9 + 1.72 * math.cos(a), 1.72 * math.sin(a)
        else: x, y = 1.95 + (s_ - L1 - L2), 1.76
        s = r.uniform(.10, .20); x = min(max(x + r.uniform(-.04, .04), s * 1.35 + .02), 4 - s * 1.35 - .01); y = float(np.clip(y + r.uniform(-.03, .03), -2 + s, 2 - s)); blob(b, (x, y, zf(x, y) + s * .10), (s * 1.25, s * .9, s * .72), LIME if r.random() < .8 else BASALT, key_seed(seed, "rim", k), 4, amp=.12, facet=.30, moss=.6, wet=.1)
    g = Buf(); scatter_pebbles(g, 170, 3.9, 3.9, lambda x, y: sw_ground(x + 2, y), seed + 3, .007, .032, moss=.2); g2 = Buf(); [g2.add(v, f - f[f >= 0].min() * (f >= 0), u, c, g.mats[int(m[0])]) for v, f, u, c, m in zip(g.V, g.F, g.U, g.C, g.M) if abs(v[:, 0]).max() < 1.97]; b.merge(g2.xform(t=(2, 0, 0)))
    H = lambda x, y: float(sw_height(np.array([x]), np.array([y]))[0]); hulls = [[(x, y, H(x, -1) - q) for x in (1.9, 4.) for y in (-1.95, -.22) for q in (.0, .5)], [(x, y, H(x, 1) - q) for x in (1.9, 4.) for y in (-.05, 1.95) for q in (.0, .7)]]; aa = np.linspace(-math.pi / 2, math.pi / 2, 9)
    for a0, a1 in zip(aa[:-1], aa[1:]): pts = [(1.9 - q * math.cos(a), q * math.sin(a), H(1.9 - math.cos(a) * .9, math.sin(a) * .9) - e) for a in (a0, a1) for q in (.15, 1.88) for e in (0, .5)]; hulls.append(pts)
    hulls.append(box_hull(1.36, 2.0, -.32, .32, .1, 1.35))
    return dict(buf=b, hulls=hulls, module=None, pivot="outer edge of the turn on the axis between the legs, z = 0 at the lower leg", connections=[("lower trail", (4, -1, 0), (1, 0, 0)), ("upper trail", (4, 1, .8), (1, 0, 0))], view=dict(az=-42, eye=2.5, fill=.70, ground_z=-.06), close=dict(at=(1.7, 0, .7), az=-60, pitch=18, dist=2.6), notes="180 degree turn climbing 0.80 m; legs 1.4 m wide, slope 4 to 10 degrees with four log risers. Border has a 1.0 m skirt to sink into landscape; outer lumps are not periodic because it is a one-off piece.")

# ------------------------------------------------------------------ 120
def stair_landing(seed):
    b = Buf(); r = np.random.default_rng(seed); W, CT = 3., .35; hc = W / 2 - CT; RI = .15; TR = .30; xs = [0, .3, .6, .9, 2.8, 3.1, 3.4, 3.7]; X1 = 4.; lvl = lambda i: (i + 1) * RI
    for i, x in enumerate(xs):
        if i == 3: continue
        d = TR + .06 if i < 7 else TR; y = -hc
        for k, w in enumerate(split_len(2 * hc, .95, 1.35, np.random.default_rng(key_seed(seed, "t", i)))):
            g = Buf(); block(g, (w - .006, d + .02, RI + .05), (x + d / 2 - .01, y + w / 2, lvl(i) - (RI + .05) / 2), rot("z", math.pi / 2), LIME, key_seed(seed, "t", i, k), r=.014, step=.05, amp=.0035, freq=7, chips=.014, moss=.18, grime=.5)
            wear = lambda V: np.c_[V[:, :2], V[:, 2] - .012 * np.exp(-(V[:, 1] / .55) ** 2) * sstep(lvl(i) - .06, lvl(i), V[:, 2]) * sstep(x + .22, x, V[:, 0])]; b.merge(g.deform(wear)); y += w
    y = -hc
    for k, w in enumerate(split_len(2 * hc, .7, 1.0, np.random.default_rng(seed + 1))): block(b, (w - .006, .38, RI + .05), (.9 + .18, y + w / 2, .6 - .1), rot("z", math.pi / 2), LIME, key_seed(seed, "nos", k), r=.014, step=.05, amp=.0035, chips=.014, grime=.5); y += w
    def cl(p):
        for n_, d_ in (((1, 0), 2.80), ((-1, 0), -1.275), ((0, 1), hc), ((0, -1), hc)): p = clip_poly(p, n_, d_) if p is not None else None
        return p
    field(b, 1.2, 2.82, -hc, hc, .08, lambda X, Y: 0 * X + .58, GRIT, lambda X, Y, Z: np.stack([0 * X + .1, .4 + .5 * noise3(np.stack([X.ravel() * 4, Y.ravel() * 4, 0 * X.ravel()], 1), 5).reshape(X.shape), 0 * X + .5, 0 * X + .5], -1)); lay_slabs(b, [(p + (2. + ox, oy), i) for ox in (0,) for oy in (0,) for p, i in slab_layout(2., 1201)] + [(p, i) for p, i in [(q + (2., 2.), j) for q, j in slab_layout(2., 1201)] if p[:, 1].min() > .98 and False], z=.6, clip=cl, moss=.25)
    for y0, y1 in ((-hc, -1.), (1., hc)): lay_slabs(b, [(rect(1.275 + k * .508, 1.275 + (k + 1) * .508, y0, y1), key_seed(seed, "ed", y0, k)) for k in range(3)], z=.6, moss=.3)
    prof = [(0, .52), (.9, .97), (2.8, .97), (4., 1.57)]; px, pz = np.array(prof).T; ztop = lambda x: float(np.interp(x, px, pz)); bot = -.25
    for sg in (-1, 1):
        for side, oy in ((sg, sg * W / 2), (-sg, sg * hc)):
            fr = frame((0, oy, 0), (0, side, 0)); us = 1 if side < 0 else -1; hs = [.24, .22, .20, .22, .19, .21, .20, .20, .18]; st = [(min(us * a, us * c), max(us * a, us * c), z0, z1, i) for a, c, z0, z1, i in courses(X1, hs, .28, .56, key_seed(seed, "c", sg, side), 0, bot, False)]
            def clip(p, us=us, inner=side != sg):
                x = us * poly_centroid(p)[0]
                for (xa, za), (xb, zb) in zip(prof[:-1], prof[1:]):
                    if xa - .3 <= x <= xb + .3 or True:
                        sl = (zb - za) / (xb - xa)
                        if xa <= x <= xb: p = clip_poly(p, (-us * sl, 1.), za - sl * xa)
                        if p is None: return None
                if inner and p[:, 1].max() < (lvl(max([i for i, q in enumerate(xs) if q <= x + .01] or [0])) - .22): return None
                return p
            wall_face(b, fr, st, depth=.15, clip=clip, moss=.30, min_area=.006, rr=.016, dome=.010)
        q = np.array([(0.02, bot), (X1 - .02, bot), (X1 - .02, 1.53), (2.8, .94), (.9, .94), (.02, .50)])
        for poly in (np.array([(.02, bot), (.9, bot), (.9, .94), (.02, .50)]), np.array([(.9, bot), (2.8, bot), (2.8, .94), (.9, .94)]), np.array([(2.8, bot), (3.98, bot), (3.98, 1.53), (2.8, .94)])): prism(b, poly, frame((0, sg * (W / 2 - CT / 2) - .135, 0), (0, -1, 0)), .27, GRIT, 3, grime=.9)
        for (xa, za), (xb, zb) in zip(prof[:-1], prof[1:]):
            L = math.hypot(xb - xa, zb - za); m = max(1, round(L / .65)); d = np.array([xb - xa, 0, zb - za]) / L; nn = np.array([-d[2], 0, d[0]])
            for k in range(m): e0, e1 = [np.array([xa, sg * (W / 2 - CT / 2), za]) + d * (L * t) + nn * .045 for t in (k / m + .004, (k + 1) / m - .004)]; beam(b, e0, e1, CT + .09, .10, LIME, key_seed(seed, "cope", sg, xa, k), r=.018, step=.06, amp=.004, chips=.013, moss=.35)
        block(b, (CT + .10, CT + .10, .95), (.0 - .16, sg * (W / 2 - CT / 2), .225), mat=LIME, seed=key_seed(seed, "newel", sg), r=.02, step=.06, amp=.005, chips=.018, moss=.35, wet=.12); block(b, (CT + .18, CT + .18, .10), (-.16, sg * (W / 2 - CT / 2), .745), mat=LIME, seed=key_seed(seed, "ncap", sg), r=.02, step=.05, amp=.004, chips=.016, moss=.4)
    bx0, bx1, by = 1.25, 2.60, hc - .23                                      # resting bench against the +Y cheek wall
    block(b, (bx1 - bx0, .42, .085), ((bx0 + bx1) / 2, by, .6 + .4175), mat=LIME, seed=seed + 31, r=.016, step=.05, amp=.003, chips=.012, grime=.35); [block(b, (.16, .34, .375), (x, by, .6 + .1875), mat=LIME, seed=key_seed(seed, "leg", x), r=.014, step=.05, amp=.004, chips=.012, moss=.2) for x in (bx0 + .20, bx1 - .20)]
    ry = -W / 2 + CT / 2; rz = lambda x: float(np.interp(x, [0, .9, 2.8, 4.], [.92, 1.47, 1.47, 2.07])) + .04; pts = [(-.02, ry, rz(0) - .16), (-.07, ry, rz(0) - .07), (-.02, ry, rz(0))] + [(x, ry, rz(x)) for x in np.r_[np.linspace(.1, .9, 6), np.linspace(1.0, 2.75, 9), np.linspace(2.9, 3.92, 7)]] + [(3.97, ry, rz(4.) - .06)]
    tube(b, pts, .021, IRON, 12, seed + 41, grime=.3)
    for x in (.12, .9, 1.55, 2.2, 2.85, 3.85): tube(b, [(x, ry, ztop(x) + .05), (x, ry, (ztop(x) + rz(x)) / 2), (x, ry, rz(x))], .012, IRON, 8, key_seed(seed, "bal", x), grime=.5); tube(b, [(x, ry, ztop(x) + .08), (x, ry, ztop(x) + .115)], [.034, .024], IRON, 10, key_seed(seed, "ft", x), grime=.6)
    b.paint(lambda V, C: C + np.stack([.25 * sstep(.2, -.1, V[:, 2]), .3 * sstep(.25, -.05, V[:, 2]), .2 * sstep(.2, -.1, V[:, 2]), 0 * V[:, 0]], 1))
    hulls = [[(x, y, z) for y in (-hc, hc) for x, z in ((-.30, 0), (.90, .6), (.9, bot), (-.30, bot))], box_hull(.9, 2.5, -hc, hc, bot, .6), [(x, y, z) for y in (-hc, hc) for x, z in ((2.5, .6), (3.7, 1.2), (4., 1.2), (4., bot), (2.5, bot))], box_hull(bx0, bx1, by - .21, by + .21, .6, 1.06)]
    for sg in (-1, 1): y0, y1 = sorted((sg * hc, sg * W / 2)); hulls += [[(x, y, z) for y in (y0, y1) for x, z in ((xa, bot), (xb, bot), (xa, za + .1), (xb, zb + .1))] for (xa, za), (xb, zb) in zip(prof[:-1], prof[1:])] + [box_hull(-.39, .07, y0 - .04, y1 + .04, bot, .8)]
    return dict(buf=b, clips=tile_clips(x1=X1, cap=True), hulls=hulls, module=(4, 0, 1.2), tiles=(), pivot="foot of the flight on the centre line: x = 0 first riser, z = 0 lower grade", connections=[("bottom", (0, 0, 0), (-1, 0, 0)), ("top", (4, 0, 1.2), (1, 0, 0))], view=dict(az=-150, eye=1.9, fill=.74, ground_z=-.02), close=dict(at=(1.9, .3, .8), az=-150, pitch=22, dist=2.8), notes="Two flights of 4 risers (0.15 x 0.30 m) around a 1.9 m landing with a stone bench; clear width 2.3 m. Walk collision is two ramps and a flat; the lower ramp starts 0.30 m before the first riser.")

import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
def main():
    B = Batch("Batch_001", "Roads, pathways and circulation", __file__); A = "alternate"; C = "companion"
    B.add(101, "CobbleRoad_A", "Uneven cobblestone road tile", CAT, cobble_road); B.add(101, "CobbleRoad_B", "Uneven cobblestone road tile", CAT, cobble_road, role=A, var=2)
    B.add(102, "FlagPath_A", "Flat stone pedestrian path tile", CAT, flag_path); B.add(102, "FlagPath_B", "Flat stone pedestrian path tile", CAT, flag_path, role=A, var=5); B.add(102, "FlagPath_QuarterR2", "Flat stone pedestrian path tile", CAT, flag_quarter, role=C)
    B.add(103, "WetSettsCrossing", "Wet setts street crossing", CAT, setts_crossing); B.add(103, "WetSettsCrossing_Puddles", "Wet setts street crossing", CAT, puddle_sheet, role=C)
    B.add(104, "GravelLane", "Compacted gravel lane tile", CAT, gravel_lane)
    B.add(105, "EarthPath_A", "Packed earth footpath tile", CAT, earth_path); B.add(105, "EarthPath_B_Roots", "Packed earth footpath tile", CAT, earth_path, role=A, roots=True)
    B.add(106, "MossySteps", "Mossy stairs path tile", CAT, mossy_steps)
    B.add(107, "CurvedCurb_R2Outer", "Curved curb segment", CAT, curb_curved, R=2., outer=True); B.add(107, "CurvedCurb_R4Inner", "Curved curb segment", CAT, curb_curved, role=A, R=4., outer=False); B.add(107, "CurbStraight_2m", "Curved curb segment", CAT, curb_straight, role=C)
    B.add(108, "CornerCurb", "Corner curb segment", CAT, curb_corner); B.add(109, "CurbCutRamp", "Curb cut accessibility ramp", CAT, curb_ramp)
    B.add(110, "DrainageChannel", "Roadside drainage channel", CAT, channel); B.add(111, "DrainGrate", "Cast drainage grate", CAT, drain_grate); B.add(112, "CulvertEntrance", "Covered culvert entrance", CAT, culvert)
    B.add(113, "LowRetainingWall_A", "Low retaining wall", CAT, low_wall); B.add(113, "LowRetainingWall_B", "Low retaining wall", CAT, low_wall, role=A, var=3); B.add(114, "TerracedWall", "Tall terraced retaining wall", CAT, terraced_wall)
    B.add(115, "TimberBoardwalk", "Timber boardwalk section", CAT, boardwalk); B.add(116, "StoneFootbridge", "Stone footbridge span", CAT, footbridge)
    B.add(117, "RopeDeck_Bay2m", "Suspended footbridge deck", CAT, rope_deck); B.add(117, "RopeDeck_Span8m", "Suspended footbridge deck", CAT, rope_deck, role=A, span=8., sag=.45, posts=True)
    B.add(118, "CoveredBridgePortal", "Covered bridge entrance", CAT, bridge_portal); B.add(119, "SwitchbackLanding", "Switchback trail landing", CAT, switchback); B.add(120, "StairRestLanding", "Public stair rest landing", CAT, stair_landing)
    import cut_caps; cut_caps.wrap(B, ("CobbleRoad_A", "CobbleRoad_B", "FlagPath_A", "FlagPath_B", "FlagPath_QuarterR2", "WetSettsCrossing", "StoneFootbridge",))
    objs = B.run(); nm = "ORRA-0117_RopeDeck_Span8m"
    if B.a.previews and nm in objs:                                        # stand-in river banks, preview only (not exported, not in the .blend)
        o = objs[nm]; ex = []
        for x0, x1 in ((-4., -.02), (8.02, 12.)): me = bpy.data.meshes.new("bank"); q = np.array(box_hull(x0, x1, -4, 4, -3, -.03)); me = hull_mesh("bank", q); me.materials.append(bpy.data.materials["PV_Grey"]); k = bpy.data.objects.new("bank", me); k.location = o.location; bpy.context.scene.collection.objects.link(k); ex.append(k)
        bpy.context.view_layer.update(); x = o.location[0]; frame_preview([o] + ex, f"{B.out}/previews/{nm}.png", az=-122, eye=2.9, ground_z=-1.6, fill=.62, refs=False, bounds=((x - 1.4, -1.1, -1.), (x + 9.4, 1.1, 1.4)), target_z=.1)
    return objs

if __name__ == "__main__": main()
