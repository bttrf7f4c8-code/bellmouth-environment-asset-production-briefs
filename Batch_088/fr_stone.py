"""Round boulders for dry walls and channel banks: stone shapes, a packing that matches from piece to piece, moss that grows over them."""
from np_base import *
from orra_core import fbm, warp, sstep, ramp, mix, col, finish, blob, rot, field, tube, _ico, LIME, MOSS, BASALT, TILE_M, register_material
from orra_props import PBuf
from orra_plants import tuft
from orra_fittings import res, SOIL
from geo_base import GRASS
A = np.array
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
FIELD = tint_instance(LIME, "FieldStone", (.96, .90, .80))                       # warmer than the dressed limestone
def cobble(b, c, dims, R, seed, sub=3, p=None, keep=-.30, moss=.25, wet=0., mat=None, amp=.075):
    """Rounded boulder that fills its place in a wall: super-ellipsoid with dents. dims = width, depth, height; local -Y looks out; what lies deeper than `keep` (share of the half depth) is left out."""
    g = np.random.default_rng(seed); V, F = _ico(sub); p = p or g.uniform(3.4, 6.5); off = g.uniform(-50, 50, 3); q = np.abs(V) ** p; P = V / (q.sum(1) ** (1 / p))[:, None]
    P = P * (1 + amp * noise3(V * 1.25 + off, 1) + amp * .40 * noise3(V * 3.1 + off, 2))[:, None]; f = g.normal(size=(9, 3)) + A([0, -.5, .15]); f /= np.linalg.norm(f, axis=1)[:, None]
    for n, d in zip(f, g.uniform(.80, 1.06, 9)): e = P @ n - d * (1 + .05 * noise3(V * 2.3 + off, 6)); P = P - np.outer(np.clip(e, 0, None) * .90, n)          # broken, worn faces
    if keep is not None: F = F[(P[F][:, :, 1] < -keep).any(1)]; u, inv = np.unique(F, return_inverse=True); F = inv.reshape(-1, 3); P, V = P[u], V[u]
    h = A(dims, float) / 2; P = P * h; P = P + nrm(V / h) * (.0062 * noise3(P * 17 + off, 4) + .0030 * noise3(P * 43 + off, 5))[:, None]
    t = P[F]; fn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); k = np.abs(fn).argmax(1); sg = np.sign(fn[np.arange(len(F)), k]); a, c_ = (k + 1) % 3, (k + 2) % 3; ii, jj = np.arange(len(F))[:, None], np.arange(3)[None]; mat = mat or (FIELD, FIELD, FIELD, LIME, RSTONE)[int(g.integers(5))]
    U = np.stack([t[ii, jj, a[:, None]] * sg[:, None], t[ii, jj, c_[:, None]]], -1) / TILE_M[mat] + g.random(2) + (k * .37)[:, None, None]; W = P @ A(R).T + A(c, float); up = np.clip((V @ A(R).T)[:, 2], 0, 1); C = np.stack([np.full(len(P), wet), np.clip(moss * (1.2 * up + .9 * noise3(W * 3.6, 7) + .35 * noise3(W * 11, 9)), 0, 1), np.clip(.72 - .62 * up + .12 * noise3(W * 6, 8), 0, 1), np.full(len(P), g.random())], 1)
    b.add(W, F, U, np.clip(C, 0, 1), mat); return W
def pack(L, Z, off, seed, lo=.24, hi=.74, big=3):
    """Stones of a wall face between s = 0 and L in the rows Z: list of (s, z, width, height). A few take two rows. The ends of every row are shifted by off[row], the same at both ends, so that lengths join like any two stones do."""
    g = np.random.default_rng(seed); n = len(Z) - 1; busy = [[] for _ in range(n)]; out = []
    for i in range(big):
        r = int(g.integers(0, n - 1)); w = g.uniform(.50, .74); s0 = L * (i + g.uniform(.15, .55)) / big; q = [(s0 - .30, s0 + w + .30)]
        if s0 < max(off) + .30 or s0 + w > L + min(off) - .30 or any(a < q[0][1] and c > q[0][0] for k in (r, r + 1) for a, c in busy[k]): continue
        [busy[k].append((s0, s0 + w)) for k in (r, r + 1)]; out.append((s0 + w / 2, (Z[r] + Z[r + 2]) / 2, w, Z[r + 2] - Z[r]))
    for r in range(n):
        e = sorted(busy[r]); x = off[r]
        for a, c in e + [(L + off[r], None)]:
            f = a - x; m = max(1, int(round(f / g.uniform(.40, .52)))); w = g.uniform(lo, hi, m); w *= f / w.sum(); s = x + np.r_[0, np.cumsum(w)]; out += [((s[i] + s[i + 1]) / 2, (Z[r] + Z[r + 1]) / 2, w[i], Z[r + 1] - Z[r]) for i in range(m)]; x = c
    return out
def skin(b, fr, L, Z, off, seed, depth=.36, batter=0., wetf=None, mossf=None, sub=3, capd=None, big=3, wob=.03, core=SOIL, core_in=.17, bow=None):
    """Boulder face: fr(s, w, z) -> point, w = out of the wall. Returns the points of the stones for the moss."""
    g = np.random.default_rng(key_seed(seed, "sk")); n = len(Z) - 1; W = []; bend = lambda s: math.sin(np.pi * min(max(s / L, 0), 1))
    def frame(s, z): e = .02; o = fr(s, 0, z); x = nrm(fr(s + e, 0, z) - fr(s - e, 0, z)); return o, np.stack([x, np.cross(UP, x), UP], 1)
    for i, (s, z, w, h) in enumerate(pack(L, Z, off, seed, big=big)):
        k = bend(s); top = z + h / 2 > Z[-1] - .02; dz = wob * k * noise3(A([[s * 1.3, z * 2.0, 0.]]), seed % 91)[0]; d = (capd if top and capd else depth) * g.uniform(.86, 1.12); out_ = g.normal(0, .016) - batter * (Z[-1] - z); hh = h * (g.uniform(.94, 1.20) if top else 1.); o, R = frame(s, z)
        R = R @ rot("y", g.normal(0, .07)) @ rot("x", g.normal(0, .05)) @ rot("z", g.normal(0, .06)); p = fr(s, -batter * (z - Z[-1]) * 0 + out_ - d / 2, z + dz + (hh - h) * .4)
        W.append(cobble(b, p, (w * g.uniform(1.05, 1.11), d, hh * g.uniform(1.07, 1.14)), R, key_seed(seed, "st", i), sub, keep=.12 if not top else -.9, moss=.30 if mossf is None else mossf(z), wet=0 if wetf is None else wetf(z)))
    m = int(L * 11)
    for i in range(m):                                                              # small stones in the joints, a little back
        r = int(g.integers(0, n)); s = g.uniform(.08, L - .08); z = Z[r] + g.normal(0, .02) if r else Z[1]; q = g.uniform(.045, .095); o, R = frame(s, z); cobble(b, fr(s, -batter * (Z[-1] - z) - .075, z), (q * 2.2, q * 1.8, q * 1.5), R @ rot("y", g.uniform(0, 3)), key_seed(seed, "fi", i), 2, moss=.45, wet=0 if wetf is None else wetf(z))
    S_, Q = np.linspace(-.0, L, int(L / .16) + 1), np.linspace(Z[0], Z[-1] - .06, 9); X_, Y_ = np.meshgrid(S_, Q, indexing="ij"); P = A([[fr(s, -batter * (Z[-1] - z) - core_in, z) for z in Q] for s in S_]).reshape(-1, 3); I = np.arange(X_.size).reshape(X_.shape); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); uv = np.stack([X_, Y_], -1).reshape(-1, 2) / TILE_M[core]
    b.add(P, F, uv[F], np.broadcast_to(A([.25 if wetf is None else .7, .55, .85, .4]), (len(P), 4)), core); return W
def _over(b):
    """Everything built so far as a search tree, and the way the faces look."""
    from mathutils.bvhtree import BVHTree
    V, Fc, *_ = b.arrays(); Fc = np.asarray(Fc); T = np.concatenate([Fc[:, :3], Fc[Fc[:, 3] >= 0][:, [0, 2, 3]]]); return BVHTree.FromPolygons(V.tolist(), T.tolist())
def moss_pads(b, fr, spots, seed, r0=.05, r1=.12, lift=.55):
    """Moss that has grown over the stones: patches that follow what lies under them and thin out to nothing at the rim. spots: (s, w, z); lift = how far the patch looks up (0 = straight out of the wall, 1 = up)."""
    g = np.random.default_rng(seed); tree = _over(b); T = TILE_M[MOSS]; nr, na = 5, 15
    for i, (s, w, z) in enumerate(spots):
        r = (r0 + (r1 - r0) * g.random() ** 1.7) * 1.45; c = A(fr(s, w, z), float); o = A(fr(s, w + .1, z), float) - A(fr(s, w, z), float); d = nrm(nrm(o) * (1 - lift) + UP * lift); h = tree.ray_cast(c + d * .30, -d, .60)
        if h[0] is None: continue
        c = A(h[0]); n = A(h[1]); n = n if n @ d > 0 else -n; d = nrm(d * .5 + n * .5); x = nrm(np.cross(d, [.31, .17, .93] if abs(d[2]) < .9 else [1, 0, 0])); y = np.cross(d, x); k1, k2, ph = g.uniform(.12, .30), g.uniform(.06, .16), g.uniform(0, 6.28, 2); sq = g.uniform(.62, 1.); P, U = [], []
        for j in range(nr + 1):
            q = j / nr
            for m in range(na if j else 1):
                a = 2 * math.pi * m / na; e = r * q * (1 + k1 * math.sin(2 * a + ph[0]) + k2 * math.sin(5 * a + ph[1])); X_, Y_ = e * math.cos(a), e * math.sin(a) * sq; p = c + x * X_ + y * Y_; h = tree.ray_cast(p + d * .12, -d, .24); base = A(h[0]) if h[0] is not None else None; P.append((p, base, q)); U.append((X_ / T + i * .37, Y_ / T + i * .21))
        ht = np.array([((ba - c) @ d if ba is not None else -.12) for _, ba, _ in P]);
        I = [[0] * na] + [[1 + (j - 1) * na + m for m in range(na)] for j in range(1, nr + 1)]
        for _ in range(2):                                                             # moss bridges the narrow joints: never deeper than its neighbours by much
            q = ht.copy()
            for j in range(1, nr):
                for m in range(na): v = I[j][m]; around = (ht[I[j][m - 1]] + ht[I[j][(m + 1) % na]] + ht[I[j - 1][m]] + ht[I[j + 1][m]]) / 4; q[v] = max(ht[v], around - .010)
            q[0] = max(ht[0], ht[I[1]].mean() - .008); ht = q
        t = A([r * (.10 + .13 * max(0., min(1., d[2] * 1.4 - .3))) * max(0., 1 - q ** 2.2) - .010 * (q > .99) for _, _, q in P]); V = A([p for p, _, _ in P]) + d * (ht + t + .004 * noise3(A([p for p, _, _ in P]) * 45, i))[:, None]
        F = [(0, I[1][m], I[1][(m + 1) % na], -1) for m in range(na)] + [(I[j][m], I[j + 1][m], I[j + 1][(m + 1) % na], I[j][(m + 1) % na]) for j in range(1, nr) for m in range(na)]; F = A(F); U_ = A(U); b.add(V, F, U_[np.where(F >= 0, F, 0)], np.broadcast_to(A([.25, .35, .30, g.random()]), (len(V), 4)), MOSS)
