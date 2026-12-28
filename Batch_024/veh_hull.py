"""Hull shapes and deck joinery for the boats of Batch_024. +X is the bow, z = 0 the waterline."""
from veh_carts import *

class Pram(Hull):
    """Round hull whose bow ends in a second, smaller transom. bow = width of that transom as a share of the beam."""
    bow = .45
    def beam(h, t):
        t = np.asarray(t, float); aft = h.stern + (1 - h.stern) * np.sin(np.clip(t / .46, 0, 1) * np.pi / 2) ** .9; fwd = h.bow + (1 - h.bow) * np.clip(1 - np.clip((t - .46) / .54, 0, 1) ** 2.2, 0, None) ** h.fine[0]; return h.B / 2 * np.where(t < .46, aft, fwd)
class Chine(Pram):
    """Flat-bottomed hull with straight, flared sides. qc = girth position of the chine, ch = width of the bottom as a share of the beam, dead = rise of the bottom."""
    bow, qc, ch, dead = 0., .40, .70, .015
    def pt(h, t, q, s=1, out=0.):
        t, q = np.broadcast_arrays(np.asarray(t, float), np.asarray(q, float)); bs, zs, zk = h.beam(t), h.zs(t), h.zk(t); bc = bs * h.ch; zc = zk + h.dead; a, c = np.clip(q / h.qc, 0, 1), np.clip((q - h.qc) / (1 - h.qc), 0, 1); y = bc * a + (bs - bc) * c; z = zk + (zc - zk) * a + (zs - zc) * c; k = np.clip((z - zk) / np.maximum(zs - zk, 1e-6), 0, 1); x = (t - .5) * h.L + h.sr * np.clip((t - .75) / .25, 0, 1) ** 2 * (k - .5) * 2 - h.ar * np.clip((.2 - t) / .2, 0, 1) ** 2 * (k - .5) * 2; P = np.stack([x, s * y, z], -1)
        return P + h.nrm(t, q, s) * np.asarray(out)[..., None] if np.any(out) else P
def endboard(b, h, tt, mat, seed, t=.030, qs=None, up=.02, crown=.02):
    """Transom at either end, cut to the section at t = tt, body inside the boat."""
    q = np.linspace(.0, 1, 13) if qs is None else A(qs, float); P = h.pt(np.full(len(q), tt), q, 1); sg = 1 if tt > .5 else -1; tp = P[-1] + unit((P[-1] - P[0]) * [1, 0, 1]) * up; rows = np.vstack([P, tp]); mid = rows[-1] * [1, 0, 1] + unit((P[-1] - P[0]) * [1, 0, 1]) * crown; pts = np.vstack([rows, mid[None], (rows * [1, -1, 1])[::-1]]); pts = A([p for i, p in enumerate(pts) if i == 0 or np.linalg.norm(p - pts[i - 1]) > 1e-4]); pts = pts[:-1] if np.linalg.norm(pts[-1] - pts[0]) < 1e-4 else pts
    ax = unit((P[-1] - P[0]) * [1, 0, 1]); n = np.cross(Y, ax); n = n if n[0] * sg > 0 else -n; O = P[0] * [1, 0, 1]; e = np.cross(ax, n); poly = np.stack([(pts - O) @ e, (pts - O) @ ax], 1); poly = poly if poly_area(poly) > 0 else poly[::-1]; return prism(b, poly, (O + n * .004, np.stack([e, ax, n], 1)), t, mat, seed)
def chine_planks(b, h, nb, ns, matb, mats, seed, t=.018, nt=26, lap=.008):
    """Bottom boards running across, side strakes lapped. mats = material per side strake from the chine up."""
    T = np.linspace(0, 1, nt)
    for i in range(nb): a, c = i / nb, (i + 1) / nb - .0008; tt = np.linspace(a, c, 3); G = np.stack([h.pt(tt, np.full(3, min(abs(q), 1) * h.qc * .995 + .0005), 1 if q >= 0 else -1) for q in np.linspace(-1, 1, 7)], 1); nn = np.cross(G[1, 3] - G[0, 3], G[0, 4] - G[0, 3]); slab_grid(b, G if nn[2] < 0 else G[:, ::-1], t, matb, key_seed(seed, "b", i), grime=.55, swap=True)      # grain along the board
    e = np.linspace(h.qc, 1, ns + 1)
    for s in (-1, 1):
        for k in range(ns): a, c = e[k] - (.018 if k else .012), e[k + 1]; q, w = np.linspace(a, c, 3), np.linspace(1, 0, 3); G = np.stack([h.pt(T, np.full(nt, max(x, .004)), s, lap * v + t / 2) for x, v in zip(q, w)], 1); nn = np.cross(G[1, 1] - G[0, 1], G[0, 2] - G[0, 1]); slab_grid(b, G if nn[1] * s > 0 else G[:, ::-1], t, mats[k], key_seed(seed, s, k), grime=.35 + .2 * (k == 0))
    return b
def chine_frames(b, h, ts, w, d, mat, seed):
    for i, t in enumerate(ts):
        for s in (-1, 1): p0, p1 = h.pt(t, h.qc, s), h.pt(t, .985, s); n = h.nrm(t, .7, s); beam(b, p0 - n * d / 2 - unit(p1 - p0) * .0, p1 - n * d / 2, w, d, mat, key_seed(seed, i, s), up=n, **{**OK, "r": .004})
        y = h.pt(t, h.qc, 1)[1] - .01; z = h.pt(t, h.qc * .5, 1)[2] + d * .5 + .006; beam(b, (float(h.pt(t, .1)[0]), -y, z), (float(h.pt(t, .1)[0]), y, z), w, d, mat, key_seed(seed, "f", i), **{**OK, "r": .004})
    return b
def skeg(b, h, x0, x1, z0, mat, seed, t=.05): """Long keel fin aft: triangle under the bottom."""; return prism(b, [(x0, z0), (x1, float(h.zk(x1 / h.L + .5)) + .01), (x0, float(h.zk(max(x0 / h.L + .5, 0))) + .02)], (A([0, -t / 2, 0]), XZY), t, mat, seed)
def quadwall(b, P0, P1, Q1, Q0, seed, vs=(.45, .90), n=1, mat=None, post=.060, t=.050, bars=0, glass=True, pmat=None, r=.045, wins=True, hbar=0):
    """Joinery wall over four corners (P bottom, Q top; P0 to P1 runs to the right seen from outside), may lean and taper: panel below vs[0], lights up to vs[1], head board above."""
    mat = mat or VARN; pmat = pmat or mat; P0, P1, Q0, Q1 = (A(q, float) for q in (P0, P1, Q0, Q1)); f = lambda a, v: (P0 * (1 - a) + P1 * a) * (1 - v) + (Q0 * (1 - a) + Q1 * a) * v; e = unit(P1 - P0); w_ = unit(np.cross(P1 - P0, (Q0 + Q1) / 2 - (P0 + P1) / 2)); K = {**KV, "r": .006}; L = np.linalg.norm(P1 - P0); H = np.linalg.norm(f(.5, 1) - f(.5, 0)); k = post / 2 / L
    for i in range(n + 1): a = np.clip(i / n, k, 1 - k); beam(b, f(a, 0), f(a, 1), t, post, mat, key_seed(seed, "p", i), up=e, **K)
    for j, v in enumerate((.0, vs[0], vs[1], 1.) if vs[1] < .97 else (0., vs[0], 1.)): v_ = np.clip(v, .032 / H, 1 - .032 / H); beam(b, f(0, v_), f(1, v_), t + .008, .064, mat, key_seed(seed, "r", j), up=unit(f(.5, 1) - f(.5, 0)), **K)
    def quad(a0, a1, v0, v1, off, th, m, key): c = A([f(a0, v0), f(a1, v0), f(a1, v1), f(a0, v1)]); u = np.cross(w_, e); p = np.stack([(c - c[0]) @ e, (c - c[0]) @ u], 1); prism(b, p, (c[0] + w_ * off, np.stack([e, u, w_], 1)), th, m, key_seed(seed, key, a0))
    for i in range(n):
        a0, a1 = i / n, (i + 1) / n; quad(a0, a1, 0, vs[0], .010, .022, pmat, "lo")
        if vs[1] < .97: quad(a0, a1, vs[1], 1, .010, .022, pmat, "hi")
        if glass: quad(a0 + k, a1 - k, vs[0], vs[1], .002, .005, PANE, "gl")
        [beam(b, f(a0 + (a1 - a0) * (j + 1) / (bars + 1), vs[0]), f(a0 + (a1 - a0) * (j + 1) / (bars + 1), vs[1]), t * .5, .024, mat, key_seed(seed, "b", i, j), up=e, **K) for j in range(bars)]; [beam(b, f(a0, vs[0] + (vs[1] - vs[0]) * (j + 1) / (hbar + 1)), f(a1, vs[0] + (vs[1] - vs[0]) * (j + 1) / (hbar + 1)), t * .5, .024, mat, key_seed(seed, "hb", i, j), **K) for j in range(hbar)]
    return f
def railing_pipe(b, P, zs, seed, mat=IRON, r=.016, every=.8):
    """Iron rail along deck points P (foot line) with stanchions; zs = heights of the bars."""
    P = A(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(2, int(round(s[-1] / every)) + 1); at_ = lambda q: A([np.interp(q, s, P[:, k]) for k in range(3)])
    for i, q in enumerate(np.linspace(.02, s[-1] - .02, n)): p = at_(q); rod(b, p, p + Z * max(zs), r * .85, mat, key_seed(seed, i), 10); lathe(b, [(0, 0), (r * 2.4, 0), (r * 2.2, .010), (r * 1.1, .016), (0, .016)], p, Z, 12, mat, seed, closed=False); [blob(b, p + Z * z, (r * 1.7,) * 3, mat, seed, 1, 0.) for z in zs]
    for z in zs: tube(b, P + Z * z, r, mat, 9, key_seed(seed, "z", z))
    return b
def furled(b, p0, p1, R, seed, mat=None, ties=7):
    """Sail rolled on its boom with lashings: lumpy, thicker near the mast (p0)."""
    p0, p1 = A(p0, float), A(p1, float); d = unit(p1 - p0); L = np.linalg.norm(p1 - p0); M = np.stack([d, np.cross(Z, d) / np.linalg.norm(np.cross(Z, d)), np.cross(d, np.cross(Z, d) / np.linalg.norm(np.cross(Z, d)))], 1); n, m = 56, 25; x = np.linspace(0, L, n); a = np.linspace(0, 2 * np.pi, m); tq = (np.arange(ties) + .6) / ties * L; rr = np.interp(x / L, [0, .03, .12, .6, .94, 1], [.4, .85, 1.05, .82, .55, .18]) * R; pin = 1 - .26 * np.exp(-((x[:, None] - tq[None]) / .055) ** 2).sum(1); o = seed % 71
    G = np.zeros((n, m, 3)); nz = noise3(np.stack([np.repeat(x, m) * 2.6, np.tile(np.cos(a), n) * 1.4 + o, np.tile(np.sin(a), n) * 1.4], 1), 5).reshape(n, m); fl = noise3(np.stack([np.repeat(x, m) * 1.3, np.tile(np.cos(a), n) * 3.4 + o, np.tile(np.sin(a), n) * 3.4], 1), 9).reshape(n, m); r_ = (rr * pin)[:, None] * (1 + .20 * nz + .16 * fl); G[..., 0] = x[:, None]; G[..., 1] = r_ * np.cos(a) * .86; G[..., 2] = r_ * np.sin(a) * 1.08 - .05 * R; G[:, -1] = G[:, 0]; G = G @ M.T + p0; c = p0 + d * L / 2; nn = np.cross(G[1, 6] - G[0, 6], G[0, 7] - G[0, 6]); slab_grid(b, G if nn @ (G[0, 6] - p0) > 0 else G[:, ::-1], .005, mat or SAIL, seed, grime=.45)
    for i, q in enumerate(tq): r1 = np.interp(q, x, rr) * .80; loop(b, p0 + d * q - Z * .05 * R, r1, .008, d, ROPE, key_seed(seed, i), 22, 6, squash=1.18); tube(b, path(seed, [p0 + d * q - Z * r1 * 1.1, p0 + d * (q + .03) - Z * (r1 * 1.1 + .09), p0 + d * (q - .01) - Z * (r1 * 1.1 + .17)], 0, 7), .006, ROPE, 5, seed)
    return b
def bitts(b, p, seed, h=.34, r=.055, mat=IRON):
    """Mooring post of a boat with a cap and a cross pin."""
    lathe(b, [(0, 0), (r * 2.1, 0), (r * 2.1, .014), (r * 1.15, .03), (r, .07), (r * .92, h * .70), (r * 1.35, h * .82), (r * 1.4, h * .94), (r * .9, h), (0, h * 1.01)], p, Z, 20, mat, seed, closed=False, grime=.7); return b
def searchlight(b, p, d, seed, R=.10):
    """Lamp in a barrel housing on a fork."""
    q = PBuf(); lathe(q, [(0, -.17), (R * .55, -.165), (R * .95, -.09), (R, .0), (R * 1.09, .004), (R * 1.09, .024), (R * .96, .024), (R * .96, .012), (0, .012)], (0, 0, 0), Z, 28, BRASS, seed, closed=False); lathe(q, [(0, .013), (R * .95, .013), (R * .7, .028), (0, .036)], (0, 0, 0), Z, 24, GLASS, seed, closed=False); lathe(q, [(0, .0125), (R * .5, .0125), (0, .022)], (0, 0, 0), Z, 14, GLOW, seed, closed=False); b.merge(q.xform(basis(unit(d)), A(p, float))); s = unit(np.cross(Z, d)); [rod(b, A(p, float) + s * e * (R + .012), A(p, float) + s * e * (R + .012) - Z * (R + .06), .008, BRASS, seed, 8) for e in (-1, 1)]; rod(b, A(p, float) - s * (R + .014) - Z * (R + .06), A(p, float) + s * (R + .014) - Z * (R + .06), .009, BRASS, seed, 8); return rod(b, A(p, float) - Z * (R + .055), A(p, float) - Z * (R + .17), .014, BRASS, seed, 10)
def mushroom_vent(b, p, r, h, seed, mat=BRASS): return lathe(b, [(0, 0), (r * 1.5, 0), (r * 1.5, .012), (r, .02), (r, h * .66), (r * 1.75, h * .68), (r * 1.8, h * .74), (r * 1.2, h * .93), (0, h)], p, Z, 28, mat, seed, closed=False)
def stern_rudder(b, h, seed, area=((-.55, -.70), (0, -.70), (0, .10), (-.55, .0)), top=.95, tiller=None, mat=OILED):
    xt = float(h.pt(0., .5)[0]); prism(b, area, (A([xt - .07, -.030, 0]), np.stack([X, Z, -Y], 1)), .060, mat, seed, uvang=np.pi / 2); z0 = min(q[1] for q in area); rod(b, (xt - .07, 0, z0 - .03), (xt - .07, 0, top), .026, IRON, seed, 12); [beam(b, (xt - .10, 0, z), (xt + .05, 0, z), .040, .046, IRON, seed, **IK) for z in np.linspace(z0 + .15, max(q[1] for q in area) - .06, 3)]
    if tiller: beam(b, (xt - .13, 0, top - .02), (xt - .07 + tiller, 0, top + .03), .050, .046, OILED, seed + 1, taper=.3, **KV)
    return xt
