"""Fishing trawler of the harbour pictures: double-ended wooden hull, walk-in wheelhouse, winch, gallows, fish hold; loose parts and boat gear."""
import civ_base
from np_base import *
from orra_vehicle import stem as bow_stem
CAT = "Vehicles and travel scenery"
K6 = {**KV, "r": .006}
class Smack(Hull):
    """Double-ended fishing hull: round stern over the rudder, full middle, high bow. The keel line rises towards the stern."""
    def beam(h, t):
        t = np.asarray(t, float); a, f = np.clip((.46 - t) / .46, 0, 1), np.clip((t - .46) / .54, 0, 1); return h.B / 2 * np.where(t < .46, np.clip(1 - a ** 2.9, 0, None) ** .60, np.clip(1 - f ** 2.25, 0, None) ** h.fine[0])
    def zk(h, t): t = np.asarray(t, float); return -h.draft + h.rocker[0] * np.clip((.34 - t) / .34, 0, 1) ** 1.6 + h.rocker[1] * np.clip((t - .74) / .26, 0, 1) ** 2.2
    def pt(h, t, q, s=1, out=0.):
        t, q = np.broadcast_arrays(np.asarray(t, float), np.asarray(q, float)); b_, zs, zk = h.beam(t), h.zs(t), h.zk(t); v, w = np.clip((t - .55) / .45, 0, 1) ** 1.3, np.clip((.36 - t) / .36, 0, 1) ** 1.3
        e1 = h.full[0] + (1.22 - h.full[0]) * v + (.98 - h.full[0]) * w; e2 = h.full[1] + (.95 - h.full[1]) * v; a = q * np.pi / 2; z = zk + (zs - zk) * (1 - np.cos(a)) ** e2; k = np.clip((z - zk) / np.maximum(zs - zk, 1e-6), 0, 1); y = b_ * np.sin(a) ** e1 * (1 + h.flare * q * q * v)
        x = (t - .5) * h.L + h.sr * np.clip((t - .75) / .25, 0, 1) ** 2 * (k - .5) * 2 - h.ar * np.clip((.22 - t) / .22, 0, 1) ** 2 * (k - .5) * 2; P = np.stack([x, s * y, z], -1); return P + h.nrm(t, q, s) * np.asarray(out)[..., None] if np.any(out) else P
def lines(): return Smack(14.0, 4.60, 1.12, 1.45, sheer=(.40, 1.12), rocker=(1.42, .42), fine=(.60, .5), flare=.10, stem_rake=.46, stern_rake=.30, full=(.46, .96))
ZD, ZF, TF = .62, 1.30, .795                                                                 # main deck, raised foredeck, where the foredeck begins (share of the length)
GATE = (-1.05, -.15)                                                                         # opening in the bulwark for the gangway
WX0, WX1, WHW, WZ = .27, 3.05, 1.00, 2.14                                                    # wheelhouse: aft wall, front, half width, height of the walls
DOOR = (1.14, 2.04); DOFF = .070                                                             # doorway of 0.90 m; the sliding door runs this far outside the wall line
xt = lambda h, x: np.clip(x / h.L + .5, 0, 1)
def side_in(h, x, z=ZD, wall=.10): return h.half(xt(h, x), z) - wall                         # inner face of the bulwark

def strakes(b, h, seed, t=.045):
    """Carvel planking. The strakes above the deck leave the gate open on both sides."""
    qd = h.q_at(.46, ZD + .010); qs = np.r_[np.linspace(.03, qd, 19), np.linspace(qd, 1, 5)[1:]]; n = len(qs) - 1; zm = [float(h.pt(.46, (a + c) / 2)[2]) for a, c in zip(qs[:-1], qs[1:])]; g0, g1 = xt(h, GATE[0]), xt(h, GATE[1])
    T = np.r_[0, .001, .004, .012, .026, .045, .07, .10, .135, np.linspace(.17, .80, 22), np.linspace(.80, 1., 13)[1:]]; mat = lambda z: RED if z < .05 else WHITE if .20 < z < .46 else HULLG
    for s in (-1, 1):
        for k in range(n):
            up = k >= 18; sp = [np.r_[T[T < g0 - .006], g0], np.r_[g1, T[T > g1 + .006]]] if up else [T]
            for j, TT in enumerate(sp): q = np.linspace(qs[k], qs[k + 1] - .012 * (qs[k + 1] - qs[k]), 3); G = np.stack([h.pt(TT, np.full(len(TT), max(x, .004)), s, t / 2) for x in q], 1); nn = np.cross(G[8, 0] - G[7, 0], G[7, 1] - G[7, 0]); slab_grid(b, G if nn[1] * s > 0 else G[:, ::-1], t, mat(zm[k]), key_seed(seed, s, k, j), grime=.40 + .25 * (zm[k] < .3), wet=.35 * (zm[k] < .2))
    old = [b.mats.index(m) for m in (RED, WHITE)]; new = b.mats.index(HULLG)                    # inside of the bulwark: one colour, whatever strake it is
    V = np.concatenate(b.V)
    for q, (F, M) in enumerate(zip(b.F, b.M)):
        c = V[F[:, :3]].mean(1); n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); hit = np.isin(M, old) & (c[:, 2] > ZD - .12) & ((n * c)[:, :2] @ [.35, 1.] < 0); b.M[q] = np.where(hit, new, M)
    return qd
def deck_boards(b, xs, hw, z, w, seed, holes=(), mat=TIMBER, th=.040, cover=.15):
    """Deck of boards along X inside the half width hw(x), with a covering board along the side; holes = (x0, x1, y0, y1)."""
    xs = A(xs, float); H = A([hw(x) for x in xs]); fine = np.linspace(xs[0], xs[-1], 160); hf = np.interp(fine, xs, H) - cover * .55; bed = lambda pts: prism(b, pts, (A([0, 0, z - th * .8]), np.eye(3)), .020, STOVE, seed); hs = sorted(holes)
    cut = [xs[0]] + [v for q in hs for v in q[:2]] + [xs[-1]]
    for a, c in zip(cut[:-1], cut[1:]):
        X_ = np.r_[a, xs[(xs > a + .02) & (xs < c - .02)], c]; Y_ = np.interp(X_, xs, H); hole = [q for q in hs if abs(q[0] - a) < 1e-6 and abs(q[1] - c) < 1e-6]
        if hole: bed([(x, -y) for x, y in zip(X_, Y_)] + [(c, hole[0][2]), (a, hole[0][2])]); bed([(a, hole[0][3]), (c, hole[0][3])] + [(x, y) for x, y in zip(X_[::-1], Y_[::-1])])
        else: bed([(x, -y) for x, y in zip(X_, Y_)] + [(x, y) for x, y in zip(X_[::-1], Y_[::-1])])
    m = int(H.max() / w)
    for i in range(-m, m + 1):
        y = i * w; ok = hf > abs(y) + w / 2
        for q in hs: ok = ok & ~((fine > q[0] - .01) & (fine < q[1] + .01) & (y + w / 2 > q[2]) & (y - w / 2 < q[3]))
        e = np.flatnonzero(np.diff(np.r_[0, ok.astype(int), 0]))
        for a, c in zip(e[::2], e[1::2]):
            if c - a > 4: beam(b, (fine[a], y, z - th / 2), (fine[c - 1], y, z - th / 2), w - .006, th - .003, mat, key_seed(seed, i, int(a)), **{**WK, "step": (.80, .09, .06)})
    for s in (-1, 1): keep = H > cover * .62; C = np.stack([xs, s * np.maximum(H - cover / 2 - .004, .002), 0 * xs + z - th / 2 + .001], 1)[keep]; sweep(b, C, np.repeat(Y[None], keep.sum(), 0), np.repeat(Z[None], keep.sum(), 0), cover, th, mat, key_seed(seed, "cv", s), 8, 8., .5)
    return b
def rail2(b, h, q, s, w, t_, mat, seed, out=0., up=0., t0=0., t1=1., n=40):
    """Rail along the hull like rail_along, with its stations close together where the ends are round."""
    u = np.linspace(-1, 1, n); u = np.sign(u) * (1 - (1 - np.abs(u)) ** 2.6) if t0 < .05 and t1 > .95 else -(1 - np.linspace(0, 1, n)) ** 2.6 * 2 + 1 if t0 >= .05 else np.linspace(0, 1, n) ** 2.6 * 2 - 1; T = np.clip(t0 + (t1 - t0) * (u + 1) / 2, .0004, .9996)
    P = h.pt(T, np.full(n, q), s, .0); nn = h.nrm(T, np.full(n, q), s) * [1, 1, 0]; nn = nrm_rows(nn); P = P + nn * out + Z * up; Tn = nrm_rows(np.gradient(P, axis=0)); S_ = nrm_rows(nn - Tn * (nn * Tn).sum(1)[:, None]); return sweep(b, P, S_, nrm_rows(np.cross(Tn, S_)), w, t_, mat, seed, 8, 7., .5)
def capping(b, h, seed, up=.028):
    """Rail cap with a steel nosing, broken at the gate; end posts beside the gate."""
    g0, g1 = xt(h, GATE[0]), xt(h, GATE[1])
    for s in (-1, 1):
        for j, (a, c, n) in enumerate(((.0004, g0, 40), (g1, .9996, 44))): rail2(b, h, 1., s, .175, .052, OILED, key_seed(seed, "c", s, j), out=-.028, up=up, t0=a, t1=c, n=n); rail2(b, h, 1., s, .030, .058, STEELW, key_seed(seed, "n", s, j), out=.064, up=up, t0=a, t1=c, n=n)
        for t_, e in ((g0, -1), (g1, 1)): p = h.pt(t_, 1., s) + A([e * .045, -s * .035, 0]); beam(b, (p[0], p[1], ZD - .03), (p[0], p[1], p[2] + .055), .115, .090, OILED, key_seed(seed, "gp", s, e), up=X, **TM); lobox(b, [(.060, .135, .006)], [(p[0], p[1], p[2] + .058)], np.eye(3), STEELW, seed, 0.)
        for q, w, t_, m in ((h.q_at(.46, .56), .085, .080, OILED), (h.q_at(.46, .56), .020, .046, STEELW)): rail2(b, h, q, s, w, t_, m, key_seed(seed, "ru", s, m), out=.070 if m == OILED else .119, t0=.0004, t1=.9996, n=80)
        for t_ in np.r_[np.arange(.055, .44, .046), np.arange(.515, .775, .046), .83, .875, .92]:                                # stanchions of the bulwark
            if g0 - .012 < t_ < g1 + .012: continue
            z0 = (ZF if t_ > TF else ZD) - .02; p0, p1 = h.pt(t_, h.q_at(t_, z0), s), h.pt(t_, .985, s); n0 = h.nrm(t_, .9, s); beam(b, p0 - n0 * .044, p1 - n0 * .044, .085, .075, OILED, key_seed(seed, "st", s, t_), up=n0, **{**K6, "step": (.3, .08, .08)})
        for t_ in (.17, .27, .385, .58, .68):                                                     # freeing ports: iron flaps over the scuppers
            p, n0 = boat_side(b, h, t_, ZD + .15, s, .056); u = unit(np.cross(Z, n0)); fr = np.stack([u, Z, n0], 1); fr = fr if np.linalg.det(fr) > 0 else np.stack([-u, Z, n0], 1); prism(b, [(-.17, -.075), (.17, -.075), (.17, .075), (-.17, .075)], (p, fr), .014, IRON, key_seed(seed, "fp", s, t_)); [rod(b, p + fr @ A([x, .082, -.004]) - fr[:, 0] * .035, p + fr @ A([x, .082, -.004]) + fr[:, 0] * .035, .010, IRON, seed, 8) for x in (-.11, .11)]
    return b
def backbone(b, h, seed):
    """Stem, stern post, keel with deadwood, screw and rudder."""
    bow_stem(b, h, .15, .20, OILED, seed, .13, keel=False, n=20); q = np.linspace(.0, 1, 16); P = h.pt(np.full(16, .0), q, 1) * [1, 0, 1]; T_ = nrm_rows(np.gradient(P, axis=0)); N = np.cross(T_, Y); N = N if N[8][0] < 0 else -N; sweep(b, P + N * .030, np.repeat(Y[None], 16, 0), N, .13, .15, OILED, seed + 1, 8, 5., .5)
    zb = -h.draft - .16; x0 = -4.55; T = np.linspace(xt(h, x0), .985, 26); xs = h.pt(T, 0 * T)[:, 0]; top = h.zk(T) + .05; bot = np.maximum(np.full(26, zb), h.zk(T) - .20); prism(b, [(x, z) for x, z in zip(xs, bot)] + [(x, z) for x, z in zip(xs[::-1], top[::-1])], (A([0, -.075, 0]), XZY), .15, OILED, seed + 2)
    beam(b, (x0 + .02, 0, zb + .045), (-5.52, 0, zb + .045), .13, .09, IRON, seed + 3, **IK); zr = float(h.zk(xt(h, -5.42))); beam(b, (-5.42, 0, zb), (-5.42, 0, zr + .06), .11, .13, OILED, seed + 4, up=X, **TM)
    c = A([-4.86, 0, zb + .52]); rod(b, c + X * .34, c - X * .10, .038, IRON, seed, 12); lathe(b, [(0, -.12), (.050, -.10), (.066, 0), (.058, .09), (0, .10)], c, -X, 18, BRASS, seed, closed=False)
    for k in range(3):
        a = k * 2 * np.pi / 3 + .4; r = np.linspace(.04, .40, 8); w = np.interp(r, [.04, .15, .28, .40], [.07, .19, .22, .06]); G = []
        for ri, wi in zip(r, w): th = math.atan2(.24, 2 * np.pi * ri) + .12; e, f = A([0, math.cos(a), math.sin(a)]), A([0, -math.sin(a), math.cos(a)]); G.append([c + e * ri + (f * math.cos(th) + X * math.sin(th)) * u * wi for u in (-.5, -.17, .17, .5)])
        slab_grid(b, G, .012, BRASS, key_seed(seed, "bl", k), grime=.5)
    prism(b, [(-5.50, zb + .02), (-6.12, zb + .10), (-6.24, -.86), (-6.12, -.40), (-5.56, -.36), (-5.50, -.60)], (A([0, -.032, 0]), XZY), .064, OILED, seed + 5, uvang=np.pi / 2); rod(b, (-5.50, 0, zb + .02), (-5.50, 0, .10), .036, IRON, seed, 14); [beam(b, (-5.44, 0, z), (-5.98, 0, z), .086, .055, IRON, seed, **IK) for z in (zb + .30, -.70)]
    return b
def quadwall(*a, **k):
    """Wall of the wheelhouse; in panels that are higher than wide the grain runs upwards."""
    old = civ_base.prism
    def prism_(b, p, fr, th, m, seed, **o): q = np.ptp(A(p), axis=0); return old(b, p, fr, th, m, seed, **({"uvang": np.pi / 2} if q[1] > 1.15 * q[0] else {}), **o)
    civ_base.prism = prism_
    try: return civ_base.quadwall(*a, **k)
    finally: civ_base.prism = old
def wheelhouse(b, h, seed):
    """Walk-in wheelhouse: bunk on the port side, stove in the aft corner, wheel under the sloping front windows."""
    x0, x1, hw, H = WX0, WX1, WHW, WZ; s = lambda *k: key_seed(seed, *k); z0, z1 = ZD - .005, ZD + H; fx, fy = .56, .44; ax, lean, lf = x1 - fx, .34, .24
    P = A([(x0, -hw), (ax, -hw), (x1, -fy), (x1, fy), (ax, hw), (x0, hw)]); Q = A([(x0, -hw), (ax - lean * .62, -hw), (x1 - lean, -fy), (x1 - lean, fy), (ax - lean * .62, hw), (x0, hw)]); p3 = lambda i: A([*P[i], z0]); q3 = lambda i: A([*Q[i], z1]); W = dict(post=.080, mat=VARN)
    quadwall(b, p3(1), p3(2), q3(2), q3(1), s("f1"), (.46, .87), 1, t=.056, **W); quadwall(b, p3(2), p3(3), q3(3), q3(2), s("f2"), (.46, .87), 2, t=.056, **W); quadwall(b, p3(3), p3(4), q3(4), q3(3), s("f3"), (.46, .87), 1, t=.056, **W); quadwall(b, p3(4), p3(5), q3(5), q3(4), s("pt"), (.52, .87), 3, t=.056, **W)
    a, c = DOOR; f = lambda u: ax + (ax - lean * .62 - ax) * u                                                                    # starboard side: solid part behind the open door, doorway, one narrow light
    quadwall(b, (x0, -hw, z0), (a - .02, -hw, z0), (a - .02, -hw, z1), (x0, -hw, z1), s("s1"), (.46, 1.), 1, t=.056, glass=False, **W); prism(b, [(x0 + .05, z0 + H * .46), (a - .07, z0 + H * .46), (a - .07, z1 - .05), (x0 + .05, z1 - .05)], (A([0, -hw - .010, 0]), XZY), .022, VARN, s("s1b"), uvang=np.pi / 2)
    quadwall(b, (c + .02, -hw, z0), p3(1), q3(1), (c + .02, -hw, z1), s("s2"), (.46, .87), 1, t=.056, **W); beam(b, (a - .06, -hw, z1 - .050), (c + .06, -hw, z1 - .050), .066, .10, VARN, s("lin"), **K6); beam(b, (a - .06, -hw, ZD + .045), (c + .06, -hw, ZD + .045), .085, .09, OILED, s("sill"), **K6); [beam(b, (x, -hw, z0), (x, -hw, z1), .072, .062, VARN, s("dj", x), up=X, **K6) for x in (a - .031, c + .031)]
    for z in (ZD + .070, z1 - .042): beam(b, (x0 - .10, -hw - .036, z), (c + .06, -hw - .036, z), .040, .054, VARN, s("rk", z), **K6); beam(b, (x0 - .10, -hw - DOFF, z), (c + .06, -hw - DOFF, z), .034, .020, BRASS, s("rl", z), **{**IK, "step": .3})                                 # rails of the sliding door
    quadwall(b, (x0, hw, z0), (x0, .30, z0), (x0, .30, z1), (x0, hw, z1), s("a1"), (.52, .87), 1, t=.056, **W); quadwall(b, (x0, -.30, z0), (x0, -hw, z0), (x0, -hw, z1), (x0, -.30, z1), s("a2"), (.52, .87), 1, t=.056, **W); quadwall(b, (x0, .30, z0), (x0, -.30, z0), (x0, -.30, z1), (x0, .30, z1), s("a3"), (.52, 1.), 1, t=.056, glass=False, **W); prism(b, [(-.26, z0 + H * .52), (.26, z0 + H * .52), (.26, z1 - .05), (-.26, z1 - .05)], (A([x0 - .010, 0, 0]), np.stack([-Y, Z, -X], 1)), .022, VARN, s("a3b"), uvang=np.pi / 2)
    R0_ = lambda y: z1 + .012 + .125 * (1 - (np.asarray(y) / (hw + .13)) ** 2)
    for i in range(6):                                                                                              # filling between the walls and the curved roof
        p, q = q3(i), q3((i + 1) % 6); u = np.linspace(0, 1, 9); L_ = np.linalg.norm(q - p); e = (q - p) / L_; tz = R0_(p[1] + (q[1] - p[1]) * u) - z1; prism(b, [(0, -.045), (L_, -.045)] + [(L_ * v, z) for v, z in zip(u[::-1], tz[::-1])], (p + np.cross(e, Z) * .020, np.stack([e, Z, np.cross(e, Z)], 1)), .040, VARN, s("fi", i), uvang=0.)
    for i in (0, 1, 2, 3, 4, 5):                                                                                    # corner posts close the mitres
        e = unit(A([*(P[i] - P.mean(0)), 0])); beam(b, p3(i) - e * .012, q3(i) - e * .012, .088, .088, VARN, s("cp", i), up=e, **K6)
    # roof
    ov = .13; ox = x1 - lean; yo = hw + ov; poly = A([(x0 - .20, -yo), (ax - lean * .62 + .04, -yo), (ox + lf, -fy - .10), (ox + lf, fy + .10), (ax - lean * .62 + .04, yo), (x0 - .20, yo)]); R_ = lambda y: z1 + .012 + .125 * (1 - (np.asarray(y) / yo) ** 2); xe = lambda y: poly[2][0] if abs(y) <= poly[3][1] else poly[2][0] - (poly[2][0] - poly[1][0]) * (abs(y) - poly[3][1]) / (yo - poly[3][1]); ys = np.linspace(-yo, yo, 17); G = A([[(poly[0][0] + (xe(y) - poly[0][0]) * u, y, R_(y)) for y in ys] for u in np.linspace(0, 1, 9)])
    cloth(b, G + Z * .022, .020, CANVAS, s("rf"), .6); cloth(b, G - Z * .010, .034, VARN, s("cl"), .3); ed = np.vstack([G[0], G[1:, -1], G[-1, ::-1][1:], G[-2:0:-1, 0]]); ed = np.vstack([ed, ed[:1]]); E_ = A([ed[i] + (ed[i + 1] - ed[i]) * u for i in range(len(ed) - 1) for u in (0, .5)]); n_ = nrm_rows(np.cross(np.roll(E_, -1, 0) - np.roll(E_, 1, 0), Z)); cen = A([(x0 + x1) / 2, 0, 0]); n_ = n_ * np.sign(((E_ - cen) * n_).sum(1))[:, None]; tube(b, E_ + n_ * .004, .034, VARN, 9, s("ed"), closed=True); tube(b, E_ + n_ * .036, .013, STEELW, 7, s("es"), closed=True)
    for e in (-1, 1): Xh = np.linspace(x0 + .10, ax - .45, 4); [rod(b, (x, e * (yo - .16), R_(yo - .16)), (x, e * (yo - .16), R_(yo - .16) + .085), .011, STEELW, seed, 8) for x in Xh]; tube(b, [(Xh[0] - .06, e * (yo - .16), R_(yo - .16) + .085), *[(x, e * (yo - .16), R_(yo - .16) + .085) for x in Xh[1:-1]], (Xh[-1] + .06, e * (yo - .16), R_(yo - .16) + .085)], .014, STEELW, 8, s("hr", e))
    a = np.linspace(0, 3.6 * 2 * np.pi, 84); r = .040 + .0052 * a; ys_ = np.linspace(-.52, .52, 15); G = A([[(1.55 + 1.20 * ri * math.cos(ai) + .006 * math.sin(y * 9 + ai), .05 + y * (1 + .010 * math.sin(ai * 2.3)), float(R_(0)) + .155 + (ri * math.sin(ai) * .86 - .010 * math.cos(y * 11)) * (1 - .10 * math.exp(-((abs(y) - .30) / .05) ** 2))) for y in ys_] for ai, ri in zip(a, r)]); cloth(b, G, .0045, WAXED, s("tp"), .7); [tube(b, [(1.55 + .200 * math.cos(t), y, float(R_(0)) + .152 + .144 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 25)[:-1]], .009, ROPE, 7, s("ts", y), closed=True) for y in (-.25, .35)]          # rolled tarpaulin
    cx, cy = x0 + .36, -.66; zr = float(R_(cy)); lathe(b, [(0, -.03), (.150, -.03), (.150, .02), (.095, .05), (.088, .44), (.125, .455), (.128, .475), (.100, .50), (.100, .535), (.185, .555), (.190, .580), (.110, .655), (0, .675)], (cx, cy, zr), Z, 26, STOVE, s("ch"), closed=False); [rod(b, (cx + .10 * math.cos(q_), cy + .10 * math.sin(q_), zr + .48), (cx + .15 * math.cos(q_), cy + .15 * math.sin(q_), zr + .565), .007, IRON, seed, 6) for q_ in np.arange(6) * np.pi / 3]; mushroom_vent(b, (x0 + .20, .62, float(R_(.62)) + .01), .070, .26, s("mv"), STEELW)
    for e, m in ((1, RED), (-1, HULLG)): xl, yl = ax - .62, e * (yo - .075); zl = float(R_(yl)); prism(b, [(xl - .16, zl + .005), (xl + .16, zl + .005), (xl + .16, zl + .20), (xl - .16, zl + .20)], (A([0, yl - e * .045 - .009, 0]), XZY), .018, m, s("nb", e)); lathe(b, [(0, 0), (.040, 0), (.046, .02), (.046, .10), (.026, .13), (0, .14)], (xl, yl, zl + .02), Z, 16, GLASS, s("ng", e), closed=False); lathe(b, [(0, .002), (.018, .004), (.014, .07), (0, .09)], (xl, yl, zl + .02), Z, 10, GLOW, s("nl", e), closed=False); lathe(b, [(0, .128), (.050, .128), (.034, .165), (0, .175)], (xl, yl, zl + .02), Z, 16, BRASS, s("nc", e), closed=False); lathe(b, [(0, -.02), (.050, -.02), (.050, .022), (0, .022)], (xl, yl, zl + .01), Z, 16, BRASS, s("nf", e), closed=False)
    for e in (-1, 1): p = p3(2) * (1 - .87) + q3(2) * .87 if e < 0 else p3(3) * (1 - .87) + q3(3) * .87; o = A([p[0], e * .20, p[2] + .02]); d = unit(q3(2) - p3(2)); rod(b, o + X * .035, o + X * .060, .016, STEELW, seed, 10); beam(b, o + X * .050, o + X * .050 - d * .40 - Y * e * .13, .012, .010, IRON, s("wp", e), **IK); beam(b, o + X * .046 - d * .20 - Y * e * .10, o + X * .046 - d * .58 - Y * e * .13, .010, .016, STOVE, s("wb", e), **IK)          # wipers
    # inside
    zb = ZD; y0, y1 = .34, hw - .03; bx0, bx1 = x0 + .035, x0 + 1.95; beam(b, (bx0, (y0 + y1) / 2, zb + .41), (bx1, (y0 + y1) / 2, zb + .41), y1 - y0, .035, VARN, s("bk"), **K6); beam(b, (bx0, y0 + .012, zb + .195), (bx1, y0 + .012, zb + .195), .024, .39, VARN, s("bf"), **K6); beam(b, (bx1 - .012, y0 + .03, zb + .195), (bx1 - .012, y1, zb + .195), .024, .39, VARN, s("be"), **K6); beam(b, (bx0, y0 + .012, zb + .47), (bx1, y0 + .012, zb + .47), .024, .10, VARN, s("bl"), **K6)
    for i in range(2): u = bx0 + .10 + i * .92; prism(b, [(u, zb + .09), (u + .82, zb + .09), (u + .82, zb + .32), (u, zb + .32)], (A([0, y0 - .012, 0]), XZY), .012, OILED, s("dr", i)); [lathe(b, [(0, 0), (.015, 0), (.020, .016), (.014, .030), (0, .032)], (u + v, y0 - .012, zb + .205), -Y, 12, BRASS, seed, closed=False) for v in (.22, .60)]
    q = PBuf(); block(q, (bx1 - bx0 - .03, y1 - y0 - .06, .10), (0, 0, 0), mat=STRIPE, seed=s("mt"), r=.035, step=.09, amp=.008, freq=5.); b.merge(q.xform(t=((bx0 + bx1) / 2, (y0 + y1) / 2 + .015, zb + .475))); q = PBuf(); block(q, (1.05, y1 - y0 - .02, .045), (0, 0, 0), mat=WOOL, seed=s("wb"), r=.020, step=.07, amp=.012, freq=6.); b.merge(q.xform(rot("z", .03), (bx1 - .60, (y0 + y1) / 2 + .015, zb + .535))); q = PBuf(); pillow_body(q, (0, 0, 0), .38, .50, .15, s("pw"), CANVAS, 3.4, .006, .005); b.merge(q.xform(rot("y", -.22), (bx0 + .24, (y0 + y1) / 2, zb + .615)))
    for z, w in ((1.42, .20), (1.72, .17)): beam(b, (x0 + .03 + w / 2, -.28, zb + z), (x0 + .03 + w / 2, .92, zb + z), w, .022, VARN, s("sh", z), **K6); beam(b, (x0 + .03 + w, -.28, zb + z + .035), (x0 + .03 + w, .92, zb + z + .035), .012, .050, VARN, s("sl", z), **K6)
    g = np.random.default_rng(seed + 5); y = -.24
    while y < .30: t_ = g.uniform(.026, .048); hh = g.uniform(.17, .23); book(b, (x0 + .175, y + t_ / 2, zb + 1.431), np.stack([Y, -X, Z], 1), hh, .135, t_, int(g.integers(0, 8)), int(g.integers(1e6))); y += t_ + .002
    for i, yy in enumerate((.42, .56, .72)): lathe(b, [(0, 0), (.044, 0), (.050, .02), (.050, .10), (.034, .13), (.034, .15), (0, .15)], (x0 + .13, yy, zb + 1.432), Z, 18, (BROWNCOP, BRASS, BROWNCOP)[i], s("jr", i), closed=False); lathe(b, [(0, .148), (.037, .148), (.037, .168), (0, .172)], (x0 + .13, yy, zb + 1.432), Z, 16, OILED, s("jl", i), closed=False)
    lathe(b, [(0, 0), (.20, 0), (.20, .012), (.185, .03), (.185, .40), (.205, .41), (.205, .44), (0, .44)], (cx, cy, zb + .10), Z, 26, STOVE, s("sv"), closed=False); [rod(b, (cx + .15 * math.cos(a_), cy + .15 * math.sin(a_), zb), (cx + .14 * math.cos(a_), cy + .14 * math.sin(a_), zb + .12), .016, IRON, seed, 8) for a_ in (.8, 2.4, 3.9, 5.5)]; prism(b, [(-.075, 0), (.075, 0), (.075, .15), (-.075, .15)], (A([cx + .190, cy, zb + .20]), np.stack([Y, Z, X], 1)), .020, IRON, s("sd")); [beam(b, (cx + .193, cy + v, zb + .225), (cx + .193, cy + v, zb + .325), .020, .003, EMBER, s("sg", v), up=X, r=.0005, step=.2, amp=0.) for v in (-.045, -.015, .015, .045)]; rod(b, (cx, cy, zb + .53), (cx, cy, zr + .01), .055, STOVE, s("sp"), 18); [lathe(b, [(.052, v), (.064, v), (.064, v + .035), (.052, v + .035)], (cx, cy, zb), Z, 18, IRON, seed) for v in (.62, 1.30)]; prism(b, [(cx - .27, cy - .24), (cx + .27, cy - .24), (cx + .27, cy + .27), (cx - .27, cy + .27)], (A([0, 0, zb + .008]), np.eye(3)), .010, IRON, s("sh"))
    xc = x1 - .70; beam(b, (xc, -.50, zb + .93), (xc, .30, zb + .93), .30, .040, VARN, s("cn"), **K6); [beam(b, (xc + .03, y_, zb), (xc + .03, y_, zb + .915), .20, .035, VARN, s("cl", y_), up=Y, **K6) for y_ in (-.46, .26)]; prism(b, [(-.44, 0), (.24, 0), (.24, .90), (-.44, .90)], (A([xc + .06, 0, zb + .005]), np.stack([-Y, Z, -X], 1)), .022, VARN, s("cb"))
    q = PBuf(); loop(q, (0, 0, 0), .235, .016, Z, VARN, s("wh"), 36, 8); [rod(q, (0, 0, 0), (.295 * math.cos(a_), .295 * math.sin(a_), 0), .011, VARN, seed, 8) for a_ in np.arange(6) * np.pi / 3]; rnd(q, [(0, -.06), (.040, -.06), (.048, 0), (.034, .026), (0, .030)], (0, 0, 0), BRASS, s("hb"), 18); b.merge(q.xform(basis((-1, 0, .10)), (xc - .215, -.12, zb + .90))); rod(b, (xc - .16, -.12, zb + .90), (xc - .04, -.12, zb + .905), .022, BRASS, s("wa"), 12)
    lathe(b, [(0, 0), (.090, 0), (.090, .015), (.066, .03), (.066, .06), (.078, .065), (.078, .085), (0, .085)], (xc + .02, -.12, zb + .95), Z, 24, BRASS, s("co"), closed=False); lathe(b, [(0, .086), (.070, .086), (.052, .120), (0, .132)], (xc + .02, -.12, zb + .95), Z, 20, GLASS, s("cg"), closed=False); beam(b, (xc - .02, .14, zb + .95), (xc - .02, .14, zb + 1.06), .035, .060, BRASS, s("lv"), up=Y, **IK); rod(b, (xc - .02, .14, zb + 1.03), (xc - .08, .14, zb + 1.22), .008, BRASS, seed, 8); blob(b, (xc - .083, .14, zb + 1.23), (.020,) * 3, OILED, seed, 1, 0.)
    L = A([x0 + 1.02, .18, z1 - .26]); rod(b, L + Z * .10, (L[0], L[1], float(R_(L[1])) - .02), .006, BRASS, seed, 8); lamp_globe(b, L - Z * .10, .062, s("lp")); return P, Q, R_, poly, (cx, cy)
def mast(b, h, seed, x=-.02, top=8.7):
    """Pole mast with bands, boom with the furled tanned sail, stays and shrouds."""
    s = lambda *k: key_seed(seed, *k); H = top - ZD; lathe(b, [(0, 0), (.150, 0), (.150, .08), (.128, .10), (.124, 2.6), (.104, 5.2), (.066, H - .10), (.050, H), (0, H + .005)], (x, 0, ZD), Z, 24, VARN, s("m"), closed=False, along=True); [lathe(b, [(.08, z - .045), (.137, z - .045), (.137, z + .045), (.08, z + .045)], (x, 0, ZD), Z, 24, IRON, s("b", z)) for z in (2.02, 2.72)]; lathe(b, [(.07, 5.55), (.112, 5.55), (.112, 5.64), (.07, 5.64)], (x, 0, ZD), Z, 24, IRON, s("b5")); lathe(b, [(0, 0), (.070, 0), (.080, .02), (.070, .05), (0, .065)], (x, 0, top), Z, 16, BRASS, s("t"), closed=False)
    zb = ZD + 2.36; e0, e1 = A([x - .16, 0, zb]), A([x - 4.35, 0, zb + .42]); d = unit(e1 - e0); Lb = float(np.linalg.norm(e1 - e0)); [beam(b, (x - .10, e * .045, zb), (x - .28, e * .045, zb + .012), .012, .070, IRON, s("gj", e), **IK) for e in (-1, 1)]; lathe(b, [(0, 0), (.050, 0), (.062, .5), (.066, Lb * .5), (.044, Lb), (0, Lb + .008)], e0, d, 18, VARN, s("bm"), closed=False, along=True); furled(b, e0 + d * .16 + Z * .20, e1 - d * .30 + Z * .15, .215, s("sl"), ties=9); hd = A([x, 0, ZD + 5.60])
    for y in (-.03, .03): tube(b, [e1 - d * .10 + Y * y, hd - X * .10 + Y * y], .010, ROPE, 6, s("tl", y))
    rnd(b, [(0, -.03), (.075, -.03), (.080, 0), (.075, .03), (0, .03)], hd - X * .16 - Z * .06, OILED, s("bk"), 18, axis=Y); q = e1 - d * .16; st = A([-6.25, 0, h.zs(.05) + .05]); [tube(b, [q + Y * y - Z * .05, st + Y * y * 2], .010, ROPE, 6, s("sc", y)) for y in (-.05, .05)]
    for e in (-1, 1):
        for i, xx in enumerate((.30, .72)):
            t_ = xt(h, xx); p = h.pt(t_, 1., e) + A([0, e * .040, .055]); q1 = A([x, e * .055, ZD + 7.32 + .06 * i]); d1 = unit(q1 - p); tube(b, [p + d1 * .40, q1], .012, ROPE, 6, s("sh", e, i)); [rnd(b, [(0, -.020), (.052, -.020), (.058, 0), (.052, .020), (0, .020)], p + d1 * v, OILED, s("dd", v), 16, axis=np.cross(d1, X)) for v in (.12, .37)]; [tube(b, [p + d1 * .12 + X * o, p + d1 * .37 + X * o], .006, ROPE, 5, seed) for o in (-.026, 0, .026)]; rod(b, p - Z * .05, p + d1 * .09, .012, IRON, seed, 8)
    tube(b, [(x, 0, ZD + 7.6), h.pt(1., 1.) * [1, 0, 1] + A([-.05, 0, .16])], .012, ROPE, 6, s("fs")); tube(b, [(x, 0, ZD + 7.6), st + Z * .02], .012, ROPE, 6, s("bs")); p = A([x + .16, 0, ZD + 6.55]); beam(b, (x + .05, 0, p[2] - .01), (p[0] + .05, 0, p[2] - .01), .05, .014, IRON, s("lb"), **IK); lathe(b, [(0, 0), (.045, 0), (.052, .02), (.052, .11), (.030, .14), (0, .15)], p, Z, 16, GLASS, s("lg"), closed=False); lathe(b, [(0, .004), (.018, .006), (.014, .07), (0, .09)], p, Z, 10, GLOW, s("ll"), closed=False); lathe(b, [(0, .138), (.056, .138), (.038, .180), (0, .19)], p, Z, 16, BRASS, s("lc"), closed=False)
    return zb
def winch(b, c, seed):
    """Trawl winch: two drums of wire between three cheeks, spur gear, brake wheels, warping heads."""
    q = PBuf(); s = lambda *k: key_seed(seed, *k); zs = .50
    [beam(q, (x, -.80, .045), (x, .80, .045), .13, .09, OILED, s("bed", x), **TM) for x in (-.24, .24)]
    for y in (-.62, 0, .62): prism(q, [(-.34, 0), (.34, 0), (.34, .05), (.15, .44), (.12, .60), (-.12, .60), (-.15, .44), (-.34, .05)], (A([0, y - .020, .090]), XZY), .040, GIRON, s("ck", y)); lathe(q, [(0, -.050), (.062, -.050), (.066, -.040), (.066, .040), (.062, .050), (0, .050)], (0, y, zs + .09), Y, 18, GIRON, s("br", y), closed=False); [bolt(q, (x, y + e * .045, .090), Z, .011, seed) for x in (-.26, .26) for e in (-1, 1)]
    rod(q, (0, -.98, zs + .09), (0, .98, zs + .09), .030, STEELW, s("sf"), 16)
    for e in (-1, 1):
        for y in (.075, .545): lathe(q, [(.05, -.012), (.265, -.012), (.270, -.004), (.270, .004), (.265, .012), (.05, .012)], (0, e * y, zs + .09), Y, 34, GIRON, s("fl", e, y))
        n = 17; a = np.linspace(0, n * 2 * np.pi, n * 20 + 1); tube(q, np.stack([.186 * np.cos(a), e * np.linspace(.098, .522, len(a)), zs + .09 + .186 * np.sin(a)], 1), .0135, STEELW, 6, s("wr", e)); rod(q, (0, e * .075, zs + .09), (0, e * .545, zs + .09), .176, STEELW, s("co", e), 26)
        lathe(q, [(0, 0), (.105, 0), (.110, .010), (.074, .05), (.066, .12), (.078, .19), (.115, .225), (.118, .240), (0, .245)], (0, e * .720, zs + .09), Y * e, 26, STEELW, s("wh", e), closed=False)
        w = A([-.42, e * .66, .62]); rod(q, (-.10, e * .60, .30), w, .012, IRON, seed, 8); iron_wheel(q, w, .115, .018, s("hw", e), 5, unit(A([-.32, e * .06, .32])), RED, .020, .007)
    g = PBuf(); gear(g, (0, 0, 0), 36, .013, .044, s("g1"), spokes=6, bore=.03, hub=.06); q.merge(g.xform(rot("z", np.pi / 2), (0, .665, zs + .09))); g = PBuf(); gear(g, (0, 0, 0), 14, .013, .044, s("g2"), phase=.22); q.merge(g.xform(rot("z", np.pi / 2), (.325, .665, zs + .09))); rod(q, (.325, .60, zs + .09), (.325, .80, zs + .09), .022, STEELW, s("ps"), 14); beam(q, (.325, .755, .09), (.325, .755, zs + .16), .080, .040, GIRON, s("pp"), up=Y, **KG)
    return b.merge(q.xform(t=c))
def gallows(b, h, x, s, seed):
    """Riveted iron arch at the quarter that carries the trawl boards. Returns the hanging point."""
    ya, yf = side_in(h, x - .48) - .10, side_in(h, x + .48) - .10; lean = .40; zt = ZD + 2.30; R = .48; k = lambda z: lean * (z - ZD) / (zt - ZD); a = np.linspace(np.pi, 0, 19); arch = [(x + R * math.cos(t), zt - R + R * math.sin(t)) for t in a]; L = [(x - R, z) for z in np.linspace(ZD + .02, zt - R - .10, 9)] + arch + [(x + R, z) for z in np.linspace(zt - R - .10, ZD + .02, 9)]; y_ = lambda px: ya + (yf - ya) * (px - x + R) / (2 * R)
    P = A([(px, s * (y_(px) + k(z)), z) for px, z in L]); n = unit(np.cross(A([1, s * (yf - ya) / (2 * R), 0]), A([0, s * lean / (zt - ZD), 1]))); ibar(b, P, n, .125, .105, key_seed(seed, "a"), mat=GIRON, pitch=.15, r=.008)
    for px, yy in ((x - R, ya), (x + R, yf)): lobox(b, [(.24, .22, .018)], [(px, s * yy, ZD + .010)], np.eye(3), GIRON, seed, 0.); [bolt(b, (px + u, s * yy + v, ZD + .019), Z, .012, seed) for u in (-.09, .09) for v in (-.08, .08)]
    top = A([x, s * (y_(x) + k(zt)), zt]); sh = A([x + R * .55, s * (y_(x + R * .55) + k(zt - .10) - .05), zt - .12]); ft = A([x + .30, s * (side_in(h, x + .30) - .86), ZD]); beam(b, sh, ft + Z * .01, .070, .055, GIRON, key_seed(seed, "st"), **KG); lobox(b, [(.17, .17, .016)], [ft + Z * .009], np.eye(3), GIRON, seed, 0.)
    c = top + A([0, s * .05, -.30]); beam(b, top - Z * .05, c + Z * .13, .050, .016, IRON, key_seed(seed, "sw"), up=X, **IK); [lathe(b, [(0, 0), (.100, 0), (.104, .008), (.100, .016), (0, .016)], c + n * (e * .034 - .008), n, 22, GIRON, key_seed(seed, "bk", e), closed=False) for e in (-1, 1)]; lathe(b, [(0, -.022), (.092, -.022), (.078, 0), (.092, .022), (0, .022)], c, n, 22, STEELW, key_seed(seed, "sv"), closed=False); rod(b, c - n * .058, c + n * .058, .016, STEELW, seed, 10); hk = c - Z * .16; loop(b, hk, .040, .011, n, IRON, seed, 18, 8); beam(b, c - Z * .085, hk + Z * .034, .050, .014, IRON, seed, up=X, **IK); return hk - Z * .042
def davit(b, c, seed, yaw):
    """Riveted green jib on the foredeck with chain and hook."""
    q = PBuf(); lathe(q, [(0, 0), (.150, 0), (.150, .025), (.095, .05), (.085, .42), (.100, .44), (.100, .48), (0, .48)], (0, 0, 0), Z, 24, GIRON, seed, closed=False); [bolt(q, (.122 * math.cos(a), .122 * math.sin(a), .025), Z, .011, seed) for a in np.arange(6) * np.pi / 3 + .3]
    J = A([.02, 0, .95]); P = path(seed, [(0, 0, .40), (0, 0, .95), (.18, 0, 1.38), (.62, 0, 1.70), (1.16, 0, 1.80)], 0, 26)
    for e in (-1, 1): sweep(q, P + Y * e * .055, Y, nrm_rows(np.cross(np.gradient(P, axis=0), Y)), .014, np.linspace(.17, .10, 26), GIRON, key_seed(seed, "j", e), 8, 7., .5); nails(q, [p + Y * e * .0625 + o * nrm_rows(np.cross(np.gradient(P, axis=0), Y))[i] for i, p in enumerate(P) if i % 2 for o in (-.045, .045)], Y * e, .009, seed, GIRON)
    [rod(q, P[i] - Y * .062, P[i] + Y * .062, .016, STEELW, seed, 10) for i in (4, 9, 14, 19)]; beam(q, (.34, 0, .46), P[16] - Z * .03, .050, .050, GIRON, seed + 4, **KG); beam(q, (.06, 0, .44), (.36, 0, .46), .07, .05, GIRON, seed + 5, **KG)
    for e in (-1, 1): lathe(q, [(0, 0), (.090, 0), (.094, .008), (.090, .014), (0, .014)], P[-1] + Y * (e * .070 - .007), Y, 24, GIRON, key_seed(seed, "h", e), closed=False)
    lathe(q, [(0, -.040), (.082, -.040), (.066, -.014), (.066, .014), (.082, .040), (0, .040)], P[-1], Y, 22, STEELW, seed, closed=False); e = P[-1] + X * .072; core_ = [e, e - Z * .62]; from_ = PBuf(); chain(from_, core_, .0085, seed); q.merge(from_); hk = e - Z * .64; tube(q, path(seed, [hk + Z * .03, hk - Z * .06, hk + A([.052, 0, -.115]), hk + A([.088, 0, -.055])], 0, 12), .013, STEELW, 8, seed); chain(q, [P[-1] - X * .070 + Z * .02, P[14] + Z * .085, P[8] + A([-.05, 0, .10]), (-.03, 0, .62)], .0085, seed + 2); iron_wheel(q, (-.02, .095, .60), .17, .026, seed + 6, 5, Y, IRON, .026, .010); rod(q, (-.02, -.09, .60), (-.02, .11, .60), .018, STEELW, seed, 12)
    return b.merge(q.xform(rot("z", yaw), A(c, float)))
def capstan(b, c, seed, s=1.):
    """Iron capstan with a waisted drum."""
    return lathe(b, [(0, 0), (.21 * s, 0), (.21 * s, .03 * s), (.15 * s, .06 * s), (.11 * s, .13 * s), (.095 * s, .26 * s), (.12 * s, .36 * s), (.17 * s, .39 * s), (.175 * s, .43 * s), (.13 * s, .455 * s), (0, .47 * s)], c, Z, 28, STEELW, seed, closed=False, grime=.7)
def trunk(b, c, L, W, H, yaw, seed): return luggage(b, c, L, W, H, yaw, seed, HULLG, 2)
HATCH = (-3.62, -2.68, -.56, .56)
@lean(.70)
def trawler(seed):
    b = PBuf(); h = lines(); s = lambda *k: key_seed(seed, *k); strakes(b, h, s("pl")); backbone(b, h, s("bb")); capping(b, h, s("cap")); zf = ZF; xf = (TF - .5) * h.L
    T = np.r_[.004, .012, .026, .045, .07, .10, .135, np.linspace(.17, TF + .004, 18)]; hx = HATCH; deck_boards(b, (T - .5) * h.L, lambda x: max(h.half(xt(h, x), ZD - .02) - .002, .01), ZD, .135, s("dk"), [hx]); T = np.linspace(TF, .990, 14); deck_boards(b, (T - .5) * h.L, lambda x: max(h.half(xt(h, x), zf - .02) - .002, .01), zf, .125, s("fd"))
    # bulkhead of the foredeck, locker door, steps
    hf = side_in(h, xf, ZD + .3, .045); boards(b, (xf + .02, hf - .02, ZD), (xf + .02, -hf + .02, ZD), Z, zf - ZD - .045, s("bh"), VARN, (.13, .17), .030); beam(b, (xf - .015, -hf - .02, zf - .055), (xf - .015, hf + .02, zf - .055), .060, .10, OILED, s("bt"), **TM)
    prism(b, [(-.80, .06), (-.10, .06), (-.10, .56), (-.80, .56)], (A([xf - .012, 0, ZD]), np.stack([-Y, Z, -X], 1)), .016, HULLG, s("ld")); [strap_hinge(b, (xf - .012, .80, ZD + z), -Y, -X, .26, s("lh", z), .036) for z in (.16, .46)]; lathe(b, [(0, 0), (.020, 0), (.026, .022), (.018, .040), (0, .043)], (xf - .012, .17, ZD + .31), -X, 14, BRASS, seed, closed=False)
    ys = -hf + .56; beam(b, (xf - .22, ys - .30, ZD + .320), (xf - .22, ys + .30, ZD + .320), .42, .040, OILED, s("s1"), **TM); [beam(b, (xf - .22, ys + e * .27, ZD), (xf - .22, ys + e * .27, ZD + .30), .37, .036, OILED, s("s2", e), up=Y, **TM) for e in (-1, 1)]; prism(b, [(-.255, .0), (.255, .0), (.255, .285), (-.255, .285)], (A([xf - .385, ys, ZD + .01]), np.stack([-Y, Z, -X], 1)), .020, OILED, s("s3"))
    P, Q, R_, poly, st = wheelhouse(b, h, s("wh")); mast(b, h, s("ma")); winch(b, (-1.72, 0, ZD), s("wi"))
    # fish hold: coaming, lined hold below
    x0, x1, y0, y1 = hx; zc = ZD + .30
    for y in (y0 + .03, y1 - .03): beam(b, (x0, y, (ZD - .06 + zc) / 2), (x1, y, (ZD - .06 + zc) / 2), .060, zc - ZD + .06, HULLG, s("cx", y), **TM)
    for x in (x0 + .03, x1 - .03): beam(b, (x, y0 + .06, (ZD - .06 + zc) / 2), (x, y1 - .06, (ZD - .06 + zc) / 2), .060, zc - ZD + .06, HULLG, s("cy", x), **TM)
    zh = -.42; [boards(b, p, q, Z, ZD - .05 - zh, s("hb", i), PINE, (.13, .18), .026) for i, (p, q) in enumerate((((x0 + .02, y0 + .034, zh), (x1 - .02, y0 + .034, zh)), ((x1 - .034, y0 + .05, zh), (x1 - .034, y1 - .05, zh)), ((x1 - .02, y1 - .034, zh), (x0 + .02, y1 - .034, zh)), ((x0 + .034, y1 - .05, zh), (x0 + .034, y0 + .05, zh))))]; slats(b, (x0 + .05, y0 + .05, zh + .02), (x1 - .05, y0 + .05, zh + .02), Y, 6, .155, .028, s("hf"), PINE, .010); prism(b, [(x0 + .02, y0 + .02), (x1 - .02, y0 + .02), (x1 - .02, y1 - .02), (x0 + .02, y1 - .02)], (A([0, 0, zh + .004]), np.eye(3)), .012, STOVE, s("hu"))
    # gallows, foredeck gear, rails
    hg = [gallows(b, h, -4.95, e, s("ga", e)) for e in (-1, 1)]; davit(b, (5.10, -.62, zf), s("dv"), -.62); capstan(b, (5.55, .10, zf), s("cp"), .92); trunk(b, (4.52, .66, zf), .82, .50, .42, 0, s("tr")); coil(b, (4.62, -.72, zf), .24, .020, 5, 4, s("c1")); coil(b, (-6.0, .30, ZD), .22, .018, 5, 3, s("c2"))
    [bitts(b, (x, y, z), s("bt", x, y), .40, .060) for x, y, z in ((6.12, -.20, zf), (6.12, .20, zf), (-5.92, -.52, ZD), (-5.92, .72, ZD))]
    rz = lambda t: float(h.zs(t)) + .055; fx = lambda t, e: A([float(h.pt(t, 1.)[0]), e * (float(h.pt(t, 1.)[1]) - .035), rz(t)])
    for e in (-1, 1): railing_pipe(b, [fx(t, e) for t in np.linspace(.700, .955, 9)], (.17, .36), s("rf", e), STEELW, .017, .70); railing_pipe(b, [fx(t, e) for t in np.linspace(.205, xt(h, GATE[0]) - .012, 6)], (.36,), s("ra", e), STEELW, .017, .75)
    bow = h.pt(1., 1.) * [1, 0, 1] + A([.02, 0, .055]); tube(b, [fx(.955, 1) + Z * .36, bow + A([-.10, .10, .36]), bow + A([-.10, -.10, .36]), fx(.955, -1) + Z * .36], .017, STEELW, 9, s("rb"))
    # rope round the bow, anchor, side fittings
    for e in (-1, 1): TT = np.linspace(.80, .992, 24); laid(b, [h.pt(t, .80 + .06 * math.sin((t - .80) / .192 * np.pi / 2), e, .118) for t in TT] + ([h.pt(1., .86, 1) * [1, 0, 1] + X * .14] if e > 0 else [h.pt(1., .86, 1) * [1, 0, 1] + A([.14, 0, .008])]), .058, s("bw", e)); p, n0 = boat_side(b, h, .80, 1.02, e, .06); rnd(b, [(0, 0), (.085, 0), (.095, .012), (.070, .030), (0, .030)], h.pt(.80, .80, e, .055), STEELW, s("he", e), 20, axis=n0)
    pa, na = boat_side(b, h, .925, 1.05, 1, .055); anchor(b, pa - Z * .62 + na * .055, np.stack([unit(np.cross(Z, na)), na, Z], 1), .60, s("an")); rnd(b, [(.050, 0), (.088, 0), (.092, .014), (.060, .030)], pa + Z * .13 - na * .01, IRON, s("hw"), 20, axis=na)
    fewer(b, {GLASS: PANE, BROWNCOP: BRASS, PAPER: CANVAS, LEATHER: WAXED, PINE: TIMBER, IRON: STOVE})
    H = [q for q in shell(h)] + [[(x, e * y, z) for x in (xf + .005, 5.4, 6.55) for y in (0, max(h.half(xt(h, x), zf) - .02, .02)) for e in (-1, 1) for z in (ZD, zf)]] + [box_hull(xf - .43, xf - .01, ys - .31, ys + .31, ZD, ZD + .34)]
    z1 = ZD + WZ; w3 = lambda i, j, za=ZD, zb=z1: [(*(P[k] + (Q[k] - P[k]) * (z - ZD) / WZ + o * A([*(unit(A([*(P[k] - P.mean(0)), 0]))[:2])])), z) for k in (i, j) for z in (za, zb) for o in (-.05, .035)]
    H += [w3(1, 2), w3(2, 3), w3(3, 4), w3(4, 5), box_hull(WX0 - .04, WX0 + .05, -WHW, WHW, ZD, z1), box_hull(WX0, DOOR[0], -WHW - .035, -WHW + .035, ZD, z1), box_hull(DOOR[1], WX1 - .56, -WHW - .035, -WHW + .035, ZD, z1), box_hull(DOOR[0], DOOR[1], -WHW - .035, -WHW + .035, z1 - .10, z1), [(x, y, z) for x, y in poly for z in (z1, z1 + .15)], box_hull(WX0 + .03, WX0 + 1.95, .33, WHW - .03, ZD, ZD + .56), box_hull(WX0 + .03, WX0 + .25, -.28, .92, ZD + 1.40, ZD + 1.95), box_hull(st[0] - .21, st[0] + .21, st[1] - .21, st[1] + .21, ZD, ZD + .54), box_hull(WX1 - .92, WX1 - .55, -.52, .32, ZD, ZD + 1.05)]
    H += [box_hull(-.17, .13, -.15, .15, ZD, 8.75), box_hull(-4.5, -.3, -.20, .20, ZD + 2.30, ZD + 3.05), box_hull(-2.16, -1.36, -.98, .98, ZD, ZD + .90), box_hull(x0, x1, y0, y1, ZD - .3, zc), box_hull(5.10 - .16, 5.10 + .16, -.78, -.46, zf, zf + 1.4), box_hull(5.35, 5.75, -.10, .30, zf, zf + .43), box_hull(4.09, 4.95, .39, .93, zf, zf + .44)]
    for e in (-1, 1):
        for x in (-5.43, -4.47): yy = side_in(h, x) - .10; H.append([(x + u, e * (yy + v + (.40 * w)), ZD + 2.30 * w) for u in (-.07, .07) for v in (-.07, .07) for w in (0, 1)])
        H.append([(x, e * (side_in(h, -4.95) - .10 + .40 + v), ZD + 2.30 + w) for x in (-5.4, -4.5) for v in (-.07, .07) for w in (-.35, .05)])
    gz = float(h.zs(xt(h, -.60))); C = [("boarding starboard", (-.60, -float(h.half(.457, ZD)) - .05, ZD), (0, -1, 0)), ("boarding port", (-.60, float(h.half(.457, ZD)) + .05, ZD), (0, 1, 0)), ("wheelhouse door", (DOOR[0], -WHW - DOFF, ZD + .085), (0, -1, 0)), ("hatch cover", ((x0 + x1) / 2, 0, zc), (0, 0, 1)), ("searchlight", (2.42, -.62, float(R_(-.62)) + .030), (0, 0, 1)), ("trawl board starboard", tuple(hg[0]), (0, 0, -1)), ("trawl board port", tuple(hg[1]), (0, 0, -1)), ("net on deck", (-4.55, 0, ZD), (0, 0, 1))]
    C += [("fender %s %d" % ("starboard" if e < 0 else "port", i + 1), tuple(h.pt(t, 1., e) + A([0, e * .20, .055])), (0, e, 0)) for e in (-1, 1) for i, t in enumerate((.26, .40, .60, .72))]; C += [("gate starboard", (-.60, -float(h.pt(.457, 1.)[1]) + .035, ZD), (0, -1, 0)), ("gate port", (-.60, float(h.pt(.457, 1.)[1]) - .035, ZD), (0, 1, 0))]
    return res(b, H, pivot="on the waterline amidships; the bow points to +X", view=pier_view(h, eye=3.4, fill=.86, az=-55), close=dict(at=(1.7, -1.0, 1.75), dist=4.4, pitch=12, az=-62), connections=C, notes=NOTE)
def shell(h, n=9, wall=.10):
    """Collision: bottom blocks up to the deck, bulwarks with a gap at the gate."""
    H = []; e = np.r_[np.linspace(0, .46, 6), np.linspace(.46, 1, 7)[1:]]
    for a, c in zip(e[:-1], e[1:]): H.append([tuple(h.pt(t, q, s, .03) * [1, 1, 1]) for t in (a, c) for q in (.02, h.q_at(t, ZD) * .6, h.q_at(t, ZD)) for s in (-1, 1)]); H[-1] = [(x, y, min(z, ZD)) for x, y, z in H[-1]]
    g0, g1 = xt(h, GATE[0]), xt(h, GATE[1])
    for a, c in list(zip(np.r_[0, .06, .16, .28, g0][:-1], np.r_[0, .06, .16, .28, g0][1:])) + list(zip(np.linspace(g1, 1., 7)[:-1], np.linspace(g1, 1., 7)[1:])):
        for s in (-1, 1): H.append([tuple(h.pt(t, q, s, o) + A([0, 0, .055 * (q == 1.)])) for t in (a, c) for q in (h.q_at(t, ZD), 1.) for o in (.05, -wall)])
    return H
NOTE = "Fishing trawler after the harbour pictures: 14 x 4.6 m, double-ended carvel hull, dark green with a cream stripe over a red bottom, varnished walk-in wheelhouse, pole mast with a furled tanned sail, trawl winch with two drums, riveted gallows at both quarters, fish hold with a real opening, davit and capstan on the raised foredeck. 8.7 m high above the water, draught 1.6 m with the keel. The deck lies 0.62 m above the water and is walkable from the gate in the bulwark (0.90 m wide, both sides) to the stern, round the wheelhouse on both sides, into the wheelhouse (sliding door, 0.90 m wide, sill 9 cm) and over one step to the foredeck. Loose parts at connection points: sliding door, hatch cover, gate boards, trawl boards, searchlight, fenders, net. The hold is closed for bodies at the level of the coaming."

# ---------------------------------------------------------------- loose parts of the trawler
BP = "Loose part of ORRA-1406_Trawler14m_GreenHull; "
def door_leaf(seed):
    b = PBuf(); W, H = .96, 1.98; f = lambda x, z: A([x, 0, z]); s = lambda *k: key_seed(seed, *k)
    quadwall(b, f(0, 0), f(W, 0), f(W, H), f(0, H), seed, (.48, .90), 1, VARN, .085, .040); [prism(b, [(x, z) for x, z in ((x0, .14), (x0 + .335, .14), (x0 + .335, .80), (x0, .80))], (A([0, -.016, 0]), XZY), .012, VARN, s("pn", x0), uvang=np.pi / 2) for x0 in (.115, .510)]
    for z in (.022, H - .022):
        for x in (.12, W - .12): rnd(b, [(0, -.010), (.024, -.010), (.018, -.003), (.018, .003), (.024, .010), (0, .010)], (x, -.012, z), BRASS, s("r", x, z), 16, axis=Y)
    for x in (.05,): beam(b, (x, -.024, .92), (x, -.024, 1.08), .050, .006, BRASS, s("ph"), up=Y, **IK); [rod(b, (x, -.024, z), (x, -.062, z), .007, BRASS, seed, 8) for z in (.94, 1.06)]; rod(b, (x, -.060, .925), (x, -.060, 1.075), .009, BRASS, seed, 10); beam(b, (x, .024, .95), (x, .024, 1.05), .034, .008, BRASS, s("pi"), up=Y, **IK)
    return res(b, [box_hull(0, W, -.03, .03, 0, H)], pivot="lower front corner of the closed leaf (its aft edge at x = 0), on the sill, middle of the leaf thickness", view=dict(az=-112, fill=1.0), close=dict(at=(.25, 0, 1.05), dist=1.2, az=-110, pitch=8), connections=[("hang", (0, 0, 0), (0, 1, 0))], notes=BP + "sliding door of the wheelhouse, 0.96 x 1.98 m, varnished, one light, brass rollers and handles. Place it at 'wheelhouse door' to shut; move it by -0.92 m along the boat (local X) to open.")
def hatch_cover(seed):
    b = PBuf(); L, W = HATCH[1] - HATCH[0], HATCH[3] - HATCH[2]; s = lambda *k: key_seed(seed, *k); slats(b, (-L / 2 - .02, -W / 2 - .02, .024), (L / 2 + .02, -W / 2 - .02, .024), Y, 6, (W + .04 - .02) / 6, .038, seed, OILED, .004)
    for x in (-L / 2 - .012, L / 2 + .012): beam(b, (x, -W / 2 - .03, .000), (x, W / 2 + .03, .000), .034, .090, OILED, s("e", x), **TM)
    for y in (-W / 2 - .012, W / 2 + .012): beam(b, (-L / 2 + .006, y, .000), (L / 2 - .006, y, .000), .034, .090, OILED, s("g", y), **TM)
    for x in (-.26, .26): beam(b, (x, -W / 2 - .034, .049), (x, W / 2 + .034, .049), .050, .008, STOVE, s("i", x), **IK); nails(b, [(x + o, y, .053) for y in np.linspace(-W / 2, W / 2, 7) for o in (-.014, .014)], Z, .006, seed, STOVE); loop(b, (x, 0, .070), .045, .008, X, STOVE, seed, 20, 7); [rod(b, (x - .012, v, .050), (x + .012, v, .050), .010, STOVE, seed, 8) for v in (-.045, .045)]
    return res(b, [box_hull(-L / 2 - .03, L / 2 + .03, -W / 2 - .03, W / 2 + .03, -.045, .055)], pivot="middle of the hatch, on top of the coaming", view=dict(small(.05, 50, .80, .60), az=-122), close=dict(at=(-.2, -.2, .04), dist=1.0, az=-125, pitch=28), connections=[("coaming", (0, 0, 0), (0, 0, -1))], notes=BP + "cover of the fish hold, 1.00 x 1.18 m, six boards with iron straps and two lifting rings. Lies on 'hatch cover'; without it one looks into the boarded hold.")
def gate_boards(seed):
    b = PBuf(); W = GATE[1] - GATE[0] - .19; [beam(b, (-W / 2, 0, .012 + .148 * i + .070), (W / 2, 0, .012 + .148 * i + .070), .034, .142, HULLG, key_seed(seed, i), **TM) for i in range(3)]; beam(b, (-W / 2, 0, .490), (W / 2, 0, .490), .120, .050, OILED, seed + 5, **TM); [beam(b, (x, .024, .01), (x, .024, .46), .012, .050, STOVE, key_seed(seed, "s", x), up=X, **IK) for x in (-.22, .22)]; [nails(b, [(x, .031, .012 + .148 * i + o) for i in range(3) for o in (.04, .10)], Y, .007, seed, STOVE) for x in (-.22, .22)]; [tube(b, path(seed, [(x - .055, 0, .513), (x - .045, 0, .56), (x + .045, 0, .56), (x + .055, 0, .513)], 0, 12), .010, ROPE, 7, key_seed(seed, "h", x)) for x in (-.18, .18)]
    return res(b, [box_hull(-W / 2, W / 2, -.06, .06, 0, .515)], pivot="middle of the gate in the bulwark, on the deck", view=dict(small(.25, 55, .80, .50), az=-118), close=dict(at=(0, 0, .3), dist=1.0, az=-118, pitch=14), connections=[("gate", (0, 0, 0), (0, 0, -1))], notes=BP + "boards that shut the gate in the bulwark at sea: three planks on two iron straps, two rope handles, 0.71 m wide. Place at 'gate port' or 'gate starboard' (turn it by 180 degrees there).")
def trawl_board(seed):
    b = PBuf(); L, H, t = 1.45, .78, .055; s = lambda *k: key_seed(seed, *k); zt = -.95                                        # hangs on two chains; z = 0 is the hook
    for i in range(4): z = zt - H + H / 4 * (i + .5); beam(b, (-L / 2 + (.10 if i == 0 else 0), 0, z), (L / 2, 0, z), t, H / 4 - .004, OILED, s("p", i), **TM)
    sh = [(-L / 2 + .10, zt - H), (L / 2, zt - H)]; beam(b, (-L / 2 + .12, 0, zt - H - .014), (L / 2 + .01, 0, zt - H - .014), .10, .040, STEELW, s("sh"), **IK); tube(b, path(seed, [(-L / 2 + .14, 0, zt - H - .014), (-L / 2 + .03, 0, zt - H + .05), (-L / 2 - .008, 0, zt - H + .20)], 0, 10), .022, STEELW, 8, seed)
    for x in (-.52, -.05, .42):
        for e in (-1, 1): beam(b, (x, e * (t / 2 + .004), zt - H + .01), (x, e * (t / 2 + .004), zt - .02), .070, .008, STOVE, s("st", x, e), up=Y, **IK); nails(b, [(x + o, e * (t / 2 + .008), zt - H + H / 4 * (i + .5)) for i in range(4) for o in (-.02, .02)], Y * e, .009, s("n", x, e), STOVE)
    for x0, x1 in ((-.52, -.30), (.42, .20)):                                                    # two brackets that meet at the towing eye
        for z in (zt - .20, zt - .58): tube(b, path(seed, [(x0, -t / 2 - .010, z), ((x0 + x1) / 2, -.20, (z + zt - .39) / 2), (x1, -.30, zt - .39)], 0, 9), .015, STOVE, 8, s("br", x0, z))
        loop(b, (x1, -.325, zt - .39), .035, .012, X, STEELW, s("ey", x0), 18, 8)
    for x in (-.52, .42): loop(b, (x, 0, zt + .035), .045, .013, Y, STEELW, s("lp", x), 18, 8); beam(b, (x, 0, zt - .06), (x, 0, zt + .012), .064, .016, STOVE, s("lu", x), up=X, **IK); chain(b, [(x, 0, zt + .070), (0, 0, -.050)], .0085, s("ch", x))
    loop(b, (0, 0, -.034), .030, .011, X, STEELW, s("rg"), 18, 8)
    return res(b, [box_hull(-L / 2 - .02, L / 2, -.05, .05, zt - H - .04, zt)], pivot="hook from which it hangs (z = 0); the board is 0.95 to 1.77 m below it", view=dict(small(-1.1, 55, .82, .30), az=-118, ground=False), close=dict(at=(-.2, 0, -1.25), dist=1.6, az=-125, pitch=10), connections=[("hook", (0, 0, 0), (0, 0, 1))], notes=BP + "trawl board (otter board) that spreads the mouth of the net, 1.45 x 0.78 m, oiled planks bound with iron, worn steel shoe, two brackets with towing eyes, hangs on two chains. One at each 'trawl board' point of the gallows, brackets outboard; turned by about 16 degrees it lies along the hull (Blender: yaw -16 at starboard, 196 at port; Unreal: +16 and 164).")
def net_ball(b, r, seed, n=9):
    """Float of tarred canvas over cork, sewn from six gores, in a knotted net of diamond meshes that is gathered at both poles."""
    g = np.random.default_rng(seed); q = PBuf(); blob(q, (0, 0, 0), (r, r, r * .97), CANVAS, seed, 4, .012, 2.2); weather(q, .30, .55, .01, seed); b.merge(q)
    R = r + .0022; p = lambda la, lo: A([R * math.cos(la) * math.cos(lo), R * math.cos(la) * math.sin(lo), .97 * R * math.sin(la)]); top = 1.22; m = 4                         # m rows of meshes between the two rings
    for k in range(6): tube(b, A([p(la, k * np.pi / 3 + .2) * .9925 for la in np.linspace(-1.45, 1.45, 25)]), .0022, ROPE, 4, key_seed(seed, "seam", k))
    for s in (-1, 1): [tube(b, A([p(la, 2 * np.pi * (k + s * .5 * m * (la / top)) / n) for la in np.linspace(-top, top, 29)]), .0032, ROPE, 5, key_seed(seed, "nt", s, k)) for k in range(n)]
    for j in range(2 * m + 1):
        la = top * (j / m - 1)
        if 0 < j < 2 * m: [blob(b, p(la, 2 * np.pi * (k + .5 * (j % 2 if m % 2 == 0 else (j + 1) % 2)) / n) * 1.006, (.0068, .0068, .0056), ROPE, key_seed(seed, "kn", j, k), 1, .15, spin=False) for k in range(n)]
    for s in (-1, 1): loop(b, (0, 0, s * .97 * R * math.sin(top)), R * math.cos(top), .0062, Z, ROPE, key_seed(seed, "ring", s), 26, 7)
    h = .97 * R * math.sin(top); T = np.linspace(0, 1, 25); laid(b, A([(R * .30 * math.cos(math.pi * (1 - t)), .02 * math.sin(6 * t), h + .004 + .11 * math.sin(math.pi * t)) for t in T]), .0075, key_seed(seed, "ear"))
def net_heap(seed):
    b = PBuf(); g = np.random.default_rng(seed); o = g.uniform(0, 9, 6)
    def ht(x, y, k): r = np.hypot(x / .92, y / .62); return max(0., 1 - r ** 2.4) * (.30 - .05 * k) + (.030 + .012 * k) * math.sin(x * 9 + o[k] + 2 * math.sin(y * 7 + o[k + 1])) * math.sin(y * 11 + o[k + 2]) * max(0., 1 - r ** 4)
    core_h = lambda x, y: max(0., 1 - np.hypot(x / .74, y / .48) ** 2.2) * .185 + .020 * math.sin(x * 21 + o[4]) * math.sin(y * 25 + o[5])
    blob(b, (0, 0, .045), (.60, .37, .115), ROPE, seed, 4, .20, 3.2, spin=False); b.C[-1][:, 2] = .96; b.V[-1][:, 2] = np.maximum(b.V[-1][:, 2], .003)          # packed core, seen only as darkness between the cords
    net_on(b, lambda u, v: A([(u - .5) * 1.50, (v - .5) * 1.00, max(.004, .012 + core_h((u - .5) * 1.50, (v - .5) * 1.00))]), 40, 26, key_seed(seed, "in"), .0026)          # tight folds of netting on the core
    for k, (W, D, yaw, dx, dy) in enumerate(((2.05, 1.42, .1, 0, 0), (1.55, 1.25, .75, .12, -.04), (1.15, .95, -.5, -.18, .06))):
        R = rot("z", yaw)
        def fn(u, v, k=k, W=W, D=D, R=R, dx=dx, dy=dy):
            x, y = u - .5, v - .5; e = 1 + .10 * math.sin(4 * math.atan2(y, x) + o[k]); q = R @ A([x * W * e * .92 + .05 * math.sin(y * 9 + o[k]), y * D * e * .92 + .05 * math.sin(x * 8 + o[k + 1]), 0]); q = q + A([dx, dy, 0]); return A([q[0], q[1], max(.004 + .003 * k, .045 + ht(q[0], q[1], k % 3) + .018 * k + .028 * math.sin(q[0] * 17 + q[1] * 13 + o[k]))]) if np.hypot(q[0] / .92, q[1] / .62) < 1 else A([q[0], q[1], .006 + .004 * k + .022 * abs(math.sin(q[0] * 9 + q[1] * 7 + o[k]))])
        nu, nv = int(W / .052), int(D / .052); net_on(b, fn, nu - nu % 2, nv - nv % 2, key_seed(seed, "n", k), .0024, border=(lambda t: (t, 0.), lambda t: (t, 1.), lambda t: (0., t), lambda t: (1., t)) if k < 2 else None)
    f = lambda t: (1.00 * math.cos(t) * (1 + .07 * math.sin(3 * t + 1)), .70 * math.sin(t) * (1 + .08 * math.sin(4 * t)))
    T = np.linspace(-2.9, .9, 90); P = A([(*f(t), .030 + .10 * max(0, math.sin(t * 2.2 + .6)) ** 2) for t in T]); laid(b, P, .017, key_seed(seed, "hl")); m = [int(v) for v in np.linspace(5, 84, 10)]
    for i, j in enumerate(m): d = unit(P[j + 1] - P[j - 1]); cork(b, P[j] + Z * .034, d, .062, .135, key_seed(seed, "fl", i))
    for i, (x, y, r) in enumerate(((-.42, .18, .150), (.36, -.20, .125))): z = .035 + ht(x, y, 0) + r * .86; q = PBuf(); net_ball(q, r, key_seed(seed, "bl", i)); b.merge(q.xform(rot("x", (.5, -.7)[i]) @ rot("y", (.9, -.6)[i]), (x, y, z)))
    coil(b, (.86, .62, 0), .19, .016, 4, 2, key_seed(seed, "co"))
    return res(b, [[(x, y, z) for x, y, z in [(1.0 * math.cos(t), .70 * math.sin(t), 0) for t in np.arange(8) * np.pi / 4] + [(.62 * math.cos(t), .42 * math.sin(t), .34) for t in np.arange(8) * np.pi / 4]]], pivot="middle of the heap on the ground or deck", view=dict(small(.18, 50, .84, .62), az=-120), close=dict(at=(-.35, -.45, .20), dist=1.1, az=-118, pitch=24), notes="Trawl net thrown down in a heap, about 2.1 x 1.5 m and 0.4 m high: four layers of real netting with 10 cm meshes, head line with ten cork floats, two canvas floats in knotted nets, a coil of rope. For the deck of the trawler ('net on deck'), a quay or a yard. The net does not move.")

# ---------------------------------------------------------------- searchlight for boats
HR = .150                                                                                    # radius of the housing
def sl_post(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); lathe(b, [(0, 0), (.080, 0), (.080, .010), (.046, .018), (.030, .040), (.024, .085), (.036, .092), (.036, .112), (0, .112)], (0, 0, 0), Z, 26, BRASS, seed, closed=False); [bolt(b, (.062 * math.cos(a), .062 * math.sin(a), .0105), Z, .007, seed) for a in np.arange(4) * np.pi / 2 + .785]
    w = HR + .030; zc = .112 + HR + .060; P = path(seed, [(0, -w, zc), (0, -w, zc - .06), (0, -w * .86, .112 + .055), (0, -w * .42, .112 + .016), (0, 0, .112 + .010), (0, w * .42, .112 + .016), (0, w * .86, .112 + .055), (0, w, zc - .06), (0, w, zc)], 0, 40); sweep(b, P, np.repeat(X[None], 40, 0), nrm_rows(np.cross(np.gradient(P, axis=0), X)), .030, .010, BRASS, s("fk"), 8, 6., .4); [rnd(b, [(0, -.006), (.024, -.006), (.024, .006), (0, .006)], (0, e * w, zc), BRASS, s("e", e), 18, axis=Y) for e in (-1, 1)]
    rod(b, (-.02, .034, .101), (-.02, .085, .101), .006, BRASS, seed, 8); blob(b, (-.02, .092, .101), (.013,) * 3, OILED, seed, 1, 0.)
    return res(b, [box_hull(-.08, .08, -.08, .08, 0, .12), box_hull(-.02, .02, -w, w, .12, zc + .02)], pivot="middle of the foot on the roof or rail; the lamp turns about this axis", view=dict(small(.2, 60, .80, .30), az=-60), close=dict(at=(0, 0, .16), dist=.55, az=-55, pitch=14), connections=[("lamp axis", (0, 0, zc), (0, 0, 1))], notes="Swivel foot of the boat searchlight: brass flange with four screws, clamp, fork 0.36 m wide. Turns about Z; the lamp ORRA-1406_Searchlight_Head hangs on 'lamp axis'. Fits the roof of the trawler (point 'searchlight') or any flat surface of 16 cm.")
def sl_head(seed):
    b = PBuf(); R = HR; s = lambda *k: key_seed(seed, *k)
    lathe(b, [(0, -.205), (.030, -.203), (.040, -.190), (.075, -.180), (R * .80, -.135), (R * .96, -.075), (R, -.01), (R, .070), (R * 1.07, .072), (R * 1.09, .080), (R * 1.09, .098), (R * 1.05, .106), (R * .95, .106), (R * .95, .092), (R * .93, .060), (R * .82, .004), (R * .56, -.055), (R * .22, -.082), (0, -.086)], (0, 0, 0), X, 40, BRASS, seed, closed=False, grime=.35)
    lathe(b, [(0, .094), (R * .955, .094), (R * .93, .101), (R * .60, .119), (0, .128)], (0, 0, 0), X, 36, GLASS, s("g"), closed=False); lathe(b, [(0, -.080), (.018, -.080), (.018, -.045), (0, -.045)], (0, 0, 0), X, 14, STOVE, s("so"), closed=False); lathe(b, [(0, -.046), (.016, -.044), (.026, -.022), (.024, .004), (.012, .018), (0, .020)], (0, 0, 0), X, 16, GLOW, s("b"), closed=False)
    for a in np.arange(6) * np.pi / 3 + .3: c = A([.089, R * 1.075 * math.cos(a), R * 1.075 * math.sin(a)]); bolt(b, c, A([0, math.cos(a), math.sin(a)]), .006, seed)
    [rod(b, (0, e * (R - .004), 0), (0, e * (R + .040), 0), .010, STEELW, seed, 12) for e in (-1, 1)]; [rnd(b, [(0, 0), (.022, 0), (.026, .012), (.018, .026), (0, .028)], (0, e * (R + .036), 0), OILED, s("k", e), 14, axis=Y * e) for e in (-1, 1)]
    for k, x in enumerate((-.055, -.030, -.005)): lathe(b, [(R * (.985 if x > -.02 else .955 if x < -.05 else .975), x - .004), (R * 1.025, x - .004), (R * 1.025, x + .004), (R * (.985 if x > -.02 else .955 if x < -.05 else .975), x + .004)], (0, 0, 0), X, 40, BRASS, s("rb", k)) if k != 1 else None
    tube(b, path(seed, [(-.10, 0, R * .88), (-.105, 0, R + .045), (.03, 0, R + .060), (.045, 0, R * 1.0)], 0, 18), .008, BRASS, 9, s("h")); lathe(b, [(0, 0), (.026, 0), (.026, .010), (.015, .014), (.015, .030), (.034, .034), (.024, .046), (0, .050)], (-.035, 0, R - .004), Z, 16, BRASS, s("v"), closed=False)
    return res(b, [[(x, r * math.cos(a), r * math.sin(a)) for x, r in ((-.20, .07), (-.06, R), (.11, R * 1.09)) for a in np.arange(8) * np.pi / 4]], pivot="tilting axis of the lamp; the light shines towards +X", view=dict(small(0, 65, .80, .22), az=-40, ground=False), close=dict(at=(.05, 0, 0), dist=.55, az=-38, pitch=10), connections=[("fork", (0, 0, 0), (0, 0, -1))], notes="Lamp of the boat searchlight, 33 cm across, brass housing with a hollow reflector, domed glass, bulb in the glow slot. Put it on 'lamp axis' of ORRA-1406_Searchlight_Swivel; tilt it about local Y, turn it together with the fork.")
ROWS = [(1406, "Trawler14m_GreenHull", trawler), (1406, "Trawler14m_WheelhouseDoor", door_leaf), (1406, "Trawler14m_HatchCover", hatch_cover), (1406, "Trawler14m_GateBoards", gate_boards), (1406, "Trawler14m_TrawlBoard", trawl_board), (91, "TrawlNet_HeapWithFloats", net_heap), (1406, "Searchlight_Swivel", sl_post), (1406, "Searchlight_Head", sl_head)]
