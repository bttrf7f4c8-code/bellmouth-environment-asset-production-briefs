"""Meshes that close the gaps between finished water pieces: transitions, stream mouths, banks and sea floor. Used by shore_kit.py. Needs bpy.

Every generated surface takes over the edge points, normals and vertex colours of the pieces it touches, point for point, so there is nothing to see through and no crease at the joint. Metres, Z up, flow along +X, as in the water batches."""
import glob, math, os, sys
import bpy, numpy as np
from mathutils import Vector, kdtree
from mathutils.bvhtree import BVHTree
from mathutils.geometry import delaunay_2d_cdt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [os.path.join(ROOT, "tools", "placement"), os.path.join(ROOT, "shared")]
import orra_core as K, orra_ground as G
GROUND = {"M_BM_" + n for n in "EarthPacked RiverPebbles GrassSoil WetSand SiltDark CoastalShingle WetSilt GravelCompacted".split()}
TILE = dict(M_BM_SiltDark=1.); WATER = "M_BM_WaterSurface"; TOL = 4e-4
BASE = sorted(GROUND, key=len, reverse=True); LEAF = ("M_BM_FoliageAtlas", "M_BM_ReedBlade")


def like(names, bases):
    """Which materials belong to a family, tinted versions such as M_BM_SiltDark_Wet included."""
    return np.array([any(n == b or n.startswith(b + "_") for b in bases) for n in names], bool)
def learn(names):
    """Tinted versions of the ground materials count as ground and have the same tile."""
    for n in names:
        b = next((b for b in BASE if n.startswith(b + "_")), None)
        if b and n not in GROUND: GROUND.add(n); n in K.TILE_M or K.register_material(n, K.TILE_M[b], kind="surface")


for _n in sorted(GROUND | {"M_BM_RiverStone", WATER}):
    if _n not in K.TILE_M: K.register_material(_n, TILE.get(_n, 1. if _n in (WATER, "M_BM_RiverStone") else 2.), kind="water" if _n == WATER else "surface")


def key(p): return tuple(np.round(np.asarray(p, float), 4) + 0.)
def smooth(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def noise(x, y, size, seed): x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); return K.noise3(np.stack([x.ravel() / size, y.ravel() / size, np.full(x.size, seed * 3.7)], -1), seed).reshape(x.shape)


class Section:
    """One end of a piece, seen in flow direction: u to the left, z up from the joint, points from right to left. level = water surface."""
    def __init__(s, u, z, n, c, mats, stones=(), level=None): s.u, s.z, s.n, s.c, s.mats, s.stones, s.level = np.asarray(u, float), np.asarray(z, float), np.asarray(n, float), np.asarray(c, float), list(mats), list(stones), level
    def marks(s):
        """Path length along the section, 0 to 1, with the waterlines at fixed values, so that water meets water when two sections are blended."""
        d = np.r_[0, np.cumsum(np.hypot(np.diff(s.u), np.diff(s.z)))]; w = s.z - (s.level if s.level is not None else -9e9); cut = [i for i in range(len(w) - 1) if w[i] * w[i + 1] < 0]
        if not cut: return d / d[-1]
        x = [d[i] + (d[i + 1] - d[i]) * w[i] / (w[i] - w[i + 1]) for i in cut]
        if w[0] > 0 and w[-1] > 0: return np.interp(d, [0, x[0], x[-1], d[-1]], [0, .22, .78, 1])
        return np.interp(d, [0, x[-1], d[-1]], [0, .45, 1])
    def at(s, q, m=None): m = s.marks() if m is None else m; return np.interp(q, m, s.u), np.interp(q, m, s.z), np.stack([np.interp(q, m, s.c[:, i]) for i in range(4)], -1)
    def mat(s, q, m=None): m = s.marks() if m is None else m; return np.array(s.mats, object)[np.clip(np.searchsorted(m, q, "right") - 1, 0, len(s.mats) - 1)]


class Kit:
    """Ground loops and end sections of the finished pieces, read from their FBX files."""
    def __init__(s, pieces, folder=None): s.P, s.folder, s.C = pieces, folder, {}
    def path(s, p): return os.path.join(s.folder if p.batch == "generated" else s.P.root, *(("generated", p.name + ".fbx") if p.batch == "generated" else (p.batch, "meshes", p.name + ".fbx")))
    def mesh(s, p):
        if p.name not in s.C:
            old = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=s.path(p), colors_type="LINEAR"); V, T, N, C, M, n, names, hulls = [], [], [], [], [], 0, [], []
            for o in set(bpy.data.objects) - old:
                me = o.data; R = np.array(o.matrix_world); v = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3) @ R[:3, :3].T + R[:3, 3]
                if o.name.startswith("UCX"): hulls.append(v)
                else:
                    me.calc_loop_triangles(); k = len(me.loop_triangles); t = np.empty(k * 3, int); me.loop_triangles.foreach_get("vertices", t); l = np.empty(k * 3, int); me.loop_triangles.foreach_get("loops", l); m = np.empty(k, int); me.loop_triangles.foreach_get("material_index", m); q = np.empty(len(me.loops) * 3); me.corner_normals.foreach_get("vector", q); q = q.reshape(-1, 3) @ np.linalg.inv(R[:3, :3]); q /= np.linalg.norm(q, axis=1)[:, None]
                    c = np.full((len(me.loops), 4), .5)
                    if me.color_attributes: a = me.color_attributes[0]; w = np.empty(len(a.data) * 4); a.data.foreach_get("color", w); c = w.reshape(-1, 4) if a.domain == "CORNER" else c
                    V.append(v); T.append(t.reshape(-1, 3) + n); N.append(q[l].reshape(-1, 3, 3)); C.append(c[l].reshape(-1, 3, 4)); M.append(m + len(names)); names += [x.name.split(".")[0] for x in me.materials]; n += len(v)
            for o in set(bpy.data.objects) - old: bpy.data.meshes.remove(o.data)
            V, T, N, C, M = (np.concatenate(x) for x in (V, T, N, C, M)); learn(names); s.C[p.name] = dict(V=V, T=T, N=N, C=C, M=M, names=names, hulls=hulls, tree=None)
        return s.C[p.name]
    def tree(s, p):
        """Search tree of the solid faces of a piece (no leaves, no water)."""
        m = s.mesh(p)
        if m["tree"] is None: g = like(m["names"], (*LEAF, WATER))[m["M"]]; m["tree"] = BVHTree.FromPolygons(m["V"].tolist(), m["T"][~g].tolist())
        return m["tree"]
    def drop(s, xy, p):
        """Highest point of a piece above (x, y), or None."""
        h = s.tree(p).ray_cast(Vector((*xy, 50)), Vector((0, 0, -1))); return None if h[0] is None else h[0].z
    def sheet(s, xy, p):
        """Height of a water sheet at (x, y), or None."""
        m = s.mesh(p)
        if m.get("water") is None: g = np.array(m["names"], object)[m["M"]] == WATER; m["water"] = BVHTree.FromPolygons(m["V"].tolist(), m["T"][g].tolist())
        h = m["water"].ray_cast(Vector((*xy, 50)), Vector((0, 0, -1))); return None if h[0] is None else h[0].z
    def loops(s, p, only=GROUND):
        """Closed border lines of the ground surface: [(points, normals, colours, material of each edge)], longest first."""
        m = s.mesh(p)
        if ("L", tuple(sorted(only))) in m: return m["L", tuple(sorted(only))]
        nm = np.array(m["names"], object)[m["M"]]; g = np.isin(nm, sorted(only)); T, N, C, nm = m["T"][g], m["N"][g], m["C"][g], nm[g]; k = [key(v) for v in m["V"]]; E, info = {}, {}
        for t, n, c, a in zip(T, N, C, nm):
            q = [k[i] for i in t]
            for i in range(3): e = (q[i], q[(i + 1) % 3]); E.setdefault(tuple(sorted(e)), []).append((e, a)); w = info.setdefault(q[i], [np.zeros(3), np.zeros(4), 0]); w[0] += n[i]; w[1] += c[i]; w[2] += 1
        nxt = {}
        for v in E.values():
            if len(v) == 1: nxt.setdefault(v[0][0][0], []).append((v[0][0][1], v[0][1]))
        out = []; used = set()
        for a in sorted(nxt):
            if a in used: continue
            L, mt, b = [a], [], a
            while True:
                used.add(b); w = [q for q in nxt.get(b, []) if q[0] == a or q[0] not in used]
                if not w: break
                mt.append(w[0][1]); b = w[0][0]
                if b == a: break
                L.append(b)
            if b == a and len(L) > 2: q = [info[i] for i in L]; n = np.array([i[0] for i in q]); out.append((np.array(L), n / np.maximum(np.linalg.norm(n, axis=1), 1e-9)[:, None], np.array([i[1] / i[2] for i in q]), mt))
        out.sort(key=lambda q: -np.linalg.norm(np.diff(q[0], axis=0), axis=1).sum()); m["L", tuple(sorted(only))] = out; return out
    def frame(s, p, link, into):
        c, d = p.links[link]; d = np.array(d[:2]) * (-1 if into else 1); d /= np.hypot(*d); return np.array(c), d, np.array([-d[1], d[0]])
    def section(s, p, link, into, only=GROUND, level=None):
        """The end section at a connection. into: the flow enters the piece here."""
        c, d, n = s.frame(p, link, into); parts = []
        for P, N, C, M in s.loops(p, only):
            on = np.abs((P[:, :2] - c[:2]) @ d) < TOL
            if on.sum() < 2: continue
            u = (P[:, :2] - c[:2]) @ n; z = P[:, 2] - c[2]; i = 0 if on.all() else int(np.argmin(on)); idx = [(i + k) % len(P) for k in range(len(P))]; run = []; best = []
            for k in idx + [None]:
                if k is not None and on[k]: run.append(k)
                else: best = run if len(run) > len(best) else best; run = []
            if len(best) < 2: continue
            mt = [M[k] for k in best[:-1]]
            if u[best[0]] > u[best[-1]]: best, mt = best[::-1], mt[::-1]
            parts.append((u[best], z[best], np.stack([N[best][:, :2] @ d, N[best][:, :2] @ n, N[best][:, 2]], 1), C[best], mt))
        if not parts: raise ValueError("%s has no ground edge at %s" % (p.name, link))
        parts.sort(key=lambda q: q[0].min()); a = parts[0]; b = max(parts, key=lambda q: q[0].max())
        if b is not a and np.ptp(b[0]) > .3:                                                              # a foot strip that ends inside a wall: cut both where they meet
            X = None
            for i in range(len(a[0]) - 1):
                for j in range(len(b[0]) - 1):
                    p0, r = np.array([a[0][i], a[1][i]]), np.array([a[0][i + 1] - a[0][i], a[1][i + 1] - a[1][i]]); q0, w = np.array([b[0][j], b[1][j]]), np.array([b[0][j + 1] - b[0][j], b[1][j + 1] - b[1][j]]); k = r[0] * w[1] - r[1] * w[0]
                    if abs(k) > 1e-12:
                        t, v = ((q0 - p0)[0] * w[1] - (q0 - p0)[1] * w[0]) / k, ((q0 - p0)[0] * r[1] - (q0 - p0)[1] * r[0]) / k
                        if 0 <= t <= 1 and 0 <= v <= 1 and (X is None or i > X[0]): X = (i, j, p0 + t * r)
            if X: i, j, x = X; a = tuple(np.concatenate([q[:i + 1], [y], w[j + 1:]]) for q, w, y in zip(a[:4], b[:4], (x[0], x[1], (a[2][i] + b[2][j + 1]) / 2, (a[3][i] + b[3][j + 1]) / 2))) + (a[4][:i + 1] + b[4][j:],)
        return Section(*a, stones=s.stones(p, c, d, n) if only is GROUND else (), level=level)
    def stones(s, p, c, d, n):
        """Outlines of stones that are cut by the end plane."""
        m = s.mesh(p); nm = np.array(m["names"], object)[m["M"]]; g = ~like(m["names"], (*BASE, *LEAF, "M_BM_Moss", WATER))[m["M"]]; V = m["V"]; T, C, nm = m["T"][g], m["C"][g], nm[g]; t = (V[:, :2] - c[:2]) @ d; on = np.abs(t) < TOL; w = on[T].sum(1) == 2; E = {}
        for f, q, a in zip(T[w], C[w], nm[w]):
            e = [i for i in range(3) if on[f[i]]]; x = [((V[f[i], :2] - c[:2]) @ n, V[f[i], 2] - c[2]) for i in e]; k = [tuple(np.round(q_, 4)) for q_ in x]
            if k[0] != k[1]: E.setdefault(k[0], []).append((k[1], a, q[e[0]])); E.setdefault(k[1], []).append((k[0], a, q[e[1]]))
        out, seen = [], set()
        for a in sorted(E, key=lambda k: (len(E[k]) != 1, k)):
            if a in seen: continue
            L, b = [a], a; seen.add(a)
            while True:
                q = [i[0] for i in E[b] if i[0] not in seen]
                if not q: break
                b = q[0]; seen.add(b); L.append(b)
            if len(L) > 5: P = np.array(L); ar = .5 * abs(np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1])); out.append((P, E[a][0][1], np.mean([E[i][0][2] for i in L], 0))) if ar > 2e-4 else None
        return out
    def sides(s, p, a, b):
        """The two long edges of a piece between its connections a (in) and b (out): right and left of the flow, each (points, normals, colours, materials) in flow direction."""
        ca, da, na = s.frame(p, a, True); cb, db, nb = s.frame(p, b, False); S = []
        for P, N, C, M in s.loops(p):
            A, B = np.abs((P[:, :2] - ca[:2]) @ da) < TOL, np.abs((P[:, :2] - cb[:2]) @ db) < TOL; k = len(P); far = lambda i, c, n: abs((P[i, :2] - c[:2]) @ n) < 40
            for i in range(k):
                if (A[i] or B[i]) and not (A[(i + 1) % k] and A[i]) and not (B[(i + 1) % k] and B[i]):
                    r = [i]
                    while True:
                        j = (r[-1] + 1) % k; r.append(j)
                        if A[j] or B[j] or len(r) > k: break
                    if A[r[0]] != A[r[-1]] or B[r[0]] != B[r[-1]]: m = [M[q] for q in r[:-1]]; r, m = (r, m) if A[r[0]] else (r[::-1], m[::-1]); S.append(((P[r[0], :2] - ca[:2]) @ na, P[r], N[r], C[r], m))
        if len(S) < 2: return None
        S.sort(key=lambda q: q[0]); return S[0][1:], S[-1][1:]


# ---- transitions ----
def pebbles(b, n, spot, seed, sizes=(.028, .13), level=None):
    """n loose stones. spot(rng) gives the ground point and, if wanted, a size factor."""
    r = np.random.default_rng(seed)
    for i in range(n):
        q = spot(r)
        if q is None: continue
        (x, y, z), k = q; a = k * sizes[0] * (sizes[1] / sizes[0]) ** (r.random() ** 2.2); w = np.array([1, r.uniform(.65, .95), r.uniform(.45, .7)]) * a; under = level is not None and z + w[2] < level(x, y); K.blob(b, (x, y, z + .12 * w[2]), w, ("M_BM_RiverStone", "M_BM_RiverStone", "M_BM_RiverStone", K.BASALT, K.LIME)[int(r.integers(5))], int(r.integers(1 << 30)), 3 if a > .09 else 2, amp=.10, flat_bottom=-.45, wet=1. if under else .15, moss=0 if under else .25 * r.random(), grime=.35)


def halves(b, stones, place, out):
    """The missing halves of stones that the end plane of the neighbour cuts."""
    for P, mat, c in stones:
        m = P.mean(0); r = np.sqrt(((P - m) ** 2).sum(1)).mean(); V, F, k = [], [], len(P)
        for a in (0, 18, 36, 54, 70, 82): q = m + (P - m) * math.cos(math.radians(a)); V.append(np.array([place(out * r * math.sin(math.radians(a)), u, z) for u, z in q]))
        closed = np.hypot(*(P[0] - P[-1])) < .02 + 2 * np.hypot(*np.diff(P, axis=0).T).max(); V = np.concatenate(V + [[place(out * r, *m)]]); e = [(i, (i + 1) % k) for i in range(k if closed else k - 1)]; F = [(j * k + p, j * k + q, j * k + k + q, j * k + k + p) for j in range(5) for p, q in e] + [(5 * k + p, 5 * k + q, 6 * k, -1) for p, q in e]; F = np.array(F)
        f = F[len(e) // 2]; nn = np.cross(V[f[1]] - V[f[0]], V[f[2]] - V[f[0]])
        if nn @ (V[f[0]] - np.array(place(0, *m))) < 0: F = np.where(F[:, 3:] >= 0, F[:, ::-1], F[:, [2, 1, 0, 3]])
        t = K.TILE_M[mat]; U = np.stack([V[F][:, :, 0] + V[F][:, :, 1], V[F][:, :, 2]], -1) / t; b.add(V, F, U, c, mat)


def grid(b, P, C, mats, uv, seam=(), flip=False):
    """Rows x columns of points into the buffer, one part per material. uv(material, points) -> coordinates. seam: rows/columns are left as they are."""
    n, m = P.shape[:2]; I = np.arange(n * m).reshape(n, m); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); F = F[:, ::-1] if flip else F; V, C, mats = P.reshape(-1, 3), C.reshape(-1, 4), np.asarray(mats, object).reshape(-1)
    for a in sorted(set(mats)):
        f = F[mats == a]; w, i = np.unique(f, return_inverse=True); f = i.reshape(-1, 4); b.add(V[w], f, uv(a, w)[f], np.clip(C[w], 0, 1), a)


def zip_strip(a, b):
    """Triangles between two rows of points with their parameters: a, b = ascending values; indices of b start at len(a)."""
    i = j = 0; F = []; n = len(a)
    while i < len(a) - 1 or j < len(b) - 1:
        if j == len(b) - 1 or (i < len(a) - 1 and a[i + 1] <= b[j + 1]): F.append((i, i + 1, n + j)); i += 1
        else: F.append((n + j, i, n + j + 1)); j += 1
    return F


def loft(A, B, length, turn=0., shift=0., fall=0., seed=1, step=.1, stones=9., cut=None, water=None, bar=.05, name="Transition"):
    """A channel or shore strip that grows out of section A and into section B. turn in degrees to the left, shift in metres to the left, fall = how far the water comes down on the way.
    cut "left"/"right": that bank is washed out from below. water = the two sections of the water sheets. Returns a dict with the buffers, hulls, edges and the frame of the far end."""
    lv = (A.level, B.level) if None not in (A.level, B.level) else (0., 0.); dz = lv[0] - fall - lv[1]; L = 2. * max(1, round(length / 2)); th = math.radians(turn); R = length / th if abs(th) > 1e-6 else None
    def place(x, u, z, t=None):
        x = np.asarray(x, float); q = np.clip(x / length, 0, 1); a = th * q; over = x - q * length; cx, cy = (R * np.sin(a), R * (1 - np.cos(a))) if R else (q * length, 0 * q); w = smooth(q); u = u + shift * w; return np.stack(np.broadcast_arrays(cx + over * np.cos(a) - u * np.sin(a), cy + over * np.sin(a) + u * np.cos(a), z + dz * w), -1)
    mA, mB = A.marks(), B.marks(); q = np.unique(np.r_[mA, mB]); S = [0.]; gap = min(.012, 1.2 / max(len(mA), len(mB)))
    for v in q[1:-1]:
        if v - S[-1] > gap and 1 - v > gap / 2: S.append(v)
    S = np.array(S + [1.]); rows = max(8, int(round(length / step))); X = np.linspace(0, length, rows + 1)[1:-1]; w = smooth(X / length)[:, None]; (uA, zA, cA), (uB, zB, cB) = A.at(S, mA), B.at(S, mB); u, z, c = uA + (uB - uA) * w, zA + (zB - zA) * w, cA + (cB - cA) * w[..., None]
    fade = smooth(np.minimum(X, length - X) / min(.7, length / 3))[:, None]; lev = lv[0] + (lv[1] - lv[0]) * w; XX = np.broadcast_to(X[:, None], u.shape); bed = smooth((lev - z) / .12); z = z + fade * (.010 * noise(XX, u, .22, seed) + (.006 + .02 * smooth((z - lev) / .1)) * noise(XX, u, .7, seed + 1) + bed * bar * noise(XX, u, 1.5, seed + 2))
    if cut:
        k = 1 if cut == "left" else -1; g = np.where(u * k > 0, np.clip((z - lev) / np.maximum((z * 0 + (zA + (zB - zA) * w)[:, [-1 if k > 0 else 0]] - lev), .05), -.3, 1), -.3); u = u + k * fade * smooth(1 - np.abs(g - .30) / .55) * (.20 + .10 * noise(XX, 0 * u, .9, seed + 5)); c[..., 0] = np.maximum(c[..., 0], .5 * fade * smooth(1 - np.abs(g - .2) / .5))
    P = place(XX, u, z); b = K.Buf(); xm, um, sm = (X[:-1, None] + X[1:, None]) / 2, (u[:-1, :-1] + u[1:, 1:]) / 2, (S[:-1] + S[1:]) / 2; pick = lambda x, u_, s_: np.where(np.asarray(x) / length + .16 * noise(x, u_, .55, seed + 3) < .5, A.mat(s_, mA), B.mat(s_, mB)); mats = pick(np.broadcast_to(xm, um.shape), um, np.broadcast_to(sm, um.shape))
    flat = lambda a, x, u_: np.stack([np.asarray(x) * L / length, np.asarray(u_) + 0. * np.asarray(x)], -1).reshape(-1, 2) / K.TILE_M[a]; full = np.stack([XX, u], -1).reshape(-1, 2); grid(b, P, c, mats, lambda a, i: flat(a, full[i, 0], full[i, 1]))
    for E, m, x, k, near in ((A, mA, 0., 0, True), (B, mB, length, -1, False)):                          # end rows with exactly the points of the neighbour
        r = place(np.full(len(E.u), x), E.u, E.z); V = np.concatenate([r, P[k]]); F = np.array(zip_strip(m, S)); F = F[:, ::-1] if near else F; x2, u2 = np.r_[np.full(len(E.u), x), XX[k]], np.r_[E.u, u[k]]; C2 = np.concatenate([E.c, c[k]]); s2 = np.r_[m, S][F].mean(1); mt = E.mat(s2, m)
        for a in sorted(set(mt)): b.add(V, F[mt == a], flat(a, x2, u2)[F[mt == a]], C2, a)
    halves(b, A.stones, lambda o, u_, z_: place(o, u_, z_), 1); halves(b, B.stones, lambda o, u_, z_: place(length + o, u_, z_), -1)
    def spot(r):
        x = r.uniform(.12, length - .12); s_ = r.uniform(.12, .88); i = int(np.clip(np.searchsorted(X, x), 0, len(X) - 1)); u_, z_ = np.interp(s_, S, u[i]), np.interp(s_, S, z[i]); under = z_ < lev[i, 0]
        if not under and r.random() > .25 or ("Sand" in str(A.mat(np.array([s_]), mA)[0]) or "Silt" in str(A.mat(np.array([s_]), mA)[0])) and r.random() < .75: return None
        big = 1.7 if abs(abs(s_ - .5) - .26) < .05 and r.random() < .3 else 1.; e = min(x, length - x); return place(x, u_, z_), min(big, e / .16)
    wide = abs(A.u[-1] - A.u[0]) / 2 + abs(B.u[-1] - B.u[0]) / 2; pebbles(b, int(stones * length * wide), spot, seed + 11, level=lambda x, y: (lv[0] + dz * smooth(x / length) + (lv[1] - lv[0]) * smooth(x / length)) if not R else -9); W = None
    if water:
        a, e = water; W = K.Buf(); n = max(len(a.u), len(e.u), 12); Q = np.linspace(0, 1, n); pa, pe = np.linspace(0, 1, len(a.u)), np.linspace(0, 1, len(e.u)); X2 = np.linspace(0, length, max(6, int(length / .2)) + 1); f = lambda s_, y: np.interp(Q, np.linspace(0, 1, len(y)), y); w2 = smooth(X2 / length)[:, None]
        ua, ue = np.interp(Q, pa, a.u), np.interp(Q, pe, e.u); za, ze = np.interp(Q, pa, a.z), np.interp(Q, pe, e.z); uu, zz = ua + (ue - ua) * w2, za + (ze - za) * w2; xx = np.broadcast_to(X2[:, None], uu.shape); steep = np.gradient(np.interp(X2, [0, length], [0, 0]) + dz * w2[:, 0] + (lv[1] - lv[0]) * w2[:, 0], X2)[:, None]; fd = smooth(np.minimum(X2, length - X2) / .5)[:, None]
        run = np.clip(-steep * 9, 0, 1); zz = zz + fd * (.004 + .010 * run) * noise(xx, uu, .35, seed + 7); foam = np.clip(run * (1.1 * noise(xx / 1.8, uu, .28, seed + 8) + .15), 0, .9) * fd; ca, ce = (np.stack([np.interp(Q, p_, s_.c[:, i]) for i in range(4)], -1) for p_, s_ in ((pa, a), (pe, e))); cc = ca + (ce - ca) * w2[..., None]; cc[..., 1] = np.maximum(cc[..., 1], foam)
        PW = place(xx, uu, zz); PW[0] = place(np.zeros(n), ua, za); PW[-1] = place(np.full(n, length), ue, ze); ff = np.stack([xx * L / length, uu], -1).reshape(-1, 2); grid(W, PW, cc, np.full((len(X2) - 1, n - 1), WATER, object), lambda a_, i: ff[i])
        W.exact = [(place(np.zeros(len(a.u)), a.u, a.z)), (place(np.full(len(e.u), length), e.u, e.z))]
    seam = []; end = place(length, 0., 0.); c1, s1 = math.cos(th), math.sin(th)
    for E, x, rot in ((A, 0., 0.), (B, length, th)):
        r = place(np.full(len(E.u), x), E.u, E.z); q = E.n; nn = np.stack([q[:, 0] * math.cos(rot) - q[:, 1] * math.sin(rot), q[:, 0] * math.sin(rot) + q[:, 1] * math.cos(rot), q[:, 2]], 1); seam += [(tuple(p), tuple(v)) for p, v in zip(r, nn)]
    def side(j, k): p = np.concatenate([[place(0., A.u[k], A.z[k])], P[:, j], [place(length, B.u[k], B.z[k])]]); return p, None, np.concatenate([[A.c[k]], c[:, j], [B.c[k]]]), [A.mats[k] if i < len(p) / 2 else B.mats[k] for i in range(len(p) - 1)]
    H = []; cols = np.interp(np.linspace(0, 1, 7), np.linspace(0, 1, len(S)), np.arange(len(S))).round().astype(int); step_ = max(1, int(round(1.6 / (length / rows)))); rr = list(range(0, len(X), step_)); rr = rr[:-1] + [len(X) - 1] if len(X) - 1 - rr[-1] < step_ / 2 and len(rr) > 1 else rr + [len(X) - 1]; full_ = np.concatenate([[place(np.zeros(len(S)), uA, zA)], P, [place(np.full(len(S), length), uB, zB)]]); rr = [0] + [i + 1 for i in rr[1:-1]] + [len(full_) - 1]
    for i0, i1 in zip(rr, rr[1:]):
        for j0, j1 in zip(cols, cols[1:]): q = full_[[i0, i0, i1, i1], [j0, j1, j0, j1]]; lo = q.copy(); lo[:, 2] = q[:, 2].min() - .25; H.append(np.concatenate([q, lo]))
    return dict(name=name, ground=b, water=W, seam=seam, hulls=H, right=side(0, 0), left=side(-1, -1), end=(tuple(float(v) for v in end), turn), length=length, fall=fall, level=(lv[0], lv[0] - fall), widths=(float(np.ptp(A.u)), float(np.ptp(B.u))))


def mouth(A, L, R, width, seed=1, stones=5., name="Mouth"):
    """A stream (section A) that runs out over a beach. L and R: end section of the strip on the x- side and start section of the strip on the x+ side (u = +y, towards the land). Origin as the beach strips: middle of the piece, x along the shore; the stream comes from +y."""
    if len(L.u) != len(R.u) or np.abs(L.u - R.u).max() > .002: raise ValueError("a mouth needs the same beach on both sides")
    h = width / 2; y = L.u[::-1]; zL, zR = L.z[::-1], R.z[::-1]; cL, cR = L.c[::-1], R.c[::-1]; t = (y[0] - y) / (y[0] - y[-1]); pad = lambda a, e: np.linspace(a, e, max(2, int(abs(e - a) / .08) + 1)); x = np.r_[pad(-h, A.u[0])[:-1], A.u, pad(A.u[-1], h)[1:]]; k0, k1 = len(pad(-h, A.u[0])) - 1, len(pad(A.u[-1], h)) - 1
    zT = np.r_[np.linspace(zL[0], A.z[0], k0 + 1)[:-1], A.z, np.linspace(A.z[-1], zR[0], k1 + 1)[1:]]; cT = np.concatenate([np.repeat(A.c[:1], k0, 0), A.c, np.repeat(A.c[-1:], k1, 0)]); s = (x + h) / width; T, S = t[:, None], s[None]; zB = zL[-1] + (zR[-1] - zL[-1]) * s; sag = 1 - .55 * T
    z = (1 - T) * zT + T * zB + (1 - S) * zL[:, None] + S * zR[:, None] - ((1 - T) * ((1 - S) * zL[0] + S * zR[0]) + T * ((1 - S) * zL[-1] + S * zR[-1])); X, Y = np.meshgrid(x, y); inn = smooth(np.minimum(X + h, h - X) / .5) * smooth((y[0] - Y) / .5); z = z + inn * (.012 * noise(X, Y, .3, seed) + .035 * noise(X, Y, 1.1, seed + 1) * smooth(T / .3)); z = np.where(T >= 1, zB, z)
    C = (1 - T)[..., None] * cT + T[..., None] * ((1 - S)[..., None] * cL[-1] + S[..., None] * cR[-1]); e = np.minimum(X + h, h - X); g = smooth(1 - e / .8)[..., None]; C = C * (1 - g) + g * np.where((X < 0)[..., None], cL[:, None], cR[:, None]); lev0, lev1 = A.level, L.level; lev = lev0 + (lev1 - lev0) * smooth(T / .62); wet = smooth(1 - (z - lev) / .10); C[..., 0] = np.maximum(C[..., 0] * (1 - inn) + inn * .25, wet * inn + C[..., 0] * (1 - inn)); P = np.stack([X, Y, z], -1); b = K.Buf()
    xm, ym, tm = (X[:-1, :-1] + X[1:, 1:]) / 2, (Y[:-1, :-1] + Y[1:, 1:]) / 2, (T[:-1] + T[1:]) / 2; mA = np.array([A.mats[0]] * k0 + A.mats + [A.mats[-1]] * k1, object); dry = z[:-1, :-1] > lev[:-1] + .02; sand = "M_BM_WetSand" if any("Sand" in q for q in L.mats) else max(set(L.mats), key=L.mats.count); mats = np.where(tm + .13 * noise(xm, ym, .45, seed + 3) < np.where(dry, .10, .30), np.broadcast_to(mA, xm.shape), sand)
    XY = np.stack([X, Y], -1).reshape(-1, 2); own = set(A.mats) - {sand}; grid(b, P, C, mats, lambda a, i: (np.stack([y[0] - XY[i, 1], XY[i, 0]], 1) if a in own else XY[i]) / K.TILE_M[a], flip=False); halves(b, A.stones, lambda o, u_, z_: (u_, y[0] - o, z_), 1)
    for E, x_, k in ((L, -h, 1), (R, h, -1)): halves(b, E.stones, lambda o, u_, z_: (x_ + o, u_, z_), k)
    tree = BVHTree.FromPolygons(P.reshape(-1, 3).tolist(), [q for i in range(len(y) - 1) for j in range(len(x) - 1) for q in [((i * len(x) + j), (i + 1) * len(x) + j, (i + 1) * len(x) + j + 1, i * len(x) + j + 1)]])
    def spot(r):
        q = abs(r.normal(0, .3)); y_ = y[0] - .15 - q * (y[0] - y[-1]); x_ = r.uniform(A.u[0] * .8, A.u[-1] * .8) * (1 + .3 * q)
        if y_ < y[-1] + .2 or abs(x_) > h - .2: return None
        k = tree.ray_cast(Vector((x_, y_, 9)), Vector((0, 0, -1)))[0]; return (np.array(k), 1.) if k else None
    pebbles(b, int(stones * width * 3), spot, seed + 11, level=lambda x_, y_: lev1)
    rot = lambda q: np.stack([q[:, 1], -q[:, 0], q[:, 2]], 1); seam = [((u_, y[0], z_), tuple(v)) for u_, z_, v in zip(A.u, A.z, rot(A.n))] + [((-h, u_, z_), (v[0], v[1], v[2])) for u_, z_, v in zip(L.u, L.z, L.n)] + [((h, u_, z_), (v[0], v[1], v[2])) for u_, z_, v in zip(R.u, R.z, R.n)]
    H = []; jj = np.linspace(0, len(x) - 1, 8).round().astype(int); ii = np.linspace(0, len(y) - 1, 5).round().astype(int)
    for i0, i1 in zip(ii, ii[1:]):
        for j0, j1 in zip(jj, jj[1:]): q = P[[i0, i0, i1, i1], [j0, j1, j0, j1]]; lo = q.copy(); lo[:, 2] = q[:, 2].min() - .25; H.append(np.concatenate([q, lo]))
    top = lambda j: (P[0, j], C[0, j], mats[0, min(j, mats.shape[1] - 1)]); a = [top(j) for j in range(k0 + 1)]; e = [top(j) for j in range(len(x) - k1 - 1, len(x))]; pack = lambda q: (np.array([i[0] for i in q]), None, np.array([i[1] for i in q]), [i[2] for i in q[:-1]])
    return dict(name=name, ground=b, water=None, seam=seam, hulls=H, land=(pack(a), pack(e)), sea=(P[-1], None, C[-1], [sand] * (len(x) - 1)), level=(lev0, lev1), width=width, lev=lambda x_, y_: lev0 + (lev1 - lev0) * float(smooth((y[0] - y_) / (y[0] - y[-1]) / .62)))


# ---- land and water sheets ----
def fill(rings, outer, height, size, seed, holes=True, eps=1e-6):
    """Triangles between closed lines (kept point for point) and an outer line. height(x, y, distance) for the free points; size(distance) = wanted edge length. Returns points, triangles, index of the ring point or -1, distance to the rings."""
    rng = np.random.default_rng(seed); E, V, own = [], [], []
    for r in rings: n = len(V); V += [tuple(p) for p in r]; E += [(n + i, n + (i + 1) % len(r)) for i in range(len(r))]
    k = kdtree.KDTree(max(len(V), 1)); [k.insert((p[0], p[1], 0), i) for i, p in enumerate(V)]; k.balance(); near = lambda x, y: k.find((x, y, 0))[2]; own = list(range(len(V))); n = len(V); per = [math.dist(outer[i - 1], outer[i]) for i in range(len(outer))]
    for i in range(len(outer)):
        a, b = outer[i - 1], outer[i]; m = max(1, int(per[i] / min(1.5, size(near(*a)))))
        for j in range(m): V.append((a[0] + (b[0] - a[0]) * j / m, a[1] + (b[1] - a[1]) * j / m, None))
    E += [(n + i, n + (i + 1) % (len(V) - n)) for i in range(len(V) - n)]; x0, y0, x1, y1 = G.box(outer); lo = size(0.); lev = [lo * 2 ** i for i in range(9)]; P2 = [np.array([p[:2] for p in r]) for r in rings]; O2 = np.array([p[:2] for p in outer])
    def within(q, poly):
        if len(q) > 4000: return np.concatenate([within(q[i:i + 4000], poly) for i in range(0, len(q), 4000)])
        a, b = poly, np.roll(poly, 1, 0); y = q[:, 1:2]; s = (a[None, :, 1] > y) != (b[None, :, 1] > y); d = np.where(b[:, 1] == a[:, 1], 1e-12, b[:, 1] - a[:, 1]); return (s & (q[:, :1] < (b[:, 0] - a[:, 0])[None] * (y - a[None, :, 1]) / d[None] + a[None, :, 0])).sum(1) % 2 == 1
    for h in lev:
        X, Y = np.meshgrid(np.arange(x0, x1, h), np.arange(y0, y1, h * .866)); X = X + (np.arange(X.shape[0]) % 2)[:, None] * h / 2; q = np.stack([X.ravel(), Y.ravel()], 1) + rng.uniform(-.22, .22, (X.size, 2)) * h; q = q[within(q, O2)]
        for r in P2: q = q[~within(q, r)] if holes else q
        for x, y in q:
            d = near(x, y); s = size(d)
            if (h <= s < 2 * h or (h == lev[0] and s < h)) and d > .55 * h and G.to_edge((x, y), outer) > .4 * h: V.append((x, y, None))
    q = delaunay_2d_cdt([Vector(p[:2]) for p in V], E, [], 0, eps); W = np.array([v[:] for v in q[0]]); F = np.array([f for f in q[2] if len(f) == 3]); m = W[F].mean(1); ok = within(m, O2)
    for r in P2: ok &= ~within(m, r) if holes else True
    F = F[ok]; src = [min(o) if o else -1 for o in q[3]]; z = np.empty(len(W)); idx = np.full(len(W), -1); D = np.zeros(len(W))
    for i, (x, y) in enumerate(W):
        j = src[i]
        if 0 <= j < n: z[i] = V[j][2]; idx[i] = j; W[i] = V[j][:2]
        else: D[i] = near(x, y); z[i] = height(x, y, D[i])
    u, inv = np.unique(F, return_inverse=True); F = inv.reshape(-1, 3); W, z, idx, D = W[u], z[u], idx[u], D[u]; a, b, c = (W[F[:, i]] for i in range(3)); neg = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]) < 0; F[neg] = F[neg][:, ::-1]; return np.c_[W, z], F, idx, D


def corner(o):
    """Normals of a generated surface by rounded position, for the mesh that joins it next."""
    me = o.data; out = {}; g = [m.name.split(".")[0] in GROUND for m in me.materials]; V = [tuple(round(float(np.float32(c)), 3) for c in v.co) for v in me.vertices]
    for q in me.polygons:
        if g[q.material_index]:
            for i in q.loop_indices: k = V[me.loops[i].vertex_index]; out[k] = out.get(k, 0) + np.array(me.corner_normals[i].vector)
    return {k: v / max(np.linalg.norm(v), 1e-9) for k, v in out.items()}


def build(name, buf, seam, folder, hulls=(), sharp=52., area=True):
    """Object with the seam normals of the neighbours, its collision hulls and an FBX. Returns (object, triangles)."""
    me = K.to_mesh(name, buf, "", sharp=sharp); N = np.empty(len(me.loops) * 3, np.float32); me.corner_normals.foreach_get("vector", N); N = N.reshape(-1, 3).copy(); vi = np.empty(len(me.loops), int); me.loops.foreach_get("vertex_index", vi); g = np.array([m.name.split(".")[0] in GROUND | {WATER} for m in me.materials]); mi = np.empty(len(me.polygons), int); me.polygons.foreach_get("material_index", mi); tot = np.empty(len(me.polygons), int); me.polygons.foreach_get("loop_total", tot); lm = g[np.repeat(mi, tot)]
    V = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", V); V = V.reshape(-1, 3); k = [tuple(q) for q in np.round(V, 3).tolist()]; acc = {}                      # the surface is one part per material: join the normals across the parts first
    for i, v in enumerate(vi):
        if lm[i]: acc.setdefault(k[v], []).append(i)
    want = {tuple(q): n for q, n in zip(np.round(np.array([p for p, _ in seam], np.float32).reshape(-1, 3), 3).tolist(), [n for _, n in seam])}; hit = 0
    for q, L in acc.items():
        n = want.get(q)
        if n is not None: hit += 1
        else:
            n = N[L].sum(0); n = n / max(np.linalg.norm(n), 1e-9)
            if len({vi[i] for i in L}) < 2: continue
        N[L] = n
    me.normals_split_custom_set(N.tolist()); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); objs = [o]
    for i, h in enumerate(hulls): c = bpy.data.objects.new("UCX_%s_%02d" % (name, i + 1), K.hull_mesh("UCX_%s_%02d" % (name, i + 1), h.tolist())); bpy.context.scene.collection.objects.link(c); objs.append(c)
    os.makedirs(folder, exist_ok=True); K.export_fbx(os.path.join(folder, name + ".fbx"), objs); me.calc_loop_triangles(); return o, len(me.loop_triangles), hit, len(want)
