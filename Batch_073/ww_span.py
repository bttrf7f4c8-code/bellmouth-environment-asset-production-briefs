"""Long suspension bridge that carries the water main over the gorge (ORRA-1117), after the concept picture: 48 m between the towers, identical deck bays, separate cable pieces, stone towers, approach on iron trestles, anchor blocks.
MEASURES. x along the bridge, z = 0 on the boards. Tower faces to the gorge at x = 0 and x = 48. Water main (radius 0.40, the same as MainPipe) at y = +1.98, z = -0.46."""
from ww_base import *
YP, ZP, DW = 1.98, -.46, 1.10                                # pipe axis, half width of the deck
SPN, TD = 48., 2.40; XS = -TD / 2; HLF = SPN / 2 - XS; ZT, ZM = 8.40, 1.50; QA = (ZT - ZM) / HLF ** 2                    # span, depth of the tower, saddle in the middle of it
cz = lambda x: ZM + QA * (np.asarray(x, float) - SPN / 2) ** 2
cy = lambda x: 1.34 + .52 * (np.abs(np.asarray(x, float) - SPN / 2) / HLF) ** 2
SL = 2 * QA * HLF; ZA = .62; SB_ = (ZT - ZA) / (16. - XS)     # slope of the cable at the saddle; height of the back stay at the face of the anchor block 16 m behind the tower; slope of the back stay
ZB0 = ZT + SB_ * XS                                          # height of the back stay at the land face of the tower
by = lambda q: 1.86 + .12 * (q - XS) / (16. - XS)             # its distance from the middle, q = metres behind the land face
CR = .050
XB = [1., 3., 5., 7.]                                        # cross beams and hangers of a bay
def clamp(b, p, d, seed, r=CR):
    """Two cast shells bolted round the cable, with the eye of the hanger below."""
    d = unit(d); lathe(b, [(r - .004, -.10), (r + .024, -.095), (r + .024, .095), (r - .004, .10)], p, d, 18, GIRON, seed, grime=.6); s = unit(np.cross(UP, d)); u = np.cross(d, s)
    for q in (-.055, .055): [lobox(b, (.050, .020, .028), p + d * q + s * g * (r + .036), np.stack([d, s, u], 1), GIRON, key_seed(seed, q), .0003, .6) for g in (-1, 1)]; [bolt(b, p + d * q + s * g * (r + .036) + u * .014, u, .008, 3, IRON) for g in (-1, 1)]
    lobox(b, (.060, .024, .085), p - u * (r + .045), np.stack([d, s, u], 1), GIRON, seed + 5, .0003, .6)
def deck(b, L_, seed, hang=True, xb=XB):
    n = int(round(L_ / .20)); w = L_ / n
    for i in range(n): q = np.random.default_rng(key_seed(seed, "b", i)); y0, y1 = -DW + q.uniform(-.02, .02), DW + q.uniform(-.02, .02); o = q.uniform(-.0025, .0025); tb(b, FL, i * w + .005, (i + 1) * w - .005, y0, y1, -.050 + o, o, TIMBER, key_seed(seed, "b", i), "v", checks=1, r=.006, step=.4); nails(b, [((i + .5) * w, y, o + .001) for y in (-.92, 0, .92)], (0, 0, 1), .0075, i)
    for y in (-.92, 0, .92): tb(b, FL, -.03, L_ + .03, y - .05, y + .05, -.215, -.052, TIMBER, key_seed(seed, "j", y), checks=1, r=.006, step=.6, grime=.7)
    for i, x in enumerate(xb):
        ibar(b, [(x, y, -.345) for y in np.linspace(-1.60, 2.54, 9)], (1, 0, 0), .26, .14, key_seed(seed, "x", i), .010, .014, GIRON, .26, .010, heads=(-1,)); [lobox(b, (.12, .012, .232), (x, y, -.345), X3, GIRON, key_seed(seed, "st", i, y), .0003, .7) for y in (-1.34, 1.34)]
        for s in (-1, 1):                                    # post, stay and eye of the hanger
            ts(b, (x, s * 1.06, -.22), (x, s * 1.06, 1.02), .050, .050, GIRON, key_seed(seed, "p", i, s), up=(1, 0, 0), checks=0, r=.003); ts(b, (x, s * 1.50, -.225), (x, s * 1.075, .38), .030, .034, GIRON, key_seed(seed, "k", i, s), up=(1, 0, 0), checks=0, r=.002)
            if hang: rod(b, (x, s * 1.40, -.24), (x, s * 1.40, -.02), .016, IRON, key_seed(seed, "e", i, s), 10); lathe(b, [(0, 0), (.032, 0), (.032, .026), (0, .026)], (x, s * 1.40, -.215), UP, 6, IRON, 5); loop(b, (x, s * 1.40, .015), .032, .011, (0, 1, 0), IRON, 6, 14, 6)
        saddle(b, x + .13, key_seed(seed, "sd", i))
    for s in (-1, 1):
        tb(b, FL, -.03, L_ + .03, s * 1.06 - .060, s * 1.06 + .060, 1.02, 1.085, TIMBER, key_seed(seed, "r", s), checks=2, r=.010, step=.4); [rod(b, (-.01, s * 1.06, z), (L_ + .01, s * 1.06, z), .0065, IRON, key_seed(seed, z), 7) for z in (.16, .36, .56, .76)]
        for i, x in enumerate(xb): [lathe(b, [(0, -.034), (.014, -.034), (.014, .034), (0, .034)], (x, s * 1.06, z), (1, 0, 0), 8, IRON, 5) for z in (.16, .36, .56, .76)]
def saddle(b, x, seed):
    """Bracket under the main with a strap over it."""
    r = PR; a = np.linspace(math.pi * 1.08, math.pi * 1.92, 13); sweep(b, np.stack([0 * a + x, YP + (r + .030) * np.cos(a), ZP + (r + .030) * np.sin(a)], 1), .085, .050, (1, 0, 0), GIRON, seed, .55, bevel=.006); t = np.linspace(-.32, math.pi + .32, 21); sweep(b, np.stack([0 * t + x, YP + (r + .006) * np.cos(t), ZP + (r + .006) * np.sin(t)], 1), .060, .010, (1, 0, 0), IRON, seed + 1, .8)
def main_run(b, L_, seed, joints=(4.,)):
    """Water main of a bay: flanges on both ends, cast rings, a bolted joint."""
    main_pipe(b, (0, YP, ZP), (L_, YP, ZP), seed, rings=[q for q in np.arange(1.9, L_ - .5, 2.) if min([abs(q - j) for j in joints] + [9]) > .4 and min(abs(q - (x + .13)) for x in XB) > .14]); flange(b, (0, YP, ZP), (-1, 0, 0), PR, FR_, seed + 1); flange(b, (L_, YP, ZP), (1, 0, 0), PR, FR_, seed + 2); [main_flange_pair(b, (j, YP, ZP), (1, 0, 0), seed + 3) for j in joints]
def deck_hulls(ctx, L_):
    ctx.hbox(0, L_, -DW, DW, -.22, 0); ctx.hbox(0, L_, YP - .36, YP + .36, ZP - .36, ZP + .36); [ctx.hbox(0, L_, *sorted((s * 1.0, s * 1.12)), 0, 1.09) for s in (-1, 1)]
def dcon(L_): return [("start", (0, 0, 0), (-1, 0, 0)), ("end", (L_, 0, 0), (1, 0, 0)), ("pipe start", (0, YP, ZP), (-1, 0, 0)), ("pipe end", (L_, YP, ZP), (1, 0, 0))]
DV = dict(az=-140, eye=2.0, fill=.92, ground_z=-1.8, ground=False)
def long_deck(seed):
    ctx = Ctx(seed); b = ctx.b; deck(b, 8., key_seed(seed, "d")); main_run(b, 8., key_seed(seed, "m")); deck_hulls(ctx, 8.)
    return udone(ctx, module=(8., 0, 0), clips=tile_clips(0, 8., cap=True), pivot="start of the bay on the centre line, z = 0 on the boards", connections=dcon(8.), view=dict(DV), close=dict(at=(3., 1.3, .1), az=140, pitch=16, dist=3.2), notes="Deck bay of the long pipe bridge, 8 m: boards 2.2 m wide on timber joists and riveted cross beams every 2 m, timber handrail on green posts with four wires, water main 0.80 m wide along the +Y side with one bolted joint. All six bays of the span are the same piece. The iron eyes beside the deck take the hangers of the cable pieces.")

def cable(b, x0, x1, s, seed, o=0.):
    x = np.linspace(x0, x1, max(8, int((x1 - x0) / .30) + 1)); P = np.stack([x - o, s * cy(x), cz(x)], 1); tube(b, P, CR, BLACKP, 14, seed, caps=True, grime=.7); return P
def cable_piece(seed, k):
    ctx = Ctx(seed); b = ctx.b; o = 8. * k
    for s in (-1, 1):
        P = cable(b, o, o + 8., s, key_seed(seed, "c", s), o)
        for i, x in enumerate(XB):
            X_ = o + x; p = V(x, s * float(cy(X_)), float(cz(X_))); d = unit(V(1, s * float(cy(X_ + .1) - cy(X_ - .1)) / .2, float(cz(X_ + .1) - cz(X_ - .1)) / .2)); clamp(b, p, d, key_seed(seed, "cl", i, s)); e = V(x, s * 1.40, .062); q = p - UP * (CR + .10); h = unit(q - e); rod(b, e + h * .30, q, .0125, IRON, key_seed(seed, "h", i, s), 9)
            for g in (-1, 1): rod(b, e + V(g * .018, 0, 0) + h * .02, e + V(g * .018, 0, 0) + h * .30, .006, IRON, 5, 7)      # turnbuckle over the eye
            [lathe(b, [(0, -.018), (.030, -.018), (.030, .018), (0, .018)], e + h * w, h, 6, IRON, 6) for w in (.035, .30)]
        for x in (o + 2., o + 4., o + 6.):
            p = V(x - o, s * float(cy(x)), float(cz(x))); d = unit(V(1, 0, float(cz(x + .1) - cz(x - .1)) / .2)); lathe(b, [(CR - .003, -.035), (CR + .010, -.033), (CR + .010, .033), (CR - .003, .035)], p, d, 14, IRON, 7, grime=.8)
        x = np.linspace(o, o + 8., 5); [ctx.hulls.append([(a - o, s * float(cy(a)) + g, float(cz(a)) + v) for a in (a0, a1) for g in (-.06, .06) for v in (-.06, .06)]) for a0, a1 in zip(x[:-1], x[1:])]
    nm = ("next to the tower", "between", "in the middle of the span")[k]
    return udone(ctx, module=(8., 0, 0), pivot="the same as the deck bay it hangs over: start of the bay on the centre line, z = 0 on the boards", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (8., 0, 0), (1, 0, 0))], view=dict(az=-120, eye=2.0, fill=1.2, ground_z=-.30, ground=False), notes=f"Main cables with hangers for bay {k + 1} of the span, the bay {nm}. The curve belongs to this place, so keep the order 1, 2, 3 from the tower; the other half of the span uses the same three pieces turned by 180 degrees. Static mesh; it does not swing.")
def cable1(seed): return cable_piece(seed, 0)
def cable2(seed): return cable_piece(seed, 1)
def cable3(seed): return cable_piece(seed, 2)

LCY = lambda z: 2.16 - .30 * np.clip(z / 7.6, 0, 1)          # centre of a tower leg, its depth and width at the height z
LWX = lambda z: 2.06 - .72 * np.clip(z / 7.6, 0, 1); LWY = lambda z: 1.36 - .46 * np.clip(z / 7.6, 0, 1)
FX, FY, FZ = TD - .50, 6.10, -3.0; PO = 0.                  # pier under the deck: a little shorter than the tower, the flanges of the main stand free in front of it
def pier(b, ctx, z0, z1, seed, holes=False, yp=YP):
    n = max(2, int(round((z1 - z0) / .44))); zs = [round(z0 + i * (z1 - z0) / n, 4) for i in range(n + 1)]; q = PR + .13; xm = XS
    H = {} 
    if holes:                                                # the main passes through the pier; seen from -X (side l) u runs from +Y to -Y
        bad = lambda uc: [(uc - math.sqrt(max((PR + .30) ** 2 - min(abs(a - ZP), abs(c - ZP), 0 if a < ZP < c else 9) ** 2, 0)), uc + math.sqrt(max((PR + .30) ** 2 - min(abs(a - ZP), abs(c - ZP), 0 if a < ZP < c else 9) ** 2, 0)), a, c) for a, c in zip(zs[:-1], zs[1:]) if a < ZP + PR + .28 and c > ZP - PR - .28]; H = dict(r=bad(FY / 2 + yp), l=bad(FY / 2 - yp))
    ashlar(b, xm - FX / 2, xm + FX / 2, -FY / 2, FY / 2, zs, seed, .75, 1.25, holes=H, depth=.32, core=False, moss=.22, spacing=.20, amp=.009, chips=.026, rr=.026, dome=.022)
    for s in (-1, 1): fr = frame((xm, s * FY / 2, 0), (0, s, 0)); fill(b, fr, (-FX / 2 + .1, FX / 2 - .1, z0 + .004, z1 - .004), -.20); fr = frame((xm + s * FX / 2, 0, 0), (s, 0, 0)); u = s * yp; [fill(b, fr, r, -.20) for r in (((-FY / 2 + .1, FY / 2 - .1, z0 + .004, z1 - .004),) if not holes else ((min(u - .5, u + .5) - 0, max(u - .5, u + .5), z0 + .004, ZP - .5), (-FY / 2 + .1, min(u - .5, u + .5), z0 + .004, z1 - .004), (max(u - .5, u + .5), FY / 2 - .1, z0 + .004, z1 - .004)))]
    ctx.hbox(xm - FX / 2, xm + FX / 2, -FY / 2, FY / 2, z0, z1); return zs
def shutter_panel(b, fr, u, v, w, h, seed):
    """Closed louvred shutter in a frame, for a blind window of the tower leg."""
    [tb(b, fr, *q, .0, .055, P_DEEP, key_seed(seed, i), g, checks=0, r=.004) for i, (q, g) in enumerate((((u - w / 2, u - w / 2 + .07, v, v + h), "v"), ((u + w / 2 - .07, u + w / 2, v, v + h), "v"), ((u - w / 2 + .07, u + w / 2 - .07, v, v + .08), "u"), ((u - w / 2 + .07, u + w / 2 - .07, v + h - .08, v + h), "u"), ((u - w / 2 + .07, u + w / 2 - .07, v + h * .5 - .035, v + h * .5 + .035), "u")))]
    F = fr[1]
    for a, c in ((v + .08, v + h * .5 - .035), (v + h * .5 + .035, v + h - .08)):
        n = max(3, int((c - a) / .062))
        for i in range(n): z = a + (i + .5) * (c - a) / n; p = at(fr, u, z, .026); t = math.radians(38); R = np.stack([F[:, 0], F[:, 1] * math.cos(t) - F[:, 2] * math.sin(t), F[:, 1] * math.sin(t) + F[:, 2] * math.cos(t)], 1); lobox(b, (w - .13, .060, .010), p, R, P_DEEP, key_seed(seed, "l", i, a), .0004, .5)
    tb(b, fr, u - w / 2 + .02, u + w / 2 - .02, v + .02, v + h - .02, -.02, .004, STOVE, 5, checks=0, r=0); [lobox(b, (.10, .022, .03), at(fr, u - s * (w / 2 - .03), v + q, .060), F, IRON, 6, .0003, .8) for s in (-1, 1) for q in (.18, h - .18)]
def oval_lamp(b, p, n, seed):
    """Oval bulkhead lamp behind an iron grid."""
    n = unit(n); s = np.cross(UP, n); R = np.stack([s, UP, n], 1); t = np.arange(25) * 2 * math.pi / 24; ov = lambda k, d: np.array([p + R @ V(math.cos(a) * .105 * k, math.sin(a) * .175 * k, d) for a in t]); slab_grid(b, np.array([ov(1.16, 0.), ov(1.16, .045), ov(1.0, .055)])[:, ::-1], .006, GIRON, seed, grime=.6)
    G = np.array([ov(math.cos(q), .045 + .085 * math.sin(q)) for q in np.linspace(0, math.pi / 2 - .12, 6)]); slab_grid(b, G[:, ::-1], .004, GLOW, seed + 1, grime=.1); [tube(b, [p + R @ V(.105 * 1.04 * c * math.cos(q), .175 * 1.04 * d_ * math.cos(q), .05 + .10 * math.sin(q)) for q in np.linspace(0, math.pi, 13)], .006, GIRON, 6, 5) for c, d_ in ((1, 0), (0, 1), (.8, .6), (.8, -.6))]
def tower(seed, sg=1):
    yp = sg * YP; ctx = Ctx(seed); b = ctx.b; zs = pier(b, ctx, FZ, -.34, key_seed(seed, "f"), True, yp); xm = XS
    for s in (-1, 1):                                        # iron collars where the main goes in and out
        ring_stone_flat(b, (V(xm + s * FX / 2, yp, ZP), s), key_seed(seed, "cs", s))
    main_pipe(b, (-TD - PO, yp, ZP), (PO, yp, ZP), key_seed(seed, "m")); flange(b, (PO, yp, ZP), (1, 0, 0), PR, FR_, 5); flange(b, (-TD - PO, yp, ZP), (-1, 0, 0), PR, FR_, 6)
    # covering stones of the pier: the road between the legs, the legs stand on them
    for i, (y0, y1) in enumerate(((-FY / 2 - .08, -1.02), (-1.02, 1.02), (1.02, FY / 2 + .08))):
        X_ = np.linspace(-TD, 0, 4); ledge_stones(b, X_, y0 + .003, y1 - .003, key_seed(seed, "ld", i), z0=-.34, z1=.0 if i != 1 else -.004, moss=.15)
    ctx.hbox(-TD, 0, -FY / 2 - .08, FY / 2 + .08, -.34, 0.)
    zt = 7.62; n = 17; E_ = np.linspace(0, zt, n + 1)
    for s in (-1, 1):
        for i, (a, c) in enumerate(zip(E_[:-1], E_[1:])):
            z = (a + c) / 2; g = .11 if a < .85 else 0.; wx, wy, yc = LWX(z) + g, LWY(z) + g, s * LCY(z); m = 2 if wx > 1.5 or i % 2 == 0 else 1; K = dict(r=.026, amp=.008, chips=.024, moss=.20 if a < 2 else .10, grime=.5)
            if i % 2: [hew(b, (wx - .002, wy / 2 - .008, c - a - .010), (xm, yc + e * wy / 4, z), I3, LIME, key_seed(seed, s, i, e), **K) for e in (-1, 1)]
            else: [hew(b, (wx / 2 - .008, wy - .002, c - a - .010), (xm + e * wx / 4, yc, z), I3, LIME, key_seed(seed, s, i, e), **K) for e in (-1, 1)]
            bx(b, FL, xm - wx / 2 + .06, xm + wx / 2 - .06, yc - wy / 2 + .06, yc + wy / 2 - .06, a - .02, c + .02, GRIT, 3, r=0, grime=.95)          # reaches into the next course, so that no two faces lie in one plane
        yt = s * LCY(zt); hew(b, (LWX(zt) + .26, LWY(zt) + .26, .17), (xm, yt, zt + .085), I3, LIME, key_seed(seed, "cp", s), r=.03, amp=.006, chips=.024, moss=.3, grime=.55); zc_ = zt + .17
        for z0, z1 in ((0, .85), (.85, zc_)): a0, a1 = (z0, z1); g = .055 if z0 == 0 else 0; ctx.hulls.append([(xm + e * (LWX(z) / 2 + g), s * LCY(z) + f * (LWY(z) / 2 + g), z) for z in (a0, a1) for e in (-1, 1) for f in (-1, 1)])
        # iron housing of the saddle, open towards both cables
        ys = s * float(cy(XS)); [lobox(b, (1.10, .030, .72), (xm, ys + e * .20, zc_ + .40), X3, GIRON, key_seed(seed, "hs", s, e), .0005, .6) for e in (-1, 1)]; lobox(b, (1.24, .62, .045), (xm, ys, zc_ + .022), X3, GIRON, key_seed(seed, "hb", s), .0005, .7); [rivets(b, [(xm + q, ys + e * .215, zc_ + v) for q in np.linspace(-.50, .50, 9) for v in (.09, .71)], (0, e, 0), .012, 5) for e in (-1, 1)]
        [lobox(b, (.10, .36, ZT - CR - .02 - zc_ - .5 * SL * abs(u) ** 1.4 - .045), (xm + u, ys, zc_ + .045 + (ZT - CR - .02 - zc_ - .5 * SL * abs(u) ** 1.4 - .045) / 2), X3, GIRON, key_seed(seed, "sd", s, u), .0004, .7) for u in (-.36, -.12, .12, .36)]
        slab_grid(b, np.array([[(xm + u, ys + v, zc_ + .80 + .16 * (1 - abs(u) / .66)) for v in (-.30, .30)] for u in np.linspace(-.66, .66, 7)]), .012, PATINA, key_seed(seed, "hc", s), grime=.4, swap=True); [prism(b, ccw([(-.58, 0), (.58, 0), (0, .145)]), (V(xm, ys + e * .20 + (.012 if e > 0 else -.012 + .024), zc_ + .765), np.stack([V(1, 0, 0), UP, V(0, -1, 0)], 1)), .024, GIRON, 7) for e in (-1, 1)]
        ctx.hbox(xm - .62, xm + .62, ys - .31, ys + .31, zc_, zc_ + .95)
        x = np.r_[np.linspace(-TD, XS - .30, 6), np.linspace(XS - .2, XS + .2, 7), np.linspace(XS + .30, 0, 6)]; z = np.where(x > XS, cz(x), ZT + SB_ * (x - XS)) - .063 * np.exp(-((x - XS) / .22) ** 2); yq = np.where(x > XS, cy(x), by(-TD - x)); tube(b, np.stack([x, s * yq, z], 1), CR, BLACKP, 14, key_seed(seed, "cb", s), caps=False, grime=.7)
        for x_, d in ((xm + .72, 1), (xm - .72, -1)): p = V(x_, s * float(cy(x_) if d > 0 else by(-TD - x_)), float(cz(x_) if d > 0 else ZT + SB_ * (x_ - XS))); lathe(b, [(CR - .004, -.05), (CR + .030, -.045), (CR + .030, .045), (CR - .004, .05)], p, unit(V(d, 0, -SL if d > 0 else -SB_)), 16, GIRON, 8, grime=.6)
    for z, h in ((3.30, .36), (6.70, .30)): hw = LCY(z) - LWY(z) / 2 + .10; [ibar(b, [(xm + e * .42, y, z) for y in np.linspace(-hw, hw, 9)], (1, 0, 0), h, .16, key_seed(seed, "tb", z, e), .012, .016, GIRON, .24, .011, heads=(-1, 1)) for e in (-1, 1)]; [ts(b, (xm - .42, y, z - h / 2 + .03), (xm + .42, y, z - h / 2 + .03), .05, .05, GIRON, key_seed(seed, "tt", z, y), checks=0, r=.002) for y in np.linspace(-hw + .4, hw - .4, 4)]; ctx.hbox(xm - .50, xm + .50, -hw, hw, z - h / 2, z + h / 2)
    hw = LCY(5.) - LWY(5.) / 2 + .06
    for e in (-1, 1):
        for s in (-1, 1): lbar(b, V(xm + e * .42, -s * hw, 3.52), V(xm + e * .42, s * hw, 6.52), .075, .010, V(e, 0, 0), key_seed(seed, "xb", e, s), GIRON)
        lathe(b, [(0, -.014), (.13, -.014), (.13, .014), (0, .014)], (xm + e * .43, 0, 5.02), (1, 0, 0), 20, GIRON, 6, grime=.6)
    # the land side of the leg away from the main: shutter, lamp and copper pipes (concept picture); on the far bank lamp and climbing irons only
    g = -sg; zq = 2.35; sl = (LWX(1.) - LWX(5.)) / 8; fr = lambda y, z: (V(xm - LWX(z) / 2 - .012, y, z), np.stack([V(0, -1, 0), unit(V(sl, 0, 1)), np.cross(V(0, -1, 0), unit(V(sl, 0, 1)))], 1)); Fl = fr(g * (LCY(2.9) - .42), 2.95); oval_lamp(b, Fl[0] + Fl[1][:, 2] * .004, Fl[1][:, 2], 5)
    if sg > 0:
        Fq = fr(-LCY(zq), zq); shutter_panel(b, Fq, .10, -.62, .52, 1.24, key_seed(seed, "sh")); [tb(b, Fq, .10 - .36, .10 + .36, a, c, -.10, .050, LIME, 8, checks=0, r=.014, wear=.004, step=.3) for a, c in ((-.76, -.64), (.64, .80))]
        for k, y in enumerate((-1.60, -1.67)):
            pt = lambda z, o=.045: V(xm - LWX(z) / 2 - o - (.055 if z < .85 else 0), y, z); P_ = [V(xm - LWX(.3) / 2 - .10, y, .015)] + [pt(z) for z in (.4, .8, .95, 2., 3., 4., 5., 6., 7., 7.5)] + [V(xm - LWX(7.6) / 2 - .19, y, 7.62), V(xm - LWX(7.6) / 2 - .19, y, 7.80 + k * .07), V(xm - .50, y, 7.86 + k * .07)]; tube(b, P_, .020, COPPER, 10, key_seed(seed, "cu", k), grime=.5)
        for z in (1.2, 2.7, 4.2, 5.7): lobox(b, (.05, .18, .030), V(xm - LWX(z) / 2 - .022, -1.635, z), X3, BRASS, 6, .0003, .6)
    else:
        for z in np.arange(.50, 7.6, .32): x = xm - LWX(z) / 2 - (.055 if z < .85 else 0); y = LCY(z) + .16; tube(b, [(x + .04, y - .16, z), (x - .13, y - .16, z), (x - .15, y - .14, z), (x - .15, y + .14, z), (x - .13, y + .16, z), (x + .04, y + .16, z)], .012, IRON, 7, 5)
    return udone(ctx, pivot="edge of the tower towards the gorge on the centre line, z = 0 on the paving; the span starts here and runs to +X", connections=[("span", (0, 0, 0), (1, 0, 0)), ("land", (-TD, 0, 0), (-1, 0, 0)), ("pipe span", (PO, yp, ZP), (1, 0, 0)), ("pipe land", (-TD - PO, yp, ZP), (-1, 0, 0)), ("pier", (XS, 0, FZ), (0, 0, -1)), ("light", tuple(Fl[0] + Fl[1][:, 2] * .3), tuple(Fl[1][:, 2]))], view=dict(az=-114, eye=1.8, fill=.95, ground_z=FZ), close=dict(at=(xm - .9, -1.9, 2.3), az=-160, pitch=2, dist=3.6), notes="Tower of the long pipe bridge for the " + ("near" if sg > 0 else "far") + " bank: two tapering limestone legs 7.8 m high, tied by riveted girders, iron saddle housings with copper covers 8.4 m above the boards, pier 3 m deep under the walkway through which the water main passes. " + ("The land side of one leg has a closed shutter, an oval lamp and two copper pipes. The far bank needs PipeBridge_Long_TowerFarBank." if sg > 0 else "Stands turned by 180 degrees; its main lies on the other side, so that it meets the main of the span. Oval lamp and climbing irons on the land side."))
def tower_far(seed): return tower(seed, -1)
def ring_stone_flat(b, w, seed):
    """Round collar of cut stones and an iron ring in the wall round the main."""
    (c, s) = w; F = (c, np.stack([V(0, s, 0), UP, V(s, 0, 0)], 1)); arch_ring(b, (c + F[1][:, 2] * .035, F[1]), PR + .05, PR + .34, .36, 12, seed, 0., 2 * math.pi, moss=.2); lathe(b, [(PR - .004, 0), (PR + .10, 0), (PR + .10, .055), (PR - .004, .070)], c + F[1][:, 2] * .03, F[1][:, 2], 40, GIRON, seed + 1, grime=.7)
def pier_foot(seed):
    ctx = Ctx(seed); b = ctx.b; pier(b, ctx, FZ - 4., FZ, key_seed(seed, "f")); zz = FZ - 4.
    return udone(ctx, module=(0, 0, 4.), pivot="the same as the tower: edge towards the gorge on the centre line, z = 0 on the paving; the piece hangs from -3 to -7 m", connections=[("top", (XS, 0, FZ), (0, 0, 1)), ("bottom", (XS, 0, zz), (0, 0, -1))], view=dict(az=-115, eye=1.8, fill=1.0, ground_z=zz), notes="4 m of pier for a tower that stands lower on the rock. Pieces can be stacked: join top to bottom.")
BSL = 15.25                                                  # length of the back stay along the ground; the socket stands 0.75 m in front of the block
def back_stay(seed):
    ctx = Ctx(seed); b = ctx.b
    for s in (-1, 1):
        A0, A1 = V(0, s * by(0.), ZB0), V(-BSL, s * by(BSL), ZB0 - SB_ * BSL); n = 24; t = np.linspace(0, 1, n)[:, None]; tube(b, A0 + (A1 - A0) * t, CR, BLACKP, 14, key_seed(seed, "c", s), caps=True, grime=.7); d = unit(A1 - A0); [lathe(b, [(CR - .003, -.035), (CR + .010, -.033), (CR + .010, .033), (CR - .003, .035)], A0 + (A1 - A0) * q, d, 14, IRON, 7, grime=.8) for q in np.linspace(.08, .92, 8)]
        ctx.hulls.append([tuple(A + V(0, g, v)) for A in (A0, A1) for g in (-.06, .06) for v in (-.06, .06)])
    return udone(ctx, pivot="land edge of the tower on the centre line, z = 0 on the paving; the cables run down to -X", connections=[("tower", (0, 0, 0), (1, 0, 0)), ("anchor", (-16., 0, 0), (-1, 0, 0))], view=dict(az=-75, eye=2.0, fill=1.25, ground_z=-.30, ground=False), notes="The two back stays from the saddles down to the anchor block, 16 m along the ground. They pass outside the handrails of two approach bays of 8 m. The same piece serves both banks.")
def anchor(seed, sg=1):
    """Two stone anchor blocks beside the path, 3.2 m long; the main passes through one of them."""
    yp = sg * YP; ctx = Ctx(seed); b = ctx.b; L_ = 3.2; XF = -.25; xb_ = (XF - L_) / 2; hl = (L_ + XF) / 2; zf_ = ZB0 - SB_ * (16. - XF); zs = [round(-2.4 + .44 * i, 3) for i in range(9)]; ZC_ = zs[-1]; dz = lambda a, c: 0 if a < ZP < c else min(abs(a - ZP), abs(c - ZP))
    for s in (-1, 1):
        y0, y1 = (1.16, 3.00) if s > 0 else (-3.00, -1.16); hh = lambda u_: [(u_ - math.sqrt(max((PR + .30) ** 2 - dz(a, c) ** 2, 0)), u_ + math.sqrt(max((PR + .30) ** 2 - dz(a, c) ** 2, 0)), a, c) for a, c in zip(zs[:-1], zs[1:]) if a < ZP + PR + .28 and c > ZP - PR - .28]
        ashlar(b, -L_, XF, y0, y1, zs, key_seed(seed, s), .6, 1.0, holes=dict(r=hh(yp - y0), l=hh(y1 - yp)) if s == sg else None, depth=.30, core=False, moss=.28, spacing=.20, amp=.009, chips=.026, rr=.026, dome=.022)
        for a, c in ((y0, -1), (y1, 1)): fill(b, frame((xb_, a, 0), (0, c, 0)), (-hl + .1, hl - .1, zs[0] + .004, ZC_ - .004), -.20)
        ym = (y0 + y1) / 2; hw = (y1 - y0) / 2 - .1
        for g in (-1, 1):
            f_ = frame((xb_ + g * hl, ym, 0), (g, 0, 0))
            if s != sg: fill(b, f_, (-hw, hw, zs[0] + .004, ZC_ - .004), -.20)
            else: u = g * (yp - ym); [fill(b, f_, r, -.20) for r in ((-hw, hw, zs[0] + .004, ZP - .5), (-hw, hw, ZP + .5, ZC_ - .004), (-hw, u - .5, ZP - .5, ZP + .5), (u + .5, hw, ZP - .5, ZP + .5))]; ring_stone_flat(b, (V(xb_ + g * hl, yp, ZP), g), key_seed(seed, "c", g))
        ledge_stones(b, np.linspace(-L_ - .07, XF + .07, 5), y0 - .06, y1 + .06, key_seed(seed, "l", s), z0=ZC_, z1=ZC_ + .24, moss=.35); ctx.hbox(-L_, XF, y0, y1, zs[0], ZC_); ctx.hbox(-L_ - .07, XF + .07, y0 - .06, y1 + .06, ZC_, ZC_ + .24)
        e = V(16. - BSL, s * by(BSL), ZB0 - SB_ * BSL); d = unit(V(-1, 0, -SB_)); lathe(b, [(0, -.02), (CR + .012, -.02), (CR + .050, .10), (CR + .075, .30), (CR + .075, .36), (0, .36)], e - d * .02, d, 20, GIRON, key_seed(seed, "so", s), grime=.7); g = e + d * .36      # socket of the cable, eye bars into the stone, iron plate where they go in
        [ts(b, g + V(0, q * .055, 0) - d * .10, g + V(0, q * .055, 0) + d * 1.02, .025, .11, IRON, key_seed(seed, "ey", s, q), checks=0, r=.003) for q in (-1, 1)]; lathe(b, [(0, -.10), (.032, -.10), (.032, .10), (0, .10)], g + d * .06, (0, 1, 0), 12, IRON, 6); lobox(b, (.036, .46, .46), (XF + .024, s * 1.98, zf_ + .02), X3, GIRON, key_seed(seed, "pl", s), .0004, .7); [bolt(b, (XF + .042, s * 1.98 + u * .18, zf_ + .02 + v * .18), (1, 0, 0), .017, 5, IRON) for u in (-1, 1) for v in (-1, 1)]
        ctx.hulls.append([(x, s * 1.98 + g_, z + v) for x, z in ((XF, zf_), (e[0], e[2])) for g_ in (-.12, .12) for v in (-.12, .12)])
    for a, c, p, q, i in courses(L_, [.40] * 5, .55, .95, key_seed(seed, "pv"), 0, -1.0, False, 0.): hew(b, (c - a - .008, q - p - .008, .22), (-L_ + (a + c) / 2, (p + q) / 2, -.112), I3, LIME, key_seed(seed, "pv", i, p), r=.018, amp=.005, chips=.02, moss=.25, grime=.65)
    for s in (-1, 1): bx(b, FL, -L_ + .004, -.004, s * 1.085 - .070, s * 1.085 + .070, -.30, -.035, GRIT, 6, r=0, grime=.95)
    bx(b, FL, -L_ + .004, -.004, -1.12, 1.12, -.42, -.18, GRIT, 5, r=0, grime=.95); ctx.hbox(-L_, 0, -1.16, 1.16, -.42, 0)
    main_pipe(b, (-L_ - .25, yp, ZP), (0, yp, ZP), key_seed(seed, "m")); flange(b, (0, yp, ZP), (1, 0, 0), PR, FR_, 5); flange(b, (-L_ - .25, yp, ZP), (-1, 0, 0), PR, FR_, 6)
    return udone(ctx, pivot="edge of the block towards the gorge on the centre line, z = 0 on the path", connections=[("bridge", (0, 0, 0), (1, 0, 0)), ("path", (-L_, 0, 0), (-1, 0, 0)), ("pipe bridge", (0, yp, ZP), (1, 0, 0)), ("pipe land", (-L_ - .25, yp, ZP), (-1, 0, 0))], view=dict(az=-50, eye=1.7, fill=.9, ground_z=-.6), close=dict(at=(.3, -1.98, .5), az=-60, pitch=10, dist=2.8), notes="Anchor of the two back stays for the " + ("near" if sg > 0 else "far") + " bank: two limestone blocks beside a paved path, 2.4 m into the ground; the main passes through one of them. The cable sockets with their eye bars belong to this piece." + ("" if sg > 0 else " Stands turned by 180 degrees; its main lies on the other side than in the near one."))
def anchor_far(seed): return anchor(seed, -1)
def approach(seed):
    """Deck bay on two iron trestles with stone footings, for the ground between tower and anchor."""
    ctx = Ctx(seed); b = ctx.b; deck(b, 8., key_seed(seed, "d"), hang=False); main_run(b, 8., key_seed(seed, "m")); deck_hulls(ctx, 8.); zf = -3.05
    for i, x in enumerate((2., 6.)):
        zt = -.92; F = [(-1.05, -1.40), (2.42, 2.62)]
        ibar(b, [(x, y, zt - .13) for y in np.linspace(-1.30, 2.66, 9)], (1, 0, 0), .26, .16, key_seed(seed, "hb", i), .010, .014, GIRON, .26, .010, heads=(-1,)); [ts(b, (x + e * .0, y, zt), (x + e * 1.0, y, -.47), .06, .06, GIRON, key_seed(seed, "dg", i, e, y), up=(0, 1, 0), checks=0, r=.002) for e in (-1, 1) for y in (-.92, .92)]
        for y0, y1 in F:
            for e in (-1, 1): lbar(b, V(x + e * .02, y0, zt - .26), V(x + e * .34, y1, zf), .10, .012, V(0, 1 if y1 > y0 else -1, 0), key_seed(seed, "lg", i, e, y0), GIRON)
            for q in (.35, .72): c0 = V(x, y0 + (y1 - y0) * q, zt - .26 + (zf - zt + .26) * q); w = .02 + .32 * q; ts(b, c0 - V(w, 0, 0), c0 + V(w, 0, 0), .05, .012, GIRON, key_seed(seed, "lt", i, q, y0), checks=0, r=.001)
            hew(b, (1.05, .74, .55), (x, y1, zf - .265), I3, LIME, key_seed(seed, "ft", i, y0), r=.035, amp=.010, chips=.03, moss=.4, grime=.6); lobox(b, (.86, .30, .02), (x, y1, zf + .008), X3, GIRON, 5, .0003, .7); [bolt(b, (x + e * .40, y1 + g * .10, zf + .018), UP, .013, 5, IRON) for e in (-1, 1) for g in (-1, 1)]; ctx.hbox(x - .53, x + .53, y1 - .37, y1 + .37, zf - .54, zf + .01); ctx.hulls.append([(x + e * w, y + g, z) for (y, z, w) in ((y0, zt - .24, .06), (y1, zf, .38)) for e in (-1, 1) for g in (-.06, .06)])
        for a, c in (((F[0][0] - .10, zt - .55), (F[1][1] - .05, zf + .35)), ((F[1][0] + .05, zt - .55), (F[0][1] + .05, zf + .35))): rod(b, (x, *a), (x, *c), .013, IRON, key_seed(seed, "tr", i, a[0]), 8)
        lathe(b, [(0, -.02), (.09, -.02), (.09, .02), (0, .02)], (x, .66, (zt - .55 + zf + .35) / 2), (1, 0, 0), 14, GIRON, 5, grime=.6); ctx.hbox(x - .08, x + .08, -1.30, 2.66, zt - .26, zt)
    # copper loops over the joint of the main
    for k in range(4): y = YP - .16 + k * .105; h = ZP + math.sqrt(max((PR + .02) ** 2 - (y - YP) ** 2, 0)); tube(b, spline([(3.50, y, h), (3.52, y, h + .14), (3.62, y, h + .26), (4.0, y, h + .30), (4.38, y, h + .26), (4.48, y, h + .14), (4.50, y, h)], 22), .019, COPPER, 10, key_seed(seed, "lp", k), grime=.45); [lathe(b, [(0, 0), (.036, 0), (.036, .022), (.026, .030), (.026, .05), (0, .05)], (q, y, h - .010), UP, 12, BRASS, 5) for q in (3.50, 4.50)]
    return udone(ctx, module=(8., 0, 0), pivot="start of the bay on the centre line, z = 0 on the boards", connections=dcon(8.), view=dict(az=-140, eye=.6, fill=.8, ground_z=zf - .3), close=dict(at=(4., 1.9, -.1), az=150, pitch=18, dist=2.6), notes="Deck bay for the slope between tower and anchor: the same deck and main as in the span, on two riveted iron trestles with stone footings 3.05 m below the boards. Copper loops lead over the joint of the main. On uneven ground let the footings sink in.")
