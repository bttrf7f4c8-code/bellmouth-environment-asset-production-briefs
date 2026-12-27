"""ORRA-0527 to 0530 and 1027 to 1030: ridge pieces and rainwater goods, narrow and wide."""
from nw_base import *

# ---------------------------------------------------------------- 0527 narrow ridge for 52 degree roofs
def shell_tile(b, x0, ln, seed, prof, moss=.2, t=.014, collar=(.017, .003), th0=.052, mat=CLAY):
    """One ridge tile: raised collar over the tail of the previous one. prof(g) gives the section grown by g."""
    r = np.random.default_rng(seed); O = np.array([x0, 0, 0]) + r.normal(0, .0015, 3) * (0, 1, 1); R = rot("x", r.normal(0, .010)) @ rot("y", r.normal(0, .004)); q_ = Buf(); K = [.05, moss * r.uniform(.4, 1.3), .5]; sh = r.random()
    for a, c, g0, g1 in ((.0, th0, collar[0], collar[0]), (th0 - .002, ln + .030, collar[1], -.003)):
        o0, o1, inn = np.array(prof(g0)), np.array(prof(g1)), np.array(prof(-t)); m = len(o0); V = np.vstack([np.c_[np.full(m, a), o0], np.c_[np.full(m, c), o1], np.c_[np.full(m, a), inn], np.c_[np.full(m, c), inn]]); i = np.arange(m - 1); q = lambda s, e, f, g: np.stack([s * m + i, e * m + i, e * m + i + 1, s * m + i + 1], 1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(o0, axis=0), axis=1))]
        F = np.vstack([q(0, 1, 0, 0), q(3, 2, 0, 0), q(2, 0, 0, 0), q(1, 3, 0, 0), [[0, 2 * m, 3 * m, m], [m - 1, 2 * m - 1, 4 * m - 1, 3 * m - 1]]])[:, ::-1]; uv = np.vstack([np.c_[np.full(m, a), s], np.c_[np.full(m, c), s], np.c_[np.full(m, a + .02), s + .014], np.c_[np.full(m, c + .02), s + .014]]) / TILE_M[mat] + r.random(2); q_.add(V, F, uv[F], [*K, sh], mat)
    b.merge(q_.xform(R, O)); return sh
def turned_prof(P, n=2):
    P = np.asarray(P, float)
    for _ in range(n): P = np.vstack([P[:1], np.stack([P[:-1] * .75 + P[1:] * .25, P[:-1] * .25 + P[1:] * .75], 1).reshape(-1, 2), P[-1:]])
    return [tuple(p) for p in P]

# ---------------------------------------------------------------- 1030 cast rectangular pipe with hopper and grated drain
CW, CD, CY = .160, .115, -.105                             # width, depth and axis in front of the wall
