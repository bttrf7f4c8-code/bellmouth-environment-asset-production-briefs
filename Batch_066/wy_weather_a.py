"""Weather-exposed marker and mount, first half: ORRA-2481 to 2490 (V5). Open letters, slats and bars that let the wind through, stone, cast iron and bronze that need no roof."""
from wy_base import *

@lean(.7)
def welcome_wall(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); L, zt = 2.90, .54; core_(b, .15, -.10, zt - .05); b.V[-1][:, 0] *= (L / 2 - .10) / .15
    for i, (z0, z1, d) in enumerate(((-.10, .13, .50), (.13, .30, .46), (.30, .44, .43))): crack_row(b, -L / 2, L / 2, -d / 2, d / 2, z0, z1, s("c", i), moss=.45 - .12 * i)
    crack_row(b, -L / 2 - .04, L / 2 + .04, -.235, .235, .44, zt, s("cap"), LIME, .42, .62, .30)
    for e in (-1, 1):                                                                                # end stones carry the frame
        frock(b, (e * (L / 2 + .16), .02, .30), (.36, .46, .86), .3 * e, .06, s("es", e), LIME, .40)
    zb = zt + .115; beam(b, (-1.24, 0, zb), (1.24, 0, zb), .050, .022, GIRON, s("rb"), **SI)
    for x in (-1.12, -.40, .40, 1.12): rod(b, (x, 0, zt - .06), (x, 0, zb - .008), .013, GIRON, s("st", x), 12); lathe(b, [(0, 0), (.034, 0), (.034, .006), (.020, .014), (0, .014)], (x, 0, zt - .002), n=16, mat=GIRON, seed=s("pl", x), closed=False)
    ht = zb + .011
    if not blank:
        h = openword(b, "BELLMOUTH", (0, 0, ht + .205), .41, s("w"), COPPER, .026, .145, .26, fit=2.34); g_, W = layout("BELLMOUTH", .26)
        for i, (ch, x) in enumerate(g_): xm = (x + FONT[ch][0] / 2 - W / 2) * h; [rod(b, (xm + d, .004, ht - .004), (xm + d, .004, ht + .205 - h / 2 + .03), .0065, GIRON, s("pn", i, d), 8) for d in (-.05, .05)]
        raised(b, plane((0, -.013, ht + .205), (0, -1, 0), 1.), [(-1.20, .272), (1.20, .272)], .020, .026, s("tb"), GIRON, 0., 8, 0.)
        [rod(b, (e * 1.20, 0, ht - .004), (e * 1.20, 0, ht + .480), .011, GIRON, s("ep", e), 12) for e in (-1, 1)]
    weather(b, .55, .75, .5, seed); tufts(b, s("g"), ((-1.55, -.32), (-.70, -.32), (.25, -.34), (1.10, -.31), (1.72, -.10), (-1.72, .22), (.60, .33), (-.35, .32)), .26)
    return res(b, [box_hull(-L / 2 - .34, L / 2 + .34, -.24, .24, 0, zt), *([box_hull(-1.24, 1.24, -.03, .03, zt, ht + .49)] if not blank else [])], pivot=GND, view=dict(SV, fill=.92, az=-112), close=dict(at=(-.62, 0, .86), dist=1.55, az=-108, pitch=5), notes="Town name at the roadside for an open, windy place: a dry-stone wall 3.6 m long and 0.54 m high carries " + ("an iron rail for letters; without letters." if blank else "open copper letters, 0.35 m high, on an iron rail. Wind and rain go through them; from behind they read mirrored. Letters: BELLMOUTH."))

@lean(.8)
def coop_slats(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); L = 1.72; y = -.085; rows = ((.30, .150), (.10, .150), (-.085, .118))
    for i, (z, h) in enumerate(rows): m = (SILVER, SILVER, BLEACH)[i]; beam(b, (-L / 2 + .012 * i, y, z), (L / 2 - .010 * i, y, z), .026, h, m, s("sl", i), **SW)
    for x in (-.62, .62):
        beam(b, (x, y + .022, -.165), (x, y + .022, .405), .050, .014, GIRON, s("up", x), up=Y, **SI); [bolt(b, (x, y - .013, z), -Y, .008, s("bo", x, z)) for z, _ in rows]
        for z in (0., -.16): [beam(b, (x + e * .030, y + .026, z), (x + e * .030, .040, z), .008, .034, GIRON, s("cl", x, z, e), up=Z, **SI) for e in (-1, 1)]
        wrap(b, (x, 0, 0), X, .0290, .0055, 5, .011, s("ls", x), ROPETAR)
    if not blank: word(b, "HARBOR", (-.02, y - .013, .300), .108, s("w1"), SBLUE, fit=.95, t=.005); word(b, "COOPERATIVE", (0, y - .013, .100), .108, s("w2"), SBLUE, fit=1.42, t=.005)
    t = np.linspace(0, 2 * np.pi, 41)[:-1]; c = A([0, y, .575]); up = [(.250 * math.cos(a) * (1 if math.cos(a) > 0 else .92), .098 * math.sin(a) * (1 - .10 * math.cos(a))) for a in t]                     # fish cut from plate, with a tail
    slab(b, up, FRONT(y - .004, .03, .575), .008, IRON, s("fi"), .002, grime=.5); slab(b, ccw([(-.17, .022), (-.33, .105), (-.292, 0), (-.33, -.105), (-.17, -.022)]), FRONT(y - .003, .03, .575), .006, IRON, s("ft"), .002, grime=.5); loop(b, (.19, y - .006, .597), .015, .0040, Y, BRASS, s("fe"), 18, 6); raised(b, plane((.03, y - .004, .575)), [(.10 + .030 * math.cos(a), .075 * math.sin(a)) for a in np.linspace(-1.1, 1.1, 11)], .010, .004, s("fg"), BRASS, 0., 6, .001)
    [rod(b, (x, y + .012, .37), (x, y + .012, .535), .0075, GIRON, s("fr", x), 10) for x in (-.10, .14)]
    [slotcard(b, x, -.085, y - .013, .44, .062, s("sc", x), GIRON) for x in (-.28, .28)]
    return res(b, [box_hull(-L / 2, L / 2, y - .03, .045, -.17, .41), box_hull(-.30, .29, y - .02, y + .02, .41, .69)], pivot="axis of the railing's top rail (y = 0, z = 0), middle of the sign; it faces -Y (Unreal: +Y)", view=dict(SV, **hung(.24, 46, .98, .10, az=-114)), close=dict(at=(-.36, y, .26), dist=1.10, az=-106, pitch=3), notes="Sign of the harbour cooperative for an open quay railing: three silver-grey slats with gaps for the wind, two iron uprights that grip the top rail (up to 58 mm thick) from both sides, a fish cut from iron plate, two empty cards for today's catch. " + ("Slats without letters." if blank else "Raised letters: HARBOR COOPERATIVE."))

@lean(.8)
def market_bars(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); block(b, (.44, .44, .20), (0, 0, .02), mat=LIME, seed=s("ft"), r=.020, step=.05, amp=.005, chips=.012, moss=.35); flange_foot(b, 0, 0, .118, .155, s("fl"), GIRON, .11, .042); lathe(b, [(0, 0), (.040, 0), (.038, 1.2), (.036, 2.42), (0, 2.42)], (0, 0, .16), n=24, mat=GIRON, seed=s("po"), closed=False, grime=.45); [lathe(b, [(.034, 0), (.052, .004), (.056, .016), (.052, .028), (.034, .032)], (0, 0, z), n=24, mat=GIRON, seed=s("rg", z)) for z in (1.72, 2.30)]
    zc, L, h = 2.02, 1.12, .27; x0 = .075; P = [(x0, -h / 2), (x0 + L - .17, -h / 2), (x0 + L, 0), (x0 + L - .17, h / 2), (x0, h / 2), (x0, -h / 2)]; O = lambda p: A([p[0], 0, zc + p[1]])
    for i in range(5): beam(b, O(P[i]) + Y * .0004 * i, O(P[i + 1]) + Y * .0004 * i, .044, .014, GIRON, s("fr", i), up=np.cross(unit(O(P[i + 1]) - O(P[i])), Y), **SI)
    [dome_boss(b, O(p) - Y * .021, -Y, .010, s("rv", i), BRASS) for i, p in enumerate(P[:5])]; [beam(b, (.030, 0, zc + z), (x0 + .02, 0, zc + z), .036, .026, GIRON, s("arm", z), **SI) for z in (-.085, .085)]
    beam(b, O((x0, 0)) + Y * .012, O((x0 + L - .012, 0)) + Y * .012, .010, .018, GIRON, s("mb"), **SI)
    if not blank: openword(b, "MARKET", (x0 + .47, -.006, zc), .170, s("w"), WAX, .022, .16, fit=.80)
    tube(b, path(0, [(.034, 0, 2.52), (.30, 0, 2.46), (.55, 0, 2.30), (.72, 0, zc + h / 2 + .006)], 0, 18), .010, GIRON, 9, s("br"))
    zb = 2.58; R = .175                                                                           # basket of bars: birds can sit on it, wind goes through
    for z, r in ((0, .115), (.115, .160), (.215, R)): loop(b, (0, 0, zb + z), r, .0080, Z, GIRON, s("bh", z), 40, 8)
    for i in range(14): a = i * 2 * np.pi / 14; e = A([math.cos(a), math.sin(a), 0]); tube(b, path(0, [e * .115 + Z * zb, e * .142 + Z * (zb + .06), e * .160 + Z * (zb + .115), e * R + Z * (zb + .215)], 0, 9), .0050, GIRON, 6, s("bb", i))
    [rod(b, A([math.cos(a), math.sin(a), 0]) * .03 + Z * (zb - .012), A([math.cos(a), math.sin(a), 0]) * .112 + Z * (zb - .002), .0065, GIRON, s("bs", a), 8) for a in np.arange(4) * np.pi / 2 + .4]; a = np.linspace(0, np.pi, 25); tube(b, np.stack([R * np.cos(a), 0 * a, zb + .215 + .20 * np.sin(a)], 1), .0090, GIRON, 8, s("bg"))
    weather(b, .5, .5, .3, seed); tufts(b, s("g"), ((-.28, -.12), (.27, .10), (.05, -.29)), .20)
    return res(b, [box_hull(-.22, .22, -.22, .22, 0, .12), disc_hull(.16, .12, .30, 8), disc_hull(.05, .3, 2.6, 8), [(x, y, zc + z) for y in (-.025, .025) for x, z in P[:5]], disc_hull(R + .01, zb, zb + .22, 10)], pivot=GND + "; the arrow points along +X", view=dict(SV, fill=.92, az=-112), close=dict(at=(.42, 0, 2.18), dist=1.75, az=-106, pitch=0), notes="Market arrow for an open square by the sea: a cast post, an arrow of flat bars and a basket of iron rods. Nothing on it catches the wind. Underside of the arrow 1.88 m above ground: keep it over planting or at the edge of the walk. " + ("Arrow without letters." if blank else "Open letters: MARKET; mirrored from behind."))

@lean(.8)
def crossing_cutwater(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = 1.02; hw = .30; a = np.linspace(-.92, .92, 13); fr = [(hw * math.sin(t) / math.sin(.92), -.18 - .34 * (math.cos(t) - math.cos(.92)) / (1 - math.cos(.92))) for t in a]                        # pointed plan like a bridge pier's cutwater
    P = ccw([(-hw, .24)] + [(x, y) for x, y in fr] + [(hw, .24)]); z = -.14; hs = (.34, .27, .25, .30)
    for i, h in enumerate(hs): k = 1.06 if i == 0 else 1.; stone(b, A([(x * k, y * k) for x, y in P]), GROUND, z + h - .004, h - .008, LIME, s("cs", i), .040, .016, .004, .004, 14., .010, 0., .012, True, .5 if i < 2 else .2, .45 - .12 * i, .7, None, .010); z += h
    k_ = 1.10; stone(b, A([(x * k_, y * k_ * (1 if y < 0 else 1.05)) for x, y in P]), GROUND, z + .115, .118, LIME, s("cp"), .040, .030, .035, .004, 14., .012, 0., .012, True, .1, .35, .7, None, .012); core_(b, .16, -.1, z + .04, 0, .02)
    yb = .24 + .003                                                                                # the flat back carries the plate, the nose looks upstream
    q = PBuf(); O = arch(.40, -.30, .30, 19); slab(q, O, FRONT(-.012), .012, BRASS, s("pl"), .003, grime=.45); outline(q, [(x * .90, zz * .93) for x, zz in O], -.012, s("ol"), BRASS, .008, .004); pict(q, "bridge", (0, -.012, .115), .215, s("br"), BRASS, w=.070, t=.010); pict(q, "arrow", (0, -.012, -.205), .150, s("ar"), BRASS, w=.11, t=.009)
    if not blank: word(q, "RIVER", (0, -.012, -.025), .052, s("w1"), BRASS, t=.007, fit=.30); word(q, "CROSSING", (0, -.012, -.105), .052, s("w2"), BRASS, t=.007, fit=.31)
    [dome_boss(q, (x, -.012, zz), -Y, .009, s("sb", x, zz), BRASS) for x in (-.165, .165) for zz in (-.265, .08)]; b.merge(q.xform(rot("z", np.pi), A([0, yb, .56])))
    # bronze level marks on the nose: every 0.1 m, longer at 0.5 m
    for i in range(1, 9):
        zz = .10 * i; w = .50 if i == 5 else .30; t = np.linspace(-w, w, 11); Q = np.stack([np.interp(t, a, [p[0] for p in fr]), np.interp(t, a, [p[1] for p in fr]), 0 * t + zz], 1); T_ = nrm_rows(np.gradient(Q, axis=0)); sweep(b, Q, np.tile(Z, (11, 1)), np.cross(T_, Z), .016 if i == 5 else .009, .014, BRASS, s("lv", i), grime=.5)
    weather(b, .85, .8, .75, seed); cobbles(b, s("cb"), ((-.42, -.30, .10), (.44, -.22, .09), (-.10, -.72, .08), (.46, .16, .07), (-.45, .20, .08)), .5); tufts(b, s("g"), ((-.46, -.05), (.42, .34), (-.30, .40)), .24)
    return res(b, [[(x * 1.05, y * 1.05, zz) for x, y in [(-hw, .24), (-hw, -.18), (-.17, -.42), (0, -.53), (.17, -.42), (hw, -.18), (hw, .24)] for zz in (-.05, z + .11)]], pivot="centre of the foot at ground level; the nose with the level marks points to -Y (upstream), the plate looks to +Y (Unreal: -Y)", view=dict(SV, fill=.86, az=66, eye=1.35), close=dict(at=(0, .25, .58), dist=1.05, az=72, pitch=6), notes="Stone at a river crossing that floods: pointed plan like a bridge pier so that flood water and driftwood slide past, 1.17 m high. Bronze lines on the nose show the water level every 10 cm, the wide one at 50 cm. The plate on the back shows a bridge and an arrow. " + ("No words." if blank else "Letters: RIVER CROSSING."))

@lean(.75)
def farm_holestone(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); H = 1.16; n, m = 52, 9; hole = A([.03, .82]); rh = .072
    out = lambda t: (1 + .055 * np.sin(2 * t + .6) + .045 * np.sin(3 * t + 2.1) + .022 * np.sin(7 * t)); th = np.linspace(0, 2 * np.pi, n + 1)[:-1]                              # upright field stone with a drilled hole: ring of points between hole and outline, front and back
    E = np.stack([np.sign(np.cos(th)) * np.abs(np.cos(th)) ** .72 * .285 * out(th), np.sign(np.sin(th)) * np.abs(np.sin(th)) ** .78 * (H + .16) / 2 * (1 + .03 * np.sin(3 * th))], 1) + [0, (H - .16) / 2]
    Ho = hole + rh * np.stack([np.cos(th), np.sin(th)], 1); k = np.linspace(0, 1, m) ** .85; dv = E - Ho; V, C = [], []; T = .135
    for e in (-1, 1):
        G = Ho[None] + dv[None] * k[:, None, None]; r_ = k[:, None]; prof = T * np.sqrt(np.clip(1 - (np.clip(r_ - .35, 0, 1) / .66) ** 2.6, 0, 1)) * (.80 + .20 * np.clip(r_ / .16, 0, 1)); prof = np.maximum(prof, .012) * (1.10 - .28 * np.clip(G[..., 1] / H, 0, 1)); V.append(np.stack([G[..., 0], e * prof, G[..., 1]], -1))
    A_ = np.concatenate([V[0], V[1][::-1]], 0); mm = len(A_); P3 = A_.reshape(-1, 3); P3 = P3 + .010 * np.stack([noise3(P3 * 6 + 3, 4), noise3(P3 * 6 + 9, 4), noise3(P3 * 6 + 17, 4)], 1) + .0035 * noise3(P3 * 26, 5)[:, None]; I = np.arange(mm * n).reshape(mm, n); J = np.roll(I, -1, 1); I2 = np.roll(I, -1, 0); J2 = np.roll(J, -1, 0); F = np.stack([I, I2, J2, J], -1).reshape(-1, 4)
    U = P3[:, [0, 2]] + np.c_[P3[:, 1] * .9, 0 * P3[:, 1]]; g_ = noise3(P3 * 4, 8); col_ = np.clip(np.stack([0 * g_ + .1, .30 + .5 * g_ + .3 * (P3[:, 1] > 0), .35 + .3 * g_, 0 * g_ + .5], 1), 0, 1); q = PBuf(); q.add(P3, F, U[F] / TILE_M[LIME], col_, LIME)
    v0 = P3[F]; cen = v0.mean(1); nn = np.cross(v0[:, 2] - v0[:, 0], v0[:, 3] - v0[:, 1]); sgn = np.sum(nn[:, 1] * np.sign(cen[:, 1])); (q.F.__setitem__(-1, q.F[-1][:, ::-1]), q.U.__setitem__(-1, q.U[-1][:, ::-1])) if sgn < 0 else None; b.merge(q)
    zc = hole[1]; rod(b, (hole[0], -.20, zc), (hole[0], .175, zc), .0165, IRON, s("ax"), 14); [lathe(b, [(0, 0), (.052, 0), (.052, .007), (.026, .014), (.026, .030), (0, .030)], (hole[0], e * (.128 if e > 0 else .140), zc), Y * e, 18, IRON, s("ws", e), closed=False) for e in (-1, 1)]
    for i, (d, a, L, y, kd) in enumerate(((1, .10, .60, -.183, "barley"), (-1, .16, .54, -.196, "leaf"))):       # two iron arrows, one to each side
        f = PBuf(); Pz = [(d * x, z) for x, z in ((-.05, -.034), (L - .16, -.026), (L - .16, -.078), (L, 0), (L - .16, .078), (L - .16, .026), (-.05, .034))]; slab(f, Pz if d > 0 else Pz[::-1], FRONT(0), .010, (REDP, SGREEN)[i], s("ab", i), .002, grime=.45)
        sdisc(f, (d * L * .42, -.0004, 0), -Y, .060, .006, WAX, s("dk", i), 30, .002); pict(f, kd, (d * L * .42, -.0064, 0), .088, s("pc", i), STOVE, w=.085, t=.004); b.merge(f.xform(rot("y", -d * a), A([hole[0], y, zc])))
    lathe(b, [(0, 0), (.026, 0), (.026, .010), (.016, .024), (0, .026)], (hole[0], -.196, zc), -Y, 6, IRON, s("nt"), closed=False); weather(b, .5, .55, .45, seed); cobbles(b, s("cb"), ((-.34, -.10, .11), (.36, .06, .10), (.12, -.24, .08), (-.16, .24, .09)), .55); tufts(b, s("g"), ((-.30, .16), (.30, -.18), (-.12, -.26), (.22, .24)), .28, "grass_dry")
    return res(b, [[(x, y, z) for x, z in ((-.30, 0), (.30, 0), (-.28, .8), (.27, .8), (-.14, H + .02), (.14, H + .02)) for y in (-.13, .13)], box_hull(-.52, .64, -.215, -.165, zc - .16, zc + .16)], pivot=GND + "; arrows to both sides", view=dict(SV, fill=.88, az=-114), close=dict(at=(.04, -.16, .84), dist=1.05, az=-104, pitch=4), notes="Farm track marker made to last in open fields: a lichened field stone 1.14 m high with a drilled hole, through it an iron axle with two painted iron arrows (grain to the right, vegetables to the left). The nut can be loosened to turn them; here they are one mesh. No words.")

@lean(.8)
def trail_tripod(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zk = 2.02; ft = [A([1.02 * math.cos(a), .92 * math.sin(a), 0]) for a in (-2.62, -.52, 1.57)]
    for i, p in enumerate(ft): u = unit(Z * zk - p); e = A([math.cos(i * 2.1), math.sin(i * 2.1), 0]) * .050; bar(b, p - u * .10 + e, Z * zk + u * (.42 + .05 * i) + e, .040, s("pl", i), SILVER, 11, .012, .30, 14)
    for q, d in ((-.030, 0), (.030, 1)): wrap(b, (0, 0, zk + q), Z, .088, .0085, 3, .017, s("lw", d), ROPETAR)
    c = A([0, 0, .52]); frock(b, c, (.46, .38, .40), .5, .10, s("st"), BASALT, .15); rx, ry, rz = .235, .195, .205                       # ballast stone in a rope sling: it pulls the three poles together
    for k in range(4): a = k * np.pi / 2 + .5; d = A([math.cos(a), math.sin(a), 0]); t = np.linspace(-1.45, .5, 12); tube(b, path(s("sl", k), [c + d * [rx * math.cos(q), ry * math.cos(q), 0] * 1.10 + Z * rz * 1.10 * math.sin(q) for q in t] + [c + d * .10 + Z * (rz + .14), c + Z * (rz + .30)], .001, 26), .0095, ROPETAR, 7, s("sr", k))
    loop(b, c + Z * .035, .262, .0095, Z, ROPETAR, s("bl"), 40, 7); b.V[-1][:, 1] = b.V[-1][:, 1] * .85; wrap(b, c + Z * (rz + .30), Z, .017, .0075, 4, .014, s("kn"), ROPETAR); rope_line(b, c + Z * (rz + .30), Z * (zk - .04), 0, .0125, s("ml"), ROPETAR)
    p0, p1 = ft[0], ft[1]; zb = 1.32; e0, e1 = (p0 + (Z * zk - p0) * zb / zk), (p1 + (Z * zk - p1) * zb / zk); y = min(e0[1], e1[1]) - .058
    for i, (z, w, m, kd) in enumerate(((1.36, .66, OCHRE, "peak"), (1.18, .82, SBLUE, "house"))):
        q = PBuf(); d = 1 if i == 0 else -1; P = [(d * x, zz) for x, zz in arrowpts(w, .150, .080)]; slab(q, P if d > 0 else P[::-1], FRONT(0), .024, m, s("ab", i), .004, grime=.5); pict(q, kd, (d * (w / 2 - .17), -.0004, 0), .110, s("pc", i), WAX, w=.085, t=.005); outline(q, [(x * .95, zz * .82) for x, zz in P], 0, s("ol", i), WAX, .006, .003)
        slotcard(q, -d * .06, 0, 0, .30, .070, s("sc", i), GIRON); [bolt(q, (x, -.001, zz), -Y, .007, s("bo", i, x, zz)) for x in (-.255, .255) for zz in (-.045, .045)]
        b.merge(q.xform(rot("y", -.05 * d), A([0, y, z])))
    for x in (-.255, .255): beam(b, (x, y + .036, 1.09), (x, y + .036, 1.46), .045, .024, SILVER, s("bt", x), up=Y, **SW)
    bar(b, e0 + [-.10, -.018, .04], e1 + [.10, -.018, .04], .026, s("cr"), SILVER, 9, .006, .1, 8); [lash(b, e + [0, -.004, .04] - unit(e1 - e0) * .035, e + [0, -.004, .04] + unit(e1 - e0) * .035, .056, .040, .0060, s("ls", i), ROPETAR, Y) for i, e in enumerate((e0, e1))]
    weather(b, .4, .6, .4, seed); [frock(b, p * [1.02, 1.02, 0] + [.10 * math.cos(i * 2.), .10 * math.sin(i * 2.), .05], (.22, .18, .16), i * 1.1, .2, s("fs", i), BASALT, .4) for i, p in enumerate(ft)]; tufts(b, s("g"), ((-.78, -.52), (.98, -.28), (.10, .82), (.30, .10)), .24, "grass_dry")
    leg = lambda p: [tuple(p + A([dx, dy, 0]) * .06) for dx in (-1, 1) for dy in (-1, 1)] + [(dx * .07, dy * .07, zk) for dx in (-1, 1) for dy in (-1, 1)]
    return res(b, [*[leg(p) for p in ft], box_hull(-.26, .26, -.22, .22, .30, .74), box_hull(-.44, .44, y - .04, y + .05, 1.08, 1.46)], pivot=GND, view=dict(SV, fill=.92, az=-112), close=dict(at=(0, y, 1.27), dist=1.35, az=-104, pitch=5), notes="Trail marker for bare, stormy ground where no post can be dug in: three silver-grey poles lashed at 2 m, held down by a stone in a rope sling. Two arrow boards on a cross pole (the pass one way, houses the other), each with an empty card for the walking time. No words.")

@lean(.8)
def lane_corner(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); w = .44; H = 1.06; ch = .10; P = ccw([(-w / 2, -w / 2), (w / 2 - ch, -w / 2), (w / 2, -w / 2 + ch), (w / 2, w / 2), (-w / 2, w / 2)])
    f = lambda k: A([((x + w / 2) * k - w / 2, (y - w / 2) * k + w / 2) for x, y in P])                                            # the two wall sides stay flush, the street sides taper
    stone(b, f(1.16), GROUND, .26, .40, LIME, s("s0"), .040, .022, .003, .004, 14., .010, 0., .010, True, .5, .5, .7, None, .014); stone(b, f(1.0), GROUND, H, H - .26 + .006, LIME, s("s1"), .045, .045, .030, .003, 14., .012, 0., .008, True, .2, .15, .6, None, .010)
    for i, (n, c) in enumerate((((0, -1, 0), A([-.045, -w / 2 - .0005, .70])), ((1, 0, 0), A([w / 2 + .0005, .045, .70])))):
        M = plane(c, n, 1.); e = unit(M[0]([(1, 0)])[0] - M[0]([(0, 0)])[0]); nn = A(n, float); fr = (c + nn * .004, np.stack([e, Z, nn], 1)); slab(b, rect(-.128, .128, -.105, .105), fr, .010, LEAD, s("pl", i), .003, grime=.5); q3 = c + nn * .004
        outline(b, rect(-.112, .112, -.089, .089), 0, s("ol", i), LEAD, .008, .004, n, tuple(q3)); blank or word(b, "14", tuple(q3), .125, s("w", i), BRASS, n, t=.007, w=.15); [dome_boss(b, q3 + e * x + Z * z, nn, .007, s("bo", i, x, z), BRASS) for x in (-.119, .119) for z in (-.096, .096)]
    weather(b, .7, .7, .5, seed); cobbles(b, s("cb"), ((.34, -.30, .07), (-.10, -.36, .06), (.36, .12, .08)), .5); tufts(b, s("g"), ((.30, -.10), (.10, -.32)), .16)
    return res(b, [[(x, y, z) for k, z in ((1.16, 0), (1.16, .27), (1.0, .27), (1.0, H)) for x, y in f(k)]], pivot="inner corner of the stone is the house corner: the faces x = -0.22 and y = +0.22 stand against the building; lane sides face -Y and +X (Unreal: +Y and +X)", view=dict(SV, fill=.88, az=-60, eye=1.35), close=dict(at=(.06, -.10, .70), dist=.98, az=-52, pitch=8), notes="Corner stone at the entrance of a lane, 1.06 m high: it guards the house corner against cart wheels and carries the lane number on both street sides, on lead plates set into the stone. " + ("Plates without figures." if blank else "Shows the number 14 twice."))

def _relief(X, Y):
    """Made-up coast in relief: ridge in the north, a river valley, a bay in the south, two islands. Heights in metres on the table."""
    r = np.hypot(X, Y); n1 = noise3(np.stack([X * 6 + 3, Y * 6 + 9, 0 * X], -1).reshape(-1, 3), 5).reshape(X.shape); n2 = noise3(np.stack([X * 17 + 1, Y * 17 + 4, 0 * X + 5], -1).reshape(-1, 3), 4).reshape(X.shape); coast = Y + .12 + .10 * np.sin(X * 7 + .6) + .06 * n1; land = sstep(-.012, .035, coast)
    h = .004 + .010 * land + land * (.055 * sstep(.05, .42, Y + .10 * n1) * (.55 + .7 * np.abs(n1 + .3 * n2)) + .007 * n2); riv = np.abs(X - .10 - .10 * np.sin(Y * 8 + .5)); h = h - land * .010 * np.exp(-(riv / .020) ** 2) - land * sstep(.05, .42, Y) * .024 * np.exp(-(riv / .070) ** 2)
    for x0, y0, q in ((-.22, -.31, .055), (.02, -.37, .034)): h = h + .016 * np.clip(1 - (np.hypot(X - x0, (Y - y0) * 1.4) / q) ** 2, 0, 1)
    return h * sstep(.478, .455, r) + .004 * sstep(.455, .478, r)
@lean(.8)
def relief_table(seed, disc=True, table=True):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zt = .84 if table else 0.; R = .52
    if table:
        octa(b, .40, -.10, .12, s("p0"), LIME, .015); lathe(b, [(0, .10), (.245, .10), (.250, .14), (.215, .22), (.205, .48), (.225, .64), (.300, .735), (.305, .760), (0, .760)], n=44, mat=LIME, seed=s("p1"), closed=False, wet=.1, moss=.15, grime=.6); lathe(b, [(0, .755), (R - .02, .755), (R + .035, .775), (R + .040, .800), (R + .040, .822), (R + .030, .836), (R + .004, .840), (R + .002, .826), (0, .826)], n=72, mat=LIME, seed=s("p2"), closed=False, grime=.55)
    if disc:
        n, m = 96, 34; th = np.arange(n) * 2 * np.pi / n; rr = np.r_[.004, np.linspace(0, .478, m)[1:]]; X_, Y_ = rr[:, None] * np.cos(th), rr[:, None] * np.sin(th); H = _relief(X_, Y_); V = np.stack([X_, Y_, H + zt + .010], -1); I = np.arange(m * n).reshape(m, n); J = np.roll(I, -1, 1); F = np.stack([I[:-1], I[1:], J[1:], J[:-1]], -1).reshape(-1, 4); C = np.zeros((m * n, 4)); C[:, 2] = np.clip(.85 - H.ravel() * 14, .1, .9); C[:, 3] = .5
        b.add(V.reshape(-1, 3), F, V.reshape(-1, 3)[F][..., :2] / TILE_M[BRASS], C, BRASS); lathe(b, [(.004, 0), (R, 0), (R, .016), (R - .006, .021), (.480, .021), (.4765, .0142)], (0, 0, zt - .006), n=96, mat=BRASS, seed=s("rm"), closed=False, grime=.55)
        for i in range(32): a = i * np.pi / 16; d = A([math.cos(a), math.sin(a), 0]); L = (.026, .012, .018, .012)[i % 4]; beam(b, d * .485 + Z * (zt + .0155), d * (.485 + L) + Z * (zt + .0155), .0045, .004, BRASS, s("tk", i), r=.0008, step=.05, amp=0.)
        M = lambda a: (lambda v: A([A([math.cos(a), math.sin(a), 0]) * (.500 + p[1]) + A([math.sin(a), -math.cos(a), 0]) * p[0] + Z * (zt + .0150) for p in A(v, float)]), Z)
        raised(b, M(np.pi / 2), [(-.022, -.012), (0, .014), (.022, -.012)], .006, .005, s("n"), STOVE, 0., 6, .001)                    # one dark mark at the ridge side
        raised(b, (lambda v: A([(p[0], p[1], zt + .010 + float(_relief(A([[p[0]]], float), A([[p[1]]], float))[0, 0])) for p in A(v, float)]), Z), [(.10 + .10 * math.sin(y * 8 + .5), y) for y in np.linspace(.36, -.10, 30)], .009, .0035, s("rv"), GREENGLZ, 0., 6, .001)
        lathe(b, [(0, 0), (.010, 0), (.0095, .010), (0, .016)], (.075, -.055, zt + .010 + float(_relief(A([[.075]]), A([[-.055]]))[0, 0]) - .003), n=16, mat=REDP, seed=s("yo"), closed=False)
        if table: [dome_boss(b, (R * .974 * math.cos(a), R * .974 * math.sin(a), zt + .014), Z, .009, s("sc", a), BRASS) for a in np.arange(4) * np.pi / 2 + .49]
    if table: weather(b, .5, .7, .35, seed); cobbles(b, s("cb"), ((.46, -.18, .08), (-.44, .20, .09), (-.30, -.40, .07))); tufts(b, s("g"), ((-.47, -.05), (.44, .16), (.10, -.46), (-.06, .46)), .20)
    hu = ([disc_hull(.40, 0, .12, 8), disc_hull(.27, .1, .76, 10), disc_hull(R + .04, .755, zt + .02, 16)] if table else [disc_hull(R, -.006, .05, 16)])
    pv = GND + "; the ridge side of the relief points to +Y" if table else "middle of the underside of the plate rim, lies on the table at 0.84 m (same yaw as the table)"
    return res(b, hu, pivot=pv, view=dict(SV, fill=.88 if table else .95, az=-112, eye=1.75, **({} if table else dict(target_z=.05))), close=dict(at=(0, -.05, zt + .02), dist=1.25, az=-104, pitch=34), notes=("Map to touch, for a viewpoint in wind and rain: a cast plate 1.04 m across with the coast in relief lies on a turned limestone table 0.84 m high. Nothing on it can fade or tear. The red stud means `you are here`. " if table and disc else "Limestone table of the relief map without its plate; `ORRA-2488_ReliefTable_Plate` lies on it at 0.84 m. " if table else "Cast relief plate of the map table alone, 1.04 m across. ") + ("The coast is made up, not Bellmouth: replace the plate when the map is final." if disc else ""))

@lean(.8)
def pile_cap(seed, blank=False):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); r = .150; Hp = 1.30
    lathe(b, [(0, -.30), (r, -.30), (r * 1.01, .3), (r * .98, .8), (r * .97, Hp), (0, Hp)], n=30, mat=TIMBER, seed=s("pi"), closed=False, along=True, wet=.5, moss=.15, rfn=lambda t, q: q * (1 + .018 * np.sin(5 * t) + .012 * np.sin(13 * t + 1)))
    w = .37; z0 = 1.12; q = PBuf(); hw = w / 2
    lathe(b, [(r + .002, z0 - .10), (r + .016, z0 - .10), (r + .018, z0 - .02), (hw * .96, z0 + .012), (hw * .96, z0 + .03), (r + .002, z0 + .03)], n=36, mat=GIRON, seed=s("sk"), grime=.5); block(b, (w, w, .245), (0, 0, z0 + .1475), mat=GIRON, seed=s("bx"), r=.014, step=.05, amp=.0008, grime=.45); block(b, (w + .050, w + .050, .030), (0, 0, z0 + .282), mat=GIRON, seed=s("lp"), r=.008, step=.06, amp=.0006, grime=.45); hip(b, (0, 0, z0 + .295), w + .020, .012, .050, .130, GIRON, s("hp")); lathe(b, [(0, 0), (.020, 0), (.016, .012), (.034, .036), (.030, .062), (0, .076)], (0, 0, z0 + .432), n=20, mat=GIRON, seed=s("bl"), closed=False)
    for i in range(4):
        a = i * np.pi / 2; n = (math.sin(a), -math.cos(a), 0); c = A(n) * (hw + .0004) + Z * (z0 + .1475); fr = (c + A(n) * .005, np.stack([np.cross(Z, A(n)), Z, A(n)], 1)); slab(b, rect(-.142, .142, -.098, .098), fr, .008, ENAM, s("en", i), .002, grime=.3); outline(b, rect(-.130, .130, -.086, .086), 0, s("ol", i), GLAZE, .007, .003, n, tuple(c + A(n) * .005))
        blank or word(b, "8", tuple(c + A(n) * .005), .135, s("w", i), GLAZE, n, w=.155, t=.004); e = np.cross(Z, A(n)); [dome_boss(b, c + A(n) * .004 + e * x + Z * z, n, .0065, s("sb", i, x, z), BRASS) for x in (-.136, .136) for z in (-.092, .092)]; bolt(b, A(n) * (r + .015) + Z * (z0 - .060), n, .010, s("bo", i))
    wrap(b, (0, 0, .62), Z, r + .011, .011, 5, .0225, s("rf"), ROPETAR); loop(b, (0, -r - .040, .845), .045, .010, X, IRON, s("rg"), 24, 8); block(b, (.085, .014, .10), (0, -r - .003, .860), mat=IRON, seed=s("rp"), r=.004, step=.04, amp=.0006, grime=.6); loop(b, (0, -r - .010, .885), .014, .0065, X, IRON, s("ey"), 16, 6)
    weather(b, .9, .5, .5, seed); return res(b, [disc_hull(r + .01, -.30, z0, 10), box_hull(-hw - .025, hw + .025, -hw - .025, hw + .025, z0, z0 + .30), [(x, y, z0 + .29) for x in (-hw, hw) for y in (-hw, hw)] + [(0, 0, z0 + .50)]], pivot="axis of the pile, deck or quay level z = 0; the pile reaches 0.30 m lower and joins the piles of the harbour batches (0.30 m thick)", view=dict(SV, fill=.92, az=-122), close=dict(at=(0, -.02, z0 + .17), dist=1.10, az=-116, pitch=8), notes="Berth number as a cast-iron cap on the head of a pile: it keeps rain out of the end grain and shows the number to all four sides, so skippers and people on the pier read it from anywhere. With mooring ring and a rope fender. " + ("Enamel plates without numbers." if blank else "Shows the number 8 on four sides."))

@lean(.8)
def ferry_slates(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, zb, zt = 1.12, .52, 1.62
    for e in (-1, 1): x = e * W / 2; foot(b, x, 0, .26, .12, s("ft", e), .30, .12, .4); flange_foot(b, x, 0, .118, .085, s("fl", e), GIRON, .07, .026, 4); rod(b, (x, 0, .15), (x, 0, zt + .10), .0225, GIRON, s("po", e), 18); lathe(b, [(0, 0), (.026, 0), (.030, .010), (.020, .022), (.030, .046), (.022, .066), (0, .074)], (x, 0, zt + .098), n=18, mat=GIRON, seed=s("bl", e), closed=False); rod(b, (x, .02, .95), (x, .52, .10), .011, GIRON, s("sy", e), 10); foot(b, x, .54, .18, .10, s("fb", e), .18, .10, .4)
    for z in (zb, zt): beam(b, (-W / 2, 0, z), (W / 2, 0, z), .034, .034, GIRON, s("fr", z), **SI)
    [rod(b, (x, 0, zb), (x, 0, zt), .0080, GIRON, s("vr", x), 10) for x in (-.255, .255)]; n = 5; h = (zt - zb - .05) / n; g = np.random.default_rng(seed)
    for i in range(n):                                                                               # five real roof slates, each on two copper wires and two bent hooks
        z = zt - .040 - h * (i + .5); wd, hh = .92 + g.uniform(-.02, .02), h - .034; k = g.uniform(-.006, .006, 8); P = [(-wd / 2 + .012, -hh / 2), (-.1, -hh / 2 + k[0]), (.16, -hh / 2 + k[1]), (wd / 2 - .014, -hh / 2 + k[2]), (wd / 2, -hh / 2 + .02), (wd / 2 + k[3], hh / 2 - .016), (wd / 2 - .018, hh / 2), (.05, hh / 2 + k[4]), (-wd / 2 + .010, hh / 2 + k[5]), (-wd / 2 + k[6], .02)]; q = PBuf(); slab(q, P, FRONT(-.018), .009, SLATER, s("sl", i), .002, grime=.35)
        for x in (-.255, .255):
            for d in (-1, 1): tube(q, [(x + d * .012, -.0215, d * .3 * hh), (x, -.0215, d * .3 * hh + d * .012), (x, .010, d * .3 * hh + d * .014), (x - d * .014, .012, d * .3 * hh)], .0022, KCOP, 5, s("wr", i, x, d))
        raised(q, plane((0, -.0184, 0)), [(-wd / 2 + .17, -hh / 2 + .030), (wd / 2 - .05, -hh / 2 + .030 + .002)], .0045, .0010, s("ln", i), WAX, 0., 5, .0002); pict(q, ("ferry", "house", "wave", "bell", "leaf")[i], (-wd / 2 + .095, -.0184, .004), .100, s("pc", i), WAX, w=.070, t=.0016); b.merge(q.xform(rot("y", g.uniform(-.010, .010)), A([0, 0, z])))
    t = np.linspace(0, np.pi, 25); tube(b, np.stack([.30 * np.cos(t), 0 * t, zt + .015 + .27 * np.sin(t)], 1), .011, GIRON, 9, s("ab")); pict(b, "ferry", (0, .007, zt + .130), .215, s("fp"), GIRON, w=.075, t=.014)
    rod(b, (-.11, 0, zt), (-.11, 0, zt + .060), .006, GIRON, s("r1"), 8); rod(b, (.11, 0, zt), (.11, 0, zt + .060), .006, GIRON, s("r2"), 8); beam(b, (-W / 2 + .03, -.035, zb - .026), (W / 2 - .03, -.035, zb - .026), .080, .010, GIRON, s("tr"), **SI); [block(b, (.045, .012, .012), (x, -.045, zb - .015), rot("z", x * 3), WAX, s("ck", x), r=.004, step=.02, amp=.0004) for x in (.28, .36)]
    weather(b, .5, .5, .4, seed); return res(b, [box_hull(-W / 2 - .04, W / 2 + .04, -.05, .05, 0, zt + .05), box_hull(-.32, .32, -.02, .02, zt, zt + .30), *[[(e * W / 2 + d, y, z) for d in (-.05, .05) for y, z in ((0, 0), (0, .95), (.62, 0), (.62, .10))] for e in (-1, 1)]], pivot=GND, view=dict(SV, fill=.90, az=-114), close=dict(at=(-.18, -.02, 1.28), dist=1.10, az=-104, pitch=4), notes="Ferry board for an open landing stage: five roof slates wired with copper into an iron frame with stays. Chalk writing (or a decal) goes on the free part of each slate; rain washes it off and nothing swells or rots. A picture at the left of each line, a ferry of bent bar above. No words, no times.")
