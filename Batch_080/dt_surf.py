"""Surf round the free shore rocks of Batch_079 (ORRA-1124, 1137): white water that climbs the stone on the side of the swell and trails off in lace. The rock field is the same as in cs_shore.py of that batch."""
from go_base import *
from go_wall import pn3
from geo_kit import smin, smax
from water_base import pfield, n2, WSURF, wres
from dt_water import drops
def _nz(X, Y, Z, f, seed, o=3): P = np.stack([np.broadcast_to(q, np.broadcast_shapes(X.shape, Y.shape, Z.shape)).ravel() for q in (X, Y, Z)], 1); return fbm3(P * f + 3.1, seed, o).reshape(np.broadcast_shapes(X.shape, Y.shape, Z.shape))
def soften(f, n):
    """Rounds the steps of a field on a grid: n passes of 1-2-1 along every axis."""
    f = np.array(f, float)
    for _ in range(n):
        for a in range(3): u = np.concatenate([f.take([0], a), f, f.take([-1], a)], a); m = f.shape[a]; f = .25 * u.take(range(0, m), a) + .5 * f + .25 * u.take(range(2, m + 2), a)
    return f
def granite(masses, seed, warp=.8, k=.40, flat=None, js=1.):
    def f(X, Y, Z):
        w1, w2 = _nz(X, Y, Z, .20, seed + 1, 2), _nz(X, Y, Z, .22, seed + 2, 2); xw, yw, zw = X + warp * w1, Y + warp * w2, Z + .5 * warp * w1; f = None
        for cx, cy, cz, rx, ry, rz in masses: d = ((np.abs((xw - cx) / rx) ** 2.8 + np.abs((yw - cy) / ry) ** 2.8 + np.abs((zw - cz) / rz) ** 2.8) ** (1 / 2.8) - 1) * min(rx, ry, rz) * .9; f = d if f is None else smin(f, d, k)
        qs = []; crack = 0.
        for i, (n, sp) in enumerate((((.88, .34, .24), 2.3), ((-.36, .90, .18), 2.8), ((.12, -.26, .95), 1.25))):                                           # three sets of joints: angular blocks, every one a little further out or back
            q = (n[0] * X + n[1] * Y + n[2] * Z) / (sp * js) + .26 * _nz(X, Y, Z, .22 / js, seed + 10 + i, 2) + i * .37; r = np.round(q); e = np.abs(np.abs(q - r) - .5) * sp * js; crack = np.maximum(crack, np.exp(-(e / (.11 * js ** .5)) ** 1.5)); qs.append(r)
        h = np.sin(qs[0] * 12.9898 + qs[1] * 78.233 + qs[2] * 37.719 + seed) * 43758.5453; h = h - np.floor(h); h2 = np.sin(qs[0] * 39.35 + qs[1] * 11.135 + seed * .7) * 24634.63; h2 = h2 - np.floor(h2)
        f = f + js * (1.15 * (h - .45) + .55 * (h2 - .5)) + .34 * js * crack * np.clip(.5 + .8 * _nz(X, Y, Z, .3, seed + 20, 1), .1, 1) + .10 * _nz(X, Y, Z, .8, seed + 3, 3)
        f = soften(np.broadcast_to(f, np.broadcast_shapes(X.shape, Y.shape, Z.shape)), 1 if js < 1 else 0)
        if flat is not None: r = np.hypot(X, Y); lv = np.maximum(Z - .0, -(Z + 1.4)); f = np.where(r < flat + 1.2, np.maximum(f, Z - (.0 + 0. * r) - .8 * ss(flat, flat + 1.2, r)), f); f = np.minimum(f, np.maximum(np.maximum(r - flat, Z), -2.6 - Z))
        return f
    return f
def patch(b, X, Y, Z, C, g):
    """Water sheet over the part of a grid where g > 0, cut exactly along g = 0, so that its rim is a smooth line and not a flight of steps."""
    nx, ny = X.shape; P = np.concatenate([np.stack([X, Y, Z], -1), C], -1).reshape(-1, 7); v = g.ravel(); I = np.arange(nx * ny).reshape(nx, ny); T = np.concatenate([np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:]], -1).reshape(-1, 3), np.stack([I[:-1, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 3)]); n = (v[T] > 0).sum(1); F = [tuple(t) for t in T[n == 3]]; N = list(P); idx = {}
    def cut(p, q):
        k = (min(p, q), max(p, q))
        if k not in idx: t = np.clip(v[k[0]] / (v[k[0]] - v[k[1]]), .04, .96); idx[k] = len(N); N.append(P[k[0]] * (1 - t) + P[k[1]] * t)
        return idx[k]
    for t in T[(n == 1) | (n == 2)]:
        poly = []
        for i in range(3):
            p, q = t[i], t[(i + 1) % 3]
            if v[p] > 0: poly.append(p)
            if (v[p] > 0) != (v[q] > 0): poly.append(cut(p, q))
        F += [(poly[0], poly[i], poly[i + 1]) for i in range(1, len(poly) - 1)]
    F = A(F); N = A(N); used, inv = np.unique(F, return_inverse=True); b.add(N[used, :3], inv.reshape(F.shape), N[F][..., :2] / TILE_M[WSURF], N[used, 3:], WSURF)
def smooth(f, n):
    for _ in range(n): f = np.pad(f, 1, mode="edge"); f = .25 * f[:-2, 1:-1] + .5 * f[1:-1, 1:-1] + .25 * f[2:, 1:-1]; f = np.pad(f, ((0, 0), (1, 1)), mode="edge"); f = .25 * f[:, :-2] + .5 * f[:, 1:-1] + .25 * f[:, 2:]
    return f
ROCKS_A = ((-2.2, .2, .1, 1.7, 1.5, 1.35), (.3, .5, .3, 1.5, 1.6, 1.6), (2.3, -.2, -.2, 1.5, 1.2, 1.0), (-.8, -1.4, -.4, 1.1, .9, .85), (1.2, -1.6, -.6, .9, .7, .8))
ROCKS_B = ((-3.6, 0., -.35, 2.0, 1.1, .95), (-.9, .3, -.3, 1.9, 1.3, 1.05), (1.8, .1, -.45, 1.8, 1.2, .95), (4.0, -.2, -.55, 1.4, .9, .85), (.4, -1.4, -.75, 1.4, .7, .8))
def collar(seed, rock_seed, masses, box, name, step=.075, reach=1.25):
    """box = x0, x1, y0, y1 of the rocks. The swell comes from -Y."""
    b = Buf(); x = np.arange(box[0] - 1.7, box[1] + 1.7, step); y = np.arange(box[2] - 1.9, box[3] + 1.5, step); X, Y = np.meshgrid(x, y, indexing="ij"); f = granite(masses, rock_seed, .5, .25, None, .42)(X[..., None], Y[..., None], A([[[0.]]]))[..., 0]
    I = f < 0; E = np.zeros_like(I); E[1:-1, 1:-1] = I[1:-1, 1:-1] & ~(I[2:, 1:-1] & I[:-2, 1:-1] & I[1:-1, 2:] & I[1:-1, :-2]); P = np.stack([X[E], Y[E]], 1); Q = np.stack([X.ravel(), Y.ravel()], 1); d = np.full(len(Q), 9.); near = np.zeros(len(Q), int)
    for i in range(0, len(Q), 4000): D = np.hypot(Q[i:i + 4000, None, 0] - P[None, :, 0], Q[i:i + 4000, None, 1] - P[None, :, 1]); near[i:i + 4000] = D.argmin(1); d[i:i + 4000] = D.min(1)
    d = d.reshape(X.shape); n = (Q - P[near]) / np.maximum(np.linalg.norm(Q - P[near], axis=1), 1e-6)[:, None]; face = np.clip(-n[:, 1].reshape(X.shape), -1, 1); d = smooth(np.where(I, -d, d), 4); face = smooth(face, 4); sea = np.where(I, .5, .55 + .45 * face)          # 1 on the side of the swell, .1 in the lee
    a, c, e = n2(X, Y, 1.1, seed, 3), n2(X, Y, 3.4, seed + 1, 3), n2(X * 1., Y * 1., 9., seed + 2, 2); R = reach * (.45 + .75 * sea + .45 * a); k = np.clip(d / R, -1, 2); up = np.exp(-np.maximum(d, 0) / .20) * (.35 + .9 * sea)
    Z = .012 + up * (.085 + .070 * c + .035 * e) + .030 * np.sin(d * 7.5 + 2.2 * a) * np.exp(-np.maximum(d, 0) / .8) - .06 * sstep(.72, 1.02, k); lace = np.abs(n2(X + .25 * a, Y + .25 * c, 2.6, seed + 3, 2)); F = np.clip(1.15 * np.exp(-np.maximum(d, 0) / (.16 + .26 * sea)) * (.80 + .5 * c + .3 * e) + .80 * sstep(.20, .03, lace) * sstep(1.05, .35, k) + .15 * (1 - np.clip(k, 0, 1)), 0, 1) * sstep(1.02, .80, k)
    C = np.stack([np.clip(.35 + d, .2, 1), F, .4 + 0 * F, .5 + 0 * F], -1); patch(b, X, Y, Z, C, np.minimum(d + .22, (1.0 - k) * R))
    g = np.random.default_rng(seed); hit = P[g.integers(0, len(P), 900)]; m = near.reshape(X.shape); T = [(p[0] + g.normal(0, .05), p[1] - abs(g.normal(.04, .08)), abs(g.normal(.10, .12)) + .06) for p in hit if face[np.argmin(np.abs(x - p[0])), max(np.argmin(np.abs(y - p[1])) - 2, 0)] > .55][:70]; drops(b, T, .008, seed)
    return wres(b, "same origin as " + name, 0., [("water_level", (0, 0, 0), (0, 0, 1))], "Surf round %s: white water on the side of the swell (-Y), lace in the lee, drops above the edge. It lies on the sea surface and dips under it at its outer rim; the inner rim goes into the rock. Pan the ripple normal, not the mesh." % name, bed_z=-.005, view=dict(az=-104, eye=2.4, lens=32, ring=False, grnd=False, refs=False), close=dict(at=(.3, box[2] - .1, .05), dist=2.8, pitch=20, az=-100), stage=[(name, (0, 0, 0))])
def surf_a(seed): return collar(9750, 9700, ROCKS_A, (-4.2, 4.1, -2.7, 2.5), "ORRA-1124_ShoreRocks_Group")
def surf_b(seed): return collar(9850, 9800, ROCKS_B, (-5.8, 5.6, -2.4, 1.9), "ORRA-1137_ShoreRocks_Skerry")
