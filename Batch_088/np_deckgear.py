"""Deck gear and joinery for the trawler, taken over from the travel set (Batch_024 and Batch_065)."""
from sf_base import *
TM = dict(step=(.16, .06, .06), r=.007, amp=.0014, chips=.004, grime=.65)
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
