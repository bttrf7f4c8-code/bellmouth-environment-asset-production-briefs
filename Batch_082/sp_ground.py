"""Street of the bakery picture: large pale setts, worn smooth by feet and wheels, laid in rows that interlock from plate to plate."""
from go_base import *
from orra_props import *
from orra_fittings import res
import orra_core as core
A = np.array; ROWS_ = (.272, .238, .262, .286, .230, .256, .276, .244, .266, .250, .284, .234, .260, .278, .264); TOOTH = .15
def _sett(b, x0, x1, y0, y1, seed, z=0.):
    """One stone: uneven outline with round corners, the top worn to a low cushion; no underside."""
    g = np.random.default_rng(seed); n = 24; l, w = x1 - x0, y1 - y0; a = np.linspace(0, 2 * math.pi, n, endpoint=False); p = g.uniform(5., 8.); se = lambda t: np.stack([np.sign(np.cos(t)) * np.abs(np.cos(t)) ** (2 / p), np.sign(np.sin(t)) * np.abs(np.sin(t)) ** (2 / p)], 1); O = se(a); P1, P2 = g.uniform(0, 6.28, 2)
    O = O * A([l / 2, w / 2]) * (1 - .018 * np.abs(np.sin(2 * a + P1)) - .014 * np.abs(np.sin(3 * a + P2)))[:, None]; sh = g.normal(0, .02, 2); O[:, 0] += O[:, 1] * sh[0]; O[:, 0] = np.clip(O[:, 0], -l / 2, l / 2); tilt = g.normal(0, .010, 2); top = g.normal(0, .0022) + z; crown = g.uniform(.004, .009)
    R_ = ((1., -.050), (1., -.016), (.985, -.0075), (.945, -.0022), (.60, .0)); V, C = [], []; rnd = g.random(); c = A([(x0 + x1) / 2, (y0 + y1) / 2])
    for r, dz in R_:
        q = O * r; h = top + dz + crown * (.35 - r ** 2) * (dz > -.03) + (q @ tilt) * (dz > -.03) + (.0022 * noise3(np.c_[(q + c) * 13, 0 * q[:, :1]], 7) if dz > -.03 else 0); V.append(np.c_[q + c, np.broadcast_to(h, n)]); C.append(np.stack([0 * a, 0 * a + (.18 if r > .99 else 0.), 0 * a + (.85 if r > .99 else .5 if r > .96 else .16), 0 * a + rnd], 1))
    k = len(V); V = np.vstack(V + [[[*c, top + crown * .35 + .0022 * float(noise3(np.array([[*(c * 13), 0.]]), 7)[0])]]]); C = np.vstack(C + [[[0, 0, .14, rnd]]]); I = np.arange(k * n).reshape(k, n); j = np.roll(I, -1, 1); F = np.vstack([np.stack([I[i], j[i], j[i + 1], I[i + 1]], 1) for i in range(k - 1)] + [np.stack([I[-1], j[-1], np.full(n, k * n), np.full(n, -1)], 1)])
    o = g.random(2); ang = g.integers(0, 4) * math.pi / 2; R = A([[math.cos(ang), -math.sin(ang)], [math.sin(ang), math.cos(ang)]]); uv = (V[:, :2] - c) @ R / core.TILE_M[LIME] + o; uv[:n] += (O / np.maximum(np.linalg.norm(O, axis=1), 1e-9)[:, None]) @ R * .034 / core.TILE_M[LIME]; b.add(V, F, uv[np.where(F >= 0, F, F[:, :1])], np.clip(C, 0, 1), LIME)
def road(which):
    def fn(seed):
        b = PBuf(); g = np.random.default_rng(seed); y = -2.; s = lambda *k: key_seed(seed, *k); prev = []; rows = A(ROWS_) * 4. / sum(ROWS_); n = 0
        for i, h in enumerate(rows):                                      # every other row starts a little later: the plates interlock
            x0 = -2. + (TOOTH if i % 2 else 0.); best = None
            for _ in range(60):
                k = int(round(4. / g.uniform(.31, .37))); w = g.uniform(.24, .44, k); e = np.r_[0, np.cumsum(w)] * 4. / w.sum() + x0; d = min((abs(p - q) for p in e[1:-1] for q in prev), default=1.)
                if best is None or d > best[0]: best = (d, e)
                if d > .055: break
            e = best[1]; prev = list(e[1:-1])
            for j in range(len(e) - 1): _sett(b, e[j] + .005, e[j + 1] - .005, y + .005, y + h - .005, s(i, j)); n += 1
            y += h
        nx, ny = 34, 33; X, Y = np.meshgrid(np.linspace(-2., 2., nx), np.linspace(-2., 2., ny), indexing="ij"); Zb = -.0215 + .0035 * noise3(np.stack([X.ravel() * 7, Y.ravel() * 7, 0 * X.ravel()], 1), 11).reshape(X.shape); Zb[[0, -1]] = -.0215; Zb[:, [0, -1]] = -.0215; I = np.arange(nx * ny).reshape(nx, ny); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); V = np.stack([X, Y, Zb], -1).reshape(-1, 3); b.add(V, F, (V[:, :2] / core.TILE_M[BED])[F], np.tile(A([.1, .35, .4, .5]), (len(V), 1)), BED)
        return res(b, [box_hull(-2., 2., -2., 2., -.08, 0.)], pivot="middle of the plate at road level, rows along X", module=(4, 4, 0), connections=[("start", (-2, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0)), ("left", (0, 2, 0), (0, 1, 0)), ("right", (0, -2, 0), (0, -1, 0))], view=dict(az=-62, eye=1.75, fill=.80, ring=False, ground_z=-.08), close=dict(at=(.2, -.3, 0), dist=1.7, az=-60, pitch=24), notes=f"Street plate 4 x 4 m of {n} pale worn setts, 0.24 to 0.44 m long, joints 10 mm. Every other row is moved by 0.15 m along X, so neighbouring plates interlock: place them exactly 4.00 m apart and never turn one by 90 degrees next to another. The last stones stand 0.15 m past the end; close the end of a street with a kerb or a building. The top lies within 8 mm of z = 0. Versions A and B have different stones and the same rows.")
    return fn
BED = "M_BM_JointGrit"; road_a, road_b = road("a"), road("b")
