"""Cloth, leather, rush, books and small hand tools for the homes and workshop kits."""
import math
import numpy as np
import orra_core as core
from orra_core import *
from orra_props import *
from orra_plants import path
from orra_fittings import *
from orra_rooms import *

# =====================================================================================
# Textures (all synthesised, no photos)
# =====================================================================================
def _weave(n, seed): return canvas(n, seed)
def tex_wool(out, n=1024):
    """Hand-woven blanket cloth, clay red and cream lozenges on oat, 1 m."""
    w, lo, mid, fine = _weave(n, 1201); y, x = np.mgrid[0:n, 0:n] / n; y = y + mid * .003; x = x + lo * .002; k = 5
    d = np.abs((x * k) % 1 - .5) + np.abs((y * k) % 1 - .5); loz = sstep(.045, .025, np.abs(d - .30)); core_ = sstep(.11, .09, d); band_ = (np.abs((y * k) % 1 - .02) < .018) | (np.abs((y * k) % 1 - .98) < .018)
    a = ramp(np.clip(.5 + .3 * lo + .25 * mid, 0, 1), [(0, (.43, .375, .285)), (1, (.645, .585, .475))]); red = ramp(np.clip(.5 + .3 * lo + .3 * mid, 0, 1), [(0, (.255, .100, .070)), (1, (.420, .185, .130))]); sl = ramp(np.clip(.5 + .4 * mid, 0, 1), [(0, (.125, .165, .185)), (1, (.225, .275, .295))])
    rgb = mix(mix(a, red, np.clip(loz + band_, 0, 1).astype(np.float32)), sl, core_.astype(np.float32)); finish(out, "WoolBlanket", 1., rgb * (.86 + .18 * w)[..., None], w * .45 + mid * .5 + fine * .25, .93 + .03 * fine, ao_px=(2, 5))
def tex_linen(out, n=1024):
    """Plain linen dyed a faded clay red, slubs along U, 1 m."""
    w, lo, mid, fine = _weave(n, 1211); slub = fbm(n, 3, 200, 3, 1214); t = np.clip(.5 + .24 * lo + .2 * mid + .2 * slub, 0, 1); rgb = ramp(t, [(0, (.275, .125, .092)), (.5, (.400, .205, .155)), (1, (.520, .300, .235))]); finish(out, "LinenClay", 1., rgb * (.88 + .14 * w)[..., None], w * .20 + slub * .25 + mid * .15, .90 + .04 * fine, ao_px=(2, 4))
def tex_leather(out, n=1024):
    """Vegetable-tanned leather, worn, .5 m."""
    d1, d2, cid = worley(n, 90, 1221); g = sstep(.0, .35, d2 - d1); lo, mid, fine = fbm(n, 3, 3, 5, 1222), fbm(n, 14, 14, 5, 1223), fbm(n, 150, 150, 2, 1224); t = np.clip(.5 + .30 * lo + .24 * mid + .10 * g + .08 * fine, 0, 1); rgb = ramp(t, [(0, (.110, .062, .036)), (.5, (.215, .125, .072)), (1, (.350, .225, .140))]); finish(out, "LeatherTan", .5, rgb, g * .16 + mid * .3 + fine * .05, .56 + .12 * mid + .06 * (1 - g), ao_px=(2, 4))
def tex_brown_copper(out, n=1024):
    """Copper sheet browned by years of heat and smoke, a few brighter rubbed places, 1 m."""
    lo, mid, fine = fbm(n, 3, 3, 5, 1291), fbm(n, 13, 13, 5, 1292), fbm(n, 8, 240, 2, 1293); t = np.clip(.42 + .30 * lo + .20 * mid + .05 * fine, 0, 1); rgb = ramp(t, [(0, (.062, .040, .032)), (.45, (.150, .086, .060)), (.8, (.255, .142, .094)), (1, (.420, .235, .155))]); soot = sstep(.10, .50, fbm(n, 5, 5, 5, 1294)); finish(out, "CopperBrowned", 1., mix(rgb, col(.055, .046, .042), soot * .5), mid * .3 + fine * .08, .46 + .16 * soot - .12 * t + .04 * fine, .92 - .25 * soot, ao_px=(2, 6))
def tex_rush(out, n=512):
    """Twisted rush cord, .25 m."""
    y, x = np.mgrid[0:n, 0:n] / n; s = .5 + .5 * np.sin(2 * np.pi * (x * 18 + y * 6)); f = fbm(n, 4, 90, 3, 1231); lo = fbm(n, 3, 3, 4, 1232); t = np.clip(.45 + .28 * lo + .22 * f + .18 * (s - .5), 0, 1); rgb = ramp(t, [(0, (.255, .205, .115)), (.5, (.430, .360, .215)), (1, (.585, .515, .340))]); finish(out, "RushCord", .25, rgb, s * .9 + f * .3, .78 + .06 * f, ao_px=(2, 5))
def tex_rug(out, n=2048):
    """One whole rug, 2.0 x 1.35 m on the unit square: tide lines, lozenges and a stepped border, our own pattern."""
    y, x = np.mgrid[0:n, 0:n] / n; X_, Y_ = x * 2.0, y * 1.35; k1, k2 = 2.0 / .0085, 1.35 / .0065; w = .5 + .5 * np.sin(2 * np.pi * (x * round(k1))) * np.sin(2 * np.pi * (y * round(k2))); lo, mid, fine = fbm(n, 3, 3, 5, 1241), fbm(n, 18, 18, 5, 1242), fbm(n, 220, 300, 2, 1243); q = lambda v, s: np.floor(v / s) * s                     # pattern edges step with the weft
    Xq, Yq = q(X_ + mid * .003, .0085), q(Y_ + lo * .003, .0130); e = np.minimum(np.minimum(Xq, 2.0 - Xq), np.minimum(Yq, 1.35 - Yq)); c = np.zeros((n, n), np.int8)
    c[e < .055] = 1; c[(e >= .055) & (e < .075)] = 3; b_ = (e >= .075) & (e < .215); u = np.where(np.minimum(Xq, 2.0 - Xq) <= np.minimum(Yq, 1.35 - Yq), Yq, Xq); st = np.abs(((u + .06) / .135) % 1 - .5) * 2; c[b_] = np.where((e - .075)[b_] / .14 < (.18 + .62 * st)[b_], 2, 0); c[(e >= .215) & (e < .235)] = 3
    f = e >= .235; cx, cy = Xq - 1.0, Yq - .675; wave = np.sin(cx * 2 * np.pi / .306) * .030; rows = ((cy + wave) / .110) % 1; c[f] = np.where(rows < .36, 1, np.where(rows < .50, 0, np.where(rows < .86, 2, 0)))[f]
    for k in (-1, 0, 1): d = np.abs(cx - k * .46) / .235 + np.abs(cy) / .300; c[f & (d < 1.)] = 0; c[f & (d < .90)] = 3; c[f & (d < .72)] = 0; c[f & (d < .60)] = 1; c[f & (d < .34)] = 2; c[f & (d < .14)] = 0
    P = [ramp(np.clip(.5 + .3 * lo + .25 * mid, 0, 1), s) for s in ([(0, (.46, .41, .32)), (1, (.68, .63, .53))], [(0, (.235, .095, .068)), (1, (.395, .180, .130))], [(0, (.135, .200, .175)), (1, (.260, .340, .300))], [(0, (.105, .135, .155)), (1, (.190, .235, .260))])]; rgb = np.zeros((n, n, 3), np.float32)
    for i in range(4): rgb[c == i] = P[i][c == i]
    abr = 1 + .06 * fbm(n, 1, 40, 3, 1244)[..., None]; wear = sstep(.10, .5, fbm(n, 3, 4, 5, 1245)); rgb = mix(rgb * abr, col(.47, .41, .33), wear * .22); finish(out, "RugTideLines", 1.65, rgb * (.82 + .24 * w)[..., None], w * 1.1 + mid * .4 + fine * .3, .95 + .02 * fine, ao_px=(2, 5))
DYES = [(.31, .105, .075), (.40, .235, .130), (.52, .455, .335), (.200, .270, .205), (.135, .195, .215), (.205, .130, .115), (.46, .345, .175), (.110, .120, .130)]
def tex_dyed(out, n=1024):
    """Atlas of 8 dye columns. Upper half: book cloth with blind bands across; lower half: wound thread."""
    y, x = np.mgrid[0:n, 0:n] / n; w, lo, mid, fine = _weave(n, 1251); c = np.minimum((x * 8).astype(int), 7); base = np.array(DYES, np.float32)[c]; up = y < .5; v = (y * 2) % 1; wound = .5 + .5 * np.sin(2 * np.pi * (v * 64 + x * 8 * 2)); bands = np.zeros((n, n), np.float32)
    for a in (.10, .13, .30, .72, .75, .90): bands = np.maximum(bands, sstep(.006, .003, np.abs(v - a)))
    gold = sstep(.030, .026, np.abs(v - .215)) * (sstep(.3, .32, (x * 8) % 1) * sstep(.70, .68, (x * 8) % 1)) * (np.sin(v * 2 * np.pi * 60) > -.2); t = (1 + .22 * lo + .22 * mid + .10 * fine)[..., None]; rub = sstep(.18, .55, fbm(n, 24, 14, 5, 1256))
    A_ = mix(base * t * (.92 + .10 * w)[..., None], col(.50, .43, .32), np.clip(rub * .25 + .55 * bands * .6 + .8 * gold, 0, 1)); B_ = base * t * (.70 + .45 * wound)[..., None]; rgb = np.where(up[..., None], A_, B_); H = np.where(up, w * .15 - bands * .5 + mid * .15, wound * .9); finish(out, "DyedClothAtlas", 1., rgb, H, np.where(up, .84, .74) + .04 * fine, ao_px=(2, 4))
def tex_landscape(out, n=1024):
    """Painted coast under a low amber sun, original, for picture frames; the picture fills the unit square, 4:3."""
    y, x = np.mgrid[0:n, 0:n] / n; g = lambda s, fx=4, fy=4, o=5: fbm(n, fx, fy, o, s); br = g(1261, 60, 26, 3) * .06 + g(1262, 24, 90, 3) * .05; sky = ramp(np.clip(1 - y / .52 + br * .8 + .12 * g(1263, 3, 7), 0, 1), [(0, (.80, .56, .30)), (.25, (.70, .52, .36)), (.6, (.40, .43, .43)), (1, (.215, .275, .315))]); sun = np.exp(-(((x - .74) * 1.33) ** 2 + (y - .47) ** 2) / .0032); rgb = mix(sky, col(.96, .76, .42), np.clip(sun, 0, 1)); cl = sstep(.12, .42, g(1264, 3, 11) + .2 * (y - .2)); rgb = mix(rgb, mix(col(.33, .34, .36) * np.ones((n, n, 3)), col(.74, .52, .34) * np.ones((n, n, 3)), np.clip(1.2 - np.abs(x - .74) * 2, 0, 1)), cl * .55 * (y < .5))
    sea = ramp(np.clip((y - .5) / .3 + .30 * g(1265, 6, 60, 4) + br, 0, 1), [(0, (.47, .42, .35)), (.4, (.230, .275, .285)), (1, (.115, .165, .185))]); glit = sstep(.05, .22, g(1266, 14, 110, 4) - np.abs(x - .74) * .9) * (y > .5) * (y < .82); rgb = np.where((y > .5)[..., None], mix(sea, col(.88, .66, .38), glit * .75), rgb)
    for k, (h0, a, c, s) in enumerate(((.47, .030, (.32, .325, .33), 1267), (.44, .070, (.20, .215, .205), 1268))): p = np.interp(x[0] + k * .0, [0, .16 + .1 * k, .40 - .05 * k, .62 - .2 * k, 1], [h0 - a * 1.6, h0 - a * 2.0, h0 - a * .5, .52, .56]) + .012 * g(s, 9, 9)[0]; m = (y > p[None]) & (y < .505 + .02 * k); rgb = np.where(m[..., None], np.array(c)[None, None] * (1 + br * 4 + .15 * g(s + 9, 20, 20))[..., None], rgb)
    for i, (hx, hw, hh) in enumerate(((.10, .030, .040), (.145, .026, .055), (.185, .034, .036), (.225, .022, .048), (.26, .030, .030))): m = (np.abs(x - hx) < hw / 2) & (y < .488) & (y > .488 - hh); r = (y < .488 - hh) & (y > .488 - hh - .016 * (1 - np.abs(x - hx) / (hw * .6))) & (np.abs(x - hx) < hw * .6); rgb = np.where(m[..., None], col(.58, .50, .40) * (1 + br * 3)[..., None], rgb); rgb = np.where(r[..., None], col(.34, .165, .115) * (1 + br * 3)[..., None], rgb)
    sh = np.interp(x[0], [0, .25, .55, .8, 1], [.70, .74, .84, .93, .97]) + .014 * g(1271, 8, 8)[0]; m = y > sh[None]; rgb = np.where(m[..., None], ramp(np.clip(.4 + .5 * g(1272, 18, 40) + br * 3, 0, 1), [(0, (.115, .130, .080)), (.6, (.245, .245, .135)), (1, (.43, .38, .21))]), rgb); H = br * 6 + g(1273, 90, 30, 2) * .4; finish(out, "PaintedCoast", .6, np.clip(rgb, .02, .98), H, .58 + .08 * g(1274, 9, 9), ao_px=(2, 4))
def tex_clay(out, n=1024):
    """Potter's clay, leather-hard: throwing rings, slip smears, pale where it has dried, .5 m."""
    y, x = np.mgrid[0:n, 0:n] / n; lo, mid, fine = fbm(n, 3, 3, 5, 1281), fbm(n, 5, 34, 5, 1282), fbm(n, 180, 180, 2, 1283); rings = .5 + .5 * np.sin(2 * np.pi * (y * 46 + .5 * lo)); dry = sstep(.0, .55, lo + .35 * mid); t = np.clip(.42 + .20 * mid + .30 * dry + .06 * (rings - .5) + .05 * fine, 0, 1); rgb = ramp(t, [(0, (.235, .190, .150)), (.5, (.365, .305, .245)), (1, (.530, .465, .385))]); finish(out, "WetClay", .5, rgb, rings * .30 + mid * .5 + fine * .08, .62 + .26 * dry + .04 * fine, ao_px=(2, 5))
CLAY = register_material("M_BM_WetClay", .5, tex_clay)
WOOL = register_material("M_BM_WoolBlanket", 1., tex_wool); LINEN = register_material("M_BM_LinenClay", 1., tex_linen); LEATHER = register_material("M_BM_LeatherTan", .5, tex_leather); RUSH = register_material("M_BM_RushCord", .25, tex_rush); BROWNCOP = register_material("M_BM_CopperBrowned", 1., tex_brown_copper); RUG = register_material("M_BM_RugTideLines", 1.65, tex_rug); DYED = register_material("M_BM_DyedClothAtlas", 1., tex_dyed); PAINTING = register_material("M_BM_PaintedCoast", .6, tex_landscape)

# =====================================================================================
# Shapes
# =====================================================================================
def grid_faces(nu, nv, o=0): I = np.arange(nu * nv).reshape(nu, nv) + o; return np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)
def vcol(V, seed, grime=.3): g = np.random.default_rng(seed); return np.stack([0 * V[:, 0], 0 * V[:, 0], np.clip(grime * (.5 + .8 * noise3(V * 5, seed % 89)), 0, 1), np.full(len(V), g.random())], 1)
def sweep(b, p, S_, N, w, h, mat, seed, k=12, power=3.2, grime=.35):
    """Rounded-rectangle section along the path p: S_ = width axis, N = thickness axis, w and h per point."""
    p = A(p, float); n = len(p); S_ = np.broadcast_to(A(S_, float), (n, 3)); N = np.broadcast_to(A(N, float), (n, 3)); S_ = S_ / np.linalg.norm(S_, axis=1)[:, None]; N = N / np.linalg.norm(N, axis=1)[:, None]; a = np.arange(k) * 2 * np.pi / k; sx, sy = (np.sign(f(a)) * np.abs(f(a)) ** (2 / power) for f in (np.cos, np.sin)); T = np.gradient(p, axis=0); flip = (np.cross(S_[0], N[0]) @ T[0]) < 0; w, h = (np.broadcast_to(A(v, float), (n,)) for v in (w, h))
    if flip: sy = -sy
    V = p[:, None] + S_[:, None] * (sx[None] * w[:, None] / 2)[..., None] + N[:, None] * (sy[None] * h[:, None] / 2)[..., None]; V = V.reshape(-1, 3); i, j = np.meshgrid(np.arange(n - 1), np.arange(k), indexing="ij"); i, j = i.ravel(), j.ravel(); q = (j + 1) % k; F = np.stack([i * k + j, i * k + q, (i + 1) * k + q, (i + 1) * k + j], 1); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; pr = np.r_[0, np.cumsum(np.hypot(np.diff(np.r_[sx, sx[0]]) * w.mean() / 2, np.diff(np.r_[sy, sy[0]]) * h.mean() / 2))]; T_ = TILE_M[mat]; o = np.random.default_rng(seed).random(2); U = np.stack([np.stack([L[i], pr[j]], 1), np.stack([L[i], pr[j + 1]], 1), np.stack([L[i + 1], pr[j + 1]], 1), np.stack([L[i + 1], pr[j]], 1)], 1) / T_ + o
    cap = []; cu = []
    for e, r in ((0, 1), (n - 1, 0)):
        ring = [e * k + j for j in range(k)]; ring = ring[::-1] if r else ring; loc = np.stack([sx * w[e] / 2, sy * h[e] / 2], 1) / T_ + o; idx = [q % k for q in ring]
        for j in range(1, k - 1): cap.append((ring[0], ring[j], ring[j + 1], -1)); cu.append([loc[idx[0]], loc[idx[j]], loc[idx[j + 1]], loc[idx[0]]])
    return b.add(V, np.vstack([F, A(cap)]), np.concatenate([U, A(cu)]), vcol(V, seed, grime), mat)
def dome_grid(b, c, L, W, zt, zb, seed, mat, nu=34, nv=22, pull=.0, R=None, uv=None):
    """Closed cushion shape: zt(u, v) above and zb(u, v) below the seam, both 0 on the rim; pull draws the long edges in."""
    s = lambda n: np.sin(np.linspace(-1, 1, n) * np.pi / 2) * .55 + np.linspace(-1, 1, n) * .45; u, v = np.meshgrid(s(nu), s(nv), indexing="ij"); x, y = u * L / 2 * (1 - pull * (1 - v * v) * np.abs(u) ** 2), v * W / 2 * (1 - pull * (1 - u * u) * np.abs(v) ** 2); rim_ = (np.abs(u) > .9999) | (np.abs(v) > .9999); top = np.where(rim_, 0, zt(u, v)); bot = np.where(rim_, 0, zb(u, v)); P = np.stack([x, y, top], -1).reshape(-1, 3); Q = np.stack([x, y, bot], -1).reshape(-1, 3); m = nu * nv; idx = np.arange(m) + m; idx[rim_.ravel()] = np.arange(m)[rim_.ravel()]; V = np.vstack([P, Q]) @ (np.eye(3) if R is None else R).T + A(c, float); F = grid_faces(nu, nv); F2 = idx[F[:, ::-1]]; o = np.random.default_rng(seed).random(2); T = TILE_M[mat]; su = np.concatenate([np.zeros((1, nv)), np.cumsum(np.linalg.norm(np.diff(P.reshape(nu, nv, 3), axis=0), axis=-1), 0)]); sv = np.concatenate([np.zeros((nu, 1)), np.cumsum(np.linalg.norm(np.diff(P.reshape(nu, nv, 3), axis=1), axis=-1), 1)], 1); U = np.stack([su, sv], -1).reshape(-1, 2) / T + o; U2 = U + .37
    F_ = np.vstack([F, F2]); U_ = np.concatenate([U[F], U2[F[:, ::-1]]]); nf = len(F); add_, au = [], []; keep = np.ones(2 * nf, bool)
    for i, j, k in ((0, 0, 0), (nu - 2, 0, 1), (nu - 2, nv - 2, 2), (0, nv - 2, 3)):              # corner faces: cut from the corner to the inside, otherwise a flat fin is left on the rim
        for fi, e in ((i * (nv - 1) + j, k), (nf + i * (nv - 1) + j, 3 - k)): keep[fi] = False; q = [(e + s_) % 4 for s_ in range(4)]; add_ += [[*F_[fi, [q[0], q[1], q[2]]], -1], [*F_[fi, [q[0], q[2], q[3]]], -1]]; au += [U_[fi][[q[0], q[1], q[2], q[0]]], U_[fi][[q[0], q[2], q[3], q[0]]]]
    F_, T3 = F_[keep], A(add_, int); U_ = np.concatenate([U_[keep], A(au)]); used, inv_ = np.unique(np.r_[F_.ravel(), T3[:, :3].ravel()], return_inverse=True); n4 = F_.size; inv = np.vstack([inv_[:n4].reshape(-1, 4), np.c_[inv_[n4:].reshape(-1, 3), np.full(len(T3), -1)]]); return b.add(V[used], inv, U_, vcol(V[used], seed, .25), mat)
def pillow_body(b, c, L, W, H, seed, mat, power=3., puff=.01, wrinkle=0., tuft=None, bow=0.):
    f = lambda u, v: ((1 - np.abs(u) ** power) * (1 - np.abs(v) ** power)) ** (.5 if power < 5 else .42); nz = lambda u, v, k: noise3(np.stack([u * L * 9, v * W * 9, 0 * u + k], -1).reshape(-1, 3), seed % 97).reshape(u.shape); T = [((i + .5) / tuft[0] * 2 - 1, (j + .5) / tuft[1] * 2 - 1) for i in range(tuft[0]) for j in range(tuft[1])] if tuft else []; r0 = .32 * min(L / tuft[0], W / tuft[1]) if tuft else 1
    def side(sg):
        def z(u, v):
            h = H / 2 * f(u, v) + puff * nz(u, v, 3 + sg) * f(u, v)
            if wrinkle: a = np.arctan2(v, u) * 9; h = h + wrinkle * np.sin(a + 3 * nz(u, v, 9)) * np.clip((np.abs(u) + np.abs(v)) - .9, 0, .7) * f(u, v) ** .4
            for x, y in T: d2 = ((u - x) * L / 2) ** 2 + ((v - y) * W / 2) ** 2; h = h - H * .20 * np.exp(-d2 / (r0 * .55) ** 2) + H * .05 * np.exp(-(np.sqrt(d2) - r0) ** 2 / (r0 * .4) ** 2)
            return sg * np.maximum(h, .0015)
        return z
    dome_grid(b, c, L, W, side(1), side(-1), seed, mat, *((66, 34) if tuft else (40, 30)), pull=.05 if power < 5 else .008); c = A(c, float)
    for x, y in T: z = float(side(1)(A([[x]]), A([[y]]))[0, 0]); rnd(b, [(0, 0), (.012, 0), (.013, .003), (.009, .006), (0, .0065)], c + A([x * L / 2, y * W / 2, z - .0015]), LEATHER, key_seed(seed, x, y), 12)
def folded(b, c, L, W, H, n, seed, mat, wob=.004):
    """Cloth folded n layers high: one sheet that runs back and forth, folds at -Y first."""
    t = H / n; r = t / 2; P = []; g = np.random.default_rng(seed)
    for k in range(n):
        z = (k + .5) * t; y = np.linspace(W / 2 - r, -W / 2 + r, 13) * (1 if k % 2 == 0 else -1); P += [(q, z) for q in y]
        if k < n - 1: a = np.linspace(-np.pi / 2, np.pi / 2, 7)[1:-1]; s = -1 if k % 2 == 0 else 1; P += [(s * (W / 2 - r + r * math.cos(q)), z + r + r * math.sin(q)) for q in a]
    P = A(P); xs = np.linspace(-L / 2, L / 2, 15); G = A([[(x + .004 * math.sin(j * .5 + 2 * i) * (abs(x) > L / 2 - .01), y, z) for j, (y, z) in enumerate(P)] for i, x in enumerate(xs)]); nz = noise3(G.reshape(-1, 3) * [5, 5, 0] + 7, seed % 71).reshape(G.shape[:2]); G[..., 2] += wob * nz * (G[..., 2] / H) ** .5 - .006 * (np.abs(xs[:, None]) / (L / 2)) ** 6 * (G[..., 2] / H); G[..., 1] += .003 * noise3(G.reshape(-1, 3) * 6, seed % 73).reshape(G.shape[:2]); return sheet(b, G[:, ::-1] + A(c, float), mat, seed, t * .84)
def drape(b, x0, x1, zt, zb, y, seed, mat, folds=7, amp=.045, t=.004, flare=1.25, nz_=26, hem=.01, spread=None, top=.55):
    """Hanging cloth in the plane y with folds that open towards the hem. spread(k) scales the width from top (0) to hem (1)."""
    k = np.linspace(0, 1, nz_); u = np.linspace(0, 1, folds * 9 + 1); g = np.random.default_rng(seed); ph = g.uniform(0, 6.28, 3); G = np.zeros((len(u), nz_, 3)); w = x1 - x0
    for j, q in enumerate(k): s = 1. if spread is None else spread(q); a = amp * (top + (flare - top) * q); pu = u + .012 * np.sin(u * 9 + ph[0] + q * 2.) ; f = np.sin(pu * folds * 2 * np.pi + .5 * np.sin(q * 3 + ph[1])) + .28 * np.sin(pu * folds * 4 * np.pi + ph[2] + q); G[:, j] = np.stack([(x0 + x1) / 2 + (u - .5) * w * s, y + a * f * (1 - .15 * np.sin(u * 7 + ph[1])), 0 * u + zt + (zb - zt) * q + hem * np.sin(u * folds * 2 * np.pi + 1) * q ** 3], 1)
    return sheet(b, G[:, ::-1], mat, seed, t)
def fringe(b, P, d, L, mat, seed, n, r=.0028, knot=True):
    """Tassels along the polyline P, hanging or lying along d."""
    P = A(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.linspace(.004, s[-1] - .004, n); Q = np.stack([np.interp(q, s, P[:, k]) for k in range(3)], 1); g = np.random.default_rng(seed); d = unit(d); e = unit(P[-1] - P[0])
    for i, p in enumerate(Q): j = g.uniform(-.22, .22); m = p + d * L * .5 + e * j * L * .3; tube(b, [p - d * .002, p + d * L * .22 + e * j * L * .06, m, p + d * L * g.uniform(.86, 1.08) + e * j * L], [r * .8, r * 1.35 if knot else r, r, r * .9], mat, 5, key_seed(seed, i), grime=.3)
def direct_box(b, S, R, c, seed, uvf, mat=None, grime=.3):
    """Box with its own atlas UVs: uvf(face, corners 4x3 in -1..1) -> 4x2."""
    f = A([(1, 5, 7, 3), (0, 2, 6, 4), (0, 4, 5, 1), (2, 3, 7, 6), (4, 6, 7, 5), (0, 1, 3, 2)]); K = A([(x, y, z) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)], float); K = A([(-1 + 2 * (i & 1), -1 + 2 * (i >> 1 & 1), -1 + 2 * (i >> 2 & 1)) for i in range(8)], float); V = (K * A(S, float) / 2) @ A(R, float).T + A(c, float); q = V[f]; nr = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); out_ = (nr * (q.mean(1) - A(c, float))).sum(1) > 0; f = np.where(out_[:, None], f, f[:, ::-1]); return b.add(V, f, A([uvf(i, K[f[i]]) for i in range(6)], float), vcol(V, seed, grime), mat or DYED)
def book(b, c, R, h, d, t, dye, seed):
    """Closed book standing on its tail: spine towards local -Y, thickness along X. c = foot of the spine centre."""
    R = A(R, float); c = A(c, float); q = PBuf(); m = .0022; g = np.random.default_rng(seed); u0 = (dye + .5) / 8
    lobox(q, [(t - 2 * m, d - .006, h - .008)], [(0, d / 2 + .001, h / 2)], np.eye(3), PAPER, seed, 0., .2); uv = lambda i, K: np.stack([(dye + .5 + .40 * np.clip(K[:, 1] if abs(K[:, 0]).min() > .9 and np.ptp(K[:, 0]) < .1 else K[:, 0], -1, 1)) / 8, 1 - (.03 + .44 * (1 - K[:, 2]) / 2) + (.012 * K[:, 1 if np.ptp(K[:, 0]) > .1 else 0] if np.ptp(K[:, 2]) < .1 else 0.)], 1)
    for s in (-1, 1): direct_box(q, (m, d, h), np.eye(3), (s * (t - m) / 2, d / 2, h / 2), seed, uv)
    a = np.linspace(np.pi, 2 * np.pi, 7); r = t / 2; o_ = np.stack([r * np.cos(a), .22 * t * np.sin(a) + .0005], 1); i_ = np.stack([(r - m) * np.cos(a), (.22 * t - m * .6) * np.sin(a) + .0025], 1); V = A([(x, y, z) for z in (0, h) for x, y in o_] + [(x, y, z) for z in (0, h) for x, y in i_]); n = 7; F, U = [], []; w = lambda k: (dye + .12 + .76 * k / (n - 1)) / 8; vt, vb = 1 - .03, 1 - .47
    for k in range(n - 1): F += [(k, k + 1, n + k + 1, n + k), (2 * n + k + 1, 2 * n + k, 3 * n + k, 3 * n + k + 1), (n + k, n + k + 1, 3 * n + k + 1, 3 * n + k), (k + 1, k, 2 * n + k, 2 * n + k + 1)]; U += [[(w(k), vb), (w(k + 1), vb), (w(k + 1), vt), (w(k), vt)]] * 2 + [[(w(k), vt), (w(k + 1), vt), (w(k + 1), vt - .01), (w(k), vt - .01)]] * 2
    F += [(0, n, 3 * n, 2 * n), (2 * n - 1, n - 1, 3 * n - 1, 4 * n - 1)]; U += [[(w(0), vb), (w(0), vt), (w(1), vt), (w(1), vb)]] * 2; q.add(V, A(F), A(U, float), vcol(V, seed, .3), DYED); return b.merge(q.xform(R, c))
def yarn(b, prof, c, dye, seed, n=20, axis=(0, 0, 1)):
    """Lathe body wound with thread of one dye colour (lower half of the atlas)."""
    q = PBuf(); lathe(q, prof, n=n, mat=DYED, seed=seed, closed=False, grime=.2); V = q.V[0]; F, U = q.F[0], q.U[0].copy(); P = V[np.where(F >= 0, F, F[:, :1])]; a = np.arctan2(P[..., 1], P[..., 0]); a = np.where(a - a[:, :1] > np.pi, a - 2 * np.pi, np.where(a - a[:, :1] < -np.pi, a + 2 * np.pi, a)); H = max(p[1] for p in prof); U[..., 0] = (dye + .5 + .42 * np.abs((a / np.pi * 2.) % 2 - 1) * 1. - .21) / 8; U[..., 1] = 1 - (.53 + .42 * np.clip(P[..., 2] / H, 0, 1)) + .025 * np.hypot(P[..., 0], P[..., 1]) / max(p[0] for p in prof); q.U[0] = U; return b.merge(q.xform(basis(axis), A(c, float)))

# =====================================================================================
# Hand tools (each lies or hangs: origin at the grip end, blade along +X, face up +Z)
# =====================================================================================
def grip(b, L, r, seed, mat=OILED): return lathe(b, [(0, 0), (r * .75, .001), (r, L * .10), (r * .92, L * .35), (r * 1.02, L * .65), (r * .80, L * .92), (r * .82, L), (0, L)], axis=X, n=14, mat=mat, seed=seed, closed=False, along=True, grime=.45)
def t_chisel(b, seed, L=.27, w=.020): grip(b, .125, .0150, seed); lathe(b, [(0, 0), (.0135, 0), (.0135, .012), (0, .012)], (.122, 0, 0), X, 14, BRASS, seed, closed=False); beam(b, (.132, 0, 0), (L - .020, 0, 0), w, .0045, IRON, seed, **IK); prism(b, [(L - .021, -w / 2), (L, -w / 2), (L, w / 2), (L - .021, w / 2)], (Z * .0018, X3), .0028, IRON, seed)
def t_hammer(b, seed, L=.32): q = path(seed, [(0, 0, 0), (L * .5, 0, 0), (L, 0, 0)], 0, 9); sweep(b, q, Y, Z, [.030, .031, .028, .024, .022, .021, .022, .024, .024], .018, OILED, seed); beam(b, (L - .015, -.045, 0), (L - .015, .028, 0), .026, .026, IRON, seed, **{**IK, "r": .004}); lathe(b, [(0, 0), (.0150, 0), (.0165, .004), (.0165, .020), (.012, .024), (0, .024)], (L - .015, -.044, 0), -Y, 14, IRON, seed, closed=False); prism(b, [(L - .026, .026), (L - .004, .026), (L - .008, .075), (L - .022, .075)], (Z * .009, X3), .010, IRON, seed)
def t_mallet(b, seed, L=.33): sweep(b, [(0, 0, 0), (L * .5, 0, 0), (L + .02, 0, 0)], Y, Z, [.034, .028, .032], .024, OILED, seed); block(b, (.150, .085, .070), (L - .030, 0, 0), rot("z", np.pi / 2), TIMBER, seed, r=.008, step=.04, amp=.001, chips=.003, grime=.4)
def t_saw(b, seed, L=.62, H=.125):
    prism(b, [(.10, -.030), (L, -.012), (L, .030), (.14, H - .030), (.10, H - .035)], (Z * .0010, X3), .0020, IRON, seed, grime=.45); n = 44; xs = np.linspace(.12, L - .004, n + 1)
    a = np.linspace(0, 2 * np.pi, 21)[:-1]; o_ = A([(.055 + .075 * math.cos(t) * (1.05 if math.cos(t) > 0 else .85), .032 + .068 * math.sin(t)) for t in a]); i_ = A([(.050 + .036 * math.cos(t), .034 + .040 * math.sin(t)) for t in a])
    for k in range(20): j = (k + 1) % 20; prism(b, [i_[k], o_[k], o_[j], i_[j]], (Z * .011, X3), .022, OILED, key_seed(seed, "h"), grime=.4, uv_off=(0, 0))
    [rod(b, (x, y, -.0125), (x, y, .0125), .0055, BRASS, seed, 10) for x, y in ((.112, .012), (.112, .052))]
def t_square(b, seed): beam(b, (0, 0, 0), (0, .165, 0), .034, .016, OILED, seed, up=Z, **OK); beam(b, (.012, .010, 0), (.255, .010, 0), .036, .0022, IRON, seed, **IK); [rod(b, (x, y, -.009), (x, y, .009), .0035, BRASS, seed, 8) for x, y in ((-.006, .018), (.006, .032), (-.006, .046))]
def t_tongs(b, seed, L=.42):
    for s in (-1, 1): q = path(seed, [(0, s * .034, s * .003), (L * .45, s * .016, s * .003), (L * .66, -s * .004, s * .003), (L * .76, -s * .026, s * .001), (L * .90, -s * .020, 0), (L, -s * .003, 0)], 0, 20); tube(b, q, np.linspace(.0062, .0050, 20), IRON, 8, key_seed(seed, s))
    rod(b, (L * .64, 0, -.012), (L * .64, 0, .012), .006, IRON, seed, 10)
def t_plane(b, seed, L=.24):
    block(b, (L, .062, .056), (0, 0, .028), mat=OILED, seed=seed, r=.004, step=.04, amp=.0006, grime=.4); block(b, (.002, .046, .095), (-.004, 0, .070), rot("y", -.70), IRON, seed, r=.0006, step=.05, amp=0.); block(b, (.012, .044, .075), (.012, 0, .072), rot("y", -.62), OILED, seed + 1, r=.003, step=.04, amp=0.); lathe(b, [(0, 0), (.012, 0), (.011, .012), (.017, .028), (.016, .038), (0, .044)], (L * .34, 0, .055), n=14, mat=OILED, seed=seed, closed=False); sweep(b, path(seed, [(-L * .30, 0, .050), (-L * .34, 0, .082), (-L * .30, 0, .112), (-L * .38, 0, .124)], 0, 12), Y, unit([1, 0, .2]), .020, [.034, .032, .030, .028, .027, .026, .026, .026, .026, .025, .022, .016], OILED, seed + 2)
def t_brace(b, seed): tube(b, path(seed, [(.035, 0, 0), (.10, 0, 0), (.115, .012, 0), (.125, .095, 0), (.140, .105, 0), (.225, .105, 0), (.240, .095, 0), (.250, .012, 0), (.265, 0, 0), (.33, 0, 0)], 0, 44), .0065, IRON, 9, seed); rnd(b, [(0, 0), (.026, 0), (.030, .008), (.024, .020), (.010, .034), (0, .036)], (0, 0, 0), OILED, seed, 20, axis=X); rnd(b, [(0, 0), (.012, 0), (.015, .02), (.015, .05), (.012, .07), (0, .07)], (.147, .105, 0), OILED, seed, 16, axis=X); lathe(b, [(0, 0), (.011, 0), (.012, .03), (.006, .045), (0, .045)], (.322, 0, 0), X, 14, IRON, seed, closed=False); a = np.linspace(0, 10 * np.pi, 60); tube(b, np.stack([.362 + a / (10 * np.pi) * .10, .0035 * np.cos(a), .0035 * np.sin(a)], 1), .0026, IRON, 6, seed)
def t_pliers(b, seed, L=.20):
    for s in (-1, 1): tube(b, path(seed, [(0, s * .026, s * .002), (L * .45, s * .018, s * .002), (L * .68, 0, s * .002)], 0, 12), .0058, IRON, 8, key_seed(seed, s)); prism(b, [(L * .66, -.013), (L * .74, -.014), (L, -.0045), (L, .0045), (L * .74, .014), (L * .66, .013)], (Z * (.006 if s > 0 else 0.), X3), .006, IRON, key_seed(seed, "j", s))
    rod(b, (L * .70, 0, -.008), (L * .70, 0, .008), .0055, IRON, seed, 10)
def t_shears(b, seed, L=.30):
    for s in (-1, 1): R_ = rot("z", s * .10); q = PBuf(); prism(q, [(-.02, -.010), (L * .56, -.0015), (L * .56, .0015), (.02, .012), (-.02, .010)], (Z * (.0045 if s > 0 else .0), X3), .0042, IRON, seed); loop(q, (-L * .30, s * .030, .001), .026, .0055, Z, IRON, seed, 22, 8, squash=1.); tube(q, path(seed, [(-.015, 0, .001), (-L * .12, s * .006, .001), (-L * .22, s * .018, .001)], 0, 8), .0055, IRON, 8, seed); b.merge(q.xform(R_, (0, 0, 0)))
    rod(b, (0, 0, -.007), (0, 0, .008), .006, BRASS, seed, 12)
def t_file(b, seed, L=.30): grip(b, .10, .0125, seed); beam(b, (.098, 0, 0), (L, 0, 0), .022, .0055, IRON, seed, **IK)
def put(b, fn, p, x, z=(0, 0, 1), seed=0, **k):
    """Place a tool: its length along x, its face towards z."""
    q = PBuf(); fn(q, seed, **k); x = unit(x); z = A(z, float); z = unit(z - x * (z @ x)); return b.merge(q.xform(np.stack([x, np.cross(z, x), z], 1), A(p, float)))
