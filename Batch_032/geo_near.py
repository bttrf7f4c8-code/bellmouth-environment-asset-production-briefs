"""ORRA-0621 to 0640: compact forms for path edges and small gardens."""
from geo_base import *

def one(f, x, y): return float(f(np.array([[float(x)]]), np.array([[float(y)]]))[0, 0])

def lay_paint(seed, per=None, top=99., damp=.45):
    """Vertex colour for layered rock: damp foot, water streaks, moss on ledges."""
    def f(V, N, cav, C):
        n = pn(V, 1.1, seed, 3, per); up = np.clip(N[:, 2], 0, 1); C[:, 0] = np.clip(damp - V[:, 2] * .35, 0, .5) + .35 * sstep(.15, .5, pn(V * (1, 1, .12), 1.5, seed + 1, 2, per)); C[:, 1] = up * (.42 + .9 * n) + .22 * sstep(.05, .5, n) * (V[:, 2] < 1.); return C
    return f

# ---------------------------------------------------------------- low cliff family: 0621 plain, 0627 ledge, 0628 cave cell
LC_L, LC_H, LC_D = 4., 3., 2.
def lc_bed(x, z): return z - .10 + .05 * pn2(x, 0 * np.asarray(x, float), .5, 6210, 1, LC_L) + .025 * pn2(x, z, .9, 6211, 2, LC_L)

def lc_front(x, z):
    """Face line of the 3 m cliff; identical at x = 0 and x = 4."""
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); zb = lc_bed(x, z); J = np.array([.62, 1.55, 2.35, 3.38]); o = np.array([.0, .24, -.04, .10]); xp = x % LC_L; B = np.full(x.shape, .10)
    for a, s in zip(J, np.diff(np.r_[.10, o])): B = B + s * (.5 + .5 * np.tanh((xp - a - .06 * np.sin(z * 2.1 + a)) / .035))
    return .26 + B + .09 * np.maximum(z, 0) + .16 * sstep(1.14, 1.20, zb) - bed_relief(x, zb, 621, LC_L, amp=.27, fallen=.12, sp=(1.7, 4.2)) + .07 * pn2(x, z, .8, 6212, 2, LC_L)

def lc_top(x, y, yf): return LC_H - .20 * np.exp(-np.maximum(y - yf, 0) / .16) + .04 * pnoise_xy(x + 0 * y, y + 0 * x, LC_L, 5, 6213) * sstep(LC_D, LC_D - .7, y)

def lc_solid(b, fld, lo_y, yb, seed, floor=None, keep=None, vox=4 / 118):
    m = lambda c, n: ((n[:, 2] > .55) & (c[:, 2] > LC_H - .32)) | ((n[:, 2] > .86) & (pn(c, .9, 6218, 2, LC_L) > .10) & (c[:, 2] > 1.1)); mats = (CLIFF, GRASS) if floor is None else (CLIFF, GRASS, GRAVEL); mf = m if floor is None else (lambda c, n: np.where(floor(c, n), 2, m(c, n)))
    solid(b, fld, (-7 * vox, lo_y, -.44), (LC_L + 7 * vox, yb, LC_H + .22), vox, mats, mf, lambda V: lc_bed(V[:, 0], V[:, 2]), lambda V, N: rough(V, LC_L, .62, 6214), lay_paint(6216, LC_L), keep=keep, seed=seed, hold=(0., LC_L)); V = verts(b)
    end_sheets(b, fld, [(0., -1), (LC_L, 1)], (lo_y, -.44), (yb, LC_H + .16), CLIFF); prism(b, rect(0, LC_L, -.44, LC_H - .02), frame((LC_L, yb - .01, 0), (0, 1, 0)), .01, CLIFF, back=False); return V

LC_CON = [("start", (0, .4, 0), (-1, 0, 0)), ("end", (4, .4, 0), (1, 0, 0)), ("cliff top", (2, 2, 3), (0, 1, 0))]
LC_KW = dict(module=(4, 0, 0), tiles=("x",), sharp=80., grid=1.)

def low_cliff(seed):
    b = Buf()
    def fld(X, Y, Z): f = lc_front(X[:, 0], Z[0])[:, None, :]; return np.maximum((f - Y) * .8, Z - lc_top(X, Y, f))
    V = lc_solid(b, fld, -.40, LC_D, seed); r = np.random.default_rng(seed)
    for q in range(8): s = [.46, .38][q] if q < 2 else r.uniform(.10, .26); x = [1.1, 3.0][q] if q < 2 else r.uniform(.5, 3.5); rock(b, (x, .06 - r.uniform(0, .14), -.02), (s, s * .7, s * r.uniform(.4, .6)), key_seed(seed, q), planes=6, tilt=.2, moss=.4, wet=.15, bevel=.045, edge=.10)
    return dict(buf=b, clips=tile_clips(0, LC_L), hulls=cells_hulls(V, np.linspace(0, LC_L, 4), [-.4, 1.1, LC_H], LC_D), pivot="start of the run (x = 0), z = 0 at the foot; face at about y = 0.3, rock runs back to y = 2 and 0.4 m below grade", connections=LC_CON, view=dict(az=-114, ground_z=0., target_z=1.4), close=dict(at=(1.6, .3, 1.2), dist=2.4, pitch=8, az=-110),
        notes="3 m cliff for path cuttings, four metres long. Mixes in any order with ORRA-0627 and ORRA-0628, which have the same end profile. Rubble stays within 0.3 m of the face, so a path can run directly beside it.", **LC_KW)

def drip_ledge(seed):
    """The hard cap bed runs out over the path; joints cut it into three roof blocks of unequal reach."""
    b = Buf(); LJ = np.array([.62, 1.30, 2.42, 3.34]); LO = np.array([0., .82, 1.22, .95, 0.])
    def fr(x, z):
        x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); f = lc_front(x, z); zb = lc_bed(x, z); j = np.searchsorted(LJ, x % LC_L); under = 2.30 + np.array([0, .05, .0, .07, 0])[j]; reach = LO[j] + .10 * np.sin(x * 2.7) * (LO[j] > 0) + .05 * pn2(x, z, 1.4, 6270, 2, LC_L); gap = np.abs((x % LC_L)[..., None] - LJ).min(-1); cr = .07 * np.exp(-(gap / .016) ** 2) * (zb > 2.2)
        lip = np.where(LO[j] > 0, f.mean() * 0 + .40 - reach + .05 * np.exp(-((zb - 2.62) / .03) ** 2) + .09 * np.exp(-np.maximum(zb - under, 0) / .05), f); w = sstep(under - .015, under + .015, zb) * (LO[j] > 0); return f * (1 - w) + np.minimum(lip, f) * w + cr
    def fld(X, Y, Z): f = fr(X[:, 0], Z[0])[:, None, :]; return np.maximum((f - Y) * .7, Z - lc_top(X, Y, f))
    V = lc_solid(b, fld, -1.16, LC_D, seed); r = np.random.default_rng(seed)
    for q in range(6): s = r.uniform(.10, .30); rock(b, (r.uniform(.5, 3.5), .08 - r.uniform(0, .12), -.02), (s, s * .7, s * .5), key_seed(seed, q), planes=6, tilt=.2, moss=.5, wet=.4, bevel=.045, edge=.10)
    up = V[(V[:, 2] > 2.2) & (V[:, 1] < 1.0)]; H = cells_hulls(V[V[:, 2] < 2.15], np.linspace(0, LC_L, 4), [-.4, 1.1, 2.2], LC_D) + [support(up[(up[:, 0] >= a) & (up[:, 0] <= c)]) for a, c in ((.6, 1.32), (1.28, 2.44), (2.40, 3.36))] + [box_hull(0, LC_L, .55, LC_D, 2.15, 2.92)]
    return dict(buf=b, clips=tile_clips(0, LC_L), hulls=H, pivot="start of the run (x = 0), z = 0 at the foot; same line and end profile as ORRA-0621, roof blocks reach out to about y = -0.9", connections=LC_CON + [("sheltered path", (2, -.3, 0), (0, -1, 0))], view=dict(az=-122, ground_z=0., target_z=1.4), close=dict(at=(1.9, -.2, 2.1), dist=2.8, pitch=-6, az=-125),
        notes="A path can run dry under the ledge: about 2.3 m clear height, roof reach 0.8 to 1.2 m. Hang ferns or a lamp from the joints.", **LC_KW)

def cave_cell(seed):
    b = Buf(); YB = 3.3
    def void(X, Y, Z):
        x, z = np.broadcast_arrays(X[:, 0], Z[0]); _, _, h, _ = bed_lookup(lc_bed(x, z)); xc = 2.02 + .06 * np.sin(Y * 1.9); w = (.62 + .16 * (.55 - h) + .07 * pn2(x, z, 1.2, 6281, 2))[:, None, :] + .34 * sstep(.75, 1.6, Y); roof = 2.18 - .05 * np.maximum(Y - .6, 0) + .05 * pnoise_xy(X + 0 * Y, Y + 0 * X, 8., 9, 6282); r = .30; dx, dz = np.abs(X - xc) - (w - r), Z - (roof - r); q = np.hypot(np.maximum(dx, 0), np.maximum(dz, 0)) + np.minimum(np.maximum(dx, dz), 0) - r
        return np.maximum(np.maximum(q, .04 + .02 * np.maximum(Y, 0) + .02 * pnoise_xy(X + 0 * Y, Y + 0 * X, 8., 12, 6283) - Z), Y - 2.75 + .35 * (np.abs(X - xc) / .9) ** 2 + .25 * np.maximum(Z - 1.1, 0))
    def fld(X, Y, Z): f = lc_front(X[:, 0], Z[0])[:, None, :]; return np.maximum(np.maximum((f - Y) * .8, Z - lc_top(X, np.minimum(Y, LC_D), f)), -void(X, Y, Z))
    V = lc_solid(b, fld, -.40, YB, seed, floor=lambda c, n: (n[:, 2] > .75) & (c[:, 2] < .32) & (np.abs(c[:, 0] - 2.02) < 1.1) & (c[:, 1] > .1)); r = np.random.default_rng(seed); wet = b.C[0]; ins = sstep(.6, 1.6, V[:len(wet), 1]) * (np.abs(V[:len(wet), 0] - 2) < 1.15) * (V[:len(wet), 2] < 2.5); wet[:, 0] = np.maximum(wet[:, 0], .6 * ins); wet[:, 1] *= 1 - ins
    for q in range(9): s = r.uniform(.12, .34); x = [r.uniform(.35, 1.1), r.uniform(2.95, 3.6)][q % 2]; rock(b, (x, .05 - r.uniform(0, .2), -.02), (s, s * .7, s * .55), key_seed(seed, q), planes=6, tilt=.2, moss=.4, wet=.2, bevel=.045, edge=.10)
    for q, (x, y, s) in enumerate(((1.30, 2.0, .26), (2.72, 1.75, .20), (2.55, 2.25, .13), (1.45, 1.5, .11))): rock(b, (x, y, .05), (s, s * .8, s * .5), key_seed(seed, "in", q), planes=6, wet=.6, moss=0, edge=.08)
    F = V[V[:, 1] < 1.2]; H = cells_hulls(F[F[:, 0] < 1.36], [0, 1.34], [-.4, 1.1, 2.25], .9) + cells_hulls(F[F[:, 0] > 2.7], [2.72, 4.], [-.4, 1.1, 2.25], .9) + cells_hulls(F, [0, 1.35, 2.7, 4.], [2.30, LC_H], YB) + [box_hull(0, 1.02, .85, YB, -.3, 2.4), box_hull(3.02, 4., .85, YB, -.3, 2.4), box_hull(.95, 3.1, 2.72, YB, -.3, 2.4), [(x, y, z) for x in (1.0, 3.05) for y, z in ((-.1, -.2), (-.1, .03), (2.8, .10), (2.8, -.2))]]
    return dict(buf=b, clips=tile_clips(0, LC_L), hulls=H, pivot="start of the run (x = 0), z = 0 at the foot; same line and end profile as ORRA-0621, shell runs back to y = 3.3", connections=LC_CON + [("cave mouth", (2.02, .3, .03), (0, -1, 0))], view=dict(az=-104, ground_z=0., target_z=1.4), close=dict(at=(2.02, 1.0, 1.1), dist=3.2, pitch=2, az=-95, lens=32),
        notes="One-person cell: mouth about 1.1 m wide and 2.1 m high, chamber about 1.8 m wide and 2.6 m deep. Room for a store, a spring or a lamp.", **LC_KW)

# ---------------------------------------------------------------- single rocks and rock groups
def basalt_steps(seed):
    b = Buf(); cells = periodic_cells(4.4, .43, 622, relax=5); A3 = [[], [], []]; ck = []
    for poly, i in cells:
        c = poly_centroid(poly); rr = np.random.default_rng(key_seed(622, i)); yy = c[1] + .10 * math.sin(2.3 * c[0]); ax = abs(c[0] + .08 * math.sin(3 * c[1]))
        if yy < -.78 or yy > .84 or ax > 1.55 + rr.uniform(-.2, .15): continue
        k = int(np.clip((yy + .78) // .54, 0, 2)); cheek = ax > .98
        if cheek and rr.random() < .22 and k == 0: continue
        h = .22 * (k + 1) + (rr.uniform(.10, .52) * (1.2 if k else .5) if cheek else rr.uniform(-.012, .012)); A = column(b, inset_poly(poly, rr.uniform(.003, .008)), -.35, h, key_seed(622, i, "c"), wet=.2 if k == 0 else .05, moss=.55 if cheek else .15, top_tilt=.16 if cheek else .035); (ck if cheek else A3[k]).append(A)
    r = np.random.default_rng(seed)
    for q in range(9): s = r.uniform(.07, .20); sd = r.choice([-1, 1]); rock(b, (sd * r.uniform(.9, 1.6), -.95 - r.uniform(-.1, .15), 0), (s, s * .8, s * .6), key_seed(seed, q), BROCK, planes=8, moss=.3, edge=.09)
    S = [np.concatenate(a) for a in A3 if a]; H = [support(np.c_[a[:, :2], np.minimum(a[:, 2], .22 * (k + 1))]) for k, a in enumerate(S)]; K = np.concatenate(ck)
    for sd in (-1, 1): m = K[K[:, 0] * sd > 0]; H.append(support(m))
    return dict(buf=b, hulls=H, sharp=40., grid=.25, pivot="centre of the flight at the lower path (z = 0); climbs towards +Y to z = 0.66 at y = 0.85", connections=[("lower path", (0, -.85, 0), (0, -1, 0)), ("upper path", (0, .85, .66), (0, 1, 0))], view=dict(ground_z=0., az=-116, target_z=.4), close=dict(at=(0, -.3, .3), dist=2., pitch=24, az=-115), notes="Column stumps make three natural steps of 0.22 m, about 1.9 m wide between taller side columns. All treads can be walked.")

def seat_stone(seed):
    b = Buf()
    def fld(X, Y, Z):
        X3, Y3, Z3 = np.broadcast_arrays(X, Y, Z); bend = .10 * X3 * X3; ex = superell(X3 * (1 + .06 * np.sin(2 * X3)), Y3 - bend + .03, .74 - .05 * Y3, .345, 2.7) + .13; ez = np.abs(Z3 - .13 - .025 * X3) - .33 + .13; d = np.hypot(np.maximum(ex, 0), np.maximum(ez, 0)) + np.minimum(np.maximum(ex, ez), 0) - .13; m = np.abs(d) < .2; Q = np.stack([X3, Y3, Z3], -1)[m]; w = np.zeros(d.shape)
        w[m] = .035 * fbm3(Q * (1.5, 1.5, 2.4), 6231, 2) + .014 * np.abs(noise3(Q * (1., 1., 13.), 6232)) + .07 * np.exp(-((Q[:, 2] - .06) / .075) ** 2) + .035 * np.exp(-((Q[:, 0] - .12) / .34) ** 2 - ((Q[:, 1] + .02) / .19) ** 2) * (Q[:, 2] > .3) + .035 * sstep(.05, .40, fbm3(Q * (3.2, 3.2, 6.), 6233, 3)) * sstep(.12, .2, Q[:, 2]) * sstep(.42, .34, Q[:, 2]) * (Q[:, 1] < 0); return d + w
    def paint(V, N, cav, C): n = pn(V, 2.6, 6234, 3); seat = np.exp(-((V[:, 0] - .1) / .42) ** 2 - (V[:, 1] / .24) ** 2) * (V[:, 2] > .3); C[:, 1] = np.clip(N[:, 2], 0, 1) * .5 * sstep(-.05, .4, n) * (1 - seat) + .35 * (V[:, 2] < .10); C[:, 2] = np.clip(C[:, 2] + .25 * (V[:, 2] < .12), 0, 1); C[:, 3] = .62; return C
    solid(b, fld, (-.95, -.55, -.24), (.95, .62, .60), .017, (LIME,), None, None, lambda V, N: .005 * pn(V, 9, 6235, 2) + .006 * pn(V, 3.4, 6236, 2), paint, seed=seed); V = verts(b)
    return dict(buf=b, hulls=[support(V)], sharp=85., grid=.25, pivot="base centre at ground, buried 0.2 m; front faces -Y", view=dict(ground_z=0., az=-116), close=dict(at=(0, -.15, .3), dist=1.3, pitch=16, az=-110), connections=[("seat", (.1, -.02, .43), (0, -1, 0))], notes="Low flat-topped stone at seat height (0.43 m), hollowed by wind and use. Room for two people.")

def edge_stones(seed):
    b = Buf(); r = np.random.default_rng(seed); big = []; x = -1.0; q = 0
    while x < .98:
        s = r.uniform(.24, .52); s = min(s, 1.02 - x + .04); W = rock(b, (x + s / 2, r.uniform(-.05, .05), 0), (s * .98, r.uniform(.24, .36), r.uniform(.16, .34)), key_seed(seed, q), LIME, R=rot("z", r.uniform(-.16, .16)) @ rot("x", r.uniform(-.12, .12)), planes=9, edge=.07, bevel=.04, moss=.4, sink=.26); big.append(W); x += s + r.uniform(-.01, .05); q += 1
    for k in range(15): s = r.uniform(.04, .12); sd = 1 if r.random() < .75 else -1; rock(b, (r.uniform(-.95, .95), sd * r.uniform(.16, .36), 0), (s, s * .75, s * r.uniform(.4, .8)), key_seed(seed, "s", k), LIME, planes=8, edge=.05, bevel=.05, moss=.3)
    return dict(buf=b, hulls=[support(w) for w in big], sharp=38., grid=.25, pivot="middle of the row at ground; the path lies on the -Y side", connections=[("start", (-1, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0))], view=dict(ground_z=0., az=-112), close=dict(at=(-.2, 0, .12), dist=1.4, pitch=20, az=-110), notes="A 2 m row of angular stones that keeps feet and cart wheels off a verge. Turn it by 180 degrees for variety; loose chips lie on the garden side.")

def scree_tongue(seed):
    b = Buf(); r = np.random.default_rng(seed); A0 = math.tan(math.radians(34)); ap = 1.9
    def hz(X, Y): hw = .34 + .62 * np.maximum(ap - Y, 0); fan = np.clip(1 - (np.abs(X - .12 * np.sin(2 * Y)) / hw) ** 2.4, 0, 1); w = pnoise_xy(X, Y, 6., 9, 6251, 3); return (np.maximum(Y - .12 - .22 * w, -.2) * A0) * fan - .22 * (1 - fan) + .05 * w - .04
    terrain(b, -1.7, 1.7, -.2, ap, .06, hz, (GRAVEL,), None, lambda V, N, cav, C: np.stack([.2 + 0 * cav, .2 * sstep(.1, .5, pn(V, .9, 6252, 2)), .35 + .3 * cav, .4 + 0 * cav], 1), skirt=.2); placed = []; big = []; t = 0
    while len(placed) < 78 and t < 4000:
        t += 1; y = r.uniform(-.25, ap - .12) if t > 24 else r.uniform(-.25, .5); f = np.clip(y / ap, 0, 1); s = (.52 - .40 * f ** .7) * r.random() ** (1.3 if t > 24 else .5) + .07; hw = .40 + .62 * (ap - y); x = r.uniform(-hw, hw)
        if any((x - q[0]) ** 2 + (y - q[1]) ** 2 < (.42 * (s + q[2])) ** 2 for q in placed): continue
        placed.append((x, y, s)); z = one(hz, x, y) if y > -.2 else -.1; W = rock(b, (x, y, max(z, -.03)), (s, s * r.uniform(.62, .9), s * r.uniform(.32, .6)), key_seed(seed, t), CLIFF, R=rot("x", .45 + r.uniform(-.3, .3)) @ rot("y", r.uniform(-.3, .3)) @ rot("z", r.uniform(0, 6.283)), planes=6, bevel=.04, edge=max(.07, s * .2), moss=.3 if f < .5 else .08, sink=.3)
        if s > .40: big.append(W)
    H = [[(x, y, z) for x, y, z in ((-1.35, 0, -.15), (1.35, 0, -.15), (-.45, ap, -.15), (.45, ap, -.15), (-.36, ap, 1.12), (.36, ap, 1.12))]] + [support(w) for w in big[:6]]
    return dict(buf=b, hulls=H, sharp=42., grid=.5, pivot="centre of the toe at ground (x = 0, y = 0); the tongue climbs towards +Y to z = 1.15 at y = 1.9", connections=[("toe", (0, 0, 0), (0, -1, 0)), ("cliff contact", (0, 1.9, 1.15), (0, 1, 0))], view=dict(ground_z=0., az=-114, target_z=.45), close=dict(at=(-.2, .3, .25), dist=1.7, pitch=16, az=-112), notes="Narrow fan below one gully, for the foot of the 3 m cliff (ORRA-0621). Sweeps about 3 m wide; the path stays open 0.4 m in front of the toe.")

def leaning_slab(seed):
    """Shelter for one: a fallen slab leans on an upright block."""
    b = Buf(); r = np.random.default_rng(seed); a = math.radians(47)
    blk = rock(b, (.92, .05, 0), (.86, 1.55, 1.95), key_seed(seed, "blk"), CLIFF, R=rot("z", .10) @ rot("y", -.04), planes=7, bevel=.05, edge=.11, amp=.010, moss=.45, sink=.12, strat_z=.1)
    sl = rock(b, (0, 0, 0), (2.60, 1.80, .30), key_seed(seed, "slab"), CLIFF, R=rot("z", -.06) @ rot("y", -a) @ rot("z", .08), planes=5, bevel=.045, edge=.12, amp=.010, moss=.55, sink=0., strat_z=2.3); lo = sl[sl[:, 0] < sl[:, 0].min() + .25]; d = np.array([-1.12 - lo[:, 0].mean(), 0., -.20 - sl[:, 2].min()]); b.V[-1] = b.V[-1] + d; sl = sl + d
    ws = [rock(b, p, s, key_seed(seed, "w", q), CLIFF, R=rot("z", z), planes=7, bevel=.05, edge=.10, moss=.35, sink=.2) for q, (p, s, z) in enumerate((((-1.35, -.25, 0), (.42, .62, .34), .2), ((-1.30, .55, 0), (.34, .44, .26), -.3), ((.05, .86, 0), (.72, .34, .62), .1), ((.42, .72, 0), (.46, .34, .95), -.1), ((-.45, .92, 0), (.55, .30, .40), .2)))]
    seat = rock(b, (.30, .42, 0), (.62, .40, .46), key_seed(seed, "seat"), CLIFF, R=rot("z", .05), planes=5, bevel=.05, edge=.09, moss=.05, sink=.12)
    for q in range(12): s = r.uniform(.05, .17); an = r.uniform(3.4, 6.0); rock(b, (1.25 * math.cos(an), -.35 + .75 * math.sin(an), 0), (s, s * .8, s * .55), key_seed(seed, q), CLIFF, planes=7, moss=.3, edge=.07)
    return dict(buf=b, hulls=[support(blk), support(sl)] + [support(w) for w in ws] + [support(seat)], sharp=42., grid=.25, pivot="middle of the shelter opening at ground; opening faces -Y", connections=[("opening", (0, -.8, 0), (0, -1, 0))], view=dict(ground_z=0., az=-112, target_z=.8), close=dict(at=(.0, .1, .6), dist=2.4, pitch=6, az=-98), notes="Three-sided space under a slab that leans at 47 degrees, dry on the floor, with a seat stone at the back. A body can crouch or sit in it; it is not a passage.")

# ---------------------------------------------------------------- soil and ground
BT_L = 3.
def bank_turf(seed):
    b = Buf(); vox = 3 / 107; top = 1.02; L = BT_L; lap = lambda x: .5 + .5 * np.sin(2 * np.pi * x / L + 1.1)
    def yf(x, z): x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); w = pn2(x, 0 * z, .7, 6261, 2, L); return .34 + .16 * w + .10 * lap(x) + .20 * np.maximum(z, 0) + .17 * np.exp(-((z - .30) / .17) ** 2) + .05 * np.abs(pn2(x, z * .2, 2.6, 6262, 2, L)) * sstep(.35, .5, z) - (.17 + .10 * w) * sstep(.80, .87, z + .04 * pn2(x, z, 2., 6263, 1, L)) - .22 * sstep(.14, -.06, z) + .03 * pn2(x, z, 3.2, 6264, 2, L)
    def fld(X, Y, Z): f = yf(X[:, 0], Z[0])[:, None, :]; return np.maximum((f - Y) * .85, Z - (top - .09 * np.exp(-np.maximum(Y - f, 0) / .08) + .035 * pnoise_xy(X + 0 * Y, Y + 0 * X, L, 5, 6265) * sstep(1.4, 1.0, Y)))
    def paint(V, N, cav, C): C[:, 0] = np.clip(.55 - V[:, 2] * .8, .05, .6); C[:, 1] = .35 * sstep(.05, .4, pn(V, 1.6, 6266, 3, L)) * (V[:, 2] < .5) + .35 * (V[:, 2] > .85); return C
    solid(b, fld, (-7 * vox, -.10, -.36), (L + 7 * vox, 1.4, top + .12), vox, (EARTH, GRASS), lambda c, n: (c[:, 2] > .84) & (n[:, 2] > .25), None, lambda V, N: .008 * pn(V, 7, 6267, 2, L) + .012 * np.abs(pn(V, 3, 6268, 2, L)), paint, seed=seed); V = verts(b); end_sheets(b, fld, [(0., -1), (L, 1)], (-.10, -.36), (1.38, top + .08), EARTH); r = np.random.default_rng(seed)
    for q in range(13): x = r.uniform(.25, L - .25); z = r.uniform(.12, .62); s = r.uniform(.07, .24); rock(b, (x, float(yf(x, z)) + .02, z), (s, s * .8, s * .7), key_seed(seed, q), LIME, planes=8, moss=.3, edge=.07, sink=.5, wet=.2)
    for q in range(9): x = r.uniform(.3, L - .3); f = float(yf(x, .80)); D = r.uniform(.12, .34); root(b, [(x, f + .12, .84), (x + .02, f - .04, .80), (x + r.uniform(-.08, .08), f - .06, .80 - D * .5), (x + r.uniform(-.12, .12), f + .02, .80 - D)], r.uniform(.005, .013), .002, key_seed(seed, "rt", q), 1, 1)
    for q, (x, s) in enumerate(((.8, .30), (1.9, .22))): rock(b, (x, .02, 0), (s, s * .7, s * .5), key_seed(seed, "sod", q), GRASS, planes=8, amp=.04, bevel=.09, edge=.07, tilt=.4, moss=.5, grime=.8)
    return dict(buf=b, clips=tile_clips(0, L), hulls=cells_hulls(V, [0, 1.5, L], [-.3, top], 1.4, 12), module=(3, 0, 0), tiles=("x",), sharp=80., grid=.5, pivot="start of the run (x = 0), z = 0 at the foot; face near y = 0.4, turf top z = 1.0 from about y = 0.5 to 1.4", connections=[("start", (0, .4, 0), (-1, 0, 0)), ("end", (3, .4, 0), (1, 0, 0)), ("bank top", (1.5, 1.4, 1.0), (0, 1, 0))], view=dict(ground_z=0., az=-114, target_z=.45), close=dict(at=(1.2, .3, .55), dist=1.6, pitch=8, az=-108), notes="One metre bank beside a brook path: turf edge, washed-out hollow, field stones and fine roots. Repeats every 3 m.")

TS4 = 4.
def tstep_field(X, Y, Z, L=TS4):
    d = None
    for k in range(3):
        z0 = .35 * k; y0 = .22 + .60 * k; x, z = np.broadcast_arrays(X[:, 0], Z[0]); zz = z - z0; w = pn2(x, 0 * z, .6, 6301 + k, 2, L); xs = (x + k * 1.37) % L; J = np.array([.55, 1.35, 2.05, 2.9, 3.6]); O = np.array([.05, -.03, .04, -.05, .02, .05]); j = np.searchsorted(J, xs); gap = np.abs(xs[..., None] - J).min(-1); f = y0 + .10 * w + O[j] + .05 * np.exp(-(gap / .022) ** 2) + .05 * np.clip(zz, -.2, .4) - .03 * pn2(x, z, 2.4, 6305 + k, 2, L) + .03 * np.exp(-np.maximum(.35 - zz, 0) / .03); f = f[:, None, :]
        t = z0 + .35 + .012 * (Y - y0) - .03 * np.exp(-np.maximum(Y - f, 0) / .03) + .016 * pnoise_xy(X + 0 * Y, Y + 0 * X, L, 9, 6308) * sstep(2., 1.8, Y); e = np.maximum((f - Y) * .85, Z - t); d = e if d is None else np.minimum(d, e)
    return d

def ts_mats(c, n): return np.where((n[:, 2] > .55) & (np.abs(pn(c, 1.2, 6309, 2, TS4)) < .9) & (((c[:, 1] - .22) % .60) > .16 + .05 * pn(c, 2., 6310, 2, TS4)), np.where((np.abs(pn(c * (1, 1, 0), .8, 6311, 2, TS4)) < .11), 2, 1), 0)
def ts_paint(V, N, cav, C): n = pn(V, 1.6, 6312, 3, TS4); up = np.clip(N[:, 2], 0, 1); C[:, 0] = .12 + .2 * (up < .5); C[:, 1] = np.where(up > .5, .3 + .5 * n, .4 * sstep(-.05, .4, n)); return C

def turf_steps(seed):
    b = Buf(); vox = 4 / 143; solid(b, tstep_field, (-7 * vox, -.08, -.34), (TS4 + 7 * vox, 2., 1.2), vox, (CLIFF, GRASS, EARTH), ts_mats, lambda V: V[:, 2] + 1.36, lambda V, N: rough(V, TS4, .22, 6313), ts_paint, seed=seed); end_sheets(b, tstep_field, [(0., -1), (TS4, 1)], (-.08, -.34), (1.98, 1.18), EARTH); r = np.random.default_rng(seed)
    for q in range(10): k = q % 3; s = r.uniform(.05, .13); rock(b, (r.uniform(.3, 3.7), .16 + .60 * k - r.uniform(0, .05), .35 * k), (s, s * .8, s * .55), key_seed(seed, q), planes=7, moss=.5, edge=.06)
    return dict(buf=b, clips=tile_clips(0, TS4), hulls=[box_hull(0, TS4, .26 + .60 * k, 2., -.3 if k == 0 else .35 * k - .05, .35 * (k + 1) - .01) for k in range(3)], module=(4, 0, 0), tiles=("x",), sharp=80., grid=.5, pivot="start of the run at the lower grade (x = 0, y = 0, z = 0); climbs 1.05 m over 2 m towards +Y", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0)), ("upper grade", (2, 2, 1.05), (0, 1, 0))], view=dict(ground_z=0., az=-116, target_z=.45), close=dict(at=(1.6, .4, .4), dist=1.9, pitch=18, az=-112), notes="Three ledges of 0.35 m that a body can climb anywhere along the run (step limit 0.45 m). Garden or path-side size of ORRA-0130; ORRA-0639 closes the open end.")

def turf_steps_end(seed):
    b = Buf(); vox = 4 / 143; W = 2.
    def fld(X, Y, Z): d = tstep_field(X, Y, Z); w = sstep(.15, 1.75, X + .12 * pnoise_xy(X + 0 * Y, Y + 0 * X, TS4, 6, 6391)); sl = (Z - (Y * .525 + .035 * pnoise_xy(X + 0 * Y, Y + 0 * X, TS4, 9, 6392) * np.sin(np.pi * np.clip(Y / 2, 0, 1)))) * .88; return np.minimum(d + .55 * w, sl + .45 * (1 - w))
    solid(b, fld, (-7 * vox, -.08, -.34), (W + 7 * vox, 2., 1.2), vox, (CLIFF, GRASS, EARTH), lambda c, n: np.where((c[:, 0] > .45) & (n[:, 2] > .62), 1, ts_mats(c, n)), lambda V: V[:, 2] + 1.36, lambda V, N: rough(V, TS4, .22, 6313), ts_paint, seed=630); end_sheets(b, fld, [(0., -1), (W, 1)], (-.08, -.34), (1.98, 1.18), EARTH); r = np.random.default_rng(seed)
    for q in range(8): s = r.uniform(.10, .30); x = r.uniform(.45, 1.5); y = r.uniform(.2, 1.7); rock(b, (x, y, y * .525 + .02), (s, s * .8, s * .55), key_seed(seed, q), planes=7, moss=.5, edge=.08, sink=.4)
    H = [box_hull(0, .55, .26 + .60 * k, 2., -.3 if k == 0 else .35 * k - .05, .35 * (k + 1) - .01) for k in range(3)] + [[(.5, 0, -.3), (2, 0, -.3), (.5, 2, -.3), (2, 2, -.3), (.5, .02, .01), (2, .0, 0), (.5, 2, 1.05), (2, 2, 1.05)]]
    return dict(buf=b, clips=tile_clips(0, W), hulls=H, module=(2, 0, 0), tiles=(), sharp=80., grid=.5, pivot="step side at the lower grade (x = 0, y = 0, z = 0)", connections=[("steps", (0, 0, 0), (-1, 0, 0)), ("plain slope", (2, 1, .52), (1, 0, 0)), ("upper grade", (1, 2, 1.05), (0, 1, 0))], view=dict(ground_z=0., az=-106, target_z=.45), close=dict(at=(.9, .6, .45), dist=1.7, pitch=20, az=-102), notes="Right-hand end of ORRA-0630: x = 0 has its step profile, x = 2 is an even slope of 27.7 degrees. For the left-hand end scale X by -1 in Unreal.")

def hummocks(seed):
    b = Buf(); hx, hy = 1.9, 1.5; M = [(-1.0, .30, .72, .60, .40), (.35, .72, .66, .50, .30), (.95, -.45, .62, .66, .46)]; tr = lambda X: -.38 + .50 * X + .12 * np.sin(2.2 * X)
    def hz(X, Y):
        w = pnoise_xy(X, Y, 6., 9, 6311, 3); h = 0 * X
        for q, (x, y, a, c, z) in enumerate(M): h = np.maximum(h, z * sstep(1.12, .10, np.hypot((X - x) / a, (Y - y) / c) + .15 * w))
        d = np.abs(Y - tr(X)) / 1.12 + .05 * w; t = sstep(.30, .16, d); h = h * (1 - .92 * t) - .045 * t; tus = np.maximum(pnoise_xy(X, Y, 6., 38, 6313, 2), 0) * .05 + .008 * pnoise_xy(X, Y, 6., 80, 6314, 2); return (h + tus * (1 - t)) * square_fade(X, Y, hx, hy, .26)
    on = lambda c: np.abs(c[:, 1] - tr(c[:, 0])) / 1.12 + .05 * pnoise_xy(c[:, 0], c[:, 1], 6., 9, 6311, 3)
    def paint(V, N, cav, C): n = pn(V, 1.3, 6315, 3); C[:, 1] = np.clip(.45 + .8 * n, 0, .9) * (on(V) > .22); C[:, 0] = .2 + .3 * (on(V) < .22); C[:, 3] = .5 + .4 * n; return C
    terrain(b, -hx, hx, -hy, hy, .032, hz, (GRASS, EARTH), lambda c, n: on(c) < .20, paint, skirt=.25, soil=EARTH); V = verts(b); r = np.random.default_rng(seed)
    for q, (x, y, s) in enumerate(((-.55, -.95, .20), (1.45, .55, .26), (-.35, .15, .12), (.55, -.35, .14))): rock(b, (x, y, one(hz, x, y)), (s, s * .8, s * .6), key_seed(seed, q), LIME, planes=9, edge=.06, moss=.5, sink=.45)
    return dict(buf=b, hulls=[support(V[(np.hypot((V[:, 0] - x) / a, (V[:, 1] - y) / c) < 1.0) & (V[:, 2] > 0)]) for x, y, a, c, z in M] + [box_hull(-hx, hx, -hy, hy, -.2, -.02)], sharp=60., grid=.5, pivot="centre at ground; the edges of the 3.8 x 3 m footprint lie at z = 0 with a 0.25 m skirt", connections=[("track west", (-1.9, one(lambda X, Y: tr(X), -1.9, 0), 0), (-1, 0, 0)), ("track east", (1.9, one(lambda X, Y: tr(X), 1.9, 0), 0), (1, 0, 0))], view=dict(ground_z=-.25, az=-112, target_z=.12), close=dict(at=(-.2, -.3, .1), dist=1.7, pitch=22, az=-110), notes="Three soft hummocks up to 0.45 m with a trodden track winding between them. The track is level enough for a cart wheel.")

def path_slab(seed):
    b = Buf()
    def hz(X, Y): w = pnoise_xy(X, Y, 6., 12, 6321, 3); w2 = pnoise_xy(X, Y, 6., 30, 6322, 2); ed = superell(X, Y, 1.14, .84, 2.9) + .13 * w; cr = np.exp(-(np.abs(Y - .32 * X - .22 + .10 * w) / .012) ** 2) * sstep(-.1, .1, X + .35) + np.exp(-(np.abs(X + .42 + .25 * Y - .06 * w) / .010) ** 2) * .8; worn = np.exp(-((Y + .06 * np.sin(2 * X)) / .30) ** 2); h = .085 + .020 * w + .007 * w2 * (1 - .8 * worn) - .028 * worn - .035 * np.clip(cr, 0, 1); return np.where(ed > 0, h - 1.4 * ed, h) - .05 * np.exp(-np.maximum(-ed, 0) / .035)
    fld = lambda X, Y, Z: (Z - hz(*np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]))[:, :, None]) * .7
    def paint(V, N, cav, C): worn = np.exp(-((V[:, 1] + .06 * np.sin(2 * V[:, 0])) / .30) ** 2); n = pn(V, 2.2, 6325, 3); C[:, 1] = np.clip(.55 * sstep(.0, .5, n) + .4 * (V[:, 2] < .02), 0, 1) * (1 - .9 * worn); C[:, 0] = .08; C[:, 2] = np.clip(C[:, 2] - .15 * worn, 0, 1); C[:, 3] = .5; return C
    solid(b, fld, (-1.4, -1.1, -.20), (1.4, 1.1, .20), .018, (LIME,), None, None, lambda V, N: .003 * pn(V, 9, 6327, 2), paint, seed=seed, blur=1); V = verts(b)
    return dict(buf=b, hulls=[support(V[V[:, 2] > -.15] - (0, 0, .008))], sharp=80., grid=.25, pivot="centre at path level (z = 0); the slab stands 5 to 9 cm proud, skirt buried 0.2 m", connections=[("path west", (-1.1, 0, 0), (-1, 0, 0)), ("path east", (1.1, 0, 0), (1, 0, 0))], view=dict(ground_z=0., az=-114), close=dict(at=(-.1, -.2, .05), dist=1.3, pitch=30, az=-114), notes="Bedrock that shows through a path: feet have polished a line along X. Can be walked and driven over.")

SW_L = 2.
def shingle_wedge(seed):
    b = Buf(); r = np.random.default_rng(seed); D = 1.15
    def hz(X, Y): w = .09 * np.sin(2 * np.pi * X / SW_L) + .10 * pnoise_xy(X, Y, SW_L, 4, 6331, 2); q = np.clip((Y - .08 - w * .6) / (D - .08), 0, 1); return (.40 + .05 * w) * q ** 1.35 + .016 * pnoise_xy(X, Y, SW_L, 14, 6333, 2) * sstep(0, .2, Y)
    terrain(b, 0, SW_L, 0, D, .05, hz, (SHINGLE,), None, lambda V, N, cav, C: np.stack([np.clip(.8 - V[:, 1] * .6, 0, .9), 0 * cav, .3 + .4 * cav, .5 + 0 * cav], 1), skirt=.18); n = 760; y = r.beta(1.5, 1.2, n) * (D - .05); x = r.uniform(0, SW_L, n); s = np.minimum(np.interp(y, [0, .5, D], [.018, .030, .044]) * np.exp(r.normal(0, .40, n)), .095); y = np.minimum(y, D - s); z = hz(x[:, None], y[:, None])[:, 0]; dk = r.random(n) < .24; wet = np.clip(.85 - y * .7, 0, .9)
    pebbles(b, np.c_[x, y, z][~dk], s[~dk], seed, LIME, wet=wet[~dk], grime=.25, per=SW_L); pebbles(b, np.c_[x, y, z][dk], s[dk], seed + 1, BROCK, wet=wet[dk], grime=.25, per=SW_L)
    for q in range(5): x = .35 + .32 * q + r.uniform(-.05, .05); y = r.uniform(.55, .95); a = r.uniform(-.5, .5); L = r.uniform(.14, .30); z = one(hz, x, y) + .05; tube(b, [(x - L / 2 * math.cos(a), y - L / 2 * math.sin(a), z), (x, y, z + .02), (x + L / 2 * math.cos(a), y + L / 2 * math.sin(a), z + .01)], [.010, .013, .007], TIMBER, 7, key_seed(seed, "st", q), amp=.003, freq=9)
    return dict(buf=b, clips=tile_clips(0, SW_L), hulls=[[(x, y, z) for x in (0, SW_L) for y, z in ((.05, -.15), (.05, .0), (.62, .15), (D, .40), (D, -.15))]], module=(2, 0, 0), tiles=("x",), sharp=60., grid=.5, pivot="start of the run at the toe (x = 0, y = 0, z = 0); lies against a wall at y = 1.15, 0.4 m high there", connections=[("start", (0, .6, 0), (-1, 0, 0)), ("end", (2, .6, 0), (1, 0, 0)), ("wall foot", (1, 1.15, 0), (0, 1, 0))], view=dict(ground_z=-.004, az=-114, target_z=.12), close=dict(at=(.9, .6, .18), dist=1.2, pitch=24, az=-110), notes="Shingle that storms have thrown against a quay or garden wall. The back is flat: push it against any wall. Repeats every 2 m.")

def root_steps(seed):
    b = Buf(); hx, D = 1.15, 2.1; rise = .22; ed = [.35, .92, 1.50]
    def hz(X, Y):
        w = pnoise_xy(X, Y, 5., 8, 6341, 2); h = 0 * X
        for k, y in enumerate(ed): yy = y + .10 * np.sin(1.7 * X + k * 1.9) + .04 * w; h = h + rise * sstep(yy - .03, yy + .03, Y) + .02 * np.exp(-((Y - yy - .05) / .04) ** 2) - .035 * np.exp(-((Y - yy - .28) / .13) ** 2)
        side = sstep(.72, 1.0, np.abs(X + .05 * w)); lin = np.clip((Y - .10) / (1.72 - .10), 0, 1) * rise * 3; return h * (1 - side) + (lin + .07 * side * np.sin(np.pi * np.clip(Y / 2, 0, 1))) * side + .012 * pnoise_xy(X, Y, 5., 26, 6342, 2)
    gr = lambda c: np.abs(c[:, 0]) + .10 * pn(c, 1.8, 6343, 2) > .80
    terrain(b, -hx, hx, 0, D, .024, hz, (EARTH, GRASS), lambda c, n: gr(c), lambda V, N, cav, C: np.stack([.22 + .3 * np.clip(cav, 0, 1), .5 * gr(V), np.clip(.3 + .5 * cav, 0, 1), .45 + 0 * cav], 1), skirt=.30, soil=EARTH); r = np.random.default_rng(seed); V = verts(b)
    for k, y in enumerate(ed):
        yy = lambda x: y + .10 * math.sin(1.7 * x + k * 1.9) + .015; sd = 1 if k % 2 else -1; xs = np.linspace(-1.05, 1.0, 11) * sd; r0 = [.062, .052, .066][k]; root(b, [(x, yy(x) + r.uniform(-.012, .012), max(one(hz, x, min(yy(x) + .10, D)), 0) - .018 + r.uniform(-.008, .010) - (.05 if j in (0, 10) else 0)) for j, x in enumerate(xs)], r0, .022, key_seed(seed, k), 3, 1, .25)
        for q in range(2): x = r.uniform(-.7, .7); L = r.uniform(.3, .6) * r.choice([-1, 1]); y1 = yy(x) - .05; root(b, [(x + L * t, y1 - .03 - .10 * t, one(hz, x + L * t, max(y1 - .03 - .10 * t, 0)) + .012 - .02 * (t > .9)) for t in np.linspace(0, 1, 6)], .016, .005, key_seed(seed, k, q), 1, 1, .25)
    for q in range(7): s = r.uniform(.05, .16); x = r.choice([-1, 1]) * r.uniform(.74, 1.05); y = r.uniform(.2, 1.9); rock(b, (x, y, one(hz, x, y)), (s, s * .8, s * .6), key_seed(seed, "st", q), LIME, planes=8, moss=.5, edge=.06, sink=.45)
    H = [box_hull(-.85, .85, y, D, -.25 if k == 0 else rise * k - .03, rise * (k + 1) - .01) for k, y in enumerate(ed)] + [[(sx * x, y, z) for x in (.80, hx) for y, z in ((.05, -.25), (.05, 0), (1.72, .68), (D, .68), (D, -.25))] for sx in (-1, 1)]
    return dict(buf=b, hulls=H, sharp=70., grid=.25, pivot="middle of the lower edge at path level (z = 0); climbs 0.66 m to y = 2.1", connections=[("lower path", (0, 0, 0), (0, -1, 0)), ("upper path", (0, 2.1, .66), (0, 1, 0))], view=dict(ground_z=-.30, az=-112, target_z=.25), close=dict(at=(0, .7, .3), dist=1.6, pitch=26, az=-108), notes="Path up a small bank: tree roots hold three earth steps of 0.22 m, 1.6 m wide. Stand a tree from the tree batches beside it, on either side.")

def clay_pan(seed):
    b = Buf(); hs, R0 = 1.25, 1.0; rad = lambda X, Y: np.hypot(X / 1.05, Y / .92) + .14 * pnoise_xy(X, Y, 5., 6, 6351, 2)
    def hz(X, Y): q = rad(X, Y); return (-.055 * sstep(1.02, .72, q) + .028 * np.exp(-((q - 1.06) / .09) ** 2) + .012 * pnoise_xy(X, Y, 5., 30, 6352, 2) * sstep(.95, 1.1, q)) * square_fade(X, Y, hs, hs, .16)
    terrain(b, -hs, hs, -hs, hs, .035, hz, (SILT, GRAVEL), lambda c, n: rad(c[:, 0], c[:, 1]) > 1.0, lambda V, N, cav, C: np.stack([np.clip(1.1 - rad(V[:, 0], V[:, 1]), .05, .95), 0 * cav, np.clip(.4 + .4 * cav, 0, 1), .45 + 0 * cav], 1), skirt=.16, soil=EARTH); r0 = np.random.default_rng(seed)
    for poly, i in periodic_cells(2.6, .27, 635, relax=2):
        c0 = poly_centroid(poly); q = float(rad(c0[:1], c0[1:])[0]); r = np.random.default_rng(key_seed(635, i))
        if q > .93 or q > .80 and r.random() < .35: continue
        parts = [poly - c0]
        if q > .50 or r.random() < .25: parts = split_cell(parts[0], r)
        if q > .68: parts = [z for p in parts for z in split_cell(p, r)]
        wet = float(np.clip(1.05 - 1.25 * q, .05, .95)); curl = (.046 - .042 * wet) * r.uniform(.6, 1.3); h0 = one(hz, c0[0], c0[1]) + .036
        for k, p in enumerate(parts):
            pp = inset_poly(p, r.uniform(.003, .009) * (1 + .8 * q))
            if pp is None or poly_area(pp) < .0022: continue
            stone(b, pp + c0, GROUND, h0 + r.uniform(-.003, .003) - .010 * (q > .8), .034, CLAY, key_seed(635, i, k), .030, rr=.004, dome=-.003, amp=.003, freq=9, corner=.006, tilt=.02 + .04 * q, wob=.05, back=False, wet=wet, moss=0, grime=r.uniform(.25, .75), chips=.010); A = b.V[-1]; Q = pp + c0; e = np.roll(Q, -1, 0) - Q; ln = np.hypot(*e.T); nn = np.stack([-e[:, 1], e[:, 0]], 1) / ln[:, None]; dd = np.abs(((A[:, None, :2] - Q[None]) * nn[None]).sum(-1)); dm = -np.log(np.exp(-dd / .02).sum(1)) * .02; A[:, 2] += curl * (1 + .7 * noise3(np.c_[A[:, :2] - c0, 0 * A[:, 0] + i] * 5, 6354)) * np.clip(1 - dm / .085, 0, 1) ** 2.2
    a = r0.uniform(0, 6.283, 150); q = r0.uniform(.98, 1.16, 150); P = np.c_[np.cos(a) * q * 1.05, np.sin(a) * q * .92]; ok = np.abs(P).max(1) < hs - .05; P = P[ok]; pebbles(b, np.c_[P, hz(P[:, :1], P[:, 1:])[:, 0]], r0.uniform(.008, .026, len(P)), seed, LIME, grime=.5)
    return dict(buf=b, hulls=[box_hull(-hs, hs, -hs, hs, -.16, 0)], sharp=50., grid=.25, pivot="centre at ground; the edges of the 2.5 m square lie at z = 0", view=dict(ground_z=-.16, az=-114, eye=1.7), close=dict(at=(.3, -.4, 0), dist=1.2, pitch=28, az=-114), notes="Dried-up puddle: still damp in the middle, thin curled flakes at the rim. A single patch for a path or yard, it does not tile (ORRA-0135 does).")

def rut_hollow(seed):
    b = Buf(); hx, hy = 1.3, 1.6; rt = lambda Y, s: s * .50 + .05 * np.sin(1.6 * Y + .7) + .02 * np.sin(4.1 * Y)
    def hz(X, Y):
        w = pnoise_xy(X, Y, 6., 9, 6361, 3); h = .03 * w + .012 * pnoise_xy(X, Y, 6., 34, 6362, 2)
        for s in (-1, 1): d = X - rt(Y, s); h = h - (.085 + .05 * np.exp(-((Y - .25 * s) / .55) ** 2)) * np.exp(-(np.abs(d) / .085) ** 2.6) + .035 * (np.exp(-((d - .15) / .05) ** 2) + np.exp(-((d + .15) / .05) ** 2)) * (.7 + w)
        h = h - .06 * np.exp(-(X / .22) ** 2 - ((Y + .2) / .6) ** 2); return h * square_fade(X, Y, hx, hy, .22)
    m = lambda c, n: np.select([c[:, 2] < -.050, np.abs(np.abs(c[:, 0]) - .5) + .12 * pn(c, 1.6, 6363, 2) > .52, np.abs(c[:, 0]) < .20 + .1 * pn(c, 1.6, 6364, 2)], [1, 2, 2], 0)
    terrain(b, -hx, hx, -hy, hy, .024, hz, (EARTH, SILT, GRASS), m, lambda V, N, cav, C: np.stack([np.clip(.35 - V[:, 2] * 8, .1, 1), .35 * (m(V, N) == 2), np.clip(.35 + .4 * cav, 0, 1), .45 + 0 * cav], 1), skirt=.22, soil=EARTH); r = np.random.default_rng(seed); n = 70; P = np.c_[r.uniform(-1.05, 1.05, n), r.uniform(-1.35, 1.35, n)]; pebbles(b, np.c_[P, hz(P[:, :1], P[:, 1:])[:, 0]], r.uniform(.008, .028, n), seed, LIME, grime=.6, wet=.3)
    return dict(buf=b, hulls=[box_hull(-hx, hx, -hy, hy, -.22, -.03)], sharp=60., grid=.25, pivot="centre at ground; the edges of the 2.6 x 3.2 m footprint lie at z = 0; cut the landscape or lower it 0.2 m under the piece", connections=[("track south", (0, -1.6, 0), (0, -1, 0)), ("track north", (0, 1.6, 0), (0, 1, 0))], view=dict(ground_z=-.22, az=-114, eye=1.7), close=dict(at=(-.4, -.2, -.03), dist=1.3, pitch=28, az=-114), notes="Soft place in a cart track: two ruts at 1.0 m, up to 0.13 m deep. For standing water put a puddle plane at z = -0.06; it then shows only in the ruts.")

SS_L = 4.
def shelf_steps(seed):
    b = Buf(); r = np.random.default_rng(seed); vox = 4 / 133; FR = []; rr = np.random.default_rng(6370)
    for yb, top in ((.30, -.56), (1.15, -.28), (2.0, -.01)): J = ijoints(SS_L, .5, 1.7, rr); FR.append((yb, top, J, rr.uniform(-.20, .20, len(J)), rr.uniform(-.25, .25, len(J))))
    pots = [(r.uniform(.4, 3.6), r.uniform(.55, 2.2), r.uniform(.07, .19), r.uniform(.07, .16)) for _ in range(7)]
    def hz(X, Y):
        w, w2 = pnoise_xy(X, Y, SS_L, 8, 6371, 3), pnoise_xy(X, Y, SS_L, 24, 6372, 2); H = np.full(X.shape, -.86)
        for yb, top, J, o, yaw in FR: c = X % SS_L; i = np.searchsorted(J, c); n = len(J); a, bb = J[(i - 1) % n], J[i % n]; mid = ((c - a) % SS_L) - .5 * ((bb - a) % SS_L); fr = yb + o[i % n] + yaw[i % n] * mid + .06 * w; t = top + .030 * (Y - yb - .5) + .016 * w + .008 * w2; H = np.where(Y > fr, np.maximum(H, t - .045 * np.exp(-np.maximum(Y - fr, 0) / .035)), H)
        d = np.abs(X - 1.45 - .22 * np.sin(1.9 * Y) - .08 * w) % SS_L; H = H - .10 * np.exp(-(d / .045) ** 2) * sstep(2.5, 2.1, Y)                                     # one open joint drains the shelf
        for x, y, R, dp in pots: H = H - dp * sstep(1.08, .80, np.hypot(X - x, Y - y) / R + .12 * w2)
        return np.where(Y > 2.4, H + (0. - H) * sstep(2.4, 2.8, Y), H)
    fld = lambda X, Y, Z: (Z - hz(*np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]))[:, :, None]) * .75
    def paint(V, N, cav, C): n = pn(V, 1.6, 6375, 3, SS_L); low = sstep(-.05, -.5, V[:, 2]); C[:, 0] = np.clip(.34 + .55 * low + .3 * np.clip(cav, 0, 1), 0, 1); C[:, 1] = np.clip(low * .7 * (.7 + 1.6 * n) * np.clip(N[:, 2] + .3, 0, 1), 0, .85); C[:, 3] = .30 + .3 * (1 - low); return C
    solid(b, fld, (-7 * vox, -.03, -.90), (SS_L + 7 * vox, 2.8, .20), vox, (CLIFF, LIME), lambda c, n: n[:, 2] > .70, lambda V: V[:, 2] + 1.4, lambda V, N: .008 * pn(V, 7, 6376, 2, SS_L) + .008 * pn(V, 2.5, 6377, 2, SS_L), paint, seed=seed, blur=2); end_sheets(b, fld, [(0., -1), (SS_L, 1)], (-.03, -.88), (2.78, .16), CLIFF); P, S_ = [], []
    for x, y, R, dp in pots: n = 9; a, q = r.uniform(0, 6.283, n), np.sqrt(r.random(n)) * R * .7; px, py = x + q * np.cos(a), y + q * np.sin(a); P.append(np.c_[px, py, hz(px[:, None], py[:, None])[:, 0] + .003]); S_.append(r.uniform(.010, .030, n))
    pebbles(b, np.concatenate(P), np.concatenate(S_), seed, LIME, wet=.8)
    return dict(buf=b, clips=tile_clips(0, SS_L), hulls=[box_hull(0, SS_L, yb, 2.8, -.86, top) for yb, top, *_ in FR], module=(4, 0, 0), tiles=("x",), sharp=80., grid=.5, pivot="start of the run at the water side (x = 0, y = 0); z = 0 at the landward edge y = 2.8, foot at z = -0.86", connections=[("start", (0, 1.4, -.3), (-1, 0, 0)), ("end", (4, 1.4, -.3), (1, 0, 0)), ("land", (2, 2.8, 0), (0, 1, 0))], view=dict(ground_z=-.86, az=-116, target_z=-.4), close=dict(at=(1.6, 1.1, -.25), dist=1.8, pitch=24, az=-112), notes="Natural landing steps of 0.28 m at a sheltered shore. Mean water around z = -0.45: the lowest ledge is then under water. Repeats every 4 m.")

def cut_bank(seed):
    b = Buf(); vox = 3 / 94; L = 3.; topz = lambda x: .42 + .95 * sstep(.1, 2.9, x)
    def yf(x, z): x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); T = topz(x); q = np.clip(z / T, -.3, 1.1); lay = .05 * np.sin(z * 24 + 1.2 * pn2(x, z, .8, 6381, 2)); return .16 + .34 * np.maximum(z, 0) + .08 * pn2(x, z, 1.1, 6382, 2) + lay * sstep(.75, .6, q) * .5 + .07 * np.exp(-((q - .70) / .10) ** 2) - .10 * sstep(.82, .92, q) - .16 * sstep(.14, -.06, z)
    def fld(X, Y, Z): f = yf(X[:, 0], Z[0])[:, None, :]; return np.maximum((f - Y) * .8, Z - (topz(X) + .035 * pnoise_xy(X + 0 * Y, Y + 0 * X, 6., 9, 6384) - .10 * np.exp(-np.maximum(Y - f, 0) / .10)))
    q_ = lambda c: c[:, 2] / topz(c[:, 0])
    def paint(V, N, cav, C): C[:, 0] = np.clip(.35 - .2 * V[:, 2], .05, 1); C[:, 1] = np.clip(N[:, 2], 0, 1) * .5 + .3 * sstep(.05, .4, pn(V, 1.6, 6385, 3)) * (V[:, 2] < .3); return C
    solid(b, fld, (-7 * vox, -.14, -.34), (L + 7 * vox, 1.8, 1.52), vox, (EARTH, GRASS, CLIFF), lambda c, n: np.select([(c[:, 2] > topz(c[:, 0]) - .22) & (n[:, 2] > .35), (c[:, 2] < .30 + .12 * pn(c, 1., 6386, 2)) & (n[:, 2] < .7)], [1, 2], 0), lambda V: V[:, 2] + .2, lambda V, N: .010 * pn(V, 6, 6387, 2) + .014 * np.abs(pn(V, 2.4, 6388, 2)), paint, seed=seed); end_sheets(b, fld, [(0., -1), (L, 1)], (-.14, -.34), (1.78, 1.46), EARTH); r = np.random.default_rng(seed)
    for q in range(12): x = r.uniform(.3, 2.8); T = topz(x); z = r.uniform(.05, .6) * T; s = r.uniform(.08, .26); rock(b, (x, float(yf(x, z)) + .03, z), (s, s * .8, s * .65), key_seed(seed, q), CLIFF, planes=7, moss=.35, edge=.07, sink=.5)
    for q in range(10): x = r.uniform(.5, 2.9); T = topz(x); f = float(yf(x, T * .86)); D = r.uniform(.15, .45) * T; root(b, [(x, f + .14, T * .92), (x, f - .03, T * .88), (x + r.uniform(-.10, .10), f - .02, T * .88 - D * .5), (x + r.uniform(-.2, .2), f - .03, T * .88 - D)], r.uniform(.006, .020), .003, key_seed(seed, "rt", q), 2, 1)
    H = [[p for x in (x0, x0 + 1.) for p in ((x, .16, -.3), (x, .20, .05), (x, .18 + .34 * topz(x), topz(x)), (x, 1.8, topz(x)), (x, 1.8, -.3))] for x0 in (0., 1., 2.)]
    return dict(buf=b, clips=tile_clips(0, L), hulls=H, module=(3, 0, 0), tiles=(), sharp=80., grid=.5, pivot="low end (x = 0) at path level; face leans back from y = 0.2, land behind to y = 1.8", connections=[("low end, 0.42 m", (0, .3, 0), (-1, 0, 0)), ("high end, 1.37 m", (3, .3, 0), (1, 0, 0)), ("top", (1.5, 1.8, .9), (0, 1, 0))], view=dict(ground_z=0., az=-112, target_z=.55), close=dict(at=(1.8, .3, .6), dist=1.7, pitch=8, az=-106), notes="Cheek of a sunken path: rises from 0.42 m to 1.37 m over 3 m. Scale X by -1 for the other side of the path.")

def arch_headland(seed):
    """Backdrop headland with a sea arch, about 120 m long."""
    b = Buf(); vox = .75
    def top(x): return (19 + 5 * pn2(x, 0 * x, .022, 6401, 2) + 5 * np.exp(-((x + 34) / 20) ** 2) - 6 * sstep(8, 46, x)) * sstep(-60, -40, x) * sstep(59, 52, x)
    def fld(X, Y, Z):
        x = X[:, 0]; t = top(x)[:, :, None]; hw = (13 - 6.5 * sstep(-6, 34, x) + 2.2 * pn2(x, 0 * x, .05, 6402, 2))[:, :, None] if x.ndim == 2 else (13 - 6.5 * sstep(-6, 34, x) + 2.2 * pn2(x, 0 * x, .05, 6402, 2))[:, None, None]; t = t if t.ndim == 3 else top(x)[:, None, None]; yc = (5 * np.sin(x * .045))[:, :, None] if x.ndim == 2 else (5 * np.sin(x * .045))[:, None, None]; X3, Y3, Z3 = np.broadcast_arrays(X, Y, Z); P = np.stack([X3, Y3, Z3], -1).reshape(-1, 3)
        rib = np.abs(fbm3(P * (.075, .075, .018), 6403, 3)).reshape(X3.shape) * 6. + 1.1 * np.abs(fbm3(P * (.05, .05, .30), 6404, 2)).reshape(X3.shape); d = np.abs(Y3 - yc) - hw + .16 * np.maximum(Z3, 0) + rib; d = np.maximum(d, (Z3 - t) + 1.2 * np.maximum(np.abs(Y3 - yc) - hw * .4, 0) * .22); ar = np.hypot((X3 - 31 - .10 * Z3) / 1.05, np.maximum(Z3 - 4.5, 0) * 1.) - 5.6; return np.maximum(d * .75, -np.maximum(ar, -Z3 - 2.4))
    solid(b, fld, (-62, -22, -2.2), (62, 24, 30), vox, (RIDGE,), None, None, None, lambda V, N, cav, C: np.stack([np.clip(.5 - V[:, 2] * .2, 0, .6), np.clip((N[:, 2] - .55) * 1.8, 0, .9), np.clip(.45 - N[:, 2] * .4 + .2 * cav, 0, 1), np.full(len(V), .4)], 1), seed=seed); V, F = b.V[0], b.F[0]; T = V[F]; b.U[0] = np.stack([(T[..., 0] + .6 * T[..., 1]), T[..., 2]], -1) / TILE_M[RIDGE]
    for q, (x, y, h, w) in enumerate(((60, -8, 6., 5.), (47, -19, 3.2, 4.2))): rock(b, (x, y, -1.5), (w, w * .8, h * 1.7), key_seed(seed, q), RIDGE, R=rot("z", q * 1.3), planes=9, edge=2.0, bevel=.06, amp=.05, moss=.4, sink=.20)
    return dict(buf=b, hulls=[], sharp=60., grid=10., pivot="middle of the headland at the waterline (z = 0); the sea side faces -Y, the arch is at x = +31", module=None, view=dict(az=-96), close=dict(at=(31, 0, 6), dist=52, pitch=2, az=-100), lod="No Nanite needed; one LOD, cull never, no collision, cast shadow off", notes="Backdrop only: keep it at least 250 m from the player. Low sun from behind shines through the arch.")
