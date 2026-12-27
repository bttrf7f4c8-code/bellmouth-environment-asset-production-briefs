"""ORRA-2881 to 2890: old transport containers that were repaired often enough to keep working, first half."""
from cg_base import *
from cg_used_a import lid_round, loose_straw, crowbar, bent_nail
from trade_base import g_clamp, stave_tub

TAR = tint_instance(TIMBER, "Tarred", (.26, .24, .23)); OLD = {**OW, "grime": .75}; NEW = {**PK, "grime": .35}

def walls(b, W, D, z0, h, rows, t, s, mf, skip=(), gap=.003, post=.036):
    """Four board walls with corner posts inside; mf(side, row) names the timber. Sides: 0 front, 1 back, 2 left, 3 right."""
    K = lambda m: NEW if m in (TNEW, PINE) else OLD
    for e, k in ((-1, 0), (1, 1)): [beam(b, (-W / 2, e * (D / 2 - t / 2), z0 + (i + .5) * h), (W / 2, e * (D / 2 - t / 2), z0 + (i + .5) * h), h - gap, t, mf(k, i), s("wy", k, i), up=Y, **K(mf(k, i))) for i in range(rows) if (k, i) not in skip]
    for e, k in ((-1, 2), (1, 3)): [beam(b, (e * (W / 2 - t / 2), -D / 2 + t, z0 + (i + .5) * h), (e * (W / 2 - t / 2), D / 2 - t, z0 + (i + .5) * h), h - gap, t, mf(k, i), s("wx", k, i), up=X, **K(mf(k, i))) for i in range(rows) if (k, i) not in skip]
    for ex in (-1, 1):
        for ey in (-1, 1): m = mf(3 if ex > 0 else 2, -1); beam(b, (ex * (W / 2 - t - post / 2), ey * (D / 2 - t - post / 2), z0 + .001), (ex * (W / 2 - t - post / 2), ey * (D / 2 - t - post / 2), z0 + rows * h - .002), post, post, m, s("wp", ex, ey), up=X, **K(m))
def knot(b, p, seed, r=.007, mat=ROPE, n=Z, tails=.07):
    """Rope knot: two tight turns and two loose ends lying on the surface with normal n."""
    B = basis(n); p = A(p, float); loop(b, p + B[:, 2] * r, r * 1.7, r, B[:, 0], mat, seed, 14, 8); loop(b, p + B[:, 2] * r * .9 + B[:, 1] * r * 1.1, r * 1.5, r * .95, unit(B[:, 1] + .5 * B[:, 0]), mat, seed + 1, 14, 8)
    for e in (-1, 1): tube(b, path(0, [p + B[:, 2] * r, p + B[:, 0] * e * tails * .4 + B[:, 1] * tails * .3 + B[:, 2] * r * 1.1, p + B[:, 0] * e * tails * .7 + B[:, 1] * tails + B[:, 2] * r * .9], 0, 9), r * .9, mat, 7, seed + 3 + e)
def mcask(b, R, L, seed, new=(), n=20, bulge=.14, heads=(True, True), tone=OILED):
    """Barrel of single staves, axis Z from 0 to L; the staves in `new` are fresh wood. Returns its radius function."""
    f = staves(b, R, L, seed, [i for i in range(n) if i not in new], n, bulge, .022, tone, 0., L, .0009, .7); staves(b, R, L, seed + 1, new, n, bulge, .023, TNEW, 0., L, .0009, .35)
    if heads[0]: lathe(b, [(0, .032), (f(.04) - .012, .032), (f(.04) - .012, .050), (0, .050)], (0, 0, 0), Z, 40, tone, seed + 2, closed=False)
    if heads[1]: lathe(b, [(0, L - .050), (f(.04) - .012, L - .050), (f(.04) - .012, L - .032), (0, L - .032)], (0, 0, 0), Z, 40, tone, seed + 3, closed=False)
    return f
def rope_hoop(b, f, z, turns, seed, r=.0065, mat=ROPETAR):
    """Rope laid tightly round a barrel in place of a lost hoop, with a peg twisted into it."""
    for k in range(turns): loop(b, (0, 0, z + k * r * 2.02), f(z + k * r * 2.02) + r * .9, r, Z, mat, seed + k, 56, 7)
def pail_patch(b, f, a, z, da, dz, seed, mat=LEAD, off=.0016, t=.0014, nail=True):
    """Sheet patch bent round a barrel, nailed on over a smear of pitch."""
    P = lambda u, v, o: ((f(z + v) + o) * math.cos(a + u / f(z)), (f(z + v) + o) * math.sin(a + u / f(z)), z + v); g = np.random.default_rng(seed); ph = g.uniform(0, 6, 2); us, vs = np.linspace(-1, 1, 15), np.linspace(-1, 1, 11)
    G = A([[P(u * (da + .016 + .006 * math.sin(5 * v + ph[0])), v * (dz + .015 + .006 * math.sin(6 * u + ph[1])), .0008) for v in vs] for u in us]); slab_grid(b, G, .0012, STOVE, seed); G = A([[P(u * da, v * dz, off + .0006) for v in vs] for u in us]); slab_grid(b, G, t, mat, seed + 1)
    if nail:
        for u, v in [(k, e * .84) for k in np.linspace(-.88, .88, 6) for e in (-1, 1)] + [(e * .88, k) for k in (-.4, .0, .4) for e in (-1, 1)]: p = P(u * da, v * dz, off + t); dome_boss(b, p, (math.cos(a + u * da / f(z)), math.sin(a + u * da / f(z)), 0), .0036, seed, RIRON)

# ---------------------------------------------------------------- 2881 small crate: tin corners, two new slats, roped shut
@lean(.8)
def tin_corner_crate(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H, t = .52, .36, .34, .013; z0 = .036; rows = 3; h = (H - z0 - t) / rows; mf = lambda k, i: TNEW if (k, i) in ((0, 1), (3, 2)) else SILVER
    [beam(b, (x, -D / 2 + .01, .012), (x, D / 2 - .01, .012), .050, .024, SILVER if x < 0 else TNEW, s("sk", x), up=Z, **OLD) for x in (-.17, .17)]; planks(b, -W / 2, W / 2, -D / 2, D / 2, z0, .012, 3, s("fl"), SILVER, OLD, None, .06, .003); walls(b, W, D, z0, h, rows, t, s, mf); zt = z0 + rows * h
    planks(b, -W / 2, W / 2, -D / 2, D / 2, zt + t, t - .001, 3, s("ld"), SILVER, OLD, None, .06, .003); H = zt + t
    for ex in (-1, 1):
        for ey in (-1, 1):
            corner_iron(b, (ex * W / 2, ey * D / 2, H), ex, ey, 1, .070, s("c1", ex, ey), LEAD, .0014); corner_iron(b, (ex * W / 2, ey * D / 2, .0245), ex, ey, -1, .070, s("c0", ex, ey), LEAD, .0014)
            nails(b, [(ex * (W / 2 - x), ey * (D / 2 + .0014), z) for x, z in ((.052, H - .010), (.010, H - .055), (.052, .036), (.010, .080))], Y * ey, .0030, s("n1", ex, ey), RIRON); nails(b, [(ex * (W / 2 + .0014), ey * (D / 2 - y), z) for y, z in ((.052, H - .010), (.010, H - .055), (.052, .036), (.010, .080))], X * ex, .0030, s("n2", ex, ey), RIRON)
    nails(b, [(e * (W / 2 - .030), -D / 2 - .001, z0 + 1.5 * h + dz) for e in (-1, 1) for dz in (-.022, .022)], -Y, .0040, s("n3")); r = .0062
    cord_round(b, W / 2, (H - .024) / 2 + .001, (0, .012, (H + .024) / 2), 0, r, s("r0"), ROPE, .016); q = PBuf(); cord_round(q, D / 2, H / 2 + .0005, (-.06, 0, H / 2 + .012), 1, r, s("r1"), ROPE, .018); b.merge(q); knot(b, (-.06, .012, H + .010), s("kn"), .0062); mark_brand(b, (.055, -D / 2 - .0010, z0 + 2.45 * h), .055, s("mk"), -Y, 0)
    beam(b, (.10, -D / 2 - .0055, z0 + .30 * h), (.21, -D / 2 - .0055, z0 + .72 * h), .036, .011, TNEW, s("ba"), up=Y, **NEW); nails(b, [(.115, -D / 2 - .0112, z0 + .36 * h), (.195, -D / 2 - .0112, z0 + .66 * h)], -Y, .0036, s("n4")); bundle_label(b, (W / 2 + .006, .012, H * .62), s("tg"), .058, (0, -.1, -1), (1, 0, 0), BUFF)
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, H)], pivot=FLOOR, view=small_(.17, 56, .86, .36, az=-58), close=dict(at=(.10, -.18, .19), dist=.72, az=-62, pitch=16), notes="Closed crate after many journeys: greyed boards, two new slats, tin corners top and bottom, a nailed splint over a crack; the lid no longer holds its nails and is roped shut. One ring-over-waves mark is still readable.")

# ---------------------------------------------------------------- 2882 large crate on rollers
@lean(.85)
def roller_crate(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H = 1.40, .94, .92; r = .055
    [bar(b, (x, -.62 + .03 * i, r), (x + .02 * (i - 1), .60 + .02 * i, r), r, s("ro", i), BARK_OAK if i == 1 else TIMBER, 16, .0015, .02) for i, x in enumerate((-.50, .02, .48))]; bar(b, (-1.04, -.55, r), (-.99, .58, r), r, s("r3"), TIMBER, 16, .0015, .02)                                    # the fourth waits in front
    zs = 2 * r + .004; [beam(b, (-W / 2 - .10, y, zs + .045), (W / 2 + .06, y, zs + .045), .11, .090, TIMBER, s("sk", y), up=Z, **OLD) for y in (-.36, .0, .36)]; z0 = zs + .091; planks(b, -W / 2, W / 2, -D / 2, D / 2, z0 + .024, .023, 7, s("fl"), SILVER, OLD, None, .10, .005); z1 = z0 + .025
    side_panel(b, (0, -D / 2, z1), -Y, W, H, s("p0"), 6, .09, .028, .020, (0.,), 1, SILVER, TIMBER, skip=(3,)); side_panel(b, (0, D / 2, z1), Y, W, H, s("p1"), 6, .09, .028, .020, (0.,), 1, SILVER, TIMBER); dw = D - 2 * .0485; h = H / 6
    side_panel(b, (W / 2, 0, z1), X, dw, H, s("p2"), 6, .09, .028, .020, (), 1, SILVER, TIMBER); side_panel(b, (-W / 2, 0, z1), -X, dw, H, s("p3"), 6, .09, .028, .020, (), 1, PINE, TIMBER)
    beam(b, (-W / 2, -D / 2 + .038, z1 + 3.5 * h), (W / 2, -D / 2 + .038, z1 + 3.5 * h), h - .004, .020, TNEW, s("nb"), up=Y, **NEW); zt = z1 + H; planks(b, -W / 2 - .01, W / 2 + .01, -D / 2 - .01, D / 2 + .01, zt + .022, .021, 7, s("ld"), SILVER, OLD, None, .10, .005); [beam(b, (x, -D / 2 - .01, zt + .036), (x, D / 2 + .01, zt + .036), .09, .026, TIMBER, s("lb", x), up=Z, **OLD) for x in (-.58, .58)]
    q = PBuf(); slab(q, [(-.155, -.13), (.155, -.13), (.155, .13), (-.155, .13)], (A([0, 0, .0018]), X3), .0016, LEAD, s("tp"), .0006); nails(q, [(x, y, .0018) for x in np.linspace(-.14, .14, 6) for y in (-.118, .118)] + [(x, y, .0018) for x in (-.14, .14) for y in (-.05, .02, .08)], Z, .0042, s("tn"), RIRON); b.merge(q.xform(rot("x", np.pi / 2), A([.335, -D / 2 + .0275, z1 + 2.0 * h])))                                              # tin over a hole in the boards
    for x in (-.32, .32):                                                             # iron bands over the lid and down both faces
        [beam(b, (x, e * (D / 2 + .0118), z0 + .01), (x, e * (D / 2 + .0118), zt + .0255), .042, .003, RIRON, s("ib", x, e), up=Y, **IP) for e in (-1, 1)]; beam(b, (x, -D / 2 - .0133, zt + .0242), (x, D / 2 + .0133, zt + .0242), .042, .003, RIRON, s("it", x), up=Z, **IP); nails(b, [(x, e * (D / 2 + .0133), z) for e in (-1, 1) for z in (z0 + .05, z0 + .30, z0 + .62, zt - .05)], Y, .0050, s("in", x))
    P = path(0, [(W / 2 + .04, -.36, zs + .05), (W / 2 + .16, -.34, zs + .02), (W / 2 + .42, -.22, .016), (W / 2 + .60, .02, .013), (W / 2 + .40, .24, .016), (W / 2 + .16, .35, zs + .02), (W / 2 + .04, .36, zs + .05)], .004, 60); tube(b, P, .012, ROPE, 8, s("dr")); [lash(b, (W / 2 + .012, y, zs + .045), (W / 2 + .050, y, zs + .045), .055, .045, .010, s("dl", y), ROPE, Y) for y in (-.36, .36)]
    wd = PBuf(); prism(wd, [(0, 0), (.17, 0), (.17, .085)], (Y * -.05, np.stack([X, Z, -Y], 1)), .10, OILED, s("wg")); b.merge(wd.xform(t=(.545, -.70, .0005))); mark_brand(b, (-.36, -D / 2 + .0268, z1 + 4.55 * h), .20, s("m0"), -Y, 1)
    return res(b, [box_hull(-W / 2 - .10, W / 2 + .06, -D / 2, D / 2, zs, zt + .05), box_hull(-.58, .56, -.60, .60, 0, zs), box_hull(-1.10, -.93, -.55, .58, 0, 2 * r)], pivot=FLOOR, view=dict(CV, az=-56, eye=1.15, lens=50, fill=.88), close=dict(at=(.35, -.45, .48), dist=1.25, az=-64, pitch=12), notes="Large crate being moved on rollers: three wooden rollers under its runners, a fourth laid ready at the back, a wedge and a drag rope at the front. One new board, one end of newer timber, a tin patch, two old iron bands. Give the rope and the loose roller their own copies only if the crate is to be animated.")

# ---------------------------------------------------------------- 2883 open crate with a new end, wired
@lean(.75)
def wired_crate(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H, t = .62, .40, .27, .013; z0 = .014; h = .078; mf = lambda k, i: TNEW if k == 3 else SILVER
    planks(b, -W / 2, W / 2, -D / 2, D / 2, z0, .012, 4, s("fl"), SILVER, OLD, None, .06, .012); walls(b, W, D, z0, h, 3, t, s, mf, ((2, 2),), .012, .034); zt = z0 + 3 * h
    q = PBuf(); torn(q, (0, -D / 2 + t, 0), (0, .06, 0), h - .012, X, s("br"), t, (False, True), SILVER); b.merge(q.xform(t=(-W / 2 + t / 2, 0, z0 + 2.5 * h)))                                        # the old end still has a torn board
    for i, z in enumerate((z0 + .5 * h, z0 + 2.5 * h)):
        for k in range(2): P = A(rrect(W / 2 + .0016, D / 2 + .0016, .004, 3)[0]); tube(b, np.c_[P, np.full(len(P), z + .004 * k) + .0012 * np.sin(np.arange(len(P)))], .0013, IRON, 6, s("wi", i, k), closed=True)
        a = np.linspace(0, 5 * 2 * np.pi, 46); [tube(b, np.stack([W / 2 - .10 + .034 * a / a[-1] + 0 * a, -D / 2 - .0035 - .0018 * np.cos(a + ph), z + .002 + .0018 * np.sin(a + ph)], 1), .0013, IRON, 5, s("tw", i, ph)) for ph in (0, np.pi)]                                                                                          # twisted ends
    grip_rope(b, (W / 2, -.07, zt - .045), (W / 2, .07, zt - .045), X, s("g1"), .0078, .050); lash(b, (-W / 2 + .010, D / 2 - .055, z0 + 1.02 * h), (-W / 2 + .010, D / 2 - .055, z0 + 1.02 * h + .030), .017, .020, .0030, s("la"), ROPE, X)
    nails(b, [(W / 2 + .0008, e * (D / 2 - .028), z0 + (i + .5) * h + dz) for e in (-1, 1) for i in range(3) for dz in (-.018, .018)], X, .0038, s("na"), IRON)
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, .03), box_hull(-W / 2, W / 2, -D / 2, -D / 2 + .05, 0, zt), box_hull(-W / 2, W / 2, D / 2 - .05, D / 2, 0, zt), box_hull(-W / 2, -W / 2 + .05, -D / 2, D / 2, 0, zt - h), box_hull(W / 2 - .05, W / 2, -D / 2, D / 2, 0, zt)], pivot=FLOOR, view=small_(.12, 56, .86, .50, az=-52), close=dict(at=(.24, -.10, .17), dist=.72, az=-48, pitch=26), notes="Open crate with one complete new end and a new rope handle; two double turns of twisted wire hold the old sides together, the top board of the other end is torn off short. Empty and hollow, so goods can be placed in it.")

# ---------------------------------------------------------------- 2884 crate being put together again from its broken boards
@lean(.8)
def rebuilt_crate(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H, t = .60, .42, .30, .014; z0 = .034; h = .086
    [beam(b, (x, -D / 2, .010), (x, D / 2, .010), .050, .020, TNEW, s("sk", x), up=Z, **NEW) for x in (-.20, .20)]; planks(b, -W / 2, W / 2, -D / 2, D / 2, z0, .013, 4, s("fl"), SILVER, OLD, None, .06, .004)
    walls(b, W, D, z0, h, 3, t, s, lambda k, i: PINE if (k, i) in ((1, 2), (2, 1), (3, 0)) or i < 0 else SILVER, ((0, 1), (0, 2), (3, 2)), .003, .036); zt = z0 + 3 * h
    for x, i in ((-.10, 1), (.16, 0), (.02, 2)):                                            # splints across the cracks of the back boards
        beam(b, (x, D / 2 + .0055, z0 + i * h + .010), (x, D / 2 + .0055, z0 + (i + 1) * h - .012), .050, .010, TNEW, s("sp", x), up=Y, **NEW); nails(b, [(x + dx, D / 2 + .0108, z0 + (i + .5) * h + dz) for dx in (-.015, .015) for dz in (-.022, .022)], Y, .0032, s("sn", x))
    q = PBuf(); beam(q, (-W / 2 + .001, 0, 0), (W / 2 - .001, 0, 0), h - .003, t, SILVER, s("f1"), up=Y, **OLD); b.merge(q.xform(t=(0, -D / 2 + t / 2, z0 + 1.5 * h)))                                                # second front board, just glued: held by a cord with a stick
    P = A(rrect(W / 2 + .005, D / 2 + .013, .012, 4)[0]); [tube(b, np.c_[P, np.full(len(P), z0 + 1.45 * h + .0085 * k)], .0042, ROPE, 7, s("co", k), closed=True) for k in range(2)]; bar(b, (-.05, -D / 2 - .020, z0 + .75 * h), (-.012, -D / 2 - .020, z0 + 2.55 * h), .0085, s("st"), BARK_PALE, 10, .001, .1); wrap(b, (-.0335, -D / 2 - .0165, z0 + 1.50 * h), (.2, 0, 1), .0125, .0040, 2, .009, s("wr"), ROPE)
    q = PBuf(); g_clamp(q, s("gc"), .052, .060); b.merge(q.xform(rot("z", np.pi) @ rot("x", np.pi / 2), A([W / 2 + .020, -D / 2 + .14, z0 + 1.55 * h])))                                                         # screw clamp on the right end
    for i in range(6): L = .40 + .05 * (i % 3); y = -.02 + .030 * (i % 2); bd = PBuf(); torn(bd, (-L / 2, 0, 0), (L / 2, 0, 0), .080, Z, s("ob", i), .013, (i % 2 == 0, i % 3 != 1), SILVER if i % 3 else PINE); b.merge(bd.xform(rot("z", .025 * (-1) ** i), A([-.02 + .03 * (i % 3), -D / 2 - .30 + .085 * (i % 2), .0072 + .0142 * (i // 2)])))
    [tube(b, A([(x + .002 * math.sin(a), -D / 2 - .2575 + .094 * np.clip(1.5 * math.cos(a), -1, 1), .0240 + .0275 * np.clip(1.5 * math.sin(a), -.86, 1)) for a in np.linspace(0, 2 * np.pi, 33)[:-1]]), .0030, ROPE, 6, s("bc", x), closed=True) for x in (-.11, .12)]
    q = PBuf(); lathe(q, [(0, 0), (.036, 0), (.042, .006), (.044, .060), (.047, .064), (.043, .065), (.040, .060), (.038, .008), (0, .008)], (0, 0, 0), Z, 30, IRON, s("gp"), closed=False); rnd(q, [(.0385, .036), (.036, .038), (0, .040)], (0, 0, 0), LEATHER, s("gl"), 24); bail(q, (0, 0, 0), .046, .056, .12, .0022, s("gb"), IRON, False); bar(q, (.010, 0, .034), (.052, .030, .165), .0055, s("gh"), OILED, 8, 0., .2); b.merge(q.xform(t=(.36, -D / 2 - .27, 0)))
    q = PBuf(); t_mallet(q, s("ml")); b.merge(grounded(q).xform(rot("z", 2.3), A([.60, -D / 2 - .08, 0]))); [rod(b, (.20 + .012 * i, -D / 2 - .36 + .02 * (i % 3), .0036), (.225 + .012 * i, -D / 2 - .33 + .02 * (i % 3), .0036), .0035, TNEW, s("pg", i), 7) for i in range(7)]
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, .036), box_hull(-W / 2, W / 2, D / 2 - .05, D / 2, 0, zt), box_hull(-W / 2, W / 2, -D / 2, -D / 2 + .05, 0, z0 + 2 * h), box_hull(-W / 2, -W / 2 + .05, -D / 2, D / 2, 0, zt), box_hull(W / 2 - .05, W / 2, -D / 2, D / 2, 0, zt - h)], pivot=FLOOR, view=small_(.08, 54, .86, .50, az=-68), close=dict(at=(.05, -.24, .13), dist=.90, az=-72, pitch=24), notes="A broken crate on its way back to use: new runners and corner posts, splints over the cracks, the second front board just glued and held by a twisted cord and a screw clamp; the boards that are still needed lie sorted and tied in front, with glue pot, mallet and pegs.")

# ---------------------------------------------------------------- 2885 cask with rope hoops on a sledge
@lean(.8)
def sledge_cask(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R, L = .255, .72; q = PBuf(); f = mcask(q, R, L, s("ck"), (3, 4, 11), 20)
    for z, m in ((.030, RIRON), (L - .064, RIRON), (L - .150, IRON)): band(q, f(z + .017) + .0006, z, z + .034, .0032, s("hp", z), mat=m)
    rope_hoop(q, f, .150, 5, s("r0")); rope_hoop(q, f, .205, 3, s("r1"), .0060, ROPE); rope_hoop(q, f, L - .245, 5, s("r2")); ab = 2.42; bar(q, tuple((f(.18) + .020) * A([math.cos(ab), math.sin(ab), 0]) + Z * .105), tuple((f(.18) + .020) * A([math.cos(ab + .02), math.sin(ab + .02), 0]) + Z * .275), .0085, s("pg"), OILED, 9, .001, .12)
    n = A([math.cos(np.pi), math.sin(np.pi), 0]); lathe(q, [(0, -.010), (.026, -.010), (.026, .010), (.021, .022), (0, .024)], n * (f(L / 2) + .001) + Z * L / 2, n, 18, TNEW, s("bg"), closed=False); zc = .150 + R + .006; b.merge(q.xform(rot("y", np.pi / 2), A([-L / 2, 0, zc])))                                          # bung on top
    lathe(b, [(0, 0), (.012, 0), (.009, .020), (0, .021)], (L / 2 - .033, .02, zc - .14), X, 12, OILED, s("sp"), closed=False)
    for e in (-1, 1):
        P = path(0, [(-.54, e * .185, .030), (0, e * .185, .030), (.40, e * .185, .030), (.56, e * .185, .060), (.66, e * .185, .145)], 0, 34); T_ = nrm_rows(np.gradient(P, axis=0)); S_ = np.broadcast_to(Y, P.shape); sweep(b, P, S_, nrm_rows(np.cross(T_, S_)), .046, .058, OILED, s("rn", e), 8, 5.); P2 = P + A([0, 0, -.0305]); sweep(b, P2 + np.cross(T_, S_) * -.0012 + Z * .0015, S_, nrm_rows(np.cross(T_, S_)), .040, .0032, RIRON, s("sh", e), 6, 6.)
    [beam(b, (x, -.235, .080), (x, .235, .080), .070, .040, SILVER if x > 0 else TNEW, s("cb", x), up=Z, **OLD) for x in (-.42, -.06, .30)]; [beam(b, (x, -.19, .119), (x, .19, .119), .055, .038, OILED, s("cd", x), up=Z, **OLD) for x in (-.23, .23)]
    fz = f(L / 2 - .23) + .0005; [prism(b, ccw([(.090, .138), (.185, .138), (.185, .185)] + [(yy, zc - math.sqrt(fz ** 2 - yy ** 2) - .001) for yy in (.185, .160, .135, .112, .090)][1:]) if e > 0 else ccw([(-u, v) for u, v in [(.090, .138), (.185, .138), (.185, .185)] + [(yy, zc - math.sqrt(fz ** 2 - yy ** 2) - .001) for yy in (.185, .160, .135, .112, .090)][1:]]), (A([x + .0275, 0, 0]), np.stack([Y, Z, X], 1)), .055, OILED, s("wd", x, e)) for x in (-.23, .23) for e in (-1, 1)]
    beam(b, (.60, -.205, .112), (.60, .205, .112), .046, .036, OILED, s("fb"), up=Z, **OLD); P = path(0, [(.60, -.15, .135), (.70, -.14, .10), (.92, -.10, .012), (1.10, .02, .010), (.95, .12, .011), (.72, .15, .09), (.60, .15, .135)], .003, 56); tube(b, P, .0095, ROPE, 8, s("dr")); [loop(b, (.60, y, .113), .0305, .0085, Y, ROPE, s("dk", y), 20, 7) for y in (-.15, .15)]
    for x in (-.076, -.044): rr = f(L / 2 + x) + .0065; a = np.linspace(-.62, np.pi + .62, 46); P = [(x * 1.0, .222, .100)] + [(x, rr * math.cos(t), zc + rr * math.sin(t)) for t in a] + [(x, -.222, .100)]; tube(b, path(0, P, 0, 70), .0062, ROPE, 7, s("tr", x)); [loop(b, (x, e * .222, .080), .030, .0060, X, ROPE, s("tk", x, e), 18, 6) for e in (-1, 1)]
    return res(b, [box_hull(-L / 2, L / 2, -.20, .20, .10, zc + R), box_hull(-L / 2, L / 2, -.255, .255, zc - .16, zc + .16), box_hull(-.54, .66, -.235, .235, 0, .14)], pivot=FLOOR, view=dict(CV, az=-52, eye=1.15, lens=52, fill=.88), close=dict(at=(-.05, -.22, .36), dist=1.0, az=-66, pitch=16), notes="Cask on a hand sledge: three staves are new; where hoops were lost, tarred rope has been laid on tightly and twisted up with a peg. Chocks and two ropes hold it on the sledge, the runners have iron soles. +X is the direction of travel.")

# ---------------------------------------------------------------- 2886 patched barrel on a sack truck
@lean(.8)
def truck_barrel(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R, L = .235, .70; q = PBuf(); f = mcask(q, R, L, s("ba"), (9, 10, 16), 20)
    for z, m in ((.012, RIRON), (.095, RIRON), (.205, IRON), (L - .240, RIRON), (L - .130, IRON), (L - .046, RIRON)): band(q, f(z + .017) + .0006, z, z + .034, .0030, s("hp", z), mat=m)
    pail_patch(q, f, -1.75, .335, .072, .055, s("p1")); pail_patch(q, f, -.55, .60 * L + .062, .045, .012, s("p2"), LEAD, .0040); y0 = -(R + .030); zb = .0165; b.merge(q.xform(t=(0, y0, zb)))
    beam(b, (-.20, y0 + .02, .009), (.20, y0 + .02, .009), .46, .014, RIRON, s("fp"), up=Z, **IP)                                                                                                                                       # foot plate under the barrel
    for e in (-1, 1):
        P = path(0, [(e * .165, .010, .018), (e * .165, .014, .60), (e * .165, .022, 1.02), (e * .165, .075, 1.18), (e * .165, .150, 1.255)], 0, 30); T_ = nrm_rows(np.gradient(P, axis=0)); S_ = np.broadcast_to(X, P.shape); sweep(b, P, S_, nrm_rows(np.cross(T_, S_)), .034, .042, OILED if e < 0 else TNEW, s("hd", e), 8, 4.); lash(b, (e * .165, .1185, 1.2265), (e * .165, .148, 1.2535), .019, .023, .0030, s("gr", e), LEATHER, X) if e < 0 else None
        iron_wheel(b, (e * .245, .110, .135), .135, .045, s("wh", e), 6, X, GIRON, .034, .011); [beam(b, (e * .165, .034, z0), (e * .165, .110, .135), .030, .010, IRON, s("ax", e, z0), up=X, **IP) for z0 in (.30, .06)]
    rod(b, (-.285, .110, .135), (.285, .110, .135), .0105, IRON, s("al"), 14); [beam(b, (-.150, .013 + .004 * i, z), (.150, .013 + .004 * i, z), .050, .020, OILED if i != 1 else TNEW, s("cr", i), up=Y, **OLD) for i, z in enumerate((.20, .50, .86))]
    zz = .56 * L + zb; rr = f(.56 * L) + .0042; a = np.linspace(np.pi * .30, -np.pi * 1.30, 60); P = [(.150, .032, zz)] + [(rr * math.cos(t), y0 + rr * math.sin(t), zz) for t in a[4:-4]] + [(-.150, .032, zz)]; strip(b, P, .034, .0042, LEATHER, s("sb"), Z, 64, (0, y0, zz)); buckle(b, (.0, y0 - rr - .0035, zz), X, -Y, .024, s("bu"), BRASS)
    lathe(b, [(0, 0), (.018, 0), (.015, .024), (0, .025)], (.06, y0 - .04, zb + L - .034), Z, 14, TNEW, s("bg"), closed=False); bundle_label(b, (R * .55, y0 - R * .80, zb + L * .90), s("tg"), .055, (0, 0, -1), unit([.55, -.82, 0]), BUFF); wd = PBuf(); prism(wd, [(0, 0), (.13, 0), (.13, .065)], (Y * -.04, np.stack([X, Z, -Y], 1)), .08, OILED, s("wg")); b.merge(wd.xform(rot("z", np.pi / 2), A([.245, -.135, .0005])))
    return res(b, [disc_hull(R, .014, zb + L, 14, (0, y0)), box_hull(-.27, .27, -.03, .245, 0, .27), box_hull(-.185, .185, 0, .17, .27, 1.27)], pivot=FLOOR, view=dict(CV, az=-52, eye=1.15, lens=54, fill=.88), close=dict(at=(-.05, -.42, .42), dist=.95, az=-78, pitch=12), notes="Patched barrel parked on a sack truck: two tin patches nailed over pitch, three new staves, old and newer hoops, a leather strap round its middle. The truck stands on its foot plate and wheels, handles at 1.25 m. To tilt it, turn the whole piece about the axle, 13.5 cm above the ground.")

# ---------------------------------------------------------------- 2887 tarred tub on a carrying pole
@lean(.8)
def pole_tub(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R0, R1, H, n, t = .185, .225, .40, 22, .020; g = np.random.default_rng(seed); rr = lambda z: R0 + (R1 - R0) * z / H; ears = (0, n // 2)
    for i in range(n):
        a = np.linspace(2 * np.pi * (i - .5) / n + .0035, 2 * np.pi * (i + .5) / n - .0035, 4); ear = i in ears; z1 = H + (.115 if ear else .0025 * g.uniform(-1, 1)); m = TNEW if i in (4, 15) else TAR
        slab_grid(b, A([[((rr(z) - t / 2) * math.cos(u), (rr(z) - t / 2) * math.sin(u), z) for z in np.linspace(0, H if ear else z1, 9)] for u in a]), t, m, s("st", i), grime=.6, swap=True)
        if ear: e = 1 if i == 0 else -1; x = e * (R1 - t / 2); lug_ = [(-.030, H - .03), (.030, H - .03), (.034, H + .06), (.024, H + .100), (0, H + .112), (-.024, H + .100), (-.034, H + .06)]; pole_h = [(.0245 * math.cos(q_), H + .055 + .0245 * math.sin(q_)) for q_ in np.linspace(0, 2 * np.pi, 21)[:-1]]; plate_hole(b, lug_, pole_h, x, e, t * 1.15, TAR, s("er", e))
    lathe(b, [(0, .028), (R0 - t + .004, .028), (R0 - t + .005, .046), (0, .046)], (0, 0, 0), Z, 40, TAR, s("fl"), closed=False); band(b, rr(.060) + .0006, .045, .075, .0030, s("h0"), mat=RIRON); [loop(b, (0, 0, .255 + .0128 * k), rr(.255 + .0128 * k) + .0060, .0063, Z, ROPETAR, s("rh", k), 60, 7) for k in range(3)]
    zc = H + .004; th = np.linspace(0, 2 * np.pi, 73); prof = [(.003, -.018), (.05, -.0165), (.10, -.014), (.17, -.005), (R1 - .010, .0), (R1 + .003, .003), (R1 + .0085, -.004), (R1 + .0085, -.022), (R1 + .0070, -.044), (R1 + .012, -.066), (R1 + .020, -.092)]; G = A([[((r_ + (.0045 * math.sin(17 * u) * k_)) * math.cos(u), (r_ + (.0045 * math.sin(17 * u) * k_)) * math.sin(u), zc + z_ - .010 * k_ * math.sin(3 * u + 1)) for (r_, z_), k_ in zip(prof, (0, 0, 0, 0, 0, 0, 0, .2, 0, .8, 1.6))] for u in th]); G[-1] = G[0]
    for e in (-1, 1): d = np.abs(np.arctan2(G[:, :, 1], G[:, :, 0] * e)); k_ = np.exp(-(d / .17) ** 4); idx = np.arange(len(prof)) >= 4; G[:, idx, 0] -= (e * k_ * .030)[:, idx]                                                                    # the cover is cut in behind the two ears
    slab_grid(b, G[:, ::-1], .0026, TARP, s("cv"), grime=.4); [loop(b, (0, 0, zc - .046 - .0062 * k), R1 + .0125, .0031, Z, ROPE, s("cc", k), 64, 6) for k in range(2)]; knot(b, (0, -R1 - .0135, zc - .048), s("kn"), .0034, ROPE, -Y, .05)
    bar(b, (-.86, .004, H + .0555), (.84, -.004, H + .0535), .0215, s("po"), BARK_OAK, 14, .0025, .10); [lash(b, (e * (R1 + .028), 0, H + .0545), (e * (R1 + .060), 0, H + .0545), .021, .021, .0040, s("pl", e), ROPE, Y) for e in (-1, 1)]; [lash(b, (e * .72, 0, H + .0545), (e * .82, 0, H + .0545), .0205, .0205, .0032, s("pg", e), CANVAS, Y) for e in (-1, 1)]
    return res(b, [disc_hull(R1 + .01, 0, H + .01, 14), box_hull(-.86, .84, -.026, .026, H + .03, H + .08)], pivot=FLOOR, view=small_(.22, 50, .88, .34, az=-66), close=dict(at=(.12, -.16, .40), dist=.72, az=-60, pitch=26), notes="Open tub for two carriers: tarred staves, two of them new, rope in place of the lost upper hoop, a tarred cover tied over the rim and a pole through the two raised ear staves. The tub is hollow with a real bottom; the cover sheet hides it.")
def plate_hole(b, outer, hole, x, e, t, mat, seed):
    """Upright board in the plane X = x with a round hole: ring of quads between the hole and the outline, both faces and all edges."""
    O_ = np.vstack([outer, outer[:1]]); c = np.mean(hole, 0); n = len(hole); ray = []
    for p in hole:
        d = unit(A(p) - c); best = 9.
        for q0, q1 in zip(O_[:-1], O_[1:]): m = np.stack([d, A(q0) - A(q1)], 1); dt = np.linalg.det(m); u = np.linalg.solve(m, A(q0) - c) if abs(dt) > 1e-9 else A([-1, 0]); best = u[0] if (u[0] > 0 and -1e-6 <= u[1] <= 1 + 1e-6 and u[0] < best) else best
        ray.append(c + d * best)
    H_, R_ = A(hole), A(ray); xs = (x - t / 2, x + t / 2); loops = [np.c_[np.full(n, xs[1]), H_], np.c_[np.full(n, xs[1]), R_], np.c_[np.full(n, xs[0]), R_], np.c_[np.full(n, xs[0]), H_]]
    for k in range(4): A_, B_ = loops[k], loops[(k + 1) % 4]; i0 = np.arange(n); i1 = (i0 + 1) % n; V = np.concatenate([A_, B_]); F = np.stack([i0, i0 + n, i1 + n, i1], 1); uv = (V[:, [2, 1]] if k in (0, 2) else np.stack([V[:, 2], V[:, 0] + V[:, 1]], 1)); b.add(V, F, uv[F], np.tile(A([.1, .0, .6, .5]), (len(V), 1)), mat)

# ---------------------------------------------------------------- 2888 riveted jars in a slatted box
def jar_r(R, H): return lambda z: float(np.interp(z, [0, .016, .2 * H, .34 * H, .66 * H, .82 * H, .92 * H, .955 * H, .975 * H, H], [.70 * R, .76 * R, .97 * R, R, R, .94 * R, .80 * R, .79 * R, .86 * R, .86 * R]))
def crack(b, f, a0, z0, a1, z1, seed, n=5, c=(0, 0, 0), wob=.045):
    """Mended crack on a turned pot: a dark joint line with n bent wire rivets across it."""
    g = np.random.default_rng(seed); t = np.linspace(0, 1, 26); a = a0 + (a1 - a0) * t + wob * np.sin(7 * t + g.uniform(0, 6)) * np.sin(np.pi * t); z = z0 + (z1 - z0) * t; P = lambda a_, z_, o: A([c[0] + (f(z_) + o) * math.cos(a_), c[1] + (f(z_) + o) * math.sin(a_), c[2] + z_])
    tube(b, A([P(u, v, .0002) for u, v in zip(a, z)]), .0011, STOVE, 5, seed)
    for k in np.linspace(.10, .90, n): i = int(k * 25); da, dz = a[min(25, i + 1)] - a[i - 1], z[min(25, i + 1)] - z[i - 1]; r = f(z[i]); l = math.hypot(da * r, dz); ua, uz = -dz / l / r, da * r / l; tube(b, A([P(a[i] + ua * q, z[i] + uz * q, o) for q, o in ((-.0115, -.0015), (-.0110, .0016), (0, .0022), (.0110, .0016), (.0115, -.0015))]), .0013, BRASS, 6, key_seed(seed, i))
@lean(.75)
def riveted_jars(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); W, D, H, t = .60, .33, .21, .013; h = .058
    [beam(b, (x, -D / 2, .010), (x, D / 2, .010), .045, .020, SILVER, s("sk", x), up=Z, **OLD) for x in (-.21, .21)]; planks(b, -W / 2, W / 2, -D / 2, D / 2, .033, .012, 4, s("fl"), SILVER, OLD, None, .06, .012); walls(b, W, D, .034, h, 3, t, s, lambda k, i: TNEW if (k, i) in ((0, 0), (2, 2)) else SILVER, (), .016, .032)
    straw_bed(b, -W / 2 + t, W / 2 - t, -D / 2 + t, D / 2 - t, .034, .055, s("sw"), STRAW, .035); R, H0 = .118, .285; f = jar_r(R, H0); z0 = .048
    for e, m, ln, lm in ((-1, TERRA, CREAM, None), (1, GREENGLZ, None, 1)):
        c = (e * .140, .004 * e, z0); q = PBuf(); sjar(q, R, H0, s("j", e), m, None, .7, ln); b.merge(q.xform(rot("z", e * .4), A(c))); crack(b, f, -2.05 if e < 0 else -1.30, .100, -1.55 if e < 0 else -1.62, .225 if e < 0 else .262, s("cr", e), 6, c)
        q = PBuf()
        if lm: lid_round(q, R * .84, s("wl"), TNEW, 3, .012); b.merge(q.xform(rot("z", .5), A([c[0], c[1], z0 + H0 + .003])))
        else: sjar_lid(q, R, H0, s("sl"), m); b.merge(q.xform(t=c))
    c = (.140, .004, z0); rn = H0 * .925; [loop(b, (c[0], c[1], z0 + rn + .004 * k), f(rn) + .0028, .0026, Z, ROPE, s("nk", k), 40, 6) for k in range(2)]                            # cord that holds the wooden lid
    for a in (.5 + np.pi / 4, .5 + np.pi * 3 / 4, .5 + np.pi * 5 / 4, .5 + np.pi * 7 / 4): u = A([math.cos(a), math.sin(a), 0]); P = [A(c) + u * (f(rn) + .004) + Z * rn, A(c) + u * (R * .90) + Z * (H0 * .985), A(c) + u * (R * .875) + Z * (H0 + .0185), A(c) + u * (R * .45) + Z * (H0 + .036), A(c) + Z * (H0 + .050)]; tube(b, path(0, P, 0, 18), .0022, ROPE, 6, s("lc", a))
    [grip_rope(b, (e * W / 2, -.065 * e, .172), (e * W / 2, .065 * e, .172), X * e, s("gr", e), .0072, .045) for e in (-1, 1)]; loose_straw(b, (-.05, -D / 2 - .06, 0), .20, .05, 9, s("ls"))
    return res(b, [box_hull(-W / 2, W / 2, -D / 2, D / 2, 0, .21), disc_hull(R, .20, z0 + H0 + .03, 12, (-.14, 0)), disc_hull(R, .20, z0 + H0 + .03, 12, (.14, 0))], pivot=FLOOR, view=small_(.17, 54, .88, .36, az=-70), close=dict(at=(.0, -.12, .22), dist=.72, az=-84, pitch=16), notes="Two storage jars that were broken and riveted together again with bent brass wire, bedded in straw in a slatted carrying box. One has its own stacking lid, the other a wooden one tied down with cord.")

# ---------------------------------------------------------------- 2889 stapled amphora on a carrying frame
@lean(.8)
def frame_amphora(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R, H = .150, .64; ya = -.185; z0 = .070; q = PBuf(); amphora(q, R, H, s("am"), TERRA, None, False)
    P_ = A([(R * .10, .002), (R * .16, .016), (R * .20, H * .08), (R * .40, H * .17), (R * .72, H * .29), (R * .94, H * .43), (R, H * .56), (R * .95, H * .67), (R * .74, H * .755), (R * .42, H * .81), (R * .30, H * .85)]); f = lambda z: float(np.interp(z, P_[:, 1], P_[:, 0])); crack(q, f, -2.25, H * .575, -1.05, H * .725, s("ck"), 8); crack(q, f, -1.72, H * .655, -1.95, H * .50, s("c2"), 3)
    for i, z in enumerate(np.arange(H * .20, H * .49, .0165)): loop(q, (0, 0, z), f(z) + .0075, .0092, Z, STRAW, s("ss", i), 44, 7)                                            # plaited straw sleeve
    [tube(q, A([((f(z) + .0165) * math.cos(a), (f(z) + .0165) * math.sin(a), z) for z in np.linspace(H * .195, H * .50, 14)]), .0032, ROPE, 6, s("sv", a)) for a in np.arange(8) * np.pi / 4 + .2]; rnd(q, [(0, -.016), (R * .19, -.016), (R * .205, .004), (R * .27, .006), (R * .27, .022), (0, .023)], (0, 0, H), CORKM_, s("co"), 22); b.merge(q.xform(rot("z", .25), A([0, ya, z0])))
    for e in (-1, 1): beam(b, (e * .175, .018, .0), (e * .135, .018, .98), .032, .036, OILED if e < 0 else TNEW, s("up", e), up=X, **(OLD if e < 0 else NEW)); beam(b, (e * .150, .000, .166), (e * .150, -.340, .166), .034, .034, OILED, s("ar", e), up=Z, **OLD); beam(b, (e * .150, -.318, .149), (e * .150, -.318, .0), .030, .030, OILED if e > 0 else TNEW, s("lg", e), up=X, **OLD); lash(b, (e * .150, -.318, .118), (e * .150, -.318, .145), .015, .015, .0030, s("ll", e), ROPE, X)
    [beam(b, (-x, .0175 - .0005 * i, z), (x, .0175 - .0005 * i, z), .045, .020, OILED if i != 2 else TNEW, s("ru", i), up=Y, **OLD) for i, (z, x) in enumerate(((.262, .1480), (.50, .1385), (.90, .1220)))]; [beam(b, (-.133, y, .166), (.133, y, .166), .030, .026, OILED, s("sh", y), up=Z, **OLD) for y in (-.322, -.040)]
    rg = f(.166 - z0) ; [loop(b, (0, ya, .160 + .012 * k), rg + .015 + .010 * k, .011, Z, ROPE, s("gr", k), 34, 8) for k in range(2)]; [tube(b, path(0, [(ex * (rg + .020), ya + ey * .012, .166), (ex * .075, ya + ey * .07, .168), (ex * .150, ya + ey * .115, .188), (ex * .150, ya + ey * .115, .144), (ex * .075, ya + ey * .07, .158), (ex * (rg + .020), ya + ey * .012, .160)], 0, 26), .0050, ROPE, 6, s("gt", ex, ey)) for ex in (-1, 1) for ey in (-1, 1)]                     # rope ring that holds the tip
    zz = z0 + H * .47; rr = f(H * .47) + .0235; [tube(b, path(0, [(-.142, .040, z), (-.150, -.01, z), (-rr * 1.0, ya, z), (-rr * .70, ya - rr * .72, z), (0, ya - rr, z), (rr * .70, ya - rr * .72, z), (rr * 1.0, ya, z), (.150, -.01, z), (.142, .040, z)], 0, 54), .0055, ROPE, 7, s("tr", z)) for z in (zz, zz - .013)]; zn = z0 + H * .845; [tube(b, path(0, [(-.128, .040, zn + .06), (-.10, -.02, zn + .04), (-.052, ya, zn), (0, ya - .052, zn), (.052, ya, zn), (.10, -.02, zn + .04), (.128, .040, zn + .06)], 0, 40), .0048, ROPE, 6, s("tn"))]
    for e in (-1, 1): strip(b, [(e * .085, .030, .80), (e * .098, .075, .815), (e * .108, .150, .72), (e * .112, .165, .56), (e * .118, .110, .38), (e * .130, .040, .29)], .038, .0050, LEATHER if e < 0 else CANVAS, s("ss", e), X, 44, (e * .1, 0, .56)); bolt(b, (e * .085, .0335, .80), Y, .006, s("bb", e))
    return res(b, [disc_hull(R + .01, z0 + .14, z0 + H, 12, (0, ya)), box_hull(-.19, .19, 0, .04, 0, .98), box_hull(-.17, .17, -.34, 0, 0, .19)], pivot=FLOOR, view=dict(CV, az=-56, eye=1.15, lens=56, fill=.88), close=dict(at=(0, -.28, z0 + H * .60), dist=.70, az=-74, pitch=12), notes="Amphora with a riveted shoulder, carried upright on a back frame: straw sleeve, rope ring for its pointed foot, two ropes round the body and one at the neck. The frame stands on four feet; its shoulder straps, one replaced by canvas, hang at the back (+Y).")
CORKM_ = tint_instance("M_BM_BarkPale", "Cork", (.86, .62, .42), False)

# ---------------------------------------------------------------- 2890 mended pannier with leather bottom
@lean(.75)
def mended_pannier(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); a, c, H, p, k0 = .255, .185, .40, 4., .80; z0 = .030; S0 = superell(a, c, p, 90); fk = lambda t: k0 + (1 - k0) * max(0., t) ** .8; weave_form(b, S0, fk, H, s("wv"), 30, .0080, z0, WILLOW, 2.0); NW = tint_instance(WILLOW, "Peeled", (1.55, 1.42, 1.16), False)
    S1 = np.vstack([S0, S0[:1]]); L_ = np.r_[0, np.cumsum(np.hypot(*np.diff(S1, axis=0).T))]; pt = lambda u, t, o: (lambda q: A([q[0], q[1], z0 + H * t]))(A([np.interp((u % 1) * L_[-1], L_, S1[:, i]) for i in (0, 1)]) * (fk(t) + o / .22)); g = np.random.default_rng(seed)
    u0, u1 = .690, .792
    for j in range(13): t = .50 + .034 * j; uu = np.linspace(u0 - .006 * (j % 3), u1 + .006 * ((j + 1) % 3), 27); tube(b, A([pt(u, t, .0145 + (1 if j % 2 else -1) * .0042 * math.cos((u - u0) / (u1 - u0) * 6 * np.pi)) for u in uu]), .0062, NW, 6, s("nw", j), grime=.2)                          # new rods woven over the hole
    [tube(b, A([pt(u0 + (u1 - u0) * (k + .5) / 6, t, .0140) for t in np.linspace(.46, .955, 8)]), .0055, NW, 6, s("ns", k), grime=.2) for k in range(6)]
    n = 84; ts = np.linspace(-.075, .235, 9); rows = [[A([S1[int(i * 90 / n) % 90][0] * k, S1[int(i * 90 / n) % 90][1] * k, .0075]) for i in range(n + 1)] for k in (.05, .40, .70)]; G = A(rows + [[pt(i / n, t, .0235 if t > -.05 else .010) if t > -.07 else pt(i / n, t, -.008) for i in range(n + 1)] for t in ts[1:]]); G[:, -1] = G[:, 0]; G[:, :, 2] = np.maximum(G[:, :, 2], .0042); slab_grid(b, np.swapaxes(G, 0, 1), .0042, BROWNL, s("lb"), grime=.6)
    P = A([pt(u, .222, .0262) for u in np.linspace(0, 1, 90)]); N = A([unit([q[0] / a ** 2, q[1] / c ** 2, 0]) for q in P]); stitch(b, P, N, s("st"), .022, .013, .0014, CANVAS, .012)
    lid = PBuf(); lid_S = [(x * 1.045, y * 1.06) for x, y in S0]; slab(lid, ccw(lid_S), (A([0, 0, .016]), X3), .016, OILED, s("ld"), .003); [beam(lid, (x, -c * .92, .0235), (x, c * .92, .0235), .038, .014, TNEW if x > 0 else OILED, s("lb", x), up=Z, **OLD) for x in (-.13, .13)]; zt = z0 + H + .012; b.merge(lid.xform(t=(0, 0, zt)))
    for x in (-.13, .13): strip(b, [(x, c * 1.02 + .020, zt - .10), (x, c * 1.08 + .010, zt - .01), (x, c * 1.03, zt + .030), (x, c * .80, zt + .0345), (x, 0, zt + .0345), (x, -c * .80, zt + .0345), (x, -c * 1.03, zt + .030), (x, -c * 1.08 - .010, zt - .01), (x, -c * 1.0 - .022, zt - .14)], .024, .0040, LEATHER if x < 0 else BROWNL, s("sr", x), X, 60, (x, 0, zt - .12)); buckle(b, (x, -c * 1.01 - .0245, zt - .095), Z, -Y, .017, s("bk", x), BRASS)
    for e in (-1, 1): hp = pt(0 if e > 0 else .5, .82, .012); tube(b, path(0, [hp + A([0, -.060, 0]), hp + A([e * .030, -.052, .026]), hp + A([e * .042, 0, .040]), hp + A([e * .030, .052, .026]), hp + A([0, .060, 0])], 0, 24), .0085, ROPE if e < 0 else WILLOW, 8, s("hd", e))
    return res(b, [box_hull(-a * .86, a * .86, -c * .86, c * .86, 0, z0 + H * .5), box_hull(-a * 1.05, a * 1.05, -c * 1.06, c * 1.06, z0 + H * .5, zt + .034)], pivot=FLOOR, view=small_(.21, 54, .88, .36, az=-62), close=dict(at=(-.02, -.20, .22), dist=.72, az=-84, pitch=14), notes="Travel basket that has been mended three times: a leather bottom sewn round the foot, fresh peeled rods woven over a hole in front, a board lid with straps in place of the lost wicker one; one handle is rope. Closed; the basket behind it is hollow.")
