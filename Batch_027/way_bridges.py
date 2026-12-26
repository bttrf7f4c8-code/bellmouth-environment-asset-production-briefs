"""Wide service-route bridges and the twin culvert, ORRA-1112 and ORRA-1116 to 1118. The stone bridge and the pipe bridge follow the concept pictures of the Orra team."""
from way_base import *

from way_tint import MAIN                                                                   # the big pipes are bluer and paler than the iron frames, as in Batch_023
FE = dict(r=.002, step=.14, amp=.0004, grime=.6)                                           # wrought flat iron
SK = dict(r=.018, step=(.22, .16, .16), amp=.006, chips=.014)                                          # blocks seen from some way off
def perp(d): B_ = basis(unit(d)); return B_[:, 0], B_[:, 1]
def pflange(b, c, d, r, R, seed, t=.040, n=12, bore=0.):
    """Pipe flange: sealing face through c, outward normal d, bolt heads on the back."""
    d = unit(d); c = A(c, float); lathe(b, [(r * .98, -t), (R - .006, -t), (R, -t + .006), (R, -.005), (R - .005, 0), *([(r * .80, 0), (r * .80, -bore), (0, -bore)] if bore else [(0, 0)])], c, d, 36, MAIN, seed, closed=False, grime=.55); lathe(b, [(r * .99, -t - .07), (r + .022, -t - .012), (r + .032, -t + .002)], c, d, 36, MAIN, seed + 1, closed=False, grime=.6)
    u, v = perp(d); [bolt(b, c + (u * math.cos(q) + v * math.sin(q)) * (r + R) / 2 * 1.02 - d * t, -d, .013, key_seed(seed, i)) for i, q in enumerate((np.arange(n) + .5) * 2 * math.pi / n)]
def pring(b, c, d, r, seed, w=.05): lathe(b, [(r - .003, -w), (r + .010, -w * .7), (r + .010, w * .7), (r - .003, w)], c, unit(d), 36, MAIN, seed, closed=False, grime=.6)

# ------------------------------------------------------------------ masonry with openings
def arched_face(b, y, s, L, arches, hs, bot, top, seed, lo=.46, hi=.86, depth=.24, holes=(), extra=None, moss=.3, wet=0., x0=0., spacing=.075):
    """One long side of a bridge. arches = (cx, cz, R, half width at the spring, spring z, ring height); holes = (cx, cz, r) round openings."""
    fr = frame((0, s * y, 0), (0, s, 0)); us = -1 if s > 0 else 1; st = [(min(us * a, us * c), max(us * a, us * c), z0, z1, i) for a, c, z0, z1, i in courses(L, hs, lo, hi, seed, 0, bot, False, x0)]
    def clip(p):
        p = clip_poly(p, (0, 1), top)
        if p is None: return None
        if extra is not None: p = extra(p, us)
        for cx, cz, R, h, sp, ring in arches:
            if p is None or len(p) < 3: return None
            c = poly_centroid(p); x = us * c[0]
            if abs(x - cx) > h + 2.: continue
            if c[1] < sp + .02:
                if abs(x - cx) < h + 1.2: p = clip_poly(p, (us, 0), cx - h) if x < cx else clip_poly(p, (-us, 0), -(cx + h))
            elif math.hypot(x - cx, c[1] - cz) < R + 1.6: p = tangent_clip(us * cx, cz, R + ring * .5)(p) if math.hypot(x - cx, c[1] - cz) > R * .9 else None
        for cx, cz, r in holes:
            if p is None or len(p) < 3: return None
            c = poly_centroid(p); q = math.hypot(us * c[0] - cx, c[1] - cz)
            if q < r + 1.: p = tangent_clip(us * cx, cz, r)(p) if q > r * .62 else None
        return p
    wall_face(b, fr, st, depth=depth, clip=clip, moss=moss, wet=wet, rr=.020, dome=.014, min_area=.012, spacing=spacing)
    for k, (cx, cz, R, h, sp, ring) in enumerate(arches): ha = math.asin(min(1., h / R)) if cz < sp - .01 else math.pi / 2; arch_ring(b, fr, us * cx, cz, R, R + ring, math.pi / 2 - ha, math.pi / 2 + ha, max(9, int(2 * ha * R / .46) | 1), .34, key_seed(seed, "r", k), proud=.035, moss=moss * .8, wet=wet)
def soffit(b, cx, cz, R, ha, y0, y1, seed, ring=.26, w=.52, **k):
    """Lining stones under an arch, laid along Y."""
    n = max(7, int(2 * ha * R / w) | 1)
    for i in range(n):
        t = math.pi / 2 - ha + 2 * ha * (i + .5) / n; wd = 2 * ha * R / n; y = y0 - (.25 if i % 2 else 0)
        for j, l in enumerate(split_len(y1 - y0 + .25, .60, 1.05, np.random.default_rng(key_seed(seed, i)))):
            ya, yb = max(y, y0), min(y + l, y1); y += l
            if yb - ya > .08: R_ = np.stack([(0, 1, 0), (math.sin(t), 0, -math.cos(t)), (-math.cos(t), 0, -math.sin(t))], 1); R_[:, 1] *= np.sign(np.linalg.det(R_)); block(b, (yb - ya - .010, wd + .010, ring), (cx + (R + ring / 2) * math.cos(t), (ya + yb) / 2, cz + (R + ring / 2) * math.sin(t)), R_, LIME, key_seed(seed, i, j), **{**SK, "r": .012, "step": (.30, .20, .30)}, **k)
def core_fill(b, L, arches, bot, top, y0, y1, seed, topf=None):
    """Solid inside: columns that follow the arches, so that no joint looks through."""
    tf = topf or (lambda x: top); e = {.002, L - .002}
    for cx, cz, R, h, sp, ring in arches: e |= {cx - h - .10, cx + h + .10} | set(np.linspace(cx - h, cx + h, 13))
    e = sorted(q for q in e if .001 < q < L - .001)
    def low(x):
        for cx, cz, R, h, sp, ring in arches:
            if abs(x - cx) < h + .001: return cz + math.sqrt(max(0., (R + .12) ** 2 - (x - cx) ** 2))
        return None
    for a, c in zip(e[:-1], e[1:]):
        m = low((a + c) / 2)
        if m is None and any(abs((a + c) / 2 - q[0]) < q[3] + .10 for q in arches): q = min(arches, key=lambda q: abs((a + c) / 2 - q[0])); la = lc = bot
        elif m is None: la = lc = bot
        else: la, lc = low(a) or m, low(c) or m
        prism(b, ccw([(a, la), (c, lc), (c, tf(c)), (a, tf(a))]), frame((0, y0, 0), (0, -1, 0)), y1 - y0, GRIT, seed, grime=.9)
def jambs(b, arches, bot, y0, y1, hs, seed, **k):
    for i, (cx, cz, R, h, sp, ring) in enumerate(arches):
        for s in (-1, 1): st = courses(y1 - y0, hs, .50, .90, key_seed(seed, i, s), 0, bot, False, y0 if s < 0 else -y1); wall_face(b, frame((cx + s * h, 0, 0), (-s, 0, 0)), st, depth=.20, clip=lambda p: clip_poly(p, (0, 1), sp + .03), rr=.018, dome=.012, spacing=.10, min_area=.012, **k)

# ------------------------------------------------------------------ 1116 river bridge
HB, PTB = 2.10, .42; YB = HB + PTB                                                         # half clear width, parapet, half total width
BB, WL = -6., -5.                                                                          # foot of the masonry, mean water level
HC = [.40, .38, .36, .36, .35, .34, .35, .34, .33, .33, .32, .32, .31, .31, .30, .30, .30, .30]
def _riverdeck(b, L, seed):
    prism(b, rect(.002, L - .002, -HB - .1, HB + .1), ((0, 0, -.045), np.eye(3)), .14, GRIT, 3, grime=.9); P = []; y = -HB
    for i, h in enumerate((.58, .64, .60, .56, .62, .60, .60)): P += [(rect(a, c, y, y + h), sid) for a, c, _, _, sid in courses(L, [1.], .62, 1.10, key_seed(seed, "d", i), 0, 0, False)]; y += h
    lay_slabs(b, P, z=0., thick=.06, joint=.012, moss=.35, wet=.06, chips=.008, amp=.003, zfn=lambda x, y: -.018 * np.exp(-((np.abs(y) - .74) / .2) ** 2) + .006)
    for s in (-1, 1):
        yc = s * (HB + PTB / 2); [block(b, (c - a - .008, PTB + .16, .17), ((a + c) / 2, yc + s * .05, -.09), mat=LIME, seed=sid, **SK, moss=.4) for a, c, _, _, sid in courses(L, [1.], .70, 1.15, key_seed(seed, "b", s), 0, 0, False)]
        z = -.005
        for j, h in enumerate((.38, .34)): [block(b, (c - a - .010, PTB - .02, h - .008), ((a + c) / 2, yc, z + h / 2), mat=LIME, seed=sid, **SK, moss=.3) for a, c, _, _, sid in courses(L, [1.], .60, 1.05, key_seed(seed, "p", s, j), 0, 0, False)]; z += h
        block(b, (L - .06, PTB - .12, z - .04), (L / 2, yc, z / 2), mat=GRIT, seed=4, r=.004, step=.6, amp=0., grime=.9); [block(b, (c - a - .008, PTB + .10, .13), ((a + c) / 2, yc, z + .065), mat=LIME, seed=sid, **SK, moss=.5) for a, c, _, _, sid in courses(L, [1.], .70, 1.10, key_seed(seed, "c", s), 0, 0, False)]
def _riverwet(b, seed):
    weather(b, .3, .4, .3, seed); return b.paint(lambda V, C: C + np.stack([.75 * sstep(WL + .7, WL - .1, V[:, 2]), .75 * sstep(WL + 1.2, WL + .1, V[:, 2]) * (.6 + .4 * np.sin(V[:, 0] * 2.1 + V[:, 1])), .35 * sstep(WL + .8, WL - .2, V[:, 2]), 0 * V[:, 0]], 1))
def _deckhulls(L): return [box_hull(0, L, -YB, YB, -.40, 0)] + [box_hull(0, L, *sorted((s * HB, s * YB)), 0, .85) for s in (-1, 1)]
RV = dict(az=-128, eye=1.9, fill=.92, ground_z=WL)
@lean(.7)
def river_span(seed):
    b = PBuf(); L = 9.; h, sp, rise = 4., -3.3, 2.55; R = (h * h + rise * rise) / (2 * rise); cz = sp + rise - R; ar = [(4.5, cz, R, h, sp, .45)]; ha = math.asin(h / R)
    for s in (-1, 1): arched_face(b, YB, s, L, ar, HC, BB, -.17, key_seed(seed, "f", s))
    soffit(b, 4.5, cz, R, ha, -YB + .30, YB - .30, key_seed(seed, "s"), moss=.12, wet=.3, grime=.9); core_fill(b, L, ar, BB, -.12, -YB + .12, YB - .12, 5); jambs(b, ar, BB, -YB + .10, YB - .10, HC[:9], key_seed(seed, "j"), moss=.3, wet=.35); _riverdeck(b, L, seed); _riverwet(b, seed); t = np.linspace(-ha, ha, 9)
    return res(b, _deckhulls(L) + [box_hull(0, .5, -YB, YB, BB, -.4), box_hull(8.5, 9, -YB, YB, BB, -.4)] + [[(4.5 + r * math.sin(q), y, min(cz + r * math.cos(q), -.38)) for r in (R, R + .9) for q in (p, n) for y in (-YB, YB)] for p, n in zip(t[:-1], t[1:])], module=(9, 0, 0), connections=run_con(L, 0., ("water", (4.5, 0, WL), (0, 0, 1)), ("pipe bracket line", (0, -YB - .22, -1.), (-1, 0, 0))), pivot="start of the span on the centre line, z = 0 at the road", view=RV, close=dict(at=(2.2, -YB, -1.5), dist=4., az=-122, pitch=-8),
        notes="River span of the wide stone bridge: road 4.2 m between parapets, opening 8.0 m, crown 0.75 m below the road. Water is meant to stand at z = -5.0, which leaves 4.2 m of headroom for boats. Chain: FloodArch_RoundDoor, RiverPier, RiverSpan, RiverPier and so on; every end fits every other end.")
@lean(.7)
def river_pier(seed):
    b = PBuf(); L = 2.; r = 1.32; zt = -2.95
    for s in (-1, 1):
        arched_face(b, YB, s, L, [], HC, BB, -.17, key_seed(seed, "f", s), extra=lambda p, us: p if poly_centroid(p)[1] > zt - .6 else None)
        c = PBuf(); W_ = math.pi * r; hs = [q for q in HC]; n = 0; z = BB
        while z + hs[n] < zt + .1: z += hs[n]; n += 1
        k = (zt - BB) / sum(hs[:n]); wall_face(c, frame((0, 0, 0), (0, -1, 0)), courses(W_, [q * k for q in hs[:n]], .46, .80, key_seed(seed, "n", s), 0, BB, False), depth=.26, rr=.022, dome=.016, spacing=.055, moss=.45)
        def wrap_(V, s=s): a = V[:, 0] / r; ro = r - V[:, 1] + .09 * np.clip((zt - V[:, 2]) / (zt - BB), 0, 1); return np.stack([1. + s * ro * np.cos(a), s * (YB - .06) + s * ro * np.sin(a), V[:, 2]], 1)
        b.merge(c.deform(wrap_)); c = PBuf(); hc = [.38, .36, .34, .32]; H_ = sum(hc); r1 = .30                  # cone of wedge stones over the nose
        wall_face(c, frame((0, 0, 0), (0, -1, 0)), courses(W_, hc, .60, 1.0, key_seed(seed, "c", s), 0, 0, False), depth=.10, rr=.020, dome=.012, spacing=.06, moss=.55)
        def cone(V, s=s): a = V[:, 0] / r; q = np.clip(V[:, 2] / H_, 0, 1); ro = (r + .10) * (1 - q) + r1 * q - V[:, 1]; return np.stack([1. + s * ro * np.cos(a), s * (YB - .06) + s * ro * np.sin(a), zt + .12 + V[:, 2]], 1)
        b.merge(c.deform(cone)); c = PBuf(); m = 7
        for i in range(m): a = math.pi * (i + .5) / m; block(c, (math.pi * (r + .12) / m - .010, .34, .16), (1. + s * (r - .02) * math.cos(a), s * (YB - .06) + s * (r - .02) * math.sin(a), zt + .06), rot("z", s * a + math.pi / 2), LIME, key_seed(seed, "l", s, i), **SK, moss=.5)
        b.merge(c); lathe(b, [(0, 0), (.36, 0), (.36, .10), (.26, .16), (.20, .30), (.10, .38), (0, .40)], (1., s * (YB - .02), zt + .10 + H_), Z, 18, LIME, key_seed(seed, "t", s), closed=False, moss=.4)
        lathe(b, [(0, BB), (r - .16, BB), (r - .22, zt), (r1 - .06, zt + H_), (0, zt + H_)], (1., s * (YB - .06), 0), Z, 22, GRIT, 3, closed=False, grime=.9)
    core_fill(b, L, [], BB, -.12, -YB + .12, YB - .12, 5); _riverdeck(b, L, seed); _riverwet(b, seed)
    return res(b, _deckhulls(L) + [box_hull(0, L, -YB, YB, BB, -.4)] + [disc_hull(r + .08, BB, zt + .14, 10, (1., s * (YB - .06))) for s in (-1, 1)] + [[(1. + q * math.cos(a), s * (YB - .06) + q * math.sin(a), z) for q, z in ((r + .1, zt + .14), (.3, zt + 1.7)) for a in np.arange(8) * math.pi / 4] for s in (-1, 1)], module=(2, 0, 0), connections=run_con(L, 0., ("cone top", (1., -YB - .02, round(zt + .50 + H_, 3)), (0, 0, 1))), pivot="start of the piece on the centre line, z = 0 at the road", view={**RV, "fill": 1.0}, close=dict(at=(1., -YB - .8, -2.4), dist=3.6, az=-125, pitch=6), notes="Pier of the wide stone bridge, 2.0 m long, with round cutwaters on both sides under cones of wedge stones. Goes between two spans, or between a span and the flood arch.")
@lean(.7)
def flood_abutment(seed):
    b = PBuf(); L = 6.2; ar = [(1.7, -3.1, 1.2, 1.2, -3.1, .34)]; dc = (4.55, -3.75, .80); rec = .34
    for s in (-1, 1): arched_face(b, YB, s, L, ar, HC, BB, -.17, key_seed(seed, "f", s), holes=[(dc[0], dc[1], dc[2] + .12)] if s < 0 else (), depth=.24)
    arch_ring(b, frame((0, -YB, 0), (0, -1, 0)), dc[0], dc[1], dc[2], dc[2] + .26, -math.pi / 2, 1.5 * math.pi, 17, .42, key_seed(seed, "dr"), proud=.05, moss=.3)
    soffit(b, 1.7, -3.1, 1.2, math.pi / 2, -YB + .24, YB - .24, key_seed(seed, "s"), ring=.22, w=.42, moss=.2, wet=.35, grime=.9)
    core_fill(b, 3.36, ar, BB, -.12, -YB + .12, YB - .12, 5)
    prism(b, rect(3.355, L - .002, BB, -.12), frame((0, -YB + rec, 0), (0, -1, 0)), 2 * YB - rec - .12, GRIT, 6, grime=.9); q = dc[2] + .14
    for x0, x1, z0, z1 in ((3.355, dc[0] - q, BB, -.12), (dc[0] + q, L - .002, BB, -.12), (dc[0] - q, dc[0] + q, BB, dc[1] - q), (dc[0] - q, dc[0] + q, dc[1] + q, -.12)): prism(b, rect(x0, x1, z0, z1), frame((0, -YB + .12, 0), (0, -1, 0)), rec - .10, GRIT, 7, grime=.9)
    jambs(b, ar, BB, -YB + .10, YB - .10, HC[:9], key_seed(seed, "j"), moss=.35, wet=.4)
    d = A([dc[0], -YB + rec - .02, dc[1]]); lathe(b, [(0, 0), (dc[2] + .01, 0), (dc[2] + .01, .05), (dc[2] - .07, .05), (dc[2] - .08, .030), (.55, .034), (.545, .052), (.50, .052), (.495, .036), (.31, .040), (.305, .060), (.265, .060), (.26, .044), (.085, .050), (.08, .085), (0, .095)], d, -Y, 48, GIRON, key_seed(seed, "dd"), closed=False, grime=.65)
    [bolt(b, d + [(dc[2] - .03) * math.cos(a), -.05, (dc[2] - .03) * math.sin(a)], -Y, .017, i) for i, a in enumerate(np.arange(20) * math.pi / 10)]; [bolt(b, d + [.41 * math.cos(a), -.034, .41 * math.sin(a)], -Y, .013, i) for i, a in enumerate(np.arange(12) * math.pi / 6)]
    for z in (-.34, .34): beam(b, d + [-dc[2] + .02, -.060, z], d + [-.20, -.060, z * .92], .075, .022, GIRON, key_seed(seed, "hg", z), up=(0, 0, 1), **KG); rod(b, d + [-dc[2] + .05, -.075, z - .07], d + [-dc[2] + .05, -.075, z + .07], .026, IRON, seed, 14)
    loop(b, d + [.56, -.085, 0], .070, .011, X, IRON, seed, 26, 9); lathe(b, [(0, 0), (.035, 0), (.035, .02), (.018, .035), (0, .035)], d + [.56, -.045, .07], -Y, 14, IRON, seed, closed=False)
    block(b, (1.15, .56, .16), (dc[0], -YB - .10, dc[1] - dc[2] - .30), mat=LIME, seed=key_seed(seed, "st"), **SK, moss=.45); [block(b, (.62, .46, .36), (dc[0] + s * .10, -YB - .22 - .30 * k, dc[1] - dc[2] - .56 - .30 * k), mat=LIME, seed=key_seed(seed, "sp", k), **SK, moss=.5) for k, s in enumerate((1, -1, 1))]
    for s in (-1, 1): [block(b, (c - a - .012, .50, .44), ((a + c) / 2, s * (YB + .12), BB + .22), mat=LIME, seed=sid, **SK, moss=.6, wet=.4) for a, c, _, _, sid in courses(L - 2.95, [1.], .62, 1.05, key_seed(seed, "ft", s), 0, 0, False, 2.95)]
    _riverdeck(b, L, seed); _riverwet(b, seed); g = np.random.default_rng(key_seed(seed, "iv"))
    for k in range(9):                                                                      # creeper from the parapet, clear of the door
        x = g.uniform(5.3, 6.15) if k % 3 else g.uniform(3.2, 3.9); ln = g.uniform(1.2, 3.2) * (1 if k % 3 else .45); q = path(k, [(x, -HB - .10, .86), (x, -YB + .02, .92), (x + g.normal(0, .06), -YB - .10, .70), (x + g.normal(0, .12), -YB - .12, -.25), (x + g.normal(0, .2), -YB - .05, -.2 - ln * .5), (x + g.normal(0, .25), -YB - .04, -.2 - ln)], .02, 20); limb(b, q, np.linspace(.008, .002, len(q)), BARK_OAK, k, seg=5); m = np.repeat(np.arange(1, len(q)), 5); sprigs(b, q[m] + g.normal(0, .06, (len(m), 3)) * [1, .35, 1], nrm_rows(np.c_[g.normal(0, 1, len(m)), -np.abs(g.normal(.5, .3, len(m))), g.normal(-.2, .5, len(m))]), 4, .10, .080, .060, ["ivy", "creeper"], key_seed(seed, "sp", k), upk=.4)
    return res(b, _deckhulls(L) + [box_hull(0, .5, -YB, YB, BB, -.4), box_hull(2.9, L, -YB, YB, BB, -.4), box_hull(.5, 2.9, -YB, YB, -1.9, -.4)] + [[(1.7 + s * 1.2 * q, y, z) for y in (-YB, YB) for q, z in ((1, -3.1), (math.cos(.8), -3.1 + 1.2 * math.sin(.8)), (1, -1.9), (0., -1.9))] for s in (-1, 1)], module=(6.2, 0, 0), connections=run_con(L, 0., ("door", (dc[0], -YB, dc[1]), (0, -1, 0))), pivot="river end of the piece on the centre line, z = 0 at the road; the bank lies towards +X", view={**RV, "fill": .98, "az": -122}, close=dict(at=(dc[0], -YB, dc[1]), dist=3.4, az=-112, pitch=2), notes="Bank end of the wide stone bridge: flood arch 2.4 m wide, then the solid abutment with a round iron service door on the -Y side (1.6 m, closed, part of the mesh) and three rough steps. For the other bank turn the piece by 180 degrees; the door then faces the other side.")
@lean(.9)
def bridge_pipe(seed):
    b = PBuf(); r, y, z = .17, -YB - .27, -1.; x1 = 2.1; zc = -1.40; X2 = 3.6; zb = -1.32                         # clamped pipe: level run, two bends, vertical drop
    P = [A([0, y, z]), A([1.7, y, z])]; q = bez([(1.7, y, z), (2.0, y, z), (2.2, y, z - .12), (2.42, y, z - .34)], 12); e = bez([(3.05, y, z - .97), (3.25, y, z - 1.17), (3.36, y, z - 1.30), (3.36, y, z - 1.62)], 12); C_ = np.vstack([P, q[1:], e, [A([3.36, y, z - 2.25])]]); tube(b, C_, r, MAIN, 28, key_seed(seed, "p"), grime=.45, caps=False)
    pflange(b, (0, y, z), -X, r, .255, seed, .034, 10, .20); pflange(b, (3.36, y, z - 2.25), -Z, r, .255, seed + 3, .034, 10, .20)
    for p, d in (((1.62, y, z), X), ((2.44, y, z - .36), unit([1, 0, -1])), ((3.02, y, z - .94), unit([1, 0, -1])), ((3.36, y, z - 1.66), -Z)): lathe(b, [(r - .004, -.045), (r + .040, -.045), (r + .040, .045), (r - .004, .045)], p, d, 30, MAIN, seed + 5, closed=False, grime=.6)
    for p, d in (((.55, y, z), X), ((2.73, y, z - .65), unit([1, 0, -1])), ((3.36, y, z - 1.98), -Z)):
        n_ = np.cross(d, Y); lathe(b, [(r + .001, -.030), (r + .011, -.030), (r + .011, .030), (r + .001, .030)], p, d, 30, IRON, seed + 7, closed=True, grime=.7); beam(b, A(p) + n_ * (r + .09) + Y * .262, A(p) - n_ * (r + .09) + Y * .262, .085, .016, IRON, seed + 8, up=Y, **FE)
        for s in (-1, 1): beam(b, A(p) + n_ * s * (r + .020) - Y * .01, A(p) + n_ * s * (r + .020) + Y * .256, .055, .016, IRON, seed + 9 + s, up=n_, **FE); bolt(b, A(p) + n_ * s * (r + .062) + Y * .252, -Y, .014, 1)
    weather(b, .2, .1, .15, seed); hull = lambda p, q: bar_hull(p, q, 2 * r + .02, 2 * r + .02)
    return res(b, [hull((0, y, z), (2., y, z)), hull((2., y, z), (3.3, y, z - 1.3)), box_hull(3.17, 3.55, y - .19, y + .19, z - 2.25, z - 1.2)], connections=[("inlet", (0, y, z), (-1, 0, 0)), ("outlet", (3.36, y, round(z - 2.25, 3)), (0, 0, -1)), ("wall", (.55, -YB, z), (0, 1, 0))], pivot="the same pivot as the bridge pieces: centre line of the road, z = 0 at the road; the pipe hangs on the -Y face", view=dict(WV, az=-112, eye=4.6, fill=.95, ground_z=WL, refs=False, ground=False), close=dict(at=(2.7, y, -1.6), dist=1.9, az=-120, pitch=6), notes="Pipe clamped to the side of the bridge: level run, slanting run and a drop that ends 0.23 m above the cone of a pier when the pivot is placed 2.36 m before the pivot of the pier. Outer diameter 0.34 m.")

# ------------------------------------------------------------------ 1112 twin culvert
@lean(.75)
def twin_culvert(seed):
    b = PBuf(); L, D, top = 5.2, 2.4, 2.02; hx = L / 2; ar = [(hx + s * .98, .62, .72, .72, .62, .25) for s in (-1, 1)]; hs = [.27, .26, .25, .26, .25, .24, .24, .25]; bot = -.02; q = PBuf(); arched_face(q, 0., -1, L, ar, hs, bot, top, key_seed(seed, "f"), .32, .62, .20, spacing=.045, moss=.35)
    for a in ar: soffit(q, a[0], a[1], a[2], math.pi / 2, .20, D, key_seed(seed, "s", a[0]), ring=.18, w=.34, moss=.25, wet=.3, grime=.9)
    core_fill(q, L, ar, bot, top - .02, .10, D, 5); jambs(q, ar, bot, .10, D, hs[:3], key_seed(seed, "j"), moss=.4, wet=.6); b.merge(q.xform(np.eye(3), (-hx, 0, 0)))
    P = [(p, i) for p, i in [(rect(a, c, y, y + .46), sid) for k, y in enumerate(np.arange(-1.62, D - .1, .46)) for a, c, _, _, sid in courses(3.7 + (1.1 if y < -.4 else 0), [1.], .42, .78, key_seed(seed, "ap", k), 0, 0, False, -(3.7 + (1.1 if y < -.4 else 0)) / 2)]]; lay_slabs(b, P, z=0., thick=.06, joint=.014, moss=.45, wet=.9, chips=.01, amp=.004); prism(b, rect(-hx + .05, hx - .05, -1.60, D), ((0, 0, -.045), np.eye(3)), .16, GRIT, 4, wet=.9, grime=.9)
    block(b, (.44, .60, .72), (0, -.20, .33), mat=LIME, seed=key_seed(seed, "n"), **SK, moss=.5, wet=.4); lathe(b, [(0, -.03), (.222, -.03), (.222, .69), (0, .69)], (0, -.46, 0), Z, 16, LIME, key_seed(seed, "nn"), closed=False, moss=.5, wet=.4); lathe(b, [(.25, .69), (.25, .75), (.0, .92), (0, .92)], (0, -.44, 0), Z, 16, LIME, key_seed(seed, "nc"), closed=False, moss=.5)
    for s in (-1, 1):                                                                       # wing walls
        w = PBuf(); W_ = 1.75; zt = lambda x: top - .02 - .62 * np.asarray(x); wall_face(w, frame((0, 0, 0), (0, -1, 0)), courses(W_, hs, .34, .64, key_seed(seed, "w", s), 0, bot, False), depth=.20, moss=.4, spacing=.045, clip=lambda p: clip_poly(p, unit([.62, 1.]), float(unit([.62, 1.]) @ A([0, top - .02]))))
        prism(w, ccw([(.0, bot), (W_ - .02, bot), (W_ - .02, float(zt(W_)) - .02), (0, top - .05)]), frame((0, .10, 0), (0, -1, 0)), .28, GRIT, 6, grime=.9); wall_face(w, frame((W_, 0, 0), (1, 0, 0)), courses(.42, hs[:4], .44, .60, key_seed(seed, "we", s), 0, bot, False), depth=.12, moss=.4, clip=lambda p: clip_poly(p, (0, 1), float(zt(W_)) - .02)); x = 0; th = -math.atan(.62)
        for k, l in enumerate(split_len(W_ + .02, .46, .70, np.random.default_rng(key_seed(seed, "wc", s)))): block(w, ((l - .010) / math.cos(th), .56, .13), (x + l / 2, .20, float(zt(x + l / 2)) + .075), rot("y", -th), LIME, key_seed(seed, "wk", s, k), **SK, moss=.55); x += l
        a = math.radians(38); w_ = w if s > 0 else PBuf().merge(_mirror(w)); b.merge(w_.xform(rot("z", -s * a), (s * (hx - .10), .0, 0)))
    [block(b, (c - a - .008, .58, .15), ((a + c) / 2, .18, top + .055), mat=LIME, seed=sid, **SK, moss=.5) for a, c, _, _, sid in courses(L + .2, [1.], .62, .98, key_seed(seed, "c"), 0, 0, False, -hx - .1)]
    y0, z0, y1, z1 = -.86, .05, -.12, 1.62; d = unit([0, y1 - y0, z1 - z0])                  # debris rack: leaning bars on two cross beams
    for x in np.arange(-1.80, 1.801, .12):
        if abs(x) > .30: rod(b, (x, y0, z0), (x, y1, z1), .011, GIRON, seed, 8)
    for q in (.30, .86): c = A([0, y0, z0]) * (1 - q) + A([0, y1, z1]) * q + A([0, .030, -.014]); beam(b, c + X * -1.90, c + X * 1.90, .050, .034, GIRON, key_seed(seed, "x", q), up=d, **KG); [rod(b, c + X * x, (x, .06, c[2] - .02), .013, GIRON, seed, 9) for x in (-1.86, 0, 1.86)]
    for x in (-2.2, 0, 2.2): lathe(b, [(0, 0), (.055, 0), (.055, .012), (.030, .03), (.024, .06), (.022, .84), (0, .84)], (x, .22, top + .125), Z, 16, GIRON, seed, closed=False); [lathe(b, [(0, -.044), (.026, -.038), (.044, -.014), (.044, .014), (.026, .038), (0, .044)], (x, .22, top + .125 + z), Z, 16, GIRON, seed, closed=False) for z in (.44, .86)]
    for z in (.44, .86): tube(b, [(-2.42, .22, top + .125 + z), (2.42, .22, top + .125 + z)], .023, GIRON, 12, seed)
    weather(b, .3, .45, .3, seed); b.paint(lambda V, C: C + np.stack([.6 * sstep(.7, .1, V[:, 2]), .4 * sstep(.9, .2, V[:, 2]), .3 * sstep(.6, .0, V[:, 2]), 0 * V[:, 0]], 1)); wh = lambda s: [tuple(v) for v in (A([(x, y, z) for y in (0, .42) for x, z in ((0, -.1), (1.75, -.1), (1.75, top - 1.0), (0, top + .1))]) * [s, 1, 1]) @ rot("z", -s * a).T + [s * (hx - .1), 0, 0]]
    return res(b, [box_hull(-hx, hx, 0, D, 1.34, top + .12), box_hull(-.26, .26, 0, D, -.1, 1.34)] + [box_hull(*sorted((s * hx, s * 1.70)), 0, D, -.1, 1.34) for s in (-1, 1)] + [box_hull(-hx, hx, -1.62, D, -.2, 0), [(x, y, z) for x in (-1.9, 1.9) for y, z in ((y0, 0), (y1, z1), (y0 + .1, 0), (y1 + .1, z1))], box_hull(-2.45, 2.45, .19, .25, top + .1, top + 1.)] + [wh(s) for s in (-1, 1)], connections=[("downstream", (0, D, 0), (0, 1, 0)), ("water", (0, -1.0, .30), (0, 0, 1)), ("road", (0, 1.2, top), (0, 0, 1))], pivot="middle of the head wall on its front face (y = 0), z = 0 at the channel bed; water comes from -Y", view=dict(WV, az=-112, eye=1.9, fill=.84, ground_z=-.02), close=dict(at=(-.6, -.3, .8), dist=2.6, az=-125, pitch=14),
        notes="Head of a double culvert under a service road: two round arches of 1.44 m, round nose on the middle pier, leaning debris rack, wing walls and a pipe railing. The barrels are 2.4 m deep and open at the back: a second piece turned by 180 degrees makes a full crossing under a 4.8 m road (road surface at z = 2.02).")
def _mirror(w):
    """The same part with x turned to -x (faces turned back, each material with its own vertices)."""
    q = PBuf(); V_, F_, U_, C_, M_ = w.arrays()
    for m in np.unique(M_):
        f, u = F_[M_ == m], U_[M_ == m]; t = f[:, 3] < 0; i, k = np.unique(np.where(f < 0, f[:, 2:3], f), return_inverse=True); k = k.reshape(f.shape); r = np.arange(len(k))[:, None]; o = np.where(t[:, None], [2, 1, 0, 3], [3, 2, 1, 0]); k = k[r, o]; k[t, 3] = -1
        q.add(V_[i] * [-1, 1, 1], k, u[r, o], C_[i], w.mats[m])
    return q

# ------------------------------------------------------------------ 1117 pipe bridge
YP, ZP, RP = 1.90, -.42, .30; SP = 24.; ACB = (5.45 - 1.32) / 12.8 ** 2
cz_ = lambda x: 1.32 + ACB * (np.asarray(x, float) - SP / 2) ** 2; cy_ = lambda x: 1.24 + .33 * ((np.asarray(x, float) - SP / 2) / 12.8) ** 2
def wire_rope(b, P, r, seed, lay=.55, lobes=7, mat=IRON):
    """Thick laid cable as one mesh: a tube whose section has seven strands that turn along the way."""
    P = A(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; T_ = nrm_rows(np.gradient(P, axis=0, edge_order=2)); N_ = nrm_rows(np.cross(T_, Y)); B_ = np.cross(T_, N_); m = lobes * 3; th = np.arange(m + 1) * 2 * math.pi / m; rr = r * (1 - .16 * np.tile([0, 0, 1], lobes + 1)[:m + 1]); a = th[None] + s[:, None] * 2 * math.pi / lay; G = P[:, None] + (N_[:, None] * np.cos(a)[..., None] + B_[:, None] * np.sin(a)[..., None]) * rr[None, :, None]
    n = len(P); I = np.arange(n * (m + 1)).reshape(n, m + 1); F_ = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); uv = np.stack([np.broadcast_to(th[None] * r, a.shape), np.broadcast_to(s[:, None], a.shape)], -1).reshape(-1, 2) / TILE_M[mat]; V_ = G.reshape(-1, 3); c = G[0].mean(0) * .5 + G[1].mean(0) * .5; f = V_[F_[0]]
    if np.cross(f[1] - f[0], f[2] - f[0]) @ (f.mean(0) - c) < 0: F_ = F_[:, ::-1]
    b.add(V_, F_, uv[F_], np.tile([.05, 0, .5, .4], (len(V_), 1)), mat)
def _cable(b, x0, x1, s, seed, dx=0.): x = np.linspace(x0, x1, max(6, int((x1 - x0) / .10) + 1)); wire_rope(b, np.stack([x + dx, s * cy_(x), cz_(x)], 1), .046, seed)
def _pipespan(b, x0, x1, seed, rings=()): lathe(b, [(RP, q) for q in np.r_[np.arange(x0, x1 - .3, .8), x1]], (0, YP, ZP), X, 36, MAIN, seed, closed=False, grime=.45); [pring(b, (q, YP, ZP), X, RP, seed + 1) for q in rings]
@lean(.85)
def pipe_span(seed, k=0):
    b = PBuf(); L = 8.; X0 = k * L; g = np.random.default_rng(key_seed(seed, "g")); n = 40; w = L / n
    for i in range(n): x = (i + .5) * w; q = np.random.default_rng(key_seed(seed, "b", i)); beam(b, (x, -1.13 + q.uniform(-.02, .02), -.025 + q.uniform(-.002, .002)), (x, 1.13 + q.uniform(-.02, .02), -.025), w - .010, .050, TIMBER, key_seed(seed, "b", i), up=Z, r=.006, step=.18, amp=.003, chips=.006, grime=.55); nails(b, [(x, y, .001) for y in (-.92, 0, .92)], seed=i)
    [beam(b, (.002, y, -.125), (L - .002, y, -.125), .10, .15, TIMBER, key_seed(seed, "j", y), up=Z, r=.006, step=.30, amp=.002, grime=.65) for y in (-.92, 0, .92)]
    for i, x in enumerate((1., 3., 5., 7.)):
        ibar(b, [(x, y, -.30) for y in np.linspace(-1.48, 2.32, 7)], X, .20, .12, key_seed(seed, "x", i), .010, .012, GIRON, .24, .008)
        for s in (-1, 1):
            X_ = X0 + x; top = A([x, s * float(cy_(X_)), float(cz_(X_))]); rod(b, (x, s * 1.30, -.42), top, .012, IRON, key_seed(seed, "h", i, s), 9); lathe(b, [(0, -.03), (.028, -.03), (.028, 0), (0, 0)], (x, s * 1.30, -.405), Z, 6, IRON, seed, closed=False); d = unit([1, 0, 2 * ACB * (X_ - SP / 2)]); lathe(b, [(.040, -.085), (.066, -.085), (.066, .085), (.040, .085)], top, d, 18, GIRON, key_seed(seed, "cl", i, s), closed=True, grime=.6); u = np.cross(d, Y); beam(b, top - Z * .055, top - Z * .15, .030, .050, GIRON, seed + 3, up=X, **KG); [bolt(b, top + d * e + u * .064 * (1 if u[2] > 0 else -1), u if u[2] > 0 else -u, .011, 1) for e in (-.05, .05)]
            beam(b, (x, s * 1.08, -.20), (x, s * 1.08, 1.02), .050, .050, GIRON, key_seed(seed, "p", i, s), up=X, **KG); beam(b, (x, s * 1.44, -.24), (x, s * 1.09, .36), .034, .030, GIRON, key_seed(seed, "k", i, s), up=X, **KG)
        t = np.linspace(-.35, math.pi + .35, 19); flat(b, np.stack([0 * t + x + .10, YP + (RP + .006) * np.cos(t), ZP + (RP + .006) * np.sin(t)], 1), .060, .010, key_seed(seed, "st", i), X, IRON, 19); beam(b, (x + .10, YP - RP - .055, -.45), (x + .10, YP - RP - .055, -.33), .06, .05, GIRON, seed, up=X, **KG)
        cr = np.linspace(math.pi, 2 * math.pi, 13); sweep(b, np.stack([0 * cr + x + .10, YP + (RP + .035) * np.cos(cr), ZP + (RP + .035) * np.sin(cr)], 1), X, np.stack([0 * cr, np.cos(cr), np.sin(cr)], 1), .080, .055, GIRON, key_seed(seed, "cr", i), 8, 6., .5)
    for s in (-1, 1):
        beam(b, (.002, s * 1.08, 1.05), (L - .002, s * 1.08, 1.05), .115, .060, TIMBER, key_seed(seed, "r", s), up=Z, r=.009, step=.25, amp=.003, chips=.006, grime=.5); [tube(b, [(0, s * 1.08, z), (L, s * 1.08, z)], .0065, IRON, 7, seed, caps=False, grime=.6) for z in (.18, .39, .60, .81)]
        _cable(b, X0, X0 + L, s, key_seed(seed, "c", s), -X0)
    _pipespan(b, 0, L, key_seed(seed, "pp"), (2., 4., 6.)); pflange(b, (.0, YP, ZP), -X, RP, RP + .11, seed, .042, 14); pflange(b, (L, YP, ZP), X, RP, RP + .11, seed + 1, .042, 14)
    for q, y in enumerate((1.30, 1.38)): tube(b, [(x, y + .05, -.165) for x in np.linspace(0, L, 6)], .021, COPPER, 10, key_seed(seed, "cu", q), caps=False, grime=.45)
    weather(b, .2, .2, .25, seed); return res(b, [box_hull(0, L, -1.13, 1.13, -.42, 0), box_hull(0, L, YP - RP, YP + RP, ZP - RP, ZP + RP)] + [box_hull(0, L, *sorted((s * 1.03, s * 1.14)), 0, 1.09) for s in (-1, 1)], module=(8, 0, 0), connections=run_con(L, 0., ("pipe start", (0, YP, ZP), (-1, 0, 0)), ("pipe end", (L, YP, ZP), (1, 0, 0))), pivot="start of the piece on the centre line, z = 0 at the deck", view=dict(WV, az=-140, eye=2.3, fill=.72, ground_z=-1.6, ground=False), close=dict(at=(2., 1.2, .3), dist=3.0, az=46, pitch=14), notes=f"Part {k + 1} of 3 of the 24 m span of the pipe bridge: 2.1 m wide timber deck on green iron beams, hung every 2 m from two thick laid cables, water main of 0.60 m along the +Y side. The cable height belongs to this place in the span, so keep the order 1, 2, 3. Static mesh; it does not swing.")
def _pylon(b, s, seed):
    """Stone pylon of single courses with a slight batter; solid core behind the joints."""
    zb, zt = -1.4, 4.75; n = 13; e = np.linspace(zb, zt, n + 1); cen = lambda z: s * (1.86 - .22 * np.clip((z - .0) / zt, 0, 1)); wx = lambda z: 1.60 - .50 * np.clip(z / zt, 0, 1); wy = lambda z: 1.24 - .36 * np.clip(z / zt, 0, 1); q = PBuf()
    for i, (z0, z1) in enumerate(zip(e[:-1], e[1:])):
        z = (z0 + z1) / 2; big = .10 if z < .25 else 0
        for m in (-1, 1):
            sx, sy = (wx(z) + big, (wy(z) + big) / 2) if i % 2 else ((wx(z) + big) / 2, wy(z) + big); c = (.8 + (0 if i % 2 else m * sx / 2), cen(z) + (m * sy / 2 if i % 2 else 0), z); block(b, (sx - (.0 if i % 2 else .010), sy - (.010 if i % 2 else 0), z1 - z0 - .010), c, mat=LIME, seed=key_seed(seed, s, i, m), r=.024, step=.13, amp=.007, chips=.020, moss=.30, grime=.5, wet=.05)
        block(b, (wx(z) - .14, wy(z) - .14, z1 - z0 + .01), (.8, cen(z), z), mat=GRIT, seed=2, r=.004, step=.6, amp=0., grime=.9)
    return cen, wx, wy, zt
@lean(.85)
def pipe_tower(seed):
    b = PBuf(); L = 1.6
    for s in (-1, 1):
        cen, wx, wy, zt = _pylon(b, s, seed); yc = cen(zt); block(b, (1.32, 1.10, .13), (.8, yc, zt + .065), mat=LIME, seed=key_seed(seed, "cp", s), r=.022, step=.12, amp=.004, chips=.014, moss=.4); zi = zt + .13
        block(b, (.96, .74, .44), (.8, yc, zi + .22), mat=GIRON, seed=key_seed(seed, "ib", s), r=.006, step=.3, amp=.0006, grime=.6); [block(b, (1.06, .84, .05), (.8, yc, zi + z), mat=GIRON, seed=key_seed(seed, "ic", s, z), r=.008, step=.3, amp=.0006, grime=.6) for z in (.025, .415)]; [nails(b, [(.8 + x, yc + e * .372, zi + z) for x in np.linspace(-.42, .42, 8) for z in (.09, .35)], (0, e, 0), .011, seed, GIRON) for e in (-1, 1)]; [nails(b, [(.8 + e * .482, yc + y, zi + z) for y in np.linspace(-.30, .30, 6) for z in (.09, .35)], (e, 0, 0), .011, seed, GIRON) for e in (-1, 1)]
        ys = s * float(cy_(-.8)); t = np.linspace(-.72, .72, 13); zc = 5.45 - .05 - .62; [prism(b, ccw(np.vstack([[(.8 + .68 * math.sin(a), zi + .43 + max(0., .62 * math.cos(a) - .62 + (5.45 - zi - .43) + .02)) for a in t], [(1.24, zi + .43), (.36, zi + .43)]])), frame((0, ys + e * .075 - .014 + .028 * (e < 0) * 0, 0), (0, -1, 0)), .028, GIRON, 3, grime=.6) for e in (-1, 1)]
        zs = lambda x: 5.45 - .05 - np.maximum(0., np.abs(x - .8) - .30) * .66 + 0 * x; x = np.linspace(0, L, 25); q = np.abs(x - .8); zc_ = np.where(q < .001, 5.45, cz_(-(.8 - q))); zc_ = cz_(q - .8) - .055 * np.exp(-(q / .25) ** 2); wire_rope(b, np.stack([x, s * cy_(q - .8), zc_], 1), .046, key_seed(seed, "ca", s)); [lathe(b, [(.040, -.06), (.070, -.06), (.070, .06), (.040, .06)], (.8 + e * .62, s * float(cy_(-.18)), float(cz_(-.18))), unit([1, 0, -e * .64]), 18, GIRON, seed, closed=True) for e in (-1, 1)]
    for z, h in ((3.95, .34),): ibar(b, [(.8, y, z) for y in np.linspace(-1.34, 1.34, 7)], X, h, .22, key_seed(seed, "cg"), .014, .018, GIRON, .18, .011)
    for s in (-1, 1): sweep(b, bez([(.8, s * 1.18, 2.75), (.8, s * 1.12, 3.30), (.8, s * .85, 3.68), (.8, s * .35, 3.78)], 14), X, nrm_rows(np.cross(X, np.gradient(bez([(.8, s * 1.18, 2.75), (.8, s * 1.12, 3.30), (.8, s * .85, 3.68), (.8, s * .35, 3.78)], 14), axis=0))), .09, .05, GIRON, key_seed(seed, "br", s), 8, 6., .5); block(b, (.34, .10, .34), (.8, s * 1.19, 2.72), mat=GIRON, seed=seed, r=.006, step=.2, amp=.0005)
    P = [(rect(a, c, y, y + .46), sid) for k, y in enumerate(np.arange(-1.38, 1.3, .46)) for a, c, _, _, sid in courses(L, [1.], .5, .85, key_seed(seed, "t", k), 0, 0, False)]; lay_slabs(b, P, z=0., thick=.07, moss=.3, chips=.01); prism(b, rect(.004, L - .004, -1.36, 1.36), ((0, 0, -.05), np.eye(3)), 1.34, GRIT, 4, grime=.9)
    for e, x in ((-1, 0.), (1, L)):                                                       # the main goes through the +Y pylon
        lathe(b, [(RP - .02, -.10), (RP + .16, -.10), (RP + .16, .0), (RP + .02, .0)], (x - e * .02, YP, ZP), X * e, 32, LIME, key_seed(seed, "co", e), closed=False, moss=.3, rfn=lambda th, r: r * (1 + .01 * np.sin(5 * th))); pflange(b, (x, YP, ZP), X * e, RP, RP + .11, key_seed(seed, "pf", e), .042, 14, .5)
    yo = -1.86; zl = 1.55; fr = lambda z: .8 - wx(z) / 2                                   # louvred opening, caged lamp and copper pipes on the street side of the -Y pylon
    beam(b, (fr(zl) - .012, yo + .30, zl - .60), (fr(zl) - .012, yo + .30, zl + .60), .05, .07, GREEN, seed + 1, up=X, **TM); beam(b, (fr(zl) - .012, yo - .16, zl - .60), (fr(zl) - .012, yo - .16, zl + .60), .05, .07, GREEN, seed + 2, up=X, **TM); [beam(b, (fr(zl) - .012, yo - .16, zl + z), (fr(zl) - .012, yo + .30, zl + z), .07, .05, GREEN, seed + 3, up=Z, **TM) for z in (-.60, .60)]
    for z in np.arange(-.53, .54, .075): beam(b, (fr(zl) - .010, yo - .14, zl + z), (fr(zl) - .010, yo + .28, zl + z), .060, .010, GREEN, key_seed(seed, "lv", z), up=unit([-.6, 0, .8]), r=.002, step=.3, amp=.0005, grime=.5)
    zc = 2.05; xc = fr(zc); lathe(b, [(0, -.02), (.105, -.02), (.105, .035), (.085, .050), (0, .050)], (xc, yo - .40, zc), -X, 24, GIRON, seed, closed=False); lathe(b, [(.072, .050), (.072, .11), (.058, .150), (.030, .172), (0, .178)], (xc, yo - .40, zc), -X, 22, GLOW, seed, closed=False); [loop(b, (xc - q, yo - .40, zc), r, .005, X, GIRON, seed, 22, 7) for q, r in ((.075, .082), (.125, .076))]; [tube(b, bez([A([xc - .05, yo - .40, zc]) + d * .084, A([xc - .12, yo - .40, zc]) + d * .086, A([xc - .17, yo - .40, zc]) + d * .055, A([xc - .190, yo - .40, zc]) + d * .0], 9), .005, GIRON, 7, seed) for d in (Y, -Y, Z, -Z)]
    for i, y in enumerate((yo + .42, yo + .49)): tube(b, [(fr(z) - .035, y, z) for z in np.linspace(-.2, 4.5, 14)], .021, COPPER, 10, key_seed(seed, "cu", i), grime=.45)
    for z in (.5, 1.7, 2.9, 4.1): beam(b, (fr(z) - .045, yo + .36, z), (fr(z) - .045, yo + .55, z), .035, .052, IRON, seed + 5, up=X, **FE)
    weather(b, .25, .35, .3, seed); ph = lambda s: [(x, y, z) for z, k in ((-1.4, 0.), (4.9, 4.75)) for x in (.8 - wx(k) / 2 - .05 * (k < 1), .8 + wx(k) / 2 + .05 * (k < 1)) for y in (cen_(s, k) - wy(k) / 2 - .05 * (k < 1), cen_(s, k) + wy(k) / 2 + .05 * (k < 1))]; cen_ = lambda s, z: s * (1.86 - .22 * z / 4.75)
    return res(b, [box_hull(0, L, -1.38, 1.38, -1.4, 0), box_hull(.69, .91, -1.4, 1.4, 3.76, 4.14)] + [ph(s) for s in (-1, 1)] + [box_hull(.3, 1.3, s * 1.64 - .42, s * 1.64 + .42, 4.75, 5.4) for s in (-1, 1)], module=(1.6, 0, 0), connections=run_con(L, 0., ("pipe start", (0, YP, ZP), (-1, 0, 0)), ("pipe end", (L, YP, ZP), (1, 0, 0)), ("light", (round(float(fr(2.05)) - .12, 3), yo - .40, 2.05), (-1, 0, 0))), pivot="land side of the tower on the centre line, z = 0 at the deck; the span starts at x = 1.6", view=dict(WV, az=-152, eye=1.9, fill=1.08, ground_z=-1.3), close=dict(at=(.1, -1.7, 1.9), dist=3.2, az=-160, pitch=4), notes="Tower of the pipe bridge: two stone pylons 4.9 m high with riveted iron heads and saddles for the cables, clear passage 2.4 x 3.7 m, louvred opening, caged lamp, copper pipes. The main goes through the +Y pylon. For the other bank use the piece as it is, its two ends are alike (the lamp side then looks to the river).")
@lean(.85)
def pipe_anchor(seed):
    b = PBuf(); L = 8.; zt, m = float(cz_(0.)), 2 * ACB * 12.; g = np.random.default_rng(seed)
    for s in (-1, 1):
        y0, y1 = s * float(cy_(0.)), s * 1.95; e = A([.95, y1, .62]); s0 = A([L, y0, zt]); d0 = unit([1, 0, m]); P = bez([s0, s0 - d0 * 1.2, e + (s0 - e) * .25, e], 60); wire_rope(b, P[::-1], .046, key_seed(seed, "c", s)); d = unit(P[-2] - P[-1])
        block(b, (1.70, 1.10, 1.25), (.75, y1, -.18), mat=LIME, seed=key_seed(seed, "a", s), r=.05, step=.12, amp=.012, chips=.025, moss=.45, wet=.1); block(b, (1.20, .80, .28), (.62, y1, .56), mat=LIME, seed=key_seed(seed, "b", s), r=.04, step=.12, amp=.010, chips=.02, moss=.5)
        lathe(b, [(0, -.42), (.060, -.42), (.060, -.14), (.082, -.10), (.082, .10), (.050, .14), (.046, .14)], e + d * .20, d, 18, GIRON, key_seed(seed, "sk", s), closed=False, grime=.65); q = PBuf(); beam(q, (-.28, 0, 0), (.28, 0, 0), .34, .024, GIRON, seed, up=Z, **KG); [bolt(q, (x, y, .012), (0, 0, 1), .020, 1) for x in (-.22, .22) for y in (-.12, .12)]; b.merge(q.xform(rot("y", math.pi / 2 - math.asin(d[2])), e - d * .10)); [lathe(b, [(.040, -.05), (.066, -.05), (.066, .05), (.040, .05)], P[i], unit(P[i - 1] - P[i + 1]), 18, GIRON, seed, closed=True) for i in (50, 53)]
    P = [(rect(a, c, y, y + .46), sid) for k, y in enumerate(np.arange(-1.15, 1.1, .46)) for a, c, _, _, sid in courses(L, [1.], .55, .95, key_seed(seed, "t", k), 0, 0, False)]; lay_slabs(b, P, z=0., thick=.07, moss=.35, chips=.01); prism(b, rect(.004, L - .004, -1.13, 1.13), ((0, 0, -.05), np.eye(3)), .30, GRIT, 4, grime=.9); _pipespan(b, .0, L, key_seed(seed, "pp"), (2., 4., 6.)); pflange(b, (0, YP, ZP), -X, RP, RP + .11, seed, .042, 14); pflange(b, (L, YP, ZP), X, RP, RP + .11, seed + 1, .042, 14)
    [block(b, (.34, .86, .34), (x, YP, ZP - RP - .10), mat=LIME, seed=key_seed(seed, "sd", x), **SK, moss=.4) for x in (3., 5.4)]
    for s in (-1, 1): [block(b, (c - a - .010, .24, .30), ((a + c) / 2, s * 1.27, -.03), mat=LIME, seed=sid, **SK, moss=.45) for a, c, _, _, sid in courses(L, [1.], .6, 1., key_seed(seed, "ed", s), 0, 0, False)]
    weather(b, .25, .4, .3, seed); return res(b, [box_hull(0, L, -1.39, 1.39, -.35, .0), box_hull(1.6, L, YP - RP, YP + RP, ZP - RP, ZP + RP)] + [box_hull(-.1, 1.6, s * 1.95 - .55, s * 1.95 + .55, -.8, .70) for s in (-1, 1)] + [bar_hull((1., s * 1.95, .7), (L, s * float(cy_(0.)), zt), .1, .1) for s in (-1, 1)], module=(8, 0, 0), connections=run_con(L, 0., ("pipe start", (0, YP, ZP), (-1, 0, 0)), ("pipe end", (L, YP, ZP), (1, 0, 0))), pivot="land end of the approach on the centre line, z = 0 at the path; the tower follows at x = 8.0", view=dict(WV, az=-128, eye=2.6, fill=.78, ground_z=-.55), close=dict(at=(.9, -1.95, .7), dist=2.6, az=-135, pitch=10), notes="Approach of the pipe bridge with the back stays: paved path 8 m long, two anchor stones with iron sockets, the main on stone saddles beside the path. Turn it by 180 degrees for the other bank only if the pipe may end there: turned, the pipe lies on the other side.")

# ------------------------------------------------------------------ 1118 covered cart bridge
HY, ZE, ZR = 1.78, 3.30, 4.62
def _seamroof(b, x0, x1, seed, over=.42):
    sl = (ZR - ZE) / HY; hy = HY + over; ln = math.hypot(hy, sl * hy)
    for s in (-1, 1):
        G = A([[(x, s * q * hy, ZR + .07 - sl * q * hy) for q in np.linspace(0, 1, 6)] for x in np.linspace(x0, x1, 7)]); nn = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); slab_grid(b, G if nn[2] > 0 else G[:, ::-1], .014, GIRON, key_seed(seed, "rf", s), grime=.6)
        for x in np.arange(x0 + .25, x1, .50): beam(b, (x, s * .03, ZR + .092), (x, s * hy, ZR + .092 - sl * hy), .030, .040, GIRON, key_seed(seed, "sm", s, x), up=(0, s * sl, 1), **KG)
        for q in (.30, .68, 1.06): beam(b, (x0 + .003, s * q * HY, ZR - sl * q * HY - .005), (x1 - .003, s * q * HY, ZR - sl * q * HY - .005), .09, .09, TIMBER, key_seed(seed, "pu", s, q), up=(0, s * sl, 1), **TM)
        sweep(b, [(x, s * (hy + .035), ZR - sl * hy + .03) for x in np.linspace(x0, x1, 7)], Y, Z, .10, .07, GIRON, key_seed(seed, "gt", s), 8, 6., .6)
    lathe(b, [(.055, x0), (.055, x1)], (0, 0, ZR + .085), X, 16, GIRON, seed, closed=False, grime=.6)
def _truss(b, x0, x1, seed, step=.75):
    """Lattice side walls: two layers of crossing planks between chords, pegs at the crossings."""
    zb, zt, tn = .10, 3.05, math.tan(math.radians(58)); ux = (zt - zb) / tn
    for s in (-1, 1):
        for d in (-1, 1):
            for k in np.arange(math.floor((x0 - ux) / step), math.ceil((x1 + ux) / step) + 1):
                a = A([k * step, zb]); e = A([k * step + d * ux, zt]); t0, t1 = 0., 1.; lo, hi = sorted(((x0 + .004 - a[0]) / (e[0] - a[0]), (x1 - .004 - a[0]) / (e[0] - a[0]))); t0, t1 = max(t0, lo), min(t1, hi)
                if t1 - t0 < .08: continue
                p, q = a + (e - a) * t0, a + (e - a) * t1; y = s * (HY + d * s * .030); beam(b, (p[0], y, p[1]), (q[0], y, q[1]), .21, .050, TIMBER, key_seed(seed, "lt", s, d, int(k)), up=Y, r=.006, step=.30, amp=.003, chips=.006, grime=.55)
        P = [(x, z) for i in range(-8, 40) for z in np.linspace(zb, zt, 9) for x in (i * step / 2,) if x0 + .1 < x < x1 - .1 and abs(((x - (z - zb) / tn) / step) - round((x - (z - zb) / tn) / step)) < .06 and abs(((x + (z - zb) / tn) / step) - round((x + (z - zb) / tn) / step)) < .06]
        [rod(b, (x, s * HY - .075, z), (x, s * HY + .075, z), .020, OILED, seed, 8) for x, z in P]
        for z, h in ((.14, .26), (3.02, .24)): [beam(b, (x0 + .002, s * HY + e * .092, z), (x1 - .002, s * HY + e * .092, z), .066, h, TIMBER, key_seed(seed, "ch", s, z, e), up=Z, **TM) for e in (-1, 1)]; nails(b, [(x, s * (HY + .126), z + e) for x in np.arange(x0 + .19, x1, .375) for e in (-.06, .06)], (0, s, 0), .014, seed)
def _cartdeck(b, x0, x1, seed):
    n = int(round((x1 - x0) / .20)); w = (x1 - x0) / n; g = np.random.default_rng(seed)
    for i in range(n): x = x0 + (i + .5) * w; beam(b, (x, -1.66 + g.uniform(-.01, .01), -.070 + g.uniform(-.002, .002)), (x, 1.66, -.070), w - .009, .060, TIMBER, key_seed(seed, i), up=Z, r=.007, step=.22, amp=.003, chips=.006, grime=.6)
    for s in (-1, 1): [beam(b, (x0 + .002, s * (.74 + e * .13), -.020), (x1 - .002, s * (.74 + e * .13), -.020), .245, .040, OILED, key_seed(seed, "t", s, e), up=Z, r=.006, step=.25, amp=.002, grime=.6) for e in (-1, 1)]; beam(b, (x0 + .002, s * 1.56, .05), (x1 - .002, s * 1.56, .05), .15, .18, TIMBER, key_seed(seed, "k", s), up=Z, **TM); beam(b, (x0 + .002, s * .80, -.26), (x1 - .002, s * .80, -.26), .20, .32, TIMBER, key_seed(seed, "g", s), up=Z, **TM)
def _cartframe(b, x, seed):
    beam(b, (x, -HY - .20, 3.21), (x, HY + .20, 3.21), .15, .18, TIMBER, key_seed(seed, "t", x), up=Z, **TM); beam(b, (x, -HY - .16, -.50), (x, HY + .16, -.50), .16, .18, TIMBER, key_seed(seed, "b", x), up=Z, **TM); sl = (ZR - ZE) / HY
    for s in (-1, 1): beam(b, (x, s * (HY + .38), ZE - sl * .38 - .06), (x, 0, ZR - .06), .09, .11, TIMBER, key_seed(seed, "r", x, s), up=X, **TM); brace(b, [(x, s * (HY - .12), 2.42), (x, s * (HY - .24), 2.76), (x, s * (HY - .50), 3.00), (x, s * (HY - .86), 3.12)], .09, .10, TIMBER, key_seed(seed, "k", x, s), 8, 6., .5)
    beam(b, (x, 0, 3.30), (x, 0, ZR - .10), .10, .10, TIMBER, key_seed(seed, "kp", x), up=X, **TM)
CH = lambda x0, x1: [box_hull(x0, x1, -1.70, 1.70, -.42, 0)] + [box_hull(x0, x1, *sorted((s * 1.66, s * 1.92)), 0, 3.15) for s in (-1, 1)] + [[(x, y, z) for x in (x0, x1) for y, z in ((0, ZR + .15), (0, ZR - .1), (s * 2.24, ZE - .33), (s * 2.24, ZE - .15))] for s in (-1, 1)]
@lean(.75)
def cart_bay(seed):
    b = PBuf(); L = 3.; _cartdeck(b, 0, L, seed); _truss(b, 0, L, seed); [_cartframe(b, x, seed) for x in (.75, 2.25)]; _seamroof(b, 0, L, seed); weather(b, .25, .35, .3, seed)
    return res(b, CH(0, L), module=(3, 0, 0), tiles=("x",), clips=tile_clips(0, L, cap=True), connections=run_con(L), pivot="start of the bay on the centre line, z = 0 at the deck", view=dict(WV, az=-132, eye=2.1, fill=1.06, ground_z=-.75), close=dict(at=(1., -1.7, 1.7), dist=3.2, az=-128, pitch=2), notes="Repeating 3 m bay of the covered cart bridge: lattice side walls 3 m high, wheel planks 1.48 m apart, kerb beams, green iron roof with standing seams. Clear width 2.97 m between the kerb beams, headroom 3.1 m.")
@lean(.75)
def cart_portal(seed):
    b = PBuf(); W_ = 6.4; T = .80; X1 = 2.45; hx = W_ / 2; ar = [(hx, 1.75, 1.62, 1.62, 1.75, .40)]; hs = [.34, .33, .32, .33, .31, .32, .30, .30, .29, .30, .28, .28, .27, .27, .26, .26, .26, .26]; bot = -.60; sl = (ZR - ZE) / HY; topf = lambda x: float(min(3.55, 99) if abs(x - hx) > 2.25 else ZR + .52 - sl * abs(x - hx)); q = PBuf(); n_ = unit([sl, 1.])
    def gab(p, us):
        c = poly_centroid(p); x = us * c[0]
        if abs(x - hx) > 2.25: return clip_poly(p, (0, 1), 3.55)
        k = us if x > hx else -us; m = unit([k * sl, 1.]); return clip_poly(p, m, float(m @ A([us * hx, ZR + .50])))
    for s, y in ((-1, 0.), (1, T)): q_ = PBuf(); arched_face(q_, y if s > 0 else 0., s, W_, ar, hs, bot, 9., key_seed(seed, "f", s), .42, .80, .22, extra=gab, moss=.3); q.merge(q_)
    core_fill(q, W_, ar, bot, 3.4, .10, T - .10, 5, lambda x: topf(x) - .05); soffit(q, hx, 1.75, 1.62, math.pi / 2, .30, T - .30, key_seed(seed, "s"), ring=.24, w=.42, moss=.15); jambs(q, ar, bot, .10, T - .10, hs[:8], key_seed(seed, "j"), moss=.2)
    for s in (-1, 1):
        wall_face(q, frame((hx + s * hx, 0, 0), (s, 0, 0)), courses(T - .08, hs, .40, .52, key_seed(seed, "e", s), 0, bot, False, .04 if s > 0 else -T + .04), depth=.18, moss=.35, clip=lambda p: clip_poly(p, (0, 1), 3.55)); a, c = A([hx + s * 2.38, ZR + .55 - sl * 2.38]), A([hx + s * .02, ZR + .55]); m = 4
        for i in range(m): p0, p1 = a + (c - a) * i / m, a + (c - a) * (i + 1) / m; e = unit(p1 - p0) * .005; beam(q, (p0[0] + e[0], T / 2, p0[1] + e[1]), (p1[0] - e[0], T / 2, p1[1] - e[1]), T + .16, .14, LIME, key_seed(seed, "gc", s, i), up=(s * sl, 0, 1), r=.022, step=.11, amp=.005, chips=.014, moss=.5)
        block(q, (1.12, T + .18, .15), (hx + s * (hx - .50), T / 2, 3.62), mat=LIME, seed=key_seed(seed, "sh", s), **SK, moss=.5); lathe(q, [(0, 0), (.20, 0), (.19, .03), (.11, .06), (.10, .09), (.15, .16), (.17, .24), (.15, .32), (.08, .38), (0, .40)], (hx + s * (hx - .42), T / 2, 3.69), Z, 20, LIME, key_seed(seed, "bl", s), closed=False, moss=.4)
        lathe(q, [(0, -.25), (.21, -.25), (.21, .04), (.18, .30), (.145, .62), (.10, .74), (.04, .78), (0, .78)], (hx + s * 1.80, -.20, 0), Z, 18, LIME, key_seed(seed, "gs", s), closed=False, moss=.3, rfn=lambda th, r: r * (1 + .03 * np.sin(3 * th)))
    b.merge(q.xform(rot("z", -math.pi / 2), (0, hx, 0))); block(b, (T + .5, 3.4, .5), (T / 2 - .12, 0, -.255), mat=LIME, seed=key_seed(seed, "th"), r=.02, step=.16, amp=.005, chips=.012, moss=.2, wet=.1)
    x = -.02; br = bez([(x, 0, 4.36), (x - .16, 0, 4.44), (x - .42, 0, 4.42), (x - .58, 0, 4.30)], 14); tube(b, br, .016, GIRON, 10, seed); curl(b, [(x, 0, 3.98), (x - .20, 0, 4.05), (x - .34, 0, 4.24), (x - .36, 0, 4.42)], .010, seed, GIRON, 14, .9); beam(b, (x - .002, 0, 3.92), (x - .002, 0, 4.48), .07, .014, GIRON, seed, up=X, **FE); loop(b, (x - .58, 0, 4.275), .022, .006, Y, IRON, seed, 16, 7); hexlamp(b, (x - .58, 0, 3.76), .13, .34, key_seed(seed, "lamp"), 6, COPPER, GIRON)
    _cartdeck(b, T + .02, X1, seed); _truss(b, T + .02, X1, seed); _cartframe(b, 1.62, seed); _seamroof(b, T - .02, X1, seed); weather(b, .25, .4, .3, seed); H = [box_hull(-.37, T + .02, -1.70, 1.70, -.6, -.004)] + CH(T, X1) + [box_hull(0, T, *sorted((s * 1.62, s * hx)), -.6, 3.6) for s in (-1, 1)]; t = np.linspace(0, math.pi, 7)
    H += [[(x, r * math.cos(a) if r < 2 else np.clip(9 * math.cos(a), -1.62, 1.62), 1.75 + (r * math.sin(a) if r < 2 else 1.85)) for x in (0, T) for r in (1.62, 9.) for a in (p, q)] for p, q in zip(t[:-1], t[1:])] + [[(x, y, z) for x in (0, T) for y, z in ((-2.3, 3.6), (2.3, 3.6), (0, ZR + .6))]] + [disc_hull(.2, 0, .78, 8, (-.20, s * 1.80)) for s in (-1, 1)]
    return res(b, H, connections=run_con(X1, 0., ("light", (x - .58, 0, 3.93), (0, 0, -1))), pivot="outer face of the stone gate on the centre line, z = 0 at the deck; the bridge goes on along +X", view=dict(WV, az=-150, eye=2.0, fill=.96, ground_z=-.55), close=dict(at=(0, .9, 2.9), dist=4.0, az=-160, pitch=-2), notes="Gate of the covered cart bridge: stone gable with a round arch 3.24 m wide and 3.37 m high, guard stones, hanging lantern, and the first 1.65 m of the timber bridge. Follow with LatticeBay_3m and close with a second gate turned by 180 degrees.")
