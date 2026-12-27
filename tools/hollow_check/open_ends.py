"""open_ends.py: finds cut ends that were left open - flat outlines at the edge of a piece where a solid body has no closing face.

python tools/hollow_check/open_ends.py Batch_0NN [name part ...] [--area 30]
python tools/hollow_check/open_ends.py path/to/piece.fbx [...]

Corner points that lie on each other are treated as one, so that a box with sharp edges counts as one body. Edges that belong to one face only
are followed; if they form a closed flat outline in a vertical plane at the outer edge of the piece, its area is reported in cm2.
hollow_check.py sees such holes only when they are large compared with the piece; this check finds small ones too. Between two joined pieces
they are hidden, at the free end of a row they are not. Read only. Exit code 1 if something was found. Needs bpy and numpy."""
import argparse, collections, glob, os, sys
import bpy, numpy as np

SHEETS = ("Foliage", "GardenLeaf", "ReedBlade", "HarborWeed", "Glass", "WaterFilm", "WaterSurface", "WaterfallSheet", "FallingWater", "Pane")          # single sheets by design


def load(path):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=path)
    ob = next(o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("UCX")); me = ob.data; n = len(me.vertices)
    v = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", v); M = np.array(ob.matrix_world); V = v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]
    me.calc_loop_triangles(); t = len(me.loop_triangles); T = np.empty(t * 3, np.int32); me.loop_triangles.foreach_get("vertices", T); m = np.empty(t, np.int32); me.loop_triangles.foreach_get("material_index", m)
    return V, T.reshape(-1, 3), m, [q.name for q in me.materials]


def inside(p, poly):
    """Which of the points p lie inside the outline."""
    a, b = poly, np.roll(poly, -1, 0); r = np.zeros(len(p), bool)
    for (x0, y0), (x1, y1) in zip(a, b):
        if y0 != y1: r ^= ((y0 > p[:, 1]) != (y1 > p[:, 1])) & (p[:, 0] < (x1 - x0) * (p[:, 1] - y0) / (y1 - y0) + x0)
    return r


def covered(loop, tri, n=40):
    """True if faces in the same plane fill the outline: a closing sheet that is not joined to the body."""
    if not len(tri): return False
    lo, hi = loop.min(0), loop.max(0); g = np.stack(np.meshgrid(*[np.linspace(a, b, n + 2)[1:-1] + 1.3e-4 for a, b in zip(lo, hi)]), -1).reshape(-1, 2); g = g[inside(g, loop)]
    if not len(g): return True
    hit = np.zeros(len(g), bool)
    for t in tri[(tri.max(1) > lo).all(1) & (tri.min(1) < hi).all(1)]: hit |= inside(g, t)
    y, z = loop.T; A = abs(np.dot(y, np.roll(z, -1)) - np.dot(z, np.roll(y, -1))) / 2 * 1e4
    return (1 - hit.mean()) * A < 5.0          # cm2 that stay open


RECESS = 9e-3        # a closing face up to 9 mm behind the end counts: cut_caps.py sets beds and overlapping bodies 2.5 to 7.5 mm back so that no two faces share a plane
GROUND = ("Silt", "Grass", "Meadow", "Turf", "Earth", "Gravel", "Pebble", "Sand", "Mud", "Soil", "Grit", "Moss", "ShoreRock", "Forest", "Path")          # ground sheets end in an open line by design

def open_ends(V, T, mat, names, min_cm2=30., edge=.05, tol=4e-5):
    """[(area in cm2, middle, axis, material)] of the flat closed outlines at the outer edge of the piece."""
    keep = np.array([not any(k in n for k in SHEETS) for n in names])[mat]; T, mat = T[keep], mat[keep]
    if not len(T): return []
    key = np.round(V / tol).astype(np.int64); _, idx = np.unique(key, axis=0, return_inverse=True); idx = idx.reshape(-1); W = idx[T]; good = (W[:, 0] != W[:, 1]) & (W[:, 1] != W[:, 2]) & (W[:, 0] != W[:, 2]); W, mat = W[good], mat[good]
    P = np.zeros((idx.max() + 1, 3)); P[idx] = V; lo, hi = V.min(0), V.max(0); out = []
    E = np.sort(np.concatenate([W[:, [0, 1]], W[:, [1, 2]], W[:, [2, 0]]]), 1); m = np.tile(mat, 3); third = np.concatenate([W[:, 2], W[:, 0], W[:, 1]]); u, first, count = np.unique(E, axis=0, return_index=True, return_counts=True); one = count % 2 == 1; E, m, third = u[one], m[first[one]], third[first[one]]
    for ax in (0, 1):
        o = 1 - ax
        for face in (lo[ax], hi[ax]):
            near = (np.abs(P[E][:, :, ax] - face) < edge).all(1); q = collections.defaultdict(list)
            flat, into = {}, {}; inward = 1 if face == lo[ax] else -1
            for (a, b), k, c in zip(E[near], m[near], third[near]):
                into[a, b] = into[b, a] = (P[c, ax] - P[a, ax]) * inward > -1e-4          # the body runs inwards from here; otherwise it is the covered back of a plate or washer
                flat[a, b] = flat[b, a] = abs(P[c, ax] - P[a, ax]) < 2e-3          # the neighbouring face lies in the plane: border of a sheet, not the end of a body
                if abs(P[a, ax] - P[b, ax]) < 1e-3: q[a].append((b, k)); q[b].append((a, k))
            seen = set()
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
                if not ok or len(loop) < 3 or np.ptp(P[loop][:, ax]) > 2e-3 or np.mean([flat[e] or not into[e] for e in zip(loop, loop[1:] + loop[:1])]) > .5: continue
                y, z = P[loop][:, o], P[loop][:, 2]; A = abs(np.dot(y, np.roll(z, -1)) - np.dot(z, np.roll(y, -1))) / 2 * 1e4
                if A >= min_cm2 and not covered(P[loop][:, [o, 2]], P[W][:, :, [o, 2]][(np.abs(P[W][:, :, ax] - P[loop][:, ax].mean()) < RECESS).all(1)]): out.append((round(A), [round(float(c), 2) for c in P[loop].mean(0)], "XY"[ax], names[q[s][0][1]]))
            for s in q:          # bodies without a back face (facing stones, setts): the cut edge is an open line; the straight way between its two ends closes it
                if s in seen or len(q[s]) != 1 or any(g in names[q[s][0][1]] for g in GROUND): continue
                line, prev, cur = [s], None, s
                while len(line) < 5000:
                    nx = [b for b, _ in q[cur] if b != prev]
                    if not nx or len(q[cur]) > 2: break
                    prev, cur = cur, nx[0]
                    if cur in line: break
                    line.append(cur)
                seen.update(line); chord = np.linalg.norm(P[line[0]] - P[line[-1]])
                if len(line) < 3 or np.ptp(P[line][:, ax]) > 2e-3 or np.mean([flat[e] or not into[e] for e in zip(line, line[1:])]) > .5: continue
                y, z = P[line][:, o], P[line][:, 2]; A = abs(np.dot(y, np.roll(z, -1)) - np.dot(z, np.roll(y, -1))) / 2 * 1e4
                if A >= min_cm2 and chord < 1. and A / 1e4 > .012 * np.hypot(np.ptp(y), np.ptp(z)) and not covered(P[line][:, [o, 2]], P[W][:, :, [o, 2]][(np.abs(P[W][:, :, ax] - P[line][:, ax].mean()) < RECESS).all(1)]): out.append((round(A), [round(float(c), 2) for c in P[line].mean(0)], "XY"[ax], names[q[s][0][1]] + " (no back face)"))
    return sorted(out, key=lambda e: -e[0])


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("what", nargs="+"); ap.add_argument("--area", type=float, default=30.); a = ap.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else None)
    if a.what[0].endswith(".fbx"): files = a.what
    else: files = [f for f in sorted(glob.glob(os.path.join(a.what[0], "meshes", "*.fbx"))) if "ORRA_REF" not in f and (len(a.what) == 1 or any(w in f for w in a.what[1:]))]
    bad = 0
    for f in files:
        r = open_ends(*load(f), min_cm2=a.area)
        if r: bad += 1; print(f"OPEN {os.path.basename(f)[:-4]}: {len(r)} ends, {sum(x[0] for x in r)} cm2 | " + " | ".join(f"{x[0]} cm2 at {x[1]} {x[2]} {x[3]}" for x in r[:3]))
    print(f"{len(files)} files, {bad} with open ends"); return 1 if bad else 0


if __name__ == "__main__": sys.exit(main())
