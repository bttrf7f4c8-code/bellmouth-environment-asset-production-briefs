"""ORRA-2221 to 2230: kit pieces worn by the coast, part A (deck floor, plinth, boat ramp, walls, gable, corner). The weather side is the outside, -Y."""
from kt_base import *
from kt_base import _post
from harbor_kit import turned as round_post
SHELL = tint_instance(GRAVEL, "ShellGrit", (1.16, 1.30, 1.50), False)
SIDE = (.115, .165)
def sea(ctx, k=.6, z0=0., n=(0, -1, 0)):
    """Salt and wind: outer faces bleached higher up, moss off them, dark runs low down."""
    n = np.asarray(n, float)
    def fn(V_, C): s = np.clip(.5 + fbm3(V_ * 2.1, 91, 3), 0, 1) * k * np.clip((V_[:, 2] - z0) / 1.5 + .35, .2, 1); C = C.copy(); C[:, 3] = np.clip(C[:, 3] + s * .45, 0, 1); C[:, 1] *= 1 - .7 * s; C[:, 2] = np.clip(C[:, 2] + .22 * k * np.clip(fbm3(V_ * (5, 5, .8), 92, 3), 0, 1), 0, 1); return C
    ctx.b.paint(fn)
def clad(b, f, u0, u1, v0, v1, seed, mat=BLEACH, ex=.18, w=.0, holes=(), lo=.10, hi=.19, miss=.0, tar=None, th=.012, rag=.006, scal=False, left=None):
    """Wall shingles in courses; holes = (u0, u1, v0, v1). tar = height up to which they are tarred. left(v) = left end of a course."""
    n = max(1, int(round((v1 - v0) / ex))); e = (v1 - v0) / n; r = np.random.default_rng(seed); O, R = f; tilt_ = math.atan2(th * 1.15, e)
    for j in range(n):
        a, c = v0 + j * e, v0 + (j + 1) * e; l0 = u0 if left is None else max(u0, left(a)); sp = [(l0, u1)]
        for h in holes:
            if a < h[3] - .02 and c > h[2] + .02: sp = [q for p in sp for q in ((p[0], min(p[1], h[0])), (max(p[0], h[1]), p[1])) if q[1] - q[0] > .035]
        for p, q in sp:
            x = p; m = mat if tar is None or c > tar else TARRED
            for i, l_ in enumerate(split_len(q - p, min(lo, (q - p) * .9), max(min(hi, q - p), lo), r)):
                if r.random() < miss: x += l_; continue
                d = r.uniform(-rag, rag) if j else 0.; y0, y1 = a + d, min(c + .035, v1); g = .0012 + r.uniform(0, .002); s0, s1 = x + (g if i or p > u0 + .01 else .0008), x + l_ - (g if x + l_ < q - .001 or q < u1 - .01 else .0008); lf = th * (1 + r.uniform(0, .25)); W_ = lambda u, v, t: O + R @ np.array([u, v, w - .001 + t])
                if scal: k = 5; ar = [(s0 + (s1 - s0) * (.5 - .5 * math.cos(math.pi * i_ / k)), y0 + (s1 - s0) * .42 * (1 - math.sin(math.pi * i_ / k))) for i_ in range(k + 1)]
                else: ar = [(s0, y0), (s1, y0)]
                poly = np.array(ar + [(s1, y1), (s0, y1)]); m_ = len(poly); z_ = lambda v: lf * (1 - (v - y0) / (y1 - y0)) + .0015
                Vt = np.array([W_(u, v, z_(v) + .0045) for u, v in poly]); Vb = np.array([W_(u, v, z_(v) - .0045 if v < y1 - .001 else .0) for u, v in poly]); o = r.random(2); T_ = TILE_M[mat]; uv = poly[:, ::-1] * (1, 1) / T_ + o; F, U = [], []
                for i_ in range(1, m_ - 1): F.append((0, i_, i_ + 1)); U.append(uv[[0, i_, i_ + 1]])
                b.add(Vt, np.array(F), np.array(U), [0, .08 * (r.random() < .3), r.uniform(.3, .7), r.uniform(.15, .95)], m); ne = m_ - 3 if scal else 1
                V2, F2, U2 = [], [], []
                for i_ in list(range(len(ar) - 1)) + [len(ar) - 1, m_ - 1]: j_ = (i_ + 1) % m_; n0 = len(V2); V2 += [Vb[i_], Vb[j_], Vt[j_], Vt[i_]]; F2.append((n0, n0 + 1, n0 + 2, n0 + 3)); d_ = np.abs(uv[j_] - uv[i_]); o_ = (.01, 0) if d_[0] < d_[1] else (0, .01); U2.append(np.array([uv[i_], uv[j_], uv[j_] + o_, uv[i_] + o_]))
                b.add(np.array(V2), np.array(F2), np.array(U2), [0, 0, .8, .35], m); x += l_
def lining(b, f, p, q, a, c, w=-.0120, mat=TIMBER, t=.0008):
    """Thin sheet between the boards and the shingles: the shingles have no back, and the joints of the boards are open. It has two sides and a real thickness t."""
    O, R = f; g = np.array([(p, a), (p, c), (q, c), (q, a)], float); e = np.array([(1, 1), (1, -1), (-1, -1), (-1, 1)]) * .0015; V = np.vstack([np.c_[g, np.full(4, w)], np.c_[g + e, np.full(4, w + t)]]); F = np.array([(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
    U = np.vstack([g, g + e]); uv = U[F]; uv[2::2] += (V[F[2::2], 2] - w)[..., None] * [1., 0.]; uv[3::2] += (V[F[3::2], 2] - w)[..., None] * [0., 1.]; b.add(V @ R.T + O, F, uv / TILE_M[mat], [0, 0, 1., .5], mat)
def under_boards(b, f, u0, u1, v0, v1, seed, holes=(), w0=-.036, w1=-.0125, mat=TIMBER):
    vs = sorted({v0, v1, *[q for h in holes for q in h[2:]]})
    for a, c in zip(vs[:-1], vs[1:]):
        us = [(u0, u1)]
        for h in holes:
            if h[2] < (a + c) / 2 < h[3]: us = [q for p in us for q in ((p[0], h[0]), (h[1], p[1])) if q[1] - q[0] > .01]
        for p, q in us: boards(b, f, p, q, a, c, w0, w1, "u", key_seed(seed, a, p), .16, .22, cheap=True, mat=mat, gap=.0012); lining(b, f, p, q, a, c, w1 + .0005, mat)
def domes(b, f, u0, u1, v0, v1, seed, d=.135, mats=((LIME, .6), (BASALT, .4)), holes=(), h=.6, moss=.1, wet=0., ph=0):
    """Round sea cobbles bedded in mortar: one half ellipsoid per stone, laid in rows with half steps."""
    r = np.random.default_rng(seed); O, R = f; nv = max(1, int(round((v1 - v0) / (d * .88)))); ev = (v1 - v0) / nv; seg, rg = 11, 4
    for j in range(nv):
        x = u0; first = True
        for l_ in split_len(u1 - u0, d * .80, d * 1.42, r):
            c = np.array([x + l_ / 2, v0 + (j + .5) * ev + r.uniform(-.06, .06) * ev]); x += l_
            if any(q[0] - .02 < c[0] < q[1] + .02 and q[2] - .02 < c[1] < q[3] + .02 for q in holes): continue
            ax, ay, az = (l_ - .010) / 2, (ev * r.uniform(.94, 1.10) - .008) / 2, d * h * r.uniform(.40, .60); an = r.uniform(-.22, .22); t = np.arange(seg) * 2 * np.pi / seg + r.uniform(0, 1); pw = r.uniform(2.1, 2.7); wob = 1 + .05 * np.sin(2 * t + r.uniform(0, 6)) + .04 * np.sin(3 * t + r.uniform(0, 6)); ct, st_ = np.sign(np.cos(t)) * np.abs(np.cos(t)) ** (2 / pw), np.sign(np.sin(t)) * np.abs(np.sin(t)) ** (2 / pw); V_ = []
            for k in range(rg): q = k / rg * math.pi / 2; rr = math.cos(q) ** .75 * wob; lx, ly = ax * rr * ct, ay * rr * st_; V_.append(np.c_[c[0] + np.clip(lx * math.cos(an) - ly * math.sin(an), -ax, ax), c[1] + lx * math.sin(an) + ly * math.cos(an), np.full(seg, az * math.sin(q) - .012)])
            V_ = np.vstack(V_ + [[[c[0], c[1], az - .012]]]); F = [(k * seg + i, k * seg + (i + 1) % seg, (k + 1) * seg + (i + 1) % seg, (k + 1) * seg + i) for k in range(rg - 1) for i in range(seg)] + [((rg - 1) * seg + i, (rg - 1) * seg + (i + 1) % seg, rg * seg, -1) for i in range(seg)]; F = np.array(F); m = r.choice(len(mats), p=[q[1] for q in mats]); mt = mats[m][0]; T_ = TILE_M[mt]; o = r.random(2); uv = V_[:, :2] * 1.0 / T_ + o; q = np.where(F < 0, F[:, :1], F); C = np.tile([wet, moss * (r.random() < .5), .35, r.uniform(.2, .95)], (len(V_), 1)); C[:seg, 2] = .95
            b.add(V_ @ R.T + O, F, uv[q], C, mt)
def brick_row(b, f, u0, u1, v0, w0, w1, seed, h=.065, n=1, L=.215, mat=BRICKFACE):
    r = np.random.default_rng(seed)
    for j in range(n):
        x = u0; k = max(1, int(round((u1 - u0) / (L + .010)))); e = (u1 - u0) / k; o = e / 2 * (j % 2); xs = [u0] + [u0 + o + i * e for i in range(0 if o else 1, k + (0 if o else 0))] + [u1]; xs = sorted(set(np.round(xs, 5)))
        for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])): bx(b, f, a + .004, c - .004, v0 + j * (h + .010) + .002, v0 + j * (h + .010) + h, w0, w1 + r.uniform(-.004, .001), mat, key_seed(seed, j, i), r=.006, grime=r.uniform(.3, .7), shade=float(r.uniform(.2, .9)))
    return v0 + n * (h + .010)

# ---------------------------------------------------------------- 2221 open deck
def spaced_deck(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); js = (.070, .535, 1.0, 1.465, 1.930); r = np.random.default_rng(seed); xs = np.r_[0, np.cumsum(split_len(2., .108, .150, r))]
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])):
        T(b, .004, 1.996, a + .008, c - .008, -.040, -.0005 - r.uniform(0, .004), BLEACH, s("b", k), "u", FL, r=.009, wear=.010, checks=int(r.random() < .75) + 1, fix=js, grime=r.uniform(.4, .8), moss=.05 * (k % 3 == 0))
        for x in js: nail(b, (x + r.uniform(-.012, .012), (a + c) / 2 + r.uniform(-.01, .01), -.0045), UP, .0075, s("n", k, x))
    for x in js: T(b, x - .040, x + .040, .108, 1.892, -.170, -.0385, BLEACH, s("j", x), "v", FL, r=.009, grime=.75, moss=.12, wet=.12); bx(b, FL, x - .042, x + .042, .112, 1.888, -.0395, -.0365, LEAD, s("lf", x), r=0)            # joists under strips of lead
    for y0, y1 in ((.030, .100), (1.900, 1.970)): T(b, .010, 1.990, y0, y1, -.190, -.0405, BLEACH, s("rm", y0), "u", FL, r=.010, wear=.008, checks=2, grime=.6, moss=.06)
    ctx.hbox(0, 2, 0, 2, -.19, 0); sea(ctx, .8, -1.); return done(ctx, module=(2., 2., 3.), pivot="corner of the panel, walking surface", connections=tedge() + [("footing", (0, 0, -.19), (0, 0, -1))], view=dict(az=-58, ground_z=-.5), close=dict(at=(.5, .45, -.02), az=-58, pitch=26, dist=1.5), notes="Open deck for places where spray comes over: silvered boards 12 cm wide with 16 mm of air between them, joists under strips of lead, rusty nail heads. Water and sand fall through. Same size, thickness and edge beams as FloorPanel_2m; as an upper floor it lets light and rain through.")

# ---------------------------------------------------------------- 2222 plinth at the water's edge
def sea_plinth(seed):
    ctx = Ctx(seed); b = ctx.b; r = np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); e = .006; L = 4.; zs = [-1.0, -.66, -.34, -.17]; bx(b, FL, .3, 3.7, .3, 3.7, -1.0, -.05, GRIT, 3, r=0, grime=1.)
    for k, (O, U) in enumerate((((0, 0, 0), (1, 0, 0)), ((L, 0, 0), (0, 1, 0)), ((L, L, 0), (-1, 0, 0)), ((0, L, 0), (0, -1, 0)))):
        U = np.array(U, float); f = (np.array(O, float), np.stack([U, (0, 0, 1.), np.cross(U, (0, 0, 1.))], 1))
        for j, (z0, z1) in enumerate(zip(zs[:-1], zs[1:])):  # big blocks with edges rounded by the sea, washed joints
            x = e + .30 * (j % 2)
            for i, l_ in enumerate(split_len(L - 2 * e - .30, .55, 1.05, r)): block(b, (l_ - .016, .34, z1 - z0 - .014), f[0] + f[1] @ np.array([x + l_ / 2, (z0 + z1) / 2, -.17 - e - r.uniform(0, .022)]), np.stack([f[1][:, 0], -f[1][:, 2], f[1][:, 1]], 1), LIME, s("f", k, j, i), r=.050, step=.085, amp=.014, freq=4.2, chips=.012, moss=.10 + .35 * (j == 0), wet=.55 - .22 * j); x += l_
        x = e
        for i, l_ in enumerate(split_len(L - .42 - e, .70, 1.10, r)): bx(b, f, x + .004, x + l_ - .004, -.166, -.0010 - r.uniform(0, .002), -.42, -e, LIME, s("k", k, i), hewn=True, r=.030, amp=.006, chips=.016, moss=.04, wet=.10, grime=.4); x += l_
        n = 60; q = np.c_[r.uniform(.1, 3.9, n * 3), r.normal(-.78, .10, n * 3)]; q = q[(q[:, 1] > -.98) & (q[:, 1] < -.55)]; barnacles(b, np.array([f[0] + f[1] @ np.array([u, v, -.004]) for u, v in q]), np.tile(f[1][:, 2], (len(q), 1)), s("bn", k), .012)
        q = np.c_[r.uniform(.1, 3.9, 34), np.full(34, -.665) + r.normal(0, .015, 34)]; q = np.repeat(q, 4, 0) + r.normal(0, .02, (136, 2)); fronds(b, np.array([f[0] + f[1] @ np.array([u, v, -.002]) for u, v in q]), np.tile(f[1][:, 2], (136, 1)), .20, .020, s("fr", k), .20)
    m = L - .84; ys = np.r_[0, np.cumsum(split_len(m, .55, .85, r))] + .42                                           # worn slabs, with a shallow gutter that leads to the front edge
    for j, (a, c) in enumerate(zip(ys[:-1], ys[1:])):
        for (p, q) in ((.42, 1.86), (2.14, 3.58)):
            x = p
            for i, l_ in enumerate(split_len(q - p, .60, .90, r)): bx(b, FL, x + .005, x + l_ - .005, a + .005, c - .005, -.080, -.0015 - r.uniform(0, .003), LIME, s("p", j, p, i), hewn=True, r=.020, amp=.005, chips=.012, moss=.03, wet=.08, grime=.4); x += l_
        bx(b, FL, 1.865, 2.135, a + .003, c - .003, -.09, -.020, LIME, s("g", j), hewn=True, r=.012, amp=.004, chips=.008, moss=.15, wet=.6, grime=.7)
    f = (np.array([0, 0, 0.]), FR[1])
    for x in (.70, 3.30): lathe(b, [(0, .0), (.060, 0), (.060, .012), (.030, .022), (.026, .058), (0, .058)], P3(f, x, -.24, -.010), (0, -1, 0), 14, IRON, s("rb", x)); ring(b, P3(f, x, -.335, .030), .095, .013, (0, 1, .12), IRON, s("rr", x), 22, 8)
    ctx.hbox(0, 4, 0, 4, -1.0, 0); return done(ctx, module=(4., 4., 3.), pivot="corner of the tile, walking surface", connections=tedge(4., 4.) + [("gutter", (2, 0, -.02), (0, -1, 0))], view=dict(az=-55, ground_z=-.86), close=dict(at=(.75, 0, -.40), az=-58, pitch=14, dist=2.0), notes="Plinth for the water's edge: large blocks with edges rounded by the sea and washed-out joints, weed and barnacles on the lowest course, a shallow gutter in the paving that leads to the front, two mooring rings at the front. Size, height and joints of FoundationTile_4m; the kerb is level all round, so walls stand on it as usual. The weed line lies 0.65 m below the floor.")

# ---------------------------------------------------------------- 2223 boat ramp
def boat_ramp(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); RL, RH = 2., .5; th = math.atan2(RH, RL); LN = math.hypot(RL, RH); c_, s_ = math.cos(th), math.sin(th); f = (np.array([0, -RL, -RH]), np.stack([(1., 0, 0), (0, c_, s_), (0, -s_, c_)], 1)); z = lambda y: y * .25
    for i, v in enumerate((.10, .58, 1.06, 1.54, 1.97)): T(b, .02, 1.98, v - .070, v + .070, -.190, -.062, BLEACH, s("sl", i), "u", f, r=.014, wear=.010, checks=2, moss=.2, wet=.3 - .05 * i, grime=.7)                    # sleepers
    for x in (.42, 1.58): T(b, x - .080, x + .080, .012, LN - .004, -.0635, .030, BLEACH, s("sk", x), "v", f, r=.018, wear=.016, checks=4, step=.25, moss=.05, wet=.2, grime=.8); [bolt(b, P3(f, x + d, v, .0295), f[1][:, 2], .013, s("sb", x, v, d)) for v in (.10, .58, 1.06, 1.54, 1.97) for d in (-.045, .045)]      # skids, greased and worn
    for (a, c) in ((.535, .800), (.806, 1.000), (1.006, 1.200), (1.206, 1.465)): T(b, a, c, .016, LN - .008, -.0632, -.0205 - r.uniform(0, .003), BLEACH, s("wk", a), "v", f, r=.010, wear=.010, checks=2, moss=.12, wet=.2, grime=.7)                                         # foot path between them
    for k, v in enumerate(np.arange(.22, LN - .1, .24)): T(b, .56, 1.44, v - .015, v + .015, -.0225, -.004, BLEACH, s("cl", k), "u", f, r=.006, checks=0, grime=.8)
    for x0, x1 in ((.0, .325), (1.675, 2.0)):               # beach stones packed beside the skids
        for i in range(26): u, v = r.uniform(x0 + .06, x1 - .06), r.uniform(.06, LN - .08); q = r.uniform(.07, .15); block(b, (q * 1.25, q, q * .75), P3(f, u, v, -.115 - q * .1), f[1] @ rot("z", r.uniform(0, 3)), LIME if i % 3 else BASALT, s("bs", x0, i), r=q * .32, step=.05, amp=.006, chips=0, moss=.15, wet=.4 * (v < .8))
        fs = f; field(b, x0 + .002, x1 - .002, -RL + .01, -.012, .09, lambda X, Y: Y * .25 - .115 + .012 * fbm3(np.stack([X.ravel() * 6, Y.ravel() * 6, 0 * X.ravel()], 1), 5, 2).reshape(X.shape), SHELL)
    hew(b, (1.98, .16, .52), (1., -.090, -.300), I3, LIME, s("hd"), r=.02, amp=.006, chips=.016, moss=.2, wet=.1); q = r.uniform(size=(40, 2)); barnacles(b, np.array([P3(f, .42 + (.082 if i % 2 else -.082) if i % 4 < 2 else 1.58 + (.082 if i % 2 else -.082), .05 + .5 * a, -.03 - .025 * c) for i, (a, c) in enumerate(q)]), np.array([(1 if i % 2 else -1, 0, 0) for i in range(40)], float), s("bn"), .011)
    lathe(b, [(.055, 0), (.055, .012), (.028, .022), (.024, .06), (0, .06)], P3(f, 1.0, 1.99, -.022), f[1][:, 2], 14, IRON, s("rg")); ring(b, P3(f, 1.0, 1.93, .012), .062, .010, f[1][:, 2] + np.array([0, .2, 0]), IRON, 7, 18, 7)
    ctx.hulls.append([(x, y, q) for x in (0, 2) for y, q in ((-RL, -RH), (-RL, -RH - .15), (0, -.55), (0, 0))]); [ctx.hull(f, x - .08, x + .08, 0, LN, 0, .03) for x in (.42, 1.58)]
    ctx.b.paint(lambda V_, C: np.c_[np.clip(C[:, 0] + .5 * sstep(-.28, -.42, V_[:, 2]), 0, 1), np.clip(C[:, 1] + .25 * sstep(-.25, -.42, V_[:, 2]), 0, .8), C[:, 2:]]); return done(ctx, module=(2., RL, RH), pivot="left end of the upper edge, level with the floor it leads to", connections=[("floor", (1, 0, 0), (0, 1, 0)), ("ground", (1, -RL, -RH), (0, -1, 0)), ("roller", (1, -1., -.25), (0, 0, 1))], view=dict(az=-52, ground_z=-RH - .02), close=dict(at=(.6, -1.2, -.25), az=-52, pitch=22, dist=1.9), notes="Ramp for hauling a rowing boat up to a boat house floor: two worn skids 1.16 m apart, a foot path with battens between them, beach stones beside them, wet and grown over at the foot. Length, height and slope of FoundationRamp_2m. FoundationRamp_SkidRoller lies loose across the skids.")
def skid_roller(seed):
    ctx = Ctx(seed); b = ctx.b; round_post(b, [(0, -.80), (.036, -.80), (.044, -.792), (.047, -.60), (.050, -.30), (.046, 0), (.050, .30), (.047, .60), (.044, .792), (.036, .80), (0, .80)], seed, n=32, checks=3, mat=BLEACH, amp=.002, O=(0, 0, .0795), axis=(1, 0, 0), dens=.3, depth=.006)
    ctx.hbox(-.8, .8, -.05, .05, .03, .13); return done(ctx, module=None, pivot="middle of the roller, on the line of the ramp (0.03 m below the top of the skids)", connections=[("ramp", (0, 0, 0), (0, 0, -1))], view=dict(az=-55, ground_z=.03), close=dict(at=(-.5, 0, .08), az=-50, pitch=18, dist=.9), notes="Loose wooden roller, 1.60 m long and 0.10 m thick, for hauling a boat over the skids. Turns round X.")

# ---------------------------------------------------------------- 2224 half wall of boat planking
def clinker_half(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); r = np.random.default_rng(seed); n = 7; H0, H1 = .050, 1.425; e = (H1 - H0) / n; mats = [TARRED, TARRED, TARRED, HRED, P_BLUE, P_BLUE, P_CREAM]; bul = lambda z: .058 * math.sin(math.pi * min(max((z + .02) / 1.44, 0), 1)) ** .8; X = np.linspace(.0008, 1.9992, 9)
    for k in range(n):                                       # strakes, each lapping 3 cm over the one below, along a gentle belly
        z0, z1 = H0 + k * e - .015, H0 + (k + 1) * e + .015; vs = np.linspace(0, 1, 4); G = np.array([[(x, -(bul(z0 + (z1 - z0) * v) - .036 + .017 * (1 - v)), z0 + (z1 - z0) * v) for v in vs] for x in X]); slab_grid(b, G, .015, mats[k], s("st", k), grime=.55); [lathe(b, [(.0065, 0), (.0045, .0025), (0, .003)], (x, -(bul(z0 + .018) - .036 + .0168), z0 + .018), (0, -1, 0), 7, COPPER, s("rv", k, i), grime=.6) for i, x in enumerate(np.arange(.07, 1.97, .124))]
    for i, x in enumerate((.10, .48, .86, 1.24, 1.62, 1.90)): zz = np.linspace(.03, 1.44, 8); sweep(b, [(x, -(bul(z) - .036 - .017) + .020, z) for z in zz], .034, .044, (1, 0, 0), TIMBER, s("rb", i), .55, bevel=.12)                                                          # steamed ribs behind
    for x0, x1 in ((.0008, .070), (1.930, 1.9992)): T(b, x0, x1, .052, 1.440, -TW + .004, -.066, TIMBER, s("po", x0), "v", r=.007)
    T(b, .0006, 1.9994, -.004, .095, -TW + .004, -.012, TIMBER, s("si"), "u", r=.010, wear=.006, checks=2, grime=.75, wet=.1); T(b, .0006, 1.9994, 1.345, 1.442, -TW + .004, -.072, TIMBER, s("tp"), "u", r=.007)
    T(b, .0008, 1.9992, 1.4405, 1.495, -.182, .030, BLEACH, s("cap"), "u", r=.020, wear=.010, checks=2, fix=(.25, 1.75)); q = [(.0008, -.034, 1.408), (1.9992, -.034, 1.408)]; tube(b, np.array([(x, -.030 - .002 * math.sin(x * 5), 1.398) for x in np.linspace(.0008, 1.9992, 25)]), .021, ROPE, 10, s("fd"), amp=.0012); [T(b, x - .012, x + .012, 1.372, 1.424, .0, .056, LEAD, s("sc", x), "v", r=.003, checks=0) for x in (.25, .75, 1.25, 1.75)]                      # rubbing rope under the gunwale
    ctx.hbox(0, 2, 0, TW, 0, 1.5); ctx.hbox(0, 2, -.045, .02, .25, 1.45); sea(ctx, .5); return done(ctx, module=(2., 0, 1.5), pivot=WPIV, connections=WC[:3] + [edge("head", (0, 0, 1.5))], view=dict(az=-60), close=dict(at=(.6, 0, .95), az=-60, pitch=10, dist=1.6), notes="Half storey made from the side of an old boat: seven lapped strakes with copper rivets on ribs, still in the boat's colours, a rope fender under the cap. The planking bellies out by up to 4 cm in front of the grid line and ends on the line at the bottom and the top. Height, cap and ends of HalfWall_2m.")

# ---------------------------------------------------------------- 2225 shingled wall
def shingle_wall(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); H = WH; frame2(b, 2., H, s("f"), mids=(.68, 1.32), girt=1.42); under_boards(b, FR, .0008, 1.9992, -.004, H, s("ub")); clad(b, FR, .0, 2., .0, H, s("sh"), ex=.176, w=-.012, miss=.012, tar=.72)
    T(b, .0008, 1.9992, -.004, .055, -.013, .020, TARRED, s("wb"), "u", r=.006, checks=1, grime=.8)                      # water board at the foot
    for z in (1.02, 2.10): T(b, .0008, 1.9992, z - .032, z + .032, .0, .026, BLEACH, s("sl", z), "u", r=.007, wear=.007, checks=2, fix=(.20, 1., 1.80)); [bolt(b, W(x, z, .0255), (0, -1, 0), .012, s("sb", z, x)) for x in (.20, 1., 1.80)]                                                 # storm laths bolted through to the frame
    ctx.hbox(0, 2, 0, TW, 0, 3.); sea(ctx, .8); return done(ctx, module=(2., 0, 3.), tiles=("x",), loose=(BLEACH, TARRED, TIMBER, IRON), pivot=WPIV, connections=WC, view=dict(az=-60), close=dict(at=(.7, 0, .85), az=-60, pitch=8, dist=1.7), notes="Full storey clad with split shingles that the salt has turned silver; the lowest four courses are tarred. Two storm laths, bolted through to the frame, hold the cladding in a gale; a few shingles have gone and show the boards. Frame, size and ends of FullWall_2m.")

# ---------------------------------------------------------------- 2226 cobble wall with brick lacing
def cobble_wall(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); fb = back(ST); bx(b, FR, .0015, 1.9985, .0, 2.840, -ST + .032, -.032, GRIT, 3, r=0, grime=.75); bands = (.0, .86, 1.79); tops = []
    for i, z in enumerate(bands): top = brick_row(b, FR, .001, 1.999, z + .002, -.145, -.002, s("b", i), n=2); brick_row(b, fb, -1.999, -.001, z + .002, -.145, -.002, s("c", i), n=2); tops.append(top)
    for i, (a, c) in enumerate(zip(tops, bands[1:] + (2.84,))): domes(b, mv(FR, w=-.036), .004, 1.996, a + .004, c - .002, s("d", i), wet=.12 * (i == 0), moss=.05); domes(b, mv(fb, w=-.036), -1.996, -.004, a + .004, c - .002, s("e", i), moss=.05)
    for y0, y1 in ((.012, .130), (.170, .288)): T(b, .0008, 1.9992, 2.846, WH, -y1, -y0, TIMBER, s("wp", y0), "u", r=.010, wear=.005, checks=2)
    bx(b, FR, .02, 1.98, 2.82, 2.960, -.20, -.10, GRIT, 5, r=0, grime=1.); [T(b, x - .045, x + .045, 2.885, WH - .012, -.284, -.016, TIMBER, s("tie", x), "w", r=.006, checks=0) for x in (.5, 1.5)]
    ctx.hbox(0, 2, 0, ST, 0, 3.); sea(ctx, .5); return done(ctx, module=(2., 0, 3.), tiles=("x",), loose=(BRICKFACE, LIME, BASALT, TIMBER), pivot=WPIV, connections=WC, view=dict(az=-60), close=dict(at=(.8, 0, 1.0), az=-60, pitch=8, dist=1.6), notes="Full storey of round cobbles from the beach, light and dark, bedded in mortar between lacing courses of brick, 0.30 m thick, both faces alike. Wall plates, floor and roof connections of StoneWall_2m. Cobbles cannot make a corner: close it with StoneWall_SeaCobblePier.")
def cobble_pier(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); a, c = -.024, ST + .026; bx(b, FL, a + .012, c - .012, a + .012, c - .012, .0, WH - .01, GRIT, 3, r=0, grime=.8); h = .076; n = int(round(WH / h)); h = WH / n; r = np.random.default_rng(seed); m = (c - a)
    for j in range(n):                                       # brick pier, courses of headers and stretchers in turn round a mortar core
        z0, z1 = j * h + .004, (j + 1) * h - .004; e = m / 3 if j % 2 else m / 1.5
        for k in range(4):
            O = np.array([[a, a], [c, a], [c, c], [a, c]][k]); U = np.array([[1, 0], [0, 1], [-1, 0], [0, -1]][k], float); f = (np.array([*O, 0.]), np.stack([np.array([*U, 0.]), (0, 0, 1.), np.cross([*U, 0.], (0, 0, 1.))], 1)); us = [.004, e - .004] if j % 2 == 0 else [.004, m / 3 - .004]
            bx(b, f, 0 + .001, (2 * m / 3 if j % 2 == 0 else m / 3 * 2) - .004, z0, z1, -m / 3 + .004, .0 + r.uniform(-.002, .0), BRICKFACE, s(j, k), r=.006, grime=r.uniform(.3, .7), shade=float(r.uniform(.2, .9)), wet=.15 * (j < 3)) if j % 2 == 0 else bx(b, f, m / 3 + .004, m - .001, z0, z1, -m / 3 + .004, .0 + r.uniform(-.002, .0), BRICKFACE, s(j, k), r=.006, grime=r.uniform(.3, .7), shade=float(r.uniform(.2, .9)), wet=.15 * (j < 3))
    ctx.hbox(a, c, a, c, 0, 3.); sea(ctx, .5); return done(ctx, module=None, pivot="grid point, floor level", connections=[edge("foot", (0, 0, 0)), edge("head", (0, 0, 3.))], view=dict(az=-55), close=dict(at=(.12, 0, 1.4), az=-50, pitch=8, dist=1.2), notes="Brick pier 0.35 m square for corners, T joints and free ends of the cobble wall.")

# ---------------------------------------------------------------- 2227 window wall with storm flap
def storm_window(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); o = WO; H = WH; frame2(b, 2., H, s("f"), ops=[o], knees=False); ho = [(o["x0"], o["x1"], o["z0"], o["z1"])]; n = 15; e = (H + .004) / n; lv = [-.004 + k * e for k in range(n + 1)]
    lo = max(k for k in range(n + 1) if lv[k] <= o["z0"] + .02); hi = min(k for k in range(n + 1) if lv[k] >= o["z1"] - .02); K = dict(w=-.016, t=.021, mat=TARRED); lap_boards(b, FR, .0008, 1.9992, lv[0], lv[lo], s("a"), lo, **K); lap_boards(b, FR, .0008, 1.9992, lv[hi], lv[n], s("c"), n - hi, **K); [lap_boards(b, FR, p + .0008, q - .0008, lv[lo], lv[hi], s("m", p), hi - lo, **K) for p, q in ((0, o["x0"] - .03), (o["x1"] + .03, 2.))]
    T(b, .415, 1.585, 2.2, 2.340, -TW + .008, -.0370, TIMBER, s("hd"), r=.006); T(b, .415, 1.585, .775, .8985, -TW + .008, -.0372, TIMBER, s("sl"), r=.006); [T(b, *q, 1.36, 1.47, -TW + .016, -.041, TIMBER, s("g", q[0]), r=.006) for q in ((.075, .418), (1.582, 1.925))]; [T(b, .95, 1.05, *q, -TW + .010, -.042, TIMBER, s("cr", q[0]), "v", r=.006) for q in ((.118, .777), (2.338, H - .148))]
    for x0, x1 in ((.4995, .512), (1.488, 1.5005)): T(b, x0, x1, .8990, 2.1995, -TW + .006, .012, P_CREAM, s("jl", x0), "v", r=.003, checks=0)
    for q, g in (((.405, .500, .87, 2.23), "v"), ((1.500, 1.595, .87, 2.23), "v"), ((.385, 1.615, 2.200, 2.315), "u")): T(b, *q, -.018, .030, P_CREAM, s("ar", q[0], q[2]), g, r=.006, wear=.005, checks=0)
    hew(b, (1.24, .150, .070), (1.0, -.020, .864), rot("x", .08), LIME, s("sill"), r=.012, amp=.003, chips=.010, moss=.05); drape(b, (W(0, 2.320, 0), np.stack([(1., 0, 0), (0, math.cos(.35), math.sin(.35)), (0, -math.sin(.35), math.cos(.35))], 1)), .36, 1.64, -.085, .004, .004, LEAD, 7, nu=9, nv=3, amp=.0015)
    for x in (.42, 1.58): rod(b, W(x, 1.02, .028), W(x, 1.02, .060), .008, IRON, 5, 8); tube(b, [W(x, 1.02, .058), W(x, .985, .066), W(x, 1.02, .078), W(x, 1.055, .070)], .006, IRON, 7, 6)                       # hooks that take the props of the flap
    ctx.hbox(0, .5, 0, TW, 0, 3.); ctx.hbox(1.5, 2, 0, TW, 0, 3.); ctx.hbox(.5, 1.5, 0, TW, 0, .9); ctx.hbox(.5, 1.5, 0, TW, 2.2, 3.); sea(ctx, .5); return done(ctx, module=(2., 0, 3.), tiles=("x",), loose=(TARRED, TIMBER, LEAD), pivot=WPIV, connections=WC + [("window", (1., 0, .90), (0, 1, 0)), ("flap", (1., -.052, 2.262), (1, 0, 0))], view=dict(az=-60), close=dict(at=(.55, 0, 1.0), az=-58, pitch=10, dist=1.5), notes="Full storey in tarred weatherboards with the standard window opening of 1.00 x 1.30 m, sill 0.90 m: it takes the frames ORRA-0053, 0056 and 0079. Limewashed casing, stone sill, lead over the head. WindowWall_StormFlap hangs from the head of the casing and closes the opening in a gale.")
def storm_flap(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); xs = np.r_[-.575, -.575 + np.cumsum(split_len(1.15, .13, .18, np.random.default_rng(seed)))]; H = 1.36
    for k, (a, c) in enumerate(zip(xs[:-1], xs[1:])): T(b, a + .001, c - .001, -H, -.012, -.012, .014, P_BLUE, s("p", k), "v", r=.004, wear=.005)
    [T(b, x - .012, x + .012, -H + .004, -.016, -.010, .011, P_BLUE, s("tg", x), "v", r=.0015) for x in xs[1:-1]]
    for z in (-1.18, -.20): T(b, -.545, .545, z - .055, z + .055, .0135, .038, P_BLUE, s("l", z), "u", r=.006, wear=.006)
    for sg in (-1, 1): ts(b, W(sg * .46, -1.10, .0255), W(sg * .08, -.27, .0255), .024, .085, P_BLUE, s("d", sg), up=(1, 0, 0), r=.004)
    for x in (-.40, .40): T(b, x - .024, x + .024, -.62, -.002, .0378, .0445, IRON, s("st", x), "v", r=.002, checks=0); ring(b, (x, 0, 0), .013, .006, (1, 0, 0), IRON, s("kn", x), 14, 6); [bolt(b, W(x, z, .044), (0, -1, 0), .008, s("b", x, z)) for z in (-.15, -.35, -.56)]
    for x in (-.58, .58): lathe(b, [(.0, 0), (.010, 0), (.010, .03), (0, .03)], W(x * .93, -1.18, .036), (0, -1, 0), 9, IRON, s("ey", x)); tube(b, [W(x * .93, -1.18, .060), W(x * .92, -1.05, .050), W(x * .92, -.40, .047), W(x * .92, -.36, .058)], .007, IRON, 8, s("pr", x))           # props folded up against the leaf
    ctx.hbox(-.575, .575, -.045, .012, -H, 0); return done(ctx, module=None, pivot="middle of the hinge line at the upper edge; the leaf hangs down", connections=[("hinge", (0, 0, 0), (1, 0, 0))], view=dict(az=-60, ground_z=-1.5), close=dict(at=(.2, 0, -.3), az=-60, pitch=4, dist=1.4), notes="Storm flap, 1.15 x 1.36 m, hinged at its upper edge. Closed at 0 degrees; it opens upwards and outwards round X by 0 to -105 degrees (Blender angle: the lower edge moves towards -Y) and is held by two iron props, which are modelled folded up.")

# ---------------------------------------------------------------- 2228 doorway with flood boards
def flood_door(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); o = DO; H = WH; frame2(b, 2., H, s("f"), ops=[o], knees=False); hole = [(o["x0"] - .045, o["x1"] + .045, -.1, 2.30)]; under_boards(b, FR, .0008, 1.9992, 1.12, H, s("ub"), [(o["x0"], o["x1"], 1.12, 2.24)]); clad(b, FR, 0, 2., 1.19, H, s("sh"), ex=.181, w=-.012, holes=hole)
    for p, q in ((.0, o["x0"]), (o["x1"], 2.)):              # tarred boards up to the flood line, under a lead drip
        xs = np.r_[p, p + np.cumsum(split_len(q - p, .13, .17, np.random.default_rng(s("tb", p))))]; [T(b, a + .0008, c - .0008, -.004, 1.125, -.036, .004, TARRED, s("t", p, i), "v", r=.004, wear=.003, checks=int(i % 2)) for i, (a, c) in enumerate(zip(xs[:-1], xs[1:]))]
        T(b, p + .0008, q - .0008, 1.120, 1.200, -.030, .034, TARRED, s("rl", p), "u", r=.010, checks=1); bx(b, FR, p + .001, q - .001, 1.1995, 1.2035, -.012, .040, LEAD, 5, r=0)
    T(b, .355, 1.645, 2.24, 2.420, -TW - .012, -.0370, TIMBER, s("hd"), r=.010, wear=.006, checks=2); T(b, .95, 1.05, 2.418, H - .148, -TW + .010, -.042, TIMBER, s("cr"), "v", r=.006); [T(b, *q, 1.36, 1.47, -TW + .016, -.041, TIMBER, s("g", q[0]), r=.006) for q in ((.075, .358), (1.642, 1.925))]
    for x0, x1 in ((.4395, .452), (1.548, 1.5605)): T(b, x0, x1, .0, 2.2395, -TW + .006, .004, TIMBER, s("jl", x0), "v", r=.003, checks=0)
    T(b, .4525, 1.5475, 2.2275, 2.2405, -TW + .007, .003, TIMBER, s("jh"), r=.003, checks=0)
    for x0, x1 in ((.350, .444), (1.556, 1.650)): T(b, x0, x1, 1.20, 2.2385, -.012, .026, P_CREAM, s("ar", x0), "v", r=.006, wear=.005, checks=0)
    T(b, .330, 1.670, 2.2390, 2.350, -.012, .034, P_CREAM, s("ah"), "u", r=.007, wear=.005, checks=0)
    hew(b, (1.36, .46, .30), (1.0, -.06, -.166), I3, LIME, s("thr"), r=.022, amp=.004, chips=.014, moss=.08, wet=.3)
    for x, sg in ((.452, 1), (1.548, -1)):                   # iron channels for the flood boards, bolted to the outside of the jambs
        a, c = sorted((x - sg * .052, x + sg * .006)); T(b, a, c, -.022, 1.05, .0035, .0115, IRON, s("c0", x), "v", r=.002, checks=0); a, c = sorted((x - sg * .052, x - sg * .044)); T(b, a, c, -.022, 1.05, .0110, .078, IRON, s("c1", x), "v", r=.002, checks=0); a, c = sorted((x - sg * .052, x + sg * .012)); T(b, a, c, -.022, 1.05, .0775, .0855, IRON, s("c2", x), "v", r=.002, checks=0); [bolt(b, W(x - sg * .022, z, .0852), (0, -1, 0), .010, s("cb", x, z)) for z in (.12, .52, .93)]
    a_ = .50; fr = (W(0, 2.62, 0), np.stack([(1., 0, 0), (0, math.cos(a_), math.sin(a_)), (0, -math.sin(a_), math.cos(a_))], 1)); boards(b, fr, .20, 1.80, -.42, .0, .0, .022, "u", s("hb"), .12, .15, mat=TARRED); drape(b, fr, .19, 1.81, -.435, .02, .030, LEAD, 8, nu=12, nv=5, amp=.003); [prism(b, ccw([(0, 0), (.34, -.185), (0, -.34)]), (W(x + .025, 2.605, 0), np.stack([(0, -1., 0), (0, 0, 1.), (-1., 0, 0)], 1)), .05, BLEACH, s("bk", x), 0., grime=.5) for x in (.30, 1.70)]
    ctx.hbox(0, .44, 0, TW, 0, 3.); ctx.hbox(1.56, 2, 0, TW, 0, 3.); ctx.hbox(.44, 1.56, 0, TW, 2.24, 3.); ctx.hbox(.32, 1.68, -.29, .17, -.315, -.015); sea(ctx, .7); return done(ctx, module=(2., 0, 3.), pivot=WPIV, connections=WC + [("door", (1., 0, 0), (0, 1, 0)), ("flood_boards", (1., 0, -.015), (0, -1, 0))], view=dict(az=-60, ground_z=-.02), close=dict(at=(.5, 0, .8), az=-56, pitch=10, dist=1.7), notes="Doorway of 1.12 x 2.24 m for a quay that floods at spring tides: tarred boards up to 1.2 m, silver shingles above, a stone threshold 1.5 cm below the floor and iron channels on both jambs that take DoorwayWall_FloodBoards. Lead-covered hood. Takes the frame and leaf of ORRA-0041 or DoorwayWall_HillLeaf behind the channels.")
def flood_boards(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); hs = (.245, .235, .240, .150); z = .0
    for k, h in enumerate(hs):
        T(b, -.590, .590, z + .001, z + h - .001, .018, .066, BLEACH if k else TARRED, s("b", k), "u", r=.007, wear=.006, checks=2, wet=.35 - .1 * k, moss=.1 * (k == 0), grime=.7)
        for x in (-.34, .34): tube(b, [W(x - .055, z + h * .55, .062), W(x - .052, z + h * .55, .092), W(x, z + h * .55 - .012, .098), W(x + .052, z + h * .55, .092), W(x + .055, z + h * .55, .062)], .0065, IRON, 7, s("h", k, x))
        z += h
    for x in (-.572, .572): B_(b, W(x, .52, .0705 + .002), W(x, .74, .0705 + .002), .034, .012, s("w", x), up=(0, 1, 0), checks=0)
    ctx.hbox(-.59, .59, -.068, -.016, 0, z); return done(ctx, module=None, pivot="middle of the doorway, floor level, outer wall face", connections=[("channel", (0, -.045, 0), (0, 0, -1))], view=dict(az=-60, ground_z=0.), close=dict(at=(.3, 0, .55), az=-60, pitch=14, dist=1.3), notes="Four flood boards, 0.87 m high together, that slide into the iron channels of DoorwayWall_FloodBoard_2m. Lift them out one by one for normal days.")

# ---------------------------------------------------------------- 2229 gable with a louvred eye
def eye_gable(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); cx, cz, R = 2., .66, .36; top = lambda x: .75 * x; w = -.012
    eye = lambda z: cx - max(.0006, math.sqrt(max((R + .02) ** 2 - (z - cz) ** 2, 0)))
    for k, (z0, z1) in enumerate(zip(np.linspace(0, 1.42, 8)[:-1], np.linspace(0, 1.42, 8)[1:])):                                            # boarding under the shingles, cut round the eye
        x0 = z1 / .75 + .012; zr = np.linspace(z0 + .001, z1 - .001, 9); xr = [eye(z) for z in zr]; x1 = min(xr); xr, zr = (xr, zr) if x1 < cx - .001 else (xr[::8], zr[::8])
        x1 - x0 > .05 and prism(b, ccw([(z0 / .75 + .012, z0 + .001), *zip(xr, zr), (x0, z1 - .001)]), mv(FR, w=-.0125), .022, TIMBER, s("ub", k), grime=.8); eye(z1) - x0 > .05 and lining(b, FR, x0, eye(z1) + .01, z1 - .008, z1 + .008)
    n = 11; e = 1.50 / n
    for j in range(n):                                       # fish-scale shingles course by course
        z0 = -.055 + j * e; zm = z0 + e * .5; dz = abs(zm - cz); x1 = cx if dz > R + .045 else cx - math.sqrt((R + .045) ** 2 - dz ** 2); x0 = max(.0, (z0 + .055 + e * .9) / .75 - .02)
        if x1 - x0 > .08: clad(b, FR, x0, x1 - .0, z0, z0 + e, s("sc", j), ex=e, w=w + .001, lo=.105, hi=.135, scal=True, rag=0., th=.013)
    a = math.atan2(3, 4); fs = (np.zeros(3), FR[1] @ np.stack([(CS, SN, 0), (-SN, CS, 0), (0, 0, 1.)], 1)); T(b, -.05, 2.5 - .003, -.150, -.006, .010, .034, BLEACH, s("fz"), "u", fs, r=.006, wear=.006, checks=2, fix=(.1, 1.2, 2.4))
    prism(b, [(.02, -.004), (1.9992, -.004), (1.9992, .118), (.165, .118)], mv(FR, w=-.036), TW - .042, TIMBER, s("sill"), grime=.7); T(b, .200, 2.495, -.128, -.006, -TW + .008, -.036, TIMBER, s("raf"), "u", fs, r=.007, checks=2)
    for x0, x1 in ((.96, 1.06), (cx - R - .10, cx - R - .005)): T(b, x0, x1, .116, .75 * x0 - .10, -TW + .014, -.036, TIMBER, s("st", x0), "v", r=.006)
    A = np.linspace(math.pi / 2, 3 * math.pi / 2, 17); sweep(b, [W(cx - .001 + (R + .012) * math.cos(q), cz + (R + .012) * math.sin(q), -.022) for q in A], .110, .062, (0, 1, 0), P_CREAM, s("rg"), .5, bevel=.10); T(b, cx - .020, cx - .0008, cz - R + .02, cz + R - .02, -.050, .004, P_CREAM, s("ml"), "v", r=.003, checks=0)
    for k in range(9): z = cz - R + .055 + k * .076; h = math.sqrt(max((R - .012) ** 2 - (abs(z - cz) + .022) ** 2, 0)); h > .05 and ts(b, (cx - h, .038, z), (cx - .012, .038, z), .070, .010, BLEACH, s("lv", k), up=(0, .64, .77), checks=0, r=.002)
    ctx.hulls.append([(x, y, z) for y in (-.03, TW) for x, z in ((.02, 0), (2, 0), (2, 1.5))]); sea(ctx, .9, -1.); return done(ctx, module=(2., 0, 1.5), pivot="outer wall face, lower left corner, on the wall head", connections=[("eave", (0, 0, 0), (-1, 0, 0)), ("ridge", (2, 0, 1.5), (1, 0, 0)), edge("foot", (1, 0, 0))], view=dict(az=-60, ground_z=-1.), close=dict(at=(1.65, 0, .70), az=-62, pitch=4, dist=1.5), notes="Left half of a gable in silvered fish-scale shingles, with one half of a round louvred eye of 0.72 m at the ridge. Two halves, the second mirrored (scale X = -1), make the whole eye. Size, slope and foot of GablePanel_2m; the lowest course hangs 5 cm over the wall below.")

# ---------------------------------------------------------------- 2230 rounded wind corner
FN = 4
def _facets(R=2.):
    A = np.linspace(math.pi / 2, 0, FN + 1); Q = [np.array([2 - R * math.sin(a), 2 - R * math.cos(a)]) for a in A]; out = []
    for p, q in zip(Q[:-1], Q[1:]): d = q - p; L = np.linalg.norm(d); u = np.array([*(d / L), 0.]); out.append(((np.array([*p, 0.]), np.stack([u, (0, 0, 1.), np.cross(u, (0, 0, 1.))], 1)), L))
    return out, Q
def wind_corner(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); fc, Q = _facets(); H = WH; zb = .46
    for i, (f, L) in enumerate(fc):
        zs = [0, .165, .310, zb - .055]
        for j, (a, c) in enumerate(zip(zs[:-1], zs[1:])): rough_course(b, f, .003, L - .003, a, c, -.26, -.004, s("st", i, j), .24, .42, amp=.012, moss=.12, wet=.2 - .06 * j)
        bx(b, f, .01, L - .01, zb - .056, zb, -.27, .030, LIME, s("cv", i), hewn=True, r=.018, amp=.004, chips=.012, moss=.08); bx(b, f, .03, L - .03, .01, zb - .05, -.25, -.06, GRIT, 3, r=0, grime=1.)
        T(b, .001, L - .001, zb, zb + .105, -TW + .004, -.0375, TIMBER, s("si", i), "u", f, r=.006); T(b, .001, L - .001, H - .15, H, -TW + .001, -.0375, TIMBER, s("pl", i), "u", f, r=.006); T(b, L / 2 - .045, L / 2 + .045, zb + .103, H - .148, -TW + .006, -.040, TIMBER, s("md", i), "v", f, r=.006)
        for v in (1.55, 2.25): T(b, .06, L - .06, v - .045, v + .045, -TW + .010, -.041, TIMBER, s("gt", i, v), "u", f, r=.006, checks=0)
        under_boards(b, f, .001, L - .001, zb, H, s("ub", i)); clad(b, f, -.004, L + .004, zb + .004, H, s("sh", i), ex=.169, w=-.012, tar=zb + .55, miss=.006, lo=.09, hi=.16)
    for i, q in list(enumerate(Q))[1:-1]:                    # posts behind the angles
        d = unit(np.array([2 - q[0], 2 - q[1], 0])); c = np.array([*q, 0]) + d * .095; tim(b, (H - zb - .004, .115, .115), (c[0], c[1], (H + zb) / 2), np.stack([(0, 0, 1.), np.cross(d, (0, 0, 1.)), d], 1), TIMBER, s("po", i), r=.008, checks=1)
    _post(b, -.026, .165, 2. - .095, 2.095, zb, H, s("e0")); _post(b, 2. - .095, 2.095, -.026, .165, zb, H, s("e1")); [bx(b, FL, x0, x1, y0, y1, .0, zb - .002, LIME, s("eq", x0), hewn=True, r=.022, amp=.006, chips=.016, moss=.1, wet=.12) for x0, x1, y0, y1 in ((-.030, .27, 1.86, 2.125), (1.86, 2.125, -.030, .27))]      # end posts: they take in the walls that follow
    for f, L in fc: ctx.hull(f, 0, L, 0, zb, -.27, .03); ctx.hull(f, 0, L, zb, 3., -TW, 0)
    sea(ctx, .8); return done(ctx, module=(2., 2., 3.), pivot="grid point of the outer corner that is cut off, floor level", connections=[("side_x", (2., 0, 0), (1, 0, 0)), ("side_y", (0, 2., 0), (0, 1, 0)), edge("foot", (.6, .6, 0)), edge("head", (.6, .6, 3.))], view=dict(az=-100), close=dict(at=(.45, .75, .75), az=-105, pitch=8, dist=2.6), notes="Corner without an edge for the wind to pull at: four facets on a quarter circle of 2.00 m radius over one grid square, stone foot 0.46 m high, tarred shingles above it, then silvered ones. Meets the same walls as AngledCorner_Wall; it gives more floor than the straight cut, so use its own floor, AngledCorner_WindFloor.")
def wind_floor(seed):
    ctx = Ctx(seed); b = ctx.b; s = lambda *k: key_seed(seed, *k); fc, Q = _facets(1.994); P_ = np.array([(1.994, 1.994)] + [(min(q[0], 1.994), min(q[1], 1.994)) for q in Q]); strip_boards(b, FL, ccw(P_), s("b"), .13, .19, -.034, .0, grime=.45, moss=.05); fi, Qi = _facets(1.96); q = [(1.96, 1.96)] + [(min(p[0], 1.96), min(p[1], 1.96)) for p in Qi]; prism(b, ccw(q), (np.array([0, 0, -.036]), FL[1]), .010, GRIT, 4, grime=1.)
    fj, Qj = _facets(1.90); [B_(b, (*p, -.112), (*q, -.112), .064, .155, s("r", i), r=.007) for i, (p, q) in enumerate(zip(Qj[:-1], Qj[1:]))]; T(b, 1.894, 1.958, .11, 1.958, -.190, -.0345, TIMBER, s("r0"), "v", FL, r=.007); T(b, .11, 1.898, 1.894, 1.958, -.190, -.0345, TIMBER, s("r1"), "u", FL, r=.007)
    for x in (.60, 1.05, 1.50): y0 = 2 - math.sqrt(1.90 ** 2 - (2 - x) ** 2) + .03; T(b, x - .045, x + .045, y0, 1.898, -.170, -.047, TIMBER, s("j", x), "v", FL, r=.006)
    q = np.array(ccw(P_)); ctx.hulls.append([(x, y, z) for x, y in q for z in (-.19, 0)]); return done(ctx, module=(2., 2., 3.), pivot="grid point of the cut-off corner, walking surface", connections=[edge("edge_x1", (2, 1, 0)), edge("edge_y1", (1, 2, 0))], view=dict(az=-100, ground_z=-.5), close=dict(at=(1.0, .8, 0), az=-100, pitch=24, dist=1.6), notes="Floor of the square behind AngledCorner_WindFacets, rounded like the wall. Also serves as the ceiling and as the floor above.")
