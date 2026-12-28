"""Small parts of the water sets: turf lips, ferns, grass spots, lily pads (same functions as Batch_033)."""
from water_base import *
import water_base as WB
from geo_kit import moss_mat, hairs, strand, smin, smax, bell, box_w, ell, one, tri_split, pick_faces, TUFA, SALT, FRESH, DRYSILT, DRYEARTH, PEAT, SILVER, SUNLIME, SHELL
def turf_lip(b, P, D, seed, w=.16, hang=.055, t=.08, bury=True):
    """Ragged turf edge hanging over the water. P = points along the bank crest, D = unit direction to the water at each point."""
    P, D = A(P, float), A(D, float); n = len(P); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; j = np.clip(1 + 1.1 * n2(0 * s, s, 2.6, seed, 3), .25, 1.9)[:, None]; e = sstep(0, .25, s) * sstep(0, .25, s[-1] - s) if bury else 1 + 0 * s
    pr = A([(-w, -.014), (-w * .5, .012), (-.01, .016), (hang * .75, .002), (hang, -.028), (hang * .5, -.058), (-.045, -t)]); u = pr[None, :, 0] * np.where(pr[None, :, 0] > 0, j, 1.); v = pr[None, :, 1] * (.8 + .3 * j) - .05 * (1 - e)[:, None]
    T = np.gradient(P, axis=0); left = (T[:, 0] * D[:, 1] - T[:, 1] * D[:, 0]).mean() > 0; X, Y, H = P[:, :1] + D[:, :1] * u, P[:, 1:2] + D[:, 1:2] * u, P[:, 2:3] + v; k = np.repeat(np.where(np.arange(6) < 4, 0, 1)[None], n - 1, 0); C = vcol(X, np.where(pr[None, :, 1] < -.02, .5, .05), .45 + .4 * n2(X, Y, 2.2, seed + 1, 2), np.where(pr[None, :, 1] < -.02, .85, .3), .5)
    if not left: X, Y, H, k, C = X[:, ::-1], Y[:, ::-1], H[:, ::-1], k[:, ::-1], C[:, ::-1]
    return pfield(b, X, Y, H, C, [GRASS, EARTH], k, uv="box")
def lip_run(b, s0, s1, side, yb, zfn, seed, mp=None, step=.06, **k):
    """Turf lip along a channel between two stations; yb(s) = bank line, side = +1 left bank, -1 right bank."""
    s = np.linspace(s0, s1, int((s1 - s0) / step) + 2); y = A([yb(q) for q in s]); m = [(a, c, 0.) if mp is None else mp(a, c) for a, c in zip(s, y)]; P = np.stack([[q[0] for q in m], [q[1] for q in m], [z_at(zfn, a, c + side * .05) for a, c in zip(s, y)]], 1); h = A([q[2] for q in m]); D = np.stack([np.sin(h) * side, -np.cos(h) * side, 0 * h], 1); return turf_lip(b, P, D, seed, **k)
def fern(b, p, seed, n=8, L=.26):
    q = PBuf(); g = np.random.default_rng(seed); az = np.arange(n) * 2 * np.pi / n + g.uniform(-.3, .3, n)
    for k in range(n): c = arc(np.zeros(3), az[k], g.uniform(.35, .75), g.uniform(.5, 1.), L * g.uniform(.7, 1.15), 7); blades(q, c[:1], A([az[k]]), A([g.uniform(.45, .8)]), A([g.uniform(.6, 1.1)]), A([L * g.uniform(.8, 1.15)]), A([.045 * L / .26]), CELL["fern"], key_seed(seed, k), 5)
    q.xform(np.eye(3), A(p, float)); return b.merge(q)
def grass_rng(x0, x1, ylo, yhi): return lambda g: (g.uniform(x0, x1), g.choice([-1, 1]) * g.uniform(ylo, yhi))
def pad(b, c, r, seed, lift=.004):
    """Floating lily pad with its notch."""
    g = np.random.default_rng(seed); n = 15; t = np.linspace(.14, 2 * np.pi - .14, n); a = g.uniform(0, 6.28); q = A([0., .55, 1.]); rr = r * q[None] * (1 + .04 * np.sin(5 * t + a))[:, None]; X, Y = c[0] + rr * np.cos(t + a)[:, None], c[1] + rr * np.sin(t + a)[:, None]; Z = c[2] + lift + A([0., .002, .005])[None] * (1 + .8 * np.sin(3 * t + a))[:, None]; V = np.stack([X, Y, Z], -1).reshape(-1, 3); k = np.arange(n - 1)[:, None] * 3 + np.arange(2)[None]; k = k.ravel(); F = np.stack([k, k + 1, k + 4, np.where(k % 3, k + 3, -1)], 1)
    uv = cell_uv(np.full((n * 3, 1), CELL["dock"]), (.52 + .30 * (q[None] * np.cos(t)[:, None])).reshape(-1, 1), (.24 * (q[None] * np.sin(t)[:, None])).reshape(-1, 1)).reshape(-1, 2); return b.add(V, F, uv[np.maximum(F, 0)], np.tile([0, 0, .15, g.random()], (len(V), 1)), ATLAS, n=(0, 0, 1.), w=(.1, g.random()))
