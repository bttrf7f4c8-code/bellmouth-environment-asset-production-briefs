"""Small single fragments of the carved pieces (V2): ORRA-0941 to 0943, 0949, 0951, 0952, 0955 to 0958.

All signs are abstract drawings made for this project: no text, no meaning, no story content.
"""
import math
import numpy as np
from stonework import *
from stonework import unit, path, ruff, WK, IK2, WD, SGREEN

A = np.array; NONE = lambda P: P[:, 0] * 0 - 9.
RINGS = lambda x, z: np.minimum.reduce([arc2(x, z, (-.120, .055), .165, 35, 325), arc2(x, z, (.120, .055), .165, 215, 505), seg2(x, z, (-.36, -.205), (.36, -.205))])
def tablet(P, W, H, T, lines, rim=.062, sunk=.018, up=.0215, half=.0235):
    """Stone slab with a sunk field and raised lines in it; front at y = -T, back at y = 0, middle at x = z = 0."""
    x, y, z = P.T; body = sbox(P, (0, -T / 2, 0), (W, T / 2, H), .012); body = np.maximum(body, -np.maximum(np.maximum(np.abs(x) - W + rim, np.abs(z) - H + rim), y + T - sunk)); return np.minimum(body, np.maximum(lines(x, z) - half, np.abs(y + T - sunk / 2) - up / 2 - .002))

# ---- 0941 ----
def plaque_piece(seed):
    """Left half of a plaque with one open ring and the end of the level line, propped on a stone; the corner of the other half lies beside it."""
    b = PBuf(); W, H, T = .56, .41, .095; f0 = lambda P: tablet(P, W, H, T, RINGS); cut = lambda P: brk(P, (.07, 0, .02), (.90, .10, .38), .055, 5, seed % 97); f = lambda P: smax(smax(f0(P), cut(P), .006), brk(P, (-.42, -.05, -.36), (-.75, -.2, -.9), .03, 8, 7), .006)
    M = FLAT(.38, .42, .05); V = laid(b, f, (-W, -T - .02, -H), (.34, 0, H), .0090, M, (-.10, .06), .025, seed, rough=.0035, fr=22, moss=.40, grime=.5); far = V[(V @ (M @ Z)).argsort()[-400:]].mean(0); s_ = .15; block(b, (.30, .22, s_), (far[0] - .04, far[1] - .06, s_ / 2 - .03), rot("z", .7), OLD, seed + 1, r=.022, step=.10, amp=.010, chips=.018, moss=.5, grime=.5)
    f2 = lambda P: smax(smax(f0(P), brk(P, (.22, 0, .13), (-.62, .05, -.60), .035, 6, 11), .006), -cut(P), .006); laid(b, f2, (.02, -T - .02, -.12), (W, 0, H), .0090, FLAT(-.95, .10, -.12), (.50, -.12), .02, seed + 2, rough=.0035, fr=22, moss=.35, grime=.5)
    q = PBuf(); rod(q, (0, 0, -.05), (0, 0, .035), .009, IRON, seed, 8, grime=.9); dome_boss(q, (0, 0, .034), Z, .017, seed, IRON); drop(b, q, rot("y", 1.45) @ rot("z", .3), (.30, -.36), .004); fallen(b, seed + 3, [(.34, .16), (.18, -.28), (-.62, -.20), (.68, .10), (-.42, .42)], (.05, .11)); weeds(b, seed + 4, around(seed, 9, .55, .40), (.07, .19), 16)
    return dict(buf=b, hulls=[hullof(V), box_hull(.30, .70, -.30, .08, 0, .10)])

# ---- 0956 ----
def cut_glyphs(P, G, cols, rows, cs, px, pz, T, deep=.0095, half=.0105):
    """Distance of the carved lines; the block of characters is centred on x = 0, z = 0."""
    x, y, z = P.T; L = np.full(len(P), 9.); fr = y < -T + .035
    for r in range(rows):
        for c in range(cols): u, v = (x - (c - (cols - 1) / 2) * px) / cs, (z - ((rows - 1) / 2 - r) * pz) / cs; on = fr & (np.abs(u) < .75) & (np.abs(v) < .75); L[on] = np.minimum(L[on], glyph_dist(G[r * cols + c], u[on], v[on]) * cs)
    rule = np.minimum.reduce([np.abs(z - (rows / 2 - r) * pz) for r in range(rows + 1)]); rule = np.maximum(rule, np.abs(x) - cols * px / 2); return np.maximum(np.minimum(L - half, rule - half * .45), y + T - deep)
def glyph_piece(seed):
    """Corner of an inscription slab, 0.62 m, leaning on a stone with nine characters still to be read, and two chips."""
    b = PBuf(); T = .15; G = glyph_strokes(seed, 20); W, H = .46, .40
    def f0(P): return np.maximum(sbox(P, (0, -T / 2, 0), (W, T / 2, H), .014), -cut_glyphs(P, G, 5, 4, .138, .160, .170, T))
    cut = lambda P: smax(brk(P, (.13, 0, .06), (.80, .05, .62), .05, 5, 3), brk(P, (-.08, 0, -.29), (-.30, .1, -.95), .035, 6, 5), .01); M = rot("z", -.30) @ rot("x", .40) @ rot("y", .10); V = laid(b, lambda P: smax(f0(P), cut(P), .006), (-W, -T, -H), (W, 0, H), .0090, M, (0, .02), .045, seed, rough=.004, fr=16, moss=.40, grime=.5)
    bk = V[V[:, 2] > V[:, 2].max() * .55]; block(b, (.44, .30, .34), (bk[:, 0].mean() + .03, bk[:, 1].max() + .12, .13), rot("z", -.5) @ rot("x", .08), OLD, seed + 1, r=.024, step=.10, amp=.010, chips=.018, moss=.5, grime=.5)
    f2 = lambda P: smax(smax(f0(P), -cut(P), .006), sbox(P, (.30, -.07, .22), (.13, .09, .12), .02), .006); laid(b, f2, (.12, -T, .06), (.46, 0, .38), .0090, FLAT(1.1, .16, .10), (.42, -.34), .015, seed + 2, rough=.004, fr=16, moss=.3); fallen(b, seed + 3, [(-.38, -.30), (.10, -.36), (.60, -.05), (-.48, .10)], (.05, .11)); weeds(b, seed + 4, around(seed, 10, .52, .42), (.08, .22), 16)
    return dict(buf=b, hulls=[hullof(V), box_hull(bk[:, 0].mean() - .18, bk[:, 0].mean() + .24, bk[:, 1].max() - .02, bk[:, 1].max() + .26, 0, .30)])

# ---- 0942 ----
def mosaic_stump(seed):
    """Stump of a wall that still carries the lower right corner of a sky picture: the low sun over the sea."""
    b = PBuf(); T = .44; top = ruff(lambda x: np.interp(x, [0, .35, .8, 1.25, 1.7], [.62, 1.12, 1.18, .82, .40]), seed, .08); ruinwall(b, (-.85, T / 2), (.85, T / 2), T, top, seed, hs=(.17, .24), ls=(.26, .52), step=.16); out = [(-.62, .25), (.55, .25), (.60, .62), (.12, 1.02), (-.42, .98), (-.64, .70)]; wob = lambda x, z, k: .035 * fbm3(np.stack([x * 5, z * 5, 0 * x + k], 1), seed % 61, 3)
    bed = lambda P: np.maximum(poly_sd(P[:, 0], P[:, 2], out) - .015 + wob(P[:, 0], P[:, 2], 1.), np.abs(P[:, 1] + .004) - .030 - .006 * noise3(P * 7, 3)); carve(b, bed, (-.72, -.05, .18), (.70, .03, 1.08), .0165, GRIT, seed + 1, rough=.004, fr=20, moss=.18, grime=.35)
    ox, oz = -.62, .25; keep = lambda x, z: (poly_sd(x + ox, z + oz, out) + wob(x + ox, z + oz, 4.) < -.045) & (fbm3(np.stack([x * 7, z * 7, 0 * x], 1), 91, 2) < .42); picture(b, MW, MH, .016, keep, lambda x, z: .002 * noise3(np.stack([x * 4, z * 4, 0 * x], 1), 5), .0375, MOSAIC, seed, x0=ox, z0=oz - .02)
    g = np.random.default_rng(seed); n = 60; S = [(.014, .014, .008)] * n; P_ = np.stack([g.uniform(-.7, .75, n), -.05 - .42 * g.random(n) ** 1.6, 0 * g.random(n) + .003], 1); [lobox(b, S[i::4], P_[i::4], A([rot("z", a) @ rot("x", c) for a, c in zip(g.uniform(0, 6.28, n), g.normal(0, .25, n))])[i::4], m, key_seed(seed, i), .001, .3) for i, m in enumerate((TERRA, GRIT, STOVE, TERRA))]
    fallen(b, seed + 2, [(-1.02, -.05), (.98, .10), (.62, -.40), (-.70, -.42), (1.05, .55), (.30, .82), (-.50, .75)], (.10, .24)); weeds(b, seed + 3, [(x, -.03 - .1 * g.random(), 0) for x in np.linspace(-.85, .9, 8)] + [(x, T + .06, 0) for x in np.linspace(-.8, .8, 5)], (.08, .24), 16)
    return dict(buf=b, hulls=[box_hull(-.85, -.45, 0, T, 0, .75), box_hull(-.45, .20, -.03, T, 0, 1.12), box_hull(.20, .50, 0, T, 0, .85), box_hull(.50, .85, 0, T, 0, .48)])

# ---- 0943 ----
def pillar_shaft(P, h0=.285, k=.022): x, y, z = P.T; h = h0 - k * z; return np.maximum(np.maximum(np.abs(x), np.abs(y)) - h, (np.abs(x) + np.abs(y) - h * 1.72) * .7071)
def pillar_top(P, H, h0=.285, k=.022, ring=True):
    """Upper end of a meridian pillar: band, neck, cap plate and low pyramid; a groove for the brass strip runs up two faces."""
    x, y, z = P.T; h = h0 - k * H; d = np.maximum(pillar_shaft(P, h0, k), z - H); bnd = np.maximum(pillar_shaft(P * A([.93, .93, 1]), h0, k), np.abs(z - (H - .30)) - .035); cap = sbox(P, (0, 0, H + .045), (h + .055, h + .055, .055), .018); pyr = np.maximum(np.maximum((np.maximum(np.abs(x), np.abs(y)) * .55 + (z - H - .24)) * .876, H + .06 - z), np.maximum(np.abs(x), np.abs(y)) - h - .036); d = np.minimum(np.minimum(d, bnd), np.minimum(cap, pyr)); return np.maximum(d, -np.maximum(np.maximum(np.abs(x) - .017, h0 - k * z - .013 - np.abs(y)), z - H - .01))
def pillar_head(seed):
    """Head of a meridian pillar in the grass, sunk by a third, with a torn brass strip."""
    b = PBuf(); H = 1.0; f = lambda P: smax(pillar_top(P, H, .262, .012), -brk(P, (0, 0, .22), (.42, .25, .87), .10, 3.4, 5), .012); M = rot("z", .42) @ rot("x", .16) @ rot("y", math.radians(80)); V = laid(b, f, (-.34, -.34, .02), (.34, .34, 1.26), .0165, M, (0, 0), .19, seed, rough=.007, fr=9, moss=.60, grime=.5)
    c = M @ A([0, -.262, .62]); e = M @ Z; o = verts(b).mean(0) * A([1, 1, 0]); P0 = A([.02, .30, .19]); tube(b, path(seed, [P0 - e * .28, P0 - e * .12 + Z * .012, P0 + e * .05 + Z * .05, P0 + e * .16 + Z * .15, P0 + e * .20 + Z * .27], .002, 18), .0075, BRASS, 6, seed + 1, grime=.7); lathe(b, [(.150, -.013), (.180, -.013), (.180, .013), (.150, .013)], (.62, -.46, .055), unit(A([.20, .18, 1.])), 44, BRASS, seed + 2, grime=.7)
    fallen(b, seed + 3, [(-.72, .12), (-.60, -.30), (.48, .42), (-.30, .50), (.86, -.12)], (.08, .20)); weeds(b, seed + 4, around(seed, 14, .66, .42), (.12, .32), 20); return dict(buf=b, hulls=[hullof(V)])

# ---- 0952 ----
def ground_mark(seed):
    """Survey mark set flush in the ground: a square stone with a bronze disc, its corner broken, and the stump of a witness post."""
    b = PBuf(); f = lambda P: smax(smax(sbox(P, (0, 0, -.06), (.21, .21, .135), .022), brk(P, (.13, -.13, .02), (.60, -.62, .35), .03, 7, 3), .01), -np.maximum(np.hypot(P[:, 0], P[:, 1]) - .080, .062 - P[:, 2]), .004); carve(b, f, (-.23, -.23, -.12), (.23, .23, .10), .0085, seed=seed, rough=.005, fr=14, moss=.45, M=rot("z", .2) @ rot("x", .03)); lathe(b, [(0, .055), (.0785, .055), (.0785, .066), (.072, .070), (.058, .066), (.056, .068), (0, .068)], n=44, mat=BRASS, seed=seed, closed=False, grime=.65)
    for i in range(16): a = i * math.pi / 8; d = A([math.cos(a), math.sin(a), 0]); beam(b, d * (.042 if i % 4 == 0 else .049) + Z * .0685, d * .0555 + Z * .0685, .0022, .0030, IRON, key_seed(seed, i), up=Z, step=.02, r=.0005, amp=0.)
    dome_boss(b, (0, 0, .0675), Z, .0065, seed, BRASS); [beam(b, A(p) + Z * .0685, A(q) + Z * .0685, .0024, .0034, IRON, seed, up=Z, step=.02, r=.0005, amp=0.) for p, q in (((-.036, 0, 0), (.036, 0, 0)), ((.036, 0, 0), (.024, .010, 0)), ((.036, 0, 0), (.024, -.010, 0)))]
    g = lambda P: smax(np.maximum(np.maximum(np.abs(P[:, 0]), np.abs(P[:, 1])) - .062, -P[:, 2] - .06), brk(P, (0, 0, .27), (.35, -.30, .85), .04, 7, 9), .008); carve(b, g, (-.07, -.07, -.06), (.07, .07, .40), .0095, seed=seed + 1, rough=.005, fr=14, moss=.5, M=rot("y", .16) @ rot("z", .4), t=(-.46, .20, 0)); q = PBuf(); g2 = lambda P: smax(np.maximum(np.maximum(np.abs(P[:, 0]), np.abs(P[:, 1])) - .062 + .02 * sstep(.52, .60, P[:, 2]), P[:, 2] - .60), -brk(P, (0, 0, .27), (.35, -.30, .85), .04, 7, 9), .008); laid(b, g2, (-.07, -.07, .15), (.07, .07, .61), .0095, rot("z", 2.2) @ rot("y", 1.52), (-.50, -.16), .02, seed + 2, rough=.005, fr=14, moss=.5)
    fallen(b, seed + 3, [(.30, -.14), (.27, .16), (-.12, .32), (-.26, -.20)], (.05, .11)); weeds(b, seed + 4, around(seed, 8, .30, .28) + [(-.56, .27, 0), (-.40, .10, 0), (-.30, -.22, 0)], (.07, .20), 16); return dict(buf=b, hulls=[box_hull(-.22, .22, -.22, .22, 0, .07), box_hull(-.54, -.38, .12, .28, 0, .28)])

# ---- 0951 ----
def hooded_head():
    """Head in a hood, face +X, middle of the skull at the origin, 0.42 m from chin fold to crown; the face of nobody in particular."""
    s = Sculpt(); s.ball((-.035, 0, .015), (.165, .152, .205), .02); s.bone((-.030, 0, -.12), (-.045, 0, -.34), .118, .172, .05, .92, X); s.bone((.020, 0, -.16), (.035, 0, -.32), .085, .125, .04)
    s.ball((.150, 0, -.004), (.150, .100, .150), .022, neg=True)                                                                                                # opening of the hood
    s.ball((.005, 0, .012), (.092, .076, .112), .010); s.bone((.026, 0, -.045), (.044, 0, -.082), .060, .040, .040); s.bone((.010, 0, -.08), (-.02, 0, -.20), .052, .060, .02); s.ball((.066, 0, -.054), (.028, .036, .030), .030)          # skull, jaw, neck, mouth
    s.ball((.071, 0, -.096), (.020, .026, .017), .030); s.bone((.089, 0, .032), (.115, 0, -.018), .0070, .0115, .016)                                               # chin, nose
    for e in (-1, 1):
        s.ball((.102, e * .034, .013), (.024, .024, .017), .018, neg=True); s.bone((.087, e * .012, .037), (.068, e * .054, .035), .0080, .0065, .018); s.ball((.071, e * .034, .012), (.020, .021, .0135), .008); s.ball((.104, e * .0105, -.021), (.010, .0080, .0070), .009); s.ball((.052, e * .045, -.022), (.026, .022, .024), .034)      # sockets, brows, closed lids, nostrils, cheeks
        s.bone((.0945, 0, -.0500), (.081, e * .023, -.0535), .0055, .0030, .007); s.bone((.0925, 0, -.0640), (.082, e * .018, -.0615), .0062, .0035, .007)
    s.bone((.100, -.021, -.0570), (.100, .021, -.0570), .0028, .0028, .003, neg=True); return s
def statue_head(seed):
    """Hooded head of a figure on its side in the grass, broken at the neck; a hand with a piece of the disc lies in front of it."""
    b = PBuf(); s = figure(); body = lambda P: s.at(P, .3) - cloth_folds(P); hs = hooded_head(); sc = 1.42; fold = lambda P: .0045 * sstep(-.07, -.18, P[:, 2]) * np.sin(np.arctan2(P[:, 1], P[:, 0]) * 11 + 9 * P[:, 2])
    f = lambda P: smax(sc * (hs.at(P / sc, .3) - fold(P / sc)), -brk(P, (0, 0, -.33), (.22, -.10, .97), .06, 6, 21), .010); fd = unit(A([.16, -.93, .33])); hd = unit(A([.93, .16, .16]) - fd * (A([.93, .16, .16]) @ fd)); M = np.stack([fd, np.cross(hd, fd), hd], 1)
    V = laid(b, f, (-.33, -.27, -.50), (.26, .27, .36), .0088, M, (-.12, .06), .035, seed, rough=.0022, fr=16, moss=.45, grime=.5)          # cheek on the ground, face to the front
    disc = lambda P: smax(scyl(P, (.262, 0, 1.030), .155, .036, .010, 0), -scyl(P, (.300, 0, 1.030), .110, .012, .004, 0), .004); g = lambda P: smax(np.minimum(body(P), disc(P)), smax(brk(P, (.17, 0, .9), (-1, .1, .12), .02, 9, 4), brk(P, (.2, .02, 1.06), (.05, .55, .83), .03, 8, 6), .006), .006); V2 = laid(b, g, (.10, -.17, .82), (.32, .17, 1.20), .0080, rot("z", -.5) @ rot("y", math.radians(-78)) @ rot("x", .1), (.34, -.24), .02, seed + 1, rough=.0035, fr=18, moss=.35)
    fallen(b, seed + 2, [(.42, .16), (-.45, -.10), (.02, -.36), (-.28, .36)], (.05, .12)); weeds(b, seed + 3, around(seed, 12, .46, .36), (.08, .24), 18); return dict(buf=b, hulls=[hullof(V), hullof(V2)])

# ---- 0949 ----
def casing(q, seed, L=1.0, R=.272, dent=.045, rings=3):
    """Housing of a sky instrument along z = 0 .. L: copper tube, brass rings, iron stops inside; the open end is at L."""
    k = R / .272; s0 = .62 * L; lathe(q, [(R - .010, -.02), (R + .028, -.02), (R + .028, .050), (R + .020, .056), (R + .020, s0 - .02), (R + .028, s0 - .014), (R + .028, s0 + .030), (R, s0 + .040), (R, L), (R + .010, L + .006), (R + .010, L + .030), (R - .016, L + .030), (R - .016, s0 + .030), (R + .004, s0 + .020), (R + .004, .040), (R - .010, .030)], n=56, mat=COPPER, seed=seed, grime=.6, rfn=lambda t, r: r * (1 - dent * np.exp(-((t - 1.2) / .30) ** 2)))
    lathe(q, [(0, .030), (R + .007, .030), (R + .007, .045), (0, .045)], n=40, mat=IRON, seed=seed + 2, closed=False, grime=.9); [lathe(q, [(R + .0205, z), (R + .034, z), (R + .034, z + .022), (R + .0205, z + .022)], n=56, mat=BRASS, seed=key_seed(seed, z), grime=.6, rfn=lambda t, r: r * (1 - dent * np.exp(-((t - 1.2) / .30) ** 2))) for z in np.linspace(.14, s0 - .08, rings)]; [lathe(q, [(R - .017, z), (R - .0005, z), (R - .0005, z + .010), (R - .017, z + .010)], n=48, mat=IRON, seed=seed, grime=.8) for z in (s0 + .10 * k, s0 + .26 * k)]
    for i in range(3): a = 2.35 + i * 2.09; [rod(q, ((R - .047) * math.cos(a + d), (R - .047) * math.sin(a + d), .050), ((R - .047) * math.cos(a + d), (R - .047) * math.sin(a + d), s0 + .02), .006, BRASS, seed, 8, grime=.7) for d in (0, .16)]
    return q
def instrument_tube(seed):
    """Housing without its fork: it lies dented in the grass, the hatch beside it, one trunnion torn off."""
    b = PBuf(); q = casing(PBuf(), seed, .98, dent=.11); lathe(q, [(0, 0), (.066, 0), (.066, .018), (.040, .030), (.026, .055), (0, .056)], (0, .286, .42), Y, 28, BRASS, seed + 1, closed=False, grime=.6); lathe(q, [(0, -.004), (.075, -.004), (.075, .008), (.050, .012), (0, .012)], (0, -.288, .42), -Y, 24, IRON, seed + 2, closed=False, grime=.9); M = rot("z", -.55) @ rot("x", .10) @ rot("y", math.radians(86)) @ rot("z", 1.9); V = drop(b, q, M, (0, .05), .07)
    lid = PBuf(); lathe(lid, [(0, -.006), (.262, -.006), (.268, 0), (.262, .010), (.10, .022), (0, .024)], n=40, mat=COPPER, seed=seed + 5, closed=False, grime=.7); rod(lid, (-.09, -.285, .002), (.09, -.285, .002), .010, IRON, seed, 10); [rod(lid, (e * .05, -.29, .002), (e * .05, -.215, .002), .0085, IRON, seed, 8) for e in (-1, 1)]; drop(b, lid, rot("z", .8) @ rot("x", .22), (.78, -.40), .012); sg = PBuf(); P = [A([math.cos(a) * .405, math.sin(a) * .405, 0]) for a in np.radians(np.linspace(-150, -40, 22))]; sweep(sg, P, np.repeat(Z[None], 22, 0), nrm(A(P)), .016, .034, BRASS, seed + 6, 8, 6., .6); [rod(sg, A(P[0]) * .25, A(P[0]) * .98, .008, IRON, seed, 8), rod(sg, A(P[-1]) * .62, A(P[-1]) * .98, .008, IRON, seed, 8)]; drop(b, sg, rot("x", .06) @ rot("z", 2.4), (-.52, -.50), .005)
    weather(b, .30, .30, .30, seed); fallen(b, seed + 7, [(.20, -.52), (-.72, .26), (.66, .40)], (.07, .15)); weeds(b, seed + 8, around(seed, 14, .72, .46), (.10, .30), 18); return dict(buf=b, hulls=[hullof(V)])

# ---- 0955 ----
def small_door(seed):
    """Narrow sealed door with a round head, a single bronze leaf, one iron bar and a chain with a lead seal. Scenery: it does not open."""
    b = PBuf(); W, zs, T = .50, 1.42, .40; K = dict(r=.018, step=.08, amp=.007, chips=.016, grime=.5); z = 0.; i = 0
    while z < zs - .01:
        h = min((.44, .36, .40, .30)[i % 4], zs - z); h = zs - z if zs - z - h < .15 else h
        for s in (-1, 1): w = (.34, .46)[(i + (s > 0)) % 2]; block(b, (w - .008, T, h - .008), (s * (W + w / 2), -T / 2, z + h / 2), mat=OLD, seed=key_seed(seed, s, i), moss=.4 * (z < .7) + .08, **K)
        z += h; i += 1
    archring(b, (0, -T / 2, zs), W, .34, T, seed + 1, n=7, moss=.3); ledge(b, (-1.0, -.28, .08), (1.0, -.28, .08), .60, .16, seed + 2, .6, .9, OLD, moss=.45, r=.018, amp=.007); yb = -.17; z0 = .085
    slice_arch(b, W - .008, zs, z0, -W + .008, W - .008, yb, .06, IRON, seed + 3, grime=.9); xs = (-W + .055, -.012, .012, W - .055)
    for s in (-1, 1):
        for zc, hh in ((.40, .52), (1.02, .60)): x0, x1 = (xs[0], xs[1]) if s < 0 else (xs[2], xs[3]); block(b, (x1 - x0, .020, hh), ((x0 + x1) / 2, yb - .009, zc), mat=COPPER, seed=key_seed(seed, "pn", s, zc), r=.009, step=.07, amp=.0015, grime=.5); block(b, (x1 - x0 - .11, .018, hh - .12), ((x0 + x1) / 2, yb - .024, zc), mat=COPPER, seed=key_seed(seed, "pm", s, zc), r=.009, step=.07, amp=.0015, grime=.4); [dome_boss(b, (x, yb - .018, zc + dz), (0, -1, 0), .0105, key_seed(seed, x, dz), BRASS) for x in (x0 + .025, x1 - .025) for dz in (-hh / 2 + .03, hh / 2 - .03)]
        q = PBuf(); xx = np.linspace(xs[0] if s < 0 else xs[2], xs[1] if s < 0 else xs[3], 7); tp = zs + np.sqrt(np.clip((W - .055) ** 2 - xx ** 2, .0, None)); lo = 1.36; prism(q, [(xx[0], lo), (xx[-1], lo)] + [(x, max(t_, lo + .012)) for x, t_ in zip(xx[::-1], tp[::-1])], (A([0, yb - .019, 0]), XZY), .020, COPPER, key_seed(seed, "tp", s), grime=.5); b.merge(q)
    lathe(b, [(0, 0), (.080, 0), (.086, .006), (.074, .014), (.044, .010), (.026, .022), (0, .025)], (0, yb - .020, 1.62), -Y, 36, BRASS, seed + 4, closed=False, grime=.6); [beam(b, (-W + .012, yb - .024, zz), (-W + .30, yb - .040, zz), .016, .055, IRON, key_seed(seed, "hg", zz), up=Y, r=.004, step=.05, amp=.001, grime=.8) for zz in (.72, 1.36)]
    beam(b, (-W - .20, -T - .030, .72), (W + .22, -T - .030, .76), .030, .10, IRON, seed + 5, up=Y, r=.004, step=.07, amp=.0015, grime=.8); [(beam(b, (s * (W + .13), -T + .01, .74 + s * .008), (s * (W + .13), -T - .055, .74 + s * .008), .055, .16, IRON, key_seed(seed, "cl", s), r=.004, step=.05, amp=.001, grime=.8), bolt(b, (s * (W + .13), -T - .056, .74 + s * .008), -Y, .017, key_seed(seed, "bb", s))) for s in (-1, 1)]
    c = A([.02, -T - .050, .72]); P = [c + A([-.30, .0, .02]), c + A([-.18, -.012, -.12]), c + A([.0, -.014, -.20]), c + A([.17, -.012, -.12]), c + A([.29, .0, .03])]; chain(b, path(seed + 6, P, .0, 26), .007, seed); lathe(b, [(0, 0), (.046, 0), (.052, .006), (.050, .014), (.036, .017), (.032, .012), (0, .012)], c + A([0, -.014, -.25]), -Y, 26, GRIT, seed + 7, closed=False, grime=.5, rfn=lambda t, r: r * (1 + .05 * np.sin(3 * t) + .03 * np.sin(7 * t))); rod(b, c + A([0, -.014, -.245]), c + A([0, -.014, -.19]), .004, IRON, seed, 6)
    zf = heap(b, seed + 8, (.52, -.66), .62, .42, .34, 26, (.10, .24), moss=.4); fallen(b, seed + 9, [(-.72, -.72), (-.30, -.86), (1.22, -.50)], (.10, .20)); sprout(b, seed + 10, (-.78, -T - .02, .05), (0, -1, 0), 1.5, 80, wid=(.16, .25)); weeds(b, seed + 11, [(-.98, -.62, 0), (-.55, -.64, 0), (.05, -.66, 0), (1.02, -.46, 0), (.90, -.86, .02), (.35, -.95, .02)], (.10, .28), 18)
    return dict(buf=b, hulls=[box_hull(-W - .46, -W, -T, 0, 0, zs), box_hull(W, W + .46, -T, 0, 0, zs), box_hull(-W, W, -T, 0, zs + .30, zs + .84), box_hull(-W, W, -.24, -.06, 0, zs + .5), box_hull(-W - .34, -W, -T, 0, zs, zs + .55), box_hull(W, W + .34, -T, 0, zs, zs + .55), box_hull(-1, 1, -.58, .02, 0, .08), disc_hull(.40, 0, .24, 8, (.52, -.66))])

# ---- 0957 ----
BOWL = [(.050, .0), (.070, .010), (.110, .034), (.142, .066), (.160, .104), (.168, .132), (.172, .150), (.180, .160)]
def with_jar(prof, fn, *a, **k):
    """Runs a potsherd function of the first set with another profile."""
    old = orra_ruins.JAR; orra_ruins.JAR = prof
    try: return fn(*a, **k)
    finally: orra_ruins.JAR = old
def few_sherds(seed):
    """Half a painted bowl on its side with four sherds that fit it."""
    b = PBuf(); g = np.random.default_rng(seed); u = np.linspace(.04, .58, 33); a0, a1 = .02, .99; e = .5 + .5 * np.interp(np.arange(33), np.arange(0, 36, 2.6), g.uniform(-1, 1, 14)); q = PBuf(); lw = .004 + 0 * u; hi = np.where((u > .20) & (u < .33), .84 + .10 * e, .996); with_jar(BOWL, shell, q, np.stack([np.repeat(u[:, None], 19, 1) + .016 * np.interp(np.linspace(0, 1, 19), np.linspace(0, 1, 8), g.uniform(-1, 1, 8))[None] * np.where(np.abs(u - .31) > .20, 1, 0)[:, None], lw[:, None] + (hi - lw)[:, None] * np.linspace(0, 1, 19)[None]], -1), .0075, seed)
    J_ = with_jar(BOWL, jar_at, np.linspace(.05, .57, 25), np.full(25, .004))[0][:, :2]; J_ = J_ * .060 / np.linalg.norm(J_, axis=1)[:, None]; e0, e1 = J_[-1], J_[0]; n_ = -unit(J_.mean(0)); br = [e0 + (e1 - e0) * k + n_ * d for k, d in ((.14, .006), (.27, .002), (.42, .012), (.58, .007), (.71, .014), (.87, .004))]
    prism(q, [tuple(v) for v in J_] + [tuple(v) for v in br], (A([0, 0, .008]), np.eye(3)), .012, TERRA, seed, grime=.5); V = drop(b, q, rot("z", 2.7) @ rot("x", -.98) @ rot("z", 1.0), (-.03, .03), .012)
    for i, (x, y, uu, vv, du, dv, tl) in enumerate(((.24, -.06, .70, .74, .060, .17, .10), (.17, -.22, .82, .60, .055, .16, -.08), (-.21, -.17, .93, .70, .045, .15, .10), (.02, -.27, .64, .50, .032, .10, .06))): s_ = with_jar(BOWL, shard, key_seed(seed, i), uu, vv, du, dv, 5 + i % 3, .0075); drop(b, s_, rot("z", g.uniform(0, 6.28)) @ rot("x", tl) @ rot("y", g.normal(0, .06)), (x, y), .002)
    [blob(b, (*p, .003), (r, r * .8, r * .55), TERRA, key_seed(seed, "c", p), 3) for p, r in (((.12, -.13), .010), ((-.13, -.27), .008), ((.30, -.17), .007), ((-.28, -.06), .009), ((.10, .22), .008))]; return dict(buf=b, hulls=[hullof(V)])

# ---- 0958 ----
def cheek(b, seed, x, y0, y1, zc, T=.165, broken=None, h=.0165, run=0., cap=True):
    """Cheek wall of a stair between y0 (bottom end) and y1 with top line zc(y), a carved band of two waves on both sides and cap stones."""
    end = (lambda P: brk(P, *broken)) if broken else NONE; f = lambda P: smax(np.maximum(np.maximum(np.abs(P[:, 0]) - T, np.maximum(y0 - P[:, 1], P[:, 1] - y1)), np.maximum(-P[:, 2] - .05, (P[:, 2] - zc(P[:, 1]) + .05) * .92)), end(P), .02)
    def bandf(P): u = (P[:, 1] - run) * .922; w = P[:, 2] - zc(P[:, 1]) + .235; wv = np.minimum(np.abs(w - .038 * np.sin(u * 15.)), np.abs(w + .038 * np.sin(u * 15.))) - .0165; d = np.minimum(wv, np.minimum(np.abs(w - .088), np.abs(w + .088)) - .009); return np.maximum(np.maximum(d, np.abs(np.abs(P[:, 0]) - T) - .011), np.maximum(np.maximum(y0 + .06 - P[:, 1], P[:, 1] - y1 + .06), .02 - P[:, 2]))
    carve(b, lambda P: np.minimum(f(P), np.maximum(bandf(P), end(P))), (-T - .015, y0 - .02, -.05), (T + .015, y1, zc(A([y1]))[0] + .02 if zc(A([y1]))[0] > zc(A([y0]))[0] else zc(A([y0]))[0] + .02), h, seed=seed, rough=.006, fr=10, moss=.4, t=(x, 0, 0))
def stair_piece(seed):
    """Foot of a memorial stair: three worn steps on one side of a carved cheek wall with its ball; the rest has broken away."""
    b = PBuf(); n, ri, tr = 3, .16, .38; W = .95; K = dict(r=.020, amp=.007, moss=.35); g = np.random.default_rng(seed); zc = lambda y: np.clip(.46 + (y + n * tr) * ri / tr, .46, 9.); X0 = (-.92, -.62, -.36)
    for i in range(n): y = -n * tr + (i + .5) * tr; q = PBuf(); ledge(q, (X0[i], y + .02, ri * (i + 1)), (W - .02, y + .02, ri * (i + 1)), tr + .05, ri + .03, key_seed(seed, i), .50, .85, OLD, step=.07, **K); zt = ri * (i + 1); q.deform(lambda V, y=y, zt=zt: V - np.outer(np.exp(-((V[:, 0] - .02) / .42) ** 2) * sstep(zt - .10, zt - .01, V[:, 2]) * (.030 * sstep(y + tr * .5, y - tr * .5, V[:, 1]) + .008), Z)); b.merge(q)
    prism(b, [(-n * tr + .10, 0), (.0, 0), (.0, n * ri - .06), (-tr, n * ri - .06)], (A([W - .02, 0, 0]), YZX), W + .30, GRIT, seed); ruinwall(b, (-.42, .17), (W + .32, .17), .34, ruff(lambda x: np.interp(x, [0, .5, 1.7], [.24, .44, .47]), seed, .04), seed + 1, leaf=1, hs=(.15, .20), ls=(.26, .5), step=.2, moss=.4)
    x = W + .18; y0 = -n * tr - .28; cheek(b, seed + 2, x, y0, .34, zc, broken=((0, .20, .62), (.1, .80, .62), .10, 3.4, 11), run=-n * tr)
    for i, (ya, yb_) in enumerate(((-n * tr - .27, -n * tr + .02), (-n * tr + .02, -n * tr + .55), (-n * tr + .55, -.10))): p0, p1 = A([x, ya + .006, zc(ya) - .010]), A([x, yb_ - .006, zc(yb_) - .010]); d = unit(p1 - p0); M = np.stack([d, unit(np.cross(Z, d)), np.cross(d, unit(np.cross(Z, d)))], 1); block(b, (np.linalg.norm(p1 - p0), .42, .10), (p0 + p1) / 2, M, OLD, key_seed(seed, "cap", i), r=.020, step=.08, amp=.007, chips=.016, moss=.45)
    lathe(b, [(0, 0), (.135, 0), (.150, .02), (.150, .05), (.105, .08), (.155, .20), (.175, .28), (.155, .36), (.090, .42), (0, .435)], (x, -n * tr - .13, zc(-n * tr) - .042), n=32, mat=OLD, seed=seed + 5, closed=False, grime=.5, moss=.3)
    fallen(b, seed + 6, [(-1.10, -.98), (-1.02, -.45), (-.78, -.18), (-1.30, -.62), (-.70, .20), (-.35, -1.42), (1.45, .30)], (.14, .32)); weeds(b, seed + 7, [(-.55, -.62, .15), (-.20, -.30, .30), (.80, -.76, .18), (W + .42, -.95, 0), (W + .44, -.35, 0), (-.95, -1.24, 0), (-1.15, -.2, 0), (.35, -1.22, 0), (.1, .42, 0)], (.10, .28), 18)
    H = [box_hull(X0[i], W, -n * tr + i * tr, .02, max(i * ri - .02, 0), (i + 1) * ri) for i in range(n)] + [[(x_, y, z) for x_ in (W, W + .39) for y, z in ((y0, 0), (y0, .52), (.10, 0), (.10, float(zc(-.05)) + .02))], box_hull(-.42, W + .32, .0, .34, 0, .42)]; return dict(buf=b, hulls=H)
