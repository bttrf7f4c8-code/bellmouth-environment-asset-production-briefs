"""Shared helpers of Batch_041: laying broken pieces on the ground, picture stones, arch stones, plaster, shutters.

Everything here builds on orra_ruins.py and orra_remains.py of Batch_017, so that old and new ruins are made of the same stone.
"""
import math
import numpy as np
import orra_ruins
from orra_ruins import *
from orra_ruins import unit, path
from orra_remains import *
from orra_remains import ruff, WK, IK2, WD, SGREEN, RED, M_GRAVEL, sector

A = np.array
DIR = nrm(np.array([(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if (x, y, z) != (0, 0, 0)] + [(x, y, z) for x in (-1, 1) for y in (-.45, .45) for z in (-.45, .45)], float))
def hullof(V): """Few points that span the convex hull of V: the farthest one in each of 34 directions."""; return [tuple(V[i]) for i in np.unique((V @ DIR.T).argmax(0))]
def verts(q): return np.concatenate(q.V)
def laid(b, f, lo, hi, h, M, xy, sink=.02, seed=0, **k):
    """Carves the solid f and lays it down turned by M, with its lowest point `sink` below the ground and its middle over xy. Returns the points."""
    q = PBuf(); carve(q, f, lo, hi, h, seed=seed, M=M, **k); V = verts(q); q.xform(t=(xy[0] - V[:, 0].mean(), xy[1] - V[:, 1].mean(), -np.quantile(V[:, 2], .003) - sink)); b.merge(q); return verts(q)
def drop(b, q, M, xy, sink=.01, z=0.):
    """Lays a finished part down turned by M, lowest point `sink` below z. Returns the points."""
    q.xform(M); V = verts(q); q.xform(t=(xy[0] - V[:, 0].mean(), xy[1] - V[:, 1].mean(), z - V[:, 2].min() - sink)); b.merge(q); return verts(q)
def around(seed, n, rx, ry, c=(0, 0), k=(1., 1.25), arc=(0, 360), z=0.):
    """n places in a loose ring round c, for grass and stones."""
    g = np.random.default_rng(seed); a = np.radians(np.linspace(arc[0], arc[1], n, endpoint=arc[1] - arc[0] < 359) + g.uniform(-9, 9, n)); r = g.uniform(*k, n); return [(c[0] + rx * r_ * math.cos(a_), c[1] + ry * r_ * math.sin(a_), z) for a_, r_ in zip(a, r)]
FLAT = lambda yaw, tilt=0., roll=0.: rot("z", yaw) @ rot("y", roll) @ rot("x", tilt - math.pi / 2)       # a wall piece (front -Y) lying on its back, front up; tilt > 0 lifts its upper edge
def voussoir(q, R, h, d, seed, tw=.4, ty=0., moss=.3):
    """Arch stone with its middle at height R + h/2 above the arch centre; d = angle it covers, tw = its depth along Y."""
    v = PBuf(); m = R + h / 2; block(v, (m * d - .012, tw, h), (0, 0, 0), mat=OLD, seed=seed, r=.020, step=.14, amp=.007, chips=.018, moss=moss, grime=.5); v.deform(lambda V: np.stack([V[:, 0] * (m + V[:, 2]) / m, V[:, 1], V[:, 2]], 1)); return q.merge(v.xform(t=(0, ty, 0)))
def archring(b, c, R, h, T, seed, n=13, a0=180., a1=0., span=180., sag=None, moss=.25):
    """Ring of arch stones round c = (x, y, z), from a0 down to a1 (degrees); n stones would fill `span`. Odd courses run through, even ones are split."""
    d = math.radians(span) / n; i = 0
    while math.degrees(d) * (i + .5) < a0 - a1 + 1e-6:
        a = math.radians(a0) - (i + .5) * d; M = np.stack([(math.sin(a), 0, -math.cos(a)), (0, 1, 0), (math.cos(a), 0, math.sin(a))], 1); q = PBuf()
        for ty, tw in (((-T * .26, T * .48 - .008), (T * .24, T * .52 - .008)) if i % 2 else ((-T * .33, T * .34 - .008), (T * .17, T * .66 - .008))): voussoir(q, R, h, d, key_seed(seed, i, ty), tw, ty, moss)
        s_ = sag(i) if sag else 0.; b.merge(q.xform(M @ rot("y", s_ * 1.5), (c[0] + (R + h / 2) * math.cos(a), c[1], c[2] + (R + h / 2) * math.sin(a) - s_))); i += 1
    return b
def arch_hulls(c, R, h, T, a0=180., a1=0., n=6): e = np.radians(np.linspace(a0, a1, n + 1)); return [[(c[0] + r * math.cos(a), c[1] + y, c[2] + r * math.sin(a)) for a in (p, q) for r in (R, R + h) for y in (-T / 2, T / 2)] for p, q in zip(e, e[1:])]
def spandrel(b, x0, x1, z0, top, cs, cz, ext, T, seed, moss=.3, hs=(.19, .26)):
    """Wall above and between arches: level courses from z0 up to top(x) over the whole length x0..x1. The arches have their centres at (x of cs, cz) and the outer radius ext.
    Stones that meet an arch are cut to its curve; a mortar core behind them closes the wedges."""
    g = np.random.default_rng(seed); z = z0; k = 0; tm = max(top(x) for x in np.linspace(x0, x1, 80)); half = lambda q, r=ext: np.sqrt(np.maximum(r * r - (np.asarray(q, float) - cz) ** 2, 0))
    while z < tm:
        hh = g.uniform(*hs); left = cz + ext - z
        if left > .02 and hh > left - .15: hh = left if left <= .30 else left / 2      # one joint runs level with the top of the arch
        zm = z + hh / 2; cut = [c for c in cs if x0 < c + half(z) and c - half(z) < x1] if half(z) > .05 else []; ends = [x0] + [e for c in cut for e in (("r", c), ("l", c))] + [x1]
        for e0, e1 in zip(ends[::2], ends[1::2]):
            L = (lambda q, r=ext, e=e0: np.maximum(e[1] + half(q, r), x0)) if isinstance(e0, tuple) else (lambda q, r=ext, e=e0: e + 0 * np.asarray(q, float)); R = (lambda q, r=ext, e=e1: np.minimum(e[1] - half(q, r), x1)) if isinstance(e1, tuple) else (lambda q, r=ext, e=e1: e + 0 * np.asarray(q, float)); a, c = float(L(zm)), float(R(zm)); n0, n1 = float(L(z) - a) + .15, float(c - R(z)) + .15; grid = np.arange(min(a, L(z + hh)), max(c, R(z + hh)) + .02, .02); have = np.zeros((2, len(grid)), bool)
            if c <= a: continue
            for s, lf in enumerate((-1, 1)):
                pts = [a]
                while c - pts[-1] > n1 + (n0 if len(pts) == 1 else .17):
                    w = max(g.uniform(.32, .62) * (.6 if len(pts) == 1 and (k + s) % 2 else 1), n0 if len(pts) == 1 else 0); w = min(w, c - pts[-1] - n1); pts.append(pts[-1] + w)
                    if w < .17: pts.pop(); break
                pts.append(c)
                for i, (u0, u1) in enumerate(zip(pts, pts[1:])):
                    l_, r_ = (L if i == 0 else (lambda q, v=u0: v + 0 * q)), (R if i == len(pts) - 2 else (lambda q, v=u1: v + 0 * q))
                    if float(r_(z)) - float(l_(z)) < .06: have[s] |= (grid > u0 - .3) & (grid < u1 + .3) & (zm < top((u0 + u1) / 2)); continue
                    if zm > top((u0 + u1) / 2) + g.normal(0, .04): continue
                    q = PBuf(); W = u1 - u0; block(q, (W - .012, T / 2 - .01, hh - .010), (0, 0, 0), rot("z", g.normal(0, .008)), OLD, key_seed(seed, k, lf, i, round(u0, 2)), r=.022, step=(.30, .30, .06) if (i == 0 and isinstance(e0, tuple)) or (i == len(pts) - 2 and isinstance(e1, tuple)) else .30, amp=.007, chips=.016, moss=moss, grime=.5)
                    q.deform(lambda V: np.stack([l_(V[:, 2] + zm) + (V[:, 0] + W / 2) / W * (r_(V[:, 2] + zm) - l_(V[:, 2] + zm)), V[:, 1], V[:, 2]], 1)); b.merge(q.xform(t=(0, lf * T / 4, zm))); have[s] |= (grid >= min(u0, l_(z + hh)) - .011) & (grid <= max(u1, r_(z + hh)) + .011)
            on = np.flatnonzero(have.all(0))
            if len(on):                                                      # mortar core behind the joints, reaching into the arch stones
                g0, g1 = grid[on[0]], grid[on[-1]]; zs = np.linspace(z - .024 if k else z + .01, z + hh - .024, 5); lx = [float(L(q, ext - .05)) if isinstance(e0, tuple) and g0 < a + .05 else g0 + .03 for q in zs]; rx = [float(R(q, ext - .05)) if isinstance(e1, tuple) and g1 > c - .05 else g1 - .03 for q in zs]
                if min(np.subtract(rx, lx)) > .004: prism(b, [*zip(rx, zs), *zip(lx[::-1], zs[::-1])], (A([0, -(T / 2 - .075), 0]), np.stack([A([1., 0, 0]), A([0., 0, 1]), A([0., -1, 0])], 1)), T - .15, OLD, key_seed(seed, "core", k, on[0]), grime=1.)
        z += hh; k += 1
    return b
def poly_sd(x, z, pts):
    """Distance to a convex polygon (counter-clockwise), < 0 inside."""
    d = np.full(np.shape(x), -9.)
    for (ax, az), (bx, bz) in zip(pts, pts[1:] + pts[:1]): l = math.hypot(bx - ax, bz - az); d = np.maximum(d, ((x - ax) * (bz - az) - (z - az) * (bx - ax)) / l)
    return d
def picture(b, W, H, c, keep, depth, t, mat, seed, x0=0., z0=0., grime=.25, moss=.08, wet=0.):
    """Skin of small stones cut along the joints: cells of size c of a picture W x H (map 0..1), kept where keep(x, z). Front at y = -t - depth(x, z), closed at the back (y = 0). x runs from -W/2, z from 0; the piece is moved by (x0, z0)."""
    nx, nz = int(round(W / c)), int(round(H / c)); gx, gz = np.linspace(-W / 2, W / 2, nx + 1), np.linspace(0, H, nz + 1); cx, cz = np.meshgrid((gx[:-1] + gx[1:]) / 2, (gz[:-1] + gz[1:]) / 2, indexing="ij"); on = keep(cx.ravel(), cz.ravel()).reshape(nx, nz); X_, Z_ = np.meshgrid(gx, gz, indexing="ij"); d = depth(X_.ravel(), Z_.ravel()); n = (nx + 1) * (nz + 1); i = np.arange(n).reshape(nx + 1, nz + 1)
    V = np.stack([X_.ravel() + x0, -(t + d), Z_.ravel() + z0], 1); Vb = V.copy(); Vb[:, 1] = 0; U = np.stack([X_.ravel() / W + .5, Z_.ravel() / H], 1); q = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1)[on]; C = np.zeros((n, 4)); ns = fbm3(V * 5, seed % 99, 3); C[:, 2] = np.clip(grime * .6 + .3 * ns, 0, 1); C[:, 1] = np.clip(moss * (1 + 2 * ns), 0, .9); C[:, 0] = wet; C[:, 3] = .5; P = np.pad(on, 1); E = []
    for (dx, dz), (a, e) in {(-1, 0): (0, 3), (1, 0): (2, 1), (0, -1): (1, 0), (0, 1): (3, 2)}.items(): m = on & ~P[1 + dx:1 + dx + nx, 1 + dz:1 + dz + nz]; qq = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1)[m]; E.append(np.stack([qq[:, a], qq[:, e]], 1))
    E = np.vstack(E); u = np.unique(q); r = np.full(n, -1); r[u] = np.arange(len(u)); V, Vb, U, C, q, E, n = V[u], Vb[u], U[u], C[u], r[q], r[E], len(u)                                              # only the points in use
    p = PBuf(); p.add(V, q, U[q], C, mat); T = core.TILE_M[OLD]; p.add(np.vstack([V, Vb]), np.vstack([np.stack([E[:, 0], E[:, 1], E[:, 1] + n, E[:, 0] + n], 1), q[:, ::-1] + n]), np.vstack([np.stack([np.stack([V[e, 0] + V[e, 2], V[e, 1]], 1) for e in (E[:, 0], E[:, 1])] + [np.stack([Vb[e, 0] + Vb[e, 2], Vb[e, 1]], 1) for e in (E[:, 1], E[:, 0])], 1), Vb[q[:, ::-1]][..., [0, 2]]]) / T, np.vstack([C, C]) + A([0, 0, .25, 0]), OLD); return b.merge(p)
def stone_frame(b, W, H, w, seed, skip=(), y=-.054, t=.105, L=.52, moss=.35):
    """Frame of dressed stones round a picture; skip = {(side, number)} are lost."""
    g = np.random.default_rng(seed)
    for sd, p0, p1, up in (("t", (-W / 2 - w, y, H + w / 2), (W / 2 + w, y, H + w / 2), Z), ("b", (-W / 2 - w, y, -w / 2), (W / 2 + w, y, -w / 2), Z), ("l", (-W / 2 - w / 2, y, 0), (-W / 2 - w / 2, y, H), X), ("r", (W / 2 + w / 2, y, 0), (W / 2 + w / 2, y, H), -X)):
        p0, p1 = A(p0, float), A(p1, float); l = np.linalg.norm(p1 - p0); d = (p1 - p0) / l; n = max(1, round(l / L)); e = np.linspace(0, l, n + 1); e[1:-1] += g.uniform(-.06, .06, n - 1); M = np.stack([d, np.cross(up, d), up], 1)
        for i in range(n):
            if (sd, i) not in skip: block(b, (e[i + 1] - e[i] - .010, t, w - .006), p0 + d * (e[i] + e[i + 1]) / 2, M, OLD, key_seed(seed, sd, i), r=.018, step=.07, amp=.006, chips=.016, moss=moss, grime=.5)
    return b
def slice_arch(b, W, zs, z0, x0, x1, y, t, mat, seed, r=None, **k):
    """Upright board from x0 to x1 below a round arch of half width W that springs at zs; front at y, thickness t."""
    r = r or W; xs = np.linspace(x0, x1, 7); top = zs + np.sqrt(np.clip(r * r - xs * xs, 0, None)); prism(b, [(x0, z0), (x1, z0)] + [(x, q) for x, q in zip(xs[::-1], top[::-1])], (A([0, y, 0]), XZY), t, mat, seed, uvang=np.pi / 2, **k); return b
