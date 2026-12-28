"""Shared fields of the terrain families, so that every new module keeps the end profile of its older partner, and small helpers for drips, moss, shards and backdrops."""
from geo_base import *
import geo_base as G
from geo_tint import tint_instance

# =====================================================================================
# NEW SURFACES
# =====================================================================================
def tex_tufa(out, n=2048):
    """Lime crust that a spring leaves behind: small ripple rims across the flow, knobs, green and brown films."""
    lo, mid, hi, fine = fbm(n, 3, 3, 5, 501), fbm(n, 14, 14, 6, 502, .58), fbm(n, 60, 60, 4, 503, .6), fbm(n, 230, 230, 2, 504); wx, wy = fbm(n, 9, 9, 4, 505) * .020, fbm(n, 9, 9, 4, 506) * .035
    yy = (np.arange(n)[:, None] / n + 0 * lo).astype(np.float32); ph = (yy + wy * 1.5) * 34; saw = ph % 1.; rim = np.clip(1 - np.abs(saw - .78) / .22, 0, 1) ** 1.5; F1, F2, I = worley(n, 70, 507); knob = sstep(.62, .10, warp(F1, wx, wx)); run = warp(fbm(n, 40, 2, 4, 508, .55), wx, 0 * mid)
    H = saw * 2.4 + rim * 1.4 + knob * 1.7 + mid * 3 + lo * 5 + hi * 1.2 + fine * .3; t = np.clip(.56 + .10 * knob + .34 * mid + .24 * lo + .18 * run + .10 * hi, 0, 1)
    rgb = ramp(t, [(0, (.29, .27, .225)), (.45, (.445, .425, .365)), (.75, (.555, .535, .475)), (1, (.64, .625, .57))]) * (1 + fine * .10)[..., None]; rgb = mix(rgb, col(.44, .345, .215), sstep(.10, .5, run) * .42); rgb = mix(rgb, col(.205, .245, .125), sstep(.12, .42, lo * .8 + mid * .7 - .2 * rim) * .62); rgb = mix(rgb, col(.20, .18, .145), (1 - knob) * sstep(.25, .02, saw) * .22)
    finish(out, "TufaCrust", 2.0, rgb, H, .72 + .08 * mid - .16 * sstep(.1, .5, run), ao_px=(2, 8, 24))

def tex_salt(out, n=1024):
    """Dried brine: thin white plates with raised, broken rims on grey silt."""
    lo, mid, hi, fine = fbm(n, 3, 3, 5, 511), fbm(n, 12, 12, 5, 512), fbm(n, 60, 60, 3, 513), fbm(n, 200, 200, 2, 514); wx, wy = fbm(n, 10, 10, 4, 515) * .025, fbm(n, 10, 10, 4, 516) * .025; F1, F2, I = worley(n, 9, 517); e = warp(F2 - F1, wx, wy); f1, f2, i2 = worley(n, 34, 518); e2 = warp(f2 - f1, wx, wy)
    ridge = np.exp(-(e / .085) ** 2) * (.55 + .8 * np.clip(hi + .3, 0, 1)); hair = sstep(.06, .01, e2) * (1 - ridge); H = ridge * 9 + mid * 2 + hi * 1.6 * (.4 + ridge) + fine * .5 - hair * 1.0; cov = sstep(-.30, .12, lo + .5 * mid + .9 * ridge)
    silt = ramp(np.clip(.5 + .5 * mid + .3 * fine, 0, 1), [(0, (.27, .25, .215)), (1, (.43, .40, .35))]); salt = ramp(np.clip(.5 + .35 * mid + .35 * hi + .2 * ridge, 0, 1), [(0, (.56, .55, .53)), (.6, (.745, .74, .725)), (1, (.86, .86, .855))]); rgb = mix(silt, salt, cov * .92); rgb = mix(rgb, col(.33, .295, .25), hair * .45)
    finish(out, "SaltCrust", 2.0, rgb, H, np.where(cov > .5, .62, .84) + .08 * mid, ao_k=.6)

def tex_fresh(out, n=2048):
    """Sandstone or limestone on a new break: hackly facets, plume lines, no lichen, no soot."""
    lo, mid, hi, fine = fbm(n, 3, 3, 5, 521), fbm(n, 14, 14, 6, 522, .58), fbm(n, 60, 60, 4, 523, .6), fbm(n, 230, 230, 2, 524); wx, wy = fbm(n, 20, 20, 4, 525) * .010, fbm(n, 20, 20, 4, 526) * .010
    def facets(f, seed):
        r = np.random.default_rng(seed); px, py, a, b = (r.random((f, f)).astype(np.float32) for _ in range(4)); x = np.arange(n, dtype=np.float32) * f / n; xi = x.astype(int); xf = x - xi; best = np.full((n, n), 9., np.float32); Hh = np.zeros((n, n), np.float32)
        for oy in (-1, 0, 1):
            for ox in (-1, 0, 1):
                ix = np.ix_((xi + oy) % f, (xi + ox) % f); dx, dy = xf[None] - px[ix] - ox, xf[:, None] - py[ix] - oy; d = dx * dx + dy * dy; m = d < best; best = np.where(m, d, best); Hh = np.where(m, dx * (a[ix] - .5) + dy * (b[ix] - .5), Hh)
        return warp(Hh, wx, wy)
    f1, f2, f3 = facets(5, 527), facets(17, 528), facets(47, 529); H = f1 * 24 + f2 * 9 + f3 * 3.2 + mid * 2.2 + hi * 1.6 + fine * .5; t = np.clip(.55 + .55 * f1 + .45 * f2 + .30 * f3 + .20 * mid + .14 * lo + .16 * hi, 0, 1)
    rgb = ramp(t, [(0, (.42, .395, .345)), (.45, (.575, .55, .49)), (.8, (.675, .65, .59)), (1, (.755, .735, .68))]) * (1 + fine * .15)[..., None]; band = sstep(.12, .4, warp(fbm(n, 2, 9, 4, 530, .5), 0 * mid, mid * .02)); rgb = mix(rgb, col(.60, .47, .31), band * .30)
    finish(out, "FreshBreak", 2.0, rgb, H, .86 + .06 * mid, ao_px=(2, 8, 24))

TUFA = register_material("M_BM_TufaCrust", 2., tex_tufa); SALT = register_material("M_BM_SaltCrust", 2., tex_salt); FRESH = register_material("M_BM_FreshBreak", 2., tex_fresh)
SUNCLIFF = tint_instance(CLIFF, "Sun", (1.17, 1.12, 1.04), False); SUNLIME = tint_instance(LIME, "Sun", (1.12, 1.09, 1.03), False); DRYEARTH = tint_instance(EARTH, "Dry", (1.62, 1.62, 1.60), False); DRYGRASS = tint_instance(GRASS, "Dry", (1.62, 1.42, 1.18), False); RUST = tint_instance(BROCK, "Rust", (1.62, 1.26, .98), False)
PEAT = tint_instance(EARTH, "Peat", (.46, .43, .44), False); SHELL = tint_instance(GRAVEL, "ShellSand", (1.42, 1.40, 1.34), False); SILVER = tint_instance(TIMBER, "Silver", (1.55, 1.62, 1.72), False)
core.RING_ENDS.update({TIMBER, SILVER})
DRYSILT = tint_instance(SILT, "Dry", (1.95, 1.86, 1.72), False); SUNRIDGE = tint_instance(RIDGE, "Sun", (1.20, 1.13, 1.02), False)
G.STRATA |= {SUNCLIFF}

# =====================================================================================
# SMALL HELPERS
# =====================================================================================
def one(f, x, y): return float(f(np.array([[float(x)]]), np.array([[float(y)]]))[0, 0])
def bell(x, c, w, p=2): return np.exp(-(np.abs((np.asarray(x, float) - c) / w)) ** p)
def box_w(x, a0, a1, b1, b0): return sstep(a0, a1, x) * sstep(b1, b0, x)
def disc_hull(r, z0, z1, n, c, ry=None): return [(c[0] + r * math.cos(2 * math.pi * k / n), c[1] + (ry or r) * math.sin(2 * math.pi * k / n), z) for z in (z0, z1) for k in range(n)]
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)

def lay_paint(seed, per=None, damp=.45, moss=1., dry=0.):
    """Vertex colour for layered rock: damp foot, water streaks, moss on ledges."""
    def f(V, N, cav, C):
        n = pn(V, 1.1, seed, 3, per); up = np.clip(N[:, 2], 0, 1); C[:, 0] = (np.clip(damp - V[:, 2] * .35, 0, .5) + .35 * sstep(.15, .5, pn(V * (1, 1, .12), 1.5, seed + 1, 2, per))) * (1 - dry); C[:, 1] = (up * (.42 + .9 * n) + .22 * sstep(.05, .5, n) * (V[:, 2] < 1.)) * moss; return C
    return f

def local(D, X, Y, Z, box, fn, k=0., cut=False):
    """Union (or cut) of the field fn with D, worked out only inside box = (x0, x1, y0, y1, z0, z1)."""
    s = [slice(*np.searchsorted(a, (box[2 * q] - 1e-9, box[2 * q + 1] + 1e-9))) for q, a in enumerate((X[:, 0, 0], Y[0, :, 0], Z[0, 0, :]))]
    if any(q.stop <= q.start for q in s): return D
    o = D[s[0], s[1], s[2]]; e = np.broadcast_to(fn(X[s[0]], Y[:, s[1]], Z[:, :, s[2]]), o.shape); D[s[0], s[1], s[2]] = (smax(o, -e, k) if k else np.maximum(o, -e)) if cut else (smin(o, e, k) if k else np.minimum(o, e)); return D

def spike(x, y, z, L, r, up=False):
    """Field and box of a dripstone: hangs from z down by L, or stands on z when up."""
    def f(X, Y, Z): t = np.clip(((Z - z) if up else (z - Z)) / L, 0, 1); rr = r * (1 - t) ** .75 * (1 + .10 * np.sin(9 * t * L / r * .35 + x * 7)); return np.maximum((np.hypot(X - x, Y - y) - rr) * .85, ((Z - z) if up else (z - Z)) - L)
    return (x - r - .1, x + r + .1, y - r - .1, y + r + .1, *((z - .15, z + L) if up else (z - L, z + .15))), f

def ell(c, R, p=2.):
    """Field and box of an ellipsoid."""
    c, R = np.asarray(c, float), np.asarray(R, float); return tuple(q for k in range(3) for q in (c[k] - R[k] * 1.3, c[k] + R[k] * 1.3)), lambda X, Y, Z: ((np.abs((X - c[0]) / R[0]) ** p + np.abs((Y - c[1]) / R[1]) ** p + np.abs((Z - c[2]) / R[2]) ** p) ** (1 / p) - 1) * R.min()

def pick_faces(b, k, cond, n, seed):
    """n random face centres of part k that meet cond(centre, normal)."""
    V, F = b.V[k], b.F[k] - b.F[k][b.F[k] >= 0].min(); N, fn = vnormals(V, F); c = V[np.where(F < 0, F[:, :1], F)].mean(1); i = np.flatnonzero(cond(c, fn)); r = np.random.default_rng(seed); i = r.choice(i, min(n, len(i)), replace=False) if len(i) else i; return c[i], fn[i]

def tri_split(V, T, A):
    """Midpoint subdivision of a triangle mesh; A = values per vertex that are interpolated along."""
    E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); E.sort(1); u, inv = np.unique(E, axis=0, return_inverse=True); inv = inv.ravel(); n, m = len(V), len(T); a, c, d = inv[:m] + n, inv[m:2 * m] + n, inv[2 * m:] + n
    return np.concatenate([V, V[u].mean(1)]), np.concatenate([np.stack(q, 1) for q in ((T[:, 0], a, d), (a, T[:, 1], c), (d, c, T[:, 2]), (a, c, d))]), np.concatenate([A, A[u].mean(1)])

def moss_mat(b, k, cond, h, seed, wet=.35, sub=1, mat=None):
    """Moss that has grown over part k wherever cond(centre, normal) holds: a skin that lifts off the rock towards its middle and dives under the surface at its edge."""
    mat = mat or MOSS
    for q in np.atleast_1d(k):
        V, F = b.V[q], b.F[q]; F = np.where(F >= 0, F - F[F >= 0].min(), -1); _, fn = vnormals(V, F); c = V[np.where(F < 0, F[:, :1], F)].mean(1); on = cond(c, fn).astype(float)
        if on.sum() < 3: continue
        T = np.concatenate([F[:, :3], F[F[:, 3] >= 0][:, [0, 2, 3]]]); on = np.r_[on, on[F[:, 3] >= 0]]; w, inv = np.unique(V.round(5), axis=0, return_inverse=True); T = inv.ravel()[T]; T_ok = (T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2]); T, on, V = T[T_ok], on[T_ok], w; n = len(V)
        cnt = np.maximum(np.bincount(T.ravel(), minlength=n), 1); m = np.bincount(T.ravel(), np.repeat(on, 3), n) / cnt
        for _ in range(2): m = .4 * m + .6 * np.bincount(T.ravel(), np.repeat(m[T].mean(1), 3), n) / cnt
        T = T[(m[T] > .30).any(1)]; u, inv = np.unique(T, return_inverse=True)
        if not len(T): continue
        V, T, m = V[u], inv.reshape(-1, 3), m[u]
        for _ in range(sub): V, T, m = tri_split(V, T, m)
        N, _ = vnormals(V, T); g = sstep(.42, .92, m); lump = .62 + .55 * noise3(V * 9, seed % 997) + .30 * np.abs(noise3(V * 23, seed % 991 + 3)); P = V + N * (h * g * np.clip(lump, .15, 1.6) - .012 * (1 - sstep(.34, .52, m)))[:, None]; T = T[(m[T] > .36).any(1)]; u, inv = np.unique(T, return_inverse=True); P, T, g = P[u], inv.reshape(-1, 3), g[u]
        N, f = vnormals(P, T); a = np.abs(f).argmax(1); q3 = P[T]; UV = np.where((a == 0)[:, None, None], q3[..., [1, 2]], np.where((a == 1)[:, None, None], q3[..., [0, 2]], q3[..., [0, 1]])) / TILE_M[mat]; add_tris(b, P, T, UV, np.stack([np.full(len(P), wet), .3 + 0 * g, np.clip(.75 - .7 * g, 0, 1), .42 + .25 * noise3(P * 2.3, 5)], 1), mat)

def strand(b, P, r0, seed, mat=None, wet=.5, r1=None, seg=5): tube(b, P, np.linspace(r0, r1 or r0 * .35, len(P)), mat or MOSS, seg, seed, caps=False, wet=wet, grime=.5)

def hairs(b, P, L, seed, mat=None, r=(.002, .005), wet=.5, sway=.10, out=(0, -.05)):
    """Fine hanging roots or weed from the points P."""
    g = np.random.default_rng(seed)
    for q, p in enumerate(P):
        d = g.uniform(.5, 1.) * L; a, c = g.normal(0, sway, 2) * d; Q = [(p[0] + a * t * t + .012 * math.sin(4 * t + q), p[1] + out[1] + c * t * t * .4, p[2] - d * t) for t in np.linspace(0, 1, 6)]
        if out[1] and G.FINS: Q[0] = (p[0] + .012 * math.sin(q), p[1] + .008, p[2] + .006)          # it grows out of the surface behind it and does not begin in the air
        strand(b, Q, g.uniform(*r), key_seed(seed, q), mat or TIMBER, wet)

def shards(b, body, P, move, lo, hi, vox, mats, matfn=None, gap=.02, disp=None, paint=None, bedz=None, seed=0, cut_mat=None, turn=None, wob=.03):
    """Break the solid `body` along the planes between the seed points P and shift every piece by move[i]; turn[i] = (axis, angle) about the seed point.
    New faces get the last material of mats. Returns the vertices of every piece."""
    P = np.asarray(P, float); out = []; cm = len(mats) - 1 if cut_mat is None else cut_mat
    for i, p in enumerate(P):
        near_ = [j for j in range(len(P)) if j != i]
        def cutf(x, y, z):
            e = None
            for j in near_: n = P[j] - p; L = np.linalg.norm(n); n = n / L; w = wob * np.sin(3.1 * (x * n[1] - y * n[0]) + 2.3 * z + i + j) * (1 if i < j else 1); w = wob * np.sin(2.7 * (x * (abs(n[1]) + .3) + y * (abs(n[0]) + .2)) + 2.3 * z + min(i, j) * 1.7 + max(i, j)) * (1 if i < j else -1); q = (x - (p[0] + P[j][0]) / 2) * n[0] + (y - (p[1] + P[j][1]) / 2) * n[1] + (z - (p[2] + P[j][2]) / 2) * n[2] + gap / 2 + w; e = q if e is None else np.maximum(e, q)
            return e
        n0 = len(b.V); solid(b, lambda X, Y, Z: np.maximum(body(X, Y, Z), cutf(X, Y, Z)), lo, hi, vox, mats, lambda c, n, cf=cutf: np.where(cf(c[:, 0], c[:, 1], c[:, 2]) > -vox * .9, cm, 0 if matfn is None else matfn(c, n)), bedz, disp, paint, seed=seed + i)
        V = b.V[n0]; R = np.eye(3) if turn is None or turn[i] is None else rot(*turn[i]) if isinstance(turn[i][0], str) else np.linalg.multi_dot([rot(*t) for t in turn[i]]) if len(turn[i]) > 1 else rot(*turn[i][0]); V = (V - p) @ R.T + p + np.asarray(move[i], float); b.V[n0] = V; out.append(V)
    return out

def hsolid(b, hz, lo, hi, vox, mats, matfn=None, paint=None, seed=0, disp=None, bedz=None, blur=2, fac=.75):
    """Ground with sheer steps: the height map hz(X, Y) meshed as a solid, so walls keep square faces and clean texture."""
    solid(b, lambda X, Y, Z: (Z - hz(*np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]))[:, :, None]) * fac, lo, hi, vox, mats, matfn, bedz, disp, paint, seed=seed, blur=blur); return b.V[-1]

# =====================================================================================
# FAMILY MODULES: the middle may change, both ends keep the profile of the first set
# =====================================================================================
CLIFF_CON = [("start", (0, .5, 0), (-1, 0, 0)), ("end", (8, .5, 0), (1, 0, 0)), ("cliff top", (4, 3, 6), (0, 1, 0))]
CLIFF_KW = dict(module=(8, 0, 0), tiles=("x",), sharp=80., grid=1.)
def cliff6(b, front=None, post=None, mats=(CLIFF, GRASS), mf=None, paint=None, front_cells=0, YB=CL_D, vox=.04, keep=None, topz=None, zmax=0., full=False):
    """ORRA-0121, 8 m, with a changed middle. front(x, z, f) returns the new face line; post(D, X, Y, Z) may add or cut rock; front_cells = extra grid cells towards -Y."""
    L = CL_L
    def fld(X, Y, Z):
        f = cliff_front(X[:, 0], Z[0], 121); F = (f if front is None else front(X[:, 0], Z[0], f))[:, None, :]; t = cliff_top(X, np.minimum(Y, CL_D), F); D = np.array(np.maximum((F - Y) * .8, Z - (t if topz is None else t + topz(X, Y)))); return D if post is None else post(D, X, Y, Z)
    gm = lambda c, n: ((n[:, 2] > .55) & (c[:, 2] > CL_H - .42)) | ((n[:, 2] > .86) & (pn(c, .8, 1218, 2, CL_L) > .06) & (c[:, 2] > 2.2)); lp = lay_paint(1216, CL_L)
    solid(b, fld, (-7 * vox, -.56 - front_cells * .04, -.44), (L + 7 * vox, YB, CL_H + .28 + zmax), vox, mats, (lambda c, n: np.where(gm(c, n), 1, 0)) if mf is None else (lambda c, n: mf(c, n, np.where(gm(c, n), 1, 0))), lambda V: cliff_bed(V[:, 0], V[:, 2]), lambda V, N: rough(V, CL_L), lp if paint is None else (lambda V, N, cav, C: paint(V, N, cav, lp(V, N, cav, C))), keep=keep or (None if full or YB <= CL_D else lambda c, n: (c[:, 1] < 3.06) | (c[:, 2] < 4.)), seed=121, hold=(0., L)); V = b.V[-1]
    end_sheets(b, fld, [(0., -1), (L, 1)], (-.56, -.44), (YB, CL_H + .2), CLIFF); e = .004 * (YB > CL_D and G.FINS); prism(b, rect(e, L - e, -.44, CL_H - .02), frame((L, YB - .01, 0), (0, 1, 0)), .01, CLIFF, back=False)          # e: its narrow sides stay behind the end sheets
    if YB > CL_D and not full and keep is None and G.FINS: cave_lid(b, YB - .01)
    return V

def foot_blocks(b, seed, n, xs, y0=-.30, s=(.16, .5), mat=CLIFF, moss=.35, wet=.15, dy=.4, first=(), sink=.22):
    r = np.random.default_rng(seed)
    for q in range(n):
        z = first[q][2] if q < len(first) else r.uniform(*s); x = first[q][0] if q < len(first) else r.uniform(*xs[q % len(xs)]); y = first[q][1] if q < len(first) else y0 - r.uniform(0, dy) - z * .3
        rock(b, (x, y, -.02), (z, z * r.uniform(.6, .85), z * r.uniform(.4, .62)), key_seed(seed, q), mat, planes=6, tilt=.22, moss=moss, wet=wet, bevel=.045, edge=max(.10, z * .16), sink=sink)
        if moss > .55 and z > .2: moss_mat(b, len(b.V) - 1, lambda c, n: n[:, 2] + .6 * pn(c, 2., seed % 997, 2) > .6, .03 + .02 * z, key_seed(seed, "m", q), wet, 2)

def rb_front(x, z):
    """Bank line of ORRA-0126 (period 6 m)."""
    per = RB_L; x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); lt = .015 + .19 * sstep(-.35, .55, np.sin(2 * np.pi * x / per - .5) + .8 * pn2(x, 0 * x, .7, 12620, 2, per)); lz = .80 + .17 * np.sin(2 * np.pi * x / per + 1.2) + .10 * pn2(x, 0 * x, .5, 1263, 1, per); S = np.exp(-((x % per - 1.75) / .72) ** 4)
    w = pn2(x, 0 * z, .34, 1261, 2, per); s1 = np.sin(2 * np.pi * x / per + 2.6); fl = pn2(x, z * .10, 1.9, 1262, 2, per); f = .62 + .30 * w + .20 * s1 + .13 * np.maximum(z, 0) + .13 * np.abs(fl) * sstep(.9, 1.3, z) * sstep(2.1, 1.9, z) + .40 * (1 - .6 * S) * np.exp(-((z - .42) / .24) ** 2) * (1 + .8 * w) + .10 * sstep(.02, .10, lt) * np.exp(-((z - lz) / np.maximum(lt, .05)) ** 4)
    f = f + sstep(.08, .18, pn2(x, z, .55, 1264, 2, per)) * sstep(1., 1.2, z) * .16 + S * (.34 * sstep(.8, 1.5, z) + .22 * sstep(1.7, 2.3, z) - .25 * sstep(.9, .1, z)); lip = (.26 + .16 * w - .10 * s1) * (1 - .8 * S)
    return f - lip * sstep(2.02, 2.14, z + .06 * fl) - .25 * sstep(.22, -.05, z) + .045 * pn2(x, z, 2.2, 1265, 2, per) + .03 * pn2(x, z, 5., 12640, 2, per)

BANK_CON = [("start", (0, .6, 0), (-1, 0, 0)), ("end", (6, .6, 0), (1, 0, 0)), ("bank top", (3, 2.6, 2.4), (0, 1, 0))]
BANK_KW = dict(module=(6, 0, 0), tiles=("x",), sharp=80., grid=1.)
BANK_PIVOT = "start of the run (x = 0), z = 0 at the bank foot, face near y = 0.6, bank top z = 2.4 from about y = 1 to 2.6; foot strip reaches y = -1.4 at z = -0.3"
def bank6(b, seed, front=None, post=None, mats=(EARTH, GRASS, SILT), mf=None, paint=None, front_cells=0, toe=None, toe_mats=(SILT, SHINGLE), toe_mf=None, stones=240, vox=.04, topz=None, zmax=0.):
    """ORRA-0126, 6 m, with a changed middle, its foot strip included."""
    per = RB_L; top = 2.4; ztop = lambda x, y, f: top - .12 * np.exp(-np.maximum(y - f, 0) / .10) + .05 * pnoise_xy(x + 0 * y, y + 0 * x, per, 7, 1266) * sstep(2.6, 2.0, y)
    def fld(X, Y, Z): f = rb_front(X[:, 0], Z[0]); f = (f if front is None else front(X[:, 0], Z[0], f))[:, None, :]; t = ztop(X, Y, f); D = np.array(np.maximum((f - Y) * .85, Z - (t if topz is None else t + topz(X, Y)))); return D if post is None else post(D, X, Y, Z)
    gm = lambda c, n: np.select([(c[:, 2] > 2.02) & (n[:, 2] > .35), c[:, 2] < .46 + .10 * pn2(c[:, 0], 0 * c[:, 0], .8, 12641, 2, per)], [1, 2], 0)
    def pt(V, N, cav, C): z = V[:, 2]; C[:, 0] = np.clip(.95 - z * 1.1, .05, .9); C[:, 1] = .35 * sstep(.05, .4, pn(V, 1.4, 1267, 3, per)) * (z < 1.6) + .3 * (z > 2.1); C[:, 2] = np.clip(C[:, 2] + .35 * (z > 1.95) * (N[:, 2] < .4), 0, 1); return C if paint is None else paint(V, N, cav, C)
    solid(b, fld, (-7 * vox, -.24 - front_cells * .04, -.40), (per + 7 * vox, 2.6, top + .16 + zmax), vox, mats, gm if mf is None else (lambda c, n: mf(c, n, gm(c, n))), None, lambda V, N: .012 * pn(V, 5, 1268, 2, per) + .018 * np.abs(pn(V, 2.2, 1269, 2, per)), pt, seed=seed); V = b.V[-1]; end_sheets(b, fld, [(0., -1), (per, 1)], (-.24, -.40), (2.58, top + .12), EARTH); r = np.random.default_rng(seed + 5)
    t0 = lambda X, Y: -.30 + .34 * sstep(-1.35, .9, Y) + .035 * pnoise_xy(X, Y, per, 9, 12610, 3); tz = t0 if toe is None else lambda X, Y: t0(X, Y) + toe(X, Y)
    terrain(b, -.42, per + .42, -1.4, 1.2, .06, tz, toe_mats, toe_mf or (lambda c, n: pn(c, .9, 12611, 2, per) > .10), lambda V, N, cav, C: np.stack([np.clip(.8 - (V[:, 1] + .6) * .3, .3, 1), .15 * sstep(0, .4, pn(V, 1, 12612, 2, per)), .4 + .3 * cav, .5 + 0 * cav], 1))
    if stones: x, y = r.uniform(.12, per - .12, stones), r.uniform(-1.3, .5, stones); P = np.c_[x, y, tz(x[:, None], y[:, None])[:, 0]]; sz = .014 + .055 * r.random(stones) ** 2; q = r.random(stones) < .45; pebbles(b, P[q], sz[q], seed + 1, LIME, wet=.7, grime=.8); pebbles(b, P[~q], sz[~q], seed + 2, BROCK, wet=.6, grime=.4)
    return V, tz
def bank_hulls(V, xs=None): per = RB_L; return cells_hulls(V, np.linspace(0, per, 5) if xs is None else xs, [-.4, 1.0, 2.4], 2.6, 10) + [[(x, y, z) for x in (0, per) for y, z in ((-1.4, -.45), (-1.4, -.28), (.9, .02), (.9, -.45))]]

TERR_CON = [("start", (0, 0, 0), (-1, 0, 0)), ("end", (8, 0, 0), (1, 0, 0)), ("upper grade", (4, 4, 2), (0, 1, 0))]
TERR_KW = dict(module=(8, 0, 0), tiles=("x",), sharp=80., grid=1.)
def terr8(b, seed, post=None, mats=(CLIFF, GRASS, EARTH), mf=None, paint=None, L=TE_L, ends=None, vox=.04, front_cells=0, rgh=.55, zmax=0.):
    """ORRA-0130: two 1 m risers; the middle may change."""
    fld = terrace_field if post is None else lambda X, Y, Z: post(np.array(np.broadcast_to(terrace_field(X, Y, Z), np.broadcast_shapes(X.shape, Y.shape, Z.shape))), X, Y, Z)
    solid(b, fld, (-7 * vox, -.12 - front_cells * .04, -.40), (L + 7 * vox, 4., 2.2 + zmax), vox, mats, terrace_mats if mf is None else (lambda c, n: mf(c, n, terrace_mats(c, n))), lambda V: V[:, 2] + 1.25, lambda V, N: rough(V, TE_L, rgh, 1309), terrace_paint if paint is None else (lambda V, N, cav, C: paint(V, N, cav, terrace_paint(V, N, cav, C))), seed=130); V = b.V[-1]
    end_sheets(b, fld, ends or [(0., -1), (L, 1)], (-.12, -.40), (3.98, 2.16), EARTH); return V
def terr_hulls(xs): return [h for a, c in zip(xs[:-1], xs[1:]) for h in (box_hull(a, c, .55, 4., -.4, .98), box_hull(a, c, 2.62, 4., .9, 2.))]

def gully_topz(x): return 1.05 + 2.35 * sstep(.2, 5.8, x)
GRL = ((.75, .20), (1.65, .30), (2.5, .22), (3.35, .38), (4.35, .28), (5.2, .36))
def gully_front(x, z):
    """Face of ORRA-0138."""
    x, z = np.broadcast_arrays(np.asarray(x, float), np.asarray(z, float)); T = gully_topz(x); q = np.clip(z / T, -.2, 1.1); f = .30 + .50 * np.maximum(z, 0) + .10 * pn2(x, z, .7, 1381, 2)
    for k, (xr, dp) in enumerate(GRL): c = xr + .16 * np.sin(z * 2.2 + k * 2) + .06 * pn2(x, z, 1.4, 1382, 1); wd = .20 + .26 * (1 - q); f = f + dp * np.clip(1 - np.abs(x - c) / wd, 0, 1) ** 1.2 * sstep(1.02, .72, q) * sstep(-.1, .30, q); f = f - .16 * dp * np.exp(-((np.abs(x - c) - wd) / .10) ** 2)
    rk = sstep(.62, .48, q + .08 * pn2(x, z, .8, 1383, 2)); return f - .85 * bed_relief(x, z + .10, 138, None, amp=.26, fallen=.12, sp=(2., 4.5)) * rk - .10 * sstep(.86, .95, q)

GULLY_CON = [("low end, wall 1.05 m", (0, .5, 0), (-1, 0, 0)), ("high end, wall 3.4 m", (6, .5, 0), (1, 0, 0)), ("top", (3, 4, 2.2), (0, 1, 0))]
GULLY_KW = dict(module=(6, 0, 0), tiles=(), sharp=80., grid=1.)
def gully6(b, seed, front=None, post=None, mats=(CLIFF, EARTH, GRASS), mf=None, paint=None, front_cells=0, fan=None, fan_mats=(EARTH, GRAVEL), stones=200, vox=.042, wet=0.):
    """ORRA-0138: wall that grows from 1.05 to 3.4 m, foot strip included."""
    L = 6.
    def fld(X, Y, Z): f = gully_front(X[:, 0], Z[0]); f = (f if front is None else front(X[:, 0], Z[0], f))[:, None, :]; T = gully_topz(X) + .05 * pnoise_xy(X + 0 * Y, Y + 0 * X, 8., 9, 1384) - .16 * np.exp(-np.maximum(Y - f, 0) / .16); D = np.array(np.maximum((f - Y) * .75, Z - T)); return D if post is None else post(D, X, Y, Z)
    qq = lambda c: c[:, 2] / gully_topz(c[:, 0]) + .08 * pn2(c[:, 0], c[:, 2], .8, 1383, 2); gm = lambda c, n: np.select([(c[:, 2] > gully_topz(c[:, 0]) - .30) & (n[:, 2] > .55), qq(c) > .55], [2, 1], 0)
    def pt(V, N, cav, C): C[:, 0] = np.clip(.35 - .12 * V[:, 2], 0, 1) + .35 * np.clip(cav, 0, 1); C[:, 1] = np.clip(N[:, 2], 0, 1) * .4 * sstep(-.1, .4, pn(V, 1.2, 1385, 3)); return C if paint is None else paint(V, N, cav, C)
    solid(b, fld, (-7 * vox, -.42 - front_cells * vox, -.42), (L + 7 * vox, 4., 3.6), vox, mats, gm if mf is None else (lambda c, n: mf(c, n, gm(c, n))), lambda V: V[:, 2] + .10, lambda V, N: rough(V, None, .6, 1386), pt, seed=seed); V = b.V[-1]; end_sheets(b, fld, [(0., -1), (L, 1)], (-.42, -.42), (3.98, 3.56), EARTH); r = np.random.default_rng(seed + 5)
    f0 = lambda X, Y: -.10 + sum(.34 * dp / .3 * np.clip(1 - np.hypot(X - xr, (Y - .55) * .85) / (.75 + dp), 0, 1) for xr, dp in GRL) + .03 * pnoise_xy(X, Y, 8., 20, 1387, 2) - .2 * sstep(-.35, -.75, Y); fz = f0 if fan is None else lambda X, Y: f0(X, Y) + fan(X, Y)
    terrain(b, 0, L, -.8, 1.0, .06, fz, fan_mats, lambda c, n: pn(c, 1.2, 1388, 2) > .02, lambda V, N, cav, C: np.stack([.3 + wet + 0 * cav, 0 * cav, .4 + .3 * cav, .45 + 0 * cav], 1))
    if stones: k = r.integers(0, 6, stones); x = np.clip(np.array(GRL)[k, 0] + r.normal(0, .28, stones), .1, L - .1); y = r.uniform(-.6, .45, stones); pebbles(b, np.c_[x, y, fz(x[:, None], y[:, None])[:, 0]], r.uniform(.015, .065, stones), seed + 3, LIME, flat=(.6, .95), wet=.15 + wet)
    return V, fz
def gully_hulls(xs): return [[p for x in (a, c) for p in ((x, .25, -.4), (x, .35, .1), (x, .40 + .50 * gully_topz(x), gully_topz(x)), (x, 4., gully_topz(x)), (x, 4., -.4))] for a, c in zip(xs[:-1], xs[1:])]

SHELF_CON = [("start", (0, 2.5, -.4), (-1, 0, 0)), ("end", (8, 2.5, -.4), (1, 0, 0)), ("land", (4, 5, 0), (0, 1, 0))]
SHELF_KW = dict(module=(8, 0, 0), tiles=("x",), sharp=80., grid=1.)
FR = shelf_fronts(); JXS = ijoints(TS_L, .6, 2.4, np.random.default_rng(1373)); JWS, JDS = np.random.default_rng(1374).uniform(.018, .055, len(JXS)), np.random.default_rng(1375).uniform(.04, .15, len(JXS))
def bench_line(k, X, Y):
    """Front line of bench k of ORRA-0137."""
    w, w2 = pnoise_xy(X, Y, TS_L, 10, 1371, 3), pnoise_xy(X, Y, TS_L, 26, 1372, 2); yb, top, J, o, yaw = FR[k]; c = X % TS_L; i = np.searchsorted(J, c); n = len(J); a, bb = J[(i - 1) % n], J[i % n]; mid = ((c - a) % TS_L) - .5 * ((bb - a) % TS_L); return yb + o[i % n] + yaw[i % n] * mid + .10 * w + .05 * w2, top + .035 * (Y - yb - 1) + .030 * w + .012 * w2
def shelf_hz(X, Y, joints_=1.):
    w = pnoise_xy(X, Y, TS_L, 10, 1371, 3); w2 = pnoise_xy(X, Y, TS_L, 26, 1372, 2); Hh = np.full(X.shape, -1.35)
    for k in range(4): fr, t = bench_line(k, X, Y); Hh = np.where(Y > fr, np.maximum(Hh, t - .07 * np.exp(-np.maximum(Y - fr, 0) / .05)), Hh)
    c = (X + .22 * w) % TS_L; n = len(JXS); i = np.searchsorted(JXS, c); da, db = (c - JXS[(i - 1) % n]) % TS_L, (JXS[i % n] - c) % TS_L; k = np.where(da < db, (i - 1) % n, i % n); Hh = Hh - joints_ * JDS[k] * np.exp(-(np.minimum(da, db) / JWS[k]) ** 2) * sstep(-.22, .0, pnoise_xy(X, Y, TS_L, 6, 1373, 2))
    for q, (y0, am, ph) in enumerate(((.55, .55, .4), (1.9, .35, 2.2), (3.1, .50, 4.))): d = np.abs(Y - y0 - am * np.sin(2 * np.pi * X / TS_L + ph) - .16 * w - .05 * w2); Hh = Hh - joints_ * .07 * np.exp(-(d / .035) ** 2) * sstep(-.05, .15, pnoise_xy(X, Y, TS_L, 4, 1374 + q, 2))
    return Hh + .035 * pnoise_xy(X, Y, TS_L, 14, 1378, 2) - .028 * sstep(.0, .25, pnoise_xy(X, Y, TS_L, 36, 1379, 2)) * sstep(3.6, 2.2, Y)
def shelf8(b, seed, change=None, post=None, mats=(CLIFF, LIME), mf=None, paint=None, vox=.04):
    """ORRA-0137: four benches; change(H, X, Y) edits the height map, post edits the solid."""
    def hz(X, Y): H = shelf_hz(X, Y); H = H if change is None else change(H, X, Y); return np.where(Y > 4.55, H + (0. - H) * sstep(4.55, 5., Y), H)
    def fld(X, Y, Z): D = np.array((Z - hz(*np.broadcast_arrays(X[:, :, 0], Y[:, :, 0]))[:, :, None]) * .75); return D if post is None else post(D, X, Y, Z)
    def pt(V, N, cav, C): n = pn(V, 1.2, 1375, 3, TS_L); low = sstep(-.10, -.75, V[:, 2]); C[:, 0] = np.clip(.34 + .55 * low + .3 * np.clip(cav, 0, 1), 0, 1); C[:, 1] = np.clip(low * .55 * (.7 + 1.6 * n) * np.clip(N[:, 2] + .3, 0, 1), 0, .8); C[:, 3] = .30 + .3 * (1 - low); return C if paint is None else paint(V, N, cav, C)
    gm = lambda c, n: np.where(n[:, 2] > .70, 1, 0); solid(b, lambda X, Y, Z: np.maximum(fld(X, Y, Z), -.005 - Y), (-7 * vox, -.04, -1.36), (TS_L + 7 * vox, 5., .32), vox, mats, gm if mf is None else (lambda c, n: mf(c, n, gm(c, n))), lambda V: V[:, 2] + 1.6, lambda V, N: .010 * pn(V, 6, 1376, 2, TS_L) + .014 * pn(V, 2, 1377, 2, TS_L), pt, seed=137, blur=2); V = b.V[-1]; end_sheets(b, fld, [(0., -1), (TS_L, 1)], (-.04, -1.34), (4.98, .28), CLIFF); return V, hz
def shelf_hulls(xs=(0, 8)): return [box_hull(a, c, max(yb, 0), 5. if k == 3 else FR[k + 1][0] + .45, -1.35, top + .02) for a, c in zip(xs[:-1], xs[1:]) for k, (yb, top, *_) in enumerate(FR)]

SHING_CON = [("start", (0, 2, 0), (-1, 0, 0)), ("end", (8, 2, 0), (1, 0, 0))]
SHING_KW = dict(module=(8, 0, 0), tiles=("x",), sharp=60., grid=1.)
def shingle_hz(X, Y):
    """Height of ORRA-0133: toe, two berms, storm crest, steeper landward side."""
    cusp = .28 * np.sin(2 * np.pi * X * 2 / SB_L) + .15 * pnoise_xy(X, Y, SB_L, 6, 1331, 2); y = Y - cusp * sstep(0, .8, Y) * sstep(4., 3.2, Y); crest = .74 + .07 * pnoise_xy(X, 0 * Y, SB_L, 5, 1332, 2); berm = .05 * np.exp(-((y - .95) / .10) ** 2) + .04 * np.exp(-((y - 1.55) / .12) ** 2); up = sstep(-.1, 2.55, y) ** .9; dn = 1 - .985 * sstep(2.45, 3.95, y); return (crest * np.minimum(up, dn) + berm + .022 * pnoise_xy(X, Y, SB_L, 30, 1333, 2)) * sstep(0, .35, Y) * sstep(4., 3.7, Y)
def shingle_stones(b, seed, hz, n=2400, y1=3.75, ok=None, k=1., wet0=.95):
    r = np.random.default_rng(seed); y = r.beta(1.6, 1.5, n) * y1 + .1; x = r.uniform(0, SB_L, n)
    if ok is not None: m = ok(x, y); x, y = x[m], y[m]; n = len(x)
    g = np.interp(y, [0, .8, 1.6, 2.6, 4], [.022, .030, .042, .060, .040]) * k; s = np.minimum(g * np.exp(r.normal(0, .38, n)), .15); z = hz(x[:, None], y[:, None])[:, 0]; dk = r.random(n) < .24; wet = np.clip(wet0 - y * .75, 0, .9); pebbles(b, np.c_[x, y, z][~dk], s[~dk], seed, LIME, wet=wet[~dk], grime=.25, per=SB_L); pebbles(b, np.c_[x, y, z][dk], s[dk], seed + 1, BROCK, wet=wet[dk], grime=.25, per=SB_L)
def shingle_hulls(xs): return [[(x, y, z) for x in (a, c) for y, z in ((0, -.2), (0, 0), (1.2, .42), (2.4, .74), (2.9, .66), (4., 0), (4., -.2))] for a, c in zip(xs[:-1], xs[1:])]

def flake(b, P, yaw, l, w, R, t, mat, seed):
    """Thin plate of dried mud, l x w, curled up to a bow of radius R; lies at P."""
    r = np.random.default_rng(seed); nu, nv = 9, 5; u = np.linspace(-.5, .5, nu)[:, None] + 0 * np.zeros((1, nv)); v = 0 * u + np.linspace(-.5, .5, nv)[None]; out_ = 1 + .10 * np.sin(5 * np.arctan2(v, u) + r.uniform(0, 6)); a = u * l * out_ / R; T = np.stack([np.sin(a) * R, v * w * out_ * (1 - .5 * u * u), (1 - np.cos(a)) * R + t], -1); n = np.stack([-np.sin(a), 0 * a, np.cos(a)], -1); B = T - n * t; c, s = math.cos(yaw), math.sin(yaw); V = np.concatenate([T.reshape(-1, 3), B.reshape(-1, 3)]) @ np.array([[c, s, 0], [-s, c, 0], [0, 0, 1.]]) + P; I = np.arange(nu * nv).reshape(nu, nv); k = nu * nv
    q = lambda I: np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); ring = np.r_[I[:, 0], I[-1, 1:], I[-2::-1, -1], I[0, -2:0:-1]]; nx_ = np.roll(ring, -1); F = np.concatenate([q(I), q(I)[:, ::-1] + k, np.stack([ring, ring + k, nx_ + k, nx_], 1)]); b.add(V, F, V[F][..., :2] / TILE_M[mat], np.tile([.03, 0, .25, r.uniform(.5, .9)], (2 * k, 1)), mat)

def pworley(X, Y, L, n, seed):
    """Tileable cell pattern on an L x L square: (distance to border, cell index) for n x n jittered seeds."""
    r = np.random.default_rng(seed); J = r.uniform(.14, .86, (n, n, 2)); p, q = (X % L) * n / L, (Y % L) * n / L; i, j = np.floor(p).astype(int), np.floor(q).astype(int); d1, d2, I = np.full(X.shape, 9.), np.full(X.shape, 9.), np.zeros(X.shape, int)
    for a in (-1, 0, 1):
        for c in (-1, 0, 1): ii, jj = (i + a) % n, (j + c) % n; d = np.hypot(i + a + J[ii, jj, 0] - p, j + c + J[ii, jj, 1] - q); m = d < d1; d2 = np.where(m, d1, np.minimum(d2, d)); I = np.where(m, ii * n + jj, I); d1 = np.where(m, d, d1)
    return (d2 - d1) / 2 * L / n, I

def curtain(b, xs, P, vmap, dv=0., mat=RIDGE, green=1.):
    """Backdrop sheet: P (nx, m, 3) points, x along the coast; V of the texture = height or way up the slope."""
    nx, m = P.shape[:2]; V = P.reshape(-1, 3); I = np.arange(len(V)).reshape(nx, m); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); N, _ = vnormals(V, F); UV = np.stack([np.repeat(xs, m), vmap(P).ravel() + dv], 1) / TILE_M[RIDGE]; C = np.stack([np.clip(.5 - V[:, 2] * .2, 0, .6), np.clip((N[:, 2] - .55) * 1.8 * green, 0, .9), np.clip(.45 - N[:, 2] * .4, 0, 1), np.full(len(V), .4)], 1); b.add(V, F, UV[F], C, mat)
def climb(P): return np.concatenate([np.zeros((P.shape[0], 1)), np.cumsum(np.linalg.norm(np.diff(P[..., 1:], axis=1), axis=2), 1)], 1)
FAR = dict(hulls=[], sharp=60., grid=10., module=None, lod="No Nanite needed; one LOD, cull never, no collision, cast shadow off")
