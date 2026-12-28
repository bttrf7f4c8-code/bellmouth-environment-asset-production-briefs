"""Creature toolkit of Batch_017, extended for Batch_040 (left and right side can have charts of their own, see `split`): bodies from smoothly blended ellipsoids and tapered bones, surface nets, texture charts, painted skins.

A body is a list of simple shapes (`Sculpt`). `Body` turns it into an even quad mesh, lays the surface out in six views (side, top, bottom, front, back; left and right share one)
and keeps for every texel its place on the animal. The painters (fur, feathers, scales, shell) then colour each texel by that place. Everything is drawn by code; there is no scan,
photograph or outside model in it. Animals look along +X (Unreal: +X), the ground is z = 0.
"""
import functools, math
import numpy as np
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_props import unit
from orra_plants import path

A = np.array
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * .25

class Sculpt:
    """Shapes are added in order and melt into what is already there over the distance k."""
    def __init__(s): s.p = []; s.joints = {}
    def ball(s, c, r, k=.02, R=None, neg=False, col=0):
        r = np.broadcast_to(A(r, float), 3).copy(); R = np.eye(3) if R is None else R; c = A(c, float); e = np.abs(R) @ r; s.p.append(("ball", (c, r, R), k, neg, c - e, c + e, col)); return s
    def bone(s, a, b, ra, rb, k=.02, sq=1., side=(0, 1, 0), neg=False, col=0):
        """Tapered rod with round ends; sq < 1 makes it flatter along `side`."""
        a, b = A(a, float), A(b, float); m = max(ra, rb); s.p.append(("bone", (a, b, ra, rb, sq, unit(A(side, float))), k, neg, np.minimum(a, b) - m, np.maximum(a, b) + m, col)); return s
    def chain(s, P, r, k=.02, sq=1., side=(0, 1, 0), n=None, col=0):
        """Bones along a smooth curve through the points P."""
        P = A(P, float); r = A(r, float); m = n or 4 * (len(P) - 1); t = np.linspace(0, len(P) - 1, m + 1); Q = np.stack([catmull(P[:, i], t) for i in range(P.shape[1])], 1); q = np.interp(t, np.arange(len(P)), r); [s.bone(Q[i], Q[i + 1], q[i], q[i + 1], k if i == 0 else max(q[i], q[i + 1]) * .5, sq, side, col=col) for i in range(m)]; return s
    def both(s, fn):
        """Runs fn(side) for the left (+1) and the right (-1)."""
        fn(1); fn(-1); return s
    def joint(s, **k): s.joints.update({n: tuple(round(float(x), 4) for x in p) for n, p in k.items()}); return s
    @staticmethod
    def _one(kind, q, P):
        if kind == "ball": c, r, R = q; L = (P - c) @ R; k0 = np.linalg.norm(L / r, axis=1); k1 = np.linalg.norm(L / (r * r), axis=1); return np.where(k0 < 1e-6, -r.min(), k0 * (k0 - 1) / np.maximum(k1, 1e-9))
        a, b, ra, rb, sq, side = q; d = b - a; L2 = max(d @ d, 1e-12); t = np.clip((P - a) @ d / L2, 0, 1); v = P - a - t[:, None] * d; r = ra + (rb - ra) * t
        if sq != 1.: w = v @ side; v = v + (w * (1 / sq - 1))[:, None] * side; n = np.linalg.norm(v, axis=1); return (n - r) * np.where(n > 1e-9, 1 / np.sqrt(1 + ((1 / sq) ** 2 - 1) * (w / sq / np.maximum(n, 1e-9)) ** 2), 1)
        return np.linalg.norm(v, axis=1) - r
    def bounds(s): return np.min([q[4] for q in s.p if not q[3]], 0), np.max([q[5] for q in s.p if not q[3]], 0)
    def at(s, P, pad=.02):
        """Signed distance (roughly) at points P."""
        P = np.asarray(P, float); D = np.full(len(P), 1.)
        for kind, q, k, neg, lo, hi, _ in s.p:
            i = np.where(((P > lo - k - pad) & (P < hi + k + pad)).all(1))[0]
            if len(i): d = s._one(kind, q, P[i]); D[i] = -smin(-D[i], d, k) if neg else smin(D[i], d, k)
        return D
    def grid(s, h, pad=None):
        pad = getattr(s, "pad", 3) if pad is None else pad; lo, hi = s.bounds(); lo = lo - pad * h - .5 * h; n = np.ceil((hi + pad * h - lo) / h).astype(int) + 1; D = np.full(n, 1.); ax = [lo[i] + h * np.arange(n[i]) for i in range(3)]
        for kind, q, k, neg, a, b, _ in s.p:
            i0 = np.maximum(((a - k - 2 * h - lo) / h).astype(int), 0); i1 = np.minimum(((b + k + 2 * h - lo) / h).astype(int) + 2, n); sl = tuple(slice(x, y) for x, y in zip(i0, i1)); G = np.stack(np.meshgrid(*[ax[j][sl[j]] for j in range(3)], indexing="ij"), -1); d = s._one(kind, q, G.reshape(-1, 3)).reshape(G.shape[:3]); D[sl] = -smin(-D[sl], d, k) if neg else smin(D[sl], d, k)
        return D, lo
def catmull(y, t):
    n = len(y); i = np.clip(np.floor(t).astype(int), 0, n - 2); f = t - i; g = lambda j: np.where(j < 0, 2 * y[0] - y[1], np.where(j >= n, 2 * y[-1] - y[-2], y[np.clip(j, 0, n - 1)])); a, b, c, d = g(i - 1), g(i), g(i + 1), g(i + 2); return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)

_E = [((a, b, c), tuple(A((a, b, c)) + np.eye(3, dtype=int)[ax])) for ax in range(3) for a in (0, 1) for b in (0, 1) for c in (0, 1) if (a, b, c)[ax] == 0]
def nets(D, lo, h):
    """Surface nets: one point per cell that the surface crosses, one quad per crossed grid edge. Quads look outwards."""
    s = D < 0; n = A(D.shape) - 1; cnt = sum(s[i:n[0] + i, j:n[1] + j, k:n[2] + k].astype(np.int8) for i in (0, 1) for j in (0, 1) for k in (0, 1)); C = np.stack(np.where((cnt > 0) & (cnt < 8)), 1); ID = np.full(n, -1); ID[tuple(C.T)] = np.arange(len(C)); S_ = np.zeros((len(C), 3)); W = np.zeros(len(C))
    for a, b in _E: ia, ib = C + a, C + b; fa, fb = D[tuple(ia.T)], D[tuple(ib.T)]; x = (fa < 0) != (fb < 0); t = np.where(x, fa / np.where(x, fa - fb, 1), 0); S_ += (ia + t[:, None] * (ib - ia)) * x[:, None]; W += x
    V = lo + h * S_ / W[:, None]; Q = []
    for ax in range(3):
        u, v = [(1, 2), (2, 0), (0, 1)][ax]; sl0 = [slice(None)] * 3; sl1 = list(sl0); sl0[ax] = slice(0, -1); sl1[ax] = slice(1, None); x = s[tuple(sl0)] != s[tuple(sl1)]; I = np.stack(np.where(x), 1); I = I[(I[:, u] > 0) & (I[:, v] > 0) & (I[:, u] < D.shape[u] - 1) & (I[:, v] < D.shape[v] - 1)]; inside = s[tuple(I.T)]; eu, ev = np.eye(3, dtype=int)[u], np.eye(3, dtype=int)[v]; q = np.stack([ID[tuple((I - eu - ev).T)], ID[tuple((I - ev).T)], ID[tuple(I.T)], ID[tuple((I - eu).T)]], 1); Q.append(np.where(inside[:, None], q, q[:, ::-1]))
    return V, np.vstack(Q)
def pack_rects(R, m):
    """Shelf packing of (w, h) rectangles into a square; returns the side length and the lower left corners."""
    o = sorted(range(len(R)), key=lambda i: -R[i][1])
    def fit(S):
        x = y = m; row = 0; P = {}
        for i in o:
            w, h = R[i]
            if x + w + m > S: x = m; y += row + m; row = 0
            if x + w + m > S or y + h + m > S: return None
            P[i] = (x, y); x += w + m; row = max(row, h)
        return P
    S = max(math.sqrt(sum(w * h for w, h in R)), max(max(r) for r in R) + 2 * m)
    while (P := fit(S)) is None: S *= 1.02
    return S, [P[i] for i in range(len(R))]

def islands(F):
    """Label of the connected piece every face belongs to."""
    _, G = np.unique(F, return_inverse=True); G = G.reshape(F.shape); lab = np.arange(G.max() + 1)
    while True:
        old = lab.copy(); np.minimum.at(lab, G.ravel(), np.repeat(lab[G].min(1), G.shape[1])); lab = lab[lab]
        if (lab == old).all(): return lab[G[:, 0]]
VIEWS = {0: (0, 2, 1), 1: (0, 1, 2), 2: (0, 1, 2), 3: (1, 2, 0), 4: (1, 2, 0), 5: (0, 2, 1)}               # chart -> axis across, axis up, axis of depth: side, top, bottom, front, back; 5 = right side when the two sides differ
def no_bubbles(V, F):
    """Drops closed cavities inside the body (a pocket left between two blended parts): nobody sees them, and as shells turned inwards they are a fault."""
    lab = islands(F); a, b, c, d = (V[F[:, i]] for i in range(4)); v = (np.einsum("ij,ij->i", a, np.cross(b, c)) + np.einsum("ij,ij->i", a, np.cross(c, d))) / 6; vol = np.zeros(lab.max() + 1); np.add.at(vol, lab, v); k = vol[lab] > 0
    if k.all(): return V, F
    F = F[k]; u = np.unique(F); r = np.full(len(V), -1); r[u] = np.arange(len(u)); return V[u], r[F]
class Body:
    """Mesh, charts and texel positions of one animal. extra = [(name, width_m, height_m)] reserves room for feathers, fins or wings on the same map."""
    def __init__(s, sc, h, relax=3, extra=(), disp=None, weights=(1., .80, .80, .62, .62), margin=.012, split=False):
        s.sc, s.h, s.split = sc, h, split; nv = 6 if split else 5; D, lo = sc.grid(h); V, F = no_bubbles(*nets(D, lo, h)); nb = np.vstack([F[:, [i, (i + 1) % 4]] for i in range(4)]); f = lambda P: sc.at(P) - (disp(P) if disp else 0)
        def grad(P, e=.35): return np.stack([(f(P + e * h * d) - f(P - e * h * d)) / (2 * e * h) for d in np.eye(3)], 1)
        for it in range(relax + 2):
            if it < relax: L = np.zeros_like(V); c = np.zeros(len(V)); np.add.at(L, nb[:, 0], V[nb[:, 1]]); np.add.at(L, nb[:, 1], V[nb[:, 0]]); np.add.at(c, nb[:, 0], 1); np.add.at(c, nb[:, 1], 1); V = V + .6 * (L / c[:, None] - V)
            g = grad(V); g2 = np.maximum((g * g).sum(1), .09); V = V - np.clip(f(V) / g2, -h * .7, h * .7)[:, None] * g
        u = np.unique(F); r = np.full(len(V), -1); r[u] = np.arange(len(u)); s.V, s.F = V[u], r[F]; V, F = s.V, s.F; s.N = nrm(grad(V)); fn = np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]]); fn = nrm(fn); score = np.stack([fn[:, 1] if split else np.abs(fn[:, 1]), fn[:, 2], -fn[:, 2], fn[:, 0], -fn[:, 0], -fn[:, 1]][:nv], 1) * A((*weights, weights[0])[:nv]); vs = np.zeros((len(V), nv))
        for _ in range(4): vs[:] = 0; [np.add.at(vs, F[:, i], score) for i in range(4)]; score = .5 * score + .5 * vs[F].mean(1) / 4          # calm chart borders
        s.C = score.argmax(1); s.charts = {}; R = []; s.Y = np.zeros(len(F), int)                 # s.Y = layer: pieces of one view that would lie on top of each other get rooms of their own
        for c in range(nv):
            k = np.where(s.C == c)[0]
            if not len(k): continue
            a, b, d = VIEWS[c]; lab = np.zeros(len(k), int) if c == 0 and not split else islands(F[k]); lay = []
            for q in sorted(np.unique(lab), key=lambda q: -(lab == q).sum()):
                f_ = k[lab == q]; P = V[F[f_]].reshape(-1, 3)[:, [a, b]]; l, hh = P.min(0), P.max(0); j = next((j for j, bx in enumerate(lay) if all((l >= y1).any() or (hh <= y0).any() for y0, y1 in bx)), None)
                if j is None: j = len(lay); lay.append([])
                lay[j].append((l, hh)); s.Y[f_] = j
            for j, bx in enumerate(lay): l, hh = np.min([q[0] for q in bx], 0), np.max([q[1] for q in bx], 0); s.charts[c, j] = [len(R), l]; R.append(tuple(hh - l))
        s.extra = {}
        for nm, w, hh in extra: s.extra[nm] = (len(R), w, hh); R.append((w, hh))
        m = margin * math.sqrt(sum(w * h_ for w, h_ in R)); s.S, pos = pack_rects(R, m); U = np.zeros((len(F), 4, 2))
        for (c, j), v in s.charts.items(): v[0] = A(pos[v[0]]); a, b, _ = VIEWS[c]; k = (s.C == c) & (s.Y == j); U[k] = (V[F[k]][..., [a, b]] - v[1] + v[0]) / s.S
        s.extra = {k_: (A(pos[i]) / s.S, A((w, hh)) / s.S) for k_, (i, w, hh) in s.extra.items()}; s.U = U
    def cell(s, name, u, v): o, d = s.extra[name]; return np.stack([o[0] + d[0] * u, o[1] + d[1] * v], -1)
    def add(s, b, mat, seed=0, grime=.12): C = np.zeros((len(s.V), 4)); C[:, 2] = np.clip(grime * (.5 + noise3(s.V * 9, seed % 91)), 0, 1); C[:, 3] = .5; b.add(s.V, s.F, s.U, C, mat); return b
    def texels(s, n):
        """For every texel: position, normal and chart (-1 = empty)."""
        px = s.S / n; m = int(np.ceil(s.h * 1.5 / px * 1.6)) + 1; q = (np.arange(m) + .5) / m; a, b = [x.ravel() for x in np.meshgrid(q, q)]; W = np.stack([(1 - a) * (1 - b), a * (1 - b), a * b, (1 - a) * b], 1); P = np.full((n, n, 3), np.nan, np.float32); N = np.zeros((n, n, 3), np.float32); K = np.full((n, n), -1); Z = np.full((n, n), -9., np.float32)
        for c in range(6 if s.split else 5):
            k = np.where(s.C == c)[0]; ax = VIEWS[c][2]
            for j in range(0, len(k), 4000):
                f = k[j:j + 4000]; Q = np.einsum("ma,fad->fmd", W, s.V[s.F[f]]).reshape(-1, 3); M = np.einsum("ma,fad->fmd", W, s.N[s.F[f]]).reshape(-1, 3); T = np.einsum("ma,fad->fmd", W, s.U[f]).reshape(-1, 2); z = np.abs(Q[:, 1]) if c == 0 and not s.split else Q[:, ax] * (1 if c in (0, 1, 3) else -1); x, y = np.minimum((T[:, 0] * n).astype(int), n - 1), np.minimum(((1 - T[:, 1]) * n).astype(int), n - 1); o = np.argsort(z, kind="stable"); x, y, z, Q, M = x[o], y[o], z[o], Q[o], M[o]; ok = z >= Z[y, x]; x, y, z, Q, M = x[ok], y[ok], z[ok], Q[ok], M[ok]; Z[y, x] = z; P[y, x] = Q; N[y, x] = M; K[y, x] = c
        N /= np.maximum(np.linalg.norm(N, axis=-1), 1e-6)[..., None]; return P, N, K
def lic(n, d, seed, L=14, blur_=0., src=None):
    """White noise smeared along the pixel directions d (n, n, 2): strands of fur or barbs. Range about 0..1."""
    g = np.random.default_rng(seed).random((n, n)).astype(np.float32); g = blur(g, blur_) if blur_ else g
    if src is not None: f = np.isfinite(src); q = src[f]; g = (g - g.mean()) / g.std(); g[f] = (q - q.mean()) / max(q.std(), 1e-6)
    y0, x0 = np.mgrid[0:n, 0:n].astype(np.float32); a = g.copy(); w = 1.
    for sg in (1, -1):
        x, y = x0.copy(), y0.copy()
        for i in range(L): ix, iy = np.round(x).astype(int) % n, np.round(y).astype(int) % n; D = d[iy, ix]; x += sg * D[..., 0]; y += sg * D[..., 1]; k = 1 - (i + 1) / (L + 1); a += k * g[np.round(y).astype(int) % n, np.round(x).astype(int) % n]; w += k
    a /= w; m, sd = a.mean(), a.std(); return np.clip(.5 + (a - m) / (sd * 5), 0, 1)
def spread(a, K, it=14):
    """Grows painted texels into the empty margin, so no background shows at chart borders."""
    a = a.copy(); f = K.copy()
    for _ in range(it):
        s = np.zeros_like(a); c = np.zeros(f.shape, np.float32)
        for d in ((0, 1), (0, -1), (1, 0), (-1, 0)): g = np.roll(f, d, (0, 1)); s += np.roll(a, d, (0, 1)) * (g[..., None] if a.ndim == 3 else g); c += g
        new = ~f & (c > 0); a[new] = (s[new] / c[new][:, None]) if a.ndim == 3 else s[new] / c[new]; f = f | new
    a[~f] = a[f].mean(0); return a
def skin(out, name, body, paint, n=1024, flow=None, cells=None, ao_k=.6, strand=1., L=14):
    """paint(P, N, st, cl) -> rgb, height_mm, roughness for all painted texels; st = strands, cl = clumps. cells: name -> fn(u, v) for the reserved rooms."""
    P, N, K = body.texels(n); f = K >= 0; D = np.zeros((n, n, 3), np.float32); D[f] = flow(P[f], N[f]) if flow else A([-1., 0, 0]); d = np.zeros((n, n, 2), np.float32)
    for c in VIEWS: k = K == c; a, b, _ = VIEWS[c]; d[k, 0] = D[k][:, a]; d[k, 1] = -D[k][:, b]
    d /= np.maximum(np.linalg.norm(d, axis=-1), 1e-6)[..., None]; px = body.S / n; grain = np.full((2, n, n), np.nan, np.float32)      # grain taken from the place on the animal, so that strands run on over the borders of the charts
    for i, w in enumerate((1.9, 6.5)): grain[i][f] = noise3(P[f].astype(float) / (px * w) + 17.3 * i, key_seed(name, 3 + i) % 9973)
    st, cl = lic(n, d, key_seed(name, 1), L, 0., grain[0]), lic(n, d, key_seed(name, 2), L, 2.6, grain[1]); rgb = np.zeros((n, n, 3), np.float32); H = np.zeros((n, n), np.float32); R = np.full((n, n), .8, np.float32); rgb[f], H[f], R[f] = paint(P[f].astype(float), N[f].astype(float), st[f], cl[f]); rgb, H, R = spread(rgb, f), spread(H, f), spread(R, f)
    for nm, fn in (cells or {}).items():
        o, w = body.extra[nm]; x0, x1 = int(o[0] * n) - 2, int(np.ceil((o[0] + w[0]) * n)) + 2; y0, y1 = int((1 - o[1] - w[1]) * n) - 2, int(np.ceil((1 - o[1]) * n)) + 2; Y_, X_ = np.mgrid[max(y0, 0):min(y1, n), max(x0, 0):min(x1, n)]; u, v = ((X_ + .5) / n - o[0]) / w[0], (1 - (Y_ + .5) / n - o[1]) / w[1]; c, h, r = fn(np.clip(u, 0, 1), np.clip(v, 0, 1)); rgb[Y_, X_], H[Y_, X_], R[Y_, X_] = c, h, r
    finish(out, name, body.S, np.clip(rgb, .004, .95), H, np.clip(R, .05, 1), 0., ao_k, (2, 5, 12))
def shades(t, *c): return ramp(np.clip(t, 0, 1), [(i / (len(c) - 1), k) for i, k in enumerate(c)])
def arclen(P, C):
    """Position along the polyline C (metres from its start) and distance to it, for every point of P."""
    C = A(C, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; best = np.full(len(P), 9.); s = np.zeros(len(P))
    for i in range(len(C) - 1): d = C[i + 1] - C[i]; l2 = max(d @ d, 1e-12); t = (P - C[i]) @ d / l2; t = np.clip(t, -9 if i == 0 else 0, 9 if i == len(C) - 2 else 1); e = np.linalg.norm(P - C[i] - np.clip(t, 0, 1)[:, None] * d, axis=1); k = e < best; best[k] = e[k]; s[k] = (L[i] + t * math.sqrt(l2))[k]
    return s, best
def scallops(s, t, p, w, seed=0):
    """Overlapping feathers or scales: s runs towards the tail, t across, p = visible length, w = width. Returns height 0..1, edge 0..1, a random value and the shaft line."""
    out = np.zeros(len(s)); edge = out.copy(); rnd = out.copy(); sh = out.copy(); top = np.full(len(s), -1.)
    for k in (1, 0):                                                                         # the row in front covers the root of the one behind
        r = np.floor(s / p) - k; fs = s / p - r; o = (r % 2) * .5; c = np.floor(t / w + o); ft = (t / w + o - c) * 2 - 1; tip = 1.55 - .55 * np.abs(ft) ** 2.2 * 1.25; ins = fs < tip; on = ins & (fs > 0); z = .35 + .65 * np.clip(fs / tip, 0, 1) - .28 * ft ** 2; q = np.random.default_rng(seed).random(4099)[((r * 131 + c * 17) % 4099).astype(int)]; hit = on; top = np.where(hit, z, top); edge = np.where(hit, sstep(.24, .0, (tip - fs)), edge); rnd = np.where(hit, q, rnd); sh = np.where(hit, sstep(.10, .02, np.abs(ft)), sh)
    return np.maximum(top, 0), edge, rnd, sh
