"""Inner walls and their door, stair well for a walkable stair, end rails with an opening (companions of ORRA-0221, 0225, 0228, 0234 and 1234)."""
from kc_base import *
from kit_build_a import brace, peg
from kit_build_b import lattice_rail, BD
from kit_galleries import floor_boards
IH, IB = 2.953, 2.775                                      # top and lower edge of the plate: it ends below the boards of the floor above and hides their edge beams
IT, IP = .076, .052                                        # half thickness of timber and plaster
DX0, DX1, DH_ = .66, 1.58, 2.10                            # opening of the inner door
def ibox(b, x0, x1, z0, z1, h, seed, grain="u", **k): T(b, x0, x1, z0, z1, -h, h, TIMBER, seed, grain, **{**dict(r=.008, wear=.005, checks=2, step=.35, grime=.5), **k})
def pegs2(b, x, z, h, seed): [peg(b, (x, sg * (h - .0006), z), (0, sg, 0), key_seed(seed, sg), .011) for sg in (-1, 1)]
def inner_frame(b, x0, x1, seed, door=False):
    """Oak frame with plaster between the timbers, alike on both sides. The end at x0 stands against an outer wall (or is a half post, when x0 = 0), the end at x1 is a half post for the next panel."""
    s = lambda *k: key_seed(seed, *k); wl = x0 > .01; a = x0 + (-.0025 if x0 < .2 else -.008) if wl else .0001; pa, pb = (a, x0 + .098) if wl else (a, .070), (1.930, 1.9999); fill = lambda p, q, u, v: prism(b, ccw([(p, u), (q, u), (q, v), (p, v)]), mv(FR, w=IP), 2 * IP, PLASTER, s("pl", p, u), grime=.40)
    for i, (p, q) in enumerate([(a, DX0 - .098), (DX1 + .098, 1.9994)] if door else [(a, 1.9994)]): ibox(b, p, q, -.007, .118, IT + .003, s("si", i), moss=.03)
    ibox(b, a, 1.9994, IB, IH, .1100, s("pt")); [ibox(b, *p, .116, IB + .002, IT, s("ep", i), "v") for i, p in enumerate((pa, pb))]; [pegs2(b, sum(p) / 2, z, IT if z > 1 else IT + .003, s("pg", i, z)) for i, p in enumerate((pa, pb)) for z in (.060, IB - .07)]
    if door:
        dp = ((DX0 - .100, DX0), (DX1, DX1 + .100)); [ibox(b, *p, .0, IB + .002, IT + .002, s("dp", i), "v") for i, p in enumerate(dp)]; ibox(b, DX0 - .002, DX1 + .002, DH_, DH_ + .125, IT - .001, s("li")); [pegs2(b, x, DH_ + .062, IT + .002, s("lp", x)) for x in (DX0 - .045, DX1 + .045)]; m = (DX0 + DX1) / 2; ibox(b, m - .045, m + .045, DH_ + .123, IB + .002, IT - .002, s("cr"), "v")
        for p, q in ((pa[1], dp[0][0]), (dp[1][1], pb[0])): ibox(b, p - .002, q + .002, 1.44, 1.545, IT - .004, s("gi", p), checks=1); fill(p - .01, q + .01, .10, 1.45); fill(p - .01, q + .01, 1.53, IB + .01)
        for p, q in ((DX0 - .01, m - .035), (m + .035, DX1 + .01)): fill(p, q, DH_ + .11, IB + .01)
        T(b, DX0 - .001, DX1 + .001, -.003, .011, -IT + .002, IT - .002, TIMBER, s("th"), r=.005, wear=.005, checks=1)                       # worn threshold board
        for p, q in ((DX0 - .001, DX0 + .014), (DX1 - .014, DX1 + .001)): T(b, p, q, .010, DH_ + .001, -.020, .029, TIMBER, s("st", p), "v", r=.003, checks=0)      # stops behind the leaf
        T(b, DX0 + .013, DX1 - .013, DH_ - .014, DH_ + .001, -.020, .0285, TIMBER, s("stt"), r=.003, checks=0)
    else:
        m = (pa[1] + pb[0]) / 2; ibox(b, m - .055, m + .055, .116, IB + .002, IT - .001, s("mp"), "v"); [pegs2(b, m, z, IT - .001 if z > 1 else IT + .003, s("mg", z)) for z in (.055, IB - .06)]
        for i, (p, q) in enumerate(((pa[1], m - .055), (m + .055, pb[0]))):
            ibox(b, p - .002, q + .002, 1.44, 1.545, IT - .004, s("gi", i), checks=1); fill(p - .01, q + .01, .10, 1.45); fill(p - .01, q + .01, 1.53, IB + .01); k = 1 if i == 0 else -1; e = p if i == 0 else q; w = (q - p) * .86; brace(b, FR, (e + k * .01, 2.10), (e + k * w, IB + .02), -.045 * k, 0., s("br", i), 2 * IT - .012, .095, 10)
IPIV = "grid point at the wall that it starts from, middle of the wall's thickness, floor level"
def inner_links(x0): return [("side_start", (x0, 0, 0), (-1, 0, 0)), ("side_end", (G2, 0, 0), (1, 0, 0)), ("foot", (0, 0, 0), (0, 0, -1)), ("head", (0, 0, 3.), (0, 0, 1))]
INOTE = "Its middle line lies on the grid; the plate on top takes in the edge beams of the floors above on both sides."
def _inner(seed, x0, notes):
    ctx = Ctx(seed); inner_frame(ctx.b, x0, G2, seed); ctx.hbox(x0, G2, -.08, .08, 0, IB); ctx.hbox(x0, G2, -.11, .11, IB, IH); return done(ctx, module=(G2, 0, 3.), pivot=IPIV if x0 else "grid point, middle of the wall's thickness, floor level", connections=inner_links(x0), view=dict(az=-60), close=dict(at=(1.2, 0, 1.9), az=-58, pitch=4, dist=1.9), notes=notes + " " + INOTE)
def inner_200(seed): return _inner(seed, 0., "Inner wall over a whole grid length, 0.16 m thick, oak frame with plaster, finished on both sides: middle part of a cross wall in a house 6 m deep or more, or a wall along the house.")
def inner_184(seed): return _inner(seed, .16, "Inner wall from a TIMBER outer wall (0.16 m thick) to the next grid line, 1.84 m long. Two of them, one mirrored (scale X = -1), close a house 4 m deep.")
def inner_170(seed): return _inner(seed, .30, "Inner wall from a STONE outer wall (0.30 m thick) to the next grid line, 1.70 m long. For the other end mirror it (scale X = -1).")
def _inner_door(seed, x0, notes):
    ctx = Ctx(seed); inner_frame(ctx.b, x0, G2, seed, door=True); ctx.hbox(x0, DX0, -.08, .08, 0, IB); ctx.hbox(DX1, G2, -.08, .08, 0, IB); ctx.hbox(DX0, DX1, -.08, .08, DH_, IB); ctx.hbox(x0, G2, -.11, .11, IB, IH)
    return done(ctx, module=(G2, 0, 3.), pivot=IPIV, connections=inner_links(x0) + [("door", ((DX0 + DX1) / 2, 0, 0), (0, -1, 0)), ("hinge", (DX0 + .004, -.084, .008), (0, 0, 1))], view=dict(az=-60), close=dict(at=(1.1, 0, 1.6), az=-58, pitch=4, dist=2.4), notes=notes + " Clear opening 0.89 x 2.09 m between the stops. InnerDoorLeaf hangs on the point hinge and opens towards -Y. " + INOTE)
def inner_door_184(seed): return _inner_door(seed, .16, "The same wall with a doorway, for TIMBER outer walls.")
def inner_door_170(seed): return _inner_door(seed, .30, "The same wall with a doorway, for STONE outer walls.")
def inner_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); f = (np.array([0, .006, 0.]), FR[1]); a, c, z0, H, t = .004, .908, .006, 2.076, .040; st, rl = .098, (.006, .206, .92, 1.04, 1.976, 2.076); K = dict(r=.004, wear=.003, checks=0)
    for i, (p, q) in enumerate(((a, a + st), (c - st, c))): T(b, p, q, z0, H, -t, 0, P_SAGE, s("st", i), "v", f, **K)
    for i in (0, 2, 4): T(b, a + st - .001, c - st + .001, rl[i], rl[i + 1], -t + .0015, -.0015, P_SAGE, s("r", i), "u", f, **K)
    m = (a + c) / 2
    for i, (v0, v1) in enumerate(((rl[1], rl[2]), (rl[3], rl[4]))):
        T(b, m - .042, m + .042, v0 - .001, v1 + .001, -t + .0025, -.0025, P_SAGE, s("m", i), "v", f, **K)
        for j, (u0, u1) in enumerate(((a + st, m - .042), (m + .042, c - st))):
            for sg, g in ((1, f), (-1, (f[0] - f[1][:, 2] * t, f[1] @ np.diag([-1., 1, -1])))): uu = sorted((sg * (u0 - .004), sg * (u1 + .004))); panel(b, g, *uu, v0 - .004, v1 + .004, -.014, P_SAGE, s("p", i, j, sg), bev=.045, rise=.008, depth=.005); mould(b, g, uu[0] + .004, uu[1] - .004, v0, v1, -.009, P_SAGE, s("n", i, j, sg), .011)
    knuckles(b, (.24, 1.02, 1.80), s("k"), h=.085, r=.0085, sg=0); [T(b, .0015, .0045, z + .002, z + .083, -.030, .004, IRON, s("fl", z), "v", f, r=.0005, checks=0) for z in (.24, 1.02, 1.80)]
    for sg, g in ((1, f), (-1, (f[0] - f[1][:, 2] * t, f[1] @ np.diag([-1., 1, -1])))): u = sg * (c - .050); T(b, u - .021, u + .021, .885, 1.075, -.001, .0035, IRON, s("pl", sg), "v", g, r=.002, checks=0); knob(b, g, u, 1.02, .003, s("kn", sg), IRON, .025); lathe(b, [(0, 0), (.0075, 0), (.0075, .0025), (0, .003)], P3(g, u, .935, .0032), g[1][:, 2], 10, IRON, 5)
    ctx.hbox(a, c, .006, .046, z0, H); return done(ctx, module=None, pivot="hinge line on the left, lower edge", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60), close=dict(at=(.62, 0, 1.05), az=-60, pitch=6, dist=1.4), notes="Framed door with four raised panels on each side, 0.90 x 2.07 m, painted, with iron knobs. Place it on the point hinge of an InnerDoorWall; it turns from 0 to 165 degrees (Blender: yaw 0 to -165 degrees, Unreal: 0 to +165). Open by 90 degrees it leaves 0.86 m clear.")

# ---------------------------------------------------------------- stair well
OX, OY = (.405, 1.595), (.50, 4.0)
def well_long(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k)
    floor_boards(b, .003, 1.997, .003, .499, 0., s("f"), t=.034, nails=(.07, .70, 1.30, 1.93), moss=.05); bx(b, FL, .0006, 1.9994, .0006, .4995, -.046, -.036, TIMBER, 3, r=0, grime=1.)
    for x0, x1 in ((.003, OX[0] - .001), (OX[1] + .001, 1.997)): floor_boards(b, x0, x1, .501, 3.997, 0., s("g", x0), along="v", t=.034, nails=(.95, 1.95, 2.95, 3.93), moss=.05); bx(b, FL, x0 - .0024 if x0 < 1 else x0, x1 if x0 < 1 else x1 + .0024, .4995, 3.9994, -.046, -.036, TIMBER, 4, r=0, grime=1.)
    T(b, .026, 1.974, .042, .106, -.230, -.0345, TIMBER, s("r0"), "u", FL, r=.007, wear=.004, checks=2)
    for x in (.070, 1.930): T(b, x - .040, x + .040, .104, 3.894, -.228, -.044, TIMBER, s("rx", x), "v", FL, r=.007, checks=2)
    for x0, x1 in ((.026, .398), (1.602, 1.974)): T(b, x0, x1, 3.892, 3.958, -.226, -.0345, TIMBER, s("r1", x0), "u", FL, r=.007, checks=1)
    for x in (.355, 1.645): T(b, x - .045, x + .045, .408, 3.8935, -.250, -.0445, TIMBER, s("tr", x), "v", FL, r=.007, checks=2); [peg(b, (x + (.0445 if x < 1 else -.0445), y, -.15), (1 if x < 1 else -1, 0, 0), s("tp", x, y)) for y in (.52, 3.80)]                                               # trimmers along the opening
    T(b, .108, 1.892, .410, .498, -.248, -.0442, TIMBER, s("hd"), "u", FL, r=.007, checks=1)
    for y in (1.35, 2.25, 3.15): [T(b, x0, x1, y - .035, y + .035, -.200, -.0438, TIMBER, s("j", x0, y), "u", FL, r=.006) for x0, x1 in ((.108, .312), (1.688, 1.892))]
    for x in (.70, 1.30): T(b, x - .035, x + .035, .104, .412, -.200, -.0438, TIMBER, s("jy", x), "v", FL, r=.006)
    for u0, u1, v0, v1, g in ((OX[0] - .068, OX[1] + .068, OY[0] - .068, OY[0] - .001, "u"), (OX[0] - .068, OX[0] - .001, OY[0], OY[1] - .0008, "v"), (OX[1] + .001, OX[1] + .068, OY[0], OY[1] - .0008, "v")): T(b, u0, u1, v0, v1, -.040, .008, TIMBER, s("ns", u0, v0), g, FL, r=.007, wear=.005, checks=1)      # worn nosing round the opening
    ctx.hbox(0, G2, 0, OY[0], -.25, 0); ctx.hbox(0, OX[0], OY[0], OY[1], -.25, 0); ctx.hbox(OX[1], G2, OY[0], OY[1], -.25, 0)
    return done(ctx, module=(G2, 4., 3.), pivot="corner of the panel, walking surface", connections=[("edge_x0", (0, 2, 0), (-1, 0, 0)), ("edge_x1", (2, 2, 0), (1, 0, 0)), ("edge_y0", (1, 0, 0), (0, -1, 0)), ("edge_y1", (1, 4, 0), (0, 1, 0)), ("stair_top", (1., 4., 0), (0, -1, 0)), ("guard", (0, 0, 0), (0, 0, 1))], view=dict(az=-58, ground_z=-.9), close=dict(at=(.5, .7, 0), az=-50, pitch=34, dist=2.4), notes="Floor of 2 x 4 m with an opening of 1.19 x 3.50 m for a stair that one can walk up: two StairModule_2m in line below it, the first with its foot at (0.50, 0, -3.00), the second at (0.50, 2.00, -1.50), both with StairModule_Rail on both sides (right side: mirrored, at x = 1.50). The stair arrives on the edge y = 4.00, so an ordinary floor panel must follow there. Takes the place of two FloorPanel_2m.")
def well_long_guard(seed):
    """Rail round three sides of the long opening."""
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); (x0, x1), (y0, y1) = OX, OY; q = .045; ys = (y1 - .055, 2.78, 1.62, y0 - q); L_ = [(x0 - q, y) for y in ys]; R_ = [(x1 + q, y) for y in ys[::-1]]; Pt = L_ + [(1.0, y0 - q)] + R_
    for i, (x, y) in enumerate(Pt): T(b, x - .035, x + .035, .007, 1.06, -y - .035, -y + .035, TIMBER, s("po", i), "v", r=.007, wear=.005, checks=1); boss(b, [(0, .052), (.024, .046), (.036, .028), (.030, .010), (.022, 0), (.022, -.004)], (x, y, 1.06), (0, 0, 1), 14, TIMBER, s("kn", i))
    for i, (p, c) in enumerate(zip(Pt[:-1], Pt[1:])):
        p, c = np.array(p), np.array(c); d = (c - p) / np.linalg.norm(c - p); a, e = p + d * .034, c - d * .034; W_ = lambda z: ((*a, z), (*e, z))
        for z, w, h in ((1.0, .060, .045), (.62, .026, .070), (.20, .026, .070)): ts(b, *W_(z), w, h, TIMBER, s("r", i, z), checks=int(z > .9), r=.008, wear=.004)
        n = max(2, int(round(np.linalg.norm(e - a) / .24))); [ts(b, (*(a + (e - a) * (k + .5) / n), .225), (*(a + (e - a) * (k + .5) / n), .595), .022, .050, TIMBER, s("b", i, k), up=(*d, 0), checks=0, r=.004) for k in range(n)]
    ctx.hbox(x0 - q - .04, x0 - q + .04, y0 - .08, y1 - .02, 0, 1.06); ctx.hbox(x1 + q - .04, x1 + q + .04, y0 - .08, y1 - .02, 0, 1.06); ctx.hbox(x0 - .08, x1 + .08, y0 - q - .04, y0 - q + .04, 0, 1.06)
    return done(ctx, module=None, pivot="same corner as FloorPanel_StairWell_Long", connections=[("open_side", (1., 4., 0), (0, 1, 0)), ("floor", (0, 0, 0), (0, 0, -1))], view=dict(az=-58, ground_z=0.), close=dict(at=(.6, .5, .8), az=-60, pitch=12, dist=1.9), notes="Guard rail round three sides of the long opening, 1.05 m high, open where the stair arrives. Place it at the origin of the floor.")

# ---------------------------------------------------------------- end rails with a way through
OW = 1.0                                                   # width of the way through, next to the wall
def end_open(seed):
    ctx = Ctx(seed); b = ctx.b; f = (np.array([.041, 0, 0]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)); u = OW + .040; T(b, u - .036, u + .036, .002, 1.12, -.036, .036, TIMBER, key_seed(seed, "p"), "v", f, r=.008, wear=.005); boss(b, [(0, .030), (.018, .027), (.034, .014), (.038, .0), (.038, -.004)], P3(f, u, 1.12, 0), (0, 0, 1), 10, TIMBER, key_seed(seed, "kn")); lattice_rail(b, f, u + .030, BD - .115, key_seed(seed, "r"), posts=(u, BD - .075), h=1.048)
    ctx.hbox(0, .085, -BD + .1, -OW, 0, 1.06); return done(ctx, module=None, pivot="wall face at the grid point, walking surface", connections=[("opening", (0, -OW / 2, 0), (-1, 0, 0)), ("corner", (.041, -BD + .075, 0), (0, -1, 0))], view=dict(az=-150, ground_z=-.2), close=dict(at=(.04, -1.2, .6), az=-150, pitch=10, dist=1.5), notes="End railing of a balcony 1.50 m deep with a way through of 1.00 m next to the wall: for a StairModule_2m that arrives at the side, a bridge or the next house. Stands at the left end; for the right end mirror it (scale X = -1) at the last grid point.")
def gallery_end_open(seed):
    ctx = Ctx(seed); b = ctx.b; GD = 2.0; f = (np.array([.022, -.004, 0.]), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)); u = OW + .022; iron_rail(b, f, u + .020, GD - .055, key_seed(seed, "r"), h=1.05, z=.012); I(b, u - .022, u + .022, .010, 1.12, -.022, .022, 4, "v", f, r=.004); I(b, u - .055, u + .055, .003, .016, -.0205, .055, 6, "u", f, r=.002); [bolt(b, P3(f, u + q, .0155, .040), (0, 0, 1), .008, 7, GIRON) for q in (-.036, .036)]
    lathe(b, [(0, 0), (.024, 0), (.020, .010), (.036, .038), (.030, .062), (0, .078)], P3(f, u, 1.118, 0), (0, 0, 1), 14, GIRON, 5); ctx.hbox(0, .045, -GD, -OW, 0, 1.08)
    return done(ctx, module=None, pivot="wall face at the end of the gallery, walking surface", connections=[("opening", (0, -OW / 2, 0), (-1, 0, 0))], view=dict(az=-40, ground_z=0.), close=dict(at=(.02, -1.3, .6), az=-30, pitch=8, dist=1.9), notes="End rail of the iron gallery (2.00 m deep) with a way through of 1.00 m next to the wall. Stands inside the grid line at the left end; mirror it (scale X = -1) for the right end.")
