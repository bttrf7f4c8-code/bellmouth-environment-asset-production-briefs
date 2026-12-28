"""Wall panels, corners, arcade bay, stair arch and market hall for sloping streets: stepped bases, cellar openings, retaining walls with their own connection points."""
from wall_sites import *

F0 = (np.zeros(3), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]]))
SH = lambda a, z=0.: (FR[0] + FR[1] @ np.array([a, z, 0.]), FR[1])          # street face moved along the run
def deep_base(ctx, L, lo, door=None, t=T_, top=.30, moss=.25, lintel=.30, uc=()):
    """Dressed masonry from the floor down to z = lo with an opening to a cellar. door = opening dict below the floor. uc = extra gaps at the floor (street doors)."""
    b = ctx.b; H_ = [(door["x0"], door["x1"], door["z0"], door["z1"])] if door else []; plinth(ctx, FR, L, top, lo, [(h[0] - .02, h[1] + .02) for h in H_] + list(uc), ends=(0, 0), moss=moss); r = np.random.default_rng(ctx.sd("db"))
    for x0, x1, z0, z1 in H_:
        for a, c, z, zz, p in ((x0 - .26, x1 + .26, z1 + .004, z1 + lintel, .062), (x0 - .018, x1 + .018, z0 - .15, z0, .10)): bx(b, FR, a, c, z, zz, -.14, p, LIME, ctx.sd("dl"), moss=.2, **HW)
        for a, c, z, zz in ((x0 - .02, x1 + .02, z1 + lintel, top), (x0 - .02, x1 + .02, lo, z0 - .15)):
            n = max(1, int(round((zz - z) / .33))); [bx(b, FR, a + .004, c - .004, z + (zz - z) * k / n + .003, z + (zz - z) * (k + 1) / n - .003, -.14, .040, LIME, ctx.sd("du"), moss=moss, **HW) for k in range(n)] if zz - z > .03 else None
        n = max(2, int(round((z1 - z0) / .31))); e = np.linspace(z0, z1, n + 1); [bx(b, FR, *sorted((x + g * -.012, x + g * (.27 if (k + s) % 2 else .17))), e[k] + .003, e[k + 1] - .003, -.16, .066, LIME, ctx.sd("dj"), moss=.12, **HW) for s, (x, g) in enumerate(((x0, -1), (x1, 1))) for k in range(n)]
    for a, c in uc: n = max(1, int(round((-.10 - lo) / .33))); [bx(b, FR, a + .003, c - .003, lo + (-.10 - lo) * k / n + .003, lo + (-.10 - lo) * (k + 1) / n - .003, -.14, .03, LIME, ctx.sd("us"), moss=moss, **HW) for k in range(n)]
    core_boxes(ctx, L, lo, -.004, H_, -t + .006, -.10, RUBBLE); surf(ctx, BACK(L, t), 0, L, lo, 0, mir(L, H_), RUBBLE, 0., .5, weather(L, 81, lo, .3, .2, .3)); wall_hulls(ctx, FR, 0, L, lo, 0, t, H_)
def cellar_light(ctx, u, v, w=.70, h=.34, q=.05, fr=FR):
    """Barred opening to a cellar, set on the face of the base."""
    b = ctx.b; bx(b, fr, u - .01, u + w + .01, v - .01, v + h + .01, q - .06, q + .012, GRIT, 5, r=0, grime=1.); [bx(b, fr, a, c, d, e, q - .06, q + .042, LIME, ctx.sd("cl"), gr, moss=.12, **HW) for a, c, d, e, gr in ((u - .15, u, v, v + h, "v"), (u + w, u + w + .15, v, v + h, "v"), (u - .17, u + w + .17, v + h, v + h + .15, "u"), (u - .17, u + w + .17, v - .13, v, "u"))]
    [bx(b, fr, x - .010, x + .010, v, v + h, q, q + .030, IRON, ctx.sd("cb"), "v", r=.003, grime=.8) for x in np.linspace(u, u + w, 6)[1:-1]]; bx(b, fr, u, u + w, v + h / 2 - .012, v + h / 2 + .012, q + .002, q + .034, IRON, ctx.sd("cb"), r=.003, grime=.8)
def stoop(ctx, s, u0, u1, dep, gz, side="-", rails=("front", "end"), fr=FR, style="cross"):
    """Landing at floor level before a door with steps at the uphill end."""
    s("dock", u0=u0, u1=u1, dep=dep); P = s.P; ue = u0 if side == "-" else u1; g = gz(*P(ue, 0, dep / 2)[:2]); n = max(1, int(round(-g / .17))); rise = -g / n; O, R = fr
    if n > 1: run = (n - 1) * .30; stair(ctx, (P(u0 - run, g, dep), R) if side == "-" else (P(u1 + run, g, 0.), R @ np.diag([-1, 1, -1.])), dep, n - 1, rise, .30, "stone", True, rail=["out"] if side == "-" else ["in"])
    if "front" in rails: railing(ctx, P(u0 + .05, 0, dep - .07), P(u1 - .05, 0, dep - .07), 1.0, style)
    if "end" in rails: x = (u1 if side == "-" else u0) + (-.05 if side == "-" else .05); railing(ctx, P(x, 0, .04), P(x, 0, dep - .07), 1.0, style, posts=False)
def ret(ctx, s, name, p0, p1, z, out, lo, **k):
    """Retaining wall; out = (end point, direction) of the connection that is reported."""
    s("ret_wall", p0=p0, p1=p1, z=z, lo=lo, name=name, **k); s.info["conn"][-1] = (name, tuple(map(float, out[0])), tuple(map(float, out[1])))

def limestone_hill(seed):
    ctx = Ctx(seed); b, L, H = ctx.b, 4., 3.; gz = ground_line((-3, .70), (0, -.15), (4, -1.50)); s = site(ctx, L, gz); d = dict(type="door", x0=.62, x1=1.72, z0=0., z1=2.20, id="door"); w = dict(type="window", x0=2.62, x1=3.38, z0=.95, z1=2.15, leaves=2, cols=1, rows=3); lo = -1.95
    core_boxes(ctx, L, 0, H, [(d["x0"], d["x1"], -.01, d["z1"]), (w["x0"], w["x1"], w["z0"], w["z1"])], -.285, -.022); rects = [(-9, 0, -9, 9), (L, 9, -9, 9), (-1, 5, -1, .338)] + dress(ctx, d, False) + dress(ctx, w); rubble_face(ctx, L, H, rects, seed); leafed(ctx, d, T_, P_GREEN); leafed(ctx, w, T_, P_GREEN); shutters(ctx, FR, w, "louver", P_GREEN, .045)
    footing(ctx, L, lo, [(d["x0"] - .01, d["x1"] + .01)]); surf(ctx, BACK(L, T_), 0, L, 0, H, mir(L, [(d["x0"], d["x1"], -.01, d["z1"]), (w["x0"], w["x1"], w["z0"], w["z1"])]), RUBBLE, 0., .5, weather(L, seed % 991))
    stoop(ctx, s, .28, 2.06, 1.15, gz); s("step_base", skip=[[-1, 2.30]], n=2, h=.30, ends=(False, False)); cellar_light(ctx, 2.65, -.52)
    ret(ctx, s, "retaining_wall", (-2.2, .06), (.0, .06), (1.45, 1.10), ((-2.2, .06, 1.45), (-1, 0, 0)), -.55, n=3, t=.40, ends=(True, False))
    return fin(ctx, L, lo, s, doors=[d], tiles=False, notes="End panel for a falling street: the paving drops from z = -0.15 at the start to -1.50 at the end of the run. Landing at floor level with a rail, offset footing courses that follow the ground, barred cellar light. A garden wall 2.2 m long runs on uphill in the same line and holds the higher ground; its free end is a connection point. The door stands open and can be walked through.", view=dict(az=-58, ground_z=-1.0))
def plaster_hill(seed):
    ctx = Ctx(seed); b, L, H = ctx.b, 4., 3.; gz = lambda x, y=0.: -.15 if x < .5 else -2.20; s = site(ctx, L, gz); lo = -2.65; cd = dict(type="double_door", x0=1.55, x1=3.05, z0=-2.20, z1=-.36, id="cellar"); ws = [win_(1.05, 1.80, .95, 2.20, leaves=2, cols=1, rows=3), win_(2.70, 3.45, .95, 2.20, leaves=2, cols=1, rows=3)]
    wall(ctx, FR, L, 0, H, "plaster", ws, T_, 0, 0, PLASTER, W_OCHRE, -2.2, 99., None, step=.2, hulls=False); core_boxes(ctx, L, 0, H, [(o["x0"], o["x1"], o["z0"], o["z1"]) for o in ws], -.285, -.03)
    for o in ws: surround(ctx, FR, o, "stone"); window(ctx, FR, o, P_CREAM, .15); shutters(ctx, FR, o, "louver", P_BLUE, .045)
    deep_base(ctx, L, lo, cd); reveal(ctx, FR, cd, T_, LIME, floor=False); door(ctx, FR, cd, T_, P_BLUE)
    s("step_base", skip=[[-1, .55], [1.20, 3.42]], n=2, h=.32, ends=(False, False)); s("damp_course", v=.30, vents=False)
    ret(ctx, s, "retaining_wall", (.48, -2.4), (.48, .02), (.80, .80), ((.25, -2.4, .80), (0, -1, 0)), lo, n=1, t=.46, ends=(True, False))
    for x in (1.38,): tube(b, [(x + .03, -.05, .12), (x + .03, -.26, .06)], .045, CLAY, 12, ctx.sd("sp"), grime=.6)
    return fin(ctx, L, lo, s, what="plaster face", doors=[], caps=.08, notes="Plaster panel above a sunken yard: the street lies at z = -0.15 at the start, the yard before the cellar at z = -2.20. A retaining wall 2.4 m long stands square to the face, holds the street and serves as parapet (0.95 m above it); its free end is a connection point. The cellar doors stand open and lead under the floor.", view=dict(az=-35, ground_z=-2.2))
def frame_hill(seed):
    ctx = Ctx(seed); b, L, H, t = ctx.b, 4., 3., .20; gz = lambda x, y=0.: -.15 if x < 1.45 else float(np.interp(x, (1.45, 4), (.30, .95))); s = site(ctx, L, gz); d = dict(type="door", x0=.30, x1=1.36, z0=0., z1=2.20, id="door"); w = win_(1.86, 2.62, 1.40, 2.42, leaves=2, cols=1, rows=3); w2 = win_(3.10, 3.70, 1.62, 2.42, leaves=1, cols=2, rows=2); H_ = [(d["x0"], d["x1"], -.01, d["z1"])] + [(o["x0"], o["x1"], o["z0"], o["z1"]) for o in (w, w2)]; steps = [(1.52, 2.78, .72), (2.78, L, 1.17)]
    surf(ctx, FR, 0, L, 0, H, H_, PLASTER, .008, .20, weather(L, seed % 991, 0, .08, .06, .32, .5), -.036); frame_parts(ctx, L, H, t, seed, H_, [(0, .24, 0.)] + [(a + (.06 if i == 0 else 0), c, z) for i, (a, c, z) in enumerate(steps)], [(0, .24, 0.), (.24, .12, -.2), (1.45, .16, -.2), (2.78, .16, .72), (L, .24, 1.17), (1.80, .11, .72), (2.68, .11, .72), (3.05, .11, 1.17), (3.76, .11, 1.17)], [(.30, 1.36, 2.26), (1.86, 2.62, 1.34), (1.86, 2.62, 2.48), (3.10, 3.70, 1.56), (3.10, 3.70, 2.48)], [((1.56, 1.02), (1.74, 2.70), .03, .10)])
    reveal(ctx, FR, ins(d), t, TIMBER, floor=False); door(ctx, FR, d, t, P_GREEN); [(reveal(ctx, FR, ins(o), t, TIMBER), window(ctx, FR, o, P_CREAM, .07)) for o in (w, w2)]; hood(ctx, FR, w["x0"], w["x1"], w["z1"] + .22, .55)
    for a, c, z in steps: plinth(ctx, SH(a), c - a, z - .004, -.55, (), ends=(0, 0), moss=.25, h=.30); [bx(b, FR, p + .002, q - .002, z - .004, z + .012, -.17, .075, SLATE, ctx.sd("ds"), r=.004, grime=.4, wet=.15) for p, q in zip(np.linspace(a, c, 3)[:-1], np.linspace(a, c, 3)[1:])]
    lo = -.55; plinth(ctx, FR, .22, -.004, lo, (), ends=(0, 0)); [bx(b, FR, .223, 1.515, lo + .45 * k / 2 + .003, lo + .45 * (k + 1) / 2 - .003, -.14, .06, LIME, ctx.sd("us"), moss=.2, **HW) for k in range(2)]; slab(ctx, L, lo, -.004, -t + .006, -.10, RUBBLE); surf(ctx, BACK(L, t), 0, L, lo, 0, [], RUBBLE, 0., .5, weather(L, 81, lo, .3, .2, .3)); ctx.hull(FR, 0, L, lo, 0, -t, .045); [ctx.hull(FR, a, c, 0, z, -.10, .05) for a, c, z in steps]
    ret(ctx, s, "retaining_wall", (1.47, .02), (1.47, -1.9), (.78, .62), ((1.70, -1.9, .62), (0, -1, 0)), lo, n=2, t=.44, ends=(False, True))
    return fin(ctx, L, lo, s, t=t, what="face of the posts", doors=[d], caps=.06, notes="Timber-framed panel where the ground climbs along the wall: level with the street at the door, then on a stone base that steps up to z = 0.72 and 1.17, with the sill beams stepping along. The bank behind the 1.9 m long retaining wall lies at z = 0.30 to 0.95. The door stands open and can be walked through.", view=dict(az=-68, ground_z=-.15))
def foundation_hill(seed):
    ctx = Ctx(seed); b, L = ctx.b, 4.; zt = -.09; gz = ground_line((0, -.55), (1.2, -.95), (2.5, -2.05), (4, -2.25)); s = site(ctx, L, gz); d = dict(type="door", x0=2.62, x1=3.62, z0=-2.20, z1=-.42, arch=.22, id="cellar"); x0, x1, z0, z1 = d["x0"], d["x1"], d["z0"], d["z1"]; zs = z1 - .22; C, Rr, a0 = arc(3.12, zs, .50, .22); ro = Rr + .20; segs = [(0., 1.3334, -1.05), (1.3334, 2.2223, -1.80), (2.2223, 4., -2.65)]
    zb = -2.65; ch = .0800; n = int(round((zt - zb) / ch)); core_boxes(ctx, L, zb, zt, [(x0, x1, zb - .01, z1)] + [(a, c, zb - .01, q) for a, c, q in segs[:2]], -.325, -.016, GRIT); cut = [(-9, 0, -9, 9), (L, 9, -9, 9), (x0 - .001, x1 + .001, zb - .01, zs + .03)] + [(a - (1 if a == 0 else 0), c, zb - 1, q) for a, c, q in segs[:2]]; bricks(ctx, L, zb, zt, n, seed, cut, [(C, Rr, ro, a0, zs)]); brick_ring(ctx, C, Rr, ro, a0, seed, 2, .080)
    e = np.linspace(z0, zs - .02, 6); [bx(b, FR, *sorted((x, x + g * (.24 if k % 2 else .16))), e[k] + .003, e[k + 1] - .003, -.16, .030, LIME, ctx.sd("cj"), moss=.1, **HW) for x, g in ((x0, -1), (x1, 1)) for k in range(5)]; reveal(ctx, FR, d, .34, BRICK, lambda P: np.broadcast_to([.2, .1, .6, .4], (len(P), 4)), floor=False); door(ctx, FR, d, .34, P_GREEN, w=-.06); [bx(b, FR, x0, x1, q, qq, -.33, p, LIME, ctx.sd("sl"), moss=.25, **HW) for q, qq, p in ((zb, z0 - .15, .02), (z0 - .147, z0, .16))]
    for i, (a, c, q) in enumerate(segs):                                       # stepped footing under each length of brickwork
        gaps = [(x0 - .02, x1 + .02)] if i == 2 else []; plinth(ctx, SH(a), c - a, q + .30 if i < 2 else -1.98, q - .25, [(g0 - a, g1 - a) for g0, g1 in gaps], ends=(0, 0), proud=.17, moss=.4, h=.30); bx(b, FR, a + .003, c - .003, q - .24, q + .02, -.32, -.05, RUBBLE, 7, r=0, grime=.6) if i < 2 else None
    foundation_top(ctx, L, seed, zt, zb); xs = [0, segs[0][1], segs[1][1], L]; [surf(ctx, BACK(L, .33), L - c, L - a, q, zt, [(L - x1, L - x0, zb, z1)] if i == 2 else [], BRICK, 0., .5, weather(L, 79, zb, .4, .3, .3)) for i, (a, c, q) in enumerate(segs)]; [ctx.hull(FR, a, c, q - .2, 0, -.34, .02) for a, c, q in segs[:2]]; wall_hulls(ctx, FR, segs[2][0], L, zb, 0, .34, [(x0, x1, zb, z1)])
    cellar_light(ctx, .42, -.62, .60, .30, .0)
    ret(ctx, s, "wing_wall", (3.98, .30), (5.35, -1.07), (-.42, -1.05), ((5.35, -1.07, -1.05), (.7071, -.7071, 0)), zb - .1, n=4, t=.42, ends=(False, True)); ends(b, .04, x=((0, -1),))
    return res(ctx, module=(L, 0, 0), clear=ctx.clear, pivot=f"start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); footing reaches z = {zb - .25:.2f} at the deep end, body runs back to y = 0.34", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0)), *s.info["conn"]], notes="Brick foundation whose footing steps down with the hill in three lengths: ground at z = -0.55 at the start, -2.25 at the end. Cellar door at the deep end (stands open), dressed footing courses, a wing wall at 45 degrees that holds the bank beside the entrance. Under 0001 to 0003.", view=dict(az=-62, ground_z=-2.0))
def corner_hill(seed, R0=2.):
    lo = -1.95; L_ = R0 * math.pi / 2; g = lambda u: float(np.interp(u, (0, L_), (-.25, -1.40)))
    def pre(ctx, L, W):
        b = ctx.b; arc_courses(ctx, L, lo, -.004, seed, .055, .022, 6); curve_core(ctx, L, lo); m = 7
        for i in range(m):                                                     # offset footing courses that go down with the ground
            a, c = L * i / m, L * (i + 1) / m; t = round((g((a + c) / 2) + .28) / .15) * .15
            for z1, p in ((t, .40), (t + .28, .29)):
                if z1 < -.06: [bx(b, FR, a + .003 + (c - a) * q / 2, a + (c - a) * (q + 1) / 2 - .003, max(lo, z1 - .55) if p == .40 else z1 - .28, z1, -.05, p, LIME, ctx.sd("fo"), moss=.35, wet=.1, **HW) for q in range(2)]
        n = int(round(L / .26)); [bx(b, FR, L * i / n + .001, L * (i + 1) / n - .001, .362, .392, -.05, .090, SLATE, ctx.sd("dc"), r=.004, grime=.4, wet=.15) for i in range(n)]; cellar_light(ctx, L * .5 - .32, -.62, .64, .30, .09)
    def post(ctx, bend):
        curve_hulls(ctx, R0, lo, .30); s2 = site(ctx, R0, lambda x, y: -1.4); ret(ctx, s2, "retaining_wall", (R0 - .06, R0 + .003), (R0 - .06, R0 + 2.0), (.62, .28), ((R0 - .06, R0 + 2.0, .28), (0, 1, 0)), lo, n=2, t=.40, ends=(False, True))
    return round_corner(seed, R0, wins=((.5, 1.0),), guard=False, mats=P_RED, pre=pre, post=post, conns=[("retaining_wall", (R0 - .06, R0 + 2., .28), (0, 1, 0))], view=dict(az=-30, ground_z=-1.1), notes="Quarter-round corner where the street falls as it turns: paving at z = -0.25 on the incoming side, -1.40 on the outgoing side. Battered base with footing courses that step down round the curve, barred cellar light. A garden wall 2 m long runs on from the outgoing end and holds the ground behind the house; its free end is a connection point. Joins 0001 or 2001 on the incoming side.")
def chamfer_hill(seed):
    W = dict(S=([win_(.45, 1.45, .95, 2.15)], [win_(.45, 1.45, 3.95, 5.25)]), C=([dict(type="door", x0=.86, x1=1.968, z0=0., z1=2.24)], [win_(.90, 1.93, 3.95, 5.25, shut=False)]), E=([win_(.55, 1.55, .95, 2.15)], [win_(.55, 1.55, 3.95, 5.25)]))
    def extra(ctx, walls, P):
        (fs, LS), (fc, LC), (fe, LE) = walls; gc = lambda x, y=0.: -.51; s = site(ctx, LC, gc, fc); n, tr = 3, .30; rise = .51 / n; Q = s.P; u0, u1, dp = .50, 2.33, .95          # stoop on the cut corner, steps straight ahead
        s("dock", u0=u0, u1=u1, dep=dp); O, R = fc; ud = -R[:, 2]; stair(ctx, (Q((u0 + u1) / 2 + .75, -.51, dp + (n - 1) * tr), np.stack([ud, (0, 0, 1), np.cross(ud, (0, 0, 1))], 1)), 1.5, n - 1, rise, tr, "stone", True); [tube(ctx.b, [Q(u, 0, dp - .10), Q(u, .86, dp - .10), Q(u, .90, dp - .06), Q(u, .52, dp + .52), Q(u, .48, dp + .56), Q(u, -.36, dp + .56)], .019, IRON, 8, ctx.sd("hr"), grime=.6) for u in (u0 + .10, u1 - .10)]; [tube(ctx.b, [Q(u, .86, dp - .10), Q(u, .86, .0)], .019, IRON, 8, ctx.sd("hr"), grime=.6) for u in (u0 + .10, u1 - .10)]
        se = site(ctx, LE, lambda x, y=0.: float(np.interp(y, (2, 4), (-.95, -1.55))), fe); se("step_base", n=2, h=.28, proud=.13, ends=(False, False)); cellar_light(ctx, .70, -.60, .70, .32, .05, fe)
        ret(ctx, se, "retaining_wall", (P[3][0] - .05, P[3][1] + .003), (P[3][0] - .05, P[3][1] + 1.9), (.55, .25), ((0, 0, 0), (0, 1, 0)), -1.95, n=2, t=.42, ends=(False, True))
    return chamfered_corner(seed, ((0, 0), (2., 0), (4., 2.), (4., 4.)), W, (("rubble", None), ("plaster", W_ROSE)), None, P_GREEN, 2.72, gzs=(-.20, -.51, -1.55), extra=extra, conns=[("retaining_wall", (3.95, 5.9, .25), (0, 1, 0))], notes="Two-storey street corner on a hillside, 4 x 4 m footprint: street at z = -0.20, corner at -0.51, side street falling from -0.95 to -1.55. The corner door stands open above a stoop with three risers; footing courses step down along the side street, and a garden wall 1.9 m long runs on from the end of that face.", view=dict(az=-32, ground_z=-1.0))
def arcade_hill(seed):
    climb = .64; gs = lambda x, y=0.: -.15 + climb * np.clip((x - .2) / 3.8, 0, 1)
    def extra(ctx, o, f2):
        b = ctx.b; xs = [2.72, 3.04, 3.36, 3.68]; r = np.random.default_rng(seed)
        for k, x in enumerate(xs):                                             # four risers of 0.16 m over the full depth of the walk
            x1 = xs[k + 1] + .02 if k < 3 else 4.; z = .16 * (k + 1); ys = np.r_[-.105, -.105 + np.cumsum(split_len(2.72 + .105, .62, .98, r))]
            for a, c in zip(ys[:-1], ys[1:]): bx(b, FR, x, x1, 0 if k == 0 else z - .17, z, -c + .003, -a - .003, LIME, ctx.sd("st"), moss=.12 if a > .3 else .25, wet=.08, **HW)
            bx(b, FR, x + .05, x1 + .04 if k < 3 else 3.998, 0, z - .01, -2.68, .06, RUBBLE, 6, r=0, grime=.6) if k else None; ctx.hbox(x, 4., -.105, 2.7, 0, z)
        bx(b, f2, .55, 2.35, .42, .50, .03, .47, TIMBER, ctx.sd("bench"), r=.010, jit=.003, grime=.5); [bx(b, f2, u - .13, u + .13, 0, .42, .04, .42, LIME, ctx.sd("bl"), **HW) for u in (.85, 2.05)]; ctx.hull(f2, .55, 2.35, 0, .5, .03, .47)
        for u in (.35, 2.55): tube(b, [f2[0] + f2[1] @ np.array([u, .92, q]) for q in (.0, .11)], .040, CLAY, 12, ctx.sd("wp"), grime=.6); tube(b, [f2[0] + f2[1] @ np.array([u, .92, q]) for q in (.05, .1105)], .030, GRIT, 10, 1, grime=1.)          # drains through the wall that holds the hill
        [bx(b, F0, a + .003, a + .637, .0, .035, -2.665, -2.50, BASALT, ctx.sd("gt"), wet=.5, moss=.3, r=.010, jit=.002, grime=.6) for a in np.arange(.02, 2.5, .64)]
        P0, P1 = f2[0] + f2[1] @ np.array([2.50, 1.0, .10]), f2[0] + f2[1] @ np.array([3.95, 1.62, .10]); tube(b, [P0 - (0, -.10, .0), P0, P1, P1 - (0, -.10, .0)], .020, IRON, 8, ctx.sd("hr"), grime=.6); [tube(b, [P0 + (P1 - P0) * q, P0 + (P1 - P0) * q + (0, .10, -.02)], .012, IRON, 6, ctx.sd("hb"), grime=.6) for q in (.33, .67)]
    return arcade_bay(seed, extra=extra, bench=False, climb=climb, view=dict(az=-62, ground_z=.05), module_note="Covered walk on a hillside: four steps of 0.16 m lift the passage by 0.64 m within the bay, so the next bay is placed at x + 4 m, z + 0.64 m. The back wall holds the hill, with two clay drains and a channel at its foot; bench on the level part, handrail along the steps. Street grade climbs with the bay from z = -0.15 to +0.49.")
def archway_hill(seed):
    L, D, xa, n, tr = 4., 1.5, .80, 6, .30; zu = .96; rise = zu / n
    def extra(ctx, k):
        b = ctx.b; xa_, xb = k["xa"], k["xb"]; r = np.random.default_rng(seed); y0 = -.30
        for i in range(n):                                                     # steps climb through the passage to the upper lane
            y, z = y0 + i * tr, rise * (i + 1); y1 = y + tr + .02 if i < n - 1 else D + .55; us = xa_ + .002 + np.r_[0, np.cumsum(split_len(xb - xa_ - .004, .62, 1.0, r))]
            for a, c in zip(us[:-1], us[1:]): bx(b, F0, a + .003, c - .003, 0 if i == 0 else z - .17, z, -y1, -y, LIME, ctx.sd("st"), moss=.15, wet=.1, **HW)
            bx(b, F0, xa_ + .01, xb - .01, -.45 if i == 1 else 0, z - .02, -(D + .50) if i == n - 1 else -y1 - .05, -y - .06, RUBBLE, 5, r=0, grime=.6) if i else None; ctx.hbox(xa_, xb, y, D + .55, -.3 if i == 0 else 0, z)
        for i in range(3): bx(b, F0, xa_ + (xb - xa_) * i / 3 + .003, xa_ + (xb - xa_) * (i + 1) / 3 - .003, -.48, -.002, .02, .72, LIME, ctx.sd("ft"), moss=.15, **HW)
        for sg, x in ((1, xb - .055), (-1, xa_ + .055)): p = [(x, y0 + .05, 0 + rise + .02), (x, y0 + .05, rise + .92), (x, y0 + .10, rise + .98), (x, y0 + (n - 1) * tr, zu + .98), (x, D + .40, zu + .98), (x, D + .45, zu + .92), (x, D + .45, zu)]; tube(b, p, .020, IRON, 8, ctx.sd("hr"), grime=.6)
        s = site(ctx, L, lambda x, y=0.: 0.); ret(ctx, s, "retaining_left", (-1.8, .45), (.03, .45), (1.75, 1.95), ((-1.8, .45, 1.75), (-1, 0, 0)), -.5, n=2, t=.44, ends=(True, False)); ret(ctx, s, "retaining_right", (L - .03, .45), (L + 1.8, .45), (1.95, 1.75), ((L + 1.8, .45, 1.75), (1, 0, 0)), -.5, n=2, t=.44, ends=(False, True))
    return archway(seed, L=L, D=D, xa=xa, zs=3.10, zc=4.86, guards=False, cap="coping", sill=False, extra=extra, conns=[("retaining_left", (-1.8, .45, 1.75), (-1, 0, 0)), ("retaining_right", (L + 1.8, .45, 1.75), (1, 0, 0)), ("upper_lane", (L / 2, D + .55, zu), (0, 1, 0))], note="Stair arch between two lanes on a slope: six steps of 0.16 m climb through the gateway from z = 0 to the upper lane at z = 0.96. Retaining walls 1.8 m long on both sides hold the upper ground and stand 0.8 to 1.0 m above it as a parapet; both free ends are connection points. Clear width 2.4 m, headroom at least 2.1 m at the springing.", view=dict(az=-62, ground_z=0.))
def market_hill(seed):
    gf = lambda y: float(np.interp(y, (0, 14), (-1.60, -.15)))
    def extra(ctx, k):
        b = ctx.b; W, D = k["W"], k["D"]; n = 10; rise = 1.60 / n; tr = .29; run = (n - 1) * tr; w = 3.0; cx = W / 2; stair(ctx, (np.array([cx + w / 2, -.12 - run, -1.60]), np.stack([(0, 1, 0), (0, 0, 1), (1, 0, 0)], 1).astype(float)), w, n - 1, rise, tr, "stone", True, rail=["in", "out"])
        for a, c in ((.62, cx - w / 2 - .03), (cx + w / 2 + .03, W - .62)): railing(ctx, (a, .10, 0), (c, .10, 0), 1.0, "cross")
        for x in (.10, W - .10):
            for y0, y1 in zip(k["ys"][:-1], k["ys"][1:]):
                if gf(y1) < -.52: railing(ctx, (x, y0 + .36, 0), (x, y1 - .36, 0), 1.0, "cross")
        s = site(ctx, W, lambda x, y=0.: gf(y)); ret(ctx, s, "retaining_left", (-2.4, .36), (-.12, .36), (.10, .10), ((-2.4, .36, .10), (-1, 0, 0)), -2.05, n=1, t=.44, ends=(True, False)); ret(ctx, s, "retaining_right", (W + .12, .36), (W + 2.4, .36), (.10, .10), ((W + 2.4, .36, .10), (1, 0, 0)), -2.05, n=1, t=.44, ends=(False, True))
        for u in (1.6, W - 2.4): cellar_light(ctx, u, -1.10, .80, .36, .10)
    return market_hall(seed, W=10., D=14., na0=3.1, nb=5, pitch=32, pu=(1.35,), cover="slate", gf=gf, extra=extra, conns=[("retaining_left", (-2.4, .36, .10), (-1, 0, 0)), ("retaining_right", (12.4, .36, .10), (1, 0, 0)), ("stair_foot", (5., -2.73, -1.60), (0, -1, 0))], view=dict(az=-60, ground_z=-1.6), note="Market hall built into a slope: the front stands 1.6 m above the lower street on a coursed platform with a stair 3 m wide, the back is level with the upper street. Rails close the high edges, retaining walls 2.3 m long run on at both front corners and hold the bank beside the hall. Open sides, louvred lantern, slate roof.")
