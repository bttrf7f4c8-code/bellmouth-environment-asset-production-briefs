"""Hand-built wall and corner modules in a 2 m (narrow) and an 8 m (wide) version. Same grid as the 4 m panels of Batch_005: widths are 2, 4 and 8 m, storeys 3 m."""
from town_parts import *

BACK = lambda L, t: (np.array([L, t, 0]), FR[1] @ np.diag([-1, 1, -1.]))
K_ = dict(r=.007, jit=.003, grime=.45); J_ = dict(r=.007, grime=.45)
def mir(L, holes): return [(L - c, L - a, d, e) for a, c, d, e in holes]
def shave(p, rects):
    """Cuts a stone back to the nearest edge of each rectangle (dressed jambs, lintel, sill)."""
    for a, c, d, e in rects:
        if p is None: return None
        lo, hi = p.min(0), p.max(0)
        if hi[0] <= a or lo[0] >= c or hi[1] <= d or lo[1] >= e: continue
        q = [clip_poly(p, n, k) for n, k in (((1, 0), a), ((-1, 0), -c), ((0, 1), d), ((0, -1), -e))]; q = [x for x in q if x is not None and len(x) > 2]; p = max(q, key=poly_area) if q else None
    return p
def core_boxes(ctx, L, z0, z1, holes, w0, w1, mat=PLASTER, over=-.002):
    """Solid wall core with rectangular openings, as boxes side by side."""
    holes = [(a - .004, c + .004, d - .004, e + .004) for a, c, d, e in holes]; xs = sorted({0., L, *[h[i] for h in holes for i in (0, 1)]})      # a hair behind the reveals, never in the same plane
    for a, c in zip(xs[:-1], xs[1:]):
        z = z0
        for h in sorted((h for h in holes if h[0] < (a + c) / 2 < h[1]), key=lambda h: h[2]):
            if h[2] > z + .001: slab_(ctx, a, c, z, h[2], w0, w1, mat, L, over)
            z = h[3]
        if z < z1 - .001: slab_(ctx, a, c, z, z1, w0, w1, mat, L, over)
def slab_(ctx, a, c, z0, z1, w0, w1, mat, L, over): bx(ctx.b, FR, a - (over if a == 0 else 0), c + (over if c == L else 0), z0, z1, w0, w1, mat, 7, r=0, grime=.62, uv_off=(0, 0), shade=.5)
def jambs(ctx, x0, x1, z0, z1, proud=.030, h=.32, qa=.30, qb=.19, moss=.2):
    n = max(1, int(round((z1 - z0) / h))); r = np.random.default_rng(ctx.sd("jm")); e = np.linspace(z0, z1, n + 1)
    for side in (0, 1):
        for k in range(n): q = (qa if (k + side) % 2 else qb) * r.uniform(.94, 1.06); a, c = (x0 - q, x0 + .012) if side == 0 else (x1 - .012, x1 + q); bx(ctx.b, FR, a, c, e[k] + .004, e[k + 1] - .004, -.17, proud * r.uniform(.75, 1.2), LIME, ctx.sd("j"), hewn=True, r=.013, amp=.004, chips=.010, moss=moss if k == 0 and z0 < .1 else 0, grime=.45)
def arc(c, z0, half, rise): Rr = (half * half + rise * rise) / (2 * rise); return np.array([c, z0 + rise - Rr]), Rr, math.asin(min(1., half / Rr))      # centre, radius, half angle of a segmental arch
def cut_ring(p, c, ri, ro, a0, gap):
    """Cuts a stone back from an arch ring: outside it to the tangent, beyond its feet to the skewback; stones under the ring are dropped."""
    d = p.mean(0) - c; u = np.hypot(*d); a = math.atan2(d[0], d[1]); D = np.hypot(*(p - c).T)
    if D.min() >= ro + gap or D.max() <= ri or d[1] < ri * math.cos(a0) - .0 and abs(a) <= a0: return p
    if abs(a) <= a0:
        if u <= ro - .02: return None
        n = d / u; return clip_poly(p, -n, -(n @ c + ro + gap))
    n = np.array([math.copysign(math.cos(a0), a), -math.sin(a0)]); return clip_poly(p, -n, -(n @ c + gap)) if ((p - c) @ n).min() < gap else p
RING = .23
def rubble_face(ctx, L, H, rects, seed, rings=(), lo=.26, hi=.62):
    """Stone-by-stone walling around dressed openings (RING = depth of the relieving arch). rings = (centre, outer radius, half angle) of relieving arches."""
    hs = split_len(H, .17, .31, np.random.default_rng(key_seed(seed, "h")))
    for p, sid in rubble_course(L, hs, lo, hi, seed):
        r = np.random.default_rng(sid); p = shave(p, rects)
        for (c, ro, a0) in rings:
            if p is None: break
            p = cut_ring(p, c, ro - RING, ro, a0, .010)
        q = None if p is None or poly_area(p) < .004 else inset_poly(p, r.uniform(.006, .013)); big = r.random() < .12
        if q is not None and poly_area(q) > .004 and np.ptp(q, 0).min() > .06: stone(ctx.b, q, FR, r.uniform(-.012, .012) + (.016 if big else 0), .15, LIME, sid, .055, rr=r.uniform(.016, .032), dome=r.uniform(.006, .022), amp=.008, freq=9., tilt=.035, wob=.10, chips=.016, grime=.75, moss=.10 if r.random() < .3 else 0., wet=.05)
def wall_res(ctx, L, H=3., t=.30, tiles=True, caps=.05, clips=True, what="outer face", **k):
    ctx.hbox(0, L, 0, t, 0, H); ends(ctx.b, caps, x=((0, -1), (L, 1)), z=((H, 1),))
    return res(ctx, module=(L, 0, H), tiles=("x",) if tiles else (), pivot=f"start of the run (x = 0), {what} y = 0 facing -Y, z = 0 = floor level; body runs back to y = {t:.2f}", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))], **(dict(clips=tile_clips(x0=0., x1=L, cap=True)) if clips else {}), **k)

# ---------------------------------------------------------------- rough limestone
def limestone_slit(seed):
    ctx = Ctx(seed); b, L, H, t = ctx.b, 2., 3., .30; x0, x1, z0, z1 = .82, 1.18, 1.02, 2.12; o = dict(type="window", x0=x0, x1=x1, z0=z0, z1=z1, leaves=1, rows=3, cols=1); hole = (x0, x1, z0, z1)
    core_boxes(ctx, L, 0, H, [hole], -.285, -.022); rubble_face(ctx, L, H, [(x0 - .25, x1 + .25, z0 - .12, z1 + .27)], seed)
    n = 4; e = np.linspace(z0, z1, n + 1); r = np.random.default_rng(seed)
    for s in (0, 1):
        for k in range(n):                                                     # splayed jambs: the slit opens towards the street
            a, c = (x0 - .245, x0) if s == 0 else (x1, x1 + .245); q = rect(a, c, e[k], e[k + 1]); cut = r.uniform(.0, .07) if (k + s) % 2 else 0; q = q + np.array([[cut if s == 0 else 0, 0], [0 if s == 0 else -cut, 0], [0 if s == 0 else -cut, 0], [cut if s == 0 else 0, 0]]); stone(b, inset_poly(q, .004), FR, .030 * r.uniform(.8, 1.2), .22, LIME, ctx.sd("j"), .06, rr=.020, dome=.004, amp=.004, corner=.014, chips=.010, grime=.5)
    stone(b, rect(x0 - .24, x1 + .24, z1 + .004, z1 + .262), FR, .040, .24, LIME, ctx.sd("l"), .06, rr=.018, dome=.006, amp=.005, corner=.016, chips=.012, grime=.5)
    stone(b, rect(x0 - .22, x1 + .22, z0 - .112, z0 + .006), FR, .075, .26, LIME, ctx.sd("s"), .05, rr=.016, dome=.003, amp=.004, corner=.014, grime=.55, moss=.15)
    reveal(ctx, FR, o, t, LIME); window(ctx, FR, o, P_SAGE, .17); [tube(b, [(u, .05, z) for z in (z0 - .01, z1 + .01)], .010, IRON, 7, ctx.sd("bar"), grime=.7) for u in (1.0,)]; [tube(b, [(x0 - .02, .05, z), (x1 + .02, .05, z)], .008, IRON, 6, ctx.sd("bar"), grime=.7) for z in (1.38, 1.76)]
    surf(ctx, BACK(L, t), 0, L, 0, H, mir(L, [hole]), RUBBLE, .0, .5, weather(L, seed % 991))
    return wall_res(ctx, L, notes="Half-width panel, 2 m: two of them fill one 4 m bay, and it repeats every 2 m along +X. One barred slit window, 0.36 x 1.10 m, does not open. One stone per course bridges the joint. Joins 0001 and 1001 at both ends.", view=PV_WALL)

def limestone_wide(seed):
    ctx = Ctx(seed); b, L, H, t = ctx.b, 8., 3., .30; w = dict(type="window", x0=1.0, x1=3.4, z0=.80, z1=1.98); d = dict(x0=5.55, x1=6.85, z0=0., z1=2.12); hw = (w["x0"], w["x1"], w["z0"], w["z1"]); C, Rr, a0 = arc(2.2, 2.25, 1.46, .27); rw = RING; r = np.random.default_rng(seed)
    hd = (d["x0"], d["x1"], -.01, d["z1"]); core_boxes(ctx, L, 0, H, [hw, hd], -.285, -.022); bx(b, FR, d["x0"] - .02, d["x1"] + .02, -.001, d["z1"] + .02, -.284, -.088, PLASTER, 7, r=0, grime=.7, shade=.5); trims = [(w["x0"] - .27, w["x1"] + .27, w["z0"] - .12, w["z1"] + .27), (d["x0"] - .27, d["x1"] + .27, -.01, d["z1"] + .24), (d["x0"] - .44, d["x1"] + .44, d["z1"], d["z1"] + .24), (2.2 - 1.44, 2.2 + 1.44, 2.24, 2.52)] + [(*sorted((2.2 + s * (1.46 - .10), 2.2 + s * ((Rr + rw) * math.sin(a0) + .012))), 2.24, C[1] + (Rr + rw) * math.cos(a0) + .012) for s in (-1, 1)]
    rubble_face(ctx, L, H, trims, seed, [(C, Rr + rw, a0)])
    jambs(ctx, w["x0"], w["x1"], w["z0"], w["z1"], qa=.265, qb=.255); e = np.linspace(-a0, a0, 14)
    for k in range(13): q = np.array([C + q_ * np.array([math.sin(a), math.cos(a)]) for q_, a in ((Rr, e[k]), (Rr + rw * r.uniform(.9, 1.05), e[k]), (Rr + rw * r.uniform(.9, 1.05), e[k + 1]), (Rr, e[k + 1]))]); stone(b, inset_poly(q[::-1] if poly_area(q) < 0 else q, .006), FR, .018 + r.uniform(-.008, .008), .17, LIME, ctx.sd("ra"), .05, rr=.020, dome=.008, amp=.006, tilt=.02, chips=.012, grime=.6)
    for p, sid in rubble_course(3.0, [.13, .15], .16, .34, key_seed(seed, "tym")):                  # small stones between lintel and relieving arch
        p = p + (.70, 2.245)
        for a in np.linspace(-a0, a0, 11):
            if p is None: break
            n = np.array([math.sin(a), math.cos(a)]); p = clip_poly(p, n, n @ C + Rr - .010)
        p = None if p is None or poly_area(p) < .002 else inset_poly(p, .006)
        if p is not None and poly_area(p) > .0015: stone(b, p, FR, -.004, .12, LIME, sid, .05, rr=.016, dome=.008, amp=.005, tilt=.03, grime=.75)
    for a, c in ((.735, 2.2), (2.2, 3.665)): stone(b, rect(a + .003, c - .003, w["z1"] + .004, w["z1"] + .262), FR, .040, .25, LIME, ctx.sd("li"), .07, rr=.018, dome=.004, amp=.004, corner=.016, chips=.012, grime=.5)
    stone(b, rect(.80, 2.3, .685, .806), FR, .085, .27, LIME, ctx.sd("si"), .06, rr=.016, dome=.003, amp=.004, corner=.014, grime=.55, moss=.15); stone(b, rect(2.306, 3.6, .685, .806), FR, .085, .27, LIME, ctx.sd("si"), .06, rr=.016, dome=.003, amp=.004, corner=.014, grime=.55, moss=.15)
    lights = np.linspace(w["x0"], w["x1"], 4)
    for u in lights[1:-1]: bx(b, FR, u - .075, u + .075, w["z0"] - .002, w["z1"] + .006, -.24, -.045, LIME, ctx.sd("mu"), "v", hewn=True, r=.022, amp=.003, grime=.45)
    for i, (a, c) in enumerate(zip(lights[:-1], lights[1:])): window(ctx, FR, dict(type="window", x0=a + (.075 if i else 0), x1=c - (.075 if i < 2 else 0), z0=w["z0"], z1=w["z1"], leaves=1, cols=2, rows=3), P_SAGE, .15)
    reveal(ctx, FR, dict(w), t, LIME)
    jambs(ctx, d["x0"], d["x1"], 0, d["z1"], qa=.265, qb=.255, h=.30); fi = (FR[0] + np.array([0, .065, 0]), FR[1])                                                                       # walled-up doorway
    bx(b, FR, d["x0"] - .42, d["x1"] + .42, d["z1"] + .006, d["z1"] + .225, -.22, .020, TIMBER, ctx.sd("tl"), r=.014, jit=.006, grime=.75)
    for p, sid in rubble_course(1.5, split_len(d["z1"], .12, .21, r), .17, .40, key_seed(seed, "fill")):
        p = p + (d["x0"] - .1, 0); [p := clip_poly(p, n, k) for n, k in (((1, 0), d["x1"] + .01), ((-1, 0), -d["x0"] + .01)) if p is not None]; p = None if p is None or poly_area(p) < .002 else inset_poly(p, .008); q = np.random.default_rng(sid)
        if p is not None and poly_area(p) > .0015: stone(b, p, fi, q.uniform(-.012, .010), .10, LIME, sid, .05, rr=.020, dome=.012, amp=.007, tilt=.04, chips=.014, grime=.8, moss=.12 if q.random() < .3 else 0)
    surf(ctx, BACK(L, t), 0, L, 0, H, mir(L, [hw]), RUBBLE, .0, .5, weather(L, seed % 991))
    return wall_res(ctx, L, notes="Double-width panel, 8 m, repeats every 8 m along +X. Left bay: three-light window with stone mullions (does not open), a flat stone lintel relieved by a rough arch. Right bay: an old doorway, walled up, still under its timber lintel. The three kinds of head are the point of the panel, so do not run more than two in a row.", view=dict(az=-68, ground_z=0.))

# ---------------------------------------------------------------- lime plaster
def drip_plinth(ctx, L, zb, seed, n, hs, lo=.46, hi=.92):
    b = ctx.b; k0 = len(b.V); wall_face(b, FR, courses(L, hs, lo, hi, key_seed(seed, "p")), .14, .010, None, LIME, .004, .014, .005, .004, .012, .07, .22, .15)
    for i in range(k0, len(b.V)): b.V[i] = b.V[i] + (0, -.045, 0)
    for i in range(n): strut(b, (L * i / n, -.018, zb + .012), (L * (i + 1) / n, -.018, zb + .012), .115, .045, LIME, key_seed(seed, "drip", i % n), up=(0, -.38, 1), r=.007, grime=.5, moss=.18)
def plaster_niche(seed):
    ctx = Ctx(seed); b, L, H, t = ctx.b, 2., 3., .30; zb = .34; x0, x1, z0, z1, rise, dp = .74, 1.26, 1.22, 1.98, .26, .19; o = dict(type="niche", x0=x0, x1=x1, z0=z0, z1=z1, arch=rise); w0 = weather(L, seed % 991, 0, .30, .28, .30)
    def wf(P): C = np.array(w0(P)); d = np.abs(P[:, 0] - 1.) / (.10 + .22 * np.clip(P[:, 2] - z1 + .1, 0, 1)); C[:, 2] = np.clip(C[:, 2] + .75 * np.exp(-d * d) * sstep(z1 - .30, z1 + .05, P[:, 2]) * sstep(2.95, 2.1, P[:, 2]), 0, 1); return C       # soot of the lamp
    hole = (x0, x1, z0, z1); core_boxes(ctx, L, 0, H, [(x0, x1, z0, z1)], -.285, -.06); bx(b, FR, x0 - .01, x1 + .01, z0 - .01, z1 + .01, -.29, -dp - .004, PLASTER, 5, r=0, grime=.7); drip_plinth(ctx, L, zb, seed, 2, [zb], .55, .80)
    surf(ctx, FR, 0, L, zb, H, [hole], PLASTER, .010, .09, wf); reveal(ctx, FR, o, dp, PLASTER, wf); surf(ctx, (np.array([0, dp, 0]), FR[1]), x0, x1, z0, z1, [], PLASTER, .003, .1, wf)
    n = 9; h = (x1 - x0) / 2; e = np.linspace(-math.pi / 2, math.pi / 2, n + 1); c = np.array([1., z1 - rise])
    for k in range(n): q = np.array([c + q_ * np.array([math.sin(a), math.cos(a)]) for q_, a in ((h - .006, e[k]), (h + .115, e[k]), (h + .115, e[k + 1]), (h - .006, e[k + 1]))]); stone(b, inset_poly(q[::-1] if poly_area(q) < 0 else q, .003), FR, .026, .10, LIME, ctx.sd("ni"), .05, rr=.010, dome=.003, amp=.002, corner=.010, grime=.55)
    for s in (0, 1):
        for a, d in ((z0, z0 + .25), (z0 + .25, z1 - rise)): u = (x0 - .115, x0 + .006) if s == 0 else (x1 - .006, x1 + .115); bx(b, FR, *u, a + .002, d - .002, -.09, .026, LIME, ctx.sd("nj"), r=.009, jit=.002, grime=.5)
    bx(b, FR, x0 - .15, x1 + .15, z0 - .085, z0 + .006, -dp + .002, .13, LIME, ctx.sd("ns"), hewn=True, r=.014, amp=.003, grime=.6, moss=.12); [bx(b, FR, u - .045, u + .045, z0 - .23, z0 - .08, -.04, .095, LIME, ctx.sd("nc"), hewn=True, r=.022, grime=.5) for u in (x0 + .02, x1 - .02)]
    tube(b, [(1., .14, z1 - .03), (1., .10, z1 - .09), (1., .06, z1 - .10)], .008, IRON, 6, 3, grime=.7); tube(b, [(1. + .026 * math.cos(q), .06, z1 - .128 + .026 * math.sin(q)) for q in np.linspace(0, 6.283, 12, endpoint=False)], .006, IRON, 6, 4, closed=True, grime=.7)
    surf(ctx, BACK(L, t), 0, L, 0, H, [], PLASTER, .0, .5, weather(L, 77, 0, 0, 0, .2)); ctx.hbox(0, L, -.05, 0, 0, zb); ctx.hbox(x0 - .15, x1 + .15, -.13, 0, z0 - .2, z0)
    return wall_res(ctx, L, caps=.08, what="plaster face", notes="Half-width panel, 2 m, with a stone-framed lamp niche (0.52 x 0.76 m, 0.19 m deep) on two corbels. A ring for a hanging lamp is there, the lamp itself is not. The soot above it is vertex colour, so it can be masked out. Low plinth, 0.34 m: next to the 0.48 m plinth of 0002 it makes a step, which is fine at a house boundary. Street level only.", view=PV_WALL)

def plaster_wide(seed):
    ctx = Ctx(seed); b, L, H, t = ctx.b, 8., 3., .30; zb, dp = .48, .075; wf = weather(L, seed % 991, 0, .30, .28, .30); r = np.random.default_rng(seed); P = [dict(x0=.52, x1=3.48, z0=.86, z1=2.56, arch=.36), dict(x0=4.52, x1=7.48, z0=.86, z1=2.56, arch=.36)]; w = dict(type="window", x0=1.05, x1=2.95, z0=1.02, z1=2.16, arch=.24, leaves=3); hw = (w["x0"], w["x1"], w["z0"], w["z1"])
    core_boxes(ctx, L, 0, H, [hw], -.285, -.10); drip_plinth(ctx, L, zb, seed, 8, [.24, .24], .50, .92); holes = [(p["x0"], p["x1"], p["z0"], p["z1"]) for p in P]; fi = (FR[0] + np.array([0, dp, 0]), FR[1])
    surf(ctx, FR, 0, L, zb, H, holes, PLASTER, .008, .12, wf); [reveal(ctx, FR, dict(p, type="panel"), dp, PLASTER, wf) for p in P]
    patch = lambda X, Y: .006 * sstep(.0, .06, .40 - np.hypot((X - 6.55) / 1.1, (Y - 1.35) / .8) + .10 * fbm3(np.stack([X.ravel() * 3, Y.ravel() * 3, 0 * X.ravel()], 1), 5, 3).reshape(X.shape))
    surf(ctx, fi, *holes[0], [hw], PLASTER, .006, .12, wf); surf(ctx, fi, *holes[1], [], PLASTER, .008, .12, wf, 0., None, (0, 0), patch)
    surround(ctx, fi, w, "stone", proud=.024); window(ctx, fi, w, P_BLUE, .13); reveal(ctx, fi, w, t - dp, LIME)
    for u0, u1, sd in ((0, .24, 1), (3.76, 4.24, 2), (7.76, 8., 1)):                 # flat piers between the bays
        for k, (z0, z1, pr) in enumerate(((zb + .03, .74, .062), (.74, 2.62, .034), (2.62, 2.80, .060))): bx(b, FR, u0 + (.0 if u0 == 0 else -.03 if k != 1 else 0), u1 + (0 if u1 == L else .03 if k != 1 else 0), z0, z1 - .003, -.05, pr, LIME if k != 1 else PLASTER, key_seed(seed, "pi", k, sd), "v" if k == 1 else "u", hewn=k != 1, r=.010, grime=.45, **(dict(amp=.003) if k != 1 else {}), moss=.1 if k == 0 else 0)
    for i in range(8): bx(b, FR, i + .002, i + .998, 2.80, 2.93, -.06, .085, LIME, key_seed(seed, "co", i), hewn=True, r=.014, amp=.003, grime=.5, moss=.10)
    c = np.array([6., 1.62]); [strut(b, (c[0] - .24 * math.cos(a), dp - .018 - .006 * (a > 0), c[1] - .24 * math.sin(a)), (c[0] + .24 * math.cos(a), dp - .018 - .006 * (a > 0), c[1] + .24 * math.sin(a)), .055, .022, IRON, ctx.sd("tp"), up=(0, -1, 0), r=.004, grime=.7) for a in (.785, -.785)]; blob(b, (c[0], dp - .036, c[1]), (.04, .03, .04), IRON, ctx.sd("tn"), 2, amp=.05)
    surf(ctx, BACK(L, t), 0, L, 0, H, mir(L, [hw]), PLASTER, .0, .5, weather(L, 77, 0, 0, 0, .2)); ctx.hbox(0, L, -.05, 0, 0, zb)
    return wall_res(ctx, L, caps=.08, what="plaster face", notes="Double-width panel, 8 m, repeats every 8 m along +X. Two 3 m bays set back 75 mm under flat arches, with piers and a moulding above. The left bay holds a wide three-part window with an arched head (does not open), the right one is blind and carries a tie plate. Street level only (plinth).", view=dict(az=-68, ground_z=0.))

# ---------------------------------------------------------------- timber frame
def frame_base(ctx, L, H, t, holes, seed, head=.20):
    b = ctx.b; wf = weather(L, seed % 991, 0, .08, .06, .32, .5); surf(ctx, FR, 0, L, 0, H, holes, PLASTER, .008, .20, wf, -.036); surf(ctx, BACK(L, t), 0, L, 0, H, mir(L, holes), PLASTER, 0., .5, weather(L, 78, 0, 0, 0, .2))
    n = max(1, int(round(L / 4.)))
    for z0, z1, s in ((0, .22, 1), (H - head, H, 2)): [bx(b, FR, L * i / n, L * (i + 1) / n - (.004 if n > 1 else 0), z0, z1, -.16, .014, TIMBER, s + 10 * i, **J_) for i in range(n)]
    [bx(b, FR, a, c, .215, H - head + .005, -.16, 0, TIMBER, 3, "v", **J_) for a, c in ((0, .12), (L - .12, L))]
def brace(ctx, p0, p1, bow, w=.12, d=.066, th=.15):
    p0, p1 = np.array(p0, float), np.array(p1, float); s = np.linspace(0, 1, 9); v = p1 - p0; n = np.array([-v[1], v[0]]) / np.linalg.norm(v); q = np.outer(1 - s, p0) + np.outer(s, p1) + np.outer(np.sin(math.pi * s), n) * bow; sweep(ctx.b, np.c_[q, np.full(9, -d)] @ FR[1].T + FR[0], w, th, FR[1][:, 2], TIMBER, ctx.sd("brace")); [peg(ctx, FR, *q[i], -d + th / 2 - .004) for i in (1, 7)]
def frame_close(seed):
    ctx = Ctx(seed); b, L, H, t = ctx.b, 2., 3., .20; o = dict(type="window", x0=.70, x1=1.30, z0=1.30, z1=2.42, leaves=1, cols=2, rows=3); hole = (.70, 1.30, 1.30, 2.42); frame_base(ctx, L, H, t, [hole], seed); f0, f1 = -.16, 0.
    for u in (.64, 1.36): bx(b, FR, u - .06, u + .06, .21, H - .19, f0, f1, TIMBER, ctx.sd("po"), "v", **K_)
    for u in (.33, 1.67): bx(b, FR, u - .045, u + .045, .21, H - .19, f0, f1 - .006, TIMBER, ctx.sd("st"), "v", **K_)
    for a, c in ((.69, 1.31),): [bx(b, FR, a, c, z - .06, z + .06, f0, f1 + pr, TIMBER, ctx.sd("ra"), **K_) for z, pr in ((1.24, .035), (2.48, -.003))]
    for k in range(5):                                                         # herringbone of short timbers below the window
        z = .22 + .19 * k
        for sg in (-1, 1): strut(b, (1. + sg * .285, .045, z + .02), (1. + sg * .012, .045, z + .20), .085, .06, TIMBER, ctx.sd("hb"), up=(0, -1, 0), **K_)
    bx(b, FR, .985, 1.015, .21, 1.19, -.08, -.004, TIMBER, ctx.sd("hc"), "v", **K_)
    for u in (.06, .64, 1.36, 1.94): [peg(ctx, FR, u + d, z, f1 + .014) for z in (.11, H - .10) for d in (-.03, .03)]
    reveal(ctx, FR, o, t, TIMBER); window(ctx, FR, o, P_CREAM, .07); hood(ctx, FR, .58, 1.42, 2.62, .34)
    return wall_res(ctx, L, t=t, caps=.06, clips=False, what="face of the posts", notes="Half-width panel, 2 m, close studding instead of the wide bays of 0003, with one narrow window under a small rain hood (does not open). Half a post at each end, as on 0003 and 1003, so the three widths mix freely. Upper floors, or on 0504 at street level.", view=PV_WALL)

def frame_wide(seed):
    ctx = Ctx(seed); b, L, H, t = ctx.b, 8., 3., .20; f0, f1 = -.16, 0.; hole = (2.36, 5.64, 1.16, 2.24); frame_base(ctx, L, H, t, [hole], seed, .22)
    for u in (2.28, 5.72): bx(b, FR, u - .08, u + .08, .21, H - .21, f0, f1, TIMBER, ctx.sd("po"), "v", **K_); [peg(ctx, FR, u + d, z, f1 + .014) for z in (.11, H - .11) for d in (-.03, .03)]
    bx(b, FR, 2.10, 5.90, 1.03, 1.17, f0, .075, TIMBER, ctx.sd("sill"), **K_); x = np.linspace(2.02, 5.98, 25); z = lambda u: 2.235 + .055 * abs(math.sin(math.pi * (u - 2.36) / .82)) * (2.36 < u < 5.64)          # head beam, cut to a shallow curve over every pair of lights
    prism(b, np.array([(u, z(u)) for u in x] + [(5.98, 2.50), (2.02, 2.50)]), (FR[0] + np.array([0, -.045, 0]), FR[1]), .20, TIMBER, ctx.sd("head"), 0., grime=.5)
    m = np.linspace(2.36, 5.64, 5)
    for u in m[1:-1]: bx(b, FR, u - .055, u + .055, 1.15, 2.30, f0, .012, TIMBER, ctx.sd("mu"), "v", **K_)
    for i, (a, c) in enumerate(zip(m[:-1], m[1:])): window(ctx, FR, dict(type="window", x0=a + (.055 if i else 0), x1=c - (.055 if i < 3 else 0), z0=1.16, z1=2.24, leaves=1, cols=2, rows=3), P_SAGE, .08)
    reveal(ctx, FR, dict(type="window", x0=hole[0], x1=hole[1], z0=hole[2], z1=hole[3]), t, TIMBER)
    for u in (3.18, 4.0, 4.82): bx(b, FR, u - .05, u + .05, .21, 1.04, f0, f1 - .004, TIMBER, ctx.sd("st"), "v", **K_); bx(b, FR, u - .05, u + .05, 2.49, H - .21, f0, f1 - .004, TIMBER, ctx.sd("st"), "v", **K_)
    for a, c, sg in ((2.36, 3.13, 1), (4.87, 5.64, -1)): brace(ctx, (a if sg > 0 else c, .96), (c if sg > 0 else a, .24), .10 * -sg, .10)
    for p0, p1 in (((.16, .26), (2.16, 2.74)), ((.16, 2.74), (2.16, .26))): strut(b, (p0[0], .058 + (.012 if p0[1] > 1 else 0), p0[1]), (p1[0], .058 + (.012 if p0[1] > 1 else 0), p1[1]), .13, .11, TIMBER, ctx.sd("sx"), up=(0, -1, 0), **K_)          # saltire in the left bay
    peg(ctx, FR, 1.16, 1.50, -.002)
    for z in (1.04, 1.90): bx(b, FR, 5.79, 7.89, z - .06, z + .06, f0, f1 - .003, TIMBER, ctx.sd("ra"), **K_)
    for u in (6.34, 6.84, 7.34): bx(b, FR, u - .05, u + .05, .21, .99, f0, f1 - .006, TIMBER, ctx.sd("st"), "v", **K_)
    brace(ctx, (5.86, 1.98), (7.84, 2.72), .15, .13); brace(ctx, (5.86, 1.12), (7.84, 1.84), -.16, .12)
    [peg(ctx, FR, u + d, zz, f1 + .014) for u in (.06, 7.94) for zz in (.11, H - .11) for d in (-.03, .03)]
    return wall_res(ctx, L, t=t, caps=.06, clips=False, what="face of the posts", notes="Double-width panel, 8 m: a four-light window band under one shaped head beam (does not open), a saltire in the left bay and two bent braces over close studs in the right one. Half a post at each end like 0003 and 0503. Upper floors, or on a stone base.", view=dict(az=-68, ground_z=0.))

# ---------------------------------------------------------------- brick foundations
def bricks(ctx, L, zb, zt, n, seed, rects=(), rings=(), ks=4.5):
    """English bond, brick by brick; bricks are cut at openings (rects) and at arch rings (centre, inner, outer radius, half angle, springing)."""
    b = ctx.b; ch = (zt - zb) / n; full = 4. / 18
    for k in range(n):
        w = full / 2 if k % 2 else full; m = int(round(L / w)); z = zb + k * ch; pr = .055 if k == 0 else .028 if k == 1 else 0.
        for i in range(m + 1):
            r = np.random.default_rng(key_seed(seed, k, i % m)); a = (i - .5) * w; p = rect(a, a + w, z, z + ch); q = shave(p, rects)
            for c, ri, ro, a0, zs in rings:
                if q is None: break
                if np.hypot(*(p.mean(0) - c)) < ri and p[:, 1].mean() > zs - ch: q = None; break          # brick inside the opening
                q = cut_ring(q, c, ri, ro, a0, .002)
            if q is None or poly_area(q) < 6e-4: continue
            zz = z + ch / 2; d = float(sstep(-.45, -1., zz)); br = r.random() < .05; off = r.uniform(-.0025, .0035) - (.004 if br else 0); C = dict(grime=.35 + .35 * d, wet=.12 + .42 * d); lo, hi = q.min(0), q.max(0)
            if len(q) == 4 and abs(poly_area(q) - np.prod(hi - lo)) < 1e-6:
                if hi[0] - lo[0] > .02 and hi[1] - lo[1] > .02: bx(b, FR, lo[0] + .005, hi[0] - .005, lo[1] + .005, hi[1] - .005, -.10, pr + off, BRICKFACE, key_seed(seed, k, i % m, "b"), r=.0075 if br else .0055, jit=.0022, **C)
            else:
                q = inset_poly(q, .005)
                if q is not None and poly_area(q) > 3e-4: prism(b, q, (FR[0] + FR[1][:, 2] * (pr + off), FR[1]), .10 + pr, BRICKFACE, key_seed(seed, k, i % m, "b"), 0., back=False, **C)
def brick_ring(ctx, c, ri, ro, a0, seed, rows=1, w=.078, pr=.012):
    n = max(5, int(round(2 * a0 * ri / w))) | 1; e = np.linspace(-a0, a0, n + 1); r = np.random.default_rng(seed); rr = np.linspace(ri, ro, rows + 1)
    for j in range(rows):
        for k in range(n): q = np.array([c + q_ * np.array([math.sin(a), math.cos(a)]) for q_, a in ((rr[j], e[k]), (rr[j + 1], e[k]), (rr[j + 1], e[k + 1]), (rr[j], e[k + 1]))]); prism(ctx.b, inset_poly(q[::-1] if poly_area(q) < 0 else q, .004), (FR[0] + FR[1][:, 2] * (pr + r.uniform(-.002, .003)), FR[1]), .15, BRICKFACE, ctx.sd("rg"), (math.pi / 2 - (e[k] + e[k + 1]) / 2), back=False, grime=.45, wet=.15)
def foundation_top(ctx, L, seed, zt, zb, t=.34):
    b = ctx.b; n = int(L)
    def algae(P, C): n_ = fbm3(around(P, L) * 2.2 + 1.3, seed % 991, 3); z = P[:, 2] + .18 * n_; return np.c_[C[:, 0], C[:, 1] + .55 * sstep(-.55, -.98, z) * sstep(-.25, .35, n_), C[:, 2:]]
    b.paint(algae)
    for k in range(n + 1): bx(b, FR, k - .5 + .003, k + .5 - .003, zt + .002, 0, -t, .045, LIME, key_seed(seed, "cap", k % n), hewn=True, r=.014, amp=.004, chips=.010, grime=.5, moss=.10)
def found_res(ctx, L, zb, **k):
    ctx.hbox(0, L, -.02, .34, zb, 0); ends(ctx.b, .04, x=((0, -1), (L, 1)))
    return res(ctx, module=(L, 0, 0), tiles=("x",), clips=tile_clips(x0=0., x1=L, cap=True), pivot=f"start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); wall reaches z = {zb:.1f} and y = 0.34", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))], **k)
def foundation_cellar(seed):
    ctx = Ctx(seed); b, L = ctx.b, 2.; zt, zb = -.09, -1.; x0, x1, z0, zs = .61, 1.39, -.735, -.385; rise = .095; C, Rr, a0 = arc(1., zs, .39, rise); ro = Rr + .145; z1 = zs + rise
    core_boxes(ctx, L, zb, zt, [(x0, x1, z0, z1)], -.325, -.016, GRIT); bx(b, FR, x0 - .01, x1 + .01, z0 - .01, z1 + .01, -.324, -.27, GRIT, 3, r=0, grime=1., wet=.6)
    bricks(ctx, L, zb, zt, 12, seed, [(x0 - .001, x1 + .001, z0 - .075, zs + .03)], [(C, Rr, ro, a0, zs)]); brick_ring(ctx, C, Rr, ro, a0, seed)
    o = dict(type="window", x0=x0, x1=x1, z0=z0, z1=z1, arch=rise); reveal(ctx, FR, o, .275, BRICK, lambda P: np.broadcast_to([.2, .1, .7, .4], (len(P), 4)))
    bx(b, FR, x0 - .06, x1 + .06, z0 - .078, z0 + .004, -.20, .06, LIME, ctx.sd("sl"), hewn=True, r=.014, amp=.003, grime=.6, moss=.3, wet=.2)
    for u in np.linspace(x0 + .065, x1 - .065, 7): tube(b, [(u, .05, z0 - .01), (u, .05, float(arch_z(np.array(u), x0, x1, zs, rise)) + .015)], .009, IRON, 7, ctx.sd("bar"), grime=.75)
    tube(b, [(u, .05, -.52) for u in np.linspace(x0 - .02, x1 + .02, 7)], .010, IRON, 7, ctx.sd("bar"), grime=.75)
    for u in np.linspace(x0 + .02, x1 - .02, 4)[1:-1]: bx(b, FR, u - .02, u + .02, z0, zs + .04, -.17, -.13, TIMBER, ctx.sd("wm"), "v", r=.004, grime=.7)
    bx(b, FR, x0, x1, z0 + .0, z0 + .045, -.18, -.125, TIMBER, ctx.sd("wm"), r=.004, grime=.7); glass(b, FR, arch_poly(x0, x1, z0, zs, rise, .01), -.15, 3)
    foundation_top(ctx, L, seed, zt, zb); surf(ctx, BACK(L, .33), 0, L, zb, zt, [], BRICK, 0., .5, weather(L, 79, zb, .4, .3, .3))
    return found_res(ctx, L, zb, notes="Half-width foundation, 2 m, with a barred cellar light (0.78 x 0.45 m, dark behind, does not open). Its sill is 0.74 m below the floor: show at least 0.8 m of the wall there, elsewhere use 0004. Under 0501 to 0503, repeats every 2 m.", view=dict(az=-66, eye=1.0))
def foundation_curve(seed, R0=1.):
    """Quarter-round foundation: laid out straight, brick by brick, then bent round (0, R0)."""
    ctx = Ctx(seed); b = ctx.b; zt, zb = -.09, -1.; La = R0 * math.pi / 2; w = 4. / 18; L = round(La / w) * w; bricks(ctx, L, zb, zt, 12, seed); n = max(2, int(round(L / .50))); e = np.linspace(0, L, n + 1)
    for k in range(int(round(L / .10))): a, c = L * k / round(L / .10), L * (k + 1) / round(L / .10); bx(b, FR, a, c, zb, zt, -.325, -.016, GRIT, 3, r=0)
    b.paint(lambda P, C: np.c_[C[:, 0], C[:, 1] + .55 * sstep(-.55, -.98, P[:, 2] + .18 * fbm3(P * 2.2 + 1.3, seed % 991, 3)) * sstep(-.25, .35, fbm3(P * 2.2 + 1.3, seed % 991, 3)), C[:, 2:]])
    for k in range(n): bx(b, FR, e[k] + .003, e[k + 1] - .003, zt + .002, 0, -.34, .045, LIME, key_seed(seed, "cap", k), hewn=True, r=.014, amp=.004, chips=.010, grime=.5, moss=.10)
    surf(ctx, BACK(L, .33), 0, L, zb, zt, [], BRICK, 0., .12, weather(L, 79, zb, .4, .3, .3)); ends(b, .04, x=((0, -1), (L, 1)))
    b.deform(lambda V: np.c_[(R0 - V[:, 1]) * np.sin(V[:, 0] / L * math.pi / 2), R0 - (R0 - V[:, 1]) * np.cos(V[:, 0] / L * math.pi / 2), V[:, 2]]); m = 4 if R0 < 1.5 else 6 if R0 < 3 else 8
    for k in range(m): ctx.hulls.append([(r_ * math.sin(a), R0 - r_ * math.cos(a), z) for a in (k / m * math.pi / 2, (k + 1) / m * math.pi / 2) for r_ in (R0 - .34, R0 + .02) for z in (zb, 0)])
    return res(ctx, module=(R0, R0, 0), clips=tile_clips(x0=0., y1=R0, cap=True), pivot=f"where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = {R0:g} facing +X, starting at y = {R0:g}; z = 0 = TOP of the wall (floor level), wall reaches z = -1.0", connections=[("wall_in", (0, 0, 0), (-1, 0, 0)), ("wall_out", (R0, R0, 0), (0, 1, 0))], notes=f"Quarter-round brick foundation, outer radius {R0:g} m, 1 m deep, for the round corner {({1.: 'ORRA-0505', 2.: 'ORRA-0005', 4.: 'ORRA-1005'})[R0]}: same pivot, same turn. Joins 0004, 0504 and 1004 at both ends.", view=dict(az=-52, eye=1.0))
def foundation_arches(seed):
    ctx = Ctx(seed); b, L = ctx.b, 8.; zt, zb = -.09, -1.; zs, rise = -.60, .26; A = [2., 6.]; half = 1.30; rings = []; holes = [(c - half, c + half, zb + .16, zs + rise) for c in A]
    core_boxes(ctx, L, zb, zt, holes, -.325, -.016, GRIT)
    for c in A: C, Rr, a0 = arc(c, zs, half, rise); rings.append((C, Rr, Rr + .23, a0, zs)); brick_ring(ctx, C, Rr, Rr + .23, a0, key_seed(seed, "rg", c), 2, .080)
    bricks(ctx, L, zb, zt, 12, seed, [(c - half, c + half, zb + .152, zs + .03) for c in A], rings); fi = (FR[0] + np.array([0, .10, 0]), FR[1])
    for c in A: reveal(ctx, FR, dict(type="panel", x0=c - half, x1=c + half, z0=zb + .16, z1=zs + rise, arch=rise), .11, BRICK, lambda P: np.broadcast_to([.2, .1, .6, .4], (len(P), 4)))
    r = np.random.default_rng(seed); C, Rr, a0 = arc(2., zs, half, rise); ch = (zt - zb) / 12; bx(b, FR, .69, 3.31, zb + .15, zs + rise + .01, -.324, -.112, GRIT, 3, r=0, grime=.8)
    for k in range(12):                                                        # blind arch: header bricks set back 0.1 m
        w = 4. / 36; z = zb + .152 + k * ch; s = .5 * (k % 2)
        for i in range(-13, 14):
            p = rect(2. + (i + s) * w, 2. + (i + s + 1) * w, z, z + ch)
            for n, d in (((1, 0), 3.30), ((-1, 0), -.70)): p = None if p is None else clip_poly(p, n, d)
            for a in np.linspace(-a0, a0, 15):
                if p is not None: n = np.array([math.sin(a), math.cos(a)]); p = clip_poly(p, n, n @ C + Rr)
            p = None if p is None or poly_area(p) < 8e-4 else inset_poly(p, .005)
            if p is not None and poly_area(p) > 5e-4: prism(b, p, (fi[0] + fi[1][:, 2] * r.uniform(-.004, .004), fi[1]), .06, BRICKFACE, ctx.sd("hb"), 0., back=False, grime=.65, wet=.35)
    C, Rr, a0 = arc(6., zs, half, rise); bx(b, FR, 4.69, 7.31, zb + .15, zs + rise + .01, -.324, -.20, GRIT, 3, r=0, grime=.9)                  # low cellar doors under the second arch
    for s in (-1, 1):
        e = 6. + s * np.r_[.006, .006 + np.cumsum(split_len(half - .012, .15, .21, r))]
        for u, v in zip(e[:-1], e[1:]): u, v = min(u, v), max(u, v); m = [(x, C[1] + math.sqrt(Rr * Rr - (x - 6.) ** 2) - .012) for x in (v - .002, u + .002)]; prism(b, np.array([(u + .002, zb + .175), (v - .002, zb + .175), *m]), (fi[0] + fi[1][:, 2] * r.uniform(-.002, .002), fi[1]), .035, P_SAGE, ctx.sd("dr"), math.pi / 2, grime=.6, wet=.2)
        for z in (zb + .27, zs - .02): bx(b, fi, *sorted((6. + s * .05, 6. + s * (half - .06))), z - .025, z + .025, .0, .010, IRON, ctx.sd("st"), r=.003, grime=.75)
    tube(b, [(6. + .055 + .035 * math.cos(q), .068, -.62 + .035 * math.sin(q)) for q in np.linspace(0, 6.283, 12, endpoint=False)], .006, IRON, 6, 5, closed=True, grime=.7); blob(b, (6.055, .085, -.585), (.014, .018, .014), IRON, 6, 1)
    foundation_top(ctx, L, seed, zt, zb); surf(ctx, BACK(L, .33), 0, L, zb, zt, [], BRICK, 0., .5, weather(L, 79, zb, .4, .3, .3))
    return found_res(ctx, L, zb, notes="Double-width foundation, 8 m, on two flat brick arches of 2.6 m span: the left one is walled up with headers set back 0.1 m, the right one closes a low cellar with board doors (fixed, nothing behind). Show the full metre of wall for the doors to make sense. Repeats every 8 m, under 1001 to 1003 or 0001 to 0003.", view=dict(az=-68, eye=1.0))

# ---------------------------------------------------------------- round corners
def jamb_lip(b, o, back=.010, side=.012):
    """Mortar between the edge of the window jamb and the rounded edge of the stones beside it (curved walls: the jamb is a sheet that stops at the wall line)."""
    for x, s in ((o["x0"], -1), (o["x1"], 1)):
        V = np.array([(x + s * side, o["z0"], -back), (x, o["z0"], 0.), (x, o["z1"], 0.), (x + s * side, o["z1"], -back)]); uv = np.array([(0, o["z0"]), (.016, o["z0"]), (.016, o["z1"]), (0, o["z1"])]) / TILE_M[LIME]; V, uv = (V, uv) if s < 0 else (V[::-1], uv[::-1]); b.add(V @ FR[1].T + FR[0], [[0, 1, 2, 3]], uv[None], [0, 0, .55, .52], LIME)

def round_corner(seed, R0, wins, H=3., corbel=0., guard=True, notes="", hs=(.42, .78), mats=P_BLUE):
    """Quarter-round corner of outer radius R0 in dressed stone. wins = window centres as fractions of the arc. corbel = height over which the top steps out to a square corner."""
    ctx = Ctx(seed); b, t = ctx.b, .30; Hc = H - corbel; L = R0 * math.pi / 2; r = np.random.default_rng(seed); hp, ht = .36, .18 if not corbel else 0.; nc = 8 if not corbel else 6; h = (Hc - hp - ht) / nc; W = [dict(type="window", x0=L * f - w / 2, x1=L * f + w / 2, z0=hp + 2 * h, z1=hp + 6 * h, leaves=2, rows=4, cols=1) for f, w in wins]; wf = lambda P: np.broadcast_to([.1, .1, .6, .5], (len(P), 4)); hole = [(o["x0"], o["x1"], o["z0"], o["z1"]) for o in W]
    surf(ctx, FR, 0, L, 0, H if not corbel else Hc + .01, [(a - .01, c + .01, d - .01, e + .01) for a, c, d, e in hole], PLASTER, 0., .12, wf, -.020); surf(ctx, BACK(L, t), 0, L, 0, H, mir(L, hole), PLASTER, .003, .2, lambda P: np.broadcast_to([0, 0, .2, .5], (len(P), 4)))
    inw = lambda z: any(o["z0"] - .01 < z < o["z1"] + .01 for o in W)
    for x0, x1, z0, z1, sid in courses(L, [hp] + [h] * nc + ([ht] if ht else []), *hs, seed, periodic=False):
        k = int(round((z0 - hp) / h)) if z0 > 0 else -1; base, top = z0 < .01, z1 > H - .01; pr = .045 if base else .030 if top else 0.; parts = [(x0, x1)]; lint = [abs(z0 - o["z1"]) < .01 for o in W]
        for o, l in zip(W, lint):
            g = 0. if o["z0"] - .01 < (z0 + z1) / 2 < o["z1"] + .01 else .04 if l else None
            if g is not None: parts = [q for a, c in parts for q in ((a, min(c, o["x0"] - g)), (max(a, o["x1"] + g), c)) if q[1] - q[0] > .06]
        for a, c in parts:
            q = rect(a, c, z0, z1); nv = np.array([h, .16]) / math.hypot(h, .16)
            for o, l in zip(W, lint):
                if l and q is not None and abs(c - o["x0"] + .04) < .5 and c <= o["x0"]: q = clip_poly(q, nv, nv @ np.array([o["x0"] - .04, z0]))
                if l and q is not None and abs(a - o["x1"] - .04) < .5 and a >= o["x1"]: q = clip_poly(q, nv * (-1, 1), (nv * (-1, 1)) @ np.array([o["x1"] + .04, z0]))
            q = None if q is None else inset_poly(q, .004)
            if q is not None and poly_area(q) > .004: stone(b, q, FR, pr + r.uniform(-.004, .004), .16, LIME, sid + int(a * 100), .075, rr=.014, dome=.005, amp=.004, tilt=.010, chips=.012, corner=.014, grime=.55, moss=.30 if base else .04, wet=.25 if base else .03)
    for o in W:
        reveal(ctx, FR, o, t, LIME); jamb_lip(b, o); e0, e1 = np.linspace(o["x0"] - .20, o["x1"] + .20, 6), np.linspace(o["x0"] - .04, o["x1"] + .04, 6); z0, z1 = o["z1"] - .008, o["z1"] + h
        for k in range(5): q = np.array([(e1[k], z0), (e1[k + 1], z0), (e0[k + 1], z1 + (.03 if k == 2 else 0)), (e0[k], z1 + (.03 if k == 2 else 0))]); stone(b, inset_poly(q, .0035), FR, .014 + (.012 if k == 2 else 0), .17, LIME, ctx.sd("vs"), .07, rr=.012, dome=.004, amp=.003, corner=.012, grime=.5)
        stone(b, rect(o["x0"] - .14, o["x1"] + .14, o["z0"] - .12, o["z0"] + .012), FR, .075, .24, LIME, ctx.sd("sill"), .07, rr=.014, dome=.003, amp=.003, corner=.012, grime=.5, moss=.12); window(ctx, FR, o, mats, .15)
    for u0, u1 in ((0, .03), (L - .03, L)): bx(b, FR, u0, u1, 0, Hc, -t + .004, -.024, RUBBLE, 9, "v", r=0)
    na = max(10, int(L / .2)); us = np.linspace(0, L, na + 1); i = np.arange(na); m = na + 1
    for z, up in ((.0, False), (H - .001, True)): V = np.array([(u, y, z) for y in (.02, t) for u in us]); F = np.stack([i, i + 1, i + 1 + m, i + m], 1); F = F if up else F[:, ::-1]; b.add(V, F, V[:, :2][F], [0, 0, .5, .5], GRIT)
    def bend(V): a = V[:, 0] / R0; q = R0 - V[:, 1]; return np.c_[q * np.sin(a), R0 - q * np.cos(a), V[:, 2]]
    b.deform(bend); s2 = math.sqrt(.5)
    if guard: guard_stone(ctx, (R0 + .16) * s2, R0 - (R0 + .16) * s2, 0, .60, .17)
    if corbel:                                                                 # the wall steps out, course by course, to a square corner
        rad = lambda a, f, p: (R0 + p) * (1 - f + f / max(math.sin(a), math.cos(a))); pt = lambda a, q: np.array([q * math.sin(a), R0 - q * math.cos(a)]); n = 3
        for k in range(n):
            f = (k + 1) / n; z0, z1 = Hc + corbel * k / n, Hc + corbel * (k + 1) / n; e = np.array([0, .30, .62, math.pi / 2 - .62, math.pi / 2 - .30, math.pi / 2]) if k % 2 else np.array([0, .46, math.pi / 2 - .46, math.pi / 2])
            for a, c in zip(e[:-1], e[1:]):
                A = sorted({a, c, (a + c) / 2, *([math.pi / 4] if a < math.pi / 4 < c else [])}); P = [pt(q, rad(q, f, .012)) for q in A] + [pt(q, R0 - t + .004) for q in (c, a)]; P = np.array(P); P = P if poly_area(P) > 0 else P[::-1]; P = inset_poly(P, .004); prism(b, P, (np.array([0, 0, z1 - .003]), I3), z1 - z0 - .006, LIME, ctx.sd("cor"), 0., grime=.45 + .2 * r.random(), moss=.05)
        for q in np.linspace(0, math.pi / 2, 3)[1:-1]: pass
    es = sorted({0., L, *np.linspace(0, L, max(4, int(L / .8)) + 1), *[o[k] for o in W for k in ("x0", "x1")]})
    for a, c in zip(es[:-1], es[1:]): ctx.hulls.append([tuple(p) for p in bend(np.array([(u, y, z) for u in (a, c) for y in (0, t) for z in (0, Hc)], float))])
    if corbel: ctx.hulls.append([(x, y, z) for x, y in ((0, 0), (R0, 0), (R0, R0), (0, t), (R0 - t, R0)) for z in (Hc + corbel / 3, H)])
    ends(b, .10, x=((0, -1),), y=((R0, 1),), skip=(GRIT, RUBBLE, LIME))
    return res(ctx, module=(R0, R0, H), pivot=f"where the street face of the incoming wall ends: (0, 0, 0), incoming face y = 0 facing -Y; the outgoing face is x = {R0:g} facing +X, starting at y = {R0:g}", connections=[("wall_in", (0, 0, 0), (-1, 0, 0)), ("wall_out", (R0, R0, 0), (0, 1, 0))], notes=notes, view=dict(az=-45, ground_z=0.))
