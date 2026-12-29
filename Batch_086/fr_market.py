"""Market tents of the farm picture: cream canvas on crooked poles, with plank counters under them."""
from np_base import *
from orra_core import beam, tube, box_hull, sstep, IRON, ROPE, TIMBER
from orra_props import slab_grid, disc_hull, PBuf
from orra_fittings import res, bar, WILLOW
from orra_textiles import CANVAS
CAT = "Market and food"
A = np.array
CREAMC = tint_instance(CANVAS, "MarketCream", (1.10, .97, .70)); OLDP = tint_instance(TIMBER, "PoleBrown", (.72, .60, .47)); [core.TILE_M.setdefault(k, TILE_M[q]) for k, q in ((CREAMC, CANVAS), (OLDP, TIMBER))]
def canvas(b, G, seed): G = A(G, float); n = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); slab_grid(b, G if n[2] > 0 else G[:, ::-1], .004, CREAMC, seed, grime=.35)
def valance(b, p0, p1, out, seed, drop=.24, w=.26):
    """Hanging edge with rounded tongues between two eave points; out = direction away from the tent."""
    p0, p1, out = A(p0, float), A(p1, float), A(out, float); L_ = np.linalg.norm(p1 - p0); n = max(2, int(round(L_ / w))); g = np.random.default_rng(seed); sag = lambda q: -.035 * math.sin(math.pi * q)
    for i in range(n):
        t = np.linspace(0, 1, 9); lo = drop * (.60 + .40 * np.sin(t * np.pi) ** .7) * g.uniform(.94, 1.06); G = [[p0 + (p1 - p0) * (i + q) / n + UP * (sag((i + q) / n) - lo[j] * k) + out * (.006 + .020 * k * math.sin(4 * q + i * 1.7) + .03 * k) for k in (0, .33, .66, 1)] for j, q in enumerate(t)]; G = A(G); nn = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]); slab_grid(b, G if nn @ out > 0 else G[:, ::-1], .004, CREAMC, key_seed(seed, i), grime=.45)
def pole(b, x, y, z, seed, r=.032, tilt=(0, 0)): g = np.random.default_rng(seed); bar(b, (x, y, -.12), (x + tilt[0], y + tilt[1], z), r, seed, OLDP, 10, .014, taper=.22)
def guy(b, p, q, seed): p, q = A(p, float), A(q, float); t = np.linspace(0, 1, 9)[:, None]; tube(b, p + (q - p) * t - UP * .05 * np.sin(np.pi * t), .0065, ROPE, 6, seed); bar(b, q - UP * .14 - (p - q) * .02, q + UP * .10 - (p - q) * A([.05, .05, 0]), .016, seed + 1, OLDP, 7, .002)
def counter(b, x0, x1, y, dep, H, seed, skirt=True):
    """Boards on trestles with a cloth nailed to the front edge."""
    K = dict(grime=.7, moss=.05); w = dep / 3; [beam(b, (x0, y - dep / 2 + (i + .5) * w, H - .014), (x1, y - dep / 2 + (i + .5) * w, H - .014), w - .006, .028, OLDP, key_seed(seed, "b", i), **K) for i in range(3)]
    for x in (x0 + .28, x1 - .28): beam(b, (x, y - dep / 2 + .05, H - .062), (x, y + dep / 2 - .05, H - .062), .050, .066, OLDP, key_seed(seed, "t", x), **K); [beam(b, (x + e * .17, y + s * (dep / 2 - .09), 0), (x + e * .012, y + s * (dep / 2 - .10), H - .10), .034, .046, OLDP, key_seed(seed, "l", x, s, e), up=Y, **K) for s in (-1, 1) for e in (-1, 1)]
    if skirt: u = np.linspace(x0 + .02, x1 - .02, int((x1 - x0) / .045)); z = np.linspace(H + .002, .16, 9); f = lambda a, k: y - dep / 2 - .002 - .027 * k * (1 + math.sin(a * 21 + 1.3 * math.sin(a * 5))); slab_grid(b, A([[(a, f(a, k), z_ + .015 * math.sin(a * 9) * k) for k, z_ in zip(np.linspace(0, 1, 9), z)] for a in u]), .003, CREAMC, key_seed(seed, "sk"), grime=.6)
def tent(seed):
    b = PBuf(); g = np.random.default_rng(seed); hx, hy, ze, zr = 1.70, 1.35, 2.16, 2.82; [pole(b, sx * hx, sy * hy, ze - .01, key_seed(seed, "p", sx, sy), tilt=(g.normal(0, .02), g.normal(0, .02))) for sx in (-1, 1) for sy in (-1, 1)]; [pole(b, sx * (hx - .02), 0, zr - .02, key_seed(seed, "r", sx), .036) for sx in (-1, 1)]
    bar(b, (-hx - .10, 0, zr - .028), (hx + .10, 0, zr - .028), .027, seed + 1, OLDP, 9, .010); [bar(b, (-hx - .05, s * hy, ze - .032), (hx + .05, s * hy, ze - .032), .022, seed + 2 + s, OLDP, 9, .008) for s in (-1, 1)]
    X_, T_ = np.linspace(-hx - .16, hx + .16, 25), np.linspace(0, 1, 13); sag = lambda x, t: .075 * math.sin(math.pi * t) * (.55 + .45 * abs(math.sin(math.pi * (x + hx) / (2 * hx)))) + .045 * math.sin(math.pi * np.clip((x + hx) / (2 * hx), 0, 1)) * (1 - t) * .4
    for s in (-1, 1): canvas(b, [[(x, s * (hy + .14) * t, zr + .012 + (ze + .006 - zr) * t * (hy + .14) / hy * .96 - sag(x, t) + .008 * math.sin(x * 7 + 5 * t)) for t in T_] for x in X_], key_seed(seed, "c", s))
    zv = zr + .012 + (ze + .006 - zr) * (hy + .14) / hy * .96; [valance(b, (-hx - .16, s * (hy + .142), zv), (hx + .16, s * (hy + .142), zv), (0, s, 0), key_seed(seed, "v", s)) for s in (-1, 1)]
    counter(b, -1.50, 1.50, -.98, .62, .82, key_seed(seed, "k")); counter(b, -1.42, .55, .92, .50, .74, key_seed(seed, "k2"), skirt=False); [guy(b, (sx * (hx + .02), sy * hy, ze - .05), (sx * (hx + .75), sy * (hy + .85), 0), key_seed(seed, "g", sx, sy)) for sx in (-1, 1) for sy in (-1, 1)]
    return res(b, [box_hull(sx * hx - .05, sx * hx + .05, sy * hy - .05, sy * hy + .05, 0, ze) for sx in (-1, 1) for sy in (-1, 1)] + [box_hull(-1.50, 1.50, -1.30, -.67, 0, .84), box_hull(-1.42, .55, .67, 1.17, 0, .75)], pivot="centre on the ground", view=dict(az=-60, eye=1.5, fill=1.02), close=dict(at=(-.6, -1.2, 1.7), dist=2.2, az=-70, pitch=4), notes="Market tent, 3.4 x 2.7 m, ridge 2.8 m, cream canvas on crooked poles, plank counter with a cloth in front (0.82 m) and a second table behind. Put the goods of Batches 013, 038 and 062 on the boards.")
def leanto(seed):
    b = PBuf(); g = np.random.default_rng(seed); hx, yf, yb, zf, zb = 1.45, -1.05, 1.05, 2.52, 2.02
    for y, z in ((yf, zf), (yb, zb)): [pole(b, sx * hx, y, z - .01, key_seed(seed, "p", sx, y), tilt=(g.normal(0, .02), g.normal(0, .02))) for sx in (-1, 1)]; bar(b, (-hx - .12, y, z - .030), (hx + .12, y, z - .030), .023, key_seed(seed, "r", y), OLDP, 9, .010)
    X_, T_ = np.linspace(-hx - .15, hx + .15, 23), np.linspace(0, 1, 15); Yv = lambda t: yf - .22 + (yb + .12 - yf + .22) * t; Zv = lambda x, t: np.interp(Yv(t), [yf - .22, yf, yb, yb + .12], [zf - .10, zf + .004, zb + .004, zb - .05]) - .13 * math.sin(math.pi * np.clip((Yv(t) - yf) / (yb - yf), 0, 1)) * (.6 + .4 * math.sin(math.pi * np.clip((x + hx) / (2 * hx), 0, 1))) + .007 * math.sin(6 * x + 4 * t)
    canvas(b, [[(x, Yv(t), Zv(x, t)) for t in T_] for x in X_], seed + 5); valance(b, (-hx - .15, yf - .222, zf - .10), (hx + .15, yf - .222, zf - .10), (0, -1., 0), key_seed(seed, "v"), .20, .29)
    u = np.linspace(-hx + .04, hx - .04, 40); z = np.linspace(zb - .05, .22, 12); slab_grid(b, A([[(x, yb - .034 + .020 * math.sin(x * 11 + 2 * math.sin(x * 3)) * k, z_) for k, z_ in zip(np.linspace(0, 1, 12), z)] for x in u]), .004, CREAMC, seed + 7, grime=.5)          # cloth at the back
    counter(b, -1.28, 1.28, -.72, .60, .80, key_seed(seed, "k")); [guy(b, (sx * hx, yf, zf - .05), (sx * (hx + .60), yf - 1.0, 0), key_seed(seed, "g", sx)) for sx in (-1, 1)]
    return res(b, [box_hull(sx * hx - .05, sx * hx + .05, y - .05, y + .05, 0, z) for sx in (-1, 1) for y, z in ((yf, zf), (yb, zb))] + [box_hull(-1.28, 1.28, -1.03, -.42, 0, .82), box_hull(-hx, hx, yb - .06, yb + .02, .2, zb)], pivot="centre on the ground", view=dict(az=-60, eye=1.5, fill=1.02), close=dict(at=(.4, -1.1, 1.8), dist=2.1, az=-65, pitch=4), notes="Lean-to market tent, 2.9 x 2.1 m, high side 2.5 m to the front, cloth at the back, plank counter 0.80 m high. Stands beside ORRA-1378_MarketTent_PitchedCream or against a wall.")
ROWS = [(1378, "MarketTent_PitchedCream", tent), (1378, "MarketTent_LeanToCream", leanto)]
