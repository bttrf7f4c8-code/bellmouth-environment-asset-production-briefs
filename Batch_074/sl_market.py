"""Fish market of the concept picture: frame of lashed poles with the striped cloth, mackerel on ice, hanging pan scale, cage lamp, pears, zinc tub, weights and paper bags."""
from sl_base import *
from sl_fish import *
from sl_paint import ZINC, BROWNT
from orra_flora import LEAF_LONG
CAT = "Markets and food supplies"
GZ = dict(step=.16, r=.003, amp=.0005, grime=.5)

# ------------------------------------------------------------------ fish on ice
BIN = dict(W=1.50, D=.92, H=.86, ice=.815)
def fish_bin(seed):
    b = PBuf(); W, D, H = BIN["W"], BIN["D"], BIN["H"]; s = lambda *k: key_seed(seed, *k); K = dict(OW, r=.006); t = .026; hb = (H - .10) / 4
    for i in range(4):
        z = .10 + hb * (i + .5); [beam(b, (-W / 2, e * (D / 2 - t / 2), z), (W / 2, e * (D / 2 - t / 2), z), hb - .005, t, BROWNT, s("l", i, e), up=Y, **K) for e in (-1, 1)]; [beam(b, (e * (W / 2 - t / 2), -D / 2 + t + .001, z), (e * (W / 2 - t / 2), D / 2 - t - .001, z), hb - .005, t, BROWNT, s("s", i, e), up=X, **K) for e in (-1, 1)]
    for e in (-1, 1):
        for f in (-1, 1): p = (e * (W / 2 - t - .034), f * (D / 2 - t - .034)); beam(b, (*p, 0), (*p, H - .004), .066, .066, BROWNT, s("p", e, f), up=X, **K)
    [beam(b, (x, e * (D / 2 + .010), .06), (x, e * (D / 2 + .010), H - .015), .058, .020, BROWNT, s("c", x, e), up=Y, **K) for x in (-.50, .50) for e in (-1, 1)]; [beam(b, (-W / 2 - .004, e * (D / 2 - t / 2 + .004), H + .009), (W / 2 + .004, e * (D / 2 - t / 2 + .004), H + .009), .060, .018, BROWNT, s("r", e), up=Z, **K) for e in (-1, 1)]; [beam(b, (e * (W / 2 - t / 2), -D / 2 + .046, H + .009), (e * (W / 2 - t / 2), D / 2 - .046, H + .009), .060, .018, BROWNT, s("q", e), up=Z, **K) for e in (-1, 1)]
    P = [(x, e * (D / 2 + .0205), .10 + hb * (i + .5)) for e in (-1, 1) for x in (-.50, .50) for i in range(4)]; [nails(b, [p for p in P if p[1] * e > 0], Y * e, .0055, seed, IRON) for e in (-1, 1)]
    beam(b, (-W / 2 + t, 0, .615), (W / 2 - t, 0, .615), D - 2 * t, .030, BROWNT, s("fl"), up=Z, **K); x0, x1, y0, y1 = -W / 2 + t + .002, W / 2 - t - .002, -D / 2 + t + .002, D / 2 - t - .002; top = ice_heap(b, x0, x1, y0, y1, .630, BIN["ice"] - .630, s("ice"), .026); g = np.random.default_rng(seed)
    F = [(-.655 + .182 * i + g.normal(0, .008), .335 - .02 * (i % 2), -.60 + .07 * g.uniform(-1, 1), g.uniform(.40, .455)) for i in range(6)] + [(-.640 + .186 * i + g.normal(0, .008), -.055 - .02 * ((i + 1) % 2), -.56 + .07 * g.uniform(-1, 1), g.uniform(.38, .44)) for i in range(6)]      # noses to the left, backs away from the customer
    for i, (x, y, a, L) in enumerate(F): lay_mackerel(b, top, x, y, a, L, s("f", i), g.uniform(-.01, .055))
    seg = [(A([x, y]), A([x + L * math.cos(a), y + L * math.sin(a)])) for x, y, a, L in F]
    def free(g):                                                                             # splinters lie mostly between the fish
        for _ in range(12):
            q = A([g.uniform(x0 + .02, x1 - .02), g.uniform(y0 + .02, y1 - .02)]); d = min(np.linalg.norm(q - (p + (r - p) * np.clip((q - p) @ (r - p) / ((r - p) @ (r - p)), 0, 1))) for p, r in seg)
            if d > .043 or g.random() < .05: return q
        return q
    strew(b, top, free, 520, s("i"), (.014, .036)); strew(b, lambda x, y: top(x, y) + .016, lambda g: (g.uniform(.40, x1 - .03), y1 - .03 - abs(g.normal(0, .13))), 90, s("j"), (.018, .040))
    E = lambda x, sy: [(x, sy * (D / 2 - .20), top(x, sy * (D / 2 - .20)) + .020), (x, sy * (D / 2 - .07), H + .010), (x, sy * (D / 2 + .010), H + .030), (x, sy * (D / 2 + .034), H - .07), (x, sy * (D / 2 + .036), H - .30)]
    wrack_over(b, E(-.52, -1), X, .034, 10, s("w0"), .085); wrack_over(b, E(.50, -1), X, .036, 13, s("w1"), .110); wrack_over(b, E(.06, 1), X, .034, 8, s("w2"), .10)
    return res(b, [box_hull(-W / 2 - .004, W / 2 + .004, -D / 2 - .02, D / 2 + .02, 0, H + .018)], view=dict(MV, az=-116, eye=2.05, fill=.72), close=dict(at=(-.12, -.06, .85), dist=.92, az=-108, pitch=36), notes="Counter-high timber bin with broken ice, twelve mackerel and bladder weed over the edges. 1.50 x 0.92 m, 0.88 m high. Customers stand at -Y (Unreal: +Y).")

# ------------------------------------------------------------------ things that hang
def scale(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hook = lambda z, r=.024, w=.0048, a0=-1.9, sd=0: tube(b, np.stack([r * np.cos(t := np.linspace(math.pi / 2, math.pi / 2 - 4.4, 18)), 0 * t, z - r + r * np.sin(t)], 1), np.interp(np.linspace(0, 1, 18), [0, .8, 1], [w, w, w * .35]), IRON, 9, s("h", sd, z))
    loop(b, (0, 0, -.026), .026, .0046, Y, IRON, s("r0"), 24, 8); chain(b, path(0, [(0, 0, -.048), (0, 0, -.30)], 0, 12), .0042, s("c0")); loop(b, (0, 0, -.318), .022, .0042, X, IRON, s("r1"), 22, 8)
    lathe(b, [(0, -.004), (.009, -.004), (.010, .012), (.026, .016), (.027, .022), (.027, .158), (.026, .164), (.010, .168), (.0075, .182), (0, .182)], (0, 0, -.520), Z, 28, BRASS, s("tube"), closed=False); loop(b, (0, 0, -.338), .0115, .0032, Y, IRON, s("r2"), 18, 7); prism(b, [(-.0065, -.052), (.0065, -.052), (.0065, .052), (-.0065, .052)], (A([0, -.0262, -.430]), np.stack([X, Z, -Y], 1)), .0022, STOVE, s("slot")); [beam(b, (-.0165, -.0238, -.478 + .012 * k), (-.0105 + .003 * (k % 4 == 0), -.0262, -.478 + .012 * k), .0016, .0012, STOVE, s("t", k), up=Z, step=.05, r=.0003, amp=0) for k in range(9)]; beam(b, (-.0080, -.0285, -.462), (.0080, -.0285, -.462), .0030, .0020, BRASS, s("ptr"), up=Z, step=.05, r=.0005, amp=0)
    hook(-.522, .021, .0040); zr = -.578; loop(b, (0, 0, zr), .019, .0034, Y, IRON, s("r3"), 22, 7); zp, Rp = -1.020, .175; g = np.random.default_rng(seed)
    for k in range(3): a = math.radians(90 + 120 * k + 14); e = A([math.cos(a), math.sin(a), 0]); p0, p1 = A([0, 0, zr - .018]) + e * .006, e * (Rp - .003) + Z * (zp + .046); chain(b, path(0, [p0, p1], 0, 14), .0026, s("c", k)); loop(b, p1 + Z * .001, .0062, .0017, np.cross(Z, e), BRASS, s("e", k), 14, 6)
    lathe(b, [(0, 0), (.070, .001), (.120, .008), (.158, .024), (.172, .040), (.1755, .0415), (.1775, .038), (.1795, .040), (.1780, .0445), (.1735, .0465), (.1690, .0445), (.155, .028), (.118, .0115), (.069, .0040), (0, .0030)], (0, 0, zp), Z, 48, BRASS, s("pan"), closed=False, grime=.3)
    ice0 = lambda x, y: zp + .0105 + .040 * min(1.2, (math.hypot(x, y) / .172)) ** 3.2; lay_mackerel(b, ice0, -.215, -.050, .14, .385, s("fish"), .05, sink=.001)
    return res(b, [disc_hull(.18, -1.02, -.94, 12), box_hull(-.03, .03, -.03, .03, -.60, 0)], pivot="top of the upper ring: hang it on a hook or a pole; the pan hangs 1.02 m below", view=dict(small(-.55, 58, .84, .12), az=-112, ground=False), close=dict(at=(0, 0, -.93), dist=.62, az=-108, pitch=22), notes="Hanging scale: chain, brass spring balance with a pointer over plain marks, three chains and a beaten brass pan with a mackerel in it. 1.02 m long, pan 0.36 m wide. For a swinging scale rotate it about the pivot.")
def cage_lamp(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); loop(b, (0, 0, -.020), .020, .0038, Y, IRON, s("r"), 22, 8); chain(b, path(0, [(0, 0, -.037), (0, 0, -.165)], 0, 9), .0036, s("c")); loop(b, (0, 0, -.180), .016, .0036, X, IRON, s("r1"), 20, 8); z = -.195
    lathe(b, [(0, z + .004), (.012, z + .002), (.030, z - .008), (.034, z - .016), (.034, z - .062), (.044, z - .070), (.046, z - .084), (.090, z - .100), (.128, z - .128), (.146, z - .160), (.1500, z - .163), (.1500, z - .168), (.1450, z - .167), (.125, z - .133), (.088, z - .106), (.040, z - .090), (0, z - .089)][::-1], (0, 0, 0), Z, 40, GIRON, s("shade"), closed=False, grime=.45); lathe(b, [(.0885, z - .1075), (.1245, z - .1345), (.1440, z - .1680), (.1432, z - .1685), (.1235, z - .1358), (.0880, z - .1088)][::-1], (0, 0, 0), Z, 40, CREAM, s("in"), closed=True, grime=.3)
    zt = z - .092; n = 48; a = np.arange(n + 1) * 2 * np.pi / n; L_ = [(.060, 0), (.074, -.012), (.082, -.050), (.078, -.100), (.060, -.128), (.030, -.140), (.004, -.143)]; G = A([[((r * (1 + (.030 * math.cos(16 * q) if 0 < i < 5 else 0))) * math.cos(q), (r * (1 + (.030 * math.cos(16 * q) if 0 < i < 5 else 0))) * math.sin(q), zt + h) for i, (r, h) in enumerate(L_)] for q in a]); slab_grid(b, G[::-1], .0022, GLASS, s("glass"), grime=.05)      # ribbed glass
    lathe(b, [(0, zt - .092), (.018, zt - .086), (.027, zt - .066), (.024, zt - .042), (.013, zt - .022), (.012, zt - .004), (0, zt - .004)], (0, 0, 0), Z, 20, GLOW, s("bulb"), closed=False); lathe(b, [(0, zt - .024), (.0145, zt - .024), (.0150, zt + .002), (0, zt + .002)], (0, 0, 0), Z, 18, BRASS, s("socket"), closed=False)
    for k in range(8): q = k * math.pi / 4 + .2; e = A([math.cos(q), math.sin(q), 0]); tube(b, path(0, [e * .088 + Z * (zt - .008), e * .0945 + Z * (zt - .050), e * .088 + Z * (zt - .108), e * .062 + Z * (zt - .143), e * .0085 + Z * (zt - .1545)], 0, 17), .0021, GIRON, 7, s("w", k))
    for r, h in ((.0945, -.050), (.0855, -.115)): loop(b, (0, 0, zt + h), r, .0021, Z, GIRON, s("ring", h), 44, 7)
    lathe(b, [(0, zt - .160), (.010, zt - .159), (.012, zt - .154), (.008, zt - .149), (0, zt - .149)], (0, 0, 0), Z, 14, GIRON, s("tip"), closed=False); lathe(b, [(.086, zt - .006), (.093, zt - .006), (.093, zt - .012), (.086, zt - .012)][::-1], (0, 0, 0), Z, 40, GIRON, s("col"), closed=True)
    return res(b, [disc_hull(.150, z - .25, z, 10)], pivot="top of the ring; the lamp hangs from a hook or a chain", view=dict(small(-.26, 66, .82, .02), az=-112, ground=False), close=dict(at=(0, 0, -.32), dist=.46, az=-106, pitch=-12), connections=[("light", (0, 0, zt - .060), (0, 0, -1))], notes="Market lamp with green enamel shade, ribbed glass and wire cage, on a short chain. 0.45 m long. Put a point light of about 2700 K at the connection point `light`.")

# ------------------------------------------------------------------ fruit, tub, counter
def pears(seed):
    b = PBuf(); L, W, H = .62, .44, .235; fcrate(b, (0, 0, 0), L, W, H, seed, 2, BROWNT, t=.016, gap=.012); g = np.random.default_rng(seed); B_ = pile(b, seed + 1, in_rect(-L / 2 + .020, L / 2 - .020, -W / 2 + .020, W / 2 - .020), (-L / 2, L / 2, -W / 2, W / 2), 118, [("pear", .0400, 1)], .024, .345, .10, nseg=16, lie=.38); top = sorted(B_, key=lambda q: -q[3])[:30]
    P = A([[x + g.normal(0, .028), y + g.normal(0, .028), z + r * .55] for _, x, y, z, r in top]); a = g.uniform(0, 6.283, len(P)); D = np.stack([np.cos(a), np.sin(a), g.uniform(.0, .35, len(P))], 1); leaves(b, P, D, Z + .3 * D, g.uniform(.060, .088, len(P)), g.uniform(.030, .040, len(P)), CELL["orchard"], LEAF_LONG, .35, shade=.1, sway=0.)
    e = [k for k in range(len(top)) if top[k][3] > H - .04][:9]; q = [top[k] for k in e]; P = A([[x + r * .3, y, z + r * .95] for _, x, y, z, r in q]); D = A([[g.normal(0, 1), g.normal(0, 1), .25] for _ in q]); leaves(b, P, D, Z, g.uniform(.075, .105, len(P)), g.uniform(.038, .050, len(P)), CELL["orchard"], LEAF_LONG, .55, shade=.1, sway=0., curl=.10)
    return res(b, [box_hull(-L / 2, L / 2, -W / 2, W / 2, 0, H), box_hull(-L / 2 + .06, L / 2 - .06, -W / 2 + .05, W / 2 - .05, H, .335)], view=dict(small(.17, 58, .86, .42), az=-118), close=dict(at=(.04, -.04, .26), dist=.55, az=-112, pitch=26), notes="Slatted crate heaped with ripe pears, leaves between them. 0.62 x 0.44 m.")
def ice_tub(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R0, R1, H = .235, .290, .235; o = lambda z: R0 + (R1 - R0) * z / H
    P = [(0, .010), (R0 - .012, .010), (R0 - .010, 0), (R0, 0), (R0 + .001, .010)] + [(o(z) + d, z) for z, d in ((.030, 0), (.060, 0), (.066, .004), (.072, 0), (.150, 0), (.156, .004), (.162, 0), (H - .008, 0))] + [(R1 + .009, H - .006), (R1 + .012, H + .001), (R1 + .008, H + .008), (R1 + .001, H + .007), (R1 - .004, H), (o(.16) - .003, .16), (R0 - .002, .014), (0, .014)]; rnd(b, P, (0, 0, 0), ZINC, seed, 56, grime=.55)
    G_ = [(0, .120), (.250, .120), (.272, .190), (.262, .206), (.235, .216), (.185, .232), (.125, .246), (.060, .253), (0, .255)]; q = PBuf(); lathe(q, G_, (0, 0, 0), Z, 44, ICES, s("ice"), closed=False, grime=.1); V = q.V[-1]; V[:, 2] += .010 * noise3(V * 24 + seed % 31, 5) * (V[:, 2] > .20); fc = np.where(q.F[-1] >= 0, q.F[-1], q.F[-1][:, :1]); q.U[-1] = V[fc][:, :, :2] / TILE_M[ICES]; b.merge(q); top = lambda x, y: float(np.interp(math.hypot(x, y), [0, .060, .125, .185, .235, .262], [.255, .253, .246, .232, .216, .206]))
    strew(b, top, lambda g: (lambda a, r: (r * math.cos(a), r * math.sin(a)))(g.uniform(0, 6.283), .245 * g.random() ** .5), 230, s("i"), (.014, .036))
    for e in (-1, 1):
        x = e * (o(.18) + .002); [rnd(b, [(0, 0), (.015, 0), (.014, .003), (0, .0045)], (x, y, .180), ZINC, s("p", e, y), 14, axis=X * e) for y in (-.052, .052)]; tube(b, path(0, [(x - e * .001, -.052, .180), (x + e * .022, -.052, .178), (x + e * .044, -.040, .150), (x + e * .046, 0, .143), (x + e * .044, .040, .150), (x + e * .022, .052, .178), (x - e * .001, .052, .180)], 0, 27), .0055, ZINC, 9, s("h", e))
    return res(b, [disc_hull(.302, 0, H + .008, 14)], view=dict(small(.13, 60, .84, .40), az=-112), close=dict(at=(.10, -.12, .20), dist=.52, az=-100, pitch=26), notes="Zinc tub with two drop handles, heaped with broken ice. 0.60 m across, 0.30 m high with the ice. Stands beside the fish or under the counter.")
def bag_gathered(b, c, seed, W=.20, H=.23, yaw=0.):
    """Paper bag standing full, its mouth twisted together."""
    q = PBuf(); n, zs = 60, np.r_[0, .004, np.linspace(.03, .55, 7), .66, .74, .80, .86, .93, 1.]; g = np.random.default_rng(seed); ph = g.uniform(0, 6, 4); a = np.arange(n + 1) * 2 * np.pi / n
    k = np.interp(zs, [0, .004, .10, .45, .62, .78, .82, .90, 1.], [.80, .86, 1., .98, .78, .24, .20, .30, .46]); G = np.zeros((n + 1, len(zs), 3))
    for j, (z, r) in enumerate(zip(zs, k)): f = np.interp(z, [0, .4, .7, .82, 1.], [.02, .04, .13, .20, .16]); sq = np.interp(z, [0, .5, .75], [4., 3., 2.]); e = superell(1, .74 + .2 * (z > .75), sq, n); e = np.vstack([e, e[:1]]); w = 1 + f * (np.sin(9 * a + ph[0] + 3 * z) + .5 * np.sin(17 * a + ph[1])) + .03 * np.sin(3 * a + ph[2] + 4 * z); G[:, j] = np.stack([e[:, 0] * W / 2 * r * w, e[:, 1] * W / 2 * r * w, z * H + .010 * (z > .9) * np.sin(5 * a + ph[3])], 1)
    slab_grid(q, G, .0012, WRAPP, seed, grime=.2); prism(q, superell(W / 2 * .78, W / 2 * .58, 4., 30), (A([0, 0, .004]), X3), .003, WRAPP, seed + 1); return b.merge(q.xform(rot("z", yaw), A(c, float)))
def counter_set(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); prism(b, superell(.155, .080, 9., 44), (A([-.10, -.02, .016]), X3), .016, OILED, s("bd"), grime=.45); weight(b, (-.155, -.018, .016), .036, s("w1")); weight(b, (-.070, -.030, .016), .024, s("w2")); weight(b, (-.012, -.020, .016), .017, s("w3")); weight(b, (.024, -.024, .016), .012, s("w4"))
    bag_gathered(b, (.190, .055, 0), s("bag"), .185, .235, .5); g = np.random.default_rng(seed)
    for i in range(9): M = rot("z", .22 + g.normal(0, .035)); c = A([.09 + g.normal(0, .003), -.175 + g.normal(0, .003), .0010 + .0014 * i]); x, y = np.linspace(-.15, .15, 9), np.linspace(-.095, .095, 7); G = A([[c + M @ A([u, v, .012 * max(0, u / .15 - .55) ** 2 * (i / 8) * 4 + .0002]) for v in y] for u in x]); sheet(b, G, WRAPP, s("sh", i), .0010)
    tube(b, path(0, [(-.235, -.150, .0025), (-.215, -.190, .0025), (-.165, -.180, .003), (-.180, -.140, .003), (-.230, -.165, .0055), (-.160, -.215, .0025), (-.090, -.225, .0025)], 0, 60), .0021, ROPE, 6, s("string"))
    return res(b, [box_hull(-.26, .26, -.28, .06, 0, .017), box_hull(-.20, .04, -.06, .02, .016, .085), box_hull(.10, .28, -.02, .13, 0, .235)], pivot=TB, view=tb_view(.08, 60, .82, .30), close=dict(at=(-.04, -.03, .05), dist=.44, az=-104, pitch=26), notes="For the counter: four brass weights on a small board, a filled paper bag with twisted mouth, a pile of wrapping paper and string.")

# ------------------------------------------------------------------ frame of poles and its cloth
FR = dict(hx=1.60, y0=-1.20, y1=1.20, zf=2.62, zb=2.34, r=.046)
def lashing(b, c, a1, a2, r1, r2, seed):
    """Square lashing of two round poles that cross at c with the axes a1 and a2 (a2 lies on the side n = a1 x a2 of a1)."""
    c, a1, a2 = A(c, float), unit(a1), unit(a2); n = unit(np.cross(a1, a2)); g = np.random.default_rng(seed)
    for k in range(4):                                                                       # turns round the first pole on both sides of the second
        wrap(b, c + a1 * (r2 + .012 + .0125 * k), a1, r1 + .0045, .0060, 1.05, .004, key_seed(seed, "a", k)); wrap(b, c - a1 * (r2 + .012 + .0125 * k), a1, r1 + .0045, .0060, 1.05, .004, key_seed(seed, "b", k))
    m = c + n * (r1 + r2)
    for e in (-1, 1):
        for k in range(4): d = unit(a1 * e + a2); w = np.cross(n, d); o = (k - 1.5) * .0118; ends = lambda f: c + d * (r1 + r2) * f * 1.02 + w * o - n * r1 * .25; tube(b, path(0, [ends(-1), ends(-.98) + n * (r1 + r2 * .8), m - d * r2 * .72 + n * (r2 * .72 + .006) + w * o, m + n * (r2 + .0066 + .0055 * (e > 0)) + w * o, m + d * r2 * .72 + n * (r2 * .72 + .006) + w * o, ends(.98) + n * (r1 + r2 * .8), ends(1)], 0, 25), .0058, ROPE, 7, key_seed(seed, "x", e, k))
    return b
def frame(seed):
    b = PBuf(); hx, y0, y1, zf, zb, r = (FR[k] for k in ("hx", "y0", "y1", "zf", "zb", "r")); s = lambda *k: key_seed(seed, *k); T = dict(wob=.006, taper=.06); rp = r * 1.12
    for e in (-1, 1): bar(b, (e * hx, y0, 0), (e * hx, y0, zf + .16), rp, s("f", e), TIMBER, 14, **T); bar(b, (e * hx, y1, 0), (e * hx, y1, zb + .16), rp, s("b", e), TIMBER, 14, **T)
    yf, yb = y0 - rp - r, y1 + rp + r; bar(b, (-hx - .30, yf, zf), (hx + .30, yf, zf), r, s("bf"), TIMBER, 13, **T); bar(b, (-hx - .22, yb, zb), (hx + .22, yb, zb), r, s("bb"), TIMBER, 13, **T); sl = (zf - zb) / (y1 - y0)
    for e in (-1, 1): x = e * (hx - rp - r); z = lambda y: zb + (zf - zb) * (y1 - y) / (y1 - y0) - .115; bar(b, (x, y1 + .24, z(y1 + .24)), (x, y0 - .62, z(y0 - .62)), r * .95, s("s", e), TIMBER, 13, **T); lashing(b, (e * hx, y0, z(y0)), Z, unit([0, -1, sl]) * -e, rp, r * .95, s("l1", e)); lashing(b, (e * hx, y1, z(y1)), Z, unit([0, -1, sl]) * -e, rp, r * .95, s("l2", e)); lashing(b, (e * hx, y0, zf), Z, X, rp, r, s("l3", e)); lashing(b, (e * hx, y1, zb), Z, -X, rp, r, s("l4", e))
    bar(b, (-hx - .10, .0, zb + .5 * (zf - zb) - .115 + r * 1.95), (hx + .10, .0, zb + .5 * (zf - zb) - .115 + r * 1.95), r * .92, s("m"), TIMBER, 13, **T)
    for e in (-1, 1): lashing(b, (e * (hx - rp - r), 0, zb + .5 * (zf - zb) - .115), unit([0, -1, sl]), X, r * .95, r * .92, s("l5", e))
    for e in (-1, 1): p0, p1 = A([e * (hx + rp + .030), y0 + .02, 1.62]), A([e * (hx + rp + .030), y0 + .02 + .78, zf - .115 - sl * .78 + .02]); bar(b, p0 - unit(p1 - p0) * .14, p1 + unit(p1 - p0) * .16, .028, s("br", e), TIMBER, 11, **T); wrap(b, p0 * A([0, 1, 1]) + X * e * (hx + .5 * (rp + .03)) - Y * .02, Z, rp + .030, .0060, 5, .013, s("w", e))
    H = []
    for i, x in enumerate((-1.05, -.35, .45, 1.10)):                                         # iron rings on the front pole for lamps, scale and baskets
        lathe(b, [(r + .0005, -.016), (r + .0065, -.016), (r + .0065, .016), (r + .0005, .016)], (x, yf, zf), X, 22, IRON, s("band", i), closed=True); loop(b, (x, yf, zf - r - .017), .0155, .0040, X, IRON, s("eye", i), 18, 7); loop(b, (x, yf, zf - r - .048), .021, .0042, Y, IRON, s("ring", i), 22, 7); H.append((f"ring_{i + 1}", (x, yf, zf - r - .069), (0, 0, -1)))
    return res(b, [box_hull(e * hx - .055, e * hx + .055, y - .055, y + .055, 0, z + .16) for e in (-1, 1) for y, z in ((y0, zf), (y1, zb))] + [box_hull(-hx - .3, hx + .3, yf - .05, yf + .05, zf - .05, zf + .05), box_hull(-hx - .22, hx + .22, yb - .05, yb + .05, zb - .05, zb + .05)], pivot="middle of the footprint on the ground; the customer stands at -Y (Unreal: +Y)", view=dict(MV, az=-120, eye=1.7, fill=.80, target_z=1.35), close=dict(at=(hx, y0, 2.52), dist=1.05, az=-140, pitch=-8), connections=H + [("cloth", (0, 0, 0), (0, 0, 1))], notes="Market frame of rough poles, held together by rope lashings. Posts 3.20 x 2.40 m apart, clear height 2.40 m in front and 2.10 m behind. Four iron rings hang from the front pole (connection points ring_1 to ring_4) for lamp, scale or baskets.")
def wind_cloth(seed):
    b = PBuf(); hx, y0, y1, zf, zb, r = (FR[k] for k in ("hx", "y0", "y1", "zf", "zb", "r")); g = np.random.default_rng(seed); rp = r * 1.12; yf, yb = y0 - rp - r, y1 + rp + r; X0, X1 = -hx - .10, hx + .14; F_, L0 = .92, yb - yf; nu, nv = 74, 46; ph = g.uniform(0, 6, 5); up = r + .006
    def fn(u, v):                                                                             # v: 0 = hem behind the rear pole ... 1 = free front hem in the wind
        x = X0 + (X1 - X0) * u; w = v * (L0 + .16 + F_)
        if w < .16: return A([x, yb + .5 * r + (.16 - w) * .45, zb + up - .02 - (.16 - w) * .86 + .012 * math.sin(u * 19 + ph[0]) * (.16 - w) / .16])
        q = w - .16
        if q <= L0:
            k = q / L0; bay = math.sin(math.pi * k) ; hold = min(1, abs(k - .5) * 9) ; z = zb + (zf - zb) * k + up - .075 * bay ** .8 * (.75 + .25 * math.sin(u * 7 + ph[1])) + .020 * math.sin(u * 15 + 4 * k + ph[2]) * bay; ym = 0.; zm = zb + .5 * (zf - zb) - .115 + r * 1.95 + r * .92 + .006; z = z + math.exp(-((yb - q - ym) / .22) ** 2) * max(0., zm + .004 - z); return A([x, yb - q, z])
        f = (q - L0) / F_; lift = .16 + .52 * u ** 2.2 * f + .20 * math.sin(u * 5.2 + ph[3]) * f; wave = .115 * f ** 1.1 * math.sin(u * 11.5 + 2.2 * f + ph[4]) + .045 * f * math.sin(u * 27 + 3 * f + ph[0]); a = -.42 + lift * 1.6; return A([x + .10 * f * f * (u + .3), yf - (q - L0) * math.cos(a) + .03 * f * math.sin(u * 13), zf + up + (q - L0) * math.sin(a) * .9 + wave])
    G = A([[fn(u, v) for v in np.linspace(0, 1, nv)] for u in np.linspace(0, 1, nu)]); fcloth(b, G, YELLOW, seed, .0034, up=Z, grime=.35)
    for row in (G[:, 0], G[:, -1]): tube(b, row, .0052, CANVAS, 6, seed + 1, grime=.3)
    j_ = int(round((.16 + L0) / (L0 + .16 + F_) * (nv - 1)))
    for i in np.linspace(3, nu - 4, 7).astype(int):                                         # ties: through the cloth and round the front pole
        p = G[i, j_]; a = np.linspace(0, 2 * np.pi, 21); tube(b, np.stack([p[0] + .004 * np.sin(a), yf + (r + .010) * np.sin(a), zf + (r + .0115) * np.cos(a)], 1), .0042, ROPE, 6, key_seed(seed, "t", i), closed=True)
        for e in (-1, 1): tube(b, path(0, [(p[0], yf, zf - r - .010), (p[0] + e * .012, yf - .004, zf - r - .050), (p[0] + e * .022, yf + .006, zf - r - .11 - .03 * (i % 3))], 0, 9), .0038, ROPE, 6, key_seed(seed, "e", i, e))
        q = G[i, 2]; tube(b, np.stack([q[0] + .004 * np.sin(a), yb + (r + .010) * np.sin(a), zb + (r + .0115) * np.cos(a)], 1), .0042, ROPE, 6, key_seed(seed, "u", i), closed=True)
    return res(b, (), pivot="same as the frame StallFrame_LashedPoles: put both at one place with one yaw", view=dict(MV, az=-122, eye=1.7, fill=.82, target_z=2.45, ground=True), close=dict(at=(.75, y0 - .4, 2.62), dist=1.7, az=-128, pitch=4), notes="Yellow-striped market cloth over the frame of poles; its front edge blows up in the wind. 3.44 m wide, 0.9 m free in front of the pole. Still mesh without collision; for movement use a wind function on the free edge.")
ROWS = [
    (362, "FishCounter_MackerelOnIce", fish_bin), (363, "HangingScale_PanWithFish", scale), (264, "MarketLamp_WireCage", cage_lamp), (361, "PearCrate_Heaped", pears), (362, "IceTub_Zinc", ice_tub), (363, "CounterSet_WeightsAndBags", counter_set), (379, "StallFrame_LashedPoles", frame), (379, "StallCloth_StripedInTheWind", wind_cloth),
]
