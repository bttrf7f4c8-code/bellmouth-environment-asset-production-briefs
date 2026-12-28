"""ORRA-2121 to 2140: dry, sun-facing weathering. Hollows, shells, crusts, sheets. Muted and lichen-grey: a dry coast slope, not a desert."""
from geo_kit import *
import geo_base as GB

def dry(C, w, k=.42):
    """Take damp and moss out of the vertex colour where w = 1 and lift the brightness (alpha)."""
    C[:, 0] *= 1 - w; C[:, 1] *= 1 - .8 * w; C[:, 3] = np.clip(C[:, 3] + k * w, 0, 1); return C

def tafoni_cliff(seed):
    b = Buf(); r = np.random.default_rng(seed); W = lambda x: box_w(x, .8, 1.7, 7.2, 6.3); zs = np.array([.95, 1.55, 2.35, 3.35, 4.15, 5.05]); cv = []
    while len(cv) < 46:
        x, z = r.uniform(1.3, 6.7), r.choice(zs) + r.normal(0, .10); a = r.uniform(.14, .62) * (1.15 if len(cv) < 12 else .7)
        if all(np.hypot((x - q[0]) / (a + q[2]), (z - q[1]) / (.62 * (a + q[2]))) > .92 for q in cv): cv.append((x, z, a, r.uniform(.45, .72) * a, r.uniform(.55, 1.1) * min(a, .5)))
    def front(x, z, f): e, _ = pworley(x + .16 * pn2(x, z, 1.1, 21211, 2), z + .16 * pn2(x, z, 1.1, 21212, 2), 8., 42, 21213); m = W(x) * sstep(.02, .20, pn2(x, z, .62, 21214, 2)) * sstep(.3, .7, z) * sstep(5.7, 5.3, z); shell = W(x) * .10 * sstep(.05, -.25, pn2(x, z, .62, 21214, 2)); return f + m * .17 * sstep(.008, .050, e) - shell + W(x) * .07
    def post(D, X, Y, Z):
        for x, z, a, c, d in cv: y = one(lambda p, s: front(p, s, cliff_front(p, s, 121)), x, z); D = local(D, X, Y, Z, *ell((x, y + d * .30, z), (a, d, c), 2.4), .035, True)
        return D
    V = cliff6(b, front, post, paint=lambda V, N, cav, C: dry(C, W(V[:, 0]) * sstep(.1, .6, V[:, 2])))
    foot_blocks(b, seed + 5, 13, [(1., 7.)], first=((2.2, -.7, .8), (5.9, -.6, .6)), moss=.05, wet=0); terrain(b, .9, 7.1, -1.15, .45, .07, lambda X, Y: .10 * sstep(-1.05, .2, Y) * box_w(X, 1., 2., 7., 6.) - .10 * sstep(-.6, -1.1, Y) - .10 * (1 - box_w(X, 1., 1.5, 7., 6.5)) + .02 * pnoise_xy(X, Y, 8., 30, 21215, 2), (DRYEARTH, GRAVEL), lambda c, n: pn(c, 1.3, 21216, 2) > .05, lambda V, N, cav, C: np.stack([0 * cav, 0 * cav, .3 + .3 * cav, .5 + 0 * cav], 1))
    return dict(buf=b, clips=tile_clips(0, CL_L), hulls=cells_hulls(V, np.linspace(0, CL_L, 5), [-.4, 1.5, 2.95, 4.65, 6.0], CL_D, 25), **CLIFF_KW, connections=CLIFF_CON, pivot="start of the run (x = 0), z = 0 at the foot; cliff line at about y = 0.3, rock runs back to y = 3", view=dict(az=-112, fill=.92, target_z=2.7, ground_z=0.), close=dict(at=(4.2, .7, 2.5), dist=3.4, pitch=4, az=-112), notes="Sun and salt have eaten hollows of 0.2 to 1.2 m into the beds, with thin shells and honeycomb between them. Ends are those of ORRA-0121. The larger hollows can carry nests or small props; most are too shallow to hide in.")

def onion_basalt(seed):
    b = Buf(); r = np.random.default_rng(seed); ST = [(-1.05, .10, .55, .78, 1.02), (.35, .35, .62, .86, .96), (1.45, .05, .42, .62, 1.1), (-.35, -.72, .34, .50, 1.0), (.95, -.75, .28, .42, 1.05), (-.30, .30, 1.42, .56, .92), (.72, .55, 1.52, .44, 1.0), (-1.75, -.55, .20, .34, 1.)]; off = r.uniform(-20, 20, (8, 3))
    def fld(X, Y, Z):
        sh = np.broadcast_shapes(X.shape, Y.shape, Z.shape); D = np.full(sh, 9.)
        for q, (x, y, z, R, k) in enumerate(ST):
            def one_(p, u, s, q=q, x=x, y=y, z=z, R=R, k=k):
                P = np.stack(np.broadcast_arrays(p - x, u - y, (s - z) * k), -1); d = (np.abs(P) ** 2.5).sum(-1) ** (1 / 2.5); w = noise3(P.reshape(-1, 3) * 1.6 / R + off[q], 1).reshape(d.shape); d = d + .07 * R * w; e = d - R * .62
                for j, rr in enumerate((.76, .90, 1.04)):                       # shells: each one torn open a bit more than the one below
                    t = .050 * R + .012; c = noise3(P.reshape(-1, 3) * 1.15 / R + off[q] + j * 1.3, 2).reshape(d.shape) + .32 * P[..., 2] / R - .34 * P[..., 1] / R * -1 - (.06 + .22 * j); e = np.minimum(e, np.maximum(np.abs(d - R * rr) - t, c * R * .8))
                return e * .85
            D = local(D, X, Y, Z, (x - R * 1.3, x + R * 1.3, y - R * 1.3, y + R * 1.3, z - R * 1.3, z + R * 1.3), one_)
        xx, yy = np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]); g = .34 * np.clip(1 - np.hypot((xx - .05) / 2.35, (yy + .05) / 1.65) ** 2, -.4, 1) + .05 * pnoise_xy(xx, yy, 8., 18, 21221, 3); return np.minimum(D, np.maximum((Z - g[:, :, None]) * .85, np.hypot((X - .05) / 2.45, (Y + .05) / 1.75) - 1.))
    core_ = lambda c: np.min([((np.abs((c - (x, y, z)) * (1, 1, k)) ** 2.5).sum(1)) ** .4 / R for x, y, z, R, k in ST], 0)
    solid(b, fld, (-2.55, -1.95, -.34), (2.65, 1.85, 2.16), .031, (BROCK, RUST, GRAVEL), lambda c, n: np.where((c[:, 2] < .42) & (core_(c) > 1.08), 2, np.where(core_(c) > .69, 1, 0)), None, lambda V, N: .012 * pn(V, 4, 21222, 2) + .006 * pn(V, 12, 21223, 2), lambda V, N, cav, C: np.stack([0 * cav, .10 * sstep(.15, .5, pn(V, 1.4, 21224, 2)), C[:, 2], .45 + .35 * pn(V, .8, 21225, 2)], 1), seed=seed); V = b.V[-1]
    for q in range(26):                                                       # fallen shell plates
        a = r.uniform(3.3, 6.1); d = r.uniform(.75, 1.25); s = r.uniform(.12, .38); rock(b, (.05 + 2.1 * d * math.cos(a), 1.5 * d * math.sin(a) - .05, 0), (s, s * .8, s * .20), key_seed(seed, q), RUST, planes=7, tilt=.25, moss=0, edge=.07, bevel=.05)
    H = [support(V[(np.linalg.norm(V - (x, y, z), axis=1) < R * 1.12)]) for x, y, z, R, k in ST[:7]] + [disc_hull(2.1, -.2, .12, 10, (.05, -.05), 1.4)]
    return dict(buf=b, hulls=H, sharp=48., grid=.5, pivot="base centre at ground, buried 0.34 m", view=dict(ground_z=0., az=-116, target_z=.95, fill=.70), close=dict(at=(-.4, -.1, 1.15), dist=2.2, pitch=12, az=-116), notes="Basalt that weathers in shells: rounded cores inside two or three torn, rust-brown skins, plates and gravel round the foot. About 2 m high, climbable from the front.")

def hollow_boulder(seed):
    b = Buf(); r = np.random.default_rng(seed); off = r.uniform(-20, 20, 3); pits = [(r.uniform(-1.2, 1.2), r.uniform(.5, 1.9), r.uniform(.07, .20)) for _ in range(34)]
    def fld(X, Y, Z):
        P = np.stack(np.broadcast_arrays(X, Y, Z), -1); w = noise3(P.reshape(-1, 3) * .85 + off, 1).reshape(P.shape[:-1]); D = (((np.abs((X - .05) / 1.50) ** 2.7 + np.abs((Y - .15) / 1.22) ** 2.7 + np.abs((Z - .72) / 1.42) ** 2.9) ** (1 / 2.75) - 1) * 1.2) + .20 * w
        D = local(D, X, Y, Z, (-1.2, 1.1, -1.7, .9, .30, 1.95), lambda p, u, s: np.maximum(((np.abs((p + .12) / .82) ** 2.6 + np.abs((u + .72) / 1.15) ** 2.4 + np.abs((s - 1.0) / .68) ** 2.6) ** (1 / 2.5) - 1) * .68, .44 + .03 * np.sin(4 * p) - s), .05, True); D = local(D, X, Y, Z, *ell((.98, -.55, 1.18), (.34, .55, .26)), .05, True); D = local(D, X, Y, Z, *ell((-.15, .05, 1.42), (.52, .62, .36)), .06, True)
        for x, z, a in pits: y = -1.22 * max(1 - abs(x / 1.5) ** 2.7 - abs((z - .72) / 1.42) ** 2.9, 0) ** (1 / 2.7) + .15; D = local(D, X, Y, Z, *ell((x, y, z), (a, a * .9, a * .75)), .03, True)
        return D
    n1 = lambda V: pn(V, 1.4, 21231, 3); solid(b, fld, (-1.85, -1.6, -.40), (1.95, 1.75, 2.36), .032, (LIME,), None, None, lambda V, N: .022 * pn(V, 3., 21232, 2) + .010 * pn(V, 9, 21233, 2), lambda V, N, cav, C: np.stack([0 * cav, .32 * sstep(.12, .45, n1(V)) * (V[:, 2] > 1.2) * np.clip(N[:, 2], 0, 1), np.clip(C[:, 2] + .10 * (V[:, 2] < .15), 0, 1), .80 + .18 * n1(V)], 1), seed=seed); V = b.V[-1]
    n = 90; a = r.uniform(3.4, 6.0, n); q = r.uniform(1.0, 1.35, n); pebbles(b, np.c_[1.45 * q * np.cos(a), 1.15 * q * np.sin(a) + .1, 0 * a], r.uniform(.012, .055, n), seed, LIME, flat=(.4, .75))
    back = V[V[:, 1] > .35]; H = [support(back), support(V[V[:, 2] > 1.72]), support(V[V[:, 2] < .46]), support(V[(V[:, 0] < -.92)]), support(V[(V[:, 0] > .82)])]
    return dict(buf=b, hulls=H, sharp=70., grid=.25, pivot="base centre at ground, buried 0.4 m", connections=[("seat", (-.12, -.45, .45), (0, -1, 0))], view=dict(ground_z=0., az=-108, target_z=1., fill=.74), close=dict(at=(-.1, -.6, 1.05), dist=2.1, pitch=8, az=-104), notes="Wind and salt have hollowed the boulder: a niche 1.5 m wide with a floor at z = 0.45, room for one seated person, and a second small window on the right. Hulls leave the niche open.")

def split_stones(seed):
    b = Buf(); r = np.random.default_rng(seed); big = []
    for q, (x, y, a, c, h, yaw, n, op) in enumerate(((-.42, .18, .44, .30, .40, .25, 4, .045), (.48, .02, .34, .27, .30, -.5, 3, .035), (-.05, -.46, .26, .20, .20, 1.1, 3, .03))):
        t = Buf(); off = r.uniform(-9, 9, 3); body = lambda X, Y, Z, a=a, c=c, h=h, off=off: ((np.abs(X / a) ** 2.8 + np.abs(Y / c) ** 2.8 + np.abs((Z - h * .32) / h) ** 2.8) ** (1 / 2.8) - 1) * c + .035 * np.sin(5 * X + off[0]) * np.sin(6 * Y + off[1])
        xs = (np.arange(n) - (n - 1) / 2) * 2 * a / n; mv = [((i - (n - 1) / 2) * op, r.uniform(-.02, .02), 0) for i in range(n)]; tn = [("y", (i - (n - 1) / 2) * r.uniform(.05, .11)) for i in range(n)]; tn[-1] = ("y", .42 if q == 0 else .25); mv[-1] = (op * n * .9 + .06, .02, -.05)
        W = shards(t, body, [(u, .02 * (-1) ** i, .1) for i, u in enumerate(xs)], mv, (-a * 1.2, -c * 1.25, -h * .45), (a * 1.2, c * 1.25, h * 1.45), .0135, (LIME, FRESH), None, .012, lambda V, N: .006 * pn(V, 9, 21241, 2) + .003 * pn(V, 24, 21242, 2), lambda V, N, cav, C: np.stack([0 * cav, .25 * sstep(.15, .45, pn(V, 3, 21243, 2)) * np.clip(N[:, 2], 0, 1), C[:, 2], .72 + 0 * cav], 1), seed=key_seed(seed, q), turn=tn, wob=.008); R = rot("z", yaw)
        for V in t.V: V[:] = V @ R.T + (x, y, 0)
        b.merge(t); big += [V.copy() for V in t.V]
    for q in range(24): a, d = r.uniform(0, 6.283), r.uniform(.55, 1.05); s = r.uniform(.04, .15); rock(b, (math.cos(a) * d, math.sin(a) * d * .8, 0), (s, s * .75, s * r.uniform(.16, .30)), key_seed(seed, "f", q), FRESH if q % 3 else LIME, planes=8, edge=.05, bevel=.05, moss=0, tilt=.2)
    return dict(buf=b, hulls=[support(w) for w in big if np.ptp(w[:, 2]) > .22], sharp=45., grid=.25, pivot="cluster centre at ground, stones sunk about a quarter", view=dict(ground_z=0., az=-118), close=dict(at=(-.3, .0, .22), dist=1.35, pitch=20, az=-118), notes="Heat and night cold have split three stones into parallel slices; the outer slice of the first leans away. Thin flakes lie round them. Break faces are pale and sharp, weathered faces rounded.")

def flake_block(seed, dims):
    b = Buf(); W = rock(b, (0, 0, 0), dims, seed, CLIFF, planes=9, edge=.06, bevel=.03, amp=.010, tilt=.16, moss=.08, sink=.16); b.C[0][:, 3] = .8; r = np.random.default_rng(seed)
    for q in range(5): a = r.uniform(0, 6.283); s = r.uniform(.05, .16) * dims[0] + .03; rock(b, (math.cos(a) * dims[0] * .72, math.sin(a) * dims[1] * .72, 0), (s, s * .7, s * .3), key_seed(seed, q), CLIFF, planes=8, edge=.05, bevel=.04, moss=0)
    return dict(buf=b, hulls=[support(W)], sharp=40., grid=.25, pivot="base centre at ground, sunk about a sixth", view=dict(ground_z=0., az=-120), close=dict(dist=max(dims) * 2.2, pitch=20, az=-120), notes="Single dry block with its flakes, for the edge of the gravel chute.")

def gravel_chute(seed):
    b = Buf(); r = np.random.default_rng(seed); tn = math.tan(math.radians(31)); hw = lambda Y: 1.15 + .95 * sstep(3., .2, Y); ctr = lambda Y: .25 * np.sin(.9 * Y + .3)
    def tracks(X, Y):                                                         # animal tracks: narrow treads that cross the slope in four zigzags
        z = 0 * X
        for q, (y0, sl) in enumerate(((.95, .26), (1.95, -.24), (2.95, .22), (3.95, -.20))): d = Y - y0 - sl * (X - ctr(Y)) - .06 * np.sin(3 * X + q); z = z - .16 * np.exp(-(d / .20) ** 2) + .07 * np.exp(-((d + .30) / .12) ** 2)
        return z
    def hz(X, Y): e = (X - ctr(Y)) / hw(Y); fan = np.clip(1 - np.abs((X - ctr(0 * Y)) / 2.75) ** 3, 0, 1); w = pnoise_xy(X, Y, 11., 14, 21251, 3); base = np.maximum(Y - .35 - .25 * w, -.4) * tn; z = base - .28 * np.clip(1 - e ** 2, 0, 1) * sstep(.3, 1.4, Y) + .05 * w; z = z + tracks(X, Y) * sstep(.3, .8, Y) * sstep(1.05, .8, np.abs(e)); return z * np.where(Y < 1.2, fan ** .5, 1) - .22 * (1 - fan) * (Y < 1.2) - .02
    terrain(b, -2.9, 2.9, -.55, 5.2, .055, hz, (GRAVEL, DRYEARTH), lambda c, n: (np.abs(tracks(c[:, 0], c[:, 1])) > .055) & (c[:, 1] > .5) | (pn(c, .9, 21252, 2) > .28), lambda V, N, cav, C: np.stack([0 * cav, .10 * sstep(.2, .5, pn(V, .9, 21253, 2)), .28 + .3 * cav, .62 + 0 * cav], 1), skirt=.3)
    def rib(sg):
        xr = lambda Y: ctr(Y) + sg * (hw(Y) + .62)
        def fld(X, Y, Z): y, z = np.meshgrid(Y[0, :, 0], Z[0, 0, :], indexing="ij"); rel = .55 * bed_relief(y * 1.0 + sg * 3, z + .4 + .10 * y, 2125 + sg, None, amp=.30, fallen=.14, sp=(1.8, 4.)); w = .52 + .16 * pn2(y, z, .7, 21254 + sg, 2) + rel - .10 * z; top = np.maximum(Y - .35, -.2) * tn + .95 + .30 * np.floor(1.5 * np.sin(1.7 * Y + sg)) * .5 - .5 * sstep(1.0, .1, Y); return np.maximum((np.abs(X - xr(Y)) - w[None]) * .8, np.maximum(Z - top, .15 - Y))
        x0 = min(xr(np.linspace(0, 5.2, 20))) - 1.3; x1 = max(xr(np.linspace(0, 5.2, 20))) + 1.3; solid(b, fld, (x0, 0., -.4), (x1, 5.24, 4.3), .05, (CLIFF, DRYGRASS), lambda c, n: (n[:, 2] > .75) & (pn(c, .9, 21255, 2) > .10), lambda V: V[:, 2] + .4 + .10 * V[:, 1], lambda V, N: rough(V, None, .7, 21256), lambda V, N, cav, C: dry(C, 1.), seed=seed + sg); return b.V[-1]
    RL, RR = rib(-1), rib(1); prism(b, rect(-3.2, 3.2, -.3, 2.2), frame((0, 5.235, 0), (0, 1, 0)), .01, GRAVEL, back=False); n = 620; y = r.beta(1.1, 1.9, n) * 5; x = ctr(y) + r.uniform(-1, 1, n) * hw(y) * .95; s = (.10 - .06 * y / 5) * r.uniform(.25, 1., n) ** 1.6 + .012
    pebbles(b, np.c_[x, y, hz(x[:, None], y[:, None])[:, 0]], s, seed + 1, LIME, sub=1, flat=(.45, .85), grime=.3)
    for q in range(34): y = r.uniform(-.3, 1.7) if q < 24 else r.uniform(1.7, 4.6); x = float(ctr(y)) + r.uniform(-.9, .9) * (float(hw(y)) if y > .6 else 2.1); s = r.uniform(.14, .55) * (1 if q < 24 else .6); rock(b, (x, y, one(hz, x, y)), (s, s * .8, s * .5), key_seed(seed, q), CLIFF, planes=7, moss=0, edge=max(.08, s * .2), tilt=.35, sink=.28); b.C[-1][:, 3] = np.clip(b.C[-1][:, 3] + .3, 0, 1)
    H = [[(x, y, z) for x, y, z in ((-2.4, .3, -.3), (2.4, .3, -.3), (-1.6, 5.2, -.3), (1.6, 5.2, -.3), (-2.2, .5, .02), (2.2, .5, .02), (-1.3, 5.2, 2.55), (1.3, 5.2, 2.55))]] + [support(R_[(R_[:, 1] >= a) & (R_[:, 1] <= c)]) for R_ in (RL, RR) for a, c in ((0, 1.8), (1.7, 3.5), (3.4, 5.3))]
    return dict(buf=b, hulls=H, sharp=60., grid=1., pivot="centre of the toe line at ground (x = 0, y = 0), chute climbs towards +Y to about z = 2.6 at y = 5.2", connections=[("toe", (0, -.3, 0), (0, -1, 0)), ("cliff contact", (0, 5.2, 2.6), (0, 1, 0))], view=dict(ground_z=0., az=-106, target_z=1.4, fill=.66), close=dict(at=(.1, 1.7, .9), dist=3.2, pitch=18, az=-104), notes="Dry gravel chute of 31 deg between two rock ribs, with four animal tracks across it that work as footholds. The mean slope stays below the usual 44 deg limit, so the character can climb it slowly.")

def nest_bank(seed):
    b = Buf(); r = np.random.default_rng(seed); W = lambda x: box_w(x, .6, 1.3, 5.4, 4.7); HO = []; tries = 0
    while len(HO) < 58 and tries < 4000:
        tries += 1; x = r.uniform(1.25, 4.85); z = r.choice([1.32, 1.52, 1.72, 1.90]) + r.normal(0, .035) + .05 * math.sin(1.7 * x)
        if all(np.hypot(x - q[0], z - q[1]) > .19 for q in HO): HO.append((x, z, r.uniform(.050, .068)))
    face = lambda x, z: .80 + .05 * pn2(x, z, .8, 21261, 2) + .035 * np.maximum(z, 0) + .05 * np.abs(pn2(x, z * .15, 2.4, 21262, 2))
    def front(x, z, f): w = W(x); g = face(x, z) - .10 * sstep(2.02, 2.12, z); return f + (g - f) * w
    def post(D, X, Y, Z):
        for x, z, a in HO: y = one(face, x, z); D = local(D, X, Y, Z, (x - .16, x + .16, y - .15, y + .50, z - .16, z + .2), lambda p, u, s, x=x, y=y, z=z, a=a: np.maximum(np.hypot(p - x, (s - z - .12 * (u - y)) * 1.12) - a * (1 + .35 * sstep(y + .06, y - .04, u)), u - y - .36), .012, True)
        for k in range(9): x = 1.35 + .42 * k + .08 * math.sin(5 * k); D = local(D, X, Y, Z, (x - .12, x + .12, .4, 1.2, .3, 2.2), lambda p, u, s, x=x, k=k: np.maximum(np.maximum(np.abs(p - x - .05 * np.sin(4 * s + k) - .03 * np.sin(11 * s + 2 * k)) - .018 - .45 * np.maximum(.86 + .03 * s - u, 0), u - .85 - .035 * s), np.maximum(.35 + .3 * (k % 3) - s, s - 2. + .22 * (k % 4))), .012, True)          # shrinkage cracks
        return local(D, X, Y, Z, (.7, 5.3, -.24, 1.5, -.4, .8), lambda p, u, s: (s - (.40 * np.clip((u + .15) / .95, 0, 1.2) * W(p) * (.8 + .35 * np.sin(2.3 * p + 1)) - .25 * (1 - W(p)) - .1)) * .75, .05)
    V, tz = bank6(b, seed, front, post, mf=lambda c, n, m: np.where((m == 2) & (W(c[:, 0]) > .35), 0, m), paint=lambda V, N, cav, C: streak(dry(C, W(V[:, 0]), .40), V), toe=lambda X, Y: W(X) * .10 * sstep(-1.2, -.2, Y), toe_mats=(SILT, SHINGLE, DRYEARTH, GRAVEL), toe_mf=lambda c, n: np.where((W(c[:, 0]) > .4 + .25 * pn(c, 1.6, 21263, 2)) & (c[:, 1] > -1.1), np.where(pn(c, 1.8, 21264, 2) > .1, 3, 2), pn(c, .9, 12611, 2, RB_L) > .10), stones=170, vox=.03)
    n = 210; x = r.uniform(1., 5.1, n); y = r.uniform(-.7, .55, n); z = np.maximum(tz(x[:, None], y[:, None])[:, 0], .40 * np.clip((y + .15) / .95, 0, 1.2) * W(x) * (.8 + .35 * np.sin(2.3 * x + 1)) - .1); pebbles(b, np.c_[x, y, z], r.uniform(.015, .06, n), seed + 9, DRYEARTH, sub=1, flat=(.6, .95), grime=.2); P, _ = pick_faces(b, 0, lambda c, n: (n[:, 2] < .1) & (n[:, 1] < -.3) & (c[:, 2] > 2.12) & (W(c[:, 0]) > .5), 170, seed + 6); hairs(b, P, .22, seed + 7, TIMBER, (.0015, .004), 0., .12)
    return dict(buf=b, clips=tile_clips(0, RB_L), hulls=bank_hulls(V), **BANK_KW, connections=BANK_CON, pivot=BANK_PIVOT, view=dict(ground_z=-.3, az=-108, target_z=1., fill=.84), close=dict(at=(3., .8, 1.55), dist=2.1, pitch=2, az=-106), notes="Dry, almost vertical face with 58 nest holes of about 11 cm, drying cracks and an apron of crumbs. Ends are those of ORRA-0126. The holes are real openings, 0.3 m deep: a small bird mesh can look out.")

def streak(C, V):
    """Pale streaks below the nest holes."""
    s = sstep(.10, .45, pn(V * (1, 1, .10), 4.2, 21265, 2)) * sstep(2., 1.6, V[:, 2]) * sstep(.7, 1.1, V[:, 2]) * box_w(V[:, 0], 1., 1.4, 5.2, 4.8); C[:, 2] = np.clip(C[:, 2] * (1 - .8 * s), 0, 1); C[:, 3] = np.clip(C[:, 3] + .35 * s, 0, 1); return C

def table_rock(seed):
    b = Buf(); r = np.random.default_rng(seed); off = 1.05
    def fld(X, Y, Z):
        X3, Y3, Z3 = np.broadcast_arrays(X, Y, Z); zb = Z3 + off + .05 * X3; w = pn2(X[:, :, 0], 0 * X[:, :, 0], .8, 21271, 2)[:, :, None]; a = np.arctan2(Y3 - .1, X3 - .05); neck = .62 + .55 * sstep(.75, -.2, Z3) + .42 * sstep(1.15, 1.75, Z3) + .08 * np.sin(2 * a + 1.); stem = np.hypot((X3 - .05 - .10 * Z3) / 1.18, Y3 - .1) - neck; cap = superell(X3 - .22, Y3 + .02, 1.95 + .10 * np.sin(3 * a) + .10 * w, 1.55 + .08 * np.sin(2 * a + 2), 2.7) + .22 * sstep(2.62, 2.68, Z3 + .06 * X3) + .10 * np.abs(Z3 - 2.2)
        d = np.maximum(cap, np.maximum(1.74 + .07 * X3 + .10 * w - Z3, Z3 - 2.92 - .05 * X3)); D = np.minimum(d, np.maximum(stem, Z3 - 2.3)); near = np.abs(D) < .8; D = np.array(D); u, v = X3 * .97 + Y3 * .24, -X3 * .24 + Y3 * .97; D[near] -= .62 * bed_relief(u[near], zb[near], 2127, None, v[near], amp=.30, fallen=.08, sp=(2.4, 5.)); return D * .78
    solid(b, fld, (-2.4, -2.1, -.40), (2.9, 2.1, 3.12), .038, (CLIFF, DRYGRASS), lambda c, n: (n[:, 2] > .85) & (c[:, 2] > 2.6) & (pn(c, 1.1, 21272, 2) > .16), lambda V: V[:, 2] + off + .05 * V[:, 0], lambda V, N: rough(V, None, .7, 21273), lambda V, N, cav, C: np.stack([0 * cav, .35 * sstep(.05, .4, pn(V, 1.3, 21274, 3)) * np.clip(N[:, 2], 0, 1), C[:, 2], .76 + .16 * pn(V, .8, 21275, 2)], 1), seed=seed); V = b.V[-1]
    for q in range(17): s = [.62, .5][q] if q < 2 else r.uniform(.10, .32); a = r.uniform(3., 6.4); d = r.uniform(1.15, 2.); rock(b, (d * math.cos(a) * 1.1, d * math.sin(a), 0), (s, s * .8, s * r.uniform(.25, .5)), key_seed(seed, q), CLIFF, planes=7, moss=.05, edge=.1); b.C[-1][:, 3] = .75
    top = V[V[:, 2] > 1.82]; H = [support(top[top[:, 0] < .25]), support(top[top[:, 0] >= .25]), support(V[(V[:, 2] < 1.9) & (V[:, 2] > .5) & (np.hypot(V[:, 0] - .1, V[:, 1] - .1) < 1.)]), support(V[V[:, 2] < .6])]
    return dict(buf=b, hulls=H, sharp=75., grid=.5, pivot="base centre of the stem at ground, buried 0.4 m", view=dict(ground_z=0., az=-118, target_z=1.4, fill=.70), close=dict(at=(0, -.5, 1.55), dist=3.2, pitch=-3, az=-114), notes="Table rock: a hard cap about 4 x 3 m on a stem that wind-blown sand has narrowed to about 1.3 m. Clear height under the cap about 1.65 to 1.8 m: shade for sitting, not for walking under. Top at z = 2.9.")

def window_cave(seed):
    b = Buf(); r = np.random.default_rng(seed); YB = 5.0; xc = 3.55
    def rbox(p, q, s, c, h, k, f=0.): d = [np.abs(a - m) - (l - k) for a, m, l in zip((p, q, s), c, h)]; return np.sqrt(sum(np.maximum(a, 0) ** 2 for a in d)) + np.minimum(np.maximum(np.maximum(d[0], d[1]), d[2]), 0) - k
    def void(X, Y, Z): w = .10 * pnoise_xy(X[:, :, 0] + 0 * Y[:, :, 0], Y[:, :, 0] + 0 * X[:, :, 0], 16., 14, 21281)[:, :, None]; A = rbox(X, Y, Z, (4.3, 3.05, 2.52), (1.95, 1.45, 1.02), .60) + w; v_ = pn2(X[:, 0, 0][:, None] + 0 * Z[0, 0][None], Z[0, 0][None] + 0 * X[:, 0, 0][:, None], 1.1, 21283, 3)[:, None, :]; B_ = rbox(X - .20 * np.sin(1.9 * Z + .4), Y, Z - .14 * np.sin(1.7 * X), (xc, 1.2, 2.50), (.92, 1.6, .92), .42) + w * .6 + .30 * v_; C_ = rbox(X, Y, Z, (5.72, 1.4, 2.95), (.50, 1.7, .46), .40) + w * .5; return np.maximum(np.minimum(np.minimum(A, B_), C_), 1.52 + .03 * pnoise_xy(X[:, :, 0] + 0 * Y[:, :, 0], Y[:, :, 0] + 0 * X[:, :, 0], 16., 24, 21282)[:, :, None] - Z)
    steps = [(2.55, -.10, .52, .62), (3.05, .22, 1.02, .55)]
    def post(D, X, Y, Z):
        D = local(D, X, Y, Z, (2., 6.6, -.56, 4.7, 1.3, 3.8), void, .05, True)
        for x, y, z, a in steps: D = local(D, X, Y, Z, (x - a - .2, x + a + .2, y - .5, 1.6, -.44, z + .2), lambda p, q, s, x=x, y=y, z=z, a=a: np.maximum(np.maximum(np.abs(p - x) - a - .05 * np.sin(4 * q), y - .34 - q + .05 * np.sin(5 * p)), s - z) * .8)
        return D
    ins = lambda c: (c[:, 1] > .9) & (c[:, 1] < 4.6) & (c[:, 2] > 1.4) & (c[:, 2] < 3.75) & (c[:, 0] > 2.2) & (c[:, 0] < 6.4)
    V = cliff6(b, None, post, (CLIFF, GRASS, DRYEARTH), lambda c, n, m: np.where(ins(c) & (n[:, 2] > .75) & (c[:, 2] < 1.8), 2, np.where(ins(c), 0, m)), lambda V, N, cav, C: dry(C, np.maximum(box_w(V[:, 0], .8, 1.7, 7.2, 6.3) * sstep(.1, .6, V[:, 2]), ins(V) * 1.), .34), YB=YB, front_cells=2)
    foot_blocks(b, seed + 5, 12, [(.7, 1.7), (4.2, 7.3)], first=((1.75, -.75, .75), (4.5, -.7, .6)), moss=.05, wet=0.); n = 60; x, y = r.uniform(2.9, 5.6, n), r.uniform(1.2, 4., n); pebbles(b, np.c_[x, y, 0 * x + 1.52], r.uniform(.012, .06, n), seed, LIME, flat=(.4, .7))
    F = V[V[:, 1] < 2.2]; H = cells_hulls(F[F[:, 0] < 2.4], [0, 1.2, 2.4], [-.4, 1.5, 3.0], YB) + cells_hulls(F[F[:, 0] > 6.3], [6.35, 8.], [-.4, 1.5, 3.0], YB) + cells_hulls(F[F[:, 2] < 1.45], [2.4, 4.4, 6.35], [-.4, 1.45], YB) + cells_hulls(F, [0, 2.6, 5.5, 8.], [3.62, 4.65, 6.0], YB) + [box_hull(2.2, 6.4, 4.45, YB, 1.4, 3.7), [(x, y, z) for x in (4.62, 5.15) for y in (.95, 1.7) for z in (1.45, 3.7)], [(x, y, z) for x in (5.15, 6.3) for y in (.95, 1.7) for z in (1.45, 2.46)], [(x, y, z) for x in (5.15, 6.3) for y in (.95, 1.7) for z in (3.42, 3.7)], box_hull(2.4, 2.62, .9, 4.4, 1.4, 3.7), box_hull(2.4, 6.35, .5, 4.5, 1.2, 1.52)] + [box_hull(x - a + .05, x + a - .05, y - .30, 1.5, -.4, z) for x, y, z, a in steps]
    return dict(buf=b, clips=tile_clips(0, CL_L), hulls=H, **CLIFF_KW, connections=CLIFF_CON + [("cave mouth", (xc, .6, 1.52), (0, -1, 0)), ("window", (5.72, .6, 2.6), (0, -1, 0))], pivot="start of the run (x = 0), z = 0 at the foot; same line and ends as ORRA-0121, chamber to y = 4.5, shell to y = 5.0", view=dict(az=-102, fill=.90, target_z=2.7, ground_z=0.), close=dict(at=(4.2, 1.2, 2.4), dist=4.6, pitch=2, az=-100, lens=30), notes="A dry chamber 1.5 m above the foot, about 3.6 x 2.8 m, reached over two rock steps (0.5 m each: jump or climb), with a second opening as a window on the right. Headroom about 1.9 m. A lookout or a store.")

def arch_shelter(seed):
    b = Buf(); r = np.random.default_rng(seed); off = 2.35
    def fld(X, Y, Z):
        zb = Z + off - .02 * X; X3, Y3, Z3 = np.broadcast_arrays(X, Y, zb); u, v = X3 * .99 - Y3 * .12, X3 * .12 + Y3 * .99; d0 = superell(X3, Y3 - 2.2, 3.75, 2.2, 3.4) + .30 * sstep(3.05, 3.11, Z + .05 * X) + .24 * sstep(3.42, 3.48, Z); y0 = 2.2 - 2.2 * np.maximum(1 - (np.abs(X) / 3.75) ** 3.4, 0) ** (1 / 3.4); q = 1 - (np.abs(X - .1) / 2.85) ** 2.3 - (np.maximum(Z, 0) / 2.62) ** 2.6
        hol = 2.25 * np.clip(q, 0, 1) ** .42 * (Y < 3.1); d0h = np.maximum(d0, (y0 + hol * (1 + .10 * pn2(X[:, :, 0], 0 * X[:, :, 0], .9, 21291, 2)[:, :, None]) - Y) * .7); near = np.abs(d0h) < 1.; rel = np.zeros(near.shape); rel[near] = bed_relief(u[near], Z3[near], 2129, None, v[near], amp=.30, fallen=.10, sp=(2.6, 5.5)); d = d0h - rel * np.where(hol > .2, .34, 1.); xx, yy = np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]); wn = pnoise_xy(xx, yy, 12., 30, 21292, 2)[:, :, None]
        bench = np.maximum(np.maximum(Z - .46 - .03 * wn, y0 + 1.62 * np.clip(1 - (np.abs(X - .1) / 2.75) ** 2.6, 0, 1) ** .5 + .06 * wn - Y), np.maximum(np.abs(X - .1) - 2.7, d0 + .12)); fl = np.maximum(d0 + .1, Z - .04 - .03 * pnoise_xy(xx, yy, 12., 16, 21293)[:, :, None]); W_ = np.minimum(np.minimum(d * .8, bench * .85), fl); W_ = np.minimum(W_, np.maximum.reduce(np.broadcast_arrays(np.abs(X + 3.945) - .085, np.abs(Y - 2.95) - .44, np.abs(Z - 1.87) - .23))) if GB.FINS else W_          # the slot behind a loose skin on the left side is filled
        return np.maximum(W_, Z - 3.72 + .10 * pnoise_xy(xx, yy, 12., 8, 21294)[:, :, None])
    ins = lambda V: (V[:, 1] > .4) & (V[:, 1] < 3.) & (V[:, 2] < 2.6) & (np.abs(V[:, 0]) < 2.9)
    solid(b, fld, (-4.3 - 8 * .046, -.62, -.36), (4.3 + 8 * .046, 4.9 + 8 * .046, 3.92), .046, (CLIFF, DRYGRASS, DRYEARTH), lambda c, n: np.where((n[:, 2] > .72) & (c[:, 2] < .3), 2, (n[:, 2] > .72) & (c[:, 2] > 2.8) & (pn(c, .7, 21295, 3) > .0)), lambda V: V[:, 2] + off - .02 * V[:, 0], lambda V, N: rough(V, None, .8, 21296) * np.where(ins(V) & (V[:, 2] < .52), .3, 1.), lambda V, N, cav, C: np.stack([0 * cav, .3 * sstep(.05, .4, pn(V, 1.2, 21297, 3)) * np.clip(N[:, 2], 0, 1) * ~ins(V), np.clip(C[:, 2] + .30 * ins(V) * sstep(1.6, 2.5, V[:, 2]), 0, 1), .72 + .2 * pn(V, .7, 21298, 2)], 1), seed=seed, fins=True); V = b.V[-1]
    for q in range(15): s = [.85, .55][q] if q < 2 else r.uniform(.10, .30); x, y = [(-3.0, -.4), (3.05, -.35)][q] if q < 2 else (r.uniform(-3., 3.), r.uniform(-.75, .6)); rock(b, (x, y, .02), (s, s * .8, s * r.uniform(.25, .45)), key_seed(seed, q), CLIFF, planes=7, moss=.05, edge=.12); b.C[-1][:, 3] = .75
    hi = V[V[:, 2] > 2.62]; lo = V[V[:, 2] < 2.7]; H = [support(hi[(hi[:, 0] >= a) & (hi[:, 0] <= c)]) for a, c in ((-4.7, -1.3), (-1.3, 1.3), (1.3, 4.7))] + [support(lo[lo[:, 0] < -2.95]), support(lo[lo[:, 0] > 3.05]), support(lo[lo[:, 1] > 3.0]), box_hull(-3.3, 3.3, .15, 3.6, -.2, .03), box_hull(-1.9, 2.1, 1.75, 3.4, -.2, .46)] + [[(x * s + .1, y, z) for z in (1.75, 2.7) for x, y in ((1.75, .6), (3.0, .6), (1.75, 3.), (3.0, 3.))][:4] + [(3.05 * s + .1, y, 1.2) for y in (.6, 3.)] + [(x * s + .1, y, 2.7) for x in (1.2, 3.0) for y in (.6, 3.)] for s in (-1, 1)]
    return dict(buf=b, hulls=H, sharp=80., grid=.5, pivot="centre of the brow line (x = 0, y = 0) at ground, rock extends to +Y, buried 0.36 m", connections=[("shelter floor", (.1, .8, .04), (0, -1, 0)), ("bench", (.1, 1.9, .46), (0, -1, 0))], view=dict(ground_z=0., az=-104, target_z=1.6), close=dict(at=(.1, 1.7, 1.2), dist=4.4, pitch=4, az=-98, lens=30), notes="Arched hollow about 5.4 m wide and 2.5 m high at the crown, dry earth floor, a natural rock bench (z = 0.46) round the back. Room for a camp of three or four.")

def track_terrace(seed):
    b = Buf(); r = np.random.default_rng(seed); W = lambda x: box_w(x, .5, 1.2, 7.5, 6.8); pa = lambda x, k: ((np.clip((x - 1.6) / 2.6, 0, 1)) if k == 0 else 1 + np.clip((6.6 - x) / 2.6, 0, 1)); py = lambda x, k: ((.42 + .10 * np.sin(2 * x)) if k == 0 else (2.42 + .10 * np.sin(2 * x + 1)))
    def post(D, X, Y, Z):
        for k, (x0, x1) in enumerate(((1.3, 4.9), (3.4, 6.9))):
            y0 = py(X, k); g = np.maximum(np.maximum(np.abs(Y - y0 - .16) - .42 - .05 * np.sin(5 * X), pa(X, k) + .03 * np.sin(7 * X) - .02 - Z), np.maximum(x0 - X, X - x1)); D = smax(D, -g, .07)                                                    # the trail cut
            f = np.maximum(np.maximum(np.abs(Y - y0 - .10) - .50, Z - pa(X, k) - .02), np.maximum(x0 + .2 - X, X - x1 + .1)); D = smin(D, f * .8, .08)                                                                                                            # and its bed of trodden earth
        return D
    on = lambda c: np.max([(np.abs(c[:, 1] - py(c[:, 0], k) - .14) < .50) & (np.abs(c[:, 2] - pa(c[:, 0], k)) < .14) & (c[:, 0] > a) & (c[:, 0] < e) for k, (a, e) in enumerate(((1.4, 5.), (3.3, 6.8)))], 0) > 0
    V = terr8(b, seed, post, (CLIFF, GRASS, EARTH, DRYEARTH, DRYGRASS), lambda c, n, m: np.where(on(c) & (n[:, 2] > .55), 3, np.where((m == 1) & (W(c[:, 0]) > .5 + .4 * pn(c, 1.1, 21301, 2)) & (pn(c, .8, 21302, 2) > -.12), 4, m)), lambda V, N, cav, C: dry(C, W(V[:, 0]), .30), front_cells=8)
    for q in range(74):                                                       # stones that have come out of the risers
        k = q % 2; x = r.uniform(.9, 7.1); y = (.10, 2.10)[k] - abs(r.normal(0, .18)); s = r.uniform(.07, .30) ** 1.; zg = float(k)
        if k == 0 and abs(x - 2.) < .5 and y > -.2 or (1.2 < x < 5. and k == 0 and y > -.12) or (3.2 < x < 7. and k == 1 and y > 1.86): continue
        rock(b, (x, max(y, -.42), zg), (s, s * .8, s * r.uniform(.45, .7)), key_seed(seed, q), CLIFF, planes=7, moss=0, edge=.08, tilt=.3); b.C[-1][:, 3] = .72
    H = [box_hull(0, 1.5, .55, 4, -.4, .98), box_hull(1.5, 8., 1.08, 4., -.4, .98), box_hull(4.7, 8, .55, 1.1, -.4, .98), box_hull(0, 8., 3.02, 4., .9, 2.), box_hull(0, 3.5, 2.62, 3.05, .9, 2.), box_hull(6.8, 8., 2.62, 3.05, .9, 2.)] + [[(x, y, z) for y in ((.02, 1.1) if k == 0 else (2.0, 3.04)) for x, z in ((xa, k - .05), (xb, k - .05), (xb, float(pa(xb, k)) - .01))] for k, (xa, xb) in enumerate(((1.5, 4.2), (6.6, 4.0)))]
    return dict(buf=b, clips=tile_clips(0, TE_L), hulls=H, **TERR_KW, connections=TERR_CON + [("track foot", (1.6, .5, 0), (-1, 0, 0)), ("track head", (3.9, 2.6, 2), (0, 1, 0))], pivot="start of the run (x = 0) at the lower grade, y = 0 in front of the first riser", view=dict(ground_z=0., az=-105, target_z=.9, fill=.84), close=dict(at=(3., .6, .7), dist=3.2, pitch=20, az=-108), notes="Dry hillside with a trodden track about 0.8 m wide that climbs both risers in a zigzag at about 21 deg: a natural way up through any row of ORRA-0130. Start at x = 1.6 at the foot, arrive at x = 4 on the upper grade.")

def bare_mound(seed):
    b = Buf(); r = np.random.default_rng(seed); hx, hy = 4., 3.5; a_ = lambda X, Y: np.arctan2(Y, X)
    def dome(X, Y): q = np.sqrt((X / 3.5) ** 2 + (Y / 2.95) ** 2) + .09 * pnoise_xy(X, Y, 12., 8, 21311, 3); return 1.28 * sstep(1.05, .02, q) ** 1.05, q
    def hz(X, Y):
        h, q = dome(X, Y); w = pnoise_xy(X, Y, 12., 30, 21312, 3); e, i = pworley(X + 6 + .08 * w, Y + 6, 12., 24, 21313); tab = np.random.default_rng(21314).uniform(-1, 1, 576)[i]; cr = sstep(.50, .40, q + .10 * w); lay = np.floor((h + .05 * w) / .13) * .13 + .02; z = h + .035 * np.maximum(pnoise_xy(X, Y, 12., 56, 21315, 2), 0) + .02 * w; z = z + (np.maximum(lay + .035 * tab - .10 * sstep(.030, .008, e), h - .10) + .05 - z) * cr; return z * sstep(1.12, .96, q) - .10 * sstep(.98, 1.12, q)
    crown = lambda c: dome(c[:, 0], c[:, 1])[1] + .10 * pnoise_xy(c[:, 0], c[:, 1], 12., 30, 21312, 3) < .47
    hsolid(b, hz, (-hx, -hy, -.30), (hx, hy, 1.52), .040, (DRYGRASS, LIME, DRYEARTH), lambda c, n: np.where(crown(c), 1, np.where(pn(c, .9, 21316, 3) > .20, 2, 0)), lambda V, N, cav, C: np.stack([0 * cav, .25 * sstep(.05, .4, pn(V, 1.1, 21317, 3)), C[:, 2], np.where(crown(V), .82, .55 + .2 * pn(V, .7, 21318, 2))], 1), seed, lambda V, N: .008 * pn(V, 7, 21319, 2)); V = b.V[-1]; P, S = [], []
    for k in range(15):                                                       # stone stripes: frost and rain have sorted the loose stones into rows down the slope
        a = 2 * math.pi * (k + r.uniform(-.2, .2)) / 15
        for t in np.linspace(.50, .98, 26):
            for _ in range(3): d = t + r.normal(0, .012); aa = a + .10 * math.sin(6 * t + k) + r.normal(0, .025); P.append((3.5 * d * math.cos(aa), 2.95 * d * math.sin(aa))); S.append(r.uniform(.02, .085) * (1.15 - .5 * abs(t - .7)))
    P = np.array(P); pebbles(b, np.c_[P, hz(P[:, :1], P[:, 1:])[:, 0]], np.array(S), seed + 1, LIME, sub=1, flat=(.4, .8), grime=.25)
    for q in range(9): a = r.uniform(0, 6.283); d = r.uniform(.42, .56); x, y = 3.5 * d * math.cos(a), 2.95 * d * math.sin(a); s = r.uniform(.2, .5); rock(b, (x, y, one(hz, x, y)), (s, s * .8, s * .4), key_seed(seed, q), LIME, planes=9, edge=.08, moss=.1, tilt=.2, sink=.3); b.C[-1][:, 3] = .8
    K = V[V[:, 2] > .1]; H = [support(K[(K[:, 0] * sx > -.2) & (K[:, 1] * sy > -.2)]) for sx in (-1, 1) for sy in (-1, 1)]
    return dict(buf=b, hulls=H, sharp=60., grid=.5, pivot="centre at ground; the rim of the 8 x 7 m footprint dips below z = 0", view=dict(ground_z=0., az=-112, target_z=.5, fill=.62), close=dict(at=(-.6, -1.1, .95), dist=2.8, pitch=22, az=-115), notes="Wind has blown the soil off the crown down to jointed bedrock; below it fifteen stripes of sorted stones run down through thin, straw-coloured turf. Flanks about 20 to 28 deg, walkable all over.")

def sheet_slab(seed):
    b = Buf(); r = np.random.default_rng(seed); TH = .115
    def dome(X, Y): return .92 * (1 - np.clip(np.abs(X / 3.05) ** 2.4 + np.abs(Y / 2.3) ** 2.4, 0, 1.6))
    def lev(X, Y): w, w2 = pnoise_xy(X, Y, 12., 11, 21321, 3), pnoise_xy(X, Y, 12., 34, 21322, 2); s = .62 * X / 3. - .78 * Y / 2.3 + 1.15 * w + .16 * w2; return sum(sstep(-.012, .012, t - s) for t in (-.55, .02, .62)), s, w2
    def hz(X, Y): n, s, w2 = lev(X, Y); z = dome(X, Y) - TH * n * + .010 * w2; z = z - .05 * np.exp(-((X * .8 + Y * .6 - .4 - .12 * w2) / .018) ** 2) - .05 * np.exp(-((X * .7 - Y * .7 + 1.0) / .016) ** 2); return np.where(np.abs(X / 3.05) ** 2.4 + np.abs(Y / 2.3) ** 2.4 > 1.35, -.35, z)
    def gap(X, Y, Z):                                                         # thin slots under the sheet edges: the sheets are coming off
        xx, yy = np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]); n, s, w2 = lev(xx, yy); D = dome(xx, yy); e = np.full(xx.shape + (Z.shape[2],), 9.)
        for k, t in enumerate((-.55, .02, .62)): d = (s - t)[:, :, None]; zz = (D - TH * (2 - k + 1))[:, :, None]; e = np.minimum(e, np.maximum(np.abs(Z - zz - .018) - .018 * np.clip(1 - d / .20, 0, 1), np.maximum(-d - .04, d - .20) * .8))
        return e
    def fld(X, Y, Z): return np.maximum((Z - hz(*np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]))[:, :, None]) * .8, -gap(X, Y, Z))
    solid(b, fld, (-3.3, -2.6, -.34), (3.3, 2.6, 1.10), .030, (LIME, FRESH), lambda c, n: (n[:, 2] < .55) & (c[:, 2] > .05) & (pn(c, 1.2, 21323, 2) > -.05), None, lambda V, N: .008 * pn(V, 5, 21324, 2) + .004 * pn(V, 14, 21325, 2), lambda V, N, cav, C: np.stack([0 * cav, .22 * sstep(.12, .45, pn(V, 1.2, 21326, 3)) * np.clip(N[:, 2], 0, 1), C[:, 2], .80 + .15 * pn(V, .7, 21327, 2)], 1), seed=seed); V = b.V[-1]
    for q in range(20):                                                       # plates that have slid off
        a = r.uniform(3.4, 6.6); d = r.uniform(.72, 1.12); x, y = 2.7 * d * math.cos(a), 2.05 * d * math.sin(a); s = r.uniform(.20, .75) if q < 9 else r.uniform(.08, .2); rock(b, (x, y, max(one(hz, x, y), -.03)), (s, s * .78, .05 + .07 * s), key_seed(seed, q), LIME if q % 3 else FRESH, planes=7, edge=.08, bevel=.03, tilt=.14, moss=.05, sink=.05); b.C[-1][:, 3] = .8
    H = [support(V[(V[:, 0] * sx > -.15) & (V[:, 1] * sy > -.15) & (V[:, 2] > -.1)] - (0, 0, .03)) for sx in (-1, 1) for sy in (-1, 1)]
    return dict(buf=b, hulls=H, sharp=48., grid=.5, pivot="middle of the slab at ground, buried 0.34 m", view=dict(ground_z=0., az=-112, target_z=.4, fill=.64), close=dict(at=(-.3, -.7, .55), dist=2.4, pitch=20, az=-114), notes="Low rock dome whose surface comes off in curved sheets about 0.12 m thick, with slots under their edges and slid plates at the foot. Steps of 0.1 m, walkable; highest point z = 0.9.")

def sand_shingle(seed):
    b = Buf(); r = np.random.default_rng(seed); W = lambda X: box_w(X, .5, 1.8, 7.5, 6.2); w_ = lambda X, Y: pnoise_xy(X, Y, SB_L, 7, 21331, 3)
    def hz(X, Y): h = shingle_hz(X, Y); f = W(X); hi = .24 * bell(Y - .10 * np.sin(1.7 * X), 2.35, .62) * f; fan = .34 * f * sstep(2.4, 2.75, Y + .15 * w_(X, Y)) * sstep(4., 3.05, Y); rip = .010 * np.sin(38 * (Y + .10 * np.sin(2.4 * X) + .12 * w_(X, Y))) * f * sstep(2.6, 2.9, Y) * sstep(3.85, 3.6, Y); return h + hi + fan + rip
    sand = lambda c, n=None: (W(c[:, 0]) * sstep(2.45, 2.75, c[:, 1] + .18 * pn(c, 1.4, 21332, 2)) > .5) & (c[:, 1] < 3.92) | (pn(c, 1.1, 21333, 2, SB_L) > .30) & (W(c[:, 0]) > .5) & (c[:, 1] > 1.3)
    terrain(b, 0, SB_L, 0, 4, .05, hz, (SHINGLE, SHELL), sand, lambda V, N, cav, C: np.stack([np.clip(.8 - V[:, 1] * 1.1, 0, .9), 0 * cav, .22 + .35 * cav, .5 + .22 * W(V[:, 0]) * (V[:, 1] > .8)], 1)); shingle_stones(b, seed, hz, 2300, ok=lambda x, y: ~sand(np.c_[x, y, 0 * x]) | (r.random(len(x)) < .10), wet0=.7)
    for q, (x, y, L, a, R0) in enumerate(((2.2, 1.55, 1.7, .22, .085), (4.6, 1.72, 1.15, -.30, .055), (5.9, 1.50, .8, .5, .040), (3.6, 1.40, .6, -.1, .030), (1.35, 1.75, .7, -.4, .035))):          # silver driftwood on the storm line
        P = [(x + math.cos(a) * t * L, y + math.sin(a) * t * L + .05 * math.sin(3 * t + q)) for t in np.linspace(-.5, .5, 9)]; zz = np.array([one(hz, *p) for p in P]); zz = np.maximum(zz, np.polyval(np.polyfit(np.arange(9), zz, 1), np.arange(9)) - .01) + R0 * .75; tube(b, [(p[0], p[1], z) for p, z in zip(P, zz)], np.linspace(R0, R0 * .55, 9), SILVER, 10, key_seed(seed, "d", q), amp=R0 * .22, freq=5.)
        for k in range(2 if R0 > .05 else 1): i = 3 + 3 * k; tube(b, [(P[i][0] + math.sin(a) * .28 * t * (-1) ** k, P[i][1] - math.cos(a) * .28 * t * (-1) ** k, zz[i] + .30 * t) for t in np.linspace(0, 1, 5)], np.linspace(R0 * .42, R0 * .16, 5), SILVER, 7, key_seed(seed, "b", q, k), amp=R0 * .08)
    for q in range(46):                                                       # dry weed and broken stalks beside the wood
        x = r.uniform(.9, 7.1); y = 1.62 + .12 * math.sin(4 * math.pi * x / SB_L) + r.normal(0, .08); a = r.uniform(0, 6.283); L = r.uniform(.08, .30); tube(b, [(x + math.cos(a) * t * L, y + math.sin(a) * t * L + .02 * math.sin(6 * t), one(hz, x + math.cos(a) * t * L, y + math.sin(a) * t * L) + .012 + .02 * math.sin(3.1 * t)) for t in np.linspace(0, 1, 6)], np.linspace(.007, .003, 6), SILVER if q % 2 else DRYGRASS, 5, key_seed(seed, "w", q), caps=False)
    H = [[(x, y, z) for x in (a, c) for y, z in ((0, -.2), (0, 0), (1.2, .42), (2.4, za if x == a else zc), (3.0, (za if x == a else zc) - .06), (4., 0), (4., -.2))] for a, c, za, zc in ((0, 1.8, .74, .94), (1.8, 6.2, .94, .94), (6.2, 8., .94, .74))]
    return dict(buf=b, clips=tile_clips(0, SB_L), hulls=H, **SHING_KW, connections=SHING_CON, pivot="start of the run (x = 0), water side at y = 0, land side at y = 4, both at z = 0", view=dict(ground_z=0., az=-108, target_z=.4, eye=1.9, fill=.72), close=dict(at=(2.6, 1.6, .6), dist=2.6, pitch=18, az=-112), notes="Old high crest, a quarter metre above that of ORRA-0133, with silver driftwood and dry stalks on the storm line; wind has laid a fan of pale shell sand down the landward side. Edges are those of 0133.")

def crusted_bank(seed):
    b = Buf(); r = np.random.default_rng(seed); L = 2.9; Hh = lambda x: 1.32 * sstep(-L, -1.8, x) * sstep(L, 1.9, x) * (1 + .20 * pn2(x, 0 * x, .5, 21341, 2)) - .30 * sstep(L - .5, L, np.abs(x)); lip = lambda x: .02 + .05 * x * x + .18 * pn2(x, 0 * x, .7, 21342, 2)
    def fld(X, Y, Z):
        x, z = np.broadcast_arrays(X[:, 0], Z[0]); h = Hh(x); q = np.clip(z / np.maximum(h, .2), -.4, 1.2); e, i = pworley(x + 5 + .10 * pn2(x, z, 1.5, 21343, 2), z * 1.25 + 5 + .10 * pn2(x, z, 1.5, 21344, 2), 12., 44, 21345); tab = np.random.default_rng(21346).uniform(-1, 1, 1936)[i]; crust = sstep(.80, .62, q + .10 * tab) * sstep(.02, .12, q); f = lip(x) + .16 * q - .10 * sstep(.86, .95, q) - .34 * sstep(.22, -.1, q) + .40 * np.exp(-((x + .1) / .95) ** 2 - ((q - .28) / .34) ** 2) - crust * (.055 + .022 * tab) * sstep(.006, .022, e) + .04 * pn2(x, z, 1.5, 21347, 2)
        xx, yy = np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]); e2, _ = pworley(xx + 4, yy + 4, 8., 26, 21348); t = Hh(xx) + .04 * pnoise_xy(xx, yy, 7., 9, 21349) - .10 * np.exp(-np.maximum(yy - lip(xx), 0) / .10) - .035 * sstep(.020, .004, e2) * sstep(1.3, .5, yy); return np.maximum((f[:, None, :] - Y) * .85, Z - t[:, :, None])
    def paint(V, N, cav, C): q = V[:, 2] / np.maximum(Hh(V[:, 0]), .2); C[:, 0] = .04; C[:, 1] = .12 * (q > .9); C[:, 2] = np.clip(.18 + .5 * cav, 0, 1); C[:, 3] = .72 + .2 * pn(V, 1.5, 21350, 2); return C
    solid(b, fld, (-L - .1, -.70, -.36), (L + .1, 2.2, 1.66), .032, (DRYSILT, DRYEARTH, DRYGRASS, SALT), lambda c, n: np.select([(n[:, 2] > .45) & (c[:, 1] > lip(c[:, 0]) - .1) & (c[:, 2] > .55 * Hh(c[:, 0])) & (pn(c, .9, 21351, 2) > -.12), c[:, 2] > .70 * Hh(c[:, 0]) + .10 * pn(c, 1.2, 21352, 2), (c[:, 2] < .34 + .10 * pn(c, 1.4, 21353, 2)) & (pn(c, 1.1, 21354, 2) > .02) & (n[:, 1] < -.2)], [2, 1, 3], 0), None, lambda V, N: .008 * pn(V, 6, 21355, 2), paint, seed=seed); V = b.V[-1]
    e_ = lambda X, Y: pworley(X + 4, Y + 4 + .03 * np.sin(5 * X), 8., 24, 21356); tb_ = np.random.default_rng(21357).uniform(-1, 1, 576)
    def gz(X, Y): e, i = e_(X, Y); f = sstep(1.32, .85, np.hypot(X / 2.75, (Y + .35) / 1.15)); return -.05 - .32 * (1 - f) + f * (.030 * sstep(.15, .02, e) - .055 * sstep(.018, .004, e) + .010 * tb_[i]) + .012 * pnoise_xy(X, Y, 8., 24, 21358, 3)
    terrain(b, -3., 3., -1.7, .35, .035, gz, (DRYSILT, SALT), lambda c, n: (e_(c[:, 0], c[:, 1])[0] > .05) & (pn(c, 1., 21359, 2) > .12), lambda V, N, cav, C: np.stack([.05 + 0 * cav, 0 * cav, .2 + .5 * cav, .72 + 0 * cav], 1))
    for q, (x0, x1, y1, z1, R0) in enumerate(((-1.55, 1.30, -.72, 1.02, .105), (-1.05, .62, -.46, .70, .060), (.15, 1.75, -.55, .60, .050))):                      # old roots that now span the hollow like arches
        P = [(x0 - .15, one(lambda a, c: lip(a), x0, 0) + .50, .82 * one(lambda a, c: Hh(a), x0, 0)), (x0, one(lambda a, c: lip(a), x0, 0) - .02, .80 * z1), (x0 + .25 * (x1 - x0), y1 * .75, z1 * .98), ((x0 + x1) / 2, y1, z1), (x1 - .22 * (x1 - x0), y1 * .80, z1 * .62), (x1, y1 * .42, .10), (x1 + .10, y1 * .30, -.22)]; root(b, P, R0, R0 * .62, key_seed(seed, "A", q), 3 if q == 0 else 1, 0, .1)
    for q in range(26): x = float(np.clip(r.normal(0, .95), -1.9, 1.9)); h1, l1 = one(lambda p, s: Hh(p), x, 0), one(lambda p, s: lip(p), x, 0); d = r.uniform(.2, .6) * h1; root(b, [(x, l1 + .40, h1 - .05), (x, l1 + .04, h1 - .13), (x + r.uniform(-.08, .08), l1 - .08, h1 - .24), (x + r.uniform(-.14, .14), l1 - .06, h1 - .20 - d)], r.uniform(.006, .016), .003, key_seed(seed, "r", q), 1, 0, .05)
    n = 60; x, y = r.uniform(-2.3, 2.3, n), r.uniform(-1.3, -.1, n); pebbles(b, np.c_[x, y, gz(x[:, None], y[:, None])[:, 0]], r.uniform(.012, .06, n), seed, DRYSILT, sub=1, flat=(.35, .7), grime=.2)
    return dict(buf=b, hulls=[support(V[(V[:, 0] >= a) & (V[:, 0] <= c)]) for a, c in ((-3., -1.4), (-1.4, 0), (0, 1.4), (1.4, 3.))], sharp=75., grid=.5, pivot="centre of the bank lip at the foot (x = 0, y = 0, z = 0), bank body to +Y, buried 0.36 m", view=dict(ground_z=0., az=-108, target_z=.6, fill=.62), close=dict(at=(-.1, -.1, .55), dist=2.1, pitch=8, az=-108), notes="Long dry side channel: the silt face has a cracked crust, salt has bloomed along the foot, and three old roots span the hollow as free arches (the largest about 0.9 m clear, no collision on the roots). Ends die into the ground.")

def plates(b, cell, centres, gap, rmax, nA, curl, thick, base, mat, seed, width=.20, top=0., wet=.03, rings=(.30, .55, .72, .83, .90, .95, .98, 1.), tilt=None):
    """Dried mud plates, one closed shell each: cell(X, Y) -> (distance to the crack, cell index); centres = (x, y, index); rims curl up by curl(index) and break off with a rough edge.
    top: level of the middle, a number or a function of the index; tilt(index) -> slope in x and y."""
    top_ = top if callable(top) else (lambda i: top)
    ang = np.arange(nA) * 2 * math.pi / nA; rr = np.linspace(.02, rmax, 72)
    for cx, cy, idx in centres:
        r = np.random.default_rng(key_seed(seed, int(idx))); X, Y = cx + np.cos(ang)[:, None] * rr, cy + np.sin(ang)[:, None] * rr; e, i = cell(X, Y); bad = (i != idx) | (e < gap); k = np.where(bad.any(1), bad.argmax(1), len(rr) - 1)
        if k.min() < 2: continue
        lo, hi = rr[k - 1].copy(), rr[k].copy()
        for _ in range(9): md = (lo + hi) / 2; e, i = cell(cx + np.cos(ang) * md, cy + np.sin(ang) * md); ok = (i == idx) & (e >= gap); lo = np.where(ok, md, lo); hi = np.where(ok, hi, md)
        R = lo; P0 = np.stack([np.cos(ang), np.sin(ang)], 1); rag = noise3(np.c_[P0 * R[:, None] * 26, np.full(nA, idx * 3.7)], 21391) * .5 + noise3(np.c_[P0 * R[:, None] * 60, np.full(nA, idx * 1.3)], 21392) * .3; R = R - np.clip(rag, -.2, 1) * gap * .75; am = curl(idx); boost = np.clip(1 + 1.1 * (R / R.mean() - 1), .6, 1.6); tl = r.uniform(-.022, .022, 2) if tilt is None else tilt(idx); t0 = top_(idx)
        def z_(s): x, y = P0[:, 0] * R * s, P0[:, 1] * R * s; d = R * (1 - s); return t0 + am * boost * np.clip(1 - d / (width * min(1., 3. * R.mean() / (width * 3 + 1e-9))), 0, 1) ** 2.1 + tl[0] * x + tl[1] * y + .0030 * noise3(np.c_[x * 9 + idx * 3.1, y * 9 - idx * 1.7, 0 * x], 21393)
        L = [np.c_[P0 * (R * s)[:, None], z_(s)] for s in rings]; L[-1][:, 2] -= thick * .10; rim = z_(1.); wob = lambda q: 1 + (.10 * noise3(np.c_[P0 * R[:, None] * 34, np.full(nA, q * 5.1 + idx)], 21394) - .02) * thick / R
        for s, f in ((1.004, .32), (.996, .62), (.988, .94)): L.append(np.c_[P0 * (R * s * wob(f * 9))[:, None], rim - thick * f])
        for s in (.90, .74): L.append(np.c_[P0 * (R * s)[:, None], np.minimum(z_(s) - thick * 1.04, base + .004) if s < .8 else z_(s) - thick * 1.04])
        L[-1][:, 2] = base - .03; n = len(L); V = np.concatenate([[[0, 0, z_(0.)[0]]], *L]) + (cx, cy, 0); I = 1 + np.arange(n * nA).reshape(n, nA); J = np.roll(I, -1, 1); Q = np.stack([I[:-1], I[1:], J[1:], J[:-1]], -1).reshape(-1, 4); T = np.stack([np.zeros(nA, int), I[0], J[0], np.full(nA, -1)], 1)
        arc = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([L[len(rings) - 1], L[len(rings) - 1][:1]])[:, :2], axis=0), axis=1))]; nt = len(rings); U = V[Q][..., :2].copy(); path = np.zeros(n); path[nt - 1:] = np.cumsum(np.r_[0, [np.linalg.norm(L[q + 1] - L[q], axis=1).mean() for q in range(nt - 1, n - 1)]])
        rows = np.repeat(np.arange(n - 1), nA); col = np.tile(np.arange(nA), n - 1); sd = rows >= nt - 1; U[sd] = np.stack([np.c_[arc[col], path[rows]], np.c_[arc[col], path[rows + 1]], np.c_[arc[col + 1], path[rows + 1]], np.c_[arc[col + 1], path[rows]]], 1)[sd]; UT = V[np.maximum(T, 0)][..., :2]
        gr = np.r_[.12, np.repeat(np.r_[np.linspace(.10, .22, nt), .42, .55, .70, .85, .95], nA)]; C = np.stack([np.r_[wet, np.repeat(np.r_[np.full(nt, wet), .10, .18, .28, .34, .34], nA)], 0 * gr, np.clip(gr + .10 * noise3(V * 7, 21395), 0, 1), np.full(len(V), r.uniform(.40, .92))], 1); b.add(V, np.concatenate([T, Q]), np.concatenate([UT, U]) / TILE_M[mat], C, mat)

def cell_centres(warp, L, n, sd, half, keep, copies=(-1, 0, 1)):
    """Seeds of a pworley pattern in ground coordinates: solves p + half + warp(p) = seed; keep(x, y) picks them."""
    J = np.random.default_rng(sd).uniform(.14, .86, (n, n, 2)); out = []
    for i in range(n):
        for j in range(n):
            for a in copies:
                for c in copies:
                    g = np.array([(i + J[i, j, 0]) * L / n + a * L, (j + J[i, j, 1]) * L / n + c * L]) - half; p = g.copy()
                    if np.abs(p).max() > half * 1.6: continue
                    for _ in range(12): p = g - np.array([np.asarray(w).item() for w in warp(np.array([[p[0]]]), np.array([[p[1]]]))])
                    if keep(*p): out.append((float(p[0]), float(p[1]), i * n + j))
    return out

def curled_clay(seed):
    b = Buf(); L = 4.; r = np.random.default_rng(seed); warp = lambda X, Y: (.09 * pnoise_xy(X, Y, L, 6, 21361, 2, L), .09 * pnoise_xy(X, Y, L, 6, 21362, 2, L)); tab = np.random.default_rng(21364).uniform(0, 1, (36, 2))
    def P(X, Y): X, Y = np.asarray(X, float), np.asarray(Y, float); w = warp(X, Y); return pworley(X + 2 + w[0], Y + 2 + w[1], L, 6, 21363)
    base = lambda X, Y: -.070 + .010 * pnoise_xy(X, Y, L, 22, 21366, 2, L) + .012 * pnoise_xy(X, Y, L, 7, 21367, 2, L); terrain(b, -2, 2, -2, 2, .05, base, (SHELL, DRYSILT), lambda c, n: pnoise_xy(c[:, 0], c[:, 1], L, 9, 21368, 2, L) > .22, lambda V, N, cav, C: np.stack([.10 + 0 * cav, 0 * cav, .30 + .2 * cav, .6 + 0 * cav], 1), skirt=.10)
    plates(b, P, cell_centres(warp, L, 6, 21363, 2., lambda x, y: max(abs(x), abs(y)) < 2.62), .020, 1.05, 76, lambda i: .026 + .058 * tab[i, 0], .046, -.070, DRYSILT, 21350, top=-.001, wet=0.)
    for q in range(30):                                                       # thin flakes that have curled off completely, lying on the flat middles
        x, y = r.uniform(-1.8, 1.8, 2); a = r.uniform(0, 3.14); w, l, R = r.uniform(.05, .13), r.uniform(.08, .20), r.uniform(.05, .10)
        if P(np.array([x]), np.array([y]))[0][0] < .17: continue
        flake(b, (x, y, .003), a, l, w, R, .006, DRYSILT, key_seed(seed, q))
    return dict(buf=b, clips=tile_clips(-2, 2, -2, 2), hulls=[box_hull(-2, 2, -2, 2, -.16, .01)], module=(4, 4, 0), tiles=("x", "y"), sharp=60., grid=1., pivot="centre of the 4 x 4 m tile, z = 0 at the mean plate middle", connections=[("x-", (-2, 0, 0), (-1, 0, 0)), ("x+", (2, 0, 0), (1, 0, 0)), ("y-", (0, -2, 0), (0, -1, 0)), ("y+", (0, 2, 0), (0, 1, 0))], view=dict(ground_z=-.08, az=-115, eye=1.75, fill=.7), close=dict(at=(-.4, -.4, 0), dist=1.5, pitch=26, az=-115), notes="Wide plates of 0.5 to 0.8 m, their rims curled up by 3 to 9 cm, shell sand blown into the cracks. Tiles with itself on all four sides without rotation. The pattern is coarser than ORRA-0135, so do not butt them together: hide the change under stones.")

def ringed_hollow(seed):
    b = Buf(); r = np.random.default_rng(seed); hx = 3.5; q0 = lambda X, Y: np.sqrt((X / 2.95) ** 2 + ((Y + .1) / 2.65) ** 2) + .13 * pnoise_xy(X, Y, 10., 9, 21371, 3) + .012 * pnoise_xy(X, Y, 10., 34, 21372, 2); LV = (.90, .77, .66, .56, .47); FL = -.545
    def hq(q, X, Y):                                                          # height from the level line q: five steps, each with a raised lip of salt
        z = .06 * np.exp(-((q - 1.08) / .10) ** 2) + .012 * pnoise_xy(X, Y, 10., 30, 21377, 2) * sstep(1.3, .9, q)
        for l in LV: z = z - .098 * sstep(l + .010, l - .010, q) + .020 * np.exp(-((q - l - .020) / .010) ** 2) - .012 * np.exp(-((q - l + .016) / .010) ** 2)
        return z
    hz = lambda X, Y: hq(q0(X, Y), X, Y) * square_fade(X, Y, hx, hx, .35); nA = 520; ang = np.arange(nA) * 2 * math.pi / nA; D = np.stack([np.cos(ang), np.sin(ang)], 1); O = np.array([0, -.1]); edge = np.min([np.where(np.abs(D[:, k]) > 1e-9, (hx * np.sign(D[:, k]) - O[k]) / np.where(np.abs(D[:, k]) > 1e-9, D[:, k], 1), 9.) for k in (0, 1)], 0)
    def level(l):                                                             # radius of the level line l on every ray
        lo, hi = 0 * ang, edge.copy()
        for _ in range(26): md = (lo + hi) / 2; p = O + D * md[:, None]; up = q0(p[:, 0], p[:, 1]) > l; hi = np.where(up, md, hi); lo = np.where(up, lo, md)
        return (lo + hi) / 2
    qs = sorted({round(v, 4) for l in LV for v in (l + .055, l + .034, l + .027, l + .020, l + .013, l + .006, l, l - .006, l - .012, l - .020)} | {1.05, 1.02, .99, .30, .12}, reverse=True); rho = [edge] + [edge + (level(1.08) - edge) * f for f in (.18, .38, .58, .78, 1.)] + [level(q) for q in qs]; rho = np.minimum.accumulate(np.array(rho) * (1 - np.arange(len(rho))[:, None] * 1e-5), 0)
    G2 = O + D[None] * rho[..., None]; Z = hz(G2[..., 0], G2[..., 1]); Z[0] = 0; V = np.concatenate([np.concatenate([G2, Z[..., None]], -1).reshape(-1, 3), [[0, -.1, FL + .055]]]); n = len(rho); I = np.arange(n * nA).reshape(n, nA); J = np.roll(I, -1, 1); F = np.concatenate([np.stack([I[1:], I[:-1], J[:-1], J[1:]], -1).reshape(-1, 4), np.stack([np.full(nA, n * nA), I[-1], J[-1], np.full(nA, -1)], 1)]); cen = V[np.maximum(F, 0)].mean(1); qc = q0(cen[:, 0], cen[:, 1]); wn = lambda c, s, k: pn(c, s, k, 2)
    near = np.min([np.abs(qc - l - .014) for l in LV[1:]], 0); mi = np.select([near < .019 + .020 * np.maximum(wn(cen, 1.3, 21374), 0), qc < .80, qc + .16 * wn(cen, 1.2, 21375) < 1.02], [2, 1, 3], 0); mats = (DRYGRASS, DRYSILT, SALT, DRYEARTH); nq = (n - 1) * nA; mi = np.asarray(mi, int); V, mq = smooth_labels(V, F[:nq], mi[:nq], vnormals(V, F)[0]); mi = np.r_[mq, mi[nq:]]; T = np.array([TILE_M[m] for m in mats])[mi][:, None, None]
    qv = q0(V[:, 0], V[:, 1]); stain = np.max([np.exp(-((qv - l + .012) / .018) ** 2) for l in LV], 0); C = np.stack([.02 + 0 * qv, 0 * qv, np.clip(.22 + .42 * stain + .22 * pn(V, 2.6, 21379, 3), .04, .95), np.clip(.62 + .2 * pn(V, 1., 21376, 2), 0, 1)], 1); add_multi(b, V, F, V[np.maximum(F, 0)][..., :2] / T, C, mi, list(mats))
    rim = V[I[0]]; m = nA; t_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([rim, rim[:1]]), axis=0), axis=1))]; k = np.arange(m); uv = np.stack([np.c_[t_[k], 0 * t_[k] + .6], np.c_[t_[k + 1], 0 * t_[k] + .6], np.c_[t_[k + 1], 0 * t_[k]], np.c_[t_[k], 0 * t_[k]]], 1) / TILE_M[DRYEARTH]; b.add(np.vstack([rim, rim - (0, 0, .6)]), np.stack([k + m, (k + 1) % m + m, (k + 1) % m, k], 1), uv, np.tile([.05, 0, .4, .5], (2 * m, 1)), DRYEARTH)
    warp = lambda X, Y: (.05 * pnoise_xy(X, Y, 10., 40, 21372, 2), 0 * X); tb = np.random.default_rng(21380).uniform(0, 1, 44 * 44)
    def cell(X, Y): X, Y = np.asarray(X, float), np.asarray(Y, float); return pworley(X + 5 + warp(X, Y)[0], Y + 5, 10., 44, 21373)
    plates(b, cell, cell_centres(warp, 10., 44, 21373, 5., lambda x, y: float(q0(np.array([x]), np.array([y]))[0]) < .425, copies=(0,)), .007, .30, 26, lambda i: .008 + .020 * tb[i], .022, FL + .030, DRYSILT, 21381, width=.07, top=FL + .072, wet=.02, rings=(.45, .72, .88, .96, 1.))
    for q in range(9): a = r.uniform(0, 6.283); d = r.uniform(.5, .98); x, y = 2.9 * d * math.cos(a), 2.6 * d * math.sin(a); s = r.uniform(.10, .36); rock(b, (x, y, one(hz, x, y)), (s, s * .8, s * .5), key_seed(seed, q), LIME, planes=9, edge=.06, moss=0, tilt=.2, sink=.3); b.C[-1][:, 3] = .8
    for q in range(64):                                                       # rows of last season's stalks, left standing at the old water lines
        a = r.uniform(0, 6.283); l = LV[q % 3] + .05; x, y = 2.95 * l * math.cos(a), 2.65 * l * math.sin(a) - .1; h = r.uniform(.14, .40); lean = r.uniform(-.12, .12, 2); z = one(hz, x, y)
        for k in range(3): dx, dy = r.uniform(-.04, .04, 2); tube(b, [(x + dx, y + dy, z - .02), (x + dx + lean[0] * .4, y + dy + lean[1] * .4, z + h * .5), (x + dx + lean[0] + .03 * k, y + dy + lean[1], z + h * (1 - .2 * k))], (.0045, .0035, .0018), DRYGRASS, 5, key_seed(seed, "s", q, k), caps=False)
    fl = [(x, y) for x, y in ((math.cos(t) * 2.95, math.sin(t) * 2.65 - .1) for t in np.arange(8) * math.pi / 4)]; H = [[(x * .60, y * .60, z) for x, y in fl for z in (-.62, -.41)]] + [[(x * k1, y * k1, z1) for (x, y) in (fl[q], fl[(q + 1) % 8]) for k1, z1 in ((.55, -.62), (.55, -.44), (.98, -.02), (.98, -.62))] for q in range(8)]
    return dict(buf=b, hulls=H, module=(7, 7, 0), tiles=(), sharp=60., grid=1., pivot="centre of the 7 x 7 m footprint; edges at z = 0, floor about z = -0.48", view=dict(ground_z=-.62, az=-112, eye=2.6, fill=.62), close=dict(at=(-.9, -1.0, -.3), dist=2.4, pitch=28, az=-115), notes="Pool that has dried out: five old water lines as low steps of 0.1 m, each with a pale rim of salt, cracked mud on the floor, dead stalks at the upper lines. Lower the landscape by 0.7 m under the footprint. No water plane.")

def salt_shelf(seed):
    b = Buf(); r = np.random.default_rng(seed); W = lambda x: box_w(x, .8, 1.5, 7.3, 6.5); PO = [(1.75, 1.66, .62, .34), (3.15, 1.74, .58, .36), (4.55, 1.62, .64, .33), (5.95, 1.70, .60, .35), (2.10, 3.42, .74, .46), (3.85, 3.50, .78, .50), (5.60, 3.42, .74, .46)]; rad = lambda X, Y, p: (np.abs((X - p[0] - .04 * np.sin(7 * Y)) / p[2]) ** 5 + np.abs((Y - p[1] - .03 * np.sin(6 * X)) / p[3]) ** 5) ** .2
    lev = [min(one(shelf_hz, x + a * s, y + c * t) for s in (-.8, 0, .8) for t in (-.8, 0, .8)) for x, y, a, c in PO]
    def change(Hh, X, Y):
        w = pnoise_xy(X, Y, TS_L, 40, 21381, 2); up = 0 * X
        for p, z0 in zip(PO, lev): e = rad(X, Y, p) + .035 * w; Hh = Hh + (z0 - .012 + .010 * w - Hh) * sstep(1.45, 1.22, e) * .85; Hh = Hh - .115 * sstep(1.0, .93, e) + .028 * np.exp(-((e - 1.08) / .06) ** 2) + .010 * np.exp(-((e - .80) / .05) ** 2)
        for a, c in ((0, 1), (1, 2), (2, 3), (4, 5), (5, 6)):                # chiselled channels from pan to pan, with a notch for a stop board
            (x, y, *_), (x1, y1, *_) = PO[a], PO[c]; t = np.clip((X - x) / (x1 - x), 0, 1); d = np.abs(Y - y - (y1 - y) * t); Hh = Hh - .085 * sstep(.060, .042, d) * (X > x + .4) * (X < x1 - .4)
        return Hh
    inp = lambda c: np.min([rad(c[:, 0], c[:, 1], p) for p in PO], 0)
    def mf(c, n, m): e = inp(c); w = pn(c, 1.6, 21382, 3); return np.where((c[:, 2] < -.08) & (e < .97) & (e + .5 * w > .30) | (e < 1.25) & (e > .95) & (w > .10), 2, m)
    def paint(V, N, cav, C): e = inp(V); w = W(V[:, 0]) * sstep(.6, 1.2, V[:, 1]); C[:, 0] = np.clip(C[:, 0] * (1 - .75 * w) + .5 * (e < .93) * (pn(V, 1.6, 21382, 3) < -.10), 0, 1); C[:, 1] *= 1 - w; C[:, 3] = np.clip(C[:, 3] + .35 * w, 0, 1); return C
    V, hz = shelf8(b, seed, change, None, (CLIFF, SUNLIME, SALT), mf, paint, vox=8 / 222)
    for q, (x, y, R0, h) in enumerate(((3.85, 3.62, .30, .24), (2.02, 3.50, .20, .15), (5.75, 3.52, .16, .12))):          # raked salt, drying in heaps
        z = one(hz, x, y) - .01; th = np.linspace(0, 2 * math.pi, 25); rr = np.linspace(1, 0, 9); P = np.stack([np.stack([x + R0 * k * np.cos(th) * (1 + .10 * np.sin(3 * th + q)), y + R0 * k * np.sin(th) * (1 + .08 * np.sin(4 * th)), z + h * (1 - k ** 1.15) * (1 + .06 * np.sin(5 * th) * k) + 0 * th], 1) for k in rr], 1); k0 = b.n; nn = len(th); F = np.array([(i * 9 + j, ((i + 1) % (nn - 1)) * 9 + j, ((i + 1) % (nn - 1)) * 9 + j + 1, i * 9 + j + 1) for i in range(nn - 1) for j in range(8)]); PV = P[:-1].reshape(-1, 3); b.add(PV, F, PV[F][..., :2] / TILE_M[SALT], np.tile([.05, 0, .1, .9], (len(PV), 1)), SALT)
    n = 90; x = r.uniform(.3, 7.7, n); y = r.uniform(.1, 1.1, n); pebbles(b, np.c_[x, y, hz(x[:, None], y[:, None])[:, 0]], r.uniform(.012, .05, n), seed, LIME, wet=.5, per=TS_L)
    return dict(buf=b, clips=tile_clips(0, TS_L), hulls=shelf_hulls((0, 8)), **SHELF_KW, connections=SHELF_CON, pivot="start of the run (x = 0), seaward side y = 0, land side y = 5 at z = 0; lowest bench z = -0.98", view=dict(ground_z=-1.03, az=-108, eye=2.8, target_z=-.35, fill=.80), close=dict(at=(3.6, 2.9, -.3), dist=3.0, pitch=30, az=-112), notes="Salt pans cut into the two upper benches of the shelf: seven shallow basins, 11 cm deep, joined by chiselled channels, crusted white, three heaps of raked salt. Ends and land side are those of ORRA-0137. For filled pans set a water plane 5 cm below each rim.")

def cap_gully(seed):
    b = Buf(); r = np.random.default_rng(seed); W = lambda x: box_w(x, .7, 1.5, 5.4, 4.7); PL = [(2.30, .02, 1.30, .30), (3.15, -.18, 1.78, .34), (3.95, .08, 2.18, .36), (4.72, -.12, 1.62, .30)]; fl = lambda x, z: np.abs(np.sin(math.pi * (x * 2.15 + .30 * np.sin(1.4 * x) + .10 * pn2(x, z, 1.3, 21391, 2))))
    def front(x, z, f): T = gully_topz(x); q = np.clip(z / T, 0, 1.05); d = (.12 + .20 * q) * sstep(.05, .35, q) * sstep(1.04, .93, q); return f + W(x) * (d * (1 - fl(x, z) ** .6 * 1.35) + .20 * bell(x, 3.4, 1.4, 4))
    def post(D, X, Y, Z):
        for x, y, h, R0 in PL: D = local(D, X, Y, Z, (x - .75, x + .75, y - .7, y + .8, -.42, h + .02), lambda p, u, s, x=x, y=y, h=h, R0=R0: np.maximum((np.hypot(p - x - .05 * np.sin(3 * s + x), u - y - .05 * np.cos(2.4 * s)) * (1 + .10 * np.sin(5 * np.arctan2(u - y, p - x) + 2 * x)) - (R0 * (.62 + .30 * np.clip(1 - s / h, 0, 1.2) ** 1.3 + .32 * sstep(.45, 0, s) + .10 * sstep(.86, 1., s / h)))) * .85, s - h), .10)
        return D
    V, fz = gully6(b, seed, front, post, (CLIFF, DRYEARTH, DRYGRASS), lambda c, n, m: np.where((m == 0) & (W(c[:, 0]) > .5) & (c[:, 2] > .30) | (c[:, 1] < .25) & (W(c[:, 0]) > .3), 1, m), lambda V, N, cav, C: dry(C, W(V[:, 0]), .38), front_cells=12, fan=lambda X, Y: sum(.16 * np.clip(1 - np.hypot(X - x, Y - y) / .62, 0, 1) for x, y, *_ in PL), fan_mats=(DRYEARTH, GRAVEL)); cp = []
    for q, (x, y, h, R0) in enumerate(PL): s = R0 * 2.35; rock(b, (x + .05 * math.sin(3 * h + x), y + .05 * math.cos(2.4 * h), h - .05), (s, s * .85, s * .42), key_seed(seed, "c", q), CLIFF, planes=7, moss=.10, edge=.10, bevel=.05, tilt=.12, sink=0.); b.C[-1][:, 3] = .8; cp.append(b.V[-1].copy())
    for q in range(12): x = r.uniform(1.6, 5.2); y = r.uniform(-.72, -.1); s = r.uniform(.10, .30); rock(b, (x, y, one(fz, x, y)), (s, s * .8, s * .5), key_seed(seed, q), CLIFF, planes=7, moss=0, edge=.08, tilt=.3); b.C[-1][:, 3] = .75
    return dict(buf=b, clips=tile_clips(0, 6.), hulls=gully_hulls([0, 1.5, 3., 4.5, 6.]) + [disc_hull(R0 * 1.12, -.4, h, 8, (x, y)) for x, y, h, R0 in PL] + [support(c) for c in cp], **GULLY_KW, connections=GULLY_CON, pivot="low end at x = 0, z = 0 at the foot, wall grows towards +X; foot strip reaches y = -0.8", view=dict(ground_z=0., az=-108, target_z=1.4, fill=.84), close=dict(at=(3.5, .1, 1.5), dist=3.4, pitch=4, az=-112), notes="Rain has fluted the dry wall and left four earth pillars 1.3 to 2.2 m high, each protected by its own cap stone. Ends are those of ORRA-0138: x = 0 is 1.05 m high, x = 6 is 3.4 m high.")

def terrace_rib(seed):
    b = Buf(); vox = .042; W = 6.; r = np.random.default_rng(seed); xr = lambda Y: 3.35 + .16 * np.sin(1.6 * Y); topr = lambda Y: .95 + .60 * Y + .32 * np.floor(1.6 * np.sin(1.3 * Y + .8)) * sstep(0, .8, Y)
    def slope(X, Y): return Y * .5 + .07 * pnoise_xy(X, Y, TE_L, 8, 1392) * np.sin(np.pi * np.clip(Y / 4, 0, 1))
    def fld(X, Y, Z):
        xx, yy = np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]); d = terrace_field(X, Y, Z); w = sstep(2.6, 3.6, X + .25 * pnoise_xy(xx, yy, TE_L, 5, 1391)[:, :, None]); s = slope(xx, yy)[:, :, None]; D = np.minimum(d + 1.2 * w, (Z - s) * .9 + .9 * (1 - w)); y, z = np.meshgrid(Y[0, :, 0], Z[0, 0, :], indexing="ij"); out = []
        for sg in (-1, 1): out.append(.62 * bed_relief(y + 3. * sg, z + 1.25 - .10 * y, 2139 + sg, None, amp=.30, fallen=.12, sp=(1.9, 4.2)))
        side = np.where(X < xr(Y), out[0][None], out[1][None]); wd = .74 + .16 * pn2(y, z, .7, 21401, 2)[None] - .10 * Z + side; ends = np.maximum(.46 - Y, 0) * 2.3; rb = np.maximum((np.abs(X - xr(Y)) - wd + ends) * .8, Z - topr(Y) - .10 * side); return np.minimum(D, rb)
    onr = lambda c: np.abs(c[:, 0] - xr(c[:, 1])) < 1.25
    def mf(c, n): m = np.where((c[:, 0] > 2.6) & (n[:, 2] > .62), 1, terrace_mats(c, n)); g = np.where((m == 1) & (c[:, 0] > 1.0) & (c[:, 0] < 5.2) & (pn(c, .8, 21402, 2) > -.05), 3, m); hi = c[:, 2] > np.maximum(slope(c[:, 0], c[:, 1]) + .22, 0); return np.where(onr(c) & hi, np.where((n[:, 2] > .8) & (pn(c, 1.1, 21403, 2) > .12), 3, 0), g)
    def paint(V, N, cav, C): C = terrace_paint(V, N, cav, C); return dry(C, box_w(V[:, 0], .6, 1.5, 5.6, 5.), .32)
    solid(b, fld, (-7 * vox, -.12, -.40), (W + 7 * vox, 4., 3.95), vox, (CLIFF, GRASS, EARTH, DRYGRASS), mf, lambda V: V[:, 2] + 1.25 - .10 * V[:, 1], lambda V, N: rough(V, TE_L, .55, 1309), paint, seed=130, blur=0); V = b.V[-1]; end_sheets(b, fld, [(0., -1), (W, 1)], (-.12, -.40), (3.98, 2.16), EARTH)
    for q in range(20): sg = 1 if q % 3 else -1; y = r.uniform(.2, 3.6); x = float(xr(y)) + sg * r.uniform(1.05, 1.75); s = r.uniform(.12, .42); rock(b, (x, y, one(slope, x, y) + .03 if sg > 0 else [0., 1., 2.][int(np.clip((y + .05) // 2.05, 0, 1))] + .02), (s, s * .8, s * .55), key_seed(seed, q), CLIFF, planes=7, moss=.05, edge=.09, tilt=.3); b.C[-1][:, 3] = .75
    R_ = V[onr(V) & (V[:, 2] > .2)]; H = [box_hull(0, 2.7, .55, 4, -.4, .98), box_hull(0, 2.7, 2.62, 4, .9, 2.), [(3.9, 0, -.4), (6, 0, -.4), (3.9, 4, -.4), (6, 4, -.4), (3.9, 0, .02), (6, 0, 0), (3.9, 4, 2), (6, 4, 2)]] + [[p for y in (a, c) for sg in (-1, 1) for p in ((float(xr(y)) + sg * .92, y, -.3), (float(xr(y)) + sg * .80, y, float(topr(y)) - .05))] for a, c in ((.15, 1.4), (1.4, 2.7), (2.7, 4.))]
    return dict(buf=b, clips=tile_clips(0, W), hulls=H, module=(6, 0, 0), tiles=(), sharp=80., grid=1., pivot="terrace side at the lower grade (x = 0, y = 0, z = 0)", connections=[("terrace", (0, 0, 0), (-1, 0, 0)), ("plain slope", (6, 2, 1), (1, 0, 0)), ("upper grade", (1.5, 4, 2), (0, 1, 0))], view=dict(ground_z=0., az=-104, target_z=1.2, fill=.84), close=dict(at=(3.1, .8, 1.2), dist=3.6, pitch=12, az=-112), notes="End piece for terraces: x = 0 mates with the x = 8 end of ORRA-0130, the steps run into a bedded rock rib that stands 0.8 to 1.6 m above the ground, x = 6 is a plain 26.6 deg slope like the end of 0139. The rib hides the change from terraces to slope.")

def sunlit_ridge(seed):
    b = Buf(); nx = max(60, int(240 * DETAIL)); xs = np.linspace(-300, 300, nx + 1); n1 = lambda f, sd, o=3, k=0.: fbm3(np.c_[xs * f, 0 * xs + k, 0 * xs], sd, o); en = sstep(1., .80, np.abs(xs) / 300)
    cap = 46 + 12 * n1(.012, 21411) + 5 * n1(.05, 21412) + 26 * bell(xs, 40, 80) - 14 * bell(xs, -170, 60); yc = -10 + 18 * n1(.010, 21413) + 7 * n1(.050, 21414) - 26 * bell(xs, 60, 45) - 14 * bell(xs, -90, 30)
    prof = [(0, -.06, 0), (.5, .03, .3), (3, .16, .9), (5, .30, 1), (6.5, .40, 1), (8.5, .44, 1), (10, .60, 1), (11.5, .72, 1), (13.5, .76, 1), (15, .92, .9), (18, .98, .7), (24, 1.02, .5), (36, 1.10, .5), (56, 1.22, .5), (84, 1.30, .5), (118, 1.24, .5), (155, 1.04, .5), (190, .74, .4), (222, .36, .3), (246, -.05, .1)]; R = []
    for k, (dy, f, a) in enumerate(prof):
        g = fbm3(np.c_[xs * .035, 0 * xs + k * .30, 0 * xs], 21415, 3); gu = np.abs(fbm3(np.c_[xs * .062, 0 * xs + k * .05, 0 * xs + 5], 21416, 2)); z = cap * f + a * 2.2 * g * en; y = yc + dy * (1 + .08 * g) + a * (9 * gu + 3 * g) * (1 if k < 10 else .35); R.append(np.c_[xs, y, np.where(en < .02, -1.5, z * en - (3. if k == 0 else 0) - 1.5 * (1 - en))])
    curtain(b, xs, np.stack(R, 1), climb, mat=SUNRIDGE, green=.45); n2 = 26; t = np.linspace(0, 1, n2); top2 = (78 + 30 * n1(.007, 21417, 4) + 44 * bell(xs, -120, 80) + 16 * bell(xs, 150, 60)) * sstep(1., .6, np.abs(xs) / 285); Q = []
    for u in t: sp = fbm3(np.c_[xs * .014, 0 * xs + u * 1.6, 0 * xs + 3], 21418, 3); rib = np.abs(fbm3(np.c_[xs * .024, 0 * xs + u * .5, 0 * xs + 9], 21419, 2)); s = np.sin(np.pi * np.clip(u * 1.02, 0, 1)) ** .8; Q.append(np.c_[xs, 212 + 150 * u + 14 * sp, np.maximum(top2, 0) * s * (1 - .62 * rib * (1 - s * .45)) - 3 + 5 * sp * s])
    curtain(b, xs, np.stack(Q, 1), climb, dv=23., mat=SUNRIDGE, green=.45)
    for q, (x, y, h, w, sl) in enumerate(((92, -62, 44, 13., .30), (124, -78, 29, 9.5, .34), (66, -58, 16, 8., .5), (-128, -46, 24, 10., .42))):          # sea stacks, broken off the headland
        th = np.linspace(-math.pi, math.pi, 41); hh = np.array([-.10, .02, .10, .16, .34, .40, .56, .62, .80, .90, .97, 1.0, 1.02]); wr = np.array([1.22, 1.15, .92, 1.0, .93, 1.02, .90, .96, .84, .80, .62, .32, .02]); P = []
        for f, k in zip(hh, wr): n_ = fbm3(np.c_[np.cos(th) * 1.3, np.sin(th) * 1.3, 0 * th + f * 2.2 + q * 7], 21420 + q, 3); rr = w * k * (1 - sl * max(f, 0)) * (1 + .34 * n_); P.append(np.c_[x + rr * np.cos(th) * 1.15 + 2.5 * f, y + rr * np.sin(th) * .85, h * f + 1.6 * n_ * min(1, k * 2) * (f > .05)])
        P = np.stack(P, 1); P[-1] = P[0]; curtain(b, th * w * 1.05, P, climb, dv=11. * q, mat=SUNRIDGE, green=.45)
    return dict(buf=b, **FAR, pivot="middle of the coast at the waterline (z = 0); the sea side faces -Y", view=dict(az=-94, fill=.72), close=dict(at=(70, -30, 26), dist=210, pitch=10, az=-110, lens=50), notes="Backdrop, 600 m of pale, sun-struck cliff coast with three bed steps, a headland and four sea stacks up to 44 m high; a higher ridge stands behind. Keep it at least 1 km from the player.")

PIECES = [(2121, "HoneycombCliff_8m", tafoni_cliff), (2122, "OnionBasalt_ShellCores", onion_basalt), (2123, "HollowBoulder_SeatNiche", hollow_boulder), (2124, "SplitStones_SunCracked", split_stones), (2125, "GravelChute_AnimalTracks", gravel_chute)] + [(2125, f"GravelChute_Block{q}", lambda seed, d=d: flake_block(seed, d)) for q, d in (("A", (1.10, .80, .55)), ("B", (.70, .52, .34)), ("C", (.42, .34, .20)))] + [(2126, "NestHoleBank_6m", nest_bank), (2127, "TableRock_OnStem", table_rock), (2128, "WindowCave_RaisedChamber", window_cave), (2129, "ArchShelter_RockBench", arch_shelter), (2130, "TrackTerrace_Zigzag", track_terrace), (2131, "BareMound_StoneStripes", bare_mound), (2132, "SheetSlab_PeelingDome", sheet_slab), (2133, "HighShingle_SandFan", sand_shingle), (2134, "CrustedBank_RootArches", crusted_bank), (2135, "CurledClay_4m", curled_clay), (2136, "DriedHollow_FiveRings", ringed_hollow), (2137, "SaltPanShelf_8m", salt_shelf), (2138, "CapStoneGully_FourPillars", cap_gully), (2139, "RockRibTerrace_End", terrace_rib), (2140, "SunlitRidge_FourStacks", sunlit_ridge)]
