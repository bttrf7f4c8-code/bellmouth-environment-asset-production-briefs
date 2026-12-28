"""Wall panels, corners, arcade bays, gateways and market halls in quayside, hillside and repaired versions.
Same grid as the first modules: 4 m bays, 3 m storeys, floor at z = 0. Only the part below the floor changes, so every top still takes the upper floors of ORRA-0001 to 0003."""
from wall_base import *
from site_parts import *
from building_generator import blocked

T_ = .30
def site(ctx, L, gz, fr=FR, side="S", pm=P_GREEN):
    """Lets the site features of the building generator work on a single wall face."""
    O, R = fr; P = lambda u, v, w: R @ np.array([u, v, w], float) + O; w = dict(name="main", x=0., y=0., w=L, d=1., storey=3., floors=1); info = dict(openings=[], stairs=[], conn=[])
    def call(T, **f): SITE[T](ctx, dict(type=T, side=side, **f), fr, L, P, gz, pm, w, info)
    call.info, call.P = info, P; return call
def footing(ctx, L, lo, gaps=(), t=T_, top=.30, ground=None, seed=0, holes=(), moss=.25):
    """Dressed masonry from the floor down to z = lo, flush at both module ends."""
    plinth(ctx, FR, L, top, lo, gaps, ground=ground, ends=(0, 0), moss=moss)
    for a, c in gaps:
        n = max(1, int(round((-.10 - lo) / .33))); [bx(ctx.b, FR, a + .003, c - .003, lo + (-.10 - lo) * k / n + .003, lo + (-.10 - lo) * (k + 1) / n - .003, -.14, .03, LIME, ctx.sd("us"), moss=moss, **HW) for k in range(n)]
    slab(ctx, L, lo, -.004, -t + .006, -.10, RUBBLE); surf(ctx, BACK(L, t), 0, L, lo, 0, [], RUBBLE, 0., .5, weather(L, 81, lo, .3, .2, .3)); ctx.hull(FR, 0, L, lo, 0, -t, .045)
def fin(ctx, L, lo, s=None, t=T_, H=3., doors=(), what="outer face", tiles=True, conns=(), body="", caps=.05, z1=None, **k):
    """Collision, closed ends and connection points shared by all panels."""
    wall_hulls(ctx, FR, 0, L, 0, H, t, [(d["x0"], d["x1"], -.01, d["z1"]) for d in doors]); ends(ctx.b, caps, x=((0, -1), (L, 1)), z=((H, 1),)); cn = [("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))]
    if s: cn = cn + s.info["conn"]
    return res(ctx, module=(L, 0, H), tiles=("x",) if tiles else (), clear=ctx.clear, pivot=f"start of the run (x = 0), {what} y = 0 facing -Y, z = 0 = floor level; body runs back to y = {t:.2f} and {body or f'down to z = {lo:.2f}'}", connections=cn + list(conns), **(dict(clips=tile_clips(x0=0., x1=L, cap=True)) if tiles else {}), **k)
def dress(ctx, o, sill=True, lintel=.262, new=False):
    """Dressed jambs, lintel and sill round a rectangular opening in rough walling; returns the area they take."""
    b = ctx.b; x0, x1, z0, z1 = o["x0"], o["x1"], o["z0"], o["z1"]; m = LIME_NEW if new else LIME; jambs(ctx, x0, x1, z0, z1, qa=.265, qb=.20, h=.30)
    stone(b, rect(x0 - .26, x1 + .26, z1 + .004, z1 + lintel), FR, .040, .24, m, ctx.sd("li"), .07, rr=.018, dome=.005, amp=.004, corner=.016, chips=.012, grime=.5)
    if sill: stone(b, rect(x0 - .22, x1 + .22, z0 - .125, z0 + .006), FR, .085, .26, m, ctx.sd("si"), .06, rr=.016, dome=.003, amp=.004, corner=.014, grime=.55, moss=.15)
    return [(x0 - .27, x1 + .27, z0 - .13 if sill else -.01, z1 + .27)]
def leafed(ctx, o, t, paint, deep=.15):
    if o["type"] == "window": reveal(ctx, FR, o, t, LIME); window(ctx, FR, o, paint, deep)
    else: reveal(ctx, FR, o, t, LIME, floor=False); door(ctx, FR, o, t, paint)
def ground_line(*p): xs, zs = zip(*p); return lambda x, y=0.: float(np.interp(x, xs, zs))

# ================================================================ quayside
QG = -.90
def limestone_quay(seed):
    ctx = Ctx(seed); b, L, H = ctx.b, 4., 3.; s = site(ctx, L, lambda x, y: QG); d = dict(type="door", x0=1.72, x1=2.88, z0=0., z1=2.22, id="door"); w = dict(type="window", x0=.50, x1=1.02, z0=1.30, z1=2.02, leaves=1, cols=2, rows=2)
    core_boxes(ctx, L, 0, H, [(d["x0"], d["x1"], -.01, d["z1"]), (w["x0"], w["x1"], w["z0"], w["z1"])], -.285, -.022); rects = [(-1, 5, -1, .338)] + dress(ctx, d, False) + dress(ctx, w); rubble_face(ctx, L, H, rects, seed); leafed(ctx, d, T_, P_GREEN); leafed(ctx, w, T_, P_GREEN)
    footing(ctx, L, QG - .40, [(d["x0"] - .01, d["x1"] + .01)]); surf(ctx, BACK(L, T_), 0, L, 0, H, mir(L, [(d["x0"], d["x1"], -.01, d["z1"]), (w["x0"], w["x1"], w["z0"], w["z1"])]), RUBBLE, 0., .5, weather(L, seed % 991))
    s("storm_porch", u=d["x0"], w=1.16, dep=1.45, steps="-", h=2.32, pitch_deg=13, cover="copper"); s("damp_course", skip=[[1.36, 3.24]], vents=False); s("mooring_rings", at=[3.64], v=-.30)
    return fin(ctx, L, QG - .4, s, doors=[d], notes="Raised entry panel for the quay: the floor lies 0.90 m above the paving, on a dressed base with a slate damp course. Five steps lead up to a covered landing that is boarded on the weather side; the door stands open and can be walked through. Roof of the porch stays under z = 3.0, so an upper floor fits on top.", view=dict(az=-52, ground_z=QG))
def plaster_quay(seed):
    ctx = Ctx(seed); b, L, H = ctx.b, 4., 3.; s = site(ctx, L, lambda x, y: QG); d = dict(type="door", x0=1.42, x1=2.58, z0=0., z1=2.18, id="door"); wall(ctx, FR, L, 0, H, "plaster", [d], T_, 0, 0, PLASTER, PLASTER, QG, 99., None, step=.2, hulls=False); core_boxes(ctx, L, 0, H, [(d["x0"], d["x1"], -.01, d["z1"])], -.285, -.03); surround(ctx, FR, d, "stone"); door(ctx, FR, d, T_, P_BLUE)
    footing(ctx, L, QG - .40, [(d["x0"] - .01, d["x1"] + .01)]); s("storm_porch", u=d["x0"], w=1.16, dep=1.55, steps="front", roof="gable", h=2.22, pitch_deg=30, cover="clay", weather="+", ext=.42)
    for a, c in ((0., .97), (3.03, 4.)):                                       # tarred weather boards where spray hits the plaster
        xs = np.linspace(a, c, 7); [bx(b, FR, p + .002, q - .002, .335, 1.12, -.02, .026, TARRED, key_seed(seed, "tb", i % 6), "v", r=.004, jit=.002, grime=.5, wet=.1) for i, (p, q) in enumerate(zip(xs[:-1], xs[1:]))]; bx(b, FR, a, c, 1.115, 1.145, -.02, .062, COPPER, ctx.sd("dr"), r=.004, grime=.45)
    s("damp_course", skip=[[.98, 3.02]], vents=False); s("fenders", at=[.24, 3.76], v=-.12)
    return fin(ctx, L, QG - .4, s, what="plaster face", doors=[d], caps=.08, notes="Raised entry panel in lime plaster, floor 0.90 m above the quay. Gabled porch with steps straight ahead, tarred boards and a copper drip strip keep spray off the plaster, two tarred fender posts protect the base. The door stands open and can be walked through. The porch ridge reaches z = 3.0.", view=dict(az=-52, ground_z=QG))
def frame_parts(ctx, L, H, t, seed, holes, sills, posts, rails=(), braces=(), head=.20, wmul=1.):
    """Timber frame from explicit members. sills = (u0, u1, z) lower beams, posts = (u, width, z0[, material])."""
    b = ctx.b; surf(ctx, BACK(L, t), 0, L, 0, H, mir(L, holes), PLASTER, 0., .5, weather(L, 78, 0, 0, 0, .2))
    [bx(b, FR, a, c, z, z + .20, -.16, .014, m[0] if m else TIMBER, ctx.sd("si"), **J_) for a, c, z, *m in sills]; bx(b, FR, 0, L, H - head, H, -.16, .014, TIMBER, 2, **J_)
    for i, (u, w, z0, *m) in enumerate(posts): a, c = max(0, u - w / 2), min(L, u + w / 2); k = .0015 * sum(abs(u - q[0]) < (w + q[1]) / 2 - .001 for q in posts[:i]); bx(b, FR, a, c, z0 + .195, H - head + .005, -.16 + k, -k, m[0] if m else TIMBER, 3 if u in (0, L) else ctx.sd("po"), "v", **J_); [peg(ctx, FR, min(max(u, .06), L - .06) + e, H - head / 2, .014) for e in (-.03, .03)]
    for a, c, z, *m in rails: bx(b, FR, a, c, z - .06, z + .06, -.16, -.003, m[0] if m else TIMBER, ctx.sd("ra"), **K_)
    for p0, p1, bow, w in braces: brace(ctx, p0, p1, bow, w)
def ins(o, e=.002): return dict(o, x0=o["x0"] + e, x1=o["x1"] - e, z1=o["z1"] - e, z0=o["z0"] + (e if o["type"] == "window" else 0))          # lining 2 mm in front of the posts
def frame_quay(seed):
    ctx = Ctx(seed); b, L, H, t = ctx.b, 4., 3., .20; s = site(ctx, L, lambda x, y: QG); d = dict(type="door", x0=1.02, x1=2.14, z0=0., z1=2.20, id="door"); w = dict(type="window", x0=2.86, x1=3.62, z0=1.34, z1=2.36, leaves=1, cols=2, rows=3); H_ = [(d["x0"], d["x1"], -.01, d["z1"]), (w["x0"], w["x1"], w["z0"], w["z1"])]
    surf(ctx, FR, 0, L, 0, H, H_, PLASTER, .008, .20, weather(L, seed % 991, 0, .08, .06, .32, .5), -.036); frame_parts(ctx, L, H, t, seed, H_, [(0, .96, 0.), (2.20, L, 0.)], [(0, .24, 0.), (L, .24, 0.), (.96, .12, -.2), (2.20, .12, -.2), (2.80, .12, 0.), (3.68, .12, 0.)], [(1.02, 2.14, 2.26), (2.86, 3.62, 1.28), (2.86, 3.62, 2.42), (.12, .90, 1.28)], [((.16, 1.36), (.86, 2.72), .05, .11)])
    reveal(ctx, FR, ins(d), t, TIMBER, floor=False); door(ctx, FR, d, t, P_RED); reveal(ctx, FR, ins(w), t, TIMBER); window(ctx, FR, w, P_CREAM, .07)
    for a, c in ((.0, .90), (2.26, 4.)):                                       # lapped tarred boards on the lower wall
        for k in range(6): z = .205 + .165 * k; strut(b, (a + .001, -.034, z + .09), (c - .001, -.034, z + .09), .020, .190, TARRED, key_seed(seed, "lap", k, a > 1), up=(0, .10, 1), r=.004, grime=.5, wet=.1)
        bx(b, FR, a, c, 1.205, 1.235, -.04, .072, COPPER, ctx.sd("dr"), r=.004, grime=.45)
    footing(ctx, L, QG - .40, [(d["x0"] - .01, d["x1"] + .01)], t, top=-.004); [bx(b, FR, a + .002, c - .002, -.004, .012, -.17, .075, SLATE, ctx.sd("ds"), r=.004, grime=.4, wet=.15) for a, c in ((0, .5), (.5, .95), (2.21, 2.8), (2.8, 3.4), (3.4, 4.))]
    s("storm_porch", u=d["x0"], w=1.12, dep=1.40, steps="+", base="timber", h=2.32, pitch_deg=15, cover="shingle", weather="-", ext=.34); s("mooring_rings", at=[.34], v=-.36)
    return fin(ctx, L, QG - .4, s, t=t, what="face of the posts", doors=[d], caps=.06, notes="Timber-framed entry panel on a stone base 0.90 m high, sill beam laid on slate. Tarred lap boards up to 1.2 m, timber porch with a pent roof, boarded towards the wind, steps to the right. The door stands open and can be walked through.", view=dict(az=-62, ground_z=QG))
def foundation_quay(seed):
    ctx = Ctx(seed); b, L = ctx.b, 4.; zt, zb, gq = -.09, -2.60, -2.20; x0, x1, z0, zs, rise = 1.25, 2.75, gq, -.62, .24; z1 = zs + rise; C, Rr, a0 = arc(2., zs, .75, rise); ro = Rr + .20; s = site(ctx, L, lambda x, y: gq); d = dict(type="double_door", x0=x0, x1=x1, z0=z0, z1=z1, arch=rise, open=False, id="cellar")
    n = 32; core_boxes(ctx, L, zb, zt, [(x0, x1, zb - .01, z1)], -.325, -.016, GRIT); bricks(ctx, L, zb, zt, n, seed, [(x0 - .001, x1 + .001, zb - .01, zs + .03), (-1, 5, zb - .01, -1.42)], [(C, Rr, ro, a0, zs)]); brick_ring(ctx, C, Rr, ro, a0, seed, 2, .080)
    q = (FR[0] + FR[1] @ np.array([0, 0, 0.]), FR[1]); plinth(ctx, q, L, -1.42, zb, [(x0, x1)], ends=(0, 0), moss=.35); [bx(b, FR, a + (c - a) * i / 3 + .0015, a + (c - a) * (i + 1) / 3 - .0015, -1.42, -1.39, -.05, .085, SLATE, ctx.sd("dc"), r=.004, grime=.4, wet=.2) for a, c in ((0, x0 - .16), (x1 + .16, 4.)) for i in range(3)]
    e = np.linspace(-1.39, zs - .02, 4); [bx(b, FR, *sorted((x, x + g * (.24 if k % 2 else .16))), e[k] + .003, e[k + 1] - .003, -.16, .030, LIME, ctx.sd("cj"), moss=.1, **HW) for x, g in ((x0, -1), (x1, 1)) for k in range(3)]
    reveal(ctx, FR, d, .34, BRICK, lambda P: np.broadcast_to([.2, .1, .6, .4], (len(P), 4)), floor=False); door(ctx, FR, d, .34, P_GREEN, w=-.06); bx(b, FR, x0, x1, zb, z0 - .10, -.32, .02, LIME, ctx.sd("sl"), moss=.35, **HW); [bx(b, FR, a, c, gq + .004, gq + .95, -.05, .035, IRON, ctx.sd("fc"), "v", r=.003, grime=.8) for a, c in ((x0 + .002, x0 + .014), (x1 - .014, x1 - .002))]
    for i in range(3): bx(b, FR, x0 + .016, x1 - .016, gq + .012 + .235 * i, gq + .240 + .235 * i, -.045, -.005, TARRED, ctx.sd("fb"), r=.006, jit=.002, grime=.6, wet=.35 - .1 * i)
    foundation_top(ctx, L, seed, zt, zb); surf(ctx, BACK(L, .33), 0, L, zb, zt, [(L - x1, L - x0, zb, z1)], BRICK, 0., .5, weather(L, 79, zb, .4, .3, .3)); s("mooring_rings", at=[.55, 3.45], v=-.95, w=.0); s("fenders", at=[.98, 3.02], v=-.75, w=.045)
    ctx.hbox(0, L, -.02, .34, zb, 0); ends(b, .04, x=((0, -1), (L, 1)))
    return res(ctx, module=(L, 0, 0), tiles=("x",), clips=tile_clips(x0=0., x1=L, cap=True), pivot=f"start of the run (x = 0), brick face y = 0 facing -Y, z = 0 = TOP of the wall (floor level); quay at z = {gq:.2f}, wall reaches z = {zb:.2f} and y = 0.34", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0))], notes="Tall quay foundation with a boat cellar: the floor above lies 2.2 m over the paving. Dressed stone and a slate course up to the splash line, brick above. The cellar doors are shut behind three flood boards that slide in iron channels; they do not open. Under 0001 to 0003.", view=dict(az=-62, ground_z=gq))
def arc_courses(ctx, L, zb, zt, seed, proud=.05, batter=0., n=None, mat=LIME, moss=.25, lo=.55, hi=.9):
    """Dressed courses along a wall that is bent round afterwards."""
    n = n or max(1, int(round((zt - zb) / .32))); r = np.random.default_rng(key_seed(seed, "ac"))
    for k in range(n):
        us = np.r_[0, np.cumsum(split_len(L, lo, hi, r))]; w = proud + batter * (n - 1 - k)
        for a, c in zip(us[:-1], us[1:]): m = max(1, int(round((c - a) / .40))); [bx(ctx.b, FR, a + (c - a) * i / m + (.003 if i == 0 else 0), a + (c - a) * (i + 1) / m - (.003 if i == m - 1 else 0), zb + (zt - zb) * k / n + .003, zb + (zt - zb) * (k + 1) / n - .003, -.14, w, mat, key_seed(seed, "ac", k, int(a * 100)), hewn=True, r=.014, amp=.004, chips=.010, grime=.5, moss=moss, wet=.1) for i in range(m)]
def curve_hulls(ctx, R0, lo, proud=.10, m=4, t=.30):
    for k in range(m): ctx.hulls.append([(q * math.sin(a), R0 - q * math.cos(a), z) for a in (k / m * math.pi / 2, (k + 1) / m * math.pi / 2) for q in (R0 - t, R0 + proud) for z in (lo, 0)])
def curve_core(ctx, L, lo, t=.30):
    n = max(6, int(L / .16)); [bx(ctx.b, FR, L * i / n, L * (i + 1) / n, lo, -.002, -t + .006, -.09, RUBBLE, 3, r=0, grime=.6) for i in range(n)]; surf(ctx, BACK(L, t), 0, L, lo, 0, [], RUBBLE, 0., .15, weather(L, 81, lo, .3, .2, .3)); ends(ctx.b, .04, x=((0, -1), (L, 1)))
def corner_quay(seed, R0=2.):
    lo = QG - .40
    def pre(ctx, L, W):
        b = ctx.b; arc_courses(ctx, L, lo, -.004, seed, .055, .035, 4); curve_core(ctx, L, lo); n = int(round(L / .26)); [bx(b, FR, L * i / n + .001, L * (i + 1) / n - .001, .362, .392, -.05, .090, SLATE, ctx.sd("dc"), r=.004, grime=.4, wet=.15) for i in range(n)]
        for x in (.30, L * .5 - .72, L * .5 + .72, L - .30): z = 2.36; strut(b, (x, -.02, z - .02), (x, -.62, z - .02), .05, .06, IRON, ctx.sd("ha"), up=(0, 0, 1), r=.004); strut(b, (x, -.02, z - .46), (x, -.52, z - .05), .035, .035, IRON, ctx.sd("hb"), up=(1, 0, 0), r=.004); bx(b, FR, x - .04, x + .04, z - .52, z + .05, -.02, .032, IRON, ctx.sd("hp"), "v", r=.004)
        m = 14                                                                 # copper rain hood that follows the curve
        for i in range(m): a, c = .12 + (L - .24) * i / m, .12 + (L - .24) * (i + 1) / m; strut(b, ((a + c) / 2, .0, 2.60), ((a + c) / 2, -.72, 2.36), c - a - .004, .016, COPPER, ctx.sd("hd"), up=(0, 0, 1), r=.002, grime=.4); strut(b, (a, .0, 2.612), (a, -.72, 2.372), .018, .030, COPPER, ctx.sd("hs"), up=(0, 0, 1), r=.003, grime=.4)
        s = site(ctx, L, lambda x, y: QG); s("mooring_rings", at=[L * .20, L * .80], v=-.28, w=.10); [bx(b, FR, L / 2 + e - .075, L / 2 + e + .075, lo, -.05, .05, .20, TARRED, ctx.sd("fd"), "v", r=.02, jit=.005, grime=.6, wet=.2) for e in (-.42, 0, .42)]
        for z in (-.62, -.22): [bx(b, FR, L / 2 + e, L / 2 + e + .12, z, z + .05, .15, .212, IRON, ctx.sd("fs"), r=.003, grime=.8) for e in np.arange(-.54, .53, .12)]
    return round_corner(seed, R0, wins=((.5, 1.0),), guard=False, mats=P_GREEN, pre=pre, post=lambda ctx, bend: curve_hulls(ctx, R0, lo, .16), pivot_note="", view=dict(az=-45, ground_z=QG), notes="Quarter-round corner for a raised quay floor: outer radius 2 m as 0005, on a battered base that goes 0.90 m down to the paving. Slate damp course, tarred rubbing posts at the turn, two mooring rings and a copper rain hood over the window (the window does not open). Joins 0001, 1501 and 1502 at both ends; the outgoing wall is turned +90 degrees (Blender) and placed at (2, 2).")
def win_(x0, x1, z0, z1, **k): return dict(type="window", x0=x0, x1=x1, z0=z0, z1=z1, **k)
def chamfer_quay(seed):
    W = dict(S=([win_(.45, 1.45, .95, 2.15, shut=False)], [win_(.45, 1.45, 3.95, 5.25)]), C=([dict(type="door", x0=.83, x1=1.998, z0=0., z1=2.24)], [win_(.90, 1.93, 3.95, 5.25, shut=False)]), E=([win_(.55, 1.55, .95, 2.15, shut=False)], [win_(.55, 1.55, 3.95, 5.25)]))
    def extra(ctx, walls, P):
        for i, (key, (fr, L)) in enumerate(zip("SCE", walls)):
            s = site(ctx, L, lambda x, y: QG, fr); s("damp_course", skip=[[-1, .02], [L - .02, L + 1]] + ([[.45, 2.38]] if key == "C" else []), vents=key != "C")
            if key == "C": s("storm_porch", u=.83, w=1.168, dep=1.60, steps="front", roof="gable", h=2.36, pitch_deg=34, cover="slate", weather="+", ext=.36)
            else: s("mooring_rings", at=[L * .5], v=-.34)
    return chamfered_corner(seed, ((0, 0), (2., 0), (4., 2.), (4., 4.)), W, (("rubble", None), ("plaster", W_GREY)), None, P_GREEN, 5.62, gzs=(QG,) * 3, extra=extra, notes="Two-storey quay corner on a 4 x 4 m footprint with the floor 0.90 m above the paving. The corner door stands open behind a gabled porch with steps straight down to the quay. Green louvred shutters upstairs.", view=dict(az=-45, ground_z=QG))
def arcade_quay(seed):
    def extra(ctx, o, f2):
        b = ctx.b; s = site(ctx, 4., lambda x, y: QG); n = 5; rise = -QG / n; tr = .30; W = 2.0; x1 = 3.0; O = np.array([x1, -.10 - (n - 1) * tr, QG]); stair(ctx, (O, np.stack([(0, 1, 0), (0, 0, 1), (1, 0, 0)], 1).astype(float)), W, n - 1, rise, tr, "stone", True, rail=["in", "out"]); s("mooring_rings", at=[.48, 3.52], v=-.30, w=.105)
        x0, x1 = o["x0"], o["x1"]; zs, rs, zc = o["z1"] - o["arch"], o["arch"], o["z1"]; h, c = (x1 - x0) / 2, (x0 + x1) / 2; Rr = (h * h + rs * rs) / (2 * rs); half = lambda z: math.sqrt(max(Rr * Rr - (z - (zc - Rr)) ** 2, 0)) if z > zs else h          # louvred screen in the head of the arch
        bx(b, FR, x0 + .02, x1 - .02, zs + .02, zs + .15, -.30, -.18, P_GREEN, ctx.sd("lr"), r=.008, grime=.5)
        for z in np.arange(zs + .22, zc - .10, .105):
            q = min(half(z - .02), half(z + .06)) - .05
            for a, e in ((c - q, c - .045), (c + .045, c + q)):
                if e - a > .10: box(b, (e - a, .15, .016), (( a + e) / 2, .24, z), rot("x", math.radians(-38)), P_GREEN, ctx.sd("lv"), r=0, grime=.5)
        bx(b, FR, c - .045, c + .045, zs + .14, zc - .015, -.30, -.18, P_GREEN, ctx.sd("lm"), "v", r=.006, grime=.5); xs = np.linspace(-1, 1, 13); a0 = math.asin(min(1., h / Rr)); pts = [np.array([c + (Rr - .035) * math.sin(a), .24, zc - Rr + (Rr - .035) * math.cos(a)]) for a in np.linspace(-a0, a0, 15)]; sweep(b, pts, .10, .06, (0, 1, 0), P_GREEN, ctx.sd("la"))
    return arcade_bay(seed, g=QG, extra=extra, module_note="Raised covered walk for the quay: the passage floor lies 0.90 m above the paving on a coursed base, with a flight of five steps in the middle of every bay and green louvres in the head of the arch against spray and low sun. Clear height under the louvres 1.96 m at the frame, 2.0 m in the opening. Repeats every 4 m; same depth and height as 0017.", view=dict(az=-60, ground_z=QG), crown=3.20, rise=1.10)
def gateway_quay(seed):
    zf = .36
    def extra(ctx, k):
        b = ctx.b; L, D, xa, xb = k["L"], k["D"], k["xa"], k["xb"]; F0 = (np.zeros(3), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]]))
        for i in range(3): bx(b, FR, xa + (xb - xa) * i / 3 + .004, xa + (xb - xa) * (i + 1) / 3 - .004, -.30, zf, -D - .02, .02, LIME, ctx.sd("sl"), hewn=True, r=.018, amp=.004, chips=.012, moss=.2, grime=.55, wet=.15)
        ctx.hbox(xa, xb, 0, D, -.3, zf)
        for fr in (FR, k["FB"]):                                               # one step in front and one behind
            for i in range(3): bx(b, fr, xa - .02 + (xb - xa + .04) * i / 3 + .003, xa - .02 + (xb - xa + .04) * (i + 1) / 3 - .003, -.30, zf / 2, .03, .42, LIME, ctx.sd("st"), moss=.3, wet=.15, **HW)
            ctx.hull(fr, xa, xb, -.3, zf / 2, 0, .42); s = site(ctx, L, lambda x, y: 0., fr); s("mooring_rings", at=[.38, L - .38], v=1.10, w=.045)
        for x, sg in ((xa, 1), (xb, -1)):                                      # channels for the flood boards, both sides of the passage
            for e in (.20, .34): bx(b, FR, *sorted((x - sg * .03, x + sg * .055)), zf, zf + 1.05, -e - .02, -e, IRON, ctx.sd("ch"), "v", r=.003, grime=.8)
    return archway(seed, L=4., D=1.2, xa=.85, zs=2.30, zc=4.05, guards=False, cap="roof", cover="slate", sill=False, extra=extra, note="Water gate between quay and lane. A stone sill 0.36 m high with one step on each side keeps out a spring tide, and iron channels in the passage take flood boards (none fitted). Slate roof, two mooring rings on each face. Clear opening 2.3 m wide, 1.94 m to the springing above the sill, 3.1 m at the crown.", view=dict(az=-60, ground_z=0.))

def market_quay(seed):
    """Market hall on a dock: floor 0.90 m above the quay, sheltered steps, louvred wind screen on the weather side."""
    zg = -.90
    def extra(ctx, k):
        b = ctx.b; W, D, ys, xo, xi = k["W"], k["D"], k["ys"], k["xo"], k["xi"]; n = 6; rise = .90 / n; tr = .30; run = (n - 1) * tr; w = 3.6; cx = W / 2; M3 = lambda *c: np.stack(c, 1).astype(float)
        stair(ctx, (np.array([cx + w / 2, -.12 - run, zg]), M3((0, 1, 0), (0, 0, 1), (1, 0, 0))), w, n - 1, rise, tr, "stone", True, rail=["in", "out"])
        yc, ws = (ys[1] + ys[2]) / 2, 1.9; stair(ctx, (np.array([W + .12 + run, yc + ws / 2, zg]), M3((-1, 0, 0), (0, 0, 1), (0, 1, 0))), ws, n - 1, rise, tr, "stone", True, rail=["in", "out"])
        for a, c in ((.62, cx - w / 2 - .03), (cx + w / 2 + .03, W - .62)): railing(ctx, (a, .10, 0), (c, .10, 0), 1.0, "cross")
        for a, c in zip((.62, xi[0] + .16, xi[1] + .16), (xi[0] - .16, xi[1] - .16, W - .62)): railing(ctx, (a, D - .10, 0), (c, D - .10, 0), 1.0, "cross")
        for i, (y0, y1) in enumerate(zip(ys[:-1], ys[1:])):
            if i != 1: railing(ctx, (W - .10, y0 + .36, 0), (W - .10, y1 - .36, 0), 1.0, "cross")
            else: [railing(ctx, (W - .10, a, 0), (W - .10, c, 0), 1.0, "cross") for a, c in ((y0 + .30, yc - ws / 2 - .03), (yc + ws / 2 + .03, y1 - .30))]
            x, a, c = xo[0], y0 + .135, y1 - .135; a2, c2 = y0 + .34, y1 - .34; m = int(round((c2 - a2) / .19)); e = np.linspace(a2, c2, m + 1)          # weather side: boards below, fixed louvres above
            [strut(b, (x + .012 * (j % 2), (p + q) / 2, .06), (x + .012 * (j % 2), (p + q) / 2, 1.02), q - p - .006, .024, TIMBER, ctx.sd("wb"), up=(1, 0, 0), r=.004, grime=.45, wet=.05) for j, (p, q) in enumerate(zip(e[:-1], e[1:]))]
            for z, h, p, q in ((.10, .09, a2, c2), (1.07, .10, a, c), (2.86, .10, a, c)): strut(b, (x + .05 * (z < 1), p, z), (x + .05 * (z < 1), q, z), .07, h, TIMBER, ctx.sd("wr"), r=.006, grime=.4)
            for y in np.linspace(a, c, 3): strut(b, (x, y + (.03 if y == a else -.03 if y == c else 0), 1.11), (x, y + (.03 if y == a else -.03 if y == c else 0), 2.81), .06, .05, TIMBER, ctx.sd("wp"), up=(1, 0, 0), r=.005, grime=.4)
            [strut(b, (x, a + .004, z), (x, c - .004, z), .175, .020, TIMBER if (i * 7 + j) % 9 else TIMBER_NEW, ctx.sd("wl"), up=(-.66, 0, .75), r=.003, grime=.35, wet=.05) for j, z in enumerate(np.linspace(1.22, 2.72, 12))]; ctx.hbox(x - .08, x + .08, a, c, 0, 2.92)
        zp = 2.45; x0, x1, yp = xi[0], xi[1], -1.62; roof(ctx, x0 - .10, x1 + .10, yp - .12, .30, zp + .10, dict(style="shed", cover="slate", pitch_deg=20, eave=.28, verge=.22, open_rafters=True, downpipes=False, low="S"), ("N",))          # porch over the steps
        strut(b, (x0 - .10, yp, zp), (x1 + .10, yp, zp), .16, .18, TIMBER, ctx.sd("pl"), r=.010, grime=.4); up = zp + (.28 - yp) * math.tan(math.radians(20)) - .02; strut(b, (x0 - .10, .25, up - .02), (x1 + .10, .25, up - .02), .10, .18, TIMBER, ctx.sd("lg"), r=.010, grime=.4)
        for x in (x0, x1):
            hew(b, (.42, .42, .50), (x, yp, zg + .10), I3, LIME, ctx.sd("pf"), r=.016, amp=.004, moss=.3, grime=.3); strut(b, (x, yp, zg + .34), (x, yp, zp - .09), .17, .17, TIMBER, ctx.sd("pp"), up=(0, 1, 0), r=.012, grime=.45); s_ = 1 if x == x0 else -1; strut(b, (x + s_ * .06, yp, zp - .72), (x + s_ * .62, yp, zp - .10), .09, .11, TIMBER, ctx.sd("pb"), up=(0, 1, 0), r=.008, grime=.4); ctx.hbox(x - .21, x + .21, yp - .21, yp + .21, zg - .2, zp)
        fw = frame((0, D, 0), (0, -1, 0)); s = site(ctx, D, lambda x, y=0.: zg, fw); s("mooring_rings", at=[2.2, 6.0, 9.8], v=-.42, w=.10)
        for side, (f, l) in dict(S=(FR, W), W=(fw, D), E=(frame((W, 0, 0), (0, 1, 0)), D)).items():                                             # slate damp course under the coping
            e = np.linspace(.04, l - .04, int(l / .55)); [bx(b, f, p + .002, q - .002, -.245, -.215, -.10, .125 + .008 * (j % 3), SLATE, ctx.sd("dc"), r=.003, jit=.002, wet=.2, grime=.4) for j, (p, q) in enumerate(zip(e[:-1], e[1:])) if not (side == "S" and cx - w / 2 - .02 < (p + q) / 2 < cx + w / 2 + .02 or side == "E" and abs((p + q) / 2 - yc) < ws / 2 + .02)]
    return market_hall(seed, W=12., D=12., na0=3.6, nb=5, pitch=34, pu=(1.6,), cover="slate", gf=lambda y: zg, extra=extra, conns=[("stair_front", (6., -1.62, zg), (0, -1, 0)), ("stair_side", (13.62, 4.6, zg), (1, 0, 0))], view=dict(az=-118, ground_z=zg), note="Market hall on the quay: floor 0.90 m above the paving on a coursed platform with a slate damp course, front steps 3.6 m wide under their own porch roof, side steps for porters. The weather side (-X) is closed with boards and fixed louvres against spray; the other sides stay open behind rails. Mooring rings, louvred lantern, slate roof. No stalls included.")
