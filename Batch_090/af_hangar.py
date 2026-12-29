"""Hangar of weathered green sheet metal: standing seams, riveted straps over the arch, strips of old roof glass, wide open front with sliding leaves."""
from af_base import *
CAT = "Vehicles and travel"; A = np.array
HW, H0, DW, DH, BAY = 7.6, .34, 5.2, 4.62, 4.0                       # half width of the wall line, top of the plinth, half width and height of the door, length of a bay
PR = Arch(HW, 5.35, 7.75, 1.25, H0); IB = dict(r=.004, step=.6, amp=.0006, chips=0., grime=.5)
def plinth(b, p0, p1, seed, w=.36, h=H0 + .30):
    """Row of dressed stones along a line, sunk 0.30 m into the ground."""
    p0, p1 = V(*p0, 0), V(*p1, 0); L = float(np.linalg.norm(p1 - p0)); d = (p1 - p0) / L; R = np.stack([d, np.cross(Z, d), Z], 1); x = 0.
    for i, l in enumerate(split_len(L, .75, 1.25, np.random.default_rng(seed))): block(b, (l - .006, w, h), p0 + d * (x + l / 2) + Z * (H0 - h / 2), R, LIME, key_seed(seed, i), r=.022, step=.12, amp=.006, chips=.014, moss=.35, grime=.55); x += l
def girder(b, P, side, h, w, seed, mat=GIRON, tw=.010, tf=.014):
    """I-section bent along the points P; side = direction across the web. The flanges lie h/2 to both sides in the plane of the curve."""
    P = A(P, float); T = nrm_rows(np.gradient(P, axis=0)); N = np.cross(A(side, float), T); sweep(b, P, tw, h - 2 * tf, side, mat, seed, .5); [sweep(b, P + N * e * (h - tf) / 2, w, tf, side, mat, key_seed(seed, e), .5) for e in (-1, 1)]
def purlins(b, y0, y1, seed):
    """Angle bars under the sheets."""
    for k, u in enumerate(np.linspace(1.1, PR.L - 1.1, 15)): p, n = PR.at(u, -.055); t = V(-n[1], 0, n[0]); n = V(n[0], 0, n[1]); c = V(p[0], (y0 + y1) / 2, p[1]); R = np.stack([Y, np.cross(n, Y), n], 1); lobox(b, (y1 - y0, .085, .008), c + n * .038, R, GIRON, key_seed(seed, k), .0004, .6); lobox(b, (y1 - y0, .008, .080), c + R[:, 1] * .040 - n * .004, R, GIRON, key_seed(seed, k, 1), .0004, .6)
LIGHT = [(PR.L / 2 - 6.05, PR.L / 2 - 1.25), (PR.L / 2 + 1.25, PR.L / 2 + 6.05)]                   # strips of roof glass, length along the outline
def bay(seed, light):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); c = BAY / 2
    U, P, N = PR.path(0, PR.L, -.24); girder(b, np.c_[P[:, 0], 0 * U + c, P[:, 1]], Y, .34, .17, K("rib"))                                             # rib inside
    for s in (-1, 1):
        plinth(b, (s * HW, 0), (s * HW, BAY), K("pl", s)); block(b, (.66, .60, .30), (s * (HW - .24), c, H0 - .16), I3, LIME, K("ft", s), r=.02, step=.12, amp=.006, chips=.014, moss=.2); block(b, (.46, .34, .022), (s * (HW - .24), c, H0 + .003), I3, GIRON, K("bp", s), **IB); [bolt(b, (s * (HW - .24) + e * .185, c + g * .11, H0 + .014), Z, .015, 4) for e in (-1, 1) for g in (-1, 1)]
    purlins(b, .002, BAY - .002, K("pu"))
    cuts = [(0., PR.L)] if not light else [(0., LIGHT[0][0]), (LIGHT[0][1], LIGHT[1][0]), (LIGHT[1][1], PR.L)]
    for i, (a, e) in enumerate(cuts):
        for j in range(4): along(b, PR, j * 1. + .001, j * 1. + .999, a, e, .003 * (j % 2), .003, HSHEET, K("sh", i, j), grime=.42)          # 1 m wide sheets, every second one a little proud
        for j in range(8): y = .5 * j + (.006 if j == 0 else 0.); j not in (2, 6) and hoop_bar(b, PR, y, .012, .040, .021, HSHEET, K("se", i, j), a, e, grime=.35)          # standing seams
    if light:
        for i, (a, e) in enumerate(LIGHT):
            n = 6; q = np.linspace(a, e, n + 1)
            for j in range(8): along(b, PR, .5 * j + .016, .5 * j + .484, a - .03, e + .03, -.004, .005, PANE, K("gl", i, j), step=.8, grime=.55)
            for j in range(9): y = np.clip(.5 * j, .016, BAY - .016); hoop_bar(b, PR, y, .032, .046, .008, RIRON, K("gb", i, j), a - .02, e + .02, grime=.7)          # glazing bars, rusty
            for u in (a, e, *q[1:-1]): p, m = PR.at(u, .004); m = V(m[0], 0, m[1]); w = .12 if u in (a, e) else .030; lobox(b, (BAY - .004, w, .020 if w > .1 else .036), V(p[0], c, p[1]) + m * (.008 if w > .1 else 0.), np.stack([Y, np.cross(m, Y), m], 1), RIRON, K("gt", i, u), .0003, .7)
    for y in (1., 3.):                                                                          # riveted straps over everything
        hoop_bar(b, PR, y, .17, .016, .030, HSHEET, K("st", y), grime=.5); hoop_bar(b, PR, y, .05, .040, .010, GIRON, K("sp", y), grime=.5); U = np.arange(.16, PR.L, .26); P, N = PR.at(U, .037); [rivets(b, np.c_[P[:, 0], 0 * U + y + g * .055, P[:, 1]], np.c_[N[:, 0], 0 * U, N[:, 1]], .011, K("rv", y, g), GIRON) for g in (-1, 1)]
    for s in (-1, 1): block(b, (.10, BAY - .004, .13), (s * (HW + .012), c, H0 + .066), I3, GIRON, K("foot", s), **IB)                      # angle at the foot of the sheets
    hull = [box_hull(*sorted((s * (HW - .18), s * (HW + .18))), 0, BAY, 0, H0) for s in (-1, 1)] + [box_hull(*sorted((s * (HW - .10), s * (HW + .06))), 0, BAY, H0, H0 + PR.L1) for s in (-1, 1)] + [box_hull(*sorted((s * (HW - .44), s * (HW - .10))), c - .10, c + .10, 0, H0 + PR.L1) for s in (-1, 1)] + hoop_hulls(PR, 0, BAY, -.10, .06)
    b.paint(lambda V_, C: np.c_[np.clip(C[:, 0] + .30 * np.exp(-np.maximum(V_[:, 2] - H0, 0) / .35), 0, 1), C[:, 1], np.clip(C[:, 2] + .35 * np.exp(-np.maximum(V_[:, 2] - H0, 0) / .6), 0, 1), C[:, 3]])
    return res(b, hull, pivot="centre line of the hangar at the front of the bay, z = 0 on the floor; the hangar opens to -Y (Unreal: +Y)", connections=[("front", (0, 0, 0), (0, -1, 0)), ("back", (0, BAY, 0), (0, 1, 0)), ("lamp", (0, c, round(PR.zt - .42, 3)), (0, 0, -1))], view=dict(az=-56, eye=1.7, fill=1.0), close=dict(at=(5.6, 1.6, 6.3) if light else (HW, 1.4, 3.0), az=-20 if not light else 14, pitch=30 if light else 4, dist=5.2),
               notes=f"Bay of the weathered hangar, {BAY:.0f} m long, 15.2 m wide, 7.75 m high" + (", with two strips of old roof glass in rusty bars. " if light else ". ") + "Bays join at both ends with a standing seam over the joint; three to six bays make a hangar.")
def sheets_up(b, x0, x1, zlo, zhi, y, seed, face=-1, sheet=1.0, grime=.42):
    """Upright sheets between x0 and x1; zlo and zhi are heights or functions of x. Standing seams every 0.5 m."""
    f = (lambda g: g if callable(g) else (lambda x: 0 * np.asarray(x, float) + g)); lo, hi = f(zlo), f(zhi); n = max(1, round((x1 - x0) / sheet)); q = np.linspace(x0, x1, n + 1)
    for i, (a, c) in enumerate(zip(q[:-1], q[1:])):
        X_ = np.linspace(a + .001, c - .001, 7); l, h = lo(X_), hi(X_)
        if (h - l).max() < .05: continue
        k = max(2, int((h - l).max() / 1.2) + 1); G = A([[(x, y + face * .003 * (i % 2), u + (max(w, u + .01) - u) * j / (k - 1)) for j in range(k)] for x, u, w in zip(X_, l, h)]); slab_grid(b, G if face < 0 else G[::-1], .003, HSHEET, key_seed(seed, i), grime=grime)
    m = max(1, round((x1 - x0) / .5))
    for i in range(m + 1):
        x = float(np.clip(x0 + (x1 - x0) * i / m, x0 + .007, x1 - .007)); l, h = float(lo(x)), float(hi(x)) - .012
        if h - l > .12: lobox(b, (h - l, .012, .040), (x, y + face * .021, (l + h) / 2), np.stack([Z, X * face * -1., np.cross(Z, X * face * -1.)], 1), HSHEET, key_seed(seed, "s", i), .0004, .35)
def rim_trim(b, y, face, seed):
    """Curved angle along the edge of the arch with rivets."""
    hoop_bar(b, PR, y, .22, .014, .032, HSHEET, key_seed(seed, 1), grime=.5); hoop_bar(b, PR, y + face * .100, .014, .15, -.045, GIRON, key_seed(seed, 2), grime=.5); U = np.arange(.2, PR.L, .30); P, N = PR.at(U, -.050); rivets(b, np.c_[P[:, 0], 0 * U + y + face * .107, P[:, 1]], np.tile(V(0, face, 0), (len(U), 1)), .012, key_seed(seed, 3), GIRON)
def front(seed):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); y = -.06; topf = lambda x: PR.top(x, -.02)
    for s in (-1, 1): sheets_up(b, *sorted((s * DW, s * (HW - .012))), H0, topf, y, K("w", s)); plinth(b, (s * (HW + .18), y - .01) if s < 0 else (DW + .01, y - .01), (-DW - .01, y - .01) if s < 0 else (HW + .18, y - .01), K("pl", s), w=.40)
    sheets_up(b, -DW, DW, DH + .20, topf, y, K("t")); rim_trim(b, y - .02, -1, K("rim"))
    for x in (-HW + .30, -DW - .08, DW + .08, HW - .30, -2.6, 0., 2.6):                                     # posts behind the sheets
        z0 = H0 if abs(x) > DW else DH + .20; girder(b, [(x, y + .10, z) for z in np.linspace(z0, float(PR.top(x, -.10)), 5)], X, .16, .12, K("po", x), tw=.008, tf=.010)
    [girder(b, [(x, y + .11, z) for x in np.linspace(-w, w, 9)], Y, .12, .10, K("ra", z), tw=.008, tf=.010) for z, w in ((6.3, 5.5),)]; girder(b, [(x, y + .06, DH + .10) for x in np.linspace(-DW - .2, DW + .2, 9)], Y, .26, .20, K("li"), tw=.012, tf=.018); rivets(b, [(x, y - .045, DH + g) for x in np.arange(-DW, DW + .01, .32) for g in (-.024, .224)], -Y, .012, K("lr"), GIRON)
    [block(b, (.10, .20, DH - .02), (s * (DW + .045), y - .01, DH / 2 + .01), I3, GIRON, K("ja", s), **IB) for s in (-1, 1)]; zr = DH + .16                                                    # jambs
    for j, yr in enumerate((-.24, -.35)): lobox(b, (2 * HW + .30, .012, .090), (0, yr, zr), I3, RIRON, K("rl", j), .0004, .7)               # two running rails on brackets, a hood over them
    for x in np.linspace(-HW + .1, HW - .1, 13): lobox(b, (.05, .32, .014), (x, -.225, zr + .085), I3, GIRON, K("ba", x), .0003, .6); lobox(b, (.05, .014, .20), (x, -.080, zr + .02), I3, GIRON, K("bb", x), .0003, .6); [lobox(b, (.05, .010, .11), (x, yr + .011, zr + .035), I3, GIRON, K("bc", x, yr), .0003, .6) for yr in (-.24, -.35)]
    c, s_ = math.cos(.30), math.sin(.30); R = A([[1, 0, 0], [0, c, -s_], [0, s_, c]]); lobox(b, (2 * HW + .36, .46, .004), (0, -.290, zr + .165), R, HSHEET, K("ho"), .0004, .5); [lobox(b, (2 * DW, .014, .020), (0, yg, .008), I3, RIRON, K("gr", yg), .0003, .8) for yg in (-.18, -.41)]
    for x in (-3.0, 3.0): p = V(x, y - .035, 6.0); Q = spline(A([p, p + V(0, -.30, .22), p + V(0, -.70, .20), p + V(0, -.80, .02)]), 16); lathe(b, [(0, 0), (.08, 0), (.08, .034), (0, .048)], p + Y * .036, -Y, 14, GIRON, K("ls", x)); tube(b, Q, .015, GIRON, 8, K("lt", x)); lathe(b, [(.26, -.12), (.25, -.10), (.10, .02), (.05, .10), (0, .11), (0, .09), (.09, .005), (.245, -.12)], tuple(Q[-1]), Z, 24, HSHEET, K("lh", x)); lathe(b, [(0, -.085), (.030, -.075), (.040, -.045), (.030, -.010), (.022, .02), (0, .03)], tuple(Q[-1]), Z, 12, GLOW, K("lg", x))
    hull = [box_hull(*sorted((s * DW, s * (HW + .18))), -.26, .14, 0, H0) for s in (-1, 1)] + [box_hull(*sorted((s * DW, s * HW)), -.16, .06, H0, DH + .2) for s in (-1, 1)]; q = np.linspace(-HW, HW, 11); hh = lambda x: max(float(PR.top(min(abs(x), HW - .02), .03)), DH + .25); hull += [[(x, y_, z) for y_ in (-.18, .10) for x, z in ((a, DH - .02), (c, DH - .02), (a, hh(a)), (c, hh(c)))] for a, c in zip(q[:-1], q[1:])]
    return res(b, hull, pivot="centre line of the hangar in the plane where the first bay starts, z = 0 on the floor", connections=[("bay", (0, 0, 0), (0, 1, 0)), *[(f"door leaf {i + 1}", (x, yr, round(zr + .045, 3)), (0, -1, 0)) for i, (x, yr) in enumerate(((-6.50, -.24), (-5.3, -.35), (5.3, -.35), (6.50, -.24)))]], view=dict(az=-68, eye=1.7, fill=1.0), close=dict(at=(-4.6, -.2, 5.0), az=-112, pitch=6, dist=5.0), notes="Front of the weathered hangar: opening 10.4 x 4.62 m, two running rails for four leaves, lamps over the opening (emissive, put a light at the bulbs).")
def leaf(seed):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); w, h = 2.62, DH + .10; z1 = -.075; z0 = z1 - h; sheets_up(b, -w / 2 + .03, w / 2 - .03, z0 + .03, z1 - .02, -.030, K("s"), sheet=.86, grime=.55)
    for s in (-1, 1): block(b, (.09, .045, h), (s * (w / 2 - .045), 0, (z0 + z1) / 2), I3, GIRON, K("v", s), **IB)
    for z in (z0 + .06, z0 + 1.30, z0 + 3.0, z1 - .06): block(b, (w - .19, .040, .10), (0, 0, z), I3, GIRON, K("h", z), **IB); lobox(b, (w - .02, .008, .09), (0, -.0365, z), I3, HSHEET, K("f", z), .0003, .55) if z not in (z0 + .06, z1 - .06) else lobox(b, (w, .008, .13), (0, -.0365, z), I3, HSHEET, K("f", z), .0003, .6); rivets(b, [(x, -.041, z + g) for x in np.arange(-w / 2 + .11, w / 2 - .05, .24) for g in (-.028, .028)], -Y, .0095, K("r", z), GIRON)
    d = V(w - .30, 0, 1.55); [lobox(b, (float(np.linalg.norm(d)), .010, .06), (0, .004 + .012 * (e > 0), z0 + 2.15), np.stack([unit(d * [e, 1, 1]), Y, np.cross(unit(d * [e, 1, 1]), Y)], 1), GIRON, K("x", e), .0003, .6) for e in (-1, 1)]
    for s in (-1, 1): x = s * w * .34; lobox(b, (.10, .012, .26), (x, .028, z1 + .02), I3, GIRON, K("ha", s), .0003, .6); lathe(b, [(0, -.018), (.062, -.018), (.062, -.012), (.045, -.010), (.045, .010), (.062, .012), (.062, .018), (0, .018)], (x, 0, .045), Y, 22, RIRON, K("wh", s)); rod(b, (x, -.024, .045), (x, .045, .045), .012, IRON, K("ax", s), 8)
    tube(b, spline(A([(w / 2 - .16, -.040, z0 + 1.0), (w / 2 - .16, -.10, z0 + 1.03), (w / 2 - .16, -.10, z0 + 1.27), (w / 2 - .16, -.040, z0 + 1.30)]), 12), .011, IRON, 8, K("g")); b.paint(lambda V_, C: np.c_[C[:, :2], np.clip(C[:, 2] + .4 * np.exp(-(V_[:, 2] - z0) / .5), 0, 1), C[:, 3]])
    return res(b, [box_hull(-w / 2, w / 2, -.06, .04, z0, z1)], pivot="middle of the running rail between the two rollers; the leaf slides along X", view=dict(az=-108, eye=1.0, ground_z=round(z0 - .04, 2), fill=.95), close=dict(at=(.7, 0, z0 + 1.3), az=-105, pitch=4, dist=2.8), connections=[("rail", (0, 0, 0), (0, 1, 0))], notes="Sliding leaf of the weathered hangar, 2.62 x 4.72 m, on two grooved rollers. Slide it along local X; the front names four rail points.")
def back(seed):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); y = .06; topf = lambda x: PR.top(x, -.02); W = [(-5.4, -2.4, 1.6, 3.4), (2.4, 5.4, 1.6, 3.4)]; D = (-.60, .60, 0., 2.42); plinth(b, (-HW - .18, y + .01), (-.64, y + .01), K("pa"), w=.40); plinth(b, (.64, y + .01), (HW + .18, y + .01), K("pb"), w=.40)
    cols = [(-HW + .012, -5.4, []), (-5.4, -2.4, [(1.6, 3.4)]), (-2.4, -.60, []), (-.60, .60, [(H0, 2.42)]), (.60, 2.4, []), (2.4, 5.4, [(1.6, 3.4)]), (5.4, HW - .012, [])]
    for i, (a, c, holes) in enumerate(cols):
        z = H0
        for h0, h1 in holes:
            if h0 > z + .05: sheets_up(b, a, c, z, h0, y, K("c", i, z), face=1)
            z = h1
        sheets_up(b, a, c, z, topf, y, K("c", i, z), face=1)
    rim_trim(b, y + .02, 1, K("rim"))
    for x in (-HW + .30, -5.5, -2.3, 2.3, 5.5, HW - .30, -.72, .72): girder(b, [(x, y - .10, z) for z in np.linspace(H0, float(PR.top(x, -.10)), 5)], X, .16, .12, K("po", x), tw=.008, tf=.010)
    for z, w in ((3.6, 7.2), (5.6, 6.2)): girder(b, [(x, y - .11, z) for x in np.linspace(-w, w, 9)], Y, .12, .10, K("ra", z), tw=.008, tf=.010)
    for i, (a, c, d, e) in enumerate(W):                                                                   # many-paned windows
        block(b, (c - a + .10, .10, .07), ((a + c) / 2, y, d - .005), I3, GIRON, K("wa", i), **IB); block(b, (c - a + .10, .10, .07), ((a + c) / 2, y, e + .005), I3, GIRON, K("wb", i), **IB); [block(b, (.07, .10, e - d), (x, y, (d + e) / 2), I3, GIRON, K("wc", i, x), **IB) for x in (a + .005, c - .005)]
        nx, nz = 6, 4; [lobox(b, (.022, .034, e - d - .06), (a + (c - a) * k / nx, y, (d + e) / 2), I3, RIRON, K("wd", i, k), .0002, .6) for k in range(1, nx)]; [lobox(b, (c - a - .06, .034, .022), ((a + c) / 2, y, d + (e - d) * k / nz), I3, RIRON, K("we", i, k), .0002, .6) for k in range(1, nz)]; prism(b, [(a + .02, d + .02), (c - .02, d + .02), (c - .02, e - .02), (a + .02, e - .02)], (V(0, y + .004, 0), np.stack([X, Z, -Y], 1)), .005, PANE, K("wg", i), grime=.5)
    n = 7; w = 1.12 / n; [block(b, (w - .003, .028, 2.42), (-.56 + (k + .5) * w, y + .010, 1.222), I3, DOORG, K("db", k), r=.003, step=.12, amp=.0008, chips=.001) for k in range(n)]; [block(b, (1.10, .026, .13), (0, y - .018, z), I3, DOORG, K("dl", z), r=.003, step=.12, amp=.0008) for z in (.35, 1.2, 2.1)]; [block(b, (.08, .15, 2.46), (s * .612, y, 1.23), I3, DOORG, K("df", s), r=.004, step=.12, amp=.0008) for s in (-1, 1)]; block(b, (1.30, .15, .08), (0, y, 2.46), I3, DOORG, K("dt"), r=.004, step=.12, amp=.0008); block(b, (1.30, .46, .16), (0, y + .02, -.06), I3, LIME, K("ds"), r=.02, step=.10, amp=.005)
    [lobox(b, (.62, .008, .05), (-.24, y + .028, z), I3, IRON, K("hi", z), .0004, .6) for z in (.42, 2.05)]; tube(b, spline(A([(.44, y + .022, 1.02), (.44, y + .07, 1.04), (.44, y + .07, 1.18), (.44, y + .022, 1.20)]), 10), .009, IRON, 7, K("dh"))
    hull = [box_hull(-HW - .18, HW + .18, -.14, .26, 0, H0), box_hull(-HW, HW, -.06, .14, H0, H0 + PR.L1)]; q = np.linspace(-HW, HW, 11); hh = lambda x: max(float(PR.top(min(abs(x), HW - .02), .03)), H0 + PR.L1 + .02); hull += [[(x, y_, z) for y_ in (-.06, .16) for x, z in ((a, H0 + PR.L1), (c, H0 + PR.L1), (a, hh(a)), (c, hh(c)))] for a, c in zip(q[:-1], q[1:])]
    return res(b, hull, pivot="centre line of the hangar in the plane where the last bay ends, z = 0 on the floor", connections=[("bay", (0, 0, 0), (0, -1, 0))], view=dict(az=66, eye=1.7, fill=1.0), close=dict(at=(-1.5, .1, 1.9), az=66, pitch=4, dist=5.0), notes="Back of the weathered hangar with two many-paned windows and a closed boarded door. Its outer side looks to +Y (Unreal: -Y).")
DOORG = "M_BM_PaintSageGreen"
ROWS = [(1412, "OldHangar_Bay4m", lambda s: bay(s, False)), (1412, "OldHangar_BayRoofGlass4m", lambda s: bay(s, True)), (1412, "OldHangar_Front", front), (1412, "OldHangar_DoorLeaf", leaf), (1412, "OldHangar_Back", back)]
