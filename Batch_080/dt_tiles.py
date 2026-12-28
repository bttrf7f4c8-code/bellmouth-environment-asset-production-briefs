"""Clay-tile covering for the roof of the construction kit (ORRA-0231, 0232): same rafters, boards, grid and pivots as the shingled pieces of Batch_018, so the two can be exchanged one for one."""
import ak_build_a as K
from ak_build_a import *
from ak_parts import Ctx, CLAY
from ak_roofs import stamp, _tpl_pantile, ridge
ZR = .190; SHAKES = K.shakes                               # height of the ridge tiles above the ridge line of the kit
def claytiles(b, f, u0, u1, v0, v1, seed, w=.1425, step=0., ends=None, moss=.30, ex=.3125):
    """Interlocking clay tiles, ten to a panel of 2 m, eight courses to a slope of 2.5 m. The columns and courses run on over the seams of the pieces."""
    n = int(round((v1 - v0) / ex)); m = max(1, int(round((u1 - u0) / .2))); cw = (u1 - u0) / m; A_, C_ = np.meshgrid(u0 + (np.arange(m) + .5) * cw, v0 + np.arange(n) * ex); A_, C_ = A_.ravel(), C_.ravel(); ln = ex + .07; stamp(b, _tpl_pantile(cw, ln, m == 1 or v0 < 0), mv(f, w=w + .001), A_, C_, CLAY, seed, jit=(.004, .006, .003), moss=moss, ang=.010, sy=np.clip((v1 + .015 - C_) / ln, .12, 1))
    if v0 < 0: T(b, u0 + .001, u1 - .001, v0 + .012, v0 + .050, w - .001, w + .019, GRIT, seed + 5, "u", f, r=.004, checks=0, grime=.6)                                        # mortar under the lowest course
    if m == 1:                                                                                # mortar under the outer edge of the tiles along the gable: one wedge for each course, its top inside the thickness of the tile
        left = u0 < -.1; x = u0 + .012 if left else u1 - .046; h0, h1 = (.015, .005) if left else (.045, .031); O, R = f
        for k in range(n): a, c = v0 + k * ex - .008, min(v0 + (k + 1) * ex - .012, v1 - .004); a = max(a, v0 + .004); prism(b, ccw(np.array([(a, w - .001), (c, w - .001), (c, w + h1), (a, w + h0)])), (O + R[:, 0] * (x + .034), np.stack([R[:, 1], R[:, 2], R[:, 0]], 1)), .034, GRIT, seed + 6 + k, grime=.6)
def tiled(fn, seed, note):
    """Builds a roof piece of the kit with clay tiles in the place of the shakes."""
    K.shakes = claytiles
    try: q = fn(seed)
    finally: K.shakes = SHAKES
    q["notes"] = note; q["view"] = dict(q["view"], fill=.76); q.setdefault("ring_z", q["view"].get("ground_z", -.004)); return q
def panel(seed): return tiled(K.roof_panel, seed, "Clay-tiled roof panel over one grid square: 2.00 m along the eave, 2.00 m of depth, 1.50 m of rise. Rafters and boarding as in RoofPanel_2m. The other side of the roof is the same piece turned by 180 degrees.")
def eaves(seed): return tiled(K.eave, seed, "Carries a clay-tiled roof 0.50 m out over the wall: rafter tails, eave board, two curved struts, mortar under the lowest course of tiles. Fits RoofPanel_ClayTile_2m, place as EaveExtension_2m.")
def verge_l(seed): return tiled(K.verge, seed, "Overhang of a clay-tiled roof beside its left end, 0.25 m, with barge board and a mortar edge. Place as RoofVerge_Left.")
def verge_le(seed): return tiled(K.verge_eave, seed, "Lower end of the left overhang of a clay-tiled roof. Place as RoofVerge_LeftEave.")
def verge_rt(seed): return tiled(K.verge_r, seed, "Overhang of a clay-tiled roof beside its right end, 0.25 m, with barge board and a mortar edge. Place as RoofVerge_Right.")
def verge_re(seed): return tiled(K.verge_eave_r, seed, "Lower end of the right overhang of a clay-tiled roof. Place as RoofVerge_RightEave.")
def ridge_joint(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); e = .0008
    for a, c, z0, z1 in ((e, .86, -.235, -.040), (1.14, G2 - e, -.235, -.040), (.86, 1.14, -.235, -.1385), (.86, 1.14, -.1365, -.0405)): T(b, a, c, z0, z1, -.048 + (.0008 if .8 < a < 1. else 0), .048 - (.0008 if .8 < a < 1. else 0), TIMBER, s("rb", a, z0), "u", r=.004 if .8 < a < 1. else .007, checks=1)           # ridge beam with a halved joint
    for x in (.90, 1.10): [peg(b, (x, sg * .0475, -.1375), (0, sg, 0), s("pg", x, sg), .014) for sg in (-1, 1)]
    [[T(b, x - .020, x + .020, *q, IRON, s("cl", x, i), "u", r=.002, checks=0) for i, q in enumerate(((-.243, -.235, -.056, .056), (-.243, -.033, .0478, .0555), (-.243, -.033, -.0555, -.0478)))] for x in (.80, 1.20)]                                                # iron straps left and right of the joint
    for f, sg in ((RF, 1), (RB, -1)):                      # filling between the ends of the two decks, and one cap board on each slope
        g = (np.zeros(3), f[1]); u0, u1 = (e, G2 - e) if sg > 0 else (-G2 + e, -e); prism(b, ccw([(-.002, .0), (-.105, .0), (-.105, .1165), (-.002 + .087, .1165)]), (g[1] @ np.array([u1, 0, 0]), np.stack([g[1][:, 1], g[1][:, 2], g[1][:, 0]], 1)), u1 - u0, GRIT, s("fl", sg), grime=.8)
    ridge(ctx, (e, 0, ZR), (G2 - e, 0, ZR), "clay", .75)
    for f, sg in ((RF, 1), (RB, -1)): beam(b, (e, sg * -.098, ZR - .026), (G2 - e, sg * -.098, ZR - .026), .050, .080, GRIT, s("mo", sg), up=f[1][:, 2], r=.012, amp=.003, step=(.12, .02, .03), grime=.7)          # mortar bed between the ridge tiles and the waves of the uppermost course
    ctx.hulls.append([(x, y, z) for x in (0, G2) for y, z in ((-.24, .0), (.24, .0), (.24, .10), (-.24, .10), (0, .33))]); return done(ctx, module=(G2, 0, 0), tiles=("x",), pivot="ridge line where the undersides of both roof planes meet", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (2, 0, 0), (1, 0, 0)), ("roof_front", (1, 0, 0), (0, -.8, -.6)), ("roof_back", (1, 0, 0), (0, .8, -.6))], view=dict(az=-55, ground_z=-1.2, fill=.76), close=dict(at=(1.0, 0, .05), az=-40, pitch=6, dist=1.3), notes="Ridge of a clay-tiled roof: ridge beam with a pegged halved joint under the rafters, mortar between the decks, half-round ridge tiles bedded in mortar. Same place as RidgeJoint_2m: 1.50 m above the wall head for a house 4 m deep.")
def ridge_end(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); u0 = -.25
    for f, sg in ((RF, 1), (RB, -1)):
        u = (u0 - .016, -.0008) if sg > 0 else (.0008, -u0 + .016); u = (u0 - .0145, u0 + .0275) if sg > 0 else (-u0 - .0275, -u0 + .0145); T(b, *u, -.300, .0900 if sg > 0 else .066, .036, .1895, TIMBER, s("bb", sg), "v", f, r=.006, wear=.005, checks=0)
    prism(b, ccw([(0, .06), (.10, .10), (.10, .155), (0, .234), (-.10, .155), (-.10, .10)]), (np.array([-.001, 0, 0]), np.stack([(0, 1., 0), (0, 0, 1.), (1., 0, 0)], 1)), .22, TIMBER, 5, grime=.8)
    ridge(ctx, (u0 - .02, 0, ZR), (-.0008, 0, ZR), "clay", .75)
    x = u0 - .034; T(b, -.052, .052, -.30, .50, .0, .050, TIMBER, s("fi"), "v", (np.array([x + .018, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), r=.010, wear=.006, checks=1); lathe(b, [(0, 0), (.030, .0), (.034, .010), (.024, .026), (.030, .044), (.046, .070), (.050, .094), (.040, .122), (.018, .142), (0, .148)], (x - .007, 0, .498), (0, 0, 1), 14, TIMBER, s("kn")); [peg(b, (x - .0315, y, z), (-1, 0, 0), s("pg", y, z), .013) for y, z in ((0, .34), (-.022, .06), (.022, .06))]
    ctx.hbox(u0 - .08, 0, -.12, .12, -.28, .5); return done(ctx, module=None, pivot="ridge line at the gable wall", connections=[("ridge", (0, 0, 0), (1, 0, 0))], view=dict(az=-140, ground_z=-1.2, fill=.70), close=dict(at=(-.25, 0, .2), az=-145, pitch=6, dist=1.3), notes="Left end of a clay-tiled ridge over the gable overhang: ridge tile, crossing barge boards and a post with a turned knob. Turn it by 180 degrees for the right end.")
GR = .065
def gprof(r=GR, t=.0045, bead=True):
    a = np.linspace(math.pi, 2 * math.pi, 9); out = [(r * math.cos(q), r * math.sin(q)) for q in a]; inn = [((r - t) * math.cos(q), (r - t) * math.sin(q)) for q in a][::-1]
    if bead: out = out[:-1] + [(r, -.006), (r + .012, -.004), (r + .015, .006), (r + .007, .015), (r - .004, .010)]; inn = inn[1:]
    return np.array(out + inn)
def gbracket(b, p, d, seed, w=.024):
    """Forged bracket under the gutter with a tail nailed to the fascia behind it. d = running direction, outside on its right."""
    p, d = np.asarray(p, float), unit(d); rt = np.array([d[1], -d[0], 0.]); a = np.linspace(math.pi, 2 * math.pi + .25, 9); q = GR + .0045; pts = np.array([p + rt * q * math.cos(t) + (0, 0, q * math.sin(t)) for t in a]); sweep(b, pts, w, .005, d, IRON, seed, .7); back = p - rt * q; sweep(b, [back + (0, 0, -.105), back + (0, 0, -.02), back + (0, 0, .018)], w, .005, d, IRON, seed + 1, .7); [nail(b, back + (0, 0, z) + rt * .002, rt, .006, seed + k) for k, z in enumerate((-.085, -.060))]
def gcollar(b, p0, p1, seed): extr(b, [p0, p1], gprof(GR + .005, .006), COPPER_DARK, seed, .75, shade=.2)
def veranda(seed):
    """Deep eave over a door or a terrace, clay-tiled: the timber, brackets and gutter are those of ORRA-1231_EaveExtension_Veranda_4m."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); vE = -6 * EX; RA = [q + k for k in (0, 2) for q in RAF]; tails = [x + .084 for x in RA]; roof_deck(b, RF, .0008, 3.9992, vE + .024, .000, s("d"), tails, rv=(vE + .022, .36)); claytiles(b, RF, 0, 4., vE, 0, s("sh"))
    fE = (RF[0] + RF[1][:, 1] * vE, np.stack([RF[1][:, 0], RF[1][:, 2], -RF[1][:, 1]], 1)); T(b, .0008, 3.9992, -.014, .1420, -.024, .0, TIMBER, s("fa"), "u", fE, r=.005, wear=.004, checks=2, fix=tails); T(b, .0008, 3.9992, -.72, -.62, -.090, .0010, TIMBER, s("pu"), "u", RF, r=.008, checks=2)                                                      # eave board; purlin carried by the brackets
    zp = -.66 * SN - .085 * CS; yp = -(.67 * CS) + .045 * SN
    for x in (.334, 2.0, 3.666):                           # wall post, arm and a big curved strut
        T(b, x - .055, x + .055, -1.42, -.105, .0, .070, TIMBER, s("wp", x), "v", r=.009, wear=.005, fix=(-1.28, -.30)); [bolt(b, W(x, z, .0695), (0, -1, 0), .013, s("b", x, z)) for z in (-1.30, -.24)]
        T(b, x - .045, x + .045, -.575, -.475, .055, .62, TIMBER, s("am", x), "w", r=.008); lathe(b, [(0, -.018), (.030, -.012), (.036, .0), (.030, .012), (0, .018)], (x, -.625, -.525), (0, -1, 0), 10, TIMBER, s("ak", x)); sweep(b, curve((x, -.060, -1.24), (x, -.14, -.72), (x, -.545, -.560), 11), .075, .085, (1, 0, 0), TIMBER, s("st", x), .5, bevel=.12); T(b, x - .038, x + .038, -.478, zp - .002, .50, .575, TIMBER, s("kp", x), "v", r=.007)
    yg, zg = -1.128, -.700; xs = np.linspace(0, 4, 13); r = np.random.default_rng(seed); extr(b, np.c_[xs, 0 * xs + yg, zg + np.r_[0, r.normal(0, .0012, 11), 0]], gprof(), COPPER_DARK, s("gu"), .4, .08)                                                        # copper gutter
    for a in (.0, 1.31, 2.62, 3.955): gcollar(b, (a, yg, zg), (a + .045, yg, zg), s("gc", a))
    for x in tails: q = GR + .0045; a = np.linspace(math.pi, 2 * math.pi + .25, 9); sweep(b, [(x + .06, yg - q * math.cos(t) * -1 * -1, zg + q * math.sin(t)) for t in a], .024, .005, (1, 0, 0), IRON, s("gb", x), .7); sweep(b, [(x + .06, yg + q, zg), (x + .06, yg + q + .012, zg + .012), (x + .06, -1.050, zg + .012)], .024, .005, (1, 0, 0), IRON, s("gt", x), .7)
    ctx.hull(RF, 0, 4., vE, 0, 0, .17); [ctx.hbox(x - .055, x + .055, -.60, 0, -1.0, -.45) for x in (.334, 2.0, 3.666)]
    return done(ctx, module=(4., 0, 0), pivot="outer edge of the wall head, left end", connections=[("roof", (2, 0, 0), (0, .8, .6)), ("side_start", (0, -.5, -.375), (-1, 0, 0)), ("side_end", (4, -.5, -.375), (1, 0, 0)), ("gutter_start", (0, yg, zg), (-1, 0, 0)), ("gutter_end", (4, yg, zg), (1, 0, 0))], view=dict(az=-60, ground_z=-2., fill=.76), close=dict(at=(.9, -.6, -.5), az=-50, pitch=-6, dist=2.2), notes="Clay-tiled deep eave for a shop front or a veranda: carries the roof 1.00 m out over 4.00 m of wall on three arms with big curved struts, copper gutter along the edge. Brackets reach 1.42 m down the wall; free height below the arms 2.4 m on a 3 m storey. The gutter has the section of the rainwater set in Batch_020, so its outlets and end caps fit.")
