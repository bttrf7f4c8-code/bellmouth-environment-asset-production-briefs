"""ORRA-0531 to 0534 and 1031 to 1034: trusses, roof lanterns, chimneys and vents, narrow and wide."""
from nw_base import *
from nw_roofs import NT, bracket
from nw_rain import turned_prof

# ---------------------------------------------------------------- 0531 king-post truss, 5 m
KS, KH = 5., 2.5
def king_truss(seed):
    """Light truss for close spacing: tie beam, two principals, flared king post, two struts."""
    ctx = Ctx(seed); b = ctx.b; low = .29; top = lambda y: y * T38 - low; m = lambda y, s: y if s == 0 else KS - y; tb(b, FL, -.065, .065, .28, KS - .28, .0, .19, TIMBER, key_seed(seed, "tie"), "v", checks=3, step=.4, fix=(KH, .75, KS - .75), wear=.006, r=.011); f = frame((-.065, 0, 0), (-1, 0, 0))
    for s in (0, 1): p = np.array([(.05, .0), (.30, .0), (.30, .186), (.27, .186), (.05, .015)]) * ((-1, 1) if s == 0 else (1, 1)) + ((0, 0) if s == 0 else (-KS, 0)); prism(b, ccw(p), f, .13, TIMBER, key_seed(seed, "te", s), grime=.6); hew(b, (.28, .34, .13), (0, m(.22, s), -.066), I3, LIME, key_seed(seed, "pad", s), r=.015, chips=.012, amp=.004)
    zk = top(KH) - .02
    for s in (0, 1):
        g = lambda y, dn: np.array([0, m(y, s), top(y) - dn / C38]); ts(b, g(.50, .075), g(KH - .075, .075), .12, .15, TIMBER, key_seed(seed, "pr", s), step=.4, checks=2, fix=(.12, 1.3), r=.010, wear=.005); a, c = np.array([0, m(KH - .11, s), .33]), g(1.34, .145); ts(b, a, c, .10, .10, TIMBER, key_seed(seed, "st", s), step=.4, checks=1)
        for sx in (-1, 1): q0, q1 = np.array([sx * .069, m(.66, s), top(.66) + .004]), np.array([sx * .069, m(.80, s), .010]); sweep(b, [q0, (q0 + q1) / 2, q1], .006, .045, (1, 0, 0), IRON, 5, .8); [bolt(b, q + (sx * .003, 0, 0), (sx, 0, 0), .010, 5) for q in (q0 * .8 + q1 * .2, q0 * .25 + q1 * .75)]
    prof = [(-.055, .30), (-.115, .36), (-.115, .42), (-.055, .56), (-.055, zk - .46), (-.105, zk - .36), (-.105, zk - .20), (-.030, zk - .02), (.030, zk - .02), (.105, zk - .20), (.105, zk - .36), (.055, zk - .46), (.055, .56), (.115, .42), (.115, .36), (.055, .30), (.055, .19), (-.055, .19)]; bracket(b, (np.array([-.064, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), [(-KH - u, z) for u, z in prof], .128, key_seed(seed, "king"))      # king post with a flared head and foot
    lathe(b, [(0, 0), (.022, .004), (.040, .030), (.044, .055), (.030, .085), (.046, .110), (.052, .13), (.052, .15)], (0, KH, -.150), n=12, mat=TIMBER, seed=5, grime=.5)                                             # turned drop under the tie
    for sx in (-1, 1): fx = frame((sx * .066, 0, 0), (sx, 0, 0)); u = KH * sx; flat(b, fx, rect(u - .022, u + .022, -.010, .50), .006, .006, IRON, 3); [bolt(b, (sx * .072, KH, z_), (sx, 0, 0), .011, 4) for z_ in (.33, .46, .10)]
    bx(b, FL, -.072, .072, KH - .022, KH + .022, -.010, -.003, IRON, 6, "u", r=.002, grime=.8); [bolt(b, (sx * .062, KH, zk - .16), (sx, 0, 0), .013, 4) for sx in (-1, 1)]
    ctx.hbox(-.065, .065, .05, KS - .05, 0, .19); ctx.hbox(-.055, .055, KH - .06, KH + .06, .19, zk - .1)
    for s in (0, 1): ctx.hulls.append([(x, m(y, s), top(y) - dn / C38) for x in (-.06, .06) for y in (.50, KH) for dn in (0, .15)])
    return done(ctx, module=None, pivot="middle of the truss at the front wall face, z = 0 wall head", connections=[("bay_line", (0, 0, 0), (0, 0, -1)), ("purlin_front", (0, 1.34, top(1.34)), (0, 0, 1)), ("purlin_back", (0, KS - 1.34, top(1.34)), (0, 0, 1)), ("ridge", (0, KH, zk), (0, 0, 1))], view=dict(az=-20, eye=1.7, ground_z=-1.4), close=dict(at=(0, KH, .9), az=-20, pitch=4, dist=2.3),
        notes="Light king-post truss for a building 5 m deep under a 38 degree roof. Meant for close spacing, one every 1.2 to 1.5 m, so the purlins can stay thin. Its top lies 0.29 m (measured upright) below the roof boarding of ORRA-0021; turned drop under the tie beam as ornament. Clear height under the tie beam = wall head.")

# ---------------------------------------------------------------- 1031 iron-rod truss, 12 m
RS, RH, RTT = 12., 6., tand(26)
def rod_truss(seed):
    """Two trussed rafters held together by an iron tie: no timber crosses the hall."""
    ctx = Ctx(seed); b = ctx.b; low = .34; cs = math.cos(math.radians(26)); top = lambda y: y * RTT - low; m = lambda y, s: y if s == 0 else RS - y; N = np.array([0, -math.sin(math.radians(26)), cs]); h_ = .30; tiez = .52; foot = []
    for s in (0, 1):
        g = lambda y, dn: np.array([0, m(y, s), top(y) - dn / cs]); ts(b, g(.36, h_ / 2), g(RH - .02, h_ / 2), .18, h_, TIMBER, key_seed(seed, "pr", s), step=.5, checks=3, fix=(.3, 3.2, 6.1), r=.014, wear=.006); y0 = 3.05; n = N * (1, 1 if s == 0 else -1, 1); a = g(y0, h_); c = a - n * 1.02; foot.append(c)
        prof = turned_prof([(.036, 0), (.036, .06), (.052, .09), (.036, .13)]) + [(.044, .30), (.050, .50), (.044, .70)] + turned_prof([(.036, .86), (.052, .90), (.036, .93), (.060, .96), (.060, 1.02)]); lathe(b, prof, c, n, 14, IRON, 5 + s, grime=.6)                                            # cast strut under the middle of the rafter
        flat(b, (a, np.stack([(1., 0, 0), np.cross(-n, (1., 0, 0)), -n], 1)), rect(-.085, .085, -.14, .14), .012, .014, IRON, 6); lathe(b, [(0, -.035), (.060, -.035), (.075, -.02), (.075, .02), (.060, .035), (0, .035)], c, (1, 0, 0), 16, IRON, 7)
        heel, head = g(.62, h_ * .62), g(RH - .34, h_ * .62)
        for sx in (-1, 1):
            q = np.array([sx * .098, 0, 0]); [rod(b, p + q, c + (sx * .048, 0, 0), .016, IRON, 8, 8) for p in (heel, head)]; [lathe(b, [(0, 0), (.050, 0), (.050, .010), (.024, .012), (.024, .026), (0, .028)], p + (sx * .089, 0, 0), (sx, 0, 0), 12, IRON, 9) for p in (heel, head)]
        for t in (.45,):                                     # turnbuckle on the lower rod
            for sx in (-1, 1): p = heel + (c - heel) * t + (sx * (.098 - .050 * t), 0, 0); d = unit(c - heel); [sweep(b, [p - d * .10 + e, p - d * .07 + e * 1.4, p + d * .07 + e * 1.4, p + d * .10 + e], .018, .008, np.cross(d, unit(e)), IRON, 9, .7) for e in (np.array([0, -d[2], d[1]]) * .018, np.array([0, d[2], -d[1]]) * .018)]
        sh = [(m(.10, s), -.0), (m(.86, s), -.0), (m(.86, s), top(.86) - h_ / cs + .02), (m(.36, s), top(.36) - h_ / cs * .5), (m(.10, s), .10)]; hew(b, (.42, .60, .20), (0, m(.40, s), -.101), I3, LIME, key_seed(seed, "pad", s), r=.02, chips=.016, amp=.004)
        zt_ = lambda y: top(y) - h_ / cs; bx(b, FL, -.12, .12, *sorted((m(.12, s), m(.70, s))), .0, .016, IRON, 10, r=.003, grime=.7)
        for sx in (-1, 1): flat(b, frame((sx * .092, 0, 0), (sx, 0, 0)), np.array([(m(.16, s) * sx, .014), (m(.74, s) * sx, .014), (m(.90, s) * sx, top(.90) - .05), (m(.42, s) * sx, top(.42) - .02)]), .004, .012, IRON, 11); [bolt(b, (sx * xb, m(y, s), z), (sx, 0, 0), .014, 4) for y, z, xb in ((.42, .06, .0865), (.28, .11, .0865), (.74, top(.74) - .13, .096))]      # cast shoe
        hew(b, (.17, .30, .16), (0, m(.36, s), .085), I3, TIMBER, key_seed(seed, "hb", s), r=.012, amp=.002, chips=.004)
    for sx in (-1, 1): rod(b, foot[0] + (sx * .030, 0, 0), foot[1] + (sx * .030, 0, 0), .016, IRON, 12, 8)
    zm = (foot[0][2] + foot[1][2]) / 2; sweep(b, [(0, RH - .16, zm), (0, RH - .13, zm + .020), (0, RH + .13, zm + .020), (0, RH + .16, zm)], .10, .010, (1, 0, 0), IRON, 13, .7); sweep(b, [(0, RH - .16, zm), (0, RH - .13, zm - .020), (0, RH + .13, zm - .020), (0, RH + .16, zm)], .10, .010, (1, 0, 0), IRON, 14, .7)
    zr = top(RH); rod(b, (0, RH, zm + .02), (0, RH, zr - .52), .012, IRON, 15, 7); bracket(b, (np.array([-.092, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), [(-RH - u, zr + z) for u, z in ((-.30, -.02 - .30 * RTT), (-.30, -.34 - .30 * RTT), (-.10, -.52), (.10, -.52), (.30, -.34 - .30 * RTT), (.30, -.02 - .30 * RTT), (0, .0))], .012, 16, IRON); bracket(b, (np.array([.104, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), [(-RH - u, zr + z) for u, z in ((-.30, -.02 - .30 * RTT), (-.30, -.34 - .30 * RTT), (-.10, -.52), (.10, -.52), (.30, -.34 - .30 * RTT), (.30, -.02 - .30 * RTT), (0, .0))], .012, 17, IRON)
    [bolt(b, (sx * .104, RH + u, zr - .20 - abs(u) * RTT), (sx, 0, 0), .015, 4) for sx in (-1, 1) for u in (-.22, -.09, .09, .22)]
    for s in (0, 1): ctx.hulls.append([(x, m(y, s), top(y) - dn / cs) for x in (-.09, .09) for y in (.30, RH) for dn in (0, h_)]); ctx.hulls.append([(x, m(y, s), z) for x in (-.07, .07) for y, z in ((3.05, top(3.05) - .3), (3.2, top(3.2) - .3), (m(foot[s][1], s) - .07, foot[s][2]), (m(foot[s][1], s) + .07, foot[s][2]))])
    ctx.hulls.append([(x, y, zm + d) for x in (-.05, .05) for y in (foot[0][1], foot[1][1]) for d in (-.025, .025)]); return done(ctx, module=None, pivot="middle of the truss at the front wall face, z = 0 wall head", connections=[("bay_line", (0, 0, 0), (0, 0, -1)), ("purlin_front", (0, 3.05, top(3.05)), (0, 0, 1)), ("purlin_back", (0, RS - 3.05, top(3.05)), (0, 0, 1)), ("ridge", (0, RH, zr), (0, 0, 1))], view=dict(az=-22, eye=1.7, ground_z=-2.4), close=dict(at=(0, 3.1, .8), az=-24, pitch=4, dist=3.4),
        notes="Truss for halls 12 m deep under a 26 degree roof: two timber rafters, each stiffened by a cast strut and iron rods, joined by a double iron tie high above the floor. For wide spacing, 4 to 6 m. The tie hangs 0.27 m above the wall head, so the hall stays open to the roof. Purlins sit on the struts and at the ridge.".replace("0.27", f"{zm:.2f}"))

# ---------------------------------------------------------------- 0532 small six-sided lantern
def hex_lantern(seed):
    ctx = Ctx(seed); b = ctx.b; A = .46; n = 6; h0, h1 = .30, .98; W = A * math.tan(math.pi / 6); an = [math.pi / 6 + k * math.pi / 3 for k in range(6)]; F6 = [frame((A * math.cos(a), A * math.sin(a), 0), (math.cos(a), math.sin(a), 0)) for a in an]; vt = [np.array([A / math.cos(math.pi / 6) * math.cos(k * math.pi / 3), A / math.cos(math.pi / 6) * math.sin(k * math.pi / 3), 0]) for k in range(6)]
    for k, f in enumerate(F6):
        tb(b, f, -W + .012, W - .012, .010, h0 - .035, -.060, -.004, TIMBER, key_seed(seed, "k", k), checks=0, step=.4); drape(b, f, -W - .002, W + .002, .06, .185, .004, LEAD, key_seed(seed, "up", k), nu=5, nv=3, amp=.003); g = (f[0] + (0, 0, .085), f[1] @ rot("x", math.radians(-78))); q = Buf(); drape(q, g, -W - .10, W + .10, -.17, .0, .002 + .001 * (k % 2), LEAD, key_seed(seed, "ap", k), nu=6, nv=3, amp=.004); b.merge(q)
        prism(b, ccw([(-W - .035, .045), (W + .035, .045), (W - .035, -.075), (-W + .035, -.075)]), (f[0] + (0, 0, h0), np.stack([f[1][:, 0], f[1][:, 2], np.array([0, 0, 1.])], 1)) if np.linalg.det(np.stack([f[1][:, 0], f[1][:, 2], np.array([0, 0, 1.])], 1)) > 0 else (f[0] + (0, 0, h0), np.stack([-f[1][:, 0], f[1][:, 2], np.array([0, 0, 1.])], 1)), .036, TIMBER, key_seed(seed, "s", k), grime=.55)
        tb(b, f, -W + .016, W - .016, h1 - .075, h1, -.058, -.003, P_BLUE, key_seed(seed, "h", k), checks=0, step=.4, r=.004); tb(b, f, -W + .030, W - .030, h0, h0 + .040, -.050, -.010, P_BLUE, key_seed(seed, "b", k), checks=0, step=.4, r=.004); gl(b, f, rect(-W + .030, W - .030, h0 + .03, h1 - .07), -.030, key_seed(seed, "g", k)); bx(b, f, -.008, .008, h0 + .04, h1 - .075, -.042, -.018, IRON, 3, "v", r=0); bx(b, f, -W + .03, W - .03, .66, .676, -.042, -.018, IRON, 3, r=0)
    for k, p in enumerate(vt): d = unit(p); R = np.stack([np.cross(d, (0, 0, 1.)), d, (0, 0, 1.)], 1); q = p - d * .030; tb(b, (q, np.stack([R[:, 0], R[:, 1], R[:, 2]], 1)), -.028, .028, -.028, .026, h0 - .002, h1 - .002, P_BLUE, key_seed(seed, "p", k), "w", checks=0, step=.4, r=.006)
    e = .07; t = math.tan(math.radians(48)); Ae = A + e; We = Ae * math.tan(math.pi / 6); zt = h1 + .005 + Ae * t; apex = np.array([0, 0, zt]); sl = Ae * math.hypot(1, t)
    for k, a in enumerate(an):                              # steep glass roof with lead rolls on the hips
        o = np.array([Ae * math.cos(a), Ae * math.sin(a), h1 + .005]); u = np.array([-math.sin(a), math.cos(a), 0]); v = unit(apex - o); fr = (o, np.stack([u, v, np.cross(u, v)], 1)); gl(b, fr, [(-We, 0), (We, 0), (.0, sl)], .004, key_seed(seed, "rg", k)); tb(b, fr, -We + .01, We - .01, -.014, .030, -.030, .002, P_BLUE, key_seed(seed, "ev", k), checks=0, r=.004, step=.4); tb(b, fr, -.012, .012, .030, sl - .12, -.022, .012, P_BLUE, key_seed(seed, "br", k), "v", checks=0, r=.003, step=.5)
        prism(b, ccw([(-We + .02, .0), (We - .02, .0), (W - .01, -.075), (-W + .01, -.075)]), (np.array([o[0], o[1], h1 - .001 - .0004 * k]), np.stack([u, np.array([math.cos(a), math.sin(a), 0]), np.cross(u, (math.cos(a), math.sin(a), 0))], 1)), .012, P_BLUE, 5) if np.cross(u, (math.cos(a), math.sin(a), 0))[2] > 0 else prism(b, ccw([(-We + .02, .0), (We - .02, .0), (W - .01, -.075), (-W + .01, -.075)]), (np.array([o[0], o[1], h1 - .001 - .0004 * k]), np.stack([-u, np.array([math.cos(a), math.sin(a), 0]), np.array([0, 0, 1.])], 1)), .012, P_BLUE, 5)
        c = np.array([Ae / math.cos(math.pi / 6) * math.cos(k * math.pi / 3), Ae / math.cos(math.pi / 6) * math.sin(k * math.pi / 3), h1 + .005]); roll_cap(b, c + (0, 0, .018), apex + (0, 0, .018), t * .62, LEAD, key_seed(seed, "hr", k), rad=.016, wing=.032, ln=.9); ts(b, c * (.96, .96, 1) + (0, 0, -.01), apex + (0, 0, -.045), .036, .036, P_BLUE, key_seed(seed, "hb", k), checks=0, r=.003, step=.6)
    lathe(b, [(.095, -.115), (.070, -.055), (.040, .0), (.030, .03), (.046, .045), (.050, .065), (.034, .085), (.020, .10), (.016, .20), (.034, .225), (.044, .26), (.034, .295), (.010, .32), (.007, .42), (0, .43)], apex + (0, 0, .02), n=14, mat=LEAD, seed=5, grime=.4)
    ctx.hulls.append([(*p[:2], z) for p in vt for z in (0, h1)]); ctx.hulls.append([(*(p[:2] * (Ae / A)), h1) for p in vt] + [tuple(apex)]); return done(ctx, module=None, pivot="centre of the kerb on the roof surface", connections=[("roof", (0, 0, 0), (0, 0, -1))], view=dict(az=-60, eye=2.0), close=dict(at=(.3, -.3, .85), az=-55, pitch=14, dist=1.5),
        notes="Six-sided lantern, 0.92 m across the flats, for stair heads and small rooms: a post at every corner, steep glass roof, 2.0 m high with the spike. Needs a round or six-sided opening of about 0.8 m in a flat roof; all lights are fixed. Glass: opaque dark material with Nanite on; see-through version (Nanite off, 2 automatic LODs) only if the room below is open to the player.")

# ---------------------------------------------------------------- 1032 long monitor lantern
MX, MY, MK, MH = 1.20, 2.20, .36, 1.12                      # half sizes, kerb, head of the lights
def monitor(seed):
    ctx = Ctx(seed); b = ctx.b; sides = [(frame((0, -MY, 0), (0, -1, 0)), MX, 2), (frame((MX, 0, 0), (1, 0, 0)), MY, 3), (frame((0, MY, 0), (0, 1, 0)), MX, 2), (frame((-MX, 0, 0), (-1, 0, 0)), MY, 3)]; PL = P_SAGE
    for k, (f, h, n) in enumerate(sides):
        c = .0 if k % 2 else .10; tb(b, f, -h + c, h - c, .012, MK - .05, -.10, -.002, TIMBER, key_seed(seed, "k", k), checks=2, step=.6, moss=.1); tb(b, f, -h - .06 * (1 - k % 2), h + .06 * (1 - k % 2), MK - .055, MK, -.13, .055 + .0008 * k, TIMBER, key_seed(seed, "s", k), checks=1, step=.5, r=.010); tb(b, f, -h + c, h - c, MH - .13, MH, -.10, -.001 * k, PL, key_seed(seed, "h", k), checks=0, step=.6)
        drape(b, f, -h, h, .10, .23, .004, LEAD, key_seed(seed, "up", k), nu=int(h * 9), nv=3, amp=.003); g = (f[0] + (0, 0, .12), f[1] @ rot("x", math.radians(-78))); drape(b, g, -h - (.20 if k % 2 == 0 else .0), h + (.20 if k % 2 == 0 else 0), -.21, .0, .003, LEAD, key_seed(seed, "ap", k), nu=int(h * 9), nv=4, amp=.006)
        for i in range(n + 1): u = -h + .05 + (2 * h - .10) * i / n; (tb(b, f, u - .05, u + .05, MK - .004, MH - .125, -.095, .0005 * k, PL, key_seed(seed, "p", k, i), "v", checks=0, step=.5) if not (i in (0, n) and k % 2) else None)      # posts 1.1 to 1.4 m apart
        for i in range(n):
            a, c_ = -h + .100 + (2 * h - .10) * i / n, -h + (2 * h - .10) * (i + 1) / n; gl(b, f, rect(a - .005, c_ + .005, MK - .005, MH - .125), -.045, key_seed(seed, "g", k, i)); [tb(b, f, a, c_, z, z + .020, -.043, -.015, PL, key_seed(seed, "pt", k, i, z), checks=0, r=.004) for z in (MK, MH - .150)]; [bx(b, f, a + (c_ - a) * j / 3 - .010, a + (c_ - a) * j / 3 + .010, MK, MH - .13, -.062, -.028, IRON, 3, "v", r=0) for j in (1, 2)]; bx(b, f, a, c_, (MK + MH - .13) / 2 - .009, (MK + MH - .13) / 2 + .009, -.060, -.030, IRON, 3, r=0)
    t = tand(20); ov, og = .24, .30; z0 = MH + .012; L_ = 2 * MY + 2 * og; W = MX + ov
    for s in (0, 1):                                       # low sheet-metal gable roof with a vent ridge
        pl = Plane((-W, -MY - og, z0 - ov * t), (0, 1), (1, 0), t) if s == 0 else Plane((W, MY + og, z0 - ov * t), (0, -1), (-1, 0), t); pl = pl if pl.R[2, 2] > 0 else Plane((-W, MY + og, z0 - ov * t), (0, -1), (1, 0), t) if s == 0 else Plane((W, -MY - og, z0 - ov * t), (0, 1), (-1, 0), t)
        fr = cov(pl); cl = (W - .16) / pl.c; boards(b, fr, 0, L_, 0, cl, -.050, -.006, "v", key_seed(seed, "bd", s), .16, .24, cheap=True); seam_sheet(b, fr, 0, L_, cl, 10, key_seed(seed, "sh", s), joints=False, h=.034); tb(b, fr, -.002, L_ + .002, -.012, .014, -DECK - .030, .003, TIMBER, key_seed(seed, "fa", s), checks=0, step=.8); slab_hull(ctx, pl, rect(0, L_, 0, cl + .15)); drape(b, fr, 0, L_, cl - .10, cl + .02, .034, LEAD, key_seed(seed, "rl", s), nu=25, nv=3, amp=.003)
        for y in np.linspace(-MY + .2, MY - .2, 9): P = pl.O; ts(b, (-W + .03 if s == 0 else W - .03, y, z0 - ov * t - .015), (-MX if s == 0 else MX, y, z0 - .015 + .0), .045, .07, TIMBER, key_seed(seed, "tl", s, y), checks=0, step=.4)
    zr = z0 + MX * t
    for g in (-1, 1):                                       # gables: boarded triangle, verge boards
        f = frame((0, g * MY, 0), (0, g, 0)); strip_boards(b, f, [(-MX, MH - .01), (MX, MH - .01), (MX, z0 + .02), (0, zr + .04), (-MX, z0 + .02)], key_seed(seed, "gb", g), .13, .19, -.05, -.004, grime=.5)
        for s in (-1, 1): ts(b, (s * (W + .01), g * (MY + og + .010), z0 - ov * t + .020), (s * .10, g * (MY + og + .010), zr - .10 * t + .030), .026, .15, TIMBER, key_seed(seed, "vb", g, s), step=.6, checks=0)
        tb(b, FL, *sorted((-.16, .16)), *sorted((g * (MY + og - .10), g * (MY + og - .13))), zr - .04, zr + .23, TIMBER, key_seed(seed, "ve", g), checks=0)
    for s in (-1, 1): f = frame((s * .15, 0, 0), (s, 0, 0)); tb(b, f, -MY - og + .13, MY + og - .13, zr - .02, zr + .05, -.028, .0, TIMBER, key_seed(seed, "v0", s), checks=0, step=.8); [box(b, (L_ - .28, .060, .009), f[0] + f[1] @ np.array([0, z, -.014]), f[1] @ rot("x", math.radians(46)), TIMBER, key_seed(seed, "vl", s, z), r=.002, grime=.6) for z in (zr + .085, zr + .130, zr + .175)]; [tb(b, f, y - .025, y + .025, zr + .05, zr + .21, -.030, .004, TIMBER, key_seed(seed, "vp", s, y), "v", checks=0) for y in np.linspace(-MY - og + .16, MY + og - .16, 5)]
    roll_cap(b, (0, -MY - og, zr + .275), (0, MY + og, zr + .275), t, LEAD, key_seed(seed, "rc"), rad=.036, wing=.23, ln=1.2)
    for y in (-.75, .75): tb(b, FL, -MX + .09, MX - .09, y - .04, y + .04, MH - .16, MH - .04, TIMBER, key_seed(seed, "tie", y), checks=1)
    ctx.hbox(-MX, MX, -MY, MY, 0, MH); ctx.hbox(-.2, .2, -MY - og, MY + og, zr - .02, zr + .3); return done(ctx, module=None, pivot="centre of the kerb on the roof surface", connections=[("roof", (0, 0, 0), (0, 0, -1))], view=dict(az=-52, eye=2.8), close=dict(at=(1.1, -1.6, .85), az=-50, pitch=10, dist=2.4),
        notes="Long lantern 2.4 x 4.4 m for halls: tall lights on all four sides under a low sheet-metal roof with a louvred ridge. Posts 1.1 to 1.4 m apart. Opening in the roof below: 2.2 x 4.2 m. All lights are fixed. Glass: opaque dark material with Nanite on; see-through version (Nanite off, 2 automatic LODs) only if the hall below is open to the player.")

# ---------------------------------------------------------------- 0533 slim brick chimney for the steep roof
def brick_course(b, X, Y, z, seed, odd, h=.066, proud=0., d=.102, mat=BRICKFACE, moss=0., grime=.5):
    """One bonded course round a rectangular stack, half sizes X, Y."""
    X, Y = X + proud, Y + proud; r = np.random.default_rng(seed)
    for f, H_, own in ((frame((0, -Y, 0), (0, -1, 0)), X, odd), (frame((X, 0, 0), (1, 0, 0)), Y, not odd), (frame((0, Y, 0), (0, 1, 0)), X, odd), (frame((-X, 0, 0), (-1, 0, 0)), Y, not odd)):
        e = H_ if own else H_ - d; n = max(1, int(round(2 * e / .225))); w = 2 * e / n
        for k in range(n): bx(b, f, -e + w * k + .005, -e + w * (k + 1) - .005, z + .004, z + h, -d + .002, r.uniform(-.002, .003), mat, key_seed(seed, k, H_, float(f[1][0, 2])), r=.005, jit=.0012, moss=moss, grime=grime * r.uniform(.6, 1.4))
def flash52(b, X, Y, seed, T_, n):
    """Stepped lead on both slopes of a ridge, apron above and below."""
    zs = lambda y: -abs(y) * T_ + .060; e = np.linspace(-Y - .02, Y + .02, n + 1)
    for sx in (-1, 1):
        f = frame((sx * (X + .004), 0, 0), (sx, 0, 0))
        for k in range(n): ya, yb = e[k], e[k + 1] + .010; lo, hi = min(zs(ya), zs(yb)) - .07, max(zs(ya), zs(yb)) + .075; u = sorted((ya * sx, yb * sx)); drape(b, f, u[0], u[1], lo, hi, .008 + .004 * (k % 2), LEAD, key_seed(seed, "fl", sx, k), nu=3, nv=4, amp=.004)
        for sy in (-1, 1): c_ = 1 / math.hypot(1, T_); s = np.array([0, -sy * c_, T_ * c_]); u = np.array([1., 0, 0]) * (1 if sy < 0 else -1); g = (np.array([0, 0, .070]), np.stack([u, s, np.cross(u, s)], 1)); g = g if g[1][2, 2] > 0 else (g[0], np.stack([-u, s, np.cross(-u, s)], 1)); a, c = sorted((g[1][0, 0] * sx * X, g[1][0, 0] * sx * (X + .11))); drape(b, g, a, c, -(Y + .03) / c_, .0, .006, LEAD, key_seed(seed, "sd", sx, sy), nu=3, nv=6, amp=.005)
    for sy in (-1, 1): f = frame((0, sy * (Y + .004), 0), (0, sy, 0)); drape(b, f, -X - .02, X + .02, zs(Y) - .06, zs(Y) + .12, .009, LEAD, key_seed(seed, "fa", sy), nu=7, nv=4, amp=.005); a = math.atan(T_); g = (np.array([0, sy * Y, zs(Y) + .012]), f[1] @ rot("x", -(math.pi / 2 - a))); drape(b, g, -X - .11, X + .11, -.22, .02, .007, LEAD, key_seed(seed, "ap", sy), nu=9, nv=4, amp=.007)
def pot_louvred(b, p, seed):
    lathe(b, [(.120, 0), (.120, .05), (.100, .07), (.094, .16), (.094, .50), (.108, .515), (.114, .54), (.108, .565), (.080, .565), (.074, .44)], p, n=16, mat=CLAY, seed=seed, grime=.8); lathe(b, [(.078, 0), (0, 0)], np.asarray(p) + (0, 0, .46), n=16, mat=GRIT, seed=2, grime=1.)
    for j, z in enumerate((.20, .29, .38)):
        for k in range(5): a = 2 * math.pi * (k + .5 * (j % 2)) / 5 + .3; d = np.array([math.cos(a), math.sin(a), 0]); R = np.stack([np.cross((0, 0, 1.), d), (0, 0, 1.), d], 1); box(b, (.062, .010, .050), np.asarray(p) + d * .104 + (0, 0, z + .030), R @ rot("x", math.radians(-32)), CLAY, key_seed(seed, j, k), r=.002, grime=.6); prism(b, rect(-.024, .024, .0, .036), (np.asarray(p) + d * .0965 + (0, 0, z), R), .002, GRIT, 3, grime=1., back=False)
def slim_chimney(seed):
    ctx = Ctx(seed); b = ctx.b; X = Y = .235; z0, z1 = -.66, 1.42; bx(b, FL, -X + .03, X - .03, -Y + .03, Y - .03, z0, z1, GRIT, 3, "w", r=0, grime=.9); bx(b, FL, -X + .007, X - .007, -Y + .007, Y - .007, z0 + .004, z1 - .01, PLASTER, 4, "w", r=0, grime=.75); c = .072; n = int(round((z1 - z0) / c)); c = (z1 - z0) / n
    for k in range(n): brick_course(b, X, Y, z0 + c * k, key_seed(seed, k), k % 2 == 0, c - .006, .016 if 11 <= k < 13 else 0., moss=.2 * (k < 11), grime=.4 + .03 * max(0, k - 12))
    z = z1
    for k, p in enumerate((.022, .046, .070, .070, .040)): brick_course(b, X, Y, z, key_seed(seed, "top", k), k % 2 == 0, c - .006, p, grime=.8); bx(b, FL, -X - p + .02, X + p - .02, -Y - p + .02, Y + p - .02, z, z + c - .008, GRIT, 5, r=0, grime=.9); z += c
    hew(b, (2 * X + .10, 2 * Y + .10, .055), (0, 0, z + .026), I3, LIME, key_seed(seed, "cap"), r=.016, amp=.004, chips=.012, grime=.75, moss=.2); lathe(b, [(.20, 0), (.165, .035), (.13, .05)], (0, 0, z + .050), n=12, mat=PLASTER, seed=4, grime=.8); pot_louvred(b, (0, 0, z + .055), 6); flash52(b, X, Y, seed, NT, 5)
    ctx.hbox(-X, X, -Y, Y, z0, z1); ctx.hbox(-X - .07, X + .07, -Y - .07, Y + .07, z1, z + .055); ctx.hbox(-.12, .12, -.12, .12, z + .05, z + .62); return done(ctx, module=None, pivot="centre of the stack on the ridge line (point `ridge` of ORRA-0521)", connections=[("ridge", (0, 0, 0), (0, 0, -1))], view=dict(az=-55, ground_z=-.66), close=dict(at=(.1, -.15, 1.75), az=-55, pitch=10, dist=1.7),
        notes="Slim brick stack, 0.47 m square, one flue with a louvred clay pot, for the 52 degree ridge ORRA-0521. The lead flashing is shaped for that slope. The part below the ridge line is meant to disappear in the roof. No smoke and no flue inside.")

# ---------------------------------------------------------------- 1033 broad party-wall stack with six pots
def slab_chimney(seed):
    ctx = Ctx(seed); b = ctx.b; X, Y = .29, 1.24; z0, z1 = -Y * T38 - .22, 1.30; cf = gable_colour(seed); r = np.random.default_rng(seed); rec = [(-.92, -.36), (-.28, .28), (.36, .92)]      # half thickness, half length, three shallow recesses a side
    bx(b, FL, -X + .075, X - .075, -Y + .010, Y - .010, z0, z1 - .002, PLASTER, 3, "w", r=0, grime=.6)
    for sx in (-1, 1):
        f = frame((sx * X, 0, 0), (sx, 0, 0)); H = [(a, c, .10, 1.10) for a, c in rec]; surf(ctx, f, -Y, Y, z0, z1, H, PLASTER, .005, .22, cf); fb = (f[0] - f[1][:, 2] * .072, f[1])
        for q, (a, c, z_, zt_) in enumerate(H):             # recess with a stepped brick head
            reveal(ctx, f, dict(type="window", x0=a, x1=c, z0=z_, z1=zt_), .070, PLASTER, None, inner=False); prism(b, rect(a - .004, c + .004, z_ - .004, zt_ + .004), (f[0] - f[1][:, 2] * .068, f[1]), .004, PLASTER, key_seed(seed, "bk", sx, q), grime=.75, back=False)
            m = 7; [bx(b, f, a + (c - a) * k / m + .004, a + (c - a) * (k + 1) / m - .004, zt_ - .115 + .0, zt_ - .002, -.066, -.010 + .003 * (k % 2), BRICKFACE, key_seed(seed, "hd", sx, q, k), "v", r=.004) for k in range(m)]; bx(b, f, a - .03, c + .03, z_ - .055, z_ + .004, -.07, .028, LIME, key_seed(seed, "sl", sx, q), r=.008, grime=.6, moss=.3)
    for sy in (-1, 1): f = frame((0, sy * Y, 0), (0, sy, 0)); surf(ctx, f, -X, X, z0, z1, [], PLASTER, .005, .22, cf)
    for sx in (-1, 1):                                     # stone corners, long and short
        for sy in (-1, 1):
            z, k = -.70, 0
            while z < z1 - .05:
                h = min(r.uniform(.17, .24), z1 - z); h = z1 - z if z1 - z - h < .10 else h; lx, ly = (.20, .13) if k % 2 else (.13, .22); hew(b, (lx, ly, h - .008), (sx * (X + .012 - lx / 2), sy * (Y + .012 - ly / 2), z + h / 2), I3, LIME, key_seed(seed, "q", sx, sy, k), r=.012, amp=.004, chips=.012, grime=.5, moss=.12); z += h; k += 1
    zc = z1
    for k, (e, h, n) in enumerate(((.040, .07, 4), (.095, .10, 3), (.030, .055, 3))):
        for s in range(n): w = 2 * (Y + e) / n; hew(b, (2 * (X + e), w - .005, h - .002), (0, -Y - e + w * (s + .5), zc + h / 2), I3, LIME, key_seed(seed, "cap", k, s), r=.016, amp=.005, chips=.016, grime=.75, moss=.15)
        zc += h
    prism(b, ccw([(-X + .03, zc - .01), (X - .03, zc - .01), (X - .13, zc + .065), (-X + .13, zc + .065)]), (np.array([0, -Y + .05, 0.]), np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1)), 2 * Y - .10, PLASTER, 6, grime=.8); kinds = (0, 1, 2, 0, 2, 1)
    for k, kind in enumerate(kinds):
        y = -1.0 + .40 * k; p = (r.uniform(-.01, .01), y, zc + .035)
        if kind == 0: lathe(b, [(.118, 0), (.118, .05), (.100, .07), (.092, .30), (.090, .46), (.104, .475), (.110, .50), (.104, .525), (.082, .525), (.074, .40)], p, n=16, mat=CLAY, seed=10 + k, grime=.8); lathe(b, [(.078, 0), (0, 0)], np.array(p) + (0, 0, .42), n=16, mat=GRIT, seed=2, grime=1.)
        elif kind == 1: lathe(b, [(.125, 0), (.125, .045), (.100, .065), (.088, .19), (.102, .205), (.106, .225), (.100, .245), (.078, .245), (.070, .15)], p, n=14, mat=CLAY, seed=10 + k, grime=.95); lathe(b, [(.074, 0), (0, 0)], np.array(p) + (0, 0, .155), n=14, mat=GRIT, seed=2, grime=1.)
        else: lathe(b, [(.115, 0), (.115, .06), (.092, .08), (.090, .34), (.108, .355), (.108, .39), (.082, .39), (.076, .28)], p, n=8, mat=CLAY, seed=10 + k, grime=.9); lathe(b, [(.080, 0), (0, 0)], np.array(p) + (0, 0, .29), n=8, mat=GRIT, seed=2, grime=1.)
    tie = .62 - .75 * 0; f = frame((X, 0, 0), (1, 0, 0)); flash52(b, X, Y, seed, T38, 14)
    ctx.hbox(-X, X, -Y, Y, z0, z1); ctx.hbox(-X - .09, X + .09, -Y - .09, Y + .09, z1, zc + .05); ctx.hbox(-.12, .12, -1.13, 1.13, zc + .03, zc + .5); return done(ctx, module=None, pivot="centre of the stack on the ridge line (point `ridge` of ORRA-0021 and 1021)", connections=[("ridge", (0, 0, 0), (0, 0, -1))], view=dict(az=-52, ground_z=z0), close=dict(at=(.3, -.7, 1.2), az=-50, pitch=10, dist=2.4),
        notes="Broad stack 0.58 x 2.48 m across the ridge of a 38 degree roof, for the party wall between two houses: six flues with clay pots of three makes, plastered with stone corners and three shallow recesses a side. The lead flashing is shaped for that slope. The part below the roof is meant to disappear in it. No smoke and no flues inside.")

# ---------------------------------------------------------------- 0534 round neck with a bent turning hood
NKZ = .74
def neck_cowl(seed):
    ctx = Ctx(seed); b = ctx.b; r0 = .115; c_ = 1 / math.hypot(1, NT)
    for sy in (-1, 1): s = np.array([0, -sy * c_, NT * c_]); u = np.array([1., 0, 0]) * (1 if sy < 0 else -1); g = np.stack([u, s, np.cross(u, s)], 1); g = g if g[2, 2] > 0 else np.stack([-u, s, np.cross(-u, s)], 1); drape(b, (np.array([0, 0, .080]), g), -.29, .29, -.46, .03, .006, LEAD, key_seed(seed, "sd", sy), nu=8, nv=7, amp=.008, fn=lambda X, Y: .035 * np.exp(-((X / .16) ** 2 + ((Y + .10) / .20) ** 2)))      # saddle dressed over the ridge
    roll_cap(b, (-.30, 0, .10), (.30, 0, .10), NT, LEAD, 4, rad=.034, wing=.07, ln=.7)
    prof = [(.230, -.12), (.205, -.02), (.170, .07), (.140, .13), (.124, .17), (r0, .20), (r0, .30), (r0 + .012, .305), (r0 + .014, .32), (r0 + .012, .335), (r0, .34), (r0, .54), (r0 + .012, .545), (r0 + .014, .56), (r0 + .012, .575), (r0, .58), (r0, NKZ), (r0 - .006, NKZ), (r0 - .006, .45), (0, .45)]; lathe(b, prof, n=22, mat=COPPER, along=True, seed=3, grime=.55, wet=.06)
    lathe(b, [(r0 + .001, .190), (r0 + .050, .150), (r0 + .060, .150), (r0 + .055, .165), (r0 + .001, .205)], n=22, mat=LEAD, seed=5)                       # storm collar
    for a in (.4, .4 + 2 * math.pi / 3, .4 + 4 * math.pi / 3): d = np.array([math.cos(a), math.sin(a), 0]); zf = -abs(.42 * d[1]) * NT + .10; rod(b, d * (r0 + .004) + (0, 0, .56), np.array([d[0] * .34, d[1] * .34, -abs(d[1] * .34) * NT + .10]), .006, IRON, 5, 6); lathe(b, [(0, 0), (.028, 0), (.026, .008), (.010, .014), (0, .016)], np.array([d[0] * .34, d[1] * .34, -abs(d[1] * .34) * NT + .096]), n=9, mat=IRON, seed=6)
    [rod(b, (.110 * math.cos(a), .110 * math.sin(a), NKZ - .03), (-.110 * math.cos(a), -.110 * math.sin(a), NKZ - .03), .006, IRON, 5, 6) for a in (.3, 1.87)]; rod(b, (0, 0, NKZ - .05), (0, 0, NKZ + .20), .008, IRON, 6, 8)
    ctx.hbox(-.13, .13, -.13, .13, -.05, NKZ); ctx.hulls.append([(x, y, z) for x in (-.29, .29) for y, z in ((0, .12), (-.27, -.27), (.27, -.27), (0, -.1))]); return done(ctx, module=None, pivot="centre on the ridge line of a 52 degree roof (point `ridge` of ORRA-0521)", connections=[("hood_axis", (0, 0, NKZ), (0, 0, 1)), ("ridge", (0, 0, 0), (0, 0, -1))], view=dict(az=-55, ground_z=-.35), close=dict(at=(0, 0, .45), az=-60, pitch=14, dist=1.4), notes="Slim copper vent for the steep ridge, lead saddle and three iron stays. The bent hood is a separate mesh on the point `hood_axis` and turns with the wind.")
def elbow_hood(seed):
    ctx = Ctx(seed); b = ctx.b; R0, r1 = .135, .152; m = 7; th = np.linspace(0, math.radians(96), m); path = [np.array([0, 0, -.05]), np.array([0, 0, .06])] + [np.array([-R0 * (1 - math.cos(t)) * 1.0, 0, .08 + R0 * math.sin(t)]) for t in th[1:]]; d = unit(path[-1] - path[-2]); path += [path[-1] + d * .09, path[-1] + d * .13]; rad = np.r_[np.full(len(path) - 2, r1 - .012), r1 - .010, r1 + .012]
    tube(b, path, rad, COPPER, 18, seed, caps=False, grime=.5); t = Buf(); tube(t, path, rad - .005, COPPER, 18, seed + 1, caps=False, grime=.9); t._flip(); b.merge(t)      # outer and inner skin
    for k in range(2, len(path) - 1): ring(b, (path[k] + path[k - 1]) / 2 if k < 3 else path[k - 1], r1 - .010, .007, unit(path[k] - path[k - 1]), COPPER, 5, 20, 5)          # folded joints of the segments
    ring(b, path[-1], r1 + .010, .008, d, COPPER, 6, 22, 6); ring(b, path[0], r1 - .012, .006, (0, 0, 1), COPPER, 7, 22, 6); [rod(b, (.138 * math.cos(a), .138 * math.sin(a), .02), (-.138 * math.cos(a), -.138 * math.sin(a), .02), .006, IRON, 5, 6) for a in (.3, 1.87)]; lathe(b, [(0, -.005), (.016, -.005), (.016, .13), (0, .13)], n=8, mat=IRON, seed=7)
    top = .08 + R0 + r1 - .02; f = frame((0, .003, 0), (0, -1, 0)); sweep(b, [(.10, 0, .10 + .04), (.17, 0, .22), (.17, 0, .36)], .020, .006, (0, 1, 0), IRON, 8, .7); flat(b, f, [(.12, .30), (.36, .24), (.44, .30), (.40, .47), (.22, .43), (.12, .40)], .0, .006, COPPER, 9); rod(b, (-.02, 0, top + .02), (.13, 0, .352), .007, IRON, 10, 6); sweep(b, [(-.02, 0, top - .012), (-.02, 0, top + .03)], .03, .006, (0, 1, 0), IRON, 11, .7)
    ctx.hulls += [[(x, y, z) for x in (-.14, .13) for y in (-.14, .14) for z in (-.05, .16)] + [(-.36, y, z) for y in (-.12, .12) for z in (.09, .36)], box_hull(.12, .44, -.005, .005, .24, .47)]; return done(ctx, module=None, pivot="turning axis at the top of the neck", connections=[("hood_axis", (0, 0, 0), (0, 0, -1))], view=dict(az=-125, ground_z=-.5, pad=1.1), close=dict(at=(-.05, 0, .16), az=-150, pitch=10, dist=1.1), notes="Bent hood made of folded rings with a small vane. Turns freely about Z; the opening looks to -X, the vane to +X, so the wind keeps the opening on the lee side.")

# ---------------------------------------------------------------- 1034 long louvred ridge vent
VX, VY, VZ = 1.30, .36, .66                                 # half length along the ridge, half width, height of the wall head
def long_vent(seed):
    ctx = Ctx(seed); b = ctx.b; zb = -VY * T38 - .12; sides = [(frame((0, -VY, 0), (0, -1, 0)), VX), (frame((VX, 0, 0), (1, 0, 0)), VY), (frame((0, VY, 0), (0, 1, 0)), VX), (frame((-VX, 0, 0), (-1, 0, 0)), VY)]
    for sx in (-VX, 0, VX):
        for sy in (-1, 1): x = sx - .04 * np.sign(sx); tb(b, FL, x - .04, x + .04, sy * VY - .04 - .04 * sy, sy * VY + .04 - .04 * sy, zb, VZ, TIMBER, key_seed(seed, "p", sx, sy), "w", checks=1, step=.4)
    for k, (f, h) in enumerate(sides):
        lo = .10; n = 7; spans = [(-h + .08, -.04), (.04, h - .08)] if k % 2 == 0 else [(-h + .08, h - .08)]
        for a, c in spans:
            tb(b, f, a, c, lo, lo + .07, -.065, .0, TIMBER, key_seed(seed, "r0", k, a), checks=0, step=.6); tb(b, f, a, c, VZ - .08, VZ, -.065, .0, TIMBER, key_seed(seed, "r1", k, a), checks=0, step=.6)
            for i in range(n): z = lo + .10 + (VZ - .10 - lo - .12) * i / (n - 1); box(b, (c - a + .01, .078, .011), f[0] + f[1] @ np.array([(a + c) / 2, z, -.034]), f[1] @ rot("x", math.radians(46)), TIMBER, key_seed(seed, "lv", k, a, i), r=.002, grime=.6)
        if k % 2 == 0: prism(b, rect(-h + .02, h - .02, zb, lo + .004), (f[0] - f[1][:, 2] * .014, f[1]), .024, TIMBER, key_seed(seed, "ap", k), grime=.6); drape(b, f, -h - .012, h + .012, -VY * T38 - .02, -VY * T38 + .16, .006, LEAD, key_seed(seed, "ff", k), nu=17, nv=3, amp=.005); g = (f[0] + (0, 0, -VY * T38 + .066), f[1] @ rot("x", -(math.pi / 2 - PITCH))); drape(b, g, -h - .11, h + .11, -.20, .02, .006, LEAD, key_seed(seed, "fd", k), nu=19, nv=4, amp=.008)
        else:
            prism(b, [(-h + .02, zb), (h - .02, zb), (h - .02, lo + .004), (-h + .02, lo + .004)], (f[0] - f[1][:, 2] * .014, f[1]), .024, TIMBER, key_seed(seed, "ap", k), grime=.6); e = np.linspace(-h - .01, h + .01, 9)
            for i in range(8): z0_, z1_ = -abs(e[i]) * T38 + .055, -abs(e[i + 1]) * T38 + .055; drape(b, f, e[i], e[i + 1] + .008, min(z0_, z1_) - .05, max(z0_, z1_) + .07, .004 + .003 * (i % 2), LEAD, key_seed(seed, "fs", k, i), nu=3, nv=3, amp=.004)
    bx(b, FL, -VX + .09, VX - .09, -VY + .09, VY - .09, .02, .04, GRIT, 3, r=0, grime=1.); bx(b, FL, -VX + .10, VX - .10, -.012, .012, .04, VZ - .02, GRIT, 3, r=0, grime=1.)
    ov = .20; t = tand(30); X, Y = VX + ov, VY + ov; z0 = VZ - ov * t * .4; C = [np.array([sx * X, sy * Y, z0]) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; rx = X - Y; R0, R1 = np.array([-rx, 0, z0 + Y * t]), np.array([rx, 0, z0 + Y * t])      # small hipped roof in copper
    for k, (o, d, u, L_, tri) in enumerate(((C[0], (1, 0), (0, 1), 2 * X, False), (C[1], (0, 1), (-1, 0), 2 * Y, True), (C[2], (-1, 0), (0, -1), 2 * X, False), (C[3], (0, -1), (1, 0), 2 * Y, True))):
        pl = Plane(o, d, u, t); sl = Y / pl.c; poly = np.array([(0, 0), (L_, 0), (Y, sl)] if tri else [(0, 0), (L_, 0), (L_ - Y, sl), (Y, sl)]); fr = (pl.O + pl.R[:, 2] * .034, pl.R); prism(b, poly, (fr[0] - pl.R[:, 2] * .004, pl.R), .030, TIMBER, key_seed(seed, "dk", k), grime=.6); q = poly.copy(); q[:2, 1] -= .025; q[0, 0] -= .02; q[1, 0] += .02; prism(b, q, (fr[0] + pl.R[:, 2] * .004, pl.R), .007, COPPER, key_seed(seed, "cs", k), grime=.4); m = 6 if not tri else 2
        for i in range(1, m + 1) if not tri else (1,): a = L_ * i / (m + 1) if not tri else L_ / 2; cm = sl * min(1, a / Y, (L_ - a) / Y) - .02; P = np.array([(a, c, .018) for c in np.linspace(-.02, cm, 4)]) @ pl.R.T + fr[0]; sweep(b, P, .012, .030, pl.R[:, 0], COPPER, key_seed(seed, "se", k, i), .5, bevel=.3)
    for k, c in enumerate(C): roll_cap(b, c + (0, 0, .062), (R0 if c[0] < 0 else R1) + (0, 0, .062), t * .7, COPPER, key_seed(seed, "hr", k), rad=.022, wing=.055, ln=.9)
    roll_cap(b, R0 + (-.03, 0, .066), R1 + (.03, 0, .066), t, COPPER, 8, rad=.026, wing=.075); [lathe(b, [(.050, -.03), (.046, .02), (.022, .04), (.034, .07), (.038, .095), (.026, .125), (.010, .15), (.007, .25), (0, .26)], q + (0, 0, .085), n=12, mat=COPPER, seed=5) for q in (R0, R1)]
    for k, (f, h) in enumerate(sides): tb(b, f, -h - (ov - .03) * (1 - k % 2) , h + (ov - .03) * (1 - k % 2), VZ - .032 - .001 * k, VZ - .004 - .001 * k, -.01, ov - .04, TIMBER, key_seed(seed, "sf", k), checks=0, r=.003, step=.8)
    ctx.hbox(-VX, VX, -VY, VY, zb, VZ); ctx.hulls.append([tuple(c) for c in C] + [tuple(R0 + (0, 0, .08)), tuple(R1 + (0, 0, .08))]); return done(ctx, module=None, pivot="centre on the ridge line of a 38 degree roof (point `ridge` of ORRA-0021 and 1021)", connections=[("ridge", (0, 0, 0), (0, 0, -1))], view=dict(az=-55, ground_z=-.42), close=dict(at=(.7, -.3, .4), az=-52, pitch=12, dist=2.0),
        notes="Louvred vent 2.6 m long that sits astride a 38 degree ridge, for barns, granaries and halls: two bays of louvres a side, copper hipped roof. Fixed, no moving parts. The boarded foot is shaped for that slope and disappears in the roof.")
