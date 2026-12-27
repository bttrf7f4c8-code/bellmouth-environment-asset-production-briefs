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
    for ax in (0, 1):
        o = 1 - ax
        cuts = [(d, f) for a, d, f in planes if a == ax]          # the planes at which this piece was cut; where there is none, the outermost edge of the piece
        for side, face in cuts + [(d, f) for d, f in ((-1, lo[ax]), (1, hi[ax])) if d not in [c[0] for c in cuts]]:
            exact = (side, face) in cuts
            near = (np.abs(P[E][:, :, ax] - face) < edge).all(1); q = collections.defaultdict(list); flat, into = {}, {}
            for (a, b), k, c in zip(E[near], m[near], third[near]):
                into[a, b] = into[b, a] = (P[a, ax] - P[c, ax]) * side > -1e-4; flat[a, b] = flat[b, a] = abs(P[c, ax] - P[a, ax]) < 2e-3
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
                if A >= min_cm2 and not _covered(P[loop][:, [o, 2]], P[W][:, :, [o, 2]][(np.abs(P[W][:, :, ax] - P[loop][:, ax].mean()) < 6e-3).all(1)]): out.append((P[loop], ax, side, int(q[s][0][1])))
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
                    if not _covered(P[line][:, [o, 2]], P[W][:, :, [o, 2]][(np.abs(P[W][:, :, ax] - P[line][:, ax].mean()) < reach).all(1)]): out.append((P[line], ax, side, int(net[s][0][1])))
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
        P, ax, side, k = R[i]; q = [1 - ax, 2]; pl = P[:, ax].mean(); t = V[T]; on = (np.abs(t[:, :, ax] - pl) < 1.2e-3).all(1); t = t[:, :, q]; me_ = P[:, q]
        used = {lev[j] for j in lev if R[j][1] == ax and abs(R[j][0][:, ax].mean() - pl) < .002 and max(_share(me_, R[j][0][:, q]), _share(R[j][0][:, q], me_)) > .0008}
        hard, soft = on & ~isfill, on & isfill
        if hard.any() and _share(me_, t[hard]) > .0008: used.add(0)
        if soft.any() and _share(me_, t[soft]) > .0008:
            if _fill(mats[k]): used |= {0, 2}
            else: back.update({int(f): (ax, side) for f in np.flatnonzero(soft)})
        lev[i] = next(n for n in range(99) if n not in used)
    return [lev[i] * step for i in range(len(R))], back

def close_ends(me, planes=(), min_cm2=3.):
    """Adds the closing faces to a finished mesh; returns their number."""
    n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", v); V = v.reshape(-1, 3).astype(float); me.calc_loop_triangles(); t = len(me.loop_triangles); T = np.empty(t * 3, np.int32); me.loop_triangles.foreach_get("vertices", T); M = np.empty(t, np.int32); me.loop_triangles.foreach_get("material_index", M)
    mats = [m.name for m in me.materials]; R = outlines(V, np.c_[T.reshape(-1, 3), np.full(t, -1)], M, mats, min_cm2, planes)
    if not R: return 0
    T = T.reshape(-1, 3); deeps, back = depths(R, V, T, M, mats); poly = np.empty(t, np.int32); me.loop_triangles.foreach_get("polygon_index", poly)
    bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); uvl, cl = bm.loops.layers.uv["UVMap"], bm.loops.layers.float_color.get("Col"); old = list(bm.verts); bm.faces.ensure_lookup_table(); new = {}
    for f, (ax, side) in {bm.faces[int(poly[i])]: w for i, w in back.items()}.items():                # closed beds in front of stones: the same face again, 5 mm further in
        for v in f.verts:
            if (v, ax, side) not in new: c = v.co.copy(); c[ax] -= side * .005; new[v, ax, side] = bm.verts.new(c)
        g = bm.faces.new([new[v, ax, side] for v in f.verts], f); [l.copy_from(o) for l, o in zip(g.loops, f.loops)]
    bmesh.ops.delete(bm, geom=[bm_f for bm_f in {f for f in (list(bm.faces)[int(poly[i])] for i in back)}], context="FACES_ONLY")
    placed = set()
    for (P, ax, side, k), deep in zip(R, deeps):
        q = P[:, [1 - ax, 2]]; keep = [0]          # corner points closer than half a millimetre (seen from the end) would make hair-thin triangles that turn over
        for i in range(1, len(P)):
            if np.linalg.norm(q[i] - q[keep[-1]]) > 5e-4: keep.append(i)
        if len(keep) > 3 and np.linalg.norm(q[keep[-1]] - q[0]) < 5e-4: keep.pop()
        if len(keep) < 3: continue
        P = P[keep]
        tri = np.array(tessellate_polygon([[Vector(p) for p in P]]), int)
        if not len(tri): continue
        a = np.cross(P[tri[:, 1]] - P[tri[:, 0]], P[tri[:, 2]] - P[tri[:, 0]])[:, ax]; tri, a = tri[np.abs(a) > 1e-7], a[np.abs(a) > 1e-7]; tri = np.where((a * side > 0)[:, None], tri, tri[:, ::-1]); tile = core.TILE_M.get(mats[k], 1.); col = [next((tuple(l[cl]) for l in old[int(np.abs(V - p).sum(1).argmin())].link_loops), None) if cl else None for p in P]; P = P.copy(); P[:, ax] -= side * deep; vs = [bm.verts.new(p) for p in P]
        for f_ in tri:
            key = tuple(sorted(tuple(np.round(P[i], 4)) for i in f_))
            if key in placed or len(set(key)) < 3: continue          # never the same face twice
            placed.add(key)
            f = bm.faces.new([vs[i] for i in f_]); f.material_index = k; f.smooth = True
            for l, i in zip(f.loops, f_):
                l[uvl].uv = (P[i, 1 - ax] / tile, P[i, 2] / tile)
                if col[i]: l[cl] = col[i]
    bm.normal_update(); bm.to_mesh(me); bm.free(); me.update(); return len(R)

def wrap(batch, names):
    """The named pieces (names without number) get closed ends whenever they are built."""
    known = {it["desc"] for it in batch.items}; assert set(names) <= known, set(names) - known; old = core.to_mesh
    def to_mesh(name, buf, texdir, clips=(), *a, **k):
        me = old(name, buf, texdir, clips, *a, **k)
        if name.partition("_")[2] in names:
            planes = []
            for co, no, _ in clips:
                n = np.array(no, float); n /= np.linalg.norm(n); ax = int(np.abs(n).argmax())
                if ax < 2 and abs(n[ax]) > .9999: planes.append((ax, 1 if n[ax] > 0 else -1, float(co[ax])))
            print("closed ends:", name, close_ends(me, sorted(set(planes))), "cut planes", len(set(planes)))
        return me
    core.to_mesh = to_mesh
