"""Spring grotto after the concept picture: overhanging rock with the cave, white torrent, deep clear pool with sunken boulders, three-arched front as a piece of its own.

Common frame of the five pieces: x runs along the rock face, the rock lies towards +y, the pool towards -y; z = 0 is the floor of the gallery. Water at z = WL = -0.60; the outlet at y = YO is the ordinary
rill section (Batch_033), 0.46 m lower than the gallery. The arcade stands with its own origin at x = AX; its gallery and main are those of ORRA-1153_SpringHouse_ThreeArches, so the platform bays of Batch_073 go on from it."""
from go_base import *
from go_wall import pn3
from geo_kit import moss_mat, hairs, strand, smin, smax, TUFA, MOSS
from geo_tint import tint_instance
from civ_iron import ibar, GIRON, flange, wheel
from cs_green import fernbush
from orra_vault import lining
SG_CX = 2.5; SG_SP = 1.35; SG_A = ((1.48, .36), (2.5, .42), (3.52, .36)); SG_PC, SG_PR = 1.50, 1.72
WL, ZOUT, YO, AX, CX = -.60, -.46, -12., 1.9, -3.1          # water level, bank grade at the outlet, outlet line, origin of the arcade, middle of the cave

def arcade(seed):
    """Three arches on two columns under a round gable, gallery of planks on green iron, stub of the main with its valve (right half of the spring house of Batch_033, back wall included)."""
    b = PBuf(); g = np.random.default_rng(1153); H = []
    # arcade: two columns, three arches, a round-headed gable
    u = frame((0, 0, 0), (0, -1, 0)); cl_a = [tangent_clip(x, SG_SP, r + .19) for x, r in SG_A]
    def clip(p):
        for c in cl_a:
            p = c(p) if p is not None and len(p) > 2 else None
            if p is None: return None
        c = poly_centroid(p); d = c - (SG_CX, SG_PC); L = np.hypot(*d); n = d / max(L, 1e-6); return clip_poly(p, n, A([SG_CX, SG_PC]) @ n + SG_PR) if L > .5 * SG_PR else p
    wall_face(b, u, courses(3.2, [.22, .24, .21, .23, .22, .24, .23, .22], .34, .66, 11631, 0, SG_SP, False, SG_CX - 1.6), depth=.20, joint=.010, clip=clip, rr=.016, dome=.007, amp=.006, chips=.012, spacing=.07, moss=.45, back=False)
    for k, (x, r) in enumerate(SG_A): arch_ring(b, u, x, SG_SP, r, r + .20, 0., math.pi, 9 if k == 1 else 7, .20 + .005 * k, key_seed(11632, k), proud=.03, grid=.045, moss=.2); lining(b, x, SG_SP, r, 0., math.pi, .184, .62, key_seed(11633, k), 10 if k == 1 else 8, lo=.18, hi=.30, shift=.10, least=.06, front=(-.021, None, .20), ring=.08, moss=.4)
    a0 = math.acos(1.6 / SG_PR); arch_ring(b, u, SG_CX, SG_PC, SG_PR - .01, SG_PR + .17, a0, math.pi - a0, 15, .46, 11634, proud=.07, grid=.055, moss=.55); th = np.linspace(a0 + .22, math.pi - a0 - .22, 15); prism(b, np.c_[SG_CX + SG_PR * .97 * np.cos(th), SG_PC + SG_PR * .97 * np.sin(th)], (A([0, .12, 0]), u[1]), .34, GRIT, 7, grime=.9); tq = np.linspace(a0, math.pi - a0, 25); [prism(b, A([(SG_CX + r_ * math.cos(q), SG_PC + r_ * math.sin(q)) for r_, q in ((SG_PR - .06, q0), (SG_PR + .150, q0), (SG_PR + .150, q1), (SG_PR - .06, q1))]), (A([0, .04, 0]), u[1]), .32, GRIT, 7, grime=.9) for q0, q1 in zip(tq[:-1], tq[1:])]      # mortar behind the open joints of the gable ring
    for x, w, a_, c_ in ((1.00, .18, 0., .16), (1.96, .16, .16, .16), (3.04, .16, .16, .16), (4.00, .18, .16, 0.)): prism(b, A([(x - w / 2, SG_SP), (x + w / 2, SG_SP), (x + w / 2 + c_, SG_SP + .75), (x - w / 2 - a_, SG_SP + .75)]), (A([0, .12, 0]), u[1]), .34, GRIT, 8, grime=.9)
    for x in (1.96, 3.04):
        lathe(b, [(.0, .0), (.155, .0), (.155, .05), (.13, .075), (.145, .10), (.13, .125), (.105, .145), (.100, .6), (.090, 1.10), (.105, 1.115), (.108, 1.14), (.095, 1.155), (.125, 1.22), (.13, 1.24), (.0, 1.24)], (x, .15, 0), (0, 0, 1), 26, LIME, key_seed(11635, x), closed=False, moss=.3); block(b, (.29, .34, .105), (x, .17, 1.297), np.eye(3), LIME, key_seed(11636, x), r=.014, step=.07, amp=.003, chips=.008, moss=.2); block(b, (.22, .28, 1.352), (x, .48, .676), np.eye(3), SHORE, key_seed(11637, x), r=.02, step=.14, amp=.008, chips=.01, moss=.3); H.append(box_hull(x - .14, x + .14, 0, .62, 0, 1.35))
    for x in (1.01, 3.99):
        for k, (z0, z1) in enumerate(((0, .42), (.42, .80), (.80, 1.24))): block(b, (.23, .60, z1 - z0 - .008), (x, .30, (z0 + z1) / 2), np.eye(3), LIME, key_seed(11638, x, k), r=.018, step=.09, amp=.006, chips=.014, moss=.4)
        block(b, (.30, .66, .105), (x, .30, 1.297), np.eye(3), LIME, key_seed(11639, x), r=.014, step=.08, amp=.003, chips=.008, moss=.2); H.append(box_hull(x - .13, x + .13, 0, .6, 0, 1.35))
    wall_face(b, frame((0, 1.02, 0), (0, -1, 0)), courses(3.3, [.36, .34, .38, .36, .4], .4, .8, 11640, 0, 0., False, SG_CX - 1.65), depth=.10, joint=.014, rr=.014, dome=.008, amp=.008, chips=.01, spacing=.16, wet=.6, moss=.7, back=False); prism(b, rect(.8, 4.2, -.1, 2.05), (A([0, 1.10, 0]), u[1]), .06, GRIT, 9, grime=1.); H += [box_hull(.8, 4.2, .95, 1.3, 0, 2.2), box_hull(.85, 4.15, 0, .5, 1.95, 3.2)]
    lathe(b, [(.0, -.02), (.365, -.02), (.36, .040), (.335, .055), (.30, .045), (.29, .0), (.25, .0), (.235, .030), (.20, .045), (.0, .045)], (SG_CX, -.022, 2.52), (0, -1, 0), 44, LIME, 11641, closed=False, moss=.2)                                                    # plain boss: a place for an emblem
    # timber gallery on green iron over the pool edge
    yb0, yb1, x0, x1 = -1.42, -.03, .55, 4.98; n = 33; w = (x1 - x0) / n
    for i in range(n): xm = x0 + w * (i + .5); beam(b, (xm, yb0 + g.uniform(-.012, .012), -.022 + g.uniform(-.002, .002)), (xm, yb1, -.022), w - .009, .044, seed=key_seed(11642, i), chips=.006, amp=.002, step=(.30, .065, .05), wet=.35, moss=.15, grime=.6)
    for y in (yb0 + .12, -.62, yb1 - .06): ibar(b, A([(x0 + .02, y, -.115), ((x0 + x1) / 2, y, -.115), (x1 - .02, y, -.115)]), (0, 1, 0), .14, .09, 11643, .010, .012, GIRON)
    for x in (.75, 2.1, 3.45, 4.8): tube(b, [(x, yb0 + .12, -2.15), (x, yb0 + .12, -.18)], .050, GIRON, 14, key_seed(11644, x), wet=.6, moss=.3); lathe(b, [(0, 0), (.085, 0), (.085, .02), (.05, .035), (0, .035)], (x, yb0 + .12, -.20), (0, 0, 1), 16, GIRON, key_seed(11645, x), closed=False)
    xs = np.linspace(x0 + .06, x1 - .06, 5)
    for x in xs: lathe(b, [(0, 0), (.052, 0), (.052, .012), (.026, .022), (.0215, .05), (.0215, .46), (.034, .485), (.034, .515), (.0215, .54), (.0215, .90), (.038, .93), (.043, .955), (.038, .985), (.018, 1.0), (0, 1.002)], (x, yb0 + .05, 0), (0, 0, 1), 16, GIRON, key_seed(11646, x), closed=False)
    for z in (.50, .955): tube(b, [(xs[0], yb0 + .05, z), (xs[2], yb0 + .05, z), (xs[-1], yb0 + .05, z)], .018, GIRON, 12, key_seed(11647, z), grime=.5); tube(b, [(xs[0], yb0 + .05, z), (xs[0], -.55, z)], .018, GIRON, 12, key_seed(11648, z), grime=.5)
    lathe(b, [(0, 0), (.052, 0), (.052, .012), (.026, .022), (.0215, .05), (.0215, .46), (.034, .485), (.034, .515), (.0215, .54), (.0215, .90), (.038, .93), (.043, .955), (.038, .985), (.018, 1.0), (0, 1.002)], (xs[0], -.55, 0), (0, 0, 1), 16, GIRON, 11649, closed=False); H += [box_hull(x0, x1, yb0, yb1, -.19, 0), box_hull(x0, x1, yb0 + .02, yb0 + .08, 0, 1.0), box_hull(x0 + .03, x0 + .09, yb0, -.52, 0, 1.0)]
    # flanged main out of the right-hand arch, with a valve wheel
    zp, yp, R_ = .66, -.32, .185; t = np.linspace(0, np.pi / 2, 9); pts = [(3.52, .98, zp), (3.52, yp + .32, zp)] + [(3.84 - .32 * math.cos(a), yp + .32 - .32 * math.sin(a), zp) for a in t[1:-1]] + [(3.84, yp, zp), (4.98, yp, zp)]; tube(b, A(pts), R_, GIRON, 26, 11650, caps=False, grime=.6); [flange(b, p, n_, R_, key_seed(11651, i), GIRON, 10) for i, (p, n_) in enumerate((((3.52, .10, zp), (0, 1, 0)), ((3.52, .10, zp), (0, -1, 0)), ((4.02, yp, zp), (1, 0, 0)), ((4.02, yp, zp), (-1, 0, 0)), ((4.98, yp, zp), (1, 0, 0))))]
    lathe(b, [(0, 0), (.125, 0), (.125, .02), (.075, .035), (.065, .10), (.10, .12), (.10, .145), (.045, .165), (.040, .20), (.016, .21), (.016, .33), (0, .33)], (4.50, yp, zp + R_ - .02), (0, 0, 1), 22, GIRON, 11652, closed=False); wheel(b, (4.50, yp, zp + R_ + .27), (0, 0, 1), .17, 11653, 5, BRASS, .010, .024)
    for x in (4.24, 4.80): beam(b, (x, yp, 0.), (x, yp, zp - R_ - .01), .06, .20, mat=GIRON, seed=key_seed(11654, x), step=(.1, .05, .06), amp=.001); tube(b, [(x, yp + (R_ + .012) * math.cos(a), zp + (R_ + .012) * math.sin(a)) for a in np.linspace(-.5 * np.pi, 1.5 * np.pi, 25)], .012, IRON, 6, key_seed(11655, x))
    H += [box_hull(3.33, 3.71, yp - .2, 1., zp - R_, zp + R_), box_hull(3.33, 5., yp - .2, yp + .2, 0., zp + R_), box_hull(4.33, 4.67, yp - .17, yp + .17, zp, zp + .5)]
    zq = 2.02; prism(b, np.vstack([[[SG_CX + 1.60, zq]], np.c_[SG_CX + 1.66 * np.cos(th), SG_PC + 1.66 * np.sin(th)], [[SG_CX - 1.60, zq]]]), (A([0, .44, 0]), u[1]), .74, GRIT, 9, grime=1.)          # core over the back room, so the piece stands in front of any rock
    for s in (-1, 1): prism(b, rect(SG_CX + s * 1.60 - .10, SG_CX + s * 1.60 + .10, -.1, zq + .1), (A([0, .58, 0]), u[1]), .60, GRIT, 10 + s, grime=1.)
    prism(b, rect(.86, 4.14, -.40, -.02), (A([0, -.02, 0]), u[1]), 1.16, GRIT, 12, grime=1.); lay_slabs(b, [(ccw([(x0_, y0_), (x1_, y0_), (x1_, y1_), (x0_, y1_)]), key_seed(seed, "fl", i, j)) for i, (y0_, y1_) in enumerate(((-.02, .52), (.52, 1.0))) for j, (x0_, x1_) in enumerate(zip((.9, 1.6, 2.35, 3.2), (1.6, 2.35, 3.2, 4.1)))], z=0., thick=.05, joint=.012, moss=.5, wet=.5, chips=.01, amp=.004); H.append(box_hull(.86, 4.14, -.02, 1.0, -.40, 0.))
    for i, (x, z, l) in enumerate(((.95, 2.75, .30), (3.72, 3.05, .34), (4.05, 2.2, .26), (1.55, 3.2, .28))): fernbush(b, (x, -.02, z), key_seed(seed, "fe", i) % 99991, 5, l, 9, -math.pi / 2)
    return dict(buf=b, hulls=H, sharp=65., pivot="left end of the spring house front: origin on the front of the arcade at floor level, x along the front, the pool lies towards -Y; the middle arch stands at x = 2.5", connections=[("water_main", (4.98, yp, zp), (1, 0, 0)), ("gallery", (4.98, -.72, 0), (1, 0, 0)), ("back", (2.5, 1.18, 0), (0, 1, 0))],
        view=dict(az=-118, eye=1.9, ring=False, pitch=9, fill=.92, ground_z=-2.0), close=dict(at=(2.5, .1, 1.5), dist=4.2, az=-112, pitch=6),
        notes="The three-arched front of the spring house as a piece of its own, 3.8 m wide and 3.4 m high, with its small back room, a gallery of planks on green iron, a green pipe rail and the stub of the main with a valve wheel. Set it into a rock face or against a wall; the platform bays of Batch_073 go on at x = 4.98. The posts of the gallery reach 2.15 m down into the water. The boss in the gable is left plain.")

# ------------------------------------------------------------------------------- the rock
GOLDLIME = tint_instance(LIME, "Golden", (.98, .80, .56), False); OCHLIME = tint_instance(LIME, "Ochre", (1.02, .66, .34), False)                             # iron-stained limestone of the concept picture
MASS = ((-3.2, 1.0, 4.1, 4.3, 3.7, 1.95), (-5.6, 1.5, 3.7, 2.7, 3.3, 1.9), (-1.0, 1.7, 4.5, 2.7, 3.4, 1.9), (-2.9, -.7, 3.3, 2.0, 1.9, 1.25), (-7.7, 4.0, 1.0, 2.2, 3.6, 4.0), (-6.9, 2.0, .1, 1.5, 2.0, 2.6), (0., 7.4, 1.6, 9.2, 4.4, 4.9), (1.0, 3.3, .8, 1.75, 3.2, 3.7),
        (4.5, 4.1, 3.6, 3.7, 3.7, 2.4), (2.4, 3.2, 3.2, 1.9, 2.9, 2.5), (7.5, 4.0, .2, 2.2, 3.6, 3.4), (6.9, 2.7, -.6, 1.4, 2.0, 2.2), (4.4, 4.0, -.8, 4.6, 3.7, 2.6), (-3.4, 3.0, 5.4, 2.6, 2.6, 1.0))
LIPZ = lambda x: 2.05 + .30 * math.sin(x * 1.1 + .5) - .10 * x
def _nz(X, Y, Z, f, seed, o=3): P = np.stack([np.broadcast_to(q, np.broadcast_shapes(X.shape, Y.shape, Z.shape)).ravel() for q in (X, Y, Z)], 1); return fbm3(P * f + 3.1, seed, o).reshape(np.broadcast_shapes(X.shape, Y.shape, Z.shape))
def scoops():
    """Wide shallow hollows along the bedding, in groups that run into each other: (x, y, z, rx, rz, depth)."""
    g = np.random.default_rng(9103); out = []
    for cx, cz, n, sp in ((-4.8, 4.2, 9, 1.0), (-2.4, 3.6, 11, 1.1), (-.6, 4.7, 7, .8), (-6.6, 3.0, 5, .7), (2.0, 3.9, 6, .7), (7.2, 1.7, 5, .6)):
        for _ in range(n): r = .16 + .62 * g.random() ** 1.7; out.append((cx + g.normal(0, sp), cz + .45 * g.normal(0, sp), r * g.uniform(1.0, 1.7), r * g.uniform(.45, .8), r))
    return out
def blocks(X, Y, Z, sets, seed, amp, crack, w):
    """Broken rock: three sets of joints cut it into angular blocks, and every block stands a little further out or back than its neighbours. sets = (direction, spacing); positive = back into the rock."""
    qs = []; c = 0.
    for i, (n, sp) in enumerate(sets):
        q = (n[0] * X + n[1] * Y + n[2] * Z) / sp + w * _nz(X, Y, Z, .45 / sp, seed + i, 2) + i * .37; r = np.round(q); e = np.abs(np.abs(q - r) - .5) * sp; c = np.maximum(c, np.exp(-(e / crack) ** 1.5)); qs.append(r)
    h = np.sin(qs[0] * 12.9898 + qs[1] * 78.233 + qs[2] * 37.719 + seed) * 43758.5453; h = h - np.floor(h); h2 = np.sin(qs[0] * 39.35 + qs[2] * 11.135 + seed * .7) * 24634.63; h2 = h2 - np.floor(h2)
    return amp * (1.0 * (h - .5) + .7 * (h2 - .5)) + crack * 1.9 * c * np.clip(.5 + .9 * _nz(X, Y, Z, .6, seed + 9, 1), 0, 1)
BIG = (((.90, .30, .22), 2.3), ((-.30, .93, .10), 1.9), ((.14, -.20, .97), 1.05)); SMALL = (((.80, -.45, .25), .78), ((.35, .88, -.20), .70), ((-.10, .16, .98), .46))
def rock_field(X, Y, Z):
    sh = np.broadcast_shapes(X.shape, Y.shape, Z.shape); w1, w2 = _nz(X, Y, Z, .34, 9104, 2), _nz(X, Y, Z, .36, 9105, 2); xw, yw, zw = X + .75 * w1, Y + .75 * w2, Z + .45 * w1 - .35 * w2; f = None
    for cx, cy, cz, rx, ry, rz in MASS: d = ((np.abs((xw - cx) / rx) ** 2.5 + np.abs((yw - cy) / ry) ** 2.5 + np.abs((zw - cz) / rz) ** 2.5) ** .4 - 1) * min(rx, ry, rz) * .85; f = d if f is None else smin(f, d, .55)
    cave = ((np.abs((xw + 3.05) / 3.3) ** 2.4 + np.abs((yw - 1.0) / 4.2) ** 2.4 + np.abs((zw + .9) / 3.0) ** 2.4) ** (1 / 2.4) - 1) * 2.6; f = smax(f, -cave, .35); f = f + .22 * _nz(X, Y, Z, .75, 9106, 3) - .20 * (.35 - np.abs(_nz(X, Y, Z * 1.4, 1.1, 9107, 3))) + blocks(X, Y, Z, BIG, 9150, .62, .085, .24) + blocks(X, Y, Z, SMALL, 9170, .20, .05, .30) * np.clip(.55 + 1.2 * _nz(X, Y, Z, .35, 9190, 1), 0, 1)
    lay = Z + .16 * X + .30 * w2 + .10 * _nz(X, Y, Z, .9, 9108, 2)                                                    # bedding: broken ledges, each course stands a little out or back
    for z0, a, h in ((-.7, .16, .10), (.55, .22, .12), (1.45, .10, .09), (2.75, .26, .13), (3.7, .20, .11), (4.75, .24, .12), (5.6, .14, .10)): f = f + a * np.exp(-np.abs((lay - z0) / h) ** 1.5) * np.clip(.35 + 1.5 * _nz(X, Y, Z * .3, .8, 9120 + int(z0 * 10), 2), 0, 1)
    for n, c, a, h, sd in (((.86, .28, .42), -5.0, .34, .10, 1), ((.80, -.30, -.52), -2.6, .40, .11, 2), ((.92, .2, .30), 1.0, .36, .10, 3), ((.70, .1, .70), 4.6, .22, .08, 4), ((.95, -.1, -.25), 6.4, .30, .10, 5)): q = (n[0] * X + n[1] * Y + n[2] * Z) - c + .35 * _nz(X, Y, Z, .7, 9130 + sd, 2); f = f + a * np.exp(-np.abs(q / h) ** 1.4)      # steep open joints
    f = np.minimum(f, np.maximum(np.maximum(np.abs(X) - 8.3 - .5 * w1, 4.45 + .30 * w2 + .22 * _nz(X, Y, Z, 1.1, 9140, 2) - Y), Z - 4.6))                  # solid back behind the joints and the cave
    f = np.array(np.broadcast_to(f, sh)); xs, ys, zs = X[:, 0, 0], Y[0, :, 0], Z[0, 0, :]
    for x, z, rx, rz, dp in scoops()[::2]:
        i, k = np.searchsorted(xs, x), np.searchsorted(zs, z); col_ = np.flatnonzero(f[min(i, len(xs) - 1), :, min(k, len(zs) - 1)] < 0)
        if not len(col_): continue
        y = ys[col_[0]] + .10 * dp; I, J, K = [slice(*np.searchsorted(q, (c - 1.7 * r, c + 1.7 * r))) for q, c, r in ((xs, x, rx), (ys, y, .7 * dp), (zs, z, rz))]; e = (1 - np.sqrt(((xs[I][:, None, None] - x) / rx) ** 2 + ((ys[J][None, :, None] - y) / (.7 * dp)) ** 2 + ((zs[K][None, None, :] - z) / rz) ** 2)) * rz; f[I, J, K] = smax(f[I, J, K], e, .16)
    u = X - AX - SG_CX; zt = SG_PC + np.sqrt(np.clip(1.86 ** 2 - u ** 2, 0, None)); wall = np.maximum(np.maximum(np.abs(u) - 2.25 - .3 * _nz(X, Y, Z, .8, 9110, 2), Z - 4.15 - .45 * _nz(X, Y, Z * .2, .55, 9111, 2)), .02 - Y); f = np.minimum(f, np.maximum(wall, Y - 4.) + .14 * _nz(X, Y, Z, 1.2, 9109, 2) + blocks(X, Y, Z, SMALL, 9170, .30, .06, .30)); f = np.maximum(f, np.minimum(np.minimum(1.74 - np.abs(u), zt - Z), 1.12 - Y)); f = np.maximum(f, np.minimum(np.minimum(1.9 - np.abs(u), 3.5 - Z), .10 - Y))          # niche for the arcade
    return np.maximum(np.maximum(f, np.maximum(Y - 5.6, -2.35 - Z)), np.abs(X) - 9.4)
def unlip(q):
    """Points where the faces around them cancel out, and the corners of faces twisted into a bow tie, have no usable normal: they go to the middle of their neighbours."""
    for _ in range(6):
        V, F = q.V[-1], q.F[-1] - (q.n - len(q.V[-1])) * (q.F[-1] >= 0); F = np.where(F < 0, F[:, :1], F); n = np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]]); n = n / np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]; s, c = np.zeros_like(V), np.zeros(len(V)); [(np.add.at(s, F[:, i], n), np.add.at(c, F[:, i], 1)) for i in range(4)]
        bad = (np.linalg.norm(s, axis=1) < .35 * c) & (V[:, 2] > -2.3) & (V[:, 1] < 5.55); cr = lambda a, b, c: np.cross(V[F[:, b]] - V[F[:, a]], V[F[:, c]] - V[F[:, a]]); tw = ((cr(0, 1, 2) * cr(0, 2, 3)).sum(1) < 0) & ((cr(0, 1, 3) * cr(1, 2, 3)).sum(1) < 0); t_ = np.zeros(len(V), bool); t_[F[tw].ravel()] = True; bad |= t_ & (V[:, 2] > -2.3) & (V[:, 1] < 5.55); m, k = np.zeros_like(V), np.zeros(len(V)); [(np.add.at(m, F[:, i], V[F[:, j]]), np.add.at(k, F[:, i], 1)) for i in range(4) for j in ((i + 1) % 4, (i + 3) % 4)]
        if not bad.any(): break
        V[bad] = m[bad] / k[bad][:, None]
def tidy(q, eps=2e-4):
    """Corners cut on to the same spot by the flat back and base become one point; faces that have no area left after that are dropped."""
    V, F, U, M, o = q.V[-1], q.F[-1], q.U[-1], q.M[-1], q.n - len(q.V[-1]); r = np.round(V / eps).astype(np.int64); _, first, inv = np.unique(r, axis=0, return_index=True, return_inverse=True); inv = first[inv.ravel()]; tri = F[:, 3] < 0; G = np.where(F < 0, -1, inv[np.maximum(F - o, 0)]); G[tri, 3] = G[tri, 0]; U = U.copy(); U[tri, 3] = U[tri, 0]
    for i in range(4):                                                                       # roll the doubled corner to the last place
        d = (G[:, i] == G[:, (i + 1) % 4]) & (G[:, 3] != G[:, 0]); k = np.flatnonzero(d); ix = (np.arange(4) + i + 1) % 4; G[k], U[k] = G[k][:, ix], U[k][:, ix]
    t = G[:, 3] == G[:, 0]; t |= G[:, 3] == G[:, 2]; X4 = V[G]; X4[t, 3] = X4[t, 0]; ar = np.linalg.norm(np.cross(X4[:, 2] - X4[:, 0], X4[:, 3] - X4[:, 1]), axis=1); ar[t] = np.linalg.norm(np.cross(X4[t, 1] - X4[t, 0], X4[t, 2] - X4[t, 0]), axis=1); keep = ar > 1e-7; G[t, 3] = -1; G, U, M = G[keep], U[keep], M[keep]
    use = np.unique(G[G >= 0]); new = np.full(len(V), -1); new[use] = np.arange(len(use)); q.V[-1], q.C[-1], q.F[-1], q.U[-1], q.M[-1] = V[use], q.C[-1][use], np.where(G < 0, -1, new[np.maximum(G, 0)] + o), U, M
    if hasattr(q, "N"): q.N[-1], q.W[-1] = q.N[-1][use], q.W[-1][use]
    q.n = o + len(use)
def overhang(seed):
    b = PBuf(); g = np.random.default_rng(seed); q = PBuf()
    def mats(c, n):
        m, m2 = pn3(c, .55, 9111, 3), pn3(c, 1.7, 9112, 3); t = np.where(pn3(c, .30, 9113, 2) + .30 * m2 + .16 * ss(2.2, 3.4, c[:, 2]) * ss(5.4, 4.4, c[:, 2]) * (c[:, 0] < 1.5) > .06, 3, 0); top = (n[:, 2] > .60) & (c[:, 2] > 3.4) & (m + .5 * m2 > -.22); moss = ((n[:, 2] > .30 - .25 * ss(1., -.4, c[:, 2])) & (m + .55 * m2 > .02)) | ((c[:, 2] < .9) & (n[:, 2] > -.2) & (m + .7 * m2 > .20)); return np.where(top, 2, np.where(moss, 1, t))
    def relief(V, N): return .060 * fbm3(V * 1.9, 9114, 4) + .035 * np.abs(noise3(V * 3.4, 9115)) + .014 * noise3(V * 8.5, 9116)
    def tone(V, N, cav, C): n = pn3(V, .9, 9117, 3); st = ss(.05, .5, n2(V[:, 0] * 2.6 + V[:, 1], V[:, 2] * .35, .8, 9118, 3)); cave = ss(2.2, .9, V[:, 2]) * ss(-1., .8, V[:, 1]) * (V[:, 0] < .6); C[:, 0] = np.clip(.05 + .55 * cave + .40 * st * (V[:, 2] < 2.6) + .20 * (N[:, 2] < -.5) + .5 * ss(-.1, -.7, V[:, 2]), 0, .85); C[:, 1] = np.clip(.10 + .55 * n + .25 * np.clip(N[:, 2], 0, 1), 0, 1); C[:, 2] = np.clip(C[:, 2] + .30 * st * (N[:, 2] < .4), 0, 1); C[:, 3] = .45 + .3 * pn3(V, .3, 9119, 1); return C
    V = rockmass(q, rock_field, (-9.6, -3.9, -2.55), (9.6, 5.8, 7.55), .10, [(1, 5.6), (2, -2.35)], (GOLDLIME, MOSS, GRASS, OCHLIME), mats, relief, tone, seed=9100, isle=.16); unlip(q); tidy(q); b.merge(q); rt = lambda x, y: float(V[np.hypot(V[:, 0] - x, V[:, 1] - y) < .10][:, 2].max(initial=-9.)); under = lambda x, y: float(V[(np.hypot(V[:, 0] - x, V[:, 1] - y) < .09) & (V[:, 2] > .9)][:, 2].min(initial=9.)); overhang.V = V
    LIP = []                                                                                 # where the moss curtains hang: middle of each stretch of the lip
    for x in np.arange(-6.6, -.1, .72):
        E = [min(u[:4]) for u in ([(under(x_, y), y) for y in np.arange(-3.6, 1.2, .1) if under(x_, y) < 4.3] for x_ in (x - .3, x - .1, x + .1, x + .3)) if u]
        if len(E) > 2: LIP.append((round(float(x), 2), round(float(np.median([e[1] for e in E])) - .06, 2), round(float(np.median([e[0] for e in E])) + .10, 2)))
    k = 0
    for i in range(900):                                                                     # ferns on ledges and round the niche
        x, y = g.uniform(-8.2, 8.2), g.uniform(-2.8, 2.6); z = rt(x, y)
        if z > .6 and k < 24 and (z < 4.9 or k % 3 == 0): k += 1; fernbush(b, (x, y, z - .03), key_seed(9123, i) % 99991, 6, g.uniform(.50, 1.0), 8)
    P = [(x, y, rt(x, y) - .02) for x, y in zip(g.uniform(-8.4, 8.4, 460), g.uniform(-1.6, 5.3, 460))]; tufts(b, [p for p in P if p[2] > 3.2], 9124, H=(.14, .42))
    def slab(x0, x1, y0, y1, z0, z1): P_ = V[(V[:, 0] > x0) & (V[:, 0] < x1) & (V[:, 1] > y0) & (V[:, 1] < y1) & (V[:, 2] > z0) & (V[:, 2] < z1)]; c = P_.mean(0); d = A([(a, e, h) for a in (-1, 0, 1) for e in (-1, 0, 1) for h in (-1, 0, 1) if a or e or h], float); return [tuple(P_[int((P_ @ q_).argmax())]) for q_ in d]
    H = [slab(-9.4, -6.2, .2, 5.7, -2.5, 5.4), slab(-6.4, .6, 3.9, 5.7, -2.5, 6.6), slab(-7., -3.4, -3.9, 3.9, 2.9, 6.6), slab(-3.4, .8, -3.9, 3.9, 2.9, 6.6), slab(-.2, 2.5, .2, 5.7, -2.5, 5.6), box_hull(AX + .8, AX + 4.2, 1.12, 5.5, -2.3, 4.6), slab(2.5, 6.4, .2, 5.7, 3.55, 6.2), slab(6.2, 9.4, .2, 5.7, -2.5, 4.4)]
    return dict(buf=b, hulls=H, sharp=65., pivot="common frame of the spring grotto: x along the rock face, rock towards +Y, z = 0 at the floor of the gallery; the cave opens at x = -6 to 0, the niche for the arcade is centred at x = 4.4", connections=[("arcade", (AX, 0, 0), (0, -1, 0)), ("cave floor", (CX, 1.2, 0), (0, -1, 0)), ("water_level", (0, 0, WL), (0, -1, 0))] + [("moss_%d" % (i + 1), p, (0, -1, 0)) for i, p in enumerate(LIP)],
        view=dict(ring=False, az=-104, pitch=7, fill=.90, ground_z=-2.3), close=dict(at=(-2.6, -2.2, 3.0), dist=5.8, az=-98, pitch=-6),
        notes="Overhanging spring limestone with iron-stained patches, 18 m wide, 9 m deep and 8.8 m high (6.4 m above the gallery floor): a nose of broken blocks with open joints and ledges hangs over a cave mouth 6 m wide; ferns and grass grow on the ledges. The points moss_1, moss_2 ... mark the lip: hang ORRA-1127_SpringGrotto_MossCurtain_2m and _1m there. On the right a niche takes the three-arched front. Back and underside are plain and closed; the back goes into a slope.")

# ------------------------------------------------------------------------------- white torrent
TR = A([(-4.1, 4.3, 1.02), (-3.9, 3.0, .98), (-3.5, 1.7, .62), (-3.2, .7, .48), (-2.8, -.4, -.02), (-2.45, -1.3, -.30), (-2.1, -2.3, -.66), (-1.8, -3.4, -1.55)])          # bed line of the torrent
TY = lambda y, k: np.interp(-np.asarray(y, float), -TR[:, 1], TR[:, k])
def half(y): return np.interp(-np.asarray(y, float), [-4.3, -1.7, 0., 2.3, 3.4], [.75, .95, 1.15, 1.75, 2.1])
def bedz(X, Y):
    """Floor of the torrent with ledges; outside the channel it rises to the banks of broken rock."""
    X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); s = Y + .22 * n2(X, Y, .9, 9201, 2); z = TY(s, 2); q = np.abs(X - TY(Y, 0)) / half(Y); return z + .11 * n2(X, Y, 1.6, 9202, 3) + .62 * ss(.80, 1.6, q) * ss(-2.9, -1.2, Y) + .25 * ss(1.5, 2.6, q) * ss(-1.5, .5, Y)
def bigs(b, items, zfn, seed, ob, pads=0., **k):
    """Weathered boulders; pads = share that carries a cushion of moss."""
    g = np.random.default_rng(key_seed(seed, "pads"))
    for i, (x, y, r) in enumerate(items):
        z = z_at(zfn, x, y); q = rock(b, x, y, z, r, key_seed(seed, i), heading=.5 * math.sin(i * 7.), whole=True, **dict(dict(facet=.55, amp=.20, moss=.3), **k)); ob.append((x, y, q[2], q[3])); rz = (q[2] - z) / (2 * (1 - k.get("sink", .30)))
        if g.random() < pads and r > .2: blob(b, (x + g.normal(0, .12 * r), y + g.normal(0, .10 * r), q[2] - .60 * rz), (r * g.uniform(.70, .86), r * g.uniform(.54, .68), rz * g.uniform(.66, .76)), MOSS, key_seed(seed, "pad", i), 3, amp=.34, freq=2.2, moss=.8, wet=.3, grime=.4)
def grid_hulls(z, xs, ys, lo, keep=lambda x, y: True): return [[(x, y, h) for x in (xa, xc) for y in (ya, yc) for h in (lo, max(lo + .05, z_at(z, x, y)))] for xa, xc in zip(xs[:-1], xs[1:]) for ya, yc in zip(ys[:-1], ys[1:]) if keep((xa + xc) / 2, (ya + yc) / 2)]
def torrent(seed):
    b = PBuf(); g = np.random.default_rng(seed); ob = []; ground(b, -6.7, .7, -3.4, 4.35, .11, bedz, (RPEB, MOSS, LIME), lambda c, n: np.where((np.abs(c[:, 0] - TY(c[:, 1], 0)) > half(c[:, 1]) * 1.05) & (n[:, 2] > .55) & (c[:, 1] < 2.5), 1, np.where(n[:, 2] < .8, 2, 0)), lambda V, N, *a: vcol(V[:, 0], .75, np.clip(.35 + .8 * n2(V[:, 0], V[:, 1], .9, 9203), 0, 1), .45, .5), skirt=.3); side = []
    for i in range(46):
        y = g.uniform(-2.6, 2.6); s = g.choice([-1, 1]); q = g.uniform(1.02, 2.1); x = float(TY(y, 0) + s * q * half(y)); r = g.uniform(.22, .62) * (1.15 if y < 0 else .8)
        if -6.4 < x < .5 and all(math.hypot(x - a, y - c) > (r + d) * .62 for a, c, d in side): side.append((x, y, r))
    bigs(b, side, bedz, 9204, [], pads=.72, moss=.75, wet=.35, mat=LIME); inn = [(-3.45, 1.15, .30), (-2.95, .35, .26), (-3.6, -.15, .34), (-2.25, -.75, .36), (-2.9, -1.35, .24), (-1.55, -1.75, .32), (-2.5, -2.05, .22), (-3.55, 2.25, .22), (-4.2, 1.5, .24)]; bigs(b, inn, bedz, 9205, ob, moss=.35, wet=.8, mat=LIME); scatter(b, 60, 92061, (-5.5, .2, -2.8, 2.8), bedz, .05, .15, sub=2, wet=.7)
    for i, (x, y, r) in enumerate(side):
        if i % 2 == 0 and y < 1.6: fernbush(b, (x + g.normal(0, r * .5), y + g.normal(0, r * .4), z_at(bedz, x, y) + r * .75), key_seed(9207, i) % 99991, 6, g.uniform(.34, .60), 9)
    moss_tufts(b, 160, 9208, (-6.2, .4, -2.4, 1.8), bedz, accept=lambda x, y: float(abs(x - TY(y, 0)) > half(y) * 1.1)); torrent.obs = ob; H = grid_hulls(bedz, np.linspace(-6.6, .6, 7), np.linspace(-3.2, 4.2, 6), -2.2)
    return dict(buf=b, hulls=H, sharp=60., pivot="common frame of the spring grotto: x along the rock face, rock towards +Y, z = 0 at the floor of the gallery", connections=[("cave", (-4.1, 4.3, 1.02), (0, 1, 0)), ("pool", (-2.1, -2.3, WL), (0, -1, 0))], view=dict(ring=False, az=-80, pitch=22, fill=.92, ground_z=-1.9), close=dict(at=(-2.8, -.6, .1), dist=4.2, pitch=20, az=-75), notes="Bed of the torrent that breaks out of the cave: ledges falling 1.6 m over 5 m between mossy boulders. Its lower end dips under the pool. The water is a piece of its own with the same origin.")
def torrent_water(seed):
    b = Buf(); s = np.linspace(0, 1, 121); y = 4.25 - 6.95 * s; q = np.linspace(-1, 1, 65); Y = np.repeat(y[:, None], 65, 1); hw = half(Y) * (1. + .10 * n2(Y, 0 * Y, .9, 9211, 2)); X = TY(Y, 0) + q[None] * hw; bed = bedz(X, Y); mid = np.repeat(bedz(TY(y, 0), y)[:, None], 65, 1); ker = np.exp(-(np.arange(-6, 7) / 3.) ** 2); ker /= ker.sum(); smooth = np.stack([np.convolve(np.r_[[r[0]] * 6, r, [r[-1]] * 6], ker, "valid") for r in (.35 * bed + .65 * mid).T], 1); slope_ = np.abs(np.gradient(smooth, axis=0) / np.gradient(Y, axis=0)); white = np.clip(slope_ * 1.5, 0, 1); nz = n2(X, Y, 3.2, 9212, 3); nf = n2(X * 2.2, Y * .8, 3.0, 9213, 3)
    for x, y0, tp, r in torrent.obs if hasattr(torrent, "obs") else obs(torrent): e = np.hypot(X - x, Y - y0) / r; smooth = smooth + .07 * r / .3 * np.exp(-((e - 1.1) / .32) ** 2); white = np.maximum(white, .9 * np.exp(-((e - 1.2) / .5) ** 2))
    Z_ = smooth + .15 + .040 * white * nz + .035 * white * nf + .020 * white * n2(q[None] * 7., Y * .7, 1.0, 9217, 2) - .10 * np.abs(q[None]) ** 3; end = ss(-1.9, -2.7, Y); Z_ = Z_ * (1 - end) + end * (WL - .05); inside = ss(2.0, 3.6, Y); st = n2(q[None] * 9. + .8 * nz, Y * .55, 1.0, 9216, 3); f = np.clip((.16 + .58 * white + .75 * st + .40 * nf) * (1 - .55 * inside), 0, .96) * ss(1., .86, np.abs(q[None])) ; water(b, X, Y, Z_, bed - .05, np.stack([-Y, X], -1), np.clip(.6 + .4 * white, 0, 1), f, full=.6, keep_all=True)
    g = np.random.default_rng(9214); V_ = overhang.V if hasattr(overhang, "V") else (overhang(0), overhang.V)[1]; lp = lambda x, y: float(V_[(np.hypot(V_[:, 0] - x, V_[:, 1] - y) < .09) & (V_[:, 2] > .9)][:, 2].min(initial=9.))
    for i in range(46):                                                                      # threads of drip water off the lip
        x, y0 = g.uniform(-6.2, .1), g.uniform(-2.1, -.3); z = lp(x, y0)
        if z > 4.: continue
        n = 9; zz = np.linspace(z + .10, WL - .02, n); tube(b, np.stack([x + .012 * np.sin(np.arange(n) + i), y0 + .010 * np.cos(np.arange(n) * 1.3 + i), zz], 1), np.interp(np.arange(n), [0, 2, n - 1], [.0045, .0028, .0020]), WFALL, 4, key_seed(9215, i), caps=False)
    return wres(b, "same origin as ORRA-1158_SpringGrotto_TorrentBed", WL, [("pool", (-2.1, -2.3, WL), (0, -1, 0))], "White water of the torrent, foam in the vertex colour (G), and threads of drip water off the lip of the overhang. Its lower edge dips under the water of the pool. Add spray with Niagara at the foot.", view=dict(az=-72, eye=7.5, refs=False, grnd=False), close=dict(at=(-2.7, -.8, .1), dist=4.0, pitch=18, az=-78))

# ------------------------------------------------------------------------------- the pool
def pe(X, Y): return (np.abs((X + .2) / 7.5) ** 3 + np.abs((Y + 4.7) / 5.5) ** 3) ** (1 / 3) + .07 * n2(X, Y, .42, 9301, 2)
def poolz(X, Y):
    X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); e = pe(X, Y); zb = ZOUT - ZOUT * ss(-9.5, -3., Y); land = zb + (.10 * n2(X, Y, .7, 9302, 3) + .20 * ss(1.05, 1.35, e)) * ss(YO, YO + 1.3, Y); d = -2.45 * ss(1.06, .50, e) ** .85 + .10 * n2(X, Y, .8, 9303, 3) * ss(1., .8, e); z = np.where(e < 1.06, np.minimum(land, land + d * 1.), land)
    r = ZOUT + rill_end(X); k = ss(1.0, .5, np.abs(X)) * ss(-9.0, -10.2, Y); z = z * (1 - k) + np.minimum(z, r) * k; k = ss(YO + .75, YO + .10, Y); return z * (1 - k) + r * k
def pool(seed):
    b = PBuf(); g = np.random.default_rng(seed); ob = []; ground(b, -9, 9, YO, .6, .13, poolz, (RPEB, EARTH, GRASS), lambda c, n: np.where(c[:, 2] < WL + .04, 0, np.where((n[:, 2] < .74) | (c[:, 2] < WL + .12), 1, 2)), bank_colour(WL, 931)); q = PBuf(); fam_seam(q, RILL_SEAM, rill_end, (0.,)); q.xform(rot("z", -np.pi / 2), (0, YO, ZOUT)); b.merge(q)
    shore = [(-6.3, -2.6, 1.05), (-7.1, -4.4, .95), (-6.6, -6.4, .80), (-5.6, -8.2, .92), (-3.6, -9.5, .70), (-5.3, -1.3, .60), (-7.0, -1.4, .70), (6.9, -3.4, .75), (7.0, -5.6, .62), (6.0, -8.0, .85), (3.4, -9.6, .66), (1.7, -9.7, .40), (-1.9, -9.9, .42), (6.4, -1.4, .55)]; bigs(b, shore, poolz, 9304, ob, pads=.8, moss=.6, wet=.2, mat=LIME, sink=.26); deep = []
    while len(deep) < 58:
        x, y, r = g.uniform(-6.4, 6.4), g.uniform(-9.2, -.6), .22 + .85 * g.random() ** 1.6
        if pe(x, y) < .90 and all(math.hypot(x - a, y - c) > (r + d) * .80 for a, c, d in deep + shore): deep.append((x, y, r))
    bigs(b, deep, poolz, 9305, ob, moss=0., wet=.8, mat=LIME, sink=.34, flat=(.38, .60)); scatter(b, 230, 93061, (-6.8, 6.8, -9.6, -.2), poolz, .05, .20, sub=2, wet=.8); scatter(b, 70, 93062, (-.45, .45, YO + .05, -9.8), poolz, .012, .045, sub=2)
    dry = lambda x, y: z_at(poolz, x, y) > WL + .10 and y < -.4
    grass_line(b, 9307, 330, lambda r: (lambda x, y: (x, y) if dry(x, y) else None)(r.uniform(-8.9, 8.9), r.uniform(YO + .05, -.6)), poolz, H=(.12, .42)); k = 0
    for i in range(300):
        x, y = g.uniform(-8.2, 8.2), g.uniform(-10.8, -.8)
        if dry(x, y) and pe(x, y) < 1.25 and k < 14: k += 1; fernbush(b, (x, y, z_at(poolz, x, y) - .02), key_seed(9308, i) % 99991, 6, g.uniform(.50, .85), 8)
    pool.obs = ob; xs, ys = np.linspace(-9, 9, 10), np.linspace(YO, .6, 8)
    return dict(buf=b, clips=[((0, YO, 0), (0, -1, 0), False)], hulls=grid_hulls(poolz, xs, ys, -3.4), sharp=60., pivot="common frame of the spring grotto: x along the rock face, rock towards +Y, z = 0 at the floor of the gallery; the outlet leaves at (0, -12), 0.46 m lower", connections=[("downstream", (0, YO, ZOUT), (0, -1, 0)), ("water_level", (0, YO, WL), (0, -1, 0))], water_level=WL, view=dict(ring=False, az=-112, pitch=28, fill=.95, ground_z=-2.9), close=dict(at=(-4.6, -5.4, -.9), dist=6.5, pitch=24, az=-60),
        notes="Basin of the spring, 15 x 11 m and up to 2.3 m deep, with sunken boulders that show through clear water, rocks along the shore, ferns and grass. The outlet is the ordinary rill section (next piece at (0, -12, -0.46), yaw -90 degrees).")
def pool_water(seed):
    b = Buf(); X, Y = np.meshgrid(np.linspace(-8.0, 8.0, 193), np.linspace(YO, .5, 151), indexing="ij"); bed = poolz(X, Y); f = rings(X, Y, [o for o in obs(pool) if o[2] > WL + .02], WL, (.35, -.93)); d = np.hypot((X + 1.7) / 1.9, (Y + 2.6) / 1.35); a = np.arctan2(Y + 2.6, X + 1.7); boil = np.exp(-d ** 2); fan = np.exp(-np.maximum(d - .8, 0) / .95); st = n2(a * 2.2, d * 1.1, 2.0, 9311, 3); rip = np.sin(d * 7.5 + 1.2 * n2(X, Y, 1.1, 9312, 2)) * fan
    f = np.clip(.40 * f + boil * (.75 + .8 * n2(X, Y, 3.4, 9313)) + .75 * fan * ss(.02, .32, st) * (d > .5), 0, 1); w = ss(YO, YO + .6, Y); Z_ = WL + w * (.045 * boil * (1 + n2(X, Y, 5., 9314)) + .018 * rip + .006 * n2(X, Y, 1.7, 9315, 2)); water(b, X, Y, Z_, bed, np.stack([X, Y], -1), .12 + .6 * fan, f, full=2.2)
    return wres(b, "same origin as ORRA-1145_SpringGrotto_PoolBasin", WL, [("downstream", (0, YO, ZOUT), (0, -1, 0)), ("water_level", (0, YO, WL), (0, -1, 0))], "Water of the spring pool with rings of ripples and foam running out from the foot of the torrent. Depth in the vertex colour (R, 1 = 2.2 m). For the clear blue-green of the concept picture set the deep colour of this instance to about (0.02, 0.20, 0.17) linear.", view=dict(az=-112, eye=7., refs=False, grnd=False), close=dict(at=(-1.6, -3.6, WL), dist=6., pitch=22, az=-70))
