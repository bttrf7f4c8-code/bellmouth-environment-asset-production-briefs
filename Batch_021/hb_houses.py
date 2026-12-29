"""ORRA-0594, 0595, 0600 and 1094, 1095, 1100: stores, waiting shelters, fish tables."""
from hb_boats import *
CLEAR = register_material("M_BM_HallGlass", 1., None, kind="glass", color=(.84, .90, .87))        # thin reeded roof glass; the reeds are a normal-map option in the README

def glass_sheet(b, G, seed, t=.005): return slab_grid(b, G, t, CLEAR, seed, grime=.15)
def corrugated(b, fn, x0, x1, s0, s1, seed, pitch=.125, amp=.018, ns=None, mat=GIRON, t=.003, grime=.5):
    """Corrugated sheet, waves along x. fn(s) -> (y, z, ny, nz) of the surface line at arc length s."""
    n = int(round((x1 - x0) / pitch * 6)); xs = np.linspace(x0, x1, n + 1); S_ = np.linspace(s0, s1, ns or max(2, int((s1 - s0) / .35) + 2)); r = np.random.default_rng(seed); lift = np.linspace(.0, .010, len(S_))[::-1]
    G = np.zeros((n + 1, len(S_), 3)); w = amp * np.cos((xs) / pitch * 2 * math.pi)
    for j, q in enumerate(S_): y, z, ny, nz = fn(q); G[:, j] = np.stack([xs, y + ny * (w + lift[j]), z + nz * (w + lift[j])], 1)
    return slab_grid(b, G, t, mat, seed, grime=grime)

# ---------------------------------------------------------------- stores
def tackle_store(seed):
    ctx = Ctx(seed); b = ctx.b; W, D_, zf, zh, zl = 1.10, .90, .52, 2.72, 2.24
    for x in (-.85, 0, .85):
        for y in (-.68, .68): lathe(b, [(0, -.12), (.15, -.12), (.155, -.05), (.105, .27), (.10, .30), (.205, .31), (.225, .335), (.19, .375), (.08, .398), (0, .40)], (x, y, 0), n=16, mat=LIME, seed=key_seed(seed, "st", x, y), moss=.3, grime=.6)
    for y in (-.68, .68): tb(b, FL, -W, W, y - .055, y + .055, .395, .465, TIMBER, key_seed(seed, "s", y), checks=1, r=.008)
    boards(b, FL, -W, W, -D_, D_, .465, zf, "v", key_seed(seed, "fl"), .14, .19, .003); h = lambda y: zh + (zl - zh) * (y + D_) / (2 * D_)
    for sx in (-1, 1):
        for y, z1 in ((-D_ + .05, h(-D_)), (D_ - .05, h(D_))): tb(b, FL, sx * W - .05 * (1 + sx) + 0, sx * W + .05 * (1 - sx), y - .05, y + .05, zf, z1, TIMBER, key_seed(seed, "p", sx, y), "w", checks=1, r=.006)
    F_, B_ = frame((0, -D_, 0), (0, -1, 0)), frame((0, D_, 0), (0, 1, 0)); dw0, dw1, dh = -.18, .72, zf + 1.86
    strip_boards(b, F_, rect(-W, dw0 - .06, zf - .07, h(-D_)), key_seed(seed, "f1"), .13, .19, 0, .022, TIMBER, .045); strip_boards(b, F_, rect(dw1 + .06, W, zf - .07, h(-D_)), key_seed(seed, "f2"), .13, .19, 0, .022, TIMBER, .045); strip_boards(b, F_, rect(dw0 - .06, dw1 + .06, dh + .06, h(-D_)), key_seed(seed, "f3"), .13, .19, 0, .022, TIMBER, .045); strip_boards(b, B_, rect(-W, W, zf - .07, h(D_)), key_seed(seed, "bk"), .13, .19, 0, .022, TIMBER, .045)
    for sx in (-1, 1): strip_boards(b, frame((sx * W, 0, 0), (sx, 0, 0)), [(-D_ - .022, zf - .07), (D_ + .022, zf - .07), (D_ + .022, h(sx * D_)), (-D_ - .022, h(-sx * D_))], key_seed(seed, "sd", sx), .13, .19, 0, .022, TIMBER, .045)
    for u in (dw0 - .03, dw1 + .03): tb(b, F_, u - .035, u + .035, zf, dh + .07, .0, .045, P_DEEP, key_seed(seed, "j", u), "v", checks=0, r=.004)
    tb(b, F_, dw0 - .09, dw1 + .09, dh, dh + .08, .0, .055, P_DEEP, 5, checks=0, r=.005); strip_boards(b, F_, rect(dw0 + .008, dw1 - .008, zf + .01, dh - .008), key_seed(seed, "dr"), .14, .18, .004, .026, P_DEEP)
    for v in (zf + .28, dh - .30): flat(b, F_, [(dw0 + .02, v - .022), (dw1 - .18, v - .013), (dw1 - .15, v), (dw1 - .18, v + .013), (dw0 + .02, v + .022)], .033, .006, seed=6); [bolt(b, (dw0 + q, -D_ - .034, v), (0, -1, 0), .008, 4) for q in (.10, .34, .58)]
    ring(b, (dw1 - .09, -D_ - .055, zf + .92), .042, .008, (0, -1, .0), n=18); lathe(b, [(0, 0), (.022, 0), (.018, .014), (0, .018)], (dw1 - .09, -D_ - .026, zf + .962), (0, -1, 0), 12, IRON, 4); lobox(b, (.07, .012, .10), (dw1 - .09, -D_ - .032, zf + .78), hk.X3, IRON, 7, .0003, .7)
    a = math.atan2(zh - zl, 2 * D_); Lr = (2 * D_ + .52) / math.cos(a); v_ = V(0, math.cos(a), -math.sin(a)); O = V(W + .22, -D_ - .30, h(-D_ - .30) + .075); 
    for x in (-.95, 0, .95): ts(b, (x, -D_ - .24, h(-D_ - .24) + .03), (x, D_ + .18, h(D_ + .18) + .03), .06, .07, TIMBER, key_seed(seed, "rf", x), checks=0)
    fr = (V(-W - .22, D_ + .22, h(D_ + .22) + .070), np.stack([(1., 0, 0), -v_, np.cross((1., 0, 0), -v_)], 1)); fr = (V(W + .22, D_ + .22, h(D_ + .22) + .070), np.stack([(-1., 0, 0), -v_, np.cross((-1., 0, 0), -v_)], 1)); strip_boards(b, fr, rect(0, 2 * W + .44, 0, Lr), key_seed(seed, "rb"), .16, .22, 0, .022); roofing(b, (fr[0] + fr[1][:, 2] * .022, fr[1]), rect(0, 2 * W + .44, -.03, Lr), "shingle", key_seed(seed, "sh"), .35, .03)
    ts(b, (-W - .24, -D_ - .31, h(-D_ - .30) + .11), (W + .24, -D_ - .31, h(-D_ - .30) + .11), .024, .13, TIMBER, 7, checks=0)
    hew(b, (.95, .42, .30), (.27, -D_ - .27, .13), I3, LIME, 8, r=.035, amp=.01, chips=.03, moss=.2)
    for y, z in ((-.50, 1.55), (.50, 1.42)): rod(b, (W + .02, y, z), (W + .15, y, z + .02), .014, TIMBER, 9, 8); rod(b, (W + .02, y, z + .22), (W + .15, y, z + .24), .014, TIMBER, 9, 8)
    for k, z in enumerate((1.50, 1.73)): lathe(b, [(0, -1.12), (.020, -1.12), (.022, .55), (.020, .62), (.0, .62)], (W + .085, 0, z + .04), (0, 1, -.05), 10, TIMBER, 10 + k, grime=.4); tb(b, (V(W + .085, .84, z - .003), rot("x", -.05)), -.012, .012, -.24, .24, -.062, .062, BLEACH, 12 + k, "v", checks=0, r=.008)
    for k in range(5): ring(b, (-.62, -D_ - .05 - .013 * (k % 3), 1.62 - .012 * k), .15 + .008 * k, .010, (0, 1, .04), ROPE, k, n=28, seg=7)
    rod(b, (-.62, -D_, 1.77), (-.62, -D_ - .12, 1.79), .013, TIMBER, 4, 8); [lathe(b, [(0, 0), (.03, .004), (.062, .035), (.070, .072), (.062, .110), (.03, .140), (0, .145)], (-.98 + .02 * q, -D_ - .09, 1.55 - .15 * q), (0, 0, 1), 14, HRED if q % 2 else BLEACH, 6 + q, grime=.6) for q in range(3)]; line(b, (-.98, -D_ - .09, 1.88), (-.94, -D_ - .09, 1.30), 0, .006, 5); rod(b, (-.98, -D_, 1.88), (-.98, -D_ - .11, 1.88), .010, TIMBER, 5, 8)
    ctx.hbox(-W - .03, W + .03, -D_ - .03, D_ + .03, 0, zl); ctx.hulls.append([(x, y, z) for x in (-W - .22, W + .22) for y, z in ((-D_ - .3, h(-D_ - .3) + .02), (-D_ - .3, h(-D_ - .3) + .16), (D_ + .22, h(D_ + .22) + .02), (D_ + .22, h(D_ + .22) + .16))]); ctx.hbox(-.20, .74, -D_ - .48, -D_ - .06, 0, .28)
    return hdone(ctx, wet=False, pivot="centre of the floor, z = 0 on the quay; door on -Y", connections=[("door", (.27, -D_ - .5, 0), (0, -1, 0))], view=dict(az=-52, eye=1.6, ground_z=0), close=dict(at=(.0, -.9, 1.5), az=-66, pitch=6, dist=1.9), notes="One-person tackle store, 2.2 x 1.8 m, on mushroom stones that keep rats and damp out. Closed, no interior. Oars, floats and a line hang outside.")
SY, SP, SR = 9., 3.55, 2.35                                               # transit shed: depth, spring line, rise of the arch
def shed_line():
    """Outline of the hall in the y-z plane as an arc-length table: front post, arch, rear post."""
    yc = SY / 2; w = yc - .20; R = (w * w + SR * SR) / (2 * SR); zc = SP + SR - R; a0 = math.asin(w / R); a = np.linspace(a0, -a0, 41); P = np.stack([yc - R * np.sin(a), zc + R * np.cos(a)], 1); N_ = np.stack([-np.sin(a), np.cos(a)], 1); s = R * (a0 - a); return P, N_, s, R, zc
def shed_fn(off=0.):
    P, N_, s, R, zc = shed_line(); return (lambda q: (np.interp(q, s, P[:, 0]) + off * np.interp(q, s, N_[:, 0]), np.interp(q, s, P[:, 1]) + off * np.interp(q, s, N_[:, 1]), np.interp(q, s, N_[:, 0]), np.interp(q, s, N_[:, 1]))), s[-1]
def transit_shed(seed):
    ctx = Ctx(seed); b = ctx.b; L_ = 5.; P, N_, s, R, zc = shed_line(); f, S_ = shed_fn(.17)
    for x in (1.25, 3.75):
        for y in (.20, SY - .20): hew(b, (.52, .40, .62), (x, y + (.05 if y < 1 else -.05), .27), I3, LIME, key_seed(seed, "ft", x, y), r=.03, amp=.008, chips=.03, moss=.25, grime=.65); lobox(b, (.30, .32, .022), (x, y + (.02 if y < 1 else -.02), .592), hk.X3, GIRON, 4, .0004, .7); [bolt(b, (x + e * .11, y + (.02 if y < 1 else -.02) + g * .12, .60), (0, 0, 1), .016, 5, GIRON) for e in (-1, 1) for g in (-1, 1)]; ctx.hbox(x - .26, x + .26, y - .16, y + .22, 0, .60); ctx.hbox(x - .09, x + .09, y - .14, y + .14, .60, SP)
        pts = np.vstack([[(x, .20, z) for z in np.linspace(.60, SP - .10, 6)], np.c_[np.full(41, x), P], [(x, SY - .20, z) for z in np.linspace(SP - .10, .60, 6)]]); ibar(b, pts, (1, 0, 0), .26, .15, key_seed(seed, "rib", x), pitch=.22, r=.012, heads=(-1, 1))
        for y, d in ((.33, 1), (SY - .33, -1)): spandrel(b, V(x, y, SP + .50), (0, d, 0), 1.05, key_seed(seed, "sp", x, y), .07)
        for q in np.linspace(.0, S_ * .5, 4)[1:3]: pass
        rod(b, (x, .33, SP - .05), (x, SY - .33, SP - .05), .016, IRON, 6, 10); rod(b, (x, SY / 2, SP - .05), (x, SY / 2, SP + SR - .12), .012, IRON, 7, 8); lathe(b, [(0, -.10), (.030, -.10), (.030, .10), (0, .10)], (x, SY / 2, SP - .05), (0, 1, 0), 10, IRON, 8)
    pu = np.linspace(.10, S_ - .10, 11)
    for k, q in enumerate(pu): y, z, ny, nz = shed_fn(.152)[0](q); n_ = V(0, ny, nz); lbar(b, V(0.002, y, z) - n_ * .015, V(L_ - .002, y, z) - n_ * .015, .055, .006, n_, key_seed(seed, "pu", k), GIRON)
    e = np.array([-.55, .13, .30, .48, .66, .84, 1.0]) * S_; e[0] = -.0; bands = [(-.30, .17 * S_), (.17 * S_, .34 * S_), (.34 * S_, .50 * S_), (.50 * S_, .66 * S_), (.66 * S_, .83 * S_), (.83 * S_, S_ + .30)]; fx = shed_fn(.205)[0]; y0, z0, ny0, nz0 = fx(0.); y1, z1, ny1, nz1 = fx(S_)
    def fo(q):
        if q < 0: return y0 + q * nz0, z0 + q * abs(ny0), ny0, nz0
        if q > S_: return y1 + (q - S_) * nz1, z1 - (q - S_) * abs(ny1), ny1, nz1
        return fx(q)
    for k, (a, c) in enumerate(bands):                                    # glass at both sides of the crown, painted sheets below and on the ridge line
        if k in (1, 4): corrugated(b, fo, 0, L_, a - .04, c + .10, key_seed(seed, "gl", k), mat=CLEAR, t=.004, grime=.2)
        else: corrugated(b, fo, 0, L_, a - .04, c + (.10 if k < 5 else 0), key_seed(seed, "sh", k))
    for q in pu[1:-1:2]: y, z, ny, nz = fo(q); rivets(b, [(x, y + ny * .030, z + nz * .030) for x in np.arange(.125, L_, .5)], (0, ny, nz), .010, 9)
    ey, ez, _, _ = fo(-.30); G = np.array([[(x, ey + .02 + .095 * math.cos(t), ez - .075 + .085 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 9)] for x in (0, L_)]); slab_grid(b, G, .004, GIRON, 10); [flat(b, frame((x, 0, 0), (1, 0, 0), (0, 0, 1)), rect(ey + .10, .24, ez - .02, ez + .015), .02, .030, GIRON, 5) for x in (.6, 2.5, 4.4)]
    ts(b, (.002, .20, SP - .02), (L_ - .002, .20, SP - .02), .16, .20, GIRON, key_seed(seed, "hd"), checks=0, r=.006); lbar(b, (.002, .03, SP - .16), (L_ - .002, .03, SP - .16), .07, .010, (0, 0, 1), 11, GIRON); rivets(b, [(x, .118, SP - .02 + e_ * .07) for x in np.arange(.1, L_, .2) for e_ in (-1, 1)], (0, -1, 0), .010, 12)      # beam over the front, rail for the sliding doors
    for x in (1.25, 3.75): plate(b, [(x + u, .04, z) for u, z in ((-.05, SP - .10), (.05, SP - .10), (.05, SP - .02), (-.05, SP - .02))], (0, -1, 0), .012, GIRON, 13)
    wy = SY - .06; coursed(b, frame((0, wy + .12, 0), (0, 1, 0)), 0, L_, [.30, .28, .26, .26], .45, .85, key_seed(5, "pl"), -.10, us=-1, periodic=True, depth=.30, dome=.016, moss=.2, spacing=.075); coursed(b, frame((0, wy - .18, 0), (0, -1, 0)), 0, L_, [.30, .28, .26, .26], .45, .85, key_seed(6, "pl"), -.10, periodic=True, depth=.10, dome=.012, moss=.1, spacing=.075); st = courses(L_, [.12], .7, 1.1, key_seed(7, "cp"), 0, 1.0, True, 0.); [hew(b, (c - a - .008, .42, .118), ((a + c) / 2, wy - .03, 1.06), I3, LIME, i, r=.022, amp=.005, moss=.2) for a, c, _, _, i in st]
    vert = lambda q: (wy + .06, 1.10 + q, 1., 0.); corrugated(b, lambda q: (wy + .06, 1.08 + q, 1., 0.), 0, L_, 0, SP - 1.0, key_seed(seed, "bw"), ns=4); [lbar(b, (.002, wy + .03, z), (L_ - .002, wy + .03, z), .055, .006, (0, 0, 1), 14, GIRON) for z in (1.35, 2.25, 3.2)]
    dz, dy0 = 1.02, SY - 3.1                                              # loading deck at the back
    planks(b, .002, L_ - .002, dy0, wy - .20, key_seed(seed, "dk"), "u", dz, .055, .17, .23, .005, joists=(.35, 2.5, 4.65), mat=TIMBER, moss=0.); [tb(b, FL, x - .07, x + .07, dy0 + .02, wy - .22, dz - .235, dz - .056, TIMBER, key_seed(seed, "dj", x), "v", checks=1) for x in (.35, 1.42, 2.5, 3.58, 4.65)]; ts(b, (.002, dy0 + .09, dz - .335), (L_ - .002, dy0 + .09, dz - .335), .16, .20, TIMBER, 15, checks=2); tb(b, FL, .002, L_ - .002, dy0 - .055, dy0, dz - .22, dz - .02, TIMBER, 16, checks=1, r=.012, wear=.01)
    for x in (.62, 2.5, 4.38): tb(b, FL, x - .09, x + .09, dy0 + .01, dy0 + .17, -.05, dz - .435, TIMBER, key_seed(seed, "dp", x), "w", checks=2, r=.012)
    ctx.hbox(0, L_, dy0 - .05, wy, dz - .44, dz); [ctx.hbox(x - .09, x + .09, dy0 + .01, dy0 + .17, 0, dz - .44) for x in (.62, 2.5, 4.38)]; ctx.hbox(0, L_, wy - .20, wy + .14, 0, SP)
    Q = [fo(q) for q in np.linspace(-.30, S_ + .30, 9)]
    for i in range(8): ctx.hulls.append([(x, Q[k][0] - Q[k][2] * w, Q[k][1] - Q[k][3] * w) for x in (0, L_) for k in (i, i + 1) for w in (-.02, .10)])
    ctx.hbox(0, L_, .10, .30, SP - .14, SP + .10)
    return hdone(ctx, wet=False, module=(L_, 0, 0), clips=tile_clips(0, L_, cap=True), pivot="front corner of the bay: x = 0 start of the run, front line at y = 0, hall towards +Y, z = 0 on the quay", connections=[("bay_start", (0, 0, 0), (-1, 0, 0)), ("bay_end", (L_, 0, 0), (1, 0, 0)), ("door_rail", (1.25, .03, SP - .16), (0, -1, 0)), ("end_wall_start", (0, 0, 0), (-1, 0, 0)), ("end_wall_end", (L_, 0, 0), (1, 0, 0))], view=dict(az=-60, eye=1.7, ground_z=0), close=dict(at=(2.5, 1.2, 3.2), az=-64, pitch=-6, dist=4.6),
        notes="Repeating bay of an arched transit shed, 5 x 9 m, 5.9 m high inside: riveted green ribs at x = 1.25 and 3.75, corrugated roof with two glazed strips, stone and sheet rear wall, loading deck at 1.02 m. The front is open; hang up to two sliding leaves per bay. Close the ends with the glazed end wall. No floor: the quay paving runs through.")
def shed_door(seed):
    ctx = Ctx(seed); b = ctx.b; W, H = 2.46, 3.28; fr = FR
    strip_boards(b, fr, rect(.05, W - .05, .10, H - .05), key_seed(seed, "bd"), .15, .19, -.030, -.004, P_DEEP)
    for u0, u1, v0, v1, g in ((0, .14, .05, H, "v"), (W - .14, W, .05, H, "v"), (0, W, .05, .24, "u"), (0, W, H - .16, H, "u"), (0, W, 1.62, 1.76, "u")): tb(b, fr, u0 + (.14 if g == "u" else 0), u1 - (.14 if g == "u" else 0), v0, v1, -.004, .030, P_DEEP, key_seed(seed, u0, v0), g, checks=0, r=.004)
    for v0, v1 in ((.24, 1.62), (1.76, H - .16)): ts(b, fr[1] @ V(.17, v0 + .04, .012) + fr[0], fr[1] @ V(W - .17, v1 - .04, .012) + fr[0], .10, .030, P_DEEP, key_seed(seed, "x", v0), up=(0, -1, 0), checks=0, r=.004)
    for u in (.42, W - .42):
        flat(b, fr, rect(u - .045, u + .045, H - .42, H + .20), .040, .010, GIRON, 4); sheave(b, fr[1] @ V(u, H + .165, .015) + fr[0], .085, (0, 1, 0), 5, GIRON, .7); [bolt(b, fr[1] @ V(u, H - q, .040) + fr[0], (0, -1, 0), .013, 6, GIRON) for q in (.08, .20, .34)]
    for w, s in ((.030, 1), (-.030, -1)): tube(b, [fr[1] @ V(W - .07, z, w + s * q) for z, q in ((1.0, 0), (1.0, .055), (1.03, .070), (1.27, .070), (1.30, .055), (1.30, 0))], .010, IRON, 8, 7)
    ctx.hbox(0, W, -.03, .03, .05, H)
    return hdone(ctx, wet=False, pivot="lower left corner of the leaf seen from the quay, z = 0 at floor level, back of the boards on y = 0.03", connections=[("rail", (.42, 0, H + .08), (0, 0, 1))], view=dict(az=-66, eye=1.6, ground_z=0), notes=f"Sliding leaf {W} x {H} m of painted boards on two rollers. In the shed bay set it at x = 0..2.54, y = -0.02; slide along X. One mesh, handles on both sides.")
def shed_end(seed):
    ctx = Ctx(seed); b = ctx.b; P, N_, s, R, zc = shed_line(); hp = 1.12; O = V(0, 0, 0); fr = frame((0, 0, 0), (-1, 0, 0)); arch = lambda y, off=0.: zc + math.sqrt(max((R - off) ** 2 - (y - SY / 2) ** 2, 0)); u = lambda y: -y
    coursed(b, frame((-.24, 0, 0), (-1, 0, 0)), .02, SY - .04, [.30, .28, .26, .28], .45, .85, key_seed(seed, "a"), -.10, us=-1, depth=.24, dome=.016, moss=.2, spacing=.075); coursed(b, frame((.0, 0, 0), (1, 0, 0)), .02, SY - .04, [.30, .28, .26, .28], .45, .85, key_seed(seed, "b"), -.10, depth=.20, dome=.012, moss=.08, spacing=.075); cap_row(b, (-.12, .0, hp + .10), (-.12, SY, hp + .10), .40, .12, key_seed(seed, "cp"), moss=.2)
    z0 = hp + .10; ys = np.r_[.14, np.linspace(.14, SY - .14, 15)[1:-1], SY - .14]; x = -.12
    pts = np.vstack([[(x, .16, z) for z in np.linspace(z0, SP - .05, 5)], np.c_[np.full(41, x), P + N_ * -.02], [(x, SY - .16, z) for z in np.linspace(SP - .05, z0, 5)]]); ibar(b, pts, (1, 0, 0), .16, .12, key_seed(seed, "rim"), pitch=.25, r=.011, heads=(-1,))
    for k, y in enumerate(ys[1:-1]): big = k % 4 == 1 or k == 12; w = .075 if (k + 1) in (3, 7, 11) else .034; z1 = arch(y, .08); ts(b, (x, y, z0 + .02), (x, y, z1), w, .09 if w > .05 else .05, GIRON, key_seed(seed, "m", k), up=(1, 0, 0), checks=0, r=.003)
    for z in (z0 + .035, 2.05, 2.86, SP + .05, SP + .85, SP + 1.60):
        h_ = [y for y in np.linspace(.1, SY - .1, 400) if arch(y, .08) > z + .02]
        if h_: ts(b, (x, max(h_[0], .20), z), (x, min(h_[-1], SY - .20), z), .10 if z in (z0 + .035, SP + .05) else .034, .09 if z in (z0 + .035, SP + .05) else .05, GIRON, key_seed(seed, "t", round(z, 2)), up=(1, 0, 0), checks=0, r=.003)
    out = [(u(y), z) for y, z in [(.20, z0), (SY - .20, z0), (SY - .20, SP)] + [(q[0], q[1] - .06) for q in P[::-2]][1:-1] + [(.20, SP)]]; prism(b, ccw(np.array(out)), (V(x - .004, 0, 0), fr[1]), .006, CLEAR, 5, grime=.2)
    ctx.hbox(-.32, .08, 0, SY, 0, z0); ctx.hbox(-.2, -.04, .1, SY - .1, z0, SP); ctx.hulls.append([(q, p[0], p[1]) for q in (-.2, -.04) for p in P[::4]])
    return hdone(ctx, wet=False, pivot="as the bay: front line at y = 0, inner face at x = 0, wall towards -X; mirror or turn by 180 degrees (then shift by the 9 m depth) for the other end", connections=[("bay", (0, 0, 0), (1, 0, 0))], view=dict(az=212, eye=1.7, ground_z=0), close=dict(at=(-.2, 4.5, 3.2), az=200, pitch=2, dist=4.), notes="Glazed end wall of the transit shed: ashlar plinth, iron glazing bars, arched head. The pane is one sheet of translucent glass behind the bars.")

# ---------------------------------------------------------------- waiting shelters
def wind_hood(seed):
    ctx = Ctx(seed); b = ctx.b; R, zs, zp = 1.12, 2.12, .42; n = 24
    for k in range(9): a0, a1 = math.pi * k / 9 + .006, math.pi * (k + 1) / 9 - .006; q = [(r * math.cos(t), r * math.sin(t)) for r, t in ((R + .10, a0), (R + .10, (a0 + a1) / 2), (R + .10, a1), (R - .20, a1), (R - .20, a0))]; prism(b, ccw(q), (V(0, 0, zp + .004 * (k % 2)), I3), zp + .08, LIME, key_seed(seed, "pl", k), grime=.6, moss=.25)
    for k in range(n):                                                    # upright staves
        a = math.pi * (k + .5) / n; w = math.pi * R / n; tb(b, frame((R * math.cos(a), R * math.sin(a), 0), (math.cos(a), math.sin(a), 0)), -w / 2 + .002, w / 2 - .002, zp, zs, -.014, .014, P_DEEP, key_seed(seed, "sv", k), "v", checks=0, r=.003, grime=.4)
    a = np.linspace(0, math.pi, 33)
    for z, off, w, h in ((zp + .05, .024, .03, .08), (zs - .05, .024, .03, .10), (1.30, .022, .022, .06)): tube(b, np.stack([(R + off) * np.cos(a), (R + off) * np.sin(a), 0 * a + z], 1), w * .6, GIRON, 8, 5)
    ph = np.linspace(0, math.pi / 2, 12); r2 = R + .10; G = np.array([[(r2 * math.cos(t) * math.cos(p), r2 * math.sin(t) * math.cos(p), zs + .95 * math.sin(p)) for p in ph] for t in np.linspace(0, math.pi, 25)])                   # half dome, dressed in lead over boards
    slab_grid(b, G[:, :-1], .006, LEAD, 6, grime=.5, moss=.12); slab_grid(b, (G[:, :-1] - (0, 0, zs)) * .972 + (0, 0, zs), .018, BLEACH, 7, grime=.5)
    for t in np.linspace(0, math.pi, 9)[1:-1]: sweep(b, np.array([(r2 * 1.004 * math.cos(t) * math.cos(p), r2 * 1.004 * math.sin(t) * math.cos(p), zs + .955 * math.sin(p)) for p in ph[:-1]]), .035, .026, (-math.sin(t), math.cos(t), 0), LEAD, key_seed(seed, "rl", t), bevel=.008)
    q = np.linspace(0, math.pi, 29); arc = np.stack([(r2 + .01) * np.cos(q), 0 * q - .015, zs + .965 * np.sin(q)], 1); sweep(b, arc, .10, .028, (0, 1, 0), GIRON, 8, bevel=.006); sweep(b, arc * (1, 1, 1) - (0, .02, 0) - np.stack([np.cos(q), 0 * q, np.sin(q)], 1) * .045, .016, .075, (0, 1, 0), GIRON, 9); rivets(b, arc[1:-1:2] - (0, .034, 0) - np.stack([np.cos(q), 0 * q, np.sin(q)], 1)[1:-1:2] * .045, (0, -1, 0), .010, 10)
    lathe(b, [(.0, 0), (.075, 0), (.085, .03), (.05, .07), (.030, .12), (.045, .17), (.030, .215), (0, .235)], (0, .03, zs + .955), n=16, mat=LEAD, seed=11)
    for s in (-1, 1): cast_column(b, (s * (R + .055), -.03, 0), zs, key_seed(seed, "col", s), .045, .36, cap=.1)
    for rr, k in ((.68, 0), (.80, 1), (.92, 2)): t = np.linspace(.10, math.pi - .10, 27); slab_grid(b, np.array([[(q_ * math.cos(u_), q_ * math.sin(u_), .468) for u_ in t] for q_ in (rr - .053, rr + .053)]), .034, TIMBER, key_seed(seed, "seat", k), grime=.4)
    for t in np.linspace(.18, math.pi - .18, 6): d = V(math.cos(t), math.sin(t), 0); ts(b, d * .60 + (0, 0, .425), d * 1.0 + (0, 0, .425), .05, .05, GIRON, 12, checks=0, r=.004); tube(b, [d * .64 + (0, 0, .41), d * .66 + (0, 0, .24), d * .80 + (0, 0, .10), d * .94 + (0, 0, .06)], .016, GIRON, 8, 13)
    for k in range(6): hew(b, (.40, .52, .14), (-1.0 + .40 * k, -.02 + .22, -.03), I3, LIME, key_seed(seed, "fl", k), r=.012, amp=.003, chips=.012, grime=.6)
    for k in range(4): hew(b, (.40, .42, .14), (-.60 + .40 * k, .69, -.03), I3, LIME, key_seed(seed, "f2", k), r=.012, amp=.003, chips=.012, grime=.6)
    for k in range(6): t0, t1 = math.pi * k / 6, math.pi * (k + 1) / 6; ctx.hulls.append([(r * math.cos(t), r * math.sin(t), z) for r in (R - .05, R + .11) for t in (t0, t1) for z in (0, zs)]); ctx.hulls.append([(r * math.cos(t), r * math.sin(t), z) for r in (.63, .98) for t in (t0, t1) for z in (.0, .486)])
    ctx.hulls.append([(r2 * math.cos(t) * math.cos(p), max(0, r2 * math.sin(t) * math.cos(p)), zs + .95 * math.sin(p)) for t in np.linspace(0, math.pi, 7) for p in (0, .6, 1.2)])
    return hdone(ctx, wet=False, pivot="middle of the open front, z = 0 at paving level; opening on -Y", connections=[("front", (0, -.2, .04), (0, -1, 0))], view=dict(az=-64, eye=1.6, ground_z=0), close=dict(at=(0, .5, 1.3), az=-78, pitch=8, dist=2.2), notes="Wind hood for three people at a small landing: half-round boarded back, curved bench, lead half dome on a riveted arch. Turn the open side away from the weather.")
def waiting_hall(seed):
    ctx = Ctx(seed); b = ctx.b; HX, HY, zf, zc, rise = 4.5, 2.10, .12, 2.80, 1.28; XS = (-4.5, -1.5, 1.5, 4.5); r = np.random.default_rng(seed)
    y = -HY - .42                                                         # floor of flags with a kerb, 12 cm above the quay
    for j, d in enumerate(split_len(2 * HY + .84, .55, .80, r)):
        x = -HX - .34
        for i, l in enumerate(split_len(2 * HX + .68, .7, 1.2, r)): hew(b, (l - .008, d - .008, .20), (x + l / 2, y + d / 2, zf - .10 - r.uniform(0, .003)), I3, LIME, key_seed(seed, "fl", i, j), r=.010, amp=.003, chips=.012, moss=.05, grime=.45); x += l
        y += d
    masonry_box(b, -HX - .2, HX + .2, -HY - .3, HY + .3, -.06, zf - .02, 3); ctx.hbox(-HX - .34, HX + .34, -HY - .42, HY + .42, -.05, zf)
    zt = zf + zc
    for x in XS:
        for s in (-1, 1): cast_column(b, (x, s * HY, zf), zc, key_seed(seed, "c", x, s), .062, .46); ctx.hbox(x - .11, x + .11, s * HY - .11, s * HY + .11, zf, zt)
    for s in (-1, 1):                                                     # fascia beams with gutter and arched brackets
        ts(b, (-HX - .16, s * HY, zt + .11), (HX + .16, s * HY, zt + .11), .11, .22, GIRON, key_seed(seed, "bm", s), checks=0, r=.005, step=1.); G = np.array([[(x, s * (HY + .13 + .075 * math.cos(t)), zt + .215 + .07 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 9)] for x in np.linspace(-HX - .2, HX + .2, 7)]); slab_grid(b, G if s > 0 else G[:, ::-1], .005, GIRON, 5)
        rivets(b, [(x, s * (HY + .056), zt + q) for x in np.arange(-HX, HX + .1, .25) for q in (.035, .165)], (0, s, 0), .009, 6)
        for x0, x1 in zip(XS[:-1], XS[1:]): spandrel(b, V(x0 + .10, s * HY, zt), (1, 0, 0), .72, key_seed(seed, "s0", x0, s), .05); spandrel(b, V(x1 - .10, s * HY, zt), (-1, 0, 0), .72, key_seed(seed, "s1", x1, s), .05)
    R = (HY * HY + rise * rise) / (2 * rise); zo = zt + .22 + rise - R; a0 = math.asin(HY / R); A_ = np.linspace(-a0, a0, 25); arc = lambda x, off=0., a=A_: np.stack([0 * a + x, (R + off) * np.sin(a), zo + (R + off) * np.cos(a)], 1)
    for x in XS: ibar(b, arc(x, -.02), (1, 0, 0), .12, .075, key_seed(seed, "rb", x), tw=.010, tf=.012, pitch=.22, r=.008, heads=(-1,))
    for x in np.arange(-3.75, 4., .75):
        if x not in XS: sweep(b, arc(x, .012), .034, .05, (1, 0, 0), GIRON, key_seed(seed, "tb", x), bevel=.006)
    for a in np.linspace(-a0, a0, 7)[1:-1]: p = arc(0, -.025, np.array([a]))[0]; ts(b, (-HX, p[1], p[2]), (HX, p[1], p[2]), .035, .045, GIRON, key_seed(seed, "pu", a), up=(0, math.sin(a), math.cos(a)), checks=0, r=.003, step=1.5)
    aa = np.linspace(-a0 - .035, a0 + .035, 21); glass_sheet(b, np.array([[(x, (R + .045) * math.sin(a), zo + (R + .045) * math.cos(a)) for a in aa] for x in np.linspace(-HX - .10, HX + .10, 4)])[:, ::-1], 7)
    ts(b, (-HX - .12, 0, zo + R + .085), (HX + .12, 0, zo + R + .085), .16, .05, GIRON, 8, checks=0, r=.008, step=1.); [lathe(b, [(0, 0), (.05, 0), (.055, .02), (.025, .06), (.040, .11), (.022, .16), (.006, .26), (0, .265)], (s * (HX + .02), 0, zo + R + .10), n=14, mat=GIRON, seed=9) for s in (-1, 1)]
    hw_ = .78                                                             # dwarf wall and glazing: back and both ends
    runs = [(V(-HX, HY, 0), V(HX, HY, 0), V(0, 1, 0)), (V(-HX, -HY, 0), V(-HX, HY, 0), V(-1, 0, 0)), (V(HX, HY, 0), V(HX, -HY, 0), V(1, 0, 0))]
    for k, (p0, p1, o_) in enumerate(runs):
        d = unit(p1 - p0); L_ = np.linalg.norm(p1 - p0); fr = frame(p0, o_); sg = 1 if fr[1][:, 0] @ d > 0 else -1; lo, hi = .12, L_ - .12
        for w, sd in ((.11, 1), (-.11, -1)): f2 = frame(p0 + o_ * w, o_ * sd); coursed(b, f2, lo, hi - lo, [.22, .22, .22], .38, .70, key_seed(seed, "dw", k, sd), zf, us=1 if f2[1][:, 0] @ d > 0 else -1, depth=.13, dome=.010, moss=.08, rr=.014, spacing=.075)
        cap_row(b, p0 + d * lo + (0, 0, zf + hw_), p0 + d * hi + (0, 0, zf + hw_), .30, .12, key_seed(seed, "cp", k), r=.016, moss=.1); z0 = zf + hw_; n = int(round(L_ / .75)); q = lambda t, z, w=0.: p0 + d * t + V(0, 0, z) + o_ * w
        for i in range(n + 1):
            t = np.clip(i * L_ / n, .10, L_ - .10)
            if min(abs(t - c) for c in ([0, 3, 6, 9] if k == 0 else [0, L_])) > .12: ts(b, q(t, z0), q(t, zt), .035, .05, GIRON, key_seed(seed, "gb", k, i), up=o_, checks=0, r=.003)
        for z in (z0 + .02, 2.12, zt - .02): ts(b, q(.08, z), q(L_ - .08, z), .05 if z > 2.5 or z < 1.5 else .035, .05, GIRON, key_seed(seed, "gt", k, z), up=o_, checks=0, r=.003, step=1.5)
        gl_ = frame(p0, o_); us_ = lambda t: (q(t, 0) - p0) @ gl_[1][:, 0]; prism(b, ccw([(us_(.10), z0), (us_(L_ - .10), z0), (us_(L_ - .10), zt), (us_(.10), zt)]), gl_, .005, CLEAR, 10 + k, grime=.2); ctx.hulls.append([tuple(q(t, z, w)) for t in (.0, L_) for z in (zf, zt) for w in (-.12, .12)])
    for s in (-1, 1):                                                     # glazed lunettes at both ends
        x = s * HX; ts(b, (x, -HY, zt + .13), (x, HY, zt + .13), .09, .18, GIRON, key_seed(seed, "lb", s), checks=0, r=.004); P = [(p[1], p[2] - .05) for p in arc(x)[::2]]; fr = frame((x, 0, 0), (s, 0, 0)); prism(b, ccw([(s * p, z) for p, z in P]), fr, .005, CLEAR, 14, grime=.2)
        for y in (-1.4, -.7, 0, .7, 1.4): ts(b, (x, y, zt + .22), (x, y, zo + math.sqrt(R * R - y * y) - .06), .034, .05, GIRON, key_seed(seed, "ll", s, y), up=(1, 0, 0), checks=0, r=.003)
    for x in (-3., 3.):                                                   # benches with cast ends
        for e in (-1.05, 0, 1.05):
            for pts in ([(-.02, 0), (.02, .20), (.0, .43)], [(.46, 0), (.40, .22), (.44, .43)], [(.0, .43), (.22, .415), (.44, .43)], [(.44, .43), (.50, .62), (.56, .90)], [(.0, .43), (.03, .60), (.16, .66), (.44, .64)]): tube(b, [(x + e, HY - .82 + u, zf + v) for u, v in curve_(pts)], .015, GIRON, 8, 16)
        for u in (.02, .13, .24, .35): tb(b, FL, x - 1.20, x + 1.20, HY - .82 + u - .045, HY - .82 + u + .045, zf + .44, zf + .47, TIMBER, key_seed(seed, "bs", x, u), checks=0, r=.006, step=.6)
        for v in (.56, .68, .80): tb(b, (V(x, HY - .82 + .47 + (v - .43) * .25, zf + v + .04), rot("x", -.24)), -1.20, 1.20, -.018, .010, -.045, .045, TIMBER, key_seed(seed, "bb", x, v), checks=0, r=.006, step=.6)
        ctx.hbox(x - 1.2, x + 1.2, HY - .84, HY - .22, zf, zf + .48); ctx.hbox(x - 1.2, x + 1.2, HY - .36, HY - .20, zf + .48, zf + .92)
    F_ = frame((0, HY - .06, 0), (0, -1, 0)); tb(b, F_, -.62, .62, 1.32, 2.02, .0, .024, P_CREAM, 17, checks=0, r=.003); [tb(b, F_, *e, .0, .045, P_DEEP, 18 + i, g, checks=0, r=.004) for i, (e, g) in enumerate((((-.68, .68, 2.02, 2.09), "u"), ((-.68, .68, 1.25, 1.32), "u"), ((-.68, -.62, 1.32, 2.02), "v"), ((.62, .68, 1.32, 2.02), "v")))]                       # blank notice board
    for x in (-3., 0, 3.):                                                # hanging lamp housings
        zq = zo + R - .06; rod(b, (x, 0, zq), (x, 0, zq - .62), .008, IRON, 19, 8); lathe(b, [(.02, -.02), (.19, .015), (.195, .03), (.10, .085), (.055, .13), (.05, .19), (.02, .21), (0, .21)], (x, 0, zq - .80), n=24, mat=GIRON, seed=20, grime=.4); lathe(b, [(0, -.16), (.05, -.155), (.10, -.11), (.115, -.05), (.105, .0), (.0, .0)], (x, 0, zq - .785), n=20, mat=CLEAR, seed=21, grime=.1); ring(b, (x, 0, zq - .80), .12, .008, (0, 0, 1), BRASS, 22, 24)
    ctx.hulls += [[tuple(arc(x, w, np.array([a]))[0]) for x in (-HX - .1, HX + .1) for a in (a_, c_) for w in (0., .08)] for a_, c_ in zip(np.linspace(-a0, a0, 5)[:-1], np.linspace(-a0, a0, 5)[1:])]
    return hdone(ctx, wet=False, pivot="centre of the floor plan, z = 0 on the quay (floor at 0.12); open side on -Y", connections=[("front", (0, -HY - .42, zf), (0, -1, 0)), ("lamp", (0, 0, round(zo + R - .92, 3)), (0, 0, -1))], view=dict(az=-62, eye=1.7, ground_z=0), close=dict(at=(1.5, -2.1, 2.3), az=-70, pitch=0, dist=3.),
        notes="Ferry waiting hall of green cast iron and glass, 9 x 4.2 m: eight columns with arched brackets, barrel roof, glazed back and ends over a dwarf wall, open towards the quay. Two benches, a blank notice board, three lamp housings (no light source inside). Translucent glass: switch Nanite off for the glass section or split it off.")
def curve_(P, n=3):
    P = np.asarray(P, float)
    for _ in range(n): P = np.vstack([P[:1], np.stack([P[:-1] * .75 + P[1:] * .25, P[:-1] * .25 + P[1:] * .75], 1).reshape(-1, 2), P[-1:]])
    return P

# ---------------------------------------------------------------- fish tables
def fish_board(seed):
    ctx = Ctx(seed); b = ctx.b; W, D_, H = .62, .34, .90
    for s in (-1, 1):                                                     # crossed legs that fold together
        x = s * .47
        for e in (-1, 1): ts(b, (x + e * .022 * s, e * .30, .0), (x + e * .022 * s, -e * .27, H - .055), .036, .060, TIMBER, key_seed(seed, "lg", s, e), up=(1, 0, 0), checks=0, r=.006); lobox(b, (.05, .09, .012), (x + e * .022 * s, e * .30, .006), hk.X3, IRON, 4, .0003, .7)
        rod(b, (x - .06, .0, (H - .055) * .5 + .02), (x + .06, .0, (H - .055) * .5 + .02), .010, IRON, 5, 8)
    for y in (-.180, .180): tb(b, FL, -.52, .52, y - .02, y + .02, .16, .20, TIMBER, key_seed(seed, "rl", y), checks=0, r=.005)
    boards(b, FL, -W, W, -D_, D_ - .03, H - .05, H, "u", key_seed(seed, "tp"), .14, .18, .003, BLEACH); [tb(b, FL, x - .035, x + .035, -D_ + .03, D_ - .05, H - .09, H - .05, TIMBER, key_seed(seed, "bt", x), "v", checks=0) for x in (-.40, .40)]
    tb(b, FL, -W, W, D_ - .03, D_, H - .05, H + .13, BLEACH, key_seed(seed, "bk"), checks=1, r=.008); tb(b, FL, -W, -W + .025, -D_ + .06, D_ - .03, H, H + .07, BLEACH, 6, "v", checks=0, r=.005); lobox(b, (.018, .26, .026), (W - .10, -.03, H + .013), hk.X3, TIMBER, 7, .001, .6)
    G = np.array([[(W - .02 + .20 * t, -.03 + .11 * math.cos(q), H - .055 - .06 * t + .035 * (1 - math.sin(q))) for q in np.linspace(0, math.pi, 7)] for t in (0, .5, 1)]); slab_grid(b, G, .004, LEAD, 8)                              # lead lip for the washings
    for x in (-.42, -.22, -.02): tube(b, [(x, D_ + .0, H + .095), (x, D_ + .035, H + .095), (x, D_ + .05, H + .075), (x, D_ + .045, H + .045), (x, D_ + .030, H + .035)], .0045, IRON, 6, 9)
    lathe(b, [(0, .012), (.118, .012), (.122, 0), (.132, .006), (.158, .24), (.166, .250), (.166, .262), (.150, .262), (.126, .03), (0, .028)], (W + .16, -.03, 0), n=26, mat=LEAD, seed=10, grime=.5); [ring(b, (W + .16, -.03, z), r_, .005, (0, 0, 1), IRON, 11, 28) for z, r_ in ((.055, .139), (.20, .155))]; t = np.linspace(.15, math.pi - .15, 15); tube(b, np.stack([W + .16 + .162 * np.cos(t), -.03 - .09 * np.sin(t), .245 - .10 * np.sin(t) + .02], 1), .0055, IRON, 7, 12)
    lathe(b, [(0, 0), (.10, 0), (.115, .008), (.150, .055), (.158, .058), (.158, .066), (.145, .064), (.108, .016), (0, .012)], (-.36, -.02, H), n=26, mat=BRASS, seed=13, grime=.6); ts(b, (.02, -.16, H + .010), (.16, -.10, H + .010), .024, .018, TIMBER, 14, checks=0, r=.005); plate(b, [(.155, -.114, H + .012), (.30, -.040, H + .012), (.325, -.045, H + .012), (.165, -.092, H + .012)][::-1], (0, 0, 1), .003, IRON, 15, .2)
    wraps(b, (-.47, -.02, .505), .045, .006, 4, 16, (1, .2, 0)); ctx.hbox(-W, W, -D_, D_, 0, H); ctx.hulls.append(disc_hull(.16, 0, .26, 8, (W + .16, -.03)))
    return hdone(ctx, wet=False, pivot="centre, z = 0 on the quay; working side on -Y", view=dict(az=-60, eye=1.4, ground_z=0), close=dict(at=(0, 0, .95), az=-62, pitch=24, dist=1.1), notes="Folding gutting board for one person: crossed legs, raised back with three hooks, lead lip over a zinc pail, bowl and knife. Fish are in the food and wildlife packs.")
def fish_hall(seed):
    ctx = Ctx(seed); b = ctx.b; L2, H, T = 3.0, .92, math.tan(math.radians(24)); XS = (-2.3, 0, 2.3); zc = 2.72; hy = 1.72
    for x in XS: hew(b, (.40, .40, .22), (x, 0, .07), I3, LIME, key_seed(seed, "ft", x), r=.02, amp=.005, moss=.15); cast_column(b, (x, 0, .18), zc - .18, key_seed(seed, "c", x), .070, .95); ctx.hbox(x - .12, x + .12, -.12, .12, 0, zc)
    ts(b, (-L2 - .2, 0, zc + .09), (L2 + .2, 0, zc + .09), .12, .18, GIRON, 3, checks=0, r=.005, step=1.)
    for x in XS:
        for s in (-1, 1):
            if abs(x + s * 1.) < L2: spandrel(b, V(x + s * .11, 0, zc), (s, 0, 0), .62, key_seed(seed, "sx", x, s), .05)
            p0, p1 = V(x, s * .05, zc + .60), V(x, s * hy, zc + .60 - (hy - .05) * T); ibar(b, np.linspace(p0, p1, 6), (1, 0, 0), .10, .07, key_seed(seed, "rf", x, s), tw=.009, tf=.011); spandrel(b, V(x, s * .10, zc + .60 - .10 * T - .17), (0, s, 0), 1.05, key_seed(seed, "sy", x, s), .05, drop=.95); ts(b, (x, s * .02, zc + .16), (x, s * .02, zc + .60), .035, .10, GIRON, 5, up=(0, 1, 0), checks=0, r=.003)
    pit = math.atan(T)
    for s in (-1, 1):
        for q in np.linspace(.12, hy - .03, 6): ts(b, (-L2 - .25, s * q, zc + .67 - q * T), (L2 + .25, s * q, zc + .67 - q * T), .05, .045, TIMBER, key_seed(seed, "ps", s, round(q, 2)), up=(0, s * math.sin(pit), math.cos(pit)), checks=0, step=1.5)
        u = V(-s, 0, 0); u = V(1, 0, 0) if s < 0 else V(-1, 0, 0); v = V(0, -s * math.cos(pit), math.sin(pit)); w = np.cross(u, v); O = V(-u[0] * (L2 + .30), s * (hy + .16), zc + .695 - (hy + .16) * T); Lr = (hy + .16) / math.cos(pit); strip_boards(b, (O, np.stack([u, v, w], 1)), rect(0, 2 * L2 + .6, 0, Lr), key_seed(seed, "bd", s), .18, .24, 0, .020, BLEACH, cheap=True); roofing(b, (O + w * .020, np.stack([u, v, w], 1)), rect(0, 2 * L2 + .6, -.04, Lr), "slate", key_seed(seed, "sl", s), .2, .03)
        G = np.array([[(x, s * (hy + .245 + .06 * math.cos(t)), zc + .655 - (hy + .16) * T + .055 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 9)] for x in np.linspace(-L2 - .34, L2 + .34, 5)]); slab_grid(b, G if s > 0 else G[:, ::-1], .004, COPPER_DARK, 6)
        ctx.hulls.append([(x, s * y, z) for x in (-L2 - .3, L2 + .3) for y, z in ((0, zc + .66), (0, zc + .78), (hy + .16, zc + .66 - (hy + .16) * T), (hy + .16, zc + .78 - (hy + .16) * T))])
    roll_cap(b, (-L2 - .32, 0, zc + .735), (L2 + .32, 0, zc + .735), T, LEAD, 7)
    g = np.random.default_rng(seed)
    for s in (-1, 1):                                                     # sloping stone slabs on piers, gutter in the middle
        for x in (-2.72, -1.36, 0, 1.36, 2.72):
            z = 0.
            for k, h in enumerate((.27, .25, .26)): hew(b, (.24, .56, h - .006), (x, s * .56, z + h / 2 - .01), I3, LIME, key_seed(seed, "pr", s, x, k), r=.016, amp=.004, chips=.016, moss=.1 if k == 0 else 0, grime=.6); z += h
        x = -L2
        for i, l in enumerate(split_len(2 * L2, 1.05, 1.45, g)): hew(b, (l - .008, .84, .095), (x + l / 2, s * .605, H - .085), rot("x", s * .055), LIME, key_seed(seed, "sl", s, i), r=.016, amp=.002, chips=.010, grime=.35, wet=.45); x += l
        tb(b, FL, -L2, L2, s * 1.035 - .02, s * 1.035 + .02, H - .15, H - .02, BLEACH, key_seed(seed, "ed", s), checks=0, r=.006, step=.6); ctx.hbox(-L2, L2, min(s * .16, s * 1.055), max(s * .16, s * 1.055), H - .16, H)
        for x in (-2.72, -1.36, 0, 1.36, 2.72): ctx.hbox(x - .12, x + .12, min(s * .28, s * .84), max(s * .28, s * .84), 0, H - .16)
        for x0, x1 in ((-2.61, -1.47), (.11, 1.25)):
            for y in (.42, .70): ts(b, (x0, s * y, .30), (x1, s * y, .30), .05, .05, TIMBER, 8, checks=0)          # low rack from pier to pier
    G = np.array([[(x, .15 * math.cos(t), H - .10 - .075 * math.sin(t) - .010 * (x + L2)) for t in np.linspace(0, math.pi, 9)] for x in np.linspace(-L2, L2 + .10, 7)]); slab_grid(b, G, .005, LEAD, 10, wet=.6); tube(b, [(L2 + .02, 0, H - .22), (L2 + .02, 0, .30), (L2 + .06, 0, .12), (L2 + .16, 0, .04)], .040, COPPER_DARK, 14, 11)
    for x0, x1 in ((-2.16, -.14), (.14, 2.16)):                            # water main along the columns with brass taps
        rod(b, (x0 - .05, 0, 1.30), (x1 + .05, 0, 1.30), .021, COPPER_DARK, 12, 14)
    for x in (-1.6, -.7, .7, 1.6):
        s = 1 if x in (-1.6, .7) else -1; c = V(x, 0, 1.30); lathe(b, [(.0, -.035), (.030, -.035), (.030, .035), (0, .035)], c, (1, 0, 0), 14, BRASS, 13); tube(b, [c, c + V(0, s * .10, 0), c + V(0, s * .155, -.012), c + V(0, s * .17, -.05), c + V(0, s * .17, -.09)], [.014, .014, .014, .013, .015], BRASS, 12, 14); lathe(b, [(0, 0), (.016, 0), (.012, .02), (.012, .045), (0, .046)], c + V(0, s * .09, .010), n=12, mat=BRASS, seed=15); rod(b, c + V(-.035, s * .09, .055), c + V(.035, s * .09, .055), .006, BRASS, 16, 8)
    tube(b, [(-2.38, .02, .02), (-2.38, .02, 1.22), (-2.36, .01, 1.30), (-2.18, 0, 1.30)], .021, COPPER_DARK, 14, 17)
    for s in (-1, 1): rod(b, (-L2 + .1, s * .42, 2.10), (L2 - .1, s * .42, 2.10), .014, IRON, 18, 10); [ts(b, (x, s * .06, 2.10), (x, s * .43, 2.10), .012, .035, GIRON, 19, checks=0, r=.002) for x in XS]; [tube(b, [(x, s * .42, 2.115), (x, s * .435, 2.085), (x, s * .42, 2.03), (x, s * .42, 1.98), (x, s * .445, 1.955), (x, s * .470, 1.975)], .006, IRON, 6, 20) for x in np.arange(-2.6, 2.7, .52) if min(abs(x - q) for q in XS) > .1]
    return hdone(ctx, wet=False, spots=[(L2 + .02, 0, .5, .4, .1)], pivot="centre, z = 0 on the quay; working sides on -Y and +Y", connections=[("drain", (round(L2 + .16, 2), 0, .04), (1, 0, 0))], view=dict(az=-58, eye=1.6, ground_z=0), close=dict(at=(.6, -.5, 1.2), az=-60, pitch=12, dist=2.2), notes="Covered fish-cleaning row for eight people: two rows of sloping stone slabs drain into a lead gutter, a copper main with four brass taps, hook rails, slate roof on three cast columns. Add water, fish and light in the level.")
