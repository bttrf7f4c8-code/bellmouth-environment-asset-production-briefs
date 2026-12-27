"""Rock, sand and wood that the animals of Batch_068 rest on."""
from pose_base import *
import orra_core as core
from orra_flora import EARTH
from small_ages import STONE

def crag(seed, solids, flats, h, mat=STONE, moss=.3, wet=.1, amp=1., cracks=()):
    """Weathered limestone made of smoothly joined lumps. solids = (centre, radii, blend); flats = (point, radius, blend): level places that are worn into the top; cracks = (points, radii): clefts."""
    s = Sculpt(); [s.ball(c, r, k) for c, r, k in solids]
    for p, r, k in flats: s.ball(A(p) + Z * r * .5, (r, r, r * .5), k, neg=True)
    [s.chain(P, r, .008, .35, (0, 1, 0), n=10, col=0) for P, r in ()]; n0 = len(s.p); [s.chain(P, r, max(r) * .6, 1., n=9) for P, r in cracks]; s.p = [(k, q, kk, True if i >= n0 else neg, lo, hi, c) for i, (k, q, kk, neg, lo, hi, c) in enumerate(s.p)]
    fl = lambda P: np.max([near(P, p, (r * .8, r * .8, r * .5), .3) for p, r, _ in flats], 0) if len(flats) else 0 * P[:, 0]; sc = max(max(r) for _, r, _ in solids) / .25
    dsp = lambda P: amp * sc * (1 - .85 * fl(P)) * (.014 * fbm3(P * 7 / sc, seed % 97, 3) + .010 * -np.abs(noise3(P * A([5, 5, 13]) / sc, seed % 89)) + .003 * fbm3(P * 40 / sc, seed % 83, 2))
    D = Body(s, h, 2, disp=dsp); V, F = D.V, D.F; lo = min(0., V[:, 2].min() + .02); F = F[(V[F][..., 2] > -.03 * sc).any(1)]; u = np.unique(F); r = np.full(len(V), -1); r[u] = np.arange(len(u)); V, N, F = V[u].copy(), D.N[u], r[F]; V[:, 2] = np.maximum(V[:, 2], -.03 * sc)
    fn = nrm(np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]])); k = np.abs(fn) ** 2
    for _ in range(14): vs = np.zeros((len(V), 3)); cn = np.zeros(len(V)); [(np.add.at(vs, F[:, i], k), np.add.at(cn, F[:, i], 1)) for i in range(4)]; k = (vs / np.maximum(cn, 1)[:, None])[F].mean(1)      # calm borders between the three projections of the stone texture
    ax = k.argmax(1); U = np.stack([np.where((ax == 0)[:, None], V[F][..., 1], V[F][..., 0]), np.where((ax == 2)[:, None], V[F][..., 1], V[F][..., 2])], -1) / core.TILE_M[mat]
    keep = np.linalg.norm(np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]]), axis=1) > 1e-9; F, U = F[keep], U[keep]; C = np.zeros((len(V), 4)); C[:, 1] = np.clip(moss * 1.6 * sstep(.2, .8, N[:, 2] + .5 * fbm3(V * 8 / sc, 9, 3)), 0, 1); C[:, 0] = np.clip(wet + (.9 - wet) * sstep(.10 * sc, .0, V[:, 2]) * (wet > .1), 0, 1); C[:, 2] = np.clip(.30 + .35 * fbm3(V * 9 / sc, 4, 2) - .3 * N[:, 2], 0, 1); C[:, 3] = .5; b = PBuf(); b.add(V, F, U, C, mat); return b
def onto(b):
    """Height of the surface of buffer b under a point, by the nearest triangles."""
    V, F, _, _, _ = b.arrays(); F = np.vstack([F[:, :3], F[F[:, 3] >= 0][:, [0, 2, 3]]]) if F.shape[1] == 4 else F; T = V[F]; nm = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0])
    def top(x, y):
        a, u, v = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]; d = u[:, 0] * v[:, 1] - u[:, 1] * v[:, 0]; d = np.where(np.abs(d) < 1e-14, 1e-14, d); w = A([x, y]) - a[:, :2]; s = (w[:, 0] * v[:, 1] - w[:, 1] * v[:, 0]) / d; t = (u[:, 0] * w[:, 1] - u[:, 1] * w[:, 0]) / d; k = np.where((s >= 0) & (t >= 0) & (s + t <= 1))[0]
        if not len(k): return None
        z = a[k, 2] + s[k] * u[k, 2] + t[k] * v[k, 2]; j = k[np.argmax(z)]; return A([x, y, z.max()]), nrm(nm[j][None])[0] * (1 if nm[j][2] > 0 else -1)
    return top
GRAVEL = "M_BM_GravelCompacted"
def sandbed(b, seed, rx, ry, h, wet=.5, nr=26, na=80, mat="M_BM_JointGrit", dive=.012, wob=.07):
    """Oval of sand with the surface h(x, y); its rim dives under z = 0."""
    from rest_beasts import patch
    return patch(b, seed, rx, ry, h, mat, wet=lambda x, y: wet + 0 * x, nr=nr, na=na, dive=dive, wob=wob, grime=.12)
def driftlog(b, seed, P, r, wet=.25, k=30, n=64, mat="M_BM_TimberWeathered"):
    """Bleached trunk without bark, worn round by the sea: long drying cracks, branch stumps, broken ends."""
    q = PBuf(); P = path(seed, P, 0, n); P = A(P, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; T = nrm(np.gradient(P, axis=0)); u = unit(np.cross(Z, T[0])); a = np.arange(k + 1) * 2 * np.pi / k; V, U = [], []; rr = np.interp(L / L[-1], np.linspace(0, 1, len(r)), r); g = np.random.default_rng(seed); cr = [(g.uniform(0, 6.28), g.uniform(0, .6), g.uniform(.25, .5), g.uniform(.03, .07)) for _ in range(9)]
    for i in range(n):
        u = unit(u - T[i] * (u @ T[i])); v = np.cross(T[i], u); t = L[i] / L[-1]; f = 1 + .05 * np.sin(2 * a + 3 * t) + .03 * np.sin(3 * a - 5 * t + 1)
        for a0, t0, l, d in cr: w = math.sin(math.pi * np.clip((t - t0) / l, 0, 1)); f = f - d * w * np.exp(-((np.angle(np.exp(1j * (a - a0 - .3 * t)))) / .085) ** 2)
        e = min(t, 1 - t) * L[-1] / rr[i]; f = f * (1 if e > .5 else math.sqrt(max(1 - ((.5 - e) / .5) ** 2, .02)) * .35 + .65); V.append(P[i] + (rr[i] * f)[:, None] * (np.outer(np.cos(a), u) + np.outer(np.sin(a), v))); U.append(np.stack([np.full(k + 1, L[i]), a * rr.mean()], 1) / core.TILE_M[mat])
    i = np.arange(n * (k + 1)).reshape(n, k + 1); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); V, U = np.vstack(V), np.vstack(U); m = len(V); V = np.vstack([V, P[0][None], P[-1][None]]); U = np.vstack([U, [[0, 0]], [[0, 0]]]); F = np.vstack([F, [(j + 1, j, m, -1) for j in range(k)], [((n - 1) * (k + 1) + j, (n - 1) * (k + 1) + j + 1, m + 1, -1) for j in range(k)]]); uv = U[np.where(F < 0, F[:, :1], F)]; e = F[:, 3] < 0; uv[e] = ((V[np.where(F[e] < 0, F[e][:, :1], F[e])] - P[0])[..., [1, 2]]) / core.TILE_M[mat]
    fn = np.cross(V[F[0, 1]] - V[F[0, 0]], V[F[0, 2]] - V[F[0, 0]]); F = F if fn @ (V[F[0, 0]] - P[0]) > 0 else np.where(F[:, 3:] < 0, F[:, [1, 0, 2, 3]], F[:, ::-1]); uv = uv if fn @ (V[F[0, 0]] - P[0]) > 0 else np.where((F[:, 3] < 0)[:, None, None], uv[:, [1, 0, 2, 3]], uv[:, ::-1]); C = np.zeros((len(V), 4)); C[:, 0] = np.clip(wet + .7 * sstep(.06, .0, V[:, 2]), 0, 1); C[:, 2] = .25; C[:, 3] = .5; return b.add(V, F, uv, C, mat)
