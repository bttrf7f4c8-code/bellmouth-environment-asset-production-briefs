"""Bellmouth building parts: walls with real openings, joinery, stone trim, collision.
A wall frame is (O, R): u runs right along the wall seen from outside, v is up, w is outward. Metres."""
from orra_arch_materials import *
import orra_core as core

SUN = np.array([.62, -.55, .42]); SUN = SUN / np.linalg.norm(SUN)      # direction TOWARDS the fixed sun, building space
SHARP = 38.
I3 = np.eye(3)
def calm(buf, lo=.35, hi=.65): return buf.paint(lambda V, C: np.c_[C[:, :3], lo + (hi - lo) * C[:, 3]])     # small brightness spread from piece to piece

class Ctx:
    """Everything one building collects: render buffer, collision hulls, clear volumes and checks."""
    def __init__(s, seed=0, sun=SUN):
        s.b, s.hulls, s.clear, s.solids, s.log, s.seed, s.k = Buf(), [], [], [], {}, seed, 0; s.sun = np.asarray(sun, float) / np.linalg.norm(sun)
    def sd(s, *k): s.k += 1; return key_seed(s.seed, s.k, *k)
    def hull(s, fr, u0, u1, v0, v1, w0, w1):
        if u1 - u0 < .02 or v1 - v0 < .02 or w1 - w0 < .01: return
        O, R = fr; s.hulls.append([tuple(np.array(p) @ R.T + O) for p in box_hull(u0, u1, v0, v1, w0, w1)])
    def hbox(s, x0, x1, y0, y1, z0, z1): s.hulls.append(box_hull(x0, x1, y0, y1, z0, z1))
    def clear_box(s, name, fr, u0, u1, v0, v1, w0, w1):
        O, R = fr; p = np.array(box_hull(u0, u1, v0, v1, w0, w1)) @ R.T + O; s.clear.append((name, p.min(0).tolist(), p.max(0).tolist()))

def sunlit(ctx, fr): return float(np.clip(fr[1][:, 2] @ ctx.sun * 1.6, 0, 1))

# ---------------------------------------------------------------- light box: 12 tris (r=0) or 44 (chamfered)
def _box_template():
    S = np.array([(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], float); vid = lambda c, k: c * 3 + k; F, T = [], []
    pos = np.array([[(S[c, j] * (1. if j == k else .8)) for j in range(3)] for c in range(8) for k in range(3)])
    def add(ids, ax, sg, tri=False):
        p = pos[ids]; n = np.cross(p[1] - p[0], p[2] - p[0])
        if n @ p.mean(0) < 0: ids = ids[::-1]
        F.append(ids + ([-1] if tri else [])); T.append((ax, sg))
    for k in range(3):
        a, b = (k + 1) % 3, (k + 2) % 3
        for sg in (-1, 1):
            c = {(S[i, a], S[i, b]): i for i in range(8) if S[i, k] == sg}; add([vid(c[q], k) for q in ((-1, -1), (1, -1), (1, 1), (-1, 1))], k, sg)
    n6 = len(F)
    for k in range(3):
        for j in range(k + 1, 3):
            m = 3 - k - j
            for sk in (-1, 1):
                for sj in (-1, 1):
                    c = sorted([i for i in range(8) if S[i, k] == sk and S[i, j] == sj], key=lambda i: S[i, m]); q = (k, sk) if k != 0 else (j, sj)
                    add([vid(c[0], k), vid(c[1], k), vid(c[1], j), vid(c[0], j)], *q)
    for c in range(8): add([vid(c, 0), vid(c, 1), vid(c, 2)], 2, S[c, 2], True)
    return S, np.array(F), T, n6
_BS, _BF, _BT, _B6 = _box_template()
_BA = np.array([t[0] for t in _BT]); _BG = np.array([t[1] for t in _BT]); _B24, _B3 = np.arange(24), np.tile([0, 1, 2], 8)

def box(b, size, center=(0, 0, 0), R=I3, mat=TIMBER, seed=0, r=.006, jit=0., wet=0., moss=0., grime=.35, uv_off=None, shade=None):
    """Chamfered box, grain along local X. jit = random corner displacement. shade = fixed per-piece random (vertex alpha)."""
    rg = np.random.default_rng(seed); s = np.asarray(size, float); a = s / 2; r = min(r, a.min() * .6); T = TILE_M[mat]; o = rg.random(2) if uv_off is None else np.asarray(uv_off, float); C8 = _BS * (a - r)
    if jit: C8 = C8 + rg.uniform(-jit, jit, (8, 3))
    V = np.repeat(C8, 3, 0); V[_B24, _B3] += np.repeat(_BS, 3, 0)[_B24, _B3] * r
    F = _BF if r > 1e-6 else _BF[:_B6]; ax, sg = _BA[:len(F)][:, None], _BG[:len(F)][:, None]; P = V[np.where(F >= 0, F, 0)]; x, y, z = P[..., 0], P[..., 1], P[..., 2]
    u = np.where(ax == 0, y * sg + 3.1, x)
    v = np.where(ax == 2, np.where(sg > 0, y + a[1] + s[2], 2 * s[2] + s[1] + a[1] - y), np.where(ax == 1, np.where(sg < 0, z + a[2], s[2] + s[1] + a[2] - z), z + 1.7))
    c = np.array([wet, moss, grime * rg.uniform(.6, 1.3), rg.random() if shade is None else shade]); C = np.broadcast_to(np.clip(c, 0, 1), (24, 4)).copy(); C[:, 2] = np.clip(C[:, 2] + rg.uniform(-.12, .12, 24), 0, 1)
    if r <= 1e-6: used, inv = np.unique(F, return_inverse=True); V, C, F = V[used], C[used], inv.reshape(F.shape)
    return b.add(V @ np.asarray(R, float).T + np.asarray(center, float), F, np.stack([u, v], -1) / T + o, C, mat)

_G = dict(u=np.eye(3), v=np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1.]]), w=np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0.]]))
def bx(b, fr, u0, u1, v0, v1, w0, w1, mat=TIMBER, seed=0, grain="u", hewn=False, **k):
    """Box spanning extents in a wall frame, grain along u, v or w. hewn=True uses the rounded, noisy core block."""
    O, R = fr; e = np.array([u1 - u0, v1 - v0, w1 - w0]); c = np.array([(u0 + u1) / 2, (v0 + v1) / 2, (w0 + w1) / 2]); G = _G[grain]; sz = np.abs(G.T @ e); A = R @ G; P = R @ c + O
    if not hewn: return box(b, sz, P, A, mat, seed, **k)
    return hew(b, sz, P, A, mat, seed, **k)

def _hew_index():
    g = np.arange(64).reshape(4, 4, 4); F, ax, sg = [], [], []
    for k in range(3):
        for s_, i in ((-1, 0), (1, 3)):
            q = np.take(g, i, k); q = q if k != 1 else q.T                   # axes order (k+1, k+2)
            f = np.stack([q[:-1, :-1], q[1:, :-1], q[1:, 1:], q[:-1, 1:]], -1).reshape(-1, 4); F.append(f if s_ > 0 else f[:, ::-1]); ax += [k] * 9; sg += [s_] * 9
    F = np.vstack(F); u, inv = np.unique(F, return_inverse=True); return u, inv.reshape(F.shape), np.array(ax)[:, None], np.array(sg)[:, None]
_HU, _HF, _HA, _HS = _hew_index()
def hew(b, size, center=(0, 0, 0), R=I3, mat=LIME, seed=0, r=.014, amp=.004, chips=.010, wet=0., moss=0., grime=.5, **_):
    """Dressed stone block at 108 triangles: worn arrises, uneven faces, optional spalls. Same look as core.block at a third of the cost."""
    rg = np.random.default_rng(seed); a = np.asarray(size, float) / 2; r = min(r, a.min() * .5); T = TILE_M[mat]; o = rg.random(2); cs = [np.array([-h, -h + r, h - r, h]) for h in a]; i, j, k = np.unravel_index(_HU, (4, 4, 4)); P = np.stack([cs[0][i], cs[1][j], cs[2][k]], 1); Q = np.clip(P, -(a - r), a - r); d = P - Q; nr = d / np.maximum(np.linalg.norm(d, axis=1), 1e-9)[:, None]; V = Q + nr * r * 1.12
    off = rg.uniform(-50, 50, 3); V = V + nr * (noise3(V * 6 + off, 1) * amp)[:, None]; e = 1 - np.abs(nr).max(1); V = V - nr * (sstep(.10, .6, noise3(V * 9 + off, 5)) * np.clip(e * 2.4, 0, 1) * chips)[:, None]
    W = P[_HF]; x, y, z = W[..., 0], W[..., 1], W[..., 2]; sx, sy, sz = a * 2; u = np.where(_HA == 0, y * _HS + 3.1, x); v = np.where(_HA == 2, np.where(_HS > 0, y + sy / 2 + sz, 2 * sz + sy + sy / 2 - y), np.where(_HA == 1, np.where(_HS < 0, z + sz / 2, sz + sy + sz / 2 - z), z + 1.7))
    n = len(V); C = np.stack([np.full(n, wet), np.clip(moss * (.6 + .9 * noise3(V * 6 + off, 7)), 0, 1), np.clip(grime * (.35 + .7 * noise3(V * 5 + off, 8) + .5 * e), 0, 1), np.full(n, rg.random())], 1)
    return b.add(V @ np.asarray(R, float).T + np.asarray(center, float), _HF, np.stack([u, v], -1) / T + o, np.clip(C, 0, 1), mat)

def wedge(b, quad, fr, w1, depth, mat=LIME, seed=0, **k):
    """Worn stone with a four-cornered face (arch ring, splayed jamb), 108 triangles. quad = CCW outline in the (u, v) plane of fr."""
    q = np.asarray(quad, float); q = q if poly_area(q) > 0 else q[::-1]; e = np.linalg.norm(np.roll(q, -1, 0) - q, axis=1); q = np.roll(q, -1, 0) if e[1] + e[3] > e[0] + e[2] else q; W, H = (np.linalg.norm(q[1] - q[0]) + np.linalg.norm(q[2] - q[3])) / 2, (np.linalg.norm(q[3] - q[0]) + np.linalg.norm(q[2] - q[1])) / 2; t = Buf(); hew(t, (W, H, depth), mat=mat, seed=seed, **k); O, R = fr
    def fit(V): a, c = V[:, :1] / W + .5, V[:, 1:2] / H + .5; p = (q[0] * (1 - a) + q[1] * a) * (1 - c) + (q[3] * (1 - a) + q[2] * a) * c; return np.c_[p, V[:, 2] + w1 - depth / 2] @ R.T + O
    return b.merge(t.deform(fit))

def strut(b, p0, p1, w, h, mat=TIMBER, seed=0, up=(0, 0, 1), **k):
    """Straight member from p0 to p1, w sideways and h towards `up`."""
    p0, p1 = np.asarray(p0, float), np.asarray(p1, float); d = p1 - p0; L = np.linalg.norm(d); x = d / L
    if abs(x @ np.asarray(up, float)) > .999: up = (0, 1, 0)
    y = np.cross(up, x); y /= np.linalg.norm(y); return box(b, (L, w, h), (p0 + p1) / 2, np.stack([x, y, np.cross(x, y)], 1), mat, seed, **k)

def rfr(fr, u, v, w, th=0., mirror=False):
    """Frame hinged about a vertical axis at (u,v,w): th = 0 closed, +90 deg = swung outwards. mirror = right-hand leaf."""
    O, R = fr; c, s = math.cos(th), math.sin(th); U = np.array([-c if mirror else c, 0, s]); W = np.cross(U, (0, 1, 0))
    return R @ np.array([u, v, w]) + O, R @ np.stack([U, (0, 1, 0), W], 1)

# ---------------------------------------------------------------- wall surfaces
def damp(ctx, fr, z_ground=0., z_eave=99., k=1.):
    """Exposure-driven wear: damp and moss climb from the ground on shaded faces, salt/grime streaks elsewhere."""
    sh = 1 - sunlit(ctx, fr); sd = key_seed(ctx.seed, "damp") % 9999
    def fn(P):
        z = P[:, 2] - z_ground; n = fbm3(P * (1.1, 1.1, .8) + 7.7, sd, 3); st = noise3(P * (4.2, 4.2, .35) + 3.3, sd + 1)
        w = sstep(.95, .0, z + .5 * n) * (.18 + .45 * sh) * k; g = sstep(.55, -.05, z + .55 * n) * (.12 + .62 * sh) * k + sstep(.45, 0, z_eave - z + .3 * n) * .22 * sh
        gr = .16 + .22 * n + .30 * sstep(.6, 0, z + .3 * n) + .26 * np.clip(st, 0, 1) * (.5 + .5 * sh) + sstep(.5, 0, z_eave - z + .2 * n) * .18
        return np.clip(np.stack([w, g, gr, np.full(len(P), .52)], 1), 0, 1)
    return fn

def breaks(a, b, cuts, step):
    e = sorted({a, b, *[c for c in cuts if a + 1e-4 < c < b - 1e-4]}); o = []
    for p, q in zip(e[:-1], e[1:]): m = max(1, int(round((q - p) / (step / core.DETAIL)))); o += list(p + (q - p) * np.arange(m) / m)
    return np.array(o + [b])

def surf(ctx, fr, u0, u1, v0, v1, holes, mat, amp=.006, step=.3, cfn=None, w=0., ztop=None, uvo=(0, 0), bump=None, fade=.18, freq=1.6, ends=True):
    """Subdivided wall sheet with rectangular holes, gentle hand-made unevenness and world-scale UVs. ztop(u) shapes the top edge."""
    b = ctx.b; us, vs = breaks(u0, u1, [h[i] for h in holes for i in (0, 1)] + (list(ztop.cuts) if ztop else []), step), breaks(v0, v1, [h[i] for h in holes for i in (2, 3)], step); X, Y = np.meshgrid(us, vs, indexing="ij")
    if ztop: tp = np.array([ztop(x) for x in us])[:, None]; Y = v0 + (Y - v0) / (v1 - v0) * (tp - v0)
    d = np.full(X.shape, 9.)
    if ends: d = np.minimum.reduce([X - u0, u1 - X, Y - v0, (np.array([ztop(x) for x in us])[:, None] if ztop else v1) - Y])
    for h in holes: d = np.minimum(d, np.maximum.reduce([h[0] - X, X - h[1], h[2] - Y, Y - h[3], 0 * X]))
    O, R = fr; sd = key_seed(ctx.seed, mat) % 9999; p = np.stack([X, Y], -1).reshape(-1, 2); Pw = np.c_[p, np.full(len(p), w)] @ R.T + O; nz = fbm3(Pw * freq, sd, 3).reshape(X.shape) * amp * np.clip(d / fade, 0, 1)
    if bump is not None: nz = nz + bump(X, Y)
    V = np.stack([X, Y, w + nz], -1).reshape(-1, 3); W = V @ R.T + O; C = cfn(W) if cfn else np.broadcast_to([0, 0, .25, .52], (len(V), 4)); nu, nv = X.shape
    I = np.arange(nu * nv).reshape(nu, nv); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1); cu, cv = (us[:-1] + us[1:]) / 2, (vs[:-1] + vs[1:]) / 2; keep = np.ones((nu - 1, nv - 1), bool)
    for h in holes: keep &= ~((cu[:, None] > h[0]) & (cu[:, None] < h[1]) & (cv[None] > h[2]) & (cv[None] < h[3]))
    F = F[keep].reshape(-1, 4)
    if ztop: q = V[F]; F = F[np.linalg.norm(np.cross(q[:, 2] - q[:, 0], q[:, 3] - q[:, 1]), axis=1) > 1e-7]      # drop collapsed corners
    if len(F): b.add(W, F, (V[:, :2] / TILE_M[mat] + np.asarray(uvo))[F], C, mat)

def arch_z(x, x0, x1, zs, rise): h, c = (x1 - x0) / 2, (x0 + x1) / 2; Rr = (h * h + rise * rise) / (2 * rise); return zs + np.sqrt(np.maximum(Rr * Rr - (x - c) ** 2, 0)) - (Rr - rise)

def reveal(ctx, fr, o, d, mat, cfn=None, uvo=(0, 0), inner=True, floor=True, seg=14, fill=None):
    """Jambs, sill and head of one opening through depth d, including the spandrels of an arched head."""
    b = ctx.b; O, R = fr; x0, x1, z0, z1 = o["x0"], o["x1"], o["z0"] - (.004 if o.get("type") in ("arch_open", "opening", "door", "double_door") else 0), o["z1"]; rise = o.get("arch", 0); zs = z1 - rise          # open passages: the sill stays just under the paving
    def quad(p, uv, rev=False):
        if rev: p, uv = p[::-1], uv[::-1]
        W = np.array(p, float) @ R.T + O; b.add(W, [[0, 1, 2, 3]], np.array([uv], float) / TILE_M[mat] + np.asarray(uvo), cfn(W) if cfn else [0, 0, .35, .52], mat)
    quad([(x0, z0, 0), (x0, z0, -d), (x0, zs, -d), (x0, zs, 0)], [(0, z0), (-d, z0), (-d, zs), (0, zs)]); quad([(x1, z0, 0), (x1, z0, -d), (x1, zs, -d), (x1, zs, 0)], [(0, z0), (d, z0), (d, zs), (0, zs)], True)
    if floor and not o.get("no_sill"): quad([(x0, z0, 0), (x1, z0, 0), (x1, z0, -d), (x0, z0, -d)], [(x0, 0), (x1, 0), (x1, d), (x0, d)])
    if not rise: quad([(x0, z1, 0), (x1, z1, 0), (x1, z1, -d), (x0, z1, -d)], [(x0, 0), (x1, 0), (x1, -d), (x0, -d)], True); return
    t = np.linspace(0, np.pi, seg + 1); xs = (x0 + x1) / 2 - np.cos(t) * (x1 - x0) / 2; za = arch_z(xs, x0, x1, zs, rise); za[0] = za[-1] = zs; za[seg // 2] = z1; m2 = fill or mat
    for i in range(seg):
        a, c, za0, za1 = xs[i], xs[i + 1], za[i], za[i + 1]; quad([(a, za0, 0), (c, za1, 0), (c, za1, -d), (a, za0, -d)], [(a, 0), (c, 0), (c, -d), (a, -d)], True); q = [(a, za0), (c, za1), (c, z1), (a, z1)]
        if z1 - za0 < 1e-5: q = [q[0], q[1], q[2]]
        elif z1 - za1 < 1e-5: q = [q[0], q[1], q[3]]
        for wz, rev in ((0., False), (-d, True)) if inner else ((0., False),):
            p = np.array([(x, y, wz) for x, y in q]) @ R.T + O; uv = np.array(q) / TILE_M[m2] + np.asarray(uvo); f = np.arange(len(q))[None]; f = f[:, ::-1] if rev else f; b.add(p, f, uv[f], cfn(p) if cfn else [0, 0, .3, .52], m2)

def close_ends(b, planes, depth=.05, where=None, skip=(), upto=None):
    """Closes the slit between a wall sheet and its core where the sheet stops at a module border: a strip lying in the border plane, from the sheet edge inwards.
    planes = [(point, outward normal)]; parts whose open edges lie in such a plane get the strip."""
    off = np.r_[0, np.cumsum([len(v) for v in b.V])]
    for i in range(upto or len(b.F)):
        F = np.asarray(b.F[i]); V = np.asarray(b.V[i]); m = b.mats[b.M[i][0]]
        if m in skip or where and not where(V.mean(0)): continue
        F = np.where(F >= 0, F - off[i], -1); E = {}
        for f in F.tolist():
            f = [q for q in f if q >= 0]
            for p, q in zip(f, f[1:] + f[:1]): E.setdefault((min(p, q), max(p, q)), []).append((p, q))
        P0 = V[F[:, :3]]; n = np.cross(P0[:, 1] - P0[:, 0], P0[:, 2] - P0[:, 0]).sum(0); ln = np.linalg.norm(n)
        if ln < 1e-9: continue                                  # a closed body, not a sheet
        n /= ln
        for pt, pn in planes:
            pn = np.asarray(pn, float); on = np.abs((V - pt) @ pn) < 1e-4; ed = [e[0] for e in E.values() if len(e) == 1 and on[e[0][0]] and on[e[0][1]]]
            if not ed: continue
            d = -(n - (n @ pn) * pn)
            if np.linalg.norm(d) < .5 or d[2] > .3: continue          # never grow a strip upwards out of a wall head
            d *= depth / np.linalg.norm(d); e = np.array(ed); Q = np.stack([V[e[:, 0]], V[e[:, 1]], V[e[:, 1]] + d, V[e[:, 0]] + d], 1); nq = np.cross(Q[:, 1] - Q[:, 0], Q[:, 2] - Q[:, 0]) @ pn; Q[nq < 0] = Q[nq < 0][:, ::-1]
            t = np.cross(pn, d / depth); f = np.arange(4 * len(e)).reshape(-1, 4); W = Q.reshape(-1, 3) - pn * .0035; b.add(W, f, (np.stack([W @ t, W @ d / depth], 1) / TILE_M[m])[f], [0, 0, .5, .5], m)

class ZTop:
    """Top edge of a wall as a piecewise-linear function of u."""
    def __init__(s, pts): s.p = np.array(pts, float); s.cuts = [float(x) for x in s.p[1:-1, 0]]
    def __call__(s, u): return float(np.interp(u, s.p[:, 0], s.p[:, 1]))

def wall_hulls(ctx, fr, u0, u1, v0, v1, t, holes, ztop=None):
    hs = sorted([h for h in holes if h[1] > u0 and h[0] < u1], key=lambda h: (h[0], h[2])); x = u0; O, R = fr
    for a, c, z0, z1 in hs:
        if a > x + .02: ctx.hull(fr, x, a, v0, v1, -t, 0)
        if z0 > v0 + .02: ctx.hull(fr, max(a, x), c, v0, z0, -t, 0)
        if z1 < v1 - .02: ctx.hull(fr, max(a, x), c, z1, v1, -t, 0)
        x = max(x, c)
    if x < u1 - .02: ctx.hull(fr, x, u1, v0, v1, -t, 0)
    if ztop is not None:
        for (a, za), (c, zc) in zip(ztop.p[:-1], ztop.p[1:]):
            if max(za, zc) > v1 + .05 and c - a > .02: ctx.hulls.append([tuple(np.array((x, y, w)) @ R.T + O) for x, y in ((a, v1), (c, v1), (a, za), (c, zc)) for w in (-t, 0)])

STYLES = dict(rubble=(RUBBLE, .30, .016), plaster=(PLASTER, .30, .009), brick=(BRICK, .30, .004), frame=(PLASTER, .20, .008), boards=(TIMBER, .16, .0), partition=(PLASTER, .12, .004))

def wall(ctx, fr, L, v0, v1, style, ops=(), t=None, il=0., ir=0., inner=PLASTER, mat=None, z_ground=0., z_eave=99., ztop=None, uvo=(0, 0), step=.3, bays=2., rev=None, corner=(True, True), hulls=True, trim_rev=None, attic=False, skin=()):
    """Outer sheet + reveals + inner sheet + collision for one storey of one wall. il/ir = inner-face inset at the corners."""
    m, th, amp = STYLES[style]; mat = mat or m; t = th if t is None else t; ops = [o for o in ops if o.get("cut", True)]; holes = [(o["x0"], o["x1"], o["z0"], o["z1"]) for o in ops]; cfn = damp(ctx, fr, z_ground, z_eave); d = (rev or .22) if inner is None else t; w = 0.
    if style == "frame": timber_frame(ctx, fr, L, v0, v1, ops, bays, corner, ztop); w = -.030
    if style == "boards": board_skin(ctx, fr, L, v0, v1, holes, ztop, cfn); w = -.028
    rm = trim_rev or (TIMBER if style in ("boards", "frame") else LIME if style == "rubble" else mat)
    if style != "boards":
        surf(ctx, fr, 0, L, v0, v1, holes + list(skin), mat, amp, step, cfn, w, None, uvo)
        if ztop is not None: surf(ctx, fr, 0, L, v1, v1 + 1, [], mat, amp, step, cfn, w, ztop, uvo)
    for o in ops: reveal(ctx, (fr[0] + fr[1][:, 2] * w, fr[1]), o, d + w, rm, cfn, uvo, inner is not None, fill=mat if style != "boards" else TIMBER)
    if inner is not None:
        O, R = fr; fi = (O + R @ np.array([L, 0, -t]), R @ np.diag([-1, 1, -1.])); hi = [(L - h[1], L - h[0], h[2], h[3]) for h in holes]; ic = lambda P: np.broadcast_to([.0, .0, .20, .52], (len(P), 4))
        surf(ctx, fi, ir, L - il, v0, v1, hi, inner, .004, .6, ic, 0., None, uvo)
        if ztop is not None and attic: surf(ctx, fi, 0, L, v1, v1 + 1, [], inner, .003, .6, ic, 0., ZTop([(L - u, z) for u, z in ztop.p[::-1]]), uvo)
    if hulls: wall_hulls(ctx, fr, 0, L, v0, v1, t, [(o["x0"], o["x1"], o["z0"], o["z1"]) for o in ops if o["type"] in ("door", "double_door", "opening", "arch_open")], ztop)          # glazed and shuttered openings stay solid

def timber_frame(ctx, fr, L, v0, v1, ops, bays=2., corner=(True, True), ztop=None, pw=.18):
    """Exposed frame standing about 40 mm proud of the plaster infill; members slightly irregular, every opening trimmed."""
    b = ctx.b; f0, f1 = -.15, .012; J = dict(r=.007, jit=.003, grime=.45); hs = [(o["x0"] - .02, o["x1"] + .02, o["z0"], o["z1"]) for o in ops]; O, R = fr
    door = [h for h in hs if h[2] < v0 + .1]; cuts = sorted(door); x = 0.
    for h in cuts + [(L, L, 0, 0)]:                               # sill beam is interrupted by doors
        if h[0] - x > .05: bx(b, fr, x, h[0], v0, v0 + .20, f0, f1 + .012, seed=ctx.sd("sill"), **J)
        x = h[1]
    bx(b, fr, 0, L, v1 - .20, v1, f0, f1 + .012, seed=ctx.sd("plate"), **J); n = max(1, int(round(L / bays))); posts = []
    for i in range(n + 1):
        if (i == 0 and not corner[0]) or (i == n and not corner[1]): continue
        x = L * i / n; a = 0 if i == 0 else L - pw if i == n else x - pw / 2
        if any(a < h[1] + .10 and a + pw > h[0] - .10 for h in hs): continue
        posts.append((a, a + pw)); bx(b, fr, a, a + pw, v0 + .19, v1 - .19, f0, f1, seed=ctx.sd("post"), grain="v", **J)
    for h in hs:
        lo = v0 if h in door else v0 + .19
        for a, c in ((h[0] - .10, h[0] + .025), (h[1] - .025, h[1] + .10)): bx(b, fr, a, c, lo, v1 - .19, f0, f1 - .004, seed=ctx.sd("stud"), grain="v", **J); posts.append((a, c))
        if h[3] < v1 - .32: bx(b, fr, h[0] + .02, h[1] - .02, h[3] - .01, h[3] + .13, f0, f1 - .006, seed=ctx.sd("head"), **J)
        if h[2] > v0 + .32: bx(b, fr, h[0] + .02, h[1] - .02, h[2] - .12, h[2] + .01, f0, f1 - .006, seed=ctx.sd("cill"), **J)
    posts.sort(); vm = v0 + (v1 - v0) * .52
    for (a0, a1), (b0, b1) in zip(posts[:-1], posts[1:]):
        g = b0 - a1; mid = (a1 + b0) / 2
        if g < .25 or any(h[0] < mid < h[1] for h in hs): continue
        bx(b, fr, a1 - .01, b0 + .01, vm - .065, vm + .065, f0, f1 - .003, seed=ctx.sd("rail"), **J)
        if g > .7:
            up = np.random.default_rng(ctx.sd("br")).random() < .5; p0, p1 = ((a1, vm + .06), (min(b0, a1 + 1.), v1 - .21)) if up else ((b0, vm + .06), (max(a1, b0 - 1.), v1 - .21))
            strut(b, R @ np.array([*p0, -.055]) + O, R @ np.array([*p1, -.055]) + O, .13, .128, seed=ctx.sd("brace"), up=R[:, 2], **J)
    if ztop is not None:
        for (a, za), (c, zc) in zip(ztop.p[:-1], ztop.p[1:]):
            if abs(zc - za) > .05: strut(b, R @ np.array([a, za - .11, -.06]) + O, R @ np.array([c, zc - .11, -.06]) + O, .14, .17, seed=ctx.sd("raf"), up=np.cross(R[:, 2], R @ np.array([c - a, zc - za, 0])), **J)
        k = max(ztop.p[:, 1]); up = float(ztop.p[np.argmax(ztop.p[:, 1]), 0])
        if .3 < up < L - .3 and k - v1 > .8: bx(b, fr, up - .08, up + .08, v1 - .02, k - .15, f0, f1 - .004, seed=ctx.sd("king"), grain="v", **J)

def board_skin(ctx, fr, L, v0, v1, holes, ztop=None, cfn=None, w=.17):
    """Vertical weatherboards of uneven width, cut around openings and up to the rafter line."""
    b = ctx.b; r = np.random.default_rng(ctx.sd("boards")); xs = np.r_[0, np.cumsum(split_len(L, w * .8, w * 1.2, r))]
    for a, c in zip(xs[:-1], xs[1:]):
        cuts = [h for h in holes if h[0] < c - .01 and h[1] > a + .01]; tp = min(ztop(a), ztop(c)) if ztop else v1; segs = [(v0 + r.uniform(-.015, .01), tp)]
        for h in cuts: segs = [q for s in segs for q in ((s[0], min(s[1], h[2])), (max(s[0], h[3]), s[1])) if q[1] - q[0] > .04]
        for s in segs: z = r.uniform(-.004, .004); C = cfn(np.array([fr[1] @ np.array([(a + c) / 2, s[0] + .1, 0]) + fr[0]]))[0]; bx(b, fr, a + .003, c - .003, s[0], s[1], -.028 + z, z, seed=ctx.sd("bd"), grain="v", r=.004, jit=.0015, moss=C[1] * .6, wet=C[0] * .5, grime=.3 + C[2] * .4)
    surf(ctx, fr, 0, L, v0, v1, holes, TIMBER, 0., 1.5, lambda P: np.broadcast_to([.0, .0, .9, .1], (len(P), 4)), -.034)
    if ztop is not None: surf(ctx, fr, 0, L, v1, v1 + 1, [], TIMBER, 0., 1.5, lambda P: np.broadcast_to([.0, .0, .9, .1], (len(P), 4)), -.034, ztop)

# ---------------------------------------------------------------- stone trim
def quoins(ctx, corner, d0, d1, v0, v1, mat=LIME, h=.30, a=.44, c=.26, proud=.018, moss=.0, wet0=0.):
    """Long-and-short corner stones. corner = (x,y); d0,d1 = unit directions along the two walls (into the walls)."""
    b = ctx.b; r = np.random.default_rng(ctx.sd("quoin")); d0, d1 = np.asarray(d0, float), np.asarray(d1, float); z = v0; n = max(1, int(round((v1 - v0) / h))); h = (v1 - v0) / n
    for k in range(n):
        la, lc = (a, c) if k % 2 else (c, a); la, lc = la * r.uniform(.9, 1.1), lc * r.uniform(.9, 1.1); pr = proud * r.uniform(.6, 1.3); p = np.asarray(corner, float) - (d0 + d1) * pr + d0 * (la + pr) / 2 + d1 * (lc + pr) / 2; ax = np.stack([np.r_[d0, 0], np.r_[d1, 0], (0, 0, 1)], 1)
        if np.linalg.det(ax) < 0: ax = np.stack([np.r_[d1, 0], np.r_[d0, 0], (0, 0, 1)], 1); la, lc = lc, la
        hew(b, (la + pr, lc + pr, h - r.uniform(.006, .012)), (*p, z + h / 2), ax, mat, ctx.sd("q"), r=.016, amp=.004, chips=.014, grime=.45, moss=moss * max(0, 1 - k * .25), wet=wet0 * max(0, 1 - k * .4)); z += h

def surround(ctx, fr, o, kind, sill=True, w=.0, proud=.022):
    """Opening trim: 'stone' long-and-short jambs, 'timber' lintel, 'brick' arch, 'none'."""
    b = ctx.b; x0, x1, z0, z1 = o["x0"], o["x1"], o["z0"], o["z1"]; rise = o.get("arch", 0); zs = z1 - rise; door_ = o["type"] in ("door", "double_door", "arch_open", "opening"); r = np.random.default_rng(ctx.sd("sur")); lh = .24
    if kind == "stone" and not o.get("no_jambs"):
        n = max(1, int(round((zs - z0) / .30))); h = (zs - z0) / n
        for side in (0, 1):
            for k in range(n):
                q = (.27 if (k + side) % 2 else .17) * r.uniform(.92, 1.08); a, c = (x0 - q, x0 + .012) if side == 0 else (x1 - .012, x1 + q)
                bx(b, fr, a, c, z0 + k * h + .004, z0 + (k + 1) * h - .004, w - .16, w + proud * r.uniform(.7, 1.25), LIME, ctx.sd("j"), r=.011, jit=.0035, moss=.25 if k == 0 and door_ else 0, grime=.4)
    if rise and kind != "none":
        h, c = (x1 - x0) / 2, (x0 + x1) / 2; Rr = (h * h + rise * rise) / (2 * rise); cz = z1 - Rr; a0 = math.pi / 2 if abs(rise - h) < 1e-6 else math.asin(min(1, h / Rr)); st = kind != "brick"; rw = o.get("ring", .24 if st else .215)
        n = max(5, int(round(2 * a0 * Rr / (.31 if st else .078)))) | 1; e = np.linspace(-a0, a0, n + 1); O, R = fr; ff = (O + R[:, 2] * w, R)
        for k in range(n):
            ro = Rr + rw * (1.18 if k == n // 2 and st else 1); q = np.array([(c + q_ * math.sin(t), cz + q_ * math.cos(t)) for q_, t in ((Rr - .012, e[k]), (Rr - .012, e[k + 1]), (ro, e[k + 1]), (ro, e[k]))]); p = inset_poly(q[::-1] if poly_area(q) < 0 else q, .004)
            if st: wedge(b, p, ff, proud + r.uniform(-.004, .006), .16, LIME, ctx.sd("v"), r=.012, amp=.003, chips=.008, grime=.5)
            else: prism(b, p, (ff[0] + ff[1][:, 2] * (.006 + r.uniform(-.002, .003)), ff[1]), .12, BRICKFACE, ctx.sd("v"), back=False, grime=.4)
    elif not rise:
        if kind == "stone": bx(b, fr, x0 - .24, x1 + .24, z1 - .012, z1 + lh, w - .16, w + proud + .008, LIME, ctx.sd("lin"), hewn=True, step=.35, r=.014, grime=.45)
        elif kind == "timber": bx(b, fr, x0 - .22, x1 + .22, z1 - .010, z1 + .17, w - .17, w + .018, TIMBER, ctx.sd("lin"), r=.010, jit=.004, grime=.6)
        elif kind == "brick":
            n = max(3, int(round((x1 - x0 + .2) / .078))); ww = (x1 - x0 + .2) / n
            for k in range(n): bx(b, fr, x0 - .1 + k * ww + .004, x0 - .1 + (k + 1) * ww - .004, z1 - .006, z1 + .215, w - .10, w + .008 + r.uniform(-.002, .003), BRICKFACE, ctx.sd("bk"), "v", r=.004, jit=.0015)
    if sill and not door_:
        if kind == "timber": bx(b, fr, x0 - .08, x1 + .08, z0 - .07, z0 + .012, w - .14, w + .075, TIMBER, ctx.sd("sill"), r=.010, jit=.002, grime=.6)
        else: bx(b, fr, x0 - .13, x1 + .13, z0 - .10, z0 + .010, w - .16, w + .075, LIME, ctx.sd("sill"), hewn=True, step=.35, r=.014, moss=.28 * (1 - sunlit(ctx, fr)), grime=.5)

# ---------------------------------------------------------------- joinery
def glass(b, fr, poly, w, seed=0): O, R = fr; prism(b, np.asarray(poly, float), (O + R[:, 2] * w, R), .006, GLASS, seed, grime=.1)

def arch_poly(x0, x1, z0, zs, rise, m): 
    X = (x0 + x1) / 2 + np.cos(np.linspace(0, np.pi, 13)) * ((x1 - x0) / 2 - m); return [(x0 + m, z0 + m), (x1 - m, z0 + m)] + [(x, float(arch_z(np.array(x), x0, x1, zs, rise)) - m) for x in X]

def window(ctx, fr, o, mat=P_BLUE, dep=.13, w=.0):
    """Casement: outer frame, opening leaves, glazing bars and one pane sheet, set `dep` behind the wall face."""
    b = ctx.b; x0, x1, z0, z1 = o["x0"], o["x1"], o["z0"], o["z1"]; rise = o.get("arch", 0); zs = z1 - rise; W = x1 - x0; w0, w1 = w - dep - .06, w - dep; fw = .055; sd = lambda: ctx.sd("win"); sh = np.random.default_rng(sd()).random(); K = dict(shade=sh, r=.004); O, R = fr
    bx(b, fr, x0, x0 + fw, z0, zs, w0, w1, mat, sd(), "v", **K); bx(b, fr, x1 - fw, x1, z0, zs, w0, w1, mat, sd(), "v", **K); bx(b, fr, x0 + fw, x1 - fw, z0, z0 + fw + .01, w0, w1 + .01, mat, sd(), **K)
    if rise:
        t = np.linspace(0, np.pi, 13); X = (x0 + x1) / 2 - np.cos(t) * (W / 2 - fw / 2); Z = arch_z(X, x0 + fw / 2, x1 - fw / 2, zs, rise - fw / 2)
        for i in range(12): d = np.array([X[i + 1] - X[i], Z[i + 1] - Z[i], 0]); strut(b, R @ np.array([X[i], Z[i], (w0 + w1) / 2]) + O, R @ np.array([X[i + 1], Z[i + 1], (w0 + w1) / 2]) + O, w1 - w0, fw, mat, sd(), up=np.cross(R[:, 2], R @ d), shade=sh, r=.003)
        bx(b, fr, x0 + fw, x1 - fw, zs - fw / 2, zs + fw / 2, w0 + .002, w1 - .002, mat, sd(), **K)
    else: bx(b, fr, x0 + fw, x1 - fw, z1 - fw, z1, w0, w1, mat, sd(), **K)
    nl = o.get("leaves", 2 if W > .75 else 1); g0, g1 = w0 + .012, w1 - .012; xi = np.linspace(x0 + fw, x1 - fw, nl + 1); lh = zs - (fw / 2 if rise else fw); s = .042
    for i in range(nl):
        a, c = xi[i] + (.0015 if i else 0), xi[i + 1] - (.0015 if i < nl - 1 else 0)
        bx(b, fr, a, a + s, z0 + fw, lh, g0, g1, mat, sd(), "v", **K); bx(b, fr, c - s, c, z0 + fw, lh, g0, g1, mat, sd(), "v", **K); bx(b, fr, a + s, c - s, z0 + fw + .01, z0 + fw + .075, g0, g1, mat, sd(), **K); bx(b, fr, a + s, c - s, lh - s, lh, g0, g1, mat, sd(), **K)
        nr = o.get("rows", max(1, int(round((lh - z0) / .42)))); nc = o.get("cols", max(1, int(round((c - a) / .36))))
        for k in range(1, nr): z = z0 + fw + .07 + (lh - s - z0 - fw - .07) * k / nr; bx(b, fr, a + s, c - s, z - .010, z + .010, g0 + .008, g1 - .006, mat, sd(), shade=sh, r=0)
        for k in range(1, nc): x = a + s + (c - a - 2 * s) * k / nc; bx(b, fr, x - .010, x + .010, z0 + fw + .07, lh - s, g0 + .010, g1 - .008, mat, sd(), "v", shade=sh, r=0)
    if rise:
        for k in range(1, 4): x = x0 + W * k / 4; bx(b, fr, x - .011, x + .011, zs + fw / 2, float(arch_z(np.array(x), x0, x1, zs, rise)) - fw * .8, g0 + .01, g1 - .008, mat, sd(), "v", shade=sh, r=0)
        glass(b, fr, arch_poly(x0, x1, z0, zs, rise, .02), (g0 + g1) / 2, sd())
    else: glass(b, fr, rect(x0 + .02, x1 - .02, z0 + .02, z1 - .02), (g0 + g1) / 2, sd())

def bead(ctx, fr, o, t, dep):
    """Timber strip round the inside of a thin wall whose window sits behind it: touches the inner wall face and the frame, so the joint between them is closed."""
    b = ctx.b; x0, x1, z0, z1 = o["x0"], o["x1"], o["z0"], o["z1"]; rise = o.get("arch", 0); zs = z1 - rise; e, i = .042, .012; w = (-dep - .024, -t + .004); sd = lambda *k: key_seed(ctx.seed, "bead", round(x0, 3), round(z0, 3), *k); K = dict(r=.004, grime=.35)
    for s, (a, c) in enumerate(((x0 - e, x0 + i), (x1 - i, x1 + e))): bx(b, fr, a, c, z0 - e, zs if rise else z1 + e, *w, TIMBER, sd(s), "v", **K)
    bx(b, fr, x0 + i, x1 - i, z0 - e, z0 + i, *w, TIMBER, sd(2), **K)
    if not rise: bx(b, fr, x0 + i, x1 - i, z1 - i, z1 + e, *w, TIMBER, sd(3), **K); return
    O, R = fr; q = np.linspace(0, np.pi, 13); g = (e - i) / 2; X = (x0 + x1) / 2 - np.cos(q) * ((x1 - x0) / 2 + g); Z = arch_z(X, x0 - g, x1 + g, zs, rise + g); P = [R @ np.array([X[k], Z[k], (w[0] + w[1]) / 2]) + O for k in range(13)]
    for k in range(12): strut(b, P[k], P[k + 1], w[1] - w[0], e + i, TIMBER, sd(4, k), up=np.cross(R[:, 2], P[k + 1] - P[k]), r=.003)

def dark_back(ctx, fr, o, d):
    """Closed buildings: a dark liner just behind the glass, so no empty shell shows through."""
    prism(ctx.b, rect(o["x0"] - .05, o["x1"] + .05, o["z0"] - .05, o["z1"] + .05), (fr[0] - fr[1][:, 2] * d, fr[1]), .01, GRIT, 3, back=False, grime=1., wet=1.)

def leaf(ctx, f, W, H, kind, mat, t=.036):
    """Shutter or door leaf in its own hinged frame: u 0..W, v 0..H, thickness centred on w."""
    b = ctx.b; sh = np.random.default_rng(ctx.sd("leaf")).random(); K = dict(shade=sh, grime=.35); O, R = f
    if kind == "louver":
        s = .055
        for a, c in ((0, s), (W - s, W)): bx(b, f, a, c, 0, H, -t / 2, t / 2, mat, ctx.sd("l"), "v", r=.004, **K)
        for z in (0, H / 2 - s / 2, H - s): bx(b, f, s, W - s, z, z + s, -t / 2, t / 2, mat, ctx.sd("l"), r=.004, **K)
        for z0, z1 in ((s, H / 2 - s / 2), (H / 2 + s / 2, H - s)):
            n = max(3, int((z1 - z0) / .052))
            for k in range(n): box(b, (W - 2 * s + .01, .048, .007), R @ np.array([W / 2, z0 + (z1 - z0) * (k + .5) / n, 0]) + O, R @ rot("x", math.radians(40)), mat, ctx.sd("sl"), r=0, **K)
    else:
        r = np.random.default_rng(ctx.sd("pl")); xs = np.r_[0, np.cumsum(split_len(W, .12, .18, r))]
        for a, c in zip(xs[:-1], xs[1:]): j = r.uniform(-.0015, .0015); bx(b, f, a + .002, c - .002, r.uniform(0, .006), H - r.uniform(0, .006), -t / 2 + j, t / 2 + j, mat, ctx.sd("pl"), "v", r=.005, shade=float(np.clip(sh + r.uniform(-.1, .1), 0, 1)), grime=.35)
        for z in ((.18, H - .30) if H < 1.6 else (.22, H * .5, H - .32)): bx(b, f, .03, W - .03, z, z + .12, -t / 2 - .026, -t / 2, mat, ctx.sd("lg"), r=.006, **K)

def iron_hinges(b, f, W, H, seed, face=1, t=.036, ledge=.026):
    """ledge = thickness of the ledges on the back of a plank leaf; louvred leaves have none."""
    for z in ((.20, H - .26) if H < 1.6 else (.24, H - .30)): w0, w1 = (t / 2, t / 2 + .007) if face > 0 else (-t / 2 - ledge - .007, -t / 2 - ledge); bx(b, f, -.02, W * .72, z + .035, z + .075, w0, w1, IRON, seed + int(z * 100), r=.002, grime=.7)

def shutters(ctx, fr, o, kind="plank", mat=P_BLUE, w=.03, ajar=None):
    x0, x1, z0, z1 = o["x0"], o["x1"], o["z0"], o["z1"]; W, H = (x1 - x0) / 2, z1 - o.get("arch", 0) - z0; r = np.random.default_rng(ctx.sd("sh"))
    for mir in (False, True):
        th = math.pi - math.radians(r.uniform(4, 13) if ajar is None else ajar); f = rfr(fr, x1 if mir else x0, z0, w + .022, th, mir); leaf(ctx, f, W, H, kind, mat); iron_hinges(ctx.b, f, W, H, ctx.sd("hg"), 1 if mir else -1, ledge=0. if kind == "louver" else .026)

def door(ctx, fr, o, t, mat=P_RED, w=.0, enter=True):
    """Frame, threshold and one or two plank leaves. Enterable doors stand open past the inner face, so the passage is clear."""
    b = ctx.b; x0, x1, z0, z1 = o["x0"], o["x1"], o["z0"], o["z1"]; rise = o.get("arch", 0); zs = z1 - rise; two = o["type"] == "double_door"; fw = .05; opened = o.get("open", enter); w1, w0 = (w - t + .10, w - t + .02) if opened else (w - .10, w - .18)
    for a, c in ((x0, x0 + fw), (x1 - fw, x1)): bx(b, fr, a, c, z0, zs - (fw if rise else 0), w0, w1, TIMBER, ctx.sd("df"), "v", r=.005, grime=.5)
    hh = zs - fw
    if rise:
        bx(b, fr, x0, x1, zs - fw, zs + .01, w0, w1, TIMBER, ctx.sd("dt"), r=.005, grime=.5); glass(b, fr, arch_poly(x0, x1, zs - .01, zs, rise, .014), (w0 + w1) / 2, 1)
        for k in range(1, 4): x = x0 + (x1 - x0) * k / 4; bx(b, fr, x - .012, x + .012, zs, float(arch_z(np.array(x), x0, x1, zs, rise)) - .01, w0 + .02, w1 - .02, mat, ctx.sd("fl"), "v", r=0)
    else: bx(b, fr, x0 + fw, x1 - fw, zs - fw, zs, w0, w1, TIMBER, ctx.sd("dh"), r=.005, grime=.5)
    lw = (x1 - x0 - 2 * fw) / (2 if two else 1) - .004; H = hh - z0 - .012
    for mir in ((False, True) if two else (o.get("hinge", "l") == "r",)):
        th = -math.radians(o.get("angle", 104)) if opened else 0; f = rfr(fr, x1 - fw - .002 if mir else x0 + fw + .002, z0 + .008, w0 - .004 if opened else (w0 + w1) / 2, th, mir); leaf(ctx, f, lw, H, "plank", mat, .045); face = -1 if mir else 1
        iron_hinges(b, f, lw, H, ctx.sd("hg"), face, .045); O, R = f; tube(b, [R @ np.array([lw - .09 + .035 * math.cos(q), 1.02 + .035 * math.sin(q), face * .034]) + O for q in np.linspace(0, 2 * math.pi, 12, endpoint=False)], .005, IRON, 6, ctx.sd("ring"), closed=True, grime=.7); bx(b, f, lw - .099, lw - .081, 1.046, 1.064, *sorted((face * .020, face * .042)), IRON, 5, r=0, grime=.7)          # the staple that holds the ring
    if o.get("threshold", True): bx(b, fr, x0 - .02, x1 + .02, z0 - .10, z0 + .006, -t, w + .05, LIME, ctx.sd("th"), hewn=True, step=.4, r=.012, grime=.5, wet=.1)
    lt = .056; hl, hr = (lt, lt) if two else (.0, lt) if o.get("hinge", "l") == "r" else (lt, .0)              # an open leaf still takes its own thickness off the opening
    if opened: ctx.clear_box(o.get("id", "door"), fr, x0 + fw + hl, x1 - fw - hr, z0 + .02, hh - .01, -t - .02, .35)
    else: ctx.hull(fr, x0, x1, z0, z1, w0, w1)

def shopfront(ctx, fr, o, mat=P_SAGE, w=.0):
    """Merchant display window: stall riser, slim mullions, transom lights and a blank fascia (editable sign surface)."""
    b = ctx.b; x0, x1, z0, z1 = o["x0"], o["x1"], o["z0"], o["z1"]; g = o.get("base", 0.); sh = np.random.default_rng(ctx.sd("sf")).random(); K = dict(shade=sh, r=.006); w0, w1 = w - .16, w - .08; n = max(2, int(round((x1 - x0) / .85))); zt = z1 - .46
    for i in range(n + 1): x = x0 + .03 + (x1 - x0 - .06) * i / n; bx(b, fr, x - .03, x + .03, z0 + .003, z1 - .003, w0, w1, mat, ctx.sd("m"), "v", **K)
    for z in (z0, zt - .03, z1 - .06): bx(b, fr, x0 + .002, x1 - .002, z, z + .06, w0 - .002, w1 + .008, mat, ctx.sd("t"), **K)
    for i in range(3 * n): x = x0 + (x1 - x0) * (i + .5) / (3 * n); bx(b, fr, x - .009, x + .009, zt + .03, z1 - .05, w0 + .02, w1 - .02, mat, ctx.sd("tb"), "v", r=0, shade=sh)
    glass(b, fr, rect(x0 + .02, x1 - .02, z0 + .02, z1 - .02), w - .12, ctx.sd("g"))
    for x in (x0 - .13, x1 + .01): bx(b, fr, x, x + .12, g, z1 + .06, w - .02, w + .06, mat, ctx.sd("pil"), "v", **K); bx(b, fr, x - .02, x + .14, z1 + .04, z1 + .40, w - .02, w + .10, mat, ctx.sd("con"), "v", **K)
    bx(b, fr, x0 - .11, x1 + .11, z1 + .06, z1 + .38, w - .01, w + .035, P_CREAM, ctx.sd("fas"), shade=.6, r=.006, grime=.2); bx(b, fr, x0 - .20, x1 + .20, z1 + .38, z1 + .45, w - .02, w + .17, mat, ctx.sd("cor"), **K); bx(b, fr, x0 - .22, x1 + .22, z1 + .448, z1 + .462, w - .02, w + .19, COPPER, ctx.sd("fl"), r=.002)
    bx(b, fr, x0 - .01, x1 + .01, z0 - .09, z0 + .005, w - .20, w + .05, LIME, ctx.sd("ss"), hewn=True, step=.5, grime=.4)
    for i in range(n): a, c = x0 + (x1 - x0) * i / n + .05, x0 + (x1 - x0) * (i + 1) / n - .05; bx(b, fr, a, c, g + .10, z0 - .14, w - .01, w + .022, mat, ctx.sd("pn"), **K)

def hood(ctx, fr, x0, x1, z, dep=.70, mat=TIMBER, slats=6):
    """Fixed sun-screen: the sun never moves, so a slatted shelf shades the opening all year without blocking air."""
    b = ctx.b; O, R = fr; P = lambda u, v, w: R @ np.array([u, v, w]) + O
    for x in ([x0 - .16, x1 + .16] if x1 - x0 < 2.6 else [x0 - .16, (x0 + x1) / 2, x1 + .16]):
        bx(b, fr, x - .035, x + .035, z - .04, z + .05, -.02, dep, mat, ctx.sd("arm"), "w", r=.006); strut(b, P(x, z - .52, .02), P(x, z - .03, dep * .82), .05, .06, mat, ctx.sd("brc"), up=R[:, 0]); bx(b, fr, x - .041, x + .041, z - .60, z - .038, -.01, .045, mat, ctx.sd("wp"), "v", r=.006)
    for k in range(slats): box(b, (x1 - x0 + .52, .085, .020), P((x0 + x1) / 2, z + .068, .10 + (dep - .13) * k / (slats - 1)), R @ rot("x", math.pi / 2 - .55), mat, ctx.sd("slat"), r=.004, jit=.002)
