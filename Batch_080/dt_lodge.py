"""Valve lodge at the head of the pipe bridge: battered ashlar tower with plinth, green iron collar, closed shutter and boarded door."""
from way_base import *
from cs_paint import P_GREEN
from way_tint import MAIN
from cs_iron import leaf_
from dt_garden import hew, ring
from orra_rooms import strap_hinge
from orra_core import split_len
A = np.array; S0, S1, HT = 2.70, 2.26, 4.90                              # side length at the foot and under the coping, height of the battered body
def side(z): return S0 + (S1 - S0) * z / HT
FACES = [(A([1., 0, 0]), A([0, -1., 0])), (A([0, 1., 0]), A([1., 0, 0])), (A([-1., 0, 0]), A([0, 1., 0])), (A([0, -1., 0]), A([-1., 0, 0]))]
def ashlar(b, z0, z1, wid, seed, holes=(), T=.34, lift=0., hmin=.30, hmax=.42):
    """Courses of dressed stone round a square: wid(z) = side length. holes = (face, u0, u1, z0, z1) left open."""
    g = np.random.default_rng(seed); zs = np.r_[z0, z0 + np.cumsum(split_len(z1 - z0, hmin, hmax, g))]
    cut = sorted({q for h in holes for q in h[3:5] if z0 < q < z1})
    for q in cut: i = int(np.abs(zs - q).argmin()); zs[i] = q if 0 < i < len(zs) - 1 else zs[i]
    for k, (a, c) in enumerate(zip(zs[:-1], zs[1:])):
        w = wid((a + c) / 2)
        for i, (u, n) in enumerate(FACES):
            lo, hi = (-w / 2, w / 2 - T) if k % 2 else (-w / 2 + T, w / 2); spans = [(lo, hi)]
            for f, u0, u1, h0, h1 in holes:
                if f == i and h0 < (a + c) / 2 < h1: spans = [s for p, q in spans for s in ((p, min(q, u0)), (max(p, u1), q)) if s[1] - s[0] > .05]
            for p, q in spans:
                e = np.r_[p, p + np.cumsum(split_len(q - p, .42, .82, g))] if q - p > .95 else A([p, q])
                for x0, x1 in zip(e[:-1], e[1:]): R = np.stack([u, -n, Z], 1); hew(b, (x1 - x0 - .008, T, c - a - .008), u * (x0 + x1) / 2 + n * (w / 2 - T / 2 + g.uniform(-.003, .005)) + Z * ((a + c) / 2 + lift), R, LIME, int(g.integers(1 << 30)), r=.016, amp=.005, chips=.016, grime=.55, moss=.35 * max(0, 1 - a / 1.6) + .12 * (i == 2), wet=.3 * max(0, 1 - a / .8))
def lodge(seed):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); zp = .62; HO = [(0, -.36, .36, 2.05, 3.45), (3, -.46, .46, -1., 2.12)]
    ashlar(b, -.50, zp, lambda z: S0 + .24, K("pl"), [(3, -.46, .46, -1., 2.12)], T=.46, hmin=.36, hmax=.40); ashlar(b, zp, HT, side, K("w"), HO)
    for i, (u, n) in enumerate(FACES):                                                       # splayed top of the plinth
        w = S0 + .24; R = np.stack([u, -n, Z], 1); xs = np.linspace(-w / 2, w / 2, 5)
        for x0, x1 in zip(xs[:-1], xs[1:]):
            if i == 3: q0, q1 = x0 + .004, x1 - .004; seg = [(q0, min(q1, -.46)), (max(q0, .46), q1)]; seg = [s for s in seg if s[1] - s[0] > .06]
            else: seg = [(x0 + .004, x1 - .004)]
            for p, r in seg: hew(b, (r - p, .30, .11), u * (p + r) / 2 + n * (w / 2 - .185) + Z * (zp + .035), R @ rot("x", math.radians(-28)), LIME, K("sp", i, x0, p), r=.014, amp=.004, chips=.012, moss=.5, grime=.5)
    cap = side(HT); hc = HT + .20
    for i, (u, n) in enumerate(FACES):                                                       # iron collar: channel, cover plates on the corners, bolts
        w = side(HT - .28) + .05; beam(b, u * (-w / 2 - .012) + n * (w / 2 + .010) + Z * (HT - .30), u * (w / 2 + .012) + n * (w / 2 + .010) + Z * (HT - .30), .050, .30, MAIN, K("co", i), up=Z, r=.004, step=.2, amp=.0008, grime=.6)
        for z in (HT - .455, HT - .145): beam(b, u * (-w / 2 - .055) + n * (w / 2 + .030) + Z * z, u * (w / 2 + .055) + n * (w / 2 + .030) + Z * z, .115, .018, MAIN, K("fl", i, z), up=Z, r=.003, step=.2, amp=.0006, grime=.6)
        for s in (-1, 1): beam(b, u * s * (w / 2 - .10) + n * (w / 2 + .042) + Z * (HT - .435), u * s * (w / 2 - .10) + n * (w / 2 + .042) + Z * (HT - .165), .014, .20, MAIN, K("cp", i, s), up=u, r=.003, step=.15, amp=.0005, grime=.6); [bolt(b, u * (s * (w / 2 - .10) + dx) + n * (w / 2 + .049) + Z * z, n, .014, K("bo", i, s, dx, z)) for dx in (-.06, .06) for z in (HT - .39, HT - .30, HT - .21)]
        [bolt(b, u * x + n * (w / 2 + .035) + Z * (HT - .30), n, .013, K("bm", i, x)) for x in np.linspace(-w / 2 + .42, w / 2 - .42, 5)]
        R = np.stack([u, -n, Z], 1); cw = cap + .26; [hew(b, (cw / 2 - .008, .52, .17), u * (x * cw / 4) + n * (cw / 2 - .26) + Z * (HT + .085), R, LIME, K("cs", i, x), r=.022, amp=.006, chips=.018, moss=.5, grime=.5) for x in ((-1, 1) if i % 2 == 0 else ())]
        if i % 2: hew(b, (cw - 1.04 - .008, .52, .17), n * (cw / 2 - .26) + Z * (HT + .085), R, LIME, K("cm", i), r=.022, amp=.006, chips=.018, moss=.5, grime=.5)
        e = cw / 2 - .05; a_ = math.atan2(.52, e); ln = math.hypot(e, .52); v = -n * math.cos(a_) + Z * math.sin(a_); m = np.cross(u, v); m = m if m[2] > 0 else -m; o = n * e + Z * (HT + .17); g = np.random.default_rng(K("rf", i))          # hipped roof of stone slabs, four rows
        for r_ in range(4):
            f0, f1 = r_ / 4, (r_ + 1) / 4 + .035; wa, wc = 2 * e * (1 - f0), 2 * e * (1 - min(f1, 1)); n_ = max(1, 4 - r_); xs = np.linspace(-.5, .5, n_ + 1)
            for x0, x1 in zip(xs[:-1], xs[1:]): Q = A([[x0 * wa, f0 * ln], [x1 * wa, f0 * ln], [x1 * wc, min(f1, 1) * ln], [x0 * wc, min(f1, 1) * ln]]); t = .040; h_ = .030 + g.uniform(0, .008); P0 = [o + u * q[0] + v * q[1] + m * (h_ * (1 if j < 2 else .1) + t) for j, q in enumerate(Q)]; P1 = [o + u * q[0] + v * q[1] + m * (h_ * (1 if j < 2 else .1) - .01) for j, q in enumerate(Q)]; X_ = A(P0 + P1); F = A([(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (3, 2, 6, 7), (0, 3, 7, 4), (7, 6, 5, 4)]); nn = np.cross(X_[1] - X_[0], X_[2] - X_[0]) @ m; F = F if nn > 0 else F[:, ::-1]; uv = np.stack([X_ @ u, X_ @ v], -1)[F] / TILE_M[LIME]; uv[1:5, :, 1] += (X_ @ m)[F[1:5]] / TILE_M[LIME]; q_ = Buf(); q_.add(X_, F, uv, [.1, .45, .45, g.random()], LIME); b.merge(q_)
    lathe(b, [(.0, 0), (.17, 0), (.15, .05), (.07, .09), (.06, .13), (.10, .18), (.105, .23), (.06, .285), (0, .30)], (0, 0, HT + .17 + .50), Z, 24, LIME, K("fi"), moss=.4, grime=.5)
    w = side(2.75); yf = -w / 2; bt = math.atan((S0 - S1) / 2 / HT); hew(b, (1.10, .36, .24), (0, yf + .165, 3.57), np.eye(3), LIME, K("li"), r=.018, amp=.005, chips=.016, grime=.5); hew(b, (1.00, .42, .12), (0, yf + .13, 1.985), np.eye(3), LIME, K("si"), r=.016, amp=.004, chips=.014, moss=.3, grime=.5)
    q = PBuf(); leaf_(q, .345, 1.40, K("s1")); q2 = PBuf(); leaf_(q2, .345, 1.40, K("s2")); q2.xform(np.eye(3), (.351, 0, 0)); q.merge(q2); b.merge(q.xform(np.eye(3), (-.348, yf + .085, 2.05))); beam(b, (-.355, yf + .150, 2.05), (.355, yf + .150, 2.05), .02, .02, IRON, K("x"), up=Z, r=.002, step=.2, amp=0.); block(b, (.74, .03, 1.42), (0, yf + .20, 2.75), np.eye(3), TIMBER, K("bk"), r=.002, step=.4, amp=0., grime=1.)
    [(beam(b, (s * .338, yf + .075, z), (s * .02, yf + .075, z), .006, .034, IRON, K("h", s, z), up=Z, r=.0015, step=.1, amp=.0004, grime=.7), rod(b, (s * .352, yf + .078, z - .035), (s * .352, yf + .078, z + .035), .010, IRON, K("hp", s, z), 10, grime=.7)) for s in (-1, 1) for z in (2.32, 3.16)]
    xd = -side(1.05) / 2; hew(b, (.40, 1.34, .28), (xd + .16, 0, 2.26), np.eye(3), LIME, K("dl"), r=.018, amp=.005, chips=.016, grime=.5); hew(b, (.62, 1.10, .16), (xd - .02, 0, -.075), np.eye(3), LIME, K("ds"), r=.016, amp=.004, chips=.014, moss=.3, grime=.6); q = PBuf(); n = 6; wd = .90 / n
    for i in range(n): beam(q, (wd * (i + .5) - .45, 0, .012), (wd * (i + .5) - .45, 0, 2.105), .032, wd - .004, P_GREEN, K("db", i), up=X, r=.004, amp=.0010, step=(.18, .04, .04), grime=.6)
    for z in (.34, 1.74): beam(q, (-.462, -.021, z), (.24, -.021, z), .008, .044, IRON, K("dh", z), up=Z, r=.002, step=.12, amp=.0005, grime=.75); [bolt(q, (x, -.025, z), -Y, .010, K("dn", z, x)) for x in (-.38, -.2, 0, .18)]
    lathe(q, [(0, 0), (.036, 0), (.036, .004), (.013, .010), (.012, .020), (0, .021)], (.36, -.016, 1.04), -Y, 20, IRON, K("dr"), grime=.7); ring(q, (.36, -.036, 1.00), .038, .0055, A([0, 1., .16]), IRON, K("dq")); b.merge(q.xform(rot("z", -math.pi / 2), (xd + .17, 0, 0))); block(b, (.03, .96, 2.14), (xd + .22, 0, 1.06), np.eye(3), TIMBER, K("db2"), r=.002, step=.5, amp=0., grime=1.)
    s0, s1 = S0 / 2, S1 / 2; return res(b, hulls=[[(x, y, z) for z, s in ((zp, s0), (HT, s1)) for x in (-s, s) for y in (-s, s)], box_hull(-s0 - .12, s0 + .12, -s0 - .12, s0 + .12, -.5, zp + .06), [(x, y, HT) for x in (-s1 - .13, s1 + .13) for y in (-s1 - .13, s1 + .13)] + [(0, 0, HT + .95)], box_hull(xd - .33, xd + .3, -.55, .55, -.155, .005)], pivot="middle of the tower at ground level; shutter towards -Y, door towards -X", connections=[("door", (xd, 0, 0), (-1, 0, 0)), ("lamp", (.72, -side(2.9) / 2, 2.9), (0, -1, 0)), ("pipe", (.95, -side(1.) / 2, 1.), (0, -1, 0))], view=dict(az=-128, fill=.84, eye=1.65), close=dict(at=(0, -1.2, 2.75), dist=2.3, az=-112, pitch=2), notes="Valve lodge, 2.94 x 2.94 m at the foot, 5.9 m high. Walls lean in by 0.22 m on every side. The shutter and the door are closed and do not open: there is no room inside. Beside the shutter there is room for ORRA-0756_BulkheadLamp_RoundCage and the copper wall pipes of Batch_077 (connection points 'lamp' and 'pipe'; the wall there leans back by 2.6 degrees).")
