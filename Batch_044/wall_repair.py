"""Wall panels, corners, arcade bay, gateway and market hall after long use: walled-up openings, new stones, brick patches, sistered timbers, ties and shores."""
from wall_hill import *

def cross_plate(ctx, fr, u, v, w=.018, r=.24):
    """Cross-shaped end plate of an iron tie rod."""
    O, R = fr; P = lambda *q: O + R @ np.array(q, float)
    for a in (math.pi / 4, -math.pi / 4): d = np.array([math.cos(a), math.sin(a)]) * r; e = w + (a < 0) * .004; strut(ctx.b, P(u - d[0], v - d[1], e), P(u + d[0], v + d[1], e), .06, .022, IRON, ctx.sd("tp"), up=R[:, 2], r=.004, grime=.7)
    blob(ctx.b, P(u, v, w + .017), (.04, .04, .04), IRON, ctx.sd("tn"), 2, amp=.05)
def brick_sheet(ctx, fr, u0, u1, v0, v1, w, seed, holes=(), top=None, mat=BRICK_NEW, bed=PLASTER_NEW, ch=.075, seg=None, inset=0.):
    """Running-bond brickwork with rectangular openings under an optional curved head. seg = longest piece of the mortar bed (for walls that are bent afterwards). inset = the mortar ends that much behind the brick ends."""
    b = ctx.b; r = np.random.default_rng(seed); n = max(1, int(round((v1 - v0) / ch))); ch = (v1 - v0) / n; bl = .222
    for k in range(n):
        z = v0 + k * ch; e0, e1 = u0, u1
        if top is not None:
            xs = np.linspace(u0, u1, 81); ok = xs[np.array([top(x) for x in xs]) > z + ch - .004]
            if len(ok) < 3: continue
            e0, e1 = ok[0], ok[-1]
        parts = [(e0, e1)]
        for a_, c_, d_, e_ in holes:
            if d_ < z + ch / 2 < e_: parts = [q for a, c in parts for q in ((a, min(c, a_)), (max(a, c_), c)) if q[1] - q[0] > .03]
        for a_, c_ in parts:
            m = max(1, int(math.ceil((c_ - a_) / seg))) if seg else 1; [bx(b, fr, a_ + inset + (c_ - a_ - 2 * inset) * i / m, a_ + inset + (c_ - a_ - 2 * inset) * (i + 1) / m, z, z + ch, w - .10, w - .006, bed, ctx.sd("bb"), r=0, grime=.35, shade=.5) for i in range(m)]; x = u0 - (bl / 2 if k % 2 else 0)
            while x < c_ - .02:
                a, c = max(x, a_), min(x + bl, c_); x += bl
                if c - a > .035: bx(b, fr, a + .005, c - .005, z + .005, z + ch - .005, w - .08, w + r.uniform(-.002, .004), mat, ctx.sd("bk"), r=.005, jit=.002, grime=.25 + .3 * r.random())
def closed(ctx, o, fill="brick", old=True, t=T_):
    """Walled-up opening in a rough stone wall whose jambs are already dressed."""
    blocked(ctx, FR, dict(o, type="blocked", sill=o["z0"], fill=fill, old=old), "rubble", None, "none"); bx(ctx.b, FR, o["x0"] - .01, o["x1"] + .01, o["z0"] - .01, o["z1"] + .01, -t + .012, -.13, PLASTER, 7, r=0, grime=.6)
def collar(ctx, x, y, z, s, h=.05):
    """Iron strap round a square post."""
    b = ctx.b; [box(b, q, (x + dx, y + dy, z), I3, IRON, ctx.sd("co"), r=.003, grime=.8) for q, dx, dy in (((s + .02, .010, h), 0, -s / 2 - .004), ((s + .02, .010, h), 0, s / 2 + .004), ((.010, s + .02, h), -s / 2 - .004, 0), ((.010, s + .02, h), s / 2 + .004, 0))]; box(b, (.05, .035, h + .012), (x + s / 2 - .05, y - s / 2 - .024, z), I3, IRON, ctx.sd("cn"), r=.003, grime=.8)

def limestone_repaired(seed):
    ctx = Ctx(seed); b, L, H = ctx.b, 4., 3.; s = site(ctx, L, lambda x, y=0.: -.15); d = dict(type="door", x0=2.42, x1=3.46, z0=0., z1=2.16, id="door"); w = win_(.72, 1.52, .98, 2.10); lo = -.55; H_ = [(d["x0"], d["x1"], -.01, d["z1"]), (w["x0"], w["x1"], w["z0"], w["z1"])]
    core_boxes(ctx, L, 0, H, H_, -.285, -.022); bp, sp = (1.98, 3.84, 2.50, 3.), (.60, 1.50, .34, .84); rects = [(-1, 5, -1, .338), (bp[0] - .05, bp[1] + .05, bp[2], 9), (sp[0] - .05, sp[1] + .05, sp[2], sp[3])] + dress(ctx, d, False, lintel=.33, new=True) + dress(ctx, w); rubble_face(ctx, L, H, rects, seed); leafed(ctx, d, T_, P_RED); closed(ctx, w)
    s("patch", kind="brick", u=bp[0], v=bp[2] + .002, w=bp[1] - bp[0], h=bp[3] - bp[2] - .004, w0=-.012); s("patch", kind="stone", u=sp[0], v=sp[2] + .002, w=sp[1] - sp[0], h=sp[3] - sp[2] - .004, w0=-.008)
    s("crack", pts=[(1.72, .42), (1.86, .95), (1.74, 1.45), (1.98, 1.95), (1.80, 2.44)], w0=.012, width=.05); cross_plate(ctx, FR, .42, 2.62, .030); cross_plate(ctx, FR, 1.60, 2.62, .030)
    footing(ctx, L, lo, [(d["x0"] - .01, d["x1"] + .01)]); s("patch", kind="stone", u=1.55, v=-.12, w=.80, h=.40, w0=.030); surf(ctx, BACK(L, T_), 0, L, 0, H, mir(L, H_[:1]), RUBBLE, 0., .5, weather(L, seed % 991))
    return fin(ctx, L, lo, s, doors=[d], notes="Panel after several repairs: the window is walled up in brick, the wall head over the door was rebuilt in new brick on a new lintel, fresh squared stones fill the wall under it and the settlement crack is filled with lime and stapled. Two cross plates mark the tie rods of the floor above. The door stands open and can be walked through.", view=dict(az=-64, ground_z=-.15))
def plaster_repaired(seed):
    ctx = Ctx(seed); b, L, H = ctx.b, 4., 3.; s = site(ctx, L, lambda x, y=0.: -.15); w = win_(2.55, 3.35, .95, 2.15, leaves=2, cols=1, rows=3); od = dict(type="panel", x0=.62, x1=1.66, z0=0., z1=2.18); sw = win_(.86, 1.42, 1.10, 1.92, leaves=1, cols=2, rows=2); lo = -.55; B1, B2 = dict(u=1.92, v=.42, w=.56, h=.92), dict(u=3.34, v=2.12, w=.50, h=.66); hole = lambda q: (q["u"], q["u"] + q["w"], q["v"], q["v"] + q["h"])
    wall(ctx, FR, L, 0, H, "plaster", [w], T_, 0, 0, PLASTER, W_ROSE, -.15, 99., None, step=.2, hulls=False, skin=[(od["x0"], od["x1"], 0., od["z1"]), hole(B1), hole(B2)]); core_boxes(ctx, L, 0, H, [(w["x0"], w["x1"], w["z0"], w["z1"]), (sw["x0"], sw["x1"], sw["z0"], sw["z1"])], -.285, -.125)
    surround(ctx, FR, w, "stone"); window(ctx, FR, w, P_CREAM, .15); shutters(ctx, FR, w, "louver", P_GREEN, .045)
    reveal(ctx, FR, od, .075, PLASTER, inner=False, floor=False); surround(ctx, FR, od, "stone", sill=False); q = (FR[0] - FR[1][:, 2] * .06, FR[1]); surf(ctx, q, od["x0"], od["x1"], 0, od["z1"], [(sw["x0"], sw["x1"], sw["z0"], sw["z1"])], RUBBLE, .012, .12, lambda P_: np.broadcast_to([.05, .05, .5, .5], (len(P_), 4)), ends=False); reveal(ctx, q, sw, T_ - .06, LIME); window(ctx, q, sw, P_GREEN, .10); bx(b, q, sw["x0"] - .10, sw["x1"] + .10, sw["z1"], sw["z1"] + .15, -.10, .030, TIMBER_NEW, ctx.sd("ol"), r=.008, jit=.003, grime=.3); bx(b, q, sw["x0"] - .06, sw["x1"] + .06, sw["z0"] - .09, sw["z0"] + .006, -.10, .070, LIME_NEW, ctx.sd("os"), **HW)
    s("bare", **B1); s("bare", mat="stone", **B2); s("patch", kind="lime", u=1.76, v=2.02, w=.62, h=.70); s("patch", kind="lime", u=.14, v=.44, w=.40, h=.62, mat="white"); s("crack", pts=[(2.42, .40), (2.36, .66), (2.50, .90)], staples=False, width=.03); s("crack", pts=[(1.78, 2.95), (1.92, 2.62), (1.74, 2.30), (1.90, 2.05)], width=.045)
    [cross_plate(ctx, FR, u, 2.68) for u in (.40, 2.42)]; footing(ctx, L, lo); s("patch", kind="stone", u=2.60, v=-.12, w=1.0, h=.40, w0=.030)
    return fin(ctx, L, lo, s, what="plaster face", caps=.135, notes="Plaster panel after several repairs: an old doorway was walled up with rubble around a small window, plaster has fallen in two places down to the brick and the stone, fresh lime patches, filled cracks, two cross plates of tie rods and new stones in the base. No way through.", view=dict(az=-64, ground_z=-.15))
def frame_repaired(seed):
    ctx = Ctx(seed); b, L, H, t = ctx.b, 4., 3., .20; s = site(ctx, L, lambda x, y=0.: -.15); d = dict(type="door", x0=1.12, x1=2.18, z0=0., z1=2.18, id="door"); w = win_(2.92, 3.62, 1.36, 2.36, leaves=2, cols=1, rows=3); H_ = [(d["x0"], d["x1"], -.01, d["z1"]), (w["x0"], w["x1"], w["z0"], w["z1"])]; nog = (2.32, 3.86, .20, 1.22); lo = -.55
    surf(ctx, FR, 0, L, 0, H, H_ + [nog, (.14, .98, .20, 1.30)], PLASTER, .008, .20, weather(L, seed % 991, 0, .08, .06, .32, .5), -.036)
    frame_parts(ctx, L, H, t, seed, H_, [(0, 1.06, 0.), (2.24, 3.02, 0.), (3.02, L, 0., TIMBER_NEW)], [(0, .24, 0.), (L, .24, 0., TIMBER), (1.054, .138, -.2, TIMBER_NEW), (2.246, .138, -.2), (2.8615, .123, 1.2), (3.6785, .123, 0., TIMBER_NEW)], [(1.12, 2.18, 2.24), (.12, .98, 1.34), (2.32, 3.88, 1.28, TIMBER_NEW), (2.92, 3.62, 2.42)], [((.94, 1.46), (.20, 2.70), .05, .11)])
    reveal(ctx, FR, d, t, TIMBER, floor=False); door(ctx, FR, d, t, P_BLUE); reveal(ctx, FR, w, t, TIMBER); window(ctx, FR, w, P_GREEN, .07)
    brick_sheet(ctx, FR, nog[0] - .01, nog[1] + .02, .20, 1.22, -.022, ctx.sd("ng"), [(3.62, 3.74, 0, 9)], mat=BRICKFACE, bed=PLASTER); bx(b, FR, .10, 1.0, .20, 1.30, -.10, -.045, PLASTER, 7, r=0, grime=.6); s("patch", kind="boards", u=.13, v=.24, w=.86, h=.99, w0=-.030)
    for u, v in ((3.10, .10), (2.94, .10)): bx(b, FR, u - .025, u + .025, .0, .205, .012, .024, IRON, ctx.sd("sb"), "v", r=.003, grime=.8); [bx(b, FR, u - .012, u + .012, z - .012, z + .012, .02, .036, IRON, 1, r=0, grime=.9) for z in (.045, .16)]
    bx(b, FR, 2.33, 2.44, .205, 1.95, -.05, .030, TIMBER_NEW, ctx.sd("sis"), "v", r=.008, jit=.003, grime=.3); [bx(b, FR, 2.17, 2.46, z - .022, z + .022, .010, .040, IRON, ctx.sd("sib"), r=.003, grime=.8) for z in (.45, 1.05, 1.72)]          # splint bolted beside a split door post
    s("patch", kind="lime", u=.30, v=1.72, w=.52, h=.55, w0=-.036); footing(ctx, L, lo, [(d["x0"] - .01, d["x1"] + .01)], t, top=-.004); s("patch", kind="stone", u=2.9, v=-.40, w=1.0, h=.38, w0=.030)
    return fin(ctx, L, lo, s, t=t, what="face of the posts", doors=[d], caps=.06, notes="Timber-framed panel with replaced members: new door post, new end of the sill beam scarfed on with iron straps, a splint bolted to the split post, one panel closed with bricks and one with boards. The door stands open and can be walked through.", view=dict(az=-66, ground_z=-.15))
def foundation_repaired(seed):
    ctx = Ctx(seed); b, L = ctx.b, 4.; zt, zb = -.09, -1.29; n = 15; s = site(ctx, L, lambda x, y=0.: -.95); ST, NB, HO = (2.36, 3.30, -.92, -.40), (.55, 1.52, -.78, -.24), (1.86, 2.14, -.66, -.40)
    core_boxes(ctx, L, zb, zt, [HO], -.325, -.016, GRIT); bricks(ctx, L, zb, zt, n, seed, [(a, c, d - .002, e + .002) for a, c, d, e in (ST, NB, HO)]); s("patch", kind="stone", u=ST[0] + .004, v=ST[2], w=ST[1] - ST[0] - .008, h=ST[3] - ST[2], w0=-.006); s("patch", kind="brick", u=NB[0], v=NB[2], w=NB[1] - NB[0], h=NB[3] - NB[2], w0=-.016)
    a, c, d_, e = HO; bx(b, FR, a - .002, c + .002, d_ - .002, e + .002, -.26, -.20, GRIT, 5, r=0, grime=1.); [bx(b, FR, *q, -.24, .012, LIME_NEW, ctx.sd("df"), gr, **HW) for q, gr in (((a, a + .05, d_ + .05, e - .05), "v"), ((c - .05, c, d_ + .05, e - .05), "v"), ((a, c, e - .05, e), "u"), ((a, c, d_, d_ + .05), "u"))]          # new drain with a clay spout
    tube(b, [(2.0, y, z) for y, z in ((.16, -.545), (-.04, -.555), (-.17, -.565))], .062, CLAY, 14, ctx.sd("sp"), grime=.5); tube(b, [(2.0, y, z) for y, z in ((.0, -.554), (-.1705, -.565))], .048, GRIT, 12, 1, grime=1., wet=.6)
    s("crack", pts=[(3.42, -.14), (3.56, -.36), (3.46, -.58), (3.66, -.84)], w0=.002, width=.04); [cross_plate(ctx, FR, u, -.34, .016, .19) for u in (.28, 3.80)]
    for u, dp in ((3.62, .42),):                                               # buttress set against the bulge
        for i in range(4): z0, z1 = -1.29 + (.92) * i / 4, -1.29 + (.92) * (i + 1) / 4; bx(b, FR, u - .26 + .01 * (i % 2), u + .26 - .01 * (i % 2), z0 + .003, z1 - .003, -.05, dp * (1 - .10 * i), LIME_NEW if i > 1 else LIME, ctx.sd("bt"), moss=.2 if i == 0 else .03, **HW)
        prism(b, [(-.05, 0), (dp * .72, 0), (-.05, .26)], (np.array([u - .25, 0, -.37]), np.stack([(0, -1, 0), (0, 0, 1), (-1, 0, 0)], 1).astype(float)), .50, LIME_NEW, ctx.sd("bw"), grime=.3); ctx.hull(FR, u - .26, u + .26, zb, -.20, 0, dp)
    foundation_top(ctx, L, seed, zt, zb); surf(ctx, BACK(L, .33), 0, L, zb, zt, [], BRICK, 0., .5, weather(L, 79, zb, .4, .3, .3)); d = found_res(ctx, L, zb, notes="Brick foundation with a stone patch, a patch of new bricks toothed into the old bond, a new drain with a clay spout, a stapled crack, two cross plates and a buttress against the bulge at the far end. Under 0001 to 0003 and 2501 to 2503.", view=dict(az=-64, ground_z=-.95)); return d
def corner_repaired(seed, R0=2.):
    L_ = R0 * math.pi / 2; hp, ht = .36, .18; h = (3. - hp - ht) / 8; PB = (.16, L_ * .36 - .31 - .004, hp + 1 * h, hp + 5 * h); PS = (2.42, 3.02, hp + 0 * h, hp + 3 * h)
    def fill(ctx, o): brick_sheet(ctx, FR, o["x0"], o["x1"], o["z0"], o["z1"], -.075, ctx.sd("bf"), mat=BRICKFACE, bed=PLASTER, seg=.12)
    def pre(ctx, L, W):
        b = ctx.b; r = np.random.default_rng(ctx.sd("pr")); brick_sheet(ctx, FR, PB[0] - .005, PB[1] + .005, PB[2], PB[3], .012, ctx.sd("pb"), seg=.12); k = 3
        for j in range(k):
            z0, z1 = PS[2] + (PS[3] - PS[2]) * j / k, PS[2] + (PS[3] - PS[2]) * (j + 1) / k; xs = np.array([PS[0], PS[0] + (.24 if j % 2 else .36), PS[1]])
            for a, c in zip(xs[:-1], xs[1:]): stone(b, inset_poly(rect(a, c, z0, z1), .004), FR, .012 + r.uniform(-.003, .004), .16, LIME_NEW, ctx.sd("ns"), .075, rr=.012, dome=.004, amp=.003, chips=.006, corner=.012, grime=.18)
        for z in (.52, 2.70):                                                  # iron bands round the corner, bolted at the ends
            m = 24; [bx(b, FR, .10 + (L - .20) * i / m - .002, .10 + (L - .20) * (i + 1) / m + .002, z - .035, z + .035, .024, .036 + .0004 * (i % 2), IRON, 11, r=0, grime=.75) for i in range(m)]; [(bx(b, FR, u - .06, u + .06, z - .06, z + .06, .02, .046, IRON, ctx.sd("bp"), r=.004, grime=.8), bx(b, FR, u - .02, u + .02, z - .02, z + .02, .04, .066, IRON, ctx.sd("bn"), r=.004, grime=.85)) for u in (.14, L * .5, L - .14)]
        SITE["crack"](ctx, dict(side="S", pts=[(1.32, .60), (1.44, .98), (1.34, 1.42), (1.52, 1.86), (1.40, 2.34), (1.55, 2.62)], w0=.006, width=.04), FR, L, None, None, None, None, None)
    return round_corner(seed, R0, wins=((.36, .62), (.68, .62)), guard=True, mats=P_CREAM, pre=pre, skip=[(PB[0], PB[1], PB[2], PB[3]), (PS[0], PS[1], PS[2], PS[3])], blind={0: fill}, view=dict(az=-52, ground_z=0.), notes="Quarter-round corner with repairs: one of the two windows is walled up in brick, a patch of new bricks and new dressed stones replace broken ashlar, a stapled crack between the windows and two iron bands hold the curve. Same size and joints as 0005; joins 0001 and 2501. The outgoing wall is turned +90 degrees (Blender) and placed at (2, 2).")
def chamfer_repaired(seed):
    bl = lambda x0, x1, z0, z1, **k: dict(type="blocked", x0=x0, x1=x1, z0=z0, z1=z1, sill=z0 % 3., **k)
    W = dict(S=([bl(.40, 1.56, .62, 2.30, fill="brick")], [win_(.55, 1.35, 4.0, 5.15, shut=False)]), C=([dict(type="door", x0=.86, x1=1.968, z0=0., z1=2.24)], [win_(1.0, 1.83, 4.0, 5.15, shut=False)]), E=([win_(.65, 1.45, .98, 2.14, shut=False)], [bl(.60, 1.40, 4.0, 5.15, fill="boards")]))
    def extra(ctx, walls, P):
        (fs, LS), (fc, LC), (fe, LE) = walls; g = lambda x, y=0.: -.15; s, c, e = (site(ctx, l, g, f) for f, l in walls); s("patch", kind="stone", u=.02, v=.42, w=.34, h=1.10, w0=.004); s("prior_lintel", u0=.24, u1=1.70, v=2.62); e("patch", kind="brick", u=1.50, v=.50, w=.42, h=1.72, w0=.004); c("crack", pts=[(.46, .55), (.58, 1.05), (.44, 1.55), (.62, 2.10), (.50, 2.60)], w0=.012, width=.045)
        for k, (f, l) in enumerate(walls): site(ctx, l, g, f)("strap", v=2.80, w=.030); cross_plate(ctx, f, l * (.5 if k != 1 else .22), 3.24, .05, .19)
        e("props", at=[1.05], v=4.55, dep=1.9)
    return chamfered_corner(seed, ((0, 0), (2., 0), (4., 2.), (4., 4.)), W, (("rubble", None), ("frame", PLASTER)), None, P_BLUE, 2.62, extra=extra, notes="Two-storey street corner after a long life: the shop window is walled up in brick under its old beam, the upper storey was rebuilt as a timber frame, one window is boarded, an iron band with cross plates ties the wall head and a raking shore holds the side street face. The corner door stands open.", view=dict(az=-45, ground_z=-.15))
def arcade_repaired(seed):
    def extra(ctx, o, f2):
        b = ctx.b; x0, x1 = o["x0"], o["x1"]; sp, rise = o["z1"] - o["arch"], o["arch"]; tp = lambda u: float(arch_z(np.array(np.clip(u, x0 + 1e-6, x1 - 1e-6)), x0, x1, sp, rise)); d = dict(type="door", x0=.86, x1=1.88, z0=0., z1=2.06, id="door"); w = win_(2.38, 3.10, 1.12, 1.98, leaves=2, cols=1, rows=2); q = (FR[0] - FR[1][:, 2] * .15, FR[1]); HO = [(d["x0"], d["x1"], -.01, d["z1"]), (w["x0"], w["x1"], w["z0"], w["z1"])]
        xs = np.unique(np.round(np.r_[np.linspace(x0, x1, 17), d["x0"], d["x1"], w["x0"], w["x1"]], 5)); O, R = q
        for a, c in zip(xs[:-1], xs[1:]):                                      # backing of the infill, open at door and window
            m = (a + c) / 2; za, zc = tp(a) + .02, tp(c) + .02; h = next((h for h in HO if h[0] < m < h[1]), None); ia, ic = (.003 * any(abs(e - h_[1 - k]) < 1e-4 for h_ in HO) * (h is None) for k, e in enumerate((a, c)))          # the backing ends 3 mm behind the lining of door and window
            for lo, flat in (([(0., None)] if h is None else [(0., h[2] - .003), (h[3] + .003, None)])):
                if flat is not None and flat - lo < .05: continue
                y0, y1 = (za, zc) if flat is None else (flat, flat); prism(b, np.array([(a + ia - (.02 if a == x0 else 0), lo), (c - ic + (.02 if c == x1 else 0), lo), (c - ic + (.02 if c == x1 else 0), y1), (a + ia - (.02 if a == x0 else 0), y0)]), (O - R[:, 2] * .02, R), .16, PLASTER, 7, grime=.45)
            top = min(tp(a), tp(c)); [ctx.hull(q, a, c, p0, p1, -.18, .0) for p0, p1 in ([(0, top)] if h is None else [(h[3], top)] + ([(0, h[2])] if h[2] > .05 else []))]
        brick_sheet(ctx, q, x0 + .004, x1 - .004, .002, sp + rise, 0., ctx.sd("ai"), HO, tp, BRICKFACE, PLASTER, inset=.003); reveal(ctx, q, d, .18, TIMBER, floor=False); door(ctx, q, d, .18, P_GREEN); reveal(ctx, q, w, .18, PLASTER); window(ctx, q, w, P_CREAM, .08); s = site(ctx, 4., lambda x, y=0.: -.15)
        for o_ in (d, w): bx(b, q, o_["x0"] - .16, o_["x1"] + .16, o_["z1"], o_["z1"] + .15, -.10, .022, TIMBER, ctx.sd("ln"), r=.010, jit=.004, grime=.6)
        bx(b, q, w["x0"] - .08, w["x1"] + .08, w["z0"] - .09, w["z0"] + .006, -.08, .075, LIME_NEW, ctx.sd("ws"), **HW); s("crack", pts=[(2.02, 3.44), (2.16, 3.30), (2.06, 3.16)], staples=False, width=.03); s("crack", pts=[(.30, 3.52), (.44, 3.24), (.32, 2.96), (.46, 2.62)], width=.04, w0=.004); s("patch", kind="lime", u=3.38, v=2.72, w=.52, h=.72); [cross_plate(ctx, FR, u, 3.40, .02, .13) for u in (1.0, 3.0)]
        for x in (2.45, 3.35): strut(b, (x, 1.25, .06), (x, 1.25, 3.30), .14, .14, TIMBER_NEW, ctx.sd("sh"), up=(0, 1, 0), r=.010, grime=.3); box(b, (.34, .24, .055), (x, 1.25, .028), I3, TIMBER_NEW, ctx.sd("sp"), r=.006, grime=.3); ctx.hbox(x - .08, x + .08, 1.17, 1.33, 0, 3.4)
        strut(b, (2.10, 1.25, 3.37), (3.70, 1.25, 3.37), .16, .14, TIMBER_NEW, ctx.sd("nd"), r=.010, grime=.3); [strut(b, (x + sg * .07, 1.25, 2.75), (x + sg * .45, 1.25, 3.29), .08, .10, TIMBER_NEW, ctx.sd("nk"), up=(0, 1, 0), r=.008, grime=.3) for x, sg in ((2.45, 1), (3.35, -1))]
    return arcade_bay(seed, extra=extra, bench=False, view=dict(az=-64, ground_z=-.15), module_note="Arcade bay that was closed later: the arch is filled with brick around a door and a small window, so the passage behind serves as a store. Stapled cracks, fresh plaster and two tie-rod plates on the face; inside, a new timber frame shores the sagging joists. Same length, depth and height as 0017; the door stands open.")
def archway_repaired(seed):
    L, D, xa, zs = 4., 1.0, .80, 2.0
    def extra(ctx, k):
        b = ctx.b; z0, z1 = .325, zs - .34; core = .012; bx(b, F0, core, xa - core, z0, z1, -D + core, -core, PLASTER, 7, r=0, grime=.5)          # left pier rebuilt in brick
        for f, l in ((FR, xa), (frame((xa, 0, 0), (1, 0, 0)), D), (frame((xa, D, 0), (0, 1, 0)), xa), (frame((0, D, 0), (-1, 0, 0)), D)): brick_sheet(ctx, f, .003, l - .003, z0, z1, .003, ctx.sd("pier"), inset=.008)
        s = site(ctx, L, lambda x, y=0.: 0.); y, z = D * .5, zs + .16; tube(b, [(-.05, y, z), (L + .05, y, z)], .016, IRON, 8, ctx.sd("rod"), grime=.7); [box(b, (.10, .055, .055), (L / 2 + e, y, z), I3, IRON, ctx.sd("tb"), r=.004, grime=.8) for e in (-.12, .12)]; [tube(b, [(L / 2 - .12, y + e, z), (L / 2 + .12, y + e, z)], .009, IRON, 6, ctx.sd("tb"), grime=.8) for e in (-.022, .022)]
        [cross_plate(ctx, frame((x, y, z), (sg, 0, 0)), 0., 0., .012, .20) for x, sg in ((-.0, -1), (L, 1))]; cx, Ra = L / 2, k["Ra"]
        for a in (1.02, 1.26, 2.30): n = np.array([math.cos(a), math.sin(a)]); t = np.array([-n[1], n[0]]); c = np.array([cx, zs]) + n * (Ra + .19); p = [np.array([*(c + t * e), 0.]) for e in (-.13, .13)]; strut(b, FR[1] @ (p[0] + (0, 0, .040)), FR[1] @ (p[1] + (0, 0, .040)), .024, .016, IRON, ctx.sd("st"), up=(0, -1, 0), r=.003, grime=.8); [strut(b, FR[1] @ (q + (0, 0, -.02)), FR[1] @ (q + (0, 0, .046)), .024, .024, IRON, ctx.sd("sq"), up=(0, 0, 1), r=.003, grime=.8) for q in p]
        s("crack", pts=[(3.40, 2.30), (3.52, 2.75), (3.38, 3.20), (3.56, 3.72)], w0=.010, width=.04); s("patch", kind="stone", u=3.32, v=.40, w=.60, h=.78, w0=.004); b2 = (np.array([L, D, 0]), k["FB"][1]); site(ctx, L, lambda x, y=0.: 0., b2)("patch", kind="stone", u=.42, v=2.42, w=.62, h=.60, w0=.004)
    return archway(seed, L=L, D=D, xa=xa, zs=zs, zc=4.10, guards=False, cap="coping", extra=extra, stone_piers=(False, True), new_v=(3, 4, 11), new_c=(0, 3), note="Gateway after a collapse of its left pier: rebuilt in brick between the old base and springing stones, three arch stones and two coping lengths cut anew, stapled joints, an iron tie rod with a turnbuckle across the opening at z = 2.16. Clear opening 2.4 m wide, 2.1 m under the rod.", view=dict(az=-62, ground_z=0.))
def market_repaired(seed):
    W, D, na0_ = 12., 14., 3.7; ys = np.linspace(.40, D - .40, 5)
    def extra(ctx, k):
        b = ctx.b; xo, xi, ys, zt = k["xo"], k["xi"], k["ys"], k["zt"]; fw = frame((0, D, 0), (-1, 0, 0)); s = site(ctx, D, lambda x, y=0.: -.15, fw)
        a, c = D - ys[4] + .34, D - ys[3] - .34; q = (fw[0] - fw[1][:, 2] * (xo[0] - .12), fw[1]); bx(b, q, a + .012, c - .012, .0, 1.234, -.208, -.012, PLASTER, 7, r=0, grime=.5); brick_sheet(ctx, q, a, c, .002, 1.24, 0., ctx.sd("bw")); q2 = frame((xo[0] + .12 - .02, D - c, 0), (1, 0, 0)); brick_sheet(ctx, q2, 0, c - a, .002, 1.24, .0, ctx.sd("bw")); ctx.hull(q, a, c, 0, 1.3, -.24, 0)
        m = 4; [bx(b, q, a + (c - a) * i / m + .003, a + (c - a) * (i + 1) / m - .003, 1.24, 1.33, -.27, .035, LIME_NEW, ctx.sd("bc"), **HW) for i in range(m)]          # one bay closed with a low brick wall
        for x, y, z in ((xo[1], ys[1], 1.55), (xo[1], ys[1], 2.35), (xi[0], ys[2], 1.2), (xi[0], ys[2], 1.9)): collar(ctx, x, y, z, .265 if x == xo[1] else .245)
        for x, y, h in ((na0_ * .5 + .1, ys[1], zt - .235), (W - na0_ * .5 - .2, ys[3], zt - .235)): strut(b, (x, y, .055), (x, y, h), .16, .16, TIMBER_NEW, ctx.sd("sh"), up=(0, 1, 0), r=.012, grime=.3); box(b, (.46, .30, .055), (x, y, .028), I3, TIMBER_NEW, ctx.sd("so"), r=.006, grime=.3); [strut(b, (x - .10, y + e, .068 + e * .05), (x + .10, y + e, .068 - e * .05), .05, .03, TIMBER, ctx.sd("we"), r=.003) for e in (-.11, .11)]; ctx.hbox(x - .08, x + .08, y - .08, y + .08, 0, h)          # shores under two tie beams
        [strut(b, (xi[0] + sg * .137, ys[2], 1.05), (xi[0] + sg * .137, ys[2], 2.05), .20, .030, TIMBER_NEW, ctx.sd("sp"), up=(1, 0, 0), r=.005, grime=.3) for sg in (-1, 1)]
        site(ctx, D, lambda x, y=0.: -.15, frame((xo[0] - .12, D, 0), (-1, 0, 0)))("props", at=[D - ys[1]], v=2.25, dep=1.25)          # raking shore against the outer face of the post
        for x, y in ((xi[1], ys[1]), (xi[1], ys[2])): hew(b, (.60, .60, .10), (x, y, .545), I3, LIME_NEW, ctx.sd("nc"), r=.012, amp=.003, grime=.2)
    return market_hall(seed, W=W, D=D, na0=na0_, nb=5, pitch=32, pu=(1.65,), cover="clay", extra=extra, fresh=[(.38, ys[2]), (W - .38, ys[3]), (W - na0_ + .08, ys[1])], new_tiles=[dict(x=[-1, 2.6], y=[2.0, 6.4], share=.85), dict(x=[8.4, 13], y=[8.2, 11.0], share=.6), dict(x=[4.0, 6.], y=[9.2, 13.5], share=.9)], view=dict(az=-122, ground_z=-.15), note="Market hall in use after many repairs: three new posts, splints and iron collars on a split one, two shores under the tie beams, a raking shore on the side street, one bay closed with a low brick wall and three areas of new roof tiles. Paving and grid as 0020.")
