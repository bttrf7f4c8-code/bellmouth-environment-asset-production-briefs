"""Town main on the ledge of the gorge: long straight, curves for the hollow bank and the spur, stand, thrust block, air valve.

The main is the one of Batch_023 (pipe radius 0.40, flange radius 0.52, axis 0.90 m above the ledge): same flanges, same bolt circle, same material, so its saddles, elbows, sluice valve and blank cover fit.
Lengths: 8 m, two to a hillside piece; the hollow bank needs four curves of 11.25 degrees, the spur one bend of 45 degrees between two straights."""
from go_base import *
from orra_props import lathe, rod, bolt, lobox, unit, basis, X3
from orra_fittings import BRASS
from orra_textiles import sweep
from civ_iron import GIRON
from go_land import YA, ZL
V = lambda *a: A(a, float); UP = V(0, 0, 1); PR, FR_, PZ = .40, .52, .90; RC = RO + YA; TB = 16 - (YA - RI) * math.tan(math.pi / 8) - 8.; RB = TB / math.tan(math.pi / 8)          # radius of the main in the hollow bank; tangent length and radius of the bend round the spur
def perp(d): B = basis(d); return B[:, 0], B[:, 1]
def tex_copper_pipe(out, n=512):
    """Copper tube in daily use: brown, brighter where hands and cloths pass, a little green in the dirt. 0.5 m."""
    lo, mid, fine = fbm(n, 4, 4, 5, 991), fbm(n, 16, 18, 5, 992), fbm(n, 120, 120, 2, 993); dark = sstep(-.10, .40, lo * .6 + mid * .7); vg = sstep(.22, .50, fbm(n, 9, 9, 5, 994, .65)) * .75; a = ramp(np.clip(.5 + .35 * mid + .2 * fine, 0, 1), [(0, (.420, .235, .150)), (1, (.640, .385, .260))])
    a = mix(a, col(.205, .125, .090), dark * .70); a = mix(a, col(.330, .470, .400), vg); finish(out, "CopperPipe", .5, a, mid * .12 + fine * .07 + vg * .10, .34 + .22 * dark + .30 * vg + .05 * fine, np.clip(.96 - .30 * dark - .85 * vg, 0, 1), ao_px=(2, 4))
CPIPE = register_material("M_BM_CopperPipe", .5, tex_copper_pipe)
def flange(b, c, d, r, R, seed, t=.045, n=12, br=.016, mat=MAIN, side=1, hub=True, bore=.30):
    """Flange whose sealing face is the plane through c with outward normal d. Bolt heads on the back. bore = depth of the open end; 0 = closed joint."""
    d = unit(d); c = V(*c); p = [(0 if not hub else r * .98, -t), (R - .006, -t), (R, -t + .006), (R, -.005), (R - .005, 0), *([(r * .80, 0), (r * .80, -bore), (0, -bore), (0, -bore - .01), (r * .90, -bore - .01)] if bore else [(0, 0)])]; lathe(b, p, c, d, 40 if R > .2 else 24, mat, seed, grime=.55)
    if hub: lathe(b, [(r * .99, -t - .10 * R / .52), (r + .035 * R / .52, -t - .012), (r + .05 * R / .52, -t + .002), (r * .99, -t + .002)], c, d, 40 if R > .2 else 24, mat, seed + 1, grime=.6)
    u, v = perp(d); a = (np.arange(n) + .5) * 2 * math.pi / n; rr = (r + R) / 2 + (.02 if R > .2 else .001)
    for q in a: bolt(b, c + (u * math.cos(q) + v * math.sin(q)) * rr - d * t, -d, br, key_seed(seed, int(q * 100)))
def main_pipe(b, p0, p1, seed, r=PR, mat=MAIN, rings=(), n=36):
    """Straight barrel between two flange faces, with cast rings."""
    p0, p1 = V(*p0), V(*p1); L_ = np.linalg.norm(p1 - p0); d = (p1 - p0) / L_; s = np.r_[.03, np.arange(.35, L_ - .3, .35), L_ - .03]; rf = lambda P: P; lathe(b, [(r, q) for q in s], p0, d, n, mat, seed, closed=False, grime=.45)
    for q in rings: lathe(b, [(r - .002, q - .045), (r + .012, q - .032), (r + .012, q + .032), (r - .002, q + .045)], p0, d, n, mat, seed + 3, grime=.6)
def bend(b, c, a, e, R, ang, seed, r=PR, mat=MAIN, seg=5, n=36):
    """Bend built from short cut rings like a boilermaker's elbow. c = centre of the bend, a = unit vector from c to the start, e = direction of travel at the start. Returns the end point and end direction."""
    c, a, e = V(*c), unit(a), unit(e); ax = np.cross(a, e); P = lambda q: c + (a * math.cos(q) + e * math.sin(q)) * R; D = lambda q: -a * math.sin(q) + e * math.cos(q); T = TILE_M[mat]; rg = np.random.default_rng(seed); w = np.arange(n + 1) * 2 * math.pi / n
    cut = np.linspace(0, ang, seg + 1); o = rg.random(2)
    for i in range(seg):
        q0, q1 = cut[i], cut[i + 1]; qm = (q0 + q1) / 2; dm, rm = D(qm), a * math.cos(qm) + e * math.sin(qm); cm = c + rm * R * math.cos((q1 - q0) / 2); ring_ = []
        for q in (q0, (q0 + q1) / 2, q1):             # straight cylinder of this ring cut by the radial planes
            nq = D(q); base = cm + (rm * np.cos(w)[:, None] + ax * np.sin(w)[:, None]) * r; t = ((c - base) @ nq) / (dm @ nq); ring_.append(base + dm * t[:, None])
        A = np.array(ring_); m = n + 1; nn = m * 3; I = np.arange(nn).reshape(3, m); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); uv = np.stack([np.tile(w * r, 3), np.concatenate([(A[k] - A[0]) @ dm + i * .3 for k in range(3)])], 1) / T + o; nrm = np.cross(A[0, 1] - A[0, 0], A[1, 0] - A[0, 0]); F = F if nrm @ rm > 0 else F[:, ::-1]; b.add(A.reshape(-1, 3), F, uv[F], [0, .05, .5, .35 + .3 * rg.random()], mat)
        if i: q = q0; nq = D(q); rad = a * math.cos(q) + e * math.sin(q); k_ = 1 / math.cos((q1 - q0) / 2); L_ = np.stack([P(q) + rad * r * math.cos(x) * k_ + ax * r * math.sin(x) for x in w[:-1]]); tube(b, L_, .011, mat, 6, key_seed(seed, "w", i), closed=True, grime=.8)
    return P(ang), D(ang)

def joint(b, c, d, seed, n=16):
    """Two flange plates bolted face to face."""
    flange(b, c, d, PR, FR_, seed, n=n, bore=0, br=.018); flange(b, c, -A(d, float), PR, FR_, seed + 1, n=n, bore=0, br=.018)
def rivets(b, c, d, r, n, seed, br=.007):
    u, v = perp(d)
    for q in (np.arange(n) + .5) * 2 * math.pi / n: w = u * math.cos(q) + v * math.sin(q); lathe(b, [(0, 0), (br * 1.5, 0), (br * 1.2, br * .7), (br * .6, br * 1.05), (0, br * 1.15)], V(*c) + w * (r - .001), w, 6, MAIN, seed, closed=False, grime=.7)
def seam(b, c, d, seed, w=.055):
    """Riveted lap: a band round the barrel with a row of rivet heads on both sides."""
    c, d = V(*c), unit(d); lathe(b, [(PR - .002, -w), (PR + .008, -w + .002), (PR + .008, w - .002), (PR - .002, w)], c, d, 36, MAIN, seed, grime=.65); [rivets(b, c + d * s * w * .55, d, PR + .008, 30, seed + 2) for s in (-1, 1)]
def oct_hull(p, d, r, L): u, v = perp(d); p, d = V(*p), unit(d); return [(p + d * s + (u * math.cos(q) + v * math.sin(q)) * r).tolist() for s in (0, L) for q in (np.arange(8) + .5) * math.pi / 4]
def straight8(seed):
    """8 m of main: two barrels of riveted plate; the joint in the middle is a sleeve that lets the main grow in the sun."""
    b = Buf(); d = V(1, 0, 0); flange(b, (0, 0, 0), -d, PR, FR_, 1, n=16); flange(b, (8, 0, 0), d, PR, FR_, 2, n=16); main_pipe(b, (.02, 0, 0), (3.72, 0, 0), 3); main_pipe(b, (4.1, 0, 0), (7.98, 0, 0), 4); [seam(b, (x, 0, 0), d, 10 + i) for i, x in enumerate((1.35, 2.65, 5.35, 6.65))]
    lathe(b, [(PR - .01, 3.60), (PR + .055, 3.60), (PR + .062, 3.62), (PR + .062, 4.12), (PR + .055, 4.14), (PR - .01, 4.14)], (0, 0, 0), d, 40, MAIN, 20, grime=.6)
    for x in (3.55, 4.19): lathe(b, [(PR - .004, -.022), (FR_ - .012, -.022), (FR_ - .004, -.014), (FR_ - .004, .014), (FR_ - .012, .022), (PR - .004, .022)], (x, 0, 0), d, 40, MAIN, 21, grime=.6)
    for q in (np.arange(8) + .5) * math.pi / 4: y, z = .49 * math.cos(q), .49 * math.sin(q); rod(b, (3.47, y, z), (4.27, y, z), .012, IRON, 22, 8); bolt(b, (3.528, y, z), -d, .019, 23); bolt(b, (4.212, y, z), d, .019, 24)
    return dict(buf=b, hulls=[oct_hull((0, 0, 0), d, PR + .01, 8.), oct_hull((0, 0, 0), d, FR_, .06), oct_hull((7.94, 0, 0), d, FR_, .06), oct_hull((3.5, 0, 0), d, FR_, .74)], sharp=40., module=(8, 0, 0), pivot="centre of the start flange face; the main runs along +X; axis 0.90 m above the ledge", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (8, 0, 0), (1, 0, 0))], view=dict(ring=False, az=-62, pitch=12, ground_z=-PZ, fill=.9), close=dict(at=(3.85, -.2, 0), dist=2.4, pitch=16, az=-60), notes="Long length of the town main for open ground, with riveted seams and a sleeve joint in the middle. Same flanges as MainPipe_Straight3m. Two of them cover a hillside piece of 16 m.")
def curved(seed, R, ang, side, n, note, name, joints_=()):
    b = Buf(); s = side; c = (0, s * R, 0); E, De = bend(b, c, (0, -s, 0), (1, 0, 0), R, ang, seed, seg=n); flange(b, (0, 0, 0), (-1, 0, 0), PR, FR_, 1, n=16); flange(b, E, De, PR, FR_, 2, n=16); H = []; P = lambda q: V(R * math.sin(q), s * (R - R * math.cos(q)), 0); D = lambda q: V(math.cos(q), s * math.sin(q), 0)
    for q in joints_: joint(b, P(q), D(q), 5)
    m = max(2, round(ang * R / 2)); qs = np.linspace(0, ang, m + 1)
    for q0, q1 in zip(qs[:-1], qs[1:]): H.append([(P(q) + (V(-D(q)[1], D(q)[0], 0) * math.cos(a) + UP * math.sin(a)) * PR).tolist() for q in (q0, q1) for a in (np.arange(8) + .5) * math.pi / 4])
    H += [oct_hull((0, 0, 0), (1, 0, 0), FR_, .06), oct_hull(E, -De, FR_, .06)]; mid = P(ang / 2)
    return dict(buf=b, hulls=H, sharp=40., pivot="centre of the start flange face, travel along +X; axis 0.90 m above the ledge", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", tuple(np.round(E, 4).tolist()), tuple(np.round(De, 5).tolist()))], view=dict(ring=False, az=-62 if s < 0 else -118, pitch=16, ground_z=-PZ, fill=.9), close=dict(at=tuple(mid), dist=2.6, pitch=18, az=-70), notes=note)
def curve_out(seed): return curved(seed, RC, math.pi / 16, -1, 7, "Length of the main that follows the hollow bank: 11.25 degrees to the right on a radius of 41.35 m, 8.12 m long. Four of them cover Gorge_HillsideBend45_Outer. Turned over (roll 180) it curves to the left.", "curve")
def bend45(seed): return curved(seed, RB, math.pi / 4, 1, 9, "Bend of 45 degrees round the spur on the inner bank, radius 5.98 m, built of short rings. With one 8 m length on each side it covers the two cut hillside pieces exactly. Give it a Gorge_MainPipe_ThrustBlock.", "bend", (math.pi / 8,))
def stand(seed):
    """Iron hoop on two raked legs with stone feet."""
    b = Buf(); q = np.linspace(-.5, math.pi + .5, 33); R = PR + .012; T = [(0, R * math.cos(t), R * math.sin(t)) for t in q]; N = [(0, math.cos(t), math.sin(t)) for t in q]; sweep(b, T, (1, 0, 0), N, .11, .016, GIRON, 1, k=10, power=6)
    q = np.linspace(math.pi + .62, 2 * math.pi - .62, 17); sweep(b, [(0, R * math.cos(t), R * math.sin(t)) for t in q], (1, 0, 0), [(0, math.cos(t), math.sin(t)) for t in q], .16, .022, GIRON, 2, k=10, power=6)
    for s in (-1, 1):
        for x in (-.075, .075): core.beam(b, (x, s * .455, .02), (x, s * .665, -PZ + .05), .012, .085, GIRON, 3, up=(1, 0, 0), r=.002, step=.2, amp=.0005)
        lobox(b, (.17, .022, .16), (0, s * .468, -.03), X3, GIRON, 4, .0004, .6); [bolt(b, (x, s * .480, z), (0, s, 0), .014, 5) for x in (-.045, .045) for z in (-.075, .015)]; [rod(b, (-.095, s * y, z), (.095, s * y, z), .013, IRON, 6, 8) for y, z in ((.505, -.20), (.615, -.66))]
        lobox(b, (.24, .20, .018), (0, s * .66, -PZ + .055), X3, GIRON, 7, .0004, .7); [bolt(b, (x, s * y, -PZ + .064), UP, .014, 8) for x in (-.095, .095) for y in (.59, .735)]
        stone_box(b, -.23, .23, min(s * .43, s * .89), max(s * .43, s * .89), -PZ - .34, -PZ + .047, key_seed(seed, s), WG, moss=.35)
    for x in (-.075, .075): core.beam(b, (x, -.50, -.40), (x, .50, -.40), .012, .075, GIRON, 9, up=(0, 0, 1), r=.002, step=.2, amp=.0005)
    lobox(b, (.17, .20, .030), (0, 0, -.372), X3, GIRON, 10, .0004, .6); lobox(b, (.15, .10, .05), (0, 0, -.43), X3, IRON, 11, .0005, .7)
    return dict(buf=b, hulls=[[(x, s * y, z) for x in (-.09, .09) for y, z in ((.40, .05), (.50, .05), (.60, -PZ + .05), (.72, -PZ + .05))] for s in (-1, 1)] + [box_hull(-.23, .23, min(s * .43, s * .89), max(s * .43, s * .89), -PZ - .34, -PZ + .05) for s in (-1, 1)] + [box_hull(-.09, .09, -.5, .5, -.46, -.36)], sharp=40., pivot="on the axis of the main, which runs along X; the ledge lies at z = -0.90", connections=[("pipe", (0, 0, 0), (1, 0, 0)), ("ground", (0, 0, -PZ), (0, 0, -1))], view=dict(ring=False, az=-48, pitch=10, ground_z=-PZ, fill=.85), close=dict(at=(0, .35, -.3), dist=1.7, pitch=10, az=40), notes="Iron stand that grips the main. The stone feet reach 0.34 m below the ledge, so it also stands on uneven ground. One every 2.7 m, not on a seam or flange: at 0.7, 3.0, 4.75 and 7.3 m of an 8 m length.")
def thrust(seed):
    """Stone block that holds the bend against the push of the water."""
    b = Buf(); R = RB; k = 0; g = np.random.default_rng(seed); B_ = lambda V_: np.c_[(R - V_[:, 1]) * np.sin(V_[:, 0] / R), R - (R - V_[:, 1]) * np.cos(V_[:, 0] / R), V_[:, 2]]
    zs = [-PZ - .40, -PZ - .02, -.52, -.13, .22]
    for i, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):
        w = .95 - .045 * i; ya, yb = -1.18 + .05 * i, -(PR + .055); t = -w
        while t < w - .02:
            q = min(g.uniform(.42, .72), w - t); q = w - t if w - t - q < .28 else q; k += 1; stone_box(b, t, t + q, ya, yb, z0, z1, key_seed(seed, k), WG, moss=.35); t += q
    for i, (z0, z1) in enumerate(((-PZ - .40, -PZ - .02), (-PZ - .02, -.46))):
        t = -.86
        while t < .84: q = min(g.uniform(.5, .8), .86 - t); q = .86 - t if .86 - t - q < .30 else q; k += 1; stone_box(b, t, t + q, -(PR + .055), .56, z0, z1, key_seed(seed, "f", k), WG, moss=.3); t += q
    V0 = A(box_hull(-.80, .80, -1.05, -.50, -1.2, .16)); F = A([(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); b.add(V0, F, np.stack([V0[F][..., 0] + V0[F][..., 1], V0[F][..., 2] + V0[F][..., 1]], -1), np.tile([0, 0, .6, .5], (8, 1)), "M_BM_JointGrit")
    b.deform(B_); D = lambda s: (V(math.cos(s / R), math.sin(s / R), 0), V(math.sin(s / R) * 1., -math.cos(s / R), 0))
    for s in (-.52, .52):
        t, o = D(s); c = V(R * math.sin(s / R), R - R * math.cos(s / R), 0); rr = PR + .014; q = np.linspace(-.30, math.pi / 2 + .12, 25); path = [c - o * rr * math.cos(a) + UP * rr * math.sin(a) for a in q]; nn = [-o * math.cos(a) + UP * math.sin(a) for a in q]; sweep(b, [c - o * rr * math.cos(.30) - UP * .44, *path, c + o * .62 + UP * .262], t, [-o, *nn, UP], .10, .016, IRON, 5, k=10, power=6)
        lobox(b, (.20, .13, .016), c + o * .64 + UP * .236, np.stack([o, t, UP], 1), IRON, 6, .0004, .7); [bolt(b, c + o * (.64 + e) + UP * .244, UP, .018, 7) for e in (-.05, .05)]; core.beam(b, c - o * (PR + .02) - UP * .44, c - o * (PR + .20) - UP * .44, .10, .016, IRON, 8, up=UP, r=.002, step=.2, amp=.0005); bolt(b, c - o * (PR + .13) - UP * .432, UP, .018, 9)
    cv = lambda x0, x1, y0, y1, z0, z1: B_(A(box_hull(x0, x1, y0, y1, z0, z1), float)).tolist()
    return dict(buf=b, hulls=[cv(-.95, .95, -1.18, -.455, -PZ - .4, .22), cv(-.86, .86, -.455, .56, -PZ - .4, -.46)], sharp=50., pivot="on the axis of the main at the middle of the bend, tangent along X; the bend turns to the left (+Y), the block stands outside; the ledge lies at z = -0.90", connections=[("pipe", (0, 0, 0), (1, 0, 0)), ("ground", (0, 0, -PZ), (0, 0, -1))], view=dict(ring=False, az=40, pitch=22, ground_z=-PZ, fill=.85), close=dict(at=(.3, -.5, .1), dist=2.0, pitch=26, az=50), notes="Thrust block of masonry with two iron straps for the middle of Gorge_MainPipe_Bend45. It has the same curve as the bend.")
def airvalve(seed):
    """Saddle clamp with an air valve on top and copper tubes looped over the main, as on the bridge."""
    b = Buf(); d = V(1, 0, 0)
    for x in (-.17, .17): lathe(b, [(PR - .004, -.035), (PR + .024, -.035), (PR + .024, .035), (PR - .004, .035)], (x, 0, 0), d, 40, GIRON, 1, grime=.6)
    for s in (-1, 1): [lobox(b, (.10, .07, .05), (x, s * (PR + .05), e * .034), X3, GIRON, 2, .0004, .6) for x in (-.17, .17) for e in (-1, 1)]; [rod(b, (x, s * (PR + .055), -.085), (x, s * (PR + .055), .085), .011, IRON, 3, 8) for x in (-.17, .17)]; [bolt(b, (x, s * (PR + .055), e * .059), (0, 0, e), .015, 4) for x in (-.17, .17) for e in (-1, 1)]
    a = np.linspace(math.pi / 2 - .52, math.pi / 2 + .52, 11); sweep(b, [(0, (PR + .012) * math.cos(t), (PR + .012) * math.sin(t)) for t in a], (1, 0, 0), [(0, math.cos(t), math.sin(t)) for t in a], .42, .030, GIRON, 5, k=12, power=6)
    z = PR + .02; lathe(b, [(0, 0), (.135, 0), (.135, .012), (.075, .05), (.066, .16), (.125, .165), (.125, .190), (.0, .190)], (0, 0, z), UP, 24, GIRON, 6, closed=False, grime=.5); lathe(b, [(0, .190), (.125, .190), (.125, .214), (.090, .218), (.088, .30), (.070, .345), (.030, .362), (.030, .40), (.020, .41), (0, .41)], (0, 0, z), UP, 24, BRASS, 7, closed=False, grime=.45)
    [bolt(b, (.105 * math.cos(q), .105 * math.sin(q), z + .214), UP, .009, 8) for q in (np.arange(6) + .5) * math.pi / 3]; rod(b, (0, .07, z + .26), (0, .20, z + .26), .016, BRASS, 9, 12); lathe(b, [(0, -.03), (.030, -.03), (.034, 0), (.030, .03), (0, .03)], (0, .20, z + .26), UP, 14, BRASS, 10, closed=False)
    r = PR + .055; q = np.linspace(-.35, math.pi + .35, 41)
    for i, x in enumerate((-.085, -.028, .028, .085)): rr = r + .004 * i; tube(b, [(x, rr * math.cos(q[0]) + .010, rr * math.sin(q[0]) - .30), (x, rr * math.cos(q[0]) + .004, rr * math.sin(q[0]) - .10), *[(x, rr * math.cos(t), rr * math.sin(t)) for t in q[::1]], (x, rr * math.cos(q[-1]) - .004, rr * math.sin(q[-1]) - .10), (x, rr * math.cos(q[-1]) - .010, rr * math.sin(q[-1]) - .30)], .0155, CPIPE, 12, key_seed(seed, i), grime=.35)
    for s in (-1, 1): y = s * (r * math.cos(.35) + .012); lobox(b, (.25, .024, .05), (0, y + s * .020, -.33), X3, BRASS, 11, .0004, .5); lobox(b, (.27, .055, .060), (0, y - s * .012, -.475), X3, BRASS, 12, .0004, .5); rod(b, (0, y - s * .01, -.50), (0, y - s * .01, -.74), .018, CPIPE, 13, 14); [bolt(b, (x, y + s * .032, -.33), (0, s, 0), .008, 14) for x in (-.112, .112)]
    return dict(buf=b, hulls=[box_hull(-.21, .21, -.54, .54, -.09, .09), box_hull(-.21, .21, -.30, .30, .2, .47), box_hull(-.13, .13, -.13, .22, .4, .83), *[box_hull(-.14, .14, min(s * .36, s * .50), max(s * .36, s * .50), -.75, .0) for s in (-1, 1)]], sharp=40., pivot="on the axis of the main, which runs along X; the ledge lies at z = -0.90", connections=[("pipe", (0, 0, 0), (1, 0, 0))], view=dict(ring=False, az=-46, pitch=16, ground_z=-PZ, fill=.85), close=dict(at=(0, -.1, .45), dist=1.35, pitch=20, az=-46), notes="Air valve on a clamp, with four copper tubes looped over the main like those on the long bridge. One at every high point; it covers 0.42 m of plain barrel, away from seams, flanges and stands.")
