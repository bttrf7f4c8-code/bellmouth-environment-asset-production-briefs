"""Older signs with replaced panels or restored, second half: ORRA-2991 to 3000 (V6)."""
from wy_base import *

@lean(.8)
def clinic_shutter(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H, t = .56, 1.36, .034; y = -.052                                          # an old louvred shutter leaf; its lower panel became the notice board
    for e in (-1, 1): beam(b, (e * (W / 2 - .032), y + t / 2, -H / 2), (e * (W / 2 - .032), y + t / 2, H / 2), .064, t, P_GREEN, s("st", e), up=Y, **UW)
    for z, h in ((-H / 2 + .045, .090), (.190, .070), (H / 2 - .035, .070)): beam(b, (-W / 2 + .064, y + t / 2 + .0008, z), (W / 2 - .064, y + t / 2 + .0008, z), h, t - .002, P_GREEN, s("rl", z), up=Y, **UW)
    n = 8; z0, z1 = .225, H / 2 - .070; hh = (z1 - z0) / n
    for i in range(n): z = z0 + hh * (i + .5); beam(b, (-W / 2 + .060, y + t / 2, z), (W / 2 - .060, y + t / 2, z), .066, .0095, P_GREEN if i not in (2, 5) else TNEW, s("lv", i), up=unit([0, -.62, .78]), **SW)
    ph = .190 - .035 + H / 2 - .090; pc = (.155 - H / 2 + .090) / 2; slab(b, rect(-W / 2 + .058, W / 2 - .058, -ph / 2 - .006, ph / 2 + .006), FRONT(y + .010, 0, pc), .012, CREAMW, s("pn"), .001, grime=.3); yp = y + .010
    sdisc(b, (0, yp + .001, pc + ph / 2 - .100), (0, -1, 0), .066, .005, SBLUE, s("dc"), 34, .0015); pict(b, "cup", (0, yp - .004, pc + ph / 2 - .100), .078, s("cp"), ENAM, w=.10, t=.003)
    blank or word(b, "CLINIC", (0, yp, pc + ph / 2 - .215), .068, s("w"), SBLUE, fit=.36, t=.004)
    for i in range(3): slotcard(b, 0, pc + ph / 2 - .310 - .098 * i, yp, .34, .074, s("sl", i), BRASS)
    for z in (-.40, .46):
        for m in (0, 1): beam(b, (-W / 2 - .012, y - .003 + .036 * m, z), (-W / 2 + .150, y - .003 + .036 * m, z), .034, .006, IRON, s("hg", z, m), up=-Y, **SI)
        [dome_boss(b, (-W / 2 + d, y - .006, z), -Y, .006, s("hb", z, d), IRON) for d in (.030, .075, .120)]; rod(b, (-W / 2 - .020, y + .016, z - .040), (-W / 2 - .020, y + .016, z + .040), .011, IRON, s("hp", z), 14); block(b, (.055, .050, .050), (-W / 2 - .020, -.012, z - .055), mat=IRON, seed=s("ps", z), r=.004, step=.03, amp=.0005, grime=.5)
    for z in (-.40, .46): block(b, (.060, .024, .060), (W / 2 - .035, -.009, z), mat=OILED, seed=s("wb", z), r=.004, step=.03, amp=.0006)
    [strap(b, (W / 2 - .110, y - .0005, zz), (W / 2 - .004, y - .0005, zz), -Y, .026, s("cr", zz), .004, BRASS, 2, .005) for zz in (H / 2 - .035,)]
    weather(b, .45, .15, .45, seed)
    return res(b, [box_hull(-W / 2 - .035, W / 2, -.066, 0, -H / 2, H / 2)], pivot=WALL + ", middle of the leaf", view=dict(SV, **hung(0, 50, .98, .05, az=-114)), close=dict(at=(0, y, .02), dist=.95, az=-104, pitch=3), notes="Sign of the clinic made from an old shutter leaf, 0.56 x 1.36 m: louvres above, two of them new; an enamelled panel below with three empty card holders for the hours. Still on its old hinges. " + ("No word." if blank else "Letters: CLINIC."))

@lean(.8)
def school_mixed(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H = 2.30, .50; y = -.042; n = 3; hh = H / n
    for i, m in enumerate((SILVER, SILVER, TNEW)): slab(b, [(x + (0 if i else .03) * (1 if x < 0 else -1), z) for x, z in rect(-W / 2, W / 2, -H / 2 + hh * i + .0012, -H / 2 + hh * (i + 1) - .0012)], FRONT(y, 0, 0), .026, m, s("pl", i), .004, grime=.5 - .15 * (i == 2))
    for x in (-.94, 0, .94): beam(b, (x, -.008, -H / 2 - .03), (x, -.008, H / 2 + .03), .060, .017, OILED, s("bt", x), up=Y, **SW); [bolt(b, (x, y, -H / 2 + hh * (i + .5)), -Y, .0062, s("bo", x, i)) for i in range(n)]
    if not blank: mixword(b, "SCHOOL", (.16, y, .010), .285, s("w"), (REDP, BRASS, TNEW, SBLUE, TERRA, KCOP), (.10, .05, .13, .07, .06, .04), fit=1.62, tilts=(0., .02, -.03, 0., .05, -.02))
    pict(b, "bell", (-.90, y, .006), .30, s("be"), KCOP, w=.080, t=.012)
    if not blank: nails(b, [(.16 + x, y - .001, z) for x, z in ((-.66, .172), (-.63, -.168), (.70, .176))], (0, -1, 0), .0042, s("nl"), IRON)
    chain(b, path(0, [(-.98, -.012, H / 2 + .030), (-.985, -.010, H / 2 + .10), (-.98, -.004, H / 2 + .17)], 0, 8), .0045, s("c0")); chain(b, path(0, [(.98, -.012, H / 2 + .030), (.985, -.010, H / 2 + .10), (.98, -.004, H / 2 + .17)], 0, 8), .0045, s("c1")); [pipe(b, (e * .98, -.028, H / 2 + .185), (e * .98, -.002, H / 2 + .185), .020, .010, IRON, s("hk", e), 18) for e in (-1, 1)]; [loop(b, (e * .98, -.012, H / 2 + .020), .016, .0055, X, IRON, s("ey", e), 18, 7) for e in (-1, 1)]
    weather(b, .45, .20, .5, seed)
    return res(b, [box_hull(-W / 2, W / 2, -.055, 0, -H / 2 - .03, H / 2 + .03)], pivot=WALL + ", middle of the board", view=dict(SV, **hung(.06, 48, .98, .06, az=-110)), close=dict(at=(-.05, y, .02), dist=1.35, az=-104, pitch=3), notes="School sign 2.3 m wide on two old boards and one new: every lost letter was made anew by the class that was in the workshop that year, so painted wood, brass, oak, slate-blue wood, fired clay and copper stand side by side. " + ("Boards and bell without letters." if blank else "Letters: SCHOOL."))

@lean(.8)
def library_mended(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); ya = -.62; zt = .52                                                             # wrought bracket, re-welded with a sleeve; book board hangs across the street
    block(b, (.070, .016, .62), (0, -.008, .26), mat=IRON, seed=s("wp"), r=.004, step=.05, amp=.0008, grime=.5); [bolt(b, (0, -.016, z), -Y, .010, s("wb", z)) for z in (0., .52)]
    beam(b, (0, -.010, zt), (0, -1.12, zt), .030, .030, IRON, s("am"), up=Z, **SI); tube(b, path(0, [(0, -.014, .02), (0, -.16, .08), (0, -.40, .26), (0, -.70, .47), (0, -.84, zt - .012)], 0, 26), .0115, IRON, 9, s("br")); scroll(b, (0, -.200, .385), -Y, Z, .098, 1.6, .0080, s("sc"), IRON); lathe(b, [(0, 0), (.020, 0), (.026, .014), (.012, .040), (0, .052)], (0, -1.12, zt), -Y, 16, BRASS, s("fn"), closed=False)
    pipe(b, (0, -.44, zt), (0, -.60, zt), .029, .0215, KCOP, s("sl"), 24); [dome_boss(b, (0, yy, zt + .029), Z, .005, s("sr", yy), KCOP) for yy in (-.47, -.57)]                       # sleeve over the old break
    q = PBuf(); L, H = .78, .54;                                                                                          # double book board, drawn in the plane x = 0
    top = lambda u: .055 * math.sin(np.pi * abs(u) / (L / 2)) ** .8 if abs(u) < L / 2 else 0.; us = np.linspace(L / 2, -L / 2, 33); O = [(-L / 2, -H / 2), (0, -H / 2 - .030), (L / 2, -H / 2)] + [(float(u), H / 2 + top(u)) for u in us]
    F = lambda x: (A([x, 0., 0.]), np.stack([Y, Z, X], 1)); cut = [-.052, .048]                                                      # three boards glued side by side; the middle one is new
    for i, (a, c, m) in enumerate(((-L / 2, cut[0], HULLG), (cut[0], cut[1], TNEW), (cut[1], L / 2, HULLG))): P = clip_poly(clip_poly(ccw(O), (-1, 0), -a - .0006), (1, 0), c - .0006); slab(q, P, F(.017), .034, m, s("bd", i), .004, np.pi / 2, grime=.5 - .25 * (i == 1))
    for e in (-1, 1):
        n = (e, 0, 0); x = e * .017; outline(q, [(u * .93, v * .92) for u, v in O], 0, s("ol", e), WAX, .010, .003, n, (x, 0, 0)); [bowtie(q, (x, c, z), n, Y, .070, .034, s("bk", e, c, z), OILED) for c in cut for z in (-.232, .165)]
        raised(q, plane((x, 0, 0), n), [(0, -H / 2 + .015), (0, H / 2 - .010)], .012, .004, s("sp", e), BROWNCOP); [raised(q, plane((x, 0, 0), n), [(d * .075, z), (d * .315, z + .012)], .010, .003, s("ln", e, d, z), WAX) for d in (-1, 1) for z in (-.175, -.130)]
        blank or [word(q, w_, (x, d * .200, .060), .125, s("w", e, d), (WAX, KCOP)[(d > 0) == (e > 0)], n, fit=.29, t=.005) for d, w_ in ((-e, "LIB"), (e, "RARY"))]
    zc = -.090; b.merge(q.xform(t=(0, ya, zc)))                                                                                     # middle of the board
    for d in (-1, 1):
        yy = ya + d * .200; zb = zc + H / 2 + top(.200) + .010; loop(b, (0, yy, zb + .008), .015, .0052, X, IRON, s("e0", d), 18, 7); loop(b, (0, yy, zt - .008), .027, .0055, X, IRON, s("e1", d), 22, 7); chain(b, [(0, yy, zb + .014), (0, yy, (zb + zt) / 2 - .004), (0, yy, zt - .026)], .0038, s("ch", d))
    weather(b, .55, .15, .5, seed)
    return res(b, [box_hull(-.035, .035, -.018, 0, -.06, .58), box_hull(-.03, .03, -1.17, 0, zt - .03, zt + .03), box_hull(-.025, .025, ya - L / 2, ya + L / 2, zc - H / 2 - .03, zc + H / 2 + .06)], pivot=WALL + ", at the lower bolt of the bracket", view=dict(SV, **hung(.10, 46, .98, .06, az=-52)), close=dict(at=(.02, ya, zc + .06), dist=1.15, az=-28, pitch=2), notes="Hanging sign of the library, 1.17 m out from the wall: a wooden book whose middle board is new and keyed in with dovetails; four letters on each side were lost and are copper now. The broken arm of the bracket is held by a copper sleeve. " + ("Book without letters." if blank else "LIBRARY across the open pages, both sides."))

@lean(.8)
def crafts_recast(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R0, R1, RT, n = .30, .405, .470, 16; y = -.060; D = .055; new = (2, 3, 4)            # old cast wheel; a broken sixth was cast anew in bronze and keyed in
    def seg(i0, i1, mat, sd, dy=0.):
        a0, a1 = 2 * np.pi * i0 / n, 2 * np.pi * i1 / n; O = []
        for i in range(i0, i1):
            c = 2 * np.pi * (i + .5) / n; p = 2 * np.pi / n
            O += [(R1, c - p * .5)] if i == i0 else []; O += [(R1, c - p * .27), (RT, c - p * .17), (RT, c + p * .17), (R1, c + p * .27), (R1, c + p * .5)]
        I_ = [(R0, a) for a in np.linspace(a1, a0, max(3, 3 * (i1 - i0)))]; slab(b, [(r * math.cos(a), r * math.sin(a)) for r, a in O + I_], FRONT(y + dy), D, mat, sd, .005, grime=.5)
    seg(5, 18, GIRON, s("old")); seg(2, 5, BROWNCOP, s("new"), -.0012)
    for i in (2, 5): a = 2 * np.pi * i / n; r = (R0 + R1) / 2; bowtie(b, (r * math.cos(a), y - .0014, r * math.sin(a)), (0, -1, 0), (-math.sin(a), 0, math.cos(a)), .085, .046, s("bk", i), STEELW, .010)
    for k in range(3): a = np.pi / 2 + k * 2 * np.pi / 3; d = A([math.cos(a), 0, math.sin(a)]); beam(b, d * .045 + A([0, y + D / 2, 0]), d * (R0 + .012) + A([0, y + D / 2, 0]), .036, .046, GIRON, s("sp", k), up=Y, **SI)
    lathe(b, [(.026, -.034), (.070, -.034), (.074, -.028), (.074, .030), (.026, .030)], (0, y + D / 2, 0), Y, 34, GIRON, s("hb")); lathe(b, [(0, -.012), (.024, -.012), (.024, .070), (0, .070)], (0, y + D / 2 - .034, 0), Y, 20, STEELW, s("ax"), closed=False)
    T_ = PBuf(); t_hammer(T_, s("hm"), .30); b.merge(T_.xform(rot("y", -2.2) @ rot("x", np.pi / 2), A([.088, y - .046, -.121]))); T_ = PBuf(); t_chisel(T_, s("ch"), .26, .018); b.merge(T_.xform(rot("y", -.94) @ rot("x", np.pi / 2), A([-.077, y - .070, -.105])))
    rod(b, (0, y - .030, 0), (0, y - .092, 0), .008, BRASS, s("tb"), 14); dome_boss(b, (0, y - .090, 0), -Y, .016, s("tc"), BRASS)
    for a in (.35, 2.45, 4.45): p = A([.352 * math.cos(a), 0, .352 * math.sin(a)]); rod(b, p + Y * (y + D - .004), p, .014, IRON, s("sb", a), 14); lathe(b, [(0, 0), (.026, 0), (.026, .008), (0, .008)], p, -Y, 18, IRON, s("sw", a), closed=False)
    weather(b, .5, .1, .55, seed)
    return res(b, [[(.475 * math.cos(a), yy, .475 * math.sin(a)) for a in np.arange(12) * np.pi / 6 for yy in (-.13, 0)]], pivot=WALL + ", centre of the wheel", view=dict(SV, **hung(0, 50, .98, .06, az=-112)), close=dict(at=(.10, y, .22), dist=.85, az=-100, pitch=4), notes="Sign of the craft yard, 0.94 m across: a real cast gear wheel with sixteen teeth. Three of them broke away with a piece of the rim; the piece was cast anew in bronze and is held by two steel keys. A hammer and a chisel lie across the hub. No words.")

@lean(.8)
def water_patched(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); foot(b, 0, 0, .40, .16, s("ft")); scarf_post(b, 0, 0, -.06, .30, 1.22, .110, s("po"), SILVER, TNEW, None, 2, BRASS, .32)
    zc = 1.62; R = .235; n = 40; th = np.linspace(0, 2 * np.pi, n + 1)[:-1]                                                          # hollow drop, beaten from two copper shells
    half = lambda z: float(np.interp(z, [-.245, -.235, -.19, -.10, 0, .10, .20, .30, .37, .392], [0, .060, .150, .222, .235, .205, .146, .080, .028, 0.])); zz = np.linspace(-.245, .392, 34); O = [(half(z), z) for z in zz][1:-1]
    G = A([[(half(z) * k, -.052 * math.sqrt(max(0., 1 - k * k)) * min(1., half(z) / .12), zc + z) for z in zz[1:-1]] for k in np.sin(np.linspace(-np.pi / 2, np.pi / 2, 25))]); sheet(b, G, COPPER, s("sf"), .0022); sheet(b, (G * [1, -1, 1])[::-1], COPPER, s("sk"), .0022)
    [tube(b, [(e * half(z), 0, zc + z) for z in zz], .0062, BROWNCOP, 8, s("sm", e)) for e in (-1, 1)]; lathe(b, [(0, -.03), (.012, -.03), (.010, .010), (0, .034)], (0, 0, zc + .398), n=12, mat=BROWNCOP, seed=s("tp"), closed=False)
    f = lambda x, z: (x, -.052 * math.sqrt(max(0., 1 - (x / half(z)) ** 2)) * min(1., half(z) / .12) - .0030, zc + z)
    for i, (x0, x1, za, zb_, m) in enumerate(((-.115, .010, -.120, .030, KCOP), (.050, .125, .035, .125, BROWNCOP))):
        P = A([[f(x, z) for z in np.linspace(za, zb_, 6)] for x in np.linspace(x0, x1, 7)]); sheet(b, P, m, s("pa", i), .0016); [dome_boss(b, f(x, z), -Y, .0042, s("pr", i, x, z), BROWNCOP) for x in np.linspace(x0 + .010, x1 - .010, 4) for z in (za + .010, zb_ - .010)]
    for j, dz in enumerate((-.172, -.202)): tube(b, [f(x, dz + .012 * math.sin(x * 42)) for x in np.linspace(-.105, .105, 25)], .0050, WAX, 7, s("wv", j))
    lathe(b, [(0, -.17), (.024, -.17), (.024, .006), (0, .006)], (0, 0, zc - .240), n=18, mat=BRASS, seed=s("sc"), closed=False); lathe(b, [(0, 0), (.070, 0), (.070, .010), (.030, .030), (0, .030)], (0, 0, 1.215), n=24, mat=BRASS, seed=s("cp"), closed=False)
    tp = (0, -.055, .92); block(b, (.090, .008, .150), (0, -.0585, .92), mat=BRASS, seed=s("bp"), r=.003, step=.04, amp=.0003); pict(b, "arrow", (0, -.0625, .92), .078, s("ar"), SBLUE, w=.11, t=.003)
    weather(b, .6, .5, .5, seed); cobbles(b, s("cb"), ((-.30, -.10, .08), (.27, .16, .09), (.12, -.30, .07)), .7); tufts(b, s("g"), ((-.26, .14), (.29, -.12), (-.06, -.29)), .26)
    return res(b, [box_hull(-.20, .20, -.20, .20, 0, .16), box_hull(-.062, .062, -.062, .062, .16, 1.25), [(x, y, zc + z) for y in (-.055, .055) for x, z in ((-.10, -.24), (.10, -.24), (.24, 0), (-.24, 0), (0, .42))]], pivot=GND, view=dict(SV, fill=.92, az=-112), close=dict(at=(0, 0, zc), dist=1.05, az=-104, pitch=3), notes="Water sign that shows the way to the well: a hollow copper drop, dented and mended with two riveted patches, on a post with a new foot and brass bands. The arrow is a separate brass plate. 2.0 m high.")

@lean(.8)
def verge_spliced(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); L = 2.0; n = 5; w = .56; st = (L - w) / (n - 1)      # low willow hoops, some renewed
    for i in range(n):
        x0 = -L / 2 + st * i; new = i in (1, 4); h = .40 + g.uniform(-.02, .02); y = (.014 if i % 2 else -.014); a = np.linspace(0, np.pi, 26); P = [(x0 + w / 2 - w / 2 * math.cos(t), y + .004 * math.sin(3 * t + i), -.14 + (h + .14) * math.sin(t) ** .62) for t in a]; tube(b, P, np.linspace(.0120, .0100, 26), WILLOW if new else SILVER, 9, s("hp", i))
        if i in (0, 3): p, q = A(P[9]), A(P[14]); d = unit(q - p); tube(b, [p - d * .06 + Y * (-.017), (p + q) / 2 + Y * (-.018) + Z * .006, q + d * .06 + Y * (-.017)], .0085, WILLOW, 8, s("sp", i)); [wrap(b, tuple(A(P[k]) + Y * (-.008)), unit(A(P[k + 1]) - A(P[k - 1])), .0205, .0026, 6, .0054, s("sw", i, k), ROPE) for k in (9, 14)]
    for i in range(n - 1): x = -L / 2 + st * i + (w + st) / 2; z = -.14 + (.40 + .14) * math.sin(math.acos(np.clip(1 - 2 * (x - (-L / 2 + st * i)) / w, -1, 1))) ** .62; wrap(b, (x, 0, z), unit(A([.30, 1., .30])), .021, .0028, 4, .0058, s("bd", i), ROPETAR if i % 2 else ROPE)
    q = PBuf(); slab(q, rrect(.130, .085, .012, 4)[0], FRONT(0.), .016, SILVER, s("sg"), .003, grime=.5); pict(q, "leaf", (-.050, 0, 0), .110, s("lf"), GREEN, w=.085, t=.004); slab(q, rrect(.052, .062, .006, 3)[0], FRONT(-.002, .068, 0), .003, KCOP, s("np"), .0008); pict(q, "plot", (.068, -.002, 0), .078, s("pl"), BROWNCOP, w=.085, t=.003); b.merge(q.xform(rot("x", -.22), A([.02, -.052, .56])))
    beam(b, (.02, -.034, -.16), (.02, -.034, .60), .030, .022, TNEW, s("st"), up=Y, **SW); weather(b, .55, .6, .4, seed); tufts(b, s("g"), tuple((x, .05 * (-1) ** i) for i, x in enumerate(np.linspace(-.92, .92, 9))), .26)
    return res(b, [box_hull(-L / 2, L / 2, -.05, .05, 0, .42), box_hull(-.12, .16, -.09, -.02, .1, .66)], connections=[("next hoops left", (-L / 2, 0, 0), (-1, 0, 0)), ("next hoops right", (L / 2, 0, 0), (1, 0, 0))], pivot=GND, view=dict(SV, fill=.92, az=-108), close=dict(at=(0, 0, .40), dist=1.05, az=-104, pitch=6), notes="Low border of willow hoops round planted ground, 2.0 m long: two hoops are new and still brown, two broken ones are splinted with a rod and cord, the rest is weathered grey. The small board asks people to keep off by pictures: a leaf and a planted plot.")

@lean(.7)
def closure_door(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H = .92, 1.72; q = PBuf(); n = 6; ws = W / n                                      # an old ledged door leaf set across the way
    for i in range(n): top = H - (.0, .015, .0, .030, .010, .0)[i]; beam(q, (-W / 2 + ws * (i + .5), 0, 0), (-W / 2 + ws * (i + .5), 0, top), ws - .003, .030, P_GREEN if i not in (1, 4) else (TIMBER, TNEW)[i == 4], s("bd", i), up=Y, **UW)
    for z in (.26, 1.42): beam(q, (-W / 2 + .03, .032, z), (W / 2 - .03, .032, z), .120, .034, TIMBER, s("lg", z), up=Y, **UW); beam(q, (-W / 2 - .010, -.0185, z), (W / 2 - .22, -.0185, z), .044, .006, IRON, s("sh", z), up=-Y, **SI); [dome_boss(q, (x, -.0215, z), -Y, .008, s("sb", z, x), IRON) for x in (-.40, -.22, -.04, .16)]
    pb = [(-W / 2 + .10, .33), (-W / 2 + .19, .33), (W / 2 - .10, 1.35), (W / 2 - .19, 1.35)]; slab(q, ccw(pb), (A([0, .017, 0]), XZY), .030, TIMBER, s("br"), .003, -math.atan2(1.02, .63)); lathe(q, [(.012, 0), (.026, 0), (.026, .008), (.012, .008)], (W / 2 - .075, -.0155, .86), -Y, 20, IRON, s("kh")); loop(q, (W / 2 - .075, -.040, .92), .034, .0060, Y, IRON, s("rg"), 24, 8); rod(q, (W / 2 - .075, -.012, .954), (W / 2 - .075, -.046, .954), .007, IRON, s("rs"), 10)
    w, h, zc = .76, .30, 1.10; slab(q, rrect(w / 2, h / 2, .012, 3)[0], FRONT(-.034, 0, zc), .018, REDP, s("pl"), .003, grime=.35); outline(q, rrect(w / 2 - .022, h / 2 - .022, .010, 3)[0], -.034, s("ol"), WAX, .010, .003, (0, -1, 0), (0, 0, zc)); [dome_boss(q, (e * (w / 2 - .040), -.034, zc + d * (h / 2 - .042)), -Y, .0065, s("ps", e, d), IRON) for e in (-1, 1) for d in (-1, 1)]
    if blank: pict(q, "noentry", (0, -.034, zc), .23, s("ne"), WAX, w=.09, t=.006)
    else: word(q, "CLOSED", (0, -.034, zc), .150, s("w"), WAX, fit=.60, t=.006)
    pict(q, "arrow", (-.05, -.0155, .62), .24, s("ar"), WAX, w=.10, t=.003)
    ln = .14; b.merge(q.xform(rot("x", -ln), A([0, 0, .035])))                                                                       # leans back on two struts
    for e in (-1, 1): x = e * .30; p0 = A([x, .055 + math.sin(ln) * 1.42 + .02, .035 + math.cos(ln) * 1.40]); p1 = A([x, .86, .030]); beam(b, p0, p1, .060, .045, (TIMBER, TNEW)[e > 0], s("st", e), up=X, **UW); beam(b, (x, -.02, .030), (x, .90, .030), .055, .050, TIMBER, s("sl", e), up=Z, **UW)
    frock(b, (0, .60, .13), (.46, .32, .28), .6, .04, s("rk"), LIME, .40); beam(b, (-.38, .60, .068), (.38, .60, .068), .085, .024, TIMBER, s("cb"), up=Z, **UW)
    weather(b, .5, .35, .45, seed)
    dz = lambda z, y=0.: (y * math.cos(ln) + z * math.sin(ln), .035 + z * math.cos(ln)); a, c = dz(0), dz(H)
    return res(b, [[(x, y + d, z) for x in (-W / 2, W / 2) for y, z in (a, c) for d in (-.05, .06)], [(x, y, z) for x in (-.34, .34) for y, z in ((0, 0), (.92, 0), (.92, .07), (.30, 1.40), (.22, 1.40))]], pivot=GND, view=dict(SV, fill=.92, az=-114), close=dict(at=(0, .12, 1.08), dist=1.25, az=-104, pitch=3), notes="An old door leaf used as a barrier: it leans on two struts weighted with a stone. One board is bare and one is new; the green paint, hinges and ring handle are those of the door. " + ("A red plate with the no-entry sign." if blank else "Red plate with the letters CLOSED.") + " An arrow points to the way round.")

@lean(.8)
def plot_recut(seed, digits="38", old="5"):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H, D = .36, .78, .22                                                           # old boundary stone with a new face let in
    O = ccw([(-W / 2 - .02, -.12), (W / 2 + .02, -.12), (W / 2, H - .10), (.09, H + .010), (-.05, H + .020), (-W / 2 + .01, H - .06)]); stone(b, A(O), (A([0, -D / 2, 0]), XZY), 0, D, LIME, s("st"), .034, .022, .0045, .006, 13., .020, 0., .012, True, 0., .35, .7, None, .012)
    y = -D / 2 - .003; zc = .50; slab(b, rrect(.140, .105, .006, 3)[0], FRONT(y - .006, .005, zc), .012, LNEW, s("pl"), .0025, grime=.15)
    [cramp(b, (.005 + e * .118, y - .006, zc + .060), (.005 + e * .166, y - .001, zc + .060), s("cr", e), -Y, .016, BRASS) for e in (-1, 1)]
    if digits.strip(): word(b, digits, (.005, y - .006, zc), .135, s("w1"), LEAD, t=.0030)
    if old: word(b, old, (-.02, y, .235), .105, s("w0"), GRIT, t=.0016); raised(b, plane((-.02, y - .0015, .235)), [(-.062, -.040), (.062, .040)], .010, .0018, s("x0"), GRIT, 0., 6)
    beam(b, (W / 2 + .070, .02, -.20), (W / 2 + .070, .02, .92), .042, .042, TNEW, s("pg"), up=Y, **SW); slab(b, rrect(.021, .021, .004, 3)[0], (A([W / 2 + .070, .02, .926]), np.eye(3)), .070, REDP, s("tp"), .003, rings=2); wrap(b, (W / 2 + .070, .02, .60), Z, .0330, .0032, 5, .0068, s("ws"), ROPETAR)          # survey peg beside the stone
    weather(b, .55, .85, .6, seed); cobbles(b, s("cb"), ((-.30, -.06, .09), (.20, -.24, .07), (-.10, .24, .08)), .6); tufts(b, s("g"), ((-.26, .16), (.36, .16), (-.12, -.24), (.16, .22)), .30)
    return res(b, [box_hull(-W / 2 - .02, W / 2 + .02, -D / 2, D / 2, 0, H), box_hull(W / 2 + .045, W / 2 + .095, -.005, .045, 0, .93)], pivot=GND, view=dict(SV, fill=.92, az=-112), close=dict(at=(.02, y, zc), dist=.72, az=-102, pitch=4), notes="Old boundary stone of a garden plot, 0.8 m high: the plots were numbered anew, so a plate of fresh limestone was let into the mossy stone and fixed with brass cramps; the struck-out old number is still there below. A survey peg with a red head stands beside it. " + ("Without numbers." if not digits.strip() else "Old " + old + ", now " + digits + "."))

@lean(.7)
def meridian_rejoined(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); K = dict(step=.05, amp=.004, chips=.010); zt = steps8(b, .62, 2, .16, s("sp"), .20); w = .30; block(b, (w + .10, w + .10, .18), (0, 0, zt + .08), mat=LIME, seed=s("ba"), r=.024, moss=.4, **K); z = zt + .168; zb = z + .62      # measuring pillar, broken once at zb
    block(b, (w, w, .622), (0, 0, z + .310), mat=LIME, seed=s("lo"), r=.016, moss=.25, **K); q = PBuf(); block(q, (w, w, .700), (0, 0, .353), mat=LIME, seed=s("hi"), r=.016, moss=.15, **K); block(q, (w + .07, w + .07, .120), (0, 0, .762), mat=LNEW, seed=s("cp"), r=.010, step=.05, amp=.0014, chips=.002); b.merge(q.xform(rot("z", .040), A([.005, -.004, zb]))); top_ = zb + .822      # the upper part sits a hair turned, its cap is new
    ap = w / 2 + .004
    for dz, h, e in ((-.075, .150, .006), (-.092, .024, .011), (.068, .024, .011)):                                                   # bronze collar over the break: four plates between two flat rings
        r = ap + e
        for d in (-1, 1): beam(b, (d * r, -r - .0065, zb + dz + h / 2), (d * r, r + .0065, zb + dz + h / 2), .013, h, BROWNCOP, s("cx", dz, d), up=Z, **SI); beam(b, (-r + .0066, d * r, zb + dz + h / 2), (r - .0066, d * r, zb + dz + h / 2), .013, h, BROWNCOP, s("cy", dz, d), up=Z, **SI)
    [dome_boss(b, A(n) * (ap + .0125) + A([-n[1], n[0], 0]) * u + Z * (zb + d), n, .0085, s("cb", n, u, d), BRASS) for n in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)) for u in (-.115, 0, .115) for d in (-.036, .036)]
    y = -w / 2 - .003; zc = zb + .42; sdisc(b, (0, y + .002, zc), (0, -1, 0), .098, .012, BRASS, s("ds"), 44, .002); pict(b, "meridian", (0, y - .010, zc), .165, s("pc"), SBLUE, w=.07, t=.003)
    if not blank: word(b, "MERIDIAN", (0, y, zb - .215), .046, s("w1"), LEAD, fit=.225, t=.003)
    pict(b, "arrow", (0, y, zb - .330), .110, s("ar"), LEAD, w=.10, t=.003)
    lathe(b, [(0, 0), (.080, 0), (.080, .010), (.062, .016), (0, .016)], (.004, -.003, top_ - .001), n=40, mat=BRASS, seed=s("tp"), closed=False); beam(b, (.004, -.070, top_ + .017), (.004, .066, top_ + .017), .006, .004, STEELW, s("ln"), up=Z, **SI); lathe(b, [(0, 0), (.009, 0), (.004, .110), (0, .114)], (.004, .040, top_ + .012), n=12, mat=BRASS, seed=s("gn"), closed=False)
    weather(b, .55, .65, .5, seed); tufts(b, s("g"), ((-.60, -.24), (.58, .30), (.22, -.62), (-.34, .56)), .24); cobbles(b, s("cs"), ((-.70, .10, .09), (.52, -.50, .08)), .5)
    return res(b, [disc_hull(.62, 0, .16, 8), disc_hull(.42, .16, .32, 8), box_hull(-.17, .17, -.17, .17, .32, top_)], pivot=GND, view=dict(SV, fill=.92, az=-112), close=dict(at=(0, 0, zb + .08), dist=1.15, az=-102, pitch=4), notes="Measuring pillar of the research line, 1.9 m high: it broke in two and was joined again with a bronze collar, slightly turned; the head was cut anew. Brass disc with the meridian sign, on top a plate with a sighting line and pin. " + ("No words." if blank else "Lead letters: MERIDIAN."))

@lean(.8)
def flag_patched(seed, flag=True, pole=True):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H, T = 1.65, 1.10, 4.70; zj = 1.55
    if pole:
        block(b, (.62, .62, .40), (0, 0, .10), mat=LIME, seed=s("b0"), r=.028, step=.055, amp=.006, chips=.015, moss=.45); block(b, (.40, .40, .16), (0, 0, .375), mat=LNEW, seed=s("b1"), r=.012, step=.05, amp=.002, chips=.003)
        lathe(b, [(0, 0), (.046, 0), (.046, zj - .455 + .22), (0, zj - .455 + .22)], (0, 0, .455), n=26, mat=TNEW, seed=s("p0"), closed=False, along=True, grime=.25)                                   # new foot of the pole
        lathe(b, [(0, 0), (.0452, 0), (.0452, .6), (.030, T - zj - .22), (0, T - zj - .22)], (0, 0, zj + .22), n=26, mat=WHITE, seed=s("p1"), closed=False, along=True, grime=.5)
        G = A([[(.0472 * math.sin(a), -.0472 * math.cos(a), z) for z in np.linspace(zj - .06 + .16 * math.sin(a), zj + .222, 6)] for a in np.linspace(-1.35, 1.35, 15)]); sheet(b, G, WHITE, s("sf"), .0016)            # tongue of the scarf joint on the front
        [lathe(b, [(.0445, 0), (.0535, 0), (.0535, .040), (.0445, .040)], (0, 0, z), n=28, mat=BROWNCOP, seed=s("bd", z)) for z in (zj - .26, zj - .02, zj + .22)]
        lathe(b, [(0, 0), (.044, 0), (.046, .008), (.016, .022), (.026, .040), (.030, .060), (.022, .082), (0, .090)], (0, 0, T), n=22, mat=KCOP, seed=s("tr"), closed=False); cleat(b, (0, -.046, 1.05), 0., s("ct"), .14)
        rope_line(b, (.040, -.014, T - .05), (.036, -.056, 1.08), 0., .0042, s("h1")); rope_line(b, (.030, .038, T - .05), (.022, -.060, 1.04), 0., .0042, s("h2")); loop(b, (.036, .010, T - .045), .028, .0080, Y, BRASS, s("bk"), 22, 8)
        weather(b, .5, .5, .5, seed); tufts(b, s("g"), ((-.36, -.16), (.34, .24), (.05, -.38)), .20)
    if flag:
        x0 = .060 if pole else 0.; zt = T - .14 if pole else 0.; k = 1. if pole else 0.
        G = lambda u, v: np.stack([x0 + u * W * (1 - .060 * k), k * u ** .7 * (.115 * np.sin(u * 8.0 - .4 + v * 1.2) + .045 * np.sin(u * 17 + v * 2.6)), zt + (v - 1) * H - k * (.20 * u ** 1.4 + .030 * u * np.sin(u * 8 + v * 3))], -1)
        u, v = np.meshgrid(np.linspace(0, 1, 41), np.linspace(0, 1, 21), indexing="ij"); flagcloth(b, G(u, v), FLAG, s("fl"), .0020)
        def nr(uu, vv): d = 1e-3; g = lambda a, c: G(np.float64(a), np.float64(c)); return np.cross(g(uu + d, vv) - g(uu - d, vv), g(uu, vv + d) - g(uu, vv - d))
        f = lambda uu, vv: G(np.float64(uu), np.float64(vv)); back_ = lambda uu, vv: -nr(uu, vv)
        for i, (ua, ub, va, vb, m) in enumerate(((.845, .970, .060, .270, SLATEL), (.300, .390, .640, .800, OCHL), (.030, .130, .080, .230, CLAYL), (.700, .765, .840, .950, GREYL))):
            for e, nf in ((0, nr), (1, back_)): cpatch(b, f, ua, ub, va, vb, m, s("pt", i, e), nf, .0018, 9, FLAX)
        if pole: [loop(b, (.050, 0., zt - H * q_), .018, .0028, Z, BRASS, s("rg", q_), 16, 6) for q_ in (.02, .34, .66, .98)]
    if not pole: return res(b, [], pivot="upper corner at the pole; the cloth runs along +X and hangs down", view=dict(SV, **hung(-.55, 48, .98, .05, az=-100)), close=dict(at=(1.40, 0, -.80), dist=1.0, az=-98, pitch=3), notes="The patched flag alone, flat, 1.65 x 1.10 m, 40 x 20 quads plus patches with stitches, for cloth simulation: pin the vertices at x = 0. No collision.", lod="Nanite off for simulated cloth; LOD1 at half the grid")
    return res(b, [box_hull(-.31, .31, -.31, .31, 0, .30), box_hull(-.20, .20, -.20, .20, .30, .46), disc_hull(.055, .46, T + .09, 8)], pivot=GND + "; the flag flies along +X", view=dict(SV, fill=.92, az=-108), close=dict(at=(1.05, 0, T - .75), dist=2.0, az=-104, pitch=0) if flag else dict(at=(0, 0, zj), dist=1.1, az=-112, pitch=4), notes="Flag pole of a small town square, 4.8 m high: the pole has a new foot joined to the old painted part with a long scarf and three copper bands, on a stone base with a renewed upper block. " + ("The flag is patched in four places with other cloth, stitched on both sides; it is frozen in a light wind." if flag else "Without a flag; `ORRA-3000_PatchedFlag_ClothOnly` belongs at (0.06, 0, 4.56)."))
