"""Shared helpers of Batch_067 (ruins on the open coast, ruins in the wet shade, ruins that people look after).

Builds on orra_ruins.py / orra_remains.py (Batch_017) and stonework.py (Batch_041), so that all ruins of Bellmouth are made of the same stone; trees, roots and ferns use the plant code of Batches 052 and 053.
"""
import math
import numpy as np
import orra_core as core
from stonework import *
from stonework import unit, path
import fragments_carved as FC
from rn_mats import *
import tree_base as TB
import under_base as UB
from tree_base import crown_tree, splinters, bark_shell

A = np.array; Zv = Z

# =====================================================================================
# STONE AND THE SEA
# =====================================================================================
def _hash(I, seed):
    """Four random numbers per lattice cell."""
    x, y, z = (I[:, k].astype(np.int64) for k in range(3)); h = (x * 73856093) ^ (y * 19349663) ^ (z * 83492791) ^ (seed * 2654435761); out = []
    for k in range(4): h = (h ^ (h >> 13)) * 1274126177 & 0x7fffffffffff; out.append(((h >> 7) & 0xfffff) / 1048576.)
    return out
def pits(P, r, seed, s=1.):
    """Distance to round hollows of radius up to r (times s), < 0 inside one; flattened along the beds of the stone."""
    c = A([2.5, 2.5, 2.0]) * r; Q = P / c; I = np.floor(Q).astype(np.int64); best = np.full(len(P), 9.); s = np.broadcast_to(s, (len(P),))
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            for dz in (-1, 0, 1): J = I + A([dx, dy, dz]); h = _hash(J, seed); m = (J + .5 + (np.stack(h[:3], 1) - .5) * .62) * c; best = np.minimum(best, np.linalg.norm((P - m) * [1, 1, 1.25], axis=1) - r * (.42 + .58 * h[3]) * s)
    return best
def pitted(f, r, seed, amt, k=.012):
    """Solid f with salt hollows. amt(P) = 0 .. 1 says how far the hollows have grown at a place."""
    def g(P):
        d = f(P); m = np.abs(d) < 2.2 * r
        if m.any(): s = np.clip(amt(P[m]), 0, 1); d[m] = np.where(s > .05, smax(d[m], -pits(P[m], r, seed, s), k), d[m])
        return d
    return g
def boulder(P, c, r, seed, power=3., bed=.24, rough=.16):
    """Natural block: a rounded box with worn beds."""
    q = (P - A(c, float)) / A(r, float); m = min(r); q = q + .16 * noise3(P * .55 / m, seed + 11)[:, None] * A([1., .8, .5]); d = ((np.abs(q) ** power).sum(1) ** (1 / power) - 1) * m; zz = P[:, 2] + .10 * P[:, 0] + .22 * bed * noise3(P * .7, seed + 3) + .5 * bed * np.sin(P[:, 2] * 1.9 / bed); return d + m * rough * fbm3(P * (1.1 / m) ** .8, seed, 4) + .13 * bed * np.abs(np.sin(zz * math.pi / bed)) ** 9 * np.clip(.35 + 1.3 * noise3(P * 1.3, seed + 5), 0, 1) * sstep(-.3 * m, .1 * m, d + .1 * m)
def rockbed(b, c, r, seed, h=None, cut=-.12, mat=OLD, moss=.25, wet=0., extra=None, power=3., rough=.16, bed=.24, **k):
    """Shelf or boulder of the living rock, open underneath the ground. Returns its solid function."""
    f = lambda P: boulder(P, c, r, seed, power, bed, rough); g = f if extra is None else (lambda P: extra(P, f(P))); lo, hi = A(c, float) - A(r, float) * 1.22, A(c, float) + A(r, float) * 1.22; lo[2] = max(lo[2], cut - .1); carve(b, g, lo, hi, h or max(.02, min(r) * .07), mat=mat, seed=seed, rough=.006, fr=6, moss=moss, wet=wet, cut=cut, **k); return g
def top_of(f, x, y, z0=3., z1=-.5, n=90):
    """Height of the solid f under the points (x, y)."""
    x, y = np.ravel(A(x, float)), np.ravel(A(y, float)); z = np.linspace(z0, z1, n); P = np.stack([np.repeat(x, n), np.repeat(y, n), np.tile(z, len(x))], 1); D = f(P).reshape(len(x), n) < 0; i = np.where(D.any(1), D.argmax(1), n - 1); return z[i]
def seawash(z1, z0=-.3, seed=0, algae=.7):
    """Vertex paint for stones the tide reaches: dark and wet below z1, a green band under it."""
    def fn(V, C): z = V[:, 2] + .07 * noise3(V * 2.1, seed + 77) + .03 * noise3(V * 7, seed + 78); w = sstep(z1 + .10, z1 - .12, z); C = C.copy(); C[:, 0] = np.maximum(C[:, 0], .8 * w); C[:, 1] = np.maximum(C[:, 1] * (1 - .6 * w), algae * w * sstep(z0, z0 + .25, z) * np.clip(.6 + .6 * noise3(V * 5, seed + 79), 0, 1)); C[:, 2] = np.clip(C[:, 2] + .35 * w, 0, 1); return C
    return fn
def on_mesh(b0, n, seed, keep=lambda P, N: np.ones(len(P), bool)):
    """n points with normals on the faces of a buffer that pass keep(P, N)."""
    V, F = np.concatenate(b0.V), np.concatenate(b0.F); T = np.where(F >= 0, F, F[:, :1]); q = V[T[:, :3]]; N = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); a = np.linalg.norm(N, axis=1); k = a > 1e-10; P, N, a = V[T].mean(1)[k], N[k] / a[k, None], a[k]; m = keep(P, N); P, N, a = P[m], N[m], a[m]; g = np.random.default_rng(seed)
    if not len(P): return P, N
    i = g.choice(len(P), n, p=a / a.sum()); return P[i] + g.normal(0, .004, (n, 3)), N[i]
def tidelife(b, part, seed, z1, shells=260, weeds_=40, L=.22, r=.011):
    """Barnacles and hanging weed on the steep faces of `part` below z1."""
    g = np.random.default_rng(seed); P, N = on_mesh(part, max(shells // 5, 1), seed, lambda P, N: (P[:, 2] < z1) & (P[:, 2] > -.05) & (N[:, 2] < .75))
    if len(P): k = g.integers(3, 9, len(P)); Q, M = np.repeat(P, k, 0), np.repeat(N, k, 0); d = g.normal(0, .026, Q.shape); d -= M * (d * M).sum(1)[:, None]; barnacles(b, Q + d, M, seed + 1, r)
    P, N = on_mesh(part, weeds_, seed + 2, lambda P, N: (P[:, 2] < z1 - .06) & (P[:, 2] > .10) & (N[:, 2] < .55) & (N[:, 2] > -.4))
    if len(P): Q, M = np.repeat(P, 5, 0), np.repeat(N, 5, 0); Q = Q + g.normal(0, .020, Q.shape) * (1 - np.abs(M)); fronds(b, Q, nrm(M * [1, 1, .2]), np.minimum(L, np.maximum(Q[:, 2] - .01, .03)), .024, seed + 3)
    return b
def groundpatch(b, R, h, mat, seed, squash=1., nr=22, na=72, wet=0., moss=.0, wob=.10, dive=.07, grime=.35):
    """Low mound or drift, h(x, y) high, with an uneven rim that dips below z = 0. Returns h as a plain function."""
    g = lambda x, y: float(np.ravel(h(A([float(x)]), A([float(y)])))[0]); UB.polar_patch(b, lambda x, y, Q: h(np.ravel(x), np.ravel(y)).reshape(np.shape(x)), R, seed, mat, na, nr, 1 / core.TILE_M[mat], (wet, moss, grime, .5), squash, wob, dive); return g
def pebbles(b, seed, P, r=(.02, .06), mat=OLD, z=lambda x, y: 0., wet=0., moss=.05):
    """Water-worn stones, sunk by a third."""
    g = np.random.default_rng(seed)
    for i, p in enumerate(P): s = g.uniform(*r); blob(b, (p[0], p[1], z(p[0], p[1]) + s * .18), (s, s * g.uniform(.62, .9), s * g.uniform(.38, .6)), mat, key_seed(seed, i), 2, .10, 1.4, wet=wet, moss=moss, grime=.4)
    return b
def ringpts(seed, n, r0, r1, c=(0, 0), k=(1., 1.), arc=(0, 360)): g = np.random.default_rng(seed); a, r = np.radians(g.uniform(*arc, n)), np.sqrt(g.uniform(r0 ** 2, r1 ** 2, n)); return np.stack([c[0] + k[0] * r * np.cos(a), c[1] + k[1] * r * np.sin(a)], 1)

def flat3(P, z=0.): return [(float(p[0]), float(p[1]), z) for p in P]

# =====================================================================================
# WHAT GROWS
# =====================================================================================
def wallplace(y=0., out=-1, x0=0.):
    """Place function of a plane wall facing -Y (out = -1) or +Y: (u, v) -> points and normals."""
    return lambda u, v: (np.stack([x0 + np.ravel(u), 0 * np.ravel(u) + y, np.ravel(v)], 1), np.tile([0., float(out), 0.], (np.size(u), 1)))
def sideplace(x=0., out=1): return lambda u, v: (np.stack([0 * np.ravel(u) + x, np.ravel(u), np.ravel(v)], 1), np.tile([float(out), 0., 0.], (np.size(u), 1)))
def roundplace(R, out=1.): return lambda u, v: (np.stack([R * np.cos(np.ravel(u) / R), R * np.sin(np.ravel(u) / R), np.ravel(v)], 1), out * np.stack([np.cos(np.ravel(u) / R), np.sin(np.ravel(u) / R), 0 * np.ravel(u)], 1))
def climber(b, seed, place, u0, u1, v0, v1, stems=5, n=260, size=(.05, .095), cells=("ivy", "creeper"), r=.012, keep=None, fan=.5, dense=1.6, mat=BARK_OAK, hang=.8, off=(.012, .05)):
    """Climber on a surface. Stems start at the height v0 between u0 and u1 and wander to about v1 (which may lie lower: then it hangs); leaves grow denser towards the tips. keep(u, v) = where leaves may be."""
    g = np.random.default_rng(seed); U, W = [], []; sgn = 1 if v1 > v0 else -1; H = abs(v1 - v0)
    for k in range(stems):
        us = u0 + (u1 - u0) * (k + g.uniform(.2, .8)) / stems; m = 14; t = np.linspace(0, 1, m); h = H * g.uniform(.72, 1.02); u = us + fan * H * .35 * (np.cumsum(g.normal(0, .30, m)) * t ** .7 / 1.6 + g.uniform(-.5, .5) * t); v = v0 + sgn * h * t; lines = [(u, v, r * g.uniform(.7, 1.15), r * .22)]
        for q in range(4): i = int(g.integers(3, m - 2)); s = g.choice((-1, 1)); l = H * g.uniform(.16, .34); tt = np.linspace(0, 1, 6); lines.append((u[i] + s * l * tt * fan * 1.6, v[i] + sgn * l * .8 * tt ** 1.4, r * .42, r * .15))
        for j, (a, c, r0, r1) in enumerate(lines):
            if keep is not None: ok = keep(a, c); e = len(a) if ok.all() else int(np.argmin(ok)); a, c = a[:e], c[:e]
            if len(a) < 3: continue
            P, N = place(a, c); limb(b, P + N * (r0 * .7), np.linspace(r0, r1, len(a)), mat, key_seed(seed, k, j), seg=5, k_sp=6, sp=(.05, .16), grime=.5, moss=.25, tip="point"); x = g.random(26) ** (1 / dense); U.append(np.interp(x, np.linspace(0, 1, len(a)), a)); W.append(np.interp(x, np.linspace(0, 1, len(c)), c))
    U, W = np.concatenate(U), np.concatenate(W); i = g.integers(0, len(U), n * 2); u, v = U[i] + g.normal(0, .075, n * 2), W[i] + g.normal(0, .075, n * 2)
    if keep is not None: m = keep(u, v); u, v = u[m], v[m]
    P, N = place(u[:n], v[:n]); UB.ivy_leaves(b, seed + 5, P, N, g, size, 0., hang, off, cells, .3); return b
def ferns(b, seed, spots, L=(.26, .46), n=(5, 8), cell="fern", lean=None):
    """Fern plants. spots = (x, y, z); lean = direction the fronds turn to (away from a wall)."""
    g = np.random.default_rng(seed)
    for i, p in enumerate(spots):
        k = int(g.integers(*n)); a0 = g.uniform(0, 6.28); ld = g.uniform(*L)
        for j in range(k): a = a0 + j * 6.283 / k + g.normal(0, .2) if lean is None else math.atan2(lean[1], lean[0]) + (j - (k - 1) / 2) * 2.4 / k + g.normal(0, .15); l = ld * g.uniform(.72, 1.08); UB.frond(b, A(p, float) - Z * .01, a, g.uniform(.12, .50), g.uniform(.8, 1.35), l, l * .24, key_seed(seed, i, j), 15, cell, phase=g.random(), r=.0028)
    return b
def seat(b, P, near_=.03):
    """Moves points that hover over the stones down on to them. Points within near_ of a face stay; points with nothing under them are left out."""
    V, F, _, _, M = b.arrays(); F = F[~np.isin(M, [i for i, m in enumerate(b.mats) if "Foliage" in m or "Bark" in m])]; F = np.vstack([F[:, :3], F[F[:, 3] >= 0][:, [0, 2, 3]]]); T = V[F]; lo, hi = T.min(1), T.max(1); out = []      # leaves and stems carry no moss
    for p in A([tuple(p) for p in P], float):
        t = T[((lo - near_ <= p) & (hi + near_ >= p)).all(1)]; d = 9.
        if len(t):
            n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); n = n / np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]; e = ((p - t[:, 0]) * n).sum(1); q = p - n * e[:, None]; inside = np.all([(np.cross(t[:, (i + 1) % 3] - t[:, i], q - t[:, i]) * n).sum(1) >= 0 for i in range(3)], 0); L = [np.abs(e[inside]).min()] if inside.any() else []
            for i in range(3): a, w = t[:, i], t[:, (i + 1) % 3] - t[:, i]; k = np.clip(((p - a) * w).sum(1) / np.maximum((w * w).sum(1), 1e-12), 0, 1); L.append(np.linalg.norm(p - a - w * k[:, None], axis=1).min())
            d = min(L)
        if d < near_: out.append(tuple(p)); continue
        t = T[(lo[:, 0] <= p[0]) & (hi[:, 0] >= p[0]) & (lo[:, 1] <= p[1]) & (hi[:, 1] >= p[1])]; a, u, v = t[:, 0], t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]; d = u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]; ok = np.abs(d) > 1e-12; a, u, v, d = a[ok], u[ok], v[ok], d[ok]; w = p[:2] - a[:, :2]; s = (w[:, 0] * v[:, 1] - w[:, 1] * v[:, 0]) / d; q = (u[:, 0] * w[:, 1] - u[:, 1] * w[:, 0]) / d; z = (a[:, 2] + s * u[:, 2] + q * v[:, 2])[(s >= 0) & (q >= 0) & (s + q <= 1)]; up = z[(z >= p[2]) & (z < p[2] + .15)]; z = z[z < p[2]]
        if len(up) and len(up) % 2: out.append((p[0], p[1], float(up.max()) - .004))            # was hidden inside a stone
        elif len(z) and z.max() > p[2] - .75: out.append((p[0], p[1], float(z.max()) - .004))
    return out
def mosscushions(b, seed, P, r=(.05, .13), h=.45):
    P = seat(b, P); g = np.random.default_rng(seed); [UB.moss_ball(b, A(p, float) - Z * .012, (q := g.uniform(*r)), q * g.uniform(.7, 1.2) * h, key_seed(seed, i), stalk=False, sub=3 if len(P) < 9 else 2) for i, p in enumerate(P)]; return b
def litter(b, seed, P, size=(.035, .075), cells=("dead_brown", "dead_tan"), z=lambda x, y: 0.):
    """Fallen leaves on the ground."""
    g = np.random.default_rng(seed); n = len(P); a = g.uniform(0, 6.283, n); Q = A([(p[0], p[1], z(p[0], p[1]) + .006 + g.uniform(0, .008)) for p in P]); L = g.uniform(*size, n); leaves(b, Q, np.stack([np.cos(a), np.sin(a), g.uniform(-.08, .18, n)], 1), np.stack([g.normal(0, .22, n), g.normal(0, .22, n), np.ones(n)], 1), L, L * g.uniform(.5, .7, n), np.where(g.random(n) < .55, CELL[cells[0]], CELL[cells[1]]), LEAF4, .2, None, .6, 0., 0., 0., g.random(n)); return b
def rootline(b, pts, r0, r1, seed, moss=.45, mat=BARK_OAK, wob=.05, n=None, seg=None):
    """Root laid along a line of points."""
    P = path(seed, pts, wob, n or max(8, int(sum(np.linalg.norm(A(q, float) - A(p, float)) for p, q in zip(pts, pts[1:])) / .11))); limb(b, P, np.linspace(r0, r1, len(P)) * (1 + .10 * np.sin(np.arange(len(P)) * 1.7 + seed % 7)), mat, seed, moss=moss, rough=.10, k_sp=3.2, sp=(.05, .22), grime=.5, seg=seg); return P
def youngtree(b, seed, trunk, R0, c, r, sprigs_=420, nleaf=7, L=.075, cells=("birch",), bark=BARK_PALE, leaf=None, natt=420, D=.14, spr=.20, roots=4, zcut=None, moss=.5, hang=.3, minr=0.):
    """Broadleaf tree that grew where nobody cut it. c, r = middle and radii of the crown. Returns collision points of trunk and heavy boughs."""
    c, r = A(c, float), A(r, float); env = ellipsoid(c, r, c[2] - r[2] * .95 if zcut is None else zcut); T = path(seed, trunk, .04, 22)
    q = crown_tree(key_seed(seed, "t"), T, R0, env, (c - r, c + r), natt, D, (c, r), LEAF2 if leaf is None else leaf, sprigs_, nleaf, L, L * .74, cells, bark=bark, bias=(0, 0, .05), di=1.1, dk=.26, e=2.1, tipr=.0032, wig=.08, moss=moss, roots=roots, flare=.45, spr=spr, rleaf=.012, hang=hang, droop=.12, rough=.05, inertia=.32, gap=.45, stem=.0024, minr=minr); b.merge(q[0]); return q[1]
def grasses(b, seed, n, P0, H=(.10, .30), kinds=("grass_river", "grass_coast", "grass_dry")):
    weeds(b, seed, [tuple(p) if len(p) > 2 else (p[0], p[1], 0.) for p in P0][:n], H, 20, kinds); return b

# =====================================================================================
# WHAT PEOPLE ADD TO KEEP THINGS STANDING
# =====================================================================================
WN = dict(r=.005, step=(.18, .05, .05), amp=.0016, chips=.004, grime=.35)
def wood_(b, p0, p1, w, h, seed, up=Z, mat=None, **k): return beam(b, p0, p1, w, h, mat or TNEW, seed, up=up, **{**WN, **k})
def pole(b, p0, p1, r, seed, mat=None): return bar(b, p0, p1, r, seed, mat or TNEW, 11, .004, .06, max(4, int(np.linalg.norm(A(p1, float) - A(p0, float)) / .35)), grime=.35)
def lash(b, p, ax, r, seed, turns=5, mat=ROPE, t=.006): return wrap(b, p, ax, r + t * .8, t, turns, t * 2.1, seed, mat)
def tie(b, p, d0, d1, r0, r1, seed):
    """Rope round the crossing of two poles at p."""
    d0, d1 = unit(A(d0, float)), unit(A(d1, float)); n = unit(np.cross(d0, d1)); R = max(r0, r1)
    for k, ax in enumerate((unit(d0 + d1), unit(d0 - d1))): s = np.cross(n, ax); t = np.linspace(0, 2 * np.pi, 21)[:-1]; [tube(b, A(p) + ax * (j - 1) * .013 + s * (np.cos(t) * R * 1.45)[:, None] + n * (np.sin(t) * (r0 + r1) * 1.12)[:, None], .0062, ROPE, 6, key_seed(seed, k, j), closed=True, grime=.35) for j in range(3)]
    return b
def ropefence(b, pts, seed, h=.80, sag=.09, r=.030, mat=None, rope_r=.010, foot=.0):
    """Short posts with a slack rope, to be stepped over by nobody. Returns hulls."""
    H = []
    for i, p in enumerate(pts): bar(b, (p[0], p[1], foot - .10), (p[0], p[1], h), r, key_seed(seed, i), mat or TNEW, 12, .002, .04, 5, grime=.4); lathe(b, [(0, h - .004), (r * 1.12, h - .004), (r * 1.12, h + .010), (r * .7, h + .026), (0, h + .030)], (p[0], p[1], 0), n=16, mat=GIRON, seed=key_seed(seed, "c", i), closed=False, grime=.4); wrap(b, (p[0], p[1], h - .085), Z, r + rope_r, rope_r, 2.6, rope_r * 2.05, key_seed(seed, "w", i)); H.append(box_hull(p[0] - r, p[0] + r, p[1] - r, p[1] + r, 0, h))
    for i, (p, q) in enumerate(zip(pts, pts[1:])): p, q = A([*p[:2], h - .075]), A([*q[:2], h - .075]); d = unit(q - p) * (r + rope_r); rope_line(b, p + d, q - d, sag, rope_r, key_seed(seed, "l", i))
    return H
def ironpost(b, p, h, seed, r=.022, mat=None): mat = mat or GIRON; rod(b, (p[0], p[1], p[2]), (p[0], p[1], p[2] + h), r, mat, seed, 14); lathe(b, [(0, 0), (r * 2.6, 0), (r * 2.6, .012), (r * 1.5, .022), (r * 1.15, .060), (0, .062)], p, n=20, mat=mat, seed=seed + 1, closed=False, grime=.5); lathe(b, [(0, h - .002), (r * 1.25, h), (r * 1.5, h + .022), (r * 1.1, h + .046), (0, h + .055)], p, n=18, mat=mat, seed=seed + 2, closed=False, grime=.4); return b
def disctag(b, c, n, seed, k=2, r=.022):
    """Brass disc with k punched dots: which stone belongs where, without words or numbers."""
    n = unit(A(n, float)); B = basis(n); lathe(b, [(0, 0), (r, 0), (r, .0025), (r * .9, .0035), (0, .0035)], c, n, 20, BRASS, seed, closed=False, grime=.35); [dome_boss(b, A(c) + n * .0032 + B[:, 0] * r * .5 * math.cos(a) + B[:, 1] * r * .5 * math.sin(a), n, .0028, key_seed(seed, i), IRON) for i, a in enumerate(np.arange(k) * 2 * math.pi / k)]; return b
def newstone(b, size, c, R=np.eye(3), seed=0, **k): return block(b, size, c, R, NEWS, seed, **{**dict(r=.010, step=.10, amp=.0025, chips=.004, moss=.02, grime=.35), **k})
def newledge(b, p0, p1, w, h, seed, lo=.5, hi=.9, **k): return ledge(b, p0, p1, w, h, seed, lo, hi, NEWS, **{**dict(moss=.03, r=.010, amp=.0025), **k})
def seg_hull(R, T, p, d, z0, z1): return [((R + s * T / 2) * math.cos(a), (R + s * T / 2) * math.sin(a), z) for a in np.radians((p, p + d)) for s in (-1, 1) for z in (z0, z1)]
def moved(H, R=np.eye(3), t=(0, 0, 0)): return [[tuple(A(R) @ A(p, float) + A(t, float)) for p in h] for h in H]
def grow_top(V, C, k=.6, z0=.0, seed=0): """Moss on everything that looks up; used after merging."""; n = fbm3(V * 4, 91 + seed, 3); C = C.copy(); C[:, 1] = np.clip(C[:, 1] + k * np.clip(.35 + 1.4 * n, 0, 1) * sstep(z0, z0 + .2, V[:, 2]), 0, .95); return C
