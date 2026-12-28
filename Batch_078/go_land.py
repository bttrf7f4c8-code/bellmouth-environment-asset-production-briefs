"""Hillside behind the crags: ledge for the town main, path, back slope; landing of the long bridge; fallen blocks and scree.

Cross-section (y = distance from the foot line of the wall): crag top from y = 8, z = 15 to y = 20.8 | pipe ledge y 20.8-23.6, z = 16.20, pipe axis y = 22.35, z = 17.10 | rough step |
path y 24.0-27.2, z = 17.56 | hillside up to y = 32, z = 22.4.
The long pipe bridge of Batch_073 spans 48 m: its tower stands with its gorge edge at y = 19 of both banks, deck at z = 17.56; its pipe leaves the tower exactly in the axis of the ledge after one MainPipe_Elbow90."""
from go_base import *
from go_wall import pn3, wall, front
ZL, ZP, YA, YB = 16.20, 17.56, 22.35, 32.                 # ledge, path, pipe axis, back edge
Y_ = [7.6, 8.0, 11., 16., 20.2, 20.8, 23.55, 23.72, 23.98, 27.2, 27.9, 30., 32.]; Z_ = [14.86, 15., 15.60, 16.02, 16.17, ZL, ZL, 16.55, ZP, ZP, 18.05, 20.5, 22.4]
MS = (GRASS, DRYGRASS, GRAVEL, WG, EARTH)
def flatness(y): return 1 - (ss(20.0, 20.7, y) * ss(27.7, 27.25, y))
def slope_z(x, y, L, v, w=None):
    x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); w = wi(x, L, 2.4) if w is None else w; m = flatness(y); b = np.interp(y, Y_, Z_) + .10 * G.pn2(0 * y, y, .5, 7902, 2) * m * ss(8., 9.5, y)
    a = ss(8.2, 10.5, y) * ss(20.4, 18.4, y); h = ss(28., 29.6, y); c = G.pn2(x, y, .24, v + 1, 2); out = .85 * ss(.06, .30, c) * (.6 + .8 * np.clip(G.pn2(x, y, .8, v + 2, 2) + .4, 0, 1)); return b + w * m * (a * (.42 * G.pn2(x, y, .28, v + 3, 2) + .8 * out) + h * (1.1 * G.pn2(x, y, .22, v + 4, 2) + 1.0 * out + ss(.02, .22, G.pn2(x, y, .30, v + 7, 2)) * (.35 + blocks(x, y, 1.7, 1.15, v + 8, .30, .24, .10)) + .10 * G.pn2(x, y, 1.1, v + 5, 2)) + .05 * G.pn2(x, y, 1.6, v + 6, 2))
def smats(v):
    def f(c, n):
        y = c[:, 1]; g = pn3(c, .5, v + 11, 2); m = np.where(g > .16, 1, 0); o = pn3(c, .9, v + 12, 2); m = np.where((n[:, 2] < np.where(y > 27.4, .60 + .10 * o, .80)) | (o > .34), 3, m); m = np.where((y > 20.9 + .12 * g) & (y < 23.5) & (n[:, 2] > .8), 2, m); m = np.where((y > 24.05 + .5 * np.clip(g, 0, 1)) & (y < 27.1 - .6 * np.clip(-g, 0, 1)) & (n[:, 2] > .8), 4, m); return np.where((y > 22.9) & (y < 24.02) & (c[:, 2] > ZL + .10) & (c[:, 2] < ZP - .02), np.where((n[:, 2] > .86) & (g > .1), 0, 3), m)
    return f
def scol(v):
    def f(V, N, cav, C): n = pn3(V, .8, v + 13, 3); C[:, 0] = np.clip(.10 + .3 * n, 0, .35); C[:, 1] = np.clip(.30 + .8 * n + .3 * (N[:, 2] < .7), 0, 1) * (1 - .8 * (np.abs(V[:, 1] - 25.6) < 1.3)); C[:, 3] = .45 + .3 * pn3(V, .3, v + 14, 1); return C
    return f
def slope(seed, v, note, L=16., bend=None, cut=None, side=1):
    """cut = True: the end is cut along the bisector of the inner bend (22.5 degrees through y = 9)."""
    b = PBuf(); vox = .10; vx = L / round(L / (.10 if bend is None else .062)); T = math.tan(math.pi / 8); e0 = (lambda y: (np.asarray(y, float) - 9.) * T) if cut else (lambda y: 0. * np.asarray(y, float)); W = lambda x, y: ss(0, 2.4, x - e0(y)) * ss(0, 2.4, L - np.asarray(x, float)); z = lambda x, y: slope_z(x, y, L, v, W(x, y)); 
    def step(x, z_):
        """Broken rock face between the ledge and the path: y of its front, always outside the plain step of the joints."""
        w = ss(.15, 1.4, x - e0(24.)) * ss(.15, 1.4, L - x); c = np.interp(z_, [16.0, ZL, ZP, 17.7], [23.50, 23.56, 23.95, 24.0]); r = blocks(x, z_, 1.35, .74, v + 61, .13, .22, .07) + blocks(x + .4 * z_, z_, .52, .34, v + 62, .035, .12, .03); return c + .05 * (1 - w) + w * np.clip(r - .13, -.40, .02)
    def fld(X, Y, Z):
        t = z(X[:, :, 0], Y[:, :, 0])[:, :, None]; e = e0(Y) - 5 * vx if cut else -5 * vx; rock = np.maximum(np.maximum((step(X[:, 0, :], Z[:, 0, :])[:, None, :] - Y) * .75, Y - 24.35), np.maximum(Z - ZP + .012, 15.9 - Z)); return np.maximum(np.maximum(np.minimum((Z - t) * .8, rock), np.maximum(12.2 - Z, 7.8 - Y)), np.maximum(np.maximum(Y - YB, X - L - 5 * vx + .001), (e - X) * .9 + .001))
    bv = bend or (lambda V: V); mir = lambda V: V if side > 0 else V * (-1, 1, 1); q = PBuf(); rockmass(q, fld, ((-15 if cut else -7) * vx, 7.8 - 2.3 * vox, 12.2 - 2.3 * vox), (L + 7 * vx, YB + 2.3 * vox, 25.4), vox, [(1, YB), (2, 12.2), (1, 7.8)], MS, smats(v), ends_alike(lambda V, N: (G.rough(V, None, .5, 7830) + .022 * pn3(V, 1.6, 7831, 2)) * np.maximum(.12 + .88 * flatness(V[:, 1]), .9 * (V[:, 1] > 23.) * (V[:, 1] < 24.) * (N[:, 2] < .8)), lambda V: np.minimum(V[:, 0] - e0(V[:, 1]), L - V[:, 0])), scol(v), seed=7900, vx=vx)
    g = np.random.default_rng(v + 20); zz = lambda x, y: float(np.ravel(z(A([x]), A([y])))[0])
    for i in range(26):
        y = g.uniform(9., 19.6) if i % 3 else g.uniform(28.6, 31.2); s = g.uniform(.25, 1.15) ** 1.3; x = g.uniform(float(e0(y)) + s + .5, L - s - .5)
        if x > e0(y) + s: G.rock(q, (x, y, zz(x, y)), (s, s * g.uniform(.6, .95), s * g.uniform(.5, .85)), key_seed(v, "sr", i), WG, planes=9, tilt=.35, moss=.45, bevel=.045, edge=.13, sink=.34)
    for i in range(34): s = g.uniform(.10, .30); y = g.choice([20.95, 23.35]) + g.uniform(-.12, .12); x = g.uniform(float(e0(y)) + .5, L - .5); G.rock(q, (x, y, ZL), (s, s * .8, s * .6), key_seed(v, "sl", i), WG, planes=8, tilt=.4, moss=.3, bevel=.05, edge=.14)
    P = []
    while len(P) < 420:
        y = g.choice([g.uniform(8.6, 20.4), g.uniform(20.3, 20.9), g.uniform(23.9, 24.2), g.uniform(27.1, 31.6), g.uniform(27.0, 27.6)]); x = g.uniform(float(e0(y)) + .35, L - .35)
        if x > e0(y) + .3: P.append((x, y, zz(x, y) - .02))
    tufts(q, P, v + 21, H=(.14, .42)); q.deform(lambda V: mir(bv(V))) if bend is not None or side < 0 else None
    if side < 0: q.N = [n * (-1, 1, 1) for n in q.N]; q.F = [f[:, ::-1] if f.shape[1] == 3 else np.where((f[:, 3:] < 0), np.c_[f[:, 2], f[:, 1], f[:, 0], f[:, 3]], f[:, ::-1]) for f in q.F]; q.U = [u[:, ::-1] if u.shape[1] == 3 else np.where((f[:, 3:, None] < 0), np.stack([u[:, 2], u[:, 1], u[:, 0], u[:, 3]], 1), u[:, ::-1]) for u, f in zip(q.U, [np.asarray(f) for f in q.F])]
    b.merge(q); H = []; xs = np.linspace(0, L, 5 if bend is None else 7)
    for ya, yb in ((8., 12.), (12., 16.), (16., 20.6), (20.8, 23.6), (24., 27.2), (27.5, 29.8), (29.8, 32.)):
        for xa, xc in zip(xs[:-1], xs[1:]):
            R = [(max(x, float(e0(y))), y) for x in (xa, xc) for y in (ya, yb)]
            if max(r[0] for r in R) - min(r[0] for r in R) < .4 or (cut and xc <= e0(ya) + .1): continue
            t = [ZL if ya == 20.8 else ZP if ya == 24. else float(np.mean(z(np.clip(np.linspace(-.5, .5, 5) + x, 0, L), np.full(5, y)))) for x, y in R]; H.append(mir(bv(A([(x, y, h) for (x, y), h in zip(R, t)] + [(x, y, 12.4) for x, y in R]))).tolist())
    e, d0, d = [mir(bv(A([[q_, 0, 0.]])))[0] for q_ in (L, L - .001, L + .001)]; d = unit(d - d0); C = [((*e[:2], 0), tuple(d), True)]; T2 = math.pi / 8
    C.append((tuple(mir(A([[0, 9., 0]]))[0]), tuple(mir(A([[-math.cos(T2), math.sin(T2), 0]]))[0]), True) if cut else ((0, 0, 0), (-1, 0, 0), True)); pt = lambda x, y, zq: tuple(np.round(mir(bv(A([[x, y, zq]])))[0], 3).tolist()); dn = tuple(np.round(d, 7).tolist())
    con = [("end", pt(L, 0, 0), dn), ("path end", pt(L, 25.6, ZP), dn), ("pipe end", pt(L, YA, ZL + .9), dn)]; s0 = tuple(mir(A([[-1., 0, 0]]))[0])
    con += [("path cut", pt(16.6 * T, 25.6, ZP), tuple(np.round(mir(A([[-math.cos(T2), math.sin(T2), 0]]))[0], 5).tolist()))] if cut else [("start", (0, 0, 0), s0), ("path start", pt(0, 25.6, ZP), s0), ("pipe start", pt(0, YA, ZL + .9), s0)]
    return dict(buf=b, clips=C, hulls=H, module=(L, 0, 0) if bend is None and not cut else None, sharp=60., pivot="the same as the wall in front of it: start of the foot line of the crag, z = 0 at bank grade of the river; the hillside lies at y = 8 to 32", connections=con, view=dict(ring=False, az=-128, pitch=24, fill=.95, target_z=17., ground_z=12.2), close=dict(at=tuple(mir(bv(A([[L * .55, 24.5, 17.4]])))[0]), dist=8., pitch=14, az=-150), notes=note)
def slope_a(seed): return slope(seed, 79000, "Hillside behind a straight crag, 16 m: rocky meadow, ledge for the town main, path 3.2 m wide, back slope. The path is level and can be walked from end to end.")
def slope_b(seed): return slope(seed, 79100, "Second straight hillside, 16 m, with other rocks and outcrops; the same joints as all hillside pieces.")
def slope_out(seed): return slope(seed, 79200, "Hillside behind the hollow crag on the outer bank of the 45 degree bend: ledge and path follow the curve (path radius 44.6 m).", LO, bend_out)
def slope_in_r(seed): return slope(seed, 79300, "Hillside behind the first straight crag after the spur on the inner bank. Its start is cut along the bisector of the bend, so it meets its counterpart; the path makes a bend of 45 degrees there.", cut=True)
def slope_in_l(seed): return slope(seed, 79400, "Hillside behind the last straight crag before the spur on the inner bank: counterpart of the other cut piece. Origin = END of that wall; the hillside runs towards -x.", cut=True, side=-1)

# ------------------------------------------------------------------------------- fallen blocks and scree
def _blk(b, p, d, v, yaw=0., tip=(0., 0.), joints=1, sink=.25, moss=.4):
    """Block as large as a cart, fallen from the crag: a joint-bounded body with worn arrises, broken faces and turf on top."""
    d = A(d, float); h = d / 2; q = PBuf(); g = np.random.default_rng(v); N_ = g.normal(size=(7, 3)); N_ /= np.linalg.norm(N_, axis=1)[:, None]; K = np.abs(N_ * h).sum(1) * g.uniform(.70, .90, 7)
    def fld(X, Y, Z):
        X, Y, Z = np.broadcast_arrays(X, Y, Z); f = np.maximum(np.maximum(np.abs(X) - h[0], np.abs(Y) - h[1]), np.abs(Z) - h[2])
        for n, k in zip(N_, K): f = np.maximum(f, X * n[0] + Y * n[1] + Z * n[2] - k)
        for j in range(joints): zq = h[2] * (-.35 + .75 * j) + .12 * X; f = np.maximum(f, .13 - np.hypot((Z - zq) * 1.6, np.minimum(np.minimum(h[0] - np.abs(X), h[1] - np.abs(Y)), .6)))
        return f
    vox = max(.05, float(d.max()) / 48); R = rot("z", yaw) @ rot("y", tip[0]) @ rot("x", tip[1]); up = R.T @ A([0, 0, 1.]); solid(q, fld, -h - 3 * vox, h + 3 * vox, vox, (WG, GRASS), lambda c, n: np.where((n @ up > .86) & (pn3(c, 1.1, v + 5, 2) > .02), 1, 0), None, lambda V, N: G.rough(V, None, 1., v + 6) + .02 * pn3(V, 3., v + 7, 2), lambda V, N, cav, C: np.c_[np.clip(.35 * ss(-.2 * h[2], -h[2], V @ up), 0, 1), np.clip(moss + .9 * pn3(V, 1., v + 8, 2) + .3 * (N @ up), 0, 1), np.clip(.3 + .7 * np.clip(cav, 0, 1), 0, 1), .45 + 0 * cav], seed=v); q.xform(R, (0, 0, 0)); Z0 = np.concatenate(q.V)[:, 2]; q.xform(np.eye(3), (p[0], p[1], p[2] - Z0.min() - sink * np.ptp(Z0))); b.merge(q); return np.concatenate(q.V)
def _rubble(b, v, n, r0, r1, s=(.08, .34), squash=.8, wet=.1):
    g = np.random.default_rng(v)
    for i in range(n): a, r = g.uniform(0, 2 * math.pi), g.uniform(r0, r1); k = s[0] + (s[1] - s[0]) * g.random() ** 2; G.rock(b, (r * math.cos(a), r * squash * math.sin(a), 0), (k, k * g.uniform(.6, .95), k * g.uniform(.45, .8)), key_seed(v, "u", i), WG, planes=8, tilt=.35, moss=.35, wet=wet, bevel=.05, edge=.13)
BV = dict(view=dict(ring=False, ground_z=0., az=-125, pitch=12, fill=.8), sharp=60., pivot="middle of the piece at ground level; sunk by about a quarter, so it also fits uneven ground")
def block_a(seed): b = PBuf(); V = _blk(b, (0, 0, 0), (3.6, 2.7, 2.6), 79500, .3, (.16, -.10), 1); _rubble(b, 79501, 26, 1.5, 2.6); return dict(buf=b, hulls=[G.support(V)], close=dict(at=(0, -.8, 1.), dist=4.2, pitch=12, az=-125), notes="Single block the size of a cart that broke out of the crag. Good cover; 2 m high, not climbable without help.", **BV)
def block_b(seed):
    b = PBuf(); V = [_blk(b, p, d, 79520 + i, y, t, 1) for i, (p, d, y, t) in enumerate((((-.95, 0, 0), (1.9, 3.0, 2.9), .12, (-.20, .05)), ((1.15, .15, 0), (1.7, 2.8, 2.3), -.10, (.30, -.06)), ((.3, -2.2, 0), (1.3, 1.1, .9), .8, (.1, .2))))]; _rubble(b, 79530, 30, 1.6, 2.9); return dict(buf=b, hulls=[G.support(q) for q in V], close=dict(at=(.1, -1.2, 1.), dist=4.4, pitch=12, az=-100), notes="Block that split in two when it landed; the gap is too narrow for the player.", **BV)
def block_pile(seed):
    b = PBuf(); V = [_blk(b, p, d, 79540 + i, y, t, i % 2, sk) for i, (p, d, y, t, sk) in enumerate((((-1.7, .3, 0), (2.6, 2.2, 1.9), .4, (.12, .1), .22), ((1.3, .7, 0), (2.9, 2.0, 2.2), -.3, (-.1, .14), .22), ((.0, -1.4, 0), (2.0, 1.6, 1.3), .9, (.16, -.1), .25), ((-.2, .5, 1.45), (1.9, 1.5, 1.2), .2, (.34, .2), .0), ((2.9, -1.0, 0), (1.4, 1.2, 1.0), 1.3, (.1, .1), .25), ((-3.1, -.9, 0), (1.3, 1.0, .9), .3, (.0, .2), .25)))]; _rubble(b, 79560, 46, 1.8, 4.1); return dict(buf=b, hulls=[G.support(q) for q in V], close=dict(at=(0, -1.6, 1.1), dist=5., pitch=12, az=-110), notes="Heap of six blocks at the foot of a crag, 8 x 6 m. Put it with its back against a wall or beside the rapids, half in the water.", **BV)
def scree(seed):
    """Fan of broken stone against the foot of a crag."""
    b = PBuf(); g = np.random.default_rng(79600); R_, H_ = 4.6, 3.6
    def z(X, Y): X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); r = np.hypot(X * .95, (1.2 - Y) * 1.02); return np.maximum(H_ * (1 - r / R_) + .22 * G.pn2(X, Y, .7, 79601, 3) * ss(R_, 2.5, r) + .3 * np.exp(-(r / .8) ** 2) * 0, -.35 - .25 * ss(R_, R_ + 1., r))
    fld = lambda X, Y, Z: np.maximum(np.maximum((Z - z(X[:, :, 0], Y[:, :, 0])[:, :, None]) * .75, -.30 - Z), Y - 2.2); rockmass(b, fld, (-5.2, -4., -.30 - .3), (5.2, 2.2 + .3, 4.), .1, [(1, 2.2), (2, -.30)], (GRAVEL, EARTH, GRASS), lambda c, n: np.where(pn3(c, .8, 79602, 2) > .12, 0, np.where((c[:, 2] < .7) & (pn3(c, .6, 79603, 2) > .0), 2, 1)), lambda V, N: .05 * pn3(V, 2.4, 79604, 2) + .03 * pn3(V, 6., 79605, 1), lambda V, N, cav, C: np.c_[.1 + 0 * cav, np.clip(.25 + .8 * pn3(V, .8, 79606, 2), 0, 1), np.clip(.35 + .6 * np.clip(cav, 0, 1), 0, 1), .45 + 0 * cav], seed=7960)
    for i in range(240):
        a, r = g.uniform(math.pi * 1.0, math.pi * 2.0), R_ * math.sqrt(g.random()) * 1.02; x, y = r * math.cos(a), 1.2 + r * math.sin(a); s = (.09 + .5 * g.random() ** 2.6) * (.55 + .75 * r / R_); G.rock(b, (x, y, max(float(np.ravel(z(A([x]), A([y])))[0]), -.05)), (s, s * g.uniform(.6, .95), s * g.uniform(.45, .8)), key_seed(79600, "s", i), WG, planes=8, tilt=.5, moss=.25, bevel=.05, edge=.17, sink=.35)
    tufts(b, [(x, y, float(np.ravel(z(A([x]), A([y])))[0]) - .02) for x, y in ((g.uniform(-3.6, 3.6), g.uniform(-3., .8)) for _ in range(34)) if float(np.ravel(z(A([x]), A([y])))[0]) > .0], 79607, H=(.14, .4)); fn = [(R_ * .97 * math.cos(a), 1.2 + R_ * .97 * math.sin(a), 0.) for a in np.linspace(math.pi, 2 * math.pi, 9)]
    H = [[fn[i], fn[i + 1], (fn[i][0], fn[i][1], -.3), (fn[i + 1][0], fn[i + 1][1], -.3), (0, 1.2, H_), (0, 1.2, -.3)] for i in range(8)] + [[(-R_ * .95, 1.2, 0), (R_ * .95, 1.2, 0), (0, 1.2, H_), (-R_ * .95, 2.2, 0), (R_ * .95, 2.2, 0), (0, 2.2, H_ - .5), (-4.2, 1.2, -.3), (4.2, 2.2, -.3)]]
    return dict(buf=b, hulls=H, sharp=60., pivot="middle of the fan on the foot line of the crag, z = 0 at grade; the fan spreads towards -y (Unreal: +Y), its back lies inside the wall", view=dict(ring=False, ground_z=0., az=-112, pitch=14, fill=.85), close=dict(at=(-.6, -1.4, 1.), dist=4.6, pitch=16, az=-112), notes="Broken stone below a cleft, 9 m wide and 3.6 m high. Stands with its origin on the foot line of a wall piece; 38 degrees steep.")
def _landing(seed, far=False):
    """Masonry block that carries the path from the tower of the long bridge over the pipe ledge."""
    v_ = 79750 if far else 79700; b = PBuf(); x0, x1, y0, y1 = (-1.36, 1.95, 21.4, 24.02) if far else (-1.95, 1.36, 21.4, 24.02); z0, z1 = ZL - .25, ZP; hs = [.30, .27, .31, .26, .27]; hs = [h * (z1 - .14 - z0) / sum(hs) for h in hs]; g = np.random.default_rng(v_); z = z0; k = 0
    for h in hs:
        for ax, (c, s0, s1) in enumerate(((x0, y0, y1), (x1, y0, y1))):
            t = s0
            while t < s1 - .02:
                w = min(g.uniform(.42, .78), s1 - t); w = s1 - t if s1 - t - w < .25 else w; k += 1; xa, xb = (c, c + .36) if ax == 0 else (c - .36, c); stone_box(b, xa, xb, t, t + w, z, z + h, key_seed(v_, k), WG); t += w
        z += h
    core_ = [(x0 + .2, y0 + .02, z0 + .012), (x1 - .2, y1 - .02, z1 - .10)]; q = box_hull(core_[0][0], core_[1][0], core_[0][1], core_[1][1], core_[0][2], core_[1][2]); V = A(q); F = A([(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); b.add(V, F, np.stack([V[F][..., 0] + V[F][..., 2] * .3, V[F][..., 1] + V[F][..., 2]], -1) / 2., np.tile([0, 0, .6, .5], (8, 1)), EARTH); y = y0; r = 0
    while y < y1 - .02:
        d = min(g.uniform(.42, .60), y1 - y); d = y1 - y if y1 - y - d < .28 else d; x = x0 - .05; r += 1
        while x < x1 + .03:
            w = min(g.uniform(.5, .95), x1 + .05 - x); w = x1 + .05 - x if x1 + .05 - x - w < .32 else w; k += 1; stone_box(b, x, x + w, y, y + d, z1 - .13, z1, key_seed(v_, "p", k), WG); x += w
        y += d
    return dict(buf=b, hulls=[box_hull(x0, x1, y0, y1, z0, z1)], sharp=50., pivot="the same as the hillside piece it stands in: on the foot line of the crag; x = 0 is the middle of the bridge", connections=[("tower", (0, 21.4, ZP), (0, -1, 0)), ("path", (0, 24., ZP), (0, 1, 0))], view=dict(ring=False, az=-150, pitch=22, ground_z=ZL, target_z=17.), close=dict(at=(-1.2, 22.4, 17.1), dist=3.4, pitch=18, az=-150), notes="Fills the pipe ledge between the land side of PipeBridge_Long_%s (Batch_073) and the path, 3.3 m wide. The main leaves the tower on the %s side, where the block is narrower." % (("TowerFarBank", "-x") if far else ("Tower", "+x")))
def landing(seed): return _landing(seed)
def landing_far(seed): return _landing(seed, True)
