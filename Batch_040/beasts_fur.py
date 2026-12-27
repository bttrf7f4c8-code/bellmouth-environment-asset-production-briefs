"""Mammals of Batch_040: young animals (ORRA-0933 to 0936) and full-grown ones (ORRA-1433 to 1436). Markings come from the neutral animals of Batch_017, bodies and poses are new."""
from pose_base import *

def eyeat(p, r0, ke):
    """Eye centre in head coordinates: a larger eye sits deeper, so that it does not stand out of the head."""
    return (p[0], p[1] - math.copysign((ke - 1) * r0 * .9, p[1]), p[2])
def hlids(s, H, p, r, look, op=1.):
    """Socket and lids in head coordinates. r = eye radius (already scaled), look = where the eye looks, op = how wide the lids are open."""
    return socket(s, H(*p), r, H.dir(*look), H.dir(1, 0, 0), H.dir(0, 0, 1.), op=op)
def bigeyes(e, r, ring=None):
    """Extra paint for the larger eyes of a young animal; e, r in head coordinates of the neutral animal."""
    return lambda K, c: eyepaint(c, K, e, r, ring=ring)
def spread_legs(p, name):
    """Leg joints for both sides: p[name] for the left one, p[name + '_r'] for the right one if it stands differently."""
    return {1: side(p[name], 1), -1: side(p.get(name + "_r", p[name]), -1)}

# =====================================================================================
# FOX
# =====================================================================================
F0 = dict(O=(.270, 0, .443), trunk=[(-.190, 0, .333), (-.09, 0, .342), (.03, 0, .332), (.125, 0, .328)], tr=[.070, .063, .069, .072], neck=[(.145, 0, .350), (.190, 0, .388), (.240, 0, .422)], nr=[.062, .054, .046], fore=[(.118, .040, .298), (.094, .046, .213), (.118, .043, .105), (.123, .042, .028), (.153, .042, .0105)], fr=[.042, .0245, .0132, .0125, .015],
          hind=[(-.180, .040, .312), (-.133, .050, .216), (-.218, .046, .128), (-.207, .045, .030), (-.172, .045, .0105)], hr=[.061, .037, .0140, .0122, .015], tail=FTAIL, tlr=[.022, .036, .050, .047, .012])
def foxhead(s, H, ke=1., wide=1.):
    k, M = H.k, H.M; B_ = lambda p, r, kk, **o: s.ball(H(*p), A(r) * k, kk * k, R=M, **o); b_ = lambda p, q, ra, rb, kk, sq=1.: s.bone(H(*p), H(*q), ra * k, rb * k, kk * k, sq, M[:, 1])
    B_((0, 0, 0), (.052, .046 * wide, .042 * wide), .025); s.both(lambda e: B_((-.004, e * .027, -.018), (.036, .026, .026), .018)); b_((.027, 0, -.010), (.112, 0, -.033), .0240, .0112, .022, .95); b_((.032, 0, -.029), (.095, 0, -.0435), .015, .0082, .008); B_((.1195, 0, -.0300), (.0085, .0080, .0070), .004)
    for e in (-1, 1): s.chain([H(-.010, e * .026, .020), H(-.018, e * .037, .058), H(-.026, e * .045, .098)], A([.0275, .0230, .0035]) * k, .012 * k, .38, H.dir(.80, e * .52, .20), n=5); B_((.002, e * .0420, .052 if not H.ear else .020 + .032 * H.ear[1]), (.0095, .0135, .031 * (H.ear[1] if H.ear else 1)), .007, neg=True); web(s, [H(-.010, e * .026, .020), H(-.018, e * .037, .058), H(-.026, e * .045, .098)], A([.0275, .0230, .0035]) * k, .012 * k, .38, H.dir(.80, e * .52, .20), 5); hlids(s, H, (.0365, e * .0300, .0070), .0074 * k * ke, (.60, e * .78, .10), 1. if ke == 1 else 1.12)
def paw(s, c, M, k, hind=False):
    """Paw under the ankle c (its height is ignored when M is upright)."""
    c, o = A(c, float), lambda *p: c + M @ (A(p) * k); s.ball(o(.0155, 0, .0133), A([.027, .0172, .0133]) * k, .010 * k, R=M); [s.ball(o(.033, d, .0104), A([.012, .0061, .0094]) * k, .004 * k, R=M) for d in (-.0103, 0, .0103)]
def fox_body(p, H, ke=1., wide=1.):
    s = Sculpt(); k = p["k"]; m = Repose(); s.chain(p["trunk"], p["tr"], .03 * k, .88, n=12, side=p.get("tside", (0, 1, 0))); [s.ball(c, r, .04 * k, R=R) for c, r, R in p["balls"]]; s.chain(p["neck"], p["nr"], .04 * k, .94, n=8); foxhead(s, H, ke, wide); m.head(H, (-.012, 0, 0), (.110, 0, -.030), .036, 1.45)
    [m.head(H, (-.012, e * .028, .025), (-.026, e * .045, .095), .020, 1.3) for e in (-1, 1)]; m.chain(p["trunk"], F0["trunk"], p["tr"], F0["tr"], ref=p.get("tside", (0, 1, 0))); m.chain(p["neck"], F0["neck"], p["nr"], F0["nr"]); J = {}
    for nm, r, r0 in (("fore", "fr", "fr"), ("hind", "hr", "hr")):
        for e, L in spread_legs(p, nm).items():
            leg(s, L[:4], p[r][:4], .03 * k, n=10); s.ball(L[2], A([.0155, .0135, .017]) * k, .010 * k); d = L[4] - L[3]; flat = unit(d * A([1, 1, 0])); M = p.get("pawM", {}).get((nm, e)); M = np.stack([flat, np.cross(Z, flat), Z], 1) if M is None else M; paw(s, L[3] * A([1, 1, 0]) if p.get("pawM", {}).get((nm, e)) is None else L[3], M, k, nm == "hind"); m.chain(L, side(F0[nm], e), p[r], F0[r0])
            if e > 0: J.update({f"{nm}_{q}_l": L[i] for i, q in enumerate(("root", "mid", "low", "ankle"))})
    s.chain(p["tail"], p["tlr"], .025 * k, .95, n=16); m.chain(p["tail"], F0["tail"], p["tlr"], F0["tlr"], ref=(0, 0, 1.), ref0=(0, 0, 1.)); s.joint(pelvis=p["trunk"][0], spine=p["trunk"][1], chest=p["trunk"][-1], neck=p["neck"][1], head=H(-.015, 0, -.011), jaw=H(.030, 0, -.028), tail_1=p["tail"][0], tail_2=p["tail"][2], tail_3=p["tail"][3], ear_l=H(-.010, .026, .020), **J); return s, m
def fox_coat(b, B, seed, p, H, body=(4200, .017, .0042, .20), tail=(1700, .034, .0062, .34), ruff=(420, .021, .0040, .45), ke=1., look="amber"):
    """Eyes, fur locks and whiskers. Lock data = number, length, width, lift."""
    m, k = B.o["m"], H.k; tl = lambda Q: (Q[:, 0] < -.25) & (arclen(Q, FTAIL)[1] < .08); O0 = A(F0["O"]); fl = B.flow
    eyes(b, B, look, seed)
    n, L, w, li = body; locks(b, B, B.mat, seed + 1, n, lambda P: L * m.place(lambda Q: (1 + .7 * sstep(.38, .30, Q[:, 2])) * (1 - .55 * sstep(.215, .265, Q[:, 0])))(P), w, li, fl, m.place(lambda Q: ((Q[:, 2] > .19) & ~tl(Q)) * sstep(.285, .225, Q[:, 0] - .35 * np.maximum(.44 - Q[:, 2], 0))))
    n, L, w, li = tail; locks(b, B, B.mat, seed + 2, n, L, w, li, m.flow(lambda P, N: A([-1., 0, -.45]) + 0 * P), m.place(lambda Q: tl(Q) * 1.))
    n, L, w, li = ruff; locks(b, B, B.mat, seed + 3, n, L, w, li, m.flow(lambda P, N: A([-.6, 0, -1.]) + 0 * P), m.place(lambda Q: near(Q, (.185, 0, .345), (.05, .06, .05), .4) + near(Q, O0 + A([-.020, .046, -.022]), (.026, .014, .024), .4) + near(Q, O0 + A([-.020, -.046, -.022]), (.026, .014, .024), .4)))
    for e in (-1, 1): [rod(b, H(.098, e * (.009 + .001 * i), -.0305 - .002 * i), H(.092 - .012 * i, e * (.044 + .004 * i), -.0260 - .007 * i), .00030 * k, HORN, seed, 4) for i in range(4)]
CUB_H = Head((.084, -.004, .294), aim(8, 14), .92, muz=(.048, .46), ear=(.022, .66), O0=F0["O"])
CUB = dict(k=.76, trunk=[(-.088, 0, .066), (-.062, 0, .118), (-.018, 0, .172), (.028, 0, .206)], tr=[.056, .056, .052, .046], balls=[((-.074, 0, .076), (.058, .060, .062), None), ((.034, 0, .172), (.044, .040, .050), None)], neck=[(.030, 0, .212), (.050, -.001, .246), (.070, -.003, .275)], nr=[.045, .040, .038],
           fore=[(.032, .029, .166), (.020, .034, .112), (.040, .031, .052), (.043, .031, .020), (.066, .031, .008)], fr=[.030, .0185, .0118, .0112, .0125], hind=[(-.074, .038, .084), (-.004, .064, .078), (-.084, .058, .021), (-.034, .061, .0125), (-.004, .064, .008)], hr=[.048, .031, .0128, .0118, .0125],
           tail=[(-.112, -.004, .046), (-.150, .012, .030), (-.160, .062, .023), (-.132, .108, .022), (-.088, .128, .019)], tlr=[.014, .020, .026, .024, .007])
@animal("FoxCub", .0043, split=True)
def fox_cub():
    s, m = fox_body(CUB, CUB_H, 1.16, 1.14); _, paint, flow, _ = fox.raw(); O0 = A(F0["O"])
    def extra(P, N, Q, c, h, r, st, cl):
        n1 = fbm3(P * 30, 5, 3); K = Q - O0; hd = near(K, (.03, 0, -.005), (.095, .075, .070), .35); wool = shades(.5 + .4 * n1 + .5 * (cl - .5), (.215, .170, .140), (.310, .245, .200), (.390, .315, .260)); dark = c.mean(1) < .20; c = lerp(c, wool, (1 - hd) * .55 * ~dark); c = eyepaint(c, K, (.0365, .0315, .0065), .0078, ring=(.50, .42, .345)); c = over(c, (.05, .045, .042), slit(K, -.0385, .040, .110, -.22)); return nosepaint(c, h, r, K, (.1230, 0, -.0290), (.0215, .0098, .0088))
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=9)
def fox_cub_mesh(seed):
    """Young fox sitting, the tail laid round its feet."""
    B = fox_cub(); b = PBuf(); B.add(b, B.mat, seed); fox_coat(b, B, seed, CUB, CUB_H, (4600, .0125, .0034, .42), (1000, .016, .0036, .50), (420, .014, .0032, .55), 1.16, "brown"); return dict(buf=b, joints=B.sc.joints)
OLD_H = Head((.292, .012, .312), aim(4, 24), 1.10, O0=F0["O"])
OLDFOX = dict(k=1.12, trunk=[(-.215, -.014, .098), (-.100, 0, .122), (.035, .004, .124), (.150, 0, .118)], tr=[.082, .080, .080, .082], balls=[((-.205, -.012, .092), (.096, .084, .086), None), ((.140, 0, .108), (.092, .074, .092), None)], neck=[(.170, 0, .160), (.214, .004, .226), (.262, .010, .284)], nr=[.078, .066, .054],
              fore=[(.140, .056, .112), (.108, .070, .036), (.222, .058, .024), (.290, .054, .020), (.324, .053, .011)], fr=[.050, .030, .0165, .0142, .0165], fore_r=[(.140, .056, .112), (.100, .068, .036), (.196, .050, .024), (.262, .036, .020), (.295, .030, .011)],
              hind=[(-.200, .050, .100), (-.088, .104, .082), (-.200, .116, .028), (-.112, .118, .018), (-.078, .117, .011)], hr=[.070, .044, .0175, .0140, .0165], hind_r=[(-.196, .066, .070), (-.080, .100, .040), (-.186, .128, .024), (-.092, .136, .017), (-.058, .137, .011)],
              tail=[(-.292, -.020, .070), (-.372, -.050, .052), (-.400, -.150, .054), (-.332, -.246, .054), (-.225, -.292, .036)], tlr=[.025, .042, .060, .056, .014])
@animal("FoxOld", .0066, px=2048, split=True)
def fox_old():
    s, m = fox_body(OLDFOX, OLD_H); _, paint, flow, _ = fox.raw(); O0 = A(F0["O"])
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 12, 6, 3); K = Q - O0; grey = near(K, (.035, 0, -.03), (.055, .05, .030), .6) * .45 + .35 * sstep(.05, .35, n1) * (Q[:, 0] < .16) * (Q[:, 2] > .22); g = c.mean(1)[:, None] * A([1.06, 1.0, .93]) + .06; fold = sum(near(P, (-.05, e * .10, .085), (.13, .085, .075), .4) for e in (-1, 1)) * np.clip((c.mean(1) - .27) / .33, 0, 1); c = lerp(c, c * A([.58, .43, .35]), np.clip(fold, 0, 1)); return lerp(c, g, np.clip(grey, 0, .8)), h, r
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m)
def fox_old_mesh(seed):
    """Large old fox lying on its elbows in a thick winter coat, head up."""
    B = fox_old(); b = PBuf(); B.add(b, B.mat, seed); fox_coat(b, B, seed, OLDFOX, OLD_H, (6200, .025, .0052, .26), (2300, .044, .0072, .36), (1100, .036, .0052, .42)); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# HARE
# =====================================================================================
H0 = dict(O=(.150, 0, .318), trunk=[(-.180, 0, .095), (-.085, 0, .125), (.030, 0, .195), (.085, 0, .215)], tr=[.060, .098, .068, .056], neck=[(.085, 0, .225), (.120, 0, .285)], nr=[.046, .037], fore=[(.080, .034, .175), (.072, .037, .110), (.096, .033, .030), (.120, .033, .010)], fr=[.032, .0190, .0125, .013],
          hind=[(-.075, .062, .125), (-.010, .066, .085), (-.125, .068, .018), (.030, .074, .0155), (.055, .074, .0125)], hr=[.075, .050, .022, .016, .013], ear=[(-.018, .016, .024), (-.034, .026, .080), (-.056, .034, .135), (-.078, .036, .172)], er=[.0130, .0185, .0170, .0040])
def harehead(s, H, ke=1.):
    k, M = H.k, H.M; B_ = lambda p, r, kk, **o: s.ball(H(*p), A(r) * k, kk * k, R=M, **o); B_((0, 0, 0), (.046, .034, .036), .02); B_((.034, 0, -.012), (.032, .0245, .026), .02); B_((.0585, 0, -.0095), (.0105, .0085, .0075), .006); s.both(lambda e: B_((.048, e * .010, -.020), (.0135, .0115, .0120), .006)); s.bone(H(.018, 0, -.030), H(.046, 0, -.034), .0125 * k, .0070 * k, .006 * k); s.both(lambda e: hlids(s, H, (.0125, e * .0282, .0070), .0088 * k * ke, (.36, e * .92, .10), 1.05 if ke == 1 else 1.15))
def hare_body(p, H, ke=1.):
    s = Sculpt(); k = p["k"]; m = Repose(); s.chain(p["trunk"], p["tr"], .03 * k, .88, n=12); [s.ball(c, r, .03 * k, R=R) for c, r, R in p["balls"]]; s.chain(p["neck"], p["nr"], .03 * k, .92, n=4); harehead(s, H, ke); m.head(H, (-.020, 0, 0), (.055, 0, -.012), .031, 1.4); m.chain(p["trunk"], H0["trunk"], p["tr"], H0["tr"]); m.chain(p["neck"], H0["neck"], p["nr"], H0["nr"]); J = {}
    for e in (-1, 1):
        E, E0 = side(p["ear"], e), A(H0["O"]) + side(H0["ear"], e); fc = A(p["earface"], float) * A([1, e, 1]); s.chain(E, p["er"], .010 * k, .36, fc, n=9); q = E[1] + unit(fc) * p["er"][1] * .52; u = unit(E[2] - E[0]); R = np.stack([unit(fc), np.cross(u, unit(fc)), u], 1); s.ball(q + (E[2] - E[1]) * .3, A([.0070, .0085, .046 * p["earhole"]]) * k, .006 * k, R=R, neg=True); web(s, E, p["er"], .010 * k, .36, fc, 9); m.chain(E, E0, p["er"], H0["er"], ref=fc, ref0=(.72, e * .66, .20), gain=1.1)
        F, G = side(p["fore"] if e > 0 else p.get("fore_r", p["fore"]), e), side(p["hind"] if e > 0 else p.get("hind_r", p["hind"]), e); leg(s, F[:3], p["fr"][:3], .02 * k, n=8); d = unit(F[3] - F[2]); s.bone(F[2], F[3], .0125 * k, .0100 * k, .008 * k, .95); a = unit(np.cross(d, Z) if abs(d[2]) < .9 else Y); [s.ball(F[3] + d * .006 * k + a * t * k, A([.0095, .0095, .0095]) * .75 * k, .003 * k) for t in (-.008, 0, .008)]; m.chain(F, side(H0["fore"], e), p["fr"], H0["fr"])
        s.ball(p["thigh"][0] * A([1, e, 1]), p["thigh"][1], .025 * k, R=p["thigh"][2]); s.chain(G[:3], p["hr"][:3], .02 * k, n=8); s.bone(G[2], G[3], p["hr"][2] * .80, p["hr"][3] * .95, .012 * k); [s.ball(G[4] + A([-.002, t * k, 0]), A([.016, .0068, .0115]) * k, .005 * k) for t in (-.0105, 0, .0105)]; m.chain(G, side(H0["hind"], e), p["hr"], H0["hr"])
        if e > 0: J.update(shoulder_l=F[0], elbow_l=F[1], wrist_l=F[2], hip_l=G[0], knee_l=G[1], heel_l=G[2], ear_l=E[0])
    s.ball(p["scut"][0], p["scut"][1], .012 * k); m.chain([p["scut"][0] + A(p["scut"][2]) * .5, p["scut"][0] - A(p["scut"][2]) * .5], [(-.185, 0, .086), (-.215, 0, .083)], [p["scut"][1][1]] * 2, [.028] * 2, gain=1.05); s.joint(pelvis=p["trunk"][0], spine=p["trunk"][2], chest=p["trunk"][3], neck=p["neck"][1], head=H(-.01, 0, 0), jaw=H(.015, 0, -.028), tail=p["scut"][0], **J); return s, m
def hare_coat(b, B, seed, H, body, scut, ke=1.):
    m, k = B.o["m"], H.k; eyes(b, B, "brown", seed)
    n, L, w, li = body; locks(b, B, B.mat, seed + 1, n, L, w, li, B.flow, m.place(lambda Q: ((Q[:, 2] > .035) & (Q[:, 2] < .30)) * 1.)); n, L, w, li = scut; locks(b, B, B.mat, seed + 2, n, L, w, li, m.flow(lambda P, N: N + BACK * .4), m.place(lambda Q: near(Q, (-.203, 0, .083), (.036, .030, .032), .2)))
    for e in (-1, 1): [rod(b, H(.052, e * (.012 + .001 * i), -.018 - .002 * i), H(.040 - .008 * i, e * (.052 + .005 * i), -.014 - .010 * i), .00028 * k, HORN, seed, 4) for i in range(5)]
LEV_H = Head((.078, 0, .062), aim(14), .76, muz=(.030, .86), O0=H0["O"])
LEV = dict(k=.55, trunk=[(-.074, 0, .036), (-.034, 0, .050), (.014, 0, .052), (.044, 0, .046)], tr=[.032, .042, .038, .031], balls=[((-.046, 0, .042), (.048, .041, .040), None)], neck=[(.044, 0, .050), (.064, 0, .058)], nr=[.031, .027],
           ear=[(.066, .011, .082), (.044, .020, .101), (.016, .027, .114), (-.016, .031, .118)], er=[.0090, .0128, .0116, .0028], earface=(.10, .86, .50), earhole=.50, fore=[(.040, .024, .040), (.030, .029, .018), (.056, .025, .0085), (.082, .024, .0070)], fr=[.020, .013, .0080, .0080],
           hind=[(-.044, .032, .044), (-.004, .043, .030), (-.066, .042, .011), (.004, .046, .0095), (.018, .046, .0072)], hr=[.032, .024, .0125, .0100, .0085], thigh=(A([-.036, .031, .036]), (.040, .021, .034), None), scut=(A([-.110, 0, .028]), (.014, .012, .013), (.014, 0, .003)))
@animal("Leveret", .0030)
def leveret():
    s, m = hare_body(LEV, LEV_H, 1.18); _, paint, flow, _ = hare.raw(); O0 = A(H0["O"])
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 60, 5, 3); K = Q - O0; hd = near(K, (.02, 0, 0), (.06, .045, .05), .3); c = lerp(c, c * A([.86, .80, .74]) * (1 + .25 * n1)[:, None], (1 - hd) * .8); c = eyepaint(c, K, (.0125, .0290, .0068), .0088, ring=(.55, .47, .38)); c = over(c, (.70, .66, .59), near(K, (.034, 0, .034), (.012, .006, .010), .3) * .85); return c, h, r
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=9)
def leveret_mesh(seed):
    """Leveret pressed flat into the grass, ears on its back."""
    B = leveret(); b = PBuf(); B.add(b, B.mat, seed); hare_coat(b, B, seed, LEV_H, (4200, .0105, .0026, .36), (200, .012, .0026, .55), 1.18); return dict(buf=b, joints=B.sc.joints)
BIG_H = Head((.092, .006, .560), aim(2, 12), 1.12, O0=H0["O"]); _e = lambda x, y, z: BIG_H(x, y, z)
BIGHARE = dict(k=1.12, trunk=[(-.082, 0, .120), (-.066, 0, .225), (-.014, 0, .345), (.028, 0, .430)], tr=[.074, .092, .080, .062], balls=[((-.074, 0, .165), (.082, .080, .108), None), ((.026, 0, .385), (.058, .058, .070), None)], neck=[(.034, 0, .448), (.066, .003, .520)], nr=[.054, .043],
               ear=[_e(-.018, .016, .024), _e(-.040, .030, .085), _e(-.050, .046, .145), _e(-.052, .058, .186)], er=[.0146, .0207, .0190, .0044], earface=(.78, .58, .16), earhole=1., fore=[(.050, .038, .400), (.062, .050, .318), (.112, .036, .282), (.134, .032, .246)], fore_r=[(.050, .038, .400), (.054, .050, .312), (.102, .036, .262), (.114, .032, .224)], fr=[.036, .0213, .0140, .0140],
               hind=[(-.064, .062, .160), (.036, .080, .122), (-.108, .080, .028), (.066, .086, .019), (.096, .086, .0135)], hr=[.072, .046, .0230, .0180, .0150], thigh=(A([-.034, .064, .138]), (.086, .042, .080), rot("y", math.radians(18))), scut=(A([-.168, 0, .082]), (.034, .028, .031), (.030, 0, .012)))
@animal("HareBig", .0064)
def hare_big():
    s, m = hare_body(BIGHARE, BIG_H); _, paint, flow, _ = hare.raw(); return s, m.paint(paint), m.flow(flow), dict(m=m)
def hare_big_mesh(seed):
    """Large hare standing on its hind legs, looking out."""
    B = hare_big(); b = PBuf(); B.add(b, B.mat, seed); hare_coat(b, B, seed, BIG_H, (6000, .019, .0044, .24), (400, .024, .0047, .55)); return dict(buf=b, joints=B.sc.joints)
