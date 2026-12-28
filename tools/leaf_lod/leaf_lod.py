"""leaf_lod: lighter versions of plants made of many small leaves.

Unreal's own mesh reduction welds or drops leaf cards at random: crowns get thin and flicker when the level changes. This tool
  * takes whole leaves away, spread evenly over the plant, never parts of a leaf;
  * takes stalk, leaves and flower of one shoot away together (they share the phase of the wind in the second UV set);
  * enlarges the leaves that stay, so that the plant covers as much of the picture as before: blades get wider first and longer only when that is not enough, other leaves grow in both directions;
  * simplifies trunk and branches on their own (Blender's edge collapse) and drops twigs that nobody sees at that distance.
Names and order of the material slots, UVs, vertex colours, wind data, pivot and scale stay as they are.

    from leaf_lod import load, reduce
    a = load("Batch_007/meshes/ORRA-0162_MatureBroadOak.fbx")
    b = reduce(a, leaf=lambda slot: "Foliage" in slot, keep=.35, solid=.35)

Needs Blender's Python (bpy) and numpy."""
import math
import bpy
import numpy as np
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree


def read(me, slots):
    """Arrays of a mesh: corners are the vertices of the file (position, normal, UV, wind, colour), F = triangles, M = slot of a triangle."""
    n, l = len(me.vertices), len(me.loops); me.calc_loop_triangles(); t = len(me.loop_triangles)
    def get(c, k, w, d=np.float32): q = np.empty(k * w, d); c[0].foreach_get(c[1], q); return q.reshape(k, w) if w > 1 else q
    V, L = get((me.vertices, "co"), n, 3).astype(float), get((me.loops, "vertex_index"), l, 1, np.int32); T = get((me.loop_triangles, "loops"), t, 3, np.int32); M = get((me.loop_triangles, "material_index"), t, 1, np.int32); N = get((me.corner_normals, "vector"), l, 3)
    U = get((me.uv_layers[0].data, "uv"), l, 2); W = get((me.uv_layers[1].data, "uv"), l, 2) if len(me.uv_layers) > 1 else np.zeros((l, 2)); k = me.color_attributes[0] if me.color_attributes else None
    C = (get((k.data, "color"), l, 4) if k.domain == "CORNER" else get((k.data, "color"), n, 4)[L]) if k else np.tile([0, 0, 0, 1.], (l, 1))
    return dict(V=V, L=L, T=T, M=M, N=N, U=U, W=W, C=C, slots=slots)


def load(path):
    """The mesh of an FBX file in metres, without its collision bodies. The files of this library hold their vertex colours as plain numbers (wetness, moss, grime): read as sRGB, which is Blender's default, they would come out far too low."""
    old, mats, imgs = set(bpy.data.objects), set(bpy.data.materials), set(bpy.data.images); bpy.ops.import_scene.fbx(filepath=path, colors_type="LINEAR"); new = [o for o in bpy.data.objects if o not in old]; o = next(o for o in new if o.type == "MESH" and not o.name.startswith("UCX")); me = o.data; R = np.array(o.matrix_world); a = read(me, [s.name.split(".")[0] for s in o.material_slots]); a["V"] = a["V"] @ R[:3, :3].T + R[:3, 3]; r = R[:3, :3] / np.cbrt(np.linalg.det(R[:3, :3])); a["N"] = a["N"] @ r.T; a["name"] = o.name
    for q in new: bpy.data.objects.remove(q, do_unlink=True)
    bpy.data.meshes.remove(me) if me.users == 0 else None
    for k, o_ in ((bpy.data.materials, mats), (bpy.data.images, imgs)): [k.remove(m) for m in list(k) if m not in o_]          # the importer makes bare materials with the names of the real ones
    return a


def parts(a):
    """Number of the connected part of every triangle (corners count as joined when they share a vertex)."""
    F = a["L"][a["T"]]; n = len(a["V"]); lab = np.arange(n)
    while True:
        m = lab[F].min(1); q = lab.copy(); [np.minimum.at(q, F[:, i], m) for i in range(3)]; q = q[q]
        if (q == lab).all(): break
        lab = q
    _, p = np.unique(lab[F[:, 0]], return_inverse=True); return p


def _area(a, t): P = a["V"][a["L"][a["T"][t]]]; return np.linalg.norm(np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]), axis=1) / 2


def _curve(c):
    """Order of points along a space-filling curve: neighbours in the list are neighbours in space."""
    q = ((c - c.min(0)) / max(float(np.ptp(c, axis=0).max()), 1e-9) * 1023).astype(np.int64); k = np.zeros(len(q), np.int64)
    for b in range(10):
        for j in range(3): k |= ((q[:, j] >> b) & 1) << (3 * b + j)
    return k


def thin(a, t, p, keep, grow=1., seed=0, shoots=True, least=0, rim=False):
    """Triangles of leaves t (indices) with part numbers p. Returns the triangles that stay, their part numbers and the growth in area. least = number of shoots that stay at any rate, rim = the shoots that reach out farthest to the six sides stay too."""
    u, q = np.unique(p, return_inverse=True); n = len(u); ar = np.bincount(q, _area(a, t), n); cen = a["V"][a["L"][a["T"][t]]].mean(1); c = np.stack([np.bincount(q, cen[:, j], n) for j in range(3)], 1) / np.bincount(q, minlength=n)[:, None]; nt = np.bincount(q, minlength=n)
    ph = np.zeros(n); np.maximum.at(ph, q, a["W"][a["T"][t]].max(1)[:, 1]); g = np.arange(n); f, fi = np.unique(np.round(ph, 5), return_inverse=True)
    if shoots: z = np.bincount(fi)[fi]; _, g = np.unique(np.where(z <= 30, fi, len(f) + g), return_inverse=True)          # a shoot of up to 30 parts goes or stays as one; where a branch or a whole plant swings together every leaf counts alone
    m = g.max() + 1; w = np.bincount(g, ar, m); gc = np.stack([np.bincount(g, c[:, j], m) for j in range(3)], 1) / np.bincount(g, minlength=m)[:, None]; kind = np.zeros(m); np.maximum.at(kind, g, nt); kind = np.digitize(kind, (7, 20))          # kinds: plain leaves and blades, bent leaves, shoots with a flower head
    o = np.lexsort((_curve(gc), kind)); stay = np.zeros(m, bool); r = (seed * .6180339 + .37) % 1.
    for k in np.unique(kind):
        i = o[kind[o] == k]; e = max(keep, min(1., max(3. / len(i), least / m))); s = np.floor(np.arange(1, len(i) + 1) * e + r) - np.floor(np.arange(len(i)) * e + r); stay[i[s > 0]] = True
    if rim:                                                                              # a few long shoots make the outline of a plant: without them the level is visibly smaller
        X = a["V"][a["L"][a["T"][t]]]; stay[[g[q[f(X[:, :, j]).argmax()]] for j in range(3) for f in (lambda v: v.max(1), lambda v: -v.min(1))]] = True
    ok = stay[g][q]; lost = w.sum() / max(w[stay].sum(), 1e-12); k = lost ** grow; T = t[ok]; qq = q[ok]; return T, qq, k


def enlarge(a, T, q, k, wide=2.6):
    """New corner places (len(T), 3, 3): every part is made k times larger in area. The direction across a leaf comes from its UVs, so bent blades keep their bend."""
    X = a["V"][a["L"][a["T"][T]]].copy(); U = a["U"][a["T"][T]].astype(float); n = q.max() + 1; Q = np.repeat(q, 3); x, u = X.reshape(-1, 3), U.reshape(-1, 2); c = np.bincount(Q, minlength=n).astype(float); mean = lambda v: np.stack([np.bincount(Q, v[:, j], n) for j in range(v.shape[1])], 1) / np.maximum(c, 1)[:, None]
    mx, mu = mean(x), mean(u); dx, du = x - mx[Q], u - mu[Q]; s = lambda v: np.bincount(Q, v, n); uu, uv, vv = s(du[:, 0] ** 2), s(du[:, 0] * du[:, 1]), s(du[:, 1] ** 2); det = uu * vv - uv ** 2; bad = det < 1e-6 * np.maximum(uu * vv, 1e-30); det = np.where(bad, 1., det); r0, r1 = [np.stack([s(du[:, i] * dx[:, j]) for j in range(3)], 1) for i in (0, 1)]
    b0, b1 = (vv[:, None] * r0 - uv[:, None] * r1) / det[:, None], (uu[:, None] * r1 - uv[:, None] * r0) / det[:, None]; fit = du[:, :1] * b0[Q] + du[:, 1:] * b1[Q]; err = s(((dx - fit) ** 2).sum(1)) / np.maximum(s((dx ** 2).sum(1)), 1e-30); flat = ~bad & (err < .35)
    span = lambda v: (lambda hi, lo: (np.maximum.at(hi, Q, v), np.minimum.at(lo, Q, v), hi - lo)[2])(np.full(n, -1e9), np.full(n, 1e9)); e0, e1 = span(du[:, 0]) * np.linalg.norm(b0, axis=1), span(du[:, 1]) * np.linalg.norm(b1, axis=1); lo = np.minimum(e0, e1); hi = np.maximum(e0, e1); blade = flat & (hi > 3.2 * np.maximum(lo, 1e-9)); across = np.where((e0 < e1)[:, None], b0, b1); along = np.where((e0 < e1)[:, None], b1, b0); al = along / np.maximum(np.linalg.norm(along, axis=1), 1e-12)[:, None]; across = across - al * (across * al).sum(1)[:, None]; d = np.where((e0 < e1)[Q], du[:, 0], du[:, 1])
    cr = np.cross(X[:, 1] - X[:, 0], X[:, 2] - X[:, 0]) / 2; ar = np.bincount(q, np.linalg.norm(cr, axis=1), n); vol = np.bincount(q, ((X.mean(1) - mx[q]) * cr).sum(1) / 3, n); ball = (np.bincount(q, minlength=n) >= 12) & (36 * math.pi * vol ** 2 > .5 * ar ** 3) & (vol > 0); k = np.where(ball, min(k, 2.5), k)          # fruit: a little larger, not apples like pumpkins
    al2 = np.linalg.norm(cr, axis=1); nn = cr[:, :, None] * cr[:, None, :] / np.maximum(al2, 1e-30)[:, None, None]; E = np.linalg.eigvalsh(np.stack([np.bincount(q, nn[:, i, j], n) for i in range(3) for j in range(3)], 1).reshape(-1, 3, 3) / np.maximum(ar, 1e-30)[:, None, None])[:, 1]; stalk = (E > .25) & (36 * math.pi * vol ** 2 < .15 * ar ** 3) & (np.bincount(q, minlength=n) >= 6) & (vol > 0); thick = np.where(stalk, 2 * vol / np.maximum(ar, 1e-30) * (min(max(k.max(), 1.), 2.2) - 1), 0.); k = np.where(stalk, 1., k)          # round and long: twigs and stalks in the leaf material keep their place and length, they only get thicker
    w = np.minimum(k, wide); f = np.where(blade, np.sqrt(k / w), np.sqrt(k))[Q][:, None]          # blades: wider first; what is missing then goes evenly into length and width
    y = mx[Q] + (dx + across[Q] * d[:, None] * (w[Q] - 1)[:, None] * blade[Q][:, None]) * f + a["N"][a["T"][T]].reshape(-1, 3) * thick[Q][:, None]; hi, lo = np.full((n, 3), -1e9), np.full((n, 3), 1e9); np.maximum.at(hi, Q, y); np.minimum.at(lo, Q, y); b0, b1 = a["V"].min(0), a["V"].max(0); m = .03 * (b1 - b0).max(); y += (np.minimum(0, b1 + m - hi) + np.maximum(0, b0 - m - lo) * (hi - lo < b1 - b0 + 2 * m))[Q]          # grown leaves stay inside the outline of the plant
    g = float(a["V"][:, 2].min()); y[:, 2] = np.maximum(y[:, 2], np.minimum(x[:, 2], g + .01)); return y.reshape(-1, 3, 3)


def collapse(a, t, ratio, angle=48.):
    """Blender's edge collapse on some triangles; UV seams and slots are kept, normals are made anew."""
    F = a["L"][a["T"][t]]; u, i = np.unique(F, return_inverse=True); i = i.reshape(F.shape); me = bpy.data.meshes.new("solid"); me.from_pydata(a["V"][u].tolist(), [], i.tolist()); K = a["T"][t].ravel()
    if len(me.loops) != len(K): raise ValueError("Blender dropped a face")
    for nm, k in (("UVMap", "U"), ("Wind", "W")): me.uv_layers.new(name=nm).data.foreach_set("uv", a[k][K].astype(np.float32).ravel())
    me.color_attributes.new("Col", "FLOAT_COLOR", "CORNER").data.foreach_set("color", a["C"][K].astype(np.float32).ravel()); [me.materials.append(None) for _ in a["slots"]]; me.polygons.foreach_set("material_index", a["M"][t].astype(np.int32)); me.polygons.foreach_set("use_smooth", np.ones(len(t), bool)); o = bpy.data.objects.new("solid", me); bpy.context.scene.collection.objects.link(o)
    d = o.modifiers.new("d", "DECIMATE"); d.ratio = ratio; d.use_collapse_triangulate = True; dg = bpy.context.evaluated_depsgraph_get(); m2 = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); m2.set_sharp_from_angle(angle=math.radians(angle)); m2.update(); r = read(m2, a["slots"]); bpy.data.objects.remove(o); bpy.data.meshes.remove(me); bpy.data.meshes.remove(m2); return r


def _round(V, F):
    """(how flat, volume) of a piece of surface: a closed tube gives nearly 0 and a positive volume, a flat strip gives 1, a tube turned inside out a negative volume."""
    q = V[F]; n = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]) / 2; w = np.linalg.norm(n, axis=1); c = q.mean(1); m = (c * w[:, None]).sum(0) / max(w.sum(), 1e-12); return np.linalg.norm(n.sum(0)) / max(w.sum(), 1e-12), float(((c - m) * n).sum())


def _near(tree, r, i, tol):
    """Edge collapse can throw the end of a thin twig far out: corners further than tol from the old surface go back to it."""
    for v in np.unique(r["L"][r["T"][i]]):
        c, _, _, d = tree.find_nearest(r["V"][v])
        if c is not None and d > tol: r["V"][v] = c


def _agree(tree, r, i):
    """Share of the surface that still faces the same way as the old surface next to it."""
    P = r["V"][r["L"][r["T"][i]]]; N = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); w = np.linalg.norm(N, axis=1); n = np.array([tuple(tree.find_nearest(c)[1] or (0, 0, 0)) for c in P.mean(1)]).reshape(-1, 3); return float(w[(N * n).sum(1) > 0].sum() / max(w.sum(), 1e-12))


def _kept(r, i, a, s):
    """Share of the old surface that still has a new surface next to it facing the same way: about a half when one side of a thin branch is gone."""
    if not len(r["T"][i]): return 0.
    F = r["L"][r["T"][i]]; tree = BVHTree.FromPolygons(r["V"].tolist(), F.tolist()); s = s[:: max(1, len(s) // 400)]; return _agree(tree, a, s)


def branches(a, s, ratio, p, both=False):
    """collapse() for trunk and branches: a branch that would end as a flat strip (seen from one side only) or inside out keeps more triangles."""
    tree = BVHTree.FromPolygons(a["V"].tolist(), a["L"][a["T"][s]].tolist())
    u, i = np.unique(p[s] * len(a["slots"]) + a["M"][s], return_inverse=True); i = i.reshape(-1); M = np.zeros_like(a["M"]); M[s] = i; r = collapse(dict(a, M=M, slots=[None] * len(u)), s, ratio); real = (u % len(a["slots"])).astype(np.int32); bad, out = np.zeros(len(u), bool), []
    for k in np.unique(r["M"]):
        f0, v0 = _round(a["V"], a["L"][a["T"][s[i == k]]]); tol = .010 + .35 * 2 * max(v0, 0) / max(_area(a, s[i == k]).sum(), 1e-9); _near(tree, r, r["M"] == k, tol)          # 2 V / A = radius of a round branch
        f, v = _round(r["V"], r["L"][r["T"][r["M"] == k]])
        flat = f0 > .3 or v0 <= 0; own = BVHTree.FromPolygons(a["V"].tolist(), a["L"][a["T"][s[i == k]]].tolist())
        if (flat or (f < .4 and v > 0)) and _agree(own, r, r["M"] == k) > .6 and (not both or _kept(r, r["M"] == k, a, s[i == k]) > .7): continue
        bad[k] = True; q = s[i == k]
        for x in (2, 4, 8, 16, 1e9):
            b = collapse(a, q, ratio * x) if ratio * x < 1 else dict(a, T=a["T"][q], V=a["V"].copy(), M=a["M"][q]); _near(tree, b, np.arange(len(b["T"])), tol); f, v = _round(b["V"], b["L"][b["T"]])
            if len(b["T"]) and (flat or (f < .4 and v > 0)) and _agree(own, b, np.arange(len(b["T"]))) > .6 and (not both or _kept(b, np.arange(len(b["T"])), a, s[i == k]) > .7): break
        out.append(b)
    g = ~bad[r["M"]]; r = dict(r, T=r["T"][g], M=real[r["M"][g]], slots=a["slots"])
    if len(r["T"]):                                                                      # slivers of one to three triangles that broke off a twig and face the wrong way: away with them
        q = parts(r); n = np.bincount(q); go = np.array([k for k in np.nonzero((n > 0) & (n < 4))[0] if _agree(tree, r, q == k) < .5], int); g = ~np.isin(q, go); r = dict(r, T=r["T"][g], M=r["M"][g])
    return [r] + out


def lumps(a, s, p):
    """Stones, short knee roots and other compact closed bodies among the solid triangles s, as marks per part. They are small like twigs, but one sees at once when they are missing."""
    n = p.max() + 1; nt = np.bincount(p[s], minlength=n); ar = np.bincount(p[s], _area(a, s), n); out = np.zeros(n, bool); s = s[np.argsort(p[s], kind="stable")]; at = np.searchsorted(p[s], np.arange(n + 1))
    for k in np.nonzero((nt >= 40) & (nt <= 700) & (ar > .015))[0]:
        q = s[at[k]:at[k + 1]]; F = a["L"][a["T"][q]]; X = a["V"][np.unique(F)]; c = X.mean(0); e = np.ptp((X - c) @ np.linalg.eigh(np.cov((X - c).T))[1], axis=0); f, v = _round(a["V"], F); out[k] = e.min() > .28 * e.max() and e.max() < .9 and f < .30 and v > 0          # up to .30: open at the foot, where it stands in the ground
    return out


def stones(a, s, ratio, p, least=26):
    """collapse() for lumps: each keeps at least `least` triangles and gets its old size back (edge collapse makes round bodies smaller, and gaps open in a wall of stones)."""
    ns = len(a["slots"]); u, i = np.unique(p[s] * ns + a["M"][s], return_inverse=True); i = i.reshape(-1); M = np.zeros_like(a["M"]); M[s] = i; med = np.median(np.bincount(p[s])[np.unique(p[s])])
    r = collapse(dict(a, M=M, slots=[None] * len(u)), s, min(1., max(ratio, least / med))); q = (u // ns)[r["M"]]; F = r["L"][r["T"]]
    for k in np.unique(q):
        v = np.unique(F[q == k]); w = np.unique(a["L"][a["T"][s[p[s] == k]]]); lo, hi, l, h = a["V"][w].min(0), a["V"][w].max(0), r["V"][v].min(0), r["V"][v].max(0); r["V"][v] = (r["V"][v] - (l + h) / 2) * np.clip((hi - lo) / np.maximum(h - l, 1e-6), 1, 1.4) + (lo + hi) / 2
    return dict(r, M=(u % ns).astype(np.int32)[r["M"]], slots=a["slots"])


def bearers(a, s, s1, p):
    """Marks per part: small solid parts s that touch a lump s1 and are larger than it. They carry it (a short root under its cap) and stay with it."""
    n = p.max() + 1; out = np.zeros(n, bool)
    if not len(s) or not len(s1): return out
    ar = np.bincount(p[s], _area(a, s), n); a1 = np.bincount(p[s1], _area(a, s1), n); tree = BVHTree.FromPolygons(a["V"].tolist(), a["L"][a["T"][s1]].tolist())
    for q in s:
        if not out[p[q]]:
            c = tree.find_nearest(a["V"][a["L"][a["T"][q][0]]].tolist(), .015)
            if c[2] is not None and ar[p[q]] > a1[p[s1[c[2]]]]: out[p[q]] = True
    return out


def bundles(lo, hi, ar, g):
    """Which of the small parts g stay because they lie close together and are seen as one thing: the splinters on a broken trunk, a nest. Loose twigs inside a crown fill their box thinly and do not count."""
    if len(g) < 4: return g[:0]
    c = (hi[g] + lo[g]) / 2; kd = KDTree(len(g)); [kd.insert(v.tolist(), i) for i, v in enumerate(c)]; kd.balance(); lab = np.arange(len(g)); out = []
    for i in range(len(g)):
        for _, j, _ in kd.find_range(c[i].tolist(), .12):
            if lab[i] != lab[j]: lab[lab == max(lab[i], lab[j])] = min(lab[i], lab[j])
    for k in np.unique(lab):
        w = g[lab == k]; A = ar[w].sum(); x, y, z = hi[w].max(0) - lo[w].min(0)
        if len(w) >= 4 and A > .15 and A > .007 * len(w) and A > .7 * (x * y + y * z + z * x): out.append(w)
    return np.concatenate(out) if out else g[:0]


def cut_faces(a, l, p, tree):
    """Numbers of the parts among the leaf triangles l that are cut faces of wood painted in the leaf material: flat and round, at least eight triangles (four when larger than 20 cm2), lying against the trunk or a branch."""
    nt = np.bincount(p[l], minlength=p.max() + 1); ar = np.bincount(p[l], _area(a, l), p.max() + 1); out = []
    for k in np.nonzero((nt >= 8) | (nt >= 4) & (ar > .002))[0]:
        X = a["V"][np.unique(a["L"][a["T"][l[p[l] == k]]])]; c = X.mean(0); e = np.ptp((X - c) @ np.linalg.eigh(np.cov((X - c).T))[1], axis=0)
        if e[0] <= .35 * e[2] and e[2] <= 1.9 * e[1] and np.quantile([tree.find_nearest(q)[3] or 0. for q in X.tolist()], .9) < max(.004, (.16 if e[0] < .01 * e[2] else .10) * e[2]): out.append(k)          # perfectly flat ones may lie a little further off: ends with a rounded edge
    return np.array(out, int)


def reduce(a, leaf, keep, solid, twigs=0., grow=1., seed=0, shoots=True, fine=None, least=0, both=False, rim=False, crumbs=0):
    """keep = share of the leaves that stay, solid = share of the triangles of trunk and branches, twigs = solid parts below this size in metres go (stones and other lumps stay, and roots that lie on the ground, and bundles),
    fine = leaves of more than six triangles are simplified to this share as well, least = number of shoots that stay at any rate, both = no branch may lose one of its sides (more triangles on thin twigs), rim = the leaves that reach out farthest to the six sides stay, crumbs = loose bits of wood with fewer triangles than this go: a stub can collapse into an open flap that shows its back. Returns a list of soups: dict(V, F, U, C, W, N, M) with vertices per corner group."""
    p = parts(a); lf = np.array([leaf(s) for s in a["slots"]], bool)[a["M"]]; t = np.arange(len(p)); out = []
    big = np.bincount(p)[p] > 260                                                        # a large part in the leaf material is a trunk or a lump: treat it as solid
    s = s0 = t[~lf | big]
    if len(s):
        lump = lumps(a, s, p); s1, s = s[lump[p[s]]], s[~lump[p[s]]]
        if len(s1): out.append(stones(a, s1, solid, p) if solid < 1 else dict(a, T=a["T"][s1], M=a["M"][s1]))
        if twigs and len(s):
            P = a["V"][a["L"][a["T"][s]]]; n = p.max() + 1; hi, lo = np.full((n, 3), -1e9), np.full((n, 3), 1e9); np.maximum.at(hi, p[s], P.max(1)); np.minimum.at(lo, p[s], P.min(1)); stay = np.linalg.norm(hi - lo, axis=1) >= twigs; stay |= bearers(a, s[~stay[p[s]]], s1, p); ar = np.bincount(p[s], _area(a, s), n); stay |= (lo[:, 2] < .10) & (ar > .02)          # roots at the foot stay, a trunk without its flare looks sawn off
            stay[bundles(lo, hi, ar, np.nonzero((ar > 0) & ~stay)[0])] = True; s = s[stay[p[s]]]
        if len(s): out += branches(a, s, solid, p, both) if solid < 1 else [dict(a, T=a["T"][s], M=a["M"][s])]
    l = t[lf & ~big]
    if len(l):                                                                           # what is no leaf although it has the leaf material stays as it is, only the leaves are thinned and grow: dark boards inside a hedge that keep the light out, cut faces of wood
        n = p.max() + 1; ar = np.bincount(p[l], _area(a, l), n); nt = np.bincount(p[l], minlength=n); board = (ar > .12) & (nt < 60) & (ar > .02 * nt); board &= board.sum() <= 8; w = (ar > .01) & (ar > 20 * np.median(ar[ar > 0])); board |= w & (w.sum() <= 8); cut = np.zeros(n, bool)
        if len(s0): wood = lambda q: BVHTree.FromPolygons(a["V"].tolist(), a["L"][a["T"][q]].tolist()); cut[cut_faces(a, l, p, wood(s0))] = True
        s = np.concatenate([s, s1]) if len(s0) else s
        if len(s) < len(s0) and cut.any(): here = np.zeros(n, bool); here[cut_faces(a, l[cut[p[l]]], p, wood(s))] = True if len(s) else False; gone = cut & ~here; l = l[~gone[p[l]]]          # the cut face of a twig that is left out goes with it
        board |= cut; b = l[board[p[l]]]; l = l[~board[p[l]]]
        if len(b): out.append(dict(a, T=a["T"][b], M=a["M"][b]))
        if len(l):                                                                       # with only a few leaves all of them count as boards and stay
            T, q, k = thin(a, l, p[l], keep, grow, seed, shoots, least, rim); X = enlarge(a, T, q, k); K = a["T"][T]; _, v = np.unique(a["L"][K], return_inverse=True); v = v.reshape(-1); V = np.zeros((v.max() + 1, 3)); V[v] = X.reshape(-1, 3); r = dict(a, V=V, L=np.zeros(len(a["L"]), np.int32), T=K, M=a["M"][T]); r["L"][K.ravel()] = v
            if fine and fine < 1:
                nt = np.bincount(q)[q]; h = np.nonzero(nt > 6)[0]
                if len(h) > 200: f = collapse(r, h, fine, 180.); _near(BVHTree.FromPolygons(r["V"].tolist(), r["L"][r["T"][h]].tolist()), f, np.arange(len(f["T"])), .02); z = np.nonzero(nt <= 6)[0]; out += [f, dict(r, T=r["T"][z], M=r["M"][z])]
                else: out.append(r)
            else: out.append(r)
            out[-1]["grown"] = k
    for m in sorted(set(a["M"].tolist()) - {int(v) for x in out for v in np.unique(x["M"])}):     # no material slot may end up empty (the slots of all levels must agree): the largest part of it stays
        s = t[a["M"] == m]; ar = np.bincount(p[s], _area(a, s)); s = s[p[s] == ar.argmax()]; out.append(collapse(a, s, max(.2, 40. / len(s))) if len(s) > 60 else dict(a, T=a["T"][s], M=a["M"][s]))
    if crumbs:
        lv = np.array([leaf(s) for s in a["slots"]], bool)
        for i, x in enumerate(out):
            q = parts(x); k = (np.bincount(q)[q] >= crumbs) | lv[x["M"]]; out[i] = dict(x, T=x["T"][k], M=x["M"][k])
    return [soup(x, lf_=np.array([leaf(s) for s in a["slots"]], bool)) for x in out]


def soup(a, lf_):
    """Vertices with their own data: corners that agree in everything become one vertex. Leaves keep their normals, solid parts get none (NaN) and are shaded by the exporter."""
    K = a["T"].ravel(); L = a["L"][K]; own = np.repeat(lf_[a["M"]], 3); key = np.c_[L, np.round(a["W"][K] * 1e4), np.round(a["C"][K] * 255), np.where(own[:, None], np.round(a["N"][K] * 50), 0)].astype(np.int64); u, i, j = np.unique(key, axis=0, return_index=True, return_inverse=True); j = j.reshape(-1); N = np.where(own[i][:, None], a["N"][K][i], np.nan)
    return dict(V=a["V"][L[i]], F=j.reshape(-1, 3), U=a["U"][K].reshape(-1, 3, 2), C=a["C"][K][i], W=a["W"][K][i], N=N, M=a["M"])
