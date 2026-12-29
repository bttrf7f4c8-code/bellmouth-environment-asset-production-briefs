"""Vehicle shapes and materials for Batch_015: plank hulls, spoked wheels, springs, narrow-gauge track. Everything is drawn by code; no outside images.

Boats: +X is the bow, z = 0 is the waterline. Land vehicles: +X is forward, z = 0 is the ground. Track: +X along the rails, z = 0 is the ground under the ballast."""
import math
import numpy as np
from orra_core import *
from orra_core import finish, fbm, sstep, mix, ramp, col, worley, warp, register_material
from orra_flora import *
from orra_props import *
from orra_plants import path
from orra_fittings import *
from orra_fittings import painted, canvas
from orra_rooms import *
from orra_textiles import *
from orra_textiles import vcol
from orra_cargo import *

# =====================================================================================
# Materials
# =====================================================================================
def tex_railiron(out, n=1024):
    """Rolled iron with a brown, dry rust skin, 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 1501), fbm(n, 22, 22, 5, 1502), fbm(n, 160, 160, 3, 1503); pit = sstep(.18, .06, worley(n, 70, 1504)[0]) * (mid > -.05); t = np.clip(.5 + .30 * lo + .25 * mid + .14 * fine, 0, 1); rgb = ramp(t, [(0, (.080, .052, .040)), (.5, (.190, .105, .066)), (1, (.330, .185, .105))]); finish(out, "RailIron", .5, mix(rgb, col(.055, .042, .036) * np.ones((n, n, 3)), pit * .6), mid * .6 + fine * .4 - pit * 1.2, .80 + .08 * mid, .35, ao_px=(2, 5))
def tex_steelworn(out, n=512):
    """Steel polished by wheels, fine lines along U, 0.25 m."""
    lo, mid, f = fbm(n, 3, 4, 4, 1511), fbm(n, 8, 30, 4, 1512), fbm(n, 2, 220, 2, 1513); t = np.clip(.5 + .25 * lo + .2 * mid + .22 * f, 0, 1); rgb = ramp(t, [(0, (.30, .29, .28)), (.5, (.46, .455, .445)), (1, (.60, .595, .585))]); r = sstep(.30, .55, mid + .5 * lo); finish(out, "SteelWorn", .25, mix(rgb, col(.24, .15, .10) * np.ones((n, n, 3)), r * .5), f * .25 + mid * .15, .30 + .10 * mid + .25 * r, .95 - .4 * r, ao_px=(2, 4))
def tex_ballast(out, n=2048):
    """Broken track stone, 3 to 5 cm, over finer chippings, 1 m."""
    wx, wy = fbm(n, 30, 30, 3, 1521) * 7, fbm(n, 30, 30, 3, 1522) * 7; F1, F2, I = (warp(q, wx, wy) for q in worley(n, 25, 1523)); G1, G2, J = worley(n, 62, 1524); K1, K2, K = worley(n, 95, 1525); lo, fine = fbm(n, 5, 5, 4, 1526), fbm(n, 210, 210, 3, 1527)
    big = sstep(.03, .20, F2 - F1) * (I > .10); top = 13 * big * (.55 + .45 * I) + 5.0 * big * (K - .5) * sstep(.0, .25, K2 - K1); small = 6 * sstep(.02, .30, G2 - G1) * (.4 + .6 * J); H = np.maximum(top, small) + fine * .5; on = top > small; t = np.where(on, (I * 7.31) % 1, (J * 5.17) % 1); t = np.clip(t + .10 * lo + .12 * fine + .10 * (K - .5), 0, 1)
    rgb = ramp(t, [(0, (.105, .103, .102)), (.35, (.185, .175, .165)), (.62, (.290, .262, .228)), (.85, (.375, .345, .300)), (1, (.300, .205, .150))]); rgb = rgb * (.45 + .55 * sstep(.5, 7., H))[..., None]; finish(out, "TrackBallast", 1., rgb, H, .86 - .10 * fine, 0., ao_k=.55)
BALLAST = register_material("M_BM_TrackBallast", 1., tex_ballast)
RAILI = register_material("M_BM_RailIron", .5, tex_railiron); STEELW = register_material("M_BM_SteelWorn", .25, tex_steelworn)
RED = register_material("M_BM_PaintRedClay", 1., painted("PaintRedClay", 1521, [(0, (.215, .062, .040)), (.5, (.350, .115, .075)), (1, (.480, .195, .130))], .40))
WK = {**OK, "r": .006, "grime": .6}
def nrm_rows(a): a = A(a, float); return a / np.maximum(np.linalg.norm(a, axis=-1), 1e-9)[..., None]

# =====================================================================================
# Boats
# =====================================================================================
class Hull:
    """Lines of a boat. t = 0 stern .. 1 bow, q = 0 keel .. 1 sheer, s = -1 / +1 side (+1 = port, +Y)."""
    def __init__(h, L, B, free, draft, sheer=(.10, .28), rocker=(.10, .25), stern=.72, bowr=.55, fine=(.62, .58), flare=.0, stem_rake=.10, stern_rake=.05, full=(.62, 1.05)):
        h.L, h.B, h.free, h.draft, h.sheer, h.rocker, h.stern, h.fine, h.flare, h.sr, h.ar, h.full, h.bowr = L, B, free, draft, sheer, rocker, stern, fine, flare, stem_rake, stern_rake, full, bowr
    def beam(h, t):
        t = np.asarray(t, float); aft = h.stern + (1 - h.stern) * np.sin(np.clip(t / .46, 0, 1) * np.pi / 2) ** .9; fwd = np.clip(1 - np.clip((t - .46) / .54, 0, 1) ** 2.2, 0, None) ** h.fine[0]; return h.B / 2 * np.where(t < .46, aft, fwd)
    def zs(h, t): t = np.asarray(t, float); return h.free + h.sheer[0] * np.clip((.42 - t) / .42, 0, 1) ** 2 + h.sheer[1] * np.clip((t - .42) / .58, 0, 1) ** 2.1
    def zk(h, t): t = np.asarray(t, float); return -h.draft + h.rocker[0] * np.clip((.35 - t) / .35, 0, 1) ** 2 + h.rocker[1] * np.clip((t - .62) / .38, 0, 1) ** 2.4
    def pt(h, t, q, s=1, out=0.):
        """Point on the outside of the planking, moved outward by `out`."""
        t, q = np.broadcast_arrays(np.asarray(t, float), np.asarray(q, float)); b_, zs, zk = h.beam(t), h.zs(t), h.zk(t); v = np.clip((t - .55) / .45, 0, 1) ** 1.3; e1 = h.full[0] + (1.25 - h.full[0]) * v; e2 = h.full[1] + (.95 - h.full[1]) * v; a = q * np.pi / 2; y = b_ * np.sin(a) ** e1 * (1 + h.flare * q * q * v); z = zk + (zs - zk) * (1 - np.cos(a)) ** e2; k = np.clip((z - zk) / np.maximum(zs - zk, 1e-6), 0, 1); x = (t - .5) * h.L + h.sr * np.clip((t - .75) / .25, 0, 1) ** 2 * (k - .5) * 2 - h.ar * np.clip((.2 - t) / .2, 0, 1) ** 2 * (k - .5) * 2; P = np.stack([x, s * y, z], -1)
        return P + h.nrm(t, q, s) * np.asarray(out)[..., None] if np.any(out) else P
    def nrm(h, t, q, s=1):
        e = 1e-3; t, q = np.broadcast_arrays(np.asarray(t, float), np.asarray(q, float)); t0, t1, q0, q1 = np.clip(t - e, 0, 1), np.clip(t + e, 0, 1), np.clip(q - e, .004, 1), np.clip(q + e, .006, 1); n = nrm_rows(np.cross(h.pt(t1, q, s) - h.pt(t0, q, s), h.pt(t, q1, s) - h.pt(t, q0, s))); return n * np.where((n[..., 1:2] * s) < -1e-6, -1, 1)
    def q_at(h, t, z):
        """Girth position where the planking reaches height z."""
        q = np.linspace(0, 1, 201); return float(np.interp(z, h.pt(np.full(201, t), q)[:, 2], q))
    def half(h, t, z): return float(h.pt(t, h.q_at(t, z))[1])
def planks(b, h, n, mat, seed, t=.016, lap=.010, nt=34, rows=3, t0=.0, t1=1., q0=.03, mats=None, clinker=True):
    """Strakes on both sides: lapped (clinker) or flush with a fine seam (carvel). Real thickness, so the boat can be seen from inside. mats: material per strake."""
    T = np.r_[np.linspace(t0, .8, nt - 10), np.linspace(.8, t1, 11)[1:]]; qs = np.linspace(q0, 1, n + 1)
    for s in (-1, 1):
        for k in range(n):
            a, c = qs[k], qs[k + 1]; ov = (c - a) * (.16 if clinker else -.012); q = np.linspace(a - (ov if clinker else 0), c + min(0, ov), rows); w = np.linspace(1, 0, rows); G = np.stack([h.pt(T, np.full(len(T), max(x, .004)), s, (lap * v if clinker else 0.) + t / 2) for x, v in zip(q, w)], 1); m = mats[k] if mats else mat; n_ = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); slab_grid(b, G if n_[1] * s > 0 else G[:, ::-1], t, m, key_seed(seed, s, k), grime=.35 + .25 * (k < n * .4))
    for s in (-1, 1): G = np.stack([h.pt(T, np.full(len(T), x), s, t / 2) for x in (.0001, .0035, q0 * .55, qs[0] if clinker else qs[0] - .012 * (qs[1] - qs[0]))], 1); n_ = np.cross(G[1, 1] - G[0, 1], G[0, 2] - G[0, 1]); slab_grid(b, G if n_[1] * s > 0 else G[:, ::-1], t, mats[0] if mats else mat, key_seed(seed, s, "garboard"), grime=.60)      # garboard strake: closes the hull between the keel and the first strake
    return b
def transom(b, h, mat, seed, t=.030, q0=.02, tt=0.):
    """Flat stern board cut to the section at t = tt."""
    q = np.linspace(q0, 1, 13); P = h.pt(np.full(13, tt), q, 1); xm = P[:, 0]; ax = unit(P[-1] * [1, 0, 1] - P[0] * [1, 0, 1]); O = A([P[0, 0], 0, P[0, 2]]); hgt = (P - O) @ ax; poly = [(y, z) for y, z in zip(P[:, 1], hgt)]; top = hgt[-1] + .025; full = [(-y, z) for y, z in poly[::-1]][:0] + poly + [(poly[-1][0] * .5, top), (0, top + .012), (-poly[-1][0] * .5, top)] + [(-y, z) for y, z in poly[::-1]]; full = [p for i, p in enumerate(full) if i == 0 or math.dist(p, full[i - 1]) > 1e-4]; nx = unit(np.cross(Y, ax)); nx = nx if nx[0] < 0 else -nx; e = -Y if np.cross(-Y, ax) @ nx > 0 else Y; full = full if e[1] > 0 else [(-y, z) for y, z in full][::-1]; return prism(b, full, (O + nx * .004, np.stack([e, ax, nx], 1)), t, mat, seed)
def rail_along(b, h, q, s, w, t_, mat, seed, out=.0, up=.0, t0=0., t1=1., n=40, flatup=True):
    """Timber that follows the planking at girth q: gunwale, rubbing strake, inwale (negative out)."""
    T = np.linspace(t0, t1, n); P = h.pt(T, np.full(n, q), s) + Z * up; N = h.nrm(T, np.full(n, max(q - .02, .01)), s); N = nrm_rows(N * [1, 1, 0]) if flatup else N; P = P + N * out; return sweep(b, P, N, np.repeat(Z[None], n, 0), w, t_, mat, seed, 8, 5., .5)
def frames(b, h, ts, w, d, mat, seed, q1=.97, inset=.002, n=15, floor=True):
    """Ribs inside the planking, port to starboard in one piece."""
    for i, t in enumerate(ts): q = np.r_[np.linspace(q1, .05, n), np.linspace(.05, q1, n)]; s = np.r_[np.ones(n), -np.ones(n)]; P = A([h.pt(t, a, c) for a, c in zip(q, s)]); N = A([h.nrm(t, max(a, .05), c) for a, c in zip(q, s)]); N[n - 1:n + 1] = nrm_rows(N[n - 1:n + 1] * [1, .35, 1]); P = P - N * (d / 2 + inset); sweep(b, P, np.repeat(X[None], 2 * n, 0), N, w, d, mat, key_seed(seed, i), 6, 6., .5)
    return b
def stem(b, h, w, d, mat, seed, up=.10, keel=True, n=16):
    """Stem timber at the bow and, joined to it, the keel."""
    q = np.linspace(.0, 1, n); P = h.pt(np.full(n, 1.), q, 1) * [1, 0, 1]; T_ = nrm_rows(np.gradient(P, axis=0)); N = np.cross(T_, Y); N = N if N[n // 2][0] > 0 else -N; P = P + N * d * .15; P = np.vstack([P, P[-1] + T_[-1] * up]); N = np.vstack([N, N[-1:]]); sweep(b, P, np.repeat(Y[None], len(P), 0), N, w, d, mat, seed, 8, 5., .5)
    if keel: t = np.linspace(.0, .995, 30); K = np.stack([h.pt(t, 0 * t + .0, 1)[:, 0], 0 * t, h.zk(t) - d * .28], 1); sweep(b, K, np.repeat(Y[None], 30, 0), nrm_rows(np.cross(np.gradient(K, axis=0), Y)), w, d * 1.05, mat, seed + 1, 8, 5., .6)
    return b
def thwart(b, h, t, z, w, th, mat, seed, inset=.012):
    """Seat board from side to side, its ends cut to the planking."""
    x0, x1 = (h.pt(t, .8)[0] - w / 2), (h.pt(t, .8)[0] + w / 2); tt = lambda x: np.clip(x / h.L + .5, 0, 1); y0, y1 = h.half(tt(x0), z) - inset, h.half(tt(x1), z) - inset; return prism(b, [(x0, -y0), (x1, -y1), (x1, y1), (x0, y0)], (A([0, 0, z + th]), np.eye(3)), th, mat, seed, uvang=np.pi / 2)
def floorboards(b, h, t0, t1, z, n, w, mat, seed, gap=.012, th=.014, inset=.02, **k):
    """Boards lying lengthways on the frames, shortened where the hull gets narrow."""
    for i in range(n):
        y = (i - (n - 1) / 2) * (w + gap); T = np.linspace(t0, t1, 41); ok = [t for t in T if h.half(t, z) - inset > abs(y) + w / 2]
        if len(ok) > 3: beam(b, ((ok[0] - .5) * h.L, y, z + th / 2), ((ok[-1] - .5) * h.L, y, z + th / 2), w, th, mat, key_seed(seed, i), **{**WK, **k})
    return b
def hull_hulls(h, n=5, t0=0., t1=1., out=.03, top=None):
    """Convex collision blocks along the boat, closed at the sheer (or at `top`)."""
    e = np.linspace(t0, t1, n + 1); H = []
    for a, c in zip(e[:-1], e[1:]): P = [tuple(h.pt(t, q, s, out)) for t in (a, c) for q in (.02, .35, .7, 1.) for s in (-1, 1)]; H.append([p if top is None else (p[0], p[1], min(p[2], top)) for p in P])
    return H
def hull_shell(h, n=5, wall=.09, floor=None, t0=0., t1=1.):
    """Collision for an open boat: bottom blocks up to `floor`, then side walls."""
    e = np.linspace(t0, t1, n + 1); H = []; z = lambda t: floor if floor is not None else h.zk(t) + .18
    for a, c in zip(e[:-1], e[1:]):
        H.append([tuple(h.pt(t, q, s, .02)) for t in (a, c) for q in (.02, h.q_at(t, z(t)) * .6, h.q_at(t, z(t))) for s in (-1, 1)])
        for s in (-1, 1): H.append([tuple(h.pt(t, q, s, o)) for t in (a, c) for q in (h.q_at(t, z(t)), (1 + h.q_at(t, z(t))) / 2, 1.) for o in (.02, -wall)])
    return H

# =====================================================================================
# Wheels and running gear
# =====================================================================================
def spoked_wheel(b, c, R, seed, n=12, w=.050, mat=OILED, felloe=.062, hubr=.080, hubl=.20, axis=Y, dish=.018, spoke=.026):
    """Cart wheel: turned hub with two iron rings, tapered spokes, felloes with joints, iron tyre."""
    q = PBuf(); r1 = R - .009; r0 = r1 - felloe; lathe(q, [(0, -hubl / 2), (hubr * .62, -hubl / 2), (hubr * .72, -hubl * .36), (hubr, -hubl * .16), (hubr, hubl * .16), (hubr * .72, hubl * .36), (hubr * .60, hubl / 2), (0, hubl / 2)], n=26, mat=mat, seed=seed, closed=False, along=True, grime=.7)
    for z in (-hubl * .40, hubl * .40): lathe(q, [(hubr * .62, z - .012), (hubr * .775, z - .012), (hubr * .775, z + .012), (hubr * .62, z + .012)], n=26, mat=IRON, seed=seed)
    rnd(q, [(0, 0), (hubr * .42, 0), (hubr * .42, .014), (hubr * .30, .026), (0, .028)], (0, 0, hubl / 2 - .001), IRON, seed, 20)
    for i in range(n): a = (i + .5) * 2 * np.pi / n; d = A([math.cos(a), math.sin(a), 0]); p0, p1 = d * hubr * .90 + Z * dish * .2, d * (r0 + .012) + Z * dish; L = np.linalg.norm(p1 - p0); lathe(q, [(0, 0), (spoke * .62, 0), (spoke * .68, L * .12), (spoke * .50, L * .45), (spoke * .46, L * .8), (spoke * .52, L), (0, L)], p0, unit(p1 - p0), 9, mat, key_seed(seed, i), closed=False, along=True, grime=.6)
    m = max(4, n // 2)
    for i in range(m): a = np.linspace(i * 2 * np.pi / m + .004, (i + 1) * 2 * np.pi / m - .004, 9); P = np.stack([(r0 + r1) / 2 * np.cos(a), (r0 + r1) / 2 * np.sin(a), 0 * a + dish], 1); sweep(q, P, np.repeat(Z[None], 9, 0), np.stack([np.cos(a), np.sin(a), 0 * a], 1), w, r1 - r0, mat, key_seed(seed, "f", i), 8, 6., .7)
    lathe(q, [(r1 - .001, dish - w / 2 - .001), (R - .002, dish - w / 2 - .001), (R, dish - w / 2 + .004), (R, dish + w / 2 - .004), (R - .002, dish + w / 2 + .001), (r1 - .001, dish + w / 2 + .001)], n=n * 5, mat=IRON, seed=seed, grime=.8); return b.merge(q.xform(basis(unit(axis)), A(c, float)))
def leaf_spring(b, c, L, H, w, seed, n=4):
    """Elliptic half spring under a wagon: c = middle, lying along X, ends up."""
    for k in range(n): l = L * (1 - .22 * k); x = np.linspace(-l / 2, l / 2, 13); P = np.stack([x, 0 * x, H * (2 * x / L) ** 2 - k * .0085], 1) + A(c, float); sweep(b, P, np.repeat(Y[None], 13, 0), nrm_rows(np.cross(np.gradient(P, axis=0), Y)), w, .0078, IRON, key_seed(seed, k), 6, 6., .8)
    block(b, (.050, w * 1.25, .008 * n + .020), A(c, float) + A([0, 0, -.0043 * (n - 1)]), mat=IRON, seed=seed, r=.003, step=.05, amp=.0004); return b

# =====================================================================================
# Narrow-gauge track: 760 mm, rail head 0.28 m above the ground
# =====================================================================================
GAUGE, RTOP = .760, .280
RP = [(-.040, 0), (.040, 0), (.040, .006), (.010, .014), (.006, .024), (.006, .056), (.021, .062), (.023, .070), (.022, .079), (.0, .081), (-.022, .079), (-.023, .070), (-.021, .062), (-.006, .056), (-.006, .024), (-.010, .014), (-.040, .006)]
def rail(b, C, seed, taper=None, mat=RAILI, head=True):
    """One rail along the points C (middle of the foot). taper: width factor per point for switch blades. The running face is a thin strip of worn steel."""
    C = A(C, float); n = len(C); T_ = nrm_rows(np.gradient(C, axis=0, edge_order=2)); S_ = nrm_rows(np.cross(Z, T_)); f = np.ones(n) if taper is None else A(taper, float); P = A(RP); m = len(P); V = (C[:, None] + S_[:, None] * (P[None, :, 0] * f[:, None])[..., None] + Z * P[None, :, 1:2]).reshape(-1, 3); I = np.arange(n * m).reshape(n, m); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; pr = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([P, P[:1]]), axis=0), axis=1))]; i, j = np.meshgrid(np.arange(n - 1), np.arange(m), indexing="ij"); i, j = i.ravel(), j.ravel(); o = np.random.default_rng(seed).random(2)
    F = F if np.cross(V[J[0, 0]] - V[I[0, 0]], V[I[1, 0]] - V[I[0, 0]])[2] < 0 else F[:, ::-1]; ij = np.stack([(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)], 0); U = np.stack([np.stack([L[a], pr[c]], -1) for a, c in ij], 1); U = U if (F[:, 0] == I[:-1].ravel()).all() else U[:, ::-1]; b.add(V, F, U / TILE_M[mat] + o, vcol(V, seed, .6), mat)
    for e, sgn in ((0, -1), (n - 1, 1)):                                                      # sawn ends: foot, web and head as three convex pieces
        q = (P * [f[e], 1]); pcs = [[0, 1, 2, 3, 15, 16], [3, 4, 5, 13, 14, 15], [5, 6, 7, 8, 9, 10, 11, 12, 13]]
        for pc in pcs: W = C[e] + S_[e] * q[pc][:, :1] + Z * q[pc][:, 1:]; k = len(pc); fa = A([(0, a, a + 1, -1) for a in range(1, k - 1)], int); nn = np.cross(W[1] - W[0], W[2] - W[0]); fa = fa if nn @ (T_[e] * sgn) > 0 else fa[:, [0, 2, 1, 3]]; b.add(W, fa, (q[pc] / TILE_M[mat] + o)[np.where(fa >= 0, fa, fa[:, :1])], vcol(W, seed, .6), mat)
    if head: w = .034 * f; G = np.stack([C + S_ * (w / 2 * s)[:, None] + Z * (.0815 - .0004 * abs(s)) for s in (-1, 0, 1)], 1); nn = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); slab_grid(b, G if nn[2] > 0 else G[:, ::-1], .0016, STEELW, seed + 1, grime=.1)
    return b
def offset(C, d): C = A(C, float); T_ = nrm_rows(np.gradient(C, axis=0, edge_order=2)); return C + nrm_rows(np.cross(Z, T_)) * np.asarray(d)[..., None]
def sleeper(b, p, yaw, L, seed, w=.20, h=.125): R = rot("z", yaw); d = R @ Y; beam(b, A(p, float) - d * L / 2 + Z * h / 2, A(p, float) + d * L / 2 + Z * h / 2, w, h, TIMBER, seed, step=(.12, .07, .06), r=.012, amp=.004, chips=.010, grime=.8); return b
def chair(b, p, yaw, seed):
    """Iron plate with two spikes under a rail."""
    R = rot("z", yaw); p = A(p, float); block(b, (.115, .150, .010), p + Z * .005, R=R, mat=RAILI, seed=seed, r=.002, step=.08, amp=.0003); [(block(b, (.018, .018, .020), p + R @ A([sx * .032, sy * .048, .018]), R=R, mat=RAILI, seed=seed, r=.003, step=.03, amp=.0002), block(b, (.022, .030, .008), p + R @ A([sx * .032, sy * .040, .024]), R=R, mat=RAILI, seed=seed, r=.002, step=.03, amp=.0002)) for sx, sy in ((-1, 1), (1, -1))]; return b
def fishplate(b, p, yaw, seed, L=.32):
    """Joint bars on both sides of the web with four bolts."""
    R = rot("z", yaw); p = A(p, float)
    for s in (-1, 1): block(b, (L, .010, .036), p + R @ A([0, s * .0125, .040]), R=R, mat=RAILI, seed=seed + s, r=.002, step=.10, amp=.0003); [bolt(b, p + R @ A([x, s * .0175, .040]), R @ Y * s, .0085, seed) for x in (-.115, -.045, .045, .115)]
    return b
def ballast(b, C, seed, w0=1.62, w1=2.30, h=.165, stones=260, size=(.020, .042), extra=None, cell=.075):
    """Bed of broken stone under the track along the centre line C: a lumpy shoulder plus loose stones pressed into it. extra = widening on the +Y side per point (switches).
    The first and last section are the same on every piece, so pieces join without a step."""
    C = A(C, float); ex = np.zeros(len(C)) if extra is None else A(extra, float); L0 = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; n = max(6, int(round(L0[-1] / cell)) + 1); L = np.linspace(0, L0[-1], n); T0 = nrm_rows(np.gradient(C, axis=0, edge_order=2)); at_ = lambda M, s: np.stack([np.interp(s, L0, M[:, k]) for k in range(3)], -1); C, T_, ex = at_(C, L), nrm_rows(at_(T0, L)), np.interp(L, L0, ex); S_ = nrm_rows(np.cross(Z, T_)); g = np.random.default_rng(seed); wide = lambda y, e: y + e * np.clip((y + w0 / 2) / w0, 0, 1)
    ky, kz = [-w1 / 2, -w1 / 2 + .10, -w0 / 2, -w0 / 2 + .10, 0, w0 / 2 - .10, w0 / 2, w1 / 2 - .10, w1 / 2], [0, .055, h - .012, h, h - .004, h, h - .012, .055, 0]; m = int(round(w1 / cell)) + 1; Y_ = np.linspace(-w1 / 2, w1 / 2, m); Z_ = np.interp(Y_, ky, kz)
    y = wide(Y_[None], ex[:, None]); P = C[:, None] + S_[:, None] * y[..., None] + Z * Z_[None, :, None]; f = lambda Q, o: .017 * noise3(Q * 8.5 + o, 1) + .012 * np.abs(noise3(Q * 17 + o, 2)) + .006 * noise3(Q * 33 + o, 3); o = g.uniform(-40, 40, 3); d = f(P.reshape(-1, 3), o).reshape(n, m); e0 = f(np.stack([0 * Y_, Y_, Z_], 1), A([3.1, 7.7, 1.3])); w = np.clip(np.minimum(L, L[-1] - L) / .22, 0, 1)[:, None]; d = d * w + e0[None] * (1 - w); edge = np.clip((w1 / 2 - np.abs(Y_)) / .09, 0, 1); V = P + Z * (d * edge)[..., None]; V[..., 2] = np.maximum(V[..., 2], 0)
    G = V; V = G.reshape(-1, 3); I = np.arange(n * m).reshape(n, m); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); nn = np.cross(V[F[0, 1]] - V[F[0, 0]], V[F[0, 2]] - V[F[0, 0]]); F = F if nn[2] > 0 else F[:, ::-1]; UV = np.stack([np.repeat(L, m), y.ravel()], 1) / TILE_M[BALLAST]; c = vcol(V, seed, .4); c[:, 2] = np.clip(c[:, 2] * .5 - d.ravel() * 14 + .15, 0, 1); b.add(V, F, UV[F], c, BALLAST)
    for k, sgn in ((0, -1), (n - 1, 1)):                                                      # end faces: strips from the top line down to the ground
        q = G[k]; W = np.vstack([q, q * [1, 1, 0]]); fa = A([(a, a + 1, m + a + 1, m + a) for a in range(m - 1) if max(q[a, 2], q[a + 1, 2]) > .001]); r = fa[len(fa) // 2]; nn = np.cross(W[r[1]] - W[r[0]], W[r[2]] - W[r[0]]); fa = fa if nn @ (T_[k] * sgn) > 0 else fa[:, ::-1]; u = np.stack([(W - C[k]) @ S_[k], W[:, 2]], 1) / TILE_M[BALLAST]; b.add(W, fa, u[fa], vcol(W, seed, .6), BALLAST)
    for i in range(stones):
        s = g.uniform(.02, .98) * (n - 1); y_ = g.uniform(.02, .98) * (m - 1); a, c_ = int(s), int(y_); p = G[a, c_] * (1 - s + a) * (1 - y_ + c_) + G[a + 1, c_] * (s - a) * (1 - y_ + c_) + G[a, c_ + 1] * (1 - s + a) * (y_ - c_) + G[a + 1, c_ + 1] * (s - a) * (y_ - c_); r = g.uniform(*size); blob(b, p + Z * r * .18, (r * g.uniform(.8, 1.3), r * g.uniform(.7, 1.1), r * g.uniform(.5, .8)), (LIME, BASALT, GRIT)[i % 3], key_seed(seed, i), 1, .15, facet=.45, grime=.6)
    return b
def track(b, C, seed, spacing=.60, joints=(True, True), stones=260, slen=1.40):
    """Ballast, sleepers, two rails with plates and spikes along the centre line C."""
    C = A(C, float); ballast(b, C, seed, stones=stones); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; n = int(round(L[-1] / spacing)); T_ = nrm_rows(np.gradient(C, axis=0, edge_order=2)); zf = RTOP - .0823; g = np.random.default_rng(seed)
    for i in range(n): s = (i + .5) * L[-1] / n; c = A([np.interp(s, L, C[:, a]) for a in range(3)]); t = unit([np.interp(s, L, T_[:, a]) for a in range(3)]); yaw = math.atan2(t[1], t[0]); sleeper(b, c + Z * (zf - .0102 - .125), yaw + g.normal(0, .006), slen * g.uniform(.985, 1.015), key_seed(seed, "s", i)); [chair(b, c + rot("z", yaw) @ A([0, sy * (GAUGE + .046) / 2, 0]) + Z * (zf - .0100), yaw, key_seed(seed, "c", i, sy)) for sy in (-1, 1)]
    for sy in (-1, 1): rail(b, offset(C, np.full(len(C), sy * (GAUGE + .046) / 2)) + Z * zf, key_seed(seed, "r", sy))
    return b
WHITE = register_material("M_BM_PaintBoneWhite", 1., painted("PaintBoneWhite", 961, [(0, (.44, .415, .355)), (.5, (.585, .56, .49)), (1, (.695, .675, .61))], .42))
def emblem(b, c, s, n, seed, mat=BRASS):
    """House mark of the travel set, our own: a ring with a low sun over two waves. s = radius."""
    n = unit(n); u = Z if abs(n[2]) < .9 else Y; e = np.cross(u, n); M = np.stack([e, u, n], 1); q = PBuf(); a = np.linspace(0, 2 * np.pi, 41)[:-1]; tube(q, np.stack([s * np.cos(a), s * np.sin(a), 0 * a + s * .03], 1), s * .055, mat, 6, seed, closed=True); h = np.linspace(0, np.pi, 15); prism(q, [(s * .34 * math.cos(t), s * .02 + s * .34 * math.sin(t)) for t in h], (A([0, 0, s * .08]), np.eye(3)), s * .08, mat, seed)
    for t in np.linspace(.35, np.pi - .35, 5): beam(q, (s * .44 * math.cos(t), s * (.02 + .44 * math.sin(t)), s * .04), (s * .66 * math.cos(t), s * (.02 + .66 * math.sin(t)), s * .04), s * .07, s * .05, mat, seed, **IK)
    for y0, w in ((-.22, .84), (-.50, .66)): x = np.linspace(-w, w, 21); P = np.stack([x * s, s * (y0 + .07 * np.sin(x * 8.2)), 0 * x + s * .05], 1); sweep(q, P, np.cross(Z, nrm_rows(np.gradient(P, axis=0))), np.repeat(Z[None], 21, 0), s * .085, s * .06, mat, seed, 6, 4.)
    return b.merge(q.xform(M, A(c, float)))
def camber(b, x0, x1, hy, z, rise, t, mat, seed, nx=9, ny=13, over=0., wave=0.):
    """Arched roof skin along X: z at the eaves, z + rise at the ridge."""
    y = np.linspace(-1, 1, ny); G = A([[(x, v * (hy + over), z + rise * (1 - v * v) - .0 + wave * math.sin(x * 9 + v * 4)) for v in y] for x in np.linspace(x0, x1, nx)]); nn = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); return slab_grid(b, G if nn[2] > 0 else G[:, ::-1], t, mat, seed, grime=.45, moss=.05)
def glazed(b, p0, p1, z0, z1, n, seed, mat=OILED, post=.060, dep=.055, glass=True, bars=1, sill=True):
    """Row of n window lights between two points on a wall line, z0..z1: posts, sill, head, glazing bars, glass."""
    p0, p1 = A(p0, float), A(p1, float); e = p1 - p0; L = np.linalg.norm(e); e = e / L; w = L / n; K = {**OK, "r": .005}; nn = unit(np.cross(e, Z)); f = lambda s, z: p0 + e * s + Z * (z - p0[2])
    for i in range(n + 1): s = np.clip(i * w, post / 2, L - post / 2); beam(b, f(s, z0), f(s, z1), dep, post, mat, key_seed(seed, i), up=e, **K)
    for i in range(n):
        a, c = max(i * w, 0) + post * (.5 if i else 1), min((i + 1) * w, L) - post * (.5 if i < n - 1 else 1); [beam(b, f(a, z), f(c, z), dep * .8, .045, mat, key_seed(seed, "h", i, z), **K) for z in (z0 + .022, z1 - .022)]; [beam(b, f(a + (c - a) * (k + 1) / (bars + 1), z0 + .044), f(a + (c - a) * (k + 1) / (bars + 1), z1 - .044), .022, .022, mat, key_seed(seed, "b", i, k), up=e, **K) for k in range(bars)]
        if glass: g0, g1 = f(a - .006, z0 + .036), f(c + .006, z1 - .036); prism(b, [(0, 0), (c - a + .012, 0), (c - a + .012, z1 - z0 - .072), (0, z1 - z0 - .072)], (g0 + nn * .003, np.stack([e, Z, nn], 1)), .005, PANE, seed)
    return b
def luggage(b, c, L, W, H, yaw, seed, mat=LEATHER, straps=2, handle=True, corners=True):
    """Travel case standing on its long side or lying: c = middle underneath, W = depth, H = height."""
    q = PBuf(); block(q, (L, W, H), (0, 0, H / 2 + .004), mat=mat, seed=seed, r=.014, step=(.08, .06, .05), amp=.0015, grime=.45); beam(q, (-L / 2 - .001, 0, H * .62), (L / 2 + .001, 0, H * .62), W + .004, .008, STOVE, seed, **IK)
    for i in range(straps): x = (i - (straps - 1) / 2) * L * .54; strap_round(q, (x, 0, H / 2 + .004), W / 2 + .002, H / 2 + .001, .012, X, .030, .0035, LEATHER if mat != LEATHER else STOVE, key_seed(seed, i), np.stack([Y, Z, X], 1)); buckle(q, (x, -W / 2 - .004, H * .80), Z, -Y, .034, seed)
    if corners: [corner_iron(q, (sx * L / 2 + sx * .001, sy * W / 2 + sy * .001, .0035 if sz < 0 else H + .005), sx, sy, sz, .045, seed, BRASS) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    if handle: tube(q, path(seed, [(-.065, -W / 2 - .002, H * .56), (-.060, -W / 2 - .020, H * .55), (0, -W / 2 - .026, H * .53), (.060, -W / 2 - .020, H * .55), (.065, -W / 2 - .002, H * .56)], 0, 16), .0075, LEATHER, 8, seed); [beam(q, (x, -W / 2 - .003, H * .53), (x, -W / 2 - .003, H * .59), .005, .022, BRASS, seed, up=X, **IK) for x in (-.065, .065)]
    return b.merge(q.xform(rot("z", yaw), A(c, float)))

def railjoint(b, p, yaw, seed):
    """Half of a rail joint: two short bars and two bolts per side on the last 16 cm before the end p; the next piece brings the other half. yaw points away from the end into the module."""
    R = rot("z", yaw); p = A(p, float)
    for s in (-1, 1): block(b, (.158, .010, .036), p + R @ A([.080, s * .0125, .040]), R=R, mat=RAILI, seed=seed + s, r=.002, step=.10, amp=.0003); [bolt(b, p + R @ A([x, s * .0175, .040]), R @ Y * s, .0085, seed) for x in (.045, .115)]
    return b
def railwheel(b, c, s, seed, r=.280):
    """Flanged wheel for the 0.76 m track. c = middle of the axle, s = side."""
    k = r / .280; return lathe(b, [(0, .336), (.052, .336), (.058, .352), (.232 * k, .364), (.238 * k, .346), (r + .022, .346), (r + .022, .360), (r + .012, .371), (r + .0012, .374), (r - .0006, .436), (r - .030, .438), (r - .036, .398), (.070, .388), (.058, .446), (.030, .450), (0, .450)], c, Y * s, 48, IRON, seed, closed=False, grime=.8)
