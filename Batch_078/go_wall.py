"""Crag walls of the gorge."""
from go_base import *
Z1, Z2, B1, B2 = 4.9, 9.7, 1.45, 1.60                    # ledges at the joints: height and depth
def common(z):
    """Face line at every joint: the same for all pieces."""
    z = np.asarray(z, float); o = 0 * z; k = np.floor((z + 60) / 1.15).astype(int); T = np.random.default_rng(7801).random(4096); f = (z + 60) / 1.15 - k; a, c = T[k % 4096], T[(k + 1) % 4096]; o = .34 * (a + (c - a) * ss(.86, 1., f) - .5)
    return .11 * np.maximum(z, 0) + .13 * np.minimum(z, 0) + B1 * ss(Z1 - .12, Z1 + .22, z) + B2 * ss(Z2 - .12, Z2 + .22, z) + o
def front(x, z, L, v, form=None):
    """y of the face. v = seed of the piece; form(x, z) = its large shapes (metres towards the river are negative)."""
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); w = wi(x, L, 3.); W = ss(.13, .6, x) * ss(.13, .6, L - x); d1 = w * (.9 * G.pn2(x, 0 * x, .16, v + 1, 2) * 1.6 + .30 * G.pn2(x, 0 * x, .55, v + 2, 1)); d2 = w * (1.0 * G.pn2(x, 0 * x, .15, v + 3, 2) * 1.6 + .30 * G.pn2(x, 0 * x, .6, v + 4, 1)); s1, s2 = B1 * (1 + .75 * w * G.pn2(x, 0 * x, .22, v + 5, 2) * 1.6), B2 * (1 + .75 * w * G.pn2(x, 0 * x, .2, v + 6, 2) * 1.6)
    f = .11 * np.maximum(z, 0) + .13 * np.minimum(z, 0) + s1 * ss(-.12, .22, z - Z1 - d1) + s2 * ss(-.12, .22, z - Z2 - d2); c = common(z); f = f + (1 - W) * (c - (.11 * np.maximum(z, 0) + .13 * np.minimum(z, 0) + B1 * ss(Z1 - .12, Z1 + .22, z) + B2 * ss(Z2 - .12, Z2 + .22, z)))
    zz = z + .25 * G.pn2(x, z, .3, v + 7, 1); f = f + W * (blocks(x, zz, 2.35, 2.9, v + 11, .42, .17, .10) + blocks(x + .3 * zz, zz, .95, 1.15, v + 12, .12, .16, .05) + .30 * G.pn2(x, z, .22, v + 8, 2))
    return f if form is None else f + form(x, z) * w
def top(x, y, L, v, h=None):
    """Ground on the crag: rises from the lip to z = 15 along the back edge."""
    x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); w = wi(x, L, 2.); e = ss(WD, WD - 1.2, y); return ZB - .30 * (WD - y) + e * (.16 * G.pn2(0 * x, y, .5, 7821, 2) + w * (.42 * G.pn2(x, y, .32, v + 21, 2) + .12 * G.pn2(x, y, 1.2, v + 22, 2)))
def paint(v, damp=.5):
    """Splash zone at the foot, water streaks, moss and lichen where the sun does not dry the stone."""
    def f(V, N, cav, C):
        n = pn3(V, .9, v + 31, 3); up = np.clip(N[:, 2], 0, 1); st = ss(.16, .5, pn3(V * (1, 1, .10), 1.1, v + 32, 2)); C[:, 0] = np.clip(damp * ss(.9, -.4, V[:, 2] + .5 * n) + .22 * st * ss(12, 4, V[:, 2]), 0, .75); C[:, 1] = np.clip(up * (.40 + .9 * n) + .30 * ss(.10, .5, n) * ss(3.5, .3, V[:, 2]) + .16 * st, 0, 1); C[:, 2] = np.clip(C[:, 2] + .20 * st, 0, 1); C[:, 3] = .45 + .25 * pn3(V, .35, v + 33, 1); return C
    return f
def pn3(V, f, seed, octs=2): return fbm3(np.asarray(V, float) * f + 7.3, seed, octs)
def mats_of(v):
    """0 stone, 1 turf on ledges and on top, 2 bare earth."""
    def f(c, n):
        a = pn3(c, .55, v + 41, 2); g = (n[:, 2] > .74) & (c[:, 2] > 2.2) & (a > -.16); e = (n[:, 2] > .66) & (c[:, 2] > 2.) & ~g & (a < .05); return np.where(g, 1, np.where(e, 2, 0))
    return f
MW = (WG, GRASS, EARTH)
WCON = lambda e, d: [("start", (0, 0, 0), (-1, 0, 0)), ("end", tuple(np.round(e, 4).tolist()), tuple(np.round(d, 5).tolist()))]
def FINE(V, N): return G.rough(V, None, .8, 7830) + .030 * pn3(V, 1.6, 7831, 2)
def profile_hulls(b, xs, zs, bend, fr):
    """Collision: per station span and storey one convex block from the true face to the back."""
    out = []
    for a, c in zip(xs[:-1], xs[1:]):
        for z0, z1 in zip(zs[:-1], zs[1:]):
            P = [(x, float(np.quantile(fr(np.full(9, x), np.linspace(z0 + .05, z1 - .05, 9)), .35)), z) for x in (a + .02, (a + c) / 2, c - .02) for z in (z0, z1)] + [(x, WD, z) for x in (a, c) for z in (z0, z1)]; P = A(P); out.append((P if bend is None else bend(P)).tolist())
    return out
def rubble(b, v, L, n, bend=None, y=(-.55, .1), size=(.18, .75), z=-.10, lo=.6):
    """Broken stone along the foot; it hides the line between wall and river bank."""
    g = np.random.default_rng(v + 51)
    for i in range(n): s = size[0] + (size[1] - size[0]) * g.random() ** 2; P = A([[g.uniform(lo + s, L - lo - s), g.uniform(*y), z]]); P = (P if bend is None else bend(P))[0]; G.rock(b, tuple(P), (s, s * g.uniform(.6, .9), s * g.uniform(.45, .8)), key_seed(v, "rub", i), WG, planes=8, tilt=.3, moss=.35, wet=.2, bevel=.04, edge=.12)
def wall(seed, v, L=WL_, bend=None, form=None, note="", foot=24, cull=0., end=None, vox0=.08):
    b = PBuf(); vox = vox0; vx = L / round(L / vox0)
    def fld(X, Y, Z):
        f = front(X[:, 0, :], Z[:, 0, :], L, v, form)[:, None, :]; t = top(X[:, :, 0], Y[:, :, 0], L, v)[:, :, None]; return np.maximum(np.maximum((f - Y) * .72, (Z - t) * .92), np.maximum(np.maximum(Y - WD, WF - Z), np.abs(X - L / 2) - L / 2 - 5 * vx + .001))
    rockmass(b, fld, (-7 * vx, -2.6, WF - 2.3 * vox), (L + 7 * vx, WD + 2.3 * vox, ZB + .75), vox, [(1, WD), (2, WF)], MW, mats_of(v), ends_alike(FINE, lambda V: np.minimum(V[:, 0], L - V[:, 0])), paint(v), seed=7800, bend=bend, vx=vx)
    rubble(b, v, L, foot, bend); e, d0, d = A([[L, 0, 0]]), A([[L - .001, 0, 0]]), A([[L + .001, 0, 0]]); e, d0, d = (e, d0, d) if bend is None else (bend(e), bend(d0), bend(d)); d = (d - d0)[0] / np.linalg.norm(d - d0); e = e[0]          # central difference: the joint must be true to a hundredth of a millimetre over 30 m
    H = profile_hulls(b, np.linspace(0, L, max(2, int(round(L / 2.6))) + 1), [WF, Z1, Z2, WH + .3], bend, lambda x, z: front(x, z, L, v, form)); clips = [((0, 0, 0), (-1, 0, 0), True), (tuple(e), tuple(d), True)]
    return dict(buf=b, clips=clips, hulls=H, module=(L, 0, 0) if bend is None else None, sharp=62., pivot="start of the foot line, z = 0 at bank grade; the rock lies towards +y (Unreal: -Y), the river in front of it", connections=WCON(e, d) + [("slope", *[tuple(np.round(q, 3).tolist()) for q in ((A([[L / 2, WD, ZB]]) if bend is None else bend(A([[L / 2, WD, ZB]])))[0], A([0, 1., 0]))])], view=dict(ring=False, az=-118, fill=.95, target_z=6., ground_z=0.), close=dict(at=(L * .45, 1.2, 4.6), dist=6.5, pitch=8, az=-118), notes=note)
g1 = lambda x, c, w, p=2: np.exp(-np.abs((np.asarray(x, float) - c) / w) ** p)
def form_a(x, z): return -1.25 * g1(x, 4.6 + .10 * z, 1.5, 4) * ss(11.5, 9., z) - .9 * g1(x, 11.4 - .08 * z, 1.2, 4) * ss(8.6, 6., z) + .8 * g1(x, 8.2, 1.0)
def form_b(x, z): return -1.5 * g1(x, 9.8 - .05 * z, 2.1, 5) * ss(13.6, 12.2, z) + 1.0 * g1(x, 5.4 + .16 * z, .75) - .7 * g1(x, 3.4, 1.0, 4) * ss(6., 4., z)
def form_c(x, z): return 3.1 * g1(x, 8. + .12 * (z - 6) + .35 * np.sin(z * .8), .95, 2.6) * ss(-.6, 2.4, z) - .75 * g1(x, 5.2, 1.2, 4) - .75 * g1(x, 11.2, 1.2, 4) * ss(12.5, 10.5, z)
def form_i(x, z): return -.55 * g1(x, 3.5, 1.1, 4) * ss(11, 9, z)
def form_o(x, z): return -1.1 * g1(x, 4.2 + .1 * z, 1.3, 4) * ss(10, 8, z) + 1.0 * g1(x, 7.8 - .1 * z, .8) - 1.0 * g1(x, 11., 1.4, 4) * ss(12.6, 11, z)
def wall_a(seed): return wall(seed, 78100, form=form_a, note="Straight crag, 16 m, with two buttresses and two turf ledges. The foot reaches 3 m below bank grade, so the river in front of it may fall up to 2.5 m along the piece. Not climbable; the ledges are out of reach.")
def wall_b(seed): return wall(seed, 78200, form=form_b, note="Straight crag, 16 m: one broad pillar up to the lip and a slanting chimney beside it. Same joints as all other wall pieces.")
def wall_c(seed):
    d = wall(seed, 78300, form=form_c, note="Straight crag, 16 m, split by a cleft 3 m deep in which boulders have jammed. A place for a trickle of water, a rope or a nest.", foot=18); b = d["buf"]
    for i, (x, y, z, s) in enumerate(((8.0, 1.7, 1.3, .95), (8.25, 2.4, 4.4, .85), (7.9, 1.3, .1, .8), (8.7, 4.3, 8.2, .9))): G.rock(b, (x, y, z), (s, s * .85, s * .8), key_seed(78300, "jam", i), WG, planes=9, tilt=.5, moss=.4, wet=.3, bevel=.05, edge=.14, sink=0.)
    return d
def wall_in(seed): return wall(seed, 78400, LI, bend_in, form_i, "Spur on the inner bank of the 45 degree river bend; foot line 7.07 m long on a radius of 9 m. The next wall stands at the end point, turned by +45 degrees (Unreal: -45). Behind it the two neighbouring slopes run into each other; let them overlap.", foot=9)
def wall_out(seed): return wall(seed, 78500, LO, bend_out, form_o, "Hollow crag on the outer bank of the 45 degree river bend; foot line 14.9 m long on a radius of 19 m. The next wall stands at the end point, turned by -45 degrees (Unreal: +45).", foot=20)
def wall_end(seed, v, sg):
    """The crag dies away into the hillside: the face swings back, the lip comes down. sg = +1: joint at the left, sg = -1: joint at the right."""
    b = PBuf(); L, vox = 12.96, .08
    def fr(x, z): x = np.abs(np.asarray(x, float)); f = front(x, z, 40., v, None); return f + 7.6 * (x / 12.) ** 2.4 + 1.6 * ss(3., 11., x) * ss(8., 3., z) * 0 - .55 * g1(x, 3.6, 1.1, 4) * ss(10, 8, z)
    def tp(x, y): x = np.abs(np.asarray(x, float)); t = ZB - .30 * (WD - np.asarray(y, float)); return t + (top(np.minimum(x, 20.), y, 40., v) - t) * ss(0, 1., x) + (top(0 * x, y, 40., v) - t) * (1 - ss(0, 1., x)) - (13.2 * ss(0, 1, x / 13.) ** 1.15 + .5 * G.pn2(x, y, .4, v + 61, 2) * ss(1., 4., x))
    def fld(X, Y, Z): f = fr(X[:, 0, :], Z[:, 0, :])[:, None, :]; t = tp(X[:, :, 0], Y[:, :, 0])[:, :, None]; return np.maximum(np.maximum((f - Y) * .72, (Z - t) * .8), np.maximum(np.maximum(Y - WD, WF - Z), -sg * X - 5 * vox + .001))
    x0, x1 = (-7 * vox, L) if sg > 0 else (-L, 7 * vox); rockmass(b, fld, (x0, -2.6, WF - 2.3 * vox), (x1, WD + 2.3 * vox, ZB + .75), vox, [(1, WD), (2, WF)], MW, mats_of(v), ends_alike(FINE, lambda V: np.abs(V[:, 0])), paint(v), seed=7800); g = np.random.default_rng(v)
    for i in range(20): s = .2 + .7 * g.random() ** 2; x = g.uniform(1.2, 11.); y = float(fr(A([x]), A([.2]))[0]) - g.uniform(.1, .6); y < WD - .5 and G.rock(b, (sg * x, y, -.1), (s, s * .8, s * .6), key_seed(v, "r", i), WG, planes=8, tilt=.3, moss=.35, wet=.15, bevel=.04, edge=.12)
    H = []
    for a, c in zip((0, 2.6, 5.2, 7.8, 10.2), (2.6, 5.2, 7.8, 10.2, 12.4)):
        for z0, z1 in ((WF, Z1), (Z1, Z2), (Z2, WH)):
            zt = [min(z1, float(tp(A([q]), A([WD - 1.]))[0])) for q in (a, c)]
            if max(zt) > z0 + .3: H.append([(sg * q, min(WD - .2, float(np.quantile(fr(np.full(7, q), np.linspace(z0 + .05, max(t, z0 + .1) - .02, 7)), .35))), z) for q, t in ((a + .02 * (a == 0), zt[0]), (c, zt[1])) for z in (z0, max(t, z0 + .1))] + [(sg * q, WD, z) for q, t in ((a, zt[0]), (c, zt[1])) for z in (z0, max(t, z0 + .1))])
    con = [("start", (0, 0, 0), (-1, 0, 0))] if sg > 0 else [("end", (0, 0, 0), (1, 0, 0))]
    return dict(buf=b, clips=[((0, 0, 0), (-sg, 0, 0), True)], hulls=H, sharp=62., pivot=("start" if sg > 0 else "end") + " of the foot line, z = 0 at bank grade; the rock lies towards +y (Unreal: -Y)", connections=con, view=dict(ring=False, az=-118 if sg > 0 else -62, fill=.95, target_z=5.5, ground_z=0.), close=dict(at=(sg * 4., 1.4, 3.6), dist=6.5, pitch=8, az=-118), notes=("Closes a row of walls on its " + ("right" if sg > 0 else "left") + " side as seen from the river: the face swings back and the lip comes down over 12 m. Terrain has to close the open hillside behind it."))
def end_r(seed): return wall_end(seed, 78600, 1)
def end_l(seed): return wall_end(seed, 78700, -1)
