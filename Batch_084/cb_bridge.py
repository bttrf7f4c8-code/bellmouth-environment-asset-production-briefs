"""River bridge of the concept picture, second look: low battered pier with a pyramid head, wide flood arch, battered abutment with the round-headed bronze door, worn green pipe from the pier over the parapet.
All pieces join the stone bridge ORRA-1116 (Batch_027): road at z = 0, 5.04 m over all, foot at -6, water at -5."""
from way_bridges import *
from way_bridges import _riverdeck, _riverwet, _deckhulls
from kit_tint import tint_instance
from orra_core import fbm, sstep, ramp, mix, finish, register_material
CAT = "Roads, stairs and bridges"
def tex_bronze(out, n=1024):
    """Cast bronze that has turned an even green: dark metal only in soft clouds and fine specks, faint run-off along V."""
    lo, mid, fine, run = fbm(n, 3, 3, 5, 841), fbm(n, 11, 9, 5, 842, .6), fbm(n, 130, 130, 2, 843), fbm(n, 34, 3, 4, 844); pat = sstep(-.62, .22, lo * .62 + mid * .55 + run * .18 + fine * .10)
    dark = ramp(np.clip(.5 + .5 * mid + .3 * fine, 0, 1), [(0, (.150, .145, .110)), (1, (.255, .225, .160))]); green = ramp(np.clip(.5 + .45 * mid + .30 * run + .22 * fine, 0, 1), [(0, (.175, .300, .255)), (.5, (.265, .420, .350)), (1, (.400, .545, .465))])
    finish(out, "BronzeVerdigris", 1.2, mix(dark, green, .12 + .88 * pat), lo * .5 + mid * .35 + fine * .10 + pat * .08, .46 + .32 * pat + .06 * fine, np.clip(.85 - pat * 1.2, 0, 1), ao_px=(2, 6))
DOOR = register_material("M_BM_BronzeVerdigris", 1.2, tex_bronze)                                                          # green bronze of the door
ZB, ZT, SL = 1.12, -1.75, .245                                                                # batter: reach at the foot, height where it starts, slope
def batter(z): return .10 + SL * np.clip(ZT - np.asarray(z, float), 0, None)
@lean(.8)
def pier(seed):
    b = PBuf(); L = 2.; zt = -3.62; zp = -2.02; X0 = .98; NOSE = 1.95                          # shoulder of the pier, tip of the pyramid, half width, length of the nose
    for s in (-1, 1):
        arched_face(b, YB, s, L, [], HC, BB, -.17, key_seed(seed, "f", s), extra=lambda p, us: p if poly_centroid(p)[1] > zt - .3 else None)
        P2 = [(-X0 - .02, 0.), (-X0 - .02, .82), (-.52, NOSE - .20), (.52, NOSE - .20), (X0 + .02, .82), (X0 + .02, 0.)]                     # plan of the nose at the shoulder, y = distance from the wall
        hs = [.44, .42, .40, .38, .37, .37]; k = (zt - BB) / sum(hs); hs = [h * k for h in hs]; ce = A([0., .55])
        def out(p, z, g=.13): p = A(p, float); q = p - ce; q[1] = max(q[1], -.0) if p[1] > 0 else q[1]; f = 1 + g * (zt - z); return A([p[0] * f, p[1] * (1 + g * .75 * (zt - z))])
        z = BB
        for i, h in enumerate(hs):                                                                                                         # courses of the battered nose
            for e, (p, q) in enumerate(zip(P2[:-1], P2[1:])):
                lo_, hi_ = [out(v, z) for v in (p, q)], [out(v, z + h) for v in (p, q)]; m0 = np.linalg.norm(lo_[1] - lo_[0]); n = max(1, int(round(m0 / (.72 + .16 * ((i + e) % 2))))); g = np.random.default_rng(key_seed(seed, "nc", s, i, e)); c = np.r_[0, np.sort((np.arange(1, n) + g.uniform(-.16, .16, n - 1)) / n), 1]
                for a, d in zip(c[:-1], c[1:]):
                    at = lambda t, B_: B_[0] + (B_[1] - B_[0]) * t; ql, qr, tl, tr = at(a, lo_), at(d, lo_), at(a, hi_), at(d, hi_); W3 = lambda v, zz: A([1. + v[0] if s < 0 else 1. - v[0], s * (YB - .02 + v[1]), zz]); Q = [W3(ql, z), W3(qr, z), W3(qr if False else tr, z + h), W3(tl, z + h)]; stone4(b, Q, .30, key_seed(seed, "ns", s, i, e, a), moss=.5 if i < 4 else .25)
            z += h
        apex = A([0., .34]); hc = [.30, .29, .28, .27, .26, .20]; T_ = sum(hc); z = zt + .02; f0 = 1.05
        rng_ = lambda q: q ** .82
        for i, h in enumerate(hc):                                                                                                         # pyramid of wedge stones, slightly hollow in outline
            r0, r1_ = f0 * (1 - rng_(sum(hc[:i]) / T_)) + .11, f0 * (1 - rng_(sum(hc[:i + 1]) / T_)) + .11
            for e, (p, q) in enumerate(zip(P2[:-1], P2[1:])):
                sc = lambda v, r: apex * [1, 1] + (A(v) - apex) * r; lo_, hi_ = [sc(v, r0) for v in (p, q)], [sc(v, r1_) for v in (p, q)]; lo_ = [A([v[0], max(v[1], -.06)]) for v in lo_]; hi_ = [A([v[0], max(v[1], -.06)]) for v in hi_]; m0 = np.linalg.norm(lo_[1] - lo_[0]); n = max(1, int(round(m0 / .75))); c = np.linspace(0, 1, n + 1); c[1:-1] += .1 * ((i % 2) - .5)
                for a, d in zip(c[:-1], c[1:]):
                    at = lambda t, B_: B_[0] + (B_[1] - B_[0]) * t; W3 = lambda v, zz: A([1. + v[0] if s < 0 else 1. - v[0], s * (YB - .02 + v[1]), zz]); Q = [W3(at(a, lo_), z), W3(at(d, lo_), z), W3(at(d, hi_), z + h), W3(at(a, hi_), z + h)]; stone4(b, Q, .16, key_seed(seed, "ps", s, i, e, a), moss=.45)
            z += h
        top = z; block(b, (.46, .46, .13), (1., s * (YB + .30), top + .05), mat=LIME, seed=key_seed(seed, "cp", s), **SK, moss=.35)
        pts = [out(v, BB) for v in P2]; ptt = [out(v, zt) for v in P2]; core_nose(b, [(1. + v[0] * .90, s * (YB - .10 + v[1] * .92)) for v in pts], [(1. + v[0] * .90, s * (YB - .10 + v[1] * .92)) for v in ptt], (1., s * (YB + .30)), BB, zt, top)
    core_fill(b, L, [], BB, -.12, -YB + .12, YB - .12, 5); _riverdeck(b, L, seed); _riverwet(b, seed); H = []
    for s in (-1, 1):
        lo_, hi_ = [[(1. + v[0], s * (YB - .02 + v[1])) for v in [out(q, z) for q in P2]] for z in (BB, zt)]; H += [[(*p, BB) for p in lo_] + [(*p, zt) for p in hi_], [(*p, zt) for p in hi_] + [(1. + x, s * (YB + .30 + y), top + .1) for x in (-.2, .2) for y in (-.2, .2)]]
    return res(b, _deckhulls(L) + [box_hull(0, L, -YB, YB, BB, -.4)] + H, module=(2, 0, 0), connections=run_con(L, 0., ("pyramid top", (1., -YB - .30, round(top + .115, 3)), (0, 0, 1))), pivot="start of the piece on the centre line, z = 0 at the road", view={**RV, "fill": 1.0}, close=dict(at=(1., -YB - .8, -3.1), dist=4.2, az=-125, pitch=8), notes="Low pier of the stone bridge as in the river picture: six-sided nose with battered faces, 1.4 m above the water, under a hollow-sided pyramid of wedge stones. Takes the place of ORRA-1116_StoneBridge_RiverPier; same length, same joints.")
def stone4(b, Q, dep, seed, moss=.3, wet=0., grime=.6):
    """Dressed stone with the four given front corners (anticlockwise seen from outside): worn rim, slightly domed face, sides that taper into the joint."""
    Q = A(Q, float); n = unit(np.cross(Q[1] - Q[0], Q[3] - Q[0]) + 1e-9); c = Q.mean(0); g = np.random.default_rng(seed); wx, wy = np.linalg.norm(Q[1] - Q[0]), np.linalg.norm(Q[3] - Q[0]); nx, ny = max(3, int(wx / .16) + 2), max(3, int(wy / .16) + 2); j = .006; e = .020
    if min(wx, wy, np.linalg.norm(Q[2] - Q[3]) + .05) < .04: return
    tri = np.linalg.norm(Q[2] - Q[3]) < .03; u = np.r_[0, np.linspace(e / wx, 1 - e / wx, nx), 1]; v = np.r_[0, np.linspace(e / wy, 1 - e / wy, ny), 1]; U, V_ = np.meshgrid(u, v, indexing="ij"); jx, jy = j / wx, j / wy; Us, Vs = jx + U * (1 - 2 * jx), jy + V_ * (1 - 2 * jy); P = (Q[0] * ((1 - Us) * (1 - Vs))[..., None] + Q[1] * (Us * (1 - Vs))[..., None] + Q[2] * (Us * Vs)[..., None] + Q[3] * ((1 - Us) * Vs)[..., None]); o = g.uniform(-40, 40, 3)
    ed = (U < 1e-9) | (U > 1 - 1e-9) | (V_ < 1e-9) | (V_ > 1 - 1e-9); f = .007 * noise3((P * 5 + o).reshape(-1, 3), seed).reshape(U.shape) + .012 * (4 * U * (1 - U) * 4 * V_ * (1 - V_)) ** .5 - ed * (.016 + .014 * np.clip(noise3((P * 9 + o).reshape(-1, 3), seed + 1).reshape(U.shape), 0, 1)); P = P + n * f[..., None]
    I = np.arange(P[..., 0].size).reshape(U.shape); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); per = np.r_[I[:, 0], I[-1, 1:], I[-2::-1, -1], I[0, -2:0:-1]]; pf = P.reshape(-1, 3); bk = pf[per] + (c - pf[per]) * .05 - n * dep; N = len(pf); m = len(per); k = np.arange(m); sf = np.stack([per[(k + 1) % m], per, N + k, N + (k + 1) % m], 1); T = TILE_M[LIME]; ax = unit(Q[1] - Q[0]); ay = np.cross(n, ax); uv = np.stack([(pf - c) @ ax, (pf - c) @ ay], 1) / T + g.random(2); arc_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.vstack([pf[per], pf[per[:1]]]), axis=0), axis=1))] / T; su = np.stack([np.stack([arc_[k + 1], 0 * k], 1), np.stack([arc_[k], 0 * k], 1), np.stack([arc_[k], 0 * k + dep / T], 1), np.stack([arc_[k + 1], 0 * k + dep / T], 1)], 1) + g.random(2)
    Vv = np.vstack([pf, bk]); rnd = g.random(); C_ = np.stack([np.full(len(Vv), wet), np.clip(moss * (.55 + .9 * noise3(Vv * 4 + o, seed + 2)), 0, 1), np.clip(grime * (.35 + .5 * noise3(Vv * 5 + o, seed + 3) + .5 * np.r_[ed.reshape(-1) * 1., np.ones(m)]), 0, 1), np.full(len(Vv), rnd)], 1); b.add(Vv, np.vstack([F, sf]), np.vstack([uv[F], su]), C_, LIME)
def core_nose(b, lo, hi, tip, z0, z1, z2):
    """Mortar body inside the nose and the pyramid, just behind the stones."""
    c0, c1 = A(lo).mean(0), A(hi).mean(0); q = lambda P, c, k: [tuple(c + (A(p) - c) * k) for p in P]; L0, L1 = q(lo, c0, .955), q(hi, c1, .945); n = len(lo); V_ = [(*p, z0) for p in L0] + [(*p, z1) for p in L1] + [(*(A(tip) + (A(p) - A(tip)) * .16), z2 - .04) for p in L1]
    V_ = A(V_, float); area = sum(L0[i][0] * L0[(i + 1) % n][1] - L0[(i + 1) % n][0] * L0[i][1] for i in range(n)); F = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(2) for i in range(n)]; F = [f if area > 0 else f[::-1] for f in F]; F = np.array(F); cap = [(2 * n, 2 * n + i, 2 * n + i + 1) if area > 0 else (2 * n, 2 * n + i + 1, 2 * n + i) for i in range(1, n - 1)]; uv = lambda f: np.stack([V_[f][..., 0] + V_[f][..., 1], V_[f][..., 2]], -1); b.add(V_, F, uv(F), (.2, 0, .9, .5), GRIT); b.add(V_, np.array(cap), V_[np.array(cap)][..., :2], (.2, 0, .9, .5), GRIT)
@lean(.7)
def wide_arch(seed):
    b = PBuf(); L = 4.6; h = 1.80; sp = -3.40; ar = [(2.3, sp, h, h, sp, .42)]
    for s in (-1, 1): arched_face(b, YB, s, L, ar, HC, BB, -.17, key_seed(seed, "f", s))
    soffit(b, 2.3, sp, h, math.pi / 2, -YB + .28, YB - .28, key_seed(seed, "s"), w=.46, front=(-YB - .026, YB + .026, .42), moss=.2, wet=.35, grime=.9); core_fill(b, L, ar, BB, -.12, -YB + .12, YB - .12, 5); jambs(b, ar, BB, -YB + .10, YB - .10, HC[:9], key_seed(seed, "j"), moss=.35, wet=.4); _riverdeck(b, L, seed); _riverwet(b, seed); t = np.linspace(-math.pi / 2, math.pi / 2, 9)
    return res(b, _deckhulls(L) + [box_hull(0, .5, -YB, YB, BB, -.4), box_hull(4.1, L, -YB, YB, BB, -.4)] + [[(2.3 + (h + o) * math.sin(q), y, min(sp + (h + o) * math.cos(q), -.38)) for o in (0, .9) for q in (p, n) for y in (-YB, YB)] for p, n in zip(t[:-1], t[1:])], module=(L, 0, 0), connections=run_con(L, 0.), pivot="start of the piece on the centre line, z = 0 at the road", view=RV, close=dict(at=(1.2, -YB, -2.4), dist=3.6, az=-122, pitch=-4), notes="Second arch of the stone bridge, half round, opening 3.6 m wide and 3.4 m high above the water, for the gravel bank beside the river. Goes between ORRA-1116_StoneBridge_RiverPier_LowPyramid and ORRA-1116_StoneBridge_BatteredAbutment.")
def _polyclip(P, xlim=None):
    return lambda p: p
@lean(.75)
def abutment(seed):
    """Solid end of the bridge: the lower wall leans out, a coping of sloping stones covers the step, a round-headed door of bronze sits in a deep niche."""
    b = PBuf(); L = 6.0; dc = (3.55, -3.72, .92); ny = -(YB + .02)                              # door: middle, height of the centre, radius of the niche
    for s in (-1, 1):
        arched_face(b, YB, s, L, [], HC, BB, -.17, key_seed(seed, "f", s), extra=lambda p, us: p if poly_centroid(p)[1] > ZT - .25 else clip_poly(p, (us, 0), .36))          # below the coping only the 30 cm between the arch and the leaning wall
        c = PBuf(); us = -1 if s > 0 else 1; fr = frame((0, s * YB, 0), (0, s, 0)); st = [(min(us * a, us * d), max(us * a, us * d), z0, z1, i) for a, d, z0, z1, i in courses(L - .30, [q * 1.12 for q in HC], .55, 1.05, key_seed(seed, "b", s), 0, BB, False, .30)]
        def clip(p, s=s, us=us):
            p = clip_poly(p, (0, 1), ZT)
            if p is None or s > 0: return p
            q = poly_centroid(p); x = us * q[0]
            if q[1] < dc[1]:
                if abs(x - dc[0]) < dc[2] + 1.1: p = clip_poly(p, (us, 0), dc[0] - dc[2] - .30) if x < dc[0] else clip_poly(p, (-us, 0), -(dc[0] + dc[2] + .30))
                return p
            r = math.hypot(x - dc[0], q[1] - dc[1]); return p if r > dc[2] + 1.5 else tangent_clip(us * dc[0], dc[1], dc[2] + .19)(p) if r > dc[2] * .85 else None
        wall_face(c, fr, st, depth=.30, clip=clip, moss=.35, rr=.022, dome=.016, min_area=.014, spacing=.085)
        if s < 0:                                                                                                                         # ring and jambs of the niche
            arch_ring(c, fr, dc[0], dc[1], dc[2], dc[2] + .32, 0., math.pi, 11, 1.10, key_seed(seed, "nr"), proud=.03, moss=.3); z = -4.72 - .0
            zj = np.linspace(-4.95, dc[1], 4)
            for e in (-1, 1): [block(c, (.31, 1.10, zj[i + 1] - zj[i] - .010), (dc[0] + e * (dc[2] + .160), -YB - .03 + .55, (zj[i] + zj[i + 1]) / 2), mat=LIME, seed=key_seed(seed, "nj", e, i), **SK, moss=.4) for i in range(3)]
        def push(V, s=s): return np.stack([V[:, 0], V[:, 1] + s * batter(V[:, 2]), V[:, 2]], 1)
        b.merge(c.deform(push))
        zc = ZT + .10                                                                                                                    # sloping coping
        for a, d, _, _, sid in courses(L - .22, [1.], .75, 1.15, key_seed(seed, "wc", s), 0, 0, False, .22): block(b, (d - a - .010, .50, .17), ((a + d) / 2, s * (YB + .115), zc + .02), rot("x", s * -.62), LIME, sid, **SK, moss=.55)
        e_ = frame((.30, 0, 0), (-1, 0, 0)); u0 = s                                                                                       # end of the leaning wall towards the arch
        side = A([(u0 * -1 * YB * .985, ZT), (u0 * -1 * YB * .985, BB), (u0 * -1 * (YB + batter(BB)), BB), (u0 * -1 * (YB + batter(ZT)), ZT)]); fr_ = e_; pr = lambda y: float(np.dot(A([0, y, 0]), fr_[1][:, 0]))
        cs = [q * 1.12 for q in HC]; z = BB; i = 0
        while z < ZT - .05:
            h = min(cs[i], ZT - z); y0, y1, y2 = YB - .02, YB + batter(z), YB + batter(z + h); Q = [(.30, s * y0, z), (.30, s * y1, z), (.30, s * y2, z + h), (.30, s * y0, z + h)]; Q = Q if s > 0 and False else Q; n_ = np.cross(A(Q[1]) - A(Q[0]), A(Q[3]) - A(Q[0])); Q = Q if n_[0] < 0 else [Q[1], Q[0], Q[3], Q[2]]
            if y1 - y0 > .10: stone4(b, Q, .26, key_seed(seed, "es", s, i), moss=.4)
            z += h; i += 1
        zz = [BB, ZT - .02]; xs = [(.34, L - .012)] if s > 0 else [(.34, dc[0] - dc[2] - .06), (dc[0] + dc[2] + .06, L - .012)]
        for x0, x1 in xs: P_ = [(s * (YB - .2), BB + .012), (s * (YB + batter(BB) - .07), BB + .012), (s * (YB + batter(ZT) - .07), ZT - .02), (s * (YB - .2), ZT - .02)]; wedge(b, x0, x1, P_)
        if s < 0:                                                                                                                         # above the ring and below the door
            wedge(b, dc[0] - dc[2] - .06, dc[0] + dc[2] + .06, [(-YB + .2, dc[1] + dc[2] + .06), (-(YB + batter(dc[1] + dc[2] + .06) - .07), dc[1] + dc[2] + .06), (-(YB + batter(ZT) - .07), ZT - .02), (-YB + .2, ZT - .02)]); wedge(b, dc[0] - dc[2] - .06, dc[0] + dc[2] + .06, [(-YB + .2, BB + .012), (-(YB + batter(BB) - .07), BB + .012), (-(YB + batter(-4.95) - .07), -4.95), (-YB + .2, -4.95)])
    core_fill(b, L, [], BB, -.12, -YB + .12, YB - .12, 5)
    prism(b, rect(dc[0] - dc[2] - .12, dc[0] + dc[2] + .12, -4.96, dc[1] + dc[2] + .10), frame((0, ny - .0, 0), (0, -1, 0)), .10, GRIT, 9, grime=.9)                          # back of the niche
    block(b, (2 * dc[2] - .012, .98, .20), (dc[0], ny - .40, -4.86), mat=LIME, seed=key_seed(seed, "sill"), **SK, moss=.45)
    bronze_door(b, (dc[0], ny - .015, dc[1]), dc[2] - .035, dc[1] + 4.76, seed)
    _riverdeck(b, L, seed); _riverwet(b, seed); H = []
    for s in (-1, 1): sec = lambda x0, x1, z0, z1: [(x, s * y, z) for x in (x0, x1) for y, z in ((YB - .2, z0), (YB + float(batter(z0)), z0), (YB + float(batter(z1)), z1), (YB - .2, z1))]; H += [sec(.3, L, BB, ZT + .1)] if s > 0 else [sec(.3, dc[0] - dc[2], BB, ZT + .1), sec(dc[0] + dc[2], L, BB, ZT + .1), sec(dc[0] - dc[2], dc[0] + dc[2], dc[1] + dc[2] * .8, ZT + .1), sec(dc[0] - dc[2], dc[0] + dc[2], BB, -4.76)]
    return res(b, _deckhulls(L) + [box_hull(0, L, -YB, YB, BB, -.4)] + H, module=(L, 0, 0), connections=run_con(L, 0., ("door", (dc[0], round(-YB - .4, 3), -4.76), (0, -1, 0))), pivot="river end of the piece on the centre line, z = 0 at the road; the bank lies towards +X", view={**RV, "fill": .98, "az": -118}, close=dict(at=(dc[0], -YB - .4, -3.8), dist=3.6, az=-112, pitch=3), notes="Bank end of the stone bridge as in the river picture: the lower 4 m of the wall lean out by 1.1 m, a sloping coping covers the step, and a round-headed bronze door (1.77 x 1.9 m, closed, part of the mesh) stands in a niche on the -Y side with its sill at z = -4.76. Takes the place of ORRA-1116_StoneBridge_FloodArch_RoundDoor together with ORRA-1116_StoneBridge_FloodArch_Wide.")
def wedge(b, x0, x1, P):
    """Prism along X with the outline P in (y, z)."""
    P = A(P, float); a = P[:, 0] @ np.roll(P[:, 1], -1) - P[:, 1] @ np.roll(P[:, 0], -1); P = P if a > 0 else P[::-1]; prism(b, P, (A([x1, 0, 0]), np.stack([Y, Z, X], 1)), x1 - x0, GRIT, 8, grime=.9)
def knob(b, p, r, seed): lathe(b, [(r * 1.5, -.004), (r * 1.4, r * .35), (r * .8, r * .8), (0, r * .95)], p, -Y, 10, DOOR, seed, closed=False, grime=.6)
def bronze_door(b, at, r, low, seed):
    """Round-headed door leaf: raised rings, a boss, straight ribs beside the rings, wide rim with bolts. r = half width, low = from the centre down to the sill."""
    d = A(at, float); M = np.stack([X, Z, -Y], 1); t = np.linspace(0, math.pi, 41); out = lambda q: [(q * math.cos(a), q * math.sin(a)) for a in t] + [(-q, -(low - (r - q))), (q, -(low - (r - q)))]; P0, P1, P2 = out(r), out(r - .10), out(r - .115)
    prism(b, out(r), (d + A([0, -.040, 0]), M), .040, DOOR, seed, grime=.6); n = len(P0)
    def band(Pa, Pb, za, zb, k): Va = A([d + M @ A([*p, za]) for p in Pa] + [d + M @ A([*p, zb]) for p in Pb]); F = np.array([(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(A(Pa + Pa[:1]), axis=0), axis=1))]; wd = np.linalg.norm(Va[0] - Va[n]); uv = np.stack([np.stack([s_[F[:, 0]], 0 * F[:, 0]], 1), np.stack([s_[F[:, 0] + 1], 0 * F[:, 0]], 1), np.stack([s_[F[:, 0] + 1], 0 * F[:, 0] + wd], 1), np.stack([s_[F[:, 0]], 0 * F[:, 0] + wd], 1)], 1) / TILE_M[DOOR]; b.add(Va, F, uv, (.1, .1, .55, .5), DOOR)
    band(out(r), out(r - .008), .040, .072, 0); band(out(r - .008), out(r - .085), .072, .078, 1); band(out(r - .085), out(r - .098), .078, .0405, 2)
    for R0, w, h in ((.66, .040, .030), (.50, .030, .024), (.34, .036, .030), (.19, .024, .022)): lathe(b, [(R0 * r / .885 + w, .039), (R0 * r / .885 + w * .7, .040 + h), (R0 * r / .885 - w * .7, .040 + h), (R0 * r / .885 - w, .039)], d + A([0, 0, -.02]), -Y, 48, DOOR, key_seed(seed, "dr", R0), closed=False, grime=.6)
    lathe(b, [(.085, .039), (.080, .062), (.052, .080), (0, .086)], d + A([0, 0, -.02]), -Y, 26, DOOR, key_seed(seed, "dbo"), closed=False, grime=.5)
    [beam(b, d + A([e * x, -.047, -low + .12]), d + A([e * x, -.047, -.66 * r / .885 * math.sqrt(max(0, 1 - (x / (.70 * r / .885)) ** 2)) - .10]), .036, .018, DOOR, key_seed(seed, "rb", e, x), up=Y, **KG) for e in (-1, 1) for x in (.20, .46)]; [knob(b, d + A([(r - .046) * math.cos(a), -.076, (r - .046) * math.sin(a)]), .015, i) for i, a in enumerate(np.linspace(.06, math.pi - .06, 15))]; [knob(b, d + A([e * (r - .046), -.076, -z]), .015, 3) for e in (-1, 1) for z in (.25, .50, .75)]
    loop(b, d + A([.54, -.098, -.10]), .062, .010, X, IRON, seed, 26, 9); lathe(b, [(0, .036), (.034, .036), (.034, .056), (.016, .072), (0, .072)], d + A([.54, 0, -.035]), -Y, 14, IRON, seed, closed=False)
@lean(.9)
def pier_pipe(seed):
    b = PBuf(); r = .17; y0 = -YB - .30; y = -YB - .27; z0 = -1.905; P = np.vstack([[A([0, y0, z0]), A([0, y0, z0 + .30])], bez([(0, y0, z0 + .42), (0, y0, z0 + .74), (.16, y, z0 + .84), (.46, y, z0 + .91)], 12), bez([(3.05, y, z0 + 1.49), (3.36, y, z0 + 1.56), (3.52, y, z0 + 1.66), (3.52, y, z0 + 2.00)], 12), [A([3.52, y, 1.02])]]); tube(b, P, r, MAIN, 28, key_seed(seed, "p"), grime=.55, caps=False); sl = unit([1, 0, .224])
    pflange(b, (0, y0, z0), -Z, r, .255, seed, .034, 10, .20); pflange(b, (3.52, y, 1.02), Z, r, .255, seed + 3, .034, 10, .20)
    for p, d in (((0, y0, z0 + .34), Z), ((.52, y, z0 + .924), sl), ((2.98, y, z0 + 1.475), sl), ((3.52, y, z0 + 2.04), Z)): lathe(b, [(r - .004, -.045), (r + .040, -.045), (r + .040, .045), (r - .004, .045)], p, d, 30, MAIN, seed + 5, closed=False, grime=.7)
    for p, d in (((.98, y, z0 + 1.027), sl), ((2.36, y, z0 + 1.336), sl), ((3.52, y, .02), Z)):
        n_ = unit(np.cross(d, Y)); lathe(b, [(r + .001, -.034), (r + .012, -.034), (r + .012, .034), (r + .001, .034)], p, d, 30, IRON, seed + 7, closed=True, grime=.8); beam(b, A(p) + n_ * (r + .09) + Y * .262, A(p) - n_ * (r + .09) + Y * .262, .085, .016, IRON, seed + 8, up=Y, **FE)
        for s in (-1, 1): beam(b, A(p) + n_ * s * (r + .020) - Y * .01, A(p) + n_ * s * (r + .020) + Y * .256, .055, .016, IRON, seed + 9 + s, up=n_, **FE); bolt(b, A(p) + n_ * s * (r + .062) + Y * .252, -Y, .014, 1)
    weather(b, .2, .15, .3, seed); hull = lambda p, q: bar_hull(p, q, 2 * r + .02, 2 * r + .02)
    return res(b, [hull((0, y0, z0), (0, y0, z0 + .7)), hull((.1, y, z0 + .84), (3.4, y, z0 + 1.58)), hull((3.52, y, z0 + 1.6), (3.52, y, 1.02))], pivot="above the tip of the pier's pyramid (x = 1.0 m of the pier), z = 0 at the road; same Y and Z as the bridge", view=dict(az=-118, eye=1.65, fill=.90, ground_z=-2.2), close=dict(at=(.6, y, -1.2), dist=2.0, az=-120, pitch=6), connections=[("pier", (0, round(y0, 3), z0), (0, 0, -1)), ("next pipe", (3.52, round(y, 3), 1.02), (0, 0, 1))], notes="Green pipe, 34 cm thick, that leaves the pyramid of the low pier, climbs along the face of the bridge and rises past the parapet. Three rusty clamps on wall plates.")
ROWS = ((1116, "StoneBridge_RiverPier_LowPyramid", pier), (1116, "StoneBridge_FloodArch_Wide", wide_arch), (1116, "StoneBridge_BatteredAbutment_BronzeDoor", abutment), (1116, "StoneBridge_PierPipe_OverParapet", pier_pipe))
