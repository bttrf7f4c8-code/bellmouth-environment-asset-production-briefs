"""Batch_076: far harbour - cranes, engine hall, yard hall, ships, boats, mole."""
from ft_town import *
def lattice(q, p0, p1, w0, w1, n, row="green", t=.16, d=.09, up=(0, 0, 1)):
    """Lattice girder from p0 to p1: four chords, one diagonal per field on each side."""
    p0, p1 = A(p0, float), A(p1, float); ax = (p1 - p0) / np.linalg.norm(p1 - p0); a = np.cross(ax, A(up, float)); a /= np.linalg.norm(a); c = np.cross(a, ax); K = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; P = [[p0 + (p1 - p0) * i / n + (a * u + c * v) * (w0 + (w1 - w0) * i / n) / 2 for u, v in K] for i in range(n + 1)]
    for k in range(4): q.beam(P[0][k], P[n][k], t, row, .5)
    for i in range(n):
        for k in range(4): m = (k + 1) % 4; u, v = (k, m) if (i + k) % 2 else (m, k); q.beam(P[i][u], P[i + 1][v], d, row, .35)
def crane(seed, lift, az):
    """Harbour crane on a stone base, jib of 23 m."""
    b, q = Buf(), Quads(); wallh = 5.2; q.at((0, 0, 0)); [wallq(q, *P, -1.5, wallh, .4, i) for i, P in enumerate((((-2.6, -2.6), (2.6, -2.6)), ((2.6, -2.6), (2.6, 2.6)), ((2.6, 2.6), (-2.6, 2.6)), ((-2.6, 2.6), (-2.6, -2.6))))]; q.box(-2.9, 2.9, -2.9, 2.9, wallh, wallh + .5, "p_lime", .7, bottom=True); q.quad([(-.6, -2.64, 0), (.6, -2.64, 0), (.6, -2.64, 2.2), (-.6, -2.64, 2.2)], "green", 0, 1.2)
    q.cone((0, 0, wallh + .5), 1.9, 1.9, .6, "iron", 12, .3); q.at((0, 0, wallh + 1.1), az); e = math.radians(lift); L = 23.; tip = V(1.6 + L * math.cos(e), 0, .8 + L * math.sin(e)); mast = V(-1.2, 0, 8.4)
    q.box(-4.6, 2.2, -1.7, 1.7, 0, .5, "iron", .5, bottom=True); q.box(-3.4, .4, -1.45, 1.45, .5, 3.1, "green", .6); q.box(-3.7, .7, -1.75, 1.75, 3.1, 3.35, "iron", .5, bottom=True); q.box(-5.4, -3.6, -1.5, 1.5, -.6, 1.6, "iron", .2, bottom=True); q.quad([(.42, -1.2, 1.4), (.42, 1.2, 1.4), (.42, 1.2, 2.7), (.42, -1.2, 2.7)], "glass", 0, 1.5); [q.quad(P, "glass", 0, 1.5) for P in ([(-1.6, -1.47, 1.4), (0, -1.47, 1.4), (0, -1.47, 2.7), (-1.6, -1.47, 2.7)], [(0, 1.47, 1.4), (-1.6, 1.47, 1.4), (-1.6, 1.47, 2.7), (0, 1.47, 2.7)])]
    for s in (-1, 1): q.beam((1.8, s * 1.4, .4), mast + (0, s * .35, 0), .22, "green", .5); q.beam((-4.2, s * 1.4, .4), mast + (0, s * .35, 0), .20, "green", .5); q.beam(mast + (0, s * .35, 0), tip + (-.6, s * .15, .2), .07, "iron", .2); q.beam(mast + (0, s * .35, 0), (-4.9, s * 1.1, 1.5), .08, "iron", .2)
    lattice(q, (1.6, 0, .8), tip, 1.7, .6, 11); q.cone(tip + (0, 0, -.35), .5, .5, .7, "iron", 8, .3); drop = min(12., tip[2] + wallh - 2.); q.beam(tip, tip - (0, 0, drop), .08, "iron", .1); q.box(tip[0] - .3, tip[0] + .3, -.3, .3, tip[2] - drop - .9, tip[2] - drop, "timber", .5, bottom=True)
    q.at((0, 0, 0)); q.out(b); return out(b, None, [], "Harbour crane for the far quay, jib at %d degrees, %.0f m high." % (lift, tip[2] + wallh + 1.1), 100, dict(az=-60, pitch=10, fill=1.35), pivot="centre of the stone base at quay level (z = 0)")
def crane_up(seed): return crane(seed, 62, -35)
def crane_out(seed): return crane(seed, 34, -118)

def dial(q, r, w=.10):
    """Clock face in the plane y = 0 of the current frame, looking to -Y: pale disc, twelve marks, two hands."""
    a = np.linspace(0, 2 * math.pi, 17); q.fan((0, 0, 0), [(r * math.cos(v), 0, r * math.sin(v)) for v in a], "dial", 1.)
    def bar(t, r0, r1, w): d, n = V(math.sin(t), 0, math.cos(t)), V(math.cos(t), 0, -math.sin(t)) * w / 2; y = V(0, -.03, 0); q.quad([d * r0 - n + y, d * r0 + n + y, d * r1 + n + y, d * r1 - n + y], "iron", 0, 1)
    [bar(i * math.pi / 6, r * .78, r * .92, r * w * .8) for i in range(12)]; bar(5.6, -r * .1, r * .52, r * w * 1.3); bar(1.2, -r * .1, r * .76, r * w)

def vault(q, x0, x1, y0, y1, z0, zs, H, n=10, k=8, glow=False, inner=True, skirt=1.2):
    """Glass barrel hall along Y: upright sides up to zs, arch to H, green ribs. Returns the outline in X, Z."""
    xm, r = (x0 + x1) / 2, (x1 - x0) / 2; O = [(x0, z0), (x0, zs)] + [(xm - r * math.cos(a), zs + (H - zs) * math.sin(a)) for a in np.linspace(0, math.pi, n + 1)[1:-1]] + [(x1, zs), (x1, z0)]; L = y1 - y0
    for (xa, za), (xb, zb) in zip(O[:-1], O[1:]):
        q.quad([(xa, y1, za), (xa, y0, za), (xb, y0, zb), (xb, y1, zb)], "glass", 0, L, 0, 1, .6)
        if inner: q.quad([(xa, y0, za), (xa, y1, za), (xb, y1, zb), (xb, y0, zb)], "glass", 0, L, 0, 1, .2)
    for i in range(k + 1):
        y = y0 + L * i / k
        for (xa, za), (xb, zb) in zip(O[:-1], O[1:]): q.beam((xa, y, za), (xb, y, zb), .34, "green", .5)
    return O
def gable(q, O, y, front=True, z0=None, row="glass"):
    """Closed end of a vault: strips between the outline and its foot."""
    z = O[0][1] if z0 is None else z0
    for (xa, za), (xb, zb) in zip(O[:-1], O[1:]):
        if xb - xa < 1e-6: continue
        P = [(xa, y, z), (xb, y, z), (xb, y, zb), (xa, y, za)]; q.quad(P if front else [P[1], P[0], P[3], P[2]], row, xa + 40, xb + 40, 0, 1, .5)
def engine_hall(seed):
    """Engine hall at the harbour: stone walls with tall windows, glass barrel roof, brick stack, big green outfall pipes."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); W, D, H = 54., 20., 9.; wallq(q, (-W / 2 - 3, -6), (W / 2 + 3, -6), -5, -.3, .3, 3); q.box(-W / 2 - 3, W / 2 + 3, -6.15, -5.2, -.3, 0, "p_lime", .8); pave(q, -W / 2 - 3, W / 2 + 3, -5.2, D + 6, 0)
    for P, L in ((((-W / 2, 0), (W / 2, 0)), W), (((W / 2, D), (-W / 2, D)), W)): wallq(q, *P, 0, H, .55, 5)
    for x, P in ((W / 2, ((W / 2, 0), (W / 2, D))), (-W / 2, ((-W / 2, D), (-W / 2, 0)))): wallq(q, *P, 0, H, .5, 6)
    for i in range(9):
        x = -W / 2 + 3 + 6 * i
        for y, s in ((-.06, 1), (D + .06, -1)):
            pts = [(-1.6, 1.3), (1.6, 1.3), (1.6, 6.2)] + [(1.6 * math.cos(a), 6.2 + 1.6 * math.sin(a)) for a in np.linspace(0, math.pi, 7)[1:-1]] + [(-1.6, 6.2)]; P = [(x - 1.6, y, 1.3), (x + 1.6, y, 1.3), (x + 1.6, y, 6.2), (x - 1.6, y, 6.2)]; q.quad(P if s > 0 else [P[1], P[0], P[3], P[2]], "glass", 0, 3); T = [(x + 1.6 * math.cos(a), y, 6.2 + 1.6 * math.sin(a)) for a in np.linspace(0, math.pi, 7)]
            q.fan((x, y, 6.2), T, "glass", 1., back=s < 0)
            if i in (1, 2, 5) and s > 0: q.glow([(x - 1.3, y - .05, 1.6), (x + 1.3, y - .05, 1.6), (x + 1.3, y - .05, 5.9), (x - 1.3, y - .05, 5.9)])
        for y0, y1 in ((-.5, 0), (D, D + .5)): q.box(x - 3.5, x - 2.5, y0, y1, 0, H, "p_lime", .7)
    for y0, y1 in ((-.5, 0), (D, D + .5)): q.box(W / 2 - .5, W / 2 + .5, y0, y1, 0, H, "p_lime", .7)
    q.box(-W / 2 - .4, W / 2 + .4, -.7, .3, H, H + .7, "p_lime", .8, bottom=True); q.box(-W / 2 - .4, W / 2 + .4, D - .3, D + .7, H, H + .7, "p_lime", .8, bottom=True)
    q.at((0, D / 2, 0), 90); O = vault(q, -D / 2 + .3, D / 2 - .3, -W / 2, W / 2, H, H + .8, H + 8.2, 10, 9, inner=False); gable(q, O, -W / 2 + .1); gable(q, O, W / 2 - .1, False); q.at((0, 0, 0)); q.box(-20, 20, D / 2 - 1.1, D / 2 + 1.1, H + 7.9, H + 9.3, "green", .5); [q.cone((x, D / 2, H + 9.3), .5, .5, 1.6, "iron", 8, .4) for x in (-15, -5, 5, 15)]
    q.box(-W / 2 + 3, -W / 2 + 8, D + 3, D + 8, -1, 4, "p_rose", .3); q.cone((-W / 2 + 5.5, D + 5.5, 4), 1.9, 1.15, 26, "p_rose", 12, .35, k=1.); q.cone((-W / 2 + 5.5, D + 5.5, 29.2), 1.5, 1.5, .8, "p_lime", 12, .6)
    for x in (-9, 0, 9): q.beam((x, -5.8, -1.6), (x, -9.5, -1.6), 1.5, "green", .5); q.beam((x, -9.5, -.9), (x, -9.5, -5.5), 1.5, "green", .4); q.box(x - 1., x + 1., -6.4, -6.1, -2.6, -.6, "iron", .5)
    q.out(b); return out(b, None, [("smoke", (-W / 2 + 5.5, D + 5.5, 30.0), (0, 0, 1))], "Engine hall of the harbour works, 54 x 20 m, glass barrel roof up to 18 m, brick stack of 30 m; its smoke card goes on the point 'smoke'. The hall you can walk to is PumpHall_* (1260).", 150, dict(az=-62, pitch=12), pivot="middle of the harbour front at quay level (z = 0), front to -Y")
def yard_hall(seed):
    """Ship hall: open arched mouth towards the water, slipway, a hull in frames inside."""
    b, q = Buf(), Quads(); W, L, Hz = 25., 48., 17.; [wallq(q, *P, -6., -.02, .45, 11 + i) for i, P in enumerate((((-W / 2 - .8, -1), (W / 2 + .8, -1)), ((W / 2 + .8, -1), (W / 2 + .8, L + 1)), ((W / 2 + .8, L + 1), (-W / 2 - .8, L + 1)), ((-W / 2 - .8, L + 1), (-W / 2 - .8, -1))))]; pave(q, -W / 2 - .8, W / 2 + .8, -1, L + 1, -.02); O = vault(q, -W / 2, W / 2, 0, L, .9, 6.2, Hz, 12, 8); gable(q, O, L - .1, False); gable(q, O, L - .25, True)
    for s in (-1, 1): x = s * W / 2; q.box(x - .5, x + .5, -.6, L + .3, -.02, .9, "p_lime", .7); q.box(x - .30, x + .30, 0, L, .9, 2.6, "green", .4)
    zc = 6.2
    for r0, r1, y in ((W / 2 + .5, W / 2 - 1.1, -.4),):          # deep front arch
        P = [(-math.cos(a), math.sin(a)) for a in np.linspace(0, math.pi, 13)]; f = (Hz - zc) / (W / 2)
        for (a, c), (d, e) in zip(P[:-1], P[1:]): q.quad([(a * r1, y, zc + c * r1 * f), (d * r1, y, zc + e * r1 * f), (d * r0, y, zc + e * r0 * f), (a * r0, y, zc + c * r0 * f)], "green", 0, 3); q.quad([(a * r1, .3, zc + c * r1 * f), (d * r1, .3, zc + e * r1 * f), (d * r1, y, zc + e * r1 * f), (a * r1, y, zc + c * r1 * f)], "green", 0, 3, tint=.2); q.quad([(a * r0, y, zc + c * r0 * f), (d * r0, y, zc + e * r0 * f), (d * r0, .3, zc + e * r0 * f), (a * r0, .3, zc + c * r0 * f)], "green", 0, 3, tint=.6)
        for s in (-1, 1): q.box(min(s * r0, s * r1), max(s * r0, s * r1), y, .3, 0, zc, "green", .5)
    q.at((0, -.6, 14.6)); dial(q, 1.2); q.at((0, 0, 0))
    pave(q, -4.5, 4.5, -26, 0, -5.2, .2, -.01); wallq(q, (-4.5, -26), (4.5, -26), -6., -5.2, .2); [q.quad(P, "p_lime", 0, 26, 0, 1, .3, .7) for P in ([(4.5, -26, -6), (4.5, 0, -6), (4.5, 0, -.01), (4.5, -26, -5.2)], [(-4.5, 0, -6), (-4.5, -26, -6), (-4.5, -26, -5.2), (-4.5, 0, -.01)])]; [q.beam((s * 1.6, -26, -5.0), (s * 1.6, 40, .1), .25, "timber", .5) for s in (-1, 1)]
    q.at((0, 7, 1.2), 90); hull(q, 34., 7.6, 0., 6.4, ("timber",) * 3, n=12, deck=False, x0=0.); q.at((0, 0, 0))
    q.out(b); return out(b, None, [], "Ship hall of green iron and glass, 25 x 48 m and 17 m high, open to the water, with a slipway and a planked hull inside. Far view of YardHall_* (1094).", 150, dict(az=-62, pitch=8), pivot="middle of the open mouth at floor level (z = 0), mouth to -Y; the slipway goes down to -5.2 m")

def hull(q, L, B_, D, F, rows, n=10, sheer=.12, deck=True, x0=None, tint=.5):
    """Ship's hull along X, bow at +X. D = depth below the water line (z = 0), F = height of the side amidships; rows = below water, side, strake."""
    x0 = -L / 2 if x0 is None else x0; X = np.linspace(0, 1, n + 1); lv = [-D, -D * .15 + .0, F * .78, F] if D > 0 else [0, F * .35, F * .8, F]; rows3 = rows; S = []
    for u in X:
        w = np.clip(1 - abs((u - .45) / (.55 if u > .45 else .62)) ** 2.6, 0, 1) ** .75; w = max(w, .02 if u > .5 else .42); up = sheer * F * ((u - .42) / .58) ** 2 * (1.9 if u > .42 else .9); rake = .05 * L * max(0, u - .8) / .2; S.append([(x0 + u * L + rake * (z - lv[0]) / (lv[-1] - lv[0]), B_ / 2 * w * f, z + up * (z > 0) * (z / F)) for z, f in zip(lv, (.10 if u < .95 else .02, .82, .98, 1.))])
    for i in range(n):
        for k in range(3):
            a, c, d, e = S[i][k], S[i + 1][k], S[i + 1][k + 1], S[i][k + 1]; m = lambda p: (p[0], -p[1], p[2]); q.quad([m(a), m(c), m(d), m(e)], rows3[k], 0, L / n, 0, 1, tint); q.quad([c, a, e, d], rows3[k], 0, L / n, 0, 1, tint)
            if not deck: q.quad([a, c, d, e], rows3[k], 0, L / n, 0, 1, .15); q.quad([m(c), m(a), m(e), m(d)], rows3[k], 0, L / n, 0, 1, .15)
        if deck: z = .90; a, c = S[i][3], S[i + 1][3]; f = lambda p, s: (p[0], s * p[1] * .97, p[2] - .10 * F * .9); q.quad([f(a, -1), f(c, -1), f(c, 1), f(a, 1)], "timber", 0, L / n, 0, 1, .7); [q.quad([(*p[:1], s * p[1] * .97, p[2] - .09 * F), (*r_[:1], s * r_[1] * .97, r_[2] - .09 * F), (r_[0], s * r_[1], r_[2]), (p[0], s * p[1], p[2])], rows3[2], 0, 1, 0, 1, .2) for s, p, r_ in ((1, a, c), (-1, c, a))]
    p = S[0]
    for k in range(3): a, c = p[k], p[k + 1]; q.quad([(a[0], a[1], a[2]), (a[0], -a[1], a[2]), (c[0], -c[1], c[2]), (c[0], c[1], c[2])], rows3[k], 0, 2, 0, 1, tint)
    return S
def steamer(seed):
    """Steam freighter, 47 m, seen from far."""
    b, q = Buf(), Quads(); L = 47.; hull(q, L, 8., 1.4, 3.3, ("red", "black", "black"), 14, .22); q.at((0, 0, 0))
    q.box(-13, -1, -3.3, 3.3, 2.9, 5.4, "white", .6); q.box(-9, -2, -2.9, 2.9, 5.4, 7.7, "white", .8); q.box(-9.6, -1.4, -3.5, 3.5, 7.7, 7.95, "timber", .5, bottom=True); q.box(-4.6, -2, -1.9, 1.9, 7.95, 10., "timber", .8); q.box(-5, -1.6, -2.3, 2.3, 10., 10.2, "green", .6, bottom=True); [q.glow([(x - .3, -s * 3.32, 3.9), (x + .3, -s * 3.32, 3.9), (x + .3, -s * 3.32, 4.6), (x - .3, -s * 3.32, 4.6)][::s]) for x in (-11.5, -8.5, -5.5) for s in (1, -1)]
    q.quad([(-1.98, -1.7, 8.7), (-1.98, 1.7, 8.7), (-1.98, 1.7, 9.7), (-1.98, -1.7, 9.7)], "glass", 0, 3); q.cone((-7.4, 0, 7.9), 1.15, 1.05, 5.6, "ochre", 10, .5, top=False); q.cone((-7.4, 0, 13.5), 1.06, 1.02, 1.5, "black", 10, .4)
    for x, h in ((7., 19.), (-16.5, 15.)): q.cone((x, 0, 2.6), .22, .10, h - 2.6, "ochre", 6, .6); q.beam((x, 0, h - .5), (x + (13 if x > 0 else -6.), 0, 4.4), .05, "iron", .1); q.beam((x, 0, h - .5), (x - 8, 0, 8.), .05, "iron", .1); [q.beam((x, 0, h * .72), (x - .8, s * 3.6, 3.4), .05, "iron", .1) for s in (-1, 1)]
    for s, x1 in ((1, 14.5), (-1, .4)): q.beam((7. + .3 * s, 0, 5.), (x1, 0, 13.), .22, "ochre", .5); q.beam((7, 0, 17.), (x1, 0, 13.), .05, "iron", .1)
    for x0, x1 in ((9.2, 14.2), (-.2, 5.2)): q.box(x0, x1, -1.9, 1.9, 2.9, 3.9, "timber", .4)
    q.box(17.4, 19.6, -1.2, 1.2, 3.2, 4.3, "iron", .5); [q.box(-12.4, -7.8, s * 3.1 - .55, s * 3.1 + .55, 5.7, 6.5, "canvas", .6) for s in (-1, 1)]; q.out(b)
    return out(b, None, [("smoke", (-7.4, 0, 15.), (0, 0, 1))], "Steam freighter for the roadstead and the far quay, 47 m. Far view of CargoSteamer (1405).", 100, dict(az=-60, pitch=8, ground=False), pivot="amidships on the water line (z = 0), bow to +X")
def boat(q, L, B_, row, seed, sails=0, cabin=True):
    g = np.random.default_rng(seed); F = .085 * L + .15; hull(q, L, B_, .05 * L, F, ("red", row, "white"), 8, .35, tint=.35 + .3 * g.random())
    if cabin: x = -L * .22; q.box(x - L * .11, x + L * .11, -B_ * .27, B_ * .27, F * .8, F * .8 + 1.9, "timber", .8); q.box(x - L * .13, x + L * .13, -B_ * .33, B_ * .33, F * .8 + 1.9, F * .8 + 2.05, "white", .6, bottom=True); q.quad([(x + L * .11 + .02, -B_ * .22, F * .8 + 1.), (x + L * .11 + .02, B_ * .22, F * .8 + 1.), (x + L * .11 + .02, B_ * .22, F * .8 + 1.65), (x + L * .11 + .02, -B_ * .22, F * .8 + 1.65)], "glass", 0, 1.5)
    xm, h = L * .12, L * .82; q.cone((xm, 0, F * .6), .013 * L, .006 * L, h, "timber", 6, .7); q.beam((xm, 0, F + h * .93), (L * .52, 0, F * 1.4), .035, "iron", .1); [q.beam((xm, 0, F + h * .75), (xm - .4, s * B_ * .46, F), .035, "iron", .1) for s in (-1, 1)]; q.beam((xm, 0, F + h * .93), (-L * .48, 0, F), .035, "iron", .1)
    if sails == 1: q.beam((xm - .1, 0, F + 1.7), (xm - L * .42, 0, F + 1.9), .10, "timber", .6); q.beam((xm - .25, 0, F + 1.98), (xm - L * .40, 0, F + 2.12), .34, "sail", .5, .30)
    if sails == 2:
        top, foot, cl, bul = F + h * .92, F + 1.5, xm - L * .52, .16 * L * .3; N = 5; G = [[V(xm - .15 + (cl - xm) * (i / N) * (1 - .55 * j / N), bul * math.sin(math.pi * i / N * .9) * (1 - .4 * j / N), foot + (top - foot) * (j / N) + .10 * L * (i / N) * (j / N)) for j in range(N + 1)] for i in range(N + 1)]
        for i in range(N):
            for j in range(N): P = [G[i + 1][j], G[i][j], G[i][j + 1], G[i + 1][j + 1]]; q.quad(P, "sail", 0, .4 + i, 0, 1, .5); q.quad([P[1] + V(0, .02, 0), P[0] + V(0, .02, 0), P[3] + V(0, .02, 0), P[2] + V(0, .02, 0)], "sail", 0, .4 + i, 0, 1, .6)
        q.beam(G[0][0], G[N][0], .11, "timber", .6); q.beam(G[0][N], G[N][N], .10, "timber", .6); a, c, d = V(L * .50, 0, F * 1.5), V(xm + .5, .5, F + 1.1), V(xm + .25, 0, F + h * .78); q.tri(c, a, d, "sail", 0, 3, 1.5, .7); q.tri(a, c + V(0, .02, 0), d + V(0, .02, 0), "sail", 0, 3, 1.5, .5)
def fleet(seed):
    """Fishing boats moored side by side, with two rowing boats and buoys."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); P = [(0, 0, 11.5, "hull", 1), (-1.2, 4.4, 9.6, "blue", 1), (.8, 8.6, 12.4, "hull", 0), (-.4, 13.2, 10.2, "red", 1), (19., 2.5, 10.8, "black", 1), (18., 7.2, 9.2, "hull", 0), (20., 11.6, 12., "blue", 1)]
    for i, (x, y, L, r, s) in enumerate(P): q.at((x, y, 0), 90 * 0 + g.normal() * 4 + (180 if i in (2, 5) else 0)); boat(q, L, L * .31, r, key_seed(seed, i), s)
    for x, y, a in ((9.5, 1.5, 40), (10.5, 14, -15)): q.at((x, y, 0), a); hull(q, 4.4, 1.5, .2, .55, ("red", "white", "white"), 6, .3)
    q.at((0, 0, 0)); [q.cone((x, y, -.4), .45, .30, 1.1, "red", 8, .7) for x, y in ((9, 7.5), (28, 5), (-9, 9))]; q.out(b)
    return out(b, None, [], "Seven moored fishing boats, two rowing boats, three buoys on 38 x 16 m of water. Far view of the boats 0406 to 0408.", 90, dict(az=-60, pitch=14, ground=False), pivot="water line (z = 0) of the first boat; bows along X")
def sailer(seed): b, q = Buf(), Quads(); boat(q, 11.5, 3.5, "hull", seed, 2, cabin=False); q.out(b); return out(b, None, [], "Fishing boat under red-brown sails, 11.5 m. For the sea outside the harbour.", 90, dict(az=-60, pitch=8, ground=False), pivot="amidships on the water line (z = 0), bow to +X")
def mole(seed):
    """Harbour mole of 72 m with a light at its head."""
    b, q, g = Buf(), Quads(), np.random.default_rng(seed); L, H = 64., 2.6
    for s in (-1, 1):
        for i, (y0, z0, y1, z1) in enumerate(((7.2, -5., 5.4, -1.6), (5.4, -1.6, 4.4, .6), (4.4, .6, 3.6, H))):
            P = [(0, -y0, z0), (L, -y0, z0), (L, -y1, z1), (0, -y1, z1)]; P = P if s < 0 else [(L, y0, z0), (0, y0, z0), (0, y1, z1), (L, y1, z1)]; n = 4
            for k in range(n): f = lambda c, t: V(*c[0]) + (V(*c[1]) - V(*c[0])) * t; R0, R1 = [V(*P[0]) + (V(*P[3]) - V(*P[0])) * t for t in (k / n, (k + 1) / n)], [V(*P[1]) + (V(*P[2]) - V(*P[1])) * t for t in (k / n, (k + 1) / n)]; u = g.random() * 24; q.quad([R0[0], R1[0], R1[1], R0[1]], "p_lime", u, u + L, 0, 1, .25 + .15 * i, .8 - .25 * i)
    pave(q, 0, L, -3.6, 3.6, H, .5); q.box(0, L, 2.6, 3.6, H, H + 1.5, "p_lime", .6); q.cone((L, 0, -5), 9.2, 5.4, 7.6, "p_lime", 14, .4, top=True); q.cone((L, 0, H), 3.2, 3.0, 1.4, "p_lime", 12, .6); q.cone((L, 0, H + 1.4), 1.55, 1.15, 7.2, "p_lime", 10, .85); q.cone((L, 0, H + 8.6), 1.7, 1.7, .25, "green", 10, .5); q.cone((L, 0, H + 8.85), .85, .85, 1.5, "glass", 8, .5); q.cone((L, 0, H + 10.35), 1.15, .10, 1.1, "verd", 10, .6); q.quad([(L - .4, -1.56, H + 1.4), (L + .4, -1.56, H + 1.4), (L + .4, -1.50, H + 3.3), (L - .4, -1.50, H + 3.3)], "green", 0, 1)
    for i in range(8): a = i * math.pi / 4 + math.pi / 8; c, s = math.cos(a) * .82, math.sin(a) * .82; t = V(-math.sin(a), math.cos(a), 0) * .22; p = V(L + c, s, H + 9.05); q.glow([p - t, p + t, p + t + V(0, 0, 1.1), p - t + V(0, 0, 1.1)])
    for i in range(6): x = 5 + 11 * i; q.cone((x, -2.9, H), .2, .26, .7, "iron", 6, .3)
    for i in range(46): x, s = g.random() * L, 1 if i % 3 else -1; y = 6.2 + 1.4 * g.random(); w = .7 + .6 * g.random(); q.at((x, s * y, -2.2 + .9 * g.random() + (7.4 - y) * .6), g.random() * 90); q.box(-w, w, -w * .8, w * .8, -w * .7, w * .7, "p_lime", .2 + .5 * g.random(), .8)
    q.at((0, 0, 0)); q.out(b); return out(b, None, [("shore", (0, 0, H), (-1, 0, 0))], "Mole with a light at its head, 73 m, deck 2.6 m above mean water, light at 12 m. Far view of Mole8m and MoleHead (1098).", 90, dict(az=-60, pitch=10, ground=False), pivot="shore end on the mean water line (z = 0); the mole runs to +X, the parapet stands on the +Y side; foot at -5 m")
