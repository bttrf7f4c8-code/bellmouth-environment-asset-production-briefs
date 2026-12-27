"""ORRA-2381 to 2390: the same goods later: half empty, opened, tipped, turned into something else, first half."""
from cg_base import *
from kv_base import knife, crumbs, slices

def pit(b, x0, x1, y0, y1, z, h, seed, low, mat=STRAW):
    """Straw bed with a hollow: `low` = (x, y, radius, depth) where goods were taken out. Returns its height function."""
    g = np.random.default_rng(seed); ph = g.uniform(0, 6, 4); f = lambda x, y: z + h * (.86 + .14 * np.sin(15 * x + ph[0]) * np.cos(17 * y + ph[1])) - low[3] * np.exp(-((x - low[0]) ** 2 + (y - low[1]) ** 2) / low[2] ** 2)
    n, m = max(9, int((x1 - x0) / .03)), max(7, int((y1 - y0) / .03)); G = A([[(x, y, float(f(x, y))) for y in np.linspace(y0, y1, m)] for x in np.linspace(x0, x1, n)]); slab_grid(b, G, .012, mat, seed, grime=.25)
    for i in range(int((x1 - x0) * (y1 - y0) * 520)): x, y, a = g.uniform(x0 + .04, x1 - .04), g.uniform(y0 + .04, y1 - .04), g.uniform(0, 6.28); l = g.uniform(.03, .06); p = A([x, y, float(f(x, y)) + .003]); d = A([math.cos(a), math.sin(a), g.uniform(.05, .5)]); q = p + d * l; q[0] = min(max(q[0], x0), x1); q[1] = min(max(q[1], y0), y1); rod(b, tuple(p), tuple(q), .0011, mat, key_seed(seed, i), 4)
    return f
def loose_straw(b, c, rx, ry, n, seed, mat=STRAW):
    """Stray straws on the ground."""
    g = np.random.default_rng(seed)
    for i in range(n): r, a, t = math.sqrt(g.random()), g.uniform(0, 6.28), g.uniform(0, 6.28); l = g.uniform(.05, .11); p = A([c[0] + rx * r * math.cos(a), c[1] + ry * r * math.sin(a), c[2] + .0016 + .003 * g.random()]); d = A([math.cos(t), math.sin(t), 0]); m = p + d * l / 2 + A([-d[1], d[0], 0]) * g.uniform(-.008, .008); tube(b, path(0, [p, m, p + d * l], 0, 5), .0012, mat, 4, key_seed(seed, i))
def crowbar(q, seed, L=.66): beam(q, (0, 0, .011), (L - .06, 0, .011), .021, .021, IRON, seed, up=Z, **IK); beam(q, (L - .075, 0, .011), (L, 0, .042), .032, .009, IRON, seed + 1, up=Z, **IK)
def bent_nail(b, p, a, seed, mat=RIRON): d = A([math.cos(a), math.sin(a), 0]); p = A(p, float); tube(b, path(0, [p, p + d * .018 + Z * .002, p + d * .032 + A([-d[1], d[0], 0]) * .006, p + d * .044 + A([-d[1], d[0], 0]) * .018], 0, 9), .0017, mat, 6, seed)

# ---------------------------------------------------------------- 2381 small crate pried open, half of the goods gone
@lean(.75)
def pried_crate(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H, t = .58, .40, .32, .014; K = {**PK, "grime": .7}; h = (H - .024) / 3; z0 = .036
    [beam(b, (x, -D / 2, .012), (x, D / 2, .012), .046, .024, PINE, s("sk", x), up=Z, **K) for x in (-W / 2 + .07, W / 2 - .07)]; planks(b, -W / 2, W / 2, -D / 2, D / 2, .036, .012, 3, s("fl"), PINE, K, None, .06, .003)
    for e in (-1, 1): [beam(b, (-W / 2, e * (D / 2 - t / 2), z0 + (i + .5) * h), (W / 2, e * (D / 2 - t / 2), z0 + (i + .5) * h), h - .003, t, PINE, s("bk", e, i), up=Y, **K) for i in range(3)]; [beam(b, (e * (W / 2 - t / 2), -D / 2 + t, z0 + (i + .5) * h), (e * (W / 2 - t / 2), D / 2 - t, z0 + (i + .5) * h), h - .003, t, PINE, s("en", e, i), up=X, **K) for i in range(3)]
    for ex in (-1, 1):
        for ey in (-1, 1): beam(b, (ex * (W / 2 - .026), ey * (D / 2 + .008), z0 - .012), (ex * (W / 2 - .026), ey * (D / 2 + .008), z0 + 3 * h), .046, .016, PINE, s("po", ex, ey), up=Y, **K); nails(b, [(ex * (W / 2 - .026), ey * (D / 2 + .0162), z0 + (i + .5) * h) for i in range(3)], Y * ey, .0042, s("na", ex, ey))
    zt = z0 + 3 * h; beam(b, (-W / 2, D / 2 - .066, zt + t / 2 + .001), (W / 2, D / 2 - .066, zt + t / 2 + .001), .128, t, PINE, s("l0"), up=Z, **K); nails(b, [(e * (W / 2 - .02), D / 2 - .066 + dy, zt + t + .0016) for e in (-1, 1) for dy in (-.04, .04)], Z, .0042, s("ln"))                       # one lid board is still nailed on
    q = PBuf(); torn(q, (-W / 2, 0, 0), (W * .30, 0, 0), .125, Z, s("l1"), t, (False, True), PINE); [bent_nail(q, (-W / 2 + .02, dy, -.006), 3.0 + dy * 9, s("bn", dy)) for dy in (-.04, .04)]; b.merge(q.xform(rot("z", .12), A([.02, -.02, zt + t * 1.6 + .001])))
    q = PBuf(); torn(q, (-.13, 0, 0), (.13, 0, 0), .12, Z, s("l2"), t, (True, False), PINE); b.merge(q.xform(rot("z", .9), A([W / 2 + .19, -.16, t / 2 + .001]))); f = pit(b, -W / 2 + t, W / 2 - t, -D / 2 + t, D / 2 - t, z0 + .10, .11, s("st"), (.08, -.06, .15, .09))
    jar = lambda q, sd, m: (rnd(q, [(0, 0), (.034, 0), (.036, .003), (.040, .03), (.040, .075), (.033, .092), (.029, .098), (.029, .106), (.032, .108), (.032, .113), (0, .113)], (0, 0, 0), m, sd, 30), rnd(q, [(0, 0), (.0285, 0), (.030, .004), (.030, .016), (.026, .020), (0, .021)], (0, 0, .108), CREAMW, sd + 1, 26))
    for i, (x, y, tl, m) in enumerate(((-.20, .06, .25, GREENGLZ), (-.10, .10, -.2, GREENGLZ), (-.215, -.08, .35, GREENGLZ), (.09, -.055, 1.35, GREENGLZ))): q = PBuf(); jar(q, s("j", i), m); b.merge(q.xform(rot("z", 1.9 * i) @ rot("x", tl), A([x, y, f(x, y) - .055 + .045 * (abs(tl) > 1)])))
    [(jar(q_, s("k", i), GREENGLZ), b.merge(q_.xform(t=(x, y, 0)))) for i, (x, y, q_) in enumerate(((-.12, -.36, PBuf()), (-.02, -.40, PBuf())))]; q = PBuf(); crowbar(q, s("cb")); b.merge(q.xform(rot("z", .16), A([.08, -.30, 0]))); loose_straw(b, (.12, -.36, 0), .30, .12, 16, s("ls")); [bent_nail(b, (x, y, .002), a, s("bf", x)) for x, y, a in ((.30, -.38, .4), (.36, -.33, 2.0), (.24, -.42, 4.0))]
    mark_brand(b, (0, -D / 2 - .0006, z0 + 1.5 * h), .13, s("mb"), (0, -1, 0), 1)
    return res(b, [box_hull(-W / 2, W / 2, -D / 2 - .016, D / 2 + .016, 0, zt + t)], pivot=FLOOR, view=small_(.16, 58, .84, .38, az=-110), close=dict(at=(0, -.02, .30), dist=.72, az=-102, pitch=42), notes="Small crate pried open in a hurry: one lid board still nailed on, one lying loose across it with bent nails, one on the ground. A hollow in the straw shows how many jars are gone; four are left inside, two stand in front beside the crowbar.")

# ---------------------------------------------------------------- 2382 freight crate half unpacked
@lean(.7)
def half_unpacked(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H, z0 = 1.40, .92, .86, .11; K = {**PK, "r": .005, "grime": .7}
    [beam(b, (-W / 2 - .04, y, z0 / 2 - .012), (W / 2 + .04, y, z0 / 2 - .012), .090, z0 - .026, TIMBER, s("sk", y), up=Z, **UW) for y in (-D / 2 + .09, 0, D / 2 - .09)]; planks(b, -W / 2, W / 2, -D / 2, D / 2, z0, .024, 6, s("fl"), PINE, K, None, .08, .004)
    side_panel(b, (0, D / 2, z0), (0, 1, 0), W, H, s("p0"), 5, .09, .028, .020, (0,)); [side_panel(b, (e * W / 2, 0, z0), (e, 0, 0), D - .10, H, s("p1", e), 5, .09, .028, .020) for e in (-1, 1)]; [beam(b, (e * (W / 2 - .045), -D / 2 + .028, z0), (e * (W / 2 - .045), -D / 2 + .028, z0 + H), .090, .050, PINE, s("fp", e), up=Y, **K) for e in (-1, 1)]
    bh = H / 5; [beam(b, (-W / 2 + .005, -D / 2 - .008, z0 + (i + .5) * bh), (W / 2 - .005, -D / 2 - .008, z0 + (i + .5) * bh), bh - .006, .020, PINE, s("fb", i), up=Y, **K) for i in range(2)]; [nails(b, [(e * (W / 2 - .045), -D / 2 - .0185, z0 + (i + .5) * bh + dz) for i in range(2) for dz in (-.04, .04)], -Y, .005, s("fn", e)) for e in (-1, 1)]
    [beam(b, (-W / 2 + .06 + .02 * i, -D / 2 - .30 + .05 * i, .011 + .0215 * i), (W / 2 + .04 - .03 * i, -D / 2 - .24 + .02 * i, .011 + .0215 * i), bh - .006, .020, PINE, s("fg", i), up=Z, **K) for i in range(3)]                                      # three front boards lie before it
    lp = PBuf(); planks(lp, -W / 2, W / 2, -D / 2, D / 2, .022, .022, 6, s("tp"), PINE, K, None, .08, .004); [beam(lp, (x, -D / 2 + .03, -.013), (x, D / 2 - .03, -.013), .09, .024, PINE, s("tb", x), up=Z, **K) for x in (-W / 2 + .16, 0, W / 2 - .16)]; b.merge(lp.xform(rot("y", -1.30) @ rot("z", np.pi / 2), A([-W / 2 - .30, .06, W / 2 * math.sin(1.30) + .012])))              # lid leans on the left end
    f = pit(b, -W / 2 + .03, W / 2 - .03, -D / 2 + .05, D / 2 - .03, z0 + .02, .22, s("st"), (.30, -.10, .36, .17))
    for i, (x, y, r, m) in enumerate(((-.45, .16, .15, TERRA), (-.10, .20, .145, TERRA), (-.44, -.16, .15, GREENGLZ))): q = PBuf(); sjar(q, r, .33, s("j", i), m, None, .7, CREAM); sjar_lid(q, r, .33, s("l", i), m); b.merge(q.xform(rot("x", .06 * (i - 1)), A([x, y, f(x, y) - .10])))
    for i, (x, y) in enumerate(((.98, -.34), (1.16, -.02))): q = PBuf(); sjar(q, .15, .33, s("k", i), (TERRA, GREENGLZ)[i], None, .7, CREAM); sjar_lid(q, .15, .33, s("m", i), (TERRA, GREENGLZ)[i]) if i else None; b.merge(q.xform(t=(x, y, 0)))
    q = PBuf(); sjar_lid(q, .15, 0, s("ll"), TERRA); b.merge(q.xform(t=(.86, -.60, 0))); loose_straw(b, (.55, -.66, .0), .42, .16, 26, s("ls")); loose_straw(b, (1.05, -.18, 0), .22, .30, 12, s("l3")); q = PBuf(); crowbar(q, s("cb"), .80); b.merge(q.xform(rot("z", .4), A([.18, -.94, 0]))); mark_brand(b, (W / 2 + .001, .0, z0 + .42), .24, s("mk"), (1, 0, 0), 1)
    return res(b, [box_hull(-W / 2 - .04, W / 2 + .04, -D / 2 - .02, D / 2 + .03, 0, z0 + 2 * bh), box_hull(-W / 2 - .02, W / 2 + .02, D / 2 - .06, D / 2 + .03, z0, z0 + H)] + [box_hull(e * W / 2 - .06, e * W / 2 + .03, -D / 2, D / 2, z0, z0 + H) for e in (-1, 1)] + [disc_hull(.155, 0, .35, 10, (.98, -.34)), disc_hull(.155, 0, .35, 10, (1.16, -.02)), [(x, y, z) for x, z in ((-W / 2 - .56, 0), (-W / 2 - .48, 0), (-W / 2 - .10, 1.36), (-W / 2 - .03, 1.36)) for y in (-.42, .54)]], pivot=FLOOR, view=dict(CV, eye=1.55, fill=.86, az=-108), close=dict(at=(.1, -.1, .48), dist=1.55, az=-100, pitch=30), notes="Freight crate half unpacked: the upper three boards of the front are off and lie before it, the lid leans on one end. Three jars still stand in the straw, two are out, a wide hollow shows where the others were. The crate is open: the player can look in and reach in.")

# ---------------------------------------------------------------- 2383 upturned crate as a lunch table
@lean(.8)
def lunch_crate(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); q = PBuf(); L, W, H = .66, .46, .36; fcrate(q, (0, 0, 0), L, W, H, s("c"), 3, TIMBER); b.merge(q.xform(rot("x", np.pi), A([0, 0, H]))); b2 = float(np.vstack(b.V)[:, 2].min()); b.xform(t=(0, 0, -b2)); zt = float(np.vstack(b.V)[:, 2].max())
    G = A([[(x + .012 * math.sin(9 * y), y + .010 * math.sin(8 * x), zt + .0032 + .0016 * abs(math.sin(23 * x + 3) * math.cos(19 * y))) for y in np.linspace(-.15, .15, 25)] for x in np.linspace(-.24, .16, 33)]); slab_grid(b, G, .0030, CHECK, s("cl"), grime=.35); z = zt + .0052
    bread(b, (-.13, .045, z), .17, .125, .085, s("br"), .5, 2); [bread_part(b, x, y, a, z, s("bs", x)) for x, y, a in ((-.02, -.035, .3), (-.075, -.095, 1.1))]; knife(b, (.02, .06, z + .004), -.5, .12, s("kn"), .022); wedge(b, (.115, .055, z), .085, .055, 1, s("ch"), 1.0, 2.0); q = PBuf(); ffruit(q, (0, 0, 0), .034, "apple", s("ap"), unit([.8, .1, .5]), 18); b.merge(grounded(q, z).xform(t=(.10, -.06, 0))); crumbs(b, (-.04, -.02, z), .11, 16, s("cr"), (.0010, .0026))
    rnd(b, [(0, .004), (.032, .004), (.033, 0), (.036, .001), (.040, .078), (.0385, .080), (.0365, .078), (.0325, .010), (0, .009)], (.235, -.07, zt), CREAMW, s("mg"), 32); band(b, .0397, .066, .070, .0008, s("mb"), (.235, -.07, zt), mat=BLUE); tube(b, path(0, [(.273, -.07, zt + .062), (.297, -.07, zt + .058), (.300, -.07, zt + .036), (.271, -.07, zt + .022)], 0, 14), .0045, CREAMW, 9, s("mh"))
    rnd(b, [(0, 0), (.0345, 0), (0, .0008)], (.235, -.07, zt + .052), VARN, s("te"), 26); bottle(b, (.24, .11, zt), .040, .225, s("bo"), GREENGLZ, 1)
    sack(b, (-.10, -.55, 0), .44, .32, .13, s("sk"), .15, JUTE)
    nails(b, [(x, -W / 2 - .001, .30) for x in (-.29, .29)], -Y, .004, s("nl"))
    return res(b, [box_hull(-L / 2, L / 2, -W / 2, W / 2, 0, zt), box_hull(-.32, .12, -.70, -.40, 0, .13)], pivot=FLOOR, view=small_(.24, 54, .84, .36, az=-114), close=dict(at=(.02, 0, .42), dist=.70, az=-108, pitch=32), notes="Empty crate turned upside down as a table for a break: bread with two cut pieces, a wedge of cheese, an apple, a knife, a bottle and a mug of tea half drunk on a checked cloth; a filled sack in front is the seat.")
def bread_part(b, x, y, a, z, seed): b.merge(PBuf().merge(slice_(seed)).xform(rot("z", a), A([x, y, z])))
def slice_(seed):
    q = PBuf(); P = [(-.045, -.030), (.045, -.030), (.052, .0), (.045, .026), (.0, .036), (-.045, .026), (-.052, 0)]; slab(q, P, (A([0, 0, .013]), X3), .013, CRUST, seed, .003); slab(q, [(x * .90, y * .88) for x, y in P], (A([0, 0, .0137]), X3), .004, CRUMB, seed + 1, .001); return q

# ---------------------------------------------------------------- 2384 crate debris chopped to kindling
@lean(.8)
def kindling(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); K = {**PK, "grime": .7}
    lathe(b, [(0, 0), (.205, 0), (.200, .10), (.190, .30), (.183, .312), (0, .315)], (0, 0, 0), Z, 40, BARK_OAK, s("bl"), closed=False, grime=.5, moss=.3); rnd(b, [(0, .312), (.181, .312), (.178, .3165), (0, .3185)], (0, 0, 0), OILED, s("bt"), 40); [beam(b, (-.05 + .03 * i, -.07 + .02 * i, .3185), (.03 + .03 * i, -.05 + .035 * i, .3185), .0035, .001, CHAR, s("cu", i), up=Z) for i in range(5)]
    for i in range(24):                                                                                                                          # split sticks thrown on a heap
        a = g.uniform(0, 6.28); r = .16 * math.sqrt(g.random()); c = A([.46 + r * math.cos(a), -.06 + r * math.sin(a), .012 + .017 * (i // 5) + .004 * g.random()]); t = g.uniform(-.7, .7) + (1.57 if i % 3 == 0 else 0); d = A([math.cos(t), math.sin(t), g.uniform(-.05, .05)]); L = g.uniform(.24, .32); beam(b, tuple(c - d * L / 2), tuple(c + d * L / 2), g.uniform(.018, .034), .0135, (PINE, PINE, TIMBER)[i % 3], s("k", i), up=unit([g.uniform(-.3, .3), g.uniform(-.3, .3), 1]), **K)
    B = PBuf()
    for j, m in enumerate((5, 6, 5, 4)):                                                                                                        # one bundle already tied
        for i in range(m): beam(B, (-.15 + g.uniform(-.006, .006), (i - (m - 1) / 2) * .029, .0145 + .0215 * j), (.15 + g.uniform(-.006, .006), (i - (m - 1) / 2) * .029, .0145 + .0215 * j), .025, .0185, (PINE, TIMBER, PINE)[(i + j) % 3], s("b", i, j), up=Z, **K)
    for x in (-.085, .085): P = [(x, y, z) for y, z in ((-.076, .002), (.076, .002), (.092, .030), (.076, .066), (.058, .090), (-.058, .090), (-.076, .066), (-.092, .030))]; tube(B, A(P), .0034, ROPE, 6, s("c", x), closed=True)
    tie_bow(B, (.085, -.02, .094), Y, Z, s("bw"), ROPE, .6, .004, .05); b.merge(B.xform(rot("z", .5), A([-.40, -.22, 0]))); q = PBuf(); [beam(q, (-.40, .066 * i, .0075), (.36 - .05 * i, .066 * i, .0075), .060, .015, (PINE, TIMBER, PINE)[i], s("w", i), up=Z, **K) for i in range(3)]; b.merge(q.xform(rot("z", -.15), A([-.02, .32, 0])))                    # boards still to be split
    torn(b, (-.02, .37, .0235), (.42, .40, .0235), .09, Z, s("to"), .015, (False, True), PINE); bent_nail(b, (.10, -.36, .002), .4, s("n1")); bent_nail(b, (.16, -.33, .002), 2.4, s("n2")); bent_nail(b, (.12, -.42, .002), 4.4, s("n3"))
    head = A([.02, 0, .3185]); q = PBuf(); hatchet(q, s("hx")); b.merge(q.xform(rot("z", 2.75), head)); loose_straw(b, (.05, -.30, 0), .28, .10, 18, s("ch"), PINE)
    return res(b, [disc_hull(.205, 0, .318, 12), box_hull(.24, .68, -.28, .16, 0, .10), box_hull(-.58, -.22, -.36, -.08, 0, .10)], pivot=FLOOR, view=small_(.18, 56, .84, .34, az=-116), close=dict(at=(.04, -.06, .26), dist=.85, az=-106, pitch=28), notes="What was left of a crate is being split for the stove: hatchet in the block, loose sticks on a heap, one bundle tied, boards still waiting behind, drawn nails kept to one side. Block 0.32 m high.")
def hatchet(q, seed, L=.40):
    """Hatchet standing with its edge in the origin, handle rising along +X."""
    s = lambda *k: key_seed(seed, *k); h = PBuf(); P = [(-.012, 0), (-.018, .040), (-.026, .085), (.030, .085), (.024, .055), (.034, .020), (.045, -.004), (.018, -.010)]; slab(h, ccw([(x, z) for x, z in P]), (A([0, .010, 0]), XZY), .020, LEAD, s("h"), .002); pts = path(0, [(-.040, 0, .068), (.10, 0, .076), (.24, 0, .080), (.33, 0, .074), (.385, 0, .058)], 0, 24); S_ = np.broadcast_to(Y, pts.shape); N = nrm_rows(np.cross(nrm_rows(np.gradient(pts, axis=0)), S_)); sweep(h, pts, S_, N, .022, .034, OILED, s("s"), 8, 3.); q.merge(h.xform(rot("y", -.42), A([0, 0, -.012])))

# ---------------------------------------------------------------- 2385 cask wedged up to run out its last litres
@lean(.75)
def drip_cask(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R, L = .26, .70; tilt = .13
    zc = .374
    for y in (-.20, .20): h = zc + y * math.tan(tilt); r = .2545; slab(b, ccw([(-.30, 0), (.30, 0), (.30, h - .190), (.215, h - .150)] + [(x, h - math.sqrt(r * r - x * x)) for x in np.linspace(.19, -.19, 15)] + [(-.215, h - .150), (-.30, h - .190)]), (A([0, y + .03, 0]), XZY), .06, TIMBER, s("cr", y), .004)                      # saddles cut to the round of the cask
    [beam(b, (x, -.235, .034), (x, .235, .034), .05, .05, TIMBER, s("cb", x), up=Z, **UW) for x in (-.225, .225)]; q = PBuf(); barrel(q, (0, 0, 0), R, L, s("ba"), 18, .13, head=(True, True), rivets=True); q.xform(t=(0, 0, -L / 2)).xform(rot("x", np.pi / 2 - tilt)); b.merge(q.xform(t=(0, 0, zc)))
    d = A([0, -math.cos(tilt), -math.sin(tilt)]); up = A([0, -math.sin(tilt), math.cos(tilt)]); face_ = A([0, 0, zc]) + d * (L / 2 - .028); tp = face_ - up * (R * .62); lathe(b, [(0, 0), (.020, 0), (.017, .012), (.0125, .040), (.0125, .085), (.016, .088), (.016, .108), (0, .110)], tuple(tp), d, 20, BRASS, s("t1"), closed=False); j = tp + d * .096; lathe(b, [(0, 0), (.0080, 0), (.0080, .036), (0, .036)], tuple(j - Z * .040), Z, 14, BRASS, s("t2"), closed=False); lathe(b, [(0, 0), (.0068, 0), (.0068, .030), (0, .030)], tuple(j + Z * .010), Z, 14, BRASS, s("t3"), closed=False); beam(b, tuple(j + A([-.030, 0, .042])), tuple(j + A([.030, 0, .042])), .011, .008, BRASS, s("t4"), up=Z)
    sm = A([j[0], j[1], 0]); rnd(b, [(0, .004), (.052, .004), (.055, 0), (.060, .002), (.074, .050), (.072, .090), (.055, .118), (.052, .138), (.058, .150), (.055, .153), (.047, .138), (.050, .116), (.066, .088), (.068, .050), (.052, .010), (0, .009)], (sm[0], sm[1], 0), GREENGLZ, s("ju"), 36); tube(b, path(0, [(sm[0] + .052, sm[1], .138), (sm[0] + .098, sm[1], .135), (sm[0] + .104, sm[1], .085), (sm[0] + .070, sm[1], .045)], 0, 16), .0075, GREENGLZ, 10, s("jh"))
    zj = j[2] - .040; [blob(b, (j[0], j[1], z), (.0042, .0042, .0062), WATER, s("dr", z), 2, 0.) for z in (zj - .006, (zj + .150) / 2 + .02)]; cup(b, (.20, -.42, 0), .036, .070, s("cu"), KCOP, .0)
    bundle_label(b, tuple(tp + d * .014 + X * .02), s("tg"), .052, (0, -.13, -1), (0, -1, .13)); q = PBuf(); lathe(q, [(0, 0), (.017, 0), (.021, .034), (0, .036)], (0, 0, 0), Z, 18, OILED, s("bg"), closed=False); b.merge(q.xform(t=(-.20, -.42, 0)))
    return res(b, [[(x, y, z) for x in (-.30, .30) for y in (-.24, .24) for z in (0, .12)], [tuple(A([0, 0, zc]) + d * l + X * r * math.cos(a) + up * r * math.sin(a)) for l, r in ((-L / 2, .23), (0, .265), (L / 2, .23)) for a in np.arange(8) * np.pi / 4]], pivot=FLOOR, view=small_(.28, 54, .84, .24, az=-124), close=dict(at=(0, -.34, .24), dist=.75, az=-128, pitch=14), notes="Small cask on its cradle, tipped forward by 7 degrees so that the last litres run out: two drops hang between the brass tap and the jug under it. Bung and copper cup lie beside it. 0.70 m long, 0.50 m in diameter.")

# ---------------------------------------------------------------- 2386 barrel of ship's biscuit, half eaten
@many(.6)
def biscuit_barrel(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); R, L, n = .29, .74, 20; f = staves(b, R, L, s("st"), range(n), n, .13, .022, OILED, 0, None, .0010, .6)
    for i, z in enumerate((.035, .12, .22, .52, .62, .705)): hoop_arc(b, f(z), z, .02 * i, 2 * np.pi + .02 * i, s("hp", i), .036); [dome_boss(b, ((f(z) + .0036) * math.cos(t), (f(z) + .0036) * math.sin(t), z), (math.cos(t), math.sin(t), 0), .0055, s("rv", i, t), IRON) for t in (4.45, 4.60)]
    slab(b, [((f(.04) - .020) * math.cos(t), (f(.04) - .020) * math.sin(t)) for t in np.linspace(0, 2 * np.pi, 45)[:-1]], (A([0, 0, .050]), X3), .022, OILED, s("bo"), .002); zb = .36; r0 = f(zb) - .024
    rnd(b, [(0, zb - .03), (r0 + .001, zb - .03), (r0, zb - .010), (r0 * .7, zb), (0, zb + .008)], (0, 0, 0), CRUST, s("fi"), 40)                                                # under the loose biscuits everything is closed
    for i in range(48):
        r = (r0 - .045) * math.sqrt((i + .5) / 48); a = i * 2.39996; z = zb + .014 + .012 * g.random() + .018 * (1 - r / r0) * (i % 3) / 2; q = PBuf(); biscuit(q, .042, s("bi", i)); M = rot("z", g.uniform(0, 6)) @ rot("x", g.uniform(-.55, .55)) @ rot("y", g.uniform(-.55, .55)); b.merge(q.xform(M, A([r * math.cos(a), r * math.sin(a), z])))
    ld = PBuf(); lid_round(ld, R * .915, s("ld")); b.merge(ld.xform(rot("y", 1.22) @ rot("z", .3), A([R + .235, -.10, R * .915 * math.sin(1.22) + .010])))
    pp = PBuf(); G = A([[(x + .01 * math.sin(6 * y), y, .0022 + .010 * (abs(x) / .16) ** 4 + .008 * (abs(y) / .13) ** 4 * (x > 0)) for y in np.linspace(-.13, .13, 13)] for x in np.linspace(-.16, .16, 17)]); slab_grid(pp, G, .0010, WRAPP, s("pp"), grime=.2)
    for i, (x, y, z, t) in enumerate(((-.05, .02, .012, 0), (.03, -.02, .012, .4), (-.01, .0, .030, .9), (.085, .055, .012, 0))): q = PBuf(); biscuit(q, .042, s("bp", i)); pp.merge(q.xform(rot("z", t), A([x, y, z])))
    crumbs(pp, (0, -.04, .004), .09, 14, s("cr"), (.001, .003)); b.merge(pp.xform(rot("z", .25), A([-.05, -.52, 0])))
    q = PBuf(); scoop(q, (0, 0, 0), np.eye(3), s("sc"), OILED, .15, .036); b.merge(q.xform(rot("z", 2.0) @ rot("y", .20), A([.06, -.04, zb + .075]))); bundle_label(b, (.0, -(f(.62) + .008), .600), s("tg"))
    return res(b, [disc_hull(R + .006, 0, L, 14), [(x, y, z) for y in (-.36, .16) for x, z in ((R + .01, .52), (R + .05, .54), (R + .32, 0), (R + .27, 0))]], pivot=FLOOR, view=small_(.36, 50, .84, .60, az=-112), close=dict(at=(0, -.03, .52), dist=.85, az=-104, pitch=46), notes="Supply barrel with ship's biscuit, half eaten: the staves are open at the top, one can look down on the loose round biscuits and a wooden scoop. The lid leans against the side, four biscuits lie on paper in front. 0.74 m high; the level inside is at 0.38 m.")
def biscuit(q, r, seed):
    """Round hard biscuit with pricked holes."""
    lathe(q, [(0, 0), (r * .93, 0), (r, .003), (r, .0085), (r * .93, .012), (0, .0125)], (0, 0, 0), Z, 18, CRUST, seed, closed=False, grime=.1); [beam(q, (x - .0015, y, .0126), (x + .0015, y, .0126), .003, .0008, CHAR, seed + 7 + k, up=Z) for k, (x, y) in enumerate(((0, 0), (.016, .010), (-.016, .010), (.0, -.020), (.018, -.012), (-.018, -.012)))]
def lid_round(q, R, seed, mat=OILED, n=4, t=.018):
    """Round lid of boards with a cross batten and a handle, underside at z = 0, middle at the origin."""
    w = 2 * R / n
    for i in range(n): x0, x1 = -R + w * i + .0008, -R + w * (i + 1) - .0008; xs = np.linspace(x0, x1, 7); P = [(x, -math.sqrt(max(0, R * R - x * x)) - .0) for x in xs] + [(x, math.sqrt(max(0, R * R - x * x))) for x in xs[::-1]]; P = [p for k, p in enumerate(P) if k == 0 or math.hypot(p[0] - P[k - 1][0], p[1] - P[k - 1][1]) > 1e-4]; P = P[:-1] if math.hypot(P[0][0] - P[-1][0], P[0][1] - P[-1][1]) < 1e-4 else P; slab(q, ccw(P), (A([0, 0, t]), X3), t, mat, seed + i, .002, uvang=math.pi / 2)
    beam(q, (-R * .80, 0, t + .008), (R * .80, 0, t + .008), .060, .017, mat, seed + 9, up=Z, **UW); beam(q, (-.055, 0, t + .030), (.055, 0, t + .030), .030, .028, mat, seed + 10, up=Z, **UW)

# ---------------------------------------------------------------- 2387 brine tub with the last of the pickles
@lean(.75)
def brine_tub(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R, H = .30, .52; g = np.random.default_rng(seed); stave_tub(b, (0, 0, 0), R, R * 1.13, H, 22, s("tb"), OILED, .020, (.12, .48, .84)); r = lambda z: R + R * .13 * z / H; zw = .215
    rnd(b, [(0, zw - .004), (r(zw) - .0215, zw - .004), (r(zw) - .0215, zw), (0, zw + .0002)], (0, 0, 0), WATER, s("wa"), 44)
    for i in range(11):                                                                                                                         # last pickles, some half out of the brine
        a = i * 2.4 + .4; rr = .20 * math.sqrt((i + .4) / 11); x, y = rr * math.cos(a), rr * math.sin(a); t = g.uniform(0, 6.28); d = A([math.cos(t), math.sin(t), g.uniform(-.12, .12)]); L = g.uniform(.095, .125); q = PBuf(); pickle(q, L, s("p", i)); M = np.stack([unit(d), unit(np.cross(Z, d)), np.cross(unit(d), unit(np.cross(Z, d)))], 1); b.merge(q.xform(M, A([x, y, zw + .001 + .004 * math.sin(3 * i)])))
    for e in (-1, 1): beam(b, (e * (r(.44) + .010), -.045, .43), (e * (r(.44) + .010), .045, .43), .055, .030, OILED, s("ea", e), up=Z, **UW)
    bw = A([.02, .03, H + .012]); beam(b, (-r(H) - .02, .16, H + .013), (r(H) + .02, .16, H + .013), .13, .024, OILED, s("bd"), up=Z, **UW); q = PBuf(); tongs(q, s("to")); b.merge(q.xform(rot("z", .12), A([-.20, .155, H + .027]))); dish(b, (.17, .16, H + .0255), .075, s("di"), CREAM, .016)
    q = PBuf(); pickle(q, .11, s("pd")); b.merge(q.xform(rot("z", .8), A([.165, .155, H + .054])))
    ld = PBuf(); lid_round(ld, R * 1.09, s("ld")); b.merge(ld.xform(rot("y", -1.25) @ rot("z", .4), A([-R - .285, -.05, R * 1.09 * math.sin(1.25) + .010]))); st_ = PBuf(); boulder(st_, (0, 0, 0), (.085, .070, .060), BASALT, s("sn"), .10, 3); b.merge(grounded(st_).xform(t=(.10, -.48, 0)))
    return res(b, [disc_hull(R * 1.13 + .012, 0, H, 14), box_hull(-.36, .36, .09, .23, H, H + .06), [(x, y, z) for y in (-.32, .22) for x, z in ((-R - .04, .62), (-R - .08, .64), (-R - .40, 0), (-R - .34, 0))]], pivot=FLOOR, view=small_(.27, 52, .84, .70, az=-104), close=dict(at=(0, .02, .40), dist=.85, az=-100, pitch=50), notes="Open tub with the last eleven pickles in brine, well below the rim. Wooden tongs and a dish with one pickle lie on the board across the tub, the lid leans at the side and the washed stone that pressed the pickles down lies in front. 0.68 m in diameter, 0.52 m high.")
def pickle(q, L, seed):
    """Pickled gherkin along X, slightly bent, skin from the food atlas."""
    p = PBuf(); fruit(p, (0, 0, 0), .0185, "greenapple", seed, X, 16, stem=False); k = L / .037; p.deform(lambda P: np.stack([P[:, 0] * k, P[:, 1] * (1 + .06 * np.sin(900 * P[:, 0])) + 3.2 * (P[:, 0] * k) ** 2, P[:, 2]], 1)); q.merge(p)
def tongs(q, seed, L=.34):
    """Wooden tongs along +X, lying on z = 0."""
    for e in (-1, 1): P = path(0, [(0, e * .006, .012), (.06, e * .020, .012), (.18, e * .034, .012), (.28, e * .030, .012), (L, e * .016, .012)], 0, 22); T_ = nrm_rows(np.gradient(P, axis=0)); sweep(q, P, np.broadcast_to(Z, P.shape), np.cross(T_, np.broadcast_to(Z, P.shape)) * -1., .022, .0055, OILED, seed + e + 1, 8, 4.)
    lathe(q, [(0, 0), (.013, 0), (.013, .024), (0, .024)], (.004, 0, 0), Z, 16, OILED, seed + 5, closed=False)

# ---------------------------------------------------------------- 2388 storage jars after the winter: tipped, half, empty
@lean(.75)
def jar_group(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); R, H = .135, .27
    beam(b, (-.44, .02, .0125), (.44, .02, .0125), .34, .025, OILED, s("bd"), up=Z, **UW); z = .0255
    q = PBuf(); sjar(q, R, H, s("j0"), TERRA, FLOUR, .42, CREAM); b.merge(q.xform(t=(-.27, .03, z)))                                            # half full of salt
    q = PBuf(); sjar(q, R, H, s("j1"), GREENGLZ, None, .7, None); sjar_lid(q, R, H, s("l1"), GREENGLZ); q2 = PBuf(); sjar(q2, R, H, s("j2"), CREAM, None); sjar_lid(q2, R, H, s("l2"), CREAM); b.merge(q.xform(t=(.04, .035, z))); zs = z + H + .0275; b.merge(q2.xform(t=(.04, .035, zs)))
    q = PBuf(); sjar(q, R, H, s("j3"), TERRA, None, .7, CREAM); q.xform(rot("y", np.pi / 2 - .035) @ rot("z", 1.1)); lo = float(np.vstack(q.V)[:, 2].min()); b.merge(q.xform(rot("z", -1.15), A([.24, -.21, -lo + .001])))                                               # the empty one has been laid down
    mth = A([.24, -.21, 0]) + rot("z", -1.15) @ A([H, 0, 0]); [grain_heap(b, float(mth[0]) + dx, float(mth[1]) + dy, r_, h_, s("gh", dx)) for dx, dy, r_, h_ in ((.035, -.055, .062, .010),)]; q = PBuf(); sjar_lid(q, R, 0, s("l3"), TERRA); b.merge(q.xform(t=(-.02, -.30, 0)))
    q = PBuf(); sjar_lid(q, R, 0, s("l0"), TERRA); b.merge(q.xform(rot("x", 1.20), A([-.27, -.185, .118]))); q = PBuf(); scoop(q, (0, 0, 0), np.eye(3), s("sc"), OILED, .13, .030); b.merge(q.xform(rot("z", 2.2) @ rot("y", .75), A([-.255, .015, z + H * .42 + .085])))
    return res(b, [box_hull(-.44, .44, -.15, .19, 0, .025), disc_hull(R, z, z + H, 12, (-.27, .03)), disc_hull(R, z, zs + H + .03, 12, (.04, .035)), [tuple(A([.24, -.21, 0]) + rot("z", -1.15) @ A([x, y, zz])) for x in (0, H) for y, zz in ((-.13, .13), (.13, .13), (0, 0), (0, .27))]], pivot=FLOOR, view=small_(.30, 52, .84, .44, az=-112), close=dict(at=(-.12, -.10, .22), dist=.85, az=-104, pitch=38), notes="Storage jars at the end of the winter: one half full of salt with a wooden scoop, two empty ones stacked with their lids on, the last laid on its side with a few grains before its mouth. The jars use the same stacking ring as the rack of ORRA-1888.")
def grain_heap(b, x, y, r, h, seed, mat=GRAIN):
    """Small loose heap of grain on the ground with stray grains round it."""
    g = np.random.default_rng(seed); rnd(b, [(0, 0), (r, 0), (r * .8, h * .35), (r * .4, h * .8), (0, h)], (x, y, .0005), mat, seed, 26)
    for i in range(26): a, k = g.uniform(0, 6.28), r * g.uniform(.95, 1.9); blob(b, (x + k * math.cos(a), y + k * math.sin(a), .0022), (.0042, .0023, .0021), mat, key_seed(seed, i), 1, 0.)

# ---------------------------------------------------------------- 2389 amphora in a sand box with a dipper
@lean(.75)
def sand_amphora(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, H0 = .56, .24; K = UW
    for e in (-1, 1): [beam(b, (-W / 2, e * (W / 2 - .012), .062 + .118 * i), (W / 2, e * (W / 2 - .012), .062 + .118 * i), .114, .024, TIMBER, s("bx", e, i), up=Y, **K) for i in range(2)]; [beam(b, (e * (W / 2 - .012), -W / 2 + .024, .062 + .118 * i), (e * (W / 2 - .012), W / 2 - .024, .062 + .118 * i), .114, .024, TIMBER, s("by", e, i), up=X, **K) for i in range(2)]
    [beam(b, (ex * (W / 2 - .052), ey * (W / 2 - .052), .0), (ex * (W / 2 - .052), ey * (W / 2 - .052), .225), .05, .05, TIMBER, s("po", ex, ey), up=X, **K) for ex in (-1, 1) for ey in (-1, 1)]; [nails(b, [(x, -W / 2 - .001, z) for x in (-W / 2 + .05, W / 2 - .05) for z in (.04, .09, .155, .205)], -Y, .0048, s("na"))]
    lean_ = A([.26, -.10]); G = A([[(x, y, .200 + .016 * math.exp(-((x - .02) ** 2 + (y + .01) ** 2) / .016) + .005 * math.sin(17 * x + 1) * math.cos(14 * y) - .010 * math.exp(-((x + .13) ** 2 + (y + .15) ** 2) / .003)) for y in np.linspace(-W / 2 + .023, W / 2 - .023, 25)] for x in np.linspace(-W / 2 + .023, W / 2 - .023, 25)]); slab_grid(b, G, .012, SAND, s("sa"), grime=.1)
    q = PBuf(); amphora(q, .185, .86, s("am"), TERRA, CREAM, False); M = rot("y", float(lean_[0])) @ rot("x", float(-lean_[1])); b.merge(q.xform(M, A([-.075, -.01, .055])))
    q = PBuf(); lathe(q, [(0, 0), (.028, 0), (.031, .004), (.034, .050), (.032, .051), (.029, .008), (0, .006)], (0, 0, 0), Z, 22, KCOP, s("dp"), closed=False); rod(q, (.033, 0, .040), (.040, 0, .43), .0042, KCOP, s("dh"), 9); tube(q, path(0, [(.040, 0, .43), (.041, 0, .455), (.056, 0, .468), (.070, 0, .452), (.066, 0, .436)], 0, 14), .0040, KCOP, 8, s("dk")); b.merge(q.xform(rot("z", 2.6), A([-.13, -.15, .186])))
    q = PBuf(); lathe(q, [(0, 0), (.030, 0), (.038, .030), (.040, .038), (0, .040)], (0, 0, 0), Z, 20, OILED, s("st"), closed=False); knob_(q, (0, 0, .040), Z, s("sk"), OILED, .8); b.merge(q.xform(rot("x", 1.25), A([.17, -W / 2 - .13, .043]))); rope_line(b, (.17, -W / 2 - .13, .046), (.05, -W / 2 - .001, .10), .035, .0028, s("sr"), ROPE)
    return res(b, [box_hull(-W / 2, W / 2, -W / 2, W / 2, 0, H0), [tuple(A([-.075, -.01, .055]) + M @ A([r * math.cos(a), r * math.sin(a), z])) for r, z in ((.14, .25), (.19, .48), (.075, .70), (.08, .865)) for a in np.arange(8) * np.pi / 4]], pivot=FLOOR, view=dict(CV, eye=1.20, fill=.84, az=-116), close=dict(at=(.04, -.05, .56), dist=1.05, az=-108, pitch=24), notes="Clay amphora with a pointed foot, set leaning into a box of coarse sand that keeps its water cool; stopper on a cord, copper dipper with a long handle beside it. Box 0.56 x 0.56 m.")

# ---------------------------------------------------------------- 2390 coiled basket with the last candles
@many(.7)
def candle_basket(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); n = 17; r = .0085; prof = [(.105 + .055 * math.sin(math.pi * .62 * i / (n - 1)) - .012 * max(0, (i - 11) / 5) ** 2, .010 + i * .0158) for i in range(n)]
    for j in range(7): R_ = .105 - .0158 * j; loop(b, (0, 0, .010), max(R_, .010), r, Z, STRAW, s("fl", j), 40 if R_ > .05 else 22, 7) if R_ > .012 else None
    for i, (R_, z) in enumerate(prof[1:]): loop(b, (0, 0, z), R_, r, Z, (STRAW, STRAW, STRAW, WILLOW)[i % 4], s("co", i), 48, 8)
    for i in range(len(prof) - 1):                                                                                                               # rows are bound to each other
        (R0, z0), (R1, z1) = prof[i], prof[i + 1]
        for k in range(20): a = 2 * np.pi * (k + .5 * (i % 2)) / 20; o = A([math.cos(a), math.sin(a), 0]); p, q_ = o * (R0 + r * .75) + Z * (z0 - .002), o * (R1 + r * .75) + Z * (z1 + .002); beam(b, tuple(p), tuple(q_), .0065, .0028, ROPETAR, s("bi", i, k), up=o)
    for e in (-1, 1): R_ = prof[-1][0]; tube(b, path(0, [(e * (R_ + .002), -.045, prof[-1][1] - .012), (e * (R_ + .026), -.034, prof[-1][1] + .030), (e * (R_ + .034), 0, prof[-1][1] + .046), (e * (R_ + .026), .034, prof[-1][1] + .030), (e * (R_ + .002), .045, prof[-1][1] - .012)], 0, 18), .0075, STRAW, 8, s("ha", e))
    def candle(q, L, rc, sd, burnt=False): lathe(q, [(0, 0), (rc, 0), (rc, L - .004), (rc * .8, L), (0, L + (.004 if not burnt else -.003))], (0, 0, 0), Z, 14, WAX, sd, closed=False); rod(q, (0, 0, L), (.002, 0, L + .014), .0009, CHAR if burnt else FLAX, sd + 1, 6)
    for i, (x, y, t, a, L, bu) in enumerate(((-.050, .03, .42, 2.6, .22, 0), (.045, .045, .38, .9, .22, 0), (.055, -.030, .36, -.5, .16, 1), (-.02, -.055, .30, -1.9, .12, 1))): q = PBuf(); candle(q, L, .0105, s("ca", i), bool(bu)); b.merge(q.xform(rot("z", a) @ rot("y", t), A([x * .9, y * .9, .022])))
    for i, (x, y, yw) in enumerate(((-.03, .0, .4), (.03, .015, 1.5))): q = PBuf(); candle(q, .15, .0105, s("cl", i)); b.merge(q.xform(rot("z", yw) @ rot("y", np.pi / 2), A([x - .07 * math.cos(yw), y - .07 * math.sin(yw), .0305 + .021 * i])))
    ld = PBuf(); [loop(ld, (0, 0, .010 + .002 * j), .148 - .0158 * j, r, Z, (STRAW, STRAW, WILLOW)[j % 3], s("li", j), 44 if j < 5 else 26, 7) for j in range(9)]; knob_(ld, (0, 0, .032), Z, s("kn"), OILED, .9); b.merge(ld.xform(rot("x", 1.18), A([.06, .310, .148 * math.sin(1.18) + .004])))
    q = PBuf(); candle(q, .055, .0105, s("cs"), True); rnd(q, [(0, 0), (.036, 0), (.044, .006), (.045, .012), (.041, .012), (.036, .006), (0, .005)], (0, 0, -.005), BRASS, s("cd"), 28); tube(q, path(0, [(.040, 0, .004), (.062, 0, .004), (.072, 0, .016), (.062, 0, .028), (.042, 0, .010)], 0, 14), .0028, BRASS, 7, s("ch")); b.merge(q.xform(rot("z", -.6), A([-.10, -.235, .005])))
    for i, x in enumerate((.05, .075)): q = PBuf(); candle(q, .22, .0105, s("cx", i)); b.merge(q.xform(rot("z", .15 + .1 * i) @ rot("y", np.pi / 2), A([x - .05, -.23 - .024 * i, .0108])))
    return res(b, [disc_hull(.175, 0, .275, 12)], pivot=FLOOR, view=small_(.14, 60, .84, .52, az=-106), close=dict(at=(0, -.02, .16), dist=.58, az=-100, pitch=48), notes="Coiled straw basket for candles, nearly empty: six are left inside, two of them burnt short, two lie in front beside a brass candle dish with a stub. The lid leans behind it. Built from seventeen coils that are bound row to row. 0.33 m in diameter, 0.28 m high.")
