"""Shared parts of the way set: calm setts of Batch_006, masonry of Batch_001, iron, joinery and plants of the later sets, big pipe of Batch_023."""
import copy
from civ_base import *
import orra_core as core, roads_v1 as R1
from roads_v1 import arch_ring, barrel as vault, coping, curb_stones, lay_slabs, moss_pads, scatter_pebbles, slab_layout, tangent_clip, gravel_z
R1.block = block
CAT = "Roads, pathways and circulation"
WV = dict(az=-122, eye=1.7, fill=.78)
def tex_sett(out, n=1024):
    lo, mid, fine = fbm(n, 3, 3, 5, 611), fbm(n, 12, 12, 6, 612, .56), fbm(n, 150, 150, 2, 613); hi = fbm(n, 44, 44, 4, 614, .6)
    F1, _, I = worley(n, 120, 615); wx, wy = fbm(n, 60, 60, 3, 616) * .008, fbm(n, 60, 60, 3, 617) * .008; pit = sstep(.32, .10, warp(F1, wx, wy)) * (warp(I, wx, wy) > .84)
    H = lo * .9 + mid * 1.3 + hi * .7 + fine * .25 - pit * .6; t = np.clip(.5 + .40 * lo + .34 * mid + .22 * hi, 0, 1)
    rgb = ramp(t, [(0, (.360, .356, .343)), (.5, (.418, .412, .394)), (1, (.480, .472, .448))]) * (1 + fine * .07)[..., None]
    rgb = mix(rgb, col(.40, .365, .315), sstep(.15, .7, fbm(n, 5, 5, 4, 618)) * .22); rgb = mix(rgb, col(.31, .30, .28), pit * .35)
    finish(out, "SettCalm", 1.0, rgb, H, .74 + .07 * mid + .05 * pit)

def tex_joint(out, n=1024):
    lo, fine = fbm(n, 4, 4, 6, 621), fbm(n, 180, 180, 2, 622); H = lo * 4; ID = np.zeros((n, n), np.float32) - 1; H, ID = pebble_layer(n, 9000, 1.4, 4, 623, H, ID, .35); s = ID >= 0
    dust = ramp(np.clip(.5 + .5 * lo + .3 * fine, 0, 1), [(0, (.300, .291, .270)), (1, (.364, .353, .328))]); peb = ramp(np.clip(ID, 0, 1), [(0, (.315, .307, .286)), (1, (.400, .389, .362))])
    rgb = np.where(s[..., None], peb, dust); rgb = mix(rgb, col(.265, .285, .185), sstep(.05, .45, fbm(n, 5, 5, 5, 624)) * .45)
    finish(out, "JointCalm", 1.0, rgb, H * 1000 / n * .6 + fine * .25, np.where(s, .84, .93), ao_k=.7)

SETT, JOINT = register_material("M_BM_SettCalm", 1., tex_sett), register_material("M_BM_JointCalm", 1., tex_joint)

def sett(b, poly, h, mat, sid, n=12, rr=.013, dome=.003, amp=.0018, moss=.15, wet=.08, tilt=.012, depth=.034, corner=.016):
    """Light paving stone: worn top, rounded shoulder, sides down into the joint; about 7 n triangles."""
    r = np.random.default_rng(sid); per = np.hypot(*(np.roll(poly, -1, 0) - poly).T).sum(); q = smooth_outline(poly, corner, per / n, 8); N = len(q); c = poly_centroid(poly); d = q - c; R = np.hypot(*d.T); e = d / R[:, None]; off = r.uniform(-50, 50, 3)
    R = R * (1 + .018 * noise3(np.c_[e * 1.6, 0 * R] + off, 3)); rr = min(rr, R.min() * .5); tx, ty = r.uniform(-tilt, tilt, 2)
    rings = [(R, -depth, R + depth, 1.), (R, -rr, R + .6 * rr, .8), (R - .32 * rr, -.28 * rr, R - .1 * rr, .35), (R - rr, 0., R - rr, .08)]
    V = np.vstack([np.c_[c + e * rad[:, None], np.full(N, z)] for rad, z, _, _ in rings] + [[[*c, dome]]]); L = np.vstack([e * l[:, None] for _, _, l, _ in rings] + [[[0, 0]]]); cav = np.r_[np.repeat([q_[3] for q_ in rings], N), .03]; Vn = V - [*c, 0]
    nz = noise3(Vn * 17 + off, 1) + .4 * noise3(Vn * 41 + off, 2); V[:, 2] += nz * amp * (V[:, 2] > -rr * .9) + (Vn[:, 0] * tx + Vn[:, 1] * ty) + h; I = np.arange(4 * N).reshape(4, N); F = [np.stack([I[k], np.roll(I[k], -1), np.roll(I[k + 1], -1), I[k + 1]], 1) for k in range(3)] + [np.stack([I[3], np.roll(I[3], -1), np.full(N, 4 * N), np.full(N, -1)], 1)]; F = np.vstack(F)
    a = r.uniform(0, 6.283); uv = (L @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])) / TILE_M[mat] + r.random(2)
    C = np.stack([np.full(len(V), wet), np.clip(moss * (.25 + cav) + .2 * moss * noise3(Vn * 14 + off, 7), 0, 1), np.clip(cav * .75 + .08 * noise3(Vn * 9 + off, 8), 0, 1), np.full(len(V), r.random())], 1); b.add(V, F, uv[np.where(F >= 0, F, 0)], np.clip(C, 0, 1), mat)

def even(b, k=.35, grime=.8):
    """Narrow the per-stone brightness spread around its middle and soften cavity dirt."""
    return b.paint(lambda V, C: np.c_[C[:, :2], C[:, 2] * grime, .5 + (C[:, 3] - .5) * k])

def groove_rail(b, P, inner, seed, i=0, cut=None, lipcut=None, base=True):
    """Street rail along the ground points P (middle of the head, z = 0): worn head, groove on the inner side (+1 = left of the direction), guard lip, foot. cut / lipcut (m,) booleans take out the head or the lip."""
    P = A(P, float); T_ = nrm_rows(np.gradient(P, axis=0, edge_order=2)); N = np.cross(Z, T_) * inner; keep = np.ones(len(P), bool) if cut is None else ~A(cut, bool); kl = np.ones(len(P), bool) if lipcut is None else ~A(lipcut, bool); e = .0006 * i
    def runs(m, step=6):
        k = np.flatnonzero(m); out = []
        if len(k):
            for r in np.split(k, np.flatnonzero(np.diff(k) > 1) + 1):
                if len(r) > 3: z = np.unique(np.r_[r[::step], r[-1]]); z = z if len(z) > 2 else np.array([r[0], r[len(r) // 2], r[-1]]); out.append(z)
        return out
    for q in runs(keep): sweep(b, P[q] - Z * (.028 + e), N[q], Z, .050, .056, RAILI, key_seed(seed, "h", int(q[0])), 8, 5., .6); sweep(b, P[q] - Z * (.0012 + e), N[q], Z, .040, .0040, STEELW, key_seed(seed, "s", int(q[0])), 6, 6., .1)
    for q in runs(kl): sweep(b, P[q] + N[q] * .0665 - Z * (.0275 + e), N[q], Z, .013, .049, RAILI, key_seed(seed, "l", int(q[0])), 6, 5., .7)
    if base: q = runs(np.ones(len(P), bool), 12)[0]; sweep(b, P[q] + N[q] * .022 - Z * (.0520 + e), N[q], Z, .124, .016, RAILI, key_seed(seed, "b"), 6, 6., .9); sweep(b, P[q] + N[q] * .022 - Z * (.108 + e), N[q], Z, .122, .096, GRIT, key_seed(seed, "g"), 6, 8., .8)
    return b

def bez(P, n=12): P = A(P, float); t = np.linspace(0, 1, n)[:, None]; m = len(P) - 1; return sum(math.comb(m, k) * (1 - t) ** (m - k) * t ** k * P[k] for k in range(m + 1))
def side_face(b, L, y, s, top, seed, z0=-.25, h=.17, lo=.26, hi=.52, x0=0., **k):
    """Stone facing on the side of a flight: courses up to the line top(x)."""
    us = -1 if s > 0 else 1; n = int(math.ceil((max(top(q) for q in np.linspace(x0 + .03, x0 + L - .03, 40)) - z0) / h)); st = [(min(us * a, us * c), max(us * a, us * c), q0, q1, i) for a, c, q0, q1, i in courses(L, [h] * n, lo, hi, seed, 0, z0, False, x0)]
    def clip(p): x = float(np.clip(us * poly_centroid(p)[0], x0 + .03, x0 + L - .03)); sl = (top(x + .02) - top(x - .02)) / .04; return clip_poly(p, (-us * sl, 1.), top(x) - sl * x)
    wall_face(b, frame((0, s * y, 0), (0, s, 0)), st, clip=clip, **{**dict(depth=.14, moss=.45, rr=.018, dome=.012, spacing=.06, min_area=.006), **k})
def brace(b, P, w, h, mat, seed, k=8, power=6., grime=.5):
    """Curved bracket in a plane across X; the thickness follows the curve."""
    q = bez(P, 9) if len(P) < 6 else A(P, float); return sweep(b, q, X, nrm_rows(np.cross(X, np.gradient(q, axis=0, edge_order=2))), w, h, mat, seed, k, power, grime)
def run_con(L, z1=0., *more): return [("start", (0, 0, 0), (-1, 0, 0)), ("end", (L, 0, z1), (1, 0, 0))] + list(more)
def ccw(p): p = A(p, float); return p if poly_area(p) > 0 else p[::-1]
def same_start(p): p = p[np.hypot(*(p - np.roll(p, 1, 0)).T) > 1e-5]; return np.roll(p, -int(np.argmax(np.round((p - poly_centroid(p)) @ np.array([.8, .37]), 6))), 0)
def cells(b, L, y0, y1, pitch, seed, zf, mat=None, wetf=None, joint=(.0025, .005), n=11, moss=.12, skip=None):
    """Random cobbles on the strip y0..y1 between x = 0 and L; stones on both ends match up from piece to piece. L >= strip half width x 2 around y = 0."""
    done = {}
    for poly, i in periodic_cells(L, pitch, seed, relax=1):
        q = clip_poly(poly, (0, 1), y1); q = clip_poly(q, (0, -1), -y0) if q is not None else None
        r = np.random.default_rng(key_seed(seed, i)); q = inset_poly(q, r.uniform(*joint)) if q is not None and len(q) > 2 else None
        if q is None or poly_area(q) < .0022: continue
        c = poly_centroid(q)
        if skip is not None and skip(c[0] + L / 2, c[1]): continue
        twin = next((t for t in done.get(i, ()) if abs(t[0][1] - c[1]) < 1e-6), None)
        if twin is not None: b.merge(copy.deepcopy(twin[1]).xform(np.eye(3), (c[0] - twin[0][0], 0, 0))); continue                    # the same stone at the other end: an exact copy
        g = PBuf(); done.setdefault(i, []).append((c, g)); h = float(zf(c[0] % L, c[1])) + r.uniform(-.004, .003); sett(g, same_start(q) + (L / 2, 0), h, mat or SETT, key_seed(seed, i, "s"), n=n, rr=r.uniform(.010, .016), dome=r.uniform(.001, .004), moss=.36 if r.random() < .2 else moss, wet=.10 if wetf is None else float(wetf(c[0], c[1])), corner=.020, tilt=.03); b.merge(copy.deepcopy(g))
def setts(b, x0, x1, n, y0, y1, zf, seed, lo=.15, hi=.235, mat=None, wetf=None, skip=None, k=11, moss=.10):
    """n straight courses across the strip y0..y1 on the height function zf(x, y); no stone crosses a course end."""
    w = (x1 - x0) / n
    for i in range(n):
        y = y0
        for j, l in enumerate(split_len(y1 - y0, lo, hi, np.random.default_rng(key_seed(seed, "row", i)))):
            sid = key_seed(seed, i, j); r = np.random.default_rng(sid); p = inset_poly(rect(x0 + i * w, x0 + (i + 1) * w, y, y + l), r.uniform(.0025, .0050)); cx, cy = poly_centroid(p); y += l
            if skip is not None and skip(cx, cy): continue
            g = PBuf(); sett(g, p - (cx, cy), 0., mat or SETT, sid, n=k, moss=.34 if r.random() < .18 else moss, wet=.10 if wetf is None else float(wetf(cx, cy))); e = .02; sx, sy = (zf(cx + e, cy) - zf(cx - e, cy)) / 2 / e, (zf(cx, cy + e) - zf(cx, cy - e)) / 2 / e; h = float(zf(cx, cy)) + r.uniform(-.0025, .0025)
            b.merge(g.deform(lambda V: np.c_[V[:, 0] + cx, V[:, 1] + cy, V[:, 2] + h + V[:, 0] * sx + V[:, 1] * sy]))
def bedz(b, x0, x1, y0, y1, zf, step=.125, mat=None, skirt=.20, wet=.12, d=.014): field(b, x0, x1, y0, y1, step, lambda X_, Y_: zf(X_, Y_) - d, mat or JOINT, lambda X_, Y_, Z_: np.stack([0 * X_ + wet, 0 * X_ + .40, 0 * X_ + .35, 0 * X_ + .5], -1), skirt=skirt)
def longstones(b, L, y0, y1, zf, seed, lo=.32, hi=.60, mat=LIME, var=0, wet=.1, moss=.2, dome=-.002, n=14, x0=0., depth=.034):
    """One course of long stones along X, matching from piece to piece."""
    for a, c, _, _, sid in courses(L, [1.], lo, hi, seed, var, 0, True, x0):
        r = np.random.default_rng(sid); p = inset_poly(rect(a, c, y0, y1), r.uniform(.003, .005)); q = poly_centroid(p); sett(b, p, float(zf((q[0] - x0) % L + x0, q[1])) + r.uniform(-.003, .003), mat, sid, n=n, rr=.016, dome=dome, amp=.003, moss=moss, wet=wet, tilt=.004, corner=.020, depth=depth)
def tufts(b, P, seed, H=(.10, .26), cells_=("grass_coast", "grass_river", "grass_dry"), n=(9, 17), R=.05):
    g = np.random.default_rng(seed)
    for k, p in enumerate(P): at(b, p, tuft, key_seed(seed, k), int(g.integers(*n)), R * g.uniform(.6, 1.3), g.uniform(*H), cells_[int(g.integers(len(cells_)))], .006, .55)
def bent(R, side=1):
    """Maps a straight run along X onto an arc that turns left (+1) or right (-1); y = 0 keeps the radius R."""
    def f(V): t = V[:, 0] / R; rad = R - side * V[:, 1]; return np.c_[rad * np.sin(t), side * (R - rad * np.cos(t)), V[:, 2]]
    return f
def walls(b, L, hs, lo, hi, seed, z0, T, depth=.20, batter=0., back=True, core=True, **k):
    """Masonry on the front (y = 0, facing -Y) and the back (y = T) of a run along X that matches from piece to piece."""
    g = PBuf(); wall_face(g, frame((0, 0, 0), (0, -1, 0)), courses(L, hs, lo, hi, key_seed(seed, "f"), 0, z0), depth=depth, **k)
    if back: wall_face(g, frame((0, T, 0), (0, 1, 0)), courses(L, hs, lo, hi, key_seed(seed, "b"), 0, z0, True, -L), depth=depth, **k)
    H = sum(hs)
    if core: block(g, (L - .001, T - .11, H - .012), (L / 2, T / 2, z0 + H / 2), mat=GRIT, seed=1, r=.004, step=.5, amp=0., grime=.8)
    return b.merge(g.deform(lambda V: np.c_[V[:, 0], V[:, 1] + batter * V[:, 2], V[:, 2]]) if batter else g)
def ground_wet(b, z0=.30, k=.5): return b.paint(lambda V, C: C + np.stack([k * sstep(z0, z0 - .4, V[:, 2]), .35 * sstep(z0, z0 - .4, V[:, 2]), .25 * sstep(z0, z0 - .4, V[:, 2]), 0 * V[:, 0]], 1))
