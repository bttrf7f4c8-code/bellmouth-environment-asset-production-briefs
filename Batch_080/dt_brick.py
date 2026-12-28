"""Brick storeys for the wall kit: full wall, window wall, the same with the last of its plaster, and the quoins of a corner."""
import math
import numpy as np
import orra_core as core
from orra_core import *
from orra_arch_materials import *
from orra_arch_parts import Ctx, wall, surround, quoins, bx, surf, prism, ZTop, damp
A = np.array; G2, HW, TB = 2., 3., .20; FR = frame((0, 0, 0), (0, -1, 0)); WO = dict(type="window", x0=.50, x1=1.50, z0=.90, z1=2.20)
CON = [("side_start", (0, 0, 0), (-1, 0, 0)), ("side_end", (G2, 0, 0), (1, 0, 0)), ("foot", (0, 0, 0), (0, 0, -1)), ("head", (0, 0, 3.), (0, 0, 1))]; PIV = "outer wall face on the grid line, left end, floor level"
HEAD = 2.993          # like the other walls of the kit: the head stays 7 mm below the floor boards at 3.00 m, so the two never lie in one plane
def head(b, top, low):
    """Lowers everything above `low` by the same amount, so that the highest point `top` ends at HEAD; the faces below stay."""
    b.V = [np.where(np.arange(3) == 2, V - (V[:, 2:] > low) * (top - HEAD), V) for V in b.V]; return b
def out(ctx, **k): head(ctx.b, HW, HW - .010); return dict(dict(buf=ctx.b, hulls=ctx.hulls, module=(G2, 0, HW), pivot=PIV, connections=CON, view=dict(az=-62, fill=.72), close=dict(at=(.7, 0, 1.7), dist=1.5, az=-64, pitch=6)), **k)
def close_(ctx, seed, gap=None):
    """Mortar faces at both ends, the head and the foot between the two shells: a storey that stands free or ends at a corner is not open. gap = doorway."""
    b = ctx.b; O, R = FR; bk = (O - R[:, 2] * .002, R); D = TB - .004; r = lambda u0, u1, v0, v1, k: prism(b, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], bk, D, GRIT, key_seed(seed, "cap", k), grime=.6)
    r(.001, .017, .002, HW - .017, 0); r(G2 - .017, G2 - .001, .002, HW - .017, 1); r(.001, G2 - .001, HW - .016, HW - .001, 2); F = [(.018, G2 - .018)] if gap is None else [(.018, gap[0] - .002), (gap[1] + .002, G2 - .018)]; [r(a, c, .002, .016, 3 + i) for i, (a, c) in enumerate(F)]
def band(ctx, x0, x1, z0, z1, pr, seed):
    """String course: long limestone blocks laid flat."""
    g = np.random.default_rng(seed); xs = np.r_[x0, x0 + (x1 - x0) * A([.29, .66]) + g.uniform(-.05, .05, 2), x1]
    for i, (a, c) in enumerate(zip(xs[:-1], xs[1:])): bx(ctx.b, FR, a + (.003 if i else 0), c - (.003 if i < 2 else 0), z0, z1, -.12, pr + g.uniform(-.002, .003), LIME, key_seed(seed, i), hewn=True, step=.35, r=.012, grime=.5)
def base(seed, ops): ctx = Ctx(seed); wall(ctx, FR, G2, 0, HW, "brick", ops, t=TB, z_ground=-3., z_eave=3.); band(ctx, 0, G2, -.005, .145, .030, key_seed(seed, "band")); close_(ctx, seed); return ctx
def full(seed): return out(base(seed, []), tiles=("x",), notes="Brick storey for the 2 m wall kit: 3.00 m high, 0.20 m thick, limestone string course at the foot, plastered inside. Outer face, pivot and grid as ORRA-0225_FullWall_2m, so timber, stone and brick panels can be mixed. Cover corners with ORRA-0225_BrickWall_CornerQuoins.")
def window(seed): ctx = base(seed, [WO]); surround(ctx, FR, WO, "brick"); return out(ctx, connections=CON + [("window", (1., 0, .90), (0, 1, 0))], close=dict(at=(1.1, 0, 2.1), dist=1.3, az=-64, pitch=-4), notes="Brick storey with a window opening 1.00 x 1.30 m, the same opening as ORRA-0227_WindowWall_2m: the frames, leaves and shutters of 0053 and 0054 fit. Flat arch of standing bricks, limestone sill.")
def coat(b, seed, ops, amount):
    """What is left of the plaster: a skin 12 mm thick with a broken edge. Built as a height field on a 25 mm grid whose rim runs exactly along the edge line."""
    st = .025; xs, zs = np.linspace(0, G2, 81), np.linspace(.15, HW, 115); X_, Z_ = np.meshgrid(xs, zs, indexing="ij"); P = np.stack([X_.ravel(), 0 * X_.ravel() + seed % 13, Z_.ravel()], 1); per = lambda s, sd, o: (1 - X_ / G2) * fbm3(P * s, sd, o).reshape(X_.shape) + X_ / G2 * fbm3((P - [G2, 0, 0]) * s, sd, o).reshape(X_.shape); f = .60 * per(1.1, seed % 97, 3) + .14 * per(6., seed % 89, 2) + .22 * sstep(.75, .15, Z_) + amount
    for o in ops: d = np.maximum(np.abs(X_ - (o["x0"] + o["x1"]) / 2) - (o["x1"] - o["x0"]) / 2 - .16, np.abs(Z_ - (o["z0"] + o["z1"]) / 2 - .06) - (o["z1"] - o["z0"]) / 2 - .19); f = np.maximum(f, -d * 1.2 + .02)
    V, F, idx, rim = [], [], {}, []; val = f.ravel(); n1 = len(zs); vid = lambda i, j: i * n1 + j
    def node(k):
        if k not in idx: idx[k] = len(V); V.append(P[k])
        return idx[k]
    def cut(p, q):
        k = (min(p, q), max(p, q))
        if k not in idx: t = val[k[0]] / (val[k[0]] - val[k[1]]); idx[k] = len(V); V.append(P[k[0]] * (1 - t) + P[k[1]] * t)
        return idx[k]
    for i in range(len(xs) - 1):
        for j in range(n1 - 1):
            q = [vid(i, j), vid(i + 1, j), vid(i + 1, j + 1), vid(i, j + 1)]
            for tri in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
                ins = [val[k] < 0 for k in tri]
                if not any(ins): continue
                poly = []; ed = []
                for a in range(3):
                    p, r = tri[a], tri[(a + 1) % 3]
                    if ins[a]: poly.append(node(p))
                    if ins[a] != ins[(a + 1) % 3]: poly.append(cut(p, r)); ed.append((poly[-1], ins[a]))
                for a in range(1, len(poly) - 1): F.append((poly[0], poly[a], poly[a + 1]))
                if len(ed) == 2: e0 = next(e for e, o in ed if o); e1 = next(e for e, o in ed if not o); rim.append((e0, e1))
    if not F: return
    V = A(V); F = A(F); rim = A(rim); g = noise3(V * 9 + 3.3, seed % 71); y = -(.0125 + .0025 * noise3(A(V) * 2.3, seed % 61) + .0008 * g); T = TILE_M[PLASTER]; W = V.copy(); W[:, 1] = y; uv = np.stack([V[:, 0], V[:, 2]], 1) / T
    e = np.zeros(len(V)); e[np.unique(rim)] = 1.; C = np.stack([.05 + 0 * e, .10 + 0 * e, .30 + .55 * e, .5 + 0 * e], 1); n = np.cross(W[F[:, 1]] - W[F[:, 0]], W[F[:, 2]] - W[F[:, 0]]); F = np.where((n[:, 1] > 0)[:, None], F[:, ::-1], F); keep = np.linalg.norm(n, axis=1) > 1e-9; F = F[keep]; b.add(W, F, uv[F], C, PLASTER)
    a, c = rim[:, 0], rim[:, 1]; L = np.linalg.norm(V[a] - V[c], axis=1) > 1e-5; a, c = a[L], c[L]; k = len(a); back = V.copy(); back[:, 1] = -.0005; Q = np.stack([W[a], W[c], back[c], back[a]], 1); m = Q.mean(1); nn = np.cross(Q[:, 1] - Q[:, 0], Q[:, 3] - Q[:, 0])          # skirt down to the bricks
    ix = np.clip(np.round(m[:, 0] / (xs[1] - xs[0])).astype(int), 1, len(xs) - 2); jz = np.clip(np.round((m[:, 2] - zs[0]) / (zs[1] - zs[0])).astype(int), 1, n1 - 2); gx, gz = f[ix + 1, jz] - f[ix - 1, jz], f[ix, jz + 1] - f[ix, jz - 1]; flip = nn[:, 0] * gx + nn[:, 2] * gz < 0; Q[flip] = Q[flip][:, ::-1]; I = np.arange(4 * k).reshape(k, 4); u4 = np.stack([Q[..., 0] + Q[..., 1], Q[..., 2] + Q[..., 1]], -1) / T; b.add(Q.reshape(-1, 3), I, u4, [.05, .1, .75, .5], PLASTER)
def window_plaster(seed): ctx = base(seed, [WO]); surround(ctx, FR, WO, "brick"); coat(ctx.b, 80227, [WO], -.10); return out(ctx, connections=CON + [("window", (1., 0, .90), (0, 1, 0))], close=dict(at=(.35, 0, 1.2), dist=1.1, az=-64, pitch=4), notes="As ORRA-0227_BrickWindowWall_2m, with the last of its lime plaster: a skin 12 mm thick with broken edges, the bricks show in between. The edges of the plaster meet those of ORRA-0225_BrickWall_PlasterRemains_2m only by chance: put a quoin strip, a downpipe or a climber between two of them if the change shows.")
def full_plaster(seed): ctx = base(seed, []); coat(ctx.b, 80225, [], -.06); return out(ctx, close=dict(at=(.9, 0, 1.4), dist=1.1, az=-64, pitch=4), notes="As ORRA-0225_BrickWall_2m, with the last of its lime plaster. The broken edges run through from its right to its left side, so several of these panels can stand side by side.")
def corner(seed):
    ctx = Ctx(seed); quoins(ctx, (0, 0), (1, 0), (0, 1), .150, HW, proud=.026)
    bx(ctx.b, FR, -.034, .30, -.004, .146, -.30, .036, LIME, key_seed(seed, "f"), hewn=True, step=.35, r=.012, grime=.5); ctx.hbox(-.034, .30, -.034, .30, 0, HW); head(ctx.b, max(float(V[:, 2].max()) for V in ctx.b.V), HW - .040)
    return dict(buf=ctx.b, hulls=ctx.hulls, pivot="outer edge of the corner, floor level; walls run along +X and +Y", module=(0, 0, HW), connections=[("foot", (0, 0, 0), (0, 0, -1)), ("head", (0, 0, HW), (0, 0, 1))], view=dict(az=-128, fill=.72), close=dict(at=(0, 0, 1.4), dist=1.2, az=-128, pitch=6), notes="Long and short limestone corner stones, one storey, 26 mm proud of the brick faces, with the corner stone of the string course. Stands over the corner of two brick panels; turn it by 90 degrees for the other corners.")
DO = dict(type="door", x0=.44, x1=1.56, z0=0., z1=2.24)
def door(seed):
    ctx = Ctx(seed); wall(ctx, FR, G2, 0, HW, "brick", [DO], t=TB, z_ground=-3., z_eave=3.); surround(ctx, FR, DO, "brick"); close_(ctx, seed, (DO["x0"], DO["x1"]))
    for i, (a, c) in enumerate(((0, DO["x0"] - .002), (DO["x1"] + .002, G2))): bx(ctx.b, FR, a, c, -.005, .145, -.12, .030, LIME, key_seed(seed, "band", i), hewn=True, step=.35, r=.012, grime=.5)
    bx(ctx.b, FR, DO["x0"] + .002, DO["x1"] - .002, -.095, .004, -TB + .004, .045, LIME, key_seed(seed, "step"), hewn=True, step=.30, r=.014, grime=.55, moss=.1)
    return out(ctx, connections=CON + [("door", (1., 0, 0), (0, 1, 0))], close=dict(at=(1.1, 0, 2.1), dist=1.4, az=-64, pitch=-4), notes="Brick storey with a doorway of 1.12 x 2.24 m, the same opening as ORRA-0228_DoorwayWall_2m: it takes the frame and leaf of ORRA-0041. Flat arch of standing bricks, worn limestone threshold, string course on both sides.")
def _gable(seed, right):
    """Half a brick gable, slope 3 : 4: outer face, plastered inner face, mortar bed under the roof boards."""
    ctx = Ctx(seed); b = ctx.b; h = (lambda u: .75 * (G2 - u)) if right else (lambda u: .75 * u); top = ZTop([(0, 1.494), (G2, .020)] if right else [(0, .020), (G2, 1.494)]); c = damp(ctx, FR, -6., 1.6); surf(ctx, FR, 0, G2, 0, 1, [], BRICK, .006, .3, c, 0., top, (0, 3.)); O, R = FR
    fi = (O + R @ A([G2, 0, -TB]), R @ np.diag([-1, 1, -1.])); surf(ctx, fi, 0, G2, 0, 1, [], PLASTER, .004, .6, lambda P: np.broadcast_to([.0, .0, .20, .52], (len(P), 4)), 0., ZTop([(G2 - u, z) for u, z in top.p[::-1]])); bk = (O - R[:, 2] * .002, R)
    q = [(0, top(0) - .016), (G2, top(G2) - .016), (G2, top(G2)), (0, top(0))]; prism(b, q, bk, TB - .004, GRIT, key_seed(seed, "bed"), grime=.6); u = .001 if right else G2 - .017; prism(b, [(u, .002), (u + .016, .002), (u + .016, top(u + .016) - .014), (u, top(u) - .014)], bk, TB - .004, GRIT, key_seed(seed, "end"), grime=.6); prism(b, [(.12 if not right else .002, .001), (G2 - .002 if not right else G2 - .12, .001), (G2 - .002 if not right else G2 - .12, .015), (.12 if not right else .002, .015)], bk, TB - .004, GRIT, key_seed(seed, "foot"), grime=.6)
    ctx.hulls.append([(x, y, z) for y in (0, TB) for x, z in (((0, 0), (G2, 0), (0, 1.49)) if right else ((0, 0), (G2, 0), (G2, 1.49)))]); return ctx
def _gable_out(ctx, right, **k):
    e, r = ((G2, 0, 0), (0, 0, 1.5)) if right else ((0, 0, 0), (G2, 0, 1.5)); s = 1 if right else -1
    return dict(dict(buf=ctx.b, hulls=ctx.hulls, module=(G2, 0, 1.5), pivot="outer wall face, lower left corner, on the wall head", connections=[("eave", e, (s, 0, 0)), ("ridge", r, (-s, 0, 0)), ("foot", (1., 0, 0), (0, 0, -1))], view=dict(az=-62, fill=.72, ground_z=-1.5), close=dict(at=(.45 if right else 1.55, 0, .6), dist=1.5, az=-62, pitch=6)), **k)
def gable_l(seed): return _gable_out(_gable(seed, False), False, notes="Left half of a brick gable, 2.00 m long and 1.50 m high, slope 3 : 4 as all roofs of this kit, plastered inside. Two halves close a house 4 m deep. The brick courses run on from the panel below.")
def gable_r(seed): return _gable_out(_gable(seed, True), True, notes="Right half of a brick gable, 2.00 m long and 1.50 m high, slope 3 : 4 as all roofs of this kit, plastered inside. Goes beside ORRA-0229_BrickGable_LeftHalf_2m.")
def timber_r(seed):
    """The timber gable of the kit, mirrored in its geometry, so that no negative scale is needed in the engine."""
    import ak_build_a as K; q = K.gable(seed); b = q["buf"]; b.deform(lambda V: V * [-1., 1., 1.] + [G2, 0, 0])
    for i, (f, u) in enumerate(zip(b.F, b.U)): o = np.where(f[:, 3:] >= 0, [[3, 2, 1, 0]], [[2, 1, 0, 3]]); b.F[i] = np.take_along_axis(f, o, 1); b.U[i] = np.take_along_axis(u, o[..., None], 1)
    q["hulls"] = [[(G2 - x, y, z) for x, y, z in h] for h in q["hulls"]]; q.update(view=dict(az=-60, ground_z=-1.5, fill=.76), connections=[("eave", (G2, 0, 0), (1, 0, 0)), ("ridge", (0, 0, 1.5), (-1, 0, 0)), ("foot", (1, 0, 0), (0, 0, -1))], close=dict(at=(.45, 0, .6), az=-62, pitch=6, dist=1.6), notes="Right half of the boarded gable. ORRA-0229_GablePanel_2m is the left half only and had to be mirrored by scale; use this piece instead."); return q
