"""Hares and foxes of Batch_068: in shelter (ORRA-1933, 1934), by the water (ORRA-2433, 2434), other rest poses (ORRA-2933, 2934). New joints, coats of the species from Batch_017."""
from beasts_fur import *
from orra_flora import EARTH, CELL, blades, disc

def pol(a, r, z): return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)
def patch(b, seed, rx, ry, h, mat=EARTH, moss=lambda x, y: 0 * x, wet=lambda x, y: 0 * x, nr=22, na=64, wob=.07, dive=.03, grime=.3):
    """Piece of ground, an uneven oval with the surface h(x, y); its rim dives under z = 0."""
    a = np.arange(na) * 2 * np.pi / na; w = 1 + wob * (np.sin(3 * a + seed % 7) * .5 + np.sin(5 * a + seed % 5) * .3 + np.sin(11 * a + 1) * .2); t = np.linspace(0, 1, nr + 1)[1:] ** .85; X_ = (t[:, None] * rx * w * np.cos(a)).ravel(); Y_ = (t[:, None] * ry * w * np.sin(a)).ravel(); tt = np.repeat(t, na); Z_ = h(X_, Y_) * (1 - tt ** 6) - dive * tt ** 6
    V = np.vstack([[[0, 0, float(h(A([0.]), A([0.]))[0])]], np.stack([X_, Y_, Z_], 1)]); i = 1 + np.arange(nr * na).reshape(nr, na); j = np.roll(i, -1, 1); F = np.vstack([np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4), np.stack([np.zeros(na, int), i[0], j[0], np.full(na, -1)], 1)]); C = np.zeros((len(V), 4)); C[:, 0] = np.clip(wet(V[:, 0], V[:, 1]), 0, 1); C[:, 1] = np.clip(moss(V[:, 0], V[:, 1]), 0, 1); C[:, 2] = grime; C[:, 3] = .5; U = V[:, :2] / core.TILE_M[mat]
    return b.add(V, F, U[np.where(F < 0, F[:, :1], F)], C, mat)

# =====================================================================================
# HARE: one ear may be held differently from the other
# =====================================================================================
def hare_body2(p, H, ke=1., op=None):
    s = Sculpt(); k = p["k"]; m = Repose(); s.chain(p["trunk"], p["tr"], .03 * k, .88, n=12); [s.ball(c, r, .03 * k, R=R) for c, r, R in p["balls"]]; s.chain(p["neck"], p["nr"], .03 * k, .92, n=4); harehead(s, H, ke); m.head(H, (-.020, 0, 0), (.055, 0, -.012), .031, 1.4); m.chain(p["trunk"], H0["trunk"], p["tr"], H0["tr"]); m.chain(p["neck"], H0["neck"], p["nr"], H0["nr"]); J = {}
    if op is not None: [E.update(op=op) for E in s.eyes]
    for e in (-1, 1):
        ear, face = (p["ear"], p["earface"]) if e > 0 else (p.get("ear_r", p["ear"]), p.get("earface_r", p["earface"]))
        E, E0 = side(ear, e), A(H0["O"]) + side(H0["ear"], e); fc = A(face, float) * A([1, e, 1]); s.chain(E, p["er"], .010 * k, .36, fc, n=9); q = E[1] + unit(fc) * p["er"][1] * .52; u = unit(E[2] - E[0]); f_ = unit(unit(fc) - u * (unit(fc) @ u)); R = np.stack([f_, np.cross(u, f_), u], 1); s.ball(q + (E[2] - E[1]) * .3, A([.0070, .0085, .046 * p["earhole"]]) * k, .006 * k, R=R, neg=True); web(s, E, p["er"], .010 * k, .36, fc, 9); m.chain(E, E0, p["er"], H0["er"], ref=fc, ref0=(.72, e * .66, .20), gain=1.1)
        F, G = side(p["fore"] if e > 0 else p.get("fore_r", p["fore"]), e), side(p["hind"] if e > 0 else p.get("hind_r", p["hind"]), e); leg(s, F[:3], p["fr"][:3], .02 * k, n=8); d = unit(F[3] - F[2]); s.bone(F[2], F[3], .0125 * k, .0100 * k, .008 * k, .95); a = unit(np.cross(d, Z) if abs(d[2]) < .9 else Y); [s.ball(F[3] + d * .006 * k + a * t * k, A([.0095, .0095, .0095]) * .75 * k, .003 * k) for t in (-.008, 0, .008)]; m.chain(F, side(H0["fore"], e), p["fr"], H0["fr"])
        s.ball(p["thigh"][0] * A([1, e, 1]), p["thigh"][1], .025 * k, R=p["thigh"][2]); s.chain(G[:3], p["hr"][:3], .02 * k, n=8); s.bone(G[2], G[3], p["hr"][2] * .80, p["hr"][3] * .95, .012 * k); [s.ball(G[4] + A([-.002, t * k, 0]), A([.016, .0068, .0115]) * k, .005 * k) for t in (-.0105, 0, .0105)]; m.chain(G, side(H0["hind"], e), p["hr"], H0["hr"])
        J.update({n + ("_l" if e > 0 else "_r"): v for n, v in dict(shoulder=F[0], elbow=F[1], wrist=F[2], hip=G[0], knee=G[1], heel=G[2], ear=E[0]).items()})
    s.ball(p["scut"][0], p["scut"][1], .012 * k); m.chain([p["scut"][0] + A(p["scut"][2]) * .5, p["scut"][0] - A(p["scut"][2]) * .5], [(-.185, 0, .086), (-.215, 0, .083)], [p["scut"][1][1]] * 2, [.028] * 2, gain=1.05); s.joint(pelvis=p["trunk"][0], spine=p["trunk"][2], chest=p["trunk"][3], neck=p["neck"][1], head=H(-.01, 0, 0), jaw=H(.015, 0, -.028), tail=p["scut"][0], **J); return s, m

FORM_H = Head((.174, 0, .050), aim(6), 1., O0=H0["O"]); _f = FORM_H
FORMH = dict(k=1., trunk=[(-.150, 0, .072), (-.070, 0, .096), (.030, 0, .082), (.092, 0, .064)], tr=[.064, .084, .067, .052], balls=[((-.095, 0, .078), (.098, .083, .076), None), ((.075, 0, .058), (.060, .056, .050), None)], neck=[(.095, 0, .066), (.140, 0, .060)], nr=[.050, .041],
             ear=[_f(-.018, .016, .024), (.108, .030, .124), (.054, .041, .153), (.004, .047, .170)], er=[.0130, .0190, .0175, .0042], earface=(.12, .93, .34), earhole=.62, fore=[(.078, .036, .058), (.058, .046, .024), (.112, .038, .0125), (.152, .036, .0105)], fr=[.032, .020, .0125, .0125],
             hind=[(-.088, .058, .082), (-.010, .078, .050), (-.125, .074, .018), (.004, .083, .0165), (.032, .083, .0125)], hr=[.070, .048, .022, .0170, .0140], thigh=(A([-.068, .057, .070]), (.084, .040, .064), None), scut=(A([-.214, 0, .050]), (.030, .026, .028), (.028, 0, .006)))
@animal("HareForm", .0058, split=False)
def hare_form(): s, m = hare_body2(FORMH, FORM_H, op=.86); _, paint, flow, _ = hare.raw(); return s, m.paint(paint), m.flow(flow), dict(m=m)
def hare_form_mesh(seed, bed_=True):
    """Hare pressed into its form, a hollow in long grass, ears flat on the back; bed_ = with the hollow."""
    B = hare_form(); b = PBuf(); B.add(b, B.mat, seed); hare_coat(b, B, seed, FORM_H, (5200, .017, .0040, .20), (340, .021, .0042, .50))
    if not bed_: return dict(buf=b, joints=B.sc.joints)
    g = np.random.default_rng(seed); hol = lambda x, y: .030 * sstep(.75, 1.25, np.hypot((x + .01) / .27, y / .135)) - .004; patch(b, seed, .43, .31, lambda x, y: hol(x, y) + .006 * fbm3(np.stack([x * 14, y * 14, 0 * x], 1), 5, 2), moss=lambda x, y: .35 + .5 * sstep(.8, 1.2, np.hypot(x / .27, y / .135)))
    q, a = disc(seed + 1, 2600, 1., .5); x, y = q[:, 0] * .39, q[:, 1] * .28; e = np.hypot((x + .01) / .27, y / .135); k = (e > 1.02) & ~((x > .20) & (np.abs(y) < .09)); x, y, a, e = x[k], y[k], a[k], e[k]; n = len(x); lee = sstep(-.10, -.30, x)                              # the grass is longest behind the hare, where the wind comes from, and leans over its back
    blades(b, np.stack([x, y, hol(x, y) - .008], 1), g.normal(0, .55, n) * (lee + .3) + (1 - lee) * np.arctan2(y, x) * .35, .10 + .22 * g.random(n), .55 + .75 * g.random(n), (.11 + .13 * lee) * g.uniform(.6, 1.2, n), g.uniform(.0028, .0052, n), np.where(g.random(n) < .55, CELL["grass_coast"], CELL["grass_river"]), seed + 2, 5)
    m = 420; q, a = disc(seed + 3, m, 1., .5); blades(b, np.stack([q[:, 0] * .25 - .01, q[:, 1] * .125, 0 * a - .003], 1), a, 1.35, .22, g.uniform(.05, .10, m), .0036, CELL["grass_coast"], seed + 4, 3); return dict(buf=b, joints=B.sc.joints, hulls=[box_hull(-.25, .25, -.10, .10, 0, .175)])     # flattened blades on the floor of the hollow

DRINK_H = Head((.182, 0, .060), aim(40), 1., O0=H0["O"]); _d = DRINK_H
DRINKH = dict(k=1., trunk=[(-.150, 0, .170), (-.062, 0, .190), (.035, 0, .158), (.095, 0, .118)], tr=[.064, .078, .064, .052], balls=[((-.105, 0, .158), (.104, .078, .088), None), ((.078, 0, .110), (.056, .050, .058), None)], neck=[(.105, 0, .118), (.152, 0, .080)], nr=[.047, .037],
              ear=[_d(-.018, .016, .024), (.176, .030, .150), (.150, .043, .200), (.120, .050, .232)], er=[.0130, .0190, .0172, .0040], earface=(.60, .72, .30), earhole=1., fore=[(.084, .038, .105), (.056, .054, .062), (.106, .042, .020), (.140, .042, .0100)], fr=[.032, .0190, .0125, .0125], fore_r=[(.084, .038, .105), (.050, .054, .060), (.090, .042, .020), (.122, .044, .0100)],
              hind=[(-.105, .056, .155), (-.022, .076, .105), (-.170, .070, .034), (-.028, .080, .0155), (-.003, .080, .0125)], hr=[.074, .050, .021, .0160, .0135], thigh=(A([-.088, .058, .128]), (.088, .041, .084), rot("y", math.radians(-12))), scut=(A([-.222, 0, .158]), (.032, .026, .029), (.030, 0, -.004)))
def soaked(P, c, h, r, z1, z0=0., k=.55):
    """Wet fur below the height z1: darker, smooth, shining."""
    w = sstep(z1, z1 * .55 + z0, P[:, 2] + .012 * fbm3(P * 40, 21, 2)); return c * (1 - k * w)[:, None], h * (1 - .5 * w), r * (1 - .52 * w)
@animal("HareSalt", .0058, split=False)
def hare_salt():
    s, m = hare_body2(DRINKH, DRINK_H); _, paint, flow, _ = hare.raw()
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 18, 31, 3); g = c.mean(1)[:, None] * A([1.02, 1.0, .95]); c = lerp(c, g, np.full(len(P), .55)); c = over(c, (.17, .155, .145), .55 * sstep(.05, .40, n1 + .8 * sstep(.62, .95, N[:, 2])) * (Q[:, 2] > .15)); return soaked(P, c, h, r, .062)
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m)
def hare_salt_mesh(seed):
    """Grey salt-marsh hare crouching at the water line to drink, forelegs and chin wet."""
    B = hare_salt(); b = PBuf(); B.add(b, B.mat, seed); hare_coat(b, B, seed, DRINK_H, (4600, .016, .0040, .20), (340, .021, .0042, .50)); return dict(buf=b, joints=B.sc.joints)

WASH_H = Head((.088, .004, .372), aim(24, 8, 20), 1., O0=H0["O"]); _w = WASH_H
WASHH = dict(k=1., trunk=[(-.120, 0, .105), (-.078, 0, .165), (-.018, 0, .242), (.026, 0, .296)], tr=[.066, .084, .070, .056], balls=[((-.095, 0, .118), (.104, .080, .100), None), ((.022, 0, .262), (.053, .052, .060), None)], neck=[(.030, 0, .306), (.062, .002, .348)], nr=[.048, .038],
             ear=[_w(-.018, .016, .024), (.092, .062, .378), (.118, .072, .328), (.128, .058, .282)], earface=(.80, .30, .52), ear_r=[_w(-.018, .016, .024) * A([1, 0, 1]) + A([0, .024, .008]), (.050, .040, .448), (.032, .050, .500), (.016, .056, .536)], earface_r=(.72, .66, .20), er=[.0130, .0190, .0172, .0040], earhole=1.,
             fore=[(.036, .036, .268), (.050, .066, .208), (.096, .092, .262), (.112, .090, .298)], fore_r=[(.036, .036, .268), (.064, .060, .206), (.112, -.012, .248), (.120, -.046, .282)], fr=[.032, .0190, .0125, .0125],
             hind=[(-.092, .060, .130), (-.022, .070, .090), (-.140, .070, .018), (.016, .077, .0155), (.042, .077, .0125)], hr=[.074, .050, .022, .0160, .0135], thigh=(A([-.086, .061, .108]), (.092, .042, .084), None), scut=(A([-.214, 0, .078]), (.032, .026, .028), (.030, 0, .003)))
@animal("HareWash", .0058, split=True)
def hare_wash(): s, m = hare_body2(WASHH, WASH_H, op=.80); _, paint, flow, _ = hare.raw(); return s, m.paint(paint), m.flow(flow), dict(m=m)
def hare_wash_mesh(seed):
    """Hare sitting up and drawing its left ear down between both forepaws to clean it."""
    B = hare_wash(); b = PBuf(); B.add(b, B.mat, seed); hare_coat(b, B, seed, WASH_H, (5200, .016, .0040, .22), (340, .021, .0042, .55)); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# FOX
# =====================================================================================
def fox_body2(p, H, op=None):
    """fox_body with a bent spine: tref = one direction to the left for every piece of the trunk; op = how wide the eyes are open."""
    s = Sculpt(); k = p["k"]; m = Repose(); T = A(p["trunk"], float); s.chain(T, p["tr"], .03 * k, p.get("tsq", .88), n=14, side=p.get("tside", (0, 1, 0))); [s.ball(c, r, .04 * k, R=R) for c, r, R in p["balls"]]; s.chain(p["neck"], p["nr"], .04 * k, .94, n=8); foxhead(s, H); m.head(H, (-.012, 0, 0), (.110, 0, -.030), .036, 1.45); ref = p.get("tref", [(0, 1., 0)] * 5)
    if op is not None: [E.update(op=op) for E in s.eyes]
    [m.head(H, (-.012, e * .028, .025), (-.026, e * .045, .095), .020, 1.3) for e in (-1, 1)]; [m.chain(T[i:i + 2], F0["trunk"][i:i + 2], p["tr"][i:i + 2], F0["tr"][i:i + 2], ref=ref[i]) for i in range(3)]; [m.chain(p["neck"][i:i + 2], F0["neck"][i:i + 2], p["nr"][i:i + 2], F0["nr"][i:i + 2], ref=ref[3 + i]) for i in range(2)]; J = {}
    for nm, r in (("fore", "fr"), ("hind", "hr")):
        for e, L in spread_legs(p, nm).items():
            leg(s, L[:4], p[r][:4], .03 * k, n=10); s.ball(L[2], A([.0155, .0135, .017]) * k, .010 * k); d = L[4] - L[3]; flat = unit(d * A([1, 1, 0])); M = np.stack([flat, np.cross(Z, flat), Z], 1); paw(s, L[3] * A([1, 1, 0]) + Z * p.get("pawz", {}).get((nm, e), 0.), M, k, nm == "hind"); m.chain(L, side(F0[nm], e), p[r], F0[r]); J.update({f"{nm}_{q}_{'l' if e > 0 else 'r'}": L[i] for i, q in enumerate(("root", "mid", "low", "ankle"))})
    s.chain(p["tail"], p["tlr"], .025 * k, .95, n=18); m.chain(p["tail"], F0["tail"], p["tlr"], F0["tlr"], ref=(0, 0, 1.), ref0=(0, 0, 1.)); s.joint(pelvis=T[0], spine=T[1], chest=T[-1], neck=p["neck"][1], head=H(-.015, 0, -.011), jaw=H(.030, 0, -.028), tail_1=p["tail"][0], tail_2=p["tail"][2], tail_3=p["tail"][3], ear_l=H(-.010, .026, .020), ear_r=H(-.010, -.026, .020), **J); return s, m
def inward(a, up=.55): return unit(A([-math.cos(math.radians(a)), -math.sin(math.radians(a)), up]))
CURL_H = Head((-.082, -.098, .090), aim(21, -9, 10), 1., O0=F0["O"]); _mir = lambda L: [(x, -y, z) for x, y, z in L]
CURL = dict(k=1., trunk=[pol(-32, .122, .078), pol(25, .128, .088), pol(85, .128, .086), pol(142, .124, .076)], tr=[.074, .070, .072, .070], tsq=.92, tside=(0, 0, 1.), tref=[inward(-5), inward(55), inward(112), inward(165), inward(205)], balls=[(pol(-28, .132, .070), (.085, .066, .068), rot("z", math.radians(62))), (pol(135, .122, .066), (.078, .060, .064), rot("z", math.radians(50)))],
            neck=[pol(150, .118, .080), pol(184, .118, .074), (-.108, -.068, .088)], nr=[.064, .055, .047], fore=[pol(140, .100, .064), pol(118, .066, .036), pol(180, .050, .024), pol(228, .054, .020), pol(255, .062, .011)], fore_r=_mir([pol(142, .130, .060), pol(150, .104, .030), pol(192, .080, .022), pol(222, .082, .018), pol(238, .090, .011)]), fr=[.042, .026, .0140, .0128, .015],
            hind=[pol(-28, .096, .076), pol(20, .066, .046), pol(-40, .046, .030), pol(20, .014, .020), pol(120, .020, .011)], hind_r=_mir([pol(-26, .140, .072), pol(8, .128, .044), pol(-34, .088, .026), pol(-20, .050, .018), pol(0, .022, .011)]), hr=[.060, .038, .0145, .0126, .015],
            tail=[(.130, -.104, .076), (.100, -.170, .048), (.012, -.200, .038), (-.074, -.190, .036), (-.142, -.150, .032)], tlr=[.026, .038, .044, .040, .013])
@animal("FoxCurl", .0060, px=2048, split=True)
def fox_curl(): s, m = fox_body2(CURL, CURL_H, op=.05); _, paint, flow, _ = fox.raw(); return s, m.paint(paint), m.flow(flow), dict(m=m, L=11)
def fox_curl_mesh(seed):
    """Fox asleep, rolled into a ring, its brush laid over nose and feet."""
    B = fox_curl(); b = PBuf(); B.add(b, B.mat, seed); fox_coat(b, B, seed, CURL, CURL_H, (5200, .021, .0046, .22), (2300, .029, .0060, .30), (600, .026, .0042, .36)); return dict(buf=b, joints=B.sc.joints, hulls=[disc_hull(.235, 0, .165, 10)])

NOSE_H = Head((.272, .014, .128), aim(48, 12), 1., O0=F0["O"])
NOSEF = dict(k=1., trunk=[(-.190, 0, .335), (-.090, 0, .346), (.030, 0, .326), (.120, 0, .300)], tr=[.066, .058, .064, .068], balls=[((.106, 0, .276), (.080, .052, .068), None), ((-.180, 0, .322), (.072, .058, .076), None)], neck=[(.140, 0, .304), (.200, .004, .242), (.248, .010, .172)], nr=[.058, .047, .041],
             fore=[(.114, .040, .282), (.100, .046, .200), (.152, .043, .108), (.176, .042, .030), (.206, .042, .0105)], fore_r=[(.108, .040, .282), (.072, .046, .202), (.062, .043, .106), (.034, .042, .036), (.062, .042, .0105)], fr=[.040, .0235, .0128, .0120, .015],
             hind=[(-.186, .040, .312), (-.150, .050, .216), (-.252, .046, .138), (-.268, .045, .034), (-.236, .045, .0105)], hind_r=[(-.178, .040, .312), (-.106, .050, .222), (-.172, .046, .126), (-.138, .045, .030), (-.104, .045, .0105)], hr=[.058, .036, .0136, .0118, .015], tail=[(-.243, 0, .345), (-.300, 0, .290), (-.352, .006, .210), (-.402, .016, .140), (-.462, .030, .100)], tlr=[.020, .028, .034, .030, .009])
@animal("FoxShore", .0060, split=True)
def fox_shore():
    s, m = fox_body2(NOSEF, NOSE_H); _, paint, flow, _ = fox.raw()
    def extra(P, N, Q, c, h, r, st, cl): tl = P[:, 0] < -.33; c, h, r = soaked(P, c, h, r, .215, k=.42); w = tl * sstep(.24, .16, P[:, 2]); return c * (1 - .15 * w)[:, None], h, r
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=18)
def fox_shore_mesh(seed):
    """Fox walking along the tide line with its nose to the sand; legs, belly and brush are wet and thin."""
    B = fox_shore(); b = PBuf(); B.add(b, B.mat, seed); fox_coat(b, B, seed, NOSEF, NOSE_H, (2600, .024, .0062, .10), (760, .040, .0085, .16), (300, .026, .0058, .25)); return dict(buf=b, joints=B.sc.joints)

BOW_H = Head((.262, .010, .262), aim(-6, 16, 6), 1., O0=F0["O"])
BOW = dict(k=1., trunk=[(-.178, 0, .332), (-.082, 0, .300), (.030, 0, .214), (.112, 0, .142)], tr=[.070, .062, .066, .070], balls=[((.108, 0, .118), (.084, .056, .070), rot("y", math.radians(28))), ((-.172, 0, .318), (.074, .062, .078), None)], neck=[(.134, 0, .160), (.184, .003, .206), (.232, .007, .242)], nr=[.060, .052, .045],
           fore=[(.112, .042, .112), (.092, .052, .042), (.204, .048, .024), (.290, .050, .020), (.322, .051, .0105)], fore_r=[(.112, .042, .112), (.084, .054, .042), (.186, .050, .024), (.264, .058, .020), (.296, .062, .0105)], fr=[.042, .026, .0140, .0125, .015], hind=[(-.172, .040, .312), (-.140, .052, .212), (-.226, .048, .128), (-.216, .047, .030), (-.182, .047, .0105)], hind_r=[(-.172, .040, .312), (-.146, .052, .212), (-.246, .050, .130), (-.246, .050, .030), (-.212, .050, .0105)], hr=[.061, .037, .0140, .0122, .015],
           tail=[(-.232, 0, .360), (-.296, .004, .398), (-.372, .022, .428), (-.452, .056, .426), (-.522, .096, .392)], tlr=[.022, .036, .050, .047, .012])
@animal("FoxBow", .0062, split=True)
def fox_bow(): s, m = fox_body2(BOW, BOW_H, op=.62); _, paint, flow, _ = fox.raw(); return s, m.paint(paint), m.flow(flow), dict(m=m)
def fox_bow_mesh(seed):
    """Fox stretching after sleep: elbows on the ground, rump and brush up, eyes half shut."""
    B = fox_bow(); b = PBuf(); B.add(b, B.mat, seed); fox_coat(b, B, seed, BOW, BOW_H); return dict(buf=b, joints=B.sc.joints)

C_ = dict(role="companion")
ROWS = [(1933, "Hare_InItsForm", hare_form_mesh, dict(zm=.09, lens=62, up=.30, az=-52, fill=1.05, ground=False, close=dict(at=(.12, 0, .09), dist=.60, pitch=20, az=-48), pivot="middle of the hollow at ground level, looking along +X", notes="Hare pressed flat into its form, a hollow in long grass; the grass behind it leans over its back, ears flat."), {}),
        (1933, "Hare_InItsForm_Alone", hare_form_mesh, dict(zm=.08, lens=70, up=.14, az=-52, fill=.95, close=dict(at=(.14, 0, .08), dist=.46, pitch=12, az=-46), notes="The same hare without its hollow, to lay in grass of your own."), dict(C_, kw=dict(bed_=False))),
        (2433, "Hare_SaltMarshDrinking", hare_salt_mesh, dict(zm=.13, lens=66, up=.12, az=-54, fill=.98, close=dict(at=(.12, 0, .09), dist=.52, pitch=8, az=-48), pivot="between the feet at the water line, looking along +X", notes="Grey hare of the salt marsh crouching to drink; mouth at the water line z = 0, forelegs and chin wet."), {}),
        (2933, "Hare_WashingAnEar", hare_wash_mesh, dict(zm=.26, lens=66, up=.12, az=-34, fill=1.0, close=dict(at=(.08, .01, .36), dist=.52, pitch=6, az=-22), notes="Hare sitting up, the left ear drawn down between both forepaws; left and right side are different."), {}),
        (1934, "Fox_CurledAsleep", fox_curl_mesh, dict(zm=.07, lens=66, up=.30, az=-92, fill=1.0, close=dict(at=(-.03, -.11, .08), dist=.52, pitch=24, az=-86), pivot="middle of the ring at ground level", notes="Fox asleep in a ring with its brush over nose and feet, eyes shut, 0.47 m across."), {}),
        (2434, "Fox_NoseToTheSand", fox_shore_mesh, dict(zm=.20, lens=62, up=.14, az=-58, fill=.96, close=dict(at=(.22, .01, .16), dist=.56, pitch=8, az=-52), notes="Fox walking along the tide line with its nose down; legs, belly and brush wet."), {}),
        (2934, "Fox_Stretching", fox_bow_mesh, dict(zm=.22, lens=62, up=.16, az=-56, fill=.98, close=dict(at=(.22, .01, .22), dist=.60, pitch=8, az=-44), notes="Fox stretching after sleep: elbows down, rump and brush up."), {})]
