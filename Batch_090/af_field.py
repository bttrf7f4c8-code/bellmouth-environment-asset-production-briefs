"""Runway of worn concrete with painted edge lines, its two ends, the gravel yard before the hangar and the windsock on a timber pole."""
from af_base import *
from af_grass import tufts, FGRASS
CAT = "Vehicles and travel"; ROADS = "Roads, pathways and circulation"; WR, SL = 7.5, 5.0                    # half width of the runway, side of a slab
def tex_paint(out, n=1024):
    """White runway paint, 2 m, with coverage in the alpha: worn through in patches and along fine cracks."""
    lo, mid, fine = fbm(n, 3, 3, 5, 9021), fbm(n, 16, 16, 5, 9022), fbm(n, 130, 130, 3, 9023); d1, d2 = worley(n, 9, 9024)[:2]; w = np.abs(d2 - d1) + .05 * mid; crack = sstep(.022, .004, w) * sstep(.05, .35, fbm(n, 4, 4, 4, 9025)); wear = sstep(.04, .34, .55 * mid + .30 * fine + .55 * lo - .03); rgb = ramp(np.clip(.6 + .25 * lo + .20 * mid + .1 * fine, 0, 1), [(0, (.50, .48, .43)), (.6, (.70, .68, .62)), (1, (.80, .78, .72))])
    finish(out, "OldRunwayPaint", 2., rgb, .2 * mid + .2 * fine, .74 + .06 * mid, 0., ao_px=(2, 8)); al = np.clip(1.08 - wear - .9 * crack, 0, 1); q = lambda v: (np.clip(v, 0, 1) * 255 + .5).astype(np.uint8); core.write_png(f"{out}/T_BM_OldRunwayPaint_BC.png", np.dstack([q(rgb), q(al)]))
RPAINT = register_material("M_BM_OldRunwayPaint", 2., tex_paint, kind="masked")
TAR = tint_instance(RUNW, "TarJoint", (.26, .25, .25), False)
def cut(p, n, d):
    """Part of a convex outline with n . x <= d; an empty list where nothing is left."""
    q = clip_poly(p, n, d) if len(p) > 2 else None; return [] if q is None else q
def shade(P, seed):
    """Vertex colour of the runway: dirt in the wheel tracks and at the joints, moss along the rims."""
    x, y = P[:, 0], P[:, 1]; n = noise3(np.c_[x * .35, y * .35, 0 * x], seed % 89) * .5; tr = np.exp(-((np.abs(y) - 2.1) / 1.5) ** 2); m = sstep(WR - 1.5, WR + .1, np.abs(y) + .8 * n); return np.c_[.04 + 0 * x, np.clip(.62 * m, 0, .75), np.clip(.20 + .72 * tr + .30 * n, 0, 1), np.full(len(P), .42 + .16 * (seed % 97) / 97)]
def plate(b, poly, seed, z=0., t=.18, r=.016, sheet=.9, mat=None):
    """Concrete plate with worn rims from a convex outline; the top is divided finely enough for the dirt in the vertex colours."""
    mat = mat or RUNW; p = A(poly, float); p = p if poly_area(p) > 0 else p[::-1]; c = p.mean(0); q = inset_poly(p, r); n = len(p); rg = np.random.default_rng(seed); o = rg.random(2); T = TILE_M[mat]; x0, y0 = q.min(0); x1, y1 = q.max(0); nx, ny = max(1, round((x1 - x0) / sheet)), max(1, round((y1 - y0) / sheet)); X_, Y_ = np.linspace(x0, x1, nx + 1), np.linspace(y0, y1, ny + 1)
    for i in range(nx):
        for j in range(ny):
            c_ = q
            for nn, d in (((-1, 0), -X_[i]), ((1, 0), X_[i + 1]), ((0, -1), -Y_[j]), ((0, 1), Y_[j + 1])):
                c_ = cut(c_, A(nn, float), d)
            if len(c_) < 3 or abs(poly_area(c_)) < 1e-6: continue
            V_ = np.c_[c_, np.full(len(c_), z)]; k = np.arange(1, len(c_) - 1); f = np.stack([0 * k, k, k + 1], 1); b.add(V_, f, c_[f] / T + o, shade(V_, seed), mat)
    i = np.arange(n); j = (i + 1) % n; P0, P1, P2 = np.c_[q, np.full(n, z)], np.c_[p, np.full(n, z - r * .8)], np.c_[p, np.full(n, z - t)]; V_ = np.vstack([P0, P1, P2]); F = np.vstack([np.stack([i + n, j + n, j, i], 1), np.stack([i + 2 * n, j + 2 * n, j + n, i + n], 1)]); s = np.r_[0, np.cumsum(np.linalg.norm(p[j] - p, axis=1))]; U = np.concatenate([np.stack([np.c_[s[:-1], 0 * i + h0], np.c_[s[1:], 0 * i + h0], np.c_[s[1:], 0 * i + h1], np.c_[s[:-1], 0 * i + h1]], 1) for h0, h1 in ((-.03, 0.), (-t, -.03))]) / T + o; C_ = shade(V_, seed); C_[:, 2] = .8; b.add(V_, F, U, C_, mat)
def cracked(poly, seed, cuts):
    """Breaks an outline into convex pieces along straight, slightly turned cracks."""
    g = np.random.default_rng(seed); L = [A(poly, float)]
    for _ in range(cuts):
        k = max(range(len(L)), key=lambda i: abs(poly_area(L[i]))); p = L.pop(k); c = p.mean(0) + g.normal(0, .35, 2); a = g.uniform(0, math.pi); n = A([math.cos(a), math.sin(a)]); L += [q for q in (cut(p, n, n @ c - .006), cut(p, -n, -(n @ c) - .006)) if len(q) > 2 and abs(poly_area(q)) > .02]
    return L
def stripe(b, x0, x1, y0, y1, seed, z=.004):
    """Painted area in pieces of 2.5 m or less, 4 mm above the concrete."""
    n = max(1, math.ceil((x1 - x0) / 2.5)); q = np.linspace(x0, x1, n + 1); o = np.random.default_rng(seed).random(2)
    for a, c in zip(q[:-1], q[1:]): V_ = A([(a, y0, z), (c, y0, z), (c, y1, z), (a, y1, z)]); b.add(V_, [[0, 1, 2, 3]], (V_[None, :, :2] / 2. + o), [.02, 0, .35, .5], RPAINT)
def joint_grass(b, P, seed, size=(.12, .26)):
    P = A(P, float)
    if not len(P): return
    g = np.random.default_rng(seed); n = len(P); tufts(b, np.c_[P, np.full(n, -.004)], g.choice([0, 1, 2, 14, 15], n), g.uniform(*size, n), g.uniform(0, 3.1, n), seed, sink=.004)
def verge(b, x0, x1, seed, dens=7.):
    """Soil shoulder and long grass on both sides of the runway."""
    g = np.random.default_rng(seed); n = int((x1 - x0) * dens)
    for s in (-1, 1):
        X_ = np.linspace(x0, x1, max(2, int((x1 - x0) / .8) + 1)); Yp = A([WR - .03, WR + .10, WR + .45, WR + .95]); G = A([[(x, s * y, zz) for y, zz in zip(Yp, (-.012, .002, -.020, -.10))] for x in X_]); slab_grid(b, G[:, ::-1] if s < 0 else G, .02, EARTH, key_seed(seed, s), moss=.75, grime=.4)
        x = g.uniform(x0, x1, n); y = s * (WR + np.abs(g.normal(.02, .26, n)) - .03); tufts(b, np.c_[x, y, np.full(n, -.02)], g.choice([0, 1, 2, 3, 4, 6, 14, 15], n), g.uniform(.26, .60, n), g.uniform(0, 3.1, n), key_seed(seed, "g", s))
def bed(b, x0, x1, seed): slab_grid(b, A([[(x, y, -.055) for y in np.linspace(-WR + .02, WR - .02, 4)] for x in np.linspace(x0, x1, max(2, round((x1 - x0) / 5) + 1))]), .02, TAR, seed, grime=.8)
def slabs(b, x0, nx, seed, breaks={}, patches=(), skip=()):
    """nx rows of three slabs from x0 on; breaks = {(row, column): cracks}; patches = small tarred repairs (x, y, w, d)."""
    g = np.random.default_rng(seed); e = .009
    for i in range(nx):
        for k in range(3):
            if (i, k) in skip: continue
            a, c = x0 + i * SL, -WR + k * SL; R = [(a + e, c + e), (a + SL - e, c + e), (a + SL - e, c + SL - e), (a + e, c + SL - e)]; sd = key_seed(seed, i, k)
            if (i, k) in breaks: [plate(b, q, key_seed(sd, m), z=-float(g.uniform(0, .009)), r=.012) for m, q in enumerate(cracked(R, sd, breaks[i, k]))]
            else: plate(b, R, sd)
    for m, (x, y, w, d) in enumerate(patches): sd = key_seed(seed, "p", m); h = np.random.default_rng(sd); a = np.sort(h.uniform(0, 2 * math.pi, 11) * .25 + np.arange(11) * 2 * math.pi / 11 * .97); P = np.c_[x + w / 2 * np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .5, y + d / 2 * np.sign(np.sin(a)) * np.abs(np.sin(a)) ** .5]; plate(b, _hull(P), sd, z=.010, t=.03, r=.010, mat=TAR)
def _hull(P):
    P = P[np.lexsort((P[:, 1], P[:, 0]))]; cr = lambda o, a, c: (a[0] - o[0]) * (c[1] - o[1]) - (a[1] - o[1]) * (c[0] - o[0]); H = []
    for Q in (P, P[::-1]):
        h = []
        for p in Q:
            while len(h) > 1 and cr(h[-2], h[-1], p) <= 1e-9: h.pop()
            h.append(p)
        H += h[:-1]
    return A(H)
def joints(x0, nx, g, n):
    """Random places on the joints between the slabs."""
    a = g.random(n) < .5; x = np.where(a, x0 + SL * g.integers(1, nx, n) if nx > 1 else x0 + g.uniform(0, SL * nx, n), g.uniform(x0, x0 + nx * SL, n)); y = np.where(a if nx > 1 else 0 * a > 0, g.uniform(-WR, WR, n), np.where(g.random(n) < .5, -2.5, 2.5)); return np.c_[x, y]
LINE = (WR - .62, WR - .24); JOIN = lambda L: [("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, 0), (1, 0, 0))]
def strip20(seed, worn):
    b = PBuf(); g = np.random.default_rng(seed); K = lambda *k: key_seed(seed, *k); bed(b, 0, 20, K("bed"))
    slabs(b, 0, 4, K("s"), {(0, 2): 3, (1, 0): 2, (2, 1): 3, (3, 2): 1, (3, 0): 4} if worn else {(1, 2): 1, (3, 0): 1}, [(6.9, 1.5, 2.6, 1.7), (15.2, -3.4, 1.8, 2.3), (12.4, 4.7, 1.3, 1.1)] if worn else [(9.6, -2.3, 1.9, 1.2)]); [stripe(b, 0, 20, *sorted((s * LINE[0], s * LINE[1])), K("l", s)) for s in (-1, 1)]; joint_grass(b, joints(0, 4, g, 90 if worn else 46), K("jg")); verge(b, 0, 20, K("v"))
    return res(b, [box_hull(0, 20, -WR, WR, -.2, 0)], pivot="centre line at the start of the piece, z = 0 on the concrete; the runway runs along +X", connections=JOIN(20.), view=dict(az=-160, pitch=17, fill=.74, ground_z=-.06), close=dict(at=(6., -2.2, 0) if not worn else (13.6, -3.0, 0), dist=6.5, az=-150, pitch=24), notes="Runway, 20 m long, 15 m wide, " + ("old and patched: broken slabs, tarred repairs, grass in the joints. " if worn else "slabs of 5 m with tarred joints and white edge lines. ") + "Pieces join end to end without a step. The soil shoulder with grass reaches 0.95 m beyond each side. Paint on its own masked slot, 4 mm above the concrete.")
def threshold(seed):
    b = PBuf(); g = np.random.default_rng(seed); K = lambda *k: key_seed(seed, *k); bed(b, 0, 10, K("bed")); slabs(b, 0, 2, K("s"), {(0, 0): 2, (1, 2): 1}); w, n = 1.16, 8; p = (2 * LINE[0] - .5) / n; [stripe(b, 1.3, 7.3, y - w / 2, y + w / 2, K("b", i)) for i in range(n) for y in ((i - (n - 1) / 2) * p,)]; [stripe(b, 0, 10, *sorted((s * LINE[0], s * LINE[1])), K("l", s)) for s in (-1, 1)]; joint_grass(b, joints(0, 2, g, 30), K("jg")); verge(b, 0, 10, K("v"))
    return res(b, [box_hull(0, 10, -WR, WR, -.2, 0)], pivot="centre line at the outer end of the piece, z = 0 on the concrete; the runway goes on along +X", connections=JOIN(10.), view=dict(az=-166, pitch=19, fill=.78, ground_z=-.06), close=dict(at=(2.2, -2., 0), dist=5.5, az=-165, pitch=26), notes="Threshold of the runway: eight white bars of 6 m between the edge lines, 10 m long. The first 1.3 m stay free; put Runway15_BrokenEnd before it.")
def broken_end(seed):
    b = PBuf(); g = np.random.default_rng(seed); K = lambda *k: key_seed(seed, *k); T_ = [(-1.9, -4.9), (-4.1, -2.6), (-2.7, -.2), (-4.7, 2.1), (-2.2, 4.4), (-3.4, 6.2)]
    for k in range(3):
        c = -WR + k * SL; R = [(-SL + .009, c + .009), (-.009, c + .009), (-.009, c + SL - .009), (-SL + .009, c + SL - .009)]
        for m, q in enumerate(cracked(R, K("c", k), 9)):
            o = q.mean(0); lim = -3.1 + 1.3 * float(noise3(A([[o[1] * .55, .3, .7]]), 7)[0]); d = lim - o[0]
            if d > .9: continue
            z = -float(g.uniform(0, .012)) - max(0, d + .5) * .05; plate(b, inset_poly(q, .012), K("c", k, m), z=z, r=.018)
    G = A([[(x, y, -.050 - .035 * sstep(-2.5, -6.6, x) + .012 * float(noise3(A([[x * .8, y * .8, .2]]), 3)[0])) for y in np.linspace(-WR - .1, WR + .1, 23)] for x in np.linspace(-6.4, 0, 11)]); slab_grid(b, G, .02, GRAVEL, K("gr"), moss=.35, grime=.5)
    n = 420; x = -np.abs(g.normal(0, 1, n)) * 1.5 - 3.6; x = np.where(x < -6.9, g.uniform(-6.8, -3.2, n), x); tufts(b, np.c_[x, g.uniform(-WR - .6, WR + .6, n), np.full(n, -.06)], g.choice([0, 1, 2, 3, 4, 6, 14, 15], n), g.uniform(.26, .66, n), g.uniform(0, 3.1, n), K("t")); n = 90; tufts(b, np.c_[g.uniform(-3.4, -.1, n), g.uniform(-WR, WR, n), np.full(n, -.05)], g.choice([0, 1, 14, 15], n), g.uniform(.12, .30, n), g.uniform(0, 3.1, n), K("u")); verge(b, -3.6, 0, K("v"))
    return res(b, [box_hull(-3.0, 0, -WR, WR, -.2, 0)], pivot="centre line where the runway starts (z = 0 on the concrete); the broken end lies on the -X side", connections=[("end", (0, 0, 0), (1, 0, 0))], view=dict(az=-166, pitch=19, fill=.78, ground_z=-.06), close=dict(at=(-2.6, -2., 0), dist=5., az=-165, pitch=26), notes="Broken rim at the end of the runway: loose pieces of concrete run out into gravel and grass over 6 m. Turn it by 180 degrees for the other end.")
def rim_line(R, wob, seed, n=96):
    """Closed ragged outline: superellipse with noise."""
    a = np.linspace(0, 2 * math.pi, n, endpoint=False); c, s = np.cos(a), np.sin(a); r = (np.abs(c / R[0]) ** 2.8 + np.abs(s / R[1]) ** 2.8) ** (-1 / 2.8); w = noise3(np.c_[c * 2.1, s * 2.1, 0 * a + seed % 13], seed % 71) * wob + noise3(np.c_[c * 7, s * 7, 0 * a + 3.1], seed % 53) * wob * .35; return a, r + w
def yard(R, seed, cells, text, conn=()):
    """Trodden gravel lying on the field, thin rim that disappears in the grass."""
    b = PBuf(); g = np.random.default_rng(seed); a, r = rim_line(R, 1.15, seed); rr = np.linspace(0, 1, 15) ** .8; Q = np.stack([np.c_[np.cos(a), np.sin(a)] * (r * k)[:, None] for k in rr], 1); Q = np.concatenate([Q, Q[:1]], 0); d = np.concatenate([(r[:, None] * (1 - rr[None])), (r[:1, None] * (1 - rr[None]))], 0); h = .035 * sstep(0, 1.6, d) - .045 * sstep(.5, 0, d); x, y = Q[..., 0], Q[..., 1]; h = h + .012 * noise3(np.stack([x * .6, y * .6, 0 * x], -1).reshape(-1, 3), 11).reshape(x.shape) * sstep(0, 1., d); G = np.dstack([x, y, h])
    P = G.reshape(-1, 3); m, n = G.shape[:2]; I = np.arange(m * n).reshape(m, n); F = np.stack([I[:-1, :-1], I[:-1, 1:], I[1:, 1:], I[1:, :-1]], -1).reshape(-1, 4); keep = np.array([len({tuple(np.round(P[i], 5)) for i in f}) == 4 for f in F]); T3 = F[~keep]; e = d.reshape(-1); no = noise3(P * .5, 5) * .5; rut = np.exp(-(np.abs((P[:, 1] * .8 + P[:, 0] * .25 + .8 * no) % 3.2 - 1.6) / .28) ** 2); C_ = np.c_[.10 + 0 * e, np.clip(1.0 * sstep(1.5, .1, e + .9 * no), 0, .95), np.clip(.30 + .40 * rut * sstep(.6, 2., e) + .3 * no, 0, 1), .5 + .1 * no]; T = TILE_M[GRAVEL]; b.add(P, F[keep], P[F[keep]][..., :2] / T, C_, GRAVEL)
    f3 = T3[:, [0, 1, 2]]; b.add(P, f3, P[f3][..., :2] / T, C_, GRAVEL); ix = np.concatenate([I[:-1, -1]]); O = P[ix]; Vs = np.vstack([O, O - Z * .10]); k = np.arange(len(ix)); j = (k + 1) % len(ix); s = np.arange(len(ix)) * .35; b.add(Vs, np.stack([k + len(ix), j + len(ix), j, k], 1), np.stack([np.c_[s, 0 * s - .1], np.c_[s + .35, 0 * s - .1], np.c_[s + .35, 0 * s], np.c_[s, 0 * s]], 1) / T, [.1, .95, .4, .5], GRAVEL)
    n = int(sum(np.hypot(*(np.roll(O, -1, 0) - O)[:, :2].T)) * 9); q = g.uniform(0, 2 * math.pi, n); rq = np.interp(q, np.r_[a, 2 * math.pi], np.r_[r, r[0]]) + g.normal(-.02, .34, n); PP = np.c_[np.cos(q) * rq, np.sin(q) * rq, np.full(n, -.012)]; ok = np.ones(n, bool)
    for x0, x1, y0, y1 in cells: ok &= ~((PP[:, 0] > x0) & (PP[:, 0] < x1) & (PP[:, 1] > y0) & (PP[:, 1] < y1))
    PP = PP[ok]; n = len(PP); tufts(b, PP, g.choice([0, 1, 2, 3, 6, 14, 15], n), g.uniform(.22, .56, n), g.uniform(0, 3.1, n), key_seed(seed, "t")); n = 60; q = g.uniform(0, 6.28, n); k = np.sqrt(g.random(n)) * .9; rq = np.interp(q, np.r_[a, 2 * math.pi], np.r_[r, r[0]]) * k; tufts(b, np.c_[np.cos(q) * rq, np.sin(q) * rq, 0 * q + .01], g.choice([0, 1, 14, 15], n), g.uniform(.10, .24, n), g.uniform(0, 3.1, n), key_seed(seed, "u"))
    return res(b, (), pivot="middle of the yard on the ground", connections=list(conn), view=dict(az=-120, pitch=17, fill=.78, ground_z=-.03), close=dict(at=(R[0] * .75, -R[1] * .55, 0), dist=6., az=-70, pitch=22), notes=text + " Lies 35 mm proud of the field and dips into it along the rim; walk on the ground below it (no collision of its own).")
def track(seed):
    """Gravel track, 12 m, joins on at both ends."""
    b = PBuf(); g = np.random.default_rng(seed); L_, W_ = 12., 2.4; X_ = np.linspace(0, L_, 25); q = A([-1, -.96, -.8, -.55, -.38, -.2, 0, .2, .38, .55, .8, .96, 1]); t = sstep(0, 1.4, X_) * sstep(L_, L_ - 1.4, X_); G = A([[(x, v * (W_ + .34 * k * float(noise3(A([[x * .5, 3. * np.sign(v), .4]]), 9)[0])), .035 * (1 - abs(v) ** 6) - .05 * (abs(v) > .97) - .022 * math.exp(-((abs(v) - .40) / .10) ** 2)) for v in q] for x, k in zip(X_, t)]); C_ = lambda V_: np.c_[.1 + .15 * np.exp(-((np.abs(V_[:, 1]) - .96) / .22) ** 2), np.clip(.9 * sstep(1.75, 2.3, np.abs(V_[:, 1]) + .5 * noise3(V_ * .9, 4)) + .55 * np.exp(-(V_[:, 1] / .30) ** 2), 0, .95), .25 + .35 * np.exp(-((np.abs(V_[:, 1]) - .96) / .25) ** 2), 0 * V_[:, 0] + .5]; m = len(b.V); slab_grid(b, G, .03, GRAVEL, seed)
    b.C[m] = C_(b.V[m]); n = 190; s = g.choice([-1, 1], n); tufts(b, np.c_[g.uniform(0, L_, n), s * (W_ + g.normal(0, .22, n)), np.full(n, -.02)], g.choice([0, 1, 2, 3, 6, 14, 15], n), g.uniform(.22, .52, n), g.uniform(0, 3.1, n), key_seed(seed, "t")); n = 60; tufts(b, np.c_[g.uniform(0, L_, n), g.normal(0, .17, n), np.full(n, .02)], g.choice([0, 1, 14, 15], n), g.uniform(.12, .26, n), g.uniform(0, 3.1, n), key_seed(seed, "m"))
    return res(b, (), pivot="centre line at the start of the piece on the ground; the track runs along +X", connections=JOIN(L_), view=dict(az=-160, pitch=16, fill=.80, ground_z=-.03), close=dict(at=(4., -1., 0), dist=4.2, az=-150, pitch=24), notes="Gravel track with two wheel ruts and a green strip in the middle, 12 m long, 4.8 m wide; the ends are straight, so that pieces join. No collision of its own.")
SOCKO = tint_instance(CANVAS, "SockOrange", (1.12, .40, .085), False); SOCKW = tint_instance(CANVAS, "SockWhite", (1.10, 1.12, 1.18), False); HS = 8.85
def pole(seed):
    """Timber pole with a short yard, step irons, stay braces at the foot."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); z = np.linspace(-.6, 9.4, 26); c = lambda z: np.stack([.035 * np.sin(z * .55) + .012 * z, .025 * np.sin(z * .8 + 1), z], -1); tube(b, c(z), np.interp(z, [-.6, 9.4], [.098, .062]), SILVER, 14, K("p"), amp=.004, freq=5., grime=.5); lathe(b, [(0, -.02), (.085, -.02), (.085, .012), (.055, .05), (0, .075)], c(9.4), Z, 16, LEAD, K("cap"))
    y0 = c(9.16); block(b, (1.34, .085, .10), y0 + V(0, -.095, 0), I3, SILVER, K("y"), r=.008, step=.08, amp=.002, chips=.004, grime=.5); [rod(b, y0 + V(0, -.16, e), y0 + V(0, .09, e), .009, IRON, K("yb", e), 8) for e in (-.026, .026)]; [(rod(b, y0 + V(s * .56, -.095, .04), y0 + V(s * .56, -.095, .15), .010, IRON, K("pi", s), 8), lathe(b, [(0, 0), (.034, 0), (.040, .020), (.024, .036), (.034, .050), (.030, .078), (0, .088)], y0 + V(s * .56, -.095, .12), Z, 14, CREAM, K("in", s))) for s in (-1, 1)]
    [tube(b, spline(A([y0 + V(s * .40, -.10, -.05), y0 + V(s * .20, -.075, -.26), c(8.66) + V(s * .062, -.03, 0)]), 8), .009, IRON, 7, K("br", s)) for s in (-1, 1)]
    for i in range(19): zz = 1.05 + i * .40; s = 1 if i % 2 else -1; p = c(zz); r = np.interp(zz, [-.6, 9.4], [.098, .062]); tube(b, [p + V(0, s * (r - .03), 0), p + V(0, s * (r + .13), 0), p + V(0, s * (r + .145), .028)], .0095, IRON, 7, K("st", i))
    for zz, h in ((HS + .20, .030), (HS - .20, .030)): p = c(zz); r = np.interp(zz, [-.6, 9.4], [.098, .062]); lathe(b, [(r - .004, -h), (r + .010, -h), (r + .010, h), (r - .004, h)], p, Z, 18, IRON, K("co", zz)); lobox(b, (.10, .05, .016), p + V(r + .045, 0, 0), I3, IRON, K("cl", zz), .0004, .6)
    q = c(HS); r = float(np.interp(HS, [-.6, 9.4], [.098, .062])); AX = V(q[0] + r + .075, q[1], HS); rod(b, AX - Z * .25, AX + Z * .25, .012, BRASS, K("ax"), 10)
    for k in range(3): a = k * 2 * math.pi / 3 + .5; d = V(math.cos(a), math.sin(a), 0); beam(b, d * .70 + V(0, 0, -.12), c(1.18) + d * .085, .085, .085, SILVER, K("sb", k), up=np.cross(d, Z), r=.008, step=.10, amp=.003, chips=.005, grime=.6); rod(b, c(1.10) - d * .11, c(1.10) + d * .17, .010, IRON, K("bt", k), 8)
    for k in range(17): a = g.uniform(0, 6.28); rr = g.uniform(.16, .52); s = g.uniform(.09, .17); blob(b, (math.cos(a) * rr, math.sin(a) * rr, s * .10), (s, s * g.uniform(.7, 1.), s * .62), LIME, K("s", k), 2, amp=.16, facet=.4, moss=.45, grime=.6)
    n = 26; a = g.uniform(0, 6.28, n); rr = g.uniform(.45, .85, n); tufts(b, np.c_[np.cos(a) * rr, np.sin(a) * rr, 0 * a], g.choice([0, 1, 2, 3, 6, 14], n), g.uniform(.25, .55, n), g.uniform(0, 3.1, n), K("g"))
    return res(b, [box_hull(-.12, .12, -.12, .12, 0, 9.4), [(x * k, y * k, zz) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1)) for k, zz in ((.42, 0), (.10, 1.2))]], pivot="foot of the pole on the ground", connections=[("sock", tuple(np.round(AX, 4)), (1, 0, 0))], view=dict(az=-120, eye=1.7, fill=.95), close=dict(at=(0, 0, 6.6), dist=2.6, az=-115, pitch=2), notes="Timber pole for the windsock, 9.4 m above the ground, with a yard, step irons and three braces in a heap of stones. The sock turns on the brass axle.")
def sock(seed):
    """Cloth cone in a steady wind: nearly level, belly at the mouth, soft folds, the tail lifting and falling."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); n, m, L_ = 61, 30, 3.1; t = np.linspace(0, 1, n); C_ = np.c_[.34 + L_ * t, .07 * np.sin(t * 5.2) * t, -.62 * t ** 1.7 + .10 * np.sin(t * 6.0) * t]; R0 = .34 - .215 * t + .020 * np.sin(np.minimum(t * 5, 1) * math.pi); a = np.linspace(0, 2 * math.pi, m + 1); T = nrm_rows(np.gradient(C_, axis=0)); U = nrm_rows(np.cross(V(0, 1, 0), T)); W_ = np.cross(T, U)
    G = A([[C_[i] + (U[i] * math.cos(q) * (1 - .10 * t[i]) + W_[i] * math.sin(q)) * R0[i] * (1 + (.012 + .075 * t[i]) * math.sin(3 * q + 8 * t[i]) + .030 * math.sin(7 * q - 13 * t[i]) + .014 * math.sin(11 * q + 21 * t[i])) for q in a] for i in range(n)]); G[:, -1] = G[:, 0]
    for k in range(6): e = slice(k * 10, k * 10 + 11); slab_grid(b, G[e], .003, SOCKO if k % 2 == 0 else SOCKW, K("c", k), grime=.35); tube(b, G[k * 10, :-1], .0055, SOCKO if k % 2 == 0 else SOCKW, 5, K("h", k), closed=True)
    ring(b, C_[0], .344, .010, T[0], IRON, K("r"), 40, 8); lathe(b, [(.014, -.16), (.032, -.16), (.032, .16), (.014, .16)], (0, 0, 0), Z, 16, BRASS, K("hub"))
    for d in (V(0, 0, 1), V(0, 0, -1), V(0, 1, 0), V(0, -1, 0)): rod(b, V(.026, 0, .10 * d[2]), C_[0] + d * .336, .008, IRON, K("s", *d), 7)
    return res(b, (), pivot="axle on the pole; turns round local Z, the cloth points to +X", connections=[("pole", (0, 0, 0), (0, 0, -1))], view=dict(az=-100, eye=.2, ground=False, ground_z=-1.2, fill=.95), close=dict(at=(1.3, 0, -.05), az=-110, pitch=6, dist=2.8), notes="Orange and white windsock in a steady wind, 3.4 m long, six bands. Turn it round Z with the wind and let it swing a few degrees in gusts.")
ROWS = [(1101, "Runway15_Strip20m", lambda s: strip20(s, False)), (1101, "Runway15_Strip20mPatched", lambda s: strip20(s, True)), (1101, "Runway15_Threshold10m", threshold), (1101, "Runway15_BrokenEnd", broken_end),
        (1105, "GravelYard_24x18m", lambda s: yard((12., 9.), s, (), "Trodden gravel yard before the hangar, about 24 x 18 m, with wheel tracks and grass creeping in from the rim.")), (1105, "GravelYard_14x10m", lambda s: yard((7., 5.), s, (), "Small trodden gravel yard, about 14 x 10 m, for a shed door or a turning place.")), (1105, "GravelTrack_12m", track),
        (1412, "Windsock_TimberPole", pole), (1412, "Windsock_SteadyWind", sock)]
