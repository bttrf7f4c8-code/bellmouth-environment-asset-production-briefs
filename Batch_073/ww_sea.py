"""The pump hall (ORRA-1260) at the harbour edge, after the concept picture of the harbour: stone base in the tide, two large outfall pipes, brick stack. Harbour measures: quay and hall floor z = 0, high water -0.90, low water -2.40, sea bed -4.00."""
from ww_base import *
NS_ = "Harbour measures: hall floor and quay z = 0, high water -0.90, mean -1.60, low -2.40, sea bed -4.00; the foot reaches -4.40."
def bay_wall(ctx, seed, holes=None, clip=None):
    b = ctx.b; fr = frame((0, -YS, 0), (0, -1, 0)); st = courses(4., HS_, .78, 1.30, key_seed(seed, "w"), 0, SB, True, 0.)
    if holes: st = cut_stones([(a, c, p, q, i) for a, c, p, q, i in st], holes)
    wall_face(b, fr, st, depth=.34, joint=.012, rr=.026, dome=.024, amp=.009, chips=.026, spacing=.20, moss=.16, clip=clip); ledge_stones(b, sorted({round(float(v), 4) for q in courses(4., [.3], .85, 1.35, key_seed(seed, "l"), 0, 0, True, 0.) for v in q[:2]}), -YS - .08, -6.10, key_seed(seed, "ls")); return fr
def BC(): return [("bay start", (0, 0, 0), (-1, 0, 0)), ("bay end", (4., 0, 0), (1, 0, 0)), ("pipe 1", (1., -6.55, 0), (0, -1, 0)), ("pipe 2", (3., -6.55, 0), (0, -1, 0))]
PV = "same origin as PumpHall_ArchedBay: centre line of the hall at the start of the bay, z = 0 on the hall floor; the piece stands under the -Y wall. For the +Y wall turn it by 180 degrees"
def sea_bay(seed):
    ctx = Ctx(seed); b = ctx.b; fr = bay_wall(ctx, seed); fill(b, fr, (.004, 3.996, SB + .004, TOPZ - .004), -.20)
    mooring_ring(b, fr, 2.0, -.62, 5); lathe(b, [(0, -.10), (.075, -.10), (.075, .10), (.058, .10), (.058, .02), (0, .02)], at(fr, .72, -.52, .02), fr[1][:, 2] - UP * .10, 18, IRON, 6, grime=.8)          # drain of the hall floor
    tide_growth(b, fr, .1, 3.9, 0., key_seed(seed, "g"), ZS_); ctx.hbox(0, 4., -YS, -6.10, SB, 0)
    return hdone(ctx, spots=[(2.0, -YS, -.64, 1.2, .10), (.72, -YS, -.56, 1.6, .12)], module=(4., 0, 0), clips=tile_clips(0, 4., cap=True), pivot=PV, connections=BC(), view=dict(az=-60, eye=.6, ground_z=-4., fill=.9), close=dict(at=(2., -YS, -.9), az=-65, pitch=4, dist=3.2), notes="One bay of the stone sea base under the long wall of the pump hall: coursed limestone from the sea bed to the hall floor, 0.30 m ledge outside the glass wall, weed and tide marks, mooring ring, floor drain. " + NS_)
def culvert_bay(seed):
    ctx = Ctx(seed); b = ctx.b; uc, zs, r = 2., -1.95, .80; w = .34; fr = frame((0, -YS, 0), (0, -1, 0)); z0 = -3.58; H = arch_holes(uc, zs, r + w * .5, ZS_, z0=z0)
    bay_wall(ctx, seed, H, arc_clip(uc, zs, r + w + .004, hw=r + w + .004, zs=zs, z0=z0)); arch_ring(b, (at(fr, uc, zs, .045), fr[1]), r, r + w, .60, 11, key_seed(seed, "a"), moss=.3); zj = [z for z in ZS_ if z0 - .01 <= z <= zs + .01]; zj = [z0] + [z for z in zj if z > z0 + .15 and z < zs - .15] + [zs]; F_ = (fr[0] + fr[1] @ V(uc, 0, 0), fr[1]); [tb(b, F_, *sorted((s * r, s * (r + w))), a + .003, c - .003, -.55, .045, LIME, key_seed(seed, "j", s, a), "u", checks=0, r=.022, wear=.006, step=.3, moss=.25) for s in (-1, 1) for a, c in zip(zj[:-1], zj[1:])]
    t = np.linspace(0, math.pi, 25); G = np.array([[at(fr, uc + (r + .02) * math.cos(q), zs + (r + .02) * math.sin(q), -d) for d in (.54, 1.45)] for q in t]); slab_grid(b, G, .03, GRIT, 5, grime=.95); [fill(b, (at(fr, uc + s * (r + .02), 0, 0), np.stack([V(0, -s, 0), UP, V(-s, 0, 0)], 1)), (-1.45, -.54, z0, zs) if s > 0 else (.54, 1.45, z0, zs), 0., .03) for s in (-1, 1)]
    Bk = [(uc - r - .05, z0 - .02), (uc + r + .05, z0 - .02), (uc + r + .05, zs)] + [(uc + (r + .05) * math.cos(q), zs + (r + .05) * math.sin(q)) for q in t[1:-1]] + [(uc - r - .05, zs)]; prism(b, Bk, (at(fr, 0, 0, -1.42), fr[1]), .03, STOVE, 6, grime=.95); hewf(b, fr, uc - r - .02, uc + r + .02, z0 - .30, z0, -1.45, .02, 8, r=.02, moss=.3)
    for i, u in enumerate(np.linspace(-r + .16, r - .16, 7)): h = zs + math.sqrt((r - .02) ** 2 - u * u); rod(b, at(fr, uc + u, z0 + .01, -.16), at(fr, uc + u, h, -.16), .017, IRON, key_seed(seed, "b", i), 10, grime=.8)
    [tb(b, F_, -r + .01, r - .01, z - .035, z + .035, -.200, -.186, IRON, key_seed(seed, "f", z), checks=0, r=.002) for z in (z0 + .30, -2.75, zs)]; tube(b, [at(fr, uc + (r - .025) * math.cos(q), zs + (r - .025) * math.sin(q), -.16) for q in t], .020, IRON, 8, 7)
    for u0, u1 in ((.004, uc - r - .10), (uc + r + .10, 3.996)): fill(b, fr, (u0, u1, SB + .004, TOPZ - .004), -.20)
    fill(b, fr, (uc - r - .10, uc + r + .10, zs + r + .10, TOPZ - .004), -.20); fill(b, fr, (uc - r - .10, uc + r + .10, SB + .004, z0 - .28), -.20)
    [fill(b, fr, (*sorted((uc + s * .62, uc + s * (r + .105))), zs + .62, zs + r + .105), -.205) for s in (-1, 1)]          # behind the shoulders of the arch
    mooring_ring(b, fr, .42, -.62, 5); tide_growth(b, fr, .1, .75, 0., key_seed(seed, "g"), ZS_); tide_growth(b, fr, 3.25, 3.9, 0., key_seed(seed, "h"), ZS_)
    ctx.hbox(0, uc - r, -YS, -6.10, SB, 0); ctx.hbox(uc + r, 4., -YS, -6.10, SB, 0); ctx.hbox(uc - r, uc + r, -YS, -6.10, zs + r, 0); ctx.hbox(uc - r, uc + r, -YS, -5.40, SB, z0); ctx.hbox(uc - r, uc + r, -YS + .10, -YS + .22, z0, zs + r)
    return hdone(ctx, spots=[(.42, -YS, -.64, 1.2, .10)], module=(4., 0, 0), clips=tile_clips(0, 4., cap=True), pivot=PV, connections=BC(), view=dict(az=-60, eye=.4, ground_z=-4., fill=.9), close=dict(at=(2., -YS, -1.8), az=-72, pitch=2, dist=3.4), notes="Sea base bay with the intake of the pump hall: arched culvert 1.6 m wide behind a grid of iron bars, closed 1.4 m inside. " + NS_)
def sea_end(seed):
    ctx = Ctx(seed); b = ctx.b; X1 = .76; W = YS; ashlar(b, 0, X1, -W, W, ZS_, key_seed(seed, "a"), .78, 1.30, sides="frb", depth=.30, core=False, moss=.16, spacing=.20, amp=.009, chips=.026, rr=.026, dome=.024)
    fr = frame((X1, 0, 0), (1, 0, 0)); fill(b, fr, (-W + .10, W - .10, SB + .004, TOPZ - .004), -.20); [fill(b, frame((0, s * W, 0), (0, s, 0)), (0., X1 - .10, SB + .004, TOPZ - .004) if s < 0 else (-X1 + .10, 0., SB + .004, TOPZ - .004), -.20) for s in (-1, 1)]
    n = 12; ys = np.r_[-W - .08, np.linspace(-W + .95, W - .95, n) + np.random.default_rng(seed).uniform(-.10, .10, n), W + .08]; ledge_stones(b, ys, 0.004, X1 + .08, key_seed(seed, "l"), along=1)
    for y in (-3.95, 3.95):                                  # two buttresses under the big uprights of the window
        for j, (a, c) in enumerate(zip(ZS_[:-2], ZS_[1:-1])): o = .55 - .30 * (j / 8); s = (.0, .0) if j % 2 else (.10, -.10); [hewf(b, fr, y + u0, y + u1, a, c, -.12, o, key_seed(seed, "bt", y, j, u0), moss=.2, r=.028, amp=.008, chips=.026) for u0, u1 in (((-.45, .45),) if j % 2 else ((-.45, .02), (.02, .45)))]
        prism(b, [(-.12, ZS_[8] + .003), (.30, ZS_[8] + .003), (.30, ZS_[8] + .10), (.02, ZS_[9] + .20), (-.12, ZS_[9] + .20)], (V(X1, y - .46, 0), np.stack([V(1, 0, 0), UP, V(0, -1, 0)], 1)), .92, LIME, key_seed(seed, "bc", y), moss=.3); ctx.hbox(X1, X1 + .50, y - .45, y + .45, SB, ZS_[9])
    [mooring_ring(b, fr, u, -.62, 5) for u in (-5.6, -1.9, 1.9, 5.6)]; rungs(b, fr, 0., -3.6, -.40)
    [tide_growth(b, fr, a, c, 0., key_seed(seed, "g", a), ZS_) for a, c in ((-W + .1, -4.5), (-3.4, 3.4), (4.5, W - .1))]; ctx.hbox(0, X1, -W, W, SB, 0)
    return hdone(ctx, spots=[(X1, u, -.64, 1.2, .10) for u in (-5.6, -1.9, 1.9, 5.6)], pivot="same origin as PumpHall_EndWall: centre line of the hall at the end of the last bay, z = 0 on the hall floor; outside is +X", connections=[("bay", (0, 0, 0), (-1, 0, 0))], view=dict(az=-32, eye=.6, ground_z=-4., fill=.92), close=dict(at=(X1, 3.3, -1.2), az=-28, pitch=4, dist=4.), notes="End of the sea base under the gable of the pump hall, 13.7 m wide, with both corners, two buttresses, mooring rings and iron rungs. " + NS_)

def outfall(seed, drowned):
    """Origin on the outside of the hall plinth, z = 0 on the ledge; the pipe leaves towards -Y."""
    ctx = Ctx(seed); b = ctx.b; z = .50; R = 1.0; y1 = -.28; lobox(b, (1.10, .045, .94), (0, -.0225, .50), X3, MAIN, seed, .0006, .6)
    [bolt(b, (sx * .47, -.045, .50 + sz * .39), (0, -1, 0), .021, seed, IRON) for sx in (-1, 1) for sz in (-1, 1)]; [bolt(b, (sx * .5, -.045, .50), (0, -1, 0), .021, seed, IRON) for sx in (-1, 1)]
    main_pipe(b, (0, -.04, z), (0, y1, z), key_seed(seed, "s"), OR); lathe(b, [(0, 0), (OR * .97, 0), (OR * .97, .02), (0, .02)], (0, -.095, z), (0, -1, 0), 32, STOVE, 5, grime=.9); lathe(b, [(OR * .99, 0), (OR + .055, .0), (OR + .012, .075), (OR * .99, .08)], (0, -.045, z), (0, -1, 0), 40, MAIN, 5, grime=.6); [prism(b, [(OR - .01, 0), (OR + .10, 0), (OR - .01, .16)], (V(0, -.045, z), np.stack([V(math.cos(a), 0, math.sin(a)), V(0, -1, 0), np.cross(V(math.cos(a), 0, math.sin(a)), V(0, -1, 0))], 1)), .016, MAIN, 6) for a in np.arange(8) * math.pi / 4 + math.pi / 8]
    e, d = bend(b, (0, y1, z - R), (0, 0, 1), (0, -1, 0), R, math.pi / 2, key_seed(seed, "b"), OR, seg=6, n=40); yc = e[1]; ze = e[2]; [lathe(b, [(OR - .004, -.055), (OR + .010, -.052), (OR + .010, .052), (OR - .004, .055)], c, d_, 40, MAIN, 5, grime=.6) for c, d_ in (((0, y1 + .02, z), (0, -1, 0)), ((0, yc, ze - .02), (0, 0, -1)))]          # riveted straps over the joints of the bend
    zb = -3.05 if drowned else -.74
    main_flange_pair(b, (0, yc, ze - .10), (0, 0, -1), key_seed(seed, "f"), OR, OF, n=16); main_pipe(b, e, (0, yc, ze - .10), 5, OR)
    main_pipe(b, (0, yc, ze - .10), (0, yc, zb), key_seed(seed, "d"), OR, rings=(1.1,) if drowned else ()); flange(b, (0, yc, zb), (0, 0, -1), OR, OF, key_seed(seed, "m"), n=16, bore=.30)
    if drowned: main_flange_pair(b, (0, yc, -1.90), (0, 0, -1), key_seed(seed, "g"), OR, OF, n=16)
    zs = (-1.10, -2.55) if drowned else (-.30,)
    for q in zs:                                             # iron brackets on the face of the sea base (y = -.30)
        if not drowned: q = -.46
        yw = -.30; yo = yc - OR - .10
        for s in (-1, 1):
            x = s * (OR + .055); ts(b, (x, yw + .02, q), (x, yo, q), .07, .10, GIRON, key_seed(seed, "ba", q, s), checks=0, r=.003); ts(b, (x, yw - .02, q - .62), (x, yc + .05, q - .05), .06, .07, GIRON, key_seed(seed, "bs", q, s), checks=0, r=.003); lobox(b, (.20, .030, .92), (x, yw - .015, q - .30), X3, GIRON, key_seed(seed, "bp", q, s), .0005, .7); [bolt(b, (x + g * .065, yw - .030, q - .30 + v), (0, -1, 0), .017, 5, IRON) for g in (-1, 1) for v in (-.40, .38)]
        ts(b, (-OR - .09, yo, q), (OR + .09, yo, q), .07, .10, GIRON, key_seed(seed, "bf", q), checks=0, r=.003); lathe(b, [(OR + .001, -.055), (OR + .022, -.055), (OR + .022, .055), (OR + .001, .055)], (0, yc, q), UP, 40, GIRON, 6, grime=.6)
        ctx.hulls.append([(sx * (OR + .10), y, v) for sx in (-1, 1) for y in (yw, yo - .04) for v in (q - .05, q + .05)])
    if drowned: growth(b, (0, yc, -3.0), (0, yc, -.80), OR + .004, key_seed(seed, "ng"), n=22, nb=80)
    ctx.hbox(-.55, .55, -.05, 0, .03, .97); ctx.hulls.append([(p[0], y, z + p[1]) for p in ngon(8, OR, math.pi / 8) for y in (-.04, y1)]); a = np.linspace(0, math.pi / 2, 4)
    for q0, q1 in zip(a[:-1], a[1:]): ctx.hulls.append([tuple(V(0, y1, z - R) + (V(0, 0, 1) * math.cos(q) + V(0, -1, 0) * math.sin(q)) * (R + p[1]) + V(p[0], 0, 0)) for q in (q0, q1) for p in ngon(8, OR, math.pi / 8)])
    ctx.hulls.append(disc_hull(OR, zb, ze, 10, (0, yc))); ctx.hulls.append(disc_hull(OF, zb, zb + .10, 10, (0, yc)))
    C = [("wall", (0, 0, 0), (0, 1, 0))] + ([] if drowned else [("mouth", (0, yc, zb), (0, 0, -1))])
    return hdone(ctx, spots=[(0, -.30, -.9, 1.0, .10)], pivot="on the outside of the hall plinth, z = 0 on the ledge of the sea base (points pipe 1 and pipe 2 of the bays); the pipe leaves to -Y (Unreal: +Y)", connections=C, view=dict(az=-38, eye=2.6, ground_z=-4., fill=1.12), close=dict(at=(0, -1.1, -.1), az=-42, pitch=8, dist=2.6), notes=("Outfall pipe of the pump hall that goes down into the water: 0.92 m wide, built from short riveted rings, two bolted joints, two iron brackets on the sea base, weed below high water; ends at -3.05 m. " if drowned else "Outfall pipe of the pump hall with an open mouth at -0.74 m, 0.16 m above high water. Hang PumpHall_OutfallWater on its point mouth. ") + "The bend has a radius of 1.0 m and stands 1.7 m off the hall wall.")
def pipe_open(seed): return outfall(seed, False)
def pipe_drowned(seed): return outfall(seed, True)
def outfall_water(seed):
    """Falling column under the mouth; opaque sheet with the falling-water maps, open at the bottom below low water."""
    ctx = Ctx(seed); b = ctx.b; H = 2.30; n = 56; z = np.linspace(0, -H, 24); a = np.linspace(0, 2 * math.pi, n + 1); r0 = OR * .80
    for k, (s, g) in enumerate(((1., 1.), (.74, 1.5))):
        G = []
        for zz in z:                                         # the jet draws together, twists a little, folds and frays
            t = -zz / H; c = np.stack([np.cos(a[:-1] + .5 * t), np.sin(a[:-1] + .5 * t)], 1); f = lambda q, v, sd: noise3(np.c_[c * q, np.full(n, zz * v + 7 * k)], sd); w = .085 * t ** .55 * f(1.7, .5, 71 + k) + .040 * t ** .4 * f(5.5, .35, 75 + k) + .012 * f(11., .8, 79 + k); w = np.r_[w, w[0]]
            rr = r0 * s * (1 - .20 * math.sqrt(t) + .30 * t * t) + g * w; G.append(np.stack([rr * np.cos(a), rr * np.sin(a), np.full(n + 1, zz)], 1))
        slab_grid(b, np.array(G)[:, ::-1], .006, FALL, key_seed(seed, k), grime=.1, swap=True)
    r = np.random.default_rng(key_seed(seed, "strands"))
    for k in range(11):                                      # loose strands beside the jet
        q, t0, t1 = 2 * math.pi * k / 11 + r.uniform(-.2, .2), r.uniform(.12, .45), 0; t1 = t0 + r.uniform(.28, .5); T = np.linspace(t0, t1, 9); w = r.uniform(.022, .045) * np.sin(np.linspace(.08, math.pi - .05, 9)) ** .7; rr = r0 * (1 - .20 * np.sqrt(T) + .30 * T * T) + .035 + .11 * (T - t0) + r.uniform(0, .03); e = V(-math.sin(q), math.cos(q), 0); o = V(math.cos(q), math.sin(q), 0)
        slab_grid(b, np.array([[o * R - V(0, 0, H * t) + e * (h * u) + o * (.010 * (1 - u * u)) for u in (1, .33, -.33, -1)] for t, h, R in zip(T, w, rr)]), .005, FALL, key_seed(seed, "st", k), grime=.1, swap=True)
    return udone(ctx, pivot="centre of the pipe mouth; the water falls along -Z", connections=[("mouth", (0, 0, 0), (0, 0, 1))], view=dict(az=-60, eye=1.3, ground_z=-H, fill=1.15, target_z=-1.15), notes="Water that falls from the open outfall pipe, 2.3 m long, so that it also reaches the surface at low water. Still picture of moving water: in Unreal move the maps along V and add foam where it meets the surface (see the import notes). No collision needed; the single body is a stand-in.") if ctx.hulls.append(disc_hull(.2, -H, 0, 8)) is None else None

def stack_brick(b, r0, r1, z0, z1, seed, rin=.0): return lathe(b, [(r0 + (r1 - r0) * t, z0 + (z1 - z0) * t) for t in np.linspace(0, 1, max(2, int((z1 - z0) / .6)))], (0, 0, 0), UP, 48, BRICK, seed, grime=.5)
def chimney(seed):
    """Boiler stack of the pump hall: square stone foot with a cleaning door, tapering round brick shaft with iron bands, corbelled head."""
    ctx = Ctx(seed); b = ctx.b; W = 1.45; zf = 2.52; zs = [0, .42, .84, 1.26, 1.68, 2.10, zf]; dw, dh = .42, 1.30; H = 16.4; r0, r1 = 1.10, .74; zb = 3.05
    ashlar(b, -W - .12, W + .12, -W - .12, W + .12, [-.45, 0., .30], key_seed(seed, "p"), .7, 1.1, depth=.34, core=False, moss=.25, spacing=.20, amp=.008, chips=.024, rr=.026, dome=.02); zc = 1.12; rr_ = .42; w = .26; Z_ = [.30, .72, 1.14, 1.56, 1.98, 2.24]
    hole = arch_holes(W, zc, rr_ + w * .5, Z_, z0=.30); ashlar(b, -W, W, -W, W, Z_, key_seed(seed, "a"), .55, .95, holes=dict(f=hole), depth=.30, core=False, moss=.2, spacing=.20, amp=.008, chips=.024, rr=.024, dome=.02, clip=None)
    for k in range(4): fr = fr_side(k, W); fill(b, fr, (-W + .10, W - .10, .02, 2.22), -.22)
    ff = fr_side(0, W); arch_ring(b, (at(ff, 0, zc, .03), ff[1]), rr_, rr_ + w + .02, .36, 9, key_seed(seed, "ar"), moss=.15); jambs(b, ff, rr_, w, [.30, .72, zc], key_seed(seed, "j"), depth=.34, proud=.03)
    D_ = [(-rr_ + .01, .32), (rr_ - .01, .32), (rr_ - .01, zc)] + [((rr_ - .01) * math.cos(q), zc + (rr_ - .01) * math.sin(q)) for q in np.linspace(0, math.pi, 17)[1:-1]] + [(-rr_ + .01, zc)]; prism(b, D_, (at(ff, 0, 0, -.12), ff[1]), .025, GIRON, 5, grime=.7); [sweep(b, [at(ff, -rr_ + .05, v, -.112), at(ff, rr_ - .05, v, -.112)], .075, .014, ff[1][:, 2] * 0 + UP, IRON, 6, .8) for v in (.55, 1.12)]; ring(b, at(ff, .26, .86, -.095), .045, .010, ff[1][:, 2], IRON, 7, 16, 6)
    band_course(b, W, 2.24, zf, .12, key_seed(seed, "bc"), moss=.3, depth=.42)
    slab_grid(b, np.array([[(x, y, zf - .03) for x in (-W, W)] for y in (-W, W)]), .02, GRIT, 7, grime=.9)
    for i, (rr, h) in enumerate(((1.30, .20), (1.21, .18), (1.14, .15))):        # round stone steps between foot and shaft
        z = zf - .01 + sum((.20, .18, .15)[:i]); [ring_stone(b, a, a + 2 * math.pi / 10, rr, rr - .012, .80, z, z + h, key_seed(seed, "rs", i, int(a * 10)), moss=.2, na=5, inner=False) for a in np.arange(10) * 2 * math.pi / 10 + i * .31]
    rad = lambda z: r0 + (r1 - r0) * (z - zb) / (H - zb); stack_brick(b, r0, rad(15.0), zb - .02, 15.0, key_seed(seed, "sh"))
    pr = [(rad(15.0), 15.0)]; z = 15.0
    for d, h in ((.06, .09), (.12, .09), (.18, .30), (.12, .09), (.06, .10)): pr += [(rad(15.) + d, z), (rad(15.) + d, z + h)]; z += h
    pr += [(rad(15.) + .02, z), (rad(15.) + .02, 16.05)]; lathe(b, pr, (0, 0, 0), UP, 48, BRICK, key_seed(seed, "hd"), grime=.65)
    R_ = rad(15.); [ring_stone(b, a, a + math.pi / 4, R_ + .16, R_ + .12, R_ - .22, 16.05, 16.28, key_seed(seed, "tp", int(a * 10)), moss=.3, na=5, inner=True) for a in np.arange(8) * math.pi / 4]; lathe(b, [(R_ - .20, 16.20), (R_ - .20, 14.6), (0, 14.6)], (0, 0, 0), UP, 36, STOVE, 8, grime=.95)
    for i, z in enumerate((4.4, 6.0, 7.6, 9.2, 10.8, 12.4, 14.0)):
        r = rad(z) + .004; lathe(b, [(r - .01, -.04), (r + .010, -.04), (r + .010, .04), (r - .01, .04)], (0, 0, z), UP, 48, IRON, key_seed(seed, "ib", i), grime=.8); a = i * 1.1; q = V(math.cos(a), math.sin(a), 0); u = np.cross(UP, q); [lobox(b, (.030, .014, .085), q * (r + .028) + u * s * .035 + UP * z, np.stack([q, u, UP], 1), IRON, 5, .0002, .8) for s in (-1, 1)]; rod(b, q * (r + .028) - u * .085 + UP * z, q * (r + .028) + u * .085 + UP * z, .009, IRON, 6, 8)
    for z in np.arange(2.2, 15.0, .34):                      # climbing irons at the back
        r = (W if z < zf else rad(max(z, zb))) - .02; tube(b, [(-.17, r, z), (-.17, r + .16, z), (-.15, r + .18, z), (.15, r + .18, z), (.17, r + .16, z), (.17, r, z)], .011, IRON, 7, 5)
    lathe(b, [(0, 0), (.02, 0), (.014, .9), (.004, 1.35), (0, 1.36)], (R_ + .08, 0, 16.26), UP, 8, COPPER, 9); cp = [(R_ + .08, 0, 16.30), (R_ + .20, 0, 16.10), (R_ + .20, 0, 15.2)] + [(rad(z) + .03, 0, z) for z in np.arange(14.6, 3.2, -1.2)] + [(W + .16, 0, 2.6), (W + .16, 0, 2.2), (W + .03, 0, 2.0), (W + .03, 0, .4), (W + .16, 0, .2), (W + .16, 0, -.1)]; tube(b, cp, .009, COPPER, 6, 10, grime=.6)
    ctx.hbox(-W - .12, W + .12, -W - .12, W + .12, -.45, .30); ctx.hbox(-W, W, -W, W, .30, zf); ctx.hulls.append([(*p, zf) for p in ngon(10, 1.30)] + [(*p, zb) for p in ngon(10, 1.14)]); ctx.hulls.append([(*p, zb) for p in ngon(10, r0)] + [(*p, 15.) for p in ngon(10, rad(15.))]); ctx.hulls.append([(*p, z) for p in ngon(10, R_ + .18) for z in (15.0, 16.28)])
    return udone(ctx, pivot="centre of the foot, z = 0 on the ground; the cleaning door looks to -Y (Unreal: +Y)", connections=[("ground", (0, 0, 0), (0, 0, -1)), ("smoke", (0, 0, 16.3), (0, 0, 1))], view=dict(az=-55, eye=1.8, ground_z=0, fill=1.0), close=dict(at=(0, -W, 1.7), az=-60, pitch=6, dist=4.2), notes="Boiler stack of the pump hall, 16.3 m high: square limestone foot with an iron cleaning door, round tapering brick shaft with seven iron bands, corbelled head with a stone rim, climbing irons, lightning rod with a copper lead. The inside is dark and closed 1.6 m below the rim. Smoke is not part of the mesh; its place is the point smoke.")
