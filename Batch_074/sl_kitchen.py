"""Kitchen window of the concept picture: window seat, net mending on the table, coat on the chair, nets on the balcony rail, trailing plant, blown curtain."""
from sl_base import *
from sl_paint import lav_spikes, WLIN
from trade_base import pot
from orra_market import loaf
CAT = "Homes, textiles and interiors"
BLUEG = tint_instance(CREAM, "GlazeBlue", (.22, .37, .64)); WHITE, RED = "M_BM_PaintBoneWhite", "M_BM_PaintRedClay"
SEATG = P_GREEN; PIVT = "centre of the base, resting on a table or shelf"
WB = "on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y)"

# ------------------------------------------------------------------ parts
def net_on(b, fn, nu, nv, seed, r=.0010, mat=ROPE, sub=2, knot=1.9, border=None):
    """Knotted net with diamond meshes on the surface fn(u, v): nu x nv half meshes. Every knot is a thickening where two cords cross."""
    lines = [[(i, j0 + k * s) for k, i in enumerate(range(nu + 1)) if 0 <= j0 + k * s <= nv] for s in (1, -1) for j0 in range(-nu if s > 0 else 0, nv + 1 if s > 0 else nv + nu + 1) if j0 % 2 == 0]
    for n, L in enumerate(lines):
        if len(L) < 2: continue
        t = np.linspace(0, len(L) - 1, (len(L) - 1) * sub + 1); L = A(L, float); q = np.stack([np.interp(t, np.arange(len(L)), L[:, k]) for k in (0, 1)], 1); tube(b, A([fn(u / nu, v / nv) for u, v in q]), np.where(np.abs(t - np.round(t)) < 1e-6, r * knot, r), mat, 3, key_seed(seed, n))
    for e in border or (): tube(b, A([fn(*e(t)) for t in np.linspace(0, 1, 60)]), r * 2.2, mat, 5, key_seed(seed, "b", str(e(0))))
    return b
def glaze(b, r, z0, z1, H, seed, mat, t=.0007, n=176, m=7, drip=.012):
    """Second coat of glaze on a turned pot: r(z) = outer radius, from the height H down to an edge with rounded runs between z0 and z1. Both borders turn into the body."""
    a = np.arange(n + 1) * 2 * np.pi / n; g = np.random.default_rng(seed); ph = g.uniform(0, 6, 2); e = z0 + (z1 - z0) * (.62 + .24 * np.sin(2 * a + ph[0]) + .14 * np.sin(5 * a + ph[1])); N = 9; dp = 0 * a
    for k in range(N): c, w, L = (k + g.uniform(-.28, .28)) * 2 * np.pi / N, g.uniform(.085, .17), drip * g.uniform(.25, 1.15); q = np.abs(np.arctan2(np.sin(a - c), np.cos(a - c))) / w; dp = np.maximum(dp, L * np.exp(-q ** 3.2) + .25 * L * np.exp(-(q / 2.1) ** 2))
    e = e - dp; e[-1] = e[0]; rows = [(e - .0006, -.0007), (e, t * .55), (e + .0007, t)] + [(e + .0007 + (H - .0007 - e - .0007) * k / m, t) for k in range(1, m + 1)] + [(0 * e + H, t * .55), (0 * e + H + .0004, -.0007)]
    G = A([[((r(z[i]) + d) * math.cos(a[i]), (r(z[i]) + d) * math.sin(a[i]), z[i]) for z, d in rows] for i in range(n + 1)]); k_ = len(rows); I = np.arange((n + 1) * k_).reshape(n + 1, k_); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); V = G.reshape(-1, 3); U = np.stack([np.repeat(a * r(H * .5), k_), V[:, 2]], 1) / TILE_M[mat] + g.random(2); return b.add(V, F, U[F], np.tile([0., 0., .12, g.random()], (len(V), 1)), mat)
def profile(P): Z_, R_ = [p[1] for p in P], [p[0] for p in P]; return lambda z: float(np.interp(z, Z_, R_))
def turned(b, P, wall, seed, mat, n=40, floor=.008):
    """Turned pot with the outer outline P = (radius, height) from the foot to the lip and an even wall."""
    P = [tuple(p) for p in P]; I = [(max(x - wall, .002), max(z, floor)) for x, z in P[::-1] if z > floor * 1.2]; return rnd(b, [(0, 0)] + P + [((P[-1][0] + I[0][0]) / 2, P[-1][1] + wall * .35)] + I + [(0, floor)], (0, 0, 0), mat, seed, n)
def set_down(q, x1=None, eps=.003):
    """Moves a soft thing so that it sinks into its support by eps and, if wanted, into the wall at x1."""
    V = np.concatenate(q.V); return A([0 if x1 is None else x1 + eps - V[:, 0].max(), 0, -eps - V[:, 2].min()])

# ------------------------------------------------------------------ window seat
def seat(seed):
    b = PBuf(); L, D, H = 1.60, .56, .40; y0, y1 = -D, -.004; f = y0 + .012; K = dict(OK, r=.003); s = lambda *k: key_seed(seed, *k)
    beam(b, (-L / 2, f + .012, .045), (L / 2, f + .012, .045), .024, .090, SEATG, s("pl"), up=Z, **K); beam(b, (-L / 2, f + .012, H - .030), (L / 2, f + .012, H - .030), .024, .060, SEATG, s("top"), up=Z, **K); xs = np.linspace(-L / 2 + .035, L / 2 - .035, 4)
    [beam(b, (x, f + .012, .0905), (x, f + .012, H - .0605), .070, .024, SEATG, s("st", i), up=Y, **K) for i, x in enumerate(xs)]
    for i in range(3):                                                                       # panels of three upright boards, set back behind the frame
        a, c = xs[i] + .035, xs[i + 1] - .035; w = (c - a) / 4
        for j in range(4): beam(b, (a + w * (j + .5), f + .020, .086), (a + w * (j + .5), f + .020, H - .056), w - .002, .012, SEATG, s("p", i, j), up=Y, **K)
    for e in (-1, 1): slab(b, [(-y1, 0), (D - .014, 0), (D - .014, H), (-y1, H)][::-1], (A([e * (L / 2 - .010), 0, 0]) + 0 * X, np.stack([-Y, Z, -X], 1)), .020, SEATG, s("e", e), .003)
    [beam(b, (-L / 2 - .012, y, H + .014), (L / 2 + .012, y, H + .014), .186, .028, OILED, s("b", i), up=Z, **dict(WN, r=.005)) for i, y in enumerate((-.0965, -.285, -.4735))]; beam(b, (-L / 2 - .012, y0 - .006, H + .014), (L / 2 + .012, y0 - .006, H + .014), .012, .026, OILED, s("nose"), up=Z, **OK)
    z = H + .027; a, c = L / 2 - .012, (D - .030) / 2; pads(b, superell(a, c, 14., 80), .105, s("pad"), STRIPE, (0, -.020 - c, z), dome=.020, edge=.034, cord=FLAX, dents=((.42, .05, .24, .018), (-.30, -.06, .20, .010)), n=160, m=18)
    return res(b, [box_hull(-L / 2 - .012, L / 2 + .012, -D - .012, 0, 0, z), box_hull(-a, a, -.020 - 2 * c, -.020, z, z + .118)], pivot=WB, view=dict(HV, az=-118, eye=1.25, fill=.80), close=dict(at=(-.55, -.50, .42), dist=.75, az=-122, pitch=16), notes="Window seat: panelled front in green paint worn to the timber, three boards on top, striped mattress. 1.62 x 0.57 m, seat 0.53 m high. The cat, the cushions and a person's things go on z = 0.535.")
def throw(b, W, H, seed, mat, cord, M):
    """Loose cushion: two faces sewn together at a corded seam, sides a little hollow, corners drawn out to points."""
    n, g = 37, np.random.default_rng(seed); t = np.sin(np.linspace(-1, 1, n) * np.pi / 2); U_, V_ = np.meshgrid(t, t, indexing="ij"); px, py = W / 2 * U_ * (1 - .075 * (1 - V_ ** 2)), W / 2 * V_ * (1 - .075 * (1 - U_ ** 2)); f = ((1 - U_ ** 2) * (1 - V_ ** 2)) ** .46; q = PBuf(); rim = np.r_[[(i, 0) for i in range(n - 1)], [(n - 1, i) for i in range(n - 1)], [(i, n - 1) for i in range(n - 1, 0, -1)], [(0, i) for i in range(n - 1, 0, -1)]]
    for sg in (1, -1): nz = noise3(np.stack([U_ * 2.2, V_ * 2.2, 0 * U_ + sg * 3 + seed % 71], -1).reshape(-1, 3), 5).reshape(U_.shape); an = np.arctan2(V_, U_); cr = np.abs(U_ * V_); h = H / 2 * f * (1 + .10 * nz) + .0050 * np.sin(an * 22 + 4 * nz) * f ** .5 * np.clip(cr * 2.2 - .35, 0, 1); G = np.stack([px, py, H / 2 + sg * h], -1); I = np.arange(n * n).reshape(n, n); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); F = F if sg > 0 else F[:, ::-1]; P = G.reshape(-1, 3); uv = P[:, :2] / TILE_M[mat] + g.random(2); q.add(P, F, uv[F], np.stack([0 * P[:, 0], 0 * P[:, 0], .15 + .55 * (1 - f.reshape(-1)) ** 3, 0 * P[:, 0] + g.random()], 1), mat)
    tube(q, np.stack([px[rim[:, 0], rim[:, 1]], py[rim[:, 0], rim[:, 1]], 0 * rim[:, 0] + H / 2], 1), .0046, cord, 7, seed + 1, closed=True); return b.merge(q.xform(M))
def cushions(seed):
    b = PBuf(); out = []
    for i, (y, W, H, th, mat, cord, yaw) in enumerate(((.13, .46, .15, 17, STRIPE, FLAX, .10), (-.15, .44, .16, 27, QCLAY, KCLAY, -.16))):
        t = math.radians(th); up, fr = A([math.sin(t), 0, math.cos(t)]), A([-math.cos(t), 0, math.sin(t)]); q = PBuf(); throw(q, W, H, key_seed(seed, i), mat, cord, np.stack([-Y, up, fr], 1)); r = PBuf(); r.merge(q.xform(rot("z", yaw))); d = set_down(r, -.115 * i + (.012 if i else 0)); b.merge(r.xform(t=d + Y * y))
    return res(b, [[(x, y, z) for y in (-.38, .36) for x, z in ((-.33, 0), (0, 0), (0, .46), (-.13, .46))]], pivot="on the seat in the corner: the side wall is the plane x = 0 at +X, the cushions lean against it", view=dict(small(.20, 60, .84, .5), az=-152), close=dict(at=(-.18, -.10, .22), dist=.62, az=-150, pitch=18), notes="Two loose cushions leaning in the corner of the window seat, one in striped cloth, one quilted in red clay. They sink 3 mm into the seat.")

# ------------------------------------------------------------------ on the table
def fold_net(b, c, W, D, H, seed, yaw=0., pitch=.021):
    """Net thrown down on a table: shallow ridges, creeping edge."""
    g = np.random.default_rng(seed); o = g.uniform(0, 9, 4); R = rot("z", yaw); c = A(c, float)
    def fn(u, v):
        x, y = u - .5, v - .5; r = min(1., 2 * max(abs(x), abs(y))); e = 1 + .09 * math.sin(5 * math.atan2(y, x) + o[0]) - .10 * r ** 3 * math.sin(2 * math.atan2(y, x) + o[1]); w = .8 * math.sin(3.1 * y * 2 + o[2]); s = 1 - abs(math.sin((x * 2.6 + y * .8) * math.pi * 1.35 + w)); s2 = 1 - abs(math.sin((y * 2.2 - x * .9) * math.pi * 1.5 + o[3] + .6 * w)); z = H * (.75 * s ** 1.6 + .45 * s2 ** 2) * max(0., 1 - r ** 3) ** .6
        return c + R @ A([x * W * e + .030 * math.sin(y * 9 + o[1]) * (1 - r), y * D * e + .024 * math.sin(x * 11 + o[0]) * (1 - r), z + .0024])
    nu, nv = int(W * 1.12 / pitch), int(D * 1.12 / pitch); return net_on(b, fn, nu - nu % 2, nv - nv % 2, seed)
def shuttle(b, c, yaw, seed, L=.30):
    """Netting shuttle: two bent rails that meet in a point at both ends, wound with twine."""
    q = PBuf(); t = np.linspace(-1, 1, 25)
    for e in (-1, 1): y = .0205 * (1 - np.abs(t) ** 2.4); P = np.stack([t * L / 2, e * (y - .0055 * (1 - np.abs(t) ** 6)), .0125 + .012 * np.abs(t) ** 3], 1); sweep(q, P, Y, Z, np.interp(np.abs(t), [0, .7, 1], [.0125, .013, .010]), np.interp(np.abs(t), [0, .75, 1], [.021, .018, .007]), OILED, key_seed(seed, e), 12, 3.2, .25)
    for e in (-1, 1): blob(q, (e * L * .474, 0, .0226), (L * .038, .0062, .0040), OILED, seed + 3 + e, 2, .05)
    n = 15; a = np.linspace(0, n * 2 * np.pi, n * 12 + 1); x = np.linspace(-.052, .052, len(a)); f = 1 - .22 * (x / .052) ** 2; tube(q, np.stack([x + .004 * np.sin(a * .5), .0162 * f * np.cos(a), .0140 + .0128 * f * np.sin(a)], 1), .0030, ROPE, 6, seed + 9); blob(q, (0, 0, .0140), (.050, .0140, .0105), ROPE, seed + 10, 2, .1)
    return b.merge(q.xform(rot("z", yaw), A(c, float)))
def twine_ball(b, c, R, seed, tail=None):
    c = A(c, float); g = np.random.default_rng(seed); q = PBuf(); blob(q, (0, 0, 0), (R * .93,) * 3, ROPE, seed, 3, .02)
    for k in range(7):                                                                       # layers wound in changing directions
        ax = unit(g.normal(size=3)); M = basis(ax); n = 8 if k < 5 else 6; a = np.linspace(0, n * 2 * np.pi, n * 20 + 1); w = np.linspace(-.42, .42, len(a)) * (1 + .1 * k); rr = R * (.955 + .010 * k); P = np.stack([np.cos(w) * np.cos(a), np.cos(w) * np.sin(a), np.sin(w)], 1) * rr; P[[0, -1]] *= .92; tube(q, P @ M.T, .0021, ROPE, 5, seed + k)
    b.merge(q.xform(t=c))
    if tail is not None: tube(b, path(seed, [c + A([R * .60, -R * .55, -R * .50]), c + A([R * 1.02, -R * .85, -R + .0021]), *[A(p, float) + Z * .0021 for p in tail]], 0, 60), .0021, ROPE, 6, seed + 20)
    return b
def mending(seed):
    """Net on the table with the shuttle lying beside it, joined to the last knot by its twine."""
    b = PBuf(); fold_net(b, (.10, .015, 0), .52, .40, .026, seed); fold_net(b, (.20, -.05, .010), .30, .26, .030, seed + 5, .7); shuttle(b, (-.215, -.085, 0), .62, seed + 1)
    tube(b, path(seed, [(-.165, -.052, .020), (-.135, -.020, .012), (-.105, .030, .003), (-.095, .085, .003), (-.050, .110, .004), (-.010, .100, .010)], 0, 40), .0020, ROPE, 6, seed + 2)
    return res(b, [box_hull(-.33, .38, -.21, .24, 0, .045)], pivot=PIVT + "; the net spreads over 0.55 x 0.42 m", view=tb_view(.02, 60, .84, .42), close=dict(at=(-.12, -.05, .012), dist=.46, az=-104, pitch=38), notes="Net being mended: real knotted meshes of 42 mm in soft folds, wooden netting shuttle wound with twine. Lies on any table.")
def ball_piece(seed): b = PBuf(); R = .052; twine_ball(b, (0, 0, R - .002), R, seed, [(.085, -.075, 0), (.150, -.040, 0), (.205, -.085, 0), (.270, -.060, 0), (.300, -.105, 0)]); return res(b, [box_hull(-.053, .053, -.053, .053, 0, .104)], pivot="under the ball, resting on a table; the loose end runs 0.30 m to +X", view=tb_view(.045, 70, .80, .16), close=dict(at=(.04, -.02, .04), dist=.30, az=-70, pitch=24), notes="Ball of net twine, 104 mm across, wound in changing directions, with a loose end on the table.")
def mug(seed):
    b = PBuf(); H = .098; P = [(.036, 0), (.040, .004), (.0425, .016), (.0430, .050), (.0420, .085), (.0425, H)]; r = profile(P); turned(b, P, .0044, seed, CREAM); glaze(b, r, .026, .050, H - .002, seed + 1, BLUEG); tube(b, path(0, [(.0405, 0, .080), (.062, 0, .083), (.073, 0, .066), (.066, 0, .038), (.0410, 0, .025)], 0, 22), np.interp(np.linspace(0, 1, 22), [0, .15, .8, 1], [.0072, .0058, .0056, .0066]), BLUEG, 10, seed + 2, grime=.2)
    return res(b, [disc_hull(.044, 0, H, 10), box_hull(.04, .079, -.007, .007, .02, .09)], pivot=PIVT, view=tb_view(.05, 74, .78, .12), close=dict(at=(.01, 0, .05), dist=.25, az=-58, pitch=20), notes="Stoneware mug, blue glaze that ran down over the pale body. 98 mm high, 0.3 litres.")
def no_slivers(q):
    """A sheet that starts in one point has four-sided faces with two corners in the same place there: they become triangles; faces without any width go."""
    V = np.vstack(q.V)
    for n, (F, U) in enumerate(zip(q.F, q.U)):
        P = V[np.where(F >= 0, F, F[:, :1])]; same = np.linalg.norm(P - np.roll(P, -1, 1), axis=2) < 1e-7
        for i in np.flatnonzero((F[:, 3] >= 0) & same.any(1)): k = [(np.argmax(same[i]) + 1 + j) % 4 for j in range(3)]; F[i], U[i] = [*F[i, k], -1], U[i][k + k[:1]]
        ok = same.sum(1) < 2; q.F[n], q.U[n], q.M[n] = F[ok], U[ok], q.M[n][ok]
def broken_loaf(seed):
    b = PBuf(); prism(b, superell(.175, .115, 5., 48), (A([0, 0, .018]), X3), .018, OILED, seed, grime=.45); prism(b, [(x, y) for x, y in superell(.052, .024, 3.4, 24) + A([.205, 0])], (A([0, 0, .0172]), X3), .0164, OILED, seed + 1, grime=.4); q = PBuf(); L, W, H = .25, .135, .105; loaf(q, (0, 0, 0), L, W, H, seed + 2, 0., 3)
    g = np.random.default_rng(seed); V = q.V[-1]; cut = .030; k = V[:, 0] > cut; n_ = noise3(V * 22, 5); V[k, 0] = cut + .012 * n_[k] + .010 * noise3(V[k] * 60, 9) + .02 * np.clip((V[k, 0] - cut) / .1, 0, 1)      # torn across: everything beyond the tear is pushed back into an uneven face
    t = np.linspace(0, 2 * np.pi, 41); rows = []
    for s in np.linspace(0, .955, 9): rows.append(np.stack([cut + .021 + .010 * (1 - s ** 2) + .0075 * noise3(np.stack([np.cos(t) * s * 3, np.sin(t) * s * 3, 0 * t + 1.7], 1) + 5, 3) * (1 - s ** 6) + .0035 * noise3(np.stack([np.cos(t) * s * 9, np.sin(t) * s * 9, 0 * t], 1), 7), W * .475 * s * np.cos(t), .042 + .0475 * s * np.sin(t) * np.where(np.sin(t) < 0, .80, 1.)], 1))
    sheet(q, np.stack(rows, 1), CRUMB, seed + 3, .010); no_slivers(q); b.merge(q.xform(rot("z", .5), A([-.035, .005, .0165])))
    for i in range(26): p = A([.045 + .12 * g.random(), -.085 + .13 * g.random(), .0195]) if i < 15 else A([.02 + .27 * g.random(), -.125 - .05 * g.random(), .0018]); w = g.uniform(.0016, .0046); blob(b, p, (w, w * g.uniform(.6, 1), w * .7), CRUMB if i % 3 else CRUST, seed + 30 + i, 1, .4)
    return res(b, [box_hull(-.18, .26, -.12, .12, 0, .018), box_hull(-.17, .09, -.09, .10, .018, .12)], pivot=PIVT, view=tb_view(.05, 34, .82, .30), close=dict(at=(.02, 0, .05), dist=.42, az=-46, pitch=26), notes="Half a loaf, torn, not cut, on a board with a handle; crumbs on the board and on the table.")
def lavender_jar(seed):
    b = PBuf(); P = [(.040, 0), (.046, .004), (.062, .045), (.066, .090), (.058, .128), (.044, .146), (.043, .160), (.050, .168)]; r = profile(P); turned(b, P, .005, seed, CREAM); glaze(b, r, .040, .092, .142, seed + 1, SLATEB); g = np.random.default_rng(seed); n = 34; Q = []
    for i in range(n):
        a, t = g.uniform(0, 6.283), g.uniform(.04, .46); q0 = A([.030 * math.cos(a) * g.random(), .030 * math.sin(a) * g.random(), .05]); q = arc(q0, a, t * .45, t, g.uniform(.27, .40), 7); limb(b, q, np.linspace(.0013, .0009, 7), ATLAS, seed + i, seg=3, cell=CELL["stalk_green"] if i % 3 else CELL["seedhead"], k_sp=99, sp=(.05, .1), sway=(0, .3)); Q.append(q)
    lav_spikes(b, Q, .080, seed + 5, ("petal_purple", "petal_purple", "petal_purple", "seedhead"), r=.0040, sway=.3); return res(b, [disc_hull(.067, 0, .168, 12)], pivot=PIVT, view=tb_view(.24, 60, .84, .16), close=dict(at=(0, 0, .15), dist=.46, az=-80, pitch=14), notes="Stoneware jar with runs of blue glaze, filled with dried lavender. 0.17 m high, 0.45 m with the flowers.")

# ------------------------------------------------------------------ boots, coat
def loft(b, G, mat, seed, R, grime=.4):
    """Skin over a grid G[around, along] that is closed round (first row = last row); R = radius for the length of the texture round the body."""
    G = A(G, float); n, m = G.shape[0] - 1, G.shape[1]; V = G.reshape(-1, 3); I = np.arange(len(V)).reshape(n + 1, m); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); w = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=-1).mean(0))]; o = np.random.default_rng(seed).random(3); U = np.stack([np.repeat(np.arange(n + 1) * 2 * np.pi * R / n, m), np.tile(w, n + 1)], 1) / TILE_M[mat] + o[:2]; return b.add(V, F, U[F], np.stack([0 * V[:, 0], 0 * V[:, 0], np.clip(grime * (.5 + .8 * noise3(V * 24, seed % 89)), 0, 1), 0 * V[:, 0] + o[2]], 1), mat)
def workboot(b, H, seed, mat, s0=1):
    """Boot on the floor, toe towards -Y, heel at y = .07: upper from level slices, welt, sole with heel, facings with eyelets, tongue, laces and seams."""
    q = PBuf(); ip = np.interp; zf = [.020, .032, .046, .058, .068, .077, .086, .098, .115, .140, .180, H]; yf_ = lambda z: ip(z, zf, [-.196, -.203, -.199, -.184, -.160, -.131, -.103, -.078, -.061, -.051, -.052, -.058]); yb_ = lambda z: ip(z, [.020, .045, .085, .115, .16, H], [.066, .072, .066, .061, .064, .070]); wd = lambda z: ip(z, [.020, .035, .055, .080, .105, .13, .18, H], [.041, .0445, .0445, .0400, .0355, .0360, .0430, .0490]); foot = lambda z: ip(z, [.075, .115], [1., 0.]); pw = lambda z: ip(z, [.03, .09, .12], [2.5, 2.3, 2.05])
    def S_(z, th, d=0.):
        a, e, f, w, p_ = yf_(z), yb_(z), foot(z), wd(z), pw(z); c, s_ = np.cos(th), np.sin(th); m, h = (a + e) / 2, (e - a) / 2; y = m + (h + d) * np.sign(s_) * np.abs(s_) ** (2 / p_); x = (w + d) * np.sign(c) * np.abs(c) ** (2 / p_); k = 1 + f * (.10 * np.exp(-((y + .105) / .045) ** 2) - .13 * np.exp(-((y + .020) / .034) ** 2) - .05 * np.exp(-((y - .05) / .03) ** 2)); x = x * k + s0 * f * .010 * np.clip((-y - .06) / .14, 0, 1) ** 2
        cr = .0016 * np.sin((y + .5 * abs(z - .06)) * 260) * np.exp(-((y + .105) / .022) ** 2) * ip(z, [.045, .06, .09, .10], [0, 1, 1, 0]) + .0017 * np.sin(z * 235 + 2.2 * np.cos(th + .5)) * np.exp(-((z - .118) / .022) ** 2) * (.4 + .6 * np.clip(-s_, 0, 1)); return np.stack([x + cr * c + .004 * ip(z, [.12, H], [0, 1]) * s0, y + cr * s_, z + 0 * x], -1)
    n = 56; th = np.arange(n + 1) * 2 * np.pi / n; zs = np.r_[.0205, .026, .033, .040, .047, np.arange(.053, .125, .0052), np.linspace(.130, H - .004, 9)]; cen = lambda G, k: G.mean(0) + (G - G.mean(0)) * k; rows = [cen(S_(.0205, th), .04), *[S_(z, th) for z in zs], S_(H, th, -.0008), S_(H, th, -.0026), *[S_(z, th, -.0036) for z in np.linspace(H - .004, .085, 7)], cen(S_(.060, th, -.010) * A([1, 1, 1]), .55), cen(S_(.060, th, -.010), .04)]; loft(q, np.stack(rows, 1), mat, seed, .072)
    o = lambda d: S_(.030, th, d)[:-1, :2]; prism(q, o(.0052), (A([0, 0, .0225]), X3), .0050, mat, seed + 1, grime=.75); prism(q, o(.0060), (A([0, 0, .0176]), X3), .0076, STOVE, seed + 2, grime=.6); hl = o(.0056); hl = hl[hl[:, 1] > .008]; hl = hl[np.argsort(np.arctan2(hl[:, 1] - .02, hl[:, 0]))]; prism(q, hl, (A([0, 0, .0102]), X3), .0102, STOVE, seed + 3, grime=.6); ball_ = o(.0050); ball_ = ball_[ball_[:, 1] < -.050]; ball_ = ball_[np.argsort(np.arctan2(ball_[:, 1] + .12, ball_[:, 0]))]; prism(q, ball_, (A([0, 0, .0102]), X3), .0102, STOVE, seed + 4, grime=.6)
    tube(q, np.c_[o(.0032), np.full(n, .0227)], .00085, FLAX, 5, seed + 5, closed=True); line = lambda T, Z_, d=.0004: np.stack([S_(z, t, d) for t, z in zip(T, Z_)])
    for d in (0, .0042): t = np.linspace(math.radians(-62), math.radians(66), 44); u = np.linspace(0, 1, 44); zz = ip(u, [0, .20, .45, .75, 1], [.100, .074, .056, .050, .052]) + d; [tube(q, line(t if e > 0 else np.pi - t, zz), .00075, FLAX, 5, seed + 6) for e in (-1, 1)]      # seam between vamp and quarters
    t = np.linspace(-.30, .30, 7) + np.pi / 2; sheet(q, A([[S_(z, k, .0011) for z in np.linspace(.040, H - .002, 14)] for k in t])[::-1], mat, seed + 7, .0022, grime=.6)                                                             # strap up the heel
    fy = lambda x, z: (yf_(z) + yb_(z)) / 2 - (yb_(z) - yf_(z)) / 2 * (1 - min(1., abs(x - .004 * ip(z, [.12, H], [0, 1]) * s0) / wd(z)) ** pw(z)) ** (1 / pw(z)); Zs = np.linspace(.100, H - .012, 6)
    for e in (-1, 1): sheet(q, A([[(e * x, fy(e * x, z) - .0012, z) for z in np.linspace(.088, H - .001, 14)] for x in np.linspace(.0085, .0300, 7)])[::e], mat, seed + 8, .0026, grime=.55); tube(q, [(e * .0280, fy(e * .0280, z) - .0012 - .0017 * math.sqrt(1 + ((fy(e * .0285, z) - fy(e * .0275, z)) / .001) ** 2 + ((fy(e * .0280, z + .002) - fy(e * .0280, z - .002)) / .004) ** 2), z) for z in np.linspace(.093, H - .004, 27)], .0007, FLAX, 5, seed + 9)
    sheet(q, A([[(x * (1 + .25 * k), fy(x, min(z, H)) + .0055 + .010 * k ** 2 + 9 * x * x, z) for z, k in zip(np.linspace(H - .05, H + .024, 9), np.linspace(-.6, 1, 9).clip(0))] for x in np.linspace(-.024, .024, 9)]), mat, seed + 10, .0026, grime=.5)      # tongue
    for k in range(5):
        for e in (-1, 1): zm = (Zs[k] + Zs[k + 1]) / 2; P = [(e * .0175, fy(e * .0175, Zs[k]) - .0040, Zs[k]), (0, fy(0, zm) - .0046 - .0026 * (e > 0), zm), (-e * .0175, fy(-e * .0175, Zs[k + 1]) - .0040, Zs[k + 1])]; tube(q, path(0, P, 0, 9), .0015, FLAX, 6, key_seed(seed, k, e))
    tube(q, path(0, [(-.0175, fy(-.0175, Zs[0]) - .0040, Zs[0]), (0, fy(0, Zs[0]) - .0038, Zs[0]), (.0175, fy(.0175, Zs[0]) - .0040, Zs[0])], 0, 9), .0015, FLAX, 6, seed + 11)
    for z in Zs:
        for e in (-1, 1): x = e * .0180; nn = unit(np.cross(A([.002, fy(x + .001, z) - fy(x - .001, z), 0]), Z)); lathe(q, [(.0014, .0005), (.0014, .0016), (.0026, .0021), (.0036, .0014), (.0038, 0), (.0038, -.0006)], A([x, fy(x, z) - .0025, z]), nn if nn[1] < 0 else -nn, 12, BRASS, key_seed(seed, "e", z, e), closed=False)
    y = fy(0, Zs[-1]) - .0055; a = np.linspace(0, 2 * np.pi, 19)
    for e in (-1, 1): tube(q, np.stack([e * (.017 * (1 - np.cos(a)) * .95), y - .0045 * np.sin(a / 2) - .002, Zs[-1] - .011 * (1 - np.cos(a)) + .0065 * np.sin(a)], 1), .0015, FLAX, 6, seed + 12 + e); tube(q, path(0, [(0, y, Zs[-1]), (e * .011, y - .007, Zs[-1] - .022), (e * .017, y - .003, Zs[-1] - .052), (e * .021, y + .002, Zs[-1] - .070)], 0, 13), .0015, FLAX, 6, seed + 15 + e)
    blob(q, (0, y - .0018, Zs[-1]), (.0040, .0030, .0034), FLAX, seed + 18, 1, .1); loop(q, S_(H, np.pi / 2, .0006) + Z * .006, .0095, .0021, X, mat, seed + 19, 18, 7); return b.merge(q)
def boots(seed):
    b = PBuf()
    for i, (p, yaw, H, e) in enumerate((((-.080, .02, 0), .14, .225, -1), ((.090, -.055, 0), -.24, .221, 1))): q = PBuf(); workboot(q, H, seed + 40 * i, BROWNL, e); b.merge(q.xform(rot("z", yaw), A(p, float)))
    return res(b, [box_hull(-.19, .21, -.29, .11, 0, .25)], pivot="between the heels on the floor, toes towards -Y (Unreal: +Y)", view=dict(small(.11, 66, .84, .34), az=-128), close=dict(at=(-.07, -.09, .12), dist=.42, az=-122, pitch=24), notes="Pair of worn brown work boots with laces, put down as they were taken off. 0.25 m high, 0.28 m long.")
CH = dict(B=.19, z=.94)                                                                        # back of the dining chair ORRA-0310
def chair_back(z): return float(np.interp(z, [.455, .70, .94], [.19, .225, .275]))
def on_chair(b, x0, x1, L1, L2, mat, seed, lift=0., t=.0045, folds=3., amp=.016, flare=0., nx=41):
    """Cloth over the top rail of the chair: L1 down the inside of the back, L2 free behind it."""
    g = np.random.default_rng(seed); ph = g.uniform(0, 6, 4); r = .013 + lift; ztop = .9365
    def fn(u, j):
        x = x0 + (x1 - x0) * u; dip = .030 * max(0., 1 - (x / .197) ** 2); yc = chair_back(.90) + dip; side = max(0., abs(x) - .185) / .05; k, dz = S_[j]; w = math.sin(u * folds * 6.283 + ph[0]); sag = -.030 * min(side, 1.6) ** 1.5
        if k == 0: z = ztop - dz; f = min(1., dz / .10); return A([x * (1 - .05 * f), min(yc - r, chair_back(max(z, .46)) + dip * .75 - .016 - r) - .4 * amp * f * (1 + w), z + sag])
        if k == 1: a = math.pi * (1 - dz); return A([x, yc + r * math.cos(a), ztop + r * math.sin(a) + sag])
        f = min(1., dz / .16); return A([x + flare * dz * (2 * u - 1) + .012 * f * math.sin(dz * 7 + ph[1]), yc + r + amp * f * (1.05 + w + .35 * math.sin(u * folds * 15 + ph[2])) + .035 * dz, ztop - dz + sag + (.010 * math.sin(u * 7 + ph[3]) if j == len(S_) - 1 else 0)])
    S_ = [(0, q) for q in np.linspace(L1, .012, max(6, int(L1 / .03)))] + [(1, q) for q in np.linspace(0, 1, 9)] + [(2, q) for q in np.linspace(.012, L2, max(8, int(L2 / .03)))]; G = A([[fn(u, j) for j in range(len(S_))] for u in np.linspace(0, 1, nx)]); sheet(b, G, mat, seed, t); return G, lambda u, dz: fn_at(G, S_, u, dz)
def fn_at(G, S_, u, dz): i = int(round(u * (len(G) - 1))); j = min(range(len(S_)), key=lambda j: abs(S_[j][1] - dz) if S_[j][0] == 2 else 9); return G[i, j]
def coat_chair(seed):
    b = PBuf(); G, at_ = on_chair(b, -.245, .245, .30, .56, KSLATE, seed, 0., .0055, 2.6, .017, .06)
    for e in (-1, 1):                                                                          # sleeves fall from the shoulders over the posts of the chair
        p0 = A([e * .225, .268, .905]); q = path(seed + e, [p0, p0 + A([e * .050, .022, -.060]), p0 + A([e * .078, .040, -.21]), p0 + A([e * .064, .054, -.40]), p0 + A([e * .072, .066, -.52])], .004, 22); tube(b, q, np.interp(np.linspace(0, 1, 22), [0, .1, .5, 1], [.030, .050, .046, .040]), KSLATE, 16, key_seed(seed, "s", e), amp=.005, freq=13); band(b, .0408, -.022, .022, .0035, seed + e, O=q[-1] + Z * .030, n=20, mat=KSLATE)
    top = G[:, np.argmax(G[20, :, 2])]; c = top[5:-5]; col_ = np.stack([c + A([0, .002, -.004]), c + A([0, .020, .020]), c + A([0, .044, .016]), c + A([0, .058, -.014]), c + A([0, .060, -.040])], 1); sheet(b, col_, KSLATE, seed + 5, .0055)      # turned-down collar
    for k, dz in enumerate((.12, .22, .32, .42)): p = at_(.60, dz); rnd(b, [(0, -.002), (.0100, -.002), (.0105, .003), (.0080, .0046), (.0045, .0036), (0, .0036)], p + A([0, .004, 0]), OILED, seed + 20 + k, 16, axis=Y)
    e = A([at_(.565, dz) + A([0, .0042, 0]) for dz in np.linspace(.03, .55, 20)]); e = e[np.r_[True, np.linalg.norm(np.diff(e, axis=0), axis=1) > 1e-6]]; tube(b, e, .0024, KSLATE, 6, seed + 30)
    G2, _ = on_chair(b, .055, .215, .26, .47, KCLAY, seed + 7, .0095, .0060, 1.5, .012, .0, 17)
    for row, d in ((G2[:, 0], (0, -.1, -1)), (G2[:, -1], (0, .1, -1))): fringe(b, row, d, .060, KCLAY, seed + 8, 15, .0030)
    return res(b, [[(x, y, z) for x in (-.33, .33) for y, z in ((.20, .62), (.30, .955), (.40, .93), (.46, .38), (.33, .38))]], pivot="same as the dining chair ORRA-0310 (centre of its seat at floor level): put both at one place with one yaw", view=dict(small(.66, 58, .86, .35), az=52, ground=False), close=dict(at=(.05, .33, .82), dist=.70, az=62, pitch=14), notes="Slate-blue knitted coat hung over the back of the dining chair ORRA-0310, with a red clay scarf on top. The cloth is shaped round that chair; other chairs need their own fit.")

# ------------------------------------------------------------------ balcony
RAILZ = .950
def balcony(seed):
    b = PBuf(); L = 2.0; s = lambda *k: key_seed(seed, *k); K = dict(IK, step=.4)
    beam(b, (-L / 2, 0, RAILZ - .010), (L / 2, 0, RAILZ - .010), .044, .020, GIRON, s("t"), up=Z, **dict(K, r=.005)); [beam(b, (-L / 2, 0, z), (L / 2, 0, z), .030, .012, GIRON, s("r", z), up=Z, **K) for z in (.100, RAILZ - .075)]
    n = 17
    for i in range(1, n): x = -L / 2 + L * i / n; q = i in (6, 11); w = .026 if q else .014; beam(b, (x, 0, -.004 if q else .0965), (x, 0, RAILZ - .018), w, w, GIRON, s("b", i), up=Y, **dict(K, step=.3)); (block(b, (.090, .090, .010), (x, 0, .005), mat=GIRON, seed=s("f", i), **IK), [bolt(b, (x + a * .032, c * .032, .010), (0, 0, 1), .0055, s("n", i, a, c)) for a in (-1, 1) for c in (-1, 1)]) if q else [lathe(b, [(0, -.011), (.0125, -.011), (.0155, 0), (.0125, .011), (0, .011)], (x, 0, z), Z, 12, GIRON, s("k", i, z), closed=False) for z in (.50,)]
    for e in (-1, 1): [(block(b, (.008, .070, .070), (e * (L / 2 - .004), 0, z), mat=GIRON, seed=s("w", e, z), **IK), [bolt(b, (e * (L / 2 - .008), a * .023, z + c * .023), (-e, 0, 0), .0048, s("m", e, z, a, c)) for a, c in ((-1, 1), (1, -1))]) for z in (.100, RAILZ - .040)]
    return res(b, [box_hull(-L / 2, L / 2, -.022, .022, .09, RAILZ)], pivot="middle of the opening at floor level, on the line of the railing; outside is +Y (Unreal: -Y)", view=dict(HV, az=-112, eye=1.3, fill=.76, ground=True), close=dict(at=(-.75, 0, .80), dist=.70, az=-118, pitch=10), notes="Balcony railing of green iron for an opening of 2.00 m: fixed to both reveals and on two feet. 0.95 m high, gaps of 0.10 m between the bars.")
def hung_nets(seed):
    b = PBuf(); g = np.random.default_rng(seed); top = RAILZ + .004
    for h, (xh, n_, a0, c0) in enumerate(((-.765, 9, .47, .40), (-.640, 8, .36, .46), (-.515, 9, .52, .34))):      # three skeins of net twine laid over the rail; every strand is a closed loop
        for i in range(n_):
            x = xh + (i - (n_ - 1) / 2) * .0098; w = g.uniform(.010, .034); a, c = a0 * g.uniform(.72, 1.06), c0 * g.uniform(.72, 1.06); yf, yb = .034 + .0065 * (i % 3), .034 + .0065 * ((i + 1) % 3); xl, xr = x - w / 2 + g.normal(0, .010), x + w / 2 + g.normal(0, .010); u0, u1 = x - .0024, x + .0024; zt = top + .0052 + .0040 * (i % 2)
            P = [(xl, -yf, top - .60 * a), (.5 * xl + .5 * u0, -yf, top - .25 * a), (u0, -.031, top - .028), (u0, -.013, zt), (u0, .013, zt), (u0, .031, top - .028), (xl, yb, top - .5 * c), (xl + .1 * w, yb, top - .94 * c), ((xl + xr) / 2, yb, top - c), (xr - .1 * w, yb, top - .94 * c), (xr, yb, top - .5 * c), (u1, .031, top - .028), (u1, .013, zt + .001), (u1, -.013, zt + .001), (u1, -.031, top - .028), (.5 * xr + .5 * u1, -yf, top - .25 * a), (xr, -yf, top - .60 * a), (xr - .1 * w, -yf, top - .94 * a), ((xl + xr) / 2, -yf, top - a), (xl + .1 * w, -yf, top - .94 * a), (xl, -yf, top - .60 * a)]
            tube(b, path(key_seed(seed, h, i), P, .0016, 92)[:-1], .0042, ROPE, 6, key_seed(seed, "h", h, i), closed=True)
        if h != 1: q = np.linspace(0, 2 * np.pi, 25)[:-1]; [tube(b, np.stack([xh + .047 * np.cos(q), -.040 + .0155 * np.sin(q), top - .105 - .0075 * k + .004 * np.sin(q + k)], 1), .0040, ROPE, 6, key_seed(seed, "t", h, k), closed=True) for k in range(4)]
    X0, X1 = -.22, .74; pins = (0., .37, .70, 1.); dips = (.40, .30, .34)
    def fn(u, v):
        k = max(j for j in range(3) if u >= pins[j] - 1e-9); f = (u - pins[k]) / (pins[k + 1] - pins[k]); s_ = 4 * f * (1 - f); y = -.030 - .018 * v * math.sin(u * 21 + 1) * 1 - .012 * v; drop = .020 + .085 * s_ * (1 - v) + v * (.42 + dips[k] * s_ * .62 + .05 * math.sin(u * 17)); return A([X0 + (X1 - X0) * (u + .03 * v * math.sin(u * 9)), min(y, -.027), top + .004 - drop])
    net_on(b, fn, 34, 22, seed + 40, .0016, border=(lambda t: (t, 0.), lambda t: (t, 1.)))
    for p in pins: x = X0 + (X1 - X0) * p; a = np.linspace(0, 2 * np.pi, 22); tube(b, np.stack([x + .010 * np.sin(a * 2 + p), .030 * np.cos(a), top - .012 + .024 * np.sin(a)], 1), .0040, ROPE, 7, seed + 60 + int(p * 10), closed=True)
    for i, (x, z, r) in enumerate(((-.335, .545, .050), (-.262, .515, .046))):                # floats, two colours, on a short cord
        c = A([x, -.030 - r, z]); lathe(b, [(0, -r)] + [(r * math.sin(t), -r * math.cos(t)) for t in np.linspace(.25, np.pi / 2, 7)], c, Z, 26, WHITE, seed + 70 + i, closed=False, grime=.6); lathe(b, [(r * math.sin(t), -r * math.cos(t)) for t in np.linspace(np.pi / 2, np.pi - .25, 7)] + [(0, r)], c, Z, 26, RED, seed + 80 + i, closed=False, grime=.6); tube(b, path(0, [c + Z * (r - .004), c + Z * (r + .10) + Y * .012, (x + .02, -.036, top - .02), (x + .022, -.012, top + .010), (x + .022, .012, top + .010), (x + .022, .032, top - .05)], 0, 30), .0042, ROPE, 7, seed + 90 + i)
    return res(b, [box_hull(-.84, -.40, -.05, .05, .50, .97), box_hull(-.40, .76, -.12, -.02, .25, .95)], pivot="same as the balcony railing: middle of the opening at floor level, on the line of the railing. The nets hang on the room side (-Y)", view=dict(small(.68, 56, .84, .30), az=-108, ground=False), close=dict(at=(-.30, -.05, .74), dist=.72, az=-112, pitch=8), notes="Fishing nets hung over the balcony railing to dry: three skeins of net twine, a net with real meshes tied up at four places, two floats. Fits any rail up to 45 mm wide whose top lies at 0.95 m.")

# ------------------------------------------------------------------ curtain, plants, shelf
def curtain(seed):
    b = PBuf(); g = np.random.default_rng(seed); ZT, W, H = 2.22, .92, 1.98; nf = 7; u = np.linspace(0, 1, 113); v = np.linspace(0, 1, 46); ph = g.uniform(0, 6.283, 8); G = np.zeros((len(u), len(v), 3))
    lean_ = .60 * sstep(.04, .80, v) - .16 * sstep(.80, 1., v); dv = H / (len(v) - 1); mid_ = (lean_[1:] + lean_[:-1]) / 2; out = np.r_[0, np.cumsum(np.sin(mid_)) * dv]; dn = np.r_[0, np.cumsum(np.cos(mid_)) * dv]; d = A([-.86, -.51])            # wind: angle of the cloth to the plumb line, way it goes, height it loses
    warp_ = u + .030 * np.sin(2 * np.pi * 1.7 * u + ph[0]) + .016 * np.sin(2 * np.pi * 3.3 * u + ph[1]); size = .62 + .38 * np.sin(2 * np.pi * 2.3 * u + ph[2]) * np.sin(2 * np.pi * .9 * u + ph[3])      # folds of uneven width and depth
    for j, q in enumerate(v):
        f1 = 2 * np.pi * nf * warp_ + .9 * q * np.sin(4 * u + ph[4]); f2 = np.pi * nf * warp_ + ph[5] + 1.3 * q; lo_ = float(sstep(.30, .95, np.array(q))); am = .017 + .013 * q; y = am * size * np.sin(f1) * (1 - .55 * lo_) + .040 * lo_ * np.sin(f2) + .030 * lo_ * np.sin(2.6 * u + ph[6] + 3 * q); x = .45 * am * size * np.cos(f1) * q; sp = 1 - .13 * math.sin(math.pi * min(1., q * 1.1)) + .06 * q; k = out[j] * (1 - .13 * u * q + .05 * np.sin(3.1 * u + ph[7]) * q)
        G[:, j] = np.stack([(u - .5) * W * sp + d[0] * k + x, d[1] * k + y, ZT - dn[j] - .016 * np.sin(np.pi * u) * q ** 2 + .010 * q ** 3 * np.sin(f2 * .5)], 1)
    sheet(b, G[:, ::-1], WLIN, seed, .0022, grime=.12); rail = ZT + .030; tube(b, [(-.62, 0, rail), (.62, 0, rail)], .0095, BRASS, 14, seed + 1); [rnd(b, [(0, -.012), (.013, -.008), (.017, .004), (.012, .016), (0, .020)], (e * .62, 0, rail), BRASS, seed + 2, 16, axis=X * e) for e in (-1, 1)]
    for k in range(nf + 1): i = min(int((k + .25 - ph[0] / 6.283) % (nf + 1) / nf * (len(u) - 1)), len(u) - 1); x = (k / nf - .5) * W; loop(b, (x, 0, rail - .006), .0165, .0021, X, BRASS, key_seed(seed, "r", k), 20, 6); tube(b, [(x, 0, rail - .021), (x, .002, rail - .034), (x, G[int(k / nf * (len(u) - 1)), 0, 1], ZT - .008)], .0018, BRASS, 5, key_seed(seed, "h", k))
    for e in (-1, 1): tube(b, path(0, [(e * .56, .085, rail), (e * .56, .035, rail), (e * .56, .0, rail - .010)], 0, 9), .0060, BRASS, 10, seed + 5 + e); rnd(b, [(0, 0), (.024, 0), (.024, .003), (.010, .008), (0, .008)], (e * .56, .085, rail), BRASS, seed + 7 + e, 18, axis=-Y)
    return res(b, (), pivot="on the floor under the curtain rail, middle; the wall lies 85 mm behind it at +Y, the wind blows the cloth into the room towards -Y and -X", view=dict(HV, az=-70, eye=1.35, fill=.86, ground=True), close=dict(at=(-.10, -.10, 1.95), dist=.95, az=-64, pitch=4), notes="Thin linen curtain in the wind on a brass rail with rings and two brackets. Rail 1.24 m, cloth 0.92 m wide and 1.98 m long. Still mesh; for movement use a wind function in the material or cloth simulation.")
def trailing(seed):
    b = PBuf(); P = [(.062, 0), (.066, .004), (.080, .100), (.092, .104), (.094, .128), (.090, .132)]; turned(b, P, .009, seed, TERRA, 36, .012); soil_disc(b, lambda t: 0 * t + .082, .112, seed + 1); g = np.random.default_rng(seed); pos, d, up, L = [], [], [], []
    for k in range(15):
        a = -math.pi / 2 + g.uniform(-1.9, 1.9) if k < 11 else g.uniform(0, 6.283); LL = g.uniform(.35, .95) if k < 11 else g.uniform(.10, .22); e = A([math.cos(a), math.sin(a), 0]); r = g.uniform(.02, .05); o = e * r + Z * .112
        q = [o, e * .070 + Z * (.150 + g.uniform(0, .03)), e * .110 + Z * .120, e * (.126 + .02 * g.random()) + Z * (.12 - LL * .35), e * (.120 + .03 * g.random()) + np.cross(Z, e) * g.normal(0, .05) + Z * (.12 - LL * .7), e * (.125 + .04 * g.random()) + np.cross(Z, e) * g.normal(0, .08) + Z * (.12 - LL)] if k < 11 else [o, o + e * .05 + Z * LL * .6, o + e * .10 + Z * LL]
        Q = path(key_seed(seed, k), q, .004, 26 if k < 11 else 9); limb(b, Q, np.linspace(.0026, .0010, len(Q)), ATLAS, seed + k, seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(0, .8)); T = nrm(np.gradient(Q, axis=0)); m = int(LL / .034) + 4; s = np.linspace(.10, 1, m)
        for i, t in enumerate(s): j = t * (len(Q) - 1); j0 = min(int(j), len(Q) - 2); p = Q[j0] + (Q[j0 + 1] - Q[j0]) * (j - j0); out = unit(p * A([1, 1, 0]) + e * .02); w = np.cross(T[j0], out); dd = unit(out * .75 + w * (.9 if i % 2 else -.9) - Z * g.uniform(.25, .8) + T[j0] * .2); pos.append(p + dd * .012); d.append(dd); up.append(unit(out * .8 + Z * .7)); L.append(g.uniform(.046, .078) * (1 - .45 * t * (k < 11)))
    L = A(L); pos, d, up = A(pos), A(d), A(up); spikes(b, pos - d * .013, pos + d * .010, .0011, CELL["stalk_green"], .2, .6); leaves(b, pos, d, up, L, L * .82, np.random.default_rng(seed + 3).choice([CELL["creeper"], CELL["ivy"], CELL["creeper"], CELL["succulent"]], len(L)), LEAF_HEART, .30, None, shade=.12, sway=.7)
    return res(b, [disc_hull(.094, 0, .132, 12)], pivot="under the pot, 0.10 m behind the front edge of the shelf; the shoots hang down to 0.85 m below it at -Y (Unreal: +Y)", view=dict(small(-.30, 54, .86, .25), az=-104, ground=False), close=dict(at=(0, -.10, .02), dist=.62, az=-100, pitch=12), notes="Trailing plant with heart-shaped leaves in a clay pot for a wall shelf. The shoots reach forward over the shelf edge and hang up to 0.85 m down.")
def shelf(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D = 1.10, .23; Zs = (0., .42)
    for z in Zs:
        beam(b, (-W / 2, -D / 2 - .002, z - .015), (W / 2, -D / 2 - .002, z - .015), D - .004, .030, OILED, s("b", z), up=Z, **dict(WN, r=.006))
        for x in (-.40, .40): beam(b, (x, -.006, z - .030), (x, -.006, z - .205), .034, .010, IRON, s("a", x, z), up=X, **IK); beam(b, (x, -.011, z - .035), (x, -.200, z - .035), .034, .010, IRON, s("c", x, z), up=Z, **IK); tube(b, path(0, [(x, -.012, z - .185), (x, -.070, z - .150), (x, -.130, z - .090), (x, -.170, z - .040)], 0, 13), .0075, IRON, 8, s("d", x, z)); nails(b, [(x, -.011, z - .075), (x, -.011, z - .165)], -Y, .0055, s("n", x, z), IRON)
    put_ = lambda f, p: (lambda q: b.merge(q.xform(t=A(p, float))))(f(PBuf()))
    def jar(q, P, mat, g_=None, lid_=None, sd=0): turned(q, P, .005, s("j", sd), mat); (glaze(q, profile(P), g_[0], g_[1], P[-1][1] - .008, s("g", sd), g_[2]) if g_ else None); (rnd(q, [(0, lid_ - .012), (P[-1][0] - .007, lid_ - .012), (P[-1][0] - .006, lid_ + .002), (P[-1][0] + .004, lid_ + .004), (P[-1][0] + .002, lid_ + .012), (.018, lid_ + .020), (.010, lid_ + .026), (.016, lid_ + .038), (0, lid_ + .044)], (0, 0, 0), mat, s("l", sd), 32) if lid_ else None); return q
    y = -.118; top = Zs[1]; put_(lambda q: jar(q, [(.056, 0), (.062, .006), (.070, .060), (.069, .150), (.058, .182), (.052, .196), (.056, .204)], CREAM, None, .204, 1), (-.08, y, top)); put_(lambda q: (jar(q, [(.045, 0), (.050, .005), (.062, .060), (.060, .120), (.044, .170), (.040, .195), (.047, .212)], SLATEB, None, None, 2), tube(q, path(0, [(.043, 0, .195), (.078, 0, .190), (.088, 0, .140), (.0585, 0, .085)], 0, 18), .0075, SLATEB, 10, s("h")))[0] or q, (.115, y, top))
    def olives(q): r, H = .043, .118; lathe(q, [(0, 0), (r - .002, 0), (r, .003), (r, H - .022), (r - .008, H - .010), (r - .008, H), (r - .0115, H), (r - .0115, H - .011), (r - .0035, H - .024), (r - .0035, .006), (0, .006)], (0, 0, 0), Z, 30, GLASS, s("o"), closed=False, grime=.05); pile(q, s("op"), in_oval(r - .005, r - .005), (-r, r, -r, r), 70, [("plum", .0105, 1)], .0065, H - .026, 0., nseg=6, stem=False, tries=30); lathe(q, [(0, H + .001), (r - .005, H + .001), (r - .004, H + .015), (0, H + .016)], (0, 0, 0), Z, 26, TIMBER, s("k"), closed=False); return q
    put_(olives, (.270, y, top)); [dish_bowl(b, (-.36, y - .002, .034 * i), .098 - .004 * i, .052, s("w", i)) for i in range(3)]; dish_bowl(b, (-.115, y, 0), .064, .058, s("w", 9), SLATEB)
    put_(lambda q: jar(q, [(.034, 0), (.038, .004), (.046, .040), (.042, .070), (.032, .082), (.036, .092)], TERRA, None, None, 5), (.02, y, 0)); put_(lambda q: (rnd(q, [(0, 0), (.058, 0), (.062, .004), (.064, .088), (.067, .092), (.063, .092), (.060, .086), (.058, .006), (0, .006)], (0, 0, 0), CUP, s("cu"), 36), tube(q, path(0, [(.062, 0, .070), (.092, 0, .078), (.100, 0, .052), (.0625, 0, .024)], 0, 16), .0050, CUP, 9, s("ch")))[0] and q or q, (.165, y, 0)); dish_bowl(b, (.345, y, 0), .072, .050, s("w", 11), CREAM)
    return res(b, [box_hull(-W / 2, W / 2, -D, 0, z - .030, z) for z in Zs] + [box_hull(-.47, .42, -.21, -.02, 0, .13), box_hull(-.16, .33, -.20, -.03, Zs[1], Zs[1] + .25)], pivot="at the wall face (y = 0), middle, top of the lower board; hang it 1.35 m above the floor. The front looks to -Y (Unreal: +Y)", view=dict(small(.25, 58, .84, .10), az=-108, ground=False), close=dict(at=(.10, -.10, .52), dist=.72, az=-100, pitch=8), notes="Two wall shelves on iron brackets with the ware of the kitchen: lidded jar, blue jug, glass of olives, stacked bowls, clay pot, copper pot. The left end of both boards is free for the trailing plant.")
def dish_bowl(b, c, R, H, seed, mat=CREAM): return rnd(b, [(0, .004), (R * .40, .004), (R * .42, 0), (R * .50, 0), (R * .53, .005), (R * .80, H * .42), (R * .96, H * .84), (R, H), (R * .985, H + .002), (R * .94, H * .86), (R * .77, H * .46), (R * .46, .012), (0, .010)], c, mat, seed, 36, grime=.2)

ROWS = [
    (311, "WindowSeat_Bench1m6", seat), (311, "WindowSeat_CushionPair", cushions), (91, "NetMending_NetAndShuttle", mending), (91, "NetMending_TwineBall", ball_piece), (294, "Mug_BlueGlazeRun", mug), (288, "BreadBoard_TornLoaf", broken_loaf), (317, "Jar_DriedLavender", lavender_jar),
    (319, "Boots_WorkPairLaced", boots), (310, "ChairBack_CoatAndScarf", coat_chair), (36, "BalconyRailing_Iron2m", balcony), (91, "BalconyRailing_NetsDrying", hung_nets), (314, "Curtain_LinenInTheWind", curtain), (273, "ShelfPot_TrailingHeartLeaf", trailing), (298, "WallShelf_KitchenWare", shelf),
]
