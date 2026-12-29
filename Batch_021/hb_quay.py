"""ORRA-0581 to 0585 and 1081 to 1085: wharf decks with their piles, quay walls, mooring gear."""
from harbor_base import *

# ---------------------------------------------------------------- decks
def jetty_finger(seed):
    ctx = Ctx(seed); b = ctx.b; L_, W = 3., 1.4
    planks(b, 0, L_, -W / 2, W / 2, seed, "v", 0., .040, .15, .23, .018, joists=(-.46, .46), rag=.022, moss=.2)
    for s in (-1, 1): p0, p1 = V(.0, s * .46, -.115), V(L_, s * .46, -.115); logwood(b, [(0, 0), (.066, 0), (.072, L_ / 2), (.066, L_), (0, L_)], key_seed(seed, "st", s), n=14, checks=1, O=p0, axis=p1 - p0)
    for s in (-1, 1): tb(b, FL, .004, L_ - .004, s * (W / 2 - .045) - .03, s * (W / 2 - .045) + .03, .0, .038, TIMBER, key_seed(seed, "kb", s), checks=1, step=.6, r=.012, fix=(.4, 1.5, 2.6)); [bolt(b, (x, s * (W / 2 - .045), .038), (0, 0, 1), .009, 3) for x in (.4, 1.5, 2.6)]
    ctx.hbox(0, L_, -W / 2, W / 2, -.18, 0); [ctx.hbox(0, L_, s * .655 - .03, s * .655 + .03, 0, .04) for s in (-1, 1)]
    return hdone(ctx, module=(L_, 0, 0), tiles=("x",), pivot="start of the run on the centre line, z = 0 at the plank tops", connections=[("x-", (0, 0, 0), (-1, 0, 0)), ("x+", (L_, 0, 0), (1, 0, 0)), ("bent", (1.5, 0, 0), (0, 0, -1))], view=dict(az=-52, eye=1.9, ground_z=-1.5), close=dict(at=(2.2, -.5, 0), az=-55, pitch=26, dist=1.9),
        notes="Finger jetty for skiffs: 1.4 m wide, two round pole stringers, loose cross planks, low toe rails. Runs straight out from a quay when turned by -90 degrees (Blender) with x = 0 on the quay edge. One WharfDeck_PoleBent at `bent` per module. Too light for carts.")
def pole_bent(seed):
    ctx = Ctx(seed); b = ctx.b
    for s, top in ((-1, .95), (1, -.05)):
        p0, p1 = V(0, s * 1.02, -4.6), V(0, s * .60 if top < 0 else s * .76 + s * .0, top); p1 = V(.0, s * (.66 if top < 0 else .765), top); pile(b, p0, p1, .070, key_seed(seed, "p", s), seg=12, taper=.18); growth(b, p0, p1, .070, key_seed(seed, "g", s), 14, 50)
        q = p0 + (p1 - p0) * ((-.255 - p0[2]) / (p1[2] - p0[2])); wraps(b, q - (0, 0, .055), .082, .010, 5, key_seed(seed, "w", s))
        ctx.hulls.append([tuple(p + (u, v, 0)) for p in (p0, p1) for u in (-.075, .075) for v in (-.075, .075)])
    logwood(b, [(0, 0), (.058, .01), (.064, .9), (.060, 1.79), (0, 1.8)], key_seed(seed, "cr"), n=14, checks=1, O=(.0, -.9, -.247), axis=(0, 1, 0)); beam_ = V(.075, -.88, -.62), V(.075, .86, -2.05); logwood(b, [(0, 0), (.038, 0), (.042, 1.1), (.036, 2.24), (0, 2.24)], 7, n=10, checks=0, O=beam_[0], axis=beam_[1] - beam_[0])
    for p in (V(.075, -.86, -.64), V(.075, .84, -2.03)): wraps(b, p - (0.02, 0, .03), .050, .009, 3, 5, (1, .1, 0))
    wraps(b, (0, -.768, .50), .073, .012, 3, key_seed(seed, "ml")); line(b, (.03, -.84, .54), (.10, -.86, -.7), -.02, .012, 5)
    return hdone(ctx, module=None, pivot="on the centre line of the jetty, z = 0 at deck level; feet at -4.6", connections=[("deck", (0, 0, 0), (0, 0, 1))], view=dict(az=-58, eye=2.2, fill=.95), close=dict(at=(0, -.7, -.1), az=-60, pitch=10, dist=1.9),
        notes="Two raking poles with a lashed cross pole for ORRA-0581. The -Y pole stands 0.95 m above the deck as a mooring stake; turn copies by 180 degrees to change sides. Move it only sideways: weed and barnacles are placed for the tide levels.")
def deck_cargo(seed):
    ctx = Ctx(seed); b = ctx.b; L_, W, t = 6., 6., .075; ty = (-3.5, -2.5); a, c = -3.78, -2.22
    fr45 = (V(0, 0, 0), np.stack([(math.sqrt(.5), math.sqrt(.5), 0), (-math.sqrt(.5), math.sqrt(.5), 0), (0, 0, 1.)], 1)); inv = lambda P: [(p[0] * math.sqrt(.5) + p[1] * math.sqrt(.5), -p[0] * math.sqrt(.5) + p[1] * math.sqrt(.5)) for p in P]
    strip_boards(b, fr45, inv(rect(0, L_, c, -.004)), key_seed(seed, "d0"), .20, .27, -t, 0., BLEACH, grime=.55, moss=.1); fr2 = (V(0, 0, 0), np.stack([(-math.sqrt(.5), math.sqrt(.5), 0), (-math.sqrt(.5), -math.sqrt(.5), 0), (0, 0, 1.)], 1)); in2 = lambda P: [(-p[0] * math.sqrt(.5) + p[1] * math.sqrt(.5), -p[0] * math.sqrt(.5) - p[1] * math.sqrt(.5)) for p in P]
    strip_boards(b, fr2, in2(rect(0, L_, -W + .30, a)), key_seed(seed, "d1"), .20, .27, -t, 0., BLEACH, grime=.55, moss=.1)
    for y in ty: tb(b, FL, .003, L_ - .003, y - .15, y + .15, -.14, .0, TIMBER, key_seed(seed, "bk", y), checks=2, step=.8, r=.010); flat(b, FL, rect(.004, L_ - .004, y - .035, y + .035), .022, .022, IRON, 5, .35); [bolt(b, (x, y + s * .055, .0), (0, 0, 1), .010, 3) for x in np.arange(.4, L_, .8) for s in (-1, 1)]
    planks(b, 0, L_, ty[0] + .153, ty[1] - .153, key_seed(seed, "mid"), "u", 0., t, .16, .19, .006); planks(b, 0, L_, a, ty[0] - .153, key_seed(seed, "m2"), "u", 0., t, .10, .14, .004); planks(b, 0, L_, ty[1] + .153, c, key_seed(seed, "m3"), "u", 0., t, .10, .14, .004)
    for k, y in enumerate((-.35, -1.15, -1.95, -2.5, -3.5, -4.15, -4.95, -5.72)): lo = -.42; hi = -.142 if y in ty else -t - .002; tb(b, FL, .003, L_ - .003, y - .08, y + .08, lo, hi, TIMBER, key_seed(seed, "j", k), checks=1, step=1.2, grime=.8)
    for x in (1.5, 4.5):
        for s in (-1, 1): tb(b, FL, x + s * .20 - .085, x + s * .20 + .085, -W + .06, -.05, -.74, -.422, TIMBER, key_seed(seed, "cap", x, s), "v", checks=2, step=1., r=.012, grime=.85)
        for y in (-.9, -2.9, -4.9): rod(b, (x - .33, y - .28, -.58), (x + .33, y - .28, -.58), .014, IRON, 3); [bolt(b, (x + s * .287, y - .28, -.58), (s, 0, 0), .020, 4) for s in (-1, 1)]
    tb(b, FL, .003, L_ - .003, -W, -W + .30, -.22, .0, TIMBER, key_seed(seed, "edge"), checks=2, step=1., r=.014)                 # outer edge beam and bull rail on blocks
    for x in (.55, 2.2, 3.8, 5.45): tb(b, FL, x - .26, x + .26, -W + .03, -W + .27, .0, .12, TIMBER, key_seed(seed, "bl", x), checks=0, r=.012); bolt(b, (x, -W + .15, .372), (0, 0, 1), .022, 5)
    tb(b, FL, .003, L_ - .003, -W + .025, -W + .275, .12, .37, TIMBER, key_seed(seed, "bull"), checks=2, step=.6, r=.028, wear=.012, grime=.7)
    for x in (.0, L_): lobox(b, (.30, .010, .11), (np.clip(x, .16, L_ - .16), -W + .019, .245), hk.X3, IRON, 5, .0005, .8)
    ctx.hbox(0, L_, -W, 0, -.42, 0); ctx.hbox(0, L_, -W + .025, -W + .275, 0, .37); [ctx.hbox(x - .29, x + .29, -W + .06, -.05, -.74, -.42) for x in (1.5, 4.5)]
    return hdone(ctx, module=(L_, 0, 0), pivot="shore corner: x = 0 start of the run, y = 0 on the quay face, deck reaches to y = -6, z = 0 at the plank tops", connections=[("shore", (3, 0, 0), (0, 1, 0)), ("sea", (3, -W, 0), (0, -1, 0)), ("x-", (0, -3, 0), (-1, 0, 0)), ("x+", (L_, -3, 0), (1, 0, 0)), ("bent 1", (1.5, 0, 0), (0, 0, -1)), ("bent 2", (4.5, 0, 0), (0, 0, -1)), ("track", (0, -3, .022), (-1, 0, 0))], view=dict(az=-56, eye=3.0, ground_z=-1.9), close=dict(at=(2.6, -5.2, 0), az=-62, pitch=24, dist=3.),
        notes="Cargo wharf, 6 x 6 m: 75 mm planks laid diagonally, a cart track of two strap rails (1.0 m between centres) that stand 22 mm proud, and a raised edge timber. Joists run along x on double cap beams 3 m apart. One WharfDeck_CargoBent at each bent point. The diagonal boards are cut at both ends, so pieces meet in a straight joint.")
def cargo_bent(seed):
    ctx = Ctx(seed); b = ctx.b; ys = (-.9, -2.9, -4.9); r_ = .185
    for y in ys:
        pile(b, (0, y, DEEP - 1), (0, y, -.425), r_, key_seed(seed, "p", y), taper=.12); growth(b, (0, y, DEEP - 1), (0, y, -.425), r_, key_seed(seed, "g", y), 34, 130); band(b, r_ * 1.02, -.86, -.80, .008, 4, (0, y, 0)); ctx.hulls.append([(u, y + v, z) for u, v, z in disc_hull(.20, DEEP - 1, -.43, 8)])
    p0, p1 = V(0, -7.1, DEEP - 1), V(0, -5.42, -.62); pile(b, p0, p1, .16, key_seed(seed, "rk"), taper=.12); growth(b, p0, p1, .16, key_seed(seed, "gr"), 26, 100); ctx.hulls.append([tuple(p + (u, v, 0)) for p in (p0, p1) for u in (-.16, .16) for v in (-.16, .16)])
    for s in (-1, 1):
        x = s * (r_ + .055); tb(b, FL, x - .05, x + .05, -5.55, -.55, -1.32, -1.08, TIMBER, key_seed(seed, "wa", s), "v", checks=2, step=.7, r=.012, fix=ys); [bolt(b, (x + s * .05, y, -1.20), (s, 0, 0), .020, 3) for y in (*ys, -5.40)]
        for a, c in (((-1.02, -1.4), (-2.78, -3.2)) if s > 0 else ((-3.02, -1.4), (-4.78, -3.2)),): ts(b, (x, a[0], a[1]), (x, c[0], c[1]), .085, .20, TIMBER, key_seed(seed, "x", s), up=(0, 0, 1), checks=1); [bolt(b, (x + s * .043, y, z), (s, 0, 0), .018, 5) for y, z in ((a[0] - .05, a[1] - .05), (c[0] + .05, c[1] + .05))]
    return hdone(ctx, module=None, spots=[(s * .24, y, -1.2, .7, .05) for s in (-1, 1) for y in ys], pivot="under the shore edge of the deck (y = 0), z = 0 at deck level; heads at -0.43 between the double cap beams, feet at -7", connections=[("deck", (0, 0, 0), (0, 0, 1))], view=dict(az=-28, eye=2.6, fill=.95), close=dict(at=(.2, -2.9, -1.2), az=-24, pitch=6, dist=3.),
        notes="Three piles of 0.37 m, one raking pile against the push of ships, two walings and cross braces. For ORRA-1081.")

# ---------------------------------------------------------------- quay walls
def quay_low(seed):
    ctx = Ctx(seed); b = ctx.b; L_ = 3.; zl = -.55; yb = .95; r = np.random.default_rng(seed)
    masonry_box(b, .002, L_ - .002, yb + .12, yb + .62, zl - .3, -.13, 1); coursed(b, frame((0, yb, 0), (0, -1, 0)), 0, L_, [.20, .21], .34, .62, 911, zl, periodic=True, depth=.24, dome=.022, amp=.010, joint=.018, moss=.25)           # low back wall of rough stone
    st = courses(L_, [.14], .55, .95, 912, 0, -.14, True, 0.); [hew(b, (c - a - .012, .44, .138), ((a + c) / 2, yb + .20, -.07), I3, LIME, sid, r=.022, amp=.006, chips=.022, moss=.2, grime=.5) for a, c, _, _, sid in st]
    st = courses(L_, [.14], .60, 1.05, 913, 0, zl - .14, True, 0.); [hew(b, (c - a - .012, 1.02, .138), ((a + c) / 2, .475, zl - .07), I3, LIME, sid, r=.026, amp=.007, chips=.024, moss=.25, grime=.6) for a, c, _, _, sid in st]                    # ledge to step into a boat
    masonry_box(b, .002, L_ - .002, .20, yb + .5, BED + .8, zl - .145, 2); r2 = np.random.default_rng(5); z = zl - .15; k = 0
    while z > -3.0:                                                                  # campshedding: planks held by posts
        h = min(r2.uniform(.21, .27), z + 3.02); h = h if h > .10 else .10; tb(b, FR, .002, L_ - .002, z - h + .006, z, -.185, -.125 + r2.uniform(-.004, .004), TIMBER, key_seed(seed, "cs", k), checks=1, step=.8, r=.008, grime=.8); z -= h; k += 1
    for x in (.5, 1.5, 2.5): pile(b, (x, -.02, -4.2), (x, .045, zl + .03 - .17), .082, key_seed(seed, "po", x), seg=12, taper=.08); growth(b, (x, -.02, -4.2), (x, .045, zl - .2), .082, key_seed(seed, "g", x), 8, 34); ctx.hulls.append([(x + u, .01 + v, q) for u, v, q in disc_hull(.09, -4.2, zl - .15, 6)])
    P = np.c_[clusters(20, 8, (.12, .02), (.1, -2.7), (L_ - .1, HIGH - .15), seed)]; fronds(b, np.c_[P[:, 0], 0 * P[:, 0] + .12, P[:, 1]], np.tile([0, -1., 0], (len(P), 1)), .24, .026, seed)
    ctx.hbox(0, L_, .0, yb + .62, -3.2, zl); ctx.hbox(0, L_, yb, yb + .62, zl, 0)
    return hdone(ctx, clips=tile_clips(0, L_, cap=True), module=(L_, 0, 0), pivot="start of the run on the water edge of the ledge (y = 0), z = 0 at the walking surface behind it", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L_, 0, 0), (1, 0, 0)), ("ledge", (1.5, .4, zl), (0, -1, 0))], view=dict(az=-122, eye=2.8, fill=.95), close=dict(at=(1.6, .3, -.5), az=-112, pitch=18, dist=2.4),
        notes="Low edge for small boats: a stone ledge 0.55 m below the quay and 0.95 m wide to step from, 0.35 m above high water, held by planks behind driven posts instead of a cut-stone wall. Reaches 3 m below the quay; for shallow basins only. The step of 0.55 m is too high to walk up; combine it with ORRA-0587.")
def quay_deep(seed):
    ctx = Ctx(seed); b = ctx.b; L_ = 6.; bt = 1 / 14; H_ = 7.; ca = 1 / math.hypot(1, bt); up = V(0, bt * ca, ca); fr = (V(0, .06, -.42), np.stack([(1, 0, 0), up, (0, -ca, bt * ca)], 1)); hs = [.58, .52, .55, .60, .50, .56, .54, .58, .52, .50, .57, .58]; s = sum(hs); lx0, lx1 = 2.62, 3.38
    lhs = lambda p: clip_poly(p, (1, 0), lx0 - .02); rhs = lambda p: clip_poly(p, (-1, 0), -(lx1 + .02)); inn = lambda q: q if q is not None and len(q) > 2 and abs(poly_area(q)) > .02 else None
    for side, f in ((0, lhs), (1, rhs)): wall_face(b, fr, courses(L_, hs, .95, 1.7, 1821, 0, -s, True, 0.), depth=.36, joint=.012, clip=lambda p, f=f: inn(f(np.asarray(p, float))), rr=.026, dome=.030, amp=.008, chips=.022, spacing=.085, moss=.12)
    fb = (fr[0], fr[1]); wall_face(b, (fr[0] - fr[1][:, 2] * .30, fr[1]), [(lx0 - .06, lx1 + .06, a, c, i) for i, (a, c) in enumerate(zip(np.r_[-s, -s + np.cumsum(hs)][:-1], -s + np.cumsum(hs)))], depth=.12, rr=.012, dome=.008, amp=.005, spacing=.09, moss=.2)    # back of the ladder recess
    for k in range(20): z = -.62 - .31 * k; p = fr[0] + up * (z + .42) / ca; q = p - fr[1][:, 2] * .10; [rod(b, q + V(lx0 - .05, 0, 0), q + V(lx1 + .05, 0, 0), .016, IRON, key_seed(seed, k), 8, grime=.8)]
    cr = lambda x0, x1: None
    masonry_box(b, .002, L_ - .002, .95, 1.5, -H_ + .01, -.44, 1); masonry_box(b, .002, lx0 - .12, .40, .96, -H_ + .02, -.43, 2); masonry_box(b, lx1 + .12, L_ - .002, .40, .96, -H_ + .02, -.43, 3)
    st = courses(L_, [.42], 1.0, 1.7, 1822, 0, -.42, True, 0.)
    for a, c, _, _, sid in st:
        for u0, u1 in ((a, min(c, lx0)), (max(a, lx1), c)):
            if u1 - u0 > .12: hew(b, (u1 - u0 - .010, .95, .418), ((u0 + u1) / 2, .425, -.209), I3, LIME, sid + int(u0 * 10), r=.050, amp=.007, chips=.030, moss=.08, grime=.5)
    hew(b, (lx1 - lx0 - .01, .55, .418), ((lx0 + lx1) / 2, .62, -.209), I3, LIME, 8, r=.03, amp=.006, chips=.02, grime=.7); [rod(b, (x, .12, .0), (x, .12, .11), .016, IRON, 3) for x in (lx0 - .13, lx1 + .13)]; [tube(b, [(x, .12, -.02), (x, .12, .52), (x, .17, .66), (x, .30, .72), (x, .48, .70), (x, .58, .60), (x, .60, -.02)], .020, IRON, 8, 5, grime=.5) for x in (lx0 - .13, lx1 + .13)]       # hand hoops
    for a, c, _, _, sid in courses(L_, [.16], .6, 1., 1823, 0, -.16, True, 0.): hew(b, (c - a - .010, .58, .158), ((a + c) / 2, 1.20, -.081), I3, LIME, sid, r=.014, amp=.004, chips=.012, moss=.2, grime=.55)
    for x in (.9, 5.1):                                                               # fender timbers on iron shoes
        O2 = fr[0] + V(x, 0, 0); f2 = (O2, fr[1]); tb(b, f2, -.15, .15, -4.9, .36, .012, .262, TIMBER, key_seed(seed, "fe", x), "v", checks=3, step=.8, r=.03, wear=.014, fix=(-.6, -2.4, -4.2), grime=.75)
        for v in (-.6, -2.4, -4.2): [strap(b, f2, u0, u1, v - .05, v + .05, .0, key_seed(x, v), .012, 1) for u0, u1 in ((-.32, -.15), (.15, .32))]; sweep(b, [f2[1] @ V(u, v, w) + O2 for u, w in ((-.158, .01), (-.158, .268), (.158, .268), (.158, .01))], .10, .010, up, IRON, 5, .8); bolt(b, f2[1] @ V(0, v, .274) + O2, fr[1][:, 2], .018, 4)
        P = f2[1] @ np.stack([np.random.default_rng(int(x)).uniform(-.14, .14, 60), np.random.default_rng(int(x) + 1).uniform(-2.2, -.9, 60), np.full(60, .265)]); fronds(b, P.T + O2, np.tile(fr[1][:, 2], (60, 1)), .26, .028, key_seed(seed, "fr", x)); ctx.hulls.append([tuple(f2[1] @ V(u, v, w) + O2) for u in (-.15, .15) for v in (-4.9, .36) for w in (0, .262)])
    q = clusters(46, 9, (.12, .02), (.1, LOW - .8), (L_ - .1, HIGH - .15), seed); q = q[(np.abs(q[:, 0] - 3) > .45)]; Y = .06 + (q[:, 1] + .42) * bt - .012; fronds(b, np.c_[q[:, 0], Y, q[:, 1]], np.tile(fr[1][:, 2], (len(q), 1)), .27, .028, seed + 2)
    q = clusters(40, 14, (.10, .08), (.1, MEAN - .7), (L_ - .1, HIGH + .06), seed + 3); q = q[(np.abs(q[:, 0] - 3) > .45)]; barnacles(b, np.c_[q[:, 0], .06 + (q[:, 1] + .42) * bt - .014, q[:, 1]], np.tile(fr[1][:, 2], (len(q), 1)), seed + 4, .013)
    y7 = .06 + (-H_ + .42) * bt
    for x0, x1 in ((0, lx0), (lx1, L_)): ctx.hulls.append([(x, y, z) for x in (x0, x1) for y, z in ((-.05, 0), (1.5, 0), (1.5, -H_), (y7, -H_))])
    ctx.hulls.append([(x, y, z) for x in (lx0, lx1) for y, z in ((.36, 0), (1.5, 0), (1.5, -H_), (y7 + .3, -H_))])
    return hdone(ctx, clips=tile_clips(0, L_, cap=True), module=(L_, 0, 0), pivot="start of the run on the quay edge: y = 0 at the wall line, coping 0.05 m in front of it, z = 0 at the walking surface", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (L_, 0, 0), (1, 0, 0)), ("ladder", (3., .2, 0), (0, -1, 0)), ("water side", (3, -.05, 0), (0, -1, 0))], view=dict(az=-122, eye=4.4, fill=.95), close=dict(at=(3.6, 0, -.8), az=-116, pitch=10, dist=3.6),
        notes="Deep-water quay for cargo boats, 7 m high, face sloping back 1 in 14 so that hulls lie against the two timber fenders. Large stones, 0.42 m coping, a ladder recess with iron rungs and hand hoops in the middle. The foot stands 0.47 m in front of the coping. Do not mix with ORRA-0082 in one straight run without a corner between them.")

# ---------------------------------------------------------------- mooring gear
def boat_stake(seed):
    ctx = Ctx(seed); b = ctx.b; p0, p1 = V(-.16, .03, -4.2), V(.10, -.02, 1.05); pile(b, p0, p1, .062, key_seed(seed, "p"), seg=14, taper=.22, amp=.007, head=.05); growth(b, p0, p1, .062, seed + 1, 14, 60); ax = unit(p1 - p0); at = lambda z: p0 + (p1 - p0) * ((z - p0[2]) / (p1[2] - p0[2]))
    B = basis(ax); loop(b, at(.02), .105, .013, ax, IRON, 3, 26, 8, grime=.75); [rod(b, at(z) - B[:, 0] * .13, at(z) + B[:, 0] * .13, .016, TIMBER, 5, 10) for z in (.72,)]        # sliding ring, belaying pin
    wraps(b, at(.60), .066, .011, 4, 6, ax); q = at(.02) + B[:, 0] * .105; line(b, q, q + V(.04, -.10, -.95), .02, .011, 7); line(b, at(.62) + B[:, 1] * .08, q, .10, .011, 8)
    ctx.hulls.append([tuple(p + (u, v, 0)) for p in (p0, p1) for u in (-.07, .07) for v in (-.07, .07)])
    return hdone(ctx, module=None, pivot="axis of the stake at quay level; foot at -4.2 (0.16 m off the axis), head at +1.05", connections=[("line", tuple(np.round(at(.7), 3)), (0, -1, 0))], view=dict(az=-60, eye=2.2, fill=.95), close=dict(at=(.06, 0, .5), az=-62, pitch=8, dist=1.4),
        notes="Slender, slightly leaning stake for skiffs, 0.12 m thick, with a pin and an iron ring that slides with the tide. Push it into mud beside a finger jetty or in open shallow water.")
def dolphin(seed):
    ctx = Ctx(seed); b = ctx.b; zt = 1.25; ps = [(V(0, 0, -7), V(0, 0, zt + .35), .19)] + [(V(1.35 * math.cos(a), 1.35 * math.sin(a), -7), V(.385 * math.cos(a), .385 * math.sin(a), zt - .12 * (k % 2)), .175) for k, a in enumerate(np.arange(6) * math.pi / 3 + .2)]
    for k, (p0, p1, r_) in enumerate(ps): pile(b, p0, p1, r_, key_seed(seed, "p", k), taper=.10, amp=.012); (growth(b, p0, p1, r_, key_seed(seed, "g", k), 22, 80) if k else None); ctx.hulls.append([tuple(p + r_ * V(math.cos(t), math.sin(t), 0)) for p in (p0, p1) for t in np.arange(6) * math.pi / 3])
    def hull_loop(z, off):                                                                # outline round the six outer piles at height z
        c = [p0 + (p1 - p0) * ((z - p0[2]) / (p1[2] - p0[2])) for p0, p1, _ in ps[1:]]; out = []
        for k, p in enumerate(c): a = k * math.pi / 3 + .2; out += [p[:2] + (.183 + off) * V(math.cos(t), math.sin(t)) for t in np.linspace(a - math.pi / 6, a + math.pi / 6, 5)]
        return np.array(out)
    for z, h in ((.62, .09), (-.42, .09)): P = hull_loop(z, .008); n = len(P); sweep(b, np.c_[np.vstack([P, P[:2]]), np.full(n + 2, z)], h, .012, (0, 0, 1), IRON, key_seed(seed, z), .75); [bolt(b, (*(hull_loop(z, .012)[5 * k + 2]), z), (math.cos(k * math.pi / 3 + .2), math.sin(k * math.pi / 3 + .2), 0), .018, 3) for k in range(6)]
    P = hull_loop(.18, .035); q = np.r_[np.arange(30), 0]; chain(b, np.c_[P[q], .18 + .02 * np.sin(q * .7)], .014, seed); g = np.random.default_rng(3)
    for k in range(4): P = hull_loop(.30 + .036 * k, .020 + .003 * (k % 2)); tube(b, np.c_[P, .30 + .036 * k + .004 * np.sin(np.arange(30) + k)], .018, ROPE, 7, 5 + k, closed=True, grime=.6)
    lathe(b, [(.235, -.06), (.243, -.055), (.243, .0), (.16, .07), (.05, .105), (0, .110)], ps[0][1] - (0, 0, .015), n=20, mat=LEAD, seed=5, grime=.5); lathe(b, [(.0, -.05), (.235, -.06)], ps[0][1] - (0, 0, .015), n=20, mat=LEAD, seed=5)
    return hdone(ctx, module=None, spots=[(.56 * math.cos(a), .56 * math.sin(a), z, .8, .06) for a in np.arange(6) * math.pi / 3 + .2 for z in (.55, -.48)], pivot="axis of the middle pile at quay level; feet at -7, spread 1.35 m; middle pile ends at +1.6", connections=[("line", (0, -.58, .35), (0, -1, 0))], view=dict(az=-60, eye=2.6, fill=.95), close=dict(at=(0, 0, .5), az=-62, pitch=10, dist=3.2),
        notes="Cluster of seven piles that takes the pull of a cargo boat: outer piles lean in and are held by two iron bands. 1.15 m across at the head, 3.1 m at the foot. Stands free in the water off a cargo wharf.")
def tide_rod(seed):
    ctx = Ctx(seed); b = ctx.b; y = -.115; z0, z1 = -2.72, -.10
    for z in (z0 + .10, (z0 + z1) / 2 + .1, z1 - .10):
        hew(b, (.30, .16, .24), (0, .052, z), I3, LIME, key_seed(seed, z), r=.020, amp=.004, chips=.016, grime=.6, moss=.1); flat(b, FR, rect(-.075, .075, z - .075, z + .075), .038, .010, seed=3); [bolt(b, (sx * .052, -.038, z + sz * .052), (0, -1, 0), .009, 4) for sx in (-1, 1) for sz in (-1, 1)]; rod(b, (0, -.03, z), (0, y + .012, z), .017, IRON, 5, 10); lathe(b, [(.021, -.03), (.034, -.03), (.034, .03), (.021, .03), (.021, -.03)], (0, y, z), n=14, seed=6, grime=.7)
    rod(b, (0, y, z0 - .04), (0, y, z1 + .04), .0185, IRON, 7, 12, grime=.55); lathe(b, [(.0, -.012), (.035, -.012), (.035, .012), (.0, .012)], (0, y, z0 - .05), n=12, seed=2)
    zr = -1.42; loop(b, (0, y, zr), .034, .010, (0, .25, 1.), IRON, 8, 16, 7, grime=.4); loop(b, (.0, y - .122, zr - .055), .088, .012, (1, .1, .2), IRON, 9, 26, 8, grime=.45); line(b, (.0, y - .19, zr - .11), (.10, y - .24, zr - 1.0), .02, .011, 5); line(b, (.015, y - .19, zr - .10), (-.10, y - .35, zr - .45), .06, .011, 6)
    q = clusters(7, 6, (.05, .04), (-.13, z0), (.13, HIGH - .2), seed); fronds(b, np.c_[q[:, 0], 0 * q[:, 0] - .02, q[:, 1]], np.tile([0, -1., 0], (len(q), 1)), .14, .02, seed); ctx.hbox(-.06, .06, y - .05, 0, z0, z1)
    return hdone(ctx, module=None, spots=[(0, -.05, z, .5, .05) for z in (z1 - .16, -1.4)], pivot="on the quay face at the walking level; the rod runs from -2.8 to -0.06", connections=[("wall", (0, 0, 0), (0, 1, 0)), ("line", (0, -.3, -1.5), (0, -1, 0))], view=dict(az=-58, eye=1.5, fill=.95), close=dict(at=(0, -.12, -1.4), az=-60, pitch=6, dist=1.2),
        notes="Mooring ring for small boats that rises and falls with the tide on an iron rod, so that nobody has to tend the line. The three stones bed 0.13 m into the wall. Fits ORRA-0082; not the sloping wall ORRA-1082.")
def chain_ring(seed):
    ctx = Ctx(seed); b = ctx.b; W, H_ = 1.5, 1.2; zt = -.50; f = frame((0, 0, zt - H_ / 2), (0, -1, 0)); c = (0, .03); rx, rz = .36, .34
    n = 40; lp = [(c[0] + rx * math.cos(t), c[1] + rz * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n, endpoint=False)]
    for k in range(12):                                                                 # stones laid round the pocket
        a0, a1 = 2 * math.pi * k / 12, 2 * math.pi * (k + 1) / 12; ex = lambda t: 1 / max(abs(math.cos(t)) / (W / 2), abs(math.sin(t)) / (H_ / 2)); e = .012 / .4; q = [(c[0] + rx * math.cos(a0 + e), c[1] + rz * math.sin(a0 + e)), (ex(a0 + .010) * math.cos(a0 + .010), ex(a0 + .010) * math.sin(a0 + .010))]; m = [t for t in (math.atan2(H_, W), math.pi - math.atan2(H_, W), math.pi + math.atan2(H_, W), 2 * math.pi - math.atan2(H_, W)) if a0 + .03 < t < a1 - .03]
        q += [(ex(t) * math.cos(t), ex(t) * math.sin(t)) for t in m] + [(ex(a1 - .010) * math.cos(a1 - .010), ex(a1 - .010) * math.sin(a1 - .010)), *[(c[0] + rx * math.cos(t), c[1] + rz * math.sin(t)) for t in np.linspace(a1 - e, a0 + e, 6)[:-1]]]; bracket(b, (f[0] + V(0, -.045, 0), f[1]), ccw(q), .40, key_seed(seed, k), LIME)          # front 45 mm before the wall face, like the collision box; 0.36 m deep in the wall
    ang = np.linspace(0, 2 * math.pi, n, endpoint=False); ex2 = lambda t: 1 / max(abs(math.cos(t)) / (W / 2 - .004), abs(math.sin(t)) / (H_ / 2 - .004)); ringplate(b, (f[0] + V(0, -.022, 0), f[1]), [(ex2(t) * math.cos(t), ex2(t) * math.sin(t)) for t in ang], np.array(lp) * 1.005, .10, GRIT, 9)      # mortar behind the joints
    tunnel(b, f, np.array(lp) * 1.012, -.0, -.34, LIME, grime=.7);          # behind the joints of the ring
    prism(b, ccw(lp), (f[0] + V(0, .33, 0), f[1]), .02, LIME, 5, grime=.85, wet=.3); O = f[0] + V(0, 0, .03)
    for s in (-1, 1): flat(b, frame(O + V(0, .33, 0), (0, -1, 0)), [(s * .02, -.05), (s * .30, -.035), (s * .30, .035), (s * .02, .05)], .02, .02, seed=4); bolt(b, O + V(s * .24, .31, 0), (0, -1, 0), .022, 5)
    lathe(b, [(0, .0), (.10, .0), (.10, .022), (.052, .034), (.045, .10), (0, .105)], O + V(0, .33, 0), (0, -1, 0), 18, IRON, 6, grime=.7); eye = O + V(0, .205, 0); loop(b, eye, .062, .024, (1, 0, 0), IRON, 7, 20, 9, grime=.5)
    pts = [eye + V(0, -.03, -.085), O + V(0, .02, -.235), O + V(.0, -.10, -.33), O + V(0, -.13, -.62), O + V(0, -.135, -.86)]; P = np.array(pts); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; at = lambda d: V(*[np.interp(d, s, P[:, k]) for k in range(3)]); nl = 5
    for k in range(nl):
        d = (k + .5) * s[-1] / nl; t = unit(at(d + .02) - at(d - .02)); B = basis(t); sd = B[:, k % 2]; a = np.arange(20) * 2 * math.pi / 20; tube(b, at(d) + (np.clip(np.cos(a) * 1.3, -1, 1) * .115)[:, None] * t + (np.sin(a) * .062)[:, None] * sd, .022, IRON, 8, key_seed(seed, "l", k), closed=True, grime=.7)
    loop(b, O + V(.0, -.135, -1.10), .205, .033, (.12, 1, 0), IRON, 9, 36, 10, grime=.45); q = clusters(10, 7, (.07, .03), (-.7, -1.7), (.7, -1.1), seed); q = q[np.hypot(q[:, 0], q[:, 1] - O[2]) > .42]; fronds(b, np.c_[q[:, 0], 0 * q[:, 0] - .05, q[:, 1]], np.tile([0, -1., 0], (len(q), 1)), .16, .024, seed)
    ctx.hbox(-W / 2, W / 2, -.045, .3, zt - H_, zt); ctx.hbox(-.21, .21, -.2, -.04, O[2] - 1.32, O[2] - .3)
    return hdone(ctx, module=None, spots=[(0, -.05, O[2] - .3, 1.2, .16)], pivot="on the quay face at the walking level; stone panel from -0.5 to -1.7", connections=[("wall", (0, 0, 0), (0, 1, 0)), ("line", (0, -.17, O[2] - 1.3), (0, -1, 0))], view=dict(az=-60, eye=1.2, fill=.95), close=dict(at=(0, -.1, O[2] - .3), az=-60, pitch=6, dist=2.2),
        notes="Ring of 0.41 m on five chain links, anchored in a round stone pocket so that nothing sticks out when a hull rubs along the wall. The panel is 0.40 m deep: it replaces a piece of wall, so set it in front of a gap or let it overlap the wall by 45 mm. Chain and ring are static.")
def kevel(seed):
    ctx = Ctx(seed); b = ctx.b
    tb(b, FL, -.42, .42, -.11, .11, 0, .10, TIMBER, key_seed(seed, "bs"), checks=1, r=.016, fix=(-.33, .33)); [bolt(b, (x, 0, .10), (0, 0, 1), .014, 3) for x in (-.36, .36)]
    for s in (-1, 1): P = [(s * .21 - .06, .10), (s * .21 + .06, .10), (s * .195 + .045, .34), (s * .195 + .030, .395), (s * .195 - .030, .395), (s * .195 - .045, .34)]; bracket(b, frame((0, -.055, 0), (0, -1, 0)), ccw(P), .11, key_seed(seed, "kn", s), TIMBER)
    logwood(b, [(0, -.47), (.030, -.47), (.040, -.44), (.052, -.25), (.050, 0), (.052, .25), (.040, .44), (.030, .47), (0, .47)], key_seed(seed, "br"), n=20, checks=1, O=(0, 0, .325), axis=(1, 0, 0)); wraps(b, (.05, 0, .325), .052, .012, 4, 5, (1, 0, 0)); line(b, (.15, -.05, .30), (.42, -.42, .012), .03, .012, 6)
    ctx.hbox(-.42, .42, -.11, .11, 0, .10); ctx.hbox(-.27, .27, -.06, .06, .1, .40); ctx.hbox(-.47, .47, -.05, .05, .27, .38)
    return hdone(ctx, wet=False, module=None, pivot="middle of the base on the deck", connections=[("line", (0, 0, .33), (0, -1, 0))], view=dict(az=-60, eye=1.3, fill=.95), close=dict(at=(0, 0, .25), az=-55, pitch=20, dist=1.2), notes="Belaying timber for small craft: a turned bar on two knees, 0.94 m long, 0.40 m high. Bolts onto finger jetties and the low quay.")
def twin_bitts(seed):
    ctx = Ctx(seed); b = ctx.b; a = .17; H_ = 1.02
    for y in (-.31, .31): tb(b, FL, -1.25, 1.25, y - .13, y + .13, 0, .24, TIMBER, key_seed(seed, "sl", y), checks=2, step=.7, r=.020, fix=(-.55, .55, -1.05, 1.05)); [(lathe(b, [(.06, 0), (.06, .008), (.0, .009)], (x, y, .24), n=14, seed=3), bolt(b, (x, y, .247), (0, 0, 1), .020, 3)) for x in (-1.05, 0, 1.05)]
    for s in (-1, 1):
        x = s * .55; tb(b, FL, x - a, x + a, -a, a, 0., H_ - .055, TIMBER, key_seed(seed, "po", s), "w", checks=2, step=.3, r=.030, wear=.012, fix=(.35,)); lathe(b, [(.10, 0), (.248, 0), (.248, .055), (.226, .072), (.10, .094), (0, .098)], (x, 0, H_ - .057), n=4, mat=IRON, seed=5, ref=(1, 1, 0), grime=.6); [bx(b, FL, x - a - .008, x + a + .008, -a - .008, a + .008, z, z + .055, IRON, 6, r=.004, grime=.7) for z in (.30, .86)]
        rod(b, (x, -.40, .74), (x, .40, .74), .027, IRON, 7, 12, grime=.5); wraps(b, (x, 0, .44), a * 1.13, .022, 3 + (s > 0), key_seed(seed, "ro", s))
    for s in (-1, 1): P = [(.17, .24), (.62, .24), (.62, .30), (.235, .66), (.17, .66)]
    line(b, (.32, -.10, .50), (-.36, .12, .49), .02, .022, 8); line(b, (.72, -.12, .47), (1.05, -.80, .024), .10, .022, 9, 18)
    ctx.hbox(-1.25, 1.25, -.44, .44, 0, .24); [ctx.hbox(s * .55 - .18, s * .55 + .18, -.18, .18, .24, 1.06) for s in (-1, 1)]
    return hdone(ctx, wet=False, module=None, pivot="middle of the base on the deck", connections=[("line", (0, -.4, .5), (0, -1, 0))], view=dict(az=-60, eye=1.9, fill=.95), close=dict(at=(.4, 0, .6), az=-52, pitch=18, dist=2.1), notes="Pair of 0.34 m bitts on two ground baulks for the lines of cargo boats: iron caps, bands and pins, a heavy line in a figure of eight. 2.5 x 0.9 m on the ground, 1.06 m high. The bolts go through the cap beams of ORRA-1081 at x = 1.5 or 4.5.")
