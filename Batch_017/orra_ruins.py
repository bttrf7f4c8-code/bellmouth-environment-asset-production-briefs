"""Ruin toolkit and carved pieces (ORRA-0441 to 0443, 0449, 0451, 0452, 0455 to 0458).

carve() turns a distance function (numpy) into broken, worn stone. ruinwall() lays a two-leaf wall stone by stone up to a ragged top line.
All signs are abstract drawings made for this project: they carry no text, no numbers to decode and no story content.
"""
import math
import numpy as np
import orra_core as core
from orra_core import *
from orra_flora import *
from orra_props import *
from orra_props import unit
from orra_plants import *
from orra_plants import path
from orra_fittings import *
from orra_rooms import *
from orra_textiles import *
from orra_cargo import XZY, YZX
from orra_creatures import Sculpt, nets, catmull
from orra_animals import over, near

A = np.array; OLD = "M_BM_OldLimestone"; MOSAIC = "M_BM_SkyMosaic"; POT = "M_BM_PaintedRelicWare"
def tex_old(out, n=2048):
    """Old limestone, 2 m: rain-washed, pitted, with grey and ochre lichen and dark run-off."""
    L, M_, F = fbm(n, 3, 3, 5, 1701), fbm(n, 14, 14, 4, 1702), fbm(n, 70, 70, 4, 1703); pit = sstep(.30, .55, fbm(n, 46, 46, 3, 1704)); bed_ = fbm(n, 3, 24, 4, 1705); run = fbm(n, 60, 4, 4, 1706); c = ramp(np.clip(.5 + .42 * L + .22 * M_ + .16 * F + .14 * bed_, 0, 1), [(0, (.225, .212, .192)), (.35, (.345, .326, .292)), (.7, (.465, .440, .392)), (1, (.585, .556, .500))]); c = over(c, (.165, .152, .135), np.clip(pit * .75 + sstep(.18, .5, run) * .30, 0, 1))
    li = sstep(.20, .42, fbm(n, 9, 9, 4, 1707) + .35 * F); c = over(c, (.545, .555, .510), li * .55); lo = sstep(.34, .50, fbm(n, 11, 11, 4, 1708) + .30 * F); c = over(c, (.475, .395, .215), lo * .60); H = M_ * 2.2 + F * 1.3 + bed_ * 1.4 - pit * 2.6 + li * .5; finish(out, "OldLimestone", 2., c, H, np.clip(.84 + .08 * F + .05 * li, 0, 1))
register_material(OLD, 2., tex_old)

# ---- distance functions ----
def sbox(P, c, h, r=0., R=None): q = P - A(c, float); q = q if R is None else q @ R; d = np.abs(q) - A(h, float) + r; return np.linalg.norm(np.maximum(d, 0), axis=1) + np.minimum(d.max(1), 0) - r
def scyl(P, c, r, hh, rd=0., ax=2, R=None): q = P - A(c, float); q = q if R is None else q @ R; o = [i for i in range(3) if i != ax]; d = np.stack([np.hypot(q[:, o[0]], q[:, o[1]]) - r + rd, np.abs(q[:, ax]) - hh + rd], 1); return np.linalg.norm(np.maximum(d, 0), axis=1) + np.minimum(d.max(1), 0) - rd
def brk(P, p0, n, amp=.05, fr=3., seed=0): """Broken face: material stays on the side n points away from."""; return (P - A(p0, float)) @ unit(A(n, float)) + amp * fbm3(P * fr, seed, 3) + amp * .25 * np.abs(noise3(P * fr * 4.7, seed + 5))
def smax(a, b, k=.01): h = np.maximum(k - np.abs(a - b), 0) / k; return np.maximum(a, b) + h * h * k * .25
def seg2(x, y, a, b): """Distance of the plane points (x, y) to the line a-b."""; a, b = A(a, float), A(b, float); d = b - a; t = np.clip(((x - a[0]) * d[0] + (y - a[1]) * d[1]) / max(d @ d, 1e-12), 0, 1); return np.hypot(x - a[0] - t * d[0], y - a[1] - t * d[1])
def arc2(x, y, c, r, a0=0., a1=360.): """Distance to a circular arc, degrees."""; dx, dy = x - c[0], y - c[1]; t = np.degrees(np.arctan2(dy, dx)); t = (t - a0) % 360; on = t <= (a1 - a0); e = np.minimum(np.hypot(dx - r * math.cos(math.radians(a0)), dy - r * math.sin(math.radians(a0))), np.hypot(dx - r * math.cos(math.radians(a1)), dy - r * math.sin(math.radians(a1)))); return np.where(on, np.abs(np.hypot(dx, dy) - r), e)

def no_bubbles(V, F):
    """Drops hidden hollows and crumbs: closed shells that are inside out or hold less than 1/2000 of the largest one."""
    lab = np.arange(len(V))
    while True:
        old = lab.copy(); np.minimum.at(lab, F.ravel(), np.repeat(lab[F].min(1), 4)); lab = lab[lab]
        if (lab == old).all(): break
    q = V[F]; vol = (np.einsum("ij,ij->i", q[:, 0], np.cross(q[:, 1], q[:, 2])) + np.einsum("ij,ij->i", q[:, 0], np.cross(q[:, 2], q[:, 3]))) / 6; tot = np.bincount(lab[F[:, 0]], vol, len(V)); return F[tot[lab[F[:, 0]]] > tot.max() / 2000]
def carve(b, f, lo, hi, h, mat=OLD, seed=0, rough=.004, fr=16., moss=.35, wet=0., grime=.45, M=None, t=(0, 0, 0), relax=2, cut=None, uvs=1., paint=None):
    """Mesh of the solid f(P) < 0 inside the box lo..hi, cell size h, set down with rotation M and shift t. Hollows get darker, faces that look up get moss."""
    lo, hi = A(lo, float) - 2 * h, A(hi, float) + 2 * h; n = np.ceil((hi - lo) / h).astype(int) + 1; ax = [lo[i] + h * np.arange(n[i]) for i in range(3)]; g = lambda P: f(P) - (rough * fbm3(P * fr, seed % 1000, 3) if rough else 0.)
    Q = np.stack(np.meshgrid(*ax, indexing="ij"), -1).reshape(-1, 3); D = np.concatenate([g(Q[i:i + 400000]) for i in range(0, len(Q), 400000)]).reshape(n); D[[0, -1]] = D[:, [0, -1]] = D[:, :, [0, -1]] = np.maximum(h, np.abs(D[0, 0, 0])); V, F = nets(D, lo, h); F = no_bubbles(V, F); nb = np.vstack([F[:, [i, (i + 1) % 4]] for i in range(4)]); gr = lambda P, e=.4: np.stack([(g(P + e * h * d) - g(P - e * h * d)) / (2 * e * h) for d in np.eye(3)], 1)
    for it in range(relax + 1):
        if it < relax: L = np.zeros_like(V); c = np.zeros(len(V)); np.add.at(L, nb[:, 0], V[nb[:, 1]]); np.add.at(L, nb[:, 1], V[nb[:, 0]]); np.add.at(c, nb[:, 0], 1); np.add.at(c, nb[:, 1], 1); V = V + .5 * (L / np.maximum(c, 1)[:, None] - V)
        G = gr(V); V = V - np.clip(g(V) / np.maximum((G * G).sum(1), .09), -h * .8, h * .8)[:, None] * G
    if cut is not None: F = F[(V[F][..., 2] > cut).any(1)]
    u = np.unique(F); r = np.full(len(V), -1); r[u] = np.arange(len(u)); V, F = V[u], r[F]; N = nrm(gr(V)); fn = np.abs(np.cross(V[F[:, 2]] - V[F[:, 0]], V[F[:, 3]] - V[F[:, 1]])).argmax(1); T = core.TILE_M[mat] / uvs; o = np.random.default_rng(seed).random(2); q = V[F]; U = np.stack([np.where((fn == 0)[:, None], q[..., 1], q[..., 0]), np.where((fn == 2)[:, None], q[..., 1], q[..., 2])], -1) / T + o
    M_ = np.eye(3) if M is None else A(M, float); W = V @ M_.T + A(t, float); Nw = N @ M_.T; d = max(.02, 1.5 * h); cav = np.clip(1 - g(V + N * d) / d, 0, 1); ns = fbm3(W * 4.5, 77, 3); C = np.zeros((len(V), 4)); C[:, 2] = np.clip(grime * .55 + cav * .9 + .25 * ns, 0, 1); C[:, 1] = np.clip(moss * (sstep(.35, .9, Nw[:, 2]) * 1.1 + .55 * sstep(-.2, .8, -.6 * Nw[:, 0] + .6 * Nw[:, 1])) * (.75 + 1.3 * ns) + moss * .5 * cav, 0, .95); C[:, 0] = wet; C[:, 3] = .5
    if paint is not None: C = paint(V, N, C)
    return b.add(W, F, U, C, mat)
def relief(b, W, H, fn, res, t, mat, seed, O=(0, 0, 0), R=None, moss=.15, grime=.4, uvroom=None):
    """Slab with a carved front: fn(x, z) = height in metres over the field. Front faces -Y, back at y = 0 of the frame; closed on all sides."""
    nx, nz = int(round(W / res)) + 1, int(round(H / res)) + 1; x, z = np.linspace(-W / 2, W / 2, nx), np.linspace(0, H, nz); X_, Z_ = np.meshgrid(x, z, indexing="ij"); h = fn(X_.ravel(), Z_.ravel()).reshape(nx, nz); V = np.stack([X_, -(t + h), Z_], -1).reshape(-1, 3); i = np.arange(nx * nz).reshape(nx, nz); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); T = core.TILE_M[mat]; o = np.random.default_rng(seed).random(2); UV = np.stack([X_.ravel(), Z_.ravel()], 1) / T + o if uvroom is None else np.stack([X_.ravel() / W + .5, Z_.ravel() / H], 1)
    bl = h - .25 * (np.roll(h, 2, 0) + np.roll(h, -2, 0) + np.roll(h, 2, 1) + np.roll(h, -2, 1)); cav = np.clip(-bl / max(np.abs(bl).max(), 1e-6) * 1.6, 0, 1); ns = fbm3(V * 5, seed % 99, 3); C = np.zeros((len(V), 4)); C[:, 2] = np.clip(grime * .5 + .75 * cav.ravel() + .25 * ns, 0, 1); C[:, 1] = np.clip(moss * (cav.ravel() + sstep(.35, .0, V[:, 2] / H) * .8) * (1 + 1.5 * ns), 0, .9); C[:, 3] = .5
    rim = np.r_[i[:, 0], i[-1, 1:], i[-2::-1, -1], i[0, -2:0:-1]]; k = len(rim); B_ = V[rim].copy(); B_[:, 1] = 0; Vs = np.vstack([V[rim], B_]); a = np.arange(k); c_ = (a + 1) % k; Fs = np.stack([a, a + k, c_ + k, c_], 1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(V[np.r_[rim, rim[0]]][:, [0, 2]], axis=0), axis=1))]; us = np.stack([np.stack([s[:-1], 0 * a], 1), np.stack([s[:-1], 0 * a + t], 1), np.stack([s[1:], 0 * a + t], 1), np.stack([s[1:], 0 * a], 1)], 1) / (T if uvroom is None else 2.); Cs = np.zeros((2 * k, 4)); Cs[:, 2] = grime; Cs[:, 3] = .5; q = PBuf(); q.add(V, F, UV[F], C, mat); q.add(Vs, Fs, us, Cs, mat if uvroom is None else OLD); return b.merge(q.xform(np.eye(3) if R is None else R, O))

# ---- masonry ----
def ruinwall(b, p0, p1, T, top, seed, z0=0., openings=(), hs=(.17, .26), ls=(.28, .60), mat=OLD, moss=.25, amp=.007, ends=(1, 1), leaf=2, step=.22, fit=None):
    """Wall from p0 to p1 (on the ground, centre line), thickness T, up to the height top(x), laid in two leaves. openings = [(x0, x1, z0, z1)]. Through stones stand at the ends and beside openings. fit = height at which a course must end level (for a roof or a cornice)."""
    p0, p1 = A([*p0, 0.]) if len(p0) == 2 else A(p0, float), A([*p1, 0.]) if len(p1) == 2 else A(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; n = np.cross(Z, d); M = np.stack([d, n, Z], 1); g = np.random.default_rng(seed); z = z0; k = 0; tmax = max(top(x) for x in np.linspace(0, L, 60)); cnt = 0; HS = list(split_len(fit - z0, *hs, g)) if fit else []
    while z < tmax - 1e-6:
        h = HS.pop(0) if HS else g.uniform(*hs); solid = [(0., L)]
        for x0, x1, a, c in openings:
            if z + h * .5 > a and z + h * .5 < c: solid = [q for s_ in solid for q in ((s_[0], min(s_[1], x0)), (max(s_[0], x1), s_[1])) if q[1] - q[0] > .06]
        for s0, s1 in solid:
            for lf in range(leaf):
                x = s0; first = True
                while x < s1 - 1e-6:
                    w = g.uniform(*ls) * (.55 if first and (k + lf) % 2 else 1.); w = s1 - x if s1 - x - w < ls[0] * .7 else w; xm = x + w / 2; e0, e1 = first and (s0 > 0 or ends[0]), x + w >= s1 - 1e-6 and (s1 < L or ends[1]); through = (e0 or e1) and k % 2 == 0 and leaf == 2; tp = top(xm) + (g.normal(0, .05) if not fit or top(xm) < fit - .02 else 0)
                    if z + h * .55 < tp and not (through and lf == 1):
                        dp = T - .006 if through or leaf == 1 else T / 2 - .004; y = 0. if through or leaf == 1 else (T / 4 if lf else -T / 4); y += g.normal(0, .006); loose = tp - z < h * 1.5; Rz = rot("z", g.normal(0, .05 if loose else .008)) @ rot("x", g.normal(0, .035 if loose else .004)); block(b, (w - g.uniform(.006, .016), dp, h - g.uniform(.005, .013)), p0 + d * xm + n * y + Z * (z + h / 2), M @ Rz, mat, key_seed(seed, k, lf, cnt), r=.022, step=step, amp=amp, chips=.016, moss=moss * (1.6 if loose else 1.) + .25 * sstep(.6, 0, z), grime=.5); cnt += 1
                        inn = lambda q: any(o0 - .01 < q < o1 + .01 and z - .05 > oa and z - .05 < oc for o0, o1, oa, oc in openings); en = .014 + .004 * (k % 2) + .002 * lf + .003 * (key_seed(seed, "ce", k) % 997) / 997; u0, u1 = x + (en if first else 0.), x + w - (en if x + w >= s1 - 1e-6 else 0.); lo = z - .024 if k and not inn(x + .02) and not inn(x + w - .02) else z + .014; c0, c1 = (-T * .28 - .02, T * .28 + .02) if leaf == 1 or through else (-T / 4 - .015, .024) if not lf else (-.026, T / 4 + .015); jj = .0045 * (k % 2) + .0035 * (key_seed(seed, "cj", k, lf, cnt) % 997) / 997; c0 -= jj; c1 += jj
                        q0, q1 = lo - .003 - .004 * lf - .002 * through, z + h - .024 - .003 * lf + .0015 * through; prism(b, [(u0 - xm, q0), (u1 - xm, q0), (u1 - xm, q1), (u0 - xm, q1)], (p0 + d * xm + n * c0, np.stack([d, Z, -n], 1)), c1 - c0, mat, key_seed(seed, "core", cnt), grime=1.)       # core behind the joints: no daylight through the wall
                    x += w; first = False
        z += h; k += 1
    return b
def fallen(b, seed, spots, size=(.14, .34), mat=OLD, moss=.4, z=lambda x, y: 0.):
    """Single stones lying about. spots = [(x, y)] or an array."""
    g = np.random.default_rng(seed)
    for i, p in enumerate(spots): s = g.uniform(*size); S3 = A([s * g.uniform(1., 1.5), s * g.uniform(.7, 1.), s * g.uniform(.55, .8)]); M = rot("z", g.uniform(0, 6.28)) @ rot("x", g.normal(0, .25)) @ rot("y", g.normal(0, .25)); up = np.abs(M[2]) @ S3 / 2; block(b, S3, (p[0], p[1], z(p[0], p[1]) + up * .82 + (p[2] if len(p) > 2 else 0)), M, mat, key_seed(seed, i), r=.022, step=.12, amp=.010, chips=.018, moss=moss, grime=.5)
    return b
def weeds(b, seed, spots, h=(.10, .28), n=18, kinds=("grass_coast", "grass_dry", "grass_river")):
    g = np.random.default_rng(seed)
    for i, p in enumerate(spots): q = PBuf(); tuft(q, key_seed(seed, i), n, .045, g.uniform(*h), kinds[i % len(kinds)], .0065, .6); b.merge(q.xform(t=A(p, float) - Z * .006))
    return b
def sprout(b, seed, p, out, L=.5, n=26, cell="creeper", hang=False, wid=(.32, .32)):
    """Creeper on a wall: a few thin stems from p, leaves with their face to `out`. wid = how far the stems may wander to both sides (along Z x out), so that they stay on the wall."""
    g = np.random.default_rng(seed); out = unit(A(out, float)); side = unit(np.cross(Z, out)); P = []
    for k in range(4): a = g.normal(0, .30) + (math.pi if hang else 0); d = side * math.sin(a) + Z * math.cos(a); pts = [A(p) + out * .012, A(p) + d * L * .5 + side * g.normal(0, .06) + out * .020, A(p) + d * L * g.uniform(.8, 1.1) + side * g.normal(0, .10) + out * .016]; Q = path(key_seed(seed, k), pts, .04, 12); s_ = (Q - A(p)) @ side; Q = Q + side * (np.clip(s_, -wid[0], wid[1]) * (1 + .06 * np.sin(np.arange(12) * 1.7 + k)) - s_)[:, None]; tube(b, Q, np.linspace(.0050, .0015, 12), BARK_OAK, 5, seed); P += [Q[i] for i in g.integers(1, 12, n // 4 + 1)]
    P = A(P) + g.normal(0, .025, (len(P), 3)) * (1 - np.abs(out)); m = len(P); leaves(b, P + out * .014, nrm(side * g.normal(0, 1, (m, 1)) + Z * g.uniform(-1.2, .2, (m, 1)) + out * .35), out, g.uniform(.05, .085, m), g.uniform(.04, .07, m), CELL[cell], LEAF_IVY, .2); return b

# =====================================================================================
# 0441 RELIEF PLAQUE   0456 GLYPH PANEL
# =====================================================================================
def plaque(seed, sign=True):
    """Wall plaque 1.12 x 0.82 m: two open rings that hold each other, above a level line."""
    b = PBuf(); W, H, T = .56, .41, .085; bars = lambda x, z: np.minimum.reduce([arc2(x, z, (-.120, .055), .165, 35, 325), arc2(x, z, (.120, .055), .165, 215, 505), seg2(x, z, (-.36, -.205), (.36, -.205))])
    def f(P):
        x, y, z = P.T; body = smax(sbox(P, (0, -T / 2, 0), (W, T / 2, H), .012), brk(P, (.50, 0, .33), (.75, .05, .80), .022, 7, seed % 97), .01); body = smax(body, brk(P, (-.545, -.05, -.36), (-.8, -.25, -.65), .02, 8, seed % 89), .01); field_ = np.maximum(np.maximum(np.abs(x) - W + .062, np.abs(z) - H + .062), y + T - .018); body = np.maximum(body, -field_)
        if sign: st = np.maximum(bars(x, z) - .0235, np.abs(y + T - .009) - .0125); body = np.minimum(body, smax(st, brk(P, (.50, 0, .33), (.75, .05, .80), .022, 7, seed % 97), .004))
        return np.maximum(body, y)
    carve(b, f, (-W, -T - .02, -H), (W, .0, H), .0085, seed=seed, rough=.0035, fr=22, moss=.25, grime=.5); [dome_boss(b, (x, -T + .001, z), (0, -1, 0), .017, seed, IRON) for x, z in ((-.505, .355), (.505, -.355), (-.505, -.05), (.505, .05))]
    return dict(buf=b, hulls=[box_hull(-W, W, -T - .01, 0, -H, H)])
def glyph_strokes(seed, n):
    """n invented characters: each is a stem or an arc with one or two marks. They have no sound, no meaning and no order."""
    g = np.random.default_rng(seed); G = []; stems = [[("s", (0, -.42), (0, .42))], [("a", (0, 0), .36, 30, 300)], [("s", (-.30, -.40), (.10, .40))], [("a", (0, .12), .28, 200, 520)], [("s", (-.32, .36), (.32, .36)), ("s", (0, .36), (0, -.40))], [("a", (.05, 0), .38, 100, 260)], [("s", (-.30, -.36), (.30, -.36))]]; marks = [[("d", (.26, .24))], [("s", (.0, .02), (.32, .02))], [("d", (-.26, -.22))], [("a", (0, -.05), .15, 0, 360)], [("s", (-.30, .10), (-.05, -.16))], [("d", (0, .02)), ("d", (.28, -.28))], [("a", (.14, .20), .16, 180, 360)], [("s", (.12, .38), (.34, .14))]]; seen = set()
    while len(G) < n:
        k = (g.integers(len(stems)), *sorted(g.choice(len(marks), g.integers(1, 3), replace=False)))
        if k not in seen: seen.add(k); G.append(stems[k[0]] + [q for m in k[1:] for q in marks[m]])
    return G
def glyph_dist(G, x, z): return np.minimum.reduce([seg2(x, z, q[1], q[2]) if q[0] == "s" else arc2(x, z, q[1], q[2], q[3], q[4]) if q[0] == "a" else np.maximum(np.hypot(x - q[1][0], z - q[1][1]) - .035, 0) for q in G])
def glyphpanel(seed):
    """Upright slab 0.92 x 1.62 m with six rows of invented characters, cut 9 mm deep."""
    b = PBuf(); W, H, T = .46, 1.58, .16; cs = .138; rows = 6; cols = 5; G = glyph_strokes(seed, rows * cols)
    def f(P):
        x, y, z = P.T; body = sbox(P, (0, -T / 2, H / 2 - .1), (W, T / 2, H / 2 + .1), .014); body = smax(body, np.hypot(x, np.maximum(z - (H - .60), 0)) - .62, .01); body = smax(body, brk(P, (.36, 0, 1.36), (.70, -.1, .75), .05, 4.5, seed % 97), .01); lines = np.full(len(P), 9.); fr = y < -T + .03
        for r in range(rows):
            for c in range(cols): u, v = (x - (c - (cols - 1) / 2) * .160) / cs, (z - (1.20 - r * .170)) / cs; on = fr & (np.abs(u) < .75) & (np.abs(v) < .75); lines[on] = np.minimum(lines[on], glyph_dist(G[r * cols + c], u[on], v[on]) * cs)
        rule = np.minimum.reduce([np.abs(z - (1.20 + .085 - r * .170)) for r in range(rows + 1)]); rule = np.maximum(rule, np.abs(x) - .40); cut_ = np.minimum(lines - .0105, rule - .0045); return np.maximum(np.maximum(body, -np.maximum(cut_, y + T - .0095)), y)
    carve(b, f, (-W, -T, -.10), (W, 0, H), .0088, seed=seed, rough=.004, fr=16, moss=.40, grime=.5); ledge(b, (-.62, -.10, .10), (.62, -.10, .10), .44, .20, seed + 1, .5, .8, OLD, r=.022, amp=.008, moss=.5); fallen(b, seed + 2, [(.62, -.42), (.40, -.55)], (.10, .16)); weeds(b, seed + 3, [(-.60, -.36, 0), (-.30, -.38, 0), (.66, -.16, 0), (.18, -.37, 0), (-.68, .02, 0)], (.08, .20))
    return dict(buf=b, hulls=[box_hull(-W, W, -T, 0, 0, H - .05), box_hull(-.62, .62, -.32, .12, 0, .10)])

# =====================================================================================
# 0442 SKY MOSAIC
# =====================================================================================
MW, MH = 2.40, 1.60
def lost(x, z): """Places where the little stones have fallen out: > 0 = bare mortar."""; P = np.stack([x, z, 0 * x], 1); return .5 * fbm3(P * 1.7 + 3.1, 171, 3) + .25 * fbm3(P * 6, 172, 2) + .60 * sstep(.52, .0, np.hypot((x - 1.15) * .9, z - .05)) + .42 * sstep(.36, .0, np.hypot(x + 1.18, (z - 1.40) * 1.1)) - .30
def tex_mosaic(out, n=2048):
    """Picture of the sky over the coast, 2.40 x 1.60 m, set from stones of 16 mm. One picture on the whole map."""
    y, x = np.mgrid[0:n, 0:n]; X_ = ((x + .5) / n - .5) * MW; Z_ = (1 - (y + .5) / n) * MH; c = .0160; i, j = np.floor(X_ / c).astype(int), np.floor(Z_ / c).astype(int); g = np.random.default_rng(1801); R_ = g.random((6, 211, 211)); q = lambda k: R_[k][(i + 100) % 211, j % 211]; an = (q(0) - .5) * .30; u, v = X_ / c - i - .5 + (q(1) - .5) * .08, Z_ / c - j - .5 + (q(2) - .5) * .08; uu, vv = u * np.cos(an) - v * np.sin(an), u * np.sin(an) + v * np.cos(an); s_ = np.maximum(np.abs(uu), np.abs(vv)); half = .445 - .05 * q(3); tile = sstep(half + .03, half - .03, s_); cx, cz = (i + .5) * c, (j + .5) * c; r = q(4); hz = .40
    sky = ramp(np.clip((cz - hz) / 1.1 + .16 * (r - .5), 0, 1), [(0, (.640, .455, .270)), (.10, (.545, .400, .285)), (.28, (.330, .345, .355)), (.60, (.180, .235, .290)), (1, (.115, .150, .200))]); sea = ramp(np.clip(.5 + .5 * np.sin(cz * 95 + 1.1 * np.sin(cx * 9)) * .7 + .5 * (r - .5), 0, 1), [(0, (.140, .210, .220)), (.6, (.250, .345, .340)), (1, (.520, .560, .500))]); col_ = np.where((cz > hz)[..., None], sky, sea); P0 = (-.34, .86); d = np.hypot(cx - P0[0], cz - P0[1]); gold, bone, red = (.600, .430, .180), (.760, .710, .600), (.440, .200, .135)
    for k, rr in enumerate((.17, .30, .43, .56)): col_ = np.where(((np.abs(d - rr) < .0095) & (cz > hz + .01))[..., None], A(gold if k % 2 else bone) * (.86 + .28 * r)[..., None], col_)
    for a, rr, sz, cc in ((62, .17, .034, bone), (200, .30, .046, red), (118, .43, .040, bone), (24, .56, .052, (.300, .400, .420))): px, pz = P0[0] + rr * math.cos(math.radians(a)), P0[1] + rr * math.sin(math.radians(a)); e = np.hypot(cx - px, cz - pz); col_ = np.where((e < sz + .014)[..., None], A((.10, .115, .14)), col_); col_ = np.where((e < sz)[..., None], A(cc) * (.86 + .28 * r)[..., None], col_)
    e = np.hypot(cx - .74, cz - hz); t = np.degrees(np.arctan2(cz - hz, cx - .74)); ray = (np.abs((t + 11.25) % 22.5 - 11.25) * np.pi / 180 * e < .0125) & (e > .20) & (e < .36) & (cz > hz + .02); col_ = np.where(((e < .165) & (cz > hz))[..., None], A((.690, .420, .170)) * (.84 + .32 * r)[..., None], col_); col_ = np.where(ray[..., None], A(gold) * (.86 + .28 * r)[..., None], col_); star = (r > .972) & (cz > .80) & (np.abs(d - .3) > .02) & (e > .4); col_ = np.where(star[..., None], A(bone), col_); col_ = np.where((np.abs(cx + .34) < .008)[..., None] & (cz > .10)[..., None], A(gold) * (.86 + .28 * r)[..., None], col_)
    edge = np.maximum(np.abs(cx) - (MW / 2 - .085), np.maximum(.085 - cz, cz - (MH - .085))); fr = edge > 0; mot = ((i + j) % 6 < 3); col_ = np.where(fr[..., None], np.where(mot[..., None], A(red), A(bone)) * (.84 + .32 * r)[..., None], col_); col_ = col_ * (.90 + .20 * q(5))[..., None]; F = fbm(n, 90, 90, 3, 1802); L = fbm(n, 6, 5, 4, 1803); mo = ramp(np.clip(.5 + .3 * L + .3 * F, 0, 1), [(0, (.270, .245, .215)), (1, (.480, .445, .395))])
    m = lost(cx.ravel(), cz.ravel()).reshape(n, n) > 0; on = tile * ~m; c_ = mix(mo, col_.astype(np.float32), on.astype(np.float32)); c_ = over(c_, (.215, .19, .165), sstep(.1, .5, L + .4 * F) * .35); finish(out, "SkyMosaic", 1.96, c_, on * 2.4 + (q(4) - .5) * .9 * on + F * .5, np.clip(.86 - .42 * on + .10 * F, 0, 1), ao_px=(2, 6))
register_material(MOSAIC, 2.4, tex_mosaic)
def mosaic(seed):
    """Wall picture in a stone frame. Where stones are lost the surface lies 5 mm deeper."""
    b = PBuf(); relief(b, MW, MH, lambda x, z: -.005 * sstep(-.01, .02, lost(x, z)) + .004 * fbm3(np.stack([x, z, 0 * x], 1) * 2.2, 9, 2), .020, .045, MOSAIC, seed, uvroom=True, moss=.10, grime=.25); w = .16; g = np.random.default_rng(seed); K = dict(r=.018, step=.07, amp=.006, chips=.016, grime=.5)
    def row(p0, p1, up, sd, skip=()):                                                         # frame stones, some of them lost
        p0, p1 = A(p0, float), A(p1, float); L = np.linalg.norm(p1 - p0); d = (p1 - p0) / L; n = max(1, round(L / .52)); e = np.linspace(0, L, n + 1); e[1:-1] += g.uniform(-.06, .06, n - 1); M = np.stack([d, np.cross(up, d), up], 1)
        for i in range(n):
            if i not in skip: block(b, (e[i + 1] - e[i] - .010, .105, w - .006), p0 + d * (e[i] + e[i + 1]) / 2, M, OLD, key_seed(seed, sd, i), moss=.35, **K)
    x, y = MW / 2 + w / 2, -.054; row((-x - w / 2, y, MH + w / 2), (x + w / 2, y, MH + w / 2), Z, "t", (0,)); row((-x - w / 2, y, -w / 2), (x + w / 2, y, -w / 2), Z, "b", (4,)); [row((s * x, y, 0), (s * x, y, MH), X * -s, ("s", s), (2,) if s < 0 else (0,)) for s in (-1, 1)]
    carve(b, lambda P: smax(sbox(P, (-1.14, -.045, MH + .075), (.20, .045, .062), .015), brk(P, (-1.10, -.04, MH + .08), (-.8, 0, .65), .03, 9, 3)), (-1.36, -.10, MH), (-.9, 0, MH + .15), .014, seed=seed + 5, moss=.4); carve(b, lambda P: smax(sbox(P, (.72, -.050, -.08), (.26, .045, .072), .015), brk(P, (.80, -.05, -.07), (.8, 0, .35), .035, 9, 4)), (.40, -.10, -.16), (1.0, 0, 0), .014, seed=seed + 6, moss=.4)
    return dict(buf=b, hulls=[box_hull(-MW / 2 - w, MW / 2 + w, -.11, 0, -w, MH + w)])

# =====================================================================================
# 0443 MERIDIAN PILLAR   0452 SURVEY MARKER
# =====================================================================================
def pillar(seed):
    """Square pillar on two steps, broken at 1.7 m, with its upper part on the ground. A brass strip once ran up the south and north face."""
    b = PBuf(); K = dict(r=.022, amp=.008, moss=.5); [ledge(b, (-w / 2, y, z), (w / 2, y, z), w / 3 + .02, .16, key_seed(seed, z, y), .45, .75, OLD, **K) for z, w in ((.14, 1.42), (.30, 1.06)) for y in (-w / 3, 0, w / 3)]; tp = lambda z: .285 - .022 * z
    def shaft(P, z0, z1): x, y, z = P.T; h = tp(z); d = np.maximum(np.maximum(np.abs(x), np.abs(y)) - h, (np.abs(x) + np.abs(y) - h * 1.72) * .7071); return np.maximum(d, np.maximum(z0 - z, z - z1))
    slot = lambda P: np.maximum(np.abs(P[:, 0]) - .017, tp(P[:, 2]) - .013 - np.abs(P[:, 1])); band_ = lambda P, z: np.maximum(shaft(P * A([.93, .93, 1]), -9, 9), np.abs(P[:, 2] - z) - .035)
    f = lambda P: np.maximum(smax(np.minimum(shaft(P, .28, 9), band_(P, .60)), brk(P, (0, 0, 1.66), (.50, .22, .84), .11, 3.2, 5), .012), -slot(P)); carve(b, f, (-.33, -.33, .28), (.33, .33, 2.05), .0165, seed=seed, rough=.007, fr=9, moss=.45)
    for s in (-1, 1): top = 1.44 if s < 0 else 1.70; [beam(b, (0, s * (tp(z0) - .0085), z0), (0, s * (tp(z1) - .0085), z1), .012, .030, BRASS, key_seed(seed, "br", s, z0), up=Y, step=(.10, .02, .02), r=.002, amp=.0008) for z0, z1 in (((.30, .92), (.935, top - .10)) if s < 0 else ((.30, .74),))]
    g = lambda P: np.maximum(smax(np.minimum(shaft(P, 1.5, 2.95), np.minimum(band_(P, 2.62), sbox(P, (0, 0, 2.97), (.27, .27, .055), .02))), -brk(P, (0, 0, 1.70), (.50, .22, .84), .11, 3.2, 5), .012), -slot(P)); M = rot("z", .55) @ rot("y", math.radians(92)); carve(b, g, (-.31, -.31, 1.5), (.31, .31, 3.05), .0165, seed=seed + 1, rough=.007, fr=9, moss=.55, M=M, t=M @ A([0, 0, -2.3]) + A([1.42, -.42, .262]))
    ring = PBuf(); lathe(ring, [(.150, -.014), (.182, -.014), (.182, .014), (.150, .014)], n=48, mat=BRASS, seed=seed, grime=.7); [rod(ring, (math.cos(a) * .150, math.sin(a) * .150, 0), (math.cos(a) * .118, math.sin(a) * .118, 0), .006, BRASS, seed, 8) for a in np.arange(12) * math.pi / 6]; b.merge(ring.xform(rot("y", .30) @ rot("x", .10), (.62, -.92, .060)))
    fallen(b, seed + 2, [(.78, .30), (.55, .62), (-.88, -.50), (1.05, -1.02), (.30, -.86)], (.10, .24)); weeds(b, seed + 3, [(-.75, -.60, 0), (.80, .02, 0), (-.76, .30, 0), (.20, .78, 0), (.98, -.70, 0), (1.62, -.62, 0), (-.20, -.76, 0)], (.10, .26))
    return dict(buf=b, hulls=[box_hull(-.71, .71, -.71, .71, 0, .14), box_hull(-.53, .53, -.53, .53, .14, .30), box_hull(-.29, .29, -.29, .29, .30, 1.62), [tuple(M @ A([x, y, z - 2.3]) + A([1.42, -.42, .262])) for x in (-.27, .27) for y in (-.27, .27) for z in (1.62, 3.0)]])
def survey(seed):
    """Low granite post with a bronze measuring plate, a socket for a tripod and a cast tag."""
    b = PBuf(); H = .78
    def f(P): x, y, z = P.T; h = .150 - .030 * z; d = smax(np.maximum(np.abs(x), np.abs(y)) - h, (np.abs(x) + np.abs(y)) * .7071 - h * 1.28, .01); d = smax(d, z - H, .02); d = np.maximum(d, -z - .05); d = smax(d, brk(P, (.115, -.10, .70), (.62, -.55, .56), .03, 7, 3), .008); return np.maximum(d, -np.maximum(np.maximum(np.abs(x) - .062, np.abs(z - .47) - .047), y + h - .010))
    carve(b, f, (-.16, -.16, -.05), (.16, .16, H + .02), .0105, seed=seed, rough=.005, fr=14, moss=.45); lathe(b, [(0, 0), (.095, 0), (.098, .003), (.098, .009), (.092, .013), (.076, .011), (.074, .013), (0, .013)], (0, 0, H - .004), n=48, mat=BRASS, seed=seed, closed=False, grime=.65); z = H + .0095
    for i in range(24): a = i * math.pi / 12; r0 = .058 if i % 6 == 0 else .066; d = A([math.cos(a), math.sin(a), 0]); beam(b, d * r0 + Z * z, d * .073 + Z * z, .0022, .0030, IRON, key_seed(seed, i), up=Z, step=.02, r=.0005, amp=0.)
    [beam(b, A(p) + Z * (z + .0002), A(q) + Z * (z + .0002), .0026, .0040, IRON, seed, up=Z, step=.02, r=.0006, amp=0.) for p, q in (((-.050, 0, 0), (.050, 0, 0)), ((.050, 0, 0), (.034, .012, 0)), ((.050, 0, 0), (.034, -.012, 0)), ((0, -.030, 0), (0, .030, 0)))]; dome_boss(b, (0, 0, z + .001), Z, .008, seed, BRASS)
    beam(b, (-.055, -.1335, .47), (.055, -.1335, .47), .080, .006, COPPER, seed + 1, up=Y, step=.03, r=.0015, amp=.0004); [dome_boss(b, (x, -.1365, .47), (0, -1, 0), .0055, seed, IRON) for x in (-.045, .045)]; [beam(b, (-.026, -.137, .47 + dz), (.026 - .012 * k, -.137, .47 + dz), .0035, .002, IRON, key_seed(seed, "l", k), up=Y, step=.02, r=.0004, amp=0.) for k, dz in enumerate((.018, .0, -.018))]
    fallen(b, seed + 2, [(-.24, -.12), (.22, .14), (.05, -.27), (-.10, .24), (.27, -.10)], (.08, .15)); weeds(b, seed + 3, [(-.20, .12, 0), (.17, -.19, 0), (-.13, -.22, 0), (.22, .02, 0)], (.10, .24)); return dict(buf=b, hulls=[box_hull(-.15, .15, -.15, .15, 0, H + .01)])

# =====================================================================================
# 0449 OBSERVATION INSTRUMENT CASING   0455 SEALED DOOR
# =====================================================================================
def instrument(seed):
    """Empty housing of an old sky instrument on an iron fork: the optics are gone, the hatch hangs open."""
    b = PBuf(); lathe(b, [(0, 0), (.330, 0), (.335, .012), (.335, .040), (.300, .060), (.150, .085), (.105, .130), (.092, .300), (.088, .560), (.110, .600), (.150, .622), (.150, .660), (0, .660)], n=36, mat=IRON, seed=seed, closed=False, grime=.75); [bolt(b, (.285 * math.cos(a), .285 * math.sin(a), .052), Z, .015, key_seed(seed, a)) for a in np.arange(6) * math.pi / 3]
    lathe(b, [(.112, .655), (.205, .655), (.210, .662), (.210, .690), (.112, .690)], n=48, mat=BRASS, seed=seed, grime=.7); beam(b, (0, -.36, .715), (0, .36, .715), .110, .060, IRON, seed + 1, r=.006, step=.05, amp=.0012, grime=.75); pv = A([0, 0, 1.30]); th = math.radians(28); ax = A([math.cos(th), 0, math.sin(th)])
    for e in (-1, 1): beam(b, (0, e * .345, .69), (0, e * .345, 1.38), .034, .105, IRON, key_seed(seed, "f", e), up=X, taper=.25, r=.006, step=.06, amp=.0012, grime=.75); lathe(b, [(0, 0), (.066, 0), (.066, .018), (.040, .030), (.026, .055), (0, .056)], pv + A([0, e * .362, 0]), (0, e, 0), 28, BRASS, key_seed(seed, "b", e), closed=False, grime=.6)
    M = np.stack([np.cross(Y, ax), Y, ax], 1); q = PBuf(); g = PBuf()                                        # housing along its own axis z = 0 .. 0.98, seen in its own frame
    lathe(q, [(.262, -.02), (.300, -.02), (.300, .050), (.292, .056), (.292, .600), (.300, .606), (.300, .650), (.272, .660), (.272, 1.000), (.282, 1.006), (.282, 1.030), (.256, 1.030), (.256, .650), (.276, .640), (.276, .040), (.262, .030)], n=56, mat=COPPER, seed=seed, grime=.6, rfn=lambda t, r: r * (1 - .035 * np.exp(-((t - 1.2) / .30) ** 2)))
    lathe(q, [(0, .030), (.279, .030), (.279, .045), (0, .045)], n=40, mat=IRON, seed=seed + 2, closed=False, grime=.9); [lathe(q, [(.2925, z), (.306, z), (.306, z + .022), (.2925, z + .022)], n=56, mat=BRASS, seed=key_seed(seed, z), grime=.6) for z in (.120, .320, .560)]; [lathe(q, [(.255, z), (.2765, z), (.2765, z + .010), (.255, z + .010)], n=48, mat=IRON, seed=seed, grime=.8) for z in (.250, .450)]
    for k in range(3): a = 2.35 + k * 2.09; [rod(q, (.225 * math.cos(a + d), .225 * math.sin(a + d), .050), (.225 * math.cos(a + d), .225 * math.sin(a + d), .640), .006, BRASS, seed, 8, grime=.7) for d in (0, .16)]
    b.merge(q.xform(M, pv - ax * .42)); L = lambda x, y, z: pv - ax * .42 + M @ A([x, y, z])
    hc = L(.0, -.285, .82); hd = A([0, -1., 0]); lathe(b, [(.056, -.022), (.078, -.022), (.078, .016), (.056, .016)], hc, hd, 32, BRASS, seed, grime=.6); lathe(b, [(0, .010), (.0555, .010), (.0555, .012), (0, .013)], hc, hd, 28, IRON, seed, closed=False, grime=1.)                    # closed eye on the side
    d0 = L(.0, 0, 1.030); lid = d0 + M @ A([-.300, 0, .012]); Q = np.stack([M @ unit(A([-.45, 0, -.89])), Y, np.cross(M @ unit(A([-.45, 0, -.89])), Y)], 1); lathe(b, [(0, -.006), (.262, -.006), (.268, 0), (.262, .010), (.10, .022), (0, .024)], lid + Q[:, 0] * .285, Q[:, 2], 40, COPPER, seed + 5, closed=False, grime=.7); [rod(b, lid + Y * e * .05 - Q[:, 2] * .002 + Q[:, 0] * -.012, lid + Y * e * .05 + Q[:, 0] * .06, .0085, IRON, seed, 8) for e in (-1, 1)]; rod(b, lid - Y * .075 - Q[:, 0] * .012, lid + Y * .075 - Q[:, 0] * .012, .010, IRON, seed, 10)
    P = [pv + A([math.cos(a) * .405, .312, math.sin(a) * .405]) for a in np.radians(np.linspace(-150, -20, 25))]; sweep(b, P, np.repeat(Y[None], 25, 0), nrm(A(P) - pv - A([0, .312, 0])), .016, .034, BRASS, seed + 6, 8, 6., .6); [rod(b, pv + A([math.cos(a) * .416, .312, math.sin(a) * .416]), pv + A([math.cos(a) * .440, .312, math.sin(a) * .440]), .0045, BRASS, seed, 6) for a in np.radians(np.arange(-146, -20, 9))]; [rod(b, pv + A([math.cos(a) * .02, .312, math.sin(a) * .02]), pv + A([math.cos(a) * .395, .312, math.sin(a) * .395]), .008, IRON, seed, 8) for a in np.radians((-140, -85, -30))]; rod(b, pv + Y * .285, pv + Y * .330, .030, IRON, seed, 14)          # spokes run from the axle to the graduated arc
    lathe(b, [(.075, -.010), (.090, -.010), (.090, .010), (.075, .010)], (0, -.43, .98), (0, 1, 0), 32, IRON, seed, grime=.7); rod(b, (0, -.43, .98), (0, -.345, .98), .010, BRASS, seed, 10); [rod(b, (0, -.43, .98), (.078 * math.cos(a), -.43, .98 + .078 * math.sin(a)), .0055, IRON, seed, 6) for a in np.arange(5) * 2 * math.pi / 5]
    weather(b, .25, .25, .25, seed); weeds(b, seed + 7, [(.33, .10, 0), (-.30, .20, 0), (-.05, -.36, 0)], (.08, .18)); H = [disc_hull(.33, 0, .06), disc_hull(.15, .06, .69), box_hull(-.06, .06, -.40, .40, .68, 1.40), [tuple(L(.30 * math.cos(a), .30 * math.sin(a), z)) for a in np.arange(8) * math.pi / 4 for z in (-.02, 1.03)]]
    return dict(buf=b, hulls=H)
def sealed_door(seed):
    """Two bronze leaves in a stone frame, closed with three iron bars and lead seals. Scenery: it does not open."""
    b = PBuf(); W, H, T = .86, 2.36, .42; K = dict(r=.018, amp=.007, moss=.25)
    for s in (-1, 1):
        z = 0.; i = 0
        while z < H - .01: h = min((.46, .38, .50, .42, .36)[i % 5], H - z); h = H - z if H - z - h < .15 else h; w = (.40, .52)[i % 2]; block(b, (w - .008, T, h - .008), (s * (W + w / 2), -T / 2, z + h / 2), mat=OLD, seed=key_seed(seed, s, i), r=.018, step=.08, amp=.007, chips=.016, moss=.25 * (z < .8) + .08, grime=.5); z += h; i += 1
    xs = [-1.36, -.52, .50, 1.36]; [block(b, (x1 - x0 - .008, T + .04, .40), ((x0 + x1) / 2, -T / 2 - .02, H + .205), mat=OLD, seed=key_seed(seed, "l", x0), r=.020, step=.08, amp=.007, chips=.018, moss=.35) for x0, x1 in zip(xs, xs[1:])]; ledge(b, (-1.42, -.26, H + .53), (1.42, -.26, H + .53), .52, .12, seed + 1, .6, 1., OLD, **{**K, "moss": .5}); ledge(b, (-.98, -.32, .10), (.98, -.32, .10), .64, .16, seed + 2, .6, .9, OLD, **K)
    yb = -.150; z0 = .105
    for s in (-1, 1):
        x = s * .428; block(b, (.845, .070, H - z0 - .015), (x, yb + .035, (H + z0) / 2), mat=IRON, seed=key_seed(seed, "lf", s), r=.006, step=.20, amp=.0012, grime=.9)
        for zc, hh in ((.44, .50), (1.17, .72), (1.93, .60)): block(b, (.665, .022, hh), (x, yb - .009, zc), mat=COPPER, seed=key_seed(seed, "pn", s, zc), r=.009, step=.08, amp=.0015, grime=.5); block(b, (.50, .020, hh - .165), (x, yb - .026, zc), mat=COPPER, seed=key_seed(seed, "pm", s, zc), r=.009, step=.08, amp=.0015, grime=.4); [dome_boss(b, (x + dx * .375, yb + .002, zc + dz), (0, -1, 0), .013, seed, BRASS) for dx in (-1, 1) for dz in (-hh * .32, 0, hh * .32)]
        lathe(b, [(0, 0), (.120, 0), (.128, .008), (.110, .018), (.070, .012), (.040, .026), (0, .030)], (x, yb - .034, 1.17), -Y, 40, BRASS, key_seed(seed, "bs", s), closed=False, grime=.6); [rod(b, (s * (W - .012), yb - .020, zc - .09), (s * (W - .012), yb - .020, zc + .09), .026, IRON, key_seed(seed, "hg", s, zc), 14, grime=.7) for zc in (.44, 1.17, 1.93)]
    for k, zc in enumerate((.80, 1.555, 2.25)):
        beam(b, (-W - .16, yb - .078, zc), (W + .16, yb - .078, zc), .026, .095, IRON, key_seed(seed, "bar", k), r=.004, step=.07, amp=.0015, grime=.8) if k < 2 else beam(b, (-W + .01, yb - .056, zc - .005), (W - .01, yb - .056, zc - .005), .022, .060, IRON, key_seed(seed, "bar", k), r=.004, step=.07, amp=.0015, grime=.8)
        if k < 2: [beam(b, (s * (W - .30), yb - .030, zc), (s * (W - .30), yb - .072, zc), .060, .150, IRON, key_seed(seed, "cl", k, s), r=.004, step=.05, amp=.001, grime=.8) for s in (-1, 1)]; [bolt(b, (s * (W - .30), yb - .093, zc), -Y, .017, key_seed(seed, "bb", k, s)) for s in (-1, 1)]
        if k < 2:
            c = A([.0, yb - .092, zc]); [tube(b, path(seed + k, [c + A([s * .16, .002, .055]), c + A([s * .09, -.012, .012]), c + A([0, -.010, -.050])], .02, 12), .0045, IRON, 7, seed) for s in (-1, 1)]; lathe(b, [(0, 0), (.052, 0), (.058, .006), (.056, .014), (.040, .017), (.036, .012), (0, .012)], c + A([0, -.002, -.075]), -Y, 26, GRIT, key_seed(seed, "se", k), closed=False, grime=.5, rfn=lambda t, r, k=k: r * (1 + .05 * np.sin(3 * t + k) + .03 * np.sin(7 * t)))
    block(b, (.022, .030, H - z0 - .06), (0, yb - .012, (H + z0) / 2), mat=IRON, seed=seed + 9, r=.004, step=.2, amp=.001, grime=.8); sprout(b, seed + 10, (1.18, -T - .02, 1.55), (0, -1, 0), .85, 40, hang=True); weeds(b, seed + 11, [(-1.05, -.50, 0), (1.12, -.52, 0), (.72, -.66, 0), (-.70, -.66, .0), (1.36, -.46, 0)], (.10, .26)); fallen(b, seed + 12, [(-1.25, -.62), (-1.02, -.78)], (.12, .20))
    return dict(buf=b, hulls=[box_hull(-1.40, -W, -T, 0, 0, H), box_hull(W, 1.40, -T, 0, 0, H), box_hull(-1.42, 1.42, -T - .1, 0, H, H + .53), box_hull(-W, W, -.24, -.08, 0, H), box_hull(-.98, .98, -.64, -.08, 0, .10)])

# =====================================================================================
# 0451 FALLEN STATUE   0457 RELIC FRAGMENTS   0458 MEMORIAL STAIR
# =====================================================================================
def figure():
    """Cloaked figure of nobody in particular, hands folded over a plain disc; upright, z = 0 at the hem."""
    s = Sculpt(); s.bone((0, 0, .02), (0, 0, .80), .335, .265, .06, .86, X); s.bone((0, -.215, 1.28), (0, .215, 1.28), .135, .135, .10); s.bone((0, 0, .70), (0, 0, 1.24), .270, .235, .10, .80, X); s.bone((.0, 0, 1.34), (.015, 0, 1.50), .100, .088, .05); s.ball((.030, 0, 1.590), (.118, .102, .142), .04); s.ball((-.035, 0, 1.600), (.160, .150, .200), .05); s.ball((.165, 0, 1.585), (.120, .083, .128), .035, neg=True); s.ball((.052, 0, 1.578), (.096, .076, .116), .02); s.bone((.142, 0, 1.612), (.158, 0, 1.560), .013, .017, .02)
    for e in (-1, 1): s.bone((.02, e * .265, 1.24), (.085, e * .315, .985), .098, .092, .06); s.bone((.085, e * .315, .985), (.235, e * .070, .930), .088, .055, .06); s.ball((.120, e * .036, 1.604), (.030, .021, .013), .015, neg=True)
    s.ball((.262, 0, .925), (.045, .085, .060), .03); return s
def cloth_folds(P): t = np.arctan2(P[:, 1], P[:, 0]); k = sstep(1.35, .95, P[:, 2]); return .020 * k * np.sin(t * 13 + 1.6 * np.sin(P[:, 2] * 3.1) + 2.2 * fbm3(P * A([2, 2, .7]), 31, 2)) + .010 * sstep(1.45, 1.2, P[:, 2]) * (1 - k) * np.sin(P[:, 2] * 46 + 6 * P[:, 0])
def statue(seed, part="upper"):
    s = figure(); b = PBuf(); cut_ = lambda P: brk(P, (0, 0, .62), (.30, .12, .94), .10, 3.2, 41); disc = lambda P: smax(scyl(P, (.262, 0, 1.030), .155, .036, .010, 0), -scyl(P, (.300, 0, 1.030), .110, .012, .004, 0), .004)
    body = lambda P: np.minimum(s.at(P, .3) - cloth_folds(P), disc(P))
    if part == "upper":
        f = lambda P: smax(smax(body(P), -cut_(P), .012), brk(P, (-.02, .27, 1.36), (-.35, .85, .45), .05, 6, 42), .01); M = rot("z", 2.55) @ rot("x", .34) @ rot("y", math.radians(-76)); q = PBuf(); carve(q, f, (-.42, -.48, .40), (.48, .48, 1.86), .0150, seed=seed, rough=.006, fr=12, moss=.0, grime=.5); V = np.concatenate(q.V) @ M.T; lo = np.quantile(V[:, 2], .004); c = V.mean(0); q.xform(M, (-c[0], -c[1], -lo - .055))
        def grow_(V, C): C = C.copy(); n = fbm3(V * 5, 77, 3); up = sstep(.10, .55, V[:, 2]); C[:, 1] = np.clip(.55 * up * (.55 + 1.6 * n) + .45 * sstep(.16, .0, V[:, 2]), 0, .9); C[:, 2] = np.clip(C[:, 2] + .4 * sstep(.14, 0, V[:, 2]), 0, 1); return C
        q.paint(grow_); b.merge(q); g = np.random.default_rng(seed); fallen(b, seed + 1, [(.92, .42), (-.95, -.35), (.55, -.55), (-.62, .50), (1.02, -.05)], (.07, .17)); weeds(b, seed + 2, [(-.75, -.34, 0), (-.20, -.46, 0), (.40, -.40, 0), (.82, .20, 0), (-.95, .10, 0), (.10, .44, 0), (-.52, .40, 0)], (.10, .28)); hull = np.concatenate(q.V); hull = hull[::max(1, len(hull) // 400)]; return dict(buf=b, hulls=[[tuple(p) for p in hull[hull[:, 0] < .1]], [tuple(p) for p in hull[hull[:, 0] >= .1]]])
    f = lambda P: smax(np.maximum(body(P), -P[:, 2] - .02), cut_(P), .012); carve(b, f, (-.42, -.42, 0), (.42, .42, .95), .0150, seed=seed, rough=.006, fr=12, moss=.45, t=(0, 0, .72)); K = dict(r=.020, amp=.007)
    [block(b, (.50, 1.00, .50), (e * .252, 0, .33), mat=OLD, seed=key_seed(seed, e), step=.08, chips=.018, moss=.2, **K) for e in (-1, 1)]; [ledge(b, (-.62, y, .10), (.62, y, .10), .42, .16, key_seed(seed, "p", y), .5, .8, OLD, moss=.5, **K) for y in (-.41, 0, .41)]; [ledge(b, (-.56, y, .72), (.56, y, .72), .38, .14, key_seed(seed, "c", y), .5, .8, OLD, moss=.4, **K) for y in (-.37, 0, .37)]; weeds(b, seed + 2, [(.66, .30, 0), (-.40, -.66, 0), (-.68, .10, 0), (.20, .68, 0)], (.10, .24))
    return dict(buf=b, hulls=[box_hull(-.62, .62, -.62, .62, 0, .10), box_hull(-.56, .56, -.56, .56, .10, .72), disc_hull(.33, .72, 1.42)])

def tex_relic(out, n=1024):
    """Outside of an old jar: v = height, u = round. Slip bands with waves and dots, worn through to the red clay."""
    y, x = (np.mgrid[0:n, 0:n] + .5) / n; v = 1 - y; L, F, W_ = fbm(n, 5, 5, 4, 1901), fbm(n, 50, 50, 3, 1902), fbm(n, 12, 12, 4, 1903); clay = ramp(np.clip(.5 + .4 * L + .2 * F, 0, 1), [(0, (.330, .180, .120)), (.5, (.455, .265, .180)), (1, (.565, .360, .255))]); slip = ramp(np.clip(.5 + .35 * L, 0, 1), [(0, (.560, .505, .415)), (1, (.720, .665, .560))]); blk = A((.115, .110, .108)); c = clay.copy(); on = (v > .30) & (v < .86); c = np.where(on[..., None], slip, c); lin = np.minimum.reduce([np.abs(v - k) for k in (.30, .325, .52, .545, .86, .835)]); wv = np.abs(v - .43 - .045 * np.sin(x * 2 * np.pi * 9)); ar = np.abs(np.hypot(((x * 7) % 1 - .5) / 7 * 2.2, v - .56) - .115); ar2 = np.abs(np.hypot(((x * 7) % 1 - .5) / 7 * 2.2, v - .56) - .075); dt = np.hypot(((x * 7) % 1 - .5) / 7 * 2.2, v - .60); p = (lin < .0055) | (np.abs(wv) < .010) | ((np.minimum(ar, ar2) < .0085) & (v > .56) & (v < .83)) | (dt < .020)
    c = np.where((p & on)[..., None], blk * (1 + .5 * F)[..., None], c); wear = sstep(.16, .34, W_ + .45 * F); c = over(c, clay, wear * on * .95); c = over(c, (.225, .195, .165), sstep(.15, .5, L + F * .5) * .4); finish(out, "PaintedRelicWare", .9, c, F * .35 + .25 * np.sin(v * 2 * np.pi * 90) * .4 - wear * .15, np.clip(.62 + .15 * wear + .1 * F, 0, 1), ao_px=(2, 5))
register_material(POT, .9, tex_relic)
JAR = [(.075, .0), (.115, .030), (.175, .120), (.205, .220), (.195, .320), (.145, .405), (.095, .450), (.080, .490), (.090, .525), (.105, .540)]
def jar_at(u, v): """Point and normal of the jar at u = 0..1 round, v = 0..1 up."""; k = np.asarray(v) * (len(JAR) - 1); r, z = catmull(A(JAR)[:, 0], k), catmull(A(JAR)[:, 1], k); e = 1e-3; r2, z2 = catmull(A(JAR)[:, 0], np.minimum(k + e, len(JAR) - 1)), catmull(A(JAR)[:, 1], np.minimum(k + e, len(JAR) - 1)); r1, z1 = catmull(A(JAR)[:, 0], np.maximum(k - e, 0)), catmull(A(JAR)[:, 1], np.maximum(k - e, 0)); a = np.asarray(u) * 2 * np.pi; nr, nz = z2 - z1, -(r2 - r1); l = np.maximum(np.hypot(nr, nz), 1e-9); return np.stack([r * np.cos(a), r * np.sin(a), z], -1), np.stack([nr / l * np.cos(a), nr / l * np.sin(a), nz / l], -1)
def shell(b, UVg, t, seed):
    """Closed piece of pottery over a grid of jar coordinates (n, m, 2); broken edges show raw clay."""
    n, m = UVg.shape[:2]; P, N = jar_at(UVg[..., 0], UVg[..., 1]); i = np.arange(n * m).reshape(n, m); q = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); fl = np.einsum("ij,ij->i", np.cross(P.reshape(-1, 3)[q[:, 1]] - P.reshape(-1, 3)[q[:, 0]], P.reshape(-1, 3)[q[:, 3]] - P.reshape(-1, 3)[q[:, 0]]), N.reshape(-1, 3)[q[:, 0]]).sum() < 0; q = q[:, ::-1] if fl else q; C = np.zeros((n * m, 4)); C[:, 2] = .25; C[:, 3] = .5; U = UVg.reshape(-1, 2); b.add(P.reshape(-1, 3), q, U[q], C, POT); In = (P - N * t).reshape(-1, 3); T = np.stack([U[:, 0] * 1.2, U[:, 1] * .7], 1) / core.TILE_M[TERRA]; b.add(In, q[:, ::-1], T[q[:, ::-1]], C + A([0, 0, .3, 0]), TERRA)
    rim = np.r_[i[0, :-1], i[:-1, -1], i[-1, :0:-1], i[:0:-1, 0]]; rn = np.roll(rim, -1); a, c = P.reshape(-1, 3), In; V = np.stack([a[rim], c[rim], c[rn], a[rn]], 1); V = V[:, ::-1] if fl else V; k = len(rim); s_ = np.arange(k) * .012; w = np.stack([np.stack([s_, 0 * s_], 1), np.stack([s_, 0 * s_ + t], 1), np.stack([s_ + .012, 0 * s_ + t], 1), np.stack([s_ + .012, 0 * s_], 1)], 1) / core.TILE_M[TERRA] * 2; C = np.zeros((4 * k, 4)); C[:, 3] = .6; f = np.arange(4 * k).reshape(-1, 4); return b.add(V.reshape(-1, 3), f, w, C, TERRA)
def shard(seed, u, v, du, dv, k=6, t=.0085):
    """One potsherd: an uneven polygon on the jar, laid flat with its hollow side down."""
    g = np.random.default_rng(seed); a = np.sort((np.arange(k) + g.uniform(-.30, .30, k)) * 2 * np.pi / k); R_ = g.uniform(.72, 1.1, k); m = 25; th = np.linspace(a[0], a[0] + 2 * np.pi, m); px, py = np.interp(th, np.r_[a, a[0] + 2 * np.pi], np.r_[R_ * np.cos(a), R_[0] * np.cos(a[0])]), np.interp(th, np.r_[a, a[0] + 2 * np.pi], np.r_[R_ * np.sin(a), R_[0] * np.sin(a[0])]); w = (g.random(m) - .5) * .05; w[-1] = w[0]; px, py = px * (1 + w), py * (1 + w); rr = np.linspace(-1, 1, 9); b = PBuf(); X_ = np.linspace(-1, 1, 11); G = []
    for r_ in rr:                                                                             # square grid pressed into the polygon
        row = []
        for c_ in X_: mx = max(abs(r_), abs(c_)); ang = math.atan2(r_, c_); q = (ang - a[0]) % (2 * np.pi) + a[0]; row.append((u + du * mx * np.interp(q, th, px), v + dv * mx * np.interp(q, th, py)))
        G.append(row)
    shell(b, np.clip(A(G), [-9, 0.004], [9, .996]), t, seed); P, N = jar_at(u, v); e = unit(np.cross(Z, N)); M = np.stack([e, np.cross(N, e), N]); return b.xform(M, -M @ P)
def relics(seed):
    """Foot of a painted jar still standing, with eleven sherds, a handle and a broken rim round it."""
    b = PBuf(); g = np.random.default_rng(seed); u = np.linspace(0, 1, 49); top = .50 + .16 * np.sin(u * 2 * np.pi * 1. + .6) + .07 * np.sin(u * 2 * np.pi * 3 + 2) + .030 * np.interp(u * 24 % 24, np.arange(25), np.r_[g.uniform(-1, 1, 24), 0]); top[-1] = top[0]; q = PBuf(); shell(q, np.stack([np.repeat(u[:, None], 17, 1), np.linspace(.004, 1, 17)[None] * top[:, None]], -1), .0095, seed); lathe(q, [(0, -.004), (.074, -.004), (.084, .002), (.076, .012), (.040, .014), (0, .014)], n=32, mat=TERRA, seed=seed, closed=False); b.merge(q.xform(rot("x", .05) @ rot("y", -.06), (0, 0, .010)))
    for i, (x, y, uu, vv, du, dv, tilt) in enumerate(((.33, .06, .05, .62, .085, .13, .08), (.26, -.20, .25, .66, .070, .11, -.10), (.42, -.14, .42, .55, .055, .09, .12), (-.30, -.16, .55, .60, .090, .14, .06), (-.38, .10, .70, .70, .060, .10, -.12), (.10, -.34, .84, .52, .065, .11, .10), (-.12, -.33, .15, .78, .060, .09, -.05), (.08, .33, .35, .60, .075, .11, .10), (-.22, .30, .50, .50, .050, .08, .08), (.50, .10, .62, .66, .035, .06, 0), (-.46, -.08, .78, .58, .030, .05, 0))):
        s_ = shard(key_seed(seed, i), uu, vv, du, dv, 5 + i % 3); s_.xform(rot("z", g.uniform(0, 6.28)) @ rot("x", tilt) @ rot("y", g.normal(0, .06))); lo = np.concatenate(s_.V)[:, 2].min(); b.merge(s_.xform(t=(x, y, -lo - .002)))
    uu = np.linspace(.02, .36, 21); lw = .815 + .030 * np.interp(np.arange(21), np.arange(0, 22, 2.), g.uniform(-1, 1, 11)); r_ = PBuf(); shell(r_, np.stack([np.repeat(uu[:, None], 9, 1), lw[:, None] + (.996 - lw[:, None]) * np.linspace(0, 1, 9)[None]], -1), .0095, seed + 3); r_.xform(rot("x", math.pi - .35) @ rot("z", 1.2)); lo = np.concatenate(r_.V)[:, 2].min(); c = np.concatenate(r_.V).mean(0); b.merge(r_.xform(t=(-.08 - c[0], .46 - c[1], -lo - .002)))
    h = path(seed, [(-.052, 0, .0145), (-.040, .018, .0150), (0, .036, .0150), (.045, .024, .0150), (.066, -.012, .0145)], 0, 20); tube(b, h @ rot("z", .8).T + A([.36, .28, 0]), np.interp(np.linspace(0, 1, 20), [0, .5, 1], [.0155, .0125, .0160]), TERRA, 10, seed, amp=.0015); [blob(b, (*p, .004), (r, r * .8, r * .55), TERRA, key_seed(seed, "c", p), 3) for p, r in (((.20, .22), .013), ((-.30, .22), .010), ((.30, -.34), .012), ((-.02, -.24), .009), ((.18, -.10), .008), ((-.20, -.05), .010))]
    return dict(buf=b, hulls=[disc_hull(.21, 0, .30)])
def memstair(seed):
    """Six worn steps between low cheek walls with a carved band; the left wall has lost its end."""
    b = PBuf(); n, ri, tr, W = 6, .16, .38, 1.30; K = dict(r=.020, amp=.007, moss=.30)
    for i in range(n): y = -n * tr + (i + .5) * tr; q = PBuf(); ledge(q, (-W, y + .02, ri * (i + 1)), (W, y + .02, ri * (i + 1)), tr + .05, ri + .03, key_seed(seed, i), .55, .95, OLD, step=.07, **K); zt = ri * (i + 1); q.deform(lambda V, y=y, zt=zt: V - np.outer(np.exp(-((V[:, 0] - .05 * math.sin(i * 2.)) / .52) ** 2) * sstep(zt - .10, zt - .01, V[:, 2]) * (.030 * sstep(y + tr * .5, y - tr * .5, V[:, 1]) + .008), Z)); b.merge(q)
    prism(b, [(-n * tr + .10, 0), (0, 0), (0, n * ri - .06), (-tr, n * ri - .06)], (A([W - .02, 0, 0]), YZX), 2 * W - .04, GRIT, seed); ledge(b, (-W - .36, .22, n * ri), (W + .36, .22, n * ri), .44, .20, seed + 1, .6, 1., OLD, **K); block(b, (2 * W + .72, .40, n * ri - .2), (0, .21, (n * ri - .2) / 2), mat=GRIT, seed=seed + 2, r=.01, step=.3)
    slope = n * ri / (n * tr); zc = lambda y: np.clip(.46 + (y + n * tr) * slope, .46, 9.)
    for s in (-1, 1):
        x = s * (W + .18); y0 = -n * tr - .28 if s > 0 else -n * tr + .52; f = lambda P, s=s, y0=y0: smax(np.maximum(np.maximum(np.abs(P[:, 0]) - .165, np.maximum(y0 - P[:, 1], P[:, 1] - .42)), np.maximum(-P[:, 2] - .05, (P[:, 2] - zc(P[:, 1]) + .05) * .92)), brk(P, (0, y0 + .10, .50), (.1, -.86, .50), .12, 3., 11) if s < 0 else P[:, 2] - 9, .02)
        def band(P, s=s): u = (P[:, 1] + n * tr) * .922 ; w = P[:, 2] - zc(P[:, 1]) + .235; wv = np.abs(w - .038 * np.sin(u * 15.0)) - .0165; wv2 = np.abs(w + .038 * np.sin(u * 15.0)) - .0165; ln = np.minimum(np.abs(w - .088), np.abs(w + .088)) - .009; d = np.minimum(np.minimum(wv, wv2), ln); return np.maximum(np.maximum(d, np.abs(np.abs(P[:, 0]) - .165) - .011), np.maximum(-P[:, 1] - n * tr - .20, P[:, 1] - .36))
        fb = lambda P, f=f, s=s, y0=y0: np.minimum(f(P), np.maximum(band(P), brk(P, (0, y0 + .10, .50), (.1, -.86, .50), .12, 3., 11) if s < 0 else P[:, 1] * 0 - 9)); carve(b, fb, (-.18, y0 - .02, -.05), (.18, .42, zc(.42) + .02), .0165, seed=key_seed(seed, "ch", s), rough=.006, fr=10, moss=.4, t=(x, 0, 0)); cap = [(x, y0 + (.0 if s > 0 else .42)), (x, .44)]
        L0, L1 = cap[0][1], cap[1][1]; ys = np.linspace(max(L0, -n * tr), L1, 5); 
        for i, (ya, yb_) in enumerate(zip(ys, ys[1:])): p0, p1 = A([x, ya + .006, zc(ya) - .010]), A([x, yb_ - .006, zc(yb_) - .010]); d = unit(p1 - p0); M = np.stack([d, unit(np.cross(Z, d)), np.cross(d, unit(np.cross(Z, d)))], 1); block(b, (np.linalg.norm(p1 - p0), .42, .10), (p0 + p1) / 2, M, OLD, key_seed(seed, "cap", s, i), r=.020, step=.08, amp=.007, chips=.016, moss=.45)
    lathe(b, [(0, 0), (.135, 0), (.150, .02), (.150, .05), (.105, .08), (.155, .20), (.175, .28), (.155, .36), (.090, .42), (0, .435)], (W + .18, -n * tr - .13, zc(-n * tr) - .060), n=32, mat=OLD, seed=seed + 5, closed=False, grime=.5); fallen(b, seed + 6, [(-W - .20, -n * tr - .12), (-W - .52, -n * tr + .20), (-W + .18, -n * tr - .34), (-W - .62, -n * tr - .30)], (.18, .32)); weeds(b, seed + 7, [(-W + .02, -n * tr + .02, 0), (W - .04, -1.52, .32), (-W + .05, -.76, .64), (W + .45, -1.9, 0), (-W - .50, -1.2, 0), (W + .42, -.8, 0), (.40, -n * tr - .04, 0), (-W + .1, -.40, .80)], (.10, .24))
    H = [box_hull(-W, W, -n * tr + i * tr, 0 if i < n - 1 else .44, max(i * ri - .02, 0), (i + 1) * ri) for i in range(n)] + [[(x_, y, z) for x_ in (s * W, s * (W + .39)) for y, z in ((ya, 0), (ya, zc(ya) + .07), (.44, 0), (.44, zc(.44) + .07))] for s, ya in ((1, -n * tr - .28), (-1, -n * tr + .60))]
    return dict(buf=b, hulls=H)
