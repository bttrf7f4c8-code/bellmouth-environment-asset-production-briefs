"""Weather-exposed marker and mount, second half: ORRA-2491 to 2500 (V5). Sprung stand, pinwheel post, stone book, openwork wheel, paving marker, chain, grid, cairn, wind mast and quay flag."""
from wy_base import *

def spring(b, x, y, z0, z1, R, r, turns, seed, mat=GIRON):
    t = np.linspace(0, 1, int(turns * 16)); a = t * turns * 2 * np.pi; e = np.clip(np.minimum(t, 1 - t) * turns / .9, 0, 1); z = z0 + r + (z1 - z0 - 2 * r) * t; return tube(b, np.stack([x + R * np.cos(a), y + R * np.sin(a), z], 1), r * (.75 + .25 * e), mat, 8, seed, grime=.5)

@lean(.8)
def clinic_springs(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); block(b, (.78, .46, .075), (0, 0, .0375), mat=IRON, seed=s("ba"), r=.022, step=.05, amp=.0010, grime=.6); block(b, (.66, .30, .035), (0, 0, .088), mat=IRON, seed=s("bb"), r=.012, step=.05, amp=.0008, grime=.5); tube(b, path(0, [(-.13, -.20, .066), (-.13, -.235, .085), (.13, -.235, .085), (.13, -.20, .066)], 0, 16), .009, IRON, 8, s("hd"))
    for x in (-.20, .20): spring(b, x, 0, .102, .232, .034, .0072, 6.5, s("sp", x)); [lathe(b, [(0, 0), (.045, 0), (.045, .008), (.022, .016), (0, .016)], (x, 0, z), Z * d, 20, GIRON, s("sc", x, z), closed=False) for z, d in ((.100, 1), (.236, -1))]
    W, H, zc = .60, .88, .70; P = rrect(W / 2, H / 2, .085, 7)[0]; slab(b, P, FRONT(-.009, 0, zc), .018, ENAM, s("pn"), .005, grime=.3); [beam(b, (x, 0, .230), (x, 0, .285), .060, .040, GIRON, s("cl", x), up=Y, **SI) for x in (-.20, .20)]
    t = P * [1 - .012 / W, 1 - .012 / H]; tube(b, np.stack([t[:, 0], 0 * t[:, 0], zc + t[:, 1]], 1), .0125, GIRON, 10, s("rm"), closed=True)
    for e in (-1, 1):
        n = (0, e, 0); y = e * .009; sdisc(b, (0, y, zc + .245), n, .135, .005, SBLUE, s("ds", e), 44, .002); pict(b, "cup", (0, y + e * .005, zc + .245), .170, s("pc", e), ENAM, n, w=.085, t=.004); blank or word(b, "CLINIC", (0, y, zc + .045), .092, s("w", e), SBLUE, n, t=.004, fit=.44)
        for i in range(3): z = zc - .070 - .082 * i; card(b, (0, y + e * .0035, z), .44, .058, s("cd", e, i), n, t=.0035); [beam(b, (-.222, y + e * .003, z + q * .031), (.222, y + e * .003, z + q * .031), .007, .006, BRASS, s("rl", e, i, q), **SI) for q in (-1, 1)]
        pict(b, "arrow", (0, y, zc - .345), .150, s("ar", e), SBLUE, n, w=.11, t=.004)
    weather(b, .4, 0., .2, seed); return res(b, [box_hull(-.39, .39, -.23, .23, 0, .10), box_hull(-W / 2 - .01, W / 2 + .01, -.025, .025, .10, zc + H / 2 + .01)], pivot=GND + "; the back is the same", view=dict(SV, fill=.92, az=-122, eye=1.3), close=dict(at=(0, 0, .42), dist=1.15, az=-114, pitch=8), notes="Clinic board that stands on the pavement in the wind: an enamelled panel on two steel springs above an iron base 0.78 m wide; it nods in a gust and stands up again. Same on both sides, three empty cards for hours. The arrow points along +X on the front and along -X on the back, seen by the reader always to the right. " + ("No words." if blank else "Letters: CLINIC."))

@lean(.8)
def school_pinwheel(seed, blank=False, part="all"):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zw = 2.42; yw = -.135
    if part != "wheel":
        foot(b, 0, 0, .40, .14, s("ft")); post(b, 0, 0, .13, 2.46, .10, s("po"), WHITE); pyramid(b, (0, 0, 2.455), .10, .075, s("pc"), COPPER, .018, .012); cs = (REDP, SBLUE, OCHRE, SGREEN, REDP, SBLUE); w = .205
        for i, ch in enumerate("SCHOOL"):
            z = 1.98 - i * (w + .012); [block(b, (w, .022, w), (0, e * .061, z), rot("y", (.03, -.04, .02, -.02, .04, -.03)[i]), cs[i], s("bl", i, e), r=.006, step=.04, amp=.0010, chips=.005, grime=.35) for e in (-1, 1)]
            blank or [word(b, ch, (0, e * .072, z), .135, s("w", i, e), WAX, (0, e, 0), w=.155, t=.006, tilt=e * (.03, -.04, .02, -.02, .04, -.03)[i]) for e in (-1, 1)]; [bolt(b, (x, e * .072, z), (0, e, 0), .0055, s("bo", i, e, x)) for x in (-.082, .082) for e in (-1, 1)]
        rod(b, (0, -.045, zw), (0, yw + .012, zw), .011, IRON, s("ax"), 12); lathe(b, [(0, 0), (.024, 0), (.024, .010), (.013, .016), (0, .016)], (0, -.050, zw), -Y, 16, IRON, s("fl"), closed=False); weather(b, .5, .5, .3, seed); tufts(b, s("g"), ((-.26, -.10), (.25, .12), (.06, -.27)), .22)
    if part != "post":
        q = PBuf(); lathe(q, [(0, -.012), (.030, -.012), (.032, -.006), (.032, .010), (.020, .024), (0, .030)], (0, 0, 0), -Y, 22, BRASS, s("hb"), closed=False); R = .30; n = 8
        for i in range(n):                                                                           # copper blades, each scooped to one side
            u = np.linspace(0, 1, 9); v = np.linspace(0, 1, 6); r = .026 + (R - .026) * u; G = A([[((.026 + (R - .026) * a), -.040 * (c ** 1.6) * math.sin(np.pi * min(1, a * 1.05)) ** .7 + .004, (.020 + .115 * a * (1.15 - .55 * a)) * c) for c in v] for a in u]); f = PBuf(); slab_grid(f, G, .0022, (KCOP, COPPER)[i % 2], s("bd", i), grime=.25); [dome_boss(f, (x, -.0005, .008), -Y, .0038, s("rv", i, x), BRASS) for x in (.055, .080)]; q.merge(f.xform(rot("y", -i * 2 * np.pi / n)))
        loop(q, (0, .0085, 0), R * .62, .0040, Y, BRASS, s("rg"), 56, 6); b.merge(q.xform(rot("y", .2), A([0, yw, zw]) if part == "all" else A([0, 0, 0.])))
    if part == "wheel": return res(b, [box_hull(-.30, .30, -.05, .01, -.30, .30)], pivot="hub on its axis; it turns about the Y axis", view=dict(SV, **hung(0, 50, .96, .04, az=-112)), close=dict(at=(.10, 0, .06), dist=.60, az=-108, pitch=3), notes="Pinwheel of the school post alone, 0.6 m across, eight copper blades, bright and green in turn. Turn it about the Y axis; at the post it belongs at (0, -0.135, 2.42).")
    return res(b, [box_hull(-.2, .2, -.2, .2, 0, .14), box_hull(-.105, .105, -.075, .075, .14, 2.10), box_hull(-.05, .05, -.05, .05, 2.1, 2.56)] + ([box_hull(-.30, .30, -.19, -.12, zw - .30, zw + .30)] if part == "all" else []), pivot=GND + "; same from the back", view=dict(SV, fill=.92, az=-116), close=dict(at=(0, -.05, 2.05), dist=1.45, az=-110, pitch=2), notes="School sign for a windy corner: painted blocks down a white post, a copper pinwheel on top that " + ("is left out here; `ORRA-2492_SchoolPinwheel_Wheel` belongs at (0, -0.135, 2.42)." if part == "post" else "a class could have made.") + (" Blocks without letters." if blank else " The blocks read SCHOOL from top to bottom on both sides."))

@lean(.8)
def library_stonebook(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); K = dict(r=.018, step=.05, amp=.004, chips=.010); block(b, (.86, .58, .22), (0, 0, .03), mat=LIME, seed=s("p0"), moss=.35, **K); block(b, (.66, .40, .46), (0, .01, .365), mat=LIME, seed=s("p1"), moss=.10, **K); prism(b, ccw([(-.24, .58), (.26, .58), (.26, .80), (-.24, .655)]), SIDE(.36), .72, LIME, s("p2"), grime=.45)
    q = PBuf(); W, D = .43, .54; block(q, (2 * W + .05, D + .04, .030), (0, 0, .015), mat=BASALT, seed=s("cv"), r=.008, step=.05, amp=.0012, grime=.5)
    prof = [(0, .028), (W, .028), (W, .062), (W * .80, .082), (W * .55, .100), (W * .30, .110), (W * .12, .104), (.030, .080), (0, .058)]                    # page block: rises from the spine, falls to the edge
    for e in (-1, 1): slab(q, [(e * x, z) for x, z in prof] if e > 0 else [(e * x, z) for x, z in prof][::-1], FRONT(-D / 2 + .004 * e), D - .008 * e, LIME, s("pg", e), .005, grime=.4)
    top = lambda x: float(np.interp(abs(x), [p[0] for p in prof[2:][::-1]], [p[1] for p in prof[2:][::-1]]))
    for e in (-1, 1):
        for i in range(8): y = .185 - .050 * i; x0, x1 = .070, W - .060 - (.13 if i in (3, 7) else 0); X_ = np.linspace(x0, x1, 9); P = A([(e * x, y, top(x) + .0012) for x in X_]); P = P if e > 0 else P[::-1]; T_ = nrm_rows(np.gradient(P, axis=0)); sweep(q, P, np.tile(Y, (9, 1)), np.cross(T_, Y), .011, .004, LEAD, s("ln", e, i), grime=.4)
    y = np.linspace(D / 2 - .01, -D / 2 - .012, 14); z = np.full(14, top(.05) + .003); P = np.stack([.052 + .010 * np.sin(y * 9), y, z], 1); P = np.vstack([P, [.056, -D / 2 - .030, .045], [.058, -D / 2 - .034, -.045]]); T_ = nrm_rows(np.gradient(P, axis=0)); S_ = nrm_rows(np.cross(np.tile(X, (16, 1)), T_)); sweep(q, P, np.tile(X, (16, 1)), S_, .030, .0035, COPPER, s("rb"), grime=.3)
    a = math.atan2(.145, .50); b.merge(q.xform(rot("x", a), A([0, .005, .7295])))
    plate(b, 0, .385, .50, .135, -.192, BRASS, s("pl"), .010, .003, BRASS, .014); blank or word(b, "LIBRARY", (0, -.202, .385), .072, s("w"), STOVE, t=.0045, fit=.42); weather(b, .55, .75, .5, seed); cobbles(b, s("cb"), ((-.50, -.20, .07), (.50, .10, .08))); tufts(b, s("g"), ((-.48, .10), (.47, -.22), (.10, -.36)), .22)
    zz = lambda y: .7295 + y * math.sin(a); return res(b, [box_hull(-.43, .43, -.29, .29, 0, .14), box_hull(-.36, .36, -.24, .26, .14, .70), [(x, y * math.cos(a), zz(y) + d) for x in (-.46, .46) for y in (-.29, .29) for d in (-.02, .10)]], pivot=GND + "; the reader stands at -Y", view=dict(SV, fill=.86, az=-116, eye=1.6), close=dict(at=(0, -.05, .78), dist=1.25, az=-106, pitch=26), notes="Open book of limestone on a plinth in front of the library: pages with lead lines (no text), a copper ribbon, basalt covers. The sloping pages let rain run off to the front. " + ("Plate without letters." if blank else "Letters on the bronze plate: LIBRARY."))

@lean(.75)
def crafts_openwork(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R, Ri, t = .44, .345, .022; yb = -.115; n = 18; q = PBuf()
    lathe(q, [(Ri, -t / 2), (R, -t / 2), (R, t / 2), (Ri, t / 2)], (0, 0, 0), -Y, n * 4, RIRON, s("rg"), grime=.6); w = R * np.pi / n
    for i in range(n): a = i * 2 * np.pi / n; M = rot("y", -a); prism(q, ccw([(R - .010, -w * .56), (R + .048, -w * .34), (R + .048, w * .34), (R - .010, w * .56)]), (M @ A([0, -t / 2 + .0006, 0]), M @ XZY), t - .0012, RIRON, s("th", i), grime=.6)
    for i in range(3): a = i * 2 * np.pi / 3 + np.pi / 2; d = A([math.cos(a), 0, math.sin(a)]); beam(q, d * .085, d * (Ri + .012), t * .8, .040, RIRON, s("sp", i), up=Y, **SI)
    lathe(q, [(0, -t * .7), (.105, -t * .7), (.108, -t * .4), (.108, t * .4), (.105, t * .7), (0, t * .7)], (0, 0, 0), -Y, 40, RIRON, s("hb"), closed=False, grime=.6); pict(q, "wrench", (0, -t * .7, 0), .145, s("pw"), BRASS, w=.10, t=.009)
    def tool(P, c, a, k): f = PBuf(); slab(f, ccw(P), FRONT(-t * .36), t * .72, k, s("tl", a), .003, grime=.55); q.merge(f.xform(rot("y", -a), A(c, float)))
    tool([(-.135, -.010), (.060, -.012), (.060, .012), (-.135, .010)], (-.190, 0, .115), .62, RIRON); tool([(.055, -.055), (.100, -.055), (.110, -.030), (.110, .040), (.095, .058), (.055, .058)], (-.190, 0, .115), .62, RIRON)                     # hammer
    for e in (-1, 1): tool([(-.020, -.007), (.135, -.001), (.135, .003), (-.020, .010)], (.175, 0, .110), 1.05 + .13 * e, RIRON); u = 1.05 + .13 * e + np.pi; loop(q, A([.175, 0, .110]) + A([math.cos(u), 0, math.sin(u)]) * .055 + A([math.cos(u + np.pi / 2 * e), 0, math.sin(u + np.pi / 2 * e)]) * .012, .030, .0060, Y, RIRON, s("sh", e), 26, 8)                       # shears
    rod(q, (.175, -t * .5, .110), (.175, t * .5, .110), .009, BRASS, s("sr"), 12)
    x = np.linspace(-.170, .170, 41); [tube(q, np.stack([x, 0 * x + .001 * k, -.215 - .030 * k + .016 * np.sin(x * 52 + k * np.pi)], 1), .0062, (BRASS, KCOP)[k], 7, s("yn", k)) for k in (0, 1)]; [rod(q, (-.236, 0, -.215 - .030 * k) if e < 0 else (.166, .001 * k, -.215 - .030 * k + .016 * math.sin(.170 * 52 + k * np.pi)), (-.166, .001 * k, -.215 - .030 * k + .016 * math.sin(-.170 * 52 + k * np.pi)) if e < 0 else (.236, 0, -.215 - .030 * k), .0062, (BRASS, KCOP)[k], s("ye", k, e), 7) for k in (0, 1) for e in (-1, 1)]                  # two threads of a weave
    b.merge(q.xform(t=(0, yb, 0)))
    for a in (.55, np.pi - .55, np.pi + .55, -.55):
        c = A([.392 * math.cos(a), 0, .392 * math.sin(a)]); rod(b, c + Y * .001, c + Y * (yb + t / 2 + .001), .013, IRON, s("so", a), 14); lathe(b, [(0, 0), (.034, 0), (.034, .006), (.020, .012), (0, .012)], c + Y * .0005, -Y, 18, IRON, s("wp", a), closed=False); dome_boss(b, c + Y * (yb - t / 2), -Y, .015, s("nt", a), IRON)
    return res(b, [[(.49 * math.cos(a), y, .49 * math.sin(a)) for a in np.arange(12) * np.pi / 6 for y in (yb - .02, yb + .02)], *[box_hull(x - .03, x + .03, yb, 0, z - .03, z + .03) for x in (-.334, .334) for z in (-.205, .205)]], pivot=WALL + ", middle of the wheel", view=dict(SV, **hung(0, 50, .96, .06, az=-112)), close=dict(at=(.02, yb, .02), dist=1.0, az=-106, pitch=3), notes="Emblem of the crafts cooperative for a gable in the weather: a cut iron wheel 0.98 m across with eighteen teeth stands 0.1 m off the wall on four bolts, so rain and wind pass behind it. Inside it a hammer, shears, a brass wrench and two woven threads. Sunlight throws its shadow on the wall. No words.")

@lean(.8)
def water_paving(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); n = 40; th = np.arange(n) * 2 * np.pi / n; R0, R1, R2 = .285, .330, .560
    stone(b, A([(R0 * math.cos(a), R0 * math.sin(a)) for a in th]), GROUND, .010, .140, LIME, s("c0"), .022, .012, .010, .002, 16., .004, 0., .004, True, .3, .1, .7, None, .004)
    lathe(b, [(R0 - .010, -.120), (R1 + .004, -.120), (R1 + .004, -.024), (R0 - .010, -.024)], n=48, mat=LEAD, seed=s("gr"), grime=.6)                          # shallow drain round the middle stone
    for i in range(10):
        a0, a1 = i * np.pi / 5 + .012 + .31, (i + 1) * np.pi / 5 - .012 + .31; g = np.linspace(a0, a1, 7); 
        Pi = [(R1 * math.cos(a), R1 * math.sin(a)) for a in (a0, a1)]; Po = [(R2 * math.cos(a), R2 * math.sin(a)) for a in g[::-1]]; stone(b, A(ccw(Pi + Po)), GROUND, .002 * math.sin(i * 2.1), .130, (LIME, BASALT)[i % 2], s("w", i), .024, .014, .004, .003, 15., .006, 0., .006, True, .35, .2, .7, None, .006)
    zt = .010; M = (lambda v: A([(p[0], p[1], zt + .0085 * max(0., 1 - (math.hypot(p[0], p[1]) / R0) ** 2)) for p in A(v, float)]), Z)
    t = np.linspace(0, 1, 26); r = .098 * np.sin(np.pi * t ** .62) ** .92 * (1 - .10 * t); y = -.115 + .235 * t; D = [(q, v) for q, v in zip(r, y)][1:-1]; O = [(0, -.115)] + D + [(0, .120)] + [(-q, v) for q, v in D[::-1]]; prism(b, A(O), (A([0, 0, zt + .0125]), X3), .010, BRASS, s("dr"), grime=.35)
    raised(b, M, ring_pts(.205, 61), .012, .0045, s("rn"), BRASS, 0., 6, .001); raised(b, M, [(.150, 0), (.262, 0)], .013, .0045, s("a0"), BRASS, 0., 6, .001); [raised(b, M, [(.232, e * .036), (.266, 0)], .013, .0048, s("a", e), BRASS, 0., 6, .001) for e in (-1, 1)]; [raised(b, M, [(x, -.030 - .026 * i + .008 * math.sin(x * 60 + i)) for x in np.linspace(-.060 + .012 * i, .060 - .012 * i, 17)], .009, .004, s("wv", i), GREENGLZ, 0., 6, .0062) for i in range(2)]
    b.paint(lambda V, C: np.c_[np.clip(C[:, 0] + .35 * (np.hypot(V[:, 0], V[:, 1]) > R0 - .01) * (np.hypot(V[:, 0], V[:, 1]) < R1 + .02), 0, 1), C[:, 1:]])
    return res(b, [disc_hull(R2, -.13, .012, 16)], pivot="paving level (z = 0), middle of the disc; the arrow points along +X", view=dict(SV, fill=.96, az=-112, eye=1.5, target_z=.0), close=dict(at=(.02, -.02, .01), dist=.85, az=-104, pitch=48), notes="Way mark to the next public tap, let into the paving: a slightly domed stone with a bronze drop, waves and an arrow, a lead-lined drain ring, ten wedges of limestone and basalt around it, 1.12 m across. Highest point 23 mm above the paving, no edge to stumble over. Cut a hole of 0.56 m radius into the paving or lay it on terrain. No words.")

@lean(.75)
def verge_chain(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); P = [(-1.25, .08, .46, .62), (.02, -.06, .40, .52), (1.22, .10, .44, .58)]
    for i, (x, y, w, h) in enumerate(P): frock(b, (x, y, h * .40), (w, w * .86, h), i * 1.7 + .4, .08, s("rk", i), (LIME, BASALT, LIME)[i], .45)
    zt = [.40 * p[3] + p[3] * .30 for p in P]
    for i, (x, y, w, h) in enumerate(P):
        for e in ((1,), (-1, 1), (-1,))[i]: c = A([x + e * w * .40, y - .02, zt[i]]); rod(b, c - X * e * .10, c + X * e * .035, .012, IRON, s("eb", i, e), 12); loop(b, c + X * e * .055, .024, .0085, Y, IRON, s("el", i, e), 20, 8); lathe(b, [(0, 0), (.030, 0), (.028, .010), (0, .012)], c + X * e * -.012, X * e, 14, LEAD, s("le", i, e), closed=False)
    ends = [(A([P[i][0] + P[i][2] * .40 + .075, P[i][1] - .02, zt[i]]), A([P[i + 1][0] - P[i + 1][2] * .40 - .075, P[i + 1][1] - .02, zt[i + 1]])) for i in (0, 1)]; [oval_link(b, p, q, .15, .0085, s("ch", i), 44) for i, (p, q) in enumerate(ends)]
    x, y, w, h = P[1]; q = PBuf(); L, wd = .40, .150; u = np.linspace(0, 1, 25); half = wd / 2 * np.sin(np.pi * u ** .80) ** .85; G = A([[(L * (a - .42), k * hw, .030 * (abs(k) ** 1.5) * math.sin(np.pi * min(a * 1.02, 1)) + .020 * math.sin(np.pi * a)) for k in (-1, -.6, -.25, 0, .25, .6, 1)] for a, hw in zip(u, np.maximum(half, .002))]); slab_grid(q, G, .006, BRASS, s("lf"), grime=.5, moss=.1)         # bronze leaf lying on the middle stone
    tube(q, [(L * (a - .42), 0, .020 * math.sin(np.pi * a) + .005) for a in np.linspace(-.22, .97, 16)], np.linspace(.0095, .003, 16), BRASS, 8, s("mr")); [tube(q, [(L * (a - .42), 0, .020 * math.sin(np.pi * a) + .004), (L * (a - .34), e * .030, .012 + .020 * math.sin(np.pi * a)), (L * (a - .26), e * .052, .030 * .58 + .016 * math.sin(np.pi * a))], [.0040, .0032, .0022], BRASS, 6, s("vn", a, e)) for a in (.18, .36, .54) for e in (-1, 1)]
    zl = headz(b, x, y, .16); b.merge(q.xform(rot("z", .45) @ rot("x", .30), A([x, y - .02, zl + .014]))); weather(b, .5, .7, .35, seed)
    g = np.random.default_rng(s("gr")); T_ = [(g.uniform(-1.5, 1.5), g.uniform(.10, .55)) for _ in range(16)]; tufts(b, s("g"), [p for p in T_ if min(math.hypot(p[0] - r[0], p[1] - r[1]) - r[2] * .5 for r in P) > .02], .26); tufts(b, s("g2"), ((-1.52, -.16), (.30, -.24), (1.48, -.12), (-.92, -.10)), .18)
    return res(b, [box_hull(x - w * .5, x + w * .5, y - w * .43, y + w * .43, 0, h * .84) for x, y, w, h in P] + [[tuple(p + A([0, dy, dz])) for p in e for dy in (-.02, .02) for dz in (-.16, .02)] for e in ends], pivot="on the ground at the middle stone; the path runs along X on the -Y side", view=dict(SV, fill=.92, az=-112, eye=1.5), close=dict(at=(.02, -.06, .42), dist=1.35, az=-108, pitch=18), notes="Edge of a planted verge that people must not cross, for open coast: three field stones, a galvanised chain between eye bolts leaded into them, a bronze leaf on the middle stone. 3.1 m long; the chain hangs 0.2 to 0.4 m above the ground. No words.")
def headz(b, x, y, r):
    """Greatest height of the mesh within r of a point."""
    V = np.vstack(b.V); k = np.hypot(V[:, 0] - x, V[:, 1] - y) < r; return float(V[k, 2].max())

@lean(.75)
def closure_grid(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, z0, z1 = 1.90, .12, 1.16; r = .017
    for z in (z0, z1): rod(b, (-W / 2, 0, z), (W / 2, 0, z), r, GIRON, s("rl", z), 16)
    for e in (-1, 1): x = e * W / 2; rod(b, (x, 0, .012), (x, 0, z1 + .10), r, GIRON, s("po", e), 16); lathe(b, [(0, 0), (.020, 0), (.022, .008), (.014, .018), (0, .022)], (x, 0, z1 + .098), n=14, mat=GIRON, seed=s("cp", e), closed=False); beam(b, (x, -.34, .016), (x, .34, .016), .055, .030, GIRON, s("ft", e), up=Z, **SI); [rod(b, (x, d * .26, .024), (x, 0, .30), .010, GIRON, s("br", e, d), 10) for d in (-1, 1)]
    n = 15; [rod(b, (-W / 2 + W * (i + 1) / (n + 1), .001, z0), (-W / 2 + W * (i + 1) / (n + 1), .001, z1), .0058, GIRON, s("v", i), 8) for i in range(n)]; [rod(b, (-W / 2, -.0095, z), (W / 2, -.0095, z), .0050, GIRON, s("h", z), 8) for z in np.linspace(z0, z1, 8)[1:-1]]
    w, h, zc, y = .92, .40, .74, -.024; P = rrect(w / 2, h / 2, .030, 5)[0]; slab(b, P, FRONT(y, 0, zc), .006, REDP, s("pl"), .002, grime=.45); outline(b, P * [.955, .90], y, s("ol"), WAX, .013, .004, (0, -1, 0), (0, 0, zc))
    if blank: pict(b, "noentry", (0, y, zc), .27, s("ne"), WAX, w=.09, t=.006)
    else: word(b, "CLOSED", (0, y, zc), .175, s("w"), WAX, fit=.74, t=.006)
    for x in (-w / 2 + .055, w / 2 - .055):                                                         # lashed with tarred cord, so gusts can shake it without tearing a bolt out
        for z in (zc - .13, zc + .13): [tube(b, path(0, [(x - .018, y + .008, z + d), (x - .016, y - .006, z + d), (x + .016, y - .006, z + d + .004), (x + .018, y + .010, z + d), (x + .016, .012, z + d), (x - .016, .012, z + d), (x - .018, y + .008, z + d)], 0, 24), .0036, ROPETAR, 6, s("ls", x, z, d)) for d in (-.008, .000, .008)]
    for e in (-1, 1):
        for d in (-1, 1): cushion(b, (e * (W / 2 + .010 * d), d * .215, .034), .40, .23, .125, s("sb", e, d), JUTE, None, rot("z", np.pi / 2 + .10 * d * e), 3.2, .012); tube(b, path(0, [(e * W / 2 - .040, d * .400, .10), (e * W / 2, d * .420, .11), (e * W / 2 + .040, d * .400, .10)], 0, 8), .0042, ROPE, 6, s("st", e, d))
    weather(b, .55, .15, .25, seed)
    return res(b, [box_hull(-W / 2 - .02, W / 2 + .02, -.035, .02, 0, z1 + .12), *[box_hull(e * W / 2 - .13, e * W / 2 + .13, -.42, .42, 0, .17) for e in (-1, 1)]], connections=[("next panel left", (-W / 2, 0, 0), (-1, 0, 0)), ("next panel right", (W / 2, 0, 0), (1, 0, 0))], pivot=GND, view=dict(SV, fill=.92, az=-112), close=dict(at=(-.28, 0, .74), dist=1.25, az=-106, pitch=4), notes="Barrier for a work site on the open quay: a grid of green iron rods 1.9 m wide that wind passes through, sandbags on its feet, a red plate lashed on with tarred cord. Panels stand side by side. " + ("Plate with the no-entry sign instead of a word." if blank else "Raised letters: CLOSED."))

@lean(.8)
def plot_cairn(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); z = 0.; S_ = []
    for i, (w, h) in enumerate(((.62, .17), (.55, .14), (.47, .15), (.40, .12), (.34, .13), (.26, .10))): x, y = g.uniform(-.025, .025, 2); frock(b, (x, y, z + h * .44), (w, w * .86, h * 1.22), i * 1.3 + .4, .035, s("st", i), (LIME, BASALT, LIME, LIME, BASALT, LIME)[i], .40 - .05 * i); z += h * .93; S_.append((x, y, w, z))
    zt = headz(b, 0, 0, .10); rod(b, (.012, .010, .10), (.012, .010, 1.86), .0125, IRON, s("rd"), 14); lathe(b, [(0, 0), (.030, 0), (.030, .008), (.018, .016), (0, .016)], (.012, .010, zt - .004), n=16, mat=IRON, seed=s("ws"), closed=False); lathe(b, [(0, 0), (.018, 0), (.022, .012), (.014, .030), (0, .036)], (.012, .010, 1.855), n=16, mat=BRASS, seed=s("bl"), closed=False)
    zc = 1.12; O = [(.150 * math.cos(t), .105 * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 37)[:-1]]; yp = .010 - .0125 - .010; slab(b, O, FRONT(yp, .012, zc), .009, ENAM, s("pl"), .002, grime=.35); outline(b, [(x * .90, v * .87) for x, v in O], yp, s("ol"), SBLUE, .007, .003, (0, -1, 0), (.012, 0, zc)); blank or word(b, "12", (.012, yp, zc), .108, s("w"), SBLUE, t=.004)
    [loop(b, (.012, .010, zc + d), .0155, .0045, Z, IRON, s("cl", d), 18, 6) for d in (-.06, .06)]; [bolt(b, (.012, yp, zc + d), -Y, .005, s("bo", d)) for d in (-.078, .078)]
    for k, z_ in enumerate((1.80, 1.66)): loop(b, (.012, .010, z_), .0155, .0030, Z, IRON, s("pr", k), 16, 6)
    u = np.linspace(0, 1, 17); g_ = np.random.default_rng(s("fl")); fr = g_.uniform(0, .05, 5); G = np.array([[(.028 + (.62 - (fr[j] if a == 1 else 0)) * a, .010 + .040 * a ** .8 * math.sin(a * 7.5 + v * .8), 1.73 + (v - .5) * .150 * (1 - .45 * a) - .055 * a * a) for j, v in enumerate((0, .25, .5, .75, 1.))] for a in u]); sheet(b, G, CLAYL, s("pn"), .0020)
    weather(b, .55, .7, .4, seed); cobbles(b, s("cb"), ((.40, -.14, .07), (-.38, .18, .08), (-.24, -.34, .06)), .5); tufts(b, s("g"), ((-.38, -.12), (.36, .16), (.08, -.38), (.02, .38)), .26, "grass_dry")
    return res(b, [disc_hull(.32, 0, .30, 8), disc_hull(.24, .28, .72, 8), box_hull(-.03, .05, -.02, .04, .70, 1.89), box_hull(-.14, .17, -.03, .02, 1.0, 1.23)], pivot=GND, view=dict(SV, fill=.92, az=-112), close=dict(at=(.05, -.02, .98), dist=1.35, az=-106, pitch=6), notes="Marker for a building plot on a bare, windy slope: six flat field stones piled round an iron rod, an enamel plate at eye level of a sitting surveyor, a red pennant that shows the corner from far off. " + ("Plate without a number." if blank else "Shows the number 12."))

@lean(.75)
def meridian_mast(seed, blank=False, part="all"):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = 3.30; zc = H + .115
    if part != "cups":
        frock(b, (0, 0, .16), (1.05, .86, .62), .4, .05, s("rk"), BASALT, .35); zr = headz(b, 0, 0, .12); flange_foot(b, 0, 0, zr - .012, .115, s("fl"), IRON, .10, .030); lathe(b, [(0, 0), (.0290, 0), (.0270, 1.4), (.0220, H - zr - .02), (0, H - zr - .02)], (0, 0, zr + .02), n=20, mat=IRON, seed=s("ma"), closed=False, grime=.55)
        zs = 2.35; lathe(b, [(.022, 0), (.046, .004), (.048, .020), (.022, .026)], (0, 0, zs), n=20, mat=IRON, seed=s("cl"))
        for i, a in enumerate((-.62, 1.52, 3.62)):
            d = A([math.cos(a), math.sin(a), 0]); f = d * 1.32; frock(b, f + Z * .05, (.36, .30, .26), a, .12, s("sr", i), (BASALT, LIME, BASALT)[i], .45); zf = headz(b, f[0], f[1], .06); p0 = f + Z * (zf + .020); rod(b, f + Z * (zf - .10), p0 + Z * .004, .011, IRON, s("eb", i), 10); loop(b, p0 + Z * .020, .019, .007, np.cross(d, Z), IRON, s("ey", i), 18, 7); p1 = d * .040 + Z * (zs + .014); v = unit(p1 - p0); q0 = p0 + Z * .030 + v * .02; rod(b, q0, p1, .0042, STEELW, s("wr", i), 7); lathe(b, [(0, 0), (.010, .006), (.013, .03), (.013, .13), (.010, .154), (0, .16)], q0 + v * .06, v, 12, BRASS, s("tu", i), closed=False)      # stay with a tension screw
        y = -.040; W, h = .46, .62; P = rrect(W / 2, h / 2, .040, 5)[0]; slab(b, P, FRONT(y, 0, 1.52), .008, GIRON, s("pl"), .002, grime=.4); outline(b, P * [.92, .94], y, s("ol"), WAX, .007, .003, (0, -1, 0), (0, 0, 1.52)); pict(b, "meridian", (0, y, 1.615), .245, s("pc"), WAX, w=.065, t=.005); [beam(b, (-.060, -.004, z), (.060, -.004, z), .070, .032, IRON, s("cb", z), up=Z, **SI) for z in (1.32, 1.72)]
        blank or word(b, "MERIDIAN", (0, y, 1.375), .058, s("w1"), WAX, fit=.36, t=.004); pict(b, "arrow", (0, y, 1.275), .130, s("ar"), WAX, w=.10, t=.004)
        bx_ = PBuf(); block(bx_, (.17, .11, .22), (0, .080, 1.02), mat=GIRON, seed=s("bx"), r=.008, step=.05, amp=.0006, grime=.45); hood(bx_, -.10, .10, .015, 1.175, .155, 1.140, s("bh"), GIRON, n=1, lip=.018, moss=0.); block(bx_, (.13, .006, .16), (0, .137, 1.01), mat=GIRON, seed=s("dr"), r=.003, step=.05, amp=.0003, grime=.4); b.merge(bx_); tube(b, path(0, [(.045, .080, .915), (.045, .075, .80), (.030, .030, .70), (.030, .008, zr + .12)], 0, 18), .0060, ROPETAR, 7, s("cb"))
        zv = H - .32; lathe(b, [(.0215, 0), (.036, 0), (.036, .055), (.0215, .055)], (0, 0, zv - .028), n=18, mat=BRASS, seed=s("vb")); q = PBuf(); rod(q, (-.36, 0, 0), (.40, 0, 0), .0070, IRON, s("va"), 9); slab(q, [(-.62, -.075), (-.34, -.030), (-.34, .030), (-.62, .115)], FRONT(.002), .004, IRON, s("vt"), .001, grime=.5); slab(q, [(.38, -.045), (.50, 0), (.38, .045)], FRONT(.0025), .005, REDP, s("vp"), .001, grime=.4); b.merge(q.xform(rot("z", -.30), A([0, 0, zv])))       # vane, points into the wind
        rod(b, (0, 0, H - .01), (0, 0, zc - .012), .0085, BRASS, s("sp"), 10)
    if part != "mast":
        q = PBuf(); lathe(q, [(0, -.030), (.022, -.030), (.024, -.020), (.024, .014), (.014, .026), (0, .030)], n=18, mat=BRASS, seed=s("hb"), closed=False); r = .052
        for i in range(3):
            a = i * 2 * np.pi / 3; f = PBuf(); rod(f, (.016, 0, 0), (.150, 0, 0), .0045, BRASS, s("am", i), 8); t = np.linspace(0, np.pi / 2, 9); prof = [(r * math.sin(k), -r * math.cos(k)) for k in t] + [((r - .0022) * math.sin(k), -(r - .0022) * math.cos(k)) for k in t[::-1]]; lathe(f, prof, (.150 + r * .94, 0, 0), Y, 22, KCOP, s("cu", i), closed=False); lathe(f, [(r - .0016, -.0010), (r + .0012, -.0010), (r + .0012, .0014), (r - .0016, .0014)], (.150 + r * .94, 0, 0), Y, 22, BRASS, s("cr", i)); q.merge(f.xform(rot("z", a)))
        b.merge(q.xform(rot("z", .35 * (part == "all")), A([0, 0, zc]) if part == "all" else A([0, 0, 0.])))
    if part == "cups": return res(b, [disc_hull(.25, -.05, .05, 12)], pivot="hub on the mast's axis; it turns about the Z axis", view=dict(SV, **hung(0, 50, .96, .30, az=-112)), close=dict(at=(.05, 0, 0), dist=.45, az=-108, pitch=14), notes="Wind cups of the meridian mast alone, 0.5 m across: three copper half shells on brass arms. Turn it about the Z axis; at the mast it belongs at (0, 0, %.3f)." % zc)
    weather(b, .5, .5, .4, seed); tufts(b, s("g"), ((-.52, -.22), (.50, .28), (.30, -.44), (-1.10, -.55)), .22, "grass_dry"); ft = [A([math.cos(a), math.sin(a), 0]) * 1.32 for a in (-.62, 1.52, 3.62)]
    return res(b, [disc_hull(.46, 0, .44, 8), disc_hull(.035, .4, H, 6), box_hull(-.23, .23, -.05, .0, 1.20, 1.84), *[[tuple(f + A([dx, dy, 0]) * .13 + Z * z) for dx in (-1, 1) for dy in (-1, 1) for z in (0, .20)] for f in ft]], pivot=GND, view=dict(SV, fill=.92, az=-114), close=dict(at=(0, -.03, 1.52), dist=1.35, az=-106, pitch=3), notes="Wind station of the research line on open rock: an iron mast 3.4 m high with three stays, copper wind cups, a vane and a box with the counter; its plate serves as the way mark. " + ("The cups are left out: `ORRA-2499_MeridianMast_Cups` belongs at (0, 0, %.3f). " % zc if part == "mast" else "") + "Stays reach 1.32 m out. " + ("No words." if blank else "Letters: MERIDIAN."))

def torncloth(b, W, H, seed, G, frayed=.10, mat=FLAG):
    """Flag with a torn trailing edge: the grid G(u, v) is only drawn up to where the cloth still exists, threads hang from the edge. The picture is not squeezed."""
    nu, nv = 45, 25; g = np.random.default_rng(seed); v = np.linspace(0, 1, nv); e = 1 - frayed * (.25 + .75 * np.abs(np.interp(v, np.linspace(0, 1, 9), g.uniform(-.2, 1, 9)))) * (.55 + .9 * v * (1 - v)) - .012 * g.uniform(0, 1, nv); U = np.linspace(0, 1, nu)[:, None] * e[None]; V = np.broadcast_to(v[None], U.shape); P = G(U, V)
    flagcloth(b, P, mat, seed, .0020); u_ = b.U[-1]; b.U[-1] = np.stack([u_[..., 0] * np.interp(u_[..., 1], v, e), u_[..., 1]], -1)
    d = P[-1] - P[-2]; d /= np.linalg.norm(d, axis=1)[:, None]
    for i in range(70): t = g.uniform(.02, .98); k = np.array([np.interp(t, v, P[-1][:, j]) for j in range(3)]); q = np.array([np.interp(t, v, d[:, j]) for j in range(3)]); L = g.uniform(.015, .060); w = g.normal(0, .30, 3); tube(b, [k - q * .004, k + (q + w * .4) * L * .5, k + (q + w - Z * .5) * L], .0011, (CLAYL, FLAX, SLATEL)[int(g.integers(0, 3))], 4, key_seed(seed, "th", i))
    return b
@lean(.8)
def quay_flag(seed, flag=True, pole=True):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H, T = 2.10, 1.40, 6.40
    if pole:
        block(b, (.86, .86, .34), (0, 0, .07), mat=LIME, seed=s("b0"), r=.025, step=.06, amp=.005, chips=.014, moss=.35); flange_foot(b, 0, 0, .238, .23, s("fl"), GIRON, .30, .066, 8)
        t = np.linspace(0, 1, 15); lathe(b, [(0, 0)] + [(float(np.interp(u, [0, .35, 1], [.064, .062, .036])), (T - .42) * u) for u in t] + [(0, T - .42)], (0, 0, .42), n=28, mat=WHITE, seed=s("po"), closed=False, grime=.45, along=True); lathe(b, [(0, 0), (.062, 0), (.066, .010), (.060, .022), (.020, .030), (.030, .050), (.036, .075), (.028, .100), (0, .112)], (0, 0, T), n=24, mat=BRASS, seed=s("tr"), closed=False)
        zs = 3.75; lathe(b, [(.050, 0), (.078, .004), (.080, .040), (.050, .046)], (0, 0, zs), n=26, mat=GIRON, seed=s("cl"))
        for i, a in enumerate((2.45, 3.95, 1.05)):
            d = A([math.cos(a), math.sin(a), 0]); f = d * 1.75; block(b, (.30, .30, .16), f + Z * .02, rot("z", a), LIME, s("sf", i), r=.018, step=.05, amp=.004, chips=.010, moss=.35); loop(b, f + Z * .118, .026, .0085, np.cross(d, Z), IRON, s("ey", i), 20, 8); p0 = f + Z * .142; p1 = d * .080 + Z * (zs + .020); v = unit(p1 - p0); rod(b, p0, p1, .0055, ROPETAR, s("wr", i), 7); lathe(b, [(0, 0), (.012, .008), (.016, .04), (.016, .20), (.012, .232), (0, .24)], p0 + v * .08, v, 12, GIRON, s("tu", i), closed=False)
        cleat(b, (0, -.064, 1.18), 0., s("ct"), .16); x = .052; rope_line(b, (x, -.020, T - .05), (.045, -.074, 1.20), 0., .0050, s("h1")); rope_line(b, (.040, .046, T - .05), (.030, -.080, 1.17), 0., .0050, s("h2")); loop(b, (.046, .010, T - .045), .034, .0095, Y, BRASS, s("bk"), 24, 8)
        weather(b, .5, .5, .45, seed); tufts(b, s("g"), ((-.48, -.20), (.46, .30), (1.0, 1.55)), .18)
    if flag:
        x0 = .075 if pole else 0.; zt = T - .16 if pole else 0.; k = .9 if pole else 0.
        def G(u, v): am = k * u ** .75; return np.stack([x0 + u * W * (1 - .045 * k), am * (.165 * np.sin(u * 9.0 - .6 + v * 1.1) + .070 * np.sin(u * 19 + v * 3.2)), zt + (v - 1) * H - k * (.13 * u ** 1.6 + .035 * u * np.sin(u * 9 + v * 3))], -1)
        torncloth(b, W, H, s("fl"), G, .13)
        if pole: [loop(b, (.056, .0, zt - H * q), .020, .0030, Z, BRASS, s("rg", q), 16, 6) for q in (.015, .34, .66, .985)]
    if not pole: return res(b, [], pivot="upper corner at the pole; the cloth runs along +X and hangs down", view=dict(SV, **hung(-.70, 48, .98, .05, az=-100)), close=dict(at=(1.7, 0, -.7), dist=1.35, az=-98, pitch=3), notes="The torn flag alone, flat, 2.10 x 1.40 m, 44 x 24 quads plus loose threads, for cloth simulation: pin the vertices at x = 0. No collision.", lod="Nanite off for simulated cloth; LOD1 at half the grid")
    ft = [A([math.cos(a), math.sin(a), 0]) * 1.75 for a in (2.45, 3.95, 1.05)]
    return res(b, [box_hull(-.43, .43, -.43, .43, 0, .24), disc_hull(.075, .24, 3.0, 8), disc_hull(.06, 3.0, T + .1, 8), *[[tuple(f + A([dx, dy, 0]) * .17 + Z * z) for dx in (-1, 1) for dy in (-1, 1) for z in (0, .16)] for f in ft]], pivot=GND + "; the flag flies along +X", view=dict(SV, fill=.92, az=-108), close=dict(at=(1.45, 0, T - .9), dist=2.6, az=-104, pitch=0) if flag else dict(at=(0, 0, .75), dist=1.9, az=-112, pitch=8), notes="Flag pole for the end of an open quay: painted timber 6.5 m high in a cast socket, three wire stays with tension screws, halyard on a cleat. " + ("The flag is torn at its free edge by the constant wind; it is frozen in the wind here." if flag else "Without a flag; `ORRA-2500_QuayFlag_TornCloth` belongs at (0.075, 0, 6.24)."))
