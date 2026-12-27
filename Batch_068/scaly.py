"""Lizards of Batch_040: hatchling (ORRA-0932) and large old one (ORRA-1432). Scale rows follow the spine of the new pose."""
from pose_base import *

L0r = [.0140, .0145, .0200, .0150, .0092, .0062, .0040, .0018]
def liz(sp, sr, k, H, legs, ke=1., jowl=0.):
    """sp = spine points from the back of the head to the tip of the tail, sr = radii, legs = joints of the four legs {(fore, side): [hip, knee, wrist, foot]}."""
    s = Sculpt(); m = Repose(); s.chain(sp, sr, .010 * k, 1.35, (0, 0, 1), n=34); mid = A(sp[2]); s.ball(mid - A([0, 0, .003]) * k, A([.046, .0255, .0165]) * k, .010 * k, R=frame3(A(sp[1]) - A(sp[3]), Y)); M = H.M; q = H; B_ = lambda p, r, kk, **o: s.ball(q(*p), A(r) * H.k, kk * H.k, R=M, **o)
    B_((0, 0, 0), (.0165, .0150, .0110), .006); s.bone(q(.0035, 0, -.0010), q(.0260, 0, -.0030), .0105 * H.k, .0056 * H.k, .006 * H.k, 1.15, M[:, 1]); s.both(lambda e: B_((.0055, e * .0088, .0065), (.0072 * ke, .0048 * ke, .0042 * ke), .004)); s.bone(q(-.012, 0, -.002), A(sp[0]) + (A(sp[1]) - A(sp[0])) * .5, .0128 * H.k, sr[0], .008 * k, 1.12, M[:, 1])
    if jowl: s.both(lambda e: B_((-.0060, e * .0085, -.0045), (.0100, .0070 * jowl, .0070), .005)); B_((.004, 0, -.0095), (.0110, .0050, .0060 * jowl), .006)
    for e in (-1, 1): B_((.0065, e * .0128, .0040), A((.0036, .0030, .0030)) * ke, .0012, neg=True); B_((.0300, e * .0030, -.0003), (.0010, .0010, .0009), .0008, neg=True); B_((-.0095, e * .0150, -.0005), (.0020, .0022, .0030), .0012, neg=True)
    m.head(H, (-.010, 0, 0), (.024, 0, -.002), .012, 1.3); m.chain(sp, LZ, sr, L0r, ref=(0, 0, 1.), ref0=(0, 0, 1.))
    for (f, e), P in legs.items():
        r = A([.0068, .0050, .0036] if f else [.0085, .0062, .0040]) * k; s.chain(P[:3], r, .005 * k, n=6); s.ball(P[3], A([.0054, .0050, .0030]) * k, .003 * k); m.chain(P[:3], [(.046, e * .014, .021), (.040, e * .034, .023), (.058, e * .043, .0085)] if f else [(-.052, e * .013, .018), (-.030, e * .037, .0225), (-.056, e * .046, .0085)], r, [.0068, .0050, .0036] if f else [.0085, .0062, .0040])
        if e > 0: s.joint(**{f"{'fore' if f else 'hind'}_{n}_l": P[i] for i, n in enumerate(("root", "mid", "low"))})
    s.joint(pelvis=sp[3], spine=sp[2], chest=(A(sp[1]) + A(sp[2])) / 2, neck=sp[0], head=H(-.006, 0, 0), jaw=H(-.004, 0, -.005), tail_1=sp[4], tail_2=sp[5], tail_3=sp[6]); return s, m
def toes(b, B, legs, k, yaw):
    for (f, e), P in legs.items():
        az0, L = (18, (.011, .015, .017, .014, .010)) if f else (40, (.010, .015, .020, .024, .014)); w = math.radians(yaw.get((f, e), 0))
        for i, l in enumerate(L): a = math.radians(az0 - 52 + i * 27); d = A([math.cos(a) * math.cos(w) - e * math.sin(a) * math.sin(w), math.cos(a) * math.sin(w) + e * math.sin(a) * math.cos(w), 0]); z = P[3][2]; p = A([P[3][0], P[3][1], z - .0012 * k]) + d * .003 * k; l = l * k; twig(b, B, "limb", [p, p + d * l * .35 + Z * .0014 * k, p + d * l * .72 + Z * .0006 * k, p + d * l - Z * .0014 * k], A((.0015, .0011, .0010, .0003)) * k, 6)
def lizeyes(b, H, ke, seed): [eye(b, H(.0065, e * .0122, .0043), .0029 * H.k * ke, H.dir(.25, e * .92, .30), "amber", seed, 14) for e in (-1, 1)]
LZ_HEAD0 = (.0885, 0, .0295)
HA = .46; HA_H = Head((.0440, .0046, .0165), aim(-6, 22), HA * 1.38, O0=LZ_HEAD0); HAsp = [(.0350, .0020, .0128), (.0240, -.0006, .0112), (.0010, -.0010, .0098), (-.0250, .0010, .0085), (-.0480, -.0030, .0058), (-.0650, -.0170, .0042), (-.0600, -.0350, .0030), (-.0420, -.0400, .0020)]; HAsr = A([.0142, .0140, .0168, .0135, .0088, .0060, .0040, .0018]) * HA
HAL = {(1, 1): [(.0215, .0062, .0095), (.0190, .0152, .0108), (.0280, .0196, .0040), (.0296, .0203, .0021)], (1, -1): [(.0215, -.0066, .0095), (.0150, -.0156, .0104), (.0190, -.0215, .0040), (.0204, -.0225, .0021)], (0, 1): [(-.0225, .0062, .0082), (-.0120, .0164, .0104), (-.0240, .0212, .0040), (-.0236, .0222, .0021)], (0, -1): [(-.0225, -.0050, .0082), (-.0160, -.0168, .0100), (-.0290, -.0200, .0040), (-.0292, -.0212, .0021)]}
@animal("LizardYoung", .00098, extra=(("limb", .009, .024),), split=True)
def lizard_young():
    s, m = liz(HAsp, HAsr, HA, HA_H, HAL, 1.22); _, paint, _, o = lizard.raw()
    def extra(P, N, Q, c, h, r, st, cl): t, _ = arclen(Q, LZ); n1 = fbm3(P * 130, 5, 2); up = sstep(-.35, .15, N[:, 2]); band = sstep(.15, .55, np.sin(t * 190 + 1.2 * n1)); c = lerp(c, shades(.5 + .4 * n1, (.47, .43, .315), (.60, .55, .41)), .45 * up); c = over(c, (.125, .118, .098), band * up * sstep(.035, .055, t) * .85); c = over(c, (.47, .245, .125), sstep(.155, .235, t) * .75 * up * (1 - band)); return c, h * .6, r
    return s, m.paint(paint, extra), None, dict(m=m, cells=o["cells"], L=3)
def lizard_young_mesh(seed):
    """Hatchling: large head, dark bands, tail curled round."""
    B = lizard_young(); b = PBuf(); B.add(b, B.mat, seed, 0.); lizeyes(b, HA_H, 1.22, seed); toes(b, B, HAL, HA, {(1, 1): 0, (1, -1): 24, (0, 1): 0, (0, -1): 10}); return dict(buf=b, joints=B.sc.joints)
OL = 1.72; OL_H = Head((.1560, -.0100, .1010), aim(-14, -20), OL * 1.02, O0=LZ_HEAD0); OLsp = [(.1300, -.0020, .0860), (.0900, .0030, .0600), (.0080, .0060, .0380), (-.0950, -.0060, .0330), (-.1850, .0060, .0220), (-.2700, .0580, .0150), (-.3560, .0660, .0100), (-.4300, .0050, .0056)]; OLsr = A([.0165, .0172, .0205, .0160, .0104, .0068, .0043, .0018]) * OL
OLL = {(1, 1): [(.0850, .0240, .0530), (.0780, .0620, .0440), (.1050, .0730, .0150), (.1105, .0745, .0078)], (1, -1): [(.0850, -.0200, .0530), (.0600, -.0580, .0440), (.0760, -.0740, .0150), (.0810, -.0765, .0078)], (0, 1): [(-.0850, .0190, .0310), (-.0420, .0640, .0390), (-.0880, .0800, .0150), (-.0875, .0835, .0074)], (0, -1): [(-.0850, -.0270, .0310), (-.0620, -.0700, .0380), (-.1130, -.0800, .0150), (-.1125, -.0840, .0074)]}
@animal("LizardOld", .0033, extra=(("limb", .034, .086),), split=True)
def lizard_old():
    s, m = liz(OLsp, OLsr, OL, OL_H, OLL, .90, 1.25); _, paint, _, o = lizard.raw()
    def extra(P, N, Q, c, h, r, st, cl): t, _ = arclen(Q, LZ); n1 = fbm3(P * 26, 5, 3); K = Q - A(LZ_HEAD0); th = near(K, (.000, 0, -.012), (.022, .012, .009), .5); c = over(c, (.60, .36, .17), th * .75); c = lerp(c, c * A([.80, .86, .84]), .8 * sstep(-.1, .3, n1)); c = over(c, (.42, .44, .36), sstep(.18, .42, n1) * .35); return c, h * 1.5, r
    return s, m.paint(paint, extra), None, dict(m=m, cells=o["cells"], L=3)
def lizard_old_mesh(seed):
    """Large old lizard basking with raised chest, a crest of horn scales from the neck to the tail."""
    B = lizard_old(); b = PBuf(); B.add(b, B.mat, seed, 0.); lizeyes(b, OL_H, .90, seed); toes(b, B, OLL, OL, {(1, 1): 0, (1, -1): 14, (0, 1): 0, (0, -1): 18}); q = catmull_path(OLsp, 62); T = nrm(np.gradient(q, axis=0)); sc = B.sc; g = np.random.default_rng(seed)
    for i in range(2, 50):
        up = unit(Z - T[i] * T[i][2]); r = np.linspace(.0, .06, 121); v = sc.at(q[i] + r[:, None] * up); j = int(np.argmax(v > 0)); p = q[i] + up * (r[j] - .0012); f = np.interp(i, [2, 10, 24, 50], [.45, 1., .75, .22]) * g.uniform(.85, 1.15); s_ = np.cross(up, T[i]); h_, l_ = .0125 * f, .0078 * f + .001
        twig(b, B, "limb", [p, p + up * h_ * .55 + T[i] * l_ * .35, p + up * h_ + T[i] * l_ * 1.1], (l_ * .36, l_ * .26, .0004), 6)
    return dict(buf=b, joints=B.sc.joints)
def catmull_path(P, n): P = A(P, float); t = np.linspace(0, len(P) - 1, n); return np.stack([catmull(P[:, i], t) for i in range(3)], 1)
