"""Country loaves for the counter: domed body with open scores, one own texture that holds two loaves and a patch of plain crust."""
import math, numpy as np
from orra_core import key_seed, noise3, fbm3, fbm, sstep, ramp, mix, col, finish, register_material, rot
TL, RU, RV, CU, CV = .70, .355, .238, .365, (.25, .75)                                 # tile in metres, half size of a loaf in the texture, middles
L0, W0 = .50, .335                                                                    # the loaf the texture is drawn for
def scores(p, q, kind):
    """Loaf seen from above, p and q from -1 to 1. Gives how deep it is cut (0 to 1), the raised lip beside the cut and the open crumb."""
    x, y = p * L0 / 2 * 1.12, q * W0 / 2 * 1.18; cut, lip, crumb = 0., 0., 0.
    if kind == 0:                                                                     # one long bow and four short leaves beside it
        C = [((-.19, .020), (.0, .058), (.19, .012), 1.)] + [((-.155 + .085 * i, -.018 - .012 * (i in (1, 2))), (-.125 + .085 * i, -.050), (-.085 + .085 * i, -.098 - .010 * (i in (1, 2))), .62) for i in range(4)]
    else:                                                                             # three slashes across at a slant
        C = [((-.150 + .110 * i, -.105), (-.085 + .110 * i, .010), (-.055 + .110 * i, .110), .90) for i in range(3)]
    for a, m, b, k in C:
        a, m, b = map(np.array, (a, m, b)); t = np.linspace(0, 1, 25)[:, None]; Q = (1 - t) ** 2 * a + 2 * t * (1 - t) * m + t * t * b; best = np.full(np.shape(x), 9.); sg = np.zeros(np.shape(x)); al = np.zeros(np.shape(x))
        for i in range(24):                                                           # nearest point on the curve
            o, d = Q[i], Q[i + 1] - Q[i]; ln = np.hypot(*d); u = np.clip(((x - o[0]) * d[0] + (y - o[1]) * d[1]) / ln ** 2, 0, 1); ex, ey = x - o[0] - u * d[0], y - o[1] - u * d[1]; r = np.hypot(ex, ey); w = r < best
            best = np.where(w, r, best); sg = np.where(w, np.sign(d[0] * ey - d[1] * ex), sg); al = np.where(w, (i + u) / 24, al)
        taper = np.clip(1 - np.abs(2 * al - 1) ** 3, 0, 1) * k; s = best * sg; half = .0045 + .0105 * taper
        cut = np.maximum(cut, taper * np.exp(-(s / (half * .9)) ** 2)); lip = np.maximum(lip, taper * np.exp(-((s - half * 1.35) / (.0050 + .003 * taper)) ** 2)); crumb = np.maximum(crumb, sstep(half * 1.05, half * .72, np.abs(s)) * sstep(.02, .20, taper))
    return cut, lip, crumb
def profile(L, W, H):
    """Half cross-section of the body: share of the way from the top to the foot -> radius and height."""
    a = np.linspace(math.pi / 2, -math.radians(42), 90); rr = np.abs(np.cos(a)) ** .78; zz = np.where(a > 0, .32 + .68 * np.sin(np.maximum(a, 0)) ** 1.05, .32 + .32 * np.sin(np.minimum(a, 0)) / math.sin(math.radians(42)))
    t = np.r_[0, np.cumsum(np.hypot(np.diff(rr) * (L + W) / 4, np.diff(zz) * H))]; return t / t[-1], rr, zz
def solid(n, m=1024):
    """Noise that lives in the space of the loaf, so that crust and flour are not stretched on the steep sides."""
    v, u = np.meshgrid(1 - (np.arange(m) + .5) / m, (np.arange(m) + .5) / m, indexing="ij"); k = v > .5; p, q = (u - CU) / RU, (v - np.where(k, CV[1], CV[0])) / RV; r = np.hypot(p, q); t, rr, zz = profile(L0, W0, .19); e = np.maximum(r, 1e-6); w = np.interp(np.minimum(r, 1), t, rr) + np.maximum(r - 1, 0) * .6
    P = np.stack([p / e * w * L0 / 2, q / e * w * W0 / 2, np.interp(np.minimum(r, 1), t, zz) * .19 + 1.7 * k], -1).reshape(-1, 3).astype(np.float32); out = []
    for f, o, sd in ((8., 4, 8561), (30., 4, 8562), (105., 3, 8563), (46., 2, 8565)):
        a = np.concatenate([fbm3(P[i:i + 65536] * f, sd % 977, o) for i in range(0, len(P), 65536)]).reshape(m, m); g = n // m; b = np.repeat(np.repeat(a, g, 0), g, 1); b = (b + np.roll(b, 1, 0) + np.roll(b, 1, 1) + np.roll(np.roll(b, 1, 0), 1, 1)) / 4; out.append(b / max(np.abs(b).std() * 2.6, 1e-6) * .62)
    return out
def tex_loaves(out, n=2048):
    """Two scored loaves with flour rings from the basket, 0.70 m tile; the strip on the right is the underside."""
    v, u = np.meshgrid(1 - (np.arange(n) + .5) / n, (np.arange(n) + .5) / n, indexing="ij"); (lo, mid, hi, big), fine = solid(n), fbm(n, 330, 330, 2, 8564)
    k = (v > .5).astype(int); p, q = (u - CU) / RU, (v - np.where(k == 1, CV[1], CV[0])) / RV; r = np.hypot(p, q); strip = u > .755; jp, jq = p + .016 * mid + .010 * hi, q + .030 * mid + .020 * hi; A, B = scores(jp, jq, 0), scores(jp, jq, 1); cut, lip, crumb = (np.where(strip, 0, np.where(k == 1, b, a)) for a, b in zip(A, B))
    ring = .5 + .5 * np.sin(2 * math.pi * (r * 6.2 + .16 * lo + .10 * mid)); fl = sstep(.30, 1.05, ring) * sstep(-.25, .55, .8 * lo + .60 * hi + .55 * mid) * sstep(1.02, .80, r); fl = np.clip(.95 * fl + .55 * sstep(.05, .55, mid + .6 * hi) * sstep(1.0, .55, r), 0, 1) * (1 - crumb) * ~strip
    t = np.clip(.50 + .26 * lo + .20 * mid + .10 * hi - .20 * sstep(.62, 1.05, r) + .06 * sstep(.35, .0, r) - .12 * sstep(.25, .8, big), 0, 1); rgb = ramp(t, [(0, (.205, .108, .052)), (.35, (.385, .228, .115)), (.65, (.560, .375, .205)), (1, (.700, .525, .325))])
    rgb = mix(rgb, col(.870, .820, .715), fl * .66); cr = ramp(np.clip(.5 + .35 * hi + .3 * mid + .15 * fine, 0, 1), [(0, (.440, .265, .120)), (.5, (.655, .470, .255)), (1, (.795, .640, .405))]); rgb = mix(rgb, cr, crumb); rgb = mix(rgb, col(.150, .066, .028), np.clip(lip * 1.1 - .45, 0, 1) * (.75 + .3 * hi))
    H = (mid * 1.2 + hi * .55 + np.maximum(big - .15, 0) * 2.4) * (1 - crumb) + crumb * (hi * 1.6 + fine * .5) + fine * .18 + fl * .35 + lip * 1.0 - cut * 1.2; finish(out, "CountryLoaves", TL, rgb * (1 + .05 * fine)[..., None], H, np.clip(.60 + .28 * fl + .22 * crumb + .05 * lo, 0, 1), ao_px=(2, 6, 14))
LOAVES = register_material("M_BM_CountryLoaves", TL, tex_loaves)
def country_loaf(b, c, L, W, H, seed, yaw=0., kind=0, nu=46, nv=34):
    """Domed body on a small foot. The scores are cut into the mesh at the place where the texture shows them."""
    t, rr, zz = profile(L, W, H); U, V = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(-1, 1, nv), indexing="ij"); p, q = U * np.sqrt(1 - V * V / 2), V * np.sqrt(1 - U * U / 2); T = np.minimum(np.hypot(p, q), 1.); R, Z = np.interp(T, t, rr), np.interp(T, t, zz); e = np.maximum(T, 1e-9); P = np.stack([p / e * R * L / 2, q / e * R * W / 2, Z * H], -1)
    cut, lip, crumb = scores(p, q, kind); du, dv = np.gradient(P, axis=0), np.gradient(P, axis=1); N = np.cross(du, dv); N /= np.linalg.norm(N, axis=-1, keepdims=True) + 1e-12; k = H / .19
    lump = noise3(P.reshape(-1, 3) * 7 + seed % 13, seed % 991).reshape(nu, nv); fade = np.clip((1 - T) * 8, 0, 1); P = P + N * ((lump * .010 + .007 * lip * 1.3 - .0115 * cut) * fade * k)[..., None]; P[..., 2] = np.maximum(P[..., 2], 0.)
    I = np.arange(nu * nv).reshape(nu, nv); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); uv = np.stack([CU + p * RU, CV[kind] + q * RV], -1).reshape(-1, 2); X = P.reshape(-1, 3) @ rot("z", yaw).T + np.asarray(c, float); g = np.random.default_rng(seed); G = np.clip(.75 - P.reshape(-1, 3)[:, 2] / (.10 * H) * .75, 0, .75)
    C = np.c_[np.zeros((nu * nv, 2)), G, np.full(nu * nv, g.random())]; b.add(X, F, uv[F], C, LOAVES)
    ed = np.r_[I[:, 0], I[-1, 1:], I[-2::-1, -1], I[0, -2:0:-1]]; E = np.vstack([X[ed], X[ed].mean(0)]); n = len(ed); f = np.stack([np.full(n, n), (np.arange(n) + 1) % n, np.arange(n)], 1); w = (E[:, :2] - E[-1, :2]) @ rot("z", -yaw)[:2, :2].T / TL * .42 + (.875, .5); b.add(E, f, w[f], [0, 0, .8, g.random()], LOAVES); return b
