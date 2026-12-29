"""Flag path of the garden picture: worn flags in rows across the path, a kerb of long mossy stones, and beside it a small stream in a stone channel with small falls; its water runs towards the start of the run (-X).

All runs go along +X. y = 0 is the line between path and kerb: the path lies at y = -2.0 .. 0, the kerb at 0 .. 0.20, the stream at 0.20 .. 1.30. z = 0 is the walking surface.
Bends turn left by 30 degrees; the line y = 0 has a radius of 6 m."""
from np_base import *
import orra_core as core
from orra_core import blob, box_hull, split_len, courses
from water_base import WSURF, WFALL, RPEB, RSTONE, n2, pn, win, pfield, sheet_path, wres, rock, moss_tufts
from st_paving import flag, SLAB, clip_poly, poly_area, inset_poly
from way_base import JOINT, sett, same_start, bedz, field, tufts, run_con, weather
from town_stone import TOWN
from orra_fittings import res, SOIL
CAT = "Paths and stairs"
WID, KW, RY0, RY1, WL, BEDZ, DROP = 2.0, .20, .20, 1.30, -.16, -.31, .16           # path width, kerb width, stream from / to, water level, bed, height of a fall
RB, TH = 6.0, math.radians(30); LBN = RB * TH                                       # bend: radius of y = 0, angle, length along y = 0
def bend(V):
    """Straight run of length LBN -> left bend about (0, RB)."""
    a = V[:, 0] / RB; r = RB - V[:, 1]; return np.c_[r * np.sin(a), RB - r * np.cos(a), V[:, 2]]
BP, BD = (RB * math.sin(TH), RB * (1 - math.cos(TH)), 0.), (math.cos(TH), math.sin(TH), 0.)
BC = lambda z=0.: [("start", (0, 0, 0), (-1, 0, 0)), ("end", (BP[0], BP[1], z), BD)]
def curved(b): return b.deform(bend)
def arc_hulls(y0, y1, z0, z1, n=5):
    a = np.linspace(0, TH, n + 1); return [[(r * math.sin(q), RB - r * math.cos(q), z) for q in (u, v) for r in (RB - y0, RB - y1) for z in (z0, z1)] for u, v in zip(a[:-1], a[1:])]
# ------------------------------------------------------------------ flags
def flags(b, L, y0, y1, seed, lo=.27, hi=.46, wl=.34, wh=.88, moss=(.10, .42), crackp=.05):
    """Rows across the path; every row has its own depth and its own joints, no slab is like the next."""
    g0 = np.random.default_rng(key_seed(seed, "rows")); xs = np.r_[0, np.cumsum(split_len(L, lo, hi, g0))]; xs[-1] = L
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])):
        g = np.random.default_rng(key_seed(seed, "r", i)); ys = y0 + np.r_[0, np.cumsum(split_len(y1 - y0, wl, wh, g))]; ys[-1] = y1; sk = g.uniform(-.028, .028, len(ys)); sk[[0, -1]] = 0
        for j, (p, q) in enumerate(zip(ys[:-1], ys[1:])):
            sid = key_seed(seed, i, j); h = np.random.default_rng(sid); P = A([(a, p - sk[j] / 2), (c, p + sk[j] / 2), (c, q + sk[j + 1] / 2), (a, q - sk[j + 1] / 2)]); P = inset_poly(P, h.uniform(.0028, .0060)); m = P.mean(0); t = PBuf(); flag(t, same_start(P - m), 0., sid, moss[1] if h.random() < .20 else moss[0], wet=.06, rr=.007, dome=.0012, tilt=.0025, depth=.045, crack=h.random() < crackp and (c - a) > .3, corner=.020, n=11)
            b.merge(t.deform(lambda V: np.c_[V[:, 0] + m[0], V[:, 1] + m[1], V[:, 2] + swell(m[0], m[1], L) + h.uniform(-.0028, .0014)]))
    return xs
def swell(x, y, L): return .007 * math.sin(2 * math.pi * x / L) * math.sin(math.pi * float(np.clip((y + 2.) / 2., 0, 1)) + .4)
def joints(b, L, xs, y0, y1, seed, n):
    g = np.random.default_rng(key_seed(seed, "tf")); P = [(float(xs[int(g.integers(1, len(xs) - 1))]) + g.uniform(-.004, .004), g.uniform(y0 + .05, y1 - .05), -.014) for _ in range(n)]; tufts(b, P, key_seed(seed, "t"), H=(.025, .07), cells_=("grass_coast", "grass_river"), n=(4, 8), R=.025)
def path_run(L, curve, y0=-WID, y1=0., n=14):
    def f(seed):
        b = PBuf(); bedz(b, 0, L, y0, y1, lambda x, y: 0 * x - .003, .20, d=.010, skirt=.22); xs = flags(b, L, y0, y1, seed); joints(b, L, xs, y0, y1, seed, n); weather(b, .05, .10, .08, seed); curved(b) if curve else None
        return b
    return f
VP = lambda **k: dict(dict(az=-62, eye=1.7, lens=42, fill=.95, ground_z=-.05), **k)
NP = " Flags in rows across the path, warm grey, worn smooth, 27 to 46 cm deep and 34 to 88 cm wide, none twice. Both ends are cut straight, so straight runs, bends and the court follow each other in any order."
def path_straight(seed): b = path_run(4., False)(seed); return res(b, [box_hull(0, 4., -WID, 0, -.20, 0)], module=(4., 0, 0), tiles=("x",), pivot="start of the run on the kerb side (y = 0), z = 0 = walking surface; the path lies at -Y", view=VP(), close=dict(at=(1.6, -1., 0), dist=1.7, az=-60, pitch=22), connections=run_con(4.), notes="Garden path, 4 m long, 2 m wide." + NP)
def path_bend(seed): b = path_run(LBN, True)(seed); return res(b, arc_hulls(-WID, 0, -.20, 0), pivot="start of the bend on the kerb side (y = 0), z = 0 = walking surface; the path lies on the outside of the bend", view=VP(), close=dict(at=(1.4, -.9, 0), dist=1.7, az=-60, pitch=22), connections=BC(), notes="Garden path, left bend of 30 degrees; its inner edge has a radius of 6 m. Turned round it is a right bend." + NP)
def path_court(seed): b = path_run(4., False, -4., 0., 26)(seed); return res(b, [box_hull(0, 4., -4., 0, -.20, 0)], module=(4., 4., 0), tiles=("x",), pivot="corner of the field, z = 0 = walking surface; the field lies at x 0 .. 4, y -4 .. 0", view=VP(eye=2.6), close=dict(at=(1.6, -2., 0), dist=2.0, az=-60, pitch=22), connections=run_con(4.), notes="Widened part of the garden path in front of the terrace, 4 x 4 m." + NP)
def pbed(b, G, skirt=.20):
    """Joint bed under flags of any outline: grid G[i, j] of (x, y), first axis along X, second along Y; closed at the sides."""
    nx, ny = G.shape[:2]; V = np.concatenate([G, np.full((nx, ny, 1), -.013)], -1).reshape(-1, 3); C = np.tile([.12, .40, .35, .5], (len(V), 1)); I = np.arange(nx * ny).reshape(nx, ny); T = TILE_M[JOINT]; F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); b.add(V, F, V[:, :2][F] / T, C, JOINT)
    for e in (I[:, 0], I[-1, :], I[::-1, -1], I[0, ::-1]):
        top = V[e]; m = len(e); q = np.r_[0, np.cumsum(np.hypot(*np.diff(top[:, :2], axis=0).T))]
        if q[-1] < .02: continue
        k = np.arange(m - 1); f = np.stack([k + m, k + m + 1, k + 1, k], 1); uu = np.vstack([np.c_[q, 0 * q], np.c_[q, 0 * q - skirt]]) / T; b.add(np.vstack([top, top - (0, 0, skirt)]), f, uu[f], np.vstack([C[e], C[e]]), JOINT)
def cut_flags(b, x0, x1, y0, y1, planes, seed):
    """Rows of flags as in flags(), every slab cut to the outline. planes(m) -> [(normal, distance)] for a slab with its middle at m; kept is p . n <= d."""
    g0 = np.random.default_rng(key_seed(seed, "rows")); xs = np.r_[x0, x0 + np.cumsum(split_len(x1 - x0, .27, .46, g0))]; xs[-1] = x1
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])):
        g = np.random.default_rng(key_seed(seed, "r", i)); ys = y0 + np.r_[0, np.cumsum(split_len(y1 - y0, .34, .88, g))]; ys[-1] = y1; sk = g.uniform(-.028, .028, len(ys)); sk[[0, -1]] = 0
        for j, (p, q) in enumerate(zip(ys[:-1], ys[1:])):
            sid = key_seed(seed, i, j); h = np.random.default_rng(sid); P = A([(a, p - sk[j] / 2), (c, p + sk[j] / 2), (c, q + sk[j + 1] / 2), (a, q - sk[j + 1] / 2)])
            for n_, d_ in planes(P.mean(0)): P = clip_poly(P, A(n_, float), d_) if P is not None and len(P) > 2 else None
            if P is None or len(P) < 3 or poly_area(P) < .004: continue
            P = inset_poly(P, h.uniform(.0035, .0085))
            if P is None or len(P) < 3 or poly_area(P) < .003: continue
            m = P.mean(0); t = PBuf(); flag(t, same_start(P - m), 0., sid, .42 if h.random() < .20 else .10, wet=.06, rr=.014, dome=.003, tilt=.004, depth=.045, corner=.014, n=11); b.merge(t.xform(np.eye(3), (m[0], m[1], h.uniform(-.005, .003))))
RO = RB + WID                                                                           # outer edge of the bend: it is 4.00 m long along X, like a court
def court_filler(seed):
    b = PBuf(); x = np.linspace(0, 4., 33); ya = RB - np.sqrt(RO ** 2 - x ** 2); t = np.linspace(0, 1, 7); pbed(b, np.stack([np.repeat(x[:, None], 7, 1), -WID + (ya + WID)[:, None] * t[None]], -1))
    def planes(m): v = A([m[0], m[1] - RB]); v = v / np.linalg.norm(v); return [(-v, -(RO + float(v[1] * RB)))]
    cut_flags(b, 0, 4., -WID, RB - RO * math.cos(TH) + .001, planes, seed); a = np.linspace(0, TH, 6)
    return res(b, [[(p[0], p[1], z) for p in ((RO * math.sin(u), RB - RO * math.cos(u)), (RO * math.sin(v), RB - RO * math.cos(v)), (RO * math.sin(u), -WID), (RO * math.sin(v), -WID)) for z in (-.20, 0)] for u, v in zip(a[:-1], a[1:])], pivot="same origin as ORRA-0102_GardenFlags_BendLeft30; the piece lies outside the bend, between its outer edge and the line y = -2", view=VP(eye=2.2), close=dict(at=(3.0, -1.6, 0), dist=1.7, az=-60, pitch=26), connections=[("court", (0, -WID, 0), (0, -1, 0)), ("end", (4., -WID, 0), (1, 0, 0))], notes="Fills the corner between the outer edge of the bend and a straight court: 4 m long, 0 to 1.07 m wide. Place it at the origin of the bend; ORRA-0102_GardenFlags_Court4x4 follows at (0, -2, 0).")
def court_wedge(seed):
    b = PBuf(); r = np.linspace(.0, 4., 17); a = np.linspace(0, TH, 9); pbed(b, np.stack([r[:, None] * np.cos(a)[None], r[:, None] * np.sin(a)[None]], -1)); n = A([-math.sin(TH), math.cos(TH)])
    def planes(m): v = m / np.linalg.norm(m); return [((0, -1.), 0.), (n, 0.), (v, 4.)]
    cut_flags(b, 0, 4., 0, 4. * math.sin(TH), planes, seed)
    return res(b, [[(0, 0, z) for z in (-.2, 0)] + [(4 * math.cos(q), 4 * math.sin(q), z) for q in np.linspace(0, TH, 4) for z in (-.2, 0)]], pivot="tip of the wedge, z = 0 = walking surface; one side runs along +X, the other turned left by 30 degrees", view=VP(eye=2.2, az=-100), close=dict(at=(2.4, .6, 0), dist=1.7, az=-100, pitch=26), connections=[("side A", (2., 0, 0), (0, -1, 0)), ("side B", (2 * math.cos(TH), 2 * math.sin(TH), 0), (-math.sin(TH), math.cos(TH), 0))], notes="Wedge of 30 degrees with sides of 4 m, between two courts that follow the path round the bend.")
# ------------------------------------------------------------------ kerb
def kerb_b(L, seed):
    b = PBuf(); x = 0.
    for i, l in enumerate(split_len(L, .38, .92, np.random.default_rng(key_seed(seed, "k")))):
        g = np.random.default_rng(key_seed(seed, i)); h = .115 + g.uniform(-.016, .016); w = KW + g.uniform(-.014, .010); t = PBuf(); block(t, (l - g.uniform(.008, .016), w, .43), (0, 0, 0), mat=SLAB, seed=key_seed(seed, "s", i), r=.034, step=(.075, .045, .085), amp=.011, freq=5, chips=.016, moss=.42, wet=.10, grime=.6)
        def worn(V, l=l, g2=g.uniform(-.01, .01, 2)): u = np.clip(V[:, 2] / .215, 0, 1); return np.c_[V[:, 0], V[:, 1] * (1 - .10 * u) + g2[0] * np.sin(V[:, 0] * 5), V[:, 2] - u * (.014 * (2 * V[:, 0] / l) ** 4 + .010 * np.sin(V[:, 0] * 7 + g2[1] * 300))]
        b.merge(t.deform(worn).xform(rot("z", g.normal(0, .012)), (x + l / 2, KW / 2 + g.uniform(-.006, .006), h - .215))); x += l
    g = np.random.default_rng(key_seed(seed, "m")); tufts(b, [(g.uniform(.1, L - .1), g.choice([-.004, KW + .004]), -.02 if g.random() < .6 else .01) for _ in range(int(L * 4))], key_seed(seed, "tf"), H=(.03, .09), cells_=("grass_coast", "grass_river"), n=(4, 9), R=.03); return b
NK = "Kerb of long rounded stones with moss, 0.20 m wide, 0.12 m above the path; the stones go 0.31 m down, so that they also line the stream beside them, even where its bed lies 0.2 m lower."
def kerb_straight(seed): return res(kerb_b(4., seed), [box_hull(0, 4., 0, KW, -.31, .115)], module=(4., 0, 0), tiles=("x",), pivot="start of the run at the path (y = 0), z = 0 = walking surface; the kerb lies at +Y", view=VP(eye=1.2), close=dict(at=(1.5, .1, .06), dist=1.2, az=-60, pitch=20), connections=run_con(4.), notes="Straight, 4 m. " + NK)
def kerb_bend(seed): return res(curved(kerb_b(LBN, seed)), arc_hulls(0, KW, -.31, .115), pivot="start of the bend at the path (y = 0), z = 0 = walking surface; the kerb lies on the inside of the bend", view=VP(eye=1.2), close=dict(at=(1.4, .3, .06), dist=1.2, az=-60, pitch=20), connections=BC(), notes="Left bend of 30 degrees, inner line of the path 6 m in radius. " + NK)
# ------------------------------------------------------------------ stream
XFS, UP_ = (1.30, 3.40), 2 * DROP                                                     # places of the two falls in the 4 m run, rise of the run
def fall(x, on): x = np.asarray(x, float); return sum(DROP * sstep(q - .035, q + .035, x) for q in XFS) if on else 0. * x
def bed_z(L, seed, on):
    def f(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float); w = .035 * pn(x, y, L, 1.4, 881, 3) + .015 * pn(x, y, L, 4., 882, 2); lo = BEDZ + .5 * w; edge = .74 + .06 * pn(x, 0 * y, L, .8, 883, 2); t = sstep(edge, edge + .34, y); return lo + (-.015 + .6 * w - lo) * t + fall(x, on)
    return f
def rill_b(L, seed, on=False):
    """Channel: stone lining on the path side, pebble bed, a bank of mossy stones on the garden side."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zf = bed_z(L, seed, on); nx = int(round(L / .055)); xs = np.linspace(0, L, nx + 1); xs = np.unique(np.r_[xs, *[np.linspace(q - .04, q + .04, 7) for q in XFS]]) if on else xs; ys = np.linspace(RY0 + .015, RY1, 23); X_, Y_ = np.meshgrid(xs, ys, indexing="ij"); Z_ = zf(X_, Y_); C = np.stack([np.clip(sstep(.10, -.02, Z_ - WL - fall(X_, on)), 0, 1) * .8, np.clip(.35 + 1.2 * pn(X_, Y_, L, 2.2, 884, 3), 0, 1) * sstep(-.03, .06, Z_ - WL - fall(X_, on)), 0 * X_ + .55, 0 * X_ + .5], -1)
    zm = (Z_[:-1, :-1] + Z_[1:, 1:]) / 2 - WL - fall((X_[:-1, :-1] + X_[1:, 1:]) / 2, on); pfield(b, X_, Y_, Z_, C, [RPEB, SOIL], (zm > .02 + .03 * n2(X_[:-1, :-1], Y_[:-1, :-1], 5., 885)).astype(int), uv="plan")
    e_ = np.stack([xs, 0 * xs + RY1, Z_[:, -1]], -1); m_ = len(xs); k_ = np.arange(m_ - 1); f_ = np.stack([k_ + m_, k_ + m_ + 1, k_ + 1, k_], 1)[:, ::-1]; low = e_ * (1, 1, 0) + (0, 0, float(e_[:, 2].min()) - .34); uv_ = np.vstack([np.c_[xs, 0 * xs], np.c_[xs, low[:, 2] - e_[:, 2]]]) / TILE_M.get(SOIL, 1.5); b.add(np.vstack([e_, low]), f_, uv_[f_], np.tile([.1, 0, .5, .5], (2 * m_, 1)), SOIL)          # earth under the garden edge
    cut = [0, *XFS, L] if on else [0, L]
    for k, (a, c) in enumerate(zip(cut[:-1], cut[1:])):                                 # lining under the kerb; beside the falls it reaches up to the higher end
        z0, z1 = -.35 + DROP * k * on, -.03 + UP_ * on; n = max(2, int(round((z1 - z0) / .16))); core.wall_face(b, frame((c, RY0 + .055, 0), (0, 1, 0)), courses(c - a, [(z1 - z0) / n] * n, .20, .44, s("lin", k), 0, z0, False, 0.), depth=.075, rr=.020, dome=.018, spacing=.05, amp=.008, chips=.012, moss=.45, wet=.35, joint=.012, mat=SLAB); core.beam(b, (a + .001, RY0 + .017 + .002 * k, (z0 + z1) / 2 - .004), (c - .001, RY0 + .017 + .002 * k, (z0 + z1) / 2 - .004), .034, z1 - z0 - .012, core.GRIT, s("bed", k), up=Z, r=.002, step=(.22, .5, .5), amp=0., grime=.9)
    g = np.random.default_rng(s("rk")); x = .10
    while x < L - .06:                                                                    # bank stones shoulder to shoulder
        r = g.uniform(.10, .20); y = .90 + g.uniform(-.05, .06) + .06 * float(pn(x, 0., L, .8, 883, 2)); rock(b, x, y, float(zf(x, y)) - .03, r, s("b", round(x, 3)), mat=[SLAB, LIME, RSTONE][int(g.integers(3))], heading=g.uniform(-.5, .5), flat=(.62, .92), sink=.24, sub=3, amp=.16, facet=.012, moss=float(g.uniform(.25, .75)), wet=.15); x += r * g.uniform(1.35, 1.75)
    for i in range(int(L * 9)):                                                          # stones in the water
        x, y, r = g.uniform(.06, L - .06), g.uniform(.34, .76), g.uniform(.022, .062)
        if on and min(abs(x - q) for q in XFS) < .12: continue
        rock(b, x, y, float(zf(x, y)), r, s("p", i), heading=g.uniform(0, 3), sink=.35, sub=2, moss=float(g.random() < .3) * .4, wet=.7)
    for f_, XF in enumerate(XFS if on else ()):                                           # lip: flat stones across the stream, a pool with cobbles under them
        y, zl = RY0 + .06, WL + DROP * (f_ + 1)
        for i, w in enumerate(((.17, .21, .16), (.22, .14, .18))[f_]):
            t = PBuf(); block(t, (.30, w - .008, .26), (0, 0, 0), mat=SLAB, seed=s("lip", f_, i), r=.030, step=(.045, .045, .05), amp=.010, freq=6, chips=.012, moss=.35, wet=.8, grime=.6); b.merge(t.xform(rot("z", g.uniform(-.06, .06)), (XF + .105 + g.uniform(-.02, .02), y + w / 2, zl - .030 + g.uniform(-.008, .006) - .13))); y += w
        for i in range(8): x, y, r = XF - g.uniform(.10, .48), g.uniform(.30, .76), g.uniform(.04, .080); rock(b, x, y, float(zf(x, y)), r, s("pool", f_, i), heading=g.uniform(0, 3), sink=.30, sub=2, moss=.2, wet=.9)
        [rock(b, XF + .02 - q, .84 + p, zl - .16, r_, s("cheek", f_, q), mat=LIME, heading=.3, flat=(.8, 1.), sink=.2, sub=3, amp=.15, facet=.012, moss=.6, wet=.3) for q, p, r_ in ((-.06, .02, .17), (.16, .04, .15))]
    tufts(b, [(x, y, float(zf(x, y)) - .01) for x, y in zip(g.uniform(.08, L - .08, int(L * 6)), g.uniform(1.02, 1.25, int(L * 6)))], s("tf"), H=(.05, .14), cells_=("grass_coast", "grass_river"), n=(5, 10), R=.04)
    return b
NR = "Garden stream beside the kerb: 0.5 m of water over pebbles, stone lining towards the path, a bank of mossy stones towards the garden. "
RH = lambda L, x0=0., dz=0., top=-.03: [box_hull(x0, L, RY0, .30, -.36 + dz, top), box_hull(x0, L, .30, .80, -.42 + dz, BEDZ + dz), box_hull(x0, L, .80, RY1, -.42 + dz, 0. + dz)]
def rill_straight(seed): return res(rill_b(4., seed), RH(4.), module=(4., 0, 0), tiles=("x",), pivot="same line as the path: start of the run, y = 0 = edge of the path, z = 0 = walking surface; the stream lies at y 0.20 .. 1.30", view=VP(eye=1.6, az=-118, ground_z=-.46), close=dict(at=(1.6, .6, -.1), dist=1.6, az=-112, pitch=30), connections=run_con(4.), notes=NR + "Straight, 4 m. ORRA-0141_GardenRill_Water4m is its water, ORRA-0107_MossyKerb_Straight4m closes it towards the path.")
def rill_bend(seed): return res(curved(rill_b(LBN, seed)), arc_hulls(.30, .80, -.42, BEDZ) + arc_hulls(.80, RY1, -.42, 0.), pivot="same line as the path: start of the bend, y = 0 = edge of the path, z = 0 = walking surface; the stream lies on the inside", view=VP(eye=1.6, az=-118, ground_z=-.46), close=dict(at=(1.4, .9, -.1), dist=1.6, az=-112, pitch=30), connections=BC(), notes=NR + "Left bend of 30 degrees. ORRA-0141_GardenRill_WaterBend30 is its water.")
def rill_falls(seed): return res(rill_b(4., seed, True), sum([RH(c, a, DROP * k, UP_ - .03) for k, (a, c) in enumerate(((0, XFS[0]), XFS, (XFS[1], 4.)))], []), module=(4., 0, UP_), pivot="same line as the path: lower end of the run, y = 0 = edge of the path; z = 0 is the walking surface for a stream that starts level with it", view=VP(eye=1.6, az=-118, ground_z=-.46), close=dict(at=(XFS[0], .6, .0), dist=1.5, az=-140, pitch=26), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4., 0, UP_), (1, 0, 0))], notes=NR + "With two falls of 0.16 m over flat stones, at x = 1.30 and 3.40: the end stands 0.32 m higher than the start. Its lining reaches up to the kerb over the whole length, so set the higher end level with the path or up to 0.05 m below it. ORRA-0141_GardenRill_WaterFalls4m is its water.")
def culvert(seed):
    """The stream goes under the paving: two side stones, a lintel, cover slabs, an iron grate. Lies on the -X side of the origin."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); T = dict(r=.030, step=(.06, .06, .06), amp=.010, freq=5, chips=.014, grime=.6); L, top = .84, UP_ + .04
    for i, (x0, x1) in enumerate(((-L, -.43), (-.42, 0))): [block(b, (x1 - x0, y1 - y0, top - .165 + .42), ((x0 + x1) / 2, (y0 + y1) / 2, (top - .165 - .42) / 2), mat=(SLAB, LIME)[j], seed=s("w", i, j), moss=.5, wet=.4, **T) for j, (y0, y1) in enumerate(((RY0 + .004, .335), (.80, 1.06)))]
    for i, (x0, x1) in enumerate(((-L, -.56), (-.555, -.27), (-.265, .035))): block(b, (x1 - x0, 1.08 - (.05 if i == 1 else 0), .165), ((x0 + x1) / 2, .75, top - .0825 + (-.004, .003, 0)[i]), mat=(SLAB, SLAB, LIME)[i], seed=s("c", i), moss=.30, wet=.1, **T)
    block(b, (.10, .50, top - .165 + .42), (-L + .06, .57, (top - .165 - .42) / 2), mat=GRIT, seed=s("back"), moss=.0, wet=.6, **T); X_, Y_ = np.meshgrid(np.linspace(-L + .10, .0, 9), np.linspace(.32, .82, 7), indexing="ij"); pfield(b, X_, Y_, 0 * X_ + BEDZ + .5 * .035 * pn(X_, Y_, 4., 1.4, 881, 3), np.stack([0 * X_ + .9, 0 * X_ + .3, 0 * X_ + .7, 0 * X_ + .5], -1), [RPEB]); pfield(b, X_, Y_, 0 * X_ + WL, np.stack([0 * X_ + .35, 0 * X_ + .10, 0 * X_ + .6, 0 * X_ + .5], -1), [WSURF], UV=np.stack([X_, Y_], -1))
    [tube(b, [(-.055, y, -.36), (-.055, y, top - .14)], .0085, IRON, 8, s("g", y), grime=.8) for y in np.linspace(.385, .755, 5)]; [core.beam(b, (-.055, .32, z), (-.055, .82, z), .012, .030, IRON, s("gb", z), up=X, r=.002, step=.06, amp=.0006, grime=.8) for z in (-.05, top - .20)]
    tufts(b, [(x, y, z) for x, y, z in ((.01, .30, -.02), (.0, .98, .05), (.02, 1.02, -.05), (-.3, 1.28, top - .16), (-.6, 1.28, top - .16))], s("t"), H=(.05, .13), cells_=("grass_coast", "grass_river"), n=(6, 11), R=.04)
    return wres(b, "same origin as the stream piece it closes: y = 0 = edge of the path; the piece lies at x -0.84 .. 0, its top at z = +0.36", WL, [("stream", (0, 0, 0), (1, 0, 0))], "End of the garden stream: under a lintel with an iron grate the water runs away below the paving. Place it at the lower end of ORRA-0141_GardenRill_Falls4m; its top is then level with the path when the higher end of the falls lies 0.04 m below the path.", hulls=[box_hull(-L, .03, RY0, 1.30, -.42, top)], view=dict(az=-20, eye=1.0, fill=.85, refs=True, ground_z=-.42), close=dict(at=(0, .57, .0), dist=1.2, az=-14, pitch=12))
def lat(L, seed, sc=1.):
    """Water edge: towards the lining it reaches the stones, towards the bank it follows the bed."""
    def x_of(S, Q): S = np.asarray(S, float); a = RY0 + .06; c = .80 + .06 * pn(S, 0 * S, L, .8, 883, 2) + .02; return S, a + (c - a) * (Q + 1) / 2
    return x_of
def flat_water(L, seed):
    """Quick shallow water with low standing waves; both ends lie on the same level and join."""
    b = PBuf(); nx = int(L / .035); x = np.linspace(0, L, nx + 1)[:, None]; q = np.linspace(-1, 1, 17)[None]; S_ = np.repeat(x, 17, 1); Q = np.repeat(q, nx + 1, 0); X_, Y_ = lat(L, seed)(S_, Q); w1, w2 = pn(X_, Y_ * 2.2, L, 1.8, 891, 3), pn(X_, Y_ * 2.0, L, 5.5, 892, 2); k = max(4, int(round(L * 3.25))); ln = np.sin(2 * math.pi * k * X_ / L + 3 * np.abs(Q) + 2.2 * w1); Z_ = WL + (.008 * w1 + .006 * w2 + .0045 * ln) * (1 - np.abs(Q) ** 6)
    f = np.clip(.10 + .80 * sstep(.22, .62, w1 + .40 * ln) + .30 * sstep(.84, 1., np.abs(Q)), 0, 1) * .8; pfield(b, X_, Y_, Z_, np.stack([0 * Z_ + .12 + .28 * (1 - Q ** 2), f, 0 * Z_ + .8, 0 * Z_ + .5], -1), [WSURF], UV=np.stack([X_, Y_], -1)); return b
VW = lambda **k: dict(dict(az=-118, eye=1.5, lens=42, refs=False), **k)
def water_straight(seed): return wres(flat_water(4., seed), "same origin as ORRA-0141_GardenRill_Straight4m", WL, run_con(4.), "Water of the straight garden stream, about 15 cm deep, with quick low waves. Repeats every 4 m; it runs towards the start, -X (move the normal map along -U, 0.6 m a second).", module=(4., 0, 0), stage=[("ORRA-0141_GardenRill_Straight4m", (0, 0, 0))], view=VW(), close=dict(at=(1.7, .5, WL), dist=1.3, pitch=28, az=-112))
def water_bend(seed): return wres(curved(flat_water(LBN, seed)), "same origin as ORRA-0141_GardenRill_BendLeft30", WL, BC(), "Water of the bend of the garden stream. Runs towards the start of the bend (move the normal map along -U).", stage=[("ORRA-0141_GardenRill_BendLeft30", (0, 0, 0))], view=VW(), close=dict(at=(1.4, .8, WL), dist=1.3, pitch=28, az=-112))
def water_falls(seed):
    """Laid down along the flow (S), then turned round: the flow runs towards the start of the run."""
    b = PBuf(); L = 4.; F_ = [L - q for q in XFS[::-1]]; hi = WL + UP_; S_, Z_, W_ = [0.], [hi], [.14]
    for k, f in enumerate(F_): u, d = hi - DROP * k, hi - DROP * (k + 1); S_ += [f - .16, f - .06, f + .02, f + .055, f + .085, f + .11, f + .30]; Z_ += [u, u - .006, u - .020, u - .055, u - .115, d - .004, d + .004]; W_ += [.18, .45, .80, .92, .98, .95, .70]
    S_ += [L]; Z_ += [WL]; W_ += [.14]; s_ = np.unique(np.r_[np.linspace(0, L, 81), *[np.linspace(f - .16, f + .16, 24) for f in F_]]); z, f = np.interp(s_, S_, Z_), np.interp(s_, S_, W_); f = np.where((s_ > F_[0] + .9) & (s_ < F_[1] - .25), np.maximum(.16, f - .35), f); f = np.where(s_ > F_[1] + .7, np.interp(s_, [F_[1] + .7, L], [.45, .14]), f)
    def x_of(S, Q): _, y = lat(L, seed)(L - np.asarray(S, float), -Q); return S, -y
    wav = lambda S, Q: .22 * np.sin(7.5 * S + 3 * np.abs(Q) + 1.5 * n2(S, Q, 1.3, 893)) * sstep(.02, .3, np.minimum(S, L - S)); sheet_path(b, np.stack([s_, z, f], 1), x_of, 21, seed, act=1.1, foam=lambda S, Q: .30 * sstep(.84, 1., np.abs(Q)) + .5 * wav(S, Q), depth=.32, speed=.9); b.xform(rot("z", math.pi), (L, 0, 0))
    return wres(b, "same origin as ORRA-0141_GardenRill_Falls4m", WL, [("start", (0, 0, 0), (-1, 0, 0)), ("end", (4., 0, UP_), (1, 0, 0))], "Water of the run with the two falls of 0.16 m: smooth above, a broken sheet over the lip stones, white water in the pools. Runs towards the start (-X); U already follows the flow.", module=(L, 0, UP_), stage=[("ORRA-0141_GardenRill_Falls4m", (0, 0, 0))], view=VW(az=-128), close=dict(at=(XFS[0], .5, WL + .06), dist=1.2, pitch=24, az=-140))
# ------------------------------------------------------------------ planter walls
def planter_b(L, seed, H=.46, T=.34):
    """Low wall of rough stones, two faces and a row of capping stones of uneven height; front at y = 0, bed behind (+Y)."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); lobox(b, (L - .04, T - .14, H + .10), (L / 2, T / 2, (H - .32) / 2 - .04), np.eye(3), GRIT, s("core"), .0, .9); z = -.22
    for j, h in enumerate((.20, .17, .15)):
        x = 0.
        for i, l in enumerate(split_len(L, .22, .50, np.random.default_rng(s("r", j)))):
            g = np.random.default_rng(s(j, i)); [block(b, (l - g.uniform(.008, .016), d, h - g.uniform(.006, .014)), (x + l / 2, y + g.uniform(-.012, .008) * e, z + h / 2), rot("y", g.normal(0, .012)), mat=[TOWN, SLAB, LIME][int(g.integers(3))], seed=s(j, i, e), r=.017, step=(.055, .055, .055), amp=.015, freq=5, chips=.016, moss=.22 + .12 * (j == 0), wet=.05, grime=.55) for d, y, e in ((.17, .085, 1), (.13, T - .065, -1))]; x += l
        z += h
    x = 0.
    for i, l in enumerate(split_len(L, .30, .62, np.random.default_rng(s("cap")))): g = np.random.default_rng(s("c", i)); h = .15 + g.uniform(-.02, .02); block(b, (l - .010, T + g.uniform(-.03, .015), h), (x + l / 2, T / 2 + g.uniform(-.008, .008), z + h / 2 - .003), rot("z", g.normal(0, .015)), mat=[TOWN, SLAB][int(g.integers(2))], seed=s("cc", i), r=.022, step=(.055, .055, .055), amp=.015, freq=5, chips=.018, moss=.30, grime=.5); x += l
    return b
def planter_straight(seed): return res(planter_b(2.4, seed), [box_hull(0, 2.4, 0, .34, -.22, .46)], module=(2.4, 0, 0), tiles=("x",), pivot="start of the wall on its front face (y = 0), z = 0 = path; the bed lies behind it at +Y (Unreal: -Y)", view=dict(az=-62, eye=1.3, fill=.92), close=dict(at=(1.2, 0, .25), dist=1.3, az=-60, pitch=12), connections=run_con(2.4), notes="Low planter wall of rough stones, 2.4 m long, 0.34 m thick, about 0.46 m high above the path, 0.22 m below. ORRA-0202_PlanterBed_Soil2m4 fills the bed behind it.")
RP = 1.6
def planter_curve(seed):
    n = RP * math.pi / 2; b = planter_b(n, seed); b.deform(lambda V: np.c_[(RP - V[:, 1]) * np.sin(V[:, 0] / RP), RP - (RP - V[:, 1]) * np.cos(V[:, 0] / RP), V[:, 2]]); a = np.linspace(0, math.pi / 2, 6)
    return res(b, [[(r * math.sin(q), RP - r * math.cos(q), z) for q in (u, v) for r in (RP, RP - .34) for z in (-.22, .46)] for u, v in zip(a[:-1], a[1:])], pivot="start of the wall on its front face, z = 0 = path; it turns left by 90 degrees with an outer radius of 1.6 m, the bed lies on the inside", view=dict(az=-50, eye=1.5, fill=.92), close=dict(at=(1.1, .45, .25), dist=1.4, az=-50, pitch=12), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (RP, RP, 0), (0, 1, 0))], notes="Round corner of the planter wall, outer radius 1.6 m, 90 degrees.")
def soil_b(b, X_, Y_, seed, skirt=.16):
    """Loose planting soil on a grid of points: crumbly, a little higher in the middle, with a few small stones."""
    z = .375 + .022 * pn(X_, Y_, 2.4, 1.7, seed % 9999, 3) + .012 * pn(X_, Y_, 2.4, 6.3, seed % 9998, 2); G = np.stack([X_, Y_, z], -1); nx, ny = X_.shape; pfield(b, X_, Y_, z, np.stack([0 * z + .10, np.clip(pn(X_, Y_, 2.4, 1.3, seed % 9997, 2) * .8, 0, .5), 0 * z + .5, 0 * z + .5], -1), [SOIL]); I = np.arange(nx * ny).reshape(nx, ny); V = G.reshape(-1, 3); T = TILE_M[SOIL]
    for e in (I[:, 0], I[-1, :], I[::-1, -1], I[0, ::-1]):
        t = V[e]; m = len(e); q = np.r_[0, np.cumsum(np.hypot(*np.diff(t[:, :2], axis=0).T))]
        if q[-1] < .02: continue
        k = np.arange(m - 1); f = np.stack([k + m, k + m + 1, k + 1, k], 1); uu = np.vstack([np.c_[q, 0 * q], np.c_[q, 0 * q - skirt]]) / T; b.add(np.vstack([t, t - (0, 0, skirt)]), f, uu[f], np.tile([.1, 0, .5, .5], (2 * m, 1)), SOIL)
    return b
def soil_straight(seed):
    X_, Y_ = np.meshgrid(np.linspace(0, 2.4, 25), np.linspace(.27, 1.60, 14), indexing="ij"); b = soil_b(PBuf(), X_, Y_, 4711); g = np.random.default_rng(seed); [rock(b, g.uniform(.1, 2.3), g.uniform(.4, 1.5), .37, g.uniform(.012, .030), key_seed(seed, i), sink=.4, sub=1, moss=.1) for i in range(12)]
    return res(b, [box_hull(0, 2.4, .27, 1.60, .20, .375)], module=(2.4, 0, 0), tiles=("x",), pivot="same origin as ORRA-0202_PlanterWall_Straight2m4", view=dict(az=-62, eye=1.3, fill=.9), close=dict(at=(1.2, .8, .38), dist=1.0, az=-60, pitch=26), connections=run_con(2.4), notes="Soil of the bed behind ORRA-0202_PlanterWall_Straight2m4: 1.33 m deep, surface 0.375 m above the path, so that the wall stands about 8 cm higher. Two beds back to back meet at y = 1.60.")
def soil_quarter(seed):
    r = np.linspace(0, 1.33, 14); a = np.linspace(0, math.pi / 2, 19); R_, A_ = np.meshgrid(r, a, indexing="ij"); X_, Y_ = R_ * np.sin(A_), RP - R_ * np.cos(A_); b = soil_b(PBuf(), X_[:, ::1], Y_[:, ::1], 4712); g = np.random.default_rng(seed); [rock(b, q * math.sin(w), RP - q * math.cos(w), .37, g.uniform(.012, .030), key_seed(seed, i), sink=.4, sub=1, moss=.1) for i, (q, w) in enumerate(zip(g.uniform(.2, 1.2, 9), g.uniform(.1, 1.45, 9)))]
    return res(b, [[(0, RP, z) for z in (.2, .375)] + [(1.33 * math.sin(q), RP - 1.33 * math.cos(q), z) for q in np.linspace(0, math.pi / 2, 5) for z in (.2, .375)]], pivot="same origin as ORRA-0202_PlanterWall_Curve90", view=dict(az=-50, eye=1.4, fill=.9), close=dict(at=(.5, 1.1, .38), dist=1.0, az=-50, pitch=26), connections=[("start", (0, .8, .375), (-1, 0, 0)), ("end", (.8, RP, .375), (0, 1, 0))], notes="Quarter round of soil for the bed inside ORRA-0202_PlanterWall_Curve90.")
ROWS = [(102, "GardenFlags_Straight4m", path_straight), (102, "GardenFlags_BendLeft30", path_bend), (102, "GardenFlags_Court4x4", path_court), (102, "GardenFlags_CourtFiller30", court_filler), (102, "GardenFlags_CourtWedge30", court_wedge), (107, "MossyKerb_Straight4m", kerb_straight), (107, "MossyKerb_BendLeft30", kerb_bend),
        (141, "GardenRill_Straight4m", rill_straight), (141, "GardenRill_BendLeft30", rill_bend), (141, "GardenRill_Falls4m", rill_falls), (141, "GardenRill_Water4m", water_straight), (141, "GardenRill_WaterBend30", water_bend), (141, "GardenRill_WaterFalls4m", water_falls), (141, "GardenRill_CulvertMouth", culvert), (202, "PlanterWall_Straight2m4", planter_straight), (202, "PlanterWall_Curve90", planter_curve), (202, "PlanterBed_Soil2m4", soil_straight), (202, "PlanterBed_SoilQuarter", soil_quarter)]
