"""Crabs, fish, schools and lizards of Batch_068 (ORRA-1928 to 1930, 1932, 2428 to 2430, 2432, 2928 to 2930, 2932)."""
from shore_ages import *
from scaly import *
from scaly import L0r
from orra_small import onefish
import rest_ground as rg

C_ = dict(role="companion")
# =====================================================================================
# CRABS
# =====================================================================================
def legset(foot, k1, rise, sway=0., skip=(), scale=lambda k, e: 1.):
    """Joints of the eight legs from their feet: foot[k] = (x, y), k1 = how far out the first joint lies, rise = its height."""
    L = {}
    for k, (x, y) in enumerate(foot):
        for e in (-1, 1):
            if (k, e) in skip: continue
            q = scale(k, e); o = A([.018 - .0135 * k, e * .040, .030]); t = A([x * q, e * y * q + sway, .0010]); L[k, e] = (o * (1 - k1) + t * k1 + A([0, 0, rise]), o * .20 + t * .80 + A([0, 0, rise * .52]), t)
    return L
NK = 1.12; NC = (0, 0, -.0165)
NL = legset(((.040, .062), (.012, .076), (-.018, .074), (-.046, .060)), .62, .017); NC_ = {e: ((.052, e * .060, .020), (.076, e * .050, .012), (.86, -e * .50, -.02), (.42, e * .90, .08), 1.10 if e > 0 else .95, .010 if e > 0 else .006) for e in (-1, 1)}
@animal("CrabHidden", .0026, split=True)
def crab_hidden():
    s, m, _ = crab_form(NK, NC, NL, NC_, .92); _, paint, _, _ = crab.raw()
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 34, 5, 3); up = sstep(.0, .6, N[:, 2]); c = lerp(c, c * A([.92, 1.04, 1.02]), np.full(len(P), .7)); return over(c, (.47, .42, .33), up * sstep(.05, .30, n1 + .5 * sstep(.028, .010, P[:, 2])) * .85), h, r + .20 * up * sstep(.05, .30, n1)      # sand lies on the shell
    return s, m.paint(paint, extra), None, dict(m=m, L=2, disp=lambda P: .0005 * np.maximum(fbm3(P / NK * 230, 7, 2), 0) * (P[:, 2] > .022))
def crab_hidden_mesh(seed, den=True):
    """Crab pressed into the sand under a ledge, claws folded before the mouth."""
    B = crab_hidden(); b = PBuf(); B.add(b, B.mat, seed, .1); crabeyes(b, Place_(NC, NK, np.eye(3)), seed, .85); T = Place_(NC, NK, np.eye(3)); hu = [box_hull(-.055, .10, -.09, .09, 0, .05)]
    if den:
        near_ = lambda x, y: np.hypot((x - .010) / .074, y / .090); sand = lambda x, y: .010 * sstep(.85, 1.15, near_(x, y)) * sstep(1.9, 1.2, near_(x, y)) + .0022 * np.sin(x * 88 + 3 * np.sin(y * 21)) * sstep(.10, .16, x) + .004; rg.sandbed(b, seed, .27, .23, sand, .55)
        c = rg.crag(seed, [((-.060, .010, .088), (.150, .185, .060), .03), ((-.150, -.040, .040), (.085, .125, .085), .03), ((-.135, .120, .036), (.075, .070, .072), .02), ((-.040, -.150, .030), (.070, .045, .068), .02)], [], .0085, moss=.25, wet=.45, amp=.8, cracks=[([(-.125, .0, .022), (-.05, 0, .026), (.12, 0, .024)], (.052, .066, .080))]); b.merge(c); hu += [box_hull(-.215, .085, -.185, .19, .062, .15), box_hull(-.23, -.12, -.16, .19, 0, .12)]
    return dict(buf=b, joints=B.sc.joints, hulls=hu)

SK = 1.25; STILT = -.10; SL = legset(((.050, .088), (.012, .106), (-.024, .098)), .50, .036); _pd = {}
for _e in (-1, 1): _pd[_e] = ((-.050, _e * .070, .046), (-.074, _e * .088, .052 if _e > 0 else .044), (-.098, _e * .104, .066 if _e > 0 else .050))
SCL = {1: ((.054, .078, .042), (.094, .092, .050), (.94, -.30, .18), (.26, .94, .14), 1.10, .018), -1: ((.050, -.074, .036), (.086, -.084, .038), (.90, .38, .08), (.36, -.92, .10), 1.0, .010)}
@animal("CrabSwimming", .0028, split=True)
def crab_swimming():
    s, m, T = crab_form(SK, (0, 0, .008), SL, SCL, .86, STILT); k = SK
    for e in (-1, 1):                                                                                      # last pair of legs: flat paddles; side spines of the shell
        o = T(A([-.024, e * .042, .030])); P = [A(p) * k for p in _pd[e]]; s.bone(o, P[0], .0070 * k, .0062 * k, .006 * k, .72, X); s.bone(P[0], P[1], .0060 * k, .0060 * k, .003 * k, .62, unit(A([.3, 0, 1]))); d = unit(P[2] - P[1]); y = unit(np.cross(A([.25, 0, 1.]), d)); R = np.stack([d, y, np.cross(d, y)], 1); s.ball(P[2] - d * .004 * k, A([.0205, .0125, .0021]) * k, .004 * k, R=R); old, r = crab_leg0(3, e); m.chain([o] + P, old, A([.0068, .0060, .0085, .010]) * k, r, ref=X, ref0=X); s.bone(T((.004, e * .050, .0385)), T((.010, e * .0700, .0405)), .0050 * k, .0008 * k, .003 * k)
        if e > 0: s.joint(paddle_root_l=o, paddle_knee_l=P[0], paddle_l=P[1])
    _, paint, _, _ = crab.raw()
    def extra(P, N, Q, c, h, r, st, cl):
        n1 = fbm3(P * 30, 5, 3); up = sstep(-.2, .4, N[:, 2]); g = shades(.5 + .5 * n1, (.185, .225, .200), (.285, .330, .285), (.400, .435, .365)); c = lerp(c, g, .72 * up); leg_ = sstep(.055, .085, np.abs(P[:, 1])); c = over(c, (.32, .40, .46), leg_ * .60); return over(c, (.66, .64, .56), sstep(.30, .42, n1) * up * .6), h, r - .06
    return s, m.paint(paint, extra), None, dict(m=m, L=2, disp=lambda P: .0005 * np.maximum(fbm3(P / SK * 230, 7, 2), 0) * (P[:, 2] > .050))
def crab_swimming_mesh(seed):
    """Swimming crab: flat shell with a spine on each side, the last pair of legs broadened to paddles."""
    B = crab_swimming(); b = PBuf(); B.add(b, B.mat, seed, .05); crabeyes(b, Place_((0, 0, .008), SK, pitch(STILT)), seed, .9); return dict(buf=b, joints=B.sc.joints)

HK = 1.30; HT = .10; HL = legset(((.058, .102), (.018, .124), (-.030, .118), (-.062, .094)), .50, .042, skip=((1, -1), (3, 1)), scale=lambda k, e: (1. if e > 0 else (1.05, 1, .92, .98)[k]))
HCL = {1: ((.058, .074, .046), (.096, .078, .052), (.86, -.48, .16), (.46, .86, .20), 1.46, .017), -1: ((.044, -.052, .036), (.060, -.056, .036), (.94, .30, .10), (.28, -.94, .10), .46, .005)}
@animal("CrabRegrown", .0030, split=True)
def crab_regrown():
    s, m, T = crab_form(HK, (0, 0, .006), HL, HCL, 1.02, HT); [s.ball(T(p), A((.0052, .0052, .0046)) * HK, .003 * HK) for p in ((.0045, -.0475, .030), (-.0225, .0470, .030))]; _, paint, _, _ = crab.raw()        # healed stumps of the two lost legs
    def extra(P, N, Q, c, h, r, st, cl): n1 = fbm3(P * 20, 5, 3); new = (P[:, 1] < -.050) * (P[:, 0] > .040); c = c * A([1.02, .93, .88]); c = over(c, (.60, .47, .38), new * .70); scar = near(Q, (-.012, .026, .052), (.016, .0035, .02), .5) + near(Q, (-.004, .030, .052), (.004, .010, .02), .5); c = over(c, (.60, .55, .46), np.clip(scar, 0, 1) * .65); return over(c, (.20, .20, .15), sstep(.15, .4, n1) * sstep(.2, .7, N[:, 2]) * .4), h - np.clip(scar, 0, 1) * .3, r
    return s, m.paint(paint, extra), None, dict(m=m, L=2, disp=lambda P: .0006 * np.maximum(fbm3(P / HK * 230, 7, 2), 0) * (P[:, 2] > .050))
def crab_regrown_mesh(seed):
    """Crab that has lost two legs and its right claw; a small pale claw is growing back."""
    B = crab_regrown(); b = PBuf(); B.add(b, B.mat, seed, .12); crabeyes(b, Place_((0, 0, .006), HK, pitch(HT)), seed); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# FISH
# =====================================================================================
def curved(b, x0, L, bend, power=1.7, lift=0.):
    """Bends a straight fish to one side behind x0 (all joints move with it); lift raises the tail."""
    def fn(V): V = np.array(V, float); k = np.clip((x0 - V[..., 0]) / L, 0, 1.3); V[..., 1] += bend * k ** power; V[..., 2] += lift * k ** power; return V
    b.deform(fn); return fn
def jt(s, fn): return {n: tuple(round(float(x), 4) for x in fn(A(p)[None])[0]) for n, p in s.joints.items()}
@animal("BottomFish", .0036, px=1024, extra=(("tail", .060, .050), ("fin", .080, .060)))
def fish_bottom():
    s = Sculpt(); s.chain([(.105, 0, .034), (.060, 0, .037), (.005, 0, .033), (-.055, 0, .029), (-.105, 0, .027), (-.135, 0, .027)], [.0290, .0345, .0300, .0215, .0135, .0110], .02, .98, n=15); s.ball((.100, 0, .030), (.046, .044, .024), .018); s.ball((.030, 0, .022), (.070, .032, .018), .02); s.bone((.120, 0, .026), (.146, 0, .023), .0230, .0140, .015, 1.); s.ball((.152, 0, .0205), (.024, .034, .0018), .003, neg=True); s.both(lambda e: s.ball((.088, e * .0385, .029), (.0100, .0040, .0170), .004, pitch(.3), neg=False)); s.both(lambda e: socket(s, (.1140, e * .0205, .0520), .0064, (.30, e * .66, .69), rd=1.))
    s.joint(head=(.10, 0, .034), spine_1=(.04, 0, .036), spine_2=(-.02, 0, .031), spine_3=(-.08, 0, .028), tail=(-.135, 0, .027), pectoral_l=(.070, .034, .022))
    def paint(P, N, st, cl):
        x, y, z = P.T; n1 = fbm3(P * 24, 9, 3); n2 = fbm3(P * 85, 10, 3); n3 = fbm3(P * 240, 12, 2); up = sstep(-.7, .3, N[:, 2]); c = shades(np.clip(.5 + .55 * n1 + .35 * n2, 0, 1), (.105, .098, .075), (.190, .170, .122), (.315, .280, .195)); c = over(c, (.075, .070, .058), sstep(.30, .75, np.sin((x + .01 * n1) * 118 + .6) * .8 + .5 * n1) * (x < .075) * up * .80); c = over(c, (.42, .37, .26), sstep(.24, .40, n2 - .3 * n1) * up * .55); c = lerp(shades(.5 + .5 * n2, (.50, .45, .34), (.64, .59, .47)), c, up); c = over(c, (.06, .055, .05), sstep(.0014, .0005, np.abs(z - (.0205 + .05 * (x - .150)))) * (x > .118) * .9); return c, .10 * n3 + .08 * n2, .34 + .10 * n1
    return s, paint, None, dict(L=2, cells=dict(tail=finroom((.33, .28, .18), (.16, .14, .10), 13, (.12, .11, .08)), fin=finroom((.34, .285, .185), (.20, .17, .12), 14, (.13, .115, .085))))
def fish_bottom_mesh(seed):
    """Bottom fish at rest: broad head, eyes on top, large breast fins spread on the ground, two back fins."""
    B = fish_bottom(); b = PBuf(); B.add(b, B.mat, seed, 0.); eyes(b, B, "amber", seed)
    fin(b, B, "tail", [(-.130, 0, .0365), (-.138, 0, .027), (-.130, 0, .0180)], [(-.178, 0, .053), (-.190, 0, .038), (-.190, 0, .022), (-.178, 0, .006)], Y, .0022, seed, m=17, cup=.003); fin(b, B, "fin", [(.040, 0, .0690), (.018, 0, .0650), (-.004, 0, .0605)], [(.020, 0, .0930), (-.002, 0, .0900), (-.018, 0, .0690)], Y, .0019, seed + 1, m=13, cup=.002); fin(b, B, "fin", [(-.014, 0, .0570), (-.056, 0, .0490), (-.098, 0, .0390)], [(-.030, 0, .0890), (-.076, 0, .0780), (-.114, 0, .0540)], Y, .0019, seed + 2, m=17, cup=.003); fin(b, B, "fin", [(-.040, 0, .0110), (-.070, 0, .0120), (-.098, 0, .0145)], [(-.058, 0, .0022), (-.088, 0, .0012), (-.108, 0, .0036)], Y, .0016, seed + 3, m=11)
    for e in (-1, 1): fin(b, B, "fin", [(.076, e * .0330, .0310), (.068, e * .0345, .0220), (.062, e * .0325, .0130)], [(.062, e * .0900, .0180), (.030, e * .0980, .0060), (.004, e * .0820, .0014), (.008, e * .0580, .0012)], (.2, 0, 1), .0018, seed + 4, m=19, cup=.010); fin(b, B, "fin", [(.050, e * .0140, .0080), (.042, e * .0160, .0070)], [(.022, e * .0260, .0014), (.010, e * .0190, .0012)], (0, 0, 1), .0018, seed + 5, m=7)
    f = curved(b, .020, .150, .034); return dict(buf=b, joints=jt(B.sc, f), hulls=[box_hull(-.19, .15, -.05, .06, 0, .075)])

RK = 1.42
@animal("SeaRunFish", .0056, px=2048, extra=(("tail", .085, .100), ("fin", .080, .055)))
def fish_searun():
    k = RK; s = Sculpt(); s.chain(A([(.136, 0, .001), (.080, 0, .003), (.010, 0, .002), (-.065, 0, .001), (-.128, 0, .002), (-.166, 0, .003)]) * k, A([.0215, .0335, .0385, .0305, .0165, .0112]) * k, .02 * k, .52, n=17); s.bone(A([.128, 0, .000]) * k, A([.170, 0, -.0025]) * k, .0212 * k, .0080 * k, .02 * k, .62); s.bone(A([.128, 0, -.010]) * k, A([.166, 0, -.0090]) * k, .0110 * k, .0052 * k, .01 * k, .75); s.ball(A([.176, 0, -.0060]) * k, A([.013, .012, .0015]) * k, .003 * k, neg=True); s.both(lambda e: s.ball(A([.110, e * .0190, -.002]) * k, A([.0075, .0035, .0210]) * k, .004 * k, pitch(.12))); s.both(lambda e: socket(s, A([.1470, e * .0120, .0062]) * k, .0056 * k, (.18, e * .97, .10), rd=1.)); s.joint(head=A([.125, 0, 0]) * k, spine_1=A([.055, 0, .002]) * k, spine_2=A([-.03, 0, .001]) * k, spine_3=A([-.105, 0, .002]) * k, tail=A([-.166, 0, .003]) * k, pectoral_l=A([.098, .018, -.015]) * k)
    def paint(P, N, st, cl):
        Q = P / k; x, y, z = Q.T; n1 = fbm3(Q * 26, 9, 3); n2 = fbm3(Q * 130, 10, 2); h, edge, rnd, sh = scallops(.18 - x, z + .5 * np.abs(y), .0040, .0046, 9); body = sstep(.106, .101, x + .10 * z); up = z / .034 + .15 * n1; c = shades(sstep(-.8, 1.05, up), (.790, .785, .750), (.735, .745, .735), (.620, .650, .655), (.255, .315, .325), (.120, .165, .175)); c = over(c, (.080, .095, .100), sstep(.40, .52, n2 + .2 * n1) * sstep(.12, .55, up) * .80); c = over(c, (.80, .72, .70), sstep(.007, .002, np.abs(z - .002)) * body * .25); c = c * (1 - body * (.16 * edge - .10 * (rnd - .5)))[:, None]
        gill = sstep(.0014, .0005, np.abs(np.hypot((x - .131) * .95, z + .002) - .0235)) * (x < .124) * (1 - body); c = over(c, (.16, .17, .165), gill * .8); return c, h * .22 * body - gill * .5, .20 + .08 * rnd * body
    return s, paint, None, dict(L=3, cells=dict(tail=finroom((.33, .35, .34), (.14, .16, .165), 19), fin=finroom((.50, .52, .49), (.34, .37, .36), 12)))
def fish_searun_mesh(seed):
    """Sea-run fish fresh from salt water: slim, bright silver with a dark back, deeply forked tail."""
    B = fish_searun(); b = PBuf(); k = RK; B.add(b, B.mat, seed, 0.); eyes(b, B, "pale", seed); F = lambda cell, r, t, up, th, sd, **q: fin(b, B, cell, A(r) * k, A(t) * k, up, th, sd, **q)
    F("tail", [(-.163, 0, .0125), (-.170, 0, .003), (-.163, 0, -.0065)], [(-.238, 0, .056), (-.216, 0, .030), (-.196, 0, .004), (-.216, 0, -.022), (-.238, 0, -.048)], Y, .0026, seed, m=23, cup=.005); F("fin", [(.034, 0, .0395), (.008, 0, .0395), (-.016, 0, .0365)], [(.012, 0, .072), (-.012, 0, .062), (-.030, 0, .047)], Y, .0022, seed + 1, m=13, cup=.003); F("fin", [(-.074, 0, -.0270), (-.092, 0, -.0225), (-.108, 0, -.0165)], [(-.094, 0, -.052), (-.108, 0, -.041), (-.120, 0, -.028)], Y, .0020, seed + 2, cup=.002); F("fin", [(-.106, 0, .0215), (-.114, 0, .0195)], [(-.120, 0, .0340), (-.130, 0, .0285)], Y, .0026, seed + 3, n=5, m=5)
    for e in (-1, 1): F("fin", [(.1000, e * .0175, -.0125), (.0980, e * .0170, -.0170), (.0960, e * .0160, -.0205)], [(.0540, e * .0350, -.0180), (.0540, e * .0320, -.0260), (.0640, e * .0270, -.0310)], (0, e, .4), .0018, seed + 4, cup=.005); F("fin", [(-.0080, e * .0100, -.0350), (-.0180, e * .0090, -.0345)], [(-.0300, e * .0200, -.0560), (-.0420, e * .0165, -.0480)], (0, e, 0), .0018, seed + 5, m=7, cup=.002)
    f = curved(b, .060 * k, .300 * k, .050 * k, 1.9); return dict(buf=b, joints=jt(B.sc, f))

TK = 1.15; ROLL = math.radians(62)
@animal("ScarredFish", .0046, px=2048, extra=(("tail", .072, .066), ("fin", .082, .054)))
def fish_scarred():
    k = TK; s = Sculpt(); s.chain(A([(.128, 0, .000), (.075, 0, .003), (.010, 0, .002), (-.055, 0, .002), (-.110, 0, .003), (-.142, 0, .004)]) * k, A([.0255, .0400, .0440, .0350, .0195, .0150]) * k, .02 * k, .52, n=15); s.bone(A([.120, 0, -.001]) * k, A([.158, 0, -.0035]) * k, .0250 * k, .0095 * k, .02 * k, .62); s.bone(A([.120, 0, -.015]) * k, A([.152, 0, -.0165]) * k, .0125 * k, .0060 * k, .01 * k, .75); s.ball(A([.164, 0, -.0098]) * k, A([.016, .013, .0026]) * k, .003 * k, R=pitch(-.10), neg=True); s.both(lambda e: socket(s, A([.1340, e * .0150, .0075]) * k, .0062 * k, (.18, e * .97, .10), rd=1.)); s.both(lambda e: s.ball(A([.098, e * .0240, -.002]) * k, A([.0085, .0040, .026]) * k, .004 * k, pitch(.12)))
    s.joint(head=A([.115, 0, 0]) * k, spine_1=A([.05, 0, .002]) * k, spine_2=A([-.02, 0, .002]) * k, spine_3=A([-.09, 0, .003]) * k, tail=A([-.142, 0, .004]) * k); _, paint, _, o = riverfish.raw()
    def pt(P, N, st, cl):
        Q = P / k; c, h, r = paint(Q * A([1, 1, 1.06]), N, st, cl); n1 = fbm3(Q * 22, 5, 3); n2 = fbm3(Q * 90, 6, 2); c = lerp(c, c * A([.86, .92, .96]), np.full(len(P), .8)); sc = near(Q, (-.020, .024, .012), (.034, .02, .0085), .30); c = over(c, shades(.5 + .5 * n2, (.50, .43, .36), (.66, .60, .51)), sc * .70); h = h * (1 - sc) + .25 * n2 * sc
        for i in range(3): L = near(Q, (.030 - .016 * i, .03, -.012 - .002 * i), (.0026, .03, .013), .4); c = over(c, (.62, .57, .47), L * .6); h = h - L * .3                  # three old strokes from a beak
        return c, h, r + .10 * sc
    return s, pt, None, dict(L=3, cells=o["cells"])
def fish_scarred_mesh(seed):
    """Old scarred fish that rolls on its side and rubs itself on the gravel: strongly bent, one breast fin half gone, a piece missing from the tail."""
    B = fish_scarred(); b = PBuf(); k = TK; B.add(b, B.mat, seed, 0.); eyes(b, B, "pale", seed); F = lambda cell, r, t, up, th, sd, **q: fin(b, B, cell, A(r) * k, A(t) * k, up, th, sd, **q)
    F("tail", [(-.140, 0, .0165), (-.146, 0, .004), (-.140, 0, -.0085)], [(-.204, 0, .050), (-.196, 0, .034), (-.176, 0, .022), (-.168, 0, .010), (-.182, 0, -.004), (-.196, 0, -.022), (-.206, 0, -.042)], Y, .0026, seed, m=23, cup=.006); F("fin", [(.040, 0, .0440), (.010, 0, .0450), (-.022, 0, .0410)], [(.020, 0, .080), (.004, 0, .070), (-.010, 0, .076), (-.026, 0, .054), (-.046, 0, .058)], Y, .0022, seed + 1, m=19, cup=.004); F("fin", [(-.058, 0, -.0300), (-.076, 0, -.0250), (-.096, 0, -.0170)], [(-.080, 0, -.057), (-.098, 0, -.048), (-.112, 0, -.033)], Y, .0020, seed + 2, cup=.003); F("fin", [(-.086, 0, .0270), (-.094, 0, .0250)], [(-.100, 0, .0420), (-.110, 0, .0350)], Y, .0026, seed + 3, n=5, m=5)
    F("fin", [(.0880, .0225, -.0135), (.0860, .0220, -.0200), (.0840, .0205, -.0255)], [(.0520, .0620, -.0040), (.0440, .0640, -.0170), (.0500, .0560, -.0300)], (0, 1, .4), .0018, seed + 4, cup=.008); F("fin", [(.0880, -.0225, -.0135), (.0860, -.0220, -.0200), (.0840, -.0205, -.0255)], [(.0700, -.0300, -.0140), (.0640, -.0330, -.0200), (.0560, -.0300, -.0270)], (0, -1, .4), .0018, seed + 5, cup=.002)
    for e in (-1, 1): F("fin", [(.0120, e * .0110, -.0400), (.0000, e * .0100, -.0405)], [(-.0120, e * .0230, -.0650), (-.0260, e * .0190, -.0560)], (0, e, 0), .0018, seed + 6, m=7, cup=.003)
    f = curved(b, .110 * k, .260 * k, .078 * k, 1.8); M = pitch(.10) @ rot("x", ROLL); b.xform(M); lo = min(v[:, 2].min() for v in b.V); J = {n: tuple(round(float(x), 4) for x in M @ A(p) - A([0, 0, lo])) for n, p in jt(B.sc, f).items()}; return dict(buf=b.xform(t=(0, 0, -lo)), joints=J)

# =====================================================================================
# SCHOOLS
# =====================================================================================
def school_lee(seed, n=44):
    """Small fish packed into the still water behind a stone: a drop shape, all heads up the current."""
    g = np.random.default_rng(seed); P = []; b = PBuf(); k = 0
    while len(P) < n and k < 60000:
        k += 1; t = g.beta(1.15, 1.7); w = .135 * math.sin(math.pi * min(t * .92 + .10, 1.)) ** .8; u, v = g.normal(0, .5, 2)
        if u * u + v * v > 1: continue
        p = A([.30 - .72 * t, u * w * 1.15, v * w * .85])
        if all(np.linalg.norm((p - q) * A([.70, 1.35, 1.45])) > .052 for q in P): P.append(p)
    for i, p in enumerate(P): b.merge(onefish(key_seed(seed, i), g.uniform(-.45, .45), g.uniform(.80, 1.10) * (1.08 - .25 * max(0, -p[0]))).xform(rot("z", g.normal(0, .06) - .25 * p[1]) @ pitch(g.normal(.02, .05)), p))
    return dict(buf=b)
@animal("SandEel", .00250, px=512, extra=(("tail", .014, .012), ("fin", .080, .008)))
def sandeel():
    s = Sculpt(); s.chain([(.058, 0, 0), (.036, 0, .0002), (.000, 0, .0002), (-.036, 0, .0002), (-.062, 0, .0003), (-.074, 0, .0004)], [.0034, .0052, .0056, .0046, .0027, .0018], .003, .62, n=13); s.bone((.056, 0, -.0002), (.0700, 0, -.0014), .0034, .0010, .003, .72)
    def paint(P, N, st, cl): x, y, z = P.T; up = z / .0052; n1 = fbm3(P * 330, 4, 2); c = shades(sstep(-.9, .95, up), (.800, .800, .765), (.735, .755, .745), (.415, .500, .460), (.150, .225, .200)); c = over(c, (.86, .88, .86), sstep(.0011, .0004, np.abs(z + .0006 - .0004 * n1)) * .55); gl = near(P, (.050, 0, 0), (.0016, .01, .004), .5); c = over(c, (.40, .44, .42), gl * .5); e = near(P, (.0590, .0026, .0008), (.0015, .003, .0015), .12) + near(P, (.0590, -.0026, .0008), (.0015, .003, .0015), .12); c = over(c, (.78, .76, .62), np.clip(e, 0, 1)); q = near(P, (.0590, .0026, .0008), (.0009, .003, .0009), .15) + near(P, (.0590, -.0026, .0008), (.0009, .003, .0009), .15); return over(c, (.03, .03, .03), np.clip(q, 0, 1)), 0 * x, .16 + .05 * n1
    return s, paint, None, dict(L=2, cells=dict(tail=finroom((.50, .52, .46), (.34, .37, .33), 9), fin=finroom((.62, .64, .58), (.50, .53, .48), 26)))
def oneeel(seed, bend, sz=1.):
    """One slim silver fish in a travelling wave. UV2: x = how much this point swings (tail 1), y = its phase."""
    B = sandeel(); b = PBuf(); B.add(b, B.mat, seed, 0.); fin(b, B, "tail", [(-.0730, 0, .0022), (-.0750, 0, .0004), (-.0730, 0, -.0014)], [(-.0890, 0, .0074), (-.0830, 0, .0004), (-.0890, 0, -.0066)], Y, .0006, seed, n=4, m=7); fin(b, B, "fin", [(.022, 0, .0052), (-.020, 0, .0050), (-.058, 0, .0028)], [(.014, 0, .0090), (-.026, 0, .0086), (-.062, 0, .0058)], Y, .0005, seed, n=3, m=9)
    ph = (seed % 97) / 97
    def curve(V): V = V.copy(); k = np.clip((.050 - V[:, 0]) / .130, 0, 1.1); V[:, 1] += bend * .012 * k * np.sin(4.6 * k + ph * 6.28); return V * sz
    b.deform(curve); b.W = [np.stack([np.clip((.050 * sz - v[:, 0]) / (.138 * sz), 0, 1) ** 1.3, np.full(len(v), ph)], 1) for v in b.V]; b.paint(lambda V, C: np.c_[C[:, :3], np.full(len(C), .25 + .5 * ph)]); return b
def school_ribbon(seed, n=60):
    """Slim silver fish that pass along the shore in a narrow winding ribbon, 2.3 m long."""
    g = np.random.default_rng(seed); P = []; b = PBuf(); k = 0; cy = lambda x: .17 * np.sin(x * 2.9 + .5) + .05 * np.sin(x * 6.3); dy = lambda x: (cy(x + .01) - cy(x - .01)) / .02; cz = lambda x: .05 * np.sin(x * 2.1 - .8)
    while len(P) < n and k < 80000:
        k += 1; x = g.uniform(-1.12, 1.08); w = .075 * (1 - .55 * abs(x)) * (1 + .3 * math.sin(x * 7)); u, v = g.normal(0, .55, 2)
        if u * u + v * v > 1.4: continue
        p = A([x, cy(x) + u * w, cz(x) + v * w * .75])
        if all(np.linalg.norm((p - q) * A([.42, 1.5, 1.5])) > .040 for q in P): P.append(p)
    for i, p in enumerate(P): b.merge(oneeel(key_seed(seed, i), g.uniform(.6, 1.2), g.uniform(.82, 1.15)).xform(rot("z", math.atan(dy(p[0])) + g.normal(0, .05)) @ pitch(-.05 * math.cos(p[0] * 2.1 - .8) + g.normal(0, .04)), p))
    return dict(buf=b)
def school_ring(seed, n=30):
    """Fish that circle slowly round a quiet spot: an open, tilted ring with three stragglers coming in."""
    g = np.random.default_rng(seed); P = []; b = PBuf(); k = 0; R = .62; tl = rot("x", .20)
    while len(P) < n and k < 60000:
        k += 1; a = g.uniform(.0, 5.35); r = R + g.normal(0, .10); z = g.normal(0, .085)
        if abs(r - R) > .20 or abs(z) > .19: continue
        p = tl @ A([r * math.cos(a), r * math.sin(a), z])
        if all(np.linalg.norm((p - q[0]) * A([1, 1, 1.5])) > .135 for q in P): P.append((p, a + math.pi / 2, .9))
    P += [(A([.86, -.62, -.10]), 2.30, .4), (A([1.04, -.36, -.02]), 2.05, .4), (A([1.10, -.74, -.16]), 2.45, .3)]
    for i, (p, a, q) in enumerate(P): b.merge(one("shoal", key_seed(seed, i), -q + g.uniform(-.5, .5), g.uniform(.52, .74)).xform(rot("z", a + g.normal(0, .08)) @ rot("x", -.12) @ pitch(g.normal(0, .07)), p))
    return dict(buf=b)

# =====================================================================================
# LIZARDS
# =====================================================================================
def lizhead(O, yaw, pit=0., roll=0., k=1.): return Head(O, aim(pit, yaw, roll), k, O0=LZ_HEAD0)
def lizleg(hip, knee, wrist, foot, k=1.): return [hip, knee, wrist, foot]
CU = 1.05; CUR = .078
def _c(a, r, z): return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)
CU_H = lizhead(_c(196, .060, .0170), -84 + 24, 4, 0, CU); CUsp = [_c(170, .070, .0170), _c(136, .078, .0180), _c(78, .080, .0190), _c(22, .078, .0170), _c(-26, .084, .0120), _c(-70, .094, .0085), _c(-118, .100, .0060), _c(-158, .094, .0036)]; CUsr = A([.0140, .0148, .0208, .0158, .0104, .0074, .0046, .0018]) * CU
CUL = {(1, 1): [_c(138, .064, .016), _c(150, .036, .020), _c(176, .030, .0085), _c(188, .032, .0048)], (1, -1): [_c(140, .092, .016), _c(128, .112, .019), _c(146, .116, .0085), _c(150, .114, .0048)], (0, 1): [_c(28, .064, .014), _c(50, .040, .021), _c(10, .036, .0085), _c(2, .034, .0048)], (0, -1): [_c(26, .092, .014), _c(46, .118, .021), _c(18, .124, .0085), _c(14, .126, .0048)]}
@animal("LizardCurled", .0021, extra=(("limb", .021, .054),), split=True)
def lizard_curled(): s, m = liz(CUsp, CUsr, CU, CU_H, CUL, .96); s.pad = 9; _, paint, _, o = lizard.raw(); return s, m.paint(paint), None, dict(m=m, cells=o["cells"], L=3)
def shuteyes(b, B, H, ke, op, seed):
    """Eyes with half closed lids: the lower part of the ball is covered by a scaly cap."""
    for e in (-1, 1): n = H.dir(.25, e * .92, .30); c = H(.0065, e * .0122, .0043); r = .0029 * H.k * ke; eye(b, c, r, n, "amber", seed, 14)
def lizard_curled_mesh(seed, niche=True):
    """Lizard curled up in a hollow of the rock, tail round its feet."""
    B = lizard_curled(); b = PBuf(); B.add(b, B.mat, seed, 0.); shuteyes(b, B, CU_H, .92, .4, seed); toes(b, B, CUL, CU, {(1, 1): -90, (1, -1): -98, (0, 1): 150, (0, -1): 128}); hu = [disc_hull(.115, 0, .045, 10)]
    if niche:
        c = rg.crag(seed, [((-.012, .035, .046), (.205, .180, .085), .03), ((.050, .120, .100), (.150, .095, .085), .04), ((-.130, .090, .085), (.090, .095, .080), .03)], [((0, -.012, .046), .168, .02)], .0085, moss=.45, wet=.10, amp=.9)
        z0 = .056; b = b.xform(t=(0, 0, z0)); hu = [[(x, y, z + z0) for x, y, z in hu[0]]]
        from rest_beasts import patch
        patch(b, seed + 3, .142, .136, lambda x, y: z0 + .0008 * fbm3(np.stack([x * 60, y * 60, 0 * x], 1), 5, 2) + .0010, "M_BM_JointGrit", wet=lambda x, y: 0 * x, nr=14, na=48, dive=-z0 + .024); b.merge(c); hu += [box_hull(-.21, .21, -.11, .22, 0, z0), box_hull(-.21, .20, .12, .23, z0, .17), box_hull(-.21, -.13, -.02, .16, z0, .14)]; return dict(buf=b, hulls=hu, joints={k: (p[0], p[1], round(p[2] + z0, 4)) for k, p in B.sc.joints.items()})
    return dict(buf=b, joints=B.sc.joints, hulls=hu)

WK = 1.30; WZ = .098                                                   # top of the drift log
WK_H = lizhead((.1140, .0060, WZ + .0450), 14, -12, 0, WK); WKsp = [(.0900, .0030, WZ + .0380), (.0560, 0, WZ + .0320), (-.0060, -.0030, WZ + .0270), (-.0790, .0020, WZ + .0235), (-.1420, .0100, WZ + .0160), (-.2150, .0040, WZ + .0100), (-.2850, -.0420, WZ - .0140), (-.3300, -.0740, WZ - .0560)]; WKsr = A([.0140, .0146, .0195, .0150, .0100, .0072, .0050, .0024]) * WK
WKL = {(1, 1): [(.0580, .0180, WZ + .0250), (.0500, .0470, WZ + .0250), (.0720, .0560, WZ - .0040), (.0760, .0590, WZ - .0130)], (1, -1): [(.0580, -.0180, WZ + .0250), (.0420, -.0460, WZ + .0250), (.0540, -.0560, WZ - .0040), (.0580, -.0590, WZ - .0130)], (0, 1): [(-.0700, .0190, WZ + .0200), (-.0380, .0480, WZ + .0230), (-.0700, .0600, WZ - .0060), (-.0720, .0620, WZ - .0150)], (0, -1): [(-.0700, -.0150, WZ + .0200), (-.0480, -.0460, WZ + .0230), (-.0880, -.0580, WZ - .0060), (-.0900, -.0600, WZ - .0150)]}
@animal("LizardWater", .0026, extra=(("limb", .026, .066), ("crest", .090, .014)), split=True)
def lizard_water():
    s, m = liz(WKsp, WKsr, WK, WK_H, WKL, 1.04); _, paint, _, o = lizard.raw(); p = catmull_path(WKsp, 40)
    for i in range(20, 39): t = (i - 20) / 18; h_ = .0165 * math.sin(math.pi * min(t * .85 + .15, 1)) ** .7 * WK; d = p[i + 1] - p[i - 1]; s.ball(p[i], A([np.linalg.norm(d) * .75, .0042 * WK * (1.1 - .7 * t), h_]), .004 * WK, R=np.stack([unit(d), unit(np.cross(Z, d)), np.cross(unit(d), unit(np.cross(Z, d)))], 1))        # rudder tail, tall and thin
    def extra(P, N, Q, c, h, r, st, cl): t, _ = arclen(Q, LZ); n1 = fbm3(P * 42, 5, 3); up = sstep(-.35, .2, N[:, 2]); g = shades(.5 + .5 * n1, (.085, .105, .080), (.150, .180, .125), (.250, .275, .180)); c = lerp(c, g, .80 * up); c = over(c, (.50, .47, .30), sstep(.0055, .0020, np.abs(np.abs(P[:, 1]) - .0135 * WK)) * (t < .16) * up * .55); c = over(c, (.62, .40, .20), (1 - up) * .5); return c, h * .8, np.clip(r - .22, .16, 1)
    cells = dict(o["cells"]); cells["crest"] = finroom((.17, .20, .14), (.10, .12, .09), 34); return s, m.paint(paint, extra), None, dict(m=m, cells=cells, L=3)
def lizard_water_mesh(seed, log=True):
    """Water lizard on a stranded trunk: dark, wet, with a tall rudder tail and a low crest."""
    B = lizard_water(); b = PBuf(); B.add(b, B.mat, seed, 0.); lizeyes(b, WK_H, 1.0, seed); toes(b, B, WKL, WK, {(1, 1): 10, (1, -1): 6, (0, 1): -8, (0, -1): 6}); hu = [box_hull(-.12, .16, -.06, .06, WZ - .01, WZ + .065)]
    if log: rg.driftlog(b, seed, [(-.42, .085, .058), (-.18, .020, .050), (.10, -.006, .046), (.36, .040, .050)], (.050, .054, .052, .044)); [rg.driftlog(b, seed + 3 + i, P, r, k=16, n=18) for i, (P, r) in enumerate((([(.215, .010, .060), (.250, -.040, .110), (.262, -.075, .150)], (.022, .016, .011)), ([(-.300, .050, .060), (-.322, .110, .078), (-.330, .138, .086)], (.020, .016, .013))))]; hu += [[(x, y, z) for x, y0 in ((-.43, .085), (.37, .04)) for y in (y0 - .045, y0 + .045) for z in (0, .10)]]; return dict(buf=b, joints=B.sc.joints, hulls=hu, )
    return dict(buf=b.xform(t=(0, 0, -WZ + .016)), joints={k: (p[0], p[1], round(p[2] - WZ + .016, 4)) for k, p in B.sc.joints.items()}, hulls=[box_hull(-.12, .16, -.06, .06, .005, .08)])

RG = 1.18; RG_H = lizhead((.0820, .0420, .0420), 74, -8, 0, RG); RGsp = [(.0760, .0190, .0370), (.0560, -.0080, .0310), (-.0030, -.0090, .0260), (-.0720, .0030, .0215), (-.1210, .0050, .0150), (-.1580, -.0060, .0110), (-.1920, -.0240, .0085), (-.2180, -.0460, .0052)]; RGsr = A([.0140, .0146, .0202, .0154, .0108, .0088, .0068, .0032]) * RG
RGL = {(1, 1): [(.0560, .0080, .0260), (.0560, .0400, .0360), (.0820, .0560, .0400), (.0900, .0620, .0340)], (1, -1): [(.0540, -.0260, .0260), (.0320, -.0540, .0280), (.0520, -.0680, .0100), (.0560, -.0700, .0056)], (0, 1): [(-.0640, .0200, .0210), (-.0340, .0510, .0270), (-.0660, .0640, .0100), (-.0680, .0660, .0056)], (0, -1): [(-.0640, -.0130, .0210), (-.0560, -.0520, .0270), (-.0980, -.0570, .0100), (-.1000, -.0590, .0056)]}
@animal("LizardRegrown", .0024, extra=(("limb", .024, .060),), split=True)
def lizard_regrown():
    s, m = liz(RGsp, RGsr, RG, RG_H, RGL, 1.); _, paint, _, o = lizard.raw()
    def extra(P, N, Q, c, h, r, st, cl): t, d = arclen(P, RGsp); n1 = fbm3(P * 60, 5, 3); new = sstep(.202, .208, t + .002 * n1); c2 = shades(.5 + .5 * n1, (.225, .205, .175), (.330, .300, .250)); ring = sstep(.0035, .0012, np.abs(t - .205)); c = lerp(c, c2, new); return over(c, (.12, .105, .09), ring * .7), h * (1 - new * .75), r + .06 * new
    return s, m.paint(paint, extra), None, dict(m=m, cells=o["cells"], L=3)
def lizard_regrown_mesh(seed):
    """Lizard that has lost its tail once: the new end is short, thick and plain. It looks back over its shoulder with one forefoot lifted."""
    B = lizard_regrown(); b = PBuf(); B.add(b, B.mat, seed, 0.); lizeyes(b, RG_H, 1., seed); toes(b, B, RGL, RG, {(1, 1): 24, (1, -1): 10, (0, 1): 0, (0, -1): 16}); return dict(buf=b, joints=B.sc.joints)

W_ = "middle of the school; put it under water"
ROWS = [(1928, "Crab_UnderALedge", crab_hidden_mesh, dict(zm=.06, lens=60, up=.12, az=-40, fill=1.02, close=dict(at=(.03, 0, .03), dist=.34, pitch=16, az=-28), pivot="under the crab on the sand, looking along +X", notes="Crab pressed into the sand under a ledge, sand on its shell, claws folded."), {}),
        (1928, "Crab_Buried_Alone", crab_hidden_mesh, dict(zm=.02, lens=80, up=.12, az=-44, fill=.95, close=dict(at=(.02, 0, .02), dist=.26, pitch=20, az=-34), pivot="under the crab on the sand, looking along +X; the shell reaches below z = 0", notes="The same crab without ledge and sand: the lower part of the shell lies under z = 0."), dict(C_, kw=dict(den=False))),
        (2428, "Crab_Swimming", crab_swimming_mesh, dict(zm=.045, lens=80, up=.14, az=-50, fill=.98, close=dict(at=(-.02, 0, .05), dist=.36, pitch=26, az=-128), notes="Swimming crab: flat grey-green shell with a spine on each side, last pair of legs broadened to paddles."), {}),
        (2928, "Crab_ClawGrowingBack", crab_regrown_mesh, dict(zm=.045, lens=80, up=.14, az=-32, fill=.98, close=dict(at=(.06, -.01, .04), dist=.30, pitch=16, az=-22), notes="Crab with six walking legs instead of eight, a large left claw and a small pale right one that is growing back."), {}),
        (1929, "Fish_RestingOnTheBottom", fish_bottom_mesh, dict(zm=.04, lens=80, up=.12, az=-52, fill=.98, close=dict(at=(.08, 0, .04), dist=.30, pitch=18, az=-40), pivot="on the river bed under the body, looking along +X", notes="Bottom fish at rest: broad head, eyes on top, breast fins spread on the ground, two back fins."), {}),
        (2429, "Fish_SeaRunSilver", fish_searun_mesh, dict(zm=0, lens=80, up=.07, az=-66, fill=.96, ground=False, close=dict(at=(.12, 0, 0), dist=.52, pitch=6, az=-62), pivot="middle of the body", notes="Sea-run fish fresh from salt water: slim, silver, dark back, deeply forked tail."), {}),
        (2929, "Fish_ScarredRubbing", fish_scarred_mesh, dict(zm=.05, lens=80, up=.16, az=112, fill=.98, close=dict(at=(.03, 0, .06), dist=.40, pitch=30, az=104), pivot="on the river bed under the body, looking along +X", notes="Old scarred fish that rolls on its side and rubs on the gravel: right breast fin and tail are damaged."), {}),
        (1930, "SmallFish_InTheLeeOfAStone", school_lee, dict(zm=0, lens=70, up=.10, az=-68, fill=.98, ground=False, close=dict(at=(.10, 0, 0), dist=.52, pitch=8, az=-60), pivot=W_, hulls=[box_hull(-.44, .36, -.18, .18, -.14, .14)], notes="44 small fish packed into the still water behind a stone, all heads up the current."), {}),
        (2430, "SilverRibbon_AlongTheShore", school_ribbon, dict(zm=0, lens=60, up=.40, az=-74, fill=.98, ground=False, close=dict(at=(.35, .12, 0), dist=.75, pitch=14, az=-66), pivot=W_, hulls=[box_hull(-1.2, 1.2, -.32, .32, -.14, .14)], notes="60 slim silver fish, 11 to 17 cm long, in a winding ribbon."), {}),
        (2930, "LooseRing_WithStragglers", school_ring, dict(zm=0, lens=55, up=.80, az=-66, fill=.98, ground=False, close=dict(at=(.40, -.45, -.05), dist=1.05, pitch=18, az=-58), pivot="middle of the ring; put it under water", hulls=[box_hull(-.86, 1.2, -.92, .86, -.34, .34)], notes="33 fish circling in an open ring, three of them just coming in."), {}),
        (1932, "Lizard_CurledInAHollow", lizard_curled_mesh, dict(zm=.10, lens=66, up=.26, az=-84, fill=1.02, close=dict(at=(0, -.02, .08), dist=.42, pitch=38, az=-86), pivot="middle of the hollow at ground level", notes="Lizard curled up in a weathered hollow of the rock, tail round its feet."), {}),
        (1932, "Lizard_Curled_Alone", lizard_curled_mesh, dict(zm=.02, lens=80, up=.22, az=-84, fill=.95, close=dict(at=(-.03, -.02, .02), dist=.26, pitch=34, az=-100), pivot="middle of the ring on the ground", notes="The same lizard without the rock."), dict(C_, kw=dict(niche=False))),
        (2432, "WaterLizard_OnDriftwood", lizard_water_mesh, dict(zm=.10, lens=66, up=.14, az=-60, fill=1.0, close=dict(at=(.04, 0, .125), dist=.42, pitch=14, az=-54), pivot="under the trunk at ground level", notes="Dark water lizard with a tall rudder tail on a stranded trunk."), {}),
        (2432, "WaterLizard_Alone", lizard_water_mesh, dict(zm=.03, lens=76, up=.12, az=-60, fill=.98, close=dict(at=(-.18, 0, .02), dist=.40, pitch=12, az=-70), pivot="between the feet on the branch or stone it sits on", notes="The same lizard without the trunk; the tail hangs below the pivot."), dict(C_, kw=dict(log=False))),
        (2932, "Lizard_RegrownTail", lizard_regrown_mesh, dict(zm=.03, lens=80, up=.30, az=-112, fill=1.0, close=dict(at=(.05, .02, .03), dist=.30, pitch=18, az=22), notes="Lizard looking back over its shoulder with the left forefoot lifted; the end of its tail has grown back short and plain."), {})]
