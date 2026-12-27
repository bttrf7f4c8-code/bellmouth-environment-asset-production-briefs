"""Shared parts of the soft, used and mended home pieces (ORRA-1801 to 2820): quilted, knitted and printed cloth, coats, crumpled cloth, seams and patches.

Rooms: z = 0 is the floor, y = 0 the wall face, everything opens to -Y (Unreal: +Y)."""
from kv_base import *
from home_base import *
from home_base import boards, cloak
from orra_core import worley
from orra_flora import limb, leaves, sprigs, arc, CELL, BARK_OAK, ATLAS
import kit_tint
from kit_tint import tint_instance
CAT = "Homes, textiles and interiors"
LIE = "centre of the underside; it lies on a bed, a shelf or the floor"
WALL = "wall plane (y = 0)"

# =====================================================================================
# Cloths, rugs, pictures (all drawn here)
# =====================================================================================
def tex_quilted(out, n=1024):
    """Plain linen quilted in diamonds of 8.5 cm, 0.36 m."""
    y, x = np.mgrid[0:n, 0:n] / n; w, lo, mid, fine = canvas(n, 5801); u, v = (x + y) * 3 % 1, (x - y) * 3 % 1; e = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * 84.8; puff = np.sin(np.clip(e / 34, 0, 1) * np.pi / 2) ** .8; line = np.minimum(np.minimum(u, 1 - u), np.minimum(v, 1 - v)) * 84.8 < 1.3; dash = np.sin(2 * np.pi * (x * 3 * 12)) > -.35
    cr = np.sin(np.arctan2(v - .5, u - .5) * 8 + 5 * mid) * sstep(16, 2, e); t = np.clip(.50 + .16 * lo + .10 * mid + .10 * fine + .10 * puff, 0, 1); rgb = ramp(t, [(0, (.47, .425, .34)), (1, (.74, .69, .585))]) * (.80 + .20 * puff + .05 * w)[..., None]; rgb = np.where((line & dash)[..., None], rgb * 1.12, rgb); finish(out, "LinenQuilted", .36, rgb, puff * 6.5 + cr * .9 + w * .15 + mid * .3, .93 + .02 * fine, ao_px=(4, 14, 40))
def tex_knit(out, n=1024):
    """Thick hand-knitted wool in plain stitches, 0.24 m: 12 stitches across, 16 rows."""
    y, x = np.mgrid[0:n, 0:n] / n; lo, mid, fine = fbm(n, 4, 4, 4, 5811), fbm(n, 20, 20, 4, 5812), fbm(n, 150, 150, 2, 5813); a = np.abs((x * 12) % 1 - .5) * 2; ph = (y * 16 + a * .95 + .03 * mid) % 1; q = np.clip(1 - np.abs(a - .52) / .50, 0, 1); leg = np.sqrt(np.clip(1 - ((a - .52) / .49) ** 2, 0, 1)) * np.sqrt(np.clip(1 - ((ph - .5) / .52) ** 2, 0, 1)); tw = np.sin(2 * np.pi * (x * 12 * np.where((x * 12) % 1 < .5, -1, 1) * 3 + y * 48)); t = np.clip(.42 + .20 * lo + .14 * mid + .12 * fine + .06 * tw * leg, 0, 1)
    rgb = ramp(t, [(0, (.42, .375, .30)), (1, (.72, .665, .56))]) * (.42 + .62 * leg)[..., None]; finish(out, "WoolKnit", .24, rgb, leg * 6.0 + tw * .35 * leg + fine * .8 + q * .5, .96 + .01 * fine, ao_px=(3, 8, 20))
def tex_sprig(out, n=1024):
    """Linen printed with small sprigs of leaves and berries in rows, 0.6 m."""
    w, lo, mid, fine = canvas(n, 5821); y, x = np.mgrid[0:n, 0:n] / n; N = 8; r = np.floor(y * N).astype(int); X_ = x * N + (r % 2) * .5; c = np.floor(X_).astype(int); p, q = X_ % 1 - .5, .5 - (y * N) % 1; f = np.where((c + r) % 2 == 0, 1., -1.); p = p * f; ca, sa = math.cos(.5), math.sin(.5); p, q = p * ca + q * sa, -p * sa + q * ca
    stem = (np.abs(p - .10 * np.sin(q * 5)) < .013) & (np.abs(q) < .30); leaf = np.zeros((n, n), bool); berry = leaf.copy()
    for k, (z, s_) in enumerate(((-.20, 1), (-.12, -1), (-.03, 1), (.06, -1), (.14, 1), (.22, -1))):
        px = .10 * math.sin(z * 5); L = .15 - .012 * k; a = .75; du, dv = (p - px) * s_, q - z; m, k_ = du * math.cos(a) + dv * math.sin(a), -du * math.sin(a) + dv * math.cos(a); leaf |= ((m - L / 2) / (L / 2)) ** 2 + (k_ / .038) ** 2 < 1
        if k in (1, 4): berry |= np.hypot(du - .20, dv - .12) < .028
    leaf |= ((p - .10) / .034) ** 2 + ((q - .33) / .075) ** 2 < 1; t = np.clip(.55 + .16 * lo + .12 * mid + .10 * fine, 0, 1); rgb = ramp(t, [(0, (.52, .475, .385)), (1, (.77, .725, .62))]); ink = np.clip(.88 + .22 * mid, 0, 1)
    rgb = mix(rgb, col(.24, .31, .22), (leaf | stem) * ink); rgb = mix(rgb, col(.46, .17, .11), berry * ink); finish(out, "LinenSprig", .6, rgb * (.90 + .12 * w)[..., None], w * .3 + mid * .3, .91 + .03 * fine, ao_px=(2, 4))
def tex_pile(out, n=1024):
    """Deep wool pile, single tufts of 9 mm, 0.5 m."""
    d1, d2, rid = worley(n, 58, 5831); lo, mid, fine = fbm(n, 3, 3, 4, 5832), fbm(n, 14, 14, 4, 5833), fbm(n, 240, 240, 2, 5834); h = np.clip(1 - d1 * 1.05, 0, 1) ** .7; t = np.clip(.40 + .22 * lo + .14 * mid + .22 * (rid - .5) + .16 * fine, 0, 1); rgb = ramp(t, [(0, (.42, .375, .295)), (1, (.74, .69, .585))]) * (.45 + .62 * h)[..., None]; finish(out, "RugPile", .5, rgb, h * 6.5 + fine * 1.3 + mid * 1.2, .97 + .01 * fine, ao_px=(2, 6, 16))
def _rug(n, W_, H_, seed): y, x = np.mgrid[0:n, 0:n] / n; g = fbm(n, 3, 3, 5, seed), fbm(n, 18, 18, 5, seed + 1), fbm(n, 220, 240, 2, seed + 2); w = .5 + .5 * np.sin(2 * np.pi * x * round(W_ / .009)) * np.sin(2 * np.pi * y * round(H_ / .0075)); return x * W_ + g[1] * .004, y * H_ + g[0] * .004, g, w
def tex_rug_used(out, n=2048):
    """One whole rug, 1.9 x 1.2 m on the unit square: broad bands with a wave line between them, walked thin along the middle."""
    W_, H_ = 1.9, 1.2; X_, Y_, (lo, mid, fine), w = _rug(n, W_, H_, 5841); q = np.floor(X_ / .012) * .012; k = np.abs(X_ - W_ / 2); band_ = np.digitize(k, [.13, .30, .36, .53, .60, .77, .83]); c = np.array([2, 0, 1, 3, 0, 2, 4, 1])[band_]; z = np.abs((Y_ / .10) % 1 - .5) * .042
    for b0, cc in ((.215, 4), (.445, 0), (.685, 0)): c = np.where(np.abs(k - b0 - z + .010) < .010, cc, c)
    c = np.where((Y_ < .035) | (Y_ > H_ - .035), 1, c); rgb = _pal(c, np.clip(.5 + .30 * lo + .25 * mid, 0, 1), [OAT, RED, SLATE_, SAGE_, OCH]); path_ = np.exp(-((Y_ - H_ * .52 - .07 * np.sin(X_ * 3.1)) / .23) ** 2) * (.70 + .5 * lo) ; bald = sstep(.52, .85, path_ + .35 * mid); warp_ = (.5 + .5 * np.sin(2 * np.pi * Y_ / .006)); cord = ramp(np.clip(.35 + .5 * warp_ + .15 * fine, 0, 1), [(0, (.33, .285, .215)), (1, (.60, .54, .43))])
    rgb = mix(rgb, rgb * .55 + col(.24, .20, .15), np.clip(path_, 0, 1) * .55); rgb = mix(rgb, cord, bald * .85); sp = sstep(.030, .024, np.hypot(X_ - 1.38, (Y_ - .80) * 1.2) + .010 * mid) * .5 + sstep(.012, .008, np.hypot(X_ - 1.46, Y_ - .77)) * .5; rgb = mix(rgb, rgb * .50, np.clip(sp, 0, 1)); finish(out, "RugWalked", 1.5, rgb * (.80 + .26 * w)[..., None], w * (1.3 - .9 * bald) - bald * 1.6 + mid * .5 + warp_ * bald * .5, .94 + .02 * fine, ao_px=(2, 6, 16))
def tex_woven_view(out, n=1024):
    """Woven picture in thick wool, 0.44 m: a bay between hills with one sail, in flat steps of colour."""
    y0, x0 = np.mgrid[0:n, 0:n] / n; y, x = (np.floor(y0 * 92) + .5) / 92, (np.floor(x0 * 100) + .5) / 100; lo, mid, fine = fbm(n, 4, 4, 4, 5851), fbm(n, 30, 30, 3, 5852), fbm(n, 200, 200, 2, 5853); sd = np.hypot(x - .62, y - .46); k = np.floor(np.clip((.52 - y) * 1.5 + sd * .35, 0, .999) * 6) / 5; rgb = ramp(k, [(0, (.78, .58, .34)), (.35, (.60, .47, .38)), (.7, (.40, .39, .42)), (1, (.27, .31, .36))]); rgb = np.where((sd < .075)[..., None], col(.86, .70, .42), rgb)
    for h, c in ((.44 + .05 * np.sin(x * 7 + 1), (.36, .36, .39)), (.50 - .13 * np.clip(.42 - x, 0, 1) + .02 * np.sin(x * 15), (.24, .285, .25))): rgb = np.where(((y > h) & (y < .56) & ((x < .47) | (x > .80) | (h.min() < .4)))[..., None], np.array(c), rgb)
    sea = np.floor(np.clip((y - .53) / .30, 0, .999) * 4) / 3; rgb = np.where((y > .53)[..., None], ramp(sea, [(0, (.52, .44, .35)), (.5, (.29, .335, .345)), (1, (.16, .22, .25))]), rgb); rgb = np.where(((y > .54) & (np.abs(x - .62) < .012 + .05 * (y - .53)) & (np.floor(y0 * 92) % 3 > 0))[..., None], col(.80, .62, .37), rgb)
    rgb = np.where((_poly(x, y, [(.34, .40), (.45, .665), (.34, .69)]) | _poly(x, y, [(.325, .47), (.325, .69), (.27, .68)]))[..., None], col(.42, .17, .11), rgb); rgb = np.where(_poly(x, y, [(.25, .70), (.47, .69), (.43, .75), (.28, .75)])[..., None], col(.17, .15, .12), rgb); sh = .84 + .05 * np.sin(x * 5 + .4); rgb = np.where((y > sh)[..., None], np.where((np.floor((x * 2 + y) * 14) % 3 == 0)[..., None], col(.36, .35, .19), col(.22, .245, .14)), rgb)
    rib = np.abs(np.sin(np.pi * (y0 * 92))); weft = .5 + .5 * np.sin(2 * np.pi * (x0 * 100 + .5 * np.floor(y0 * 92))); h_ = rib ** .6 * (.65 + .35 * weft); rgb = rgb * (.94 + .20 * mid + .10 * fine)[..., None] * (.62 + .42 * h_)[..., None]; finish(out, "WovenView", .44, np.clip(rgb, .02, .98), h_ * 2.4 + fine * .5, .95 + .02 * fine, ao_px=(2, 6))
def tex_old_view(out, n=1024):
    """Old oil picture, 0.62 x 0.46 m on the unit square: mill and causeway at the water under brown varnish with fine cracks, bleached at the top."""
    y, x = np.mgrid[0:n, 0:n] / n; g = lambda s, fx=6, fy=4, o=5: fbm(n, fx, fy, o, 5860 + s); br = g(3, 90, 24, 3) * .06 + g(4, 40, 90, 3) * .05; rgb = _sky(x, y, br, g, (.30, .50), .56, 1.35); sea = ramp(np.clip((y - .56) / .4 + .3 * g(5, 10, 60, 4) + br, 0, 1), [(0, (.50, .44, .35)), (.4, (.27, .29, .28)), (1, (.13, .16, .165))]); rgb = np.where((y > .56)[..., None], sea, rgb); p = .54 - .10 * np.clip((x - .45) / .5, 0, 1) + .015 * g(6, 12, 8)[0]; rgb = np.where(((y > p) & (y < .60) & (x > .42))[..., None], col(.255, .25, .20) * (1 + br * 4)[..., None], rgb)
    tw = _poly(x, y, [(.70, .20), (.80, .20), (.83, .50), (.67, .50)]); rgb = np.where(tw[..., None], ramp(np.clip((x - .67) / .16, 0, 1), [(0, (.62, .53, .40)), (1, (.27, .24, .20))]), rgb); rgb = np.where(_poly(x, y, [(.69, .20), (.81, .20), (.75, .115)])[..., None], col(.26, .13, .09), rgb)
    for a in (.5, 2.07, 3.64, 5.21): d, e = (x - .715) * 1.35 * math.cos(a) + (y - .225) * math.sin(a), -(x - .715) * 1.35 * math.sin(a) + (y - .225) * math.cos(a); rgb = np.where(((d > 0) & (d < .20) & (np.abs(e) < .004))[..., None], col(.16, .12, .09), rgb); rgb = np.where(((d > .05) & (d < .20) & (e > 0) & (e < .034))[..., None], col(.46, .38, .27), rgb)
    for k in range(5): cx = .18 + k * .105; m = (y > .545) & (y < .615) & (np.abs(x - cx) < .056); a_ = ((x - cx) / .034) ** 2 + ((y - .620) / .045) ** 2 < 1; rgb = np.where((m & ~a_)[..., None], col(.42, .36, .27) * (1 + br * 4)[..., None], rgb)
    rgb = _boat(rgb, x, y, (.36, .74), .085, 1.35, br); sh = .90 + .05 * np.sin(x * 4 + 2) + .015 * g(10, 24, 8)[0]; rgb = np.where((y > sh)[..., None], ramp(np.clip(.4 + .5 * g(11, 60, 40), 0, 1), [(0, (.10, .11, .07)), (1, (.32, .28, .14))]), rgb)
    F1, F2, I = worley(n, 34, 5861); f1, f2, _ = worley(n, 90, 5862); crack = np.maximum(sstep(.055, .015, F2 - F1), .55 * sstep(.05, .015, f2 - f1) * (g(12) > .05)); rgb = rgb * col(.94, .80, .56) * .88; bl = sstep(.24, .02, y + .06 * g(13, 3, 2)) * .45; rgb = mix(rgb, col(.66, .60, .48), bl); rgb = mix(rgb, col(.12, .09, .06), crack * .62); chip = (I > .975) & (F2 - F1 > .10); rgb = np.where(chip[..., None], col(.62, .56, .45), rgb); finish(out, "PaintedOld", .62, np.clip(rgb, .02, .98).astype(np.float32), br * 4 - crack * .5 - chip * .5 + (I - .5) * .25, .42 + .20 * crack + .10 * bl, ao_px=(2, 5))
from home_base import _pal, _sky, _poly, _boat
QUILTED = register_material("M_BM_LinenQuilted", .36, tex_quilted); KNIT = register_material("M_BM_WoolKnit", .24, tex_knit); SPRIG = register_material("M_BM_LinenSprig", .6, tex_sprig); PILE = register_material("M_BM_RugPile", .5, tex_pile); RUGW = register_material("M_BM_RugWalked", 1.5, tex_rug_used); WVIEW = register_material("M_BM_WovenView", .44, tex_woven_view); OVIEW = register_material("M_BM_PaintedOld", .62, tex_old_view)
QSAGE = tint_instance(QUILTED, "Sage", (.49, .60, .63), False); QSLATE = tint_instance(QUILTED, "Slate", (.34, .47, .56), False); QOCH = tint_instance(QUILTED, "Ochre", (.90, .62, .30), False); QCLAY = tint_instance(QUILTED, "Clay", (.66, .34, .25), False)
KSAGE = tint_instance(KNIT, "Sage", (.49, .60, .63), False); KSLATE = tint_instance(KNIT, "Slate", (.34, .47, .56), False); KCLAY = tint_instance(KNIT, "Clay", (.66, .34, .25), False); PSAGE = tint_instance(PILE, "Sage", (.49, .60, .63), False); PCLAY = tint_instance(PILE, "Clay", (.66, .34, .25), False)
CLAYL = tint_instance(FLAX, "Clay", (.66, .34, .25), False); GREYL = tint_instance(FLAX, "Washed", (1.10, 1.14, 1.18), False)
# worn, old and new joinery
WJ = dict(step=(.13, .05, .05), r=.008, amp=.0016, chips=.004, grime=.50); NJ = dict(step=(.18, .06, .06), r=.003, amp=.0004, chips=.0008, grime=.18)
NEWT = TNEW                                                                                # fresh timber of a repair

# =====================================================================================
# Cloth
# =====================================================================================
def cushion(b, c, L, W, H, seed, mat, cord=None, M=None, power=4.6, puff=.012, tufts=None, r=.0052):
    """Stuffed cushion with a corded seam all round; c = centre of the underside, M turns it about that point."""
    q = PBuf(); pillow_body(q, (0, 0, H / 2), L, W, H, seed, mat, power=power, puff=puff, wrinkle=.004); a = np.arange(72) * 2 * np.pi / 72; E = superell(L / 2 + .001, W / 2 + .001, power, 72); tube(q, np.c_[E, 0 * a + H / 2 + .0015 * np.sin(5 * a)], r, cord or FLAX, 7, seed + 1, closed=True)
    for i, (x, y) in enumerate(tufts or []): rnd(q, [(0, 0), (.012, 0), (.013, .003), (.009, .007), (0, .008)], (x, y, H - .010), cord or FLAX, key_seed(seed, "t", i), 14)
    return b.merge(q.xform(np.eye(3) if M is None else M, A(c, float)))
def pads(b, poly, H, seed, mat, c=(0, 0, 0), dome=.012, edge=.030, cord=None, dents=(), n=132, m=16, M=None, side=None):
    """Upholstered pad over any outline seen from its middle (poly counter-clockwise, metres): flat below, soft edge, slightly domed. dents = (x, y, radius, depth)."""
    P = A(poly, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.roll(P, -1, 0) - P, axis=1))]; t = np.arange(n) * d[-1] / n; Q = np.vstack([P, P[:1]]); E = np.stack([np.interp(t, d, Q[:, k]) for k in (0, 1)], 1)
    for _ in range(2): E = .25 * np.roll(E, 1, 0) + .5 * E + .25 * np.roll(E, -1, 0)                                      # corners as soft as a sewn cover
    o = E.mean(0); e = min(edge, H * .48); w1 = np.roll(P, -1, 0) - P; w1 = np.stack([w1[:, 1], -w1[:, 0]], 1); w1 /= np.linalg.norm(w1, axis=1)[:, None]; w0 = np.roll(w1, 1, 0); I = P - e * (w0 + w1) / (1 + (w0 * w1).sum(1))[:, None]; I = np.vstack([I, I[:1]]); I = np.stack([np.interp(t, d, I[:, k]) for k in (0, 1)], 1)      # outline of the flat top: mitred, so that nothing folds over in the corners
    for _ in range(2): I = .25 * np.roll(I, 1, 0) + .5 * I + .25 * np.roll(I, -1, 0)
    N = (E - I) / e; a = np.linspace(0, np.pi / 2, 5); rows = [(E - N * e, 0 * t)] + [(E - N * e * (1 - math.sin(q)), 0 * t + e * (1 - math.cos(q))) for q in a[1:]] + [(E - N * e * (1 - math.cos(q)), 0 * t + H - e + e * math.sin(q)) for q in a]
    top = rows[-1][0]; ks = np.linspace(0, 1, m + 1)[1:]; nz = lambda p: noise3(np.c_[p * 9, 0 * p[:, 0] + seed % 83], seed % 97)
    for k in ks[:-1]: p = top + (o - top) * k; z = H + dome * (1 - (1 - k) ** 2.4) + .0030 * nz(p) * min(1, k * 4); rows.append((p, sum((-dd * np.exp(-((p[:, 0] - x) ** 2 + (p[:, 1] - y) ** 2) / r_ ** 2) for x, y, r_, dd in dents), z)))
    V = np.vstack([np.c_[p, z] for p, z in rows] + [[[*o, H + dome - sum(dd * math.exp(-((o[0] - x) ** 2 + (o[1] - y) ** 2) / r_ ** 2) for x, y, r_, dd in dents)]], [[*o, 0.]]]); R_ = len(rows); i = np.arange(n); j = (i + 1) % n; F = [np.stack([k * n + i, k * n + j, (k + 1) * n + j, (k + 1) * n + i], 1) for k in range(R_ - 1)]; ct, cb = R_ * n, R_ * n + 1
    F += [np.stack([(R_ - 1) * n + i, (R_ - 1) * n + j, 0 * i + ct, 0 * i - 1], 1), np.stack([j, i, 0 * i + cb, 0 * i - 1], 1)]; F = np.vstack(F); T_ = TILE_M[mat]; uv = V[:, :2] / T_; per = t / T_
    U = uv[np.where(F >= 0, F, F[:, :1])].copy(); sk = np.repeat(np.arange(R_ + 1), n)[:len(F)]; lat = (sk >= 1) & (sk < 8); fi = np.arange(len(F)) % n; q0, q1 = per[fi], per[fi] + d[-1] / n / T_
    for k_, u_ in ((0, q0), (1, q1), (2, q1), (3, q0)): U[lat, k_, 0] = u_[lat]; U[lat, k_, 1] = V[F[lat, k_], 2] / T_
    q = PBuf(); q.add(V, F, U, vcol(V, seed, .25), mat)
    if cord: [tube(q, np.c_[E - N * e * .30, 0 * t + z], .0050, cord, 7, seed + int(z * 1e4), closed=True) for z in ((e * .16, H - e * .16) if side is None else (H - e * .16,))]
    return b.merge(q.xform(np.eye(3) if M is None else M, A(c, float)))
def gsheet(b, fn, us, vs, mat, seed, t=.004, **k): return sheet(b, A([[fn(u, v) for v in vs] for u in us]), mat, seed, t, **k)
def over(b, x0, x1, y, z, L1, L2, mat, seed, r=.014, t=.004, amp=.007, folds=2.4, sway=.006, nx=31, hem=None):
    """Cloth over a rail along X at (y, z): the front end hangs L1 towards -Y, the back end L2."""
    r = r + t / 2 + .0006; a = np.linspace(np.pi, 0, 9); P = [(-r, -q) for q in np.linspace(L1, .012, max(8, int(L1 / .035)))] + [(r * math.cos(k), r * math.sin(k)) for k in a] + [(r, -q) for q in np.linspace(.012, L2, max(6, int(L2 / .035)))]; u = np.linspace(0, 1, nx); g = np.random.default_rng(seed); ph = g.uniform(0, 6, 3); m = len(P)
    def f(q, j): dy, dz = P[j]; k = min(1, abs(dz) / .16) if dz < 0 else 0; s = -1 if dy < 0 else 1; o = amp * k * (1 + math.sin(q * folds * 6.283 + ph[0] + dz * 1.5) + .4 * math.sin(q * folds * 15 + ph[1])); return (x0 + (x1 - x0) * (.5 + (q - .5) * (1 - .05 * k)) + sway * k * math.sin(dz * 6 + ph[2]), y + dy + s * o * .8, z + dz + (sway * math.sin(q * 5 + ph[1]) if j in (0, m - 1) else 0))
    G = A([[f(q, j) for j in range(m)] for q in u]); sheet(b, G, mat, seed, t)
    if hem: [tube(b, G[:, j], t * .75, hem, 6, seed + j) for j in (0, m - 1)]
    return G
def rumple(b, c, rx, ry, H, seed, mat, n=44, t=.004, k=1., yaw=0., flat=.35):
    """Cloth thrown down in a heap: soft ridges that run out to an uneven edge on the ground."""
    g = np.random.default_rng(seed); s = np.linspace(-1, 1, n); U_, V_ = np.meshgrid(s, s, indexing="ij"); x, y = U_ * np.sqrt(1 - V_ ** 2 / 2), V_ * np.sqrt(1 - U_ ** 2 / 2); r = np.hypot(x, y); sh = lambda sc, o: noise3(np.stack([x * rx * sc, y * ry * sc, 0 * x + o], -1).reshape(-1, 3), seed % 97).reshape(x.shape); w = sh(3.2, 1.) * .35; ridge = 1 - np.abs(np.sin((x * math.cos(.6) * rx + y * math.sin(.6) * ry) * 13 * k + 5 * w + g.uniform(0, 6))) ** 1.0; rid2 = 1 - np.abs(np.sin((y * ry - x * rx * .7) * 19 * k + 4 * sh(4., 3.)))
    env = np.clip(1 - r ** 2.4, 0, 1); z = H * env ** .55 * (flat + .40 * ridge + .28 * rid2 + .25 * sh(5., 7.)); z = np.maximum(z, 0) + t * .55; a = np.arctan2(y, x); e = 1 + .10 * np.sin(3 * a + g.uniform(0, 6)) + .05 * np.sin(7 * a + 1); G = np.stack([x * rx * e + .012 * sh(9., 11.) * env, y * ry * e + .012 * sh(9., 13.) * env, z], -1); q = PBuf(); sheet(q, G, mat, seed, t); return b.merge(q.xform(rot("z", yaw), A(c, float)))
def frill(b, P, N, w, seed, mat, waves=40, amp=.006, up=None, t=.0016, r0=.0):
    """Gathered strip sewn along the closed line P, standing out along N (unit vectors); the waves grow towards the free edge."""
    P, N = A(P, float), A(N, float); n = waves * 6; i = np.arange(n + 1) / n * len(P); ii = np.floor(i).astype(int); f = (i - ii)[:, None]; L = lambda Q: Q[ii % len(P)] * (1 - f) + Q[(ii + 1) % len(P)] * f; p, nn = L(P), L(N); U_ = A(up if up is not None else Z, float); a = np.arange(n + 1) / n * waves * 2 * np.pi; g = np.random.default_rng(seed); ph = .5 * np.sin(a / 7 + g.uniform(0, 6))
    G = np.stack([p + nn * (r0 + w * k) + U_ * (amp * k * np.sin(a + ph))[:, None] for k in np.linspace(0, 1, 5)], 1); return sheet(b, G, mat, seed, t)
def tie_bow(b, p, e, n, seed, mat, s=1., w=.016, tails=.09):
    """Ribbon bow: loops along +-e, tails hanging along -up; n points away from the cloth."""
    p, e, n = A(p, float), unit(e), unit(n); d = np.cross(e, n); d = d if d[2] < 0 or abs(d[2]) < .1 else -d
    for k in (-1, 1):
        a = np.linspace(0, 2 * np.pi, 19); R_ = .032 * s; q = p + n * .004 + (e * k)[None] * (R_ * (1 - np.cos(a)) * .9)[:, None] + n[None] * (R_ * .55 * np.sin(a))[:, None] + d[None] * (.006 * s * np.sin(a / 2))[:, None]; q = q + n * np.maximum(0, .003 - ((q - p) @ n))[:, None]; T_ = nrm_rows(np.gradient(q, axis=0)); S_ = np.broadcast_to(d, q.shape); sweep(b, q, S_, np.cross(T_, S_), w * s, .0014, mat, key_seed(seed, "l", k), 8, 5., .25)
        q = path(key_seed(seed, "t", k), [p + n * .005, p + e * k * .014 * s + d * tails * s * .35 + n * .007, p + e * k * .026 * s + d * tails * s + n * .004], 0, 12); T_ = nrm_rows(np.gradient(q, axis=0)); S_ = nrm_rows(np.cross(T_, n)); sweep(b, q, S_, np.cross(S_, T_), w * s * .92, .0013, mat, key_seed(seed, "u", k), 8, 5., .25)
    blob(b, p + n * .006, (.010 * s, .010 * s, .010 * s), mat, seed, 2, .08); return b
def stitch(b, P, N, seed, every=.016, L=.010, r=.0011, mat=FLAX, cross=None):
    """Hand stitches along the line P on a surface with normals N; cross = whip stitches across the line, half as long on each side."""
    P = A(P, float); N = np.broadcast_to(A(N, float), P.shape); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = max(2, int(s[-1] / every)); g = np.random.default_rng(seed)
    for i, q in enumerate((np.arange(m) + .5) * s[-1] / m):
        k = min(np.searchsorted(s, q, side="right") - 1, len(P) - 2); f = (q - s[k]) / max(s[k + 1] - s[k], 1e-9); p = P[k] * (1 - f) + P[k + 1] * f; n = unit(N[k] * (1 - f) + N[k + 1] * f); e = unit(P[k + 1] - P[k]); d = e if cross is None else unit(np.cross(n, e) + e * .45); h = L * g.uniform(.85, 1.15) / 2; tube(b, [p - d * h - n * r * .8, p - d * h * .5 + n * r * .7, p + d * h * .5 + n * r * .7, p + d * h - n * r * .8], r, mat, 5, key_seed(seed, i))
    return b
def cpatch(b, fn, u0, u1, v0, v1, mat, seed, nrm, t=.0022, n=8, thread=FLAX, whip=True, wob=.004):
    """Square of cloth sewn on: fn(u, v) = point on the surface, nrm = its normal (one vector or fn). Edges are a little crooked, stitches all round."""
    N_ = nrm if callable(nrm) else (lambda u, v: A(nrm, float)); g = np.random.default_rng(seed); j = g.uniform(-wob, wob, (4, 2)); f2 = lambda p, q: (u0 + (u1 - u0) * p + j[0, 0] * (1 - q) * (1 - p) + j[1, 0] * (1 - q) * p + j[2, 0] * q * p + j[3, 0] * q * (1 - p), v0 + (v1 - v0) * q + j[0, 1] * (1 - q) * (1 - p) + j[1, 1] * (1 - q) * p + j[2, 1] * q * p + j[3, 1] * q * (1 - p)); k = np.linspace(0, 1, n)
    P = lambda p, q, h: A(fn(*f2(p, q)), float) + unit(N_(*f2(p, q))) * h; G = A([[P(p, q, t * .8) for q in k] for p in k]); s = np.cross(G[1, 0] - G[0, 0], G[0, 1] - G[0, 0]) @ A(N_(u0, v0), float); sheet(b, G if s > 0 else G[::-1], mat, seed, t)
    rim_ = [(p, 0.) for p in k] + [(1., q) for q in k[1:]] + [(p, 1.) for p in k[::-1][1:]] + [(0., q) for q in k[::-1][1:]]; i_ = .97 if whip else .93; C_ = [(.5 + (p - .5) * i_, .5 + (q - .5) * i_) for p, q in rim_]; stitch(b, [P(p, q, t * 1.3) for p, q in C_], [unit(N_(*f2(p, q))) for p, q in C_], seed + 1, .015, .010, .0010, thread, True if whip else None); return b
def coat(b, p, W, H, seed, mat, D=.15, arms=.62, collar=True, wall=-.004):
    """Coat hung by its loop at p on a hook: slumped shoulders, folds that open downwards, sleeves, collar. The wall is the plane y = wall."""
    n, m = 48, 20; th = np.linspace(0, 2 * np.pi, n + 1); k = np.r_[np.linspace(0, .2, 9), np.linspace(.2, 1, m - 8)[1:]]; g = np.random.default_rng(seed); ph = g.uniform(0, 6); p = A(p, float); rows = []
    for q in k: rx = np.interp(q, [0, .03, .09, .16, .30, .55, 1], [.040, .078, .150, .188, .190, .200, W / 2]); ry = np.interp(q, [0, .04, .12, .3, 1], [.024, .040, .056, .062, D / 2]); a = np.interp(q, [0, .15, .5, 1], [.03, .06, .14, .24]); f = 1 + a * (np.cos(7 * th + ph + .9 * q) + .45 * np.cos(12 * th + 2 * ph)); rows.append(np.stack([p[0] + rx * (1 + (f - 1) * .5) * np.cos(th) + .014 * math.sin(q * 4 + ph), np.minimum(p[1] - ry * .55 + ry * f * np.sin(th), wall - .002), p[2] - q * H + (.012 * np.cos(7 * th + ph) + .010 * np.cos(2 * th)) * q ** 3], 1))
    sheet(b, np.stack(rows, 1)[::-1], mat, seed, .0045)
    for s in (-1, 1) if arms else (): a0 = p + A([s * .165, -.050, -.135]); q = path(seed + s, [a0, a0 + A([s * .042, -.004, -.10]), a0 + A([s * .050, -.012, -arms * H * .45]), a0 + A([s * .036, -.026, -arms * H])], .004, 16); V0 = len(b.V); tube(b, q, np.interp(np.linspace(0, 1, 16), [0, .12, .5, 1], [.030, .050, .047, .040]), mat, 14, key_seed(seed, s), amp=.004, freq=14); band(b, .0405, -.02, .02, .003, seed + s, O=q[-1] + A([0, 0, .03]), n=18, mat=mat)
    if collar: a = np.linspace(-.25 * np.pi, 1.25 * np.pi, 25) + np.pi; G = A([[(p[0] + rx * math.cos(t), min(p[1] - .020 + ry * math.sin(t), wall - .002), p[2] + z) for rx, ry, z in ((.050, .030, -.016), (.058, .036, .012), (.080, .050, .002), (.098, .062, -.040))] for t in a]); sheet(b, G[::-1], mat, seed + 5, .005)
    return b
def upright(b, fr, u, v0, v1, w, t, mat, seed, **k): O, R = fr; P = lambda u, v, q: A(O, float) + A(R, float) @ A([u, v, q]); return beam(b, P(u, v0, -t / 2), P(u, v1, -t / 2), t, w, mat, seed, up=A(R, float)[:, 0], **{**CK, **k})
def rail(b, fr, u0, u1, v, h, t, mat, seed, **k): O, R = fr; P = lambda u, v, q: A(O, float) + A(R, float) @ A([u, v, q]); return beam(b, P(u0, v, -t / 2), P(u1, v, -t / 2), t, h, mat, seed, up=A(R, float)[:, 1], **{**CK, **k})
def pt(fr, u, v, w=0.): return A(fr[0], float) + A(fr[1], float) @ A([u, v, w])
def knob_(b, p, n, seed, mat=OILED, s=1.): return rnd(b, [(0, 0), (.009 * s, 0), (.008 * s, .010 * s), (.017 * s, .018 * s), (.020 * s, .026 * s), (.014 * s, .033 * s), (0, .035 * s)], p, mat, seed, 20, axis=n)
def butter(b, p, d, n, seed, L=.062, w=.034, mat=TNEW, t=.006):
    """Butterfly key let into a crack: d = across the crack, n = surface normal."""
    d, n = unit(d), unit(n); prism(b, ccw([(-L / 2, -w / 2), (0, -w * .20), (L / 2, -w / 2), (L / 2, w / 2), (0, w * .20), (-L / 2, w / 2)]), (A(p, float) + n * .0012, np.stack([d, np.cross(n, d), n], 1)), t, mat, seed, grime=.2); return b
