"""Horned clock tower over the harbour (concept art): base with gate, shaft that can be stacked, clock storey, crown with two copper horns, bell and hands."""
from lm_base import *
T_ = 3.6; CH = .46                                          # half width of the shaft, course height
VB = dict(az=-128, eye=2.2)

def slit(b, ctx, fr, zc, seed, h=1.5, w=.34):
    """Narrow light: dressed frame, deep splay, iron bars in front of dark glass."""
    hewf(b, fr, -w - .22, w + .22, zc - h / 2 - .20, zc - h / 2, -.45, .07, key_seed(seed, "s"), r=.03); hewf(b, fr, -w - .20, w + .20, zc + h / 2, zc + h / 2 + .26, -.45, .035, key_seed(seed, "h"))
    n = max(2, int(round(h / .42))); z = np.linspace(zc - h / 2, zc + h / 2, n + 1); jambs(b, fr, w, .16, z, key_seed(seed, "j"), .45, .03)
    prism(b, [(-w, zc - h / 2), (w, zc - h / 2), (w, zc + h / 2), (-w, zc + h / 2)], (at(fr, 0, 0, -.30), fr[1]), .01, HGLASS, 3); [rod(b, at(fr, q, zc - h / 2 - .02, -.13), at(fr, q, zc + h / 2 + .02, -.13), .013, IRON, 4, 8) for q in (-w / 2 - .02, 0, w / 2 + .02)]; [flat(b, (at(fr, 0, v, -.13), fr[1]), [(-w - .02, -.02), (w + .02, -.02), (w + .02, .02), (-w - .02, .02)], .018, .008, IRON, 5) for v in (zc - h * .22, zc + h * .22)]
def slit_hole(zc, h=1.5, w=.34): return (T_ - w - .12, T_ + w + .12, zc - h / 2 - .10, zc + h / 2 + .10, .46)

def body(b, d, zs, seed, holes, depth=.24, gate=None, clip=None):
    """Four walls of coursed stone; long corner stones change sides from course to course."""
    ashlar(b, -d, d, -d, d, zs, seed, .70, 1.25, holes, depth=depth, core=False, moss=.10, spacing=.24, amp=.006, chips=.020, rr=.022, dome=.018, clip=clip)
    H = zs[-1]; t = depth - .03; r0 = d - t
    for k in range(4):                                       # backing behind the facing stones, cut back behind the openings
        fr = fr_side(k, d - t); hs = sorted({(q[0] - d, q[1] - d) for q in holes.get("frbl"[k], ()) if len(q) > 4}); w = r0 - .004                         # 4 mm short, so that two sheets never share a plane at the corner
        if k == 0 and gate:                                  # gate = (radius, springing height): backing with an arched opening
            r, zc = gate; prism(b, ccw([(w, zs[0]), (w, H), (-w, H), (-w, zs[0]), (-r, zs[0]), *[(-r * math.cos(q), zc + r * math.sin(q)) for q in np.linspace(0, math.pi, 25)], (r, zs[0])]), fr, .02, GRIT, 7, grime=.9); continue
        if not hs: prism(b, [(-w, zs[0]), (w, zs[0]), (w, H), (-w, H)], fr, .02, GRIT, 7, grime=.9); continue
        a, c = hs[0]; v0, v1 = [(q[2], q[3]) for q in holes["frbl"[k]] if len(q) > 4][0]; [prism(b, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fr, .02, GRIT, 7, grime=.9) for x0, x1, y0, y1 in ((-w, a, zs[0], H), (c, w, zs[0], H), (a, c, zs[0], v0), (a, c, v1, H)) if y1 - y0 > .01]
def caps(b, d, z, up): prism(b, [(-d, -d), (d, -d), (d, d), (-d, d)] if up else [(-d, d), (d, d), (d, -d), (-d, -d)], (V(0, 0, z), I3) if up else (V(0, 0, z), np.diag([1., -1, -1])), .02, GRIT, 8, grime=.9)

def tower_base(seed):
    ctx = Ctx(seed); b = ctx.b; H = 6.0; r0, r1, zc = 1.05, 1.55, 2.38; zp = [-.40, 0., .42, .84]; zs = [round(1.04 + i * CH, 4) for i in range(11)]; H = zs[-1] + .32; F = fr_side(0, T_)
    d = T_ + .42; door = [(d - r0 - .10, d + r0 + .10, a, c) for a, c in zip(zp[1:-1], zp[2:])]; ashlar(b, -d, d, -d, d, zp, key_seed(seed, "p"), .80, 1.35, {"f": door}, depth=.40, core=False, moss=.35, spacing=.24, amp=.008, chips=.030, rr=.030, dome=.022)
    for k in range(4):                                       # weathered top of the plinth, stopped at the gate
        fr = fr_side(k, T_); e = d + .0 if k % 2 == 0 else T_ - .05
        for a, c in (((-e, -r0 - .42), (r0 + .42, e)) if k == 0 else ((-e, e),)):
            x = a
            for i, l in enumerate(split_len(c - a, .8, 1.3, np.random.default_rng(key_seed(seed, "w", k, a)))):
                g = Buf(); hew(g, (l - .006, .20, .50), (0, 0, 0), I3, LIME, key_seed(seed, "w", k, a, i), r=.022, amp=.005, chips=.02, moss=.4, grime=.55)
                for Q in g.V: Q[:, 1] -= np.where(Q[:, 1] > 0, np.clip((Q[:, 2] + .25 - .08) / .42, 0, 1) * .13, 0)
                g.xform(fr[1], tuple(at(fr, x + l / 2, .94, .19))); b.merge(g); x += l
    body(b, T_, zs, key_seed(seed, "b"), {"r": [slit_hole(3.6)], "b": [slit_hole(3.6)], "l": [slit_hole(3.6)]}, gate=(r1 - .12, zc), clip=dict(f=arc_clip(T_, zc, r0 + .22, r0 + .22, zc)))
    f2 = (at(F, 0, 0, 0), F[1]); jz = [0., .42, .84, 1.24, 1.62, 2.00, zc]; jambs(b, f2, r0, r1 - r0 - .06, jz, key_seed(seed, "j"), .95, .46); arch_ring(b, (at(F, 0, zc, .46), F[1]), r0, r1, 1.40, 13, key_seed(seed, "a"), moss=.1, key=.12)
    prism(b, [(-r0 - .3, 0), (r0 + .3, 0), (r0 + .3, zc + r1), (-r0 - .3, zc + r1)], (at(F, 0, 0, -.95), F[1]), .02, GRIT, 9, grime=1.)
    [hewf(b, F, x0, x1, -.40, .0, -.95, 1.10, key_seed(seed, "th", x0), r=.03, moss=.05) for x0, x1 in ((-1.32, -.02), (.02, 1.32))]; hewf(b, F, -1.7, 1.7, -.40, -.18, 1.10, 1.55, key_seed(seed, "st"), r=.03, moss=.15)
    w = -.52; D = (at(F, 0, 0, w), F[1])                     # gate: two boarded leaves, iron bands, fanlight
    for s in (-1, 1):
        a, c = sorted((s * .012, s * (r0 - .02))); boards(b, D, a, c, .02, zc - .10, -.045, 0, "v", key_seed(seed, "bd", s), .16, .22, .003, P_DEEP, cheap=False)
        for z in (.42, 1.20, 1.98): h = s * (r0 - .02); q = [(h, z - .035), (s * .22, z - .028), (s * .12, z), (s * .22, z + .028), (h, z + .035)]; flat(b, D, ccw(q), .008, .008, IRON, 11); [bolt(b, at(D, s * u, z, .008), D[1][:, 2], .014, 5) for u in (.30, .52, .74, .94)]
        ring(b, at(D, s * .11, 1.08, .030), .075, .010, D[1][:, 2] + V(0, 0, .001), n=24); lathe(b, [(0, 0), (.045, 0), (.040, .022), (0, .030)], at(D, s * .11, 1.155, 0), D[1][:, 2], 14, IRON, 6)
    tb(b, D, -r0, r0, zc - .10, zc + .06, -.07, .05, P_DEEP, 21, "u", checks=0, r=.01); prism(b, [(r0 * math.cos(t), zc + .05 + (r0 - .05) * math.sin(t)) for t in np.linspace(0, math.pi, 25)], (at(D, 0, 0, -.03), D[1]), .010, HGLASS, 12)
    [ts(b, at(D, .20 * math.cos(t), zc + .20 * math.sin(t), 0), at(D, r0 * math.cos(t), zc + r0 * math.sin(t), 0), .030, .035, GIRON, 13, up=D[1][:, 2], checks=0, r=.003) for t in np.linspace(0, math.pi, 8)[1:-1]]; [sweep(b, np.array([at(D, q * math.cos(t), zc + q * math.sin(t), 0) for t in np.linspace(0, math.pi, 25)]), .040, .035, D[1][:, 2], GIRON, 14, .5) for q in (.20, .62, r0 - .02)]
    [slit(b, ctx, fr_side(k, T_), 3.6, key_seed(seed, "sl", k)) for k in (1, 2, 3)]
    for s in (-1, 1): p = at(F, s * 2.25, 2.95, 0); lathe(b, [(0, 0), (.10, 0), (.10, .018), (.03, .03), (0, .03)], p, F[1][:, 2], 16, GIRON, 7); q = spline([p, p + V(0, -.22, .13), p + V(0, -.50, .10), p + V(0, -.55, -.06)], 16); tube(b, q, .018, GIRON, 9, 8); street_lantern(b, tuple(q[-1]), .17, .62, key_seed(seed, "la", s))
    band_course(b, T_, zs[-1], H, .12, key_seed(seed, "c"), chamfer=.012); caps(b, T_ - .12, H - .02, True); caps(b, T_ + .1, -.38, False)
    ctx.hbox(-d, -1.05, -d, d, -.4, 1.05); ctx.hbox(1.05, d, -d, d, -.4, 1.05); ctx.hbox(-1.05, 1.05, -T_ + .52, d, -.4, 1.05); ctx.hbox(-T_, -1.05, -T_, T_, 1.05, H); ctx.hbox(1.05, T_, -T_, T_, 1.05, H); ctx.hbox(-1.05, 1.05, -T_ + .52, T_, 1.05, H); ctx.hbox(-1.05, 1.05, -T_ - .45, -T_ + .52, zc + r0, H); ctx.hbox(-1.7, 1.7, -T_ - 1.55, -T_ + .52, -.4, 0.)
    return udone(ctx, pivot="centre of the tower, z = 0 at the sill of the gate", connections=[("top", (0, 0, round(H, 3)), (0, 0, 1)), ("gate", (0, -T_ - 1.1, 0), (0, -1, 0))], view=dict(**VB, ground_z=-.2, fill=1.0), close=dict(at=(0, -T_, 1.9), az=-112, pitch=6, dist=6.0), notes="Foot of the horned clock tower, 7.2 m square on a plinth of 8.04 m, with a closed two-leaf gate under a round arch, two hanging lamps and slit lights on the other three sides. The tower cannot be entered.")

def tower_shaft(seed):
    ctx = Ctx(seed); b = ctx.b; zs = [round(i * CH, 4) for i in range(11)]; H = zs[-1]; h = {s: [slit_hole(2.30)] for s in "frbl"}; body(b, T_, zs, seed, h)
    [slit(b, ctx, fr_side(k, T_), 2.30, key_seed(seed, "sl", k)) for k in range(4)]; caps(b, T_ - .05, H - .012, True); caps(b, T_ - .05, .012, False); ctx.hbox(-T_, T_, -T_, T_, 0, H)
    return udone(ctx, module=(0, 0, H), pivot="centre of the tower, z = 0 at the foot of the storey", connections=[("bottom", (0, 0, 0), (0, 0, -1)), ("top", (0, 0, H), (0, 0, 1))], view=dict(**VB, fill=1.0), close=dict(at=(0, -T_, 2.3), az=-112, pitch=4, dist=4.6), notes="Storey of the tower shaft, 4.6 m high. Stack one, two or three between base and clock storey; turn every second one by 90 degrees so that the stones do not repeat.")

RD = 1.42                                                    # radius of the clock face
def tower_clock(seed):
    ctx = Ctx(seed); b = ctx.b; n = 10; zs = [round(.30 + i * CH, 4) for i in range(n + 1)]; zc = 2.60; top = zs[-1]; 
    band_course(b, T_, 0, .30, .14, key_seed(seed, "s"), chamfer=.012); body(b, T_, zs, key_seed(seed, "b"), {}, clip={s: arc_clip(T_, zc, RD + .16) for s in "frbl"})
    L = []
    for k in range(4):
        fr = fr_side(k, T_); arch_ring(b, (at(fr, 0, zc, .075), fr[1]), RD + .02, RD + .42, .30, 20, key_seed(seed, "r", k), 0, 2 * math.pi, key=.0); f2 = (at(fr, 0, 0, -.12), fr[1]); clock_dial(b, f2, zc, RD, key_seed(seed, "d", k)); prism(b, [(RD * 1.12 * math.cos(t), zc + RD * 1.12 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 41)[:-1]], (at(fr, 0, 0, -.122), fr[1]), .02, GRIT, 9)
        [hewf(b, fr, s * .22 - .11, s * .22 + .11, top - .30, top + .01, -.2, .16, key_seed(seed, "kc", k, s), r=.03) for s in (-13, -8, -3, 3, 8, 13)]
        c = at(fr, 0, zc, -.04); L.append((f"hands {k + 1}", tuple(round(float(q), 4) for q in c), tuple(round(float(q), 4) + 0. for q in fr[1][:, 2])))
    z = top
    for i, (hh, o) in enumerate(((.24, .12), (.20, .24), (.30, .42))): band_course(b, T_, z, z + hh, o, key_seed(seed, "c", i), chamfer=.01 * i, depth=.55); z += hh
    caps(b, T_ - .30, z - .01, True); caps(b, T_ - .05, .012, False); ctx.hbox(-T_, T_, -T_, T_, 0, top); ctx.hbox(-T_ - .4, T_ + .4, -T_ - .4, T_ + .4, top + .25, z)
    return udone(ctx, module=None, pivot="centre of the tower, z = 0 at the foot of the storey", connections=[("bottom", (0, 0, 0), (0, 0, -1)), ("top", (0, 0, round(z, 3)), (0, 0, 1))] + L, view=dict(**VB, fill=1.0), close=dict(at=(0, -T_, zc), az=-108, pitch=2, dist=4.6), notes="Clock storey with a dial of 2.84 m on each side: dark plate, raised brass marks, twelve parts. The hands are separate meshes (ClockTower_HandHour and ClockTower_HandMinute) that sit on the points hands 1 to 4.")

def hand(seed, L_, w, back, z):
    ctx = Ctx(seed); b = ctx.b; F = frame((0, 0, 0), (0, -1, 0)); o = [(-w * .42, 0), (-w * .5, L_ * .55), (-w, L_ * .70), (0, L_), (w, L_ * .70), (w * .5, L_ * .55), (w * .42, 0)]; t = [(-w * .42, 0), (w * .42, 0), (w * .55, -back * .7), (0, -back), (-w * .55, -back * .7)]
    [bracket(b, (V(0, -z, 0), F[1]), ccw(q), .012, 3, BRASS) for q in (o, t)]; lathe(b, [(0, z - .016), (w * .9, z - .016), (w * .9, z + .004), (w * .6, z + .016), (0, z + .018)], (0, 0, 0), (0, -1, 0), 24, BRASS, 5); lathe(b, [(0, 0), (.030, 0), (.030, z - .01), (0, z - .01)], (0, 0, 0), (0, -1, 0), 14, IRON, 5)
    return udone(ctx, module=None, pivot="axle of the hands on the dial; points to the top mark, turns round local Y", connections=[("axle", (0, 0, 0), (0, 1, 0))], view=dict(az=-105, eye=.4, ground=False, ground_z=-back - .05, fill=.9), close=dict(at=(0, 0, L_ * .3), az=-110, pitch=10, dist=L_ * 1.5), notes="Hand of the tower clock. To the right as seen from outside is a positive turn; at the real pace of the game's day or stopped, as the story needs.")
def hand_hour(seed): return hand(seed, .92, .125, .26, .055)
def hand_minute(seed): return hand(seed, 1.30, .085, .34, .082)

HP = [(2.05, 0, 0), (2.36, 0, 1.6), (2.46, 0, 3.4), (2.20, 0, 5.2), (1.55, 0, 7.05), (.58, 0, 8.8)]; ZB = 4.05
def tower_crown(seed):
    ctx = Ctx(seed); b = ctx.b; z = 0.
    for i, (hh, d) in enumerate(((.42, 3.42), (.40, 3.30))): ashlar(b, -d, d, -d, d, [z, z + hh], key_seed(seed, "a", i), .8, 1.3, depth=.40, core=False, spacing=.24, moss=.2, amp=.006, chips=.022); z += hh
    band_course(b, 3.30, z, z + .20, .10, key_seed(seed, "t"), depth=.55, chamfer=.01, moss=.3); zf = z + .13; [slab_grid(b, np.array([[(x, y, zf) for y in (-2.90, -1.0, 1.0, 2.90)] for x in (x0, x0 + .725)]), .012, LEAD, key_seed(seed, "ld", x0), grime=.6, moss=.15) for x0 in np.arange(8) * .725 - 2.90]; [rod(b, (x, -2.90, zf + .012), (x, 2.90, zf + .012), .028, LEAD, 6, 8, grime=.6) for x in np.arange(1, 8) * .725 - 2.90]; caps(b, 3.2, zf - .03, True); caps(b, 3.35, .012, False); ctx.hbox(-3.42, 3.42, -3.42, 3.42, 0, z + .13)
    n = 64
    for s in (-1, 1):
        x0 = s * 2.05; [hewf(b, FL, x0 - .94, x0 + .94, y0, y1, zf - .02, zf + .46, key_seed(seed, "ft", s, y0), r=.035, moss=.2) for y0, y1 in ((-1.15, -.01), (.01, 1.15))]; ctx.hbox(x0 - .94, x0 + .94, -1.15, 1.15, zf, zf + .46)
        C = spline([(s * x, y, zz + zf + .44) for x, y, zz in HP], n); t = np.linspace(0, 1, n); w = np.interp(t, [0, .06, .30, .60, .85, 1], [.72, .76, .72, .50, .21, .012]); d = np.interp(t, [0, .06, .30, .60, .85, 1], [.84, .90, .84, .60, .26, .014])
        rad = lambda i, a, k=1., g=0.: (((w[i] + g) * np.sign(math.cos(a)) * abs(math.cos(a)) ** .82), (d[i] + g) * math.sin(a) * (1 - .24 * math.cos(a) * s)); G = shell(b, C, key_seed(seed, "h", s), rad, PATINA, 32, .012, grime=.45)
        for i in range(5, n - 5, 6): q = np.array([[C[i] + (G[i, j] - C[i]) * (1 + .012 / max(np.linalg.norm(G[i, j] - C[i]), .05))] for j in range(33)])[:, 0]; tube(b, q[:-1], .017, PATINA, 7, key_seed(seed, s, i), closed=True)      # standing seams of the copper sheets
        for j in (0, 8, 16, 24): e = slice(1, n - 6); q = G[e, j] + (G[e, j] - C[e]) / np.linalg.norm(G[e, j] - C[e], axis=1)[:, None] * .008; tube(b, q, .011, PATINA, 6, key_seed(seed, "l", s, j))
        for a, c, g in ((0, .16, .075), (.16, .22, .11)): q = np.linspace(0, 2 * math.pi, 41)[:-1]; o = [(x0 + (.74 + g) * np.sign(math.cos(a_)) * abs(math.cos(a_)) ** .82, (.88 + g) * math.sin(a_) * (1 - .24 * math.cos(a_) * s)) for a_ in q]; prism(b, ccw(o), (V(0, 0, zf + .46 + c), I3), c - a, GIRON, 5, grime=.6)
        [bolt(b, (x0 + .80 * math.cos(a), .95 * math.sin(a), zf + .68), UP, .030, 6, GIRON) for a in np.arange(12) * math.pi / 6 + .26]
        idx = [0, 14, 28, 42, 54, n - 1]; [ctx.hulls.append([tuple(G[i, j]) for i in (i0, i1) for j in range(0, 32, 4)]) for i0, i1 in zip(idx[:-1], idx[1:])]
    zb = zf + ZB; X_ = 1.98                                  # beam for the bell between the horns
    for y in (-.13, .13): ibar(b, [(x, y, zb) for x in np.linspace(-X_, X_, 9)], (0, 1, 0), .34, .20, key_seed(seed, "ib", y), pitch=.22, r=.014, heads=(1, -1))
    for s in (-1, 1): lobox(b, (.05, .66, .52), (s * (X_ - .03), 0, zb), X3, GIRON, 7, .0004, .6); [bolt(b, (s * (X_ - .055), y, zb + q), (-s, 0, 0), .024, 8, GIRON) for y in (-.27, .27) for q in (-.19, .19)]; lobox(b, (.16, .52, .10), (s * .74, 0, zb - .20), X3, GIRON, 9, .0004, .6); lobox(b, (.13, .16, .34), (s * .74, 0, zb - .38), X3, GIRON, 10, .0004, .6); lathe(b, [(0, -.085), (.085, -.085), (.085, .085), (0, .085)], (s * .74, 0, zb - .46), (1, 0, 0), 20, BRASS, 3)
    ctx.hbox(-X_, X_, -.24, .24, zb - .20, zb + .19)
    for x, y in ((-2.98, -2.98), (2.98, -2.98), (2.98, 2.98), (-2.98, 2.98)): hew(b, (.34, .34, .16), (x, y, zf + .10), I3, LIME, key_seed(x, y), r=.03, moss=.3); lathe(b, [(0, 0), (.13, 0), (.15, .10), (.10, .20), (.05, .25), (0, .26)], (x, y, zf + .17), UP, 20, LIME, key_seed(y, x), moss=.3)
    return udone(ctx, module=None, pivot="centre of the tower, z = 0 on the cornice of the clock storey", connections=[("bottom", (0, 0, 0), (0, 0, -1)), ("bell axle", (0, 0, round(zb - .46, 3)), (1, 0, 0))], view=dict(**VB, fill=.98), close=dict(at=(0, 0, 3.6), az=-118, pitch=2, dist=7.5), notes="Top of the horned clock tower: stepped footing, two curved horns of copper sheet, 8.7 m high and sharp towards the tip, and the iron beam that carries the bell. The large sister of ORRA-1280 HornClock.")

def tower_bell(seed):
    ctx = Ctx(seed); b = ctx.b; R = .80; rod(b, (-.84, 0, 0), (.84, 0, 0), .055, IRON, 1, 16); ts(b, (-.62, 0, -.05), (.62, 0, -.05), .26, .34, TIMBER, key_seed(seed, "y"), checks=2, r=.02)
    for x in (-.40, .40): [flat(b, frame((0, s * .134, 0), (0, s, 0)), [(q - .035, -.40) for q in (x * s,)] + [(x * s + .035, -.40), (x * s + .035, .14), (x * s - .035, .14)], 0, .010, IRON, 4) for s in (-1, 1)]; lobox(b, (.07, .30, .012), (x, 0, .128), X3, IRON, 5, .0003, .6); [bolt(b, (x, s * .134, q), (0, s, 0), .018, 6) for s in (-1, 1) for q in (-.02, -.12, -.33)]
    z0 = -.30; P = [(0, 0), (.20, 0), (.34, -.03), (.43, -.10), (.47, -.22), (.49, -.42), (.52, -.66), (.58, -.88), (.67, -1.06), (.78, -1.20), (.80, -1.26), (.78, -1.30), (.735, -1.30), (.66, -1.16), (.56, -.96), (.48, -.74), (.445, -.46), (.42, -.24), (.36, -.13), (.22, -.07), (0, -.07)]
    lathe(b, [(r, z0 + z) for r, z in P[::-1]], (0, 0, 0), UP, 64, BRASS, key_seed(seed, "b"), grime=.65); [lathe(b, [(r - .02, z0 + z - .02), (r + .012, z0 + z - .014), (r + .016, z0 + z), (r + .012, z0 + z + .014), (r - .02, z0 + z + .02)], (0, 0, 0), UP, 64, BRASS, 3) for r, z in ((.476, -.27), (.482, -.33), (.61, -.93), (.625, -.965), (.74, -1.14))]
    for a in np.arange(6) * math.pi / 3: tube(b, spline([(.05 * math.cos(a), .05 * math.sin(a), z0 + .10), (.16 * math.cos(a), .16 * math.sin(a), z0 + .09), (.20 * math.cos(a), .20 * math.sin(a), z0 + .02), (.17 * math.cos(a), .17 * math.sin(a), z0 - .02)], 9), .032, BRASS, 9, 4)
    lathe(b, [(0, z0 - .02), (.09, z0 - .02), (.09, z0 + .14), (0, z0 + .14)], (0, 0, 0), UP, 18, BRASS, 5); rod(b, (0, .02, z0 - .06), (.0, .10, z0 - 1.12), .026, IRON, 7, 10); blob(b, (0, .11, z0 - 1.20), (.10, .10, .13), IRON, 8, sub=2, amp=.05, grime=.7); rod(b, (0, .115, z0 - 1.32), (0, .118, z0 - 1.46), .03, IRON, 9, 10)
    ctx.hulls.append([(r * math.cos(a), r * math.sin(a), z0 + z) for r, z in ((.44, 0), (.5, -.5), (.80, -1.30)) for a in np.arange(10) * math.pi / 5]); ctx.hbox(-.62, .62, -.15, .15, -.30, .14)
    return udone(ctx, module=None, pivot="axle of the bell; it swings round local X", connections=[("axle", (0, 0, 0), (1, 0, 0))], view=dict(az=-120, eye=.9, ground=False, ground_z=-1.9, fill=.95), close=dict(at=(0, 0, -.9), az=-120, pitch=-8, dist=3.0), notes="Bronze-coloured bell of the clock tower, 1.60 m wide, with timber yoke and clapper. Swings round local X, up to 35 degrees to each side without touching horns or beam.")
