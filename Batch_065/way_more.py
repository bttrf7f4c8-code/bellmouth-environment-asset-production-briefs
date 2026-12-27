"""Shared parts of the wet, sloped and mended way sets: cobbles in any outline, masonry faces, stone bar drains, iron rails, steps, bridge faces (from Batch_027) and small plants."""
from way_base import *
from way_tint import tint_instance, MAIN
core.RING_ENDS.add(TIMBER)
SAND = tint_instance(LIME, "OtherQuarry", (.98, .80, .60), False)                           # warm brown stone from another quarry, for patches
GREY = tint_instance(LIME, "GreyBed", (.62, .66, .70), False)                               # cool grey stone, for renewed parts
OBRICK = tint_instance(BRICK, "Weathered", (.74, 1.16, 1.42), False)                         # old street brick: duller and browner than the oven brick
PINE = tint_instance(PINE, "Seasoned", (.76, .84, 1.0), False)                                 # new boards after their first winter
SETTN = tint_instance(SETT, "Renewed", (1.42, 1.30, 1.10), False)                           # setts that were cut later and are still paler
SK = dict(r=.018, step=(.22, .16, .16), amp=.006, chips=.014)                               # blocks seen from some way off
WV = dict(az=-122, eye=1.7, fill=.78)
OLDP = HULLG if "HULLG" in globals() else TIMBER
S8 = .08                                                                                    # slope of the bend road set, 8 cm per metre
def pw(b, wet=0., moss=0., grime=0.): return b.paint(lambda V, C: C + np.array([wet, moss, grime, 0.]))
def wetzone(b, hi, lo, wet=.6, moss=.5, grime=.3): return b.paint(lambda V, C: C + np.stack([wet * sstep(hi, lo, V[:, 2]), moss * sstep(hi, lo, V[:, 2]), grime * sstep(hi, lo, V[:, 2]), 0 * V[:, 0]], 1))
def streak(b, spots, wet=.6, moss=.55):
    """Wet green runs below weep holes and spouts: spots = (x, y, z, length, half width)."""
    def fn(V, C):
        C = C.copy()
        for x, y, z, L, w in spots: d = z - V[:, 2]; k = np.exp(-(((V[:, 0] - x) / (w * (1 + .5 * np.clip(d / L, 0, 1)))) ** 2 + ((V[:, 1] - y) / .30) ** 2)) * sstep(-.02, .04, d) * sstep(L, L * .3, d); C[:, 0] += wet * k; C[:, 1] += moss * k; C[:, 2] += .35 * k
        return C
    return b.paint(fn)

# ------------------------------------------------------------------ paving
def cobb(b, L, pitch, seed, zf, regs, joint=(.0025, .005), n=8, moss=.12, wetf=None, mat=None, skip=None, matf=None, amin=.0030, tilt=.03, calm_rim=False):
    """Random cobbles on x = 0..L, y within +/- L/2. regs = convex regions, each a list of half planes (normal, d). Stones on the two ends match from piece to piece.
    calm_rim: with pitch .150 and seed 101 the end stones are those of ORRA-0101_CobbleRoad_Calm."""
    done = {}
    for poly, i in periodic_cells(L, pitch, seed, relax=1):
        rim = calm_rim and min(abs(poly[:, 0] + L / 2).min(), abs(poly[:, 0] - L / 2).min()) < .012 or calm_rim and (poly[:, 0].min() < -L / 2 < poly[:, 0].max() or poly[:, 0].min() < L / 2 < poly[:, 0].max())
        for reg in regs:
            q = poly + (L / 2, 0.)
            for nn, d in reg: q = clip_poly(q, nn, d) if q is not None else None
            if q is None or len(q) < 3: continue
            c0, a0 = poly_centroid(q), poly_area(q); r = np.random.default_rng(key_seed(1010, i) if rim else key_seed(seed, i, round(float(c0[1]), 4), round(a0, 6)))                # the same numbers for the copy at the other end
            h = float(np.ravel(zf(np.array([c0[0] % L]), np.array([c0[1]])))[0]) + r.uniform(-.004, .003); q = inset_poly(q, r.uniform(.0025, .0050) if rim else r.uniform(*joint))
            if q is None or poly_area(q) < amin or (skip is not None and skip(c0[0], c0[1])): continue
            tw = next((t for t in done.get(i, ()) if abs(t[0][1] - c0[1]) < 1e-6 and abs(t[2] - a0) < 1e-7), None)
            if tw is not None: b.merge(copy.deepcopy(tw[1]).xform(np.eye(3), (c0[0] - tw[0][0], 0, 0))); continue
            g = PBuf(); done.setdefault(i, []).append((c0, g, a0))
            if rim: sett(g, same_start(q), h, SETT, key_seed(1010, i, "s"), n=10, rr=r.uniform(.012, .018), dome=r.uniform(.001, .004), moss=.34 if r.random() < .2 else .10, wet=float(np.clip(.16 - h * 9, 0, .5)), corner=.022, tilt=.03)
            else: sett(g, same_start(q), h, (matf(c0[0], c0[1]) if matf else None) or mat or SETT, key_seed(seed, i, "s"), n=n, rr=r.uniform(.010, .016), dome=r.uniform(.001, .004), moss=.36 if r.random() < .2 else moss, wet=.10 if wetf is None else float(wetf(c0[0], c0[1])), corner=.020, tilt=tilt)
            b.merge(copy.deepcopy(g))
    return b
def rows_(L, y0, y1, hs, lo, hi, seed, periodic=True, x0=0.):
    """Flag outlines in rows along X that fill y0..y1; hs = relative row widths."""
    k = (y1 - y0) / sum(hs); y = y0; out = []
    for i, h in enumerate(hs): out += [(rect(a, c, y, y + h * k), sid) for a, c, _, _, sid in courses(L, [1.], lo, hi, key_seed(seed, i), 0, 0, periodic, x0)]; y += h * k
    return out
def swap(P): return [(ccw(p[:, ::-1]), s) for p, s in P]                                    # rows along Y instead of X
def flags(b, P, zf=None, z=0., thick=.055, **k): return lay_slabs(b, P, z=z, thick=thick, zfn=zf, **{**dict(joint=.010, moss=.2, wet=.1, chips=.008, amp=.0024), **k})
def bed_box(b, x0, x1, y0, y1, zt, d=.14, mat=GRIT, seed=3, **k): return prism(b, rect(x0, x1, y0, y1), ((0, 0, zt), np.eye(3)), d, mat, seed, **{**dict(grime=.8), **k})
def bardrain(b, x0, x1, y0, y1, seed, z=0., pitch=.125, gap=.026, along="x", zf=None, deep=.16, mat=LIME, wet=.35):
    """Stone bars laid like a ladder over a dark channel; the gaps take the water. The channel runs along `along`."""
    g = PBuf(); L, W = (x1 - x0, y1 - y0) if along == "x" else (y1 - y0, x1 - x0); n = int(round(L / pitch)); p = L / n; r = np.random.default_rng(seed)
    for i in range(n): block(g, (W - .010, p - gap, .075), (p * (i + .5), W / 2, z - .0375 + r.uniform(-.0015, .0015)), rot("z", math.pi / 2), mat, key_seed(seed, i), r=.009, step=(.14, .5, .5), amp=.0022, chips=.006, grime=.5, moss=.22, wet=wet)
    for y in (.0, W - .045): prism(g, rect(.0005, L - .0005, y + .002, y + .043), ((0, 0, z - .070), np.eye(3)), deep - .055, GRIT, key_seed(seed, "w", y), grime=1., wet=.7)
    prism(g, rect(.0005, L - .0005, .004, W - .004), ((0, 0, z - deep), np.eye(3)), .05, GRIT, key_seed(seed, "b"), grime=1., wet=1.)
    if along == "y": g.xform(np.array([[0, 1, 0], [1, 0, 0], [0, 0, 1.]]))
    if zf is not None: g.deform(lambda V: np.c_[V[:, 0] + x0, V[:, 1] + y0, V[:, 2] + zf(V[:, 0] + x0, V[:, 1] + y0)])
    else: g.xform(t=(x0, y0, 0))
    return b.merge(g)
def stonerow(b, P0, P1, w, h, seed, lo=.4, hi=.7, mat=LIME, up=Z, gap=.008, topf=None, **k):
    """Dressed stones end to end; P0-P1 = middle of the top face."""
    P0, P1 = A(P0, float), A(P1, float); L = np.linalg.norm(P1 - P0); d = (P1 - P0) / L; u = A(up, float); u = unit(u - d * (u @ d)); x = 0.
    for i, l in enumerate(split_len(L, lo, hi, np.random.default_rng(key_seed(seed, "row")))): beam(b, P0 + d * (x + gap / 2) - u * h / 2, P0 + d * (x + l - gap / 2) - u * h / 2, w, h, mat, key_seed(seed, i), up=u, **{**dict(r=.015, step=(.09, .07, .08), amp=.004, chips=.012, moss=.25, grime=.55), **k}); x += l
    return b
def helix(R, slope, side=1, z0=0.):
    """Straight run along X -> climbing bend; y = 0 keeps radius R, side = +1 turns left. slope = rise per metre on the middle line."""
    f = bent(R, side); return lambda V: f(A(V, float)) + np.c_[0 * A(V, float)[:, :2], A(V, float)[:, 0] * slope + z0]

# ------------------------------------------------------------------ masonry
def mface(b, out, pos, a0, a1, hs, lo, hi, seed, z0, periodic=False, clip=None, st=None, **k):
    """Coursed stone on a vertical plane. out = '-y', '+y', '-x', '+x'; a = world coordinate along the wall; clip works on world outlines (a, z)."""
    ax, sg = out[1], 1 if out[0] == "+" else -1; us = -sg if ax == "y" else sg; o = (0, pos, 0) if ax == "y" else (pos, 0, 0); n = (0, sg, 0) if ax == "y" else (sg, 0, 0)
    st = courses(a1 - a0, hs, lo, hi, seed, 0, z0, periodic, a0) if st is None else st; S_ = [(min(us * a, us * c), max(us * a, us * c), q0, q1, i) for a, c, q0, q1, i in st]
    def cl(p):
        if clip is None: return p
        q = clip(ccw(p * (us, 1))); return None if q is None or len(q) < 3 else ccw(q * (us, 1))
    return wall_face(b, frame(o, n), S_, clip=cl, **{**dict(depth=.20, moss=.35, rr=.020, dome=.014, spacing=.055, min_area=.007), **k})
def under(fn, eps=.02): 
    """Clip for mface: keeps what lies below the line z = fn(a)."""
    def cl(p): x = poly_centroid(p)[0]; s = (fn(x + eps) - fn(x - eps)) / 2 / eps; return clip_poly(p, (-s, 1.), fn(x) - s * x)
    return cl
def hole(cx, cz, r): return lambda p: tangent_clip(cx, cz, r)(p) if np.hypot(*(poly_centroid(p) - (cx, cz))) < r + .9 else p
def both(*f):
    def cl(p):
        for q in f: p = q(p) if p is not None and len(p) > 2 else None
        return p
    return cl
def fit(hs, H): k = H / sum(hs); return [h * k for h in hs]
def steps(b, x0, z0, n, T, H, y0, y1, seed, lo=.5, hi=.85, mat=LIME, matf=None, pads=None, skip=(), **k):
    """n step blocks along +X; the first riser stands at x0. Returns the pad points for moss."""
    pads = [] if pads is None else pads; g = np.random.default_rng(seed); d = T + .07
    for i in range(n):
        if i in skip: continue
        y = y0; z = z0 + (i + 1) * H
        for j, w in enumerate(split_len(y1 - y0, lo, hi, np.random.default_rng(key_seed(seed, "w", i)))):
            q = dict(r=.018, step=.07, amp=.005, freq=6, chips=.014, moss=.32, wet=.15, grime=.55); q.update(k); block(b, (w - .009, d, H + .04), (x0 + i * T + d / 2 + g.uniform(-.005, .005), y + w / 2, z - (H + .04) / 2 + g.uniform(-.003, .003)), rot("z", math.pi / 2 + g.uniform(-.006, .006)), (matf(i, j) if matf else None) or mat, key_seed(seed, i, j), **q); y += w
            pads += [(x0 + i * T + T - g.uniform(0, .02), y - g.uniform(0, w), z) for _ in range(2)]
    return pads
def flight_core(b, x0, z0, n, T, H, y0, y1, zb, mat=GRIT): return prism(b, ccw([(x0 + .03, zb), (x0 + n * T, zb), (x0 + n * T, z0 + n * H - .10), (x0 + .03, z0 - .02)]), frame((0, y0 + .025, 0), (0, -1, 0)), y1 - y0 - .05, mat, 4, grime=.8)
def flight_hull(x0, z0, n, T, H, y0, y1, zb): return [(x, y, z) for y in (y0, y1) for x, z in ((x0 - T, z0), (x0, z0 + H), (x0 + (n - 1) * T, z0 + n * H), (x0 + n * T, z0 + n * H), (x0 + n * T, zb), (x0 - T, z0 - .05))]
def rz(P, a=math.pi / 2, t=(0, 0, 0)): return [tuple(v) for v in A(P, float) @ rot("z", a).T + A(t, float)]

# bridge masonry, from Batch_027
def arched_face(b, y, s, L, arches, hs, bot, top, seed, lo=.46, hi=.86, depth=.24, holes=(), extra=None, moss=.3, wet=0., x0=0., spacing=.075):
    """One long side of a bridge. arches = (cx, cz, R, half width at the spring, spring z, ring height); holes = (cx, cz, r) round openings; extra(outline, us) cuts more."""
    fr = frame((0, s * y, 0), (0, s, 0)); us = -1 if s > 0 else 1; st = [(min(us * a, us * c), max(us * a, us * c), z0, z1, i) for a, c, z0, z1, i in courses(L, hs, lo, hi, seed, 0, bot, False, x0)]
    def clip(p):
        p = clip_poly(p, (0, 1), top) if not callable(top) else p
        if p is None: return None
        if extra is not None: p = extra(p, us)
        for cx, cz, R, h, sp, ring in arches:
            if p is None or len(p) < 3: return None
            c = poly_centroid(p); x = us * c[0]
            if abs(x - cx) > h + 2.: continue
            if c[1] < sp + .02:
                if abs(x - cx) < h + 1.2: p = clip_poly(p, (us, 0), cx - h) if x < cx else clip_poly(p, (-us, 0), -(cx + h))
            elif math.hypot(x - cx, c[1] - cz) < R + 1.6: p = tangent_clip(us * cx, cz, R + ring * .5)(p) if math.hypot(x - cx, c[1] - cz) > R * .9 else None
        for cx, cz, r in holes:
            if p is None or len(p) < 3: return None
            c = poly_centroid(p); q = math.hypot(us * c[0] - cx, c[1] - cz)
            if q < r + 1.: p = tangent_clip(us * cx, cz, r)(p) if q > r * .62 else None
        return p
    wall_face(b, fr, st, depth=depth, clip=clip, moss=moss, wet=wet, rr=.020, dome=.014, min_area=.012, spacing=spacing)
    for k, (cx, cz, R, h, sp, ring) in enumerate(arches): ha = math.asin(min(1., h / R)) if cz < sp - .01 else math.pi / 2; arch_ring(b, fr, us * cx, cz, R, R + ring, math.pi / 2 - ha, math.pi / 2 + ha, max(9, int(2 * ha * R / .40) | 1), .34, key_seed(seed, "r", k), proud=.035, moss=moss * .8, wet=wet)
def soffit(b, cx, cz, R, a0, a1, y0, y1, seed, ring=.26, w=.48, **k):
    """Lining stones under an arch between the angles a0 and a1 (0 = +X), laid along Y."""
    n = max(5, int((a1 - a0) * R / w) | 1)
    for i in range(n):
        t = a0 + (a1 - a0) * (i + .5) / n; wd = (a1 - a0) * R / n; y = y0 - (.25 if i % 2 else 0)
        for j, l in enumerate(split_len(y1 - y0 + .25, .60, 1.05, np.random.default_rng(key_seed(seed, i)))):
            ya, yb = max(y, y0), min(y + l, y1); y += l
            if yb - ya > .08: R_ = np.stack([(0, 1, 0), (math.sin(t), 0, -math.cos(t)), (-math.cos(t), 0, -math.sin(t))], 1); R_[:, 1] *= np.sign(np.linalg.det(R_)); block(b, (yb - ya - .010, wd + .010, ring), (cx + (R + ring / 2) * math.cos(t), (ya + yb) / 2, cz + (R + ring / 2) * math.sin(t)), R_, LIME, key_seed(seed, i, j), **{**SK, "r": .012, "step": (.30, .20, .30)}, **k)
def fill_over(b, xs, lowf, topf, y0, y1, seed=5, mat=GRIT):
    """Hidden solid between two lines lowf(x) and topf(x), in slices."""
    for a, c in zip(xs[:-1], xs[1:]): prism(b, ccw([(a, lowf(a)), (c, lowf(c)), (c, topf(c)), (a, topf(a))]), frame((0, y0, 0), (0, -1, 0)), y1 - y0, mat, seed, grime=.9)

def shake_roof(b, O, e, u, w, ln, rows, seed, mat=TIMBER, lo=.10, hi=.20, moss=.42, skip=None, over=.10):
    """Split shakes in rows on a slope: O = upper start corner, e = along the ridge, u = down the slope. skip(x, d) leaves holes."""
    O, e, u = A(O, float), unit(e), unit(u); nn = np.cross(e, u); nn = nn if nn[2] > 0 else -nn; R = np.stack([e, u, nn], 1); sg = 1 if np.linalg.det(R) > 0 else -1; R = R if sg > 0 else np.stack([-e, u, nn], 1); ex = ln / rows
    for r_ in range(rows):
        x = 0.; g = np.random.default_rng(key_seed(seed, r_))
        for k, l in enumerate(split_len(w, lo, hi, g)):
            x += l; d = (r_ + .5) * ex + .04
            if skip is None or not skip(x - l / 2, d): block(b, (l - .006, ex + over, .017), O + e * (x - l / 2) + u * d + nn * (.026 + g.uniform(0, .004)), R @ rot("x", .058), mat, key_seed(seed, r_, k), r=.003, step=.3, amp=.0015, chips=.002, moss=moss * g.random(), grime=.6)
    return b

# ------------------------------------------------------------------ iron
def rail_post(b, p, h, seed, mat=GIRON, r=.016, balls=()): 
    p = A(p, float); lathe(b, [(0, 0), (.042, 0), (.042, .010), (.022, .026), (r, .05), (r * .9, h), (0, h)], p, Z, 12, mat, seed, closed=False, grime=.6)
    for q in balls: lathe(b, [(0, -.036), (.022, -.030), (.036, -.011), (.036, .011), (.022, .030), (0, .036)], p + Z * q, Z, 12, mat, seed, closed=False)
def irail(b, P, seed, hs=(.95, .50), r=.019, mat=GIRON, ext=0.):
    """Pipe railing over the foot points P with ball joints."""
    P = A(P, float); [rail_post(b, p, max(hs), key_seed(seed, i), mat, .016, hs) for i, p in enumerate(P)]
    for h in hs: Q = P + Z * h; Q = np.vstack([Q[0] - unit(Q[1] - Q[0]) * ext, Q, Q[-1] + unit(Q[-1] - Q[-2]) * ext]) if ext else Q; [rod(b, a, c, r, mat, key_seed(seed, "r", h, i), 10) for i, (a, c) in enumerate(zip(Q[:-1], Q[1:]))]
    return b
def fence_hulls(P, h=1., t=.04, low=0.):
    P = A(P, float); out = []
    for p, q in zip(P[:-1], P[1:]): n = np.cross(Z, q - p); n = unit(n) * t; out.append([tuple(v + e * n + Z * z) for v in (p, q) for e in (-1, 1) for z in (low, h)])
    return out
def from_above(b, mat, seed):
    """Lays the texture of the slab that was added last flat from above (fan shaped slabs would shear it)."""
    n = sum(len(v) for v in b.V[:-1]); P = b.V[-1][np.asarray(b.F[-1]) - n]; k = np.abs(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0])) @ A([-1., -1., 1.]) > 0; b.U[-1][k] = P[k][..., :2] / TILE_M[mat] + np.random.default_rng(seed).random(2); return b
def ring_uv(b, G, mat):
    """Texture of the closed ring slab that was added last: straight up the ring, a whole number of tiles round it."""
    n = sum(len(v) for v in b.V[:-1]); G = A(G, float); nu, nv = G.shape[:2]; su = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=-1).mean(1))] / TILE_M[mat]; w = max(1, round(np.linalg.norm(np.diff(G, axis=1), axis=-1).sum(1).mean() / TILE_M[mat])); q = np.stack(np.meshgrid(su, np.linspace(0, w, nv), indexing="ij"), -1).reshape(-1, 2)
    k = 2 * (nu - 1) * (nv - 1); b.U[-1][:k] = np.vstack([q, q])[np.asarray(b.F[-1])[:k] - n]; return b
def chainline(b, p, q, sag, r, seed): p, q = A(p, float), A(q, float); t = np.linspace(0, 1, 15)[:, None]; return chain(b, p + (q - p) * t - Z * (4 * sag * t * (1 - t)), r, seed)
def plank(b, p0, p1, w, t, seed, mat=TIMBER, up=Z, **k): return beam(b, p0, p1, w, t, mat, seed, up=up, **{**dict(r=.006, step=(.22, .5, .5), amp=.003, chips=.006, grime=.55), **k})
def staple(b, p, d, L, seed, w=.024, leg=.03):
    """Flat iron cramp let into two stones: d = direction, L = length, lying on the surface at p."""
    p, d = A(p, float), unit(d); s = unit(np.cross(Z, d)); beam(b, p - d * L / 2 + Z * .001, p + d * L / 2 + Z * .001, w, .009, IRON, seed, r=.002, step=.5, amp=.0004, grime=.7); [beam(b, p + d * (L / 2) * e - s * .030 + Z * .0015, p + d * (L / 2) * e + s * .030 + Z * .0015, .026, .009, IRON, seed + 1, r=.002, step=.5, amp=.0004, grime=.7) for e in (-.93, .93)]
def ring_bolt(b, p, n, seed, R=.075, r=.011):
    p, n = A(p, float), unit(n); lathe(b, [(0, -.03), (.045, -.03), (.045, .008), (.022, .016), (.020, .05), (0, .054)], p, n, 14, IRON, seed, closed=False, grime=.8); loop(b, p + n * .036 - Z * (R - .014), R, r, unit(np.cross(n, Z) * .25 + n), IRON, seed, 24, 8)

# ------------------------------------------------------------------ plants
def leaf_blade(b, k, a, L, cell):
    P = arc((0, 0, 0), a, .35, 1.1, L, 7); d = nrm_rows(np.gradient(P, axis=0)); m = np.repeat(np.arange(1, 7), 2); s = np.tile([-1., 1.], 6); q = A([-math.sin(a), math.cos(a), 0.]); limb(b, P, [.0022] * 5 + [.0012] * 2, seed=k, cell=CELL["stalk_green"], seg=4); leaves(b, P[m], nrm_rows(d[m] * .5 + s[:, None] * q), nrm_rows(np.cross(d[m], q) * -1 + Z), L * (.36 - .042 * m), L * (.15 - .015 * m), CELL[cell])
def fern(b, seed, n=8, L=.26, cell="fern"): g = np.random.default_rng(seed); a = np.arange(n) * 2 * math.pi / n + g.normal(0, .25, n); [leaf_blade(b, k, a_, L * g.uniform(.7, 1.15), cell) for k, a_ in enumerate(a)]
def ferns(b, P, seed, n=7, L=.22): [at(b, p, fern, key_seed(seed, k), n, L) for k, p in enumerate(P)]; return b
def creeper(b, P, seed, n=16, cells_=("creeper", "ivy"), spread=.035):
    """Hanging runner with leafy twigs along the points P."""
    r = np.random.default_rng(seed); q = path(seed, P, .02, n); limb(b, q, np.linspace(.0050, .0015, len(q)), BARK_OAK, seed, seg=5); m = np.repeat(np.arange(2, len(q)), 4); return sprigs(b, q[m] + r.normal(0, spread, (len(m), 3)) * [1, .5, 1], nrm_rows(np.c_[r.normal(0, 1, len(m)), -np.abs(r.normal(.5, .3, len(m))), r.normal(-.2, .5, len(m))]), 4, .07, .060, .046, list(cells_), key_seed(seed, "sp"), upk=.4)

# ------------------------------------------------------------------ kerb + gutter in one, same section as ORRA-1610_KerbDrain (Batch_006)
CH, KD, KW, KH = .34, .50, .16, .12
KDP = "start joint on the road edge (y = 0), z = 0 road level; pavement joins at y = 0.5, z = 0.12"
def dish(y): return .062 * np.clip(np.sin(np.pi * np.clip(A(y, float) / CH, 0, 1)), 0, 1) ** .85
def gutter(b, x0, x1, sid, y0=0., y1=CH, mat=LIME):
    g = PBuf(); block(g, (x1 - x0 - .007, y1 - y0 - .004, .16), ((x0 + x1) / 2, (y0 + y1) / 2, -.08), mat=mat, seed=sid, r=.009, step=(.10, .034, .16), amp=.0022, freq=9, chips=.007, grime=.45, skip="z-"); return b.merge(g.deform(lambda V: np.c_[V[:, :2], V[:, 2] - dish(V[:, 1]) * np.clip((V[:, 2] + .16) / .16, 0, 1)]))
def kerb(b, x0, x1, sid, y0=KD - KW, top=None, z0=-.16, mat=LIME, h=KH, **k):
    """One kerb stone, front on y0 (0.16 m wide). top(x) lowers or raises its upper face."""
    r = np.random.default_rng(sid); g = PBuf(); block(g, (x1 - x0 - .007, KW, h - z0), ((x0 + x1) / 2, y0 + KW / 2 + r.uniform(-.002, .002), (h + z0) / 2 + r.uniform(-.002, .002)), mat=mat, seed=sid, **{**dict(r=.015, step=(.08, .05, .09), amp=.0030, freq=8, chips=.011, moss=.18, grime=.5, wet=.06), **k})
    if top is not None: g.deform(lambda V: np.c_[V[:, :2], V[:, 2] + (top(V[:, 0]) - h) * np.clip((V[:, 2] - z0) / (h - z0), 0, 1)])
    return b.merge(g)
def kd_bed(b, L, x0=0., n=1): [prism(b, rect(x0 + L * i / n, x0 + L * (i + 1) / n, .004, KD - .004), ((0, 0, -.074), np.eye(3)), .146, JOINT, 7, grime=.9, wet=.5) for i in range(n)]
def damp(b): return b.paint(lambda V, C: C + np.stack([.80 * sstep(-.018, -.052, V[:, 2]) * (V[:, 1] < CH) * (V[:, 2] > -.080), (.16 * sstep(-.010, -.042, V[:, 2]) * (V[:, 2] > -.080)) * (V[:, 1] < CH) + .22 * sstep(.05, .0, V[:, 2]) * (V[:, 1] > CH), .15 * sstep(-.02, -.06, V[:, 2]), 0 * V[:, 0]], 1))
def kd_hulls(L, f=None, n=1, x0=0.):
    f = f or (lambda V: A(V, float)); ys = [0, .07, .27, CH]; out = []; q = np.linspace(x0, x0 + L, n + 1)
    for a, c in zip(q[:-1], q[1:]): out += [[tuple(p) for p in f(A([(x, y, z) for x in (a, c) for y, z in ((u, -.18), (v, -.18), (u, -float(dish(u))), (v, -float(dish(v))))]))] for u, v in zip(ys[:-1], ys[1:])] + [[tuple(p) for p in f(A(box_hull(a, c, CH, KD, -.18, KH)))]]
    return out
def cuts(L, lo, hi, seed): return np.r_[0, np.cumsum(split_len(L, lo, hi, np.random.default_rng(seed)))]
def pairs(q): return list(zip(q[:-1], q[1:]))
def bow_ends(f, L, e=1e-3): """End point and direction of a run after bending."""; p = f(A([(L - e, 0, 0), (L, 0, 0)], float)); d = p[1] - p[0]; d = A([d[0], d[1], 0]); return tuple(np.round(p[1], 4)), tuple(np.round(unit(d), 4))

def pierced(b, x0, x1, y0, y1, z, n, a, c, t, seed, mat=LIME, ch=.008, wet=.3, moss=.25):
    """Stone slab with a row of n round or long holes (half axes a, c) and chamfered rims."""
    r = np.random.default_rng(seed); o = r.random(2); w = (x1 - x0) / n; hx, hy = w / 2, (y1 - y0) / 2; N = 32; T = TILE_M[mat]; cy = (y0 + y1) / 2; rn = r.random()
    q = np.linspace(0, 1, N // 4, endpoint=False); P = np.vstack([np.c_[hx + 0 * q, -hy + 2 * hy * q], np.c_[hx - 2 * hx * q, hy + 0 * q], np.c_[-hx + 0 * q, hy - 2 * hy * q], np.c_[-hx + 2 * hx * q, -hy + 0 * q]]); th = np.arctan2(P[:, 1] / hy, P[:, 0] / hx); H = np.c_[np.cos(th), np.sin(th)]
    for k in range(n):
        cx = x0 + w * (k + .5); rings = [(P, -t), (P, -ch * .7), (np.clip(P, (-hx + ch * (k == 0), -hy + ch), (hx - ch * (k == n - 1), hy - ch)), 0.), (H * (a + ch, c + ch), 0.), (H * (a, c), -ch), (H * (a, c), -t)]
        V = np.vstack([np.c_[p + (cx, cy), np.full(N, z + dz)] for p, dz in rings]); V[2 * N:4 * N, 2] += .0025 * noise3(V[2 * N:4 * N] * 9, seed % 89); I = np.arange(6 * N).reshape(6, N); F = np.vstack([np.stack([I[j], np.roll(I[j], -1), np.roll(I[j + 1], -1), I[j + 1]], 1) for j in range(5)])
        s = np.r_[0, np.cumsum(np.hypot(*(np.roll(P, -1, 0) - P).T))]; U = V[:, :2][F].copy()
        for j in (0, 4): kk = np.arange(N); U[j * N:(j + 1) * N] = np.stack([np.c_[s[kk], 0 * kk], np.c_[s[kk + 1], 0 * kk], np.c_[s[kk + 1], 0 * kk + t], np.c_[s[kk], 0 * kk + t]], 1)
        C = np.zeros((6 * N, 4)); C[:, 0] = wet; C[:, 1] = moss; C[:, 2] = np.repeat([.9, .6, .3, .3, .7, 1.], N); C[:, 3] = rn; side = np.tile(np.arange(N) // (N // 4), 5); keep = ~((np.arange(5 * N) < 2 * N) & (((side == 0) & (k < n - 1)) | ((side == 2) & (k > 0)))); b.add(V, F[keep], U[keep] / T + o, C, mat)      # no walls between the holes of one slab
    return b
