"""Shared parts of the small and the large wayfinding set (Batch_043): boards, letters, posts, lattice iron, digit plates, flags."""
from civ_base import *
from civ_base import path
import orra_signs
from orra_letters import *
from orra_signs import FIELD, MAPSHEET, FLAG, SBLUE, SGREEN, RED, SK, SI, field, planks, frame4, footstone, civic, _ring, grass_tufts
flagcloth = orra_signs.cloth
CAT = "Wayfinding and civic identity"
WV = dict(az=-108, eye=1.55, fill=.86)
GND = "centre of the foot at ground level; the sign faces -Y (Unreal: +Y)"
WALL = "centre of the back on the wall line y = 0; the sign faces -Y (Unreal: +Y)"
SB = dict(step=(.24, .06, .06), r=.006, amp=.0010, chips=.002, grime=.40)                 # long planed boards

def hip(b, c, w, h0, w1, h1, mat, seed, moss=0., grime=.5):
    """Square cap: a straight part of width w and height h0, then four slopes up to width w1."""
    c = A(c, float); block(b, (w, w, h0), c + [0, 0, h0 / 2], mat=mat, seed=seed, r=min(.004, h0 * .3), step=w, amp=0., moss=moss, grime=grime); q = Buf(); block(q, (1., 1., 1.), (0, 0, .5), mat=mat, seed=seed + 1, r=.004, step=.25, amp=0., moss=moss, grime=grime)
    q.deform(lambda V: np.c_[V[:, :2] * (w + (w1 - w) * V[:, 2:]), V[:, 2] * h1 + h0 - .001] + c); return b.merge(q)
def arrow_board(b, c, L, h, t, mat, seed, tip=.16, rim=None):
    """Pointed board along +X, straight at the back."""
    P = [(-L / 2, -h / 2), (L / 2 - tip, -h / 2), (L / 2, 0), (L / 2 - tip, h / 2), (-L / 2, h / 2)]; c = A(c, float); prism(b, P, (c + [0, -t / 2, 0], XZY), t, mat, seed, grime=.35)
    if rim:
        for s in (-1, 1): M = plane(c + [0, s * t / 2, 0], (0, s, 0)); q = [(p[0] * -s, p[1]) for p in P]; k = PBuf(); [raised(k, M, [tuple(A(a) * (1 - .035 / max(abs(A(a)).max(), .01) * 0) * [.965, .84]), tuple(A(d) * [.965, .84])], .011, .006, key_seed(seed, s, i), rim, 0., 6, .0015 + .0003 * (i % 3)) for i, (a, d) in enumerate(zip(q, q[1:] + q[:1]))]; b.merge(k)
    return b
def rock(b, c, size, yaw, tilt, seed, mat=LIME, moss=.2):
    """Split field stone: a box cut by random planes, edges slightly rounded, so it has flat faces and corners."""
    g = np.random.default_rng(seed); q = Buf(); block(q, (2., 2., 2.), (0, 0, 0), mat=mat, seed=seed, r=.16, step=.20, amp=0., moss=moss); N = np.array([unit([math.cos(t), math.sin(t), g.uniform(-.55, .55)]) for t in g.uniform(0, 6.283, 7)]); d = g.uniform(.78, 1.10, 7); o = g.uniform(-9, 9, 3)
    def f(V):
        for n_, k in zip(N, d): e = V @ n_ - k; V = V - np.maximum(e, 0)[:, None] * n_ * .95
        return V * (1 + .05 * noise3(V * 1.3 + o, seed % 61))[:, None] * A(size) * .5 * 1.12
    q.U = [u * float(np.mean(size)) * .56 for u in q.U]; q.deform(f); return b.merge(q.xform(rot("z", yaw) @ rot("x", tilt), A(c, float)))
def digit_tile(b, ch, c, seed):
    """Glazed tile 9.4 x 15 cm with one raised digit; c = centre of its back."""
    c = A(c, float); block(b, (.094, .012, .150), c + [0, -.006, 0], mat=CREAM, seed=seed, r=.004, step=(.03, .02, .04), amp=.0004, grime=.25); ch and word(b, ch, c + [0, -.012, 0], .095, seed, GLAZE, t=.0075, w=.155); return b
def flag_grid(W=2.10, H=1.40, nu=43, nv=17, wave=1.):
    u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij"); am = wave * (u ** .75); x = u * W * (1 - .035 * wave); y = am * (.150 * np.sin(u * 8.2 - .9 + v * .9) + .055 * np.sin(u * 15.5 + v * 2.6 + 1.)); z = v * H - H - wave * (.16 * u ** 1.6 + .030 * u * np.sin(u * 8 + v * 3)); return np.stack([x, y, z], -1)
def column(b, z0, z1, r0, r1, seed, mat=GIRON, flutes=12, n=48):
    """Fluted cast column with rings; z0 to z1, radius r0 at the foot, r1 at the top."""
    H = z1 - z0; f = lambda t, r: r * (1 - .045 * (.5 + .5 * np.cos(flutes * t))); rr = lambda q: r0 + (r1 - r0) * q
    lathe(b, [(0, z0), (r0 * 2.2, z0), (r0 * 2.2, z0 + .05), (r0 * 1.9, z0 + .08), (r0 * 1.75, z0 + .16), (r0 * 1.35, z0 + .30), (r0 * 1.42, z0 + .33), (r0 * 1.42, z0 + .36), (r0 * 1.10, z0 + .40), (0, z0 + .40)], n=32, mat=mat, seed=seed, closed=False)
    lathe(b, [(0, z0 + .39)] + [(rr(q), z0 + .39 + (H - .60) * q) for q in np.linspace(0, 1, 9)] + [(0, z1 - .21)], n=n, mat=mat, seed=seed + 1, closed=False, rfn=f)
    for q, h in ((.30, .05), (.985, .06)): z = z0 + .39 + (H - .60) * q; lathe(b, [(0, z - h / 2), (rr(q) * 1.12, z - h / 2), (rr(q) * 1.42, z - h * .2), (rr(q) * 1.42, z + h * .2), (rr(q) * 1.12, z + h / 2), (0, z + h / 2)], n=28, mat=mat, seed=seed + 2, closed=False)
    return lathe(b, [(0, z1 - .22), (r1 * 1.05, z1 - .22), (r1 * 1.15, z1 - .12), (r1 * 1.9, z1 - .04), (r1 * 2.0, z1 - .02), (r1 * 2.0, z1), (0, z1)], n=28, mat=mat, seed=seed + 3, closed=False)
def steps8(b, R0, n, h, seed, dr=.30):
    """Eight-sided stone steps; returns the top height."""
    for k in range(n): octa(b, R0 - k * dr, k * h - (.25 if k == 0 else .02), (k + 1) * h, key_seed(seed, "st", k), LIME, .015)
    return n * h
def planar(b, m0, ax, mat):
    """Straight texture grain on round sheet metal: UVs from two axes for all parts added since m0."""
    off = sum(len(v) for v in b.V[:m0])
    for i in range(m0, len(b.V)): f = b.F[i] - off; b.U[i] = np.where(f[..., None] >= 0, b.V[i][np.maximum(f, 0)][..., list(ax)] / TILE_M[mat], 0.); off += len(b.V[i])
def core_(b, w, z0, z1, x=0., y=0.): return block(b, (2 * w, 2 * w, z1 - z0), (x, y, (z0 + z1) / 2), mat=GRIT, seed=1, r=.004, step=.2, amp=0.)          # closes the view through open joints
def words(b, text, x, z, y, h, seed, mat=WAX, both=False, yb=None, **k):
    """Line of capitals on the front at y; both = also on the back at yb."""
    word(b, text, (x, y, z), h, seed, mat, **k)
    if both: word(b, text, (x, yb, z), h, seed + 1, mat, (0, 1, 0), **k)
    return b
def lattice(b, P0, P1, H, n, seed, up=Z, dep=.05, w=.050, web=.032, mat=GIRON, ends=True):
    """Riveted lattice girder from P0 to P1 (axis of the lower chord), depth H towards `up`: two chords, posts and crossed flats."""
    P0, P1, u = A(P0, float), A(P1, float), unit(up); d = unit(P1 - P0); s = unit(np.cross(d, u)); L = np.linalg.norm(P1 - P0); f = lambda a, v, o=0.: P0 + d * L * a + u * H * v + s * o
    [beam(b, f(0, v), f(1, v), dep, w, mat, key_seed(seed, "c", v), up=u, **KG) for v in (0, 1)]
    for i in range(n + 1):
        if ends or 0 < i < n: a = np.clip(i / n, w / 2 / L, 1 - w / 2 / L); beam(b, f(a, 0) + u * w * .45, f(a, 1) - u * w * .45, dep * .8, web, mat, key_seed(seed, "p", i), up=d, **KG)
    for i in range(n):
        for k, (v0, v1) in enumerate(((.0, 1.), (1., .0))): o = (k - .5) * .011; q0, q1 = f((i + .04) / n, v0, o), f((i + .96) / n, v1, o); beam(b, q0, q1, .007, web, mat, key_seed(seed, "x", i, k), up=np.cross(unit(q1 - q0), s), r=.0015, step=.3, amp=0., grime=.45)
        dome_boss(b, f((i + .5) / n, .5, .009), s, .016, key_seed(seed, "r", i), mat); dome_boss(b, f((i + .5) / n, .5, -.009), -s, .016, key_seed(seed, "q", i), mat)
    return f
def arrowpts(L, h, tip): return [(-L / 2, -h / 2), (L / 2 - tip, -h / 2), (L / 2, 0), (L / 2 - tip, h / 2), (-L / 2, h / 2)]
def outline(b, P, y, seed, mat=WAX, w=.012, t=.006, n=(0, -1, 0), c=(0, 0, 0), k=6):
    """Raised line round a closed figure (x, z) on the plane at y."""
    M = plane(A(c, float) + [0, y, 0], n); s = 1 if n[1] < 0 else -1; Q = [(p[0] * s, p[1]) for p in P]
    for i, (p, q) in enumerate(zip(Q, Q[1:] + Q[:1])): raised(b, M, [p, q], w, t, key_seed(seed, i), mat, 0., k, .0012 + .0003 * (i % 3))
    return b
def disc(b, c, n, R, t, mat, seed, seg=48, r=.004, **k):
    """Round plate, back at c, face looking along n."""
    return lathe(b, [(0, 0), (R - r, 0), (R, r), (R, t - r), (R - r, t), (0, t)], c, n, seg, mat, seed, closed=False, **{**dict(grime=.4), **k})
def striped(b, p0, p1, w, d, mats, L, seed, up=Y, **k):
    """Square pole painted in bands of length L."""
    p0, p1 = A(p0, float), A(p1, float); D = np.linalg.norm(p1 - p0); n = max(1, int(round(D / L)))
    for i in range(n): beam(b, p0 + (p1 - p0) * i / n, p0 + (p1 - p0) * (i + 1) / n, w, d, mats[i % len(mats)], key_seed(seed, i), up=up, **{**SK, "chips": 0., **k})
    return b
def bands(b, x, y, r, rows, seed):
    """Paint bands on a round pole: rows = (z0, height, material)."""
    for z0, h, m in rows: lathe(b, [(r * .8, 0), (r + .001, 0), (r + .002, .004), (r + .002, h - .004), (r + .001, h), (r * .8, h)], (x, y, z0), n=26, mat=m, seed=key_seed(seed, z0), grime=.35)
    return b
def cap4(b, c, w, h0, over, h1, mat, seed, **k): return hip(b, c, w + 2 * over, h0, w * .14, h1, mat, seed, **k)
def pier(b, x, y, w, z0, hs, seed, cap=.10, over=.045, moss=.25):
    """Square pier of hewn courses, bond changed from course to course. Returns the top."""
    core_(b, w / 2 - .035, z0, z0 + sum(hs), x, y); z = z0
    for i, h in enumerate(hs):
        a = .56 if i % 2 else .44
        for k, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
            L = (w * a, w * (1 - a)) if k % 2 == 0 else (w * (1 - a), w * a); block(b, (L[0] - .006, L[1] - .006, h - .006), (x + sx * (w - L[0]) / 2, y + sy * (w - L[1]) / 2, z + h / 2), mat=LIME, seed=key_seed(seed, i, k), r=.014, step=.07, amp=.004, chips=.012, moss=moss if i < 2 else .08)
        z += h
    if cap: block(b, (w + 2 * over, w + 2 * over, cap), (x, y, z + cap / 2), mat=LIME, seed=key_seed(seed, "cap"), r=.020, step=.07, amp=.004, chips=.010, moss=.2); z += cap
    return z
def rowfield(b, x0, x1, z0, z1, y, rows, cols, seed, frame=OILED, card=FIELD, gap=.010, fw=.022):
    """Grid of empty writing fields between thin strips; cols = widths in parts."""
    c = np.r_[0, np.cumsum(cols)] / np.sum(cols) * (x1 - x0) + x0; r = np.linspace(z0, z1, rows + 1)
    for i in range(rows):
        for j in range(len(cols)): field(b, ((c[j] + c[j + 1]) / 2, y - .004, (r[i] + r[i + 1]) / 2), c[j + 1] - c[j] - gap, r[i + 1] - r[i] - gap, key_seed(seed, i, j), mat=card, t=.003)
    [beam(b, (x0, y - .006, z), (x1, y - .006, z), .012, fw, frame, key_seed(seed, "h", z), **SK) for z in r]; [beam(b, (x, y - .0055, z0), (x, y - .0055, z1), fw, .011, frame, key_seed(seed, "v", x), up=Y, **SK) for x in c]
    return b
def pennant(b, p, L, h, seed, mat=RED, wave=.05, n=15):
    """Narrow streamer flying along +X from the point p."""
    u = np.linspace(0, 1, n); G = [[(p[0] + L * a, p[1] + wave * a ** .7 * math.sin(a * 7 + .4 * v), p[2] + (v - .5) * h * (1 - .82 * a) - .06 * L * a * a) for v in (0, .5, 1)] for a in u]; return flagcloth(b, A(G, float), mat, seed, .002)
def book3d(b, c, w, h, seed, n=(0, -1, 0)):
    """Open book standing upright: two covers, two curved page blocks."""
    c = A(c, float); q = PBuf()
    for d in (-1, 1):
        t = np.linspace(0, 1, 9); P = np.stack([d * (.004 + t * w / 2), -.010 - .028 * w * 4 * t * (1 - t) - .05 * t * w * .4, 0 * t], 1); T = np.gradient(P, axis=0); N_ = nrm(np.cross(T, Z)); sweep(q, P, np.repeat(Z[None], 9, 0), N_, h * .92, .030 * w * 2, CREAM, key_seed(seed, d), 8, 9., .3); sweep(q, P + A([d * .010, .034 * w + .006, 0]), np.repeat(Z[None], 9, 0), N_, h, .014, LEATHER, key_seed(seed, "c", d), 8, 7., .4)
        [raised(q, plane((d * w * .27, -.034 - .055 * w, 0)), [(-w * .15, z * h), (w * .15 * (1 if k % 3 else .6), z * h)], .012 * h * 1.4, .004, key_seed(seed, "l", d, k), STOVE, 0., 6, .001) for k, z in enumerate(np.linspace(-.30, .30, 6))]
    M = np.stack([np.cross(-A(n, float), Z) * -1, -A(n, float), Z], 1); return b.merge(q.xform(M if np.linalg.det(M) > 0 else M * [-1, 1, 1], c))
def oval_link(b, p0, p1, sag, r, seed, n=60): t = np.linspace(0, 1, n); P = A(p0, float) + (A(p1, float) - A(p0, float)) * t[:, None]; P[:, 2] -= sag * 4 * t * (1 - t); return chain(b, P, r, seed)
def horns(b, c, R, H, r, seed, mat=GIRON, y=0.):
    """Pair of tall curved horns, the crest of the harbour bell tower in the owner's picture."""
    for s in (-1, 1): t = np.linspace(0, 1, 18); P = np.stack([s * R * np.sin(t * 2.35) * (1 - .10 * t), 0 * t + y, H * t ** 1.05], 1) + A(c, float); tube(b, P, r * (1.05 - .86 * t ** 1.4), mat, 12, key_seed(seed, s), grime=.45)
    return b
