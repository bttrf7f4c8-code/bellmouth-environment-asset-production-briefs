#!/usr/bin/env python3
"""Measures every piece of the construction kit on its FBX file and writes the kit list.      python tools/J_construction_kit/kit_measure.py 

kit_pieces.json   one entry per mesh: footprint, joints with direction and kind, material at every joint, hulls, clear openings, walking surfaces, heights
kit_pieces.csv    the same in short, one line per joint
kit_joins.csv     every pair of joints that may meet: widest slit, how much of the joint is open, faces in one plane, what covers it
Needs numpy and Blender's Python module (bpy). Reads the batches, changes nothing in them."""
import argparse, csv, json, math, os, sys
sys.dont_write_bytecode = True
import numpy as np
try: import bpy                                    # brings mathutils
except ImportError: bpy = None
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, "tools", "placement")]
import kit_rules as K, kit_mesh as M, orra_place as O
BATCHES = ["Batch_018", "Batch_034", "Batch_055"]; NEW = os.path.join(HERE, "new_pieces")
r3 = lambda v: [round(float(q), 3) + 0. for q in v]


# ---------------------------------------------------------------- how far a body reaches to the plane of a joint
def cut(P, u, at):
    """Lines where the triangles P (n, 3, 3) cross the planes coordinate u = at[k]: number of the plane, first and second end."""
    at = np.asarray(at); a = np.searchsorted(at, P[:, :, u].min(1), "right"); b = np.searchsorted(at, P[:, :, u].max(1), "left"); n = np.maximum(b - a, 0); i = np.repeat(np.arange(len(P)), n)
    if not len(i): return np.zeros(0, int), np.zeros((0, 3)), np.zeros((0, 3))
    k = np.concatenate([np.arange(x, y) for x, y in zip(a[n > 0], b[n > 0])]); Q = P[i]; s = Q[:, :, u] - at[k][:, None]; pts = np.full((len(i), 3, 3), np.nan)
    for e in range(3): p, q = s[:, e], s[:, (e + 1) % 3]; c = p * q < 0; t = p[c] / (p[c] - q[c]); pts[c, e] = Q[c, e] + (Q[c, (e + 1) % 3] - Q[c, e]) * t[:, None]
    ok = (~np.isnan(pts[:, :, 0])).sum(1) == 2; pts, k = pts[ok], k[ok]; two = pts[~np.isnan(pts[:, :, 0])].reshape(-1, 2, 3); return k, two[:, 0], two[:, 1]


def reach(P, at, w0, w1):
    """P in the axes of a joint (outward, along, across). Largest outward value of the body in every slice, only where it lies between w0 and w1 across. -inf = nothing there."""
    k, A, B = cut(P, 1, at); a, b = A[:, 2], B[:, 2]; d = np.where(abs(b - a) < 1e-12, 1e-12, b - a); t0 = np.clip((np.where(d > 0, w0, w1) - a) / d, 0, 1); t1 = np.clip((np.where(d > 0, w1, w0) - a) / d, 0, 1); on = (np.maximum(a, b) >= w0) & (np.minimum(a, b) <= w1); r = np.full(len(at), -np.inf)
    np.maximum.at(r, k[on], np.maximum(A[:, 0] + (B[:, 0] - A[:, 0]) * t0, A[:, 0] + (B[:, 0] - A[:, 0]) * t1)[on]); return r


ACROSS = {"wall_side": (-.40, .50), "post_side": (-.4, .55), "gable_ridge": (-.06, .30), "gable_mid": (-.06, .30), "wall_foot": (.0, .16), "wall_head": (.0, .16), "floor_seat": (.0, .16), "floor_bear": (.0, .16), "floor_edge": (-.30, .03), "roof_side": (-.25, .30), "verge_side": (-.25, .30), "eave_side": (-.30, .30), "verge_eave_side": (-.30, .30), "roof_low": (-.25, .30), "roof_high": (-.25, .30), "eave_top": (-.25, .30), "ridge_end": (-.30, .40), "yard_end": (-.20, .20), "gate_side": (-.20, .20), **{k: (-.30, .15 if k == "stair_foot" else .03) for k in K.WALKED}}
POINTS = ("yard_end", "gate_side", "fence_end", "rail_end")          # joints in one point: measured up the end of the wall
def frame(kind, a, b, d, facts):
    """Axes of a joint: outward, along, across (towards the body of the wall, up for floors, off the roof)."""
    n = np.array(d); n /= np.linalg.norm(n); e = np.subtract(b, a); L = np.linalg.norm(e)
    if kind == "ridge_end": e, L = np.array(K.Y), .3
    if kind in POINTS: e, L = np.array(K.Z), 1.1
    if L < 1e-9: return None
    e = e / np.linalg.norm(e)
    if kind in ("wall_side", "gable_ridge", "gable_mid"): w = np.array(facts.get("body", K.Y), float)
    elif kind == "post_side": q = np.array(facts["body"]); w = q - n * (q @ n); w /= np.linalg.norm(w)
    elif kind == "floor_edge" or kind == "ridge_end": w = np.array(K.Z)
    elif kind in POINTS: w = np.cross(K.Z, n)
    elif kind in K.WALKED or kind in ("hang", "wall_face", "bay_side", "store_side", "store_end", "balcony_end", "stair_base"): w = np.array(K.Z)
    elif kind in ("stair_side", "rail_side"): w = np.cross(e, n); w = w if w[2] > 0 else -w
    elif kind == "roof_bear": w = np.array([-e[1], e[0], 0.])
    elif kind in ("wall_foot", "wall_head", "floor_seat", "floor_bear"): w = np.array([-e[1], e[0], 0.]); w = w if kind in ("wall_foot", "wall_head") else facts["inward"]
    else: w = np.array([0, -.6, .8])
    return np.stack([n, e, w]), L
def slices(kind, L):
    if kind in ("eave_side", "verge_eave_side"): return np.arange(-.5, .62, .02) + .0103
    if kind == "ridge_end": return np.arange(-.28, .281, .02) + .0013
    n = int((L - .03) / .02) + 1; return L / 2 + (np.arange(n) - (n - 1) / 2) * .02 + .0003          # the same from both ends


def inward(j, w):
    """For the edge of a floor: horizontal direction from the edge into the floor."""
    a, b = np.array(j[2]), np.array(j[3]); c = (a + b) / 2; e = (b - a) / np.linalg.norm(b - a); q = np.array([-e[1], e[0], 0.]); m = np.array(w) / 2; s = q @ (np.array([m[0], m[1], 0]) - c); s = q[0] + q[1] if abs(s) < 1e-6 else s; return q if s > 0 else -q          # a cut corner runs through the middle of the cell: every one of them cuts off the corner at the pivot


# ---------------------------------------------------------------- one piece
def look(P, V, T, M_, at, L, near=.10):
    """Material that is seen next to a joint: share of the area of the faces within `near` metres of the joint plane."""
    c = P.mean(1); on = (c[:, 0] > -near) & (c[:, 0] < .02) & (c[:, 1] > -.05) & (c[:, 1] < L + .05); A = np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) / 2; s = np.bincount(M_[on], A[on], minlength=M_.max() + 1); return s / s.sum() if s.sum() > 0 else s


def group(mat):
    """Rough family of a material, for the question whether two pieces look alike at a joint."""
    m = mat.replace("M_BM_", "")
    for k, words in (("timber", ("Timber", "Shingle", "Bark", "Driftwood", "PaintedWood", "Wood")), ("stone", ("Limestone", "Grit", "Stone", "Basalt", "Brick", "Cobble", "Slate", "Mortar", "Cobbles")), ("iron", ("Iron", "Copper", "Steel", "Metal", "Zinc", "Lead")), ("glass", ("Glass",)), ("plaster", ("Plaster", "Lime")), ("cloth", ("Sail", "Canvas", "Cloth", "Rope", "Net"))):
        if any(w in m for w in words): return k
    return "other"


def tree(V, F):
    from mathutils.bvhtree import BVHTree
    return BVHTree.FromPolygons([tuple(v) for v in V], [tuple(int(i) for i in f) for f in F])
def all_hulls(H):
    V, F, n = [], [], 0
    for P, f in H: V.append(P); F += [tuple(i + n for i in t) for t in f]; n += len(P)
    return np.vstack(V), F


def walk(m, rect, z0, z1, step=.05):
    """Visible walking surface against the hulls, looking down from z1 to z0 on a grid: share that is covered, largest and typical difference in height."""
    from mathutils import Vector as Q
    a, b = tree(m.V, m.T), tree(*all_hulls(m.hulls)); x0, y0, x1, y1 = rect; n = miss = over = 0; d = []; low = []
    for x in np.arange(x0 + step, x1 - step / 2, step):
        for y in np.arange(y0 + step, y1 - step / 2, step):
            h = a.ray_cast(Q((x, y, z1)), Q((0, 0, -1.)), z1 - z0); g = b.ray_cast(Q((x, y, z1)), Q((0, 0, -1.)), z1 - z0)
            if h[0] is None: over += g[0] is not None; low.append((x, y)); continue
            if h[1][2] < .6: continue                      # sides, edges, chamfers
            n += 1
            if g[0] is None: miss += 1
            else: d.append(g[0][2] - h[0][2])
    d = np.array(d) if d else np.zeros(1); return dict(points=n, covered=round(1 - miss / max(n, 1), 4), hull_above_mm=round(float(np.percentile(d, 90)) * 1000, 1) + 0., hull_below_mm=round(float(-np.percentile(d, 10)) * 1000, 1) + 0., median_mm=round(float(np.median(d)) * 1000, 1) + 0., open_in_mesh=len(low), hull_over_open=over)


def clear(V, F, x0, x1, h, deep=.75):
    """Clear way through a wall in a straight line, measured with rays along Y on a 2 cm grid: width at chest height, height at the middle, and the share of the nominal opening that is free."""
    from mathutils import Vector as Q
    t = tree(V, F); hit = lambda x, z: t.ray_cast(Q((x, -deep, z)), Q((0, 1., 0)), 2 * deep)[0] is not None; m = (x0 + x1) / 2
    def run(f, a, s, lim):
        v = a
        while abs(v - a) < lim and not f(v): v += s
        return v
    l, r = run(lambda x: hit(x, 1.), m, -.005, 6), run(lambda x: hit(x, 1.), m, .005, 6); top = run(lambda z: hit(m, z), .5, .005, 6); G = [hit(x, z) for x in np.arange(x0 + .03, x1 - .029, .02) for z in np.arange(.20, h - .05, .02)]; return dict(width_m=round(float(r - l), 3), height_m=round(float(top), 3), blocked=round(float(np.mean(G)), 4))


def measure(name, p, m):
    f = K.family(p.number); w = K.width(p.short, p.links, p.module); J = K.rows(p.short, p.number, w, p.links); kind, rect = K.footprint(p.short, p.number, w); T = m.tris; prof = {}; out = []
    for n, k, a, b, d, src, facts in J:
        facts = dict(facts); size = (rect[0] + rect[2], rect[1] + rect[3]) if rect else (0, 0)
        if k in ("floor_seat", "floor_bear"): facts["inward"] = inward((n, k, a, b), size)
        fr = frame(k, a, b, d, facts); L = 0.; q = dict(name=n, kind=k, at=r3(a), to=r3(b), dir=r3(d))
        if src:
            c, e = p.links[src]; q["manifest"] = src; mid = [(x + y) / 2 for x, y in zip(a, b)]; o = np.array(d) / np.linalg.norm(d); off = abs((np.subtract(c, a) @ o)) * 1000
            if off > .5: q["manifest_off_mm"] = round(float(off), 1)
            if abs(np.dot(e, o) / (np.linalg.norm(e) or 1)) < .98 and "verge" not in k: q["manifest_dir"] = r3(e)
        if "body" in facts: q["body"] = r3(facts["body"])
        for k_ in ("free_end", "inner", "one_of_four"):
            if facts.get(k_): q[k_] = True
        if fr is not None:
            R, L = fr; P = (T - np.array(a)) @ R.T; s = look(P, m.V, m.T, m.M, a, L)
            q["length_m"] = round(float(L), 3) if k not in ("ridge_end", *POINTS) else 0.
            if k in ACROSS:
                at = slices(k, L); near = (P[:, :, 0].max(1) > -.35) if k not in ("wall_foot", "wall_head", "floor_seat", "floor_bear") else P[:, :, 0].max(1) > -.25; r = reach(P[near], at, *ACROSS[k]); prof[n] = r; g = r[np.isfinite(r) & (r > -.06)]
                z = cut(P, 0, [-.03])[1:]; z = np.concatenate(z)[:, 2] if len(z[0]) else np.zeros(1); q["depth_mm"] = [round(float(np.percentile(z, p)) * 1000, 1) for p in (3, 97)]
                if k == "post_side": h = P[:, :, 2]; q["depth_mm"] = [round(float(h.min()) * 1000, 1), round(float(h.max()) * 1000, 1)]          # the wall runs into the post: the whole post counts
                q["reach_mm"] = [round(float(g.min()) * 1000, 1), round(float(np.median(g)) * 1000, 1), round(float(g.max()) * 1000, 1)] if len(g) else None
        else: c = np.array(a); near = np.linalg.norm(T.mean(1) - c, axis=1) < .45; A = np.linalg.norm(np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]), axis=1) / 2; s = np.bincount(m.M[near], A[near], minlength=len(m.names)); s = s / max(s.sum(), 1e-9)
        q["materials"] = {m.names[i]: round(float(s[i]), 2) for i in np.argsort(-s) if s[i] >= .05}; out.append(q)
        q["look"] = group(next(iter(q["materials"]), "none"))
    box = sum(len(P) == 8 and all((abs(np.sort(np.unique(np.round(P[:, i], 4)))[[0, -1]][:, None] - P[:, i]).min(0) < 2e-4).all() for i in range(3)) for P, _ in m.hulls)
    e = dict(asset=name, piece=name[5:], batch=p.batch, family=K.FAMILY[f], role="loose part" if kind == "loose" else "piece", footprint=dict(kind=kind, metres=list(rect) if rect else None, cells=[v / K.CELL for v in rect] if rect else None), length_m=w, joints=out,
             hulls=dict(count=len(m.hulls), box=int(box), convex=len(m.hulls) - int(box), in_manifest=p.hulls, boxes=[r3(np.r_[P.min(0), P.max(0)]) for P, _ in m.hulls]), bounds=[r3(m.V.min(0)), r3(m.V.max(0))], materials=m.names, triangles=int(len(m.T)))
    fixed = {l: dict(at=r3(c), dir=r3(d)) for l, (c, d) in p.links.items() if l not in {j[5] for j in J}}
    if fixed: e["fittings"] = fixed
    if p.short in K.SEATS: e["parts"] = [dict(part=a, at=r3(b), open=c) for a, b, c in K.SEATS[p.short]]
    if p.short in K.OPENINGS:
        x0, x1, h = K.OPENINGS[p.short]; up = np.array([0, 0, K.OPENING_FLOOR.get(p.short, 0.)]); HV, HF = all_hulls(m.hulls); e["opening"] = dict(nominal=[x0, x1, h], floor_m=float(up[2]), mesh=clear(m.V - up, m.T, x0, x1, h), hulls=clear(HV - up, HF, x0, x1, h))
    W = walking(p.short, f, w, rect)
    if W and m.hulls: e["walk"] = dict(area=list(W[0]), **walk(m, *W))
    top = [j for j in J if j[1] in ("stair_top", "ramp_top")]
    if top: e["climb"] = climb(m, J, top[0])
    return e, prof


def walking(short, f, w, rect):
    """Area to walk on and the heights between which it lies."""
    if rect is None: return None
    if f in (221, 222) and rect[2]: return (rect[0] + .02, rect[1] + .02, rect[2] - .02, rect[3] - .02), -.6, .4
    if f == 223: return (rect[0] + .06, rect[1] + .02, rect[2] - .06, rect[3] - .02), -1.4, .3
    if f == 230 and short.endswith("Floor"): return (rect[0] + .02, rect[1] + .02, rect[2] - .02, rect[3] - .02), -.5, .4
    if f == 233 and "Rail" not in short and "Base" not in short: return (rect[0] + .08, rect[1] + .02, rect[2] - .08, rect[3] - .02), -.3, 3.6
    if f == 234 and rect[2] and short not in ("BalconyModule_HillAbutment",): return (rect[0] + .12, rect[1] + .14, rect[2] - .12, -.16), -.4, .5
    if f == 240: z = 0. if "Cantilever" in short else 3.; return (rect[0] + .2, rect[1] + .2, rect[2] - .2, rect[3] - .3), z - .3, z + .5


def climb(m, J, top):
    """Height of the last step or the ramp end against the connection point, and of the first step above the foot. Measured 6 cm inside the joint, on a ramp carried on to the joint with its slope."""
    from mathutils import Vector as Q
    t = tree(m.V, m.T); n = np.array(top[4]); n /= np.linalg.norm(n); A, B = np.array(top[2]), np.array(top[3]); z = []; h = []
    H = tree(*all_hulls(m.hulls)) if m.hulls else None; foot = [j for j in J if j[1] in ("stair_foot", "ramp_foot")][0]; rise = A[2] - foot[2][2]; run = float(np.linalg.norm((np.array(foot[2]) - A)[:2])); slope = rise / run if top[1] == "ramp_top" else 0.
    for s in np.linspace(.15, .85, 15):
        c = A + (B - A) * s - n * .06; q = t.ray_cast(Q((c[0], c[1], A[2] + .30)), Q((0, 0, -1.)), .8)
        if q[0] is not None: z.append(q[0][2] + slope * .06)
        c = A + (B - A) * s - n * .004; q = H.ray_cast(Q((c[0], c[1], A[2] + .30)), Q((0, 0, -1.)), .8) if H else (None,)
        if q[0] is not None: h.append(q[0][2])
    e = dict(rise_m=round(float(rise), 3), run_m=round(run, 3), top_off_mm=round(float((np.median(z) - A[2]) * 1000), 1) if z else None, hull_top_off_mm=round(float((np.median(h) - A[2]) * 1000), 1) if h else None); c = (np.array(foot[2]) + np.array(foot[3])) / 2; n2 = np.array(foot[4]); S = []
    for y in np.arange(.0, np.linalg.norm((A - c) * (0, 1, 0)), .01):
        q = t.ray_cast(Q((c[0], c[1] - n2[1] * y - n2[1] * .003, A[2] + .4)), Q((0, 0, -1.)), rise + 1.)
        if q[0] is not None: S.append(q[0][2])
    S = np.array(S); g = np.diff(S); e["first_step_m"] = round(float(S[3:12].max() - foot[2][2]), 3); e["highest_step_m"] = round(float(g.max()), 3); return e


# ---------------------------------------------------------------- pairs
def shared(A, B, tol=4e-4, small=5e-5):
    """Points on the places where a face of A and a face of B lie in one plane, look the same way and cover each other: points, normals, area that each point stands for (m2).
    The distance is taken at the point itself, so long boards that are a little out of true are judged correctly."""
    def flat(T): N = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); S = np.linalg.norm(N, axis=1) / 2; ok = S > small; return T[ok], N[ok] / (2 * S[ok])[:, None], S[ok]
    (A, NA, SA), (B, NB, SB) = flat(A), flat(B); out = [[], [], []]; al, ah, lo, hi = A.min(1), A.max(1), B.min(1) - tol, B.max(1) + tol
    for c in range(0, len(A) if len(B) else 0, 256):
        I, J = np.nonzero(NA[c:c + 256] @ NB.T > .99995); I = I + c; ok = ((ah[I] > lo[J]) & (al[I] < hi[J])).all(1); I, J = I[ok], J[ok]
        d = np.einsum("pkx,px->pk", B[J] - A[I].mean(1)[:, None], NA[I]); ok = (d.min(1) < tol) & (d.max(1) > -tol); I, J = I[ok], J[ok]
        for i, j in zip(I, J):
            (t, n, area), (w, nw) = ((A[i], NA[i], SA[i]), (B[j], NB[j])) if SA[i] <= SB[j] else ((B[j], NB[j], SB[j]), (A[i], NA[i]))          # points on the smaller of the two, evenly spread, the same every time
            m = int(np.clip(area / 4e-5, 6, 1500)); u, v = (np.arange(m) + .5) / m, (np.arange(m) * .6180339887) % 1.; r = np.sqrt(u)[:, None]; v = v[:, None]; P = t[0] * (1 - r) + t[1] * (r * (1 - v)) + t[2] * (r * v)
            on = np.abs((P - w[0]) @ nw) < tol
            for k in range(3): on &= (P - w[k]) @ np.cross(nw, w[(k + 1) % 3] - w[k]) > 0
            if on.any(): q = int(on.sum()); out[0].append(P[on]); out[1].append(np.repeat(n[None], q, 0)); out[2].append(np.full(q, area / m))
    return [np.concatenate(o) if o else np.zeros((0, 3) if k < 2 else 0) for k, o in enumerate(out)]


RAYS = np.random.default_rng(0).normal(size=(40, 3)); RAYS /= np.linalg.norm(RAYS, axis=1)[:, None]
def same_plane(A, B, extra=(), hide=None, most=300):
    """Area in cm2 where faces of the two pieces lie in one plane, look the same way, cover each other and can be seen from outside (they would flicker). hide(points, normals): the places that do not count, see never_seen. Below K.PLANE_CM2 / 7 it counts as nothing."""
    from mathutils import Vector as Q
    lo, hi = np.maximum(A.min((0, 1)), B.min((0, 1))) - .002, np.minimum(A.max((0, 1)), B.max((0, 1))) + .002; lim = K.PLANE_CM2 / 7e4
    if (hi <= lo).any(): return 0.
    a, b = (P[((P.max(1) > lo) & (P.min(1) < hi)).all(1)] for P in (A, B)); P, N, S = shared(a, b)
    if hide is not None and len(P): on = ~hide(P, N); P, N, S = P[on], N[on], S[on]
    if S.sum() < lim: return 0.
    k = np.unique(np.searchsorted(np.cumsum(S), (np.arange(most) + .5) / most * S.sum())) if len(P) > most else np.arange(len(P)); W = np.concatenate([A, B, *extra]); t = tree(W.reshape(-1, 3), np.arange(3 * len(W)).reshape(-1, 3)); seen = np.zeros(len(k), bool)
    for i, (p, n) in enumerate(zip(P[k], N[k])):
        o = Q(p + n * .0012); free = 2 * (t.ray_cast(o, Q(n), 20.)[0] is None)
        for d in RAYS:
            if free > 1: seen[i] = True; break
            free += t.ray_cast(o, Q(d if d @ n > 0 else -d), 20.)[0] is None
    seen = float(seen.mean() if len(P) > most else S[k][seen].sum() / S.sum()) * S.sum(); return round(seen * 1e4, 1) if seen >= lim else 0.


def never_seen(ka, kb, j):
    """What does not count at a joint, as a function for same_plane. Everywhere: a strip up to K.GAP_MM wide on the joint line itself, where two pieces reach into each other by a hair. In addition the places that something always covers in a building.
    At an upright joint: undersides on the floor or in the ground (yard walls, gates, fences and work bays too), and the heads of full walls (a floor, a roof or a wall lies on them). At the foot or head of a wall: the ends of the wall (a wall end must not stay open)."""
    o, d = np.array(j["at"]), np.array(j["dir"], float); d /= np.linalg.norm(d); e = np.subtract(j["to"], j["at"]); L = float(np.linalg.norm(e)); e = e / max(L, 1e-9); z = min(j["at"][2], j["to"][2]); both = {ka, kb}
    upright, wall = both <= {"wall_side", "post_side", "gable_ridge"}, both <= {"wall_foot", "wall_head", "floor_seat", "floor_bear"}; earth = both & {"yard_end", "gate_side", "fence_end", "bay_side"}
    def hide(P, N):
        on = (np.abs((P - o) @ d) < K.GAP_MM / 1000) & (np.abs(N @ d) < .5)
        if upright or earth: on |= (N[:, 2] < -.9) & (P[:, 2] < z + .05)
        if upright: on |= (N[:, 2] > .9) & (P[:, 2] > z + K.STOREY - .05)
        if wall: q, m = (P - o) @ e, N @ e; on |= (m < -.9) & (q < .05) | (m > .9) & (q > L - .05)
        return on
    return hide


def mover(j, to):
    """Rotation and shift that bring joint j against joint `to`: directions opposite, along and across the same."""
    R, _ = frame(j["kind"], j["at"], j["to"], j["dir"], j); S, _ = frame(to["kind"], to["at"], to["to"], to["dir"], to); S = S * np.array([-1., 1, 1])[:, None]
    if (j["kind"] == to["kind"] == "ridge_end" or j["kind"] in POINTS) and np.linalg.det(S.T @ R) < 0: R = R * np.array([1., -1, 1] if j["kind"] == "ridge_end" else [1., 1, -1])[:, None]          # a ridge or a yard wall may be turned round
    Q = S.T @ R; return Q, np.array(to["at"]) - Q @ np.array(j["at"])


def load_new():
    f = os.path.join(NEW, "manifest.json")
    if not os.path.exists(f): return {}
    with open(f, encoding="utf-8") as h: return {a["name"]: M.load(os.path.join(NEW, a["files"]["fbx"])).tris for a in json.load(h)["assets"]}


def kit(root=ROOT):
    """All pieces of the kit with their meshes: {name: (Piece, Mesh)}."""
    P = O.Pieces(root, BATCHES); return {n: (p, M.load(os.path.join(root, p.fbx))) for n, p in P.items() if K.in_kit(p.number)}


MIRROR = {("gable_ridge", "gable_ridge"), ("gable_ridge", "wall_side")}          # joints where one of the two pieces is mirrored (scale X = -1)
FLOOR = ("floor_edge", "floor_seat", "floor_bear")          # the edge of a floor has no beginning and no end: it may be read either way
def turned(j): R, _ = frame(j["kind"], j["at"], j["to"], j["dir"], j); return 1 if np.linalg.det(R) > 0 else -1


def pairs(E, X, T, planes=True, only=None):
    """Every pair of joints that has to be tight: [dict]. T = triangles by name (with the joint covers)."""
    out = []; look = lambda e, j: dict(j, inward=inward((0, 0, j["at"], j["to"]), (sum(e["footprint"]["metres"][0::2]), sum(e["footprint"]["metres"][1::2]))) if j["kind"] in ("floor_seat", "floor_bear") else None)
    for ka, kb in [(a, b) for a, b, tight, _ in K.JOINS if tight]:
        A, B = ([(e, look(e, j)) for e in E for j in e["joints"] if j["kind"] == k and j["name"] in X[e["asset"]] and not j.get("inner")] for k in (ka, kb))
        for i, (ea, ja) in enumerate(A):
            for eb, jb in B[i if ka == kb else 0:]:
                back = ""
                if ka not in ("ridge_end", *POINTS) and (turned(ja) == turned(jb)) != ((ka, kb) in MIRROR or (kb, ka) in MIRROR):
                    if kb in FLOOR: back = "b"
                    elif ka in FLOOR: back = "a"
                    else: continue
                if ja.get("one_of_four") and jb.get("one_of_four") or only and not only(ea, ja, eb, jb): continue
                q = pair(ea, ja if back != "a" else dict(ja, at=ja["to"], to=ja["at"]), eb, jb if back != "b" else dict(jb, at=jb["to"], to=jb["at"]), X, T, planes, back)
                if q: out.append(q)
    return out


COVERED = ("wall_side", "gable_ridge")
EITHER = {("stair_side", "rail_side"), ("balcony_side", "balcony_end"), ("store_side", "store_end")}          # one piece for both sides, mirrored on the other
SKIP = ("post_foot", "floor_foot", "verge_low", "roof_high")          # stands on something in one point, or is looked at in ridges()


def touching(E, X, T, only=None):
    """The joints that need not be tight. Where people walk over them the gap in the walking surface is measured; all of them are checked for faces in one plane."""
    out = []
    for ka, kb in [(a, b) for a, b, tight, _ in K.JOINS if not tight and a not in SKIP and b not in SKIP]:
        A, B = ([(e, j) for e in E for j in e["joints"] if j["kind"] == k and not j.get("inner")] for k in (ka, kb))
        for i, (ea, ja) in enumerate(A):
            for eb, jb in B[i if ka == kb else 0:]:
                if ja.get("one_of_four") and jb.get("one_of_four") or only and not only(ea, ja, eb, jb): continue
                j = jb
                if ka not in POINTS and (ka, kb) not in EITHER and turned(ja) == turned(jb):
                    if not {ka, kb} & {"floor_edge", "deck_access"} and {ka, kb} != {"stair_top", "balcony_side"}: continue
                    j = dict(jb, at=jb["to"], to=jb["at"])
                walk = ka in K.WALKED and kb in K.WALKED; look = sorted({ja["look"], jb["look"]}); q = dict(kinds=ka + " / " + kb, a=ea["piece"], a_joint=ja["name"], b=eb["piece"], b_joint=jb["name"], look=" / ".join(look))
                if walk:
                    a, b = X[ea["asset"]][ja["name"]], X[eb["asset"]][jb["name"]]; b = b if j is jb else b[::-1]; n = min(len(a), len(b)); a, b = (np.where(np.isfinite(v[:n]), np.maximum(v[:n], -.15), 0. if k == "stair_foot" else -.15)[5:n - 5] for v, k in ((a, ka), (b, kb)))          # without the outer 10 cm: strings and posts; an open stair has nothing at its foot
                    g = -(a + b) * 1000; q["slit_mm"], q["slit_over_60mm"], q["into_each_other_mm"] = round(max(float(g.max()), 0.), 1), round(lasting(g), 1), round(float(max(-g.min(), 0.)), 1)
                R, t = mover(j, ja); q["flicker_cm2"] = same_plane(T[ea["asset"]], T[eb["asset"]] @ R.T + t, (), never_seen(ka, kb, ja)); s = q.get("slit_over_60mm", 0.)
                q["result"] = "no: faces in one plane" if q["flicker_cm2"] >= K.PLANE_CM2 else "meets on the grid" if not walk else "fits" if q["slit_mm"] <= K.GAP_MM else "fits: single gap" if s <= K.GAP_MM else "fits: step joint" if s <= K.NAMED["step joint"][0] else "no: open joint"; out.append(q)
    return out


def lasting(g, n=4):
    """Widest slit that stays open over more than 60 mm: smallest value in every window of four slices (20 mm apart), then the largest of these."""
    return max(float(max(min(g[i:i + n]) for i in range(max(len(g) - n + 1, 1)))), 0.)


def pair(ea, ja, eb, jb, X, T, planes=True, back=""):
    ka, kb = ja["kind"], jb["kind"]; a, b = X[ea["asset"]][ja["name"]], X[eb["asset"]][jb["name"]]
    if ka == kb == "ridge_end" and turned(ja) == turned(jb): b = b[::-1]
    a, b = a[::-1] if back == "a" else a, b[::-1] if back == "b" else b; n = min(len(a), len(b)); a, b = a[:n], b[:n]; on = np.isfinite(a) & np.isfinite(b) & (a > -.10) & (b > -.10) if "side" in ka or "side" in kb else np.isfinite(a) & np.isfinite(b) & (a > -.048) & (b > -.048)
    gate = "gate_side" in (ka, kb)
    if gate: a, b = np.maximum(a, -.35), np.maximum(b, -.35); on = np.minimum(a, b) > -np.inf          # nothing there is an open joint too
    if not on.any(): return None
    g = np.where(on, -(a + b) * 1000, 0.); wide = g > K.GAP_MM; slit = round(max(float(g.max()), 0.), 1); share = round(float(wide.sum() / on.sum()), 3); look = sorted({ja["look"], jb["look"]}); extra, cover, left = [], "", None
    if ka in COVERED and kb in COVERED and slit > K.GAP_MM:
        cover = K.cover(ja["look"], jb["look"], min(ja["length_m"], jb["length_m"])); half = K.COVER_HALF * 1000; left = np.where(on, np.where((-a * 1000 < half) & (-b * 1000 < half), 0., g), 0.); left[[0, -1]] = 0.; left = round(float(left.max()), 1)
        if planes and cover in T: S, _ = frame("wall_side", ja["at"], ja["to"], ja["dir"], ja); e = np.array([0., 0, 1]); w = S[2]; extra = [T[cover] @ np.stack([np.cross(w, e), w, e]) + np.array(ja["at"])]
    if gate and lasting(g) > K.NAMED["gate joint"][0] and not (ja.get("one_of_four") or jb.get("one_of_four")):
        c, w = (a, b) if ka == "gate_side" else (b, a); jg = ja if ka == "gate_side" else jb; cover = K.GATE_COVER; left = round(float(np.where((-c < K.GATE_REACH[0]) & (-w < K.GATE_REACH[1]), 0., g).max()), 1)
        ew, jw = (eb, jb) if jg is ja else (ea, ja); F, _ = frame("yard_end", jw["at"], jw["to"], jw["dir"], jw); top = min(reach((T[ew["asset"]] - np.array(jw["at"])) @ F.T, [1.28], *s)[0] for s in ((-.18, -.15), (.15, .18))); left = left if top > -.05 else round(lasting(g), 1)          # the wall has to be as high and as thick as the cover
        if planes and cover in T: n_ = np.array(jg["dir"]); extra = [T[cover] @ np.stack([n_, np.cross(K.Z, n_), np.array(K.Z)]) + np.array(jg["at"])]; extra = extra if jg is ja else [(extra[0] - np.array(jb["at"])) @ mover(jb, ja)[0].T + np.array(ja["at"])]
    into = float(max(-g[on].min(), 0.)); q = dict(kinds=ka + " / " + kb, a=ea["piece"], a_joint=ja["name"], b=eb["piece"], b_joint=jb["name"], look=" / ".join(look), slit_mm=slit, slit_over_60mm=round(lasting(g), 1), open_share=share, cover=cover, slit_with_cover_mm="" if left is None else left, into_each_other_mm=round(into, 1))
    if ka == "wall_side" or kb == "wall_side": q["front_step_mm"], q["back_step_mm"] = (round(abs(ja["depth_mm"][i] - jb["depth_mm"][i]), 1) for i in (0, 1))
    if "post_side" in (ka, kb): w, p = (ja, jb) if kb == "post_side" else (jb, ja); q["wall_behind_post_mm"] = round(max(w["depth_mm"][1] - p["depth_mm"][1], 0.), 1)
    q["flicker_cm2"] = 0.
    if planes:
        R, t = mover(jb, ja); A, B = T[ea["asset"]], T[eb["asset"]]; B0 = B @ R.T + t; h = never_seen(ka, kb, ja); q["flicker_cm2"] = same_plane(A, B0, extra, h)
        if extra: q["cover_flicker_cm2"] = max(same_plane(extra[0], A, (B0,), h), same_plane(extra[0], B0, (A,), h))
    q["result"] = verdict(q, look, "gable" in (ea["family"], eb["family"])); return q


def verdict(q, look, gable=False):
    ka, kb = q["kinds"].split(" / "); s = q["slit_over_60mm"]
    if max(q["flicker_cm2"], q.get("cover_flicker_cm2", 0)) >= K.PLANE_CM2: return "no: faces in one plane"
    if q.get("wall_behind_post_mm", 0) > 12: return "no: the wall is deeper than the post"
    if q["slit_mm"] <= K.GAP_MM: return "fits"
    if q["cover"]: return "fits with a cover" if q["slit_with_cover_mm"] <= K.GAP_MM else "no: open joint"
    if s <= K.GAP_MM: return "fits: single gap"
    if {ka, kb} == {"wall_foot", "wall_head"} and gable and s <= K.NAMED["sill joint"][0]: return "fits: sill joint"
    if {ka, kb} == {"wall_foot", "wall_head"}: return "only with a floor between"
    if "SpacedDeck" in q["a"] + q["b"]: return "fits: spaced boards"
    if "gate_side" in (ka, kb): return "fits: gate joint" if s <= K.NAMED["gate joint"][0] else "meets on the grid" if "EndPier" in q["a"] + q["b"] else "no: open joint"          # an end pier is finished on all sides and may stand free beside the gate
    if ka == kb and ka in ("floor_edge", "yard_end") or {ka, kb} == {"wall_foot", "floor_seat"}:
        if "stone" in look and s <= K.NAMED["stone joint"][0]: return "fits: stone joint"
        if s <= K.NAMED["board joint"][0]: return "fits: board joint"
    if ka == kb == "ridge_end" and s <= K.NAMED["board joint"][0]: return "fits: board joint"
    return "no: open joint"


def ridges(E, T):
    """Looks straight down on two roof panels with a ridge piece between them: share of the rays within 0.32 m of the ridge line that fall through."""
    from mathutils import Vector as Q
    P = [e for e in E if any(j["kind"] == "roof_low" for j in e["joints"])]; R = [e for e in E if any(j["kind"] == "ridge_side" for j in e["joints"])]; out = []
    for p in P:
        for r in R:
            L = min(p["length_m"], r["length_m"]); A = T[p["asset"]] - np.array([0, 2., 1.5]); B = A * np.array([-1., -1, 1]) + np.array([p["length_m"], 0, 0]); B = B - np.array([p["length_m"] - L, 0, 0]) if p["length_m"] > L else B; W = np.concatenate([A, B, T[r["asset"]]]); t = tree(W.reshape(-1, 3), np.arange(3 * len(W)).reshape(-1, 3)); n = bad = 0
            for x in np.arange(.03, L - .02, .05):
                for y in np.arange(-.32, .321, .008): n += 1; h = t.ray_cast(Q((x, y, 2.)), Q((0, 0, -1.)), 4.); bad += h[0] is None
            out.append(dict(panel=p["piece"], ridge=r["piece"], rays=n, through=bad))
    return out


def all_of_it(only=None, planes=True):
    D = kit(); E, X = [], {}
    for n, (q, m) in D.items():
        if only and not only(n): continue
        e, prof = measure(n, q, m); E.append(e); X[n] = prof
    T = {n: m.tris for n, (_, m) in D.items()}; T.update(load_new()); return E, X, T


def write_csv(path, rows):
    head = []; [head.append(k) for r in rows for k in r if k not in head]
    with open(path, "w", newline="", encoding="utf-8") as f: w = csv.DictWriter(f, head); w.writeheader(); w.writerows(rows)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("--out", default=HERE); a = p.parse_args(argv); E, X, T = all_of_it(); J = pairs(E, X, T) + touching(E, X, T); C = ridges(E, T); import collections
    grid = dict(cell_m=K.CELL, half_cell_m=K.HALF_CELL, finest_step_m=K.STEP, storey_m=K.STOREY, half_storey_m=K.HALF_STOREY, site_step_m=K.SITE_STEP, wall_thickness_m=K.WALL, floor_thickness_m=K.FLOOR_THICK, roof_pitch="3 up on 4 along", yaw_step_deg=K.YAW_STEP, widest_slit_mm=K.GAP_MM, axes="metres, Z up, fronts face -Y, yaw counter-clockwise from above; Unreal: X = X, Y = -Y, yaw = -yaw")
    out = dict(schema="orra-construction-kit/1", grid=grid, joint_kinds=K.KINDS, may_join=[dict(a=x, b=y, tight=t, means=w) for x, y, t, w in K.JOINS], must_be_closed_by=K.MUST_CLOSE, named_joints={k: dict(limit_mm=v[0], means=v[1]) for k, v in K.NAMED.items()}, ridge_cover=C, not_tested="Nothing here has been opened in Unreal.", pieces=E)
    with open(os.path.join(a.out, "kit_pieces.json"), "w", encoding="utf-8") as f: one = lambda q: json.dumps(q, ensure_ascii=False); f.write(one(dict(out, pieces=0))[:-2] + "[\n" + ",\n".join(one(e) for e in E) + "\n]}\n")
    write_csv(os.path.join(a.out, "kit_pieces.csv"), [dict(asset=e["asset"], batch=e["batch"], family=e["family"], role=e["role"], footprint=e["footprint"]["kind"], cells=" ".join("%g" % v for v in e["footprint"]["cells"]) if e["footprint"]["cells"] else "", joint=j["name"], kind=j["kind"], from_m=" ".join("%g" % v for v in j["at"]), to_m=" ".join("%g" % v for v in j["to"]), direction=" ".join("%g" % v for v in j["dir"]), joins=" ".join(sorted(y for x, y in K.JOIN if x == j["kind"])), material=next(iter(j["materials"]), ""), hulls=e["hulls"]["count"], hull_boxes=e["hulls"]["box"]) for e in E for j in e["joints"] or [dict(name="", kind="", at=[], to=[], dir=[], materials={})]])
    write_csv(os.path.join(a.out, "kit_joins.csv"), J); c = collections.Counter((q["kinds"], q["result"]) for q in J); print(len(E), "pieces,", sum(len(e["joints"]) for e in E), "joints,", len(J), "pairs"); [print("  %-34s %-40s %5d" % (*k, n)) for k, n in sorted(c.items())]; print("ridge: rays that fall through", sum(q["through"] for q in C), "of", sum(q["rays"] for q in C)); return E, X, T, J


if __name__ == "__main__": main()
