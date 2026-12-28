"""Fresh ground cover of the concept pictures: short turf, green flower meadow, flower verge along paths and channels."""
from under_base import *
CREAM, PURP = "petal_cream", "petal_purple"
def fernbush(b, p, seed, n=7, L=.5, m=11, face=None):
    """Fern with feathered fronds. face = direction it leans to on a wall (None = all round)."""
    g = np.random.default_rng(seed); f = g.random()
    for k in range(n): a = (k * 2 * np.pi / n + g.normal(0, .22)) if face is None else face + (k - (n - 1) / 2) * 2.5 / n + g.normal(0, .12); l = L * g.uniform(.72, 1.12); frond(b, A(p) + unit(a) * .012, a, g.uniform(.30, .75), g.uniform(.75, 1.25), l, l * .30, key_seed(seed, k), m, phase=f, r=.0040 * (L / .5) ** .7)
    crozier(b, g.uniform(0, 6.28), L * .34, key_seed(seed, "c"), .030 * L / .5, A(p), .004) if L > .4 and face is None else None
def turf(seed, daisies):
    """Tufts of 9 blades each, close together: a dense short sward."""
    b = FBuf(); g = np.random.default_rng(seed); R = 1.5; m = 1500; c, ca = disc(seed + 1, m, R, .52); n = 9 * m; a = np.tile(np.arange(9) * 2.4, m) + np.repeat(ca * 3, 9); p = np.repeat(c, 9, 0) + np.stack([np.cos(a), np.sin(a), 0 * a], 1) * (.004 + .030 * g.random(n))[:, None]; lump = np.repeat(.60 + .85 * np.clip(noise3(c * 1.7 + 3, seed % 97) + .35, 0, 1), 9); e = 1 - .50 * (np.hypot(p[:, 0], p[:, 1]) / R) ** 4
    blades(b, p - UP * .012, a + g.normal(0, .4, n), g.uniform(.10, .85, n), g.uniform(.2, 1.3, n), g.uniform(.050, .120, n) * lump * e, g.uniform(.0060, .0105, n), np.repeat(g.choice([CELL["grass_river"], CELL["grass_coast"], CELL["creeper"], CELL["grass_dry"]], m, p=[.66, .19, .12, .03]), 9), seed + 2, 2)
    m = 900; q, a = disc(seed + 3, m, R * .97, .5); keep = noise3(q * 1.1 + 9, seed % 89) > -.05; q, a = q[keep], a[keep]; m = len(q); h = g.uniform(.030, .075, m)                                                     # clover
    for k in range(3): t = 2.094 * k; d = np.stack([np.cos(a * 5 + t), np.sin(a * 5 + t), np.full(m, .22)], 1); leaves(b, q + UP * h[:, None] + d * .002, nrm(d), UP, g.uniform(.018, .030, m), g.uniform(.017, .028, m), CELL["creeper"], LEAF8, .12, UP, .5, .2, .3, 0., g.random(m))
    q, _ = disc(seed + 5, daisies * 6, R * .92, .5); q = q[noise3(q * .9 + 5, seed % 83) > .02][:daisies]
    for k, c_0 in enumerate(q): T, D, F_ = stalks(b, key_seed(seed, "d", k), 1, .01, (.10, .165), r=.0013, at=c_0, m=4); [flower(b, c_[-1], nrm(d + UP * 1.2), .0185, 11, CREAM, key_seed(seed, "f", k), .36, LEAF4, .12, f, .42) for c_, d, f in zip(T, D, F_)]
    return res(b, pivot="centre of the patch at ground level", view=V_(az=-66, eye=1.1, fill=.92), close=dict(at=(.2, -.2, .05), dist=.8, pitch=24), notes="Short grazed turf, a round patch 3.0 m across and 5 to 15 cm high: %d grass blades in tufts, clover%s. Set patches 1.9 to 2.3 m apart on a grass material, turned at random; they get lower towards the edge, so the joints do not show. No ground included, no collision." % (n, ", %d small white flowers" % len(q) if daisies > 5 else ""))
def turf_a(seed): return turf(79101, 0)
def turf_b(seed): return turf(79201, 46)
def umbel_plant(b, q, H, seed, g, heads=3):
    """Feathery leaves below, branched stem with white umbels above."""
    f = g.random(); az = g.uniform(0, 6.283); c = arc(q, az, .06, .14, H, 8); stem(b, c, .0045, .0020, seed, "stalk_green", 4, (0, .85), f)
    for k in range(6): frond(b, A(q) + UP * .01, az + k * 1.05 + g.normal(0, .2), g.uniform(.45, .9), .5, H * g.uniform(.34, .52), .060, key_seed(seed, "l", k), 9, phase=f, r=.0022)
    umbel(b, c[-1], nrm(c[-1] - c[-2]), g.uniform(.045, .070), 19, key_seed(seed, "u"), f, .045, CREAM, 5, .0105, .88, LEAF4)
    for k in range(heads - 1): i = 4 + k; d = arc(c[i], az + 2.2 * (1 if k % 2 else -1), .55, -.35, H * g.uniform(.26, .36), 6); stem(b, d, .0026, .0014, key_seed(seed, "b", k), "stalk_green", 3, (.5, .85), f); umbel(b, d[-1], nrm(d[-1] - d[-2]), g.uniform(.030, .050), 13, key_seed(seed, "v", k), f, .035, CREAM, 5, .0095, .88, LEAF4)
def spire_plant(b, q, H, seed, g, n=5):
    """Clump of violet flower spikes over a tuft of grey-green leaves."""
    leafn = 26; p, a = disc(key_seed(seed, "p") % 99991, leafn, .05); leaves(b, p + A(q) + UP * g.uniform(.01, H * .34, leafn)[:, None], nrm(np.stack([np.cos(a), np.sin(a), g.uniform(.35, 1.3, leafn)], 1)), UP, g.uniform(.05, .10, leafn), g.uniform(.014, .024, leafn), CELL["succulent"], LEAF8, .35, UP, .5, .3, .5, g.random(), g.random(leafn))
    T, D, F_ = stalks(b, key_seed(seed, "r"), n, .05, (H * .72, H), r=.0022, at=q); [spire(b, c, .50, 40, .0125, PURP, key_seed(seed, "s", j), f) for j, (c, d, f) in enumerate(zip(T, D, F_))]
def meadow(seed, umb, spk, tall, note):
    b = FBuf(); g = np.random.default_rng(seed); R = 1.5; p, _ = disc(seed, 150 + umb + spk, R, .52); H = lambda q: tall * (1 - .40 * (np.hypot(q[0], q[1]) / R) ** 2)
    for k, q in enumerate(p[:96]): tuft(b, key_seed(seed, k), 30, .13, g.uniform(.34, .66) * H(q), ("grass_river", "grass_river", "grass_river", "grass_coast", "reed")[k % 5], .0085, .45, 3, at=q)
    for k, q in enumerate(p[96:120]): rosette(b, key_seed(seed, "d", k), 7, .17, .062, ("dock", "creeper")[k % 2], (WAVY, LEAF_LONG)[k % 2], (.3, 1.05), .35, .07, center=q)
    for k, q in enumerate(p[120:120 + umb]): umbel_plant(b, q, g.uniform(.58, .92) * H(q), key_seed(seed, "u", k), g, 3 if k % 2 else 4)
    for k, q in enumerate(p[120 + umb:120 + umb + spk]): spire_plant(b, q, g.uniform(.50, .80) * H(q), key_seed(seed, "v", k), g)
    m = 520; q, a = disc(seed + 9, m, R * 1.02, .5); leaves(b, q + UP * g.uniform(.01, .10, m)[:, None], nrm(np.stack([np.cos(a * 7), np.sin(a * 7), g.uniform(.1, .9, m)], 1)), UP, g.uniform(.030, .062, m), g.uniform(.018, .036, m), CELL["creeper"], LEAF8, .3, UP, .5, .35, .1, 0., g.random(m))
    return res(b, pivot="centre of the patch at ground level", view=V_(az=-66, eye=1.3, fill=.92), close=dict(at=(.1, 0, .5 * tall), dist=1.4), notes=note + " Lower towards the edge, so patches overlap well by a third. No ground included, no collision.")
def meadow_a(seed): return meadow(79301, 17, 9, 1., "Fresh green meadow of early summer, 3 m across and up to 0.9 m high: soft grass, white umbels with feathery leaves, some violet spikes. The brown late-summer meadow is ORRA-1200_FullMeadow_3m.")
def meadow_b(seed): return meadow(79401, 5, 24, .74, "Low green meadow with many violet flower spikes, 3 m across and up to 0.65 m high.")
def verge(seed):
    b = FBuf(); g = np.random.default_rng(seed); at = lambda: A([g.uniform(-1.0, 1.0), g.uniform(-.34, .34) ** 1, 0.]); pts = []
    while len(pts) < 74:
        q = at(); t = len(pts); q[1] *= .55 + .45 * g.random()
        if all(np.hypot(*(q - r)[:2]) > (.10 if t > 20 else .19) for r in pts): pts.append(q)
    for k, q in enumerate(pts[:7]): umbel_plant(b, q, g.uniform(.60, .95), key_seed(seed, "u", k), g, 4)
    for k, q in enumerate(pts[7:20]): spire_plant(b, q, g.uniform(.42, .74), key_seed(seed, "v", k), g, 6)
    for k, q in enumerate(pts[20:]): tuft(b, key_seed(seed, k), 32, .12, g.uniform(.22, .58), ("grass_river", "grass_coast", "grass_river", "reed")[k % 4], .0080, .55, 3, at=q)
    m = 420; q = np.stack([g.uniform(-1.05, 1.05, m), g.uniform(-.42, .42, m), g.uniform(.01, .12, m)], 1); a = g.uniform(0, 6.283, m); leaves(b, q, nrm(np.stack([np.cos(a), np.sin(a), g.uniform(.1, .9, m)], 1)), UP, g.uniform(.030, .065, m), g.uniform(.018, .038, m), CELL["creeper"], LEAF8, .3, UP, .5, .35, .1, 0., g.random(m))
    return res(b, pivot="middle of the strip at ground level, long side along X", view=V_(az=-70, eye=1.2, fill=.90), close=dict(at=(.0, 0, .45), dist=1.2), module=(2., 0, 0), notes="Flower verge 2.0 m long and 0.7 m wide for the edges of paths, walls and field channels: 7 white umbel plants, 13 clumps of violet spikes, grass. Set strips 1.7 to 2.0 m apart and turn every second one by 180 degrees. No ground included, no collision.")
