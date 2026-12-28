"""Shared parts of the kit completions: cutting parts of a piece with their own planes, covers and gutters along the line where two roof planes meet.

Grid as in Batch_018, 034 and 055: 2.00 m in plan, storey 3.00 m, roof pitch 3 : 4, outer wall face on the grid line. A hip or a valley between two roofs of this pitch runs over the diagonal of a grid square: 2.00 m across,
2.00 m back, 1.50 m up. HQ is the distance, seen from above, at which every deck ends beside that line; the hip or valley rafter fills the space between the two decks."""
from kt_base import *
import orra_core as core
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
from mathutils.kdtree import KDTree
HQ, HR = .057, .055                                        # end of the decks beside the line, half thickness of the hip and valley rafters
Q2 = math.sqrt(.5); CAPT, CAPB = .2115, .2085              # top of the two cap boards; the ridge caps lie at .2140, so the ends of a hip hide below them
def _grain(V, f, uv, n):
    """How far the grain of a face (it runs along u of the texture) points along n: 0 = cut along the grain, 1 = cut across it."""
    a, b = V[f[1]] - V[f[0]], V[f[2]] - V[f[0]]; (p, q), (r, s) = np.subtract(uv[1], uv[0]), np.subtract(uv[2], uv[0]); g = (a * s - b * q) * (1 if p * s - r * q > 0 else -1); l = np.linalg.norm(g); return abs(g @ n) / l if l > 1e-12 else 0.
def _slice(q, p, n):
    """One cut. The core routine closes an outline only where all its edges have one material and share their points; a slanting cut also runs through the sawn end of a board, so outlines are followed here by place."""
    gm = core.get_material; core.get_material = lambda k, d: bpy.data.materials.get("cut_" + k) or bpy.data.materials.new("cut_" + k)
    try: me = to_mesh("cut_tmp", q, "", [(p, n, False)])
    finally: core.get_material = gm
    V = np.array([v.co[:] for v in me.vertices]).reshape(-1, 3); out = Buf()
    if not len(me.polygons): bpy.data.meshes.remove(me); return out
    uv, col = me.uv_layers["UVMap"].data, me.color_attributes["Col"].data; C = np.zeros((len(V), 4)); F, U, M = [], [], []
    for f in me.polygons:
        i, l = list(f.vertices), list(f.loop_indices); F.append(i + [-1] * (4 - len(i))); U.append([tuple(uv[c].uv) for c in l] + [(0., 0.)] * (4 - len(i))); M.append(f.material_index)
        for a, c in zip(i, l): C[a] = col[c].color[:]
    bpy.data.meshes.remove(me); p, n = np.asarray(p, float), unit(np.asarray(n, float)); near = np.nonzero(np.abs((V - p) @ n) < 3e-5)[0]; same = np.arange(len(V)); t = KDTree(len(V))
    for i, v in enumerate(V): t.insert(v, i)
    t.balance()
    for i in range(len(V)):
        for _, j, _ in t.find_range(V[i], 2e-5): same[i] = min(same[i], j)
    while (same[same] != same).any(): same = same[same]
    mats = list(q.mats) + [ENDG] * (ENDG not in q.mats); on = set(near.tolist()); E = {}                        # directed edges by place; an edge on the plane without its partner belongs to an open outline
    for k, f in enumerate(F):
        w = [x for x in f if x >= 0]
        for a, c in zip(w, w[1:] + w[:1]):
            if same[a] != same[c]: E.setdefault((same[a], same[c]), []).append((k, a, c))
    go = {}
    for (a, c), L in E.items():
        if len(L) > len(E.get((c, a), ())) and all(x in on for x in L[0][1:]): go.setdefault(c, []).append((a, L[0]))              # walked against the faces, so that the lid looks outwards
    while go:
        s = next(iter(go)); r, k = [s], []
        while go.get(r[-1]):
            a, x = go[r[-1]].pop(); k.append(x)
            if not go[r[-1]]: del go[r[-1]]
            r.append(a)
            if a == s: break
        if r[-1] != s or len(r) < 4:
            if len(r) > 3: OPEN.append((q, r))
            continue
        r = r[:-1]; P = V[r]; ax = np.array([0, 0, 1.]) if abs(n[2]) < .9 else np.array([1., 0, 0]); bx_ = unit(np.cross(n, ax)); ax = np.cross(n, bx_); Lk = [np.linalg.norm(V[x[1]] - V[x[2]]) for x in k]; W = np.bincount([M[x[0]] for x in k], Lk); m = int(W.argmax()); wood = mats[m] == TIMBER and np.average([_grain(V, F[x[0]], U[x[0]], n) for x in k], weights=np.maximum(Lk, 1e-9)) > .6; m = mats.index(ENDG) if wood else m; T_ = TILE_M[mats[m]]; b0 = len(V); V = np.vstack([V, P]); C = np.vstack([C, C[r]]); g = np.stack([P @ bx_, P @ ax], 1)
        if wood: mid = (g.min(0) + g.max(0)) / 2; r_ = np.random.default_rng(int(abs(P.sum()) * 1e4) % 2 ** 31); g = (r_.integers(0, 2, 2) + .5) * .25 + (g - mid) * min(1., .115 / max(np.ptp(g, 0).max() / 2, 1e-6))          # sawn across: heart in the middle of one of the four log ends of the texture
        g = g / T_
        for tr in tessellate_polygon([[Vector((*x, 0.)) for x in g]]):
            a, c, d = tr; w = np.cross(P[c] - P[a], P[d] - P[a]) @ n; tr = (a, c, d) if w > 0 else (a, d, c); F.append([b0 + x for x in tr] + [-1]); U.append([tuple(g[x]) for x in tr] + [(0., 0.)]); M.append(m)
        same = np.r_[same, np.arange(b0, len(V))]
    F, U = np.array(F), np.array(U); used, M = np.unique(M, return_inverse=True)          # no slot for a material whose faces were all cut away
    out.mats = [mats[i] for i in used]; out.V, out.F, out.U, out.C, out.M, out.n = [V], [F], [U], [C], [M], len(V); return out
OPEN = []                                                  # outlines that could not be closed; must stay empty
def cut(q, *planes):
    """A part, cut by planes (point, outward normal) and closed there. Returns a new buffer that can be moved and merged."""
    for p, n in planes: q = _slice(q, p, n) if q.V else q
    return q
def left_of(p0, p1, d=0.):
    """Plane standing upright on the plan line p0-p1; keeps what lies on its left side, d away from the line."""
    p0, p1 = np.array([*p0[:2], 0.]), np.array([*p1[:2], 0.]); h = (p1 - p0) / np.linalg.norm(p1 - p0); n = np.array([h[1], -h[0], 0.]); return (p0 - n * d, n)
def side_frames():
    """The slope of RF seen from the wall on the left (eave along y, rising towards +x): u runs to -y."""
    return (np.zeros(3), np.stack([(0, -1., 0), (CS, 0, SN), (-SN, 0, CS)], 1))
RL = side_frames()
class Line:
    """Line from p0 to p1 where two roof planes meet. n1, n2 = their outward normals; plane 1 lies on the right of the line seen from its foot, plane 2 on the left."""
    def __init__(s, p0, p1, n1, n2, hip=True):
        s.p0, s.p1 = np.asarray(p0, float), np.asarray(p1, float); d = s.p1 - s.p0; s.L = float(np.linalg.norm(d)); s.e = d / s.L; s.LH = float(np.hypot(d[0], d[1])); s.h = np.array([d[0], d[1], 0]) / s.LH; s.r = np.array([s.h[1], -s.h[0], 0.]); s.n = [unit(n1), unit(n2)]; s.hip = hip; s.fr = []
        for n, sg in zip(s.n, (1, -1)):
            a = np.cross(s.e, n); a = a if (a @ s.r) * sg > 0 else -a; v = np.cross(n, s.e); s.fr.append((a, (s.p0, np.stack([s.e, v, n], 1)), 1 if v @ a > 0 else -1))       # inward direction, frame with u up the line, sign of v
    def meet(s, i, w, w2=None):
        """Distance p along plane i at which its layer at height w meets the layer w2 of the other plane."""
        a, n, m = s.fr[i][0], s.n[i], s.n[1 - i]; return ((w if w2 is None else w2) - w * (n @ m)) / (a @ m)
    def strip(s, b, i, u0, u1, p0, p1, w0, w1, mat, seed, **k):
        """Board on plane i, from p0 to p1 beside the line (p counts into the plane)."""
        _, f, sg = s.fr[i]; v = sorted((sg * p0, sg * p1)); T(b, u0, u1, v[0], v[1], w0, w1, mat, seed, "u", f, **k)
    def fall(s, i):
        """Fall of plane i per metre of sideways distance from the line, seen in a section square to the line in plan."""
        n = s.n[i]; q = s.r * (1 if i == 0 else -1); return float((q @ n) / n[2])
    def at(s, t, q=0., z=0.): return s.p0 + s.e * (t * s.L) + s.r * q + np.array([0, 0, z])      # t = 0..1 along the line, q = sideways (right positive), z above it
    def ends(s, d0=.0008, d1=.0008): return [(s.p0 + s.h * d0, -s.h), (s.p1 - s.h * d1, s.h)]
def crest_boards(b, ln, seed, top=(CAPT, CAPB), wide=.17, nails=True):
    """Two cap boards over a hip, one on each slope."""
    for i in (0, 1):
        w = top[i]; k = ln.n[i][2] / CS; w0, w1 = (w - .024) * k, w * k; p0 = ln.meet(i, w1, top[1 - i] * ln.n[1 - i][2] / CS) + (0 if i == 0 else .006); g = 1. / max(.55, abs(ln.fr[i][0] @ (ln.r))); p1 = wide * g; ln.strip(b, i, -.3, ln.L + .3, p0, p1, w0, w1, TIMBER, key_seed(seed, "cb", i), r=.006, wear=.005, checks=2)
        if nails:
            _, f, sg = ln.fr[i]
            for u in np.arange(.22, ln.L - .1, .5): nail(b, P3(f, u, sg * (p1 - .035), w1 - .0008), f[1][:, 2], .0065, key_seed(seed, "n", i, round(u, 2)))
def crest_log(b, ln, seed, z=.2915, a=.047, h=.040, n=6):
    t = np.linspace(0, 2 * np.pi, 11)[:-1]; q = Buf(); loft_out(q, [np.stack([ln.at(x, a * math.cos(w), z + h * math.sin(w)) for w in t]) for x in np.linspace(-.12, 1.12, n) + np.r_[-.05, np.zeros(n - 2), .05]], TIMBER, seed, .5); b.merge(cut(q, (ln.at(-.12), -ln.h), (ln.at(1.12), ln.h)))
def yoke(b, ln, t, seed, wide=.235):
    """Bent yoke that holds the cap boards down, square to the hip."""
    F1, F2 = ln.fall(0), ln.fall(1); c = CAPT / CS; P_ = [ln.at(t, -wide, c - F2 * wide + .010), ln.at(t, -.095, c - F2 * .095 + .024), ln.at(t, -.050, .318), ln.at(t, 0, .349), ln.at(t, .050, .318), ln.at(t, .095, c - F1 * .095 + .024), ln.at(t, wide, c - F1 * wide + .010)]
    sweep(b, P_, .060, .032, ln.h, TIMBER, seed, .5, bevel=.12)
def line_rafter(b, ln, seed, depth=.26, u0=-.3, u1=None, t=2 * HR):
    """Hip or valley rafter below the decks. Its top stays under the boards of both slopes."""
    drop = max(ln.fall(0), ln.fall(1), 0.) * t / 2 if ln.hip else -min(0., 0.); z = .118 / CS - drop - .003; ts(b, ln.p0 + ln.e * u0 + (0, 0, z - depth / 2), ln.p0 + ln.e * (ln.L + .3 if u1 is None else u1) + (0, 0, z - depth / 2), t, depth * ln.LH / ln.L, TIMBER, seed, r=.007, wear=.004, checks=2, step=.6)
def hip_cover(b, ln, seed, yokes=(.25, .75), nails=True): crest_boards(b, ln, key_seed(seed, "c"), nails=nails); crest_log(b, ln, key_seed(seed, "l")); [yoke(b, ln, t, key_seed(seed, "y", t)) for t in yokes]
def lead_valley(b, ln, seed, wide=.16, laps=(.34, .69), over=0.):
    """Lead sheet laid into a valley: two flat wings with a soft fold in the middle, in lengths that overlap downwards."""
    cu = [-over / ln.L if over else -.12, *laps, 1.12]                                     # over: how far the lowest length runs on over the lead below it
    for k, (a, c) in enumerate(zip(cu[:-1], cu[1:])):
        a0 = a - (.045 if k else 0); N_ = max(4, int((c - a0) * ln.L / .14)); q = np.array([-wide, -wide * .55, -.036, -.014, .014, .036, wide * .55, wide]); lift = .0040 if k or over else 0.; r = np.random.default_rng(key_seed(seed, k)); R_ = []
        for t in np.linspace(a0, c, N_):
            z = .1448 / CS - np.where(q >= 0, ln.fall(0), ln.fall(1)) * np.abs(q); z = np.where(np.abs(q) < .02, z + .006, z) + lift * (1 - (t - a0) / (c - a0)) + r.normal(0, .0007, len(q)) * (np.abs(q) < wide * .9); R_.append(np.stack([ln.at(t, s_, z_) for s_, z_ in zip(q[::-1], z[::-1])]))
        skin(b, np.stack(R_), LEAD, key_seed(seed, "s", k), .0032, .35)
