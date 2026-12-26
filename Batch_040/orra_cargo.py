"""Cargo materials and shapes for Batch_014 and Batch_015: raw pine, waxed canvas, wrapping paper, minerals, crates, coopered barrels, straps, tags, sacks. Everything is drawn by code; no outside images."""
import math
import numpy as np
from orra_core import *
from orra_core import finish, fbm, sstep, mix, ramp, col, worley, warp, register_material
from orra_flora import *
from orra_props import *
from orra_plants import path
from orra_fittings import *
from orra_fittings import canvas
from orra_rooms import *
from orra_textiles import *
from orra_textiles import vcol

# =====================================================================================
# Materials
# =====================================================================================
def tex_pine(out, n=1024):
    """Raw sawn pine for crates, grain along U, saw marks across it, a few knots, 1 m."""
    y, x = np.mgrid[0:n, 0:n] / n; dv = (fbm(n, 2, 3, 3, 1401) * .030).astype(np.float32); kx, ky = np.random.default_rng(1409).uniform(0, 1, (2, 9)); K = np.zeros((n, n), np.float32); push = np.zeros((n, n), np.float32)
    for a, b_ in zip(kx, ky): dx, dy = (x - a + .5) % 1 - .5, (y - b_ + .5) % 1 - .5; d = np.sqrt((dx / .020) ** 2 + (dy / .010) ** 2); K = np.maximum(K, sstep(1.15, .75, d)); push += (np.sign(dy) * .010 * np.exp(-(dx / .045) ** 2) * np.exp(-np.abs(dy) / .020)).astype(np.float32)
    g = warp(fbm(n, 2, 40, 4, 1402, .6), 0, dv + push); f = warp(fbm(n, 3, 210, 2, 1403), 0, dv + push); lo, mid = fbm(n, 3, 5, 5, 1404), fbm(n, 9, 20, 5, 1405); arc = 2.6 * np.sin(2 * np.pi * (y * 2 + .11)) + 1.1 * np.sin(2 * np.pi * (y * 5 + .4)); pat = sstep(.10, .75, fbm(n, 5, 14, 4, 1406)) * (.55 + .45 * np.clip(fbm(n, 40, 6, 3, 1407) + .4, 0, 1)); saw = .5 + .5 * np.sin(2 * np.pi * (x * 97 + arc + lo * 3.4 + mid * .8)) * pat; t = np.clip(.54 + .30 * g + .20 * f + .16 * lo, 0, 1)
    rgb = ramp(t, [(0, (.360, .250, .140)), (.5, (.560, .440, .285)), (1, (.700, .590, .420))]); rgb = mix(rgb, col(.40, .375, .33), np.clip(.30 + .5 * lo + .2 * mid, 0, 1) * .45); rgb = mix(rgb, col(.200, .115, .062) * np.ones((n, n, 3)), K * .85); finish(out, "PineRaw", 1., rgb * (.965 + .035 * saw[..., None]), g * .35 + f * .30 + saw * .13 - K * .1, .78 + .08 * mid, ao_px=(2, 5))
def tex_waxed(out, n=1024):
    """Waxed canvas: dark brown-green cloth, paler where it creased, 1 m."""
    w, lo, mid, fine = canvas(n, 1411); t = np.clip(.48 + .30 * lo + .20 * mid + .08 * fine, 0, 1); rgb = ramp(t, [(0, (.105, .100, .070)), (.5, (.190, .180, .125)), (1, (.300, .285, .205))]) * (.92 + .10 * w)[..., None]; c1, c2 = np.abs(fbm(n, 5, 7, 5, 1412)), np.abs(fbm(n, 9, 8, 5, 1413)); cr = np.maximum(sstep(.030, .0, c1), sstep(.022, .0, c2) * .7) * sstep(-.1, .3, lo + .2); finish(out, "WaxedCanvas", 1., mix(rgb, col(.40, .375, .28) * np.ones((n, n, 3)), cr * .32), w * .18 + mid * .25 + cr * .30, .50 + .12 * mid + .22 * cr, ao_px=(2, 5))
def tex_wrap(out, n=512):
    """Brown wrapping paper with soft creases, 0.5 m."""
    lo, mid, fine, fib = fbm(n, 3, 3, 4, 1421), fbm(n, 12, 12, 4, 1422), fbm(n, 120, 120, 2, 1423), fbm(n, 40, 150, 2, 1424); cr = np.maximum(sstep(.020, .0, np.abs(fbm(n, 4, 5, 4, 1425))), .7 * sstep(.016, .0, np.abs(fbm(n, 7, 5, 4, 1426)))); rgb = ramp(np.clip(.5 + .3 * lo + .2 * mid + .10 * fib, 0, 1), [(0, (.30, .205, .120)), (.5, (.445, .325, .205)), (1, (.555, .430, .290))]); finish(out, "WrapPaper", .5, mix(rgb, col(.62, .51, .37) * np.ones((n, n, 3)), cr * .4), mid * .2 + cr * .5 + fine * .06, .74 + .06 * mid, ao_px=(2, 5))
MINERALS = ["quartz", "malachite", "hematite", "ochre", "granite", "basalt", "marble", "agate", "amber", "azurite", "limestone", "garnet", "mica", "sandstone", "copperore", "slate"]
def tex_minerals(out, n=1024):
    """4 x 4 atlas of minerals; each cell covers 0.12 m."""
    y, x = np.mgrid[0:n, 0:n] / n; k = np.minimum((x * 4).astype(int), 3) + 4 * np.minimum((y * 4).astype(int), 3); lo, mid, fine = fbm(n, 14, 14, 5, 1431), fbm(n, 60, 60, 4, 1432), fbm(n, 230, 230, 2, 1433); f1, f2, cid = worley(n, 90, 1434); c2 = worley(n, 34, 1435)[2]; ag = .5 + .5 * np.sin(2 * np.pi * (lo * 5 + y * 26)); lay = .5 + .5 * np.sin(2 * np.pi * (y * 44 + lo * 1.4 + mid * .3)); R = lambda t, *s: ramp(np.clip(t, 0, 1), [(i / (len(s) - 1), c) for i, c in enumerate(s)]); t = .5 + .4 * lo + .25 * mid
    C = [R(t + .3 * mid, (.52, .50, .48), (.72, .71, .70), (.86, .86, .85)), R(ag, (.035, .170, .110), (.110, .340, .225), (.300, .520, .390)), R(t, (.120, .060, .055), (.255, .115, .095), (.380, .220, .190)), R(t + .2 * fine, (.45, .28, .09), (.63, .43, .16), (.76, .60, .30)), R(cid, (.16, .15, .15), (.50, .38, .34), (.66, .64, .61)), R(t, (.055, .057, .062), (.105, .108, .115), (.180, .183, .190)), R(np.abs(lo) * 3.2, (.30, .32, .34), (.66, .66, .65), (.78, .78, .77)), R(ag, (.34, .17, .12), (.62, .43, .32), (.76, .70, .64), (.44, .30, .28)), R(t, (.32, .13, .03), (.60, .31, .07), (.76, .52, .20)), R(t + .15 * mid, (.050, .085, .180), (.095, .160, .290), (.200, .290, .420)), R(t, (.44, .41, .35), (.60, .57, .50), (.72, .69, .62)), R(c2, (.130, .030, .040), (.270, .060, .070), (.400, .120, .115)), R(lay, (.23, .20, .17), (.44, .40, .34), (.66, .62, .55)), R(lay * .7 + .3 * t, (.42, .27, .17), (.58, .41, .28), (.70, .56, .42)), R(mid + .5 + .4 * lo, (.115, .230, .200), (.280, .175, .110), (.520, .290, .170)), R(lay * .4 + .6 * t, (.095, .110, .125), (.165, .185, .205), (.250, .275, .295))]
    rgb = np.zeros((n, n, 3), np.float32); 
    for i, c in enumerate(C): rgb = np.where((k == i)[..., None], c, rgb)
    ro = np.choose(k, [.28, .38, .42, .88, .55, .72, .30, .25, .18, .55, .82, .22, .30, .85, .50, .66]); finish(out, "MineralAtlas", .48, rgb, mid * .35 + fine * .25 + .3 * lay * np.isin(k, (12, 13, 15)), ro + .06 * mid, ao_px=(2, 4))
def tex_jute(out, n=1024):
    """Coarse sack cloth, 0.4 m."""
    y, x = np.mgrid[0:n, 0:n] / n; j = fbm(n, 8, 60, 3, 1341) * .004; w1, w2 = np.sin(2 * np.pi * (x + j) * 96), np.sin(2 * np.pi * (y + j.T) * 96); w = np.where(w1 * w2 > 0, np.abs(w1), np.abs(w2)); lo, mid = fbm(n, 3, 3, 5, 1342), fbm(n, 70, 70, 3, 1343); t = np.clip(.34 + .30 * w + .24 * lo + .22 * mid, 0, 1); finish(out, "SackJute", .4, ramp(t, [(0, (.205, .150, .090)), (.5, (.395, .305, .195)), (1, (.560, .460, .320))]), w * .9 + mid * .3, .90 + .03 * mid, ao_px=(2, 4))
PINE = register_material("M_BM_PineRaw", 1., tex_pine); WAXED = register_material("M_BM_WaxedCanvas", 1., tex_waxed); WRAPP = register_material("M_BM_WrapPaper", .5, tex_wrap); MINERAL = register_material("M_BM_MineralAtlas", .48, tex_minerals)
JUTE = register_material("M_BM_SackJute", .4, tex_jute); SLATE = STOVE

# =====================================================================================
# Shapes
# =====================================================================================
YZX = np.stack([Y, Z, X], 1); XZY = np.stack([X, Z, -Y], 1); X3_ = np.eye(3)
PK = {**OK, "r": .003, "grime": .55}
def flat(b, pts, w, h, seed, side=X, mat=IRON, n=24):
    """Forged flat bar along a smooth path, its width along `side`."""
    c = path(seed, pts, 0, n); T_ = np.gradient(c, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; N = np.cross(T_, side); return sweep(b, c, side, N, w, h, mat, seed, 8, 6., .5)
def slats(b, p0, p1, up, n, w, t, seed, mat=PINE, gap=.012, **k):
    """n boards side by side; p0-p1 is the first board's lower outer edge, `up` the direction the row grows in."""
    p0, p1, u = A(p0, float), A(p1, float), unit(up); [beam(b, p0 + u * (i * (w + gap) + w / 2), p1 + u * (i * (w + gap) + w / 2), t, w, mat, key_seed(seed, i), up=u, **{**PK, **k}) for i in range(n)]
def nailrow(b, p0, p1, n, N, seed, r=.0042): nails(b, [A(p0, float) + (A(p1, float) - A(p0, float)) * q for q in np.linspace(0, 1, n)], N, r, seed)
def ribbon(b, P, N, w, t, mat, seed, closed=False, k=6):
    """Flat strap along the points P that lies on a surface with the normals N."""
    P, N = A(P, float), A(N, float); P = np.vstack([P, P[:1]]) if closed else P; N = np.vstack([N, N[:1]]) if closed else N; T_ = np.gradient(P, axis=0); 
    if closed: T_[0] = T_[-1] = (P[1] - P[-2]) / 2
    T_ /= np.linalg.norm(T_, axis=1)[:, None]; N = N - T_ * (N * T_).sum(1)[:, None]; N /= np.linalg.norm(N, axis=1)[:, None]; S_ = np.cross(N, T_); return sweep(b, P, S_, N, w, t, mat, seed, k, 6., .4)
def rrect(hx, hy, r, n=5):
    """Closed rounded rectangle with outward normals."""
    P, N = [], []
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, np.pi / 2), (-1, -1, np.pi), (1, -1, 1.5 * np.pi)):
        for a in np.linspace(a0, a0 + np.pi / 2, n): P.append((sx * (hx - r) + r * math.cos(a), sy * (hy - r) + r * math.sin(a))); N.append((math.cos(a), math.sin(a)))
    return A(P), A(N)
def strap_round(b, O, hx, hy, r, ax, w, t, mat, seed, R=np.eye(3)):
    """Strap round a box section: section in the plane of R's x and y, width along R's z."""
    P, N = rrect(hx, hy, r); R = A(R, float); o = A(O, float); return ribbon(b, o + P @ R[:, :2].T, N @ R[:, :2].T, w, t, mat, seed, True)
def buckle(b, c, e, n, s, seed, mat=BRASS):
    """Square buckle with a tongue: e = direction of the strap, n = out of the surface, s = width."""
    e, n = unit(e), unit(n); q = np.cross(n, e); c = A(c, float); h, w = s * .60, s * .72; P = [c + e * x * h + q * y * w + n * .003 for x, y in ((-1, -.8), (-1, .8), (-.8, 1), (.8, 1), (1, .8), (1, -.8), (.8, -1), (-.8, -1))]; tube(b, A(P), s * .10, mat, 6, seed, closed=True); return tube(b, [c - e * h + n * .004, c + e * h * 1.1 + n * .0055], s * .075, mat, 6, seed)
def tag(b, p, seed, L=.085, w=.045, d=(0, 0, -1), out=(0, -1, 0), mat=PAPER, string=True, blank=True):
    """Blank luggage tag that hangs from p."""
    d, o = unit(d), unit(out); s = np.cross(d, o); q = A(p, float) + d * .045; P = [(0, -w * .25), (0, w * .25), (w * .3, w / 2), (L, w / 2), (L, -w / 2), (w * .3, -w / 2)]; V = A([[q + d * x + s * y + o * z for x, y in P] for z in (.0009, -.0009)]).reshape(-1, 3); n = len(P); F = [(0, i, i + 1, -1) for i in range(1, n - 1)] + [(n, n + i + 1, n + i, -1) for i in range(1, n - 1)] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
    F = A(F); nr = np.cross(V[1] - V[0], V[2] - V[0]); F = F if nr @ o > 0 else np.array([(f[0], f[2], f[1], -1) if f[3] < 0 else f[::-1] for f in F.tolist()]); U = np.stack([(V - q) @ d * .3 + .52, (V - q) @ s * .3 + .488], 1); b.add(V, F, U[np.where(F >= 0, F, F[:, :1])], vcol(V, seed, .25), mat)
    if string: tube(b, [A(p, float), A(p, float) + d * .022 + s * .004, q + d * .008], .0012, ROPE, 5, seed)
    return b
def barrel(b, O, R, L, seed, staves=20, bulge=.14, hoops=(.05, .17, .30, .70, .83, .95), hoop=.038, mat=OILED, hmat=IRON, head=(True, True), inner=None, M=np.eye(3), chime=.032, rim=None, rivets=True, groove=.0040):
    """Coopered barrel, axis along local Z from 0 to L. head = closed ends (bottom, top); an open top shows real inner walls down to the bottom board."""
    q = PBuf(); pr = lambda t: R * (1 - bulge + bulge * np.sqrt(np.clip(1 - (2 * t - 1) ** 2, 0, 1)) ** 1.2); ts = np.linspace(0, 1, 13); w = .024; n = staves; gr = lambda th, r: r - groove * (np.abs((th * n / (2 * np.pi)) % 1 - .5) > .43) * (r > R * (1 - bulge) - .002) + (rim(th, r) if rim else 0)
    P = [(0, chime), (pr(0) - w, chime), (pr(0) - w * .8, 0)] + [(pr(t), t * L) for t in ts]; P += [(pr(1) - w * .8, L), (pr(1) - w, L - chime), (0, L - chime)] if head[1] else [(pr(1) - w, L)] + [(pr(t) - w, t * L) for t in ts[::-1][1:-1]] + [(pr(.04) - w, chime + .012), (0, chime + .012)]
    lathe(q, P, (0, 0, 0), n=n * 3, mat=mat, seed=seed, closed=False, along=True, rfn=gr, grime=.5)
    for i, t in enumerate(hoops):
        r0, r1 = float(pr(np.clip(t - hoop / 2 / L, 0, 1))), float(pr(np.clip(t + hoop / 2 / L, 0, 1))); lathe(q, [(r0 - .005, t * L - hoop / 2), (r0 + .0035, t * L - hoop / 2), (r1 + .0035, t * L + hoop / 2), (r1 - .005, t * L + hoop / 2)], n=44, mat=hmat, seed=key_seed(seed, i), grime=.75)
        if rivets: a = 1.1 + .35 * (-1) ** i; [dome_boss(q, ((max(r0, r1) + .0030) * math.cos(a + d), (max(r0, r1) + .0030) * math.sin(a + d), t * L), (math.cos(a + d), math.sin(a + d), 0), .0055, seed, hmat) for d in (-.045 / R * .35, .045 / R * .35)]
    return b.merge(q.xform(A(M, float), A(O, float))), pr
def rock(b, c, r, cell, seed, sub=2, flatten=(1, 1, 1), facet=.0):
    """Mineral sample cut from the atlas cell: angular lump lying on its base."""
    g = np.random.default_rng(seed); th = np.linspace(0, 2 * np.pi, 10)[:-1]; ph = np.linspace(-1.2, 1.35, 5); D = A([[math.cos(p) * math.cos(t), math.cos(p) * math.sin(t), math.sin(p)] for p in ph for t in th] + [[0, 0, -1], [0, 0, 1]]); N = nrm(g.normal(0, 1, (11, 3))); d = g.uniform(.68, .96, 11); K = D @ N.T; s = np.where(K > .05, d[None] / np.maximum(K, .05), 9.).min(1); V = D * np.minimum(s, 1.12)[:, None] * r * A(flatten); V[:, 2] -= V[:, 2].min()
    n, m = 9, 5; I = np.arange(n * m).reshape(m, n); J = np.roll(I, -1, 1); F = np.vstack([np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4), np.stack([I[0], np.full(n, n * m), J[0], np.full(n, -1)], 1), np.stack([I[-1], J[-1], np.full(n, n * m + 1), np.full(n, -1)], 1)]); x0, y0 = (cell % 4) * .25, .75 - (cell // 4) * .25; P = V[np.where(F >= 0, F, F[:, :1])]; e1, e2 = P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]; nn = np.abs(np.cross(e1, e2)); ax = nn.argmax(1); ij = A([(1, 2), (0, 2), (0, 1)], int)[ax]; U = np.stack([np.take_along_axis(P, ij[:, None, :1].repeat(4, 1), 2)[..., 0], np.take_along_axis(P, ij[:, None, 1:].repeat(4, 1), 2)[..., 0]], -1); U = np.clip(U / .12 * .25 + .125, .008, .242) + [x0, y0]
    return b.add(V @ rot("z", g.uniform(0, 6.28)).T + A(c, float), F, U, vcol(V, seed, .25), MINERAL)
def cog(b, c, axis, R, teeth, t, seed, mat=IRON, bore=.25):
    """Flat gear with real teeth, for scrap boxes."""
    q = PBuf(); m = 2 * R / teeth; ri = R - m * .9; rnd(q, [(0, -t / 2), (ri, -t / 2), (ri, t / 2), (R * bore * 1.4, t / 2), (R * bore * 1.4, t * .9), (R * bore * .8, t * .9), (R * bore * .8, t * .55), (0, t * .55)], (0, 0, 0), mat, seed, teeth * 2)
    for i in range(teeth): p = i * 2 * np.pi / teeth; R_ = rot("z", p); w = R * np.pi / teeth; prism(q, [(ri - m * .15, -w * .55), (R + m * .5, -w * .30), (R + m * .5, w * .30), (ri - m * .15, w * .55)], (R_ @ A([0, 0, t / 2 - .0002]), R_), t - .0004, mat, key_seed(seed, i))
    return b.merge(q.xform(basis(unit(axis)), A(c, float)))
def corner_iron(b, c, sx, sy, sz, L, seed, mat=IRON, t=.0022):
    """Three-sided metal corner on a box corner c; it covers L along each edge."""
    c = A(c, float); X_, Y_, Z_ = X * sx, Y * sy, Z * sz; K = [(-t, -t), (L, -t), (L, L * .35), (L * .35, L), (-t, L)]
    for u, v, n in ((X_, Y_, Z_), (Y_, Z_, X_), (Z_, X_, Y_)):
        if np.cross(u, v) @ n > 0: prism(b, K, (c + n * t, np.stack([-u, -v, n], 1)), t, mat, seed)
        else: prism(b, [(y, x) for x, y in K[::-1]], (c + n * t, np.stack([-v, -u, n], 1)), t, mat, seed)
    return b
