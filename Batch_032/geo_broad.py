"""ORRA-1121 to 1140: broad slopes and extended formations. Ends match the first terrain set (ORRA-0121 to 0140) where the notes say so."""
from geo_base import *
import geo_base as GB
from geo_near import one, lay_paint

def bell(x, c, w, p=2): return np.exp(-(np.abs((np.asarray(x, float) - c) / w)) ** p)

# ---------------------------------------------------------------- 16 m cliff run with buttress and cleft; ends = ORRA-0121
def long_front(x, z):
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); f = cliff_front(x, z, 121); w = sstep(.8, 2.4, x) * sstep(15.2, 13.6, x)
    but = 1.55 * sstep(5.1, 6.2, x + .25 * np.sin(z * 1.1)) * sstep(10.6, 9.4, x - .2 * np.sin(z * .9 + 1)) * (1 - .10 * np.maximum(z - 3.2, 0)); clf = 1.25 * bell(x, 11.75 + .10 * np.sin(z * 1.3), .52, 3) * (1 - .10 * z); return f - w * but + w * clf + w * .22 * pn2(x, z, .3, 11210, 2, 16.)

def long_cliff(seed):
    b = Buf(); vox = 16 / 291; L = 16.; HH = 6.
    top = lambda X, Y, f: cliff_top(X, Y, f) + .85 * sstep(6.0, 7.4, X) * sstep(10.2, 8.8, X) * sstep(CL_D, CL_D - 1.4, Y)
    def fld(X, Y, Z): f = long_front(X[:, 0], Z[0])[:, None, :]; f = np.minimum(f, CL_D - .42) if GB.TAME else f; return np.maximum((f - Y) * .8, Z - top(X, Y, f))          # the cleft ends in rock, 42 cm before the back of the module, so that the cliff top is whole there
    solid(b, fld, (-6 * vox, -2.1, -.44), (L + 6 * vox, CL_D, HH + 1.1), vox, (CLIFF, GRASS), lambda c, n: ((n[:, 2] > .55) & (c[:, 2] > CL_H - .42)) | ((n[:, 2] > .86) & (pn(c, .8, 1218, 2, CL_L) > .06) & (c[:, 2] > 2.2)), lambda V: cliff_bed(V[:, 0], V[:, 2]), lambda V, N: rough(V, CL_L), lay_paint(1216, CL_L), seed=121, hold=(0., L)); V = verts(b)
    end_sheets(b, fld, [(0., -1), (L, 1)], (-.56, -.44), (CL_D, CL_H + .2), CLIFF, step=.04); prism(b, rect(0, L, -.44, CL_H - .02), frame((L, CL_D - .01, 0), (0, 1, 0)), .01, CLIFF, back=False); r = np.random.default_rng(seed)
    for q in range(24): s = [1.5, 1.15, .95, .85][q] if q < 4 else r.uniform(.2, .6); x = [11.6, 4.3, 10.7, 1.9][q] if q < 4 else r.uniform(1., 15.); y = float(long_front(x, .1)) - .55 - r.uniform(0, .5); rock(b, (x, y, -.02), (s, s * r.uniform(.6, .85), s * r.uniform(.38, .62)), key_seed(seed, q), planes=6, tilt=.22, moss=.35, wet=.15, bevel=.045, edge=max(.14, s * .16))
    H = cells_hulls(V[V[:, 2] < 6.02], [0, 2.6, 5.4, 7.8, 10.2, 11.1, 12.4, 14.2, L], [-.4, 2.95, CL_H], CL_D)
    return dict(buf=b, clips=tile_clips(0, L), hulls=H, module=(16, 0, 0), tiles=(), sharp=80., grid=1., pivot="start of the run (x = 0), z = 0 at the foot; same line and end profiles as ORRA-0121, buttress reaches y = -1.6", connections=[("start", (0, .5, 0), (-1, 0, 0)), ("end", (16, .5, 0), (1, 0, 0)), ("cliff top", (8, 3, 6), (0, 1, 0))], view=dict(az=-114, fill=.92, target_z=2.9, ground_z=0.), close=dict(at=(11.6, -.2, 1.8), dist=5.2, pitch=5, az=-112),
        notes="Sixteen metres of cliff with a joint-bounded buttress and a deep cleft beside it, for the middle of a long run of ORRA-0121 modules. Both ends match them. A body can stand in the cleft.")

# ---------------------------------------------------------------- double cave mouth; ends = ORRA-0121
def twin_cave(seed):
    b = Buf(); vox = 8 / 146; YB = 6.4
    def void(X, Y, Z):
        x, z = np.broadcast_arrays(X[:, 0], Z[0]); _, _, h, _ = bed_lookup(cliff_bed(x, z)); hh = (.26 * (.55 - h) + .14 * pn2(x, z, .8, 11281, 2))[:, None, :]; out = None; fl = pnoise_xy(X + 0 * Y, Y + 0 * X, 16., 20, 11283); ro = pnoise_xy(X + 0 * Y, Y + 0 * X, 16., 12, 11282)
        for xc, w0, top, y1 in ((2.15, .92, 2.75, 3.6), (5.55, 1.18, 2.95, 3.6)): w = w0 + hh; r = .5; dx, dz = np.abs(X - xc - .10 * np.sin(1.4 * Y)) - (w - r), Z - (top + .10 * ro - .05 * np.maximum(Y - .8, 0) - r); q = np.maximum(np.hypot(np.maximum(dx, 0), np.maximum(dz, 0)) + np.minimum(np.maximum(dx, dz), 0) - r, Y - y1); out = q if out is None else np.minimum(out, q)
        hall = np.maximum(superell(X - 3.95, Y - 4.15, 3.15, 1.75, 2.8) - 1.2 * hh, Z - (2.95 - .12 * ((X - 3.95) / 1.6) ** 2 - .10 * (Y - 4.15) ** 2 + .16 * ro)); return np.maximum(np.minimum(out, hall), .05 + .012 * np.maximum(Y, 0) + .03 * fl - Z)
    def fld(X, Y, Z): f = cliff_front(X[:, 0], Z[0], 121)[:, None, :]; return np.maximum(np.maximum((f - Y) * .8, Z - cliff_top(X, np.minimum(Y, CL_D), f)), -void(X, Y, Z))
    base = lay_paint(1216, CL_L); g0, gs = np.array([-6 * vox, -.56, -.44]), .08; g = [np.arange(g0[a], e + gs, gs) for a, e in enumerate((CL_L + 6 * vox, YB, CL_H + .28))]; G = np.broadcast_to(fld(g[0][:, None, None], g[1][None, :, None], g[2][None, None, :]), [len(q) for q in g])
    def depth(P): q = np.clip((P - g0) / gs, 0, np.array(G.shape) - 1.001); i = q.astype(int); t = q - i; return sum(np.prod([t[:, a] if c[a] else 1 - t[:, a] for a in range(3)], 0) * G[tuple((i + c).T)] for c in np.ndindex(2, 2, 2))
    chips = lambda V, N: rough(V, CL_L) * sstep(.02, .13, -depth(V - N * .15))          # no broken chips where the rock is thinner than about 0.3 m: at the lip of the mouth front and ceiling would run through each other
    def paint(V, N, cav, C): C = base(V, N, cav, C); ins = sstep(.9, 2.2, V[:, 1]) * (V[:, 2] < 3.4) * (np.abs(V[:, 0] - 4) < 3.3); C[:, 0] = np.maximum(C[:, 0], ins * .5); C[:, 1] *= 1 - ins; C[:, 2] = np.clip(C[:, 2] + .25 * ins, 0, 1); return C
    isf = lambda c, n: (n[:, 2] > .75) & (c[:, 2] < .42) & (c[:, 1] > .1) & (np.abs(c[:, 0] - 4) < 3.4)
    hb = Buf()          # the collision keeps the outline it always had, from the surface with chips everywhere
    for q_, d_ in ((hb, lambda V, N: rough(V, CL_L)), (b, chips)): solid(q_, fld, (-6 * vox, -.56, -.44), (CL_L + 6 * vox, YB, CL_H + .28), vox, (CLIFF, GRASS, GRAVEL), lambda c, n: np.where(isf(c, n), 2, ((n[:, 2] > .55) & (c[:, 2] > CL_H - .42)) | ((n[:, 2] > .86) & (pn(c, .8, 1218, 2, CL_L) > .06) & (c[:, 2] > 3.2))), lambda V: cliff_bed(V[:, 0], V[:, 2]), d_, paint, keep=lambda c, n: (c[:, 1] < 3.06) | (c[:, 2] < 4.), seed=121, hold=(0., CL_L))
    V = verts(hb)
    end_sheets(b, fld, [(0., -1), (CL_L, 1)], (-.56, -.44), (YB, CL_H + .2), CLIFF, step=.04); prism(b, rect(0, CL_L, -.44, CL_H - .02), frame((CL_L, YB - .01, 0), (0, 1, 0)), .01, CLIFF, back=False); cave_lid(b, YB - .01); r = np.random.default_rng(seed)
    for q in range(13): s = r.uniform(.16, .5); x = r.choice([.6, 3.75, 7.3]) + r.uniform(-.35, .35); rock(b, (x, -.30 - r.uniform(0, .45), -.02), (s, s * r.uniform(.6, .85), s * r.uniform(.4, .62)), key_seed(seed, q), planes=6, tilt=.22, moss=.35, wet=.2, bevel=.045, edge=.14)
    for q, (x, y, s) in enumerate(((1.35, 4.6, .5), (6.3, 4.9, .62), (6.75, 3.9, .34), (2.0, 5.45, .30), (3.9, 5.6, .42), (5.0, 5.55, .22))): rock(b, (x, y, .08), (s, s * .8, s * .5), key_seed(seed, "in", q), planes=6, wet=.5, moss=0, edge=.12)
    F = V[V[:, 1] < 2.2]; H = cells_hulls(F, [0, 1.1], [-.4, 3.0], 2.6) + cells_hulls(F, [3.3, 4.15], [-.4, 3.0], 2.5) + cells_hulls(F, [6.95, CL_L], [-.4, 3.0], 2.6) + cells_hulls(F, [0, 2.7, 5.4, CL_L], [3.2, CL_H], YB) + [box_hull(0, .75, 2.4, YB, -.3, 3.2), box_hull(7.2, CL_L, 2.4, YB, -.3, 3.2), box_hull(.7, 7.3, 6.0, YB, -.3, 3.2), [(x, y, z) for x in (.9, 7.1) for y, z in ((.0, -.2), (.0, .04), (6.05, .12), (6.05, -.2))]] + [[(sx(x), y, z) for z in (-.2, 3.1) for x, y in ((.7, 5.2), (.7, 6.1), (1.9, 6.1))] for sx in (lambda x: x, lambda x: 7.95 - x)]
    return dict(buf=b, clips=tile_clips(0, CL_L), hulls=H, module=(8, 0, 0), tiles=("x",), sharp=80., grid=1., pivot="start of the run (x = 0), z = 0 at the foot; same line and end profiles as ORRA-0121, shell runs back to y = 6.4", connections=[("start", (0, .5, 0), (-1, 0, 0)), ("end", (8, .5, 0), (1, 0, 0)), ("small mouth", (2.15, .4, .05), (0, -1, 0)), ("large mouth", (5.55, .4, .05), (0, -1, 0)), ("cliff top", (4, 3, 6), (0, 1, 0))], view=dict(az=-102, fill=.98, target_z=2.7, ground_z=0.), close=dict(at=(4.0, 3.4, 1.5), dist=5.6, pitch=2, az=-78, lens=26),
        notes="Two mouths, 1.8 and 2.4 m wide, lead round a rock pier into one hall of about 6.3 x 3.5 m with 2.8 m of headroom. A body can walk in at one side and out at the other.")

# ---------------------------------------------------------------- free rock
def causeway(seed):
    b = Buf(); cells = periodic_cells(11.2, .52, 1122, relax=4); G = {}
    lv = lambda x, y: 1.05 + .30 * (y - 1.2) - .55 * sstep(1.6, 3.9, abs(x + .3 * math.sin(y))) - .12 * math.sin(1.1 * x + .6) + .10 * math.sin(1.7 * y + x)
    for poly, i in cells:
        c = poly_centroid(poly); rr = np.random.default_rng(key_seed(1122, i)); e = (abs(c[0] - .25 * math.sin(c[1])) / (3.5 + .25 * c[1] * (c[1] > 0))) ** 3 + (abs(c[1]) / 4.7) ** 4
        if e > 1 + rr.uniform(-.22, .22): continue
        h = max(.06, round(lv(*c) / .21) * .21 + rr.uniform(-.018, .018)); 
        if rr.random() < .05 and abs(c[0]) > 1.4: h += rr.uniform(.25, .7)
        A = column(b, inset_poly(poly, rr.uniform(.004, .011)), -.40, h, key_seed(1122, i, "c"), wet=float(np.clip(.8 - h * .9, .05, .8)), moss=.45 if h < .5 else .25, top_tilt=.035); G.setdefault((int((c[0] + 4.5) // 1.5), int((c[1] + 5) // 1.25)), []).append(np.c_[A[:, :2], np.minimum(A[:, 2], np.percentile(A[:, 2], 90))])
    r = np.random.default_rng(seed)
    for q in range(20): s = r.uniform(.12, .42); a = r.uniform(3.4, 6.0); rock(b, (3.9 * math.cos(a), 4.7 * math.sin(a), 0), (s, s * .8, s * .6), key_seed(seed, q), BROCK, planes=8, moss=.4, wet=.5, edge=.12)
    H = [support(np.concatenate(p)) for p in G.values() if len(p) > 1]
    return dict(buf=b, hulls=H, sharp=40., grid=.5, pivot="middle of the causeway at beach level (z = 0); climbs from the water side (y = -4.7) to the land (y = 4.7)", connections=[("water side", (0, -4.6, .06), (0, -1, 0)), ("land", (0, 4.6, 1.9), (0, 1, 0))], view=dict(ground_z=0., az=-118, target_z=.6, fill=.68), close=dict(at=(0, -1.8, .5), dist=3.4, pitch=22, az=-116), notes="Broad pavement of column heads, about 7 x 9 m. Levels change by 0.2 m, so a body can walk from the water to the land; the lower heads are wet and green. Set mean water at about z = 0.2.")

def split_giant(seed):
    """One boulder broken by frost into two halves with a gap to walk through."""
    b = Buf(); R3 = np.array([2.35, 1.75, 1.72])
    def body(X, Y, Z):
        P = np.stack(np.broadcast_arrays(X, Y, Z), -1); q = (np.abs(P[..., 0] / R3[0]) ** 2.5 + np.abs(P[..., 1] / R3[1]) ** 2.5 + np.abs((P[..., 2] - 1.12) / R3[2]) ** 2.5) ** (1 / 2.5); d = (q - 1) * 1.55
        for n, o in (((.4, -.8, .45), 1.62), ((-.8, .3, .5), 1.80), ((.1, .5, .86), 1.52), ((.85, .35, .4), 1.95)): n = np.array(n) / np.linalg.norm(n); e = P[..., 0] * n[0] + P[..., 1] * n[1] + (P[..., 2] - 1.12) * n[2] - o; k = .14; h = np.clip(.5 + .5 * (e - d) / k, 0, 1); d = d + (e - d) * h + k * h * (1 - h)
        m = np.abs(d) < .5; Q = P[m]; w = np.zeros(d.shape); w[m] = .13 * fbm3(Q * (.6, .6, 1.1), 11231, 2) + .05 * np.abs(noise3(Q * (.4, .4, 4.2), 11232)) + .09 * sstep(.05, .4, fbm3(Q * (1.3, 1.3, 2.8), 11233, 3)) * (Q[:, 1] < 0) + sum(.07 * np.exp(-((Q[:, 2] - zc - .05 * Q[:, 0]) / .025) ** 2) for zc in (.72, 1.55)); return d + w + .12 * np.exp(-((Z - .18) / .22) ** 2)
    rot_ = lambda X, Y, a: (X * math.cos(a) + Y * math.sin(a), -X * math.sin(a) + Y * math.cos(a)); cut = lambda X, Y, Z: X - .22 * Y - .05 - .07 * np.sin(1.9 * Z + 1.1 * Y) - .05 * np.sin(3.1 * Y)
    def half(s):
        def f(X, Y, Z): a = s * .085; tl = s * .055; xs = X - s * .52; x2, y2 = rot_(xs - tl * Z, Y, a); return np.maximum(body(x2, y2, Z), -s * cut(x2, y2, Z) + .03)
        return f
    def paint(V, N, cav, C): n = pn(V, 1.3, 11234, 3); C[:, 1] = np.clip(N[:, 2], 0, 1) * .6 * sstep(-.05, .45, n) + .40 * sstep(.42, .02, V[:, 2] + .35 * n) + .35 * sstep(.75, .5, np.abs(V[:, 0] - .2 * V[:, 1])) * sstep(1.5, .2, V[:, 2] + .9 * n); C[:, 0] = .05 + .30 * sstep(.75, .5, np.abs(V[:, 0] - .2 * V[:, 1])) * sstep(1.5, .5, V[:, 2] + .5 * n); C[:, 3] = .62; return C
    HU = []
    for s in (-1, 1): n0 = len(b.V); solid(b, half(s), (-3.3, -2.1, -.38) if s < 0 else (.0, -2.1, -.38), (.2, 2.1, 3.05) if s < 0 else (3.4, 2.1, 3.05), .046, (LIME,), None, None, lambda V, N: .012 * pn(V, 5, 11235, 2) + .02 * pn(V, 1.6, 11236, 2), paint, seed=seed + s); HU.append(support(b.V[n0]))
    r = np.random.default_rng(seed)
    for q in range(15): s = r.uniform(.12, .45); a = r.uniform(3.3, 6.1); rock(b, (2.6 * math.cos(a), 1.95 * math.sin(a) - .1, 0), (s, s * .8, s * .55), key_seed(seed, q), LIME, planes=9, moss=.4, edge=.10)
    return dict(buf=b, hulls=HU, sharp=85., grid=.5, pivot="middle of the gap at ground, buried 0.35 m", connections=[("gap front", (-.35, -1.8, 0), (0, -1, 0)), ("gap back", (.4, 1.8, 0), (0, 1, 0))], view=dict(ground_z=0., az=-104, target_z=1.2, fill=.8), close=dict(at=(0, -.8, 1.1), dist=3.4, pitch=4, az=-98), notes="Six metre boulder split by frost, 2.7 m high. The gap is about 0.95 m wide and can be walked through; the broken faces fit each other.")

def boulder_field(seed):
    b = Buf(); r = np.random.default_rng(seed); big = []; P = []; tr = lambda y: .55 * math.sin(.75 * y) ; t = 0
    while len(P) < 74 and t < 9000:
        t += 1; k = len(P); s = r.uniform(.95, 1.55) if k < 9 else r.uniform(.45, .9) if k < 28 else r.uniform(.14, .42); x, y = r.uniform(-4.2, 4.2), r.uniform(-3.1, 3.1)
        if (x / 4.3) ** 2 + (y / 3.2) ** 2 > 1 or abs(x - tr(y)) < .62 + s * .55 or any((x - q[0]) ** 2 + (y - q[1]) ** 2 < (.50 * (s + q[2])) ** 2 for q in P): continue
        P.append((x, y, s)); W = rock(b, (x, y, 0), (s, s * r.uniform(.62, .92), s * r.uniform(.42, .78)), key_seed(seed, k), LIME, planes=10, edge=max(.09, s * .13), bevel=.04, moss=.45, tilt=.4, amp=.010, sink=.24)
        if s > .6: big.append(W)
    n = 130; y = r.uniform(-3.1, 3.1, n); x = np.array([tr(q) for q in y]) + r.normal(0, .34, n); pebbles(b, np.c_[x, y, 0 * x], r.uniform(.02, .06, n), seed, LIME, grime=.5)
    return dict(buf=b, hulls=[support(w) for w in big], sharp=38., grid=.5, pivot="middle of the field at ground, stones sunk about a quarter", connections=[("track south", (tr(-3.1), -3.1, 0), (0, -1, 0)), ("track north", (tr(3.1), 3.1, 0), (0, 1, 0))], view=dict(ground_z=0., az=-116, target_z=.2, fill=.68), close=dict(at=(.3, -.6, .3), dist=3.2, pitch=16, az=-108), notes="Block field of about 8.5 x 6.4 m with 74 stones up to 1.5 m. A trodden line about 1.2 m wide winds through it along Y.")

def scree_apron(seed):
    b = Buf(); r = np.random.default_rng(seed); L = 8.; D = 6.2; A0 = math.tan(math.radians(32)); yp = 2.75
    def hz(X, Y):
        w = pnoise_xy(X, Y, L, 7, 11251, 3); y0 = .35 + .45 * w; h = np.maximum(Y - y0, -.25) * A0; h = h + .16 * pnoise_xy(X, 0 * Y, L, 4, 11252, 2) * sstep(.4, 2.2, Y); zp = (yp - .35) * A0; t = np.abs(Y - yp - .10 * np.sin(2 * np.pi * X / L)); f = sstep(1.05, .42, t); return h * (1 - f) + (zp + .02 * w) * f - .04
    terrain(b, 0, L, -.3, D, .085, hz, (GRAVEL, EARTH), lambda c, n: np.abs(c[:, 1] - yp - .10 * np.sin(2 * np.pi * c[:, 0] / L)) < .36 + .10 * pn(c, 1., 11253, 2, L), lambda V, N, cav, C: np.stack([.15 + 0 * cav, .25 * sstep(.1, .5, pn(V, .8, 11254, 2, L)), .35 + .3 * cav, .4 + 0 * cav], 1), skirt=.25); P = []; t = 0
    while len(P) < 215 and t < 12000:
        t += 1; y = r.uniform(-.2, D - .15) if t > 90 else r.uniform(-.2, 1.6); f = np.clip(y / D, 0, 1); s = (1.15 - .92 * f ** .7) * r.random() ** (1.4 if t > 90 else .4) + .13; x = r.uniform(.05, L - .05); e = abs(y - yp - .10 * math.sin(2 * math.pi * x / L))
        if e < .50 + s * .5 or not (s * .62 < x < L - s * .62) or any((x - q[0]) ** 2 + (y - q[1]) ** 2 < (.44 * (s + q[2])) ** 2 for q in P): continue
        P.append((x, y, s)); z = one(hz, x, y); fl = .15 if e < .9 else .48; rock(b, (x, y, max(z, -.05)), (s, s * r.uniform(.62, .9), s * r.uniform(.30, .60)), key_seed(seed, t), CLIFF, R=rot("x", fl + r.uniform(-.25, .25)) @ rot("y", r.uniform(-.28, .28)) @ rot("z", r.uniform(0, 6.283)), planes=6, bevel=.04, edge=max(.13, s * .20), moss=.25 if f < .5 else .06, sink=.32)
    n = 420; x, y = r.uniform(0, L, n), r.uniform(.3, D - .1, n); pebbles(b, np.c_[x, y, hz(x[:, None], y[:, None])[:, 0]], r.uniform(.025, .075, n), seed, LIME, grime=.4, per=L); zp = (yp - .35) * A0 - .04; zt = (D - .35) * A0 - .04
    H = [[(x, y, z) for x in (0, L) for y, z in ((.3, -.2), (.4, 0), (yp - .55, zp - .02), (yp + .55, zp - .02), (yp + .55, -.2))], [(x, y, z) for x in (0, L) for y, z in ((yp + .45, -.2), (yp + .50, zp), (D, zt), (D, -.2))]]
    return dict(buf=b, clips=tile_clips(0, L), hulls=H, module=(8, 0, 0), tiles=("x",), sharp=42., grid=1., pivot="start of the run at the toe (x = 0, y = 0, z = 0); climbs towards +Y to z = 3.6 at y = 6.2", connections=[("start", (0, yp, zp), (-1, 0, 0)), ("end", (L, yp, zp), (1, 0, 0)), ("cliff contact", (4, D, zt), (0, 1, 0))], view=dict(ground_z=0., az=-114, target_z=1.4), close=dict(at=(4., 2.7, 1.6), dist=3.6, pitch=14, az=-130), notes="Broad 32 degree scree apron that repeats every 8 m, with a level trodden path about 0.9 m wide crossing it at z = 1.46. Lay it before ORRA-0121 with y = 6.2 at the cliff line. Only the path is a route.")

def long_ledge(seed):
    b = Buf(); L = 9.; vox = .062; J = np.array([-3.3, -1.9, -.35, 1.25, 2.75, 3.6]); O = np.array([.0, -.85, -1.25, -1.0, -1.38, -.95, .05]); U = np.array([.1, .02, -.04, .05, .0, .06, .1])
    def fld(X, Y, Z):
        X3, Y3, Z3 = np.broadcast_arrays(X, Y, Z); zb = Z3 - .10 + .03 * X3 * .3; j = np.searchsorted(J, X[:, 0, 0]); edge = 1.05 - .55 * (1 - (np.minimum(np.abs(X3), 4.5) / 4.5) ** 2) ; back = superell(X3, Y3 - 2.3, 4.45 - .10 * Z3, 1.95, 3.4); d = np.array(back, float); near = np.abs(back) < 1.; d[near] -= bed_relief(X3[near], zb[near], 1127, None, Y3[near], amp=.30, fallen=.12, sp=(2.2, 5.))
        yf = (O[j] + .55 + .07 * np.sin(X[:, 0, 0] * 3))[:, None, None]; gap = np.abs(X[:, 0, 0][:, None] - J).min(1)[:, None, None]; plan = np.maximum(np.maximum(yf - Y, np.abs(X - .1) - 4.25), Y - 3.4); zlo = 2.42 + U[j][:, None, None] - .04 * Y; ez = np.maximum(zlo - Z, Z - (3.16 + .02 * Y)); r_ = .06; slab = np.hypot(np.maximum(plan + r_, 0), np.maximum(ez + r_, 0)) + np.minimum(np.maximum(plan + r_, ez + r_), 0) - r_ + .05 * np.exp(-((Z - 2.86 - .02 * np.sin(X * 2)) / .025) ** 2) + np.where(Y < 1.4, .06 * np.exp(-(gap / .02) ** 2), 0)
        d = np.minimum(d, slab); return np.maximum(d * .85, Z - 3.62 + .05 * Y + .06 * pnoise_xy(X[:, :, 0] + 0 * Y[:, :, 0], Y[:, :, 0] + 0 * X[:, :, 0], 12., 12, 11272)[:, :, None])
    solid(b, fld, (-5., -1.1, -.36), (5., 4.6, 3.85), vox, (CLIFF, GRASS), lambda c, n: (n[:, 2] > .72) & (c[:, 2] > 2.9) & (pn(c, .6, 11273, 3) > -.14) & (c[:, 1] > .0), lambda V: V[:, 2] - .10, lambda V, N: rough(V, None, .8, 11274), lay_paint(11275), seed=seed); V = verts(b); r = np.random.default_rng(seed)
    for q in range(12): s = [1.1, .8][q] if q < 2 else r.uniform(.14, .4); x, y = [(-4.0, -.35), (4.1, -.2)][q] if q < 2 else (r.uniform(-4., 4.), r.uniform(-1.1, -.65)); rock(b, (x, y, 0), (s, s * .8, s * r.uniform(.36, .55)), key_seed(seed, q), planes=6, moss=.3, edge=.13)
    up = V[V[:, 2] > 2.32]; lo = V[(V[:, 2] < 2.3) & (V[:, 1] > .6)]; H = [support(up[(up[:, 0] >= a) & (up[:, 0] <= c)]) for a, c in ((-4.6, -1.9), (-1.9, 1.25), (1.25, 4.6))] + [support(lo[(lo[:, 0] >= a) & (lo[:, 0] <= c)]) for a, c in ((-4.6, -1.5), (-1.5, 1.5), (1.5, 4.6))]
    return dict(buf=b, hulls=H, sharp=80., grid=.5, pivot="middle of the gallery at ground; the rock is on the +Y side, buried 0.36 m", connections=[("gallery west", (-3.6, -.1, 0), (-1, 0, 0)), ("gallery east", (3.6, -.1, 0), (1, 0, 0))], view=dict(ground_z=0., az=-128, target_z=1.4, fill=.8), close=dict(at=(-.6, -.2, 1.7), dist=4.4, pitch=-2, az=-146), notes="Nine metre overhang with a dry gallery behind the drip line: at least 2.3 m of headroom, 1.0 to 1.4 m deep. A path or a row of market tables fits under it.")

def long_shelter(seed):
    b = Buf(); vox = .062
    def fld(X, Y, Z):
        X3, Y3, Z3 = np.broadcast_arrays(X, Y, Z); zb = Z3 + .12 - .02 * X3; up = np.maximum(zb - 2.94, 0); d0 = superell(X3, Y3 - 2.7, 5.6, 2.7, 3.4) + .36 * np.ceil(up / .32) * .8 * (up > 0); nw = pn2(X[:, :, 0], 0 * X[:, :, 0], .6, 11297, 2)[:, :, None]
        hol = 2.75 * np.clip(1 - (np.maximum(Z - .9, 0) / 1.55) ** 2.6, 0, 1) ** .7 * np.clip(1 - (np.abs(X + .15) / 4.75) ** 4, 0, 1) * (Y < 3.6); pil = np.hypot((X - 1.55 - .06 * np.sin(3 * Z)) / 1.0, (Y - .95) / .85) - (.36 + .16 * np.abs(Z - 1.15) ** 1.6); y0 = 2.7 - 2.7 * np.maximum(1 - (np.abs(X) / 5.6) ** 3.4, 0) ** (1 / 3.4); d = np.where(hol > 0, np.maximum(d0, (y0 + hol * (1 + .16 * nw) - Y) * .8), d0); d = np.minimum(d, np.maximum(pil, Z - 2.75)); near = np.abs(d) < 1.; rel = np.zeros(near.shape); rel[near] = bed_relief(X3[near], zb[near], 1129, None, Y3[near], amp=.28, fallen=.10, sp=(2.6, 5.5)); d = d - rel * np.where((hol > .15), .45, 1.)
        w = pnoise_xy(X[:, :, 0] + 0 * Y[:, :, 0], Y[:, :, 0] + 0 * X[:, :, 0], 14., 16, 11292)[:, :, None]; fl = np.maximum(d0 + .1, Z - .05 - .03 * w); top = Z - 3.65 + .10 * pnoise_xy(X[:, :, 0] + 0 * Y[:, :, 0], Y[:, :, 0] + 0 * X[:, :, 0], 14., 8, 11293)[:, :, None]; return np.maximum(np.minimum(d * .85, fl), top)
    base = lay_paint(11295)
    def paint(V, N, cav, C): C = base(V, N, cav, C); ins = (V[:, 1] > .5) & (V[:, 1] < 3.4) & (V[:, 2] < 2.5) & (np.abs(V[:, 0]) < 4.7); C[ins, 1] *= .12; C[ins, 0] *= .35; return C
    solid(b, fld, (-6.2, -.68, -.36), (6.2, 6.0, 3.86), vox, (CLIFF, GRASS, EARTH), lambda c, n: np.where((n[:, 2] > .72) & (c[:, 2] < .3), 2, (n[:, 2] > .72) & (c[:, 2] > 2.6) & (pn(c, .6, 11294, 3) > -.10)), lambda V: V[:, 2] + .12, lambda V, N: rough(V, None, .85, 11296), paint, seed=seed); V = verts(b); r = np.random.default_rng(seed)
    for q in range(15): s = [.9, .7, .6][q] if q < 3 else r.uniform(.12, .34); x, y = [(-4.8, -.35), (4.7, -.45), (-3.6, 1.9)][q] if q < 3 else (r.choice([-1, 1]) * r.uniform(3.2, 5.0), r.uniform(-.7, .4)); rock(b, (x, y, .03), (s, s * .8, s * r.uniform(.25, .45)), key_seed(seed, q), planes=6, moss=.15, edge=.13)
    hi = V[V[:, 2] > 2.62]; lo = V[V[:, 2] < 2.6]; H = [support(hi[(hi[:, 0] >= a) & (hi[:, 0] <= c)]) for a, c in ((-6.2, -2.), (-2., 2.), (2., 6.2))] + [support(lo[lo[:, 0] < -4.75]), support(lo[lo[:, 0] > 4.65]), support(lo[(lo[:, 1] > 3.35) & (lo[:, 0] < .2)]), support(lo[(lo[:, 1] > 3.35) & (lo[:, 0] > -.2)]), disc_hull(.42, 0, 2.7, 8, (1.55, .95)), box_hull(-5., 5., .15, 4.6, -.2, .04)]
    return dict(buf=b, hulls=H, sharp=80., grid=.5, pivot="middle of the brow line (x = 0, y = 0) at ground, rock extends to +Y, buried 0.36 m", connections=[("shelter floor", (-1.5, 0, .05), (0, -1, 0))], view=dict(ground_z=0., az=-110, target_z=1.6, fill=.74), close=dict(at=(0, 1.6, 1.3), dist=5.6, pitch=3, az=-112, lens=28), notes="Long open hollow, 9 m wide and up to 2.7 m deep with 2.3 m of headroom at the brow and one natural pier. Big enough for a work yard, stalls or a few beds.")

def disc_hull(r, z0, z1, n, c): return [(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + r * math.sin(2 * math.pi * k / n), z) for z in (z0, z1) for k in range(n)]

# ---------------------------------------------------------------- soil and ground
def on_plane(field, S, YL, Z):
    """Evaluate a module field (made for a straight run) at free positions: S = way along the run, YL = depth, both per (x, y) cell."""
    n = S.shape; return np.broadcast_to(field(S.reshape(-1, 1, 1), YL.reshape(-1, 1, 1), Z), (S.size, 1, Z.shape[-1])).reshape(n[0], n[1], -1)

def rb_front(x, z):
    """Bank line of ORRA-0126 (period 6 m)."""
    per = RB_L; x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); lt = .015 + .19 * sstep(-.35, .55, np.sin(2 * np.pi * x / per - .5) + .8 * pn2(x, 0 * x, .7, 12620, 2, per)); lz = .80 + .17 * np.sin(2 * np.pi * x / per + 1.2) + .10 * pn2(x, 0 * x, .5, 1263, 1, per); S = np.exp(-((x % per - 1.75) / .72) ** 4)
    w = pn2(x, 0 * z, .34, 1261, 2, per); s1 = np.sin(2 * np.pi * x / per + 2.6); fl = pn2(x, z * .10, 1.9, 1262, 2, per); f = .62 + .30 * w + .20 * s1 + .13 * np.maximum(z, 0) + .13 * np.abs(fl) * sstep(.9, 1.3, z) * sstep(2.1, 1.9, z) + .40 * (1 - .6 * S) * np.exp(-((z - .42) / .24) ** 2) * (1 + .8 * w) + .10 * sstep(.02, .10, lt) * np.exp(-((z - lz) / np.maximum(lt, .05)) ** 4)
    f = f + sstep(.08, .18, pn2(x, z, .55, 1264, 2, per)) * sstep(1., 1.2, z) * .16 + S * (.34 * sstep(.8, 1.5, z) + .22 * sstep(1.7, 2.3, z) - .25 * sstep(.9, .1, z)); lip = (.26 + .16 * w - .10 * s1) * (1 - .8 * S)
    return f - lip * sstep(2.02, 2.14, z + .06 * fl) - .25 * sstep(.22, -.05, z) + .045 * pn2(x, z, 2.2, 1265, 2, per) + .03 * pn2(x, z, 5., 12640, 2, per)

def bluff_bend(seed):
    """River bank of 12 m, meshed straight and then bent 45 degrees round the river; a slumped bench breaks the middle."""
    b = Buf(); vox = .058; L = 12.; top = 2.4; Rf = L / (math.pi / 4); y_ = .62; win = lambda x: sstep(4.3, 6.6, x) * sstep(11.1, 9.1, x)
    zb = lambda x: .55 + .62 * sstep(4.4, 7.2, x) * sstep(11., 9.0, x) + .09 * np.sin(1.9 * x) + .05 * np.sin(4.7 * x + 1); bend = lambda V: np.c_[(Rf - y_ + V[:, 1]) * np.sin(V[:, 0] / Rf), y_ - Rf + (Rf - y_ + V[:, 1]) * np.cos(V[:, 0] / Rf), V[:, 2]]
    def yf(x, z): x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); f = rb_front(x, z); w = win(x); sl = -.42 + .22 * np.maximum(z, 0) + .16 * pn2(x, z, .9, 11261, 2) + .30 * sstep(.45, 1.25, z) + .20 * pn2(x, z * .5, .5, 11262, 2) + 1.35 * (1 - w); f = f + .75 * w * sstep(.95, 1.3, z); return f + (np.minimum(f, sl) - f) * sstep(zb(x) + .10, zb(x) - .05, z) * (w > 0)
    ztop = lambda x, y, f: top - .12 * np.exp(-np.maximum(y - f, 0) / .10) + .05 * pnoise_xy(x + 0 * y, y + 0 * x, RB_L, 7, 1266) * sstep(2.6, 2.0, y)
    fld = lambda X, Y, Z: (lambda f: np.maximum((f - Y) * .85, Z - ztop(X, Y, f)))(yf(X[:, 0], Z[0])[:, None, :])
    def paint(V, N, cav, C): z = V[:, 2]; bn = win(V[:, 0]) * (np.abs(z - zb(V[:, 0])) < .2) * (N[:, 2] > .4); C[:, 0] = np.clip(.95 - z * 1.1, .05, .9); C[:, 1] = .35 * sstep(.05, .4, pn(V, 1.4, 1267, 3, RB_L)) * (z < 1.6) + .3 * (z > 2.1) + .4 * bn; C[:, 2] = np.clip(C[:, 2] + .35 * (z > 1.95) * (N[:, 2] < .4), 0, 1); return C
    solid(b, fld, (-6 * vox, -1.0, -.40), (L + 6 * vox, 2.6, top + .16), vox, (EARTH, GRASS, SILT), lambda c, n: np.select([((c[:, 2] > 2.02) & (n[:, 2] > .35)) | ((win(c[:, 0]) > .4) & (c[:, 2] > .85) & (c[:, 2] < 1.45) & (n[:, 2] > .5)), c[:, 2] < .46 + .10 * pn2(c[:, 0], 0 * c[:, 0], .8, 12641, 2, RB_L)], [1, 2], 0), None, lambda V, N: .012 * pn(V, 5, 1268, 2, RB_L) + .018 * np.abs(pn(V, 2.2, 1269, 2, RB_L)), paint, seed=seed); V = verts(b); end_sheets(b, fld, [(0., -1), (L, 1)], (-.24, -.40), (2.58, top + .12), EARTH, step=.04); r = np.random.default_rng(seed)
    toe = lambda X, Y: -.30 + .34 * sstep(-1.35, .9, Y) + .035 * pnoise_xy(X, Y, RB_L, 9, 12610, 3) + .16 * win(X) * sstep(-1.3, -.4, Y); terrain(b, -.42, L + .42, -1.4, 1.2, .08, toe, (SILT, SHINGLE), lambda c, n: pn(c, .9, 12611, 2, RB_L) > .10, lambda V, N, cav, C: np.stack([np.clip(.8 - (V[:, 1] + .6) * .3, .3, 1), .15 * sstep(0, .4, pn(V, 1, 12612, 2, RB_L)), .4 + .3 * cav, .5 + 0 * cav], 1))
    n = 420; x, y = r.uniform(.12, L - .12, n), r.uniform(-1.3, .3, n); P = np.c_[x, y, toe(x[:, None], y[:, None])[:, 0]]; sz = .016 + .06 * r.random(n) ** 2; q = r.random(n) < .45; pebbles(b, P[q], sz[q], seed + 1, LIME, wet=.7, grime=.8); pebbles(b, P[~q], sz[~q], seed + 2, BROCK, wet=.6, grime=.4)
    for q, (x, y, s, m) in enumerate(((1.45, .02, .8, GRASS), (2.1, -.25, .5, EARTH), (4.4, -.1, .5, GRASS), (6.4, -.75, .7, EARTH), (8.0, -.85, .55, GRASS), (9.3, -.55, .8, EARTH), (10.8, -.1, .45, GRASS), (7.2, -.95, .3, EARTH))): rock(b, (x, y, one(toe, x, y)), (s, s * .75, s * .5), key_seed(seed, "sod", q), m, planes=9, amp=.04, bevel=.09, edge=.10, tilt=.45, moss=.5, wet=.35, grime=.8)
    for q in range(26): x = r.uniform(.4, L - .4); f = float(yf(x, 2.0)); D = r.uniform(.25, .65); root(b, [(x, f + .15, 2.08), (x + r.uniform(-.05, .05), f - .10, 2.02), (x + r.uniform(-.12, .12), f - .16, 2.0 - D * .5), (x + r.uniform(-.2, .2), f - .12, 2.0 - D)], r.uniform(.008, .022), .003, key_seed(seed, "rt", q), 1, 1)
    H = cells_hulls(V, np.linspace(0, L, 7), [-.4, 1.25, top], 2.6, 10) + [[(x, y, z) for x in (a, a + 3) for y, z in ((-1.4, -.45), (-1.4, -.28), (.9, .02), (.9, -.45))] for a in (0, 3, 6, 9)]; b.V = [bend(v) for v in b.V]; H = [[tuple(q) for q in bend(np.array(h, float))] for h in H]; e = bend(np.array([[L, y_, 0.]]))[0]; c45 = math.sqrt(.5)
    return dict(buf=b, clips=[((0, 0, 0), (-1, 0, 0), False), (tuple(e), (c45, -c45, 0), False)], hulls=H, module=None, tiles=(), sharp=80., grid=.5, pivot="upstream end (x = 0) at the bank foot, z = 0; foot line near y = 0.62, bends towards -Y with a radius of 15.3 m", connections=[("start", (0, y_, 0), (-1, 0, 0)), ("end", tuple(float(q) for q in e), (c45, -c45, 0))], view=dict(ground_z=-.30, az=-128, target_z=1.0, fill=.70), close=dict(at=tuple(float(q) for q in bend(np.array([[7.4, .2, .9]]))[0]), dist=3.8, pitch=8, az=-122),
        notes="Outer bank of a river bend, 12 m along the foot and 45 degrees. Both ends have the profile of ORRA-0126, so straight and bent modules can be joined; the end connection is at (10.80, -3.86) and turned by 45 degrees. A slumped turf bench at about z = 1.2 breaks the drop. River surface at about z = -0.15.")

def terrace_zigzag(seed):
    b = Buf(); vox = 8 / 146; L = 8.; YK = (.42, 2.40, 4.42, 6.40); RX = ((1.7, 6.0), (6.5, 2.2), (1.7, 6.0), (6.5, 2.2)); W = 1.22
    def carve(X, Y, Z):
        out = None
        for k, (y0, (xa, xb)) in enumerate(zip(YK, RX)): sg = 1 if xb > xa else -1; t = (X - xa) * sg / abs(xb - xa); rp = k + np.clip(t, 0, 1.3) + .012 * np.sin(5 * X + k); wv = .10 * np.sin(2.1 * X + k) + .05 * np.sin(5.3 * X); c = np.maximum(np.maximum(np.maximum(y0 - .9 - Y, Y - (y0 + W + wv + .12 * (Z - k))), (xa - X) * sg - .75 - .06 * np.sin(4 * Y)), rp - Z); c = np.maximum(c, k + .02 * 0 - Z); out = c if out is None else np.minimum(out, c)
        return out
    def fld(X, Y, Z): return np.maximum(np.minimum(terrace_field(X, Y, Z), terrace_field(X, Y - 4, Z - 2)), -carve(X, Y, Z) * .8)
    ramp = lambda c: np.any([(c[:, 1] > y0 - .35) & (c[:, 1] < y0 + W + .05) & (np.abs(c[:, 2] - (k + np.clip((c[:, 0] - xa) * (1 if xb > xa else -1) / abs(xb - xa), 0, 1))) < .14) & ((c[:, 0] - xa) * (1 if xb > xa else -1) > -.8) & ((c[:, 0] - xa) * (1 if xb > xa else -1) < abs(xb - xa) + .3) for k, (y0, (xa, xb)) in enumerate(zip(YK, RX))], 0)
    solid(b, fld, (-6 * vox, -.12, -.40), (L + 6 * vox, 8., 4.2), vox, (CLIFF, GRASS, EARTH), lambda c, n: np.where((n[:, 2] > .6) & ramp(c), 2, terrace_mats(c, n)), lambda V: V[:, 2] % 2 + 1.25, lambda V, N: rough(V, TE_L, .5, 1309), terrace_paint, seed=seed); end_sheets(b, fld, [(0., -1), (L, 1)], (-.12, -.40), (7.98, 4.16), EARTH, step=.04); r = np.random.default_rng(seed)
    for q in range(26): k = q % 4; s = r.uniform(.14, .46); xa, xb = RX[k]; lo, hi = min(xa, xb), max(xa, xb); x = r.uniform(.5, lo - .9) if (k % 2 == 0) == (r.random() < .5) and lo > 1.6 else r.uniform(min(hi + .2, 7.3), 7.5); rock(b, (x, YK[k] - .28 - r.uniform(0, .22), k + .02), (s, s * .8, s * .55), key_seed(seed, q), planes=7, moss=.5, edge=.12, wet=.1)
    H = []
    for k, (y0, (xa, xb)) in enumerate(zip(YK, RX)):
        sg = 1 if xb > xa else -1; zl = -.4 if k == 0 else k - .1; H.append(box_hull(0, L, y0 + W + .05, 8., zl, k + 1.)); s0 = xa - .8 * sg; H.append(box_hull(min(0 if sg > 0 else L, s0), max(0 if sg > 0 else L, s0), y0 + .16, y0 + W + .1, zl, k + .98)); H.append(box_hull(min(xb, L if sg > 0 else 0), max(xb, L if sg > 0 else 0), y0 + .16, y0 + W + .1, zl, k + .99)); H.append([(x, y, z) for y in (y0 + .05, y0 + W + .1) for x, z in ((xa, zl), (xb, zl), (xa, k + .01), (xb, k + 1.))])
    return dict(buf=b, clips=tile_clips(0, L), hulls=H, module=(8, 0, 0), tiles=("x",), sharp=80., grid=1., pivot="start of the run at the lower grade (x = 0, y = 0, z = 0); climbs 4 m over 8 m towards +Y", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (8, 0, 0), (1, 0, 0)), ("path foot", (1.2, .4, 0), (0, -1, 0)), ("upper grade", (4, 8, 4), (0, 1, 0))], view=dict(ground_z=0., az=-116, target_z=1.9, fill=.95), close=dict(at=(3.4, 1.0, .9), dist=4.4, pitch=16, az=-122), notes="Broad slope with four 1 m terraces and one zigzag path of four ramps, 1.1 m wide and about 13 degrees, from the lower to the upper grade. Its ends have the profile of two stacked ORRA-0130 flights.")

def grass_ridge(seed):
    b = Buf(); hx, hy = 7., 3.; cl = lambda X: .45 * np.sin(.55 * X + .6); tk = lambda Y: 1.35 + .35 * np.sin(.9 * Y)
    def hz(X, Y):
        w = pnoise_xy(X, Y, 16., 10, 11311, 3); u = X / 6.5; H = 1.42 * (1 - np.abs(u) ** 2.6) * (1 + .10 * np.sin(1.05 * X + 2.)); H = np.maximum(H, 0); d = (Y - cl(X)) / (2.35 + .25 * np.sin(.8 * X)) + .14 * w; h = H * sstep(1.02, .02, np.abs(d)); st = sstep(.2, .5, np.abs(d)) * sstep(1., .7, np.abs(d)); h = h + st * .028 * (np.abs(((h + .02 * w) / .16) % 1 - .5) * -2 + .5) * 2.
        t = np.abs(X - tk(Y)) + .06 * w; g = sstep(2.6, .40, t); h = h * (1 - .52 * g) - .03 * sstep(.55, .40, t) * (h > .02); tus = np.maximum(pnoise_xy(X, Y, 16., 60, 11313, 2), 0) * .06; return (h + tus * sstep(.40, .60, t)) * square_fade(X, Y, hx, hy, .35)
    on = lambda V: np.abs(V[:, 0] - tk(V[:, 1])) + .10 * pn(V, 1.2, 11314, 2)
    def paint(V, N, cav, C): n = pn(V, .7, 11315, 3); C[:, 1] = np.clip(.45 + .8 * n, 0, .9) * (on(V) > .5); C[:, 0] = np.clip(.25 * (1 - V[:, 2]), 0, 1); C[:, 3] = .5 + .4 * n; return C
    terrain(b, -hx, hx, -hy, hy, .062, hz, (GRASS, EARTH), lambda c, n: on(c) < .42, paint, skirt=.3, soil=EARTH); V = verts(b); r = np.random.default_rng(seed); big = []
    for q in range(16): s = [1.35, 1.1, .9, .8, .7][q] if q < 5 else r.uniform(.2, .5); x = [-3.4, -2.5, -4.3, 3.9, 4.6][q] if q < 5 else r.choice([-3.4, 4.2]) + r.normal(0, .8); y = float(cl(x)) - .75 + r.normal(0, .25); W = rock(b, (x, y, one(hz, x, y) - .02), (s, s * .55, s * .42), key_seed(seed, q), LIME, R=rot("z", .12 * math.cos(x) + r.normal(0, .12)) @ rot("x", .22), planes=8, edge=.10, bevel=.06, moss=.6, sink=.42); big += [W] * (s > .65)
    q = (np.abs(V[:, 1] - cl(V[:, 0])) < 2.4) & (V[:, 2] > .0); H = [support(V[q & (V[:, 0] >= a) & (V[:, 0] <= c)]) for a, c in ((-6.6, -3.4), (-3.6, -.9), (-1.1, .8), (.7, 2.1), (2.0, 4.2), (4.0, 6.6))]
    return dict(buf=b, hulls=H + [support(w) for w in big], sharp=60., grid=.5, pivot="middle of the ridge at ground; all edges of the 14 x 6 m footprint lie at z = 0 with a 0.3 m skirt", connections=[("track south", (float(tk(-3.)), -3, 0), (0, -1, 0)), ("track north", (float(tk(3.)), 3, 0), (0, 1, 0))], view=dict(ground_z=-.03, az=-112, target_z=.4, fill=.72), close=dict(at=(-3.2, -.7, .8), dist=3.8, pitch=16, az=-108), notes="Long low swell, 14 x 6 m and about 1.5 m high, with ribs of limestone breaking through and a trodden track over a saddle. Scatter the ground-cover batches over the green channel.")

def pavement_field(seed):
    b = Buf(); r = np.random.default_rng(seed); sets = []
    for q, a in enumerate((.18, 1.66)): J = joints(-6.5, 6.5, (1.35, 1.10)[q], r); sets.append((math.cos(a), math.sin(a), J, r.uniform(.03, .11, len(J) + 1), r.uniform(.18, .50, len(J) + 1)))
    pans = [(r.uniform(-3.6, 3.6), r.uniform(-2.7, 2.7), r.uniform(.14, .34), r.uniform(.03, .08)) for _ in range(18)]; tab = np.random.default_rng(11324); lv = tab.uniform(-.06, .05, 4096); gx, gy = tab.uniform(-.04, .04, 4096), tab.uniform(-.04, .04, 4096)
    def hz(X, Y):
        w1, w2 = pnoise_xy(X, Y, 14., 13, 11321, 3), pnoise_xy(X, Y, 14., 12, 11322, 3); Hh = .24 + .03 * pnoise_xy(X, Y, 14., 9, 11323, 3); dmin = np.full(X.shape, 9.); cut = np.zeros(X.shape); key = np.zeros(X.shape, int)
        for q, (c, s, J, W, D) in enumerate(sets): t = X * c + Y * s + .12 * (w1 if q == 0 else w2); i = np.clip(np.searchsorted(J, t), 1, len(J) - 1); da, db = t - J[i - 1], J[i] - t; k = np.where(da < db, i - 1, i); d = np.minimum(da, db) - W[k] * (.7 + .9 * np.abs(w2 if q == 0 else w1)); al = np.sin((-X * s + Y * c) * (.9 + .3 * (k % 3)) + k) > -.7; d = np.where(al | (W[k] > .07), d, np.maximum(d, .06)); cut = np.where(d < dmin, D[k], cut); dmin = np.minimum(dmin, d); key = key * 53 + i
        yy = Y + .35 * np.sin(.9 * X) + lv[(key * 17) % 4096] * 7; stp = .25 * (yy > -.9) + .27 * (yy > 1.35); Hh = Hh + stp + lv[key % 4096] + gx[(key * 7) % 4096] * (X % 1 - .5) + gy[(key * 13) % 4096] * (Y % 1 - .5); run = np.clip(1 - np.abs(((X * .24 + Y * .97) * 2.4 + 1.2 * w2) % 1 - .5) * 5., 0, 1); Hh = Hh - .05 * run * np.exp(-np.maximum(dmin, 0) / .30) - .06 * np.exp(-np.maximum(dmin, 0) / .05)
        for x, y, R, dp in pans: Hh = Hh - dp * sstep(1.05, .75, np.hypot(X - x, (Y - y) * 1.2) / R + .3 * w1)
        Hh = Hh - np.where(dmin < 0, cut * sstep(0, -.03, dmin), 0); ed = superell(X, Y, 4.45, 3.25, 2.8) + lv[(key * 31) % 4096] * 10 + .15 * w2; hard = superell(X, Y, 4.62, 3.42, 5.); return np.where(ed > .12, -.5, Hh) - .9 * sstep(-.08, .02, hard)
    fld = lambda X, Y, Z: (Z - hz(*np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]))[:, :, None]) * .75
    def paint(V, N, cav, C): dp = sstep(.10, -.10, V[:, 2]); n = pn(V, 1.1, 11325, 3); C[:, 1] = np.clip(dp * .7 * (.6 + n) + .35 * sstep(.08, .5, n), 0, 1); C[:, 0] = dp * .3; C[:, 3] = .45 + .5 * pn(V, .4, 11326, 1); return C
    solid(b, fld, (-4.95, -3.75, -.30), (4.95, 3.75, 1.02), .042, (LIME, GRASS), lambda c, n: (n[:, 2] > .55) & (pn(c, .55, 11327, 2) > .30) & (c[:, 2] < .72), None, lambda V, N: .008 * pn(V, 6, 11328, 2) + .014 * pn(V, 2., 11329, 2), paint, seed=seed, blur=2); V = verts(b); yb = lambda x: .35 * np.sin(.9 * x); H = []
    for x0 in (-4.6, -1.55, 1.5): x1 = x0 + 3.1; H += [[(x, y, z) for x in (x0, x1) for y in (-3.3, 3.3) for z in (-.28, .20)], [(x, y, z) for x in (x0, x1) for y in (-.75 - float(yb((x0 + x1) / 2)), 3.3) for z in (.1, .46)], [(x, y, z) for x in (x0, x1) for y in (1.5 - float(yb((x0 + x1) / 2)), 3.3) for z in (.4, .73)]]
    return dict(buf=b, hulls=H, sharp=80., grid=.5, pivot="middle of the field at ground; three levels at about 0.2, 0.46 and 0.73 m climb towards +Y, skirt buried 0.3 m", connections=[("low side", (0, -3.3, 0), (0, -1, 0)), ("high side", (0, 3.3, .73), (0, 1, 0))], view=dict(ground_z=0., az=-114, target_z=.2, fill=.70), close=dict(at=(-.3, -.6, .4), dist=3.2, pitch=24, az=-114), notes="Broad limestone pavement of 9 x 6.6 m in three steps of about 0.26 m, with grikes, basins and turf pockets. Collision is flat over the grikes so feet do not catch.")

def storm_beach(seed):
    b = Buf(); r = np.random.default_rng(seed); L = 8.; D = 9.; CR = ((2.3, .52, .75), (4.7, .92, .85), (7.2, 1.36, .95))
    def hz(X, Y):
        cu = .30 * np.sin(2 * np.pi * X * 2 / L) + .18 * pnoise_xy(X, Y, L, 5, 11331, 2); y = Y - cu * sstep(0, 1., Y) * sstep(D, D - 1.2, Y); h = .115 * np.maximum(y, 0)
        for yc, z, w in CR: h = h + (z - .115 * yc) * np.where(y < yc, np.exp(-((y - yc) / (w * 1.25)) ** 2), np.exp(-((y - yc) / (w * .62)) ** 2))
        return (h + .026 * pnoise_xy(X, Y, L, 26, 11333, 2)) * sstep(0, .4, Y) * sstep(D + .01, D - .5, Y) + .95 * sstep(D - .7, D, Y) * sstep(D - .5, D, Y)
    terrain(b, 0, L, 0, D, .10, hz, (SHINGLE,), None, lambda V, N, cav, C: np.stack([np.clip(.9 - V[:, 1] * .45, 0, .9), .35 * sstep(6.6, 8.6, V[:, 1]) + 0 * cav, .3 + .4 * cav, .5 + 0 * cav], 1), skirt=1.0); n = 2500; y = r.beta(1.25, 1.2, n) * (D - .25) + .1; x = r.uniform(0, L, n); g = np.interp(y, [0, 1.6, 2.4, 3.4, 4.8, 5.8, 7.2, 9], [.026, .040, .062, .040, .082, .048, .105, .055]); s = np.minimum(g * np.exp(r.normal(0, .36, n)), .20); z = hz(x[:, None], y[:, None])[:, 0]; dk = r.random(n) < .24; wet = np.clip(.95 - y * .5, 0, .9)
    pebbles(b, np.c_[x, y, z][~dk], s[~dk], seed, LIME, wet=wet[~dk], grime=.25, per=L); pebbles(b, np.c_[x, y, z][dk], s[dk], seed + 1, BROCK, wet=wet[dk], grime=.25, per=L)
    for q, (x0, y0, a, LL, rr) in enumerate(((1.1, 5.6, .15, 3.1, .13), (4.9, 3.45, -.22, 2.0, .085), (5.2, 5.75, .35, 1.7, .06))): T = np.linspace(0, 1, 12); P = [(x0 + LL * t * math.cos(a), y0 + LL * t * math.sin(a) + .10 * math.sin(3 * t + q), one(hz, x0 + LL * t * math.cos(a), y0 + LL * t * math.sin(a)) + rr * .75 + .05 * t) for t in T]; tube(b, P, np.linspace(rr, rr * .5, 12) * (1 + .12 * np.sin(np.arange(12) * 2.1 + q)), TIMBER, 12, key_seed(seed, "log", q), amp=.012, freq=6, grime=.3)
    PR = [(0, 0), (1.2, .22), (2.3, .52), (3.3, .42), (4.7, .92), (5.7, .70), (7.2, 1.36), (8.2, .98), (9, .95)]; H = [[(x, y, z) for x in (a, a + 4) for y, z in ((p[0], -.2), p, q, (q[0], -.2))] for a in (0, 4) for p, q in zip(PR[:-1], PR[1:])]
    return dict(buf=b, clips=tile_clips(0, L), hulls=H, module=(8, 0, 0), tiles=("x",), sharp=60., grid=1., pivot="start of the run at the seaward toe (x = 0, y = 0, z = 0); landward edge at y = 9, z = 0.95", connections=[("start", (0, 4.5, 0), (-1, 0, 0)), ("end", (8, 4.5, 0), (1, 0, 0)), ("land", (4, 9, .95), (0, 1, 0))], view=dict(ground_z=-.004, az=-116, target_z=.5, fill=.78), close=dict(at=(3.6, 4.4, .9), dist=3.2, pitch=20, az=-110), notes="Broad storm beach with three ridges, one for each size of storm: the highest and oldest has the largest stones and begins to turn green. Driftwood logs lie in the troughs. Repeats every 8 m; walk on the hulls.")

def root_bank(seed):
    b = Buf(); r = np.random.default_rng(seed); vox = .050; Hh = lambda x: (1.70 * sstep(-5.1, -3.6, x) * sstep(5.1, 3.7, x) * (1 + .14 * pn2(x, 0 * x, .5, 11340, 2)) - .30 * sstep(4.3, 5.0, np.abs(x))) * (1 - .0 * x); rp = lambda x: sstep(1.05, .55, np.abs(np.asarray(x) - .1)); lip = lambda x: -.05 + .018 * x * x + .26 * pn2(x, 0 * x, .55, 11341, 2)
    def fld(X, Y, Z):
        x, z = np.broadcast_arrays(X[:, 0], Z[0]); h = Hh(x); q = np.clip(z / np.maximum(h, .2), -.4, 1.2); f = lip(x) + .44 * np.exp(-((q - .30) / .20) ** 2) + .10 * q - .15 * sstep(.88, .95, q) - .35 * sstep(.14, -.1, q) + .009 * np.sin(z * 34 + 2.5 * pn2(x, z, .5, 11342, 2)) * sstep(.1, .3, q) + .055 * pn2(x * .22, z, 3., 11343, 3) + .05 * pn2(x, z, 1.6, 11344, 2)
        t = (Hh(X) + .05 * pnoise_xy(X + 0 * Y, Y + 0 * X, 12., 12, 11345) - .10 * np.exp(-np.maximum(Y - lip(X), 0) / .10)); d = np.maximum((f[:, None, :] - Y) * .85, Z - t); path_ = (np.clip((Y + .35) / 2.95, 0, 1)) * 1.62 + .03 * np.sin(4 * Y); cut = np.maximum(np.abs(X - .1 - .12 * np.sin(1.7 * Y)) - .62 - .32 * np.maximum(Z - path_, 0), path_ - Z); return np.minimum(np.maximum(d, -cut), np.maximum(np.maximum(np.abs(X - .1) - 1.0, Z - path_ - .0), -.42 - Y))
    onp = lambda c: np.abs(c[:, 0] - .1 - .12 * np.sin(1.7 * c[:, 1])) < .60
    def paint(V, N, cav, C): q = V[:, 2] / np.maximum(Hh(V[:, 0]), .2); C[:, 0] = np.clip(.72 - q * .9, .05, .70); C[:, 1] = (.3 * (q > .85) + .25 * sstep(.1, .4, pn(V, 1.5, 11346, 3)) * (q < .5)) * (1 - onp(V)); return C
    solid(b, fld, (-5., -.95, -.36), (5., 2.9, 2.1), vox, (SILT, EARTH, GRASS), lambda c, n: np.select([onp(c) & (n[:, 2] > .5), (n[:, 2] > .45) & (c[:, 1] > lip(c[:, 0]) - .15) & (c[:, 2] > .55 * Hh(c[:, 0])), c[:, 2] > .26 * Hh(c[:, 0]) + .12 * pn(c, 1.2, 11347, 2)], [1, 2, 1], 0), None, lambda V, N: .010 * pn(V, 5, 11348, 2) + .012 * pn(V, 2, 11349, 2), paint, seed=seed); V = verts(b); h1 = lambda x: float(Hh(np.array([x]))[0]); l1 = lambda x: float(lip(np.array([x]))[0]); CT = ((-2.7, .85), (2.75, .95))
    for t, (cx, cy) in enumerate(CT):
        for q in range(11):
            x1 = cx + [-1.0, -.45, .1, .6, 1.05][q % 5] + r.normal(0, .14); big = q % 3 == 1; r0 = r.uniform(.075, .125) if big else r.uniform(.022, .052); a = (cx + .22 * (x1 - cx), cy - .10); drop = r.uniform(.55, 1.05) * h1(x1); out = r.uniform(.05, .28); mx = (a[0] + x1) / 2
            root(b, [(a[0], a[1], h1(a[0]) + .03), (mx, (a[1] + l1(x1)) / 2, h1(mx) + .01), (x1, l1(x1) + .05, h1(x1) + .01), (x1, l1(x1) - .08, h1(x1) - .10), (x1 + r.uniform(-.1, .1), l1(x1) - out, h1(x1) - drop * .45), (x1 + r.uniform(-.2, .2), l1(x1) - out * r.uniform(.4, 1.3), h1(x1) - drop)], r0, .010, key_seed(seed, "r", t, q), 3 if big else 2, 0, .45)
    for q in range(26): x = r.choice([-1, 1]) * r.uniform(1.2, 4.0); z = h1(x) * r.uniform(.60, .86); D = r.uniform(.12, .45); root(b, [(x, l1(x) + .25, z + .03), (x, l1(x) - .02, z), (x + r.uniform(-.07, .07), l1(x) - .09, z - D * .5), (x + r.uniform(-.12, .12), l1(x) - .10, z - D)], r.uniform(.005, .011), .002, key_seed(seed, "f", q), 1, 1)
    H = [support(V[(V[:, 0] >= a) & (V[:, 0] <= c)]) for a, c in ((-5., -2.9), (-2.9, -.78), (.95, 2.9), (2.9, 5.))] + [[(x, y, z) for x in (-.9, 1.1) for y, z in ((-.4, -.3), (-.38, 0), (2.6, 1.62), (2.9, 1.62), (2.9, -.3))]]
    return dict(buf=b, hulls=H, sharp=75., grid=.5, pivot="middle of the bank lip at the foot (x = 0, y = 0, z = 0), bank body to +Y, buried 0.36 m", connections=[("path, water side", (.1, -.38, 0), (0, -1, 0)), ("path, land side", (.1, 2.7, 1.62), (0, 1, 0)), ("tree west", (CT[0][0], CT[0][1], h1(CT[0][0])), (0, 0, 1)), ("tree east", (CT[1][0], CT[1][1], h1(CT[1][0])), (0, 0, 1))], view=dict(ground_z=0., az=-112, target_z=.8, fill=.72), close=dict(at=(2.4, -.05, .9), dist=3.0, pitch=6, az=-105), notes="Ten metres of river bank, 1.7 m high, held by the roots of two trees; place trees at the two marked points. Between them a trodden path of 1.2 m goes down to the water at 29 degrees.")

def mud_flat(seed):
    b = Buf(); L = 8.; xc = lambda Y: .95 * np.sin(2 * np.pi * Y / L) + .40 * np.sin(4 * np.pi * Y / L + 1.); und = lambda X, Y: .016 * pnoise_xy(X, Y, L, 5, 11351, 2, L); ch = lambda X, Y: np.abs(X - xc(Y)) + .18 * pnoise_xy(X, Y, L, 9, 11352, 2, L)
    def hz(X, Y): d = ch(X, Y); br = .5 * (1 + np.tanh((np.abs(X - xc(Y) - .02) - .16) / .06)); return -.045 + und(X, Y) - .24 * sstep(.86, .22, d) - .035 * (1 - br) * sstep(.5, .2, d) + .012 * np.sin(4.5 * np.pi * (Y + .25 * np.sin(np.pi * X))) * sstep(.55, .25, d) + .010 * pnoise_xy(X, Y, L, 36, 11353, 2, L)
    terrain(b, -4, 4, -4, 4, .075, hz, (SILT,), None, lambda V, N, cav, C: np.stack([.95 + 0 * cav, 0 * cav, np.clip(.65 + .3 * cav, 0, 1), .4 + 0 * cav], 1), skirt=.30)
    for poly, i in periodic_cells(L, .62, 1135, relax=2):
        r = np.random.default_rng(key_seed(1135, i)); c0 = poly_centroid(poly); cw = (c0 + L / 2) % L - L / 2; d = float(ch(cw[:1], cw[1:])[0])
        if d < .80: continue
        parts = split_cell(poly - c0, r) if r.random() < .5 or d < 1.3 else [poly - c0]
        if d < 1.25 or r.random() < .25: parts = [z for p in parts for z in split_cell(p, r)]
        wet = float(np.clip(1.25 - .42 * d, .08, .92)); curl = (.050 - .044 * wet) * r.uniform(.55, 1.35); h0 = float(und(cw[:1], cw[1:])[0]) - .09 * sstep(1.25, .85, d)
        for k, p in enumerate(parts):
            q = inset_poly(p, r.uniform(.005, .016) * (1 - .3 * wet))
            if q is None or poly_area(q) < .008: continue
            stone(b, q + c0, GROUND, h0 + r.uniform(-.005, .005), .050, CLAY, key_seed(1135, i, k), .062, rr=.007, dome=-.006, amp=.005, freq=6, corner=.010, tilt=.022, wob=.05, back=False, wet=wet, moss=.10 * (wet > .5), grime=r.uniform(.25, .75), chips=.010); A = b.V[-1]; Q = q + c0; e = np.roll(Q, -1, 0) - Q; ln = np.hypot(*e.T); nn = np.stack([-e[:, 1], e[:, 0]], 1) / ln[:, None]; dd = np.abs(((A[:, None, :2] - Q[None]) * nn[None]).sum(-1)); dm = -np.log(np.exp(-dd / .03).sum(1)) * .03; A[:, 2] += curl * (1 + .7 * noise3(np.c_[A[:, :2] - c0, 0 * A[:, 0] + i] * 3, 11354)) * np.clip(1 - dm / .15, 0, 1) ** 2.2
    H = [box_hull(-4, -1.75, -4, 4, -.3, 0), box_hull(1.75, 4, -4, 4, -.3, 0), box_hull(-1.8, 1.8, -4, 4, -.4, -.20)]; ys = np.linspace(-4, 4, 9)
    for y0, y1 in zip(ys[:-1], ys[1:]): c = float(xc((y0 + y1) / 2)); H += [box_hull(-1.8, c - .75, y0, y1, -.3, 0)] * (c - .75 > -1.7) + [box_hull(c + .75, 1.8, y0, y1, -.3, 0)] * (c + .75 < 1.7)
    return dict(buf=b, clips=tile_clips(-4, 4, -4, 4), hulls=H, module=(8, 8, 0), tiles=("x", "y"), sharp=50., grid=1., pivot="middle of the 8 x 8 m tile, z = 0 at the mean plate surface", connections=[("x-", (-4, 0, 0), (-1, 0, 0)), ("x+", (4, 0, 0), (1, 0, 0)), ("channel south", (float(xc(-4.)), -4, -.25), (0, -1, 0)), ("channel north", (float(xc(4.)), 4, -.25), (0, 1, 0))], view=dict(ground_z=-.34, az=-116, eye=2.9, fill=.72), close=dict(at=(.4, -1.2, -.05), dist=3.4, pitch=24, az=-112), notes="Broad mud flat with a drying channel that winds through it. Tiles on all four sides without rotation; neighbouring tiles continue the channel along Y. Put a water plane at z = -0.17 for a trickle. Channel floor is 0.25 m down, so a body can step in and out.")

def wet_hollow(seed):
    b = Buf(); hx, hy = 5., 3.75; IS = ((-1.55, .35, .95, .70), (1.35, -.75, .70, .55)); inl = lambda Y: 2.1 + .35 * np.sin(1.4 * Y)
    def q_(X, Y): return np.hypot(X / 4.1, (Y + .25 * np.sin(.9 * X)) / 2.85) + .16 * pnoise_xy(X, Y, 12., 9, 11361, 3)
    def hz(X, Y):
        w = pnoise_xy(X, Y, 12., 10, 11362, 3); q = q_(X, Y); h = -.66 * sstep(1.0, .48, q); isl = 0 * X
        for x, y, a, c in IS: isl = np.maximum(isl, sstep(1.15, .45, np.hypot((X - x) / a, (Y - y) / c) + .15 * w))
        h = h + .60 * isl * (h < 0); gr = np.exp(-((X - inl(Y)) / .30) ** 2) * sstep(.8, 1.7, Y); h = np.minimum(h, h * (1 - gr) - .36 * gr * sstep(3.75, 2.9, Y) - .0 * gr) ; tus = np.maximum(pnoise_xy(X, Y, 12., 46, 11363, 2), 0) * .07 * (h > -.40) + .012 * w; return (h + tus) * square_fade(X, Y, hx, hy, .30)
    wetq = lambda c: c[:, 2] + .06 * pn(c, 1.2, 11364, 2)
    terrain(b, -hx, hx, -hy, hy, .062, hz, (GRASS, SILT, EARTH), lambda c, n: np.select([wetq(c) < -.42, (wetq(c) < -.28) | (n[:, 2] < .80)], [1, 2], 0), lambda V, N, cav, C: np.stack([np.clip(.10 - V[:, 2] * 1.1, .1, .72), np.clip(.5 * (V[:, 2] > -.35) + .3 * pn(V, .8, 11365, 3), 0, .9), np.clip(.3 + .35 * cav, 0, 1), .5 + 0 * cav], 1), skirt=.72, soil=EARTH); r = np.random.default_rng(seed)
    for q in range(17): a = r.uniform(0, 6.283); s = r.uniform(.12, .5); x, y = 3.75 * math.cos(a), 2.5 * math.sin(a); rock(b, (x, y, one(hz, x, y)), (s, s * .8, s * .6), key_seed(seed, q), LIME, planes=9, edge=.09, moss=.6, wet=.3, sink=.42)
    P = [(-3.2 + 3.1 * t, -1.45 + .75 * t + .08 * math.sin(4 * t), max(one(hz, -3.2 + 3.1 * t, -1.45 + .75 * t), -.60) + .13 + .05 * t) for t in np.linspace(0, 1, 14)]; tube(b, P, np.linspace(.17, .10, 14) * (1 + .10 * np.sin(np.arange(14) * 2.3)), TIMBER, 14, key_seed(seed, "log"), amp=.016, freq=6, grime=.7, wet=.3, moss=.32)
    for q in range(4): i = 3 + 2 * q; root(b, [np.array(P[i]), np.array(P[i]) + (r.uniform(-.1, .1), .10 * (-1) ** q, .22), np.array(P[i]) + (r.uniform(-.2, .2), .18 * (-1) ** q, .40)], .032, .010, key_seed(seed, "br", q), 0, 2, 0.)
    V = b.V[0]; H = [[(x, y, z) for x in (-hx, hx) for y in (-hy, hy) for z in (-.98, -.66)]]; ring = [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2 * math.pi, 13)]
    for (c0, s0), (c1, s1) in zip(ring[:-1], ring[1:]): o = [(np.clip(c * 9, -hx, hx), np.clip(s * 9, -hy, hy)) for c, s in ((c0, s0), (c1, s1))]; o += [(np.sign(c0 + c1) * hx, np.sign(s0 + s1) * hy)] * (len({abs(p[0]) == hx for p in o}) == 2); H.append([(x, y, z) for x, y in o for z in (-.8, -.02)] + [(4.05 * c, 2.75 * s, z) for c, s in ((c0, s0), (c1, s1)) for z in (-.8, -.06)] + [(2.5 * c, 1.7 * s, z) for c, s in ((c0, s0), (c1, s1)) for z in (-.8, -.62)])
    H += [support(V[(np.hypot((V[:, 0] - x) / a, (V[:, 1] - y) / c) < 1.0)]) for x, y, a, c in IS]
    return dict(buf=b, hulls=H, sharp=60., grid=.5, pivot="middle at ground; all edges of the 10 x 7.5 m footprint lie at z = 0; cut the landscape or lower it by 0.75 m under the piece", connections=[("inflow", (float(inl(3.75)), 3.75, 0), (0, 1, 0))], view=dict(ground_z=-.70, az=-114, eye=3.6, fill=.74), close=dict(at=(-.8, -.6, -.3), dist=3.6, pitch=22, az=-112), notes="Broad wet hollow, 0.65 m deep, with two dry islands, a sunken log and a small inflow from the north. For standing water put a plane at z = -0.42: islands, log and margin stay above it. Sides about 25 degrees.")

def tidal_platform(seed):
    b = Buf(); r = np.random.default_rng(seed); vox = .064; L = 8.; D = 11.; FR = []; rr = np.random.default_rng(11370)
    for yb, top in ((.55, -1.72), (2.4, -1.40), (4.3, -1.08), (6.1, -.74), (7.9, -.38), (9.5, -.03)): J = ijoints(L, .8, 2.8, rr); FR.append((yb, top, J, rr.uniform(-.55, .50, len(J)), rr.uniform(-.28, .28, len(J))))
    GX = ((2.15, 7.6, .36, .34), (6.2, 5.2, .46, .40)); gx = lambda Y, k: GX[k][0] + .38 * np.sin(.75 * Y + 2 * k) + .10 * np.sin(2.3 * Y + k); pots = [(r.uniform(.8, 7.2), r.uniform(1.2, 9.6), r.uniform(.16, .48), r.uniform(.14, .34)) for _ in range(15)]
    pots = [p for p in pots if min(abs(p[0] - float(gx(p[1], k))) for k in (0, 1)) > p[2] + .55]
    def hz(X, Y):
        w, w2 = pnoise_xy(X, Y, L, 9, 11371, 3), pnoise_xy(X, Y, L, 24, 11372, 2); H = np.full(X.shape, -2.12)
        for yb, top, J, o, yaw in FR: c = X % L; i = np.searchsorted(J, c); n = len(J); a, bb = J[(i - 1) % n], J[i % n]; mid = ((c - a) % L) - .5 * ((bb - a) % L); fr = yb + o[i % n] + yaw[i % n] * mid + .12 * w + .05 * w2; t = top + .030 * (Y - yb - 1) + .035 * w + .012 * w2; H = np.where(Y > fr, np.maximum(H, t - .08 * np.exp(-np.maximum(Y - fr, 0) / .06)), H)
        for k, (x0, y1, wd, dp) in enumerate(GX): d = np.abs(X - gx(Y, k) - .10 * w) - wd * sstep(y1 + .6, y1 - 1.5, Y) * (1 + .35 * w); flo = -2.02 + .10 * Y + .05 * w; H = np.where(Y < y1 + .5, np.minimum(H, np.maximum(flo, H - (dp + .35) * sstep(.10, -.12, d))), H)
        for x, y, R, dp in pots: H = H - dp * sstep(1.08, .82, np.hypot(X - x, Y - y) / R + .12 * w2)
        return np.where(Y > 10.4, H + (0. - H) * sstep(10.4, D, Y), H)
    fld = lambda X, Y, Z: (Z - hz(*np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]))[:, :, None]) * .75
    def paint(V, N, cav, C): n = pn(V, 1., 11375, 3, L); low = sstep(-.25, -1.5, V[:, 2]); C[:, 0] = np.clip(.30 + .60 * low + .3 * np.clip(cav, 0, 1), 0, 1); C[:, 1] = np.clip(low * .6 * (.7 + 1.6 * n) * np.clip(N[:, 2] + .3, 0, 1), 0, .85); C[:, 3] = .30 + .3 * (1 - low); return C
    solid(b, fld, (-6 * vox, -.04, -2.16), (L + 6 * vox, D, .34), vox, (CLIFF, LIME), lambda c, n: n[:, 2] > .70, lambda V: V[:, 2] + 2.4, lambda V, N: .012 * pn(V, 5, 11376, 2, L) + .018 * pn(V, 1.6, 11377, 2, L), paint, seed=seed, blur=2); end_sheets(b, fld, [(0., -1), (L, 1)], (-.04, -2.14), (D - .02, .30), CLIFF, step=.05); P, S_ = [], []
    for x, y, R, dp in pots: n = int(5 + R * 30); a, q = r.uniform(0, 6.283, n), np.sqrt(r.random(n)) * R * .7; P.append(np.c_[x + q * np.cos(a), y + q * np.sin(a)]); S_.append(r.uniform(.02, .06, n) * (.6 + R))
    for k, (x0, y1, wd, dp) in enumerate(GX): n = 90; y = r.uniform(.3, y1 - .6, n); P.append(np.c_[gx(y, k) + r.uniform(-.7, .7, n) * wd, y]); S_.append(r.uniform(.03, .10, n))
    P = np.concatenate(P); pebbles(b, np.c_[P, hz(P[:, :1], P[:, 1:])[:, 0] + .004], np.concatenate(S_), seed, LIME, wet=.85); H = []
    for k, (yb, top, *_ ) in enumerate(FR):
        y1 = D if k == 5 else FR[k + 1][0] + .4
        if yb > GX[0][1]: H.append(box_hull(0, L, yb, y1, -2.1, top + .02)); continue
        xs = [0.] + [q for j in (0, 1) if yb < GX[j][1] for q in (float(gx((yb + y1) / 2, j)) - GX[j][2] - .1, float(gx((yb + y1) / 2, j)) + GX[j][2] + .1)] + [L]; H += [box_hull(a, c, max(yb, 0), y1, -2.1, top + .02) for a, c in zip(xs[::2], xs[1::2])]
    H.append(box_hull(0, L, 0, 8., -2.3, -1.85))
    return dict(buf=b, clips=tile_clips(0, L), hulls=H, module=(8, 0, 0), tiles=("x",), sharp=80., grid=1., pivot="start of the run at the seaward edge (x = 0, y = 0); z = 0 at the landward edge y = 11, seaward foot at z = -2.1", connections=[("start", (0, 5.5, -.9), (-1, 0, 0)), ("end", (8, 5.5, -.9), (1, 0, 0)), ("land", (4, 11, 0), (0, 1, 0))], view=dict(ground_z=-2.10, az=-118, eye=3.4, fill=.84, target_z=-.9), close=dict(at=(3.0, 4.2, -1.1), dist=4.4, pitch=22, az=-112), notes="Broad wave-cut platform, 11 m deep, in six ledges of 0.32 to 0.36 m with two surge gullies that let the sea run far in. High water at z = -0.9 covers the lower half, low water at z = -2.0 uncovers all of it. Repeats every 8 m.")

def gully_topz(x): return 1.05 + 2.35 * sstep(.2, 5.8, x)
def gully_front(x, z, rl=((.75, .20), (1.65, .30), (2.5, .22), (3.35, .38), (4.35, .28), (5.2, .36))):
    """Face of ORRA-0138; x > 6 continues it at full height."""
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); T = gully_topz(x); q = np.clip(z / T, -.2, 1.1); f = .30 + .50 * np.maximum(z, 0) + .10 * pn2(x, z, .7, 1381, 2)
    for k, (xr, dp) in enumerate(rl): c = xr + .16 * np.sin(z * 2.2 + k * 2) + .06 * pn2(x, z, 1.4, 1382, 1); wd = .20 + .26 * (1 - q); f = f + dp * np.clip(1 - np.abs(x - c) / wd, 0, 1) ** 1.2 * sstep(1.02, .72, q) * sstep(-.1, .30, q); f = f - .16 * dp * np.exp(-((np.abs(x - c) - wd) / .10) ** 2)
    rk = sstep(.62, .48, q + .08 * pn2(x, z, .8, 1383, 2)); return f - .85 * bed_relief(x, z + .10, 138, None, amp=.26, fallen=.12, sp=(2., 4.5)) * rk - .10 * sstep(.86, .95, q)

def gully_head(seed):
    """The gully walls of ORRA-0138 run together in a half circle; a chute breaks the back wall."""
    b = Buf(); vox = .066; Rg = 1.7; SL = 6.6; H0 = 3.4; ks = SL / math.pi; RL = ((.75, .20), (1.65, .30), (2.5, .22), (3.35, .38), (4.35, .28), (5.2, .36), (7.3, .30), (8.25, .42), (9.35, .95), (10.4, .40), (11.35, .28))
    def polar(X, Y): X, Y = np.broadcast_arrays(X, Y); Xp = np.maximum(X, 0); return np.arctan2(Xp, Y + Rg) * ks, np.hypot(Xp, Y + Rg) - Rg
    def front(S, Z): f = gully_front(6 + S, Z, RL); f0 = gully_front(6 + 0 * S, Z, RL); w = sstep(SL - 1.3, SL - .1, S); return f * (1 - w) + f0 * w
    chute = lambda S: bell(S, 3.35, .62, 2.4)
    def straight(S, YL, Z): f = front(S[:, 0], Z[0])[:, None, :]; T = H0 + .05 * pnoise_xy(S * 1.3, YL, 8., 9, 1384) * sstep(0, .6, S) * sstep(SL, SL - .6, S) - .16 * np.exp(-np.maximum(YL - f, 0) / .16) - chute(S) * (1.5 * np.clip(1 - (YL - 1.2) / 2.8, 0, 1)); return np.maximum((f - YL) * .75, Z - T)
    def fld(X, Y, Z): S, YL = polar(X[:, :, 0], Y[:, :, 0]); return on_plane(straight, S, YL, Z)
    SY = lambda V: polar(V[:, 0], V[:, 1])
    qq = lambda c: c[:, 2] / H0 + .08 * pn2(6 + SY(c)[0], c[:, 2], .8, 1383, 2)
    def paint(V, N, cav, C): C[:, 0] = np.clip(.35 - .12 * V[:, 2], 0, 1) + .35 * np.clip(cav, 0, 1) + .35 * chute(SY(V)[0]) * (V[:, 2] < 3.); C[:, 1] = np.clip(N[:, 2], 0, 1) * .4 * sstep(-.1, .4, pn(V, 1.2, 1385, 3)); return C
    solid(b, fld, (-6 * vox, -7.4, -.42), (5.7, 4., 3.62), vox, (CLIFF, EARTH, GRASS), lambda c, n: np.select([(c[:, 2] > H0 - .30) & (n[:, 2] > .55), qq(c) > .55], [2, 1], 0), lambda V: V[:, 2] + .10, lambda V, N: rough(np.c_[V[:, 0] + 6, np.abs(V[:, 1] + Rg) - Rg, V[:, 2]], None, .6, 1386), paint, seed=seed); end_sheets(b, fld, [(0., -1)], (-7.4, -.42), (3.98, 3.56), EARTH, step=.045); r = np.random.default_rng(seed)
    fan = lambda X, Y: (lambda q: -.10 + .62 * np.clip(1 - np.hypot(X - 1.55, Y + Rg) / 1.7, 0, 1) + .10 * sstep(-.55, .1, q[1]) + .03 * pnoise_xy(X, Y, 8., 20, 1387, 2) - .07 * np.exp(-((Y + Rg + .15 * np.sin(2 * X)) / .22) ** 2))(polar(X, Y))
    terrain(b, 0, 2.6, -2 * Rg - 1.0, 1.0, .06, fan, (EARTH, GRAVEL), lambda c, n: pn(c, 1.2, 1388, 2) > .02, lambda V, N, cav, C: np.stack([.35 + 0 * cav, 0 * cav, .4 + .3 * cav, .45 + 0 * cav], 1)); n = 230; a = r.uniform(-1.4, 1.4, n); q = np.sqrt(r.random(n)) * 1.75; x, y = np.maximum(q * np.cos(a), .08), -Rg + q * np.sin(a); pebbles(b, np.c_[x, y, fan(x[:, None], y[:, None])[:, 0]], r.uniform(.018, .075, n), seed, LIME, flat=(.6, .95), wet=.2)
    for q in range(19): s = [.85, .7][q] if q < 2 else r.uniform(.14, .5); a = [.25, -.7][q] if q < 2 else r.uniform(-1.4, 1.4); d = r.uniform(.9, 1.75); x, y = max(d * math.cos(a), s * .7), -Rg + d * math.sin(a); rock(b, (x, y, max(0, one(fan, x, y))), (s, s * .8, s * .5), key_seed(seed, q), planes=7, moss=.25, edge=.13)
    H = []; A_ = np.linspace(0, math.pi, 8); pt = lambda a, yl, z: (float(np.clip((Rg + yl) * math.sin(a), 0, 5.7)), float(np.clip(-Rg + (Rg + yl) * math.cos(a), -7.4, 4.)), z)
    for a0, a1 in zip(A_[:-1], A_[1:]): mid = abs((a0 + a1) / 2 - math.pi / 2) < .2; tz = 2.2 if mid else H0; H.append([pt(a, yl, z) for a in (a0, a1) for yl, z in ((.25, -.4), (.35, .1), (.40 + .5 * tz, tz), (4.0, H0 if not mid else 2.9), (4.0, -.4))])
    return dict(buf=b, clips=[((0, 0, 0), (-1, 0, 0), False)], hulls=H, sharp=80., grid=.5, module=None, tiles=(), pivot="where the +Y wall begins (x = 0, y = 0) at the gully floor; the opposite wall begins at y = -3.4", connections=[("wall A, 3.4 m high", (0, .5, 0), (-1, 0, 0)), ("wall B, 3.4 m high", (0, -3.9, 0), (-1, 0, 0)), ("gully floor", (0, -1.7, 0), (-1, 0, 0))], view=dict(ground_z=-.02, az=-158, target_z=1.4, fill=.86, eye=3.2), close=dict(at=(2.2, -1.7, 1.2), dist=4.6, pitch=8, az=-176), notes="Closed upper end of a gully with a water chute in the back wall. Wall A continues ORRA-0138 at its high end; wall B continues the same module mirrored in Y. The floor is 3.4 m wide. No way up: blocking on all sides.")

def terrace_nose(seed):
    b = Buf(); vox = .044; SL = 5.2
    def polar(X, Y): X, Y = np.broadcast_arrays(X, Y); a = np.arctan2(np.maximum(X, 0), np.maximum(4 - Y, 1e-6)); a = np.where(Y > 4, np.pi / 2, a); return a / (np.pi / 2) * SL, 4 - np.where(Y > 4, np.maximum(X, 0), np.hypot(np.maximum(X, 0), 4 - Y))
    def fld(X, Y, Z): S, YL = polar(X[:, :, 0], Y[:, :, 0]); en = sstep(0, 1.1, S) * sstep(SL, SL - 1.1, S); YL = YL + en * (.26 * np.sin(1.9 * S + .8) + .16 * np.sin(4.3 * S + YL) - .50 * bell(S, 3.15, .42) * sstep(1.6, .9, YL)); d = on_plane(terrace_field, S, YL, Z); d0 = on_plane(terrace_field, 0 * S, YL, Z); w = sstep(SL - 1.4, SL - .05, S)[:, :, None]; return d * (1 - w) + d0 * w
    solid(b, fld, (-6 * vox, -.12, -.40), (4.12, 4 + 6 * vox, 2.2), vox, (CLIFF, GRASS, EARTH), terrace_mats, lambda V: V[:, 2] + 1.25, lambda V, N: rough(V, TE_L, .55, 1309), terrace_paint, seed=130); end_sheets(b, fld, [(0., -1)], (-.12, -.40), (4., 2.16), EARTH); n0 = len(b.V); end_sheets(b, lambda X, Y, Z: np.swapaxes(fld(np.asarray(4 - Y).reshape(-1, 1, 1), np.array([[[4.]]]), Z), 0, 1), [(0., 1)], (-.12, -.40), (4., 2.16), EARTH)
    for i in range(n0, len(b.V)): v = b.V[i]; b.V[i] = np.c_[4 - v[:, 1], 4 + 0 * v[:, 0], v[:, 2]]
    r = np.random.default_rng(seed)
    for q in range(23): k = q % 2; s = r.uniform(.12, .42); a = r.uniform(.12, 1.45) if q < 17 else .95 + r.normal(0, .08); d = 4 - (.18, 2.02)[k] + r.uniform(0, .22); rock(b, (d * math.sin(a), 4 - d * math.cos(a), (0., 1.02)[k]), (s, s * .8, s * .55), key_seed(seed, q), planes=7, moss=.5, edge=.12, wet=.1)
    A_ = np.linspace(0, math.pi / 2, 5); H = [[(R * math.sin(a), 4 - R * math.cos(a), z) for a in A_ for z in (z0, z1)] + [(0, 4, z0), (0, 4, z1)] for R, z0, z1 in ((3.45, -.4, .98), (1.38, .9, 2.))]
    return dict(buf=b, clips=[((0, 0, 0), (-1, 0, 0), False), ((0, 4, 0), (0, 1, 0), False)], hulls=H, module=None, tiles=(), sharp=80., grid=1., pivot="terrace side at the lower grade (x = 0, y = 0, z = 0); turns round the point (0, 4)", connections=[("terrace facing -Y", (0, 0, 0), (-1, 0, 0)), ("terrace facing +X", (4, 4, 0), (0, 1, 0)), ("upper grade", (0, 4, 2), (0, 1, 0))], view=dict(ground_z=0., az=-52, target_z=.9, fill=.9), close=dict(at=(2.2, 1.6, .9), dist=3.2, pitch=16, az=-48), notes="Terraces that turn 90 degrees round a hill spur. x = 0 mates with the x = 8 end of ORRA-0130, the other side with the x = 0 end of the same module turned by +90 degrees (Unreal: -90).")

def coast_range(seed):
    """Backdrop: 900 m of coast with a headland line in front and two rows of hills behind."""
    b = Buf(); nx = max(60, int(230 * DETAIL)); xs = np.linspace(-450, 450, nx + 1); n1 = lambda f, sd, o=3, k=0.: fbm3(np.c_[xs * f, 0 * xs + k, 0 * xs], sd, o); ends = sstep(1., .80, np.abs(xs) / 450); r = np.random.default_rng(seed)
    def strip(P, vmap):
        m = P.shape[1]; V = P.reshape(-1, 3); I = np.arange(len(V)).reshape(nx + 1, m); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); N, _ = vnormals(V, F); UV = np.stack([np.repeat(xs, m), vmap(P).ravel()], 1) / TILE_M[RIDGE]; C = np.stack([np.clip(.5 - V[:, 2] * .2, 0, .6), np.clip((N[:, 2] - .55) * 1.8, 0, .9), np.clip(.45 - N[:, 2] * .4, 0, 1), np.full(len(V), .4)], 1); b.add(V, F, UV[F], C, RIDGE)
    top = (30 + 20 * n1(.008, 11401) + 9 * n1(.03, 11402) - 22 * bell(xs, 95, 34) - 14 * bell(xs, -190, 26) + 12 * bell(xs, -60, 60)) * ends - 1.5; yc = -10 + 34 * n1(.007, 11403) + 9 * n1(.03, 11404) + 40 * bell(xs, 95, 60); prof = [(0, -.10, 0), (.5, .02, .3), (2.2, .24, 1), (3.8, .42, 1), (5.6, .57, 1), (7.2, .86, .8), (11, .97, .3), (20, 1.08, .4), (34, 1.12, .4), (52, 1.02, .4), (75, .9, .3), (100, .7, .2)]; R = []
    for k, (dy, f, a) in enumerate(prof): g = fbm3(np.c_[xs * .04, 0 * xs + k * .35, 0 * xs], 11405, 3); gu = np.abs(fbm3(np.c_[xs * .06, 0 * xs + k * .10, 0 * xs + 5], 11406, 2)); y = yc + dy + a * (9 * gu + 3 * g) * (1 if k < 7 else .3); z = np.maximum(top, -1.5) * f + a * 1.6 * g * ends - (3. if k == 0 else 0); R.append(np.c_[xs, y, np.where(top < 0, np.minimum(z, -.5), z)])
    P = np.stack(R, 1); strip(P, lambda P: np.concatenate([np.zeros((nx + 1, 1)), np.cumsum(np.linalg.norm(np.diff(P[..., 1:], axis=1), axis=2), 1)], 1))
    for q, (y0, hh, wd, e, dip) in enumerate(((95, 84, 150, .86, 40), (205, 138, 210, .72, -130))):
        en = sstep(1., .55, np.abs((xs - dip * .4) / (450 * e))); rg = hh * en * (.62 + .55 * n1(.0065, 11410 + q, 4) + .5 * bell(xs, dip * -1.8, 95) - .30 * bell(xs, dip, 52)); m = 20; t = np.linspace(0, 1, m); Q = []
        for k, u in enumerate(t): sp = fbm3(np.c_[xs * .013, 0 * xs + u * 1.6, 0 * xs + q * 9], 11420, 3); rib = np.abs(fbm3(np.c_[xs * .022, 0 * xs + u * .7, 0 * xs + q * 5], 11421, 2)); s = np.sin(np.pi * np.clip(u * 1.02, 0, 1)) ** .85; Q.append(np.c_[xs, y0 + wd * u + 14 * sp, np.maximum(rg, 0) * s * (1 - .55 * rib * (1 - s * .5)) - 3 + 4 * sp * s])
        strip(np.stack(Q, 1), lambda P: 17 * q + np.concatenate([np.zeros((nx + 1, 1)), np.cumsum(np.linalg.norm(np.diff(P[..., 1:], axis=1), axis=2), 1)], 1))
    for q, (x, y, h, w) in enumerate(((92, -14, 13, 11.), (112, -30, 6, 8.), (-196, -22, 8, 9.), (300, -34, 5, 9.))): rock(b, (x, y, -1.5), (w, w * .8, h * 1.7), key_seed(seed, q), RIDGE, R=rot("z", q * 1.3), planes=9, edge=4., bevel=.06, amp=.05, moss=.4, sink=.20)
    return dict(buf=b, hulls=[], sharp=60., grid=10., pivot="middle of the coast at the waterline (z = 0); the sea side faces -Y", module=None, view=dict(az=-92), lod="No Nanite needed; one LOD, cull never, no collision, cast shadow off", notes="Backdrop only, 900 m long: headlands at the water, a first row of hills to about 80 m and a second to about 130 m. Keep it at least 1.5 km from the player; haze between the rows comes from the height fog of the level.")

BROAD = [("LongCliff_16m_Buttress", long_cliff), ("BasaltCauseway_Broad", causeway), ("SplitGiant_WalkThrough", split_giant), ("BoulderField_WithTrack", boulder_field), ("ScreeApron_8m_Path", scree_apron), ("RiverBluff_Bend45", bluff_bend), ("LongLedge_9m_Gallery", long_ledge), ("TwinCave_OneHall", twin_cave), ("LongShelter_NaturalPier", long_shelter), ("TerraceSlope_ZigzagPath", terrace_zigzag),
         ("GrassRidge_14m", grass_ridge), ("PavementField_ThreeSteps", pavement_field), ("StormBeach_ThreeRidges", storm_beach), ("RootBank_10m_TwoTrees", root_bank), ("MudFlat_8m_Channel", mud_flat), ("WetHollow_TwoIslands", wet_hollow), ("TidalPlatform_SurgeGullies", tidal_platform), ("GullyHead_WithChute", gully_head), ("TerraceNose_90deg", terrace_nose), ("CoastRange_900m", coast_range)]
