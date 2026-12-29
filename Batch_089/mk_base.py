"""Shared parts of the market goods in full stock, half sold and covered against the weather (ORRA-1861 to 2880): cloths with stripes that run on, trays, leaves, rain drops of canvas, pegs, stones.

Ground: z = 0; the customer stands at -Y (Unreal: +Y)."""
from ws_base import *
import food_base as fb
from food_base import (valance, roof_cloth, cover, on_cloth, umbrella, gourd, many, pile, in_rect, in_oval, straw_bed, punnet, weave_form, weave_box, wicker_lid, ice_bed, lay_fish, weed, split_fish, fish_bundle,
                       bundle, plait, peppers, fruit_string, catena, bread, ring_loaf, plaited, coin, mark, tally, slate, ang, weight, scoop, boulder, lampshade, strut, on_line, cheese, wedge, YELLOW, ICE, SMOKED, LENTIL, PEAS, KG, PK, XZY)
from orra_fittings import cabbage, lettuce, leeks, carrots, chard
from orra_market import fish, sack, heap
CAT = "Markets and food supplies"
VW = dict(step=(.20, .06, .06), r=.004, amp=.0003, chips=.0006, grime=.24)                       # varnished, cared for
MV = dict(az=-118, eye=1.45, fill=.80)
fcloth, fover, fcrate, flid, ffruit = fb.cloth, fb.over, fb.crate, fb.lid, fb.fruit
BUFF, SAGEP, ROSEP = tint_instance(PAPER, "Buff", (1.16, .98, .70), False), tint_instance(PAPER, "Sage", (.80, .98, .82), False), tint_instance(PAPER, "Rose", (1.18, .82, .72), False)
BEAN, DARKBEAN = tint_instance(GRAIN, "White", (1.42, 1.62, 1.95), False), tint_instance(GRAIN, "Dark", (.50, .34, .30), False)
M3 = lambda n, u: np.stack([unit(np.cross(u, n)), unit(np.cross(n, np.cross(u, n))), unit(n)], 1)                                # right, up, out of a sloping face with the normal n

# ------------------------------------------------------------------ parts used by several pieces
def bolt_roll(b, p, d, L, r, mat, seed, stick=.05):
    """Length of cloth rolled on a pole: p = lower end of the roll, d = direction; the loose end lies along it."""
    q = PBuf(); k = np.linspace(.30, 1, 5); prof = [(.012, 0)] + [(r * v, (.004 if i % 2 else 0)) for i, v in enumerate(k)] + [(r, L)] + [(r * v, L - (.004 if i % 2 else 0)) for i, v in list(enumerate(k))[::-1][1:]] + [(.012, L)]
    lathe(q, prof, n=26, mat=mat, seed=seed, closed=False, grime=.25); rod(q, (0, 0, -stick), (0, 0, L + stick), .0125, OILED, seed + 1, 12); a = np.linspace(.0, .55, 5); slab_grid(q, A([[((r + .0012 + .006 * v * v) * math.cos(t), (r + .0012 + .006 * v * v) * math.sin(t), z) for v, t in zip(np.linspace(0, 1, 5), a)] for z in np.linspace(.002, L - .002, 6)]), .0022, mat, seed + 2, grime=.25)
    return b.merge(q.xform(basis(unit(d)) @ rot("z", (seed % 60) / 10), A(p, float)))
def strap_weight(b, c, seed):
    """Cast weight with an eye on top, stands on the ground."""
    c = A(c, float); lathe(b, [(0, 0), (.066, 0), (.070, .005), (.070, .060), (.062, .070), (.034, .074), (.022, .086), (0, .088)], c, Z, 24, IRON, seed, closed=False, grime=.5); return loop(b, c + Z * .098, .0170, .0055, Y, IRON, seed + 1, 18, 7)
def root_bunch(b, p, d, kind, n, seed, r=.0155, H=.16, flat=.5):
    """Bunch of roots tied at p: tips along d, leaves the other way."""
    p, d = A(p, float), unit(d); e = unit(np.cross(d, Z + .01 * X)); f = np.cross(d, e); wrap(b, p, d, .014 if kind == "carrot" else .012, .0024, 3, .005, key_seed(seed, "w")); q = PBuf(); (carrots if kind == "carrot" else chard)(q, key_seed(seed, "g"), (0, 0, 0), H); b.merge(q.xform(basis(-d), p - d * .004))
    for j in range(n):
        u = (j - (n - 1) / 2) / max(1, (n - 1) / 2); w = (-1) ** j; k = unit(d + e * (.34 * u) + f * (flat * .22 * w)); fruit(b, p + k * (r * 9. if kind == "carrot" else r * 1.75), r * (1 - .06 * (j % 3)), kind, key_seed(seed, j), -k, 12, False, 1., kind != "carrot")
    return b
def fruit_rows(b, x0, x1, y0, y1, z, r, kind, seed, pitch=2.08, k=1.80, axis=Z, stem=True):
    """Fruit set out one by one in staggered rows on the level z."""
    g = np.random.default_rng(seed); n = int((x1 - x0) / (pitch * r)); m = int((y1 - y0 - 2 * r) / (k * r)) + 1; c = (x0 + x1) / 2
    for j in range(m):
        nn = n - (j % 2)
        for l in range(nn): ffruit(b, (c + (l - (nn - 1) / 2) * pitch * r, y0 + r + j * k * r, z + r * .92), r * g.uniform(.95, 1.02), kind, key_seed(seed, j, l), unit(A(axis, float) + g.normal(0, .16, 3)), 10, stem)
def rope_grip(b, c, n, seed, w=.12, drop=.05):
    """Rope handle through two holes of a box end; c = middle between the holes, n = outwards."""
    c, n = A(c, float), unit(n); t = unit(np.cross(Z, n)); tube(b, path(0, [c - t * w / 2 - n * .014, c - t * w / 2 + n * .010, c - t * w * .40 + n * .030 - Z * drop * .8, c + n * .036 - Z * drop, c + t * w * .40 + n * .030 - Z * drop * .8, c + t * w / 2 + n * .010, c + t * w / 2 - n * .014], 0, 25), .0062, ROPE, 8, seed); [blob(b, c + t * s * w / 2 - n * .016, (.011, .011, .011), ROPE, seed + 1 + (s > 0), 1, .12) for s in (-1, 1)]; return b
def paper_bag(b, c, w, d, H, seed, yaw=0., fold=True, mat=None):
    """Filled paper bag with a rolled top."""
    q = PBuf(); g = np.random.default_rng(seed); n = 40; zs = [0, .004, H * .25, H * .55, H * .80, H * .93, H]; ks = [.94, 1., 1.03, 1.02, .97, .97, .96]; fy = [1, 1, 1.04, 1.02, .80, .26, .16]; E = superell(1, 1, 7., n); o = g.uniform(-9, 9, 3); G = A([[(x * w / 2 * k, y * d / 2 * k * f, z) for x, y in E] for z, k, f in zip(zs, ks, fy)]); G = G + .006 * noise3(G.reshape(-1, 3) * 16 + o, seed % 50).reshape(len(zs), n)[..., None] * A([1, 1, 0]); m = mat or BUFF
    V = G.reshape(-1, 3); I = np.arange(len(V)).reshape(len(zs), n); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4); per = 2 * (w + d); U = np.stack([np.stack([((k % n) + a) / n * per, V[k, 2]], -1) for k, a in ((F[:, 0], 0), (F[:, 1] * 0 + F[:, 0], 1), (F[:, 3], 1), (F[:, 3], 0))], 1); q.add(V, F, U / TILE_M[m], np.tile([0., 0, .35, g.random()], (len(V), 1)), m)
    slab(q, E * A([w / 2 * .94, d / 2 * .94]), (A([0, 0, .0045]), X3), .004, m, seed + 1, .001); lathe(q, [(0, -w * .485), (.0085, -w * .485), (.0085, w * .485), (0, w * .485)], (0, 0, H + .003), X, 10, m, seed + 2, closed=False)
    return b.merge(q.xform(rot("z", yaw), A(c, float)))
def ice_round(b, R, z, h, seed, dome=.03, c=(0, 0)):
    """Round heap of crushed ice for a basket; returns its height function."""
    q = PBuf(); top = lambda r: z + h + dome * (1 - (r / R) ** 2); lathe(q, [(0, z), (R * .94, z), (R, z + h * .55), (R * .95, z + h * .92)] + [(R * k, top(R * k)) for k in (.85, .68, .50, .32, .15)] + [(0, top(0))], (0, 0, 0), Z, 40, ICE, seed, closed=False, grime=.1)
    V = q.V[-1]; V[:, 2] += .006 * noise3(V * 26 + seed % 31, 5) * (V[:, 2] > z + h * .8); F = np.where(q.F[-1] >= 0, q.F[-1], q.F[-1][:, :1]); q.U[-1] = V[F][:, :, :2] / TILE_M[ICE]; b.merge(q.xform(t=A([c[0], c[1], 0]))); return lambda x, y: top(min(R, math.hypot(x - c[0], y - c[1])))
ROPETAR = tint_instance(ROPE, "Tarred", (.26, .24, .23))
TARP = tint_instance(CANVAS, "Tarred", (.17, .16, .155))
CART = (.80, .43)                                                                             # half length and half width of the bed of the handcart ORRA-0401, at its rails
CARTPIV = "centre of the cart bed at the height of the side rails' upper edge; the posts reach 0.16 m below it"
def cart_posts(b, tops, seed, mat=OILED, K=OW):
    """Four posts clamped to the outside of the side rails of the handcart ORRA-0401 (bed 1.60 x 0.86 m); tops = heights of the posts at (-x, -y), (-x, y), (x, -y), (x, y)."""
    hx, hy = CART; P = [(sx * (hx - .06), sy * hy) for sx in (-1, 1) for sy in (-1, 1)]
    for (x, y), H in zip(P, tops):
        e = float(np.sign(y)); yo = y + e * .024; beam(b, (x, yo, -.16), (x, yo, H), .034, .034, mat, key_seed(seed, x, y), up=X, **K); beam(b, (x, y - e * .060, .0045), (x, yo + e * .021, .0045), .030, .006, IRON, key_seed(seed, "t", x, y), up=Z, **IK)
        for z in (.0045, -.115): [beam(b, (x + d * .0195, yo - e * .017, z), (x + d * .0195, yo + e * .020, z), .005, .026, IRON, key_seed(seed, d, z, x, y), **IK) for d in (-1, 1)]; beam(b, (x - .0215, yo + e * .0195, z), (x + .0215, yo + e * .0195, z), .005, .026, IRON, key_seed(seed, z, x, y), **IK)
        beam(b, (x, y - e * .058, .006), (x, y - e * .058, -.112), .006, .030, IRON, key_seed(seed, "c", x, y), up=X, **IK); rod(b, (x, y - e * .098, -.082), (x, y - e * .0445, -.082), .0060, IRON, seed, 10); rod(b, (x - .024, y - e * .094, -.082), (x + .024, y - e * .094, -.082), .0045, IRON, seed, 9)
    return P
def cart_clamps(): hx, hy = CART; return [("clamp_%d" % i, (sx * (hx - .06), sy * hy, -.08), (0, -float(sy), 0)) for i, (sx, sy) in enumerate((a, c) for a in (-1, 1) for c in (-1, 1))]
def cut_sign(b, kind, c, s, seed, mat, line, t=.014):
    """Sign sawn out of a board in the outline of the goods, finished on both sides; c = middle, faces +-Y."""
    cc = lambda x, y, r, a0, a1, k=16, q=1.: [(x + r * math.cos(u), y + q * r * math.sin(u)) for u in np.linspace(a0, a1, k)]
    F = dict(fish=cc(-.06, 0, .40, .38, 5.90, 26, .55) + [(.44, -.28), (.50, -.24), (.42, 0), (.50, .24), (.44, .28)], loaf=[(-.44, -.24), (.44, -.24)] + cc(0, -.10, .50, -.10, 3.24, 22, .80), jug=[(-.18, -.42), (.18, -.42), (.29, -.12), (.26, .06), (.14, .22), (.13, .34), (.18, .44), (-.24, .46), (-.13, .32), (-.14, .22), (-.26, .06), (-.29, -.12)], apple=cc(0, -.04, .40, 1.85, 7.55, 30, .92) + [(.03, .30), (.02, .46), (-.03, .46), (-.03, .30)], cheese=[(-.46, -.24), (.46, -.24), (.46, .10), (.30, .22), (-.06, .30), (-.46, .08)], carrot=[(-.13, .20), (-.15, .06), (-.03, -.46), (.03, -.46), (.15, .06), (.13, .20), (.20, .44), (.10, .46), (.03, .28), (-.02, .48), (-.08, .28), (-.18, .42)])
    P = ccw([(x * s, y * s) for x, y in F[kind]]); q = PBuf(); slab(q, P, (A([0, -t / 2, 0]), XZY), t, mat, seed, .002, np.pi / 2 if kind in ("jug", "carrot") else 0.); pic = dict(fish="fish", loaf="loaf", jug="jug", apple="apple", cheese="cheese", carrot="carrot")[kind]
    r2 = PBuf(); mark(r2, (0, 0, 0), pic, s * .74, seed + 1, line, X, Z); q.merge(r2.xform(t=(0, -t / 2, 0))); r3 = PBuf(); mark(r3, (0, 0, 0), pic, s * .74, seed + 1, line, -X, Z); q.merge(r3.xform(t=(0, t / 2, 0))); return b.merge(q.xform(t=A(c, float))), max(y for _, y in P)

def grounded(q, z=0.):
    """Move a loose piece up or down so that its lowest point lies at z."""
    return q.xform(t=(0, 0, z - min(float(v[:, 2].min()) for v in q.V)))
