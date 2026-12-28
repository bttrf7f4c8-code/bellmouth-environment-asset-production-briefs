"""cut_caps.py: closes the cut ends of bodies that stop at the edge of a module.

Stones, kerbs and beds that run through a module were cut at its ends without a closing face. Joined modules hide that; at the free end of a row one could look into the stone.
wrap(batch, names) puts a flat face into every closed flat outline at the outer edge of the named pieces. The shape, the size and the joints of the pieces stay the same."""
import collections
import bmesh
import numpy as np
import orra_core as core
from mathutils import Vector
from mathutils.geometry import tessellate_polygon

SHEETS = ("Foliage", "GardenLeaf", "ReedBlade", "HarborWeed", "Glass", "WaterFilm", "WaterSurface", "WaterfallSheet", "FallingWater", "Pane")          # single sheets by design

GROUND = ("Silt", "Grass", "Meadow", "Turf", "Earth", "Gravel", "Pebble", "Sand", "Mud", "Soil", "Grit", "Moss", "ShoreRock", "Forest", "Path")          # ground sheets end in an open line by design

def _inside(p, poly):
    r = np.zeros(len(p), bool)
    for (x0, y0), (x1, y1) in zip(poly, np.roll(poly, -1, 0)):
        if y0 != y1: r ^= ((y0 > p[:, 1]) != (y1 > p[:, 1])) & (p[:, 0] < (x1 - x0) * (p[:, 1] - y0) / (y1 - y0) + x0)
    return r

def _covered(loop, tri, n=40):
    if not len(tri): return False
    lo, hi = loop.min(0), loop.max(0); g = np.stack(np.meshgrid(*[np.linspace(a, b, n + 2)[1:-1] + 1.3e-4 for a, b in zip(lo, hi)]), -1).reshape(-1, 2); g = g[_inside(g, loop)]
    if not len(g): return True
    hit = np.zeros(len(g), bool)
    for t in tri[(tri.max(1) > lo).all(1) & (tri.min(1) < hi).all(1)]: hit |= _inside(g, t)
    y, z = loop.T; A = abs(np.dot(y, np.roll(z, -1)) - np.dot(z, np.roll(y, -1))) / 2 * 1e4
    return (1 - hit.mean()) * A < 2.0          # cm2 that stay open

def outlines(V, F, M, mats, min_cm2, planes=(), edge=.05, tol=4e-5):
    """[(corner points in order, axis, side, material index)] of the open flat ends."""
    keep = np.array([not any(k in n for k in SHEETS) for n in mats])[M]; F, M = F[keep], M[keep]; q4 = F[:, 3] >= 0; T = np.vstack([F[:, :3], F[q4][:, [0, 2, 3]]]); mt = np.r_[M, M[q4]]
    _, idx = np.unique(np.round(V / tol).astype(np.int64), axis=0, return_inverse=True); idx = idx.reshape(-1); W = idx[T]; good = (W[:, 0] != W[:, 1]) & (W[:, 1] != W[:, 2]) & (W[:, 0] != W[:, 2]); W, mt = W[good], mt[good]
    P = np.zeros((idx.max() + 1, 3)); P[idx] = V; lo, hi = V.min(0), V.max(0); out = []
    E = np.sort(np.concatenate([W[:, [0, 1]], W[:, [1, 2]], W[:, [2, 0]]]), 1); m = np.tile(mt, 3); third = np.concatenate([W[:, 2], W[:, 0], W[:, 1]]); u, first, count = np.unique(E, axis=0, return_index=True, return_counts=True); one = count % 2 == 1; E, m, third = u[one], m[first[one]], third[first[one]]
    Nn = np.cross(P[W[:, 1]] - P[W[:, 0]], P[W[:, 2]] - P[W[:, 0]])          # only faces that look outward can close an end; the back of a thin slice cannot
    Nu = (Nn / np.maximum(np.linalg.norm(Nn, axis=1), 1e-12)[:, None])[first[one] % len(W)]
    root = np.arange(len(P))          # connected bodies: a thin slice of a stone that belongs to the next module must be closed within its own thickness
    while True:
        lowest = root[W].min(1); new = root.copy(); np.minimum.at(new, W.ravel(), np.repeat(lowest, 3)); new = new[new]
        if (new == root).all(): break
        root = new
    def thick(v, ax, side, face): b = P[root == root[v]][:, ax]; return float(((face - b) * side).max())
    for ax in (0, 1):
        o = 1 - ax
        cuts = [(d, f) for a, d, f in planes if a == ax]          # the planes at which this piece was cut; where there is none, the outermost edge of the piece
        for side, face in cuts + [(d, f) for d, f in ((-1, lo[ax]), (1, hi[ax])) if d not in [c[0] for c in cuts]]:
            exact = (side, face) in cuts
            near = (np.abs(P[E][:, :, ax] - face) < edge).all(1); q = collections.defaultdict(list); flat, into = {}, {}
            for (a, b), k, c, nn in zip(E[near], m[near], third[near], Nu[near]):
                into[a, b] = into[b, a] = (P[a, ax] - P[c, ax]) * side > -1e-4; flat[a, b] = flat[b, a] = abs(P[c, ax] - P[a, ax]) < 2e-3 and nn[ax] * side > .5
                if abs(P[a, ax] - P[b, ax]) < 1e-3: q[a].append((b, k)); q[b].append((a, k))
            seen, closed = set(), set()
            for s in q:
                if s in seen or len(q[s]) != 2: continue
                loop, prev, cur, ok = [s], None, s, True
                while True:
                    nx = [b for b, _ in q[cur] if b != prev]
                    if len(q[cur]) != 2 or not nx: ok = False; break
                    prev, cur = cur, nx[0]
                    if cur == s: break
                    if cur in seen or len(loop) > 5000: ok = False; break
                    loop.append(cur)
                seen.update(loop)
                if not ok or len(loop) < 3 or np.ptp(P[loop][:, ax]) > 2e-3 or np.mean([flat[e] or not into[e] for e in zip(loop, loop[1:] + loop[:1])]) > .5 and not (exact and np.abs(P[loop][:, ax] - face).max() < 5e-5): continue          # a cut that only grazes a rough face tears holes in it: they are closed as well
                closed.update(loop)
                y, z = P[loop][:, o], P[loop][:, 2]; A = abs(np.dot(y, np.roll(z, -1)) - np.dot(z, np.roll(y, -1))) / 2 * 1e4
                if A >= min_cm2 and not _covered(P[loop][:, [o, 2]], P[W][:, :, [o, 2]][(np.abs(P[W][:, :, ax] - P[loop][:, ax].mean()) < min(6e-3, thick(s, ax, side, P[loop][:, ax].mean()) + 1e-4)).all(1) & (Nn[:, ax] * side > 0)]): out.append((P[loop], ax, side, int(q[s][0][1]), thick(s, ax, side, P[loop][:, ax].mean())))
            q2 = collections.defaultdict(list)
            for (a, b), k in zip(E[near], m[near]):
                if max(abs(P[a, ax] - face), abs(P[b, ax] - face)) < .02 and not (a in closed or b in closed): q2[a].append((b, k)); q2[b].append((a, k))
            done = set(closed)
            for net, flatness, reach in ((q, 2e-3, 6e-3), (q2, .02, .025)):
                """1: bodies without a back face (facing stones, setts): the cut edge is an open line, the straight way between its two ends closes it.
                2: stones that end right at the module edge: the rounded front stays, the side face was cut away, so the outline is not flat; the face follows it."""
                for s in sorted(net, key=lambda v: len(net[v])):
                    if s in done or (len(net[s]) != 1 and net is q) or len(net[s]) > 2 or any(g in mats[net[s][0][1]] for g in GROUND): continue
                    line, prev, cur, ring = [s], None, s, False
                    while len(line) < 5000:
                        nx = [b for b, _ in net[cur] if b != prev]
                        if not nx or len(net[cur]) > 2: break
                        prev, cur = cur, nx[0]
                        if cur in line or cur in done: ring = cur == s; break
                        line.append(cur)
                    if len(line) < 3 or np.ptp(P[line][:, ax]) > flatness or np.mean([flat[e] or not into[e] for e in zip(line, line[1:])]) > .5: continue
                    chord = 0. if ring else np.linalg.norm(P[line[0]] - P[line[-1]]); y, z = P[line][:, o], P[line][:, 2]; A = abs(np.dot(y, np.roll(z, -1)) - np.dot(z, np.roll(y, -1))) / 2 * 1e4
                    if A < max(min_cm2, 8.) or chord > 1. or A / 1e4 < .012 * np.hypot(np.ptp(y), np.ptp(z)): continue
                    done.update(line)
                    if not _covered(P[line][:, [o, 2]], P[W][:, :, [o, 2]][(np.abs(P[W][:, :, ax] - P[line][:, ax].mean()) < min(reach, thick(s, ax, side, P[line][:, ax].mean()) + 1e-4)).all(1) & (Nn[:, ax] * side > 0)]): out.append((P[line], ax, side, int(net[s][0][1]), thick(s, ax, side, P[line][:, ax].mean())))
    return out

FILL = ("Joint", "Earth", "Gravel", "Mortar", "Sand", "Mud", "Soil", "Turf")          # beds and fillings: they give way to stones and timber
def _share(a, b, n=80):
    """Part of the outline a that lies inside the outline b (or the triangles b)."""
    lo, hi = a.min(0), a.max(0); g = np.stack(np.meshgrid(*[np.linspace(x, y, n + 2)[1:-1] + 1.3e-4 for x, y in zip(lo, hi)]), -1).reshape(-1, 2); g = g[_inside(g, a)]
    if not len(g): return 0.
    if b.ndim == 2: return _inside(g, b).mean()
    hit = np.zeros(len(g), bool)
    for t in b[(b.max(1) > lo).all(1) & (b.min(1) < hi).all(1)]: hit |= _inside(g, t)
    return hit.mean()

def _fill(name): return any(k in name for k in FILL)

def depths(R, V, T, M, mats, step=.0025):
    """Two bodies that run into each other end in the same plane. Stones and timber keep it; a second face goes 2.5 mm behind the first one, a third one 5 mm.
    Also returns the triangles of beds that were closed already and lie in front of a stone: they go back as well."""
    order = sorted(range(len(R)), key=lambda i: (_fill(mats[R[i][3]]), -np.ptp(R[i][0], axis=0).max())); lev = {}; isfill = np.array([_fill(m) for m in mats])[M]; back = {}
    for i in order:
        P, ax, side, k = R[i][:4]; q = [1 - ax, 2]; pl = P[:, ax].mean(); t = V[T]; on = (np.abs(t[:, :, ax] - pl) < 1.2e-3).all(1); t = t[:, :, q]; me_ = P[:, q]
        used = {lev[j] for j in lev if R[j][1] == ax and abs(R[j][0][:, ax].mean() - pl) < .002 and max(_share(me_, R[j][0][:, q]), _share(R[j][0][:, q], me_)) > .0008}
        hard, soft = on & ~isfill, on & isfill
        if hard.any() and _share(me_, t[hard]) > .0008: used.add(0)
        if soft.any() and _share(me_, t[soft]) > .0008:
            if _fill(mats[k]): used |= {0, 2}
            else: back.update({int(f): (ax, side) for f in np.flatnonzero(soft)})
        for n in range(1, 5):          # closing faces of an earlier pass
            tn = V[T]; tn = tn[(np.abs(tn[:, :, ax] - (pl - side * n * step)) < 6e-4).all(1)][:, :, q]
            if len(tn) and _share(me_, tn) > .0008: used.add(n)
        lev[i] = next(n for n in range(99) if n not in used)
    return [lev[i] * step for i in range(len(R))], back

def _unfold(q, tri, a):
    """False for the triangles that turn the other way round and lie over the rest; a second lobe beside the first one stays."""
    i, j, k = tri.T; a = a * np.sign((j - i) * (k - j) * (i - k)); turned = a * np.sign(a.sum()) < 0          # measured in the order of the outline: the triangulation itself hides such turns
    ok = ~turned; base = q[tri[~turned]]
    for i in np.flatnonzero(turned):
        t = q[tri[i]]; c = t.mean(0); pts = np.vstack([c, (t + c) / 2]); hit = np.zeros(4, bool)
        for b in base[(base.max(1) > t.min(0)).all(1) & (base.min(1) < t.max(0)).all(1)]: hit |= _inside(pts, b)
        ok[i] = hit.sum() < 2
    return ok

def close_ends(me, planes=(), min_cm2=3.):
    """Adds the closing faces to a finished mesh; returns their number."""
    n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", v); V = v.reshape(-1, 3).astype(float); me.calc_loop_triangles(); t = len(me.loop_triangles); T = np.empty(t * 3, np.int32); me.loop_triangles.foreach_get("vertices", T); M = np.empty(t, np.int32); me.loop_triangles.foreach_get("material_index", M)
    mats = [m.name for m in me.materials]; R = outlines(V, np.c_[T.reshape(-1, 3), np.full(t, -1)], M, mats, min_cm2, planes)
    if not R: return 0
    T = T.reshape(-1, 3); deeps, back = depths(R, V, T, M, mats); poly = np.empty(t, np.int32); me.loop_triangles.foreach_get("polygon_index", poly)
    bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); uvl, cl = bm.loops.layers.uv["UVMap"], bm.loops.layers.float_color.get("Col"); old = list(bm.verts); bm.faces.ensure_lookup_table(); new = {}
    gone = {bm.faces[int(poly[i])] for i in back} if back else set()
    for f, (ax, side) in {bm.faces[int(poly[i])]: w for i, w in back.items()}.items():                # closed beds in front of stones: the same face again, 5 mm further in
        for v in f.verts:
            if (v, ax, side) not in new: c = v.co.copy(); c[ax] -= side * .005; new[v, ax, side] = bm.verts.new(c)
        g = bm.faces.new([new[v, ax, side] for v in f.verts], f); [l.copy_from(o) for l, o in zip(g.loops, f.loops)]
    at = [tuple(p) for p in np.round(V, 4).tolist()]; placed = {tuple(sorted((at[a], at[b], at[c]))) for a, b, c in T}; used = {(at[t[i]], at[t[(i + 1) % 3]]) for t in T for i in range(3)}          # faces and edges that are there already
    for (P, ax, side, k, thin), deep in zip(R, deeps):
        if deep > thin - 4e-4: deep = max(0., min(6e-4 * round(deep / .0025), thin - 4e-4))          # stays inside a slice of a few millimetres
        q = P[:, [1 - ax, 2]]; keep = [0]          # corner points closer than half a millimetre (seen from the end) would make hair-thin triangles that turn over
        for i in range(1, len(P)):
            if np.linalg.norm(q[i] - q[keep[-1]]) > 5e-4: keep.append(i)
        if len(keep) > 3 and np.linalg.norm(q[keep[-1]] - q[0]) < 5e-4: keep.pop()
        if len(keep) < 3: continue
        P = P[keep]
        tri = np.array(tessellate_polygon([[Vector(p) for p in P]]), int)
        if not len(tri): continue
        a = np.cross(P[tri[:, 1]] - P[tri[:, 0]], P[tri[:, 2]] - P[tri[:, 0]]); good = (np.abs(a[:, ax]) > 1e-7) & (np.abs(a[:, ax]) > np.where(np.linalg.norm(a, axis=1) < 6e-4, .9, .3) * np.linalg.norm(a, axis=1)); tri, a = tri[good], a[good][:, ax]; keep = _unfold(P[:, [1 - ax, 2]], tri, a); tri, a = tri[keep], a[keep]          # where an outline crosses itself, faces fold back over others: left out
        tri = np.where((a * side > 0)[:, None], tri, tri[:, ::-1])          # no slivers that lie across the end
        tri = np.array([t for t in tri.tolist() if tuple(sorted(tuple(np.round(P[i], 4)) for i in t)) not in placed], int).reshape(-1, 3)          # faces the stone has already
        if deep < 1e-4 and any((tuple(np.round(P[t[i]], 4)), tuple(np.round(P[t[(i + 1) % 3]], 4))) in used for t in tri for i in range(3)): deep = 2e-4          # the outline folds over a sliver of the stone: the plate stands free, 0.2 mm behind it
        tile = core.TILE_M.get(mats[k], 1.); col = [next((tuple(l[cl]) for l in old[int(np.abs(V - p).sum(1).argmin())].link_loops), None) if cl else None for p in P]; P = P.copy(); P[:, ax] -= side * deep; vs = [bm.verts.new(p) for p in P]
        for f_ in tri:
            key = tuple(sorted(tuple(np.round(P[i], 4)) for i in f_))
            if key in placed or len(set(key)) < 3: continue          # never the same face twice
            c = [tuple(np.round(P[i], 4)) for i in f_]; e = {(c[0], c[1]), (c[1], c[2]), (c[2], c[0])}
            if e & used and np.linalg.norm(np.cross(P[f_[1]] - P[f_[0]], P[f_[2]] - P[f_[0]])) < 3e-3: continue          # lies over a face that is there already
            placed.add(key); used |= e
            f = bm.faces.new([vs[i] for i in f_]); f.material_index = k; f.smooth = True
            for l, i in zip(f.loops, f_):
                l[uvl].uv = (P[i, 1 - ax] / tile, P[i, 2] / tile)
                if col[i]: l[cl] = col[i]
    bm.normal_update(); bm.to_mesh(me); bm.free(); me.update(); return len(R)

def _old_plates(bm, w, P, x, side, C):
    """End plates of the first version that stand free in the end plane: joined to no other face, turned outwards, inside the outline C. Where they fill the section no second one is built behind them; where gaps are left between them the section takes their place, at both ends alike."""
    flat = [f for f in bm.faces if f.normal[0] * side > .999 and all(abs(l.vert.co[0] - x) < 1e-3 for l in f.loops)]; F = set(flat); par = {}
    def top(k):
        while par.setdefault(k, k) != k: k = par[k]
        return k
    ed = collections.defaultdict(list); bad = set()
    for f in bm.faces:
        for l in f.loops:
            a, b = int(w[l.vert.index]), int(w[l.link_loop_next.vert.index]); ed[min(a, b), max(a, b)].append(f)
    for fs in ed.values():
        q = [f for f in fs if f in F]
        for f in q[1:]: par[top(f.index)] = top(q[0].index)
        if q and len(q) < len(fs): bad.add(q[0].index)
    size = collections.Counter()
    for f in flat: size[top(f.index)] += f.calc_area()
    y, z = C[:, 1], C[:, 2]; whole = abs(np.dot(y, np.roll(z, -1)) - np.dot(z, np.roll(y, -1))) / 2; bad = {top(k) for k in bad}; bad = {k for k in bad if size[k] < .5 * whole}          # a net of plates as large as the section is a backing too, even where it touches the rock; the section behind it closes everything inside its outline
    y, z = C[:, 1], C[:, 2]; y1, z1 = np.roll(y, -1), np.roll(z, -1); out = []
    for f in flat:
        if top(f.index) in bad: continue
        c = f.calc_center_median(); m = (z > c[2]) != (z1 > c[2]); cut = y[m] + (c[2] - z[m]) * (y1[m] - y[m]) / (z1[m] - z[m])
        if (cut > c[1]).sum() % 2: out.append(f)
    return out

def _open_share(C, plates, step=.01):
    """Share of the section C that no plate covers, looked at every centimetre. The sum of the areas would not do: plates may overlap in one place and leave a slit in another."""
    if not plates: return 1.
    y, z = np.meshgrid(np.arange(C[:, 1].min() + step / 2, C[:, 1].max(), step), np.arange(C[:, 2].min() + step / 2, C[:, 2].max(), step), indexing="ij"); in_ = np.zeros(y.shape, bool); hit = np.zeros(y.shape, bool)
    for a, b in zip(C, np.roll(C, -1, 0)):
        m = (a[2] > z) != (b[2] > z)
        if abs(b[2] - a[2]) > 1e-12: in_ ^= m & (y < a[1] + (z - a[2]) * (b[1] - a[1]) / (b[2] - a[2]))
    for f in plates:
        q = np.array([v.co for v in f.verts])[:, 1:]; lo, hi = np.maximum(((q.min(0) - (y[0, 0], z[0, 0])) / step).astype(int) - 1, 0), ((q.max(0) - (y[0, 0], z[0, 0])) / step).astype(int) + 2; s = np.s_[lo[0]:hi[0], lo[1]:hi[1]]; e = [(b[0] - a[0]) * (z[s] - a[1]) - (b[1] - a[1]) * (y[s] - a[0]) for a, b in zip(q, np.roll(q, -1, 0))]; hit[s] |= np.all([k >= -1e-6 for k in e], 0) | np.all([k <= 1e-6 for k in e], 0)
    return float((in_ & ~hit).sum() / max(in_.sum(), 1))

def close_sections(me, recess=.0037):
    """Rock and slope modules: the surface is one sheet over a stepped core, so a gap of a few centimetres stays between them at the two ends (X).
    The edge line of the sheet is closed downwards to a full cross-section, 3.7 mm behind the end (the closing faces of single stones lie at 0, 2.5 and 5 mm). Returns the number of sections."""
    bm = bmesh.new(); bm.from_mesh(me); uvl, cl = bm.loops.layers.uv["UVMap"], bm.loops.layers.float_color.get("Col"); V = np.array([v.co for v in bm.verts]); mats = [m.name for m in me.materials]
    _, w = np.unique(np.round(V / 4e-5).astype(np.int64), axis=0, return_inverse=True); w = w.reshape(-1); P = np.zeros((w.max() + 1, 3)); P[w] = V; edges = collections.defaultdict(list); col = {}
    for f in bm.faces:
        for l in f.loops:
            a, b = int(w[l.vert.index]), int(w[l.link_loop_next.vert.index])
            if a != b: edges[min(a, b), max(a, b)].append(f.material_index)
            if cl: col[a] = tuple(l[cl])
    made = 0; gone = set()
    for side, x in ((-1, V[:, 0].min()), (1, V[:, 0].max())):
        q = collections.defaultdict(list); n_side = 0
        for (a, b), ms in edges.items():
            if len(ms) % 2 and abs(P[a, 0] - x) < 1e-3 and abs(P[b, 0] - x) < 1e-3: q[a].append(b); q[b].append(a)
        for s in [v for v in q if len(q[v]) == 1]:
            line, prev = [s], None
            while True:
                nx = [b for b in q[line[-1]] if b != prev]
                if len(nx) != 1 or len(line) > 9999: break
                prev = line[-1]; line.append(nx[0])
            Q = P[line]
            if len(line) < 20 or len(q[line[-1]]) != 1 or np.ptp(Q[:, 1]) < 1. or Q[0, 1] > Q[-1, 1]: continue          # one line from front to back, taken once
            low = max(V[:, 2].min(), Q[:, 2].min() - .12); C = np.vstack([Q, [x, Q[-1, 1], low], [x, Q[0, 1], low]]); C[:, 0] = x - side * (recess + .0012 * n_side); keep = [0]
            for i in range(1, len(C)):
                if np.linalg.norm(C[i] - C[keep[-1]]) > 5e-4: keep.append(i)
            C = C[keep]; tri = np.array(tessellate_polygon([[Vector(c) for c in C]]), int); y, z = C[:, 1], C[:, 2]
            n = np.cross(C[tri[:, 1]] - C[tri[:, 0]], C[tri[:, 2]] - C[tri[:, 0]])[:, 0]; area = abs(np.dot(y, np.roll(z, -1)) - np.dot(z, np.roll(y, -1))) / 2; assert abs(np.abs(n).sum() / 2 - area) < .002 * area + 1e-4, "section does not fill"
            ms = [m for a, b in zip(line, line[1:]) for m in edges[min(a, b), max(a, b)] if not any(g in mats[m] for g in GROUND)]; k = max(set(ms), key=ms.count) if ms else next((i for i, m in enumerate(mats) if "Cliff" in m or "Rock" in m), 0)
            plates = _old_plates(bm, w, P, x, side, C)
            if _open_share(C, plates) < .0008: continue          # this side has a full end plate already
            gone.update(plates)                # plates with gaps between them: the section takes their place
            tile = core.TILE_M.get(mats[k], 1.); vs = [bm.verts.new(c) for c in C]; col_ = [col.get(line[i]) if i < len(line) else col.get(line[-1]) for i in keep]
            keep = _unfold(C[:, 1:], tri, n)
            for t, a, ok in zip(tri, n, keep):
                if abs(a) < 1e-7 or not ok: continue          # folded back over the others
                t = t if a * side > 0 else t[::-1]; f = bm.faces.new([vs[i] for i in t]); f.material_index = k; f.smooth = True
                for l, i in zip(f.loops, t):
                    l[uvl].uv = (C[i, 1] / tile, C[i, 2] / tile)
                    if cl and col_[i]: l[cl] = col_[i]
            made += 1; n_side += 1          # a second section on this side stands 1.2 mm further back
    if gone: bmesh.ops.delete(bm, geom=list(gone), context="FACES")
    bm.normal_update(); bm.to_mesh(me); bm.free(); me.update(); return made

def snap_seam(me, ax, half, tol=.003):
    """Tiles that repeat along ax between -half and +half: a vertex of one end that misses its counterpart by less than tol is moved onto it."""
    V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", V); V = V.reshape(-1, 3); lo, hi = (np.where(np.abs(V[:, ax] - s * half) < 6e-4)[0] for s in (-1, 1)); k = [i for i in range(3) if i != ax]; n = 0
    for p, q in ((lo, hi), (hi, lo)):
        D = np.linalg.norm(V[p][:, None][..., k] - V[q][None][..., k], axis=2); j = D.argmin(1); d = D.min(1)
        for i in np.where((d > 2e-4) & (d < tol))[0]: V[np.ix_([p[i]], k)] = V[q[j[i]]][k]; n += 1
    V[lo, ax] = -half; V[hi, ax] = half; me.vertices.foreach_set("co", V.ravel()); me.update(); print("seam vertices moved:", n)

def wrap(batch, names, sections=(), settle=()):
    """The named pieces (names without number) get closed ends whenever they are built; those in sections (rock and slope modules) a full cross-section as well.
    settle: pieces of older batches whose overlapping faces in one plane are taken apart (orra_settle.py)."""
    known = {it["desc"] for it in batch.items}; assert set(names) | set(sections) | set(settle) <= known, (set(names) | set(sections) | set(settle)) - known; old = core.to_mesh
    def to_mesh(name, buf, texdir, clips=(), *a, **k):
        if name.partition("_")[2] in settle: import orra_settle; buf = orra_settle.settle(buf, log=name)
        me = old(name, buf, texdir, clips, *a, **k)
        if name.partition("_")[2] in names:
            planes = []
            for co, no, _ in clips:
                n = np.array(no, float); n /= np.linalg.norm(n); ax = int(np.abs(n).argmax())
                if ax < 2 and abs(n[ax]) > .9999: planes.append((ax, 1 if n[ax] > 0 else -1, float(co[ax])))
            print("closed ends:", name, [close_ends(me, sorted(set(planes))) for _ in range(3)], "cut planes", len(set(planes)))          # a cut plate can need a second look once its neighbours are closed
        if name.partition("_")[2] in sections and not late: print("closed sections:", name, close_sections(me))
        return me
    late = 'd.get("post"' in open(core.__file__).read()          # newer cores fit the ends to the neighbours first; the section follows that outline
    def after(fn, desc):
        def run(*a, **k):
            d = fn(*a, **k); post = d.get("post", lambda me: 0)
            def both(me): post(me); print("closed sections:", desc, close_sections(me))
            d["post"] = both; return d
        return run
    if late:
        for it in batch.items:
            if it["desc"] in sections: it["fn"] = after(it["fn"], it["desc"])
    core.to_mesh = to_mesh
