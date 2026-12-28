"""River edge of the concept picture: loose round river stones for the shingle, single water-worn boulders, and the thick moss on the courses of the stone bridge that the river keeps wet."""
import cb_bridge as BR
from np_base import *
from orra_core import fbm, warp, sstep, ramp, mix, col, finish, blob, rot, LIME, MOSS, BASALT, TILE_M, register_material
from orra_props import PBuf
from orra_fittings import res
CAT = "Water, shore and wet ground"; A = np.array
def tex_riverstone(out, n=1024):
    """Same texture as in Batch_003."""
    lo, mid, hi, fine = fbm(n, 2, 2, 5, 151), fbm(n, 9, 9, 6, 152, .55), fbm(n, 44, 44, 4, 153, .6), fbm(n, 180, 180, 2, 154)
    vein = 1 - np.abs(warp(fbm(n, 3, 5, 4, 155), mid * .05, lo * .06)); v = sstep(.965, .995, vein) * sstep(0, .3, fbm(n, 4, 4, 3, 156)); band = warp(fbm(n, 2, 26, 4, 157), mid * .03, lo * .08)
    H = lo * .8 + mid * .9 + hi * .35 + fine * .10 + v * .25; t = np.clip(.5 + .40 * lo + .30 * mid + .28 * band + .12 * hi, 0, 1)
    rgb = ramp(t, [(0, (.225, .235, .225)), (.35, (.335, .335, .310)), (.65, (.44, .42, .375)), (1, (.56, .54, .49))]) * (1 + fine * .13 + hi * .08)[..., None]
    rgb = mix(rgb, col(.60, .59, .55), v * .6); alg = sstep(.05, .5, fbm(n, 5, 5, 6, 158, .6)); rgb = mix(rgb, col(.205, .215, .105), alg * .42)
    finish(out, "RiverStone", 1.0, rgb, H, .52 + .10 * mid + .10 * alg)
RSTONE = register_material("M_BM_RiverStone", 1., tex_riverstone)
def vnormals(V, F):
    n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); N = np.zeros_like(V)
    for c in range(3):
        for a in range(3): N[:, a] += np.bincount(F[:, c], n[:, a], len(V))
    return N / np.maximum(np.linalg.norm(N, axis=1), 1e-12)[:, None], n / np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
def split(V, T, m):
    """Midpoint subdivision; m = one value per vertex that is interpolated along."""
    E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); E.sort(1); u, inv = np.unique(E, axis=0, return_inverse=True); inv = inv.ravel(); n, k = len(V), len(T); a, c, d = inv[:k] + n, inv[k:2 * k] + n, inv[2 * k:] + n
    return np.concatenate([V, V[u].mean(1)]), np.concatenate([np.stack(q, 1) for q in ((T[:, 0], a, d), (a, T[:, 1], c), (d, c, T[:, 2]), (a, c, d))]), np.concatenate([m, m[u].mean(1)])
def no_crumbs(P, T, least=.055):
    """Without the loose bits smaller than `least` square metres."""
    if not len(T): return T
    r = np.arange(len(P))
    while True:
        k = r.copy(); q = r[T].min(1); [np.minimum.at(k, T[:, i], q) for i in range(3)]; k = k[k]
        if (k == r).all(): break
        r = k
    a = np.bincount(r[T[:, 0]], np.linalg.norm(np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]), axis=1) / 2, len(P)); return T[a[r[T[:, 0]]] >= least]
def moss_skin(b, src, cond, h, seed, wet=.3, sub=2, only=None):
    """Moss that has grown over the parts of the buffer src wherever cond(centre, normal) holds (method of Batch_051): a skin that lifts off the stone towards its middle and dives under the surface at its edge. Only the moss goes into b."""
    for V, F, M in zip(src.V, src.F, src.M):
        if only and src.mats[int(np.ravel(M)[0])] not in only: continue
        F = np.where(F >= 0, F - F[F >= 0].min(), -1); T = np.concatenate([F[:, :3], F[F[:, 3] >= 0][:, [0, 2, 3]]]) if F.shape[1] == 4 else F; w, inv = np.unique(V.round(5), axis=0, return_inverse=True); T = inv.ravel()[T]; T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]; V = w
        if not len(T): continue
        _, fn = vnormals(V, T); on = cond(V[T].mean(1), fn).astype(float)
        if on.sum() < 3: continue
        n = len(V); cnt = np.maximum(np.bincount(T.ravel(), minlength=n), 1); m = np.bincount(T.ravel(), np.repeat(on, 3), n) / cnt; m = .5 * m + .5 * np.bincount(T.ravel(), np.repeat(m[T].mean(1), 3), n) / cnt; T = T[(m[T] > .30).any(1)]; u, inv = np.unique(T, return_inverse=True)
        if not len(T): continue
        V, T, m = V[u], inv.reshape(-1, 3), m[u]
        for _ in range(sub): V, T, m = split(V, T, m)
        N, _ = vnormals(V, T); g = sstep(.40, .85, m); lump = .62 + .55 * noise3(V * 8, seed % 997) + .30 * np.abs(noise3(V * 21, seed % 991 + 3)); m = m + .16 * noise3(V * 9, seed % 983 + 7); g = sstep(.40, .85, m); P = V + N * (h * g * np.clip(lump, .15, 1.6) - .016 * (1 - sstep(.34, .52, m)))[:, None]; T = T[(m[T] > .36).any(1)]; T = no_crumbs(P, T)
        if not len(T): continue
        u, inv = np.unique(T, return_inverse=True); P, T, g = P[u], inv.reshape(-1, 3), g[u]; _, f = vnormals(P, T); a = np.abs(f).argmax(1); q = P[T]; uv = np.where((a == 0)[:, None, None], q[..., [1, 2]], np.where((a == 1)[:, None, None], q[..., [0, 2]], q[..., [0, 1]])) / TILE_M[MOSS]
        b.add(P, T, uv, np.clip(np.stack([np.full(len(P), wet), .3 + 0 * g, np.clip(.75 - .7 * g, 0, 1), .42 + .25 * noise3(P * 2.3, 5)], 1), 0, 1), MOSS)
def cushions(b, P, N, n, seed, r0, r1):
    """Round cushions that sit on the moss: P, N = points and directions to choose from."""
    g = np.random.default_rng(key_seed(seed, "cu"))
    for i, j in enumerate(g.integers(0, len(P), n)):
        r = r0 + (r1 - r0) * g.random() ** 1.6; d = nrm(N[j] + A([0, 0, .25])); s = nrm(np.cross(d, A([.31, .17, .9]))); R = np.stack([s, np.cross(d, s), d], 1)
        blob(b, P[j] - d * r * .10, (r, r * g.uniform(.7, 1), r * g.uniform(.40, .62)), MOSS, key_seed(seed, "c", i), 3 if r > .080 else 2, amp=.26, freq=2.1, R=R, flat_bottom=-.35, moss=.3, wet=.25, grime=.25)
def n_(c, f, s): return noise3(c * f, s)
def mat_sheet(b, surf, s0, s1, z0, z1, top, seed, step=.042, h=.060, block_=None):
    """One closed moss mat over the courses: surf(s, z) = smooth outline of the stonework, top(s) = height the moss reaches there. Its rim dives behind the faces of the stones. Returns points and directions for cushions."""
    S, Z_ = np.meshgrid(np.linspace(s0, s1, int((s1 - s0) / step) + 2), np.linspace(z0, z1, int((z1 - z0) / step) + 2), indexing="ij"); P = surf(S, Z_); e = 1e-3; ds, dz = surf(S + e, Z_) - surf(S - e, Z_), surf(S, Z_ + e) - surf(S, Z_ - e); N = nrm(np.cross(ds, dz)); q = P.reshape(-1, 3); f = lambda k, i: noise3(q * k, seed % 900 + i).reshape(S.shape)
    m = (top(S) - Z_) + .20 * f(1.6, 1) + .12 * f(4.2, 2) + .05 * f(13, 3); m = np.minimum(m, .50 - .55 * np.clip(f(1.9, 4) - .10, 0, 1)); m = m if block_ is None else np.minimum(m, block_(P)); m = np.minimum(m, np.minimum(S - s0, s1 - S) * 1.2 + .06); g = sstep(.0, .22, m); lump = np.clip(.60 + .75 * f(5.5, 5) + .55 * np.abs(f(12, 6)) + .22 * f(27, 7), .10, 2.0); Q = P + N * ((h * lump + .022) * g - .045 * (1 - sstep(-.02, .06, m)))[..., None]
    gs, gz = np.gradient(m, S[:, 0], Z_[0]); rim = (m < -.004); a = np.where(rim, np.clip((-.004 - m) / np.maximum(gs ** 2 + gz ** 2, .25), 0, None), 0); far = np.maximum(np.hypot(a * gs, a * gz) / (1.45 * step), 1); S2, Z2 = np.clip(S + a * gs / far, s0, s1), np.clip(Z_ + a * gz / far, z0, z1)          # rim points slide onto the edge line, else the edge is a flight of steps
    P2 = surf(S2, Z2); Q = np.where(rim[..., None], P2 - N * .045, Q)
    I = np.arange(S.size).reshape(S.shape); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); keep = (m.reshape(-1)[F] > -.004).any(1); F = F[keep]; u, inv = np.unique(F, return_inverse=True); F = inv.reshape(-1, 4); uv = (np.stack([S, Z_], -1).reshape(-1, 2)[u] + .012 * np.stack([f(6, 8), f(6, 9)], -1).reshape(-1, 2)[u]) / TILE_M[MOSS]; Qf, gf, lf = Q.reshape(-1, 3)[u], g.reshape(-1)[u], lump.reshape(-1)[u]
    b.add(Qf, F, uv[F], np.clip(np.stack([.12 + .5 * sstep(-4.75, -5.0, Qf[:, 2]), .35 + 0 * gf, np.clip(1.05 - .75 * gf * lf, 0, 1), .45 + .30 * noise3(Qf * 1.7, 5)], 1), 0, 1), MOSS); k = np.nonzero((gf > .8) & (Qf[:, 2] > -5.02))[0]; return Qf[k], N.reshape(-1, 3)[u][k]
def bridge_moss(desc, sheets, cond, n, sub, view, notes, close):
    def fn(seed):
        b = PBuf(); P, N = (np.concatenate(q) for q in zip(*[mat_sheet(b, *a[:5], a[5], key_seed(seed, "m", i), block_=a[6]) for i, a in enumerate(sheets)])); cushions(b, P, N, n, seed, .030, .085)
        moss_skin(b, getattr(BR, desc[1])(key_seed("ORRA-1116", desc[0]))["buf"], cond, .034, seed, sub=sub, only=(LIME,)); return res(b, pivot="same as the bridge piece it belongs to: start of that piece on the centre line, z = 0 at the road", view=view, close=close, notes=notes)
    return fn
def nose(side):
    """Outline of the battered pier nose (cb_bridge.pier): way s along it, height z."""
    X0, NOSE, zt = .98, 1.95, -3.62; K = A([(-X0 - .02, 0.), (-X0 - .02, .82), (-.52, NOSE - .20), (.52, NOSE - .20), (X0 + .02, .82), (X0 + .02, 0.)]); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]
    def surf(s, z): f = .13 * (zt - z); u, v = np.interp(s, d, K[:, 0]) * (1 + f), np.interp(s, d, K[:, 1]) * (1 + .75 * f); return np.stack([1. + u if side < 0 else 1. - u, side * (BR.YB - .02 + v), z], -1)
    return surf, d[-1]
def flank(side):
    def surf(s, z): return np.stack([s if side < 0 else 6. - s, side * (BR.YB + BR.batter(z)), z], -1)
    return surf
def rag(level, a, k): return lambda s: level + a * np.sin(1.7 * s + k) + .6 * a * np.sin(4.1 * s + 2.3 * k)
def on_pier(c, n): o = c[:, :2] - np.stack([np.ones(len(c)), np.sign(c[:, 1]) * (BR.YB + .30)], 1); out = (n[:, :2] * o).sum(1) / np.maximum(np.linalg.norm(o, axis=1), 1e-6); return (np.abs(c[:, 1]) > BR.YB + .12) & (out > .30) & (n[:, 2] < .93) & (n[:, 2] > -.2) & (c[:, 2] > -4.0) & (c[:, 2] < -2.3) & (n_(c, 1.9, 23) + .30 * (n[:, 2] > .3) > .42)
def on_abutment(c, n): return (np.abs(c[:, 1]) > BR.YB - .02) & (n[:, 1] * np.sign(c[:, 1]) > .30) & (n[:, 2] < .93) & (n[:, 2] > -.2) & ~((c[:, 1] < 0) & (np.abs(c[:, 0] - 3.55) < 1.0) & (c[:, 2] < -2.6)) & (c[:, 2] > -3.9) & (c[:, 2] < -1.35) & (n_(c, 1.7, 33) + .32 * (n[:, 2] > .5) > .44)
RV = {**BR.RV, "fill": 1.0}; NS = [nose(s) for s in (-1, 1)]; door = lambda P: 1.1 * (np.abs(P[..., 0] - 3.55) - 1.28)
pier_moss = bridge_moss(("StoneBridge_RiverPier_LowPyramid", "pier"), [(f, .06, L - .06, -5.32, -3.62, rag(-4.28, .16, i), None) for i, (f, L) in enumerate(NS)], on_pier, 70, 2, RV, "Thick moss for the low pyramid pier of the stone bridge (ORRA-1116_StoneBridge_RiverPier_LowPyramid): one closed mat on the courses that the river keeps wet, about 70 cm above the water with a ragged edge, small mats on the pyramid. Put it at the same place, with the same turn and the same scale as the pier. Water line at z = -5.0. Without it the pier is clean.", dict(at=(1., -BR.YB - 2.0, -4.3), dist=2.6, az=-118, pitch=8))
abut_moss = bridge_moss(("StoneBridge_BatteredAbutment_BronzeDoor", "abutment"), [(flank(-1), .32, 5.97, -5.32, -3.3, rag(-4.36, .18, 4), door), (flank(1), .03, 5.68, -5.32, -3.3, rag(-4.30, .16, 7), None)], on_abutment, 60, 1, {**RV, "az": -118, "fill": .98}, "Moss for the battered abutment with the bronze door (ORRA-1116_StoneBridge_BatteredAbutment_BronzeDoor): mat along the foot with a ragged edge, small mats on the wall and on the sloping coping. The door and its niche stay free. Put it at the same place, with the same turn and the same scale as the abutment.", dict(at=(1.6, -BR.YB - .6, -4.2), dist=2.6, az=-112, pitch=6))
def stone_at(b, x, y, r, seed, sub, sink=.34, flat=(.50, .74), mat=None, amp=.10, moss=.10, wet=0.):
    g = np.random.default_rng(key_seed(seed, "rk")); mat = mat or (RSTONE, RSTONE, RSTONE, RSTONE, LIME, BASALT)[int(g.integers(6))]; rz = r * g.uniform(*flat); fb = -(1 - 2 * sink) - .30; ry = r * g.uniform(.66, .95); R = rot("z", g.uniform(0, 6.283)) @ rot("x", g.normal(0, .10)) @ rot("y", g.normal(0, .10))
    blob(b, (x, y, rz * (1 - 2 * sink)), (r, ry, rz), mat, seed, sub, amp=amp, freq=1.05, R=R, flat_bottom=fb, spin=False, moss=moss, wet=wet, grime=.45); return rz * 2 * (1 - sink), ry
def spread(seed):
    """Loose stones without a ground sheet."""
    b = PBuf(); g = np.random.default_rng(seed); P = []; ex = lambda x, y: (x / 2.05) ** 2 + (y / 1.45) ** 2 + .30 * math.sin(2.3 * x + .8) * math.sin(2.9 * y - .4)
    for n, r0, r1, sub in ((9, .17, .29, 4), (34, .085, .16, 3), (185, .032, .08, 2)):
        k = t = 0
        while k < n and t < 9000:
            t += 1; r = r0 + (r1 - r0) * g.random() ** 1.7; x, y = g.uniform(-2.1, 2.1), g.uniform(-1.5, 1.5); lim = 1. if r > .08 else .80 + .35 * g.random()
            if ex(x, y) > lim or any(math.hypot(x - u, y - v) < .86 * (r + q) for u, v, q in P): continue
            stone_at(b, x, y, r, key_seed(seed, "s", sub, k), sub); P.append((x, y, r)); k += 1
    return res(b, [box_hull(x - r * .8, x + r * .8, y - r * .8, y + r * .8, -.03, r * .72) for x, y, r in P[:9]], pivot="middle of the spread at ground level; the stones are sunk by a third", view=dict(az=-60, eye=1.1, fill=.95), close=dict(at=(.2, -.3, .06), dist=1.3), notes="228 loose round river stones, 6 to 58 cm long, on 4 x 3 m, without a ground sheet: lay it on any shingle, bank or river bed, turn it with the slope. Several of them, turned by odd angles and overlapping, make a shingle bank. Only the nine largest stones have collision.")
def tide(b, z, up, amount=1.):
    """Dark wet band at the foot of a stone that stands in the river, with a pale dry line above it."""
    def fn(V, C): C = C.copy(); q = V[:, 2] + .035 * noise3(V * 5, 61); w = sstep(z + up, z, q); C[:, 0] = np.maximum(C[:, 0], amount * w); C[:, 2] = np.clip(C[:, 2] - .3 * np.exp(-((q - z - up * 1.3) / .05) ** 2), 0, 1); return C
    return b.paint(fn)
def mossy(b, seed, cond, h, n, r): src = PBuf(); src.V, src.F, src.M, src.mats = list(b.V), list(b.F), list(b.M), list(b.mats); k = len(b.V); moss_skin(b, src, cond, h, seed, sub=2); V, F = zip(*[(v, f[:, :3] - f[:, :3].min()) for v, f in zip(b.V[k:], b.F[k:])]) if len(b.V) > k else ((), ()); [cushions(b, v, vnormals(v, f)[0], max(1, n // len(V)), key_seed(seed, i), *r) for i, (v, f) in enumerate(zip(V, F))]
def boulder(seed):
    b = PBuf(); g = np.random.default_rng(seed); top, ry = stone_at(b, 0, 0, .78, key_seed(seed, 1), 5, .26, (.60, .62), RSTONE, .095, .05); [stone_at(b, x, y, r, key_seed(seed, 9, i), 3) for i, (x, y, r) in enumerate(((.74, -.42, .13), (.86, -.18, .08), (-.70, .46, .11), (-.82, -.30, .15), (-.60, -.52, .07)))]; tide(b, .05, .14); mossy(b, seed, lambda c, n: (n[:, 2] > .25) & (c[:, 2] > top * .45) & (n_(c, 1.9, 41) + .25 * c[:, 1] > .02), .026, 14, (.03, .075))
    return res(b, [disc_hull(.62, -.10, top * .80, 12)], pivot="middle of the boulder at ground or bed level; it is sunk by a quarter", view=dict(az=-55, eye=1.0, fill=.72), close=dict(at=(.1, -.45, .35), dist=1.2), notes="River boulder that the water has worn round, 1.5 m long, %.2f m high, dark wet band at its foot, moss on the back of its head, five small stones caught beside it. Turn and scale it (0.6 to 1.4) for more of them." % top)
def trio(seed):
    b = PBuf(); H = []
    for i, (x, y, r, f) in enumerate(((-.34, .06, .44, .62), (.36, -.12, .31, .70), (.13, .42, .25, .58), (.60, .30, .12, .6), (-.72, -.34, .10, .6), (.02, -.42, .085, .6), (.74, -.02, .07, .6))): t, _ = stone_at(b, x, y, r, key_seed(seed, i), 4 if r > .2 else 3, .30, (f, f + .04), RSTONE if i % 3 else LIME, .11, .10); H += [disc_hull(r * .78, -.06, t * .82, 10, (x, y))] if r > .2 else []
    tide(b, .03, .10); mossy(b, seed, lambda c, n: (n[:, 2] > .30) & (c[:, 2] > .20) & (n_(c, 2.6, 51) + .3 * c[:, 1] > .10), .020, 9, (.025, .055))
    return res(b, H, pivot="middle of the group at ground or bed level", view=dict(az=-58, eye=.9, fill=.74), close=dict(at=(0, -.2, .15), dist=1.0), notes="Three water-worn stones of 0.5 to 0.9 m with four small ones, lying close together as a river leaves them; wet band at the foot, a little moss. For the edge of the shingle and shallow water.")
ROWS = ((1156, "RiverStones_LooseSpread4m", spread), (1156, "RiverBoulder_WaterWorn", boulder), (1156, "RiverStones_WaterWornGroup", trio), (1116, "StoneBridge_RiverMoss_PierLowPyramid", pier_moss), (1116, "StoneBridge_RiverMoss_AbutmentBronzeDoor", abut_moss))
