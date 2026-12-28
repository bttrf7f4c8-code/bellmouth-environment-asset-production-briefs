"""Batch_076: far landmarks, bridges, trees, hills, terraces, greenhouses, smoke."""
from ft_harbour import *
HP = [(2.05, 0), (2.36, 1.6), (2.46, 3.4), (2.20, 5.2), (1.55, 7.05), (.58, 8.8)]          # line of the horns, as on the near tower (Batch_070)
def horns(q, z, k=1., row="verd", n=12):
    """Two curved horns, eight-sided, sharp at the tip; k = scale."""
    u = np.linspace(0, 1, n + 1); P = np.array(HP); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; L /= L[-1]; X, Zz = np.interp(u, L, P[:, 0]), np.interp(u, L, P[:, 1]); X = np.convolve(np.r_[X[0], X, X[-1]], [.25, .5, .25], "valid"); X[-1] = .58; w = np.interp(u, [0, .06, .30, .60, .85, 1], [.72, .76, .72, .50, .21, .02]); a = np.linspace(0, 2 * math.pi, 9)
    for s in (-1, 1):
        R = [[V(s * X[i] + w[i] / 2 * math.cos(t), .58 * w[i] * math.sin(t), Zz[i]) * k + V(0, 0, z) for t in a] for i in range(n + 1)]
        for i in range(n):
            for j in range(8): q.quad([R[i][j], R[i][j + 1], R[i + 1][j + 1], R[i + 1][j]], row, j * .3, j * .3 + .3, 0, 1, .35 + .3 * i / n)
def bell(q, z, r, h, row="copper"):
    P = [(1., 0), (.80, .18), (.62, .45), (.55, .75), (.30, 1.)]; [q.cone((0, 0, z + a[1] * h), a[0] * r, c[0] * r, (c[1] - a[1]) * h, row, 10, .7, top=False) for a, c in zip(P[:-1], P[1:])]
def clock_tower(seed):
    """Horned clock tower, 35 m."""
    b, q = Buf(), Quads(); B_, T_ = 4.05, 3.6; side = lambda r: (((-r, -r), (r, -r)), ((r, -r), (r, r)), ((r, r), (-r, r)), ((-r, r), (-r, -r)))
    [wallq(q, *P, -5., .85, .3, i) for i, P in enumerate(side(B_))]; q.box(-B_ - .08, B_ + .08, -B_ - .08, B_ + .08, .85, 1.05, "p_lime", .7, bottom=True); [wallq(q, *P, 1.05, 19.8, .5, i) for i, P in enumerate(side(T_))]; q.box(-T_ - .12, T_ + .12, -T_ - .12, T_ + .12, 5.7, 5.95, "p_lime", .7, bottom=True); q.box(-T_ - .15, T_ + .15, -T_ - .15, T_ + .15, 19.8, 20.2, "p_lime", .75, bottom=True); [wallq(q, *P, 20.2, 24.7, .6, i) for i, P in enumerate(side(T_ + .05))]; q.box(-T_ - .45, T_ + .45, -T_ - .45, T_ + .45, 24.7, 25.4, "p_lime", .8, bottom=True); q.box(-T_ + .5, T_ - .5, -T_ + .5, T_ - .5, 25.4, 25.9, "p_lime", .6)
    for k in range(4):
        q.at((0, 0, 0), 90 * k); [q.quad([(-.28, -T_ - .03, z), (.28, -T_ - .03, z), (.28, -T_ - .03, z + 1.6), (-.28, -T_ - .03, z + 1.6)], "iron", 0, 1, 0, 1, .1) for z in (8., 12.4, 16.8)]; o = q.o.copy(); q.at(q.w((0, -T_ - .09, 22.5)), 90 * k); dial(q, 1.42)
    q.at((0, 0, 0)); q.quad([(-1.05, -T_ - .03, .2), (1.05, -T_ - .03, .2), (1.05, -T_ - .03, 3.), (-1.05, -T_ - .03, 3.)], "green", 0, 2, 0, 1, .2); horns(q, 25.9); q.beam((-2.2, 0, 29.9), (2.2, 0, 29.9), .32, "iron", .4); bell(q, 27.9, .85, 1.7); q.out(b)
    return out(b, None, [], "Horned clock tower, 34.7 m to the tips. Far view of ClockTower_* (1280) with the same proportions, so that both can stand for the same tower.", 120, dict(az=-62, pitch=4, fill=1.12), pivot="centre of the tower at the sill of the gate (z = 0); foot at -5 m, gate to -Y")
def headland_bell(seed):
    """Bell between two horns on a stone drum, on a small grassy head."""
    b, q = Buf(), Quads(); q.cone((0, 0, -2.), 3.75, 3.55, 6.1, "p_lime", 16, .5); q.cone((0, 0, 4.1), 3.8, 3.7, .4, "p_lime", 16, .75); q.quad([(-.6, -3.72, 0), (.6, -3.72, 0), (.6, -3.62, 2.2), (-.6, -3.62, 2.2)], "green", 0, 1, 0, 1, .2); horns(q, 4.5, 1.14); q.beam((-2.7, 0, 9.6), (2.7, 0, 9.6), .36, "timber", .4); bell(q, 7.4, .62, 1.6, "verd")
    X, Y = np.meshgrid(np.linspace(-20, 20, 15), np.linspace(-18, 18, 13), indexing="ij"); r = np.hypot(X / 20, Y / 18); Z = .02 - 7. * sstep(.30, 1.05, r) + .5 * fbm3(np.c_[X.ravel() * .15, Y.ravel() * .15, 0 * X.ravel()], 47, 3).reshape(X.shape) * sstep(.25, .6, r); ground(b, X, Y, Z); q.out(b)
    return out(b, None, [], "Headland bell between two horns on a stone drum, on a grassy head of 40 x 36 m whose rim lies 7 m down. Far view of HeadlandBell_* (1096).", 100, dict(az=-64, pitch=6), pivot="centre of the drum at its door sill (z = 0); door to -Y")

def arch_face(q, x0, x1, zs, rise, top, y, front, n=10, row="p_lime", tint=.5):
    """Wall over one arch between x0 and x1, from the arch line up to the height top, in level courses of about 1.1 m."""
    xm, h = (x0 + x1) / 2, (x1 - x0) / 2; m = max(1, round((top - zs) / 1.1)); Zc = np.linspace(zs, top, m + 1); a = list(np.linspace(0, math.pi, n + 1))
    for z in Zc[1:-1]:          # the line gets a point where it crosses a course
        if z < zs + rise - 1e-6: t = math.asin((z - zs) / rise); a += [t, math.pi - t]
    a = np.array(sorted(a)); a = a[np.r_[True, np.diff(a) > 1e-4]]; P = [(xm - h * math.cos(t), zs + rise * math.sin(t)) for t in a]
    for k, (z0, z1) in enumerate(zip(Zc[:-1], Zc[1:])):
        o = k * 5.7
        for (xa, za), (xb, zb) in zip(P[:-1], P[1:]):
            za, zb = max(za, z0), max(zb, z0)
            if min(za, zb) > z1 - 1e-6: continue
            f = lambda z: (min(z, z1) - z0) / (z1 - z0); A_ = [(xa, y, min(za, z1)), (xb, y, min(zb, z1)), (xb, y, z1), (xa, y, z1)]; u, v = xa - x0 + o, xb - x0 + o
            if za > z1 - 1e-6: q.gable_tri(A_[1], A_[2], A_[0], row, u, v, (f(zb), 1, 1), front, tint)
            elif zb > z1 - 1e-6: q.gable_tri(A_[0], A_[1], A_[3], row, v, u, (f(za), 1, 1), front, tint)
            else: q.quad(A_ if front else [A_[1], A_[0], A_[3], A_[2]], row, u if front else v, v if front else u, 0, 1, tint, vs=(f(za), f(zb), 1, 1) if front else (f(zb), f(za), 1, 1))
    return P
def arches(q, spans, zs, rise, top, y0, y1, foot, tint=.5):
    for x0, x1 in spans: P = arch_face(q, x0, x1, zs, rise, top, y0, True, tint=tint); arch_face(q, x0, x1, zs, rise, top, y1, False, tint=tint); [q.quad([(xa, y1, za), (xa, y0, za), (xb, y0, zb), (xb, y1, zb)][::-1], "p_lime", 0, y1 - y0, 0, 1, .2, .7) for (xa, za), (xb, zb) in zip(P[:-1], P[1:])]
    X = [spans[0][0] - 1.6] + [v for s in spans for v in s] + [spans[-1][1] + 1.6]
    for a, c in zip(X[::2], X[1::2]):
        [wallq(q, *P, foot, top if P[0][0] != P[1][0] else (zs if a > X[0] and c < X[-1] else top), tint, int(a * 7)) for P in (((a, y0), (c, y0)), ((c, y0), (c, y1)), ((c, y1), (a, y1)), ((a, y1), (a, y0)))]
def stone_bridge(seed):
    """Stone bridge of five arches, 66 m."""
    b, q = Buf(), Quads(); sp = [(-30.8 + 12.4 * i, -30.8 + 12.4 * i + 10.2) for i in range(5)]; sp = [(a + .7, c + .7) for a, c in sp]; Y = 3.4; arches(q, sp, -4.6, 3.4, -.0, -Y, Y, -10.); X0, X1 = sp[0][0] - 1.6, sp[-1][1] + 1.6
    for (a, c), (d, e) in zip(sp[:-1], sp[1:]):          # cutwaters on both sides
        xm = (c + d) / 2
        for s in (-1, 1): p = [(c, s * Y), (xm, s * (Y + 1.7)), (d, s * Y)]; p = p if s < 0 else p[::-1]; [wallq(q, u, v, -10., -2.6, .4, int(xm)) for u, v in zip(p[:-1], p[1:])]; q.tri((*p[0], -2.6), (*p[1], -2.6), (xm, s * Y, -.9), "p_lime", 0, 2, 1, .7); q.tri((*p[1], -2.6), (*p[2], -2.6), (xm, s * Y, -.9), "p_lime", 0, 2, 1, .7)
    pave(q, X0, X1, -Y + .5, Y - .5, .02, .4); [q.box(X0, X1, min(s * Y, s * (Y - .5)), max(s * Y, s * (Y - .5)), 0, 1.05, "p_lime", .65) for s in (-1, 1)]; [q.box(x - .45, x + .45, s * Y - .5, s * Y + .3, -.1, 1.45, "p_lime", .75, bottom=True) for x in (X0 + .6, 0, X1 - .6) for s in (-1, 1)]; q.out(b)
    return out(b, None, [("road start", (X0, 0, 0), (-1, 0, 0)), ("road end", (X1, 0, 0), (1, 0, 0))], "Stone bridge of five arches, 65 m, for a river mouth or a valley. Far view of StoneBridge_* (1116).", 100, dict(az=-62, pitch=8, ground=False, fill=1.02), pivot="middle of the bridge at road level (z = 0); foot of the piers at -10 m")
def iron_bridge(seed):
    """Iron arch between two stone towers, 58 m."""
    b, q = Buf(), Quads(); Xt = 12.; Y = 3.2
    for s in (-1, 1):
        a, c = sorted((s * Xt, s * (Xt + 5.6))); q.at((0, 0, 0)); y = 4.6; [wallq(q, *P, -12.4, 0, .4, 3 + i) for i, P in enumerate((((a, -y), (c, -y)), ((c, -y), (c, y)), ((c, y), (a, y)), ((a, y), (a, -y))))]
        for y0, y1 in ((-y, -2.5), (2.5, y)): [wallq(q, *P, 0, 6.8, .5, 5 + i) for i, P in enumerate((((a, y0), (c, y0)), ((c, y0), (c, y1)), ((c, y1), (a, y1)), ((a, y1), (a, y0))))]
        for x, f in ((a, False), (c, True)):          # wall above the road, round arch
            P = [(-2.5 * math.cos(t), 4.3 + 2.2 * math.sin(t)) for t in np.linspace(0, math.pi, 9)]; [q.quad([(x, ya, za), (x, yb, zb), (x, yb, 6.8), (x, ya, 6.8)] if f else [(x, yb, zb), (x, ya, za), (x, ya, 6.8), (x, yb, 6.8)], "p_lime", ya + 5, yb + 5, 0, 1, .5) for (ya, za), (yb, zb) in zip(P[:-1], P[1:])]
        P = [(-2.5 * math.cos(t), 4.3 + 2.2 * math.sin(t)) for t in np.linspace(0, math.pi, 9)]; [q.quad([(a, ya, za), (c, ya, za), (c, yb, zb), (a, yb, zb)], "p_lime", 0, 5, 0, 1, .2) for (ya, za), (yb, zb) in zip(P[:-1], P[1:])]
        [wallq(q, *P, 6.8, 10.9, .55, 9 + i) for i, P in enumerate((((a, -y), (c, -y)), ((c, -y), (c, y)), ((c, y), (a, y)), ((a, y), (a, -y))))]; q.box(a - .25, c + .25, -y - .25, y + .25, 10.9, 11.6, "p_lime", .75, bottom=True); [q.quad([((a + c) / 2 - .4, t * (y + .03), 8), ((a + c) / 2 + .4, t * (y + .03), 8), ((a + c) / 2 + .4, t * (y + .03), 9.5), ((a + c) / 2 - .4, t * (y + .03), 9.5)][::-t], "iron", 0, 1) for t in (-1, 1)]
        x0, x1 = (c, c + 11.4) if s > 0 else (a - 11.4, a); xa, xb = x0 + 1.7, x1 - 1.7; P_ = arch_face(q, xa, xb, -5.6, 4., 0., -3.6, True); arch_face(q, xa, xb, -5.6, 4., 0., 3.6, False); [q.quad([(u, -3.6, za), (u, 3.6, za), (v, 3.6, zb), (v, -3.6, zb)], "p_lime", 0, 7, 0, 1, .2) for (u, za), (v, zb) in zip(P_[:-1], P_[1:])]
        for u, v in ((x0, xa), (xb, x1)): [wallq(q, *P, -12.4, z1, .4, int(u * 3) + 77) for P, z1 in ((((u, -3.6), (v, -3.6)), 0.), (((v, 3.6), (u, 3.6)), 0.), (((v, -3.6), (v, 3.6)), -5.6 if v == xa else 0.), (((u, 3.6), (u, -3.6)), -5.6 if u == xb else 0.))]
        pave(q, x0, x1, -3.1, 3.1, .02, .4); pave(q, a, c, -2.5, 2.5, .02, .4); [q.box(x0, x1, min(t * 3.6, t * 3.1), max(t * 3.6, t * 3.1), 0, 1.05, "p_lime", .6) for t in (-1, 1)]
    q.box(-Xt, Xt, -Y, Y, -.75, 0, "iron", .5, bottom=True); pave(q, -Xt, Xt, -2.4, 2.4, .03, .3); za = lambda x: -9.6 + 8.2 * (1 - (x / Xt) ** 2); X = np.linspace(-Xt, Xt, 13)
    for y in (-2.7, 0., 2.7):
        [q.beam((u, y, za(u)), (v, y, za(v)), .42, "green", .4, .62) for u, v in zip(X[:-1], X[1:])]
        for i, (u, v) in enumerate(zip(X[:-1], X[1:])):
            q.beam((u, y, za(u)), (u, y, -.7), .16, "green", .4)
            if za(u) < -1.6 or za(v) < -1.6: k, m = (u, v) if u < 0 else (v, u); q.beam((k, y, -.75), (m, y, za(m)), .11, "green", .3)
    for y in (-Y, Y): q.beam((-Xt, y, 1.15), (Xt, y, 1.15), .10, "green", .5); q.beam((-Xt, y, .15), (Xt, y, .15), .08, "green", .5); [q.beam((x, y, 0), (x, y, 1.2), .08, "green", .4) for x in np.linspace(-Xt + .5, Xt - .5, 17)]; [(q.beam((x, y, 0), (x, y, 3.9), .12, "green", .4), q.box(x - .18, x + .18, y - .18, y + .18, 3.9, 4.4, "iron", .3, bottom=True), q.glow([(x - .15, y - .2, 3.95), (x + .15, y - .2, 3.95), (x + .15, y - .2, 4.3), (x - .15, y - .2, 4.3)])) for x in (-7, 0, 7)]
    q.out(b); return out(b, None, [("road start", (-Xt - 17., 0, 0), (-1, 0, 0)), ("road end", (Xt + 17., 0, 0), (1, 0, 0))], "Iron arch of 24 m between two gate towers, 58 m with the land arches. Far view of ArchBridge_* (1116).", 100, dict(az=-60, pitch=6, ground=False), pivot="middle of the arch at road level (z = 0); foundations at -12.4 m")
def pipe_bridge(seed):
    """Suspension bridge with the water main, 48 m span, 80 m over all."""
    b, q = Buf(), Quads(); S_ = 24.; top = 9.2; cab = lambda x: 1.5 + (top - 1.5) * (x / S_) ** 2
    for s in (-1, 1):
        for y in (-2.45, 2.45): [wallq(q, *P, -7., top, .5, i) for i, P in enumerate((((s * S_ - .8, y - .6), (s * S_ + .8, y - .6)), ((s * S_ + .8, y - .6), (s * S_ + .8, y + .6)), ((s * S_ + .8, y + .6), (s * S_ - .8, y + .6)), ((s * S_ - .8, y + .6), (s * S_ - .8, y - .6))))]; q.box(s * S_ - .95, s * S_ + .95, y - .75, y + .75, top, top + .5, "green", .5, bottom=True)
        for z in (3.4, 7.4): q.beam((s * S_, -1.9, z), (s * S_, 1.9, z), .3, "green", .5)
        q.beam((s * S_, -1.9, 3.4), (s * S_, 1.9, 7.4), .16, "green", .4); q.beam((s * S_, 1.9, 3.4), (s * S_, -1.9, 7.4), .16, "green", .4); c = s * (S_ + 16); q.box(c - 1.6, c + 1.6, -3.4, 3.4, -3, .9, "p_lime", .5)
        for y in (-2.0, 2.0): q.beam((s * S_, y, top + .2), (c, y, .8), .11, "iron", .3)
        for x in (S_ + 5.4, S_ + 10.8): [q.beam((s * x, y, -7), (s * x, y * .8, -.35), .26, "timber", .4) for y in (-1.5, 1.5)]; q.beam((s * x, -1.4, -5), (s * x, 1.3, -.6), .15, "timber", .4)
    X = np.linspace(-S_, S_, 17)
    for y in (-2.0, 2.0): [q.beam((u, y, cab(u)), (v, y, cab(v)), .12, "iron", .3) for u, v in zip(X[:-1], X[1:])]; [q.beam((u, y, .1), (u, y, cab(u)), .05, "iron", .3) for u in X[1:-1]]
    L = S_ + 14.4; q.box(-L, L, -1.1, 1.1, -.25, 0, "timber", .6, bottom=True); q.box(-L, L, -1.25, -1.1, -.5, .05, "iron", .5, bottom=True); q.box(-L, L, 1.1, 1.25, -.5, .05, "iron", .5, bottom=True); a = np.linspace(0, 2 * math.pi, 9)
    for u, v in zip(a[:-1], a[1:]): f = lambda t, x: (x, 1.75 + .42 * math.cos(t), .28 + .42 * math.sin(t)); q.quad([f(u, L), f(v, L), f(v, -L), f(u, -L)][::-1], "green", 0, 9, 0, 1, .7)
    for x in np.arange(-36, 37, 8.): q.at((x, 1.75, .28), 90); [q.quad([(.53 * math.cos(v), y, .53 * math.sin(v)), (.53 * math.cos(u), y, .53 * math.sin(u)), (.42 * math.cos(u), y, .42 * math.sin(u)), (.42 * math.cos(v), y, .42 * math.sin(v))][::t], "green", 0, 1, 0, 1, .3) for y, t in ((-.08, -1), (.08, 1)) for u, v in zip(a[:-1], a[1:])]; [q.quad([(.53 * math.cos(u), .08, .53 * math.sin(u)), (.53 * math.cos(v), .08, .53 * math.sin(v)), (.53 * math.cos(v), -.08, .53 * math.sin(v)), (.53 * math.cos(u), -.08, .53 * math.sin(u))], "green", 0, 1, 0, 1, .4) for u, v in zip(a[:-1], a[1:])]
    q.at((0, 0, 0)); [(q.beam((-L, y, 1.05), (L, y, 1.05), .06, "iron", .3), [q.beam((x, y, 0), (x, y, 1.05), .06, "iron", .3) for x in np.arange(-L + .4, L, 3.2)]) for y in (-1.15, 1.15)]; q.out(b)
    return out(b, None, [("bank start", (-S_ - 14.4, 0, 0), (-1, 0, 0)), ("bank end", (S_ + 14.4, 0, 0), (1, 0, 0))], "Suspension bridge with the water main: span 48 m, 83 m over all. Far view of PipeBridge_Long_* (1117).", 100, dict(az=-62, pitch=6, ground=False, fill=1.05), pivot="middle of the span at board level (z = 0); feet at -7 m")

# ---------------------------------------------------------------- green
def grove(seed):
    """Group of broad trees, 42 x 26 m."""
    b, g = Buf(), np.random.default_rng(seed); P = []
    while len(P) < 19:
        x, y = g.uniform(-20, 20), g.uniform(-12, 12)
        if (x / 21) ** 2 + (y / 13) ** 2 < 1 and all(math.hypot(x - u, y - v) > 4.6 for u, v in P): P.append((x, y))
    for i, (x, y) in enumerate(P): h = 7.5 + 4.5 * g.random() - .08 * math.hypot(x, y * 1.4); tree(b, (x, y, 0), h, h * (.40 + .08 * g.random()), key_seed(seed, i), tone=.35 + .3 * g.random())
    for i in range(16): a = i * .393; blob(b, (20.5 * math.cos(a) * g.uniform(.85, 1.05), 12.8 * math.sin(a) * g.uniform(.85, 1.05), .4), (1.6, 1.4, 1.1), LEAF, key_seed(seed, "s", i), 1, .35, 1.8, grime=.4)
    return out(b, None, [], "Group of nineteen broad trees with scrub at the edge, 42 x 26 m.", 80, dict(az=-66, pitch=10), pivot="middle of the group on the ground (z = 0); trunks go down to -0.6 m")
def cypresses(seed):
    """Row of tall narrow trees along a lane, 48 m."""
    b, g = Buf(), np.random.default_rng(seed)
    for i in range(11): h = 10.5 + 3.2 * g.random(); tree(b, (-23.5 + 4.7 * i + g.normal() * .3, g.normal() * .25, 0), h, 1.35 + .35 * g.random(), key_seed(seed, i), "cypress" if i % 4 else "poplar", tone=.32 + .2 * g.random())
    return out(b, None, [], "Row of eleven tall narrow trees, 48 m, 11 to 14 m high: for lanes on the slope and the rim of the airfield.", 80, dict(az=-66, pitch=6), pivot="middle of the row on the ground (z = 0)")
def _hill(b, W, D, hf, nx, ny, skirt=8., tint=.5):
    X, Y = np.meshgrid(np.linspace(-W / 2, W / 2, nx), np.linspace(0, D, ny), indexing="ij"); Z = hf(X, Y); ground(b, X, Y, Z, tint=tint); return X, Y, Z
def hill_wood(seed):
    """Wooded hill, 300 x 130 m, 52 m high."""
    b, g = Buf(), np.random.default_rng(seed); W, D = 300., 130.; n = lambda X, Y, f, sd, o=3: fbm3(np.c_[X.ravel() * f, Y.ravel() * f, 0 * X.ravel() + 1.7], sd, o).reshape(X.shape)
    def hf(X, Y): e = sstep(1., .55, np.abs(X) / (W / 2)); r = np.sin(np.clip(Y / D, 0, 1) * math.pi) ** .75; return (50 + 16 * n(X, 0 * Y, .012, 61) + 9 * np.exp(-((X - 60) / 34) ** 2)) * e * r + 3.5 * n(X, Y, .035, 62) * r * e - 3. * (1 - e * r)
    _hill(b, W, D, hf, 46, 22)
    f1 = lambda x, y: float(hf(np.array([[x]]), np.array([[y]]))[0, 0]); T, E = [], []; st = 7.6
    for gx in np.arange(-W / 2 + 6, W / 2 - 5, st):
        for gy in np.arange(9, D * .84, st):
            x, y = gx + g.uniform(-2.8, 2.8), gy + g.uniform(-2.8, 2.8); z = f1(x, y); c = float(n(np.array([[x]]), np.array([[y]]), .020, 63)[0, 0]) + .10
            if z < 1.: continue
            r = 4.7 + 2.5 * g.random() ** 1.5
            if c > -.05: T.append((x, y, z, r, 8.5 + 5. * g.random(), c))
            elif c > -.22 and g.random() < .30: E.append((x, y, z, r * .75))
    for i, (x, y, z, r, h, c) in enumerate(T):          # single crowns side by side; the outer ones stand on trunks, the inner ones show only their tops
        if c < .0 or y < 18: tree(b, (x, y, z), h * 1.05, r * 1.02, key_seed(seed, 900 + i), tone=.30 + .34 * g.random())
        else: wood_crown(b, (x, y, z), h, r, key_seed(seed, 900 + i), .24 + .40 * g.random())
    for i, (x, y, z, r) in enumerate(E): tree(b, (x, y, z), 2.1 * r, r * .9, key_seed(seed, i), tone=.4 + .3 * g.random())
    return out(b, None, [], "Wooded hill behind the town, 300 x 130 m, about 55 m high, closed wood with clearings and single trees, open at the back.", 300, dict(az=-84, pitch=10), pivot="middle of the front foot at ground level (z = 0); the hill rises towards +Y, its rim goes down to -3 m", grid=40.)
def hill_fields(seed):
    """Hill with fields, hedges, a lane and two farms, 280 x 150 m."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); W, D = 280., 150.; n = lambda X, Y, f, sd, o=3: fbm3(np.c_[X.ravel() * f, Y.ravel() * f, 0 * X.ravel() + 4.1], sd, o).reshape(X.shape)
    def hf(X, Y): e = sstep(1., .5, np.abs(X) / (W / 2)); r = sstep(0, .95, Y / D) * sstep(1.12, .90, Y / D * 1.0); return (40 + 12 * n(X, 0 * Y, .011, 71)) * e * r + 1.6 * n(X, Y, .03, 72) * e - 3. * (1 - e) - 1.2 * (Y < 1)
    h1 = lambda x, y: float(hf(np.array([[float(x)]]), np.array([[float(y)]]))[0, 0]); _hill(b, W, D, hf, 48, 26)
    def patch(x0, x1, y0, y1, row, tint):          # field laid on the slope
        m, k = 8, 5; X, Y = np.linspace(x0, x1, m + 1), np.linspace(y0, y1, k + 1); sh = lambda x, y: (x + .22 * (y - y0), y)
        for i in range(m):
            for j in range(k): P = [sh(X[a], Y[c]) for a, c in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))]; q.quad([(*p, h1(*p) + .28) for p in P], row, 0, 3, 0, 1, tint + .08 * ((i + j) % 2))
    F = [(-84, -44, 22, 48, "leaf", .55), (-38, 6, 18, 44, "straw", .35), (12, 58, 20, 50, "soil", .6), (64, 96, 26, 52, "leaf", .3), (-72, -30, 56, 84, "stubble", .5), (-22, 26, 52, 82, "vine", .6), (34, 70, 60, 88, "leaf", .45), (-50, -6, 92, 116, "soil", .45), (4, 48, 92, 118, "straw", .6)]; [patch(*f) for f in F]
    for i, (x0, x1, y0, y1, *_) in enumerate(F):
        for t in np.arange(0, 1.001, 1 / 9): x = x0 + (x1 - x0) * t; y = y1 + 2.2; xx = x + .22 * (y - y0); r = 1.3 + .8 * g.random(); blob(b, (xx, y, h1(xx, y) + r * .5), (r * 1.6, r * .9, r), LEAF, key_seed(seed, i, round(t * 9)), 1, .3, 1.7, grime=.4); b.C[-1][:, :2] = 0
    for i, (x, y, a) in enumerate(((-20, 12, 6), (52, 54, -8))): z = h1(x, y); house(q, (x, y, z + .2), a, 4, 7.5, 2, "lime", "clay" if i else "slate", seed + i, drop=4., chim=1, lit=.3, bal=0, awn=0, pitch=.5); q.at((0, 0, 0))
    q.out(b); [tree(b, (x, y, h1(x, y) - .2), h, r, key_seed(seed, x), k) for x, y, h, r, k in ((-32, 13, 9, 3.4, "round"), (-9, 14, 12, 1.4, "cypress"), (-5, 13, 11, 1.3, "cypress"), (44, 55, 9, 3.2, "round"), (63, 56, 12, 1.4, "cypress"), (-62, 88, 9, 3.6, "round"), (30, 90, 8, 3., "round"), (90, 22, 9, 3.4, "round"), (-92, 34, 8, 3., "round"))]
    return out(b, None, [], "Farm land behind the coast: nine fields, hedges, two farmhouses on a slope of 280 x 150 m that climbs about 40 m.", 250, dict(az=-84, pitch=14), pivot="middle of the front foot at ground level (z = 0); the hill rises towards +Y", grid=40.)
def terraces(seed):
    """Garden terraces with dry stone walls, 64 x 45 m."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); W, n, d, h = 64., 9, 5., 1.7
    for t in range(n):
        y, z = t * d, t * h; wallq(q, (0, y), (W, y), z - (h if t else 3.), z, .4, seed + t); q.quad([(0, y, z), (W, y, z), (W, y + d, z), (0, y + d, z)], "soil", 0, 3, 0, 1, .4 + .1 * (t % 3)); wallq(q, (0, y + d), (0, y), -3., z, .3, seed + 30); wallq(q, (W, y), (W, y + d), -3., z, .3, seed + 60); k = t % 3
        x = 1.
        while x < W - 6:
            L = min(W - 1 - x, g.uniform(7, 15)); r = int(g.integers(4))
            if r < 3: [q.box(x, x + L, y + .8 + 1.25 * i, y + 1.3 + 1.25 * i, z, z + (.45, .95, 1.5)[r], ("vine", "leaf", "vine")[r], .3 + .2 * r + .1 * i, .2) for i in range(3)]
            x += L + 1.2
    wallq(q, (W, n * d), (0, n * d), -3., (n - 1) * h, .3, 9); q.out(b); [tree(b, (x, t * d + 2.6, t * h), hh, r, key_seed(seed, x, t), kd) for x, t, hh, r, kd in ((5, 2, 5, 2., "round"), (58, 4, 5.5, 2.1, "round"), (24, 6, 5, 2., "round"), (44, 1, 4.6, 1.8, "round"), (62, 8, 10, 1.3, "cypress"))]
    return out(b, (W, 45., 0), [("start", (0, 0, 0), (-1, 0, 0)), ("end", (W, 0, 0), (1, 0, 0))], "Nine garden terraces with walls, beds, vines and a few fruit trees, 64 x 45 m, climbing 14 m. Copies follow each other every 64 m.", 120, dict(az=-66, pitch=16), pivot="front corner of the lowest terrace (z = 0); wall goes down to -3 m, the slope climbs towards +Y")
def glasshouses(seed):
    """Three long glasshouses side by side, 30 x 24 m."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); q.box(-15.6, 15.6, -1, 25, -2.5, -.01, "p_lime", .4, .7)
    for i in range(3):
        y0, w = 8.2 * i, 6.6; x0, x1 = -14., 14.; q.box(x0, x1, y0, y0 + w, -.01, .8, "p_lime", .6); O = [(y0, .8), (y0, 2.5), (y0 + w / 2, 4.5), (y0 + w, 2.5), (y0 + w, .8)]
        for (ya, za), (yb, zb) in zip(O[:-1], O[1:]): q.quad([(x0, ya, za), (x1, ya, za), (x1, yb, zb), (x0, yb, zb)], "glass", 3 * i, 3 * i + 28, 0, 1, .7 if za < zb else .3)
        for x, s in ((x0, -1), (x1, 1)): P = [(x, y0, .8), (x, y0 + w, .8), (x, y0 + w, 2.5), (x, y0, 2.5)]; q.quad(P if s > 0 else [P[1], P[0], P[3], P[2]], "glass", 0, w); T = ((x, y0, 2.5), (x, y0 + w, 2.5), (x, y0 + w / 2, 4.5)); q.tri(*(T if s > 0 else (T[1], T[0], T[2])), "glass", 0, w, w / 2)
        q.beam((x0, y0 + w / 2, 4.55), (x1, y0 + w / 2, 4.55), .22, "green", .5); [q.beam((x0, y, 2.5), (x1, y, 2.5), .16, "green", .4) for y in (y0, y0 + w)]; q.box(x0 - .06, x0 + .02, y0 + w / 2 - .6, y0 + w / 2 + .6, 0, 2.2, "green", .3)
    q.at((0, 0, 0)); q.out(b)
    return out(b, None, [], "Three glasshouses of 28 x 6.6 m on one base, green bars, stone footings. Far view of the greenhouses 0216 and 1216.", 90, dict(az=-60, pitch=16), pivot="middle of the front edge at ground level (z = 0)")
def _smoke(H, seed, note):
    """Two upright cards that cross at the source, 14 degrees to both sides of +X, so that it reads as one plume from every side; the smoke starts at the origin and drifts to +X."""
    b = Buf(); m = .155 * H; uv = np.array([[(0, 0), (1, 0), (1, 1), (0, 1)]], float)
    for a in (-14., 14.): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); f = lambda x, z: (x * c, x * s, z); P = [f(-m, -.012 * H), f(H - m, -.012 * H), f(H - m, H * .988), f(-m, H * .988)]; b.add(P, [(0, 1, 2, 3)], uv, (0, 0, 0, .5), SMOKE)
    return out(b, None, [("source", (0, 0, 0), (0, 0, -1))], note, 60, dict(az=-90, pitch=4, ground=False), pivot="source of the smoke; it drifts to +X")
def smoke_stack(seed): return _smoke(30., seed, "Smoke of a tall stack or a steamer, 30 m, two crossed cards. For a house chimney scale it to 0.3. A still picture: let it fade and pan in the material, or replace it by a Niagara system near the player.")
