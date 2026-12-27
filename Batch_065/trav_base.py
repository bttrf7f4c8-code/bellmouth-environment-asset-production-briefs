"""Shared parts of Batch_065: hull shapes, deck joinery and station iron taken over from Batch_024, running gear, wheels, covers and mended timber for this batch.

Boats: +X is the bow, z = 0 is the waterline. Land vehicles: +X is forward, z = 0 is the ground. Track: +X along the rails."""
from agri_base import *
from orra_core import cap_tris
CAT = "Vehicles and travel scenery"
FE = dict(r=.002, step=.12, amp=.0004, grime=.6)

# ---------------------------------------------------------------- taken over from Batch_024
def wheel_hull(c, R, w, n=10): return [(c[0] + R * math.cos(t), c[1] + s * w / 2, c[2] + R * math.sin(t)) for t in np.arange(n) * 2 * np.pi / n for s in (-1, 1)]
def rope_coil_hang(b, c, n, seed, R=.10, turns=5):
    """Coil of rope hanging on a peg; n = direction away from the wall."""
    q = PBuf(); a = np.linspace(0, turns * 2 * np.pi, turns * 26); rr = R + .010 * np.sin(a * .21); tube(q, np.stack([rr * np.cos(a), rr * 1.35 * np.sin(a), .012 * np.sin(a * .37) + .013 * a / (2 * np.pi)], 1), .0085, ROPE, 7, seed); return b.merge(q.xform(basis(unit(n)), A(c, float)))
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
    for i in range(nb): a, c = i / nb, (i + 1) / nb - .0008; tt = np.linspace(a, c, 3); G = np.stack([h.pt(tt, np.full(3, min(abs(q), 1) * h.qc * .995 + .0005), 1 if q >= 0 else -1) for q in np.linspace(-1, 1, 7)], 1); nn = np.cross(G[1, 3] - G[0, 3], G[0, 4] - G[0, 3]); slab_grid(b, (G if nn[2] > 0 else G[:, ::-1]).swapaxes(0, 1), t, matb, key_seed(seed, "b", i), grime=.55)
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
def basis2(ax): ax = unit(ax); return np.stack([np.cross(ax, Z), ax, Z], 1)
def plate_deck(b, xs, hw, z, t, w, mat, seed, edge=None, eh=.13):
    """Raised deck: boards along X on a tarred bed, cut to the half width hw(x), with a fascia round the edge. z = walking surface."""
    xs = A(xs, float); H = A([hw(x) for x in xs]); prism(b, [(x, -y) for x, y in zip(xs, H)] + [(x, y) for x, y in zip(xs[::-1], H[::-1])], (A([0, 0, z - t * .55]), np.eye(3)), t * .45, STOVE, seed); n = int(H.max() / w); fine = np.linspace(xs[0] + .02, xs[-1] - .02, 90)
    for i in range(-n, n + 1): y = i * w; ok = [x for x in fine if hw(x) - .03 > abs(y) + w / 2]; len(ok) > 3 and beam(b, (ok[0], y, z - t * .27), (ok[-1], y, z - t * .27), w - .006, t * .54, mat, key_seed(seed, i), **{**WK, "step": (.70, .08, .05)})
    E_ = [(x, -y) for x, y in zip(xs, H)]; P = A([(x, y, z - eh / 2 + .010) for x, y in E_] + [(x, -y, z - eh / 2 + .010) for x, y in E_[::-1]]); m = len(xs); [beam(b, P[i], P[i + 1], .050, eh, edge or mat, key_seed(seed, "e", i), **KV) for i in range(m - 1)]; [beam(b, P[i], P[i + 1], .050, eh, edge or mat, key_seed(seed, "e", i), **KV) for i in range(m, 2 * m - 1)]; beam(b, P[m - 1], P[m], .050, eh, edge or mat, seed + 1, **KV); beam(b, P[-1], P[0], .050, eh, edge or mat, seed + 2, **KV); return b
def cowl(b, p, r, h, d, seed, mat, inside=None):
    """Ventilator with a bell mouth turned towards d."""
    p = A(p, float); d = unit(d); lathe(b, [(0, 0), (r * 1.5, 0), (r * 1.5, .02), (r * 1.02, .035), (r, h * .55), (0, h * .55)], p, Z, 22, mat, seed, closed=False); a = np.linspace(0, np.pi / 2, 12); R = r * 1.35; C = np.vstack([[p + Z * h * .50], p + Z * h * .55 + d * (R * (1 - np.cos(a)))[:, None] + Z * (R * np.sin(a))[:, None], [p + Z * (h * .55 + R) + d * (R + r * .55)]]); tube(b, C, np.interp(np.arange(len(C)), [0, 5, 10, 13], [r, r * 1.05, r * 1.40, r * 1.85]), mat, 22, seed + 1); m = C[-1]; lathe(b, [(r * 1.62, -.012), (r * 1.93, -.012), (r * 1.93, .012), (r * 1.62, .012)], m, d, 26, mat, seed + 2); return lathe(b, [(0, 0), (r * 1.66, 0), (r * 1.66, .004), (0, .004)], m, d, 24, inside or STOVE, seed + 3, closed=False)
def lifebuoy(b, c, n, seed, R=.27, r=.055):
    """White ring with four red bands and a grab line."""
    n = unit(n); B = basis(n); c = A(c, float); loop(b, c, R, r, n, WHITE, seed, 36, 12)
    for k in range(4): a = np.linspace(-.16, .16, 5) + k * np.pi / 2 + np.pi / 4; tube(b, c + R * (np.cos(a)[:, None] * B[:, 0] + np.sin(a)[:, None] * B[:, 1]), r * 1.05, RED, 12, key_seed(seed, k))
    a = np.linspace(0, 2 * np.pi, 49)[:-1]; rr = R + r - .001 + .024 * np.abs(np.cos(2 * a)); return tube(b, c + rr[:, None] * (np.cos(a)[:, None] * B[:, 0] + np.sin(a)[:, None] * B[:, 1]) , .007, ROPE, 6, seed, closed=True)
def ladder(b, p0, p1, w, seed, n, mat=OILED, rail=True, side=Y):
    """Steep ship's stair: strings, treads, hand rails."""
    p0, p1 = A(p0, float), A(p1, float); d = unit(p1 - p0); h = unit(d * [1, 1, 0])
    for s in (-1, 1): beam(b, p0 + side * s * w / 2, p1 + side * s * w / 2, .038, .17, mat, key_seed(seed, "s", s), **KV)
    for i in range(n): q = p0 + (p1 - p0) * (i + .7) / n; beam(b, q - side * (w / 2 - .012), q + side * (w / 2 - .012), .20, .030, mat, key_seed(seed, "t", i), **KV)
    if rail:
        for s in (-1, 1): e = side * s * (w / 2 + .03); u = np.cross(side, d); u = u if u[2] > 0 else -u; q0, q1 = p0 + d * .30 + e, p1 + d * .10 + e; tube(b, path(seed, [q0, q0 + u * .60, q1 + u * .60, q1 + Z * .95 + h * .16], 0, 24), .016, BRASS, 9, key_seed(seed, "r", s)); m = (q0 + q1) / 2; rod(b, m, m + u * .60, .012, BRASS, seed, 9)
    return b
def anchor(b, c, R3, k, seed):
    q = PBuf(); beam(q, (0, 0, 0), (0, 0, 1.1), .065, .055, IRON, seed, up=X, **IK); P = path(seed, [(-.42, 0, .30), (-.30, 0, .08), (0, 0, -.02), (.30, 0, .08), (.42, 0, .30)], 0, 21); sweep(q, P, Y, nrm_rows(np.cross(np.gradient(P, axis=0), Y)), np.interp(np.arange(21), [0, 10, 20], [.035, .075, .035]), np.interp(np.arange(21), [0, 10, 20], [.030, .080, .030]), IRON, seed + 1, 8, 4., .7); [prism(q, [(-.085, -.10), (.085, -.10), (0, .12)], (A([s * .385, .0, .24]), np.stack([Y * s, unit([s * .5, 0, 1]), np.cross(Y * s, unit([s * .5, 0, 1]))], 1)), .022, IRON, key_seed(seed, "f", s)) for s in (-1, 1)]; rod(q, (0, -.45, .98), (0, .45, .98), .022, IRON, seed + 2, 12); [blob(q, (0, s * .45, .98), (.034,) * 3, IRON, seed, 2, 0.) for s in (-1, 1)]; loop(q, (0, 0, 1.17), .070, .015, Y, IRON, seed, 20, 8); return b.merge(q.xform(A(R3) * k, A(c, float)))
def windlass(b, c, seed, w=1.10, ax=Y):
    """Hand windlass: two cheeks, barrel with rope, crank wheels."""
    q = PBuf()
    for s in (-1, 1): prism(q, [(-.22, 0), (.22, 0), (.09, .52), (-.09, .52)], (A([0, s * w * .34 + .02, 0]), XZY), .040, GIRON, key_seed(seed, "c", s)); iron_wheel(q, (0, s * (w * .5), .44), .24, .035, key_seed(seed, "w", s), 5, Y * s, IRON, .032, .011); rod(q, (.17, s * w * .5, .44 + .15), (.17, s * (w * .5 + .16), .44 + .15), .014, OILED, seed, 10)
    rod(q, (0, -w * .54, .44), (0, w * .54, .44), .020, IRON, seed, 14); lathe(q, [(0, -w * .33), (.115, -w * .33), (.115, -w * .31), (.080, -w * .29), (.075, w * .29), (.115, w * .31), (.115, w * .33), (0, w * .33)], (0, 0, .44), Y, 26, OILED, seed, closed=False, along=True); n = int(w * .54 / .026); a = np.linspace(0, n * 2 * np.pi, n * 18); tube(q, np.stack([.092 * np.cos(a), np.linspace(-w * .27, w * .27, len(a)), .44 + .092 * np.sin(a)], 1), .0125, ROPE, 7, seed); [beam(q, (x, -w * .36, .035), (x, w * .36, .035), .09, .07, OILED, key_seed(seed, "b", x), **TM) for x in (-.18, .18)]; return b.merge(q.xform(basis2(ax), A(c, float)))
def slat_bench(b, x0, x1, yb, s, z, seed, n=4, back=2, every=.95):
    """Bench on cast brackets; yb = line of the back, s = side the seat points to."""
    m = max(2, int(round((x1 - x0) / every)) + 1)
    for x in np.linspace(x0 + .12, x1 - .12, m): flat(b, [(x, yb + s * .06, z), (x, yb + s * .10, z + .22), (x, yb + s * .06, z + .42)], .045, .020, key_seed(seed, "l", x), X, GIRON, 12); flat(b, [(x, yb + s * .44, z), (x, yb + s * .38, z + .20), (x, yb + s * .43, z + .42)], .045, .020, key_seed(seed, "m", x), X, GIRON, 12); beam(b, (x, yb + s * .02, z + .425), (x, yb + s * .47, z + .425), .045, .022, GIRON, seed, **KG); (beam(b, (x, yb + s * .035, z + .42), (x, yb + s * .005, z + .86), .040, .016, GIRON, seed, up=Y, **KG) if back else None)
    [beam(b, (x0, yb + s * (.085 + i * .098), z + .450), (x1, yb + s * (.085 + i * .098), z + .450), .082, .030, VARN, key_seed(seed, "s", i), **KV) for i in range(n)]; [beam(b, (x0, yb + s * (.042 - .004 * i), z + .60 + i * .15), (x1, yb + s * (.042 - .004 * i), z + .60 + i * .15), .022, .10, VARN, key_seed(seed, "b", i), **KV) for i in range(back)]; return b
def disc_sign(b, R, seed, th=.012):
    """Round enamel stop sign, both faces: green ring, cream field, a tram seen from the front. Centre at the origin, faces +X and -X."""
    lathe(b, [(0, -th), (R - .006, -th), (R, -th + .004), (R, th - .004), (R - .006, th), (0, th)], (0, 0, 0), X, 44, CREAM, seed, closed=False); lathe(b, [(R - .040, -th - .003), (R + .004, -th - .003), (R + .004, th + .003), (R - .040, th + .003)], (0, 0, 0), X, 44, GIRON, seed + 1); k = R / .26
    for s in (-1, 1):
        fr = lambda d: (A([s * (th + d), 0, 0]), np.stack([Y * s, Z, X * s], 1)); sc = lambda p: [(y * k, z * k) for y, z in p]; body = [(-.085, -.110), (.085, -.110), (.095, -.095), (.095, .070), (.070, .098), (.030, .110), (-.030, .110), (-.070, .098), (-.095, .070), (-.095, -.095)]; prism(b, sc(body), fr(.0045), .005, HULLG, key_seed(seed, "bd", s)); [prism(b, sc([(a, .000), (c, .000), (c, .062), (a, .062)]), fr(.0070), .003, CREAM, key_seed(seed, "wn", s, a)) for a, c in ((-.078, -.036), (-.026, .026), (.036, .078))]; lathe(b, [(0, 0), (.020 * k, 0), (.018 * k, .003), (0, .003)], (s * (th + .004), 0, -.055 * k), X * s, 18, OCHRE, seed, closed=False); [prism(b, sc([(a, -.140), (c, -.140), (c, -.111), (a, -.111)]), fr(.0045), .005, HULLG, key_seed(seed, "wh", s, a)) for a, c in ((-.075, -.045), (.045, .075))]; prism(b, sc([(-.120, -.155), (.120, -.155), (.120, -.143), (-.120, -.143)]), fr(.0045), .005, HULLG, key_seed(seed, "rl", s))
    return b

# ---------------------------------------------------------------- materials of this batch
TARW = tint_instance(TIMBER, "Tarred", (.26, .24, .23), False)                            # tarred outside boards, same colour as in the building batches
TARC = tint_instance(WAXED, "Tarred", (.50, .50, .52), False)                             # tarred sheet
PATCH = tint_instance(SAIL, "NewPatch", (1.55, 1.75, 1.80), False)                        # younger cloth set into an old sail
TB = dict(TM, r=.009)                                                                     # heavy timber
XZ = np.stack([X, Z, -Y], 1)                                                              # profile in x and z, body from y towards +Y
def XZm(): return np.stack([-X, Z, Y], 1)
def side_poly(b, P, y, t, mat, seed, **k):
    """Board with the outline P (x, z) standing in the plane y (its middle), t thick."""
    P = A(P, float); P = P if poly_area(P) > 0 else P[::-1]; return prism(b, P, (A([0, y - t / 2, 0]), XZ), t, mat, seed, **k)
def end_poly(b, P, x, t, mat, seed, **k):
    """Board with the outline P (y, z) standing across the plane x (its middle), t thick."""
    P = A(P, float); P = P if poly_area(P) > 0 else P[::-1]; return prism(b, P, (A([x + t / 2, 0, 0]), YZX), t, mat, seed, **k)
def flat_poly(b, P, z, t, mat, seed, **k):
    """Board with the outline P (x, y), top at z."""
    P = A(P, float); P = P if poly_area(P) > 0 else P[::-1]; return prism(b, P, (A([0, 0, z]), np.eye(3)), t, mat, seed, **k)

# ---------------------------------------------------------------- wheels
def plank_wheel(b, c, R, w, seed, axis=Y, mat=TIMBER, hub=.075, n=3, pale=None):
    """Solid wheel: planks cut to a circle, two battens, iron tyre and hub. pale = number of a plank that was renewed."""
    q = PBuf(); r = R - .009; e = np.linspace(-r, r, n + 1)
    for i, (a, c_) in enumerate(zip(e[:-1], e[1:])): t0, t1 = math.acos(np.clip(c_ / r, -1, 1)), math.acos(np.clip(a / r, -1, 1)); t = np.linspace(t0, t1, 12); P = [(r * math.sin(v), r * math.cos(v) + (-.002 if k == 0 else .002 if k == 11 else 0)) for k, v in enumerate(t)]; P = P + [(-x, y) for x, y in P[::-1]]; P = [p for k, p in enumerate(P) if math.dist(p, P[k - 1]) > 1e-4]; P = P if poly_area(A(P)) > 0 else P[::-1]; prism(q, P, (A([0, 0, w / 2]), np.eye(3)), w, PINE if pale == i else mat, key_seed(seed, i), grime=.6)
    for s in (-1, 1): L = math.sqrt(r * r - (R * .52) ** 2) * .96; [beam(q, (s * R * .46, -L, d * (w / 2 + .010)), (s * R * .46, L, d * (w / 2 + .010)), .075 * R / .4, .022, OILED, key_seed(seed, "b", s, d), **TM) for d in (-1, 1)]; [bolt(q, (s * R * .46, y, d * (w / 2 + .021)), Z * d, .010, seed) for y in (-L * .7, 0, L * .7) for d in (-1, 1)]
    lathe(q, [(R - .010, -w / 2 - .001), (R - .002, -w / 2 - .001), (R, -w / 2 + .004), (R, w / 2 - .004), (R - .002, w / 2 + .001), (R - .010, w / 2 + .001)], n=48, mat=IRON, seed=seed, grime=.8); lathe(q, [(0, -w / 2 - .045), (hub * .7, -w / 2 - .045), (hub, -w / 2 - .005), (hub, w / 2 + .005), (hub * .7, w / 2 + .045), (0, w / 2 + .045)], n=22, mat=IRON, seed=seed, closed=False); return b.merge(q.xform(basis(unit(axis)), A(c, float)))
def axle(b, x, R, half, r, seed, y0=None):
    """Iron axle with pins outside the hubs."""
    rod(b, (x, -half, R), (x, half, R), r, IRON, seed, 14, grime=.8); return [rod(b, (x, s * (half - .012), R - r * 2.1), (x, s * (half - .012), R + r * 2.3), .0050, IRON, seed, 8) for s in (-1, 1)]
def chock(b, x, y, s, seed, L=.20, H=.11, w=.10, z=0.):
    """Wedge under a wheel; the wheel stands on its s side."""
    P = [(0, 0), (L, 0), (L, .02), (.045, H), (0, H)]; P = [(x + s * p, z + q) for p, q in P]; return side_poly(b, P, y, w, OILED, seed)
# ---------------------------------------------------------------- mended timber
def scarfed(b, p0, p1, w, h, at_, seed, mats=(TIMBER, PINE), up=Z, L=.28, bands=2, slope=1):
    """Beam of two pieces with a long slanted joint, at_ = middle of the joint as a share of the length; iron bands round it."""
    p0, p1 = A(p0, float), A(p1, float); d = unit(p1 - p0); s = unit(np.cross(unit(up), d)); u = np.cross(d, s); T = np.linalg.norm(p1 - p0); m = at_ * T; R = np.stack([d, u, np.cross(d, u)], 1); O = p0 + R[:, 2] * w / 2; g = .0012; e = slope
    A0 = [(0, -h / 2), (m - e * L / 2 - g, -h / 2), (m + e * L / 2 - g, h / 2), (0, h / 2)]; A1 = [(m - e * L / 2 + g, -h / 2), (T, -h / 2), (T, h / 2), (m + e * L / 2 + g, h / 2)]
    for i, P in enumerate((A0, A1)): prism(b, P, (O, R), w, mats[i], key_seed(seed, "sc", i), grime=.6)
    [boxband(b, p0 + d * (m + (k - (bands - 1) / 2) * L * .62), d, u, w, h, key_seed(seed, "bd", k)) for k in range(bands)]; return b
def boxband(b, p, d, up, w, h, seed, W=.030, t=.004, nuts=True):
    """Iron strap round a rectangular timber."""
    p, d = A(p, float), unit(d); s = unit(np.cross(unit(up), d)); u = np.cross(d, s); [beam(b, p + v * k * (e / 2 + t / 2) - d * W / 2, p + v * k * (e / 2 + t / 2) + d * W / 2, f + 2 * t, t, IRON, seed, up=v, **IK) for v, e, f in ((u, h, w), (s, w, h - .002)) for k in (-1, 1)]
    return bolt(b, p + s * (w / 2 + t), s, .009, seed) if nuts else b
def whip(b, p, d, r, L, seed, cord=.0045):
    """Tight rope binding, L long."""
    B = basis(unit(d)); n = max(3, int(L / (cord * 2.05))); a = np.linspace(0, n * 2 * np.pi, n * 10 + 1); return tube(b, A(p, float) + np.cos(a)[:, None] * B[:, 0] * r + np.sin(a)[:, None] * B[:, 1] * r + ((a / (2 * np.pi) - n / 2) * cord * 2.05)[:, None] * B[:, 2], cord, ROPE, 5, seed, grime=.6)
def wrap(b, c, axis, R, r, turns, pitch, seed, mat=ROPE):
    """Rope turns round a part, with fewer sides than the version of the older batches."""
    B = basis(axis); a = np.linspace(0, turns * 2 * np.pi, int(turns * 11) + 1); return tube(b, A(c, float) + np.cos(a)[:, None] * B[:, 0] * R + np.sin(a)[:, None] * B[:, 1] * R + ((a / (2 * np.pi) - turns / 2) * pitch)[:, None] * B[:, 2], r, mat, 5, seed, grime=.6)
def coil(b, c, R, r, turns, layers, seed, R3=None):
    """Rope laid down in a flat coil, lighter than the version of the older batches."""
    q = PBuf(); a = np.linspace(0, turns * layers * 2 * np.pi, turns * layers * 18); k = a / (2 * np.pi); ly = np.floor(k / turns); u = k / turns - ly; rr = R - (np.where(ly % 2 == 0, u, 1 - u)) * turns * r * 2.02; tube(q, np.stack([rr * np.cos(a), rr * np.sin(a), r + ly * r * 1.8 + .10 * r * np.sin(a * .7)], 1), r, ROPE, 6, seed); tube(q, path(seed, [(R, 0, r), (R + .03, .08, r), (R + .015, .20, r), (R + .09, .30, r)], 0, 14), r, ROPE, 6, seed + 1); return b.merge(q.xform(np.eye(3) if R3 is None else R3, A(c, float)))
def shell_fine(h, wall, floor, breaks=(0., .06, .15, .28, .50, .72, .85, .94, 1.)):
    """Collision of an open boat like hull_shell, with shorter pieces where the sides curve in."""
    H = []
    for a, c in zip(breaks[:-1], breaks[1:]): H += [[tuple(h.pt(t, q, s, .02)) for t in (a, c) for q in (.02, h.q_at(t, floor) * .6, h.q_at(t, floor)) for s in (-1, 1)]] + [[tuple(h.pt(t, q, s, o)) for t in (a, c) for q in (h.q_at(t, floor), (1 + h.q_at(t, floor)) / 2, 1.) for o in (.02, -wall)] for s in (-1, 1)]
    return H
def deck_hull(h, t0, t1, z, inset=.035, th=.06): return [(float((t - .5) * h.L), float(s * max(h.half(t, z) - inset, .02)), v) for t in np.linspace(t0, t1, 5) for s in (-1, 1) for v in (z - th, z)]
def bun(b, c, L, W, H, seed, az=0.):
    """Small loaf or bun, light enough to lie in a basket by the dozen."""
    return blob(b, c, (L / 2, W / 2, H / 2), CRUST, seed, 2, .10, .9, R=rot("z", az), grime=.25, spin=False)
def crown(b, p, q, ze, zr, seed, mat, t=.036, over=.018):
    """Board that closes the gap between the top of a straight wall from p to q (x, y) and a curved roof zr(x, y)."""
    p, q = A([*p[:2], 0.]), A([*q[:2], 0.]); L = np.linalg.norm(q - p); d = (q - p) / L; n = np.cross(d, Z); s = np.linspace(L, 0, 11); return prism(b, [(0, ze - .02), (L, ze - .02)] + [(v, zr(*(p + d * v)[:2]) - over) for v in s], (p + n * t / 2, np.stack([d, Z, n], 1)), t, mat, seed)
def fewer(b, table):
    """Puts small areas of one material on a similar one that the piece already has: {old: new}. The texture keeps its size in metres."""
    for old, new in table.items():
        if old not in b.mats: continue
        i, j = b.mats.index(old), b.mats.index(new); k = TILE_M[old] / TILE_M[new]
        for q, m in enumerate(b.M):
            hit = m == i
            if hit.any(): b.U[q] = np.where(hit[:, None, None], b.U[q] * k, b.U[q]); b.M[q] = np.where(hit, j, m)
    left = sorted({int(x) for m in b.M for x in np.unique(m)}); pos = np.zeros(len(b.mats), int); pos[left] = np.arange(len(left)); b.M = [pos[m] for m in b.M]; b.mats = [b.mats[o] for o in left]; return b
def tin(b, p, n, u, w, h, seed, mat=BROWNCOP, t=.0025, every=.055, off=.002):
    """Sheet-metal patch nailed on a flat board: p = middle, n = outward, u = its upright direction."""
    n, u = unit(n), unit(u); e = np.cross(u, n); p = A(p, float); x, y = np.linspace(-w / 2, w / 2, 6), np.linspace(-h / 2, h / 2, 5); g = noise3(np.stack([np.repeat(x, 5) * 14 + seed % 31, np.tile(y, 6) * 14, 0 * np.repeat(x, 5)], 1), 3).reshape(6, 5) * .0012; G = A([[p + e * a + u * c + n * (off + t / 2 + max(g[i, j], -.0004)) for j, c in enumerate(y)] for i, a in enumerate(x)]); slab_grid(b, G, t, mat, seed, grime=.55)
    q = [(-w / 2 + .010 + (w - .020) * k / max(1, round(w / every)), s * (h / 2 - .010)) for k in range(int(max(1, round(w / every))) + 1) for s in (-1, 1)] + [(s * (w / 2 - .010), -h / 2 + .010 + (h - .020) * k / max(1, round(h / every))) for k in range(1, int(max(1, round(h / every)))) for s in (-1, 1)]; return nails(b, [p + e * a + u * c + n * (off + t + .0005) for a, c in q], n, .0042, seed)
def tingle(b, h, t0, t1, q0, q1, s, seed, mat=BROWNCOP, out=.012, t=.0025, every=.07, nx=9, nq=5):
    """Metal patch that follows the planking of a boat between two stations and two girths."""
    T, Q = np.meshgrid(np.linspace(t0, t1, nx), np.linspace(q0, q1, nq), indexing="ij"); G = h.pt(T, Q, s, np.full(T.shape, out)); nn = np.cross(G[1, 1] - G[0, 1], G[0, 2] - G[0, 1]); slab_grid(b, G if nn[1] * s > 0 else G[:, ::-1], t, mat, seed, grime=.55); P, N = [], []; m = int(round((t1 - t0) * h.L / every)); k = max(2, int(round(np.linalg.norm(G[0, -1] - G[0, 0]) / every)))
    for a in np.linspace(t0, t1, m + 1): P += [h.pt(a, q, s, out + t / 2) for q in (q0 + (q1 - q0) * .05, q1 - (q1 - q0) * .05)]; N += [h.nrm(a, q, s) for q in (q0, q1)]
    for a in np.linspace(q0, q1, k + 1)[1:-1]: P += [h.pt(v, a, s, out + t / 2) for v in (t0 + (t1 - t0) * .03, t1 - (t1 - t0) * .03)]; N += [h.nrm(v, a, s) for v in (t0, t1)]
    [nails(b, [p], n, .0045, key_seed(seed, i)) for i, (p, n) in enumerate(zip(P, N))]; return b

# ---------------------------------------------------------------- covers
def cover_box(b, c, hx, hy, zt, zb, mat, seed, top=None, power=7., flare=.05, pleat=.022, t=.005, nth=84, nr=9, nd=8, ragged=.012, yaw=0., grime=.45):
    """Sheet laid over a load: flat or bulging top, soft edge, sides hanging in folds. top(x, y) = extra height. Returns the function edge(angle, share) for ropes."""
    g = np.random.default_rng(seed); a = np.linspace(0, 2 * np.pi, nth + 1); o = np.stack([np.sign(np.cos(a)) * np.abs(np.cos(a)) ** (2 / power) * hx, np.sign(np.sin(a)) * np.abs(np.sin(a)) ** (2 / power) * hy], 1); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(o, axis=0), axis=1))]; s = np.linspace(0, d[-1], nth + 1); o = np.stack([np.interp(s, d, o[:, 0]), np.interp(s, d, o[:, 1])], 1); o[-1] = o[0]; ph = g.uniform(0, 6.28, 3); cn = np.abs(o[:, 0] / hx) * np.abs(o[:, 1] / hy)
    wv = np.sin(s / .16 + ph[0] + 1.3 * np.sin(s / .53 + ph[1])) * (.55 + .45 * np.sin(s / .71 + ph[2])); wv[-1] = wv[0]; nn = o / np.linalg.norm(o / [hx, hy], axis=1)[:, None]; nn = nrm_rows(np.stack([o[:, 0] / hx ** 2, o[:, 1] / hy ** 2], 1) * np.array([1, 1]) * (np.abs(np.stack([o[:, 0] / hx, o[:, 1] / hy], 1)) ** (power - 2)))
    tz = lambda x, y: 0. if top is None else top(x, y); R = np.r_[.001, np.linspace(0, 1, nr)[1:-1] ** .85, .97, 1.]; G = []
    for r in R: P = o * r; z = A([zt + tz(x, y) for x, y in P]) - (.012 * max(0, (r - .9) / .1) ** 2) + .010 * noise3(np.c_[P * 5, 0 * P[:, 0] + seed % 37], 4) * min(1, r * 2); G.append(np.c_[P, z])
    e = G[-1]; H = e[:, 2] - zb
    for k in range(1, nd + 1): v = k / nd; off = .012 + flare * v ** 1.5 + pleat * wv * v ** .8 + .05 * cn ** 3 * v; P = o + nn * off[:, None]; G.append(np.c_[P, e[:, 2] - .010 - (H - .010) * v + ragged * v * np.sin(s * 9 + ph[1])])
    G = A(G); G[:, -1] = G[:, 0]; M = rot("z", yaw); G = G @ M.T + A(c, float); k_ = np.cross(G[2, 1] - G[1, 1], G[1, 2] - G[1, 1]); slab_grid(b, G if k_[2] > 0 else G[:, ::-1], t, mat, seed, grime=grime)
    F = G[len(R):]; return lambda ang, v=1.: F[int(np.clip(round(v * nd) - 1, 0, nd - 1)), int(round((ang % (2 * np.pi)) / (2 * np.pi) * nth)) % nth]
def tie(b, P, r, seed, mat=ROPE, n=24): return tube(b, path(seed, P, 0, n), r, mat, 7, seed)
def box_goods(b, c, L, W, H, yaw, seed, mat=PINE):
    """Closed crate with corner battens."""
    q = PBuf(); K = {**PK}; n = max(2, int(round(H / .15)))
    for s in (-1, 1): slats(q, (-L / 2, s * (W / 2 - .008), .004), (L / 2, s * (W / 2 - .008), .004), Z, n, (H - .008) / n - .004, .016, key_seed(seed, "a", s), mat, .004); slats(q, (s * (L / 2 - .008), -W / 2 + .017, .004), (s * (L / 2 - .008), W / 2 - .017, .004), Z, n, (H - .008) / n - .004, .016, key_seed(seed, "b", s), mat, .004)
    m = max(2, int(round(W / .14))); slats(q, (-L / 2 - .004, -W / 2 - .004, H + .006), (L / 2 + .004, -W / 2 - .004, H + .006), Y, m, (W + .008) / m - .004, .016, seed, mat, .004); slats(q, (-L / 2 + .017, -W / 2 + .017, .012), (L / 2 - .017, -W / 2 + .017, .012), Y, m, (W - .034) / m - .004, .016, seed + 1, mat, .004)
    [beam(q, (x, s * (W / 2 + .008), .0), (x, s * (W / 2 + .008), H), .060, .018, mat, key_seed(seed, "c", s, x), up=Y, **K) for s in (-1, 1) for x in (-L / 2 + .05, L / 2 - .05)]; [beam(q, (x, -W / 2, H + .022), (x, W / 2, H + .022), .060, .016, mat, key_seed(seed, "d", x), **K) for x in (-L / 2 + .07, L / 2 - .07)]; return b.merge(q.xform(rot("z", yaw), A(c, float)))

# ---------------------------------------------------------------- narrow-gauge running gear: same wheels, buffers and heights as ORRA-0418
def undercarriage(b, seed, hx=1.80, hy=.84, xa=.95, sole=OILED, head=OILED, disc=None, springs=True, truss=False, patched=False):
    """Two wheel sets, axle boxes, springs, sole bars and end beams. Rail head z = 0.28, floor bearers up to z = 0.86, buffers 0.80 m high and 2.166 m from the middle."""
    WR = .28; za = RTOP + WR - .001; K = {**TM, "r": .009}; xc = hx + .366
    for s in (-1, 1):
        rod(b, (s * xa, -.50, za), (s * xa, .50, za), .036, IRON, key_seed(seed, "ax", s), 18, grime=.8)
        for d in (-1, 1):
            if disc and (s, d) in disc: spokewheel_rail(b, (s * xa, 0, za), d, key_seed(seed, "w", s, d))
            else: railwheel(b, (s * xa, 0, za), d, key_seed(seed, "w", s, d))
            y = d * .565; block(b, (.17, .13, .17), (s * xa, y, za), mat=IRON, seed=key_seed(seed, "bx", s, d), r=.012, step=.05, amp=.0008, grime=.8); beam(b, (s * xa - .055, d * .632, za + .02), (s * xa + .055, d * .632, za + .02), .010, .09, IRON, seed, **IK); [bolt(b, (s * xa + e * .042, d * .637, za + .02), Y * d, .009, seed) for e in (-1, 1)]
            if springs: leaf_spring(b, (s * xa, y, za + .100), .84, .075, .065, key_seed(seed, "sp", s, d), 5); [beam(b, (s * xa + e * .41, y, za + .165), (s * xa + e * .41, y, .800), .024, .05, IRON, key_seed(seed, "hk", s, d, e), up=X, **IK) for e in (-1, 1)]
            else: block(b, (.20, .12, .10), (s * xa, y, za + .130), mat=STOVE, seed=key_seed(seed, "rb", s, d), r=.020, step=.05, amp=.001)
            [beam(b, (s * xa + e * .135, y, za - .115), (s * xa + e * .105, y, .800), .030, .055, IRON, key_seed(seed, "hg", s, d, e), up=X, **IK) for e in (-1, 1)]; beam(b, (s * xa - .15, y, za - .110), (s * xa + .15, y, za - .110), .030, .022, IRON, seed, **IK)
    for d in (-1, 1):
        if patched and d < 0: scarfed(b, (-hx + .02, d * .565, .795), (hx - .02, d * .565, .795), .115, .130, .58, key_seed(seed, "sl", d), (sole, PINE), L=.46, bands=3)
        else: beam(b, (-hx + .02, d * .565, .795), (hx - .02, d * .565, .795), .115, .130, sole, key_seed(seed, "sl", d), **K)
        if truss: tie(b, [(-hx + .20, d * .565, .725), (-.50, d * .565, .47), (.50, d * .565, .47), (hx - .20, d * .565, .725)], .013, seed + d, IRON); [beam(b, (x, d * .565, .46), (x, d * .565, .735), .035, .035, IRON, key_seed(seed, "ts", d, x), up=X, **IK) for x in (-.50, .50)]
    for x in (-.32, .32): beam(b, (x, -hy + .03, .79), (x, hy - .03, .79), .10, .12, sole, key_seed(seed, "cb", x), **K)
    for s in (-1, 1):
        beam(b, (s * (hx + .045), -hy, .80), (s * (hx + .045), hy, .80), .13, .20, head, key_seed(seed, "eb", s), **K); [beam(b, (s * (hx + .113), d * (hy - .10), .80), (s * (hx + .113), d * (hy - .02), .80), .008, .19, IRON, seed, up=Z, **IK) for d in (-1, 1)]
        lathe(b, [(0, 0), (.105, 0), (.105, .014), (.070, .024), (.058, .12), (.064, .125), (.064, .145), (.040, .150), (.036, .215), (.130, .222), (.140, .232), (.130, .246), (.07, .256), (0, .258)], (s * (hx + .108), 0, .800), X * s, 32, IRON, key_seed(seed, "bu", s), closed=False, grime=.8); [bolt(b, (s * (hx + .121), .085 * math.cos(a), .80 + .085 * math.sin(a)), X * s, .010, seed) for a in (.785, 2.356, 3.927, 5.498)]
        tube(b, path(seed, [(s * (hx + .10), .22, .80), (s * (hx + .20), .22, .80), (s * (hx + .25), .22, .83), (s * (hx + .235), .22, .875), (s * (hx + .20), .22, .87)], 0, 18), .013, IRON, 9, seed); chain(b, [(s * (hx + .120), -.22, .79), (s * (hx + .135), -.22, .60), (s * (hx + .14), -.22, .47)], .0095, seed); loop(b, (s * (hx + .118), -.22, .80), .024, .008, Y, IRON, seed, 16, 7)
    return [("coupling a", (-round(xc, 3), 0, .80), (-1, 0, 0)), ("coupling b", (round(xc, 3), 0, .80), (1, 0, 0))]
def spokewheel_rail(b, c, s, seed, r=.280):
    """The same wheel in an older form with six flat spokes."""
    c = A(c, float); lathe(b, [(r - .036, .358), (r + .022, .346), (r + .022, .360), (r + .012, .371), (r + .0012, .374), (r - .0006, .436), (r - .030, .438), (r - .042, .430)], c, Y * s, 48, IRON, seed, grime=.8); lathe(b, [(0, .336), (.062, .336), (.066, .350), (.066, .440), (.030, .452), (0, .452)], c, Y * s, 24, IRON, seed, closed=False, grime=.8)
    [beam(b, c + A([.055 * math.cos(a), s * .395, .055 * math.sin(a)]), c + A([(r - .034) * math.cos(a), s * .395, (r - .034) * math.sin(a)]), .022, .055, IRON, key_seed(seed, i), up=(-math.sin(a), 0, math.cos(a)), taper=.25, **IK) for i, a in enumerate(np.arange(6) * np.pi / 3 + .3)]; return b
RAILV = dict(VV, eye=1.8, fill=.74, az=-132, ground_z=RTOP - .023)
RAILP = "on the ground under the middle of the carriage; the length runs along X. Put it on the centre line of the track: the wheels stand on rails with their head at 0.28 m"

# ---------------------------------------------------------------- station
def edge_stones(b, hx, hy, H, seed): return ledge(b, (-hx, -hy + .17, H), (hx, -hy + .17, H), .42, .14, seed + 3, .78, 1.22)     # track side, 4 cm proud, as on ORRA-0412
def warn_strip(b, hx, hy, H, seed, mat=BASALT):
    x = -hx
    for i, l in enumerate(split_len(2 * hx, .15, .21, np.random.default_rng(seed + 5))): block(b, (l - .007, .150, .09), (x + l / 2, -hy + .465, H - .043), mat=mat, seed=key_seed(seed, "bs", i), r=.010, step=.05, amp=.003, chips=.006, grime=.5, skip="z-"); x += l
    return b
def stone_face(b, hx, y, s, z0, hs, seed, L=None, x0=None, lo=.38, hi=.72, mat=LIME, **k):
    """Coursed facing in the plane y, seen from the side s, between x0 and x0 + L."""
    x0 = -hx if x0 is None else x0; L = 2 * hx if L is None else L; fr = (A([0, y, 0]), np.stack([X * -s, Z, Y * s], 1)); return coursed(b, fr, x0, L, hs, lo, hi, seed, z0, us=-s, **{**dict(depth=.16, spacing=.07, joint=.010, mat=mat), **k})
PLAT = [("end a", (-2, 0, 0), (-1, 0, 0)), ("end b", (2, 0, 0), (1, 0, 0)), ("track centre line", (0, -2.5, 0), (0, -1, 0))]
PLATV = dict(VV, eye=2.7, az=-124, fill=.70)
def gangplank_body(b, L, w, seed, mat=OILED, rails=(1,), cleats=True, z0=0., z1=0.):
    """Boarding plank along +X from (0, 0, z0) to (L, 0, z1): two strings, cross boards, foot battens, light rope rails on the given sides."""
    p0, p1 = A([0, 0, z0], float), A([L, 0, z1], float); d = unit(p1 - p0); u = np.cross(d, Y); u = u if u[2] > 0 else -u; T = np.linalg.norm(p1 - p0); at_ = lambda s, y, h=0.: p0 + d * s + Y * y + u * h
    [beam(b, at_(0, s * (w / 2 - .05), -.055), at_(T, s * (w / 2 - .05), -.055), .055, .075, mat, key_seed(seed, "st", s), up=u, **TM) for s in (-1, 1)]; n = max(2, int(round(w / .17))); [beam(b, at_(0, -w / 2 + (i + .5) * w / n, -.009), at_(T, -w / 2 + (i + .5) * w / n, -.009), w / n - .006, .022, mat, key_seed(seed, "b", i), up=u, **TM) for i in range(n)]
    if cleats: [beam(b, at_(s, -w / 2 + .03, .012), at_(s, w / 2 - .03, .012), .045, .022, PINE, key_seed(seed, "c", round(float(s), 2)), up=u, **TM) for s in np.arange(.30, T - .15, .38)]
    for s in rails:
        q = np.linspace(.12, T - .12, max(2, int(round(T / 1.1)) + 1)); [rod(b, at_(x, s * (w / 2 - .02), -.05), at_(x, s * (w / 2 - .02), 0) + Z * .95, .014, IRON, key_seed(seed, "r", s, x), 10) for x in q]; [rope_line(b, at_(a, s * (w / 2 - .02)) + Z * h, at_(c, s * (w / 2 - .02)) + Z * h, .035, .011, key_seed(seed, "ro", s, a, h), n=10) for a, c in zip(q[:-1], q[1:]) for h in (.50, .92)]
    return at_
