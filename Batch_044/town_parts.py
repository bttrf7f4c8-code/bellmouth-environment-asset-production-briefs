"""Shared parts of the town architecture batches: weathering helpers, corner facade, arcade bay, archway and market hall. Taken over from Batch_005 and opened up for other sizes."""
from building_generator import *

FR = frame((0, 0, 0), (0, -1, 0))                         # street face: u = +x, v = up, w = towards the street
CAT = "Modular town architecture"
STYLES["core"] = (GRIT, .30, .0)

# ---------------------------------------------------------------- helpers
def around(P, L): a = P[:, 0] * 2 * math.pi / L; r = L / (2 * math.pi); return np.c_[r * np.cos(a), r * np.sin(a), P[:, 2]]
def weather(L, seed, foot=0., wet=.10, moss=.10, grime=.30, rise=.7):
    """Wear that repeats with the module, so neighbours match in tone at the joint."""
    def fn(P):
        Q = around(P, L); n = fbm3(Q * 1.6 + 3.1, seed, 3); s = noise3(Q * (5, 5, .5), seed + 1); z = P[:, 2] - foot; k = sstep(rise, 0, z + .35 * n)
        return np.clip(np.stack([wet * k, moss * k * (.5 + n), grime * (.55 + .8 * n) + .22 * k + .16 * np.clip(s, 0, 1), np.full(len(P), .52)], 1), 0, 1)
    return fn

def rubble_course(L, hs, lo, hi, seed, z0=0., wave=.022, slant=.035):
    """Uneven courses for rough walling: bed joints wander, perpends lean; first and last bed stay level so panels stack. Repeats with L."""
    r = np.random.default_rng(seed); zs = z0 + np.r_[0, np.cumsum(hs)]; n = len(hs); amp = np.r_[0, r.uniform(.5, 1, n - 1) * wave, 0]; ph = r.uniform(0, 6.28, (n + 1, 2)); bed = lambda k, x: zs[k] + amp[k] * (.6 * math.sin(2 * math.pi * x / L * 2 + ph[k, 0]) + .4 * math.sin(2 * math.pi * x / L * 5 + ph[k, 1])); out = []
    for k in range(n):
        ls = split_len(L, lo, hi, r); x = r.uniform(-.6, -.3) * ls[0]; xs = x + np.r_[0, np.cumsum(ls)]; of = r.uniform(-slant, slant, len(ls) + 1); of[-1] = of[0]
        for i in range(len(ls)):
            for d in ((0, L) if i == 0 else (0,)):        # the stone on the joint appears at both ends
                a, c = xs[i] + d, xs[i + 1] + d; out.append((np.array([(a, bed(k, a)), (c, bed(k, c)), (c + of[i + 1], bed(k + 1, c + of[i + 1])), (a + of[i], bed(k + 1, a + of[i]))]), key_seed(seed, k, i)))
    return out

def sweep(b, pts, w, h, side, mat=TIMBER, seed=0, grime=.45):
    """Rectangular section swept along a polyline (curved braces). side = constant width direction."""
    pts = np.asarray(pts, float); side = np.asarray(side, float); t = np.gradient(pts, axis=0); t /= np.linalg.norm(t, axis=1)[:, None]; up = np.cross(t, side); up /= np.linalg.norm(up, axis=1)[:, None]; n = len(pts); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]; r = np.random.default_rng(seed); o = r.random(2)
    q = [(-1, -1), (1, -1), (1, 1), (-1, 1)]; V = np.concatenate([pts + side * a * w / 2 + up * c * h / 2 for a, c in q]); per = np.r_[0, np.cumsum([w, h, w, h])]; F, U = [], []
    for k in range(4):
        j = (k + 1) % 4
        for i in range(n - 1): F.append((k * n + i, k * n + i + 1, j * n + i + 1, j * n + i)); U.append([(s[i], per[k]), (s[i + 1], per[k]), (s[i + 1], per[k + 1]), (s[i], per[k + 1])])
    F += [(0, n, 2 * n, 3 * n), (4 * n - 1, 3 * n - 1, 2 * n - 1, n - 1)]; U += [[(0, 0), (w, 0), (w, h), (0, h)]] * 2; F = np.array(F); U = np.array(U) / TILE_M[mat] + o
    f0 = F[0]; nn = np.cross(V[f0[1]] - V[f0[0]], V[f0[3]] - V[f0[0]])
    if nn @ (V[f0].mean(0) - (pts[0] + pts[1]) / 2) < 0: F, U = F[:, ::-1], U[:, ::-1]
    b.add(V, F, U, [.0, .0, grime, r.random()], mat)

def peg(ctx, fr, u, v, w): O, R = fr; tube(ctx.b, [R @ np.array([u, v, w - .02]) + O, R @ np.array([u, v, w + .012]) + O], .013, TIMBER, 7, ctx.sd("peg"), caps=True, grime=.8)
def guard_stone(ctx, x, y, z0, h=.62, r=.17): zz = np.array([-.25, 0, .10, h * .5, h * .85, h]); tube(ctx.b, [(x, y, z0 + z) for z in zz], np.array([1.12, 1.1, 1.0, .86, .72, .34]) * r, LIME, 14, ctx.sd("gs"), amp=.012, freq=5, grime=.55, moss=.15); ctx.hbox(x - r, x + r, y - r, y + r, z0 - .2, z0 + h * .9)
def slab(ctx, L, z0, z1, wb, wf, mat=PLASTER, over=-.002, grime=.62): bx(ctx.b, FR, -over, L + over, z0, z1, wb, wf, mat, 7, r=0, grime=grime, uv_off=(0, 0), shade=.5)
def ends(b, depth, x=(), y=(), z=(), skip=()):
    """Strips that close the slits between sheets and cores at the module borders."""
    n0 = len(b.F)
    for ax, vals in enumerate((x, y, z)):
        for v, sg in vals: p, n = np.zeros(3), np.zeros(3); p[ax], n[ax] = v, sg; close_ends(b, [(p, n)], depth, None, skip, n0)
def res(ctx, **k): calm(ctx.b); d = dict(buf=ctx.b, hulls=ctx.hulls, sharp=SHARP); d.update(k); return d
PV_WALL = dict(az=-66)

# ---------------------------------------------------------------- 0001-0004: straight wall kit, 4 m repeat
# ---------------------------------------------------------------- 0005 / 0006: corners
def turn_stone(ctx, C, dA, dB, nA, nB, z0, z1, la, lb, pr, mat=LIME):
    """One dressed stone wrapping an obtuse corner: plan pentagon extruded upwards."""
    la, lb = la - .004, lb - .004; m = pr / math.cos(math.acos(np.clip(nA @ nB, -1, 1)) / 2); bi = (nA + nB) / np.linalg.norm(nA + nB); P = np.array([C + dA * la + nA * pr, C + bi * m, C + dB * lb + nB * pr, C + dB * lb - nB * .14, C + dA * la - nA * .14]); P = P if poly_area(P) > 0 else P[::-1]; r = np.random.default_rng(ctx.sd("ts")); sd = ctx.sd("t2")
    prism(ctx.b, P, (np.array([0, 0, z1 - .004]), I3), z1 - z0 - .008, mat, sd, 0., grime=.4 + .25 * r.random())
    if mat == TIMBER: ctx.b.U[-1] = ctx.b.U[-1][..., ::-1].copy()             # grain runs up the post

def chamfered_corner(seed, P, W, styles, balcony=None, paint=None, lamp=2.78, turn=((.36, .22), (.22, .36)), notes="", view=None, gzs=None, extra=None, conns=()):
    """Two-storey corner facade over the plan line P (four points). W = openings per face S, C, E and storey. gzs = ground height at the three faces."""
    SKIN = W.pop("skin", ()) if isinstance(W, dict) else ()
    ctx = Ctx(seed); b, H, t = ctx.b, 3., .30; P = [np.array(p, float) for p in P]; ins = t * math.tan(math.pi / 8); gz = -.15; walls = []; X1, Y1 = P[3]; gzs = gzs or (gz,) * 3; GA = gzs; W = {k: [[dict(o) for o in f] for f in v] for k, v in W.items()}; paint = paint or P_SAGE
    for i, key in enumerate("SCE"):
        gz = GA[i]; a, c = P[i], P[i + 1]; L = float(np.linalg.norm(c - a)); d = (c - a) / L; fr = frame((*a, 0), (d[1], -d[0], 0)); walls.append((fr, L)); il, ir = (0 if i == 0 else ins), (0 if i == 2 else ins)
        for k, (st, mat) in enumerate(styles):
            ops = W[key][k]; [o.setdefault("id", f"{key}{k}") for o in ops]; blk = [o for o in ops if o["type"] == "blocked"]; ops = [o for o in ops if o["type"] != "blocked"]; wall(ctx, fr, L, k * H, (k + 1) * H, st, ops, t, il, ir, PLASTER, mat, gz if k == 0 else -9, 6. if k else 99., None, (.13 * i, .4 * k), step=.25, skin=[(o["x0"], o["x1"], o["z0"], o["z1"]) for o in blk] + [q[2:] for q in SKIN if q[:2] == (key, k)]); [blocked(ctx, fr, o, st, paint, "stone") for o in blk]
            for o in ops:
                sun = sunlit(ctx, fr); surround(ctx, fr, o, "none" if st == "frame" else "stone")
                if o["type"] == "window": window(ctx, fr, o, paint, .16); [shutters(ctx, fr, o, "louver" if sun > .35 else "plank", paint, .02), hood(ctx, fr, o["x0"], o["x1"], o["z1"] + .33, .60)] if o.get("shut", True) else None
                elif o["type"] == "shopfront": o["base"] = gz; shopfront(ctx, fr, o, paint)
                else: door(ctx, fr, o, t, paint, enter=k == 0)
        gaps = [(o["x0"] - .01, o["x1"] + .01) for o in W[key][0] if o["z0"] < .1 and o["type"] != "blocked"]; plinth(ctx, fr, L, .30, gz - .35, gaps, ends=(0, 0)); [bx(b, fr, u0, u1, z0 + .002, z1 - .002, -.12, .03, LIME, ctx.sd("ut"), hewn=True) for u0, u1 in gaps for z0, z1 in zip(*(lambda e: (e[:-1], e[1:]))(np.linspace(gz - .35, -.095, max(2, int(round((-.095 - gz + .35) / .34)) + 1))))]; ctx.hull(fr, 0, L, gz - .35, 0, -t, .02)
        for z0, z1, pr, sg in ((H - .10, H + .06, .06, .9), (2 * H - .22, 2 * H - .10, .07, .8), (2 * H - .10, 2 * H, .14, .8)):
            n = max(1, int(round(L / sg))); g = pr * math.tan(math.pi / 8); e = np.linspace(0 if i == 0 else -g, L if i == 2 else L + g, n + 1)
            for q in range(n): bx(b, fr, e[q] + .002, e[q + 1] - .002, z0, z1, -.10, pr, LIME, ctx.sd("str"), hewn=True, r=.012, amp=.003, grime=.5, moss=.08)
        bx(b, fr, 0 if i == 0 else ins * .3, L if i == 2 else L - ins * .3, 2 * H - .02 + .0015 * i, 2 * H - .004 + .0015 * i, -t + .001, -.09, GRIT, 3, r=0); bx(b, fr, 0 if i == 0 else -.05, L if i == 2 else L + .05, 2 * H - .001 + .0015 * i, 2 * H + .007 + .0015 * i, -.06, .155, COPPER, ctx.sd("fl"), r=.002, grime=.4)
        if i in (0, 2): u0, u1 = (.0, .20) if i == 0 else (L - .20, L); bx(b, fr, u0, u1, gz - .35, 2 * H - .025, -t + .004, -.008, RUBBLE, 5, "v", r=0, grime=.5)
    for j in (1, 2):
        (fA, LA), (fB, LB) = walls[j - 1], walls[j]; dA, dB, nA, nB = -fA[1][:2, 0], fB[1][:2, 0], fA[1][:2, 2], fB[1][:2, 2]; zs = np.r_[np.linspace(.30, H - .10, 10), np.linspace(H + .06, 2 * H - .22, 10)]
        for k, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
            if k > 9 and styles[1][0] == "frame": continue                      # a timber floor has corner posts, not stones
            if k != 9: turn_stone(ctx, P[j], dA, dB, nA, nB, z0, z1, *(turn[k % 2] if j == 1 else turn[k % 2][::-1]), .020)
        if styles[1][0] == "frame": turn_stone(ctx, P[j], dA, dB, nA, nB, H + .058, 2 * H - .218, .17, .17, .012, TIMBER)
        lo = min(GA[j - 1], GA[j]) - .35; e = np.linspace(lo, .30, max(2, int(round((.30 - lo) / .38)) + 1))
        for q, (z0, z1) in enumerate(zip(e[:-1], e[1:])): turn_stone(ctx, P[j], dA, dB, nA, nB, z0, z1, *((min(.34, turn[0][0]), min(.34, max(turn[0][1], turn[1][1]))) if turn[0][1] > .2 else (.24, .125) if j == 1 else (.125, .24)), .05)
    gz = GA[1]; fr, L = walls[1]; n = 1; bx(b, fr, .10, L - .10, gz - .30, gz + .001 + .0, -.02, .42, LIME, ctx.sd("step"), hewn=True, r=.018, moss=.2) if gz > -.3 else None
    if extra: extra(ctx, walls, P)
    gallery(ctx, fr, *balcony, brackets=True, rail="baluster", bays=1.85) if balcony else None; O, R = fr
    lp = R @ np.array([L / 2, lamp, .0]) + O; tube(b, [lp + R @ np.array(q) for q in ((0, 0, -.02), (0, .02, .25), (0, .0, .46))], .011, IRON, 7, ctx.sd("lb")); [tube(b, [lp + R @ np.array([.07 * math.cos(q), -.10 - z, .46 + .07 * math.sin(q)]) for q in np.linspace(0, 6.283, 8, endpoint=False)], .007, IRON, 5, ctx.sd("lr"), closed=True) for z in (0, .22)]; tube(b, [lp + R @ np.array([0, z, .46]) for z in (0, -.06, -.10)], np.array([.008, .02, .085]), COPPER, 9, ctx.sd("lc")); tube(b, [lp + R @ np.array([0, z, .46]) for z in (-.11, -.31)], .055, GLASS, 9, 1); tube(b, [lp + R @ np.array([0, z, .46]) for z in (-.31, -.345)], np.array([.075, .05]), COPPER, 9, ctx.sd("lc"))
    [tube(b, [lp + R @ np.array([.07 * math.cos(q), z, .46 + .07 * math.sin(q)]) for z in (-.10, -.32)], .005, IRON, 5, ctx.sd("lp")) for q in np.linspace(.4, 6.683, 4, endpoint=False)]
    ends(b, .05, x=((0, -1), (X1, 1)), y=((0, -1), (Y1, 1)), z=((2 * H, 1),))
    return res(ctx, module=(X1, Y1, 6.), clear=ctx.clear, pivot=f"(0, 0, 0) = start of the street face (y = 0, facing -Y), z = 0 = ground-floor level, street grade z = %s; the side-street face" % ("-0.15" if GA == (-.15,) * 3 else " / ".join(f"{q:.2f}" for q in GA) + " (street / cut corner / side street)") + f" is x = {X1:g} facing +X and ends at y = {Y1:g}", connections=[("wall_in", (0, 0, 0), (-1, 0, 0)), ("wall_out", (X1, Y1, 0), (0, 1, 0)), *conns], notes=notes + " NOT a closed building: the back is open, both wall ends are finished as butt joints, and there is no floor slab or roof.", view=view or dict(az=-45, ground_z=gz))

# ---------------------------------------------------------------- 0017 / 0018: arcade bay and archway
def welded(b):
    """Joins corners that lie on the same spot, so that a cut through it leaves closed outlines that can be capped."""
    _, i, j = np.unique(np.round(np.concatenate(b.V), 6), axis=0, return_index=True, return_inverse=True); m = i[j.ravel()]; b.F = [np.where(f < 0, -1, m[np.maximum(f, 0)]) for f in b.F]
    return b
def arcade_bay(seed, L=4., pw=.40, crown=3.15, rise=1.15, nk=4, bench=True, column=False, module_note="", view=None, g=-.15, extra=None, climb=0., conns=()):
    """One bay of a covered passage, 3 m deep. L = bay length, pw = half pier, crown and rise of the arch, nk = kerb stones, column = round shafts in place of square piers."""
    ctx = Ctx(seed); b, D, H, t = ctx.b, 3., 4., .46; sp = crown - rise; o = dict(type="arch_open", x0=pw, x1=L - pw, z0=0., z1=crown, arch=rise, no_jambs=True, id="arch"); wf = weather(L, seed % 991, 0, .2, .18, .32); r = np.random.default_rng(seed)
    if column: o = dict(o, z0=sp - .02, no_sill=True)          # the opening starts at the capitals: no threshold there
    wall(ctx, FR, L, sp - .02 if column else 0, H - .16, "plaster", [o], t, 0, 0, PLASTER, PLASTER, 0, 99., None, step=.2, trim_rev=LIME, hulls=False); surround(ctx, FR, dict(o, ring=.30), "stone"); fb = (np.array([L, t, 0]), FR[1] @ np.diag([-1, 1, -1.])); surround(ctx, fb, dict(o, ring=.24), "stone", proud=.010)
    zs = np.r_[.0015, np.linspace(0, sp, 7)[1:]]          # the pier stands on kerb and paving, it does not run through them
    for e in (0, L):
        if column:                                         # base, drum by drum shaft, capital and the block that carries the arch
            c_ = (0, 0); cb = Buf(); ra = .175; [bx(b, FR, e - qx, e + qx, z0 + .003, z1 - .003, -t / 2 - q, -t / 2 + q, LIME, key_seed(seed, "col", k), hewn=True, r=.014, amp=.004, chips=.010, grime=.55, moss=.3 if k == 0 else .04) for k, (z0, z1, q, qx) in enumerate(((.0015, .30, .27, .27), (sp - .30, sp, .255, pw + .012)))]
            for k, (z0, z1) in enumerate(zip(np.linspace(.42, sp - .42, 4)[:-1], np.linspace(.42, sp - .42, 4)[1:])): tube(cb, [(*c_, z) for z in np.linspace(z0 + .002, z1 - .002, 5)], ra - .010 * np.linspace(k / 3, (k + 1) / 3, 5), LIME, 24, key_seed(seed, "sh", k), grime=.5, moss=.06)
            tube(cb, [(*c_, z) for z in (.302, .34, .36, .40, .418)], np.array([.245, .245, .215, .205, .182]), LIME, 24, key_seed(seed, "cb"), grime=.55, moss=.1); tube(cb, [(*c_, z) for z in (sp - .418, sp - .40, sp - .36, sp - .33, sp - .302)], np.array([.170, .195, .200, .235, .245]), LIME, 24, key_seed(seed, "cc"), grime=.45); b.merge(welded(cb).xform(rot("z", math.pi / 24), (e, t / 2, 0))); continue          # turned half a facet: the cut at the module end then meets no edge of the shaft
        for k, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])): q = pw + (.05 if k == 0 else .012 if k == 5 else 0.); pr = .06 if k == 0 else .045 if k == 5 else .018; bx(b, FR, e - q, e + q, z0 + .003, z1 - .003, -t - pr, pr, LIME, key_seed(seed, "pier", k), hewn=True, r=.016, amp=.005, chips=.012, grime=.55, moss=.35 if k == 0 else .04, wet=.2 if k == 0 else 0)
    fg = (np.zeros(3), I3); fl = courses(L, [.50, .46, .52, .44, .46], .55, .95, key_seed(seed, "floor"), z0=.32)       # passage paving, continuous along x
    b_ = Buf(); wall_face(b_, fg, fl, .10, .012, lambda p: p + (0, .0), LIME, .002, .014, .003, .003, .006, .16, .06, .08); b.merge(b_); bx(b, FR, .002, L - .002, g - .35, -.012, -2.75, -.02, PLASTER, 3, r=0, grime=.8)
    ke = np.linspace(g - .35, .004, max(2, int(round((.354 - g) / .42)) + 1))
    for k in range(nk + 1): [bx(b, FR, L * (k - .5 - .5 * (q % 2)) / nk + .003, L * (k + .5 - .5 * (q % 2)) / nk - .003, z0 + (.003 if q else 0), z1 - (.003 if q < len(ke) - 2 else 0), -.32, .10 if q == len(ke) - 2 else .06, LIME, key_seed(seed, "kerb", k % nk, q), hewn=True, r=.018, grime=.55, moss=.25) for q, (z0, z1) in enumerate(zip(ke[:-1], ke[1:]))]
    f2 = frame((0, 2.7, 0), (0, -1, 0)); surf(ctx, f2, 0, L, 0, H - .1, [], PLASTER, .008, .3, wf); wall_face(b, (f2[0] + f2[1][:, 2] * .03, f2[1]), courses(L, [.36, .34], .5, .9, key_seed(seed, "dado")), .10, .010, None, LIME, .004, .014, .005, .004, .010, .08, .10, .08); surf(ctx, (np.array([L, D, 0]), FR[1] @ np.diag([-1, 1, -1.])), 0, L, g - .35, H - .1, [], RUBBLE, 0., .5, weather(L, 80, g, .2, .2, .3)); bx(b, f2, .0035, L - .0035, g - .345, H - .1, -.29, -.02, PLASTER, 4, r=0, grime=.6)
    if bench: bx(b, f2, L / 2 - 1.25, L / 2 + 1.25, .42, .50, .03, .47, TIMBER, ctx.sd("bench"), r=.010, jit=.003, grime=.5); [bx(b, f2, u - .13, u + .13, 0, .42, .04, .42, LIME, ctx.sd("bl"), hewn=True, r=.014, grime=.5) for u in (L / 2 - 1., L / 2 + 1.)]; ctx.hull(f2, L / 2 - 1.25, L / 2 + 1.25, 0, .5, .03, .47)
    nj = int(round(L / .8))
    for k in range(nj + 1): u = L / nj * k; bx(b, FR, u - .075, u + .075, 3.44, 3.66, -2.75, -t + .05, TIMBER, key_seed(seed, "joist", k % nj), "w", r=.010, grime=.55); bx(b, FR, u - .10, u + .10, 3.24, 3.445, -2.71, -2.50, LIME, key_seed(seed, "corbel", k % nj), hewn=True, r=.02, grime=.5)
    ys = np.r_[t - .02, t - .02 + np.cumsum(split_len(2.72 - t + .02, .18, .26, r))]
    for i, (y0, y1) in enumerate(zip(ys[:-1], ys[1:])): bx(b, FR, 0, L, 3.66, 3.695, -y1 + .002, -y0 - .002, TIMBER, ctx.sd("cb"), r=.004, grime=.6)
    bx(b, FR, .005, L - .005, 3.70, H - .02, -D + .012, -t + .02, PLASTER, 6, r=0, grime=.6); bx(b, FR, .002, L - .002, H - .02, H - .004, -D + .002, -.30, COPPER, 7, r=0, grime=.4, uv_off=(0, 0))
    for k in range(nk + 1): a, c = L * (k - .5) / nk, L * (k + .5) / nk; bx(b, FR, a + .003, c - .003, H - .17, H, -.50, .09, LIME, key_seed(seed, "cope", k % nk), hewn=True, r=.016, grime=.5, moss=.12); bx(b, FR, a + .003, c - .003, H - .42, H - .30, -.08, .045, LIME, key_seed(seed, "band", k % nk), hewn=True, r=.012, grime=.45)
    hk = FR[1] @ np.array([L / 2, 3.44, -1.6]); tube(b, [hk + (0, 0, .23 if abs(L / 2 / (L / nj) % 1 - .5) < .3 else 0), hk - (0, 0, .10)], .009, IRON, 6, 3); tube(b, [hk + (.035 * math.sin(a), 0, -.10 - .035 * (1 - math.cos(a))) for a in np.linspace(0, 4.6, 9)], .008, IRON, 6, 4)
    for x0, x1 in ((0, pw), (L - pw, L)): ctx.hbox(x0, x1, 0, t, g - .3, H) if not column else (ctx.hbox(*((0, .2) if x0 == 0 else (L - .2, L)), .03, t - .03, g - .3, sp), ctx.hbox(x0, x1, 0, t, sp, H))
    sx = np.linspace(pw, L - pw, 9)
    for a, c in zip(sx[:-1], sx[1:]): za, zc = (max(sp, float(arch_z(np.array(q), o["x0"], o["x1"], sp, rise))) for q in (a, c)); ctx.hulls.append([(x, y, z) for x, zz in ((a, za), (c, zc)) for y in (0, t) for z in (zz, H)])
    ctx.hbox(0, L, -.10, 2.7, g - .3, 0); ctx.hbox(0, L, 2.7, D, g - .3, H); ctx.hbox(0, L, t, 2.7, 3.44, H); ctx.clear_box("passage", FR, .0, L, .02, 3.2, -2.2, -.55); ctx.clear_box("arch", FR, pw + .06, L - pw - .06, .02, 2.1, -.5, 0)
    for a, c in ((.002, pw - .10), (L - pw + .10, L - .002)): bx(b, FR, a, c, sp, H - .165, -t + .012, -.012, PLASTER, 8, r=0, grime=.6)          # masonry core: the cut ends of the arcade wall are solid
    if extra: extra(ctx, o, f2)
    ends(b, .05, x=((0, -1), (L, 1)), z=((H, 1),))
    return res(ctx, module=(L, 0, climb), tiles=("x",) if not climb else (), clear=ctx.clear, clips=tile_clips(x0=0., x1=L, cap=True), pivot="start of the run in the middle of the first pier (x = 0), arcade face y = 0 facing -Y, z = 0 = passage floor, street grade z = %.2f" % g, connections=[("bay_start", (0, 0, 0), (-1, 0, 0)), ("bay_end", (L, 0, climb), (1, 0, 0)), ("storey_above", (0, 0, H), (0, 0, 1)), *conns], notes=module_note, view=view or dict(az=-62, ground_z=g))
def end_pier(seed, w=.60, sp=2.22, note="", view=None):
    """Square pier, plastered above, that closes either end of a column arcade: same face, kerb, band and coping lines as arcade_bay()."""
    ctx = Ctx(seed); b, H, t = ctx.b, 4., .46; g = -.15; zs = np.r_[.0015, np.linspace(0, sp, 7)[1:]]; r = np.random.default_rng(seed)
    for k, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
        pr = .06 if k == 0 else .045 if k == 5 else .018; c = w / 2 + (.07 if k % 2 else -.07)
        for a, e in (((.0, w),) if k in (0, 5) else ((.0, c), (c, w))): bx(b, FR, a + .003, e - .003, z0 + .003, z1 - .003, -t - pr, pr, LIME, key_seed(seed, "pier", k, a > 0), hewn=True, r=.016, amp=.005, chips=.012, grime=.55, moss=.35 if k == 0 else .04, wet=.2 if k == 0 else 0)
    bx(b, FR, .02, w - .02, .01, sp - .01, -t + .012, -.012, PLASTER, 5, r=0, grime=.7); wf = weather(w, seed % 991, 0, .2, .18, .32)
    for f in (FR, (np.array([w, t, 0]), FR[1] @ np.diag([-1, 1, -1.]))): surf(ctx, f, 0, w, sp, H - .16, [], PLASTER, .008, .2, wf)
    bx(b, FR, .0, w, sp, H - .165, -t + .010, -.010, PLASTER, 8, r=0, grime=.55)
    bx(b, FR, .003, w - .003, g - .35, .004, -t - .10, .10, LIME, key_seed(seed, "kerb"), hewn=True, r=.018, grime=.55, moss=.25); bx(b, FR, .003, w - .003, H - .17, H, -.50, .09, LIME, key_seed(seed, "cope"), hewn=True, r=.016, grime=.5, moss=.12); bx(b, FR, .003, w - .003, H - .42, H - .30, -.08, .045, LIME, key_seed(seed, "band"), hewn=True, r=.012, grime=.45)
    ctx.hbox(0, w, 0, t, g - .3, H); return res(ctx, pivot="lower left corner of the face, y = 0 = arcade face, z = 0 = passage floor. Place it at x = the end of the last bay, or at x = -%.2f before the first" % w, connections=[("arcade_left", (0, 0, 0), (-1, 0, 0)), ("arcade_right", (w, 0, 0), (1, 0, 0))], notes=note, view=view or dict(az=-62, ground_z=g))
def archway(seed, L=4., D=1., xa=.8, zs=2.0, zc=4.10, guards=True, cap="coping", note="", view=None, cover="clay", extra=None, conns=(), sill=True, stone_piers=(True, True), new_v=(), new_c=()):
    """Free-standing gateway with a round arch. L, D = plan, xa = pier width, zs = springing, zc = top of the masonry, cap = coping or roof.
    stone_piers = left and right pier (False: built by extra()), new_v and new_c = numbers of the arch stones and coping stones cut anew in a repair."""
    ctx = Ctx(seed); b = ctx.b; g = 0.; xb = L - xa; Ra = (xb - xa) / 2; Rg = .34 if Ra > .8 else .26; cx = L / 2; FB = frame((L, D, 0), (0, 1, 0)); r = np.random.default_rng(seed); K = dict(hewn=True, r=.016, amp=.005, chips=.014, grime=.5)
    hs = [-.50, *np.linspace(.32, zs, 6)]; qa, qb = .625 * xa, .375 * xa
    for k, (z0, z1) in enumerate(zip(hs[:-1], hs[1:])):
        pr = .05 if k == 0 else .06 if k == 5 else .0; q = qa if k % 2 else qb; dq = D * (.6 if k % 2 else .4); rows = [(z0, z1 - .20, 0.), (z1 - .20, z1, .05)] if k == 5 else [(z0, z1, pr)]
        for za, zb_, p in rows:
            for x0, x1 in [q_ for q_, on in zip(((0, xa), (xb, L)), stone_piers) if on or k in (0, 5)]:
                m = x0 + (q if x0 < 1 else xa - q)
                for u0, u1 in ((x0 - p, m), (m, x1 + p)):
                    for w0, w1 in ((-dq, p), (-D - p, -dq)): bx(b, FR, u0 + .003, u1 - .003, za + .003, zb_ - .003, w0 + .003, w1, LIME, ctx.sd("pb"), moss=.35 if k == 0 else .05, wet=.2 if k == 0 else 0, **K)
    core_o = dict(type="arch_open", x0=xa - .02, x1=xb + .02, z0=zs - .02, z1=zs + Ra + .02, arch=Ra + .02); O, R = FR; fs = (O - R[:, 2] * .03, R); hz = split_len(zc - zs, .27, .33, r); reveal(ctx, fs, dict(core_o), D - .06, PLASTER, floor=False, inner=True)
    surf(ctx, fs, .05, L - .05, zs, zc, [(xa - .02, xb + .02, zs - .02, zs + Ra + .02)], PLASTER, 0., .5); surf(ctx, (np.array([L, D - .03, 0]), R @ np.diag([-1, 1, -1.])), .05, L - .05, zs, zc, [(xa - .02, xb + .02, zs - .02, zs + Ra + .02)], PLASTER, 0., .5)
    n = max(9, int(round(math.pi * Ra / .25)) // 2 * 2 + 1); e = np.linspace(0, math.pi, n + 1)
    def around_arch(p):                                                       # cut face stones back to a tangent of the ring
        c = p.mean(0) - (cx, zs); d = np.hypot(*c); dn = c / d; return clip_poly(p, -dn, -(dn @ np.array([cx, zs]) + Ra + Rg - .012))
    for f in (FR, FB):
        for k in range(n): ro = Ra + Rg * (1.22 if k == n // 2 else 1.); q = np.array([(cx + q_ * math.cos(a), zs + q_ * math.sin(a)) for q_, a in ((Ra, e[k]), (ro, e[k]), (ro, e[k + 1]), (Ra, e[k + 1]))]); stone(b, inset_poly(q, .004), f, .022 + (.025 if k == n // 2 else r.uniform(-.004, .005)), .52, LIME_NEW if k in new_v else LIME, ctx.sd("v"), .065, rr=.014, dome=.005, amp=.004, corner=.014, grime=.5, chips=.010)
        z = zs
        for k, h in enumerate(hz):
            q = qa if k % 2 else qb; st = [(x0, x1, z, z + h, ctx.sd("fs")) for (x0, x1) in ((lambda xs: zip(xs[:-1], xs[1:]))(q + np.r_[0, np.cumsum(split_len(L - 2 * q, .38, .66, r))]))]; wall_face(b, f, st, .16, .010, around_arch, LIME, .005, .015, .007, .005, .012, .06, .05, .02, min_area=.006); z += h
    z = zs
    for k, h in enumerate(hz):
        q = qa if k % 2 else qb; dq = D * (.6 if k % 2 else .4)
        for x0, x1 in ((0, q), (L - q, L)): bx(b, FR, x0, x1, z + .003, z + h - .003, -dq + .003, 0, LIME, ctx.sd("cb"), **K); bx(b, FR, x0, x1, z + .003, z + h - .003, -D, -dq - .003, LIME, ctx.sd("cb"), **K)
        z += h
    nc = max(3, int(round(L / .82)))
    if cap == "roof": roof(ctx, .0, L, .0, D, zc, dict(style="gable", axis="x", cover=cover, pitch_deg=36, eave=.42, verge=.24, gutters=False), (), None, 0.)
    for i in range(nc if cap == "coping" else 0):
        u0, u1 = -.09 + (L + .18) * i / nc, -.09 + (L + .18) * (i + 1) / nc
        for w0, w1 in ((-D / 2, .09), (-D - .09, -D / 2)): bx(b, FR, u0 + .002, u1 - .002, zc, zc + .15, w0 + .002, w1, LIME_NEW if i in new_c else LIME, ctx.sd("co"), moss=.12, **K)
        q = np.array([(-.05, zc + .15), (D + .05, zc + .15), (D + .05, zc + .22), (D / 2 + .10, zc + .42), (D / 2 - .10, zc + .42), (-.05, zc + .22)]); prism(b, q, (np.array([u1 - .003 - (.04 if i == nc - 1 else 0), 0, 0]), np.stack([(0, 1, 0), (0, 0, 1), (1, 0, 0)], 1).astype(float)), (u1 - u0) - .006 - (.04 if i in (0, nc - 1) else 0), LIME_NEW if i in new_c else LIME, ctx.sd("cs"), grime=.45 + .2 * r.random(), moss=.22)
    bx(b, FR, .06, L - .06, zc - .02, zc + .002, -D + .06, -.06, GRIT, 3, r=0)
    for x, sg in ((xa, 1), (xb, -1)):
        for z in (.55, 1.72): tube(b, [(x - sg * .05, D / 2, z), (x + sg * .055, D / 2, z), (x + sg * .062, D / 2, z + .012), (x + sg * .062, D / 2, z + .10)], .016, IRON, 8, ctx.sd("pin"), grime=.7)
        if guards: guard_stone(ctx, x - sg * .06, -.13, g, .60, .15)
    [bx(b, FR, xa + (xb - xa) * i / 4 + .004, xa + (xb - xa) * (i + 1) / 4 - .004, g - .10, .004, w0 + .004, w0 + D / 3 - .004, LIME, ctx.sd("sill"), hewn=True, r=.014, grime=.55, moss=.08) for i in range(4) for w0 in (-D + .005, -D * .66, -D * .33)] if sill else None
    for x0, x1 in ((0, xa), (xb, L)): ctx.hbox(x0, x1, 0, D, g - .3, zs)
    sx = np.r_[0, np.linspace(xa, xb, 9), L]
    for a, c in zip(sx[:-1], sx[1:]): f_ = lambda q: zs + math.sqrt(max(Ra * Ra - (q - cx) ** 2, 0)); ctx.hulls.append([(x, y, z) for x, zz in ((a, f_(a)), (c, f_(c))) for y in (0, D) for z in (zz, zc + .15)])
    ctx.hbox(0, L, .1, D - .1, zc + .15, zc + .36) if cap == "coping" else ctx.hulls.append([(x, y, z) for x in (-.24, L + .24) for y, z in ((-.42, zc - .25), (D + .42, zc - .25), (D / 2, zc + .15 + D / 2 * math.tan(math.radians(36))))]); ctx.clear_box("passage", FR, xa + .08, xb - .08, .02, 2.1, -D - .02, .0) if sill else None
    if extra: extra(ctx, dict(L=L, D=D, xa=xa, xb=xb, zs=zs, Ra=Ra, zc=zc, FB=FB))
    return res(ctx, module=(L, D, 0), clear=ctx.clear, pivot="left end of the street face (x = 0, y = 0 facing -Y), z = 0 = street paving, foundations to z = -0.5", connections=[("wall_start", (0, 0, 0), (-1, 0, 0)), ("wall_end", (L, 0, 0), (1, 0, 0)), *conns], notes=note, view=view or dict(az=-62, ground_z=0.))
# ---------------------------------------------------------------- 0020: market hall
def market_hall(seed, W=12., D=16., na0=4.4, nb=5, pitch=32, pu=(2.0,), cover="clay", note="", gf=lambda y: -.15, extra=None, view=None, new_tiles=(), conns=(), fresh=()):
    """Open hall with nave and aisles, posts on stone feet. W, D = plan, na0 = width of an aisle, nb = trusses, pu = purlins in the aisles measured from the outer post."""
    ctx = Ctx(seed); b = ctx.b; ze, T = 3.6, math.tan(math.radians(pitch)); ctx.tile_patch = new_tiles; na1 = W - na0; cw = W / 2; ys = np.linspace(.40, D - .40, nb); xo, xi = (.38, W - .38), (na0 - .08, na1 + .08); K = dict(r=.014, jit=.004, grime=.5); dk = lambda x: ze + (x if x < cw else W - x) * T
    rs = dict(style="shed", cover=cover, pitch_deg=pitch, eave=.75, verge=.38, open_rafters=True, downpipes=False); roof(ctx, 0, na0, 0, D, ze, dict(rs, low="W"), ("E",)); roof(ctx, na1, W, 0, D, ze, dict(rs, low="E"), ("W",)); zl = dk(na0) + .95; roof(ctx, na0, na1, 0, D, zl, dict(style="gable", axis="y", cover=cover, pitch_deg=pitch, eave=.42, verge=.38, open_rafters=True, gutters=False))
    f0 = (np.zeros(3), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]])); col = lambda x, y, z0, z1, s: (box(b, (z1 - z0, s, s), (x, y, (z0 + z1) / 2), np.stack([(0, 0, 1), (1, 0, 0), (0, 1, 0)], 1).astype(float), TIMBER_NEW if any(abs(x - q[0]) < .3 and abs(y - q[1]) < .3 for q in fresh) else TIMBER, ctx.sd("post"), **K), ctx.hbox(x - s / 2, x + s / 2, y - s / 2, y + s / 2, z0, z1)); rb = .136; po, pi = dk(xo[0]) - rb, dk(xi[0]) - rb; zt = po - .24
    for y in ys:
        g = gf(y)
        for x in xo:
            for k, (z0, z1, s) in enumerate(((max(g - .35, -.5), .16, .74), (.16, .52, .62), (.52, .88, .60), (.88, 1.02, .70))): hew(b, (s, s, z1 - z0 - .005), (x, y, (z0 + z1) / 2), I3, LIME, ctx.sd("pb"), r=.018, amp=.005, chips=.016, grime=.5, moss=.3 if k == 0 else .05, wet=.2 if k == 0 else 0)
            ctx.hbox(x - .31, x + .31, y - .31, y + .31, max(g - .3, -.5), 1.02); col(x, y, 1.01, zt - .23, .26)
        for x in xi: hew(b, (.56, .56, .60), (x, y, .20), I3, LIME, ctx.sd("pb"), r=.02, amp=.005, chips=.014, grime=.5); ctx.hbox(x - .28, x + .28, y - .28, y + .28, 0, .5); col(x, y, .49, pi - .23, .24)
        strut(b, (.08, y, zt - .115), (W - .08, y, zt - .115), .22, .24, TIMBER, ctx.sd("tie"), **K); strut(b, (na0 - .3, y, pi - .46), (na1 + .3, y, pi - .46), .16, .22, TIMBER, ctx.sd("col"), **K); strut(b, (cw, y, pi - .36), (cw, y, zl + (na1 - na0) / 2 * T - .20), .15, .15, TIMBER, ctx.sd("king"), **K)
        for x in (na0 - .0, na1 + .0): sgn = 1 if x < cw else -1; strut(b, (x + sgn * .09, y, pi - .02), (x + sgn * .09, y, zl - .13), .14, .16, TIMBER, ctx.sd("lp"), up=(1, 0, 0), **K)
        for xo_, xi_, sg in ((xo[0], xi[0], 1), (xo[1], xi[1], -1)):
            for p_ in pu: q = xo_ + sg * p_; strut(b, (q, y, zt), (q, y, dk(q) - rb - .20), .15, .15, TIMBER, ctx.sd("qs"), up=(1, 0, 0), **K)
            for x, s in ((xo_, sg), (xi_, -sg), (xi_, sg)): strut(b, (x + s * .10, y, zt - 1.0), (x + s * .80, y, zt - .22), .12, .15, TIMBER, ctx.sd("kb"), up=(0, 1, 0), **K)
    for y0, y1 in zip(np.r_[-.30, ys[1:-1]], np.r_[ys[1:-1], D + .30]):
        for x in xo: strut(b, (x, y0, po - .12), (x, y1, po - .12), .20, .24, TIMBER, ctx.sd("pl"), **K)
        for x in xi: strut(b, (x, y0, pi - .115), (x, y1, pi - .115), .18, .23, TIMBER, ctx.sd("pl"), **K)
        for x in [q for p_ in pu for q in (xo[0] + p_, xo[1] - p_)]: strut(b, (x, y0, dk(x) - rb - .10), (x, y1, dk(x) - rb - .10), .16, .20, TIMBER, ctx.sd("pu"), **K)
        for x in (na0 + .09, na1 - .09): strut(b, (x, y0, zl - .10), (x, y1, zl - .10), .14, .18, TIMBER, ctx.sd("lpl"), **K)
    for y in ys:
        for x in xo:
            for s in (-1, 1):
                if ys[0] - .1 < y + s * .8 < ys[-1] + .1: strut(b, (x, y + s * .10, po - 1.15), (x, y + s * .78, po - .22), .11, .14, TIMBER, ctx.sd("kb"), up=(1, 0, 0), **K)
    for x, sg in ((na0, -1), (na1, 1)):                                        # louvred lantern: warm air and smoke leave, low sun stays out
        fr = frame((x, 0 if sg > 0 else D, 0), (sg, 0, 0)); zb = dk(na0) + .16; bx(b, fr, 0, D, zb - .10, zb + .07, -.05, .06, COPPER, ctx.sd("fl"), r=.004, grime=.4); n = int((zl - zb - .20) / .115)
        for u0, u1 in zip(np.linspace(0, D, 9)[:-1], np.linspace(0, D, 9)[1:]):
            bx(b, fr, u0 - .045, u0 + .045, zb + .05, zl - .10, -.06, .03, TIMBER, ctx.sd("lm"), "v", r=.006)
            for i in range(n): box(b, (u1 - u0 - .09, .14, .016), fr[1] @ np.array([(u0 + u1) / 2, zb + .14 + .115 * i, -.015]) + fr[0], fr[1] @ rot("x", math.radians(40)), TIMBER, ctx.sd("lv"), r=0, grime=.5)
        bx(b, fr, D - .045, D + .045, zb + .05, zl - .10, -.06, .03, TIMBER, ctx.sd("lm"), "v", r=.006)
    for y, s in ((0., 1), (D, -1)):                                            # boarded gables above the tie beams
        fr = frame((0 if s > 0 else W, y, 0), (0, -s, 0)); top = ZTop([(0, ze + .02), (na0, dk(na0)), (na0 + .001, zl), (cw, zl + (cw - na0) * T), (na1 - .001, zl), (na1, dk(na0)), (W, ze + .02)]); xs = np.r_[0, np.cumsum(split_len(W, .16, .24, np.random.default_rng(ctx.sd("gb"))))]; z0 = zt + .02
        for a, c in zip(xs[:-1], xs[1:]):
            h = min(top(a + .004), top(c - .004))
            if h - z0 > .06: bx(b, fr, a + .003, c - .003, z0 + np.random.default_rng(ctx.sd("j")).uniform(-.03, 0), h, -.03, .0, TIMBER, ctx.sd("gbd"), "v", r=.004, jit=.0015, grime=.5)
        bx(b, fr, .1, W - .1, zt - .02, zt + .10, -.02, .05, TIMBER, ctx.sd("gr"), r=.008)
        for (u0, v0), (u1, v1) in (((.02, ze + .035), (na0 - .02, dk(na0) + .005)), ((na0 + .02, zl + .035), (cw, zl + (cw - na0) * T + .02)), ((cw, zl + (cw - na0) * T + .02), (na1 - .02, zl + .035)), ((na1 + .02, dk(na0) + .005), (W - .02, ze + .035))): e = .115 / math.cos(math.atan(T)); strut(b, fr[0] + fr[1] @ np.array([u0, v0 - e, .013]), fr[0] + fr[1] @ np.array([u1, v1 - e, .013]), .024, .19, TIMBER, ctx.sd("rb"), r=.004, grime=.45)          # raking board over the heads of the gable boards
    for x0, x1 in ((.02, cw - .16), (cw + .16, W - .02)): flag_floor(ctx, x0, x1, .02, D - .02, 0., .85, hull=False, moss=.04)
    r = np.random.default_rng(seed); yy = np.r_[.02, .02 + np.cumsum(split_len(D - .04, .16, .24, r))]
    for a, c in zip(yy[:-1], yy[1:]): box(b, (.30, c - a - .010, .10), (cw, (a + c) / 2, -.075 + r.uniform(-.003, .003)), I3, BASALT, ctx.sd("dr"), r=.012, jit=.002, wet=.55, moss=.10, grime=.6)
    for s, L in (("S", W), ("N", W), ("E", D), ("W", D)):                     # kerb, cut by the drain outlet on the street side
        fr, L = side_frame((0, W, 0, D), s); n = int(round(L / 1.0)); gl = min(gf(0.), gf(D))
        for i in range(n):                                                     # retaining kerb: as many courses as the ground is deep there
            a, c = L * i / n - (.08 if i == 0 else 0), L * (i + 1) / n - .005 + (.08 if i == n - 1 else 0); yy_ = [(fr[0] + fr[1] @ np.array([q, 0, 0]))[1] for q in (a, c)]; g = min(gf(q) for q in yy_); e = np.linspace(g - .35, .006, max(2, int(round((.356 - g) / .40)) + 1)); m = len(e) - 1
            for q in range(m): bx(b, fr, a, c, e[q] + (.004 if q else 0), e[q + 1] - (.004 if q < m - 1 else 0), -.10, .10 if q == m - 1 else .06, LIME, ctx.sd("kb"), hewn=True, r=.02, moss=.25, grime=.55)
        bx(b, fr, .0, L, gl - .3, -.02, -.30, -.09, RUBBLE, ctx.sd("kc"), r=0) if gl < -.4 else None
    ctx.hbox(-.1, W + .1, -.1, D + .1, gl - .35, 0)
    for x, sx in ((-.75 - .068, xo[0]), (W + .75 + .068, xo[1])):             # rainwater: pipes drop to the end posts
        for y in (ys[0], ys[-1]): zg = ze - .75 * T - .05; px = sx + (-.31 - .045 if sx < cw else .31 + .045); d = np.array([x, y, zg]); pipe(b, [d, d - (0, 0, .10), (px, y, zg - .62), (px, y, zg - 1.0), (px, y, .30), (px - (.12 if sx < cw else -.12), y, .16)], .038, COPPER_DARK, 9, ctx.sd("dp"), grime=.45); [tube(b, [(px + .043 * math.cos(q), y + .043 * math.sin(q), z) for q in np.linspace(0, 6.283, 10, endpoint=False)], .009, IRON, 5, ctx.sd("dc"), closed=True) for z in (.75, 1.6)]; [strut(b, (px, y, z), (sx, y, z), .02, .03, IRON, ctx.sd("ds"), r=0) for z in (.75, 1.6)]
    if extra: extra(ctx, dict(W=W, D=D, xo=xo, xi=xi, ys=ys, zt=zt, po=po, pi=pi, na0=na0, na1=na1, dk=dk, ze=ze))
    ctx.clear_box("nave", (np.zeros(3), I3), na0 + .15, na1 - .15, .5, D - .5, .02, 3.0)
    return heavy(res(ctx, module=None, connections=[("side_S", (cw, 0., 0.), (0, -1, 0)), ("side_N", (cw, D, 0.), (0, 1, 0)), ("side_W", (0., D / 2, 0.), (-1, 0, 0)), ("side_E", (W, D / 2, 0.), (1, 0, 0)), *conns], clear=ctx.clear, pivot="front-left corner of the floor (x = 0, y = 0), z = 0 = paving, street grade z = %.2f at the front and %.2f at the back" % (gf(0.), gf(D)), notes=note, view=view or dict(az=-58, ground_z=gf(0.))))
# ---------------------------------------------------------------- complete buildings from Tool A specs
def heavy(d):
    """States the reason in the notes when a building is above the 100k guide value."""
    f = d["buf"].arrays()[1]; n = len(f) + int((f[:, 3] >= 0).sum())
    if n > 1e5: d["notes"] += f" About {round(n, -3) // 1000}k triangles, above the 100k guide value because every roof tile, corner stone and jamb stone is a separate modelled piece: use it with Nanite only."
    return d


