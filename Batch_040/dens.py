"""Nests and burrows of Batch_040: small ones (ORRA-0939, 0940) and large ones (ORRA-1439, 1440)."""
from small_ages import *
import orra_core as core
from orra_small import egg, EGG

# =====================================================================================
# 0939 SMALL NEST IN A FORK WITH HATCHLINGS   1439 LARGE STICK NEST
# =====================================================================================
@animal("Hatchling", .00068, px=512, extra=(("gape", .008, .010), ("mouth", .008, .010)))
def hatchling():
    s = Sculpt(); s.ball((-.004, 0, .0085), (.0125, .0098, .0088), .004); s.chain([(.002, 0, .013), (.006, 0, .020), (.007, 0, .027)], [.0060, .0040, .0046], .003, n=7); s.ball((.0072, 0, .0325), (.0064, .0066, .0072), .003); s.both(lambda e: s.ball((.0088, e * .0050, .0335), (.0026, .0024, .0030), .0012)); s.both(lambda e: s.bone((-.001, e * .0085, .0120), (-.0085, e * .0110, .0065), .0030, .0014, .003))
    def paint(P, N, st, cl): x, y, z = P.T; n1 = fbm3(P * 330, 3, 2); c = shades(.5 + .4 * n1 + .4 * (st - .5), (.52, .335, .285), (.68, .47, .395), (.78, .585, .490)); e = near(P, (.0092, .0066, .0338), (.0030, .0030, .0032), .3) + near(P, (.0092, -.0066, .0338), (.0030, .0030, .0032), .3); return over(c, (.20, .165, .185), np.clip(e, 0, 1) * .85), n1 * .04, .52 + 0 * x
    return s, paint, None, dict(L=3, cells=dict(gape=lambda u, v: (shades(v, (.78, .62, .25), (.86, .74, .42)), 0 * u, .45 + 0 * u), mouth=lambda u, v: (shades(v, (.72, .30, .16), (.86, .47, .24)), 0 * u, .35 + 0 * u)))
def begging(seed, op=1.):
    """Naked young bird with its bill wide open (op = 1) or shut (op = 0)."""
    B = hatchling(); b = PBuf(); B.add(b, B.mat, seed, 0.); a = .62 * op; c = A([.0072, 0, .0372])
    for sg, w in ((-1, 1.), (1, .94)):                                                                  # upper and lower half of the bill, each a thin spoon with a swollen yellow rim
        d = A([math.sin(sg * a - .35 * (1 - op)), 0, math.cos(sg * a)]); n_ = A([d[2], 0, -d[0]]) * -sg; G = [[c + d * (.0095 * t) + Y * (.0050 * w * s * (1 - t ** 2.2) ** .6 + 0) + n_ * (-.0016 * (1 - s * s) * (1 - t * .5)) + X * sg * .0012 for s in np.linspace(-1, 1, 7)] for t in np.linspace(0, .97, 6)]; q = A(G); q0 = PBuf(); sheet(q0, q.tolist(), EGG, seed, t=.0005); V, F, U, C, M = q0.arrays(); rm = B.rooms if hasattr(B, "rooms") else None
        twig(b, B, "gape", np.vstack([q[:, 0], q[::-1, 6]]), tuple(np.full(12, .00085)), 6); mp = path(1, [c + d * .0002 + X * sg * .0006, c + d * .0045 + X * sg * .0002, c + d * .0085], 0, 6); twig(b, B, "mouth", mp, (.0036 * w, .0040 * w, .0032 * w, .0010), 8)
    locks(b, B, B.mat, seed, 26, .0085, .0004, 1.1, lambda P, N: N + 0 * P, lambda P: near(P, (.004, 0, .038), (.006, .006, .004), .4) + near(P, (-.008, 0, .016), (.008, .006, .004), .4), nw=1.); return b
MOSS_C = "clover"
def cup(b, seed, R=.050, H_=.050, n=300, hairs=230):
    """Deep little cup of grass, moss and fine rootlets round (0, 0, 0)."""
    g = np.random.default_rng(seed); k = R / .050; lathe(b, [(0, .002), (.62 * R, .004), (.90 * R, .018 * k), (.96 * R, .034 * k), (.86 * R, H_ * .94), (.72 * R, H_ * .92), (.60 * R, .034 * k), (.42 * R, .019 * k), (0, .015 * k)], (0, 0, 0), n=36, mat=RUSH, seed=seed, closed=False, rfn=lambda th, r: r * (1 + .05 * np.sin(3 * th) + .03 * np.sin(7 * th + 1))); prof = [(.60, .10), (.84, .26), (.96, .46), (1.02, .66), (.98, .86), (.86, 1.00), (.74, .92), (.66, .72)]
    for i in range(n): r, z = prof[g.integers(0, len(prof))]; a0 = g.uniform(0, 2 * np.pi); L = g.uniform(.6, 1.9); t = np.linspace(-.5, .5, 8); a = a0 + t * L; out_ = .020 * k * (2 * np.abs(t)) ** 3 * (g.random() < .22); rr = r * R + out_ + g.normal(0, .0016 * k); tube(b, path(key_seed(seed, i), np.stack([rr * np.cos(a), rr * np.sin(a), np.maximum(z * H_ + g.normal(0, .009 * k) * t * 2 + g.normal(0, .0012 * k), .001)], 1), 0, 9), np.linspace(1, .5, 9) * g.uniform(.00045, .00105) * k, (WILLOW, RUSH, BARK_PINE, WILLOW)[i % 4], 4, key_seed(seed, "t", i), grime=.3)
    a = g.uniform(0, 2 * np.pi, hairs); rr = .62 * R * np.sqrt(g.random(hairs)); p = np.stack([rr * np.cos(a), rr * np.sin(a), .017 * k + .026 * k * (rr / (.62 * R)) ** 2.4], 1); blades(b, p, a + 1.45 + g.normal(0, .4, hairs), g.uniform(1.05, 1.4, hairs), g.uniform(.1, .5, hairs), g.uniform(.020, .040, hairs) * k, g.uniform(.0007, .0014, hairs) * k, CELL["grass_coast"], seed, 4)
def nest_small_mesh(seed, chicks=4):
    """Little cup nest in the fork of a branch, 11 cm wide, with hatchlings that beg for food."""
    b = PBuf(); cup(b, seed, .046, .046); g = np.random.default_rng(seed)
    for i in range(chicks): t = i * 2 * math.pi / max(chicks, 1) + .5; q = begging(key_seed(seed, "c", i), (1., .85, 1., .10)[i % 4]); b.merge(q.xform(rot("z", t + (0, .5, -.4, .3)[i % 4]) @ pitch((.12, .26, .02, .62)[i % 4]), (.0150 * math.cos(t), .0150 * math.sin(t), .0150)))
    S1 = path(seed, [(-.190, .035, -.082), (-.095, .012, -.036), (-.020, 0, -.010), (.055, .020, -.004), (.120, .050, .022), (.190, .085, .060)], .0, 40); limb(b, S1, np.linspace(.0125, .0050, 40), BARK_OAK, seed, rough=.12)
    for i, (p, r) in enumerate((([(-.045, .003, -.018), (.010, -.036, -.004), (.052, -.075, .022), (.095, -.128, .070)], (.0085, .0036)), ([(-.028, .002, -.012), (-.012, .038, -.002), (-.004, .064, .026), (-.018, .092, .076)], (.0070, .0026)), ([(.100, .040, .014), (.120, .024, .040), (.150, .020, .074)], (.0035, .0014)), ([(.060, -.085, .030), (.100, -.090, .036), (.136, -.082, .058)], (.0032, .0013)))): limb(b, path(seed + i, p, 0, 20), np.linspace(*r, 20), BARK_OAK, seed + i, rough=.12)
    L = A([(.190, .085, .060, .8, .3, .5), (.165, .072, .048, .2, .9, .3), (.176, .078, .054, .5, -.7, .5), (.150, .020, .074, .7, -.2, .7), (.132, .022, .054, .4, -.9, .2), (.138, .022, .060, .3, .8, .5), (.095, -.128, .070, .4, -.7, .6), (.080, -.108, .050, -.6, -.6, .4), (.088, -.118, .058, .9, -.2, .3), (.136, -.082, .058, .9, .2, .3), (.116, -.088, .044, .2, -.9, .3), (-.018, .092, .076, -.4, .5, .8), (-.010, .078, .050, .8, .5, .2), (-.014, .086, .064, -.9, .1, .3)]); n = len(L); leaves(b, L[:, :3], L[:, 3:], Z, g.uniform(.036, .052, n), g.uniform(.017, .024, n), CELL["orchard"], LEAF8, .18); return dict(buf=b)
def nest_large_mesh(seed, eggs=3):
    """Stick nest of a large marsh bird, almost a metre across: used for years, lined with reed and grass, three large eggs."""
    b = PBuf(); g = np.random.default_rng(seed); lathe(b, [(0, .004), (.22, .006), (.33, .050), (.375, .115), (.335, .160), (.250, .150), (.180, .108), (.090, .088), (0, .084)], (0, 0, 0), n=48, mat=RUSH, seed=seed, closed=False, rfn=lambda th, r: r * (1 + .05 * np.sin(3 * th + .6) + .03 * np.sin(7 * th + 1)))
    lay = [(.300, .014, 46), (.345, .045, 48), (.385, .078, 50), (.400, .110, 50), (.385, .142, 50), (.345, .170, 48), (.295, .180, 34)]; j = 0
    for r0, z0, m in lay:
        for i in range(m):
            j += 1; a0 = 2 * math.pi * (i + g.uniform(-.4, .4)) / m; L = g.uniform(.28, .66); q = A([math.cos(a0), math.sin(a0), 0]); t = np.cross(Z, q); d = unit(t * g.choice([-1, 1]) + q * g.normal(0, .34) + Z * g.normal(0, .07)); c = q * (r0 + g.normal(0, .020)) + Z * (z0 + g.normal(0, .010)); r = g.uniform(.0034, .0088); u = np.linspace(-.5, .5, 5); P = c + d * (u[:, None] * L) - q * ((u ** 2)[:, None] * L * L * (1.05 if g.random() < .8 else .2)) + g.normal(0, .007, (5, 3)); P[:, 2] = np.maximum(P[:, 2], r + .001); P = path(key_seed(seed, j), P, 0, 9); limb(b, P, np.linspace(r, r * g.uniform(.45, .8), 9), (BARK_OAK, BARK_PINE, BARK_OAK, WILLOW)[j % 4], key_seed(seed, "s", j), rough=.10, seg=6, grime=.45)
            if g.random() < .30: k = g.integers(3, 7); e = unit(d * .7 + q * g.uniform(.2, 1.) + Z * g.uniform(-.1, .5)); limb(b, path(key_seed(seed, "f", j), [P[k], P[k] + e * .05, P[k] + e * g.uniform(.08, .15) + Z * .01], 0, 6), np.linspace(r * .55, r * .22, 6), BARK_OAK, key_seed(seed, "k", j), rough=.1, seg=5, grime=.45)
    for m, r1, L, W, cell in ((420, .250, (.12, .26), (.0030, .0060), "reed"), (520, .215, (.08, .17), (.0022, .0045), "grass_coast")): a = g.uniform(0, 2 * np.pi, m); rr = r1 * np.sqrt(g.random(m)); p = np.stack([rr * np.cos(a), rr * np.sin(a), .090 + .070 * (rr / .25) ** 2.6], 1); blades(b, p, a + 1.4 + g.normal(0, .5, m), g.uniform(1.15, 1.50, m), g.uniform(.05, .4, m), g.uniform(*L, m), g.uniform(*W, m), CELL[cell], seed + m, 4)
    for i in range(eggs): t = i * 2 * math.pi / 3 + .9; egg(b, (.040 * math.cos(t), .040 * math.sin(t), .1190), .0640, .0460, (math.cos(t + 1.8), math.sin(t + 1.8), .10), key_seed(seed, "e", i))
    return dict(buf=b)

# =====================================================================================
# 0940 MOUSE OR RABBIT HOLE UNDER A STONE   1440 BANK WITH TWO ENTRANCES
# =====================================================================================
def dug(seed, solids, tunnels, h, green, scale=1.):
    """Mound of earth with dug tunnels. solids = (centre, radii, blend); tunnels = (points, radii, blend); green(P) = where turf may grow. Opens towards +X. Returns the buffer, surface points and a height function."""
    s = Sculpt(); [s.ball(c, r, k) for c, r, k in solids]; n0 = len(s.p); [s.chain(P, r, k, 1.10, (0, 1, 0), n=11) for P, r, k in tunnels]; s.p = [(k, q, kk, True if i >= n0 else neg, lo, hi, c) for i, (k, q, kk, neg, lo, hi, c) in enumerate(s.p)]; f = 1 / scale
    D = Body(s, h, 2, disp=lambda P: scale * (.010 * fbm3(P * 9 * f, 5, 3) + .004 * fbm3(P * 30 * f, 6, 2))); b = PBuf(); V, F = D.V, D.F; F = F[(V[F][..., 2] > -.035 * scale).any(1)]; u = np.unique(F); r = np.full(len(V), -1); r[u] = np.arange(len(u)); V, N, F = V[u], D.N[u], r[F]; fn = nrm(np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]])); ax = np.abs(fn).argmax(1); U = np.stack([np.where((ax == 0)[:, None], V[F][..., 1], V[F][..., 0]), np.where((ax == 2)[:, None], V[F][..., 1], V[F][..., 2])], -1) / core.TILE_M[EARTH]
    ins, dep = np.zeros(len(V)), np.zeros(len(V))
    for P, r, k in tunnels: tn = arclen(V, P); q = sstep(1.18, .90, tn[1] / r[1]); dep = np.maximum(dep, q * sstep(.0, .45, tn[0])); ins = np.maximum(ins, q)
    C = np.zeros((len(V), 4)); C[:, 1] = np.clip(sstep(.25, .75, N[:, 2] + .3 * fbm3(V * 7 * f, 9, 2)) * green(V) * (1 - ins) * .95, 0, 1); C[:, 0] = np.clip(.25 + .75 * dep, 0, 1); C[:, 2] = np.clip(.2 + dep + .2 * fbm3(V * 6 * f, 4, 2), 0, 1); C[:, 3] = .5; b.add(V, F, U, C, EARTH); top = lambda x, y: V[np.argmin((V[:, 0] - x) ** 2 + (V[:, 1] - y) ** 2 - .02 * scale * V[:, 2])]; return b, V, top, ins
def fringe(b, seed, x, y, z, w, n, scale, drop):
    """Fine roots that hang into a hole of half width w whose upper edge is at (x, y, z)."""
    g = np.random.default_rng(seed); k = scale
    for i in range(n): u = (i + .5) / n * 2 - 1 + g.normal(0, .05); yy = y + u * w * .95; zz = z - w * .75 * (1 - math.sqrt(max(1 - u * u * .9, 0))); P = path(key_seed(seed, "r", i), [(x - .20 * k, yy + u * w * .25, zz + .05 * k), (x - .04 * k, yy, zz + .012 * k), (x + g.uniform(-.01, .03) * k, yy + g.normal(0, .015) * k, zz - .03 * k), (x + g.uniform(-.02, .05) * k, yy + g.normal(0, .03) * k, zz - g.uniform(.4, 1.) * drop)], .10, 13); tube(b, P, np.linspace(1, .22, 13) * g.uniform(.0026, .0064) * k ** .8, BARK_OAK, 5, key_seed(seed, "rt", i), grime=.5)
def turf(b, seed, top, box, n, ok, L, scale, blades_=24):
    g = np.random.default_rng(seed); i = k = 0
    while i < n and k < 6000:
        k += 1; x, y = g.uniform(box[0], box[1]), g.uniform(box[2], box[3]); p = top(x, y)
        if (p[0] - x) ** 2 + (p[1] - y) ** 2 > .0006 * scale ** 2 or p[2] < .02 * scale or not ok(p): continue
        q = PBuf(); tuft(q, key_seed(seed, "g", i), blades_, .035 * scale ** .6, g.uniform(*L), "grass_coast" if i % 3 else "grass_river", .0055 * scale ** .5, .55); b.merge(q.xform(t=p - Z * .010 * scale)); i += 1
def burrow_small_mesh(seed):
    """Little hole under a flat stone in a low hump of turf, 0.6 m long, trampled earth before it."""
    k = .42; T = [((.265, 0, .098), (.135, 0, .070), (.040, .006, .056), (-.070, .040, .052))]; b, V, top, _ = dug(seed, [((-.10, .01, 0), (.235, .235, .135), .05), ((-.04, .130, 0), (.190, .140, .098), .05), ((-.07, -.135, 0), (.180, .140, .084), .05), ((.170, .010, -.032), (.150, .125, .056), .05), ((.250, -.040, -.036), (.110, .090, .046), .04), ((.050, 0, .100), (.060, .110, .030), .04)], [(T[0], [.066, .050, .046, .040], .012)], .0066, lambda P: sstep(.13, .04, P[:, 0] + .05 * fbm3(P * 14, 8, 2)), k); g = np.random.default_rng(seed)
    blob(b, (.052, .004, .142), (.098, .128, .0215), LIME, seed + 2, 5, amp=.16, flat_bottom=-.016, spin=False, R=rot("z", .22) @ pitch(-.10), moss=.45); blob(b, (.098, .104, .060), (.040, .034, .046), LIME, seed + 3, 4, amp=.2, moss=.25); blob(b, (.090, -.098, .046), (.034, .030, .034), LIME, seed + 4, 4, amp=.2, moss=.25); fringe(b, seed + 5, .100, .002, .122, .046, 7, .40, .040)
    turf(b, seed + 6, top, (-.34, .12, -.26, .26), 22, lambda p: p[0] < .03 or abs(p[1]) > .125, (.055, .125), k, 18)
    for i in range(12): a = g.uniform(-1.3, 1.3); rr = g.uniform(.07, .17); x, y = .180 + rr * math.cos(a) * .8, rr * math.sin(a) * .9; p = top(x, y); sz = g.uniform(.004, .012); blob(b, (x, y, max(p[2], 0) + sz * .3), (sz * 1.3, sz, sz * .75), LIME if i % 3 else EARTH, key_seed(seed, "s", i), 3)
    for i in range(9): a = g.uniform(0, 6.28); x, y = .150 + g.normal(0, .05), g.normal(0, .06); p = top(x, y); d = A([math.cos(a), math.sin(a), .05]) * g.uniform(.012, .028); tube(b, [p + Z * .0012 - d, p + Z * .0022, p + Z * .0012 + d], .0010, WILLOW, 4, key_seed(seed, "h", i))          # stalks the owner has gnawed off
    b.xform(rot("z", -math.pi / 2)); return dict(buf=b)
def burrow_large_mesh(seed):
    """Overgrown bank, 3.2 m wide, with a large and a smaller entrance, thrown-out earth and the roots of an old tree."""
    k = 2.0; T1 = [(.72, -.46, .355), (.34, -.46, .275), (-.04, -.42, .230), (-.42, -.30, .240)]; T2 = [(.58, .84, .315), (.22, .82, .250), (-.08, .76, .225), (-.38, .60, .235)]
    b, V, top, _ = dug(seed, [((-.52, -.62, .02), (.78, .80, .66), .20), ((-.60, .52, .02), (.80, .88, .80), .20), ((-.42, 1.16, 0), (.60, .52, .44), .18), ((-.42, -1.18, 0), (.56, .48, .36), .18), ((.40, -.44, -.10), (.58, .50, .215), .18), ((.78, -.30, -.11), (.42, .40, .185), .14), ((.34, .86, -.08), (.40, .36, .165), .14), ((.12, -.46, .560), (.17, .34, .085), .14), ((.05, .84, .480), (.14, .25, .070), .12)], [(T1, [.250, .180, .165, .145], .04), (T2, [.180, .128, .118, .105], .03)], .0270, lambda P: sstep(.36, .10, P[:, 0] + .12 * fbm3(P * 4, 8, 2) + .10 * np.sin(P[:, 1] * 3)), k); g = np.random.default_rng(seed)
    fringe(b, seed + 1, .285, -.46, .480, .170, 15, 1.9, .20); fringe(b, seed + 2, .180, .83, .398, .120, 10, 1.6, .13)
    for i, (P, r) in enumerate((([(-.55, .10, .86), (-.18, .08, .800), (.10, .14, .640), (.22, .20, .420), (.34, .24, .180), (.46, .30, -.03)], (.062, .026)), ([(-.45, .05, .84), (-.16, -.06, .775), (.08, -.10, .600), (.24, -.17, .420), (.40, -.10, .200), (.58, -.06, -.02)], (.046, .018)), ([(-.40, .18, .86), (-.10, .36, .790), (.10, .46, .600), (.22, .52, .390), (.27, .52, .200), (.36, .55, .02)], (.040, .016)))):
        Q = path(seed + i, P, 0, 34); s_ = np.stack([top(*p[:2]) for p in Q]); limb(b, Q, np.linspace(*r, 34), BARK_OAK, seed + i, rough=.16, moss=.35)
    lathe(b, [(0, .0), (.205, .0), (.182, .10), (.165, .21), (.160, .285), (.140, .300), (.060, .278), (0, .270)], (-.56, .14, .700), mat=BARK_OAK, n=44, seed=seed, closed=False, rfn=lambda th, r: r * (1 + .10 * np.sin(5 * th) + .05 * np.sin(11 * th + 1)))                                              # rotten stump on top
    turf(b, seed + 7, top, (-1.25, .30, -1.60, 1.62), 74, lambda p: (p[0] < .10 or min(abs(p[1] + .46), abs(p[1] - .83)) > .30) and (p[0] + .56) ** 2 + (p[1] - .14) ** 2 > .045, (.14, .32), k, 26)
    for i in range(26): a = g.uniform(-1.4, 1.4); o = (.50, -.42) if i % 3 else (.38, .86); rr = g.uniform(.15, .55 if i % 3 else .32); x, y = o[0] + rr * math.cos(a) * .8, o[1] + rr * math.sin(a); p = top(x, y); sz = g.uniform(.018, .060); blob(b, (x, y, max(p[2], 0) + sz * .28), (sz * 1.3, sz, sz * .75), LIME, key_seed(seed, "s", i), 4, moss=.1)
    b.xform(rot("z", -math.pi / 2)); return dict(buf=b)
