"""Worn street of the picture: big slabs in uneven courses with open joints, the raised footway with its rounded kerb, a dished runnel with running water, slabs between tram rails."""
from water_base import WSURF, pfield, n2, wres
from way_base import *
from np_base import small
from town_stone import SLAB, TOWN
CAT = "Roads, stairs and bridges"
def flag(b, p, h, sid, moss, wet=.08, rr=.022, dome=.005, tilt=.010, depth=.05, crack=False, corner=.024, mat=SLAB, n=13):
    """One worn slab, now and then split across; p in place on the ground plane."""
    g = np.random.default_rng(sid); ps = [p]
    if crack:
        c = poly_centroid(p); a = g.uniform(.9, 2.2); d = np.array([math.cos(a), math.sin(a)]); m = np.array([-d[1], d[0]]); k = float(m @ c) + g.uniform(-.05, .05); ps = [inset_poly(q, .0022) for q in (clip_poly(p, m, k), clip_poly(p, -m, -k)) if q is not None and poly_area(q) > .02]
    for i, q in enumerate(ps): sett(b, same_start(q), h + (g.uniform(-.004, .002) if i else 0), mat, key_seed(sid, "c", i), n=n, rr=rr if not crack else rr * .7, dome=dome, amp=.0035, moss=moss, wet=wet, tilt=tilt, depth=depth, corner=corner if not crack else .012)
def rows(y0, y1, lo, hi, seed): return y0 + np.r_[0, np.cumsum(split_len(y1 - y0, lo, hi, np.random.default_rng(seed)))]
def slabs(b, L, ys, seed, zf, lo=.30, hi=.60, var=0, joint=(.006, .012), skip=None, moss=(.12, .5), crackp=.06, wetf=None, **k):
    """Courses along X between the lines ys; the slab over each end of a course belongs to both neighbours, so pieces of one family interlock."""
    for j, (a, c) in enumerate(zip(ys[:-1], ys[1:])):
        for x0, x1, _, _, sid in courses(L, [1.], lo, hi, key_seed(seed, "row", j), var):
            g = np.random.default_rng(sid); q = inset_poly(rect(x0, x1, a, c), g.uniform(*joint)); cx, cy = poly_centroid(q)
            if skip is not None and skip(cx, cy): continue
            s_ = g.uniform(-.016, .016); q = q + np.where(q[:, 1:] > cy, 1, -1) * np.array([[s_, 0]]) if x0 > 0 and x1 < L else q; e = .05; h = float(zf(cx % L, cy)) + g.uniform(-.006, .004); t = PBuf()
            flag(t, q - (cx, cy), 0., sid, moss[1] if g.random() < .22 else moss[0], wet=.08 if wetf is None else float(wetf(cx, cy)), crack=g.random() < crackp and x0 > 0 and x1 < L, **k); sy = (float(zf(cx % L, cy + e)) - float(zf(cx % L, cy - e))) / 2 / e
            b.merge(t.deform(lambda V: np.c_[V[:, 0] + cx, V[:, 1] + cy, V[:, 2] + h + V[:, 1] * sy]))
def moss_joints(b, L, ys, seed, n=16):
    g = np.random.default_rng(key_seed(seed, "tf")); P = [(g.uniform(.15, L - .15), ys[int(g.integers(1, len(ys) - 1))] + g.uniform(-.004, .004), -.022) for _ in range(n)]; tufts(b, P, key_seed(seed, "t"), H=(.03, .075), cells_=("grass_coast", "grass_river"), n=(4, 9), R=.030)
SEED = 85101
_swell = lambda L: (lambda x, y: .010 * np.sin(2 * math.pi * x / L + 1.) * np.sin(math.pi * np.clip(y / 4., 0, 1)) + .008 * np.sin(4 * math.pi * x / L + y * 1.1) * np.sin(math.pi * np.clip(y / 4., 0, 1)))
def street(var=0, mend=False):
    def f(seed):
        b = PBuf(); L = 4.; ys = rows(0, 4., .215, .325, key_seed(SEED, "ys")); zf = _swell(L); hole = (1.32, 2.72, ys[5], ys[10]) if mend else None
        skip = (lambda x, y: hole[2] < y < hole[3] and hole[0] - .25 < x < hole[1] + .25) if mend else None; bedz(b, 0, L, 0, 4., zf, .16, d=.026, skirt=.22); slabs(b, L, ys, SEED, zf, var=var, skip=skip)
        if mend:                                                                     # a mend in small setts, laid by another hand
            xs = [(x0, x1, j) for j in range(5, 10) for x0, x1, _, _, sid in courses(L, [1.], .30, .60, key_seed(SEED, "row", j), var) if skip((x0 + x1) / 2, (ys[j] + ys[j + 1]) / 2)]
            for j in range(5, 10): a, c = min(q[0] for q in xs if q[2] == j), max(q[1] for q in xs if q[2] == j); setts(b, a + .004, c - .004, int(round((c - a) / .115)), ys[j] + .003, ys[j + 1] - .003, lambda x, y: float(zf(x, y)) - .003, key_seed(SEED, "mend", j), .13, .20)
        moss_joints(b, L, ys, key_seed(SEED, var, mend), 18); weather(b, .06, .12, .10, seed)
        return res(b, [box_hull(0, L, 0, 4., -.22, .0)], module=(L, 4., 0), tiles=("x", "y"), pivot="corner of the field, z = 0 = walking surface; courses run along X", view=dict(ground_z=-.02, az=-62, eye=3.4, lens=40, fill=.95), close=dict(at=(1.6, 1.2, 0), dist=1.9, az=-60, pitch=22), connections=run_con(L), notes="Old street of worn slabs in uneven courses along X, open mossy joints, a slab split here and there. 4 x 4 m; repeats in X and Y. " + ("With a mend in small setts where the slabs were taken up. " if mend else "") + "The plain field and the mended one have the same courses and the same slabs on their edges, so they can be mixed; turn a row by 180 degrees to hide the repeat.")
    return f
KW, FW, KH = .30, 1.70, .10                                                              # kerb width, footway width, kerb height
def footway(seed):
    b = PBuf(); L = 4.; ys = np.r_[KW, rows(KW, FW, .30, .46, key_seed(SEED, "fy"))[1:]]; fall = lambda x, y: KH + .012 * (np.asarray(y, float) - KW) / FW + 0 * np.asarray(x, float); bedz(b, 0, L, .06, FW, lambda x, y: np.where(y < KW - .05, KH - .06, fall(x, y)), .16, d=.026, skirt=.30)
    slabs(b, L, ys, key_seed(SEED, "foot"), fall, .42, .85)
    for x0, x1, _, _, sid in courses(L, [1.], .75, 1.30, key_seed(SEED, "kerb")):
        g = np.random.default_rng(sid); h = KH + g.uniform(-.004, .006); w = x1 - x0 - .008; t = PBuf(); block(t, (w, KW - .006, .30), (0, 0, 0), mat=SLAB, seed=key_seed(sid, "k"), r=.040, step=(.12, .07, .09), amp=.006, chips=.022, moss=.35, wet=.12, grime=.6)
        def worn(V, w=w): k = np.clip((-V[:, 1] - KW * .10) / (KW * .4), 0, 1); up = V[:, 2] > .05; return np.c_[V[:, 0], V[:, 1], V[:, 2] - up * (.022 * k ** 2 + .008 * np.exp(-(V[:, 0] / (w * .3)) ** 2))]          # the outer edge is rounded off by feet and wheels
        b.merge(t.deform(worn).xform(np.eye(3), ((x0 + x1) / 2, KW / 2, h - .15)))
    moss_joints(b, L, np.r_[.0, ys], key_seed(SEED, "fm"), 12); weather(b, .08, .15, .10, seed)
    return res(b, [box_hull(0, L, .0, FW, -.22, KH)], module=(L, 0, 0), tiles=("x",), pivot="start of the run on the street edge of the kerb (y = 0), z = 0 = street level; the footway lies behind it, up to y = 1.70, 0.10 m higher", view=dict(ground_z=0., az=-62, eye=2.9, lens=42, fill=.95), close=dict(at=(1.7, .15, .06), dist=1.6, az=-62, pitch=18), connections=run_con(L, 0.), notes="Raised footway in front of the shops: long kerb stones with a worn, rounded edge, slabs behind them. 4 m long, 1.70 m deep, kerb 0.10 m. Repeats along X.")
RW, RD = .84, .060                                                                       # runnel width and depth
_dish = lambda y: -RD * np.clip(np.sin(math.pi * np.clip(np.asarray(y, float) / RW, 0, 1)), 0, 1) ** .9
def runnel(seed):
    b = PBuf(); L = 4.; ys = np.array([0, .22, .42, .62, RW]); zf = lambda x, y: _dish(y) + 0 * np.asarray(x, float); bedz(b, 0, L, 0, RW, zf, .07, d=.026, skirt=.22, wet=.6); slabs(b, L, ys, key_seed(SEED, "run"), zf, .38, .80, wetf=lambda x, y: .10 + .75 * sstep(.36, .12, abs(y - RW / 2)), moss=(.25, .75), crackp=.04, tilt=.004, dome=.001)
    weather(b, .10, .2, .10, seed)
    return res(b, [box_hull(0, L, 0, RW, -.24, -.03)], module=(L, 0, 0), tiles=("x",), pivot="start of the run on its left edge (y = 0), z = 0 = street level", view=dict(ground_z=-.16, az=-62, eye=2.9, lens=42, fill=.95), close=dict(at=(1.5, .4, -.03), dist=1.4, az=-60, pitch=22), connections=run_con(L), notes="Shallow stone runnel across or along the street: four courses of narrow slabs laid to a dish 0.84 m wide and 60 mm deep, easy to step over and to drive through. Repeats along X. ORRA-0110_WornRunnel_Water4m is its water; ORRA-0111_DrainGrate fits at its end.")
def runnel_water(seed):
    b = Buf(); L = 4.; WL = -.034; y = np.linspace(0, RW / 2, 200); e = float(np.interp(-WL, -_dish(y), y)); nx = 270; x = np.linspace(0, L, nx)[:, None]; r = 1.3; a = 2 * math.pi * x / L; m = 33; q = np.linspace(-1, 1, m)[None]; edge = lambda sd: .030 * n2(r * np.cos(a) * 3, r * np.sin(a) * 3, 1., seed + sd, 3)
    lo, hi = e - .012 + edge(1), RW - e + .012 + edge(2); Y = lo + (hi - lo) * (q + 1) / 2; X = np.broadcast_to(x, Y.shape); P = lambda k, sd: n2(r * np.cos(a) * k + 5, r * np.sin(a) * k + Y * 7 * k, 1., seed + sd, 3); w1, w2 = P(1.6, 3), P(4.2, 4); lines = np.sin(2 * math.pi * 11 * x / L + 4 * np.abs(q) + 2.4 * w1) * np.exp(-np.abs(q) * 1.4); k = 1 - np.abs(q) ** 4
    Z = WL + (.0045 * w1 + .0035 * w2 + .0025 * lines) * k; f = np.clip(.05 + .85 * sstep(.30, .70, w1 + .35 * lines) + .25 * sstep(.86, 1., np.abs(q)), 0, 1) * .75; pfield(b, X, Y, Z, np.stack([0 * Z + .10 + .22 * k, f, 0 * Z + .7, 0 * Z + .5], -1), [WSURF], UV=np.stack([X, Y], -1))
    return wres(b, "same origin as ORRA-0110_WornRunnel_4m", WL, [("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))], "Water running in the stone runnel ORRA-0110_WornRunnel_4m, about 25 mm deep in the middle. Repeats every 4 m; move the normal map along +X in the material (0.5 m a second).", module=(L, 0, 0), stage=[("ORRA-0110_WornRunnel_4m", (0, 0, 0))], view=dict(az=-60, eye=1.3, lens=42, refs=False), close=dict(at=(2., .4, -.03), dist=1.2, pitch=24, az=-62))
G_ = .38                                                                                  # half of the 0.76 m track gauge used by all street rails
def tramway(seed):
    b = PBuf(); L = 4.; W = 2.4; mid = W / 2; ra, rb = mid - G_ - .025, mid + G_ + .025; zf = lambda x, y: 0. * np.asarray(x, float); ys = np.array([0, .34, ra - .070, ra + .115, mid, rb - .115, rb + .070, W - .34, W]); ys = np.array([0, .355, ra - .065]); yi = np.array([ra + .120, mid - .02, rb - .120]); yo = np.array([rb + .065, W - .355, W])
    for y0, y1 in ((0, ra - .044), (ra + .088, rb - .088), (rb + .044, W)): bedz(b, 0, L, y0, y1, zf, .16, d=.040, skirt=.22)          # the rails stand in their own bed between the strips
    for k, y in enumerate((ys, yi, yo)): slabs(b, L, y, key_seed(SEED, "tram", k), zf, .45, .95, joint=(.005, .009), crackp=.05)
    n = 25; x = np.linspace(0, L, n)
    for i, (y, s) in enumerate(((ra, 1), (rb, -1))): groove_rail(b, np.c_[x, 0 * x + y, 0 * x], s, key_seed(SEED, "rail", i), i)
    for y0, y1, k in ((ra - .063, ra - .028, 0), (ra + .078, ra + .118, 1), (rb - .118, rb - .078, 2), (rb + .028, rb + .063, 3)): field(b, 0, L, y0, y1, .2, lambda X_, Y_: 0 * X_ - .010 + .002 * np.sin(2 * math.pi * X_ / L * 3 + k), JOINT, lambda X_, Y_, Z_: np.stack([0 * X_ + .15, 0 * X_ + .35, 0 * X_ + .7, 0 * X_ + .5], -1))
    weather(b, .06, .12, .10, seed)
    return res(b, [box_hull(0, L, 0, W, -.22, 0.)], module=(L, 0, 0), tiles=("x",), pivot="start of the run on its left edge (y = 0), z = 0 = walking surface = rail head; track centre at y = 1.20", view=dict(ground_z=-.02, az=-62, eye=2.9, lens=42, fill=.95), close=dict(at=(1.4, .75, 0), dist=1.6, az=-60, pitch=20), connections=run_con(L, 0., ("track", (0, 1.2, 0), (-1, 0, 0))), notes="Tram track in the slab street: grooved rails, long worn slabs between and beside them. 4 m long, 2.40 m wide. Repeats along X; joins ORRA-0101_WornSlabs_Street4x4 along both sides.")
ROWS = (
    (101, "WornSlabs_Street4x4", street(0)), (601, "WornSlabs_Street4x4_SettMend", street(1, True)),
    (102, "WornFootway_RoundedKerb4m", footway), (110, "WornRunnel_4m", runnel), (110, "WornRunnel_Water4m", runnel_water), (1103, "WornSlabs_TramTrack4m", tramway),
)
