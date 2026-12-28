"""Insects, crab, fish, shells, anemones, nests and burrows of Batch_040: small or young (ORRA-0925 to 0931, 0937 to 0940) and large ones (ORRA-1425 to 1431, 1437 to 1440)."""
from pose_base import *
from orra_flora import worley2
from orra_plants import *
from orra_plants import path
from orra_fittings import *
from orra_birds import scute, pitch
from orra_small import *
from orra_small import WINGS, SHELL, CLAM, ANEM, EGG

def carried(raw, k, C=(0, 0, 0), c0=(0, 0, 0)):
    """Repose for a body that only changes its size."""
    m = Repose(); m.rigid(C, np.eye(3), k, c0, (-.001, 0, 0), (.001, 0, 0), .01); return m
def tint(fn, k, add=(0, 0, 0), wear=0.):
    """The same wing or fin pattern in other shades; wear = rubbed scales and a ragged rim."""
    def go(u, v):
        c, h, r = fn(u, v); c = c * A(k) + A(add)
        if wear: q = np.sin(u * 57 + 7 * np.sin(v * 23)) * np.sin(v * 71 + 5 * np.sin(u * 31)); c = over(c, (.42, .40, .37), sstep(.45, .85, q) * wear * sstep(.35, .95, v))
        return np.clip(c, 0, 1), h, r
    return go
STONE = "M_BM_LimestoneWeathered"

# =====================================================================================
# 0925 SMALL MOTH, wings folded like a roof   1425 LARGE MOTH, wings spread with eye spots
# =====================================================================================
@animal("MothSmall", .00042, extra=(("fore", .013, .024), ("leg", .0020, .009)))
def moth_small():
    s = Sculpt(); s.ball((.0040, 0, .0040), (.0050, .0034, .0032), .002); s.ball((.0092, 0, .0036), (.0022, .0023, .0021), .001); s.chain([(.001, 0, .0038), (-.007, 0, .0034), (-.0140, 0, .0026)], [.0028, .0026, .0008], .002, n=8); s.joint(body=(.003, 0, .004), wing_fore_l=(.0052, .0024, .0055))
    def paint(P, N, st, cl): x, y, z = P.T; n1 = fbm3(P * 420, 3, 2); c = shades(.5 + .4 * n1 + .5 * (st - .5), (.36, .345, .29), (.52, .505, .43), (.68, .66, .57)); return over(c, (.22, .21, .175), sstep(.35, .75, np.sin(x * 2500)) * (x < 0) * .6), st * .04, .9 + 0 * x
    def fore(u, v): c, h, r = mothwing(0)(u, v); g = c.mean(-1, keepdims=True); c = g * A([1.04, 1.02, .84]) * 1.12; c = over(c, (.20, .19, .155), sstep(.09, .06, np.hypot((u - .62) * .5, v - .33)) * .9); return over(c, (.245, .285, .225), sstep(.45, .8, np.sin(u * 19 + 3 * v) * np.sin(v * 17)) * .55), h, r
    return s, paint, None, dict(L=5, cells=dict(fore=fore, leg=lambda u, v: (shades(.4 + .4 * np.sin(v * 30), (.24, .23, .19), (.46, .44, .37)), 0 * u, .8 + 0 * u)))
def moth_small_mesh(seed):
    """Small moth, wings folded over the back like a roof, feelers laid back."""
    B = moth_small(); b = PBuf(); B.add(b, B.mat, seed, 0.)
    for e in (-1, 1):
        S_ = unit(A([-.955, e * .20, -.115])); F_ = unit(np.cross(A([0, e * .52, .85]), S_)); F_ = F_ * (1 if F_[1] * e > 0 else -1); U_ = np.cross(S_, F_) * (1 if np.cross(S_, F_)[2] > 0 else -1); wing(b, B, "fore", (.0066, e * .0012, .0072), .0225, [.0022, .0036, .0042, .0046, .0034], [-.0010, -.0016, -.0024, -.0032, -.0030], (S_, F_, U_), .00024, 17, 9, .06, seed)
        eye(b, (.0100, e * .0017, .0038), .0009, (.4, e * .9, .1), "dark", seed, 10); [bugleg(b, B, [(x, e * .0020, .0026), (x + dx * .5, e * .0050, .0030), (x + dx, e * .0066, .0002)], .00026) for x, dx in ((.0070, .0044), (.0035, .0014))]; twig(b, B, "leg", path(1, [(.0106, e * .0010, .0046), (.0088, e * .0044, .0052), (.0030, e * .0068, .0040), (-.0030, e * .0072, .0030)], 0, 11), (.00017, .00013, .00008), 5)
    locks(b, B, B.mat, seed + 1, 300, .0022, .0006, .5, lambda P, N: BACK + 0 * P, lambda P: ((P[:, 0] > -.001) & (P[:, 2] > .003)) * 1.); return dict(buf=b, joints=B.sc.joints)
def moonwing(hind):
    """Wing of the large moth: warm brown with a pale double band and one large eye spot."""
    def fn(u, v):
        n1 = np.sin(u * 27 + 5 * np.sin(v * 11)) * np.sin(v * 37 + 3 * np.sin(u * 9)); fan = (u - .5) * 7 / (1 + .2 * v); vein = sstep(.06, .02, np.abs(np.abs(fan % 1 - .5) - .5)) * (v > .15); c = shades(.42 + .20 * n1 + .30 * (v - .5), (.235, .155, .115), (.375, .260, .190), (.530, .400, .300)); q = v + .035 * np.sin(fan * 2 * np.pi) + .16 * (u - .5) ** 2; c = over(c, (.655, .565, .455), sstep(.022, .012, np.abs(q - .735)) * .95); c = over(c, (.145, .098, .080), sstep(.016, .008, np.abs(q - .762)) + sstep(.020, .010, np.abs(q - .245)) * .8); c = over(c, (.50, .43, .37), sstep(.80, .90, q) * .55)
        d = np.hypot((u - (.40 if not hind else .52)) * .62, v - (.52 if not hind else .50)); r0 = .078 if not hind else .125; c = over(c, (.105, .078, .070), sstep(r0, r0 * .92, d)); c = over(c, (.625, .420, .195), sstep(r0 * .82, r0 * .74, d)); c = over(c, (.130, .165, .205), sstep(r0 * .56, r0 * .48, d)); c = over(c, (.70, .69, .63), sstep(r0 * .20, r0 * .10, np.hypot((u - (.40 if not hind else .52)) * .62 + r0 * .15, v - (.53 if not hind else .52)))); c = over(c, (.17, .115, .09), vein * .45); c = np.where((((u * 13) % 1 < .42) & (v > .965))[..., None], A((.66, .58, .48)), c); return c, vein * .06 + .02 * n1, .9 + 0 * u
    return fn
@animal("MothLarge", .00125, extra=(("fore", .052, .086), ("hind", .050, .060), ("leg", .0050, .024)))
def moth_large():
    s = Sculpt(); s.ball((.0130, 0, .0120), (.0165, .0118, .0104), .006); s.ball((.0300, 0, .0100), (.0066, .0070, .0062), .003); s.chain([(.002, 0, .0112), (-.021, 0, .0104), (-.0440, 0, .0078)], [.0098, .0104, .0030], .005, n=9); s.joint(body=(.009, 0, .012), wing_fore_l=(.017, .008, .015), wing_hind_l=(.005, .008, .0138))
    def paint(P, N, st, cl): x, y, z = P.T; n1 = fbm3(P * 140, 3, 2); c = shades(.5 + .4 * n1 + .5 * (st - .5), (.250, .165, .120), (.395, .275, .200), (.545, .415, .310)); c = over(c, (.155, .105, .085), sstep(.30, .70, np.sin(x * 800)) * (x < 0) * .75); return over(c, (.66, .57, .46), sstep(.0215, .0235, x) * sstep(.0275, .0255, x) * .9), st * .08, .9 + 0 * x
    return s, paint, None, dict(L=7, cells=dict(fore=moonwing(0), hind=moonwing(1), leg=lambda u, v: (shades(.4 + .4 * np.sin(v * 30), (.21, .14, .105), (.45, .33, .24)), 0 * u, .8 + 0 * u)))
def moth_large_mesh(seed):
    """Large moth with raised, spread wings: hind wings with eye spots in view, broad comb feelers."""
    B = moth_large(); b = PBuf(); B.add(b, B.mat, seed, 0.)
    for e in (-1, 1):
        wing(b, B, "hind", (.0020, e * .0062, .0110), .0570, [.0150, .0215, .0215, .0140, .0020], [-.0120, -.0285, -.0330, -.0285, -.0130], ((-.46, e * .885, .03), (.885, e * .46, 0), Z), .00050, 19, 13, .07, seed, None, .0004); wing(b, B, "fore", (.0165, e * .0062, .0142), .0860, [.0060, .0135, .0160, .0170, .0120], [-.0110, -.0270, -.0320, -.0300, -.0130], ((.10, e * .985, .16), (.985, -e * .10, 0), Z), .00056, 23, 13, .08, seed + 1, None, .0004)
        eye(b, (.0325, e * .0052, .0106), .0024, (.4, e * .9, .1), "dark", seed, 12); [bugleg(b, B, [(x, e * .0062, .0072), (x + dx * .5, e * .0150, .0092), (x + dx, e * .0205, .0004)], .00070) for x, dx in ((.0250, .0110), (.0150, .0020))]
    feelers(b, B, "leg", (.0340, .0028, .0124), (.62, .76, .16), .0230, .00050, seed, 17); locks(b, B, B.mat, seed + 1, 900, .0080, .0019, .5, lambda P, N: BACK + 0 * P, lambda P: ((P[:, 0] > -.004) & (P[:, 0] < .027) & (P[:, 2] > .008)) * 1.); locks(b, B, B.mat, seed + 2, 260, .0062, .0017, .3, lambda P, N: BACK + 0 * P, lambda P: (P[:, 0] < -.004) * 1.); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0926 BUTTERFLY FRESH FROM THE CHRYSALIS   1426 LARGE BUTTERFLY BASKING
# =====================================================================================
HUSK = "M_BM_InsectHusk"
def tex_husk(out, n=512):
    """Empty skin of a pupa or larva: thin, brown, ringed. u = round, v = along."""
    y, x = (np.mgrid[0:n, 0:n] + .5) / n; L, F = fbm(n, 5, 5, 4, 961), fbm(n, 50, 50, 3, 962); ring = .5 + .5 * np.sin(2 * np.pi * (y * 9 + .15 * L)); c = ramp(np.clip(.45 + .3 * L + .25 * ring + .2 * F, 0, 1), [(0, (.235, .165, .105)), (.5, (.430, .325, .215)), (1, (.620, .510, .370))]); finish(out, "InsectHusk", .04, c, .22 * ring + .08 * F, .38 + .10 * F, ao_px=(2, 5))
register_material(HUSK, .04, tex_husk)
def scaled_fly(raw, k):
    """Sculpt of the butterfly body in another size."""
    s0, paint, _, o = raw(); s = Sculpt()
    for kind, q, kk, neg, lo, hi, _ in s0.p: s.ball(q[0] * k, q[1] * k, kk * k, neg=neg) if kind == "ball" else s.bone(q[0] * k, q[1] * k, q[2] * k, q[3] * k, kk * k, q[4], q[5], neg=neg)
    s.joint(**{n: A(p) * k for n, p in s0.joints.items()}); return s, (lambda P, N, st, cl: paint(P / k, N, st, cl)), o
@animal("ButterflyFresh", .00062, extra=(("fore", .030, .050), ("hind", .032, .040), ("leg", .0024, .017)))
def fly_fresh(): s, paint, o = scaled_fly(butterfly.raw, .74); return s, (lambda P, N, st, cl: (paint(P, N, st, cl)[0] * A([1.10, 1.06, .98]) + .02, 0 * st, .60 + 0 * st)), None, dict(L=5, cells=dict(fore=tint(flywing(0), (1.05, 1.05, 1.0), (.03, .03, .03)), hind=tint(flywing(1), (1.05, 1.05, 1.0), (.03, .03, .03)), leg=o["cells"]["leg"]))
def butterfly_fresh_mesh(seed, twig_=True):
    """Butterfly that has just crept out: it hangs from its empty chrysalis under a twig, wings still small and soft."""
    B = fly_fresh(); q = PBuf(); B.add(q, B.mat, seed, 0.); k = .74
    for e in (-1, 1):
        S_, F_ = unit(A([-.93, e * .055, .36])), unit(A([.36, 0, .93])); F_ = unit(F_ - S_ * (S_ @ F_)); N_ = A([0, -e, .05]); wing(q, B, "hind", A([.0030, e * .0021, .0136]), .0350, [.0066, .0125, .0125, .0085, .0010], [-.0050, -.0100, -.0125, -.0110, -.0040], (S_ + X * .04, F_, N_), .00036, 21, 13, .10, seed, None, .0011); wing(q, B, "fore", A([.0085, e * .0024, .0142]), .0460, [.0036, .0080, .0098, .0088, .0030], [-.0046, -.0110, -.0135, -.0110, -.0060], (S_, F_, N_), .00038, 23, 13, .10, seed + 1, None, -.0012)
        eye(q, A([.0200, e * .0026, .0178]) * k, .0017 * k, (.42, e * .88, .15), "dark", seed, 12); [bugleg(q, B, [A([x, e * .0030, .0130]) * k, A([x + dx * .45, e * .0095, .0105]) * k, A([x + dx, e * .0070, .0030]) * k], .00036) for x, dx in ((.0150, .0110), (.0090, .0010), (.0045, -.0085))]
    feelers(q, B, "leg", A([.0212, .0014, .0190]) * k, (.70, .42, .58), .0180, .00024, seed, 0, True); locks(q, B, B.mat, seed + 1, 240, .0030, .0008, .45, lambda P, N: BACK + 0 * P, lambda P: ((P[:, 0] > -.001) & (P[:, 0] < .0125)) * 1.); b = PBuf(); R = A([[0, 0, 1.], [0, -1., 0], [1., 0, 0]]); b.merge(q.xform(R, A([.0040, 0, -.0390])))
    pr = [(0, -.0450), (.0022, -.0440), (.0046, -.0390), (.0062, -.0320), (.0066, -.0240), (.0054, -.0150), (.0030, -.0085), (.0012, -.0050), (.0009, -.0030), (0, -.0026)]; w = lambda th, r: r * (1 + .05 * np.sin(5 * th)) * (1 - .30 * sstep(.55, .95, np.cos(th)) * sstep(.0035, .0055, r)); lathe(b, pr, (0, 0, 0), n=26, mat=HUSK, seed=seed, closed=False, rfn=w); g = np.random.default_rng(seed)
    for e in (-1, 1): sheet(b, [[(.0058 + .0020 * t + .0010 * t * t, e * (.0008 + .0034 * t + .0008 * math.sin(s * 9)), -.0440 + .0150 * s + .0016 * t) for t in (0, .5, 1)] for s in np.linspace(0, 1, 7)], HUSK, seed + e, t=.0003)
    if twig_: branch_ = path(seed, [(-.004, -.075, .010), (-.002, -.030, .001), (0, 0, 0), (.001, .035, .001), (-.004, .080, -.006)], 0, 26); limb(b, branch_, np.linspace(.0036, .0026, 26), BARK_OAK, seed, rough=.1); [limb(b, path(seed + i, t, 0, 10), np.linspace(.0018, .0008, 10), BARK_OAK, seed + i, rough=.1) for i, t in enumerate(([(0, .048, 0), (.012, .062, .012), (.018, .074, .028)], [(-.002, -.044, .003), (-.014, -.054, .012), (-.022, -.058, .026)]))]; leaves(b, A([(.018, .074, .028), (.014, .066, .018), (-.022, -.058, .026), (-.004, .080, -.006)]), A([(.5, .4, .7), (.8, -.2, .3), (-.6, -.3, .7), (-.1, 1, -.2)]), Z, A([.030, .026, .028, .030]), A([.015, .013, .014, .015]), CELL["orchard"], LEAF8, .15)
    return dict(buf=b, joints={n: tuple(np.round(R @ A(p) + A([.0040, 0, -.0390]), 4)) for n, p in B.sc.joints.items()})
@animal("ButterflyLarge", .00115, extra=(("fore", .062, .108), ("hind", .068, .086), ("leg", .0042, .030)))
def fly_large(): s, paint, o = scaled_fly(butterfly.raw, 1.42); return s, paint, None, dict(L=7, cells=dict(fore=tint(flywing(0), (1.02, .98, .92), wear=.55), hind=tint(flywing(1), (1.02, .98, .92), wear=.65), leg=o["cells"]["leg"]))
def butterfly_large_mesh(seed):
    """Large old butterfly basking: wings flat and pushed forward, scales rubbed, long hind wings."""
    B = fly_large(); b = PBuf(); B.add(b, B.mat, seed, 0.); k = 1.42
    for e in (-1, 1):
        a = math.radians(7 if e > 0 else 11); s1 = A([0, e * math.cos(a), math.sin(a)]); n1 = A([0, -e * math.sin(a), math.cos(a)]); dr = lambda f: (s1 * math.sqrt(1 - f * f) + X * f, X * math.sqrt(1 - f * f) - s1 * f, n1); o = A([0, e * .0042, 0])
        wing(b, B, "hind", o + A([.0052, 0, .0258]) - n1 * .0005, .0880, [.0130, .0270, .0280, .0170, .0010], [-.0120, -.0310, -.0390, -.0380, -.0200], dr(-.62), .00058, 23, 15, .05, seed, None, .0008); wing(b, B, "fore", o + A([.0160, 0, .0272]) + n1 * .0005, .1120, [.0070, .0165, .0225, .0245, .0110], [-.0095, -.0260, -.0330, -.0270, -.0150], dr(.40), .00062, 25, 15, .06, seed + 1, None, .0008)
        eye(b, A([.0200, e * .0026, .0178]) * k, .0017 * k, (.42, e * .88, .15), "dark", seed, 12); [bugleg(b, B, [A([x, e * .0030, .0130]) * k, A([x + dx * .45, e * .0100, .0135]) * k, A([x + dx * .8, e * .0135, .0040]) * k, A([x + dx, e * .0150, .0003]) * k], .00062) for x, dx in ((.0140, .0085), (.0085, .0000), (.0040, -.0100))]
    feelers(b, B, "leg", A([.0212, .0014, .0190]) * k, (.86, .46, .22), .0400, .00042, seed, 0, True); locks(b, B, B.mat, seed + 1, 420, .0052, .0014, .45, lambda P, N: BACK + 0 * P, lambda P: ((P[:, 0] > -.001) & (P[:, 0] < .0235)) * 1.); return dict(buf=b, joints=B.sc.joints)

# =====================================================================================
# 0927 DRAGONFLY FRESH FROM THE LARVA SKIN   1427 LARGE DRAGONFLY ON A POST
# =====================================================================================
def dragon(name, h, k, wide, col):
    """Body of the dragonfly in another size and build; wide = width of the abdomen, col(c, x, z) = change of colour."""
    @animal(name, h, extra=(("leg", .0030 * k, .018 * k),))
    def make():
        s = Sculpt(); q = lambda *p: A(p) * k; s.ball(q(.0060, 0, .0050), A([.0085, .0050, .0064]) * k, .003 * k); s.ball(q(.0165, 0, .0042), A([.0030, .0030, .0032]) * k, .002 * k); s.chain([q(-.001, 0, .0058), q(-.0100, 0, .0064), q(-.034, 0, .0058), q(-.0520, 0, .0050)], A([.0034, .0023 * wide[0], .0021 * wide[1], .0017]) * k, .002 * k, wide[2], n=16); s.both(lambda e: s.bone(q(-.0530, e * .0008, .0050), q(-.0570, e * .0016, .0052), .0008 * k, .0003 * k, .0008 * k)); s.joint(body=q(.005, 0, .005), wing_fore_l=q(.0085, .0026, .0106), wing_hind_l=q(.0040, .0026, .0104), abdomen=q(-.004, 0, .006)); _, paint, _, o = dragonfly.raw()
        def pt(P, N, st, cl):
            c, h_, r = paint(P / k, N, st, cl); x = P[:, 0] / k; f = (-(x + .004) / .0053) % 1; ring = sstep(.14, .02, np.minimum(f, 1 - f)) * sstep(-.003, -.006, x); hair = fbm3(P * (420 / k), 31 + len(name), 3) * sstep(-.004, .002, x)          # grooves between the segments, fine hair on the thorax
            return col(c, x, P[:, 2] / k), h_ - .055 * ring + .045 * hair + .012 * fbm3(P * (900 / k), 7 + len(name), 2), r
        return s, pt, None, dict(L=4, cells=o["cells"])
    return make
dragon_young = dragon("DragonflyYoung", .00056, .74, (1.0, .95, 1.), lambda c, x, z: lerp(c, c.mean(1)[:, None] * A([1.10, 1.08, .80]) + A([.14, .14, .08]), .75 + 0 * x))
dragon_large = dragon("DragonflyLarge", .00105, 1.45, (1.75, 1.95, 1.45), lambda c, x, z: lerp(c, c.mean(1)[:, None] * .55 + A([.215, .275, .315]), sstep(-.004, -.014, x) * .80))
HUSK_L = [(.0125, 0, .0032), (.0060, 0, .0038), (-.0040, 0, .0040), (-.0140, 0, .0034), (-.0215, 0, .0024)]
def larva_skin(b, seed):
    """Cast skin of the larva, split along the back, head up on the stalk. Local: along +X, feet at z = 0."""
    q = PBuf(); xs = [-.0225, -.0215, -.018, -.013, -.008, -.003, .002, .006, .009, .0115, .0140, .0155]; rs = [0, .0011, .0026, .0036, .0041, .0040, .0036, .0034, .0033, .0038, .0026, 0]; lathe(q, [(r, x) for x, r in zip(xs, rs)], (0, 0, .0042), (1., 0, 0), n=20, mat=HUSK, seed=seed, closed=False, rfn=lambda th, r: r * (1 + .08 * np.cos(2 * th)))
    for e in (-1, 1): [rod(q, *p, .00030, HUSK, seed, 5) for x, dx in ((.0085, .0045), (.0045, -.0010), (.0005, -.0060)) for p in (((x, e * .0030, .0036), (x + dx * .5, e * .0082, .0052)), ((x + dx * .5, e * .0082, .0052), (x + dx, e * .0050, .0002)))]; sheet(q, [[(.0080 - .0095 * s, e * (.0004 + .0018 * t), .0076 + .0009 * math.sin(math.pi * s) * t + .0002) for t in (0, 1)] for s in np.linspace(0, 1, 5)], HUSK, seed, t=.00025)
    return q
def dragon_young_mesh(seed):
    """Young dragonfly, still pale, wings shut over its back; below it the empty skin of the larva on the same reed."""
    B = dragon_young(); k = .74; q = PBuf(); B.add(q, B.mat, seed, 0.); R = Rooms(WINGS, fore=(1., .5, -1., .5), hind=(1., 0., -1., .5))
    for e in (-1, 1):
        S1 = unit(A([-.90, e * .060, .43])); F1 = unit(A([.43, 0, .90]) - S1 * (A([.43, 0, .90]) @ S1)); N_ = A([0, -e, 0]); wing(q, R, "hind", A([.0040, e * .0014, .0104]) * k, .0330, [.0017, .0026, .0030, .0032, .0008], [-.0046, -.0092, -.0075, -.0055, -.0017], (S1 - Z * .06, F1, N_), .00014, 15, 7, .02, seed, WINGS, .0002); wing(q, R, "fore", A([.0092, e * .0016, .0106]) * k, .0355, [.0014, .0022, .0028, .0031, .0008], [-.0023, -.0055, -.0058, -.0048, -.0015], (S1, F1, N_), .00014, 15, 7, .02, seed + 1, WINGS, .0002)
        eye(q, A([.0172, e * .0022, .0050]) * k, .0026 * k, (.45, e * .80, .35), "pale", seed, 14, .8, 3); [bugleg(q, B, [A([x, e * .0030, .0014]) * k, A([x + dx * .4, e * .0066, -.0010]) * k, A([x + dx, e * .0026, -.0046]) * k], .00030) for x, dx in ((.0118, .0052), (.0078, .0010), (.0040, -.0035))]
    b = PBuf(); up = A([[0, 0, 1.], [0, -1., 0], [1., 0, 0]]); b.merge(q.xform(up, A([.0034 + .0034, 0, .150]))); b.merge(larva_skin(b, seed + 3).xform(up, A([.0034, 0, .088]))); P = path(seed, [(0, 0, 0), (.0012, 0, .08), (0, 0, .15), (-.0010, .001, .215), (-.004, .003, .262)], 0, 28); tube(b, P, np.linspace(.0038, .0026, 28), WILLOW, 9, seed); [tube(b, [(-.0002, 0, z), (0, 0, z + .0022)], .0042, WILLOW, 10, seed + 5) for z in (.052, .128, .204)]
    for a, z, L in ((2.4, .054, .15), (-1.6, .130, .11)): G = [[A([math.cos(a), math.sin(a), 0]) * (.0035 + L * .55 * t ** 1.25) + A([-math.sin(a), math.cos(a), 0]) * w * .0045 * (1 - t) ** .6 + Z * (z + L * .80 * t - L * .35 * t * t + .0012 * w * w) for w in (-1, 0, 1)] for t in np.linspace(0, .985, 13)]; sheet(b, G, WILLOW, seed + 7, t=.0005)
    return dict(buf=b, joints={n: tuple(np.round(up @ A(p) + A([.0068, 0, .150]), 4)) for n, p in B.sc.joints.items()})
def dragon_large_mesh(seed, post=True):
    """Large dragonfly with a broad blue-grey abdomen on the tip of a broken stick, wings drawn forward and down."""
    B = dragon_large(); k = 1.45; b = PBuf(); B.add(b, B.mat, seed, 0.); R = Rooms(WINGS, fore=(1., .5, -1., .5), hind=(1., 0., -1., .5))
    P = path(seed, [(.012, .001, -.0135), (-.004, 0, -.0140), (-.050, -.002, -.030), (-.110, -.004, -.072), (-.150, -.003, -.130)], 0, 30); W = PBuf(); limb(W, P, np.linspace(.0050, .0082, 30), BARK_OAK, seed, rough=.12); wood = np.concatenate(W.V)
    def hold(x, e): d = A([0, e * .62, .78]); q = wood - A([x, 0, 0]); c = P[np.argmin(np.abs(P[:, 0] - x))]; s = (wood - c) / (np.linalg.norm(wood - c, axis=1)[:, None] + 1e-9) @ d - 40 * np.abs(q[:, 0]); return wood[np.argmax(s)] * .85 + c * .15          # point on the bark, a little inside
    for e in (-1, 1):
        wing(b, R, "hind", A([.0040, e * .0020, .0104]) * k, .0640, [.0036, .0056, .0062, .0062, .0014], [-.0098, -.0205, -.0168, -.0118, -.0036], ((.16, e * .975, -.12), (.985, -e * .16, .06), Z), .00022, 17, 9, .03, seed, WINGS, .0004); wing(b, R, "fore", A([.0092, e * .0020, .0106]) * k, .0690, [.0028, .0044, .0054, .0060, .0014], [-.0046, -.0112, -.0118, -.0096, -.0030], ((.42, e * .880, -.20), (.900, -e * .43, .06), Z), .00022, 17, 9, .03, seed + 1, WINGS, .0004)
        eye(b, A([.0172, e * .0022, .0050]) * k, .0027 * k, (.45, e * .80, .35), "dark", seed, 16, .8, 3); [bugleg(b, B, [A([x * k, e * .0030 * k, .0014 * k]), A([kx, e * ky + .0005, kz]), hold(fx, e)], .00054) for x, kx, ky, kz, fx in ((.0118, .0188, .0088, -.0032, .0106), (.0078, .0104, .0122, -.0022, .0050), (.0040, -.0030, .0126, -.0034, -.0032))]
    if post: limb(b, P, np.linspace(.0050, .0082, 30), BARK_OAK, seed, rough=.12); [limb(b, path(seed + i, p, 0, 10), np.linspace(.0026, .0009, 10), BARK_OAK, seed + i, rough=.1) for i, p in enumerate(([(-.060, 0, -.034), (-.066, .020, -.018), (-.080, .034, -.004)], [(-.115, -.004, -.076), (-.100, -.026, -.082), (-.092, -.044, -.074)]))]
    return dict(buf=b, joints=B.sc.joints)
