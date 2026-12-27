"""Shared parts of the arcade (V4), harbour (V5) and repaired (V6) shop fronts.
V4: bay of 4.00 m, wall face y = 0, in front of it a covered walk 2.40 m deep. V5: bay of 5.00 m under one rain roof (wall edge 2.92 m, eave 2.42 m, 1.05 m deep). V6: bay of 4.00 m, the width of
the V1 fronts of Batch_018. All: floor z = 0, street z = -0.15, everything that stands on the street reaches down to z = -0.30, wall head flat at z = 3.00."""
from kit_base import *
from kit_more import iron_bars, came, quarry, twist, plants, vine, seal_rope, drip_hood, old_new, scarf, angle_iron, boarded, framed, strap, tile_run, fielded
from orra_trade_glaze import CREAMG
from orra_coast_materials import BLEACH, SHEETCU, FRESH
from orra_arch_roofs import gutter, pipe

L4, L5, L6 = 4., 5., 4.
AD, AT = 2.40, .42                                         # outer face and thickness of the arcade
AFR = frame((0, -AD, 0), (0, -1, 0)); NOPE = dict(r=0, grime=1.)
PIVA = "start of the bay (x = 0) on the outer wall face of the shop behind the arcade, floor level; street 0.15 m lower"

circ = lambda R_, n=17, a=0., c=(0., 0.): [(c[0] + R_ * math.cos(q + a), c[1] + R_ * math.sin(q + a)) for q in lin(0, 2 * math.pi, n)[:-1]]
cut_between = lambda P, ax, lo, hi: clip_poly(clip_poly(P, np.eye(2)[ax], hi), -np.eye(2)[ax], -lo)
POSTF = lambda x, y, dx, dy: (A([x, y, 0.]), np.stack([(-dy, dx, 0), (0, 0, 1.), (dx, dy, 0)], 1).astype(float))         # upright plane at (x, y) that looks along (dx, dy)
def spool(b, p, seed, mat): p = A(p, float); [lathe(b, [(0, z), (.028, z), (.030, z + .004), (.028, z + .009), (0, z + .009)], p, n=14, mat=TIMBER, seed=seed % 97) for z in (0, .062)]; lathe(b, [(.0, .009), (.018, .009), (.025, .018), (.025, .053), (.018, .062), (0, .062)], p, n=14, mat=mat, seed=seed % 89, grime=.3)

def block3(b, c, seed, k=1.):
    """Wooden pulley block lying on its side."""
    c = A(c, float); [lathe(b, [(0, -.010), (.058 * k, -.010), (.066 * k, -.004), (.066 * k, .004), (.058 * k, .010), (0, .010)], c + (0, 0, z * k), (0, 0, 1), 16, TIMBER, seed + j, along=True) for j, z in enumerate((-.045, -.012, .021))]; lathe(b, [(0, -.045), (.044 * k, -.045), (.044 * k, .02), (0, .02)], c, (0, 0, 1), 14, IRON, seed); rod(b, c - (0, 0, .058 * k), c + (0, 0, .036 * k), .010 * k, IRON, seed, 8); ring(b, c + (.090 * k, 0, -.012), .026 * k, .007 * k, (0, 0, 1), IRON, seed, 14, 6)

# ---------------------------------------------------------------- joinery of a front
def dframe(b, g, f, x0, x1, zd, zt, m, s, jw=.075, tl=3, dep=.12, tall=None):
    """Posts, transom, head and stop strips round a door light x0..x1, height zd; a light of tl panes fills the rest up to zt."""
    for p, q in ((x0 - jw, x0), (x1, x1 + jw)): T(b, p, q, .0, tall or zt, -dep, 0, m, s("po", p), "v", f, wear=.004)
    if zt > zd + .16: T(b, x0 - .005, x1 + .005, zd, zd + .068, -dep + .002, .010, m, s("tr", x0), "u", f, r=.007); T(b, x0 - .005, x1 + .005, zt - .060, zt, -dep + .002, -.002, m, s("hd", x0), "u", f); glazed_fill(b, g, f, x0, x1, zd + .068, zt - .060, m, s("tl", x0), tl, (), .044, .018)
    else: T(b, x0 - .005, x1 + .005, zd, zt, -dep + .002, -.002, m, s("hd", x0), "u", f)
    stops(b, f, x0, x1, zd, m, s("sp", x0))
def wins(b, g, f, x0, x1, z0, z1, m, s, n=1, cols=2, rows=(.5,), low=None, np_=None, w=-.010, sill=.055, dep=.12):
    """n lights side by side with mullions; low = foot of a panelled wall below the sill."""
    X_ = lin(x0, x1, n + 1)
    for k in range(n): glazed(b, g, f, X_[k] + (.028 if k else 0), X_[k + 1] - (.028 if k < n - 1 else 0), z0, z1, m, s("w", x0, k), cols, rows, .046, .052, .046, .044, w=w)
    [T(b, x - .032, x + .032, z0, z1, -.088, .006, m, s("mu", x), "v", f) for x in X_[1:-1]]
    if low is not None: stall(b, f, x0 - .004, x1 + .004, low, z0 - .048, m, s("st", x0), np_ or max(1, round((x1 - x0) / .6)), -.004, .070)
    if sill: T(b, x0 - .006, x1 + .006, z0 - .048, z0 + .003, -dep, sill, m, s("sl", x0), "u", f, r=.009, wear=.004)
def dhull(ctx, x0, x1, zd, zt, d, jw=.075, dep=.12): ctx.hbox(x0 - jw, x0, d, d + dep, 0, zt); ctx.hbox(x1, x1 + jw, d, d + dep, 0, zt); ctx.hbox(x0, x1, d, d + dep, zd, zt)
def shelves(b, x0, x1, y0, y1, zs, s, ups=None, z0=.0, mat=TIMBER, t=.024):
    """Plank shelves with uprights at the back."""
    for j, z in enumerate(zs): boards(b, FL, x0, x1, y0, y1, z - t, z, "u", s("sh", x0, j), .11, .16, mat=mat)
    for x in (ups if ups is not None else (x0 + .012, x1 - .036)): T(b, x, x + .024, z0, zs[-1] + (.12 if ups is None else .0), -y1 - .003, -y1 + .045, mat, s("up", x), "v")
def leafmesh(x0, x1, zd, mat, seed, sg=1, note="", az=-60, **k):
    """A shop door leaf as its own mesh."""
    ctx = Ctx(seed); shop_leaf(ctx, leaf_w(x0, x1), zd - .012, mat, seed, sg, **k); footed(ctx.b, .5, .4)
    return done(ctx, module=None, pivot=f"hinge line at floor level, leaf runs along {'+X' if sg > 0 else '-X'} when closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=az), close=dict(at=(.6 * sg, 0, 1.0), az=az, pitch=6, dist=1.7), notes=note)
def plankmesh(x0, x1, zd, mat, seed, sg=1, note="", pull=True, extra=None, z0=.010, **k):
    ctx = Ctx(seed); WD = leaf_w(x0, x1); plank_leaf(ctx, WD, z0, zd - .010, mat, seed, sg, **k)
    if pull: ring_pull(ctx.b, LF, sg * (WD - .09), 1.06, 0, 5); lock_plate(ctx.b, LF, sg * (WD - .055), .86, 0, 6)
    if extra: extra(ctx, WD)
    footed(ctx.b, .5, .4); return done(ctx, module=None, pivot=f"hinge line at floor level, leaf runs along {'+X' if sg > 0 else '-X'} when closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60), close=dict(at=(.5 * sg, 0, 1.1), az=-60, pitch=8, dist=1.6), notes=note)
def goods(fn, pivot, notes, **kw):
    """Loose goods as their own mesh. fn(ctx, b, s, r) builds them."""
    def run(seed): ctx = Ctx(seed); s = Sd(seed); out = fn(ctx, ctx.b, s, np.random.default_rng(seed)); return done(ctx, module=None, pivot=pivot, connections=[("place", (0, 0, 0), (0, 0, 1))], notes=notes, **dict(dict(view=dict(az=-64)), **kw, **(out or {})))
    return run
def lamp(b, c, seed, drop=.30, R_=.15, z=None):
    """Enamelled lamp on a short chain, c = eye in the ceiling."""
    c = A(c, float); lathe(b, [(0, 0), (.030, 0), (.026, .010), (.010, .018), (0, .018)], c, (0, 0, -1), 12, IRON, seed); chain(b, [c - (0, 0, .015), c - (0, 0, drop)], .0032, seed); enamel_lamp(b, c - (0, 0, drop + .024), seed, R_)
def crossbars(b, f, u0, u1, v0, v1, w, seed, n=6, mat=GIRON, r=.008): [rod(b, P3(f, u, v0, w), P3(f, u, v1, w), r, mat, seed + k, 7) for k, u in enumerate(lin(u0, u1, n))]
def flags(b, x0, x1, y0, y1, z, seed, a=.62, c=.50, t=.10, mat=LIME, moss=.0, wet=.0):
    """Paving in broken rows."""
    r = np.random.default_rng(seed); ny = max(1, round((y1 - y0) / c)); Y_ = lin(y0, y1, ny + 1)
    for j in range(ny):
        xs = x0 + np.r_[0, np.cumsum(split_len(x1 - x0, a * .75, a * 1.35, r))]
        for i, (p, q) in enumerate(zip(xs[:-1], xs[1:])): bx(b, FL, p + .003, q - .003, Y_[j] + .003, Y_[j + 1] - .003, z - t, z + r.uniform(-.002, .001), mat, key_seed(seed, i, j), r=.009, grime=.45, moss=moss * r.random(), wet=wet)

# ---------------------------------------------------------------- arcade slices: walk, ceiling and four kinds of outer side
def walk(ctx, s, L=L4, y0=-AD + AT):
    """Paved walk (z = 0) and beamed ceiling (beams 2.72 m, boards 2.87 m) between shop wall and arcade."""
    b = ctx.b; bx(b, FL, .002, L - .002, -AD + .03, -.003, ZB, -.085, GRIT, 5, r=0, grime=.9); flags(b, 0, L, y0, -.003, 0., s("fl"), moss=.06)
    kerbs = np.r_[0, np.cumsum(split_len(L, .8, 1.25, np.random.default_rng(s("kb"))))]
    for k, (a, c) in enumerate(zip(kerbs[:-1], kerbs[1:])): bx(b, FL, a + .003, c - .003, -AD - .05, y0 - .003, ZB, -.001, LIME, s("ke", k), hewn=True, r=.016, amp=.004, chips=.010, moss=.12, wet=.1, grime=.55)
    n = max(2, round(L / .667)); [T(b, x - .045, x + .045, 2.722, 2.872, .004, -y0 + .02, TIMBER, s("bm", k), "w", FR, r=.008) for k, x in enumerate((np.arange(n) + .5) * L / n)]
    T(b, .0, L, 2.60, 2.7215, .004, .092, TIMBER, s("wp"), "u", FR, r=.008); [console(b, x, 2.40, 2.601, .085, .075, TIMBER, s("co", x)) for x in (L * .02 + .04, L * .98 - .04)]
    boards(b, FL, 0, L, y0 - .004, -.003, 2.872, 2.894, "u", s("cb"), .14, .20); bx(b, FL, .0, L, y0 - .004, -.003, 2.894, HS - .0005, GRIT, 6, r=0, grime=.7)
    ctx.hulls.append([(x, y, z) for x in (0, L) for y in (-AD - .05, -.0) for z in (ZB, 0)]); ctx.hulls.append([(x, y, z) for x in (0, L) for y in (-AD, -.0) for z in (2.72, HS)])
def side_ends(b, L, y0, y1, seal=GRIT, e=.0015, top=True):
    """Closes the open ends and the head of a wall slice."""
    quad(b, [(e, y1, ZB), (e, y0 + e, ZB), (e, y0 + e, HS), (e, y1, HS)], seal); quad(b, [(L - e, y0 + e, ZB), (L - e, y1, ZB), (L - e, y1, HS), (L - e, y0 + e, HS)], seal)
    if top: quad(b, [(0, y0 + e, HS - e), (L, y0 + e, HS - e), (L, y1, HS - e), (0, y1, HS - e)], seal)
def arcade_done(ctx, what, close, **k): return done(ctx, **dict(dict(module=(L4, 0, HS), tiles=("x",), pivot=PIVA, connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L4, 0, 0), (1, 0, 0)), ("wall_head", (0, 0, HS), (0, 0, 1)), ("lamp", (L4 / 2, -1.05, 2.722), (0, 0, -1)), ("arch", (L4 / 2, -AD, 0), (0, -1, 0))], view=dict(az=-62, ground_z=ZS), close=close, notes=what), **k))
def arcade_stone(seed):
    """One wide segment arch in rubble between half piers."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); o = dict(type="arch_open", x0=.36, x1=3.64, z0=.0, z1=2.56, arch=.80); wall(ctx, AFR, L4, ZB, HS, "rubble", [o], t=AT, z_ground=ZS); surround(ctx, AFR, dict(o, no_jambs=True), "stone"); side_ends(b, L4, -AD, -AD + AT); walk(ctx, s)
    for a, c in ((-.001, .40), (3.60, 4.001)):
        n = 6; [bx(b, AFR, max(a, .001), min(c, 3.999) + (.0 if a > 1 else (.10 if k % 2 else 0)) - (0 if a < 1 else 0), .002 + k * .283 + .003, .002 + (k + 1) * .283 - .003, -AT - .012, .028, LIME, s("pj", a, k), hewn=True, r=.013, amp=.003, chips=.009, moss=.22 if k == 0 else 0, grime=.45) for k in range(n)]
        bx(b, AFR, max(a, .001), min(c, 3.999) + (.03 if a < 1 else 0), 1.702, 1.80, -AT - .030, .055, LIME, s("im", a), hewn=True, r=.014, grime=.45); bx(b, AFR, max(a, .001), min(c, 3.999), ZB, .06, -AT - .03, .060, LIME, s("ft", a), hewn=True, r=.016, moss=.3, grime=.6)
    footed(b); return arcade_done(ctx, "Arcade slice, 4.00 m, for any V4 shop front: wide segment arch of rubble with dressed voussoirs, paved walk 1.98 m deep, beamed ceiling. The flat head at 3.00 m can carry an upper floor or a terrace. Clear height 2.56 m in the arch, 2.40 m at the brackets by the wall.", dict(at=(.5, -AD, 1.7), az=-62, pitch=4, dist=2.6))
def arcade_brick(seed):
    """Two round brick arches with a pier in the middle."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); ops = [dict(type="arch_open", x0=a, x1=c, z0=.0, z1=2.44, arch=.76) for a, c in ((.24, 1.76), (2.24, 3.76))]; wall(ctx, AFR, L4, ZB, HS, "brick", ops, t=AT, z_ground=ZS, inner=BRICK); [surround(ctx, AFR, o, "brick") for o in ops]; side_ends(b, L4, -AD, -AD + AT); walk(ctx, s)
    for a, c in ((.001, .262), (1.738, 2.262), (3.738, 3.999)):
        bx(b, AFR, a, c, 1.60, 1.69, -AT - .030, .050, LIME, s("im", a), hewn=True, r=.012, grime=.45); bx(b, AFR, a, c, ZB, .34, -AT - .025, .045, LIME, s("ft", a), hewn=True, r=.016, moss=.25, grime=.6)
    bx(b, AFR, .0, L4, 2.80, 2.90, -.05, .050, LIME, s("sc"), hewn=True, step=.4, r=.012, grime=.45); ring(b, (2.0, -AD - .034, 1.15), .055, .009, (0, 1, 0), IRON, 5, 20, 7); lathe(b, [(0, .034), (.016, .034), (.024, .020), (.024, -.004)][::-1], (2.0, -AD, 1.21), (0, -1, 0), 12, IRON, 6)
    footed(b); return arcade_done(ctx, "Arcade slice, 4.00 m, for any V4 shop front: two round brick arches of 1.52 m on stone imposts, string course above. Same walk, ceiling and head as the other slices, so they can stand in one row.", dict(at=(2.0, -AD, 1.7), az=-62, pitch=4, dist=2.6), connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L4, 0, 0), (1, 0, 0)), ("wall_head", (0, 0, HS), (0, 0, 1)), ("lamp", (L4 / 2, -1.05, 2.722), (0, 0, -1)), ("arch_left", (1.0, -AD, 0), (0, -1, 0)), ("arch_right", (3.0, -AD, 0), (0, -1, 0))])
def arcade_iron(seed):
    """Two cast columns, riveted girder, arched brackets, panelled frieze."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); walk(ctx, s, y0=-AD + .34); y = -AD + .17; girder(b, .0, L4, y, 2.625, .19, .15, s("gd"), n=9)
    for x in (1.0, 3.0): cast_column(b, (x, y, 0.), 2.53, s("cc", x)); [spandrel(b, V3(x + q * .066, y, 2.53), (q, 0, 0), .56, s("sp", x, q), drop=.56) for q in (-1, 1)]; spandrel(b, V3(x, y + .066, 2.53), (0, 1, 0), .44, s("si", x), drop=.44); ctx.hulls.append([(x + p, y + q, z) for p in (-.12, .12) for q in (-.12, .12) for z in (0, 2.53)])
    T(b, .0, L4, 2.721, 2.785, AD - .34, AD, P_DEEP, s("f0"), "u", FR); T(b, .0, L4, 2.925, HS, AD - .34, AD + .03, P_DEEP, s("f1"), "u", FR, r=.010); X_ = lin(0, L4, 7)
    for k in range(6): panel(b, AFR, X_[k] + .03, X_[k + 1] - .03, 2.780, 2.930, -.028, P_DEEP, s("p", k), bev=.03, rise=.010)
    for k, x in enumerate(X_): T(b, max(0, x - .035), min(L4, x + .035), 2.785, 2.925, AD - .05, AD - .002, P_DEEP, s("fs", k), "v", FR)
    bx(b, FR, 0, L4, 2.784, 2.926, AD - .34, AD - .046, TIMBER, 7, r=0, grime=.9); footed(b); return arcade_done(ctx, "Arcade slice, 4.00 m, for any V4 shop front: two cast-iron columns, riveted girder with arched ring brackets and a panelled frieze. Columns stand at 1.00 and 3.00 m, so a row keeps an even spacing of 2.00 m.", dict(at=(1.0, -AD + .2, 2.3), az=-60, pitch=-4, dist=2.4))
def arcade_timber(seed):
    """Two chamfered posts on stone feet with curved braces."""
    ctx = Ctx(seed); b = ctx.b; s = Sd(seed); walk(ctx, s, y0=-AD + .30); w = AD - .13
    for x in (1.0, 3.0):
        hew(b, (.32, .30, .24), (x, -w, .10), I3, LIME, s("pd", x), r=.018, amp=.004, chips=.010, grime=.5, moss=.2); T(b, x - .085, x + .085, .21, 2.49, w - .085, w + .085, TIMBER, s("po", x), "v", FR, r=.020, checks=2)
        for q in (-1, 1): sweep(b, curve(W(x + q * .070, 1.86, w), W(x + q * .14, 2.30, w), W(x + q * .60, 2.50, w), 11), .075, .085, (0, 1, 0), TIMBER, s("br", x, q), .5, bevel=.12)
        sweep(b, curve(W(x, 2.02, w - .07), W(x, 2.36, w - .13), W(x, 2.70, w - .50), 10), .065, .075, (1, 0, 0), TIMBER, s("bi", x), .5, bevel=.12); [peg(b, W(x + d, 2.60, w + .086), (0, -1, 0), 5, .012) for d in (-.03, .03)]
        ctx.hulls.append([(x + p, -w + q, z) for p in (-.10, .10) for q in (-.10, .10) for z in (0, 2.50)])
    T(b, .0, L4, 2.485, 2.722, w - .09, w + .09, TIMBER, s("li"), "u", FR, r=.012, checks=2)
    for k in range(6): x = (k + .5) * L4 / 6; T(b, x - .045, x + .045, 2.7225, 2.866, w - .14, w + .135, TIMBER, s("be", k), "w", FR, r=.010)
    boards(b, (A([0, -AD - .012, 0]), FR[1]), .0, L4, 2.868, HS, -.022, .0, "u", s("fa"), .12, .14); bx(b, FR, 0, L4, 2.8685, HS - .001, AD - .305, AD - .012, TIMBER, 5, r=0, grime=.8)
    footed(b); return arcade_done(ctx, "Arcade slice, 4.00 m, for any V4 shop front: two chamfered posts on stone feet with curved braces, a heavy lintel and beam ends that show under the edge of the floor. Posts at 1.00 and 3.00 m.", dict(at=(1.0, -AD + .15, 2.2), az=-60, pitch=-2, dist=2.4))

# ---------------------------------------------------------------- tools for the walls of the repair kiosks (from Batch_029)
def tool_row(b, f, seed, kind):
    """Hand tools on pegs in the frame f (u right, v up, w out of the board)."""
    s = Sd(seed); P = lambda u, v, w=0.: P3(f, u, v, w); n = f[1][:, 2]
    if kind == 0:
        T(b, -.26, .26, 1.545, 1.590, 0, .018, TIMBER, s("r"), "u", f); flat(b, f, [(-.225, .93), (-.175, .93), (-.095, 1.40), (-.225, 1.40)], .022, .003, IRON, 5); T(b, -.235, -.085, 1.39, 1.50, .010, .030, TIMBER, s("h"), "v", f, r=.010); rod(b, P(-.16, 1.52, .0), P(-.16, 1.52, .035), .005, IRON, 5, 7); tube(b, [P(-.16 + .026 * math.sin(q), 1.505 + .026 * math.cos(q) - .006, .026) for q in lin(0, 2 * math.pi, 13)[:-1]], .003, ROPE, 5, 5, closed=True)          # hand saw
        lathe(b, [(0, 0), (.013, 0), (.016, .05), (.011, .16), (.012, .30), (0, .30)], P(.03, 1.14, .026), f[1][:, 1], 9, TIMBER, 6, along=True, ref=f[1][:, 0]); bx(b, f, -.035, .095, 1.43, 1.468, .008, .044, IRON, 7, r=.004); [rod(b, P(u, 1.424, .0), P(u, 1.424, .050), .005, IRON, 5, 7) for u in (.006, .054)]          # hammer
        lathe(b, [(0, 0), (.013, 0), (.015, .05), (.012, .22), (0, .22)], P(.19, 1.12, .030), f[1][:, 1], 9, TIMBER, 8, along=True, ref=f[1][:, 0]); lathe(b, [(0, -.075), (.040, -.075), (.044, -.06), (.044, .06), (.040, .075), (0, .075)], P(.19, 1.375, .046), f[1][:, 0], 14, TIMBER, 9, along=True, ref=f[1][:, 1]); [rod(b, P(u, 1.326, .0), P(u, 1.326, .055), .005, IRON, 5, 7) for u in (.165, .215)]          # mallet
    else:
        for z in (1.14, 1.34): T(b, -.27, .09, z, z + .030, 0, .050, TIMBER, s("r", z), "u", f)
        for k, u in enumerate((-.23, -.165, -.10, -.035, .03)): L_ = .15 + .015 * (k % 3); lathe(b, [(0, 0), (.009, 0), (.014, .03), (.012, .07), (.015, .105), (0, .110)], P(u, 1.365, .026), f[1][:, 1], 9, TIMBER, k + 3, along=True, ref=f[1][:, 0]); bx(b, f, u - .007 - .002 * k, u + .007 + .002 * k, 1.365 - L_ - .05, 1.367, .023, .029, IRON, k, "v", r=.001)          # chisels
        bx(b, f, .14, .17, 1.12, 1.52, .004, .022, TIMBER, s("sq"), "v", r=.003); bx(b, f, .168, .32, 1.480, 1.515, .010, .014, IRON, 5, r=.001); rod(b, P(.20, 1.47, 0), P(.20, 1.47, .03), .005, IRON, 5, 7)          # square
        T(b, -.27, .30, 1.60, 1.640, 0, .018, TIMBER, s("r2"), "u", f); [rod(b, P(u, 1.62, 0), P(u, 1.62, .05), .005, TIMBER, 5, 7) for u in (-.2, -.05, .1, .25)]; tube(b, [P(-.05 + .055 * math.sin(q), 1.555 + .062 * math.cos(q), .032 + .004 * math.sin(3 * q)) for q in lin(0, 2 * math.pi, 19)[:-1]], .007, ROPE, 6, 5, closed=True)
def wheel_wall(b, f, seed):
    """Hand wheels, a coil of rope and wrenches on the right half of the tool wall."""
    P = lambda u, v, w: P3(f, u, v, w); n = f[1][:, 2]; [hand_wheel(b, P(u, v, .040), R, n, seed % 99 + k, R * .085, 5, m, R * .20) for k, (u, v, R, m) in enumerate(((.76, 1.76, .155, GIRON), (1.12, 1.82, .105, IRON), (1.12, 1.52, .130, GIRON)))]; [rod(b, P(u, v, 0), P(u, v, .055), .008, IRON, 5, 8) for u, v in ((.76, 1.76), (1.12, 1.82), (1.12, 1.52))]
    tube(b, [P(1.48 + (.115 + .008 * math.sin(3 * q)) * math.sin(q), 1.70 + .155 * math.cos(q), .020 + .010 * (q / 6.283)) for q in lin(0, 6 * math.pi, 49)], .0105, ROPE, 6, 6); rod(b, P(1.48, 1.835, 0), P(1.48, 1.835, .06), .006, IRON, 5, 7)
    for k, (u, L_) in enumerate(((.66, .30), (.74, .25), (.82, .20))): T(b, u - .010, u + .010, 1.52 - L_, 1.52, .004, .012, IRON, 5 + k, "v", f, r=.002); ringplate(b, mv(f, u=u, v=1.535, w=.014), [(.026 * math.cos(q), .026 * math.sin(q)) for q in lin(0, 2 * math.pi, 13)[:-1]], [(.014 * math.cos(q), .014 * math.sin(q)) for q in lin(0, 2 * math.pi, 13)[:-1]], .012, IRON, 6 + k); rod(b, P(u, 1.545, 0), P(u, 1.545, .024), .004, IRON, 5, 6)

# ---------------------------------------------------------------- parts of the harbour fronts: rain roof with gutter, lapped boards, storm shutters, rope net
def smooth(P, n=2, closed=False):
    """Corner cutting for ropes."""
    P = A(P, float)
    for _ in range(n): Q = np.roll(P, -1, 0) if closed else P[1:]; R_ = P if closed else P[:-1]; M_ = np.stack([R_ * .75 + Q * .25, R_ * .25 + Q * .75], 1).reshape(-1, P.shape[1]); P = M_ if closed else np.vstack([P[:1], M_[1:-1], P[-1:]])
    return P
def rainroof(ctx, s, kind, xs, L=L5, mat=BLEACH, down=None, lead=SHEETCU, brace=.40):
    """Pent roof over the whole bay (wall edge 2.90 m, eave 2.42 m, 1.05 m deep) with gutter; down = x of the downpipe."""
    e = .022 if kind == "clay" else .012; pent(ctx, e, L - e, 2.90, 2.42, 1.05, kind, s("rf"), xs, mat, .070, brace, moss=.30, lead=lead); gutter(ctx, (.004, -1.175, 2.335), (L - .004, -1.175, 2.335), [((down - .004) / (L - .008), (down, -.055, 0.))] if down else (), ZS)
def lapped(b, f, u0, u1, v0, v1, seed, mat=BLEACH, h=.15, new=None, share=0., w=.0, t=.020, cut=()):
    """Horizontal weatherboards, each one over the next lower. cut = [(u0, u1, v0, v1)] openings that are left free. new, share = replaced boards."""
    n = max(1, round((v1 - v0) / h)); h = (v1 - v0) / n; r = np.random.default_rng(seed)
    for j in range(n):
        z0, z1 = v0 + j * h, v0 + (j + 1) * h; X = [(u0, u1)]
        for a, c, d, e in cut:
            if d < z1 - .004 and e > z0 + .004: X = [q for x0, x1 in X for q in ((x0, min(x1, a)), (max(x0, c), x1)) if q[1] - q[0] > .01]
        for i, (x0, x1) in enumerate(X):
            xs = np.r_[x0, x0 + np.cumsum(split_len(x1 - x0, 1.1, 2.3, r))] if x1 - x0 > 2.4 else np.r_[x0, x1]
            for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])):
                m = new if new and r.random() < share else mat; q = [(0, z0 - .014), (t + .012, z0 - .014), (t + .012, z0 - .002), (t * .55, z1), (0, z1)]; Q = [[P3(f, u, v, w + d) for d, v in q] for u in (a + .0012, c - .0012)]; T_ = TILE_M[m]; V = A(Q[0] + Q[1]); F = [(0, 1, 6, 5), (1, 2, 7, 6), (2, 3, 8, 7), (3, 4, 9, 8)]; F = A([g[::-1] for g in F]); o = r.random(2); vv = [0, .03, .045, .045 + h, .05 + h]; U = A([(e, vv[p]) for e in (a, c) for p in range(5)]) / T_ + o; g_ = .35 + .5 * r.random()
                C = np.zeros((10, 4)); C[:, 2] = [g_, .9, .8, g_ * .7, .9] * 2; C[:, 3] = r.random(); b.add(V, F, U[F], C, m); [b.add(V, A([e]), (U[A([e])]), C, m) for e in ((0, 4, 3, 2), (0, 2, 1, 1), (5, 7, 8, 9), (5, 6, 7, 7)) if len(set(e)) == 4]; [b.add(V, A([e]), U[A([e])], C, m) for e in ((0, 2, 1), (5, 6, 7))]
def rope_net(b, f, u0, u1, v0, v1, p, seed, w=.02, sag=.03, r=.0042, mat=ROPE):
    """Knotted net on the plane f with a rope round the edge."""
    g = np.random.default_rng(seed); n, m = max(2, round((u1 - u0) / p)), max(2, round((v1 - v0) / p)); X, Y = lin(u0, u1, n + 1), lin(v0, v1, m + 1); bul = lambda u, v: w + sag * math.sin(math.pi * (u - u0) / (u1 - u0)) * math.sin(math.pi * (v - v0) / (v1 - v0)); J = np.zeros((n + 1, m + 1, 2))
    for i in range(n + 1):
        for j in range(m + 1): e = 0 < i < n and 0 < j < m; J[i, j] = (X[i] + e * g.uniform(-.12, .12) * p, Y[j] - .06 * p * math.sin(math.pi * i / n) * 2 * (0 < j < m) + e * g.uniform(-.1, .1) * p)
    P = lambda i, j: P3(f, *J[i, j], bul(*J[i, j])); [tube(b, [P(i, j) for j in range(m + 1)], r, mat, 5, seed % 97 + i, caps=False) for i in range(1, n)]; [tube(b, [P(i, j) for i in range(n + 1)], r, mat, 5, seed % 89 + j, caps=False) for j in range(1, m)]; [blob(b, P(i, j), (r * 2.1, r * 1.8, r * 2.1), mat, seed % 71 + i, 1, .1) for i in range(1, n) for j in range(1, m)]
    q = [P3(f, u, v, w) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]; tube(b, smooth(q, 2, True), r * 1.8, mat, 7, seed % 83, closed=True)
def coil(b, c, axis, R_, seed, turns=3, r=.011, mat=ROPE): B_ = basis(axis); tube(b, [A(c, float) + B_ @ A([(R_ + .006 * math.sin(3 * q)) * math.cos(q), (R_ + .006 * math.sin(3 * q)) * math.sin(q) * 1.12, r * 1.6 * (q / 6.283)]) for q in lin(0, turns * 2 * math.pi, turns * 20 + 1)], r, mat, 6, seed)
def storm_leaf(ctx, W_, H, mat, seed, sg=1, z0=.0, t=.036, cu=.16, note="", cross=False, pivot=None, **kw):
    """Storm shutter: upright boards, ledges, copper drip edge at the foot, strap hinges. Hinge line x = y = 0, outside at y = 0."""
    b = ctx.b; s = Sd(seed); f = LF; u = leaf_uv(sg); cut_planks(b, f, *u(.003, W_ - .001), z0, lambda q: H, -t, 0, s("p"), .11, .17, mat=mat, checks=0); core_sheet(b, f, *u(.006, W_ - .004), z0 + .004, H - .004, -t / 2, mat); zs = (z0 + (H - z0) * .16, z0 + (H - z0) * .84)
    strap(b, f, sg, W_ * .70, zs, s("st") % 99); [T(b, *u(.05, W_ - .05), z - .045, z + .045, -t - .024, -t + .001, mat, s("lg", z), "u", f) for z in zs]
    if cu: sheet(b, f, *u(.003, W_ - .001), z0 + .001, z0 + cu, .0012, SHEETCU, s("cu"), 4, 3, .0015); [dnail(b, P3(f, sg * x, z0 + cu - .018, .004), f[1][:, 2], .005, 5, ) for x in lin(.03, W_ - .03, 5)]
    if cross: ts(b, P3(f, sg * .10, zs[0] + .05, -t - .012), P3(f, sg * (W_ - .10), zs[1] - .05, -t - .012), .085, .022, mat, s("br"), up=f[1][:, 2], checks=0)
    ctx.hbox(*u(0, W_), -.004, t + .024, z0, H)
