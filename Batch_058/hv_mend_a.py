"""Old rooms kept going, ORRA-2801 to 2810: beds, bedding, wardrobe, chest, table and seats that have been repaired more than once."""
from hv_base import *
from hv_soft_a import garment
from hv_used_a import thrown
from orra_cargo import rrect
from sf_base import scarf, strap, IP
from mathutils.bvhtree import BVHTree

# ---------------------------------------------------------------- shared
def skin_of(q, fr=((0, 0, 0), np.eye(3)), far=3.):
    """Surface of the finished buffer q seen along the frame's normal: point and normal at (u, v), so that patches lie on what is really there."""
    V = np.concatenate(q.V); T = [tuple(int(i) for i in f if i >= 0) for F in q.F for f in F]; tree = BVHTree.FromPolygons([tuple(v) for v in V], T); O, R = A(fr[0], float), A(fr[1], float)
    def hit(u, v):
        p, n, _, _ = tree.ray_cast(tuple(O + R @ A([u, v, far])), tuple(-R[:, 2]), 4 * far)
        if p is None: raise ValueError(f"nothing to sew on at {u:.3f}, {v:.3f}")
        return A(p), A(n)
    return (lambda u, v: hit(u, v)[0]), (lambda u, v: hit(u, v)[1])
def soft_nrm(nrm, e=.012):
    """Normal averaged over a small neighbourhood (cloth under a patch is smoother than its mesh)."""
    return lambda u, v: unit(sum(nrm(u + a, v + c) for a, c in ((0, 0), (e, 0), (-e, 0), (0, e), (0, -e))))
def lash(b, p0, p1, hx, hy, r, seed, mat=ROPE, u=X, rc=.005):
    """Cord wound tightly round a post of half section hx, hy (hx along u) from p0 to p1, tucked under itself at the end."""
    p0, p1 = A(p0, float), A(p1, float); L = float(np.linalg.norm(p1 - p0)); ax = (p1 - p0) / L; e = unit(A(u, float) - ax * (A(u, float) @ ax)); f = np.cross(ax, e); P, _ = rrect(hx + r * .95, hy + r * .95, rc + r, 4); n = len(P); turns = max(2, int(L / (r * 2.02))); k = np.arange(turns * n + 1); Q = P[k % n]
    tube(b, p0 + ax * (k / (turns * n) * L)[:, None] + Q[:, :1] * e + Q[:, 1:] * f, r, mat, 5, seed); c = (p0 + p1) / 2 + e * (hx + r * 1.9); return tube(b, [c - ax * L * .46, c - ax * L * .2 + f * r, c + ax * L * .2 - f * r, c + ax * L * .46], r * .9, mat, 5, seed + 1)
def darn(b, fn, nrm, u, v, du, dv, seed, mat, n=9, r=.0013):
    """Darned hole: threads one way, threads the other way woven over and under them."""
    g = np.random.default_rng(seed); us, vs = u + np.linspace(-du, du, n), v + np.linspace(-dv, dv, n)
    for ax, (S1, S2) in enumerate(((us, vs), (vs, us))):
        for i, a in enumerate(S1):
            j = g.uniform(-.004, .004, 2); t = np.linspace(-.5, n - .5, 2 * n + 1); w = np.interp(t, np.arange(n), S2, left=S2[0] - j[0] - .003, right=S2[-1] + j[1] + .003); P = []
            for k, q in zip(t, w): x, y = (a, q) if ax == 0 else (q, a); P.append(fn(x, y) + nrm(x, y) * (r * .9 + r * .75 * math.cos(np.pi * (k + i + ax))))
            tube(b, P, r, mat, 5, key_seed(seed, ax, i))
    return b
def rope_drawer(b, fr, u0, u1, v0, v1, mat, seed, open_=0., style=WJ, loops=2, fill=None):
    """Plank drawer front with loops of rope for handles, knotted behind; open_ pulls it out and shows its box."""
    O, R = A(fr[0], float) + A(fr[1], float)[:, 2] * open_, A(fr[1], float); P = lambda u, v, w=0.: O + R @ A([u, v, w]); ex, n = R[:, 0], R[:, 2]; vm = (v0 + v1) / 2; w = u1 - u0; beam(b, P(u0, vm, .001), P(u1, vm, .001), .024, v1 - v0, mat, seed, **style)
    for i, u in enumerate(np.linspace(u0 + w * .24, u1 - w * .24, loops)): tube(b, path(key_seed(seed, "rp", i), [P(u - .038, vm + .012, .006), P(u - .040, vm + .010, .024), P(u - .030, vm - .020, .034), P(u, vm - .036, .036), P(u + .030, vm - .020, .034), P(u + .040, vm + .010, .024), P(u + .038, vm + .012, .006)], .0008, 24), .0058, ROPE, 8, key_seed(seed, "r", i)); [rnd(b, [(.0068, 0), (.0110, 0), (.0110, .0022), (.0068, .0022)], P(u + s * .039, vm + .011, .0125), IRON, key_seed(seed, "w", i, s), 14, axis=n) for s in (-1, 1)]
    if open_ > 0:
        L = open_ + .02; [beam(b, P(u, vm - .010, -.010), P(u, vm - .010, -L), .012, v1 - v0 - .040, PINE, key_seed(seed, "s", u), **WJ) for u in (u0 + .016, u1 - .016)]; beam(b, P((u0 + u1) / 2, v0 + .016, -.010), P((u0 + u1) / 2, v0 + .016, -L), w - .046, .010, PINE, seed + 5, **WJ)
        if fill: q = PBuf(); folded(q, (0, 0, 0), w - .09, L - .03, (v1 - v0) * .55, 3, seed + 6, fill); b.merge(q.xform(np.stack([ex, -n, R[:, 1]], 1), P((u0 + u1) / 2, v0 + .024, -L / 2 - .006)))
    return b
def edge_iron(b, c, sx, sy, z, L, w, seed, t=.004):
    """Flat iron bent round an upright corner at c = (x, y): one plate on each face, two bolts in each."""
    x, y = c; P = [A([x - sx * L, y + sy * t * .5, z]), A([x + sx * t, y + sy * t * .5, z])], [A([x + sx * t * .5, y - sy * L, z]), A([x + sx * t * .5, y + sy * t * .02, z])]
    for i, ((p, q), n) in enumerate(zip(P, (Y * sy, X * sx))): beam(b, p, q, w, t, IRON, key_seed(seed, i), up=n, **IP); [bolt(b, p + (q - p) * k + n * t * .45, n, .0075, key_seed(seed, i, k)) for k in (.16, .62)]
    return b

# ---------------------------------------------------------------- 2801 rope bed with a spliced post
RP = dict(L=2.04, W=.94, zr=.355)
@lean(.7)
def spliced_bed(seed):
    b = PBuf(); L, W, zr = (RP[k] for k in ("L", "W", "zr")); hx, hy = L / 2, W / 2; p = .066; s = lambda *k: key_seed(seed, *k); px, py = hx - p / 2, hy - p / 2
    for sx, sy, H in ((-1, -1, .94), (-1, 1, .94), (1, -1, .56), (1, 1, .56)):
        if (sx, sy) == (1, -1): scarf(b, px, -py, .105, p, p, 0, H, s("sc"), L=.10, axis="x")
        else: beam(b, (sx * px, sy * py, 0), (sx * px, sy * py, H), p, p, TIMBER, s("po", sx, sy), up=X, **WJ)
        rnd(b, [(0, -.002), (.026, -.002), (.028, .006), (.020, .014), (.024, .024), (.022, .038), (.012, .046), (0, .048)], (sx * px, sy * py, H), TIMBER, s("kn", sx, sy), 20)
    for sy in (-1, 1): beam(b, (-hx + p, sy * py, zr - .070), (hx - p, sy * py, zr - .070), .038, .140, TIMBER, s("sr", sy), **WJ)
    for sx in (-1, 1): beam(b, (sx * px, -hy + p, zr - .070), (sx * px, hy - p, zr - .070), .038, .140, TIMBER, s("er", sx), **WJ)
    for i, (x, z0, z1, m, k) in enumerate(((-px, .470, .625, TIMBER, WJ), (-px, .640, .800, TNEW, NJ), (px, .405, .500, TIMBER, WJ))): beam(b, (x, -hy + p - .004, (z0 + z1) / 2), (x, hy - p + .004, (z0 + z1) / 2), .024, z1 - z0, m, s("bd", i), **k)
    yo = -py - .019; beam(b, (-.16, yo - .010, zr - .072), (.46, yo - .010, zr - .072), .020, .100, TNEW, s("sp"), **NJ); [bolt(b, (x, yo - .019, zr - .072 + dz), (0, -1, 0), .0085, s("bo", x)) for x, dz in ((-.12, .02), (.06, -.02), (.24, .02), (.42, -.02))]          # splint on the cracked side rail
    [lash(b, (x - .020, -py - .010, zr - .072), (x + .020, -py - .010, zr - .072), .0725, .030, .0042, s("la", x), u=Z) for x in (-.03, .33)]
    xs, ys = np.linspace(-hx + .15, hx - .15, 16), np.linspace(-hy + .125, hy - .125, 6); r = .0056; z_ = lambda x, y: zr - .034 - .040 * (1 - (y / hy) ** 2) * (1 - (x / hx) ** 6)
    for i, x in enumerate(xs):                                                                                                                                  # cross ropes; outside they run on to the next hole
        y = np.linspace(-py, py, 41); w = np.interp(y, ys, np.arange(6), left=-.5, right=5.5); P = [(x, q, z_(x, q) + r * .9 * math.cos(np.pi * (k + i))) for q, k in zip(y, w)]; sg = 1 if i % 2 else -1
        if i < len(xs) - 1: x2 = xs[i + 1]; e = [(x, sg * (py + .021), zr - .034), (x + .012, sg * (py + .026), zr - .035), ((x + x2) / 2, sg * (py + .026), zr - .037), (x2 - .012, sg * (py + .026), zr - .035), (x2, sg * (py + .021), zr - .034)]; tube(b, e, r, ROPE, 6, s("ro", i))
        tube(b, P, r, ROPE, 6, s("rc", i))
    for j, y in enumerate(ys): x = np.linspace(-px, px, 91); w = np.interp(x, xs, np.arange(16), left=-.5, right=15.5); tube(b, [(q, y, z_(q, y) - r * .9 * math.cos(np.pi * (k + j))) for q, k in zip(x, w)], r, ROPE if j != 2 else Y_BLUE, 6, s("rl", j))
    return res(b, [box_hull(-hx, hx, -hy, hy, .20, zr), box_hull(-hx, -hx + p, -hy, hy, 0, .94), box_hull(hx - p, hx, -hy, hy, 0, .56)], pivot="centre at floor level; the head end is on -X, the open side on -Y (Unreal: +Y)", connections=[("bedding", (0, 0, zr - .045), (0, 0, 1))], view=dict(HV, eye=1.45, fill=.86), close=dict(at=(.55, -.42, .28), dist=1.10, az=-62, pitch=22), notes="Old single bed laced with rope instead of slats, 2.04 x 0.94 m. One foot has been cut off and replaced with new wood behind two bolted iron plates, the cracked side rail is splinted, one head board and one of the ropes are newer. The bedding is a separate mesh.")
@lean(.6)
def spliced_bedding(seed):
    b = PBuf(); hx, hy = .925, .385; s = lambda *k: key_seed(seed, *k); pillow_body(b, (0, 0, .075), 2 * hx, 2 * hy, .15, s("m"), JUTE, power=9., puff=.009, wrinkle=.004); thrown(b, np.linspace(-hx + .02, hx - .02, 80), np.linspace(-hy - .070, hy + .070, 44), hx - .02, hy - .004, .150, FLAX, s("sh"), (), .009, .0032, (4.2, 5.), .009)
    q = PBuf(); thrown(q, np.linspace(-.44, .945, 74), np.linspace(-hy - .095, hy + .095, 50), hx - .012, hy + .012, .165, SLATEL, s("bl"), (), .014, .015, (2.6, 3.2), .010, None, OCHL); fn, nr = skin_of(q); nr = soft_nrm(nr); b.merge(q)
    cpatch(b, fn, -.10, .20, -.30, -.04, CHECK, s("p0"), nr, .0026, 12, OCHL); cpatch(b, fn, .42, .62, .02, .26, OCHL, s("p1"), nr, .0026, 10, FLAX); cpatch(b, fn, .52, .80, -.30, -.10, STRIPE, s("p2"), nr, .0026, 11, FLAX); darn(b, fn, nr, .14, .20, .035, .035, s("d0"), FLAX); darn(b, fn, nr, -.24, .10, .028, .032, s("d1"), OCHL)
    q = PBuf(); pillow_body(q, (0, 0, 0), .38, .60, .14, s("pi"), STRIPE, 2.7, .010, .008); b.merge(q.xform(rot("y", .10) @ rot("z", .05), A([-.71, .01, .222])))
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .16)], pivot="on the ropes of the bed, in the middle", view=dict(HV, **small(.12, 48, .84, .90, az=-112)), close=dict(at=(.28, -.12, .18), dist=1.0, az=-104, pitch=30), notes="Bedding for ORRA-2801_SplicedBed_RopeLaced: straw tick of sacking, sheet, striped pillow, a slate blanket with three patches and two darned holes. 1.89 x 0.86 m, laid between the side rails.")

# ---------------------------------------------------------------- 2802 plank bed with iron corners
FB = dict(L=2.08, W=1.48, zs=.330)
@lean(.65)
def iron_corner_bed(seed):
    b = PBuf(); L, W, zs = (FB[k] for k in ("L", "W", "zs")); hx, hy = L / 2, W / 2; t = .038; s = lambda *k: key_seed(seed, *k); z0, z1 = .115, .385
    for sx in (-1, 1):
        for sy in (-1, 1): beam(b, (sx * (hx - t - .040), sy * (hy - t - .040), 0), (sx * (hx - t - .040), sy * (hy - t - .040), z1 - .03), .078, .078, TIMBER, s("po", sx, sy), up=X, **WJ)
    beam(b, (-hx + t, -hy + t / 2, (z0 + z1) / 2), (hx - t, -hy + t / 2, (z0 + z1) / 2), t, z1 - z0, TNEW, s("s0"), **NJ); beam(b, (-hx + t, hy - t / 2, (z0 + z1) / 2), (hx - t, hy - t / 2, (z0 + z1) / 2), t, z1 - z0, TIMBER, s("s1"), **WJ)
    for i, (a, c) in enumerate(((z0, z1), (z1 + .003, .640), (.643, .880))): beam(b, (-hx + t / 2, -hy, (a + c) / 2), (-hx + t / 2, hy, (a + c) / 2), t, c - a, (TIMBER, SILVER, TIMBER)[i], s("h", i), **WJ)
    [beam(b, (-hx + t + .013, y, z1 - .04), (-hx + t + .013, y, .850), .070, .026, TIMBER, s("hb", y), up=X, **WJ) for y in (-.50, .50)]; nails(b, [(-hx + t + .026, y + d, z) for y in (-.50, .50) for z in (.46, .56, .70, .81) for d in (-.018, .018)], X, .0052, s("nl"), IRON)
    beam(b, (hx - t / 2, -hy, (z0 + z1) / 2), (hx - t / 2, hy, (z0 + z1) / 2), t, z1 - z0, TIMBER, s("f0"), **WJ); beam(b, (hx - t / 2, -hy, z1 + .043), (hx - t / 2, hy, z1 + .043), t, .080, SILVER, s("f1"), **WJ); [beam(b, (hx - t - .011, y, z1 - .10), (hx - t - .011, y, z1 + .070), .060, .022, TIMBER, s("fb", y), up=X, **WJ) for y in (-.45, .45)]
    for sx in (-1, 1):
        for sy in (-1, 1): [edge_iron(b, (sx * hx, sy * hy), sx, sy, z, .150, .042, s("ei", sx, sy, z)) for z in (.180, .320)]
    for sy in (-1, 1): beam(b, (-hx + t, sy * (hy - t - .016), zs - .045), (hx - t, sy * (hy - t - .016), zs - .045), .032, .050, TIMBER, s("cl", sy), **WJ)
    beam(b, (-hx + t, 0, zs - .055), (hx - t, 0, zs - .055), .060, .070, TIMBER, s("mb"), **WJ); [beam(b, (x, 0, 0), (x, 0, zs - .090), .060, .060, m, s("ml", x), up=X, **WJ) for x, m in ((-.35, TIMBER), (.42, TNEW))]
    for i, x in enumerate(np.linspace(-hx + .12, hx - .12, 14)): new = i in (4, 9, 10); beam(b, (x + .006 * ((i * 7) % 3 - 1), -hy + t + .004, zs - .010), (x - .005 * ((i * 5) % 3 - 1), hy - t - .004, zs - .010), .098, .020, TNEW if new else TIMBER, s("sl", i), **(NJ if new else WJ))
    beam(b, (-hx + .12 + 6 * 1.84 / 13, -.42, zs - .031), (-hx + .12 + 6 * 1.84 / 13, -.02, zs - .031), .060, .020, TNEW, s("dbl"), **NJ)                             # batten under a cracked slat
    return res(b, [box_hull(-hx, hx, -hy, hy, z0, z1), box_hull(-hx, -hx + .07, -hy, hy, 0, .88), box_hull(hx - .05, hx, -hy, hy, 0, z1 + .083)], pivot="centre at floor level; the head end is on -X", connections=[("bedding", (0, 0, zs), (0, 0, 1))], view=dict(HV, eye=1.5, fill=.86), close=dict(at=(.98, -.70, .25), dist=.95, az=-52, pitch=20), notes="Double bed nailed together from wide boards, its corners held by eight flat irons. One side board and three slats are new, one slat is doubled. 2.09 x 1.49 m, head 0.88 m high. The bedding is a separate mesh.")
@lean(.6)
def iron_corner_bedding(seed):
    b = PBuf(); hx, hy = .985, .680; s = lambda *k: key_seed(seed, *k); pillow_body(b, (0, 0, .085), 2 * hx, 2 * hy, .17, s("m"), GREYL, power=10., puff=.006); thrown(b, np.linspace(-hx + .02, hx - .02, 84), np.linspace(-hy - .080, hy + .080, 60), hx - .02, hy - .004, .170, FLAX, s("sh"), (), .009, .0032, (4.2, 4.), .009)
    q = PBuf(); thrown(q, np.linspace(-.46, 1.00, 78), np.linspace(-hy - .115, hy + .115, 72), hx - .012, hy + .012, .186, QUILT, s("bl"), ((-.30, -.45, -.86, -.51, .045),), .016, .018, (2.4, 2.8), .010, None, LINEN); fn, nr = skin_of(q); nr = soft_nrm(nr); b.merge(q)
    [cpatch(b, fn, *uv, m, s("p", i), nr, .0028, 11, th) for i, (uv, m, th) in enumerate((((.10, .36, -.30, -.06), QCLAY, FLAX), ((.44, .66, .16, .38), SPRIG, SLATEL), ((.58, .82, -.46, -.22), CHECK, FLAX), ((-.04, .16, .22, .44), STRIPE, LINEN)))]
    for i, (y, m, yaw) in enumerate(((-.33, FLAX, .06), (.33, STRIPE, -.05))):
        q = PBuf(); pillow_body(q, (0, 0, 0), .42, .60, .15, s("pi", i), m, 2.7, .010, .008)
        if i == 0: f2, n2 = skin_of(q); cpatch(q, f2, -.02, .12, -.20, -.06, SAGEL, s("pp"), soft_nrm(n2), .0024, 9, FLAX)
        b.merge(q.xform(rot("y", .10) @ rot("z", yaw), A([-.735, y, .245])))
    return res(b, [box_hull(-hx, hx, -hy, hy, 0, .19)], pivot="on the slats of the bed, in the middle", view=dict(HV, **small(.14, 46, .84, 1.0, az=-112)), close=dict(at=(.30, -.22, .20), dist=1.15, az=-104, pitch=30), notes="Bedding for ORRA-2802_FourBoardBed_IronCorners: mattress, sheet, two old pillows and a patchwork quilt on which four worn squares have been covered with other cloth. 1.99 x 1.46 m.")

# ---------------------------------------------------------------- 2803 sleeping mat, half unrolled
@lean(.7)
def patched_mat(seed):
    b = PBuf(); W, t = .80, .019; s = lambda *k: key_seed(seed, *k); x0, xr, R0 = -.96, .52, .082; n1 = lambda x, y: float(noise3(A([[x * 2.2, y * 2.6, 4.]]), seed % 97)[0]); top = lambda x, y: t + .010 * max(0., n1(x, y)) * min(1, (xr - x) / .25) * min(1, (x - x0) / .06) if x < xr else t
    a = np.linspace(0, 2 * np.pi * 2.75, 96)[1:]; ys = np.linspace(-W / 2, W / 2, 25); flat_ = [[(x, y, top(x, y)) for y in ys] for x in np.linspace(x0, xr, 48)]; roll = []
    for q in a: r = R0 - (t + .0022) * q / (2 * np.pi); roll.append([(xr + r * math.sin(q), y + .006 * math.sin(q * .8), t + R0 - r * math.cos(q)) for y in ys])
    G = A(flat_ + roll) - [0, 0, t * .5]; sheet(b, G, STRAW, s("m"), t * .92); flat_q = PBuf(); sheet(flat_q, G[:46], STRAW, 1, t * .92)
    for j, m in ((0, CANVAS), (-1, CANVAS)): tube(b, G[::2, j], .0095, m, 7, s("e", j))                                                                         # cloth binding, one length of it renewed
    k0, k1 = 12, 31; tube(b, G[k0:k1, 0] - [0, .001, 0], .0112, SLATEL, 8, s("en")); tube(b, G[0, :] + [.001, 0, 0], .0090, CANVAS, 7, s("ee")); wrap(b, (x0 + .001, 0, t * .5 + .002), Y, .0112, .0028, 34, (W - .04) / 34, s("wr"), ROPE)
    fn, nr = skin_of(flat_q); nr = soft_nrm(nr, .02); cpatch(b, fn, -.56, -.24, -.14, .16, CANVAS, s("p0"), nr, .0030, 12, OCHL); cpatch(b, fn, -.02, .16, -.33, -.17, LEATHER, s("p1"), nr, .0030, 8, FLAX); cpatch(b, fn, .16, .32, .10, .28, JUTE, s("p2"), nr, .0030, 8, SLATEL)
    for y in (-.22, .22): c = A([xr, y, t + R0]); th = np.linspace(.30, 2 * np.pi - .75, 26); R = R0 + .0085; tube(b, [c + R * A([math.sin(q), 0, -math.cos(q)]) for q in th], .0056, ROPE, 7, s("ti", y)); p = c + R * A([math.sin(th[-1]), 0, -math.cos(th[-1])]); tube(b, path(s("tl", y), [p, p + A([-.030, .01, -.018]), (xr - .17, y + .03, t + .012), (xr - .30, y - .01, t + .012), (xr - .36, y + .04, t + .012)], .001, 18), .0050, ROPE, 7, s("tk", y))
    return res(b, [box_hull(xr - .10, xr + .10, -W / 2, W / 2, 0, t + 2 * R0)], pivot="floor level, near the middle; the rolled end is on +X", view=dict(HV, **small(.08, 46, .86, .80, az=-122)), close=dict(at=(-.10, -.10, .04), dist=.95, az=-116, pitch=26), notes="Straw sleeping mat, half unrolled: 1.58 m lie flat, the rest is still rolled up. Three patches, one length of new edge cloth, the end bound with cord. 0.80 m wide. The hull covers the roll only, so people can step on the mat.")

# ---------------------------------------------------------------- 2804 darned blankets
@lean(.65)
def darned_blankets(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); folded(b, (0, 0, 0), .80, .54, .115, 3, s("f0"), WOOL, .008); q = PBuf(); folded(q, (0, 0, 0), .74, .50, .085, 3, s("f1"), OCHL, .006); b.merge(q.xform(rot("z", -.05), A([.01, .01, .113])))
    q = PBuf(); folded(q, (0, 0, 0), .72, .50, .075, 2, s("f2"), SLATEL, .006); q.xform(rot("z", .07), A([-.01, 0, .197])); fn, nr = skin_of(q); nr = soft_nrm(nr); b.merge(q); cpatch(b, fn, -.28, -.08, -.17, .03, CHECK, s("p0"), nr, .0028, 11, OCHL); cpatch(b, fn, .12, .24, .05, .17, SAGEL, s("p1"), nr, .0026, 8, FLAX)
    darn(b, fn, nr, .06, -.12, .030, .030, s("d0"), FLAX); darn(b, fn, nr, .22, -.11, .022, .026, s("d1"), OCHL, 8); darn(b, fn, nr, .00, .15, .020, .020, s("d2"), FLAX, 7)
    z = lambda x, y: float(fn(x, y)[2]); c = A([-.21, .15, z(-.21, .15) - .002]); rnd(b, [(0, .0), (.012, 0), (.024, .006), (.031, .020), (.030, .036), (.020, .050), (.008, .057), (0, .058)], c, OILED, s("eg"), 24); q = PBuf(); a = np.arange(26) * 2 * np.pi / 26; g = np.random.default_rng(seed + 3); blob(q, (0, 0, 0), (.0300,) * 3, OCHL, s("yb"), 3, .001)                                         # darning egg and a small ball of yarn
    for k in range(13): B = basis(unit(g.normal(0, 1, 3))); h_ = g.uniform(-.45, .45) * .031; r_ = math.sqrt(.0308 ** 2 - h_ * h_); tube(q, B[:, 2] * h_ + np.cos(a)[:, None] * B[:, 0] * r_ + np.sin(a)[:, None] * B[:, 1] * r_, .0017, OCHL, 5, s("yw", k), closed=True)
    p = A([-.13, .16]); b.merge(q.xform(t=(p[0], p[1], z(*p) + .031))); U = path(3, [(-.10, .155, 0), (-.03, .11, 0), (.05, .04, 0), (.12, .00, 0)], 0, 20)[:, :2]; tube(b, [A([x, y, z(x, y) + .0016]) for x, y in U], .0014, OCHL, 5, s("yt")); e = A([.12, .0, z(.12, 0) + .0018]); rod(b, e, A([.175, .010, z(.175, .01) + .0018]), .0011, STEELW, s("nd"), 8)
    return res(b, [box_hull(-.40, .40, -.27, .27, 0, .275)], pivot=LIE, view=dict(HV, **small(.14, 58, .82, .48, az=-114)), close=dict(at=(.02, -.04, .27), dist=.66, az=-108, pitch=34), notes="Three folded blankets with the mending still on top: two patches, three darned holes, a wooden darning egg, yarn with its needle. 0.80 x 0.54 m, 0.27 m high without the egg. For a chest, a bench or a bed.")

# ---------------------------------------------------------------- 2805 ticking pillow
@lean(.8)
def ticking_pillow(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); L, W, H = .64, .50, .17; pillow_body(b, (0, 0, 0), L, W, H, s("p"), STRIPE, 2.9, .010, .010); E = superell(L / 2 * .992, W / 2 * .992, 2.9, 96); fn, nr = skin_of(b); nr = soft_nrm(nr, .015); q = PBuf(); cpatch(q, fn, -.02, .17, -.15, .04, CHECK, s("p0"), nr, .0026, 12, OCHL); cpatch(q, fn, -.21, -.11, .05, .14, SLATEL, s("p1"), nr, .0026, 9, FLAX); darn(q, fn, nr, -.13, -.10, .024, .024, s("d0"), OCHL, 8)
    k = np.r_[70:92]; P = np.c_[E[k], np.full(len(k), .004)]; N = nrm_rows(np.c_[E[k], np.full(len(k), .10)]); stitch(q, P + N * .001, N, s("se"), .0125, .016, .0012, LINEN, True)                                                     # burst seam sewn up again
    p = fn(.24, .16); [tube(q, path(s("tp", d), [p, p + A([.02 * d, .012, .010]), p + A([.045 * d, .030, .003]), p + A([.060 * d, .050, -.012])], .002, 12), .0016, LINEN, 5, s("tt", d)) for d in (-1, 1)]
    b.merge(q); lo = min(float(v[:, 2].min()) for v in b.V); b.xform(np.eye(3), A([0, 0, -lo])); return res(b, [box_hull(-L / 2, L / 2, -W / 2, W / 2, 0, H * .9)], pivot=LIE, view=dict(HV, **small(.09, 62, .82, .40, az=-112)), close=dict(at=(.03, -.06, .14), dist=.52, az=-104, pitch=34), notes="Striped ticking pillow with a square check patch, a slate one and a darn; the burst seam is sewn up with clay-coloured thread. 0.65 x 0.51 m, 0.18 m thick. One mesh, can lie either way round.")

# ---------------------------------------------------------------- 2806 wardrobe with a door from elsewhere
PW = dict(W=1.12, D=.52, H=1.86, z0=.175, z1=1.715, dw=.476)
@lean(.6)
def plank_wardrobe(seed):
    b = PBuf(); W, D, H, z0, z1, dw = (PW[k] for k in ("W", "D", "H", "z0", "z1", "dw")); hx, hy = W / 2, D / 2; yf = -hy; s = lambda *k: key_seed(seed, *k)
    for sx in (-1, 1): boards(b, (sx * (hx - .012), yf + .028, .085), (sx * (hx - .012), hy, .085), Z, H - .112, s("sd", sx), TIMBER, (.13, .19), .024)
    boards(b, (hx - .014, hy - .007, .10), (-hx + .014, hy - .007, .10), Z, H - .128, s("bk"), PINE, (.13, .18), .013); boards(b, (.009, yf + .030, z0), (.009, hy - .014, z0), Z, H - .028 - z0, s("mid"), PINE, (.13, .18), .018)
    fr = face((0, yf, 0), (0, -1, 0)); [upright(b, fr, u, .085, H - .028, w, .028, TIMBER, s("st", u), **WJ) for u, w in ((-hx + .025, .050), (0., .056), (hx - .025, .050))]
    for u0, u1 in ((-hx + .050, -.028), (.028, hx - .050)): rail(b, fr, u0, u1, (z1 + H - .028) / 2 + .003, H - .034 - z1, .026, TIMBER, s("rt", u0), **WJ); rail(b, fr, u0, u1, (z0 + .085) / 2 - .003, z0 - .091, .026, TNEW if u0 > 0 else TIMBER, s("rb", u0), **(NJ if u0 > 0 else WJ))
    for i, (y0, y1, m) in enumerate(((yf - .030, yf + .165, TIMBER), (yf + .168, yf + .345, TNEW), (yf + .348, hy + .004, TIMBER))): beam(b, (-hx - .028, (y0 + y1) / 2, H - .013), (hx + .028, (y0 + y1) / 2, H - .013), y1 - y0, .026, m, s("tp", i), **(NJ if m == TNEW else WJ))
    slab(b, [(-hx + .024, yf + .028), (hx - .024, yf + .028), (hx - .024, hy - .014), (-hx + .024, hy - .014)], (A([0, 0, z0 - .004]), X3), .020, PINE, s("fl"), r=.002)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): new = (sx, sy) == (1, -1); beam(b, (sx * (hx - .042), sy * (hy - .046) + (.002 if sy < 0 else -.004), 0), (sx * (hx - .042), sy * (hy - .046) + (.002 if sy < 0 else -.004), .086), .076, .076, TNEW if new else TIMBER, s("ft", sx, sy), up=X, **(NJ if new else WJ))
    xl, wl = -hx + .052, dw                                                                                                                                                 # left door: three planks on two ledges, shut
    for i, (a, c) in enumerate(((0, .150), (.153, .330), (.333, wl))): beam(b, (xl + (a + c) / 2, yf + .010, z0 + .004), (xl + (a + c) / 2, yf + .010, z1 - .004), .022, c - a, BLUE if i != 1 else SILVER, s("dp", i), up=X, **WJ)
    for z in (z0 + .22, z1 - .22): beam(b, (xl + .012, yf - .0095, z), (xl + wl - .012, yf - .0095, z), .018, .085, BLUE, s("dl", z), **WJ); nails(b, [(xl + x, yf - .0185, z + d) for x in (.05, .11, .20, .28, .37, .44) for d in (-.022, .022)], (0, -1, 0), .0045, s("dn", z), IRON)
    for z in (z0 + .22, z1 - .22): rod(b, (xl - .006, yf - .008, z - .035), (xl - .006, yf - .008, z + .035), .0065, IRON, s("hg", z), 12)
    beam(b, (xl + wl - .05, yf - .012, .98), (xl + wl + .055, yf - .012, .98), .016, .034, TNEW, s("tb"), **NJ); bolt(b, (xl + wl + .004, yf - .020, .98), (0, -1, 0), .008, s("ts"))                                      # wooden turn button for both doors
    for z in (z0 + .20, z1 - .24): strap(b, (hx - .050, yf - .0005, z), (hx - .004, yf - .0005, z), (0, -1, 0), .046, s("hs", z), .003, IRON, 2, .0045); rod(b, (hx - .052, yf - .005, z - .028), (hx - .052, yf - .005, z + .028), .0060, IRON, s("hr", z), 12)
    xa, xb = .022, hx - .026; beam(b, (xa, yf + .27, 1.440), (xb, yf + .27, 1.440), .42, .020, PINE, s("sh"), **WJ); q = PBuf(); folded(q, (0, 0, 0), .40, .34, .13, 3, s("sf"), CHECK, .006); b.merge(q.xform(t=((xa + xb) / 2 - .02, yf + .26, 1.451))); beam(b, (xa, hy - .026, 1.33), (xb, hy - .026, 1.33), .024, .060, TIMBER, s("pr"), **WJ); [rod(b, (x, hy - .038, 1.33), (x, hy - .110, 1.345), .0085, OILED, s("pg", x), 12) for x in (.12, .28, .44)]
    coat(b, (.17, hy - .098, 1.350), .36, .84, s("ct"), WAXED, .13, .60, True, hy - .040); boot(b, (.36, .06, z0 - .003), .20, .26, s("b0"), LEATHER); boot(b, (.46, .08, z0 - .003), -.10, .26, s("b1"), LEATHER); q = PBuf(); rumple(q, (0, 0, 0), .14, .11, .10, s("rg"), JUTE, 30, .004, 1.2, .4, .5); b.merge(q.xform(t=(.17, -.03, z0 - .002)))
    return res(b, [box_hull(-hx, .02, -hy, hy, 0, H), box_hull(.02, hx, hy - .03, hy, 0, H), box_hull(hx - .03, hx, -hy, hy, 0, H), box_hull(.02, hx, -hy, hy, 0, z0), box_hull(.02, hx, -hy, hy, z1, H)], pivot="floor level in the middle; it faces -Y (Unreal: +Y)", connections=[("odd_door", (hx - .052, yf, z0 + .003), (0, 0, 1))], view=dict(HV, eye=1.45, fill=.86), close=dict(at=(.20, -.24, 1.15), dist=1.25, az=-106, pitch=8), notes="Plank wardrobe, 1.18 x 0.55 m, 1.86 m high. One foot, one rail and one top board are new; the left door still has its slate-blue paint and is shut. The right door is a separate mesh. Inside: a work coat, boots, a folded blanket, a sack.")
@lean(.6)
def plank_wardrobe_door(seed):
    b = PBuf(); w, h = PW["dw"], PW["z1"] - PW["z0"] - .006; s = lambda *k: key_seed(seed, *k); hd = 1.470; panel_door(b, (-w, 0, 0), w, hd, s("d"), GREEN, .080, .026, None, knob=0); beam(b, (-w, .013, (h + hd) / 2 + .001), (0, .013, (h + hd) / 2 + .001), .026, h - hd - .002, TNEW, s("ex"), **NJ)             # strip that makes the shorter door fit
    for x in (-w + .060, -.060): beam(b, (x, .0345, hd - .15), (x, .0345, h - .008), .050, .016, TNEW, s("bt", x), up=X, **NJ); nails(b, [(x, .0425, z) for z in (hd - .12, hd - .05, h - .035)], (0, 1, 0), .0045, s("bn", x), IRON)
    for z in (.197, h - .234): strap(b, (-.004, -.0005, z), (-.115, -.0005, z), (0, -1, 0), .040, s("sh", z), .003, IRON, 3, .0048)
    knob_(b, (-w + .042, -.001, .78), (0, -1, 0), s("kn"), CREAM, .95); plate(b, [A([-w + .042 + u, -.0004, .69 + v]) for u, v in ((-.014, -.020), (.014, -.020), (.014, .020), (-.014, .020))], -Y, .002, BRASS, s("es")); rnd(b, [(0, 0), (.0034, 0), (.0034, .0008), (0, .0008)], (-w + .042, -.0024, .69), STOVE, s("kh"), 12, axis=-Y)
    return res(b, [box_hull(-w, 0, -.004, .027, 0, h)], pivot="foot of the hinge line, front face; the door hangs on its right side and runs along -X", view=dict(HV, eye=1.1, fill=.84, az=-112), close=dict(at=(-.24, 0, 1.36), dist=.85, az=-108, pitch=6), notes="Right door for ORRA-2806_PlankWardrobe_OddDoor, at the connection odd_door: a sage-green panelled door from another cupboard, too short by 6 cm, so a strip of new wood has been added on top. It opens outwards with a positive angle about Z in Blender (negative yaw in Unreal), up to 100 degrees.")

# ---------------------------------------------------------------- 2807 chest with rope handles
@lean(.6)
def rope_pull_chest(seed):
    b = PBuf(); W, D, H = .96, .48, .88; hx, hy = W / 2, D / 2; yf = -hy; s = lambda *k: key_seed(seed, *k); z0 = .10; ds = (.215, .200, .175, .130); t = .026
    for sx in (-1, 1): boards(b, (sx * (hx - .012), yf + .004, z0 - .02), (sx * (hx - .012), hy, z0 - .02), Z, H - .030 - z0 + .02, s("sd", sx), TIMBER, (.14, .20), .024)
    boards(b, (hx - .014, hy - .007, z0), (-hx + .014, hy - .007, z0), Z, H - .032 - z0, s("bk"), PINE, (.13, .18), .013); fr = face((0, yf + .013, 0), (0, -1, 0)); z = z0
    for i, h in enumerate(ds):
        beam(b, (-hx + .024, yf + .016, z + .011), (hx - .024, yf + .016, z + .011), .024, .022, TIMBER, s("ra", i), **WJ); new = i == 2; rope_drawer(b, fr, -hx + .028, hx - .028, z + .025, z + .022 + h - .003, TNEW if new else (SILVER if i == 0 else TIMBER), s("dr", i), .13 if i == 3 else 0., NJ if new else WJ, 2, SPRIG if i == 3 else None); z += .022 + h - .015
    x0, x1 = -hx - .022, hx + .022                                                                                                                                                         # top: two planks with keys across the open joint
    for i, (y0, y1, m) in enumerate(((yf - .022, yf + .236, TIMBER), (yf + .241, hy + .006, TIMBER))): beam(b, (x0, (y0 + y1) / 2, H - .014), (x1, (y0 + y1) / 2, H - .014), y1 - y0, .028, m, s("tp", i), **WJ)
    [butter(b, (x, yf + .2385, H), Y, Z, s("bk", x), .070, .038) for x in (-.33, -.02, .30)]
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): new = (sx, sy) == (-1, -1); beam(b, (sx * (hx - .040), sy * (hy - .042), 0), (sx * (hx - .040), sy * (hy - .042), z0 - .001 if sy > 0 else z0 + .001), .074, .074, TNEW if new else TIMBER, s("ft", sx, sy), up=X, **(NJ if new else WJ))
    for z_ in (.30, .66): edge_iron(b, (hx, yf + .004), 1, -1, z_, .055, .034, s("ei", z_), .003)
    prism(b, [(-.020, 0), (.075, 0), (.075, .006), (-.020, .014)], (A([hx - .08, yf + .075, 0]), XZY), .050, PINE, s("we"))                                                                      # thin wedge under a short foot
    q = PBuf(); lay(q, lambda x, y: H + .0035 + .0008 * math.sin(x * 40), np.linspace(-.40, -.10, 13), np.linspace(-.15, .12, 11), FLAX, s("cl"), .0028); b.merge(q); crock(b, (-.26, -.01, H + .0045), .070, .15, s("cr"), GREENGLZ)
    return res(b, [box_hull(-hx - .02, hx + .02, -hy - .02, hy, 0, H)], pivot="floor level in the middle; it faces -Y (Unreal: +Y)", view=dict(HV, eye=1.25, fill=.84), close=dict(at=(.05, -.26, .66), dist=.95, az=-112, pitch=16), notes="Chest of four plank drawers with rope loops for handles, 1.00 x 0.51 m, 0.88 m high. One drawer front and one foot are new wood, the joint of the top is held by three butterfly keys, the right corner by irons, a wedge keeps it from rocking. The top drawer is open 13 cm with linen in it. One mesh.")

# ---------------------------------------------------------------- 2808 side table with a splinted leg
@lean(.7)
def splinted_table(seed):
    b = PBuf(); W, D, H = .84, .48, .735; hx, hy = W / 2, D / 2; s = lambda *k: key_seed(seed, *k); lx, ly = hx - .060, hy - .055; t = .030
    for i, (y0, y1) in enumerate(((-hy, -.075), (-.070, .080), (.083, hy))): beam(b, (-hx, (y0 + y1) / 2, H - t / 2), (hx, (y0 + y1) / 2, H - t / 2), y1 - y0, t, (TIMBER, TIMBER, SILVER)[i], s("tp", i), **WJ)
    [butter(b, (x, -.0725, H), Y, Z, s("bu", x), .066, .036) for x in (-.24, .06, .29)]; [butter(b, (x, .0815, H), Y, Z, s("bv", x), .054, .030) for x in (-.05,)]
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): beam(b, (sx * lx, sy * ly, 0), (sx * lx, sy * ly, H - t + .001), .046, .046, TIMBER, s("lg", sx, sy), up=X, **WJ)
    for sy in (-1, 1): beam(b, (-lx + .023, sy * ly, H - t - .048), (lx - .023, sy * ly, H - t - .048), .024, .095, TIMBER, s("ap", sy), **WJ)
    for sx in (-1, 1): beam(b, (sx * lx, -ly + .023, H - t - .048), (sx * lx, ly - .023, H - t - .048), .024, .095, TIMBER, s("aq", sx), **WJ); beam(b, (sx * lx, -ly + .023, .155), (sx * lx, ly - .023, .155), .022, .040, TIMBER if sx < 0 else TNEW, s("st", sx), **(WJ if sx < 0 else NJ))
    beam(b, (-lx + .011, 0, .155), (lx - .011, 0, .155), .036, .022, TIMBER, s("sm"), **WJ); x, y = lx, -ly
    for d, e in ((-1, Y), (1, X)): n = e * d; c = A([x, y, 0]) + n * (.023 + .007); beam(b, c + Z * .235, c + Z * .555, .040, .014, TNEW, s("sp", d), up=n, **NJ)                                                          # two laths on the outer faces of the broken leg
    [lash(b, (x + .007, y - .007, z), (x + .007, y - .007, z + .034), .0305, .0305, .0026, s("la", z), ROPE) for z in (.262, .500)]
    q = PBuf(); prism(q, [(-.004, .352), (.022, .372), (.023, .3745), (-.004, .3545)], (A([x + .001, y + .0235, 0]), face((0, 0, 0), (0, 1, 0))[1]), .0012, STOVE, s("cr")); b.merge(q); edge_iron(b, (-hx, -hy), -1, -1, H - t / 2, .070, .024, s("ei"), .0025)
    prism(b, ccw([(0, 0), (.110, 0), (0, .110)]), (A([lx - .023, ly - .013, H - t - .001]), np.stack([-X, -Y, Z], 1)), .024, TNEW, s("cb"))                                                                              # corner block under the top
    return res(b, [box_hull(-hx, hx, -hy, hy, H - t - .09, H)] + [box_hull(sx * lx - .024, sx * lx + .024, sy * ly - .024, sy * ly + .024, 0, H - t) for sx in (-1, 1) for sy in (-1, 1)], pivot="floor level in the middle; the splinted leg is at +X, -Y (Unreal: +X, +Y)", view=dict(HV, eye=1.2, fill=.84, az=-60), close=dict(at=(.34, -.18, .52), dist=.85, az=-50, pitch=16), notes="Side table that has been mended several times: a cracked leg splinted with two laths and cord, butterfly keys across the open joints of the top, one corner iron, one new stretcher. 0.84 x 0.48 m, 0.735 m high. The top is empty.")

# ---------------------------------------------------------------- 2809 stool woven anew
@lean(.7)
def rewoven_stool(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); hx, hy, zt = .190, .175, .430; r0 = .0135; r = .0036
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)): p0, p1 = A([sx * (hx + .022), sy * (hy + .022), 0]), A([sx * hx, sy * hy, zt + .035]); turned = [(0, 0), (.0165, 0), (.0185, .004), (.0195, .06), (.0205, .30), (.0195, .43), (.0180, .455), (.012, .463), (0, .465)]; lathe(b, turned, p0, unit(p1 - p0), 18, TIMBER, s("lg", sx, sy), closed=False, along=True)
    at_ = lambda sx, sy, z: A([sx * (hx + .022 * (1 - z / (zt + .035))), sy * (hy + .022 * (1 - z / (zt + .035))), z])
    for sg in (-1, 1): rod(b, at_(-1, sg, zt) , at_(1, sg, zt), r0, TIMBER, s("rx", sg), 14); rod(b, at_(sg, -1, zt), at_(sg, 1, zt), r0, TIMBER, s("ry", sg), 14); rod(b, at_(-1, sg, .150), at_(1, sg, .150), .0110, TNEW if sg < 0 else TIMBER, s("lx", sg), 14); [rod(b, at_(sg, -1, z), at_(sg, 1, z), .0110, TIMBER, s("ly", sg, z), 14) for z in (.110, .225)]
    lash(b, at_(1, -1, .118), at_(1, -1, .182), .0195, .0195, .0026, s("la"), ROPE, rc=.0190); p = 2 * r * 1.04; nx, ny = int((2 * hx - .052) / p), int((2 * hy - .052) / p); gx, gy = (np.arange(nx) - (nx - 1) / 2) * p, (np.arange(ny) - (ny - 1) / 2) * p; blk = 4; R_ = r0 + r; sag = lambda x, y: -.010 * (1 - (x / hx) ** 2) * (1 - (y / hy) ** 2)
    up_ = lambda i, j: 1 if (i // blk + j // blk) % 2 == 0 else -1
    def strand(ax, i, q, G2, h, mat):
        """Cord over the seat: round the rail, then over and under blocks of four."""
        k = np.linspace(-h, h, 2 * (len(G2) // blk) * 3 + 1); j = np.clip(np.interp(k, G2, np.arange(len(G2))), 0, len(G2) - 1); f = np.array([(up_(i, int(round(v))) if ax == 0 else -up_(int(round(v)), i)) for v in j], float); f = np.convolve(np.pad(f, 1, mode="edge"), [.25, .5, .25], "valid") * r * .95; w = np.clip((h - np.abs(k)) / .02, 0, 1); a = np.linspace(-np.pi * .75, np.pi / 2, 7)[:-1]; P = [(-h - R_ * math.cos(t), zt + R_ * math.sin(t)) for t in a] + [(u, zt + R_ + (f_ - r * .4) * w_ + (sag(q, u) if ax == 0 else sag(u, q))) for u, f_, w_ in zip(k, f, w)] + [(h + R_ * math.cos(t), zt + R_ * math.sin(t)) for t in a[::-1]]
        tube(b, [(q, u, z) if ax == 0 else (u, q, z) for u, z in P], r, mat, 5, s("st", ax, i), grime=.35)
    for i, x in enumerate(gx): strand(0, i, x, gy, hy, ROPE)
    for j, y in enumerate(gy): strand(1, j, y, gx, hx, Y_BLUE if (j // blk) % 3 == 1 else Y_OCHRE if (j // blk) % 3 == 2 and j // blk > 6 else ROPE)
    return res(b, [box_hull(-hx - .02, hx + .02, -hy - .02, hy + .02, 0, zt + .012)], pivot="floor level in the middle", view=dict(HV, **small(.24, 58, .84, .62, az=-122)), close=dict(at=(0, -.02, .43), dist=.72, az=-116, pitch=34), notes="Old turned stool whose seat has been woven anew with natural and dyed cord, over and under in blocks of four; one rung is new, one leg bound with cord. 0.46 x 0.43 m, seat 0.45 m high.")

# ---------------------------------------------------------------- 2810 chair with a new back leg
@lean(.7)
def bracketed_chair(seed):
    b = PBuf(); s = lambda *k: key_seed(seed, *k); zs = .445; fx, bx, yf, yb = .195, .170, -.205, .185; rake = lambda z: yb + (.010 * (1 - z / zs) if z < zs else .100 * ((z - zs) / .47) ** 1.15) + (.030 * (1 - z / zs) if z < zs else 0)
    for sx in (-1, 1): beam(b, (sx * fx, yf, 0), (sx * fx, yf, zs - .024), .040, .040, TIMBER, s("fl", sx), up=X, **WJ)
    for sx in (-1, 1): zz = [0, .15, .30, zs, .56, .70, .84, .915]; q = PBuf(); m = TNEW if sx > 0 else TIMBER; P = A([(sx * bx, rake(z), z) for z in zz]); T_ = nrm_rows(np.gradient(P, axis=0)); sweep(q, path(1, P, 0, 24), np.broadcast_to(X, (24, 3)), nrm_rows(np.cross(nrm_rows(np.gradient(path(1, P, 0, 24), axis=0)), X)), .036, .036, m, s("bl", sx), 14, 7., .3 if sx > 0 else .6); b.merge(q)
    for i, (x0, x1) in enumerate(((-.232, -.020), (-.016, .232))): prism(b, ccw([(x0, yf - .030), (x1, yf - .030), (x1 if x1 < .1 else .200, yb + .012), (x0 if x0 > -.1 else -.200, yb + .012)]), (A([0, 0, zs]), X3), .026, TIMBER, s("se", i), math.pi / 2)                                      # seat of two boards, keys across the joint
    [butter(b, (-.018, y, zs), X, Z, s("bu", y), .058, .032) for y in (-.150, .02, .13)]
    for z in (.560, .700, .850): y = rake(z); h = .062 if z < .8 else .085; w = np.linspace(-bx + .012, bx - .012, 15); P = A([(x, y + .022 * (1 - (x / bx) ** 2), z) for x in w]); sweep(b, P, nrm_rows(np.cross(nrm_rows(np.gradient(P, axis=0)), Z)), np.broadcast_to(Z, P.shape), .015, h, TIMBER if z != .700 else SILVER, s("sl", z), 12, 6., .5)
    for sx in (-1, 1): beam(b, (sx * fx, yf + .018, zs - .055), (sx * bx, yb - .012, zs - .055), .022, .058, TIMBER, s("ap", sx), **WJ); [beam(b, (sx * (fx - .004), yf + .018, z), (sx * (bx + .004), yb + .010, z), .020, .026, TIMBER, s("ls", sx, z), **WJ) for z in (.150, .255)]
    beam(b, (-fx + .018, yf, zs - .055), (fx - .018, yf, zs - .055), .022, .058, TIMBER, s("af"), **WJ); beam(b, (-bx + .016, yb, zs - .055), (bx - .016, yb, zs - .055), .022, .058, TIMBER, s("ab"), **WJ); beam(b, (-fx + .018, yf, .195), (fx - .018, yf, .195), .020, .030, TIMBER, s("fr"), **WJ)
                                                                                                                                        # flat iron bracket: along the side rail and up the new leg
    beam(b, A([bx + .0205, rake(zs) - .150, zs - .055]), A([bx + .0205, rake(zs) + .006, zs - .055]), .026, .0035, IRON, s("i0"), up=X, **IP); beam(b, A([bx + .0205, rake(zs), zs - .090]), A([bx + .0205, rake(zs + .115), zs + .115]), .026, .0035, IRON, s("i1"), up=X, **IP); [bolt(b, A([bx + .0220, y, z]), X, .0065, s("ib", z, y)) for y, z in ((rake(zs) - .130, zs - .055), (rake(zs) - .070, zs - .055), (rake(zs) + .001, zs - .055), (rake(zs + .05), zs + .050), (rake(zs + .10), zs + .100))]
    lash(b, A([-bx, rake(.602), .602]), A([-bx, rake(.655), .655]), .0180, .0180, .0026, s("la"), ROPE)
    return res(b, [box_hull(-.232, .232, yf - .03, yb + .02, 0, zs), [(x, y, z) for x in (-bx - .02, bx + .02) for y, z in ((yb - .02, zs), (yb + .02, zs), (rake(.915) - .02, .915), (rake(.915) + .03, .915))]], pivot="floor level under the middle of the seat; it faces -Y (Unreal: +Y)", view=dict(HV, eye=1.2, fill=.84, az=-52), close=dict(at=(.16, .12, .50), dist=.80, az=-38, pitch=14), notes="Kitchen chair with a ladder back. The right back leg is new, still pale, and held by a flat iron bracket; the seat boards are keyed together, the other back post is bound with cord. 0.46 x 0.55 m, seat 0.445 m, back 0.92 m high.")
