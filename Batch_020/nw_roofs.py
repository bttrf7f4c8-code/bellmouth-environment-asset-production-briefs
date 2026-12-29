"""ORRA-0521 to 0523 and 1021 to 1023: clay gable, standing seam and hipped roofs, narrow and wide."""
from nw_base import *

# ---------------------------------------------------------------- 0521 steep gable roof for the 3 m plot
NL, ND, NT, NF, NZ = 2.375, 3.0, tand(52), .24, .13       # bay along x, span, slope, foot of the slope inside the wall face, height of the foot
NC = 1 / math.sqrt(1 + NT * NT); NCL = (ND / 2 - NF) / NC; NZR = NZ + (ND / 2 - NF) * NT; NRIDGE = NZR + DECK / NC + .01
nz = lambda y: NZ + (y - NF) * NT                          # underside of the boarding
def steep_half(seed, x0, x1, raf, moss, hair=0.):
    """Front slope with its half of the valley gutter behind a low stone kerb."""
    b = Buf(); W = x1 - x0; pl = Plane((x0, NF, NZ), (1, 0), (0, 1), NT); fr = cov(pl); boards(b, fr, 0, W, .0, NCL - .015, -.036, -.006, "u", key_seed(seed, "bd"), .15, .21, .0015, cheap=True, grime=.5); rafters(b, fr, [x - x0 for x in raf], .02, NCL - .05, seed, .035, .10)
    roofing(b, fr, rect(0, W, -.055, NCL - .03), "plain", key_seed(seed, "ti"), moss, .035)
    n = max(1, int(round(W / .60))); r = np.random.default_rng(seed); e = np.r_[0, W * np.arange(1, n) / n + r.uniform(-.05, .05, n - 1), W]
    for k in range(n): hew(b, (e[k + 1] - e[k] - .005, .105, .20), (x0 + (e[k] + e[k + 1]) / 2, .0545, .098 + r.uniform(-.002, .002)), I3, LIME, key_seed(seed, "kb", k), r=.014, amp=.003, chips=.012, grime=.6, moss=.35)
    tb(b, FL, x0, x1, .108, .30, .0, .062, TIMBER, key_seed(seed, "pl"), step=1.2, checks=1); drape(b, FL, x0, x1, .100, NF + .075, .070, LEAD, key_seed(seed, "gu"), nu=max(3, int(W / .2)), nv=9, amp=.004, wet=.35, grime=.6, moss=.15, fn=lambda X, Y: .085 * np.clip((.125 - Y) / .025, 0, 1) + NT * np.clip(Y - NF + .015, 0, 1))
    if hair:                                                # meet_ends would pair a tile corner that lies on the bay line by chance with the corner of another tile: keep the tiles clear of it
        V, F, _, _, M = b.arrays(); q = F[M == b.mats.index(CLAY)]; clay = np.zeros(len(V), bool); clay[q[q >= 0]] = True; n = 0
        for k, v in enumerate(b.V):
            c = clay[n:n + len(v)]; n += len(v); x = v[:, 0].copy(); x[c & (abs(x - x1) < hair)] = x1 - hair; x[c & (abs(x - x0) < hair)] = x0 + hair; b.V[k] = np.c_[x, v[:, 1:]]
    return b
def steep_bay(seed):
    ctx = Ctx(seed); b = ctx.b; raf = [NL / 12 + NL / 6 * k for k in range(6)]
    for s in (0, 1): h = steep_half(key_seed(seed, s), 0, NL, raf, (.18, .50)[s], .0025); b.merge(h if s == 0 else turned(h, NL, ND))
    for k, x in enumerate(raf):                             # collar on every pair: no purlins in a roof this narrow
        z = .98; y = NF + (z + .05 - NZ) / NT + .02; tb(b, FL, x + .037, x + .080, y - .03, ND - y + .03, z - .05, z + .05, TIMBER, key_seed(seed, "co", k), "v", checks=1, step=.4, fix=(y + .05, ND - y - .05)); [bolt(b, (x + .080, q, z), (1, 0, 0), .010, k) for q in (y + .05, ND - y - .05)]
    tb(b, FL, 0, NL, ND / 2 - .018, ND / 2 + .018, NZR - .24, NZR + .01, TIMBER, key_seed(seed, "rb"), step=1.); ridge(ctx, (0, ND / 2, NRIDGE), (NL, ND / 2, NRIDGE), "clay", NT)
    for s in (-1, 1): ts(b, (0, ND / 2 + s * .112, NRIDGE - .112 * NT - .010), (NL, ND / 2 + s * .112, NRIDGE - .112 * NT - .010), .045, .035, PLASTER, key_seed(seed, "mo", s), checks=0, wear=.004, r=.010, step=.25, moss=.3)
    for pl in two_planes(-NF, NZ, NT, 0, NL, ND): slab_hull(ctx, pl, rect(0, NL, 0, NCL))
    ctx.hbox(0, NL, 0, .30, 0, .19); ctx.hbox(0, NL, ND - .30, ND, 0, .19)
    return done(ctx, module=(NL, 0, 0), tiles=("x",), pivot="front left corner of the bay: x = 0 on the bay line, y = 0 on the outer face of one side wall, z = 0 on the wall head", connections=bay_points(NL) + [("ridge", (0, ND / 2, NRIDGE), (-1, 0, 0)), ("valley", (0, 0, .07), (0, -1, 0))], view=dict(az=-46, eye=3.2, ground_z=-1.4), close=dict(at=(1.1, .3, .5), az=-62, pitch=26, dist=2.2),
        notes="Bay for a house 3.0 m wide whose gable faces the street; the ridge runs away from the street. 52 degrees, flat clay tiles, rafter pairs every 0.40 m with a collar each, no purlins. Repeats every 2.375 m along +X; four bays cover the 9.5 m of ORRA-0507. Stone kerb and lead gutter on each side wall: next to a neighbour of the same kind the two gutters share the wall line, on a free side the kerb is the finished edge. Collars at 0.98 m, so nobody stands upright without the wall ring (ORRA-0521 KneeWall).")
def steep_gable(seed):
    """Stepped gable, 0.30 m thick, rising above the tiles."""
    ctx = Ctx(seed); b = ctx.b; g = frame((0, 0, 0), (-1, 0, 0)); cf = gable_colour(seed); T_ = .30; sw = .375; c = (-ND / 2, .74); w0 = .008; top = [nz(max(sw * (k + 1), NF)) + .24 for k in range(3)] + [nz(sw * 3.4) + .24]
    for k in (0, 1):                                      # two outer steps on both sides, plain sheets
        for a in (sw * k, ND - sw * (k + 1)): surf(ctx, g, -a - sw, -a, 0, top[k], [], PLASTER, .005, .2, cf, w=w0, ends=False)
    x2, x3 = sw * 2, sw * 3; star_wall2(b, g, [(-x2, 0), (-x2, top[2]), (-x3, top[2]), (-x3, top[3]), (-ND + x3, top[3]), (-ND + x3, top[2]), (-ND + x2, top[2]), (-ND + x2, 0)], c, .40, w0, PLASTER, cf, .005, 6, seed)
    fi = frame((T_, 0, 0), (1, 0, 0)); star_wall(b, fi, [(.0, 0), (ND, 0), (ND, .10), (ND / 2, NZR + .05), (0, .10)], (ND / 2, c[1]), .40, 0., PLASTER, cf, .003, 4, seed)
    lp = [(c[0] + .40 * math.cos(t), c[1] + .40 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 48, endpoint=False)]; tunnel(b, g, lp, w0, -T_, LIME); ring_stones(b, g, c, seed)
    for k in range(4):                                    # bodies of the steps above the tiles, with coping stones
        y0, y1 = (sw * k, sw * (k + 1)) if k < 3 else (sw * 3, ND - sw * 3); lo = max(0., nz(y0) - .10) if y0 > NF else 0.
        for m in ((0,) if k == 3 else (0, 1)):
            a, e = (y0, y1) if m == 0 else (ND - y1, ND - y0); bx(b, FL, -w0 + .003, T_, a + (.0 if k == 3 or m == 0 else -.0), e, lo, top[k] - .002, PLASTER, key_seed(seed, "st", k, m), r=0, grime=.45)
            o0, o1 = ((.05, -.004) if m == 0 else (-.004, .05)) if k < 3 else (.05, .05); hew(b, (T_ + .11, e - a + o0 + o1, .075), (T_ / 2, (a - o0 + e + o1) / 2, top[k] + .036), I3, LIME, key_seed(seed, "cp", k, m), r=.014, amp=.004, chips=.014, grime=.6, moss=.35); ctx.hbox(0, T_, a, e, 0 if k < 1 else lo, top[k] + .07)
    lathe(b, [(.10, 0), (.10, .035), (.055, .055), (.045, .10), (.085, .15), (.105, .21), (.088, .27), (.035, .305), (0, .31)], (T_ / 2, ND / 2, top[3] + .070), n=16, mat=LIME, seed=3, grime=.6, moss=.35)
    for m in (0, 1): y = .10 if m == 0 else ND - .10; hew(b, (.20, .24, .17), (.05, y, -.02), I3, LIME, key_seed(seed, "kn", m), r=.022, amp=.004, chips=.014, grime=.6, moss=.2)
    zb = 1.47; tb(b, FL, -.86, .62, ND / 2 - .065, ND / 2 + .065, zb - .08, zb + .08, TIMBER, key_seed(seed, "ho"), "u", checks=2, step=.25, r=.014, fix=(-.75,)); [bx(b, FL, x - .02, x + .02, ND / 2 - .072, ND / 2 + .072, zb - .087, zb + .087, IRON, 5, r=.003, grime=.8) for x in (-.80, -.55)]      # hoist beam
    ring(b, (-.68, ND / 2, zb - .115), .030, .008, (0, 1, 0), IRON, 5, 12, 6); f = frame((-.68, ND / 2 + .022, zb - .265), (0, 1, 0)); lathe(b, [(0, 0), (.022, 0), (.085, .001), (.092, .006), (.080, .014), (.080, .030), (.092, .038), (.085, .043), (.022, .044), (0, .044)], (-.68, ND / 2 - .022, zb - .265), (0, 1, 0), 18, IRON, 6, grime=.7)
    for s in (-1, 1): sweep(b, [(-.68, ND / 2 + s * .034, zb - .30), (-.68, ND / 2 + s * .034, zb - .19), (-.68, ND / 2, zb - .135)], .030, .007, (1, 0, 0), IRON, 7, .8)
    sweep(b, [(-.68, ND / 2 + q, zb - .365 - z) for q, z in ((0, 0), (0, .05), (.026, .09), (.030, .125), (.004, .150), (-.026, .135), (-.032, .110))], .012, .012, (1, 0, 0), IRON, 8, .8); sweep(b, [(-.68, ND / 2 - .034, zb - .30), (-.68, ND / 2, zb - .365), (-.68, ND / 2 + .034, zb - .30)], .022, .006, (1, 0, 0), IRON, 9, .8)
    for pl in two_planes(-NF, NZ, NT, 0, NL, ND)[:1]: fr = cov(pl); s = Buf(); drape(s, fr, T_ - .01, T_ + .13, .02, NCL - .02, .058, LEAD, key_seed(seed, "fl"), nu=3, nv=12, amp=.007); b.merge(s); s = Buf(); fr2 = cov(Plane((NL, ND - NF, NZ), (-1, 0), (0, -1), NT)); drape(s, fr2, NL - T_ - .13, NL - T_ + .01, .02, NCL - .02, .058, LEAD, key_seed(seed, "f2"), nu=3, nv=12, amp=.007); b.merge(s)
    return done(ctx, module=None, pivot="same corner as the bay it closes: x = 0 on the bay line, z = 0 wall head", connections=[("bay", (0, 0, 0), (1, 0, 0)), ("round_window", (0, ND / 2, c[1]), (-1, 0, 0))], view=dict(az=-140, eye=2.6, ground_z=-1.4), close=dict(at=(-.1, 1.5, 1.3), az=-155, pitch=6, dist=2.4),
        notes="Stepped gable for the narrow roof, 0.30 m thick, plastered, with stone copings and a hoist beam. It stands inside the first bay (x = 0 to 0.30). The round opening is 0.80 m and takes the round window ORRA-0051; it is empty without it. For the back of the house turn the piece by 180 degrees and put it at (9.5, 3, 0).")
KN = 1.50                                                  # height of the wall ring for ORRA-0507
def steep_ring(seed):
    ctx = ring_wall(seed, 3., 9.5, KN, front=[(1.5, .95, .42, .82)], back=[(1.0, .70, .42, .70)], paint=P_SAGE, plates=(.45, 2.55))
    return done(ctx, module=None, pivot="front left corner of the plan of ORRA-0507: x = 0, y = 0 front wall face, z = 0 on its wall head", connections=[("house", (0, 0, 0), (0, 0, -1)), ("roof_bay", (3., 0, KN), (0, 0, 1))], view=dict(az=-72, eye=3.4, ground_z=-1.4), close=dict(at=(1.5, 0, .7), az=-66, pitch=8, dist=2.2),
        notes=f"Wall ring 3 x 9.5 m, {KN:.2f} m high, for the row house ORRA-0507: with it the attic under the steep roof can be entered from the stair. Set it on the wall heads at z = 3.0. The roof bays and gables go {KN:.2f} m higher, turned by +90 degrees (Blender) with their pivot on the point `roof_bay`. Side walls are blind party walls.")

# ---------------------------------------------------------------- 1021 wide gable roof with a long shed dormer
WL, WD = 7.0, 8.0
DA0, DA1, DY, DH = 2.1, 4.9, .55, 1.80                     # dormer: left and right side, front line, height of its front above the wall head (underside of the boarding)
DT = .25; DY2 = (DH - DY * DT) / (T38 - DT)                # slope of the dormer roof; line where it meets the main slope
def wide_dormer_bay(seed):
    ctx = Ctx(seed); b = ctx.b; L_ = WL; cl = (H2 + EAVE) / C38; zr = H2 * T38; pls = two_planes(EAVE, -EAVE * T38, T38, 0, L_); cy = lambda y: (y + EAVE) / C38; r = np.random.default_rng(seed); box_ = ((0, -.05), (L_, cl - .03)); rx = [.25 + .5 * k for k in range(14)]
    for s, pl in enumerate(pls):
        fr = cov(pl); parts = [rect(0, L_, 0, cl)] if s else [rect(0, DA0, 0, cl), rect(DA1, L_, 0, cl), rect(DA0, DA1, cy(DY2), cl), rect(DA0, DA1, 0, cy(DY) - .02)]
        for q, p in enumerate(parts):
            a0, a1, c0, c1 = p[0, 0], p[1, 0], p[0, 1], p[2, 1]; boards(b, fr, a0, a1, c0, min(c1, cl - .015), -.036, -.006, "u", key_seed(seed, "bd", s, q), .16, .23, .0015, cheap=True, grime=.5); roofing(b, fr, rect(a0, a1, c0 - (.05 if c0 < .01 else .0), min(c1, cl - .03)), "clay", key_seed(seed, "ti", s, q), (.20, .55)[s], .03, box=box_)
            rafters(b, fr, [x for x in rx if a0 < x < a1], c0 + .03, min(c1, cl - .045), key_seed(seed, s, q), .045, .125, 1.1); slab_hull(ctx, pl, p)
        y = .17 if s == 0 else WD - .17; tb(b, FL, 0, L_, y - .08, y + .08, 0, .10, TIMBER, key_seed(seed, "pl", s), step=1.3, checks=1); fascia(b, 0, L_, -EAVE + .012 if s == 0 else WD + EAVE - .012, -EAVE * T38 - .105, -EAVE * T38 + .045, key_seed(seed, "fa", s))
        yp = DY2 + .02 if s == 0 else 2.4; c = cy(yp); tb(b, fr, 0, L_, c - .09, c + .09, -DECK - .125 - .27, -DECK - .123, TIMBER, key_seed(seed, "pu", s), step=1.2, checks=3)      # purlin, stiffened below by an iron rod because it has no post for 7 m
        P = lambda a, w: fr[0] + fr[1] @ np.array([a, c, w]); w0 = -DECK - .395; m = w0 - .34
        for q, (e, k) in enumerate(((.42, 2.55), (L_ - .42, L_ - 2.55))): rod(b, P(e, w0 + .03), P(k, m), .013, IRON, 11 + q, 7); tb(b, fr, k - .055, k + .055, c - .055, c + .055, m, w0 + .01, TIMBER, key_seed(seed, "sp", s, q), "w", checks=0); bolt(b, P(k, m), -fr[1][:, 2], .022, 3); flat(b, (P(e, w0), np.stack([fr[1][:, 0], -fr[1][:, 1], -fr[1][:, 2]], 1)), rect(-.14, .14, -.06, .06), .006, .008, IRON, 5)
        rod(b, P(2.55, m), P(L_ - 2.55, m), .013, IRON, 17, 7)
    tb(b, FL, 0, L_, H2 - .025, H2 + .025, zr - .28, zr + .01, TIMBER, key_seed(seed, "rb"), step=1.2); ridge(ctx, (0, H2, RIDGE38), (L_, H2, RIDGE38), "clay", T38)
    for s in (-1, 1): ts(b, (0, H2 + s * .115, RIDGE38 - .115 * T38 - .012), (L_, H2 + s * .115, RIDGE38 - .115 * T38 - .012), .05, .035, PLASTER, key_seed(seed, "mo", s), checks=0, wear=.004, r=.010, step=.25, moss=.3)
    # dormer: front frame with four casements, boarded cheeks, low sheet-metal roof
    f = frame((DA0, DY, 0), (0, -1, 0)); W = DA1 - DA0; zs = DY * T38 + .20; zt = DH - .02; tb(b, f, 0, W, zs - .12, zs, -.13, .035, TIMBER, key_seed(seed, "si"), step=.6, checks=1, r=.010); tb(b, f, 0, W, zt - .13, zt, -.12, .012, TIMBER, key_seed(seed, "he"), step=.6, checks=1); xs = [.045, .7, 1.4, 2.1, W - .045]
    for k, x in enumerate(xs): tb(b, f, x - .045, x + .045, .10 if k in (0, 4) else zs - .001, zt - .13, -.115, .006, TIMBER, key_seed(seed, "po", k), "v", checks=1, step=.4)
    tb(b, f, .09, W - .09, DY * T38 - .10, zs - .12, -.10, -.03, TIMBER, key_seed(seed, "ap"), step=.6, checks=0); drape(b, f, -.02, W + .02, DY * T38 + .045, zs - .10, .008, LEAD, key_seed(seed, "l0"), nu=15, nv=3, amp=.004); fm = cov(pls[0]); drape(b, fm, DA0 - .02, DA1 + .02, cy(DY) - .20, cy(DY) + .01, .052, LEAD, key_seed(seed, "l1"), nu=15, nv=4, amp=.009)
    for k in range(4): window(ctx, f, dict(type="window", x0=xs[k] + .045, x1=xs[k + 1] - .045, z0=zs, z1=zt - .13, leaves=1, rows=2, cols=2), P_SAGE, dep=.035)
    zd = lambda y: DH + (y - DY) * DT
    for s, (x, n) in enumerate(((DA0, -1), (DA1, 1))):
        fc = frame((x, 0, 0), (n, 0, 0)); tri = np.array([(DY - .0, DY * T38 + .02), (DY, zd(DY) - .01), (DY2, zd(DY2) - .01)]) * (n, 1); strip_boards(b, fc, tri, key_seed(seed, "ch", s), .15, .21, .0, .024, moss=.12, batten=.045); strip_boards(b, frame((x, 0, 0), (-n, 0, 0)), tri * (-1, 1), key_seed(seed, "ci", s), .18, .26, .0, .020, cheap=True)
        O, R = fm; u = sorted((x - .02 * n, x + .13 * n)); drape(b, fm, u[0], u[1], cy(DY) - .05, cy(DY2) + .05, .060, LEAD, key_seed(seed, "l2", s), nu=3, nv=14, amp=.007)
        ctx.hulls.append([(x + q * .03, y, z) for q in (-1, 1) for y, z in ((DY, DY * T38), (DY, zd(DY)), (DY2, zd(DY2)))])
    pd_ = Plane((DA0 - .14, DY - .22, zd(DY - .22)), (1, 0), (0, 1), DT); fd = cov(pd_); cd = (DY2 - DY + .22) / pd_.c; Wd = W + .28; boards(b, fd, 0, Wd, .0, cd - .02, -.036, -.006, "u", key_seed(seed, "db"), .16, .22, cheap=True); rafters(b, fd, [.18 + (Wd - .36) * k / 6 for k in range(7)], .03, cd - .06, key_seed(seed, "dr"), .032, .07); seam_sheet(b, fd, 0, Wd, cd - .01, 7, key_seed(seed, "ds"))
    tb(b, fd, 0, Wd, -.008, .016, -DECK - .045, .002, TIMBER, key_seed(seed, "df"), checks=0, step=.6); [tb(b, fd, a, a + .022, .0, cd - .03, -DECK - .06, .002, TIMBER, key_seed(seed, "dv", a), "v", checks=0, step=.8) for a in (0, Wd - .022)]
    drape(b, fm, DA0 - .16, DA1 + .16, cy(DY2) - .06, cy(DY2) + .20, .060, LEAD, key_seed(seed, "l3"), nu=17, nv=4, amp=.006, fn=lambda X, Y: -.030 * np.clip((cy(DY2) + .04 - Y) / .1, 0, 1)); slab_hull(ctx, pd_, rect(0, Wd, 0, cd)); ctx.hbox(DA0, DA1, DY - .02, DY + .13, DY * T38 - .1, DH)
    return done(ctx, module=(L_, 0, 0), tiles=("x",), pivot="front left corner of the bay: x = 0 on the bay line, y = 0 on the front wall face, z = 0 on the wall head", connections=bay_points(L_) + [("gutter_front", (0, -GUT_Y, GUT_Z), (-1, 0, 0)), ("gutter_back", (L_, WD + GUT_Y, GUT_Z), (1, 0, 0)), ("ridge", (0, H2, RIDGE38), (-1, 0, 0))],
        view=dict(az=-55, eye=4.8, ground_z=-1.4), close=dict(at=(2.6, .5, 1.3), az=-70, pitch=16, dist=3.6), notes="Bay for a house 7 m wide and 8 m deep, 38 degrees, same eaves and ridge height as ORRA-0021, so the two can stand in one row. A dormer 2.8 m wide with four casements breaks the front slope. The purlins span the full 7 m between the gable walls and are stiffened by iron tie rods; rafters every 0.50 m. Both ends take the gable end ORRA-0021 GableEnd (Batch_008). Underside open and modelled.")
KW = 1.10
def wide_ring(seed):
    ctx = ring_wall(seed, 7., 8., KW, front=[(1.55, .85, .40, .50), (3.95, .85, .40, .50), (5.75, .85, .40, .50)], back=[(1.2, .85, .40, .50), (5.6, .85, .40, .50)], trims="timber", plates=(.6, 2.75, 4.85, 6.4))
    return done(ctx, module=None, pivot="front left corner of the plan of ORRA-1007: x = 0, y = 0 front wall face, z = 0 on its wall head", connections=[("house", (0, 0, 0), (0, 0, -1)), ("roof_bay", (0, 0, KW), (0, 0, 1))], view=dict(az=-52, eye=3.4, ground_z=-1.4), close=dict(at=(1.55, 0, .6), az=-66, pitch=8, dist=2.2),
        notes=f"Wall ring 7 x 8 m, {KW:.2f} m high, with a row of low windows under the eaves, for the row house ORRA-1007: with it the attic can be entered from the stair. Set it on the wall heads at z = 3.0 and the roof {KW:.2f} m higher. Side walls are blind party walls.")

# ---------------------------------------------------------------- 0522 curved sheet-metal canopy on iron brackets
CL, CRUN, CZB = 2.0, 1.30, .62                             # bay, depth from the wall face to the eave, height of the wall line above the eave
def canopy_seam(seed):
    """Bent copper sheets over boards that follow two forged brackets, 1 m apart. Origin on the wall face at the eave height."""
    ctx = Ctx(seed); b = ctx.b; t = CZB / CRUN; pl = Plane((0, -CRUN, -DECK), (1, 0), (0, 1), t); fr = cov(pl); O, R = fr; cl = CRUN / pl.c; up = lambda c: .20 * np.sin(np.pi * np.clip(np.asarray(c, float) / cl, 0, 1) ** .85); n = 12
    for k in range(n):                                    # boards bent over the brackets, one by one
        c0, c1 = cl * k / n, cl * (k + 1) / n; w0, w1 = float(up(c0)), float(up(c1)); a = math.atan2(w1 - w0, c1 - c0); box(b, (CL, math.hypot(c1 - c0, w1 - w0) - .003, .022), O + R @ np.array([CL / 2, (c0 + c1) / 2, (w0 + w1) / 2 - .013]), R @ rot("x", a), TIMBER, key_seed(seed, "b", k), r=0, grime=.55)
    seam_sheet(b, fr, 0, CL, cl - .005, 6, key_seed(seed, "s"), COPPER, up, joints=False, h=.032)
    tb(b, FL, 0, CL, -CRUN - .012, -CRUN + .016, -.085, .012, TIMBER, key_seed(seed, "fa"), checks=0, step=.6); tube(b, [O + R @ np.array([x, -.040, .004]) for x in np.linspace(0, CL, 7)], .012, COPPER, 7, 3, grime=.5)
    f = FR; zw = CZB; drape(b, f, 0, CL, zw + .01, zw + .17, .006, LEAD, key_seed(seed, "up"), nu=9, nv=3, amp=.004); drape(b, fr, 0, CL, cl - .14, cl + .012, .040, LEAD, key_seed(seed, "ap"), nu=13, nv=4, amp=.005, fn=lambda X, Y: up(Y) - .026 * np.clip((cl - .02 - Y) / .10, 0, 1)); tb(b, FL, 0, CL, -.075, -.002, zw - .19, zw - .045, TIMBER, key_seed(seed, "wl"), checks=1, step=.6, fix=(.5, 1.5)); [bolt(b, (x, -.075, zw - .12), (0, -1, 0), .014, 3) for x in (.2, 1.0, 1.8)]
    for q, x in enumerate((.5, 1.5)):                       # bracket: wall bar, bent top bar under the boards, scroll in the corner
        s = np.linspace(.02, cl - .03, 12); top = np.stack([0 * s + x, s, up(s) - .034], 1) @ R.T + O; sweep(b, top, .050, .012, (1, 0, 0), IRON, 5 + q, .7, bevel=.2); sweep(b, [(x, -.008, zw - .05), (x, -.008, -.30), (x, -.008, -.62)], .050, .012, (1, 0, 0), IRON, 6 + q, .7, bevel=.2); [bolt(b, (x, -.014, z), (0, -1, 0), .013, 4) for z in (-.56, -.12, zw - .26)]
        arm = curve((x, -.016, -.54), (x, -.20, -.10), (x, top[0, 1] - .008, top[0, 2] - .006), 14); sweep(b, arm, .032, .010, (1, 0, 0), IRON, 8 + q, .7, bevel=.2); sc = np.array(scroll(.24, 1.5, math.pi, 24, .14)); ar = np.array(arm); h = np.interp(sc[:, 0] - .38, ar[::-1, 1], ar[::-1, 2]) - sc[:, 1]; k = h[:12].argmax(); cx = np.array([x, -.38, h[k] + .008]); sweep(b, [cx + (0, u, v) for u, v in sc], .024, .009, (1, 0, 0), IRON, 9 + q, .7)          # the scroll lies on the lower bar, its tail runs up to the top bar
        ye = -.80; ze = float(np.interp(ye, top[:, 1], top[:, 2])); sweep(b, [cx + (0, -.24, 0), cx + (0, -.246, .10), (x, (cx[1] - .246 + ye) / 2, (cx[2] + .10 + ze) / 2 - .015), (x, ye, ze - .004)], .024, .009, (1, 0, 0), IRON, 9, .7)
        for y, z in ((cx[1] + sc[k, 0], cx[2] + sc[k, 1] - .004), (ye, ze - .010)): lathe(b, [(0, -.018), (.022, -.016), (.022, .016), (0, .018)], (x, y, z), (1, 0, 0), 10, IRON, 4)
        ctx.hulls.append([(x + d, y, z) for d in (-.025, .025) for y, z in ((0, -.62), (0, zw - .1), (-CRUN + .1, -.03), (-.35, -.2))])
    ss = np.linspace(0, cl, 5); [ctx.hulls.append([tuple(O + R @ np.array([x, c, float(up(c)) + w])) for x in (0, CL) for c in (c0, c1) for w in (-.03, .04)]) for c0, c1 in zip(ss[:-1], ss[1:])]
    return done(ctx, module=(CL, 0, 0), tiles=("x",), pivot="wall face at the bay line, z = 0 at the eave", connections=bay_points(CL) + [("wall", (1., 0, 0), (0, 1, 0))], view=dict(az=-52, ground_z=-2.55), close=dict(at=(.5, -.45, -.05), az=-38, pitch=-16, dist=1.9),
        notes="Bent copper canopy 2 m long and 1.3 m deep for shop fronts and doors in narrow lanes, on two forged brackets 1 m apart; seams every 0.33 m. Repeats every 2 m along +X, both ends are finished. Hang the eave at 2.5 m or higher: the lowest point of the brackets is 0.62 m below it, at the wall. No posts, so the lane stays free.")

# ---------------------------------------------------------------- 1022 low sheet-metal roof on a trussed beam
ML, MRUN, MT, ME_ = 6.0, 5.0, tand(8), .40                 # bay, depth, slope, overhang
SKY = (3.75, 5.25, 1.55, 3.10)                             # skylight: x0, x1, y0, y1
def seam_wide(seed):
    ctx = Ctx(seed); b = ctx.b; pl = Plane((0, -ME_, -ME_ * MT + .10), (1, 0), (0, 1), MT); fr = cov(pl); O, R = fr; cy = lambda y: (y + ME_) / pl.c; cl = cy(MRUN); zu = lambda y: .10 + y * MT; x0, x1, y0, y1 = SKY; c0, c1 = cy(y0), cy(y1)
    for q, e in enumerate(((0, x0, .0, cl - .02), (x1, ML, .0, cl - .02), (x0, x1, .0, c0), (x0, x1, c1, cl - .02))): boards(b, fr, *e, -.040, -.006, "v", key_seed(seed, "bd", q), .17, .24, cheap=True)
    for k, y in enumerate((.17, 1.42, 3.23, 4.90)):          # purlins, 6 m clear between the trussed beams
        h = .21 if k in (1, 2) else .10; w = .075; tb(b, FL, 0, ML, y - w, y + w, zu(y) - h + (.0 if k else -.02), zu(y) + .012, TIMBER, key_seed(seed, "pu", k), step=1.2, checks=2, fix=(3.,))
    zb = lambda y: zu(y) - .21; xm = 3.; ts(b, (xm, .02, zb(.02) - .13), (xm, MRUN - .02, zb(MRUN) - .13), .20, .26, TIMBER, key_seed(seed, "tr"), step=.5, checks=3, fix=(1.8, 3.4))      # the beam across the room with post and rods below
    ym, zm = 2.45, zb(2.45) - .92; tb(b, FL, xm - .065, xm + .065, ym - .065, ym + .065, zm + .02, zb(ym) - .24, TIMBER, key_seed(seed, "kp"), "w", checks=1, step=.3)
    for y in (.30, MRUN - .28):
        for s in (-1, 1): rod(b, (xm + s * .045, y, zb(y) - .20), (xm + s * .045, ym, zm), .015, IRON, 5, 8)
        flat(b, frame((xm, y, zb(y) - .262), (0, 0, -1), (0, 1, 0)), rect(-.10, .10, -.12, .12), .001, .010, IRON, 6)
    bx(b, FL, xm - .085, xm + .085, ym - .075, ym + .075, zm - .012, zm + .022, IRON, 7, r=.004, grime=.8); [bolt(b, (xm + s * .045, ym, zm - .012), (0, 0, -1), .020, 3) for s in (-1, 1)]; hew(b, (.34, .28, .14), (xm, .16, zb(.16) - .335), I3, LIME, key_seed(seed, "pad"), r=.02, chips=.014, amp=.004)
    # sheets with wooden rolls: broad pans, capped battens every 0.75 m
    p = .75; e = np.r_[0, p / 2 + p * np.arange(8), ML]; r = np.random.default_rng(seed)
    for i, (a, c) in enumerate(zip(e[:-1], e[1:])):
        spans = [(-.035, cl - .012)] if c <= x0 + .01 or a >= x1 - .01 else [(-.035, c0 + .0), (c1 - .0, cl - .012)]
        for q, (s0, s1) in enumerate(spans):
            js = np.linspace(s0, s1, max(2, int(round((s1 - s0) / 1.9)) + 1))
            for k, (q0, q1) in enumerate(zip(js[:-1], js[1:])):
                n0 = len(b.C); sh = r.uniform(.25, .75); drape(b, fr, a, c, q0, q1, .004 + .006 * (k % 2 == 0), TERNE, key_seed(seed, "p", i % 8, q, k), nu=4, nv=max(4, int((q1 - q0) / .22)), amp=.008, t=.003, grime=.30 + .25 * r.random())
                for z in b.C[n0:]: z[:, 3] = sh if 0 < i < 8 else .5
    for k in range(8):
        a = p / 2 + p * k
        for q, (s0, s1) in enumerate([(-.03, cl - .03)] if not x0 < a < x1 else [(-.03, c0 - .02), (c1 + .02, cl - .03)]): lift = np.linspace(0, 1, 6); P = np.stack([0 * lift + a, s0 + (s1 - s0) * lift, 0 * lift + .030], 1) @ R.T + O; sweep(b, P, .058, .056, R[:, 0], TERNE, key_seed(seed, "ro", k, q), .5, bevel=.24); [bx(b, fr, a - .032, a + .032, s, s + .05, .004, .062, TERNE, 4, r=.003, grime=.6) for s in np.arange(s0 + .01, s1, 1.15)]
    # skylight: timber kerb, six bars, two sheets of glass lapped
    k0, k1 = .045, .20
    for q, (u0, u1, v0, v1, g) in enumerate(((x0, x1, c0, c0 + .05, "u"), (x0, x1, c1 - .05, c1, "u"), (x0, x0 + .05, c0 + .05, c1 - .05, "v"), (x1 - .05, x1, c0 + .05, c1 - .05, "v"))): tb(b, fr, u0, u1, v0, v1, -.060, k1, TIMBER, key_seed(seed, "kb", q), g, checks=0, step=.6)
    for q, (f, u) in enumerate((((fr[0] + R @ np.array([x0, c0, 0]), np.stack([R[:, 0], R[:, 2], -R[:, 1]], 1)), x1 - x0), ((fr[0] + R @ np.array([x1, c1, 0]), np.stack([-R[:, 0], R[:, 2], R[:, 1]], 1)), x1 - x0), ((fr[0] + R @ np.array([x1, c0, 0]), np.stack([R[:, 1], R[:, 2], R[:, 0]], 1)), c1 - c0), ((fr[0] + R @ np.array([x0, c1, 0]), np.stack([-R[:, 1], R[:, 2], -R[:, 0]], 1)), c1 - c0))): drape(b, f, -.012, u + .012, .008, .13, .008, LEAD, key_seed(seed, "kl", q), nu=11, nv=3, amp=.004)
    for q in range(1, 4): a = x0 + .025 + (x1 - x0 - .05) * q / 4; tb(b, fr, a - .016, a + .016, c0 + .05, c1 - .05, k1 - .045, k1 + .020, TIMBER, key_seed(seed, "ba", q), "v", checks=0, step=.7)
    for q in range(4): a, c = x0 + .025 + (x1 - x0 - .05) * q / 4 + .010, x0 + .025 + (x1 - x0 - .05) * (q + 1) / 4 - .010; m = (c0 + c1) / 2; gl(b, fr, rect(a, c, c0 - .012, m + .04), k1 + .012, key_seed(seed, "g", q)); gl(b, fr, rect(a, c, m, c1 - .01), k1 + .006, key_seed(seed, "h", q))
    tb(b, FL, 0, ML, -ME_, -ME_ + .026, .10 - ME_ * MT - .10, .10 - ME_ * MT + .050, TIMBER, key_seed(seed, "fa"), checks=0, step=1.); zf = zu(MRUN) + DECK; f = frame((0, MRUN - .002, 0), (0, -1, 0)); drape(b, f, 0, ML, zf - .01, zf + .20, .005, LEAD, key_seed(seed, "ups"), nu=21, nv=3, amp=.004); drape(b, fr, 0, ML, cl - .24, cl + .010, .075, LEAD, key_seed(seed, "apr"), nu=33, nv=4, amp=.005, fn=lambda X, Y: -.050 * np.clip((cl - .02 - Y) / .16, 0, 1) * (np.abs(((X - p / 2 + p / 2) % p) - p / 2) > .06)); tb(b, f, 0, ML, zf + .185, zf + .212, .0, .022, PLASTER, key_seed(seed, "pt"), checks=0, wear=.004, step=.4)
    slab_hull(ctx, pl, rect(0, ML, 0, cl)); ctx.hulls.append([(xm + s * .1, y, zb(y) + d) for s in (-1, 1) for y in (0, MRUN) for d in (-.26, 0)]); ctx.hulls.append([(xm + s * .06, y, z) for s in (-1, 1) for y, z in ((.3, zb(.3) - .2), (MRUN - .28, zb(MRUN) - .2), (ym, zm))]); ctx.hulls.append([tuple(O + R @ np.array([a, c, w])) for a in (x0, x1) for c in (c0, c1) for w in (0, k1 + .02)])
    return done(ctx, module=(ML, 0, 0), tiles=("x",), pivot="front left corner: x = 0 bay line, y = 0 outer face of the low front wall, z = 0 wall head", connections=bay_points(ML) + [("wall_line", (0, MRUN, zu(MRUN)), (0, 1, 0)), ("gutter_front", (0, -ME_ - .068, -ME_ * MT + .10), (-1, 0, 0))], view=dict(az=-58, eye=4.4, ground_z=-1.4), close=dict(at=(3.4, .8, .2), az=-70, pitch=34, dist=2.8),
        notes="Lean-to roof 6 m long and 5 m deep at 8 degrees for workshops and stores, against a wall at y = 5. One trussed beam per 6 m carries four purlins, so the floor below has no posts. Sheets with capped wooden rolls every 0.75 m and one skylight. Repeats every 6 m along +X; ORRA-1022 EndInfill closes the triangle over the side wall. The rods hang down to 0.55 m below the wall head at the middle of the beam: keep the wall at 2.9 m or higher.")
def seam_wide_end(seed):
    ctx = Ctx(seed); b = ctx.b; zu = lambda y: .10 + y * MT; f = frame((0, 0, 0), (-1, 0, 0)); P = np.array([(0, .0), (-MRUN, .0), (-MRUN, zu(MRUN) + .02), (0, zu(0) + .02)]); strip_boards(b, f, P, key_seed(seed, "a"), .16, .23, -.012, .016, batten=.05, moss=.1); strip_boards(b, frame((.30, 0, 0), (1, 0, 0)), P * (-1, 1), key_seed(seed, "i"), .2, .3, -.02, .0, cheap=True)
    tb(b, FL, -.03, .30, .0, MRUN, -.0, .055, TIMBER, key_seed(seed, "pl"), "v", step=1., checks=1); d = lambda y, s: np.array([-.115, y, zu(y) + s]); ts(b, d(-ME_, -.03), d(MRUN, -.03), .030, .22, TIMBER, key_seed(seed, "vb"), step=.8, checks=1, fix=(.4, 2.6, 5.)); pl = Plane((-.13, -ME_, -ME_ * MT + .10), (1, 0), (0, 1), MT); fr = cov(pl); cl = (MRUN + ME_) / pl.c; boards(b, fr, 0, .13, 0, cl - .02, -.040, -.006, "v", key_seed(seed, "bd"), .10, .16, cheap=True)
    drape(b, fr, -.02, .13, -.035, cl - .012, .006, TERNE, key_seed(seed, "p"), nu=4, nv=18, amp=.004, fn=lambda X, Y: .055 * np.clip((.055 - X) / .03, 0, 1)); drape(b, fr, -.02, .13, cl - .20, cl + .010, .075, LEAD, 5, nu=3, nv=4, amp=.004); tb(b, FL, -.13, 0, -ME_, -ME_ + .026, .10 - ME_ * MT - .10, .10 - ME_ * MT + .050, TIMBER, key_seed(seed, "fa"), checks=0)
    ctx.hulls.append([(x, y, z) for x in (-.02, .30) for y, z in ((0, 0), (MRUN, 0), (0, .10), (MRUN, zu(MRUN)))]); slab_hull(ctx, pl, rect(0, .13, 0, cl)); return done(ctx, module=None, pivot="same corner as the bay it closes", connections=[("bay", (0, 0, 0), (1, 0, 0))], view=dict(az=-130, eye=2.6, ground_z=-1.2), close=dict(at=(0, 1.2, .3), az=-150, pitch=12, dist=2.2), notes="Boarded triangle over a level side wall with verge board, for the left end. For the right end use a mirrored instance (scale X = -1) at the last bay line.")

# ---------------------------------------------------------------- 0523 square pavilion roof
PV, PO, PT = 4.0, .55, tand(24)                            # plan, overhang, slope
def pavilion(seed):
    ctx = Ctx(seed); b = ctx.b; h = PV / 2; zt = h * PT
    for q, (o, e, u) in enumerate((((0, 0), (1, 0), (0, 1)), ((PV, 0), (0, 1), (-1, 0)), ((PV, PV), (-1, 0), (0, -1)), ((0, PV), (0, -1), (1, 0)))):
        O = np.r_[np.asarray(o, float) - np.asarray(u, float) * PO - np.asarray(e, float) * PO, -PO * PT]; pl = Plane(O, e, u, PT); W = PV + 2 * PO; ap = (h + PO) / pl.c; fr = cov(pl); poly = np.array([(0, 0), (W, 0), (W / 2, ap)]); strip = [poly]
        n = max(1, int(ap / .20)); xs = np.linspace(0, ap, n + 1)
        for k in range(n): c0, c1 = xs[k] + .001, xs[k + 1] - .001; g = lambda c: (c / ap) * W / 2; prism(b, np.array([(g(c0), c0), (W - g(c0), c0), (W - g(c1), c1), (g(c1), c1)])[: (4 if k < n - 1 else 4)] if k < n - 1 else np.array([(g(c0), c0), (W - g(c0), c0), (W / 2, ap)]), fr, .026, TIMBER, key_seed(seed, "bd", q, k), grime=.5)
        p = poly.copy(); p[:2, 1] -= .055; roofing(b, fr, p, "slate", key_seed(seed, "sl", q), (.18, .30, .55, .45)[q], .035, ex=.17, wid=(.16, .26)); slab_hull(ctx, pl, poly)
        for k in range(12): a = W * (k + .5) / 12; cm = min(a, W - a) / (W / 2) * ap - .05; tb(b, fr, a - .032, a + .032, .03, max(cm, .14), -DECK - .085, -.030, TIMBER, key_seed(seed, "rf", q, k), "v", checks=int(k % 3 == 0), step=.8, r=.008) if cm > .16 else None      # rafter feet show below the eaves, one every 0.42 m
        fw = frame((*o, 0), (e[1], -e[0], 0)); k_ = .062 if q % 2 else .075; tb(b, fw, k_, PV - k_, -.02, .062 * PT + DECK - .036, -.24, -.062, TIMBER, key_seed(seed, "pl", q), step=.8, checks=1); tb(b, (O, np.stack([np.r_[e, 0.], np.r_[u, 0.], (0, 0, 1.)], 1)), .012 * (q % 2), W - .012 * (q % 2), -.004, .020, -.035, .070, TIMBER, key_seed(seed, "fa", q), checks=0, step=1.)
        bx(b, fw, 0, PV, -.16, -.03, -.01, .045, LIME, key_seed(seed, "co", q), r=.010, grime=.5)
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)): e = np.array([h + sx * (h + PO + .02), h + sy * (h + PO + .02), -(PO + .02) * PT + DECK + .030]); t = np.array([h + sx * .05, h + sy * .05, zt - .05 * PT + DECK + .030]); roll_cap(b, e, t, PT * .7, LEAD, key_seed(seed, "h", sx, sy), rad=.030, wing=.10, ln=.8); roll_end(b, e, t, PT * .7, rad=.030, wing=.10)
    lathe(b, [(.26, -.115), (.255, -.105), (.13, -.035), (.075, .02), (.060, .07), (.075, .085), (.075, .11), (.045, .135), (.036, .22), (.060, .27), (.105, .345), (.112, .40), (.088, .46), (.038, .50), (.020, .56), (.014, .72), (0, .74)], (h, h, zt + DECK + .055), n=20, mat=COPPER, seed=4, grime=.45, along=True); boards(b, FL, .06, PV - .06, .06, PV - .06, -.022, 0., "v", key_seed(seed, "ce"), .18, .26, cheap=True, grime=.35)
    return done(ctx, module=None, pivot="front left corner of the building: x = 0 and y = 0 on the wall faces, z = 0 wall head", connections=[("wall_head", (0, 0, 0), (0, 0, -1)), ("top", (h, h, zt), (0, 0, 1))], view=dict(az=-55, eye=3.0, ground_z=-1.4), close=dict(at=(.0, .0, -.05), az=-48, pitch=2, dist=2.4),
        notes="Complete hipped roof for a square building 4 x 4 m (two 2 m wall panels a side): 24 degrees, narrow slates, 0.55 m eaves on bare rafter feet every 0.42 m, copper finial. Stone band under the eaves and boarded ceiling at the wall head are included.")

# ---------------------------------------------------------------- 1023 hipped roof with a louvred gablet, 10 m deep
GDP, GH2, GPT, GOV, GL_, GX = 10., 5., tand(20), .75, 5., 3.2      # depth, half depth, slope, overhang, length of the end piece, plane of the gablet
def gab_slope(ctx, O, e, u, polys, seed, moss):
    pl = Plane(O, e, u, GPT); fr = cov(pl); b = ctx.b
    for k, poly in enumerate(polys): p = ccw(pl.local(poly)); prism(b, p, fr, DECK - .004, TIMBER, key_seed(seed, "dk", k), grime=.6); q = p.copy(); m = q[:, 1] < p[:, 1].min() + 1e-6; q[m, 1] -= .055; roofing(b, fr, q, "slate", key_seed(seed, "sl", k), moss, .035, ex=.23, wid=(.24, .38)); slab_hull(ctx, pl, p)
def gab_eave(b, p0, p1, seed, ext=(0., 0.), n=3, up=0.):
    """Broad boxed eave carried by pairs of shaped brackets, 1.67 m apart."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = unit(p1 - p0); f = frame((*p0, 0), (d[1], -d[0], 0)); Lg = np.linalg.norm(p1 - p0); ze = -GOV * GPT; a0, a1 = -ext[0], Lg + ext[1]
    tb(b, f, a0, a1, ze - .10, ze + .040, GOV - .030, GOV - .002, TIMBER, key_seed(seed, "f"), checks=0, step=1.2, r=.005); boards(b, (f[0] + (0, 0, ze - .062 + up), np.stack([f[1][:, 0], f[1][:, 2], -f[1][:, 1]], 1)), a0 + .02 * (ext[0] > 0), a1 - .02 * (ext[1] > 0), .0, GOV - .03, .0, .022, "u", key_seed(seed, "s"), .16, .24, cheap=True)
    for k in range(n):
        for s in (-.11, .11):
            x = Lg * (k + .5) / n + s; g = (f[0] + f[1] @ np.array([x + .045, 0, 0]), np.stack([f[1][:, 2], f[1][:, 1], -f[1][:, 0]], 1)); pr = [(0, ze - .085), (0, ze - .62), (.075, ze - .62), (.095, ze - .55)] + [(.095 + .42 * math.sin(t), ze - .55 + .33 * (1 - math.cos(t)) ** .9) for t in np.linspace(.2, 1.45, 7)] + [(.60, ze - .20), (.60, ze - .085)]; core_ = ccw(pr)
            quads = [[pr[0], pr[1], pr[2], pr[3]], [pr[0], pr[3], pr[4], pr[5]], [pr[0], pr[5], pr[6], pr[7]], [pr[0], pr[7], pr[8], pr[9]], [pr[0], pr[9], pr[10], pr[11]], [pr[0], pr[11], pr[12]]]; bracket(b, g, core_, .09, key_seed(seed, "b", k, s))
    bx(b, f, 0, Lg, ze - .26, ze - .085, -.01, .040, TIMBER, key_seed(seed, "fr"), "u", r=.008, grime=.45)
def bracket(b, fr, out, t, seed, mat=TIMBER, ang=None):
    """Shaped board with any outline: both faces cut into triangles, edge band round it. ang = direction of the grain in the outline (None: upright on the faces only)."""
    from mathutils.geometry import tessellate_polygon
    from mathutils import Vector
    Q = ccw(out); n = len(Q); O, R = fr; T = TILE_M[mat]; r = np.random.default_rng(seed); o = r.random(2); c = [0, .05, .5 * r.uniform(.7, 1.3), r.random()]; f = np.array([w for w in tessellate_polygon([[Vector((*q, 0)) for q in Q]])]); e = Q[f]; k = (e[:, 1, 0] - e[:, 0, 0]) * (e[:, 2, 1] - e[:, 0, 1]) - (e[:, 1, 1] - e[:, 0, 1]) * (e[:, 2, 0] - e[:, 0, 0]); f[k < 0] = f[k < 0][:, ::-1]; f = f[np.abs(k) > 1e-9]; u = (Q[:, ::-1] if ang is None else np.stack([Q @ (math.cos(ang), math.sin(ang)), Q @ (-math.sin(ang), math.cos(ang))], 1)) / T + o
    for w, g in ((0., f), (-t, f[:, ::-1])): b.add(np.c_[Q, np.full(n, w)] @ R.T + O, g, u[g], c, mat)
    i = np.arange(n); j = (i + 1) % n; s = np.r_[0, np.cumsum(np.linalg.norm(np.roll(Q, -1, 0) - Q, axis=1))]; V = np.stack([np.c_[Q, 0 * i][i], np.c_[Q, 0 * i - t][i], np.c_[Q, 0 * i - t][j], np.c_[Q, 0 * i][j]], 1).reshape(-1, 3); U = np.stack([np.c_[0 * i, s[i]], np.c_[0 * i - t, s[i]], np.c_[0 * i - t, s[i + 1]], np.c_[0 * i, s[i + 1]]], 1) / T + o
    if ang is not None:                                    # along the long edges the grain runs with the edge, only the two ends keep it across
        q = (Q[j] - Q[i]) @ (math.cos(ang), math.sin(ang)); l = np.abs(q) > .5 * np.linalg.norm(Q[j] - Q[i], axis=1); U[l] = U[l][..., ::-1]
    b.add(V @ R.T + O, np.arange(4 * n).reshape(-1, 4), U, c, mat)
def gablet_end(seed):
    ctx = Ctx(seed); b = ctx.b; e, L_, D_ = GOV, GL_, GDP; z0 = -e * GPT; xv = GX - .28; h = DECK + .030
    gab_slope(ctx, (-e, -e, z0), (1, 0), (0, 1), [[(-e, -e), (L_, -e), (L_, GX), (GX, GX)], [(xv, GX), (L_, GX), (L_, GH2), (xv, GH2)]], key_seed(seed, "S"), .22)
    gab_slope(ctx, (L_, D_ + e, z0), (-1, 0), (0, -1), [[(L_, D_ + e), (-e, D_ + e), (GX, D_ - GX), (L_, D_ - GX)], [(L_, D_ - GX), (xv, D_ - GX), (xv, GH2), (L_, GH2)]], key_seed(seed, "N"), .55)
    gab_slope(ctx, (-e, D_ + e, z0), (0, -1), (1, 0), [[(-e, D_ + e), (-e, -e), (GX, GX), (GX, D_ - GX)]], key_seed(seed, "W"), .40)
    for s in (0, 1): c = lambda u: (u, u if s == 0 else D_ - u, u * GPT + h); roll_cap(b, c(-e - .02), c(GX - .02), GPT * .7, LEAD, key_seed(seed, "h", s), rad=.040, wing=.15); roll_end(b, c(-e - .02), c(GX - .02), GPT * .7, rad=.040, wing=.149, drop=.022)
    zt = GH2 * GPT; roll_cap(b, (xv - .03, GH2, zt + h), (L_, GH2, zt + h), GPT, LEAD, key_seed(seed, "r"), rad=.040, wing=.16); roll_end(b, (xv - .03, GH2, zt + h), (L_, GH2, zt + h), GPT, rad=.040, wing=.159, drop=.020)
    g = frame((GX, 0, 0), (-1, 0, 0)); zb = GX * GPT + .05; hw = GH2 - GX; n = 7; ap = zt - .02      # the small triangular gable with louvres
    for k in range(n): z = zb + .055 + (ap - zb - .13) * k / n; w = max(.10, (ap - z) / GPT - .16); box(b, (2 * w, .10, .012), g[0] + g[1] @ np.array([-GH2, z + .02, -.045]), g[1] @ rot("x", math.radians(42)), TIMBER, key_seed(seed, "lv", k), r=.002, grime=.6, moss=.1)
    prism(b, ccw([(-GH2 - hw - .1, zb - .10), (-GH2 + hw + .1, zb - .10), (-GH2, ap + .02)]), (g[0] - g[1][:, 2] * .13, g[1]), .02, GRIT, 3, grime=1.); tb(b, g, -GH2 - hw + .02, -GH2 + hw - .02, zb - .04, zb + .045, -.10, .012, TIMBER, key_seed(seed, "gs"), checks=1, step=.5); drape(b, g, -GH2 - hw - .02, -GH2 + hw + .02, zb - .05, zb + .02, .018, LEAD, 5, nu=15, nv=3, amp=.004)
    fw = cov(Plane((-e, D_ + e, z0), (0, -1), (1, 0), GPT)); cg = (GX + e) * math.sqrt(1 + GPT ** 2); drape(b, fw, GX + e - .05, D_ + e - GX + .05, cg - .22, cg + .03, .050, LEAD, key_seed(seed, "ga"), nu=17, nv=4, amp=.008)
    for s in (0, 1): y = lambda v: v if s == 0 else D_ - v; P = lambda v: np.array([xv - .014, y(v), v * GPT + .012]); ts(b, P(GX - .10), P(GH2 - .005), .028, .19, TIMBER, key_seed(seed, "bg", s), step=.6, checks=1); tb(b, FL, xv, GX, *sorted((y(GX + .25), y(GX + .33))), (GX + .25) * GPT - .10, (GX + .25) * GPT - .002, TIMBER, key_seed(seed, "pu", s), checks=0)
    f = frame((xv - .030, GH2, 0), (-1, 0, 0)); tb(b, f, -.055, .055, zt - .34, zt + .10, -.03, .022, TIMBER, key_seed(seed, "pend"), "v", checks=0); tb(b, g, -GH2 - .045, -GH2 + .045, zb, ap - .02, -.09, .006, TIMBER, key_seed(seed, "mp"), "v", checks=0)
    gab_eave(b, (0, 0), (L_, 0), key_seed(seed, "eS"), (e, 0)); gab_eave(b, (0, D_), (0, 0), key_seed(seed, "eW"), (e - .03, e - .03), 6, up=.008); gab_eave(b, (L_, D_), (0, D_), key_seed(seed, "eN"), (0, e)); hip_ceiling10(b, .05, L_, key_seed(seed, "c"))
    ctx.hulls.append([(GX - .05, GX, zb - .1), (GX - .05, D_ - GX, zb - .1), (GX - .05, GH2, zt), (GX + .1, GX, zb - .1), (GX + .1, D_ - GX, zb - .1), (GX + .1, GH2, zt)]); return done(ctx, module=None, pivot="front left corner of the building: x = 0 and y = 0 on the wall faces, z = 0 wall head", connections=[("ridge_joint", (L_, 0, 0), (1, 0, 0))], view=dict(az=-132, eye=4.6, ground_z=-1.4), close=dict(at=(GX - .3, 5., 1.45), az=-160, pitch=12, dist=4.2),
        notes="Half of a hipped roof for a building 10 m deep, 20 degrees, 0.75 m eaves on pairs of shaped brackets 1.67 m apart. A louvred gablet above the hip airs the loft. Two ends, the second turned by 180 degrees at (10, 10, 0), cover a 10 x 10 m building; put ORRA-1023 Mid5m between them for longer ones. Boarded ceiling at wall-head level.")
def hip_ceiling10(b, x0, x1, seed): boards(b, FL, x0, x1, .05, GDP - .05, -.022, 0., "v", seed, .20, .28, cheap=True, grime=.35)
def gablet_mid(seed):
    ctx = Ctx(seed); b = ctx.b; e, L_, D_ = GOV, GL_, GDP; z0 = -e * GPT
    gab_slope(ctx, (0, -e, z0), (1, 0), (0, 1), [[(0, -e), (L_, -e), (L_, GX), (0, GX)], [(0, GX), (L_, GX), (L_, GH2), (0, GH2)]], key_seed(seed, "S"), .22); gab_slope(ctx, (L_, D_ + e, z0), (-1, 0), (0, -1), [[(L_, D_ + e), (0, D_ + e), (0, D_ - GX), (L_, D_ - GX)], [(L_, D_ - GX), (0, D_ - GX), (0, GH2), (L_, GH2)]], key_seed(seed, "N"), .55)
    zt = GH2 * GPT; roll_cap(b, (0, GH2, zt + DECK + .030), (L_, GH2, zt + DECK + .030), GPT, LEAD, key_seed(seed, "r"), rad=.040, wing=.16)
    for p0, p1, k in (((0, 0), (L_, 0), "a"), ((L_, D_), (0, D_), "b")): gab_eave(b, p0, p1, key_seed(seed, k))
    hip_ceiling10(b, 0, L_, key_seed(seed, "c")); return done(ctx, module=(L_, 0, 0), tiles=("x",), pivot="front left corner of the bay, z = 0 wall head", connections=bay_points(L_), view=dict(az=-60, eye=4.6, ground_z=-1.4), close=dict(at=(2.5, 0, -.2), az=-60, pitch=4, dist=2.8), notes="Middle bay between two ends of ORRA-1023. Repeats every 5 m along +X.")
