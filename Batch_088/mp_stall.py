"""Stall of the market picture: thick lashed posts on the left, green iron columns behind, cross beams that reach over the counter, billowing striped cloth, cream canvases in deep folds, prism-glass lamps."""
from mp_cloth import *
from civ_iron import GIRON
from orra_fittings import GLASS as LGLASS, GLOW as LGLOW, BRASS as LBRASS
from ak_shop_materials import CREAM
import orra_market as om
from orra_core import blob
import bpy
CAT = "Markets and food supplies"
POST = tint_instance(TIMBER, "PostBrown", (.60, .46, .35)); core.TILE_M.setdefault(POST, TILE_M[TIMBER]); KP = dict(step=(.16, .06, .06), r=.016, amp=.005, chips=.016, grime=.6)
def turns(b, c, axis, hx, hy, seed, n=7, r=.0095, tails=2):
    """Rope wound n times round a square post of half section hx, hy; c = lowest turn. A knot in front."""
    B = basis(axis); g = np.random.default_rng(seed); m = 28; a = np.arange(n * m + 1) * 2 * np.pi / m; q = 5.; e = lambda f: np.sign(f) * np.abs(f) ** (2 / q); P = A(c, float) + (e(np.cos(a)) * (hx + r * .9))[:, None] * B[:, 0] + (e(np.sin(a)) * (hy + r * .9))[:, None] * B[:, 1] + (a / (2 * np.pi) * r * 2.02 + .003 * np.sin(a * 1.7))[:, None] * B[:, 2]; tube(b, P, r, ROPE, 7, seed, amp=.0006, freq=40, grime=.6)
    k = A(c, float) + B[:, 0] * (hx + r * 2.2) + B[:, 2] * n * r; loop(b, k, r * 2.0, r * .95, B[:, 1], ROPE, seed + 1, 16, 7); loop(b, k + B[:, 2] * r * .8, r * 1.8, r * .95, B[:, 2], ROPE, seed + 2, 16, 7)
    for i in range(tails): s = (i - .5) * 2; tube(b, path(0, [k, k + B[:, 0] * .020 + B[:, 1] * s * .020 - Z * .04, k + B[:, 0] * .014 + B[:, 1] * s * .035 - Z * g.uniform(.10, .19)], 0, 10), r * .9, ROPE, 7, key_seed(seed, i), grime=.6)
    return b
def timber_post(b, x, y, h, seed, w=.17, foot=True):
    beam(b, (x, y, 0), (x, y, h), w, w, POST, key_seed(seed, "p"), up=X, **KP)
    if foot: lathe(b, [(w * .80, 0), (w * .84, .004), (w * .84, .020), (w * .74, .026), (w * .70, .026), (w * .70, 0)], (x, y, 0), Z, 4, IRON, seed, closed=True, grime=.8) if False else [beam(b, (x + sx * (w / 2 + .004), y - w / 2 - .008, .05), (x + sx * (w / 2 + .004), y + w / 2 + .008, .05), .008, .075, IRON, key_seed(seed, "sh", sx), up=Z, step=.1, r=.002, amp=.0004, grime=.8) for sx in (-1, 1)] + [beam(b, (x - w / 2, y + sy * (w / 2 + .004), .05), (x + w / 2, y + sy * (w / 2 + .004), .05), .008, .075, IRON, key_seed(seed, "sf", sy), up=Z, step=.1, r=.002, amp=.0004, grime=.8) for sy in (-1, 1)]
def iron_column(b, x, y, h, seed, r=.050, bolts=True):
    """Cast column: square foot plate, ring foot, plain shaft with two collars, bracket plate as head."""
    s = lambda *k: key_seed(seed, *k); beam(b, (x - .115, y, .009), (x + .115, y, .009), .23, .018, GIRON, s("f"), up=Z, step=.1, r=.004, amp=.0005, grime=.7); [bolt(b, (x + sx * .088, y + sy * .088, .018), Z, .013, s("b", sx, sy)) for sx in (-1, 1) for sy in (-1, 1)]
    rings = lambda z: [(r + .002, z - .034), (r + .012, z - .028), (r + .022, z - .012), (r + .024, z), (r + .022, z + .012), (r + .012, z + .028), (r + .002, z + .034)]
    lathe(b, [(0, .012), (.092, .012), (.092, .034), (.080, .050), (.066, .082), (.060, .130), (r + .003, .175)] + rings(.95) + rings(h - .34) + [(r, h - .16), (.064, h - .11), (.082, h - .055), (.086, h - .030), (.086, h - .012), (0, h - .012)], (x, y, 0), Z, 28, GIRON, s("s"), closed=False, grime=.55); beam(b, (x - .10, y, h - .006), (x + .10, y, h - .006), .20, .012, GIRON, s("h"), up=Z, step=.1, r=.003, amp=.0004, grime=.6); return b
G0 = dict(xl=-2.10, xr=2.10, yf=-1.15, yb=1.30, zb=2.60, yp=-1.32, zp=2.66, r=.046)          # posts, height of the rear beam (top), front pole
HOOKS = (-1.35, -.45, .62, 1.72)
RX = (-1.93, .0, 2.10)                                                                       # cross beams
zc = lambda y: 2.60 + .055 + (1.75 - y) * .052                                               # middle line of a cross beam
def hook(b, c, seed, drop=.16):
    """Iron band on the pole with an eye, two chain links and an open hook. Returns the point where something hangs."""
    r = G0["r"]; c = A(c, float); s = lambda *k: key_seed(seed, *k); lathe(b, [(r - .002, -.017), (r + .007, -.017), (r + .007, .017), (r - .002, .017)], c, X, 20, IRON, s("b"), closed=True); loop(b, c - Z * (r + .021), .016, .0045, X, IRON, s("e"), 16, 7); n = int(drop / .040); chain(b, path(0, [c - Z * (r + .040), c - Z * (r + .040 + drop)], 0, 10), .0048, s("c")); z = r + .040 + drop
    t = np.linspace(math.pi / 2 + .3, math.pi / 2 - 4.5, 20); q = c - Z * (z + .036); tube(b, np.stack([q[0] + .030 * np.cos(t), 0 * t + q[1], q[2] + .034 * np.sin(t)], 1), np.interp(np.linspace(0, 1, 20), [0, .7, 1], [.0060, .0065, .0020]), IRON, 8, s("h")); return q - Z * .028
def frame(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); xl, xr, yf, yb, zb, yp, zp, r = (G0[k] for k in ("xl", "xr", "yf", "yb", "zb", "yp", "zp", "r")); H = []
    timber_post(b, xl, yf, 2.98, s("p1")); timber_post(b, xl, yb, 2.98, s("p2")); [iron_column(b, x, yb, zb - .14, s("i", x)) for x in (0., xr)]
    beam(b, (xl + .09, yb, zb - .07), (xr + .32, yb, zb - .07), .14, .14, POST, s("bb"), up=Z, **KP); beam(b, (xl + .085, yb - .02, zb - .28), (xl + .30, yb - .02, zb - .13), .07, .07, POST, s("kn"), up=Y, **KP); bolt(b, (xl + .14, yb - .071, zb - .07), -Y, .016, 4)
    for i, x in enumerate(RX):                                                               # cross beams, tapered look by the pole that hangs under their ends
        beam(b, (x, 1.75, zc(1.75)), (x, -1.52, zc(-1.52)), .085, .11, POST, s("r", i), up=Z, **KP)
        if i: q0, q1 = A([x, yb - .045, 1.78]), A([x, .12, zc(.12) - .058]); tube(b, [q0, q1], .0125, GIRON, 10, s("st", i), grime=.6); lathe(b, [(.052, -.026), (.060, -.026), (.060, .026), (.052, .026)], (x, yb, 1.78), Z, 22, GIRON, s("cl", i), closed=True); beam(b, (x, .05, zc(.08) - .062), (x, .20, zc(.13) - .062), .055, .008, GIRON, s("pl", i), up=Z, step=.1, r=.002, amp=.0003)
        zp_ = zc(yp) - .055 - r; turns(b, (x - .058 - .010 * 5, yp, zp_), X, r, r, s("t1", i), 5, .0085, 0); turns(b, (x + .058, yp, zp_), X, r, r, s("t2", i), 5, .0085, 1)
        for e in (-1, 1): [tube(b, path(0, [(x + e * .052, yp + e * d, zp_ + .01), (x + e * .050, yp + e * d * .8, zc(yp) + .02), (x + e * .036, yp + e * d * .4, zc(yp) + .0665), (x - e * .036, yp - e * d * .4, zc(yp) + .0665), (x - e * .050, yp - e * d * .8, zc(yp) + .02), (x - e * .052, yp - e * d, zp_ + .01)], 0, 21), .0085, ROPE, 7, s("x", i, e, d)) for d in (.012, .034)]
    zp_ = zc(yp) - .055 - r; bar(b, (xl - .42, yp, zp_), (xr + .55, yp, zp_), r, s("fp"), POST, 13, wob=.006, taper=.05)
    beam(b, (xl, yf - .04, zp_ - .19), (xl, yb + .04, zb - .10), .07, .12, POST, s("side"), up=Z, **KP) if False else None
    for y, z in ((yf, 2.42), (yf, 1.18), (yb, 2.36)): turns(b, (xl, y, z), Z, .085, .085, s("w", y, z), 8 if z > 2 else 6, .0105, 2)
    q0, q1 = A([xl + .10, yf + .02, 1.95]), A([xl + .18, yf + .02, 0]); L = []
    for i, x in enumerate(HOOKS): p = hook(b, (x, yp, zp_), s("h", i), (.23, .23, .20, .10)[i]); H.append((f"hook_{i + 1}", tuple(np.round(p, 4)), (0, 0, -1)))
    hulls = [box_hull(xl - .09, xl + .09, y - .09, y + .09, 0, 2.98) for y in (yf, yb)] + [box_hull(x - .06, x + .06, yb - .06, yb + .06, 0, zb - .13) for x in (0., xr)] + [box_hull(xl, xr + .32, yb - .07, yb + .07, zb - .14, zb), box_hull(xl - .42, xr + .55, yp - .05, yp + .05, zp_ - .05, zp_ + .05)] + [hull_line((x, 1.75, zc(1.75)), (x, -1.52, zc(-1.52)), .09, .11) for x in RX]
    return res(b, hulls, pivot="middle of the footprint on the ground; the customer stands at -Y (Unreal: +Y)", view=dict(az=-118, eye=1.65, fill=1.0, ground_z=0., target_z=1.45), close=dict(at=(xl, yf - .05, 2.45), dist=1.25, az=-120, pitch=-4), connections=H + [("cloth", (0, 0, 0), (0, 0, 1))], notes="Market frame 4.2 x 2.45 m. Two thick timber posts with rope lashings on the left, two green iron columns at the back; three cross beams reach out over the counter and carry the front pole, so the right-hand front corner stays open. Clear height 2.55 m under the pole. Four hooks (connection points hook_1 to hook_4) for lamps and the hanging scale.")
def hull_line(p, q, w, h): return bar_hull(A(p, float), A(q, float), w, h)
def billow(seed):
    """Striped cloth over the frame; the front edge hangs over the pole in deep waves, its right-hand corner has come loose."""
    b = PBuf(); g = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); xl, xr, yp, r = (G0[k] for k in ("xl", "xr", "yp", "r")); X0, X1 = -2.45, 2.95; nu, nv = 96, 52; ph = g.uniform(0, 6.283, 8); y0 = 1.82; Lr = y0 - yp; Lf = .56; zt = lambda y: zc(y) + .055 + .004; zpole = zc(yp) - .055 - r
    sup = lambda x: math.exp(-min(abs(x - q) for q in RX) / .34)                               # near a cross beam the cloth lies on it, between two it sags
    def fn(u, v):
        x = X0 + (X1 - X0) * u; w = v * (Lr + Lf); k = sup(x); over = max(0., (x - 2.10) / .85)
        if w <= Lr:
            q = w / Lr; y = y0 - w; hang = (1 - k) * (.045 + .150 * math.sin(math.pi * min(1, q * 1.02)) ** .8) * (1 + .25 * math.sin(x * 3.1 + ph[0])); z = zt(y) - hang + .016 * math.sin(x * 12 + 5 * q + ph[1]) * (1 - k) * math.sin(math.pi * q) ** .5 - over ** 1.5 * .16 * (.5 + q)
            if q > .90: m = (q - .90) / .10; z = z * (1 - m) + m * max(zpole + r + .006, z if k > .8 else -9)
            return A([x, y, z])
        f = (w - Lr) / Lf; pole = zpole + r + .006; z1 = max(pole, zt(yp) if k > .8 else -9); flap = 1. - .55 * over                       # the front edge: folds that open downwards, blown out a little
        fold = .085 * f ** 1.1 * math.sin(x * 8.2 + 1.3 * math.sin(x * 2.1 + ph[2]) + 1.2 * f + ph[3]) + .035 * f * math.sin(x * 19 + ph[4]); out = .10 * f + .16 * f * math.sin(x * 1.35 + ph[5]) ** 2 + .50 * over ** 1.4 * f; drop = Lf * f * (.93 - .16 * math.sin(x * 1.35 + ph[5]) ** 2) * flap; lift = .30 * over ** 1.6 * f
        return A([x + .05 * f * math.sin(x * 4 + ph[6]) + .22 * over * f, yp - r * math.sin(min(1.57, f * 9)) - out - fold, z1 - drop + lift + .02 * f * math.sin(x * 11 + ph[7])])
    vs = np.r_[np.linspace(0, Lr / (Lr + Lf), 34), np.linspace(Lr / (Lr + Lf), 1, 19)[1:]]; G_ = A([[fn(u, v) for v in vs] for u in np.linspace(0, 1, nu)])
    G_[:, 1:-1, 2] = .25 * G_[:, :-2, 2] + .5 * G_[:, 1:-1, 2] + .25 * G_[:, 2:, 2]; lo = np.array([[max([zt(y) if abs(x - q) < .055 and y > -1.53 else -9 for q in RX] + [zpole + math.sqrt(max(0., (r + .005) ** 2 - (y - yp) ** 2)) if abs(y - yp) < r + .004 else -9]) for x, y, z in row] for row in G_]); m = (G_[..., 2] < lo) & (G_[..., 2] > lo - .14); G_[..., 2] = np.where(m, lo, G_[..., 2])
    cloth(b, G_, STRIPES, s("c"), .0032, Z, vo=.125, grime=.22); hem(b, G_[:, 0], STRIPES, 1); hem(b, G_[:, -1], STRIPES, 2, .007)
    for i, x in enumerate((-2.28, -1.62, -.98, -.72, .34, .98, 1.40, 1.95)): tie(b, (x, yp, zpole), X, r + .004, s("t", i))
    for i, x in enumerate(RX): u = int(round((x - X0) / (X1 - X0) * (nu - 1))); p = G_[u, 0]; [tube(b, path(0, [p + X * e * .02, (x + e * .052, 1.70, zc(1.70) + .03), (x + e * .050, 1.69, zc(1.70) - .04), (x - e * .02, 1.68, zc(1.70) - .062)], 0, 14), .0045, ROPE, 6, s("k", i, e)) for e in (-1, 1)]
    q = G_[-1, -1]; tube(b, path(0, [q, q + (.05, -.02, -.10), q + (.03, .03, -.24), q + (.09, .02, -.40)], 0, 18), .0060, ROPE, 7, s("loose"))          # the cord that has come off
    return res(b, (), pivot="same as ORRA-0379_LashedStall_Frame: put both at one place with one yaw", view=dict(az=-112, eye=1.55, fill=1.0, ground_z=0., target_z=2.35), close=dict(at=(1.6, -1.6, 2.45), dist=1.9, az=-115, pitch=-6), notes="Striped cloth over the lashed frame: rests on the cross beams, sags between them and falls over the front pole in deep waves; the loose right-hand corner lifts in the wind. 5.4 m wide. The low sun should shine through it: use the shading model Two Sided Foliage with the base colour as subsurface colour. Without collision.")
def corner_sail(seed):
    """Three-cornered cream sail between two posts; its free corner goes by a rope to a frame or a wall."""
    b = PBuf(); g = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); L = 2.9; T_ = A([1.0, -3.3, 2.76]); tops = [A([0, 0, 3.26]), A([L, 0, 3.12])]; ph = g.uniform(0, 6.283, 6); r = .050
    for i, p in enumerate(tops): bar(b, (p[0], 0, -1.25), (p[0], 0, p[2] + .20), r, s("p", i), POST, 14, wob=.007, taper=.10); turns(b, (p[0], 0, p[2] - .045), Z, r * .93, r * .93, s("w", i), 6, .0085, 2)
    A0, A1 = tops[0] + A([.13, -.10, -.03]), tops[1] + A([-.13, -.10, -.03]); C = T_ + unit(A0 * .5 + A1 * .5 - T_) * .42; nu, nv = 44, 46; G_ = np.zeros((nu, nv, 3)); e = unit(A1 - A0) * .055
    for i, u in enumerate(np.linspace(0, 1, nu)):
        for j, v in enumerate(np.linspace(0, 1, nv)):
            p = (A0 * (1 - u) + A1 * u) * (1 - v) + (C - e * (1 - 2 * u)) * v; k = 1 - v; mid = 4 * u * (1 - u); inw = .16 * math.sin(math.pi * v) * (1 - 2 * u); hem_ = math.exp(-min(u, 1 - u) / .10) + .7 * math.exp(-v / .07)
            p = p + A([inw, -.17 * mid * k ** 3, 0]); p[2] += -(.46 * math.sin(math.pi * min(1, v * .96 + .04)) ** .8 * mid ** .7) * (.35 + .65 * k) - .10 * mid * k ** 4 + .035 * hem_ * k ** .5 * math.sin(9 * v + 3 * u + ph[0]) * mid ** .15 * min(1, v * 6) + .030 * mid * math.sin(16 * u * k + ph[1]) * v ** .5 * k + .02 * math.sin(5 * v + ph[2]) * mid; G_[i, j] = p
    cloth(b, G_, CREAMY, s("c"), .0034, Z, grime=.07); [hem(b, G_[q], CREAMY, 11 + q, .0075) for q in (0, -1)]; hem(b, G_[:, 0], CREAMY, 15, .0075)
    for i, (p, q) in enumerate(((G_[0, 0], tops[0]), (G_[-1, 0], tops[1]))): [tube(b, path(0, [p + A([0, .004 * f, .004 * f]), (p + q) / 2 + A([0, .010 * f, -.012 + .006 * f]), q + A([(.5 - i) * -2 * .0 , -r * .98, .012 * f])], 0, 10), .0055, ROPE, 7, s("t", i, f)) for f in (-1, 1)]
    c = G_[nu // 2, -1]; loop(b, c + unit(T_ - c) * .010, .024, .0050, unit(np.cross(T_ - c, Z)), IRON, s("ring"), 18, 7); tube(b, path(0, [c + unit(T_ - c) * .030, (c + T_) / 2 - Z * .012, T_], 0, 12), .0062, ROPE, 7, s("rope")); u = int(nu * .36); v = 14; cloth(b, G_[u:u + 8, v:v + 7] + Z * .0045, CREAMY, s("pt"), .0024, Z, vo=.4, grime=.05); b.C[-1][:, 3] = .95
    for i, p in enumerate(tops): a_, z_ = p + Z * .06, A([p[0] + (-.55, .55)[i], 1.55, 0.]); tube(b, path(0, [a_ + Y * r * .9, (a_ + z_) / 2 - Z * .03, z_ + Z * .10], 0, 16), .0062, ROPE, 7, s("g", i)); turns(b, a_ - Z * .02, Z, r * .92, r * .92, s("gw", i), 3, .0075, 0); bar(b, z_ + A([0, .10, -.42]), z_ + A([0, -.045, .16]), .021, s("pg", i), POST, 9, wob=.002, taper=.45)
    return res(b, [box_hull(p[0] - r, p[0] + r, -r, r, -1.25, p[2] + .2) for p in tops], pivot="foot of the first post on the ground; the second post stands 2.9 m along +X", connections=[("tie", tuple(np.round(T_, 4)), (0, -1, 0))], view=dict(az=-62, eye=1.6, fill=.92, ground_z=0., target_z=1.75), close=dict(at=(1.2, -2.2, 2.75), dist=1.7, az=-70, pitch=-10), notes="Three-cornered cream sail for the edge of a market or a terrace: two posts with guy ropes, the free corner goes with a rope to the connection point tie (1.0 m along +X, 3.3 m in front, 2.76 m up), for example the end of a cross beam of ORRA-0379_LashedStall_Frame. The posts go 1.25 m deep so that they can stand on a slope. Clear height 2.3 m in the middle. Two Sided Foliage as shading model lets the low sun shine through.")
def swag(seed, L=5.2, D=2.4, n=4):
    """Cream canvas laid over three round poles: deep bellies between them, uneven hem at the front."""
    b = PBuf(); g = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); px = np.linspace(-L / 2 + .12, L / 2 - .12, n); ph = g.uniform(0, 6.283, 6); r = .036; zp = lambda i: .10 * math.sin(i * 2.1 + ph[0]); nu, nv = 84, 26; X_ = np.linspace(-L / 2 - .10, L / 2 + .10, nu); G_ = np.zeros((nu, nv, 3)); bay = (px[1] - px[0])
    for i, x in enumerate(X_):
        k = np.clip((x - px[0]) / bay, 0, n - 1 - 1e-6); j = int(k); f = k - j; z0 = zp(j) * (1 - f) + zp(j + 1) * f; belly = (.34 + .10 * math.sin(j * 1.9 + ph[1])) * (4 * f * (1 - f)) ** .85; out = max(0, px[0] - x) + max(0, x - px[-1])
        for m, v in enumerate(np.linspace(0, 1, nv)): y = D / 2 - D * v; e = (2 * v - 1) ** 4; G_[i, m] = (x + .03 * math.sin(v * 6 + j), y - .10 * v * math.sin(x * 2.3 + ph[2]) - .05 * math.sin(x * 5 + ph[4]) * e, z0 + r + .005 - belly * (1 - .10 * e) - out * 1.4 + .022 * math.sin(v * 9 + x * 5 + ph[3]) * min(1, belly * 6) - .10 * e * min(1, belly * 5))
    cloth(b, G_, CREAMY, s("c"), .0034, Z, grime=.06); [hem(b, G_[:, k], CREAMY, k + 7) for k in (0, -1)]
    for i, x in enumerate(px):
        bar(b, (x, D / 2 + .34, zp(i)), (x, -D / 2 - .30, zp(i)), r, s("p", i), POST, 11, wob=.004, taper=.04)
        for y in (-D / 2 + .12, .0, D / 2 - .12): tie(b, (x, y, zp(i)), Y, r + .005, s("t", i, y), .12)
    P = []
    for k in range(3): j = k % (n - 1); c = (px[j] + px[j + 1]) / 2 + g.uniform(-.3, .3); u = int(np.argmin(np.abs(X_ - c))); v = int(g.integers(6, nv - 9)); q = G_[u:u + 5, v:v + 5] + Z * .0045; cloth(b, q, CREAMY, s("pt", k), .0024, Z, vo=.37 * k, grime=.1); b.C[-1][:, 3] = .95                    # patches
    return res(b, (), pivot="middle of the canvas at the height of its poles: hang the poles on frames, walls or posts about 2.6 m above the ground", view=dict(az=-68, eye=-1.0, ground=False, ground_z=-2.6, fill=1.0, refs=False), close=dict(at=(-.9, -D / 2, -.05), dist=1.7, az=-80, pitch=-14), connections=[(f"pole_{i + 1}", (float(x), 0, round(zp(i), 3)), (0, 1, 0)) for i, x in enumerate(px)], notes=f"Cream canvas over {n} poles, {L:.1f} x {D:.1f} m, with deep bellies between them, patches and cords. Roof for the rows of stalls behind the first one. Without collision (too high to walk into at 2.6 m).")
def lamp(seed):
    """Heavy market lamp: stepped green housing under a wide flat brim, below it a flared skirt of thick ribbed prism glass, open at the bottom."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); loop(b, (0, 0, -.028), .028, .0058, Y, IRON, s("r"), 22, 8); z = -.062
    lathe(b, [(0, z + .014), (.017, z + .012), (.022, z + .003), (.022, z - .012), (.046, z - .022), (.054, z - .036), (.054, z - .092), (.066, z - .098), (.066, z - .112), (.057, z - .118), (.057, z - .136), (.078, z - .146), (.140, z - .168), (.1765, z - .188), (.1800, z - .194), (.1800, z - .206), (.1755, z - .207), (.1735, z - .197), (.137, z - .177), (.080, z - .158), (0, z - .154)][::-1], (0, 0, 0), Z, 48, GIRON, s("sh"), closed=False, grime=.5)
    for k in range(8): a = k * math.pi / 4; e = A([math.cos(a), math.sin(a), 0]); beam(b, e * .053 + Z * (z - .044), e * .053 + Z * (z - .088), .006, .012, GIRON, s("fin", k), up=e, step=.05, r=.001, amp=0)
    for k in range(3): a = k * 2 * math.pi / 3 + .5; e = A([math.cos(a), math.sin(a), 0]); bolt(b, e * .066 + Z * (z - .105), e, .0065, s("bo", k))
    zt = z - .158; lathe(b, [(.098, zt + .006), (.110, zt + .004), (.110, zt - .022), (.103, zt - .026), (.098, zt - .022)][::-1], (0, 0, 0), Z, 40, LBRASS, s("col"), closed=True, grime=.5)
    n = 36; a = np.arange(n * 2 + 1) * np.pi / n; Q = [(.094, .004), (.096, -.024), (.106, -.050), (.121, -.095), (.135, -.140), (.1385, -.150)]; f = lambda i, j: 1 + (.022 if i % 2 else -.022) * (0 < j < 5); G_ = A([[(rr * f(i, j) * math.cos(q), rr * f(i, j) * math.sin(q), zt + h) for j, (rr, h) in enumerate(Q)] for i, q in enumerate(a)]); slab_grid(b, G_[::-1], .0045, LGLASS, s("gl"), grime=.05)
    for rr, h in ((.1095, -.058), (.1240, -.104)): loop(b, (0, 0, zt + h), rr, .0028, Z, LGLASS, s("rg", h), 48, 6)                                        # two rings pressed into the glass
    loop(b, (0, 0, zt - .152), .1385, .0052, Z, LGLASS, s("rim"), 48, 8)
    lathe(b, [(0, zt - .113), (.009, zt - .1118), (.0175, zt - .1080), (.0250, zt - .1015), (.0302, zt - .0930), (.0325, zt - .0830), (.0318, zt - .0720), (.0285, zt - .0600), (.0235, zt - .0490), (.0185, zt - .0390), (.0160, zt - .0300), (.0150, zt - .012), (0, zt - .012)], (0, 0, 0), Z, 32, LGLOW, s("bulb"), closed=False); lathe(b, [(0, zt - .036), (.0190, zt - .036), (.0195, zt + .010), (0, zt + .010)], (0, 0, 0), Z, 18, LBRASS, s("so"), closed=False)
    return res(b, [disc_hull(.180, z - .207, z - .10, 12), disc_hull(.142, zt - .156, zt, 10)], pivot="top of the ring; hang it on a hook of the frame", view=dict(az=-112, ground=False, ground_z=-.50, eye=-.36, lens=62, fill=.86, target_z=-.20, refs=False), close=dict(at=(0, 0, -.27), dist=.58, az=-106, pitch=-14), connections=[("light", (0, 0, round(zt - .08, 3)), (0, 0, -1))], notes="Large market lamp: green enamel housing with a flat brim 0.36 m wide and a flared skirt of ribbed prism glass, open below. 0.38 m long. Point light of about 2700 K at the connection point `light`.")
def row(seed):
    """Six metres of the stalls behind the first one: posts, plank tables with goods under cream canvas; simple enough for whole rows."""
    b = PBuf(); g = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); H = []; L = 6.0
    for x in (-3.0, 0., 3.0):
        for y, h in ((-1.1, 2.75), (1.1, 2.45)): bar(b, (x, y, -.03), (x + g.normal(0, .02), y, h), .050, s("p", x, y), POST, 10, wob=.008, taper=.12); H.append(box_hull(x - .05, x + .05, y - .05, y + .05, 0, h))
        bar(b, (x, 1.45, 2.36), (x, -1.45, 2.70), .036, s("r", x), POST, 9, wob=.006, taper=.08)
    [bar(b, (-3.35, y, z), (3.35, y, z), .036, s("l", y), POST, 9, wob=.008, taper=.08) for y, z in ((-1.17, 2.60), (1.17, 2.32))]
    nu, nv = 72, 20; X_ = np.linspace(-3.4, 3.4, nu); ph = g.uniform(0, 6.283, 5); G_ = np.zeros((nu, nv, 3))
    for i, x in enumerate(X_):
        k = min(abs(x + 3), abs(x), abs(x - 3)); sag = 1 - math.exp(-k / .5)
        for m, v in enumerate(np.linspace(0, 1, nv)): y = 1.50 - 3.12 * v; zz = 2.36 + (1.45 - y) * .1172 + .042; f = max(0., (v - .945) / .055); G_[i, m] = (x, y if f == 0 else -1.45 - .03 * math.sin(x * 9 + ph[1]) * f, zz - (.10 + .20 * math.sin(math.pi * v) ** .9) * sag - .34 * f * (.8 + .2 * math.sin(x * 2.3 + ph[2])) + .014 * math.sin(x * 9 + 4 * v + ph[3]) * sag)
    cloth(b, G_, CREAMY, s("c"), .0036, Z, grime=.08); hem(b, G_[:, -1], CREAMY, 3, .008)
    for i, (x0, x1, y, d, hh) in enumerate(((-2.85, -.20, -.72, .72, .80), (.20, 2.85, -.70, .70, .76), (-2.7, 2.5, .72, .55, .84))):
        for k in range(3): beam(b, (x0, y - d / 2 + d / 3 * (k + .5), hh - .016), (x1, y - d / 2 + d / 3 * (k + .5), hh - .016), d / 3 - .008, .032, POST, s("tb", i, k), up=Z, step=(.4, .08, .04), r=.004, amp=.002, grime=.7)
        for x in (x0 + .22, x1 - .22): [beam(b, (x, y + e * (d / 2 - .06), 0), (x, y + e * (d / 2 - .06), hh - .032), .055, .055, POST, s("lg", i, x, e), up=X, step=.4, r=.005, amp=.002, grime=.7) for e in (-1, 1)]; beam(b, (x, y - d / 2 + .04, hh - .06), (x, y + d / 2 - .04, hh - .06), .045, .055, POST, s("cr", i, x), up=Z, step=.3, r=.004, amp=.001)
        H.append(box_hull(x0, x1, y - d / 2, y + d / 2, 0, hh)); x = x0 + .30; n = 0
        while x < x1 - .28: w = g.uniform(.38, .52); kind = int(g.integers(0, 5)); goods(b, (x + w / 2 - .12, y, hh), w, min(.42, d - .16), kind, s("g", i, n)); x += w + g.uniform(.03, .14); n += 1
    return res(b, H, pivot="middle of the row on the ground; customers at -Y (Unreal: +Y)", view=dict(az=-68, eye=1.65, fill=1.0, ground_z=0., target_z=1.25), close=dict(at=(-1.2, -.9, 1.1), dist=2.3, az=-70, pitch=12), connections=[("start", (-3.0, 0, 0), (-1, 0, 0)), ("end", (3.0, 0, 0), (1, 0, 0))], notes="Row of market stalls for the middle distance, 6 m long: canvas on poles, plank tables, boxes with fish, pears, onions and greens in simple form. The next row joins 6 m further on (both share the posts at the joint: leave them or bury one). For the front use ORRA-0379_LashedStall_Frame with single goods.")
def goods(b, c, w, d, kind, seed):
    """Low box with simple goods in it."""
    g = np.random.default_rng(seed); c = A(c, float); h = .15
    for e in (-1, 1): beam(b, c + (-w / 2, e * (d / 2 - .008), h / 2), c + (w / 2, e * (d / 2 - .008), h / 2), .016, h, POST, key_seed(seed, "a", e), up=Z, step=.3, r=.002, amp=.0008, grime=.6); beam(b, c + (e * (w / 2 - .008), -d / 2 + .018, h / 2), c + (e * (w / 2 - .008), d / 2 - .018, h / 2), .016, h, POST, key_seed(seed, "b", e), up=Z, step=.3, r=.002, amp=.0008, grime=.6)
    beam(b, c + (-w / 2 + .016, 0, .085), c + (w / 2 - .016, 0, .085), d - .034, .02, POST, seed, up=Z, step=.3, r=.002, amp=.001, grime=.9)
    if kind == 0:
        for i in range(6): lay_simple(b, c + (-w / 2 + .05 + i * (w - .10) / 6, g.uniform(-.03, .03) - d * .32, .125), min(d * .92, .36), key_seed(seed, i))
    else:
        name, r = (("pear", .040), ("onion", .038), ("greenapple", .037), ("squash", .070))[(kind - 1) % 4]
        for i, x in enumerate(np.arange(-w / 2 + r + .010, w / 2 - r, r * 2.02)):
            for j, y in enumerate(np.arange(-d / 2 + r + .010, d / 2 - r, r * 2.02)): q = 1 - .5 * ((2 * x / w) ** 2 + (2 * y / d) ** 2); om.fruit(b, c + (x + g.normal(0, .004), y + g.normal(0, .004), .100 + r * .8 + .045 * q + g.uniform(-.006, .010)), r * g.uniform(.92, 1.06), name, key_seed(seed, i, j), unit(A([g.normal(0, .5), g.normal(0, .5), 1.])), n=7, stem=False)
def lay_simple(b, p, L, seed):
    """Fish of a dozen faces for the middle distance."""
    g = np.random.default_rng(seed); k = 7; x = np.array([0, .10, .30, .55, .80, .93, 1.]); hw = np.array([.004, .045, .075, .065, .025, .015, .06]); th = np.array([.003, .03, .05, .045, .018, .008, .003]); a = np.arange(6) * np.pi / 3; V = np.stack([p[0] + np.cos(a)[None] * hw[:, None] * L, p[1] + x[:, None] * L + 0 * a[None], p[2] + np.sin(a)[None] * th[:, None] * L + .02], -1).reshape(-1, 3); I = np.arange(k * 6).reshape(k, 6); J = np.roll(I, -1, 1); F = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4); s_ = np.abs((np.arange(6) / 6 * 2 + .5) % 2 - 1); uv = np.stack([np.repeat(.004 + .96 * x, 6), .40 + .55 * np.tile(s_, k)], 1); c = V.mean(0); q = V[F]; n = np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]); F = F if np.einsum("ij,ij->i", n, q.mean(1) - c).sum() > 0 else F[:, ::-1]; E = [[I[e, 0], I[e, i], I[e, i + 1], -1] for e, od in ((0, 1), (k - 1, 0)) for i in range(1, 5)]; T_ = A(E)[:, :3]; o_ = np.einsum("ij,ij->i", np.cross(V[T_[:, 1]] - V[T_[:, 0]], V[T_[:, 2]] - V[T_[:, 0]]), V[T_].mean(1) - c) < 0; E = A([[e[0], e[2], e[1], -1] if w_ else e for e, w_ in zip(E, o_)]); F = np.vstack([F, E]); b.add(V, F, uv[np.where(F >= 0, F, F[:, :1])], np.tile(A([.4, 0, .1, g.random()], float), (len(V), 1)), SILVER)
ROWS = [(379, "LashedStall_Frame", frame), (379, "LashedStall_BillowingCloth", billow), (379, "CanvasSwags_Cream5m", swag), (379, "CornerSail_TwoPosts", corner_sail), (264, "MarketLamp_PrismGlass", lamp), (1378, "MarketRow_Behind6m", row)]
