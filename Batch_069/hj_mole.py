"""Heads for the breakwater ORRA-0098 and the harbour mole ORRA-1098, and iron bollards."""
from hc_base import *
from mathutils.bvhtree import BVHTree
from hj_quay import quadstone, arcstone
def tree(q): V_, F = q.arrays()[:2]; return BVHTree.FromPolygons(V_.tolist(), [[int(i) for i in f if i >= 0] for f in F])
def drape(b, P, N, L, W, seed):
    """Weed on sloping stone: every ribbon hangs down along the surface instead of straight down into it."""
    r = np.random.default_rng(seed)
    for i, (p, n) in enumerate(zip(P, N)):
        h = unit(np.array([n[0], n[1], 0.])); s = np.cross(h, (0, 0, 1.)); a = np.stack([s, h, np.cross(s, h)], 1); e = unit(np.asarray(n)); c = np.stack([s, e, np.cross(s, e)], 1); g = Buf(); fronds(g, [(0, 0, 0)], [h], L * r.uniform(.6, 1.2), W, int(r.integers(1 << 30))); g.xform(c @ a.T, tuple(map(float, p))); b.merge(g)
    return b
def weed_on(b, bv, spots, seed, L=.27, W=.030, flat_=.2):
    """Weed ribbons rooted by a ray on whatever stone is there. spots = [(from, direction)]."""
    P, N = [], []
    for o, d in spots:
        h = bv.ray_cast(tuple(map(float, o)), tuple(map(float, d)))
        if h[0] is not None and -float(np.dot(h[1], d)) > flat_: P.append(np.array(h[0]) + np.array(h[1]) * .004); N.append(np.array(h[1]))
    return drape(b, P, N, L, W, seed)
def spray(V_, C, z0=-.35, z1=.45): C = tide()(V_, C); C[:, 0] = np.maximum(C[:, 0], sstep(z1, z0, V_[:, 2] + .25 * noise3(V_ * 2.3, 31)) * .75); return C

def over(lo, hi, seed, course=0):
    """How far the last stone of this course of ORRA-1098 reaches over the joint (the seam stone of `courses`): the head begins there."""
    r = np.random.default_rng(key_seed(seed, course)); w = r.uniform(lo, hi); return w - r.uniform(.3, .7) * w
def round_head(seed):
    """Half cone of armour that closes ORRA-0098. Same slopes and crest; its blocks are laid in rings."""
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); G = Buf(); yc = -.10
    def pt(t, a):                                                               # t = 0 foot .. 1 crest edge; a = -90 (sea) .. +90 (lee)
        k = (1 - math.sin(a)) / 2; f = np.array([5.25 * k + 5.00 * (1 - k), BED]); c = np.array([1.05, .42]); q = f + (c - f) * t; return q, unit(c - f)
    n_ = 7
    for i, t in enumerate(np.linspace(.055, .985, n_)):
        R0 = pt(t, 0.)[0][0]; n = max(3, int(round(math.pi * R0 / 1.28))); ph = (i % 2) * .5
        for j in range(n + (1 if ph else 0)):
            a = (j + .5 - ph) / n * math.pi - math.pi / 2; q_ = np.random.default_rng(key_seed(seed, i, j)); a += q_.uniform(-.05, .05); (R1, z), sl = pt(t, a); c, s = math.cos(a), math.sin(a); e = V(c, s, 0); tn = V(-s, c, 0); up = np.array([-c * abs(sl[0]), -s * abs(sl[0]), sl[1]]); nr = np.cross(tn, up) * 1.; nr = nr if nr[2] > 0 else -nr; B_ = np.stack([np.cross(up, nr), up, nr], 1)
            w = math.pi * R0 / n * q_.uniform(.95, 1.10); d = q_.uniform(1.0, 1.24); h = q_.uniform(.74, 1.0); c3 = V(0, yc, z) + e * R1 + nr * (q_.uniform(-.10, .14) - h * .42) + up * q_.uniform(-.06, .06)
            armour(G, c3, (w, d, h), B_ @ rot("z", q_.uniform(-.2, .2)) @ rot("x", q_.uniform(-.14, .14)) @ rot("y", q_.uniform(-.14, .14)), LIME, key_seed(seed, i, j, 1), moss=.18)
    for x, y, s, a in ((.10, -.62, (1.0, 1.1, .85), .2), (.28, .38, (1.15, 1.05, .9), -.3), (-.22, .95, (.8, .9, .8), .5)): armour(G, (x, y, .16), s, rot("z", a) @ rot("y", .06), LIME, key_seed(seed, "cr", x), moss=.25)
    bv = tree(G); W = []
    for k in range(500):                                                        # small rock where a ray finds a hollow
        t, a = r.uniform(.05, .97), r.uniform(-1.5, 1.5); (R1, z), sl = pt(t, a); e = V(math.cos(a), math.sin(a), 0); nr = unit(e * sl[1] + V(0, 0, abs(sl[0]))); o = V(0, yc, z) + e * R1 + nr * 1.5; h = bv.ray_cast(tuple(o), tuple(-nr)); dep = (h[3] if h[0] is not None else 2.4) - 1.5; p = o - nr * 1.5
        if dep < .22 or len(W) >= 26 or any(np.linalg.norm(p - q) < .55 for q in W): continue
        W.append(p); s = min(r.uniform(.30, .46), dep + .12); armour(G, p - nr * (min(dep, .7) - s * .3), (s * 1.3, s, s * .9), rot("z", r.uniform(0, 3.1)) @ rot("x", r.uniform(-.5, .5)), LIME, key_seed(seed, "w", k), moss=.18, step=.09)
    A = np.linspace(-math.pi / 2, math.pi / 2, 13)
    for z0, z1, q in ((BED, -2.6, .62), (-2.6, -1.3, .62), (-1.3, -.32, .62)):    # core in steps behind the armour
        t1 = (z1 - BED) / (.42 - BED); rr = [pt(t1, a)[0][0] - q for a in A]; prism(G, [(R1 * math.cos(a), yc + R1 * math.sin(a)) for R1, a in zip(rr, A)], (V(0, 0, z1), I3), z1 - z0, BASALT, 3, grime=1., wet=.6)
    G.paint(spray); b.merge(G); bv = tree(b); S_ = []; q = clusters(60, 8, (.05, .05), (-1.5, LOW - .2), (1.5, HIGH - .2), seed + 9)
    for a, z in q: e = V(math.cos(a), math.sin(a), 0); S_.append((V(0, yc, z) + e * 9, -e))
    weed_on(b, bv, S_, seed + 10); P, N = [], []
    for a, z in clusters(44, 14, (.03, .08), (-1.5, MEAN - .7), (1.5, HIGH + .1), seed + 12):
        e = V(math.cos(a), math.sin(a), 0); h = bv.ray_cast(tuple(V(0, yc, z) + e * 9), tuple(-e))
        if h[0] is not None and np.dot(h[1], e) > .2: P.append(np.array(h[0])); N.append(np.array(h[1]))
    barnacles(b, P, N, seed + 13, .012)
    for a0, a1 in zip(A[:-1:3], A[3::3]):
        o = lambda t, a: (lambda R1: (R1 * math.cos(a), yc + R1 * math.sin(a)))(pt(t, a)[0][0] + .22 * (t < .5)); ctx.hulls.append([(*o(0., a), BED) for a in (a0, a1)] + [(*o(1., a), .55) for a in (a0, a1)] + [(0, yc, BED), (0, yc, .55)])
    return hdone(ctx, wet=False, pivot="on the joint, on the centre line of ORRA-0098; z = 0 quay level", connections=[("start", (0, 0, 0), (-1, 0, 0))], view=dict(az=-38, eye=3.4, ground_z=BED, fill=.92), close=dict(at=(1.6, -1.6, -.4), az=-42, pitch=20, dist=4.5), notes="Round end for the breakwater ORRA-0098 (and 0598's row where rock is wanted): set it on the `end` point of the last piece, or turned by 180 degrees on the `start` point of the first. Same crest height, blocks of the same size laid in rings; the blocks at the joint reach a little into the pockets of the neighbour. Climbing over it is possible but rough: use it as scenery, not as a route.")

def mole_head(seed):
    """Round head for the mole ORRA-1098: the walkway opens into a platform that carries the beacon tower."""
    ctx = Ctx(seed); b = ctx.b; g = np.random.default_rng(seed); ye = 2.78; R0 = 3.55; cx, cy = 5.35, ye - R0; G = Buf()
    A0, A1 = -math.pi + .43, math.pi / 2                                     # platform edge: from the crown wall round the head to the lee face
    def ang(k): return V(math.cos(k), math.sin(k), 0)
    # armour round the outside, wide on the sea side, running out towards the berth
    for i, (dr, z) in enumerate(((5.6, BED - .02), (4.55, -3.3), (3.5, -2.35), (2.45, -1.4), (1.4, -.50), (.55, .12))):
        am = 1.15 - .16 * i * .4; as_ = (-1.67, -1.67, -1.75, -1.90, -2.06, -2.58)[i]; n = max(5, int((am - as_) * (R0 + dr) / 1.45))
        for j in range(n):
            q_ = np.random.default_rng(key_seed(seed, i, j)); a = as_ + (am - as_) * (j + .5 * (i % 2) + .25) / n + q_.uniform(-.03, .03); fade = sstep(1.35, .35, a); e = ang(a); tn = V(-e[1], e[0], 0); sl = unit(V(*(-e[:2] * 1.05), .95)); nr = np.cross(tn, sl); nr = nr if nr[2] > 0 else -nr; B_ = np.stack([np.cross(sl, nr), sl, nr], 1)
            w, d, h = 1.45 * q_.uniform(.92, 1.10), q_.uniform(1.0, 1.25), q_.uniform(.85, 1.12); rr = R0 + dr * (.55 + .45 * fade) + q_.uniform(-.1, .1); zz = z - (1 - fade) * 1.15 * (z > BED); armour(G, V(cx, cy, zz) + e * rr - nr * h * .32, (w, d, h), B_ @ rot("z", q_.uniform(-.22, .22)) @ rot("x", q_.uniform(-.13, .13)) @ rot("y", q_.uniform(-.13, .13)), LIME if q_.random() < .72 else BASALT, key_seed(seed, i, j, 1), moss=.15, step=.17)
    line_ = np.array([(-9.9, BED - .3), (-3.15, .75), (-2.05, .95)]); seg = np.linalg.norm(np.diff(line_, axis=0), axis=1); s = np.r_[0, np.cumsum(seg)]
    for i, q in enumerate(np.linspace(.45, s[-1] - .35, 10)):                    # straight slope up to the start of the head
        k = min(int(np.searchsorted(s, q, "right")) - 1, 1); p = line_[k] + (line_[k + 1] - line_[k]) * (q - s[k]) / seg[k]; t = (line_[k + 1] - line_[k]) / seg[k]; nrm = np.array([-t[1], t[0]])
        for j in range(4):
            q_ = np.random.default_rng(key_seed(seed, "s", i, j)); w = 1.38 * q_.uniform(.94, 1.08); x = .72 + (i % 2) * .62 + j * 1.38 + q_.uniform(-.08, .08); d, h = q_.uniform(1.0, 1.25), q_.uniform(.85, 1.15); c = p + nrm * (q_.uniform(-.12, .18) - h * .4); B_ = np.stack([(1, 0, 0), (0, t[0], t[1]), (0, nrm[0], nrm[1])], 1)
            if x < cx + .4 and math.hypot(x - cx, c[0] - cy) > R0 + .62: armour(G, (x, c[0], c[1]), (w, d, h), B_ @ rot("z", q_.uniform(-.2, .2)) @ rot("x", q_.uniform(-.12, .12)) @ rot("y", q_.uniform(-.12, .12)), LIME if q_.random() < .72 else BASALT, key_seed(seed, "s", i, j, 1), moss=.15, step=.17)
    for top, out_ in ((-.05, .75), (-1.6, 2.4), (-2.9, 3.9)): prism(G, [(cx + (R0 + out_ * sstep(1.5, .5, a) - .35) * math.cos(a), cy + (R0 + out_ * sstep(1.5, .5, a) - .35) * math.sin(a)) for a in np.linspace(-math.pi / 2, 1.45, 15)] + [(cx, cy)], (V(0, 0, top), I3), top - BED + .3, BASALT, 3, grime=1., wet=.6)
    [prism(G, np.array(q, float), frame((xq, 0, 0), (1, 0, 0)), xq - .001, BASALT, 3, grime=1., wet=.6) for xq, q in zip((1.95, 1.95, cx - .001), ([(-9.0, BED - .3), (-2.9, BED - .3), (-2.9, .05)], [(-2.9, BED - .3), (-1.9, BED - .3), (-1.9, .25), (-2.9, .05)], [(-9.0, BED - .3), (-4.0, BED - .3), (-4.0, -1.05)]))]
    G.paint(lambda V_, C: spray(V_, C, -.4, 1.2)); b.merge(G)
    # crown wall: as in the mole, ends in a round pier with a step down
    zz = .10; xe = 3.10; ZH = [(.52, .96), (.48, .92), (.46, .88)]
    x = over(1.0, 1.5, 3005)
    for k, l in enumerate(split_len(xe + .2 - x, 1.0, 1.5, np.random.default_rng(3005))): hew(b, (l - .010, .90, .285), (x + l / 2, -1.535, -.0375), I3, LIME, key_seed(seed, "pl", k), r=.022, amp=.006, chips=.02, moss=.16, grime=.6, wet=.1); x += l      # plinth under the crown wall
    for j, (h, dp) in enumerate(ZH):
        x = over(.9, 1.6, 3000 + j)
        for k, l in enumerate(split_len(xe - x, .9, 1.5, np.random.default_rng(3000 + j))): hew(b, (l - .012, dp, h - .010), (x + l / 2, -1.12 - dp / 2, zz + h / 2), I3, LIME, key_seed(seed, "cw", j, k), r=.040, amp=.010, chips=.035, moss=.12 if j == 0 else .06, grime=.55); x += l
        zz += h
    zh = zz; x = over(1.0, 1.7, 3010)
    for k, l in enumerate(split_len(xe - x, 1.0, 1.6, np.random.default_rng(3010))): prof = [(-2.0, zh + .005), (-1.10, zh + .005), (-1.10, zh + .50), (-1.16, zh + .55), (-2.36, zh + .47), (-2.42, zh + .42), (-2.40, zh + .36), (-2.27, zh + .27), (-2.14, zh + .16), (-2.05, zh + .08)]; bracket(b, frame((x + l - .006, 0, 0), (1, 0, 0)), prof, l - .012, key_seed(seed, "cp", k), LIME); x += l
    pc = V(xe + .50, -1.62, 0); z = -.02
    for j, h in enumerate((.60, .52, .48, .50, .46)): drum(b, pc, .70 - .012 * j, z, z + h, key_seed(seed, "pr", j), 3 + j % 2); z += h
    lathe(b, [(.0, 0), (.80, 0), (.82, .04), (.82, .16), (.76, .24), (.40, .36), (0, .40)], pc + V(0, 0, z), n=32, mat=LIME, seed=seed + 3, moss=.15, grime=.5)
    # paving: the four strips of the mole, then rings round the seat of the tower
    x_ = -1.12; ys = []
    for i, d in enumerate((.86, .78, .84, .80)): ys.append((x_, d)); x_ += d
    Rk = R0 - .62; rim = lambda y: cx - math.sqrt(max(Rk ** 2 - (y - cy) ** 2, 0)) - .004; cut = dict(r=.012, amp=.004, chips=.010, moss=.12, grime=.5, wet=.1)
    for i, (y0, d) in enumerate(ys):                                            # the last stone of every strip is cut to the round paving
        X = rim(y0), rim(y0 + d); x = over(.7, 1.25, 3020 + i); L = split_len(min(X) - x, .7, 1.25, np.random.default_rng(3020 + i))
        for k, l in enumerate(L):
            if k < len(L) - 1 or i == 3: hew(b, (l - .010, d - .010, .24), (x + l / 2, y0 + d / 2, -.12 - .004 * i), I3, LIME, key_seed(seed, "wk", i, k), r=.014, amp=.005, chips=.014, moss=.12, grime=.5, wet=.1)
            else: quadstone(b, [(x, y0 + .003), (X[0], y0 + .003), (X[1], y0 + d - .003), (x, y0 + d - .003)], -.24, -.004 * i - .002, key_seed(seed, "wc", i), **cut)
            x += l
    y0, d = ys[3]; H = [X[0], 3.86, 4.42, 5.02]; low = lambda x: cy + math.sqrt(Rk ** 2 - (x - cx) ** 2) + .012      # between the round paving and the coping the strip runs out to nothing
    for k, (p, q) in enumerate(zip(H[:-1], H[1:])): quadstone(b, [(p, low(p)), (q, low(q)), (q, y0 + d - .003), (p, y0 + d - .003)], -.24, -.014, key_seed(seed, "wt", k), **{**cut, **dict(r=.006, chips=.004)})
    ring = [Rk, 2.12, 1.30, .50]
    for i, (ro, ri) in enumerate(zip(ring[:-1], ring[1:])):
        n = int(round(2 * math.pi * ro / (1.05 if i < 2 else 1.0))); e = np.arange(n + 1) / n * 2 * math.pi + .3 * i
        for k in range(n): arcstone(b, (cx, cy), ri, ro, e[k], e[k + 1], -.22, -.004 - .003 * ((k * 7 + i) % 3), key_seed(seed, "rg", i, k), r=.012, chips=.010, moss=.14)
    lathe(b, [(0, -.20), (Rk + .50, -.20), (Rk + .50, -.030), (0, -.030)], V(cx, cy, 0), n=40, mat=GRIT, seed=seed + 7, grime=.7)        # bed: shows in the joints
    lathe(b, [(0, -.2), (.49, -.2), (.49, -.012), (.47, -.002), (0, -.002)], V(cx, cy, 0), n=28, mat=LIME, seed=seed + 8, moss=.15, grime=.5)
    # coping: along the lee side and round the head; outside the crown wall it stands 0.34 m high as a kerb
    x = over(.9, 1.5, 3030)
    for k, l in enumerate(split_len(cx - x, .9, 1.4, np.random.default_rng(3030))): hew(b, (l - .010, .70, .36), (x + l / 2, ye - .33, -.18), I3, LIME, key_seed(seed, "lc", k), r=.045, amp=.007, chips=.030, moss=.1, grime=.55, wet=.1); x += l
    n = 16; E = np.linspace(A0, A1, n + 1)
    for k in range(n):
        a0, a1 = E[k], E[k + 1]; kerb = a1 < .85; ri, ro, z1 = R0 - .62, R0 + .02, .34 if kerb else 0.; arcstone(b, (cx, cy), ri, ro, a0, a1, z1 - (.70 if kerb else .36), z1, key_seed(seed, "rc", k), r=.040, amp=.007, chips=.028, grime=.55, wet=.1)
        if kerb: ctx.hulls.append([(cx + r_ * math.cos(a), cy + r_ * math.sin(a), z) for z in (-.36, z1) for r_ in (ri, ro) for a in (a0, a1)])
    # lee face below the coping
    zs = [.52, .50, .48, .50, .46, .48, .46, .52]; f = frame((0, ye, 0), (0, 1, 0)); st = []
    z = -.36 - 3.92
    for c, h in enumerate(zs):
        x = over(.8, 1.4, 3040, c)
        for k, l in enumerate(split_len(cx - x, .8, 1.4, np.random.default_rng(key_seed(seed, "lf", c)))): st.append((-x - l, -x, z, z + h, key_seed(seed, "lf", c, k))); x += l
        n = 6; e = math.pi / 2 - np.r_[0, (np.arange(1, n) + .4 * (c % 2)) / n, 1] * 1.35
        for k in range(n): arcstone(b, (cx, cy), R0 - .36, R0 - .02, e[k + 1], e[k], z, z + h, key_seed(seed, "lr", c, k), r=.024, amp=.008, grime=.55)
        z += h
    wall_face(b, f, st, depth=.32, joint=.012, rr=.024, dome=.022, amp=.008, chips=.02, spacing=.10, moss=.12); masonry_box(b, .002, cx, -2.0, ye - .30, BED - .3, -.24, 5)
    a = np.linspace(A0 - .1, A1, 25); prism(b, [(cx + (R0 - .30) * math.cos(q), cy + (R0 - .30) * math.sin(q)) for q in a] + [(cx - 1.6, ye - .32), (cx - 1.6, cy)], (V(0, 0, -.262), I3), -BED + .02, GRIT, 5, grime=.9)
    q = clusters(40, 9, (.12, .02), (.1, LOW - .8), (cx - .1, HIGH - .15), seed); fronds(b, np.c_[q[:, 0], np.full(len(q), ye - .004), q[:, 1]], np.tile([0, 1., 0], (len(q), 1)), .27, .028, seed + 2); q = clusters(34, 14, (.10, .08), (.1, MEAN - .7), (cx - .1, HIGH + .06), seed + 3); barnacles(b, np.c_[q[:, 0], np.full(len(q), ye - .002), q[:, 1]], np.tile([0, 1., 0], (len(q), 1)), seed + 4, .013)
    bv = tree(b); S_ = [(V(cx, cy, z) + ang(a) * 14, -ang(a)) for a, z in clusters(70, 8, (.03, .05), (-1.6, LOW - .2), (1.5, HIGH - .2), seed + 9)]; weed_on(b, bv, S_, seed + 10, .28)
    for a in (1.15, 2.2): bollard(ctx, V(cx, cy, 0) + ang(a) * (R0 - .32) if a < 1.5 else V(2.3, ye - .34, 0), key_seed(seed, "bo", a), pad=False)
    ctx.hulls += [[(x, y, z) for x in (0, cx) for y, z in ((-1.10, BED - .3), (-1.10, 0), (ye, 0), (ye, BED - .3))], [(x, y, z) for x in (0, xe + 1.1) for y, z in ((-2.08, BED - .3), (-2.08, zh + .5), (-1.10, zh + .5), (-1.10, BED - .3))], [(x, y, z) for x in (0, 2.0) for y, z in ((-10.1, BED - .3), (-3.2, .95), (-3.2, BED - .3), (-2.05, 1.1), (-2.05, BED - .3))], [(x, y, z) for x in (2.0, cx) for y, z in ((-10.1, BED - .3), (-4.36, .28), (-4.36, BED - .3))]]
    for a0, a1 in zip(np.linspace(A0, A1, 9)[:-1], np.linspace(A0, A1, 9)[1:]):
        ctx.hulls.append([(cx, cy, z) for z in (BED - .3, 0.)] + [(cx + R0 * math.cos(a), cy + R0 * math.sin(a), z) for z in (BED - .3, 0.) for a in (a0, (a0 + a1) / 2, a1)])
        if a0 < .6: ctx.hulls.append([(cx + (R0 + w) * math.cos(a), cy + (R0 + w) * math.sin(a), z) for w, z in ((.02, BED - .3), (.02, .28), (1.1, .28), ((1.2 if a0 < -1.75 else 5.7 * (1 if a0 < .2 else .75)), BED - .3)) for a in (a0, a1)])
    return hdone(ctx, wet=False, pivot="on the joint, on the walkway line of ORRA-1098 (its y = 0); z = 0 quay level, open sea on -Y, harbour on +Y", connections=[("start", (0, 1, 0), (-1, 0, 0)), ("tower", (cx, round(cy, 3), 0), (0, 0, 1)), ("berth", (2.6, ye, 0), (0, 1, 0))], view=dict(az=-48, eye=5.2, ground_z=BED, fill=.92), close=dict(at=(cx - .6, cy, .3), az=70, pitch=24, dist=7.), clips=[((0, 0, 0), (-1, 0, 0), True)],
        notes="Head for the mole ORRA-1098: set it on the `end` point of the last piece. The crown wall ends in a round pier, the walkway opens into a round platform of 7.1 m, the armour turns round the head and thins out towards the berth. The beacon tower ORRA-1096 (3.7 m across) stands on the point `tower`; 1.1 m of path remain round it inside the kerb. Two iron bollards on the lee side. On the sea side a kerb of 0.34 m guards the edge; it is low, set a railing on it where players should not climb down. For the other end of a mole turn the harbour side with it: this piece fits only the +X end.")

def drum(b, c, R0, z0, z1, seed, n):
    """One course of a round pier, cut into n stones."""
    o = np.random.default_rng(seed).uniform(0, 6)
    for k in range(n): arcstone(b, c, .10, R0, o + 2 * math.pi * k / n, o + 2 * math.pi * (k + 1) / n, z0, z1, key_seed(seed, k), fine=.10, r=.034, amp=.008, chips=.028, moss=.10, grime=.55)

def bollard(ctx, c, seed, pad=True, hull=True):
    """Cast mushroom bollard, 0.52 m high, worn bright where the ropes run."""
    b = ctx.b; c = V(*c); r = np.random.default_rng(seed)
    if pad: hew(b, (.78, .78, .30), c + (0, 0, -.151), I3, LIME, seed, r=.022, amp=.004, chips=.020, moss=.12, grime=.55)
    lathe(b, [(0, 0), (.215, 0), (.220, .012), (.212, .034), (.190, .042), (.150, .052), (.118, .085), (.100, .15), (.095, .24), (.102, .31), (.125, .355), (.158, .385), (.176, .415), (.178, .445), (.160, .480), (.115, .505), (.055, .518), (0, .521)], c + (0, 0, -.002), n=40, mat=IRON, seed=seed + 1, grime=.55); [bolt(b, c + (.168 * math.cos(a), .168 * math.sin(a), .040), (0, 0, 1), .017, k) for k, a in enumerate(np.arange(6) * math.pi / 3 + r.uniform(0, 1))]
    if hull: ctx.hulls.append(disc_hull(.17, 0, .52, 8, tuple(c[:2])) if abs(c[2]) < 1e-9 else [(x + c[0], y + c[1], z + c[2]) for x, y, z in disc_hull(.17, 0, .52, 8)])
def worn(b, spots):
    """Rope wear: bare metal at the waist, dirt in the foot. spots = [(x, y, z0, z1, radius)]."""
    def fn(V_, C):
        C = C.copy()
        for x, y, z0, z1, R0 in spots: d = np.hypot(V_[:, 0] - x, V_[:, 1] - y) < R0; k = d * sstep(z0 - .05, z0 + .02, V_[:, 2]) * sstep(z1 + .05, z1 - .02, V_[:, 2]); C[:, 2] = C[:, 2] * (1 - .85 * k)
        return C
    return b.paint(fn)
def mushroom(seed):
    ctx = Ctx(seed); bollard(ctx, (0, 0, 0), seed); ctx.hbox(-.39, .39, -.39, .39, -.30, 0); b = ctx.b; wraps(b, (0, 0, .135), .097, .017, 2.4, seed + 5)
    e = V(.097 + .014, 0, .135 + .017 * 1.9 * 2.4); q = np.linspace(0, 1, 18); y = -np.minimum(.75 * q, .10 + .55 * q); tube(b, np.c_[e[0] + .10 * np.sin(q * 3.0), e[1] + y * -1, np.maximum(e[2] - 1.25 * np.maximum(q - .06, 0) ** 1.15, .016)], .017, ROPE, 8, seed + 6, amp=.0008, grime=.6)
    b.paint(streaks([(.17 * math.cos(q), .17 * math.sin(q), .05, .06, .10) for q in (0, 2, 4)]))
    worn(b, [(0, 0, .22, .34, .16)]); return hdone(ctx, wet=False, pivot="axis of the bollard, z = 0 at the quay surface", connections=[("line", (0, 0, .25), (0, -1, 0))], view=dict(az=-60, eye=1.5, ground_z=0, fill=.95), close=dict(at=(0, 0, .25), az=-60, pitch=26, dist=1.3), lod="Nanite on, or plain mesh with 2 auto LODs", notes="Cast iron mushroom bollard on a square bed stone, 0.52 m high. The stone lies flush with the paving and is 0.30 m deep, so it goes 0.45 m behind the edge of a quay wall, into the coping. Two turns of an old line lie round the waist. Belongs to the iron ones on the mole ORRA-1098; use it instead of the timber bollard 0085 on stone quays.")
def iron_pair(seed):
    """Double bollard on one cast plate."""
    ctx = Ctx(seed); b = ctx.b; bed = Buf(); hew(b, (1.56, .74, .30), (0, 0, -.151), I3, LIME, seed, r=.024, amp=.005, chips=.022, moss=.12, grime=.55)
    pl = [(x * sx, y * sy) for sx, sy, q in ((1, 1, 0), (-1, 1, 1), (-1, -1, 0), (1, -1, 1)) for x, y in ([(.64, .16), (.54, .25)] if q == 0 else [(.54, .25), (.64, .16)])]; prism(b, ccw(pl), (V(0, 0, .046), I3), .050, IRON, seed + 1, grime=.6)
    for s in (-1, 1):
        lean = V(s * .10, 0, 1); ax = unit(lean); O = V(s * .34, 0, .040); lathe(b, [(0, 0), (.150, 0), (.148, .018), (.118, .050), (.104, .11), (.099, .24), (.103, .34), (.124, .385), (.150, .41), (.158, .44), (.148, .47), (.100, .495), (.04, .505), (0, .506)], O, ax, n=36, mat=IRON, seed=key_seed(seed, s), grime=.55); ctx.hulls.append([tuple(O + ax * h + V(.15 * math.cos(a), .15 * math.sin(a), 0)) for h in (0, .50) for a in np.arange(8) * math.pi / 4])
        rod(b, O + ax * .27 + V(s * .09, 0, 0), O + ax * .27 + V(s * .215, 0, 0), .024, IRON, 5, 12)
        for x in (.50, .10): [bolt(b, (s * x, y, .046), (0, 0, 1), .017, 3) for y in (-.19, .19)]
    a = np.linspace(0, 2 * math.pi * 2.5, 130); tube(b, np.stack([.525 * np.cos(a), .178 * np.sin(2 * a), .150 + .036 * a / (2 * math.pi) + .018 * np.sin(a)], 1), .0165, ROPE, 8, seed + 7, amp=.0008, grime=.6); ctx.hbox(-.78, .78, -.37, .37, -.30, .046)
    worn(b, [(s * .36, 0, .24, .38, .2) for s in (-1, 1)]); return hdone(ctx, wet=False, pivot="middle between the posts, z = 0 at the quay surface; the posts stand along X, parallel to the edge", connections=[("line", (0, 0, .25), (0, -1, 0))], view=dict(az=-62, eye=1.5, ground_z=0, fill=1.0), close=dict(at=(0, 0, .22), az=-58, pitch=28, dist=1.7), lod="Nanite on, or plain mesh with 2 auto LODs", notes="Two leaning cast iron posts on one bolted plate, for ferries and barges that lie at the quay for days. A line is belayed round both in figures of eight. Bed stone 1.56 x 0.74 m, flush with the paving; set it with X along the quay, 0.45 m behind the edge.")
