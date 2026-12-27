"""V6 details, repaired and altered: ORRA-2573 folding hood, 2574 striped awning, 2575 sign bracket, 2576 pilaster, 2577 tile border, 2578 number plaque, 2579 show case, 2580 shift signal."""
from kit_mended_a import *
from orra_look_materials import G_SEA, G_AMBER

def stitches(b, P, n, seed, L_=.011, r=.0015):
    """Short stitches across the line P, n = surface normal."""
    P = A(P, float); d = np.gradient(P, axis=0)
    for p, e in zip(P, d): c = unit(np.cross(e, n)); rod(b, p - c * L_ * .5, p + c * L_ * .5, r, ROPE, seed, 5)

# ---------------------------------------------------------------- 2573 hood on hoops that folds up against the wall
N6 = dict(w=1.10, R=.95, phi=(-6., 28., 60.), z0=.0)
def mhood_iron(seed):
    """Origin: middle of the hinge axis of the hoops on the wall face."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); w = N6["w"]; R_ = N6["R"]
    for q in (-1, 1):
        T(b, q * w - .045, q * w + .045, -.17, .17, .0, .012, IRON, s("pl", q), "v", FR, r=.003); [dbolt(b, (q * w, -.012, z), (0, -1, 0), .012, 5) for z in (-.13, .13)]; [T(b, *sorted((q * w + e, q * w + e + .010)), -.050, .050, .0125, .105, IRON, s("ch", q, e), "w", FR, r=.003) for e in (-.036, .026)]; rod(b, (q * w - .046, -.075, 0), (q * w + .046, -.075, 0), .010, IRON, 5, 10)
    T(b, -w - .06, w + .06, R_ - .040, R_ + .030, .0, .030, (TIMBER), s("wr"), "u", FR, r=.006); inlay(b, FR, .30, .74, R_ - .0405, R_ + .0305, .030, s("in") % 97, grain="u", nails_=0, dep=.030); [dnail(b, (x, -.032, R_ - .005), (0, -1, 0), .006, 5) for x in (.34, .52, .70)]; [dbolt(b, (x, -.030, R_ - .004), (0, -1, 0), .010, 5) for x in (-w + .02, -.40, .18, w - .02)]; [hook(b, (x, -.030, R_ - .055), (0, -1, 0), 5, .005, .06) for x in (-.55, .55)]
    ctx.hbox(-w - .06, w + .06, -.03, 0, R_ - .04, R_ + .03); [ctx.hbox(q * w - .05, q * w + .05, -.10, 0, -.17, .17) for q in (-1, 1)]
    return done(ctx, module=None, pivot="middle of the hinge axis of the hoops, on the wall face", connections=[("hoops", (0, -.075, 0), (1, 0, 0)), ("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-60, ground_z=-2.25), close=dict(at=(-.9, 0, .1), az=-56, pitch=6, dist=1.4), notes="Wall irons and batten of a folding hood, 2.20 m between the pins. Mount the pins at 2.25 m above the street. The cloth is a separate mesh, open or folded; both share this origin.")
def _hoop(b, phi, seed, kind="iron", dx=0.):
    """U-shaped hoop from pin to pin; phi in degrees above the level."""
    w, R_ = N6["w"] - .012 - dx, N6["R"]; e = A([0, -math.cos(math.radians(phi)), math.sin(math.radians(phi))]); o = A([0, -.075, 0]); P = smooth([(-w, *(o + e * .0)[1:]), (-w, *(o + e * R_ * .55)[1:]), (-w + .015, *(o + e * R_ * .90)[1:]), (-w + .09, *(o + e * R_)[1:]), (0, *(o + e * R_ * 1.0)[1:]), (w - .09, *(o + e * R_)[1:]), (w - .015, *(o + e * R_ * .90)[1:]), (w, *(o + e * R_ * .55)[1:]), (w, *o[1:])], 2)
    tube(b, P, .0105 if kind == "iron" else .0155, IRON if kind == "iron" else FRESH, 8, seed); [ring(b, (q * w, -.075, 0), .017, .008, (1, 0, 0), IRON, 5, 12, 6) for q in (-1, 1)]
    if kind != "iron":                                      # ash bough in place of a broken hoop, lashed to the old iron ends
        for q in (-1, 1): p0, p1 = o + (q * w, 0, 0) + e * .16, o + (q * w, 0, 0) + e * .40; ax = unit(p1 - p0); B_ = basis(ax); [tube(b, [p0 + (p1 - p0) * (u0 + .30 * k / 60) + .0195 * (math.cos(k * .8) * B_[:, 0] + math.sin(k * .8) * B_[:, 1]) for k in range(61)], .0036, ROPE, 5, 6) for u0 in (.0, .62)]; ts(b, p0 + B_[:, 0] * .010 - ax * .14, p1 + B_[:, 0] * .010, .016, .008, IRON, 5, checks=0, r=.002)
    return e
def mhood_out(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); w, R_ = N6["w"], N6["R"]; ph = N6["phi"]; [_hoop(b, p, 5 + k, ("iron", "ash", "iron")[k], .004 * k) for k, p in enumerate(ph)]; A_ = [*ph, 90.]; o = A([0, -.075, 0]); Xb = lin(-w, w, 6); mt = (YELLOW, YELLOW, CANVAS, YELLOW, YELLOW); rr = R_ + .0125
    def edge(p): r = math.radians(p); return (o[1] - rr * math.cos(r), o[2] + rr * math.sin(r)) if p < 89 else (-.034, R_ + .018)
    for j, (p0, p1) in enumerate(zip(A_[:-1], A_[1:])):     # cloth sags a little between the hoops
        (y0, z0), (y1, z1) = edge(p0), edge(p1); nrm = unit(A([-(z1 - z0), (y1 - y0)]))
        for k in range(5):
            P = np.zeros((7, 8, 3))
            for a_, x in enumerate(lin(Xb[k] - .004, Xb[k + 1] + .004, 7)): v = lin(0, 1, 8); sg = .030 * np.sin(np.pi * v) * (1 - abs(x / w) ** 6 * .8); P[a_] = np.c_[np.full(8, x), y0 + (y1 - y0) * v + nrm[0] * sg * (1 if nrm[0] > 0 else -1), z0 + (z1 - z0) * v - abs(nrm[1]) * sg]
            cloth(b, P, mt[k], s("c", j, k), up=(0, -.6, .8), grime=.45)
        for q in (-1, 1):                                   # fan-shaped sides
            n_ = 7; G_ = np.zeros((n_, 6, 3))
            for i, u in enumerate(lin(0, 1, n_)): a_ = math.radians(p0 + (min(p1, 88.) - p0) * u); ro = (rr - .010) * (1 - .035 * math.sin(math.pi * u)); G_[i] = [(q * (w + .003 - .012 * math.sin(math.pi * u) * t), o[1] - ro * t * math.cos(a_), o[2] + ro * t * math.sin(a_)) for t in lin(.12, 1, 6)]
            cloth(b, G_, (YELLOW, CANVAS, YELLOW)[j] if q < 0 else YELLOW, s("g", j, q), up=(q, 0, 0), grime=.45)
    y, z = edge(ph[0]); E = np.array([(x, y - .002, z + .006) for x in lin(-w - .002, w + .002, 45)]); valance(b, E, .15, YELLOW, s("va"), (0, -1., 0), .22, .035)
    pt = lambda x, v: (lambda y0, z0, y1, z1: A([x, y0 + (y1 - y0) * v, z0 + (z1 - z0) * v]))(*edge(ph[0]), *edge(ph[1])); nn = A([0, -.72, .69])          # patch with stitches in the lowest field
    Q = [[pt(-.62 + .30 * u, .28 + .42 * v) + nn * (.0085 - .030 * math.sin(math.pi * (.28 + .42 * v))) for v in lin(0, 1, 5)] for u in lin(0, 1, 5)]; cloth(b, np.array(Q), STRIPE, s("pa"), up=nn); Q = np.array(Q) + nn * .0035; [stitches(b, L_, nn, 5) for L_ in (Q[0], Q[-1], Q[:, 0], Q[:, -1])]
    for x in Xb[1:-1]: stitches(b, [pt(x, v) + nn * (.0065 - .030 * math.sin(math.pi * v)) for v in lin(.06, .94, 16)], nn, 6, .016)
    [ctx.hulls.append([(q * (w + .01), o[1] - R_ * math.cos(math.radians(a_)) * t, o[2] + R_ * math.sin(math.radians(a_)) * t) for a_ in (-6, 28, 60, 88) for t in (0, 1)] + [(q * (w - .05), o[1], o[2]), (q * (w - .05), o[1] - R_, .0)]) for q in (-1, 1)]; ctx.hulls.append([(x, *edge(p)) for x in (-w, w) for p in (ph[0], ph[1])] + [(x, edge(p)[0] + .02, edge(p)[1] - .03) for x in (-w, w) for p in (ph[0], ph[1])]); ctx.hulls.append([(x, *edge(p)) for x in (-w, w) for p in (ph[1], ph[2], 90.)])
    return done(ctx, module=None, pivot="same origin as FoldHood_Irons", connections=[("hoops", (0, -.075, 0), (1, 0, 0))], view=dict(az=-58, ground_z=-2.25), close=dict(at=(-.5, -.8, .3), az=-60, pitch=10, dist=1.7), notes="Hood open: three hoops, cloth in five widths, side fans and a scalloped edge. Reaches 1.04 m in front of the wall; its edge hangs 0.25 m below the pins. The middle hoop broke and was replaced by an ash bough lashed to the old iron ends; one width, one side field and a patch are of other cloth.")
def mhood_in(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); w, R_ = N6["w"], N6["R"]; ph = (76., 80.5, 85.); [_hoop(b, p, 5 + k, ("iron", "ash", "iron")[k], .004 * k) for k, p in enumerate(ph)]; o = A([0, -.075, 0]); Xb = lin(-w, w, 6); mt = (YELLOW, YELLOW, CANVAS, YELLOW, YELLOW)
    T_ = lambda p, r_: A([o[1] - r_ * math.cos(math.radians(p)), o[2] + r_ * math.sin(math.radians(p))])          # folds hang down between the hoops
    L_ = smooth([T_(75, R_ + .016), T_(73, R_ * .80), T_(76.5, R_ * .62), T_(79, R_ * .82), T_(80.4, R_ + .022), T_(79.8, R_ * .84), T_(82, R_ * .60), T_(84, R_ * .82), T_(85.3, R_ + .016), T_(85.8, R_ * .86), T_(87.2, R_ * .74), T_(88.6, R_ * .88), (-.036, R_ + .020)], 2)
    for k in range(5): X_ = lin(Xb[k] - .003, Xb[k + 1] + .003, 7); cloth(b, np.array([[(x, y + .006 * math.sin(11 * x + 9 * i / len(L_)), z + .007 * math.sin(8 * x + 5 * i / len(L_))) for i, (y, z) in enumerate(L_)] for x in X_]), mt[k], s("c", k), up=(0, -.9, .4), grime=.45)
    e = T_(75, R_ + .016); E = np.array([(x, e[0] - .004, e[1] + .002) for x in lin(-w - .002, w + .002, 45)]); valance(b, E, .15, YELLOW, s("va"), (0, -1., 0), .22, .035); [tube(b, [(x, -.030, R_ - .10), (x, e[0] - .032, R_ - .16), (x, e[0] - .034, R_ - .02), (x, e[0] - .010, R_ + .060), (x, -.034, R_ + .055)], .006, ROPE, 6, 5) for x in (-.55, .55)]
    ctx.hbox(-w - .01, w + .01, e[0] - .03, 0, .0, R_ + .06); return done(ctx, module=None, pivot="same origin as FoldHood_Irons", connections=[("hoops", (0, -.075, 0), (1, 0, 0))], view=dict(az=-58, ground_z=-2.25), close=dict(at=(-.5, -.2, .7), az=-60, pitch=8, dist=1.6), notes="The same hood folded up and tied to the batten with two ropes; it stands 0.35 m out from the wall.")

# ---------------------------------------------------------------- 2574 fixed striped awning with a new width, a spliced front rail and a rope stay
V6A = dict(w=1.50, D=1.05, drop=.46)
def mawning(seed):
    """Origin: middle of the upper edge on the wall face."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); w, D, dz = V6A["w"], V6A["D"], V6A["drop"]; T(b, -w - .04, w + .04, -.055, .030, .0, .040, TIMBER, s("bt"), "u", FR, r=.006); [dbolt(b, (x, -.040, -.012), (0, -1, 0), .011, 5) for x in lin(-w + .06, w - .06, 5)]
    f = (A([0, -D, -dz]), np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1)); L_ = .22; c0 = .34; [prism(b, ccw(P), mv(f, w=.022), .044, m, key_seed(seed, "fr", k), 0., grime=.5) for k, (P, m) in enumerate((([(-w, -.022), (c0 + L_ / 2, -.022), (c0 - L_ / 2, .022), (-w, .022)], TIMBER), ([(c0 + L_ / 2 + .002, -.022), (w, -.022), (w, .022), (c0 - L_ / 2 + .002, .022)], FRESH)))]          # front rail, spliced
    [sweep(b, [A([x, -D, -dz]) + .0245 * A([0, sy, sz]) for sy, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .024, .003, (1, 0, 0), IRON, 5) for x in (c0 - .07, c0 + .07)]
    for x in (-w + .10, w - .10): T(b, x - .020, x + .020, -.95, .0, .0, .008, IRON, s("wp", x), "v", FR, r=.002); [dbolt(b, (x, -.008, z), (0, -1, 0), .009, 5) for z in (-.90, -.50, -.12)]; ts(b, (x, -.012, -dz - .0), (x, -D + .024, -dz - .0), .012, .026, IRON, s("ar", x), up=(0, 0, 1), checks=0, r=.002)
    x = -w + .10; rod(b, (x, -.012, -.90), (x, -D + .12, -dz - .012), .010, IRON, 5, 9); [dbolt(b, (x + .010, y, z), (1, 0, 0), .008, 5) for y, z in ((-.018, -.90), (-D + .13, -dz - .012))]          # left: the old strut
    x = w - .10; tube(b, [(x, -.030, .0 - .02), (x, -D * .5, -dz * .5 - .055), (x, -D + .02, -dz + .030)], .0085, ROPE, 7, 5); eye_bolt(b, (x, -.040, -.02), (0, -1, 0), 5); ring(b, (x, -D, -dz), .034, .0075, (1, 0, 0), ROPE, 6, 16, 6); ring(b, (x, -D, -dz), .033, .0075, unit((1, .25, .1)), ROPE, 7, 16, 6)          # right: strut lost, a rope holds the rail up
    Xb = lin(-w - .03, w + .03, 6); mt = (YELLOW, YELLOW, STRIPE, YELLOW, CANVAS); nv = 13; zf = lambda v, x: .034 - (dz - .010) * v - .034 * math.sin(math.pi * v) * (1 - .5 * abs(x / w) ** 5) + .0
    for k in range(5): cloth(b, np.array([[(x, -.004 - (D + .022) * v, zf(v, x) + .0014 * (k % 2)) for v in lin(0, 1, nv)] for x in lin(Xb[k] - .004, Xb[k + 1] + .004, 9)]), mt[k], s("c", k), grime=.45)
    E = np.array([(x, -D - .026, -dz + .024) for x in lin(-w - .03, w + .03, 61)]); valance(b, E, .20, YELLOW, s("va"), (0, -1., 0), .30, .045, trim=None); n = unit((0, -dz, D))
    for x in Xb[1:-1]: stitches(b, [A([x, -.004 - (D + .022) * v, zf(v, x) + .0068]) for v in lin(.03, .97, 26)], n, 6, .018)
    for x0, v0, w_, h_, m in ((-.98, .55, .26, .24, CANVAS), (.98, .30, .22, .20, YELLOW)):
        Q = np.array([[A([x0 + w_ * (p - .5), -.004 - (D + .022) * (v0 + h_ * (q - .5)), zf(v0 + h_ * (q - .5), x0 + w_ * (p - .5)) + .0085]) for q in lin(0, 1, 5)] for p in lin(0, 1, 5)]); cloth(b, Q, m, s("pa", x0)); Q = Q + n * .0032; [stitches(b, L2, n, 5, .013) for L2 in (Q[0], Q[-1], Q[:, 0], Q[:, -1])]
    G_ = np.array([[(-w - .012 - .008 * math.sin(math.pi * u), -.010 - (D + .004) * u, zf(u, -w) - .010 - (t * (.42 - .20 * u))) for t in lin(0, 1, 6)] for u in lin(0, 1, 11)]); cloth(b, G_, YELLOW, s("sd"), up=(-1, 0, 0), grime=.5)          # side cloth on the weather side only
    ctx.hulls.append([(x, y, z) for x in (-w - .03, w + .03) for y, z in ((0, -.05), (0, .035), (-D - .02, -dz + .02), (-D - .02, -dz - .03))]); ctx.hbox(-w - .03, w + .03, -D - .05, -D - .02, -dz - .17, -dz + .02)
    return done(ctx, module=None, pivot="middle of the upper edge on the wall face", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-58, ground_z=-2.75), close=dict(at=(.5, -.7, -.3), az=-58, pitch=14, dist=2.0), notes="Fixed awning, 3.06 x 1.07 m, mended several times: yellow stripes, one width in another stripe, one in plain canvas, two patches, a spliced front rail with iron bands. The strut on the right was lost, a rope from the wall holds the rail. Mount the upper edge at 2.75 m; the scallops then end 2.04 m above the street.")

# ---------------------------------------------------------------- 2575 sign bracket from a grown knee, two boards
KNEE_Z = .702
def mknee(seed):
    """Origin: middle of the wall plate at the lower end."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); T(b, -.075, .075, .0, .92, .0, .055, FRESH, s("wp"), "v", FR, r=.010, checks=2); [dbolt(b, (x, -.055, z), (0, -1, 0), .015, 5) for x, z in ((0, .06), (0, .86))]
    P = smooth([(0, -.082, .10), (0, -.105, .34), (0, -.17, .56), (0, -.33, .72), (0, -.60, .785), (0, -.95, .80)], 3); n = len(P); h = np.interp(lin(0, 1, n), [0, .18, .45, .60, 1], [.090, .115, .155, .135, .070]); sweep(b, P, .078, h, (1, 0, 0), TIMBER, s("kn"), .5, bevel=.18); T(b, -.034, .034, .74, .86, .055, .30, TIMBER, s("tn"), "w", FR, r=.006)          # grown crook of an old boat, its long arm carries the sign
    j = int(n * .52); d = unit(P[j + 1] - P[j - 1]); c = P[j]; up = np.cross((1., 0, 0), d)
    for q in (-1, 1):                                       # crack in the bend between two iron plates
        O = c + A([q * .0405, 0, 0]); R = np.stack([d * (1), up * q * 1., np.cross(d, up * q)], 1); fr = (O, R); flat(b, fr, [(-.19, -.022), (.19, -.022), (.20, 0), (.19, .022), (-.19, .022), (-.20, 0)], .005, .006, IRON, 5); [dbolt(b, P3(fr, u, 0, .005), R[:, 2], .012, 5) for u in (-.15, -.05, .05, .15)]
    [sweep(b, [P[k] + (up_ := np.cross((1., 0, 0), unit(P[k + 1] - P[k - 1]))) * 0 + A([sx * .043, 0, 0]) + up_ * sy * (h[k] / 2 + .003) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))], .026, .004, unit(P[k + 1] - P[k - 1]), IRON, 6) for k in (int(n * .20), int(n * .80))]
    for y in (-.42, -.86): z = float(np.interp(-y, -P[:, 1], P[:, 2])) - .042; eye_bolt(b, (0, y, z), (0, 0, -1), 5, .017)
    tube(b, [(0, -.925, .835), (0, -.55, .905), (0, -.060, .985)], .006, IRON, 7, 5); T(b, -.024, .024, .935, 1.03, .0, .008, IRON, 6, "v", FR, r=.002); eye_bolt(b, (0, -.008, .985), (0, -1, 0), 6, .013); ctx.hbox(-.075, .075, -.055, 0, 0, .92); ctx.hulls.append([(x, y, z) for x in (-.04, .04) for y, z in ((-.05, .1), (-.16, .25), (-.95, .76), (-.95, .84), (-.05, .86))])
    return done(ctx, module=None, pivot="lower end of the wall plate, middle, on the wall face", connections=[("sign", (0, -.64, KNEE_Z), (0, 0, -1)), ("wall", (0, 0, .46), (0, 1, 0))], view=dict(az=-46, ground_z=-2.20), close=dict(at=(0, -.35, .6), az=-42, pitch=2, dist=1.5), notes="Sign bracket from the grown knee of an old boat. The bend cracked and is held by two iron plates with four bolts, the wall plate is new, a rod to the wall relieves the tip. The boards hang from two eyes 0.44 m apart, middle 0.64 m from the wall. Mount the lower end at 2.35 m.")
def _eyes(b, z=0.): [(chain(b, [(0, y, -.004 + z), (0, y, -.085 + z)], .0042, 5)) for y in (-.22, .22)]
def mboard_cask(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); R0, R1 = .235, .262; _eyes(b); c = A([0, 0, -.085 - .27]); r = np.random.default_rng(seed); m = 18          # head of an old cask with a hand's breadth of its staves
    for k in range(m):
        t0, t1 = 2 * math.pi * k / m + .004, 2 * math.pi * (k + 1) / m - .004; mt = FRESH if k == 4 else TIMBER; lo = [c + A([-.075, ro * math.cos(t), ro * math.sin(t)]) for ro in (R1 - .014, R1 + .006) for t in ((t0, t1) if ro < R1 else (t1, t0))]; hi = [c + A([.075 + r.uniform(-.012, .004), ro * math.cos(t), ro * math.sin(t)]) for ro in (R1 - .022, R1 - .002) for t in ((t0, t1) if ro < R1 - .01 else (t1, t0))]; loft_out(b, [lo, hi], mt, s("st", k), .5)
    for x, rr in ((-.052, R1 + .0095), (.044, R1 + .0025)): sweep(b, [c + A([x, rr * math.cos(t), rr * math.sin(t)]) for t in lin(0, 2 * math.pi, 41)], .026, .0035, (1, 0, 0), IRON, 5, .6)
    f = (c + A([-.045, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)); e = lin(-R0 - .012, R0 + .012, 6); [prism(b, ccw([(p, z) for p, z in [(u, math.sqrt(max((R0 + .012) ** 2 - u * u, 1e-6))) for u in lin(a_ + .0012, c_ - .0012, 7)] + [(u, -math.sqrt(max((R0 + .012) ** 2 - u * u, 1e-6))) for u in lin(c_ - .0012, a_ + .0012, 7)]]), f, .022, (P_CREAM, P_CREAM, FRESH, P_CREAM, P_CREAM)[k], s("hd", k), math.pi / 2, grime=.4) for k, (a_, c_) in enumerate(zip(e[:-1], e[1:]))]; T(b, -.20, .20, -.035, .035, -.052, -.0225, TIMBER, 5, "u", f, r=.005)
    [(eye_bolt(b, c + A([0, y, math.sqrt((R1 + .002) ** 2 - y * y)]), (0, 0, 1), 5, .013), chain(b, [(0, y, -.085), c + A([0, y, math.sqrt((R1 + .002) ** 2 - y * y) + .022])], .0042, 6)) for y in (-.18, .18)]; ctx.hulls.append([tuple(c + A([x, (R1 + .01) * math.cos(t), (R1 + .01) * math.sin(t)])) for x in (-.075, .075) for t in lin(0, 2 * math.pi, 13)[:-1]])
    return done(ctx, module=None, pivot="middle between the two chains, at the eyes of the bracket", connections=[("eyes", (0, 0, 0), (0, 0, 1))], view=dict(az=-150, ground_z=-2.9, pad=1.5), close=dict(at=tuple(c), az=-152, pitch=6, dist=1.1), notes="Sign from the head of an old cask, 0.54 m across: eighteen staves cut short, two hoops, painted head boards without lettering, one of them new.")
def mboard_keys(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); W_, H, zt = .72, .44, -.105; _eyes(b, 0); f = (A([-.014, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1))
    ck = [(-.36, -.20), (-.20, -.216), (-.02, -.196), (.14, -.214), (.36, -.202)]; up_ = [(u, zt + z) for u, z in ck]; r2 = [(-.36, zt - .0), (-.30, zt + .0), (.30, zt + .0), (.36, zt - .0)]
    for k, (P, m) in enumerate(((up_, P_DEEP), ([(u, z - .0045) for u, z in up_], P_DEEP))):          # board split along the grain, held by three butterfly keys
        for (u0, z0), (u1, z1) in zip(P[:-1], P[1:]): Q = [(u0, z0), (u1, z1), (u1, zt), (u0, zt)] if k == 0 else [(u0, zt - H), (u1, zt - H), (u1, z1), (u0, z0)]; prism(b, ccw(Q), f, .028, m, s("bd", k), 0., grime=.5)
    for u, z in ((-.24, -.210), (.03, -.199), (.27, -.207)): [prism(b, ccw([(u - .011, zt + z), (u + .011, zt + z), (u + .028, zt + z + .046 * q), (u - .028, zt + z + .046 * q)]), mv(f, w=.0025), .012, FRESH, s("ky", u, q), math.pi / 2, grime=.2) for q in (-1, 1)]
    [mould(b, g_, -.325, .325, zt - H + .035, zt - .035, .0005, P_MUST, s("mo", k), .012) for k, g_ in enumerate((f, (A([.014, 0, 0]), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1))))]
    for y in (-.22, .22): [T(b, -y - .014, -y + .014, zt - .10, zt + .012, *w_, IRON, 6, "v", f, r=.002) for w_ in ((.0005, .0045), (-.0325, -.0285))]; ring(b, (0, y, zt + .014), .014, .004, (1, 0, 0), IRON, 5, 12, 6)
    ctx.hbox(-.016, .016, -W_ / 2, W_ / 2, zt - H, zt); return done(ctx, module=None, pivot="middle between the two chains, at the eyes of the bracket", connections=[("eyes", (0, 0, 0), (0, 0, 1))], view=dict(az=-150, ground_z=-2.9, pad=1.5), close=dict(at=(0, 0, -.32), az=-152, pitch=6, dist=1.1), notes="Old sign board, 0.72 x 0.44 m, split along the grain and joined again with three butterfly keys; both sides painted, no lettering.")

# ---------------------------------------------------------------- 2576 pilasters: one patched with brick, one held by iron bands
def _mpil(ctx, seed, brick=(), bands=(), new=()):
    b = ctx.b; s = Sd(seed); r = np.random.default_rng(seed); w = .215; D = .105; bx(b, FR, -w + .02, w - .02, ZB + .01, 2.98, .004, D - .035, GRIT, 3, "v", r=0, grime=1.)
    hew(b, (2 * w + .09, D + .045, .34), (0, -(D + .045) / 2, ZB + .17), I3, LIME, s("b0"), r=.014, amp=.004, chips=.012, moss=.3, wet=.2); hew(b, (2 * w + .05, D + .025, .145), (0, -(D + .025) / 2, .115), I3, LIME, s("b1"), r=.022, amp=.003, chips=.010, moss=.1)
    Z_ = [.190, .585, .960, 1.330, 1.720, 2.085, 2.500]
    for k, (z0, z1) in enumerate(zip(Z_[:-1], Z_[1:])):
        if k in brick:
            n = round((z1 - z0) / .0755); h = (z1 - z0) / n; bx(b, FR, -w + .012, w - .012, z0, z1, .002, D - .012, GRIT, 4, r=0, grime=.7)
            for j in range(n): q = (-w, -.0015 - .0, w) if j % 2 == 0 else (-w, -w * .5, w * .5, w); [bx(b, FR, p + .004, e - .004, z0 + j * h + .004, z0 + (j + 1) * h - .004, .0, D + r.uniform(-.004, .003), BRICKFACE, s("bk", k, j, p), r=.004, jit=.0015, grime=.45) for p, e in zip(q[:-1], q[1:])]
        elif k in new: bx(b, FR, -w, w, z0 + .003, z1 - .003, .0, D + .003, LIME, s("n", k), r=.004, jit=.0, grime=.15)          # freshly dressed stone with sharp edges
        else: hew(b, (2 * w, D, z1 - z0 - .006), (0, -D / 2, (z0 + z1) / 2), I3, LIME, s("d", k), r=.013, amp=.0035, chips=.012, grime=.5)
    hew(b, (2 * w + .05, D + .025, .075), (0, -(D + .025) / 2, 2.5385), I3, LIME, s("c0"), r=.022, amp=.002, chips=.008); extr(b, [(-w, 0, 2.577), (w, 0, 2.577)], [(0, 0), (D, 0), (D + .010, .05), (D + .030, .10), (D + .034, .125), (0, .125)], LIME, s("c1"), .5); hew(b, (2 * w + .10, D + .055, .150), (0, -(D + .055) / 2, 2.779), I3, LIME, s("c2"), r=.012, amp=.003, chips=.014, grime=.5); hew(b, (2 * w + .14, D + .075, .143), (0, -(D + .075) / 2, 2.9275), I3, LIME, s("c3"), r=.014, amp=.003, chips=.012, grime=.55)
    f = (A([0, -D, 0]), FR[1])
    for z in bands:                                         # flat iron round the shaft, tightened with a bolt at the front
        [ts(b, (q * (w + .0045), .0, z), (q * (w + .0045), -D - .004, z), .006, .050, IRON, s("s", q), up=(0, 0, 1), checks=0, r=.0015) for q in (-1, 1)]; [T(b, *sorted((q * .020, q * (w + .007))), z - .025, z + .025, .0065, .0125, IRON, s("f", z, q), "u", f, r=.0015) for q in (-1, 1)]; [T(b, *sorted((q * .016, q * .022)), z - .025, z + .025, .0065, .048, IRON, s("l", z, q), "v", f, r=.0015) for q in (-1, 1)]; rod(b, P3(f, -.040, z, .032), P3(f, .040, z, .032), .007, IRON, 5, 8); [lathe(b, [(0, 0), (.013, 0), (.013, .010), (0, .010)], P3(f, q * .0225, z, .032), (q, 0, 0), 6, IRON, 6) for q in (-1, 1)]
    footed(b, .3, .45); ctx.hbox(-w - .045, w + .045, -D - .045, 0, ZB, .19); ctx.hbox(-w, w, -D, 0, .19, 2.50); ctx.hbox(-w - .07, w + .07, -D - .075, 0, 2.50, 3.); return f
MP = dict(module=None, pivot="middle of the pilaster on the wall face, floor level; street 0.15 m lower", connections=[("joint", (0, 0, 0), (0, 1, 0)), ("top", (0, 0, HS), (0, 0, 1))])
def mpil_brick(seed):
    ctx = Ctx(seed); f = _mpil(ctx, seed, brick=(1, 2), new=(3,)); b = ctx.b; cramp(b, f, .02, 1.72, 5, .15, math.pi / 2); return done(ctx, **MP, view=dict(az=-62, ground_z=ZS), close=dict(at=(0, -.1, .95), az=-58, pitch=2, dist=1.6), notes="Limestone pilaster, 0.43 m wide, 3.0 m high, 0.105 m proud. Two drums of the shaft were rebuilt in brick, the stone above them is newly cut and tied to the next one with an iron cramp. Set it on the joint of two bays; both sides may meet the strips of 0.24 m that the fronts leave free.")
def mpil_bands(seed):
    ctx = Ctx(seed); f = _mpil(ctx, seed, bands=(.77, 1.52), new=(5,)); b = ctx.b; P = [(-.12, .40), (-.075, .62), (-.10, .84), (-.03, 1.04), (-.045, 1.27), (.03, 1.46), (.01, 1.66)]; sweep(b, [P3(f, u, z, .0012) for u, z in P], .0065, .0022, f[1][:, 2], GRIT, 5, .9); cramp(b, f, -.055, 1.15, 6, .16, .15); return done(ctx, **MP, view=dict(az=-62, ground_z=ZS), close=dict(at=(0, -.1, 1.2), az=-58, pitch=2, dist=1.6), notes="The same pilaster with a crack through four drums, held by two iron bands with tightening bolts and one cramp; the top drum is new.")

# ---------------------------------------------------------------- 2577 tile border: chevrons, with the replacements of several masons
CT = 1 / 6                                                 # width of a tile
def _chev(b, f, n, seed, odd=None):
    """n tiles from u = 0. odd = {number: kind} replaces a tile: 'plain', 'dots', 'turned', 'brick', 'mortar'."""
    s = Sd(seed); odd = odd or {}; r = np.random.default_rng(seed); u1 = n * CT; bx(b, f, .0005, u1 - .0005, .004, .286, .0, .009, GRIT, 3, r=0, grime=.7); arm = .034
    for i in range(n):
        a, c = i * CT + .0015, (i + 1) * CT - .0015; k = odd.get(i); w = .019 + r.uniform(-.0012, .0008); v0, v1 = .052, .052 + CT
        if k == "mortar": sheet(b, f, a, c, v0, v1, .012, GRIT, s("mo", i), 7, 7, .006); continue
        if k == "brick": [bx(b, f, a, c, v0 + .084 * j + .003, v0 + .084 * (j + 1) - .003, .0, w - .003, BRICKFACE, s("bk", i, j), r=.004, jit=.0015) for j in (0, 1)]; continue
        bx(b, f, a, c, v0 + .0015, v1 - .0015, .006, w, TERRA if k == "plain" else CREAM if k == "dots" else CREAMG, s("t", i), r=.0025, grime=.3); m, h = (a + c) / 2, w
        if k == "dots": [boss(b, [(0, .0065), (.010, .005), (.015, -.001)], P3(f, m + dx, (v0 + v1) / 2 + dz, h), f[1][:, 2], 12, GLAZE, 5) for dx, dz in ((0, 0), (-.045, .045), (.045, .045), (-.045, -.045), (.045, -.045))]
        elif k != "plain":
            q = -1 if k == "turned" else 1; vc = (v0 + v1) / 2; hh = CT / 2 - .002
            for off, mt in ((-.062, GLAZE), (.0, GLAZE)):   # two chevrons per tile, relief with a flat back
                for sg in (-1, 1): P = [(m, vc + q * (off + .058)), (m, vc + q * (off + .058 - arm)), (m + sg * (CT / 2 - .0016), vc + q * (off + .058 - arm - .050)), (m + sg * (CT / 2 - .0016), vc + q * (off + .058 - .050))]; P = clip_poly(clip_poly(ccw(P), (0, 1.), v1 - .003), (0, -1.), -(v0 + .003)); P is not None and prism(b, ccw(P), mv(f, w=h + .0045), .006, mt, s("cv", i, off, sg), 0., grime=.3)
    for z0, z1, w, mt in ((.0, .050, .026, GLAZE), (.052 + CT + .002, .284, .030, CREAMG)):          # edging tiles, half the length of the chevrons apart
        for j in range(n + 1):
            p, e = max(0, (j - .5) * CT), min(u1, (j + .5) * CT)
            if e - p > .01: bx(b, f, p + .0014, e - .0014, z0 + .002, z1, .004, w + r.uniform(-.001, .0008), (TERRA if (j, z0) in odd else mt), s("ed", z0, j), r=.007, grime=.35)
def _strip(odd, note, name):
    def run(seed): ctx = Ctx(seed); _chev(ctx.b, FR, 6, seed, odd); ctx.hbox(0, 1, -.030, 0, 0, .286); return done(ctx, module=(1., 0, .286), tiles=("x",), pivot="lower left corner on the wall face", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 0, 0), (1, 0, 0))], view=dict(az=-64, pad=1.2, ground_z=-.6), close=dict(at=(.5, 0, .14), az=-62, pitch=6, dist=.95), notes=note)
    return run
mchev_a = _strip({2: "plain", 4: "turned"}, "Border of chevron tiles with moulded edging, 1.00 x 0.286 m, 30 mm deep, tiles in x. One tile was replaced by unglazed clay, one was set upside down.", "a")
mchev_b = _strip({1: "dots", 5: "mortar", (3, .0): 1}, "Second length with other repairs: a dotted tile from another workshop, one gap filled with mortar, one clay piece in the lower edging. Mix it with A so that the repairs do not repeat.", "b")
mchev_c = _strip({3: "brick"}, "Third length with one repair: two pieces of brick in place of a tile.", "c")
def mchev_corner(seed):
    ctx = Ctx(seed); b = ctx.b; _chev(b, (A([-2 * CT, 0, 0]), FR[1]), 2, seed); _chev(b, FX, 2, seed + 1, {0: "plain"}); bx(b, (A([0, 0, 0]), np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1)), .0004, .034, .0, .288, .0004, .034, TERRA, 5, "v", r=.009, grime=.4); ctx.hbox(-2 * CT, 0, -.030, 0, 0, .286); ctx.hbox(0, .030, 0, 2 * CT, 0, .286)
    return done(ctx, module=None, pivot="outer wall corner, lower edge", connections=[("left", (-2 * CT, 0, 0), (-1, 0, 0)), ("right", (0, 2 * CT, 0), (0, 1, 0))], view=dict(az=-50, pad=1.2, ground_z=-.6), close=dict(at=(0, 0, .14), az=-46, pitch=8, dist=.9), notes="Outer corner of the chevron border, 0.333 m to either side, with a terracotta corner bead.")

# ---------------------------------------------------------------- 2578 number in a niche, one tile replaced
def _pniche(ctx, seed):
    b = ctx.b; s = Sd(seed); W_, H, d = .40, .30, .045; bw = .062
    for k, (u0, u1, v0, v1, g_) in enumerate(((-W_ / 2, W_ / 2, -H / 2, -H / 2 + bw, "u"), (-W_ / 2, .03, H / 2 - bw, H / 2, "u"), (.034, W_ / 2, H / 2 - bw, H / 2, "u"), (-W_ / 2, -W_ / 2 + bw, -H / 2 + bw + .001, H / 2 - bw - .001, "v"), (W_ / 2 - bw, W_ / 2, -H / 2 + bw + .001, H / 2 - bw - .001, "v"))): bx(b, FR, u0, u1, v0, v1, -.045, .028, LIME if k != 2 else BRICKFACE, s("st", k), g_, hewn=(k != 2), r=.007, grime=.45, moss=.1 if k == 0 else 0, **(dict(amp=.002, chips=.008) if k != 2 else {}))
    bx(b, FR, -W_ / 2 + bw - .004, W_ / 2 - bw + .004, -H / 2 + bw - .004, H / 2 - bw + .004, -.050, -.022, GRIT, 5, r=0, grime=.8); return s
def _ptile(b, x, mat, seed, h=.170, w_=.132): bx(b, FR, x - w_ / 2, x + w_ / 2, -h / 2, h / 2, -.028, -.010, mat, seed, "v", r=.004, grime=.25)
def mplaque(seed):
    ctx = Ctx(seed); b = ctx.b; s = _pniche(ctx, seed); f = (A([-.069, .010, 0]), FR[1]); sweep(b, [P3((A([0, .010, 0]), FR[1]), u, v, .0004) for u, v in ((-.134, .050), (-.110, .036), (-.086, .030), (-.058, .010), (-.040, .006), (-.004, -.022))], .003, .0012, (0, -1., 0), GRIT, 5, .9)
    _ptile(b, -.069, CREAMG, 6); _ptile(b, .069, GLAZE, 7)
    fz = (A([0, .010, 0]), FR[1]); [(ts(b, P3(fz, u - .011, v + .013, .0035), P3(fz, u + .011, v - .013, .0035), .0045, .003, BRASS, 5, up=(0, -1., 0), checks=0, r=.001), [rod(b, P3(fz, u + q * .011, v - q * .013, -.004), P3(fz, u + q * .011, v - q * .013, .005), .0022, BRASS, 5, 6) for q in (-1, 1)]) for u, v in ((-.112, .038), (-.022, -.010))]
    digit(b, "4", (-.066, -.002), .112, 5, -.0090, GLAZE); digit(b, "8", (.069, .0), .112, 8, -.0090, CREAMG); ctx.hbox(-.20, .20, -.030, .045, -.15, .15)
    return done(ctx, module=None, pivot="middle of the plaque on the wall face", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-64, ground_z=-1.70, pad=1.6), close=dict(at=(0, 0, 0), az=-68, pitch=4, dist=.62), notes="Number 48 on two tiles in a stone frame, 0.40 x 0.30 m, the tiles 1 cm behind the wall face. The 4 has a crack held by two brass staples; the 8 was made later, light on dark. A brick closes a broken corner of the frame. Cut 5 cm deep into the wall or leave the frame 28 mm proud.")
def mplaque_blank(seed):
    ctx = Ctx(seed); b = ctx.b; _pniche(ctx, seed); _ptile(b, -.069, CREAMG, 6); _ptile(b, .069, GLAZE, 7); ctx.hbox(-.20, .20, -.030, .045, -.15, .15); return done(ctx, module=None, pivot="middle of the plaque on the wall face", connections=[("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-64, ground_z=-1.70, pad=1.6), close=dict(at=(0, 0, 0), az=-68, pitch=4, dist=.62), notes="The same frame with two empty tiles for your own figures.")

# ---------------------------------------------------------------- 2579 standing show case with shelves that hang in toothed rails
O6 = dict(w=.56, d=.42, z0=.62, z1=1.66)
def _mcase(seed):
    """Origin: middle of the back edge on the ground, wall behind it at y = 0; front at -Y."""
    ctx = Ctx(seed); b = ctx.b; g = Buf(); s = Sd(seed); w, d, z0, z1 = O6["w"], O6["d"], O6["z0"], O6["z1"]; m = TIMBER; f = POSTF(0, -d, 0, -1)
    leg = [(0, 0), (.020, 0), (.026, .05), (.018, .09), (.030, .30), (.022, .44), (.034, .47), (.026, .50), (.034, .53), (.034, z0 - .055), (0, z0 - .055)]
    for x in (-w + .04, w - .04):
        for y in (-.045, -d + .045):
            if x > 0 and y < -.2: T(b, x - .030, x + .030, .072, z0 - .0555, -y - .030, -y + .030, FRESH, s("lg"), "v", r=.005); [bx(b, FL, x - .11, x + .11, y - .055, y + .055, .036 * k + .0005, .036 * (k + 1) - .0005, TIMBER if k else BRICKFACE, 5 + k, "u", r=.004) for k in (0, 1)]
            else: lathe(b, leg, (x, y, 0), n=14, mat=P_DEEP, seed=5, along=True)
    [T(b, -w + .06, w - .06, z0 - .115, z0 - .0555, *w_, P_DEEP, s("ap", w_[0]), "u", FR, r=.005) for w_ in ((.03, .052), (d - .052, d - .03))]; [T(b, *((-d + .06, -.06) if q > 0 else (.06, d - .06)), z0 - .115, z0 - .0555, w - .052, w - .030, P_DEEP, s("as", q), "u", FX if q > 0 else (np.zeros(3), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), r=.005) for q in (-1, 1)]
    boards(b, FL, -w, w, -d, .0, z0 - .055, z0 - .020, "u", s("bt"), .13, .17, mat=P_DEEP); boards(b, FL, -w - .02, w + .02, -d - .025, .0, z1, z1 + .030, "u", s("tp"), .13, .17, mat=P_DEEP)
    [T(b, *sorted((q * w, q * (w - .045))), z0 - .020, z1, y - .045, y, P_DEEP, s("po", q, y), "v", FR, r=.006, wear=.004) for q in (-1, 1) for y in (d, .048)]; boards(b, FR, -w + .045, w - .045, z0 - .018, z1, .004, .016, "v", s("bk"), .10, .14, mat=P_CREAM)
    [T(b, -w + .045, w - .045, *z, d - .043, d - .002, P_DEEP, s("rl", z[0]), "u", FR, r=.005) for z in ((z0 - .0195, z0 + .030), (z1 - .040, z1 - .0005))]
    for q in (-1, 1):                                       # sides: panel on the left (glass broken once), glass on the right
        fs = POSTF(q * (w - .002), 0, q, 0); u0, u1 = ((-d + .045, -.048) if q > 0 else (.048, d - .045)); [T(b, u0, u1, *z, -.040, -.002, P_DEEP, s("sr", q, z[0]), "u", fs, r=.005) for z in ((z0 - .0195, z0 + .030), (z1 - .040, z1 - .0005))]
        if q > 0: gl(g, fs, rect(u0 - .004, u1 + .004, z0 + .026, z1 - .036), -.018, 5, .004)
        else: mixed(b, fs, u0 - .003, u1 + .003, z0 + .028, z1 - .038, -.028, -.014, "v", s("sp"), [P_DEEP, FRESH], .08, .11)
    xm = .03; T(b, xm - .016, xm + .016, z0 + .030, z1 - .040, d - .040, d - .006, P_DEEP, s("mu"), "v", FR, r=.004); gl(g, f, rect(-w + .042, xm - .013, z0 + .027, z1 - .037), -.020, 5, .004)
    for P in ([(xm + .013, z0 + .027), (w - .042, z0 + .027), (w - .042, 1.308), (xm + .013, 1.018)], [(xm + .013, 1.0205), (w - .042, 1.3105), (w - .042, z1 - .037), (xm + .013, z1 - .037)]): gl(g, f, P, -.020, 6, .004)          # right pane: cracked, both halves held in a strip of lead
    came(b, f, [(xm + .012, 1.0193), (w - .041, 1.3093)], -.018, 5, h=.014, t=.0085); [boss(b, [(0, .009), (.013, .007), (.018, .0)], P3(f, u_, v_, -.018), (0, -1, 0), 14, LEAD, 5) for u_, v_ in ((.20, 1.114), (.37, 1.208))]
    for x in (-w + .055, w - .073):                         # toothed rails and the battens that hang in them
        for y in (-.075, -d + .085):
            n = 9; zt = lin(z0 - .015, z1 - .06, n + 1); P = [(0, zt[0])] + [p for a_, c_ in zip(zt[:-1], zt[1:]) for p in ((.018, a_), (.018, a_ + (c_ - a_) * .55), (.006, c_ - .002))] + [(0, zt[-1])]; fq = (A([x, y, 0]), np.stack([(1. if x < 0 else -1., 0, 0), (0, 0, 1.), (0, -1. if x < 0 else 1., 0)], 1)); [prism(b, ccw([(0, a_), (.018, a_), (.018, a_ + (c_ - a_) * .55), (.006, c_ - .002), (0, c_ - .002)]), fq, .018, TIMBER, s("rt", x, y, a_), math.pi / 2, grime=.4) for a_, c_ in zip(zt[:-1], zt[1:])]
    zs = (.915, 1.200, 1.41)
    for j, z in enumerate(zs): [T(b, *sorted((q * (w - .056), q * (w - .080))), z - .028, z - .0005, .06, d - .055, TIMBER, s("bn", j, q), "w", FR, r=.003) for q in (-1, 1)]; dp = (0, .0, .10)[j]; boards(b, FL, -w + .056, w - .056, -d + .06 + dp, -.022, z, z + .018, "u", s("sh", j), .10, .14, mat=(TIMBER, FRESH, TIMBER)[j]) if j != 0 else bx(b, FL, -w + .056, w - .056, -d + .06, -.022, z, z + .016, SLATE, 5, "u", r=.003)
    ctx.hbox(-w - .02, w + .02, -d - .025, 0, z0 - .06, z1 + .03); [ctx.hbox(x - .035, x + .035, y - .035, y + .035, 0, z0 - .05) for x in (-w + .04, w - .04) for y in (-.045, -d + .045)]
    return ctx, g, dict(module=None, pivot="middle of the back edge on the ground, wall at y = 0", connections=[("shelf_1", (0, -.20, .931), (0, 0, 1)), ("shelf_2", (0, -.20, 1.218), (0, 0, 1)), ("shelf_3", (0, -.16, 1.428), (0, 0, 1)), ("wall", (0, 0, 1.1), (0, 1, 0))], view=dict(az=-60), close=dict(at=(.05, -.3, 1.15), az=-60, pitch=6, dist=1.5), notes="Standing show case for the wall beside a shop door, 1.12 x 0.44 m, 1.69 m high. The shelves hang in toothed rails and can be moved; one is a slab of slate, one is new wood. The cracked front pane is held by a strip of lead with two discs, the left side is boarded up, one turned leg was replaced by a square one on two blocks.")
mcase_body, mcase_glass = front_mesh(_mcase), glass_mesh(_mcase)
def _mcgoods(ctx, b, s, r):
    z0 = O6["z0"] - .0197
    for k, (x, h, r_, mt, kd) in enumerate(((-.36, .20, .075, GLAZE, "jar"), (-.14, .16, .08, TERRA, "crock"), (.10, .22, .060, CREAM, "bottle"), (.33, .17, .085, GLAZE, "lidded"))): pot(b, (x, -.21 - .02 * (k % 2), z0), h, r_, mt, 5 + k, kd, 14)
    [bolt_of_cloth(b, (x, -.20, .9312 + .044), (.03 * k, 1, 0), .24, .043, mt, s("b", k)) for k, (x, mt) in enumerate(((-.36, LINEN), (-.26, STRIPE), (-.16, CANVAS)))]; [vessel(b, (x, -.20, .9312), s("v", x), .042, .20 + .03 * (k % 2), (G_SEA, G_AMBER, PANE)[k]) for k, x in enumerate((.10, .22, .34))]
    [pot(b, (x, -.20, 1.2182), .09 + .03 * (k % 2), .042, (CREAM, GLAZE)[k % 2], 7 + k, ("bowl", "jar")[k % 2], 12) for k, x in enumerate(lin(-.36, .36, 6))]; [spool(b, (x, -.15, 1.4282), s("sp", x), (CANVAS, ROPE, LINEN, YELLOW, CANVAS)[k]) for k, x in enumerate(lin(-.30, .30, 5))]
    ctx.hulls.append(core.box_hull(-.45, .45, -.32, -.08, O6["z0"], 1.5)); return dict(view=dict(az=-60), close=dict(at=(0, -.2, 1.0), az=-60, pitch=10, dist=1.4))
mcase_goods = goods(_mcgoods, "same origin as the case", "Goods for the repaired show case: jars, cloth, bottles, bowls and spools on four levels.")

# ---------------------------------------------------------------- 2580 signal arm in front of a lamp
def marm_lamp(seed):
    """Origin: middle of the back plate."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); T(b, -.095, .095, -.26, .40, .0, .022, TIMBER, s("bp"), "v", FR, r=.006, checks=1); T(b, -.095, .095, .30, .40, .0225, .027, IRON, 5, "u", FR, r=.002); [dbolt(b, (x, -.022, z), (0, -1, 0), .010, 5) for x in (-.070, .070) for z in (-.23, .22)]
    c = A([0, -.115, .0]); T(b, -.070, .070, -.105, .090, .024, .185, IRON, s("bx"), "v", FR, r=.006, grime=.5); T(b, -.082, .082, -.120, -.1055, .024, .196, IRON, 6, "u", FR, r=.004); loft_out(b, [[(x * k, -.105 + y * k, .0905 + h) for x, y in ((-.090, .083), (-.090, -.098), (.090, -.098), (.090, .083))] for k, h in ((1., .0), (1., .008), (.42, .062), (.42, .080))], SHEETCU, 5, .5); lathe(b, [(0, .170), (.034, .170), (.040, .176), (.012, .198), (0, .200)], (0, -.105, .0), n=14, mat=SHEETCU, seed=6)          # lamp box with a ribbed copper hood
    f = (A([0, -.185, -.008]), FR[1]); lathe(b, [(.050, .0), (.064, .0), (.066, .006), (.066, .034), (.060, .040), (.054, .038), (.050, .026), (.050, .0)], P3(f, 0, 0, 0), (0, -1, 0), 28, BRASS, 5); lathe(b, [(.0515, .003), (.045, .012), (.034, .017), (.018, .0195), (0, .020)], P3(f, 0, 0, .006), (0, -1, 0), 24, G_AMBER, 5); lathe(b, [(0, .0005), (.045, .0005), (.045, .004), (0, .004)], P3(f, 0, 0, 0), (0, -1, 0), 20, GLOW, 5)
    lathe(b, [(0, 0), (.032, 0), (.032, .006), (.018, .012), (.015, .20), (.010, .205), (.010, .232), (0, .236)], (0, -.027, .345), (0, -1, 0), 16, IRON, 5)          # axle of the arm
    T(b, .072, .088, .275, .291, .027, .275, IRON, 6, "w", FR, r=.002); eye_bolt(b, (-.072, -.022, -.19), (0, -1, 0), 5, .012)
    tin_patch(b, (A([-.070, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), .105, -.02, .0005, .09, .07, 5); ctx.hbox(-.095, .095, -.03, 0, -.26, .40); ctx.hbox(-.09, .09, -.23, -.02, -.12, .20)
    return done(ctx, module=None, pivot="middle of the back plate on the wall face", connections=[("axle", (0, -.240, .345), (0, -1, 0)), ("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-52, ground_z=-2.40, pad=1.5), close=dict(at=(0, -.1, .02), az=-50, pitch=4, dist=.95), notes="Lamp of a shift signal beside the shutter of a shop: iron box with an amber lens, copper hood, above it the axle of the arm. Put a spot light of about 1800 K in front of the lens while the night shift works. Mount it at about 2.40 m.")
def marm_arm(seed):
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); f = (np.zeros(3), FR[1]); L_ = .62; P = [(-.045, -.040), (.10, -.036), (L_, -.050), (L_ + .025, .0), (L_, .050), (.10, .036), (-.045, .040)]
    prism(b, ccw(P), mv(f, w=.009), .018, P_CREAM, s("a"), 0., grime=.4); prism(b, ccw([(.440, -.0455), (.520, -.0475), (.520, .0475), (.440, .0455)]), mv(f, w=.0105), .021, P_RED, s("b"), 0., grime=.4); lathe(b, [(0, -.016), (.030, -.016), (.030, .016), (0, .016)][::1], (0, 0, 0), (0, -1, 0), 18, IRON, 5); lathe(b, [(0, .016), (.014, .016), (.014, .026), (0, .028)], (0, 0, 0), (0, -1, 0), 6, BRASS, 5)
    for q in (-1, 1): T(b, .185, .365, -.018, .018, *sorted((q * .0092, q * .0170)), FRESH, s("sp", q), "u", f, r=.003); [dbolt(b, P3(f, u, 0, q * .017), (0, -q, 0), .006, 5) for u in (.205, .275, .345)]          # broken arm between two splints
    ts(b, P3(f, -.030, .0, -.0), P3(f, -.18, .0, -.0), .030, .010, IRON, 6, up=(0, -1., 0), checks=0, r=.002); lathe(b, [(0, -.020), (.050, -.020), (.056, -.012), (.056, .012), (.050, .020), (0, .020)], P3(f, -.215, 0, 0), (0, -1, 0), 20, IRON, 7)          # counterweight
    ts(b, P3(f, .0, -.026, -.006), P3(f, .0, -.300, -.006), .022, .008, IRON, 8, up=(0, -1., 0), checks=0, r=.002); disc_ = [(.075 * math.cos(t), -.353 + .075 * math.sin(t)) for t in lin(0, 2 * math.pi, 29)[:-1]]; prism(b, ccw(disc_), mv(f, w=-.002), .006, IRON, 9, 0., grime=.5); [dnail(b, P3(f, 0, v, -.002), (0, -1, 0), .005, 5) for v in (-.292, -.312)]          # shutter disc: covers the lens when the arm is level
    ring(b, P3(f, -.262, -.012, 0), .010, .003, (0, 1, 0), IRON, 5, 12, 6); ctx.hbox(-.27, L_ + .02, -.02, .02, -.05, .05); ctx.hbox(-.075, .075, -.0, .010, -.43, -.05)
    return done(ctx, module=None, pivot="axle of the arm", connections=[("axle", (0, 0, 0), (0, 1, 0))], view=dict(az=-56, ground_z=-2.75, pad=1.3), close=dict(at=(.2, 0, -.05), az=-56, pitch=6, dist=1.1), notes="Signal arm with a counterweight and a round iron shutter. Level (0 degrees): the disc covers the lamp, the shop is shut. Night shift: turned by -42 degrees about Y until it rests on the iron stop, the arm points up and the lamp is free. The arm broke once and is held between two splints.")
