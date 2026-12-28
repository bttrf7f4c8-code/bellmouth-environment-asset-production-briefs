"""ORRA-1161 to 1180: old, broad, broken and propped trees, big dead wood, overgrown hedge."""
from tree_base import *

def cavity(th0, s0, ws, wt=.40, depth=.72):
    """Radius factor of a rotten hole in a trunk: th0 = side (angle), s0 = distance from the limb start, ws = half height, wt = half width in radians."""
    return lambda s, th: 1 - depth * np.exp(-(((th - th0 + np.pi) % (2 * np.pi) - np.pi) / wt) ** 4 - ((s - s0) / ws) ** 4)
def both(*f): return lambda s, th: np.prod([q(s, th) for q in f], 0)
def crutch(b, foot, top, r, seed):
    """Forked timber prop under a heavy limb. top = underside of the limb."""
    foot, top = A(foot, float), A(top, float); v = nrm(top - foot); k = top - v * .16; post(b, foot - v * .25, k, r, r * .85, seed); sd = nrm(np.cross(v, X if abs(v[0]) < .7 else Y))
    for s in (-1, 1): limb(b, [k - v * .10, k + sd * s * r * .8 + v * .04, k + sd * s * r * 1.9 + v * .22], [r * .75, r * .66, r * .52], TIMBER, key_seed(seed, s), rough=.08, tip="rings", moss=.2, grime=.45)
def props(b, P, r, par, seed, n, zr=(1.2, 2.8), rr=(.05, .16), far=1.8, sep=1.6):
    """Put n crutches under long heavy limbs; returns their hulls."""
    q = np.hypot(P[:, 0], P[:, 1]); c = np.nonzero((r > rr[0]) & (r < rr[1]) & (P[:, 2] > zr[0]) & (P[:, 2] < zr[1]) & (q > far) & (np.abs(nrm(P - P[np.maximum(par, 0)])[:, 2]) < .55))[0]; c = c[np.argsort(-q[c])]; out, H = [], []
    for i in c:
        if len(out) >= n: break
        if all(np.linalg.norm(P[i, :2] - P[j, :2]) > sep for j in out):
            out.append(i); t = P[i] - UP * r[i] * .9; f = t * [1.06, 1.06, 0]; crutch(b, f, t, .055, key_seed(seed, len(out))); H.append([tuple(np.where(np.arange(3) < 2, (f if z == 0 else t)[:3] + [dx, dy, 0], z)) for z in (0, float(t[2])) for dx in (-.055, .055) for dy in (-.055, .055)])
    return H
def stag(b, P, r, par, seed, n, zmin, rr=(.03, .12), L=(1.0, 2.2), out=None):
    """Bare dead limbs that stand out of a living crown."""
    g = np.random.default_rng(seed); c = np.nonzero((r > rr[0]) & (r < rr[1]) & (P[:, 2] > zmin) & (par >= 0))[0]
    for k, i in enumerate(g.choice(c, min(n, len(c)), replace=False)): v = nrm(P[i] - P[par[i]] + UP * .5 + (0 if out is None else A(out))); dead_limb(b, P[i], v, g.uniform(*L), r[i] * .75, key_seed(seed, k), forks=4, moss=.05)

def o_coastal_oak(seed):
    """Long lying crown, one elbow on the ground."""
    root = path(seed, [(0, 0, -.35), (.10, .04, .45), (.55, .12, 1.0), (1.35, .15, 1.5)], .06); c, R = A([3.7, .3, 2.7]), A([5.0, 3.3, 2.2]); g = np.random.default_rng(seed + 50)
    env = lambda p: np.where((p[:, 2] < 1.15 + .62 * np.clip(p[:, 0] + 1.0, 0, 12) ** .80 + .35 * noise3(p * .7, 5)) & (p[:, 2] > 1.15 + .05 * p[:, 0]), 1 - np.linalg.norm((p - c) / R, axis=1), -1.)
    lie = path(seed + 7, [(1.5, -.5, 1.15), (2.7, -1.5, .62), (4.1, -2.4, .30), (5.4, -3.1, .34), (6.6, -3.5, .85)], .10, 60); att = lie[g.integers(0, 60, 210)] + g.normal(0, .13, (210, 3)); tuf = cloud(seed + 8, 260, ellipsoid((6.3, -3.4, 1.05), (1.35, 1.05, .75)), (4.9, -4.5, .3), (7.7, -2.3, 1.9)); att = np.concatenate([att, tuf])
    b, H, P, par, r, st = crown_tree(seed, root, .43, env, (c - R, c + R), 2500, .19, (c - [.4, 0, .7], R), LEAF2, 3100, 13, .118, .074, ("oak_a", "oak_b"), bias=(.15, 0, .02), di=2.2, dk=.35, wig=.13, gap=.74, moss=.75, spr=.27, roots=8, rleaf=.022, probs=(.6, .4), att=att, rough=.11, reach=2.4, shape=both(root_flare(.6, .4, 6, 1., .35), cavity(3.6, 1.05, .28, .34, .5)))
    stag(b, P, r, par, seed + 60, 4, 2.4, L=(.8, 1.6), out=(-.6, 0, .4)); thorn_knots(b, root, np.linspace(.40, .30, len(root)), seed + 61, 4, (.4, 1.3), (.09, .16))
    return res(b, hulls=H, view=dict(TV, az=-100, fill=.80), close=dict(at=(1.2, -.3, 1.2), dist=3.6), notes="Very old wind-shaped oak, 9 m long and 5 m high: the wind blows along +X. One heavy limb lies on the ground at x = 4 to 5.5 m, y = -2.5 m and can be sat on. A place mark on an open headland: one per map section, not a filler.")

def o_broad_oak(seed):
    root = path(seed, [(0, 0, -.4), (.05, 0, .8), (.0, .08, 1.7), (.06, .10, 2.4)], .06); c, R = A([.2, 0, 5.6]), A([7.4, 7.0, 4.5])
    b, H, P, par, r, st = crown_tree(seed, root, .86, ellipsoid(c, R, 2.5, .30), (c - R, c + R), 2900, .32, (c - [0, 0, 1.4], R), LEAF2, 3900, 14, .200, .132, ("oak_a", "oak_b", "dead_tan"), bias=(.02, 0, -.05), di=4.2, dk=.62, wig=.22, gap=.72, moss=.75, roots=11, spr=.52, rleaf=.032, probs=(.58, .37, .05), tipr=.0065, reach=1.9, rough=.11, shape=both(root_flare(.55, .55, 7, 1., .4), cavity(4.35, 1.05, .62, .36, .74)))
    stag(b, P, r, par, seed + 60, 7, 7.0, (.04, .14), (1.4, 2.8)); thorn_knots(b, root, np.linspace(.86, .74, len(root)), seed + 61, 7, (.7, 2.2), (.16, .30)); H = H[:26]
    return res(b, hulls=H, view=dict(TV, az=-112, fill=.76), close=dict(at=(0, -.6, 1.2), dist=4.2, az=-105), notes="Oak of many hundred years: trunk 1.7 m thick with a rotten hole at the foot (on the -Y side), crown 15 m wide, 11 m high to the leaves, dead grey branches above them. One in the whole town, on its own ground. ORRA-0162 is the same kind in its prime.")

def o_sapling(seed):
    """Overgrown pole stage: forked low, broad."""
    root = path(seed, [(0, 0, -.25), (.03, .01, .5), (.0, .03, 1.05)], .03); c, R = A([.05, 0, 2.75]), A([1.75, 1.6, 1.55])
    b, H, P, par, r, st = crown_tree(seed, root, .080, ellipsoid(c, R, 1.15, .1), (c - R, c + R), 520, .13, (c - [0, 0, .5], R), LEAF_OAK, 430, 6, .135, .086, ("oak_a", "oak_b"), bias=(0, 0, .08), di=1.7, dk=.30, wig=.07, gap=.66, moss=.35, roots=4, spr=.22, rleaf=.014, light=.3, flare=.5, reach=2.2, lobes=4)
    return res(b, hulls=H, view=dict(TV, fill=.84), close=dict(at=(-.3, -.6, 2.1), dist=1.8), notes="Young oak that grew in the open: forks at 1 m, crown 3.4 m wide and 4.3 m high with real lobed leaves for close views. Next step after ORRA-0163; one or two at a field gate.")

def o_salt_pine(seed):
    pads = [((3.4, -.4, 7.0), (2.6, 2.3, .62)), ((.3, -2.2, 6.1), (2.2, 1.9, .55)), ((-1.9, .5, 6.9), (2.0, 1.9, .55)), ((1.2, 1.9, 7.6), (2.3, 2.0, .60)), ((5.0, 1.5, 5.7), (1.7, 1.5, .45)), ((-1.2, -2.0, 7.7), (1.6, 1.5, .5)), ((1.4, -.2, 8.5), (2.1, 1.9, .55)), ((4.3, -2.2, 5.1), (1.3, 1.2, .38))]
    b, H, P, par, r, st = pine(seed, [(0, 0, -.35), (-.20, .12, .8), (.25, .45, 2.0), (1.05, .15, 3.1), (.95, -.35, 4.2), (1.45, -.15, 5.1)], .40, pads, 62, .25, 3300, 22, .200, .0165, 4.4, (11, 1.9, .10), .7, .35, .24, di=5., dk=.40, hullr=.10)
    stag(b, P, r, par, seed + 60, 4, 3.4, (.03, .14), (.9, 1.9), (0, 0, -.3)); g = np.random.default_rng(seed + 61)
    for k, (z, a, L) in enumerate(((2.3, 3.6, .55), (3.2, 5.4, .8), (3.9, 1.2, .5))): dead_limb(b, at_z(P[:len(P)][:40][np.argsort(P[:40, 2])], z), unit(a, .1), L, .07, key_seed(seed, "st", k), forks=0, stub=True)
    return res(b, hulls=H, view=dict(TV, fill=.80), close=dict(at=(0, 0, .5), dist=3.8, pitch=14), notes="Old pine with an open crown of eight flat pads, 10 m across and 10 m high, roots standing free of the washed-out ground. Trunk bends twice; the lowest pads start at 4.8 m. Above the harbour, on rock shelves, beside the pump house.")

def o_spruce(seed):
    b = FBuf(); T, R, BR, n = spruce_form(b, seed, 15.8, .36, 2.75, .85, gap=.52, sag=.80, lift=.30, ntw=.155, nl=.150, nw=.0290, nn=26, pw=.74, m0=6, moss=.7, tier=.04); g = np.random.default_rng(seed + 40); T2, R2, B2, n2 = spruce_form(b, seed + 1, 13.7, .105, .95, 9.6, trunk=[at_z(T, 8.6), at_z(T, 9.2) + A([.35, .10, 0]), (.62, .16, 11.2), (.58, .10, 13.7)], gap=.50, sag=.5, lift=.3, ntw=.13, nl=.140, nw=.027, nn=24, pw=.8, roots=False, m0=5)
    p0, p1, w = [], [], []                                                       # beard lichen on the lower boughs
    for p, f, h in BR:
        if h < .55:
            for x in g.uniform(.25, .92, 7): c = on(p, x); L = g.uniform(.12, .42); [(p0.append(c + g.normal(0, .02, 3)), p1.append(c + A([g.normal(0, .05), g.normal(0, .05), -L * g.uniform(.6, 1.)])), w.append(g.uniform(.003, .007))) for _ in range(4)]
    spikes(b, A(p0), A(p1), A(w), CELL["lichen_grey"], .25, .6, g.random(len(p0)), seed + 41)
    for k in range(5): z = 1.0 + k * .16; dead_limb(b, at_z(T, z * .55 + .1), unit(k * 2.2, -.05), g.uniform(.3, .7), .022, key_seed(seed, "d", k), forks=1, up=0.)
    return res(b, hulls=hulls(T, R, np.arange(len(T)), .09, 2.4), view=dict(TV, fill=.95), close=dict(at=(.9, -1.0, 1.7), dist=3.2), notes=f"16 m high with a second top from 9 m, lower boughs 5.5 m across and touching the ground, grey beard lichen. {n + n2} needle twigs. Behind the last houses and on the ridge: it stands above the roofs.")

def o_orchard(seed):
    root = path(seed, [(0, 0, -.3), (.10, .03, .45), (.38, .05, 1.0), (.70, .0, 1.4)], .05); c, R = A([.95, 0, 2.95]), A([3.35, 3.0, 1.65]); vase = lambda p: np.where((np.hypot(p[:, 0] - .8, p[:, 1]) > .75 * np.clip(p[:, 2] - 1.8, 0, 1)) & (p[:, 2] > 1.55), 1 - np.linalg.norm((p - c) / R, axis=1), -1)
    b, H, P, par, r, st = crown_tree(seed, root, .275, vase, (c - R, c + R), 1700, .16, (c - [0, 0, .7], R), LEAF2, 2100, 12, .104, .062, ("orchard",), bias=(0, 0, .0), di=2.2, dk=.32, wig=.13, gap=.74, moss=.8, roots=7, spr=.22, lobes=4, rleaf=.016, rough=.13, reach=1.9, shape=both(root_flare(.5, .28, 4, 1., .3), cavity(4.5, 1.0, .20, .42, .66))); g = np.random.default_rng(seed + 8); H += props(b, P, r, par, seed + 9, 2, (1.5, 2.4), (.035, .12), 1.7); thorn_knots(b, root, np.linspace(.26, .20, len(root)), seed + 61, 5, (.35, 1.25), (.07, .13))
    i = g.choice(np.nonzero((r < .013) & (P[:, 2] > 1.7) & (np.linalg.norm((P - c) / R, axis=1) > .55))[0], 120, replace=False); q = P[i] - UP * g.uniform(.05, .10, len(i))[:, None]; spikes(b, P[i], q, .0022, CELL["stalk_green"], .2, .7, .5, seed); [ball(b, p - UP * .03, g.uniform(.028, .037), "fruit_gold" if k % 3 else "fruit_red", key_seed(seed, "f", k), 2, .94, .22) for k, p in enumerate(q)]
    for k in range(17): a, d = g.uniform(0, 6.283), g.uniform(.6, 2.9); ball(b, A([.9 + math.cos(a) * d, math.sin(a) * d, .030]), g.uniform(.028, .035), "fruit_red" if k % 2 else "fruit_gold", key_seed(seed, "g", k), 2, .92, .22, sway=0.)
    return res(b, hulls=H, view=dict(TV, fill=.80), close=dict(at=(.5, -.2, 1.1), dist=2.6), notes="Old fruit tree that leans towards +X: knotted trunk 0.55 m thick with a hollow, crown 6.6 m wide, 4.5 m high, two heavy limbs held up by forked timber props, 120 fruits and 17 windfalls. The middle of a farm yard or an old garden.")

def o_pollard(seed):
    heads = [(.2, 1.05, .75), (1.5, .95, .95), (2.7, 1.10, .60), (3.9, .90, 1.0), (5.1, 1.05, .70), (0, 0, .30)]
    b, H, T, R = pollard_form(seed, [(0, 0, -.35), (.04, .03, 1.0), (-.03, .06, 1.9), (.02, .02, 2.35)], .50, .43, heads, 13, (1.7, 3.1), .034, .150, 11, .24, 1.25, .30, flare=.55, roots=(8, .9), cr=(A([0, 0, 4.4]), A([2.9, 2.9, 2.4])), sp_leaf=.17, bow=.12, kr=.42); thorn_knots(b, T, R, seed + 61, 9, (.5, 2.2), (.12, .24)); end_cap(b, T[-1] + A([unit(a) for a in np.arange(20) * 2 * np.pi / 20]) * R[-1] * .98, UP, "dark_core", 5, .6)
    return res(b, hulls=H, view=dict(TV, fill=.86), close=dict(at=(0, -.2, 2.6), dist=3.0), notes="Street tree pruned for a hundred years and then left for eight: trunk 1 m thick, six huge knuckles, straight poles up to 3 m long. 7 m high, crown 6 m wide. For the main square; give it 1.6 m of open ground. The regular street tree is ORRA-0167.")

def o_low_spreader(seed):
    root = path(seed, [(0, 0, -.35), (.06, .05, .6), (.22, -.05, 1.35)], .06); c, R = A([.3, 0, 2.95]), A([6.9, 6.2, 1.45])
    b, H, P, par, r, st = crown_tree(seed, root, .56, ellipsoid(c, R, 1.9, .18), (c - R, c + R), 3100, .27, (c - [0, 0, 2.0], (6.9, 6.2, 2.9)), LEAF2, 3700, 13, .165, .106, ("shrub", "orchard"), bias=(0, 0, -.07), di=3.6, dk=.50, wig=.24, gap=.76, moss=.75, roots=10, spr=.34, inertia=.5, rleaf=.026, light=.35, reach=1.9, rough=.11, shape=both(root_flare(.6, .4, 6, 1., .35), cavity(2.2, 1.15, .30, .40, .55))); H = H[:24] + props(b, P, r, par, seed + 9, 5, (1.4, 2.5), (.06, .22), 3.0, 2.6); thorn_knots(b, root, np.linspace(.55, .48, len(root)), seed + 61, 5, (.4, 1.2), (.12, .2))
    return res(b, hulls=H, view=dict(TV, fill=.74), close=dict(at=(0, 0, 1.5), dist=3.2, az=-100, pitch=-4), notes="Meeting tree: flat roof of leaves 13 m across, only 4.8 m high, trunk over 1 m thick, long limbs on timber props. Benches fit under it (clear height 1.7 m near the trunk). Needs a square of at least 15 m.")

def o_snag(seed):
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, [(0, 0, -.35), (.05, 0, 1.4), (-.04, .10, 2.9), (.06, .12, 3.9)], .06); R = np.interp(np.linspace(0, 1, len(T)), [0, .1, .7, 1], [.72, .64, .55, .50]); limb(b, T, R, TIMBER, seed, both(root_flare(.6, .45, 7, 2, .35), cavity(4.45, 1.45, .80, .42, .72), cavity(1.2, 3.1, .22, .30, .5)), rough=.11, k_sp=.8, seg=40, tip="dead_brown", moss=.15, grime=.45); bark_shell(b, T[:len(T) * 2 // 3], R[:len(T) * 2 // 3], seed + 1, lambda q: .14 - .16 * q); surface_roots(b, .62, seed + 2, 10, 1.7, TIMBER, .5); H = hulls(T, R, np.arange(len(T)), .05, 1.4)
    for k, (a, L, up, r0, z) in enumerate(((.3, 4.6, 1.5, .33, 3.7), (3.3, 3.9, 1.9, .30, 3.75), (1.9, 2.6, .9, .20, 3.2), (4.9, 1.1, .3, .22, 3.0))):
        c = at_z(T, z); h = unit(a); p = path(key_seed(seed, k), [c - h * .1, c + h * L * .25 + UP * up * L * .16, c + h * L * .48 + UP * up * L * .42, c + h * L * (.70 if up > 1 else 1.) + UP * up * L * .72], .22, 18); rr = np.linspace(r0, r0 * (.22 if L > 2 else .7), 18); limb(b, p, rr, TIMBER, key_seed(seed, "b", k), rough=.12, tip="dead_brown", sway=(0, .03), k_sp=1.4); splinters(b, p[-1], rr[-1], p[-1] - p[-2], key_seed(seed, "s", k), 9, (.08, .45)); H += hulls(p, rr, np.arange(18), .10, 1.5)
        for q in range(5 if L > 2 else 0): x = g.uniform(.25, .97); v = nrm(h * g.uniform(.1, 1.) + A([-h[1], h[0], 0]) * g.choice([-1, 1]) * g.uniform(.3, 1.) + UP * g.uniform(.1, 1.)); dead_limb(b, on(p, x), v, g.uniform(.6, 1.9), rr[int(x * 17)] * .45, key_seed(seed, k, q), forks=3)
    for k, (z, a) in enumerate(((.9, 2.8), (1.15, 2.5), (1.5, 2.9), (2.1, 5.9), (2.3, 6.2))): o = unit(a); bracket(b, at_z(T, z) + o * np.interp(z, T[:, 2], R) * .96, o, .17 + .03 * (k % 2), .045, key_seed(seed, "br", k))
    [blob(b, unit(a) * q + UP * .0, (.22, .18, .09), MOSS, key_seed(seed, "m", a), 3, .3, 2) for a, q in ((.5, .9), (1.4, 1.0), (2.6, .95), (3.8, 1.05), (5.6, .9))]
    return res(b, hulls=H, view=dict(TV, az=-105, fill=1.02), close=dict(at=(0, -.6, 1.3), dist=3.6, az=-100), notes="Dead giant, 9 m high: trunk 1.3 m thick with an opening at the foot on the -Y side (a child fits in; the hull closes it, change the hull if the player should enter), two forked grey limbs. No leaves. Seen against the low sun it is a landmark.")

def o_willow(seed):
    b, H, P, par, r, st = willow_form(seed, [(0, 0, -.4), (.10, 0, .6), (.05, .06, 1.35)], .66, .56, (.25, 0, 5.0), (4.0, 3.8, 2.5), 1150, .28, 640, (1.8, 4.0), (.45, 1.5), .58, 4.2, 3.0, .22, 700, .150, .080, .55, 3.3, bias=(0, 0, .04), roots=(11, 1.4), shape=both(root_flare(.55, .45, 6, 1., .4), cavity(4.4, 1.05, .42, .34, .7)))
    stag(b, P, r, par, seed + 60, 3, 4.6, (.05, .16), (.8, 1.7))
    return res(b, hulls=H, view=dict(TV, az=-110, fill=.82), close=dict(at=(0, -.4, 1.2), dist=3.6, az=-105), notes="Old willow that split low into several heavy limbs: trunk 1.3 m thick, crown 9 m across, 7.5 m high, curtain down to 0.5 to 1.5 m above the ground on all sides. A room of its own at a pond or river bend; the player walks in through the hanging twigs.")

def o_wetland(seed):
    st = []; g = np.random.default_rng(seed)
    for k in range(27): a = k * GOLD; h = unit(a); L = g.uniform(2.4, 3.5); q = .22 + .42 * math.sqrt((k + .5) / 27); s = g.uniform(.7, 1.7) * (.4 + q); st.append((path(key_seed(seed, k), [h * q - UP * .12, h * (q + s * .16) + UP * L * .38, h * (q + s * .52) + UP * L * .76, h * (q + s) + UP * L * (1. - .08 * s)], .08, 16), .030 * g.uniform(.7, 1.15), h, g.random()))
    c, R = A([0, 0, 1.75]), A([2.2, 2.15, 2.0]); b = shrub_from(seed, st, BARK_PALE, (c, R), (.096, .042, ("shrub", "willow"), LEAF2, 11), 12, (.35, .9), 5, .5, .19); [blob(b, unit(k * GOLD) * g.uniform(.1, .8) - UP * .02, (.26, .22, .10), MOSS, key_seed(seed, "m", k), 3, .3, 2) for k in range(12)]
    for k in range(5): h = unit(k * 1.3 + .5); dead_limb(b, h * .35, nrm(h * .5 + UP), g.uniform(1.2, 2.2), .020, key_seed(seed, "d", k), BARK_PALE, 3)
    return res(b, hulls=[[(.75 * math.cos(q), .75 * math.sin(q), z) for z in (0, .9) for q in np.arange(8) * np.pi / 4]], view=dict(az=-128, fill=.78), pivot="centre of the root stool at ground level", notes="Old thicket of 27 stems on a 1.5 m stool, 3.6 m high and 4.5 m wide. Makes the wall of a wet path. The stool blocks the player, the outer stems do not.")

def o_dwarf(seed):
    """Creeping mat with a bleached dead arm."""
    b = FBuf(); g = np.random.default_rng(seed); c, R = A([.25, 0, .5]), A([2.5, 2.1, .95]); pos, d, sh, ph = [], [], [], []
    for k in range(23):
        a = k * GOLD + g.normal(0, .15); h = unit(a); L = g.uniform(1.2, 2.15) * (1.15 if math.cos(a) > 0 else .85); hi = g.uniform(.15, .55) if k < 17 else g.uniform(.8, 1.25); p = path(key_seed(seed, k), [-UP * .1 + h * .05, h * L * .25 + UP * .16 * hi, h * L * .60 + UP * .30 * hi, h * L * (1.05 - hi * .30) + UP * (.95 * hi)], .10, 16); p[:, 2] = np.maximum(p[:, 2], .04 * (np.arange(16) > 1)); f = g.random(); limb(b, p, np.linspace(.070, .008, 16), BARK_PINE, key_seed(seed, "l", k), moss=.5, sway=(0, .3), phase=f, rough=.14)
        for u in range(42):
            x = g.uniform(.18, 1.) ** .75; q = on(p, x); v = nrm(g.normal(size=3) * [1, 1, .45] + UP * .75 + h * .3); l = g.uniform(.14, .34) * (1.2 - .5 * x); limb(b, [q, q + v * l * .6, q + v * l + UP * .03], [.008, .005, .0025], BARK_PINE, key_seed(seed, k, u), seg=3, sway=(.2, .5), phase=f, k_sp=40, sp=(.1, .22))
            for y in (.4, .75, 1.): w = q + v * l * y; pos.append(w); d.append(nrm(v * .8 + UP * .25 + g.normal(0, .3, 3))); sh.append(np.clip(.95 - np.linalg.norm((w - c) / R), .02, .75)); ph.append(f)
    needles(b, A(pos), A(d), 15, .058, .0102, "needle_dwarf", seed + 2, along=.075, spread=1., crown=(c, R), shade=A(sh), sway=.45, phase=A(ph)); dead_limb(b, A([-.10, .05, .05]), (-.55, -.35, .62), 1.75, .085, seed + 7, forks=7, moss=.05); dead_limb(b, A([.10, -.05, .05]), (.25, .75, .5), 1.1, .055, seed + 8, forks=4, moss=.05); [blob(b, (x, y, -.02), (s, s * .8, s * .55), LIME, key_seed(seed, x), 3, .17, 1.6, moss=.5) for x, y, s in ((-.55, -.30, .30), (.42, .55, .24), (.30, -.62, .18))]
    return res(b, hulls=[[(.55 * math.cos(q), .5 * math.sin(q), z) for z in (0, .55) for q in np.arange(8) * np.pi / 4]], view=dict(az=-128, fill=.78), close=dict(at=(-.4, -.3, .7), dist=2.2), pivot="centre of the root stool at ground level", notes="Old creeping conifer, 3.8 m wide and 1.7 m high, grown round three stones, with two bleached dead arms. For the upper hillside; up to 25 degrees of slope if it is sunk 0.15 m.")

def o_pale(seed):
    H0 = 13.2; T = path(seed, [(0, 0, -.35), (.10, .03, 3.), (-.05, .15, 7.), (.12, .05, H0 - .8)], .10, 40); lay = [(3.9, 3.3), (5.2, 3.7), (6.6, 3.5), (8.1, 3.1), (9.6, 2.5), (11.1, 1.8), (12.5, 1.0)]
    def env(p): rr = np.hypot(p[:, 0], p[:, 1]); a = np.arctan2(p[:, 1], p[:, 0]); return np.max([np.where(np.abs(p[:, 2] - z - .10 * rr) < .20, R * (1 + .22 * np.sin(a * 2 + z * 1.9)) - rr, -1) for z, R in lay], 0)
    c, R = A([0, 0, 8.]), A([3.9, 3.9, 5.6]); b, H, P, par, r, st = crown_tree(seed, T, .36, env, ((-4.4, -4.4, 3.4), (4.4, 4.4, 13.4)), 2600, .25, (c, R), LEAF4, 1650, 7, .160, .114, ("pale",), bark=BARK_PALE, bias=(0, 0, -.05), di=1.9, dk=.42, e=2.2, wig=.11, moss=.65, roots=8, flare=.55, spr=.30, rleaf=.022, inertia=.5, droop=.18, rough=.05, outw=.8, light=.05, reach=2.1); thorn_knots(b, T, np.linspace(.35, .1, len(T)), seed + 61, 6, (.8, 3.6), (.08, .15)); g = np.random.default_rng(seed)
    for k in range(5): z = g.uniform(1.6, 3.6); a = g.uniform(2.6, 4.6); o = unit(a); bracket(b, at_z(T, z) + o * np.interp(z, T[:, 2], np.linspace(.36, .06, len(T))) * .97, o, .12, .035, key_seed(seed, "f", k)); 
    return res(b, hulls=H[:22], view=dict(TV, fill=.86), close=dict(at=(0, 0, 1.9), dist=2.8, pitch=-6), notes="13.5 m high, seven broad flat layers up to 7.5 m across, thick white trunk with old branch scars. Stands behind buildings on the dark side: the bark catches what little sky light there is.")

def o_sunward(seed):
    root = path(seed, [(0, 0, -.4), (.18, 0, 1.0), (.75, .04, 2.1), (1.65, .05, 3.0)], .07); c, R = A([4.3, 0, 5.2]), A([5.3, 4.2, 2.9]); env = lambda p: np.where((p[:, 0] > .3 + .20 * (p[:, 2] - 3)) & (p[:, 2] < 7.9 - .22 * np.clip(p[:, 0] - 4, 0, 9) ** 1.2), ellipsoid(c, R, 2.7, .25)(p), -1)
    b, H, P, par, r, st = crown_tree(seed, root, .56, env, (c - R, c + R), 2700, .26, (c - [1.6, 0, .6], R), LEAF2, 3300, 13, .165, .105, ("orchard", "oak_b"), bias=(.18, -.05, -.02), di=3.4, dk=.50, wig=.17, gap=.74, moss=.95, roots=10, spr=.34, light=.55, rleaf=.026, probs=(.65, .35), rough=.10, reach=1.8, shape=root_flare(.65, .42, 6, 1., .4)); H = H[:24] + props(b, P, r, par, seed + 9, 1, (2., 3.6), (.07, .22), 4.0)
    for k, (z, L, a) in enumerate(((1.1, .9, 3.0), (1.7, 1.5, 3.4), (2.3, 1.1, 2.7), (2.7, 1.7, 3.2))): dead_limb(b, at_z(root, z), unit(a, .15), L, .085 - .01 * k, key_seed(seed, "d", k), BARK_OAK, 3, moss=.95)
    return res(b, hulls=H, view=dict(TV, az=-98, fill=.80), close=dict(at=(.4, -.2, 1.4), dist=3.6), notes="Turn local +X to the fixed sun. Old tree, 8.3 m high, that leans and reaches 9.5 m towards the light, held by one timber prop; the dark side is all moss and dead stubs. Over a street mouth or a terrace wall.")

def o_bough(seed):
    b = FBuf(); g = np.random.default_rng(seed); M = path(seed, [(0, 0, 0), (.7, .04, .18), (1.6, -.05, .20), (2.7, .05, -.10)], .08, 24); arms = [(M, .044, .008)]; pos, d = [], []; n = 0
    for x, a, L, r0 in ((.26, .75, 1.25, .026), (.40, -.80, 1.45, .027), (.58, .60, .95, .019), (.70, -.65, .85, .016)): c = on(M, x); v = A([math.cos(a), math.sin(a), 0]); arms.append((path(key_seed(seed, x), [c, c + v * L * .4 + UP * .07, c + v * L * .75 + UP * .02, c + v * L - UP * .16], .05, 16), r0, .005))
    for j, (p, r0, r1) in enumerate(arms):
        limb(b, p, np.linspace(r0, r1, len(p)), BARK_OAK, key_seed(seed, j), moss=.45, rough=.14, base_cap=j == 0, sway=(.02 + .1 * (j > 0), .4)); Lp = np.linalg.norm(np.diff(p, axis=0), axis=1).sum(); m = int(Lp / .125); t = nrm(p[-1] - p[0]); sd = np.cross(UP, t)
        for k in range(m):
            x = .18 + .81 * k / max(1, m - 1); c = on(p, x); v = nrm(t * .6 + sd * (1 if k % 2 else -1) * .8 + UP * g.uniform(-.15, .5)); L = g.uniform(.16, .40) * (1.15 - .4 * x); e = c + v * L; limb(b, [c, c + v * L * .5 + UP * .02, e], [.0075, .005, .0025], BARK_OAK, key_seed(seed, "t", j, k), k_sp=10, sp=(.04, .1), sway=(.2, .5))
            for y in (.4, .75, 1.): pos.append(c + (e - c) * y); d.append(nrm(v + g.normal(0, .35, 3)))
            for y in g.uniform(.3, 1., 1 if (k + j) % 3 else 2): q = c + (e - c) * y; s = q - UP * g.uniform(.035, .06) + g.normal(0, .008, 3); spikes(b, q[None], s[None], .0022, CELL["stalk_green"], .1, .6, .4, k); ball(b, s - UP * .028, g.uniform(.030, .038), "fruit_red" if g.random() < .45 else "fruit_gold", key_seed(seed, "f", n), 2, .93, .25); n += 1
    sprigs(b, A(pos), A(d), 5, .09, .094, .053, ("orchard",), seed + 4, (A([1.5, 0, -.6]), (1.6, 1.3, .8)), LEAF4, .12, .55, .4, stem=.002, droop=.25)
    return res(b, view=dict(az=-100, ground=False, refs=False, fill=.98, eye=.7), close=dict(at=(1.5, 0, .02), dist=1.4), pivot="cut end of the bough, +X = growing direction", notes=f"Broad bough 2.9 m long with four side arms and {n} fruits. Push the cut end into the trunk of ORRA-0166 or 1166, or let it lean over a wall 2.5 m high. The single branch is ORRA-0175.")

def o_fallen(seed):
    b = FBuf(); g = np.random.default_rng(seed); T = path(seed, [(-4.6, 0, .95), (-2.6, .06, .74), (.8, -.10, .60), (3.4, .05, .46), (5.4, .30, .40)], .08); s = np.linspace(0, 1, len(T)); R = np.interp(s, [0, .12, .6, 1], [.66, .56, .46, .26]); limb(b, T, R, TIMBER, seed, rough=.12, k_sp=.8, tip="dead_brown", moss=0, grime=.6, seg=30); bark_shell(b, T, R, seed + 2, lambda q: .34 - .05 * q, moss=0, off=.03); splinters(b, T[-1], R[-1], T[-1] - T[-2], seed + 3, 16, (.10, .6)); ax = nrm(T[0] - T[2]); H = hulls(T, R, np.arange(len(T)), .05, 1.8)
    e1 = nrm(np.cross(UP, ax)); e2 = np.cross(ax, e1); c0 = T[0] + ax * .10                                     # root plate that tipped up with the tree
    blob(b, c0 + ax * .05, (.30, 1.02, .95), MOSS, seed + 4, 4, .22, 1.8, R=np.stack([ax, e1, e2], 1), spin=False, grime=1., facet=.0); blob(b, c0 + ax * .22, (.30, .98, .92), TIMBER, seed + 5, 4, .26, 2.2, R=np.stack([ax, e1, e2], 1), spin=False, grime=1.)
    for k in range(24):
        a = k * GOLD; h = e1 * math.cos(a) + e2 * math.sin(a); L = g.uniform(1.15, 2.05); p = path(key_seed(seed, "r", k), [c0 + h * .15, c0 + h * L * .45 + ax * g.uniform(.05, .22), c0 + h * L * .78 + ax * g.uniform(.1, .45), c0 + h * L + ax * g.uniform(.0, .7) - UP * .12], .10, 13); p[:, 2] = np.maximum(p[:, 2], .03); r0 = g.uniform(.07, .17); rr = r0 * np.linspace(1, .10, 13) ** .8; limb(b, p, rr, BARK_OAK, key_seed(seed, "rl", k), rough=.14, grime=.7, moss=.3, k_sp=2.)
        for q in range(4): x = g.uniform(.35, .95); v = nrm(h * .6 + g.normal(0, .6, 3)); l = g.uniform(.12, .5); limb(b, path(key_seed(seed, k, q), [on(p, x), on(p, x) + v * l * .5, on(p, x) + v * l - UP * .08], .03, 6), np.linspace(.013, .003, 6), BARK_OAK, key_seed(seed, "rf", k, q), k_sp=12, sp=(.06, .15), grime=.7)
    H.append([tuple(c0 + e1 * math.cos(q) * 1.25 + (e2 * math.sin(q) * 1.2) * 1. + ax * w) for w in (-.2, .55) for q in np.arange(8) * np.pi / 4]); H[-1] = [(x, y, max(z, 0.)) for x, y, z in H[-1]]
    b.paint(lambda V, K: np.c_[K[:, 0] + .35 * sstep(.2, -.02, V[:, 2]), np.clip(K[:, 1] + 1.25 * sstep(.62, .95, V[:, 2] + .12 * noise3(V * 1.8, 5) - np.interp(V[:, 0], [-4.6, 5.4], [.35, -.35])) * (.5 + .8 * noise3(V * 1.1, 6)) * (np.abs(V[:, 0]) < 4.2), 0, 1), K[:, 2] + .3 * sstep(.25, 0, V[:, 2]), K[:, 3]])
    for k, (x, a, L, r0) in enumerate(((1.6, .7, 1.5, .15), (2.6, 2.4, 1.1, .12), (3.7, 1.2, 1.9, .11), (4.5, 2.1, 1.0, .08), (.2, 1.9, .5, .16))): dead_limb(b, at_x(T, x), (.55, math.cos(a), math.sin(a)), L, r0, key_seed(seed, "dl", k), forks=4 if L > .6 else 0, stub=L < .6, moss=.4)
    for k in range(13): x = -2.6 + k * .30 + g.normal(0, .08); c = at_x(T, x); z = g.uniform(-.05, .30); rr = np.interp(x, T[:, 0], R); bracket(b, c + (0, -math.sqrt(max(rr ** 2 - z ** 2, .01)), z), (0, -1, 0), g.uniform(.08, .18), .030, key_seed(seed, "f", k))
    for k in range(24): x = g.uniform(-4., 3.6); rr = np.interp(x, T[:, 0], R); blob(b, at_x(T, x) + UP * rr * .95 + (0, g.normal(0, .12), 0), (g.uniform(.14, .36), g.uniform(.10, .20), .06), MOSS, key_seed(seed, "m", k), 3, .3, 2.2)
    for k, (x, h) in enumerate(((-3.1, .85), (-1.6, 1.25), (.3, .6), (1.1, .95))):                              # seedlings that live on the trunk
        c = at_x(T, x) + UP * np.interp(x, T[:, 0], R) * .96; q = path(key_seed(seed, "sd", k), [c - UP * .1, c + UP * h * .5, c + UP * h + (.06, 0, 0)], .03, 8); limb(b, q, np.linspace(.010, .003, 8), BARK_OAK, k, sway=(0, .5), phase=k / 4); m = int(h * 13); t = np.linspace(.3, 1, m); pp = np.stack([np.interp(t, np.linspace(0, 1, 8), q[:, j]) for j in range(3)], 1); aa = np.arange(m) * GOLD; sprigs(b, pp, np.stack([np.cos(aa), np.sin(aa), 0 * aa + .5], 1), 5, .13, .10, .064, ("oak_a", "shrub"), key_seed(seed, "sp", k), (c + UP * h * .5, (.35, .35, h * .6)), LEAF4, .1, .5, k / 4, stem=.002)
    return res(b, hulls=H, view=dict(az=-146, fill=.80, eye=1.9), pivot="middle of the trunk at ground level, trunk lies along X, root plate at the -X end", close=dict(at=(-4.2, -.5, 1.0), dist=3.6, az=-125, pitch=12), notes="Uprooted giant, 11.5 m long: root plate 3 m high at the -X end, trunk 1.1 m thick, moss, shelf fungi and four young trees on its back. Closes a path; the player walks round it or over it at the thin end (0.7 m high). The short log is ORRA-0176.")
def at_x(T, x): return A([np.interp(x, T[:, 0], T[:, j]) for j in range(3)])

def o_roots(seed):
    b = FBuf(); g = np.random.default_rng(seed); hs = []; Q, _ = disc(seed, 1100, 4.6, .6); Q = Q[np.hypot(Q[:, 0], Q[:, 1]) > 1.2]; rel = lambda p: .08 * noise3(np.c_[p[:, :2] * .9, 0 * p[:, 0] + 3], 4) + .06 * noise3(np.c_[p[:, :2] * .5, 0 * p[:, 0]], 9)
    for k in range(10):
        a = k * 6.283 / 10 + g.normal(0, .12); h = unit(a); m = (nrm(Q) @ h) > math.cos(.38); r0 = g.uniform(.13, .22); knee = g.uniform(.15, .75) if k % 3 else g.uniform(.6, .95); start = [h * .25 + UP * (.75 + .3 * knee), h * .62 + UP * (.62 + .45 * knee), h * 1.05 + UP * (.40 + .40 * knee), h * 1.45 + UP * (.12 + .10 * knee)]; P, par = grow(key_seed(seed, k), Q[m], start, .20, 1.5, .33, h * .30, .5, .22, project=lambda p: np.c_[p[:, :2], .05 * (p[:, 2] > 0)]); r = radii(par, .012, r0, 2.1); q = np.hypot(P[:, 0], P[:, 1]); f = sstep(1.35, 1.95, q); z = r * .45 + rel(P) + .07 * noise3(P * 1.6 + k * 9, 6) * sstep(1.4, 2.4, q) - .20 * sstep(3.2, 4.8, q) - .02; P[:, 2] = P[:, 2] * (1 - f) + z * f; st = strands(par, r)
        for j, s in enumerate(st):
            rr = r[s].copy(); rr[0] = min(rr[0], rr[1] * 1.2) if j else rr[0]; rr[-1] *= .4
            if len(s) > 2: limb(b, P[s], rr, BARK_OAK, key_seed(seed, k, j), moss=.75 * min(1, rr.max() / .06), rough=.12, grime=.55, k_sp=1.8, sp=(.05, .3))
        hs += hulls(P, r, st[0], .07, .9, 1., -.08)
    limb(b, [(0, 0, .28), (0, 0, .75), (.02, 0, 1.15), (0, .02, 1.50)], [.42, .74, .70, .62], BARK_OAK, seed + 1, lambda s, th: 1 + .12 * np.cos(5 * th + 1) * np.exp(-s * 1.2), moss=.6, rough=.11, k_sp=.4, seg=36, tip="dark_core"); [blob(b, unit(a) * d - UP * .02, (.30, .24, .10), MOSS, key_seed(seed, "m", a), 3, .3, 1.8) for a, d in ((.4, 1.0), (1.5, 1.5), (2.4, .8), (3.3, 1.7), (4.2, 1.1), (5.4, 1.4))]
    return res(b, hulls=hs + [[(.62 * math.cos(q), .62 * math.sin(q), z) for z in (.5, 1.48) for q in np.arange(8) * np.pi / 4]], view=dict(az=-120, fill=.76, eye=1.7), pivot="centre of the root crown at ground level; the trunk seat is 1.5 m above it", close=dict(at=(-.9, -1.2, .4), dist=3.0), notes="Stilt roots of an old tree whose ground has washed away: crown 1.5 m above the soil, ten roots up to 0.4 m thick, 9 m across. Stand ORRA-1162 or 0162 on it with z = 1.45 m (seat radius 0.6 m, dark top is meant to be covered). A place to hide a chest or a child.")

def o_stump(seed):
    """Wide rotten stump with a hollow, ferns inside."""
    b = FBuf(); g = np.random.default_rng(seed); n = 56; th = np.arange(n) * 2 * np.pi / n; J = jag(seed + 3, 9, .30, 1.3); top = .62 + J(th) + .22 * np.cos(th - 2.4); fl = root_flare(.55, .30, 7, 1.3, 0.); rad = lambda z, t: (.80 - .10 * np.clip(z / .7, 0, 1.4)) * fl(z, t) * (1 + .05 * noise3(np.stack([np.cos(t) * 3, np.sin(t) * 3, z * 2.2], -1).reshape(-1, 3), 4).reshape(np.shape(t))); lev = np.r_[-.25, np.linspace(0, 1, 9)]
    def skin(fr, off, mat, flip, seedc, moss, grime):
        TT, LL = np.meshgrid(np.r_[th, 2 * np.pi], fr, indexing="ij"); zt = np.r_[top, top[:1]][:, None]; Zz = np.where(LL < 0, LL, LL * zt); rr = rad(np.maximum(Zz, 0), TT) - off(LL); V = np.stack([np.cos(TT) * rr, np.sin(TT) * rr, Zz], -1); k, m = V.shape[:2]; I = np.arange(k * m).reshape(k, m); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); U = np.stack([Zz / 1.0, TT * .8 / 1.0], -1).reshape(-1, 2); F = F[:, ::-1] if flip else F; W_ = V.reshape(-1, 3); K = np.stack([0 * W_[:, 0], np.clip(moss * (.6 - .7 * W_[:, 0] + .6 * noise3(W_ * 2.1, 7)), 0, 1), np.full(len(W_), grime), np.full(len(W_), .5)], 1); b.add(W_, F, U[F], K, mat); return V
    Vo = skin(lev, lambda f: 0 * f, BARK_OAK, False, 1, .85, .45); Vi = skin(np.linspace(0, 1, 7), lambda f: .10 + .13 * (1 - f) ** .8, TIMBER, True, 2, .25, .85); a_, c_ = Vo[:, -1], Vi[:, -1]; m = len(a_); V = np.r_[a_, c_]; j = np.arange(m - 1); F = np.stack([j, j + 1, j + 1 + m, j + m], 1); b.add(V, F, np.stack([V[:, 0], V[:, 1]], 1)[F], [0, .15, .5, .4], TIMBER); ground = Vi[:-1, 0].copy(); cc = np.r_[ground, [[0, 0, .10]]]; cc[:-1, 2] = .0; j = np.arange(n); F = np.stack([j, (j + 1) % n, np.full(n, n)], 1); b.add(cc, F, cell_uv(CELL["dead_brown"], np.full(F.shape, .5), A([[-.3, .3, 0.]])), [0, .4, .9, .3], ATLAS)
    n0 = len(b.F); surface_roots(b, .80, seed + 1, 10, 1.25, BARK_OAK, .8)
    for i in range(n0, len(b.F)):                                             # the roots begin in the wood of the wall, not in the hollow
        o = sum(map(len, b.V[:i])); f = np.where(b.F[i] < 0, b.F[i][:, :1], b.F[i]) - o; c = b.V[i][f].mean(1); keep = np.hypot(c[:, 0], c[:, 1]) > rad(np.maximum(c[:, 2], 0), np.arctan2(c[:, 1], c[:, 0])) - .05
        b.F[i], b.U[i], b.M[i] = b.F[i][keep], b.U[i][keep], b.M[i][keep]
    [splinters(b, A([math.cos(t) * .60, math.sin(t) * .60, float(np.interp(t, th, top)) - .03]), .055, (0, 0, 1), key_seed(seed, "s", t), 4, (.05, .24)) for t in np.linspace(.2, 6.1, 13)]
    for k in range(3):                                                          # ferns in the rotten middle
        t = FBuf(); q0 = unit(k * 2.1 + .4) * .22 + UP * .08
        for i in range(8): a = i * GOLD + k; L = g.uniform(.42, .78); q = arc((0, 0, 0), a, g.uniform(.15, .55), g.uniform(.8, 1.3), L, 12, 1.5); limb(t, q, np.linspace(.004, .001, 12), ATLAS, key_seed(seed, "fs", k, i), seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.07, .12), sway=(0, .8), phase=i / 8); m_ = 17; x = np.linspace(.17, .985, m_); p = np.stack([np.interp(x, np.linspace(0, 1, 12), q[:, j_]) for j_ in range(3)], 1); Tn = nrm(np.gradient(p, axis=0)); S = np.broadcast_to(A([-math.sin(a), math.cos(a), 0]), Tn.shape); N = nrm(np.cross(Tn, S)); N = N * np.sign(N[:, 2:] + 1e-9); w = .17 * np.sin(np.clip((x - .10) / .92, 0, 1) ** .62 * np.pi) ** .9 + .012; [leaves(t, p, nrm(S * sg + Tn * (.28 + .5 * x[:, None]) - N * .10), N, w, np.clip(w * .27, .010, .042), CELL["fern"], PINNA, .22, N * .4 + UP, .4, .2, .2 + .55 * x, i / 8, g.random(m_)) for sg in (-1, 1)]
        b.merge(t.xform(t=q0))
    for k in range(14): t = 3.7 + g.normal(0, .6); z = g.uniform(.12, .5); o = unit(t); bracket(b, o * float(rad(A(z), A(t))) * .98 + UP * z, o, g.uniform(.07, .17), .028, key_seed(seed, "f", k))
    for k in range(18): t = g.uniform(0, 6.283); q = g.uniform(.95, 1.35); blob(b, unit(t) * q + UP * .02, (.17, .14, .06), MOSS, key_seed(seed, "m", k), 3, .3, 2)
    H = [[(math.cos(t) * r_, math.sin(t) * r_, z) for t in (k * np.pi / 4, (k + 1) * np.pi / 4) for r_ in (.50, .78) for z in (0, .60)] for k in range(8)]
    return res(b, hulls=H, view=dict(az=-120, fill=.88, eye=1.6), close=dict(at=(0, 0, .5), dist=2.2, az=-118, pitch=30), notes="Rotten stump 1.6 m across, torn rim 0.5 to 1.1 m high, hollow with three ferns. The hull is a ring of eight pieces, so small things can lie inside. The fresh cut one is ORRA-0178.")

def o_birch(seed):
    b = FBuf(); H = []
    for k, (a, h, r0, lean) in enumerate(((.5, 12.4, .185, .9), (3.4, 10.2, .135, 1.5))):
        v = unit(a); T = path(key_seed(seed, k), [v * .10 - UP * .3, v * .20 + UP * 1.6, v * lean * .55 + UP * h * .5, v * lean + UP * (h - .6)], .09, 40); c, R = v * lean * .85 + UP * h * .64, A([2.2, 2.1, h * .37]); env = lambda p, c=c, R=R, v=v: ellipsoid(c, R, c[2] - R[2] * .95)(p)
        q = crown_tree(key_seed(seed, "t", k), T, r0, env, (c - R, c + R), 900 if k == 0 else 650, .21, (c, R), LEAF2, 1250 if k == 0 else 850, 13, .094, .074, ("birch",), bark=BARK_PALE, bias=(0, 0, .16), di=2.0, dk=.40, e=2.05, tipr=.0040, wig=.08, moss=.4, roots=5, flare=.5, spr=.42, rleaf=.014, hang=1.9, droop=.1, rough=.03, inertia=.5, gap=.8, stem=.0032, reach=2.2); b.merge(q[0]); H += q[1][:9]
    g = np.random.default_rng(seed + 5); [blob(b, unit(a) * .33 - UP * .02, (.16, .14, .07), MOSS, key_seed(seed, "m", a), 3, .3, 2) for a in (1.2, 2.3, 4.4, 5.5)]
    return res(b, hulls=H, view=dict(TV, fill=.96), notes="Two old stems from one root that lean apart, 12.5 m high, crown 6 m wide with long hanging twigs. Still open enough for the low sun to shine through. Single, on a rise.")

def o_hedge(seed):
    b = hedge_form(seed, .82, .62, 2.95, 1500, 400, 7, .088, .50, .17, .062, over=46, laid=True)
    return res(b, hulls=[box_hull(0, 2, -.72, .72, .0, 2.8)], module=(2, 0, 0), connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], pivot="centre line of the hedge at ground level, start of the 2 m module", view=dict(az=-115, fill=1.02), close=dict(at=(1., -.4, .45), dist=2.6, az=-105, pitch=8), notes="Old field hedge, 2 m module along X, 3 to 3.6 m high, 1.9 m deep: thick stems once cut half through and laid over, bare to 0.6 m, long uncut shoots on top. Full wind break and screen. Leaves pass both ends by up to 0.2 m on purpose. Joins ORRA-0180 at a gate post.")
