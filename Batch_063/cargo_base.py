"""Shared by Batch_039 (containers and cargo): crates, rope grips, wicker, cloth rolls, stencils, straps, lugs and chains."""
from trade_base import *
from orra_cargo import *
CAT = "Containers, resources and inventory props"
CV = dict(az=-118, eye=1.35, fill=.66)

# ------------------------------------------------------------------ from the first container set (Batch_014)
def mark_brand(b, c, s, seed, n=(0, -1, 0), kind=0, mat=STOVE):
    """Branded cargo mark of our own: 0 = ring over two waves, 1 = keep upright (two arrows), 2 = keep dry (drop under a roof). Thin strokes in stove black."""
    n = unit(n); u = Z if abs(n[2]) < .9 else Y; e = np.cross(u, n); P = lambda x, y: A(c, float) + e * (x * s) + u * (y * s) + n * .0010
    def stroke(pts, w=.055): p = A([P(x, y) for x, y in pts]); T_ = np.gradient(p, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; sweep(b, p, np.cross(n, T_), np.repeat(n[None], len(p), 0), w * s, .0014, mat, seed, 6, 4., .1)
    if kind == 0: stroke([(.20 * math.cos(a), .20 + .20 * math.sin(a)) for a in np.linspace(.0, 6.283, 22)]); [stroke([(x, y0 + .05 * math.sin(x * 9.4)) for x in np.linspace(-.5, .5, 17)]) for y0 in (-.14, -.32)]
    if kind == 1: [(stroke([(x, -.30), (x, .34)]), stroke([(x - .13, .16), (x, .36)]), stroke([(x + .13, .16), (x, .36)])) for x in (-.20, .20)]; stroke([(-.42, -.40), (.42, -.40)])
    if kind == 2: stroke([(-.42, .10), (0, .42), (.42, .10)]); stroke([(.0, .14), (-.13, -.14), (-.10, -.28), (0, -.34), (.10, -.28), (.13, -.14), (0, .14)])
    return b
def rope_grip(b, p0, p1, out, seed, r=.0075, sag=.045):
    """Rope handle between two holes, knotted on the inside."""
    p0, p1, o = A(p0, float), A(p1, float), unit(out); m = (p0 + p1) / 2; tube(b, path(seed, [p0 - o * .004, p0 + o * .016, p0 * .72 + p1 * .28 + o * .026 - Z * sag * .8, m + o * .028 - Z * sag, p0 * .28 + p1 * .72 + o * .026 - Z * sag * .8, p1 + o * .016, p1 - o * .004], 0, 22), r, ROPE, 8, seed); [lathe(b, [(r * .9, 0), (r * 1.9, 0), (r * 1.7, .004), (r * .9, .005)], p, o, 14, IRON, seed) for p in (p0, p1)]; return b
def weave_panel(b, O, e, u, W, H, seed, n, r=.0060, bulge=.012):
    """Wicker panel: O = lower corner, e along, u up; stakes along u, woven rods along e."""
    O, e, u = A(O, float), unit(e), unit(u); nn = np.cross(e, u); xs = np.linspace(.012, W - .012, n); m = int(H / (r * 1.95)); bl = lambda x, z: bulge * max(0., math.sin(np.pi * x / W)) ** .5 * max(0., math.sin(np.pi * np.clip(z / H, 0, 1))) ** .5
    for i, x in enumerate(xs): z = np.linspace(0, H, 6); tube(b, A([O + e * x + u * q + nn * bl(x, q) for q in z]), r * .85, WILLOW, 5, key_seed(seed, "s", i))
    t = np.linspace(0, W, (n - 1) * 2 + 1); ph = (t - xs[0]) / (xs[1] - xs[0]) * np.pi
    for j in range(m): z = (j + .5) * H / m; tube(b, A([O + e * x + u * z + nn * (bl(x, z) + (1 if j % 2 else -1) * r * 1.35 * math.cos(p)) for x, p in zip(t, ph)]), r, WILLOW, 5, key_seed(seed, j), grime=.5)
    return b
def roll(b, c, W, seed, mat, turns, t=.007, core=.012, axis=X, tail=.03):
    """Tight roll of cloth, real spiral at both ends; c = point underneath."""
    q = PBuf(); a = np.linspace(0, turns * 2 * np.pi, turns * 22); r = core + (t + .0005) * a / (2 * np.pi); R = r[-1] + t / 2; y, z = r * np.sin(a - a[-1] + np.pi), r * np.cos(a - a[-1] + np.pi); k = np.linspace(0, 1, 5)[1:] if tail > .001 else np.zeros(0); Q = np.concatenate([np.stack([y, z], 1), np.stack([y[-1] - tail * k, z[-1] + 0 * k], 1)]); g = np.random.default_rng(seed); ph = g.uniform(0, 6, 2); xs = np.linspace(-W / 2, W / 2, 7)
    G = A([[(x + .005 * math.sin(i * .11 + ph[0]) * abs(x) * 2 / W, p[0], p[1] + R + .0005) for i, p in enumerate(Q)] for x in xs]); sheet(q, G, mat, seed, t * .9); Rm = np.stack([unit(axis), np.cross(Z, unit(axis)), Z], 1); b.merge(q.xform(Rm, A(c, float))); return R
# ------------------------------------------------------------------ new for this batch
UNDER = "centre of the underside"
GAL = GIRON                                                                                     # painted sheet iron, as in the concept pictures
def strip(b, pts, w, t, mat, seed, side=X, n=30, ref=None, k=6):
    """Flat strap along a smooth path; `side` is its width direction, `ref` a point it bends round (its outer face looks away from there)."""
    c = path(seed, pts, 0, n); T_ = nrm_rows(np.gradient(c, axis=0)); S_ = np.broadcast_to(A(side, float), c.shape); N = nrm_rows(np.cross(S_, T_))
    if ref is not None and ((c - A(ref, float)) * N).sum() < 0: N = -N
    sweep(b, c, S_, N, w, t, mat, seed, k, 5.); return c, N
def shackle(b, p, out, seed, w=.030, h=.045, r=.0045, mat=IRON, up=Z):
    """Iron staple or fixed ring: a bow that stands `h` out of the surface at p."""
    p, o, u = A(p, float), unit(out), unit(up); return tube(b, path(seed, [p - u * w / 2 - o * .004, p - u * w / 2 + o * h * .55, p + o * h, p + u * w / 2 + o * h * .55, p + u * w / 2 - o * .004], 0, 16), r, mat, 8, seed)
def toggle(b, p, out, up, s, seed, mat=BRASS):
    """Toggle latch across a lid joint at p: base plate below, wire loop, hook plate above, lever hanging down."""
    q = PBuf(); K = dict(r=.0012, step=.05, amp=.0002, grime=.5); beam(q, (0, .0015, -s * .95), (0, .0015, -s * .10), s * .62, .003, mat, seed, up=Y, **K); beam(q, (0, .0015, s * .16), (0, .0015, s * .62), s * .52, .003, mat, seed + 1, up=Y, **K); rod(q, (-s * .26, .0045, s * .42), (s * .26, .0045, s * .42), s * .06, mat, seed, 8)
    tube(q, [(x * s, y * s + .003, z * s) for x, y, z in ((-.20, .10, -.42), (-.20, .12, .30), (-.14, .10, .47), (.14, .10, .47), (.20, .12, .30), (.20, .10, -.42))], s * .042, mat, 6, seed); beam(q, (0, s * .15 + .003, -s * .34), (0, s * .10 + .003, -s * 1.02), s * .42, s * .055, mat, seed + 2, up=Y, **K); rod(q, (-s * .27, s * .10 + .003, -s * .42), (s * .27, s * .10 + .003, -s * .42), s * .055, mat, seed, 8)
    [dome_boss(q, (x * s, .003, z * s), Y, s * .05, seed, mat) for x in (-.24, .24) for z in (-.20, .54, -.86) if abs(x) < .3]
    o, u = unit(out), unit(up); return b.merge(q.xform(np.stack([np.cross(o, u), o, u], 1), A(p, float)))
def plate(b, p, out, w, h, seed, mat=BRASS, t=.0014, up=Z, rivets=True):
    """Small blank metal plate or label with rounded corners, fixed with four pins."""
    o, u = unit(out), unit(up); F = np.stack([np.cross(u, o), u, o], 1); r = min(w, h) * .16; K = [(-w / 2 + r, -h / 2), (w / 2 - r, -h / 2), (w / 2, -h / 2 + r), (w / 2, h / 2 - r), (w / 2 - r, h / 2), (-w / 2 + r, h / 2), (-w / 2, h / 2 - r), (-w / 2, -h / 2 + r)]
    prism(b, K, (A(p, float) + o * t, F), t + .001, mat, seed)
    if rivets: [dome_boss(b, A(p, float) + F @ A([x * (w / 2 - r * .9), y * (h / 2 - r * .9), t]), o, min(.003, r * .5), seed, BRASS) for x in (-1, 1) for y in (-1, 1)]
def net_round(b, prof, z0, z1, n, turns, seed, r=.0024, off=.004, mat=ROPE, m=26, C=(0, 0, 0)):
    """Rope net round a turned body: two sets of helices on the outline prof(z) -> radius, with a knot at each crossing row."""
    zs = np.linspace(z0, z1, m); R = A([prof(z) for z in zs]) + off + r
    for d in (-1, 1):
        for i in range(n): a = 2 * np.pi * i / n + d * np.linspace(0, turns * 2 * np.pi, m); q = r * .55 * d; tube(b, A(C, float) + np.stack([(R + q) * np.cos(a), (R + q) * np.sin(a), zs], 1), r, mat, 5, key_seed(seed, i, d))
    rows = int(round(2 * turns * n))
    for j in range(1, rows):
        z = z0 + (z1 - z0) * j / rows; rr = float(np.interp(z, zs, R))
        for i in range(n): a = 2 * np.pi * (i + (j % 2) * .5) / n + 0.; blob(b, A(C, float) + A([rr * math.cos(a), rr * math.sin(a), z]), (r * 2.1,) * 3, mat, key_seed(seed, j, i), 1, .15)
def prof_at(P):
    """Outer radius of a lathe outline at height z (first rising part)."""
    P = A(P, float); i = int(np.argmax(P[:, 1])); Q = P[:i + 1]; return lambda z: float(np.interp(z, Q[:, 1], Q[:, 0]))
def torn(b, p0, p1, w, up, sd, t=.013, ends=(False, True), mat=PINE, L=(.03, .11)):
    """Board whose end is torn into long splinters (from ORRA-0384)."""
    p0, p1 = A(p0, float), A(p1, float); d = unit(p1 - p0); u = unit(up); s = np.cross(d, u); beam(b, p0, p1, t, w, mat, sd, up=s, **PK); r = np.random.default_rng(sd)
    for e, (p, dd) in zip(ends, ((p0, -d), (p1, d))):
        if e: k = 4; [beam(b, p - dd * .012 + s * ((j + .5) / k - .5) * w, p + dd * r.uniform(*L) + s * ((j + .5) / k - .5) * w * 1.03 + u * r.uniform(-.4, .5) * t, t * r.uniform(.45, .85), w / k * .92, mat, key_seed(sd, j), up=s, taper=.18, **PK) for j in range(k)]
def lug(b, p, out, up, s, seed, mat=IRON, bolts=4):
    """Bolted lifting lug: base plate, upright eye plate; the hole takes a hook or shackle."""
    o, u = unit(out), unit(up); e = np.cross(u, o); p = A(p, float); F = np.stack([e, u, o], 1); prism(b, [(-s * .55, -s * .75), (s * .55, -s * .75), (s * .55, s * .75), (-s * .55, s * .75)], (p + o * s * .10, F), s * .10, mat, seed)
    [bolt(b, p + e * x * s * .36 + u * y * s * .55 + o * s * .10, o, s * .10, seed) for x in (-1, 1) for y in (-1, 1)]; c = p + o * s * .62; R_ = np.stack([o, u, np.cross(o, u)], 1); a = np.linspace(-np.pi / 2, np.pi / 2, 9); ro, ri, t = s * .40, s * .19, s * .15
    for h in (-1, 1):                                                                           # two half rings leave a real hole
        aa = np.linspace(0, np.pi, 9) if h > 0 else np.linspace(np.pi, 2 * np.pi, 9)
        for i in range(8): q = [(ri * math.cos(aa[i]), ri * math.sin(aa[i])), (ro * math.cos(aa[i]), ro * math.sin(aa[i])), (ro * math.cos(aa[i + 1]), ro * math.sin(aa[i + 1])), (ri * math.cos(aa[i + 1]), ri * math.sin(aa[i + 1]))]; prism(b, q, (c + R_[:, 2] * t / 2, R_), t, mat, seed)
    [prism(b, [(-s * .56, y * s * .39 - s * .10), (-s * .10, y * s * .30 - s * .09), (-s * .10, y * s * .30 + s * .09), (-s * .56, y * s * .39 + s * .10)], (c + R_[:, 2] * t / 2, R_), t, mat, seed) for y in (-1, 1)]; return c
def panel(b, O, out, W, H, seed, n=6, fw=.09, f=.03, t=.022, posts=(), brace=1, mat=PINE, fmat=None, gap=.004, skip=(), top=True, nail=True):
    """Side of a freight crate seen from outside: O = lower middle point of the OUTER frame face, boards behind the frame. brace: 0 none, 1 one diagonal per bay, 2 crossing."""
    q = PBuf(); fm = fmat or mat; h = H / n; PF = {**PK, "r": .005, "step": .16}
    [beam(q, (-W / 2, f + t / 2, (i + .5) * h), (W / 2, f + t / 2, (i + .5) * h), t, h - gap, mat, key_seed(seed, "b", i), **PF) for i in range(n) if i not in skip]
    for z in (fw / 2, H - fw / 2) if top else (fw / 2,): beam(q, (-W / 2, f / 2, z), (W / 2, f / 2, z), f, fw, fm, key_seed(seed, "r", z), **PF)
    xs = [-W / 2 + fw / 2] + list(posts) + [W / 2 - fw / 2]; [beam(q, (x, f / 2, fw), (x, f / 2, H - (fw if top else 0)), f, fw, fm, key_seed(seed, "p", x), up=X, **PF) for x in xs]
    for k, (x0, x1) in enumerate(zip(xs, xs[1:])):
        a, c = x0 + fw / 2, x1 - fw / 2; e = 1 if k % 2 == 0 else -1
        for j in range(brace): e_ = e * (1 - 2 * j); p, r = A([a if e_ > 0 else c, f / 2 + .0012 * (j + 1), fw]), A([c if e_ > 0 else a, f / 2 + .0012 * (j + 1), H - fw]); d = unit(r - p); beam(q, p - d * .030, r + d * .030, f - .004, fw * .82, fm, key_seed(seed, "d", k, j), up=np.cross(d, Y), **PF)
    if nail: nails(q, [(x + u * fw * .22, -.0005, (i + .5) * h + v * h * .25) for x in xs for i in range(n) if i not in skip for u in (-1, 1) for v in ((-1, 1) if h > .16 else (0,))], -Y, .0065, seed)
    o = unit(out); return b.merge(q.xform(np.stack([np.cross(Z, o), -o, Z], 1), A(O, float)))
def pallet(b, L, W, seed, H=.135, n=7, mat=TIMBER, c=(0, 0)):
    """Loading pallet: nine blocks, three runners below, deck boards across; deck top at H."""
    x0, y0 = c; g = {**PK, "r": .004, "grime": .7}
    for y in (-W / 2 + .05, 0, W / 2 - .05): beam(b, (x0 - L / 2, y0 + y, .010), (x0 + L / 2, y0 + y, .010), .098, .020, mat, key_seed(seed, "r", y), **g); [beam(b, (x0 + x - .065, y0 + y, H / 2 - .002), (x0 + x + .065, y0 + y, H / 2 - .002), .096, H - .062, mat, key_seed(seed, "k", x, y), **g) for x in (-L / 2 + .066, 0, L / 2 - .066)]; beam(b, (x0 - L / 2, y0 + y, H - .031), (x0 + L / 2, y0 + y, H - .031), .098, .020, mat, key_seed(seed, "s", y), **g)
    p = L / n; [beam(b, (x0 - L / 2 + (i + .5) * p, y0 - W / 2, H - .0105), (x0 - L / 2 + (i + .5) * p, y0 + W / 2, H - .0105), p - .022, .021, mat, key_seed(seed, "d", i), **g) for i in range(n)]; nails(b, [(x0 - L / 2 + (i + .5) * p + u * p * .22, y0 + y, H + .0002) for i in range(n) for y in (-W / 2 + .05, 0, W / 2 - .05) for u in (-1, 1)], Z, .0055, seed)
def box_rope(b, x, y, z0, z1, hx, hy, r, seed, ax=0, off=0., rc=.04, foot=.02):
    """Rope over a box load, from the foot on one side across the top to the other foot. ax 0: runs across X at y = off; 1: across Y at x = off."""
    h = hx if ax == 0 else hy; Q = [(-h - r * 1.1, z0 + foot), (-h - r * 1.1, z0 + (z1 - z0) * .5), (-h - r * 1.1, z1 - rc)] + [(-h - r * 1.1 + rc * (1 - math.cos(a)), z1 + r * 1.1 - rc + rc * math.sin(a)) for a in np.linspace(.3, np.pi / 2 - .3, 3)]; Q = Q + [(-h + rc + .02, z1 + r * 1.1), (0, z1 + r * 1.1)]; Q = Q + [(-u, v) for u, v in Q[-2::-1]]
    P = A([(x + u, y + off, v) if ax == 0 else (x + off, y + u, v) for u, v in Q]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, s[-1], 44); tube(b, np.stack([np.interp(t, s, P[:, i]) for i in range(3)], 1), r, ROPE, 7, seed)
def straw_heap(b, x0, x1, y0, y1, z, seed, n=60, dome=.03, L=(.06, .14), bed=.10):
    """Packing straw: a bumpy bed with loose stalks on it."""
    g = np.random.default_rng(seed); nx, ny = 17, 13; xx, yy = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(y0, y1, ny), indexing="ij"); H = lambda x, y: z + dome * (1 - (2 * (x - x0) / (x1 - x0) - 1) ** 4) * (1 - (2 * (y - y0) / (y1 - y0) - 1) ** 4) + .012 * noise3(np.stack([x * 9, y * 9, 0 * x + seed % 13], -1).reshape(-1, 3), seed % 89).reshape(np.shape(x)); G = np.stack([xx, yy, H(xx, yy)], -1); sheet(b, G, STRAW, seed, .012)
    for i in range(n): x, y, a, l = g.uniform(x0 + .05, x1 - .05), g.uniform(y0 + .05, y1 - .05), g.uniform(0, 6.283), g.uniform(*L); d = A([math.cos(a), math.sin(a), g.uniform(-.05, .30)]); c = A([x, y, float(H(np.array([[x]]), np.array([[y]]))[0, 0]) + .009]); tube(b, [c - d * l / 2, c + Z * .006, c + d * l / 2], .0018, STRAW, 4, key_seed(seed, i))
    return H
def tex_plainpaper(out, n=1024):
    """Unwritten rag paper: the notice paper without its ink, with soft fold lines and few stains."""
    lo, mid, fine = fbm(n, 3, 3, 4, 1981), fbm(n, 14, 14, 4, 1982), fbm(n, 110, 110, 2, 1983); fib = fbm(n, 50, 160, 2, 1984); t = np.clip(.62 + .16 * lo + .14 * mid + .08 * fine + .05 * fib, 0, 1)
    rgb = ramp(t, [(0, (.56, .49, .37)), (.6, (.735, .68, .56)), (1, (.82, .78, .67))]); damp = sstep(.30, .62, fbm(n, 4, 4, 5, 1985)); rgb = mix(rgb, col(.55, .45, .31), damp * .28); return finish(out, "PaperPlain", .6, rgb, mid * .10 + .03 * fib, .90 + .03 * fine, ao_px=(2, 4))
PLAINP = register_material("M_BM_PaperPlain", .6, tex_plainpaper)
def blank_paper(b):
    """Give all paper of a buffer the unwritten sheet (letters, covers, dockets)."""
    b.mats[:] = [PLAINP if m == PAPER else m for m in b.mats]; return b
