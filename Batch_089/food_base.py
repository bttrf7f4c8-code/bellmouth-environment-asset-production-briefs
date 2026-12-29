"""Shared parts of the second market set (ORRA-0861 to 0880, ORRA-1361 to 1380): cloths with straight stripes, crates, piles of fruit, ice and fish, herbs, fruit strings, cheeses, price pictures, covers, umbrella, wicker."""
from trade_base import *
import orra_market as om
CAT = "Markets and food supplies"
MV = dict(az=-118, eye=1.45, fill=.74)
TABLE = "centre of the underside; the front is on -Y (Unreal: +Y)"

# ------------------------------------------------------------------ materials first made for the shopfronts (Batch_029)
def tex_stripe_yellow(out, n=1024):
    """Broad ochre-yellow and natural stripes, sun-bleached, stripes along U, two pairs on 1 m."""
    w, lo, mid, fine = canvas(n, 1941); v = (np.arange(n)[:, None] / n * 4 + mid * .008) % 1; k = sstep(.245, .262, v) * sstep(.755, .738, v); a = ramp(np.clip(.55 + .3 * lo + .2 * mid, 0, 1), [(0, (.56, .52, .43)), (1, (.78, .75, .67))]); y = ramp(np.clip(.5 + .38 * lo + .25 * mid, 0, 1), [(0, (.520, .335, .085)), (.5, (.660, .455, .145)), (1, (.770, .600, .290))])
    st = sstep(.20, .55, fbm(n, 5, 5, 5, 1945)); rgb = mix(mix(a, y, np.broadcast_to(k, (n, n))), col(.40, .32, .21), st * .28); finish(out, "ClothStripedYellow", 1., rgb * (.90 + .12 * w)[..., None], w * .22 + mid * .2, .90 + .04 * fine, ao_px=(2, 4))
def tex_ice(out, n=1024):
    """Bed of crushed ice, wet, 0.5 m: splinters with sharp edges, pale all through, no dark joints."""
    d1, d2, cid = worley(n, 30, 1951); e1, e2, cid2 = worley(n, 74, 1952); lo, fine = fbm(n, 4, 4, 4, 1953), fbm(n, 160, 160, 2, 1954); g = sstep(.0, .09, d2 - d1); h = sstep(.0, .12, e2 - e1); t = np.clip(.34 + .40 * cid + .20 * cid2 + .10 * lo + .05 * fine, 0, 1)
    rgb = mix(col(.60, .69, .72) * np.ones((n, n, 3), np.float32), ramp(t, [(0, (.64, .73, .76)), (.5, (.78, .84, .85)), (1, (.92, .94, .94))]), g * .7 + .3 * h); finish(out, "CrushedIce", .5, rgb, g * (.5 + 1.3 * cid) * (1 - .5 * d1) + h * (.25 + .4 * cid2), .10 + .16 * cid2 + .06 * (1 - g), ao_px=(1, 3))
YELLOW = register_material("M_BM_ClothStripedYellow", 1., tex_stripe_yellow); ICE = register_material("M_BM_CrushedIce", .5, tex_ice)
SMOKED = tint_instance(FISHM, "Smoked", (1.35, 1.0, .52), False)                               # herring gold from the smoke
LENTIL = tint_instance(GRAIN, "Red", (1.05, .52, .36), False); PEAS = tint_instance(GRAIN, "Green", (.62, .92, .52), False)

# ------------------------------------------------------------------ cloth
def cloth(b, G, mat, seed, t=.0032, up=Z, vo=0., grime=.3):
    """Sheet through the grid G[i across, j down]; its front looks to `up`. Stripes hang straight down: V is measured along the upper edge, U down the cloth. In a gore (one edge much shorter) the stripes run parallel to its middle line."""
    G = A(G, float); n = np.cross(G[1:, :-1] - G[:-1, :-1], G[:-1, 1:] - G[:-1, :-1]).reshape(-1, 3).sum(0); T_ = TILE_M[mat]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G[:, 0], axis=0), axis=1))]; d = np.concatenate([np.zeros((len(G), 1)), np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=-1), 1)], 1); S = np.concatenate([np.zeros((1, G.shape[1])), np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=-1), 0)]); S = S + (S[-1].max() - S[-1]) / 2 if S[-1].max() > 1.5 * S[-1].min() else np.broadcast_to(s[:, None], d.shape); uv = np.stack([d, S], -1) / T_ + A([0, vo])
    if n @ A(up, float) < 0: G, uv = G[::-1], uv[::-1]
    slab_grid(b, G, t, mat, seed, grime=grime); m = 2 * (G.shape[0] - 1) * (G.shape[1] - 1); F = b.F[-1][:m] - b.F[-1].min(); b.U[-1][:m] = np.concatenate([uv.reshape(-1, 2)] * 2)[F]; return b
def valance(b, E, h, mat, seed, out=-Y, scal=.24, amp=.045, wave=.010, nv=5, step=.03, off=.003, vo=0.):
    """Hanging edge with scallops below the line of points E; its stripes continue those of the cloth above."""
    E = A(E, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(E, axis=0), axis=1))]; q = np.linspace(0, s[-1], max(9, int(s[-1] / step))); P = np.stack([np.interp(q, s, E[:, k]) for k in range(3)], 1); m = max(1, round(s[-1] / scal)); hh = h - amp + amp * np.abs(np.sin(q / s[-1] * m * np.pi)) ** .7; o = unit(out)
    G = np.stack([P + o * (off + wave * np.sin(q * 17 + seed % 7) * v ** 1.3 + .004 * np.sin(q * 41) * v)[:, None] - Z * (hh * v - .003)[:, None] for v in np.linspace(0, 1, nv)], 1); return cloth(b, G, mat, seed, up=o, vo=vo)
def roof_cloth(b, P0, P1, mat, seed, nx, nv=9, sag=.03, bays=1, wave=.004, vo=0., t=.0034, up=Z):
    """Cloth from the line P0 = (a, b) down to P1 = (a, b), sagging between `bays` supports. Returns its lower edge."""
    a0, a1, b0, b1 = (A(q, float) for q in (*P0, *P1)); u = np.linspace(0, 1, nx); v = np.linspace(0, 1, nv); G = np.zeros((nx, nv, 3))
    for i, x in enumerate(u): k = np.sin(np.pi * ((x * bays) % 1 if x < 1 else 1.)) ** .8 if bays > 1 else 1 - .6 * abs(2 * x - 1) ** 6; G[i] = (a0 + (a1 - a0) * x) * (1 - v)[:, None] + (b0 + (b1 - b0) * x) * v[:, None] - Z * (sag * k * np.sin(v * np.pi) + wave * np.sin(x * 23 + 2.2 * v) * np.sin(v * np.pi))[:, None]
    cloth(b, G, mat, seed, t, up, vo); return G[:, -1]
def cover(b, hx, hy, top, z1, seed, mat, r=.05, t=.0035, amp=.022, nf=9, nx=61, ny=45, flare=.05, hem=.02):
    """Cover thrown over a load: top(x, y) = height inside the rectangle hx x hy; the sides fall to z1 with folds that open downwards."""
    zm = float(np.mean([top(x, y) for x in (-hx, hx) for y in (-hy, hy)])); S = zm - z1 + r * (np.pi / 2 - 1); ex, ey = hx - r, hy - r; dn = lambda h, e, n: np.r_[-e - S * np.linspace(1, 0, n)[:-1] ** 1.2, np.linspace(-e, e, h), e + S * np.linspace(0, 1, n)[1:] ** 1.2]; m = 12; u, v = dn(nx - 2 * m + 2, ex, m), dn(ny - 2 * m + 2, ey, m); U_, V_ = np.meshgrid(u, v, indexing="ij"); dx, dy = np.maximum(np.abs(U_) - ex, 0), np.maximum(np.abs(V_) - ey, 0); d = np.maximum(dx, dy); c = np.minimum(dx, dy)
    sx, sy = np.sign(U_), np.sign(V_); side = dx >= dy; q = np.clip(d / r, 0, np.pi / 2); o = r * np.sin(q); f = r * (1 - np.cos(q)) + np.maximum(d - r * np.pi / 2, 0); k = np.clip(f / max(zm - z1, .05), 0, 1); per = np.where(side, V_, U_); L = np.where(side, hy, hx)
    wv = amp * k ** .8 * np.sin(per / L * np.pi * nf / 2 * np.where(side, hy / hx, 1.) ** .5 + seed % 7) + flare * k; kc = np.clip(c / np.maximum(d, 1e-9), 0, 1); n1 = o + np.where(d > 0, wv, 0) * (1 - .3 * kc); n2 = np.where(d > 0, (r * np.sin(np.clip(c / r, 0, np.pi / 2)) + .16 * S * k * kc ** 2), 0)          # corners: the surplus cloth stands out as an ear
    X_ = np.clip(U_, -ex, ex) + sx * np.where(side, n1, n2); Y_ = np.clip(V_, -ey, ey) + sy * np.where(side, n2, n1); H = np.vectorize(top)(np.clip(X_, -hx, hx), np.clip(Y_, -hy, hy)); Z_ = H - f * (H - z1) / np.maximum(zm - z1, .05) + t / 2 + .004 * noise3(np.stack([X_ * 9, Y_ * 9, 0 * X_ + seed % 50], -1).reshape(-1, 3), 5).reshape(X_.shape) + hem * k ** 4 * np.sin(per * 9 + seed % 5)
    G = np.stack([X_, Y_, Z_], -1); cloth(b, G, mat, seed, t); return G
def on_cloth(G, k, axis=0, off=.007):
    """Line of points that lies on the cover G along column (axis 0) or row (axis 1) k, for a rope pulled over it."""
    n = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); n /= np.maximum(np.linalg.norm(n, axis=-1), 1e-9)[..., None]; return (G + n * off)[k] if axis == 0 else (G + n * off)[:, k]
def over(b, x0, x1, P, mat, seed, wave=.010, nx=None, t=.0032, up=-Y, free=.10, vo=0.):
    """Cloth laid over an edge: P = its section [(y, z), ...] from the inner end to the hanging end, which waves over the last `free` metres."""
    P = A(P, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; m = max(8, int(s[-1] / .022)); q = np.linspace(0, s[-1], m); Q = np.stack([np.interp(q, s, P[:, k]) for k in (0, 1)], 1); T_ = np.gradient(Q, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; N = np.stack([T_[:, 1], -T_[:, 0]], 1); N *= np.sign(N[-1] @ A(up, float)[1:] or 1); k = np.clip((q - s[-1] + free) / free, 0, 1) ** 1.2
    xs = np.linspace(x0, x1, nx or max(9, int((x1 - x0) / .022))); G = A([[(x, *(Q[j] + N[j] * wave * k[j] * (1 + math.sin(x * 38 + seed % 7)))) for j in range(m)] for x in xs]); return cloth(b, G, mat, seed, t, up, vo)
def umbrella(b, c, R, H, seed, mats, n=8, sag=.05, pole=None, tilt=0., yaw=0.):
    """Market umbrella: c = top of the pole, n ribs, panels of the materials `mats` in turn, a short hanging edge, ribs and struts below. The pole stands in the direction of the tilt."""
    q = PBuf(); a = np.arange(n) * 2 * np.pi / n; e = lambda t: A([math.cos(t), math.sin(t), 0]); rib = lambda t, s: e(t) * R * s - Z * H * (1.25 * s ** 1.6 - .25 * s)
    for i in range(n):
        w = 2 * np.pi / n; G = np.zeros((7, 9, 3))
        for j, x in enumerate(np.linspace(0, 1, 7)):
            for k, s in enumerate(np.linspace(.03, 1, 9)): p = rib(a[i], s) * (1 - x) + rib(a[i] + w, s) * x; G[j, k] = p - Z * sag * s * 4 * x * (1 - x) * (.35 + .65 * s) + Z * .010
        cloth(q, G, mats[i % len(mats)], key_seed(seed, i), .0030); edge = G[:, -1]; valance(q, edge, .085, mats[i % len(mats)], key_seed(seed, "v", i), e(a[i] + w / 2), 99, .030, .004, 4, .05)
        P = A([rib(a[i], s) for s in np.linspace(.02, 1.012, 10)]); tube(q, P, .0050, OILED, 6, key_seed(seed, "r", i)); rod(q, rib(a[i], .50) - Z * .003, (e(a[i]) * .026 - Z * H * 1.55), .0038, IRON, key_seed(seed, "s", i), 6)
    rnd(q, [(0, -H * 1.62), (.028, -H * 1.62), (.030, -H * 1.50), (.020, -H * 1.46), (0, -H * 1.46)], (0, 0, 0), BRASS, seed, 16); rnd(q, [(0, -.03), (.034, -.03), (.036, .012), (.020, .024), (.012, .045), (.018, .062), (.010, .082), (0, .086)], (0, 0, 0), OILED, seed + 1, 16)
    if pole: rod(q, (0, 0, .0), (0, 0, -pole), .0150, OILED, seed + 2, 12)
    return b.merge(q.xform(rot("z", yaw) @ rot("y", tilt), A(c, float)))

# ------------------------------------------------------------------ crates and fruit
_fruit, _PROF, FAR = om.fruit, om.PROF, [False]
def _coarse(P, m):
    """The same outline with m points: cut round at the corners first, then divided evenly by length and bend."""
    P = A(P, float); Q = P
    for _ in range(2): Q = np.vstack([Q[:1], np.stack([Q[:-1] * .75 + Q[1:] * .25, Q[:-1] * .25 + Q[1:] * .75], 1).reshape(-1, 2)[1:-1], Q[-1:]])
    d = np.diff(Q, axis=0); l = np.linalg.norm(d, axis=1); a = np.unwrap(np.arctan2(d[:, 1], d[:, 0])); w = l / l.sum() + .9 * np.r_[0, np.abs(np.diff(a))] / np.abs(np.diff(a)).sum(); s = np.r_[0, np.cumsum(w)]; q = np.linspace(0, s[-1], m)
    return [tuple(v) for v in np.stack([np.interp(q, s, Q[:, 0]), np.interp(q, s, Q[:, 1])], 1)]
COARSE = {k: v if k in ("slice", "carrot", "pepper") else _coarse(v, 8 if k in ("apple", "pear", "onion", "beet", "garlic") else 7) for k, v in _PROF.items()}
def gourd(b, c, r, seed, axis=(0, 0, 1)):
    """Ribbed squash: eight ribs with the green streaks of the skin in the furrows, always with its stalk; c = its middle."""
    g = np.random.default_rng(seed); P = A(_PROF["squash"], float) * r; z0, z1 = P[:, 1].min(), P[:, 1].max(); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; s_ /= s_[-1]; k = om.FOOD.index("squash"); cu, cv = (k % 8) / 8, 1 - (k // 8) * .5; q = PBuf()
    lathe(q, P, n=32, mat=FOODM, seed=seed, closed=False, grime=.15, rfn=lambda t, rr: rr * (1.02 - .17 * (1 - np.abs(np.sin(t * 4))) ** 1.4))
    def uv(Q):
        f = np.where(np.hypot(Q[..., 0], Q[..., 1]) > .02 * r, np.abs(np.sin(np.arctan2(Q[..., 1], Q[..., 0]) * 4)), np.nan); f = np.where(np.isnan(f), np.nanmean(f, 1)[:, None], f); j = np.abs(Q[..., 2:] - P[:, 1]).argmin(-1)
        return np.stack([cu + (.19 + .17 * f) / 8, cv - .485 + .47 * s_[j]], -1)
    om._lathe_uv(q, uv); o = g.uniform(-9, 9, 3); q.deform(lambda V: V * (1 + .05 * noise3(V / r * .7 + o, seed % 53))[:, None])
    t = P[-1, 1]; tube(q, [(0, 0, t - r * .10), (.02 * r, 0, t + r * .14), (r * .13, 0, t + r * .30)], [.13 * r, .085 * r, .11 * r], TIMBER, 7, seed); q.deform(lambda V: V - A([0, 0, (z0 + z1) / 2])); return b.merge(q.xform(basis(unit(axis)) @ rot("z", g.uniform(0, 6.28)), A(c, float)))
def fruit(b, c, r, kind, seed, axis=(0, 0, 1), n=12, stem=True, squash=1., mid=True, fine=False):
    """orra_market.fruit; inside a function marked @many with a coarser outline and with a stalk on every third fruit only."""
    if kind == "squash": return gourd(b, c, r, seed, axis)
    if not FAR[0]: return _fruit(b, c, r, kind, seed, axis, n, stem, squash, mid, fine)
    om.PROF = COARSE
    try: return _fruit(b, c, r, kind, seed, axis, n + 1, stem and seed % 3 == 0, squash, mid, fine)
    finally: om.PROF = _PROF
def many(detail):
    """Like lean(), for stands with hundreds of pieces of fruit."""
    def deco(fn):
        inner = lean(detail)(fn)
        def build(seed, **k):
            FAR[0] = True
            try: return inner(seed, **k)
            finally: FAR[0] = False
        build.__name__ = fn.__name__; return build
    return deco
PB = {**PK, "step": (.30, .09, .09)}                                                          # box boards
def crate(b, c, L, W, H, seed, n=2, mat=PINE, R=None, t=.012, gap=.010, floor=4):
    """Slatted crate, open on top; c = middle of its underside. The goods lie on the floor boards, 22 mm above c."""
    q = PBuf(); w = (H - gap * (n - 1)) / n; s = lambda *k: key_seed(seed, *k)
    for k in range(n):
        z = k * (w + gap) + w / 2; [beam(q, (-L / 2, e * (W / 2 - t / 2), z), (L / 2, e * (W / 2 - t / 2), z), t, w, mat, s("a", k, e), **PB) for e in (-1, 1)]; [beam(q, (e * (L / 2 - t / 2), -W / 2 + t, z), (e * (L / 2 - t / 2), W / 2 - t, z), t, w, mat, s("b", k, e), **PB) for e in (-1, 1)]
    f = (W - 2 * t) / floor; [beam(q, (-L / 2 + t, -W / 2 + t + (i + .5) * f, .016), (L / 2 - t, -W / 2 + t + (i + .5) * f, .016), f - .0004, .012, mat, s("f", i), **PB) for i in range(floor)]
    [beam(q, (e * (L / 2 - t - .013), g * (W / 2 - t - .013), .022), (e * (L / 2 - t - .013), g * (W / 2 - t - .013), H - .003), .026, .026, mat, s("p", e, g), up=X, **PB) for e in (-1, 1) for g in (-1, 1)]
    P = [(x, g * W / 2, k * (w + gap) + w / 2) for g in (-1, 1) for k in range(n) for x in (-L / 2 + .026, L / 2 - .026)]; [nails(q, [p for p in P if p[1] * g > 0], Y * g, .0032, seed, IRON) for g in (-1, 1)]
    return b.merge(q.xform(np.eye(3) if R is None else R, A(c, float)))
SHAPE = dict(pear=1.27, potato=1.27, onion=1.2, plum=1.04, fig=1.2, garlic=1.32)                   # half length of a fruit in radii, for the check against the box
def pile(b, seed, inside, box, n, kinds, z0, zmax=9., cone=0., c=(0, 0), tries=70, squeeze=.95, nseg=10, R=None, t=(0, 0, 0), stem=True, lie=.5):
    """Lets n fruits drop one after the other into the lowest free place. inside(x, y, r) keeps them clear of the box, z0 = floor (height or function of x and y), kinds = [(kind, r, weight)],
    cone > 0 heaps them round c. Flat fruit (apple, squash) counts as a flattened ball. Returns the balls."""
    g = np.random.default_rng(seed); w = A([k[2] for k in kinds], float); w /= w.sum(); B = np.zeros((0, 4)); q = PBuf(); out = []
    for i in range(n):
        kd, r0, _ = kinds[g.choice(len(kinds), p=w)]; r = r0 * g.uniform(.92, 1.06); fl = min(1., np.ptp([v[1] for v in _PROF.get(KINDS(kd), ((0, 0), (0, 2)))]) * .5); P = np.stack([g.uniform(box[0], box[1], tries), g.uniform(box[2], box[3], tries)], 1); P = P[[bool(inside(x, y, r * SHAPE.get(KINDS(kd), 1.04))) for x, y in P]]
        if not len(P): continue
        z = np.full(len(P), z0 + r * fl) if not callable(z0) else A([max(z0(x + r * .7 * e, y + r * .7 * f) for e, f in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))) + r * fl for x, y in P])
        if len(B): d = np.hypot(P[:, None, 0] - B[None, :, 0], P[:, None, 1] - B[None, :, 1]); rr = (r + B[None, :, 3]) * squeeze; z = np.maximum(z, np.where(d < rr, B[None, :, 2] + fl * np.sqrt(np.maximum(rr ** 2 - d ** 2, 0)), -9).max(1))
        cost = z + cone * np.hypot(P[:, 0] - c[0], P[:, 1] - c[1]); k = int(np.argmin(np.where(z + r < zmax, cost, 99)))
        if z[k] + r >= zmax: continue
        p = (*P[k], z[k]); B = np.vstack([B, [*p, r]]); ax = unit([g.normal(0, 1), g.normal(0, 1), g.normal(0, .25)]) if g.random() < lie and SHAPE.get(KINDS(kd), 1) > 1.1 else unit([g.normal(0, .45), g.normal(0, .45), 1.]); fruit(q, p, r, kd, key_seed(seed, i), ax, nseg, stem); out.append((kd, *p, r))
    b.merge(q.xform(np.eye(3) if R is None else R, A(t, float))); return out
def KINDS(k): return {"fig": "fig", "beet": "plum", "turnip": "plum"}.get(k, k)
def in_rect(x0, x1, y0, y1, post=0.):
    """Inside of a box; post = side of the square posts in its four corners."""
    a, c, xm, ym = (x1 - x0) / 2, (y1 - y0) / 2, (x0 + x1) / 2, (y0 + y1) / 2; return lambda x, y, r: abs(x - xm) <= a - r and abs(y - ym) <= c - r and (not post or math.hypot(max(a - post - abs(x - xm), 0), max(c - post - abs(y - ym), 0)) >= r)
def in_oval(a, c, x0=0., y0=0.): return lambda x, y, r: ((x - x0) / max(a - r, .001)) ** 2 + ((y - y0) / max(c - r, .001)) ** 2 <= 1.
def straw_bed(b, x0, x1, y0, y1, z, h, seed, mat=STRAW, step=.045, fn=None):
    """Bumpy closed cushion; its upper side lies about h above z. fn(x, y) adds to the height."""
    nu, nv = max(4, int((x1 - x0) / step)), max(4, int((y1 - y0) / step)); U_, V_ = np.meshgrid(np.linspace(x0, x1, nu), np.linspace(y0, y1, nv), indexing="ij"); e = np.clip(np.minimum(np.minimum(U_ - x0, x1 - U_), np.minimum(V_ - y0, y1 - V_)) / .04, 0, 1); H = h * (.70 + .30 * e) + .10 * h * noise3(np.stack([U_ * 14, V_ * 14, 0 * U_ + seed % 31], -1).reshape(-1, 3), 3).reshape(U_.shape); H = H + (np.vectorize(fn)(U_, V_) if fn else 0); T_ = H
    m = nu * nv; I = np.arange(m).reshape(nu, nv); V = np.vstack([np.stack([U_, V_, z + T_], -1).reshape(-1, 3), np.stack([U_, V_, 0 * U_ + z], -1).reshape(-1, 3)]); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); q = np.r_[I[:-1, 0], I[-1, :-1], I[:0:-1, -1], I[0, :0:-1]]; k = np.roll(q, -1); S = np.stack([q + m, k + m, k, q], 1); uv = V[:, :2] / TILE_M[mat]; s = np.r_[0, np.cumsum(np.linalg.norm(V[k, :2] - V[q, :2], axis=1))]; zz = V[:, 2]; Us = np.stack([np.c_[s[:-1], zz[q + m]], np.c_[s[1:], zz[k + m]], np.c_[s[1:], zz[k]], np.c_[s[:-1], zz[q]]], 1) / TILE_M[mat]
    b.add(V, np.vstack([F, F[:, ::-1] + m, S]), np.concatenate([uv[F], uv[F[:, ::-1]], Us]), vcol(V, seed, .3), mat); us, vs = np.linspace(x0, x1, nu), np.linspace(y0, y1, nv); return lambda x, y: z + float(np.interp(y, vs, [np.interp(x, us, T_[:, j]) for j in range(nv)]))
def punnet(b, c, w, h, seed, yaw=0., mat=PINE):
    """Little square basket of split wood: two bands, four upright strips a side, a rim hoop."""
    q = PBuf(); n = 28; P = superell(w / 2, w / 2, 7., n); N = np.c_[unit_rows(P), 0 * P[:, 0]]; ring = lambda k, z, hh, t, sd: sweep(q, np.vstack([S := np.c_[P * k, np.full(n, z)], S[:1]]), Z, np.vstack([N, N[:1]]), hh, t, mat, sd, 4, 9., .35)
    ring(1., h * .27, h * .40, .0022, seed); ring(1.004, h * .70, h * .40, .0022, seed + 1); ring(1.030, h - .004, .014, .0045, seed + 3); bx = []; W = w / 2 * 1.018
    for k in (0, 1):
        for s in (-1, 1):
            for t in (-.26, .26): bx.append(((.0018, .020, h - .003) if k == 0 else (.020, .0018, h - .003), (s * W, t * w, h / 2) if k == 0 else (t * w, s * W, h / 2)))
    bx.append(((w * .97, w * .97, .004), (0, 0, .003))); lobox(q, A([x[0] for x in bx]), A([x[1] for x in bx]), np.repeat(np.eye(3)[None], len(bx), 0), mat, seed, .0002, .35); return b.merge(q.xform(rot("z", yaw), A(c, float)))
def unit_rows(P): return P / np.maximum(np.linalg.norm(P, axis=1), 1e-9)[:, None]

# ------------------------------------------------------------------ wicker
def weave_form(b, S, f, H, seed, n=30, r=.0085, z0=0., mat=WILLOW, step=2.0, floor=True):
    """Basket over any closed outline S (points in x, y at the rim); f(t) = size of the section at the height t H against the rim. Stakes, woven rods, twisted rim, board floor."""
    S = A(S, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([S, S[:1]]), axis=0), axis=1))]; even = lambda m, o=0.: np.stack([np.interp(((np.arange(m) + o) / m * d[-1]) % d[-1], d, np.r_[S[:, i], S[0, i]]) for i in (0, 1)], 1); a = np.abs(S).max(); tt = np.linspace(0, 1, 6); ft = A([f(t) for t in tt])
    for i, q in enumerate(even(n)): tube(b, np.c_[q[None] * ft[:, None], z0 + tt * H], r * .9, mat, 5, i)
    m = int(H / (r * step)); E = even(n * 3, .5); T_ = np.roll(E, -1, 0) - np.roll(E, 1, 0); N = unit_rows(np.stack([T_[:, 1], -T_[:, 0]], 1)); N *= np.sign((N * E).sum(1).mean()); ph = (np.arange(n * 3) + .5) * np.pi / 3
    for j in range(m): t = (j + .5) / m; Q = E * f(t) + N * (r * 1.45 * np.cos(ph) * (1 if j % 2 else -1))[:, None]; tube(b, np.c_[Q, np.full(len(Q), z0 + t * H)], r, mat, 5, key_seed(seed, j), closed=True, grime=.5)
    m = 84 if n > 14 else 66; E = even(m) * f(1.); s = np.arange(m) * 2 * np.pi / m * (15 if n > 14 else 12); [tube(b, np.c_[E * (1 + .010 / a * np.cos(s + q))[:, None], z0 + H + .009 * np.sin(s + q)], r * 1.1, mat, 6, seed + i, closed=True, grime=.5) for i, q in enumerate((0, 2.09, 4.19))]
    if floor: prism(b, [tuple(q) for q in even(36) * f(0.) * .985], (A([0, 0, z0 + .016]), X3), .012, mat, seed)
    return b
def weave_box(b, a, c, H, seed, p=5., k0=.90, r=.0085, n=30, z0=0., mat=WILLOW, step=2.0):
    """Hamper with rounded corners: a x c = half sizes at the rim, k0 = size of the foot against the rim."""
    return weave_form(b, superell(a, c, p, n * 3), lambda t: k0 + (1 - k0) * t ** .8, H, seed, n, r, z0, mat, step)
def wicker_lid(b, a, k, seed, dome=.035, r=.0055, n=16, rings=7, M=None, t=(0, 0, 0)):
    """Oval woven lid with a twisted edge; z = 0 is its rim."""
    q = PBuf(); z = lambda s: dome * (1 - s ** 2); e = lambda s, th: (a * s * np.cos(th), a * k * s * np.sin(th))
    for i in range(n // 2): th = i * 2 * np.pi / n; s = np.linspace(-1, 1, 9); tube(q, np.stack([a * s * math.cos(th), a * k * s * math.sin(th), z(np.abs(s)) + .001 * (i % 2)], 1), r * .9, WILLOW, 5, i)
    for j in range(rings): s = .13 + .82 * (j + .5) / rings; th = np.linspace(0, 2 * np.pi, n * 3 + 1)[:-1]; x, y = e(s, th); tube(q, np.stack([x, y, z(s) + r * 1.35 * np.cos(th * n / 2) * (1 if j % 2 else -1)], 1), r * 1.25, WILLOW, 5, key_seed(seed, j), closed=True, grime=.5)
    th = np.linspace(0, 2 * np.pi, 61)[:-1]; [tube(q, np.stack([*e(1 + .006 / a * np.cos(11 * th + p), th), .006 * np.sin(11 * th + p)], 1), r * 1.1, WILLOW, 5, seed + i, closed=True, grime=.5) for i, p in enumerate((0, 2.09, 4.19))]; rnd(q, [(0, dome - .003), (a * .16, dome - .003), (a * .16, dome + .008), (0, dome + .010)], (0, 0, 0), WILLOW, seed, 12)
    return b.merge(q.xform(np.eye(3) if M is None else M, A(t, float)))

# ------------------------------------------------------------------ fish
def ice_bed(b, x0, x1, y0, y1, z, h, seed, oval=False, dome=0.):
    """Heap of crushed ice; returns its height function."""
    c, s = ((x0 + x1) / 2, (y0 + y1) / 2), ((x1 - x0) / 2, (y1 - y0) / 2); g = np.random.default_rng(seed); J = {}
    def fn(x, y): return dome * max(0., 1 - ((x - c[0]) / s[0]) ** 2 - ((y - c[1]) / s[1]) ** 2) + J.setdefault((round(x, 4), round(y, 4)), g.uniform(-.004, .004))
    return straw_bed(b, x0, x1, y0, y1, z, h, seed, ICE, .034, fn)
def lay_fish(b, ice, x, y, a, L, kind, seed, bend_=0., n=16, m=10):
    """Lays a fish with its nose at (x, y) and its tail towards the angle a on the bed; it sinks in by 5 mm at most."""
    hw = {0: .080, 1: .035, 2: .085, 3: .028}[kind] / 2 * L; q = np.linspace(.05, 1.10, 12); w = np.interp(q, [.05, .2, .5, .75, .95, 1.1], [.5, .97, 1., .6, .2, .02]) * hw; o = {0: .05, 1: .13, 2: .08, 3: .07}[kind] * L
    z = max(ice(x + s * L * math.cos(a) - e * math.sin(a), y + s * L * math.sin(a) + e * math.cos(a)) + h * (1 if e == 0 else .55) for s, h in zip(q, w) for e in (0, -o, o)); return fish(b, (x, y, z - .005), (math.cos(a), math.sin(a), 0), Z, L, kind, seed, bend_, n, m)
def weed(b, x, y, z, L, a, seed, n=5, sp=.5, up=0.):
    """Strands of sea weed lying at (x, y, z)."""
    g = np.random.default_rng(seed)
    for i in range(n): q = np.linspace(0, 1, 9); an = a + g.uniform(-sp, sp); l = L * g.uniform(.6, 1.1); wv = .018 * np.sin(q * g.uniform(5, 9) + g.uniform(0, 6)); d = A([math.cos(an), math.sin(an), 0]); P = A([x, y, z]) + d * (q * l)[:, None] + np.cross(Z, d) * wv[:, None] + Z * (.004 + .0035 * i + .006 * np.sin(q * 11 + i) + up * np.sin(q * np.pi))[:, None]; sweep(b, P, np.cross(Z, d), Z, .017 * g.uniform(.7, 1.2), .0022, MOSS, seed % 97 + i, 6, 3., .3)
def split_fish(b, p, d, L, seed, up=Z, frac=1., t=.010, nu=9, nv=7):
    """Dried fish, split and pressed flat: p = middle of the tail, d = towards the shoulders. frac < 1 draws only the shoulder part, frac < 0 only the tail part (the rest lies inside a stack)."""
    g = np.random.default_rng(seed); d = unit(d); up = A(up, float); s = np.cross(up, d); u = np.linspace(1 - frac, 1, nu) if frac > 0 else -frac * np.linspace(0, 1, nu) ** 1.4; v = np.linspace(-1, 1, nv); w = np.interp(u, [0, .05, .14, .24, .55, .80, .93, 1.], [.17, .13, .070, .085, .20, .245, .22, .10]) * L * g.uniform(.92, 1.08); W = 1 + .03 * np.sin(v * 9 + seed % 7)
    G = A([[A(p, float) + d * (L * a * (1 - .05 * abs(c) ** 2)) + s * (h * c * k) + up * (.006 * math.sin(a * 9 + 3 * c + seed % 5) * abs(c) + .010 * abs(c) ** 3 * math.sin(seed % 11 + c)) for c, k in zip(v, W)] for a, h in zip(u, w)]); slab_grid(b, G, t, FISHM, seed, grime=.3); F = b.F[-1] - b.F[-1].min(); uv = np.stack(np.meshgrid(.10 + .84 * (1 - u), 1 - 3.5 / 4 + .10 * v, indexing="ij"), -1).reshape(-1, 2); uv = np.concatenate([uv, uv]); q = uv[F]; m = 2 * (nu - 1) * (nv - 1); q[m:, 2:] += (.006, .012); b.U[-1] = q; return b
def fish_bundle(b, p, seed, n, L, spread=(.08, .20), flat=1., out=None, kind=2):
    """Smoked fish tied by the tails, heads down; out = middle direction of a half bundle that hangs against a wall."""
    g = np.random.default_rng(seed); p = A(p, float); wrap(b, p, Z, .021, .0036, 4, .007, seed)
    for j in range(n):
        a = j * 2 * np.pi / n + g.uniform(-.2, .2) if out is None else out + (j - (n - 1) / 2) * 2.5 / max(n - 1, 1); o = A([math.cos(a), math.sin(a) * flat, 0]); l = L * g.uniform(.90, 1.08); tail = p + o * .012; nose = tail + unit(o * g.uniform(*spread) - Z) * l; q = PBuf(); fish(q, nose, unit(tail - nose), unit(np.cross(unit(tail - nose), o) + o * (.55 if j % 2 else -.55)), l, kind, key_seed(seed, j), g.uniform(-.03, .03), 14, 9); q.mats = [SMOKED if m == FISHM else m for m in q.mats]; b.merge(q)

# ------------------------------------------------------------------ hanging goods
def bundle(b, p, seed, H, kind, n=14, m=5):
    """Herbs tied by the stalks and hung upside down; p = the knot at the bar."""
    g = np.random.default_rng(seed); p = A(p, float); a = g.uniform(0, 6.283, n); T_ = [arc(p - Z * .03, x, np.pi - g.uniform(.02, .26), g.uniform(-.15, .15), H * g.uniform(.75, 1.05), 6) for x in a]; [limb(b, q, np.linspace(.0024, .0012, 6), ATLAS, seed + i, seg=3, cell=CELL["stalk_green" if kind != "dry" else "grass_dry"], k_sp=99, sp=(.08, .14), sway=(0, .2)) for i, q in enumerate(T_)]
    q = np.concatenate([t[2:] for t in T_]); d = nrm(np.concatenate([np.gradient(t, axis=0)[2:] for t in T_]) * 20 + g.normal(0, .5, (len(q), 3))); wrap(b, p - Z * .045, Z, .0115, .0030, 4, .006, seed); tube(b, [p, p - Z * .022, p - Z * .045], .0026, ROPE, 5, seed)
    if kind == "green": sprigs(b, q, d, m, .06, .042, .020, ("pale", "orchard"), seed + 1, None, LEAF4, shade=.2, sway=.2)
    if kind == "purple": sprigs(b, q, d, m, .05, .018, .010, ("petal_purple", "succulent"), seed + 1, None, LEAF2, shade=.2, sway=.2, probs=(.6, .4))
    if kind == "dry": sprigs(b, q, d, m, .05, .030, .010, ("grass_dry", "seedhead"), seed + 1, None, LEAF4, shade=.15, sway=.2)
    if kind == "broad": sprigs(b, q, d, m - 1, .07, .062, .034, ("shrub", "succulent"), seed + 1, None, LEAF4, shade=.2, sway=.2)
    return b
def plait(b, p, seed, n=11, L=.44):
    """Garlic plaited on straw, hanging from p."""
    p = A(p, float); g = np.random.default_rng(seed); z = np.linspace(0, -L, 46); [tube(b, np.stack([p[0] + .011 * np.sin(z * 62 + q), p[1] + .008 * np.cos(z * 124 + 2 * q), p[2] + z], 1), .0062, STRAW, 6, seed + j) for j, q in enumerate((0, 2.09, 4.19))]
    for j in range(n): a = j * 2.4 + .4 * g.normal(); d = unit([math.cos(a), math.sin(a) * .8, .25]); fruit(b, p + A([0, 0, -.11 - (L - .12) * j / n]) + d * .033, g.uniform(.024, .029), "garlic", key_seed(seed, j), -d * .6 + A([0, 0, .7]), 11)
def peppers(b, p, seed, n=26, dz=.0135):
    p = A(p, float); g = np.random.default_rng(seed); L = .06 + n * dz; tube(b, [p, p + A([.004, .003, -L * .5]), p - Z * L], .0030, ROPE, 6, seed)
    for j in range(n): a = j * 2.4; d = unit([math.cos(a), math.sin(a), -.85 + .2 * g.normal()]); fruit(b, p + A([0, 0, -.05 - dz * j]) + d * .031, .0098, "pepper", key_seed(seed, j), -d, 8)
STRING = dict(slice=("dried", .027, .42, 1.), fig=("fig", .0200, 2.10, .85), plum=("plum", .0165, 1.95, .90), apricot=("quince", .0170, 1.62, .85))
def fruit_string(b, P, kind, seed, r=.0014, head=.05, tail=.01):
    """Dried fruit threaded on the cord P (first point = where it hangs)."""
    P = A(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; at_ = lambda q: A([np.interp(q, s, P[:, k]) for k in range(3)]); g = np.random.default_rng(seed); tube(b, P, r, ROPE, 5, seed); skin, R, dz, sq = STRING[kind]; q = head
    while q < s[-1] - tail: d = unit(at_(q + .004) - at_(q - .004)); rr = R * g.uniform(.90, 1.08); fruit(b, at_(q), rr, skin, key_seed(seed, int(q * 1e4)), unit(d + g.normal(0, .26, 3)), 12 if kind == "slice" else 13, False, sq); q += rr * dz * (g.uniform(.95, 1.25) if kind == "slice" else 1.)
def catena(p, q, sag, n=25): p, q = A(p, float), A(q, float); t = np.linspace(0, 1, n); return p + (q - p) * t[:, None] - Z * (4 * sag * t * (1 - t))[:, None]

# ------------------------------------------------------------------ cheese, bread, weights, scoop, lid (first made for Batch_013)
def cheese(b, c, R, H, k, seed, cut=0., yaw=0., bulge=.05):
    """Wheel of cheese, atlas quarter k (0 red wax, 1 washed, 2 grey bloom). cut > 0 leaves out a wedge of that angle, whose faces show the paste."""
    q = PBuf(); a0, a1 = cut / 2, 2 * np.pi - cut / 2; n = 44 if cut else 48; th = np.linspace(a0, a1, n + 1) if cut else np.linspace(0, 2 * np.pi, n + 1); e = min(.012, H * .12); P = [(0, 0), (R * .5, 0), (R - e, 0), (R - e * .2, e * .35), (R + H * bulge * .6, H * .25), (R + H * bulge, H * .5), (R + H * bulge * .6, H * .75), (R - e * .2, H - e * .35), (R - e, H), (R * .5, H), (0, H)]
    qx, qy = (k % 2) * .5, .5 - (k // 2) * .5; ou = np.random.default_rng(seed).uniform(0, 1, 2); m = len(P); sc = np.r_[0, np.cumsum([math.dist(P[i], P[i + 1]) for i in range(m - 1)])]
    V = A([[(r * math.cos(t), r * math.sin(t), z) for r, z in P] for t in th]); I, J = np.meshgrid(np.arange(n), np.arange(m - 1), indexing="ij"); I, J = I.ravel(), J.ravel(); F = np.stack([I * m + J, (I + 1) * m + J, (I + 1) * m + J + 1, I * m + J + 1], 1)
    C = [(F[:, c_] // m, F[:, c_] % m) for c_ in range(4)]; flatf = (J <= 1) | (J >= m - 3); T = np.stack([np.where(flatf[:, None], np.stack([A([p[0] for p in P])[j] * np.cos(th[i]) / .5 + .5, A([p[0] for p in P])[j] * np.sin(th[i]) / .5 + .5], 1), np.stack([th[i] * R / .5, sc[j] / .5], 1)) for i, j in C], 1); T = T + ou * .1
    side = ~flatf; lo = np.floor(T[side][:, :, 0].min(1)); T[side, :, 0] = np.where((lo.astype(int) % 2 == 0)[:, None], T[side][:, :, 0] - lo[:, None], 1 - (T[side][:, :, 0] - lo[:, None])); T = np.clip(T, 0, 1) * .96 + .02; U = np.stack([qx + T[..., 0] * .5, qy + T[..., 1] * .5], -1); ok = np.ones(len(F), bool); F = np.where((J == 0)[:, None], np.stack([F[:, 0], F[:, 2], F[:, 3], 0 * J - 1], 1), F); U = np.where((J == 0)[:, None, None], np.stack([U[:, 0], U[:, 2], U[:, 3], U[:, 3]], 1), U); last = J == m - 2; F = np.where(last[:, None], np.stack([F[:, 0], F[:, 1], F[:, 2], 0 * J - 1], 1), F)
    q.add(V.reshape(-1, 3), F, U, vcol(V.reshape(-1, 3), seed, .35), CHEESE)
    if cut:                                                                                  # two cut faces, a quarter of the atlas shows the paste
        for t, s in ((a0, -1), (a1, 1)): W = A([(r * math.cos(t), r * math.sin(t), z) for r, z in P[1:-1]] + [(0, 0, H), (0, 0, 0)]); u_ = A([(r, z) for r, z in P[1:-1]] + [(0, H), (0, 0)]) / .5 * .95 + .02; k_ = len(W); f = A([(k_ - 1, i, i + 1, -1) if s < 0 else (k_ - 1, i + 1, i, -1) for i in range(k_ - 2)]); u_ = np.stack([.5 + u_[:, 0] * .5, u_[:, 1] * .5], 1); q.add(W, f, u_[np.where(f >= 0, f, f[:, :1])], vcol(W, seed, .1), CHEESE)
    return b.merge(q.xform(rot("z", yaw), A(c, float)))
def wedge(b, c, R, H, k, seed, ang, yaw, M=np.eye(3)): q = PBuf(); cheese(q, (0, 0, 0), R, H, k, seed, 2 * np.pi - ang, 0., .05); return b.merge(q.xform(rot("z", yaw) @ rot("z", np.pi) @ A(M, float), A(c, float)))
def weight(b, c, r, seed): return rnd(b, [(0, 0), (r, 0), (r * 1.02, r * .06), (r * 1.02, r * 1.45), (r * .92, r * 1.60), (r * .34, r * 1.66), (r * .28, r * 1.80), (r * .46, r * 1.98), (r * .46, r * 2.16), (r * .30, r * 2.28), (0, r * 2.30)], c, BRASS, seed, 22)
def scoop(b, p, R, seed, mat=OILED, L=.15, W=.036):
    """Carved scoop: p = middle of the handle root, local X runs into the bowl."""
    q = PBuf(); t = np.linspace(-1.45, 1.45, 13); k = np.linspace(0, 1, 8); G = A([[(u * L, W * (1 - .12 * u) * math.sin(a), W - W * (1 - .05 * u) * math.cos(a)) for a in t] for u in k]); sheet(q, G, mat, seed, .0040); prism(q, [(W * math.sin(a), W - W * math.cos(a)) for a in t], (A([.004, 0, 0]), YZX), .006, mat, seed); lathe(q, [(0, 0), (.0100, 0), (.0085, .02), (.0095, .06), (.0125, .095), (.010, .110), (0, .112)], (0, 0, W * .62), -X, 14, mat, seed, closed=False, along=True); return b.merge(q.xform(A(R, float), A(p, float)))
def lid(b, R, t, z, seed, c=(0, 0), R_=np.eye(3)):
    """Round board lid made of four planks with two battens; local, then turned by R_ and moved to (c, z)."""
    q = PBuf(); xs = np.linspace(-R, R, 5)
    for x0, x1 in zip(xs[:-1], xs[1:]): u = np.linspace(x0 + .0012, x1 - .0012, 8); h = np.sqrt(np.clip(R * R - u * u, 0, None)); P = [(x, -k) for x, k in zip(u, h)] + [(x, k) for x, k in zip(u[::-1], h[::-1])]; P = [p for i, p in enumerate(P) if i == 0 or math.dist(p, P[i - 1]) > 1e-4]; P = P[:-1] if math.dist(P[0], P[-1]) < 1e-4 else P; prism(q, P, (A([0, 0, t]), X3), t, OILED, key_seed(seed, x0), np.pi / 2)
    [beam(q, (-R * .82, y, t + .008), (R * .82, y, t + .008), .040, .016, OILED, key_seed(seed, "b", y), **OK) for y in (-R * .45, R * .45)]; [beam(q, (x, -R * .20, t + .044), (x, R * .20, t + .044), .024, .018, OILED, key_seed(seed, "h", x), **OK) for x in (0,)]; [beam(q, (0, y, t), (0, y, t + .040), .022, .020, OILED, key_seed(seed, "g", y), up=X, **OK) for y in (-R * .15, R * .15)]
    return b.merge(q.xform(A(R_, float), A([c[0], c[1], z])))
def bread(b, c, L, W, H, seed, yaw=0., cuts=3, tilt=0., round_=False, M=None):
    """Loaf with a coarser mesh for large displays (about 650 triangles)."""
    q = PBuf(); loaf(q, (0, 0, 0), L, W, H, seed, 0., cuts if H > .06 else 0, tilt, round_); V, F, U, C = q.V[-1], q.F[-1], q.U[-1], q.C[-1]; n, m = 40, 22; I = np.arange(n * m).reshape(n, m)[np.r_[0:n - 1:2, n - 1]][:, ::2]; a, c_ = I.shape; j = np.roll(I, -1, 1); s = np.linspace(0, L, a); f = np.stack([I[:-1], j[:-1], j[1:], I[1:]], -1).reshape(-1, 4); ii, jj = np.meshgrid(np.arange(a - 1), np.arange(c_), indexing="ij"); ii, jj = ii.ravel(), jj.ravel(); w = np.pi * W / c_; o = np.random.default_rng(seed).random(2)
    uv = np.stack([np.c_[s[ii], jj * w], np.c_[s[ii], (jj + 1) * w], np.c_[s[ii + 1], (jj + 1) * w], np.c_[s[ii + 1], jj * w]], 1) / TILE_M[CRUST] + o; cap = A([(I[0, 0], I[0, k + 1], I[0, k], -1) for k in range(1, c_ - 1)] + [(I[-1, 0], I[-1, k], I[-1, k + 1], -1) for k in range(1, c_ - 1)]); used, inv = np.unique(np.r_[f.ravel(), cap[:, :3].ravel()], return_inverse=True); f2 = np.vstack([inv[:f.size].reshape(-1, 4), np.c_[inv[f.size:].reshape(-1, 3), np.full(len(cap), -1)]]); uc = V[np.where(cap >= 0, cap, cap[:, :1])][..., 1:] / TILE_M[CRUST]
    e = PBuf(); e.add(V[used], f2, np.concatenate([uv, uc]), C[used], CRUST); return b.merge(e.xform((np.eye(3) if M is None else A(M, float)) @ rot("z", yaw), A(c, float)))

def plaited(b, c, L, R, seed, yaw=0., k=.30):
    """Plaited loaf: three strands of dough that thin out towards the ends."""
    q = PBuf(); t = np.linspace(0, 1, 34); w = np.sin(np.pi * np.clip(t * .94 + .03, 0, 1)) ** .5
    for i in range(3): a = t * 2 * np.pi * 1.8 + i * 2.094; P = np.stack([(t - .5) * L, R * .56 * w * np.sin(a), R * .78 + R * k * w * np.sin(2 * a)], 1); T_ = nrm_rows(np.gradient(P, axis=0)); S = nrm_rows(np.cross(Z, T_)); sweep(q, P, S, np.cross(T_, S), R * .98 * w, R * 1.05 * w, CRUST, key_seed(seed, i), 10, 2.3, .25)
    z = min(float(v[:, 2].min()) for v in q.V); return b.merge(q.xform(rot("z", yaw), A(c, float) - A([0, 0, z])))
def ring_loaf(b, c, R, r, seed, tilt=0., yaw=0.):
    """Ring of bread, flat underneath."""
    q = PBuf(); a = np.linspace(0, 2 * np.pi, 31)[:-1]; tube(q, np.stack([R * np.cos(a), R * np.sin(a), 0 * a], 1), r * (1 + .07 * np.sin(3 * a + seed % 5)), CRUST, 12, seed, closed=True, amp=.003, freq=9., grime=.25); q.deform(lambda V: np.c_[V[:, :2], np.maximum(V[:, 2], -r * .72) + r * .72]); return b.merge(q.xform(rot("z", yaw) @ rot("x", tilt), A(c, float)))
def coin(b, p, r, mat, seed, ax=Z): return rnd(b, [(0, 0), (r, 0), (r, .0022), (r * .86, .0022), (r * .82, .0017), (0, .0017)], p, mat, seed, 14, axis=ax)

# ------------------------------------------------------------------ price pictures: chalk, no letters, no figures
def mark(b, O, kind, s, seed, mat=WHITE, e=X, u=Z):
    """Chalk picture on a slate: thin raised strokes. O = middle of the picture on the slate face, e to the right, u up."""
    e, u = unit(e), unit(u); n = np.cross(e, u); P = lambda pts: [A(O, float) + e * (x * s) + u * (y * s) + n * .0010 for x, y in pts]; c = lambda x, y, r, a0=0, a1=6.283, k=18, q=1.: [(x + r * math.cos(t), y + q * r * math.sin(t)) for t in np.linspace(a0, a1, k)]
    K = dict(apple=[c(-.02, -.06, .36, 1.9, 7.5, 22, .95), [(0, .24), (.03, .38), (.10, .50)], [(.10, .40), (.24, .50), (.36, .44), (.22, .36), (.10, .40)]], fish=[c(-.08, 0, .40, .45, 5.83, 22, .52), [(.28, -.09), (.52, -.24), (.46, 0), (.52, .24), (.28, .09)], [(-.32, .03), (-.29, .05)]], loaf=[c(0, -.12, .44, .0, 3.1416, 18, .85), [(-.44, -.12), (-.40, -.24), (.40, -.24), (.44, -.12)], [(-.20, .0), (-.10, .16)], [(.04, .0), (.14, .16)]], cheese=[[(-.42, -.22), (.42, -.22), (.42, .04), (-.42, .04), (-.42, -.22)], [(-.42, .04), (.20, .32), (.42, .04)], c(-.10, -.10, .055, k=10), c(.18, -.06, .045, k=10)],
        jug=[[(-.18, .36), (-.14, .20), (-.30, -.04), (-.22, -.36), (.18, -.36), (.26, -.04), (.10, .20), (.14, .36), (-.18, .36)], c(.24, .06, .15, -1.2, 1.6, 10)], onion=[c(0, -.08, .33, 1.9, 7.5, 20), [(-.10, .23), (-.02, .48)], [(.10, .23), (.02, .48)]],
        carrot=[[(-.13, .16), (-.15, .02), (-.02, -.46), (.02, -.46), (.15, .02), (.13, .16), (-.13, .16)], [(-.04, .17), (-.18, .46)], [(0, .17), (0, .50)], [(.04, .17), (.18, .46)]], pear=[[(-.05, .30), (-.12, .12), (-.30, -.14), (-.24, -.36), (0, -.44), (.24, -.36), (.30, -.14), (.12, .12), (.05, .30), (-.05, .30)], [(0, .30), (.06, .48)]], egg=[c(-.16, -.10, .20, k=16, q=1.25), c(.20, -.14, .18, k=16, q=1.25)], sack=[[(-.12, .26), (-.30, .02), (-.32, -.34), (.32, -.34), (.30, .02), (.12, .26), (-.12, .26)], [(-.12, .26), (-.20, .44)], [(.12, .26), (.20, .44)]],
        herb=[[(0, -.46), (0, .44)], [(0, .10), (-.22, .30)], [(0, .10), (.22, .30)], [(0, -.10), (-.26, .08)], [(0, -.10), (.26, .08)]], squash=[c(0, -.08, .40, 1.8, 7.6, 22, .78), c(0, -.08, .17, 1.8, 7.6, 16, 1.75), [(0, .24), (.08, .42)]], cloth=[[(-.36, -.30), (.36, -.30), (.36, .30), (-.36, .30), (-.36, -.30)], [(-.36, .12), (.36, .12)], [(-.36, -.10), (.36, -.10)]],
        ear=[[(0, -.46), (0, .46)], *[[(0, y), (e * .17, y + .17)] for y in (-.10, .06, .22) for e in (-1, 1)]], pod=[c(0, -.02, .46, 0, 6.283, 24, .42), *[c(x, -.02, .085, k=10) for x in (-.21, 0, .21)]], lens=[c(x, y, .10, k=11) for x, y in ((-.24, -.20), (.02, -.26), (.27, -.16), (-.12, .06), (.14, .09), (.0, .32))])[kind]
    for i, p in enumerate(K):
        Q = A(P(p)); T_ = (Q[1:] - Q[:-1]).mean(0)[None] if len(p) == 2 else np.gradient(Q, axis=0); T_ = T_ / np.linalg.norm(T_, axis=1)[:, None]; sweep(b, Q, np.broadcast_to(n, Q.shape), np.broadcast_to(np.cross(T_, n), Q.shape), .0012, .0034 * max(1., s / .12), mat, key_seed(seed, i), 6, 4., .1)
def tally(b, O, n, seed, h=.045, e=X, u=Z, mat=WHITE, k_=1.):
    """n chalk strokes, every fifth one across the four before it; k_ = scale of the spacing."""
    e, u, x = unit(e), unit(u), 0.; nn = np.cross(e, u); g = np.random.default_rng(seed)
    for k in range(n): cross = k % 5 == 4; p0, p1 = (A(O) + e * (x - .054 * k_) + u * h * .15, A(O) + e * (x - .002 * k_) + u * h * .85) if cross else (A(O) + e * (x + g.normal(0, .0012 * k_)), A(O) + e * (x + g.normal(0, .0018 * k_)) + u * h * g.uniform(.92, 1.06)); d = unit(p1 - p0); sweep(b, [p0 + nn * .001, p1 + nn * .001], nn, np.cross(nn, d), .0012, .0032 * min(k_, 1.5), mat, key_seed(seed, k), 6, 4., .1); x += (.013 if not cross else .016) * k_
def slate(b, c, w, h, seed, kind, n, R=XZY, frame=.018, t=.008):
    """Framed slate with a chalk picture and n price strokes; c = middle of its face, R = (right, up, out)."""
    q = PBuf(); prism(q, [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], (A([0, 0, 0]), X3), t, SLATE, seed, grime=.2); K = {**OK, "r": .003, "step": (.2, .05, .05)}
    [beam(q, (-w / 2 - frame, s * (h / 2 + frame / 2), -t / 2), (w / 2 + frame, s * (h / 2 + frame / 2), -t / 2), t + .008, frame, OILED, key_seed(seed, "h", s), up=Y, **K) for s in (-1, 1)]; [beam(q, (s * (w / 2 + frame / 2), -h / 2, -t / 2), (s * (w / 2 + frame / 2), h / 2, -t / 2), t + .008, frame, OILED, key_seed(seed, "v", s), up=X, **K) for s in (-1, 1)]
    m = min(w, h) * (.62 if n else .80); mark(q, (0, h * (.13 if n else 0), 0), kind, m, seed, e=X, u=Y)
    if n: L = .013 * n + .003 * (n // 5); k = min(max(1., w / .20), (w - .014) / L); tally(q, (-(L - .013) / 2 * k, -h * .43, 0), n, seed + 1, h * .15, X, Y, k_=k)
    return b.merge(q.xform(A(R, float), A(c, float)))

# ------------------------------------------------------------------ ironwork
def ang(b, p0, p1, seed, w=.034, t=.006, up=Z, mat=GIRON): return beam(b, p0, p1, w, t, mat, seed, up=up, **{**KG, "step": .5})
def strut(b, P, r, seed, mat=GIRON, n=None, seg=10): return tube(b, path(0, P, 0, n or 6 * len(P)), r, mat, seg, seed, grime=.45)
def boulder(b, c, radii, mat, seed, amp=.10, sub=3):
    """Closed stone with a flat underside that rests on the height c[2]."""
    q = PBuf(); blob(q, (0, 0, 0), radii, mat, seed, sub, amp, grime=.4); z = -.55 * radii[2]; q.deform(lambda V: np.c_[V[:, :2], np.maximum(V[:, 2], z) - z]); return b.merge(q.xform(t=A(c, float)))
def lampshade(b, c, d, R, H, seed):
    """Enamel shade like trade_base.shade with a third of the triangles: green outside, cream inside, glowing bulb. Hangs from c along d."""
    c, d = A(c, float), unit(d); P = A([(.019, .001), (.025, .036), (R * .36, .052 + H * .06), (R * .62, .052 + H * .22), (R * .84, .052 + H * .52), (R * .97, .052 + H * .84), (R, .052 + H)]); n = nrm_rows(np.gradient(P, axis=0)); n = np.stack([n[:, 1], -n[:, 0]], 1); Q = P - n * .0024; K = Q - n * .0010; t = lambda V: [tuple(v) for v in V]
    lathe(b, t(P) + t(Q[::-1]), c, d, 30, GIRON, seed, closed=True, grime=.3); lathe(b, t(Q[2:]) + t(K[2:][::-1]), c, d, 30, CREAM, seed + 1, closed=True, grime=.2); lathe(b, [(0, -.004), (.018, -.004), (.021, 0), (.021, .032), (0, .032)], c, d, 16, BRASS, seed, closed=False)
    lathe(b, [(0, .028), (.013, .028), (.014, .050), (0, .052)], c, d, 12, BRASS, seed, closed=False); lathe(b, [(0, .050), (.011, .050), (.022, .076), (.030, .104), (.021, .124), (0, .132)], c, d, 16, GLOW, seed, closed=False); return b
def on_line(p, q, s): return A(p, float) + (A(q, float) - A(p, float)) * s
