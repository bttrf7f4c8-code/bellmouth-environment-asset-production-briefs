"""Roofs over the cut corners of the kit: 1.00 m (0730), 2.00 m (0230 and its versions) and 4.00 m (1230).

The slope over the slanting wall rises as fast as its two neighbours, measured along their eaves; so its hips run straight back from the two ends of the slanting wall (along x = c and y = c) and the neighbouring slopes
begin on the grid with ordinary panels. The facet itself is steeper, 46.7 degrees; its layers are thinner by the factor KF, so that boards, shakes and caps meet at the same height."""
from kc_base import *
from kit_build_a import shakes, roof_deck, RAF, EX, mv, brace
from kc_roof import NA, NB, VE, deck_half, fascia
PH_F = math.atan(.75 * math.sqrt(2)); CF, SF = math.cos(PH_F), math.sin(PH_F); KF = CF / CS
NU, NN = np.array([Q2, -Q2, 0]), np.array([Q2, Q2, 0]); NF = np.array([-Q2 * SF, -Q2 * SF, CF])
VF, VO = Q2 * CF * CS + SF * SN, Q2 * CF * -SN * .1425 + SF * CS * .1425                # v on the facet = VF * v on the neighbour + VO: courses run round the corner
def ff(c): return (np.array([0, c, 0.]), np.stack([NU, NN * CF + np.array([0, 0, SF]), NF], 1))                                    # plane of the facet, u from (0, c) to (c, 0)
def facet_shakes(b, c, seed, moss=.25, n0=-3):
    """Courses of split shakes over the facet, each as long as the facet is wide there."""
    f = ff(c); r = np.random.default_rng(seed); ex = EX * VF; A, C, S = [], [], []; n1 = int(round(6 * c)); L = c / Q2
    for j in range(n0, n1):
        v = VF * j * EX + VO                                 # a course lies .125 j above the wall head
        k = .125 * j / .75; half = max(L / 2 - k * Q2 + .19, .12); l_ = split_len(2 * half, .10, .22, r); A += list(L / 2 - half + np.cumsum(l_) - l_ / 2); C += [v] * len(l_); S += list(l_ - .003)
    A, C, S = map(np.array, (A, C, S)); N = len(A); ln = ex * 2.05; v1 = VF * n1 * EX + VO; sy = np.clip((v1 + .012 - C) / ln, .12, 1); ang = r.normal(0, .007, N); dz = np.abs(r.normal(0, .0022, N)); C2 = C + r.normal(0, .005, N) * (C > VF * n0 * EX + VO + .02); mo = np.clip(moss * (.35 + 1.3 * fbm3(np.c_[A * .8, C * .8, 0 * A + seed % 97], 5, 3)), 0, 1); k = r.choice([0, 3], N, p=(.7, .3))
    for v in (0, 3):
        q = k == v; [stamp2(b, g(slate_tpl(v, 1., ln, .016, .018)), mv(f, w=.1425 * KF), A[q], C2[q], TIMBER, seed + v, S[q], sy[q], ang[q], dz[q], moss=mo[q], uvrot=True, spread=.16) for g in (lambda t: t, under)]
def facet_strut(b, c, u, seed):
    """Strut from the slanting wall to a rafter tail; drawn for a wall along x, then turned."""
    g = Buf(); T(g, -.050, .050, -.80, -.105, .0, .060, TIMBER, key_seed(seed, "wp"), "v", r=.008, wear=.005, fix=(-.70, -.22)); [bolt(g, W(0, z, .0595), (0, -1, 0), .012, key_seed(seed, "b", z)) for z in (-.72, -.20)]; sweep(g, curve((0, -.055, -.655), (0, -.130, -.42), (0, -.262, -.292), 8), .070, .072, (1, 0, 0), TIMBER, key_seed(seed, "st"), .5, bevel=.13)
    g.xform(np.stack([NU, NN, (0, 0, 1.)], 1), np.array([0, c, 0]) + NU * u); b.merge(g)
def facet(b, c, seed, rafters, struts=(), bay=None, purlins=()):
    """Facet with its eave and the two hips beside it. bay = half width over which the eave stays above the little roof of a bay window."""
    s = lambda *k: key_seed(seed, *k); f = ff(c); L = c / Q2; top = np.array([c, c, .75 * c]); HX, HY = Line((c, -.5, -.375), top, NA, NF), Line((-.5, c, -.375), top, NF, NB)
    d_ = unit(np.array([0, 0, .1136]) - NN * .0601); fo = (np.array([0, c, -.375]) - NN * .3536, np.stack([NU, d_, np.cross(NU, d_)], 1)); inner = (fo[0] - fo[1][:, 2] * .0245, fo[1][:, 2]); side = lambda d: ((np.array([c - d, 0, 0]), np.array([1., 0, 0])), (np.array([0, c - d, 0]), np.array([0, 1., 0])))
    v1 = VF * 1.25 * c; ve = -.62; q = Buf()                                            # rafters and purlins end at the hip rafters
    for i, u in enumerate(rafters): T(q, u - .040, u + .040, (.02 if bay and abs(u - L / 2) < bay else ve), v1 + .05, .0015, .1012, TIMBER, s("rf", i), "v", f, r=.007, wear=.003, checks=1, grime=.6)
    for v in purlins: T(q, .0, L, v - .055, v + .055, -.0815, .0010, TIMBER, s("pu", v), "u", f, r=.008, checks=2)
    if bay: [T(q, L / 2 + u - .035, L / 2 + u + .035, ve, .32, .0805, .1008, TIMBER, s("lo", u), "v", f, r=.004, checks=0) for u in (-.95, -.32, .32, .95)]                                                                                    # flat lookouts instead of rafter tails above the bay
    b.merge(cut(q, *side(HQ), inner)); q = Buf(); boards(q, f, -.75, L + .75, ve, v1 + .03, .1012, .1213, "u", s("bd"), .13, .19, grime=.6); prism(q, [(-.75, ve), (L + .75, ve), (L + .75, v1 + .02), (-.75, v1 + .02)], mv(f, w=.1222), .005, GRIT, 3, grime=1.); b.merge(cut(q, *side(.002), inner)); q = Buf(); facet_shakes(q, c, s("sh")); b.merge(cut(q, *side(.002)))
    q = Buf(); lo = (-.0127, .1285); mids = [L / 2 - bay, L / 2 + bay] if bay else []; xs = [-.75, *mids, L + .75]
    for i, (a, e) in enumerate(zip(xs[:-1], xs[1:])): T(q, a, e, .068 if bay and i == 1 else lo[0], lo[1], -.024, .0, TIMBER, s("fa", i), "u", fo, r=.005, wear=.004, checks=1)
    [nail(q, P3(fo, u, z, -.0008), fo[1][:, 2], .0065, s("fn", u, z)) for u in rafters for z in (.03, .10) if not (bay and abs(u - L / 2) < bay)]; b.merge(cut(q, *side(.0008)))
    for i, ln in enumerate((HX, HY)):
        q = Buf(); line_rafter(q, ln, s("ht", i), depth=.150, u0=.030, u1=.62); line_rafter(q, ln, s("hr", i), depth=.255, u0=.632); b.merge(cut(q, ln.ends()[1])); q = Buf(); hip_cover(q, Line(ln.p0 - ln.h * .11 - (0, 0, .0825), top, *ln.n), s("hc", i), yokes=tuple(np.arange(.42, ln.LH - .1, .95) / (ln.LH + .11))); b.merge(cut(q, *Line(ln.p0 - ln.h * .11 - (0, 0, .0825), top, *ln.n).ends()))
    [facet_strut(b, c, u, s("su", u)) for u in struts]
def facet_hull(ctx, c): ctx.hulls.append([(x, y, max(-.375, .75 * (x + y - c)) + z) for x, y in ((c, -.5), (-.5, c), (c, c)) for z in (0., .20)])
CN = lambda c: [("side_x", (c, .5 * min(c, 2.), .375 * min(c, 2.)), (1, 0, 0)), ("side_y", (.5 * min(c, 2.), c, .375 * min(c, 2.)), (0, 1, 0)), ("eave_x", (c, -.25, -.1875), (1, 0, 0)), ("eave_y", (-.25, c, -.1875), (0, 1, 0)), ("hip", (c, c, .75 * c), (.7071, .7071, 0)), ("foot", (c / 2, c / 2, 0), (0, 0, -1))]
CPIV = "grid point of the outer corner that is cut off, at the wall head; same place as the angled wall below"
def cut_2m(seed):
    ctx = Ctx(seed); L = 2 / Q2; facet(ctx.b, 2., seed, (L / 2 - .99, L / 2 - .33, L / 2 + .33, L / 2 + .99), struts=(L / 2 - .66, L / 2 + .66), purlins=(1.023,)); facet_hull(ctx, 2.)
    return done(ctx, module=(G2, G2, 1.5), pivot=CPIV, connections=CN(2.), view=dict(az=-120, ground_z=-1.5), close=dict(at=(1.1, 1.1, .3), az=-128, pitch=26, dist=2.6), notes="Roof and eave over a corner cut off by 2.00 m (AngledCorner_Wall 0230, Bastion 1730, WindFacets 2230, GuardStone 2730). Fills the whole grid square: facet of 46.7 degrees, eave with two struts, and the two hips beside it with their rafters and caps, which reach 17 cm over the shakes of the neighbours. The neighbouring slopes go on with RoofPanel_2m and EaveExtension_2m from the next grid line; RidgeJoint_Hip goes on at the top corner. Only for a hipped roof, not under a gable.")
def cut_4m(seed):
    ctx = Ctx(seed); L = 4 / Q2; m = L / 2; facet(ctx.b, 4., seed, tuple(m + x for x in (-2.31, -1.65, -.99, -.33, .33, .99, 1.65, 2.31)), struts=(m - 1.65, m + 1.65), bay=1.30, purlins=(1.023, 1.023 + 2.5 * VF)); facet_hull(ctx, 4.)
    return done(ctx, module=(4., 4., 3.), pivot=CPIV, connections=CN(4.), view=dict(az=-128, ground_z=-1.5), close=dict(at=(1.6, 1.6, -.1), az=-128, pitch=14, dist=3.6), notes="Roof and eave over the wide corner with the bay window (1230), 5.66 m along the slanting wall, up to 3.00 m above the wall head: for a house 8 m deep. Takes the place of four grid squares. Above the bay the eave has a narrow board and flat lookouts instead of rafter tails; it stays 2 cm clear of the lead roof of the bay. The neighbours are ordinary panels in two rows. Only for a hipped roof.")
def cut_1m(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); L = 1 / Q2; facet(b, 1., seed, (L / 2 - .33, L / 2 + .33), struts=(L / 2 - .33, L / 2 + .33)); facet_hull(ctx, 1.)
    dg = (0, 0), (2., 2.)
    q = deck_half(s("a"), RF, 1., 2., 0, 2.5, (1.335, 1.665), (True, True)); b.merge(cut(q, left_of(dg[1], dg[0], HQ), (np.array([1.057, 0, 0]), np.array([-1., 0, 0])))); q = deck_half(s("b"), RL, -2., -1., 0, 2.5, (-1.665, -1.335), (True, True)); b.merge(cut(q, left_of(dg[0], dg[1], HQ), (np.array([0, 1.057, 0]), np.array([0, -1., 0]))))
    for i, f in enumerate((RF, RL)):                         # eaves of the two metres beside the corner
        a, e = ((1., 2.), (-2., -1.))[i]; tl = (a + .35, a + .72); q = deck_half(s("e", i), f, a, e, VE, 0, tl, (True, True), purlin=False, rv=(VE + .022, .36)); fascia(q, f, a + .0008, e - .0008, s("ef", i), tl); b.merge(q); x = a + (.35 if i == 0 else .65)
        g = Buf(); T(g, x - .050, x + .050, -.80, -.105, .0, .060, TIMBER, s("wp", i), "v", r=.008, wear=.005, fix=(-.70, -.22)); [bolt(g, W(x, z, .0595), (0, -1, 0), .012, s("bo", i, z)) for z in (-.72, -.20)]; sweep(g, curve((x, -.055, -.655), (x, -.16, -.40), (x, -.385, -.297), 8), .070, .072, (1, 0, 0), TIMBER, s("st", i), .5, bevel=.13)
        if i: g.xform(np.array([[0, 1., 0], [-1., 0, 0], [0, 0, 1.]]))
        b.merge(g)
    ln = Line((1., 1., .75), (2., 2., 1.5), NA, NB); q = Buf(); line_rafter(q, ln, s("dr"), depth=.255); hip_cover(q, ln, s("dc"), yokes=(.55,)); b.merge(cut(q, *ln.ends())); ctx.hulls += [[(x, y - SN * w, .75 * y + CS * w) for x, y in P_ for w in (0, .17)] for P_ in (((1., -.5), (2., -.5), (2., 2.), (1., 1.)),)] + [[(y - SN * w, x, .75 * y + CS * w) for x, y in ((1., -.5), (2., -.5), (2., 2.), (1., 1.)) for w in (0, .17)]]
    C_ = [("side_x", (2., 1., .75), (1, 0, 0)), ("side_y", (1., 2., .75), (0, 1, 0)), ("eave_x", (2., -.25, -.1875), (1, 0, 0)), ("eave_y", (-.25, 2., -.1875), (0, 1, 0)), ("hip", (2., 2., 1.5), (.7071, .7071, 0)), ("foot", (.5, .5, 0), (0, 0, -1))]
    return done(ctx, module=(G2, G2, 1.5), pivot=CPIV, connections=C_, view=dict(az=-120, ground_z=-1.5), close=dict(at=(.8, .8, .3), az=-128, pitch=24, dist=2.4), notes="Roof and eave over a corner cut off by 1.00 m (AngledCorner_Small 0730). Fills the whole grid square: a small facet of 1.41 m at the eave, one metre of ordinary roof with its eave on each side, and the hip that goes on from the point of the facet. Its neighbours start on the next grid line. Only for a hipped roof.")
