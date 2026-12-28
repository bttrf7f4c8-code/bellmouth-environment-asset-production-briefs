"""Moths, butterflies and dragonflies of Batch_068 (ORRA-1925 to 1927, 2425 to 2427, 2925 to 2927)."""
from small_ages import *
from small_ages import scaled_fly, tint, dragon, STONE
from orra_small import WINGS, Rooms, wing, feelers, bugleg, mothwing, flywing, moth, butterfly, dragonfly
from orra_flora import cell_uv, ATLAS
import orra_core as core
import rest_ground as rg

HANG = np.stack([A([0, 0, 1.]), A([-1., 0, 0]), A([0, -1., 0])], 1)        # body upright, head up, back towards -Y
UPRIGHT = A([[0, 0, 1.], [0, -1., 0], [1., 0, 0]])                         # body upright on a stem, back towards +X
def seat(q, R, t, B): return {n: tuple(np.round(R @ A(p) + A(t), 4)) for n, p in B.sc.joints.items()}
def ribbon(b, P, side, W, cell, seed, sway=.6):
    """Long leaf along P as one two-sided card; side = direction of its width at every point."""
    P = A(P, float); n = len(P); t = np.linspace(0, 1, n); w = W / 2 * np.clip(1 - t ** 3, 0, 1) ** .7 * (.55 + .45 * np.clip(t * 6, 0, 1)); T = nrm(np.gradient(P, axis=0)); S_ = A(side, float) * np.ones((n, 1)); S_ = nrm(S_ - T * (S_ * T).sum(1)[:, None]); N = nrm(np.cross(T, S_)); V = np.stack([P - S_ * w[:, None], P + N * (w * .18)[:, None], P + S_ * w[:, None]], 1).reshape(-1, 3); i = np.arange(n * 3).reshape(n, 3)
    F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); keep = np.linalg.norm(np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]]), axis=1) > 1e-10; F = F[keep]; uv = cell_uv(np.full((n, 3), cell), np.repeat(t[:, None], 3, 1), np.tile([-.45, 0, .45], (n, 1))).reshape(-1, 2); K = np.zeros((n * 3, 4)); K[:, 2] = .2; K[:, 3] = .5; return b.add(V, F, uv[F], K, ATLAS, n=np.repeat(N, 3, 0), w=np.stack([np.repeat(t ** 1.5 * sway, 3), np.zeros(n * 3)], 1))
def ragwing(b, B, cell, hinge, span, lead, trail, dirs, t, n, m, seed, keep, jag, wave=0.):
    """Wing with a torn outer edge: keep = part of the length that is left at the leading and trailing edge."""
    S_, F_, U_ = [unit(A(d, float)) for d in dirs]; q = np.linspace(0, 1, n); a = catmull(A(lead, float), q * (len(lead) - 1)); c = catmull(A(trail, float), q * (len(trail) - 1)); g = np.random.default_rng(seed); k = np.linspace(0, 1, m); K = keep[0] + (keep[1] - keep[0]) * k + jag * (np.abs((k * 4.3 + g.random()) % 1 - .5) * 4 - 1) + g.normal(0, jag * .4, m); K = np.clip(K, .08, .97); G = np.zeros((n, m, 3))
    for j in range(m): s_ = q * K[j]; x0, x1 = np.interp(s_, q, a), np.interp(s_, q, c); G[:, j] = A(hinge) + S_ * (span * s_)[:, None] + F_ * (x0 + (x1 - x0) * k[j])[:, None] + U_ * (wave * np.sin(k[j] * 9 + s_ * 5) * s_ + .05 * span * s_ * (1 - s_))[:, None]
    return blade(b, B, cell, G, t, seed, .5, None, v=(0, float(K.mean())))
def legs_(b, B, k, rows, r): [bugleg(b, B, [A([x, e * y, z]) * k for x, y, z in p], r) for e in (-1, 1) for p in rows]

# =====================================================================================
# MOTHS: 1925 in a crack of bark   2425 rolled round a reed   2925 with a torn wing
# =====================================================================================
def cloud(u, v, a, c, s):
    """Uneven tone over a wing: fine noise, a along and c across the veins."""
    u, v = np.broadcast_arrays(np.asarray(u, float), np.asarray(v, float)); return fbm3(np.stack([u * a, v * c, 0 * u + s], -1).reshape(-1, 3), 7, 4).reshape(u.shape)
def barkwing(u, v):
    """Fore wing like old bark: grey, dark zigzag lines, a pale patch near the tip."""
    n1 = cloud(u, v, 26, 34, 1.); c = shades(.48 + .55 * n1 + .15 * (v - .5), (.225, .215, .195), (.375, .360, .325), (.545, .530, .480)); z = lambda c0, w, p: sstep(w * 1.6, w * .5, np.abs(v - c0 + .030 * (np.abs((u * 5 + p) % 1 - .5) * 4 - 1))); c = over(c, (.105, .098, .088), np.clip(z(.22, .012, 0) + z(.47, .011, .3) + z(.76, .013, .6), 0, 1) * .9); c = over(c, (.63, .61, .55), z(.795, .009, .6) * .8 + sstep(.09, .05, np.hypot((u - .42) * .5, v - .585)) * .55); c = over(c, (.255, .285, .215), sstep(.45, .8, np.sin(u * 17 + 5 * v) * np.sin(v * 15 + 1)) * .5); return np.where((((u * 9) % 1 < .45) & (v > .955))[..., None], A((.16, .15, .13)), c), .05 * n1 * .5, .9 + 0 * u
def strawwing(u, v):
    """Narrow wing the colour of dry reed, with fine lines along the veins and one dark streak."""
    n1 = cloud(u, v, 70, 9, 2.); c = shades(.52 + .55 * n1 + .12 * (v - .5), (.485, .395, .245), (.655, .560, .375), (.790, .710, .520)); c = over(c, (.315, .235, .150), sstep(.035, .012, np.abs(u - .46 - .06 * np.sin(v * 5))) * sstep(.10, .25, v) * sstep(.97, .80, v) * .85); c = over(c, (.23, .175, .12), sstep(.030, .020, np.hypot((u - .60) * .35, v - .62)) + sstep(.022, .014, np.hypot((u - .30) * .35, v - .78))); return over(c, (.86, .80, .64), sstep(.955, .975, v) * .7), .05 * n1 * .5, .86 + 0 * u
def clovewing(hind):
    """Warm brown wing with a slanting pale band."""
    def fn(u, v): n1 = cloud(u, v, 24, 30, 3.); c = shades(.45 + .55 * n1 + .2 * (v - .5), (.205, .130, .092), (.345, .225, .155), (.480, .345, .245)); q = v + .22 * (u - .5); c = over(c, (.690, .585, .435), sstep(.055, .035, np.abs(q - (.60 if not hind else .66))) * .92); c = over(c, (.125, .080, .062), sstep(.014, .006, np.abs(np.abs(q - (.60 if not hind else .66)) - .062)) + sstep(.015, .007, np.abs(q - .28)) * .8); c = over(c, (.63, .33, .15), sstep(.040, .030, np.hypot((u - .38) * .45, v - .40)) * (0 if hind else 1)); return over(c, (.60, .50, .38), sstep(.950, .965, v) * .8), .02 * n1, .9 + 0 * u
    return fn
def moth_kind(name, k, h, fore, hind, col, slim=1.):
    """Moth body in another size and build: col(c, x) = change of the colours."""
    @animal(name, h, extra=(("fore", .024 * k, .044 * k), ("hind", .024 * k, .030 * k), ("leg", .0030 * k, .014 * k)))
    def make():
        _, paint, _, o = moth.raw(); s = Sculpt(); s.ball(A([.0070, 0, .0066 * slim]) * k, A([.0090, .0064 * slim, .0056 * slim]) * k, .004 * k); s.ball(A([.0165, 0, .0058 * slim]) * k, A([.0038, .0040 * slim, .0036]) * k, .002 * k); s.chain([A(p) * k for p in ((.001, 0, .0062 * slim), (-.012, 0, .0058 * slim), (-.0255, 0, .0042 * slim))], A([.0052 * slim, .0050 * slim, .0014]) * k, .003 * k, n=8); s.joint(body=A([.005, 0, .0065]) * k, wing_fore_l=A([.0095, .0045, .0082]) * k, wing_hind_l=A([.0030, .0045, .0076]) * k)
        def pt(P, N, st, cl): c, h_, r = paint(P / k, N, st, cl); return col(c, P[:, 0] / k), h_, r
        return s, pt, None, dict(L=6, cells=dict(fore=fore, hind=hind, leg=o["cells"]["leg"]))
    return make
moth_bark = moth_kind("MothInBark", 1.25, .00078, barkwing, tint(mothwing(1), (.80, .82, .80)), lambda c, x: c.mean(1)[:, None] * A([.96, .93, .84]))
moth_reed = moth_kind("MothOnReed", .82, .00054, strawwing, tint(strawwing, (1.1, 1.08, 1.05)), lambda c, x: c.mean(1)[:, None] * A([1.55, 1.32, .94]), .78)
moth_torn = moth_kind("MothTornWing", 1.10, .00072, clovewing(0), clovewing(1), lambda c, x: c.mean(1)[:, None] * A([1.02, .74, .56]))
def moth_dress(q, B, k, seed, slim=1., n=420, laid=False):
    """Eyes, feelers, legs and fur of a moth."""
    for e in (-1, 1): eye(q, A([.0180, e * .0030 * slim, .0062 * slim]) * k, .0014 * k, (.4, e * .9, .1), "dark", seed, 10); [bugleg(q, B, [A(p) * A([1, e, 1]) * k for p in r_], .00042 * k) for r_ in (((.0140, .0035, .0040), (.0172, .0080, .0046), (.0205, .0092, .0003)), ((.0085, .0040, .0036), (.0080, .0105, .0040), (.0100, .0140, .0003)))]
    feelers(q, B, "leg", A([.0190, .0016, .0072 * slim]) * k, (-.90, .42, .06) if laid else (.55, .82, .10), .0150 * k, .00030 * k, seed, 13); locks(q, B, B.mat, seed + 1, n, .0042 * k, .0011 * k, .55, lambda P, N: BACK + 0 * P, lambda P: ((P[:, 0] > -.004 * k) & (P[:, 0] < .0155 * k) & (P[:, 2] > .005 * k * slim)) * 1.)
def moth_bark_mesh(seed, bark=True):
    """Moth pressed flat into a crack of bark, fore wings laid over each other on its back."""
    B = moth_bark(); k = 1.25; q = PBuf(); B.add(q, B.mat, seed, 0.)
    for e in (-1, 1):
        o = A([0, 0, .0010 if e > 0 else 0]); wing(q, B, "hind", A([.0030, e * .0030, .0070]) * k + o * .5, .0330, [.0050, .0085, .0080, .0020], [-.0050, -.0120, -.0125, -.0060], ((-.975, e * .20, -.07), (.2, e * .95, -.24), Z), .00030, 13, 9, .02, seed); wing(q, B, "fore", A([.0095, e * .0030, .0084]) * k + o, .0530, [.0030, .0080, .0098, .0096, .0040], [-.0050, -.0130, -.0160, -.0165, -.0090], ((-.982, e * .155, -.080), (.155, e * .945, -.28), Z), .00036, 21, 11, .03, seed + 1)
    moth_dress(q, B, k, seed, laid=True); y0 = .0205; t = (0, y0 if bark else 0., 0.); b = PBuf(); b.merge(q.xform(HANG, t))
    if bark:
        Rk = .15; xs, zs = np.linspace(-.095, .095, 128), np.linspace(-.145, .125, 170); U, W = np.meshgrid(xs, zs, indexing="ij"); P = np.stack([U * 1., 0 * U, W], -1).reshape(-1, 3); xc = .004 * np.sin(W * 17); cr = sstep(1.12, .72, np.hypot((U - xc) / .0265, np.maximum(np.abs(W + .012) - .035, 0) / .045)); rib = 1 - np.abs(np.sin((U + .012 * np.sin(W * 13) + .010 * fbm3(P * 9, 3, 2).reshape(U.shape)) * 105)) ** .45; brk = sstep(.10, .0, np.abs((W * 11 + 2.2 * np.sin(U * 60) + .8 * fbm3(P * 12, 4, 2).reshape(U.shape)) % 1 - .5)); rel = .0100 * (1 - rib) * (1 - .55 * brk) + .0030 * fbm3(P * 60, 5, 3).reshape(U.shape) + .0012 * fbm3(P * 190, 6, 2).reshape(U.shape)
        Y_ = Rk - np.sqrt(Rk ** 2 - U ** 2) - rel * (1 - .93 * cr) + (y0 + .0012) * cr; G = np.stack([U, Y_, W], -1); b2 = PBuf(); slab_grid(b2, G, .012, BARK_OAK, seed + 3, grime=.45, moss=.12); k2 = 2 * (len(xs) - 1) * (len(zs) - 1); b2.U[-1][:k2] = b2.V[-1][b2.F[-1][:k2]][..., [2, 0]] * [1, -1] / .30 + .37; b.merge(b2)      # texture laid straight over the piece, 0.30 m per tile
    return dict(buf=b, joints=seat(q, HANG, t, B))
def moth_reed_mesh(seed, stem=True):
    """Slender straw-coloured moth with its wings rolled round a reed stem."""
    B = moth_reed(); k = .82; q = PBuf(); B.add(q, B.mat, seed, 0.); r = .0042
    for e in (-1, 1):
        for cell, x0, L, w0, ph0, dz in (("hind", .0030, .0250, 1.75, .25, .0004), ("fore", .0088, .0400, 2.25, -.10, .0010)):
            n, m = 21, 11; G = np.zeros((n, m, 3)); x0, L = x0 * k, L * k * 1.12
            for i, t in enumerate(np.linspace(0, 1, n)):
                gr = float(sstep(-.05, .42, t)); wd = w0 * (.10 + .90 * gr) * math.sqrt(max(1 - max((t - .80) / .203, 0) ** 2.2, .0015)); mid_ = .30 * (1 - gr) + (ph0 + w0 * .46 * (1 + .12 * t)) * gr
                for j, s_ in enumerate(np.linspace(-.5, .5, m)): ph = mid_ - s_ * wd; rho = r + .0010 + dz * (1 if e > 0 else .55) + (.0062 * slimtop(ph)) * (1 - .55 * t); G[i, j] = (x0 - L * t, e * math.sin(ph) * rho, -r + math.cos(ph) * rho + .0007 * t)
            blade(q, B, cell, G, .00030, seed, .5)
        eye(q, A([.0180, e * .0024, .0048]) * k, .0014 * k, (.4, e * .9, .1), "dark", seed, 10); [bugleg(q, B, [A([x, e * .0030, .0022]) * k, A([x + dx * .6, e * .0050, -.0012]) * k, A([x + dx, 0, -r / k]) * k + A([0, e * r * .90, -r * .1])], .00034) for x, dx in ((.0140, .0060), (.0095, .0035))]
    feelers(q, B, "leg", A([.0190, .0014, .0056]) * k, (.93, .30, -.10), .0170, .00026, seed, 0); locks(q, B, B.mat, seed + 1, 300, .0034 * k, .0009 * k, .45, lambda P, N: BACK + 0 * P, lambda P: ((P[:, 0] > .002 * k) & (P[:, 0] < .0155 * k) & (P[:, 2] > .004 * k)) * 1.)
    b = PBuf(); t = (r, 0, 0) if stem else (0, 0, 0); b.merge(q.xform(UPRIGHT, t))
    if stem:
        P = path(seed, [(.0010, 0, -.170), (.0004, 0, -.08), (0, 0, 0), (0, 0, .055), (-.0010, .001, .130), (-.003, .003, .190)], 0, 34); tube(b, P, np.linspace(.0045, .0034, 34), WILLOW, 10, seed); [tube(b, [(float(np.interp(z, P[:, 2], P[:, 0])), 0, z - .0011), (float(np.interp(z, P[:, 2], P[:, 0])), 0, z + .0011)], .0049, WILLOW, 10, seed + 5) for z in (-.105, .098)]
        for a, z, L in ((2.9, -.103, .20), (.3, .100, .16)): u = A([math.cos(a), math.sin(a), 0]); T_ = np.linspace(0, 1, 17); ribbon(b, np.outer(.004 + L * .55 * T_ ** 1.3, u) + np.outer(z + L * .85 * T_ - L * .55 * T_ ** 2.2, Z), np.cross(Z, u), .0095, CELL["reed"], seed + int(L * 100))
    return dict(buf=b, joints=seat(q, UPRIGHT, t, B))
def slimtop(ph): return math.exp(-(ph / .85) ** 2)                     # the wings bulge over the body and lie on the stem beside it
def moth_torn_mesh(seed):
    """Moth that sits askew: one fore wing is torn off at half length and stands up, the other wings lie half open."""
    B = moth_torn(); k = 1.10; q = PBuf(); B.add(q, B.mat, seed, 0.); H_ = lambda e: ((-.70, e * .71, -.10), (.71, e * .70, 0), Z); wing(q, B, "hind", A([.0020, -.0035, .0054]) * k, .0330, [.0077, .0094, .0066, -.0011], [-.0066, -.0190, -.0198, -.0077], H_(-1), .00032, 15, 11, .05, seed); wing(q, B, "fore", A([.0090, -.0035, .0074]) * k, .0485, [.0033, .0068, .0073, .0055, .0007], [-.0066, -.0132, -.0182, -.0209, -.0115], ((-.60, -.80, -.085), (.80, -.60, -.05), Z), .00038, 19, 11, .07, seed + 1)
    wing(q, B, "hind", A([.0020, .0035, .0054]) * k, .0330, [.0077, .0094, .0066, -.0011], [-.0066, -.0190, -.0198, -.0077], ((-.34, .935, -.10), (.94, .34, 0), Z), .00032, 15, 11, .04, seed + 2); S_ = unit(A([-.30, .62, .72])); F_ = unit(A([.92, .30, .20]) - S_ * (A([.92, .30, .20]) @ S_)); ragwing(q, B, "fore", A([.0090, .0035, .0078]) * k, .0485, [.0033, .0068, .0073, .0055, .0007], [-.0066, -.0132, -.0182, -.0209, -.0115], (S_, F_, np.cross(S_, F_)), .00038, 15, 19, seed + 3, (.66, .40), .065, .0011); moth_dress(q, B, k, seed); b = PBuf(); R = rot("z", .22) @ rot("x", .10); b.merge(q.xform(R, (0, 0, .0009))); return dict(buf=b, joints=seat(q, R, (0, 0, .0009), B))

# =====================================================================================
# BUTTERFLIES: 1926 under a leaf   2426 drinking   2926 old, on a seed head
# =====================================================================================
def fly_kind(name, k, h, col, mul, wear=0., add=(0, 0, 0)):
    @animal(name, h, extra=(("fore", .042 * k, .074 * k), ("hind", .046 * k, .058 * k), ("leg", .0030 * k, .022 * k)))
    def make(): s, paint, o = scaled_fly(butterfly.raw, k); return s, (lambda P, N, st, cl: (np.clip(paint(P, N, st, cl)[0] * A(col), 0, 1), .05 * st, .85 + 0 * st)), None, dict(L=6, cells=dict(fore=tint(flywing(0), mul, add, wear), hind=tint(flywing(1), mul, add, wear), leg=o["cells"]["leg"]))
    return make
fly_rain = fly_kind("ButterflyUnderLeaf", 1.05, .00088, (1.05, 1., .95), (1.10, 1.00, .86))
fly_mud = fly_kind("ButterflyDrinking", .82, .00070, (.95, 1.12, 1.08), (.66, 1.04, .98), 0., (.0, .015, .015))
fly_old = fly_kind("ButterflyWorn", 1.18, .00098, (1.15, 1.08, .98), (1.10, 1.02, .92), .95, (.035, .03, .025))
FLEGS = [((.0140, .0030, .0130), (.0178, .0100, .0135), (.0208, .0135, .0040), (.0225, .0150, .0003)), ((.0085, .0030, .0130), (.0085, .0105, .0135), (.0085, .0145, .0040), (.0085, .0160, .0003)), ((.0040, .0030, .0130), (-.0005, .0100, .0135), (-.0040, .0135, .0040), (-.0060, .0150, .0003))]
def fly_body(B, k, seed, ups, sw=(-.50, .30), feel=(.80, .42, .42), torn=(), gap=0., curl=.05):
    """Butterfly with its own wing angle on each side; torn = {(side, "hind" or "fore"): (kept at the leading edge, at the trailing edge, roughness)}."""
    q = PBuf(); B.add(q, B.mat, seed, 0.); torn = dict(torn)
    for e, up in zip((-1, 1), ups):
        a = math.radians(up); s1 = A([0, e * math.cos(a), math.sin(a)]); n1 = A([0, -e * math.sin(a), math.cos(a)]); dr = lambda f: (s1 * math.sqrt(1 - f * f) + X * f, X * math.sqrt(1 - f * f) - s1 * f, n1); o = A([0, e * (.0030 + gap), 0])
        for cell, hinge, sp, ld, tr, f, t, n, d in (("hind", (.0040, 0, .0185), .0580, [.0090, .0190, .0205, .0150, .0010], [-.0080, -.0210, -.0265, -.0245, -.0085], sw[0], .00042, 21, -.0004), ("fore", (.0110, 0, .0192), .0760, [.0050, .0110, .0150, .0150, .0050], [-.0070, -.0190, -.0245, -.0215, -.0130], sw[1], .00046, 23, .0004)):
            p = (o + A(hinge) + n1 * d) * k; ld, tr = A(ld) * k, A(tr) * k
            if (e, cell) in torn: k0, k1, j = torn[(e, cell)]; ragwing(q, B, cell, p, sp * k, ld, tr, dr(f), t * k, n, 25, seed + (cell == "fore") + 7 * e, (k0, k1), j, .0008)
            else: wing(q, B, cell, p, sp * k, ld, tr, dr(f), t * k, n, 13, curl, seed + (cell == "fore"), None, .0004)
        eye(q, A([.0200, e * .0026, .0178]) * k, .0017 * k, (.42, e * .88, .15), "dark", seed, 12)
    feelers(q, B, "leg", A([.0212, .0014, .0190]) * k, feel, .0260 * k, .00030 * k, seed, 0, True); locks(q, B, B.mat, seed + 1, 260, .0036 * k, .0010 * k, .45, lambda P, N: BACK + 0 * P, lambda P: ((P[:, 0] > -.001 * k) & (P[:, 0] < .0165 * k)) * 1.); return q
def fly_rain_mesh(seed, leaf=True):
    """Butterfly that waits for the rain to stop: it hangs head up under a big leaf with shut wings."""
    B = fly_rain(); k = 1.05; q = fly_body(B, k, seed, (87.5, 87.5), (-.62, .10), (.86, .36, .28), gap=.0009); [bugleg(q, B, [A([x, e * .0030, .0130]) * k, A([x + dx * .45, e * .0072, .0125]) * k, A([x + dx * .8, e * .0086, .0045]) * k, A([x + dx, e * .0080, .0002]) * k], .00045 * k) for e in (-1, 1) for x, dx in ((.0140, .0070), (.0085, .0010), (.0040, -.0075))]
    R = rot("y", -.42) @ np.diag([1., -1., -1.]); t = A([0, 0, 0]); b = PBuf(); b.merge(q.xform(R, t))
    if leaf:
        T_ = np.linspace(0, 1, 27); d = R @ X; nl = R @ -Z; mid_ = np.outer((T_ - .52) * .185, d) + np.outer(.0006 + .046 * np.maximum(np.abs((T_ - .52) * 2) - .24, 0) ** 2 * -np.where(T_ > .52, 1.35, .55), nl); W_ = .043 * np.sin(np.pi * np.clip(T_, .012, .985) ** .78) ** .72 * (1 + .035 * np.sin(T_ * 47)); s = np.linspace(-1, 1, 13); n = len(T_); y = np.cross(nl, d)
        V = (mid_[:, None] + (W_[:, None] * s[None])[..., None] * y + (.0060 * np.abs(s) ** 1.6 * -(.8 + .5 * T_[:, None]) + .0009 * np.sin(T_[:, None] * 60 + np.abs(s) * 7) * np.abs(s))[..., None] * nl); V = V + nl * (.0009 - ((V - 0) @ nl)[int(round(.52 * 26)), 6]); i = np.arange(n * 13).reshape(n, 13); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); N = nrm(np.cross(np.gradient(V, axis=1), np.gradient(V, axis=0)).reshape(-1, 3)); N = N * np.sign(N @ nl)[:, None]; uv = cell_uv(np.full((n, 13), CELL["dock"]), np.repeat(T_[:, None], 13, 1), np.repeat(s[None] * .47, n, 0)).reshape(-1, 2); K = np.zeros((n * 13, 4)); K[:, 2] = .12; K[:, 3] = .4
        fn = np.cross(V.reshape(-1, 3)[F[:, 1]] - V.reshape(-1, 3)[F[:, 0]], V.reshape(-1, 3)[F[:, 3]] - V.reshape(-1, 3)[F[:, 0]]).sum(0) @ nl; F = F if fn > 0 else F[:, ::-1]; b.add(V.reshape(-1, 3), F, uv[F], K, ATLAS, n=N, w=np.zeros((n * 13, 2)) + [.25, .5]); o = V[0, 6]; far = V[-1, 6]; o, far = (o, far) if o[2] < far[2] else (far, o)
        tube(b, path(seed, [V[1, 6] - nl * .0008, V[0, 6] - nl * .0010, V[0, 6] - d * .030 + nl * .002, V[0, 6] - d * .070 - Z * .012 + nl * .010, V[0, 6] - d * .095 - Z * .050 + nl * .012], 0, 22), np.linspace(.0011, .0024, 22), WILLOW, 8, seed + 2)
    return dict(buf=b, joints=seat(q, R, t, B))
def fly_mud_mesh(seed, mud=True):
    """Small dark butterfly drinking from wet mud, tongue unrolled, wings half shut."""
    B = fly_mud(); k = .82; q = fly_body(B, k, seed, (61, 66), (-.56, .22), (.72, .52, .46)); legs_(q, B, k, FLEGS, .00045 * k); twig(q, B, "leg", path(1, [A(p) * k for p in ((.0222, 0, .0160), (.0262, .0002, .0128), (.0292, .0004, .0070), (.0300, .0003, .0014), (.0312, .0002, -.0003))], 0, 15), (.00042 * k, .00034 * k, .00026 * k), 6); g = np.random.default_rng(seed); h = lambda x, y: .0062 + (.0016 * np.sin(x * 70 + 2 * np.sin(y * 50)) * np.sin(y * 62 + 1) + .0040 * np.exp(-((x + .055) / .018) ** 2 - ((y - .030) / .020) ** 2)) * sstep(.022, .045, np.hypot(np.asarray(x) - .006, y)); b = PBuf()
    if mud:
        rg.sandbed(b, seed, .088, .070, h, wet=.97, nr=34, na=96, mat=EARTH, dive=.007, wob=.10)
        for i in range(17): a = g.uniform(0, 6.28); r = g.uniform(.034, .072); x, y = r * math.cos(a) * 1.12, r * math.sin(a) * .88; s_ = g.uniform(.0014, .0052); blob(b, (x, y, float(h(x, y)) + s_ * .25), (s_ * 1.3, s_, s_ * .7), LIME, key_seed(seed, "p", i), 3, wet=.6)
        a = g.uniform(0, 6.28, 5); [tube(b, path(key_seed(seed, "s", i), [A([.050 * math.cos(t) - d * math.cos(t + 1.3), .044 * math.sin(t) - d * math.sin(t + 1.3), 0]) + Z * (float(h(.05 * math.cos(t), .044 * math.sin(t))) + .0018 * (1 + abs(d) * 20)) for d in (-.018, 0, .016)], .0, 8), .0007, WILLOW, 5, key_seed(seed, "w", i), wet=.5) for i, t in enumerate(a)]
    t = (0, 0, float(h(0., 0.)) if mud else 0.); b.merge(q.xform(np.eye(3), t)); return dict(buf=b, joints=seat(q, np.eye(3), t, B))
def fly_old_mesh(seed, head=True):
    """Large worn butterfly at the end of its days: scales rubbed off, one hind wing broken away, body tilted on a dry seed head."""
    B = fly_old(); k = 1.18; q = fly_body(B, k, seed, (24, 41), (-.46, .34), (.70, .50, .50), {(-1, "hind"): (.36, .20, .05), (-1, "fore"): (.90, .80, .045), (1, "hind"): (.90, .84, .040), (1, "fore"): (.95, .88, .025)}); legs_(q, B, k, FLEGS, .00045 * k); R = rot("z", .15) @ rot("x", .20) @ rot("y", -.12); b = PBuf(); b.merge(q.xform(R, (0, 0, .0010))); g = np.random.default_rng(seed)
    if head:
        S_ = path(seed, [(.004, .003, -.255), (.001, .001, -.15), (0, 0, -.062), (0, 0, -.044)], 0, 20); tube(b, S_, np.linspace(.0030, .0021, 20), WILLOW, 8, seed, grime=.5); n = 21
        for i in range(n):                                                                                   # rays of the umbel, each with a small cluster of seeds
            r = .040 * math.sqrt((i + .4) / n); a = i * 2.39996; e = R @ A([r * math.cos(a), r * math.sin(a), .0012 - 1.6 * r * r + g.normal(0, .0005)]); tube(b, path(key_seed(seed, "r", i), [(0, 0, -.045), e * A([.55, .55, 0]) + Z * (-.030 + .4 * e[2]), e - Z * .005], 0, 9), np.linspace(.0010, .0006, 9), WILLOW, 5, key_seed(seed, "ry", i), grime=.5); m = 8
            for j in range(m): rr = .0062 * math.sqrt((j + .3) / m); w = j * 2.4 + i; c = e + R @ A([rr * math.cos(w), rr * math.sin(w), .0006 - 26 * rr * rr]); tube(b, [e - Z * .0052, (e - Z * .0052 + c) / 2 + A([math.cos(w), math.sin(w), 0]) * .0008, c], .00032, WILLOW, 4, key_seed(seed, "st", i, j)); blob(b, c, (.0011, .0015, .0021), BARK_PINE, key_seed(seed, "sd", i, j), 2, amp=.10)
        for i in range(5): a = i * 1.26 + .4; T_ = np.linspace(0, 1, 9); u = A([math.cos(a), math.sin(a), 0]); ribbon(b, np.outer(.002 + .024 * T_, u) + np.outer(-.046 - .016 * T_ ** 2, Z), np.cross(Z, u), .0034, CELL["dead_tan"], seed + i, .2)
    return dict(buf=b, joints=seat(q, R, (0, 0, .0010), B))

# =====================================================================================
# DRAGONFLIES: 1927 under a bent leaf   2427 dark-winged, at the stream   2927 on a stone
# =====================================================================================
dragon_leaf = dragon("DragonflyUnderLeaf", .00078, 1.06, (1.15, 1.05, 1.), lambda c, x, z: lerp(c, c.mean(1)[:, None] * A([1.20, .98, .42]) + A([.10, .085, .02]), .80 + 0 * x))
ROOMS = lambda: Rooms(WINGS, fore=(1., .5, -1., .5), hind=(1., 0., -1., .5))
def dragon_leaf_mesh(seed, leaf=True):
    """Dragonfly hanging upright under the bend of a reed leaf, wings half drawn back."""
    B = dragon_leaf(); k = 1.06; q = PBuf(); B.add(q, B.mat, seed, 0.); R = ROOMS()
    for e in (-1, 1):
        wing(q, R, "hind", A([.0040, e * .0020, .0104]) * k, .0455, [.0024, .0036, .0042, .0044, .0010], [-.0064, -.0128, -.0104, -.0076, -.0022], ((-.42, e * .900, .02), (.905, e * .42, .04), Z), .00016, 15, 7, .03, seed, WINGS, .00025); wing(q, R, "fore", A([.0092, e * .0020, .0106]) * k, .0490, [.0018, .0030, .0038, .0042, .0010], [-.0032, -.0076, -.0080, -.0066, -.0020], ((-.16, e * .975, .10), (.985, e * .16, 0), Z), .00016, 15, 7, .03, seed + 1, WINGS, .00025)
        eye(q, A([.0172, e * .0022, .0050]) * k, .0026 * k, (.45, e * .80, .35), "dark", seed, 14, .8, 3); [bugleg(q, B, [A([x, e * .0030, .0014]) * k, A([x + dx * .4, e * (.0066 + .1 * dx), -.0012]) * k, A([x + dx, e * y, -.0047]) * k], .00038) for x, dx, y in ((.0118, .0060, .0046), (.0078, .0068, .0030), (.0040, .0076, .0050))]
    b = PBuf(); b.merge(q.xform(HANG, (0, 0, 0)))
    if leaf:
        P = path(seed, [(-.150, .013, -.070), (-.118, .010, -.034), (-.062, .0062, .0045), (0, .0052, .0150), (.060, .0062, -.0010), (.108, .010, -.044), (.132, .014, -.104)], 0, 41); t = np.linspace(-1, 1, 41); ribbon(b, P, np.stack([0 * t, .9 * sstep(.25, .9, np.abs(t)), 1 - .7 * sstep(.25, .9, np.abs(t))], 1), .0125, CELL["reed"], seed, .4); S_ = path(seed + 1, [(-.146, .016, -.300), (-.149, .0145, -.17), (-.1505, .0132, -.070), (-.151, .012, .02), (-.149, .012, .085)], 0, 26); tube(b, S_, np.linspace(.0040, .0028, 26), WILLOW, 9, seed); tube(b, [(-.1505, .0132, -.074), (-.1507, .0131, -.066)], .0040, WILLOW, 9, seed + 4); T_ = np.linspace(0, 1, 13); ribbon(b, np.stack([-.149 - .06 * T_ ** 1.2, .012 + .03 * T_, .083 + .105 * T_ - .035 * T_ ** 2], 1), (0, 1, .2), .0085, CELL["reed"], seed + 6, .6)
    return dict(buf=b, joints=seat(q, HANG, (0, 0, 0), B))
def nightwing(hind):
    """Broad opaque wing, blue-black with a brown sheen and fine veins, clear only at its root."""
    def fn(u, v): fan = (u - .5) * 11 / (1 + .3 * v); vn = sstep(.12, .03, np.abs(np.abs(fan % 1 - .5) - .5)) * .8 + sstep(.10, .03, np.abs((v * 26 + .4 * np.sin(u * 20)) % 1 - .5)) * .35; c = shades(.45 + .22 * np.sin(u * 5 + v * 7) + .15 * np.sin(v * 13), (.030, .042, .078), (.055, .085, .135), (.105, .125, .165)); c = over(c, (.150, .105, .070), sstep(.22, .02, v) * .9 + sstep(.90, 1.0, v) * .7); c = over(c, (.17, .155, .13), np.clip(vn, 0, 1) * .42); return c, .06 * vn, .40 - .1 * vn
    return fn
@animal("DragonflyNightWing", .00068, extra=(("leg", .0030, .021), ("fore", .017, .036), ("hind", .017, .034)))
def dragon_night():
    _, paint, _, o = dragonfly.raw(); s = Sculpt(); s.ball((.0058, 0, .0050), (.0078, .0040, .0054), .003); s.ball((.0158, 0, .0046), (.0024, .0030, .0026), .002); s.chain([(-.001, 0, .0056), (-.0100, 0, .0060), (-.036, 0, .0052), (-.0560, 0, .0046)], [.0026, .0015, .0014, .0015], .002, n=16); s.both(lambda e: s.bone((-.0565, e * .0007, .0046), (-.0600, e * .0015, .0044), .0006, .0003, .0008)); s.joint(body=(.005, 0, .005), wing_fore_l=(.0080, .0020, .0098), wing_hind_l=(.0040, .0020, .0096), abdomen=(-.004, 0, .006))
    def pt(P, N, st, cl): c, h_, r = paint(P, N, st, cl); x = P[:, 0]; f = (-(x + .004) / .0065) % 1; ring = sstep(.12, .02, np.minimum(f, 1 - f)) * sstep(-.003, -.006, x); c = shades(.5 + .35 * fbm3(P * 260, 5, 2) + .3 * N[:, 2], (.030, .095, .098), (.055, .190, .180), (.120, .330, .290)); return over(c, (.02, .035, .040), ring * .85), -.05 * ring + .03 * fbm3(P * 420, 31, 3) * sstep(-.004, .002, x), .26 + .1 * ring
    return s, pt, None, dict(L=4, cells=dict(leg=o["cells"]["leg"], fore=nightwing(0), hind=nightwing(1)))
def dragon_night_mesh(seed, stem=True):
    """Slender dark-winged dragonfly at a stream: wings shut above its back, front feet round a rush stem."""
    B = dragon_night(); q = PBuf(); B.add(q, B.mat, seed, 0.)
    for e in (-1, 1):
        S1 = unit(A([-.80, e * .045, .60])); F1 = unit(A([.60, 0, .80]) - S1 * (A([.60, 0, .80]) @ S1)); N_ = A([0, -e, 0]); wing(q, B, "hind", (.0040, e * .0013, .0094), .0345, [.0022, .0058, .0070, .0062, .0016], [-.0030, -.0078, -.0096, -.0090, -.0036], (S1 - Z * .10, F1, N_), .00020, 19, 11, .02, seed, None, .0002); wing(q, B, "fore", (.0082, e * .0016, .0096), .0360, [.0020, .0052, .0066, .0062, .0016], [-.0026, -.0070, -.0090, -.0088, -.0036], (S1, F1, N_), .00020, 19, 11, .02, seed + 1, None, .0002)
        eye(q, (.0166, e * .0027, .0052), .0018, (.35, e * .90, .25), "dark", seed, 14, .8, 3); [bugleg(q, B, [(x, e * .0028, .0018), ((x + .0195) / 2, e * .0062, zf * .45), (.0204 + zf * .06, e * .0015, zf)], .00034) for x, zf in ((.0112, -.0030), (.0078, -.0080), (.0044, -.0130))]
    for e in (-1, 1): twig(q, B, "leg", [(.0176, e * .0009, .0062), (.0196, e * .0016, .0076)], (.00018, .00010), 5)
    b = PBuf(); R = rot("y", -.10); b.merge(q.xform(R, (0, 0, 0)))
    if stem:
        P = path(seed, [(.010, .002, -.210), (.0165, .0005, -.095), (.0203, 0, -.012), (.0222, 0, .010), (.0246, .001, .045), (.0252, .003, .095), (.0215, .007, .150)], 0, 34); tube(b, P, np.linspace(.0024, .0010, 34), WILLOW, 8, seed)
        for a, z, L, w in ((2.6, -.20, .19, .006), (-.7, -.205, .24, .0065), (.9, -.205, .15, .0055)): T_ = np.linspace(0, 1, 17); u = A([math.cos(a), math.sin(a), 0]); ribbon(b, A([.010, .002, z]) + np.outer(.0015 + L * .42 * T_ ** 1.5, u) + np.outer(L * T_ - L * .30 * T_ ** 2.4, Z), np.cross(Z, u), w, CELL["grass_river"], seed + int(L * 100), .7)
    return dict(buf=b, joints=seat(q, R, (0, 0, 0), B))
@animal("DragonflyRust", .00080, extra=(("leg", .0032, .019),))
def dragon_rust():
    _, paint, _, o = dragonfly.raw(); s = Sculpt(); s.ball((.0063, 0, .0052), (.0090, .0054, .0068), .003); s.ball((.0174, 0, .0044), (.0031, .0032, .0033), .002); s.chain([(-.001, 0, .0060), (-.0105, .0002, .0068), (-.022, .0022, .0088), (-.033, .0060, .0128), (-.0420, .0108, .0190), (-.0470, .0142, .0246)], [.0036, .0027, .0028, .0029, .0025, .0018], .002, 1.2, n=22); s.both(lambda e: s.bone((-.0474, .0144 + e * .0008, .0252), (-.0494, .0162 + e * .0014, .0286), .0008, .0003, .0008)); s.joint(body=(.005, 0, .005), wing_fore_l=(.0089, .0027, .0111), wing_hind_l=(.0042, .0027, .0109), abdomen=(-.004, 0, .006))
    def pt(P, N, st, cl): c, h_, r = paint(P, N, st, cl); x = P[:, 0]; f = (-(x + .004) / .0046) % 1; ring = sstep(.14, .02, np.minimum(f, 1 - f)) * sstep(-.003, -.006, x); q = c.mean(1)[:, None]; c = lerp(c, q * A([1.55, .56, .30]) + A([.110, .020, .005]), sstep(.004, -.008, x) * .95); c = lerp(c, q * A([1.15, .88, .55]) + A([.05, .035, .01]), sstep(-.004, .006, x) * .85); return c, -.05 * ring + .045 * fbm3(P * 400, 31, 3) * sstep(-.004, .002, x), r
    return s, pt, None, dict(L=4, cells=o["cells"])
def dragon_rust_mesh(seed, stone=True):
    """Rust-red dragonfly on a warm stone: wings pulled forward and down, abdomen bent up and to its left."""
    B = dragon_rust(); q = PBuf(); B.add(q, B.mat, seed, 0.); R = ROOMS()
    for e in (-1, 1):
        wing(q, R, "hind", (.0042, e * .0021, .0109), .0460, [.0025, .0038, .0044, .0045, .0010], [-.0068, -.0138, -.0112, -.0080, -.0024], ((.20, e * .945, -.18), (.975, -e * .20, .04), Z), .00017, 15, 7, .03, seed, WINGS, .0003); wing(q, R, "fore", (.0096, e * .0021, .0111), .0495, [.0019, .0031, .0039, .0043, .0010], [-.0033, -.0079, -.0083, -.0068, -.0021], ((.50, e * .820, -.22), (.850, -e * .50, .06), Z), .00017, 15, 7, .03, seed + 1, WINGS, .0003)
        eye(q, (.0181, e * .0023, .0053), .0027, (.45, e * .80, .35), "dark", seed, 14, .8, 3); [bugleg(q, B, [(x, e * .0032, .0014), (x + dx * .45, e * .0096, .0012), (x + dx, e * .0110, -.0048)], .00040) for x, dx in ((.0124, .0070), (.0082, .0005), (.0042, -.0070))]
    b = PBuf(); t = (0, 0, .0050)
    if stone: C = rg.crag(seed, [((-.010, .002, -.004), (.082, .060, .034), .012), ((.040, .026, -.004), (.044, .038, .026), .012), ((-.052, -.030, -.006), (.036, .034, .024), .010)], [((.004, 0, .0285), .026, .010)], .0036, moss=.10, wet=.05, amp=1.2); top = rg.onto(C); b.merge(C); z = np.mean([top(x, y)[0][2] for x in (-.003, .008, .019) for y in (-.011, .011)]); t = (0, 0, float(z) + .0045)
    b.merge(q.xform(np.eye(3), t)); return dict(buf=b, joints=seat(q, np.eye(3), t, B))

ROWS = [(1925, "Moth_InACrackOfBark", moth_bark_mesh, dict(zm=-.01, lens=150, up=.05, az=-78, fill=1.0, ground=False, close=dict(at=(0, .012, -.012), dist=.15, pitch=12, az=-66), pivot="on the bark under the middle of the moth; the bark faces -Y (Unreal: +Y)", notes="Bark-grey moth pressed into a crack, fore wings laid over each other; it sits on a piece of bark 19 cm wide."), {}),
        (1925, "Moth_WingsFolded_NoBark", moth_bark_mesh, dict(zm=0, lens=200, up=.05, az=-78, fill=1.0, ground=False, close=dict(at=(0, .004, 0), dist=.13, pitch=12, az=-60), pivot="under the body on the wall it sits on; its back faces -Y (Unreal: +Y), head up", notes="The same moth without the bark, for your own trunks and walls."), dict(role="companion", kw=dict(bark=False))),
        (2425, "Moth_RolledRoundAReed", moth_reed_mesh, dict(zm=.01, lens=110, up=.05, az=-38, fill=1.0, ground=False, close=dict(at=(.004, 0, -.004), dist=.13, pitch=14, az=-34), pivot="in the reed stem beside the middle of the moth", notes="Straw-coloured moth with its wings rolled round a reed stem; the stem is 36 cm long."), {}),
        (2425, "Moth_Rolled_NoReed", moth_reed_mesh, dict(zm=0, lens=200, up=.05, az=-38, fill=1.0, ground=False, close=dict(at=(.004, 0, -.004), dist=.12, pitch=14, az=-24), pivot="on the surface of the stem beside the middle of the moth; fits stems of 8 to 9 mm", notes="The same moth without the reed. Its wings close round a stem of 8 to 9 mm."), dict(role="companion", kw=dict(stem=False))),
        (2925, "Moth_TornWing", moth_torn_mesh, dict(zm=.010, lens=200, up=.17, az=-36, fill=1.0, close=dict(at=(0, .004, .012), dist=.15, pitch=42, az=-20), pivot="under the body on the surface it sits on, looking along +X", notes="Moth sitting askew: its left fore wing is torn off at half length and stands up. The flat side is z = 0."), {}),
        (1926, "Butterfly_UnderALeaf", fly_rain_mesh, dict(zm=-.02, lens=140, up=.02, az=-72, fill=1.0, ground=False, close=dict(at=(.004, 0, -.030), dist=.24, pitch=4, az=-64), pivot="where the feet hold the leaf", notes="Butterfly hanging under a big leaf with shut wings."), {}),
        (1926, "Butterfly_WingsShut_NoLeaf", fly_rain_mesh, dict(zm=-.04, lens=170, up=.02, az=-72, fill=1.0, ground=False, pivot="where the feet hold on; it hangs down from there", notes="The same butterfly without the leaf, for ledges, eaves and your own plants."), dict(role="companion", kw=dict(leaf=False))),
        (2426, "Butterfly_DrinkingAtMud", fly_mud_mesh, dict(zm=.030, lens=150, up=.16, az=-44, fill=1.0, close=dict(at=(.012, 0, .024), dist=.16, pitch=20, az=-30), pivot="middle of the mud patch at ground level, looking along +X", notes="Small dark butterfly with its tongue in wet mud, wings half shut; the patch of mud is 18 cm long."), {}),
        (2426, "Butterfly_Drinking_NoMud", fly_mud_mesh, dict(zm=.030, lens=170, up=.16, az=-44, fill=1.0, pivot="under the feet, looking along +X", notes="The same butterfly without the mud."), dict(role="companion", kw=dict(mud=False))),
        (2926, "Butterfly_WornOnSeedHead", fly_old_mesh, dict(zm=-.05, lens=110, up=.10, az=-48, fill=1.0, ground=False, close=dict(at=(0, 0, .012), dist=.26, pitch=34, az=-58), pivot="top of the seed head under the feet; the stalk reaches 25 cm below it", notes="Old butterfly with rubbed scales; its right hind wing has broken off. It sits tilted on a dry seed head."), {}),
        (1927, "Dragonfly_UnderABentLeaf", dragon_leaf_mesh, dict(zm=-.05, lens=100, up=.02, az=-72, fill=1.0, ground=False, close=dict(at=(0, -.004, -.006), dist=.18, pitch=8, az=-60), pivot="in the thorax, 1.5 cm below the bend of the leaf; the back faces -Y (Unreal: +Y), head up", notes="Ochre dragonfly hanging upright under the bend of a reed leaf, span 10 cm."), {}),
        (1927, "Dragonfly_Hanging_NoLeaf", dragon_leaf_mesh, dict(zm=-.01, lens=150, up=.02, az=-72, fill=1.0, ground=False, pivot="in the thorax; the feet hold on 1.5 cm above and 5 mm behind it", notes="The same dragonfly without the leaf."), dict(role="companion", kw=dict(leaf=False))),
        (2427, "DarkWinged_AtTheStream", dragon_night_mesh, dict(zm=-.03, lens=110, up=.05, az=-66, fill=1.0, ground=False, close=dict(at=(-.006, 0, .010), dist=.16, pitch=10, az=-58), pivot="in the thorax, looking along +X", notes="Slender green-blue dragonfly with broad dark wings shut above its back, on a rush stem."), {}),
        (2927, "Dragonfly_TailRaised_OnStone", dragon_rust_mesh, dict(zm=.03, lens=130, up=.12, az=-52, fill=1.0, close=dict(at=(-.006, 0, .046), dist=.19, pitch=24, az=-60), pivot="under the middle of the stone at ground level, looking along +X", notes="Rust-red dragonfly on a stone, wings pulled forward and down, abdomen bent up and to its left."), {}),
        (2927, "Dragonfly_TailRaised_NoStone", dragon_rust_mesh, dict(zm=.012, lens=170, up=.12, az=-52, fill=.7, pivot="under the feet, looking along +X", notes="The same dragonfly without the stone."), dict(role="companion", kw=dict(stone=False)))]
