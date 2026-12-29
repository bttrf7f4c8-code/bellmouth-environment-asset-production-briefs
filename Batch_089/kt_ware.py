"""Ware of the kitchen shelves and the table: speckled crock, ink-blue jug, jar of golden plums, bowls with a blue rim, small brown pot, copper pot with two ears, bowl of fruit, stone mortar, mug, lavender jar.

z = 0 is the shelf or table that a piece stands on."""
from np_base import *
import orra_core as core
from orra_core import tube, box_hull, blob, fbm, worley, sstep, ramp, mix, col, finish, warp, noise3
from orra_props import disc_hull, lathe
from orra_rooms import rnd
from orra_market import fruit
from orra_fittings import res
from orra_rooms import CREAM, OILED
from kit_base import KCOP, GLASS, sweep, nrm_rows
from kv_base import tb_view
from st_paving import SLAB
CAT = "Kitchen, bakery and dining"; A = np.array; PIVT = "centre of the base, resting on a table or shelf"
BANDS = ("mug", "jar", "crock", "jug")
def tex_glazes(out, n=2048):
    """Four glazes as four bands, each runs once round a pot (U) and from the foot to the lip (V): mug, lavender jar, crock, jug."""
    m = n // 4; O = np.ones((m, n, 3), np.float32); RGB, HH, RR = [], [], []
    for k, nm in enumerate(BANDS):
        full = lambda fx, fy, o, s, *q: fbm(n, fx, fy, o, s, *q)[:m]
        v = np.repeat((1 - (np.arange(m) + .5) / m)[:, None], n, 1); lo, mid, fine, sp = full(6, 6, 5, 9000 + k * 10), full(22, 22, 5, 9001 + k * 10), full(200, 200, 2, 9002 + k * 10), worley(n, 120, 9003 + k * 10); f1, cid = sp[0][:m], sp[2][:m]; sp2 = worley(n, 46, 9004 + k * 10); f2, c2 = sp2[0][:m], sp2[2][:m]
        if nm == "mug":
            body = ramp(np.clip(.55 + .3 * lo + .2 * mid, 0, 1), [(0, (.40, .33, .245)), (.5, (.53, .46, .36)), (1, (.64, .575, .47))]); body = mix(body, col(.27, .17, .10) * O, .75 * sstep(.20, .08, f1) * (cid > .62)); blue = ramp(np.clip(.50 + .34 * lo + .24 * mid + .1 * fine, 0, 1), [(0, (.030, .062, .100)), (.5, (.055, .115, .180)), (1, (.115, .205, .290))])
            e = .50 + .10 * lo + .16 * mid + .10 * full(60, 40, 4, 9041); a = sstep(-.05, .035, v - e); hole = sstep(.30, .16, f2 + .10 * mid) * (c2 > .30) * sstep(.42, .0, v - e); a = np.clip(a - hole, 0, 1); isl = sstep(.24, .12, f1) * (cid > .35) * sstep(-.34, -.05, v - e); a = np.maximum(a, isl * .9); rgb = mix(body, blue, a); lip = sstep(.945, .985, v); rgb = mix(rgb, col(.44, .36, .26) * O, .85 * lip * np.clip(.8 + mid, 0, 1)); h = .30 * a + .05 * mid; ro = .34 - .12 * a + .10 * (1 - a)
        elif nm == "jar":
            body = ramp(np.clip(.55 + .32 * lo + .2 * mid, 0, 1), [(0, (.36, .29, .205)), (.5, (.50, .425, .315)), (1, (.63, .56, .44))]); body = mix(body, col(.30, .19, .10) * O, .55 * sstep(.22, .10, f1) * (cid > .55)); dark = ramp(np.clip(.5 + .34 * lo + .24 * mid, 0, 1), [(0, (.030, .055, .055)), (.5, (.050, .092, .088)), (1, (.110, .165, .150))])
            u = np.arange(n) / n; e = .40 + 0 * u; g = np.random.default_rng(9055)
            for i in range(17): c, w, H = (i + g.uniform(-.35, .35)) / 17, g.uniform(.010, .024), g.uniform(.04, .30); d = np.abs((u - c + .5) % 1 - .5) / w; e = np.maximum(e, .36 + H * np.exp(-d ** 2.2))
            a = sstep(-.018, .020, e[None] - v + .06 * mid + .025 * full(80, 30, 3, 9056)); top = sstep(.80, .87, v + .05 * mid); a = np.clip(np.maximum(a, top) - .8 * sstep(.22, .10, f2) * (c2 > .72), 0, 1); rgb = mix(body, dark, a); rgb = mix(rgb, col(.42, .33, .20) * O, .8 * sstep(.955, .985, v)); h = .28 * a + .05 * mid; ro = .30 - .08 * a
        elif nm == "crock":
            t = np.clip(.60 + .34 * lo + .20 * mid + .06 * fine, 0, 1); rgb = ramp(t, [(0, (.40, .345, .27)), (.45, (.555, .50, .415)), (1, (.70, .655, .57))]); st = sstep(.10, .5, full(9, 3, 5, 9031)) * sstep(.95, .3, v); rgb = mix(rgb, col(.42, .27, .14) * O, .45 * st); rgb = mix(rgb, col(.29, .165, .085) * O, .85 * sstep(.24, .10, f1) * (cid > .45) * np.clip(.35 + 1.2 * mid + .5 * lo, 0, 1)); chip = sstep(.22, .10, f2) * (c2 > .80); rgb = mix(rgb, col(.40, .235, .135) * O, .8 * chip)
            rgb = mix(rgb, col(.34, .215, .125) * O, .75 * np.clip(sstep(.955, .985, v) + sstep(.060, .020, v), 0, 1)); h = .10 * mid + .06 * fine - .35 * chip; ro = .40 + .10 * st + .2 * chip
        else:
            t = np.clip(.46 + .34 * lo + .26 * mid + .06 * fine, 0, 1); rgb = ramp(t, [(0, (.018, .040, .062)), (.45, (.034, .074, .108)), (.8, (.062, .130, .170)), (1, (.120, .215, .245))]); run = sstep(.24, .52, full(40, 5, 5, 9034)) * sstep(.98, .45, v); rgb = mix(rgb, col(.30, .235, .125) * O, .42 * run); rgb = mix(rgb, col(.36, .27, .155) * O, .7 * np.clip(sstep(.968, .99, v) + sstep(.045, .015, v), 0, 1)); chip = sstep(.18, .08, f2) * (c2 > .84); rgb = mix(rgb, col(.42, .30, .19) * O, .8 * chip); h = .12 * run + .06 * mid - .3 * chip; ro = .24 + .10 * run + .2 * chip
        RGB.append(rgb); HH.append(h); RR.append(ro)
    finish(out, "KitchenGlazes", 1., np.concatenate(RGB[::-1]), np.concatenate(HH[::-1]), np.concatenate(RR[::-1]), ao_px=(2, 6))
GLZ = register_material("M_BM_KitchenGlazes", 1., tex_glazes)
def wrap(b, P, wall, band_, seed, n=48, c=(0, 0, 0), H=None, floor=.008, inner=None):
    """Turned pot with the outline P (radius, height); the glaze band runs once round it, the inside takes the plain upper edge of the band."""
    P = [tuple(map(float, p)) for p in P]; H = H or P[-1][1]; k = BANDS.index(band_); g = np.random.default_rng(seed); u0 = g.random(); I = [(max(x - wall, .002), max(z, floor)) for x, z in P[::-1] if z > floor * 1.2]; q = PBuf(); lathe(q, [(0, 0)] + P + [((P[-1][0] + I[0][0]) / 2, P[-1][1] + wall * .35)] + I + [(0, floor)], n=n, mat=GLZ, seed=seed, closed=False, grime=.2)
    V, F = q.V[-1], q.F[-1]; f = np.where(F >= 0, F, F[:, :1]); T = V[f]; a = np.arctan2(T[..., 1], T[..., 0]); a0 = a[:, :1]; pole = np.hypot(T[..., 0], T[..., 1]) < 1e-6; a = np.where(pole, np.nan, a); m_ = np.nanmean(np.where(np.isnan(a), np.nan, np.exp(1j * a)), axis=1); mid_ = np.angle(m_)[:, None]; a = np.where(np.isnan(a), mid_, mid_ + np.angle(np.exp(1j * (a - mid_)))); r_out = np.interp(T[..., 2], [p[1] for p in P], [p[0] for p in P]); ins = (np.hypot(T[..., 0], T[..., 1]) < r_out - wall * .5).all(1); v = np.clip(T[..., 2] / H, 0, 1); v = np.where(ins[:, None], .86 + .06 * v, v)
    q.U[-1] = np.stack([a / (2 * np.pi) + u0, (k + .012 + .976 * v) / 4], -1); return b.merge(q.xform(t=A(c, float)))
def glazed(b, band_, v0, v1):
    """The part added last (handle, lid, knob) takes its colour from the heights v0 to v1 of a glaze band."""
    k = BANDS.index(band_); V = b.V[-1]; F = b.F[-1]; f = np.where(F >= 0, F, F[:, :1]) - sum(len(q) for q in b.V[:-1]); T = V[f]; d = np.ptp(V, axis=0).max(); u = (T[..., 0] + .6 * T[..., 1]) / .30 + .31; v = v0 + (v1 - v0) * (T[..., 2] - V[:, 2].min()) / max(np.ptp(V[:, 2]), 1e-6); b.U[-1] = np.stack([u, (k + .012 + .976 * v) / 4], -1); return b
def crock(seed):
    b = PBuf(); wrap(b, [(.074, 0), (.080, .004), (.088, .020), (.094, .070), (.095, .150), (.090, .186), (.074, .208), (.066, .216), (.066, .226), (.074, .230), (.076, .238), (.074, .244)], .007, "crock", seed, 56, H=.262)
    rnd(b, [(0, .240), (.062, .240), (.063, .2465), (.079, .2465), (.081, .251), (.078, .256), (.050, .262), (.018, .266), (0, .266)], (0, 0, 0), GLZ, seed + 1, 48); glazed(b, "crock", .60, .94); rnd(b, [(0, .264), (.010, .264), (.008, .270), (.016, .278), (.015, .287), (.007, .292), (0, .292)], (0, 0, 0), GLZ, seed + 2, 24); glazed(b, "crock", .955, .985)
    return res(b, [disc_hull(.096, 0, .200, 10), disc_hull(.080, .200, .292, 10)], pivot=PIVT, view=tb_view(.14, 64, .84, .16), close=dict(at=(0, 0, .16), dist=.48, az=-70, pitch=12), notes="Storage crock with lid, cream glaze with rust specks and worn brown edges. 0.29 m high, 0.19 m across. The lid is part of the mesh.")
def jug(seed):
    b = PBuf(); H = .255; wrap(b, [(.052, 0), (.057, .004), (.074, .040), (.086, .090), (.084, .130), (.066, .172), (.056, .196), (.055, .222), (.060, .240), (.064, H)], .006, "jug", seed, 56); s = lambda V: np.exp(-(np.arctan2(V[:, 1], V[:, 0]) / .30) ** 2) * sstep(.205, H, V[:, 2])
    b.V[-1] = b.V[-1] + s(b.V[-1])[:, None] * np.array([.020, 0, .005]); p = path(seed, [(-.054, 0, .226), (-.088, 0, .243), (-.118, 0, .218), (-.120, 0, .170), (-.100, 0, .125), (-.080, 0, .110)], 0, 26); sweep(b, p, Y, nrm_rows(np.cross(Y, np.gradient(p, axis=0))), np.interp(np.linspace(0, 1, 26), [0, .2, .8, 1], [.028, .021, .018, .026]), .0105, GLZ, seed + 1, 10, 2.4, .2); glazed(b, "jug", .25, .90)
    return res(b, [disc_hull(.087, 0, .15, 10), disc_hull(.066, .15, H, 10), box_hull(-.125, -.05, -.014, .014, .10, .245)], pivot=PIVT + "; the lip points to +X, the handle to -X", view=tb_view(.12, 64, .84, .16), close=dict(at=(0, 0, .15), dist=.48, az=-70, pitch=12), notes="Tall bellied jug in ink-blue glaze with ochre runs, pulled lip and strap handle. 0.26 m high.")
def plums(seed):
    b = PBuf(); g = np.random.default_rng(seed); r, H = .049, .152
    rnd(b, [(0, .001), (r * .92, .001), (r, .007), (r, H * .80), (r * .84, H * .90), (r * .86, H), (r * .80, H), (r * .78, H * .90), (r * .955, H * .795), (r * .955, .010), (0, .006)], (0, 0, 0), GLASS, seed, 36, grime=0.); fr = .0176
    for k in range(4):
        for i in range(5): a = k * .63 + i * 1.2566; fruit(b, (math.cos(a) * .0275, math.sin(a) * .0275, .009 + fr + k * .0275), fr * g.uniform(.94, 1.02), "quince", key_seed(seed, k, i), unit(g.normal(0, 1, 3)), n=10, stem=False)
        if k < 3: fruit(b, (0, 0, .022 + fr + k * .0275), fr * .72, "quince", key_seed(seed, k, 9), (0, 0, 1), n=9, stem=False)
    rnd(b, [(0, H - .012), (r * .765, H - .012), (r * .765, H + .001), (r * .93, H + .001), (r * .95, H + .004), (r * .95, H + .013), (r * .89, H + .018), (0, H + .019)], (0, 0, 0), ZINC, seed + 2, 34); a = np.linspace(0, 2 * np.pi, 41)[:-1]; tube(b, np.stack([r * .955 * np.cos(a), r * .955 * np.sin(a), 0 * a + H + .003], 1), .0016, ZINC, 6, seed + 3, closed=True)
    return res(b, [disc_hull(r, 0, H + .019, 10)], pivot=PIVT, view=tb_view(.085, 68, .82, .14), close=dict(at=(0, 0, .08), dist=.32, az=-70, pitch=12), notes="Preserving jar with golden fruit, zinc lid. 0.17 m high. The glass and the fruit are separate slots; there is no juice mesh.")
from sl_paint import ZINC
def bowl_(b, R, H, seed, c=(0, 0, 0), t=.0055, line=True, n=56, tilt=None):
    q = PBuf(); rnd(q, [(0, .004), (R * .36, .004), (R * .38, 0), (R * .46, 0), (R * .48, .009), (R * .72, H * .28), (R * .90, H * .62), (R * .985, H * .92), (R, H), (R - t * .6, H + .0012), (R - t * 1.25, H * .92), (R * .86, H * .60), (R * .66, H * .30), (R * .42, .016), (0, .012)], (0, 0, 0), CREAM, seed, n, grime=.22, rfn=lambda th, r: r * (1 + .006 * np.sin(2 * th + seed % 5) + .003 * np.sin(5 * th)))
    if line: a = np.arange(72) * 2 * np.pi / 72; [tube(q, np.stack([(R * w + .0002) * np.cos(a), (R * w + .0002) * np.sin(a), 0 * a + H * z], 1), rr, BLINE, 6, seed + i, closed=True, grime=.1) for i, (w, z, rr) in enumerate(((.996, .985, .0022), (.965, .85, .0013)))]
    return b.merge(q.xform(np.eye(3) if tilt is None else tilt, A(c, float)))
BLINE = tint_instance(CREAM, "BlueLine", (.10, .20, .42)); core.TILE_M.setdefault(BLINE, TILE_M[CREAM])
def stack(seed):
    b = PBuf(); bowl_(b, .108, .072, seed); bowl_(b, .102, .064, seed + 1, (.002, -.003, .0235), tilt=rot("x", .018)); return res(b, [disc_hull(.109, 0, .092, 12)], pivot=PIVT, view=tb_view(.04, 66, .82, .16), close=dict(at=(0, 0, .06), dist=.42, az=-70, pitch=20), notes="Two cream bowls with blue lines, one set into the other. 0.22 m across.")
def small_bowl(seed): b = PBuf(); bowl_(b, .062, .050, seed); return res(b, [disc_hull(.063, 0, .051, 10)], pivot=PIVT, view=tb_view(.025, 68, .80, .10), close=dict(at=(0, 0, .03), dist=.28, az=-70, pitch=22), notes="Small cream bowl with blue lines, 0.12 m across.")
def small_pot(seed):
    b = PBuf(); rnd(b, [(0, .003), (.028, .003), (.030, 0), (.036, 0), (.050, .018), (.055, .040), (.048, .062), (.038, .070), (.038, .076), (.043, .080), (.043, .084), (0, .085)], (0, 0, 0), BROWNG, seed, 44, grime=.3); rnd(b, [(0, .084), (.044, .084), (.046, .087), (.044, .091), (.020, .096), (.009, .098), (.007, .102), (.012, .108), (.010, .114), (0, .115)], (0, 0, 0), BROWNG, seed + 1, 40, grime=.3); a = np.linspace(0, 2 * np.pi, 49)[:-1]; [tube(b, np.stack([rr * np.cos(a), rr * np.sin(a), 0 * a + z], 1), .0011, BROWNG, 5, seed + 2 + i, closed=True) for i, (rr, z) in enumerate(((.0552, .040), (.0545, .046)))]
    return res(b, [disc_hull(.056, 0, .115, 10)], pivot=PIVT, view=tb_view(.055, 68, .80, .10), close=dict(at=(0, 0, .06), dist=.28, az=-70, pitch=14), notes="Small pot with lid in brown salt glaze, 0.11 m high. The lid is part of the mesh.")
BROWNG = tint_instance(CREAM, "BrownSalt", (.30, .145, .080)); core.TILE_M.setdefault(BROWNG, TILE_M[CREAM])
def copper_pot(seed):
    b = PBuf(); R, H = .084, .112; rnd(b, [(0, 0), (R * .90, 0), (R * .97, .006), (R, .020), (R, H - .012), (R + .003, H - .010), (R + .006, H - .004), (R + .004, H), (R - .003, H), (R - .003, .022), (0, .016)], (0, 0, 0), KCOP, seed, 60, grime=.5)
    rnd(b, [(0, H - .006), (R - .005, H - .006), (R - .004, H + .001), (R + .007, H + .001), (R + .008, H + .005), (R - .004, H + .009), (R * .55, H + .015), (R * .20, H + .019), (0, H + .019)], (0, 0, 0), KCOP, seed + 1, 60, grime=.4); rnd(b, [(0, H + .017), (.009, H + .017), (.007, H + .024), (.013, H + .031), (.011, H + .038), (0, H + .040)], (0, 0, 0), KCOP, seed + 2, 24)
    for s in (-1, 1):
        p = path(seed, [(s * (R - .001), 0, H - .026), (s * (R + .020), 0, H - .018), (s * (R + .034), 0, H - .034), (s * (R + .028), 0, H - .062), (s * (R + .008), 0, H - .076), (s * (R - .001), 0, H - .078)], 0, 24); tube(b, p, np.interp(np.linspace(0, 1, 24), [0, .2, .8, 1], [.0072, .0056, .0056, .0072]), KCOP, 10, seed + 5 + s); [lathe(b, [(0, 0), (.012, 0), (.010, .003), (0, .004)], (s * (R - .0005), 0, z), X * s, 14, KCOP, seed + 9, closed=False) for z in (H - .026, H - .078)]
    return res(b, [disc_hull(R + .006, 0, H + .02, 12)], pivot=PIVT, view=tb_view(.065, 66, .82, .14), close=dict(at=(0, 0, .07), dist=.40, az=-66, pitch=18), notes="Copper pot with lid and two ears, 0.17 m across, 0.15 m high. The lid is part of the mesh.")
def fruit_bowl(seed):
    b = PBuf(); bowl_(b, .125, .078, seed, line=True); g = np.random.default_rng(seed); r = .034; P = [(.050 * math.cos(a), .050 * math.sin(a), .024 + r) for a in (.4, 1.66, 2.92, 4.17, 5.43)] + [(.032 * math.cos(a), .032 * math.sin(a), .024 + r * 2.42) for a in (.9, 3.0, 5.1)] + [(.004, -.004, .024 + r * 3.70)]
    for i, p in enumerate(P): d = unit(A([math.cos(i * 2.4), math.sin(i * 2.4), g.uniform(-.1, .5)])); fruit(b, p, r * g.uniform(.93, 1.0), "quince", key_seed(seed, i), d, fine=True, stem=False)
    return res(b, [disc_hull(.126, 0, .078, 12), disc_hull(.080, .078, .165, 8)], pivot=PIVT, view=tb_view(.08, 64, .84, .20), close=dict(at=(0, 0, .09), dist=.48, az=-70, pitch=20), notes="Bowl with nine golden fruit, 0.25 m across. The fruit are the quinces of the market batches.")
MORT = tint_instance(SLAB, "MortarDark", (.34, .33, .33)); core.TILE_M.setdefault(MORT, TILE_M[SLAB])
def mortar(seed):
    b = PBuf(); w = lambda th, r: r * (1 + .010 * np.sin(3 * th + 1) + .006 * np.sin(7 * th)); rnd(b, [(0, 0), (.050, 0), (.056, .005), (.054, .020), (.046, .030), (.054, .046), (.066, .080), (.071, .112), (.072, .118), (.066, .121), (.057, .117), (.050, .085), (.034, .058), (0, .050)], (0, 0, 0), MORT, seed, 52, grime=.4, rfn=w)
    p0, p1 = A([-.006, .008, .063]), A([.058, -.026, .178]); d = p1 - p0; t = np.linspace(0, 1, 9); tube(b, p0 + d * t[:, None], np.interp(t, [0, .06, .2, .5, .85, .97, 1], [.013, .0185, .0175, .0115, .0135, .0125, .009]), MORT, 16, seed + 1, grime=.4)
    return res(b, [disc_hull(.072, 0, .121, 10), [tuple(p + A([x, y, 0])) for p in (A([.022, -.007, .118]), p1) for x in (-.012, .012) for y in (-.012, .012)]], pivot=PIVT, view=tb_view(.09, 66, .82, .14), close=dict(at=(0, 0, .09), dist=.42, az=-70, pitch=22), notes="Mortar of dark stone with a foot and a stone pestle leaning in it. 0.14 m across, 0.19 m high with the pestle.")
def mug(seed):
    b = PBuf(); H = .102; wrap(b, [(.041, 0), (.0455, .0025), (.0465, .008), (.0465, .052), (.0465, .090), (.0480, .094), (.0485, .099), (.0480, H)], .0042, "mug", seed, 60); p = path(0, [(.0455, 0, .084), (.064, 0, .087), (.081, 0, .074), (.082, 0, .048), (.070, 0, .026), (.0455, 0, .018)], 0, 28); sweep(b, p, Y, nrm_rows(np.cross(Y, np.gradient(p, axis=0))), np.interp(np.linspace(0, 1, 28), [0, .15, .85, 1], [.018, .0135, .0125, .017]), .0085, GLZ, seed + 1, 10, 2.6, .2); glazed(b, "mug", .74, .92)
    return res(b, [disc_hull(.0487, 0, H, 10), box_hull(.044, .087, -.009, .009, .014, .092)], pivot=PIVT + "; the handle points to +X", view=tb_view(.05, 74, .80, .12), close=dict(at=(.01, 0, .05), dist=.25, az=-104, pitch=16), notes="Straight stoneware mug, blue glaze that breaks up into spots over the pale body. 0.10 m high.")
def lav_jar(seed):
    from sl_paint import lav_spikes
    b = PBuf(); P = [(.056, 0), (.062, .004), (.070, .040), (.075, .100), (.072, .142), (.056, .172), (.046, .184), (.046, .196), (.055, .204), (.056, .212)]; wrap(b, P, .006, "jar", seed, 60); g = np.random.default_rng(seed); n = 46; Q = []
    for i in range(n): a, t = g.uniform(0, 6.283), g.uniform(.03, .52); q0 = A([.030 * math.cos(a) * g.random(), .030 * math.sin(a) * g.random(), .07]); q = arc(q0, a, t * .35, t * 1.1, g.uniform(.30, .47), 8); limb(b, q, np.linspace(.0014, .0009, 8), ATLAS, seed + i, seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.05, .1), sway=(0, .3)); Q.append(q)
    lav_spikes(b, Q, .105, seed + 5, ("petal_purple", "petal_purple", "petal_purple", "seedhead"), r=.0044, whorls=9, petals=7, size=(.0092, .0082), sway=.3); return res(b, [disc_hull(.076, 0, .212, 12)], pivot=PIVT, view=tb_view(.28, 60, .84, .16), close=dict(at=(0, 0, .19), dist=.55, az=-80, pitch=12), notes="Shouldered stoneware jar, dark glaze run down over a cream body, with a loose bunch of lavender. 0.21 m high, about 0.55 m with the flowers.")
ROWS = [(298, "KitchenCrock_RustSpeckled", crock), (317, "KitchenJug_InkBlue", jug), (298, "PreserveJar_GoldenFruit", plums), (293, "BlueLineBowls_StackOfTwo", stack), (293, "BlueLineBowl_Small", small_bowl), (298, "SmallPot_BrownGlazeLid", small_pot), (290, "CopperPot_LidTwoEars", copper_pot), (293, "FruitBowl_GoldenFruit", fruit_bowl), (292, "MortarPestle_DarkStone", mortar), (317, "Mug_BlueBreakingOverCream", mug), (317, "LavenderJar_DarkRuns", lav_jar)]
