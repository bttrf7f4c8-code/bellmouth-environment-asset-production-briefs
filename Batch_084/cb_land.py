"""Hills for the background with bare rock and low scrub, as in the river, gorge and farm pictures: ground with stepped crags, loose outcrops, tree pictures."""
import sp_cards as K, ft_base as ft, orra_core as core
from sp_cards import *
CAT = "Terrain and rocks"
def tex_far_rock(out, n=1024):
    """Pale crag seen from far, 40 m: big broken blocks, a few deep upright cracks, rust and lichen, grass on ledges."""
    lo, mid, fine = fbm(n, 3, 3, 4, 8411), fbm(n, 14, 14, 4, 8412), fbm(n, 110, 110, 2, 8413); d1, d2, idn = worley(n, 11, 8414)[:3]; e = np.abs(d2 - d1) + .05 * mid; up = np.abs(warp(fbm(n, 9, 2, 3, 8415), mid * .012, lo * .02)); cr = np.clip(sstep(.085, .01, e) * sstep(-.25, .25, lo + mid) + sstep(.030, .0, up) * .9, 0, 1); bl = fbm(n, 7, 7, 2, 8418)
    g = ramp(np.clip(.54 + .26 * lo + .22 * bl + .20 * mid + .10 * fine, 0, 1), [(0, (.300, .275, .235)), (.45, (.445, .415, .360)), (.8, (.575, .545, .480)), (1, (.660, .630, .565))]); g = mix(g, col(.52, .39, .25), sstep(.15, .55, fbm(n, 5, 7, 3, 8416)) * .40); g = mix(g, col(.20, .175, .145), cr * .55); ga = sstep(.34, .50, fbm(n, 4, 9, 4, 8417)) * .85; g = mix(g, col(.17, .20, .09) * (1 + .4 * fine[..., None]), ga); finish(out, "FarRock", 40., np.clip(g, 0, 1), mid * 1500 + lo * 2200 + bl * 1500 - cr * 2200 + fine * 200, .93 + 0 * lo, ao_k=.6)
ROCK = register_material("M_BM_FarRock", 40., tex_far_rock)
def outcrops(b, g, P, S_, tint):
    """Broken blocks half sunk into the slope: P = points on the ground, S_ = size in metres."""
    for i, (p, s) in enumerate(zip(P, S_)):
        nu, nv = 9, 6; u = np.linspace(0, 2 * np.pi, nu, endpoint=False) + g.uniform(-.22, .22, nu); v = np.linspace(-.35, 1.35, nv); r = np.cos(np.clip(v, 0, 1.4)) ** .45 * (1 + .0 * v); a = g.uniform(0, 3.1); q = g.uniform(.72, 1.30, (nu, nv)); X = np.cos(u)[:, None] * r * q; Y = np.sin(u)[:, None] * r * q * g.uniform(.5, .8); Z_ = np.broadcast_to(np.sin(v), (nu, nv)) * g.uniform(.62, 1.0) * (.86 + .28 * q); x, y = X * math.cos(a) - Y * math.sin(a), X * math.sin(a) + Y * math.cos(a)
        V_ = np.vstack([(np.stack([x, y, Z_], -1) * s + p).reshape(-1, 3), [p + A([0, 0, s * g.uniform(.80, 1.0)])]]); I = np.arange(nu * nv).reshape(nu, nv); J = np.roll(I, -1, 0); F = np.stack([I[:, :-1], J[:, :-1], J[:, 1:], I[:, 1:]], -1).reshape(-1, 4); T = np.stack([I[:, -1], J[:, -1], np.full(nu, nu * nv)], 1); bark(b, V_, F, T, .3 + .4 * g.random() * tint)
def bark(b, V_, F, T, t):
    """Faces with their own flat corner points: crags look broken, not rounded."""
    F4 = np.vstack([F, np.c_[T, np.full(len(T), -1)]]) if T is not None else F
    for k in (4, 3):
        Q = F4[(F4[:, 3] >= 0) == (k == 4)][:, :k]
        if not len(Q): continue
        P = V_[Q]; n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]) if k == 3 else np.cross(P[:, 2] - P[:, 0], P[:, 3] - P[:, 1]); n /= np.maximum(np.linalg.norm(n, axis=1), 1e-9)[:, None]; ax = np.abs(n); flat = ax[:, 2] > .75; h = np.where((ax[:, 0] > ax[:, 1])[:, None], P[..., 1], P[..., 0]); UV = np.stack([np.where(flat[:, None], P[..., 0], h), np.where(flat[:, None], P[..., 1], P[..., 2])], -1) / 40.; g_ = np.clip((n[:, 2] - .55) * 1.6, 0, .8); C_ = np.stack([0 * g_, g_, .2 + 0 * g_, np.clip(t + 0 * g_, 0, 1)], -1)
        b.add(P.reshape(-1, 3), np.arange(len(P) * k).reshape(-1, k), UV, np.repeat(C_, k, 0), ROCK)
def crag_hill(b, g, W, D, hf, nx, ny, steep=1.05):
    """The ground sheet, cut into a grass part and a rock part by its slope; the rock part is broken up sideways."""
    X, Y = np.meshgrid(np.linspace(-W / 2, W / 2, nx), np.linspace(0, D, ny), indexing="ij"); Zz = hf(X, Y); gx, gy = np.gradient(Zz, W / (nx - 1), D / (ny - 1)); sl = np.hypot(gx, gy); m = sstep(steep * .75, steep * 1.1, sl); j = np.zeros((nx, ny, 3)); i_ = np.s_[1:-1, 1:-1]; j[..., 0], j[..., 1], j[..., 2] = noise(X, Y, .16, 91, 2) * 1.5 * m, noise(X, Y, .16, 92, 2) * 1.5 * m, noise(X, Y, .22, 93, 2) * 1.7 * m; P = np.stack([X, Y, Zz], -1); P[i_] += j[i_]
    I = np.arange(nx * ny).reshape(nx, ny); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); Vv = P.reshape(-1, 3); f = np.cross(Vv[F[:, 2]] - Vv[F[:, 0]], Vv[F[:, 3]] - Vv[F[:, 1]]); nz = f[:, 2] / np.linalg.norm(f, axis=1); rock = nz < 1 / math.sqrt(1 + steep ** 2); bark(b, Vv, F[rock], None, .5); G = F[~rock]; n = np.zeros_like(Vv); [np.add.at(n, F[:, k], f) for k in range(4)]; nz = n[:, 2] / np.maximum(np.linalg.norm(n, axis=1), 1e-9); mo = np.clip((nz - .62) * 3.2, 0, 1) * .6; used, inv = np.unique(G, return_inverse=True); v = Vv[used]; UV = v[:, :2] / 32. + np.c_[0 * v[:, 2], v[:, 2] / 32.]; G = inv.reshape(-1, 4); mo = mo[used]; b.add(v, G, UV[G], np.stack([0 * mo, 0 * mo, .25 + 0 * mo, np.clip(.45 + .3 * (mo - .5), 0, 1)], 1), K.RIDGE); return rock.mean()
def steps(z, k, jag, m, lo=.0, hi=.40): """Terraces: gentle ground, then a drop of rock.""" ; s = (z + jag) / k; return z + ((np.floor(s) + sstep(lo, hi, s % 1)) * k - jag - z) * m
SCRUB = (("shrub", .46, (2.4, 4.8)), ("oak", .17, (6., 9.5)), ("young", .13, (6., 9.5)), ("spread", .13, (5., 7.5)), ("rockpine", .11, (6., 11.)))
def scrub(b, g, W, D, hf, dens, d, seed, mix=SCRUB, steep=1.0, ymax=.90):
    e = .8; h = lambda x, y: hf(np.asarray(x, float), np.asarray(y, float)); P = scatter(g, lambda x, y: (h(x, y) > 1.) & (noise(x, y, .021, seed) < dens) & (np.hypot(h(x + e, y) - h(x - e, y), h(x, y + e) - h(x, y - e)) / (2 * e) < steep), (-W / 2 + 4, W / 2 - 4, 3, D * ymax), *d); k, H = pick(g, len(P), mix); cards(b, np.c_[P, h(P[:, 0], P[:, 1]) - .35], k, H, g.uniform(0, 6.28, len(P)), .26 + .46 * g.random(len(P))); return len(P)
def stones(b, g, W, D, hf, n, seed, size=(1.6, 5.2)):
    e = 1.; P = np.c_[g.uniform(-W * .44, W * .44, n * 5), g.uniform(D * .05, D * .82, n * 5)]; P = P[noise(P[:, 0], P[:, 1], .03, seed) > .10][:n]; h = hf(P[:, 0], P[:, 1]); ok = h > 1.5; P, h = P[ok], h[ok]; outcrops(b, g, np.c_[P, h - .3], g.uniform(0, 1, len(P)) ** 2 * (size[1] - size[0]) + size[0], 1.); return len(P)
def rocky(seed):
    b, g = PBuf(), np.random.default_rng(seed); W, D = 260., 150.
    def hf(X, Y): X, Y = np.asarray(X, float), np.asarray(Y, float); e = sstep(1., .55, np.abs(X) / (W / 2)); r = np.sin(np.clip(Y / D, 0, 1) * math.pi) ** 1.25; z = (40 + 12 * noise(X, 0 * Y, .013, 101) + 12 * np.exp(-((X + 34) / 28) ** 2)) * e * r; m = sstep(.38, .62, z / 66 + .80 * noise(X, Y, .020, 102)); return steps(z, 7.5, 6. * noise(X, Y, .035, 103), m) + 2.4 * noise(X, Y, .05, 104) * r * e - 3. * (1 - e * r)
    q = crag_hill(b, g, W, D, hf, 122, 74, 1.12); n = scrub(b, g, W, D, hf, .54, (3.0, 5.6), 105, steep=1.0); m = stones(b, g, W, D, hf, 46, 106)
    return res(b, (), pivot="foot of the hill, middle of the front edge at ground level; the hill rises towards +Y", view=dict(az=-95, eye=26., fill=.98, refs=False), close=dict(at=(-30, 30, 24), dist=85, az=-95, pitch=5), notes=f"Hill with pale crags, 260 x 150 m, about 50 m high: broken rock steps near the top ({q * 100:.0f} % of the ground faces), {m} loose outcrops, {n} low trees and bushes made of crossed cards. For 120 m and more: behind the river, the gorge and the farm.")
def rocky_ridge(seed):
    b, g = PBuf(), np.random.default_rng(seed); W, D = 380., 200.
    def hf(X, Y): X, Y = np.asarray(X, float), np.asarray(Y, float); e = sstep(1., .58, np.abs(X) / (W / 2)); r = np.sin(np.clip(Y / D, 0, 1) * math.pi) ** 1.3; z = (56 + 18 * noise(X, 0 * Y, .010, 111) + 16 * np.exp(-((X - 60) / 42) ** 2)) * e * r; m = sstep(.50, .74, z / 100 + .80 * noise(X, Y, .015, 112)); return steps(z, 10., 8. * noise(X, Y, .024, 113), m) + 3. * noise(X, Y, .04, 114) * r * e - 3. * (1 - e * r)
    q = crag_hill(b, g, W, D, hf, 136, 76, 1.12); n = scrub(b, g, W, D, hf, .62, (4.0, 6.8), 115, steep=1.0, mix=(("shrub", .28, (2.8, 5.)), ("oak", .28, (8., 11.5)), ("young", .22, (7., 11.)), ("rockpine", .22, (8., 13.)))); m = stones(b, g, W, D, hf, 46, 116, (2.4, 7.0))
    return res(b, (), pivot="foot of the ridge, middle of the front edge at ground level; rises towards +Y", view=dict(az=-95, eye=34., fill=.98, refs=False), close=dict(at=(60, 60, 50), dist=120, az=-95, pitch=4), notes=f"Long wooded ridge with crags that come through the woods, 380 x 200 m, about 75 m high. {q * 100:.0f} % of the ground faces are rock, {m} outcrops, {n} trees and bushes. For 200 m and more.")
ROWS = ((1140, "FarHill_RockyScrub260m", rocky), (1140, "FarHill_RockyRidge380m", rocky_ridge))
