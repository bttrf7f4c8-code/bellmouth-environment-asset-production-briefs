"""Shared parts of Batch_078 (the gorge): measures, closed rock bodies with plain backs, joint-block relief, frames of the bends, town main.

MEASURES. The river is the 10 m family of Batch_033: channel centre at y = 0, bank grade z = 0, water z = -0.30, module edge |y| = 5.
A gorge wall stands on that edge. Its own frame: x along the foot, rock towards +y, river towards -y, z = 0 at bank grade.
WL_ length 16, face 14 m high, foot 3 m below grade, so the river may fall 2.5 m along a level row of walls; the rock is 8 m deep and ends at z = 15 where the slope pieces start.
Every wall, bend and end piece has the same outline at its joints: any piece fits any other."""
from water_parts import *
import bpy, geo_base as G, orra_core as core, orra_props as hk, water_base as WB
from geo_kit import SUNLIME, DRYGRASS, FRESH
from way_tint import MAIN
from mathutils.geometry import delaunay_2d_cdt
from mathutils import Vector
A = np.array
WL_, WH, WD, WF = 16., 14., 8., -3.                       # wall: length, height of the lip, depth, foot
ZB = 15.                                                 # height of the ground where wall and slope meet (y = WD)
RI, RO = 9., 19.                                         # radius of the foot line: inner bank and outer bank of the 45 degree river bend
WG = SUNLIME                                             # pale limestone of the concept pictures
GRAVEL = core.__dict__.get("GRAVEL", "M_BM_GravelCompacted")
def ss(a, b, x): return sstep(a, b, np.asarray(x, float))
def wi(x, L, e): return ss(0, e, x) * ss(0, e, L - np.asarray(x, float))

# ------------------------------------------------------------------------------- joint blocks
def cells(x, z, sx, sz, seed, skew=.12, p=4.):
    """Jittered lattice of joint blocks on a face. Returns three random numbers per block, the offsets from its centre and the distance to the nearest joint."""
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); u, w = (x + skew * z) / sx + 400, (z - skew * .6 * x) / sz + 400; iu, iw = np.floor(u), np.floor(w); d1 = np.full(u.shape, 9.); d2 = d1.copy(); K = np.zeros(u.shape, np.int64); DX, DZ = np.zeros(u.shape), np.zeros(u.shape); r = np.random.default_rng(seed); T = r.random((5, 65536))
    for a in (-1, 0, 1):
        for c in (-1, 0, 1):
            k = (((iu + a).astype(np.int64) * 7919 + (iw + c).astype(np.int64) * 104729) ^ seed) % 65536; du, dw = u - (iu + a + .5 + .62 * (T[3][k] - .5)), w - (iw + c + .5 + .62 * (T[4][k] - .5)); d = (np.abs(du) ** p + np.abs(dw) ** p) ** (1 / p); m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); d1 = np.where(m, d, d1); K, DX, DZ = np.where(m, k, K), np.where(m, du * sx, DX), np.where(m, dw * sz, DZ)
    return T[0][K], T[1][K], T[2][K], DX, DZ, (d2 - d1) * min(sx, sz) * .5
def blocks(x, z, sx, sz, seed, amp, tilt=.20, gape=.05, **k):
    """Relief of joint blocks: every block stands a little further out or back and is turned a little; joints are grooves of uneven width."""
    a, b, c, dx, dz, e = cells(x, z, sx, sz, seed, **k); return amp * (2 * a - 1) + tilt * ((2 * b - 1) * dx + (2 * c - 1) * dz) + gape * (.35 + 1.3 * b) * np.exp(-(e / (.05 + .05 * c)) ** 2)

# ------------------------------------------------------------------------------- closed rock bodies
def _loops(E):
    n = {}
    for a, c in E: n.setdefault(int(a), []).append(int(c))
    out = []
    while n:
        s = next(iter(n)); p = [s]; q = n[s].pop(); n[s] or n.pop(s)
        while q != s and q in n: p.append(q); r = n[q].pop(); n[q] or n.pop(q); q = r
        out.append(p)
    return out
def islands(V, F, mi, least):
    """Patches of one material smaller than least (square metres) take the material around them: turf and earth lie in patches of a hand's breadth and more, not in single grid cells."""
    if least <= 0 or mi.min() == mi.max(): return mi
    n = len(V); q = F.astype(np.int64); q2 = np.roll(q, -1, 1); key = (np.minimum(q, q2) * n + np.maximum(q, q2)).ravel(); f = np.repeat(np.arange(len(F)), F.shape[1]); o = np.argsort(key, kind="stable"); same = key[o][1:] == key[o][:-1]; a, c = f[o][:-1][same], f[o][1:][same]; ar = np.linalg.norm(np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]]), axis=1) / 2; mi = mi.copy()
    for _ in range(4):
        e = mi[a] == mi[c]; r = np.arange(len(F))
        while True:                                       # connected patches: every face takes the smallest number of its patch
            m = np.minimum(r[a[e]], r[c[e]]); t = r.copy(); np.minimum.at(t, r[a[e]], m); np.minimum.at(t, r[c[e]], m); t = t[t]; t = t[t]
            if (t == r).all(): break
            r = t
        size = np.bincount(r, ar, len(F)); small = size[r] < least; d = ~e & (small[a] | small[c])
        if not d.any(): break
        x, y = np.r_[r[a[d]], r[c[d]]], np.r_[c[d], a[d]]; ok = small[x] & (size[r[y]] > size[x]); x, y = x[ok], y[ok]; K = int(mi.max()) + 1; W = np.bincount(x * K + mi[y], minlength=len(F) * K).reshape(-1, K); to = np.where(W.sum(1) > 0, W.argmax(1), -1); g = small & (to[r] >= 0); mi[g] = to[r[g]]
    return mi
def _fill(loops):
    """Triangles between the outlines (even-odd rule). Every rim point becomes a corner, also on straight stretches, so the sheet joins its rim without open edges."""
    P = np.concatenate(loops); c = P.mean(0); E, n = [], 0
    for l in loops: E += [(n + i, n + (i + 1) % len(l)) for i in range(len(l))]; n += len(l)
    v, _, f, src, _, _ = delaunay_2d_cdt([Vector(q) for q in (P - c).tolist()], E, [], 1, 1e-7); assert len(v) <= len(P), "outlines cross: %d points, %d after" % (len(P), len(v)); to = A([s_[0] for s_ in src]); T = to[A(f, int)]; m = P[T].mean(1); r = np.zeros(len(T), bool)
    for l in loops: r ^= inside2(m, l)
    return T[r]
def inside2(p, poly):
    r = np.zeros(len(p), bool)
    for (x0, y0), (x1, y1) in zip(poly, np.roll(poly, -1, 0)):
        if y0 != y1: r ^= ((y0 > p[:, 1]) != (y1 > p[:, 1])) & (p[:, 0] < (x1 - x0) * (p[:, 1] - y0) / (y1 - y0) + x0)
    return r
def rockmass(b, fn, lo, hi, vox, flats=(), mats=(WG,), matfn=None, disp=None, colour=None, seed=0, bend=None, share=.02, isle=.30, vx=None):
    """Mesh the solid fn(X, Y, Z) like geo_base.solid. Faces that lie in one of the planes flats = [(axis, value)] are hidden backs: they are replaced by a few large triangles on the same rim, so the body stays closed. bend(V) moves the finished vertices.
    vx = grid step along x where it differs: pieces that join share the grid in y and z, so their cut ends agree."""
    lo, hi = A(lo, float), A(hi, float); st = A([vx or vox, vox, vox]); n = [int(round((hi[a] - lo[a]) / st[a])) + 1 for a in range(3)]; ax = [lo[a] + np.arange(n[a]) * st[a] for a in range(3)]; D = np.broadcast_to(np.asarray(fn(ax[0][:, None, None], ax[1][None, :, None], ax[2][None, None, :]), np.float32), n); V, F = G.surface_nets(D, lo, vox); V[:, 0] = lo[0] + (V[:, 0] - lo[0]) * st[0] / vox; ok = G.main_parts(F, len(V), share); used, inv = np.unique(F[ok], return_inverse=True); F, V = inv.reshape(-1, 4), V[used]; N, _ = G.vnormals(V, F)
    m = np.ones(len(V))
    for a, v in flats: m *= ss(.02, .35, np.abs(V[:, a] - v))
    if disp is not None: V = V + N * (disp(V, N) * m)[:, None]
    fill = []; keep = np.ones(len(F), bool)
    for a, v in flats:
        on = np.abs(V[:, a] - v) < 1e-4; f = on[F].all(1) & keep
        if not f.any(): continue
        V[on, a] = v; q = F[f]; E = np.concatenate([q[:, [i, (i + 1) % 4]] for i in range(4)]); key = set(map(tuple, E.tolist())); rim = [e for e in key if (e[1], e[0]) not in key]; o = [i for i in range(3) if i != a]; P = _loops(rim); P.sort(key=lambda p: -np.ptp(V[p][:, o], 0).prod()); idx = [i for p in P for i in p]; T = A(idx)[_fill([V[p][:, o] for p in P])]
        w = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]])[:, a]; fw = np.cross(V[q[:, 2]] - V[q[:, 0]], V[q[:, 3]] - V[q[:, 1]])[:, a].sum(); T = T[np.abs(w) > 1e-9]; w = w[np.abs(w) > 1e-9]; T = np.where((w * fw < 0)[:, None], T[:, ::-1], T); fill.append((T, o)); keep &= ~f
    F = F[keep]; N, fnm = G.vnormals(V, F); cen = V[F].mean(1); mi = np.zeros(len(F), int) if matfn is None else np.asarray(matfn(cen, fnm), int); a_ = np.abs(fnm); top = a_[:, 2] > .66; sidex = ~top & (a_[:, 0] > a_[:, 1] * 1.25); mi = islands(V, F, mi, isle); V, lab = G.smooth_labels(V, F, mi * 3 + top + 2 * sidex, N); mi, top, sidex = lab // 3, lab % 3 == 1, lab % 3 == 2; r = np.random.default_rng(key_seed(seed, "uv")); o = r.random(2); T_ = A([TILE_M[m_] for m_ in mats])[mi][:, None]
    x, y, z = V[F, 0], V[F, 1], V[F, 2]; U = np.stack([np.where(sidex[:, None], y + .37, x) / T_ + o[0], np.where(top[:, None], y, z) / T_ + o[1]], -1); cav = np.clip(((G.neighbour_mean(V, F, 6) - V) * N).sum(1) / (vox * .55), -1, 1); g = np.clip(.22 + .7 * np.clip(cav, 0, 1) - .15 * np.clip(-cav, 0, 1) + .35 * np.clip(-N[:, 2], 0, 1), 0, 1); C = np.stack([0 * g, np.clip(N[:, 2], 0, 1) * .5, g, np.full(len(V), .45)], 1)
    if colour is not None: C = colour(V, N, cav, C)
    FF, UU, MM = [F], [U], [mi]
    for T, ax2 in fill: FF.append(np.c_[T, np.full(len(T), -1)]); q = V[np.c_[T, T[:, :1]]][..., ax2] / TILE_M[mats[0]]; UU.append(q); MM.append(np.zeros(len(T), int))
    F, U, mi = np.concatenate(FF), np.concatenate(UU), np.concatenate(MM); W = V if bend is None else bend(V); used = np.unique(F[F >= 0]); mp = np.full(len(V), -1); mp[used] = np.arange(len(used)); F = np.where(F < 0, -1, mp[np.maximum(F, 0)]); idx = []
    for q in mats:
        if q not in b.mats: b.mats.append(q)
        idx.append(b.mats.index(q))
    b.V.append(W[used]); b.F.append(np.where(F < 0, -1, F + b.n)); b.U.append(U); b.C.append(np.clip(C[used], 0, 1)); b.M.append(A(idx)[mi]); b.n += len(used); G.pad(b, len(used)); return W[used]

def ends_alike(fn, end):
    """Fine relief that is the same at every joint: end(V) = distance to the nearer joint. There the relief depends on y and z alone."""
    def f(V, N): w = ss(.06, .9, end(V)); return fn(V, N) * w + fn(V * (0, 1, 1), N) * (1 - w)
    return f

# ------------------------------------------------------------------------------- frames of the bends
def bend_in(V): t = V[:, 0] / RI; r = RI - V[:, 1]; return np.stack([r * np.sin(t), RI - r * np.cos(t), V[:, 2]], 1)
def bend_out(V): t = V[:, 0] / RO; r = RO + V[:, 1]; return np.stack([r * np.sin(t), -RO + r * np.cos(t), V[:, 2]], 1)
LI, LO = RI * math.pi / 4, RO * math.pi / 4
def hull_run(xs, prof, bend=None):
    """Convex pieces between the stations xs from the profiles prof = [[(y, z), ...], ...]."""
    out = []
    for a, c in zip(xs[:-1], xs[1:]):
        for p in prof: P = A([(x, y, z) for x in (a, c) for y, z in p], float); out.append((P if bend is None else bend(P)).tolist())
    return out

# ------------------------------------------------------------------------------- pictures
_shot = WB.shot
def go_shot(objs, path, lo, hi, gz, under, pitch=None, az=-125., fill=None, lens=32, **k):
    """River pieces keep the view of the water batches. Crags, hillsides and pipes are seen from outside, the camera looks down at the given pitch."""
    if fill is None and pitch is None: return _shot(objs, path, lo, hi, gz, under, az=az, **k)
    fill = .8 if fill is None else fill; gz = lo[2] if callable(gz) else gz
    if pitch is not None:
        ext = hi - lo; a = math.radians(az); d = A([math.cos(a), math.sin(a)]); edge = abs(ext[0] / 2 * d[1]) + abs(ext[1] / 2 * d[0]); t = 18 / lens
        dist = max((edge + 1.35) / t, ext[2] / 2 / (t * .625)) * fill + abs(ext[0] / 2 * d[0]) + abs(ext[1] / 2 * d[1]); k["eye"] = max(1.65, ext[2] * .3 + dist * math.tan(math.radians(pitch)))
    G_ = bpy.data.objects["PV_Ground"]; old = tuple(G_.scale); G_.scale = (max(old[0], 30.),) * 2 + (1,); core.frame_preview(objs[:1], path, az=az, fill=fill, lens=lens, ground_z=gz, **k); G_.scale = old
WB.shot = go_shot
