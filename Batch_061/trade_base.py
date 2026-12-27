"""Shared by Batch_036 and Batch_059 (workshop and trades): hand tools, pots, brick rings, vises, belts and pulleys, tubs, racks, tilt bins, lamps and sheet-iron parts."""
from home_base import *
from home_base import _boat
from civ_iron import ibar, iron_wheel
import kit_tint
CAT = "Workshop and trades"
WV = dict(az=-118, eye=1.5, fill=.80)
FLOOR = "centre at floor level; the front is on -Y (Unreal: +Y)"
WALLP = "on the wall face (y = 0), room side to -Y (Unreal: +Y)"
CLAY = "M_BM_WetClay"
BROWNL = tint_instance(LEATHER, "Dark", (.62, .52, .46), False)
RAWH = tint_instance(LEATHER, "Raw", (1.75, 1.75, 1.70), False)                              # untanned hide
TK = dict(step=(.16, .06, .06), r=.006, amp=.0009, chips=.004, grime=.55)                      # workshop timber, used but sound
IP = dict(r=.0025, step=.12, amp=.0004, grime=.6)                                              # flat iron
IRF = dict(r=.005, step=.08, amp=.0008, grime=.7)                                              # cast iron blocks

# ------------------------------------------------------------------ taken from the first workshop set (Batch_012)
def shaving(b, p, seed, r=.010, w=.024, turns=2.2):
    """Curled plane shaving lying on its side."""
    g = np.random.default_rng(seed); a = np.linspace(0, turns * 2 * np.pi, int(turns * 11)); rr = r * (1 + .22 * a / (2 * np.pi)); y = g.uniform(0, 6.28); d = A([math.cos(y), math.sin(y), 0]); e = np.cross(Z, d); c = A(p, float) + Z * rr.max(); q = c + np.cos(a)[:, None] * rr[:, None] * e + np.sin(a)[:, None] * rr[:, None] * Z + (a / a[-1] * w * .7)[:, None] * d
    return sheet(b, np.stack([q - d * w / 2, q + d * w / 2], 1), OILED, seed, .0009)
def vise_screw(b, p, axis, L, r, seed, hub=.040, bar_=.24, up=Z, mat=OILED):
    """Threaded screw that enters at p and runs L outwards along axis, with hub and tommy bar at its end."""
    p, n = A(p, float), unit(axis); rod(b, p, p + n * L, r * .86, mat, seed, 18); [band(b, r * .84, q, q + .008, r * .18, seed, p, n, 18, mat) for q in np.arange(.006, L - .014, .0165)]
    lathe(b, [(0, 0), (hub * .8, 0), (hub, .008), (hub, .058), (hub * .86, .070), (hub * .4, .076), (0, .076)], p + n * L, n, 24, mat, seed, closed=False); c = p + n * (L + .034); u = unit(up); bar(b, c - u * bar_ * .60, c + u * bar_ * .40, .0095, seed + 1, mat, 10, .0, 0.); [rnd(b, [(0, 0), (.0125, 0), (.0135, .006), (.0125, .014), (0, .016)], c + u * q, mat, seed + 2, 14, axis=u * s) for q, s in ((-bar_ * .60 + .002, -1), (bar_ * .40 - .002, 1))]
POTS = dict(
    bowl=[(0, 0), (.040, 0), (.043, .007), (.041, .012), (.075, .036), (.098, .070), (.102, .078), (.098, .081), (.092, .073), (.068, .042), (0, .022)],
    jug=[(0, 0), (.045, 0), (.050, .006), (.070, .050), (.074, .085), (.060, .130), (.040, .158), (.038, .175), (.047, .195), (.043, .197), (.033, .176), (.034, .158), (.053, .128), (.067, .085), (.062, .050), (0, .012)],
    crock=[(0, 0), (.060, 0), (.065, .006), (.072, .040), (.074, .110), (.070, .135), (.076, .142), (.078, .150), (.073, .152), (.065, .142), (.063, .135), (.067, .110), (.065, .040), (0, .012)],
    cup=[(0, 0), (.028, 0), (.031, .005), (.038, .030), (.041, .062), (.043, .078), (.040, .080), (.037, .062), (.033, .030), (0, .009)],
    plate=[(0, 0), (.060, 0), (.063, .005), (.110, .018), (.113, .022), (.108, .023), (.062, .011), (0, .009)],
    bottle=[(0, 0), (.040, 0), (.045, .006), (.062, .045), (.064, .085), (.050, .125), (.022, .160), (.016, .185), (.020, .215), (.024, .221), (.020, .224), (.011, .213), (.009, .185), (0, .170)])
def pot(b, kind, c, s, seed, mat=CLAY, n=26, R=None):
    g = np.random.default_rng(seed); p = A(POTS[kind]) * s * A([g.uniform(.95, 1.05), g.uniform(.95, 1.05)]); q = PBuf(); rnd(q, [tuple(v) for v in p], (0, 0, 0), mat, seed, n)
    if kind in ("jug", "cup"): r0, z0, z1 = (.060, .115, .190) if kind == "jug" else (.039, .024, .064); t = np.linspace(0, 1, 11); d = .040 if kind == "jug" else .026; x = (r0 + d * np.sin(np.pi * t)) * s; tube(q, np.stack([x - .008 * s * (1 - t) * (kind == "jug") - .016 * s * t * (kind == "jug"), 0 * t, (z0 + (z1 - z0) * t) * s], 1), np.interp(t, [0, .5, 1], [.0085, .0062, .0075]) * s, mat, 9, seed + 1)
    return b.merge(q.xform((np.eye(3) if R is None else R) @ rot("z", g.uniform(0, 6.28)), A(c, float)))

def ring_bricks(b, R, z0, z1, seed, holes=(), depth=.10, size=.225, h=.071, out=0., mat=BRICK, sector=None, mortar=GRIT):
    """Brick courses round a cylinder. holes: (angle, half width in metres as a function of height); sector limits the angles."""
    g = np.random.default_rng(seed); rows = max(1, int(round((z1 - z0) / h))); h = (z1 - z0) / rows; S, P, Q = [], [], []; a_lo, a_hi = sector or (0., 2 * np.pi)
    for k in range(rows):
        z = z0 + (k + .5) * h; cut = sorted([(c - w(z) / R, c + w(z) / R) for c, w in holes if w(z) > 0]); run, a = [], a_lo
        for c0, c1 in cut: run.append((a, c0)); a = c1
        run.append((a, a_hi)); n = max(3, int(round((a_hi - a_lo) * R / size))); st = (a_hi - a_lo) / n
        for r0, r1 in run:
            if r1 - r0 < .02: continue
            e = [r0] + [q for q in a_lo + st * (np.arange(-1, n + 2) + .5 * (k % 2)) if r0 + .28 * st < q < r1 - .28 * st] + [r1]
            for u, v in zip(e[:-1], e[1:]): m = (u + v) / 2; rr = R + out + g.uniform(-.003, .003) - depth / 2; er = A([math.cos(m), math.sin(m), 0]); S.append(((v - u) * R - .009, h - .009, depth)); P.append(er * rr + Z * z); Q.append(np.stack([np.cross(Z, er), Z, er], 1))
            m = max(2, int((r1 - r0) / .26)); t = np.linspace(r0 + (.012 / R if r0 != a_lo or sector else 0), r1 - (.012 / R if r1 != a_hi or sector else 0), m + 1); jt = min(.064, depth - .030); rm = R + out - (.042 if depth > .09 else depth / 2); G = np.stack([np.stack([rm * np.cos(t), rm * np.sin(t), 0 * t + zz], 1) for zz in (z - h / 2, z + h / 2)], 1); slab_grid(b, G, jt, mortar, key_seed(seed, "m", k, r0), grime=.5)
    return lobox(b, A(S), A(P), A(Q), mat, seed, .0022, .55)
def grommet(b, p, n, seed, R=.017): return loop(b, p, R, .0045, n, BRASS, seed, 20, 7)
def spool(b, c, dye, s, seed, axis=Z, full=1.):
    q = PBuf(); rnd(q, [(0, 0), (.020, 0), (.0215, .002), (.0215, .005), (.013, .008), (.0085, .010), (.0085, .052), (.013, .054), (.0215, .057), (.0215, .060), (.020, .062), (0, .062)], (0, 0, 0), OILED, seed, 24)
    if full: r = .0085 + .0125 * full; yarn(q, [(.006, .0095), (r * .92, .0095), (r, .014), (r * 1.02, .031), (r, .048), (r * .92, .0525), (.006, .0525)], (0, 0, 0), dye, seed + 1, 24)
    return b.merge(PBuf.xform(q, basis(axis) * s, A(c, float)))
def g_clamp(b, seed, jaw, depth=.085): prism(b, [(-.016, -.020), (depth + .018, -.020), (depth + .018, -.002), (0, -.002), (0, jaw + .034), (depth + .018, jaw + .034), (depth + .018, jaw + .056), (-.016, jaw + .056)][:4] + [(0, .0), (-.016, .0)], (Y * -.009, np.stack([X, Z, -Y], 1)), .018, IRON, seed); beam(b, (-.008, 0, -.004), (-.008, 0, jaw + .040), .018, .017, IRON, seed, up=X, **IK); beam(b, (-.016, 0, jaw + .045), (depth + .018, 0, jaw + .045), .018, .022, IRON, seed + 1, **IK); c = A([depth, 0, 0]); rod(b, c + Z * (jaw + .006), c + Z * (jaw + .125), .0070, IRON, seed, 12); lathe(b, [(0, 0), (.014, 0), (.014, .005), (.008, .012), (0, .012)], c + Z * jaw, n=16, mat=IRON, seed=seed, closed=False); bar(b, c + A([-.045, .012, jaw + .118]), c + A([.045, -.012, jaw + .118]), .0038, seed, IRON, 8, 0., 0.); lathe(b, [(0, 0), (.013, 0), (.013, .006), (0, .006)], c - Z * .006, n=16, mat=IRON, seed=seed, closed=False)
def bench_vise(b, p, seed, yaw=0., s=1.):
    """Iron bench vise on a round foot, jaws open 6 cm along -Y, top of the jaws .178 above the foot."""
    v = PBuf(); K = dict(r=.006, step=.06, amp=.0010, grime=.75)                              # iron bench vise, jaws open 6 cm along -Y
    rnd(v, [(0, 0), (.088, 0), (.092, .006), (.090, .018), (.060, .026), (.050, .052), (0, .052)], (0, 0, 0), IRON, seed, 30); [bolt(v, (.072 * math.cos(a), .072 * math.sin(a), .019), Z, .010, seed) for a in (.8, 2.35, 3.95, 5.5)]; block(v, (.074, .150, .070), (0, .025, .085), mat=IRON, seed=seed, **K); prism(v, [(-.075, .10), (.075, .10), (.095, .150), (.095, .178), (-.095, .178), (-.095, .150)], (A([0, -.052, 0]), np.stack([X, Z, -Y], 1)), .048, IRON, seed, grime=.8); prism(v, [(-.072, .088), (.072, .088), (.095, .150), (.095, .178), (-.095, .178), (-.095, .150)], (A([0, -.158, 0]), np.stack([X, Z, -Y], 1)), .044, IRON, seed + 1, grime=.8)
    [block(v, (.176, .010, .030), (0, y, .162), mat=BRASS, seed=seed, r=.002, step=.06, amp=.0004, grime=.5) for y in (-.0565, -.1095)]; block(v, (.050, .235, .046), (0, -.080, .080), mat=IRON, seed=seed + 2, **K); block(v, (.090, .060, .016), (0, .062, .127), mat=IRON, seed=seed + 3, **K); rod(v, (0, -.196, .080), (0, -.245, .080), .0135, IRON, seed, 16); [band(v, .0128, q, q + .004, .0024, seed, (0, -.196, .080), -Y, 16) for q in np.arange(.004, .036, .008)]; lathe(v, [(0, 0), (.020, 0), (.023, .006), (.023, .030), (.018, .038), (0, .039)], (0, -.240, .080), -Y, 22, IRON, seed, closed=False); c = A([0, -.258, .080]); d = unit([.86, 0, .5]); rod(v, c - d * .125, c + d * .085, .0065, IRON, seed, 10); [blob(v, c + d * q, (.0115, .0115, .0115), IRON, seed, 2, .02) for q in (-.125, .085)]
    return b.merge(v.xform(rot("z", yaw) * s, A(p, float)))

# ------------------------------------------------------------------ larger hand tools, lying along +X, up = +Z
def flat_iron(b, pts, t, mat, seed): return prism(b, pts, (A([0, 0, t / 2]), X3), t, mat, seed, grime=.6)
def t_axe(b, seed, L=.62, w=.105):
    """Axe: curved ash handle, wedge head with a bright edge."""
    q = path(seed, [(0, 0, 0), (L * .2, .010, 0), (L * .6, -.006, 0), (L, 0, 0)], 0, 13); sweep(b, q, Y, Z, np.interp(np.linspace(0, 1, 13), [0, .07, .16, .8, 1], [.046, .044, .032, .036, .046]), .023, OILED, seed); x = L - .035
    s = np.linspace(-.035, .155, 9); h = np.interp(s, [-.035, .02, .07, .155], [.050, .050, .058, w]); th = np.interp(s, [-.035, .02, .155], [.034, .034, .003]); sweep(b, np.stack([0 * s + x, s, 0 * s], 1), X, Z, h, th, IRON, seed + 1, 10, 6., .7); return b
def t_adze(b, seed, L=.70):
    q = path(seed, [(0, 0, 0), (L * .3, .018, 0), (L * .75, -.012, 0), (L, 0, 0)], 0, 13); sweep(b, q, Y, Z, np.interp(np.linspace(0, 1, 13), [0, .1, .8, 1], [.040, .032, .036, .044]), .026, OILED, seed); a = np.linspace(0, .62, 9); c = np.stack([L - .02 - .26 * (1 - np.cos(a)), .02 + .26 * np.sin(a) * 1.05, 0 * a], 1); sweep(b, c, Z, nrm_rows(np.cross(Z, np.gradient(c, axis=0))), np.interp(a, [0, .12, .62], [.034, .040, .078]), np.interp(a, [0, .12, .62], [.026, .012, .003]), IRON, seed + 1, 10, 6., .7); block(b, (.046, .060, .034), (L - .02, -.010, 0), mat=IRON, seed=seed, **IRF); return b
def t_auger(b, seed, L=.42, r=.013):
    """T-handled auger; the twist is a real spiral."""
    tube(b, [(0, -.165, 0), (0, -.06, 0), (0, .06, 0), (0, .165, 0)], A([.013, .019, .019, .013]), OILED, 12, seed); rod(b, (0, 0, 0), (L * .52, 0, 0), .0062, IRON, seed, 10); a = np.linspace(0, 2 * np.pi * 5, 66); x = L * .50 + (L * .47) * a / a[-1]
    rod(b, (L * .5, 0, 0), (L * .985, 0, 0), .0045, IRON, seed, 8); [tube(b, np.stack([x, r * .62 * np.cos(a + p), r * .62 * np.sin(a + p)], 1), r * .36, IRON, 6, seed + int(p)) for p in (0, np.pi)]; tube(b, [(L * .97, 0, 0), (L, 0, 0), (L + .014, 0, 0)], A([.005, .003, .0008]), IRON, 7, seed); return b
def t_drawknife(b, seed, W=.25):
    """Two-handled knife, blade along X, handles towards -Y."""
    prism(b, [(-W / 2, -.016), (W / 2, -.016), (W / 2, .018), (-W / 2, .018)], (A([0, 0, .002]), X3), .004, IRON, seed, grime=.5)
    for s in (-1, 1): tube(b, [(s * (W / 2 - .01), .0, 0), (s * (W / 2 + .018), -.004, 0), (s * (W / 2 + .026), -.030, 0)], .0048, IRON, 8, seed); rnd(b, [(0, 0), (.011, 0), (.0125, .012), (.0155, .050), (.0125, .085), (.009, .094), (0, .095)], (s * (W / 2 + .026), -.024, 0), OILED, seed + s, 14, axis=-Y, along=True)
    return b
def t_longsaw(b, seed, L=1.50, H=.135):
    """Two-man crosscut saw: curved toothed edge, an upright grip at both ends."""
    n = 46; x = np.linspace(0, L, 2 * n + 1); belly = .028 * (1 - (2 * x / L - 1) ** 2); z0 = -H / 2 - belly + .016 * (np.arange(2 * n + 1) % 2); z1 = H / 2 - .030 * (2 * x / L - 1) ** 2; G = np.stack([np.stack([x, z, 0 * x], 1) for z in (z0, z0 + .020, (z0 + z1) / 2, z1)], 1); sheet(b, G, IRON, seed, .0022, grime=.6)
    for s, e in ((-1, .018), (1, L - .018)): rnd(b, [(0, 0), (.013, .002), (.0145, .03), (.017, .10), (.0155, .19), (.0125, .235), (0, .24)], (e, -.040, 0), OILED, seed + s, 16, axis=Y, along=True); band(b, .0150, .012, .030, .002, seed, (e, -.040, 0), Y, 16)
    return b
def t_bowsaw(b, seed, L=.60):
    [sweep(b, path(seed, [(x, -.11, 0), (x + s * .012, .02, 0), (x - s * .004, .20, 0), (x + s * .012, .235, 0)], 0, 12), X, Z, .030, .020, OILED, seed + s) for x, s in ((.02, -1), (L - .02, 1))]; beam(b, (.03, .055, 0), (L - .03, .055, 0), .024, .018, OILED, seed + 3, **OK)
    n = 60; x = np.linspace(.01, L - .01, 2 * n + 1); sheet(b, np.stack([np.stack([x, -.106 + 0 * x, 0 * x], 1), np.stack([x, -.122 - .005 * (np.arange(2 * n + 1) % 2), 0 * x], 1)], 1)[:, ::-1], IRON, seed, .0012); [tube(b, [(.022, .222 + o, o), (L / 2, .216 - o, -o), (L - .022, .222 + o, o)], .0028, ROPE, 6, seed + int(o * 1e4)) for o in (-.004, .004)]; beam(b, (L / 2, .225, 0), (L / 2, .050, .016), .014, .006, OILED, seed + 5, **OK); return b
def t_caliper(b, seed, R=.10):
    for s in (-1, 1): a = np.linspace(.0, 2.75, 22); c = np.stack([R * 1.15 - R * np.cos(a) * 1.15, s * R * .82 * np.sin(a), 0 * a + s * .0016], 1); sweep(b, c, Z, nrm_rows(np.cross(Z, np.gradient(c, axis=0))), .003, np.interp(a, [0, .6, 2.75], [.016, .015, .005]), IRON, seed + s, 8, 5., .6)
    rnd(b, [(0, -.006), (.010, -.006), (.010, .006), (0, .007)], (0, 0, 0), BRASS, seed, 16); return b
def t_spokeshave(b, seed): sweep(b, path(seed, [(-.125, 0, 0), (-.06, .006, 0), (0, 0, 0), (.06, .006, 0), (.125, 0, 0)], 0, 17), Y, Z, np.interp(np.linspace(-1, 1, 17), [-1, -.8, -.35, 0, .35, .8, 1], [.020, .026, .022, .040, .022, .026, .020]), np.interp(np.linspace(-1, 1, 17), [-1, 0, 1], [.018, .022, .018]), OILED, seed); beam(b, (-.03, -.016, .010), (.03, -.016, .010), .020, .003, IRON, seed, **IP); return b
def t_brush(b, seed, L=.21, w=.045):
    tube(b, [(0, 0, 0), (L * .3, 0, 0), (L * .55, 0, 0), (L * .62, 0, 0)], A([.007, .010, .008, .012]), OILED, 12, seed); beam(b, (L * .60, 0, 0), (L * .72, 0, 0), w, .016, BRASS, seed, **IP); beam(b, (L * .72, 0, 0), (L, 0, 0), w * .94, .013, STRAW, seed + 1, r=.004, step=.03, amp=.002, chips=0., grime=.3); return b

# ------------------------------------------------------------------ joinery, tubs, bins
def leg4(b, hx, hy, z1, w, seed, inset=0., mat=OILED, K=None): [beam(b, (s * (hx - inset), k * (hy - inset), 0), (s * (hx - inset), k * (hy - inset), z1), w, w, mat, key_seed(seed, "lg", s, k), up=X, **(K or TK)) for s in (-1, 1) for k in (-1, 1)]
def stave_tub(b, c, R0, R1, H, n, seed, mat=OILED, t=.022, hoops=(.12, .80)):
    """Open tub of n staves, wider at the top, with iron hoops and a floor."""
    c = A(c, float); a = (np.arange(n) + .5) * 2 * np.pi / n
    for i, q in enumerate(a): d = A([math.cos(q), math.sin(q), 0]); up = A([-d[1], d[0], 0]); p0, p1 = c + d * (R0 - t / 2), c + d * (R1 - t / 2) + Z * H; q_ = PBuf(); beam(q_, p0, p1, t, 2 * math.pi * (R1 - t / 2) / n - .0015, mat, key_seed(seed, i), up=up, **{**OK, "step": (.12, .03, .03), "r": .003}); V = None; q_.deform(lambda V: V - (up * ((V - c) @ up)[:, None]) * (1 - np.interp((V - c)[:, 2] / H, [0, 1], [R0 / R1, 1.]))[:, None]); b.merge(q_)
    rnd(b, [(0, .025), (R0 - t * .7, .025), (R0 - t * .7 + (R1 - R0) * .045, .045), (0, .045)], c, mat, seed + 1, 36, along=False)
    for h in hoops: r = R0 + (R1 - R0) * h; lathe(b, [(r - .004, H * h - .015), (r + (R1 - R0) * .03 + .0032, H * h - .015), (r + (R1 - R0) * .06 + .0032, H * h + .015), (r - .004, H * h + .015)], c, n=48, mat=IRON, seed=key_seed(seed, "h", h), grime=.7)
    return b
def tilt_bin(b, fr, w, h, d, seed, a=.0, mat=OILED, fill=None, label=True):
    """Wooden bin that tips forward round its lower front edge by angle a; frame: u right, v up, w outwards, origin = lower left of the front."""
    q = PBuf(); K = {**OK, "r": .003}; t = .012                                                   # local: X = u, Y = v, Z = w
    beam(q, (0, h / 2, -t / 2), (w, h / 2, -t / 2), t, h, mat, seed, up=Y, **K); sl = .55
    for x in (t / 2, w - t / 2): slab(q, [(-.004, .004), (-d, .004), (-d * .92, h * sl), (-.004, h - .010)], (A([x + t / 2 * 1., 0, 0]), np.stack([Z, Y, -X], 1) * A([1, 1, 1])), t, mat, key_seed(seed, "s", x), r=.002)
    beam(q, (t, .012, -d / 2), (w - t, .012, -d / 2), d - .006, .010, mat, seed + 2, up=Y, **K); beam(q, (t, h * sl / 2, -d + .010), (w - t, h * sl / 2, -d + .010), .010, h * sl, mat, seed + 3, up=Y, **K)
    if label: e = .0008; beam(q, (w / 2 - .022, h * .62, e), (w / 2 + .022, h * .62, e), .0016, .026, BRASS, seed, up=Y, **IP); beam(q, (w / 2 - .018, h * .62, e * 2.4), (w / 2 + .018, h * .62, e * 2.4), .0008, .018, PAPER, seed + 1, up=Y, r=.0002, step=9, amp=0., grime=.2); rnd(q, [(0, 0), (.006, 0), (.005, .006), (.009, .011), (.008, .016), (0, .018)], (w / 2, h * .28, 0), BRASS, seed, 14, axis=Z)
    if fill:
        g = np.random.default_rng(seed); [rod(q, p, p + unit([g.uniform(-1, 1), g.uniform(-.25, .25), g.uniform(-1, 1)]) * fill[1], fill[2], fill[0], seed + i, 6) for i, p in enumerate(np.stack([g.uniform(.03, w - .03, fill[3]), h * .30 + g.uniform(0, h * .18, fill[3]), -g.uniform(.03, d - .03, fill[3])], 1))]; beam(q, (t, h * .20, -d / 2), (w - t, h * .20, -d / 2), d - .03, h * .24, fill[0], seed + 9, up=Y, r=.004, step=.03, amp=.004, chips=0., grime=.8)
    M = rot("x", a); O, R = A(fr[0], float), A(fr[1], float); return b.merge(q.xform(R @ M, O))
def castor(b, p, seed, r=.045, yaw=0.):
    q = PBuf(); iron_wheel(q, (0, .020, r), r, .024, seed, 5, X, IRON, .012, .004); [beam(q, (s * .020, .020, r - .006), (s * .020, .004, 2 * r + .012), .026, .004, IRON, seed + s, up=X, **IP) for s in (-1, 1)]; beam(q, (-.030, .0, 2 * r + .014), (.030, .0, 2 * r + .014), .056, .005, IRON, seed, **IP); rod(q, (-.026, .020, r), (.026, .020, r), .005, IRON, seed, 10); return b.merge(q.xform(rot("z", yaw), A(p, float)))
def zs_nails(b, P, n, seed, r=.004, mat=BRASS): return nails(b, P, n, r, seed, mat)

# ------------------------------------------------------------------ belts, pulleys, shafts
def pulley(b, c, axis, R, w, seed, mat=GIRON, spokes=5, bore=.020):
    """Flat belt pulley with a crowned rim."""
    q = PBuf(); lathe(q, [(R - .012, -w / 2), (R - .002, -w / 2), (R + .002, 0), (R - .002, w / 2), (R - .012, w / 2)], (0, 0, 0), Z, 44, mat, seed, grime=.6); lathe(q, [(0, -w * .55), (bore * 1.9, -w * .55), (bore * 1.9, w * .55), (0, w * .55)], (0, 0, 0), Z, 20, mat, seed, closed=False, grime=.7)
    for i in range(spokes): a = i * 2 * np.pi / spokes; d = A([math.cos(a), math.sin(a), 0]); sweep(q, np.stack([d * u for u in np.linspace(bore * 1.4, R - .006, 5)]), np.cross(Z, d), Z, np.linspace(.030, .020, 5) * min(1., R / .14), .010, mat, key_seed(seed, i), 10, 2.4, .6)
    return b.merge(q.xform(basis(unit(axis)), A(c, float)))
def belt(b, c0, R0, c1, R1, axis, w, seed, t=.005, mat=None, crossed=False):
    """Open flat belt round two pulleys on parallel shafts."""
    B = basis(unit(axis)); f = lambda c: (B.T @ A(c, float)); p, q = f(c0), f(c1); d = (q - p)[:2]; D = np.linalg.norm(d); a0 = math.atan2(d[1], d[0]); be = math.asin((R0 - R1) / D); r0, r1 = R0 + t / 2 + .0015, R1 + t / 2 + .0015
    A0 = np.linspace(a0 + np.pi / 2 - be, a0 + 3 * np.pi / 2 + be, 19); A1 = np.linspace(a0 - np.pi / 2 + be, a0 + np.pi / 2 - be, 19); P = np.vstack([np.stack([p[0] + r0 * np.cos(A0), p[1] + r0 * np.sin(A0)], 1), np.stack([q[0] + r1 * np.cos(A1), q[1] + r1 * np.sin(A1)], 1)]); P = np.vstack([P, P[:1]]); zc = (p[2] + q[2]) / 2
    G = np.stack([np.c_[P, np.full(len(P), zc + s * w / 2)] for s in (1, 0, -1)], 1) @ B.T; return slab_grid(b, G, t, mat or BROWNL, seed, grime=.5)
def bearing(b, c, axis, seed, s=1., mat=GIRON):
    """Pillow block, foot 45 mm below the shaft axis."""
    q = PBuf(); block(q, (.060 * s, .150 * s, .016 * s), (0, 0, -.037 * s), mat=mat, seed=seed, **IRF); rnd(q, [(0, -.026 * s), (.036 * s, -.026 * s), (.038 * s, -.022 * s), (.038 * s, .022 * s), (.036 * s, .026 * s), (0, .026 * s)], (0, 0, 0), mat, seed, 24, axis=X, grime=.6); block(q, (.046 * s, .062 * s, .034 * s), (0, 0, -.020 * s), mat=mat, seed=seed + 1, **IRF); [bolt(q, (0, k * .058 * s, -.029 * s), Z, .009 * s, seed) for k in (-1, 1)]; rnd(q, [(0, 0), (.007 * s, 0), (.009 * s, .010 * s), (.005 * s, .018 * s), (0, .019 * s)], (0, 0, .035 * s), BRASS, seed, 14)
    d = unit(axis); return b.merge(q.xform(np.stack([d, np.cross(Z, d), Z], 1), A(c, float)))

# ------------------------------------------------------------------ sheet iron, lamps
def riv_line(b, p0, p1, n, seed, step=.06, r=.0055, mat=GIRON): p0, p1 = A(p0, float), A(p1, float); m = max(2, int(round(np.linalg.norm(p1 - p0) / step)) + 1); return nails(b, p0 + (p1 - p0) * np.linspace(0, 1, m)[:, None], unit(n), r, seed, mat)
def frustum(b, z0, a0, c0, z1, a1, c1, t, mat, seed, c=(0, 0), nu=5):
    """Four sheet sides between two rectangles (half sizes a along X, c along Y), open above and below."""
    x, y = c
    for i, (e, n) in enumerate(((X, -Y), (Y, X), (-X, Y), (-Y, -X))):
        f = lambda a_, c_, u, zz: A([x, y, zz]) + n * (c_ if i % 2 == 0 else a_) + e * u * (a_ if i % 2 == 0 else c_)
        G = A([[f(a0 + (a1 - a0) * v, c0 + (c1 - c0) * v, u, z0 + (z1 - z0) * v) for v in np.linspace(0, 1, 4)] for u in np.linspace(-1, 1, nu)]); slab_grid(b, G, t, mat, key_seed(seed, i), grime=.55)
    return b
def shade(b, c, d, R, H, seed, mat=GIRON, inner=CREAM, bulb=True):
    """Enamelled lamp shade: hangs from c along d, coloured outside, cream inside, glowing bulb."""
    c, d = A(c, float), unit(d); P = [(.020, 0), (.024, .004), (.026, .036), (R * .42, .052 + H * .08), (R * .74, .052 + H * .34), (R * .94, .052 + H * .72), (R, .052 + H)]; P = path(0, [(p[0], 0, p[1]) for p in P], 0, 22)[:, [0, 2]]; n = np.gradient(P, axis=0); n = np.stack([n[:, 1], -n[:, 0]], 1); n /= np.linalg.norm(n, axis=1)[:, None]; Q = P - n * .0022
    lathe(b, [tuple(p) for p in P] + [tuple(p) for p in Q[::-1]], c, d, 44, mat, seed, closed=True, grime=.3); q = Q[6:] - n[6:] * .0006; lathe(b, [tuple(p) for p in Q[6:] + n[6:] * .0004] + [tuple(p) for p in q[::-1]], c, d, 44, inner, seed + 1, closed=True, grime=.2)
    lathe(b, [(0, -.004), (.018, -.004), (.021, .0), (.021, .030), (0, .030)], c, d, 20, BRASS, seed, closed=False)
    if bulb: lathe(b, [(0, .028), (.013, .028), (.014, .050), (0, .052)], c, d, 16, BRASS, seed, closed=False); lathe(b, [(0, .050), (.011, .050), (.015, .062), (.027, .086), (.030, .104), (.023, .122), (.010, .131), (0, .132)], c, d, 24, GLOW, seed, closed=False)
    return b
def ware(b, x0, x1, y, z, kind, s, dx, seed, mat=CLAY, jit=.006, n=26):
    """Row of pots on a board."""
    g = np.random.default_rng(seed); m = max(1, int((x1 - x0) / dx)); [pot(b, kind, (x0 + (i + .5) * (x1 - x0) / m + g.normal(0, jit), y + g.normal(0, jit), z), s * g.uniform(.95, 1.05), key_seed(seed, i), mat, n) for i in range(m)]; return b

# ------------------------------------------------------------------ padded forms
def torso(b, zb, k, seed, mat, z0=0., z1=.81, caps=True, off=0., n=44, cut=None, neck=True):
    """Padded torso (the form of ORRA-0333), scaled by k; off grows it outwards, cut(theta, z) drops faces for open garments."""
    T = [(0, .155, .112, 0), (.05, .176, .124, 0), (.14, .186, .128, .006), (.23, .166, .114, .004), (.31, .138, .097, 0), (.36, .133, .094, -.002), (.44, .146, .104, -.006), (.52, .163, .117, -.012), (.58, .172, .118, -.010), (.63, .179, .106, -.002), (.665, .180, .090, .006), (.692, .164, .075, .012), (.710, .128, .066, .014), (.724, .090, .060, .012), (.740, .066, .056, .006), (.770, .058, .055, 0), (.810, .056, .055, -.004)]
    q = A(T); zz = np.unique(np.round(np.r_[np.linspace(z0, z1, 40), q[(q[:, 0] >= z0) & (q[:, 0] <= z1), 0]], 4)); f = lambda i: np.convolve(np.pad(np.interp(zz, q[:, 0], q[:, i]), 2, mode="edge"), np.ones(5) / 5, "valid"); rx, ry, oy = f(1), f(2), f(3); pw = 2 / 2.25
    pt = lambda i, t, o=0.: np.stack([k * (rx[i] + o) * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** pw, k * (oy[i] + (ry[i] + o) * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** pw), 0 * t + zb + k * zz[i]], -1); return zz, pt
