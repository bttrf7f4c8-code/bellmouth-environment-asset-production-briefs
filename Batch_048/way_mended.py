"""V6, worn and repaired: ORRA-2601 to 2620. Streets, walls and bridges that were opened, patched, propped or half replaced."""
from way_more import *
from orra_rooms import bricks
from orra_vault import lining, ring_bed
BRICK = OBRICK
import roads_v1 as R1

def cut_rect(p, x0, x1, y0, y1):
    """What is left of the outline p outside a rectangle: the largest of the four side pieces."""
    q = [clip_poly(p, n, d) for n, d in (((1, 0), x0), ((-1, 0), -x1), ((0, 1), y0), ((0, -1), -y1))]; q = [a for a in q if a is not None and len(a) > 2]
    return max(q, key=poly_area) if q else None
def touches(p, x0, x1, y0, y1): return p[:, 0].max() > x0 and p[:, 0].min() < x1 and p[:, 1].max() > y0 and p[:, 1].min() < y1
def cramp(b, p, a, seed, L=.17): return staple(b, p, (math.cos(a), math.sin(a), 0), L, seed)
def split_flag(p, seed, k=3):
    """Breaks a flag outline into k convex pieces along lines through one point."""
    r = np.random.default_rng(seed); c = poly_centroid(p) + r.uniform(-.06, .06, 2); a0 = r.uniform(0, 6.28); out = []; an = [a0 + 2 * math.pi * (i + r.uniform(-.13, .13)) / k for i in range(k)] if k > 2 else [a0, a0 + math.pi]
    for i in range(k):
        a, e = an[i], an[(i + 1) % k]; q = clip_poly(p, (math.sin(a), -math.cos(a)), math.sin(a) * c[0] - math.cos(a) * c[1]); q = clip_poly(q, (-math.sin(e), math.cos(e)), -math.sin(e) * c[0] + math.cos(e) * c[1]) if q is not None else None
        if q is not None and len(q) > 2 and poly_area(q) > .002: out.append(q)
    return out, c, an
def sq_log(b, p, w, h, seed, a=0., mat=TIMBER):
    """Squared block of wood set on end: the growth rings show on top."""
    r = np.random.default_rng(seed); g = PBuf(); tube(g, [(0, 0, -h), (0, 0, -h * .5), (0, 0, -.006), (0, 0, 0)], [w / 2, w / 2, w / 2, w / 2 - .005], mat, 16, seed, grime=.7, wet=.15)
    return b.merge(g.deform(lambda V: V * np.c_[(1 / np.maximum(np.maximum(np.abs(V[:, 0]), np.abs(V[:, 1])) / np.maximum(np.hypot(V[:, 0], V[:, 1]), 1e-6), .74)), (1 / np.maximum(np.maximum(np.abs(V[:, 0]), np.abs(V[:, 1])) / np.maximum(np.hypot(V[:, 0], V[:, 1]), 1e-6), .74)), 0 * V[:, 0] + 1]).xform(rot("z", a + r.uniform(-.04, .04)), p))
T44 = dict(clips=tile_clips(-2, 2, -2, 2), view=dict(WV, az=-122, eye=2.3, fill=.74, ground_z=-.05))
XC = lambda h: [("x-", (-h, 0, 0), (-1, 0, 0)), ("x+", (h, 0, 0), (1, 0, 0))]

# ------------------------------------------------------------------ 2601 to 2605
TR, PA, HO = (-.42, .24, -1.62, .70), (.62, 1.58, -.95, .02), (-1.35, .95, .30)                        # trench, flag patch (x0, x1, y0, y1), hole (x, y, radius)
def _patch_z(X, Y):
    X, Y = np.asarray(X, float), np.asarray(Y, float); s = lambda q, a, c, e: sstep(a - e, a + e, q) * sstep(c + e, c - e, q)
    return R1.road_undulation(X, Y) - .014 * s(X, TR[0], TR[1], .16) * s(Y, TR[2], TR[3], .16) + .006 * s(X, PA[0], PA[1], .12) * s(Y, PA[2], PA[3], .12) - .034 * np.exp(-(((X - HO[0]) ** 2 + (Y - HO[1]) ** 2) / HO[2] ** 2) ** 1.6)
@lean(.7)
def mended_cobbles(seed):
    b = PBuf(); L = 4.; g = np.random.default_rng(seed); z1 = lambda x, y: float(_patch_z(np.array([x]), np.array([y]))[0]); inhole = lambda c: math.hypot(c[0] - HO[0], c[1] - HO[1]) < HO[2] * .95
    field(b, -2, 2, -2, 2, .08, lambda X, Y: -.0145 + _patch_z(X, Y), JOINT, R1.bed_colour(L, 903), skirt=.09)
    for poly, i in periodic_cells(L, .150, 101, relax=1):                                           # the stones of ORRA-0101_CobbleRoad_Calm; border stones stay as they are
        for R_ in (TR, PA):
            if poly is not None and touches(poly, *R_): poly = cut_rect(poly, *R_)
        if poly is None or len(poly) < 3: continue
        c = poly_centroid(poly); r = np.random.default_rng(key_seed(1010, i)); h = float(_patch_z(*np.array(((c + 2) % 4 - 2))[:, None])[0]) + r.uniform(-.004, .003); q = inset_poly(poly, r.uniform(.0025, .0050))
        if q is None or poly_area(q) < .002 or inhole(c): continue
        sett(b, same_start(q), h, SETT, key_seed(1010, i, "s"), n=10, rr=r.uniform(.012, .018), dome=r.uniform(.001, .004), moss=.34 if r.random() < .2 else .10, wet=float(np.clip(.16 - h * 9, 0, .5)), corner=.022, tilt=.03)
    x0, x1, y0, y1 = TR; n = 15; w = (y1 - y0) / n                                                    # the trench: squared setts across, paler, a little sunk
    for k in range(n):
        for u, v in pairs(x0 + cuts(x1 - x0, .15, .24, key_seed(5601, k))): p = inset_poly(rect(u, v, y0 + k * w, y0 + (k + 1) * w), g.uniform(.003, .006)); sett(b, p, z1((u + v) / 2, y0 + (k + .5) * w) + g.uniform(-.004, .003), SETTN if g.random() < .8 else SETT, key_seed(seed, "t", k, u), n=10, rr=.013, moss=.05, wet=.12, corner=.014, tilt=.02)
    P = [(rect(a, c, u, v), key_seed(seed, "f", a, u)) for (a, c), rows in ((((PA[0], PA[0] + .52)), (.40, .57)), ((PA[0] + .52, PA[1]), (.55, .42))) for u, v in pairs(PA[2] + np.r_[0, np.cumsum(rows)])]; F, crk = [], []
    for k, (p, s) in enumerate(P):
        if k == 2: q, c, an = split_flag(p, 5602, 3); F += [(a, key_seed(s, j)) for j, a in enumerate(q)]
        else: F.append((p, s))
    flags(b, F, lambda x, y: _patch_z(x, y) + .001, thick=.05, mat=SAND, joint=.009, moss=.1, chips=.012)
    for k in range(34):                                                                             # the hole, filled with rubble and brick ends stamped into gravel
        a, r_ = g.uniform(0, 6.28), HO[2] * math.sqrt(g.random()) * .98; x, y = HO[0] + r_ * math.cos(a), HO[1] + r_ * math.sin(a); s = g.uniform(.028, .055); z = z1(x, y) - .012
        if k % 5 == 0: block(b, (g.uniform(.09, .14), .085, .05), (x, y, z - .010), rot("z", g.uniform(0, 3)) @ rot("x", g.uniform(-.2, .2)), BRICK, key_seed(seed, "b", k), r=.008, step=.05, amp=.003, chips=.012, grime=.7)
        else: blob(b, (x, y, z), (s, s * .8, s * .55), LIME if g.random() < .7 else BASALT, key_seed(seed, "r", k), 2, amp=.14, facet=.3, flat_bottom=-.4, grime=.8, moss=.1)
    for k in range(70): e = g.integers(0, 4); u = g.uniform(0, 1); x, y = ((TR[0] + (TR[1] - TR[0]) * u, TR[2 + e % 2]) if e < 2 else (TR[e - 2], TR[2] + (TR[3] - TR[2]) * u)); x += g.uniform(-.03, .03); y += g.uniform(-.03, .03); s = g.uniform(.007, .016); blob(b, (x, y, z1(x, y) - .006), (s, s, s * .7), LIME, key_seed(seed, "p", k), 1, amp=.14, facet=.3, grime=.8)
    even(b); return res(b, [box_hull(-2, 2, -2, 2, -.15, 0)], module=(4, 4, 0), tiles=("x", "y"), connections=XC(2.) + [("y-", (0, -2, 0), (0, -1, 0)), ("y+", (0, 2, 0), (0, 1, 0))], pivot="centre of the 4 x 4 m tile, z = 0 at the mean walking surface", close=dict(at=(.3, -.3, 0), dist=2.0), **T44,
        notes="Replaces a tile of ORRA-0101_CobbleRoad_Calm_A or B one to one, the stones on all four edges are the same. A trench 0.66 m wide was closed again with squared setts and has sunk by 14 mm, a second opening was closed with four flags of brown stone (one broken), and a hole is filled with rubble and brick ends. Do not repeat it more than once per street.")
@lean(.8)
def sett_heap(seed):
    b = PBuf(); g = np.random.default_rng(seed); k = 0
    for lay, (nx, ny, z) in enumerate(((6, 4, .058), (5, 3, .165), (3, 2, .268), (1, 1, .360))):
        for i in range(nx):
            for j in range(ny):
                s = (g.uniform(.15, .20), g.uniform(.125, .15), g.uniform(.10, .125)); x, y = (i - (nx - 1) / 2) * .185 + g.uniform(-.018, .018), (j - (ny - 1) / 2) * .172 + g.uniform(-.015, .015); t = .10 if lay == 0 else .28; block(b, s, (x, y, z + g.uniform(-.006, .006)), rot("z", g.uniform(-.35, .35)) @ rot("x", g.normal(0, t)) @ rot("y", g.normal(0, t)), SETTN if g.random() < .6 else SETT, key_seed(seed, k), r=.014, step=.055, amp=.005, chips=.014, moss=.12, grime=.55); k += 1
    for i, (x, y, a) in enumerate(((.72, .10, .4), (.66, -.36, 1.9), (-.70, -.30, 1.1), (-.74, .22, 2.6), (.15, -.56, .2), (-.28, .55, .9), (.40, .52, 2.2))): block(b, (.18, .14, .115), (x, y, .056 + .004 * (i % 2)), rot("z", a) @ rot(("x", "y")[i % 2], .05 + (math.pi / 2 if i in (1, 4) else 0)), SETTN if i % 2 else SETT, key_seed(seed, "l", i), r=.014, step=.055, amp=.005, chips=.014, grime=.55)
    for i in range(60): a, r_ = g.uniform(0, 6.28), g.uniform(.45, .85); s = g.uniform(.008, .02); blob(b, (r_ * math.cos(a), r_ * .8 * math.sin(a), s * .4), (s, s, s * .7), LIME, key_seed(seed, "c", i), 1, amp=.15, facet=.3, grime=.8)
    even(b); return res(b, [[(x, y, z) for z, a, c in ((0, .58, .38), (.42, .16, .14)) for x in (-a, a) for y in (-c, c)]], module=None, connections=[("ground", (0, 0, 0), (0, 0, -1))], pivot="centre of the heap on the ground", view=dict(WV, az=-120, eye=1.3, fill=.80, ground_z=0.), close=dict(at=(0, 0, .16), dist=1.2, pitch=24), notes="About 45 loose setts left over from a repair, some already cut fresh. Prop for the edge of a mended street.")

CF = {(1, 1): 3, (2, 2): 2, (3, 1): 3}                                                              # which flags are broken: (row, place): pieces
@lean(.85)
def cramped_flags(seed):
    b = PBuf(); L = 2.; field(b, -1, 1, -1, 1, .07, lambda X, Y: -.020 + .006 * pnoise_xy(X, Y, L, 12, 911, 2, L), GRIT, R1.bed_colour(L, 912), skirt=.08)
    lay = slab_layout(L, 102, 0); inner = [k for k, (p, s) in enumerate(lay) if np.abs(p).max() < .97]; area = sorted(inner, key=lambda k: -poly_area(lay[k][0])); far = lambda k, Q: all(np.hypot(*(poly_centroid(lay[k][0]) - poly_centroid(lay[q][0]))) > .55 for q in Q); pick = []
    for k in area:
        if len(pick) < 4 and far(k, pick): pick.append(k)
    whole = [q for k, q in enumerate(lay) if k not in pick]; lay_slabs(b, whole)
    for j, k in enumerate(pick):
        p, s = lay[k]; (x0, y0), (x1, y1) = p.min(0), p.max(0)
        if j == 2: bricks(b, (x0 + .012, y0 + .012, .002), X, Y, x1 - x0 - .024, y1 - y0 - .024, key_seed(seed, "br"), mat=BRICK, size=(.215, .062), depth=.075, back=False); prism(b, rect(x0 + .01, x1 - .01, y0 + .01, y1 - .01), ((0, 0, -.010), np.eye(3)), .06, GRIT, 3, grime=.8)
        elif j == 3: lay_slabs(b, [(p, s)], mat=SAND, z=.004, moss=.08)
        else:                                                                                       # broken in place, held together by iron cramps
            q, m, an = split_flag(p, key_seed(5611, j), (3, 2)[j]); lay_slabs(b, [(a, key_seed(s, i)) for i, a in enumerate(q)], joint=.007, zfn=lambda x, y: -.003 + .012 * np.sin(5 * x + 3 * y) * .5, chips=.016)
            for a in an:
                d = A([math.cos(a), math.sin(a)]); e = min(((x1 if d[0] > 0 else x0) - m[0]) / d[0] if abs(d[0]) > 1e-3 else 9, ((y1 if d[1] > 0 else y0) - m[1]) / d[1] if abs(d[1]) > 1e-3 else 9); 
                if e > .12: o = m + d * e * .55; cramp(b, (*o, -.0005), a + math.pi / 2, key_seed(seed, "c", j, a))
    even(b, .75); return res(b, [box_hull(-1, 1, -1, 1, -.12, 0)], clips=tile_clips(-1, 1, -1, 1), module=(2, 2, 0), tiles=("x", "y"), connections=XC(1.) + [("y-", (0, -1, 0), (0, -1, 0)), ("y+", (0, 1, 0), (0, 1, 0))], pivot="centre of the 2 x 2 m tile, z = 0 at the walking surface (place at z = +0.12 behind a kerb)", view=dict(WV, az=-120, eye=1.9, fill=.74, ground_z=-.03), close=dict(at=(0, 0, 0), dist=1.5),
        notes="Replaces ORRA-0102_FlagPath_A or B, the border stones are the same on all four sides. Two flags broke and are held by flat iron cramps, one place is filled with bricks on edge, one flag is a newer brown stone. Cramps and joints stay under 12 mm.")
@lean(.8)
def spare_flags(seed):
    b = PBuf(); g = np.random.default_rng(seed); z = .07; [beam(b, (x, -.36, .035), (x, .36, .035), .07, .07, TIMBER, key_seed(seed, "b", x), **TM) for x in (-.30, .28)]
    for k, (sx, sy) in enumerate(((.84, .60), (.78, .56), (.80, .50), (.62, .54), (.58, .44))): t = g.uniform(.060, .075); block(b, (sx, sy, t), (g.uniform(-.03, .03), g.uniform(-.03, .03), z + t / 2), rot("z", g.uniform(-.09, .09)), SAND if k in (1, 4) else LIME, key_seed(seed, k), r=.010, step=.07, amp=.004, chips=.016, moss=.12, grime=.5); z += t + .003
    for k, (sx, sy, t) in enumerate(((.70, .52, .06), (.62, .46, .06))): a = .32 + .03 * k; block(b, (sx, t, sy), (.05 - .08 * k, (-.328, -.410)[k], math.cos(a) * sy / 2 + .016), rot("x", -a), LIME if k == 0 else SAND, key_seed(seed, "s", k), r=.010, step=.07, amp=.004, chips=.018, moss=.12, grime=.5)
    q, _, _ = split_flag(rect(.50, 1.00, -.30, .22), 5613, 3); [lay_slabs(b, [(a + (.05 * i, .04 * (i - 1)), key_seed(seed, "q", i))], z=.052 + .004 * i, thick=.05, joint=.02, chips=.02) for i, a in enumerate(q)]; staple(b, (.35, .52, .004), (1, .3, 0), .17, 4); staple(b, (.42, .47, .012), (1, -.6, 0), .17, 5)
    return res(b, [box_hull(-.44, .44, -.32, .32, 0, z), box_hull(-.36, .42, -.54, -.32, 0, .50)], module=None, connections=[("ground", (0, 0, 0), (0, 0, -1))], pivot="centre of the stack on the ground", view=dict(WV, az=-125, eye=1.4, fill=.80, ground_z=0.), close=dict(at=(0, -.3, .25), dist=1.4, pitch=22), notes="Spare flagstones on two battens, two more leaning in front, one broken beside it and two unused iron cramps.")

RY = (-.381, .381)                                                                                    # lines of the lifted rails, same as ORRA-1103
@lean(.7)
def filled_rails(seed):
    b = PBuf(); L, W, sw = 4., 2., .132; g = np.random.default_rng(seed); dip = lambda X, Y: -.020 * np.exp(-(((X - 1.2) / .55) ** 2 + ((Y - .72) / .34) ** 2)) - .016 * np.exp(-(((X - 3.0) / .45) ** 2 + ((Y + .75) / .30) ** 2)); zf = lambda X, Y: .006 * pnoise_xy(np.atleast_1d(np.asarray(X, float)), np.atleast_1d(np.asarray(Y, float)), L, 4, 5621, 2, L).reshape(np.shape(np.asarray(X) + np.asarray(Y))) + dip(np.asarray(X, float), np.asarray(Y, float)); z1 = lambda x, y: float(zf(x, y))
    bedz(b, 0, L, -W, W, zf, .10, wet=.2, d=.016); wet = lambda x, y: float(np.clip(.10 - 26 * dip(x, y), 0, .85)); xs = (1.42, 2.62)                                   # the walking strip between x = 1.42 and 2.62
    fields = ((-W, RY[0] - sw / 2), (RY[0] + sw / 2, RY[1] - sw / 2), (RY[1] + sw / 2, W))
    for q, (y0, y1) in enumerate(fields):
        for a, c, n in ((0., xs[0], 8), (xs[1], L, 8)):                                              # roadway: old rows, one side partly relaid with bigger, paler setts
            relaid = q == 2 and a > 1; setts(b, a, c, 6 if relaid else n, y0, y1, zf, key_seed(5622, q, a), .20 if relaid else .16, .30 if relaid else .25, mat=SETTN if relaid else None, wetf=wet, k=9, moss=.06 if relaid else .12)
        P = rows_(xs[1] - xs[0], y0, y1, (.5, .6, .5)[:max(2, int(round((y1 - y0) / .46)))], .5, .85, key_seed(5623, q), False, xs[0]); F = []
        for k, (p, s) in enumerate(P): F += [(a, key_seed(s, i)) for i, a in enumerate(split_flag(p, s, 2)[0])] if k == 2 else [(p, s)]
        flags(b, [f for k, f in enumerate(F) if not (q == 0 and k == 1)], zf, thick=.055, wet=.35, moss=.12, chips=.012)
        if q == 0: flags(b, [F[1]], zf, thick=.055, wet=.2, moss=.05, mat=SAND)
    for r_, y in enumerate(RY):                                                                     # slots of the old rails, filled with wood blocks on end
        prism(b, rect(.0005, L - .0005, y - sw / 2 - .01, y + sw / 2 + .01), ((0, 0, -.034), np.eye(3)), .10, GRIT, 5, grime=1., wet=.5); n = 32; p = L / n
        for k in range(n):
            x = p * (k + .5); s = key_seed(seed, "w", r_, k); u = np.random.default_rng(s).random()
            if r_ == 0 and 22 <= k <= 24 or r_ == 1 and k == 7: [blob(b, (x + g.uniform(-.05, .05), y + g.uniform(-.04, .04), z1(x, y) - .020), (.022, .020, .014), LIME, key_seed(s, j), 2, amp=.14, facet=.3, flat_bottom=-.4, grime=.9, wet=.3) for j in range(7)]; continue            # blocks that came out, filled with grit
            sq_log(b, (x, y, z1(x, y) - .002 - (.010 if u < .15 else 0)), min(p, sw) - .010, .07, s)
    even(b); hu = [box_hull(0, L, -W, W, -.2, 0)]
    return res(b, hu, clips=tile_clips(0, L, -W, W), module=(4, 0, 0), connections=run_con(L), pivot="start joint on the centre line of the road, z = 0 at the walking surface", view=dict(WV, az=-140, eye=2.3, fill=.74, ground_z=-.05), close=dict(at=(1.9, -.55, 0), dist=1.9, az=-140),
        notes="Crossing where cart rails were taken out: the two slots, on the same lines as the rails of ORRA-1103, are filled with wooden blocks set on end; four blocks are missing and filled with grit. Beyond the crossing one side was relaid with larger pale setts. A flagged walking strip 1.2 m wide crosses at x = 1.42 to 2.62; two shallow wet dips. Joins the 4 m wide roads at both ends.")

GH = ((-1.05, -.74, .42, .26), (.55, .74, .55, .27), (1.15, -.62, .30, .24))                           # holes in the ruts: x, y, half length, half width
def _hole(X, Y, k): x, y, a, c = GH[k]; return np.exp(-((((X - x) / a) ** 2 + ((Y - y) / c) ** 2)) ** 2)
def _mend_z(X, Y): return R1.gravel_z(X, Y) + .034 * _hole(X, Y, 0) + .030 * _hole(X, Y, 1) - .055 * _hole(X, Y, 2)
@lean(.75)
def filled_lane(seed):
    b = PBuf(); g = np.random.default_rng(seed); z1 = lambda x, y: float(_mend_z(np.array([x]), np.array([y]))[0]); wet = lambda X, Y: np.exp(-((np.abs(Y) - .74) / .2) ** 2)
    field(b, -2, 2, -2, 2, .05, _mend_z, core.GRAVEL, lambda X, Y, Z_: np.stack([np.clip(.65 * wet(X, Y) * np.clip(.5 + pnoise_xy(X, Y, 4., 5, 945, 2, 4.), 0, 1) + .9 * _hole(X, Y, 2), 0, 1), .55 * np.clip(np.exp(-(Y / .32) ** 2) + sstep(1.35, 1.95, np.abs(Y)), 0, 1) * np.clip(.6 + pnoise_xy(X, Y, 4., 9, 946, 2, 4.), 0, 1), .15 + .3 * wet(X, Y) + .4 * _hole(X, Y, 2), 0 * X + .5], -1), skirt=.10)
    scatter_pebbles(b, 360, 4., 3.9, _mend_z, 104, dens=lambda x, y: .25 + .75 * (1 - math.exp(-((abs(y) - .74) / .22) ** 2)))
    x, y, a, c = GH[0]                                                                                # first hole: broken stone and brick, beaten in
    for k in range(80):
        t, r_ = g.uniform(0, 6.28), math.sqrt(g.random()); u, v = x + a * 1.02 * r_ * math.cos(t), y + c * 1.02 * r_ * math.sin(t); s = g.uniform(.025, .052); zz = z1(u, v)
        if k % 4 == 0: block(b, (g.uniform(.08, .15), .095, .055), (u, v, zz - .012), rot("z", g.uniform(0, 3)) @ rot("x", g.uniform(-.25, .25)), BRICK, key_seed(seed, "b", k), r=.008, step=.05, amp=.004, chips=.014, grime=.75)
        else: blob(b, (u, v, zz - .002), (s, s * .8, s * .5), LIME if g.random() < .8 else BASALT, key_seed(seed, "r", k), 2, amp=.15, facet=.32, flat_bottom=-.4, grime=.8)
    x, y, a, c = GH[1]; n = 9                                                                         # second hole: a mat of split logs across the rut, pinned with two rails
    for k in range(n): u = x - a * .95 + (k + .5) * 2 * a * .95 / n; w = c * g.uniform(1.15, 1.45); r_ = .052; zz = max(z1(u, y - w), z1(u, y + w), z1(u, y)) - .018; bar(b, (u, y - w, zz), (u + g.uniform(-.02, .02), y + w, zz + g.uniform(-.006, .006)), r_ * g.uniform(.86, 1.), key_seed(seed, "l", k), TIMBER, 9, .003, .06, wet=.2, moss=.15)
    for s in (-1, 1): v = y + s * c * .90; zz = z1(x, v) + .045; beam(b, (x - a * 1.05, v, zz), (x + a * 1.05, v, zz), .055, .035, TIMBER, key_seed(seed, "rl", s), **TM); [rod(b, (x + e * a * .92, v, zz - .10), (x + e * a * .92, v, zz + .026), .010, core.IRON, 5, 8) for e in (-1, 1)]
    x, y, a, c = GH[2]; [blob(b, (x + g.uniform(-.8, .8) * a, y + g.uniform(-.8, .8) * c, z1(x, y) + .006), (s, s * .8, s * .5), LIME, key_seed(seed, "m", k), 2, amp=.14, facet=.3, flat_bottom=-.4, wet=.9, grime=.9) for k, s in enumerate(g.uniform(.02, .045, 12))]
    for k in range(4): ex = (-1.9, 1.72, .9, -.2)[k]; y = (1.62, 1.55, 1.70, -1.66)[k]; tufts(b, [(ex + g.uniform(-.1, .1), y + g.uniform(-.08, .08), z1(ex, y) - .01) for _ in range(5)], key_seed(seed, k), (.08, .2))
    return res(b, [box_hull(-2, 2, -2, 2, -.12, .005)], module=(4, 4, 0), tiles=("x",), connections=XC(2.), pivot="centre of the 4 x 4 m tile, z = 0 at both side edges, crown +0.035", close=dict(at=(.55, .7, 0), dist=1.8, az=-120), **{**T44, "view": dict(WV, az=-155, eye=2.2, fill=.74, ground_z=-.05)},
        notes="Joins ORRA-0104_GravelLane at both ends with the same ruts. Three holes in the ruts: one filled with broken stone and brick, one bridged by a mat of thin logs under two pinned rails (its top 4 to 6 cm above the rut), one still open, wet and 9 cm deep.")

def _mud_z(X, Y): return R1.earth_z(X, Y) - .060 * np.exp(-((np.asarray(X) / .62) ** 4 + ((np.asarray(Y) - .02) / .52) ** 4))
@lean(.8)
def boarded_mud(seed):
    b = PBuf(); g = np.random.default_rng(seed); z1 = lambda x, y: float(_mud_z(np.array([x]), np.array([y]))[0]); tr = lambda Y: np.exp(-np.abs(Y / .42) ** 3); mud = lambda X, Y: np.exp(-((X / .62) ** 4 + ((Y - .02) / .52) ** 4))
    field(b, -1, 1, -1, 1, .035, _mud_z, core.EARTH, lambda X, Y, Z_: np.stack([np.clip(.45 * tr(Y) * np.clip(.4 + 1.2 * pnoise_xy(X, Y, 2., 4, 955, 2, 2.), 0, 1) + .9 * mud(X, Y), 0, 1), .75 * sstep(.45, .95, np.abs(Y)) * np.clip(.55 + pnoise_xy(X, Y, 2., 7, 956, 3, 2.), 0, 1), .15 + .2 * tr(Y) + .3 * mud(X, Y), 0 * X + .5], -1), skirt=.12)
    scatter_pebbles(b, 90, 2., 1.94, _mud_z, 105, .006, .030, dens=lambda x, y: .25 + .75 * min(1, abs(y) / .6), moss=.2)
    zt = .012; x0, x1 = -.78, .74; [bar(b, (x, -.46, -.066), (x, .40, -.060), .042, key_seed(seed, "br", x), TIMBER, 10, .004, .06, wet=.4, moss=.2) for x in (-.56, .02, .55)]
    y = -.40                                                                                        # an old plank door laid across the mud, ledges down, beside two loose boards
    for k in range(4): w = (.128, .140, .118, .132)[k]; beam(b, (x0 + g.uniform(-.004, .004), y + w / 2, zt - .013), (x1 + g.uniform(-.004, .004), y + w / 2, zt - .013), w - .006, .026, OLDP, key_seed(seed, "d", k), r=.004, step=(.16, .04, .05), amp=.002, chips=.006, bow=.002, grime=.7, wet=.25, moss=.12); y += w
    for x in (-.50, .46): beam(b, (x, -.385, zt - .040), (x, y - .015, zt - .040), .11, .026, OLDP, key_seed(seed, "le", x), **TM); nails(b, [(x + e, -.40 + .064 + k * .13, zt) for k in range(4) for e in (-.03, .03)], Z, .006, key_seed(seed, "n", x))
    for x in (-.50, .46): beam(b, (x, -.396, zt + .003), (x, -.03, zt + .003), .042, .006, core.IRON, key_seed(seed, "h", x), **IK); lathe(b, [(0, .0012), (.030, .0012), (.030, .0076), (0, .0076)], (x, -.03, zt), Z, 14, core.IRON, 3, closed=False)
    for k, (yy, a) in enumerate(((.205, .012), (.352, -.035))): beam(b, (-.92 + k * .10, yy - a, zt - .016 + k * .004), (.86 + k * .06, yy + a, zt - .016), .136, .036, TIMBER, key_seed(seed, "p", k), r=.005, step=(.16, .04, .05), amp=.002, chips=.008, bow=.004, grime=.65, wet=.2)
    for k, (x, y, s) in enumerate(((-.88, -.16, .13), (.90, -.10, .12), (.88, .20, .10), (-.80, .52, .09), (.30, -.56, .10))): block(b, (s * 2, s * 1.6, .07), (x, y, z1(x, y) - .012), rot("z", g.uniform(0, 3)), LIME, key_seed(seed, "s", k), r=.022, step=.05, amp=.007, chips=.014, moss=.25, wet=.2) if abs(x) + s < .985 else blob(b, (x * .94, y, z1(x * .94, y) - .012), (s * .55, s * .5, .035), LIME, key_seed(seed, "s", k), 3, amp=.10, facet=.25, moss=.25)
    for k in range(26): a = g.uniform(0, 6.28); x, y = .74 * math.cos(a) * g.uniform(.8, 1.1), .60 * math.sin(a) * g.uniform(.85, 1.1); d = A([math.cos(a * 3 + k), math.sin(a * 3 + k), 0]) * g.uniform(.05, .11); abs(x) < .84 and rod(b, A([x, y, z1(x, y) + .003]) - d, A([x, y, z1(x, y) + .008]) + d, .003, TIMBER, key_seed(seed, "tw", k), 5)
    tufts(b, [(g.uniform(-.85, .85), s * g.uniform(.72, .92), z1(0, .8) - .01) for s in (-1, 1) for _ in range(7)], seed, (.07, .18))
    return res(b, [box_hull(-1, 1, -1, 1, -.14, -.02), box_hull(x0, .9, -.40, .42, -.10, zt)], clips=tile_clips(-1, 1, -1, 1), module=(2, 2, 0), tiles=("x",), connections=XC(1.), pivot="centre of the 2 x 2 m tile, z = 0 at both side edges", view=dict(WV, az=-140, eye=1.8, fill=.76, ground_z=-.13), close=dict(at=(0, -.05, 0), dist=1.5, az=-135),
        notes="Joins ORRA-0105_EarthPath_A at both ends. The worn line has turned into a wet hollow 10 cm deep, bridged by an old plank door with its iron hinges and two loose boards on three cross logs. The boards lie 12 mm above z = 0, about 6 cm above the trodden line before and after them.")

# ------------------------------------------------------------------ 2606 to 2611
@lean(.75)
def mended_steps(seed):
    b = PBuf(); g = np.random.default_rng(seed); n, T, H, W = 5, .40, .16, 1.; pads = []
    def st(i, y0, y1, k, mat=LIME, dz=0., tilt=0., **q): return block(b, (y1 - y0 - .010, T + .09, H + .05), (i * T + (T + .09) / 2 + g.uniform(-.008, .008), (y0 + y1) / 2, (i + 1) * H - (H + .05) / 2 + dz), rot("z", math.pi / 2 + g.uniform(-.012, .012)) @ rot("x", tilt), mat, key_seed(seed, "s", i, k), **{**dict(r=.020, step=.055, amp=.007, freq=6, chips=.020, moss=.45, wet=.2, grime=.6), **q})
    st(0, -W, -.30, 0); [st(0, u, v, k, dz=d, tilt=t) for k, (u, v, d, t) in enumerate(((-.30, .34, 0, 0), (.34, W, -.006, -.012)), 1)]; [staple(b, (.20, y, H + .004), (0, 1, 0), .19, key_seed(seed, "c", y)) for y in (-.30, .34)]
    for k, (yy, w) in enumerate(((.085, .16), (.255, .165))): beam(b, (T + yy, -W - .05 + .03 * k, 2 * H - .085), (T + yy, W + .03 * k, 2 * H - .085), w, .165, TIMBER, key_seed(seed, "sl", k), r=.012, step=(.12, .05, .05), amp=.004, chips=.010, grime=.7, moss=.12, wet=.15)            # second step: two old beams on edge, spiked down
    [lathe(b, [(0, 0), (.016, 0), (.014, .006), (0, .008)], (T + yy, y, 2 * H - .003), Z, 10, core.IRON, 3, closed=False) for yy in (.085, .255) for y in (-.82, .02, .80)]
    prism(b, rect(T + .02, 2 * T + .08, -W + .01, W - .01), ((0, 0, 2 * H - .15), np.eye(3)), .30, GRIT, 3, grime=.9, wet=.3)
    st(2, -W, -.16, 0); zt = 3 * H; k0 = 16; w = (W + .16) / k0                                        # third step: half of it bricks on edge
    for j in range(k0): y = -.16 + (j + .5) * w; [block(b, (.212, w - .009, .160), (2 * T + .108 + e * .222, y, zt - .080 + g.uniform(-.004, .003)), np.eye(3), BRICK, key_seed(seed, "br", j, e), r=.007, step=.05, amp=.003, chips=.012, grime=.6, moss=.12 * g.random(), wet=.1) for e in (0, 1)]
    prism(b, rect(2 * T + .012, 3 * T + .05, -.15, W - .01), ((0, 0, zt - .085), np.eye(3)), .16, GRIT, 3, grime=.8, moss=.2)
    st(3, -W, .12, 0, SAND, moss=.12, chips=.008, amp=.003); st(3, .12, W, 1, SAND, moss=.12, chips=.008, amp=.003); z = 4 * H; x = 3 * T                    # fourth step: new stone with an iron nosing
    lbar(b, (x - .012, -.93, z + .0055), (x - .012, .93, z + .0055), .05, .007, -Z, key_seed(seed, "no")); [lathe(b, [(0, 0), (.011, 0), (.009, .003), (0, .004)], (x + .018, y, z + .006), Z, 10, core.IRON, 3, closed=False) for y in (-.8, -.4, 0, .4, .8)]
    st(4, -W, -.42, 0, moss=.55); st(4, -.42, .30, 1, dz=-.010, tilt=.016, moss=.55); st(4, .30, W, 2, moss=.55)
    prism(b, ccw([(.05, -.35), (2., -.35), (2., n * H - .20), (.05, -.06)]), frame((0, -.97, 0), (0, -1, 0)), 1.94, core.EARTH, 5, grime=.6)
    for i in range(8): x = .06 + i * .255; s = g.uniform(.12, .18); blob(b, (x, 1.07 + g.uniform(0, .04), max(0., x / T * H * .95) + g.uniform(-.04, .03)), (s * 1.2, s * .8, s * .9), LIME, key_seed(seed, "e", i), 4, amp=.12, freq=1.2, facet=.32, moss=.6, wet=.2)
    prism(b, ccw([(.10, -.35), (2., -.35), (2., n * H - .03), (.10, .01)]), frame((0, -1.068, 0), (0, -1, 0)), .11, core.EARTH, 6, grime=.6, moss=.3)
    for k in range(3):                                                                               # other side: the edge stones are gone, boards behind stakes hold the ground
        x0, x1 = .10 + k * .60, .10 + k * .60 + .70; z0, z1 = [min(5, q / T) * H for q in (x0, x1)]; zz = (z0 + z1) / 2
        for j in range(2): beam(b, (x0, -1.075 - .03 * (k % 2), zz - .12 + j * .165), (x1, -1.075 - .03 * (k % 2), zz - .10 + j * .165), .030, .155, TIMBER, key_seed(seed, "bd", k, j), r=.005, step=(.14, .05, .05), amp=.003, chips=.008, grime=.75, moss=.2, wet=.2)
        for x in (x0 + .14, x1 - .14): bar(b, (x, -1.121 - .03 * (k % 2), zz - .55), (x + .01, -1.119 - .03 * (k % 2), zz + .20), .030, key_seed(seed, "sk", k, x), TIMBER, 9, .004, .15, moss=.2)
    for i in (0, 4): pads += [(i * T + T - g.uniform(0, .05), y, (i + 1) * H) for y in g.uniform(-.9, .9, 9)]
    pads += [(i * T + g.uniform(.05, .36), s * g.uniform(.86, .97), (i + 1) * H) for i in range(5) for s in (-1, 1) for _ in range(2)]; moss_pads(b, pads, seed, .015, .055); weather(b, .1, .2, .2, seed)
    return res(b, [[(x, y, z) for y in (-1.0, 1.0) for x, z in ((-.40, 0), (0, H), (1.6, n * H), (2.0, n * H), (2.0, -.3), (-.40, -.05))]] + [box_hull(.1 + k * .6, .8 + k * .6, -1.19, -1.0, -.2 + k * .24, .30 + k * .24) for k in range(3)], module=(2, 0, .8), connections=[("bottom", (0, 0, 0), (-1, 0, 0)), ("top", (2, 0, .8), (1, 0, 0))], pivot="foot of the flight on the centre line: x = 0 is the first riser, z = 0 lower grade", view=dict(WV, az=-155, eye=1.9, fill=.80, ground_z=-.02), close=dict(at=(.95, .1, .45), az=-155, dist=1.9, pitch=24),
        notes="Same size and joints as ORRA-0106_MossySteps: 5 risers of 0.16 m, treads 0.40 m, clear width 1.9 m. No tread is like the next: cracked stone held by cramps, two old beams, bricks on edge, new brown stone with an iron nosing, sunken old stone. One side lost its edge stones and is held by boards and stakes.")

def _odd_stones(b, L, seed, plan):
    """Kerb run made of unlike pieces, y -.16..0, top at .12: plan = (kind, length) in order."""
    x = 0.; k_ = L / sum(l for _, l in plan)
    for k, (kind, l) in enumerate(plan):
        l *= k_; s = key_seed(seed, k); r = np.random.default_rng(s); c = x + l / 2; K = dict(r=.015, step=(.055, .04, .05), amp=.0035, freq=8, chips=.016, moss=.2, grime=.55, wet=.08)
        if kind == "stone": block(b, (l - .008, .16, .30), (c, -.08, -.03 + r.uniform(-.003, .003)), mat=LIME, seed=s, **K)
        elif kind == "sand": block(b, (l - .008, .152, .30), (c, -.078, -.03), mat=SAND, seed=s, **{**K, "chips": .008, "moss": .05})
        elif kind == "sunk": q = PBuf(); block(q, (l - .012, .16, .30), (0, 0, 0), mat=LIME, seed=s, **{**K, "chips": .024, "moss": .4}); b.merge(q.xform(rot("y", -.042) @ rot("x", -.05), (c, -.082, -.043)))
        elif kind == "broken":                                                                        # split stone held by two flat straps
            for j, (u, v) in enumerate(((x, x + l * .46), (x + l * .46, x + l))): q = PBuf(); block(q, (v - u - .005, .16, .30), (0, 0, 0), mat=LIME, seed=key_seed(s, j), **{**K, "chips": .022}); b.merge(q.xform(rot("z", (.02, -.02)[j]) @ rot("x", (.01, -.03)[j]), ((u + v) / 2, -.08, -.03 - .005 * j)))
            for y, z, n_ in ((-.115, .1225, Z), (-.045, .1225, Z)): beam(b, (c - .13, y, z), (c + .11, y, z), .028, .007, core.IRON, key_seed(s, y), up=n_, **IK); [bolt(b, (c + e, y, z + .002), Z, .009, 3) for e in (-.105, -.055, .035, .088)]
        elif kind == "bricks":
            m = max(3, int(round(l / .074))); p = l / m; prism(b, rect(x + .004, x + l - .004, -.150, -.008), ((0, 0, .095), np.eye(3)), .26, GRIT, 3, grime=.8); [block(b, (p - .009, .158, .225), (x + p * (j + .5), -.080 + r.uniform(-.004, .004), .0075 + r.uniform(-.005, .003)), rot("x", r.uniform(-.012, .012)), BRICK, key_seed(s, j), r=.007, step=(.05, .05, .06), amp=.003, chips=.012, grime=.6, moss=.15 * r.random()) for j in range(m)]
        elif kind == "beam": beam(b, (x + .005, -.080, .035), (x + l - .005, -.080, .035), .150, .165, TIMBER, s, r=.010, step=(.09, .04, .04), amp=.004, chips=.010, grime=.7, moss=.12); [lathe(b, [(0, 0), (.017, 0), (.014, .007), (0, .009)], (x + q, -.08, .117), Z, 10, core.IRON, 3, closed=False) for q in (.09, l - .09)]; block(b, (l - .02, .14, .14), (c, -.080, -.115), mat=GRIT, seed=3, r=.01, step=.2, amp=.003)
        x += l
    prism(b, rect(.0005, L - .0005, -.150, -.006), ((0, 0, -.05), np.eye(3)), .122, GRIT, 7, grime=.9)
    return b.paint(lambda V, C: C + np.stack([.25 * sstep(.05, -.02, V[:, 2]), .35 * sstep(.05, .0, V[:, 2]) * (V[:, 1] < -.1), .3 * sstep(.06, 0, V[:, 2]), 0 * V[:, 0]], 1))
def odd_kerb(seed, R=2.):
    b = PBuf()
    if not R: _odd_stones(b, 2., seed, (("stone", .5), ("beam", .62), ("sand", .42), ("sunk", .46))); return res(b, [box_hull(0, 2, -.16, 0, -.18, .12)], module=(2, 0, 0), tiles=(), connections=run_con(2.), pivot="start of the run, back edge (pavement side) on y = 0, z = 0 road level; road on -Y", view=dict(WV, az=-115, eye=1.3, fill=.84, ground_z=0.), close=dict(at=(1., -.1, .06), dist=1.2, pitch=24), notes="Straight run with the same section as ORRA-0107_CurbStraight_2m: old stone, a squared beam that took the place of a lost stone, a newer brown stone, a tilted one.")
    a = math.pi / 4; Lm = (R + .08) * a; _odd_stones(b, Lm, seed, (("sand", .36), ("bricks", .30), ("broken", .52), ("sunk", .42)))
    f = lambda V: np.c_[(R - V[:, 1]) * np.sin(V[:, 0] / Lm * a), R - (R - V[:, 1]) * np.cos(V[:, 0] / Lm * a), V[:, 2]]; b.deform(f)
    hu = [np.vstack([f(np.c_[A([k, k, k + 1, k + 1]) / 4 * Lm, A([-.16, 0, 0, -.16]), np.full(4, z)]) for z in (-.18, .12)]) for k in range(4)]; e, d = bow_ends(f, Lm)
    return res(b, hu, module=None, connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", e, d)], pivot="start of the arc, back edge on y = 0, tangent along +X, z = 0 road level", view=dict(WV, az=-108, eye=1.3, fill=.84, ground_z=0.), close=dict(at=(.8, .05, .06), dist=1.2, pitch=26, az=-100),
        notes="45 degree arc with a back edge radius of 2.0 m, same section and joints as ORRA-0107_CurvedCurb_R2Outer. Every stone was replaced at another time: a newer brown one, four bricks on end, a split stone under two bolted straps, a sunk one. The pavement lies inside the bend.")

@lean(.9)
def strapped_corner(seed):
    b = PBuf(); g = np.random.default_rng(seed); KS = dict(r=.015, step=(.055, .04, .05), amp=.0035, freq=8, chips=.018, moss=.22, grime=.55, wet=.08); w = .16
    block(b, (.46 - .008, w, .30), (.23, -.08, -.03), mat=LIME, seed=key_seed(seed, 1), **KS); block(b, (.54 - .008, w, .30), (.73, -.083, -.036), rot("x", -.02), LIME, key_seed(seed, 2), **KS); c = PBuf()       # first leg old, second leg partly small setts
    block(c, (.38 - .008, w, .30), (.81, -.08, -.03), mat=SAND, seed=key_seed(seed, 3), **{**KS, "chips": .008}); prism(c, rect(.005, .615, -.152, -.006), ((0, 0, -.02), np.eye(3)), .16, GRIT, 3, grime=.9)
    for i in range(4):
        for j in range(2): block(c, (.150 - .008, .078, .15), (.155 * i + .078, -.119 + j * .080, .045 + g.uniform(-.006, .004)), rot("z", g.uniform(-.03, .03)), SETT if (i + j) % 3 else SETTN, key_seed(seed, "s", i, j), r=.012, step=.04, amp=.004, chips=.012, moss=.2, grime=.55)
    b.merge(c.xform(rot("z", math.pi / 2), (1., 0, 0)))
    for k, (a0, a1, d) in enumerate(((-math.pi / 2, -.86, (0, 0)), (-.86, 0, (.003, -.002)))): a = np.linspace(a0, a1, 8); p = np.vstack([[[1.004 + d[0], -.004 + d[1]]], np.c_[1 + w * np.cos(a), w * np.sin(a)] + A([.004 + d[0], -.004 + d[1]])]); core.stone(b, inset_poly(ccw(p), .0022), (A([0, 0, .12 - .004 * k]), np.eye(3)), 0, .30, LIME, key_seed(seed, "q", k), .016, rr=.014, dome=.001, amp=.003, freq=10, corner=.004, wob=0, chips=.018, moss=.25, grime=.55)      # corner stone split in two
    q = np.linspace(-math.pi / 2 - .0, 0, 15); leg = .30; ro = w + .0045                            # bent iron band round the split stone, with an ear on each leg
    P = np.vstack([[(1 - leg, -ro)], [(1 - leg * .5, -ro)], np.c_[1 + ro * np.cos(q), ro * np.sin(q)], [(1 + ro, leg * .5)], [(1 + ro, leg)]]); N = nrm_rows(np.gradient(P, axis=0)); N = np.c_[N[:, 1], -N[:, 0]]
    for z in (.082, .030):
        G = np.stack([np.c_[P + N * .0035, np.full(len(P), z + e)] for e in (-.016, .016)]); slab_grid(b, G, .007, core.IRON, key_seed(seed, "b", z), grime=.7)
        for x, y, n in ((1 - leg + .03, -ro - .003, (0, -1, 0)), (1 - leg + .10, -ro - .003, (0, -1, 0)), (1 + ro + .003, leg - .03, (1, 0, 0)), (1 + ro + .003, leg - .10, (1, 0, 0))): bolt(b, (x, y, z), n, .010, 3)
    for t in (-1.2, -.35): d = A([math.cos(t), math.sin(t)]); beam(b, (1 + d[0] * (ro + .004), d[1] * (ro + .004), .012), (1 + d[0] * (ro + .004), d[1] * (ro + .004), .128), .030, .008, core.IRON, key_seed(seed, "u", t), up=(*d, 0), **IK); beam(b, (1 + d[0] * (ro + .006), d[1] * (ro + .006), .1245), (1 + d[0] * .055, d[1] * .055, .1245), .030, .008, core.IRON, key_seed(seed, "v", t), **IK)
    b.paint(lambda V, C: C + np.stack([.25 * sstep(.05, -.02, V[:, 2]), .28 * sstep(.05, .0, V[:, 2]), .3 * sstep(.06, 0, V[:, 2]), 0 * V[:, 0]], 1))
    hu = [box_hull(0, 1, -w, 0, -.18, .12), box_hull(1, 1 + w, 0, 1, -.18, .12), [(1 + w * math.cos(t), w * math.sin(t), z) for t in np.linspace(-math.pi / 2, 0, 5) for z in (-.18, .12)] + [(1, 0, z) for z in (-.18, .12)]]
    return res(b, hu, module=None, connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (1, 1, 0), (0, 1, 0))], pivot="start of the first leg, back edge on y = 0, z = 0 road level; the pavement corner is at (1, 0)", view=dict(WV, az=-48, eye=1.3, fill=.84, ground_z=0.), close=dict(at=(1.08, -.05, .07), dist=1.0, az=-48, pitch=24),
        notes="Tight 90 degree corner with the joints of ORRA-0108_CornerCurb. The corner stone is split and held by two bent iron bands and two cramps over the top; one leg was filled with small setts and a newer brown stone. Pavement inside the corner.")

@lean(.75)
def plated_cut(seed):
    b = PBuf(); L, D = 2.4, 1.2; g = np.random.default_rng(seed); K0, K1 = .46, 1.94                      # the kerb stays whole, an iron plate on wedges makes the ramp
    for k, (u, v) in enumerate(((0, .46), (.46, 1.02), (1.02, 1.50), (1.50, 1.94), (1.94, 2.4))): kerb(b, u, v, key_seed(seed, "k", k), 0., mat=SAND if k == 2 else LIME, chips=.016)
    bed_box(b, .001, L - .001, .15, D, .095, .22, seed=3); F = [(rect(u, v, y0, y1), key_seed(seed, "f", y0, u)) for y0, y1, x0, x1, q in ((.17, .62, 0, .92, 1), (.62, 1.2, 0, .74, 2), (.17, .62, 1.62, 2.4, 3), (.62, 1.2, 1.44, 2.4, 4)) for u, v in pairs(x0 + cuts(x1 - x0, .36, .60, key_seed(5661, q)))]
    q, _, _ = split_flag(F[-1][0], 5662, 2); F = F[:-1] + [(a, key_seed(5663, i)) for i, a in enumerate(q)]; flags(b, F, z=.12, thick=.055, chips=.012)
    for (x0, x1, y0, y1), z in (((.92, 1.62, .17, .62), .116), ((.74, 1.44, .62, 1.2), .118)): m = int(round((y1 - y0) / .0735)); w = (y1 - y0) / m; [block(b, (v - u - .009, w - .009, .10), ((u + v) / 2, y0 + (j + .5) * w, z - .05 + g.uniform(-.004, .003)), np.eye(3), BRICK, key_seed(seed, "b", x0, j, u), r=.007, step=.05, amp=.003, chips=.010, grime=.6, moss=.10) for j in range(m) for u, v in pairs(np.unique(np.clip(np.arange(x0 - (j % 2) * .1165, x1 + .24, .233), x0, x1))) if v - u > .04]
    y0, y1, z0, z1 = -.74, .10, .010, .134; sl = (z1 - z0) / (y1 - y0); a = math.atan(sl); up = A([0, -math.sin(a), math.cos(a)]); dn = A([0, math.cos(a), math.sin(a)]); zp = lambda y: z0 + (y - y0) * sl; t = PBuf(); W2 = .66; cx = 1.20
    ln = math.hypot(y1 - y0, z1 - z0); block(t, (2 * W2, ln, .010), (0, ln / 2, -.005), mat=GIRON, seed=key_seed(seed, "pl"), r=.0025, step=(.12, .10, .1), amp=.0010, grime=.6)
    n = 12                                                                                            # raised ribs in a fish bone pattern for grip
    for j in range(n):
        for s in (-1, 1):
            for k in range(3): u = s * (.115 + k * .20); y = .055 + j * (ln - .11) / (n - 1); beam(t, (u - .075, y - s * .022 * 1, .002), (u + .075, y + s * .022 * 1, .002), .011, .007, GIRON, key_seed(seed, "r", j, s, k), r=.002, step=.3, amp=.0003, grime=.5)
    for s in (-1, 1): beam(t, (s * (W2 - .012), .01, .010), (s * (W2 - .012), ln - .01, .010), .022, .020, GIRON, key_seed(seed, "e", s), **KG); [bolt(t, (s * (W2 - .06), y, 0), Z, .010, 3) for y in (.03, ln - .035)]
    R_ = np.stack([X, dn, up], 1); b.merge(t.xform(R_, (cx, y0, z0)))
    for x in (.64, 1.20, 1.76): prism(b, ccw([(y0 + .12, 0), (-.012, 0), (-.012, zp(-.012) - .0135), (y0 + .12, zp(y0 + .12) - .0135)]), (A([x + .055, 0, 0]), np.stack([Y, Z, X], 1)), .11, TIMBER, key_seed(seed, "w", x), grime=.7, wet=.2)
    for s in (-1, 1): x = cx + s * .48; [lathe(b, [(0, -.045), (.016, -.045), (.016, .045), (0, .045)], (x + e, y1 + .008, z1 + .004), X, 12, GIRON, 3, closed=False) for e in (-.05, .05)]; beam(b, (x, y1 + .02, z1 - .0075), (x, y1 + .20, .1265), .15, .008, GIRON, key_seed(seed, "h", s), **KG); [bolt(b, (x + e, y1 + .16, .131), Z, .010, 3) for e in (-.045, .045)]
    b.paint(lambda V, C: C + np.stack([.25 * sstep(.05, -.02, V[:, 2]), .28 * sstep(.05, .0, V[:, 2]), .3 * sstep(.06, 0, V[:, 2]), 0 * V[:, 0]], 1)); even(b, .7)
    hu = [box_hull(0, L, 0, D, -.16, .12), [(x, y, z) for x in (cx - W2, cx + W2) for y, z in ((y0, 0), (y0, z0 + .002), (y1, z1 + .002), (y1, 0))]]
    return res(b, hu, clips=[((0, 0, 0), (-1, 0, 0), False), ((L, 0, 0), (1, 0, 0), False)], module=(2.4, 0, 0), connections=run_con(L, 0., ("pavement", (1.2, D, .12), (0, 1, 0)), ("road", (1.2, y0, 0), (0, -1, 0))), pivot="start of the run on the road edge: kerb front on y = 0, z = 0 road level; pavement on +Y at z = 0.12", view=dict(WV, az=-118, eye=1.8, fill=.82, ground_z=0.), close=dict(at=(1.2, -.3, .08), dist=1.6, az=-125, pitch=26),
        notes="Kerb that was never lowered: a ribbed iron plate 1.32 m wide lies on three timber wedges and is hinged to the pavement; it reaches 0.74 m into the road with a slope of 15 per cent. Bricks and one brown kerb stone fill older openings. The kerb front is on y = 0; next to ORRA-0107 pieces (back edge on y = 0) shift by 0.16 m. Lip 10 mm at the road, 14 mm at the pavement.")

@lean(.8)
def spliced_channel(seed):
    b = PBuf(); L, W, LD = 2., .34, .16; r = np.random.default_rng(seed); G0, G1 = .58, 1.46; ds = lambda y: .070 * np.clip(np.sin(np.pi * np.clip(y / W, 0, 1)), 0, 1) ** .85           # same section as ORRA-0110
    for k, (u, v) in enumerate(((0, G0 - .02), (G1 + .03, L))): q = PBuf(); block(q, (v - u - .007, W - .004, .18), ((u + v) / 2, W / 2, -.09), mat=LIME, seed=key_seed(seed, k), r=.010, step=(.05, .024, .07), amp=.0032, freq=9, chips=.016, grime=.5); b.merge(q.deform(lambda V: np.c_[V[:, :2], V[:, 2] - ds(V[:, 1]) * np.clip((V[:, 2] + .18) / .18, 0, 1)]))
    for k, (u, v) in enumerate(((0, .52), (.52, .98), (1.62, 2.))): block(b, (v - u - .008, LD - .006, .16), ((u + v) / 2, W + LD / 2, -.08), mat=LIME, seed=key_seed(seed, "l", k), r=.010, step=(.05, .04, .06), amp=.003, chips=.012, grime=.45, moss=.3)
    [block(b, (.071 - .009, LD - .008, .15), (.98 + .0711 * (j + .5), W + LD / 2, -.077 + r.uniform(-.004, .003)), np.eye(3), BRICK, key_seed(seed, "b", j), r=.007, step=.05, amp=.003, chips=.011, grime=.6, moss=.12) for j in range(9)]
    prism(b, rect(.002, L - .002, .004, .496), ((0, 0, -.082), np.eye(3)), .10, GRIT, 7, grime=1., wet=.6)
    zc, ro, th = -.004, .082, .010; n = 13; a = np.linspace(math.pi, 2 * math.pi, n); x0, x1 = G0 - .17, G1 + .17                  # split iron pipe laid through the gap, ends resting in the old stones
    def shell(u0, u1, ro_, th_, mat, sd):
        U = np.c_[W / 2 + ro_ * np.cos(a), zc + ro_ * np.sin(a)]; I_ = np.c_[W / 2 + (ro_ - th_) * np.cos(a[::-1]), zc + (ro_ - th_) * np.sin(a[::-1])]; S_ = np.vstack([U, I_]); m = len(S_); V = np.vstack([np.c_[np.full(m, u), S_] for u in (u0, u1)]); i = np.arange(m); j = (i + 1) % m; F = np.stack([j, j + m, i + m, i], 1); s_ = np.r_[0, np.cumsum(np.hypot(*(np.roll(S_, -1, 0) - S_).T))]; UV = np.stack([np.c_[0 * i, s_[i + 1]], np.c_[0 * i + u1 - u0, s_[i + 1]], np.c_[0 * i + u1 - u0, s_[i]], np.c_[0 * i, s_[i]]], 1); b.add(V, F, UV, [.5, .05, .55, .5], mat)
        for e, o in ((0, 1), (1, -1)): E = [[k, k + 1, 2 * n - 2 - k, 2 * n - 1 - k][::o] for k in range(n - 1)]; E = A(E) + e * m; b.add(V, E, V[E][:, :, 1:] * 1., [.5, .05, .6, .5], mat)
    shell(x0, x1, ro, th, core.IRON, 1); [shell(u, u + .055, ro + .014, .014 - .0005, core.IRON, 2) for u in (x0 + .16, (x0 + x1) / 2 - .027, x1 - .21)]
    for u in (x0 + .187, (x0 + x1) / 2, x1 - .183):
        for s in (-1, 1): block(b, (.055, .044, .010), (u, W / 2 + s * (ro + .030), zc - .001), mat=core.IRON, seed=3, **{**IK, "step": .05}); bolt(b, (u, W / 2 + s * (ro + .034), zc + .004), Z, .010, 3)
    for k in range(120):                                                                              # stones and clay packed beside the pipe
        s = 1 if k % 2 else -1; x = r.uniform(G0, G1); y = W / 2 + s * r.uniform(.105, .158); q = r.uniform(.011, .026); blob(b, (x, y, -.026 + r.uniform(-.008, .004)), (q, q * .8, q * .6), LIME if r.random() < .7 else BASALT, key_seed(seed, "p", k), 2 if q > .02 else 1, amp=.14, facet=.3, grime=.85, wet=.35, moss=.12)
    field(b, G0 - .03, G1 + .04, .006, W - .006, .04, lambda X_, Y_: -.030 - .055 * np.exp(-((Y_ - W / 2) / .10) ** 4) + .005 * noise3(np.stack([X_.ravel() * 14, Y_.ravel() * 14, 0 * X_.ravel()], 1), 7).reshape(X_.shape), GRIT, lambda X_, Y_, Z_: np.stack([.5 + 0 * X_, .25 + 0 * X_, .6 + 0 * X_, .4 + 0 * X_], -1))
    silt = lambda X_, Y_: -.0665 + .010 * pnoise_xy(X_, Y_, 2., 7, 981, 2) - .06 * ((Y_ - W / 2) / .12) ** 2 * .35
    for u, v in ((0, x0 + .01), (x1 - .01, L)): field(b, u, v, W / 2 - .085, W / 2 + .085, .03, silt, GRIT, lambda X_, Y_, Z_: np.stack([0 * X_ + .95, .25 + .5 * pnoise_xy(X_, Y_, 2., 9, 982, 2), 0 * X_ + .6, 0 * X_ + .4], -1))
    blob(b, (x0 + .02, W / 2, -.085), (.07, .085, .030), MOSS, 7, 3, amp=.3, freq=1.9, flat_bottom=-.3); b.paint(lambda V, C: C + np.stack([.8 * sstep(-.020, -.058, V[:, 2]) * (V[:, 1] < W) * (V[:, 2] > -.085), .40 * sstep(-.012, -.045, V[:, 2]) * (V[:, 1] < W), .22 * sstep(-.02, -.06, V[:, 2]), 0 * V[:, 0]], 1))
    ys = [0, .06, .12, .22, .28, W]; hu = [[(x, y, z) for x in (0, L) for y, z in ((p, -.18), (q, -.18), (p, -float(ds(p))), (q, -float(ds(q))))] for p, q in zip(ys[:-1], ys[1:])] + [box_hull(0, L, W, W + LD, -.18, 0)]
    return res(b, hu, clips=tile_clips(0, L), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the road edge (y = 0), z = 0 road level", view=dict(WV, az=-108, eye=1.6, fill=.80, ground_z=-.24), close=dict(at=(.95, .17, -.02), az=-112, dist=1.1, pitch=36),
        notes="Same section and joints as ORRA-0110_DrainageChannel (dish 0.34 m, ledge 0.16 m, 70 mm deep). In the middle the dish is lost over 0.9 m: a split iron pipe with three bolted collars carries the water on, packed with stones; part of the ledge is bricks.")

@lean(.9)
def half_grate(seed):
    b = PBuf(); LX, LY = .82, .50; zt = -.004; fr = .040
    for y in (fr / 2, LY - fr / 2): beam(b, (.002, y, zt - .030), (LX - .002, y, zt - .030), fr - .002, .06, core.IRON, key_seed(seed, "f", y), **KG)
    for x in (fr / 2, LX - fr / 2, .415): beam(b, (x, fr - .002, zt - .030), (x, LY - fr + .002, zt - .030), fr - .002 if x != .415 else .030, .06, core.IRON, key_seed(seed, "g", x), **KG)
    x0, x1 = fr, .40; n = 8; p = (x1 - x0) / n                                                          # left half: what is left of the cast grate, bars that swell in the middle
    for k in range(1, n):
        x = x0 + p * k
        if k == 6: beam(b, (x, fr, zt - .017), (x, LY - fr, zt - .017), .020, .024, TIMBER, key_seed(seed, "wd"), r=.004, step=.08, amp=.001, grime=.8, wet=.4); [wrap(b, (x, y, zt - .017), Y, .0165, .0035, 4, .008, key_seed(seed, "wi", y), core.IRON) for y in (.085, LY - .085)]; continue       # a lost bar, replaced by a stick wired in place
        G = A([(x + s * (.0065 + .0045 * math.sin(math.pi * t) ** 2), fr - .002 + (LY - 2 * fr + .004) * t) for s, q in ((-1, np.linspace(0, 1, 9)), (1, np.linspace(1, 0, 9))) for t in q]); prism(b, ccw(G), ((0, 0, zt - .004), np.eye(3)), .040, core.IRON, key_seed(seed, "b", k), grime=.6)
    for y in (LY * .36, LY * .64): beam(b, (x0, y, zt - .030), (x1, y, zt - .030), .020, .026, core.IRON, key_seed(seed, "c", y), **KG)
    a0, a1 = .385, LX - .004; nx, ny = 5, 5; bx, by = a0 + .060, .055; hw, hh = (a1 - .045 - bx) / nx, (LY - 2 * by) / ny; zp = zt + .008              # right half: a riveted plate with drilled holes
    R0, N = .0135, 16; q = np.arange(N) * 2 * math.pi / N; Q = np.stack([np.cos(q), np.sin(q)], 1); M_ = Q / np.maximum(np.abs(Q[:, 0]), np.abs(Q[:, 1]))[:, None]
    for i in range(nx):
        for j in range(ny):
            c = A([bx + (i + .5) * hw, by + (j + .5) * hh]); rings = [np.c_[c + M_ * (hw / 2, hh / 2), np.full(N, zp)], np.c_[c + Q * (R0 + .002), np.full(N, zp)], np.c_[c + Q * R0, np.full(N, zp - .002)], np.c_[c + Q * R0, np.full(N, zp - .008)], np.c_[c + M_ * (hw / 2, hh / 2), np.full(N, zp - .008)]]; V = np.vstack(rings); I = np.arange(5 * N).reshape(5, N); F = np.vstack([np.stack([I[r_], np.roll(I[r_], -1), np.roll(I[r_ + 1], -1), I[r_ + 1]], 1) for r_ in range(4)]); UV = V[F][:, :, :2] * 1.; j_ = np.arange(N); UV[2 * N:3 * N] = np.stack([np.c_[(j_ + e) * .0053, 0 * j_ + f] for e, f in ((0, 0.), (1, 0.), (1, .006), (0, .006))], 1); b.add(V, F, UV, [.12, 0, .4, .5], GIRON)
    for u0, u1, v0, v1 in ((a0, a1, .004, by), (a0, a1, LY - by, LY - .004), (a0, bx, by, LY - by), (bx + nx * hw, a1, by, LY - by)): prism(b, rect(u0, u1, v0, v1), ((0, 0, zp), np.eye(3)), .008, GIRON, 5, grime=.5)
    [lathe(b, [(0, 0), (.011, 0), (.010, .004), (.005, .0065), (0, .007)], (x, y, zp), Z, 10, GIRON, 3, closed=False) for x, y in [(u, v) for u in np.linspace(a0 + .025, a1 - .022, 7) for v in (.026, LY - .026)] + [(u, v) for u in (a0 + .025, a1 - .022) for v in np.linspace(.12, LY - .12, 4)]]
    prism(b, rect(.004, LX - .004, .004, LY - .004), ((0, 0, -.30), np.eye(3)), .04, GRIT, 9, grime=1., wet=1.)
    for y0 in (.006, LY - .006): beam(b, (.0, y0, -.19), (LX, y0, -.19), .010, .25, GRIT, 7, grime=1., wet=.8)
    for x_ in (.006, LX - .006): beam(b, (x_, .012, -.19), (x_, LY - .012, -.19), .010, .25, GRIT, 8, grime=1., wet=.8)
    b.paint(lambda V, C: C + np.stack([.25 * (V[:, 2] < -.02), .15 * (V[:, 2] < -.02), 0 * V[:, 0], 0 * V[:, 0]], 1))
    return res(b, [box_hull(0, LX, 0, LY, -.34, zp)], module=(.82, 0, 0), tiles=(), connections=run_con(LX), pivot="start corner on the road edge (y = 0), z = 0 road level", sharp=35., view=dict(WV, az=-105, eye=1.3, fill=1.05, ground_z=-.30), close=dict(at=(.42, .25, 0), dist=.95, pitch=50, az=-100),
        notes="Drain cover 0.82 x 0.50 m for a gap in an ORRA-0110 or 2610 channel run. One half is the old cast grate with one bar replaced by a stick held with wire, the other half broke away and is closed by a riveted plate with 25 drilled holes. Slots 26 to 34 mm. Dark sump 0.30 m deep included; put a kerb behind it at y = 0.5.")

# ------------------------------------------------------------------ 2612 to 2615
def pattress(b, c, n, R, seed, mat=GIRON):
    """Round cast wall plate with ribs, washer and nut on the end of a tie rod."""
    c, n = A(c, float), unit(n); t = unit(np.cross(n, Z)) if abs(n[2]) < .9 else X; q = np.cross(n, t); lathe(b, [(0, 0), (R, 0), (R, .012), (R - .012, .020), (R * .55, .024), (.045, .040), (0, .040)], c, n, 28, mat, seed, closed=False, grime=.55)
    for k in range(3): a = k * math.pi / 3; d = t * math.cos(a) + q * math.sin(a); beam(b, c - d * (R - .014) + n * (.026 + .0007 * k), c + d * (R - .014) + n * (.026 + .0007 * k), .016, .020, mat, key_seed(seed, k), up=n, **KG)
    lathe(b, [(0, .036), (.044, .036), (.044, .046), (.030, .046), (.030, .076), (0, .076)], c, n, 6, core.IRON, seed, closed=False, grime=.7); rod(b, c + n * .06, c + n * .115, .014, core.IRON, seed, 10); return b
def dog(b, p, q, n, seed):
    """Iron timber dog: a flat bar with two bent spikes between p and q."""
    p, q, n = A(p, float), A(q, float), unit(n); beam(b, p + n * .006, q + n * .006, .022, .010, core.IRON, seed, up=n, **IK); return b

@lean(.68)
def propped_culvert(seed):
    b = PBuf(); g = np.random.default_rng(seed); W, HT, sp, r0, D = 1.95, 2.05, .55, .80, .50; Zb = -.35; hs = fit([.27, .25, .28, .24, .26, .25, .23, .26, .24], HT - Zb); XR = .62                       # right of XR the top courses are rebuilt in brick
    ck = lambda z: .10 + .34 * (z - 1.3) + .05 * np.sin(9 * z)                                       # crack from the crown to the top
    def cl(p):
        p = hole(0, sp, r0 + .14)(p) if poly_centroid(p)[1] > sp - .02 else (clip_poly(p, (1, 0), -r0) if poly_centroid(p)[0] < 0 else clip_poly(p, (-1, 0), -r0)) if abs(poly_centroid(p)[0]) < r0 + .5 else p
        if p is None or len(p) < 3: return None
        x, z = poly_centroid(p)
        if z > sp + r0 and abs(x - ck(z)) < .5: s = float(ck(z + .05) - ck(z - .05)) / .1; d = ck(z) - s * z; p = clip_poly(p, (1, -s), d - .014) if x < ck(z) else clip_poly(p, (-1, s), -d - .014)
        return p if p is None or len(p) < 3 or not (poly_centroid(p)[0] > XR and poly_centroid(p)[1] > 1.56) else None
    mface(b, "-y", 0., -W, W, hs, .32, .62, key_seed(seed, "f"), Zb, clip=cl, depth=.24, moss=.4, wet=.2); fr = frame((0, 0, 0), (0, -1, 0)); m = 13
    bricks(b, (XR - .10, .012, 1.52), X, Z, W - XR + .09, HT - 1.52, key_seed(seed, "bk"), depth=.105, mat=BRICK, back=False)
    for k in range(m):                                                                              # arch stones, the crown has dropped on the timber centring
        t0, t1 = math.pi * k / m, math.pi * (k + 1) / m; drop_ = .055 * math.exp(-((k - 7.) / 1.6) ** 2); p = ccw(A([(r * math.cos(t), sp + r * math.sin(t) - drop_ * 1.) for r, t in ((r0, t0), (r0 + .26, t0), (r0 + .26, t1), (r0, t1))])); core.stone(b, inset_poly(p, .006 + .003 * (abs(k - 7) < 2)), fr, .02 + g.uniform(-.008, .012), .34, LIME, key_seed(seed, "v", k), .06, rr=.016, dome=.009, amp=.005, corner=.012, chips=.016, moss=.35, wet=.2)
    for s in (-1, 1): t = np.linspace(0, math.pi / 2, 9); prism(b, ccw([(s * (r0 + .02), Zb), (s * (W - .02), Zb), (s * (W - .02), HT - .01), (0, HT - .01)] + [(s * math.sin(q) * (r0 + .03), sp + math.cos(q) * (r0 + .03)) for q in t]), frame((0, .11, 0), (0, -1, 0)), D - .11, GRIT, 3, grime=.9, wet=.2)
    for s in (-1, 1): mface(b, "+x" if s < 0 else "-x", s * r0, .24, 1.6, fit([.28, .3, .32], sp - Zb), .4, .7, key_seed(seed, "in", s), Zb, depth=.18, moss=.4, wet=.6); prism(b, rect(*sorted((s * (r0 + .045), s * (r0 + .16))), Zb + .01, sp + .03), frame((0, .47, 0), (0, -1, 0)), 1.12, GRIT, 7, grime=.9, wet=.5)
    lining(b, 0, sp, r0, 0, math.pi, .325, 1.6, key_seed(seed, "so"), w=.30, ring=.20); t = np.linspace(math.pi, 0, 60); ring_bed(b, np.c_[r0 * np.cos(t), sp + r0 * np.sin(t) - .055 * np.exp(-((t * m / math.pi - 7.5) / 1.6) ** 2)], -.006, .355, .26, wet=.2); prism(b, rect(-r0 - .1, r0 + .1, Zb, sp + r0 + .1), frame((0, 1.58, 0), (0, -1, 0)), .05, GRIT, 5, grime=1., wet=.9)
    for x in (-W, W): mface(b, "-x" if x < 0 else "+x", x, 0, D, hs, .25, .46, key_seed(seed, "e", x), Zb, depth=.12, moss=.35, clip=(under(lambda a: 1.56) if x > 0 else None))
    bricks(b, (W - .012, 0., 1.53), Y, Z, D, HT - 1.53, key_seed(seed, "bs"), depth=.10, mat=BRICK, back=False); coping(b, W + ck(HT) + .02, -.06, D + .04, HT, .12, key_seed(seed, "cp"), 0, .5, .85, x0=-W - .04, moss=.45, periodic=False)
    x = ck(HT) + .02; n = 21; w = (W + .03 - x) / n; [block(b, (w - .009, .215, .10), (x + (i + .5) * w, .055 + .225 * j, HT + .05 + g.uniform(-.004, .003)), np.eye(3), BRICK, key_seed(seed, "bc", i, j), r=.007, step=.05, amp=.003, chips=.012, grime=.6, moss=.15 * g.random()) for i in range(n) for j in range(2)]      # brick on edge where the coping is lost
    for y in (.12, .52):                                                                             # timber centring: sole, posts, head beam, curved rib from short boards, struts
        beam(b, (-.80, y, -.05), (.80, y, -.05), .16, .14, TIMBER, key_seed(seed, "so", y), **{**TM, "moss": .3}); [beam(b, (s * .66, y, .02), (s * .66, y, .50), .14, .14, TIMBER, key_seed(seed, "po", y, s), up=X, **TM) for s in (-1, 1)]; beam(b, (-.785, y, .565), (.785, y, .565), .12, .13, TIMBER, key_seed(seed, "he", y), **TM)
        q = np.linspace(.12, math.pi - .12, 6); Rr = r0 - .12; [beam(b, (Rr * math.cos(a), y + .05 * (i % 2) - .025, sp + Rr * math.sin(a)), (Rr * math.cos(c), y + .05 * (i % 2) - .025, sp + Rr * math.sin(c)), .045, .14, PINE if i == 2 else TIMBER, key_seed(seed, "rb", y, i), up=(math.cos((a + c) / 2), 0, math.sin((a + c) / 2)), **TM) for i, (a, c) in enumerate(pairs(q))]
        [beam(b, (0, y, .63), (.60 * math.cos(a), y, sp + .60 * math.sin(a)), .09, .09, TIMBER, key_seed(seed, "st", y, a), up=Y, **TM) for a in (.85, math.pi / 2, math.pi - .85)]; [dog(b, (s * .66, y - .066, .43), (s * .60, y - .062, .60), (0, -1, 0), key_seed(seed, "dg", s)) for s in ((-1, 1) if y < .3 else ())]
    for i, a in enumerate(np.linspace(.16, math.pi - .16, 13)): R_ = .014 + (Rr * math.cos(q[1] / 2 - q[0] / 2) + .07) / math.cos((a - q[0]) % (q[1] - q[0]) - (q[1] - q[0]) / 2); d = A([math.cos(a), 0, math.sin(a)]); beam(b, A([0, .02, sp]) + d * R_, A([0, .66, sp]) + d * R_, .125, .032, TIMBER, key_seed(seed, "lg", i), up=d, **TM)
    for x, z in ((-1.42, 1.42), (1.42, 1.30)): pattress(b, (x, -.012, z), (0, -1, 0), .17, key_seed(seed, "pt", x))
    top = lambda y: 1.42 + .58 * (y + .30) if y < -.30 else 1.42; Y0 = -1.6; wh = fit([.30, .27, .29, .25, .26, .24, .22], 1.42 - Zb)                        # left wing stands, right wing slid and is held by boards
    mface(b, "+x", -1.30, Y0, -.005, wh, .30, .56, key_seed(seed, "wi"), Zb, clip=under(top), depth=.17, moss=.5, wet=.25); mface(b, "-x", -W, Y0, -.005, wh, .30, .56, key_seed(seed, "wo"), Zb, clip=under(top), depth=.17, moss=.4); mface(b, "-y", Y0, -W, -1.30, fit([.3, .3, .3], top(Y0) - Zb), .25, .5, key_seed(seed, "we"), Zb, depth=.16, moss=.5, wet=.3)
    prism(b, ccw([(Y0 + .04, Zb), (0, Zb), (0, 1.40), (-.30, 1.40), (Y0 + .04, top(Y0) - .02)]), (A([-1.625 + .16, 0, 0]), np.stack([Y, Z, X], 1)), .32, GRIT, 4, grime=.9); stonerow(b, (-1.625, -.32, 1.52), (-1.625, -.01, 1.52), .74, .11, key_seed(seed, "w1"), .3, .5, moss=.4); stonerow(b, (-1.625, Y0 - .03, top(Y0 - .03) + .10), (-1.625, -.33, top(-.33) + .11), .74, .11, key_seed(seed, "w2"), .4, .6, moss=.45)
    bt = lambda y: .98 + .42 * (y + .2) if y < -.2 else .98; dy = A([.18, -1., 0]); dy = dy / np.linalg.norm(dy)
    for j in range(5):
        z = -.12 + j * .20; ln = 1.62 if z < .30 else 1.62 - (z - .30) * 2.3; ln > .3 and beam(b, A([1.36 + .02 * j, -.02, z + .09]), A([1.36 + .02 * j, 0, z + .09]) + dy * ln, .036, .185, TIMBER if j != 1 else PINE, key_seed(seed, "rv", j), up=Z, r=.006, step=(.14, .05, .05), amp=.003, chips=.010, grime=.75, moss=.2, wet=.25)
    for k, y in enumerate((-.16, -.72, -1.30)): p = A([1.30, 0, 0]) + dy * (-y); bar(b, (*p[:2], -.45), (p[0] + .05, p[1], bt(y) + .14), .052, key_seed(seed, "sk", k), TIMBER, 10, .005, .10, moss=.25)
    q0 = A([1.33, 0, .62]) + dy * .72; beam(b, q0, (.86, -1.62, .02), .10, .10, TIMBER, key_seed(seed, "rk"), **TM); block(b, (.40, .34, .12), (.80, -1.68, -.02), rot("z", .5), LIME, key_seed(seed, "rkp"), r=.02, step=.06, amp=.007, chips=.016, moss=.4, wet=.3)
    for i in range(34): y = -g.uniform(.05, 1.55); s = g.uniform(.09, .20); x = 1.62 + g.uniform(-.10, .42); zt = bt(y) - .10 - (x - 1.5) * .30; blob(b, (x, y, zt - s * .5 - .10 * (i % 3)), (s * 1.2, s, s * .7), LIME, key_seed(seed, "rb", i), 3, amp=.12, facet=.30, moss=.35, grime=.6)
    prism(b, ccw([(Y0 + .15, Zb), (-.02, Zb), (-.02, .82), (Y0 + .15, .34)]), (A([1.92, 0, 0]), np.stack([Y, Z, X], 1)), .48, core.EARTH, 6, grime=.7, moss=.3)
    P = rows_(2.50, -1.9, -.02, (.5, .6, .45, .5), .5, .9, key_seed(seed, "ap"), False, -1.28); flags(b, P, lambda x, y: -.03 + .035 * (np.abs(x) / 1.2) ** 2 + .04 * y / 1.9 - .03, thick=.16, wet=.6, moss=.5, rr=.018, amp=.005); bed_box(b, -1.27, 1.21, -1.88, 1.6, -.15, .30, seed=9, wet=.8)
    wetzone(b, .75, -.2, .35, .4, .3); ferns(b, [(-1.05, -.10, 0.), (-.30, -.04, HT - .02), (1.75, -.9, .52)], seed, 7, .22); tufts(b, [(1.62 + g.uniform(-.05, .35), y, bt(y) - .18) for y in (-.3, -.6, -.95, -1.3)], seed, (.10, .24))
    hu = [box_hull(-W, -r0, 0, D, Zb, HT + .1), box_hull(r0, W, 0, D, Zb, HT + .1), box_hull(-r0, r0, 0, D, sp + r0 * .72, HT + .1), box_hull(-.80, .80, .02, .62, -.12, sp + r0 * .72), box_hull(-1.28, 1.25, -1.9, 0, Zb, -.05), box_hull(-r0, r0, .62, 1.6, Zb, -.04), [(x, y, z) for x in (-W, -1.28) for y, z in ((0, Zb), (0, 1.52), (-.3, 1.52), (Y0, Zb), (Y0, top(Y0) + .10))], [(x, y, z) for x in (1.25, 2.1) for y, z in ((0, Zb), (0, 1.0), (-1.6, Zb), (-1.6, .40))]]
    return res(b, hu, connections=[("stream out", (0, -1.9, -.05), (0, -1, 0)), ("wall left", (-W, 0, 0), (-1, 0, 0)), ("wall right", (W, 0, 0), (1, 0, 0)), ("road surface", (0, .25, HT + .12), (0, 0, 1))], pivot="centre of the opening at the face of the headwall, z = 0 water bed; water leaves along -Y", view=dict(WV, az=-104, eye=2.0, fill=.82, ground_z=-.10), close=dict(at=(0, 0, .95), dist=2.5, az=-84, pitch=8),
        notes="Culvert mouth 1.60 m wide that would fall down without help: the crown of the arch dropped by 5 cm and rests on two timber centrings, a crack runs up to the coping, two iron wall plates hold the front together. The upper right corner is rebuilt in brick; the right wing wall slid away and boards, stakes and a raking strut hold the bank. The opening is blocked by the timber (scenery, not a passage). Road level is 2.17 m.")

@lean(.85)
def brick_breach(seed):
    b = PBuf(); L = 2.; hs = [.20, .17, .15, .18, .13, .16]; z0 = -.20; g = np.random.default_rng(seed); wd = lambda z: .20 + .34 * np.clip(z / .8, 0, 1); inb = lambda x, z, e=0.: abs(x - 1.02) < wd(z) + e and z > -.02 - e
    st = courses(L, hs, .22, .46, 113, 0, z0); keep = [q for q in st if not inb((q[0] + q[1]) / 2, (q[2] + q[3]) / 2)]; wall_face(b, frame((0, 0, 0), (0, -1, 0)), keep, depth=.22, moss=.35, spacing=.045)         # same stones at both ends as ORRA-0113
    block(b, (L - .006, .26, .98), (L / 2, .075 + .13, z0 + .49), mat=GRIT, r=.004, step=.5, amp=0, seed=1, grime=.8); prism(b, rect(.003, .46, z0, .78), frame((0, .036, 0), (0, -1, 0)), .05, GRIT, 2, grime=.8); prism(b, rect(1.60, L - .003, z0, .78), frame((0, .036, 0), (0, -1, 0)), .05, GRIT, 2, grime=.8)
    bricks(b, (.30, .014, -.055), X, Z, 1.44, .845, key_seed(seed, "br"), keep=lambda a, c, u, v: inb(.30 + (a + c) / 2, -.055 + (u + v) / 2, .13), depth=.10, mat=BRICK)
    for a, c, _, _, sid in courses(L, [.09], .5, .8, 1131, 0, .79, True, 0.):
        if not .55 < (a + c) / 2 < 1.45: r = np.random.default_rng(sid); block(b, (c - a - r.uniform(.006, .012), .445, .09), ((a + c) / 2, .1775 + r.uniform(-.006, .006), .835 + r.uniform(-.004, .004)), np.eye(3), LIME, sid, r=.014, step=.055, amp=.005, chips=.012, moss=.4)
    ce = sorted([q for a, c, _, _, _ in courses(L, [.09], .5, .8, 1131, 0, .79, True, 0.) for q in (a, c) if not .55 < (a + c) / 2 < 1.45]); lo, hi = max(q for q in ce if q < 1.), min(q for q in ce if q > 1.); n = int(round((hi - lo) / .0745)); w = (hi - lo) / n
    [block(b, (w - .009, .212, .108), (lo + (i + .5) * w, .070 + .221 * j, .828 + g.uniform(-.004, .004)), rot("z", g.uniform(-.015, .015)), BRICK, key_seed(seed, "cp", i, j), r=.007, step=.05, amp=.003, chips=.013, grime=.6, moss=.2 * g.random()) for i in range(n) for j in range(2)]
    for z, y in ((.30, 0), (.56, 0)): [beam(b, (1.02 + s * (wd(z) + e0), -.009, z), (1.02 + s * (wd(z) + e1), -.009, z), .008, .030, core.IRON, key_seed(seed, "a", s, z, e0), **IK) for s in (-1, 1) for e0, e1 in ((-.16, .20),)]; [bolt(b, (1.02 + s * (wd(z) + e), -.013, z), (0, -1, 0), .010, 3) for s in (-1, 1) for e in (-.13, .17)]         # flat iron ties across both joints
    b.paint(lambda V, C: C + np.stack([np.clip(.55 - V[:, 2] * 1.1, 0, .6), np.clip(.35 - V[:, 2], 0, .4), 0 * V[:, 0], 0 * V[:, 0]], 1)); ferns(b, [(.44, -.02, .52)], seed, 6, .15)
    return res(b, [box_hull(0, L, -.03, .40, -.2, .88)], clips=tile_clips(0, L, cap=True), module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run (x = 0), front face line y = 0, z = 0 at the lower grade; retained earth on +Y at z = 0.8", view=dict(WV, az=-115, fill=.84, ground_z=-.02), close=dict(at=(1.0, 0, .5), dist=1.7, az=-105, pitch=10),
        notes="Same section and the same end stones as ORRA-0113_LowRetainingWall_A or B, so it can replace one piece of a run. The middle fell out and was closed with bricks, tied to the old stones by four flat irons; the coping there is bricks on edge. One-sided: the +Y side is plain core meant to be buried.")

def _bulge(V): return .075 * np.exp(-((V[:, 0] - 1.85) / .62) ** 2 - ((V[:, 2] - 1.95) / .55) ** 2) * (V[:, 1] > .5)
@lean(.6)
def tied_wall(seed):
    b = PBuf(); L, Y1, Z1, Z2 = 4., .90, .95, 3.10; g = np.random.default_rng(seed); c = PBuf()
    h1 = fit([.27, .23, .25, .21, .26], Z1 + .30 - .02); mface(c, "-y", 0., 0, L, h1, .30, .62, 5711, -.30, True, depth=.22, moss=.45, wet=.25); prism(c, rect(.002, L - .002, .10, Y1 + .12), ((0, 0, Z1 - .12), np.eye(3)), 1.05, core.EARTH, 3, grime=.8, wet=.2); prism(c, rect(.002, L - .002, .08, .34), ((0, 0, Z1 - .03), np.eye(3)), 1.2, GRIT, 3, grime=.9)
    for k, (u, v) in enumerate(((0, .82), (.82, 1.50), (3.12, 4.))): block(c, (v - u - .009, .42, .11), ((u + v) / 2, .16, Z1 + .035), mat=LIME, seed=key_seed(5712, k), r=.018, step=.07, amp=.005, chips=.016, moss=.5, wet=.1)
    beam(c, (1.51, .15, Z1 + .02), (3.11, .15, Z1 + .02), .34, .14, TIMBER, key_seed(seed, "bm"), r=.012, step=(.14, .06, .05), amp=.004, chips=.012, grime=.7, moss=.25); [dog(c, (q, .10, Z1 + .092), (q + .20, .10, Z1 + .092), Z, 3) for q in (1.40, 3.01)]       # a squared beam where the coping is lost
    zf = lambda X_, Y_: Z1 - .05 + .05 * pnoise_xy(X_, Y_, 4., 7, 5713, 3, 4.) + .04 * sstep(.55, .95, Y_); field(c, 0, L, .30, Y1 + .04, .09, zf, core.EARTH, lambda X_, Y_, Z_: np.stack([.3 + 0 * X_, .75 * np.clip(.55 + pnoise_xy(X_, Y_, 4., 9, 5714, 2, 4.), 0, 1), .3 + 0 * X_, .5 + 0 * X_], -1), skirt=.06)
    h2 = fit([.26, .23, .27, .22, .25, .24, .21, .26, .23, .22], Z2 - Z1 + .15); st = courses(L, h2, .28, .60, 5715, 0, Z1 - .15, True, 0.); new = lambda q: 2.55 < (q[0] + q[1]) / 2 < 3.55 and Z1 - .2 < (q[2] + q[3]) / 2 < 1.95 + .25 * ((q[0] + q[1]) / 2 - 3.)
    mface(c, "-y", Y1, 0, L, h2, .28, .60, 0, Z1, st=[q for q in st if not new(q)], depth=.22, moss=.32, wet=.12); mface(c, "-y", Y1 - .006, 0, L, h2, .28, .60, 0, Z1, st=[q for q in st if new(q)], depth=.22, mat=SAND, moss=.06, wet=.05, chips=.006)
    prism(c, rect(.002, L - .002, Y1 + .10, Y1 + .46), ((0, 0, Z2 - .02), np.eye(3)), Z2 - Z1 + .3, GRIT, 3, grime=.9); coping(c, L, Y1 - .06, Y1 + .48, Z2, .12, 5716, 0, .55, .9, moss=.4); b.merge(c.deform(lambda V: np.c_[V[:, 0], V[:, 1] - _bulge(V), V[:, 2]]))
    for k, (x, z, R) in enumerate(((.62, 1.75, .19), (1.85, 1.62, .17), (3.05, 2.42, .19), (1.30, 2.48, .17))): y = Y1 - float(_bulge(A([[x, Y1, z]]))[0]) - .014; pattress(b, (x, y, z), (0, -1, 0), R, key_seed(seed, "p", k))
    yb = lambda x, z: Y1 - float(_bulge(A([[x, Y1, z]]))[0]) - .026
    for x in (1.60, 2.10): P = [(x, yb(x, z), z) for z in np.linspace(1.22, 2.72, 9)]; sweep(b, P, X, Y, .075, .014, core.IRON, key_seed(seed, "fl", x), 12, 9., .6)          # two upright flats and a cross bar over the bulge
    P = [(x, yb(x, 2.05) - .016, 2.05) for x in np.linspace(1.15, 2.55, 9)]; sweep(b, P, Z, Y, .090, .014, core.IRON, key_seed(seed, "cr"), 12, 9., .6); [bolt(b, (x, yb(x, 2.05) - .024, 2.05), (0, -1, 0), .016, 3) for x in (1.22, 1.60, 2.10, 2.48)]; [bolt(b, (x, yb(x, z) - .008, z), (0, -1, 0), .014, 3) for x in (1.60, 2.10) for z in (1.28, 2.66)]
    for k in range(9): x = .3 + k * .42 + g.uniform(-.1, .1); y = g.uniform(.46, .72); z = float(np.ravel(zf(A([x]), A([y])))[0]); (at(b, (x, y, z), fern, key_seed(seed, "f", k), 8, .26) if k % 3 == 0 else at(b, (x, y, z), tuft, key_seed(seed, "t", k), 20, .09, .34, "grass_coast", .006, .5))
    creeper(b, [(3.45, .84, Z2 + .10), (3.48, .80, Z2 - .1), (3.42, .84, Z2 - .55), (3.50, .85, Z2 - 1.0)], key_seed(seed, "cr"), 22); wetzone(b, .45, -.2, .4, .35, .25); streak(b, [(1.85, Y1, 1.55, .6, .10)], .3, .3)
    b.paint(lambda V, C: C + np.stack([0 * V[:, 0], 0 * V[:, 0], .35 * (V[:, 1] > .7) * (V[:, 1] < 1.) * sum(np.exp(-((V[:, 0] - x) / .10) ** 2) * sstep(z - .02, z - .12, V[:, 2]) * sstep(z - .8, z - .25, V[:, 2]) for x, z in ((.62, 1.6), (1.85, 1.47), (3.05, 2.25), (1.30, 2.32))), 0 * V[:, 0]], 1))
    return res(b, [box_hull(0, L, -.04, .37, -.3, Z1 + .09), box_hull(0, L, .37, Y1, -.3, Z1 - .02), box_hull(0, L, Y1 - .06, Y1 + .48, -.3, Z2 + .12)], clips=tile_clips(0, L, cap=True), module=(4, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run, lower face on y = 0, z = 0 lower grade; retained earth beyond y = 1.4", view=dict(WV, az=-118, eye=2.0, fill=.88, ground_z=-.02), close=dict(at=(1.8, .9, 2.0), dist=2.8, az=-112, pitch=4),
        notes="Terrace wall 3.22 m high in two steps whose upper part bulges by 7.5 cm: four round iron wall plates on tie rods, two upright flat irons and a cross bar keep it in place. One area is rebuilt in new brown stone and a squared beam stands in for lost coping stones. Repeats every 4 m; alternate it with ORRA-0114 only with a pier between them, the profiles differ. ORRA-2614_TerraceWall_RakingShore can stand in front of any plain wall 2.6 m high or more.")
@lean(.85)
def raking_shore(seed):
    b = PBuf(); beam(b, (0, -.040, .30), (0, -.040, 2.62), .26, .075, TIMBER, key_seed(seed, "wp"), up=(0, -1, 0), **TM); beam(b, (0, -2.02, .055), (0, -1.05, .055), .30, .11, TIMBER, key_seed(seed, "sp"), **{**TM, "moss": .2}); block(b, (.52, 1.15, .10), (0, -1.55, -.045), mat=LIME, seed=key_seed(seed, "pad"), r=.02, step=.08, amp=.006, chips=.018, moss=.4)
    for k, (y0, z1) in enumerate(((-1.80, 2.28), (-1.46, 1.42))): p, q = A([0, y0, .16]), A([0, -.085, z1]); beam(b, p, q, .15, .15, TIMBER, key_seed(seed, "r", k), up=X, **TM); block(b, (.12, .10, .16), (0, -.120, z1 + .125), mat=TIMBER, seed=key_seed(seed, "n", k), r=.006, step=.08, amp=.002, grime=.6); block(b, (.13, .085, .20), (0, -.115, z1 + .265), mat=TIMBER, seed=key_seed(seed, "c", k), r=.006, step=.08, amp=.002, grime=.6); d = unit(q - p); [prism(b, ccw([(0, 0), (.24, 0), (.24, .05), (0, .012)]), (A([s * .055 + .035, y0 - .20, .111]), np.stack([Y, Z, X], 1)), .07, PINE, key_seed(seed, "w", k, s), grime=.5) for s in (-1, 1)]; [dog(b, p + d * .22 + X * s * .076, A([s * .076, y0 + .20, .10]), X * s, key_seed(seed, "d", k, s)) for s in (-1, 1)]
    for s in (-1, 1): beam(b, (s * .092, -1.22, .52), (s * .092, -.10, .86), .028, .13, TIMBER, key_seed(seed, "b", s), up=Z, **TM); beam(b, (s * .092, -1.30, .98), (s * .092, -.10, 1.72), .028, .13, PINE if s > 0 else TIMBER, key_seed(seed, "b2", s), up=Z, **TM); [bolt(b, (s * .107, y, z), X * s, .013, 3) for y, z in ((-1.16, .54), (-.16, .845), (-1.22, 1.03), (-.16, 1.685))]
    for x in (-.17, .17): bar(b, (x, -2.08, -.30), (x * 1.02, -2.06, .26), .032, key_seed(seed, "pg", x), TIMBER, 9, .003, .12)
    weather(b, .15, .2, .1, seed); wetzone(b, .35, -.05, .25, .2, .2)
    return res(b, [[(x, y, z) for x in (-.11, .11) for y, z in ((-2.0, .0), (-1.7, .30), (-.08, 2.7), (0, 2.7), (0, .3), (-1.05, 0))]], module=None, connections=[("wall", (0, 0, 1.4), (0, 1, 0)), ("ground", (0, -1.55, 0), (0, 0, -1))], pivot="foot of the wall face behind it: y = 0 wall face, z = 0 ground", view=dict(WV, az=-112, eye=1.6, fill=.84, ground_z=0.), close=dict(at=(0, -1.5, .3), dist=1.6, az=-160, pitch=16), notes="Raking timber shore for a leaning wall: wall board 2.3 m high, two struts, cross boards, sole beam with wedges on a stone pad. For any plain wall face of 2.6 m or more; set several 2 to 3 m apart.")

@lean(.9)
def odd_boards(seed):
    b = PBuf(); L = 2.; g = np.random.default_rng(seed); ws = split_len(L, .10, .21, np.random.default_rng(key_seed(seed, "ws"))); x = 0.; M = {2: PINE, 3: PINE, 7: HULLG, 10: PINE}
    for k, w in enumerate(ws):
        y0, y1 = -1. + g.uniform(-.03, .03), 1. + g.uniform(-.03, .02); dz = g.uniform(-.003, .002)
        if k == 5:                                                                                    # broken board: two ends left, a patch of thin iron plate over the hole
            for a, c in ((y0, -.10), (.16, y1)): block(b, (c - a, w - .012, .042), (x + w / 2, (a + c) / 2, -.021 + dz), rot("z", math.pi / 2), TIMBER, key_seed(seed, k, a), r=.006, step=(.07, .04, .04), amp=.002, chips=.014, bow=.004, grime=.6, moss=.1)
        else: block(b, (y1 - y0, w - g.uniform(.008, .016), .042), (x + w / 2, (y0 + y1) / 2, -.021 + dz), rot("z", math.pi / 2) @ rot("x", g.uniform(-.008, .008)), M.get(k, TIMBER), key_seed(seed, k), r=.006, step=(.09, .04, .04), amp=.0018, chips=.006, bow=.005, grime=.5, moss=.03 if k in M else .16 if g.random() < .4 else .05)
        nails(b, [(x + w / 2 + e, y, dz) for y in (-.72, 0, .72) for e in (-.032, .032)], Z, .006, key_seed(seed, "n", k)); x += w
    xb = sum(ws[:5]) + ws[5] / 2; w5 = ws[5]; block(b, (w5 + .10, .50, .005), (xb, .03, .0035), mat=GIRON, seed=5, r=.0015, step=.09, amp=.0008, grime=.7); [bolt(b, (xb + s * (w5 / 2 + .025), y, .006), Z, .007, 3) for s in (-1, 1) for y in (-.18, -.02, .12, .24)]
    xa = sum(ws[:8]); beam(b, (xa - .16, -.92, .011), (xa + .20, -.42, .011), .15, .020, TIMBER, key_seed(seed, "pt"), r=.004, step=(.10, .04, .04), amp=.0015, chips=.005, grime=.6); nails(b, [(xa - .16 + .36 * t + o * .81 * .05, -.92 + .50 * t - o * .58 * .05, .021) for t in (.10, .9) for o in (-1, 1)], Z, .006, 5)
    for y in (-.72, 0, .72): block(b, (L, .09, .17), (L / 2, y, -.042 - .087), mat=TIMBER, seed=key_seed(seed, "j", y), r=.006, step=(.14, .05, .05), amp=.002, grime=.8)
    block(b, (1.30, .07, .16), (.98, -.72 - .083, -.130), mat=PINE, seed=key_seed(seed, "si"), r=.006, step=(.14, .05, .05), amp=.002, grime=.7); [bolt(b, (q, -.72 - .118, z), (0, -1, 0), .015, 3) for q in (.42, .80, 1.18, 1.54) for z in (-.09, -.17)]        # new timber bolted to a tired joist
    beam(b, (1., -1.05, -.30), (1., 1.05, -.30), .16, .17, TIMBER, key_seed(seed, "cap"), grime=.8, chips=.01); ZB = -2.6
    bar(b, (1., .80, ZB), (1.01, .80, -.385), .115, key_seed(seed, "pa"), TIMBER, 14, .010, .10, moss=.1); bar(b, (1.03, -.80, ZB), (1.02, -.80, -1.32), .118, key_seed(seed, "pb"), TIMBER, 14, .008, .02, moss=.1); bar(b, (.985, -.80, -1.40), (1.0, -.80, -.385), .098, key_seed(seed, "pc"), PINE, 13, .004, .04)       # one pile renewed above the tide line
    for q, xx in ((-.95, .895), (-1.17, .895)): [beam(b, (1. + s * .125, -.80 + e * .10, -.80), (1. + s * .125, -.80 + e * .10, -1.86), .075, .035, TIMBER, key_seed(seed, "fp", s, e), up=X * s, **TM) for s in (-1, 1) for e in ((-.5, .5) if q == -.95 else ())]
    for z in (-.92, -1.20, -1.52, -1.76): lathe(b, [(.1615, -.020), (.1695, -.020), (.1695, .020), (.1615, .020)], (1., -.80, z), Z, 20, core.IRON, key_seed(seed, "bd", z), grime=.8, rfn=lambda t, q: q * (1 - .06 * np.cos(4 * t)))
    beam(b, (1., -.72, -1.62), (1., .72, -.62), .06, .14, TIMBER, key_seed(seed, "br"), up=X, **TM)
    beam(b, (.02, .952, .125), (1.98, .952, .125), .09, .09, seed=key_seed(seed, "kick"), chips=.008, bow=.004); [beam(b, (q, .952, 0), (q, .952, .08), .09, .09, seed=key_seed(seed, "kb", q), up=X) for q in (.35, 1.65)]
    beam(b, (.02, -.952, .125), (.98, -.952, .125), .09, .09, seed=key_seed(seed, "kc"), chips=.012, bow=.004); beam(b, (.80, -.952, .050), (1.98, -.952, .050), .09, .058, PINE, key_seed(seed, "kd"), **TM); [beam(b, (q, -.952, 0), (q, -.952, .08), .09, .09, seed=key_seed(seed, "ke", q), up=X) for q in (.30,)]; dog(b, (.70, -.985, .172), (.94, -.985, .172), Z, 3)
    b.paint(lambda V, C: C + np.stack([sstep(-.9, -1.6, V[:, 2]) * .9, sstep(-1.0, -1.4, V[:, 2]) * sstep(-2.4, -1.7, V[:, 2]) * .6, 0 * V[:, 0], 0 * V[:, 0]], 1))
    return res(b, [box_hull(0, L, -1, 1, -.22, 0)] + [box_hull(0, L, y - .05, y + .05, 0, .17) for y in (-.952, .952)] + [box_hull(.80, 1.20, y - .18, y + .18, ZB, -.38) for y in (-.8, .8)], module=(2, 0, 0), tiles=("x",), connections=run_con(L), pivot="start of the run on the centre line, z = 0 at the deck surface; piles reach 2.6 m below", view=dict(WV, az=-140, eye=2.4, fill=.84, ground_z=-1.9), close=dict(at=(.95, -.35, 0), dist=1.7, az=-150, pitch=26),
        notes="Joins ORRA-0115, 1615, 2115 and other pieces with the same deck: joists butt at x = 0 and x = 2. Boards of all widths, four of them new or taken from a painted hull, one broken board under a thin iron plate, a short board nailed over a gap, one joist doubled with bolts, half a kick rail renewed. One pile was cut and renewed above the tide line, held by four wooden splints and iron bands. Highest lip on the deck 20 mm.")
@lean(.85)
def board_stack(seed):
    b = PBuf(); g = np.random.default_rng(seed); z = .08; [beam(b, (x, -.34, .04), (x, .34, .04), .08, .08, TIMBER, key_seed(seed, "b", x), **TM) for x in (-.72, .70)]
    for lay in range(4):
        ws = split_len(.60 - .06 * lay, .11, .19, np.random.default_rng(key_seed(seed, "w", lay))); y = -sum(ws) / 2
        for k, w in enumerate(ws): ln = 2. + g.uniform(-.15, .12); x = g.uniform(-.06, .06); beam(b, (x - ln / 2, y + w / 2, z + .020), (x + ln / 2, y + w / 2, z + .020), w - .008, .040, PINE if (lay + k) % 3 else TIMBER, key_seed(seed, lay, k), r=.005, step=(.2, .06, .05), amp=.0016, chips=.006, bow=.004, grime=.45); y += w
        z += .042
        if lay < 3: [beam(b, (x, -.30, z + .010), (x, .30, z + .010), .035, .020, TIMBER, key_seed(seed, "sp", lay, x), **TM) for x in (-.66, .64)]; z += .021
    beam(b, (-.95, .10, z + .019), (.92, -.14, z + .019), .15, .042, HULLG, key_seed(seed, "top"), r=.005, step=(.2, .06, .05), amp=.0018, chips=.008, grime=.6); beam(b, (-.85, -.52, .021), (.98, -.44, .021), .16, .042, TIMBER, key_seed(seed, "gr"), r=.005, step=(.2, .06, .05), amp=.0018, chips=.012, grime=.6, moss=.2)
    return res(b, [box_hull(-1.08, 1.08, -.34, .34, 0, z + .05), box_hull(-.88, 1.0, -.60, -.36, 0, .05)], module=None, connections=[("ground", (0, 0, 0), (0, 0, -1))], pivot="centre of the stack on the ground", view=dict(WV, az=-135, eye=1.4, fill=.84, ground_z=0.), close=dict(at=(-.6, -.1, .22), dist=1.5, az=-150, pitch=22), notes="New and used deck boards 2 m long, stacked with spacers on two bearers.")

# ------------------------------------------------------------------ 2616 to 2620
def girder(b, p, q, h, w, seed, mat=GIRON, t=.012, ribs=6):
    """Riveted plate girder: web, two flanges, angle irons, stiffeners; p-q = middle of the top face."""
    p, q = A(p, float), A(q, float); d = unit(q - p); s = unit(np.cross(Z, d)); u = np.cross(d, s); L = np.linalg.norm(q - p); beam(b, p - u * h / 2, q - u * h / 2, t, h - .02, mat, seed, up=u, **KG)
    for z in (-.006, -h + .006): beam(b, p + u * z, q + u * z, w, .012, mat, key_seed(seed, z), up=u, **KG)
    for z, o in ((-.012, -1), (-h + .012, 1)): [lbar(b, (p if e == o else q) + u * z + s * e * (t / 2 + .0005), (q if e == o else p) + u * z + s * e * (t / 2 + .0005), .055, .007, u * o, key_seed(seed, "l", z, e), mat) for e in (-1, 1)]
    for x in np.linspace(.04, L - .04, ribs): [beam(b, p + d * x + s * e * (w / 4 + .004) - u * .020, p + d * x + s * e * (w / 4 + .004) - u * (h - .020), .010, w / 2 - .016, mat, key_seed(seed, "s", x, e), up=s, **KG) for e in (-1, 1)]
    xs = np.arange(.10, L - .05, .15); [lathe(b, [(0, 0), (.011, 0), (.008, .006), (0, .008)], p + d * x + s * e * (t / 2 + .0075) + u * z, s * e, 6, mat, 3, closed=False) for x in xs for e in (-1, 1) for z in (-.040, -h + .040)]
    return b
@lean(.56)
def iron_middle(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, hw, Zb, cx, R, ring = 6., 1.30, -2.0, 3., 2.55, .28; cz = -.42 - R; hf = 2.10; sp = cz + math.sqrt(R * R - hf * hf); r_ = lambda z, s: .10 * math.sin(7 * z + 2 * s) + .06 * math.sin(17 * z + s)
    brk = lambda z, s, e: 1.62 + .16 * np.clip((z + 1.5) / 1.5, 0, 1) + r_(z, s + e)                                             # how far the old masonry still reaches from its own end
    top = .0; hs = fit([.27, .25, .24, .26, .23, .25, .24, .26], top - .14 - Zb)
    def cl(s):
        def f(p):
            x, z = poly_centroid(p); xx = min(x, L - x)
            if xx > brk(z, s, x > 3): return None
            if z < sp + .04: return clip_poly(p, (1, 0), cx - hf) if x < cx else clip_poly(p, (-1, 0), -(cx + hf))
            return tangent_clip(cx, cz, R + ring * .5)(p) if math.hypot(x - cx, z - cz) > R * .9 else None
        return f
    for s in (-1, 1):
        o = "-y" if s < 0 else "+y"; fr = frame((0, s * hw, 0), (0, s, 0)); us = -1 if s > 0 else 1; mface(b, o, s * hw, 0, L, hs, .34, .66, key_seed(seed, "f", s), Zb, clip=cl(s), depth=.26, moss=.35, wet=.12, spacing=.075)
        for e, (a0, a1) in enumerate(((math.acos(-hf / R), math.radians(121.5)), (math.radians(58.5), math.acos(hf / R)))):
            a, c = (a0, a1) if us > 0 else (math.pi - a0, math.pi - a1); arch_ring(b, fr, us * cx, cz, R, R + ring, *sorted((a, c)), 3, .40, key_seed(seed, "r", s, e), proud=.03, moss=.3)
        for e in (0, 1):                                                                             # string course, parapet and coping on both stumps
            sg = 1 if e == 0 else -1; k = PBuf(); lim = 1.50 + .10 * s * sg; stonerow(k, (0, s * (hw + .02), .02), (lim, s * (hw + .02), .02), .42, .16, key_seed(seed, "b", s, e), .45, .75, moss=.35)
            wp = fit([.24, .22, .20], .66); [wall_face(k, frame((0, s * q, 0), (0, n, 0)), [(min(u * m_, v * m_), max(u * m_, v * m_), z0, z1, i) for u, v, z0, z1, i in courses(lim, wp, .3, .56, key_seed(seed, "p", s, e, q), 0, .02, False)], depth=.14, moss=.3, rr=.018, dome=.012, spacing=.07, clip=lambda p, m_=m_: None if m_ * poly_centroid(p)[0] > lim - .10 - .45 * poly_centroid(p)[1] * (s * sg > 0) + .06 else p) for q, n in ((hw, s), (hw - .30, -s)) for m_ in (1 if n < 0 else -1,)]
            prism(k, ccw([(0.02, 0), (lim - .06, 0), (lim - .12 - .66 * .45 * (s * sg > 0), .66), (.02, .66)]), frame((0, s * (hw - .15) - .11, 0), (0, -1, 0)), .22, GRIT, 3, grime=.9); mface(k, "-x", .0, *sorted((s * hw, s * (hw - .30))), wp, .2, .4, key_seed(seed, "pe", s, e), .02, depth=.08, moss=.35)
            stonerow(k, (0, s * (hw - .15), .78), (lim - (.50 if s * sg > 0 else .10), s * (hw - .15), .78), .42, .12, key_seed(seed, "c", s, e), .45, .7, moss=.42)
            if e: k.xform(np.diag([-1., -1., 1.]), (L, 0, 0))
            b.merge(k)
    for e in (0, 1):                                                                                 # broken ends: rough core stones, hidden fill, end walls, old arch lining
        m = (lambda x: x) if e == 0 else (lambda x: L - x)
        for z0, z1 in pairs(np.linspace(Zb, -.14, 9)):
            zc = (z0 + z1) / 2; lo = cx - hf - .035 if zc < sp else cx - math.sqrt(max(0., (R + .12) ** 2 - (zc - cz) ** 2)); hi = min(float(brk(zc, 0, e)) - .10, lo); q0, q1 = sorted((m(.06), m(max(.2, min(hi, 1.60))))); prism(b, rect(q0, q1, -hw + .08, hw - .08), ((0, 0, z1), np.eye(3)), z1 - z0, GRIT, 3, grime=.9)
        for i in range(46):
            y = g.uniform(-hw + .14, hw - .14); z = g.uniform(-1.05, -.20); x = min(float(brk(z, 0, e)) - .06, cx - math.sqrt(max(0., (R + .16) ** 2 - (z - cz) ** 2)) if z > sp else .9); s = g.uniform(.09, .17); block(b, (s * 2, s * 1.7, s * 1.25), (m(x - g.uniform(0, .10)), y, z), rot("z", g.uniform(-.5, .5)) @ rot("x", g.uniform(-.25, .25)), LIME if g.random() < .85 else GREY, key_seed(seed, "co", e, i), r=.03, step=.11, amp=.012, chips=.025, moss=.4, grime=.65)
        x = m(cx - hf); mface(b, "+x" if e == 0 else "-x", x, -hw + .02, hw - .02, fit([.27, .26], sp - Zb), .4, .7, key_seed(seed, "ab", e), Zb, depth=.22, moss=.5, wet=.4); mface(b, "-x" if e == 0 else "+x", m(0.), -hw + .02, hw - .02, hs, .4, .75, key_seed(seed, "en", e), Zb, depth=.08, moss=.35)
        a0, a1 = sorted((math.acos(-hf / R), math.radians(121.5))) if e == 0 else sorted((math.acos(hf / R), math.radians(58.5))); lining(b, cx, cz, R, a0, a1, -hw + .40, hw - .40, key_seed(seed, "so", e), w=.40, depth=.16, front=(-hw - .021, hw + .021, .28, (.012, -.022) if e == 0 else (-.022, .012)))
        F = rows_(1.50 + .04 * e, -hw + .30, hw - .30, (.5, .6, .5), .42, .75, key_seed(seed, "fl", e), False, .0 if e == 0 else L - 1.54); flags(b, F, thick=.14, moss=.3, wet=.12); bed_box(b, *sorted((m(.02), m(1.44))), -hw + .28, hw - .28, -.12, .10, seed=3)
        [block(b, (.46, .52, .20), (m(1.30), s * .74, -.555), mat=GREY, seed=key_seed(seed, "ps", e, s), r=.015, step=.09, amp=.004, chips=.012, moss=.2) for s in (-1, 1)]
    for s in (-1, 1): girder(b, (1.10, s * .74, -.095), (4.90, s * .74, -.095), .36, .17, key_seed(seed, "g", s), ribs=8)
    for x in np.linspace(1.72, 4.28, 5): lbar(b, (x, -.73, -.20), (x, .73, -.20), .07, .008, Z, key_seed(seed, "cr", x), GIRON)
    [rod(b, (x0, -s * .72, -.40), (x0 + .64, s * .72, -.40), .010, GIRON, 3, 8) for x0 in (1.72, 2.36, 3.0, 3.64) for s in (-1, 1)]; n = 20; x0, x1 = 1.52, 4.48; p = (x1 - x0) / n
    for k in range(n): x = x0 + p * (k + .5); ln = 1.09 + g.uniform(-.015, .015); plank(b, (x, -ln, -.0475), (x, ln, -.0475), p - .010, .090, key_seed(seed, "pl", k), PINE if k in (4, 11) else TIMBER, wet=.08, moss=.08); [bolt(b, (x, s * .74 + .04 * (k % 2), -.003), Z, .009, 3) for s in (-1, 1)]
    for s in (-1, 1):
        P = [(x, s * 1.045, -.002) for x in (1.62, 2.31, 3.0, 3.69, 4.38)]; irail(b, P, key_seed(seed, "ra", s), (1.0, .52), .020, ext=.16); [beam(b, (x, s * 1.045, .62), (x, s * 1.045, -.10), .012, .05, GIRON, 3, up=Y, **KG) for x, _, _ in P]
    weather(b, .12, .25, .2, seed); wetzone(b, -1.0, -1.9, .4, .45, .3); ferns(b, [(1.69, -.888, -.525), (4.30, .6, -.5), (1.66, 1.05, -.35)], seed, 7, .24); tufts(b, [(1.70, y, -.30) for y in (-.35, .30)] + [(4.34, y, -.32) for y in (-.6, .15)], seed, (.12, .3))
    m = lambda x, e: x if e == 0 else L - x; hu = [box_hull(0, L, -1.02, 1.02, -.14, 0)] + [box_hull(*sorted((m(0, e), m(1.62, e))), -hw, hw, -.62, -.02) for e in (0, 1)] + [box_hull(*sorted((m(0, e), m(.9, e))), -hw, hw, Zb, -.6) for e in (0, 1)] + [box_hull(*sorted((m(0, e), m(1.02, e))), *sorted((s * 1.0, s * 1.35)), 0, .78) for e in (0, 1) for s in (-1, 1)] + [box_hull(1.0, 5.0, *sorted((s * 1.02, s * 1.07)), 0, 1.02) for s in (-1, 1)] + [box_hull(1.10, 4.90, *sorted((s * .65, s * .83)), -.46, -.1) for s in (-1, 1)]
    return res(b, hu, module=(6, 0, 0), connections=run_con(L, 0., ("water", (3, -hw, Zb), (0, -1, 0))), pivot="start of the span on the centre line, z = 0 path level at both ends; foot of the walls at z = -2.0", view=dict(WV, az=-116, eye=1.9, fill=.88, ground_z=-1.95), close=dict(at=(1.9, -1.0, -.1), dist=2.6, az=-112, pitch=10),
        notes="Stone footbridge whose arch fell in: the two stumps carry a pair of riveted iron girders with cross irons, tie rods and a plank deck; iron rail with ball joints between the old parapets. 6 m long and level, clear width 2.0 m, headroom under the girders 1.5 m above the foot of the walls. Same joints as ORRA-0116 (path level at both ends), so it can replace that bridge.")

@lean(.8)
def propped_span(seed):
    b = PBuf(); g = np.random.default_rng(seed); L, hw, yr, sag, n = 8., .62, .74, .17, 40; q = lambda x: (np.asarray(x, float) % 4.) / 4.; zd = lambda x: -4 * sag * q(x) * (1 - q(x)); hr = lambda x: zd(x) * .6 + 1.02 + .10 * (2 * q(x) - 1) ** 4; p = L / n; ch = (13, 29)
    for k in range(n):
        x = p * (k + .5); z = float(zd(x)); a = math.atan(float(zd(x + .01) - zd(x - .01)) / .02); mt = PINE if k in (6, 7, 24, 33) else HULLG if k == 15 else TIMBER; ln = hw + g.uniform(-.02, .02); plank(b, (x, -ln, z - .020), (x, ln, z - .020), p - g.uniform(.014, .030), .040, key_seed(seed, "p", k), mt, up=(-math.sin(a), 0, math.cos(a)), wet=.08, moss=.03 if mt != TIMBER else .10)
        [wrap(b, (x, y, z - .040), Y, .034, .005, 2, .012, key_seed(seed, "w", k, y), core.ROPE) for y in (-.44, .44)] if k % 2 else None
    xs = np.linspace(-.05, L + .05, 65); xx = np.r_[xs[xs < 4 - 1e-6], 4., xs[xs > 4 + 1e-6]]
    for y in (-.44, 0., .44): tube(b, np.stack([xx, 0 * xx + y, zd(np.clip(xx, 0, L - 1e-6)) - .060], 1), .019, core.ROPE, 9, key_seed(seed, "c", y), caps=False)
    for s in (-1, 1):
        tube(b, np.stack([xx, 0 * xx + s * yr, hr(np.clip(xx, 0, L - 1e-6))], 1), .022, core.ROPE, 10, key_seed(seed, "h", s), caps=False); tube(b, np.stack([xx, 0 * xx + s * (yr - .02), hr(np.clip(xx, 0, L - 1e-6)) * .52 + zd(np.clip(xx, 0, L - 1e-6)) * .48], 1), .010, core.ROPE, 7, key_seed(seed, "m", s), caps=False)
        for k in range(0, n, 2):
            x = p * (k + 1); z = float(zd(x)); zt = float(hr(x))
            if abs(x - 4) < .3 or x > L - .1: continue
            if (k == ch[0] - 1 and s < 0) or (k == ch[1] - 1 and s > 0): chain(b, np.stack([np.full(24, x), np.linspace(s * .60, s * yr, 24), np.linspace(z - .02, zt - .02, 24)], 1), .0065, key_seed(seed, "ch", k)); loop(b, (x, s * yr, zt - .004), .030, .007, X, core.IRON, 3, 18, 6); continue             # lost hangers replaced by chain
            tube(b, [(x, s * .44, z - .056), (x, s * .60, z - .050), (x, s * .66, z + .06), (x, s * (yr - .02), (z + zt) / 2), (x, s * yr, zt)], .008, core.ROPE, 6, key_seed(seed, "ha", s, k)); wrap(b, (x, s * yr, zt), X, .025, .005, 3, .011, key_seed(seed, "wr", s, k), core.ROPE)
        for x in (2.35 if s < 0 else 5.70,): z = float(hr(x)); wrap(b, (x, s * yr, z), unit(A([1, 0, float(hr(x + .02) - hr(x - .02)) / .04])), .027, .0065, 14, .0135, key_seed(seed, "sp", s), core.ROPE)              # spliced hand rope
    H = 2.75; xc = 4.                                                                                  # trestle under the middle, added later
    beam(b, (xc, -1.08, -.175), (xc, 1.08, -.175), .17, .17, TIMBER, key_seed(seed, "cap"), **TM)
    for s in (-1, 1):
        beam(b, (xc, s * .82, -.20), (xc, s * 1.22, -H), .15, .15, TIMBER if s < 0 else PINE, key_seed(seed, "lg", s), up=X, **{**TM, "moss": .15}); beam(b, (xc + .115, s * .84, -.26), (xc + .115, s * .80, 1.08), .075, .075, TIMBER, key_seed(seed, "up", s), up=X, **TM); [bolt(b, (xc + .155, s * .84, z), X, .012, 3) for z in (-.13, -.21)]; wrap(b, (xc + .06, s * .775, float(hr(4.)) - .004), Y, .062, .008, 3, .018, 5, core.ROPE); block(b, (.50, .54, .24), (xc, s * 1.23, -H - .03), mat=LIME, seed=key_seed(seed, "pad", s), r=.03, step=.10, amp=.009, chips=.022, moss=.5, wet=.3)
        beam(b, (xc - .095 * s, -s * .90, -.42), (xc - .095 * s, s * 1.12, -2.05), .035, .13, TIMBER, key_seed(seed, "x", s), up=X, **TM)
    beam(b, (xc, -1.10, -2.18), (xc, 1.10, -2.18), .13, .13, TIMBER, key_seed(seed, "tie"), **{**TM, "moss": .25})
    for s in (-1, 1): [beam(b, (xc + e * .075, s * 1.0, -1.45), (xc + e * 1.05, s * 1.0, -H - .02), .10, .10, TIMBER, key_seed(seed, "rk", s, e), **{**TM, "moss": .2}) for e in (-1, 1)]; [block(b, (.34, .34, .16), (xc + e * 1.10, s * 1.0, -H - .03), mat=LIME, seed=key_seed(seed, "rp", s, e), r=.03, step=.09, amp=.009, chips=.02, moss=.5, wet=.3) for e in (-1, 1)]
    for x0, sg, k in ((-.16, -1, 0), (L + .16, 1, 1)):
        for s in (-1, 1):
            ht = float(hr(0.)); bar(b, (x0, s * .86, -.60), (x0 + sg * .02, s * .84, ht + .22), .10, key_seed(seed, "po", k, s), TIMBER, 14, .008, .08, moss=.15); wrap(b, (x0 + sg * .015, s * .845, ht), Z, .114, .020, 3, .042, key_seed(seed, "pw", k, s), core.ROPE); tube(b, [(0. if k == 0 else L, s * yr, ht), (x0, s * .80, ht + .01), (x0 + sg * .8, s * .95, ht * .42), (x0 + sg * 1.35, s * 1.04, -.06)], .020, core.ROPE, 9, key_seed(seed, "bk", k, s)); blob(b, (x0 + sg * 1.42, s * 1.05, -.03), (.28, .24, .22), LIME, key_seed(seed, "an", k, s), 4, amp=.11, facet=.30, moss=.5); loop(b, (x0 + sg * 1.27, s * 1.035, .02), .05, .010, Y, core.IRON, 3, 20, 7)
        beam(b, (x0, -.98, -.13), (x0, .98, -.13), .28, .20, TIMBER, key_seed(seed, "si", k), **{**TM, "moss": .25}); block(b, (.80, 2.25, .40), (x0 + sg * .18, 0, -.42), mat=LIME, seed=key_seed(seed, "pd", k), r=.05, step=.12, amp=.010, chips=.025, moss=.4, wet=.15); [plank(b, (x0 + sg * (.02 + j * .16), -.68, -.013), (x0 + sg * (.02 + j * .16), .68, -.013), .15, .034, key_seed(seed, "ap", k, j), PINE if j == 1 and k else TIMBER, wet=.1) for j in range(4)]; [beam(b, (x0 + sg * .15, y, -.128), (x0 + sg * .57, y, -.128), .10, .195, TIMBER, key_seed(seed, "bb", k, y), **TM) for y in (-.50, .50)]
    for z in (.12, .44, .74): lathe(b, [(.112, -.018), (.120, -.018), (.120, .018), (.112, .018)], (L + .178, -.850, z), Z, 20, core.IRON, 3, grime=.8)
    [beam(b, (L + .16 + .115 * math.cos(a), -.852 + .115 * math.sin(a), .04), (L + .165 + .115 * math.cos(a), -.850 + .115 * math.sin(a), .84), .050, .030, PINE, key_seed(seed, "sl", a), up=(math.cos(a), math.sin(a), 0), **TM) for a in (.2, 2.3, 4.4)]            # splinted post
    weather(b, .12, .2, .1, seed); wetzone(b, -1.8, -2.8, .3, .4, .2); e = np.linspace(0, L, 9); hu = [[(x, y, float(zd(min(x, L - 1e-6))) - o) for x in (u, v) for y in (-hw, hw) for o in (0, .09)] for u, v in pairs(np.unique(np.r_[e, .5, 3.5, 4.5, 7.5]))] + [[(x, s * y, o) for x in (u, v) for y in (.69, .78) for o in (-.15, 1.05)] for s in (-1, 1) for u, v in ((0, 4), (4, L))]
    hu += [[(xc + x, y, z) for x in (-.10, .16) for y, z in ((-1.05, -.10), (1.05, -.10), (-1.30, -H), (1.30, -H))]] + [box_hull(x0 - .13, x0 + .13, *sorted((s * .74, s * .97)), -.5, 1.3) for x0 in (-.16, L + .16) for s in (-1, 1)] + [box_hull(*sorted((x0 - sg * .16, x0 + sg * .58)), -1.12, 1.12, -.6, .004) for x0, sg in ((-.16, -1), (L + .16, 1))] + [box_hull(x0 + sg * 1.42 - .24, x0 + sg * 1.42 + .24, *sorted((s * .86, s * 1.25)), -.2, .17) for x0, sg in ((-.16, -1), (L + .16, 1)) for s in (-1, 1)]
    return res(b, hu, module=None, connections=[("start", (-.74, 0, 0), (-1, 0, 0)), ("end", (L + .74, 0, 0), (1, 0, 0)), ("foot of the trestle", (4, 0, -H), (0, 0, -1))], pivot="start of the deck on the centre line, z = 0 path level at both ends", view=dict(WV, az=-122, eye=2.0, fill=.92, ground_z=-2.7), close=dict(at=(4.0, -.5, .15), dist=2.6, az=-138, pitch=14),
        notes="Rope footbridge of 8 m that was propped in the middle when it sagged too far: a timber trestle 2.75 m high splits the sag into two of 0.17 m. New planks between old ones, two hangers replaced by chain, a spliced hand rope on each side, one end post in splints. Clear width 1.2 m, hand rope at 1.0 m. Static mesh, no sway. Path joints lie 0.74 m before and behind the span.")

@lean(.7)
def half_reroofed(seed, bay=False):
    b = PBuf(); g = np.random.default_rng(seed); D, Y1, ZP, rg, ev, ye = 2., 1.65, 3.0, 4.95, 3.22, 2.30; T = lambda *k: dict(seed=key_seed(seed, *k), chips=.010, grime=.6, r=.010, step=(.18, .08, .08), amp=.003); xf = 0. if bay else -.44                      # same frame as ORRA-0118
    n = 13; p = D / n
    for k in range(n): ln = 1.51 + g.uniform(-.01, .01); plank(b, (p * (k + .5), -ln, -.03 + g.uniform(-.003, .003)), (p * (k + .5), ln, -.03), p - .012, .06, key_seed(seed, "d", k), PINE if (k in (3, 4, 9)) != bay and k % 7 != 2 else TIMBER, wet=.06, moss=.05)
    for y in (-1.2, 0, 1.2): beam(b, (.0005, y, -.18), (D - .0005, y, -.18), .16, .24, TIMBER, **T("st", y))
    posts = (.24, 1.76)
    for s in (-1, 1):
        for x in posts:
            new = (s < 0 and x < 1) != bay; block(b, (.462, .52, .55), (x, s * Y1, .115), mat=GREY if new else LIME, seed=key_seed(seed, "pl", x, s), r=.022, step=.08, amp=.006, chips=.02, moss=.1 if new else .45, grime=.6)
            if new:                                                                                   # rotten foot cut off: new lower half, scarf joint, bolted straps
                beam(b, (x, s * Y1, .39), (x, s * Y1, 1.40), .25, .25, PINE, **T("pn", x, s)); beam(b, (x - .063, s * Y1, 1.40), (x - .063, s * Y1, 1.95), .124, .25, PINE, up=Y, **T("pm", x, s)); beam(b, (x + .064, s * Y1, 1.402), (x + .064, s * Y1, 1.95), .124, .25, TIMBER, up=Y, **T("po", x, s)); beam(b, (x, s * Y1, 1.952), (x, s * Y1, ZP + .02), .25, .25, TIMBER, **T("pu", x, s))
                for z in (1.50, 1.84): lathe(b, [(.128, -.025), (.137, -.025), (.137, .025), (.128, .025)], (x, s * Y1, z), Z, 28, core.IRON, 3, grime=.7, rfn=lambda t, r: r / np.maximum(np.maximum(np.abs(np.cos(t)), np.abs(np.sin(t))), .75)); [bolt(b, (x, s * Y1 - s * .137, z), (0, -s, 0), .014, 3)]
            else: beam(b, (x, s * Y1, .39), (x, s * Y1, ZP + .02), .26, .26, TIMBER, **T("p", x, s))
            beam(b, (x, s * (Y1 - .10), ZP - .74), (x, s * (Y1 - 1.02), ZP + .25), .13, .17, PINE if new else TIMBER, up=X, **T("kb", x, s))
        beam(b, (.0005 if bay else -.30, s * Y1, ZP + .13), (D - .0005, s * Y1, ZP + .13), .26, .24, TIMBER, **T("pt", s)); [beam(b, (.37, s * Y1, z), (1.63, s * Y1, z), .12, .14, TIMBER, **T("ra", s, z)) for z in (1.02, .38)]
        for k in range(8): x = .44 + k * .16; miss = (k in (2, 5)) and s > 0; miss or beam(b, (x, s * (Y1 + .02), .44), (x, s * (Y1 + .02), .97), .135, .028, PINE if (k + s) % 3 == 0 else TIMBER, up=(0, 1, 0), seed=key_seed(seed, "bd", s, k), r=.005, chips=.006, grime=.6, moss=.12)
        if s > 0: beam(b, (.40, s * (Y1 + .05), .50), (1.18, s * (Y1 + .05), .90), .11, .025, PINE, up=(0, 1, 0), seed=key_seed(seed, "dg"), r=.005, grime=.5)                    # diagonal batten over the missing boards
    for x in posts: beam(b, (x, -Y1 - .35, ZP + .34), (x, Y1 + .35, ZP + .34), .22, .24, TIMBER, **T("ti", x)); beam(b, (x, 0, ZP + .46), (x, 0, rg - .20), .18, .18, TIMBER, up=X, **T("ki", x)); [beam(b, (x, s * .08, ZP + .62), (x, s * .95, ZP + 1.14), .12, .13, TIMBER, up=X, **T("sr", x, s)) for s in (-1, 1)]
    if not bay: beam(b, (.24 - .118, -.60, ZP + .34), (.24 - .118, .60, ZP + .34), .012, .10, core.IRON, 3, **IK); [bolt(b, (.24 - .124, y, ZP + .34), (-1, 0, 0), .014, 3) for y in (-.50, -.20, .20, .50)]          # fish plate on the cracked tie beam
    pt = math.atan((rg - ev) / ye); cs, sn = math.cos(pt), math.sin(pt); sl = ye / cs; up = lambda s_, sd, o=0.: A([sd * (ye - s_ * cs) + sd * o * sn, ev + s_ * sn + o * cs]); X0, X1 = xf, D; rx = [x for x in (-.24, .24, .75, 1.25, 1.76) if x > xf]
    for s in (-1, 1):
        nn = A([0, s * sn, cs]); [beam(b, (x, *up(.02, s, -.09)), (x, *up(sl - .03, s, -.09)), .11, .15, PINE if s < 0 and x > .5 and x < 1. else TIMBER, up=nn, **T("rf", x, s)) for x in rx]
        [beam(b, (X0 + .001, *up((k + .5) * sl / 12, s, 0.)), (X1 - .001, *up((k + .5) * sl / 12, s, 0.)), sl / 12 - .085, .022, PINE if s < 0 and k % 3 else TIMBER, key_seed(seed, "bt", s, k), up=nn, r=.003, step=.4, amp=.001, grime=.6) for k in range(12)]
    beam(b, (xf + .02, 0, rg - .16), (D - .0005, 0, rg - .16), .10, .22, TIMBER, **T("rd")); O = lambda s: A([X0, 0, rg]); u = lambda s: A([0, s * cs, -sn]); W = X1 - X0
    shake_roof(b, O(1) + A([0, sn, cs]) * .014, X, u(1), W, sl, 14, key_seed(seed, "old"), lo=.10, hi=.20, moss=.7, skip=lambda x, d: ((x - W * .62) / .22) ** 2 + ((d - 1.35) / .26) ** 2 < 1)             # old side: moss and one hole
    xn = W * (.55 if not bay else 1.) ; m = 13; bw = sl / m                                             # new side: lapped pine boards along the roof, still unfinished at the entrance piece
    for k in range(m):
        d = sl - (k + .5) * bw; x0, x1 = X0, X1; c = O(-1) + u(-1) * d + A([0, -sn, cs]) * (.024 + .006); x0 = X0 if k < 8 or bay else X0 + W - xn + g.uniform(-.06, .06) if k < 11 else None
        if x0 is None: continue
        R_ = np.stack([X, u(-1), np.cross(X, u(-1))], 1); R_ = R_ if R_[2, 2] > 0 else np.stack([-X, u(-1), np.cross(-X, u(-1))], 1); q = rot("x", .075); j = X0 + .9 + .35 * (k % 3)
        for a, e in ([(x0, j), (j, x1)] if x0 < j - .3 < x1 - .6 else [(x0, x1)]): block(b, (e - a - .004, bw + .040, .020), c + X * ((a + e) / 2), R_ @ q, PINE if k % 5 != 3 else TIMBER, key_seed(seed, "nb", k, a), r=.003, step=(.2, .06, .05), amp=.001, chips=.003, grime=.45)
    for x0 in np.arange(X0, D - .01, .41): e = min(x0 + .43, D); [beam(b, (x0, s * .075, rg + .038 + .012 * s), (e, s * .075, rg + .038 + .012 * s), .20, .024, TIMBER if s > 0 else PINE, up=(0, s * sn, cs), seed=key_seed(seed, "ca", s, x0), r=.004, step=(.14, .06, .05), chips=.006, moss=.2 * (s > 0)) for s in (-1, 1)]
    if not bay:
        yy = np.arange(-2.02, 2.03, .155)                                                            # gable boarding, five new boards, two missing
        for k, y in enumerate(yy[:-1]):
            yc = y + .0775; zt = ev + (ye - abs(yc)) * math.tan(pt) - .10; zb = ZP + .40
            if k in (8, 17) or zt - zb < .10: continue
            c = PBuf(); beam(c, (.117, yc, zb + (.03 if k % 4 == 1 else 0)), (.117, yc, zt), .146, .026, PINE if k in (5, 6, 7, 14, 20) else TIMBER, up=(-1, 0, 0), seed=key_seed(seed, "gb", k), r=.004, chips=.008, bow=.004, grime=.5); q = -math.copysign(math.tan(pt), yc) if abs(yc) > .08 else 0; b.merge(c.deform(lambda V: np.c_[V[:, :2], V[:, 2] + q * (V[:, 1] - yc) * np.clip((V[:, 2] - zb) / (zt - zb), 0, 1)]))
        for s in (-1, 1): beam(b, (xf + .02, *up(-.06, s, -.02)), (xf + .02, *up(sl + .02, s, -.02)), .035, .21, PINE if s < 0 else TIMBER, up=(0, s * sn, cs), **{**T("bg", s), "r": .006})
        nn = A([0, -sn, cs]); q0, q1 = [(O(-1) + u(-1) * d + nn * .085)[1:] for d in (sl + .10, -.02)]                    # roof ladder hooked over the ridge
        for x in (.02, .36): beam(b, (x, *q0), (x, *q1), .045, .07, TIMBER, key_seed(seed, "rl", x), up=nn, **TM); beam(b, (x, *(A(q1) + (.0, .02))), (x, .20, rg - .02), .035, .06, core.IRON, key_seed(seed, "hk", x), up=(0, .4, 1), **IK)
        for k in range(9): c = A(q0) + (A(q1) - A(q0)) * (k + .6) / 9.4; rod(b, (.0, *c), (.38, *c), .016, TIMBER, key_seed(seed, "ru", k), 9)
        beam(b, (-.32, -3.05, .03), (.10, -Y1 - .10, 2.62), .13, .13, TIMBER, key_seed(seed, "pr"), up=X, **TM); block(b, (.46, .46, .14), (-.33, -3.09, -.05), mat=LIME, seed=key_seed(seed, "prp"), r=.02, step=.09, amp=.007, chips=.018, moss=.4); block(b, (.12, .10, .24), (.115, -Y1 - .16, 2.70), mat=PINE, seed=4, r=.006, step=.1, amp=.002)        # raking prop outside the new post
    b.paint(lambda V, C: C + np.stack([.35 * sstep(.4, -.1, V[:, 2]), .2 * sstep(.6, 0, V[:, 2]), .2 * sstep(.5, 0, V[:, 2]), 0 * V[:, 0]], 1))
    hu = [box_hull(0, D, -1.52, 1.52, -.30, 0)] + [box_hull(x - .26, x + .26, *sorted((s * 1.39, s * 1.91)), -.16, ZP + .25) for x in posts for s in (-1, 1)] + [box_hull(.4, 1.6, *sorted((s * 1.57, s * 1.73)), .3, 1.1) for s in (-1, 1)] + [[(x, *up(q, s, o)) for x in (X0, X1) for q in (-.04, sl) for o in (-.12, .06)] for s in (-1, 1)] + ([] if bay else [[(x, y, z) for x in (.05, .36) for y, z in ((-2.0, ZP + .22), (2.0, ZP + .22), (0, rg - .1))], [(x, y, z) for x in (-.36, -.24) for y, z in ((-3.15, 0), (-2.95, 0))] + [(x, y, 2.6) for x in (.04, .16) for y in (-1.85, -1.7)]])
    kw = dict(connections=[("bay before", (0, 0, 0), (-1, 0, 0)), ("bridge bay", (2, 0, 0), (1, 0, 0))]) if bay else dict(connections=[("road", (0, 0, 0), (-1, 0, 0)), ("bridge bay", (2, 0, 0), (1, 0, 0))])
    return res(b, hu, **kw, clips=[] if bay else [((D, 0, 0), (1, 0, 0), False)], module=(2, 0, 0), tiles=() if not bay else ("x",), pivot="front of the deck on the centre line, z = 0 road level; the bridge continues along +X", view=dict(WV, az=-146, eye=1.8, fill=.90, ground_z=-.16), close=dict(at=(.2, -.9, 3.6), az=-140, pitch=6, dist=3.6),
        notes=("Bridge bay of 2 m behind ORRA-2618_CoveredBridge_HalfReroofed or ORRA-0118, any number in a row: new lapped boards on the -Y side, old shakes with a hole on the +Y side, one post with a new foot." if bay else "Entrance with the frame of ORRA-0118 (clear width 2.78 m, 3.0 m high; roof, plates and deck stay open and square at x = 2). One roof side has its old mossy shakes and a hole, the other is half covered with new lapped boards; roof ladder over the ridge, a post with a new foot in a strapped scarf joint, an iron plate on the cracked tie beam, a prop outside on the -Y side."))

@lean(.62)
def slump_crib(seed):
    b = PBuf(); g = np.random.default_rng(seed); px, X1, YW, RT = 1.75, 4., 2.0, .80; LT = 2 * (X1 - px) + math.pi
    def H(X_, Y_):
        X_, Y_ = np.asarray(X_, float), np.asarray(Y_, float); ang = np.pi / 2 + np.arctan2(Y_, np.maximum(px - X_, 1e-6)); s = np.where(X_ > px, np.where(Y_ < 0, X1 - X_, LT - (X1 - X_)), X1 - px + ang); return RT * s / LT
    SL = (.52, -.92, .52, .42); slump = lambda X_, Y_: np.exp(-((((X_ - SL[0]) / SL[2]) ** 2 + ((Y_ - SL[1]) / SL[3]) ** 2)) ** 2)
    def zf(X_, Y_):
        d = np.where(X_ > px, np.abs(np.abs(Y_) - 1.), np.abs(np.hypot(X_ - px, Y_) - 1.)); k = sstep(-.10, .06, Y_); z = np.where(X_ > px - .2, H(X_, -np.maximum(np.abs(Y_), .05)) * (1 - k) + H(X_, np.maximum(np.abs(Y_), .05)) * k, H(X_, Y_)); pp = np.stack([np.ravel(X_), np.ravel(Y_), 0 * np.ravel(X_)], 1); lump = (.022 * fbm3(pp * 1.7, 31, 3) + .010 * fbm3(pp * 6, 32, 2)).reshape(np.shape(X_)); inn = sstep(.30, .05, np.hypot(np.minimum(X_, px) - px, Y_) + 9 * (X_ > px))
        return z - .020 * np.exp(-(d / .42) ** 4) + lump * (.35 + .65 * sstep(.55, .85, d)) + .05 * sstep(.60, .85, d) * (np.hypot(X_ - px, Y_) > 1) * (X_ > px - .9) + .10 * inn - .19 * slump(X_, Y_)
    z1 = lambda x, y: float(np.ravel(zf(A([x]), A([y])))[0]); wet = lambda X_, Y_: np.exp(-(np.where(X_ > px, np.abs(np.abs(Y_) - 1.), np.abs(np.hypot(X_ - px, Y_) - 1.)) / .45) ** 4)
    field(b, .10, X1, -YW, YW, .055, zf, core.EARTH, lambda X_, Y_, Z_: np.stack([.15 + .25 * wet(X_, Y_) + .5 * slump(X_, Y_), .85 * (1 - wet(X_, Y_)) * np.clip(.65 + noise3(np.stack([X_.ravel() * 2.2, Y_.ravel() * 2.2, 0 * X_.ravel()], 1), 5).reshape(X_.shape), 0, 1), .25 + .3 * slump(X_, Y_), .5 + 0 * X_], -1), skirt=1.0)
    ZB, h = -1.62, .172; nc = 11                                                                       # log crib around the outside of the turn: runners along Y, headers along X
    top = lambda y: float(H(np.array(.12), np.array(y))) + .02
    for c in range(nc + 2):
        z = ZB + (c + .5) * h; a = -YW + .12; e = YW - .12
        if z > top(e) - .05: break
        if c % 2 == 0:
            y0 = next((y for y in np.linspace(a, e, 41) if top(y) > z + .06), e); y0 = a if z + .06 < top(a) else y0
            if e - y0 > .5:
                br = [y0 - .20] + ([0.05 + .3 * (c % 4 - 1)] if y0 < -1. else []) + [e + .26]; [bar(b, (.02, u + (.0 if i == 0 else .01), z), (.02, v - (.0 if v > e else .01), z + g.uniform(-.008, .008)), .092, key_seed(seed, "ru", c, i), TIMBER, 12, .006, .10, moss=.3, wet=.2) for i, (u, v) in enumerate(pairs(br))]
        else:
            for k, y in enumerate((a + .02, -.92, .02, .95, e - .02)):
                if top(y) > z + .05: bar(b, (-.24 + g.uniform(-.03, .04), y, z), (1.35 if k in (0, 4) else .50, y, z + g.uniform(-.006, .006)), .088, key_seed(seed, "hd", c, k), TIMBER, 12, .005, .10, moss=.3, wet=.2)
    for c in range(1, nc + 1, 2):                                                                    # side returns: runners between the headers
        for s in (-1, 1):
            z = ZB + (c + 1.5) * h; y = s * (YW - .11)
            if z + .06 < top(y): bar(b, (.22, y, z), (1.42, y, z), .088, key_seed(seed, "sr", c, s), TIMBER, 11, .005, .1, moss=.3, wet=.2)
    for i in range(120): y = g.uniform(-YW + .18, YW - .18); z = g.uniform(ZB + .05, top(y) - .16); s = g.uniform(.09, .17); blob(b, (.22 + g.uniform(-.05, .08), y, z), (s, s * 1.15, s * .8), LIME if g.random() < .8 else GREY, key_seed(seed, "f", i), 3, amp=.13, facet=.32, moss=.35, wet=.2, grime=.6)
    for s in (-1, 1): [blob(b, (g.uniform(.35, 1.45), s * (YW - .24), g.uniform(ZB + .05, top(s * YW) - .18)), (q * 1.1, q, q * .8), LIME, key_seed(seed, "fs", s, i), 3, amp=.13, facet=.32, moss=.4, wet=.2, grime=.6) for i, q in enumerate(g.uniform(.10, .16, 26))]
    prism(b, rect(.30, 1.5, -YW + .26, YW - .26), ((0, 0, .02), np.eye(3)), 1.62, core.EARTH, 6, grime=.8)
    th = lambda x, y: H(np.array(x), np.array(y)) + .006; d = unit(A([-.55, .83, 0])); c0 = A([.62, -.92, 0.]); s_ = A([d[1], -d[0], 0]); zz = lambda p: float(th(p[0], p[1]))            # boards over the slumped place
    for o in (-.72, .70): p = c0 + d * o; bar(b, (*(p - s_ * .62)[:2], zz(p) - .085), (*(p + s_ * .62)[:2], zz(p) - .085), .046, key_seed(seed, "be", o), TIMBER, 10, .004, .06, wet=.2)
    for k in range(6): o = -.46 + k * .185; p, q = [c0 + s_ * o + d * e for e in (-.92 + .06 * (k % 2), .90 - .05 * (k % 3))]; e0, e1 = zz(c0 - d * .9), zz(c0 + d * .9); beam(b, (*p[:2], e0 - .004), (*q[:2], e1 - .004), .172, .042, PINE if k in (1, 4) else TIMBER, key_seed(seed, "bo", k), r=.005, step=(.18, .05, .05), amp=.002, chips=.008, bow=.004, grime=.6, wet=.12, moss=.05); nails(b, [(*(c0 + s_ * o + d * v)[:2], e0 + (e1 - e0) * (v + .9) / 1.8 + .017) for v in (-.72, .70)], Z, .006, key_seed(seed, "bn", k))
    for k in range(5):                                                                              # boards behind stakes between the two legs
        x0, x1 = px + .10 + k * .43, px + .10 + k * .43 + .47; x1 = min(x1, X1 - .01); xm = (x0 + x1) / 2; lo, hi = z1(xm, -.35), z1(xm, .30) + .03; m = max(1, int(math.ceil((hi - lo + .06) / .17)))
        for j in range(m): beam(b, (x0, -.085 - .034 * (k % 2), hi - .085 - j * .17), (x1, -.085 - .034 * (k % 2), hi - .085 - j * .17 + g.uniform(-.006, .006)), .034, .165, PINE if (k * 3 + j) % 5 == 1 else TIMBER, key_seed(seed, "rb", k, j), up=Z, r=.005, step=(.16, .05, .05), amp=.003, chips=.010, grime=.7, moss=.25, wet=.15)
        bar(b, (xm + .1, -.185, lo - .40), (xm + .1, -.165, hi + .10), .042, key_seed(seed, "sk", k), TIMBER, 10, .004, .12, moss=.2)
    P = [(.10, y, top(y) - .02) for y in (-1.72, -.60, .55, 1.70)]                                      # rope rail on posts let into the crib
    P = [(1.50, -1.86, z1(1.5, -1.8) - .02)] + P + [(1.50, 1.86, z1(1.5, 1.8) - .02)]; hs = (.98, .52)
    for k, q in enumerate(P): bar(b, A(q) - Z * .45, A(q) + Z * 1.08, .055, key_seed(seed, "po", k), TIMBER, 11, .005, .12, moss=.15); [wrap(b, A(q) + Z * h_, Z, .055, .010, 2, .022, key_seed(seed, "w", k, h_), core.ROPE) for h_ in hs]
    for p, q in pairs(P): p, q = A(p), A(q); t = np.linspace(0, 1, 13)[:, None]; [tube(b, p + (q - p) * t + Z * h_ - Z * .07 * 4 * t * (1 - t), .013, core.ROPE, 8, key_seed(seed, "ro", p[1], h_), caps=False) for h_ in hs]
    scatter = [(x, y) for x, y in zip(g.uniform(.3, 3.9, 90), g.uniform(-1.9, 1.9, 90)) if abs(y) > .25]; [blob(b, (x, y, z1(x, y) + .001), (s, s * .85, s * .6), LIME if k % 4 else BASALT, key_seed(seed, "pb", k), 1 if s < .018 else 2, amp=.14, facet=.3, grime=.8, moss=.15) for k, ((x, y), s) in enumerate(zip(scatter, g.uniform(.008, .028, 90)))]
    tufts(b, [(g.uniform(1.8, 3.8), s * g.uniform(1.72, 1.9), z1(3, s * 1.8) - .02) for s in (-1, 1) for _ in range(6)] + [(1.95 + g.uniform(-.1, .1), g.uniform(-.15, .15), z1(1.9, 0) - .02) for _ in range(3)], seed, (.10, .28)); ferns(b, [(1.60, .05, z1(1.6, .05)), (2.4, .35, z1(2.4, .35)), (-.008, -.4, -.42), (.0, 1.2, -.05)], seed, 8, .26); weather(b, .1, .2, .1, seed); wetzone(b, -.8, -1.6, .3, .35, .2)
    hq = lambda x, y: float(H(np.array(x), np.array(y))); hu = [[(x, y, hq(x, -1) - q) for x in (px, X1) for y in (-1.95, -.16) for q in (0., .5)], [(x, y, hq(x, 1) - q) for x in (px, X1) for y in (-.12, 1.95) for q in (0., .8)]]; aa = np.linspace(-math.pi / 2, math.pi / 2, 9)
    for a0, a1 in pairs(aa): hu.append([(px - min(q / max(math.cos(a), 1e-3), 1.70) * math.cos(a) if q > 1 else px - q * math.cos(a), float(np.clip((min(1.70 / max(math.cos(a), 1e-3), 1.95 / max(abs(math.sin(a)), 1e-3)) if q > 1 else q) * math.sin(a), -1.95, 1.95)), RT * (X1 - px + math.pi / 2 + a) / LT - e) for a in (a0, a1) for q in (.12, 2.) for e in (0, .5)])
    hu += [box_hull(-.10, .50, -YW, YW, ZB, .0), box_hull(.0, 1.42, -YW, -YW + .3, ZB, .1), box_hull(.0, 1.42, YW - .3, YW, ZB, .3)] + fence_hulls(P, 1.02, .05)
    return res(b, hu, module=None, connections=[("lower trail", (4, -1, 0), (1, 0, 0)), ("upper trail", (4, 1, .8), (1, 0, 0))], pivot="outer edge of the turn on the axis between the legs, z = 0 at the lower leg", view=dict(WV, az=-140, eye=2.4, fill=.88, ground_z=-1.55), close=dict(at=(.7, -.9, .15), az=-128, pitch=24, dist=2.7),
        notes="Turn of a trail that slid away and was built up again: a log crib 1.6 m deep filled with stones carries the outer side, boards bridge the slumped place, boards behind stakes hold the upper leg, rope rail around the outside. Same joints as ORRA-0119_SwitchbackLanding (lower leg at (4, -1, 0), upper leg at (4, 1, 0.8)), climb 0.80 m at about 10 per cent. The back side at x = 4 and both long sides belong into the slope.")

@lean(.68)
def timber_flight(seed):
    b = PBuf(); g = np.random.default_rng(seed); W, CT, RI, TR, X1, bot = 3., .35, .15, .30, 4., -.25; hc = W / 2 - CT; pads = steps(b, 0, 0, 4, TR, RI, -hc, hc, seed, .75, 1.2, moss=.25, wet=.1); flight_core(b, 0, 0, 4, TR, RI, -hc, hc, bot)
    P = rows_(2.80 - 1.28, -hc, hc, (.5, .45, .55, .5, .45), .42, .8, key_seed(seed, "l"), False, 1.28); F = []; S2 = []
    for k, (p, s) in enumerate(P):
        if k == 4: q, c, an = split_flag(p, s, 3); F += [(a, key_seed(s, i)) for i, a in enumerate(q)]; [cramp(b, (*(c + .11 * A([math.cos(a), math.sin(a)])), .602), a + math.pi / 2, key_seed(seed, "cm", a), .15) for a in an[:2]]
        else: (S2 if k in (7, 11) else F).append((p, s))
    flags(b, F, z=.60, thick=.12, moss=.25, wet=.12, chips=.012); flags(b, S2, z=.602, thick=.12, mat=SAND, moss=.05); prism(b, rect(1.2, 2.80, -hc + .01, hc - .01), ((0, 0, .50), np.eye(3)), .75, GRIT, 3, grime=.9)
    pf = [(0, .52), (.9, .97), (2.8, .97), (4., 1.57)]; ztop = lambda x: float(np.interp(x, *zip(*pf))); hs = fit([.24, .22, .20, .22, .19, .21, .20, .20, .18], 1.62 - bot); rag = lambda z: 2.92 + .10 * math.sin(9 * z)
    for s in (-1, 1):                                                                               # cheek walls; on the +Y side the upper part fell down
        for side, y in ((s, s * W / 2), (-s, s * hc)):
            def f(p, s=s, inner=side != s):
                x, z = poly_centroid(p)
                if s > 0 and x > rag(z) - max(0., z - .2) * .2 and z > .05: return None
                return None if inner and p[:, 1].max() < (min(4, int(x / TR) + 1) * RI if x < 2.8 else -9) - .25 else p
            mface(b, "+y" if side > 0 else "-y", y, 0, X1, hs, .30, .58, key_seed(seed, "c", s, side), bot, clip=both(f, under(ztop)), depth=.15, moss=.3, wet=.1, rr=.016, dome=.010)
        e = X1 - .02 if s < 0 else 2.84; prism(b, ccw([(.02, bot), (e, bot), (e, ztop(e) + (.015 if s < 0 else -.03))] + ([(2.8, .985)] if s < 0 else [(2.50, .94), (2.50, .985)]) + [(.9, .985), (.02, .545)]), frame((0, s * (W / 2 - CT / 2) - .135, 0), (0, -1, 0)), .27, GRIT, 3, grime=.9)
        for (xa, za), (xb, zb) in zip(pf[:-1], pf[1:]):
            if not (s > 0 and xa > 2.): stonerow(b, (xa, s * (W / 2 - CT / 2), za + .10), (xb - (.25 if s > 0 and xa > .5 else 0), s * (W / 2 - CT / 2), zb + .10), CT + .09, .10, key_seed(seed, "cp", s, xa), .5, .75, moss=.35)
        block(b, (CT + .10, CT + .10, .95), (-.16, s * (W / 2 - CT / 2), .225), mat=LIME, seed=key_seed(seed, "nw", s), r=.02, step=.08, amp=.005, chips=.018, moss=.35, wet=.12); block(b, (CT + .18, CT + .18, .10), (-.16, s * (W / 2 - CT / 2), .745), mat=LIME, seed=key_seed(seed, "nc", s), r=.02, step=.07, amp=.004, chips=.016, moss=.4)
    mface(b, "+x", 2.80, -hc, hc, fit([.24, .22, .2, .19], .85), .4, .7, key_seed(seed, "lf"), bot, depth=.12, moss=.45, wet=.3); mface(b, "-x", 3.90, -hc, W / 2, fit([.26, .28, .27, .27, .27], 1.13 - bot), .36, .7, key_seed(seed, "bk"), bot, depth=.16, moss=.4, wet=.25); prism(b, rect(3.96, 3.998, -hc, W / 2 - .01), ((0, 0, 1.12), np.eye(3)), 1.37, GRIT, 4, grime=.9)
    prism(b, rect(2.80, 3.98, -hc + .005, W / 2 - .02), ((0, 0, -.12), np.eye(3)), .14, core.EARTH, 4, grime=.8, moss=.3)
    for i in range(17): x, y = g.uniform(2.98, 3.72), g.uniform(-hc + .22, W / 2 - .15); s = g.uniform(.10, .19); block(b, (s * 2, s * 1.35, s), (x, y, -.12 + s * .45 + .14 * (i % 4 == 0)), rot("z", g.uniform(0, 3)) @ rot("x", g.uniform(-.45, .45)) @ rot("y", g.uniform(-.3, .3)), LIME, key_seed(seed, "rb", i), r=.022, step=.08, amp=.008, chips=.024, moss=.5, wet=.2, grime=.6)       # remains of the old steps under the timber flight
    U, x0, z0 = 1.02, 2.80, .60; v = A([TR, 0, RI]); v = v / np.linalg.norm(v)                              # timber flight with open risers
    for y in (-U + .03, 0., U - .03): beam(b, (x0 + .02, y, z0 - .115), (X1 - .10, y, z0 + 1.10 / TR * RI - .115 + .005), .07, .22, TIMBER if y else PINE, key_seed(seed, "st", y), up=(-RI, 0, TR), **TM); [prism(b, ccw([(x0 + k * TR + .03, z0 + k * RI + .015), (x0 + (k + 1) * TR - .01, z0 + (k + 1) * RI - .046), (x0 + k * TR + .03, z0 + (k + 1) * RI - .046)]), frame((0, y - .030, 0), (0, -1, 0)), .060, TIMBER, key_seed(seed, "ch", y, k), grime=.6) for k in range(3)]
    for k in range(4): zt = z0 + (k + 1) * RI; [plank(b, (x0 + k * TR + w0 + .010, -hc + .02, zt - .023), (x0 + k * TR + w0 + .010, hc - .02 + (.0 if k < 3 else .30), zt - .023), .145, .046, key_seed(seed, "t", k, w0), PINE if (k, w0) == (1, .225) else TIMBER, wet=.08, moss=.04) for w0 in ((.075, .225) if k < 3 else (.075, .222))]; nails(b, [(x0 + k * TR + w0 + e, y, zt) for w0 in (.075, .225) for e in (-.03, .05) for y in (-U + .03, 0, U - .03)], Z, .007, key_seed(seed, "n", k))
    q = lambda x: z0 + (x - x0) / TR * RI; yy = hc + .07
    for x, h0 in ((2.90, 0.), (3.88, 0.)): beam(b, (x, yy, -.12 if x > 3 else .30), (x, yy, q(x) + 1.16), .09, .09, TIMBER, key_seed(seed, "p", x), up=X, **TM); beam(b, (x, yy, q(x) - .14), (x, hc - .30, q(x) - .14), .07, .12, TIMBER, key_seed(seed, "pk", x), **TM); bolt(b, (x, yy + .045, q(x) - .14), Y, .013, 3)
    beam(b, (2.72, yy, q(2.72) + 1.12), (3.99, yy, q(3.99) + 1.12), .10, .05, TIMBER, key_seed(seed, "hr"), up=(-RI, 0, TR), **TM); beam(b, (2.80, yy - .055, q(2.80) + .62), (3.96, yy - .055, q(3.96) + .62), .030, .10, PINE, key_seed(seed, "mr"), **TM); [rod(b, (x, yy, ztop(x) + .08 if x < 2.8 else 1.0), (x, yy, 1.56), .013, core.IRON, 3, 8) for x in (1.05, 1.85, 2.62)]; tube(b, [(.98, yy, 1.12), (.95, yy, 1.36), (1.02, yy, 1.545), (1.2, yy, 1.565), (2.70, yy, 1.565), (2.80, yy, 1.62)], .017, core.IRON, 10, 5)
    moss_pads(b, pads[::2], seed, .012, .038); ferns(b, [(2.95, .9, .0), (3.6, 1.25, .02), (2.93, 1.35, .32)], seed, 8, .24); tufts(b, [(2.95, 1.36, .50), (2.90, 1.28, .62)], seed, (.1, .22)); wetzone(b, .25, -.1, .3, .3, .2)
    hu = [flight_hull(0, 0, 4, TR, RI, -hc, hc, bot), box_hull(.9, 2.80, -hc, hc, bot, .60), [(x, y, z) for y in (-hc, hc) for x, z in ((2.50, .60), (2.80, .75), (3.70, 1.20), (4., 1.20), (4., 1.0), (2.80, .45))], box_hull(3.90, 4.0, -hc, W / 2, bot, 1.13), box_hull(2.70, 4., yy - .05, yy + .05, .5, 2.2)]
    for s in (-1, 1): y0, y1 = sorted((s * hc, s * W / 2)); hu += [[(x, y, z) for y in (y0, y1) for x, z in ((xa, bot), (xb, bot), (xa, za + .1), (xb, zb + .1))] for (xa, za), (xb, zb) in zip(pf[:-1], pf[1:]) if not (s > 0 and xa > 2.)] + [box_hull(-.39, .07, y0 - .04, y1 + .04, bot, .8)]
    return res(b, hu, clips=[((X1, 0, 0), (1, 0, 0), False)], module=(4, 0, 1.2), connections=[("bottom", (0, 0, 0), (-1, 0, 0)), ("top", (4, 0, 1.2), (1, 0, 0))], pivot="foot of the flight on the centre line: x = 0 first riser, z = 0 lower grade", view=dict(WV, az=-212, eye=2.2, fill=.86, ground_z=-.02), close=dict(at=(3.1, .5, .85), az=-222, pitch=14, dist=2.9),
        notes="Same size and joints as ORRA-0120_StairRestLanding: two flights of 4 risers of 0.15 m with a landing 1.9 m long, rise 1.20 m over 4 m, clear width 2.3 m. The upper stone flight and part of the +Y wall fell down; a timber flight with open risers, braced posts and a hand rail spans the gap, the broken steps lie under it. The landing has a cracked flag held by iron cramps and two newer stones.")
