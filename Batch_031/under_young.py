"""ORRA-0681 to 0700: small, young and sparse ground plants, each for a definite place (joint, wall, step corner, post, shallow water)."""
from under_base import *

def joint_grass(seed):
    """Row of little tufts out of a paving joint."""
    b = FBuf(); g = np.random.default_rng(seed); x = -.38
    while x < .38:
        n = int(g.integers(7, 20)); h = g.uniform(.06, .15); t = FBuf(); tuft(t, key_seed(seed, x), n, .012, h, "grass_coast" if g.random() < .8 else "grass_dry", .0042, .75, 3); b.merge(t.xform(np.diag([1.6, .8, 1.]), (x, g.normal(0, .003), 0))); x += g.uniform(.045, .13)
    for k in range(3): p = A([g.uniform(-.33, .33), g.normal(0, .006), .002]); rosette(b, key_seed(seed, "r", k), 7, .034, .013, "creeper", LEAF_LONG, (.9, 1.35), .1, 0., center=p, droop=.1)
    return res(b, pivot="middle of the joint at the paving surface, joint along X", view=V_(eye=.45, fill=.52), close=dict(at=(0, 0, .05), dist=.55), notes="Low coastal grass that has only found the joint between two stones: a row 0.8 m long, 0.1 m wide, 6 to 15 cm high, with three seedlings. For paving joints, quay edges and step corners; turn it by 90 or 180 degrees to repeat it.")

def runner_shoots(seed):
    b = FBuf(); g = np.random.default_rng(seed); q = path(seed, [(-.55, -.05, -.015), (-.2, .05, .012), (.18, -.03, .008), (.58, .04, -.02)], .03, 26); limb(b, q, np.linspace(.007, .0045, 26), ATLAS, seed, seg=5, cell=CELL["reed"], k_sp=2, sp=(.05, .08))
    for k, t in enumerate((.06, .20, .34, .47, .62, .77, .92)):
        p = on_(q, t); n = (13, 11, 10, 8, 7, 5, 4)[k]; H = np.interp(t, [0, 1], [.72, .28]); a = g.uniform(0, 6.28, n); blades(b, p + ring_dirs(a) * .006 - UP * .01, a, g.uniform(.03, .30, n), g.uniform(.3, 1.2, n), H * g.uniform(.55, 1.05, n), g.uniform(.007, .011, n), CELL["grass_river"], key_seed(seed, k), 5, zfall=1.8); r = g.uniform(0, 6.28, 7); spikes(b, np.repeat(p[None], 7, 0), p + ring_dirs(r, -.9) * .05, .0014, CELL["dead_tan"], .4, 0, 0, k)
    for s in (.13, .28): p = on_(q, s) + A([0, .02, 0]); limb(b, [p - UP * .01, p + UP * .06, p + UP * g.uniform(.10, .16) + unit(s * 20) * .02], [.0045, .004, .0036], ATLAS, key_seed(seed, s), seg=5, cell=CELL["dead_tan"], tip="open", k_sp=9, sp=(.05, .1))
    return res(b, pivot="middle of the runner at the water or mud line", view=V_(eye=.9, fill=.62), close=dict(at=(-.2, 0, .1), dist=.8), notes="Young river grass on its way into bare mud: seven shoots in a line on one creeping root, 0.6 m high at the old end and 0.25 m at the new one, 1.2 m long, with two cut stubs. Lay it with the small end towards the water in front of ORRA-0182 or 1182.")

def curled_grass(seed):
    b = FBuf(); g = np.random.default_rng(seed)
    for k, (x, y, n, L) in enumerate(((0, 0, 85, .20), (.15, .06, 48, .14), (-.09, .13, 34, .11))): p, a = disc(key_seed(seed, k), n, .022); blades(b, p + A([x, y, -.005]), a + g.normal(0, .35, n), g.uniform(.1, .8, n), g.uniform(1.8, 4.2, n), L * g.uniform(.7, 1.15, n), g.uniform(.0022, .0036, n), g.choice([CELL["grass_dry"], CELL["dead_tan"], CELL["grass_coast"]], n, p=[.62, .23, .15]), key_seed(seed, "b", k), 7, twist=.9, zfall=1.0, sway=.6)
    m = 40; p, a = disc(seed + 3, m, .16); leaves(b, p + UP * .003, ring_dirs(a * 5, .05), UP, g.uniform(.02, .05, m), .0035, CELL["dead_tan"], LEAF4, .1, shade=.3, sway=.02)
    return res(b, pivot=GP, view=V_(eye=.5, fill=.54), close=dict(at=(.03, .04, .05), dist=.5), notes="Three small tufts of dry, curled hair grass, 5 to 10 cm high, on hot stony ground where the tall dry grass has not established itself. 0.4 m wide in all. Good between the stones of ORRA-0630 and on wall tops in the sun.")

def heart_plant(seed):
    b = FBuf(); g = np.random.default_rng(seed); q = path(seed, [(-.16, -.03, -.006), (0, .01, .010), (.17, -.02, -.004)], .015, 14); limb(b, q, np.linspace(.010, .007, 14), ATLAS, seed, seg=6, cell=CELL["stalk_red"], k_sp=2, sp=(.05, .1))
    for k, (t, H, R, a, ti) in enumerate(((.10, .20, .115, 2.6, .35), (.30, .30, .150, -2.0, .25), (.52, .34, .165, .5, .15), (.72, .24, .125, -.7, .40), (.92, .14, .085, .9, .45))): r = on_(q, t); c = arc(r, a, ti, .5, H, 8); f = stem(b, c, .0050, .0032, key_seed(seed, k), "stalk_red" if k % 2 else "stalk_green", 5); o = unit(a); pad_leaf(b, c[-1], nrm(UP * 1. + o * .45), o, R, key_seed(seed, "l", k), lobes=5, notch=.62, lob=.03, cup=.10, phase=f, na=34, ribs=.012, sway=.6)
    c = arc(on_(q, .62), 1.9, .12, .1, .24, 7); f = stem(b, c, .0045, .003, seed + 8, "stalk_green", 5); d = nrm(c[-1] - c[-2]); limb(b, [c[-1] - d * .01, c[-1] + d * .03, c[-1] + d * .09, c[-1] + d * .13], [.004, .012, .009, .001], ATLAS, seed + 9, seg=7, cell=CELL["creeper"], k_sp=9, sp=(.05, .3), sway=(.7, .8), phase=f)
    return res(b, pivot="middle of the creeping root at ground level", view=V_(eye=.8, fill=.54), close=dict(at=(0, 0, .22), dist=.75), notes="Young shade plant: five round heart-shaped leaves, 17 to 33 cm across, each on its own stalk from a creeping root, and one still rolled up. 0.36 m high, 0.6 m wide. The leaves are curved surfaces, not cards. Damp corners behind houses, foot of ORRA-0673.")

def wall_fern(seed):
    b = FBuf(); g = np.random.default_rng(seed)
    for k in range(9): a = -math.pi / 2 + (k - 4) * .33 + g.normal(0, .06); L = g.uniform(.17, .30) * (1.08 - .05 * abs(k - 4)); frond(b, A([(k - 4) * .006, .012, 0]), a, g.uniform(.45, 1.0), g.uniform(1.25, 1.75), L, .055, key_seed(seed, k), 15, phase=k / 9, fall=1.2, r=.0022, droop=.1, shade=.4)
    for k in range(5): a = -math.pi / 2 + (k - 2) * .55; c = arc((k * .004 - .008, .012, -.004), a, 1.5, 1.2, g.uniform(.07, .13), 7); limb(b, c, np.linspace(.0016, .0006, 7), ATLAS, k, seg=3, cell=CELL["dead_brown"], k_sp=99, sp=(.1, .2))
    crozier(b, -1.4, .05, seed + 5, .010, (.01, -.004, .0), .0022); moss_ball(b, (0, .006, -.012), .040, .024, seed + 6, stalk=False, sub=3)
    return res(b, pivot="the wall joint it grows from: wall face is y = 0 facing -Y (Unreal: +Y)", view=dict(az=-60, ground=False, refs=False, fill=1.25, eye=.1), close=dict(at=(0, -.08, -.04), dist=.45), notes="Small fern rooted in a wall joint: nine feathered fronds up to 0.3 m hang out over the wall face, with a moss cushion and a few dead stalks. 0.45 m wide. Push the pivot into any mortar joint on the shady side; two or three at different heights are enough for a wall.")

def reed_shoots(seed):
    b = FBuf(); g = np.random.default_rng(seed); P = [(-.42, .08), (-.30, -.12), (-.16, .10), (-.05, -.04), (.08, .14), (.15, -.13), (.27, .03), (.38, -.06), (.47, .12), (.02, .30), (-.24, .30)]
    for k, (x, y) in enumerate(P):
        H = g.uniform(.65, 1.30); a = g.uniform(0, 6.28); br = k == 5; c = arc((x, y, -.30), a, .04, .10, H + .30, 7); f = g.random()
        if br: c = np.concatenate([arc((x, y, -.30), a, .05, .05, .75, 5), [A([x, y, .43]) + unit(a) * .30, A([x, y, .10]) + unit(a) * .62]])
        limb(b, c, np.linspace(.0050, .0028, len(c)), ATLAS, key_seed(seed, k), seg=5, cell=CELL["dead_tan" if br else "reed"], k_sp=99, sp=(.3, .6), sway=(0, .9), phase=f)
        if br: continue
        m = 3; t = np.linspace(.45, .92, m) + g.normal(0, .02, m); blades(b, on_(c, np.clip(t, 0, 1)), a + np.arange(m) * np.pi + g.normal(0, .3, m), g.uniform(.10, .35, m), g.uniform(.4, 1.2, m), g.uniform(.28, .50, m), g.uniform(.011, .017, m), CELL["reed"], key_seed(seed, "l", k), 4, sway=.9, zfall=1.6); tip = c[-1]; d = nrm(c[-1] - c[-2]); spikes(b, (tip - d * .01)[None], (tip + d * .10)[None], .0024, CELL["stalk_green"], 0, .95, f)
    for k in range(6): x, y = P[k]; r = np.linspace(0, 2 * np.pi, 13); limb(b, np.stack([x + np.cos(r) * .011, y + np.sin(r) * .011, 0 * r + .002], 1), .0022, ATLAS, k, seg=3, cell=CELL["dead_brown"], k_sp=99, sp=(.005, .006), tip="open") if k % 2 else None
    return res(b, pivot="middle of the group at the waterline; stems go 0.3 m below it", view=V_(eye=1.1, fill=.78), close=dict(at=(0, 0, .5), dist=1.2), notes="Eleven young reed stems standing apart in shallow water, 0.65 to 1.45 m high, no seed heads yet, one snapped over with its tip on the water. 1.4 m wide: you can see and walk between the stems. Use it as the thin outer edge of ORRA-0186 and 1186.")

def pup_rosettes(seed):
    b = FBuf(); g = np.random.default_rng(seed); C_ = [(0, 0, .062), (.13, .05, .040), (-.10, .09, .044), (-.13, -.05, .034), (.05, -.12, .038), (.21, -.03, .026), (-.02, .19, .025), (.16, .15, .022), (-.22, .03, .020)]
    for k, (x, y, R) in enumerate(C_):
        n = 30 if R > .05 else 22 if R > .03 else 15; i = np.arange(n); f = i / (n - 1); a = i * GOLD; th = .25 + 1.10 * f; h = ring_dirs(a); d = h * np.sin(th)[:, None] + UP * np.cos(th)[:, None]; u = UP * np.sin(th)[:, None] - h * np.cos(th)[:, None]; L = R * (.55 + .5 * f); base = A([x, y, .004 + R * .14]) + h * (R * .10 * f)[:, None]
        for j in range(n): q = base[j] + d[j] * L[j] * A([0, .35, .7, 1.])[:, None] + UP * (A([0, .0, .02, .10]) * L[j])[:, None]; limb(b, q, A([.10, .20, .17, .015]) * L[j], ATLAS, key_seed(seed, k, j), seg=5, cell=CELL["succulent"], k_sp=2, sp=(.02, .10), sway=(0, .02), wet=0.)
    for k in range(1, 9): x, y, R = C_[k]; o = A(C_[0][:2] if k not in (5, 7, 8) else C_[{5: 1, 7: 1, 8: 3}[k]][:2]); m = (o + [x, y]) / 2 + g.normal(0, .01, 2); limb(b, path(k, [(*o, .008), (*m, .013), (x, y, .008)], .006, 8), .0028, ATLAS, key_seed(seed, "r", k), seg=4, cell=CELL["stalk_red"], k_sp=99, sp=(.012, .03))
    return res(b, pivot=GP, view=V_(eye=.42, fill=.50), close=dict(at=(0, 0, .03), dist=.45), notes="One fleshy rosette 13 cm across with eight daughter rosettes on red runners, 5 cm high, 0.45 m wide. Rosettes instead of the upright fingers of ORRA-0187. Rock ledges, roof edges, quay steps in the spray.")

def bell_creeper(seed):
    b = FBuf(); g = np.random.default_rng(seed); pos, d = [], []
    for k in range(13):
        up_ = k >= 7; a = (k - 3) * .27 + math.pi / 2 * 0 + .75 if not up_ else (k - 10) * .20 + .75; L = g.uniform(.20, .42) if not up_ else g.uniform(.12, .26)
        if up_: w = k % 2; s = g.uniform(.03, .30); q = path(key_seed(seed, k), [(.012, .012, .01), ((s, .012) if w else (.012, s)) + (L * .45,), ((s * 1.5, .012) if w else (.012, s * 1.5)) + (L,)], .015, 9); o = A([0, 1., 0]) if w else A([1., 0, 0])
        else: a = np.clip(a, .06, 1.50); q = path(key_seed(seed, k), [(.012, .012, .01), (math.cos(a) * L * .5, math.sin(a) * L * .5, .020), (math.cos(a) * L, math.sin(a) * L, .010)], .03, 9); o = UP
        q[:, :2] = np.maximum(q[:, :2], .008); q[:, 2] = np.maximum(q[:, 2], .006); limb(b, q, .0017, ATLAS, k, seg=3, cell=CELL["stalk_red"], k_sp=99, sp=(.05, .08)); m = int(L / .017); t = np.linspace(.05, 1, m); p = on_(q, t); T = nrm(np.gradient(p, axis=0)); S = np.cross(o, T)
        for sg in (-1, 1): pos.append(p); d.append(np.concatenate([nrm(S * sg + T * .4 + o * g.uniform(.2, .8, m)[:, None]), np.broadcast_to(o, (m, 3))], 1))
    pos, d = np.concatenate(pos), np.concatenate(d); n = len(pos); leaves(b, pos, d[:, :3], d[:, 3:] + UP * .3 + g.normal(0, .25, (n, 3)), g.uniform(.020, .034, n), g.uniform(.018, .028, n), CELL["creeper"], LEAF_HEART, .2, UP, .4, .2, .08, 0., g.random(n), curl=.05)
    for k in range(20): j = g.integers(n); q = pos[j]; o = nrm(d[j, 3:] + UP * .5 + g.normal(0, .25, 3)); h = g.uniform(.020, .040); spikes(b, q[None], (q + o * h)[None], .0009, CELL["stalk_green"], .1, .1); bell(b, q + o * h, nrm(o + UP * .2), g.uniform(.012, .017), 5, "petal_purple", key_seed(seed, "f", k), 0., .55)
    return res(b, pivot="inner corner: two walls stand at x = 0 and y = 0, the plant lies in the quarter +X +Y on z = 0", view=V_(az=45, eye=.55, fill=.86, refs=False, target_z=.06), close=dict(at=(.12, .12, .06), dist=.6), notes="Young creeper in the inner corner of a step or two walls: seven runners lie on the ground, six climb up to 0.26 m, 20 purple bell flowers, small heart-shaped leaves. 0.42 m along each side. For the other hand turn it by 90 degrees; do not mirror it with a negative scale.")

def joint_moss(seed):
    """Moss pressed out of the joints of a paving, T-shaped."""
    b = FBuf(); g = np.random.default_rng(seed)
    def strip(p0, p1, w0, k):
        L = np.linalg.norm(p1 - p0); e = (p1 - p0) / L; s = A([-e[1], e[0], 0]); n = int(L / .014); t = np.linspace(0, 1, n); m = 9; u = np.linspace(-1, 1, m); env = np.clip(np.minimum(t, 1 - t) * L / .05, 0, 1) ** .5; w = w0 * env * (.62 + .55 * np.abs(noise3(np.stack([t * L * 14, 0 * t + k, 0 * t], 1), 3))) + .0015; Hh = .017 * env * (.55 + .9 * np.abs(noise3(np.stack([t * L * 9, 0 * t + k + 9, 0 * t], 1), 5))); P = p0[None, None] + e * (t * L)[:, None, None] + s * (w[:, None] * u[None])[..., None] + UP * (Hh[:, None] * np.clip(1 - u ** 2, 0, 1)[None] ** .55 - .004 * (np.abs(u) > .99))[..., None]; q = P.reshape(-1, 3); P = (q + UP * (.0035 * noise3(q * 90, 6) * (np.tile(np.abs(u) < .9, n)))[:, None]).reshape(P.shape); surf_sheet(b, P[..., 0], P[..., 1], P[..., 2], MOSS, 2.6, (.1, .9, .3, .5), flip=False); j = g.integers(2, n - 2, int(L * 60)); spores(b, P[j, 4] - UP * .001, key_seed(seed, k), (.010, .020))
    strip(A([-.52, 0, 0.]), A([.52, .004, 0]), .016, 1); strip(A([-.13, .012, 0.]), A([-.12, .43, 0]), .013, 2); strip(A([.27, -.012, 0.]), A([.265, -.36, 0]), .012, 3)
    for k, (x, y) in enumerate(((-.125, .01), (.268, -.01), (.44, .0))): moss_ball(b, (x, y, .002), .030, .017, key_seed(seed, "c", k), stalk=False, sub=3)
    return res(b, pivot="on the paving surface, long joint along X", view=V_(eye=.42, fill=.62), close=dict(at=(-.1, .05, .01), dist=.5), notes="Moss that has only filled the joints: one strip 1.05 m long along X, two branches of 0.42 and 0.35 m for a paving with offset stones, 2 to 4 cm wide, up to 2 cm high. Lay it over the paving pieces and shift it until it sits on real joints.")

def lichen_plate(seed):
    b = FBuf(); g = np.random.default_rng(seed); zf = lambda x, y: .016 * np.exp(-((x / .25) ** 2 + (y / .17) ** 2) ** 2) + .004 * noise3(np.stack([np.ravel(x) * 9, np.ravel(y) * 9, 0 * np.ravel(x)], 1), 5).reshape(np.shape(x)); polar_patch(b, lambda x, y, q: zf(x, y), .27, seed, LIME, 36, 9, 2., (.05, .10, .3, .5), .66, .07, .05); spots = []; pl = lambda cx, cy: (lambda x, y, h: np.stack([cx + x, cy + y, zf(cx + x, cy + y) + h], -1))
    while len(spots) < 40:
        k = len(spots); x, y, r = g.uniform(-.22, .22), g.uniform(-.14, .14), g.uniform(.040, .062) if k < 5 else g.uniform(.014, .030) if k < 15 else g.uniform(.0045, .010)
        if (x / .21) ** 2 + (y / .13) ** 2 > 1 or any((x - u) ** 2 + (y - v) ** 2 < ((1.12 if k < 15 else 1.2) * (r + w)) ** 2 for u, v, w in spots): continue
        lichen(b, pl(x, y), r, key_seed(seed, len(spots)), "lichen_ochre" if k > 4 and (x > .04 or k in (6, 9, 14, 21)) else "lichen_grey"); spots.append((x, y, r))
    b.xform(np.stack([X, Z, -Y], 1))
    return res(b, pivot="on a wall face: y = 0 is the face, facing -Y (Unreal: +Y); origin = middle of the patch", view=dict(az=-65, ground=False, refs=False, fill=1.15, eye=.12, target_z=.0), close=dict(at=(0, 0, 0), dist=.42), notes="Thin weathered skin for one upright stone, 0.54 x 0.36 m, standing 2 cm out of the wall, with 40 lichen patches in grey-green and ochre, from crumbs to 12 cm across. ORRA-0190 lies on the ground, this one goes on walls, gate piers and quay faces; the rim dives 5 cm into the wall.")

def dock_seedling(seed):
    b = FBuf(); g = np.random.default_rng(seed); rosette(b, seed, 9, .165, .062, "dock", WAVY, (.55, 1.38), .10, .035, droop=.10, cup=.10, stalkcell="stalk_red", sizes=(.45, 1.05), r=.004)
    for k in range(3): a = 2.0 + k * 2.2; limb(b, [unit(a) * .004 + UP * .008, unit(a) * .030 + UP * .009, unit(a) * .056 + UP * .005], [.0032, .0028, .0022], ATLAS, key_seed(seed, "dead", k), seg=5, cell=CELL["stalk_red"], k_sp=99, sp=(.10, .2)); leaves(b, A([unit(a) * .05 + UP * .004]), A([unit(a, .02)]), UP, .13, .045, CELL["dead_brown"], WAVY, -.05, shade=.3, sway=.02, curl=.15)
    limb(b, [UP * -.03, UP * -.004, UP * .010, UP * .018], [.009, .0190, .0175, .0050], ATLAS, key_seed(seed, "crown"), seg=9, cell=CELL["stalk_red"], k_sp=99, sp=(.10, .2)); m = 5; az = np.arange(m) * 2.4 + .7; dv = nrm(np.stack([np.cos(az) * .42, np.sin(az) * .42, 0 * az + 1], 1)); leaves(b, np.stack([np.cos(az) * .004, np.sin(az) * .004, 0 * az + .010], 1), dv, np.stack([-np.cos(az), -np.sin(az), 0 * az + .3], 1), np.linspace(.050, .028, m), np.linspace(.019, .010, m), CELL["dock"], WAVY, .06, shade=.3, sway=.1, curl=.35)
    return res(b, pivot=GP, view=V_(eye=.5, fill=.48), close=dict(at=(0, 0, .04), dist=.5), notes="First-year dock: nine wavy leaves with red veins pressed almost flat to the ground, three withered ones underneath and a tuft of young ones in the middle, no seed stalk. 0.33 m wide, 12 cm high. Trodden paths, yard edges, between ORRA-0191 and 1191.")

def red_bells(seed):
    b = FBuf(); g = np.random.default_rng(seed)
    for k, (a, L, n) in enumerate(((.3, .50, 6), (2.5, .42, 5), (4.4, .34, 4))):
        c = arc(unit(a) * .012, a, .06, 1.75, L, 14, 2.4); f = stem(b, c, .0026, .0011, key_seed(seed, k), "stalk_red", 4, sp=(.02, .05))
        for j in range(n): t = .56 + .42 * j / (n - 1); p = on_(c, t); s = g.uniform(.012, .026); o = nrm(-UP + unit(a) * .15 + g.normal(0, .12, 3)); e = p + o * s; spikes(b, p[None], e[None], .0007, CELL["stalk_red"], .1, .9, f, j); Lb = .026 * (1.08 - .35 * (t - .56) / .42); bell(b, e, o, Lb, 5, "petal_red", key_seed(seed, k, j), f, .42)
    rosette(b, seed + 4, 11, .12, .026, "creeper", LEAF_LONG, (.35, 1.25), .3, .03, droop=.3)
    return res(b, pivot=GP, view=V_(az=-62, eye=.6, fill=.50), close=dict(at=(.05, 0, .28), dist=.6), notes="Three arching stems with fifteen hanging red bells above a small rosette of narrow leaves, 0.37 m high, 0.4 m wide. Hanging bells instead of the open flowers of ORRA-0192. Place singly on banks and beside steps.")

def daisies(seed):
    b = FBuf(); g = np.random.default_rng(seed); T, D, F_ = stalks(b, seed, 6, .055, (.16, .33), r=.0020, tilt=.35, bend=.35)
    for k, (c, d, f) in enumerate(zip(T, D, F_)):
        u = nrm(d + SUN * .8)
        if k < 5: R = g.uniform(.026, .034); flower(b, c[-1], u, R, 15, "petal_cream", key_seed(seed, k), .30, LEAF4, .12 if k < 4 else 1.5, f, .26, .15); leaves(b, np.repeat(c[-1][None], 7, 0) - u * .001, nrm(ring_dirs(np.arange(7) * .9) + u * .4), u, .010, .005, CELL["stalk_green"], LEAF4, .1, sway=.85, phase=f)
        else: ball(b, c[-1], .007, "stalk_green", k, 1, 1.2, 0, f, .85)
    rosette(b, seed + 2, 19, .085, .030, "creeper", LEAF_OAK, (.35, 1.40), .1, .02, droop=.2); tuft(b, seed + 1, 22, .10, .15, w=.0045)
    return res(b, pivot=GP, view=V_(az=-62, eye=.5, fill=.48), close=dict(at=(.02, 0, .2), dist=.5), notes="Five cream daisies, one closed and one bud, faces turned to the fixed sun (+X), over a flat rosette of lobed leaves; 0.3 m high. Ray flowers instead of the flat heads of ORRA-0193. Scatter over short grass.")

def purple_globes(seed):
    b = FBuf(); g = np.random.default_rng(seed); T, D, F_ = stalks(b, seed, 7, .045, (.22, .40), r=.0024, tilt=.28, bend=.12)
    for k, (c, d, f) in enumerate(zip(T, D, F_)):
        m = 64; i = (np.arange(m) + .5) / m; ph = np.arccos(1 - 2 * i); a = np.arange(m) * GOLD; R = g.uniform(.016, .024); n = np.stack([np.sin(ph) * np.cos(a), np.sin(ph) * np.sin(a), np.cos(ph)], 1); c0 = c[-1] + d * R * .6; leaves(b, c0 + n * R * .55, nrm(n + g.normal(0, .15, (m, 3))), UP + n * .2, R * .75, R * .42, CELL["petal_purple"], LEAF4, .05, n, .5, .08, .88, f, g.random(m)); ball(b, c0, R * .62, "petal_purple", k, 1, 1., 0, f, .88)
    n = 46; p, a = disc(seed + 1, n, .03); blades(b, p, a, g.uniform(.1, .9, n), g.uniform(.3, 1.3, n), g.uniform(.12, .24, n), g.uniform(.0022, .0036, n), CELL["grass_coast"], seed + 2, 5)
    return res(b, pivot=GP, view=V_(az=-62, eye=.6, fill=.50), close=dict(at=(0, 0, .3), dist=.6), notes="Seven round purple flower heads on bare stems over a tuft of round leaves, 0.42 m high. Globes instead of the spikes of ORRA-0194. For thin soil on slopes and cliff edges.")

def thorn_canes(seed):
    b = FBuf(); g = np.random.default_rng(seed); H = []
    for k, (a, L, bd, r) in enumerate(((.2, 1.55, 2.45, .0085), (2.35, 1.25, 2.35, .0075), (4.3, 1.05, 2.0, .0065), (5.3, .55, .8, .005))):
        c = arc(unit(a) * .02 - UP * .08, a, .28, bd, L + .08, 22, 1.15); c[:, 2] = np.maximum(c[:, 2], -.05) if k < 2 else c[:, 2]; f = k / 4; limb(b, c, np.linspace(r, r * .4, 22), ATLAS, key_seed(seed, k), seg=6, cell=CELL["stalk_red"], k_sp=99, sp=(.02, .05), sway=(0, .5), phase=f); m = int(L * 46); t = g.uniform(.04, .97, m); p = on_(c, t); T = nrm(on_(c, np.clip(t + .02, 0, 1)) - on_(c, np.clip(t - .02, 0, 1))); o = nrm(np.cross(T, g.normal(size=(m, 3)))); spikes(b, p + o * r * .5, p + nrm(o - T * .5) * g.uniform(.008, .013, m)[:, None], .0014, CELL["dead_tan"], .1, .3 * t, f, k)
        for j in range(int(L / .11)):
            t0 = .10 + .84 * j / (L / .11); p0 = on_(c, t0); tn = nrm(on_(c, min(1, t0 + .02)) - on_(c, max(0, t0 - .02))); s = nrm(np.cross(tn, UP)) * (1 if j % 2 else -1); d = nrm(s + UP * .55 + tn * .2); l = g.uniform(.035, .06); e = p0 + d * l; spikes(b, p0[None], e[None], .0011, CELL["stalk_red"], .1, .3 * t0, f); sd = nrm(np.cross(d, UP)); D3 = A([d, nrm(d * .35 + sd), nrm(d * .35 - sd)]); leaves(b, np.repeat(e[None], 3, 0), D3, UP + s * .2, g.uniform(.055, .075) * A([1.15, .9, .9]), g.uniform(.036, .046), CELL["bramble"], LEAF8, .2, UP, .4, .12, .3 * t0 + .15, f)
        if k < 3:
            for j in range(4): p0 = on_(c, .55 + .1 * j); q = p0 + nrm(UP + g.normal(0, .5, 3)) * .035; spikes(b, p0[None], q[None], .0009, CELL["stalk_red"], .1, .3, f); [ball(b, q + g.normal(0, .0045, 3), .0052, "dark_core" if j % 2 else "fruit_red", key_seed(seed, k, j, u), 1, 1., 0, f, .35) for u in range(6)]
    return res(b, pivot=GP, view=V_(eye=.9, fill=.76), close=dict(at=(.35, 0, .45), dist=.9), notes="Four arching thorn canes with three-part leaves and a few dark and red berries, 0.65 m high, 1.95 m across; two canes touch the ground again. You can step through it, so it has no collision. Fringe of ORRA-0195 and 1195, broken walls, path edges.")

def climbing_runner(seed):
    b = FBuf(); g = np.random.default_rng(seed); o = A([0, -1., 0]); H = 2.05; q = path(seed, [(.04, -.05, -.08), (.0, -.022, .10), (-.10, -.016, .55), (.06, -.016, 1.05), (-.04, -.016, 1.55), (.07, -.014, H)], .05, 34); q[2:, 1] = np.clip(q[2:, 1], -.026, -.010); limb(b, q, np.linspace(.0085, .0015, 34), BARK_OAK, seed, seg=6, k_sp=9, sp=(.05, .1), sway=(0, .15)); P = [on_(q, np.linspace(.12, 1, 46))]
    for k in range(9): t = .14 + k * .092; p0 = on_(q, t); sd = 1 if k % 2 else -1; L = (.62 - .42 * t) * g.uniform(.75, 1.2); c = path(key_seed(seed, k), [p0, p0 + A([sd * L * .5, 0, L * .30]), p0 + A([sd * L * .92, 0, L * .85])], .04, 12); c[:, 1] = np.clip(c[:, 1], -.024, -.010); limb(b, c, np.linspace(.0042 * (1.2 - t), .0012, 12), BARK_OAK, key_seed(seed, "s", k), seg=4, k_sp=99, sp=(.07, .12), sway=(0, .15)); P.append(on_(c, np.linspace(.08, 1, int(L * 40))))
    r = on_(q, g.uniform(.06, .9, 130)); spikes(b, r + g.normal(0, .003, r.shape), np.c_[r[:, 0] + g.choice([-1, 1], 130) * g.uniform(.008, .02, 130), 0 * r[:, 0] + .002, r[:, 2] + g.normal(0, .006, 130)], .0009, CELL["dead_brown"], .3)          # clinging roots
    P = np.concatenate(P); ivy_leaves(b, seed + 3, P, o, g, (.032, .066), 0., .35, (.010, .028)); return res(b, pivot=WP, view=dict(az=-68, refs=True, fill=.92, eye=1.1), close=dict(at=(0, -.03, 1.0), dist=.9), notes="Young ivy that climbs: one stem rooted at the wall foot grows 2.05 m up with nine side shoots to alternate sides, held by short clinging roots; 1.15 m wide. ORRA-0196 hangs down from the wall top, this one starts at the ground.")

def post_vine(seed):
    b = FBuf(); g = np.random.default_rng(seed); H = 1.15; t = np.linspace(0, 1, 70); R = .062; a = 2 * np.pi * 2.6 * t + .4; rr = R + .008; q = np.stack([np.cos(a) * rr, np.sin(a) * rr, -.06 + t * (H + .06)], 1); q[0, :2] *= 1.5; limb(b, q, np.linspace(.0075, .0020, 70), BARK_OAK, seed, seg=6, k_sp=9, sp=(.03, .06), sway=(0, .1))
    for k in range(6):                                                                     # free ends and coiled tendrils
        p = on_(q, .45 + k * .10); o = nrm(p * [1, 1, 0]); L = .10 + .05 * (k == 5); u = np.linspace(0, 1, 26); s = np.cross(UP, o); w = np.clip(u - .4, 0, 1) / .6; c = p + o * (L * np.minimum(u / .4, 1) ** .8)[:, None] + UP * (.03 * u)[:, None] + (o * (.009 * np.sin(4 * np.pi * w))[:, None] + s * (.009 * (1 - np.cos(4 * np.pi * w)))[:, None] + UP * (.02 * w)[:, None]) * (w > 0)[:, None]; limb(b, c, np.linspace(.0013, .0006, 26), ATLAS, k, seg=3, cell=CELL["stalk_green"], k_sp=99, sp=(.03, .06), sway=(.1, .5))
    c = arc(q[-1], a[-1] + .8, .15, .9, .22, 8); limb(b, c, np.linspace(.002, .001, 8), ATLAS, 9, seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.06, .1), sway=(.1, .8)); m = 24; u = np.linspace(.10, .99, m); p = on_(q, u); o = nrm(p * [1, 1, 0]); d = nrm(o + UP * .35); l = g.uniform(.03, .055, m); e = p + d * l[:, None]; spikes(b, p, e, .0011, CELL["stalk_green"], .2, .15); leaves(b, e, nrm(o * .8 - UP * .45 + g.normal(0, .2, (m, 3))), o + UP * .9, g.uniform(.055, .10, m) * (1.2 - .5 * u), g.uniform(.050, .085, m) * (1.2 - .5 * u), CELL["creeper"], LEAF_IVY, .15, o + UP * .5, .4, .12, .45, 0., g.random(m)); leaves(b, c[3:], nrm(ring_dirs(np.arange(5) * 2.4, .5)), UP, .035, .028, CELL["creeper"], LEAF_IVY, .1, sway=.8)
    return res(b, pivot="axis of the post at ground level (post not included)", view=V_(eye=.95, fill=.72), close=dict(at=(0, 0, .75), dist=.8), notes="Young vine that winds two and a half times round a post, pipe or lamp column of 12 cm thickness, 1.3 m high, with six coiled tendrils and a free tip. For other thicknesses scale X and Y only, between 0.8 and 1.3. The post itself is not included.")

def coin_leaves(seed):
    b = FBuf(); g = np.random.default_rng(seed); n = 95; a = g.uniform(0, 6.283, n); q = .78 * g.random(n) ** .55; p = np.stack([np.cos(a) * q, np.sin(a) * q * .72, g.uniform(.002, .008, n)], 1); up = nrm(UP + g.normal(0, .16, (n, 3))); L = g.uniform(.030, .052, n); t = g.uniform(0, 6.283, n); d = np.stack([np.cos(t), np.sin(t), g.uniform(-.02, .10, n)], 1); leaves(b, p, d, up, L, L * g.uniform(.82, .98, n), g.choice([CELL["birch"] if "birch" in CELL else CELL["pale"], CELL["dead_tan"], CELL["pale"]], n, p=[.25, .5, .25]), LEAF_HEART, g.uniform(-.2, .3, n), UP, .3, g.uniform(0, .3, n), .15, g.random(n), g.random(n), curl=g.uniform(-.02, .16, n)); spikes(b, p, p - d * .02 + UP * .004, .0007, CELL["dead_tan"], .2)
    for k in range(9): c, _ = disc(key_seed(seed, k), 1, .6); h = unit(g.uniform(0, 6.28)); w = path(k, [c[0] + UP * .004, c[0] + h * .02 + UP * .006, c[0] + h * .045 + UP * .004], .004, 6); limb(b, w, [.002, .0035, .0038, .0036, .003, .001], ATLAS, k, seg=5, cell=CELL["seedhead"], k_sp=3, sp=(.02, .05))
    b.deform(lambda V: np.c_[V[:, :2], np.maximum(V[:, 2], .0008)])
    return res(b, pivot="centre of the patch at ground level", view=V_(eye=.6, fill=.60), close=dict(at=(0, 0, .01), dist=.55), notes="Ninety-five small round leaves and nine catkins of the pale trees (ORRA-0173, 0179, 0679), thinly spread over 1.55 x 1.1 m with bare ground between. Small coins instead of the large brown leaves of ORRA-0198. Paving under street trees, puddle edges, steps.")

def conifer_bits(seed):
    b = FBuf(); g = np.random.default_rng(seed); p, _ = disc(seed, 12, .42, .6)
    for k in range(9):
        q, E = twig(b, key_seed(seed, k), p[k], g.uniform(0, 6.283), g.uniform(.12, .30), g.uniform(.0022, .0042), .004 * (k % 3)); t = nrm(q[-1] - q[4]); needles(b, A([q[3], q[5], q[7]] + [e[0] for e in E]), A([t, t, t] + [e[1] for e in E]), 16, .014, .0022, "needle_spruce", key_seed(seed, "n", k), along=.05, spread=1.1, shade=.25, sway=.05)
    for k, (x, y, a, L) in enumerate(((.05, -.10, .4, .085), (-.22, .12, 2.3, .075), (.26, .16, 4.0, .080), (.18, -.27, 5.2, .065), (-.12, -.25, 1.2, .090))): cone(b, (x, y, L * .19), unit(a, .06), L, key_seed(seed, "c", k))
    m = 120; w, a = disc(seed + 7, m, .5); d = ring_dirs(a * 3); spikes(b, w + UP * .001, w + d * g.uniform(.012, .018, m)[:, None] + UP * .0025, .0007, CELL["dead_brown"], .3); b.deform(lambda V: np.c_[V[:, :2], np.maximum(V[:, 2], .0006)])
    return res(b, pivot="centre of the patch at ground level", view=V_(eye=.5, fill=.52), close=dict(at=(0, 0, .02), dist=.5), notes="What the wind breaks off a spruce: nine green twigs 12 to 30 cm long, five closed cones and loose brown needles over a metre of ground. Bare sticks are in ORRA-0199, storm wood in 1199. Under ORRA-0165, 0665, 1165.")

def seep_patch(seed):
    b = FBuf(); g = np.random.default_rng(seed); zf = lambda x, y, q: .030 * (1 - q ** 2) + .016 * noise3(np.stack([np.ravel(x) * 6, np.ravel(y) * 6, 0 * np.ravel(x)], 1), 4).reshape(np.shape(x)); polar_patch(b, zf, .42, seed, MOSS, 44, 14, 2.4, (.75, .95, .3, .5), .72, .13, .05)
    for k, (x, y, n, H) in enumerate(((-.16, .08, 20, .52), (.13, .12, 14, .42), (.02, -.13, 9, .33))):
        p, a = disc(key_seed(seed, k), n, .035); f = k / 3
        for j in range(n): c = arc(p[j] + A([x, y, .01]), a[j], g.uniform(.02, .16), g.uniform(.02, .25), H * g.uniform(.7, 1.05), 5); limb(b, c, [.0024, .0023, .0020, .0016, .0006], ATLAS, key_seed(seed, k, j), seg=4, cell=CELL["reed"], k_sp=99, sp=(.12, .3), sway=(0, .8), phase=f); (seedspike(b, A([on_(c, .74), on_(c, .80), on_(c, .84)]) + unit(a[j]) * .004, .1, 14, key_seed(seed, "h", k, j), f, .006, "seedhead", .008) if j % 3 == 0 else None)
    T, D, F_ = stalks(b, seed + 3, 5, .22, (.14, .24), r=.0013); [flower(b, c[-1], nrm(d + SUN * .5), .014, 5, "petal_cream", key_seed(seed, "f", k), .28, LEAF8, .5, f) for k, (c, d, f) in enumerate(zip(T, D, F_))]; [rosette(b, key_seed(seed, "r", k), 8, .055, .032, "creeper", LEAF_HEART, (.6, 1.3), .1, .04, center=(x, y, .02), droop=.15) for k, (x, y) in enumerate(((.24, -.08), (-.26, -.10), (.08, .02)))]
    return res(b, pivot="centre of the patch at ground level; the moss rim dives 5 cm below it", view=V_(az=-62, eye=.7, fill=.60), close=dict(at=(0, 0, .12), dist=.75), notes="Young wet patch where water seeps out of a bank: a moss cushion 0.85 x 0.6 m with three clumps of rush, five small cream flowers and three seedlings. 0.55 m high. Below outfalls, at the foot of slopes, beside ORRA-0246.")
