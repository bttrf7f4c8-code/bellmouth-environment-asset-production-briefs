"""Garden gate of braced boards with its posts, and a gently curved flag path."""
from way_base import *
from cs_paint import P_GREEN
from roads_v1 import lay_slabs, bed_colour, slab_layout
from orra_core import field, tile_clips, split_len, courses, rect, fbm3, GRIT, LIME
I3 = np.eye(3)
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

def ring(b, c, R, r, axis, mat, seed, n=26, seg=8): B_ = basis(unit(axis)); a = np.linspace(0, 2 * math.pi, n + 1); tube(b, [A(c, float) + R * (B_[:, 0] * math.cos(t) + B_[:, 1] * math.sin(t)) for t in a], r, mat, seg, seed, grime=.6)
A = np.array; TK = dict(r=.005, amp=.0013, step=(.16, .04, .04), grime=.6)
GW, GH = 1.06, 1.62                                                       # leaf: width, height at the hinge side
def top(x): return GH + .16 * math.sin(math.pi * min(max(x / GW, 0), 1)) ** 1.2
def gate_leaf(seed):
    """Boards on ledges with two braces that rise from the hinges; front towards -Y, hinge axis at the origin."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); g = np.random.default_rng(seed); n = 8; w = GW / n; t = .024; yb = .0
    for i in range(n):
        x = w * (i + .5); z1 = top(x) + g.uniform(-.002, .002); z0 = .0 + g.uniform(0, .006); q = PBuf(); beam(q, (x, yb - t / 2, z0), (x, yb - t / 2, z1), t * g.uniform(.94, 1.04), w - .005, P_GREEN, K("b", i), up=X, **TK); f = np.vectorize(top); q.deform(lambda V: V + np.stack([0 * V[:, 0], 0 * V[:, 0], (f(V[:, 0]) - top(x)) * sstep(z1 - .12, z1 - .02, V[:, 2])], 1)); b.merge(q)          # heads sawn along the curve
    Z_ = (.20, .84, 1.46)
    for i, z in enumerate(Z_): beam(b, (.012, .0165, z), (GW - .012, .0165, z), .033, (.125, .115, .115)[i], P_GREEN, K("l", i), up=Z, **TK)          # ledges on the back
    for i, (a, c) in enumerate(((Z_[0], Z_[1]), (Z_[1], Z_[2]))): p, q = A([.10, .0150, a + .066]), A([GW - .11, .0150, c - .064]); beam(b, p, q, .030, .098, P_GREEN, K("br", i), up=np.cross(Y, unit(q - p)), **TK)
    for i, z in enumerate((Z_[0], Z_[2])):
        beam(b, (-.012, -t - .004, z), (.66, -t - .004, z), .007, .042, IRON, K("s", i), up=Z, r=.002, step=.12, amp=.0005, grime=.75); lathe(b, [(0, 0), (.030, 0), (.030, .007), (0, .007)], (.675, -t - .001, z), -Y, 18, IRON, K("e", i), grime=.7); [bolt(b, (x, -t - .008, z), -Y, .010, K("n", i, x)) for x in (.07, .24, .42, .60)]; rod(b, (-.020, -t + .006, z - .036), (-.020, -t + .006, z + .036), .0125, IRON, K("k", i), 14, grime=.7)
    zl = .98; lathe(b, [(0, 0), (.040, 0), (.040, .004), (.014, .010), (.013, .020), (0, .021)], (GW - .10, -t, zl), -Y, 20, IRON, K("r"), grime=.7); ring(b, (GW - .10, -t - .020, zl - .040), .040, .0055, unit(A([0, 1., .16])), IRON, K("q"), n=26, seg=8); beam(b, (GW - .27, .048, zl), (GW + .045, .048, zl), .012, .034, IRON, K("la"), up=Z, r=.002, step=.1, amp=.0004, grime=.7); [beam(b, (x, .033, zl - .035), (x, .033, zl + .035), .050, .010, IRON, K("lk", x), up=X, r=.0015, step=.1, amp=.0003, grime=.7) for x in (GW - .055,)]
    for x in np.linspace(.07, GW - .07, 8):
        for z in Z_: bolt(b, (x, -t, z + .030 * (1 if int(x * 50) % 2 else -1)), -Y, .0055, K("m", x, z)) if not (z in (Z_[0], Z_[2]) and x < .72) else None
    return res(b, hulls=[box_hull(-.02, GW, -t - .01, .036, 0, GH + .16)], pivot="hinge axis at the ground, the leaf runs along +X, front towards -Y", connections=[("hinge", (0, 0, 0), (-1, 0, 0)), ("latch", (GW, 0, zl), (1, 0, 0))], view=dict(az=-68, fill=.72, eye=1.35, ring=False), close=dict(at=(.42, .0, 1.30), dist=1.15, pitch=6, az=-66), notes="Garden gate leaf of eight boards, 1.06 x 1.78 m, dark green paint, three ledges and two braces on the back, two long strap hinges, ring handle and latch. Turn it about its origin to open it. Fits ORRA-0215_GardenGate_PostPair_Green.")
def post_pair(seed):
    """Two posts with weathered caps, hinge pins, latch keep and a worn threshold stone between them."""
    b = PBuf(); K = lambda *k: key_seed(seed, *k); W = GW + .035; h = []
    for i, x in enumerate((-.095, W + .075)):
        beam(b, (x, .0, -.35), (x, .0, 1.86), .140, .140, P_GREEN, K("p", i), up=Y, r=.010, amp=.002, step=(.16, .05, .05), grime=.65); block(b, (.205, .205, .040), (x, .0, 1.878), np.eye(3), P_GREEN, K("c", i), r=.008, step=(.05, .05, .02), amp=.0012, grime=.6); lathe(b, [(0, 0), (.080, 0), (.062, .030), (.034, .052), (.026, .066), (.044, .084), (.050, .108), (.038, .134), (0, .146)], (x, 0, 1.897), Z, 24, P_GREEN, K("f", i), grime=.55); h.append(box_hull(x - .07, x + .07, -.07, .07, -.35, 2.04))
    for z in (.20, 1.46): beam(b, (-.050, -.018, z - .044), (-.012, -.018, z - .044), .022, .014, IRON, K("g", z), up=Z, r=.002, step=.1, amp=.0004, grime=.7)
    beam(b, (W + .013, .048, .945), (W + .013, .048, 1.015), .045, .012, IRON, K("k"), up=X, r=.002, step=.1, amp=.0004, grime=.7); hew(b, (W + .02, .30, .16), (W / 2 - .01, .0, -.092), np.eye(3), LIME, K("t"), r=.022, amp=.004, chips=.014, moss=.25, grime=.6); h.append(box_hull(-.02, W, -.15, .15, -.17, -.012))
    return res(b, hulls=h, pivot="hinge axis of the leaf at the ground, posts along X, front towards -Y", connections=[("leaf", (0, 0, 0), (1, 0, 0)), ("wall left", (-.165, 0, 0), (-1, 0, 0)), ("wall right", (W + .145, 0, 0), (1, 0, 0))], view=dict(az=-66, fill=.66, eye=1.4, ground_z=-.16), close=dict(at=(-.09, -.05, 1.85), dist=1.0, pitch=8, az=-60), notes="Posts for ORRA-0215_GardenGate_BracedLeaf_Green: 1.10 m clear, 2.04 m high with turned caps, stone threshold. Same origin and turn as the closed leaf. The posts go 0.35 m into the ground.")
R_, PHI = 4., math.pi / 8; ARC = R_ * PHI
def bend(V): f = V[:, 0] / R_; q = R_ - V[:, 1]; return np.stack([np.sin(f) * q, R_ - np.cos(f) * q, V[:, 2]], 1)
def path_curve(seed):
    """Flags laid in rows across the path, then bent round the arc, so that joints fan out as a mason would cut them."""
    b = Buf(); q = Buf(); field(q, 0, ARC, -1, 1, .05, lambda X, Y: -.020 + .006 * fbm3(np.stack([X.ravel() * 6, Y.ravel() * 6, 0 * X.ravel()], 1), 911, 2).reshape(X.shape) * sstep(0, .15, X) * sstep(ARC, ARC - .15, X), GRIT, bed_colour(2., 912), skirt=.08); P = []; g = np.random.default_rng(seed); x = 0.; rows = split_len(ARC, .28, .46, g)
    for k, h in enumerate(rows): [P.append((rect(x, x + h, a, c), sid)) for a, c, _, _, sid in courses(2., [h], .34, .78, key_seed(seed, k), 0, 0, False, -1.)]; x += h
    lay_slabs(q, P); b.merge(q.deform(bend)); e = bend(A([[ARC, 0, 0]]))[0]
    return dict(buf=b, hulls=[[tuple(p) for p in bend(A([(x, y, z) for x in (ARC * i / 2, ARC * (i + 1) / 2) for y in (-1, 1) for z in (-.12, 0)], ))] for i in (0, 1)], pivot="middle of the start edge, z = 0 at the walking surface, path towards +X, bend to the left (+Y)", connections=[("start", (0, 0, 0), (-1, 0, 0)), ("end", tuple(np.round(e, 4)), (round(math.cos(PHI), 5), round(math.sin(PHI), 5), 0))], view=dict(ground_z=-.03, fill=.68), close=dict(dist=1.5), notes="Gentle bend of the 2 m flag path: 22.5 degrees at 4.0 m radius of the middle line, 1.571 m long. Four pieces make a right angle. For a bend to the right set the piece the other way round. Joins ORRA-0102_FlagPath_A and _B (their edges at x = -1 and +1) and the wedge pieces.")
