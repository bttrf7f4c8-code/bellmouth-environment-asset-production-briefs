"""Wash place of the street picture: arcade on square mossy piers, long trough with a worn kerb, copper riser with the red hand wheel and two running spouts, baskets of linen."""
from np_base import *
from np_base import small
from orra_rooms import flange, cpipe, bend, wheel
import sf_base
from orra_vault import arch_block
from orra_flora import sprigs
from orra_core import noise3, clip_poly, inset_poly, poly_area, split_len, block, prism, tube, box_hull, frame, sstep
from orra_fittings import res, at, sheet
from water_base import WSURF, WFALL, pfield, n2, wres
from town_stone import TOWN, OLDMORTAR, JD, pillow, cut_ring_many, P_TEAL
from orra_arch_parts import hew
CAT = "Water and town utilities"
COPPER = tint_instance("M_BM_CopperPipe", "SheetBrown", (.80, .68, .62)); core.TILE_M.setdefault(COPPER, .5)
RED = tint_instance("M_BM_IronPaintGreen", "ValveRed", (3.1, .30, .26))
A = np.array; V = lambda *a: np.array(a, float); SK = dict(r=.026, step=(.15, .15, .13), amp=.007, chips=.022)
def mossy(b, seed, zs, k=.75):
    """Moss and black damp below ledges and near the ground; zs = heights of ledges."""
    def fn(V, C):
        n = noise3(V * (2.2, 2.2, .9), seed % 97) * .6 + noise3(V * 7., seed % 89) * .4; g = .55 * sstep(.55, -.05, V[:, 2] + .35 * n); w = .35 * sstep(.45, 0, V[:, 2])
        for z in zs: d = z - V[:, 2]; g = np.maximum(g, k * sstep(.62, .02, d) * (d > -.03) * sstep(.02, .42, n)); g = np.maximum(g, .45 * sstep(.10, .0, np.abs(d + .06)) * sstep(-.1, .35, n))
        return np.stack([np.clip(C[:, 0] + w, 0, 1), np.clip(C[:, 1] * .6 + g, 0, 1), np.clip(C[:, 2] + .30 * sstep(.05, .5, n), 0, 1), C[:, 3]], 1)
    return b.paint(fn)
def damp_none(W): return np.tile([.03, .04, .30, .5], (len(W), 1))
DP, SP, HP, NA = .60, 3.05, 2.42, 2                                                              # thickness, distance of the piers, top of the capitals
def arcade(seed):
    """Wall pier 1.5 m wide, then two round arches on square piers. Origin: left end, front face y = 0; the body runs back to y = 0.60."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); pw = .62; W0 = 1.50; R0 = (SP - pw) / 2; zc = HP + .02; top = zc + R0 + .30 + .46; cx = [W0 + R0 + i * SP for i in range(NA)]; L = W0 + NA * SP; F0, F1 = (V(0, 0, 0), np.stack([X, Z, -Y], 1)), (V(L, DP, 0), np.stack([-X, Z, Y], 1)); hulls = []
    n = 15; R1 = R0 + .33                                                                    # rings of voussoirs
    for i, c in enumerate(cx):
        for k in range(n): t = math.pi * (k + .5) / n; arch_block(b, c, zc, R0, R1 + (.05 if k == n // 2 else 0), t, math.pi / n, -.012, DP + .012, s("v", i, k), mat=TOWN, r=.020, rim=.03, fine=.22, amp=.004, rough=.007, chips=.020, lift=.004, grime=.6)
        hulls += [[(c + r * math.cos(q), y, zc + r * math.sin(q)) for r in (R0, R1) for q in (a, a + math.pi / 6) for y in (0, DP)] for a in np.arange(6) * math.pi / 6]
    for i in range(1, NA + 1):                                                                      # free piers
        x = W0 + i * SP - pw / 2 if i < NA else L - pw / 2; hs = split_len(HP - .20 - .26, .30, .46, np.random.default_rng(s("h", i))); z = .26; block(b, (pw + .12, DP + .12, .50), (x, DP / 2, .01), mat=TOWN, seed=s("ba", i), **{**SK, "r": .034})
        for j, h in enumerate(hs):
            if j % 3 == 1: q = g.uniform(-.08, .08); [block(b, (w - .008, DP, h - .010), (x + o, DP / 2, z + h / 2), mat=TOWN, seed=s("p", i, j, o), **SK) for w, o in ((pw / 2 + q, -pw / 2 + (pw / 2 + q) / 2), (pw / 2 - q, pw / 2 - (pw / 2 - q) / 2))]
            else: block(b, (pw, DP, h - .010), (x + g.uniform(-.004, .004), DP / 2, z + h / 2), mat=TOWN, seed=s("p", i, j), **SK)
            z += h
        block(b, (pw + .07, DP + .07, .075), (x, DP / 2, HP - .165), mat=TOWN, seed=s("cm", i), **{**SK, "r": .020}); block(b, (pw + .17, DP + .17, .135), (x, DP / 2, HP - .062), mat=TOWN, seed=s("cap", i), **{**SK, "r": .034}); hulls.append(box_hull(x - pw / 2 - .04, x + pw / 2 + .04, -.04, DP + .04, -.24, zc))
    block(b, (.10 + .02, DP + .17, .135), (W0 + .028, DP / 2, HP - .062), mat=TOWN, seed=s("ci"), **{**SK, "r": .026}); hulls += [box_hull(0, W0, 0, DP, -.24, top), box_hull(W0, L, 0, DP, zc + R1 + .02, top)]
    hs = np.r_[split_len(zc, .24, .36, np.random.default_rng(s("w"))), split_len(top - zc, .24, .36, np.random.default_rng(s("w2")))]; zs = np.r_[0, np.cumsum(hs)]                                                       # coursed walling on both faces, full-depth stones at both ends
    for j, h in enumerate(hs):
        e0 = (.50, .30)[j % 2] + g.uniform(-.03, .03); e1 = (.32, .54)[j % 2] + g.uniform(-.03, .03); z0, z1 = zs[j], zs[j + 1]; zl = z0 if j else -.24
        hew(b, (e0 - .006, DP + .02, z1 - zl - .010), (e0 / 2, DP / 2, (zl + z1) / 2), np.eye(3), TOWN, s("e0", j), r=.024, amp=.007, chips=.024, grime=.5)
        if z0 > zc - .02: hew(b, (e1 - .006, DP + .02, h - .010), (L - e1 / 2, DP / 2, z0 + h / 2), np.eye(3), TOWN, s("e1", j), r=.024, amp=.007, chips=.024, grime=.5)
        spans = [(e0, W0 - (.30, .22)[j % 2])] if z1 < HP + .05 else [(e0, L - e1)]
        if z1 < HP + .05: q = spans[0][1]; hew(b, (W0 - q - .006, DP + .02, z1 - zl - .010), ((W0 + q) / 2, DP / 2, (zl + z1) / 2), np.eye(3), TOWN, s("e2", j), r=.024, amp=.007, chips=.024, grime=.5)
        for side, fr in enumerate((F0, F1)):
            for a, c in spans:
                ls = split_len(c - a, .34, .78, np.random.default_rng(s("c", side, j))); xs = a + np.r_[0, np.cumsum(ls)]
                for i in range(len(ls)):
                    u0, u1 = (xs[i], xs[i + 1]) if side == 0 else (L - xs[i + 1], L - xs[i]); p = rect(u0, u1, z0, z1)
                    ps = [p]
                    if z0 > zc - .02:
                        for q in cx: ps = [t for v in ps for t in cut_ring_many(v, A([q if side == 0 else L - q, zc]), R0, R1, math.pi / 2, .012)]
                    for k_, p in enumerate(ps):
                        p = inset_poly(p, .006) if p is not None and len(p) > 2 else None
                        if p is None or len(p) < 3 or poly_area(p) < .003 or np.ptp(p, 0).min() < .045: continue
                        k = s("s", side, j, i, *([k_] if len(ps) > 1 else [])); r = np.random.default_rng(k); pillow(b, p, fr, r.uniform(-.006, .010), k, damp_none, rr=r.uniform(.018, .030), dome=r.uniform(.003, .012))
    m = 97; x = np.linspace(0, L, m); lo = np.array([min([zc + math.sqrt(max((R1 - .06) ** 2 - (q - c) ** 2, 0)) if abs(q - c) < R1 - .06 else (zc if q > W0 else 0) for c in cx], key=lambda v: -v) for q in x])                         # mortar behind the open joints
    for y, sg in ((JD, -1), (DP - JD, 1)):
        q = np.vstack([np.c_[x, np.full(m, y), lo], np.c_[x, np.full(m, y), np.full(m, top)]]); i = np.arange(m - 1); f = np.stack([i, i + 1, m + i + 1, m + i], 1); f = f if sg < 0 else f[:, ::-1]; b.add(q, f, (q[:, [0, 2]] / TILE_M[OLDMORTAR])[f], [.05, .1, .8, .5], OLDMORTAR)
    xs = np.r_[0, np.cumsum(split_len(L, .85, 1.35, g))]; [block(b, (c - a - .008, DP + .20, .12), ((a + c) / 2, DP / 2, top + .058), mat=TOWN, seed=s("co", a), **{**SK, "r": .034}) for a, c in zip(xs[:-1], xs[1:])]; hulls.append(box_hull(0, L, -.10, DP + .10, top, top + .12))
    mossy(b, seed, (HP - .20, top - .02, 1.25), .85)
    return res(b, hulls, module=(L, 0, 0), pivot="left end of the wall pier, front face y = 0 (faces -Y), body back to y = 0.60, z = 0 = paving", view=dict(ground_z=0., az=-58, eye=1.65, lens=34, fill=1.0), close=dict(at=(4.3, 0, 2.3), dist=2.6, az=-58, pitch=2), connections=[("wall pier for the riser", (.75, 0, 0), (0, -1, 0)), ("end", (L, 0, 0), (1, 0, 0))], notes=f"Arcade of the wash place, {L:.2f} m long: a wall pier 1.50 m wide that carries the water pipe, then two round arches of 2.43 m clear width on square piers with capitals, {top + .12:.2f} m high. Both sides are finished. ORRA-1241_WashArcade_Parapet closes the foot of one arch (x = 1.50, 4.55).")
def parapet(seed):
    """Low wall between two piers, with a worn coping. x from 0 to 2.43."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); L = SP - .62; H = 1.02; T_ = .34; y0 = .13; F0, F1 = (V(0, y0, 0), np.stack([X, Z, -Y], 1)), (V(L, y0 + T_, 0), np.stack([-X, Z, Y], 1)); hs = split_len(H, .24, .36, np.random.default_rng(s("h"))); z = 0
    for j, h in enumerate(hs):
        for side, fr in enumerate((F0, F1)):
            xs = np.r_[0, np.cumsum(split_len(L, .34, .80, np.random.default_rng(s("c", side, j))))]
            for i in range(len(xs) - 1): k = s("s", side, j, i); r = np.random.default_rng(k); pillow(b, inset_poly(rect(xs[i], xs[i + 1], z if j else -.05, z + h), .006), fr, r.uniform(-.006, .008), k, damp_none, rr=r.uniform(.018, .028), dome=r.uniform(.003, .012))
        z += h
    prism(b, [(0, -.24), (L, -.24), (L, H), (0, H)], (V(0, y0 + JD, 0), np.stack([X, Z, -Y], 1)), T_ - 2 * JD, OLDMORTAR, 5, grime=.9)
    def worn(Q): return Q - V(0, 0, 1) * (.030 * np.exp(-((Q[:, 0] - L * .52) / (L * .20)) ** 2) * (Q[:, 2] > H + .06))[:, None]
    t = PBuf(); [block(t, (c - a - .008, T_ + .12, .15), ((a + c) / 2, y0 + T_ / 2, H + .074), mat=TOWN, seed=s("co", a), **{**SK, "r": .045}) for a, c in ((0, .84), (.84, 1.62), (1.62, L))]; b.merge(t.deform(worn)); mossy(b, seed, (H, .5), .8)
    return res(b, [box_hull(0, L, y0 - .04, y0 + T_ + .04, -.24, H + .14)], module=(L, 0, 0), pivot="left end between the piers, z = 0 = paving; same y = 0 as the arcade", view=dict(ground_z=0., az=-58, eye=1.6, lens=42, fill=1.03), close=dict(at=(1.2, .1, 1.0), dist=1.5, az=-58, pitch=14), notes="Low wall between two piers of ORRA-1241_WashArcade_TwoArches, 2.43 m long, 1.17 m high, coping worn hollow where people lean. Place at x = 1.50 or 4.55 of the arcade.")
RX = 4.0                                                                                  # place of the riser along the trough
TL, TW, TH, KD, ZF, ZW = 6.0, 1.62, .66, .36, .06, .50                                 # trough: length, width, height, kerb depth, floor, water level
def trough(seed):
    """Front kerb at y = -TW .. , back kerb against the wall at y = 0."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); yf = -TW + KD / 2; bk = .24
    def kerb(p, L, d, h, k, along=0, wear=1.):
        t = PBuf(); xs = np.r_[0, np.cumsum(split_len(L, .85, 1.35, np.random.default_rng(s("k", k))))]
        for a, c in zip(xs[:-1], xs[1:]):
            q = PBuf(); w = c - a; block(q, (w - .010, d, h + .22), (0, 0, 0), mat=TOWN, seed=s("kb", k, a), r=.075, step=(.09, .07, .11), amp=.010, chips=.030, moss=.2, grime=.55); hollow = g.uniform(.012, .034) * wear; e = g.uniform(-.2, .2) * w
            q.deform(lambda Q: Q - V(0, 0, 1) * ((Q[:, 2] > 0) * hollow * np.exp(-((Q[:, 0] - e) / (w * .30)) ** 2))[:, None]); t.merge(q.xform(np.eye(3), (a + w / 2 - L / 2, 0, (h - .22) / 2 + g.uniform(-.006, .006))))
        b.merge(t.xform(rot("z", 90 * along * math.pi / 180) if along else np.eye(3), p))
    kerb(V(TL / 2, yf, 0), TL, KD, TH, "f"); kerb(V(TL / 2, -bk / 2 - .005, 0), TL, bk, TH + .06, "b", wear=.4)
    for e, x in enumerate((KD / 2, TL - KD / 2)): block(b, (KD, TW - KD - bk - .02, TH + .20), (x, (-bk - .005 + yf + KD / 2) / 2, (TH - .24) / 2), mat=TOWN, seed=s("en", e), r=.060, step=(.09, .09, .11), amp=.010, chips=.026, moss=.3, grime=.6)
    xs = np.linspace(KD - .04, TL - KD + .04, 6); [block(b, (c - a - .008, TW - KD - bk + .04, .14), ((a + c) / 2, (-bk + yf + KD / 2) / 2, ZF - .07), mat=TOWN, seed=s("fl", a), r=.012, step=.2, amp=.005, moss=.6, wet=.8, grime=.8) for a, c in zip(xs[:-1], xs[1:])]
    for i, x in enumerate((1.45, 4.30)):                                                       # rubbing stones: sloping slabs on the front kerb, inside
        block(b, (.62, .46, .055), (x, yf + KD / 2 + .15, TH - .085), rot("x", math.radians(-24)), TOWN, s("ru", i), r=.014, step=(.04, .06, .04), amp=.003, chips=.008, wet=.5, moss=.2)
    tube(b, [(TL - KD / 2, yf - .02, ZW + .015), (TL - KD / 2, yf - KD / 2 - .09, ZW - .005)], .030, "M_BM_CopperPipe" if False else IRON, 12, 5, caps=True, grime=.8)          # overflow spout at the front
    b.paint(lambda Q, C: np.stack([np.clip(np.maximum(C[:, 0], .75 * sstep(ZW + .09, ZW - .02, Q[:, 2]) * ((Q[:, 1] > yf) & (Q[:, 0] > .1) & (Q[:, 0] < TL - .1))), 0, 1), np.clip(C[:, 1] + .55 * sstep(.05, .0, np.abs(Q[:, 2] - ZW) - .03) * sstep(.0, .35, noise3(Q * 6, 3)) + .35 * sstep(.3, -.1, Q[:, 2]) * sstep(-.1, .4, noise3(Q * 3, 5)), 0, 1), C[:, 2], C[:, 3]], 1))
    return res(b, [box_hull(0, TL, -TW, -TW + KD, -.22, TH), box_hull(0, TL, -bk, 0, -.22, TH + .06), box_hull(0, KD, -TW, 0, -.22, TH), box_hull(TL - KD, TL, -TW, 0, -.22, TH), box_hull(0, TL, -TW, 0, -.22, ZF)], module=(TL, 0, 0), pivot="left end of the back edge that stands against the wall (y = 0); the trough lies in front of it, z = 0 = paving", view=dict(ground_z=0., az=-52, eye=1.75, lens=40, fill=.95), close=dict(at=(1.6, -1.2, .6), dist=1.7, az=-50, pitch=22), notes="Long public wash trough, 6.00 x 1.62 m, kerb 0.66 m high: heavy kerb blocks rounded and hollowed by use, two sloping rubbing stones inside, iron overflow at the right end. Water is a separate mesh: ORRA-1241_WashTrough_Water6m, same origin.")
def trough_water(seed):
    b = Buf(); x0, x1, y0, y1 = KD - .05, TL - KD + .05, -TW + KD - .05, -.24 + .04; nx, ny = 211, 45; Xx, Yy = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(y0, y1, ny), indexing="ij"); P = [(RX + x, YP - .370) for x in SPT]; Zz = np.full(Xx.shape, ZW) + .0022 * n2(Xx * 2.4, Yy * 2.4, 1., seed + 1, 3) + .0012 * n2(Xx * 7, Yy * 7, 1., seed + 2, 2); fo = 0 * Xx
    for x, y in P: d = np.hypot(Xx - x, Yy - y); Zz += .0085 * np.cos(d * 48) * np.exp(-d * 3.4) * sstep(.0, .05, d) + .016 * np.exp(-(d / .045) ** 2); fo = np.maximum(fo, sstep(.20, .03, d + .05 * n2(Xx * 14, Yy * 14, 1., seed + 5, 2))); fo = np.maximum(fo, .45 * sstep(.62, .15, d) * sstep(.1, .5, n2(Xx * 9, Yy * 9, 1., seed + 6, 3)))
    pfield(b, Xx, Yy, Zz, np.stack([0 * Zz + .42, np.clip(fo, 0, 1), 0 * Zz + .5, 0 * Zz + .5], -1), [WSURF], UV=np.stack([Xx, Yy], -1))
    return wres(b, "same origin as ORRA-1241_WashTrough_6m", ZW, [], "Water in the wash trough, 0.44 m deep, with rings and foam under the two spouts of ORRA-1241_WashRiser_RedWheel (riser at x = 4.00 of the trough).", stage=[("ORRA-1241_WashTrough_6m", (0, 0, 0))], view=dict(az=-52, eye=1.75, lens=40, refs=False), close=dict(at=(1.7, -.5, .5), dist=1.3, pitch=26, az=-55))
ZP, YP = 1.02, -.17                                                                       # height of the pipe with the spouts, distance of the pipes from the wall
SPT = (.67, 1.37)
def riser(seed):
    """Copper main down the wall pier, flanged elbow, pipe along the wall with two brass spouts. Origin on the wall face below the riser."""
    b = PBuf(); s = lambda *k: key_seed(seed, *k); R, r2 = .078, .056; K = dict(mat=COPPER)
    q = V(0, YP, ZP); zt = 3.55; cpipe(b, [(0, YP, zt), (0, YP, 2.6), (0, YP, 1.92)], .058, s("r1"), mat=COPPER); flange(b, V(0, YP, zt), Z, .058, s("f0"), COPPER, 6); flange(b, V(0, YP, 2.46), Z, .058, s("f1"), COPPER, 6); flange(b, V(0, YP, 2.462), -Z, .058, s("f2"), COPPER, 6)
    lathe(b, [(0, 1.44), (.062, 1.44), (.100, 1.47), (.108, 1.50), (.100, 1.53), (.082, 1.56), (.094, 1.64), (.100, 1.69), (.094, 1.74), (.082, 1.82), (.100, 1.85), (.108, 1.88), (.100, 1.91), (.062, 1.94), (0, 1.94)], (0, YP, 0), Z, 28, COPPER, s("va"), closed=False, grime=.5)                            # valve body
    lathe(b, [(0, 0), (.066, 0), (.066, .040), (.044, .055), (.040, .11), (.030, .125), (.030, .150), (0, .150)], (0, YP - .055, 1.69), -Y, 20, COPPER, s("vb"), closed=False, grime=.5); tube(b, [(0, YP - .18, 1.69), (0, YP - .285, 1.69)], .012, BRASS, 12, s("sp"))
    c = V(0, YP - .262, 1.69); tube(b, [c + V(math.cos(t), 0, math.sin(t)) * .150 for t in np.linspace(0, 2 * math.pi, 49)[:-1]], .0155, RED, 12, s("wh"), closed=True, grime=.45); lathe(b, [(0, -.024), (.034, -.024), (.038, 0), (.034, .024), (0, .024)], c, -Y, 18, RED, s("hub"), closed=False); [tube(b, [c + V(math.cos(t), 0, math.sin(t)) * .028, c + V(math.cos(t), 0, math.sin(t)) * .09 - Y * .012, c + V(math.cos(t), 0, math.sin(t)) * .142], .0115, RED, 10, s("spk", t), grime=.45) for t in np.arange(5) * 2 * math.pi / 5 + .3]; lathe(b, [(0, 0), (.015, 0), (.015, .012), (0, .016)], c - Y * .024, -Y, 6, BRASS, 7, closed=False)
    cpipe(b, [(0, YP, 1.45), (0, YP, 1.25)], R, s("r2"), mat=COPPER); e = bend(V(0, YP, ZP + .24), -Z, X, .24, 14); cpipe(b, e, R, s("el"), mat=COPPER); flange(b, V(0, YP, 1.27), Z, R, s("f3"), COPPER, 8); flange(b, V(0, YP, 1.272), -Z, R, s("f4"), COPPER, 8)                                 # big elbow
    xe = .24; flange(b, V(xe + .02, YP, ZP), X, R, s("f5"), COPPER, 8); flange(b, V(xe + .022, YP, ZP), -X, r2 + .010, s("f6"), COPPER, 8); cpipe(b, [(xe, YP, ZP), (.9, YP, ZP), (SPT[1] + .12, YP, ZP)], r2, s("h"), mat=COPPER); lathe(b, [(0, 0), (r2 + .012, 0), (r2 + .012, .030), (r2 * .7, .055), (0, .062)], (SPT[1] + .11, YP, ZP), X, 22, COPPER, s("cap"), closed=False)
    cpipe(b, [(0, YP, ZP + .10), (0, YP, .30), (0, YP, -.16)], .064, s("gr"), mat=COPPER); lathe(b, [(R + .004, -.13), (R + .030, -.12), (R + .030, .10), (R + .004, .11)], (0, YP, ZP - .06), Z, 26, COPPER, s("slv"), closed=True, grime=.6); flange(b, V(0, YP, .34), Z, .064, s("f7"), COPPER, 6); flange(b, V(0, YP, .342), -Z, .064, s("f8"), COPPER, 6)                         # foot into the ground
    for i, x in enumerate(SPT):                                                                 # spouts: collar, plug cock with a T handle, curved nose
        lathe(b, [(r2 - .01, 0), (r2 + .012, 0), (r2 + .012, .012), (.034, .030), (.030, .070), (.034, .074), (.034, .088), (0, .088)], (x, YP - .030, ZP), -Y, 22, BRASS, s("co", i), closed=False, grime=.45); p = V(x, YP - .115, ZP); P = path(s("sp", i), [p, p - Y * .10, p - Y * .175 - Z * .012, p - Y * .215 - Z * .055, p - Y * .225 - Z * .115], 0, 26); tube(b, P, np.interp(np.linspace(0, 1, len(P)), [0, .4, 1], [.028, .026, .023]), BRASS, 16, s("no", i), grime=.45); lathe(b, [(.018, 0), (.030, 0), (.032, .008), (.030, .018), (.022, .020)], P[-1] - Z * .004, Z, 18, BRASS, s("li", i), closed=False)
        c = p - Y * .055; lathe(b, [(0, .0), (.030, .0), (.030, .030), (.018, .044), (.016, .078), (0, .078)], c + Z * .012, Z, 18, BRASS, s("bo", i), closed=False, grime=.5); a = (.35, -.25)[i]; u = V(math.cos(a), math.sin(a), 0); tube(b, [c + Z * .098 - u * .062, c + Z * .098, c + Z * .098 + u * .062], [.0105, .0135, .0105], BRASS, 12, s("th", i)); [lathe(b, [(0, 0), (.015, .003), (.017, .010), (.012, .018), (0, .020)], c + Z * .098 + u * k * .058, u * k, 12, BRASS, 6, closed=False) for k in (-1, 1)]
    for z, r in ((3.05, .058), (2.20, .058), (.62, .064)): loop = [V(0, YP, z) + V(math.cos(t), math.sin(t), 0) * (r + .005) for t in np.linspace(0, 2 * math.pi, 29)[:-1]]; tube(b, loop, .0085, IRON, 8, s("cl", z), closed=True, grime=.6); tube(b, [(0, YP + r, z), (0, .03, z)], .011, IRON, 10, s("cs", z)); lathe(b, [(0, 0), (.036, 0), (.036, .008), (0, .010)], (0, .002, z), -Y, 14, IRON, s("cr", z), closed=False)
    for x in (.42, 1.02): tube(b, [V(x, YP, ZP) + V(0, math.cos(t), math.sin(t)) * (r2 + .005) for t in np.linspace(0, 2 * math.pi, 29)[:-1]], .0085, IRON, 8, s("hl", x), closed=True, grime=.6)
    tube(b, [(.42, YP + r2, ZP - .02), (.42, .03, ZP - .02)], .012, IRON, 10, s("hs")); lathe(b, [(0, 0), (.036, 0), (.036, .008), (0, .010)], (.42, .002, ZP - .02), -Y, 14, IRON, s("hr"), closed=False)          # bracket in the pier
    rod_ = [(1.02, YP, ZP - r2), (1.02, YP, TH + .055)]; tube(b, rod_, .014, IRON, 12, s("ft")); lathe(b, [(0, -.004), (.052, -.004), (.052, .006), (.020, .012), (.018, .030), (0, .030)], (1.02, YP, TH + .058), Z, 16, IRON, s("fp"), closed=False)          # foot on the back kerb of the trough
    b.paint(lambda Q, C: np.stack([C[:, 0], C[:, 1], np.clip(C[:, 2] + .25 * sstep(0, .5, noise3(Q * 5, 4)), 0, 1), C[:, 3]], 1))
    return res(b, [box_hull(-.11, .11, YP - .11, 0, -.10, 3.55), box_hull(-.17, .17, YP - .30, YP, 1.52, 1.86), box_hull(0, SPT[1] + .17, YP - .08, 0, ZP - .09, ZP + .09)] + [box_hull(x - .07, x + .07, YP - .36, YP, ZP - .14, ZP + .13) for x in SPT], pivot="on the wall face below the riser (faces -Y), z = 0 = paving", view=dict(ground_z=0., az=-52, eye=1.6, lens=42, fill=1.03), close=dict(at=(.5, -.3, 1.15), dist=1.6, az=-52, pitch=6), connections=[("wall", (0, 0, 0), (0, 1, 0)), ("main above", (0, YP, 3.55), (0, 0, 1))], notes=f"Copper water main of the wash place: riser with a flanged valve and a red hand wheel, large elbow, pipe along the wall with two brass spouts at x = {SPT[0]:.2f} and {SPT[1]:.2f}. Place at (0.75, 0, 0) of ORRA-1241_WashArcade_TwoArches with ORRA-1241_WashTrough_6m at (-3.25, 0, 0): the foot of the pipe stands on the back kerb of the trough. Running water is ORRA-1241_WashRiser_Streams, same origin.")
def streams(seed):
    b = Buf(); g = np.random.default_rng(seed); yn = YP - .115 - .225; z0 = ZP - .122; H = z0 - ZW + .02
    for i, x in enumerate(SPT):
        n, m = 34, 26; t = np.linspace(0, 1, n)[:, None]; a = np.linspace(0, 2 * math.pi, m + 1)[None]; w = n2(np.cos(a) * 1.3 + 3 * i, t * 5 + np.sin(a) * 1.3, 1., seed + i, 3); r = np.interp(t, [0, .15, .7, 1.], [.0205, .0165, .0150, .024]) * (1 + .22 * w * t ** .6); Xs, Ys, Zs = x + r * np.cos(a) + .006 * np.sin(t * 7 + i) * t, yn - .030 * t ** .9 + r * np.sin(a), np.broadcast_to(z0 - H * t ** 1.25, r.shape)
        pfield(b, Xs[::-1], Ys[::-1], Zs[::-1], np.stack([0 * r + .2, np.clip(.28 + .55 * t ** 1.4 + .35 * w, 0, 1), 0 * r + 1., 0 * r + .5], -1)[::-1], [WFALL], UV=np.stack([np.broadcast_to(H * t, r.shape), np.broadcast_to(a * .02, r.shape)], -1)[::-1])
        for k in range(16): q = V(x + g.normal(0, .035), yn - .03 + g.normal(0, .035), ZW + abs(g.normal(.02, .025))); d = unit(V(g.normal(0, .5), g.normal(0, .5), 1.)); k_ = g.uniform(.0025, .0055); tube(b, [q - d * k_ * 1.6, q - d * k_ * .5, q + d * k_ * .6, q + d * k_ * 1.4], [k_ * .1, k_ * .9, k_, k_ * .12], WFALL, 5, key_seed(seed, "d", i, k), caps=True)
    return wres(b, "same origin as ORRA-1241_WashRiser_RedWheel", ZW, [], "Water that runs from the two spouts into the trough, drop 0.40 m, with a few drops where it lands. Move the texture along +U (2 m a second).", stage=[("ORRA-1241_WashRiser_RedWheel", (0, 0, 0))], view=dict(az=-52, eye=1.5, lens=50, refs=False), close=dict(at=(1.0, -.45, .75), dist=1.0, pitch=8, az=-52))
ROWS = ((1241, "WashArcade_TwoArches", arcade), (1241, "WashArcade_Parapet", parapet), (1241, "WashTrough_6m", trough), (1241, "WashTrough_Water6m", trough_water), (1241, "WashRiser_RedWheel", riser), (1241, "WashRiser_Streams", streams))
