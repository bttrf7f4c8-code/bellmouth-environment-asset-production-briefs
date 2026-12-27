"""Shared parts of the field and garden set. Crops, soil and dry-stone helpers come from Batch_025; joinery, iron and stone helpers from the road and town sets."""
from way_more import *
CAT = "Farms, orchards and gardens"
FV = dict(az=-122, eye=1.55, fill=.74)

# ---------------------------------------------------------------- taken over from Batch_025
def grain_stems(b, P, seed, h=(.84, 1.08), awns=3, segs=7, leaf=True):
    """Ripe grain at the points P (n, 2): stems, nodding ears, dry leaves."""
    g = np.random.default_rng(seed); K, D_, PH, BR, BP = [], [], [], [], []
    for i, (x, y) in enumerate(P):
        f = g.random(); c = arc((x, y, -.02), g.normal(0, .9) if g.random() < .7 else g.uniform(0, 6.28), g.uniform(0, .12), g.uniform(.15, .55), g.uniform(*h), segs, 2.2); limb(b, c, np.linspace(.0027, .0014, segs), ATLAS, key_seed(seed, i), seg=3, cell=CELL["grass_dry"], k_sp=99, sp=(.18, .30), sway=(0, .8), phase=f); e = c[-1]; t = nrm(c[-1] - c[-2]); q_ = nrm(t - Z * g.uniform(.3, .9)); q = np.linspace(0, 1, 8 if segs > 5 else 5)[:, None]; ear = e + (t * (1 - q * .5) + q_ * q * .5) * q * .095; K.append(ear); D_.append(np.gradient(ear, axis=0)); PH.append(np.full(len(q), f)); BR.append(c[[2, 4]] if segs > 5 else c[[1, 3]]); BP.append(f)
    k = np.concatenate(K); d = nrm(np.concatenate(D_)); ph = np.concatenate(PH); sprigs(b, k, d, 4 if segs > 5 else 3, .006, .021 if segs > 5 else .026, .0105 if segs > 5 else .013, ("grass_dry", "seedhead"), seed + 1, None, LEAF2, sway=.85, phase=ph, shade=.12, probs=(.8, .2)); needles(b, k[1::2], d[1::2], awns, .085, .0022, "grass_dry", seed + 2, spread=.35, sway=.9, phase=ph[1::2])
    if leaf: r = np.concatenate(BR); blades(b, r, g.uniform(0, 6.28, len(r)), g.uniform(.25, .6, len(r)), g.uniform(1.3, 2.3, len(r)), g.uniform(.16, .30, len(r)), .011, CELL["grass_dry"], seed + 3, 4 if segs > 5 else 2)
    return b
def stubble_rows(b, x0, x1, ys, zf, seed, gap=.062, keep=None):
    g = np.random.default_rng(seed); S, P, R = [], [], []
    for y in ys:
        for xx in np.arange(x0 + .03, x1 - .02, gap):
            if keep is not None and not keep(xx, y): continue
            for _ in range(int(g.integers(2, 5))): h = g.uniform(.07, .15); d = unit([g.normal(0, .22), g.normal(0, .22), 1]); s = unit(np.cross(Y, d)); px, py = np.clip(xx + g.normal(0, .012), x0 + .02, x1 - .02), y + g.normal(0, .012); S.append((h, .0052, .0046)); P.append(A([px, py, float(zf(A([[px]]), A([[py]]))[0, 0]) - .01]) + d * h / 2); R.append(np.stack([d, s, np.cross(d, s)], 1))
    return lobox(b, A(S), A(P), A(R), STRAW, seed, .0004, .45)
def sheaf(b, foot, top, seed, r=.13, n=70):
    """Tied sheaf: packed core, loose straws at the foot, a head of ears."""
    foot, top = A(foot, float), A(top, float); L = np.linalg.norm(top - foot); d = (top - foot) / L; B = basis(d); g = np.random.default_rng(seed); zt = .56 * L; prof = lambda u: np.interp(u, [0, .3, .56, .72, .9, 1], [r, r * .82, r * .55, r * .80, r * 1.05, r * .75]); u = np.linspace(0, .97, 12); lathe(b, [(0, 0)] + [(float(prof(q)) * .93, q * L) for q in u] + [(0, .985 * L)], foot, d, 14, STRAW, seed, closed=False, rfn=lambda th, rr: rr * (1 + .06 * np.sin(5 * th + seed % 7) + .05 * np.sin(11 * th)))
    a = g.uniform(0, 6.283, n); q = np.linspace(0, 1, 6); [tube(b, np.stack([foot + d * v * L * .97 + (B[:, 0] * math.cos(t) + B[:, 1] * math.sin(t)) * float(prof(v)) * w_ for v in q]), .0026, STRAW, 4, key_seed(seed, i)) for i, (t, w_) in enumerate(zip(a, g.uniform(.95, 1.10, n)))]
    m = 66; a = g.uniform(0, 6.283, m); rr = np.sqrt(g.random(m)) * r * 1.0; p = foot + d * L * g.uniform(.84, 1.0, m)[:, None] + (np.cos(a)[:, None] * B[:, 0] + np.sin(a)[:, None] * B[:, 1]) * rr[:, None]; dd = nrm(d + (np.cos(a)[:, None] * B[:, 0] + np.sin(a)[:, None] * B[:, 1]) * .7 * (rr / r)[:, None] - Z * .15); q = np.concatenate([p + dd * s for s in (.0, .03, .06, .09)]); e = np.tile(dd, (4, 1)); sprigs(b, q, e, 4, .007, .024, .013, ("grass_dry", "seedhead"), seed + 1, None, LEAF2, sway=.3, shade=.12, probs=(.8, .2)); needles(b, q[::2], e[::2], 3, .08, .0022, "grass_dry", seed + 2, spread=.35, sway=.3)
    wrap(b, foot + d * zt, d, r * .575, .006, 2, .013, seed, ROPE); return b
def seedlings(b, P, zf, seed, cell="creeper", s=(.022, .038)):
    """Pairs and rosettes of small leaves at the points P (n, 2)."""
    g = np.random.default_rng(seed); n = len(P); z = A([float(zf(A([[x]]), A([[y]]))[0, 0]) for x, y in P]); c = np.c_[P, z]; T = c + np.c_[g.normal(0, .006, (n, 2)), g.uniform(.018, .040, n)]; spikes(b, c - Z * .01, T, .0013, CELL["stalk_green"], .3, .3, 0., seed)
    for k in range(4): a = g.uniform(0, 6.28, n) if k == 0 else a + np.pi / 2 + g.normal(0, .2, n); leaves(b, T, np.c_[np.cos(a), np.sin(a), g.uniform(.2, .7, n)], UP, g.uniform(*s, n), g.uniform(*s, n) * .62, CELL[cell], LEAF4, .2, UP, .5, .12, .4, 0., g.random(n))
    return b
def vines(b, Q, seed, per=34, cell="creeper", size=(.07, .10), wrapR=.020, turns=7, lo=.08, hi=.96, pods=True, flowers=20):
    """Climbing beans round poles. Q = list of pole centre lines (m, 3)."""
    g = np.random.default_rng(seed); lp, lf = [], []
    for k, C in enumerate(Q):
        C = A(C, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; L = s[-1]; f = g.random(); t = np.linspace(lo, g.uniform(hi - .12, hi), 40); p = np.stack([np.interp(t * L, s, C[:, j]) for j in range(3)], 1); T = nrm(np.gradient(p, axis=0)); e1 = nrm(np.cross(T, np.tile(Y + .1 * X, (40, 1)))); e2 = np.cross(T, e1); a = t * L * turns + g.uniform(0, 6); q = p + (np.cos(a)[:, None] * e1 + np.sin(a)[:, None] * e2) * wrapR; limb(b, q, np.linspace(.0045, .0018, 40), ATLAS, key_seed(seed, "v", k), seg=4, cell=CELL["stalk_green"], k_sp=99, sp=(.06, .09), sway=(0, .35), phase=f); m = int(per * L / 2.1); u = g.uniform(.05, 1, m) ** .85; lp.append(np.stack([np.interp(u, np.linspace(0, 1, 40), q[:, j]) for j in range(3)], 1)); lf.append(np.full(m, f))
    p = np.concatenate(lp); f = np.concatenate(lf); n = len(p); a = g.uniform(0, 6.283, n); o = nrm(np.stack([np.cos(a), np.sin(a), g.uniform(0, .6, n)], 1)); e = p + o * g.uniform(.05, .11, n)[:, None]; spikes(b, p, e, .0013, CELL["stalk_green"], .3, .4, f, seed)
    for dx in (-.9, 0, .9): c, s = math.cos(dx), math.sin(dx); d = np.stack([o[:, 0] * c - o[:, 1] * s, o[:, 0] * s + o[:, 1] * c, o[:, 2] * .3 - .45], 1); leaves(b, e, nrm(d), o * .3 + UP, g.uniform(*size, n), g.uniform(*size, n) * .78, CELL[cell], LEAF_HEART, .25, o + UP * .4, .5, .22, .6, f, g.random(n), curl=.1)
    if pods:
        for i in g.choice(n, min(n, int(n * .16)), False): c = arc(p[i] + o[i] * .02, a[i], 2.4, .5, g.uniform(.09, .15), 6); limb(b, c, .0045 * A([.5, .95, 1, .95, .8, .3]), ATLAS, int(i), seg=5, cell=CELL["stalk_green"], k_sp=99, sp=(.03, .05), sway=(.4, .6), phase=f[i])
    for i in g.choice(n, min(n, flowers), False): flower(b, p[i] + o[i] * .05 + Z * .02, o[i] + Z * .4, .013, 4, "petal_red", int(i), .0, LEAF2)
    return b
def soil_box(b, x0, x1, y0, y1, z, seed, rows=0, amp=.022):
    f = lambda x, y: z + (amp * np.cos(2 * np.pi * (y - y0) / ((y1 - y0) / rows) + np.pi) if rows else 0) + .018 * noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * 4, 3).reshape(x.shape) + .010 * noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * 14, 4).reshape(x.shape); field(b, x0, x1, y0, y1, .05, f, SOIL, lambda x, y, zz: np.stack([.25 + 0 * x, 0 * x, .3 - 4 * (zz - z), .5 + 0 * x], -1)); return f
CK = {**KIT, "chips": .010}
def face(b, p0, p1, hs, seed, lo=.24, hi=.46, z0=0., **k):
    """Coursed stone face from p0 to p1; its front looks to the right-hand side of the walking direction."""
    p0, p1 = A(p0, float), A(p1, float); L = np.linalg.norm(p1 - p0); u = (p1 - p0) / L; return coursed(b, (p0, np.stack([u, Z, np.cross(u, Z)], 1)), 0, L, hs, lo, hi, seed, z0, **{**dict(depth=.13, spacing=.065, rr=.018, dome=.012, moss=.16, amp=.006, chips=.012), **k})
def caps(b, p0, p1, w, h, seed, lo=.45, hi=.75, mat=LIME, moss=.22, z=None):
    p0, p1 = A(p0, float), A(p1, float); L = np.linalg.norm(p1 - p0); u = (p1 - p0) / L; g = np.random.default_rng(seed); n = max(1, int(round(L / ((lo + hi) / 2)))); w_ = g.uniform(lo, hi, n); w_ *= L / w_.sum(); s = np.r_[0, np.cumsum(w_)]; R_ = np.stack([u, np.cross(Z, u), Z], 1)
    [block(b, (s[i + 1] - s[i] - .008, w + g.uniform(-.012, .012), h), p0 + u * (s[i] + s[i + 1]) / 2 + Z * h / 2, R_, mat, key_seed(seed, i), r=.022, step=.075, amp=.007, chips=.016, moss=moss, grime=.6) for i in range(n)]
def clear_ends(b, L, k=1):
    """Moves loose parts (all but the first k) off the end planes x = 0 and x = L, where only the ground may have corners."""
    for V in b.V[k:]: x = V[:, 0]; x[np.abs(x) < .003] -= .006; x[np.abs(x - L) < .003] += .006
    return b
def fan(F, V):
    """Quads with two corners on the same point become triangles (middle of a round field)."""
    F = F.copy()
    for k in range(4): d = (F[:, 3] >= 0) & (np.abs(V[F[:, k]] - V[F[:, (k + 1) % 4]]).sum(1) < 1e-9); F[d] = np.c_[F[d][:, [(k + 1) % 4, (k + 2) % 4, (k + 3) % 4]], np.full(d.sum(), -1)]
    return F
def hollow(q, inside):
    """Leaves out faces whose corners all lie inside a hidden core: inside(V) -> bool per corner."""
    n = 0
    for k, V in enumerate(q.V): f = q.F[k]; h = inside(V); keep = ~np.where(f >= 0, h[np.maximum(f - n, 0)], True).all(1); q.F[k], q.U[k], q.M[k] = f[keep], q.U[k][keep], q.M[k][keep]; n += len(V)
    return q
def trim(q, top):
    """Cuts a wall down to the sloping height top(V): stones above it go, stones on the line are pressed flat and lose what would face down."""
    n = 0
    for k, V in enumerate(q.V):
        f = q.F[k]; lab = np.arange(len(V)); e = np.maximum(f - n, 0); e = np.where(f >= 0, e, e[:, :1])
        for _ in range(60):                                                                     # stones = loose groups of points; each is cut a little deeper than the next one, so that no two cuts lie in one plane
            m = lab[e].min(1); new = lab.copy(); [np.minimum.at(new, e[:, j], m) for j in range(e.shape[1])]
            if (new == lab).all(): break
            lab = new
        h = top(V) - .0006 * ((np.unique(lab, return_inverse=True)[1].reshape(-1) * 7 + k * 5) % 23); i = np.maximum(f - n, 0); up = np.where(f >= 0, V[i][..., 2] >= h[i], True).all(1); nz = np.cross(V[i[:, 1]] - V[i[:, 0]], V[i[:, 2]] - V[i[:, 0]]); nz = nz[:, 2] / np.maximum(np.linalg.norm(nz, axis=1), 1e-12)
        keep = ~(up & (nz < .5)) & (V[:, 2].min() < h.mean() - .012); q.F[k], q.U[k], q.M[k] = f[keep], q.U[k][keep], q.M[k][keep]; n += len(V); V[:, 2] = np.minimum(V[:, 2], h)
    return q
def drystone(b, x0, x1, H, seed, wb=.60, wt=.42, faces=(-1, 1), moss=.2, y0=0., step=.085, big=1., cut=None):
    """Dry-stone wall along X: rough stones in uneven layers on both faces, dark earth core, leaning in. cut = lowest height if the top is trimmed to a slope later."""
    g = np.random.default_rng(seed); z = 0.; j = 0; q = PBuf(); c_ = max(.10, wt - .16) / 2 - .012
    while z < H - .05:
        h = min(g.uniform(.11, .19) * big ** .5, H - z); h = H - z if H - z - h < .07 else h; w = wb + (wt - wb) * (z + h / 2) / H
        for s in faces:
            x = x0; first = g.uniform(.4, 1.)
            while x < x1 - .01:
                l = big * g.uniform(.20, .44) * (first if x == x0 else 1); l = x1 - x if x1 - x - l < .13 else l; d = g.uniform(.19, .27); block(q, (l - g.uniform(.006, .016), d, h - g.uniform(.003, .012)), (x + l / 2, y0 + s * (w / 2 - d / 2 + g.uniform(-.014, .010)), z + h / 2), rot("z", g.normal(0, .025)) @ rot("y", g.normal(0, .014)), LIME if g.random() < .88 else BASALT, key_seed(seed, j, s, round(x * 100)), r=.024, step=step, amp=.011, chips=.020, moss=moss * (1.4 if z < .35 else .7), grime=.65); x += l
        z += h; j += 1
    b.merge(hollow(q, lambda V: (np.abs(V[:, 1] - y0) < c_) & (V[:, 0] > x0 + .045) & (V[:, 0] < x1 - .045) & (V[:, 2] < (cut or H) - .045))); block(b, (x1 - x0 - .06, max(.10, wt - .16), H - .02), ((x0 + x1) / 2, y0, H / 2 - .01), np.eye(3), SOIL, seed + 9, r=.01, step=.4, amp=.004); return b
SOILC = lambda x, y, z: np.stack([.30 * sstep(.02, -.06, z), 0 * x, np.clip(.35 - 3 * z, 0, 1), .5 + 0 * x], -1)
def clods(b, n, x0, x1, y0, y1, zf, seed, s=(.012, .034), wet=.3):
    g = np.random.default_rng(seed)
    for k in range(n): x, y = g.uniform(x0, x1), g.uniform(y0, y1); s_ = g.uniform(*s); blob(b, (x, y, float(zf(A([[x]]), A([[y]]))[0, 0]) + s_ * .25), (s_, s_ * g.uniform(.7, 1), s_ * .7), SOIL, key_seed(seed, k), 1, .25, facet=.25, wet=wet, grime=.3)
def put(b, q, c, a=0.): return b.merge(q.xform(rot("z", a), c))

# ---------------------------------------------------------------- new shared parts
TUBER = tint_instance(LIME, "Tuber", (.92, .62, .38), False)                 # limestone picture tinted to potato skin

OILCLOTH = tint_instance(CANVAS, "Oiled", (.84, .77, .60), False)                    # sail canvas proofed with wax: yellower and darker than new canvas
def ridges(x, y, L=4., W=3.6, seed=11):
    """Ground of ORRA-0203_FurrowField: six ridges 0.6 m apart, tops at y = k * 0.6."""
    return .075 * np.cos(2 * np.pi * y / .6) + .012 * np.cos(4 * np.pi * y / .6) + .020 * pnoise_xy(x, y, L, 10, seed, 2, Ly=W) + .013 * pnoise_xy(x, y, L, 34, seed + 1, 2, Ly=W)
def stubble_ground(x, y, L=3.):
    """Ground of ORRA-0204_StubbleField: stubble rows every 0.2 m, the first at y = -1.4."""
    return .012 * np.cos(2 * np.pi * y / .2) * .6 + .016 * pnoise_xy(x, y, L, 8, 21, 2, L) + .008 * pnoise_xy(x, y, L, 30, 22, 2, L)
def between(own, old, L, w=.35):
    """Own ground in the middle of a strip, the ground of the older field piece on both ends."""
    def f(x, y): k = sstep(0, w, np.minimum(x, L - x)); return old(x, y) * (1 - k) + own(x, y) * k
    return f
def on(zf, x, y): return float(zf(A([[x]], float), A([[y]], float))[0, 0])

SHAPES = dict(
    pear=(lambda z: np.interp(z, [-1, -.45, .15, .65, 1], [1., 1.03, .80, .60, .75]), 1.22),
    apple=(lambda z: np.interp(z, [-1, 0, 1], [.92, 1.02, 1.04]), .90),
    squash=(lambda z: 1. + 0 * z, .68),
    gourd=(lambda z: np.interp(z, [-1, -.55, .0, .45, 1], [1., 1.05, .72, .50, .62]), 1.75))
def fruit(b, p, r, kind, seed, cell="fruit_gold", sub=2, d=Z, stalk=True):
    """Pear, apple, ribbed squash or bottle gourd round p; d points to the stalk."""
    fn, h = SHAPES[kind]; q = PBuf(); ball(q, (0, 0, 0), 1., cell, seed, sub)
    def f(V):
        k = fn(V[:, 2]); a = np.arctan2(V[:, 1], V[:, 0]); s = np.hypot(V[:, 0], V[:, 1])
        if kind == "squash": k = k * (1 - .13 * s * np.abs(np.cos(4.5 * a)) ** 3); zz = V[:, 2] * h - .30 * np.exp(-(s / .33) ** 2) * V[:, 2]
        else: zz = V[:, 2] * h
        return np.stack([V[:, 0] * k, V[:, 1] * k, zz], 1)
    q.deform(f)
    if stalk: t = h * (.72 if kind == "squash" else 1.); spikes(q, A([[0, 0, t * .93]]), A([[.10, .05, t + .42]]), .085 if kind != "squash" else .15, CELL["twig"], .3, 0., 0., seed)
    return b.merge(q.xform(basis(unit(d)) * r, A(p, float)))
def pot8(b, p, r, seed, sub=1): return blob(b, p, (r * 1.25, r * .92, r * .85), TUBER, seed, sub, .13, grime=.55)
def basket(b, c, r0, r1, H, seed, n=16, r=.0085, yaw=0., sq=1., handle=None, R=None):
    """Willow basket: round bottom r0, mouth r1; handle = height of a bow over the top, or "ears" for two grips."""
    q = PBuf(); weave(q, lambda t: r0 + (r1 - r0) * A(t, float) ** .75, H, n, seed, r); rim(q, r1, H, r * .95, seed); lathe(q, [(0, .004), (r0 + .004, .004), (r0 + .004, .020), (0, .020)], n=20, mat=WILLOW, seed=seed, closed=False)
    if handle == "ears": [tube(q, path(seed, [(s * r1, -.085, H - .03), (s * (r1 + .012), -.070, H + .05), (s * (r1 + .016), 0, H + .085), (s * (r1 + .012), .070, H + .05), (s * r1, .085, H - .03)], 0, 16), r * 1.1, WILLOW, 6, seed + s) for s in (-1, 1)]
    elif handle: t = np.linspace(-.12, np.pi + .12, 24); tube(q, np.stack([np.cos(t) * (r1 + .006), 0 * t, H - .02 + np.sin(t) * handle], 1), r * 1.5, WILLOW, 7, seed); [wrap(q, (s * (r1 + .004), 0, H + .02), Z, r * 1.6, r * .5, 4, r * 1.1, seed + s, WILLOW) for s in (-1, 1)]
    q.deform(lambda V: V * [1, sq, 1]); return b.merge(q.xform(rot("z", yaw) if R is None else R, A(c, float)))
def heap(b, c, R, z, r, kind, seed, cell="fruit_gold", rows=2, sub=1, sq=1.):
    """Fruit heaped in a round basket mouth of radius R at height z over c."""
    g = np.random.default_rng(seed); c = A(c, float)
    for j in range(rows):
        Rj = R * (1 - .42 * j) - r * .7; k = max(1, int(2 * Rj * Rj * 1.35 / (r * r))) if Rj > r else 1
        for i in range(k): a, q = i * 2.39996, Rj * math.sqrt((i + .5) / k); fruit(b, c + A([math.cos(a) * q, math.sin(a) * q * sq, z + j * r * 1.25 + g.uniform(-.15, .15) * r]), r * g.uniform(.90, 1.08), kind, key_seed(seed, j, i), cell, sub, unit(g.normal(0, 1, 3) + [0, 0, .5]))
    return b
def hay(b, c, rad, seed, n=260, amp=.10, mat=STRAW, floor=None, sub=4, L=(.10, .28)):
    """Heap of loose hay: lumpy body and stalks lying on its surface; it rests flat on the height `floor`."""
    c, rad = A(c, float), A(rad, float); q = PBuf(); blob(q, c, tuple(rad), mat, seed, sub, amp, 2.2, spin=False); lo = c[2] - rad[2] if floor is None else floor; q.deform(lambda V: np.c_[V[:, :2], np.maximum(V[:, 2], lo)]); V = np.vstack(q.V); b.merge(q); g = np.random.default_rng(seed + 1); V = V[V[:, 2] > lo + .03]; P = V[g.integers(0, len(V), n)]; N = nrm((P - c) / rad ** 2); d = nrm(np.cross(N, g.normal(0, 1, (n, 3))) + N * g.uniform(-.05, .30, n)[:, None] - Z * .15); s = nrm(np.cross(d, N)); return lobox(b, np.stack([g.uniform(*L, n), np.full(n, .0060), np.full(n, .0042)], 1), P + N * .006, np.stack([d, s, np.cross(d, s)], 2), mat, seed, .0004, .28)
def rail(b, p0, p1, w, h, seed, mat=TIMBER, **k):
    """Cleft rail: flat on one side, rough, a little crooked."""
    return beam(b, p0, p1, w, h, mat, seed, **{**dict(step=(.12, .03, .03), r=.010, amp=.006, freq=6., chips=.007, bow=.018, grime=.6, moss=.10), **k})
def lash(b, p, axis, R, seed, turns=4, r=.0045): return wrap(b, p, axis, R, r, turns, r * 2.1, seed)
def peg(b, p, d, L, r, seed): p, d = A(p, float), unit(d); return lathe(b, [(0, -L * .6), (r * .5, -L * .5), (r, -L * .1), (r, L * .36), (r * 1.35, L * .38), (r * 1.25, L * .42), (0, L * .44)], p, d, 9, TIMBER, seed, closed=False)
def can(b, c, yaw, seed, mat=None, H=.27, R=.115):
    """Watering can: barrel with rolled bands, bow handle, long spout with a rose. The spout points to local +X."""
    q = PBuf(); m = mat or GIRON; lathe(q, [(0, 0), (R, 0), (R + .004, .004), (R + .004, .016), (R, .020), (R * .98, H - .02), (R + .004, H - .016), (R + .004, H - .004), (R, H), (R * .96, H), (R * .95, H * .6), (0, H * .6)], n=26, mat=m, seed=seed, closed=False, grime=.4); tube(q, path(seed, [(R * .95, 0, .055), (R + .09, 0, .12), (R + .20, 0, H + .03)], 0, 12), np.linspace(.024, .012, 12), m, 10, seed); lathe(q, [(0, 0), (.012, 0), (.040, .050), (.040, .060), (0, .064)], (R + .195, 0, H + .02), (.80, 0, .60), 18, BRASS, seed, closed=False)
    flat(q, [(R * .7, 0, H - .004), (R * .3, 0, H + .10), (-R * .7, 0, H + .10), (-R - .06, 0, H * .72), (-R + .002, 0, H * .35)], .022, .005, seed, Y, m); tube(q, [(R + .15, 0, .185), (R * .55, 0, H - .006)], .005, m, 6, seed); return b.merge(q.xform(rot("z", yaw), A(c, float)))
def hand(b, kind, p, d, seed, spin=0.):
    """Hand tool lying or leaning: its working end at p, the handle along d."""
    q = PBuf(); tool(q, kind, seed); return b.merge(q.xform(basis(unit(d)) @ rot("z", spin), A(p, float)))
def leaning(p, L, dz, az):
    """Unit direction from p that reaches height dz after the length L, compass angle az."""
    s = min(.99, dz / L); c = math.sqrt(1 - s * s); return A([c * math.cos(az), c * math.sin(az), s])
def twigs(b, P, D, seed, n=6, L=.055, W=.034, cells_=("orchard",), crown=None, Ls=.12, tpl=LEAF4, **k): return sprigs(b, A(P, float), nrm(A(D, float)), n, Ls, L, W, cells_, seed, crown, tpl, **k)
def leek(b, seed, c, H, n=9):
    """Leek with a short white shaft and folded blue-green leaves in one plane."""
    g = np.random.default_rng(seed); c = A(c, float); a0 = g.uniform(0, np.pi); limb(b, [c - Z * .03, c + Z * H * .16, c + Z * H * .30], [.015, .014, .012], ATLAS, seed, seg=6, cell=CELL["petal_cream"], k_sp=99, sp=(.05, .1), sway=(0, .1), tip="stalk_green"); k = np.arange(n); blades(b, np.repeat([c + Z * H * .20], n, 0) + Z * (k * .007)[:, None], a0 + k * np.pi + g.normal(0, .12, n), g.uniform(.10, .45, n), g.uniform(.6, 1.5, n), H * g.uniform(.72, 1.0, n), .034, CELL["succulent"], seed, 5, twist=.1); return b
def raspberry(b, seed, H, c=(0, 0, 0), az=None, fruit_=0, cell="bramble", leafy=1., tip=.6, lean_=.10):
    """One berry cane: arching stem, three-part leaves, berries at the end."""
    g = np.random.default_rng(seed); q = arc(c, g.uniform(0, 6.28) if az is None else az, g.uniform(0, lean_), g.uniform(.1, tip), H, 11); f = g.random(); limb(b, q, np.linspace(.0062, .0026, 11), ATLAS, seed, seg=5, cell=CELL["stalk_red"], k_sp=99, sp=(.09, .2), sway=(0, .45), phase=f); m = int(23 * leafy)
    s = np.linspace(.22, .98, m); p = np.stack([np.interp(s, np.linspace(0, 1, 11), q[:, k]) for k in range(3)], 1); a = np.arange(m) * 2.39996 + g.uniform(0, 6); o = np.c_[np.cos(a), np.sin(a), .25 + 0 * a]; e = p + nrm(o) * .07; spikes(b, p, e, .0024, CELL["stalk_green"], .3, .4, f, seed)
    for w, l in ((0., 1.), (-1.15, .8), (1.15, .8)): d = np.c_[np.cos(a + w), np.sin(a + w), -.22 + 0 * a]; leaves(b, e, nrm(d), UP + o * .3, l * g.uniform(.085, .125, m), l * .074, CELL[cell], LEAF8, .25, UP, .5, .2, .6, f, g.random(m), curl=.08)
    for i in range(fruit_): k = g.uniform(.62, .99); s_ = A([np.interp(k, np.linspace(0, 1, 11), q[:, j]) for j in range(3)]); c_ = s_ + A([g.normal(0, .036), g.normal(0, .036), -.035]); spikes(b, [s_], [c_ + (0, 0, .004)], .0016, CELL["stalk_green"], .3, .5, f, i); ball(b, c_, .0105, "fruit_red", key_seed(seed, "f", i), 1, 1.15, phase=f)
    return b
def net(b, O, eu, ev, L, H, pitch, r, seed, sag=.03, keep=None, n0=None):
    """Knotted cord net over a rectangle O + eu * L + ev * H, slack in the middle along n0."""
    O, eu, ev = A(O, float), unit(eu), unit(ev); nn = unit(n0) if n0 is not None else np.cross(eu, ev); nu, nv = max(2, int(round(L / pitch))), max(2, int(round(H / pitch))); f = lambda u, v: O + eu * (u * L)[:, None] + ev * (v * H)[:, None] + nn * (sag * (np.sin(np.pi * np.clip(u, 0, 1)) * np.sin(np.pi * np.clip(v, 0, 1))) + .008 * np.sin(u * 23 + v * 17 + seed % 7))[:, None]; P0, P1 = [], []
    U, V = np.meshgrid(np.arange(nu + 1) / nu, np.arange(nv + 1) / nv, indexing="ij"); K = np.arange(U.size).reshape(U.shape); E = np.vstack([np.c_[K[:-1].ravel(), K[1:].ravel()], np.c_[K[:, :-1].ravel(), K[:, 1:].ravel()]]); P = f(U.ravel(), V.ravel())
    if keep is not None: k = keep(P); E = E[k[E].all(1)]
    return cords(b, P[E[:, 0]], P[E[:, 1]], r, seed)
def cords(b, P0, P1, r, seed, mat=ROPE):
    """Many short straight cords as three-sided prisms."""
    P0, P1 = A(P0, float), A(P1, float); d = P1 - P0; L = np.linalg.norm(d, axis=1); d = d / L[:, None]; a = np.where(np.abs(d[:, 2:]) > .9, X, Z); s = nrm(np.cross(d, a)); t = np.cross(d, s); th = np.arange(3) * 2 * np.pi / 3; o = s[:, None] * np.cos(th)[None, :, None] + t[:, None] * np.sin(th)[None, :, None]; n = len(d); V = np.concatenate([P0[:, None] + o * r, P1[:, None] + o * r], 1).reshape(-1, 3); F = np.concatenate([(np.arange(n) * 6)[:, None] + A([k, (k + 1) % 3, (k + 1) % 3 + 3, k + 3]) for k in range(3)]).astype(int); T = TILE_M[mat]; g = np.random.default_rng(seed); o_ = g.random((n, 2)); U = np.concatenate([np.stack([np.c_[0 * L, 0 * L + k / 3 * .02], np.c_[0 * L, 0 * L + (k + 1) / 3 * .02], np.c_[L, 0 * L + (k + 1) / 3 * .02], np.c_[L, 0 * L + k / 3 * .02]], 1) / T + o_[:, None] for k in range(3)]); C = np.zeros((len(V), 4)); C[:, 2] = .35; C[:, 3] = np.repeat(g.random(n), 6); return b.add(V, F, U, C, mat)
def pane(b, pts, seed, t=.004):
    """Flat glass over three or four corners."""
    p = A(pts, float); e = unit(p[1] - p[0]); n = unit(np.cross(p[1] - p[0], p[-1] - p[0])); u = np.cross(n, e); return prism(b, np.stack([(p - p[0]) @ e, (p - p[0]) @ u], 1), (p[0] + n * t / 2, np.stack([e, u, n], 1)), t, PANE, seed)
