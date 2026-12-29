"""Soft things of the kitchen: curtain in the wind, window seat with its striped mattress, two pillows that lean against the wall.

The curtain drape comes out of drapes.npz (kt_drape_sim.py)."""
import os
from np_base import *
import orra_core as core
import mp_cloth
from orra_core import tube, box_hull, fbm, sstep, ramp, mix, col, finish, warp, noise3
from orra_props import disc_hull, lathe
from orra_rooms import rnd, OILED
from orra_fittings import res, sheet
from orra_props import loop
from kt_room import DARKT, P_DOOR, J_, T_
from kt_table import D_, TWILL, fine_grid
CAT = "Homes, textiles and interiors"; A = np.array
def weave_(n, a, b, seed): y, x = np.mgrid[0:n, 0:n] / n; wx, wy = fbm(n, 5, 40, 3, seed) * .10, fbm(n, 40, 5, 3, seed + 1) * .10; tx, ty = x * a + wx, y * b + wy; ov = (np.floor(tx) + np.floor(ty)) % 2; px, py = np.sin(np.pi * (tx % 1)), np.sin(np.pi * (ty % 1)); return np.clip(np.where(ov > 0, px * (.55 + .45 * py), py * (.55 + .45 * px)), 0, 1), px, py, tx, ty
def slubs(n, k, seed): return sstep(.22, .55, fbm(n, k, 5, 3, seed)), sstep(.22, .55, fbm(n, 5, k, 3, seed + 1))
def tex_slub(out, n=2048):
    """Loosely woven unbleached linen, 0.5 m: single threads can be seen, thicker slubs along and across, soft creases."""
    lo, mid, fine = fbm(n, 4, 4, 5, 9301), fbm(n, 20, 20, 4, 9302), fbm(n, 260, 260, 2, 9303); w, px, py, tx, ty = weave_(n, 230, 230, 9304); s1, s2 = slubs(n, 115, 9306); cr = mp_cloth.creases(n, 9308); t = np.clip(.50 + .16 * lo + .10 * mid + .22 * (w - .5) + .22 * (s1 + s2) + .05 * fine, 0, 1)
    rgb = ramp(t, [(0, (.430, .365, .275)), (.4, (.660, .590, .480)), (.75, (.790, .730, .620)), (1, (.880, .835, .740))]); finish(out, "SlubLinen", .5, rgb, w * .28 + .35 * (s1 + s2) + .5 * mid + 1.2 * cr, .92 + .03 * fine, 0., ao_px=(2, 4))
def tex_ticking(out, n=2048):
    """Heavy mattress ticking, 0.64 m: oat linen with blue-grey stripes along V in groups of a broad and two thin ones, worn soft."""
    y, x = np.mgrid[0:n, 0:n] / n; lo, mid, fine = fbm(n, 4, 4, 5, 9321), fbm(n, 22, 22, 4, 9322), fbm(n, 240, 240, 2, 9323); w, px, py, tx, ty = weave_(n, 256, 256, 9324); s1, s2 = slubs(n, 120, 9326); u = (x * 8 + .010 * mid + .006 * lo) % 1; band = lambda c, h: sstep(h + .008, h - .008, np.abs(u - c)); st = np.clip(band(.50, .105) + .85 * band(.300, .020) + .85 * band(.700, .020) + .55 * band(.02, .010) + .55 * band(1.02, .010), 0, 1); wear = np.clip(.80 + .22 * mid - .35 * sstep(.1, .5, fbm(n, 6, 6, 5, 9328)) + .25 * (w - .5), .25, 1)
    t = np.clip(.52 + .20 * lo + .12 * mid + .20 * (w - .5) + .14 * (s1 + s2) + .04 * fine, 0, 1); base = ramp(t, [(0, (.470, .400, .305)), (.45, (.680, .610, .495)), (1, (.850, .795, .690))]); bl = ramp(t, [(0, (.150, .175, .195)), (.5, (.250, .285, .310)), (1, (.390, .420, .435))]); finish(out, "TickingGrey", .64, mix(base, bl, (st * wear).astype(np.float32)), w * .30 + .30 * (s1 + s2) + .6 * mid, .92 + .03 * fine, 0., ao_px=(2, 4))
SLUB = register_material("M_BM_SlubLinen", .5, tex_slub); TICK = register_material("M_BM_TickingGrey", .64, tex_ticking); mp_cloth.THIN[SLUB] = .52
REDW = tint_instance(TWILL, "DeepRed", (.430, .095, .070), False); core.TILE_M.setdefault(REDW, TILE_M[TWILL]); CORDC = "M_BM_MarketCanvas"; BLK = STOVE
# ------------------------------------------------------------------ curtain
RD = .260                                                                 # distance of the rail from the wall: the folded leaves of the glazed door pass behind the cloth
def curtain(seed):
    b = PBuf(); G = A(D_["curtain"], float); W, zr = G[-1, 0, 0] - G[0, 0, 0], .052; G = fine_grid(G)[:, ::2]; n, m = G.shape[:2]; sheet(b, G[:, ::-1], SLUB, seed, .0016, grime=.15); core.tube(b, G[1:-1, -1], .0032, SLUB, 5, seed + 1, grime=.3); [tube(b, G[i, 1:-1], .0024, SLUB, 5, seed + 2 + i, grime=.3) for i in (0, n - 1)]
    tube(b, [(-W / 2 - .11, 0, zr), (W / 2 + .11, 0, zr)], .0085, BLK, 14, seed + 9); f = 9
    for e in (-1, 1): lathe(b, [(0, -.004), (.013, 0), (.0165, .010), (.013, .021), (0, .026)], (e * (W / 2 + .11), 0, zr), X * e, 16, BLK, seed + 10 + e, closed=False); x = e * (W / 2 + .075); tube(b, path(0, [(x, RD - .004, zr), (x, .040, zr), (x, .004, zr - .012), (x, -.012, zr - .006), (x, -.013, zr + .006)], 0, 14), .0065, BLK, 10, seed + 12 + e); tube(b, path(0, [(x, RD - .004, zr - .125), (x, RD - .060, zr - .100), (x, .100, zr - .010), (x, .070, zr - .001)], 0, 12), .0050, BLK, 8, seed + 16 + e); beam(b, (x, RD - .003, zr - .150), (x, RD - .003, zr + .022), .026, .006, BLK, seed + 14 + e, up=Y, **T_); [rnd(b, [(0, 0), (.0065, 0), (.0065, .002), (.003, .0042), (0, .0042)], (x, RD - .0058, zr + q), BLK, seed + 18 + e, 12, axis=-Y) for q in (-.060, .012)]
    for k in range(f + 1): p = G[int(round(k / f * (n - 1))), 0]; r = (zr + .0085 - p[2]) / 2 + .004; loop(b, (p[0], p[1] * .5, p[2] + r - .003), r, .0017, X, BLK, key_seed(seed, "r", k), 22, 6)
    V = G.reshape(-1, 3); lo, hi = V.min(0), V.max(0); return res(b, (), pivot="under the rail in the middle, at the upper edge of the cloth; the wall lies 260 mm behind it at +Y (Unreal: -Y)", view=dict(az=-64, eye=-.6, fill=.84, ground=False, refs=False), close=dict(at=(0, -.05, -.25), dist=1.0, az=-68, pitch=4), notes="Curtain of loosely woven linen on an iron rail with ten rings and two braced brackets, which hold it 260 mm off the wall so that the folded leaves of a door find room behind it; it is lifted by the wind into the room (towards -Y). The rail is %.2f m long, the cloth hangs %.2f m down and comes %.2f m out from the wall. Computed drape, still mesh; shading model Two Sided Foliage so that light comes through. No collision." % (W + .22, -lo[2], -lo[1]))
# ------------------------------------------------------------------ window seat
SL, SD, SH = 2.40, .66, .415
def seat(seed):
    b = PBuf(); K = lambda *k: key_seed(seed, *k); Q = dict(J_, r=.0035); f = -SD + .030; H = SH - .036; n = 17; w = (SL - .010) / n
    [beam(b, (-SL / 2 + .005 + w * (i + .5), f + .009, .004), (-SL / 2 + .005 + w * (i + .5), f + .009, H), .018, w - .0024, P_DOOR, K("f", i), up=X, **Q) for i in range(n)]; beam(b, (-SL / 2 + .004, f + .020, H / 2), (SL / 2 - .004, f + .020, H / 2), .006, H - .020, DARKT, K("bk"), up=Z, **dict(Q, step=(.6, .2, .2)))
    beam(b, (-SL / 2, f - .008, .046), (SL / 2, f - .008, .046), .018, .092, P_DOOR, K("sk"), up=Z, **J_); beam(b, (-SL / 2, f - .006, H - .026), (SL / 2, f - .006, H - .026), .014, .050, P_DOOR, K("fr"), up=Z, **J_)
    for e in (-1, 1): m = 5; ys = np.linspace(f + .019, -.004, m + 1); [beam(b, (e * (SL / 2 - .010), (p + q) / 2, .004), (e * (SL / 2 - .010), (p + q) / 2, H), .018, q - p - .0024, P_DOOR, K("e", e, i), up=Y, **Q) for i, (p, q) in enumerate(zip(ys[:-1], ys[1:]))]
    [beam(b, (-SL / 2 + .02, y, H - .035), (SL / 2 - .02, y, H - .035), .045, .068, DARKT, K("bt", y), up=Z, **T_) for y in (-.05, -.33, f + .050)]
    y = -SD - .008; ws = (.235, .220, .211)
    for i, v in enumerate(ws): beam(b, (-SL / 2 - .012, y + v / 2, SH - .018), (SL / 2 + .012, y + v / 2, SH - .018), v - .0025, .036, DARKT, K("t", i), up=Z, **dict(T_, r=.009 if i == 0 else .004)); y += v
    return res(b, [box_hull(-SL / 2 - .012, SL / 2 + .012, -SD - .01, 0, 0, SH)], pivot="on the floor at the wall, middle of the long side; the room lies at -Y (Unreal: +Y)", view=dict(az=-120, eye=1.3, fill=.84), close=dict(at=(-.6, -SD, .36), dist=.95, az=-120, pitch=18), notes="Window seat of upright boards in worn sea-green paint with a dark plank top, 2.42 x 0.67 m, 0.415 m high. ORRA-0301_SeatMattress_Ticking lies on it at the same place.")
def mattress(seed, L=2.34, D=.62, H=.125):
    """Stuffed mattress: rounded box, flat below, sunk where people sit, stitched dents, piping along the edges."""
    b = PBuf(); g = np.random.default_rng(seed); r, yc, z0 = .040, -.022 - D / 2, SH; al = np.linspace(0, np.pi / 2, 7)
    xs = np.r_[-L / 2 + r * (1 - np.cos(al)), np.linspace(-L / 2 + r, L / 2 - r, 108)[1:-1], L / 2 - r * (1 - np.cos(al[::-1]))]; ins = np.r_[r * (1 - np.sin(al)), np.zeros(106), r * (1 - np.sin(al[::-1]))]
    def section(i):
        hy, hz, q = D / 2 - i, H / 2 - i, max(r - i, .0005); P = []
        for cy, cz, a0 in ((hy - q, -hz + q, -np.pi / 2), (hy - q, hz - q, 0), (-hy + q, hz - q, np.pi / 2), (-hy + q, -hz + q, np.pi)): P += [(cy + q * math.cos(a), cz + q * math.sin(a)) for a in np.linspace(a0, a0 + np.pi / 2, 7)] + ([] if cz < 0 and cy < 0 else [])
        P = A(P); out = []
        for k in range(4): out += list(P[7 * k:7 * k + 7]); a, c = P[7 * k + 6], P[(7 * k + 7) % 28]; m = (4, 24, 4, 14)[k]; out += [a + (c - a) * t for t in np.linspace(0, 1, m + 2)[1:-1]]
        return A(out)
    S_ = np.stack([section(i) for i in ins]); m = S_.shape[1]; G = np.concatenate([np.repeat(xs[:, None, None], m, 1), S_], -1); N = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); up = np.clip(G[..., 2] / (H / 2), -1, 1); T = [(x, y) for x in np.linspace(-L / 2 + .20, L / 2 - .20, 7) for y in (-.14, .14)]; e = np.clip(1 - np.maximum(np.abs(G[..., 0]) / (L / 2), np.abs(G[..., 1]) / (D / 2)) ** 6, 0, 1); dz = .020 * e ** .7 + .0045 * noise3(np.stack([G[..., 0] * 6, G[..., 1] * 6, 0 * G[..., 0]], -1).reshape(-1, 3), 5).reshape(up.shape) * e
    for x, y, s_, d in ((-.55, -.05, .30, .016), (.62, -.02, .26, .013)): dz = dz - d * np.exp(-((G[..., 0] - x) ** 2 + (G[..., 1] - y) ** 2) / s_ ** 2)
    for x, y in T: d = np.hypot(G[..., 0] - x, G[..., 1] - y); dz = dz - .013 * np.exp(-(d / .020) ** 2) - .008 * np.exp(-(d / .065) ** 2)
    side = np.clip(1 - np.abs(up) * 1.05, 0, 1) ** .6; bulge = .010 * side * (1 + .5 * noise3(np.stack([G[..., 0] * 9, 0 * G[..., 0], 0 * G[..., 0] + 4], -1).reshape(-1, 3), 9).reshape(up.shape)); G[..., 2] += dz * np.clip(up * 1.6, 0, 1) + H / 2 + z0; G[..., 1] += np.sign(G[..., 1]) * bulge * (np.abs(G[..., 1]) > D / 2 - .01); G[..., 0] += np.sign(G[..., 0]) * bulge * (np.abs(G[..., 0]) > L / 2 - .01); G[..., 1] += yc
    n = len(xs); I = np.arange(n * m).reshape(n, m); j = np.roll(I, -1, 1); F = np.stack([I[:-1], I[1:], j[1:], j[:-1]], -1).reshape(-1, 4); V = G.reshape(-1, 3); w = np.r_[0, np.cumsum(np.linalg.norm(np.diff(S_[60], axis=0), axis=1))]; per = w[-1] + np.linalg.norm(S_[60][0] - S_[60][-1]); U = np.stack([np.stack([V[F[:, c], 0], w[F[:, c] % m] + per * ((F[:, c] % m == 0) & (F % m == m - 1).any(1))], -1) for c in range(4)], 1) / .64; d = V[F]; nn = np.cross(d[:, 1] - d[:, 0], d[:, 2] - d[:, 0]); cc = A([0, yc, z0 + H / 2])
    if (nn * (d.mean(1) - cc) * A([0, 1, 1])).sum() < 0: F, U = F[:, ::-1], U[:, ::-1]
    C = np.stack([0 * V[:, 0], 0 * V[:, 0], np.clip(.12 + .5 * (V[:, 2] < z0 + .02), 0, 1), 0 * V[:, 0] + .5], 1); b.add(V, F, U, C, TICK)
    for e_, i in ((-1, 0), (1, n - 1)):                                                        # end faces: rings to the middle
        R = G[i]; c = R.mean(0); rr = [1., .75, .45, .15]; W = np.concatenate([c + (R - c) * q + A([e_ * .010 * (1 - q ** 2), 0, 0]) for q in rr]); W = np.vstack([W, c + A([e_ * .010, 0, 0])]); I2 = np.arange(len(rr) * m).reshape(-1, m); j2 = np.roll(I2, -1, 1); f = np.vstack([np.stack([I2[:-1], I2[1:], j2[1:], j2[:-1]], -1).reshape(-1, 4), np.stack([I2[-1], 0 * I2[-1] + len(W) - 1, j2[-1], 0 * j2[-1] - 1], 1)]); dd = W[np.where(f >= 0, f, f[:, :1])]
        if np.cross(dd[:, 1] - dd[:, 0], dd[:, 2] - dd[:, 0])[:, 0].sum() * e_ < 0: f = np.vstack([f[:-m, ::-1], f[-m:][:, [2, 1, 0, 3]]])
        b.add(W, f, W[np.where(f >= 0, f, f[:, :1])][..., 1:] / .64, np.tile([0, 0, .2, .5], (len(W), 1)), TICK)
    ring = lambda a: np.concatenate([G[6:n - 6, a[0]], G[n - 4:n - 3, a[0]], G[n - 1, a[0]:a[1]][2:-2:5], G[n - 4:n - 3, a[1] - 1], G[6:n - 6, a[1] - 1][::-1], G[3:4, a[1] - 1], G[0, a[0]:a[1]][::-1][2:-2:5], G[3:4, a[0]]])
    k0 = 7 + 4 + 3; k1 = k0 + 7 + 24; O = ring((k0, k1 + 1)); O = O + nrm(O - A([0, yc, z0 + H * .3]) - A([1, 0, 0]) * (O[:, :1] * .985)) * .0012; tube(b, O, .0052, TICK, 7, seed + 3, closed=True, grime=.35)
    for x, y in T: i = int(np.argmin(np.abs(xs - x))); a = int(np.argmin(np.abs(G[i, :, 1] - yc - y) + 9 * (G[i, :, 2] < z0 + H * .6))); rnd(b, [(0, -.001), (.0095, -.001), (.0100, .002), (.0060, .0045), (0, .005)], G[i, a] - Z * .0005, CORDC, key_seed(seed, x, y), 12, grime=.4)
    return res(b, [box_hull(-L / 2, L / 2, -.022 - D, -.022, z0, z0 + H + .005)], pivot="same as ORRA-0311_WindowSeat_GreenBoards: on the floor at the wall; the mattress lies 0.415 m above it", view=dict(az=-120, eye=1.35, fill=.86, ground=False, refs=False), close=dict(at=(-.75, -.55, z0 + .09), dist=.80, az=-122, pitch=22), notes="Mattress in grey-striped ticking for the window seat, 2.34 x 0.62 x 0.13 m, sunk in at two places, tufted. Its top lies at 0.55 m; the sleeping cat ORRA-0311_Cat_AsleepCurled goes on it.")
# ------------------------------------------------------------------ pillows
def pillow(seed, W, H, T, mat, lean, uvrot=False):
    """Plump pillow standing on its long edge: the lower part is squashed on the seat, the upper corners droop, it leans back by the given angle."""
    n = 45; g = np.random.default_rng(seed); t = np.sin(np.linspace(-1, 1, n) * np.pi / 2); U_, V_ = np.meshgrid(t, t, indexing="ij"); px = W / 2 * U_ * (1 - .070 * (1 - V_ ** 2)); py = H / 2 * V_ * (1 - .060 * (1 - U_ ** 2)); f = ((1 - U_ ** 2) * (1 - V_ ** 2)) ** .44; fat = 1 + .28 * np.clip(-V_, 0, 1) - .22 * np.clip(V_, 0, 1); py = py - .020 * np.abs(U_) ** 2 * np.clip(V_, 0, 1); q = PBuf()
    for sg in (1, -1):
        nz = noise3(np.stack([U_ * 2.0, V_ * 2.0, 0 * U_ + sg * 3 + seed % 71], -1).reshape(-1, 3), 5).reshape(U_.shape); an = np.arctan2(V_, U_); cr = np.abs(U_ * V_); fold = np.exp(-((V_ - .30 - .25 * U_ + .1 * nz) / .10) ** 2) * (1 - U_ ** 2); h = T / 2 * f * fat * (1 + .12 * nz) + .0065 * np.sin(an * 19 + 5 * nz) * f ** .5 * np.clip(cr * 2.2 - .30, 0, 1) - .010 * fold * (sg > 0); G = np.stack([px, py, sg * h], -1); I = np.arange(n * n).reshape(n, n); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); F = F if sg > 0 else F[:, ::-1]; P = G.reshape(-1, 3); uv = P[:, :2] / TILE_M[mat] + g.random(2); q.add(P, F, uv[F], np.stack([0 * P[:, 0], 0 * P[:, 0], .12 + .45 * (1 - f.reshape(-1)) ** 3, 0 * P[:, 0] + g.random()], 1), mat)
    rim = np.r_[[(i, 0) for i in range(n - 1)], [(n - 1, i) for i in range(n - 1)], [(i, n - 1) for i in range(n - 1, 0, -1)], [(0, i) for i in range(n - 1, 0, -1)]]; tube(q, np.stack([px[rim[:, 0], rim[:, 1]], py[rim[:, 0], rim[:, 1]], 0. * rim[:, 0]], 1), .0040, mat, 6, seed + 1, closed=True, grime=.35)
    a = math.radians(lean); up, fr = A([0, math.sin(a), math.cos(a)]), A([0, -math.cos(a), math.sin(a)]); b = PBuf(); b.merge(q.xform(np.stack([X, up, fr], 1))); lo = min(float(v[:, 2].min()) for v in b.V); b = PBuf().merge(b.xform(t=(0, 0, -lo - .012))); b.V = [np.c_[v[:, 0], v[:, 1], np.where(v[:, 2] < .010, .010 - (.010 - v[:, 2]) * .30, v[:, 2])] for v in b.V]; lo = min(float(v[:, 2].min()) for v in b.V); hi = max(float(v[:, 1].max()) for v in b.V); return PBuf().merge(b.xform(t=(0, -hi, -lo)))
def tick_pillow(seed): b = pillow(seed, .50, .44, .17, TICK, 17); return res(b, [box_hull(-.22, .22, -.20, -.02, 0, .40)], pivot=PP, view=dict(az=-125, eye=.6, fill=.74, lens=60), close=dict(at=(0, -.12, .24), dist=.75, az=-118, pitch=14), notes="Pillow in grey-striped ticking, 0.50 x 0.44 m, standing on its edge and leaning back.")
def red_pillow(seed): b = pillow(seed, .60, .52, .19, REDW, 13); return res(b, [box_hull(-.27, .27, -.21, -.02, 0, .48)], pivot=PP, view=dict(az=-125, eye=.6, fill=.74, lens=60), close=dict(at=(0, -.12, .28), dist=.80, az=-118, pitch=14), notes="Large pillow of deep red wool, 0.60 x 0.52 m, standing on its edge and leaning back.")
PP = "on the seat at the wall, middle of the pillow; the wall is the plane y = 0, the room lies at -Y (Unreal: +Y)"
ROWS = [(314, "BlownCurtain_LooseLinen", curtain), (311, "WindowSeat_GreenBoards", seat), (301, "SeatMattress_Ticking", mattress), (305, "Pillow_TickingLeaning", tick_pillow), (305, "Pillow_DeepRedWool", red_pillow)]
