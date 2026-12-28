"""White water of the gorge: two sections of the 10 m river family that fall while they run. Ends are the family section, so they join ORRA-1141 to 1160 of Batch_033."""
from go_base import *
ST = (LIME, LIME, RSTONE, LIME)
def dstep(x, y, steps, seed, L=8.):
    """Share of the drop that lies behind (x, y): steps = [(x0, x1, share)], their line across the river is uneven."""
    x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); w = ss(0, 1.1, x) * ss(L, L - 1.1, x); q = x + w * (.75 * n2(0 * x, y, .45, seed, 2) + .30 * n2(x, y, 1.1, seed + 1, 2)); return np.clip(sum(k * ss(a, c, q) for a, c, k in steps), 0, 1)
def kitbed(D, steps, seed, holes=.22):
    def z(X, Y):
        X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); a = np.abs(Y); s = dstep(X, Y, steps, seed); s0 = ss(0, 1., X / 8.); k = ss(4.0, 4.5, a); w = wi(X, 8., .9); d = -D * (s * (1 - k) + s0 * k)
        pool = sum(np.exp(-((X - c - .55) / .55) ** 2) for _, c, _ in steps); return river_end(Y) + d + w * (1 - ss(3.4, 4.4, a)) * (.10 * n2(X, Y, .8, seed + 2, 2) + .16 - holes * pool) + w * .03 * n2(X, Y, 1.4, seed + 3, 2) * k
    return z
def run_hull(D, steps, n=6):
    """RIVER_PROF swept along the falling bed."""
    xs = np.linspace(0, 8, n + 1); out = []; f = lambda x: -D * float(sum(k * ss(a, c, x) for a, c, k in steps)); g = lambda x: -D * float(ss(0, 1, x / 8.))
    for x0, x1 in zip(xs[:-1], xs[1:]):
        for ya, za, yc, zc in RIVER_PROF: e = g if max(abs(ya), abs(yc)) > 4.55 else f; out.append([(x, y, z + e(x)) for x in (x0, x1) for y, z in ((ya, za), (yc, zc), (ya, -1.2), (yc, -1.2))])
    return out
def blocks_in(b, spec, zf, seed, ob, wl):
    """Broken limestone in the bed; (x, y, size): remembers top and radius for the foam."""
    H = []
    for i, (x, y, s) in enumerate(spec): g = np.random.default_rng(key_seed(seed, i)); d = A([s, s * g.uniform(.62, .95), s * g.uniform(.62, .9)]); n = len(b.V); z = z_at(zf, x, y); G.rock(b, (x, y, z), tuple(d), key_seed(seed, "b", i), ST[i % 4], planes=10, tilt=.35, moss=.25, wet=.45, bevel=.05, edge=.14, sink=.24); V = np.concatenate(b.V[n:]); ob.append((x, y, float(V[:, 2].max()), .42 * s)); s > .6 and H.append(G.support(V) if hasattr(G, "support") else V[::7].tolist())
    return H
def rapid(seed, v, D, steps, spec, note):
    b = PBuf(); ob = []; zf = kitbed(D, steps, v); dz = lambda V: -D * (dstep(V[:, 0], V[:, 1], steps, v) * (1 - ss(4.0, 4.5, np.abs(V[:, 1]))) + ss(0, 1., V[:, 0] / 8.) * ss(4.0, 4.5, np.abs(V[:, 1]))); base = bank_mats(RV_WL, .06, 111, 1.4)
    def mf(c, n): m = base(np.c_[c[:, :2], c[:, 2] - dz(c)], n); return np.where((m != 2) & (n[:, 2] < .80) & (np.abs(c[:, 1]) < 4.3), 3, m)
    ground(b, 0, 8, -5, 5, .125, zf, (RPEB, EARTH, GRASS, LIME), mf, bank_colour(RV_WL, 112, dz)); fam_seam(b, RIVER_SEAM, river_end, (0., 8.), dz=(0., -D)); H = blocks_in(b, spec, zf, v + 20, ob, RV_WL); a = (.45, 7.55, -4.25, 4.25)
    ob += [q[:4] for q in scatter(b, 60, v + 30, a, zf, .12, .30, sink=.3, moss=.3, facet=.16)]; scatter(b, 150, v + 31, a, zf, .035, .09, sub=2)
    grass_line(b, v + 32, 54, grass_rng(.25, 7.75, 4.55, 4.93), zf, H=(.12, .34)); [fern(b, (x, y, z_at(zf, x, y)), v + 33 + i, 9, .38) for i, (x, y) in enumerate(((1.9, 4.72), (5.7, -4.72), (6.6, 4.75), (3.2, -4.75)))]
    b.paint(lambda V, C: np.c_[np.maximum(C[:, 0], .62 * (np.abs(V[:, 1]) < 4.35) * ss(.30, .02, V[:, 2] - RV_WL - dz(V))), C[:, 1:]]); return b, ob, H, dict(clips=tile_clips(0, 8), hulls=run_hull(D, steps) + H, module=(8, 0, -D), pivot="upstream end on the channel centre line, z = 0 at bank grade; flow is +X", connections=river_cons((8., 0., -D)), water_level=RV_WL, view=dict(az=-24, eye=2.3, outline=RV_OL, ring_z=lambda x, y: -D * ss(0, 1., np.asarray(x, float) / 8.) - .02, ground_z=-D), close=dict(at=(4.2, 0, -.4), dist=5.2, pitch=20, az=-20), notes=note)
def rapid_water(fn, v, D, steps, title, note):
    b = Buf(); X, Y = np.meshgrid(np.linspace(0, 8, 129), np.linspace(-5, 5, 161), indexing="ij"); w = ss(0, .9, X) * ss(8., 7.1, X); s = dstep(X, Y, steps, v); zf = kitbed(D, steps, v); bed = zf(X, Y); ob = obs(fn); nz = n2(X * .8, Y * 1.6, 2.2, v + 41, 3)
    slope = sum(k * np.exp(-((X - (a + c) / 2) / (.62 * (c - a) + .12)) ** 2) for a, c, k in steps) / max(k for *_, k in steps); boil = sum((k ** .5) * np.exp(-((X - c - .50 - .25 * n2(0 * Y, Y, .7, v + 42, 1)) / .55) ** 2) for a, c, k in steps); tail = sum(np.exp(-np.clip(X - c - .4, 0, 9) / 1.5) * (X > a) for a, c, k in steps); mid = ss(4.6, 3.6, np.abs(Y))
    for x, y, tp, r in ob:                                  # the river piles up in front of a block and leaves a hollow behind it
        if r > .22: q = np.hypot((X - x) / 1.0, Y - y) / r; s = s + w * np.where(X < x, -.10, .16) / D * r * np.exp(-((q - 1.2) / .55) ** 2)
    wav = .055 * boil * np.sin((X + .3 * n2(X, Y, .8, v + 43, 1)) * 7.5) + .05 * boil * n2(X, Y, 2.6, v + 44, 2) + .012 * n2(X, Y, 1.5, v + 45, 2) + .020 * mid * n2(X, Y, 4.5, v + 46, 2) * np.clip(tail, 0, 1); streak = ss(.02, .34, n2(X * .45, Y * 2.6, 1.6, v + 47, 3)); lev = RV_WL - D * s + w * wav * mid
    f = np.clip(.80 * np.clip(.95 * boil * (.55 + .9 * nz) + .80 * slope * (.25 + 1.1 * streak) + .55 * np.clip(tail, 0, 1.2) * streak, 0, 1.1) ** 1.5 * mid + .72 * rings(X, Y, [(x, y, tp + D * float(dstep(x, y, steps, v)), r) for x, y, tp, r in ob], RV_WL), 0, 1) * w
    water(b, X, Y, lev, bed, np.stack([X, Y], -1), np.clip(.35 + .5 * slope + .3 * boil, 0, 1) * w + .25 * (1 - w), f, full=.8); return wres(b, "same origin as " + title, RV_WL, river_cons((8., 0., -D)), note, module=(8, 0, -D), view=dict(az=-24, eye=2.3, outline=RV_OL, ring_z=lambda x, y: -D * ss(0, 1., np.asarray(x, float) / 8.) - .02, ground_z=-D), close=dict(at=(4.4, 0, -.5), dist=5.4, pitch=20, az=-20))
RV_OL = rect_outline(0, 8, -5, 5)
DA, SA = .45, [(1.3, 2.2, .34), (3.6, 4.5, .36), (5.8, 6.6, .30)]
DB, SB = .75, [(2.7, 3.25, .62), (4.9, 5.7, .38)]
BA = ((1.5, -1.9, 1.15), (2.1, 1.3, .9), (1.2, 3.2, .8), (3.3, -.4, 1.35), (3.9, 2.6, 1.05), (3.6, -3.3, 1.2), (5.2, .9, .85), (5.7, -1.7, 1.25), (6.2, 3.0, .95), (6.9, .2, .75), (6.8, -3.4, .7), (4.6, -2.3, .6), (2.7, -3.9, .75), (5.0, 3.9, .7), (1.0, .2, .6))
BB = ((2.6, -2.9, 1.5), (2.9, -1.2, .95), (2.7, .7, 1.1), (3.0, 2.2, .85), (2.6, 3.6, 1.35), (4.2, -.2, .7), (4.9, -2.2, 1.0), (5.2, 1.5, 1.2), (4.8, 3.3, .8), (6.3, -.8, .9), (6.7, 2.6, .75), (6.6, -3.2, .85), (1.3, -1.5, .7), (1.5, 2.0, .6), (5.6, -3.9, .6))
def rapid_a(seed):
    b, ob, H, d = rapid(seed, 78800, DA, SA, BA, "White-water section of the 10 m river family, 8 m long: the river falls 0.45 m in three short steps between broken limestone blocks. Ends are the family section; the next piece stands at (8, 0, -0.45)."); rapid_a.obs = ob; return dict(buf=b, **d)
def rapid_b(seed):
    b, ob, H, d = rapid(seed, 78900, DB, SB, BB, "White-water section of the 10 m river family, 8 m long: a bar of jammed blocks across the river, below it a pool; the river falls 0.75 m. The next piece stands at (8, 0, -0.75). Blocks stand 0.3 to 0.8 m out of the water; not a planned crossing."); rapid_b.obs = ob; return dict(buf=b, **d)
def water_a(seed): return rapid_water(rapid_a, 78800, DA, SA, "ORRA-1141_Gorge_Rapids8m_Run", "Falling water sheet with foam in the vertex colour (G) at the steps and round the blocks. Meets the river family at z = -0.30 and z = -0.75.")
def water_b(seed): return rapid_water(rapid_b, 78900, DB, SB, "ORRA-1141_Gorge_Rapids8m_BlockBar", "Water over the bar of blocks and the pool below it. Meets the river family at z = -0.30 and z = -1.05. Spray belongs into Niagara at x = 3.5.")
