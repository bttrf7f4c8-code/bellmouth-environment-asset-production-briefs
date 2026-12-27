"""Goats and pack animals of Batch_040: kid and foal (ORRA-0935, 0936), old billy and large pack beast with its load (ORRA-1435, 1436)."""
from beasts_fur import *
from orra_animals import pack_saddle

def hoofed(s, c, M, r, h, k=1.):
    """Cloven hoof under the point c on the ground, tilted by the frame M."""
    c = A(c, float); o = lambda *p: c + M @ A(p); s.bone(o(0, 0, h), o(r * .25, 0, r * .35), r * .78, r * .95, .012 * k, .95, M[:, 1]); s.ball(o(r * .20, 0, -r * .30), (r * 2.4, r * 2.4, r * .30), .003 * k, R=M, neg=True); return s.ball(o(r * 1.25, 0, r * .3), (r * 1.1, r * .10, r * 1.6), .004 * k, R=M, neg=True)
# =====================================================================================
# GOAT
# =====================================================================================
_gM = aim(62)
G0 = dict(O=(.605, 0, .215), trunk=[(-.33, 0, .640), (-.12, 0, .635), (.10, 0, .632), (.27, 0, .640)], tr=[.118, .130, .138, .118], neck=[(.29, 0, .650), (.42, 0, .545), (.525, 0, .395), (.580, 0, .270)], nr=[.105, .083, .064, .056],
          fore=[(.240, .078, .560), (.205, .086, .415), (.232, .080, .235), (.226, .078, .075), (.240, .078, 0)], fr=[.070, .040, .0180, .0160, .0200], hind=[(-.350, .072, .590), (-.285, .092, .430), (-.402, .082, .285), (-.382, .080, .075), (-.368, .080, 0)], hr=[.105, .060, .0190, .0160, .0200], tail=[(-.440, 0, .690), (-.482, 0, .690), (-.515, 0, .655)], tlr=[.020, .022, .010])
def goathead(s, H, ke=1., ears=1.):
    k, M = H.k, H.M; B_ = lambda p, r, kk, **o: s.ball(H(*p), A(r) * k, kk * k, R=M, **o); b_ = lambda p, q, ra, rb, kk, sq=1.: s.bone(H(*p), H(*q), ra * k, rb * k, kk * k, sq, M[:, 1])
    B_((-.01, 0, .004), (.078, .050, .062), .03); b_((.03, 0, .000), (.150, 0, -.012), .044, .0285, .03, .82); B_((.160, 0, -.014), (.030, .027, .030), .015); b_((.02, 0, -.040), (.135, 0, -.036), .022, .016, .015); s.both(lambda e: B_((.178, e * .0125, .001), (.0065, .0045, .0055), .005, neg=True))
    for e in (-1, 1): P = GEAR(H, e, ears); s.chain(P, A([.019, .023, .006]) * k * (.6 + .4 * ears), .012 * k, .40, H.dir(.75, e * .2, .6), n=6); s.ball((P[0] + 2 * P[1]) / 3 + (P[2] - P[0]) * .12 + H.dir(.50, 0, .85) * .012 * k, A([.012, .026, .010]) * k, .006 * k, R=M, neg=True); web(s, P, A([.019, .023, .006]) * k * (.6 + .4 * ears), .012 * k, .40, H.dir(.75, e * .2, .6), 6); hlids(s, H, (.018, e * .0455, .024), .0125 * k * ke, (.25, e * .95, .18), 1. if ke == 1 else 1.12)
def GEAR(H, e, f=1.): return [H(-.045 - .025 * f * t, e * (.046 + .042 * f * t), .018 - (.008 * t + .004 * t * t) * f) for t in (0, 1., 1.9)]
def goat_body(p, H, ke=1., ears=1.):
    s = Sculpt(); k = p["k"]; m = Repose(); s.chain(p["trunk"], p["tr"], .05 * k, .84, n=12); [s.ball(c, r, .05 * k, R=R) for c, r, R in p["balls"]]; s.chain(p["neck"], p["nr"], .05 * k, .82, n=10); goathead(s, H, ke, ears); m.head(H, (-.015, 0, 0), (.155, 0, -.014), .045, 1.45); O0, M0 = A(G0["O"]), _gM; J = {}
    m.chain(p["trunk"], G0["trunk"], p["tr"], G0["tr"]); m.chain(p["neck"], G0["neck"], p["nr"], G0["nr"])
    for e in (-1, 1): m.chain(GEAR(H, e, ears), [O0 + M0 @ A(q) for q in ((-.045, e * .046, .018), (-.070, e * .088, .010), (-.088, e * .126, -.006))], A([.019, .023, .010]) * H.k, [.019, .023, .010], ref=H.dir(.75, e * .2, .6), ref0=M0 @ A([.75, e * .2, .6]))
    for nm, r in (("fore", "fr"), ("hind", "hr")):
        for e, L in spread_legs(p, nm).items():
            leg(s, L[:4], p[r][:4], .05 * k, n=11); a = unit(L[3] - L[2]); s.ball(L[2] + A([.002 if nm == "fore" else -.010, 0, .005]) * k, A([.0265, .0215, .031]) * k, .014 * k); s.ball(L[3] + A([0, 0, .013]) * k, A([.0215, .0195, .022]) * k, .012 * k); M = p.get("hoofM", {}).get((nm, e), np.eye(3)); hoofed(s, L[4], M, p["hoof"][0], p["hoof"][1], k); m.chain(L, side(G0[nm], e), p[r], G0[r])
            if e > 0: J.update({f"{nm}_{q}_l": L[i] for i, q in enumerate(("root", "mid", "low", "fetlock"))})
    s.chain(p["tail"], p["tlr"], .02 * k, .7, n=5); m.chain(p["tail"], G0["tail"], p["tlr"], G0["tlr"]); s.joint(pelvis=p["trunk"][0], spine=p["trunk"][1], chest=p["trunk"][3], neck_1=p["neck"][0], neck_2=p["neck"][2], head=H(-.02, 0, 0), jaw=H(.01, 0, -.035), tail=p["tail"][0], ear_l=H(-.045, .046, .018), **J); return s, m
KID_H = Head((.236, .006, .520), aim(26, 16), .66, muz=(.050, .74), O0=G0["O"], M0=_gM)
KID = dict(k=.55, trunk=[(-.132, 0, .352), (-.050, 0, .360), (.040, 0, .356), (.108, 0, .358)], tr=[.056, .062, .064, .056], balls=[((-.010, 0, .330), (.105, .052, .058), None), ((.108, 0, .322), (.044, .044, .060), None), ((-.136, 0, .344), (.050, .050, .060), None)], neck=[(.116, 0, .366), (.160, 0, .425), (.196, .002, .478), (.222, .005, .506)], nr=[.050, .038, .033, .033],
           fore=[(.104, .036, .318), (.090, .042, .235), (.104, .040, .130), (.101, .039, .040), (.108, .039, 0)], fore_r=[(.104, .036, .318), (.080, .042, .236), (.084, .046, .130), (.070, .050, .040), (.076, .051, 0)], fr=[.036, .0235, .0125, .0102, .0118], hind=[(-.142, .034, .320), (-.108, .046, .240), (-.170, .044, .150), (-.160, .046, .040), (-.153, .047, 0)], hind_r=[(-.142, .034, .320), (-.120, .048, .240), (-.190, .046, .150), (-.188, .049, .040), (-.181, .050, 0)], hr=[.050, .032, .0132, .0104, .0118],
           hoof=(.0128, .030), tail=[(-.182, 0, .378), (-.206, 0, .398), (-.226, 0, .396)], tlr=[.011, .012, .006])
@animal("GoatKid", .0062, split=True)
def goat_kid():
    s, m = goat_body(KID, KID_H, 1.28, 1.05); _, paint, flow, o = goat.raw()
    def extra(P, N, Q, c, h, r, st, cl):
        n1 = fbm3(P * 9, 7, 3); K = (Q - A(G0["O"])) @ _gM; hd = sstep(1.12, .78, np.linalg.norm(K / A([.26, .16, .14]), axis=1)); y = np.abs(P[:, 1]); pale = shades(.5 + .4 * n1 + .5 * (cl - .5), (.44, .40, .345), (.60, .56, .49), (.71, .675, .60)); coat = shades(.5 + .45 * n1 + .5 * (cl - .5), (.255, .205, .165), (.365, .300, .245), (.470, .400, .330)); low = sstep(.235, .150, P[:, 2]); c = lerp(c, lerp(coat, A([.200, .165, .140]) + 0 * coat, low * .7), (1 - hd) * .92); spot = sstep(.02, .10, fbm3(P * 7.5 + 3, 31, 2) + .20 * sstep(.30, .40, P[:, 2]) - .13) * (1 - hd) * sstep(.20, .27, P[:, 2]); c = lerp(c, pale, spot * .92); c = eyepaint(c, K, (.018, .0475, .024), .0128, ring=(.60, .55, .48)); return nosepaint(c, h * .8, r, K, (.190, 0, .000), (.014, .020, .012), (.22, .155, .14))
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=10)
def goat_kid_mesh(seed):
    """Kid, a few weeks old: long legs, two horn buds, spotted coat."""
    B = goat_kid(); b = PBuf(); B.add(b, B.mat, seed); m, H = B.o["m"], KID_H; k = H.k; eyes(b, B, "brown", seed)
    for e in (-1, 1): horn(b, [H(-.030, e * .024, .046), H(-.040, e * .029, .066), H(-.054, e * .035, .080)], (.0105, .0042), seed + e, 10, .0006, 5)
    locks(b, B, B.mat, seed + 1, 4600, m.place(lambda Q: .013 + .006 * sstep(.62, .50, Q[:, 2])), .0044, .22, B.flow, m.place(lambda Q: ((Q[:, 2] > .30) & (Q[:, 0] < .52)) * 1.)); locks(b, B, B.mat, seed + 2, 120, .020, .0042, .35, m.flow(lambda P, N: BACK * .5 + DOWN + 0 * P), m.place(lambda Q: near(Q, (-.49, 0, .675), (.05, .04, .05), .2)), mid=True); return dict(buf=b, joints=B.sc.joints)
BIL_H = Head((.560, .020, 1.150), aim(34, 20), 1.20, O0=G0["O"], M0=_gM)
BILLY = dict(k=1.2, trunk=[(-.400, 0, .785), (-.145, 0, .765), (.120, 0, .775), (.325, 0, .795)], tr=[.146, .162, .176, .152], balls=[((-.02, 0, .685), (.29, .146, .155), None), ((.300, 0, .690), (.125, .118, .165), None), ((-.395, 0, .755), (.138, .132, .150), None), ((.270, 0, .905), (.120, .050, .055), None)], neck=[(.340, 0, .830), (.430, .004, .930), (.495, .010, 1.030), (.535, .016, 1.110)], nr=[.146, .118, .094, .078],
             fore=[(.300, .098, .690), (.255, .108, .508), (.290, .100, .288), (.282, .098, .092), (.299, .098, 0)], fore_r=[(.300, .098, .690), (.240, .108, .508), (.236, .104, .288), (.212, .104, .092), (.229, .104, 0)], fr=[.088, .050, .0235, .0205, .0250], hind=[(-.425, .090, .720), (-.340, .116, .525), (-.482, .104, .348), (-.458, .102, .092), (-.441, .102, 0)], hind_r=[(-.425, .090, .720), (-.365, .116, .525), (-.540, .104, .348), (-.528, .104, .092), (-.511, .104, 0)], hr=[.128, .074, .0245, .0205, .0250],
             hoof=(.0255, .064), tail=[(-.530, 0, .845), (-.585, 0, .850), (-.630, 0, .810)], tlr=[.025, .027, .012])
@animal("GoatBilly", .0125, px=2048, split=True)
def goat_billy():
    s, m = goat_body(BILLY, BIL_H); _, paint, flow, _ = goat.raw()
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 5, 9, 3); K = (Q - A(G0["O"])) @ _gM; hd = sstep(1.12, .78, np.linalg.norm(K / A([.26, .16, .14]), axis=1)); mane = sstep(.10, .34, Q[:, 0] + .10 * n1) * (1 - hd) * (Q[:, 2] > .30); c = over(c, (.170, .148, .135), mane * .72); c = over(c, (.62, .585, .52), sstep(.02, .10, -Q[:, 0] - .02 + .10 * n1) * sstep(-.36, -.28, Q[:, 0]) * sstep(.36, .46, Q[:, 2]) * .55); return c, h, r
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=16)
def goat_billy_mesh(seed):
    """Old billy, head up, with long swept-back horns, neck mane and beard."""
    B = goat_billy(); b = PBuf(); B.add(b, B.mat, seed); m, H = B.o["m"], BIL_H; k = H.k; eyes(b, B, "amber", seed)
    for e in (-1, 1): horn(b, [H(-.030, e * .025, .036), H(-.058, e * .036, .125), H(-.120, e * .066, .205), H(-.210, e * .118, .232), H(-.292, e * .180, .200), H(-.335, e * .236, .135)], (.0315, .0046), seed + e, 16, .0019, 42, .80)
    locks(b, B, B.mat, seed + 1, 6800, m.place(lambda Q: .046 + .060 * sstep(.62, .50, Q[:, 2])), .0125, .16, B.flow, m.place(lambda Q: ((Q[:, 2] > .40) & (Q[:, 0] < .52)) * (.35 + sstep(.66, .52, Q[:, 2]))), mid=True, sag=.22)
    locks(b, B, B.mat, seed + 2, 900, .105, .0135, .22, m.flow(lambda P, N: BACK * .4 + DOWN + 0 * P), m.place(lambda Q: near(Q, (.38, 0, .575), (.17, .11, .14), .35) * (Q[:, 2] > .36)), mid=True, sag=.26); locks(b, B, B.mat, seed + 5, 420, .070, .012, .38, m.flow(lambda P, N: BACK * .8 + A([0, 0, .5]) + 0 * P), m.place(lambda Q: near(Q, (.08, 0, .78), (.45, .035, .06), .3) + 1.5 * near(Q, (.42, 0, .64), (.16, .030, .10), .3)), mid=True, sag=.10, nw=.6)
    locks(b, B, B.mat, seed + 3, 460, .175, .0100, .06, lambda P, N: DOWN - H.dir(.30, 0, 0) * A([1, 1, 0]) + 0 * P, m.place(lambda Q: near((Q - A(G0["O"])) @ _gM, (.070, 0, -.058), (.045, .022, .014), .3)), mid=True, sag=.04, nw=.2, free=1.); locks(b, B, B.mat, seed + 4, 220, .075, .011, .25, m.flow(lambda P, N: BACK * .5 + DOWN + 0 * P), m.place(lambda Q: near(Q, (-.49, 0, .675), (.05, .04, .05), .2)), mid=True, sag=.1, nw=.4); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# PACK ANIMAL
# =====================================================================================
_pM = aim(38)
P0 = dict(O=(.925, 0, 1.372), trunk=[(-.56, 0, .990), (-.20, 0, 1.005), (.15, 0, 1.020), (.45, 0, 1.030)], tr=[.222, .245, .260, .225], neck=[(.46, 0, 1.070), (.66, 0, 1.200), (.84, 0, 1.330)], nr=[.205, .165, .135],
          fore=[(.425, .132, .880), (.375, .150, .655), (.415, .140, .390), (.405, .136, .120), (.428, .136, 0)], fr=[.128, .084, .0500, .0430, .056], hind=[(-.570, .125, .930), (-.470, .155, .690), (-.665, .142, .465), (-.632, .138, .120), (-.606, .138, 0)], hr=[.180, .110, .0530, .0440, .056], tail=[(-.760, 0, 1.090), (-.840, 0, 1.000), (-.870, 0, .820), (-.862, 0, .600)], tlr=[.040, .030, .024, .030])
def PEAR(H, e, f=1.): return [H(*(A([-.085, e * .085, .035]) + A(d) * f * A([1, e, 1]))) for d in ((0, 0, 0), (-.045, .080, -.035), (-.075, .140, -.095))]
def packhead(s, H, ke=1., ears=1.):
    k, M = H.k, H.M; B_ = lambda p, r, kk, **o: s.ball(H(*p), A(r) * k, kk * k, R=M, **o); b_ = lambda p, q, ra, rb, kk, sq=1.: s.bone(H(*p), H(*q), ra * k, rb * k, kk * k, sq, M[:, 1])
    B_((-.02, 0, .005), (.138, .095, .112), .05); b_((.05, 0, -.005), (.255, 0, -.020), .082, .058, .05, .86); B_((.285, 0, -.024), (.058, .062, .060), .03); b_((.03, 0, -.075), (.250, 0, -.066), .042, .030, .03); s.both(lambda e: B_((.322, e * .031, .008), (.013, .009, .012), .010, neg=True)); B_((-.05, 0, .098), (.075, .060, .035), .04)
    for e in (-1, 1): P = PEAR(H, e, ears); s.chain(P, A([.034, .042, .010]) * k, .025 * k, .38, H.dir(.80, e * .15, .5), n=6); s.ball(P[1] * .85 + P[0] * .15 + H.dir(.62, 0, .78) * .022 * k, A([.022, .050, .020]) * k, .012 * k, R=M, neg=True); web(s, P, A([.034, .042, .010]) * k, .025 * k, .38, H.dir(.80, e * .15, .5), 6); hlids(s, H, (.030, e * .0845, .036), .0195 * k * ke, (.30, e * .94, .12), 1. if ke == 1 else 1.12)
def pack_body(p, H, ke=1., ears=1.):
    s = Sculpt(); k = p["k"]; m = Repose(); s.chain(p["trunk"], p["tr"], .08 * k, .84, n=12); [s.ball(c, r, .09 * k, R=R) for c, r, R in p["balls"]]; s.chain(p["neck"], p["nr"], .08 * k, .76, n=9); packhead(s, H, ke, ears); O0, M0 = A(P0["O"]), _pM; m.head(H, (-.03, 0, 0), (.285, 0, -.024), .080, 1.45); J = {}; m.chain(p["trunk"], P0["trunk"], p["tr"], P0["tr"]); m.chain(p["neck"], P0["neck"], p["nr"], P0["nr"]); H0_ = Head(O0, M0)
    for e in (-1, 1): m.chain(PEAR(H, e, ears), PEAR(H0_, e), A([.034, .042, .016]) * H.k, [.034, .042, .016], ref=H.dir(.80, e * .15, .5), ref0=M0 @ A([.80, e * .15, .5]))
    for nm, r in (("fore", "fr"), ("hind", "hr")):
        for e, L in spread_legs(p, nm).items():
            leg(s, L[:4], p[r][:4], .08 * k, n=11); s.ball(L[2] + A([.003 if nm == "fore" else -.011, 0, .006]) * k, A([.056, .047, .061]) * k, .03 * k); M = p.get("hoofM", {}).get((nm, e), np.eye(3)); s.ball(L[3] + M @ A([0, 0, .022]) * k, A([.050, .047, .046]) * k, .025 * k, R=M); hoofed(s, L[4], M, p["hoof"][0], p["hoof"][1], k); m.chain(L, side(P0[nm], e), p[r], P0[r])
            if e > 0: J.update({f"{nm}_{q}_l": L[i] for i, q in enumerate(("root", "mid", "low", "fetlock"))})
    s.chain(p["tail"], p["tlr"], .04 * k, 1., n=9); m.chain(p["tail"], P0["tail"], p["tlr"], P0["tlr"]); s.joint(pelvis=p["trunk"][0], spine=p["trunk"][1], chest=p["trunk"][3], neck_1=p["neck"][0], neck_2=p["neck"][1], head=H(-.05, 0, 0), jaw=H(.02, 0, -.06), tail_1=p["tail"][0], tail_2=p["tail"][2], ear_l=H(-.085, .085, .035), **J); return s, m
FOAL_H = Head((.462, -.010, .985), aim(34, -14), .64, muz=(.070, .74), O0=P0["O"], M0=_pM)
FOAL = dict(k=.60, trunk=[(-.262, 0, .700), (-.095, 0, .712), (.080, 0, .718), (.215, 0, .722)], tr=[.108, .116, .122, .108], balls=[((-.015, 0, .665), (.200, .098, .105), None), ((.205, 0, .650), (.082, .080, .108), None), ((-.268, 0, .690), (.094, .094, .112), None), ((.170, 0, .812), (.090, .036, .040), None)], neck=[(.225, 0, .738), (.335, -.003, .842), (.420, -.007, .938)], nr=[.102, .080, .068],
            fore=[(.200, .064, .640), (.174, .072, .478), (.196, .068, .280), (.190, .066, .082), (.202, .066, 0)], fore_r=[(.200, .064, .640), (.182, .072, .478), (.222, .070, .280), (.232, .070, .082), (.244, .070, 0)], fr=[.064, .043, .0265, .0222, .0285], hind=[(-.272, .060, .668), (-.222, .076, .505), (-.322, .070, .340), (-.305, .068, .082), (-.292, .068, 0)], hind_r=[(-.272, .060, .668), (-.212, .076, .505), (-.296, .072, .340), (-.272, .072, .082), (-.259, .072, 0)], hr=[.088, .055, .0282, .0226, .0285],
            hoof=(.0300, .054), tail=[(-.358, 0, .770), (-.402, 0, .725), (-.420, 0, .640), (-.416, 0, .540)], tlr=[.020, .016, .013, .016])
@animal("PackFoal", .0106, px=2048, split=True)
def pack_foal():
    s, m = pack_body(FOAL, FOAL_H, 1.22, .95); _, paint, flow, _ = packbeast.raw()
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 6, 8, 3); K = (Q - A(P0["O"])) @ _pM; hd = sstep(1.12, .80, np.linalg.norm(K / A([.42, .27, .24]), axis=1)); wool = shades(.5 + .4 * n1 + .5 * (cl - .5), (.300, .235, .185), (.430, .345, .275), (.530, .440, .355)); c = lerp(c, wool, (1 - .75 * hd) * (Q[:, 2] > .115) * .62); c = eyepaint(c, K, (.030, .0880, .036), .0198, ring=(.47, .405, .34)); return nosepaint(c, h, r, K, (.336, 0, .004), (.028, .046, .024), (.225, .165, .15))
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=12)
def pack_foal_mesh(seed):
    """Foal of the pack animal: leggy, woolly, short upright mane, no horns yet."""
    B = pack_foal(); b = PBuf(); B.add(b, B.mat, seed); m, H = B.o["m"], FOAL_H; k = H.k; eyes(b, B, "brown", seed); hd = lambda Q: (Q - A(P0["O"])) @ _pM
    for e in (-1, 1): horn(b, [H(-.045, e * .046, .098), H(-.052, e * .062, .122), H(-.054, e * .080, .136)], (.0125, .0055), seed + e, 12, .0008, 4)
    locks(b, B, B.mat, seed + 1, 5600, m.place(lambda Q: .028 + .016 * sstep(.95, .78, Q[:, 2])), .0085, .24, B.flow, m.place(lambda Q: ((Q[:, 2] > .55) & (Q[:, 0] < .80)) * 1.), mid=True, sag=.12); locks(b, B, B.mat, seed + 2, 520, .042, .0085, 1.1, m.flow(lambda P, N: BACK * .25 + A([0, 0, 1.]) + 0 * P), m.place(lambda Q: near(Q, (.62, 0, 1.36), (.34, .035, .22), .3) * (Q[:, 2] > 1.2) * (Q[:, 0] < .92)), mid=True, nw=.6)
    locks(b, B, B.mat, seed + 3, 110, .040, .008, .40, lambda P, N: H.dir(1., 0, .1) + 0 * P, m.place(lambda Q: near(hd(Q), (-.055, 0, .115), (.050, .055, .035), .3)), mid=True, sag=.12, nw=.6); locks(b, B, B.mat, seed + 5, 220, .060, .0095, .16, m.flow(lambda P, N: BACK * .12 + DOWN + 0 * P), m.place(lambda Q: (arclen(Q, P0["tail"])[0] > .06) * (Q[:, 0] < -.80) * 1.), mid=True, sag=.05); return dict(buf=b, joints=B.sc.joints)
OX_H = Head((1.085, .030, 1.150), aim(56, 16), 1.13, O0=P0["O"], M0=_pM)
_tilt = aim(24)
OX = dict(k=1.14, trunk=[(-.640, 0, 1.120), (-.225, 0, 1.140), (.175, 0, 1.165), (.515, 0, 1.180)], tr=[.255, .284, .302, .262], balls=[((-.03, 0, 1.000), (.485, .262, .262), None), ((.410, 0, 1.425), (.225, .096, .105), None), ((.490, 0, 1.010), (.196, .190, .232), None), ((-.660, 0, 1.115), (.218, .224, .246), None)], neck=[(.530, 0, 1.205), (.770, .008, 1.235), (.985, .020, 1.215)], nr=[.240, .198, .158],
          fore=[(.485, .150, 1.000), (.430, .172, .745), (.474, .160, .445), (.462, .156, .137), (.488, .156, 0)], fore_r=[(.485, .150, 1.000), (.410, .172, .745), (.420, .162, .445), (.392, .160, .137), (.418, .160, 0)], fr=[.146, .098, .0580, .0500, .064], hind=[(-.650, .142, 1.050), (-.520, .176, .800), (-.690, .164, .520), (-.547, .156, .186), (-.610, .156, .038)], hind_r=[(-.650, .142, 1.050), (-.545, .176, .785), (-.765, .162, .528), (-.728, .158, .137), (-.698, .158, 0)], hr=[.205, .126, .0610, .0510, .064], hoofM={("hind", 1): _tilt},
          hoof=(.0665, .114), tail=[(-.868, 0, 1.240), (-.950, 0, 1.130), (-.985, .012, .920), (-.975, .030, .660)], tlr=[.046, .034, .027, .034])
@animal("PackOx", .0190, px=2048, split=True)
def pack_ox():
    s, m = pack_body(OX, OX_H); _, paint, flow, _ = packbeast.raw()
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 2.6, 12, 3); K = (Q - A(P0["O"])) @ _pM; hd = sstep(1.12, .80, np.linalg.norm(K / A([.42, .27, .24]), axis=1)); c = c * (1 - .20 * (1 - hd))[:, None]; c = over(c, (.50, .455, .395), sstep(.055, .0, np.abs(P[:, 1]) + .02 * n1) * sstep(1.05, 1.20, Q[:, 2]) * (Q[:, 0] < .35) * .6); c = over(c, (.56, .52, .455), hd * sstep(.02, .20, n1 + .30 * (K[:, 0] > .10)) * .30); return c, h, r
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=16)
def pack_ox_mesh(seed):
    """Large old pack animal at rest: head low, one hind leg eased, wide horns, long coat."""
    B = pack_ox(); b = PBuf(); B.add(b, B.mat, seed); m, H = B.o["m"], OX_H; k = H.k; hd = lambda Q: (Q - A(P0["O"])) @ _pM; dn = lambda q: m.flow(lambda P, N: BACK * q + DOWN + 0 * P); eyes(b, B, "brown", seed)
    for e in (-1, 1): horn(b, [H(-.045, e * .050, .092), H(-.070, e * .130, .150), H(-.070, e * .240, .165), H(-.015, e * .330, .130), H(.070, e * .365, .095), H(.140, e * .350, .110)], (.0350, .0070), seed + e, 16, .0022, 18, .75)
    locks(b, B, B.mat, seed + 1, 5600, m.place(lambda Q: .080 + .085 * sstep(.95, .78, Q[:, 2])), .0205, .13, B.flow, m.place(lambda Q: ((Q[:, 2] > .62) & (Q[:, 0] < .80)) * (.4 + sstep(1.02, .80, Q[:, 2]))), mid=True, sag=.25)
    locks(b, B, B.mat, seed + 2, 1200, .180, .0190, .55, m.flow(lambda P, N: BACK * .55 + N * A([0, 1.6, 0]) + A([0, .9, 0]) * np.sign(P[:, 1:2]) + DOWN * .3), m.place(lambda Q: near(Q, (.62, 0, 1.36), (.34, .055, .22), .3) * (Q[:, 2] > 1.2) * (Q[:, 0] < .92)), mid=True, sag=.14, nw=.6); locks(b, B, B.mat, seed + 3, 260, .150, .018, .40, lambda P, N: H.dir(1., 0, .1) + 0 * P, m.place(lambda Q: near(hd(Q), (-.055, 0, .115), (.050, .055, .035), .3)), mid=True, sag=.12, nw=.6)
    locks(b, B, B.mat, seed + 4, 640, .100, .015, .20, dn(.1), m.place(lambda Q: ((Q[:, 2] > .125) & (Q[:, 2] < .27) & (Q[:, 0] < .6)) * 1.), mid=True, sag=.1); locks(b, B, B.mat, seed + 5, 320, .22, .020, .10, dn(.12), m.place(lambda Q: (arclen(Q, P0["tail"])[0] > .20) * (Q[:, 0] < -.80) * 1.), mid=True, sag=.05); locks(b, B, B.mat, seed + 6, 260, .150, .017, .08, dn(.35), m.place(lambda Q: near(hd(Q), (.06, 0, -.105), (.10, .035, .025), .3)), mid=True, sag=.05, nw=.2, free=1.); return dict(buf=b, joints=B.sc.joints)
