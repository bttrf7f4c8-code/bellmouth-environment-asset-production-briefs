"""Moss curtains for the lip of the spring cave: thin hanging tongues with a coat of fine shoots, threads that hang lower, ferns at the lip."""
from under_base import *
import orra_core as core
from orra_core import MOSS, noise3, fbm3, sstep, TILE_M
from cs_green import fernbush
from orra_props import PBuf
A = np.array; Z = A([0, 0, 1.])
def tongue(b, x, y, w, L, t, seed):
    """One hanging tongue of moss, front towards -Y: flattened cross section, lumpy, pointed at its end."""
    g = np.random.default_rng(seed); nu, nv = 14, 22; v = np.linspace(-.10, 1, nv); a = np.arange(nu) * 2 * np.pi / nu; V_, A_ = np.meshgrid(v, a, indexing="ij"); ww = w / 2 * np.interp(v, [-.10, 0, .18, .55, .85, 1.], [.80, 1.05, 1., .72, .34, .03]); tt = t * np.interp(v, [-.10, 0, .2, .6, .9, 1.], [.7, 1., 1.05, .75, .35, .03]); sx = g.normal(0, .05) * L * v ** 2 + .03 * np.sin(v * 5 + g.uniform(0, 6)); P = np.stack([x + sx[:, None] + ww[:, None] * np.cos(A_), y + .3 * tt[:, None] + tt[:, None] * np.sin(A_), -V_ * L], -1); N = nrm(np.stack([np.cos(A_) / np.maximum(ww, .01)[:, None], np.sin(A_) / np.maximum(tt, .01)[:, None], 0 * A_], -1)); lum = fbm3(P.reshape(-1, 3) * 9, seed % 91, 3).reshape(A_.shape); P = P + N * (lum * .055 * np.minimum(1, ww / .06)[:, None])[..., None]
    I = np.arange(nu * nv).reshape(nv, nu); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4)[:, ::-1]; s_ = np.concatenate([a, [2 * np.pi]]) * w / 2 / TILE_M[MOSS]; uv = np.stack([np.stack([s_[:-1], s_[1:], s_[1:], s_[:-1]], -1)[None].repeat(nv - 1, 0), np.stack([-v[:-1], -v[:-1], -v[1:], -v[1:]], -1)[:, None].repeat(nu, 1) * L / TILE_M[MOSS]], -1).reshape(-1, 4, 2)[:, ::-1]; C = np.stack([.35 + .5 * V_.clip(0, 1), .75 + 0 * V_, np.clip(.30 - .8 * lum, .05, .9), .5 + .3 * lum], -1).reshape(-1, 4); q = core.Buf(); q.add(P.reshape(-1, 3), F, uv, np.clip(C, 0, 1), MOSS); b.merge(q)
    fur(b, P, N, v, w, L, g); ph = g.random()
    for i in range(int(2 + 7 * w)):                      # thin threads that hang lower than the cushion, each with a few drops of green
        px = x + g.uniform(-.42, .42) * w; l = L * g.uniform(.7, 1.16); q_ = np.stack([px + .012 * np.sin(np.linspace(0, 4, 6) + i), np.full(6, y - .01 + g.normal(0, .02)), -np.linspace(.2, 1, 6) * l], 1); u = np.sort(g.uniform(.05, 1, int(l / .010))); pp = np.stack([np.interp(u, np.linspace(0, 1, 6), q_[:, c]) for c in range(3)], 1); k = len(pp); leaves(b, pp, nrm(-Z + g.normal(0, .30, (k, 3))), nrm(A([0, -1., .1]) + g.normal(0, .5, (k, 3))), g.uniform(.020, .038, k), g.uniform(.004, .007, k), CELL["needle_pine"], LEAF2, .08, [0, -1., .2], .5, .20, .45 * u, ph, g.random(k))
GREENS = ("needle_pine", "grass_river", "needle_pine", "hedge", "fern")
def fur(b, P, N, v, w, L, g, dens=4300):
    """Coat of short hanging shoots over the front and the sides of a tongue: they lie like wet hair, longer towards the point."""
    nv, nu = P.shape[:2]; e = np.linalg.norm(P[1:] - P[:-1], axis=2)[:, :, None] * np.linalg.norm(np.roll(P, -1, 1) - P, axis=2)[:-1, :, None]; W_ = (e[..., 0] * (N[:-1, :, 1] < .45)).ravel(); m = int(dens * W_.sum() + 60); c = g.choice(len(W_), m, p=W_ / W_.sum()); r, k = c // nu, c % nu; a, t = g.random(m)[:, None], g.random(m)[:, None]; k2 = (k + 1) % nu
    p = (P[r, k] * (1 - a) + P[r, k2] * a) * (1 - t) + (P[r + 1, k] * (1 - a) + P[r + 1, k2] * a) * t; n = nrm(N[r, k] * (1 - a) + N[r, k2] * a); vv = np.clip(v[r] + t[:, 0] * (v[1] - v[0]), 0, 1); d = nrm(-Z * 1.0 + n * g.uniform(.05, .42, m)[:, None] + g.normal(0, .16, (m, 3))); S_ = g.uniform(.040, .085, m) * (.9 + .5 * vv); patch = noise3(p * 7. + 1.7, 311)
    leaves(b, p + n * g.uniform(-.004, .010, m)[:, None], d, nrm(n + Z * .15 + g.normal(0, .25, (m, 3))), S_, g.uniform(.007, .013, m), A([CELL[q] for q in GREENS])[np.clip(((patch * .9 + .5 + g.normal(0, .18, m)) * len(GREENS)).astype(int), 0, len(GREENS) - 1)], LEAF2, .12, n, .65, np.clip(.45 - .45 * vv + g.normal(0, .10, m), .02, .8), .05 + .35 * vv, .3, g.random(m))
def curtain(seed, W_, Lm, ferns, n):
    b = PBuf(); g = np.random.default_rng(seed); xs = np.linspace(-W_ / 2 + .10, W_ / 2 - .10, n) + g.normal(0, .03, n); tips = []
    for i, x in enumerate(xs):
        w = W_ / n * g.uniform(1.25, 1.9); L = Lm * g.uniform(.34, 1.0) * (1 - .35 * abs(2 * x / W_) ** 2); y = g.uniform(-.05, .06); tongue(b, x, y, w, L, g.uniform(.06, .10), key_seed(seed, i)); tips.append((x, y, -L))
    for i in range(ferns): fernbush(b, (g.uniform(-.42, .42) * W_, -.07, -g.uniform(.02, .20)), key_seed(seed, "f", i) % 99991, 5, g.uniform(.34, .55), 9, -math.pi / 2)
    return res(b, pivot="middle of the lip it hangs from, front towards -Y; the upper 0.10 to 0.15 m belong inside the rock", view=dict(az=-70, fill=.80, ground_z=-1.9), close=dict(at=(0, -.05, -.45 * Lm), dist=.95, az=-80, pitch=6))
def wide(seed): return dict(curtain(seed, 2.1, 1.45, 5, 15), notes="Curtain of moss, 2.1 m wide, tongues up to 1.45 m long, with five ferns. For the lip of ORRA-1127_SpringGrotto_Overhang and other wet ledges; set several side by side at different heights. The tips sway in the wind layer.")
def narrow(seed): return dict(curtain(seed, 1.0, .80, 3, 8), notes="Short curtain of moss, 1.0 m wide, 0.8 m long, with three ferns. Fills the gaps between the wide ones.")
