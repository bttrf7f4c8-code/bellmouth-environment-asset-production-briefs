"""Street of the bakery: awning over the whole shop front, running water for the stone channel."""
from ak_shop import *
from ak_shop import skin, ring
from orra_fittings import bolt
import orra_core as core
from kit_tint import tint_instance
A = np.array; V3 = lambda *a: A(a, float); Z3 = V3(0, 0, 1); CREAMC = "M_BM_SailCanvas"
P_TEAL = tint_instance("M_BM_PaintedTimber", "BlueGreen", (.07, .145, .15), masked=True)          # the paint of the shop front it belongs to
def cloth(b, P, mat, seed, t=.003, shade=.55, grime=.35, up=(0, -.3, 1.), **k):
    P = A(P, float); n = np.cross(P[1, 0] - P[0, 0], P[0, 1] - P[0, 0]); up = A(up, float)
    if "uv" in k and n @ up <= 0: k["uv"] = A(k["uv"])[::-1]
    return skin(b, P if n @ up > 0 else P[::-1], mat, seed % 999, t, grime, shade=shade, swap=True, **k)
def awning_full(seed):
    """Origin: middle of the shop front on the wall face, z = 0 at the axis of the roller (2.42 m above the floor)."""
    ctx = Ctx(seed); b = ctx.b; g = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); a = 3.36; yr = -.150; F = V3(0, -1.50, -.48); arms = (-3.27, -1.44, 1.28, 3.27)
    T(b, -a, 0, -.052, .052, .046, .086, P_TEAL, s("wb"), "u", r=.004); T(b, .0, a, -.052, .052, .046, .086, P_TEAL, s("wb2"), "u", r=.004)                       # wall board in two lengths, scarf at the middle
    for x in np.linspace(-a + .06, a - .06, 7): bx(b, FR, x - .020, x + .020, -.060, .060, -.030, .046, IRON, 5, "w", r=.002); bx(b, FR, x - .013, x + .013, -.034, .034, .086, .178, IRON, 5, "w", r=.002); bolt(b, (x, -.087, .040), (0, -1, 0), .008, seed=s("bo", x))
    rod(b, (-a, yr, 0), (a, yr, 0), .038, CREAMC, 6, 16)
    for e in (-1, 1): lathe(b, [(0, 0), (.034, 0), (.034, .008), (.014, .012), (.014, .026), (0, .028)], (e * a, yr, 0), (e, 0, 0), 16, BRASS, 7)
    ring(b, (a + .045, yr, -.018), .018, .005, (0, 1, 0), BRASS, 5, 14, 6); rod(b, F + (-a, 0, 0), F + (a, 0, 0), .021, P_TEAL, 5, 12)
    for x in arms:
        q = V3(x, -.045, -.84); rod(b, q, F + (x, .004, -.006), .0115, IRON, 6, 10); bx(b, FR, x - .028, x + .028, -.95, -.74, -.040, .006, IRON, 7, "v", r=.002); bx(b, FR, x - .010, x + .010, -.885, -.795, .004, .060, IRON, 7, r=.002); rod(b, q - (.026, 0, 0), q + (.026, 0, 0), .0075, IRON, 5, 8); [bolt(b, (x, -.006, z), (0, -1, 0), .009, seed=s("b", x, z)) for z in (-.925, -.765)]
        lathe(b, [(.0225, -.016), (.031, -.014), (.031, .014), (.0225, .016)], F + (x, 0, 0), (1, 0, 0), 14, IRON, 8)
    nx, nv = 121, 19; X_ = np.linspace(-a + .015, a - .015, nx); v = np.linspace(0, 1, nv); y0, z0 = yr - .010, .040; y1, z1 = F[1] - .038, F[2] + .038; P = np.zeros((nx, nv, 3)); ph = g.uniform(0, 6.28, 6); rib = A((-a,) + arms + (a,))
    for i, x in enumerate(X_):
        d = 1 - math.exp(-float(np.min(np.abs(rib - x))) / .30); fold = .008 * math.sin(x * 9.1 + ph[0]) + .006 * math.sin(x * 15.7 + ph[1]) + .010 * math.sin(x * 3.3 + ph[2]); m = np.sin(v * np.pi)
        P[i] = np.c_[np.full(nv, x) + .012 * np.sin(v * 5 + ph[3]) * math.sin(x * 2.1), y0 + (y1 - y0) * v, z0 + (z1 - z0) * v - (.050 + .030 * d) * m ** .9 + fold * m ** .7 * (.4 + .6 * v)]
    cloth(b, P, CREAMC, s("cl"), .0032, .56, .30); E = P[:, -1] - (0, .003, .004); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(E, axis=0), axis=1))]; n = 241; q = np.linspace(0, L[-1], n); P0 = np.stack([np.interp(q, L, E[:, k]) for k in range(3)], 1); W = np.linspace(0, 1, 8)
    hh = .128 + .010 * np.sin(q * 2.3 + ph[4]) + .006 * np.sin(q * 7.7 + ph[5]); G = np.stack([P0 - V3(0, 1, 0) * (.004 + (.016 * np.sin(q * 11 + ph[0]) + .008 * np.sin(q * 23 + ph[1])) * w ** 1.3)[:, None] - Z3 * (hh * w - .004)[:, None] for w in W], 1); cloth(b, G, CREAMC, s("va"), .0032, .56, .34, up=(0, -1, 0)); tube(b, G[:, -1] - (0, .0016, -.002), .0048, CREAMC, 6, 5, grime=.7)           # straight hanging edge with a corded hem
    ctx.hulls.append([(x, y, z) for x in (-a, a) for y, z in ((0, .05), (0, -.05), (F[1] - .02, F[2] + .03), (F[1] - .02, F[2] - .05))])
    return done(ctx, module=None, pivot="middle of the 7 m shop front on the wall face, z = 0 at the roller axis (2.42 m above the floor)", connections=[("wall", (0, 0, 0), (0, 1, 0)), ("crank", (a + .045, yr, -.018), (1, 0, 0))], view=dict(az=-60, ground_z=-2.57, eye=1.5, fill=1.05, ring=False), close=dict(at=(2.2, -.9, -.2), az=-52, pitch=6, dist=2.6), notes="Cream awning over the whole front of ORRA-1063_BakeryFront_Front, 6.72 m wide, reach 1.50 m, on four drop arms: the outer two sit on the brick piers, the inner two on the posts beside the counter. Takes the place of ORRA-1063_BakeryFront_Awning. Place it at x = 3.50, z = 2.42 of the front. Lower edge of the cloth 1.83 m above the floor, 1.98 m above the street; the door opens below it.")

def arcade_start(seed):
    """Left end of the arcade of the wash fountain: the bay carries only the wall to the right of its first pier; these blocks fill the left half. Same origin as the bay."""
    ctx = Ctx(seed); b = ctx.b; w, D_, zs = .26, .46, 2.18; ztop = zs + 1.24 + .62
    for z0, h in ((zs, .42), (zs + .42, .40), (zs + .82, .38), (zs + 1.20, ztop - zs - 1.20)): hew(b, (w - .003, D_, h - .006), (-w / 2 - .0015, D_ / 2, z0 + h / 2), I3, LIME, key_seed(seed, "st", z0), r=.014, amp=.005, chips=.016, moss=.15)
    hew(b, (w + .06, D_ + .16, .13), (-(w + .06) / 2, D_ / 2, ztop + .065), I3, LIME, key_seed(seed, "cap"), r=.026, amp=.005, chips=.02, moss=.4); ctx.hbox(-w, 0, 0, D_, zs, ztop + .13)
    return done(ctx, module=None, pivot="as ORRA-1241_WashFountain_ArcadeBay: centre line of its first pier (x = 0), front face at y = 0, z = 0 at grade", connections=[("bay", (0, 0, 0), (1, 0, 0))], view=dict(az=-124, ground_z=zs, eye=1.5, fill=.9, ring=False), close=dict(at=(-.1, 0, 2.9), az=-124, pitch=8, dist=1.9), notes="Closes the left-hand end of a row of ORRA-1241_WashFountain_ArcadeBay, as ORRA-1241_WashFountain_ArcadeEnd closes the right-hand end. Place it at the same point and the same yaw as the first bay; it stands on the capital of that bay's pier and has no foot of its own.")

# ---------------------------------------------------------------- running water
from water_base import WSURF, WFALL, pfield, n2, wres
CW = .34; DISH = lambda y: .070 * np.clip(np.sin(np.pi * np.clip(y / CW, 0, 1)), 0, 1) ** .85
WL = -.030                                                       # water level at the start of a run; the run is level, like the channel piece
def _bank(z): y = np.linspace(0, CW / 2, 200); return float(np.interp(-z, DISH(y), y))
def _water(b, x0, x1, seed, period=2., drop=None, nx=None):
    """Sheet of water in the dish of ORRA-0110: braided ripples that run downstream, foam where stones stand up. drop(x) lowers the surface towards a grate."""
    e = _bank(WL) - .006; nx = nx or int((x1 - x0) / .0135) + 1; x = np.linspace(x0, x1, nx)[:, None]; y = np.linspace(e, CW - e, 31)[None]; c = (y - CW / 2) / (CW / 2 - e); a = 2 * math.pi * x / period; X = np.broadcast_to(x, (nx, 31)); Y = np.broadcast_to(y, X.shape); r = 1.1
    P = lambda k, sd: n2(r * np.cos(a) * k + 5, r * np.sin(a) * k + y * 9 * k, 1., seed + sd, 3); w1, w2 = P(1.1, 1), P(2.6, 2); lines = np.sin(2 * math.pi * (7 * x / period) + 5 * np.abs(c) + 2.2 * w1) * np.exp(-np.abs(c) * 1.2); k = 1 - np.abs(c) ** 3
    Z = WL + (.0040 * w1 + .0030 * w2 + .0022 * lines) * k; Z = Z + (0 if drop is None else drop(X)); f = np.clip(.10 + .95 * sstep(.18, .62, w1 + .35 * lines) + .35 * sstep(.75, 1., np.abs(c)) * (.5 + .8 * w2), 0, 1) * .85; U = np.stack([X, Y], -1); C = np.stack([0 * Z + .12 + .20 * k, f, 0 * Z + .75, 0 * Z + .5], -1); pfield(b, X, Y, Z, C, [WSURF], UV=U); return b
def WR(*P):
    """Picture of a water piece in its stone channel: the ground starts at the outline P."""
    P = A(P, float); q = np.concatenate([a + (b - a) * np.linspace(0, 1, 9)[:-1, None] for a, b in zip(P, np.roll(P, -1, 0))]); return dict(az=-60, eye=1.1, lens=42, refs=False, outline=q)
def channel_run(seed):
    b = Buf(); _water(b, 0, 2., seed); return wres(b, "same origin as ORRA-0110_DrainageChannel (start of the run on the road edge)", WL, [("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0))], "Water running in the stone channel ORRA-0110: ripples and foam lines, 30 mm below the road. Repeats every 2 m; move the normal map along +X in the material (0.6 m a second).", module=(2, 0, 0), stage=[("ORRA-0110_DrainageChannel", (0, 0, 0))], view=WR((.005, .005), (1.995, .005), (1.995, .495), (.005, .495)), close=dict(at=(1, .17, -.03), dist=.9, pitch=26, az=-70))
def channel_grate(seed):
    """Last half metre before the grate: the water speeds up and falls through the bars as a torn sheet."""
    b = Buf(); d = lambda X: -.030 * sstep(.30, .56, X) ** 1.4; _water(b, 0, .56, seed, 2., d); g = np.random.default_rng(seed); e = _bank(WL)
    m = 121; y = np.linspace(e, CW - e, m)[None]; t = np.linspace(0, 1, 12)[:, None]; s = n2(y * 34, 0 * y, 1., seed + 5, 3); q = n2(y * 90, 0 * y, 1., seed + 6, 2); L = .070 + .035 * s + .012 * q                       # one torn sheet over the edge, ragged below
    X = .558 + (.040 + .016 * s) * t ** .8 + .0035 * q * t; Zs = WL + d(np.full((1, 1), .56)) - .001 - L * t ** 1.4; Y = y + .003 * s * t; X, Y, Zs = np.broadcast_arrays(X, Y, Zs); pfield(b, X, Y, Zs, np.stack([0 * X + .2, np.clip(.22 + .45 * t + .55 * s + .25 * q, 0, .95) + 0 * X, 0 * X + 1., 0 * X + .5], -1), [WFALL], UV=np.stack([X + Zs, Y], -1))
    return wres(b, "same origin as the last channel piece before a grate; the grate ORRA-0111 starts at x = 0.50", WL, [("start", (0, 0, 0), (-1, 0, 0))], "End of the running water: over half a metre of channel the surface drops and falls as a torn sheet through the first bars of the grate ORRA-0111_DrainGrate, which stands at x = 0.50.", module=(.5, 0, 0), stage=[("ORRA-0110_DrainageChannel", (-1.5, 0, 0)), ("ORRA-0111_DrainGrate", (.5, 0, 0))], view=WR((-1.495, .005), (.995, .005), (.995, .335), (.5, .335), (.5, .495), (-1.495, .495)), close=dict(at=(.45, .17, -.05), dist=.6, pitch=24, az=-60))
