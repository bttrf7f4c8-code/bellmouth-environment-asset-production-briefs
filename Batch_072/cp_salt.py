"""Salt works after the window view: stone-kerbed evaporation pans, raised feed channel, open tiled shed with a heap of salt. z = 0 is the ground beside the pans, kerbs end at z = 0.16."""
from cp_base import *
from cp_cycle import basket
PX, PY, KW, KT = 8.0, 6.0, .25, .16                    # pan module, half kerb, top of the kerb
def lumps(P, k, f, seed): return k * fbm3(A(P, float) * f, seed, 3)
def pan_body(b, ctx, seed):
    """Half kerb of flat stones on all four sides, joints at the module line, floor bed underneath."""
    r = np.random.default_rng(seed); bx(b, FL, .02, PX - .02, .02, PY - .02, -.16, -.01, GRIT, 3, r=0, grime=.9)
    for i, (x0, x1, y0, y1) in enumerate(((0, PX, 0, KW), (0, PX, PY - KW, PY), (0, KW, KW, PY - KW), (PX - KW, PX, KW, PY - KW))):
        al = x1 - x0 > y1 - y0; s = x0 if al else y0
        for j, l in enumerate(split_len((x1 - x0) if al else (y1 - y0), .62, 1.15, r)): a = (s, s + l, y0, y1) if al else (x0, x1, s, s + l); hew(b, (a[1] - a[0] - .007, a[3] - a[2] - .007, .30), ((a[0] + a[1]) / 2, (a[2] + a[3]) / 2, KT - .15 + r.uniform(-.004, .004)), I3, LIME, key_seed(seed, i, j), r=.018, amp=.005, chips=.022, moss=.06, grime=.55); s += l
        ctx.hbox(x0, x1, y0, y1, -.14, KT)
def crust(b, seed, zf, w=(.05, .30), h=.045):
    """Salt that has dried along the inside of the kerb: irregular low bank, thick at the stone and running out on the floor."""
    X, Y = PX - KW, PY - KW; c = [(KW, KW), (X, KW), (X, Y), (KW, Y)]; P, N_ = [], []
    for k in range(4):
        p, q = V(*c[k], 0), V(*c[(k + 1) % 4], 0); L_ = np.linalg.norm(q - p); d = (q - p) / L_; n = V(-d[1], d[0], 0); t = np.linspace(0, L_, int(L_ / .11) + 1)[:-1]; P.append(p + d * t[:, None]); e = np.minimum(t, L_ - t); N_.append(np.where((e < .01)[:, None], unit(n - d * 0 + (d if True else 0)), n) if False else np.repeat(n[None], len(t), 0))
    P, N_ = np.vstack(P), np.vstack(N_); m = len(P); N_ = N_ + .5 * (np.roll(N_, 1, 0) + np.roll(N_, -1, 0)); N_ /= np.linalg.norm(N_, axis=1)[:, None]; W_ = w[0] + (w[1] - w[0]) * np.clip(.42 + 1.1 * fbm3(P * 1.3, seed, 4), 0, 1); H_ = h * np.clip(.6 + 1.0 * fbm3(P * 2.1, seed + 1, 3), .15, 1.4)
    u = [-.06, .0, .22, .50, .78, 1.0, 1.0, -.06]; z = [1.0, 1.0, .80, .42, .14, .02, -.4, -.4]; G = np.stack([P + N_ * (W_ * a if a > 0 else np.full(m, a))[:, None] + V(0, 0, 1) * (zf + H_ * c_)[:, None] for a, c_ in zip(u, z)], 1); G[:, 1:5, 2] += lumps(G[:, 1:5].reshape(-1, 3), .012, 9., seed + 2).reshape(m, 4); ring_mesh(b, G, SALT, seed)
def ring_mesh(b, G, mat, seed, grime=.25, wet=0.):
    """Closed tube through sections G[i, k] (i runs round and closes, k runs round the section)."""
    m, k = G.shape[:2]; i, j = [q.ravel() for q in np.meshgrid(np.arange(m), np.arange(k), indexing="ij")]; i1, j1 = (i + 1) % m, (j + 1) % k; F = np.stack([i * k + j, i * k + j1, i1 * k + j1, i1 * k + j], 1); Q = G.reshape(-1, 3)
    vol = np.einsum("ij,ij->i", Q[F[:, 0]], np.cross(Q[F[:, 1]], Q[F[:, 2]]) + np.cross(Q[F[:, 2]], Q[F[:, 3]])).sum(); F = F if vol > 0 else F[:, ::-1]; nn = np.cross(Q[F[:, 2]] - Q[F[:, 0]], Q[F[:, 3]] - Q[F[:, 1]]); ax = np.abs(nn).argmax(1); U = np.where((ax == 2)[:, None, None], Q[F][..., [0, 1]], np.where((ax == 1)[:, None, None], Q[F][..., [0, 2]], Q[F][..., [1, 2]])) / TILE_M[mat]
    r = np.random.default_rng(seed); return b.add(Q, F, U, np.c_[np.full(len(Q), wet), np.zeros(len(Q)), np.clip(grime + .3 * fbm3(Q * 3., seed, 3), 0, 1), np.full(len(Q), .3 + .4 * r.random())], mat)
def heap(b, c, R, h, seed, mat=SALT, sq=1., n=56):
    """Poured heap: steep cone with slumped foot and a blunt top."""
    c = A(c, float); q = np.r_[1., .97, .90, .80, .69, .58, .47, .36, .25, .15, .07]; z = h * (1 - q) ** 1.06 * 1.0; z[0] = -.03; z[1] = .035 * h; t = np.arange(n) * 2 * np.pi / n; G = np.stack([np.stack([c[0] + R * a * np.cos(t), c[1] + R * a * sq * np.sin(t), np.full(n, c[2] + e)], 1) for a, e in zip(q, z)], 1); k = 1 + .16 * fbm3(G.reshape(-1, 3) * 1.6 / max(R, .3), seed, 4).reshape(n, -1) * np.r_[1., 1., 1., .95, .9, .85, .8, .7, .6, .5, .4]; G[..., 0] = c[0] + (G[..., 0] - c[0]) * k; G[..., 1] = c[1] + (G[..., 1] - c[1]) * k; G[:, 2:, 2] += .055 * h * fbm3(G[:, 2:].reshape(-1, 3) * 3.4 / max(R, .3), seed + 1, 3).reshape(n, -1)
    m = len(q); top_ = c + V(0, 0, h * 1.0); i, j = [p.ravel() for p in np.meshgrid(np.arange(n), np.arange(m - 1), indexing="ij")]; i1 = (i + 1) % n; F = np.stack([i * m + j, i1 * m + j, i1 * m + j + 1, i * m + j + 1], 1); T = n * m; e = np.arange(n); e1 = (e + 1) % n; F = np.vstack([F, np.stack([e * m + m - 1, e1 * m + m - 1, np.full(n, T), np.full(n, -1)], 1), np.stack([e1 * m, e * m, np.full(n, T + 1), np.full(n, -1)], 1)]); Q = np.vstack([G.reshape(-1, 3), top_, c + V(0, 0, -.03)]); g = np.where(F < 0, F[:, [0, 0, 0, 0]], F); U = Q[g][..., :2] / TILE_M[mat]; r = np.random.default_rng(seed); return b.add(Q, F, U, np.c_[np.zeros(len(Q)), np.zeros(len(Q)), np.clip(.22 + .35 * fbm3(Q * 2.5, seed, 3), 0, 1), np.full(len(Q), .35 + .3 * r.random())], mat)
def pan_conn(): return [("west", (0, PY / 2, KT), (-1, 0, 0)), ("east", (PX, PY / 2, KT), (1, 0, 0)), ("south", (PX / 2, 0, KT), (0, -1, 0)), ("north", (PX / 2, PY, KT), (0, 1, 0))]
def pan_brine(seed):
    ctx = Ctx(seed); b = ctx.b; pan_body(b, ctx, key_seed(seed, "p")); zf = .070; e = .02; slab_grid(b, np.array([[(x, y, zf) for y in np.linspace(KW - e, PY - KW + e, 7)] for x in np.linspace(KW - e, PX - KW + e, 9)]), .03, BRINE, 5, grime=.0); crust(b, key_seed(seed, "c"), zf - .004); r = np.random.default_rng(key_seed(seed, "r"))
    for i in range(9): x, y, R = r.uniform(.9, PX - .9), r.uniform(.9, PY - .9), r.uniform(.05, .15); heap(b, (x, y, zf), R, .018 + .06 * R, key_seed(seed, "i", i), sq=r.uniform(.5, 1.), n=18)
    ctx.hbox(KW, PX - KW, KW, PY - KW, -.14, zf)
    return udone(ctx, module=(PX, PY, 0), clips=tile_clips(x0=0, x1=PX, y0=0, y1=PY, cap=True), pivot="corner of the module, z = 0 on the ground beside the pans", connections=pan_conn(), view=dict(az=-50, eye=2.6, ground_z=0, fill=.72), close=dict(at=(.6, .6, .10), az=-130, pitch=24, dist=2.6), notes="Evaporation pan, 8 x 6 m, with a finger of rose-coloured brine over the salt floor. Pans butt on all four sides: each carries half of the 0.5 m walkway of flat stones. The brine is an opaque, almost mirror-smooth material, not water shading: it is 7 cm deep in the mesh and needs no water plane. Mirror every second pan so that the salt rafts do not repeat.")
def pan_raked(seed):
    """Drained pan: wet floor with rake marks, long windrows of salt, first heaps."""
    ctx = Ctx(seed); b = ctx.b; pan_body(b, ctx, key_seed(seed, "p")); x0, x1, y0, y1 = KW - .02, PX - KW + .02, KW - .02, PY - KW + .02; ys = np.linspace(y0, y1, 221); xs = np.linspace(x0, x1, 25); X, Y = np.meshgrid(xs, ys, indexing="ij"); z = .034 + .0065 * np.sin(2 * np.pi * (Y + .10 * np.sin(X * 1.1 + 2) + .04 * np.sin(X * 3.1)) / .10) + .010 * fbm3(np.stack([X, Y, 0 * X], -1).reshape(-1, 3) * .9, seed, 3).reshape(X.shape); slab_grid(b, np.stack([X, Y, z], -1), .03, SALT, 5, wet=.55, grime=.55); r = np.random.default_rng(key_seed(seed, "w"))
    rows = [1.05, 2.15, 3.25, 4.35]
    for i, yc in enumerate(rows):
        a, c = .75 + r.uniform(0, .3), PX - .75 - r.uniform(0, .3) - (2.4 if i == 3 else 0.); n = int((c - a) / .12); x = np.linspace(a, c, n); e = np.clip(np.minimum(x - a, c - x) / .45, 0, 1) ** .5; H_ = (.17 + .05 * fbm3(np.c_[x * 1.2, 0 * x + yc, 0 * x], seed + i, 3)) * e + .02; W_ = (.34 + .10 * fbm3(np.c_[x * 1.7, 0 * x + yc, 0 * x], seed + 9 + i, 3)) * (.35 + .65 * e); cy = yc + .06 * fbm3(np.c_[x * .7, 0 * x, 0 * x + yc], seed + 20 + i, 2); q = np.array([-1, -.78, -.52, -.26, 0, .26, .52, .78, 1]); G = np.stack([np.stack([x, cy + W_ * s, .02 + H_ * (1 - abs(s) ** 1.35)], 1) for s in q], 1); G[:, 1:-1, 2] += .022 * fbm3(G[:, 1:-1].reshape(-1, 3) * 7, seed + 30 + i, 3).reshape(n, 7); slab_grid(b, G, .012, SALT, key_seed(seed, i), grime=.22)
        ctx.hbox(a, c, yc - .24, yc + .24, .03, .15)
    for i, (x, y, R, h) in enumerate(((6.55, 4.55, .62, .52), (5.35, 5.05, .48, .40), (6.95, 3.42 + 1.95, .34, .28))): heap(b, (x, y, .02), R, h, key_seed(seed, "h", i), n=36); ctx.hulls.append([(x + R * .9 * math.cos(t), y + R * .9 * math.sin(t), .02) for t in np.arange(8) * math.pi / 4] + [(x, y, h)])
    crust(b, key_seed(seed, "c"), .03, (.04, .20), .05); ctx.hbox(KW, PX - KW, KW, PY - KW, -.14, .034)
    return udone(ctx, module=(PX, PY, 0), clips=tile_clips(x0=0, x1=PX, y0=0, y1=PY, cap=True), pivot="corner of the module, z = 0 on the ground beside the pans", connections=pan_conn(), view=dict(az=-50, eye=2.6, ground_z=0, fill=.72), close=dict(at=(6.0, 4.4, .2), az=-60, pitch=20, dist=3.2), notes="The same pan at harvest: drained, the wet floor combed by the rake, salt drawn into four windrows and three first heaps. Joins the pan with brine on every side. Windrows are up to 0.22 m high and can be stepped over; their collision is a low box.")
CZ, CW_ = .42, 1.0                                    # top and full width of the raised feed channel
def channel(seed, outlet):
    ctx = Ctx(seed); b = ctx.b; L_ = 4.0; r = np.random.default_rng(seed); w = .25; hz = [.21, .21]; bx(b, FL, .004, L_ - .004, .06, CW_ - .06, -.12, .20, GRIT, 3, r=0, grime=.9); gu = (L_ / 2 - .17, L_ / 2 + .17)
    for s, (y0, y1) in enumerate(((0, w), (CW_ - w, CW_))):
        z = 0.
        for j, h in enumerate((.21, .21)):
            x = 0.
            for i, l in enumerate(split_len(L_, .55, 1.05, np.random.default_rng(key_seed(seed, s, j)))):
                for a, c in ([(x, x + l)] if not outlet or j == 0 else [(p, q) for p, q in ((x, min(x + l, gu[0])), (max(x, gu[1]), x + l)) if q - p > .03]): hew(b, (c - a - .006, y1 - y0 - .003, h - .006 + (.06 if j == 0 else 0)), ((a + c) / 2, (y0 + y1) / 2, z + h / 2 - (.03 if j == 0 else 0)), I3, LIME, key_seed(seed, s, j, i, a), r=.017, amp=.005, chips=.022, moss=.12, grime=.6)
                x += l
            z += h
        for a, c in ([(0, L_)] if not outlet else [(0, gu[0]), (gu[1], L_)]): ctx.hbox(a, c, y0, y1, -.05, CZ)
    slab_grid(b, np.array([[(x, y, .300) for y in np.linspace(w - .01, CW_ - w + .01, 4)] for x in np.linspace(-.04, L_ + .04, 9)]), .06, BRINE, 5); ctx.hbox(0, L_, w, CW_ - w, -.05, .30)
    if outlet:
        for s, ye, d in ((0, 0., -1), (1, CW_, 1)):
            ym = ye - d * w / 2; hew(b, (.34 - .004, w + .16, .11), (L_ / 2, ye - d * (w / 2 - .08), .232), I3, LIME, key_seed(seed, "sp", s), r=.02, amp=.004, chips=.02, moss=.2, wet=.5); xs = np.linspace(-.12, .12, 5)
            [tb(b, FL, L_ / 2 + e * .150 - .02, L_ / 2 + e * .150 + .02, ym - .035, ym + .035, .28, .80, TIMBER, key_seed(seed, "po", s, e), "w", checks=0, r=.004) for e in (-1, 1)]; tb(b, FL, L_ / 2 - .21, L_ / 2 + .21, ym - .030, ym + .030, .80, .850, TIMBER, key_seed(seed, "cb", s), checks=1, r=.005)
            lift = .10 if s == 0 else 0.; tb(b, FL, L_ / 2 - .125, L_ / 2 + .125, ym - .011, ym + .011, .288 + lift, .560 + lift, TIMBER, key_seed(seed, "bo", s), checks=0, r=.003); tb(b, FL, L_ / 2 - .022, L_ / 2 + .022, ym - .024, ym - .012, .42 + lift, .97 + lift * .6, TIMBER, key_seed(seed, "st", s), "w", checks=0, r=.003); tb(b, FL, L_ / 2 - .075, L_ / 2 + .075, ym - .033, ym - .003, .965 + lift * .6, 1.0 + lift * .6, TIMBER, key_seed(seed, "gr", s), checks=0, r=.006); ctx.hbox(L_ / 2 - .17, L_ / 2 + .17, ym - .05, ym + .05, .28, 1.0)
        y = np.array([w - .01, .13, 0., -.075, -.10, -.112]); z = np.array([.300, .298, .296, .286, .235, .072]); slab_grid(b, np.array([[(L_ / 2 + x * (1 - .10 * (i > 3)), q, e + .004 * math.sin(x * 40 + i)) for x in xs] for i, (q, e) in enumerate(zip(y, z))])[::-1], .006, BRINE, 7, grime=.1)
    return ctx, L_
def ch_conn(L_): return [("start", (0, CW_ / 2, .30), (-1, 0, 0)), ("end", (L_, CW_ / 2, .30), (1, 0, 0)), ("pan side a", (L_ / 2, 0, KT), (0, -1, 0)), ("pan side b", (L_ / 2, CW_, KT), (0, 1, 0))]
def pan_channel(seed):
    ctx, L_ = channel(seed, False)
    return udone(ctx, module=(L_, 0, 0), clips=tile_clips(x0=0, x1=L_, cap=True), pivot="start of the piece at the lower long edge, z = 0 on the ground; runs along +X, 1.00 m wide", connections=ch_conn(L_), view=dict(az=-50, eye=1.7, ground_z=0, fill=.9), close=dict(at=(1.2, .3, .35), az=-60, pitch=26, dist=1.8), notes="Raised feed channel between two rows of pans: brine stands at 0.30 m, 23 cm above the floor of the pans, so that it can run down into them. Two pieces make the length of one pan. The outside is flush with the kerbs of the pans on both sides.")
def pan_gate(seed):
    ctx, L_ = channel(seed, True)
    return udone(ctx, module=(L_, 0, 0), clips=tile_clips(x0=0, x1=L_, cap=True), pivot="start of the piece at the lower long edge, z = 0 on the ground; runs along +X, 1.00 m wide", connections=ch_conn(L_), view=dict(az=-50, eye=1.7, ground_z=0, fill=.9), close=dict(at=(2.0, 0., .50), az=-60, pitch=18, dist=1.7), notes="Feed channel with a wooden slide on each side. The slide towards -Y is drawn up and a thin run of brine falls into the pan; the slide towards +Y is shut. The run falls 11 cm out from the channel, so the piece needs a pan or a basin there. The slides are part of the piece.")

SB, SD, SZ, SP = 4.0, 6.0, 2.90, math.radians(25)      # bay, depth, eave, pitch
RZ = SZ + SD / 2 * math.tan(SP)                        # undersides of the rafters meet here
def shed_roof(b, ctx, L_, seed, raf, over): gable_roof(b, ctx, (0, SD / 2, RZ), (1, 0, 0), L_, SD / 2, SP, seed, cover=("clay", "clay"), rafters=raf, rh=.12, over=over, ox=.42, barge=None, cap="lead", moss=.3)
def salt_shed(seed):
    ctx = Ctx(seed); b = ctx.b; xm = SB / 2; shed_roof(b, ctx, SB, key_seed(seed, "rf"), (.333, 1.0, 1.667, 2.333, 3.0, 3.667), (.04, .04)); tn = math.tan(SP)
    for y, z in ((.16, SZ + .16 * tn), (SD - .22, SZ + .22 * tn), (SD / 2, RZ), (SD / 4 + .05, SZ + (SD / 4 + .05) * tn), (SD * 3 / 4 - .05, SZ + (SD / 4 + .05) * tn)): tb(b, FL, -.04, SB + .04, y - .07, y + .07, z - .17 - (.02 if y == SD / 2 else 0), z - .012 - (.03 if y == SD / 2 else 0), TIMBER, key_seed(seed, "pl", y), checks=2)
    yp = .16; hew(b, (.46, .46, .62), (xm, yp, .05), I3, LIME, key_seed(seed, "ft"), r=.03, amp=.007, chips=.03, moss=.3); post(b, ctx, xm, yp, .36, SZ - .10, .20, key_seed(seed, "po"), hull=False); ctx.hbox(xm - .23, xm + .23, yp - .23, yp + .23, -.2, .36); ctx.hbox(xm - .10, xm + .10, yp - .10, yp + .10, .36, SZ)
    zt = SZ - .10; tb(b, FL, xm - .09, xm + .09, .04, SD - .10, zt - .22, zt, TIMBER, key_seed(seed, "tie"), "v", checks=3); ts(b, (xm, SD / 2, zt), (xm, SD / 2, RZ - .19), .15, .15, TIMBER, key_seed(seed, "kp"), checks=1); ctx.hbox(xm - .09, xm + .09, .04, SD - .10, zt - .22, zt)
    n = V(0, 0, 0)
    for s, y0 in ((1, .16), (-1, SD - .16)): p0, p1 = V(xm, y0 + s * .10, zt + .02), V(xm, SD / 2 - s * .06, RZ - .33); ts(b, p0, p1, .13, .16, TIMBER, key_seed(seed, "pr", s), checks=2); m = p0 + (p1 - p0) * .56; ts(b, (xm, SD / 2 - s * .07, zt + .24), m - V(0, 0, .07), .10, .10, TIMBER, key_seed(seed, "st", s), checks=1)
    knee(b, (xm, yp + .10, zt - .22), (0, 1, 0), .62, key_seed(seed, "k"), .09); [knee(b, (xm + e * .10, yp, SZ - .09), (e, 0, 0), .62, key_seed(seed, "kx", e), .09) for e in (-1, 1)]
    hs = [.34, .31, .33, .30, .32, .30, .33, .29, .17]; yb = SD - .44; z1 = sum(hs)
    for i, f in enumerate((frame((0, yb, 0), (0, -1, 0)), frame((SB, SD, 0), (0, 1, 0)))): coursed(b, f, 0, SB, [.30] + hs, .45, .95, key_seed(seed, "bw", i), -.30, periodic=True, depth=.19, spacing=.12, moss=.2 if i else .06)
    bx(b, FL, .004, SB - .004, yb + .12, SD - .12, -.30, z1 + .005, GRIT, 7, r=0, grime=.9); ctx.hbox(0, SB, yb, SD, -.30, z1)
    street_lantern(b, (xm, 1.9, zt - .22 - .10), .15, .46, key_seed(seed, "lan")); rod(b, (xm, 1.9, zt - .23), (xm, 1.9, zt - .30), .006, IRON, 5, 8)
    return udone(ctx, module=(SB, 0, 0), clips=tile_clips(x0=0, x1=SB, cap=True), pivot="front corner of the bay on the ground; the open front looks to -Y (Unreal: +Y)", connections=[("bay start", (0, 0, 0), (-1, 0, 0)), ("bay end", (SB, 0, 0), (1, 0, 0)), ("bay start, back corner", (0, SD, 0), (-1, 0, 0)), ("salt heap", (xm, 3.3, 0), (0, 0, 1))], view=dict(az=-60, eye=1.7, ground_z=0, fill=1.0), close=dict(at=(xm, .3, 2.7), az=-55, pitch=-8, dist=3.6), notes="One bay of the open salt shed: clay-tile roof on a king-post truss in the middle of the bay, one timber post on a stone foot in front, stone wall behind, lantern. Bays butt every 4 m; close both ends with the end wall. Clear height under the tie beam 2.58 m.")
def salt_end(seed):
    """Stone gable wall, the same seen from both sides, so that one piece closes either end."""
    ctx = Ctx(seed); b = ctx.b; t = .44; tn = math.tan(SP); hs = [.30, .34, .31, .33, .30, .32, .30, .33, .29, .32, .30, .31, .29, .30, .28]; shed_roof(b, ctx, t, key_seed(seed, "rf"), (), (.04, .20))
    def cl(p, w=SD):
        for n, d in ((V(-math.sin(SP), math.cos(SP))[:2], None), (V(math.sin(SP), math.cos(SP))[:2], None)): n = np.array(n); q = np.array([w / 2, SZ + w / 2 * tn + .120]); p = clip_poly(p, n, n @ q) if p is not None else None          # up to the underside of the roof boards
        return p
    for i, f in enumerate((frame((t, 0, 0), (1, 0, 0)), frame((.048, SD, 0), (-1, 0, 0)))): st = courses(SD, hs, .45, .95, key_seed(seed, "g", i), 0, -.30, False, 0.); wall_face(b, f, st, depth=.20, joint=.012, rr=.022, dome=.016, spacing=.12, amp=.007, chips=.018, moss=.18, clip=cl)
    prism(b, ccw([(.12, -.30), (SD - .12, -.30), (SD - .12, SZ + .13), (SD / 2, RZ + .06), (.12, SZ + .13)]), (V(t - .12, 0, 0), XR), t - .24, GRIT, 5, grime=.9)
    for i, f in enumerate((frame((0, 0, 0), (0, -1, 0)), frame((t, SD, 0), (0, 1, 0)))): coursed(b, f, .012, t - .024, [.30] + [.33] * 8 + [.38], .9, 1.2, key_seed(seed, "e", i), -.30, depth=.13, spacing=.12, moss=.2)
    for s in (-1, 1): dn = V(0, s * math.cos(SP), -math.sin(SP)); n = V(0, s * math.sin(SP), math.cos(SP)); q = V(t + .19, SD / 2, RZ + .12 / math.cos(SP)); ts(b, q - n * .055, q + dn * ((SD / 2 + .42) / math.cos(SP) + .02) - n * .055, .024, .18, TIMBER, key_seed(seed, "bg", s), up=n, checks=1, step=.8, r=.003)
    ctx.hulls.append([(x, y, z) for x in (0, t) for y, z in ((0, -.30), (SD, -.30), (SD, SZ + .12), (SD / 2, RZ + .12), (0, SZ + .12))])
    return udone(ctx, module=None, clips=tile_clips(x0=0, cap=True), pivot="front corner on the joint to the last bay, on the ground; outside to +X", connections=[("shed", (0, 0, 0), (-1, 0, 0)), ("shed back corner", (0, SD, 0), (-1, 0, 0))], view=dict(az=-40, eye=1.7, ground_z=0, fill=1.0), close=dict(at=(.44, 3., 3.9), az=-20, pitch=0, dist=3.4), notes="Gable wall of the salt shed with its roof edge. Front and back halves have the same outline: at the other end of the shed turn the piece by 180 degrees and set it on the point 'shed back corner'.")
def salt_heap(seed):
    ctx = Ctx(seed); b = ctx.b; heap(b, (0, 0, 0), 1.75, 1.55, key_seed(seed, "h"), n=72); heap(b, (1.35, -.95, 0), .72, .46, key_seed(seed, "h2"), n=40); r = np.random.default_rng(seed)
    for i in range(26): a, q = r.uniform(0, 6.283), r.uniform(1.72, 2.15); s = r.uniform(.03, .075); heap(b, (q * math.cos(a), q * math.sin(a), 0), s, s * .8, key_seed(seed, "c", i), n=10)
    p0, p1 = V(-1.62, -1.50, .055), V(-.52, -.46, 1.02); d = unit(p1 - p0); u = unit(V(0, 0, 1) - d * d[2]); ts(b, p0, p1, .24, .035, BLEACH, 5, up=u, checks=2); [ts(b, p0 + d * q + u * .03 - np.cross(d, u) * .11, p0 + d * q + u * .03 + np.cross(d, u) * .11, .035, .022, TIMBER, key_seed(seed, "cl", q), checks=0) for q in np.arange(.25, 1.35, .28)]
    ctx.hulls.append([(q * math.cos(t), q * math.sin(t), z) for q, z in ((1.72, 0), (1.0, .66), (.12, 1.52)) for t in np.arange(10) * 2 * math.pi / 10]); ctx.hulls.append([(1.35 + .66 * math.cos(t), -.95 + .66 * math.sin(t), 0) for t in np.arange(8) * math.pi / 4] + [(1.35, -.95, .44)]); ctx.hulls.append(bar_hull(p0, p1, .24, .05))
    return udone(ctx, module=None, pivot="middle of the large heap on the ground", connections=[("ground", (0, 0, 0), (0, 0, -1))], view=dict(az=-60, eye=1.6, ground_z=0, fill=1.0), close=dict(at=(-.6, -.8, .6), az=-110, pitch=14, dist=2.4), notes="Heap of drained sea salt, 3.5 m wide and 1.55 m high, with a smaller one beside it and a barrow plank. Fits one bay of the salt shed or stands beside the pans. Grey-white, not snow-white, so that it does not burn out in the low sun.")
def rake(b, p, d, up, seed, L_=2.7):
    """Wooden salt rake: ash handle and a wide head board."""
    p, d = A(p, float), unit(d); rod(b, p, p + d * L_, .016, BLEACH, seed, 10); s = unit(np.cross(up, d)); ts(b, p - s * .42 + d * .012, p + s * .42 + d * .012, .13, .022, BLEACH, seed + 1, up=np.cross(d, s), checks=1, r=.004); [ts(b, p + s * e * .20 + d * .05, p + s * e * .015 + d * .34, .018, .018, BLEACH, seed + 2, checks=0) for e in (-1, 1)]
def salt_tools(seed):
    ctx = Ctx(seed); b = ctx.b
    for s in (-1, 1): ts(b, (s * .85, 0, .02), (s * .85, .10, 1.62), .075, .075, TIMBER, key_seed(seed, "p", s), checks=1); ts(b, (s * .85, .62, .02), (s * .85, .12, 1.40), .065, .065, TIMBER, key_seed(seed, "q", s), checks=1); ts(b, (s * .85, .02, .32), (s * .85, .50, .32), .05, .06, TIMBER, key_seed(seed, "r", s), checks=0)
    y = lambda z: .10 * (z - .02) / 1.60; [ts(b, (-1.02, y(z) - .055, z), (1.02, y(z) - .055, z), .035, .10, TIMBER, key_seed(seed, "rail", z), checks=2) for z in (1.42, .62)]; pegs = [-.62, -.42, -.14, .06, .34, .54]; [rod(b, (x, y(1.42) - .06, 1.44), (x, y(1.42) - .19, 1.475), .011, BLEACH, 5, 8) for x in pegs]
    for i, (x, tl) in enumerate(((-.52, .02), (-.04, -.02))): f = V(x + tl, -.48, .070); u = V(x, y(1.42) - .098, 1.44); rake(b, f, unit(u - f), V(0, -1, .25), key_seed(seed, "rk", i), 2.55 - .2 * i)
    f = V(.44, -.42, .03); u = V(.44, y(1.42) - .100, 1.40); d = unit(u - f); rod(b, f + d * .30, f + d * 1.62, .017, BLEACH, 11, 10); ts(b, f + d * 1.62 + V(-.07, 0, 0), f + d * 1.62 + V(.07, 0, 0), .034, .034, BLEACH, 12, checks=0, r=.008); sn = unit(np.cross(V(1, 0, 0), d)); G = np.array([[f + d * q + V(1, 0, 0) * x * (1 - .25 * (q < .03)) - sn * .030 * (1 - (x / .13) ** 2) * (1 if q > .02 else .6) for x in np.linspace(-.13, .13, 7)] for q in (0, .02, .12, .24, .36)]); slab_grid(b, G, .012, BLEACH, 13, grime=.4, swap=True)
    basket(b, (.98, -.52, .012), .20, .20, .34, key_seed(seed, "b")); heap(b, (.98, -.52, .22), .215, .13, key_seed(seed, "bs"), n=26); ctx.hbox(-1.04, 1.04, -.12, .16, .30, 1.62); [ctx.hbox(s * .85 - .05, s * .85 + .05, -.04, .66, 0, 1.40) for s in (-1, 1)]; ctx.hulls.append([(.98 + .25 * math.cos(t), -.52 + .25 * math.sin(t), z) for t in np.arange(8) * math.pi / 4 for z in (.0, .36)]); ctx.hbox(-.96, .60, -.54, -.10, 0, .60)
    return udone(ctx, module=None, pivot="on the ground in the middle of the rack; tools lean on the side towards -Y (Unreal: +Y)", connections=[("back", (0, .66, 0), (0, 1, 0))], view=dict(az=-65, eye=1.6, ground_z=0, fill=1.0), close=dict(at=(.3, -.3, .5), az=-70, pitch=12, dist=2.0), notes="Timber rack with two wide wooden rakes, a wooden shovel and a willow basket of salt. No iron parts touch the salt: iron would rust and stain it. Tools and basket are part of the piece.")
