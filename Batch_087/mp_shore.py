"""Shore of the market picture: rocks under thick bladder weed, a low-tide sand bank, the green headland across the water and the glasshouses on it.

Harbour datum: high water -0.90, low water -2.40."""
from mp_fish import *
import mp_landbase as LB, sp_cards as SC
from civ_iron import GIRON
from water_base import SAND, SHORE, RPEB
CAT = "Terrain and geological forms"
# ------------------------------------------------------------------ weed rocks
def icos(sub):
    V, F = core._ico(sub); return A(V, float), np.asarray(F)[:, :3]
def body(seed, R, facet=.22, amp=.12, freq=1.2):
    """Surface function of one boulder: unit directions -> points. Planed like broken rock, then roughened."""
    g = np.random.default_rng(seed); o = g.uniform(-50, 50, 3); N_ = nrm(g.normal(size=(13, 3))); K_ = g.uniform(1 - facet, 1., 13); yaw = g.uniform(0, 6.283); M = rot("z", yaw)
    def f(D):
        D = nrm(A(D, float)); d = np.minimum(1., np.min(K_[None] / np.maximum(D @ N_.T, 1e-3), 1)); r = d * (1 + amp * noise3(D * freq + o, seed % 71) + .035 * noise3(D * 4.5 + o, 11)); return (D * r[:, None] * A(R, float)) @ M.T
    return f
def boxuv(b, V, F, C, mat, tile=None):
    """Faces with a UV of their own by the main direction of their normal; the shading stays smooth."""
    P = V[F]; n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); ax = np.abs(n) * A([1, 1, 1.15]); k = ax.argmax(1); T_ = tile or TILE_M[mat]; U_ = np.where((k == 2)[:, None], P[..., 0], np.where((k == 1)[:, None], P[..., 0], P[..., 1])); W = np.where((k == 2)[:, None], P[..., 1], P[..., 2]); b.add(V, F, np.stack([U_, W], -1) / T_, C, mat); return b
def weed_rock(b, c, R, seed, cover=.62, n=170, sub=4, L=.42, sink=.28):
    """Boulder at c with a mat of weed on its upper side and fronds that trail down over it. Bare stone stays on some patches."""
    c = A(c, float); g = np.random.default_rng(seed); f = body(seed, R); D, F = icos(sub); P = f(D); e = 1e-3; zc_ = R[2] * (1 - 2 * sink); keep = (P[:, 2] > -zc_ - .30 * R[2] - .06)[F].any(1); used, inv = np.unique(F[keep], return_inverse=True); Pn = P[used] + c + Z * zc_; w = sstep(.10, -.30, P[used][:, 2] / R[2])
    boxuv(b, Pn, inv.reshape(-1, 3), np.stack([.25 + .55 * w, .35 * sstep(.1, .5, noise3(D[used] * 2.2, 5)), .45 + 0 * w, .35 + .3 * noise3(D[used] * 1.3, 9)], 1), SHORE)
    ms = lambda D: sstep(.0, .22, cover - .5 + .62 * noise3(nrm(D) * 1.9 + seed % 31, 13) + .30 * nrm(D)[:, 2] - .55 * sstep(-.05, -.45, nrm(D)[:, 2])); m = ms(D); th = m * (.030 + .055 * (.5 + .5 * noise3(D * R[0] * 7., 17)) + .020 * noise3(D * R[0] * 19., 19)) - .030 * (1 - m); k2 = (m > .02)[F].any(1) & keep
    if k2.any(): us, iv = np.unique(F[k2], return_inverse=True); Q = P[us] + nrm(P[us] / A(R, float) ** 2) * th[us][:, None] + c + Z * zc_; boxuv(b, Q, iv.reshape(-1, 3), np.stack([.30 + 0 * us, 0 * us, .15 + 0 * us, .45 + .50 * (.5 + .5 * noise3(D[us] * 5, 23))], 1), WRACK, .24)
    rows, roots, n = [], 0, int(n * 1.8)
    for i in range(n * 4):                                                               # fronds: walk downhill on the surface
        if roots >= n: break
        d = nrm(g.normal(size=3) * A([1, 1, .8])); d[2] = abs(d[2]) if g.random() < .8 else d[2]; d = nrm(d)
        if d[2] < -.15 or ms(d[None])[0] < .45: continue
        q, l, LL = [], 0., L * g.uniform(.6, 1.4) * min(1.3, .7 + R[2]); a = math.atan2(d[1], d[0]) + g.normal(0, .25); ph = math.acos(np.clip(d[2], -1, 1)); st = LL / 7; ok = True
        for j in range(8):
            v = A([math.sin(ph) * math.cos(a), math.sin(ph) * math.sin(a), math.cos(ph)]); p = f(v[None])[0]; nn = nrm(p / A(R, float) ** 2); q.append(p + nn * (.055 + .030 * math.sin(j * .8 + i) + .030 * (ms(v[None])[0] > .4))); ph += st / max(.25 * R[2] + .75 * (R[0] + R[1]) / 2, .2); a += g.normal(0, .06)
            if q[-1][2] < -zc_ + .01: q[-1][2] = -zc_ + .012 + .01 * g.random()
        rows.append((A(q) + c + Z * zc_, nrm(np.cross(nrm(p / A(R, float) ** 2), q[-1] - q[0] + 1e-6)), g.uniform(.011, .023) * (1 + .25 * R[0]), key_seed(seed, i), i)); roots += 1
    [frond_flat(b, *r) for r in rows]; return b
def frond_flat(b, P, side, w, seed, k):
    """Single trailing frond: two strips back to back, one quarter of the weed picture wide."""
    g = np.random.default_rng(seed); n = len(P); t = np.linspace(0, 1, n); W = w * np.interp(t, [0, .15, .6, .9, 1], [.5, 1., .95, .7, .15]) * (1 + .15 * np.sin(t * 17 + seed % 7)); T_ = nrm(np.gradient(P, axis=0)); S_ = nrm(side - T_ * (T_ @ side)[:, None]); tw = .5 * np.sin(t * g.uniform(3, 7) + g.uniform(0, 6)); N_ = np.cross(T_, S_); S_ = S_ * np.cos(tw)[:, None] + N_ * np.sin(tw)[:, None]; V = np.stack([P - S_ * W[:, None], P + S_ * W[:, None]], 1).reshape(-1, 3); a = np.arange(n - 1) * 2; F = np.stack([a, a + 2, a + 3, a + 1], 1); l = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))] / .20 + g.random(); u0 = (k % 4) / 4; U_ = np.stack([np.stack([u0 + (.02 if s == 0 else .23) + 0 * a, l[a // 2 + d]], 1) for s, d in ((0, 0), (0, 1), (1, 1), (1, 0))], 1); C = np.tile(A([.3, 0, .05, .35 + .65 * g.random()], float), (len(V), 1)); both_sides(b, V, F, U_, C, WRACK)
def pebbles(b, g, n, a, c, seed, r=(.03, .10)):
    for i in range(n): q = g.uniform(0, 6.283); d = g.uniform(.95, 1.35); s = g.uniform(*r); core.blob(b, (a * d * math.cos(q), c * d * math.sin(q), s * .18), (s, s * g.uniform(.6, .95), s * g.uniform(.4, .65)), SHORE, key_seed(seed, i), 2, .12, 1.2, flat_bottom=-.65, wet=.7)
RV = dict(view=dict(az=-118, eye=1.35, fill=.68, ground_z=0.))
def rock_long(seed):
    b, g = PBuf(), np.random.default_rng(seed); weed_rock(b, (0, 0, 0), (1.35, .78, .62), seed, .62, 300); weed_rock(b, (1.45, .42, 0), (.52, .40, .30), seed + 1, .45, 70, 3); weed_rock(b, (-1.35, -.45, 0), (.44, .34, .22), seed + 2, .75, 60, 3); pebbles(b, g, 26, 1.75, 1.05, seed); return res(b, [disc_hull(.8, 0, .72, 10, (x, 0)) for x in (-.45, .45)], pivot="middle on the sand; sink it 5 to 15 cm on uneven ground", **RV, close=dict(at=(-.2, -.6, .45), dist=1.5, az=-112, pitch=16), notes="Boulder of 2.8 x 1.7 m under thick bladder weed with two small ones beside it. For the strip between high and low water (z -0.9 to -2.4 at the harbour datum).")
def rock_cluster(seed):
    b, g = PBuf(), np.random.default_rng(seed); Q = [(-.75, .15, .62, .50, .46, .70), (.10, -.30, .55, .44, .34, .55), (.72, .28, .70, .52, .55, .30), (.02, .72, .46, .38, .30, .75), (-1.5, -.35, .36, .30, .20, .8), (1.35, -.42, .40, .30, .24, .6)]
    for i, (x, y, a, c, h, cv) in enumerate(Q): weed_rock(b, (x, y, 0), (a, c, h), key_seed(seed, i), cv, int(150 * a), 3 if a < .5 else 4)
    pebbles(b, g, 34, 1.7, 1.05, seed); return res(b, [disc_hull(min(a, c) * .95, 0, h * 1.35, 8, (x, y)) for x, y, a, c, h, cv in Q], pivot="middle on the sand; sink it 5 to 15 cm on uneven ground", **RV, close=dict(at=(-.4, -.5, .32), dist=1.4, az=-112, pitch=18), notes="Six boulders close together, 3.7 x 2.1 m, more or less grown over with bladder weed; the tallest one stays half bare. For the strip between high and low water.")
def rock_ledge(seed):
    b, g = PBuf(), np.random.default_rng(seed)
    for i, (x, y, a, c, h, cv, n) in enumerate([(-.55, 0, 1.30, .95, .24, .80, 330), (1.05, -.25, .95, .70, .19, .70, 180), (.55, .75, .70, .50, .20, .55, 100), (-1.75, .55, .50, .42, .14, .9, 70)]): weed_rock(b, (x, y, 0), (a, c, h), key_seed(seed, i), cv, n, 4 if a > .6 else 3, .26)
    pebbles(b, g, 30, 2.2, 1.25, seed); return res(b, [disc_hull(.85, 0, .33, 12, (-.55, 0)), disc_hull(.62, 0, .27, 10, (1.05, -.25))], pivot="middle on the sand; sink it 5 to 10 cm on uneven ground", **RV, close=dict(at=(-.5, -.6, .22), dist=1.6, az=-112, pitch=22), notes="Flat ledge of rock, 4.6 x 2.5 m and 0.35 m high, almost hidden under bladder weed. For the strip between high and low water.")
# ------------------------------------------------------------------ sand
def sand_bank(seed):
    """Bank that comes up at low tide: low dome with ripples, two shallow pools and a wet rim that runs out under the water."""
    b, g = PBuf(), np.random.default_rng(seed); nx, ny = 150, 62; Lx, Ly = 17., 7.2; X, Y = np.meshgrid(np.linspace(-Lx / 2, Lx / 2, nx), np.linspace(-Ly / 2, Ly / 2, ny), indexing="ij")
    def zf(X, Y):
        X, Y = np.asarray(X, float), np.asarray(Y, float); cy = .55 * np.sin(X * .33 + .4); w = 2.35 + .55 * noise_(X, 0 * X, .28, 3) + .25 * np.sin(X * .9); e = np.hypot(X / 7.5, (Y - cy) / w); z = .30 * sstep(1.02, .30, e) - .36 * sstep(.80, 1.42, e) + .035 * noise_(X, Y, .5, 5); pool = np.exp(-(((X + 2.6) / 1.1) ** 2 + ((Y - .1) / .42) ** 2) ** 1.5) + .8 * np.exp(-(((X - 2.9) / .8) ** 2 + ((Y - .75) / .34) ** 2) ** 1.5); return z - .085 * pool
    rip = lambda X, Y: .0065 * np.sin(Y * 2 * np.pi / .155 + 2.2 * noise_(X, Y, .55, 7) + X * .5) * sstep(-.25, .25, noise_(X, Y, .4, 8)); Zz = zf(X, Y) + rip(X, Y); I = np.arange(nx * ny).reshape(nx, ny); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); V = np.stack([X, Y, Zz], -1).reshape(-1, 3); wet = np.clip(sstep(.16, .0, Zz) + .9 * sstep(.05, .13, zf(X, Y) * 0 + (.30 - Zz)) * .25, 0, 1).ravel(); b.add(V, F, (V[:, :2] / TILE_M[SAND])[F], np.stack([wet, 0 * wet, .2 + 0 * wet, .55 + .2 * noise_(X, Y, .3, 9).ravel()], 1), SAND)
    for i in range(60): x, y = g.uniform(-7, 7), g.uniform(-2.4, 2.8); z = float(zf(x, y)); r = g.uniform(.012, .045); (z > -.12) and core.blob(b, (x, y, z + r * .1), (r, r * g.uniform(.6, .95), r * .5), SHORE if i % 3 else RPEB, key_seed(seed, i), 1, .1, 1.2, wet=.6)
    for i in range(9):
        x, y = g.uniform(-6.5, 6.5), g.uniform(-2, 2.4); z = float(zf(x, y))
        if z < -.02: continue
        for k in range(int(g.integers(5, 12))): a = g.uniform(0, 6.283); l = g.uniform(.12, .30); t = np.linspace(0, 1, 7); q = np.stack([x + np.cos(a + .8 * t * g.normal(0, .6)) * l * t, y + np.sin(a + .8 * t * g.normal(0, .6)) * l * t, 0 * t], 1); q[:, 2] = zf(q[:, 0], q[:, 1]) + .010 + .012 * np.sin(t * 9 + k); frond_flat(b, q, A([-math.sin(a), math.cos(a), 0.]), g.uniform(.012, .022), key_seed(seed, "w", i, k), k)
    H = []; xs = np.linspace(-7, 7, 8)
    for x0, x1 in zip(xs, xs[1:]):
        P = []
        for x in (x0, x1): y = np.linspace(-3.0, 3.0, 25); z = zf(0 * y + x, y); m = z > -.10; ya, yb = y[m][0], y[m][-1]; P += [(x, yy, float(min(zf(x, yy), .30) - .02)) for yy in (ya, ya * .6 + yb * .4, ya * .4 + yb * .6, yb)] + [(x, ya, -.5), (x, yb, -.5)]
        H.append([tuple(map(float, p)) for p in P])
    return res(b, H, pivot="middle of the bank at the low-water line: put z = 0 at the water level (harbour datum -2.40, or a little above)", view=dict(az=-146, eye=2.4, fill=.62, ground=False, ground_z=0., refs=True), close=dict(at=(-1.5, -.6, .2), dist=3.4, az=-108, pitch=20), notes="Sand bank that falls dry at low tide, 17 x 7 m, top 0.30 m above the water: ripple marks, two shallow pools, washed-up weed. The rim runs 0.36 m down under the water. Gulls and waders like it (ORRA-0421).")
def noise_(x, y, f, sd): return SC.noise(np.asarray(x, float), np.asarray(y, float), f, sd)
# ------------------------------------------------------------------ headland and glasshouses
MEADOW = tint_instance(SC.RIDGE, "MeadowGreen", (1.12, 1.50, .95)); core.TILE_M.setdefault(MEADOW, TILE_M[SC.RIDGE])
TER = [(-22., 42., 6.3, 9.), (2., 46., 7.0, 9.), (34., 50., 6.0, 7.)]                      # x, y, level, half length of the flat places for glasshouses
def headland(seed):
    """Green point of land: rocky foot, open meadow with three level places, wood along the crest, low rocky tip on the right."""
    b, g = PBuf(), np.random.default_rng(seed); W, D = 200., 118.
    def hf(X, Y):
        X, Y = np.asarray(X, float), np.asarray(Y, float); xe = (X + 6) / (94 + 6 * np.sign(X)); y0 = 6 + 5 * noise_(X, 0 * X, .035, 201) + 34 * np.clip(xe, 0, 1) ** 3.2; u = Y - y0; e = sstep(1.02, .45, np.abs(xe)); m = u * (1 + .10 * noise_(X, 0 * Y, .03, 208))
        up = np.interp(m, [0, 3, 12, 26, 40, 52, 66, 78, 92, 104, 112], [.6, 1.2, 2.3, 4.1, 6.4, 9.8, 14.2, 15.6, 13.0, 6.0, .5]); z = up * (.34 + .66 * e) + (.8 + .06 * np.clip(u, 0, 40)) * noise_(X, Y, .045, 203) * sstep(0, 14, u) + 2.4 * noise_(X, 0 * Y, .02, 202) * sstep(40, 66, u); sh = sstep(-5, 1.5, u) * sstep(1.12, .98, np.abs(xe)) * sstep(D - 3., D - 12., Y); z = -4.2 + (z + 4.2) * sh
        for x, y, h, r in TER: k = sstep(1.9, 1.0, np.hypot((X - x) / (r + 1.5), (Y - y) / 5.5)); z = z * (1 - k) + h * k
        tip = sstep(.45, .95, xe) * sstep(-3, 2.5, z) * sstep(9, 4, z); return z + tip * (2.2 * np.abs(noise_(X, Y, .10, 204)) + 1.2 * noise_(X, Y, .22, 205))
    e = .8; h = lambda x, y: hf(np.asarray(x, float), np.asarray(y, float)); q = LB.crag_hill(b, g, W, D, hf, 150, 90, .72); b.mats[b.mats.index(SC.RIDGE)] = MEADOW; free = lambda x, y: np.min([np.hypot((x - a) / (r + 5.), (y - c) / 11.) for a, c, _, r in TER], 0) > 1
    ok = lambda x, y: (h(x, y) > 2.2) & free(x, y) & (np.hypot(h(x + e, y) - h(x - e, y), h(x, y + e) - h(x, y - e)) / (2 * e) < .9); crest = lambda x, y: ok(x, y) & (y > 63 + 7 * noise_(x, 0 * x, .05, 206)) & (y < 104); P = SC.scatter(g, crest, (-W / 2 + 6, W / 2 - 18, 40, 106), 4.4, 6.6); k, H = SC.pick(g, len(P), (("oak", .34, (7.5, 11.)), ("young", .22, (7., 10.5)), ("spread", .16, (6., 8.5)), ("rockpine", .16, (8., 12.5)), ("shrub", .12, (3., 4.5)))); SC.cards(b, np.c_[P, h(P[:, 0], P[:, 1]) - .3], k, H, g.uniform(0, 6.28, len(P)), .26 + .46 * g.random(len(P)))
    Q = SC.scatter(g, lambda x, y: ok(x, y) & (y < 68) & (noise_(x, y, .05, 207) > .24), (-W / 2 + 6, W / 2 - 10, 8, 68), 2.8, 6.0); SC.cards(b, np.c_[Q, h(Q[:, 0], Q[:, 1]) - .25], ["shrub" if g.random() < .86 else "spread" for _ in Q], g.uniform(1.3, 3.4, len(Q)), g.uniform(0, 6.28, len(Q)), .30 + .45 * g.random(len(Q)))
    R = np.c_[g.uniform(-W / 2 + 4, W / 2 - 2, 2600), g.uniform(-2, 66, 2600)]; z = h(R[:, 0], R[:, 1]); m = (z > -2.6) & (z < .7 + 4.2 * sstep(40, 80, R[:, 0])); R, z = R[m][:190], z[m][:190]; LB.outcrops(b, g, np.c_[R, z - .25], .7 + 2.3 * g.random(len(R)) ** 2.2, 1.); cl = A([[-52 + g.normal(0, 7), 56 + g.normal(0, 3)] for _ in range(16)]); LB.outcrops(b, g, np.c_[cl, h(cl[:, 0], cl[:, 1]) - .3], g.uniform(1.6, 4.4, len(cl)), 1.)
    return res(b, (), pivot="middle of the front shore at mean water level (z = 0; the foot goes down to -4.2 m); the land rises towards +Y", view=dict(az=-93, eye=9., fill=.98, refs=False), close=dict(at=(4, 40, 9), dist=48, az=-96, pitch=4), connections=[(f"glasshouse_{i + 1}", (x, y, lv), (0, -1, 0)) for i, (x, y, lv, r) in enumerate(TER)], notes=f"Headland across the water, 200 x 118 m, about 25 m high with the wood: low rocky shore, open meadow that rises gently with three level places for ORRA-1216_ShoreGlasshouse_14m (connection points glasshouse_1 to 3), {len(P)} trees and {len(Q)} bushes made of crossed cards, {len(R) + 16} rocks. {q * 100:.0f} % of the ground faces are rock. For 60 m and more.")
def bar6(b, p, q, w, h, mat, up, seed):
    """Plain square bar of six faces, for things that are only seen from far."""
    p, q = A(p, float), A(q, float); d = q - p; L = np.linalg.norm(d); d = d / L; u = A(up, float); u = nrm(u - d * (u @ d)); v = np.cross(u, d); T_ = TILE_M[mat]; a = float(np.random.default_rng(seed).random())
    for n, e, s0, s1 in ((u, v, h, w), (-u, -v, h, w), (v, -u, w, h), (-v, u, w, h)): C = [p + n * s0 / 2 - e * s1 / 2, q + n * s0 / 2 - e * s1 / 2, q + n * s0 / 2 + e * s1 / 2, p + n * s0 / 2 + e * s1 / 2]; b.add(A(C), [[0, 1, 2, 3]], A([[[0, 0], [L / T_, 0], [L / T_, s1 / T_], [0, s1 / T_]]]), np.tile(A([0, 0, .35, a]), (4, 1)), mat)
    for c, n in ((p, -d), (q, d)): C = [c + u * i * h / 2 + v * j * w / 2 for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; C = C if np.cross(C[1] - C[0], C[2] - C[0]) @ n > 0 else C[::-1]; b.add(A(C), [[0, 1, 2, 3]], A([[[0, 0], [h / T_, 0], [h / T_, w / T_], [0, w / T_]]]), np.tile(A([0, 0, .35, a]), (4, 1)), mat)
def glasshouse(seed):
    """Pitched glasshouse for the middle distance: stone foot, green bars, clear panes, raised vent along the ridge, plants inside."""
    b, g = PBuf(), np.random.default_rng(seed); s = lambda *k: key_seed(seed, *k); LX, WY, ZS, ZE, ZR = 14., 6.6, .55, 2.55, 4.75; x0, x1, y0, y1 = -LX / 2, LX / 2, -WY / 2, WY / 2; nb = 14; bar_ = lambda p, q, w, h_, m=FRAME, up=Z, k=0: bar6(b, p, q, w, h_, m, up, s("b", k, p, q))
    for e in (-1, 1): bar_((x0 - .10, e * (y1 - .02), ZS / 2 - .15), (x1 + .10, e * (y1 - .02), ZS / 2 - .15), .30, ZS + .30, LIME); bar_((e * (x1 - .02), y0 + .13, ZS / 2 - .15), (e * (x1 - .02), y1 - .13, ZS / 2 - .15), .30, ZS + .30, LIME)
    for i in range(nb + 1):
        x = x0 + LX * i / nb; big = i % 2 == 0; w = .15 if big else .075
        for e in (-1, 1): bar_((x, e * y1, ZS), (x, e * y1, ZE), w, w, up=X, k=i); bar_((x, e * y1, ZE), (x, e * .42, ZR - .22), w, w, up=X, k=i + 50)
        if big: bar_((x, y0, ZE), (x, y1, ZE), .035, .05, k=i + 90)
    for e in (-1, 1): [bar_((x0, e * yy, zz), (x1, e * yy, zz), w, w2, k=3) for yy, zz, w, w2 in ((y1, ZE, .12, .12), (y1, ZS + .05, .10, .08), ((y1 + .42) / 2, (ZE + ZR - .22) / 2, .05, .05), (.42, ZR - .22, .07, .07), (.42, ZR + .12, .06, .06))]
    bar_((x0 - .05, 0, ZR + .34), (x1 + .05, 0, ZR + .34), .10, .09); [bar_((x, e * .42, ZR - .22), (x, e * .42, ZR + .12), .045, .045, up=X, k=5) for x in np.linspace(x0, x1, 8) for e in (-1, 1)]
    for x in (x0, x1):
        for yy in (-2.2, -1.1, -.0, 1.1, 2.2): zt = ZE + (ZR + .30 - ZE) * (1 - abs(yy) / y1); bar_((x, yy, ZS), (x, yy, zt), .055, .055, up=X, k=7)
        bar_((x, y0, ZE), (x, y1, ZE), .08, .10, k=8)
    [lathe(b, [(0, 0), (.06, 0), (.045, .10), (.075, .20), (.030, .34), (.010, .62), (0, .63)], (x, 0, ZR + .37), Z, 10, GIRON, s("fn", x), closed=False) for x in (x0, x1)]
    def pane(P, up): P = A(P, float); q = PBuf(); F = [[0, 1, 2, 3]] if len(P) == 4 else [[0, 1, 2, -1]]; n = np.cross(P[1] - P[0], P[2] - P[0]); F = F if n @ A(up, float) > 0 else [f[::-1] if len(P) == 4 else [2, 1, 0, -1] for f in F]; UV = np.c_[P[:, 0] + P[:, 1] * (up[0] != 0), P[:, 2]] / 16.; b.add(P, F, UV[np.where(A(F) >= 0, F, 0)], np.tile(A([0, 0, .10, .9], float), (len(P), 1)), FPANE)
    for e in (-1, 1): pane([(x0, e * y1, ZS), (x1, e * y1, ZS), (x1, e * y1, ZE), (x0, e * y1, ZE)], (0, e, 0)); pane([(x0, e * y1, ZE), (x1, e * y1, ZE), (x1, e * .42, ZR - .22), (x0, e * .42, ZR - .22)], (0, e, 1)); pane([(x0, e * .42, ZR - .22), (x1, e * .42, ZR - .22), (x1, e * .42, ZR + .12), (x0, e * .42, ZR + .12)], (0, e, 0)); pane([(x0, e * .50, ZR + .10), (x1, e * .50, ZR + .10), (x1, 0, ZR + .34), (x0, 0, ZR + .34)], (0, e, 1))
    for x, e in ((x0, -1), (x1, 1)): pane([(x, y0, ZS), (x, y1, ZS), (x, y1, ZE), (x, y0, ZE)], (e, 0, 0)); pane([(x, y0, ZE), (x, y1, ZE), (x, 0, ZR + .30)], (e, 0, 0))
    bar_((x0 + .2, 0, -.05), (x1 - .2, 0, -.05), WY - .4, .14, LIME)
    return res(b, [box_hull(x0 - .1, x1 + .1, y0 - .1, y1 + .1, -.3, ZE)], pivot="middle of the floor at ground level", view=dict(az=-60, eye=3.2, fill=.95, ground_z=0.), close=dict(at=(4.5, y0, 2.3), dist=6., az=-64, pitch=8), notes="Glasshouse with a pitched roof and a raised vent along the ridge, 14 x 6.6 m, 5.7 m high, the plants inside are painted on the panes. For 50 m and more, cannot be entered; close up use the parts ORRA-1216_LongGlasshouse of Batch_084.")
def tex_far_panes(out, n=1024):
    """Panes of a glasshouse seen from far, 16 m wide and high: V 0 to 2.6 m leaves and pots behind the glass with a warm shine between them, above it pale reflected sky; every pane a little different."""
    v = (1 - (np.arange(n) + .5) / n)[:, None] * 16.; u = (np.arange(n) + .5)[None] / n * 16.; lo, mid, fine = fbm(n, 5, 5, 4, 8791), fbm(n, 24, 24, 4, 8792), fbm(n, 90, 90, 3, 8793); g = np.random.default_rng(8794); k = g.random((40, 40)); pane_ = k[(v / .82).astype(int) % 40, (u / 1.).astype(int) % 40]
    leaf = sstep(2.5, 1.5, v + 1.1 * mid + .5 * fine); low = mix(col(.86, .74, .50) * np.ones((n, n, 3), np.float32), ramp(np.clip(.5 + .5 * fine + .3 * mid, 0, 1), [(0, (.20, .27, .13)), (.6, (.37, .47, .22)), (1, (.55, .62, .33))]), leaf); sky = ramp(np.clip(.5 + .35 * lo + .55 * (pane_ - .5), 0, 1), [(0, (.52, .60, .56)), (.5, (.68, .74, .69)), (1, (.86, .86, .78))])
    rgb = mix(low, sky, np.clip(sstep(2.2, 3.1, v) * .92 + .16, 0, 1)); finish(out, "FarGlassPanes", 16., rgb * (1 + .10 * (pane_ - .5))[..., None], 1.5 * pane_, .16 + .10 * pane_, 0., ao_px=(4,))
FPANE = register_material("M_BM_FarGlassPanes", 16., tex_far_panes); FRAME = tint_instance(GIRON, "FarPale", (2.6, 2.3, 2.1)); core.TILE_M.setdefault(FRAME, TILE_M[GIRON])
ROWS = [(147, "WeedRocks_LongBoulder", rock_long), (147, "WeedRocks_Cluster", rock_cluster), (147, "WeedRocks_FlatLedge", rock_ledge), (149, "LowTideSandBank_17m", sand_bank), (1140, "NearHeadland_MeadowPoint200m", headland), (1216, "ShoreGlasshouse_14m", glasshouse)]
