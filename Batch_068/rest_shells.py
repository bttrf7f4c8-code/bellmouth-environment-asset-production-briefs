"""Snail shells, anemones and clams of Batch_068 (ORRA-1931, 1937, 1938, 2431, 2437, 2438, 2931, 2937, 2938)."""
from shore_ages import *
from orra_core import finish, fbm, ramp, register_material, WATER
import rest_ground as rg

GRIT_ = "M_BM_JointGrit"
def tex_mussel(out, n=1024):
    """Left half: dark outside skin with growth steps, worn to the pale shell at the hinge. Right half: mother of pearl."""
    y, x = (np.mgrid[0:n, 0:n] + .5) / n; L, F = fbm(n, 5, 4, 4, 961), fbm(n, 46, 46, 3, 962); v = 1 - y; o = x < .5; g = np.maximum(v + .012 * L, 0) ** 1.3 * 21; gl = .5 + .5 * np.cos(2 * np.pi * g); a = ramp(np.clip(.42 + .30 * gl + .30 * L + .12 * F, 0, 1), [(0, (.060, .058, .042)), (.5, (.135, .125, .075)), (1, (.255, .225, .130))]); a = over(a, (.52, .49, .43), sstep(.20, .10, v + .07 * F + .05 * L) * .9); a = over(a, (.105, .130, .070), sstep(.2, .5, L) * .4)
    i = ramp(np.clip(.52 + .40 * L + .06 * F, 0, 1), [(0, (.560, .590, .610)), (.5, (.735, .745, .735)), (1, (.830, .780, .755))]); i = over(i, (.170, .150, .110), sstep(.945, .975, v)); u = (x * 2) % 1; s = np.minimum(np.hypot((u - .16) * .9, v - .50), np.hypot((u - .84) * .9, v - .55)); i = over(i, (.62, .56, .50), sstep(.09, .06, s) * .6); c = np.where(o[..., None], a, i); finish(out, "MusselShell", .10, c, np.where(o, .30 * gl + .14 * F, .04 * F), np.where(o, .46 + .1 * F, .17 + .04 * F), ao_px=(2, 5))
MUSSEL = register_material("M_BM_MusselShell", .10, tex_mussel)

def shoot(b):
    """First point of buffer b that a ray from o along d meets, with the surface direction turned to the ray."""
    V, F, _, _, _ = b.arrays(); F = np.vstack([F[:, :3], F[F[:, 3] >= 0][:, [0, 2, 3]]]) if F.shape[1] == 4 else F; T = V[F]; E1, E2 = T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]
    def f(o, d):
        o, d = A(o, float), unit(A(d, float)); h = np.cross(d, E2); a = (E1 * h).sum(1); a = np.where(np.abs(a) < 1e-15, 1e-15, a); s = o - T[:, 0]; u = (s * h).sum(1) / a; q = np.cross(s, E1); v = (q @ d) / a; t = (E2 * q).sum(1) / a; k = np.where((u >= 0) & (v >= 0) & (u + v <= 1) & (t > 1e-6))[0]
        if not len(k): return None
        j = k[np.argmin(t[k])]; n = unit(np.cross(E1[j], E2[j])); return o + d * t[j], n if n @ d < 0 else -n
    return f
def frame_on(n, spin=0.): n = unit(A(n, float)); x = unit(np.cross(Y if abs(n[1]) < .9 else X, n)); return np.stack([x, np.cross(n, x), n], 1) @ rot("z", spin)
def soft_spot(f, p, n, r, o):
    """Average surface direction round a hit point, so that animals do not follow every bump."""
    N = [n]; x, y, _ = frame_on(n).T
    for a in np.arange(6) * math.pi / 3:
        q = f(p + n * r * 2 + (x * math.cos(a) + y * math.sin(a)) * r, -n)
        if q is not None: N.append(q[1])
    return unit(np.sum(N, 0))
def walls(F, nv):
    """Border edges (p, q) of a face list; every wall quad joins the outer skin to the inner one (index + nv)."""
    E = {}
    for f in F: [E.__setitem__((int(f[i]), int(f[(i + 1) % 4])), 1) for i in range(4)]
    return [(p, q) for p, q in E if (q, p) not in E]

# =====================================================================================
# SNAILS
# =====================================================================================
def broken(b, c, R, M, seed, gone, turns=4.2, per=44, k=26, high=.62, wall=.075):
    """Coiled shell with real wall thickness and missing parts. gone(turn from the mouth, angle round the tube) -> True where the wall is broken away."""
    n = int(turns * per); th = np.linspace(0, turns * 2 * np.pi, n + 1); g = math.log(1.95) / (2 * np.pi); e = np.exp(g * (th - th[-1])); a = np.arange(k) * 2 * np.pi / k; P = [[], []]; U = []
    for i in range(n + 1):
        er = A([math.cos(th[i]), math.sin(th[i]), 0]); o = er * .62 * R * e[i] + A([0, 0, -high * 1.75 * R * e[i]])
        for s_ in (0, 1): r = .50 * R * e[i] - (wall * R * (.35 + .65 * e[i]) * min(1., e[i] * 3) if s_ else 0.); P[s_].append(o + np.outer(np.cos(a) * r, er) + np.outer(np.sin(a) * r * 1.08, Z))
    V0, V1 = np.vstack(P[0]), np.vstack(P[1]); nv = len(V0); tm = (th[-1] - th) / (2 * np.pi); F, W = [], []
    for i in range(n):
        for j in range(k):
            j1 = (j + 1) % k
            if gone((tm[i] + tm[i + 1]) / 2, a[j] + math.pi / k): continue
            F.append((i * k + j, (i + 1) * k + j, (i + 1) * k + j1, i * k + j1)); u0, u1 = th[i] / (2 * np.pi), th[i + 1] / (2 * np.pi); W.append([(u0, j / k), (u1, j / k), (u1, (j + 1) / k), (u0, (j + 1) / k)])
    F = A(F); W = A(W, float); E = walls(F, nv); nb = {}; [(nb.setdefault(p, []).append(q), nb.setdefault(q, []).append(p)) for p, q in E]
    for _ in range(2):
        for S_ in (V0, V1): Q = S_.copy(); [S_.__setitem__(p, Q[p] * .5 + Q[qs].mean(0) * .5) for p, qs in nb.items() if len(qs) == 2]      # softens the steps of the broken edge
    lo = min(V0[np.unique(F), 2].min(), 0); hi = V0[np.unique(F), 2].max(); mid = A([0, 0, (lo + hi) / 2]); T = lambda V: A(c, float) + (V - mid) @ np.asarray(M, float).T; C = np.zeros((nv, 4)); C[:, 3] = .3 + .4 * np.random.default_rng(seed).random(); C[:, 2] = .12; u = np.unique(F); r = np.full(nv, -1); r[u] = np.arange(len(u)); f = r[F]; m = len(u); b.add(T(V0[u]), f, W, C[u], SHELL)
    I = np.zeros((len(F), 4, 2)); I[..., 0] = .60 + .30 * ((F // k) / n); I[..., 1] = .20 + .55 * np.abs(((F % k) / k) * 2 - 1); Ci = C[u].copy(); b.add(T(V1[u]), f[:, ::-1], I[:, ::-1], Ci, CLAM)                 # pale smooth inside
    if E: q = A([(r[q_], r[p_], r[p_] + m, r[q_] + m) for p_, q_ in E]); uv = np.tile(A([(.62, .5), (.66, .5), (.66, .53), (.62, .53)]), (len(q), 1, 1)); b.add(np.vstack([T(V0[u]), T(V1[u])]), q, uv, np.vstack([C[u], C[u]]), CLAM)
    return b
def limpet(b, p, n, r, seed, h=.62):
    """Low ribbed cone that holds on to the rock."""
    m, k = 9, 44; g = np.random.default_rng(seed); a = np.arange(k + 1) * 2 * np.pi / k; q = np.linspace(0, 1, m); ph = g.uniform(0, 6); off = r * .16; V, U = [], []
    for t in q: w = 1 + .055 * np.cos(11 * a + ph) * t + .03 * np.cos(2 * a + ph); V.append(np.stack([np.cos(a) * r * t * w * 1.10 + off * (1 - t), np.sin(a) * r * t * w, r * h * (1 - t ** 1.25) + r * .02 * np.cos(11 * a + ph) * t + 0 * a], 1)); U.append(np.stack([(a / (2 * np.pi) * .96 + .02) * .5, np.full(k + 1, .04 + .94 * t)], 1))
    e = r * .05; V.append(V[-1] * A([.97, .97, 1]) - A([0, 0, r * .16 + e])); U.append(U[-1] - A([0, .03])); V, U = np.vstack(V), np.vstack(U); i = np.arange((m + 1) * (k + 1)).reshape(m + 1, k + 1); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); C = np.zeros((len(V), 4)); C[:, 3] = g.uniform(.25, .75); C[:, 0] = .4; C[:, 2] = .2; b.add(A(p) + V @ frame_on(n, g.uniform(0, 6)).T, F, U[F], C, CLAM)
def snails_crack_mesh(seed, rock=True):
    """Garden snails that sleep through the wind: shells sealed to the stone, side by side in a sheltered cleft."""
    b = PBuf(); g = np.random.default_rng(seed); c = rg.crag(seed, [((0, .035, .075), (.150, .085, .105), .03), ((.060, .020, .160), (.095, .085, .040), .02), ((-.075, .030, .140), (.070, .070, .050), .02)], [], .0062, moss=.55, wet=.05, amp=1.9, cracks=[([(-.125, -.030, .088), (-.050, -.052, .100), (.035, -.058, .104), (.120, -.040, .118)], (.012, .021, .022, .013))]); f = shoot(c); P = []; k = 0
    while len(P) < 19 and k < 6000:
        k += 1; x = g.normal(*((-.045, .024), (.050, .020))[k % 5 > 2]); R = g.uniform(.0058, .0105) if len(P) > 2 else g.uniform(.0100, .0118); z = np.interp(x, [-.125, -.05, .035, .12], [.088, .100, .104, .118]) + g.normal(0, .009); q = f((x, -.3, z), (0, 1, .02))
        if q is None or any(np.linalg.norm(q[0] - p) < (R + s_) * 1.02 for p, s_ in P): continue
        p, n = q; n = soft_spot(f, p, n, R * .9, None); P.append((p, R)); n = unit(n + g.normal(0, .16, 3) + A([0, -.35, 0])); snail(b, p + n * R * .80, R, frame_on(n, g.uniform(0, 6.28)), key_seed(seed, k), 4.0 + .5 * g.random(), 30, 16, high=g.uniform(.46, .62))
    b.merge(c); return dict(buf=b, hulls=[box_hull(-.15, .155, -.045, .11, 0, .195)])
def snails_tide_mesh(seed):
    """Winkles and limpets on a wet tide stone, with a crust of barnacles low down."""
    b = PBuf(); g = np.random.default_rng(seed); c = rg.crag(seed, [((0, 0, .030), (.115, .085, .052), .03), ((.055, .020, .050), (.062, .058, .036), .02)], [], .0056, moss=.10, wet=.65, amp=1.9); f = shoot(c); P = []; k = 0
    while len(P) < 47 and k < 9000:
        k += 1; i = len(P); kind = "l" if i < 7 else "w" if i < 21 else "b"; r = g.uniform(.0085, .0150) if kind == "l" else g.uniform(.0048, .0088) if kind == "w" else g.uniform(.0022, .0046); a = g.uniform(0, 6.28); e = g.uniform(.15, 1.45) if kind != "b" else g.uniform(.05, .6); d = A([math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)]); q = f(A([.01, .005, .02]) + d * .4, -d)
        if q is None or q[0][2] < .008 or any(np.linalg.norm(q[0] - p) < (r * (1.05 if kind != "w" else 1.45) + s_) for p, s_ in P): continue
        p, n = q; n = soft_spot(f, p, n, r * .8, None); P.append((p, r * (1.05 if kind != "w" else 1.45)))
        if kind == "l": limpet(b, p + n * r * .06, n, r, key_seed(seed, k), g.uniform(.50, .74))
        elif kind == "w": m = unit(n + g.normal(0, .35, 3)); snail(b, p + m * r * .78, r, frame_on(m, g.uniform(0, 6.28)), key_seed(seed, k), 3.6, 26, 14, high=g.uniform(.72, .95))
        else: barnacle(b, p, n, r, key_seed(seed, k))
    b.merge(c); return dict(buf=b, hulls=[box_hull(-.12, .125, -.09, .09, 0, .085)])
def snails_broken_mesh(seed):
    """Shells that birds have cracked on a stone: one shows its twisted spindle, one lacks a side, pieces lie around; two are still whole."""
    b = PBuf(); g = np.random.default_rng(seed); N1 = lambda t, a, s: .10 * math.sin(a * 3 + s) + .07 * math.sin(a * 7 + 2 * s) + .08 * math.sin(t * 19 + s)
    T = [(0, 0, .0215, 24, 80, 10, .95, lambda t, a: t < 1.75 + N1(t, a, 1) and math.cos(a - .10) > -.62 + .8 * N1(t, a, 4)), (.058, .020, .0185, 205, 62, -70, .62, lambda t, a: .16 < t < .74 + N1(t, a, 2) and math.cos(a - .5) > -.10 + 1.5 * N1(t, a, 3)), (-.040, .036, .0160, 118, 96, 40, .70, lambda t, a: t < .95 + 1.4 * N1(t, a, 5))]
    for i, (x, y, R, yaw, tilt, roll, hi, fn) in enumerate(T): q = PBuf(); broken(q, (0, 0, 0), R, rot("z", math.radians(yaw)) @ rot("x", math.radians(tilt)) @ rot("z", math.radians(roll)), key_seed(seed, i), fn, high=hi); V, F, *_ = q.arrays(); lo = V[np.unique(F[F >= 0]), 2].min(); b.merge(q.xform(t=(x, y, -lo - .0008)))
    for i, (x, y, R, yaw, tilt, t0, t1, a0, w) in enumerate(((.026, -.034, .0215, 40, 100, .30, .62, .2, .85), (-.030, -.026, .0200, 160, 78, .10, .33, .6, .70), (.086, -.016, .0185, 280, 96, .22, .44, -.2, .62), (.022, .046, .0160, 20, 84, .10, .32, .3, .75), (-.070, .004, .0215, 230, 92, .45, .62, 0, .55), (.060, -.040, .0170, 330, 88, .05, .19, .1, .50))):
        q = PBuf(); broken(q, (0, 0, 0), R, rot("z", math.radians(yaw)) @ rot("y", math.radians(tilt)), key_seed(seed, "s", i), lambda t, a: not (t0 < t + .3 * N1(t, a, i) < t1 and abs(math.remainder(a - a0, 2 * math.pi)) < w * (1 + 1.2 * N1(t, a, i + 7))), turns=2.); V, F, *_ = q.arrays(); V = V[np.unique(F[F >= 0])]; o = V.mean(0); n = np.linalg.svd(V - o)[2][2]; n = n if n[2] > 0 else -n; ax = np.cross(n, Z); s_ = np.linalg.norm(ax); K = ax / max(s_, 1e-9); an = math.atan2(s_, n[2]); J = A([[0, -K[2], K[1]], [K[2], 0, -K[0]], [-K[1], K[0], 0]]); M = np.eye(3) + math.sin(an) * J + (1 - math.cos(an)) * J @ J; q.xform(t=-o); q.xform(M); V, F, *_ = q.arrays(); lo = V[np.unique(F[F >= 0]), 2].min(); b.merge(q.xform(t=(x, y, -lo - .0004)))              # shards lie flat
    lay_snail(b, .098, .040, .0105, 60, 72, 20, .8, key_seed(seed, "w", 0), k=16, per=30); lay_snail(b, -.074, -.036, .0085, 300, 80, 0, .6, key_seed(seed, "w", 1), k=16, per=30); return dict(buf=b)

# =====================================================================================
# ANEMONES
# =====================================================================================
def anemone_on(b, p, n, r, h, seed, op=1, bend=(0, 0, 0), wide=(1., 1.), pinch=0., **q):
    """Anemone on a wall or a stone. bend = shift of the crown (sag or current); wide and pinch draw it out to an oval that starts to part in two."""
    t = PBuf(); anemone(t, (0, 0, 0), r, h, seed, op, None, **q)
    if pinch or wide != (1., 1.): t.deform(lambda V: np.stack([V[:, 0] * wide[0], V[:, 1] * wide[1] * (1 - pinch * np.exp(-(V[:, 0] / (.42 * r)) ** 2)), V[:, 2] - .30 * h * (pinch > 0) * np.exp(-(V[:, 0] / (.42 * r)) ** 2) * np.clip(V[:, 2] / h, 0, 1) ** 2], 1))
    M = frame_on(n, (seed % 97) / 97 * 6.28 if not pinch else 0.); t.xform(M, A(p, float) - A(n) * r * .12); w = A(bend, float)
    if np.any(w): t.deform(lambda V: V + w * np.clip((V - A(p)) @ A(n) / h, 0, 1.6)[:, None] ** 1.6 * h)
    b.merge(t)
def anemones_nook_mesh(seed):
    """Open anemones in the shade of an overhang, out of the surge: some on the floor, most on the back wall."""
    b = PBuf(); g = np.random.default_rng(seed); c = rg.crag(seed, [((.040, .020, .016), (.120, .115, .038), .02), ((-.085, -.020, .012), (.085, .090, .046), .02), ((0, .110, .100), (.150, .055, .110), .04), ((-.060, .045, .200), (.105, .100, .044), .03), ((.075, .055, .186), (.085, .095, .036), .02), ((-.140, .055, .095), (.042, .070, .100), .03), ((.150, .110, .060), (.050, .060, .080), .03)], [], .0072, moss=.12, wet=.75, amp=1.8); f = shoot(c); P = []; k = 0
    while len(P) < 11 and k < 4000:
        k += 1; i = len(P); r = (.0245, .0215, .0190)[i] if i < 3 else g.uniform(.0085, .0170); q = f((g.uniform(-.075, .115), -.30, .105 + g.uniform(-.02, .02)), (g.uniform(-.10, .10), 1, g.uniform(-.24, .14)))
        if q is None or q[0][1] < .010 or q[0][2] > .150 or q[0][2] < .035 or any(np.linalg.norm(q[0] - p) < (r + s_) * 1.62 for p, s_ in P): continue
        p, n = q; n = soft_spot(f, p, n, r, None); P.append((p, r)); op = 0 if i in (5, 9) else 1; anemone_on(b, p, unit(n + A([0, -.25, .15])), r, r * g.uniform(1.15, 1.55) * (1 if op else .75), key_seed(seed, i), op, (0, 0, -.16), seg=30 if r > .012 else 20, tw=7 if r > .012 else 5)
    b.merge(c); return dict(buf=b, hulls=[box_hull(-.17, .17, -.12, .14, 0, .045), box_hull(-.17, .17, .055, .165, .045, .24), box_hull(-.17, .17, -.075, .055, .16, .235), box_hull(-.18, -.105, -.01, .06, .045, .16)])
def anemones_ebb_mesh(seed):
    """The tide is out: the anemones have shut and hang like wet drops on the side of the stone; limpets and barnacles between them."""
    b = PBuf(); g = np.random.default_rng(seed); c = rg.crag(seed, [((0, .040, .070), (.140, .090, .110), .03), ((.075, .035, .055), (.085, .080, .080), .03)], [], .0068, moss=.10, wet=.80, amp=1.8); f = shoot(c); P = []; k = 0
    while len(P) < 36 and k < 9000:
        k += 1; i = len(P); kind = "a" if i < 9 else "l" if i < 14 else "b"; r = (.0230, .0205, .0180)[i] if i < 3 else g.uniform(.0085, .0160) if kind == "a" else g.uniform(.0080, .0125) if kind == "l" else g.uniform(.0020, .0042); s_ = r * (1.75 if kind == "a" else 1.1); q = f((g.uniform(-.115, .135), -.32, g.uniform(.030, .135)), (g.uniform(-.2, .2), 1, 0))
        if q is None or q[0][2] < .022 + r or q[1][2] > .75 or any(np.linalg.norm(q[0] - p) < s_ + t for p, t in P): continue
        p, n = q; n = soft_spot(f, p, n, r, None); P.append((p, s_))
        if kind == "l": limpet(b, p + n * r * .06, n, r, key_seed(seed, k), g.uniform(.5, .7)); continue
        if kind == "b": barnacle(b, p, n, r, key_seed(seed, k)); continue
        h = r * g.uniform(1.25, 1.6); op = 1 if i == 6 else 0; anemone_on(b, p, n, r, h, key_seed(seed, i), op, (0, 0, -.62), seg=28, **(dict(rings_=((14, .92, .50, .95), (12, .72, .50, 1.25)), tw=5) if op else {}))
        if i in (0, 1, 3): e = r * .17; lathe(b, [(0, -e * 1.35), (e * .62, -e * 1.05), (e * .95, -e * .35), (e * .90, e * .25), (e * .45, e * 1.0), (0, e * 1.9)], p + n * h * .92 + A([0, 0, -.62 * h - r * .98]), Z, 14, WATER, key_seed(seed, "d", i), closed=False)
    b.merge(c); return dict(buf=b, hulls=[box_hull(-.145, .165, -.055, .13, 0, .175)])
def anemones_flow_mesh(seed):
    """Anemones in a steady current: the crowns lean over and the feelers stream; the one in front is parting in two."""
    b = PBuf(); c = rg.crag(seed, [((0, 0, .022), (.150, .110, .046), .03), ((-.070, .030, .048), (.075, .062, .040), .02)], [], .0066, moss=.10, wet=.85, amp=1.6); f = shoot(c); k = 0
    for i, (x, y, r, h, op, pi_, bn) in enumerate(((.036, -.030, .0230, .036, 1, .52, (.30, 0, -.05)), (-.066, .034, .0270, .052, 1, 0, (.78, 0, -.24)), (.060, .056, .0150, .028, 1, 0, (.85, 0, -.26)), (-.020, .072, .0110, .020, 1, 0, (.80, 0, -.22)), (-.104, -.026, .0130, .017, 0, 0, (.25, 0, 0)), (.112, .014, .0095, .017, 1, 0, (.80, 0, -.24)), (-.036, -.052, .0085, .014, 1, 0, (.75, 0, -.2)))):
        q = f((x, y, .5), (0, 0, -1)); p, n = q; n = unit(soft_spot(f, p, n, r, None) + Z * .4); anemone_on(b, p, n, r, h, key_seed(seed, i), op, bn, (1.50, 1.02) if pi_ else (1., 1.), pi_, seg=40 if r > .02 else 26, tw=7 if r > .012 else 5, **(dict(rings_=((22, .92, 1.05, .30), (18, .74, .95, .75), (12, .56, .8, 1.1))) if r > .02 else {}))
    b.merge(c); return dict(buf=b, hulls=[box_hull(-.155, .155, -.115, .115, 0, .065), box_hull(-.14, .0, -.03, .09, .065, .085)])

# =====================================================================================
# CLAMS
# =====================================================================================
def half(b, M, o, W, seed, ribs=19, warp=None, mat=CLAM, n=17, m=67, hole=None, rib=.0042, thick=1., grime=.1):
    """Half of a shell in the frame of valve(): hinge at the origin, opening edge along +x, outside up. hole = (row, column, radius) of a bored hole. warp reshapes it to other kinds."""
    ph = np.linspace(-1.42, 1.42, m); q = np.linspace(0, 1, n) ** .8; R = W * .86 * (1 - .10 * (np.abs(ph) / 1.42) ** 2 + .05 * np.sin(ph + .4)) * (1 - .28 * sstep(1.05, 1.42, np.abs(ph))); V, UV = [[], []], [[], []]; e = W / .05
    for i, r in enumerate(q):
        wav = 1 + .012 * np.sin(r * 58 + 1.5 * np.sin(ph * 2)) * r; h = W * .56 * r ** .55 * (1 - r ** 2.1) ** .62 * (1 - .20 * np.abs(ph / 1.42) ** 2); rb = rib * e * r ** .8 * np.cos(ph * ribs * 1.1) * .5 * (ribs > 0)
        for sd in (0, 1): t = (.0011 + .0008 * (1 - r)) * e * thick * (-1 if sd else 1) * (1 if i < n - 1 else .35); k = 1. if sd == 0 else .985; V[sd].append(np.stack([np.cos(ph) * R * r * wav * k, np.sin(ph) * R * 1.12 * r * wav * k, h * k + (rb if sd == 0 else rb * .4) * (r > .1) + t], 1)); UV[sd].append(np.stack([((ph / 1.42 * .48 + .5) * .96 + .02) * .5 + .5 * sd, np.full(m, .02 + .96 * r)], 1))
    V = [np.vstack(v) for v in V]; V = [warp(v) for v in V] if warp else V; N0 = n * m; i = np.arange(N0).reshape(n, m); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
    if hole:
        a, j, r = hole; mid = a * m + j; f = f[~(f == mid).any(1)]; ring = [(a - 1) * m + j - 1, (a - 1) * m + j, (a - 1) * m + j + 1, a * m + j + 1, (a + 1) * m + j + 1, (a + 1) * m + j, (a + 1) * m + j - 1, a * m + j - 1]; e1, e2 = unit(V[0][mid + m] - V[0][mid - m]), V[0][mid + 1] - V[0][mid - 1]; e2 = unit(e2 - e1 * (e1 @ e2)); a0 = 1.25 * math.pi
        for s_ in (0, 1): [V[s_].__setitem__(v, V[s_][mid] + (e1 * math.cos(math.pi - (-(w * math.pi / 4) + math.pi / 4)) + e2 * math.sin(math.pi - (-(w * math.pi / 4) + math.pi / 4)) * -1) * r * (1. if s_ == 0 else .62)) for w, v in enumerate(ring)]
    P = np.vstack(V); T = np.vstack([np.vstack(UV[0]), np.vstack(UV[1])]); E = [(p, q_) for p, q_ in walls(f, N0) if not (p < m and q_ < m)]; F = np.vstack([f, f[:, ::-1] + N0, A([(q_, p, p + N0, q_ + N0) for p, q_ in E])]); uv = T[np.where(F < 0, 0, F)]; w = len(f) * 2; uv[w:, 2:] = uv[w:, 1::-1]; u = np.unique(F); r_ = np.full(len(P), -1); r_[u] = np.arange(len(u)); C = np.zeros((len(u), 4)); C[:, 3] = .35 + .3 * np.random.default_rng(seed).random(); C[:, 2] = grime; return b.add(A(o, float) + P[u] @ np.asarray(M, float).T, r_[F], uv, C, mat)
def two(q, W, gape, seed, W2=None, **k):
    """Both halves on one hinge. gape in degrees; W2 = size of the upper one."""
    s = W / .05; half(q, rot("x", math.pi), (0, 0, 0), W, seed, **k.get("lo", {})); half(q, rot("y", math.radians(-gape)), (-.0015 * s, 0, .0012 * s), W2 or W, seed + 1, **k.get("up", {})); lathe(q, [(0, -.26 * W), (.032 * W, -.24 * W), (.042 * W, 0), (.032 * W, .24 * W), (0, .26 * W)], (-.012 * W, 0, .010 * W), Y, 10, HORN, seed, closed=False); return q
def put(b, q, x, y, z=0., sink=.0): lo = min(v[:, 2].min() for v in q.V); b.merge(q.xform(t=(x, y, z - lo - sink)))
def clams_sand_mesh(seed):
    """Clams at home in quiet sand: one stands half buried with its edge up, an empty pair lies beside it, two breathing holes show where others sit."""
    b = PBuf(); W1, W2 = .040, .034; mound = lambda x, y, cx, cy, s, h: h * np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / s ** 2)); surf = lambda x, y: .006 + .0012 * np.sin(y * 150 + 2.2 * np.sin(x * 26)) + mound(x, y, -.034, .010, .042, .0075) - mound(x, y, .050, -.026, .034, .0022) + .0010 * np.sin(x * 70 + y * 40); rg.sandbed(b, seed, .135, .112, surf, .55, nr=40, na=110, dive=.010)
    q = two(PBuf(), W1, 5, seed); q.xform(rot("z", .5) @ rot("x", math.radians(12)) @ rot("y", math.radians(-82))); put(b, q, -.034, .010, .014, W1 * .62)
    q = two(PBuf(), W2, 34, seed + 5); q.xform(rot("z", 3.6) @ rot("x", .10) @ rot("y", .14)); put(b, q, .052, -.026, float(surf(A(.052), A(-.026))), .0045)
    for i, (x, y, r) in enumerate(((.022, .052, .0072), (.034, .058, .0058), (-.084, -.034, .0062), (-.075, -.042, .0052))): lathe(b, [(0, -.004), (r, -.004), (r * .74, .0022), (r * .50, .0036), (r * .34, .0028), (r * .28, .0009), (0, .0006)], (x, y, float(surf(A(x), A(y))) + .0004), Z, 22, GRIT_, key_seed(seed, "h", i), closed=False, rfn=lambda th, x_: x_ * (1 + .10 * np.sin(3 * th + i)))
    return dict(buf=b, hulls=[box_hull(-.125, .125, -.10, .10, 0, .012), box_hull(-.062, -.006, -.020, .042, .012, .036), box_hull(.018, .092, -.062, .012, .008, .036)])
MW = lambda s: (lambda V: np.stack([V[:, 0] * 1.04, V[:, 1] * 1.34 + .52 * s * V[:, 0], V[:, 2] * .74], 1))
def mussels_river_mesh(seed):
    """River mussels, 11 cm long: a pair lies open like a book, the dark skin outside, mother of pearl inside; one half and a shut young one beside it."""
    b = PBuf(); W = .050; k = lambda s: dict(ribs=0, warp=MW(s), mat=MUSSEL, thick=1.25); q = two(PBuf(), W, 128, seed, lo=k(-1), up=k(1)); q.xform(rot("z", -.55) @ rot("y", math.radians(-14))); put(b, q, -.006, -.004, 0, .0008)
    q = half(PBuf(), rot("z", 1.9) @ rot("x", .06), (0, 0, 0), W * .86, seed + 7, **k(1)); put(b, q, .088, .034, 0, .0006); q = two(PBuf(), W * .56, 2, seed + 9, lo=k(-1), up=k(1)); q.xform(rot("z", 2.5) @ rot("x", .16)); put(b, q, .030, -.082, 0, .0010); return dict(buf=b)
def clams_bored_mesh(seed):
    """Unequal pair: the deep lower half is larger than the flat upper one, which a boring snail has pierced. A broken half lies next to it."""
    b = PBuf(); W = .048; flat = lambda V: V * A([1, 1, .62]); deep = lambda V: V * A([1, 1, 1.22]); q = two(PBuf(), W * 1.10, 48, seed, W, lo=dict(warp=deep, ribs=11, rib=.0070, m=81, n=21), up=dict(warp=flat, ribs=11, rib=.0052, m=81, n=21, hole=(8, 47, .0021))); q.xform(rot("z", 2.55) @ rot("x", math.radians(-13)) @ rot("y", .10)); put(b, q, 0, 0, 0, .0012)
    q = PBuf(); half(q, np.eye(3), (0, 0, 0), W * .9, seed + 4, ribs=11, rib=.0060, m=81, n=21); V, F, U, C, M = q.arrays(); g = np.random.default_rng(seed); c = V[F].mean(1); cut = c[:, 1] > .014 + .22 * c[:, 0] + .0030 * np.sin(c[:, 0] * 420) + .0022 * np.sin(c[:, 0] * 910 + 1); nf = (len(V)) // 2; G = F[~cut]; f = G[(G < nf).all(1)]; skin = {}; E = walls(f, nf); done = {tuple(sorted(e)) for h_ in G[((G < nf).sum(1) == 2)] for e in [tuple(x for x in h_ if x < nf)]}
    E = [(p, q_) for p, q_ in E if tuple(sorted((p, q_))) not in done and np.linalg.norm(V[p] - V[q_]) > 1e-7]; u = np.unique(G); r_ = np.full(len(V), -1); r_[u] = np.arange(len(u)); q = PBuf(); q.add(V[u], r_[G], U[~cut], C[u], CLAM)
    if E: u = np.unique(A(E)); u = np.r_[u, u + nf]; r_ = np.full(len(V), -1); r_[u] = np.arange(len(u)); q.add(V[u], A([(r_[q_], r_[p], r_[p + nf], r_[q_ + nf]) for p, q_ in E]), np.tile(A([(.62, .5), (.66, .5), (.66, .52), (.62, .52)]), (len(E), 1, 1)), C[u], CLAM)
    q.xform(rot("z", .7) @ rot("x", math.pi + .08)); put(b, q, .088, .030, 0, .0006); return dict(buf=b)

ROWS = [(1931, "SnailShells_SealedInACleft", snails_crack_mesh, dict(zm=.09, lens=80, up=.12, az=-78, fill=1.0, close=dict(at=(0, -.05, .10), dist=.26, pitch=10, az=-82), pivot="under the middle of the stone", notes="19 garden snail shells side by side in a cleft of a mossy limestone block, mouths pressed to the rock."), {}),
        (2431, "WinklesAndLimpets_TideStone", snails_tide_mesh, dict(zm=.04, lens=80, up=.32, az=-64, fill=1.0, close=dict(at=(.02, -.02, .06), dist=.24, pitch=34, az=-70), pivot="under the middle of the stone", notes="14 winkles, 7 limpets and a crust of barnacles on a wet tide stone."), {}),
        (2931, "SnailShells_BrokenOpen", snails_broken_mesh, dict(zm=.015, lens=80, up=.40, az=-66, fill=.98, close=dict(at=(.010, .008, .014), dist=.20, pitch=32, az=-72), notes="Three broken shells with real wall thickness (one shows its twisted spindle), six shards and two whole shells."), {}),
        (1937, "Anemones_ShadedNook", anemones_nook_mesh, dict(zm=.11, lens=80, up=.06, az=-84, fill=1.0, close=dict(at=(.01, .03, .085), dist=.36, pitch=4, az=-86), pivot="under the middle of the rock", notes="Eleven anemones under an overhang, nine open and two shut."), {}),
        (2437, "Anemones_ShutAtLowTide", anemones_ebb_mesh, dict(zm=.08, lens=80, up=.12, az=-80, fill=1.0, close=dict(at=(0, -.05, .08), dist=.30, pitch=8, az=-84), pivot="under the middle of the stone", notes="Eight shut anemones and one half open one hang on the side of a wet stone; three carry a water drop."), {}),
        (2937, "Anemones_InTheCurrent", anemones_flow_mesh, dict(zm=.05, lens=80, up=.26, az=-70, fill=1.0, close=dict(at=(.03, -.02, .08), dist=.30, pitch=24, az=-74), pivot="under the middle of the stone; the current runs along +X", notes="Seven anemones that lean over in a current along +X; the one in front is parting in two."), {}),
        (1938, "Clams_HalfBuriedInSand", clams_sand_mesh, dict(zm=.015, lens=80, up=.34, az=-62, fill=1.0, close=dict(at=(-.03, .01, .025), dist=.24, pitch=24, az=-64), notes="One clam stands half buried, an empty pair lies beside it; four breathing holes in the sand."), {}),
        (2438, "RiverMussels_MotherOfPearl", mussels_river_mesh, dict(zm=.015, lens=80, up=.42, az=-72, fill=.98, close=dict(at=(0, 0, .015), dist=.26, pitch=36, az=-76), notes="River mussels: an open pair, a single half and a shut young one; dark skin outside, mother of pearl inside."), {}),
        (2938, "Clams_UnequalPairBored", clams_bored_mesh, dict(zm=.02, lens=80, up=.34, az=-66, fill=.98, close=dict(at=(0, 0, .03), dist=.24, pitch=26, az=-70), notes="Unequal pair: deep lower half, flat upper half with a bored hole 4 mm wide; a broken half beside it."), {})]
