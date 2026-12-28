"""Woods for the distance made of tree pictures: every tree is a pair of crossed cards with pictures of a finished tree of this library (bake_tree_cards.py).

Takes the place of the round crowns of ORRA-1162_FarTrees_BroadGroup and ORRA-1140_FarHill_Wooded300m. Each card is a front and a back 6 cm apart, so that both sides carry their own normals: 8 triangles a tree."""
import json
from orra_props import PBuf
from orra_flora import *
from orra_fittings import res
import orra_core as core, ft_base as ft
A = np.array; Z = A([0, 0, 1.]); HERE = os.path.dirname(os.path.abspath(__file__)); INFO = json.load(open(f"{HERE}/tree_cards.json")); CARDS = INFO["trees"]
def _baked(out):
    if not os.path.exists(f"{out}/T_BM_TreeCards_BC.png"): raise SystemExit("T_BM_TreeCards is missing: run bake_tree_cards.py first")
TREES = register_material("M_BM_TreeCards", 1., _baked, kind="masked", color=(.10, .14, .05)); core.PICTURES.add("M_BM_TreeCards")
_plain = core.get_material
def _material(name, texdir):
    """Pictures only: cut out by the alpha of the colour map, a little sun through the leaves (Unreal: Masked, Two Sided Foliage)."""
    old = bpy.data.materials.get(name); m = _plain(name, texdir)
    if old is None and name == TREES:
        N, L = m.node_tree.nodes, m.node_tree.links; P = next(n for n in N if n.type == "BSDF_PRINCIPLED"); O = next(n for n in N if n.type == "OUTPUT_MATERIAL"); al = P.inputs["Alpha"].links[0].from_socket; L.remove(P.inputs["Alpha"].links[0]); src = P.inputs["Base Color"].links[0].from_socket
        g = N.new("ShaderNodeMix"); g.data_type = "RGBA"; g.blend_type = "MULTIPLY"; g.inputs[0].default_value = 1.; L.new(src, g.inputs[6]); g.inputs[7].default_value = (1.7, 1.6, .8, 1); T = N.new("ShaderNodeBsdfTranslucent"); L.new(g.outputs[2], T.inputs[0]); M = N.new("ShaderNodeMixShader"); M.inputs[0].default_value = .30; L.new(P.outputs[0], M.inputs[1]); L.new(T.outputs[0], M.inputs[2])
        c = N.new("ShaderNodeMath"); c.operation = "GREATER_THAN"; c.inputs[1].default_value = .4; L.new(al, c.inputs[0]); X = N.new("ShaderNodeBsdfTransparent"); K = N.new("ShaderNodeMixShader"); L.new(c.outputs[0], K.inputs[0]); L.new(X.outputs[0], K.inputs[1]); L.new(M.outputs[0], K.inputs[2]); L.new(K.outputs[0], O.inputs[0])
    return m
core.get_material = _material
H_ = {k: v["views"][0]["top_m"] / 1.02 for k, v in CARDS.items()}                          # natural height in metres
W_ = {k: max(w["half_width_m"] for w in v["views"]) for k, v in CARDS.items()}
def cards(b, P, kinds, H, yaw, tint, wide=1., low=.0, sides=2):
    """P (n x 3) foot points, H heights in metres, yaw in radians, tint 0..1 = brightness (vertex alpha)."""
    P = np.asarray(P, float); n = len(P); wide = np.broadcast_to(wide, n); low = np.broadcast_to(low, n); V, U, N, K, W = [], [], [], [], []; g = np.random.default_rng(n * 7 + 3)
    for i in range(n):
        k = kinds[i]; s = H[i] / H_[k]
        for q, w in enumerate(CARDS[k]["views"]):
            a = yaw[i] + q * math.pi / 2; r = A([math.cos(a), math.sin(a), 0]); f = A([r[1], -r[0], 0]); m, h, S_ = w["middle_m"], w["half_width_m"] * 1.02, w["size_m"]; h = min(h, S_ / 2 * .995); z0 = max(w["bottom_m"], -.02 * S_) + low[i] * H_[k]; z1 = min(w["top_m"], w["bottom_m"] + S_ * .998)
            uv = [((w["cell"][0] + (u - m + S_ / 2) / S_) / 4, 1 - (w["cell"][1] + 1 - (z - w["bottom_m"]) / S_) / 4) for u, z in ((m - h, z0), (m + h, z0), (m + h, z1), (m - h, z1))]; C_ = [P[i] + r * u * s * wide[i] + Z * z * s for u, z in ((m - h, z0), (m + h, z0), (m + h, z1), (m - h, z1))]
            for sg in (1, -1)[:sides]:
                o = [c + f * sg * .03 for c in C_]; nn = [nrm(f * sg * .38 + r * e * .72 + Z * t) for e, t in ((-1, .12), (1, .12), (1, 1.), (-1, 1.))]; j = (0, 1, 2, 3) if sg > 0 else (1, 0, 3, 2); V += [o[x] for x in j]; U += [uv[x] for x in j]; N += [nn[x] for x in j]; K += [(0, 0, 0, float(np.clip(tint[i] + q * .02, 0, 1)))] * 4; W += [((.0, .0, .5, .5)[x], g.random() * 0 + i * .618 % 1.) for x in j]
    F = np.arange(len(V)).reshape(-1, 4); return b.add(A(V), F, A(U)[F], A(K), TREES, n=A(N), w=A(W))
VIEW = dict(sun=True)
def single(key, num):
    def fn(seed):
        b = PBuf(); cards(b, [(0, 0, 0)], [key], [H_[key]], [0.], [.5]); return res(b, (), pivot="foot of the trunk at ground level, same place and size as the tree it shows", view=dict(az=-60, fill=.84, eye=1.7, ring=False), close=dict(at=(0, 0, H_[key] * .62), dist=H_[key] * .75, az=-60, pitch=4),
            notes=f"Two crossed cards with pictures of {CARDS[key]['source'].split('/')[1]} from two sides, {H_[key]:.1f} m high, 8 triangles. For distances beyond about 80 m, as the last level of detail of that tree. From straight above it is only a cross.")
    return fn
# ---------------------------------------------------------------- mixed woods
MIX = (("oak", .36, (9.5, 13.)), ("young", .24, (8., 13.)), ("spread", .10, (7.5, 9.5)), ("rockpine", .09, (10., 15.)), ("saltpine", .09, (8., 12.)), ("shrub", .12, (3., 5.)))
def pick(g, n, mix=MIX):
    p = A([m[1] for m in mix]); j = g.choice(len(mix), n, p=p / p.sum()); return [mix[i][0] for i in j], A([g.uniform(*mix[i][2]) for i in j])
def scatter(g, inside, box, d0, d1=None, tries=26):
    """Points with a smallest distance d0 (uneven: up to d1), in the box, where inside(x, y) says yes."""
    d1 = d1 or d0; x0, x1, y0, y1 = box; cell = d0; G, P = {}, []; n = int((x1 - x0) * (y1 - y0) / d0 ** 2 * tries / 6); C_ = np.c_[g.uniform(x0, x1, n), g.uniform(y0, y1, n)]; ok = inside(C_[:, 0], C_[:, 1]); D = g.uniform(d0, d1, n)
    for p, o, d in zip(C_, ok, D):
        if not o: continue
        i, j = int(p[0] // cell), int(p[1] // cell); m = int(math.ceil(d / cell))
        if any((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 < d * d for a in range(i - m, i + m + 1) for c in range(j - m, j + m + 1) for q in G.get((a, c), ())): continue
        G.setdefault((i, j), []).append(p); P.append(p)
    return A(P)
def noise(x, y, f, sd, o=3): return fbm3(np.c_[np.ravel(x) * f, np.ravel(y) * f, np.full(np.size(x), 1.7)], sd, o).reshape(np.shape(x))
def patch(seed):
    b = PBuf(); g = np.random.default_rng(seed); ins = lambda x, y: (x / 20) ** 2 + (y / 13) ** 2 < 1 + .5 * noise(x, y, .11, 5); P = scatter(g, ins, (-24, 24, -17, 17), 4.2, 6.2); k, H = pick(g, len(P)); e = (P[:, 0] / 20) ** 2 + (P[:, 1] / 13) ** 2; H = H * (1.08 - .28 * np.clip(e, 0, 1)); cards(b, np.c_[P, 0 * H], k, H, g.uniform(0, 6.28, len(P)), .30 + .40 * g.random(len(P)))
    Q = scatter(g, lambda x, y: np.abs((x / 21) ** 2 + (y / 14) ** 2 - 1.) < .22, (-24, 24, -17, 17), 3.4, 5.); cards(b, np.c_[Q, 0 * Q[:, 0]], ["shrub"] * len(Q), g.uniform(2.2, 4., len(Q)), g.uniform(0, 6.28, len(Q)), .35 + .35 * g.random(len(Q)))
    return res(b, (), pivot="middle of the wood at ground level", view=dict(az=-92, fill=.92, eye=3., ring=False), close=dict(at=(0, -6, 6), dist=30, az=-92, pitch=3), notes=f"Mixed wood of {len(P)} trees and {len(Q)} bushes, 44 x 30 m, for level ground 80 m away or more. The trees stand on z = 0. Turn it by any angle for the next one.")
def edge(seed):
    b = PBuf(); g = np.random.default_rng(seed); T, S_ = scatter(g, lambda x, y: y > -1.5 + 2.2 * noise(x, 0 * x, .10, 8), (-29, 29, -3, 7), 4.0, 6.0), scatter(g, lambda x, y: np.abs(y + 3.4 - 2.2 * noise(x, 0 * x, .10, 8)) < 1.5, (-30, 30, -8, 2), 2.7, 4.4); k, H = pick(g, len(T)); H *= .80 + .03 * T[:, 1]; cards(b, np.c_[T, 0 * H], k, H, g.uniform(0, 6.28, len(T)), .30 + .40 * g.random(len(T))); cards(b, np.c_[S_, 0 * S_[:, 0]], ["shrub"] * len(S_), g.uniform(1.8, 4.2, len(S_)), g.uniform(0, 6.28, len(S_)), .35 + .4 * g.random(len(S_)))
    return res(b, (), pivot="middle of the strip at ground level, open side towards -Y", view=dict(az=-92, fill=.92, eye=3., ring=False), close=dict(at=(0, -4, 5), dist=26, az=-88, pitch=3), notes=f"Edge of a wood, 60 m long and 15 m deep: {len(T)} trees with {len(S_)} bushes in front. Put several in a row to close the view behind fields.")
# ---------------------------------------------------------------- hills
RIDGE = ft.RIDGE
def hill(b, g, W, D, hf, nx, ny, dens=.5, d=(5.2, 7.6), mix=MIX, bare=.0, seed=61, steep=1.35, ymax=.88, tint=.5):
    X, Y = np.meshgrid(np.linspace(-W / 2, W / 2, nx), np.linspace(0, D, ny), indexing="ij"); ft.ground(b, X, Y, hf(X, Y), tint=tint)
    e = .6; h = lambda x, y: hf(np.asarray(x, float), np.asarray(y, float)); P = scatter(g, lambda x, y: (h(x, y) > 1.) & (noise(x, y, .017, seed) + bare < dens - .0) & (np.hypot(h(x + e, y) - h(x - e, y), h(x, y + e) - h(x, y - e)) / (2 * e) < steep) & (y < D * ymax), (-W / 2 + 4, W / 2 - 4, 4, D * ymax), *d)
    k, H = pick(g, len(P), mix); m = noise(P[:, 0], P[:, 1], .017, seed); H *= 1. - .28 * sstep(dens - .22, dens, m + bare); cards(b, np.c_[P, h(P[:, 0], P[:, 1]) - .35], k, H, g.uniform(0, 6.28, len(P)), .24 + .46 * g.random(len(P))); return len(P)
def wooded300(seed):
    b, g = PBuf(), np.random.default_rng(seed); W, D = 300., 130.
    def hf(X, Y): e = sstep(1., .55, np.abs(X) / (W / 2)); r = np.sin(np.clip(Y / D, 0, 1) * math.pi) ** .75; return (50 + 16 * noise(X, 0 * Y, .012, 61) + 9 * np.exp(-((X - 60) / 34) ** 2)) * e * r + 3.5 * noise(X, Y, .035, 62) * r * e - 3. * (1 - e * r)
    n = hill(b, g, W, D, hf, 46, 22, .20); return res(b, (), pivot="foot of the hill, middle of the front edge at ground level; the hill rises towards +Y", view=dict(az=-95, pitch=7, fill=.98, ring=False), close=dict(at=(30, 10, 22), dist=95, az=-95, pitch=4),
        notes=f"The hill of ORRA-1140_FarHill_Wooded300m (same ground, same pivot, same size) with {n} trees made of crossed cards in place of the round crowns. For 150 m and more.")
def ridge420(seed):
    b, g = PBuf(), np.random.default_rng(seed); W, D = 420., 170.
    def hf(X, Y): e = sstep(1., .60, np.abs(X) / (W / 2)); r = np.sin(np.clip(Y / D, 0, 1) * math.pi) ** .85; return (66 + 26 * noise(X, 0 * Y, .009, 71) + 14 * np.exp(-((X + 70) / 46) ** 2)) * e * r + (11 * np.abs(noise(X, Y * .35, .026, 72)) + 3 * noise(X, Y, .06, 73)) * r * e - 3. * (1 - e * r)
    n = hill(b, g, W, D, hf, 72, 32, .26, seed=74); return res(b, (), pivot="foot of the ridge, middle of the front edge at ground level; rises towards +Y", view=dict(az=-95, pitch=6, fill=.98, ring=False), close=dict(at=(-60, 20, 30), dist=130, az=-95, pitch=4), notes=f"Long wooded ridge, 420 x 170 m, about 85 m high, with spurs and open meadows between {n} trees. For 200 m and more: behind the gorge, the farm and the airfield.")
def valley(seed):
    """Side of a river valley: steep, wooded, with bands of bare rock."""
    b, g = PBuf(), np.random.default_rng(seed); W, D = 160., 90.
    def hf(X, Y): t = np.clip(Y / D, 0, 1); s = 46 * t ** .8 * (1 + .16 * noise(X, 0 * Y, .02, 81)); k = 9.; st = (np.floor(s / k) + sstep(.0, .42, s / k % 1)) * k; m = sstep(-.05, .25, noise(X, Y, .022, 82)); return s + (st - s) * .75 * m + 2.2 * noise(X, Y, .05, 83) * np.minimum(1, Y / 12) - 2. * sstep(6, 0, Y)
    n = hill(b, g, W, D, hf, 66, 46, .36, (4.8, 7.2), seed=84, steep=1.7, ymax=.98); return res(b, (), pivot="foot of the slope, middle of the front edge at the level of the valley floor; rises towards +Y", view=dict(az=-95, pitch=7, fill=.98, ring=False), close=dict(at=(10, 16, 14), dist=62, az=-95, pitch=4), notes=f"Wooded side of a valley, 160 m long, rises about 46 m over a depth of 90 m, with steps of bare rock between {n} trees. Rows of it, turned and overlapped, close the view along a gorge. For 100 m and more.")
t_oak, t_spread, t_pale, t_young, t_rockpine, t_saltpine, t_cypress, t_shrub = (single(k, 0) for k in ("oak", "spread", "pale", "young", "rockpine", "saltpine", "cypress", "shrub"))
