"""Shared parts of the workshop pieces in use, scuffed and repaired (ORRA-1821 to 2840): duckboards, worn tops, saw kerfs, spills, scuffs, straps, stools and half-made work.

Rooms: z = 0 is the floor, y = 0 the wall face, the working side looks to -Y (Unreal: +Y)."""
from hv_base import *
from trade_base import *
from trade_base import FLOOR
from mathutils.bvhtree import BVHTree
WV = dict(az=-118, eye=1.5, fill=.80)
UW = dict(step=(.16, .06, .06), r=.005, amp=.0008, chips=.003, grime=.42)                      # workshop timber in daily use
HW = dict(step=(.07, .05, .05), r=.010, amp=.0032, chips=.012, grime=.78)                      # timber that takes blows
OW = dict(step=(.12, .05, .05), r=.007, amp=.0018, chips=.006, grime=.60)                      # old, mended timber
FR = dict(step=(.20, .06, .06), r=.003, amp=.0004, chips=.0008, grime=.18)                     # fresh wood
YS = np.stack([X, Z, -Y], 1)                                                                    # wall frame: u right, v up, w towards the room
DUST = tint_instance(FLOUR, "Sawdust", (.88, .66, .42), False)

def duckboard(b, c, W, D, seed, mat=PINE, n=None, h=.036):
    """Slatted standing board, slats along X, top at h."""
    n = n or max(4, int(D / .095)); w = D / n; c = A(c, float); [beam(b, c + A([x, -D / 2 + .01, (h - .016) / 2]), c + A([x, D / 2 - .01, (h - .016) / 2]), .045, h - .016, mat, key_seed(seed, "b", x), **UW) for x in np.linspace(-W / 2 + .07, W / 2 - .07, max(2, int(W / .45)))]
    [beam(b, c + A([-W / 2, y, h - .008]), c + A([W / 2, y, h - .008]), w - .020, .016, mat, key_seed(seed, "s", y), **{**UW, "grime": .6}) for y in -D / 2 + (np.arange(n) + .5) * w]; return b
def planks(b, x0, x1, y0, y1, z, t, n, seed, mat, K=UW, fn=None, step=.05, gap=.002, widths=None):
    """Top of n boards along X, upper side at z; fn(x, y) >= 0 is worn away from the upper side."""
    k = np.r_[0, np.cumsum(widths if widths is not None else np.ones(n))]; e = y0 + (y1 - y0) * k / k[-1]; q = PBuf(); [beam(q, (x0, (a + c) / 2, z - t / 2), (x1, (a + c) / 2, z - t / 2), c - a - gap, t, mat, key_seed(seed, i), **({**K, "step": (step, .035, t)} if fn else K)) for i, (a, c) in enumerate(zip(e[:-1], e[1:]))]
    if fn: q.deform(lambda V: V - Z * (np.asarray(fn(V[:, 0], V[:, 1])) * np.clip((V[:, 2] - (z - t * .8)) / (t * .6), 0, 1))[:, None])
    return b.merge(q)
def bowl_fn(spots):
    """Sum of soft hollows (x, y, rx, ry, depth)."""
    return lambda x, y: sum(d * np.exp(-(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2) * 1.6) for cx, cy, rx, ry, d in spots)
def kerf(b, x, y0, z, L, depth, seed, w=.0032, lean=0., mat=SOOTB):
    """Saw cut across the front edge of a top: dark slit on the upper side (L deep) and down the front face."""
    e = unit([lean, 1, 0]); s = A([e[1], -e[0], 0]) * w / 2; p = A([x, y0, z], float); prism(b, [(-w / 2, -.0004), (w / 2, -.0004), (w / 2, L), (-w / 2, L)], (p + Z * .0005, np.stack([A([e[1], -e[0], 0]), e, Z], 1)), .0008, mat, seed); return prism(b, [(-w / 2, -depth), (w / 2, -depth), (w / 2, .0004), (-w / 2, .0004)], (p - Y * .0005, YS), .0008, mat, seed + 1)
def stain(b, c, rx, ry, seed, mat, z=.0007, n=30): return dust(b, c, rx, ry, seed, n, mat, z)
def spot(b, fz, x, y, rx, ry, seed, mat, t=.0009, n=24):
    """Stain laid on an uneven surface; fz(x, y) returns the point on it."""
    q = PBuf(); stain(q, (0, 0, 0), rx, ry, seed, mat, t, n); return b.merge(q.deform(lambda V: np.stack([V[:, 0] + x, V[:, 1] + y, V[:, 2] + .0004 + A([fz(x + u, y + v)[2] for u, v in V[:, :2]])], 1)))
def sawdust(b, c, rx, ry, h, seed, n=34):
    """Heap of sawdust, soft on top."""
    q = PBuf(); g = np.random.default_rng(seed); a = np.arange(n) * 2 * np.pi / n; k = 1 + .14 * np.cos(2 * a + g.uniform(0, 6)) + .09 * np.cos(5 * a + g.uniform(0, 6)); lathe(q, [(1., 0), (.80, h * .10), (.52, h * .42), (.26, h * .85), (0, h)], n=n, mat=DUST, seed=seed, closed=False, grime=.15); q.U[-1] = q.U[-1] * ((rx + ry) / 2)
    q.deform(lambda V: V * np.stack([rx * np.interp(np.arctan2(V[:, 1], V[:, 0]), a - np.pi, k, period=2 * np.pi), ry * np.interp(np.arctan2(V[:, 1], V[:, 0]), a - np.pi, k, period=2 * np.pi), 1 + .10 * np.sin(V[:, 0] * 9 + seed % 7)], 1)); return b.merge(q.xform(t=A(c, float)))
def curls(b, x0, x1, y0, y1, z, n, seed, r=(.007, .013)):
    g = np.random.default_rng(seed); [shaving(b, (g.uniform(x0, x1), g.uniform(y0, y1), z + .0005), key_seed(seed, i), g.uniform(*r), g.uniform(.020, .034), g.uniform(1.3, 2.7)) for i in range(n)]; return b
def stool(b, c, H, R, seed, mat=OILED, legs=3, splay=.075, K=None, yaw=0., rung=.36, lmat=None):
    """Round stool: dished seat, splayed legs with rungs."""
    c = A(c, float); lathe(b, [(0, H - .036), (R * .84, H - .036), (R * .97, H - .026), (R, H - .012), (R * .96, H - .001), (R * .86, H), (R * .45, H - .008), (0, H - .010)], c, n=40, mat=mat, seed=seed, closed=False, grime=.5); P = []
    for i in range(legs): a = yaw + i * 2 * np.pi / legs; d = A([math.cos(a), math.sin(a), 0]); p0, p1 = c + d * (R * .62), c + d * (R * .62 + splay); P.append(d); tube(b, [p1, p1 + (p0 - p1) * .4 + Z * H * .4, p0 + Z * (H - .030)], A([.0135, .0175, .0145]), lmat or mat, 12, key_seed(seed, i))
    for i in range(legs): z = H * (rung + .05 * i); q = lambda d: c + d * (R * .62 + splay * (1 - z / H)) + Z * z; rod(b, q(P[i]), q(P[(i + 1) % legs]), .0088, lmat or mat, key_seed(seed, "r", i), 10)
    return b
def hull2(P):
    """Convex outline of 2-D points, counter-clockwise."""
    P = sorted({(round(float(x), 5), round(float(y), 5)) for x, y in P}); c = lambda o, a, d: (a[0] - o[0]) * (d[1] - o[1]) - (a[1] - o[1]) * (d[0] - o[0]); L, U = [], []
    for p in P:
        while len(L) > 1 and c(L[-2], L[-1], p) <= 0: L.pop()
        L.append(p)
    for p in P[::-1]:
        while len(U) > 1 and c(U[-2], U[-1], p) <= 0: U.pop()
        U.append(p)
    return A(L[:-1] + U[:-1], float)
def shadow(b, fn, p, x, seed, z=-Y, mat=SLATEB, grow=.006, w=.0006, **k):
    """Painted outline of a tool on its board: the outline of each part of the tool, a little larger."""
    q = PBuf(); fn(q, seed, **k); x = unit(x); z = A(z, float); z = unit(z - x * (z @ x)); R = np.stack([x, np.cross(z, x), z], 1); a = np.arange(8) * np.pi / 4; o = np.stack([np.cos(a), np.sin(a)], 1) * grow
    for i, V in enumerate(q.V): h = hull2(V[:, :2]); h = hull2((h[:, None] + o[None]).reshape(-1, 2)); prism(b, h, (A(p, float) + z * (w + .00012 * i), R), .0011 + .00012 * i, mat, seed, grime=.3)
    return b
def skin_of(q, fr=((0, 0, 0), np.eye(3)), far=3.):
    """Surface of the finished buffer q seen along the frame's normal: point and normal at (u, v)."""
    V = np.concatenate(q.V); T = [tuple(int(i) for i in f if i >= 0) for F in q.F for f in F]; tree = BVHTree.FromPolygons([tuple(v) for v in V], T); O, R = A(fr[0], float), A(fr[1], float)
    def hit(u, v):
        p, n, _, _ = tree.ray_cast(tuple(O + R @ A([u, v, far])), tuple(-R[:, 2]), 4 * far)
        if p is None: raise ValueError(f"nothing to sew on at {u:.3f}, {v:.3f}")
        return A(p), A(n)
    return (lambda u, v: hit(u, v)[0]), (lambda u, v: hit(u, v)[1])
def top_of(q):
    """Like skin_of from above, but a ray that falls into a gap between two boards is tried again beside it."""
    fz, _ = skin_of(q)
    def f(x, y):
        H = []
        for dx, dy in ((0, 0), (0, .007), (0, -.007), (.007, 0), (-.007, 0), (0, .02), (0, -.02), (.02, 0), (-.02, 0)):
            if len(H) > 2 and max(H[0], H[1]) > max(H) - .02: break
            try: H.append(float(fz(x + dx, y + dy)[2]))
            except ValueError: pass
        if not H: raise ValueError("nothing below this point")
        m = max(H); return A([x, y, next(h for h in H if h > m - .02)])                          # a hit deep down in a gap does not count
    return f
def soft_nrm(nrm, e=.012): return lambda u, v: unit(sum(nrm(u + a, v + c) for a, c in ((0, 0), (e, 0), (-e, 0), (0, e), (0, -e))))
def lash(b, p0, p1, hx, hy, r, seed, mat=ROPE, u=X, rc=.005):
    """Cord wound tightly round a post of half section hx, hy (hx along u) from p0 to p1, tucked under itself at the end."""
    p0, p1 = A(p0, float), A(p1, float); L = float(np.linalg.norm(p1 - p0)); ax = (p1 - p0) / L; e = unit(A(u, float) - ax * (A(u, float) @ ax)); f = np.cross(ax, e); P, _ = rrect(hx + r * .95, hy + r * .95, rc + r, 4); n = len(P); turns = max(2, int(L / (r * 2.02))); k = np.arange(turns * n + 1); Q = P[k % n]
    tube(b, p0 + ax * (k / (turns * n) * L)[:, None] + Q[:, :1] * e + Q[:, 1:] * f, r, mat, 5, seed); c = (p0 + p1) / 2 + e * (hx + r * 1.9); return tube(b, [c - ax * L * .46, c - ax * L * .2 + f * r, c + ax * L * .2 - f * r, c + ax * L * .46], r * .9, mat, 5, seed + 1)
def usheet(b, G, UV, t, mat, seed, wet=0.):
    """Sheet of thickness t under the grid G with its own texture coordinates (a picture that covers the whole piece once)."""
    G, UV = A(G, float), A(UV, float); n, m = G.shape[:2]; d0, d1 = np.gradient(G, axis=0), np.gradient(G, axis=1); N = np.cross(d0, d1); N /= np.linalg.norm(N, axis=2)[..., None]; V = np.vstack([G.reshape(-1, 3), (G - N * t).reshape(-1, 3)]); uv = np.vstack([UV.reshape(-1, 2)] * 2); I = np.arange(n * m).reshape(n, m); q = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); F = [q, q[:, ::-1] + n * m]
    rim = np.r_[I[:-1, 0], I[-1, :-1], I[::-1, -1][:-1], I[0, ::-1][:-1]]; nx = np.roll(rim, -1); F.append(np.stack([rim + n * m, nx + n * m, nx, rim], 1)); F = np.vstack(F); U = uv[F].copy(); k = len(F) - len(rim); c = UV.reshape(-1, 2).mean(0); U[k:, :2] = c + (U[k:, :2] - c) * .985
    return b.add(V, F, U, vcol(V, seed, .35), mat)
def clearance(y=-.75, x=0.): return ("work place", (x, y, 0), (0, -1, 0))
def over_flat(b, x0, x1, y0, y1, z, L1, L2, mat, seed, t=.004, amp=.006, folds=2.2, nx=27, r=.012):
    """Cloth lying over a flat top (y0 front edge, y1 back edge, z upper side), hanging L1 down in front and L2 behind."""
    P = [(y0 - r, z - q) for q in np.linspace(L1, r, max(6, int(L1 / .035)))] + [(y0 - r * math.cos(k), z - r + r * math.sin(k) + t) for k in (.5, 1.1)] + [(q, z + t + .001) for q in np.linspace(y0 + .004, y1 - .004, max(4, int((y1 - y0) / .04)))] + [(y1 + r * math.cos(k), z - r + r * math.sin(k) + t) for k in (1.1, .5)] + [(y1 + r, z - q) for q in np.linspace(r, L2, max(5, int(L2 / .035)))]
    u = np.linspace(0, 1, nx); g = np.random.default_rng(seed); ph = g.uniform(0, 6, 3)
    def f(q, y, zz): k = min(1, max(0, z - r - zz) / .16); s = -1 if y < (y0 + y1) / 2 else 1; return (x0 + (x1 - x0) * (.5 + (q - .5) * (1 - .05 * k)) + .004 * math.sin(zz * 9 + ph[2]), y + s * amp * k * (1.4 + math.sin(q * folds * 6.283 + ph[0] + zz * 1.5) + .4 * math.sin(q * folds * 15 + ph[1])), zz + .004 * k * math.sin(q * 5 + ph[1]))
    return sheet(b, A([[f(q, y, zz) for y, zz in P] for q in u]), mat, seed, t)
