"""ORRA-0590 to 0593 and 1090 to 1093: boat cradles, net racks, winches, cranes."""
from harbor_base import *
plate = hplate
TANNED = tint_instance(ROPE, "Tanned", (.50, .235, .150), False)           # nets boiled with bark

def as_green(g, mat=GIRON):
    """Paint the iron of a sub-assembly."""
    g.mats[:] = [mat if m == IRON else m for m in g.mats]; return g
def sheave(b, c, R, axis, seed, mat=IRON, w=1.):
    lathe(b, [(.02, -.022 * w), (R * .28, -.028 * w), (R * .28, -.012 * w), (R * .72, -.010 * w), (R * .80, -.028 * w), (R, -.030 * w), (R, -.022 * w), (R * .86, 0), (R, .022 * w), (R, .030 * w), (R * .80, .028 * w), (R * .72, .010 * w), (R * .28, .012 * w), (R * .28, .028 * w), (.02, .022 * w)], c, axis, 32, mat, seed, grime=.6); a = unit(axis); rod(b, V(*c) - a * .07 * w, V(*c) + a * .07 * w, max(.012, R * .11), IRON, seed, 10)
HOOK = np.array([(0, 0, 0), (0, 0, -.06), (.01, 0, -.11), (.052, 0, -.150), (.080, 0, -.205), (.066, 0, -.262), (.010, 0, -.292), (-.050, 0, -.270), (-.078, 0, -.222), (-.076, 0, -.190)])
def hook(b, p, seed, k=1., yaw=0.):
    """Swivel weight and hook hanging from p."""
    lathe(b, [(0, -.24 * k), (.028 * k, -.24 * k), (.066 * k, -.20 * k), (.080 * k, -.12 * k), (.070 * k, -.05 * k), (.034 * k, -.01 * k), (.022 * k, 0), (0, 0)], p, n=18, mat=IRON, seed=seed, grime=.6); tube(b, HOOK * k @ rot("z", yaw).T + p - V(0, 0, .22 * k), np.array([.017, .017, .019, .023, .026, .027, .026, .021, .014, .006]) * k, IRON, 10, seed, grime=.4); return V(*p) - V(0, 0, .50 * k)
def net(b, fn, U, vs, m, seed, mat=ROPE, r=.0033, hems=(0, -1), cork=.30):
    """Diamond netting with real openings: zigzag strands that meet at every knot. fn(u, v) places the sheet, vs = rows of knots."""
    nu = int(U / m); j = np.arange(len(vs)); K = []
    for i in range(-1, nu + 1):
        for e in (0, 1):
            u = -U / 2 + (i + 1 + .4925 * np.where((j + e) % 2 == 0, 1, -1)) * m
            if u.min() < -U / 2 - .01 or u.max() > U / 2 + .01: continue
            P = fn(u, vs); tube(b, P, r, mat, 5, key_seed(seed, i, e), grime=.75); K.append(P)
    K = np.vstack(K); _, k = np.unique(np.round(K / .02).astype(int), axis=0, return_index=True); P = K[k]; o = np.array([(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]) * r * 2.4; f = np.array([(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)])
    Q = (P[:, None] + o).reshape(-1, 3); F = (f[None] + np.arange(len(P))[:, None, None] * 6).reshape(-1, 3); b.add(Q, F, Q[F][..., [0, 2]] * 8, [0, 0, .7, .4], mat)
    for h in hems:
        ue = np.linspace(-U / 2, U / 2, max(20, int(U * 24))); e = fn(ue, np.full(len(ue), vs[h])); tube(b, e, .0075, mat, 7, key_seed(seed, "hem", h), grime=.6)
        for q in (np.linspace(2, len(ue) - 4, max(2, int(U / cork))).astype(int) if cork else ()): d = unit(e[q + 1] - e[q - 1]); lathe(b, [(0, 0), (.022, 0), (.030, .012), (.031, .055), (.022, .068), (0, .068)], e[q] - d * .034, d, 10, BLEACH, key_seed(seed, "ck", h, q), grime=.9)
def over_pole(x0, y0, z0, pr, spread=.10, sway=1., phase=0.):
    """Net hung over a pole along x, gathered in soft folds."""
    def fn(u, v):
        s = np.abs(v); sg = np.sign(v); arc = pr * math.pi / 2; k = np.clip(s / arc, 0, 1) * math.pi / 2; t = np.clip((s - arc) / .8, 0, 1); y = np.where(s < arc, pr * np.sin(k), pr + spread * np.clip((s - arc) / 1.4, 0, 1) ** .8 + sway * (.055 * np.sin(u * 7.1 + sg * 1.3 + phase) + .03 * np.sin(u * 15 + sg + phase)) * t); hem = 1 + .055 * np.sin(u * 3.1 + sg + phase) + .03 * np.sin(u * 8 + 2 * sg + phase)
        return np.stack([x0 + u * (1 - .055 * np.clip(s / 1.4, 0, 1)) + .012 * np.sin(v * 9 + u * 4), y0 + sg * y, z0 + np.where(s < arc, pr * np.cos(k), -(s - arc) * hem)], -1)
    return fn

# ---------------------------------------------------------------- cradles
def trolley(seed):
    ctx = Ctx(seed); b = ctx.b; R, zc = .28, .28
    for s in (-1, 1):                                                     # plank wheels: three boards, two battens, iron tyre
        y = s * .47; fr = frame((0, y + s * .035, zc), (0, s, 0)); a = np.linspace(0, 2 * math.pi, 40, endpoint=False); disc = np.stack([np.cos(a), np.sin(a)], 1) * (R - .008)
        for k, (lo, hi) in enumerate(((-1, -.10), (-.094, .094), (.10, 1))): p = clip_poly(clip_poly(disc, np.array([-1., 0]), -lo), np.array([1., 0]), hi); prism(b, p, fr, .07, TIMBER, key_seed(seed, "wh", s, k), uvang=math.pi / 2, grime=.6)
        band(b, R - .008, -.036, .036, .010, 3, (0, y, zc), (0, 1, 0), 44); lathe(b, [(0, -.05), (.052, -.05), (.052, .062), (.040, .075), (0, .075)], (0, y, zc), (0, s, 0), 14, TIMBER, 5, grime=.8); rod(b, (0, s * .50, zc), (0, s * .57, zc), .019, IRON, 2, 10); rod(b, (0, s * .562, zc - .05), (.008, s * .562, zc + .05), .006, IRON, 3, 6)
        for q in (-.11, .11): bx(b, fr, -.225, .225, q - .03, q + .03, .0, .024, TIMBER, key_seed(seed, "bt", s, q), r=.004, grime=.7); [nail(b, fr[1] @ V(u, q, .024) + fr[0], fr[1][:, 2], .006, 1) for u in (-.19, -.03, .03, .19)]
    tb(b, FL, -.05, .05, -.415, .415, zc - .05, zc + .07, TIMBER, key_seed(seed, "ax"), "v", checks=1, r=.010)
    p0, p1 = V(-.50, 0, .405), V(2.30, 0, .405); logwood(b, [(0, 0), (.050, .01), (.055, .8), (.050, 2.0), (.042, 2.79), (0, 2.80)], key_seed(seed, "pole"), n=14, checks=1, O=p0, axis=p1 - p0); logwood(b, [(0, 0), (.026, 0), (.030, .46), (.026, .92), (0, .92)], 6, n=10, checks=0, O=(2.20, -.46, .474), axis=(0, 1, 0)); wraps(b, (2.20, -.03, .44), .062, .007, 4, 8, (0, 0, 1))
    strap(b, frame((0, 0, .462), (0, 0, 1), (0, 1, 0)), -.018, .018, -.10, .10, 0, 9)
    for x, h, w in ((-.10, .52, .58), (1.30, .50, .40)):                  # V bunks with rope padding
        bx(b, FL, x - .055, x + .055, -.10, .10, .452, h, TIMBER, key_seed(seed, "bl", x), "v", r=.006, grime=.6)
        for s in (-1, 1):
            a, c = V(x, s * .02, h + .02), V(x, s * w, h + .20 + .05 * (x < 0)); ts(b, a, c, .085, .065, TIMBER, key_seed(seed, "bk", x, s), up=(0, 0, 1), checks=1, r=.010); d = c - a; q = a + d * .34; wraps(b, q, .060, .012, 7, key_seed(seed, "wr", x, s), d, 2.05)
            if x < 0: ts(b, (x, s * .36, zc + .07), a + d * .72 - (0, 0, .025), .05, .05, TIMBER, key_seed(seed, "st", s), checks=0, r=.006)
            else: ts(b, (x, s * .03, .38), a + d * .80 - (0, 0, .025), .04, .035, TIMBER, key_seed(seed, "s2", s), checks=0, r=.005)
    rod(b, (1.86, -.075, .40), (1.86, .075, .40), .010, IRON, 7, 8); [flat(b, frame((1.86, s * .062, 0), (0, s, 0)), rect(-.02, .02, .33, .43), .004, .005, seed=4) for s in (-1, 1)]; tb(b, FL, 1.835, 1.885, -.055, .055, .0, .365, TIMBER, key_seed(seed, "leg"), "w", checks=0, r=.006); lobox(b, (.10, .20, .022), (1.86, 0, .011), hk.X3, TIMBER, 6, .002, .8)
    line(b, (-.10, -.60, .80), (-.10, .60, .80), .16, .009, 5); ring(b, (-.50, 0, .405), .040, .008, (0, 1, 0), n=16)
    ctx.hbox(-.29, .29, -.52, .52, 0, .58); ctx.hbox(-.5, 2.3, -.06, .06, .34, .47); ctx.hulls += [[(x + e, s * y, z) for e in (-.05, .05) for y, z in ((.02, .46), (.02, .60), (w, .66), (w, .80))] for x, w in ((-.10, .58), (1.30, .40)) for s in (-1, 1)]
    return hdone(ctx, wet=False, pivot="under the axle, z = 0 at grade; drawbar along +X", connections=[("keel", (-.10, 0, .57), (0, 0, 1)), ("hand", (2.2, 0, .47), (1, 0, 0))], view=dict(az=-58, eye=1.5, ground_z=0), close=dict(at=(0, -.3, .4), az=-60, pitch=16, dist=1.5), notes="Two-wheel launching trolley for one or two people: plank wheels, drawbar, rope-padded bunks for skiffs up to about 4 m. Rolls on SlipwayRamp_HandLaunch. Static mesh; the wheels are not separate.")
def rail_carriage(seed):
    ctx = Ctx(seed); b = ctx.b; G, R = 1.30, .20
    for s in (-1, 1):
        tb(b, FL, -3.6, 3.6, s * G - .13, s * G + .13, .46, .76, TIMBER, key_seed(seed, "lb", s), checks=3, step=.9, r=.014, wear=.006, fix=(-2.7, -.9, .9, 2.7), grime=.8, moss=.1)
        for x in (-2.7, -.9, .9, 2.7):
            lathe(b, [(0, -.05), (.05, -.05), (.05, -.035), (R - .05, -.028), (R - .045, -.045), (R, -.045), (R - .006, .032), (R + .028, .038), (R + .028, .052), (R - .05, .052), (R - .055, .020), (.05, .030), (.05, .05), (0, .05)], (x, s * G, R), (0, -s, 0), 34, IRON, key_seed(seed, "w", x, s), grime=.6); rod(b, (x, s * G - .17, R), (x, s * G + .17, R), .032, IRON, 4, 12)
            for e in (-1, 1): plate(b, [(x + u, s * G + e * .142, z) for u, z in ((-.17, .72), (-.17, .44), (-.07, R - .07), (.07, R - .07), (.17, .44), (.17, .72))], (0, e, 0), .014, GIRON, key_seed(seed, "pl", x, s, e), .6); [bolt(b, (x + u, s * G + e * .142, z), (0, e, 0), .016, 3, GIRON) for u, z in ((-.12, .66), (.12, .66), (-.12, .52), (.12, .52))]; bolt(b, (x, s * G + e * .161, R), (0, e, 0), .026, 5)
    X = (-3.2, -1.6, 0, 1.6, 3.2)
    for x in X:
        tb(b, FL, x - .13, x + .13, -2.05, 2.05, .76, 1.00, TIMBER, key_seed(seed, "cb", x), "v", checks=2, step=.8, r=.014, wear=.006, fix=(-G, G), grime=.75); [bolt(b, (x + e * .07, s * G, 1.00), (0, 0, 1), .018, 6) for s in (-1, 1) for e in (-1, 1)]
        tb(b, FL, x - .11, x + .11, -.24, .24, 1.00, 1.17, TIMBER, key_seed(seed, "kb", x), "v", checks=1, r=.012, wear=.01); tb(b, FL, x - .10, x + .10, -.16, .16, 1.17, 1.27, TIMBER, key_seed(seed, "kc", x), "v", checks=1, r=.016, wear=.012)
    for y in (-.62, .62): boards(b, FL, -3.6, 3.6, y - .22, y + .22, 1.0, 1.04, "u", key_seed(seed, "wk", y), .20, .24, .012, BLEACH)
    for x in (-3.2, 0, 3.2):                                              # hinged arms with bilge pads, held by screw stays
        for s in (-1, 1):
            a, c = V(x, s * 1.92, .98), V(x, s * 1.62, 2.55); [plate(b, [(x + e * .10, s * u, z) for u, z in ((1.80, 1.0), (2.04, 1.0), (2.0, 1.28), (1.76, 1.28))], (e, 0, 0), .012, GIRON, 5, .6) for e in (-1, 1)]
            ts(b, a, c, .17, .15, TIMBER, key_seed(seed, "arm", x, s), up=(0, -s, 0), checks=2, r=.012, wear=.006); [rod(b, (x - .12, s * (1.90 - .0), 1.14), (x + .12, s * 1.90, 1.14), .020, IRON, 3, 10)]
            pad = V(x, s * 1.516, 2.42); tb(b, (pad, rot("x", s * .22)), -.62, .62, -.06, .06, -.15, .15, TIMBER, key_seed(seed, "pad", x, s), checks=1, r=.03, wear=.012); [wraps(b, pad + (u, 0, 0), .115, .013, 4, key_seed(seed, "pw", x, s, u), (1, 0, 0), 2.) for u in (-.46, .36)]
            f, t_ = V(x, s * .98, 1.03), V(x, s * 1.66, 2.02); rod(b, f, t_, .017, IRON, 7, 10); m = (f + t_) / 2; d = unit(t_ - f); lathe(b, [(0, -.13), (.026, -.13), (.034, -.10), (.034, .10), (.026, .13), (0, .13)], m, d, 8, IRON, 8, grime=.7); [ring(b, q, .034, .011, (1, 0, 0), n=16) for q in (f, t_)]
            ctx.hulls.append([(x + u, s * y, z) for u in (-.10, .10) for y, z in ((1.84, 1.0), (2.02, 1.0), (1.54, 2.55), (1.72, 2.55))]); ctx.hbox(x - .62, x + .62, min(s * 1.36, s * 1.60), max(s * 1.36, s * 1.60), 2.26, 2.58)
    for s in (-1, 1): ts(b, (-3.38, s * 1.183, .62), (3.38, -s * 1.183, .62), .05, .10, TIMBER, key_seed(seed, "dg", s), checks=1)
    tb(b, FL, 3.33, 3.60, -G + .13, G - .13, .48, .74, TIMBER, key_seed(seed, "head"), "v", checks=2, r=.012); hb = V(3.61, 0, .61); plate(b, [hb + q for q in ((0, -.22, -.09), (0, .22, -.09), (0, .22, .09), (0, -.22, .09))], (1, 0, 0), .016, IRON, 4); [bolt(b, hb + (0, u, v), (1, 0, 0), .016) for u in (-.17, .17) for v in (-.055, .055)]; ring(b, hb + (.085, 0, 0), .085, .021, (0, 1, 0), n=26, seg=9); chain(b, [hb + (.17, 0, 0), hb + (.42, .02, -.30), hb + (.75, .06, -.52), hb + (1.35, -.05, -.575)], .018, 3)
    ctx.hbox(-3.6, 3.6, -2.05, 2.05, .46, 1.04); [ctx.hbox(-3.0, 3.0, s * G - .17, s * G + .17, 0, .46) for s in (-1, 1)]; ctx.hbox(-3.35, 3.35, -.24, .24, 1.04, 1.27)
    return hdone(ctx, wet=False, pivot="centre between the rails, z = 0 at the rail heads; hauling chain at +X (uphill)", connections=[("keel", (0, 0, 1.27), (0, 0, 1)), ("haul", (3.70, 0, .61), (1, 0, 0))], view=dict(az=-52, eye=2.0, ground_z=0), close=dict(at=(2.7, -1.5, .7), az=-50, pitch=14, dist=2.8),
        notes="Hauling carriage for boats up to about 11 m and 3 m beam, 2.60 m between the rail centres as on SlipwayRamp_RailIncline. Pitch the actor by -5.71 degrees (1 in 10) on the ramp. Arms stand 1.5 m either side of the keel. Static; for motion move the whole actor along the rails.")

# ---------------------------------------------------------------- nets
def net_post_small(seed):
    ctx = Ctx(seed); b = ctx.b; X, H = 1.0, 2.35; pit = math.radians(27)
    for s in (-1, 1):
        logwood(b, [(0, 0), (.062, 0), (.058, 1.0), (.052, H), (0, H)], key_seed(seed, "p", s), n=14, checks=2, O=(s * X, 0, -.0), axis=(0, 0, 1)); hew(b, (.34, .34, .16), (s * X, 0, .02), rot("z", s * .2), LIME, key_seed(seed, "ft", s), r=.03, amp=.008, moss=.35, grime=.7)
        ts(b, (s * X, -.55, H - .02), (s * X, .55, H - .02), .06, .08, TIMBER, key_seed(seed, "arm", s), checks=1); [ts(b, (s * X, e * .05, H - .52), (s * X, e * .42, H - .06), .045, .05, TIMBER, key_seed(seed, "br", s, e), up=(1, 0, 0), checks=0) for e in (-1, 1)]; wraps(b, (s * X, 0, H - .58), .062, .008, 5, key_seed(seed, "ws", s))
        for e in (-1, 1): ts(b, (s * X, 0, H + .30), (s * X, e * .62, H + .30 - .62 * math.tan(pit)), .055, .065, TIMBER, key_seed(seed, "rf", s, e), checks=0)
        tb(b, FL, s * X - .03, s * X + .03, -.03, .03, H - .02, H + .29, TIMBER, 5, "w", checks=0)
    for s in (-1, 1):
        for q in (.12, .36, .58): ts(b, (-X - .22, s * q, H + .35 - q * math.tan(pit)), (X + .22, s * q, H + .35 - q * math.tan(pit)), .06, .024, TIMBER, key_seed(seed, "bt", s, q), up=(0, s * math.sin(pit), math.cos(pit)), checks=0)
        shakes(b, (-X - .25, 0, H + .372), (1, 0, 0), (0, s * math.cos(pit), -math.sin(pit)), 2 * X + .5, .74, key_seed(seed, "sh", s), BLEACH, expo=.15, moss=.25); ts(b, (-X - .27, s * .055, H + .385), (X + .27, s * .055, H + .385), .13, .020, TIMBER, key_seed(seed, "cap", s), up=(0, s * math.sin(pit), math.cos(pit)), checks=0)
    logwood(b, [(0, 0), (.034, 0), (.038, 1.25), (.033, 2.5), (0, 2.5)], 9, n=12, checks=1, O=(-1.25, -.0, 1.76), axis=(1, 0, 0)); [wraps(b, (s * X - s * .0, -.0, 1.71), .070, .009, 3, 4 + s, (.3 * s, 0, 1)) for s in (-1, 1)]
    net(b, over_pole(0, 0, 1.76, .038, .08), 1.62, np.arange(-11, 12) * .115 * .56, .115, seed, TANNED)
    for k in range(4): ring(b, (X + .085 + .014 * k, .02, .98 - .008 * k), .12 + .007 * k, .009, (1, 0, .05), ROPE, k, n=28, seg=7)
    rod(b, (X + .04, .02, 1.10), (X + .19, .02, 1.12), .012, TIMBER, 4, 8); [lathe(b, [(0, 0), (.03, .004), (.055, .03), (.062, .062), (.055, .095), (.03, .12), (0, .124)], (-X - .07, .05 * q, 1.22 - .10 * q), (0, 0, 1), 14, BLEACH, 6 + q, grime=.6) for q in (-1, 0, 1)]; line(b, (-X - .07, -.05, 1.45), (-X - .07, .05, 1.23), .0, .006, 5)
    for s in (-1, 1): ctx.hbox(s * X - .07, s * X + .07, -.07, .07, 0, H)
    ctx.hbox(-.85, .85, -.14, .14, .98, 1.82); ctx.hulls.append([(x, y, z) for x in (-X - .25, X + .25) for y, z in ((-.66, H + .0), (.66, H), (0, H + .40), (0, H + .2))])
    return hdone(ctx, wet=False, pivot="centre, z = 0 at grade; ridge along X", view=dict(az=-60, eye=1.6, ground_z=0), close=dict(at=(.35, -.1, 1.35), az=-68, pitch=6, dist=1.4), notes="Two-post rack for one net, 2.0 m between the posts, small shake gable. The net is real mesh, bark-tanned brown (tinted rope material). Narrow enough for a backyard or a jetty root.")
def drying_hall(seed):
    ctx = Ctx(seed); b = ctx.b; L_, D_, H, pit = 9., 3.2, 3.3, math.radians(33); T = math.tan(pit); XS = (0.15, 3.05, 5.95, 8.85); hd = D_ / 2 - .15; zr = H + .16 + (hd) * T
    for i, x in enumerate(XS):
        for s in (-1, 1):
            hew(b, (.44, .44, .34), (x, s * hd, .06), I3, LIME, key_seed(seed, "ft", i, s), r=.03, amp=.008, chips=.03, moss=.35, grime=.7); tb(b, FL, x - .09, x + .09, s * hd - .09, s * hd + .09, .23, H, TIMBER, key_seed(seed, "p", i, s), "w", checks=2, step=.9, r=.012, wear=.006, grime=.6); ctx.hbox(x - .12, x + .12, s * hd - .12, s * hd + .12, 0, H)
            ts(b, (x, s * (hd - .06), H - .85), (x, s * (hd - .80), H - .02), .09, .10, TIMBER, key_seed(seed, "kb", i, s), up=(1, 0, 0), checks=1)
            for e in (-1, 1):
                if 0 < x + e * .9 < L_: ts(b, (x + e * .06, s * hd, H - .80), (x + e * .76, s * hd, H - .02), .09, .10, TIMBER, key_seed(seed, "kl", i, s, e), up=(0, 1, 0), checks=1)
            ts(b, (x, s * (hd + .52), H + .13 - .52 * T), (x, 0, zr), .09, .13, TIMBER, key_seed(seed, "rf", i, s), checks=1, step=.8)
        tb(b, FL, x - .075, x + .075, -hd - .22, hd + .22, H - .02, H + .16, TIMBER, key_seed(seed, "tb", i), "v", checks=2, step=.8, r=.010); tb(b, FL, x - .06, x + .06, -.06, .06, H + .16, zr - .02, TIMBER, key_seed(seed, "kg", i), "w", checks=1); [ts(b, (x, s * .08, H + .34), (x, s * .72, zr - .72 * T - .06), .07, .08, TIMBER, key_seed(seed, "st", i, s), up=(1, 0, 0), checks=0) for s in (-1, 1)]
    for s in (-1, 1):
        ts(b, (-.02, s * hd, H + .075), (L_ + .02, s * hd, H + .075), .16, .18, TIMBER, key_seed(seed, "wp", s), checks=2, step=1.2)
        for q in np.linspace(-.42, hd - .12, 9): ts(b, (-.28, s * (hd - q), H + .235 + q * T), (L_ + .28, s * (hd - q), H + .235 + q * T), .07, .028, TIMBER, key_seed(seed, "lt", s, round(q, 2)), up=(0, s * math.sin(pit), math.cos(pit)), checks=0, step=1.5)
        O = V(-.32 if s < 0 else L_ + .32, s * (hd + .56), H + .262 - .56 * T); u = V(-s * 1., 0, 0) * -1 if s > 0 else V(1, 0, 0); u = V(1, 0, 0) if s < 0 else V(-1, 0, 0); v = V(0, -s * math.cos(pit), math.sin(pit)); roofing(b, (O, np.stack([u, v, np.cross(u, v)], 1)), rect(0, L_ + .64, 0, (hd + .56) / math.cos(pit)), "shingle", key_seed(seed, "sh", s), .35, .03)
    ts(b, (-.34, -.07, zr + .165), (L_ + .34, -.07, zr + .165), .19, .024, TIMBER, 5, up=(0, -math.sin(pit), math.cos(pit)), checks=0, step=1.); ts(b, (-.34, .07, zr + .165), (L_ + .34, .07, zr + .165), .19, .024, TIMBER, 6, up=(0, math.sin(pit), math.cos(pit)), checks=0, step=1.)
    for k, (y, z, mt, U, drop) in enumerate(((-.78, 2.98, ROPE, 2.45, 2.0), (.05, 3.02, TANNED, 2.5, 2.15), (.84, 2.70, ROPE, 2.3, 1.75))):                      # poles hoisted at both ends, each net in another bay
        x0 = 1.60 + 2.9 * k; logwood(b, [(0, 0), (.040, 0), (.046, 1.35), (.040, 2.7), (0, 2.7)], key_seed(seed, "pl", k), n=12, checks=1, O=(x0 - 1.35, y, z), axis=(1, 0, 0)); m = .15; r_ = int(drop / (m * .56)); net(b, over_pole(x0, y, z, .046, .16, 1.2, k * 1.7), U, np.arange(-r_, r_ + 1) * m * .56, m, key_seed(seed, "net", k), mt, .0036)
        for e in (-1, 1):
            q = V(x0 + e * 1.28, y, H + .02); line(b, (q[0], y, z + .03), (q[0], y, H + .052), 0, .009, k, 3); wraps(b, (q[0] - .02, y, z), .044, .009, 3, 4, (1, 0, 0)); xb = XS[k] if e < 0 else XS[k + 1]
        for e in (-1, 1): xq = x0 + e * 1.28; ts(b, (xq, -hd - .05, H + .20), (xq, hd + .05, H + .20), .07, .10, TIMBER, key_seed(seed, "hb", k, e), checks=1, step=1.); sheave(b, (xq, y, H + .085), .045, (0, 1, 0), 5, w=.6); [rod(b, (xq, y + f * .022, H + .165), (xq, y + f * .022, H + .072), .006, IRON, 5, 7) for f in (-1, 1)]; rod(b, (xq, y - .030, H + .085), (xq, y + .030, H + .085), .007, IRON, 6, 8); line(b, (xq + .045, y, H + .10), (xq + .045, (hd - .0) * (1 if y > 0 else -1), H - .30), .02, .008, 7, 6)
    for z in (.62, 1.08): [ts(b, (a + .09, hd, z), (c - .09, hd, z), .035, .13, BLEACH, key_seed(seed, "rl", a, z), up=(0, 0, 1), checks=0) for a, c in zip(XS[:-1], XS[1:])]
    cask(b, (8.3, .95, .36), .27, .72, key_seed(seed, "bar"), (0, 0, 1)); ctx.hbox(8.03, 8.57, .68, 1.22, 0, .72); [coil(b, (7.55, 1.0, .0), .24, .012, 8, 6)]
    ctx.hbox(.2, L_ - .2, hd - .03, hd + .03, .5, 1.16)
    for k, (y, z, drop) in enumerate(((-.78, 2.98, 2.0), (.05, 3.02, 2.15), (.84, 2.70, 1.75))): ctx.hbox(.42 + 2.9 * k, 2.78 + 2.9 * k, y - .2, y + .2, z - drop, z + .05)
    for s in (-1, 1): ctx.hulls.append([(x, s * y, z) for x in (-.32, L_ + .32) for y, z in ((hd + .56, H + .15 - .56 * T), (hd + .56, H + .30 - .56 * T), (0, zr + .02), (0, zr + .18))])
    return hdone(ctx, wet=False, pivot="start of the ridge line on the ground: x = 0..9, centre at y = 0, z = 0 at grade", connections=[("front", (4.5, -1.6, 0), (0, -1, 0))], view=dict(az=-56, eye=1.8, ground_z=0), close=dict(at=(4.6, -.6, 2.3), az=-62, pitch=2, dist=3.4), notes="Open drying hall, 9 x 3.2 m, eaves at 2.9 m. Three nets hang from hoisted poles, one tanned; the back is closed by two rails. Nets are real mesh: put a far proxy or an impostor behind 60 m.")

# ---------------------------------------------------------------- winches
def windlass(seed):
    ctx = Ctx(seed); b = ctx.b; W = .62; zc = .72
    for s in (-1, 1):
        x = s * W; tb(b, FL, x - .06, x + .06, -.75, .75, .0, .13, TIMBER, key_seed(seed, "sl", s), "v", checks=2, r=.012, moss=.3, grime=.8)
        for e in (-1, 1): ts(b, (x, e * .52, .13), (x, e * .06, 1.02), .10, .11, TIMBER, key_seed(seed, "a", s, e), up=(1, 0, 0), checks=1, r=.010)
        tb(b, FL, x - .062, x + .062, -.20, .20, zc - .16, zc - .06, TIMBER, key_seed(seed, "sd", s), "v", checks=0, r=.01); [bolt(b, (x + s * .062, e * .13, zc - .11), (s, 0, 0), .012, 2) for e in (-1, 1)]; flat(b, frame((x + s * .052, 0, 0), (s, 0, 0)), rect(-.10, .10, .94, 1.0), .008, .008, seed=3); [bolt(b, (x + s * .06, e * .075, .97), (s, 0, 0), .010, 4) for e in (-1, 1)]
    [tb(b, FL, -W + .06, W - .06, y - .05, y + .05, .015, .115, TIMBER, key_seed(seed, "ct", y), checks=0, r=.010) for y in (-.55, .55)]
    logwood(b, [(0, 0), (.045, 0), (.045, .24), (.052, .25), (.135, .27), (.150, .42), (.146, .80), (.150, 1.18), (.135, 1.33), (.052, 1.35), (.045, 1.36), (.045, 1.60), (0, 1.60)], key_seed(seed, "dr"), n=24, checks=3, O=(-.80, 0, zc), axis=(1, 0, 0)); [band(b, .150, q, q + .035, .007, 5, (-.80, 0, zc), (1, 0, 0), 30) for q in (.345, 1.215)]
    for k, (x, a) in enumerate(((-.36, .50), (.36, .50 + math.pi / 2))):                         # handspikes through the barrel
        d = V(0, math.cos(a), math.sin(a)); lathe(b, [(0, -.55), (.018, -.55), (.024, -.45), (.027, 0), (.024, .55), (.019, .82), (0, .825)], (x, 0, zc), d, 10, TIMBER, key_seed(seed, "hs", k), grime=.4); [lathe(b, [(.030, 0), (.046, 0), (.046, .006), (.030, .006)], V(x, 0, zc) + d * s * .149, d * s, 12, IRON, 3) for s in (-1, 1)]
    n = 14; a = np.arange(n * 2) * math.pi / n; P = np.stack([np.cos(a), np.sin(a)], 1) * np.where(np.arange(n * 2) % 2 == 0, .185, .150)[:, None]; bracket(b, (V(-.462, 0, zc), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)), P, .022, 6, IRON); ts(b, (-.474, .36, .43), (-.474, .155, zc - .035 + .0), .020, .035, IRON, 7, checks=0, r=.004); rod(b, (-.56, .36, .43), (-.46, .36, .43), .014, IRON, 8)
    wraps(b, (-.15, 0, zc), .148, .014, 8, key_seed(seed, "rp"), (1, 0, 0), 2.04); ex = -.15 + 8 * .014 * 2.04; line(b, (ex, -.10, zc - .125), (ex + .02, -1.15, .02), .10, .014, 8); coil(b, (ex + .12, -1.36, .0), .20, .014, 5, 9)
    for s in (-1, 1): ctx.hulls.append([(s * W + e, y, z) for e in (-.07, .07) for y, z in ((-.75, 0), (.75, 0), (-.12, 1.05), (.12, 1.05))])
    ctx.hbox(-W, W, -.16, .16, zc - .16, zc + .16)
    return hdone(ctx, wet=False, pivot="centre of the frame, z = 0 at grade; the rope leaves towards -Y", connections=[("rope", (.1, -1.1, .05), (0, -1, 0))], view=dict(az=-55, eye=1.5, ground_z=0), close=dict(at=(-.3, -.1, .75), az=-62, pitch=14, dist=1.35), notes="Beach windlass: log barrel, two handspikes that are moved from hole to hole, ratchet and pawl. For hauling a skiff up SlipwayRamp_HandLaunch. Static mesh.")
def capstan(seed):
    ctx = Ctx(seed); b = ctx.b; n = 8
    for k in range(n):                                                    # stone ring
        a = 2 * math.pi * k / n + .2; r0, r1 = .50, 1.05; h = math.pi / n - .008; q = [(r * math.cos(t), r * math.sin(t)) for r, t in ((r1, a - h), (r1 * 1.0, a), (r1, a + h), (r0, a + h), (r0, a), (r0, a - h))]; q[4] = tuple(np.mean([q[3], q[5]], 0)); prism(b, ccw(q), (V(0, 0, .14 + .003 * (k % 3)), I3), .22, LIME, key_seed(seed, "st", k), grime=.55, moss=.12)
    lathe(b, [(.0, .125), (.52, .125)][::-1], n=24, mat=GRIT, seed=3); lathe(b, [(.46, .13), (.46, .175), (.40, .185), (.40, .205), (0, .205)], n=36, mat=IRON, seed=4, grime=.7); [bolt(b, (.43 * math.cos(a), .43 * math.sin(a), .18), (0, 0, 1), .014) for a in np.arange(12) * math.pi / 6]
    m = 28; a = np.arange(m * 2) * math.pi / m; P = np.stack([np.cos(a), np.sin(a)], 1) * np.where(np.arange(m * 2) % 2 == 0, .385, .345)[:, None]; bracket(b, (V(0, 0, .245), I3), P, .038, 5, IRON)
    logwood(b, [(0, .25), (.30, .25), (.31, .28), (.275, .34), (.225, .56), (.225, .70), (.26, .86), (.27, .90), (0, .90)], key_seed(seed, "dr"), n=36, checks=4, O=(0, 0, 0), axis=(0, 0, 1))
    for k in range(8):                                                    # whelps
        a = 2 * math.pi * k / 8; Rz = rot("z", a); pr = [(.265, .30), (.335, .30), (.318, .38), (.268, .58), (.268, .70), (.305, .86), (.24, .86)]; bracket(b, (Rz @ V(0, -.030, 0), Rz @ np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1)), pr, .060, key_seed(seed, "wh", k), TIMBER, ang=math.pi / 2)
    for z, r in ((.875, .285), (1.115, .43)): band(b, r, z - .02, z + .02, .012, 6, n=44)
    logwood(b, [(0, .90), (.40, .90), (.43, .92), (.43, 1.13), (.40, 1.16), (.15, 1.19), (0, 1.19)], key_seed(seed, "hd"), n=40, checks=4, O=(0, 0, 0), axis=(0, 0, 1)); lathe(b, [(.13, 1.18), (.13, 1.20), (.10, 1.215), (0, 1.22)], n=20, mat=IRON, seed=7)
    for k in range(8):
        a = 2 * math.pi * k / 8 + .13; d = V(math.cos(a), math.sin(a), 0); flat(b, frame(V(0, 0, 1.02) + d * .43, d), rect(-.075, .075, -.075, .075), .008, .008, seed=k); L_ = 1.75 if k != 5 else 0
        if L_: ts(b, d * .40 + (0, 0, 1.02), d * (.43 + L_) + (0, 0, 1.02), .075, .080, TIMBER, key_seed(seed, "br", k), checks=1, r=.018, wear=.004, step=.6, grime=.35); band(b, .042, 0, .03, .006, 5, d * (.43 + L_ - .06) + (0, 0, 1.02), d, 10)
    for k in range(2): p = rot("z", k * math.pi + .6) @ V(.40, 0, 0); ts(b, p + (0, 0, .235), rot("z", k * math.pi + .16) @ V(.372, 0, .235), .045, .03, IRON, 8, checks=0, r=.004); rod(b, p + (0, 0, .20), p + (0, 0, .27), .018, IRON, 9, 10)
    ang = np.linspace(0, 2 * math.pi * 3.5, 120); r_ = .286 + .010 * np.cos(8 * ang); z = .50 + ang / (2 * math.pi) * .046; H0 = np.stack([r_ * np.cos(ang), r_ * np.sin(ang), z], 1); e0, e1 = H0[0], H0[-1]; tube(b, np.vstack([[e0 + (.05, -2.35, -.46), e0 + (.03, -1.4, -.40), e0 + (.01, -.55, -.12)], H0]), .021, ROPE, 9, 5, amp=.001, grime=.55); t = V(-math.sin(ang[-1]), math.cos(ang[-1]), 0); tube(b, [e1, e1 + t * .18, e1 + t * .55 + (0, 0, -.22), e1 + t * 1.0 + (0, 0, -.50), e1 + t * 1.5 + (0.05, 0, -.60)], .021, ROPE, 9, 6, grime=.55)
    ctx.hulls += [disc_hull(1.05, 0, .14, 12), disc_hull(.43, .14, 1.19, 10)] + [[tuple(rot("z", 2 * math.pi * k / 8 + .13) @ V(x, y, z)) for x in (.4, 2.18) for y in (-.05, .05) for z in (.96, 1.08)] for k in range(8) if k != 5]
    return hdone(ctx, wet=False, pivot="axis of the drum, z = 0 on the quay; the hawser leaves towards -Y", connections=[("hawser", (.35, -2.35, .05), (0, -1, 0))], view=dict(az=-56, eye=2.0, ground_z=0), close=dict(at=(0, -.4, .8), az=-60, pitch=20, dist=2.), notes="Quay capstan for eight people, bars at 1.02 m; one bar is missing on purpose, so a lane stays open to walk in. Bars collide, keep 2.3 m clear around the axis. Static; to turn it, split drum and stone ring in the .blend (separate loose parts).")

# ---------------------------------------------------------------- cranes: a fixed part and a slewing part with the same pivot
def davit_foot(seed):
    ctx = Ctx(seed); b = ctx.b; hew(b, (.92, .92, .30), (0, 0, .15), I3, LIME, key_seed(seed, "a"), r=.03, amp=.008, chips=.03, moss=.2, grime=.55); hew(b, (.70, .70, .16), (0, 0, .375), I3, LIME, key_seed(seed, "b"), r=.022, amp=.005, chips=.02, moss=.15, grime=.5)
    lathe(b, [(0, .455), (.285, .455), (.285, .49), (.20, .505), (.165, .56), (.150, .64), (.150, .68), (.128, .70), (.112, 1.4), (.100, 2.60), (.100, 2.66), (0, 2.66)], n=26, mat=GIRON, seed=4, grime=.5); [bolt(b, (.235 * math.cos(a), .235 * math.sin(a), .49), (0, 0, 1), .017, 5, GIRON) for a in np.arange(8) * math.pi / 4 + .39]
    for a in np.arange(4) * math.pi / 2: R_ = rot("z", a); plate(b, [R_ @ V(*q) for q in ((.13, 0, .50), (.26, 0, .50), (.145, 0, .82), (.118, 0, .82))], R_ @ V(0, -1, 0), .014, GIRON, 7)
    for z in (.96, 1.86): lathe(b, [(.10, z - .03), (.148, z - .03), (.152, z - .02), (.152, z + .0), (.10, z + .0)], n=26, mat=BRASS, seed=6, grime=.3)
    ctx.hbox(-.46, .46, -.46, .46, 0, .46); ctx.hulls.append(disc_hull(.15, .46, 2.66, 8))
    return hdone(ctx, wet=False, pivot="slewing axis, z = 0 on the quay", connections=[("slew", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, eye=1.6, ground_z=0, fill=1.), close=dict(at=(0, -.1, .7), az=-60, pitch=14, dist=1.5), notes="Fixed foot: two stones and a cast mast with bronze bearing rings. The slewing part ORRA-0593_CraneLatticeFrame_DavitJib uses the same pivot.")

def davit_jib(seed):
    ctx = Ctx(seed); b = ctx.b; g = Buf(); tip = V(0, -2.35, 3.42)
    for z0, z1 in ((.965, 1.13), (1.865, 2.03)): lathe(g, [(.122, z0), (.165, z0), (.172, z0 + .01), (.172, z1 - .01), (.165, z1), (.122, z1), (.122, z0)], n=26, mat=IRON, seed=3, grime=.5)
    n = 6; t = np.linspace(0, 1, n); a0 = np.array([(-.11, -.17, 1.88), (.11, -.17, 1.88), (.11, -.17, 2.60), (-.11, -.17, 2.60)]); a1 = np.array([(-.06, tip[1] + .10, tip[2] - .10), (.06, tip[1] + .10, tip[2] - .10), (.06, tip[1] + .06, tip[2] + .04), (-.06, tip[1] + .06, tip[2] + .04)]); C = np.array([a0 + (a1 - a0) * q for q in t]); box_truss(g, C, key_seed(seed, "j"), .052, .008, .034, .006, plates=False)
    for s in (-1, 1):
        plate(g, [(s * .118, y, z) for y, z in ((.0, 1.86), (-.30, 1.86), (-.30, 2.66), (.0, 2.66))][::s], (s, 0, 0), .010, IRON, 5); plate(g, [(s * .070, tip[1] + u, tip[2] + v) for u, v in ((.22, -.16), (-.06, -.09), (-.11, .0), (-.05, .09), (.22, .02))][::s], (s, 0, 0), .010, IRON, 6); rivets(g, [(s * .1185, y, z) for y in (-.05, -.25) for z in np.linspace(1.92, 2.60, 6)] + [(s * .0705, tip[1] + u, tip[2] + v) for u, v in ((.17, -.11), (.17, .0), (.08, -.10), (.06, .035))], (s, 0, 0), .011, 7, IRON)
        ts(g, (s * .10, -.165, 1.05), (s * .078, -1.42, 2.735), .012, .060, IRON, key_seed(seed, "st", s), checks=0, r=.002)
    lathe(g, [(.105, 2.62), (.135, 2.62), (.135, 2.70), (.06, 2.76), (.03, 2.80), (0, 2.805)], n=22, mat=IRON, seed=9); b.merge(as_green(g))
    sheave(b, tip, .115, (1, 0, 0), 11); drum = V(0, .30, 1.42)                                       # hand winch behind the mast
    for s in (-1, 1): plate(b, [(s * .16, y, z) for y, z in ((.10, 1.0), (.42, 1.30), (.42, 1.56), (.10, 1.10 + .85))][::s], (s, 0, 0), .010, GIRON, 12); ts(b, (s * .152, .0, 1.05), (s * .152, .16, 1.05), .012, .10, GIRON, 13, checks=0, r=.002); ts(b, (s * .152, .0, 1.945), (s * .152, .16, 1.945), .012, .10, GIRON, 14, checks=0, r=.002)
    lathe(b, [(0, -.15), (.115, -.15), (.115, -.135), (.062, -.13), (.062, .13), (.115, .135), (.115, .15), (0, .15)], drum, (1, 0, 0), 26, IRON, 15, grime=.6); wraps(b, drum - V(.11, 0, 0), .062, .010, 9, 16, (1, 0, 0), 2.05, IRON); gear(b, drum + V(.195, 0, 0), 40, .009, .03, 17); rod(b, drum - V(.180, 0, 0), drum + V(.226, 0, 0), .0312, IRON, 27, 14); pn = drum + V(.195, -.0, 0) + V(0, .04, .222); gear(b, pn, 12, .009, .034, 18, .1); rod(b, pn - V(.36, 0, 0), pn + V(.17, 0, 0), .014, IRON, 19, 10)
    for s in (-1, 1): plate(b, [(s * .16, y, z) for y, z in ((.26, 1.54), (.42, 1.54), (.40, 1.72), (.27, 1.72))][::s], (s, 0, 0), .010, GIRON, 12)
    q = pn + V(.17, 0, 0); ts(b, q, q + V(0, .16, -.26), .016, .034, IRON, 20, up=(1, 0, 0), checks=0, r=.004); h = q + V(0, .16, -.26); rod(b, h, h + V(.13, 0, 0), .018, TIMBER, 21, 10)
    a = np.linspace(.62, math.pi, 10); ov = [tip + V(0, math.cos(q_), math.sin(q_)) * .110 for q_ in a]; chain(b, np.vstack([[drum + V(0, -.05, .062), (0, -.30, 2.80 - .02), tip + V(0, .52, -.14)], ov, [tip + V(0, -.110, -.4), tip + V(0, -.110, -1.35)]]), .0085, 22); hz = tip + V(0, -.110, -1.35); e = hook(b, hz, 23, .62, math.pi / 2)
    e = hz - V(0, 0, .30); ring(b, e, .045, .009, (0, 1, 0), n=18); [chain(b, [e + V(s * .02, 0, -.04), e + V(s * .34, 0, -.72)], .0075, 24 + s) for s in (-1, 1)]; [ring(b, e + V(s * .35, 0, -.76), .034, .008, (0, 1, 0), n=16) for s in (-1, 1)]
    ctx.hulls += [disc_hull(.17, .96, 2.72, 8), [tuple(c) for c in np.vstack([C[0], C[-1]])]]; ctx.hbox(-.20, .24, .12, .44, 1.0, 1.75)
    return hdone(ctx, wet=False, pivot="slewing axis, z = 0 on the quay (same as the foot); jib towards -Y", connections=[("hook", tuple(np.round(e - V(0, 0, .2), 3)), (0, 0, -1)), ("crank", tuple(np.round(h, 3)), (1, 0, 0))], view=dict(az=-32, eye=1.7, ground_z=0), close=dict(at=(0, .1, 1.6), az=30, pitch=8, dist=1.7), notes="Slewing part of the small quay davit: riveted lattice jib of green painted iron, 2.45 m reach, hand winch, chain with a two-leg sling. Rotate it about Z on the foot. Winch and chain do not move on their own.")
def pedestal(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); hw = 1.62; hs = [.50, .46, .46, .46, .42]; z = -.12
    masonry_box(b, -hw + .2, hw - .2, -hw + .2, hw - .2, -.1, 2.2, 3)
    for j, h in enumerate(hs):                                            # quoins bond round the corners, course by course
        w = hw + (.12 if j == 0 else -.012 * j); a, c = (.82, .46) if j % 2 else (.46, .82)
        for sx in (-1, 1):
            for sy in (-1, 1): hew(b, (a - .01, c - .01, h - .01), (sx * (w - a / 2), sy * (w - c / 2), z + h / 2), I3, LIME, key_seed(seed, "q", j, sx, sy), r=.028, amp=.007, chips=.03, moss=.25 if j == 0 else .08, grime=.55)
        for k in range(4):
            R_ = rot("z", k * math.pi / 2); e = a if k % 2 == 0 else c; L_ = 2 * (w - e); x = -w + e
            for i, l in enumerate(split_len(L_, .55, .95, r)): hew(b, (l - .01, .34, h - .01), R_ @ V(x + l / 2, -w + .17 + r.uniform(-.006, .006), z + h / 2), R_, LIME, key_seed(seed, "f", j, k, i), r=.026, amp=.007, chips=.026, moss=.25 if j == 0 else .08, grime=.55); x += l
        z += h
    for k in range(4):                                                    # weathered cornice
        R_ = rot("z", k * math.pi / 2); x = -hw - .16
        for i, l in enumerate(split_len(2 * hw + .32 - .62, .8, 1.2, r)): hew(b, (l - .008, .62, .24), R_ @ V(x + l / 2, -hw - .16 + .31, z + .12), R_, LIME, key_seed(seed, "c", k, i), r=.04, amp=.007, chips=.03, moss=.18, grime=.6); x += l
    zt = z + .24; masonry_box(b, -hw + .46, hw - .46, -hw + .46, hw - .46, z, zt - .015, 5); lathe(b, [(1.24, zt - .02), (1.24, zt + .05), (1.20, zt + .06), (1.10, zt + .06), (1.10, zt + .11), (1.02, zt + .11), (1.02, zt + .04), (.36, zt + .04), (.30, zt + .16), (.0, zt + .16)], n=56, mat=IRON, seed=6, grime=.7); [bolt(b, (1.17 * math.cos(a), 1.17 * math.sin(a), zt + .06), (0, 0, 1), .024) for a in np.arange(16) * math.pi / 8]
    for i, zz in enumerate(np.arange(.42, zt - .10, .36)):                # rungs on the +X side
        x = hw + (.02 if zz > .4 else .12); tube(b, [(x - .08, -.20, zz), (x + .13, -.20, zz), (x + .15, -.18, zz), (x + .15, .18, zz), (x + .13, .20, zz), (x - .08, .20, zz)], .014, IRON, 8, i, grime=.7)
    for s in (-1, 1): tube(b, [(hw + .04, s * .26, zt - .02), (hw + .04, s * .26, zt + .62), (hw - .02, s * .26, zt + .70), (hw - .22, s * .26, zt + .70), (hw - .28, s * .26, zt + .62), (hw - .28, s * .26, zt - .02)], .017, IRON, 9, 7, grime=.6)
    ctx.hbox(-hw - .1, hw + .1, -hw - .1, hw + .1, -.1, z); ctx.hbox(-hw - .16, hw + .16, -hw - .16, hw + .16, z, zt); ctx.hulls.append(disc_hull(1.2, zt, zt + .08, 12)); PED["z"] = zt
    return hdone(ctx, wet=False, spots=[(1.7, 0, zt, 1.2, .25), (0, -1.75, zt, 1.0, .3), (-1.7, .3, zt, 1.1, .3)], pivot="slewing axis, z = 0 on the quay", connections=[("slew", (0, 0, 0), (0, 0, 1))], view=dict(az=-56, eye=1.8, ground_z=0), close=dict(at=(1.5, -1.5, 1.4), az=-48, pitch=8, dist=3.2), notes=f"Stone pedestal of the quay crane, 3.5 m square, top at {zt:.2f} m, with rungs on the +X side and a cast slewing ring. The jib ORRA-1093_CraneLatticeFrame_QuayJib uses the same pivot.")
PED = {"z": 2.42}
def quay_jib(seed):
    ctx = Ctx(seed); b = ctx.b; m_ = Buf(); zt = PED["z"]; zp = zt + .13; th = math.radians(54); LJ = 12.5; d = V(0, -math.cos(th), math.sin(th)); up = np.cross(d, V(1, 0, 0)); foot = V(0, -1.02, zp + .42); tip = foot + d * LJ
    lathe(b, [(0, zp - .01), (1.30, zp - .01), (1.30, zp + .06), (0, zp + .06)], n=56, mat=IRON, seed=1, grime=.6); [lathe(b, [(0, -.05), (.05, -.05), (.055, .05), (0, .05)], (1.06 * math.cos(a), 1.06 * math.sin(a), zp - .015 + .0), (math.cos(a), math.sin(a), 0), 12, IRON, 2) for a in np.arange(12) * math.pi / 6 + .1]; z0 = zp + .06
    n = 13; t = np.linspace(0, 1, n); wd = np.interp(t, (0, .25, .6, 1), (.56, .50, .36, .13)); hh = np.interp(t, (0, .22, .5, 1), (.10, .44, .44, .13)); C = np.array([[foot + d * LJ * q + V(1, 0, 0) * sx * w + up * sy * h for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for q, w, h in zip(t, wd, hh)]); box_truss(b, C, key_seed(seed, "jib"), .085, .011, .050, .007, cross=(), plates=False)
    A = V(0, 1.02, zp + 3.55)
    for s in (-1, 1):                                                     # side frames: jib foot, winch bearings, king post
        x = s * .66; plate(b, [(x, y, z) for y, z in ((-1.18, z0), (.95, z0), (.95, z0 + .30), (-.72, z0 + .72), (-1.18, z0 + .62))][::s], (s, 0, 0), .016, IRON, key_seed(seed, "sf", s), .6); plate(b, [(x + s * .018, y, z) for y, z in ((-.10, z0 + .3), (.75, z0 + .3), (.60, z0 + 1.30), (.05, z0 + 1.30))][::s], (s, 0, 0), .014, IRON, key_seed(seed, "wf", s), .6)
        rivets(b, [(x + s * .012, y, z0 + .05) for y in np.arange(-1.1, .95, .13)] + [(x + s * .0185, y, z) for y in (.0, .62) for z in np.arange(z0 + .42, z0 + 1.0, .13)], (s, 0, 0), .014, 4, IRON); angle_in(b, (x + s * .001, -1.18, z0), (x + s * .001, .95, z0), (0, 0, 1), (s, 0, 0), .08, .010, 5)
        rod(b, (s * .54, -1.02, zp + .42), (s * .72, -1.02, zp + .42), .055, IRON, 6, 14); ts(b, (x, .10, z0 + .55), A + V(s * .20, 0, -.05), .10, .16, IRON, key_seed(seed, "k1", s), up=(1, 0, 0), checks=0, r=.006); ts(b, (x, 1.18, z0), A + V(s * .20, .02, -.05), .10, .13, IRON, key_seed(seed, "k2", s), up=(1, 0, 0), checks=0, r=.006); ts(b, (x, .42, z0 + 1.55), (x * .82, 1.12, z0 + 1.55), .06, .08, IRON, 7, checks=0, r=.004)
        rod(b, A + V(s * .16, 0, .06), tip + V(s * .10, 0, .0) + up * .17, .021, IRON, 8, 10); [ring(b, q, .055, .016, (1, 0, 0), n=20) for q in (A + V(s * .16, -.03, .07), tip + V(s * .10, .04, .0) + up * .17)]; m = A * .72 + (tip + up * .17) * .28 + V(s * .143, 0, .04); e = unit(tip + up * .17 - A); lathe(b, [(0, -.20), (.034, -.20), (.044, -.16), (.044, .16), (.034, .20), (0, .20)], m, e, 10, IRON, 9)
        plate(b, [tip + V(s * .15, 0, 0) + d * u + up * v for u, v in ((-.45, -.14), (.16, -.16), (.30, -.02), (.20, .20), (-.45, .16))][::s], (s, 0, 0), .014, IRON, 10, .6); rivets(b, [tip + V(s * .1505, 0, 0) + d * u + up * v for u, v in ((-.38, -.08), (-.38, .10), (-.22, -.09), (-.22, .11), (-.05, .12))], (s, 0, 0), .015, 11, IRON)
    lobox(b, (.62, .16, .22), A, hk.X3, IRON, 12, .0005, .6); rod(b, A + V(-.30, 0, .06), A + V(.30, 0, .06), .035, IRON, 13, 12)
    hew(b, (1.18, .52, .86), (0, 1.00 + .16, z0 + .43), I3, IRON, 14, r=.03, amp=.002, chips=0, grime=.7); [lobox(b, (1.20, .54, .035), (0, 1.16, z0 + q), hk.X3, IRON, 15, .0005, .7) for q in (.12, .74)]        # cast counterweight
    dr = V(0, .33, z0 + .86); lathe(b, [(0, -.50), (.36, -.50), (.36, -.47), (.21, -.46), (.21, .46), (.36, .47), (.36, .50), (0, .50)], dr, (1, 0, 0), 40, IRON, 16, grime=.6); wraps(m_, dr - V(.42, 0, 0), .21, .013, 24, 17, (1, 0, 0), 2.06); gear(m_, dr + V(.58, 0, 0), 64, .0125, .055, 18, spokes=6, bore=.04, hub=.09); rod(m_, dr - V(.700, 0, 0), dr + V(.700, 0, 0), .046, IRON, 28, 16); pn = dr + V(.58, -.352, .352); gear(m_, pn, 16, .0125, .065, 19, .1); rod(m_, pn - V(1.42, 0, 0), pn + V(.42, 0, 0), .024, IRON, 20, 12); [ring(b, pn + V(-1.10 if s < 0 else -.05, 0, 0), .05, .018, (1, 0, 0), n=18) for s in (-1, 1)]
    for s, a in ((-1, .5), (1, .5 + math.pi)): q = pn + V(.42, 0, 0) if s > 0 else pn - V(1.42, 0, 0); h = q + V(0, math.cos(a), math.sin(a)) * .38; ts(b, q, h, .022, .05, IRON, 21, up=(1, 0, 0), checks=0, r=.006); rod(m_, h, h + V(s * .30, 0, 0), .020, TIMBER, 22, 10)
    for s in (-1, 1): plate(b, [(s * .665, y, z) for y, z in ((pn[1] - .14, z0 + .70), (pn[1] + .16, z0 + .70), (pn[1] + .10, pn[2] + .10), (pn[1] - .10, pn[2] + .10))][::s], (s, 0, 0), .016, IRON, 23)
    sheave(m_, tip + d * .06, .24, (1, 0, 0), 24, w=1.6); c = tip + d * .06; a = np.linspace(th - math.pi / 2 + math.pi / 2 - .0, 0, 2); ph = np.linspace(math.pi / 2 - (math.pi / 2 - th) - .0, math.pi, 12); ov = [c + V(0, math.cos(q), math.sin(q)) * .228 for q in ph]; tube(b, np.vstack([[dr + V(.05, -.14, .16), dr + V(.03, -1.6, 2.3 + .0), foot + d * LJ * .6 + up * .52, c - d * .9 + up * .26], ov, [c + V(0, -.228, -1.5), c + V(0, -.228, -8.2)]]), .013, ROPE, 9, 25, grime=.6)
    as_green(b, BLACKP); b.merge(m_); p = c + V(0, -.228, -8.2); hook(b, p, 26, 1.5, math.pi / 2)
    ctx.hulls += [disc_hull(1.30, zp, z0, 12)]; ctx.hbox(-.70, .70, -1.18, 1.42, z0, z0 + .9); ctx.hbox(-.70, .85, -.10, .80, z0 + .9, z0 + 1.45); ctx.hulls += [[tuple(q) for i in (a_, c_) for q in C[i]] for a_, c_ in ((0, 3), (3, 8), (8, 12))]; ctx.hulls.append([tuple(A + V(x, y, z)) for x in (-.32, .32) for y in (-.12, .12) for z in (-.15, .12)] + [(x, 1.18, z0) for x in (-.7, .7)])
    return hdone(ctx, wet=False, pivot="slewing axis, z = 0 on the quay (same as the pedestal); jib towards -Y", connections=[("hook", tuple(np.round(p - V(0, 0, .75), 3)), (0, 0, -1)), ("jib_head", tuple(np.round(tip, 3)), (0, -1, 0))], view=dict(az=-24, eye=1.8, ground_z=0), close=dict(at=(0, .2, z0 + .9), az=-30, pitch=6, dist=4.2),
        notes=f"Slewing part of the cargo crane: riveted lattice jib of 12.5 m at 54 degrees, head {tip[2]:.1f} m above the quay, reach {-tip[1]:.1f} m, geared hand winch, counterweight. Rotate it about Z on the pedestal; keep the axis 2.4 m from the quay edge. Thin bars alias at distance: check a far proxy in Unreal.")
