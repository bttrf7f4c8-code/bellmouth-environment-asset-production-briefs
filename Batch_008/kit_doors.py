"""ORRA-0041 to 0047: doors, hatch and door frames.
Openings follow the building generator: outer wall face y = 0, wall 0.30 m thick, floor z = 0. A stone or timber surround of the wall may reach 12 mm into the opening, so every
frame here is 40 mm smaller than the opening in width and 20 mm in height (20 mm play at each jamb and at the head); a mortar packing behind the surround closes that play. Frames sit 0.10 m behind the face.
All hinged leaves open OUTWARDS, towards the street: pins and straps sit on the street side, the stops behind the leaf."""
from kit_galleries import *

PLAY, SET = .020, .10                                      # play at each jamb, depth of the frame front behind the wall face
def painted(col_): return {"blue": P_BLUE, "red": P_RED, "sage": P_SAGE, "cream": P_CREAM}[col_]

def frame_parts(b, w, h, seed, fw=.070, dep=.105, mat=TIMBER, rise=0., sill=True, stop=True, fr=None, wfix=()):
    """Timber door frame for a clear opening w x h (outer size): two jambs, head (flat or segmental) and a worn threshold. Returns inner half width and head height."""
    f = fr or (FR[0] - FR[1][:, 2] * SET, FR[1]); a = w / 2 - PLAY; H = h - PLAY; zs = H - rise
    for s in (-1, 1): u = sorted((s * a, s * (a - fw))); tb(b, f, *u, 0, zs + (0 if rise else 0), -dep, 0, mat, key_seed(seed, "j", s), "v", checks=1, step=.35, r=.008, fix=wfix, grime=.5); us = sorted((s * (a - fw + .008), s * (a - fw - .014))); (bx(b, f, *us, .02, zs - (fw if not rise else 0), -dep + .004, -dep + .040, mat, key_seed(seed, "st", s), "v", r=.002, grime=.55) if stop else None)
    if not rise: tb(b, f, -a + fw - .0, a - fw + .0, H - fw, H, -dep + .001, -.001, mat, key_seed(seed, "h"), checks=1, step=.35, r=.008, grime=.45); (bx(b, f, -a + fw, a - fw, H - fw - .014, H - fw + .008, -dep + .0045, -dep + .0395, mat, key_seed(seed, "sh"), r=.002, grime=.55) if stop else None)
    else: arch_ring(b, f, -a, a, zs, rise, fw, -dep, 0., mat, key_seed(seed, "ar"), 22, slim=.012); (arch_ring(b, f, -a + fw, a - fw, zs, rise_in(a, fw, rise), .014, -dep + .004, -dep + .040, mat, key_seed(seed, "as"), 22) if stop else None)
    if sill: t = Buf(); tb(t, f, -a + .004, a - .004, .0, .022, -dep - .02, .050, TIMBER, key_seed(seed, "si"), checks=1, step=.12, r=.007, wear=.004); tb(b, f, -a + fw - .004, a - fw + .004, .008, .036, -dep + .005, -dep + .037, TIMBER, key_seed(seed, "sr"), checks=0, step=.4, r=.007, wear=.003); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .006 * np.exp(-(V[:, 0] / (.30 * w)) ** 2) * (V[:, 2] > .012)]); b.merge(t)
    if fr is None: packing(b, w, h, .166, SET + dep - .007, key_seed(seed, "pk"), rise + PLAY if rise else 0.)
    return a - fw, H - fw
def packing(b, w, h, y0, y1, seed, rise=0., bottom=None, mat=PLASTER, play=.020):
    """Mortar between frame and wall: closes the mounting play behind the stone surround and reaches 2 mm into the wall, so no light comes through."""
    K = dict(r=0, grime=.7); zs = h - rise if rise else h + .002; e = .002
    for s in (-1, 1): bx(b, FR, *sorted((s * (w / 2 - play - .004), s * (w / 2 + e))), 0 if bottom is None else -e, zs, -y1, -y0, mat, key_seed(seed, s), "v", **K)
    if rise: arch_ring(b, FR, -w / 2 - e, w / 2 + e, zs, rise + e, .040, -y1, -y0, mat, seed, 22, .7)
    else: bx(b, FR, -w / 2 + play + .004, w / 2 - play - .004, h - play - .004, h + e, -y1, -y0, mat, key_seed(seed, 5), **K)
    if bottom is not None: bx(b, FR, -w / 2 + play + .004, w / 2 - play - .004, -e, bottom + .004, -y1, -y0, mat, key_seed(seed, 6), **K)
def rise_in(a, fw, rise):
    """Rise of the arch that runs parallel to an outer arch (half width a, given rise) at distance fw, counted from the same springing line."""
    R = (a * a + rise * rise) / (2 * rise); return rise - fw if R - fw >= a - fw else rise
def arch_pts(a, zs, rise, m=0., n=15):
    """Outline of a segmental or round arch over half width a, springing at zs, moved inwards by m."""
    R = (a * a + rise * rise) / (2 * rise); cz = zs + rise - R; ai = a - m; t = math.atan2(ai, zs - cz) if zs - cz > 1e-9 else math.pi / 2; Rm = R - m; t = math.asin(min(1., ai / Rm)); an = np.linspace(-t, t, n); return np.stack([Rm * np.sin(an), cz + Rm * np.cos(an)], 1)
def arch_ring(b, f, u0, u1, zs, rise, fw, w0, w1, mat, seed, n=14, grime=.45, slim=0.):
    """Curved head: outer arch over u0..u1, thickness fw, built from two jointed halves. slim = taken off the outer edge, because the straight voussoirs of a surround cut the corner."""
    a = (u1 - u0) / 2; c = (u0 + u1) / 2; A, I = arch_pts(a, zs, rise, slim, n + 1), arch_pts(a, zs, rise, fw, n + 1); O, R = f; T = TILE_M[mat]
    for h, (i0, i1) in enumerate(((0, n // 2), (n // 2, n))):
        r = np.random.default_rng(key_seed(seed, h)); k = np.arange(i0, i1 + 1); m = len(k); L_ = [np.c_[c + I[k, 0], I[k, 1], np.full(m, w1)], np.c_[c + A[k, 0], A[k, 1], np.full(m, w1)], np.c_[c + A[k, 0], A[k, 1], np.full(m, w0)], np.c_[c + I[k, 0], I[k, 1], np.full(m, w0)]]; V = np.vstack(L_); i = np.arange(m - 1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A[k], axis=0), axis=1))]; F, U = [], []; o = r.random(2); wd = [fw, w1 - w0, fw, w1 - w0]; acc = np.r_[0, np.cumsum(wd)]
        for q in range(4): p = (q + 1) % 4; F.append(np.stack([q * m + i, p * m + i, p * m + i + 1, q * m + i + 1], 1)[:, ::-1]); U.append(np.stack([np.c_[s[i + 1], 0 * i + acc[q]], np.c_[s[i + 1], 0 * i + acc[q + 1]], np.c_[s[i], 0 * i + acc[q + 1]], np.c_[s[i], 0 * i + acc[q]]], 1))
        F, U = np.vstack(F), np.concatenate(U) / T + o; e = [[0, m, 2 * m, 3 * m], [4 * m - 1, 3 * m - 1, 2 * m - 1, m - 1]]; ue = np.array([[(0, 0), (fw, 0), (fw, w1 - w0), (0, w1 - w0)]] * 2, float) / T + o; b.add(V @ R.T + O, np.vstack([F, e]), np.concatenate([U, ue]), [0, 0, grime, r.random()], mat)

def cut_planks(b, f, a0, a1, z0, top, w0, w1, seed, lo=.12, hi=.19, mat=TIMBER, groove=.0016, fix=(), grime=.5, checks=.35, stain=None):
    """Vertical planks with worn edges, each cut to the outline top(u)."""
    r = np.random.default_rng(seed); xs = a0 + np.r_[0, np.cumsum(split_len(a1 - a0, lo, hi, r))]
    for k, (x0, x1) in enumerate(zip(xs[:-1], xs[1:])):
        t0, t1 = top(x0 + groove / 2), top(x1 - groove / 2); zt = min(t0, t1); t = Buf(); tb(t, f, x0 + groove / 2, x1 - groove / 2, z0 + r.uniform(0, .004), zt, w0, w1 + r.uniform(-.0015, .0015), mat, key_seed(seed, k), "v", checks=int(r.random() < checks), step=.32, r=.0045, wear=.0014, fix=fix, grime=grime, wet=0.)
        if abs(t1 - t0) > .004 or max(top((x0 + x1) / 2) - zt, 0) > .004:                                           # follow the curve at the upper end
            O, R = f; zc = top((x0 + x1) / 2); xm = (x0 + x1) / 2; hw = (x1 - x0) / 2
            def fn(V):
                q = (V - O) @ R; u, v = q[:, 0], q[:, 1]; g = np.clip((v - (zt - .12)) / .12, 0, 1); q[:, 1] = v + g * (np.array([top(x) for x in np.clip(u, x0 + groove / 2, x1 - groove / 2)]) - zt); return q @ R.T + O
            t.deform(fn)
        b.merge(t)
    return xs
def footed(b, zmax=.45, k=.55):
    """Splash zone: darker, damp and a little green towards the ground."""
    def fn(V, C): h = np.clip(1 - V[:, 2] / zmax, 0, 1) ** 1.5; C = C.copy(); C[:, 2] = np.clip(C[:, 2] + k * h, 0, 1); C[:, 0] = np.clip(C[:, 0] + .25 * h, 0, 1); C[:, 1] = np.clip(C[:, 1] + .22 * h * (noise3(V * 9, 5) > .1), 0, 1); return C
    return b.paint(fn)
def ring_pull(b, f, u, v, w, seed, R_=.045):
    O, R = f; P = lambda *q: R @ np.array(q, float) + O; lathe(b, [(.036, 0), (.036, .004), (.028, .010), (.012, .014), (.012, .022), (0, .026)], P(u, v, w), R[:, 2], 12, IRON, seed, grime=.7); ring(b, P(u, v - R_ + .004, w + .020), R_, .0065, R @ np.array([0, .28, .96]), IRON, seed + 1, 18, 6)
def lock_plate(b, f, u, v, w, seed): O, R = f; flat(b, f, [(u - .022, v - .060), (u + .022, v - .060), (u + .026, v - .02), (u + .026, v + .045), (u, v + .070), (u - .026, v + .045), (u - .026, v - .02)], w + .004, .005, IRON, seed); flat(b, f, [(u - .004, v - .028), (u + .004, v - .028), (u + .0035, v + .002), (u - .0035, v + .002)], w + .0045, .001, GRIT, seed, grime=1.); prism(b, circ((u, v + .004), .0065, 8), (O + R[:, 2] * (w + .0046), R), .001, GRIT, 3, grime=1.); [nail(b, O + R @ np.array([u + x, v + y, w + .004]), R[:, 2], .0045, 3) for x, y in ((-.014, -.050), (.014, -.050), (0, .056))]
def thumb_latch(b, f, u, v, w, seed): O, R = f; P = lambda *q: R @ np.array(q, float) + O; flat(b, f, [(u - .018, v - .10), (u + .018, v - .10), (u + .024, v + .05), (u, v + .085), (u - .024, v + .05)], w + .004, .005, IRON, seed); sweep(b, [P(u, v - .085, w + .004), P(u, v - .07, w + .030), P(u, v - .02, w + .045), P(u, v + .015, w + .032), P(u, v + .026, w + .004)], .016, np.array([.007, .008, .010, .008, .007]), R[:, 0], IRON, seed + 1, .7, bevel=.25); sweep(b, [P(u, v + .042, w + .002), P(u, v + .044, w + .030), P(u, v + .036, w + .048)], .024, .005, R[:, 0], IRON, seed + 2, .7)
def leaf_frame(sg): return FR if sg > 0 else (np.zeros(3), np.stack([(1., 0, 0), (0, 0, 1.), (0, -1., 0)], 1))

# ---------------------------------------------------------------- 0041 single plank door
DW, DH = 1.12, 2.24; DFW = .070; DLW = DW - 2 * PLAY - 2 * DFW - .008; DHX = -(DW / 2 - PLAY - DFW) + .004        # leaf width, hinge line x
def plank_frame(seed):
    ctx = Ctx(seed); b = ctx.b; frame_parts(b, DW, DH, seed, wfix=(.38, 1.86)); f = (FR[0] - FR[1][:, 2] * SET, FR[1]); a = DW / 2 - PLAY - DFW
    for z in (.38, 1.86): pintle(b, f, DHX, z, -.012, 3); bx(b, f, -a - .050, -a - .001, z - .03, z - .018, -.018, .004, IRON, 4, r=.002, grime=.8)
    bx(b, f, a - .001, a + .003, .97, 1.10, -.070, -.030, IRON, 5, "v", r=.001, grime=.8); footed(b); w = DW / 2 - PLAY; ctx.hbox(-w, -a, SET, SET + .105, 0, DH - PLAY); ctx.hbox(a, w, SET, SET + .105, 0, DH - PLAY); ctx.hbox(-w, w, SET, SET + .105, DH - PLAY - DFW, DH - PLAY)
    return done(ctx, module=None, pivot="middle of the opening on the outer wall face, floor level", connections=[("hinge", (DHX, SET + .012, .006), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60), close=dict(at=(0, .1, 1.05), az=-62, pitch=8, dist=2.0), notes="Frame for an opening of 1.12 x 2.24 m. The leaf hangs on the `hinge` point.")
def plank_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; W, H = DLW, DH - PLAY - DFW - .012; f = (np.array([0, -.012, 0.]), FR[1]); cut_planks(b, f, .002, W, .020, lambda u: H, -.034, .0, key_seed(seed, "p"), .15, .22, fix=(.38 - .0, 1.86), grime=.45, checks=.7); g = (f[0] - f[1][:, 2] * .034, f[1])
    for k, z in enumerate((.30, 1.05, 1.80)): tb(b, g, .035, W - .035, z - .065, z + .065, -.028, -.001, TIMBER, key_seed(seed, "l", k), checks=1, step=.3)
    for z0, z1 in ((.37, .98), (1.12, 1.73)): L_ = np.hypot(W - .16, z1 - z0); p0, p1 = f[1] @ np.array([.07, z0 + .03, -.048]) + f[0], f[1] @ np.array([W - .09, z1 - .03, -.048]) + f[0]; ts(b, p0, p1, .026, .095, TIMBER, key_seed(seed, "br", z0), checks=1, step=.5)
    [strap_hinge(b, f, .0, z, .62, .0, key_seed(seed, "h", z) % 999, nails=5) for z in (.374, 1.854)]; thumb_latch(b, f, W - .075, 1.06, .0, 7); [nail(b, f[0] + f[1] @ np.array([u, z + d, .0]), f[1][:, 2], .0055, 3) for z in (.30, 1.05, 1.80) for u, d in ((.10, .03), (.27, -.03), (.46, .03), (.62, -.03), (.77, .03))]
    footed(b, .5, .5); ctx.hbox(0, W, .010, .076, .020, H); return done(ctx, module=None, pivot="hinge axis at floor level; the leaf runs along +X when closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60), close=dict(at=(.45, -.02, 1.05), az=-65, pitch=6, dist=1.7), notes="Ledged and braced plank leaf on outside straps. Opens outwards, towards the street, by up to 110 degrees about Z.")

# ---------------------------------------------------------------- 0042 double warehouse doors
WW, WH = 2.00, 2.50; WFW = .085; WLW = (WW - 2 * PLAY - 2 * WFW) / 2 - .006; WHX = WW / 2 - PLAY - WFW - .004
def ware_frame(seed):
    ctx = Ctx(seed); b = ctx.b; f = (FR[0] - FR[1][:, 2] * SET, FR[1]); frame_parts(b, WW, WH, seed, WFW, .13, wfix=(.42, 1.30, 2.12)); a = WW / 2 - PLAY - WFW
    for s in (-1, 1):
        for z in (.42, 1.30, 2.12): pintle(b, f, s * WHX, z, -.010, 3, r=.010); u = sorted((s * (a - .002), s * (a + .070))); bx(b, f, *u, z - .036, z - .020, -.022, .005, IRON, 4, r=.002, grime=.8); bolt(b, f[0] + f[1] @ np.array([s * (a + .045), z + .02, .0]), f[1][:, 2], .012, 5)
    hew(b, (WW - .05, .34, .10), (0, .16, -.052), I3, LIME, key_seed(seed, "sill"), r=.014, chips=.014, amp=.004, wet=.1, moss=.1); footed(b); w = WW / 2 - PLAY; ctx.hbox(-w, -a, SET, SET + .13, 0, WH - PLAY); ctx.hbox(a, w, SET, SET + .13, 0, WH - PLAY); ctx.hbox(-w, w, SET, SET + .13, WH - PLAY - WFW, WH - PLAY)
    return done(ctx, module=None, pivot="middle of the opening on the outer wall face, floor level", connections=[("hinge_left", (-WHX, SET + .010, .008), (0, 0, 1)), ("hinge_right", (WHX, SET + .010, .008), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60), close=dict(at=(0, .1, 1.3), az=-64, pitch=6, dist=2.6), notes="Frame for an opening of 2.0 x 2.5 m with a stone sill flush with the floor.")
def _ware_leaf(seed, sg):
    ctx = Ctx(seed); b = ctx.b; W, H = WLW, WH - PLAY - WFW - .016; f = (np.array([0, -.010, 0.]), FR[1]); u = lambda a, c: sorted((sg * a, sg * c)); r = np.random.default_rng(seed); t = .030
    a0, a1 = u(.003, W); O, R = f                                # two layers: vertical backing planks, stout frame with diagonal boards outside
    cut_planks(b, f, a0, a1, .020, lambda q: H, -.062, -.032, key_seed(seed, "b"), .16, .22, checks=.2)
    for k, (c0, c1) in enumerate(((.003, .115), (W - .115, W))): tb(b, f, *u(c0, c1), .018, H, -.030, .004, TIMBER, key_seed(seed, "s", k), "v", checks=1, step=.32, fix=(.42, 1.30, 2.12) if k == 0 else (1.2,), wear=.006, r=.009)
    zr = [(.018, .16), (1.12, 1.26), (H - .13, H)]
    for k, (z0, z1) in enumerate(zr): tb(b, f, *u(.115, W - .115), z0, z1, -.030, .003, TIMBER, key_seed(seed, "r", k), checks=1, step=.35, wear=.006, r=.009, fix=(sg * .3,))
    for q, (z0, z1) in enumerate(((.16, 1.12), (1.26, H - .13))):
        bw = .150; s2 = math.sqrt(2); x0, x1 = .115, W - .115; n = int(((x1 - x0) + (z1 - z0)) / (bw * s2)) + 1; box_ = np.array([(x0, z0), (x1, z0), (x1, z1), (x0, z1)])
        for k in range(n):
            c0 = x0 + z0 + bw * s2 * k + .003; c1 = c0 + bw * s2 - .006; p = clip_poly(clip_poly(box_, np.array([1, 1]) / s2, c1 / s2), np.array([-1, -1]) / s2, -c0 / s2)
            if p is None or poly_area(p) < 2e-3: continue
            p = p * (sg, 1); p = p if poly_area(p) > 0 else p[::-1]; prism(b, p, (O + R[:, 2] * (-.010 + r.uniform(-.002, .002)), R), .021, TIMBER, key_seed(seed, "d", q, k), math.radians(45 * sg), grime=r.uniform(.3, .65))
    for z in (.412, 1.292, 2.112): strap_hinge(b, f, 0, z, .74, .004, key_seed(seed, "h", z) % 999, .015, .060, sg, 5)
    if sg > 0: ring_pull(b, f, W - .058, 1.02, .004, 5, .055); lock_plate(b, f, W - .058, 1.30, .004, 6); tb(b, f, *u(W - .012, W + .034), .020, H - .002, .005, .022, TIMBER, key_seed(seed, "cov"), "v", checks=0, step=.5)      # cover strip over the joint
    else: ring_pull(b, f, -(W - .070), 1.02, .004, 5, .055)
    for x in (.2, W - .2): bx(b, f, *u(x - .05, x + .05), .021, .10, -.004, .010, IRON, 7, r=.002, grime=.9)
    footed(b, .6, .5); ctx.hbox(*u(.0, W), .006, .072, .018, H); return done(ctx, module=None, pivot="hinge axis at floor level", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-60), close=dict(at=(sg * .55, -.02, 1.25), az=-65, pitch=6, dist=2.0), notes=("Left leaf seen from the street, runs along +X, carries the cover strip, lock and ring; opens first. " if sg > 0 else "Right leaf, runs along -X. ") + "Opens outwards by up to 105 degrees.")
ware_left = lambda seed: _ware_leaf(seed, 1)
ware_right = lambda seed: _ware_leaf(seed, -1)

# ---------------------------------------------------------------- 0043 arched painted town door
AW, AH, AR = 1.20, 2.40, .60; AFW = .075; AIN = AW / 2 - PLAY - AFW; ALW = 2 * AIN - .008; AHX = -AIN + .004; ASZ = AH - AR - 0.
def town_frame(seed):
    ctx = Ctx(seed); b = ctx.b; f = (FR[0] - FR[1][:, 2] * SET, FR[1]); a = AW / 2 - PLAY; frame_parts(b, AW, AH, seed, AFW, .115, P_BLUE, rise=AR - PLAY, wfix=(.36, 1.20)); zt = 1.86; hz = lambda u, m: float(np.interp(abs(u), *arch_pts(a, ASZ, AR - PLAY, m, 41)[20:].T))
    tb(b, f, -AIN - .002, AIN + .002, zt - .055, zt + .020, -.110, .006, P_BLUE, key_seed(seed, "tr"), checks=0, r=.012, step=.4); bx(b, f, -AIN, AIN, zt - .078, zt - .054, -.110, -.066, P_BLUE, key_seed(seed, "ts"), r=.002, grime=.6); poly = [(-AIN - .01, zt + .01), (AIN + .01, zt + .01)] + [tuple(p) for p in arch_pts(a, ASZ, AR - PLAY, AFW - .012, 17)[::-1] if p[1] > zt + .012]; gl(b, f, poly, -.050, 4)
    for k, an in enumerate(np.radians((36, 72, 108, 144))):      # fan of glazing bars above the transom
        c0 = np.array([.13 * math.cos(an), zt + .02 + .10 * math.sin(an)]); d = np.array([math.cos(an), math.sin(an)]); L_ = next(q for q in np.linspace(.05, .7, 140) if (c0 + d * q)[1] > hz((c0 + d * q)[0], AFW) - .004 or abs((c0 + d * q)[0]) > AIN - .002); P = lambda uv, w: f[0] + f[1] @ np.array([uv[0], uv[1], w]); ts(b, P(c0, -.050), P(c0 + d * L_, -.050), .020, .034, P_BLUE, key_seed(seed, "fb", k), up=-f[1][:, 2], checks=0, r=.005)
    t = np.linspace(0, math.pi, 9); sweep(b, [f[0] + f[1] @ np.array([.13 * math.cos(q), zt + .018 + .10 * math.sin(q), -.050]) for q in t], .034, .020, f[1][:, 2], P_BLUE, key_seed(seed, "hub"), .5)
    for z in (.36, 1.20, 1.62): pintle(b, f, AHX, z, -.014, 3)
    footed(b); w = a; ctx.hbox(-w, -AIN, SET, SET + .115, 0, ASZ); ctx.hbox(AIN, w, SET, SET + .115, 0, ASZ); ctx.hbox(-AIN, AIN, SET, SET + .115, zt - .06, zt + .02); ctx.hulls.append([(u, y, z) for y in (SET, SET + .115) for u, z in [tuple(p) for p in arch_pts(a, ASZ, AR - PLAY, 0, 11)] + [(-a, ASZ), (a, ASZ), (-AIN, zt), (AIN, zt)]])
    return done(ctx, module=None, pivot="middle of the opening on the outer wall face, floor level", connections=[("hinge", (AHX, SET + .014, .006), (0, 0, 1)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-62), close=dict(at=(0, .1, 1.95), az=-64, pitch=2, dist=1.6), notes="Frame for a round-arched opening 1.20 x 2.40 m (springing at 1.80 m) with a transom at 1.86 m and a glazed fan above it.")
def panel(b, f, u0, u1, v0, v1, w, mat, seed, bev=.05, rise=.010, depth=.018):
    """Raised and fielded panel lying behind its frame."""
    O, R = f; q = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]; i = [(u0 + bev, v0 + bev), (u1 - bev, v0 + bev), (u1 - bev, v1 - bev), (u0 + bev, v1 - bev)]; m = [(u0 + bev - .006, v0 + bev - .006), (u1 - bev + .006, v0 + bev - .006), (u1 - bev + .006, v1 - bev + .006), (u0 + bev - .006, v1 - bev + .006)]; V = np.array([(*p, w) for p in q] + [(*p, w + rise * .55) for p in m] + [(*p, w + rise) for p in i] + [(*p, w - depth) for p in q]); F = np.array([[k + s, (k + 1) % 4 + s, (k + 1) % 4 + s + 4, k + s + 4] for s in (0, 4) for k in range(4)] + [[8, 9, 10, 11], [15, 14, 13, 12]]); uv = V[:, [1, 0]] / TILE_M[mat] + np.random.default_rng(seed).random(2); b.add(V @ R.T + O, F, uv[F], [0, 0, .5, np.random.default_rng(seed).random()], mat)
def mould(b, f, u0, u1, v0, v1, w, mat, seed, t=.014):
    """Small bead around a panel."""
    O, R = f; P = lambda *q: R @ np.array(q, float) + O
    for k, (a, c) in enumerate((((u0, v0), (u1, v0)), ((u1, v0), (u1, v1)), ((u1, v1), (u0, v1)), ((u0, v1), (u0, v0)))): a, c = np.array(a), np.array(c); d = (c - a) / np.linalg.norm(c - a); n = np.array([-d[1], d[0]]) * t / 2; ts(b, P(*(a + n), w), P(*(c + n), w), t, t, mat, key_seed(seed, k), up=R[:, 2], checks=0, r=.005, step=2., wear=.001, grime=.6)
def town_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; W, H = ALW, 1.86 - .055 - .014; f = (np.array([0, -.014, 0.]), FR[1]); mat = P_BLUE; st, t = .105, .042; rails = [(.021, .20), (.62, .72), (1.02, 1.17), (H - .115, H)]
    for k, (a, c) in enumerate(((.002, st), (W - st, W))): tb(b, f, a, c, .020, H, -t, 0, mat, key_seed(seed, "s", k), "v", checks=0, step=.35, r=.006, wear=.004, fix=(.36, 1.20, 1.62) if k == 0 else ())
    for k, (z0, z1) in enumerate(rails): tb(b, f, st - .008, W - st + .008, z0, z1, -t + .0008, -.0008, mat, key_seed(seed, "r", k), checks=0, step=.4, r=.006)
    um = W / 2; [tb(b, f, um - .045, um + .045, z0 - .010, z1 + .010, -t + .0015, -.0015, mat, key_seed(seed, "m", z0), "v", checks=0, r=.006) for z0, z1 in ((.20, .62), (.72, 1.02), (1.17, H - .115))]
    for q, (z0, z1) in enumerate(((.20, .62), (.72, 1.02), (1.17, H - .115))):
        for k, (a, c) in enumerate(((st, um - .045), (um + .045, W - st))): panel(b, f, a - .012, c + .012, z0 - .012, z1 + .012, -.020, mat, key_seed(seed, "p", q, k), bev=.063 if q != 1 else .058); mould(b, f, a, c, z0, z1, -.010, mat, key_seed(seed, "mo", q, k))
    tb(b, f, .046, W - .012, .024, .069, -.002, .030, mat, key_seed(seed, "wb"), checks=0, r=.012, wear=.006)                       # weather board
    lathe(b, [(.040, 0), (.040, .005), (.030, .010), (.014, .016), (.013, .034), (.030, .044), (.034, .056), (.028, .070), (.012, .078), (0, .079)], f[0] + f[1] @ np.array([um, 1.095, 0.]), f[1][:, 2], 14, IRON, 3, grime=.6); lock_plate(b, f, W - .052, 1.10, .0, 5); lathe(b, [(.014, 0), (.012, .020), (.024, .030), (.027, .040), (.020, .052), (0, .056)], f[0] + f[1] @ np.array([W - .052, .97, .0]), f[1][:, 2], 12, IRON, 6, grime=.6)
    for z in (.356, 1.196, 1.616): rod(b, f[0] + f[1] @ np.array([0, z - .045, .001]), f[0] + f[1] @ np.array([0, z + .045, .001]), .010, IRON, 8, 8, grime=.8); bx(b, f, .0, .035, z - .042, z + .042, -.001, .003, IRON, 9, "v", r=.001, grime=.8)
    footed(b, .4, .5); ctx.hbox(0, W, .014, .056, .020, H); return done(ctx, module=None, pivot="hinge axis at floor level; the leaf runs along +X when closed", connections=[("hinge", (0, 0, 0), (0, 0, 1))], view=dict(az=-62), close=dict(at=(.47, -.02, 1.0), az=-66, pitch=6, dist=1.5), notes="Six-panel leaf in worn blue paint. Opens outwards by up to 105 degrees.")

# ---------------------------------------------------------------- 0044 cellar hatch
CW, CD, CZ0, CZ1 = 1.44, 1.50, .22, .62                    # outer width, depth from the wall, kerb height at the street and at the wall (above the street)
def hatch_plane(): t = math.atan2(CZ1 - CZ0, CD); return t
def hatch_hinge(s):
    """Point on the hinge line (centre of the strap knuckles) at the upper end; s = -1 left, 1 right."""
    t = hatch_plane(); y = -.10; return (s * (CW / 2 - .20 + .038), y - .046 * math.sin(t), ZS + CZ0 + (y + CD) / CD * (CZ1 - CZ0) + .004 + .046 * math.cos(t))
def hatch_kerb(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); th = hatch_plane(); zt = lambda y: ZS + CZ0 + (y + CD) / CD * (CZ1 - CZ0); T_ = .20
    for s in (-1, 1):                                       # side walls: two courses, the top stones cut to the slope
        for j, (y0, y1) in enumerate(((-CD + .20, -.92), (-.92, -.46), (-.46, 0))):
            zb = ZS - .10; zu = min(zt(y0), zt(y1)) - .015; ym = (y0 + y1) / 2
            t = Buf(); H_ = zt(ym) - zb; hew(t, (T_, y1 - y0 - .008, H_), (0, 0, 0), I3, LIME, key_seed(seed, "k", s, j), r=.016, chips=.014, amp=.005, moss=.28, grime=.55, wet=.15); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] + (V[:, 2] / H_ + .5) * V[:, 1] * math.tan(th)]); b.merge(t.xform(I3, (s * (CW / 2 - T_ / 2), ym, zb + H_ / 2)))
    w3 = CW / 2; [hew(b, (w3 - .008, .20, CZ0 + .10), (-CW / 2 + w3 * (k + .5), -CD + .10, ZS + (CZ0 - .10) / 2 + .0), rot("x", 0), LIME, key_seed(seed, "fr", k), r=.018, chips=.016, amp=.005, moss=.35, grime=.55, wet=.25) for k in range(2)]
    ix = CW / 2 - T_; iy0 = -CD + .20; zi = lambda y: zt(y) - .012
    for x in (-ix, ix): ts(b, (x - math.copysign(.035, x), iy0, zi(iy0) - .045), (x - math.copysign(.035, x), -.01, zi(-.01) - .045), .070, .085, TIMBER, key_seed(seed, "fs", x), checks=1, step=.4)
    tb(b, FL, -ix + .07, ix - .07, iy0, iy0 + .07, zi(iy0) - .085, zi(iy0) - .002, TIMBER, key_seed(seed, "fb"), checks=1, step=.4); tb(b, FL, -ix + .07, ix - .07, -.075, -.004, zi(-.04) - .09, zi(-.04) + .004, TIMBER, key_seed(seed, "ft"), checks=1, step=.4)
    for k in range(3): z1 = ZS - .02 - .17 * k; y = iy0 + .10 + .30 * k; bx(b, FL, -ix, ix, y, y + .32, z1 - .20, z1, LIME, key_seed(seed, "st", k), hewn=True, r=.014, grime=.8, moss=.2, wet=.3)               # steps into the dark
    bx(b, FL, -ix - .002, ix + .002, iy0 - .002, .0, ZS - .72, ZS - .70, GRIT, 3, r=0, grime=1.); [bx(b, FL, a, c, d, e, ZS - .70, ZS + .10, GRIT, 4, r=0, grime=1.) for a, c, d, e in ((-ix - .03, -ix - .001, iy0, 0), (ix + .001, ix + .03, iy0, 0), (-ix, ix, -.03, -.001), (-ix, ix, iy0 - .03, iy0 - .001))]
    drape(b, frame((0, -.004, 0), (0, -1, 0)), -CW / 2, CW / 2, zt(0) - .01, zt(0) + .13, .006, LEAD, key_seed(seed, "fl"), nu=9, nv=3, amp=.004); g = (np.array([0, 0, zt(0) + .010]), np.stack([(1, 0, 0), (0, math.cos(th), math.sin(th)), (0, -math.sin(th), math.cos(th))], 1).astype(float)); drape(b, g, -CW / 2, CW / 2, -.075, .0, .012, LEAD, key_seed(seed, "f2"), nu=9, nv=3, amp=.004)
    ctx.hulls += [[(x, y, z) for x in q for y in (-CD, 0) for z in (ZS - .1, zt(y) - .01)] for q in ((-CW / 2, -ix), (ix, CW / 2))] + [box_hull(-CW / 2, CW / 2, -CD, iy0, ZS - .1, ZS + CZ0)]
    return done(ctx, module=None, pivot="wall face in the middle of the hatch, z = 0 floor level; street at -0.15 m", connections=[("hinge_left", hatch_hinge(-1), (0, -math.cos(th), -math.sin(th))), ("hinge_right", hatch_hinge(1), (0, -math.cos(th), -math.sin(th))), ("wall", (0, 0, 0), (0, 1, 0))], view=dict(az=-52, eye=1.9, ground_z=ZS), close=dict(at=(0, -.8, .2), az=-60, pitch=34, dist=1.8), notes="Sloping cellar entrance against a wall, 1.44 x 1.50 m. Three steps and a dark pit reach 0.7 m below the street: cut a hole of 1.04 x 1.30 m into the ground or keep the leaves shut.")
def _hatch_leaf(seed, sg):
    """Leaf modelled in its sloped closed position: hinge line along the slope through the origin."""
    ctx = Ctx(seed); b = ctx.b; th = hatch_plane(); ix = CW / 2 - .20; W = ix + .030 - .004; L_ = (CD - .20 + .10 - .10) / math.cos(th) - .02; R = np.stack([(1, 0, 0), (0, math.cos(th), math.sin(th)), (0, -math.sin(th), math.cos(th))], 1).astype(float); f = (np.zeros(3), R); u = lambda a, c: sorted((sg * a, sg * c)); v0, v1 = -L_, .015; r = np.random.default_rng(seed)
    a0, a1 = u(.0, W); xs = np.linspace(a0, a1, 5)
    for k in range(4): tb(b, f, xs[k] + .002, xs[k + 1] - .002, v0, v1, .004, .042 + r.uniform(-.002, .002), TIMBER, key_seed(seed, "p", k), "v", checks=1, step=.22, fix=(-.18, -L_ + .22, -.66), wear=.0028, r=.006, moss=.12, grime=.6)
    for k, z in enumerate((-.18, -L_ + .22)): tb(b, f, *u(.13, W - .05), z - .05, z + .05, -.026, .003, TIMBER, key_seed(seed, "l", k), checks=0)
    for k, z in enumerate((-.18, -.66, -L_ + .22)): bx(b, f, *u(-.012, W - .01), z - .030, z + .030, .043, .050, IRON, key_seed(seed, "i", k), r=.002, grime=.75); [bolt(b, R @ np.array([sg * x, z, .050]), R[:, 2], .010, k + i) for i, x in enumerate((.09, .24, .38, W - .055))]
    for z in (-.18, -L_ + .22): rod(b, R @ np.array([-sg * .008, z - .045, .046]), R @ np.array([-sg * .008, z + .045, .046]), .010, IRON, 5, 8, grime=.8)
    bx(b, f, *u(.0, W), v0 - .0, v0 + .028, .043, .049, IRON, 6, r=.002, grime=.8)
    if sg > 0: bx(b, f, W - .03, W + .040, v0 + .03, v1 - .02, .043, .0515, IRON, 7, "v", r=.002, grime=.75); sweep(b, [R @ np.array(p) for p in ((W - .12, -L_ * .52 - .07, .046), (W - .12, -L_ * .52 - .06, .075), (W - .12, -L_ * .52 + .06, .075), (W - .12, -L_ * .52 + .07, .046))], .016, .012, R[:, 0], IRON, 8, .8)
    else: ring(b, R @ np.array([-(W - .13), -L_ * .52, .054]), .045, .007, R[:, 2], IRON, 9, 18); lathe(b, [(.018, 0), (.016, .010), (0, .014)], R @ np.array([-(W - .13), -L_ * .52 + .045, .048]), R[:, 2], 9, IRON, 4)
    ax = R @ np.array([-sg * .008, 0, .046]); b.deform(lambda V: V - ax); ctx.hulls.append([tuple(R @ np.array(p) - ax) for p in box_hull(a0, a1, v0, v1, .002, .050)]); return done(ctx, module=None, pivot="centre line of the strap knuckles at the upper end; the leaf is modelled lying closed on the sloped kerb", connections=[("hinge", (0, 0, 0), tuple(-R[:, 1]))], view=dict(az=-52, eye=1.8, ground_z=-.75), close=dict(at=(sg * .28, -.6, -.1), az=-60, pitch=40, dist=1.5), notes=("Left leaf, covers the joint. " if sg > 0 else "Right leaf. ") + "The hinge line slopes with the kerb (14.9 degrees): turn about the arrow of the `hinge` point, 0 to 115 degrees.")
hatch_left = lambda seed: _hatch_leaf(seed, 1)
hatch_right = lambda seed: _hatch_leaf(seed, -1)

# ---------------------------------------------------------------- 0022 end infill of the lean-to roof (here because it uses cut_planks)
def seam_end(seed):
    """Boarded triangle between a level side wall and the lean-to roof; both faces are finished, so the same mesh serves both ends."""
    ctx = Ctx(seed); b = ctx.b; t = math.tan(SEAM_PITCH); f = frame((0, 0, 0), (-1, 0, 0)); top = lambda u: -u * t - .040; D = SEAM_RUN; cut_planks(b, f, -D + .012, -.40, .012, top, -.012, .012, key_seed(seed, "p"), .13, .21, checks=.5, grime=.6, fix=(.05,))
    prism(b, np.array([(-D + .014, .002), (-.20, .002), (-.20, .20 * t - .044), (-D + .014, D * t - .048)]), (f[0] + f[1][:, 2] * .002, f[1]), .004, TIMBER, key_seed(seed, "co"), grime=1.)      # thin core, so no light comes through the joints
    for w0, w1 in ((-.036, -.0125), (.0125, .036)):
        for q in ([(-D + .012, .0), (-.19, .0), (-.19 - .095 / t, .095), (-D + .012, .095)], [(-D + .012, D * t - .150), (-.2455 / t, .0955), (-.1375 / t, .0955), (-D + .012, D * t - .046)]): q = np.array(q); prism(b, q if poly_area(q) > 0 else q[::-1], (f[0] + f[1][:, 2] * w1, f[1]), w1 - w0, TIMBER, key_seed(seed, "r", w0, q[0][1]), grime=.6)
    footed(b, .3, .4); ctx.hulls.append([(x, y, z) for x in (-.03, .03) for y, z in ((.19, 0), (D, 0), (D, D * t - .05))])
    return done(ctx, module=None, pivot="same corner as the bay it closes: x = 0 on the bay line, y = 0 outer face of the low wall, z = 0 wall head", connections=[("bay", (.05, 0, 0), (1, 0, 0)), ("wall_line", (0, D, 0), (0, 1, 0))], view=dict(az=-24, ground_z=-1.2), close=dict(at=(0, 2.0, .3), az=-28, pitch=6, dist=1.7), notes="Boarded triangle for the open end of the lean-to over a level side wall. Put it 0.05 m inside the bay line; the same mesh, not turned, closes the other end. Leave it out where the side wall already follows the roof.")

# ---------------------------------------------------------------- 0045 sliding workshop door
SW, SH = 2.24, 2.62                                        # leaf size: covers an opening up to 2.0 x 2.5 m
SLZ = SH + .055                                            # wheel axle height over the floor
def slide_track(seed):
    ctx = Ctx(seed); b = ctx.b; x0, x1 = -1.22, 3.50; zr = SLZ - .055; f = FR; tb(b, f, x0, x1, zr - .10, zr + .10, .0, .055, TIMBER, key_seed(seed, "bd"), checks=2, step=.5, fix=tuple(np.linspace(x0 + .3, x1 - .3, 6)), wear=.005); bx(b, f, x0 + .03, x1 - .03, zr - .030, zr + .022, .062, .072, IRON, 3, r=.002, grime=.7)
    tb(b, f, x0 + .01, x1 - .01, zr + .102, zr + .262, .0, .022, TIMBER, key_seed(seed, "bk"), checks=1, step=.8, grime=.7)      # board behind the hood
    for x in np.linspace(x0 + .3, x1 - .3, 6): rod(b, (x, -.05, zr - .005), (x, -.074, zr - .005), .012, IRON, 4, 7); bolt(b, (x, -.072, zr - .005), (0, -1, 0), .012, 5)
    for x in (x0 + .05, x1 - .05): bx(b, f, x - .02, x + .02, zr - .02, zr + .11, .055, .115, IRON, 6, r=.004, grime=.8)
    pl = Plane((x0 - .04, -.24, zr + .175), (1, 0), (0, 1), .42); fr = (pl.O, pl.R); W = x1 - x0 + .08; [tb(b, fr, 0, W, c0, c1, z, z + .020, TIMBER, key_seed(seed, "w", c0), checks=1, step=.7, moss=.2, fix=(.3, 1.7, 3.1, 4.4)) for c0, c1, z in ((-.01, .145, .012), (.125, .262, .024))]                         # weather hood
    drape(b, fr, 0, W, .215, .262, .046, LEAD, 7, nu=20, nv=3, amp=.003); [sweep(b, curve((x, -.057, zr + .085), (x, -.12, zr + .10), (x, -.215, zr + .182), 6), .05, .06, (1, 0, 0), TIMBER, key_seed(seed, "br", x), .5) for x in (x0 + .12, x1 - .12)]; sweep(b, curve(((x0 + x1) / 2 + .3, -.018, zr + .160), ((x0 + x1) / 2 + .3, -.12, zr + .164), ((x0 + x1) / 2 + .3, -.215, zr + .182), 6), .05, .036, (1, 0, 0), TIMBER, key_seed(seed, "br", 1), .5)      # the middle bracket stays above the wheels
    [bx(b, FL, x - .06, x + .06, -.098, -.0, -.004, .012, IRON, 8, r=.003, grime=.9) for x in (1.06, 3.1)]; [bx(b, FL, x - .05, x + .05, -.112, -.100, .0, .055, IRON, 9, r=.003, grime=.9) for x in (1.06, 3.1)]; tb(b, f, -1.215, -1.150, .02, zr - .11, .0, .100, TIMBER, key_seed(seed, "stop"), "v", checks=1, step=.4)
    ctx.hbox(x0, x1, -.26, 0, zr - .1, zr + .28); return done(ctx, module=None, pivot="middle of the opening on the outer wall face, floor level", connections=[("slide", (0, -.067, SLZ), (1, 0, 0)), ("opening", (0, 0, 0), (0, 1, 0))], view=dict(az=-60), close=dict(at=(-.4, -.05, 2.6), az=-64, pitch=-8, dist=1.8), notes="Track, weather hood, floor guides and stop post, mounted outside the wall. Covers openings up to 2.0 x 2.5 m; needs 3.5 m of free wall to the right of the door axis.")
def slide_leaf(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); zo = -SLZ; a = SW / 2; f = (np.array([0, -.002, zo]), FR[1]); z = lambda q: q                      # origin on the axle line
    cut_planks(b, f, -a, a, .020, lambda u: SH - .115, -.020, .008, key_seed(seed, "p"), .17, .25, fix=(.16, 1.30, SH - .25), checks=.6, grime=.5)
    for k, (z0, z1) in enumerate(((.09, .25), (1.22, 1.38), (SH - .33, SH - .17))): tb(b, f, -a + .02, a - .02, z0, z1, .010, .038, TIMBER, key_seed(seed, "r", k), checks=2, step=.4, wear=.006)
    for k, (p, q) in enumerate((((-a + .10, 1.20), (.0, .27)), ((a - .10, 1.20), (.0, .27)), ((-a + .10, 1.40), (.0, SH - .35)), ((a - .10, 1.40), (.0, SH - .35)))): P = lambda c: f[0] + f[1] @ np.array([c[0], c[1], .024]); ts(b, P(p), P(q), .026, .12, TIMBER, key_seed(seed, "b", k), up=np.cross(P(q) - P(p), f[1][:, 2]), checks=1, step=.5)
    for x in (-a + .34, a - .34):                                        # hangers with grooved wheels on the rail
        bx(b, f, x - .032, x + .032, SH - .46, SLZ + .055, .040, .048, IRON, 3, "v", r=.003, grime=.7); [bolt(b, f[0] + f[1] @ np.array([x, zz, .048]), f[1][:, 2], .012, 4) for zz in (SH - .42, SH - .28, SH - .20)]; c = np.array([x, -.067, 0.]); lathe(b, [(.0, -.014), (.062, -.014), (.064, -.009), (.050, -.006), (.050, .006), (.064, .009), (.062, .014), (0, .014)], c, (0, -1, 0), 18, IRON, 5, grime=.5); rod(b, c + (0, .012, 0), c + (0, -.036, 0), .013, IRON, 6, 9)
    u = -a + .16; bx(b, f, u - .022, u + .022, .98, 1.18, .009, .012, IRON, 8, "v", r=.001); sweep(b, [f[0] + f[1] @ np.array([u, v, w]) for v, w in ((.99, .012), (1.00, .052), (1.08, .062), (1.16, .052), (1.17, .012))], .020, .012, f[1][:, 0], IRON, 9, .7, bevel=.2); b.paint(lambda V, C: np.c_[C[:, 0], C[:, 1], np.clip(C[:, 2] + .5 * np.clip(1 - (V[:, 2] - zo) / .5, 0, 1) ** 1.5, 0, 1), C[:, 3]])
    ctx.hbox(-a, a, -.042, .020, zo + .02, zo + SH - .1); return done(ctx, module=None, pivot="wheel axle height, middle of the leaf, on the rail plane; slides along X", connections=[("slide", (0, -.067, 0), (1, 0, 0))], view=dict(az=-60, ground_z=-SLZ), close=dict(at=(-.7, -.03, -.3), az=-64, pitch=4, dist=2.0), notes="Closed at 0; open at X = +2.26 m. Modelled in the closed position in front of the wall. The floor guide holds the lower edge.")

# ---------------------------------------------------------------- 0046 recessed stone frame
def stone_portal(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); W, H, w, h = WW / 2 - PLAY, WH - PLAY, DW / 2, DH; d0, d1 = -.028, .30                    # outer half width/height, inner opening
    def jamb(z0, z1, s, k):
        """Splayed jamb block: wide outside, narrow inside, with a flat margin in front."""
        t = Buf(); D_ = d1 - d0; bw = .30; core.block(t, (bw, D_, z1 - z0 - .006), (0, 0, 0), I3, LIME, key_seed(seed, "j", s, k), r=.012, step=(.14, .046, .14), chips=.012, amp=.003, grime=.5 + .25 * (z0 < .3), moss=.35 * (z0 < .3) + .05, wet=.3 * (z0 < .3))
        def fn(V): y = V[:, 1] + (d0 + d1) / 2; xi = np.interp(y, [d0, .020, .165, d1], [w + .235, w + .235, w, w]); q = V[:, 0] / bw + .5; x = xi + q * (W - xi); n = fbm3(np.c_[x * 7, y * 7, V[:, 2] * 7 + k * 3.7 + s], 5, 3) * .0035; return np.c_[s * (x + n * (q < .5)), y, V[:, 2] + (z0 + z1) / 2]
        t.deform(fn); b.merge(flip(t) if s < 0 else t)
    zs = np.r_[0, np.cumsum([.38, .27, .40, .27, .40, .27])]; zs = zs / zs[-1] * h
    for s in (-1, 1): [jamb(zs[k], zs[k + 1], s, k) for k in range(6)]
    n = 5                                                    # flat arch of five stones over the opening
    for k in range(n):
        a0, a1 = -W + 2 * W * k / n, -W + 2 * W * (k + 1) / n; sk = lambda x: x * .12; p = [(a0 + .003, h), (a1 - .003, h), (a1 + sk(a1) * (k < n - 1) - .003, H), (a0 + sk(a0) * (k > 0) + .003, H)]; t = Buf(); wedge(t, p, FR, .028 + (.014 if k == n // 2 else 0), .33 + (.014 if k == n // 2 else 0) - .002, LIME, key_seed(seed, "l", k), r=.012, chips=.014, amp=.004, grime=.55); b.merge(t)
    t = Buf(); hew(t, (2 * w + .54, .345, .11), (0, .150, -.052), I3, LIME, key_seed(seed, "sill"), r=.016, chips=.014, amp=.003, grime=.5, wet=.1); t.deform(lambda V: np.c_[V[:, :2], V[:, 2] - .010 * np.exp(-(V[:, 0] / .28) ** 2) * (V[:, 2] > -.02)]); b.merge(t)
    packing(b, WW, WH, .012, .150, key_seed(seed, "pk"))                  # mortar joint between the stones and the wall
    for s in (-1, 1): q = np.array([(s * (w + .247), .018), (s * (W + .006), .018), (s * (W + .006), .280), (s * (w + .005), .280), (s * (w + .005), .176), (s * (w + .247), .030)]); prism(b, q if s > 0 else q[::-1], (np.array([0, 0, h + .020]), I3), h + .018, PLASTER, key_seed(seed, "mc", s), grime=.8)      # mortar core behind the joints
    bx(b, FR, -W + .010, W - .010, h + .012, H - .010, -.277, -.022, PLASTER, key_seed(seed, "mh"), r=0, grime=.8)
    for s in (-1, 1): ctx.hulls.append([(s * x, y, z) for z in (0, h) for x, y in ((W, 0), (W, .30), (w, .165), (w, .30), (w + .235, 0))])
    ctx.hbox(-W, W, 0, .30, h, H); return done(ctx, module=None, pivot="middle of the opening on the outer wall face, floor level", connections=[("opening", (0, 0, 0), (0, 1, 0)), ("door", (0, .065, 0), (0, 1, 0))], view=dict(az=-62), close=dict(at=(-.45, .05, 2.05), az=-58, pitch=2, dist=2.1), notes="Splayed stone frame that turns a 2.0 x 2.5 m opening into a 1.12 x 2.24 m door 0.165 m behind the face. ORRA-0041 fits into it on the `door` point (0.065 m deeper than usual).")
def flip(t):
    """Reverses the faces of a mirrored part."""
    o = Buf(); V, F, U, C, M = t.arrays(); q = F[:, 3] >= 0; G, W = F.copy(), U.copy(); G[q], W[q] = F[q][:, ::-1], U[q][:, ::-1]; G[~q, :3], W[~q, :3] = F[~q][:, 2::-1], U[~q][:, 2::-1]; o.n, o.mats, o.V, o.F, o.U, o.C, o.M = t.n, list(t.mats), [V], [G], [W], [C], [M]; return o

# ---------------------------------------------------------------- 0047 carved timber surround
def carved_frame(seed):
    ctx = Ctx(seed); b = ctx.b; w, h = DW / 2 + .010, DH + .010; f = FR; r = np.random.default_rng(seed); K = dict(grime=.5)
    for s in (-1, 1):                                       # pilaster: base block, shaft with a twisted cord, capital block with a rosette
        u = lambda a, c: sorted((s * (w + a), s * (w + c))); m = s * (w + .095); tb(b, f, *u(0, .19), 0, h, .002, .040, TIMBER, key_seed(seed, "sh", s), "v", checks=2, step=.4, r=.006, wear=.004); tb(b, f, *u(-.004, .20), .0, .30, .004, .068, TIMBER, key_seed(seed, "ba", s), "v", checks=1, step=.12, r=.012, wear=.007); tb(b, f, *u(-.006, .205), .30, .335, .004, .078, TIMBER, key_seed(seed, "bm", s), checks=0, r=.012)
        z0, z1 = .335, h - .24; n = 64; t = np.linspace(0, 1, n); tw = 2 * math.pi * 6.5 * s
        for q in range(2): a = t * tw + q * math.pi; P = np.stack([m + .0135 * np.cos(a), -.052 - .0135 * np.sin(a), z0 + (z1 - z0) * t], 1); tube(b, P, .0165, TIMBER, 6, key_seed(seed, "cd", s, q), caps=False, grime=.6)
        [tb(b, f, *u(c - .014, c + .014), z0, z1, .038, .054, TIMBER, key_seed(seed, "bd", s, c), "v", checks=0, step=.6, r=.007) for c in (.030, .160)]; tb(b, f, *u(-.006, .205), h - .24, h - .205, .004, .076, TIMBER, key_seed(seed, "cm", s), checks=0, r=.012); tb(b, f, *u(-.002, .198), h - .205, h, .004, .062, TIMBER, key_seed(seed, "ca", s), "v", checks=0, r=.010)
        c = np.array([m, h - .1025]); O, R = f                       # shell-like rosette: eight wedges around a boss
        for q in range(10): a = 2 * math.pi * q / 10; d = np.array([math.cos(a), math.sin(a)]); e = np.array([-d[1], d[0]]); p = [c + d * .016 - e * .005, c + d * .062 - e * .0155, c + d * .070, c + d * .062 + e * .0155, c + d * .016 + e * .005]; V = np.array([(*x, .061) for x in p] + [(*(c + d * .045), .078)]); k = np.arange(5); F = np.stack([k, (k + 1) % 5, 0 * k + 5], 1); b.add(V @ R.T + O, F, (V[:, :2] / TILE_M[TIMBER])[F], [0, 0, .55, .5], TIMBER)
        lathe(b, [(.020, 0), (.018, .010), (.010, .017), (0, .019)], O + R @ np.array([*c, .062]), R[:, 2], 10, TIMBER, 5, grime=.4)
    W = w + .19; tb(b, f, -W, W, h, h + .20, .002, .046, TIMBER, key_seed(seed, "fr"), checks=1, step=.4, r=.008); n = 11; sw = 2 * (W - .02) / n
    for k in range(n):                                       # frieze of scallops
        c = np.array([-W + .02 + sw * (k + .5), h + .030]); O, R = f; m = 5
        for q in range(m): a0, a1 = math.pi * q / m + .02, math.pi * (q + 1) / m - .02; am = (a0 + a1) / 2; P = [c + .012 * np.array([math.cos(am), math.sin(am)]), c + (sw / 2 - .004) * np.array([math.cos(a0), 1.35 * math.sin(a0)]), c + (sw / 2 + .002) * np.array([math.cos(am), 1.35 * math.sin(am)]), c + (sw / 2 - .004) * np.array([math.cos(a1), 1.35 * math.sin(a1)])]; V = np.array([(*x, .045) for x in P] + [(*(c + .60 * sw / 2 * np.array([math.cos(am), 1.35 * math.sin(am)])), .058)]); i = np.arange(4); F = np.stack([i, (i + 1) % 4, 0 * i + 4], 1); b.add(V @ R.T + O, F, (V[:, :2] / TILE_M[TIMBER])[F], [0, 0, .6, .5 + .3 * (r.random() - .5)], TIMBER)
    for k, (e, z0, z1, w1) in enumerate(((.012, h + .135, h + .165, .062), (.030, h + .20, h + .245, .095), (.052, h + .245, h + .285, .130), (.040, h + .285, h + .310, .120))): tb(b, f, -W - e, W + e, z0, z1, .002, w1, TIMBER, key_seed(seed, "co", k), checks=int(k == 2), step=.4, r=.012 if k != 3 else .006, wear=.004, moss=.12 * (k == 3))
    n = 23; [tb(b, f, x - .018, x + .018, h + .166, h + .200, .040, .072, TIMBER, key_seed(seed, "dn", x), checks=0, r=.004) for x in np.linspace(-W + .03, W - .03, n)]; g = (np.array([0, -.128, h + .309]), f[1] @ rot("x", math.radians(-83))); drape(b, g, -W - .055, W + .055, -.010, .135, .006, LEAD, 5, nu=12, nv=3, amp=.004)
    footed(b, .5, .5); [ctx.hbox(*sorted((s * w, s * (w + .20))), -.075, 0, 0, h) for s in (-1, 1)]; ctx.hbox(-W - .05, W + .05, -.13, 0, h, h + .31); return done(ctx, module=None, pivot="middle of the opening on the outer wall face, floor level", connections=[("opening", (0, 0, 0), (0, 1, 0)), ("door", (0, 0, 0), (0, 1, 0))], view=dict(az=-62), close=dict(at=(-.62, -.05, 2.15), az=-60, pitch=2, dist=1.2), notes="Carved surround laid on the wall around a 1.12 x 2.24 m opening: twisted cord pilasters, rosettes, scallop frieze and a lead-covered cornice. Needs 0.25 m of plain wall beside and 0.35 m above the opening and no other surround. ORRA-0041 fits behind it.")
