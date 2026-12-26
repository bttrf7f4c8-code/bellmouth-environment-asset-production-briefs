"""ORRA-0661 to 0680: young and compact trees, small dead wood, low hedge."""
from tree_base import *

def y_coastal_oak(seed):
    """Knee-high start, low wedge that hugs the ground."""
    root = path(seed, [(0, 0, -.25), (.05, .02, .22), (.26, .06, .52), (.60, .08, .78)], .03); c, R = A([1.10, .10, 1.10]), A([1.60, 1.05, .85]); env = lambda p: np.where((p[:, 2] < .52 + .47 * np.clip(p[:, 0] + .45, 0, 9) ** .85 + .12 * noise3(p * 1.6, 5)) & (p[:, 2] > .30 + .08 * p[:, 0]), 1 - np.linalg.norm((p - c) / R, axis=1), -1.)
    b, H, *_ = crown_tree(seed, root, .078, env, (c - R, c + R), 1000, .085, (c - [.2, 0, .35], R), LEAF2, 1000, 12, .088, .055, ("oak_a", "oak_b"), bias=(.18, 0, .02), di=.95, dk=.155, wig=.05, gap=.74, moss=.4, spr=.15, roots=5, rleaf=.012, stem=.0028, tipr=.0030, probs=(.6, .4), rough=.05)
    return res(b, hulls=[[tuple(p) for p in (A([(0, -.10, 0), (0, .10, 0), (.1, -.10, .55), (.1, .10, .55), (.65, -.05, .95), (.65, .15, .95), (.12, 0, 0)]))]], view=dict(TV, az=-100, fill=.84), close=dict(at=(.6, 0, .8), dist=1.6), notes="Ten to fifteen years old, 1.9 m high and 3 m long: the wind (it blows along +X) already presses it flat. Players look over it; it hides feet, not heads. Put it in front of ORRA-0161 so that the row climbs away from the sea.")

def y_broad_oak(seed):
    root = path(seed, [(0, 0, -.3), (.02, 0, .8), (-.03, .04, 1.55), (.03, .02, 2.1)], .04); c, R = A([.05, 0, 4.0]), A([1.60, 1.52, 2.25])
    b, H, *_ = crown_tree(seed, root, .105, ellipsoid(c, R, 1.75, .12), (c - R, c + R), 1000, .15, (c - [0, 0, .6], R), LEAF2, 1500, 13, .140, .092, ("oak_a", "oak_b"), bias=(.01, 0, .16), di=2., dk=.29, wig=.06, gap=.66, moss=.3, roots=4, spr=.28, rleaf=.016, probs=(.66, .34), flare=.5, reach=2.2, lobes=4)
    return res(b, hulls=H, view=dict(TV, fill=.80), notes="The same oak as ORRA-0162 at about thirty years: egg-shaped crown 3.1 m wide, 6.2 m high, clear stem to 1.8 m. Fits a street 5 m wide or the edge of a small square.")

def y_sapling(seed):
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, [(0, 0, -.12), (.01, .01, .35), (-.02, .01, .75), (.02, .0, 1.12)], .02, 12); limb(b, T, np.linspace(.0085, .0025, 12), BARK_OAK, seed, sway=(0, .4)); pos, d = [], []
    for k in range(9): z = .42 + k * .08; p = at_z(T, z); a = k * GOLD; v = nrm(unit(a, .75)); l = g.uniform(.10, .24) * (1.2 - .5 * k / 9); limb(b, [p, p + v * l * .5, p + v * l], [.0038, .003, .0016], BARK_OAK, key_seed(seed, k), k_sp=20, sp=(.04, .1), sway=(.2, .5)); [(pos.append(p + v * l * x), d.append(v + g.normal(0, .4, 3))) for x in (.5, 1.)]
    pos.append(T[-1]); d.append(UP); sprigs(b, A(pos), A(d), 5, .085, .115, .072, ("oak_a", "oak_b"), seed + 1, ((0, 0, .7), (.4, .4, .6)), LEAF_OAK, .10, .55, .3, droop=.25, stem=.0018)
    n = 11; Rg = .30; an = np.arange(n) * 2 * np.pi / n + g.normal(0, .04, n)                      # woven willow guard and a stake
    for k, a in enumerate(an): p = unit(a) * Rg; limb(b, [p - UP * .15, p + UP * .25, p + UP * (.58 + g.uniform(-.03, .06))], [.011, .010, .008], BARK_OAK, key_seed(seed, "g", k), rough=.1, tip="dead_tan", grime=.4)
    for j in range(15):
        z = .035 + j * .034; t = np.linspace(0, 2 * np.pi, 45); w = Rg + .013 * np.cos(t * n / 2 + (0 if j % 2 else np.pi)) * 1.0 + .003 * np.sin(t * 3 + j); limb(b, np.stack([np.cos(t + j) * w, np.sin(t + j) * w, z + .006 * np.sin(t * 2 + j)], 1), .0085 + .0015 * (j % 3), TIMBER if j % 4 else BARK_OAK, key_seed(seed, "w", j), seg=5, k_sp=3, sp=(.03, .06), rough=.05, grime=.5)
    post(b, (.13, .10, -.3), (.11, .09, 1.02), .021, .019, seed + 4); t = np.linspace(0, 2 * np.pi, 25); m = (at_z(T, .86) + A([.112, .09, .86])) / 2; h = nrm(A([.112, .09, .86]) - at_z(T, .86)); sd = np.cross(UP, h); limb(b, m + h * (np.cos(t) * .098)[:, None] + sd * (np.sin(t) * .030)[:, None], .0055, ATLAS, 3, seg=5, cell=CELL["dead_tan"], k_sp=3, sp=(.01, .04)); blob(b, (0, 0, -.02), (.27, .27, .055), MOSS, seed, 3, .2, 3.)
    return res(b, hulls=[box_hull(-.3, .3, -.3, .3, 0, .6)], view=dict(az=-128, fill=.95, eye=1.3), close=dict(at=(0, 0, .75), dist=1.1), notes="Newly planted oak, 1.2 m high, in a woven willow guard (0.62 m across) and tied to a stake. For gardens, tree pits and young plantings; says that somebody looks after the place. The guard blocks the player's feet.")

def y_salt_pine(seed):
    pads = [((.55, -.05, 2.15), (.72, .66, .34)), ((-.22, -.36, 1.55), (.56, .50, .26)), ((.62, .42, 1.42), (.55, .50, .24)), ((-.12, .42, 1.92), (.52, .48, .26)), ((.20, -.05, 2.62), (.42, .40, .26)), ((-.30, .10, 1.02), (.46, .42, .20)), ((.55, -.42, 1.02), (.44, .42, .20))]
    b, H, *_ = pine(seed, [(0, 0, -.25), (-.08, .05, .35), (.10, .12, .85), (.28, -.02, 1.35), (.20, .02, 1.95)], .072, pads, 260, .095, 1050, 22, .135, .0105, .72, (5, .30, 0.), .5, .15, di=1.7, dk=.15)
    return res(b, hulls=[box_hull(-.08, .10, -.05, .13, 0, 1.2)], view=dict(TV, fill=.84), close=dict(at=(.3, 0, 1.6), dist=1.7), notes="2.9 m high, green almost to the ground, trunk already bent twice. First plant on dunes and rock shelves; three to five together make a wind break for a hut.")

def y_spruce(seed):
    b = FBuf(); T, R, BR, n = spruce_form(b, seed, 3.9, .062, .98, .22, gap=.205, sag=.40, lift=.30, nl=.075, nw=.0145, nn=28, pw=.92, ntw=.066, moss=.2)
    return res(b, hulls=[[(r * math.cos(a), r * math.sin(a), z) for r, z in ((.42, .25), (.10, 2.4)) for a in np.arange(8) * np.pi / 4]], view=dict(TV, fill=.9), close=dict(at=(0, 0, 1.8), dist=2.), notes=f"4.2 m high, a full cone from 0.2 m above the ground, 2 m wide at the foot. {n} needle twigs. Pairs beside a door, rows as a screen.")

def espalier(seed):
    """Fruit tree trained flat on wires."""
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, [(0, 0, -.25), (.01, .0, .6), (-.01, .0, 1.25), (.0, .0, 1.92)], .02, 16); limb(b, T, np.linspace(.040, .020, 16), BARK_OAK, seed, root_flare(.5, .12, 4, 1, .25), moss=.35, rough=.12, tip="dead_brown"); pos, d, sh = [], [], []; tiers = (.66, 1.10, 1.54, 1.90); K = []
    for s in (-1, 1): post(b, (s * 1.46, .03, -.45), (s * 1.45, .03, 2.10), .042, .038, key_seed(seed, "p", s)); post(b, (s * 1.46 + s * .55, .03, -.10), (s * 1.47, .03, 1.45), .024, .022, key_seed(seed, "q", s))
    for z in tiers: limb(b, [(-1.46, .012, z), (0, .012, z - .008), (1.46, .012, z)], .0022, ATLAS, 5, seg=4, cell=CELL["twig"], k_sp=2, sp=(.3, .6)); [rope_turns(b, (s * 1.455, .03, z), Z, .041, 2, key_seed(seed, z, s), .004) for s in (-1, 1)]
    for i, z in enumerate(tiers):
        for s in (-1, 1):
            L = 1.34 - .07 * i + g.uniform(-.05, .05); q = path(key_seed(seed, i, s), [(0, 0, z - .16), (s * .10, -.004, z - .05), (s * .30, -.006, z - .006), (s * L, -.004, z + .012)], .012, 20); rr = np.linspace(.019 - .002 * i, .006, 20); limb(b, q, rr, BARK_OAK, key_seed(seed, "a", i, s), moss=.3, rough=.14, k_sp=2.4, sway=(0, .12))
            for x in np.arange(.14, .985, .072): c = on(q, x); v = nrm(A([s * g.uniform(-.2, .4), g.uniform(-.8, .45), g.uniform(.35, 1.)])); l = g.uniform(.05, .13); limb(b, [c, c + v * l * .6, c + v * l], [.0055, .0045, .003], BARK_OAK, key_seed(seed, i, s, round(x, 3)), k_sp=8, sp=(.02, .06), rough=.15); pos.append(c + v * l); d.append(v + g.normal(0, .4, 3)); sh.append(g.uniform(.02, .3)); K.append((c, v, l))
            [rope_turns(b, on(q, x), X, .018, 2, key_seed(seed, "t", i, s, x), .0028) for x in (.36, .80)]
    sprigs(b, A(pos), A(d), 8, .10, .092, .054, ("orchard",), seed + 4, ((0, .25, 1.2), (1.5, .3, 1.0)), LEAF4, A(sh), .45, g.random(len(pos)), droop=.2, stem=.0020)
    for k, j in enumerate(g.choice(len(K), 34, replace=False)): c, v, l = K[j]; q = c + v * l * .8; e = q - UP * .035 + A([0, -.03, 0]); spikes(b, q[None], e[None], .0020, CELL["stalk_green"], .1, .4, .4, k); ball(b, e - UP * .028, g.uniform(.030, .037), "fruit_red" if k % 3 == 0 else "fruit_gold", key_seed(seed, "f", k), 2, .94, .22, sway=.4)
    return res(b, hulls=[box_hull(-1.5, 1.5, -.10, .10, 0, 2.05)], view=dict(az=-104, fill=.86, eye=1.5), close=dict(at=(.5, 0, 1.15), dist=1.5, az=-100), pivot="foot of the stem at ground level; the frame runs along X, fruit side is -Y", connections=[("frame_end_L", (-1.46, .03, 0), (-1, 0, 0)), ("frame_end_R", (1.46, .03, 0), (1, 0, 0))], notes="Compact form of an orchard tree: trained flat on four wires between two stakes, 3 m wide, 2.1 m high, only 0.45 m deep, 34 fruits. Stands 0.25 m in front of a sunny garden wall or free as a fruit fence; frames join post to post every 2.92 m.")

def y_pollard(seed):
    b, H, T, R = pollard_form(seed, [(0, 0, -.3), (.01, .01, 1.0), (-.01, .02, 2.0), (0, .01, 2.45)], .066, .052, [(0, 0, .02)], 17, (.55, 1.0), .0085, .110, 10, .14, 1.15, .105, flare=.35, roots=(0, 0), cr=(A([0, 0, 2.75]), A([.9, .9, .8])), sp_leaf=.10)
    for s in (-1, 1): post(b, (s * .30, 0, -.5), (s * .29, 0, 1.72), .034, .031, key_seed(seed, "p", s))
    limb(b, [(-.36, .035, 1.58), (0, .037, 1.585), (.36, .035, 1.58)], [.026, .027, .025], TIMBER, seed + 5, tip="rings", base_cap=True, rough=.06, grime=.4); [rope_turns(b, (s * .295, .015, 1.58), (0, .3, 1), .040, 3, key_seed(seed, "r", s), .006) for s in (-1, 1)]; t = np.linspace(0, 4 * np.pi, 49); c = at_z(T, 1.60); limb(b, np.stack([c[0] + np.cos(t) * .068, .018 + np.sin(t) * .070, 1.60 + t * .0016 - .01], 1), .0065, ATLAS, 4, seg=5, cell=CELL["dead_tan"], k_sp=2.5, sp=(.01, .04))
    return res(b, hulls=[box_hull(-.33, .33, -.06, .08, 0, 1.75)] + H[1:], view=dict(TV, fill=.92), close=dict(at=(0, 0, 1.75), dist=1.6), notes="Street tree in its first years: one cut head at 2.5 m, seventeen shoots, held by two stakes, a cross bar and rope. 3.5 m high, crown 1.9 m wide. Needs a tree pit of 0.8 m with room for the stakes (0.7 m along X).")

def y_low_spreader(seed):
    b = FBuf(); c, R = A([.05, 0, 1.95]), A([2.25, 2.1, .72]); H = []
    for k in range(3):                                                          # three stems from one stool share one flat crown
        a = .5 + k * 2.094; h = unit(a); cs = cos_side = h; t = path(key_seed(seed, k), [h * .06 - UP * .2, h * .16 + UP * .35, h * .42 + UP * .85, h * .78 + UP * 1.22], .04); w = (lambda p, h=h: np.where((p - [.05, 0, 0]) @ h > -.02 * 0 + .12 * np.linalg.norm(p[:, :2], axis=1), ellipsoid(c, R, 1.35)(p), -1.)); q = crown_tree(key_seed(seed, "t", k), t, .062, w, (c - R, c + R), 420, .12, (c - [0, 0, .9], (2.25, 2.1, 1.3)), LEAF2, 520, 12, .112, .072, ("shrub", "orchard"), bias=(h[0] * .05, h[1] * .05, -.03), di=1.7, dk=.21, wig=.09, gap=.74, moss=.4, roots=2, spr=.20, rleaf=.013, light=.35, inertia=.45, reach=2.6, stem=.0032, flare=.3); b.merge(q[0]); H += q[1]
    return res(b, hulls=H or [box_hull(-.25, .25, -.25, .25, 0, 1.)], view=dict(TV, fill=.84), notes="Three stems from one root, one flat crown 4.5 m across and only 2.6 m high. Grown people duck under it, children do not. For small yards, over a bench, on low garden walls.")

def y_snag(seed):
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, [(0, 0, -.3), (.03, 0, .8), (.10, .04, 1.7), (.12, .06, 2.25)], .04); s = np.linspace(0, 1, len(T)); R = np.interp(s, [0, .1, .6, 1], [.27, .245, .215, .19]); hole = lambda s_, th: 1 - .62 * np.exp(-(((th - 4.4 + np.pi) % (2 * np.pi) - np.pi) / .36) ** 2 - ((s_ - 1.72) / .13) ** 2)      # nest hole
    J = jag(seed + 8, 7, .0); limb(b, T, R, TIMBER, seed, lambda s_, th: root_flare(.6, .3, 5, 2, .3)(s_, th) * hole(s_, th), rough=.08, k_sp=.45, seg=30, tip="open", moss=.12, grime=.45); bark_shell(b, T, R, seed + 1, lambda q: .55 - .55 * q); surface_roots(b, .25, seed + 2, 6, .55, TIMBER, .5); splinters(b, T[-1], R[-1], T[-1] - T[-2], seed + 3, 17, (.25, 1.0)); ring = T[-1] + A([unit(a) for a in np.arange(20) * 2 * np.pi / 20]) * R[-1]; end_cap(b, ring + UP * .01, UP, "dead_brown", 5)
    dead_limb(b, at_z(T, 1.35), unit(1.0, .35), .95, .062, seed + 6, forks=2, stub=False); dead_limb(b, at_z(T, 1.95), unit(3.5, .5), .38, .055, seed + 7, forks=0, stub=True)
    for k, (z, a) in enumerate(((.55, 2.5), (.72, 2.2), (.95, 2.45), (1.10, 5.6))): o = unit(a); bracket(b, at_z(T, z) + o * np.interp(z, T[:, 2], R) * .97, o, .085 + .02 * (k % 2), .026, key_seed(seed, "br", k))
    q = T[-1] + A([.05, -.03, .02]); [blob(b, (g.uniform(-.7, .7), g.uniform(-.7, .7), .0), (.09, .05, .03), TIMBER, key_seed(seed, "ch", k), 2, .3, 2.) for k in range(6)]
    return res(b, hulls=hulls(T, R, np.arange(len(T)), .05, 1.3), view=dict(TV, fill=.86, eye=1.5), close=dict(at=(.06, -.1, 1.7), dist=1.4, az=-108), notes="Short dead trunk, 3 m with its splinters: snapped off by a storm, nest hole at 1.45 m on the -Y side, one long bare branch, four shelf fungi. Beside paths and in hedges, where ORRA-0169 would be too tall.")

def y_willow(seed):
    b, H, *_ = willow_form(seed, [(0, 0, -.3), (.04, 0, .7), (.02, .05, 1.45), (.08, .02, 1.95)], .088, .062, (.08, 0, 2.85), (1.15, 1.1, .95), 330, .115, 190, (.7, 1.75), (.35, 1.0), .22, 1.7, 1.95, .1, 230, .105, .042, .45, 2.35, roots=(4, .35))
    return res(b, hulls=H or hulls(A([(0, 0, 0), (.02, .02, 1.), (.08, .02, 1.95)]), A([.085, .075, .06]), np.arange(3), .02, 1.), view=dict(TV, fill=.86), notes="Upright young willow, 3.9 m high, curtain 2.6 m wide that ends 0.4 to 1.0 m above the ground. Grows from a cut stake: put it in rows along a ditch or a quay basin.")

def y_wetland(seed):
    c, R = A([0, 0, .60]), A([.72, .70, .70]); b = shrub_from(seed, multi_stem(None, seed, 6, .55, 1.05, .011, BARK_PALE), BARK_PALE, (c, R), (.070, .028, ("willow", "shrub"), LEAF4, 7), 5, (.14, .32), 4, .2, .11); g = np.random.default_rng(seed + 5)
    for k in range(26):                                                         # catkins on the shoot ends
        q = A([g.uniform(-.5, .5), g.uniform(-.5, .5), 0]); q[2] = .55 + .55 * g.random(); 
    p, a = disc(seed + 6, 60, .30); blades(b, p - UP * .01, a, g.uniform(.05, .5, 60), g.uniform(.2, .9, 60), g.uniform(.18, .42, 60), .007, CELL["grass_river"], seed + 7, seg=3); blob(b, (0, 0, -.03), (.20, .19, .07), MOSS, seed, 3, .3, 2)
    return res(b, view=dict(az=-128, fill=.86, eye=1.1), close=dict(at=(0, 0, .6), dist=1.1), pivot="centre of the root stool at ground level", notes="Six thin stems, 1.1 m high, with river grass at the foot. First growth on new silt banks. Sink it up to 0.1 m. No collision.")

def y_dwarf(seed):
    b = FBuf(); g = np.random.default_rng(seed); n = 330; a = g.uniform(0, 6.283, n); u = np.sqrt(g.random(n)); el = np.arccos(np.clip(1 - u ** 2 * .98, 0, 1)); d = np.stack([np.cos(a) * np.sin(el), np.sin(a) * np.sin(el), np.cos(el)], 1); lump = 1 + .13 * noise3(d * 2.2, seed % 97); e = d * lump[:, None] * [.36, .34, .40] + [0, 0, .05]; o = e * .30 + [0, 0, .02]                       # dense ball, needles on every ray
    f = g.random(n); [limb(b, [o[i], (o[i] + e[i]) / 2 + g.normal(0, .015, 3), e[i]], [.0045, .0035, .0018], BARK_PINE, key_seed(seed, i), seg=3, sway=(.05, .3), phase=f[i], k_sp=40, sp=(.08, .2)) for i in range(n)]
    pos = np.concatenate([o + (e - o) * x for x in (.62, .84, 1.)]); dd = np.concatenate([d + g.normal(0, .25, (n, 3)) for _ in range(3)]); sh = np.concatenate([np.full(n, s) for s in (.75, .35, .06)]); needles(b, pos, dd, 18, .036, .0062, "needle_dwarf", seed + 2, along=.045, spread=1., crown=((0, 0, 0), (.4, .4, .4)), shade=sh, sway=.3, phase=np.tile(f, 3)); limb(b, [(0, 0, -.12), (0, 0, .02), (.02, 0, .16)], [.032, .028, .018], BARK_PINE, seed, moss=.3)
    return res(b, hulls=[[(.30 * math.cos(q), .29 * math.sin(q), z) for z in (0, .30) for q in np.arange(8) * np.pi / 4]], view=dict(az=-128, fill=.95, eye=.9), close=dict(at=(0, 0, .28), dist=.8), pivot="centre of the plant at ground level", notes="Tight cushion 0.5 m high and 0.8 m wide, blue-green. Rock gardens, roof edges, cracks in stone. Turn it freely: no two sides are alike.")

def y_pale(seed):
    b = FBuf(); H = []
    for k, (a, h, r0, ox) in enumerate(((.7, 5.1, .062, 0.), (3.6, 3.7, .045, .02))):
        v = unit(a); T = path(key_seed(seed, k), [v * .05 - UP * .3, v * .10 + UP * .5, v * .36 + UP * h * .5, v * .46 + UP * (h - .5)], .04, 26); lay = [(h * f, w) for f, w in ((.36, .85), (.50, 1.05), (.64, .95), (.78, .74), (.92, .42))]; top = v * .42
        env = lambda p, lay=lay, top=top: np.max([np.where(np.abs(p[:, 2] - z - .10 * (rr := np.hypot(p[:, 0] - top[0], p[:, 1] - top[1]))) < .12, R - rr, -1) for z, R in lay], 0)
        q = crown_tree(key_seed(seed, "t", k), T, r0, env, (top + [-1.2, -1.2, h * .3], top + [1.2, 1.2, h]), 620 if k == 0 else 460, .11, (top + UP * h * .62, A([1.25, 1.25, h * .42])), LEAF8, 420 if k == 0 else 300, 6, .102, .072, ("pale",), bark=BARK_PALE, bias=(0, 0, -.03), di=.8, dk=.18, e=2.2, wig=.03, moss=.35, roots=2, flare=.4, spr=.17, rleaf=.012, inertia=.5, droop=.18, rough=.03, outw=.8, light=.05, stem=.0028); b.merge(q[0]); H += q[1]
    return res(b, hulls=H or [box_hull(-.1, .1, -.1, .1, 0, 2.)], view=dict(TV, fill=.84), notes="Two pale stems from one root, 5.2 and 3.8 m high, leaves in flat layers. Understorey tree for the dark side of hills and for lanes that never get sun.")

def y_sunward(seed):
    root = path(seed, [(0, 0, -.3), (.03, 0, .7), (.18, .02, 1.5), (.52, .03, 2.1)], .04); c, R = A([1.05, 0, 2.75]), A([1.55, 1.15, 1.05]); env = lambda p: np.where(p[:, 0] > -.10 + .25 * (p[:, 2] - 1.8), ellipsoid(c, R, 1.5, .1)(p), -1)
    b, H, P, par, r, st = crown_tree(seed, root, .085, env, (c - R, c + R), 760, .115, (c - [.5, 0, .3], R), LEAF2, 980, 13, .112, .072, ("orchard", "oak_b"), bias=(.22, -.06, .02), di=1.5, dk=.21, wig=.05, gap=.7, moss=.7, roots=4, spr=.20, light=.55, rleaf=.013, probs=(.65, .35), stem=.0032, flare=.5, lobes=4); dead_limb(b, at_z(root, 1.15), (-1, .25, .2), .32, .018, seed + 8, BARK_OAK, 1, moss=.9)
    return res(b, hulls=H, view=dict(TV, az=-98, fill=.84), notes="Turn local +X to the fixed sun. 3.9 m high; the whole crown hangs 2.5 m out on the light side, the back is a bare mossy stem. On house corners and at the mouth of a dark lane.")

def y_fruit_spur(seed):
    b = FBuf(); g = np.random.default_rng(seed); M = path(seed, [(0, 0, 0), (.16, .01, -.02), (.36, -.01, -.12), (.52, .0, -.30)], .02, 12); limb(b, M, np.linspace(.0105, .003, 12), BARK_OAK, seed, moss=.2, rough=.14, base_cap=True, sway=(0, .4)); pos, d = [], []
    for k in range(6): x = .22 + .74 * k / 5; c = on(M, x); v = nrm(A([.5, (1 if k % 2 else -1) * .8, g.uniform(-.2, .45)])); L = g.uniform(.05, .13); limb(b, [c, c + v * L * .5, c + v * L], [.0045, .0035, .002], BARK_OAK, key_seed(seed, k), k_sp=10, sp=(.03, .08), sway=(.2, .5)); pos += [c + v * L * .6, c + v * L]; d += [v + g.normal(0, .3, 3), v + UP * .2]
    fr = on(M, .86)
    for k in range(5): a = k * GOLD; q = on(M, .72 + .05 * k); e = q + unit(a) * .034 - UP * (.050 + .034 * (k % 3)); spikes(b, q[None], e[None], .0022, CELL["stalk_green"], .1, .6, .4, k); ball(b, e - UP * .031, .036 + .003 * (k % 2), "fruit_red" if k in (1, 4) else "fruit_gold", key_seed(seed, "f", k), 3, .94, .25)
    sprigs(b, A(pos), A(d), 5, .075, .092, .052, ("orchard",), seed + 4, (A([.3, 0, -.5]), (.5, .4, .5)), LEAF8, .10, .55, .4, stem=.0018, droop=.3)
    return res(b, view=dict(az=-100, ground=False, refs=False, fill=1.6, eye=-.05), close=dict(at=(.38, 0, -.22), dist=.55), pivot="cut end of the twig, +X = growing direction; the fruit hangs 0.4 m lower", notes="Short hanging twig with a cluster of five fruits. Fills the lower rim of ORRA-0166, hangs over garden walls, lies in a basket. The larger 1.5 m branch is ORRA-0175.")

def y_fallen(seed):
    b = FBuf(); g = np.random.default_rng(seed); br = A([.55, .02, .13])
    for k, (p0, p1, r0, r1) in enumerate((((-1.95, -.10, .115), (.52, .04, .135), .105, .082), ((.66, .10, .10), (2.30, .62, .085), .078, .045))):         # broken in two over a stone
        T = path(key_seed(seed, k), [p0, (A(p0) + A(p1)) / 2 + (0, .02, -.02), p1], .03, 15); R = np.linspace(r0, r1, 15); limb(b, T, R, BARK_PALE, key_seed(seed, "l", k), rough=.06, moss=.55, grime=.5, k_sp=1.4, seg=16, tip="open"); v = nrm(T[-1] - T[-2]); rim = lambda c, v, r: c + A([(np.cross(v, UP) * math.cos(a) + np.cross(np.cross(v, UP), v) * math.sin(a)) * r for a in np.arange(16) * np.pi / 8]); end_cap(b, rim(T[-1], v, r1 * .98), v, "dead_brown", 3); end_cap(b, rim(T[0], v, r0 * .98), -v, "rings" if k == 0 else "dead_brown", 4)
        if k == 0: splinters(b, T[-1], r1, v, seed + 2, 11, (.05, .22))
        else: splinters(b, T[0], r0, -v, seed + 3, 11, (.05, .20)); H1 = hulls(T, R, np.arange(15), .02, 1.7, 1., -.02)
        if k == 0: H0 = hulls(T, R, np.arange(15), .02, 1.3, 1., -.02)
        for q in range(4 + 3 * k): x = g.uniform(.25, .97); c = on(T, x); w = nrm(A([.55, g.choice([-1, 1]) * g.uniform(.4, 1.), g.uniform(.15, 1.)])); L = g.uniform(.12, .75) * (.5 + .5 * k); limb(b, [c, c + w * L * .5, c + w * L + UP * .02], [.024, .015, .005], BARK_PALE, key_seed(seed, k, q), rough=.08, tip="dead_brown" if L < .35 else "point")
    blob(b, (.60, .06, .02), (.22, .17, .11), LIME, seed + 5, 3, .16, 2., moss=.5); [bracket(b, on(A([(-1.95, -.10, .115), (.52, .04, .135)], float), x) + (0, -.093, .02), (0, -1, 0), g.uniform(.035, .06), .014, key_seed(seed, "f", x)) for x in (.22, .27, .33, .40, .62)]; [blob(b, on(A([(-1.95, -.10, .20), (.52, .04, .21)], float), x), (.13, .06, .028), MOSS, key_seed(seed, "m", x), 3, .3, 2.4) for x in (.15, .45, .55, .80)]
    return res(b, hulls=H0 + H1, view=dict(az=-126, fill=.62, eye=1.9), close=dict(at=(.55, 0, .15), dist=1.2, az=-105, pitch=16), pivot="middle of the thicker piece's end at ground level, trunk lies along X", notes="Thin pale trunk, 4.3 m long, snapped over a stone into two pieces. 0.25 m high: the player steps over it without a jump. The thick log is ORRA-0176.")

def y_roots(seed):
    """Bank edge: roots come out of the top soil and hang down a bank of 1.2 m."""
    b = FBuf(); g = np.random.default_rng(seed); hs = []; limb(b, [(0, .55, -.15), (0, .55, .05), (.01, .54, .20), (0, .54, .30)], [.25, .23, .20, .18], BARK_OAK, seed + 1, lambda s, th: 1 + .10 * np.cos(4 * th + 1) * np.exp(-s * 2), moss=.5, rough=.10, k_sp=.3, seg=22, tip="dark_core")
    for k in range(9):
        a = -np.pi / 2 + (k - 4) * .34 + g.normal(0, .07); h = unit(a); e = .55 / max(.25, -h[1]); e = min(e, 1.25); L = g.uniform(.45, 1.25) if abs(k - 4) < 4 else .35; c = A([0, .55, 0]); p = path(key_seed(seed, k), [c + h * .10 + UP * .20, c + h * .30 + UP * .10, c + h * e * .85 + UP * .035, c + h * (e + .06) - UP * .05, c + h * (e + .10 + .05 * g.random()) - UP * (.12 + L * .45), c + h * (e + .02) + A([g.normal(0, .10), .05, -.12 - L])], .035, 26); r0 = g.uniform(.030, .055); rr = np.interp(np.linspace(0, 1, 26), [0, .5, 1], [r0, r0 * .7, .006]); limb(b, p, rr, BARK_OAK, key_seed(seed, "r", k), moss=.55, rough=.14, grime=.5, k_sp=2.2, sp=(.04, .12)); hs += hulls(p, rr, np.arange(16), .024, .5, 1., -9) if k % 2 == 0 else []
        for q in range(7): x = g.uniform(.42, .97); c1 = on(p, x); v = nrm(A([g.normal(0, .7), -.25 * g.random(), -1.])); l = g.uniform(.12, .45); limb(b, path(key_seed(seed, k, q), [c1, c1 + v * l * .5 + (g.normal(0, .03), .01, 0), c1 + v * l], .02, 6), np.linspace(.0065, .0015, 6), BARK_OAK, key_seed(seed, "h", k, q), seg=4, k_sp=20, sp=(.05, .12), grime=.6, sway=(0, .25))
    return res(b, hulls=hs + [[(.2 * math.cos(q), .55 + .2 * math.sin(q), z) for z in (-.05, .28) for q in np.arange(8) * np.pi / 4]], view=dict(az=-108, ground=False, refs=False, fill=1.0, eye=.4), close=dict(at=(.1, -.05, -.2), dist=1.3, az=-100), pivot="edge of the bank: ground level z = 0, bank face y = 0 looks to -Y", notes="One-sided roots for the edge of a bank, 2 m wide: nine roots cross the top soil and hang up to 1.3 m down the face. Stand a tree with a trunk radius of 0.15 to 0.20 m on the crown 0.55 m behind the edge (its dark top is meant to be covered). Open ground all round: ORRA-0177.")

def y_stump(seed):
    """Low cut stump that sprouts again."""
    b = FBuf(); g = np.random.default_rng(seed); T = A([(0, 0, -.25), (0, 0, 0), (.0, .01, .12), (.01, .01, .24)], float); R = [.25, .235, .20, .19]; limb(b, T, R, BARK_OAK, seed, lambda s, th: root_flare(.6, .12, 5, 1.3, .25)(s, th) * (1 + .03 * np.cos(3 * th + 1)), moss=.7, rough=.08, k_sp=.2, seg=30, tip="open", grime=.5); ring = b.V[-1][-30:].copy(); ring[:, 2] += 0; end_cap(b, ring, UP, "rings", seed, .1, .006); surface_roots(b, .24, seed + 1, 6, .42, BARK_OAK, .7); pos, d, ph, sh = [], [], [], []
    for k in range(19):
        a = k * GOLD + g.normal(0, .2); o = unit(a); p0 = o * .185 + UP * g.uniform(.14, .23); L = g.uniform(.55, 1.45); v = nrm(o * .32 + UP + g.normal(0, .10, 3)); q = path(key_seed(seed, k), [p0, p0 + o * .06 + UP * .08, p0 + v * L * .55, p0 + v * L], .03, 8); f = g.random(); limb(b, q, np.linspace(.0095, .0025, 8), BARK_OAK, key_seed(seed, "s", k), moss=0, k_sp=14, sp=(.10, .25), sway=(.05, .6), phase=f)
        for u in range(max(4, int(L / .085))): x = .22 + .78 * (u + .5) / max(4, int(L / .085)); pos.append(on(q, x)); d.append(nrm(v * .5 + g.normal(0, .55, 3))); ph.append(f); sh.append(.45 * (1 - x))
    sprigs(b, A(pos), A(d), 7, .10, .110, .070, ("oak_a", "orchard"), seed + 4, (A([0, 0, .5]), A([.8, .8, 1.1])), LEAF4, A(sh), .55, A(ph), droop=.22, stem=.0020); [bracket(b, unit(a) * .215 + UP * z, unit(a), .055, .016, key_seed(seed, "f", a)) for a, z in ((4.0, .10), (4.25, .14), (4.5, .09))]
    return res(b, hulls=[[(.21 * math.cos(q), .21 * math.sin(q), z) for z in (0, .24) for q in np.arange(8) * np.pi / 4]], view=dict(az=-120, fill=.86, eye=1.2), close=dict(at=(0, 0, .3), dist=1.2, az=-118, pitch=22), notes="Cut close to the ground (0.24 m) and sprouting again: nineteen new shoots up to 1.6 m high. For coppice woods and cleared plots. Only the stump blocks the player.")

def y_birch(seed):
    b = FBuf(); H = []
    for k, (a, h, r0) in enumerate(((.4, 5.2, .046), (2.6, 4.5, .040), (4.6, 3.6, .034))):
        v = unit(a); T = path(key_seed(seed, k), [v * .07 - UP * .25, v * .14 + UP * .8, v * .42 + UP * h * .55, v * .80 + UP * h], .06, 26); c, R = v * .52 + UP * h * .66, A([.70, .68, h * .36]); env = lambda p, c=c, R=R: ellipsoid(c, R, c[2] - R[2] * .9)(p)
        q = crown_tree(key_seed(seed, "t", k), T, r0, env, (c - R, c + R), 230, .125, (c, R), LEAF2, 330, 11, .066, .052, ("birch",), bark=BARK_PALE, bias=(0, 0, .30), di=1.0, dk=.23, e=2.0, tipr=.0028, wig=.02, moss=.25, roots=2, flare=.4, spr=.24, rleaf=.009, hang=1.1, droop=.1, rough=.02, inertia=.5, gap=.8, stem=.0024); b.merge(q[0])
    return res(b, hulls=[box_hull(-.16, .16, -.16, .16, 0, 1.2)], view=dict(TV, fill=1.0), notes="Three thin stems from one root that lean apart, 5.3 m high. Very open: use it where the far shore must stay visible. Trunks 7 to 9 cm.")

def low_hedge(seed):
    b = hedge_form(seed, .235, .06, .86, 760, 120, 9, .046, .30, .035, .013)
    return res(b, hulls=[box_hull(0, 2, -.22, .22, 0, .84)], module=(2, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], pivot="centre line of the hedge at ground level, start of the 2 m module", view=dict(az=-115, fill=.86, eye=1.4), close=dict(at=(1., -.2, .6), dist=1.1), notes="Clipped garden hedge, 2 m module along X, 0.88 m high, 0.55 m deep, small leaves, flat top. Edges beds and front gardens; the player can jump it. Joins the taller ORRA-0180 behind a gate post.")
