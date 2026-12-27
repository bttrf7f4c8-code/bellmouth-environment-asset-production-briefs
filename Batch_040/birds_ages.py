"""Birds of Batch_040: downy young (ORRA-0921 to 0924) and full-grown birds in other resting poses (ORRA-1421 to 1424)."""
from pose_base import *
from orra_birds import *
from orra_birds import pitch

class Place:
    """Moves parts of the neutral bird: p -> C + k M (p - c0)."""
    def __init__(s, C, k, M, c0): s.C, s.k, s.M, s.c0 = A(C, float), k, M, A(c0, float)
    def __call__(s, *p): return s.C + s.k * (A(p if len(p) == 3 else p[0], float) - s.c0) @ s.M.T
    def d(s, v): return s.M @ A(v, float)
    def ball(s, S, c, r, k, R=None, neg=False): return S.ball(s(*c), A(r, float) * s.k, k * s.k, R=s.M @ (np.eye(3) if R is None else R), neg=neg)
    def bone(s, S, a, b, ra, rb, k, sq=1.): return S.bone(s(*a), s(*b), ra * s.k, rb * s.k, k * s.k, sq, s.M[:, 1])
    def quills(s, b, B, cell, root, d, up, n, L, W, spread_=0, t=.0009, bend=.0, seed=0, stack=.0007, curve=0.): quills(b, B, cell, [s(*q) for q in root], [s.d(q) for q in d], s.d(up), n, [x * s.k for x in L], W * s.k, spread_, t * s.k, bend, seed, stack * s.k, curve)
    def map(s, m, a, b, r, gain=1.): m.rigid(s.C, s.M, s.k, s.c0, A(a, float) - s.c0, A(b, float) - s.c0, r, gain)
def down(b, B, seed, n, L, w, lift, mask, flow=None): locks(b, B, B.mat, seed, n, L, w, lift, flow or (lambda P, N: BACK + DOWN * .6 + 0 * P), mask, jit=.45)
def toe_down(b, B, c, yaw, L, r, drop, cell="leg"):
    """Relaxed foot of a lifted leg: toes hang down and curl."""
    c = A(c, float)
    for i, a in enumerate((-16, 0, 16, 180)): w = yaw + math.radians(a); d = A([math.cos(w), math.sin(w), 0]); l = L * (1.1 if i == 1 else 1. if i < 3 else .55); f = 1 if i < 3 else -.2; twig(b, B, cell, path(3, [c, c + d * l * .42 * abs(f if f > 0 else 1) - Z * l * drop * .30, c + d * l * .66 - Z * l * drop * .72, c + d * l * .70 - Z * l * drop], 0, 9), (r * 1.2, r, r * .85, r * .3), 7)
leg_cell = lambda col, n=22: scute(col, n)

# =====================================================================================
# 0921 SHOREBIRD CHICK   1421 SHOREBIRD ASLEEP ON ONE LEG
# =====================================================================================
@animal("ShoreChick", .00125, extra=(("bill", .008, .016), ("leg", .007, .034)))
def shorechick():
    s = Sculpt(); O = A([.0262, 0, .0690]); s.ball((0, 0, .0405), (.0275, .0222, .0215), .01, pitch(.20)); s.ball((-.0225, 0, .0395), (.0100, .0090, .0090), .010); s.bone((.0150, 0, .0500), (.0235, 0, .0640), .0150, .0128, .010); s.ball(O, (.0156, .0143, .0140), .006); s.bone(O + A([.010, 0, -.0020]), O + A([.0178, 0, -.0032]), .0062, .0028, .005)
    for e in (-1, 1): s.ball((-.0020, e * .0200, .0425), (.0150, .0048, .0088), .005, pitch(.15)); bed(s, O + A([.0050, e * .0128, .0018]), .0030, .002); s.bone((-.0005, e * .0095, .0290), (.0030, e * .0100, .0205), .0078, .0030, .006)
    s.joint(body=(0, 0, .041), neck=(.017, 0, .053), head=tuple(O - A([.004, 0, 0])), wing_l=(.010, .020, .045), hip_l=(-.001, .0095, .029), ankle_l=(-.005, .0105, .0130))
    def paint(P, N, st, cl):
        x, y, z = P.T; K = P - O; n1 = fbm3(P * 110, 5, 3); n2 = fbm3(P * 260, 6, 2); up = sstep(-.05, .35, N[:, 2] + .25 * n1); back = shades(.5 + .45 * n1 + .5 * (st - .5), (.330, .270, .195), (.475, .400, .300), (.600, .525, .410)); back = over(back, (.085, .070, .060), sstep(.10, .34, n2 + .55 * n1) * .88); c = np.outer(1 - .14 * (cl - .5), (.790, .765, .700)); c = lerp(c, back, up * sstep(.030, .040, z))
        hd = sstep(-.018, -.008, K[:, 0]) * sstep(.056, .062, z); hc = shades(.5 + .4 * n1, (.52, .44, .33), (.68, .60, .47)); hc = over(hc, (.79, .765, .70), sstep(.0005, -.0045, K[:, 2])); hc = over(hc, (.10, .085, .072), sstep(.0021, .0009, np.abs(y)) * sstep(.004, .008, K[:, 2])); hc = over(hc, (.10, .085, .072), sstep(.0017, .0008, np.abs(K[:, 2] - .0016 + .05 * K[:, 0])) * (np.abs(y) > .004)); hc = over(hc, (.10, .085, .072), sstep(.05, .30, n2) * sstep(.006, .009, K[:, 2]) * .8); c = lerp(c, hc, hd); return rimpaint(c, K, (.0050, .0130, .0018), .0030), st * .10, .9 + 0 * x
    return s, paint, lambda P, N: BACK + DOWN * .9 + 0 * P, dict(O=O, L=9, cells=dict(bill=billroom((.17, .155, .14), (.07, .065, .06)), leg=scute((.44, .40, .33), 16)))
def shorechick_mesh(seed):
    """Chick, two days old, standing: spotted down, long legs, stubs of wings."""
    B = shorechick(); b = PBuf(); B.add(b, B.mat, seed, 0.); O = B.o["O"]; [eye(b, O + A([.0050, e * .0124, .0019]), .0031, (.30, e * .94, .10), "dark", seed, 14) for e in (-1, 1)]; twig(b, B, "bill", [O + A([.0155, 0, -.0028]), O + A([.0205, 0, -.0036]), O + A([.0262, 0, -.0052])], (.0027, .0020, .0008), 8)
    for e, dx in ((1, 0.), (-1, .0070)): an = A([-.0055 + dx * .4, e * .0108, .0125]); f = A([.0010 + dx, e * .0112, .0022]); twig(b, B, "leg", path(1, [(.0024, e * .0100, .0225), an * .5 + A([.0024, e * .0100, .0225]) * .5, an, an * .5 + f * .5, f], 0, 13), (.0021, .0017, .0024, .0016, .0017), 8); foot(b, B, f, e * .10, .0135, .00115, .0, 34, z=.0004)
    down(b, B, seed + 1, 2600, .0062, .0011, .55, lambda P: (P[:, 2] > .026) * (1 - .75 * near(P, O, (.018, .016, .016), .2)) * (P[:, 0] < .036)); down(b, B, seed + 2, 60, .0100, .0010, .30, lambda P: (P[:, 0] < -.027) * 1., lambda P, N: BACK + 0 * P); return dict(buf=b, joints=B.sc.joints)
SR = Place((0, 0, .1330), 1.16, pitch(.24), (0, 0, .050)); SR_H = Head(SR(.0500, .0030, .0990), aim(9, 163), 1.13, O0=(.0705, 0, .0985))
@animal("ShorebirdRoost", .0024, extra=(("quill", .014, .070), ("tail", .014, .052), ("bill", .014, .034), ("leg", .014, .090)), split=True)
def shoreroost():
    _, paint, _, o = shorebird.raw(); s = Sculpt(); m = Repose(); T, H = SR, SR_H; T.ball(s, (-.004, 0, .0440), (.072, .0445, .0445), .02); T.ball(s, (.032, 0, .0520), (.042, .0410, .0430), .02); T.bone(s, (-.045, 0, .049), (-.108, 0, .0555), .0300, .0060, .02, 1.15); T.ball(s, (.036, 0, .0790), (.0300, .0280, .0200), .020); s.ball(H(0, 0, 0), A((.0225, .0198, .0192)) * H.k, .014, R=H.M); s.bone(H(.012, 0, -.002), H(.0245, 0, -.0035), .0095 * H.k, .0045 * H.k, .008)
    for e in (-1, 1): T.ball(s, (-.012, e * .0345, .0540), (.068, .0125, .0265), .006, pitch(.06)); s.ball(H(.0065, e * .0178, .0030), .0036 * H.k, .0025, neg=True)
    s.bone(T(.002, .004, .012), T(.002, .004, .012) - Z * .024, .0145, .0048, .012); m.head(H, (-.004, 0, 0), (.020, 0, -.003), .0185, 1.45); T.map(m, (-.070, 0, .050), (.036, 0, .052), .042);
    s.joint(body=T(-.01, 0, .045), chest=T(.036, 0, .052), neck=T(.040, 0, .078), head=H(-.006, 0, 0), tail=T(-.095, 0, .054), wing_l=T(.045, .036, .062), leg_l=T(.002, .004, .012)); cells = dict(o["cells"], leg=scute((.46, .30, .17), 40)); return s, m.paint(paint), None, dict(m=m, L=8, cells=cells)
def shoreroost_mesh(seed):
    """Shorebird asleep on one leg, the bill laid into the feathers of the back."""
    B = shoreroost(); b = PBuf(); B.add(b, B.mat, seed, 0.); T, H = SR, SR_H
    for e in (-1, 1): eye(b, H(.0065, e * .0172, .0032), .0037 * H.k, H.dir(.28, e * .95, .10), "dark", seed, 14); T.quills(b, B, "quill", [(-.040, e * .0385, .0590), (-.052, e * .0335, .0660)], [(-1, -e * .22, .04), (-1, -e * .30, -.02)], (0, e * .94, .34), 5, (.074, .054), .0088, 0, .0007, .03, key_seed(seed, "q", e), .0006)
    T.quills(b, B, "tail", [(-.086, -.010, .0565), (-.086, .010, .0565)], [(-1, -.20, .03), (-1, .20, .03)], Z, 7, (.040, .040), .0105, 0, .0007, .02, seed, .0002); twig(b, B, "bill", [H(.0215, 0, -.0035), H(.034, 0, -.0050), H(.0475, 0, -.0085)], A((.0040, .0028, .0011)) * H.k, 8); locks(b, B, B.mat, seed + 1, 150, .014, .0038, .30, lambda P, N: T.d((-1, 0, 0)) + N * .2, lambda P: near(P, H(.036, 0, -.006), (.020, .019, .014), .3) * (np.linalg.norm(P - H(0, 0, 0), axis=1) > .024), mid=True)
    h = T(.002, .004, .012) - Z * .016; an = A([h[0] - .010, h[1], .048]); f = A([h[0] + .004, .001, .0036]); twig(b, B, "leg", path(1, [h, (h + an) / 2, an, (an + f) / 2 + A([.001, 0, 0]), f], 0, 16), (.0030, .0022, .0034, .0021, .0024), 8); foot(b, B, f, .05, .024, .0017, .35, 36, z=.0006); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0922 YOUNG MARSH BIRD   1422 LARGE MARSH BIRD STALKING
# =====================================================================================
def mb_body(T, H, NK, nr, hips, puff=1.):
    """Body of the marsh bird with a new neck NK (points) and thighs hips {side: (hip, end)}."""
    s = Sculpt(); m = Repose(); q = [T(*p) for p in ((-.165, 0, .506), (-.06, 0, .545), (.045, 0, .578), (.100, 0, .592))]; s.chain(q, A([.030, .072, .076, .056]) * T.k * puff, .04 * T.k, .92, n=9); s.chain(NK, nr, .03 * T.k, .92, n=16); s.ball(H(0, 0, 0), A((.0380, .0215, .0235)) * H.k, .015 * H.k, R=H.M); s.bone(H(.015, 0, -.003), H(.042, 0, -.0045), .0150 * H.k, .0105 * H.k, .012 * H.k)
    for e in (-1, 1): T.ball(s, (-.040, e * .0600, .562), (.160, .0185, .0600), .012, pitch(.30)); a, c = hips[e]; s.bone(a, c, .037 * T.k, .0125 * T.k, .02 * T.k); s.ball(H(.0140, e * .0185, .0045), .0060 * H.k, .004 * H.k, neg=True)
    m.head(H, (-.014, 0, 0), (.040, 0, -.004), .021, 1.5); T.map(m, (-.165, 0, .510), (.080, 0, .586), .070); m.chain(NK, MN, nr, [.056, .037, .0275, .0235, .0215, .0205], gain=1.05)
    for e in (-1, 1): m.chain(hips[e], [(-.005, e * .036, .520), (.012, e * .038, .412)], [.036 * T.k, .0125 * T.k], [.036, .0125], gain=.9)
    s.joint(body=T(-.03, 0, .555), neck_1=NK[1], neck_2=NK[3], head=H(-.02, 0, 0), tail=T(-.15, 0, .51), wing_l=T(.08, .058, .605), hip_l=hips[1][0], hip_r=hips[-1][0]); return s, m
MB_O = (.212, 0, .852)
MY = Place((-.012, 0, .312), .64, pitch(.16), (-.03, 0, .550)); MY_H = Head((.122, .004, .478), aim(6, 12), .74, muz=(.040, .70), O0=MB_O); MYN = [MY(.095, 0, .590), (.110, 0, .362), (.126, .001, .392), (.100, .002, .420), (.092, .003, .448), (.112, .004, .474)]
@animal("MarshBirdYoung", .0045, extra=(("quill", .024, .10), ("tail", .024, .06), ("bill", .022, .07), ("leg", .018, .24), ("plume", .010, .06)), split=True)
def marshyoung():
    _, paint, flow, o = marshbird.raw(); s, m = mb_body(MY, MY_H, MYN, A([.056, .044, .036, .031, .029, .028]) * .74, {e: (MY(-.005, e * .036, .520), MY(.012, e * .038, .420)) for e in (-1, 1)}, 1.06)
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 26, 5, 3); n2 = fbm3(P * 90, 6, 2); K = Q - A(MB_O); bill = K[:, 0] > .046; g = c.mean(1)[:, None]; br = shades(.5 + .45 * n1 + .4 * (cl - .5), (.250, .185, .130), (.400, .310, .225), (.545, .445, .335)); c = lerp(c, br * (.55 + 1.05 * np.clip(g, 0, .75)), .74 * ~bill); c = over(c, (.155, .115, .090), sstep(.52, .74, cl + .25 * n2) * (Q[:, 2] < .81) * .60); c = over(c, (.33, .235, .165), sstep(.0065, .0100, K[:, 2]) * sstep(-.036, -.022, K[:, 0]) * .8); c = rimpaint(c, K, (.014, .0190, .0045), .0052); return c, h * .7, r
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=11, cells=dict(o["cells"], quill=quillroom((.20, .155, .120), (.46, .36, .27)), tail=quillroom((.24, .185, .14), (.48, .385, .29)), bill=billroom((.40, .34, .22), (.16, .14, .12)), leg=scute((.37, .385, .30), 34)))
def heron_leg(b, B, hip, kn, an, k, seed): twig(b, B, "leg", np.vstack([path(seed, [hip, A(hip) * .5 + A(kn) * .5 + A([.002, 0, 0]), kn], 0, 9)[:-1], path(seed, [kn, A(kn) * .5 + A(an) * .5, an], 0, 10)]), A((.0100, .0072, .0068, .0070, .0094, .0068, .0060, .0062, .0070)) * k, 9)
def marshyoung_mesh(seed):
    """Young marsh bird just out of the nest: neck pulled in, brown streaks, tufts of down on the head."""
    B = marshyoung(); b = PBuf(); B.add(b, B.mat, seed, 0.); T, H = MY, MY_H
    for e in (-1, 1): eye(b, H(.0140, e * .0178, .0048), .0066 * H.k, H.dir(.38, e * .90, .06), "pale", seed, 16); T.quills(b, B, "quill", [(-.105, e * .066, .520), (-.130, e * .054, .552)], [(-1, -e * .20, -.42), (-1, -e * .28, -.50)], (0, e * .90, .42), 6, (.110, .080), .026, 0, .0013, .05, key_seed(seed, "q", e), .0013)
    T.quills(b, B, "tail", [(-.140, -.020, .512), (-.140, .020, .512)], [(-1, -.16, -.42), (-1, .16, -.42)], (-.35, 0, .94), 6, (.060, .060), .026, 0, .0013, .03, seed, .0005); twig(b, B, "bill", [H(.034, 0, -.0040), H(.085, 0, -.0100), H(.155, 0, -.0230)], A((.0112, .0076, .0018)) * H.k, 10)
    for e, k, f in ((1, -.014, .000), (-1, .000, .024)): an = A([f, e * .031, .0110]); heron_leg(b, B, MY(.012, e * .038, .435), (k, e * .030, .150), (an[0], an[1], .0135), .74, seed); foot(b, B, (an[0], an[1], .0105), e * .08, .050, .0035)
    M_ = B.o["m"]; locks(b, B, B.mat, seed + 1, 170, .044, .0050, .25, lambda P, N: A([-.10, 0, -1.]) + 0 * P, M_.place(lambda Q: near(Q, (.155, 0, .600), (.045, .045, .040), .4)), mid=True, sag=.05, nw=.5); locks(b, B, B.mat, seed + 2, 130, .020, .0011, .85, lambda P, N: BACK * .6 + N, M_.place(lambda Q: near(Q, A(MB_O) + A([-.016, 0, .014]), (.026, .020, .014), .3)), nw=.5); locks(b, B, B.mat, seed + 3, 900, .020, .0042, .22, lambda P, N: T.d((-1, 0, -.35)) + 0 * P, M_.place(lambda Q: (Q[:, 2] < .62) * (Q[:, 0] < .06) * sstep(.52, .56, Q[:, 2]) + near(Q, (-.02, 0, .50), (.12, .08, .04), .3)), mid=True, sag=.06); return dict(buf=b, joints=B.sc.joints)
MS = Place((-.040, 0, .682), 1.16, pitch(-.10), (-.03, 0, .550)); MS_H = Head((.500, .006, 1.020), aim(20, 6), 1.16, O0=MB_O); MSN = [MS(.095, 0, .590), (.215, 0, .770), (.268, .001, .855), (.318, .002, .945), (.390, .004, 1.012), (.470, .006, 1.026)]
@animal("MarshBirdOld", .0074, px=2048, extra=(("quill", .042, .20), ("tail", .042, .13), ("bill", .040, .16), ("leg", .030, .50), ("plume", .016, .20)), split=True)
def marshold():
    _, paint, flow, o = marshbird.raw(); s, m = mb_body(MS, MS_H, MSN, A([.056, .038, .029, .0245, .0225, .0210]) * 1.16, {1: (MS(-.005, .036, .520), MS(.004, .038, .412)), -1: (MS(.005, -.036, .520), MS(.050, -.038, .420))}); return s, m.paint(paint), m.flow(flow), dict(m=m, L=13, cells=dict(o["cells"]))
def marshold_mesh(seed):
    """Large old marsh bird stalking: neck stretched forward, one foot lifted out of the water."""
    B = marshold(); b = PBuf(); B.add(b, B.mat, seed, 0.); T, H = MS, MS_H; M_ = B.o["m"]
    for e in (-1, 1): eye(b, H(.0140, e * .0178, .0048), .0062 * H.k, H.dir(.38, e * .90, .06), "pale", seed, 16); T.quills(b, B, "quill", [(-.105, e * .066, .520), (-.130, e * .054, .552)], [(-1, -e * .20, -.42), (-1, -e * .28, -.50)], (0, e * .90, .42), 8, (.175, .125), .026, 0, .0013, .05, key_seed(seed, "q", e), .0013); [T.quills(b, B, "plume", [(-.03 - .02 * i, e * (.030 + .008 * i), .628 - .010 * i)] * 2, [(-1, e * (.10 + .05 * i), -.32)] * 2, (0, 0, 1), 1, (.20, .20), .0095, 0, .0009, .10, seed + i) for i in range(4)]
    T.quills(b, B, "tail", [(-.140, -.020, .512), (-.140, .020, .512)], [(-1, -.16, -.42), (-1, .16, -.42)], (-.35, 0, .94), 7, (.095, .095), .026, 0, .0013, .03, seed, .0005); twig(b, B, "bill", [H(.034, 0, -.0040), H(.085, 0, -.0100), H(.160, 0, -.0230)], A((.0108, .0074, .0014)) * H.k, 10)
    for e in (-1, 1): quills(b, B, "plume", [H(-.022, e * .004, .0165)] * 2, [H.dir(-1, e * .10, .05)] * 2, H.dir(0, 0, 1), 1, (.175, .175), .0100, 0, .0010, .24, seed)
    an = A([-.020, .046, .0205]); heron_leg(b, B, MS(.004, .038, .430), (-.050, .047, .300), an, 1.12, seed); foot(b, B, (an[0], an[1], .0160), .06, .080, .0052); a2 = A([.150, -.050, .215]); heron_leg(b, B, MS(.050, -.038, .436), (.022, -.050, .345), a2, 1.08, seed + 1); toe_down(b, B, a2, -.05, .086, .0050, .85)
    locks(b, B, B.mat, seed + 1, 320, .100, .0080, .18, lambda P, N: A([-.05, 0, -1.]) + 0 * P, M_.place(lambda Q: near(Q, (.155, 0, .600), (.050, .045, .044), .4)), mid=True, sag=.05, nw=.5); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0923 DUCKLING   1423 DRAKE STANDING ASHORE
# =====================================================================================
@animal("Duckling", .0019, extra=(("web", .012, .012),))
def duckling():
    s = Sculpt(); O = A([.0500, -.0020, .0800]); H = Head(O, aim(4, -18)); s.ball((-.002, 0, .0335), (.0540, .0370, .0320), .02); s.ball((.030, 0, .0400), (.0300, .0300, .0290), .02); s.bone((-.040, 0, .038), (-.064, 0, .046), .0220, .0070, .014); s.bone((.034, 0, .050), (.046, -.001, .070), .0225, .0190, .016); s.ball(O, (.0218, .0188, .0194), .010, R=H.M); s.bone(H(.012, 0, -.0045), H(.0330, 0, -.0085), .0094, .0056, .007, 1.35, H.M[:, 1]); s.ball(H(.0345, 0, -.0088), (.0080, .0080, .0030), .004, R=H.M)
    for e in (-1, 1): s.ball((-.008, e * .0330, .0420), (.0250, .0065, .0125), .006, pitch(.12)); s.ball(H(.0065, e * .0172, .0040), .0040, .003, neg=True)
    s.joint(body=(-.002, 0, .036), neck=(.037, 0, .054), head=H(-.005, 0, 0), bill=H(.016, 0, -.005), tail=(-.045, 0, .040), wing_l=(.012, .033, .046))
    def paint(P, N, st, cl):
        x, y, z = P.T; K = H.back(P); n1 = fbm3(P * 60, 5, 3); yel = shades(.5 + .4 * n1 + .5 * (st - .5), (.560, .455, .235), (.725, .620, .360), (.815, .730, .480)); brn = shades(.5 + .4 * n1 + .5 * (st - .5), (.135, .110, .085), (.225, .185, .140), (.330, .275, .210)); up = sstep(.05, .45, N[:, 2] + .25 * n1) * sstep(.030, .046, z); c = lerp(yel, brn, up); c = over(c, (.740, .635, .370), near(P, (-.012, .030, .058), (.014, .012, .010), .4) + near(P, (-.012, -.030, .058), (.014, .012, .010), .4) + near(P, (-.040, .020, .052), (.010, .010, .010), .4) + near(P, (-.040, -.020, .052), (.010, .010, .010), .4))
        hd = sstep(-.026, -.018, K[:, 0]) * (z > .062); hc = over(yel, (.150, .122, .095), sstep(.0055, .0085, K[:, 2] + .20 * np.minimum(K[:, 0], 0))); hc = over(hc, (.150, .122, .095), sstep(.0024, .0012, np.abs(K[:, 2] - .0030)) * (np.abs(K[:, 1]) > .008) * .95); c = lerp(c, hc, hd); bl = sstep(.0180, .0196, K[:, 0] + .06 * np.abs(K[:, 1])) * sstep(.0050, .0030, K[:, 2] + .30 * np.abs(K[:, 1])) * hd; c = lerp(c, shades(.5 + .3 * n1, (.200, .180, .160), (.310, .280, .245)), bl); c = over(c, (.60, .48, .27), bl * near(K, (.0370, 0, -.006), (.0055, .010, .006), .4) * .6); c = over(c, (.08, .07, .065), bl * sstep(.0009, .0004, np.abs(K[:, 2] + .0082 + .10 * (K[:, 0] - .024))) * (np.abs(K[:, 1]) > .003)); return rimpaint(c, K, (.0065, .0176, .0042), .0036), st * .12 * (1 - bl), .88 - .3 * bl
    return s, paint, lambda P, N: BACK + DOWN * .5 + 0 * P, dict(O=O, H=H, L=10, cells=dict(web=lambda u, v: (shades(v, (.36, .27, .16), (.50, .38, .22)), 0 * u, .5 + 0 * u)))
def duckling_mesh(seed):
    """Duckling sitting, a few days old. Works on land and, sunk by 1.8 cm, on water."""
    B = duckling(); b = PBuf(); B.add(b, B.mat, seed, 0.); H = B.o["H"]; [eye(b, H(.0065, e * .0168, .0042), .0040, H.dir(.30, e * .94, .10), "dark", seed, 14) for e in (-1, 1)]
    down(b, B, seed + 1, 3000, .0085, .0016, .42, lambda P: (P[:, 2] > .010) * (1 - .85 * sstep(-.018, -.004, H.back(P)[:, 0]) * (P[:, 2] > .062)) * ((H.back(P)[:, 0] < .0150) | (P[:, 2] < .056))); down(b, B, seed + 2, 90, .0130, .0015, .25, lambda P: (P[:, 0] < -.058) * 1., lambda P, N: BACK + A([0, 0, .4]) + 0 * P); return dict(buf=b, joints=B.sc.joints)
DR = Place((-.004, 0, .1850), 1.14, pitch(.20), (0, 0, .085)); DR_H = Head((.182, .010, .398), aim(4, 26), 1.13, O0=(.146, 0, .230)); DRN = [DR(.112, 0, .130), (.146, .002, .312), (.158, .005, .368)]
@animal("DrakeStanding", .0055, px=2048, extra=(("quill", .034, .125), ("tail", .034, .097), ("leg", .022, .090), ("web", .060, .060)), split=True)
def drake():
    _, paint, flow, o = riverduck.raw(); s = Sculpt(); m = Repose(); T, H = DR, DR_H; T.ball(s, (-.010, 0, .0800), (.160, .0900, .0780), .03); T.ball(s, (.090, 0, .0900), (.082, .0790, .0750), .03); T.bone(s, (-.105, 0, .092), (-.200, 0, .124), .0640, .0170, .04, 1.2); s.chain(DRN, [.056, .044, .041], .04, .95, n=8); B_ = lambda p, r, kk, **q: s.ball(H(*p), A(r) * H.k, kk * H.k, R=H.M, **q); B_((0, 0, 0), (.0450, .0345, .0370), .02); s.bone(H(.030, 0, -.006), H(.075, 0, -.0165), .0165 * H.k, .0095 * H.k, .014 * H.k, 1.45, H.M[:, 1]); B_((.079, 0, -.0175), (.0230, .0165, .0066), .010)
    for e in (-1, 1): T.ball(s, (-.032, e * .0720, .1010), (.142, .0250, .0510), .010, pitch(.10)); B_((.0120, e * .0315, .0080), (.0070,) * 3, .005, neg=True); B_((.056, e * .0075, -.0045), (.0036, .0018, .0014), .0015, neg=True); s.bone(T(.010, e * .038, .040), A([.004, e * .046, .068]), .036, .0095, .02)
    m.head(H, (-.005, 0, 0), (.080, 0, -.016), .030, 1.45); T.map(m, (-.150, 0, .100), (.090, 0, .092), .080); m.chain(DRN, [(.112, 0, .130), (.121, 0, .165), (.130, 0, .200)], [.056, .044, .041], [.051, .043, .036], gain=1.1); s.joint(body=T(-.02, 0, .09), chest=T(.09, 0, .10), neck=DRN[1], head=H(-.01, 0, 0), bill=H(.036, 0, -.008), tail=T(-.17, 0, .115), wing_l=T(.09, .075, .115), hip_l=T(.010, .038, .040), ankle_l=(-.004, .046, .056))
    return s, m.paint(paint), m.flow(flow), dict(m=m, L=10, cells=dict(o["cells"], leg=scute((.62, .33, .15), 16), web=lambda u, v: (over(shades(v, (.56, .30, .14), (.70, .40, .20)), (.42, .22, .11), sstep(.30, .10, np.abs((u * 4) % 1 - .5) * 2) * .5), .1 * np.sin(v * 40), .48 + 0 * u)))
def drake_mesh(seed):
    """Large drake standing ashore on webbed feet, neck up."""
    B = drake(); b = PBuf(); B.add(b, B.mat, seed, 0.); T, H = DR, DR_H
    for e in (-1, 1): eye(b, H(.0120, e * .0305, .0083), .0070 * H.k, H.dir(.30, e * .94, .10), "brown", seed, 16); T.quills(b, B, "quill", [(-.095, e * .077, .108), (-.120, e * .063, .128)], [(-1, -e * .30, .16), (-1, -e * .42, .10)], (0, e * .90, .44), 6, (.112, .082), .0200, 0, .0013, .02, key_seed(seed, "q", e), .0012)
    T.quills(b, B, "tail", [(-.172, -.030, .117), (-.172, .030, .117)], [(-1, -.34, .26), (-1, .34, .26)], (.25, 0, 1), 9, (.070, .070), .0215, 0, .0013, -.06, seed, .0004)
    for i, y in enumerate((-.010, .012)): c = T(-.165, y, .140); a = np.linspace(0, 4.3, 12); r = .030 * (1 - .10 * a / 4.3) ; P = np.stack([c[0] - .050 * np.minimum(a, 1.2) / 1.2 - r * np.sin(a) * .8, np.full(12, c[1]) + .004 * a * (1 if y > 0 else -1), c[2] + r * (1 - np.cos(a)) * .85], 1); T_ = nrm(np.gradient(P, axis=0)); W = np.interp(np.linspace(0, 1, 12), [0, .5, 1], [.0060, .0085, .0020]); blade(b, B, "quill", np.stack([P + Y * w * W[:, None] for w in (-1, -.5, 0, .5, 1)], 1), .0013, seed + i)
    for e, dx in ((1, 0.), (-1, .045)): f = A([.010 + dx, e * .050, .0110]); an = A([-.006 + dx * .5, e * .048, .0560]); twig(b, B, "leg", path(1, [(.003, e * .046, .078), an, (an + f) / 2, f], 0, 12), (.0085, .0078, .0062, .0066), 9); foot(b, B, (f[0], f[1], .0085), e * .12, .062, .0044, .30, 30, web="web")
    return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0924 FLEDGLING   1424 SONGBIRD SINGING
# =====================================================================================
def perch_feet(b, B, r, k, y=.0100):
    """Legs from the belly to a perch of radius r whose top is z = 0, toes round it."""
    for e in (-1, 1):
        an = A([.0010, e * y, .0040 + .0012]) * A([k, 1, k]); twig(b, B, "leg", [A([.0050, 0, .0165]) * k + Y * e * y * .95, A([.0040, 0, .0105]) * k + Y * e * y * .98, an, an + A([-.0008, 0, -.0048]) * k], A((.0014, .0012, .0013, .0015)) * k, 7)
        for oy, s_ in ((-.0036, 1), (0, 1), (.0036, 1), (0, -1)): t = np.linspace(0, 1, 8); a_ = np.radians(96 - s_ * (12 + (118 if s_ > 0 else 104) * t)); q = r + .0009 * k; twig(b, B, "leg", np.stack([q * np.cos(a_), e * y + oy * k * np.minimum(t * 3, 1), q * np.sin(a_) - r], 1), A((.0012, .0010, .0009, .0004)) * k, 6)
def branch(b, seed, P, r, twigs=(), leaf=(), size=.036, bark=BARK_OAK):
    n = 30; limb(b, path(seed, P, .0, n), np.linspace(*r, n), bark, seed, rough=.10); [limb(b, path(seed + i, t, 0, 12), np.linspace(*q, 12), bark, seed + i, rough=.1) for i, (t, q) in enumerate(twigs, 1)]
    if len(leaf): L = A(leaf, float); g = np.random.default_rng(seed); n = len(L); leaves(b, L[:, :3], L[:, 3:], Z, g.uniform(.85, 1.15, n) * size, g.uniform(.44, .52, n) * size, CELL["orchard"], LEAF8, .15)
SG_O = (.0215, 0, .0765); FL = Place((-.0010, 0, .0405), 1.0, pitch(.12), (-.0010, 0, .0425)); FL_H = Head((.0160, .0010, .0735), aim(-4, 14), 1.02, O0=SG_O)
def songbody(T, H, fat, op=False):
    s = Sculpt(); m = Repose(); a = .80; M = pitch(a); T.ball(s, (-.001, 0, .0425), A((.0345, .0225, .0225)) * fat, .01, M); T.ball(s, (.0085, 0, .0480), A((.0230, .0215, .0205)) * fat, .01, M); T.bone(s, (-.016, 0, .029), (-.036, 0, .0130), .0150, .0050, .012, 1.2); n0 = T(.013, 0, .060); s.bone(n0, H(-.002, 0, -.001), .0190 * T.k, .0156 * H.k, .010 * T.k); B_ = lambda p, r, kk, **o: s.ball(H(*p), A(r) * H.k, kk * H.k, R=H.M, **o); B_((0, 0, 0), (.0178, .0158, .0156), .008); s.bone(H(.010, 0, -.001), H(.0190, 0, -.0022), .0072 * H.k, .0036 * H.k, .006 * H.k)
    if op: s.bone(H(.004, 0, -.010), T(.016, 0, .058), .0105 * H.k, .0120 * T.k, .010 * T.k)
    for e in (-1, 1): T.ball(s, (-.0085, e * .0178 * (1 + (fat - 1) * .8), .0400), (.0300, .0068, .0140), .004, pitch(.86)); B_((.0062, e * .0142, .0022), (.0026,) * 3, .002, neg=True); s.bone(T(.004, e * .0085, .026), A([.0050, 0, .0140]) * T.k + Y * e * .0095 * T.k, .0076 * T.k, .0026 * T.k, .006 * T.k)
    m.head(H, (-.003, 0, 0), (.015, 0, -.002), .0150, 1.4); T.map(m, (-.026, 0, .022), (.0095, 0, .050), .0215); m.chain([n0, H(-.004, 0, -.002)], [(.013, 0, .060), (.0175, 0, .0745)], [.019 * T.k, .0156 * H.k], [.0185, .0155]); s.joint(body=T(-.002, 0, .042), chest=T(.008, 0, .05), neck=T(.016, 0, .064), head=H(-.004, 0, 0), tail=T(-.033, 0, .0155), wing_l=T(.010, .019, .058), hip_l=T(.004, .0085, .026)); return s, m
@animal("Fledgling", .00165, extra=(("quill", .0085, .030), ("tail", .0085, .026), ("bill", .008, .012), ("leg", .005, .030), ("gape", .006, .012)), split=True)
def fledgling():
    _, paint, flow, o = songbird.raw(); s, m = songbody(FL, FL_H, 1.10)
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 95, 5, 3); n2 = fbm3(P * 330, 6, 2); K = Q - A(SG_O); wing = near(Q, (-.0085, .0178, .040), (.030, .011, .017), .25) + near(Q, (-.0085, -.0178, .040), (.030, .011, .017), .25); wool = shades(.5 + .45 * n1 + .5 * (st - .5), (.330, .285, .215), (.480, .425, .330), (.610, .555, .450)); c = lerp(c, wool, .72 * (1 - np.clip(wing, 0, 1))); br = sstep(.15, -.35, N @ A([-.72, 0, .70])) * (Q[:, 2] < .070); c = over(c, (.200, .165, .125), sstep(.10, .36, n2 + .4 * n1) * br * .75); c = over(c, (.24, .215, .175), sstep(.0035, .0075, K[:, 2]) * sstep(.062, .068, Q[:, 2]) * .7); return rimpaint(c, K, (.0062, .0146, .0022), .0025), h * .5 + st * .06, r
    return s, m.paint(paint, extra), m.flow(flow), dict(m=m, L=7, cells=dict(o["cells"], gape=lambda u, v: (shades(v, (.74, .60, .25), (.80, .68, .36)), 0 * u, .45 + 0 * u)))
def fledgling_mesh(seed, perch=True):
    """Young songbird that has just left the nest: round, speckled, stump of a tail, yellow corners of the bill."""
    B = fledgling(); b = PBuf(); B.add(b, B.mat, seed, 0.); T, H = FL, FL_H; r = .0052
    for e in (-1, 1): eye(b, H(.0062, e * .0136, .0023), .0029 * H.k, H.dir(.34, e * .93, .08), "dark", seed, 14); T.quills(b, B, "quill", [(-.0205, e * .0212, .0285), (-.0265, e * .0162, .0300)], [(-.70, -e * .16, -.72), (-.74, -e * .22, -.66)], (-.45, e * .80, .42), 5, (.022, .016), .0062, 0, .0005, .02, key_seed(seed, "q", e), .0004); twig(b, B, "gape", [H(.0128, e * .0056, -.0040), H(.0172, e * .0040, -.0036), H(.0212, e * .0020, -.0040)], (.0008, .0013, .0007), 6)
    T.quills(b, B, "tail", [(-.0315, -.0045, .0165), (-.0315, .0045, .0165)], [(-.68, -.07, -.73), (-.68, .07, -.73)], (-.73, 0, .68), 6, (.020, .020), .0070, 0, .0005, .0, seed, .0002); twig(b, B, "bill", [H(.0165, 0, -.0020), H(.0215, 0, -.0028), H(.0262, 0, -.0044)], A((.0038, .0027, .0008)) * H.k, 8); perch_feet(b, B, r, 1.); M_ = B.o["m"]
    locks(b, B, B.mat, seed + 1, 1500, .0060, .0013, .34, M_.flow(lambda P, N: A([-.72, 0, -.70]) + 0 * P), M_.place(lambda Q: (Q[:, 2] < .068) * (Q[:, 2] > .020) * (1 - .9 * np.clip(near(Q, (-.0085, .0178, .040), (.030, .011, .017), .25) + near(Q, (-.0085, -.0178, .040), (.030, .011, .017), .25), 0, 1)))); locks(b, B, B.mat, seed + 2, 46, .0115, .0005, .9, lambda P, N: BACK * .7 + N, lambda P: near(P, H(-.004, 0, .013), (.012, .012, .005), .3), nw=.5)
    if perch: branch(b, seed, [(-.020, -.092, .010), (-.006, -.045, -.004), (0, 0, -r), (.002, .050, -r + .001), (-.008, .098, -.006)], (.0058, .0046), [([(.001, .058, -r), (.020, .078, .016), (.032, .100, .046)], (.0032, .0012)), ([(-.010, -.060, 0), (-.030, -.070, .020), (-.050, -.066, .044)], (.0030, .0011))], [(.032, .100, .046, .4, .5, .8), (.024, .084, .026, .9, .1, .3), (.030, .092, .036, -.4, .8, .3), (-.050, -.066, .044, -.5, .1, .8), (-.038, -.070, .028, -.3, -.8, .3), (-.044, -.066, .036, -.6, .7, .2), (-.008, .098, -.006, 0, 1, -.1)], .030)
    return dict(buf=b, joints=B.sc.joints)
SI = Place((-.004, 0, .0520), 1.20, pitch(.16), (-.0010, 0, .0425)); SI_H = Head((.0180, -.0010, .0960), aim(-30, -10), 1.20, O0=SG_O)
@animal("SongbirdSinging", .0019, extra=(("quill", .0105, .050), ("tail", .0105, .068), ("bill", .0095, .015), ("leg", .006, .036), ("mouth", .006, .010)), split=True)
def singer():
    _, paint, flow, o = songbird.raw(); s, m = songbody(SI, SI_H, 1.0, True); return s, m.paint(paint), m.flow(flow), dict(m=m, L=7, cells=dict(o["cells"], mouth=lambda u, v: (shades(v, (.42, .18, .13), (.66, .36, .25)), 0 * u, .4 + 0 * u)))
def singer_mesh(seed, perch=True):
    """Full-grown songbird singing on a stout branch: head up, bill open, tail spread."""
    B = singer(); b = PBuf(); B.add(b, B.mat, seed, 0.); T, H = SI, SI_H; r = .0085
    for e in (-1, 1): eye(b, H(.0062, e * .0136, .0023), .0028 * H.k, H.dir(.34, e * .93, .08), "dark", seed, 14); T.quills(b, B, "quill", [(-.0205, e * .0195, .0285), (-.0265, e * .0145, .0300)], [(-.70, -e * .16, -.72), (-.74, -e * .22, -.66)], (-.45, e * .80, .42), 6, (.036, .024), .0062, 0, .0005, .02, key_seed(seed, "q", e), .0004)
    T.quills(b, B, "tail", [(-.0315, -.0055, .0165), (-.0315, .0055, .0165)], [(-.68, -.26, -.73), (-.68, .26, -.73)], (-.73, 0, .68), 8, (.056, .056), .0082, 0, .0005, .0, seed, .0002)
    twig(b, B, "bill", [H(.0150, 0, -.0012), H(.0215, 0, -.0006), H(.0282, 0, -.0010)], A((.0033, .0022, .0006)) * H.k, 8); twig(b, B, "bill", [H(.0150, 0, -.0030), H(.0208, 0, -.0044), H(.0262, 0, -.0066)], A((.0027, .0018, .0006)) * H.k, 8); twig(b, B, "mouth", [H(.0140, 0, -.0021), H(.0190, 0, -.0025), H(.0232, 0, -.0037)], A((.0024, .0015, .0005)) * H.k, 6); perch_feet(b, B, r, 1.2, .0125)
    if perch: branch(b, seed, [(.026, -.150, -.034), (.010, -.075, -.014), (0, 0, -r), (.002, .070, -r - .003), (.022, .165, .004)], (.0108, .0066), [([(.004, .085, -r - .002), (.034, .112, .022), (.050, .150, .062)], (.0045, .0014)), ([(.014, -.090, -.018), (.044, -.108, -.004), (.076, -.104, .020)], (.0042, .0013)), ([(.018, -.118, -.024), (.004, -.150, .008), (-.010, -.168, .034)], (.0035, .0012))], [(.050, .150, .062, .4, .5, .8), (.040, .126, .038, .9, .1, .3), (.046, .140, .050, -.4, .8, .3), (.076, -.104, .020, .9, .1, .4), (.056, -.106, .004, .3, -.9, .2), (.066, -.104, .012, .4, .8, .4), (-.010, -.168, .034, -.4, -.4, .8), (0, -.156, .018, -.8, .3, .3), (.022, .165, .004, .3, 1, .1), (.016, .140, 0, .9, .2, .3)], .040)
    return dict(buf=b, joints=B.sc.joints)
