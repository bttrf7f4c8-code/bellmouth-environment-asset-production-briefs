"""Granite headland under the bell and free rocks for the shore, after the concept pictures of the kitchen and the airfield."""
from go_base import *
from go_wall import pn3
from geo_kit import smin, smax, SUNLIME, DRYGRASS
from cs_spring import _nz
from water_parts import fern
SEA = -7.0                                                                                   # sea level below the top of the headland
TOPS = ((0., 0., -3.6, 7.4, 6.4, 4.0), (-7.5, -2.0, -5.6, 5.4, 4.6, 3.9), (6.8, -1.6, -5.2, 4.6, 4.2, 4.2), (1.5, -7.0, -6.2, 5.0, 3.8, 3.4), (-4.0, -7.4, -7.4, 4.2, 3.2, 3.2), (10.8, .8, -7.0, 3.8, 3.8, 3.8), (-12.0, .4, -7.2, 3.6, 3.8, 3.5), (0., 8.0, -4.0, 9.5, 6.0, 4.0), (-9., 7.0, -5.6, 5.5, 5.0, 4.6), (9.0, 7.0, -5.2, 5.2, 5.0, 4.6))
def soften(f, n):
    """Rounds the steps of a field on a grid: n passes of 1-2-1 along every axis."""
    f = np.array(f, float)
    for _ in range(n):
        for a in range(3): u = np.concatenate([f.take([0], a), f, f.take([-1], a)], a); m = f.shape[a]; f = .25 * u.take(range(0, m), a) + .5 * f + .25 * u.take(range(2, m + 2), a)
    return f
def granite(masses, seed, warp=.8, k=.40, flat=None, js=1.):
    def f(X, Y, Z):
        w1, w2 = _nz(X, Y, Z, .20, seed + 1, 2), _nz(X, Y, Z, .22, seed + 2, 2); xw, yw, zw = X + warp * w1, Y + warp * w2, Z + .5 * warp * w1; f = None
        for cx, cy, cz, rx, ry, rz in masses: d = ((np.abs((xw - cx) / rx) ** 2.8 + np.abs((yw - cy) / ry) ** 2.8 + np.abs((zw - cz) / rz) ** 2.8) ** (1 / 2.8) - 1) * min(rx, ry, rz) * .9; f = d if f is None else smin(f, d, k)
        qs = []; crack = 0.
        for i, (n, sp) in enumerate((((.88, .34, .24), 2.3), ((-.36, .90, .18), 2.8), ((.12, -.26, .95), 1.25))):                                           # three sets of joints: angular blocks, every one a little further out or back
            q = (n[0] * X + n[1] * Y + n[2] * Z) / (sp * js) + .26 * _nz(X, Y, Z, .22 / js, seed + 10 + i, 2) + i * .37; r = np.round(q); e = np.abs(np.abs(q - r) - .5) * sp * js; crack = np.maximum(crack, np.exp(-(e / (.11 * js ** .5)) ** 1.5)); qs.append(r)
        h = np.sin(qs[0] * 12.9898 + qs[1] * 78.233 + qs[2] * 37.719 + seed) * 43758.5453; h = h - np.floor(h); h2 = np.sin(qs[0] * 39.35 + qs[1] * 11.135 + seed * .7) * 24634.63; h2 = h2 - np.floor(h2)
        f = f + js * (1.15 * (h - .45) + .55 * (h2 - .5)) + .34 * js * crack * np.clip(.5 + .8 * _nz(X, Y, Z, .3, seed + 20, 1), .1, 1) + .10 * _nz(X, Y, Z, .8, seed + 3, 3)
        f = soften(np.broadcast_to(f, np.broadcast_shapes(X.shape, Y.shape, Z.shape)), 1 if js < 1 else 0)
        if flat is not None: r = np.hypot(X, Y); lv = np.maximum(Z - .0, -(Z + 1.4)); f = np.where(r < flat + 1.2, np.maximum(f, Z - (.0 + 0. * r) - .8 * ss(flat, flat + 1.2, r)), f); f = np.minimum(f, np.maximum(np.maximum(r - flat, Z), -2.6 - Z))
        return f
    return f
def gmats(seed, sea, lawn=.62):
    def f(c, n): m, m2 = pn3(c, .30, seed + 31, 3), pn3(c, 1.1, seed + 32, 3); h = c[:, 2] - sea; return np.where((n[:, 2] > lawn) & (h > 2.6 + 1.2 * m) & (m + .4 * m2 > -.10), np.where(m2 > .12, 1, 2), np.where(h < .75 + .5 * m2, 3, 0))
    return f
def gtone(seed, sea):
    def f(V, N, cav, C): h = V[:, 2] - sea; n = pn3(V, .7, seed + 33, 3); C[:, 0] = np.clip(.05 + .7 * ss(1.0, .1, h + .4 * n), 0, .8); C[:, 1] = np.clip(.12 + .6 * n, 0, 1) * ss(.8, 1.6, h); C[:, 3] = .45 + .3 * pn3(V, .22, seed + 34, 1); return C
    return f
def relief(seed): return lambda V, N: .07 * fbm3(V * 1.1, seed + 41, 4) + .03 * np.abs(noise3(V * 2.6, seed + 42)) + .012 * noise3(V * 6.5, seed + 43)
def support_hull(V, box):
    x0, x1, y0, y1, z0, z1 = box; P = V[(V[:, 0] > x0) & (V[:, 0] < x1) & (V[:, 1] > y0) & (V[:, 1] < y1) & (V[:, 2] > z0) & (V[:, 2] < z1)]; d = A([(a, e, h) for a in (-1, 0, 1) for e in (-1, 0, 1) for h in (-1, 0, 1) if a or e or h], float); return [tuple(P[int((P @ q).argmax())]) for q in d] if len(P) > 30 else None
def headland(seed):
    b = PBuf(); g = np.random.default_rng(seed); q = PBuf(); V = rockmass(q, granite(TOPS, 9600, flat=4.4), (-17.1, -12.6, -9.36), (16.5, 14.16, 2.7), .18, [(2, -9.0)] if False else [], (WG, GRASS, DRYGRASS, SHORE), gmats(9600, SEA), relief(9600), gtone(9600, SEA), seed=9600, isle=.5, share=.4); b.merge(q); rt = lambda x, y: float(V[np.hypot(V[:, 0] - x, V[:, 1] - y) < .2][:, 2].max(initial=-99.))
    P = []
    for x, y in zip(g.uniform(-15, 15, 900), g.uniform(-9, 13, 900)):
        z = rt(x, y)
        if z > SEA + 3.0 and math.hypot(x, y) > 4.1: P.append((x, y, z - .03))
    tufts(b, P[:420], 96001, H=(.16, .5)); H = [h for x in (-17, -10, -3.6, 3.6, 10) for y in (-13, -5, 3.) for h in [support_hull(V, (x, x + 7.4, y, y + (8.2 if y < 3 else 11.5), -9.4, 3))] if h]
    return dict(buf=b, hulls=H, sharp=60., pivot="middle of the level place for the bell drum, z = 0 on the rock; the land side is +Y, the sea lies at z = -7.0", connections=[("bell drum", (0, 0, 0), (0, 0, 1)), ("water_level", (0, -12, SEA), (0, -1, 0)), ("land side", (0, 11, -.6), (0, 1, 0))], view=dict(ring=False, az=-112, pitch=13, fill=.92, ground_z=SEA), close=dict(at=(2., -8., -3.4), dist=11., az=-100, pitch=10),
        notes="Rocky point of jointed granite-like limestone, 33 x 26 m and 7 m above the sea, with a level place 8.8 m across for ORRA-1096_HeadlandBell_Drum. The foot goes 2 m under water; the land side (+Y) runs into a slope. Grass on the ledges; pines and shrubs are set separately.")
def skerry(seed, masses, box, note, vox=.09, wet_only=False):
    b = PBuf(); V = rockmass(b, granite(masses, seed, .5, .25, None, .42), *box, vox, [], (WG, GRASS, DRYGRASS, SHORE), (lambda c, n: np.full(len(c), 3)) if wet_only else gmats(seed, 0., 9.), relief(seed), gtone(seed, 0.), seed=seed, isle=.10, share=.45); H = [h for x in np.arange(box[0][0], box[1][0], 2.6) for h in [support_hull(V, (x, x + 2.8, -9, 9, -9, 9))] if h]
    return dict(buf=b, hulls=H, sharp=60., water_level=0., pivot="middle of the group, z = 0 at the water line", connections=[("water_level", (0, 0, 0), (0, 0, 1))], view=dict(ring=False, az=-116, pitch=13, fill=.90, ground_z=-.35), close=dict(at=(0, -1.2, .6), dist=3.6, az=-110, pitch=14), notes=note + " The dark wet band reaches 0.75 m above the water line; the rocks go on 1 m below it. The underside is closed.")
def rocks_a(seed): return skerry(9700, ((-2.2, .2, .1, 1.7, 1.5, 1.35), (.3, .5, .3, 1.5, 1.6, 1.6), (2.3, -.2, -.2, 1.5, 1.2, 1.0), (-.8, -1.4, -.4, 1.1, .9, .85), (1.2, -1.6, -.6, .9, .7, .8)), ((-4.59, -3.06, -1.35), (4.5, 2.97, 2.7)), "Group of joined shore rocks, 8 x 4.5 m, up to 1.9 m above the water.")
def rocks_b(seed): return skerry(9800, ((-3.6, 0., -.35, 2.0, 1.1, .95), (-.9, .3, -.3, 1.9, 1.3, 1.05), (1.8, .1, -.45, 1.8, 1.2, .95), (4.0, -.2, -.55, 1.4, .9, .85), (.4, -1.4, -.75, 1.4, .7, .8)), ((-6.39, -2.97, -1.62), (6.3, 2.52, 1.62)), "Low skerry, 11 x 3.6 m, up to 0.8 m above the water: for the foot of quays, headlands and the mouth of the river.", wet_only=True)
