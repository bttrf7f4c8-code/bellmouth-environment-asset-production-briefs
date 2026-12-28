"""Shared pieces of the third utilities kit: V4 roofed for wet weather, V5 worn by sea air, V6 old and kept going with replacement parts.

GRADE is z = 0, fronts face -Y. Coastal pieces have the sea (weather side) on +Y, the lee and the user on -Y.
SMALL MAIN: the copper town main of ORRA-0247 to 0249 (outer radius 0.055 m, flange radius 0.100 m, axis 0.21 m above grade, 2 m modules); every pipe piece here joins it."""
from util_base import *
from hc_base import dished, scored, plates, along, scarf, slats, plankwall, sheet, gable_roof, swing, gau, net, corrugated, glass_sheet
from hc_base import window as sash
from harbor_kit import turned as logs
P1, F1, Z1 = .055, .100, .21                                  # small main: pipe radius, flange radius, axis above grade
TIMBER_NEW, LIME_NEW, BRICK_NEW = tint_instance(TIMBER, "Replaced", (1.62, 1.34, .98), False), tint_instance(LIME, "Replaced", (1.20, 1.14, 1.04), False), tint_instance(BRICKFACE, "Replaced", (1.32, .98, .82), False)      # the same repair tints as in Batch_044
CLAY_NEW, SLATE_NEW, TARRED = tint_instance(CLAY, "Replaced", (1.28, .98, .82), False), tint_instance(SLATE, "Replaced", (1.45, 1.42, 1.38), False), tint_instance(TIMBER, "Tarred", (.26, .24, .23), False)
COPPER_NEW = tint_instance(COPPER, "Replaced", (1.42, 1.22, 1.10), False)                    # pipe fitted last year, not yet brown
XR = np.stack([V(0, 1, 0), V(0, 0, 1), V(1, 0, 0)], 1)        # side frame looking along +X: u = y, v = z, normal +X
def side(x, s=1): return (V(x, 0, 0), XR) if s > 0 else (V(x, 0, 0), np.stack([V(0, -1, 0), V(0, 0, 1), V(-1, 0, 0)], 1))
def surface(b, x0, x1, y0, y1, z, step=.25): field(b, x0, x1, y0, y1, step, lambda X, Y: z + 0 * X, WATER)
def disc_water(b, c, r, z, **k): lathe(b, [(r, 0), (0, 0)], (c[0], c[1], z), UP, 32, WATER, 1, **k)
def jar_body(b, c, R, H, seed, mat, neck=.62, foot=.62, rim=.012, lid=True, n=40, ax=UP, lines=(.60, .64)):
    """Thrown jar; ax = direction of its axis when it leans."""
    ax = unit(ax); c = V(*c); P = bez([(R * foot, 0), (R * .82, H * .16), (R, H * .45), (R * .97, H * .66), (R * .78, H * .86), (R * neck, H * .95)], 6); pr = [(0, .004), (R * foot - .012, 0)] + [tuple(p) for p in P] + [(R * neck + rim, H * .965), (R * neck + rim * 1.4, H * .985), (R * neck + rim, H), (R * neck - .012, H), (R * neck - .016, H * .93), (R * .74, H * .84)] + ([] if lid else [(R * .8, H * .72), (0, H * .72)]); lathe(b, pr, c, ax, n, mat, seed, grime=.45)
    for q in lines: r = float(np.interp(q * H, P[:, 1], P[:, 0])); ring(b, c + ax * q * H, r, .004, ax, mat, seed, n)
    if lid: r = R * neck; lathe(b, [(r + .002, H + .0015), (r + .020, H + .0015), (r + .024, H + .008), (r * .8, H + .030), (r * .35, H + .045), (.018, H + .050), (.016, H + .064), (.028, H + .078), (.026, H + .094), (0, H + .100)], c, ax, n, mat, seed + 1, grime=.4)
    return lambda z: float(np.interp(z, P[:, 1], P[:, 0]))
def cut_stones(st, holes):
    """Splits wall stones round rectangular openings (a, c, d, e)."""
    for a, c, d, e in holes:
        out = []
        for x0, x1, z0, z1, i in st:
            if x1 <= a + 1e-6 or x0 >= c - 1e-6 or z1 <= d + 1e-6 or z0 >= e - 1e-6: out.append((x0, x1, z0, z1, i)); continue
            if a - x0 > .05: out.append((x0, a, z0, z1, i))
            if x1 - c > .05: out.append((c, x1, z0, z1, i + 7))
            m0, m1 = max(x0, a), min(x1, c)
            if d - z0 > .045: out.append((m0, m1, z0, d, i + 13))
            if z1 - e > .045: out.append((m0, m1, e, z1, i + 19))
        st = out
    return st
def ashlar(b, x0, x1, y0, y1, zs, seed, lo=.42, hi=.85, holes=None, sides="fblr", depth=.16, core=True, top=None, mat=LIME, moss=.18, spacing=.07, mats=(), clip=None, **k):
    """Body of coursed stone with alternating corner stones. zs = course heights from the ground up; holes = {side: [(u0, u1, v0, v1)]} in the frame of that side, u from the side's left edge."""
    holes = holes or {}; W, D_ = x1 - x0, y1 - y0; r = np.random.default_rng(seed); F = dict(f=((x0, y0, 0), (0, -1, 0), W, 0), r=((x1, y0, 0), (1, 0, 0), D_, 1), b=((x1, y1, 0), (0, 1, 0), W, 0), l=((x0, y1, 0), (-1, 0, 0), D_, 1)); H = zs[-1]; z = zs[0]
    for j, z1 in enumerate(zs[1:]):
        for s in sides:
            o, n, L_, p = F[s]; e = depth if (j + p) % 2 and L_ > 2.4 * depth and ({"l", "r"} & set(sides) if s in "fb" else {"f", "b"} & set(sides)) else 0.; st = [(q0 + e, q1 + e, a0, a1, i) for q0, q1, a0, a1, i in courses(L_ - 2 * e, [z1 - z], lo, hi, key_seed(seed, s, j), 0, z, False, 0.)]; st = cut_stones(st, [h[:4] for h in holes.get(s, ())]); K = dict(depth=depth, joint=.010, rr=.020, dome=.014, amp=.005, chips=.016, spacing=spacing, clip=(clip or {}).get(s)); K.update(k)
            groups = {}
            for q in st: groups.setdefault(next((m for m, a in mats if r.random() < a), mat), []).append(q)
            for m, q in groups.items(): wall_face(b, frame(o, n), q, mat=m, moss=moss * r.uniform(.5, 1.5), **K)
        z = z1
    if core:
        t = .035; hs = holes.get("f", ()); xs = sorted({x0 + t, x1 - t, *[x0 + q for h in hs for q in h[:2]]})
        for a, c in zip(xs[:-1], xs[1:]):
            v = zs[0]
            for h in sorted((h for h in hs if x0 + h[0] < (a + c) / 2 < x0 + h[1]), key=lambda h: h[2]):
                if h[2] > v + .02: masonry_box(b, a, c, y0 + t, y1 - t, v, h[2], key_seed(seed, a, v))
                if len(h) > 4: masonry_box(b, a, c, y0 + h[4], y1 - t, h[2], h[3], key_seed(seed, a, h[2], 1))
                v = h[3]
            if H - .02 > v + .02: masonry_box(b, a, c, y0 + t, y1 - t, v, H - .02, key_seed(seed, a, v))
def base_slab(b, x0, x1, y0, y1, h, seed, nx=None, ny=None, moss=.25, sink=.08, mat=LIME):
    """Paved plinth: a few large slabs with worn edges, top at z = h."""
    nx, ny = nx or max(1, round((x1 - x0) / .85)), ny or max(1, round((y1 - y0) / .75)); r = np.random.default_rng(seed); ys = np.linspace(y0, y1, ny + 1)
    for j in range(ny):
        xs = np.linspace(x0, x1, nx + 1); xs[1:-1] += r.uniform(-.10, .10, nx - 1) * (x1 - x0) / nx
        for i in range(nx): hew(b, (xs[i + 1] - xs[i] - .010, ys[j + 1] - ys[j] - .010, h + sink), ((xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2, (h - sink) / 2 + r.uniform(-.003, .003)), I3, mat, key_seed(seed, i, j), r=.028, amp=.006, chips=.028, moss=moss, grime=.62)
def slope(b, ctx, A, al, dn, W, L_, seed, cover="slate", rafters=(), rh=.08, rw=.06, batt=.30, moss=.3, boards_=False, mat=BLEACH, hull=True, lead=True):
    """One roof slope. A = upper corner on top of the rafters, al = along the ridge, dn = down the slope. Covers: slate, plain, clay, shingle, shakes, copper, sheet."""
    A, al, dn = V(*A), unit(al), unit(dn); n = np.cross(al, dn); n = n if n[2] > 0 else -n
    for i, x in enumerate(rafters): ts(b, A + al * x - n * rh / 2 + dn * .01, A + al * x - n * rh / 2 + dn * (L_ - .03), rw, rh, TIMBER, key_seed(seed, "r", i), up=n, checks=1, step=.8)
    if boards_: e = np.linspace(.0, L_ + (.012 if cover == "clay" else -.02), max(2, round(L_ / .16)) + 1); [ts(b, A + n * .011 + dn * (p + q) / 2, A + n * .011 + dn * (p + q) / 2 + al * W, q - p - .004, .022, TIMBER, key_seed(seed, "bd", p), up=n, checks=0, step=1.) for p, q in zip(e[:-1], e[1:])]
    else: m = max(3, int(round(L_ / batt)) + 1); [ts(b, A + n * .011 + dn * u, A + n * .011 + dn * u + al * W, .06, .022, TIMBER, key_seed(seed, "bt", i), up=n, checks=0, step=1.2) for i, u in enumerate(np.linspace(.05, L_ - .05, m))]
    P = A + n * .023
    if cover == "shakes": shakes(b, P, al, dn, W, L_ + .03, seed, mat, expo=.155, moss=moss)
    elif cover == "sheet": sheet(b, P + n * .003, al, dn, n, W, L_ + .03, seed)
    else:
        up = -dn; a = np.cross(up, n); E = P + dn * (L_ + .02) + (0 if a @ al > 0 else al * W); fr = (E, np.stack([a, up, n], 1))
        if cover == "copper": seam_sheet(b, fr, 0, W, L_ + .02, max(1, round(W / .46)), seed, PATINA, w=.005)
        else: roofing(b, fr, rect(0, W, 0, L_ + .02), cover, seed, moss=moss, eave=boards_)
        if cover == "clay" and boards_: q = P + dn * (L_ - .005) + n * .0085; ts(b, q + al * .012, q + al * (W - .012), .038, .021, TIMBER, key_seed(seed, "fi"), up=n, checks=0, step=1.)      # fillet under the lowest course
    if hull: q = [A, A + al * W, A + al * W + dn * L_, A + dn * L_]; ctx.hulls.append([tuple(p + n * h) for p in q for h in (-rh, .06)])
    return n
def lead_cap(b, p0, p1, seed, w=.13, mat=None):
    """Lead or copper roll over a ridge or hip."""
    p0, p1 = V(*p0), V(*p1); rod(b, p0, p1, .20 * w, mat or LEAD, seed, 12); d = unit(p1 - p0); s = unit(np.cross(d, UP))
    for e in (-1, 1): ts(b, p0 + s * e * w * .42 - UP * w * .26, p1 + s * e * w * .42 - UP * w * .26, w * .92, .004, mat or LEAD, key_seed(seed, e), up=UP + s * e * .62, checks=0, r=.001)
def hip_roof(b, ctx, c, hx, hy, z, h, seed, cover="slate", moss=.3, finial=1., deck=.022, caps=.11, hull=True):
    """Hipped roof on a rectangle: eaves at z, ridge h higher and along X when hx > hy. Closed underneath by its boarding."""
    x, y = c[:2]; k = max(hx - hy, 0.); R0, R1 = V(x - k, y, z + h), V(x + k, y, z + h); C = [V(x - hx, y - hy, z), V(x + hx, y - hy, z), V(x + hx, y + hy, z), V(x - hx, y + hy, z)]
    for i, (p, q, t) in enumerate(((C[0], C[1], (R1, R0)), (C[1], C[2], (R1,)), (C[2], C[3], (R0, R1)), (C[3], C[0], (R0,)))):
        a = unit(q - p); m = t[0] - p; up = unit(m - a * (m @ a)); n = np.cross(a, up); fr = (p, np.stack([a, up, n], 1)); T = [np.array([(r_ - p) @ a, (r_ - p) @ up]) for r_ in (p, q, *t)]; T = [T[0], T[1], *T[2:]]; poly = np.array(T); poly = poly if len(poly) < 4 or np.linalg.norm(poly[2] - poly[3]) > .02 else poly[:3]
        prism(b, ccw(poly), (p - n * .001, fr[1]), deck, TIMBER, key_seed(seed, "dk", i), grime=.7)
        if cover == "copper": facet_ = [V(*p), V(*q), *t][:len(poly)]; e = np.linspace(0, poly[1][0], max(2, round(poly[1][0] / .42)) + 1); prism(b, ccw(poly * [1, 1.0]), (p + n * .006, fr[1]), .005, PATINA, key_seed(seed, "cu", i), grime=.35); [ts(b, p + a * s_ + n * .016, p + a * s_ + up * v_ + n * .016, .012, .024, PATINA, key_seed(seed, "sm", i, s_), up=n, checks=0, r=.002) for s_ in e[1:-1] for v_ in [span_up(poly, s_) - .03] if v_ > .08]
        else: roofing(b, (p + n * .002, fr[1]), ccw(poly), cover, key_seed(seed, "cv", i), moss=moss)
    if caps:
        for i, (p, r_) in enumerate(zip(C, (R0, R1, R1, R0))): lead_cap(b, p * .985 + r_ * .015 + UP * .038, r_ + UP * .040, key_seed(seed, "hp", i), caps, PATINA if cover == "copper" else LEAD)
        if k: lead_cap(b, R0 + UP * .042, R1 + UP * .042, seed, caps * 1.1, PATINA if cover == "copper" else LEAD)
    if finial: [lathe(b, [(q * finial, v * finial) for q, v in ((.058, .02), (.050, .05), (.022, .07), (.020, .10), (.038, .13), (.040, .16), (.018, .20), (0, .22))], tuple(r_), UP, 16, PATINA if cover == "copper" else LEAD, seed, grime=.5) for r_ in ((R0, R1) if k else (R0,))]
    if hull: ctx.hulls.append([tuple(p + UP * d) for p in C for d in (-.02, .03)] + [tuple(R0 + UP * .06), tuple(R1 + UP * .06)])
def span_up(poly, s):
    """Height of a plane outline above its eave at the distance s along the eave."""
    v = 0.; P = np.asarray(poly, float)
    for p, q in zip(P, np.roll(P, -1, 0)):
        lo, hi = sorted((p[0], q[0]))
        if hi - lo > 1e-6 and lo <= s <= hi: v = max(v, p[1] + (s - p[0]) / (q[0] - p[0]) * (q[1] - p[1]))
    return v
def post(b, ctx, x, y, z0, z1, s, seed, mat=TIMBER, foot=.0, hull=True, new=None):
    """Square timber post, optionally on a stone foot. new = height from which the lower end is a spliced replacement."""
    if foot: hew(b, (s + .16, s + .16, foot + .10), (x, y, (foot - .10) / 2), I3, LIME, key_seed(seed, "ft"), r=.022, amp=.004, chips=.02, moss=.3)
    if new:
        zj, h = new, .34; tb(b, FL, x - s / 2, x + s / 2, y - s / 2, y + s / 2, z0 + foot, zj, TIMBER_NEW, key_seed(seed, "n"), "w", checks=0, r=.006, grime=.3); tb(b, FL, x - s / 2, x + s / 2, y - s / 2, y + s / 2, zj + h, z1, mat, key_seed(seed, "o"), "w", checks=2, r=.008)
        tb(b, FL, x - s / 2, x - .001, y - s / 2 + .001, y + s / 2 - .001, zj - .002, zj + h - .002, TIMBER_NEW, key_seed(seed, "n2"), "w", checks=0, r=.003, grime=.3); tb(b, FL, x + .001, x + s / 2, y - s / 2 + .001, y + s / 2 - .001, zj + .002, zj + h + .002, mat, key_seed(seed, "o2"), "w", checks=0, r=.003); [bolt(b, (x + e * s / 2, y, zj + q), (e, 0, 0), .013, 4) for q in (.09, .25) for e in (-1, 1)]
    else: tb(b, FL, x - s / 2, x + s / 2, y - s / 2, y + s / 2, z0 + foot, z1, mat, key_seed(seed, "p"), "w", checks=2, r=.008, step=.6)
    if hull: ctx.hbox(x - s / 2 - .02, x + s / 2 + .02, y - s / 2 - .02, y + s / 2 + .02, z0, z1)
def knee(b, p, d, r, seed, s=.055, mat=TIMBER):
    """Straight brace from a post down at p - r to a beam at p + d r."""
    p, d = V(*p), unit(d); ts(b, p - UP * r, p + d * r, s, s * 1.25, mat, seed, up=unit(UP + d * .001) if abs(d[2]) < .9 else (0, 1, 0), checks=0, r=.005)
def small_flange(b, p, d, seed, mat=IRON, n=6): lathe(b, [(P1 - .004, -.012), (F1, -.012), (F1, -.001), (F1 - .003, 0), (0, 0)], p, d, 28, mat, seed, grime=.6); u, v = perp(unit(d)); [bolt(b, V(*p) + (u * math.cos(a) + v * math.sin(a)) * .078 - unit(d) * .012, -unit(d), .0095, key_seed(seed, i)) for i, a in enumerate((np.arange(n) + .5) * 2 * math.pi / n)]
def clip_foot(b, x, seed, z=0.):
    """Clip on an iron foot under the small main (axis at height z)."""
    lathe(b, [(P1, -.020), (P1 + .006, -.020), (P1 + .006, .020), (P1, .020)], (x, 0, z), (1, 0, 0), 26, IRON, seed, grime=.7); tb(b, FL, x - .006, x + .006, -.020, .020, z - .200, z - P1 - .003, IRON, seed, "w", checks=0, r=.002); tb(b, FL, x - .06, x + .06, -.06, .06, z - .212, z - .200, IRON, seed + 1, checks=0, r=.003); [bolt(b, (x + s * .04, .035 * s, z - .200), UP, .007, seed) for s in (-1, 1)]
def paint_plate(b, fr, u, v, w, h, seed, mat=P_CREAM, z=.0, t=.010): tb(b, fr, u - w / 2, u + w / 2, v - h / 2, v + h / 2, z, z + t, mat, seed, checks=0, r=.003, grime=.4); [nail(b, fr[0] + fr[1] @ V(u + e * (w / 2 - .02), v, z + t), fr[1][:, 2], .005, 3) for e in (-1, 1)]
def staples(b, fr, P, seed, L_=.055, r=.0035, mat=COPPER):
    """Wire staples across a crack: P = [(u, v, angle)] in the plane of fr."""
    O, R = fr
    for k, (u, v, a) in enumerate(P): d = R @ V(math.cos(a), math.sin(a), 0); c = O + R @ V(u, v, 0); n = R[:, 2]; tube(b, [c - d * L_ / 2 - n * .006, c - d * L_ / 2 + n * .004, c + d * L_ / 2 + n * .004, c + d * L_ / 2 - n * .006], r, mat, 6, key_seed(seed, k))
def salt(ctx, k=.5, z0=0., z1=2.):
    """Salt bloom and rust runs of the sea side (+Y): lighter and drier high up on faces towards the sea, dark streaks below iron."""
    def fn(V_, C): s = sstep(-.3, .8, V_[:, 1] / max(.3, np.abs(V_[:, 1]).max())) * np.clip(.5 + fbm3(V_ * 2.2, 91, 3), 0, 1) * k; C = C.copy(); C[:, 3] = np.clip(C[:, 3] + s * .5, 0, 1); C[:, 1] = C[:, 1] * (1 - s); C[:, 2] = np.clip(C[:, 2] + .25 * k * np.clip(fbm3(V_ * (5, 5, .8), 92, 3), 0, 1), 0, 1); return C
    ctx.b.paint(fn)
def cdone(ctx, **k): salt(ctx); return hdone(ctx, wet=False, **k)
def frame_side(b, fr, a, c, d, e, seed, w=.09, mat=P_DEEP, t=.034, sill=True):
    """Flat boards round an opening in a boarded wall."""
    [tb(b, fr, u - w / 2, u + w / 2, d, e + w, -.02, t, mat, key_seed(seed, "jb", u), "v", checks=0) for u in (a - w / 2, c + w / 2)]; tb(b, fr, a, c, e, e + w, -.02, t, mat, key_seed(seed, "hd"), checks=0)
    if sill: tb(b, fr, a - w, c + w, d - .055, d, -.02, t + .03, mat, key_seed(seed, "si"), checks=0)
def shed(b, ctx, X, y0, y1, zb, ze, pit, seed, mat=TIMBER, holes=None, mats=(), cover=("slate", "slate"), porch=0., eave=.24, verge=.20, moss=.3, rafters=6, grime=.55, drop=.05, trim=P_DEEP, core=True, wmoss=.15):
    """Boarded shed with its ridge along X. holes = {f, b, r, l: [(u0, u1, v0, v1)]} in the frame of each wall (u from its middle). porch = how far the front slope runs on over a verandah. Returns the height of the rafter tops as a function of y."""
    holes = holes or {}; ym, h = (y0 + y1) / 2, (y1 - y0) / 2; tn = math.tan(pit); zr = ze + h * tn + .10 / math.cos(pit); zt = lambda y: zr - abs(y - ym) * tn; F = dict(f=(frame((0, y0, 0), (0, -1, 0)), X, None), b=(frame((0, y1, 0), (0, 1, 0)), X, None), r=(frame((X, ym, 0), (1, 0, 0)), h, 1), l=(frame((-X, ym, 0), (-1, 0, 0)), h, 1))
    for s, (fr, w, g) in F.items(): plankwall(b, fr, -w - .022, w + .022, zb - drop, (lambda u: ze + (h - min(abs(u), h)) * tn + .02) if g else ze + .02, key_seed(seed, "w", s), holes=holes.get(s, ()), mat=mat, mats=mats, cuts=(0,), grime=grime, moss=wmoss, rag=.015); [tb(b, fr, e * (w + .012) - .055, e * (w + .012) + .055, zb - drop - .01, ze - .01, .024, .052, trim, key_seed(seed, "c", s, e), "v", checks=0) for e in (-1, 1)]
    if core: masonry_box(b, -X + .06, X - .06, y0 + .06, y1 - .06, zb - .02, ze - .02, key_seed(seed, "core")); prism(b, [(-h + .07, ze - .03), (h - .07, ze - .03), (0, ze + h * tn - .05)], (V(X - .06, ym, 0), XR), 2 * X - .12, GRIT, 4, grime=1.)
    xs = np.linspace(.03, 2 * (X + verge) - .03, rafters); L1, L2 = (ym - y0 + eave + porch) / math.cos(pit), (y1 - ym + eave) / math.cos(pit); c, s = math.cos(pit), math.sin(pit)
    slope(b, ctx, (-X - verge, ym, zr), (1, 0, 0), (0, -c, -s), 2 * (X + verge), L1, key_seed(seed, "rf"), cover[0], rafters=xs, moss=moss); slope(b, ctx, (-X - verge, ym, zr), (1, 0, 0), (0, c, -s), 2 * (X + verge), L2, key_seed(seed, "rb"), cover[1], rafters=xs[[0, -1]], moss=moss)
    for sx in (-1, 1):
        for e, L_ in ((-1, L1), (1, L2)): dn = V(0, e * c, -s); n = V(0, e * s, c); p = V(sx * (X + verge + .012), ym, zr) - n * .055; ts(b, p, p + dn * (L_ + .02), .022, .17, trim, key_seed(seed, "bg", sx, e), up=n, checks=0, step=.7)
    lead_cap(b, (-X - verge - .01, ym, zr + .062), (X + verge + .01, ym, zr + .062), key_seed(seed, "rc"), .15); ctx.hbox(-X, X, y0, y1, 0, ze); return zt
