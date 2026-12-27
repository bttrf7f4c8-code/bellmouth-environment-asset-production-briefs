"""ORRA-1661 to 1680: trees whose whole form was made by a steady wind. The wind blows along +X, towards the fixed sun; the bare side is -X."""
from tree_base import *
WIND = "The wind blows along +X. "

def w_coast_oak(seed):
    """The crown makes an arch over a path that runs along Y."""
    root = path(seed, [(0, 0, -.4), (.10, .02, .7), (.55, .05, 1.7), (1.45, .06, 2.6), (2.6, .04, 3.05)], .05); c, R = A([3.6, .05, 3.0]), A([4.3, 2.5, 1.9])
    zu = lambda x: 2.75 - 2.25 * sstep(5.3, 7.4, x) + .5 * sstep(1.2, .2, x); zt = lambda x: np.minimum(2.7 + .55 * (x - .2), 4.55) - 1.9 * sstep(5.0, 7.9, x)
    env = lambda p: np.where((p[:, 0] > .25) & (p[:, 0] < 7.7), np.minimum(np.minimum(zt(p[:, 0]) + .25 * noise3(p * .9, 5) - p[:, 2], p[:, 2] - zu(p[:, 0])), (1 - np.abs(p[:, 1]) / (1.5 + .22 * np.clip(p[:, 0], 0, 5))) * 2), -1.)
    b, H, P, par, r, st = crown_tree(seed, root, .36, env, ((.2, -2.7, .4), (7.8, 2.7, 4.9)), 2300, .19, (c - [0, 0, .6], R), LEAF2, 2700, 13, .112, .070, ("oak_a", "oak_b"), bias=(.20, 0, .01), di=2.0, dk=.33, wig=.12, gap=.72, moss=.7, spr=.25, roots=9, rleaf=.020, probs=(.6, .4), rough=.11, reach=2.6, light=.35, shape=root_flare(.65, .38, 6, 1., .4))
    for k, (z, L) in enumerate(((1.3, .55), (2.1, .9), (2.7, .6))): dead_limb(b, at_z(root, z), (-.35, .5 - .5 * k, .75), L, .06, key_seed(seed, "d", k), forks=2, moss=.1)
    return res(b, hulls=H[:12], view=dict(TV, az=-78, fill=.82), close=dict(at=(1.4, 0, 2.3), dist=3.6, az=-60, pitch=2), notes=WIND + "Oak that has gone over like a wave: a path of 2.5 m along local Y passes under the arch between x = 2.2 and 5.2 m, 2.6 m clear; on the far side the leaves come down to knee height. A gate made by the wind.")

def w_broad_oak(seed):
    """Upright trunk, crown only on the sheltered side."""
    root = path(seed, [(0, 0, -.4), (.04, 0, 1.2), (.18, .05, 2.6), (.45, .02, 4.2), (.85, 0, 5.6)], .06); c, R = A([2.5, 0, 5.7]), A([4.4, 3.5, 3.6])
    env = lambda p: np.where((p[:, 0] > -.35 + .16 * (p[:, 2] - 3)) & (p[:, 2] < 5.6 + .62 * (p[:, 0] + .8)) & (p[:, 2] > 2.7 + .10 * p[:, 0]), ellipsoid(c, R, 2.4, .15)(p), -1.)
    b, H, P, par, r, st = crown_tree(seed, root, .45, env, (c - R, c + R), 2600, .24, (c - [.6, 0, .9], R), LEAF2, 3000, 13, .155, .100, ("oak_a", "oak_b"), bias=(.16, 0, .02), di=3.0, dk=.45, wig=.16, gap=.74, moss=.6, roots=9, spr=.34, rleaf=.024, probs=(.6, .4), rough=.10, light=.4, shape=root_flare(.6, .42, 6, 1., .4))
    for k, (z, a, L) in enumerate(((2.2, 3.0, .8), (2.9, 3.5, 1.3), (3.6, 2.6, 1.0), (4.3, 3.3, 1.5), (5.0, 2.9, .9))): dead_limb(b, at_z(root, z), unit(a, .30), L, .085 - .006 * k, key_seed(seed, "d", k), forks=3, moss=.05, stub=k % 2 == 0)
    thorn_knots(b, root, np.linspace(.43, .33, len(root)), seed + 61, 4, (1., 3.2), (.10, .17))
    return res(b, hulls=H[:18], view=dict(TV, az=-92, fill=.84), close=dict(at=(-.1, 0, 3.4), dist=4.0, az=-110), notes=WIND + "Full-grown oak with half a crown: the whole weather side is a row of grey stubs, the leaves begin behind the trunk and climb at 32 degrees to 9 m. On ridges and at field corners; several in a row all lean one way.")

def w_sapling(seed):
    """Bent stem, tied to a peg on the weather side, stones on its feet."""
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, [(0, 0, -.18), (.02, .01, .32), (.12, .0, .72), (.40, .02, 1.06), (.80, .0, 1.22), (1.12, .02, 1.20)], .015, 20); limb(b, T, np.linspace(.017, .004, 20), BARK_OAK, seed, moss=.2, sway=(0, .35), rough=.05); pos, d = [], []
    for k in range(17):
        x = .34 + .64 * k / 16; p = on(T, x); v = nrm(A([.9, (1 if k % 2 else -1) * g.uniform(.25, .8), g.uniform(-.15, .55)])); l = g.uniform(.12, .30) * (1.15 - .4 * x); q = [p, p + v * l * .5, p + v * l + X * .05]; limb(b, q, [.0042, .003, .0016], BARK_OAK, key_seed(seed, k), k_sp=20, sp=(.04, .1), sway=(.2, .6), phase=k / 17); [(pos.append(on(A(q), y)), d.append(nrm(v * .6 + X * .7 + g.normal(0, .30, 3)))) for y in (.45, .75, 1.)]
    sprigs(b, A(pos), A(d), 5, .085, .112, .070, ("oak_a", "oak_b"), seed + 1, ((.6, 0, .9), (.7, .4, .5)), LEAF_OAK, .10, .6, .3, droop=.12, stem=.0018)
    post(b, (-.62, .03, -.35), (-.74, .03, .20), .026, .024, seed + 4); rope(b, [at_z(T, .70) + A([-.012, 0, 0]), (-.30, .02, .40), (-.722, .03, .135)], .0055, seed + 5); rope_turns(b, at_z(T, .70), T[10] - T[8], .014, 3, seed + 6, .005); rope_turns(b, (-.728, .03, .14), (-.2, 0, 1.), .025, 3, seed + 7, .0055)
    stones(b, seed + 8, [(-.17, .05, .05), (-.10, -.16, .05), (.02, .18, .04), (.13, -.12, .03), (-.13, .20, .04), (-.24, -.09, .04)], (.075, .125), .5); tuft(b, seed + 9, 60, .22, .16)
    return res(b, hulls=[box_hull(-.32, .22, -.27, .27, 0, .16)], view=dict(az=-100, fill=.92, eye=1.2), close=dict(at=(.45, 0, 1.0), dist=1.3), notes=WIND + "Oak seedling of about eight years, 1.25 m high, bent through a quarter circle. Somebody has weighted its feet with stones and tied it to a peg on the weather side. The rope lies up to 0.6 m high: no collision.")

def w_pine(seed):
    """Runs along the ground like a wave of green."""
    pads = [((1.0, .10, .95), (.85, .80, .28)), ((2.0, -.55, 1.15), (1.0, .85, .30)), ((2.3, .75, 1.30), (1.0, .85, .30)), ((3.3, .10, 1.55), (1.15, 1.0, .33)), ((4.4, -.55, 1.72), (1.0, .85, .30)), ((4.5, .65, 1.86), (1.0, .80, .30)), ((5.5, .0, 1.95), (.75, .7, .26))]
    b, H, P, par, r, st = pine(seed, [(0, 0, -.35), (.02, .04, .15), (.45, .10, .42), (1.3, .02, .50), (2.3, .12, .66), (3.3, .0, .92)], .21, pads, 170, .15, 2600, 22, .150, .0125, .55, (9, .95, .05), .6, .3, .10, di=2.6, dk=.24, hullr=.07)
    for k, (x, a) in enumerate(((.18, 3.3), (.30, 2.5), (.45, 3.8), (.60, 2.8))): dead_limb(b, on(path(1, [(0, 0, .1), (.45, .10, .42), (1.3, .02, .50), (2.3, .12, .66)], 0.), x), unit(a, .65), .35 + .12 * k, .035, key_seed(seed, "d", k), forks=2, moss=.05)
    return res(b, hulls=H[:10], view=dict(TV, az=-96, fill=.80), close=dict(at=(.5, 0, .5), dist=2.4, az=-115), notes=WIND + "Old pine that never got up: the trunk creeps 3.5 m along the ground, the pads rise from 0.9 to 2.2 m behind each other. almost 7 m long. On open rock and dunes where nothing else is higher than the knee; the player climbs over the bare end.")

def w_spruce(seed):
    """Flag tree with a full skirt."""
    b = FBuf(); T, R, BR, n = spruce_form(b, seed, 9.2, .185, 1.75, .18, gap=.33, sag=.55, lift=.30, wind=.95, skirt=.55, ntw=.095, nl=.110, nw=.0205, nn=28, pw=.62, tier=.06, trunk=[(0, 0, -.3), (.03, 0, 2.4), (.16, .05, 5.4), (.42, .02, 9.2)], moss=.5); g = np.random.default_rng(seed + 3)
    for k in range(9): z = 1.6 + k * .72; dead_limb(b, at_z(T, z), unit(math.pi + g.normal(0, .5), -.05), g.uniform(.18, .5), .018, key_seed(seed, "d", k), forks=1, up=0., moss=.0)
    return res(b, hulls=hulls(T, R, np.arange(len(T)), .06, 1.8), view=dict(TV, az=-92, fill=.92), close=dict(at=(0, 0, 1.6), dist=3.2, az=-110), notes=WIND + f"Flag tree, 9.4 m high: boughs only on the sheltered side, bare stubs to the weather, but a full skirt below 0.6 m where the ground breaks the wind. {n} needle twigs. Rows on a crest show the wind from far away.")

def w_orchard(seed):
    """Fruit tree in the lee of a half ring of dry stone."""
    root = path(seed, [(0, 0, -.3), (.03, .02, .5), (.10, .0, 1.02)], .03); c, R = A([.95, 0, 1.75]), A([2.35, 2.0, 1.25])
    env = lambda p: np.where((p[:, 2] < 1.28 + .52 * np.clip(p[:, 0] + 1.05, 0, 9) ** .85) & (p[:, 2] > .85) & (p[:, 0] > -1.05), ellipsoid(c, R, .8, .1)(p), -1.)
    b, H, P, par, r, st = crown_tree(seed, root, .165, env, (c - R, c + R), 1500, .135, (c - [.2, 0, .5], R), LEAF2, 1900, 12, .094, .056, ("orchard",), bias=(.10, 0, .0), di=1.6, dk=.26, wig=.09, gap=.72, moss=.6, roots=5, spr=.19, rleaf=.014, rough=.12, light=.35); g = np.random.default_rng(seed + 8)
    i = g.choice(np.nonzero((r < .011) & (P[:, 0] > -.3) & (P[:, 2] < 2.0) & (np.linalg.norm((P - c) / R, axis=1) > .5))[0], 70, replace=False); q = P[i] - UP * g.uniform(.05, .09, len(i))[:, None]; stalklets(b, P[i], q, .0021, CELL["stalk_green"], .2, .7, .5, seed); [ball(b, p - UP * .03, g.uniform(.026, .034), "fruit_gold" if k % 3 else "fruit_red", key_seed(seed, "f", k), 2, .94, .22) for k, p in enumerate(q)]
    a = np.linspace(1.72, 4.56, 11); H = H[:3] + dry_wall(b, seed + 20, [(1.55 * math.cos(t), 1.55 * math.sin(t), 0) for t in a], .98)
    return res(b, hulls=H, view=dict(TV, az=-68, fill=.86), close=dict(at=(-.6, -.2, 1.15), dist=2.6, az=-50, pitch=14), notes=WIND + "Fruit tree behind its own half ring of dry stone, 1.25 m high, open to +X. The wind has cut the crown level with the wall top; behind it the leaves rise to 2.8 m. 70 fruits, all on the sheltered side. One ring per tree, in rows on an open slope.")

def w_pollard(seed):
    """Street tree on a quay road, held by an iron stay."""
    heads = [(.15, .62, .55), (1.1, .55, .62), (2.4, .32, .55), (4.0, .30, .60), (5.2, .58, .50), (0, 0, .22)]; Tp = [(0, 0, -.35), (.10, 0, .7), (.30, .03, 1.5), (.62, .02, 2.35)]
    b, H, T, R = pollard_form(seed, Tp, .215, .17, heads, 11, (.9, 1.7), .017, .125, 11, .17, .55, .19, flare=.5, roots=(6, .5), cr=(A([1.3, 0, 3.0]), A([1.9, 1.5, 1.2])), sp_leaf=.12, bow=.02, blow=(.62, 0, -.02))
    q = at_z(T, 1.92); band(b, q, at_z(T, 2.0) - at_z(T, 1.84), .192, .055, .008, seed); S0 = A([-1.55, 0, .10]); blob(b, S0 - UP * .06, (.24, .21, .20), LIME, seed + 3, 3, .10, 1.4, moss=.5, facet=.4); e = q + nrm(S0 - q) * .205; rod(b, e, S0 + UP * .10 + nrm(q - S0) * .02, .011, seed=seed + 5); m = (e + S0) / 2; v = nrm(e - S0); limb(b, [m - v * .13, m + v * .13], .024, IRON, seed + 6, seg=6, tip="dark_core", base_cap=True)
    stones(b, seed + 7, [(.52 * math.cos(t), .50 * math.sin(t), .02) for t in np.arange(10) * .628], (.10, .14), .4, .5)
    return res(b, hulls=H + [box_hull(-1.75, -1.35, -.18, .18, 0, .18)], view=dict(TV, az=-86, fill=.84), close=dict(at=(.35, 0, 1.9), dist=2.4, az=-70), notes=WIND + "Pollard of a street that lies open to the sea: trunk pushed over by 15 degrees, held by an iron band and a stay with a turnbuckle to a stone block 1.55 m upwind; all shoots stream one way. 4.7 m high. The stay has no collision, the block has.")

def w_low_spreader(seed):
    """Closed drop shape, like something laid down by water."""
    root = path(seed, [(0, 0, -.35), (.08, .03, .45), (.34, .05, .95), (.75, .03, 1.35)], .05); c, R = A([1.2, 0, 1.3]), A([3.6, 2.4, 1.9]); top = lambda x: np.where(x < 2.3, .30 + 2.75 * sstep(-2.35, 2.6, x) ** .85, 3.05 - 1.15 * np.clip((x - 2.3) / 2.3, 0, 1) ** 2.2); half = lambda x: 2.35 * np.sqrt(np.clip(1 - ((x - 1.4) / 3.7) ** 2, 0, 1))
    env = lambda p: np.where(np.abs(p[:, 1]) < half(p[:, 0]) + .01, np.minimum(top(p[:, 0]) * np.sqrt(np.clip(1 - (p[:, 1] / (half(p[:, 0]) + .01)) ** 2, 0, 1)) + .10 * noise3(p * 1.1, 6) - p[:, 2], p[:, 2] - .22 - .30 * sstep(1.2, 4, p[:, 0])), -1.)
    b, H, P, par, r, st = crown_tree(seed, root, .30, env, ((-2.4, -2.5, .1), (5.0, 2.5, 3.4)), 2300, .165, (c - [0, 0, .5], R), LEAF2, 3300, 13, .104, .066, ("shrub", "orchard"), bias=(.10, 0, .0), di=2.1, dk=.31, wig=.10, gap=.62, moss=.6, roots=7, spr=.22, rleaf=.018, light=.35, reach=2.)
    return res(b, hulls=H[:6], view=dict(TV, az=-90, fill=.84), close=dict(at=(-1.3, -.6, 1.0), dist=2.6, az=-128), notes=WIND + "Low tree shorn into a closed drop: 0.3 m high at the weather end, 3.1 m at the back, 7.5 m long. No trunk to be seen except from the lee side (+X), where one can crawl in. A dry sleeping place.")

def w_snag(seed):
    """Dead trunk combed by the wind, spiral grain, one window."""
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, [(0, 0, -.35), (.05, 0, 1.2), (.24, .06, 2.7), (.62, .03, 4.2), (1.25, .0, 5.5)], .05, 34); R = np.interp(np.linspace(0, 1, 34), [0, .12, .6, 1], [.44, .36, .25, .10]); hole = lambda s, th: 1 - .80 * np.exp(-(((th - 1.2 - .55 * (s - 2.5) + np.pi) % (2 * np.pi) - np.pi) / .30) ** 4 - ((s - 2.5) / .42) ** 4) - .80 * np.exp(-(((th - 4.5 - .55 * (s - 2.5) + np.pi) % (2 * np.pi) - np.pi) / .30) ** 4 - ((s - 2.5) / .42) ** 4)
    spiral = lambda s, th: 1 + .085 * np.cos(6 * th + 3.1 * s) * np.clip(s * 1.2, 0, 1) + .04 * np.cos(11 * th + 3.1 * s + 1); fl = root_flare(.6, .40, 6, 2, .35); limb(b, T, R, TIMBER, seed, lambda s, th: fl(s, th) * spiral(s, th) * hole(s, th), rough=.05, k_sp=.55, seg=44, tip="dead_brown", moss=.12, grime=.35); surface_roots(b, .36, seed + 2, 8, 1.25, TIMBER, .3); H = hulls(T, R, np.arange(34), .05, 1.4); splinters(b, T[-1], R[-1], T[-1] - T[-3], seed + 3, 10, (.15, .60))
    for k, (z, L, yy) in enumerate(((1.9, 1.3, -.35), (2.9, 2.2, .30), (3.4, 1.7, -.5), (3.9, 2.4, .12), (4.5, 1.8, .45), (4.9, 1.5, -.25))): c = at_z(T, z); p = path(key_seed(seed, k), [c, c + A([L * .30, yy * L * .30, .20 * L]), c + A([L * .65, yy * L * .45, .30 * L]), c + A([L, yy * L * .5, .32 * L])], .07, 15); r0 = np.interp(z, T[:, 2], R) * .48; rr = np.linspace(r0, .012, 15); limb(b, p, rr, TIMBER, key_seed(seed, "b", k), rough=.09, sway=(0, .06)); [dead_limb(b, on(p, x), A([1., g.normal(0, .35), g.uniform(-.1, .5)]), g.uniform(.3, .8), max(.012, r0 * (1 - x) * .8), key_seed(seed, k, x), forks=2, moss=0.) for x in (.35, .55, .75, .9)]; H += hulls(p, rr, np.arange(15), .055, 1.2)
    return res(b, hulls=H, view=dict(TV, az=-82, fill=.90), close=dict(at=(.18, 0, 2.4), dist=2.8, az=-75), notes=WIND + "Dead and polished by sand and salt: no bark, grain that turns round the trunk, every limb combed to the lee side, a window worn right through at 2.5 m (it is open to the light only as deep hollows from both sides, the core stays closed). 6.5 m high.")

def w_willow(seed):
    b, H, P, par, r, st = willow_form(seed, [(0, 0, -.35), (.12, 0, .8), (.45, .04, 1.8), (1.0, .02, 2.7)], .30, .22, (2.0, 0, 4.0), (2.3, 2.1, 1.5), 760, .20, 430, (1.1, 2.7), (.35, 1.2), .40, 3.0, 2.7, .15, 430, .125, .056, .45, 2.8, bias=(.14, 0, .05), roots=(8, .9), drift=(.62, .04, .20), only=lambda q: q[:, 0] > -.1)
    [dead_limb(b, at_z(P[:14], z), unit(a, .45), L, .045, key_seed(seed, "d", z), forks=2, moss=.1) for z, a, L in ((1.7, 3.1, .5), (2.4, 2.6, .8))]
    return res(b, hulls=H[:8], view=dict(TV, az=-86, fill=.84), close=dict(at=(2.6, -.8, 3.0), dist=3.0, az=-80), notes=WIND + "Willow on an open shore: trunk and crown lean out, the long twigs stream away at about 45 degrees instead of hanging. 5.6 m high, 7 m long. The streaming is modelled; let the wind material only tremble the tips.")

def w_wetland(seed):
    """Shrub that lies down, roots and gets up again, three times."""
    b = FBuf(); g = np.random.default_rng(seed); st = []; hs = []
    for j, (x0, h0, n) in enumerate(((0., .75, 7), (1.25, 1.25, 8), (2.6, 1.75, 9))):
        for k in range(n): a = k * GOLD; y0 = g.uniform(-.28, .28); L = h0 * g.uniform(.75, 1.15); s0 = A([x0 + .12 * math.cos(a), y0, -.10]); st.append((path(key_seed(seed, j, k), [s0, s0 + A([.10 * L, .06 * math.sin(a), .10 + .38 * L]), s0 + A([.38 * L, .22 * L * math.sin(a), .10 + .74 * L]), s0 + A([.88 * L, .38 * L * math.sin(a), .10 + .97 * L])], .05, 13), .018 * g.uniform(.7, 1.15) * (.7 + .25 * j), A([.8, .4 * math.sin(a), 0]), g.random()))
        blob(b, (x0, 0, -.03), (.30, .30, .09), MOSS, key_seed(seed, "m", j), 3, .3, 2)
    for j, (x0, x1) in enumerate(((.05, 1.25), (1.3, 2.6))): p = path(key_seed(seed, "r", j), [(x0, .05, .02), (x0 + .35, .10, .16), (x1 - .4, -.06, .12), (x1, 0, -.06)], .03, 13); limb(b, p, np.linspace(.040, .030, 13), BARK_PALE, key_seed(seed, "l", j), moss=.6, rough=.12)
    c, R = A([2.0, 0, .85]), A([2.7, 1.1, 1.1]); s = shrub_from(seed, st, BARK_PALE, (c, R), (.080, .034, ("willow", "shrub"), LEAF2, 9), 8, (.20, .48), 5, .4, .14, .15); b.merge(s)
    return res(b, hulls=[box_hull(-.2, 3.0, -.32, .32, 0, .45)], view=dict(TV, az=-92, fill=.86), close=dict(at=(1.2, -.2, .5), dist=1.9), pivot="first root stool at ground level; the run goes along +X", notes=WIND + "Shore shrub that the wind lays down until it roots again: three stools in one line, 0.8, 1.3 and 1.8 m high, 4.2 m long. Chains of these make low walls at right angles to a beach. The hull is a low block.")

def w_dwarf(seed):
    """Krummholz: a mat that creeps away from its own bare edge."""
    g = np.random.default_rng(seed); S_ = []
    for k in range(21):
        a = (k / 20 - .5) * 1.25 + g.normal(0, .05); y0 = (k / 20 - .5) * 1.7; L = g.uniform(2.3, 3.5) * (1 - .35 * abs(k / 20 - .5) * 2); h = unit(a); o = A([-.10 + .25 * abs(k / 20 - .5) + (k * .618 % 1) * .95, y0, -.16]); S_.append([o, o + h * L * .20 + A([0, g.normal(0, .10), .24]), o + h * L * .55 + UP * (.22 + .05 * g.random()), o + h * L * .85 + UP * (.32 + .10 * g.random()), o + h * L + UP * (.50 + .16 * g.random())])
    c, R = A([1.7, 0, .15]), A([2.5, 1.9, .95]); b = conifer_mat(seed, S_, (c, R), dens=44, tw=(.12, .30), dead=lambda q: q[0] < .45 + .12 * math.sin(q[1] * 5), r0=.044, moss=.25)
    for k in range(7): dead_limb(b, A([.05, (k - 3) * .26, .10]), A([-.35 + .2 * g.random(), g.normal(0, .3), .8]), g.uniform(.25, .55), .030, key_seed(seed, "d", k), forks=3, moss=0.)
    stones(b, seed + 6, [(-.25, -.55, .03), (-.20, .35, .04), (-.42, .0, .02), (.05, .92, .03), (.10, -.95, .03)], (.10, .19), .45)
    return res(b, hulls=[[(x, y, z) for x, y, z in ((-.1, -.8, 0), (-.1, .8, 0), (3.2, -1.2, 0), (3.2, 1.2, 0), (-.1, -.8, .14), (-.1, .8, .14), (3.2, -1.2, .34), (3.2, 1.2, .34))]], view=dict(TV, az=-100, fill=.82, eye=1.6), close=dict(at=(.5, -.3, .3), dist=1.9, az=-128, pitch=16), pivot="weather edge of the mat at ground level, the mat creeps along +X", notes=WIND + "Conifer mat, 4.3 m long and 4 m wide, never higher than 0.7 m: a bleached dead edge on the weather side, live shoots behind it. Several behind each other make stripes on a pass. The low hull carries the player, who walks on it with a small step up.")

def w_pale(seed):
    H0 = 8.3; T = path(seed, [(0, 0, -.3), (.25, .05, 1.2), (.05, .10, 2.6), (.60, .02, 4.0), (.45, -.05, 5.4), (1.05, .0, 6.7), (1.25, .02, H0 - .5)], .04, 40); lay = [(z, w) for z, w in ((2.9, 1.9), (3.9, 2.5), (5.0, 2.4), (6.1, 2.0), (7.2, 1.4), (8.0, .8))]
    def env(p): o = A([np.interp(p[:, 2], T[:, 2], T[:, j]) for j in range(2)]).T; dx, dy = p[:, 0] - o[:, 0], p[:, 1] - o[:, 1]; rr = np.hypot((dx - .75) / 1.25, dy); return np.max([np.where(np.abs(p[:, 2] - z - .13 * dx) < .15, R * .78 - rr, -1) for z, R in lay], 0)
    c, R = A([1.3, 0, 5.4]), A([2.9, 2.3, 3.1]); b, H, P, par, r, st = crown_tree(seed, T, .20, env, ((-1.6, -2.4, 2.4), (4.6, 2.4, 8.7)), 1700, .185, (c, R), LEAF4, 1050, 7, .134, .094, ("pale",), bark=BARK_PALE, bias=(.10, 0, -.04), di=1.4, dk=.31, e=2.2, wig=.07, moss=.55, roots=6, flare=.55, spr=.24, rleaf=.017, inertia=.5, droop=.14, rough=.05, outw=.8, light=.08, reach=2.2)
    return res(b, hulls=H[:14], view=dict(TV, az=-90, fill=.92), close=dict(at=(.3, 0, 2.6), dist=3.0), notes=WIND + "Pale tree with a trunk of three bends: each storm bent it, each quiet time it grew up again. 8.5 m high; the flat layers all hang on the lee side and rise by 8 degrees. Reads as a white zigzag against a dark slope.")

def w_sunward(seed):
    """One flat wing of leaves."""
    root = path(seed, [(0, 0, -.4), (.06, 0, 1.1), (.30, .04, 2.3), (.95, .04, 3.3)], .05); c, R = A([4.0, 0, 4.6]), A([5.0, 2.7, 1.3]); mid = lambda x: 3.55 + .21 * x
    env = lambda p: np.where((p[:, 0] > -.2) & (p[:, 0] < 8.8), np.minimum((.62 - .035 * p[:, 0]) - np.abs(p[:, 2] - mid(p[:, 0]) - .10 * noise3(p * .8, 3)), (1 - np.abs(p[:, 1]) / (2.7 * np.sqrt(np.clip(1 - ((p[:, 0] - 3.6) / 5.4) ** 2, .01, 1)))) * 2), -1.)
    b, H, P, par, r, st = crown_tree(seed, root, .37, env, ((-.3, -2.8, 2.7), (8.9, 2.8, 6.2)), 2200, .22, (c - [1.0, 0, .6], R), LEAF2, 2500, 13, .140, .090, ("orchard", "oak_b"), bias=(.20, 0, .0), di=3.0, dk=.42, wig=.10, gap=.72, moss=.8, roots=9, spr=.28, light=.55, rleaf=.022, probs=(.65, .35), rough=.09, reach=2., shape=root_flare(.6, .40, 6, 1., .4))
    for k, (z, L) in enumerate(((2.0, .7), (2.7, 1.1), (3.1, .8))): dead_limb(b, at_z(root, z), unit(3.0 + .3 * k, .2), L, .06, key_seed(seed, "d", k), BARK_OAK, 2, moss=.9)
    return res(b, hulls=H[:12], view=dict(TV, az=-90, fill=.82), close=dict(at=(1.4, -.6, 3.5), dist=3.8, az=-100, pitch=-6), notes=WIND + "Sun and wind pull the same way on Bellmouth, and here it shows: one flat wing of leaves, 10 m long and barely 1.2 m thick, rises at 12 degrees from a short trunk. 2.9 m clear below it near the trunk, 4 m at the tip. Turn local +X to the sun.")

def w_fruit_twig(seed):
    """Fruiting branch, all leaves blown one way."""
    b = FBuf(); g = np.random.default_rng(seed); M = path(seed, [(0, 0, 0), (.32, .03, .12), (.72, -.02, .16), (1.12, .02, .10), (1.42, .0, .06)], .03, 20); arms = [(M, .021, .004)]; pos, d = [], []
    for x, sg, L in ((.22, 1, .62), (.36, -1, .70), (.52, 1, .52), (.66, -1, .44)): c = on(M, x); v = nrm(A([1., sg * .55, .10])); arms.append((path(key_seed(seed, x), [c, c + v * L * .45 + UP * .03, c + v * L * .75 + X * .06, c + v * L + X * .16 - UP * .01], .02, 12), .011, .003))
    n = 0
    for j, (p, r0, r1) in enumerate(arms):
        limb(b, p, np.linspace(r0, r1, len(p)), BARK_OAK, key_seed(seed, j), moss=.3, rough=.13, base_cap=j == 0, sway=(.02 + .1 * (j > 0), .5)); m = int(np.linalg.norm(np.diff(p, axis=0), axis=1).sum() / .072)
        for k in range(m):
            x = .20 + .78 * k / max(1, m - 1); c = on(p, x); v = nrm(A([.9, (1 if k % 2 else -1) * .45, g.uniform(-.1, .4)])); L = g.uniform(.06, .17); e = c + v * L; limb(b, [c, c + v * L * .5, e], [.0048, .0036, .002], BARK_OAK, key_seed(seed, "t", j, k), k_sp=10, sp=(.03, .08), sway=(.2, .6)); [(pos.append(c + (e - c) * y), d.append(nrm(v * .5 + X * .9 + g.normal(0, .16, 3)))) for y in (.5, 1.)]
            if (k + j) % 4 == 1 and x < .92: q = c - UP * .012; s = q - UP * .050 + X * .030; stalklets(b, q[None], s[None], .0021, CELL["stalk_green"], .1, .6, .4, k); ball(b, s - UP * .026 + X * .008, g.uniform(.026, .033), "fruit_red" if g.random() < .5 else "fruit_gold", key_seed(seed, "f", n), 3, .93, .25); n += 1
    sprigs(b, A(pos), A(d), 4, .075, .088, .040, ("orchard",), seed + 4, (A([.7, 0, -.4]), (.9, .6, .6)), LEAF8, .12, .6, .4, stem=.0019, droop=.05)
    return res(b, view=dict(az=-100, ground=False, refs=False, fill=1.02, eye=.45), close=dict(at=(.80, 0, .02), dist=.85), pivot="cut end of the branch, +X = growing direction and lee side", notes=WIND + f"Branch of the wind-cut fruit tree ORRA-1666, 1.5 m long: narrow leaves all streaming one way, {n} small fruits tucked in below. Set it into the lee side of a crown or over a wall top.")

def w_fallen(seed):
    """Snapped at the waist, trunk still hangs on the stump."""
    b = FBuf(); g = np.random.default_rng(seed); S0 = path(seed, [(0, 0, -.35), (.02, 0, .5), (.08, .01, 1.05), (.16, .0, 1.42)], .02, 12); Rs = np.linspace(.36, .29, 12); limb(b, S0, Rs, BARK_OAK, seed, root_flare(.6, .36, 6, 1, .35), moss=.6, rough=.10, tip="open", k_sp=.7, seg=30); end_cap(b, b.V[-1][-30:].copy(), S0[-1] - S0[-3], "dead_brown", seed); surface_roots(b, .36, seed + 1, 8, 1.1, BARK_OAK, .6); splinters(b, S0[-1] - X * .06, .27, (.15, 0, 1.), seed + 2, 18, (.18, .75)); H = hulls(S0, Rs, np.arange(12), .05, 1.2)
    T = path(seed + 3, [(.12, .0, 1.47), (.62, .02, 1.46), (1.7, .06, 1.10), (3.6, .0, .58), (5.6, -.12, .32), (7.4, -.05, .24)], .05, 34); R = np.interp(np.linspace(0, 1, 34), [0, .06, .5, 1], [.22, .285, .215, .10]); limb(b, T, R, BARK_OAK, seed + 3, rough=.11, k_sp=.9, seg=26, tip="dead_brown", moss=.7, base_cap=True); splinters(b, T[0], .20, (-1, 0, .3), seed + 4, 12, (.10, .5)); H += hulls(T, R, np.arange(34), .07, 1.3)
    for k in range(11):
        x = .42 + .052 * k; c = on(T, x); sg = 1 if k % 2 else -1; L = g.uniform(1.0, 2.1) * (1.25 - .6 * abs(x - .7)); v = nrm(A([.75, sg * g.uniform(.45, .9), g.uniform(.15, .75)])); dead_limb(b, c, v, L, float(np.interp(x, np.linspace(0, 1, 34), R)) * .42, key_seed(seed, "b", k), BARK_OAK, 5, up=.12, moss=.35)
    for k in range(9): x = .12 + .07 * k; c = on(T, x); bracket(b, c + A([0, -1, 0]) * np.interp(x, np.linspace(0, 1, 34), R) * .95 + UP * g.uniform(-.05, .08), (0, -1, 0), g.uniform(.05, .11), .022, key_seed(seed, "f", k))
    [blob(b, on(T, x) + UP * np.interp(x, np.linspace(0, 1, 34), R) * .93, (g.uniform(.14, .30), g.uniform(.08, .14), .045), MOSS, key_seed(seed, "m", x), 3, .3, 2.2) for x in np.linspace(.14, .9, 11)]
    return res(b, hulls=H, view=dict(TV, az=-100, fill=.80, eye=1.7), close=dict(at=(.35, 0, 1.35), dist=2.6, az=-112, pitch=8), pivot="centre of the stump at ground level; the trunk lies along +X", notes=WIND + "Snapped at 1.4 m in a storm and never cleared: the trunk still rests on its splintered stump and comes to the ground 5 m further on. 9.7 m long. The player ducks or crawls under it beside the stump (1.1 m clear) or walks up its back.")

def w_roots(seed):
    """Soil blown away: long taut roots like cables on the weather side."""
    b = FBuf(); g = np.random.default_rng(seed); hs = []
    limb(b, [(0, 0, -.10), (.03, 0, .30), (.08, .0, .62), (.12, 0, .86)], [.40, .47, .42, .37], BARK_OAK, seed + 1, lambda s, th: 1 + .13 * np.cos(5 * th + 1) * np.exp(-s * 1.4), moss=.45, rough=.11, k_sp=.4, seg=34, tip="dark_core")
    for k in range(13):
        up = k < 9; a = math.pi + (k - 4) * .24 + g.normal(0, .05) if up else (k - 10.5) * .55; h = unit(a); L = g.uniform(3.2, 5.2) if up else g.uniform(1.0, 1.7); lift = g.uniform(.12, .34) if up else .05; p = path(key_seed(seed, k), [h * .15 + UP * .52, h * .55 + UP * (.42 + lift * .3), h * L * .34 + UP * (.16 + lift), h * L * .66 + UP * (.05 + lift * .8), h * L * .92 + UP * .03, h * L - UP * .14], .05, 30); r0 = g.uniform(.075, .125) * (1 if up else .85); rr = np.interp(np.linspace(0, 1, 30), [0, .2, 1], [r0 * 1.25, r0, r0 * .30]); limb(b, p, rr, BARK_OAK if k % 3 else TIMBER, key_seed(seed, "r", k), rough=.10, grime=.4, moss=.15, k_sp=1.8, sp=(.06, .3)); hs += hulls(p, rr, np.arange(27), .05, 1.1, 1., -.05)
        for q in range(4 if up else 2): x = g.uniform(.35, .9); c = on(p, x); v = nrm(h * .7 + A([-h[1], h[0], 0]) * g.choice([-1, 1]) * g.uniform(.4, .9) - UP * .10); l = g.uniform(.5, 1.4); limb(b, path(key_seed(seed, k, q), [c, c + v * l * .5 + UP * .02, c + v * l - UP * (c[2] + .10)], .04, 11), np.linspace(.030, .008, 11), BARK_OAK, key_seed(seed, "s", k, q), rough=.12, k_sp=3, sp=(.05, .2), grime=.5)
    stones(b, seed + 6, [(-1.3, .5, .02), (-2.1, -.7, .02), (-1.7, -1.2, .02), (-2.9, .3, .02), (-.7, -.8, .02), (-3.4, 1.0, .02), (.9, .5, .02)], (.09, .22), .3)
    return res(b, hulls=hs + [[(.10 + .42 * math.cos(q), .42 * math.sin(q), z) for z in (-.05, .84) for q in np.arange(8) * np.pi / 4]], view=dict(TV, az=-118, fill=.80, eye=1.7), pivot="centre of the root crown at ground level; the trunk seat is 0.85 m above it", close=dict(at=(-1.3, -.4, .3), dist=2.4, az=-130), notes=WIND + "Root crown whose soil has blown away: nine roots stretched like cables up to 5 m into the wind, a few short props behind. Stand a tree with a trunk radius of 0.30 to 0.37 m on it at (0.12, 0, 0.83), for example ORRA-1674 or 0161. Low roots at 0.1 to 0.5 m: the player steps over or on them.")

def w_stump(seed):
    """Stump worn to a wedge; everything alive sits behind it."""
    b = FBuf(); g = np.random.default_rng(seed); worn = lambda s, th: 1 - .30 * np.clip(-np.cos(th - 1.57), 0, 1) ** 1.5 * sstep(.2, .7, s); T = path(seed, [(0, 0, -.3), (.02, 0, .15), (.06, .01, .50), (.10, .0, .82)], .01, 9); R = [.46, .44, .43, .43, .42, .41, .40, .39, .37]; fl = root_flare(.55, .26, 6, 1.1, .3); limb(b, T, R, TIMBER, seed, lambda s, th: fl(s, th) * (1 + .035 * np.cos(17 * th)) * worn(s, th), rough=.06, k_sp=.18, seg=44, tip="open", moss=.45, grime=.4); ring = b.V[-1][-44:].copy(); end_cap(b, ring, nrm(A([.28, 0, 1.])), "rings", seed, .1, .008); splinters(b, A([.26, .05, .84]), .13, (.1, 0, 1), seed + 1, 9, (.08, .28)); surface_roots(b, .42, seed + 2, 8, 1.0, TIMBER, .4)
    for k in range(17): a = g.normal(0, .75); z = g.uniform(.10, .70); o = unit(a); bracket(b, o * .40 + UP * z, o, g.uniform(.06, .15), .027, key_seed(seed, "f", k))
    for k in range(20): q = g.uniform(.50, 1.75); w = .34 * (1 - (q - .5) / 1.6) + .05; blob(b, (q, g.uniform(-w, w), .0), (g.uniform(.14, .26), g.uniform(.10, .18), .07 + .10 * (1 - q / 1.9)), MOSS, key_seed(seed, "m", k), 3, .3, 2, flat_bottom=-.4)
    [fronds(b, key_seed(seed, "fr", k), p, 7, (.22, .42)) for k, p in enumerate(((.62, .10, .08), (.80, -.14, .07), (1.10, .05, .06)))]; tuft(b, seed + 5, 70, .20, .20)
    return res(b, hulls=[[(.42 * math.cos(q), .42 * math.sin(q), z) for z in (0, .80) for q in np.arange(8) * np.pi / 4]], view=dict(az=-70, fill=.86, eye=1.4), close=dict(at=(.45, -.05, .35), dist=1.8, az=-42, pitch=16), notes=WIND + "Stump 0.85 m high: sand has carved the weather side into bare ribs, while shelf fungi, moss and three ferns live in a wedge 1.8 m long behind it. A wind arrow for players who look.")

def w_birch(seed):
    """Trunk bowed over until the top hangs down."""
    T = path(seed, [(0, 0, -.3), (.05, 0, 1.6), (.45, .03, 3.4), (1.45, .06, 4.75), (2.8, .05, 5.0), (4.0, .0, 4.1), (4.7, -.02, 2.7)], .05, 44); rt = np.interp(np.linspace(0, 1, 44), [0, .35, .6, .85, 1], [.2, .75, 1.0, .85, .5]); lo, hi = box_of(T); env = tube_env(T, rt, .33); c, R = A([2.6, 0, 4.0]), A([2.8, 1.3, 2.2]); up = T[T[:, 0] < 4.3]
    b, H, P, par, r, st = crown_tree(seed, up, .125, env, (np.maximum(lo, [-1, -1.3, 1.6]), hi), 1200, .15, (c, R), LEAF2, 900, 12, .078, .062, ("birch",), bark=BARK_PALE, bias=(.06, 0, -.06), di=1.2, dk=.27, e=2.05, tipr=.0034, wig=.03, moss=.35, roots=4, flare=.5, spr=.30, rleaf=.012, hang=1.6, droop=.1, rough=.03, inertia=.45, gap=.75, stem=.0028, reach=2.2)
    return res(b, hulls=H[:5], view=dict(TV, az=-90, fill=.90), close=dict(at=(1.4, 0, 4.3), dist=3.2, az=-80), notes=WIND + "Birch bowed into a half circle 5.3 m high; its thin top hangs down 4.7 m away with leaves to about 1.6 m above the ground. Over a path along local Y it makes a green gate, in a group it makes waves.")

def w_hedge(seed):
    """Wind-cut hedge: low on the weather side, high on the sheltered side."""
    b = hedge_form(seed, .58, .10, 2.35, 1450, 330, 9, .070, .46, .12, .040, over=16); f = lambda y: .50 + .50 * sstep(-.62, .34, y)
    for V in b.V: V[:, 2] = np.where(V[:, 2] > .05, .05 + (V[:, 2] - .05) * f(V[:, 1]), V[:, 2])
    stones(b, seed + 5, [(x, -.60 + .05 * math.sin(x * 9), .02) for x in np.arange(.14, 1.95, .235)], (.10, .12), .55, .8)
    return res(b, hulls=[[(x, y, z) for x in (0, 2) for y, z in ((-.52, 0), (.50, 0), (-.52, .95), (.10, 1.9), (.50, 2.1))]], module=(2, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], pivot="centre line of the hedge at ground level, start of the 2 m module", view=dict(az=-128, fill=.92), close=dict(at=(1., -.5, .8), dist=2.0, az=-120, pitch=10), notes="Here the wind blows ACROSS the module, along +Y. Wind-break hedge cut by the gale itself: 1.1 m high on the weather side (-Y), 2.4 m at the back, a row of stones at the foot. 2 m module along X. The slope throws the wind over a garden behind it. Leaves pass both ends by up to 0.15 m on purpose.")
