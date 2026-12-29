"""Site-specific building parts for the quayside, hillside and repaired versions: sheltered porches, damp courses, retaining walls, shores and patches.
Every function is a spec feature of Tool A: e(ctx, f, fr, L, P, gz, pm, w, info). fr = frame of the wall side, P(u, v, w) = world point on it."""
from orra_arch_roofs import *

HW = dict(hewn=True, r=.014, amp=.004, chips=.010, grime=.5)

def masonry_block(ctx, fr, P, u0, u1, d, lo, zt, w0=0., moss=None):
    """Dressed base with three visible faces, from the wall out to w = d."""
    O, R = fr
    plinth(ctx, (P(u0, 0, d - .05), R), u1 - u0, zt, lo, (), ends=(.0, .0), moss=moss); [plinth(ctx, frame(o, R[:, 0] * s), d - .05 - w0, zt, lo, (), ends=(.045, 0.) if s < 0 else (0., .045), moss=moss) for o, s in ((P(u0 + .05, 0, w0), -1), (P(u1 - .05, 0, d - .05), 1))]

def flags_on(ctx, fr, u0, u1, w0, w1, zt, th=.12, n=None, mat=LIME, moss=.12):
    b = ctx.b; nu = n or max(1, int(round((u1 - u0) / .8))); nw = max(1, int(round((w1 - w0) / .7)))
    for i in range(nu):
        for j in range(nw): bx(b, fr, u0 + (u1 - u0) * i / nu + .003, u0 + (u1 - u0) * (i + 1) / nu - .003, zt - th, zt - .001 * ((i + j) % 2), w0 + (w1 - w0) * j / nw + .003, w0 + (w1 - w0) * (j + 1) / nw - .003, mat, ctx.sd("fl"), moss=moss, **HW)

def side_boards(ctx, o, d, L, zt, top, t=.028, mat=TIMBER, light=None):
    """Closed board screen, seen from both sides. o = start point (x, y), d = horizontal direction, top(s) = height along it. light = (s0, s1, z0, z1) of a small fixed light."""
    b = ctx.b; d = np.array([*d, 0.]); q = (np.array([*o, 0.]), np.stack([d, (0, 0, 1), np.cross(d, (0, 0, 1))], 1)); xs = np.r_[0, np.cumsum(split_len(L, .15, .20, np.random.default_rng(ctx.sd("sb"))))]
    for a, c in zip(xs[:-1], xs[1:]):
        segs = [(zt, min(top(a), top(c)) - .01)]
        if light and a < light[1] - .02 and c > light[0] + .02: segs = [(zt, light[2]), (light[3], segs[0][1])]
        for z0, z1 in segs: bx(b, q, a + .003, c - .003, z0 + .015, z1, -t, 0, mat, ctx.sd("sbd"), "v", r=.004, jit=.0015, grime=.5)
    for z in (zt + .22, min(top(0), top(L)) - .22): bx(b, q, .0, L, z - .045, z + .045, -t - .030, -t + .002, mat, ctx.sd("sr"), r=.006)
    if light:
        s0, s1, z0, z1 = xs[np.searchsorted(xs, light[0] + .02) - 1], xs[min(len(xs) - 1, np.searchsorted(xs, light[1] - .02))], light[2], light[3]; [bx(b, q, a, c, e, g, -t - .02, .02, mat, ctx.sd("sl"), gr, r=.005) for a, c, e, g, gr in ((s0 - .05, s0 + .012, z0 - .05, z1 + .05, "v"), (s1 - .012, s1 + .05, z0 - .05, z1 + .05, "v"), (s0, s1, z0 - .05, z0 + .012, "u"), (s0, s1, z1 - .012, z1 + .05, "u"))]; glass(b, q, rect(s0, s1, z0, z1), -t / 2, 3); bx(b, q, (s0 + s1) / 2 - .014, (s0 + s1) / 2 + .014, z0, z1, -t, .004, mat, ctx.sd("sm"), "v", r=.003)
    ctx.hull(q, 0, L, zt, min(top(0), top(L)), -t - .02, .02)

def storm_porch(ctx, f, fr, L, P, gz, pm, w, info):
    """Raised landing with steps, two posts and its own roof; one side boarded against the weather. The door behind stays walkable."""
    b = ctx.b; O, R = fr; ext = f.get("ext", .38); u0, u1 = f["u"] - f.get("ext0", ext), f["u"] + f["w"] + f.get("ext1", ext); d = f.get("dep", 1.45); zt = f.get("top", 0.); way = f.get("steps", "-"); wall_ = f.get("weather", "+" if way == "-" else "-"); g = gz(*P((u0 + u1) / 2, 0, d)[:2]); lo = g - .40; ze = zt + f.get("h", 2.45); cv = f.get("cover", "clay"); kind = f.get("roof", "pent")
    if f.get("base", "stone") == "stone": bx(b, fr, u0 + .06, u1 - .06, lo, zt - .13, -.02, d - .10, RUBBLE, ctx.sd("pc"), r=0, grime=.6); masonry_block(ctx, fr, P, u0, u1, d, lo, zt - .12); flags_on(ctx, fr, u0 - .04, u1 + .04, .0, d + .04, zt); ctx.hull(fr, u0, u1, lo, zt, 0, d)
    else:                                                                       # timber landing on short posts
        for q in np.linspace(.09, d - .06, 2): bx(b, fr, u0, u1, zt - .20, zt - .036, q - .05, q + .05, TIMBER, ctx.sd("lb"), r=.008)
        for u in np.linspace(u0 + .09, u1 - .09, 2): bx(b, fr, u - .08, u + .08, g + .02, zt - .20, d - .15, d + .01, TIMBER, ctx.sd("lp"), "v", r=.012); bx(b, fr, u - .15, u + .15, g - .35, g + .05, d - .22, d + .08, LIME, ctx.sd("lf"), moss=.3, **HW)
        e = np.r_[0, np.cumsum(split_len(u1 - u0, .14, .19, np.random.default_rng(ctx.sd("ld"))))]; [bx(b, fr, u0 + a + .003, u0 + c - .003, zt - .036, zt, .0, d + .03, TIMBER, ctx.sd("ldk"), "w", r=.004, grime=.45) for a, c in zip(e[:-1], e[1:])]; ctx.hull(fr, u0, u1, zt - .2, zt, 0, d)
    n = max(1, int(round((zt - g) / .165))); rise = (zt - g) / n; tr = .29; run = (n - 1) * tr; sk = "stone" if f.get("base", "stone") == "stone" else "timber"; W = min(d - .10, f.get("step_w", 1.25)); U = f.get("rail", True)
    if n > 1 and way == "-": stair(ctx, (P(u0 - run, g, d - .01), R), W, n - 1, rise, tr, sk, sk == "stone", rail=["out"] if U else None)
    elif n > 1 and way == "+": stair(ctx, (P(u1 + run, g, d - .01 - W), R @ np.diag([-1, 1, -1.])), W, n - 1, rise, tr, sk, sk == "stone", rail=["in"] if U else None)
    elif n > 1: W = f.get("step_w", f["w"] + .30); uc = f["u"] + f["w"] / 2; ud = -R[:, 2]; stair(ctx, (P(uc + W / 2, g, d + run), np.stack([ud, (0, 0, 1), np.cross(ud, (0, 0, 1))], 1)), W, n - 1, rise, tr, sk, sk == "stone", rail=["in", "out"] if U and n > 3 else None)
    if n > 1: info.setdefault("stairs", []).append(dict(rise=rise, tread=tr, run=run, side=f["side"], wing=w["name"]))
    pt = math.radians(f.get("pitch_deg", 24 if kind == "pent" else 42)); T = math.tan(pt); wp = d - .09; bw = .12; K = dict(r=.010, jit=.003, grime=.5)
    for s in (0, 1): u = (u0 + .08, u1 - .08)[s]; bx(b, fr, u - bw / 2, u + bw / 2, zt, ze - .10, wp - bw / 2, wp + bw / 2, TIMBER, ctx.sd("pp"), "v", **K); ctx.hull(fr, u - bw / 2, u + bw / 2, zt, ze - .1, wp - bw / 2, wp + bw / 2)
    bx(b, fr, u0 - .05, u1 + .05, ze - .12, ze + .02, wp - .07, wp + .07, TIMBER, ctx.sd("pb"), **K); um = (u0 + u1) / 2
    for s in (0, 1): u, sg = (u0 + .08, 1) if s == 0 else (u1 - .08, -1); strut(b, P(u + sg * .04, ze - .52, wp), P(u + sg * .44, ze - .10, wp), .07, .09, TIMBER, ctx.sd("pk"), up=R[:, 2], r=.008)
    if kind == "pent":
        ov = .16; zl = ze - (.26 - .09) * T + .045 - .03; zz = lambda q: ze + .03 + (wp - q) * T; pl = Plane(np.r_[P(u0 - ov, 0, d + .17)[:2], zz(d + .17)], R[:2, 0], -R[:2, 2], T); lay_plane(ctx, pl, [P(u, 0, q)[:2] for u, q in ((u0 - ov, d + .17), (u1 + ov, d + .17), (u1 + ov, .0), (u0 - ov, .0))], cv, tails=(d + .17) / math.cos(pt) - .05)
        for u in (u0 - ov - .004, u1 + ov + .004): bargeboard(ctx, P(u, zz(d + .20) + .015, d + .20), P(u, zz(0) + .015, .0))
        bx(b, fr, u0 - ov, u1 + ov, zz(0) + .10, zz(0) + .21, -.01, .05, COPPER, ctx.sd("fl"), r=.004); bx(b, fr, u0, u1, zz(.05) - .16, zz(.05) - .01, -.01, .08, TIMBER, ctx.sd("wp"), **K); top = lambda q: zz(q) - .02
    else:
        hw = (u1 - u0) / 2 + .22; zz = lambda u: ze + .02 + ((u1 - u0) / 2 + .02 - abs(u - um)) * T; zr = zz(um); ov = .22
        for s in (-1, 1): up = -s * R[:2, 0]; e = np.array([up[1], -up[0]]); ue = um + s * hw; pl = Plane(np.r_[P(ue, 0, 0)[:2], zz(ue)], e, up, T); lay_plane(ctx, pl, [P(u, 0, q)[:2] for u, q in ((ue, .0), (ue, d + ov), (um, d + ov), (um, .0))], cv)
        h = DECK / math.cos(pt) + .01; ridge(ctx, P(um, zr + h, d + ov + .01), P(um, zr + h, .0), cv, T); [bargeboard(ctx, P(um + s * (hw + .03), zz(um + s * (hw + .03)) + .015, d + ov + .004 + .003 * (s > 0)), P(um, zr + .015, d + ov + .004 + .003 * (s > 0))) for s in (-1, 1)]; bx(b, fr, um - .07, um + .07, zr - .20, zr + .10, d + ov - .02, d + ov + .034, TIMBER, ctx.sd("ap"), "v", r=.006)
        xs = np.linspace(u0 + .02, u1 - .02, max(4, int((u1 - u0) / .17)) + 1)
        for a, c in zip(xs[:-1], xs[1:]):
            q = [(x, max(zz(x) - .01, ze + .03)) for x in ((c - .003, um, a + .003) if a + .003 < um < c - .003 else (c - .003, a + .003))]; prism(b, np.array([(a + .003, ze + .015), (c - .003, ze + .015), *q]), (O + R[:, 2] * (wp + .015), R), .03, TIMBER, ctx.sd("gb"), math.pi / 2, grime=.5)
        for u in (u0 + .08, u1 - .08): bx(b, fr, u - .06, u + .06, ze - .12, ze + .02, .0, wp, TIMBER, ctx.sd("sp"), "w", **K)
        top = lambda q: ze - .11
    for s, u in (("-", u0 + .08), ("+", u1 - .08)):
        if s == wall_: side_boards(ctx, P(u, 0, .0)[:2], R[:2, 2], wp - bw / 2, zt, lambda q: top(q), light=(d * .30, d * .62, zt + 1.15, zt + 1.75) if f.get("light", True) else None)
        elif s != way: railing(ctx, P(u, zt, .02), P(u, zt, wp - bw / 2), 1.0, f.get("rail_style", "baluster"), posts=False)
    if way != "front": railing(ctx, P(u0 + .14, zt, wp), P(u1 - .14, zt, wp), 1.0, f.get("rail_style", "baluster"), posts=False)
    ctx.clear_box(f"porch.{f['side']}", fr, f["u"] + .10, f["u"] + f["w"] - .10, zt + .02, zt + 2.05, .02, d - .2)

def side_gaps(info, w, s, pad=.16): return sorted((o["u"] - pad, o["u"] + o["w"] + pad) for o in info["openings"] if (o["wing"], o["side"], o["floor"]) == (w["name"], s, 0) and o["sill"] < .1 and o["type"] not in ("bare", "blocked"))
def free_runs(L, gaps, a=0., c=None):
    cur, out = a, []
    for g in list(gaps) + [(L if c is None else c,) * 2]:
        if g[0] - cur > .2: out.append((cur, g[0]))
        cur = max(cur, g[1])
    return out
def damp_course(ctx, f, fr, L, P, gz, pm, w, info):
    """Projecting slate course over the plinth, with iron air grates below it."""
    b = ctx.b; v = f.get("v", .30); skip = sorted([tuple(q) for q in f.get("skip", ())] + side_gaps(info, w, f["side"]))
    for a, c in free_runs(L, skip, -.05, L + .05):
        n = max(1, int(round((c - a) / .55))); [bx(b, fr, a + (c - a) * i / n + .0015, a + (c - a) * (i + 1) / n - .0015, v, v + .032, -.05, .082 + .004 * ((i * 7) % 3), SLATE, ctx.sd("dc"), r=.004, jit=.002, grime=.4, wet=.15) for i in range(n)]
        for k in range(int((c - a) / 2.2)) if f.get("vents", True) else ():
            u = a + (c - a) * (k + .5) / int((c - a) / 2.2); z = v - .24; [bx(b, fr, p, q, e, g, .03, .062, IRON, ctx.sd("vf"), r=.004, grime=.7) for p, q, e, g in ((u - .17, u - .145, z, z + .17), (u + .145, u + .17, z, z + .17), (u - .17, u + .17, z - .012, z + .012), (u - .17, u + .17, z + .158, z + .182))]; bx(b, fr, u - .15, u + .15, z, z + .17, .02, .050, GRIT, ctx.sd("vd"), r=0, grime=1.); [bx(b, fr, u - .012 + q, u + .012 + q, z, z + .17, .03, .058, IRON, ctx.sd("vb"), "v", r=.003, grime=.7) for q in np.linspace(-.105, .105, 5)]

def mooring_rings(ctx, f, fr, L, P, gz, pm, w, info):
    b = ctx.b; r = f.get("r", .11)
    for u in f["at"]:
        v = f["v"]; q = f.get("w", .045); bx(b, fr, u - .06, u + .06, v - .06, v + .06, q - .02, q + .018, IRON, ctx.sd("rp"), r=.006, grime=.8); tube(b, [P(u, v + .012 * math.cos(t) * 2, q + .016 + .034 * math.sin(t)) for t in np.linspace(0, math.pi, 7)], .012, IRON, 6, ctx.sd("re"), grime=.8); tube(b, [P(u + r * math.sin(t), v - r + .012 + r * math.cos(t), q + .040 + .02 * math.sin(t / 2)) for t in np.linspace(0, 2 * math.pi, 18, endpoint=False)], .014, IRON, 7, ctx.sd("rr"), closed=True, grime=.8)

def flood_boards(ctx, f, fr, L, P, gz, pm, w, info):
    """Iron channels beside a door and the three boards that drop into them, hung up on hooks next to it."""
    b = ctx.b; u0, u1 = f["door"], f["door"] + f["w"]; z = f.get("top", 0.); [bx(b, fr, a, c, z + .004, z + .82, .035, e, IRON, ctx.sd("fc"), "v", r=.003, grime=.75) for s, uu in ((-1, u0), (1, u1)) for a, c, e in ((*sorted((uu + s * .10, uu + s * .108)), .10), (*sorted((uu + s * .040, uu + s * .108)), .043))]
    u, v = f["u"], f.get("v", .52); W = f["w"] + .14; h = f.get("off", .03)
    for i in range(3): bx(b, fr, u + .012 * i, u + W - .010 * i, v + .225 * i, v + .225 * i + .215, h + .012, h + .054, TARRED if i == 0 else P_GREEN if f.get("green", True) else TIMBER, ctx.sd("fb"), r=.006, jit=.002, grime=.6, wet=.2 if i == 0 else 0)
    for q in (u + .18, u + W - .18): [bx(b, fr, q - .02, q + .02, a, c, d, e, IRON, ctx.sd("fh"), gr, r=.003, grime=.8) for a, c, d, e, gr in ((v - .05, v + .74, h - .01, h + .010, "v"), (v - .022, v - .008, h - .01, h + .080, "w"), (v - .02, v + .07, h + .062, h + .076, "v"))]

def fenders(ctx, f, fr, L, P, gz, pm, w, info):
    """Tarred timbers that keep boats, barrels and carts off the masonry."""
    for u in f["at"]: g = gz(*P(u, 0, .1)[:2]); z1 = f["v"]; q = f.get("w", .05); bx(ctx.b, fr, u - .085, u + .085, g - .3, z1, q - .01, q + .14, TARRED, ctx.sd("fd"), "v", r=.022, jit=.006, grime=.6, wet=.2); [bx(ctx.b, fr, u - .10, u + .10, z, z + .05, q - .012, q + .150, IRON, ctx.sd("fs"), r=.004, grime=.8) for z in (g + .25, z1 - .22) if z < z1 - .1]; ctx.hull(fr, u - .085, u + .085, g, z1, 0, q + .14)

# ---------------------------------------------------------------- hillside
def step_base(ctx, f, fr, L, P, gz, pm, w, info):
    """Offset footing courses that follow the falling ground: the wall gets thicker towards the hill foot."""
    b = ctx.b; m = f.get("n", 2); hc = f.get("h", .30); pr = f.get("proud", .15); r = np.random.default_rng(ctx.sd("sb")); e0, e1 = f.get("ends", (True, True))
    for a, c in free_runs(L, sorted([tuple(q) for q in f.get("skip", ())] + side_gaps(info, w, f["side"], .30))):
        a0, c0 = a, c; us = a + np.r_[0, np.cumsum(split_len(c - a, .75, 1.1, r))]
        for i, (p, q) in enumerate(zip(us[:-1], us[1:])):
            g = max(gz(*P(p, 0, .2)[:2]), gz(*P(q, 0, .2)[:2])); gl = min(gz(*P(p, 0, .2)[:2]), gz(*P(q, 0, .2)[:2]))
            for j in range(m):
                t = math.ceil((g + .10 + hc * j) / .15) * .15
                if t > -.10: continue
                out = .045 + pr * (m - j) + r.uniform(-.006, .006); x0, x1 = p + (-out if a0 < .02 and i == 0 and e0 else .003), q + (out if c0 > L - .02 and i == len(us) - 2 and e1 else -.003); n = max(1, int(round((t - gl + .35) / .32))) if j == 0 else 1; z0 = gl - .35 if j == 0 else t - hc
                for k in range(n): bx(b, fr, x0, x1, z0 + (t - z0) * k / n + .003, z0 + (t - z0) * (k + 1) / n - .003, -.02, out, LIME, ctx.sd("st"), moss=.35, wet=.1, **HW)
                ctx.hull(fr, x0, x1, z0, t, 0, out)

def ret_wall(ctx, f, fr, L, P, gz, pm, w, info):
    """Free retaining wall from p0 to p1 (world x, y) with a stepped coping, weep holes and dressed ends. low = side of the lower ground: +1 = right of the direction p0 -> p1."""
    b = ctx.b; p0, p1 = np.array(f["p0"], float), np.array(f["p1"], float); d = p1 - p0; Lw = float(np.hypot(*d)); d /= Lw; t = f.get("t", .46); q = frame((*p0, 0), (d[1], -d[0], 0)); O, R = q; za, zb = f["z"]; n = f.get("n", max(1, int(round(abs(zb - za) / .32)) + 1)); lo = f.get("lo", min(gz(*p0), gz(*p1)) - .5); wf = damp(ctx, q, lo + .5, 99.)
    back = lambda l: (O + R @ np.array([l, 0, -t]), R @ np.diag([-1, 1, -1.])); us = np.linspace(0, Lw, n + 1); zs = np.linspace(za, zb, n) if n > 1 else [za]
    for i in range(n):
        a, c, z = us[i], us[i + 1], float(zs[i]); surf(ctx, q, a, c, lo, z - .115, [], RUBBLE, .016, .3, wf, ends=False); surf(ctx, back(Lw), Lw - c, Lw - a, lo, z - .115, [], RUBBLE, .016, .3, wf, ends=False); m = max(1, int(round((c - a) / .72))); ea, ec = (.05 if i == 0 or zs[i - 1] < z - .01 else 0), (.05 if i == n - 1 or zs[i + 1] < z - .01 else 0)
        if f.get("flush"): ea, ec = (0 if i == 0 else ea), (0 if i == n - 1 else ec)                                # rows of houses: the coping stops at the plot line
        for k in range(m): bx(b, q, a + (c - a) * k / m + .003 - (ea if k == 0 else 0), a + (c - a) * (k + 1) / m - .003 + (ec if k == m - 1 else 0), z - .12, z, -t - .05, .05, LIME, ctx.sd("cp"), moss=.25, **HW)
        ctx.hull(q, a, c, lo, z, -t, 0)
        for e, zn, s in ((a, zs[i - 1] if i else lo, 1), (c, zs[i + 1] if i < n - 1 else lo, -1)):          # dressed end where a section stands higher than its neighbour
            if zn > z - .05 or (e in (0, Lw) and not f.get("ends", (True, True))[0 if e == 0 else 1]): continue
            z0 = zn - .12 if zn > lo else lo; h = z - .12 - z0; m = max(1, int(round(h / .30)))
            for k in range(m): l_ = .34 if k % 2 else .24; bx(b, q, *sorted((e, e + s * l_)), z0 + h * k / m + .003, z0 + h * (k + 1) / m - .003, -t - .018, .018, LIME, ctx.sd("we"), moss=.2, **HW)
    for u in np.arange(.9, Lw - .5, 1.7) if f.get("weeps", True) else ():
        z = np.interp(u, (0, Lw), (za, zb)) * .35 + (lo + .5) * .65; tube(b, [P_ for P_ in (O + R @ np.array([u, z, -.05]), O + R @ np.array([u, z - .01, .035]))], .045, CLAY, 10, ctx.sd("wh"), grime=.7); tube(b, [O + R @ np.array([u, z, -.04]), O + R @ np.array([u, z - .008, .0355])], .034, GRIT, 10, 1, grime=1.)
    info.setdefault("conn", []).append((f.get("name", "retaining_wall"), tuple(np.round((*p1, zb), 3).tolist()), tuple(np.round((*d, 0), 3).tolist())))

def bridge(ctx, f, fr, L, P, gz, pm, w, info):
    """Short gangway from an upper door to the ground behind, resting on a stone abutment."""
    z = f["floor"] * w["storey"] + f.get("dz", 0.); u0, u1, d = f["u0"], f["u1"], f["dep"]; gallery(ctx, fr, u0, u1, z, d, None, f.get("rail", "baluster"), [(u0, u1)], bays=9.); bx(ctx.b, fr, u0 - .20, u1 + .20, z - .75, z - .20, d - .35, d + .10, LIME, ctx.sd("ab"), moss=.2, **HW); ctx.hull(fr, u0 - .2, u1 + .2, z - .75, z - .2, d - .35, d + .1)
    for u in (u0 + .1, u1 - .1): strut(ctx.b, P(u, z - .24, -.02), P(u, z - .24, d + .02), .09, .14, TIMBER, ctx.sd("bs"), up=(0, 0, 1), r=.008)

# ---------------------------------------------------------------- repairs
def brick_fill(ctx, fr, u0, u1, v0, v1, w, seed, tooth=.11, mat=BRICK_NEW, bed=PLASTER_NEW, ch=.075, top=None):
    """Running-bond brickwork with a toothed edge, laid course by course. top(u) limits it under an arch."""
    b = ctx.b; r = np.random.default_rng(seed); n = max(1, int(round((v1 - v0) / ch))); ch = (v1 - v0) / n; bl = .222
    for k in range(n):
        e0, e1 = (u0 - (tooth if k % 2 else 0) * r.uniform(.7, 1.2), u1 + (tooth if (k + 1) % 2 else 0) * r.uniform(.7, 1.2)); z = v0 + k * ch
        if top is not None:
            xs = np.linspace(u0, u1, 41); ok = xs[np.array([top(x) for x in xs]) > z + ch - .004]
            if len(ok) < 3: continue
            e0, e1 = max(e0, ok[0]), min(e1, ok[-1])
        bx(b, fr, e0, e1, z, z + ch, w - .10, w - .006, bed, ctx.sd("bb"), r=0, grime=.35, shade=.5); x = e0 - (bl / 2 if k % 2 else 0)
        while x < e1 - .02:
            a, c = max(x, e0), min(x + bl, e1); x += bl
            if c - a > .035: bx(b, fr, a + .005, c - .005, z + .005, z + ch - .005, w - .08, w + r.uniform(-.002, .004), mat, ctx.sd("bk"), r=.005, jit=.002, grime=.25 + .3 * r.random())

def ring_mesh(ctx, fr, outer, inner, w_out, w_mid, w_in, mat, seed, uv=None):
    """Flat collar between two closed outlines with the same number of points: outer edge sunk into the wall, inner edge turned back."""
    O, R = fr; n = len(outer); f = lambda t: outer * (1 - t) + inner * t; L_ = [(f(0.), w_out), (f(.12), w_mid * .75), (f(.5), w_mid), (f(.94), w_mid * .9), (f(1.), w_mid * .35), (f(1.0), w_in)]; V = np.concatenate([np.c_[p, np.full(n, q)] for p, q in L_]); r = np.random.default_rng(seed); V[n:4 * n, 2] += r.normal(0, .0012, 3 * n); i = np.arange(n); j = (i + 1) % n; F = np.concatenate([np.stack([k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i], 1) for k in range(len(L_) - 1)]); W = V @ R.T + O
    ctx.b.add(W, F, (V[:, :2] / TILE_M[mat])[F], [0, 0, .28, .5], mat)
def wobble(u0, u1, v0, v1, seed, n=44, amp=.10, sq=3.2):
    """Irregular rounded outline inside a rectangle, counter-clockwise."""
    t = np.arange(n) * 2 * math.pi / n; r = np.random.default_rng(seed); k = 1 + amp * sum(r.uniform(.3, 1) * np.sin(m * t + r.uniform(0, 6.28)) / (m ** .6) for m in (2, 3, 5, 7)) * .5; c, s = np.cos(t), np.sin(t); q = (np.abs(c) ** sq + np.abs(s) ** sq) ** (-1 / sq); return np.stack([(u0 + u1) / 2 + (u1 - u0) / 2 * c * q * np.minimum(k, 1.12), (v0 + v1) / 2 + (v1 - v0) / 2 * s * q * np.minimum(k, 1.12)], 1)

def patch(ctx, f, fr, L, P, gz, pm, w, info):
    """Repairs on the face of a wall. kind: brick, stone, lime, boards."""
    b = ctx.b; k = f["kind"]; u0, v0 = f["u"], f["v"]; u1, v1 = u0 + f["w"], v0 + f["h"]; sd = ctx.sd("pt"); r = np.random.default_rng(sd); O, R = fr; base = f.get("w0", 0.)
    if k == "brick": brick_fill(ctx, fr, u0, u1, v0, v1, base + .024, sd, mat=BRICK_NEW if f.get("new", True) else BRICKFACE)
    elif k == "stone":                                                          # squared new stones let into the old work
        n = max(1, int(round((v1 - v0) / .27)))
        for j in range(n):
            e = .12 if j % 2 else 0; xs = u0 - e + np.r_[0, np.cumsum(split_len(u1 - u0 + 2 * e if (j % 2) else u1 - u0, .34, .62, r))]
            for a, c in zip(xs[:-1], xs[1:]): bx(b, fr, a + .005, c - .005, v0 + (v1 - v0) * j / n + .005, v0 + (v1 - v0) * (j + 1) / n - .005, base - .10, base + .022 + r.uniform(-.004, .006), LIME_NEW, ctx.sd("ns"), hewn=True, r=.012, amp=.003, chips=.006, grime=.18)
            bx(b, fr, xs[0], xs[-1], v0 + (v1 - v0) * j / n, v0 + (v1 - v0) * (j + 1) / n, base - .10, base + .013, PLASTER_NEW, ctx.sd("nm"), r=0, grime=.2, shade=.5)
    elif k == "lime":
        p = wobble(u0, u1, v0, v1, sd); c = p.mean(0); n = len(p); mat = dict(fresh=PLASTER_NEW, white=PLASTER)[f.get("mat", "fresh")]; L_ = [(1., -.012), (.955, .010), (.86, .016), (.55, .015), (.25, .017)]; V = np.concatenate([np.c_[c + (p - c) * q, np.full(n, base + z)] for q, z in L_] + [np.array([[*c, base + .016]])]); V[n:-1, 2] += np.random.default_rng(sd + 1).normal(0, .0016, 4 * n); i = np.arange(n); j = (i + 1) % n; F = np.concatenate([np.stack([m * n + i, m * n + j, (m + 1) * n + j, (m + 1) * n + i], 1) for m in range(4)] + [np.stack([4 * n + i, 4 * n + j, np.full(n, 5 * n), np.full(n, -1)], 1)]); W = V @ R.T + O; b.add(W, F, (V[:, :2] / TILE_M[mat] + .37)[np.maximum(F, 0)], [0, 0, .12, .62], mat)
    elif k == "boards":
        xs = u0 + np.r_[0, np.cumsum(split_len(u1 - u0, .15, .20, r))]
        for a, c in zip(xs[:-1], xs[1:]):
            z0, z1 = v0 + r.uniform(-.05, .03), v1 + r.uniform(-.03, .05); bx(b, fr, a + .003, c - .003, z0, z1, base - .004, base + .024 + r.uniform(-.002, .003), TIMBER_NEW, ctx.sd("nb"), "v", r=.004, jit=.0015, grime=.2); [bx(b, fr, u - .006, u + .006, z - .006, z + .006, base + .02, base + .031, IRON, 1, r=0, grime=.8) for z in (z0 + .08, (z0 + z1) / 2, z1 - .08) for u in (a + .04, c - .04)]

def bare(ctx, f, fr, L, P, gz, pm, w, info):
    """Plaster gone, masonry showing: the sheet has a real hole there (spec key 'bare' of the opening list); this builds the wall behind and the lime fillet round it."""
    u0, u1, v0, v1 = f["u"], f["u"] + f["w"], f["v"], f["v"] + f["h"]; sd = ctx.sd("br"); q = (fr[0] - fr[1][:, 2] * .026, fr[1]); m = .10; inn = wobble(u0 + m, u1 - m, v0 + m, v1 - m, sd, 56, .16); c = inn.mean(0); d = inn - c; ln = np.linalg.norm(d, axis=1)[:, None]; s = np.minimum(np.maximum(np.abs(d[:, :1]) / ((u1 - u0) / 2 + .03), np.abs(d[:, 1:]) / ((v1 - v0) / 2 + .03)), 9); out = c + d / np.maximum(s, 1e-3)          # outer edge lies just outside the rectangular hole
    if f.get("mat", "brick") == "brick": brick_fill(ctx, (fr[0], fr[1]), u0 - .02, u1 + .02, v0 - .02, v1 + .02, -.024, sd, 0., BRICKFACE, PLASTER, f.get("ch", .078))
    else: surf(ctx, q, u0 - .05, u1 + .05, v0 - .05, v1 + .05, [], RUBBLE, .010, .12, lambda P_: np.broadcast_to([.05, .04, .55, .5], (len(P_), 4)), ends=False)
    ring_mesh(ctx, fr, out, inn, -.010, .009, -.035, f.get("rim", PLASTER_NEW), sd)

def crack(ctx, f, fr, L, P, gz, pm, w, info):
    """Settlement crack raked out and filled with fresh lime, held by iron staples."""
    p = np.array(f["pts"], float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; m = max(8, int(s[-1] / .045)); t = np.linspace(0, s[-1], m); r = np.random.default_rng(ctx.sd("ck")); q = np.stack([np.interp(t, s, p[:, 0]), np.interp(t, s, p[:, 1])], 1); w_ = np.convolve(np.pad(r.normal(0, 1, m), 4, mode="edge"), np.hanning(9) / 4, "valid"); q[1:-1, 0] += (w_ * .045)[1:-1]; q[1:-1] += r.normal(0, .007, (m - 2, 2)); g = np.gradient(q, axis=0); g /= np.linalg.norm(g, axis=1)[:, None]; nn = np.stack([-g[:, 1], g[:, 0]], 1); h = (f.get("width", .045) * .62 * (.45 + 1.1 * r.random(m)) * np.sin(np.linspace(.25, math.pi - .25, m)) ** .5)[:, None] / 2; b0 = f.get("w0", 0.); O, R = fr
    V = np.concatenate([np.c_[q - nn * h * 1.4, np.full(m, b0 - .012)], np.c_[q - nn * h, np.full(m, b0 + .006)], np.c_[q + nn * h, np.full(m, b0 + .006)], np.c_[q + nn * h * 1.4, np.full(m, b0 - .012)]]); i = np.arange(m - 1); F = np.concatenate([np.stack([k * m + i + 1, k * m + i, (k + 1) * m + i, (k + 1) * m + i + 1], 1) for k in range(3)]); W = V @ R.T + O; a = V[F[0]]; F = F if (a[1, 0] - a[0, 0]) * (a[2, 1] - a[0, 1]) - (a[1, 1] - a[0, 1]) * (a[2, 0] - a[0, 0]) > 0 else F[:, ::-1]; ctx.b.add(W, F, (V[:, :2] / TILE_M[PLASTER])[F], [0, .04, .55, .42], PLASTER)
    for k in range(1, int(s[-1] / .55) + 1) if f.get("staples", True) else (): j = min(m - 1, int(m * k / (int(s[-1] / .55) + 1))); c, a = q[j], nn[j]; e = np.array([c - a * .17, c + a * .17]); strut(ctx.b, O + R @ np.array([*e[0], b0 + .026]), O + R @ np.array([*e[1], b0 + .026]), .022, .016, IRON, ctx.sd("sp"), up=R[:, 2], r=.003, grime=.8); [strut(ctx.b, O + R @ np.array([*x, b0 - .02]), O + R @ np.array([*x, b0 + .033]), .022, .022, IRON, ctx.sd("sq"), up=(0, 0, 1), r=.003, grime=.8) for x in e]

def props(ctx, f, fr, L, P, gz, pm, w, info):
    """Raking shores: long timbers that hold a leaning wall, on sole plates with folding wedges."""
    b = ctx.b; O, R = fr; K = dict(r=.012, jit=.003, grime=.3)
    for u in f["at"]:
        v, d = f["v"], f["dep"]; g = gz(*P(u, 0, d)[:2]); bx(b, fr, u - .12, u + .12, v - 1.5, v + .55, -.012, .10, TIMBER_NEW, ctx.sd("sw"), "v", **K); bx(b, fr, u - .08, u + .08, v - .02, v + .16, .10, .20, TIMBER_NEW, ctx.sd("sn"), **K); a0 = P(u, v - .10, .13); a1 = P(u, g + .12, d); strut(b, a0, a1, .15, .17, TIMBER_NEW, ctx.sd("sr"), up=R[:, 0], **K); strut(b, P(u, v - 1.25, .13), P(u, g + .13, d - .42), .12, .14, TIMBER_NEW, ctx.sd("sr"), up=R[:, 0], **K)
        bx(b, fr, u - .20, u + .20, g - .03, g + .055, d - .85, d + .32, TIMBER_NEW, ctx.sd("so"), "w", **K); bx(b, fr, u - .10, u + .10, g + .05, g + .15, d + .07, d + .20, TIMBER_NEW, ctx.sd("sc"), **K); [strut(b, P(u - .16, g + .075 + s * .02, d + .02 + s * .02), P(u + .16, g + .10 - s * .02, d + .02 + s * .02), .05, .04, TIMBER, ctx.sd("wd"), r=.004) for s in (-1, 1)]
        for t in (.30, .62): c0, c1 = P(u, v - .10 + (g + .22 - v) * t, .13 + (d - .13) * t), P(u, v - 1.25 + (g + 1.38 - v) * t, .13 + (d - .55) * t); [strut(b, c0 + R[:, 0] * s * .088, c1 + R[:, 0] * s * .074, .026, .12, TIMBER_NEW, ctx.sd("st"), up=R[:, 1], r=.004) for s in (-1, 1)]
        ctx.hulls.append([tuple(P(u + s, y, q)) for s in (-.08, .08) for y, q in ((v + .05, .1), (v - .2, .1), (g + .25, d + .08), (g, d + .08), (g, d - .12))])

def tin_patch(ctx, f, fr, L, P, gz, pm, w, info):
    """Copper sheet slipped under the course above and nailed over broken tiles."""
    pl = info["planes"][w["name"]][f.get("plane", 0)]; R = pl.R; O = pl.O + R[:, 2] * DECK; a, c, W, H = f["a"], f["c"], f.get("w", .8), f.get("h", .62); z0, z1 = f.get("lift", .082), .040; th = math.atan2(z1 - z0, H); q = (O + R @ np.array([a, c, z0]), R @ rot("x", th)); bx(ctx.b, q, 0, W, 0, H, -.004, .002, COPPER, ctx.sd("tn"), "v", r=.001, grime=.3); bx(ctx.b, q, -.004, W + .004, -.012, .006, -.030, .003, COPPER, ctx.sd("tn"), r=.002, grime=.4); [blob(ctx.b, q[0] + q[1] @ np.array([x, y, .004]), (.009, .009, .004), IRON, 1, 1, amp=0, grime=.6) for x in np.linspace(.05, W - .05, 4) for y in (.04,)]

def rail(ctx, f, fr, L, P, gz, pm, w, info):
    """Rail along a terrace or dock edge, parallel to the wall (u0..u1 at distance w) or square to it (at u, from w0 to w1)."""
    z = f.get("z", 0.); a, c = (P(f["u0"], z, f["off"]), P(f["u1"], z, f["off"])) if "u0" in f else (P(f["u"], z, f["w0"]), P(f["u"], z, f["w1"])); railing(ctx, a, c, 1.0, f.get("style", "baluster"))

def dock(ctx, f, fr, L, P, gz, pm, w, info):
    """Raised stone dock or stoop along a wall, at floor level."""
    u0, u1, d, zt = f["u0"], f["u1"], f["dep"], f.get("z", 0.); lo = min(gz(*P(u0, 0, d)[:2]), gz(*P(u1, 0, d)[:2])) - .40; bx(ctx.b, fr, u0 + .06, u1 - .06, lo, zt - .15, -.02, d - .10, RUBBLE, ctx.sd("dk"), r=0, grime=.6); masonry_block(ctx, fr, P, u0, u1, d, lo, zt - .14); flags_on(ctx, fr, u0 - .05, u1 + .05, d - .40, d + .05, zt, .14, max(1, int(round((u1 - u0) / 1.1)))); flags_on(ctx, fr, u0 - .05, u1 + .05, 0., d - .40, zt - .004, .13); ctx.hull(fr, u0, u1, lo, zt, 0, d)

def side_stair(ctx, f, fr, L, P, gz, pm, w, info):
    """Stone street stair climbing along +y between two ground levels, x0..x1 wide."""
    n = int(round((f["z1"] - f["z0"]) / .172)); rise = (f["z1"] - f["z0"]) / n; tr = (f["y1"] - f["y0"]) / (n - 1); stair(ctx, (np.array([f["x1"], f["y0"], f["z0"]]), np.stack([(0, 1, 0), (0, 0, 1), (1, 0, 0)], 1).astype(float)), f["x1"] - f["x0"], n - 1, rise, tr, "stone", True, rail=f.get("rail")); info.setdefault("stairs", []).append(dict(rise=rise, tread=tr, run=tr * (n - 1), side="E", wing=w["name"]))
    n2 = max(1, int(round((f["x1"] - f["x0"]) / .85))); [bx(ctx.b, (np.zeros(3), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]])), f["x0"] + (f["x1"] - f["x0"]) * i / n2 + .003, f["x0"] + (f["x1"] - f["x0"]) * (i + 1) / n2 - .003, f["z1"] - .16, f["z1"], -f["y1"] - .75, -f["y1"] + .02, LIME, ctx.sd("tl"), moss=.12, **HW) for i in range(n2)]; ctx.hbox(f["x0"], f["x1"], f["y1"], f["y1"] + .75, f["z0"], f["z1"])

def abutment(ctx, f, fr, L, P, gz, pm, w, info):
    """Stone block that carries the far end of a gangway."""
    u0, u1, w0, w1, z = f["u0"], f["u1"], f["w0"], f["w1"], f["z"]; lo = min(gz(*P(u0, 0, w1)[:2]), gz(*P(u0, 0, w0)[:2])) - .5; bx(ctx.b, fr, u0 + .04, u1 - .04, lo, z - .22, w0 + .04, w1 - .04, RUBBLE, ctx.sd("ab"), r=.01, grime=.55, moss=.15); flags_on(ctx, fr, u0, u1, w0, w1, z - .20, .16); [bx(ctx.b, fr, u0 + .12, u1 - .12, z - .22, z - .001, w1 - .30, w1 + .02, LIME, ctx.sd("as"), moss=.1, **HW)]; ctx.hull(fr, u0, u1, lo, z, w0, w1)

def hill_base(ctx, f, fr, L, P, gz, pm, w, info):
    """Masonry box under the uphill part of a house on piles."""
    F0 = (np.zeros(3), np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0.]])); x0, x1, y0, y1 = w["x"], w["x"] + w["w"], f["y0"], f["y1"]; lo = min(gz(x0, y0), gz(x0, y1)) - .5; bx(ctx.b, F0, x0 + .02, x1 - .02, lo, -.36, -y1 + .02, -y0, RUBBLE, ctx.sd("hb"), r=0, grime=.5, moss=.12); ctx.hbox(x0, x1, y0, y1, lo, -.2)
    for q, l in ((frame((x0, y0, 0), (0, -1, 0)), x1 - x0), (frame((x1, y0, 0), (1, 0, 0)), y1 - y0), (frame((x1, y1, 0), (0, 1, 0)), x1 - x0), (frame((x0, y1, 0), (-1, 0, 0)), y1 - y0)): plinth(ctx, q, l, -.205, -.37, proud=.05)
    for s in (0, 1):
        x = x0 if s == 0 else x1; n = int((-.37 - lo) / .30); [hew(ctx.b, (.42 if k % 2 else .28, .28 if k % 2 else .42, (-.37 - lo) / n - .008), (x + (.21 if k % 2 else .14) * (1 if s == 0 else -1) + (-.02 if s == 0 else .02), y0 + (.14 if k % 2 else .21) - .02, lo + (-.37 - lo) * (k + .5) / n), I3, LIME, ctx.sd("hq"), r=.014, amp=.004, chips=.012, moss=.2, grime=.5) for k in range(n)]

def prior_lintel(ctx, f, fr, L, P, gz, pm, w, info):
    """Old shop beam left in the wall above a narrowed opening, with its two bearing stones."""
    u0, u1, v = f["u0"], f["u1"], f["v"]; bx(ctx.b, fr, u0, u1, v, v + .20, -.12, .034, TIMBER, ctx.sd("ol"), r=.014, jit=.006, grime=.7); [bx(ctx.b, fr, a, a + .22, v - .20, v - .004, -.12, .030, LIME, ctx.sd("os"), **HW) for a in (u0 + .02, u1 - .24)]

def toothing(ctx, f, fr, L, P, gz, pm, w, info):
    """Bonding stones where new brickwork is tied into the old rubble."""
    n = int(round((f["v1"] - f["v0"]) / .29)); r = np.random.default_rng(ctx.sd("tt")); h = (f["v1"] - f["v0"]) / n
    for k in range(n): a, c = (.12, .34) if k % 2 else (.34, .12); bx(ctx.b, fr, f["u"] - a * r.uniform(.85, 1.15), f["u"] + c * r.uniform(.85, 1.15), f["v0"] + h * k + .004, f["v0"] + h * (k + 1) - .004, -.12, .026 + r.uniform(-.004, .004), LIME_NEW, ctx.sd("ts"), hewn=True, r=.013, amp=.003, chips=.006, grime=.2)

def arch_fill(ctx, f, fr, L, P, gz, pm, w, info):
    """Walls up single bays of an arcade; same n, pier, h and arch as the arcade feature."""
    n, pw = f["n"], f["pier"]; aw = (L - pw * (n + 1)) / n; top, rise = f["h"], min(f["arch"], aw / 2)
    for i in f["bays"]:
        a, c = pw + i * (aw + pw), pw + i * (aw + pw) + aw; q = (fr[0] - fr[1][:, 2] * .13, fr[1]); g = gz(*P(a, 0, 0)[:2]); tp = lambda u: float(arch_z(np.array(np.clip(u, a + 1e-6, c - 1e-6)), a, c, top - rise, rise)); xs = np.linspace(a, c, 13); zs = [tp(x) for x in xs]; O, R = q
        for x0, x1, z0, z1 in zip(xs[:-1], xs[1:], zs[:-1], zs[1:]): prism(ctx.b, np.array([(x0 - (.02 if x0 == a else 0), 0.), (x1 + (.02 if x1 == c else 0), 0.), (x1 + (.02 if x1 == c else 0), z1 + .03), (x0 - (.02 if x0 == a else 0), z0 + .03)]), (O - R[:, 2] * .03, R), .17, PLASTER, 7, grime=.5)
        brick_fill(ctx, q, a + .01, c - .01, .02, top, 0., ctx.sd("af"), 0., BRICKFACE, PLASTER, top=tp); ctx.hull(fr, a, c, g, top, -.32, -.13)
        if f.get("light", True): u = (a + c) / 2; o = dict(type="window", x0=u - .28, x1=u + .28, z0=1.35, z1=2.05, leaves=1, rows=2, cols=2); q2 = (q[0] + R[:, 2] * .05, R); [bx(ctx.b, q, x, y, z0, z1, -.02, .045, LIME, ctx.sd("lf"), gr, **HW) for x, y, z0, z1, gr in ((u - .40, u - .27, 1.34, 2.06, "v"), (u + .27, u + .40, 1.34, 2.06, "v"), (u - .42, u + .42, 1.22, 1.35, "u"), (u - .42, u + .42, 2.05, 2.20, "u"))]; bx(ctx.b, q, u - .275, u + .275, 1.345, 2.055, -.02, .010, GRIT, 5, r=0, grime=1.); [tube(ctx.b, [O + R @ np.array([x, 1.33, .030]), O + R @ np.array([x, 2.07, .030])], .010, IRON, 6, ctx.sd("lb"), grime=.8) for x in np.linspace(u - .19, u + .19, 4)]

def brick_piers(ctx, f, fr, L, P, gz, pm, w, info):
    """Brick piers that replaced broken staddle stones."""
    for x, y in f["at"]:
        g = gz(x, y) - .3; n = int(round((-.44 - g) / .078)); h = (-.44 - g) / n
        for k in range(n):
            z = g + h * (k + .5); [box(ctx.b, (.215, .105, h - .010) if k % 2 else (.105, .215, h - .010), (x + (dx if k % 2 else dy) * 1., y + (dy if k % 2 else dx) * 1., z), I3, BRICK_NEW, ctx.sd("bp"), r=.005, jit=.002, grime=.3) for dx in (-.1125, .1125) for dy in (-.1725, -.0575, .0575, .1725)]
        box(ctx.b, (.43, .43, -.44 - g), (x, y, (g - .44) / 2), I3, PLASTER_NEW, ctx.sd("bm"), r=0, grime=.3); hew(ctx.b, (.52, .52, .10), (x, y, -.385), I3, LIME_NEW, ctx.sd("bh"), r=.012, amp=.003, grime=.2); ctx.hbox(x - .23, x + .23, y - .23, y + .23, g, -.33)

def strap(ctx, f, fr, L, P, gz, pm, w, info):
    """Flat iron band round a rebuilt wall head, with a turnbuckle."""
    v = f["v"]; q = f.get("w", .012); bx(ctx.b, fr, -.02, L + .02, v - .035, v + .035, q - .008, q + .004, IRON, ctx.sd("sp"), r=.002, grime=.75); u = L * .62; [bx(ctx.b, fr, a, c, v - .05, v + .05, q, q + .05, IRON, ctx.sd("sb"), r=.004, grime=.8) for a, c in ((u - .16, u - .11), (u + .11, u + .16))]; tube(ctx.b, [P(u - .20, v, q + .028), P(u + .20, v, q + .028)], .012, IRON, 7, ctx.sd("st"), grime=.8); [bx(ctx.b, fr, a - .012, a + .012, v - .012, v + .012, q, q + .016, IRON, 2, r=0, grime=.9) for a in np.arange(.3, L - .2, .55) if abs(a - u) > .25]

SITE = dict(rail=rail, prior_lintel=prior_lintel, toothing=toothing, arch_fill=arch_fill, brick_piers=brick_piers, strap=strap, dock=dock, side_stair=side_stair, abutment=abutment, hill_base=hill_base, storm_porch=storm_porch, damp_course=damp_course, mooring_rings=mooring_rings, flood_boards=flood_boards, fenders=fenders, step_base=step_base, ret_wall=ret_wall, bridge=bridge, patch=patch, bare=bare, crack=crack, props=props, tin_patch=tin_patch)
