"""Bodies shared by the high-water, low-water and overgrown versions: the 3 m stream family of Batch_003 (same end profile, same seam stones) and the masonry pieces, each with hooks to leave out, shift or tilt single stones."""
from water_parts import *
import water_parts as P_
from ground_hulls import ground_hulls
from way_tint import tint_instance

WEED = tint_instance(REED, "Weed", (.52, .40, .27), False); DEADREED = tint_instance(REED, "Dead", (1.75, 1.30, 1.05), False); MUD = tint_instance(SILT, "Wet", (1.28, 1.20, 1.08), False)
S_HI, S_LO = -.05, -.37                                                  # stream family: brim-full and low summer level; ordinary level is S_WL = -.18
core.RING_ENDS.update({TIMBER, SILVER})
LOD_ = "Nanite on; without Nanite LOD1 50 % at 15 m, LOD2 20 % at 35 m"
PV4 = dict(az=-150, eye=1.75)

# =====================================================================================
# LOOSE THINGS ON A SURFACE
# =====================================================================================
def zfun(f): return lambda x, y: float(np.ravel(f(np.array([float(x)]), np.array([float(y)])))[0])
def spots_of(seed, n, fn, tries=40):
    """n random points fn(rng) -> (x, y) or None."""
    g = np.random.default_rng(seed); out = []; t = 0
    while len(out) < n and t < n * tries:
        t += 1; q = fn(g)
        if q is not None: out.append(q)
    return out
def dead_leaves(b, seed, P, zf, size=(.03, .065), lift=.006, cells=("dead_brown", "dead_tan"), mp=None):
    g = np.random.default_rng(seed); z = zfun(zf); Q = [(*((x, y) if mp is None else mp(x, y)[:2]), z(x, y) + lift + g.uniform(0, .010)) for x, y in P]; n = len(Q)
    if not n: return b
    a = g.uniform(0, 6.283, n); d = np.stack([np.cos(a), np.sin(a), g.uniform(-.12, .22, n)], 1); up = np.stack([g.normal(0, .25, n), g.normal(0, .25, n), np.ones(n)], 1); L = g.uniform(*size, n); return leaves(b, A(Q), d, up, L, L * g.uniform(.5, .7, n), np.array([CELL[cells[int(i)]] for i in g.integers(len(cells), size=n)]), LEAF8, .15, UP, .4, .15, 0., 0.)
def twigs(b, seed, P, zf, L=(.12, .45), r=(.003, .008), az=None, mp=None, lift=.004, mat=TIMBER, wet=.4):
    g = np.random.default_rng(seed); z = zfun(zf)
    for i, (x, y) in enumerate(P):
        a = g.uniform(0, 6.283) if az is None else az + g.normal(0, .35); l = g.uniform(*L); t = np.linspace(-.5, .5, 6); c = g.uniform(-.25, .25); sx, sy = x + np.cos(a + c * t * 3) * l * t, y + np.sin(a + c * t * 3) * l * t; rr = g.uniform(*r); p = [(*((u, v) if mp is None else mp(u, v)[:2]), z(u, v)) for u, v in zip(sx, sy)]; p = A(p); m = np.linspace(p[0, 2], p[-1, 2], 6); p[:, 2] = np.maximum(p[:, 2], m) + rr + lift; tube(b, p, np.linspace(rr, rr * .45, 6), mat, 5, key_seed(seed, i), amp=rr * .25, freq=30, wet=wet, grime=.8)
def wrack(b, seed, L, yf, zf, n=60, w=.07, mp=None, wet=.5, x0=.12):
    """Drift line left by high water: broken stems, leaves and twigs along y = yf(x)."""
    on = lambda g: (lambda x: (x, float(yf(x)) + g.normal(0, w)))(g.uniform(x0, L - x0)); twigs(b, seed, spots_of(seed, n // 3, on), zf, (.10, .34), (.002, .006), 0., mp, wet=wet); dead_leaves(b, seed + 1, spots_of(seed + 1, n, on), zf, mp=mp); g = np.random.default_rng(seed + 2)
    stems(b, seed + 3, spots_of(seed + 3, n // 2, on), zf, (.12, .36), mp=mp)
def stems(b, seed, P, zf, L=(.12, .36), r=(.0018, .0035), az=0., mp=None, mat=DEADREED, lift=.003, spread=.4):
    """Flattened dead stems."""
    g = np.random.default_rng(seed); z = zfun(zf)
    for i, (x, y) in enumerate(P):
        a, l = (g.uniform(0, 6.283) if az is None else az + g.normal(0, spread)), g.uniform(*L); t = np.linspace(-.5, .5, 5); u, v = x + math.cos(a) * l * t, y + math.sin(a) * l * t; p = A([(*((p_, q_) if mp is None else mp(p_, q_)[:2]), z(p_, q_) + lift + g.uniform(0, .008)) for p_, q_ in zip(u, v)]); tube(b, p, g.uniform(*r), mat, 4, key_seed(seed, i), caps=False, grime=.4)
def log(b, P, r0, r1, seed, stubs=5, mat=TIMBER, wet=.5, moss=.25, amp=.10, n=26):
    """Drifted trunk: knotty, with broken branch stubs."""
    P = A(P, float); t = np.linspace(0, 1, len(P)); q = np.linspace(0, 1, n); C = np.stack([np.interp(q, t, P[:, k]) for k in range(3)], 1)
    for _ in range(3): C[1:-1] = .25 * C[:-2] + .5 * C[1:-1] + .25 * C[2:]
    g = np.random.default_rng(seed); C = C + np.stack([noise3(np.c_[q * 5, 0 * q, 0 * q + k] + g.uniform(-9, 9, 3), 7) for k in range(3)], 1) * r0 * .5; R = np.interp(q, [0, 1], [r0, r1]) * (1 + .14 * noise3(np.c_[q * 14, 0 * q, 0 * q], seed % 97)); tube(b, C, R, mat, 14, seed, amp=r0 * amp, freq=9., wet=wet, moss=moss, grime=.7); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]
    for k in range(stubs):
        i = int(g.uniform(.12, .92) * n); s = np.cross(T[i], g.normal(size=3)); s /= np.linalg.norm(s); s[2] = abs(s[2]) * .8 + .1; l = g.uniform(1.6, 6.) * R[i]; d = s * .8 + T[i] * .55; tube(b, [C[i] + d * l * u + (0, 0, -.12 * l * u * u) for u in np.linspace(0, 1, 6)], np.linspace(R[i] * g.uniform(.28, .5), R[i] * .12, 6), mat, 8, key_seed(seed, "s", k), amp=.004, freq=20, wet=wet * .6, moss=moss, grime=.7)
    return C
def weed(b, P, seed, zf, L=(.2, .55), w=(.007, .018), az=0., spread=.45, n=9, lift=.006, wave=.8, mat=WEED, wet=.85, lim=None, mp=None):
    """Flat ribbons of weed that lie on the ground or float along a direction. zf(x, y) = surface they rest on."""
    g = np.random.default_rng(seed)
    for i, (x, y) in enumerate(P):
        l = g.uniform(*L); a = (g.uniform(0, 6.283) if az is None else az) + g.normal(0, spread); t = np.linspace(0, 1, n); h = a + wave * np.sin(t * g.uniform(3, 6) + i) * t; hx, hy = x + np.r_[0, np.cumsum(np.cos(h[1:]))] * l / (n - 1), y + np.r_[0, np.cumsum(np.sin(h[1:]))] * l / (n - 1)
        if lim is not None and (hx.min() < lim[0] or hx.max() > lim[1]): continue
        W_ = g.uniform(*w) * np.sin(np.pi * (t * .86 + .12)) ** .6; nx, ny = -np.sin(h), np.cos(h); X, Y = np.stack([hx - nx * W_, hx, hx + nx * W_], 1), np.stack([hy - ny * W_, hy, hy + ny * W_], 1); Z = np.asarray(zf(X, Y), float) + lift + g.uniform(0, .008) + .004 * np.sin(t * 9 + i)[:, None] + A([0, .004, 0])
        if mp is not None: q = [[mp(u, v)[:2] for u, v in zip(p, r)] for p, r in zip(X, Y)]; X, Y = A(q)[..., 0], A(q)[..., 1]
        pfield(b, X, Y, Z, vcol(X, wet, 0., .35 + .4 * g.random(), g.random()), [mat], UV=np.stack([np.repeat(t[:, None] * l, 3, 1), np.repeat([[0, W_.max(), 2 * W_.max()]], n, 0)], -1))
def swept_grass(b, seed, P, zf, az=0., H=(.12, .30), n=14, R=.05, tilt=(.7, 1.25), cells=("grass_river", "grass_coast"), mp=None, w=.006):
    """Grass that the current has combed downstream."""
    g = np.random.default_rng(seed); z = zfun(zf)
    for i, (x, y) in enumerate(P):
        q, a = disc(key_seed(seed, i), n, R); h = az if mp is None else az + mp(x, y)[2]; X, Y = (x, y) if mp is None else mp(x, y)[:2]; blades(b, q + (X, Y, z(x, y) - .012), h + g.normal(0, .35, n), g.uniform(*tilt, n), g.uniform(.15, .6, n), g.uniform(.6, 1.1, n) * g.uniform(*H), g.uniform(.7, 1.3, n) * w, CELL[cells[int(g.integers(len(cells)))]], key_seed(seed, "b", i), 3)
def tussock(b, p, seed, r=.20, h=.55, n=130, cells=("grass_river", "grass_coast", "grass_dry"), root=True, skirt=.35, w=.007):
    """Sedge tussock: a stool of old leaf bases, a green fountain above and a skirt of dead leaves."""
    g = np.random.default_rng(seed); p = A(p, float)
    if root:                                               # the stool: uneven, mossy, hidden behind two rows of old leaves that hang down its side
        blob(b, p + (0, 0, h * .07), (r * .74, r * .69, h * .27), PEAT, key_seed(seed, "r"), 4, amp=.26, freq=6., flat_bottom=-.7, moss=.95, grime=.6); m = int(n * .45)
        for t, z0, l in ((.55, .30, .46), (.66, .20, .34)): a = g.uniform(0, 6.283, m); q = np.stack([np.cos(a) * r * t, np.sin(a) * r * t, 0 * a], 1); blades(b, q + p + (0, 0, h * z0), a + g.normal(0, .25, m), g.uniform(1.3, 1.9, m), g.uniform(1.0, 1.5, m), g.uniform(.7, 1.2, m) * h * l, g.uniform(.8, 1.4, m) * w, CELL["grass_dry"], key_seed(seed, "o", t), 4)
    q, a = disc(key_seed(seed, 1), n, r * .62); blades(b, q + p + (0, 0, h * .30), a + g.normal(0, .35, n), g.uniform(.05, .75, n), g.uniform(.6, 1.7, n), g.uniform(.65, 1.15, n) * h * 1.25, g.uniform(.7, 1.3, n) * w, np.array([CELL[cells[int(i)]] for i in g.choice(len(cells), n, p=([.6, .3, .1] if len(cells) == 3 else None))]), key_seed(seed, 2), 5)
    k = int(n * skirt)
    if k: q, a = disc(key_seed(seed, 3), k, r * .7, .3); blades(b, q + p + (0, 0, h * .30), a, g.uniform(1.1, 1.7, k), g.uniform(.6, 1.2, k), g.uniform(.5, .9, k) * h, g.uniform(.7, 1.3, k) * w, CELL["grass_dry"], key_seed(seed, 4), 4)
def cress(b, seed, P, z, size=(.018, .040), cells=("shade", "creeper"), n=9, R=.10, lift=.012):
    """Mats of small round leaves that float on or stand just above slow water."""
    g = np.random.default_rng(seed); Q = []
    for i, (x, y) in enumerate(P): q, _ = disc(key_seed(seed, i), n, R * g.uniform(.7, 1.3)); h = z(x, y) if callable(z) else z; Q += [(x + u, y + v, h + g.uniform(.2, 1.) * lift) for u, v, _ in q]
    Q = A(Q); m = len(Q); a = g.uniform(0, 6.283, m); L = g.uniform(*size, m); leaves(b, Q, np.stack([np.cos(a), np.sin(a), g.uniform(-.05, .35, m)], 1), np.stack([g.normal(0, .2, m), g.normal(0, .2, m), np.ones(m)], 1), L, L * .85, np.array([CELL[cells[int(i)]] for i in g.integers(len(cells), size=m)]), LEAF_HEART, .10, UP, .5, .10, .2, g.random(m))
def shoots(b, seed, P, zf, H=(.2, .7), cells=("willow", "pale"), n=(5, 11), L=.07, W=.018, mp=None):
    """Upright leafy stems: willowherb, young alder and other pioneers."""
    g = np.random.default_rng(seed); z = zfun(zf)
    for i, (x, y) in enumerate(P):
        h = g.uniform(*H); X, Y = (x, y) if mp is None else mp(x, y)[:2]; c = arc((X, Y, z(x, y) - .02), g.uniform(0, 6.283), g.uniform(0, .22), g.uniform(-.1, .35), h, 9); f = g.random(); spikes(b, c[:-1], c[1:] + (c[1:] - c[:-1]) * .06, np.linspace(.0042, .0016, 8) * (.6 + h), CELL["stalk_red" if g.random() < .5 else "stalk_green"], .3, .4, f, key_seed(seed, i)); k = int(g.integers(*n) * (.7 + h)) * 2; t = np.linspace(.12, .98, k); p = np.stack([np.interp(t, np.linspace(0, 1, 9), c[:, j]) for j in range(3)], 1); a = np.arange(k) * 2.39996 + f * 6; s = np.interp(t, [0, .4, 1], [.75, 1., .45]) * L * (.7 + .5 * h); leaves(b, p, np.stack([np.cos(a), np.sin(a), np.interp(t, [0, 1], [.25, .9])], 1), UP, s, s * W / L * g.uniform(.85, 1.2, k), CELL[cells[i % len(cells)]], LEAF_LONG, .22, UP, .45, .15, .6, f)
def moss_pads(b, seed, P, zf, r=(.05, .14), h=.35, wet=.4, mp=None, grime=.2):
    g = np.random.default_rng(seed); z = zfun(zf)
    for i, (x, y) in enumerate(P): q = g.uniform(*r); X, Y = (x, y) if mp is None else mp(x, y)[:2]; blob(b, (X, Y, z(x, y) - q * .05), (q, q * g.uniform(.6, 1.), q * h * g.uniform(.7, 1.2)), MOSS, key_seed(seed, i), 3, amp=.30, freq=2.4, flat_bottom=-.2, wet=wet * .35, grime=grime)
def moss_wall(b, seed, P, out, r=(.05, .13), t=.35, wet=.7):
    """Moss cushions on a steep face. P = points on it, out = its normal (one, or one per point)."""
    g = np.random.default_rng(seed); O = np.broadcast_to(A(out, float), (len(P), 3))
    for i, p in enumerate(P): q = g.uniform(*r); a = math.atan2(O[i][1], O[i][0]); blob(b, A(p, float) + O[i] * q * t * .15, (q * t, q, q * g.uniform(.7, 1.1)), MOSS, key_seed(seed, i), 3, amp=.28, freq=2.2, R=rot("z", a), wet=wet * .35, moss=.6, grime=.2)
def cracked(b, x0, x1, y0, y1, zf, seed, pitch=.13, gap=.008, edge=.0, t=.022, mat=DRYSILT, ok=None, curl=.010, spacing=.04):
    """Dried mud: separate plates with raised rims on the surface zf. ok(x, y) -> bool or None."""
    g = np.random.default_rng(seed); nx, ny = max(2, int((x1 - x0) / pitch)), max(2, int((y1 - y0) / pitch)); S = A([((i + .5 + g.uniform(-.44, .44)) * (x1 - x0) / nx + x0, (j + .5 + g.uniform(-.44, .44)) * (y1 - y0) / ny + y0) for i in range(nx) for j in range(ny) if g.random() > .22]); Z = zfun(zf); n = 0          # dropped seeds: small plates next to big ones
    for i, c in enumerate(S):
        if ok is not None and not ok(*c): continue
        near = np.argsort(((S - c) ** 2).sum(1))[1:18]; w = pitch * 1.9; p = rect(max(x0, c[0] - w), min(x1, c[0] + w), max(y0, c[1] - w), min(y1, c[1] + w))
        for j in near:
            d = S[j] - c; l = np.linalg.norm(d); p = clip_poly(p, d / l, float((S[j] + c) @ d / l / 2))
            if p is None: break
        if p is None: continue
        r = np.random.default_rng(key_seed(seed, i)); p = inset_poly(p, gap * r.uniform(.25, .75))
        if p is None or poly_area(p) < .0016: continue
        q = PBuf(); m = poly_centroid(p); stone(q, p - m, GROUND, 0., t, mat, key_seed(seed, i, "p"), spacing, rr=.0035, dome=-curl, amp=.0022, freq=16, corner=.003, back=False, wet=0., moss=0., grime=.12 + .25 * r.random(), wob=.05); e = .03; gx, gy = (Z(m[0] + e, m[1]) - Z(m[0] - e, m[1])) / 2 / e, (Z(m[0], m[1] + e) - Z(m[0], m[1] - e)) / 2 / e; h = Z(*m) + t * r.uniform(.30, .62); b.merge(q.deform(lambda V: np.c_[V[:, 0] + m[0], V[:, 1] + m[1], V[:, 2] + h + V[:, 0] * gx + V[:, 1] * gy])); n += 1
    return n
def sub(b, fn, t=(0, 0, 0), R=None, c=(0, 0, 0)):
    """Runs fn(buffer) and adds the result turned about c and moved by t."""
    q = PBuf(); fn(q)
    if not q.V: return b
    c, t = A(c, float), A(t, float)
    if R is not None: q.xform(np.eye(3), -c); q.xform(R, c + t)
    elif np.any(t): q.xform(np.eye(3), t)
    return b.merge(q)
def tilt(x=0., y=0., z=0.): return rot("z", z) @ rot("y", y) @ rot("x", x)

# =====================================================================================
# STREAM FAMILY (3 m wide, 0.44 m deep, z = 0 at bank grade)
# =====================================================================================
def st_col(L, wet=0.):
    def fn(V, N, cav, C): return bank_col(V[:, 0], V[:, 1], V[:, 2], L) + np.stack([wet * win(V[:, 0], L), 0 * cav, .22 * np.clip(cav, 0, 1), 0 * cav], 1)
    return fn
def st_mat(L, turf=0., silt=None, seed=5101, lo=-.13):
    """0 pebbles, 1 earth, 2 turf, 3 silt. The first two follow the older pieces, turf and silt fade out towards both ends."""
    def fn(c, n):
        s, y, z = c.T; m = np.where(z > lo + .07 * pn(s, y, L, 3.2, 1414, 2), 1, 0); w = win(s, L, .7)
        if turf: m = np.where((z > -.10) & (w * (turf + .8 * n2(s, y, 1.6, seed, 3)) > .30), 2, m)
        if silt is not None: m = np.where(silt(s, y, z) > 0, 3, m)
        return m
    return fn
def stream(b, zf, L=4., turf=0., silt=None, silt_mat=MUD, bend=None, mp=None, step=.05, wet=0., seed=5101, seams=True):
    ground(b, 0, L, -1.5, 1.5, step, zf, (RPEB, EARTH, GRASS, silt_mat), st_mat(L, turf, silt, seed), st_col(L, wet), bend=bend)
    if seams: seam_stones(b, (0., L), mp)
    return b
def chan(Y, a=1.0, c=1.5): return 1 - sstep(a, c, np.abs(Y))
def st_ret(b, notes, wl, hull=None, view=None, close=None, **k):
    r = dict(buf=b, clips=tile_clips(0, 4), module=(4, 0, 0), tiles=("x",), pivot="upstream end on the channel centre line, z = 0 at bank grade; flow is +X", connections=stream_conns((4, 0, 0), (1, 0, 0), wl), water_level=wl, notes=notes, view=view or dict(PV4), close=close or dict(at=(2, 0, -.3), dist=2.2, pitch=30)); r["hulls"] = ground_hulls(b, 0, 4, -1.5, 1.5, tol=.06, most=30) if hull is None else hull; r["view"].setdefault("outline", rect_outline(.005, 3.995, -1.495, 1.495)); r.update(k); return r
def st_sheet(wl, zf, ob, seed, note, origin, L=4., speed=.35, chop=1., foam=None, full=.45, wl1=None, conns=None, over=.035, mp=None, n=(81, 61), role=None):
    """Water sheet over a stream piece; wl1 = level at the downstream end when the water falls along the piece."""
    b = PBuf(); X, Y = np.meshgrid(np.linspace(0, L, n[0]), np.linspace(-1.5, 1.5, n[1]), indexing="ij"); w = win(X, L); W1 = wl + 0 * X if wl1 is None else wl + (wl1 - wl) * sstep(.45, L - .45, X); Z = W1 + w * chop * (.007 * n2(X, Y, 2.2, seed) + .004 * n2(X, Y, 6, seed + 1, 1)); f = np.zeros(X.shape)
    for o in ob: f = np.maximum(f, rings(X, Y, [o], float(np.interp(o[0], X[:, 0], W1[:, 0]))))
    if foam is not None: f = np.maximum(f, foam(X, Y))
    f = f * w; q = PBuf(); UX, UY = X, Y
    if mp is not None: M = A([[mp(s, y)[:2] for s, y in zip(p, r)] for p, r in zip(X, Y)]); UX, UY = M[..., 0], M[..., 1]
    water(b, UX, UY, Z, zf(X, Y), np.stack([X * round(L) / L, Y], -1), speed + .25 * f, f, full=full, over=over); c = stream_conns((4, 0, 0), (1, 0, 0), wl) if conns is None else conns
    if wl1 is not None: c = c + [("water_level_out", (L, 0, wl1), (1, 0, 0))]
    return wres(b, "same origin as " + origin, wl, c, note, module=(4, 0, 0) if mp is None else None)

# bend, 45 degrees to the left, centre-line radius 6 m
B_R, B_A = 6., math.pi / 4; B_L = B_R * B_A; B_E = (4.2426, 1.7574, 0)
def bend_map(s, y): a = s / B_R; return (B_R - y) * math.sin(a), B_R - (B_R - y) * math.cos(a), a
def bend_xyz(V): a = V[:, 0] / B_R; r = B_R - V[:, 1]; return np.stack([r * np.sin(a), B_R - r * np.cos(a), V[:, 2]], 1)
def bend_inv(V): r = np.hypot(V[:, 0], B_R - V[:, 1]); return np.arctan2(V[:, 0], B_R - V[:, 1]) * B_R, B_R - r
B_OL = A([bend_map(s, -1.5)[:2] for s in np.linspace(0, B_L, 16)] + [bend_map(s, 1.5)[:2] for s in np.linspace(B_L, 0, 16)])
def bend_hulls(zf, ys=(-1.5, -1.3, -.9, -.3, .4, 1.0, 1.5), n=6):
    S = np.linspace(0, B_L, n); lo = -1.1; H = []
    for s0, s1 in zip(S[:-1], S[1:]):
        for y0, y1 in zip(ys[:-1], ys[1:]):
            P = [(s, y) for s in (s0, s1) for y in (y0, y1)]; H.append([(*bend_map(s, y)[:2], z) for s, y in P for z in (lo, max(lo + .05, float(np.mean(zf(np.full(5, s) + (np.linspace(0, .3, 5) if s == s0 else -np.linspace(0, .3, 5)), np.full(5, y))))))])
    return H
def bend_ret(b, zf, notes, wl, **k):
    r = dict(buf=b, clips=[((0, 0, 0), (-1, 0, 0), False), ((B_E[0], B_E[1], 0), (math.cos(B_A), math.sin(B_A), 0), False)], hulls=bend_hulls(zf), pivot="upstream end on the centre line, z = 0 at bank grade; flow enters along +X and leaves turned 45 degrees left (+Y)", connections=stream_conns(B_E, (.7071, .7071, 0), wl), water_level=wl, notes=notes, view=dict(az=75, eye=1.75, fig=(3.9, -.9), cube=(.3, -2.3), outline=B_OL), close=dict(at=(2.6, -.3, -.3), dist=2.4, pitch=30, az=60)); r.update(k); return r

# =====================================================================================
# 0143 DITCH (2.0 m wide, 0.75 m deep, pitched stone)
# =====================================================================================
D_SL = math.hypot(.72, .745); D_S, D_C = .745 / D_SL, .72 / D_SL
def pitched(b, fr, v0, v1, off, seed, pitch=.29, mats=(LIME, LIME, SHORE, BASALT), hook=None, top=None, **k):
    """Hand-pitched rubble on a plane, periodic over 4 m in u, clipped to v0..v1. top(u) = other upper edge, hook(i, centre) -> None or (shift along the normal, tilt, slide down the slope)."""
    k = dict(dict(depth=.15, spacing=.036, rr=.030, dome=.016, amp=.011, freq=8, corner=.022, chips=.016, tilt=.09, wob=.10, back=False), **k); O, R = fr
    for poly, i in periodic_cells(4., pitch, seed, relax=1):
        p = poly + (2., off); q = p.mean(0); p = clip_poly(clip_poly(p, (0, -1), -v0), (0, 1), v1 if top is None else min(v1, float(top(q[0]))))
        if p is None: continue
        r = np.random.default_rng(key_seed(seed, i)); p = inset_poly(p, r.uniform(.004, .013))
        if p is None or poly_area(p) < .006: continue
        h = (0., 0., 0.) if hook is None else hook(i, poly_centroid(p))
        if h is None: continue
        w0 = r.uniform(-.014, .022); m = mats[int(r.integers(len(mats)))]; ms = .5 if r.random() < .35 else .15
        if h == (0., 0., 0.): stone(b, p, fr, w0, mat=m, seed=key_seed(seed, i, "s"), moss=ms, **k)
        else: c = poly_centroid(p); C = O + R @ A([c[0], c[1], 0.]); a = R[:, 0]; T = R @ (np.eye(3) if not h[1] else rot("x", h[1]) @ rot("y", h[1] * .6)) @ R.T; sub(b, lambda q_: stone(q_, p, fr, w0, mat=m, seed=key_seed(seed, i, "s"), moss=ms, **k), R[:, 2] * h[0] - R[:, 1] * h[2], T, C)
def ditch(b, bed=None, hook=None, tops=(None, None), wl=-.64, seed0=14300, invert=True, moss=.45, soil=None):
    """Both slopes and the invert of the ditch. hook(side, i, centre); tops = upper edge per side (+Y, -Y)."""
    ys = A([-1.0, -.97, -.93, -.86, -.72, -.55, -.38, -.24, -.19, -.08, .08, .19, .24, .38, .55, .72, .86, .93, .97, 1.0]); X, Y = np.meshgrid(np.linspace(0, 4, 61), ys, indexing="ij"); Z = np.interp(np.abs(Y), [0, .19, .90, .95, 1.], [-.80, -.80, -.055, -.01, 0.]) + .018 * pn(X, Y, 4., 3, 1431) * sstep(1., .9, np.abs(Y))
    if soil is not None: Z = Z + soil(X, Y)
    pfield(b, X, Y, Z, bank_col(X, Y, Z * .1, 4.), [GRIT, EARTH], np.where(fmid(np.abs(Y)) > .91, 1, 0)); hk = lambda s: None if hook is None else (lambda i, c: hook(s, i, c))
    pitched(b, frame((0, .18, -.75), (0, -D_S, D_C)), 0, D_SL + .05, 1.0, seed0 + 1, hook=hk(1), top=tops[0]); pitched(b, frame((4, -.18, -.75), (0, D_S, D_C)), 0, D_SL + .05, 1.0, seed0 + 2, hook=hk(-1), top=tops[1])
    if invert: pitched(b, (A([0, 0, -.755]), np.eye(3)), -.185, .185, 0., seed0 + 3, pitch=.25, dome=.010, tilt=.04)
def d_z(x, y): return np.interp(np.abs(y), [0, .19, .90, 1.], [-.74, -.74, -.02, 0.])
D_HULL = [[(-1, -.95), (-1, 0), (-.92, 0), (-.18, -.74), (-.18, -.95)], [(-.2, -.95), (-.2, -.74), (.2, -.74), (.2, -.95)], [(1, -.95), (1, 0), (.92, 0), (.18, -.74), (.18, -.95)]]
def d_ret(b, notes, wl, **k):
    r = dict(buf=b, clips=tile_clips(0, 4), hulls=yz_hulls(D_HULL, [(0, 0, 0), (4, 0, 0)]), module=(4, 0, 0), tiles=("x",), pivot="start of the run on the centre line, z = 0 at field grade; flow is +X", connections=stream_conns((4, 0, 0), (1, 0, 0), wl), water_level=wl, notes=notes, view=dict(az=-160, outline=rect_outline(0, 4, -.99, .99)), close=dict(at=(2, .3, -.45), dist=2., az=-120, pitch=38)); r.update(k); return r

# =====================================================================================
# 0152 CHUTE (4 m, 0.80 m drop, eight steps)
# =====================================================================================
CH_S, CH_N = .2, 8
def chute(b, seed, step=None, kerb=None, verge=True, notch=0., kh=.40, vz=None):
    """step(k, half) and kerb(side, i, x) -> None or (shift, rotation). notch = width of a low-flow groove between the two halves of every step."""
    g = np.random.default_rng(seed)
    for k in range(CH_N):
        x, z = k * .5, -(k * .10) - .10; w = g.uniform(-.06, .10) if not notch else .02 * math.sin(k * 1.9)
        for y0, y1, t in ((-.31, w - notch / 2, 0), (w + notch / 2, .31, 1)):
            h = ((0, 0, 0), None) if step is None else step(k, t); a = g.uniform(-.006, .006), g.uniform(-.02, .02), g.random()
            if h is None: continue
            c = (x + .28, (y0 + y1) / 2, z - .065 + a[0]); sub(b, lambda q: block(q, (.60, y1 - y0 - .010, .13), c, rot("y", -.035) @ rot("z", a[1]), LIME if a[2] < .7 else BASALT, key_seed(seed, k, t), r=.020, step=.045, amp=.007, freq=8, chips=.018, moss=.3, grime=.6), h[0], h[1], c)
    for sd in (-1, 1):
        x = 0.
        for i, l in enumerate(split_len(4., .34, .62, np.random.default_rng(key_seed(seed, "e", sd)))):
            m = x + l / 2; r = np.random.default_rng(key_seed(seed, sd, i)); h = ((0, 0, 0), None) if kerb is None else kerb(sd, i, m); c = (m, sd * .395, -CH_S * m - .20 + .075 + (kh - .40) / 2 + r.uniform(-.014, .016)); x += l
            if h is not None: sub(b, lambda q: block(q, (l - .010, .15 + r.uniform(-.015, .015), kh), c, rot("y", math.atan(CH_S)) @ rot("x", r.uniform(-.03, .03)), LIME, key_seed(seed, "es", sd, i), r=.024, step=.05, amp=.009, freq=7, chips=.022, moss=.45, grime=.55), h[0], h[1], c)
        if verge:
            X, Y = np.meshgrid(np.linspace(0, 4, 61), np.linspace(.42, .80, 9) if sd > 0 else np.linspace(-.80, -.42, 9), indexing="ij"); Z = -CH_S * X + (.80 - np.abs(Y)) / .38 * (.035 + .05 * pn(X, Y, 4., 2.2, 1521)) + (0 if vz is None else vz(X, Y)); pfield(b, X, Y, Z, vcol(X, .1, .55 + .8 * pn(X, Y, 4., 2., 1522), .4), [EARTH]); r = np.random.default_rng(key_seed(seed, "v", sd))
            for i in range(9): px, py = r.uniform(.15, 3.85), sd * r.uniform(.53, .70); rock(b, px, py, -CH_S * px + .02 + (0 if vz is None else float(vz(A([px]), A([py]))[0])), r.uniform(.05, .12), key_seed(seed, "r", sd, i), mat=SHORE, facet=.2, sink=.38, moss=.5)
    return b
CH_HULL = [[(x, y, z) for x, d in ((0, 0), (4, -.8)) for y in (-.31, .31) for z in (d - .05 - .25, d - .05)]]
def ch_kerb_hulls(kh=.40): return [[(x, sd * y, z) for x, d in ((0, 0), (4, -.8)) for y in (.32, .47) for z in (d - .3, d + .07 + kh - .40)] for sd in (-1, 1)]
def ch_ret(b, notes, **k):
    r = dict(buf=b, clips=tile_clips(0, 4), hulls=CH_HULL + ch_kerb_hulls(), module=(4, 0, -.8), pivot="top of the run on the centre line, z = 0 at grade; water runs down +X", connections=stream_conns((4, 0, -.8), (1, 0, 0), -.09), water_level=-.09, notes=notes, ring_z=lambda x, y: -.2 * np.clip(x, -4, 9), view=dict(az=-32, outline=rect_outline(0, 4, -.79, .79)), close=dict(at=(1.6, 0, -.35), dist=2., az=-35, pitch=35)); r.update(k); return r

# =====================================================================================
# 0144 POND (quatrefoil, 3.8 m), 0145 CISTERN (4.0 x 2.6 m clear)
# =====================================================================================
Q_R = .8
def quatre(th, r=Q_R): p = (np.asarray(th) + np.pi / 4) % (np.pi / 2) - np.pi / 4; return Q_R * np.cos(p) + np.sqrt(np.maximum(r * r - (Q_R * np.sin(p)) ** 2, 0))
def arc_poly(c, r0, r1, a0, a1, n=3): t = np.linspace(a0, a1, n); return np.vstack([[c[0] + r0 * math.cos(a0), c[1] + r0 * math.sin(a0)], np.c_[c[0] + r1 * np.cos(t), c[1] + r1 * np.sin(t)], [c[0] + r0 * math.cos(a1), c[1] + r0 * math.sin(a1)]])
def pond_floor(b, seed, mat=RPEB, z=-.25, fn=None, moss=.35, wet=.95):
    t = np.linspace(-1.75, 1.75, 71); X, Y = np.meshgrid(t, t, indexing="ij"); R, T = np.hypot(X, Y), np.arctan2(Y, X); Z = z + .02 * n2(X, Y, 2.5, 1441) + .05 * sstep(.35, 0, quatre(T) - R) + (0 if fn is None else fn(X, Y)); pfield(b, X, Y, Z, vcol(X, wet, moss + .9 * n2(X, Y, 1.5, 1442), .6), [mat], keep=R < quatre(T) + .10)
def pond_ring(b, seed, hook=None, cope=None, ball=None, moss=.35, balls=True):
    """Drum courses, coping, cusp piers and ball finials. hook(q, course, k), cope(q, k), ball(q) -> None or (shift, rotation)."""
    g = np.random.default_rng(seed); H = [box_hull(-1.7, 1.7, -1.7, 1.7, -.4, -.25)]; no = ((0, 0, 0), None)
    for q in range(4):
        a = q * np.pi / 2; c = (Q_R * math.cos(a), Q_R * math.sin(a))
        for z1, dp, n, sh, r0, r1 in ((.285, .19, 7, 0, .815, 1.02), (.085, .19, 6, 1, .80, 1.035), (-.115, .24, 7, 2, .805, 1.05)):
            e = np.linspace(a - np.pi / 2, a + np.pi / 2, n + 1); e[1:-1] += g.uniform(-.04, .04, n - 1)
            for k in range(n):
                h = no if hook is None else hook(q, sh, k); dz = g.uniform(-.003, .003)
                if h is None: continue
                p = inset_poly(arc_poly(c, r0, r1, e[k], e[k + 1], 4), .003); m = poly_centroid(p); sub(b, lambda u: stone(u, p, GROUND, z1 + dz, dp, LIME, key_seed(seed, q, sh, k), .032, rr=.010, dome=.001, amp=.004, freq=12, corner=.008, chips=.008, wob=.012, moss=moss), h[0], h[1], (*m, z1 - dp / 2))
        e = np.linspace(a - np.pi / 2, a + np.pi / 2, 7)
        for k in range(6):
            h = no if cope is None else cope(q, k); dz = g.uniform(-.002, .002)
            if h is None: continue
            p = inset_poly(arc_poly(c, .775, 1.085, e[k], e[k + 1], 5), .0025); m = poly_centroid(p); sub(b, lambda u: stone(u, p, GROUND, .385 + dz, .10, LIME, key_seed(seed, "c", q, k), .028, rr=.022, dome=.004, amp=.0025, freq=11, corner=.008, chips=.009, wob=.008, moss=moss * .4, grime=.5), h[0], h[1], (*m, .335)); H.append([(x + h[0][0], y + h[0][1], z) for x, y in arc_poly(c, .80, 1.07, e[k], e[k + 1], 2) for z in (-.35, .39 + min(h[0][2], 0))])
        cx, cy = (Q_R + .17) * (math.cos(a) - math.sin(a)), (Q_R + .17) * (math.sin(a) + math.cos(a)); block(b, (.36, .36, .74), (cx, cy, .08), rot("z", a), LIME, key_seed(seed, "p", q), r=.018, step=.05, amp=.0035, chips=.012, moss=moss); block(b, (.42, .42, .085), (cx, cy, .492), rot("z", a), LIME, key_seed(seed, "pc", q), r=.020, step=.05, amp=.002, chips=.010, moss=.15); H.append(box_hull(cx - .2, cx + .2, cy - .2, cy + .2, -.35, .53)); hb = no if ball is None else ball(q)
        if hb is None: continue
        zz = A([.53, .545, .56, .585, .62, .665, .71, .745, .765, .772]); sub(b, lambda u: tube(u, np.c_[np.full(10, cx), np.full(10, cy), zz], [.10, .095, .055, .075, .108, .122, .108, .075, .035, .008], LIME, 20, key_seed(seed, "f", q), amp=.002, grime=.5, caps=False, v_rep=.4, moss=moss * .5), hb[0], hb[1], (cx, cy, .62)); H.append(box_hull(cx + hb[0][0] - .12, cx + hb[0][0] + .12, cy + hb[0][1] - .12, cy + hb[0][1] + .12, .5 + hb[0][2], .77 + hb[0][2]))
    return H
def pond_bowl(b, seed, moss=.35):
    zz = A([-.27, -.16, -.15, -.05, -.02, .10, .24, .34, .40, .455, .475, .485, .478, .45]); tube(b, np.c_[0 * zz, 0 * zz, zz], [.24, .24, .19, .175, .10, .085, .080, .095, .15, .235, .25, .24, .215, .08], LIME, 32, key_seed(seed, "ped"), amp=.004, freq=9, moss=moss, grime=.6, v_rep=1.); tube(b, [(0, 0, z) for z in (.44, .50, .545, .55)], [.028, .024, .021, .015], IRON, 14, 7, grime=.7); return [box_hull(-.2, .2, -.2, .2, -.25, .49)]
def pond_ret(b, H, notes, wl, **k):
    r = dict(buf=b, hulls=H, pivot="centre of the basin, z = 0 at paving grade", connections=[("water_level", (0, 0, wl), (0, 0, 1))], water_level=wl, grid=.5, notes=notes, view=dict(az=-112, ring=False, ground_z=0.), close=dict(at=(.9, -.9, .3), dist=2.1, az=-75, pitch=24)); r.update(k); return r

def cist_bed(X, Y): return np.where((Y < -.55) & (X > .04), np.maximum(-1.6, -.2 - .2 * np.floor((2. - X) / .28)), -1.6)
def cistern(b, seed=145, cope=None, step=None, moss=.3, skip_wall=None, wl=-.35, inlet=True):
    """Walls, floor, coping, seven steps, stone inlet. cope(side, x or y centre) and step(i) -> None or (shift, rotation)."""
    hs = [.27, .25, .29, .24, .27, .25]; z0 = -1.63; no = ((0, 0, 0), None)
    for O, out, L, k in (((-2, 1.3, 0), (0, -1, 0), 4., 0), ((2, -1.3, 0), (0, 1, 0), 4., 1), ((-2, -1.3, 0), (1, 0, 0), 2.6, 2), ((2, 1.3, 0), (-1, 0, 0), 2.6, 3)):
        st = courses(L, hs, .34, .62, key_seed(seed, k), 0, z0, periodic=False); st = st if skip_wall is None else [s for s in st if not skip_wall(k, (s[0] + s[1]) / 2, (s[2] + s[3]) / 2)]; wall_face(b, frame(O, out), st, depth=.16, joint=.010, rr=.012, dome=.005, amp=.004, chips=.008, spacing=.045, moss=moss, back=False); u = frame(O, out); prism(b, rect(-.2, L + .2, -1.65, -.06), (u[0] - A(out) * .03, u[1]), .20, GRIT, 3, grime=.8)
    wall_face(b, (A([-2, -1.3, -1.6]), np.eye(3)), courses(4., [.44, .42, .46, .40, .46, .42], .45, .85, 1455, periodic=False), depth=.08, joint=.012, rr=.010, dome=.002, amp=.004, chips=.008, spacing=.06, wet=1., moss=.3, back=False); prism(b, rect(-2.15, 2.15, -1.45, 1.45), (A([0, 0, -1.625]), np.eye(3)), .1, GRIT, 4, grime=.9)
    for i, (x0, x1, y0, y1, L) in enumerate(((-2.36, 2.36, -1.70, -1.27, 0), (-2.36, 2.36, 1.27, 1.70, 0), (-2.36, -1.97, -1.27, 1.27, 1), (1.97, 2.36, -1.27, 1.27, 1))):
        t = 0
        for j, l in enumerate(split_len(y1 - y0 if L else x1 - x0, .62, .95, np.random.default_rng(key_seed(146, i)))):
            a = (x0, x1, y0 + t, y0 + t + l) if L else (x0 + t, x0 + t + l, y0, y1); t += l; h = no if cope is None else cope(i, (a[2] + a[3]) / 2 if L else (a[0] + a[1]) / 2)
            if h is not None: sub(b, lambda q: stone_box(q, *a, -.07, .105, key_seed(147, i, j), r=.022, step=.05, chips=.013, amp=.004, moss=moss * .7, gap=.007), h[0], h[1], ((a[0] + a[1]) / 2, (a[2] + a[3]) / 2, .02))
    for i in range(7):
        z = -.2 * (i + 1); h = no if step is None else step(i)
        if h is not None: sub(b, lambda q: stone_box(q, 2. - .28 * (i + 1) - .02, 2., -1.29, -.55, z - .21, z, key_seed(148, i), r=.014, step=.055, chips=.012, amp=.004, moss=moss + .05, grime=.7), h[0], h[1], (2. - .14 * (i + 1), -.92, z - .1))
    if inlet: block(b, (.62, .26, .20), (-1.98, .6, .11), np.eye(3), LIME, key_seed(149), r=.02, step=.04, amp=.004, chips=.012, moss=.4, wet=.5); tube(b, [(-1.72, .6, .10), (-1.64, .6, .10), (-1.58, .6, .085)], [.038, .038, .042], IRON, 14, 3, grime=.8)
    return [box_hull(-2.36, 2.36, 1.28, 1.7, -1.7, .1), box_hull(-2.36, 2.36, -1.7, -1.28, -1.7, .1), box_hull(-2.36, -1.98, -1.28, 1.28, -1.7, .1), box_hull(1.98, 2.36, -1.28, 1.28, -1.7, .1), box_hull(-2, 2, -1.3, 1.3, -1.75, -1.6)] + [box_hull(2. - .28 * (i + 1), 2. - .28 * i, -1.29, -.55, -1.6, -.2 * (i + 1)) for i in range(7)]

# =====================================================================================
# 0157 CANAL EDGE (4 m, wall 1.9 m), 0159 MILLRACE (0.90 m clear), 0160 WEIR (4 m of crest)
# =====================================================================================
def canal(b, seed=0, cope=None, clip=None, posts=(1.0, 3.0), setts=None, moss=.35, back=None, bed=None, drain=True, wl=-.5, bed_mat=SILT, foot=True, core=None):
    """cope(i, x) -> None or (shift, rotation); clip(poly) cuts the wall; setts(x, y) -> bool keeps a sett; back(X, Y) = height added to the towpath strip; bed(X, Y) = canal bed."""
    L = 4.; hs = [.30, .27, .31, .26, .28, .27]; z0 = -1.92; no = ((0, 0, 0), None); wall_face(b, frame((0, 0, 0), (0, -1, 0)), courses(L, hs, .42, .86, 157, 0, z0), depth=.26, joint=.014, proud=.012, rr=.020, dome=.010, amp=.007, chips=.018, spacing=.042, moss=moss, mat=LIME, clip=clip); g = np.random.default_rng(seed); cps = []
    for x0, x1, zt in (((0., 4., -.18),) if core is None else core): block(b, (x1 - x0 - .002, .34, zt + 1.92), ((x0 + x1) / 2, .045 + .17, (zt - 1.92) / 2), mat=GRIT, r=.004, step=.6, amp=0, seed=1, grime=.95)
    for i, (a, c, _, _, sid) in enumerate(courses(L, [.235], .85, 1.35, 1571, 0, -.235, True)):
        r = np.random.default_rng(sid); h = no if cope is None else cope(i, (a + c) / 2); q0 = r.uniform(-.006, .006), r.uniform(-.004, .003)
        if h is None: continue
        sub(b, lambda q: block(q, (c - a - .010, .60, .235), ((a + c) / 2, .245 + q0[0], -.1175 + q0[1]), np.eye(3), LIME, sid, r=.040, step=.05, amp=.006, freq=7, chips=.024, moss=moss * .7, grime=.5), h[0], h[1], ((a + c) / 2, .245, -.12)); cps.append((a, c, not np.any(h[0]) and h[1] is None))
    ok = {round(c, 4) for _, c, k in cps if k} & {round(a, 4) for a, _, k in cps if k}
    for x in sorted(q for q in ok if .3 < q < 3.7): block(b, (.20, .045, .016), (x, .33, .003), np.eye(3), IRON, key_seed(1572, x), r=.004, step=.03, amp=.001, grime=.8); [block(b, (.03, .06, .018), (x + s * .095, .33, .004), np.eye(3), IRON, key_seed(1573, x, s), r=.004, step=.03, amp=.001, grime=.8) for s in (-1, 1)]
    zt = lambda x, y: 0. if back is None else float(np.ravel(back(A([x]), A([y])))[0])
    for j in range(5):
        for a, c, _, _, sid in courses(L, [.13], .13, .20, key_seed(1575, j), 0, 0, True):
            r = np.random.default_rng(sid); m = ((a + c) / 2, .56 + (j + .5) * .128)
            if setts is not None and not setts(*m): continue
            p = inset_poly(rect(a, c, .56 + j * .128, .56 + (j + 1) * .128), r.uniform(.003, .007)); stone(b, p, GROUND, r.uniform(-.010, .002) + zt(*m), .09, BASALT if r.random() < .85 else LIME, sid, .026, rr=.018, dome=.006, amp=.003, corner=.014, tilt=.03, back=False, moss=.3 if r.random() < .3 else .08)
    X, Y = np.meshgrid(np.linspace(0, 4, 61), np.linspace(.50, 1.2, 13), indexing="ij"); pfield(b, X, Y, -.034 + .006 * pn(X, Y, 4., 6., 1576) + (0 if back is None else back(X, Y)), vcol(X, .2, .35 + .8 * pn(X, Y, 4., 2., 1577), .5), [GRIT if back is None else EARTH], keep=back.keep(X, Y) if hasattr(back, "keep") else None)
    for x in posts: beam(b, (x, -.075, -1.75), (x, -.075, -.04), .15, .15, seed=key_seed(1578, x), up=(0, 1, 0), chips=.014, amp=.003, step=(.09, .05, .05), r=.012, grime=.6, bow=.008); [tube(b, [(x, -.150, z), (x, -.162, z)], [.017, .014], IRON, 8, key_seed(x, z), grime=.8) for z in (-.30, -1.25)]
    if drain: th = np.linspace(0, 2 * np.pi, 20, endpoint=False); tube(b, np.stack([2.02 + .098 * np.cos(th), 0 * th - .035, -.86 + .098 * np.sin(th)], 1), .026, LIME, 10, 1579, closed=True, amp=.004, grime=.7, wet=.5, v_rep=.3); prism(b, np.stack([.10 * np.cos(-th[::-1]), .10 * np.sin(-th[::-1])], 1), (A([2.02, -.018, -.86]), frame((0, 0, 0), (0, -1, 0))[1]), .02, SILT, 5, wet=1., grime=1.)
    zb = lambda X, Y: -1.72 + .10 * sstep(-.7, 0, np.asarray(Y)) + .05 * pn(X, Y, 4., 1.2, 1580) + (0 if bed is None else bed(np.asarray(X, float), np.asarray(Y, float))); X, Y = np.meshgrid(np.linspace(0, 4, 61), np.linspace(-1.2, .02, 25), indexing="ij"); Z = zb(X, Y); pfield(b, X, Y, Z, vcol(X, 1. if bed is None else np.clip(sstep(wl + .22, wl, Z) + .25, 0, 1), .1, .6), [bed_mat])
    if foot: scatter(b, 24, 15701, (0, 4, -1.0, -.12), zb, .05, .16, periodic=(4., None), wet=1., facet=.15, mat=SHORE)
    return zb
def canal_paint(b, wl, x=2.02, drip=True, up=.30):
    def paint(V, C):
        n = pn(V[:, 0], V[:, 1], 4., 2.5, 1581, 2, V[:, 2] * 2.5); face = V[:, 1] < .10; w = sstep(wl + up, wl + .02, V[:, 2] + .12 * n) * face; band = np.exp(-((V[:, 2] - wl - .06 + .10 * n) / .11) ** 2) * face; d = np.exp(-((V[:, 0] - x + .03 * np.sin(V[:, 2] * 9)) / .09) ** 2) * (V[:, 2] < -.82) * face * drip; return C + np.stack([w + .6 * d, .65 * band + .3 * d, .25 * band, 0 * n], 1)
    return b.paint(paint)
CN_HULL = [box_hull(0, 4, 0, 1.2, -1.9, 0), box_hull(0, 4, -1.2, 0, -2.0, -1.7)]
def cn_ret(b, notes, wl, **k):
    r = dict(buf=b, clips=tile_clips(0, 4), hulls=CN_HULL + [box_hull(x - .08, x + .08, -.155, 0, -1.75, -.04) for x in (1., 3.)], module=(4, 0, 0), tiles=("x",), pivot="start of the run at the coping face line (y = 0), z = 0 at the towpath; canal on -Y, land on +Y", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0)), ("water_level", (0, -.6, wl), (1, 0, 0))], water_level=wl, notes=notes, ring_z=lambda x, y: np.where(np.asarray(y) > .15, 0., -1.75), view=dict(az=-62, eye=2.95, outline=rect_outline(0, 4, -2, 1.19), fig=(3.2, 1.75), cube=(.7, 2.1)), close=dict(at=(2.1, 0, -.3), dist=2.1, az=-60, pitch=14)); r.update(k); return r
def canal_sheet(wl, seed, origin, note, foam=.7, bedf=None, y0=-2., chop=.006):
    b = PBuf(); X, Y = np.meshgrid(np.linspace(0, 4, 65), np.r_[np.linspace(y0, -.3, 24), np.linspace(-.24, .02, 9)], indexing="ij"); Z = wl + chop * pn(X, Y, 4., 1.8, seed, 2) * sstep(-2.0, -1.7, Y); f = foam * sstep(-.09, -.005, Y) * (.6 + .8 * pn(X, Y, 4., 4., seed + 1)); C = np.stack([sstep(.1, -.9, Y) if bedf is None else np.clip((wl - bedf(X, Y)) / .6, 0, 1), np.clip(f, 0, 1), .12 + 0 * X, .5 + 0 * X], -1); pfield(b, X, Y, Z, C, [WSURF], UV=np.stack([X, Y + 2], -1), keep=None if bedf is None else wl - bedf(X, Y) > -.04)
    return wres(b, "same origin as " + origin, wl, [("water_level", (0, -.6, wl), (1, 0, 0))], note, module=(4, 0, 0), tiles=("x",))

R_HW = .45
def race_floor(x): x = np.asarray(x, float); arc_ = .45 - np.sqrt(np.maximum(1.25 ** 2 - (x - 2.7) ** 2, .3)); return np.where(x < 1.95, -.55, np.where(x < 2.7, np.maximum(arc_, -.80), -.80))
def race(b, seed, cope=None, clip=None, wl=(-.20, -.40, -.62), bearings=True, moss=.35, core=None):
    """Walls, coping, floor and axle bearings of the millrace. cope(side, x) -> None or (shift, rotation); clip(side) -> polygon filter of that wall."""
    L = 4.; hs = [.24, .22, .25, .21]; no = ((0, 0, 0), None)
    for sd in (-1, 1):
        fr = frame((0, R_HW, 0), (0, -1, 0)) if sd > 0 else frame((4, -R_HW, 0), (0, 1, 0)); wall_face(b, fr, courses(L, hs, .34, .66, key_seed(1591, sd), 0, -1.03), depth=.20, joint=.010, proud=.008, rr=.015, dome=.006, amp=.005, chips=.012, spacing=.042, moss=moss, back=False, clip=None if clip is None else clip(sd))
        for x0, x1, zt in ((0., 4., -.11),) if core is None or sd not in core else core[sd]: block(b, (x1 - x0 - .002, .28, zt + 1.09), ((x0 + x1) / 2, sd * (R_HW + .04 + .14), (zt - 1.09) / 2), mat=GRIT, r=.004, step=.6, amp=0, seed=2, grime=.9)
        for a, c, _, _, sid in courses(L, [.12], .62, 1.05, key_seed(1592, sd), 0, -.12, True):
            r = np.random.default_rng(sid); h = no if cope is None else cope(sd, (a + c) / 2); dz = r.uniform(-.004, .004)
            if h is not None: sub(b, lambda q: block(q, (c - a - .008, .385, .125), ((a + c) / 2, sd * (R_HW + .173), -.0625 + dz), np.eye(3), LIME, sid, r=.020, step=.05, amp=.005, chips=.016, moss=moss * .85, grime=.5), h[0], h[1], ((a + c) / 2, sd * (R_HW + .173), -.06))
    e = np.r_[np.linspace(0, 1.95, 4), 1.95 + np.linspace(0, .75, 5)[1:], 2.7 + np.linspace(0, 1.3, 3)[1:]]
    for i in range(len(e) - 1): x0, x1 = e[i], e[i + 1]; z0, z1 = float(race_floor(x0 + 1e-4)), float(race_floor(x1 - 1e-4)); a = math.atan2(z1 - z0, x1 - x0); block(b, (math.hypot(x1 - x0, z1 - z0) - .006, .92, .12), ((x0 + x1) / 2 + math.sin(a) * .06, 0, (z0 + z1) / 2 - .06 * math.cos(a)), rot("y", -a), LIME, key_seed(1593, i), r=.010, step=.06, amp=.004, chips=.008, wet=1., moss=.35, grime=.8)
    if bearings:
        for sd in (-1, 1): bearing(b, sd)
    def paint(V, C):
        w_ = np.where(V[:, 0] < 1.1, wl[0], np.where(V[:, 0] < 1.9, wl[1], wl[2])); n = pn(V[:, 0], V[:, 1], 4., 3., 1613, 2, V[:, 2] * 3); ins = np.abs(V[:, 1]) < .56; w = sstep(w_ + .14, w_, V[:, 2] + .08 * n) * ins; return C + np.stack([w, .55 * np.exp(-((V[:, 2] - w_ - .03 + .05 * n) / .08) ** 2) * ins, 0 * n, 0 * n], 1)
    b.paint(paint); return [box_hull(0, 4, sd * .45 if sd > 0 else -.84, .84 if sd > 0 else -.45, -1.1, 0) for sd in (-1, 1)] + [box_hull(0, 1.95, -.45, .45, -1.1, -.55), box_hull(1.95, 4, -.45, .45, -1.1, -.80)] + ([box_hull(2.39, 3.01, sd * .665 - .17, sd * .665 + .17, 0, .40) for sd in (-1, 1)] if bearings else [])
def bearing(b, sd):
    y = sd * .665; block(b, (.62, .34, .27), (2.7, y, .135), np.eye(3), LIME, key_seed(1609, sd), r=.022, step=.045, amp=.005, chips=.016, moss=.25); block(b, (.46, .24, .085), (2.7, y, .312), np.eye(3), TIMBER, key_seed(1610, sd), r=.008, step=.05, amp=.002, chips=.008, grime=.8); a = np.linspace(np.pi, 2 * np.pi, 19); lp = np.concatenate([np.c_[.063 * np.cos(a), .063 * np.sin(a)], np.c_[.100 * np.cos(a[::-1]), .100 * np.sin(a[::-1])]]); X, Y = np.meshgrid(lp[:, 0], np.linspace(-.095, .095, 5), indexing="ij"); pfield(b, 2.7 + X, y + Y, .45 + np.repeat(lp[:, 1:], 5, 1), vcol(X, .1, 0., .85), [IRON], uv="box", wrap=True)
    for e_ in (-1, 1): A_, Q = np.meshgrid(a, np.array([.063, .0815, .100])[::e_], indexing="ij"); pfield(b, 2.7 + Q * np.cos(A_), y + 0 * A_ + e_ * .095, .45 + Q * np.sin(A_), vcol(A_, .1, 0., .85), [IRON], uv="box")
    [block(b, (.09, .20, .035), (2.7 + s * .15, y, .372), np.eye(3), IRON, key_seed(1612, sd, s), r=.005, step=.04, amp=.001, grime=.7) for s in (-1, 1)]; [tube(b, [(2.7 + s * .165, y + q, .38), (2.7 + s * .165, y + q, .415)], .014, IRON, 6, 1, grime=.8) for s in (-1, 1) for q in (-.06, .06)]
def gate_frame(b, posts=True, head=True):
    """Posts in the coping, slotted guides, braces, head beam."""
    for sd in (-1, 1):
        if posts: beam(b, (1.15, sd * .53, -.56), (1.15, sd * .53, 1.20), .15, .13, seed=key_seed(1594, sd), up=(1, 0, 0), chips=.010, amp=.002, step=(.08, .05, .05), grime=.5); beam(b, (1.17, sd * .56, .62), (1.55, sd * .56, .05), .075, .075, seed=key_seed(1597, sd), chips=.006); beam(b, (1.15, sd * .56, .02), (1.62, sd * .56, .04), .10, .10, seed=key_seed(1596, sd), chips=.008)
        beam(b, (1.02, sd * .43, -.55), (1.02, sd * .43, .95), .05, .045, seed=key_seed(1595, sd), up=(1, 0, 0), amp=.001)
    if head: beam(b, (1.15, -.78, 1.25), (1.15, .78, 1.25), .17, .14, seed=1598, chips=.014, amp=.003, step=(.08, .05, .05))
def gate_leaf(b, gz, n=3, lift=True):
    """Boards, battens, rack with teeth; gz = lower edge of the gate."""
    for k in range(n): beam(b, (1.085, -.44, gz + .10 + k * .195), (1.085, .44, gz + .10 + k * .195), .042, .188, seed=key_seed(1599, k), step=(.07, .04, .04), amp=.0025, chips=.006, wet=.9 if k < 2 else .4, moss=.25, grime=.7)
    h = n * .195 + .01; [beam(b, (1.052, y, gz + .02), (1.052, y, gz + h), .022, .07, seed=key_seed(1600, y), up=(0, 1, 0), amp=.001) for y in (-.27, .27)]
    if lift:
        block(b, (1.55 - gz - .3, .016, .055), (1.052, 0, (gz + .3 + 1.55) / 2), rot("y", math.pi / 2), IRON, 1601, r=.004, step=.04, amp=.0008, grime=.7)
        for k in range(19): block(b, (.020, .030, .018), (1.052 - .034, 0, .86 + k * .036), np.eye(3), IRON, key_seed(1602, k), r=.003, step=.03, amp=0, grime=.8)
def gate_wheel(b):
    tube(b, [(1.0, -.24, 1.375), (1.0, .34, 1.375)], .017, IRON, 12, 1603, grime=.6); [block(b, (.10, .05, .13), (1.03, y, 1.365), np.eye(3), IRON, key_seed(1604, y), r=.008, step=.03, amp=.001, grime=.7) for y in (-.18, .18)]; tube(b, [(1.0, -.026, 1.375), (1.0, .026, 1.375)], .046, IRON, 16, 1605, grime=.7); th = np.linspace(0, 2 * np.pi, 28, endpoint=False); tube(b, np.stack([1.0 + .19 * np.cos(th), 0 * th + .335, 1.375 + .19 * np.sin(th)], 1), .013, IRON, 9, 1606, closed=True, grime=.5); [tube(b, [(1.0, .335, 1.375), (1.0 + .19 * math.cos(a), .335, 1.375 + .19 * math.sin(a))], .009, IRON, 8, 1607 + i, grime=.6) for i, a in enumerate(np.arange(5) * 2 * np.pi / 5 + .3)]
GATE_HULLS = [box_hull(1.08, 1.22, sd * .53 - .075, sd * .53 + .075, 0, 1.2) for sd in (-1, 1)] + [box_hull(1.0, 1.24, -.78, .78, 1.18, 1.56)]
def race_ret(b, H, notes, wl, tail, **k):
    r = dict(buf=b, clips=tile_clips(0, 4, cap=False), hulls=H, module=(4, 0, 0), pivot="upstream end on the channel centre line, z = 0 at the coping; flow is +X", connections=[("upstream", (0, 0, 0), (-1, 0, 0)), ("downstream", (4, 0, 0), (1, 0, 0)), ("wheel_axle", (2.7, 0, .45), (0, 1, 0)), ("water_level", (0, 0, wl), (1, 0, 0)), ("tail_level", (4, 0, tail), (1, 0, 0))], water_level=wl, notes=notes, view=dict(az=-24, eye=1.75), close=dict(at=(2.2, 0, .2), dist=2.9, az=-50, pitch=28)); r.update(k); return r

WEIR = [(.30, -.62, -.30, .34), (-.60, -1.22, -.60, .34), (-1.20, -1.84, -.88, .34), (-1.82, -2.42, -1.10, .30)]                    # y back, y front, top z, thickness
def weir(b, hook=None, up=None, dn=None, moss=.45, wet=.9, toe=True, core=((0., 4.),), up_mat=RPEB, dn_mat=RPEB):
    """hook(course, row, x) -> None or (shift, rotation). up(X, Y), dn(X, Y) = height added to the beds."""
    zu = lambda x, y: np.interp(np.asarray(y, float), [.18, .4, 1.4], [-.42, -.48, -.62]) + .045 * pn(x, y, 4., 1.2, 1631) + (0 if up is None else up(np.asarray(x, float), np.asarray(y, float))); zd = lambda x, y: np.interp(np.asarray(y, float), [-3.4, -2.6, -2.3], [-1.55, -1.46, -1.30]) + .05 * pn(x, y, 4., 1.2, 1633) + (0 if dn is None else dn(np.asarray(x, float), np.asarray(y, float)))
    for y0, y1, n, f, m, q in ((.18, 1.4, 25, zu, up_mat, 1632), (-3.4, -2.3, 23, zd, dn_mat, 1642)): X, Y = np.meshgrid(np.linspace(0, 4, 81), np.linspace(y0, y1, n), indexing="ij"); pfield(b, X, Y, f(X, Y), vcol(X, wet, .2, .4 + .3 * pn(X, Y, 4., 3., q)), [m])
    no = ((0, 0, 0), None)
    for k, (y1, y0, z, h) in enumerate(WEIR):
        for j, (a0, a1) in enumerate(((y0, y1),) if k else ((-.62, -.10), (-.10, .30))):
            for a, c, _, _, sid in courses(4., [1.], *((.62, 1.15) if k else (.55, .95)), key_seed(1634, k, j), 0, 0, True):
                r = np.random.default_rng(sid); fj = r.uniform(-.085, .035); hk = no if hook is None else hook(k, j, (a + c) / 2); m = ((a + c) / 2, (a0 + a1) / 2 + fj / 2, z - h / 2 + r.uniform(-.028, .024)); R = rot("x", r.uniform(-.01, .045)) @ rot("y", r.uniform(-.020, .020)) @ rot("z", r.uniform(-.020, .020)); mt = LIME if r.random() < .8 else SHORE
                if hk is not None: sub(b, lambda q: block(q, (c - a - .012, a1 - a0 - .008 - fj, h), m, R, mt, sid, r=.060 if (k == 0 and j == 0) else .045, step=.050, amp=.018, freq=5., chips=.045, wet=wet, moss=moss, grime=.6), hk[0], hk[1], m)
    for x0, x1 in core: prism(b, rect(x0, x1, -.5, 0), (A([0, -.30, -.40]), frame((0, 0, 0), (0, -1, 0))[1]), .3, GRIT, 3, wet=1., grime=1.)
    if toe:
        g = np.random.default_rng(1635)
        for i in range(17): x = (i + g.uniform(.2, .8)) * 4 / 17; y = g.uniform(-3.0, -2.55); r = g.uniform(.13, .27); z = z_at(zd, x, y); [blob(b, (x + o, y, z + r * .22), (r, r * .8, r * .7), SHORE, key_seed(1636, i), 4, amp=.10, freq=1.4, facet=.26, wet=wet, moss=.35) for o in ((0,) + ((4.,) if x < .35 else ()) + ((-4.,) if x > 3.65 else ()))]
    b.paint(lambda V, C: C + np.stack([0 * V[:, 0], .35 * np.clip(pn(V[:, 0], V[:, 1], 4., 2., 1637, 2, V[:, 2] * 2) + .15, 0, 1), 0 * V[:, 0], 0 * V[:, 0]], 1)); return zu, zd
WR_HULL = [box_hull(0, 4, y0, y1, z - .5, z) for y1, y0, z, h in WEIR] + [box_hull(0, 4, .3, 1.4, -.9, -.5), box_hull(0, 4, -3.4, -2.42, -1.9, -1.46)]
def wr_ret(b, notes, up, dn, H=None, **k):
    r = dict(buf=b, clips=tile_clips(0, 4), hulls=H or WR_HULL, module=(4, 0, 0), tiles=("x",), pivot="start of the crest line (x = 0, y = 0), z = 0 at bank grade; water flows towards -Y", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", (4, 0, 0), (1, 0, 0)), ("water_level", (0, 1.4, up), (0, -1, 0)), ("tail_level", (0, -3.4, dn), (0, -1, 0))], water_level=up, notes=notes, view=dict(az=-62, eye=1.65, outline=rect_outline(0, 4, -3.39, 1.39), ring_z=min(dn, -1.12) - .012, ground_z=min(dn, -1.12) - .012), close=dict(at=(2, -1.0, -.6), dist=2.6, az=-70, pitch=24)); r.update(k); return r
def weir_sheet(P, seed, origin, note, up, dn, act_=1., xs=None, keep=None, n=100, yshift=None):
    """One sheet over the steps: P rows = (y, z, foam)."""
    b = PBuf(); P = A(P); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))]; q = np.linspace(0, s[-1], n); xs = np.linspace(0, 4, 49) if xs is None else xs; Q, X = np.meshgrid(q, xs, indexing="ij"); c_ = lambda c: np.interp(Q, s, P[:, c]); Y, Z, f = c_(0), c_(1), c_(2); act = sstep(.8, .2, Y) * sstep(-3.3, -2.8, Y) * act_; m = pn(X, Q, 4., 2.2, seed); Y = Y + act * .035 * m + (0 if yshift is None else yshift(X, Q)); Z = Z + act * .020 * pn(X, Q, 4., 5., seed + 1); C = np.stack([np.where(Y > .2, .55, np.where(Y < -2.6, .6, .15)), np.clip(f * (.92 + .75 * m), 0, 1), np.clip(.35 + f * .6, 0, 1), .5 + 0 * X], -1)
    pfield(b, X, Y, Z, C, [WSURF, WFALL], np.abs(np.diff(Z, axis=0)[:, 1:]) > .55 * np.abs(np.diff(Y, axis=0)[:, 1:]), UV=np.stack([Q, X], -1), keep=None if keep is None else keep(X, Y)); return wres(b, "same origin as " + origin, up, [("water_level", (0, 1.4, up), (0, -1, 0)), ("tail_level", (0, -3.4, dn), (0, -1, 0))], note, module=(4, 0, 0), tiles=("x",))
def steps_sheet(up, dn, thin=1., crest=-.05):
    """Long profile of water over the four weir courses."""
    c = WEIR[0][2]; P = [(1.4, up, .0), (1.1, up, .0), (.8, up, .0), (.5, up - .002, .0), (.25, up - .008, .0)]; h = max(.012, (up - c) * .55); P += [(.0, up - (up - c - h) * .35, .0), (-.25, up - (up - c - h) * .7, .02), (-.45, c + h, .05), (-.60, c + h * .82, .18)]
    for k in range(1, 4): y1, y0, z, _ = WEIR[k]; zp = WEIR[k - 1][2]; e = WEIR[k - 1][1]; P += [(e - .045, zp + .015 * thin, .42), (e - .085, (zp + z) / 2 + .02, .58), (e - .115, z + .075 * thin, .96), (e - .20, z + .085 * thin, .72), (e - .31, z + .075 * thin, .22), (y0 + .22, z + .055 * thin, .07), (y0 + .06, z + .045 * thin, .06)]
    return P + [(-2.46, max(dn + .02, -1.10 + .03 * thin), .65), (-2.52, dn + .02, .97), (-2.68, dn + .02, .78), (-2.9, dn, .34), (-3.15, dn, .14), (-3.4, dn, .05)]

# =====================================================================================
# 0158 ROCK FALL (5.2 m wide, 3.5 m drop, stream inlet at x = 0)
# =====================================================================================
F_W, F_BOT, F_POOL = 2.6, -4.25, -3.70
def fall_rock(b, seed, lip, top, front=None, holes=(), vox=.06, wet=None, xe=4.2, turf=.5, paint=None, block_=.085, pool=None):
    """Rock face with the stream inlet. lip(Y) = edge of the drop, top(X, Y) = height of the plateau and bed, front(Y, Z) = how far the face stands out below the lip, pool(X, Y) = plunge-pool floor. Returns the vertices of the rock and a function for the highest rock at a point."""
    pool = pool or (lambda X, Y: F_BOT + .10 * n2(X, Y, 1.1, seed + 1) + .48 * sstep(3.0, 4.0, X) + .55 * sstep(1.45, 2.4, np.abs(Y)) * sstep(1.6, 2.4, X)); front = front or (lambda Y, Z: 0.)
    e0 = lambda x: sstep(.35, .70, x)
    def fld(X, Y, Z):
        x, y = np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]); h = (top(x, y) - .10 * (1 - e0(x)))[:, :, None]; f = (Z - h) * .55; xf = lip(Y) + front(Y, Z); f = np.maximum(f, (X - xf) * .75); f = np.minimum(f, (Z - pool(x, y)[:, :, None]) * .6)
        for (cx, cy, cz), (rx, ry, rz) in holes: f = np.maximum(f, min(rx, ry, rz) * (1 - np.sqrt(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2 + ((Z - cz) / rz) ** 2)))
        return f
    ld = lambda V: V[:, 2] + .09 * n2(V[:, 0], V[:, 1], .8, seed + 2, 2) + .04 * V[:, 1]
    def disp(V, N):
        q = ld(V) / .30; lay = np.floor(q); r = np.mod(np.sin(lay * 12.9898 + seed) * 43758.5453, 1.); s = np.floor((V[:, 1] + 3 * r) / (.55 + .5 * r)); r2 = np.mod(np.sin(lay * 78.233 + s * 37.719) * 24634.6345, 1.); e = sstep(.0, .16, np.minimum(q % 1, 1 - q % 1)); u = ((V[:, 1] + 3 * r) / (.55 + .5 * r)) % 1; j = sstep(.0, .07, np.minimum(u, 1 - u)); side = 1 - np.clip(N[:, 2], 0, 1) ** 2
        return side * (block_ * (1.5 * r2 - .5) * e * j - .045 * (1 - e) - .03 * (1 - j)) + .055 * fbm3(V * 1.9, seed + 3, 4) + .012 * noise3(V * 9, seed + 4)
    wf_ = wet or (lambda P: np.exp(-(P[:, 1] / 1.25) ** 4))
    def colr(V, N, cav, C): w = np.clip(wf_(V), 0, 1); w = np.maximum(w, sstep(F_POOL + .45, F_POOL + .05, V[:, 2])); C = np.stack([np.clip(.12 + .8 * w, 0, 1), np.clip(.12 + .75 * n2(V[:, 0] + V[:, 1], V[:, 2], 1.1, seed + 5) + .30 * w + .25 * np.clip(N[:, 2], 0, 1), 0, 1), np.clip(.36 + .5 * np.clip(cav, 0, 1), 0, 1), .5 + .3 * n2(V[:, 1], V[:, 2], .7, seed + 6, 1)], 1); return C if paint is None else paint(V, N, cav, C)
    V = solid(b, fld, (.06, -F_W - .24, F_BOT - .48), (xe + .02, F_W + .24, .72), vox, (SHORE, GRASS, EARTH, RPEB), lambda c, n: np.where((n[:, 2] > .72) & (c[:, 2] > -.6) & (np.abs(c[:, 1]) > 1.35), np.where(n2(c[:, 0], c[:, 1], 1.6, seed + 7, 2) > .15 - turf, 1, 2), np.where((n[:, 2] > .8) & (c[:, 2] < F_BOT + .35), 3, 0)), None, disp, colr, keep=lambda c, n: (c[:, 2] > np.interp(c[:, 0], [0, .8, 1.5, 5], [-1.0, -4.5, F_BOT - .42, F_BOT - .42])), seed=seed, blur=1)
    zf = lambda X, Y: stream_end(Y) - .10 * sstep(.45, .80, X)
    q = PBuf(); ground(q, 0, .85, -1.5, 1.5, .05, zf, (RPEB, EARTH, GRASS, MUD), st_mat(4.), st_col(4.)); b.merge(q); seam_stones(b, (0.,))
    for s in (-1, 1): X, Y = np.meshgrid(np.linspace(0, .7, 12), np.linspace(1.5, F_W, 18) if s > 0 else np.linspace(-F_W, -1.5, 18), indexing="ij"); pfield(b, X, Y, .02 * n2(X, Y, 2., seed + 8) * sstep(1.5, 1.8, np.abs(Y)) * sstep(0, .2, X) - .12 * sstep(.45, .7, X), bank_col(X, Y, 0 * X, 4.), [EARTH])
    tr = lambda x, y, zmax=9., r=.10: float(V[(np.hypot(V[:, 0] - x, V[:, 1] - y) < r) & (V[:, 2] < zmax)][:, 2].max(initial=F_BOT)); return V, tr
def fall_foot(b, tr, seed, xs=(1.7, 4.0), n=20, big=(.18, .48), wet=.7, keep=None):
    """Fallen blocks at the foot of the rock, small stones in the pool."""
    g = np.random.default_rng(seed); ob = []
    for j in range(n):
        s = -1 if j % 2 else 1; y = s * g.uniform(1.05, 2.40); x = g.uniform(*xs); r = g.uniform(*big) * (.7 + .3 * abs(y) / 2.4)
        if keep is not None and not keep(x, y): continue
        z = tr(x, y, -2.6); blob(b, (x, y, z + r * .30), (r, r * g.uniform(.6, .95), r * g.uniform(.55, .9)), SHORE, key_seed(seed, j), 4, amp=.10, freq=1.5, facet=.36, wet=wet, moss=.4); ob.append((x, y, z + r * .9, r))
    for i in range(80): x, y = g.uniform(xs[0] + .3, 4.1), g.uniform(-2.2, 2.2); rock(b, x, y, tr(x, y, -3.), g.uniform(.03, .11), key_seed(seed, "p", i), wet=1., sub=2)
    return ob
def fall_hulls(lipx=1.0, top=0., bed=-.40, xe=4.2): return [box_hull(0, lipx, -F_W, -1.05, -4.3, top), box_hull(0, lipx, 1.05, F_W, -4.3, top), box_hull(0, lipx, -1.05, 1.05, -4.3, bed), box_hull(lipx - .1, xe, -F_W, F_W, -4.75, F_BOT - .02)]
def fall_ret(b, H, notes, wl, lip=1.1, **k):
    r = dict(buf=b, clips=tile_clips(0, None, -F_W, F_W), hulls=H, sharp=65., pivot=f"stream inlet on the centre line, z = 0 at bank grade; flow is +X, fall at x about {lip:g}", connections=[("upstream", (0, 0, 0), (-1, 0, 0)), ("pool_level", (3, 0, F_POOL), (1, 0, 0)), ("outlet", (4.2, 0, F_POOL), (1, 0, 0))], water_level=wl, notes=notes); r.update(k); return r
def ribbon(b, path, y0, hw, seed, ny=15, wob=.05, foam0=.2, foam1=.80, depth=.35, fray=.5, speed=.95):
    """Falling sheet along path (x, z) with ragged, thinning edges. Faces outward (+X / up)."""
    P = np.asarray(path, float); n = len(P); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(-1, 1, ny); S, Q = np.meshgrid(s, q, indexing="ij"); t = S / s[-1]; half = hw * (1 - fray * .35 * t) + .10 * n2(0 * S + (Q > 0) * 5., S, 1.6, seed, 3) * sstep(0, .2, t) * min(1., hw / .25); Y = y0 + Q * half; fall = sstep(.12, .35, t)
    X = P[:, :1] + wob * fall * (n2(Y * 5, S * .9, 1., seed + 1, 3) + .4 * np.cos(Q * 1.4)); Z = P[:, 1:2] + 0 * Y; st = np.clip(.5 + 1.3 * n2(Y * 9, S * .55, 1., seed + 2, 3), 0, 1); C = np.stack([np.clip(depth * (1 - .6 * t) * (1 - np.abs(Q) ** 4), .02, 1), np.clip((foam0 + (foam1 - foam0) * sstep(.05, .75, t)) * (.45 + .75 * st) + .5 * np.abs(Q) ** 5 * fall, 0, 1), speed + 0 * S, .5 + 0 * S], -1); pfield(b, X, Y, Z, C, [WFALL], UV=np.stack([S, Y], -1))
FALL_VIEW = dict(az=-32, eye=1.65, outline=rect_outline(0, 4.19, -2.59, 2.59), ring_z=F_POOL - .03, lens=30, ground_z=F_POOL - .03)
FALL_CLOSE = dict(at=(1.4, 0, -1.2), dist=4.2, az=-25, pitch=6)

# =====================================================================================
# 0153 SPRING NICHE (half round, 2.4 m clear)
# =====================================================================================
SP_R = 1.2; SP_L = math.pi * SP_R
def sp_top(x): return .52 + .98 * np.sin(np.pi * np.clip(x / SP_L, 0, 1)) ** 1.5
def niche(b, seed, holes=((0., .34, .86, .25),), top=sp_top, cope=None, skip=None, kerb=None, moss=.55, sill=-.085, mound=True, rocks=True, wl=-.06, bed=None, bed_mat=RPEB):
    """Curved wall, coping, basin floor, front kerb with outlet, earth mound. holes = (offset along the wall, z0, z1, half width); skip(u, z) leaves out wall stones; cope(j, u), kerb(i) -> None or (shift, rotation)."""
    L = SP_L; no = ((0, 0, 0), None)
    def bend(V): a = np.pi - V[:, 0] / SP_R; r = SP_R + V[:, 1]; return np.stack([r * np.cos(a), r * np.sin(a), V[:, 2]], 1)
    def cl(p):
        m = p.mean(0); sl = (top(m[0] + .02) - top(m[0] - .02)) / .04; n = A([-sl, 1.]) / math.hypot(sl, 1); p = clip_poly(p, n, n @ A([m[0], top(m[0]) - .03]))
        if p is None or (skip is not None and skip(*p.mean(0))): return None
        for o, z0, z1, hw in holes:
            if p is not None and z0 < p[:, 1].mean() < z1 and p[:, 0].max() > L / 2 + o - hw and p[:, 0].min() < L / 2 + o + hw: p = clip_poly(p, (1, 0), L / 2 + o - hw) if p.mean(0)[0] < L / 2 + o else clip_poly(p, (-1, 0), -(L / 2 + o + hw))
        return p
    w = PBuf(); wall_face(w, frame((0, 0, 0), (0, -1, 0)), courses(L, [.20, .19, .21, .17, .20, .16, .19, .17, .18, .16], .20, .44, 1531, periodic=False, z0=-.36), depth=.24, clip=cl, joint=.014, proud=.014, rr=.026, dome=.018, amp=.009, chips=.014, spacing=.038, moss=moss, back=False)
    X, Zg = np.meshgrid(np.linspace(0, L, 97), np.linspace(-.4, 1., 21), indexing="ij"); Z = -.4 + (top(X) + .36) * (Zg + .4) / 1.4; hole = np.zeros(fmid(X).shape, bool)
    for o, z0, z1, hw in holes: hole |= (np.abs(fmid(X) - L / 2 - o) < hw - .01) & (fmid(Z) > z0 + .02) & (fmid(Z) < z1 - .02)
    q = PBuf(); pfield(q, X, 0 * X + .05, Z, vcol(X, .4, .5, .9), [GRIT], UV=np.stack([X, Z], -1)); k = ~hole.reshape(-1); q.F[0], q.U[0], q.M[0] = q.F[0][k], q.U[0][k], q.M[0][k]; w.merge(q); t = 0.
    for j, l in enumerate(split_len(L, .34, .52, np.random.default_rng(1532))):
        m = t + l / 2; sl = math.atan((top(t + l) - top(t)) / l); h = no if cope is None else cope(j, m); t += l
        if h is not None: sub(w, lambda u: block(u, (l / math.cos(sl) - .008, .34, .095), (m, .10, top(m) + .012), rot("y", -sl), LIME, key_seed(1533, j), r=.022, step=.05, amp=.006, chips=.016, moss=moss, grime=.5), h[0], h[1], (m, .10, top(m)))
    b.merge(w.deform(bend)); fl = lambda X, Y: -.32 + .02 * n2(X, Y, 3, 1535) + (0 if bed is None else bed(np.asarray(X, float), np.asarray(Y, float))); t = np.linspace(-1.3, 1.3, 53); X, Y = np.meshgrid(t, np.linspace(-.12, 1.3, 30), indexing="ij"); pfield(b, X, Y, fl(X, Y), vcol(X, 1. if bed is None else np.clip(sstep(wl + .10, wl, fl(X, Y)) + .3, 0, 1), .3, .5), [bed_mat], keep=np.hypot(X, Y.clip(0)) < 1.29)
    for i, (x0, x1) in enumerate(((-1.42, -.92), (-.92, -.24), (.24, .86), (.86, 1.42))):
        h = no if kerb is None else kerb(i)
        if h is not None: sub(b, lambda u: stone_box(u, x0, x1, -.30, .02, -.42, .085, key_seed(1536, i), r=.03, step=.05, amp=.009, chips=.022, moss=moss), h[0], h[1], ((x0 + x1) / 2, -.14, -.17))
    stone_box(b, -.25, .25, -.34, .03, -.42, sill, 15365, r=.02, step=.04, amp=.006, wet=1., moss=.4); [stone_box(b, s * .335 - .085, s * .335 + .085, -1.1 + .4 * k, -.72 + .4 * k, -.30, .045, key_seed(1537, k, s), r=.022, step=.05, amp=.008, chips=.018, moss=moss - .1) for s in (-1, 1) for k in (0, 1)]; [stone_box(b, -.26, .26, -1.1 + .4 * k, -.71 + .4 * k, -.30, -.125 - .02 * (1 - k), key_seed(1538, k), r=.016, step=.045, amp=.006, wet=1., moss=.35) for k in (0, 1)]
    def mz(x, y): t = np.arctan2(y, x); r = np.hypot(x, y); return float(top((np.pi - np.clip(t, 0, np.pi)) * SP_R) * (1 - sstep(0, 1, (r - 1.36) / 1.05)))
    if mound:
        T, F = np.meshgrid(np.linspace(-.52, np.pi + .52, 77), np.linspace(0, 1, 15), indexing="ij"); R = 1.36 + F * (1.05 + .12 * n2(np.cos(T) * 2, np.sin(T) * 2, 1., 1539)); h = top((np.pi - np.clip(T, 0, np.pi)) * SP_R) * (1 - sstep(0, 1, F)) + .02; ov = np.maximum(-T, T - np.pi).clip(0); lp = sstep(0, .14, ov); h = h * (1 - lp + lp * np.sin(np.pi * np.clip(F * 1.25, 0, 1)) * 1.3) * sstep(.50, .04, ov) - .05 * lp * (F == 0); X, Y = R * np.cos(T), R * np.sin(T); Z = h - .06 * sstep(.8, 1, F) + .06 * n2(X, Y, 2.2, 1540) * sstep(0, .15, F) * sstep(1, .7, F); X, Y, Z = X[::-1], Y[::-1], Z[::-1]; q = PBuf(); pfield(q, X, Y, Z, vcol(X, .05, .62 + .9 * n2(X, Y, 1.4, 1551), .4), [EARTH, GRASS], np.where(n2(fmid(X), fmid(Y), 1.7, 1552) > -.12, 1, 0), uv="box"); N = np.cross(q.V[0][q.F[0][:, 1]] - q.V[0][q.F[0][:, 0]], q.V[0][q.F[0][:, 3]] - q.V[0][q.F[0][:, 0]])[:, 2]
        if N.mean() < 0: q.F[0] = q.F[0][:, ::-1]; q.U[0] = q.U[0][:, ::-1]
        b.merge(q)
        if rocks:
            for i in range(16): t = math.pi * (i + .5) / 16 + .05 * math.sin(i * 7); g = np.random.default_rng(key_seed(1552, i)); r = g.uniform(1.62, 2.2); x, y = r * math.cos(t), r * math.sin(t); rock(b, x, y, mz(x, y) - .02, g.uniform(.08, .2), key_seed(1553, i), mat=SHORE, facet=.28, sink=.42, moss=.6)
    H = [box_hull(-1.42, 1.42, -.3, 1.2, -.45, -.32), box_hull(-1.42, -.24, -.30, .02, -.4, .08), box_hull(.24, 1.42, -.30, .02, -.4, .08)] + [box_hull(s * .335 - .085, s * .335 + .085, -1.1, -.3, -.3, .04) for s in (-1, 1)]
    for k in range(8): t0, t1 = k * np.pi / 8, (k + 1) * np.pi / 8; h = float(top((np.pi - (t0 + t1) / 2) * SP_R)); H.append([(r * math.cos(t), r * math.sin(t), z) for t in (t0, t1) for r, z in ((1.2, -.4), (1.2, h), (1.45, h), (2.3, 0), (2.3, -.4))])
    return H, mz, fl
def sp_ret(b, H, notes, wl, **k):
    r = dict(buf=b, hulls=H, pivot="centre of the half-round basin front, z = 0 at paving grade; opens towards -Y, mound on +Y", connections=[("outflow", (0, -1.1, -.16), (0, -1, 0)), ("water_level", (0, .5, wl), (0, -1, 0))], water_level=wl, notes=notes, view=dict(az=-104, outline=A([(-1.42, -.29), (-.42, -.29), (-.42, -1.09), (.42, -1.09), (.42, -.29), (1.42, -.29), (1.42, 1.2), (-1.42, 1.2)])), close=dict(at=(0, .9, .45), dist=2.4, az=-85, pitch=18)); r.update(k); return r
def jet(b, p0, z1, v, r, seed, az=-math.pi / 2, n=13, foam=(.3, 1.), spread=1.5, seg=10):
    """Free jet that leaves p0 horizontally with speed v along azimuth az and falls to z1."""
    h = np.linspace(0, 1, n) ** 1.4 * (p0[2] - z1); d = v * np.sqrt(2 * h / 9.81); a, _ = np.meshgrid(-np.linspace(0, 2 * np.pi, seg), h, indexing="ij"); rr = r * np.interp(h / max(h[-1], 1e-6), [0, .2, 1.], [1., .72, .72 * spread]); q = rr * (1 + .28 * n2(np.cos(a) * 2, np.sin(a) * 2 + h * 5 + seed, 1., 1452)); fa = np.interp(h / max(h[-1], 1e-6), [0, .3, 1.], [foam[0], (foam[0] + foam[1]) / 2, foam[1]]) + 0 * a; ca, sa = math.cos(az), math.sin(az); L, W, U = d + 0 * a, q * np.sin(a), q * np.cos(a)
    pfield(b, p0[0] + (L + U * .35) * ca - W * sa, p0[1] + (L + U * .35) * sa + W * ca, p0[2] - h + U * np.interp(h / max(h[-1], 1e-6), [0, 1], [1., .2]), np.stack([.1 + 0 * a, fa, .9 + 0 * a, .5 + 0 * a], -1), [WFALL], UV=np.stack([h + 0 * a, -a * .06], -1)); return p0[0] + d[-1] * ca, p0[1] + d[-1] * sa
OUTFLOW = [(.0, -.063, .2), (-.12, -.068, .3), (-.30, -.072, .3), (-.345, -.085, .6), (-.36, -.110, .8), (-.50, -.115, .4), (-.70, -.118, .25), (-.72, -.13, .5), (-.90, -.134, .25), (-1.1, -.136, .2)]
def outflow(b, P, hw=.262, seed=1560):
    P = A(P); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P[:, :2], axis=0).T))]; X1 = np.repeat(np.linspace(-hw, hw, 13)[None], len(P), 0); Y1, Z1 = np.repeat(P[:, :1], 13, 1), np.repeat(P[:, 1:2], 13, 1); C = np.stack([.15 + 0 * X1, np.clip(np.maximum(np.repeat(P[:, 2:3], 13, 1) * (.6 + .6 * n2(X1 * 7, Y1 * 7, 1., seed)), .7 * sstep(hw - .027, hw, np.abs(X1))), 0, 1), .6 + 0 * X1, .5 + 0 * X1], -1); pfield(b, X1, Y1, Z1, C, [WSURF], UV=np.stack([np.repeat(s[:, None], 13, 1), X1], -1))

# =====================================================================================
# GROUND OF THE FIRST SHORE SET (Batch_003): these heights hold at the tile edges, so the new tiles join the old ones
# =====================================================================================
def shore_z(Y): return -.55 * np.clip((2 - np.asarray(Y, float)) / 4, 0, 1) ** 1.25
def sand_z(X, Y):
    X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); S = X + 2; w = sstep(2., 1.6, Y); low = sstep(.9, .1, Y); ph = Y * 7.2 + 1.3 * pn(S, Y, 4., .8, 1491, 2) + .35 * pn(S, Y, 4., 2.2, 1492, 2); f = ph % 1; rip = np.where(f < .64, f / .64, (1 - f) / .36); rip = rip * rip * (3 - 2 * rip); fade = sstep(-.45, .15, pn(S, Y, 4., .7, 1493, 2)); berm = .045 * np.exp(-((Y - .95 - .18 * pn(S, 0 * Y, 4., .6, 1494, 2)) / .28) ** 2)
    rill = -.028 * np.exp(-((((S - 1.35 - .22 * np.sin(Y * 2.3)) / .10)) ** 2)) * sstep(1.1, .4, Y) * sstep(-1.7, -.9, Y); return shore_z(Y) + w * (.03 * pn(S, Y, 4., .6, 1495, 3) + berm) + .017 * (rip - .5) * low * fade + rill
def flood_z(X, Y):
    X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); S = X + 2; e = 1 - sstep(1.55, 1.98, np.abs(Y)); ruts = sum(-.045 * np.exp(-((Y - y0 - .07 * pn(S, 0 * Y, 4., .6, 1501, 2)) / .17) ** 2) for y0 in (-.62, .62)); dips = sum(-a * np.exp(-(((X - x) / rx) ** 2 + ((Y - y) / ry) ** 2)) for x, y, rx, ry, a in ((-.75, -.45, .75, .48, .085), (.95, .50, .62, .55, .095), (.15, -.95, .40, .28, .05))); return e * (ruts + dips * win(S, 4., .5) + .030 * pn(S, Y, 4., 1., 1502, 3) + .010 * pn(S, Y, 4., 5., 1503, 2) - .008) + .03 * np.exp(-((np.abs(Y) - 1.62) / .14) ** 2)
def marsh_z(X, Y):
    X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); S = X + 2; hm = np.clip(pn(S, Y, 4., 1.3, 1561, 2), 0, 1); return np.interp(Y, [-2, -1.2, -.2, .6, 1.4, 2], [-.46, -.40, -.24, -.12, -.02, 0]) + sstep(2., 1.4, Y) * (.05 * pn(S, Y, 4., .9, 1562, 3) + .15 * hm * sstep(-1.7, -.6, Y) + .015 * pn(S, Y, 4., 5., 1563, 2))
def grav_z(X, Y): X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); S, T = X + 2, Y + 2; return .045 * pnoise_xy(S, T, 4., 3, 1581, 2, 4.) + .022 * pnoise_xy(S, T, 4., 9, 1582, 2, 4.) + .030 * np.sin(2 * np.pi * (S + .5 * np.sin(2 * np.pi * T / 4)) / 4 * 3) * .5
def grav_lens(X, Y): X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); return pnoise_xy(X + 2, Y + 2, 4., 4, 1583, 3, 4.)
def tile_conns(wl, extra=()): return [("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0)), *extra, ("water_level", (0, 0, wl), (0, 0, 1))]
def sq(b, zf, step, mats, matfn, colr, L=(-2, 2, -2, 2)): return ground(b, *L, step, zf, mats, matfn, colr)
def film(b, X, Y, Z, d, mat=WSURF, depth=.12, f=0., sp=.1, soft=.03, keep=None): return pfield(b, X, Y, Z, np.stack([np.clip(d / depth, 0, 1), np.clip(f + .3 * sstep(soft, 0, d), 0, 1), sp + 0 * X, .5 + 0 * X], -1), [mat], UV=np.stack([X, Y], -1), keep=d > -.012 if keep is None else keep)

# =====================================================================================
# FOAM CARDS, HARBOUR TILE, FREE PUDDLES, TIDE-POOL RINGS
# =====================================================================================
def rows32(a):
    """768 -> 512 rows (area weights 2:1 / 1:2), so that a 4 x 1.5 m strip ends in a power-of-two texture; its V axis still covers the full 1.5 m."""
    a = np.asarray(a, np.float32); q = a.reshape(-1, 3, *a.shape[1:]); return np.stack([(2 * q[:, 0] + q[:, 1]) / 3, (q[:, 1] + 2 * q[:, 2]) / 3], 1).reshape(-1, *a.shape[1:])
def write_strip(out, name, rgb, a, dxn, orm):
    n = rows32(dxn); n = n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-6); write_png_any(f"{out}/T_BM_{name}_BC.png", np.concatenate([q8(rows32(np.clip(rgb, 0, 1))), q8(rows32(a))[..., None]], -1)); write_png(f"{out}/T_BM_{name}_N.png", q8(n * .5 + .5)); write_png(f"{out}/T_BM_{name}_ORM.png", q8(rows32(orm)))
def foam_tex(name, edge_fn, cov_fn, tint, seed, l_m, w_m, cells=24, w=2048, h=768, relief=6.):
    """Foam strip l_m x w_m, tileable in U only; V = 0 seaward, V = 1 landward. cov_fn(v, edge, u, a4) -> cover 0..1."""
    def tex(out):
        n = 2048; a4 = lambda a: np.asarray(a)[: h * 2].reshape(h, 2, n).mean(1); lo, mid, fine = a4(fbm(n, 3, 3, 4, seed)), a4(fbm(n, 12, 12, 5, seed + 1)), a4(fbm(n, 200, 200, 2, seed + 2)); acc = a4(WB.foam_field(n, cells, seed + 3)); v = 1 - (np.arange(h) + .5)[:, None] / h; u = np.arange(w)[None] / w; row = fbm(n, 6, 6, 3, seed + 20)[7][None]; e = edge_fn(u, row); c = np.clip(cov_fn(v, e, u, lo, mid), 0, 1); a = cover(acc, c, .30) * (.60 + .40 * acc) * sstep(0, .06, v) * sstep(1., .97, v)
        rgb = ramp(np.clip(.50 + .5 * a + .25 * mid + .2 * fine + .1 * lo, 0, 1), tint); H = (a * relief + acc * a * relief * .6 + fine * .4 * a).astype(np.float32); dxn = dx_normal(H, l_m * 1000 / w); write_strip(out, name, rgb, a, dxn, np.stack([np.ones_like(a), .60 - .20 * a, 0 * a], -1))
    return tex
cover, q8 = WB.cover, WB.q8
def harbor_tile(seed, wall=None, chop=1., extra=None, foam=1., n=97, origin=None, notes="", conns=None, dep_=None, **k):
    """8 x 8 m of harbour water with the wave heights of ORRA-0146 at the open edges. wall(X, Y) -> distance to the wall; extra(X, Y, d) -> (height, foam) added inside the tile."""
    b = Buf(); t = np.linspace(-4, 4, n); X, Y = np.meshgrid(t, t, indexing="ij"); d = 4 - Y if wall is None else wall(X, Y); kk = pnoise_xy(X + 4, Y + 4, 8., 10, 1461, 3, 8.); f = np.clip(np.exp(-d / .22) * .95 + np.exp(-((d - .75 - .4 * kk) / .3) ** 2) * .45 + np.exp(-d / 1.2) * .3, 0, 1) * foam; Z = harbor_h(X, Y); dep = sstep(0, 3.2, d + .4 * kk) * .75 + .25
    if extra is not None: h, g = extra(X, Y, d); Z = Z + h; f = np.clip(np.maximum(f, g), 0, 1)
    if dep_ is not None: dep = dep_(X, Y, dep)
    pfield(b, X, Y, Z, np.stack([dep, f, np.clip(.5 + .3 * kk, 0, 1), .5 + 0 * X], -1), [WSURF], UV=np.stack([X + 4, Y + 4], -1)); r = dict(buf=b, module=(8, 8, 0), pivot="centre of the 8 x 8 m tile, z = 0 = mean water level (place at the harbour water height)", connections=conns or [("x-", (-4, 0, 0), (-1, 0, 0)), ("x+", (4, 0, 0), (1, 0, 0)), ("y-", (0, -4, 0), (0, -1, 0)), ("wall_edge", (0, 4, 0), (0, 1, 0)), ("water_level", (0, 0, 0), (0, 0, 1))], water_level=0., lod=WLOD, sharp=180., bed_z=-.4, view=dict(az=-118, ring=False, grnd=False, eye=2.1, ground_z=0., fig=(2.4, 4.7, .5), cube=(-2.6, 4.9, .5)), close=dict(at=(0, 3.4, 0), dist=3.4, az=-105, pitch=20), notes=notes); r.update(k); return r
def pud(b, X, Y, h, soft=.11, drops=(), z=.0012, mat=WPUD, dep=.62):
    a = sstep(0, soft, h); Z = z + 0 * X
    for x, y, r0, k in drops: d = np.hypot(X - x, Y - y); Z = Z + k * .55 * np.sin((d - r0) * 60) * np.exp(-((d - r0) / .08) ** 2) * a
    pfield(b, X, Y, Z, np.stack([dep * sstep(0, .5, h), 1 - a, .05 + 0 * X, .5 + 0 * X], -1), [mat], UV=np.stack([X, Y], -1), keep=h > -.05)
def ring_pool(b, shp, hfn, seed, wl, n=200, m=74, ledges=19, led=(.13, .30), lq=(.66, .93), gaps=(), limpets=130, stones=95, moss=.35, amp=1., mat=SHORE, wet=.30, matfn=None, mats=None, top=1.):
    """Free-standing rim of rock round a pool. shp(T) = outer radius, hfn(F, T) = height at share F of it. gaps = angles without ledge blocks."""
    T, F = np.meshgrid(-np.linspace(0, 2 * np.pi, n, endpoint=False), np.linspace(0, top, m), indexing="ij"); R = F * shp(T); X, Y, Z = R * np.cos(T), R * np.sin(T), hfn(F, T); P = np.stack([X, Y, Z], -1).reshape(-1, 3); w = sstep(0, .15, F); D = fbm3(P * 3.1, seed + 7, 4, .55).reshape(X.shape) * .070 * w * amp; D2 = noise3(P * 14, seed + 8).reshape(X.shape) * .010
    X = X + D * .8 * np.cos(T) * sstep(.6, .9, F); Y = Y + D * .8 * np.sin(T) * sstep(.6, .9, F); Z = Z + D + D2; mi = None if matfn is None else matfn(fmw(X, True), fmw(Y, True), fmw(Z, True), fmw(F, True)); pfield(b, X, Y, Z, vcol(X, wet, .25 + .8 * n2(X, Y, 1.4, seed + 9) * (moss > 0), .45 + .5 * D / .07 / max(amp, .01), .5 + .3 * n2(X, Y, .9, seed + 10, 1)), mats or [mat], mi, uv="box", wrap=True)
    zf = lambda x, y: hfn(np.hypot(x, y) / shp(np.arctan2(y, x)), np.arctan2(y, x)); g = np.random.default_rng(seed); near = lambda t: min([abs((t - a + np.pi) % (2 * np.pi) - np.pi) for a in gaps] or [9.]); q_ = lambda x, y: math.hypot(x, y) / float(shp(A([math.atan2(y, x)]))[0])
    for i in range(ledges):
        t = i / ledges * 2 * np.pi + g.uniform(-.12, .12); q = g.uniform(*lq); rr = q * float(shp(A([t]))[0]); x, y = rr * math.cos(t), rr * math.sin(t); r = g.uniform(*led) * (1 if near(t) > .34 else .35); blob(b, (x, y, z_at(zf, x, y) + r * .10), (r, r * g.uniform(.6, .9), r * g.uniform(.45, .8)), mat, key_seed(seed, i), 4 if r > .15 else 3, amp=.10, freq=1.6, facet=.34, wet=wet, moss=moss, flat_bottom=-.75)
    if stones: scatter(b, stones, key_seed(seed, "s"), (-1.8, 1.8, -1.8, 1.8), zf, .015, .07, accept=lambda x, y: q_(x, y) < .55, wet=1.)
    for i in range(limpets): t, q = g.uniform(0, 6.283), g.uniform(.45, .80); rr = q * float(shp(A([t]))[0]); x, y = rr * math.cos(t), rr * math.sin(t); r = g.uniform(.010, .022); blob(b, (x, y, z_at(zf, x, y) + .012), (r, r * .85, r * .75), LIME, key_seed(seed, "l", i), 2, amp=.10, flat_bottom=-.1, grime=.5, wet=.5)
    H = [[(.50 * float(shp(A([a]))[0]) * math.cos(a), .50 * float(shp(A([a]))[0]) * math.sin(a), z) for a in np.linspace(0, 2 * np.pi, 8, endpoint=False) for z in (-.55, -.33)]]
    for k in range(12): t0, t1 = k * np.pi / 6, (k + 1) * np.pi / 6; h = float(np.clip(np.mean(hfn(np.full(5, .68), np.linspace(t0, t1, 5))), .0, .7)); H.append([(q * float(shp(A([t]))[0]) * math.cos(t), q * float(shp(A([t]))[0]) * math.sin(t), z) for t in (t0, t1) for q, z in ((.46, -.45), (.60, h), (.78, h), (.98, -.3), (.98, -.45))])
    return zf, H
def fmw(a, wrap=False):
    a = np.asarray(a, float)
    if wrap: a = np.concatenate([a, a[:1]], 0)
    return (a[:-1, :-1] + a[1:, :-1] + a[1:, 1:] + a[:-1, 1:]) / 4
def ring_sheet(b, shp, hfn, seed, wl, top=.70, n=140, m=46, depth=.45, foam=None, over=.05, amp=1., speed=.04, chop=.002):
    T, F = np.meshgrid(-np.linspace(0, 2 * np.pi, n, endpoint=False), np.linspace(0, top, m), indexing="ij"); R = F * shp(T); X, Y = R * np.cos(T), R * np.sin(T); P = np.stack([X, Y, hfn(F, T)], -1).reshape(-1, 3); bed = hfn(F, T) + fbm3(P * 3.1, seed + 7, 4, .55).reshape(X.shape) * .070 * sstep(0, .15, F) * amp; Z = wl + chop * n2(X, Y, 4, seed + 11); return water(b, X, Y, Z, bed, np.stack([X, Y], -1), speed, 0. if foam is None else foam(X, Y, F, T), full=depth, over=over, wrap=True)
def rim_h(crest, floor, gaps, gl, seed, step=.085, foot=-.30, up=(.34, .66), dn=(.70, 1.0), noise=1.):
    """Height profile of a rock rim: floor, crest line of its own height, gaps = (angle, half width), gl = height in the gaps, stepped ledges."""
    def h(F, T):
        F, T = np.broadcast_arrays(np.asarray(F, float), np.asarray(T, float)); c, s = np.cos(T), np.sin(T); cr = crest + noise * (.22 * n2(c * 1.3, s * 1.3 + 5, 1., seed, 2) + .10 * n2(c * 5 + 7, s * 5, 1., seed + 1, 2)); cr = np.maximum(gl + .05, cr)
        for a, w in gaps: k = np.exp(-((((T - a + np.pi) % (2 * np.pi)) - np.pi) / w) ** 2); cr = cr * (1 - k) + gl * k
        fl = floor + .10 * n2(F * c * 2, F * s * 2 + 2, 1.4, seed + 2); u, d = sstep(*up, F), sstep(*dn, F); z = fl * (1 - u) + cr * u; z = z * (1 - d) + foot * d; st = np.floor(z / step + .25 * n2(c * 2, s * 2, 1., seed + 3)) * step; fr = (z - st) / step; return z * .45 + (st + step * sstep(.25, .75, fr)) * .55
    return h
def rim_r(a, b_, seed, wob=.20, rot_=0.):
    """Outer radius of an uneven oval a x b_."""
    def f(T): T = np.asarray(T, float); c, s = np.cos(T - rot_), np.sin(T - rot_); e = 1 / np.sqrt((c / a) ** 2 + (s / b_) ** 2); return e * (1 + wob * n2(np.cos(T) * 1.1 + 3, np.sin(T) * 1.1, 1., seed, 2) + .05 * n2(np.cos(T) * 4, np.sin(T) * 4 + 9, 1., seed + 1, 2))
    return f
