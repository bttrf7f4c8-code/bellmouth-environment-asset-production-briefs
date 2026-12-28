#!/usr/bin/env python3
"""
ORRA Tool M - headless, READ-ONLY batch FBX validator.

    python orra_validate.py <batch_dir> [--only ORRA-0101[,ORRA-0102|name]] [--out DIR] [--quiet]
    blender -b --factory-startup -P orra_validate.py -- <batch_dir> [...]

Every FBX listed in <batch_dir>/manifest.json is re-imported into a freshly emptied scene with
Blender's C++ importer and, separately, parsed raw (what a non-Blender importer would see).
Nothing is ever repaired or written back: the only files written are the three reports in --out
(default <batch_dir>/validation): validation_report.json / .csv / .md

Levels: PASS, WARN, FAIL, SKIP (check not applicable, reason given).
Exit code: 0 = no FAIL, 1 = at least one FAIL, 2 = could not run.

This validates files, not engine behaviour. A PASS here says nothing about how the asset looks,
collides, streams or performs inside Unreal.
"""
import sys, os, json, csv, math, time, struct, hashlib, argparse, traceback
import numpy as np
import bpy

TOOL, VERSION = "orra_validate", "1.0.0"
REPORT_SCHEMA = "orra-validation-report/1"

# ---- thresholds: change here, they are copied into the report ----------------------------------
T = dict(
    bounds_m=0.002,            # manifest bounds vs re-imported bounds
    transform=1e-4,            # location (m), rotation matrix entries, relative scale
    unit_rel=0.002,            # raw FBX size in cm vs manifest size, relative ...
    unit_abs_m=0.002,          # ... or absolute, whichever is larger
    refcube_m=1e-4,
    degenerate_alt_m=1e-6,     # triangle is degenerate when its smallest altitude is below this
    degenerate_fail=0.005,     # share of triangles
    uv_zero_warn=0.005, uv_zero_fail=0.05,
    texel_warn=(0.5, 2.0), texel_fail=(0.1, 10.0),   # measured / expected UV density
    dup_fail=0.01,
    normal_flip_warn=0.01, normal_flip_fail=0.20, normal_flip_fur=0.30,    # stored normal opposes the face
    shell_noise=1e-3,          # |V| / A^1.5 below this: treated as flat, no winding verdict
    open_shell_ratio=0.03,     # same ratio, for the informational open-shell heuristic
    convex_abs_m=0.001, convex_rel=0.005,
    ucx_over_warn=0.15, ucx_over_fail=0.50,          # hull overshoot, metres or share of diagonal
    pivot_m=0.01,
    seam_m=0.001, seam_plane_m=0.0005, seam_warn_share=0.01, seam_back_m=0.006,
    color_eps=1e-3,
)
ORDER = {"SKIP": 0, "PASS": 1, "WARN": 2, "FAIL": 3}


class Checks(list):
    def add(self, check, level, reason, **data):
        self.append(dict(check=check, level=level, reason=reason, **({"data": data} if data else {})))
        return level

    def worst(self):
        return max((c["level"] for c in self), key=ORDER.get, default="PASS").replace("SKIP", "PASS")


def rnd(a, k=5):
    if isinstance(a, (list, tuple, np.ndarray)):
        return [rnd(x, k) for x in a]
    a = float(a)
    return round(a, k) if math.isfinite(a) else str(a)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def open_text(p):
    with open(p, encoding="utf-8") as f: return f.read()


def png_size(p):
    with open(p, "rb") as f:
        b = f.read(26)
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", b[16:24])


# =================================================================================================
# raw FBX (no Blender interpretation)
# =================================================================================================
def _parse_fbx():
    try:
        from io_scene_fbx import parse_fbx
    except ImportError:
        import addon_utils
        for p in addon_utils.paths():
            if p not in sys.path:
                sys.path.append(p)
        from io_scene_fbx import parse_fbx
    return parse_fbx


def euler_xyz(deg):
    x, y, z = np.radians(deg)
    cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    X = np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
    Y = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    Z = np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    return Z @ Y @ X


def raw_fbx(path):
    """Unit/axis settings plus, per mesh node, the Lcl transform and the stored arrays."""
    root, ver = _parse_fbx().parse(path)
    out = dict(version=ver, unit_scale=1.0, up_axis=None, front_axis=None, meshes={}, other_nodes=[])
    geo, models, links = {}, {}, []

    def child(e, i):
        return next((c for c in e.elems if c.id == i), None)

    for e in root.elems:
        if e.id == b"GlobalSettings":
            for p in child(e, b"Properties70").elems:
                k, v = p.props[0], p.props[-1]
                if k == b"UnitScaleFactor": out["unit_scale"] = float(v)
                if k == b"UpAxis": out["up_axis"] = int(v)
                if k == b"FrontAxis": out["front_axis"] = int(v)
        elif e.id == b"Objects":
            for o in e.elems:
                if o.id == b"Geometry" and o.props[-1] == b"Mesh":
                    g = {}
                    v = child(o, b"Vertices"); g["verts"] = np.array(v.props[0], float).reshape(-1, 3) if v else np.zeros((0, 3))
                    for layer, arr, key, w in ((b"LayerElementNormal", b"Normals", "normals", 3), (b"LayerElementColor", b"Colors", "colors", 4),
                                               (b"LayerElementUV", b"UV", "uv", 2)):
                        l = child(o, layer); a = child(l, arr) if l else None
                        g[key] = np.array(a.props[0], float).reshape(-1, w) if a else None
                    geo[o.props[0]] = g
                elif o.id == b"Model":
                    t = dict(T=[0., 0, 0], R=[0., 0, 0], S=[1., 1, 1], name=o.props[1].split(b"\x00")[0].decode("utf8", "replace"), kind=o.props[2].decode())
                    p70 = child(o, b"Properties70")
                    for p in (p70.elems if p70 else ()):
                        k = {b"Lcl Translation": "T", b"Lcl Rotation": "R", b"Lcl Scaling": "S"}.get(p.props[0])
                        if k: t[k] = [float(x) for x in p.props[4:7]]
                    models[o.props[0]] = t
        elif e.id == b"Connections":
            links += [(c.props[1], c.props[2]) for c in e.elems if c.props[0] == b"OO"]
    for a, b in links:
        if a in geo and b in models:
            m = dict(models[b]); m["geo"] = geo[a]; out["meshes"][m["name"]] = m
    out["other_nodes"] = [m["name"] + ":" + m["kind"] for m in models.values() if m["name"] not in out["meshes"]]
    return out


# =================================================================================================
# mesh extraction + vectorised topology
# =================================================================================================
def components(n, a, b):
    """Connected-component label per vertex (numpy label propagation + pointer jumping)."""
    lab = np.arange(n)
    while True:
        la, lb = lab[a], lab[b]
        m = np.minimum(la, lb); new = lab.copy()
        np.minimum.at(new, la, m); np.minimum.at(new, lb, m)
        while True:
            j = new[new]
            if np.array_equal(j, new): break
            new = j
        if np.array_equal(new, lab): return lab
        lab = new


class M:
    """World-space triangle soup with indices, UVs, colours."""
    def __init__(s, ob):
        me = ob.data; me.calc_loop_triangles()
        s.name = ob.name
        nv, nl, nt, np_ = len(me.vertices), len(me.loops), len(me.loop_triangles), len(me.polygons)
        co = np.empty(nv * 3, np.float32); me.vertices.foreach_get("co", co)
        W = np.array(ob.matrix_world, float); s.W = W
        s.v = co.reshape(-1, 3).astype(float) @ W[:3, :3].T + W[:3, 3]
        t = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get("vertices", t); s.t = t.reshape(-1, 3)
        l = np.empty(nt * 3, np.int32); me.loop_triangles.foreach_get("loops", l); s.tl = l.reshape(-1, 3)
        p = np.empty(nt, np.int32); me.loop_triangles.foreach_get("polygon_index", p)
        mi = np.zeros(np_, np.int32); me.polygons.foreach_get("material_index", mi); s.tm = mi[p] if nt else mi[:0]
        s.det = np.linalg.det(W[:3, :3])
        s.nonatri = 0
        if np_:
            lt = np.empty(np_, np.int32); me.polygons.foreach_get("loop_total", lt); s.nonatri = int((lt != 3).sum())
        s.uvs = {}
        for u in me.uv_layers:
            a = np.empty(nl * 2, np.float32); u.uv.foreach_get("vector", a); s.uvs[u.name] = a.reshape(-1, 2).astype(float)
        s.slots = [m.name if m else None for m in me.materials]
        used = np.zeros(nv, bool); used[s.t.ravel()] = True; s.loose_v = int((~used).sum())
        le = np.empty(nl, np.int32); me.loops.foreach_get("edge_index", le)
        eu = np.zeros(len(me.edges), bool); eu[le] = True; s.loose_e = int((~eu).sum())
        cn = np.empty(nl * 3, np.float32); me.corner_normals.foreach_get("vector", cn)
        N = np.linalg.inv(W[:3, :3]).T; s.cn = cn.reshape(-1, 3) @ N.T
        s.colnames = [c.name for c in me.color_attributes]
        a, b, c = (s.v[s.t[:, k]] for k in range(3))
        s.fn = np.cross(b - a, c - a); s.area = np.linalg.norm(s.fn, axis=1) * .5
        L = np.sqrt(np.maximum.reduce([((b - a) ** 2).sum(1), ((c - b) ** 2).sum(1), ((a - c) ** 2).sum(1)]))
        s.alt = np.where(L > 0, 2 * s.area / np.maximum(L, 1e-30), 0)

    def topo(s):
        if hasattr(s, "e_cnt"): return
        a = s.t[:, [0, 1, 2]].ravel(); b = s.t[:, [1, 2, 0]].ravel(); n = len(s.v)
        lo, hi = np.minimum(a, b).astype(np.int64), np.maximum(a, b).astype(np.int64)
        key, inv, cnt = np.unique(lo * n + hi, return_inverse=True, return_counts=True)
        s.e_a, s.e_b = key // n, key % n; s.e_cnt = cnt
        fwd = np.bincount(inv, weights=(a < b)); s.e_same = (cnt == 2) & (fwd != 1)
        s.half_a, s.half_b, s.half_open = a, b, cnt[inv] == 1
        s.lab = components(n, s.e_a, s.e_b)
        s.boundary_v = np.unique(np.concatenate([s.e_a[cnt == 1], s.e_b[cnt == 1]])) if (cnt == 1).any() else np.zeros(0, int)

    def shells(s):
        """Per connected component: closed?, signed volume, area, centre. Open ones are capped by a fan."""
        s.topo(); n = len(s.v); roots = np.unique(s.lab[s.t[:, 0]]); idx = np.full(n, -1); idx[roots] = np.arange(len(roots)); k = len(roots)
        tc = idx[s.lab[s.t[:, 0]]]; ec = idx[s.lab[s.e_a]]
        cnt = np.bincount(tc, minlength=k); ctr = np.stack([np.bincount(tc, s.v[s.t].mean(1)[:, j], k) for j in range(3)], 1) / cnt[:, None]
        A = np.bincount(tc, s.area, k)
        a, b, c = (s.v[s.t[:, j]] - ctr[tc] for j in range(3))
        V = np.bincount(tc, np.einsum("ij,ij->i", a, np.cross(b, c)) / 6, k)
        open_e = np.bincount(ec, s.e_cnt == 1, k); multi = np.bincount(ec, s.e_cnt > 2, k); same = np.bincount(ec, s.e_same, k)
        ha, hb = s.half_a[s.half_open], s.half_b[s.half_open]
        if len(ha):
            hc = idx[s.lab[ha]]; nh = np.maximum(np.bincount(hc, minlength=k), 1)
            bc = np.stack([np.bincount(hc, s.v[ha][:, j], k) for j in range(3)], 1) / nh[:, None] - ctr
            V = V + np.bincount(hc, np.einsum("ij,ij->i", s.v[hb] - ctr[hc], np.cross(s.v[ha] - ctr[hc], bc[hc])) / 6, k)
        return dict(n=k, closed=(open_e == 0) & (multi == 0), open_edges=open_e, multi=multi, same=same, V=V, A=A, ctr=ctr,
                    ratio=V / np.maximum(A, 1e-12) ** 1.5)


def fingerprint(m):
    """Invariant to vertex/face order and translation. `shape` is also invariant to rotation and uniform scale."""
    c = m.v[m.t].mean(1); w = m.area; W = w.sum() or 1.0; mu = (c * w[:, None]).sum(0) / W; d = c - mu
    C = (d * w[:, None]).T @ d / W; ev = np.sort(np.linalg.eigvalsh(C)); tr = max(ev.sum(), 1e-18)
    dims = m.v.max(0) - m.v.min(0)
    mom = [C[0, 0], C[1, 1], C[2, 2], C[0, 1], C[0, 2], C[1, 2]]
    third = [float((w * d[:, k] ** 3).sum() / W) for k in range(3)]       # separates mirror images / flipped copies
    sig = lambda x: float(f"{x:.4g}") if abs(x) > 1e-9 else 0.0
    vec = [len(m.t), len(m.v), sig(W)] + [round(float(x), 3) for x in dims] + [sig(x) for x in mom] + [sig(x) for x in third]
    return dict(hash=hashlib.sha256(json.dumps(vec).encode()).hexdigest()[:24], triangles=len(m.t), vertices=len(m.v), area_m2=rnd(W, 6),
                dims_m=rnd(dims, 4), moments=[float(f"{x:.6g}") for x in mom], third=[float(f"{x:.6g}") for x in third],
                shape=[float(f"{x:.6g}") for x in (*(ev / tr), W / tr)])


def at(m, tri_idx, k=3):
    return [rnd(m.v[m.t[i]].mean(0), 3) for i in tri_idx[:k]]


# =================================================================================================
# checks for one asset
# =================================================================================================
def check_transform(ck, raw, ob, name, usf):
    W = np.array(ob.matrix_world, float); loc = W[:3, 3]; A = W[:3, :3]; s = np.linalg.norm(A, axis=0); e = T["transform"]
    node = raw["meshes"].get(name, {}); kids = dict(lcl_translation=node.get("T"), lcl_rotation_deg=rnd(node.get("R", []), 4), lcl_scaling=rnd(node.get("S", []), 5),
                                                    blender_scale=rnd(s, 6), unit_scale_factor=usf)
    if np.abs(loc).max() > e or max(abs(x) for x in node.get("T", [0])) > e:
        return ck.add("transforms", "FAIL", f"{name}: object is offset by {rnd(loc, 4)} m; the offset belongs in the mesh or the level, not in the node", **kids)
    if np.linalg.det(A) < 0 or s.max() / max(s.min(), 1e-12) - 1 > e:
        return ck.add("transforms", "FAIL", f"{name}: negative or non-uniform scale {rnd(s, 5)}", **kids)
    R = A / s; I = np.eye(3); Yup = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
    unit = usf * 0.01
    raw_id = bool(node) and max(np.abs(np.array(node["R"])).max(), np.abs(np.array(node["S"]) - 1).max()) < e
    conv = abs(s[0] / unit - 1) < e and (np.abs(R - I).max() < e or (raw["up_axis"] == 1 and np.abs(R - Yup).max() < e))
    if raw_id and conv: return ck.add("transforms", "PASS", "raw FBX node has no Lcl transform; Blender only adds the file's unit/axis conversion", **kids)
    if np.abs(R - I).max() < e and abs(s[0] - 1) < e:
        return ck.add("transforms", "WARN", f"{name}: the unit/axis conversion sits on the FBX node (rotation {rnd(node.get('R', []), 1)}, scale {rnd(node.get('S', []), 1)}), not in the mesh: export with bake_space_transform", **kids)
    return ck.add("transforms", "FAIL", f"{name}: leftover rotation/scale that is not a unit/axis conversion, scale {rnd(s, 5)}", **kids)


def check_units(ck, raw, name, dims_m):
    """Size a non-Blender importer gets, in cm, with and without honouring UnitScaleFactor."""
    n = raw["meshes"].get(name)
    if n is None:
        return ck.add("unit_scale", "FAIL", f"no mesh node called {name} in the raw FBX")
    v = n["geo"]["verts"]; v = v[np.isfinite(v).all(1)]
    if not len(v): return ck.add("unit_scale", "FAIL", "raw FBX has no finite vertices")
    p = (v * n["S"]) @ euler_xyz(n["R"]).T; d = p.max(0) - p.min(0)
    want = np.array(dims_m, float) * 100; want = want if raw["up_axis"] == 2 else want[[0, 2, 1]]
    tol = np.maximum(want * T["unit_rel"], T["unit_abs_m"] * 100); usf = raw["unit_scale"]
    plain, conv = bool((np.abs(d - want) <= tol).all()), bool((np.abs(d * usf - want) <= tol).all())
    data = dict(unit_scale_factor=usf, raw_size_file_axes=rnd(d, 3), expected_cm_file_axes=rnd(want, 3))
    if plain and conv: return ck.add("unit_scale", "PASS", "raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion", **data)
    if conv: return ck.add("unit_scale", "WARN", f"size is only right if the importer honours UnitScaleFactor={usf:g}; with 'Convert Scene Unit' off it arrives {want.max() / max(d.max(), 1e-9):.3g}x too small", **data)
    r = np.median(d * usf / np.maximum(want, 1e-9))
    return ck.add("unit_scale", "FAIL", f"raw FBX size is about {r:.4g}x the manifest size after unit conversion", **data)


def check_bounds(ck, m, a):
    lo, hi = m.v.min(0), m.v.max(0); d = hi - lo; e = T["bounds_m"]; bad = []
    for key, got in (("bounds_min_m", lo), ("bounds_max_m", hi), ("dimensions_m", d)):
        w = a.get(key)
        if w is None: bad.append(f"{key} missing from manifest"); continue
        k = np.abs(np.array(w, float) - got)
        if k.max() > e: bad.append(f"{key} manifest {rnd(w, 4)} vs measured {rnd(got, 4)} (off by {k.max():.4f} m)")
    ck.add("bounds", "FAIL" if bad else "PASS", "; ".join(bad) or f"within {e * 1000:.0f} mm; size {rnd(d, 3)} m", min_m=rnd(lo), max_m=rnd(hi))


def check_materials(ck, m, a, mats):
    want = a.get("material_slots") or []; bad = []
    if not m.slots: bad.append("mesh has no material slots")
    if any(s is None for s in m.slots): bad.append("empty material slot")
    if m.slots and (m.tm.max(initial=0) >= len(m.slots) or m.tm.min(initial=0) < 0): bad.append("faces point at a slot that does not exist")
    if sorted(x for x in m.slots if x) != sorted(want): bad.append(f"slots {m.slots} differ from manifest {want}")
    elif list(m.slots) != list(want): ck.add("material_order", "WARN", f"same slots, different order: file {m.slots}, manifest {want}")
    cnt = np.bincount(m.tm, minlength=len(m.slots)); un = [s for s, c in zip(m.slots, cnt) if c == 0]
    if un: bad.append(f"slots with no faces: {un}")
    miss = [s for s in want if s not in mats]
    if miss: bad.append(f"slots not described in manifest materials: {miss}")
    ck.add("material_slots", "FAIL" if bad else "PASS", "; ".join(bad) or f"{len(want)} slot(s), all used", triangles_per_slot={str(s): int(c) for s, c in zip(m.slots, cnt)})


def check_uv(ck, m, a, mats):
    want = a.get("uv_sets") or ["UVMap"]
    if not m.uvs: return ck.add("uv_layer", "FAIL", "no UV layer")
    if list(m.uvs) != list(want): ck.add("uv_layer", "FAIL" if want[0] not in m.uvs else "WARN", f"UV sets {list(m.uvs)} differ from manifest {want}")
    uv = m.uvs.get(want[0], next(iter(m.uvs.values())))
    if not np.isfinite(uv).all(): return ck.add("uv_layer", "FAIL", f"{int((~np.isfinite(uv)).any(1).sum())} non-finite UVs")
    if list(m.uvs) == list(want): ck.add("uv_layer", "PASS", f"{want} present and finite", uv_min=rnd(uv.min(0), 3), uv_max=rnd(uv.max(0), 3))
    p = uv[m.tl]; q = p[:, 1] - p[:, 0]; r = p[:, 2] - p[:, 0]; sa = .5 * (q[:, 0] * r[:, 1] - q[:, 1] * r[:, 0]); ua = np.abs(sa)
    solid = m.alt > T["degenerate_alt_m"]; big = np.array([(mats.get(s) or {}).get("tile_size_m") or 1. for s in m.slots] or [1.])[np.clip(m.tm, 0, max(len(m.slots) - 1, 0))]; z = solid & (ua < 1e-6 * m.area / np.where(big > 100., big, 1.) ** 2)          # one picture over a sky or a far backdrop: measured against its own size
    n = max(int(solid.sum()), 1); share = z.sum() / n
    lev = "FAIL" if share > T["uv_zero_fail"] else "WARN" if share > T["uv_zero_warn"] else "PASS"
    ck.add("uv_area", lev, f"{int(z.sum())} of {n} triangles ({share:.2%}) have no UV area", mirrored_uv_share=rnd((sa[solid] < 0).mean() if n else 0, 4),
           **({"where_m": at(m, np.flatnonzero(z))} if z.any() else {}))
    worst, rows, notes = "PASS", {}, []
    for i, s in enumerate(m.slots):
        size = (mats.get(s) or {}).get("tile_size_m"); k = solid & ~z & (m.tm == i)
        if not size or not k.any() or (mats.get(s) or {}).get("kind") == "foliage": continue          # atlas cells have no fixed texel density
        dens = np.sqrt(ua[k] / m.area[k]); o = np.argsort(dens); cw = np.cumsum(m.area[k][o]); med = float(dens[o][np.searchsorted(cw, cw[-1] / 2)])
        ratio = med * size; px = (mats[s].get("texture_px") or 0) * med
        rows[s] = dict(uv_per_m=rnd(med, 4), expected=rnd(1 / size, 4), ratio=rnd(ratio, 3), texels_per_m=rnd(px, 0))
        lv = "FAIL" if not T["texel_fail"][0] <= ratio <= T["texel_fail"][1] else "WARN" if not T["texel_warn"][0] <= ratio <= T["texel_warn"][1] else "PASS"
        if lv != "PASS": notes.append(f"{s}: {ratio:.3g}x the density its {size} m tile implies")
        worst = max(worst, lv, key=ORDER.get)
    if rows: ck.add("texel_density", worst, "; ".join(notes) or "area-weighted median within 0.5-2x of tile size for every slot", per_material=rows)
    else: ck.add("texel_density", "SKIP", "no slot has a tile_size_m")


def check_colors(ck, raw, name, m, want):
    c = raw["meshes"].get(name, {}).get("geo", {}).get("colors")
    if c is None or not m.colnames: return ck.add("vertex_colors", "FAIL", "no vertex colour layer")
    if not np.isfinite(c).all(): return ck.add("vertex_colors", "FAIL", "non-finite vertex colours")
    lo, hi = c.min(0), c.max(0); e = T["color_eps"]
    if lo.min() < -e or hi.max() > 1 + e: return ck.add("vertex_colors", "FAIL", f"values outside 0..1: min {rnd(lo, 3)} max {rnd(hi, 3)}")
    if want and want not in m.colnames: return ck.add("vertex_colors", "WARN", f"layer is called {m.colnames}, manifest says {want}")
    ck.add("vertex_colors", "PASS", f"{m.colnames[0]} present, 0..1", min=rnd(lo, 3), max=rnd(hi, 3), constant_channels=[x for x, l, h in zip("RGBA", lo, hi) if h - l < 1e-4])


def check_topology(ck, raw, name, m, a=None):
    n = len(m.t); bad = m.alt < T["degenerate_alt_m"]; k = int(bad.sum()); share = k / max(n, 1)
    ck.add("degenerate_triangles", "FAIL" if share > T["degenerate_fail"] else "WARN" if k else "PASS",
           f"{k} of {n} triangles have (near) zero area" if k else "none", **({"where_m": at(m, np.flatnonzero(bad))} if k else {}))
    ck.add("loose_geometry", "WARN" if m.loose_v or m.loose_e else "PASS", f"{m.loose_v} loose vertices, {m.loose_e} loose edges")
    if m.nonatri: ck.add("triangulated", "WARN", f"{m.nonatri} faces are not triangles: Unreal may triangulate them differently")
    # duplicates by position, so un-welded copies are caught too
    _, pid = np.unique(np.round(m.v / 1e-5).astype(np.int64), axis=0, return_inverse=True); tri = pid.reshape(-1)[m.t]
    tri = tri[(tri[:, 0] != tri[:, 1]) & (tri[:, 1] != tri[:, 2]) & (tri[:, 0] != tri[:, 2])]
    r = np.argmin(tri, 1); can = np.stack([tri[np.arange(len(tri)), (r + j) % 3] for j in range(3)], 1)
    d_same = len(can) - len(np.unique(can, axis=0)); d_any = len(tri) - len(np.unique(np.sort(tri, 1), axis=0))
    ck.add("duplicate_faces", "FAIL" if d_same / max(n, 1) > T["dup_fail"] else "WARN" if d_same else "PASS",
           f"{d_same} triangles duplicate another one in the same place" if d_same else "none", back_to_back_pairs=int(d_any - d_same))
    # stored normals
    N = raw["meshes"].get(name, {}).get("geo", {}).get("normals")
    if N is None: ck.add("normals", "WARN", "no normals stored in the FBX")
    else:
        zero = int((~np.isfinite(N).all(1) | (np.linalg.norm(np.nan_to_num(N), axis=1) < 1e-3)).sum())
        dot = np.einsum("ij,ikj->ik", m.fn, m.cn[m.tl]); ok = m.alt > T["degenerate_alt_m"] * 10; fl = float((dot[ok] < 0).mean()) if ok.any() else 0
        fur = (a or {}).get("custom_normals"); lim = T["normal_flip_fur"] if fur else T["normal_flip_fail"]          # declared in the manifest: locks of hair shaded with the normal of the coat below them
        lv = "FAIL" if zero or fl > lim else "WARN" if fl > T["normal_flip_warn"] else "PASS"
        ck.add("normals", lv, f"{zero} zero-length/non-finite, {fl:.2%} of corners oppose their face" + (f" (declared: {fur})" if fur else ""), corners=len(N))
    s = m.shells(); cl = s["closed"]; big = np.abs(s["ratio"]) > T["shell_noise"]
    inv = cl & big & (s["V"] < 0); inc = (s["same"] > 0)
    msg = []
    if inv.any(): msg.append(f"{int(inv.sum())} closed shell(s) are inside out")
    if inc.any(): msg.append(f"{int(s['same'].sum())} edges join faces of opposite winding in {int(inc.sum())} shell(s)")
    w = np.flatnonzero(inv | inc)
    ck.add("winding", "FAIL" if msg else "PASS", "; ".join(msg) or f"{int(cl.sum())} closed shells face outward", closed_shells=int(cl.sum()),
           **({"where_m": rnd(s["ctr"][w[:4]], 3)} if len(w) else {}))
    op = ~cl; sus = op & (s["ratio"] < -T["open_shell_ratio"])
    ck.add("open_shells", "PASS", f"informational: {int(op.sum())} open shell(s), {int((s['open_edges'] > 0).sum())} with a boundary, {int((s['multi'] > 0).sum())} with edges shared by 3+ faces; "
           f"{int(sus.sum())} look concave or inside out when capped (normal for basins, channels and trays; look at them once)",
           open_edges=int(s["open_edges"].sum()), **({"look_at_m": rnd(s["ctr"][np.flatnonzero(sus)[:6]], 3)} if sus.any() else {}))


def check_ucx(ck, hulls, a, m):
    want = int((a.get("collision") or {}).get("hulls") or 0); name = a["name"]
    names = sorted((h.name for h in hulls), key=lambda q: (len(q), q)); exp = [f"UCX_{name}_{i:02d}" for i in range(want)]
    if len(hulls) != want: ck.add("ucx_count", "FAIL", f"manifest says {want} hull(s), file has {len(hulls)}", names=names[:40])
    elif names != exp: ck.add("ucx_count", "FAIL", f"hull names should be {exp[:3]}..., got {names[:3]}...")
    elif not want: return ck.add("ucx_count", "SKIP" if (a.get("collision") or {}).get("type") else "WARN", f"no collision hulls; manifest collision type: {(a.get('collision') or {}).get('type')}")
    else: ck.add("ucx_count", "PASS", f"{want} hull(s), named correctly")
    if not hulls: return
    lo, hi = m.v.min(0), m.v.max(0); diag = float(np.linalg.norm(hi - lo)); nc, ops, inv, flat, over = [], [], [], [], (0, None)
    for h in hulls:
        if not len(h.t): flat.append(h.name); continue
        s = h.shells(); hd = float(np.linalg.norm(h.v.max(0) - h.v.min(0)))
        if not s["closed"].all() or s["n"] != 1: ops.append(h.name)
        if s["V"].sum() < 0: inv.append(h.name)
        ok = h.alt > 1e-6; nrm = h.fn[ok] / (2 * h.area[ok])[:, None]
        if abs(s["V"].sum()) < 1e-7: flat.append(h.name)
        dist = nrm @ h.v.T - np.einsum("ij,ij->i", nrm, h.v[h.t[ok, 0]])[:, None]; dev = dist.max() if s["V"].sum() >= 0 else (-dist).max()
        if dev > max(T["convex_abs_m"], T["convex_rel"] * hd): nc.append(f"{h.name} (by {dev:.3f} m)")
        o = float(max((lo - h.v.min(0)).max(), (h.v.max(0) - hi).max()))
        if o > over[0]: over = (o, h.name)
    ck.add("ucx_convex", "FAIL" if nc else "PASS", f"not convex: {', '.join(nc[:6])}" if nc else "all hulls convex")
    bad = [f"open or multi-part: {ops[:6]}"] * bool(ops) + [f"inside out: {inv[:6]}"] * bool(inv) + [f"no volume: {flat[:6]}"] * bool(flat)
    ck.add("ucx_closed", "FAIL" if bad else "PASS", "; ".join(bad) or "closed, outward, with volume")
    w, f = max(T["ucx_over_warn"], T["ucx_over_warn"] * diag), max(T["ucx_over_fail"], T["ucx_over_fail"] * diag)
    U0, U1 = np.min([h.v.min(0) for h in hulls], 0), np.max([h.v.max(0) for h in hulls], 0); cover = (np.minimum(hi, U1) - np.maximum(lo, U0)).clip(0) / np.maximum(hi - lo, 1e-6)
    ck.add("ucx_size", "FAIL" if over[0] > f else "WARN" if over[0] > w else "PASS",
           f"{over[1]} sticks out {over[0]:.3f} m past the render mesh" if over[0] > w else f"hulls stay within {max(over[0], 0):.3f} m of the render bounds", bounds_covered_xyz=rnd(cover, 3))


def check_seams(ck, m, a):
    sn = a.get("snap") or {}; axes = sn.get("tiles_along") or []
    if not axes: return ck.add("seam", "SKIP", "not declared as continuously tiling")
    mod = sn.get("module_m") or []
    if len(mod) < 3: return ck.add("seam", "FAIL", "tiles_along is set but module_m is missing")
    m.topo(); lo = m.v.min(0); e, pe = T["seam_m"], T["seam_plane_m"]; n = len(m.v)
    E = np.stack([m.e_a, m.e_b], 1); key = m.e_a.astype(np.int64) * n + m.e_b
    for ax in axes:
        i = "xyz".index(ax); L = float(mod[i]); X = m.v[:, i]; best = None
        for x0 in dict.fromkeys(round(x, 6) for x in (-L / 2, 0.0, float(lo[i]))):
            # section = edges lying on the module face that also belong to a face that leaves it
            def section(x, x0=x0):
                on = np.abs(X - x) < pe; k = on[E].all(1); flat = on[m.t].all(1); cap = np.zeros(len(E), int)
                if flat.any():
                    t = m.t[flat].astype(np.int64); u = t[:, [0, 1, 2]].ravel(); w = t[:, [1, 2, 0]].ravel()
                    np.add.at(cap, np.searchsorted(key, np.minimum(u, w) * n + np.maximum(u, w)), 1)
                o, c = E[k & (m.e_cnt == 1)], E[k & (m.e_cnt > cap) & (cap > 0)]
                if len(o): q = backed(m, o, i, x, 1 if x > x0 else -1); o, c = o[~q], np.concatenate([c, o[q]])
                return o, c
            (o0, c0), (o1, c1) = section(x0), section(x0 + L); cnt = len(o0) + len(c0) + len(o1) + len(c1)
            if cnt and (best is None or cnt > best[0]): best = (cnt, x0, (o0, c0), (o1, c1))
        if not best: ck.add(f"seam_{ax}", "SKIP", "no edges lie on the module faces: butt joint, nothing to match"); continue
        _, x0, S0, S1 = best; res = None
        for rise in [0.0] + ([float(mod[2])] if i != 2 and mod[2] else []):
            sh = np.zeros(3); sh[i] = L; sh[2] += rise; got = {}
            for k, kind in enumerate(("open", "capped")):                    # each kind is matched against everything on the other face
                pts, gap = [np.zeros((0, 3))], [np.zeros(0)]
                for S, other, q in ((S0, S1, sh), (S1, S0, -sh)):
                    P = m.v[np.unique(S[k])]; D = np.concatenate(other); pts.append(P); gap.append(curve_dist(P + q, m.v[D[:, 0]], m.v[D[:, 1]]) if len(D) else np.full(len(P), np.inf))
                got[kind] = (np.concatenate(pts), np.concatenate(gap))
            nbad = sum(int((g > e).sum()) for _, g in got.values())
            if res is None or nbad < res[0]: res = (nbad, got, rise)
        _, got, rise = res; level, txt, data = "PASS", [], dict(plane_m=x0, rise_m=rise)
        for kind, (pts, gap) in got.items():
            if not len(gap): continue
            bad = gap > e; k = int(bad.sum()); data[kind] = dict(vertices=len(gap), off=k)
            if not k: txt.append(f"all {len(gap)} {kind} seam vertices lie within {e * 1000:.0f} mm of the opposite edge"); continue
            level = max(level, "WARN" if kind == "capped" or k / len(gap) <= T["seam_warn_share"] else "FAIL", key=ORDER.get)
            data[kind].update(max_gap_m=rnd(gap.max(), 4), median_bad_gap_m=rnd(np.median(gap[bad]), 4), over_3mm=int((gap > .003).sum()), where_m=rnd(pts[np.argsort(-np.nan_to_num(gap, posinf=9e9))][:4], 3))
            txt.append(f"{k} of {len(gap)} {kind} seam vertices are more than {e * 1000:.0f} mm from the opposite edge (worst {gap.max() * 1000:.1f} mm)" + (": ends are closed, so a visible step, not a hole" if kind == "capped" else ""))
        ck.add(f"seam_{ax}", level, "; ".join(txt), **data)


def backed(m, E, i, x, side):
    """Edges on the module face that have a closing face right behind them: parallel to the module face, looking outwards, at most seam_back_m further in. The closing face need not share its corners with the edge."""
    X = (x - m.v[:, i]) * side; t = m.t[((X[m.t] > -T["seam_plane_m"]) & (X[m.t] < T["seam_back_m"])).all(1)]; j = [q for q in range(3) if q != i]; out = np.zeros(len(E), bool)
    if not len(t): return out
    n = np.cross(m.v[t[:, 1]] - m.v[t[:, 0]], m.v[t[:, 2]] - m.v[t[:, 0]]); L = np.linalg.norm(n, axis=1); t = t[(L > 1e-10) & (n[:, i] * side > .999 * L)]
    if not len(t): return out
    A = m.v[t][:, :, j]; d = np.roll(A, -1, 1) - A; s = np.sign(d[:, 0, 0] * d[:, 1, 1] - d[:, 0, 1] * d[:, 1, 0]); nrm = np.stack([-d[..., 1], d[..., 0]], -1) / np.maximum(np.linalg.norm(d, axis=2), 1e-9)[..., None] * s[:, None, None]; P = m.v[E].mean(1)[:, j]
    for k in range(0, len(P), 128): out[k:k + 128] = (((P[k:k + 128, None, None] - A[None]) * nrm[None]).sum(-1).min(2) > -5e-4).any(1)
    return out


def curve_dist(P, A, B):
    """Distance from each point to the nearest of the segments A-B, so extra vertices along a straight edge do not count as gaps."""
    d = B - A; L = np.maximum((d * d).sum(1), 1e-18); out = np.empty(len(P))
    for k in range(0, len(P), 256):
        r = P[k:k + 256, None] - A[None]; t = np.clip((r * d).sum(2) / L, 0, 1)
        out[k:k + 256] = np.sqrt(((r - t[..., None] * d) ** 2).sum(2).min(1))
    return out


def validate_asset(batch, a, mats, colname):
    ck = Checks(); name = a.get("name", "?"); rel = (a.get("files") or {}).get("fbx") or ""; path = os.path.join(batch, rel)
    res = dict(asset_id=a.get("asset_id"), name=name, role=a.get("role"), fbx=rel, checks=ck); t0 = time.time()
    try:
        if not rel or not os.path.isfile(path):
            ck.add("file_present", "FAIL", f"missing: {rel or 'no fbx path in manifest'}"); return res
        res["sha256"] = sha256(path); res["bytes"] = os.path.getsize(path)
        ck.add("file_present", "PASS", f"{res['bytes'] / 1e6:.2f} MB")
        if os.path.splitext(os.path.basename(rel))[0] != name: ck.add("file_name", "FAIL", f"file stem differs from asset name {name}")
        if not str(name).startswith(str(a.get("asset_id"))): ck.add("file_name", "FAIL", f"name does not start with {a.get('asset_id')}")
        for k in ("blend", "preview"):
            r = (a.get("files") or {}).get(k)
            if not r or not os.path.isfile(os.path.join(batch, r)): ck.add(f"{k}_present", "WARN", f"missing: {r}")
        raw = raw_fbx(path)
        finite = {n: bool(np.isfinite(x["geo"]["verts"]).all()) for n, x in raw["meshes"].items()}
        if not all(finite.values()):
            ck.add("finite_coords", "FAIL", f"NaN/Inf vertex positions in {[n for n, f in finite.items() if not f]}; geometry checks skipped"); return res
        ck.add("finite_coords", "PASS", "all raw vertex positions finite")
        bpy.ops.wm.read_factory_settings(use_empty=True)
        if len(bpy.data.objects): raise RuntimeError("scene was not empty before import")
        bpy.ops.wm.fbx_import(filepath=path, import_colors="LINEAR", use_anim=False, validate_meshes=False)
        obs = list(bpy.data.objects); mesh = [o for o in obs if o.type == "MESH"]; ucx = [o for o in mesh if o.name.startswith("UCX_")]
        other = [f"{o.name} ({o.type})" for o in obs if o.type != "MESH"]; render = [o for o in mesh if o not in ucx]
        bad = []
        if len(render) != 1: bad.append(f"expected 1 render mesh, found {[o.name for o in render]}")
        elif render[0].name != name: bad.append(f"render mesh is called {render[0].name}, expected {name}")
        if other: bad.append(f"unexpected objects {other[:5]}")
        ck.add("object_names", "FAIL" if bad else "PASS", "; ".join(bad) or f"1 render mesh + {len(ucx)} UCX", objects=len(obs))
        if not render: return res
        ob = next((o for o in render if o.name == name), render[0])
        m = M(ob); hulls = [M(o) for o in sorted(ucx, key=lambda o: o.name)]
        if not len(m.t): ck.add("counts", "FAIL", "render mesh has no triangles"); return res
        check_transform(ck, raw, ob, ob.name, raw["unit_scale"])
        for o in ucx:
            c2 = Checks(); check_transform(c2, raw, o, o.name, raw["unit_scale"])
            if c2.worst() in ("WARN", "FAIL"): ck.extend(dict(c, check="ucx_transforms") for c in c2)
        if a.get("dimensions_m"): check_units(ck, raw, ob.name, a["dimensions_m"])
        check_bounds(ck, m, a)
        lo, hi = m.v.min(0), m.v.max(0); off = float(np.maximum(lo, -hi).clip(0).max())
        ck.add("pivot", "WARN" if off > T["pivot_m"] else "PASS", f"origin is {off:.3f} m outside the bounds" if off > T["pivot_m"] else "origin inside or touching the bounds")
        nt, nv = len(m.t), len(m.v); cb = [f"{k} manifest {a.get(k)} vs file {g}" for k, g in (("triangles", nt), ("vertices", nv)) if a.get(k) != g]
        ck.add("counts", "FAIL" if any(c.startswith("tri") for c in cb) else "WARN" if cb else "PASS", "; ".join(cb) or f"{nt} triangles, {nv} vertices")
        check_materials(ck, m, a, mats); check_uv(ck, m, a, mats); check_colors(ck, raw, ob.name, m, colname)
        check_topology(ck, raw, ob.name, m, a); check_ucx(ck, hulls, a, m); check_seams(ck, m, a)
        res.update(triangles=nt, vertices=nv, bounds_min_m=rnd(lo), bounds_max_m=rnd(hi), dimensions_m=rnd(hi - lo), surface_area_m2=rnd(m.area.sum(), 3),
                   material_slots=m.slots, ucx_hulls=len(ucx), geometry_fingerprint=fingerprint(m))
    except Exception as ex:
        ck.add("validator_error", "FAIL", f"{type(ex).__name__}: {ex}", trace=traceback.format_exc().splitlines()[-3:])
    finally:
        res["seconds"] = round(time.time() - t0, 2)
    return res


def validate_batch_level(batch, man, partial):
    ck = Checks()
    if man.get("schema") != "orra-batch-manifest/1": ck.add("schema", "WARN", f"unexpected schema {man.get('schema')}")
    if man.get("units") != "m": ck.add("units", "FAIL", f"manifest units are {man.get('units')}, expected m")
    names = [a.get("name") for a in man["assets"]]; dup = sorted({n for n in names if names.count(n) > 1})
    if dup: ck.add("unique_names", "FAIL", f"manifest lists the same name twice: {dup}")
    for mt in man.get("materials", []):
        tx = mt.get("textures") or {}
        if not tx: ck.add(f"textures:{mt['name']}", "SKIP", "texture-less slot"); continue
        bad, warn = [], []; sizes = {}
        for k in ("BC", "N", "ORM"):
            if k not in tx: bad.append(f"{k} not listed"); continue
            p = os.path.join(batch, tx[k])
            if not os.path.isfile(p): bad.append(f"missing {tx[k]}"); continue
            s = png_size(p) if p.lower().endswith(".png") else None
            if s is None: warn.append(f"{tx[k]}: not a readable PNG, size unchecked"); continue
            sizes[k] = list(s)
            if any(x & (x - 1) or x == 0 for x in s): bad.append(f"{tx[k]} is {s[0]}x{s[1]}, not power of two")
            elif mt.get("texture_px") and max(s) != mt["texture_px"]: warn.append(f"{tx[k]} is {s[0]} px, manifest says {mt['texture_px']}")
        ck.add(f"textures:{mt['name']}", "FAIL" if bad else "WARN" if warn else "PASS", "; ".join(bad + warn) or f"BC, N, ORM at {sizes['BC'][0]} px", sizes=sizes)
    ref = os.path.join(batch, "meshes", "ORRA_REF_Cube1m.fbx")
    if os.path.isfile(ref):
        raw = raw_fbx(ref); bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.wm.fbx_import(filepath=ref)
        o = next((o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("UCX_")), None)
        if o is None: ck.add("reference_cube", "FAIL", "no mesh in ORRA_REF_Cube1m.fbx")
        else:
            m = M(o); d = m.v.max(0) - m.v.min(0); c2 = Checks(); lv = check_units(c2, raw, o.name, [1, 1, 1])
            ok = np.abs(d - 1).max() < T["refcube_m"]
            ck.add("reference_cube", "FAIL" if not ok else lv, f"re-imports as {rnd(d, 5)} m; {c2[0]['reason']}", **c2[0].get("data", {}))
    else: ck.add("reference_cube", "WARN", "meshes/ORRA_REF_Cube1m.fbx not found: unit conversion checked per asset only")
    if not partial:
        have = {os.path.normpath((a.get("files") or {}).get("fbx") or "") for a in man["assets"]}; md = os.path.join(batch, "meshes")
        extra = sorted(f for f in (os.listdir(md) if os.path.isdir(md) else []) if f.lower().endswith(".fbx") and not f.startswith("ORRA_REF_") and os.path.normpath("meshes/" + f) not in have)
        if extra: ck.add("unlisted_fbx", "WARN", f"FBX files not in the manifest: {extra[:10]}")
    return ck


# =================================================================================================
def write_reports(out, rep):
    os.makedirs(out, exist_ok=True)
    with open(f"{out}/validation_report.json", "w", encoding="utf-8", newline="\n") as f: json.dump(rep, f, indent=1, ensure_ascii=False); f.write("\n")
    with open(f"{out}/validation_report.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["asset_id", "name", "role", "asset_result", "check", "level", "reason", "sha256"])
        for c in rep["batch_checks"]: w.writerow(["", "(batch)", "", rep["batch_result"], c["check"], c["level"], c["reason"], ""])
        for a in rep["assets"]:
            for c in a["checks"]: w.writerow([a["asset_id"], a["name"], a["role"], a["result"], c["check"], c["level"], c["reason"], a.get("sha256", "")])
    s = rep["summary"]
    L = [f"# Validation: {rep['batch']}", "", f"{'**' + rep['label'] + '**' + chr(10) + chr(10) if rep.get('label') else ''}{s['assets']} assets re-imported in Blender {rep['blender']}: "
         f"**{s['PASS']} pass, {s['WARN']} pass with warnings, {s['FAIL']} fail**. Batch-level checks: {rep['batch_result']}.", "",
         "This covers the files only. Nothing here was tested in Unreal.", "", "| Asset | Result | Triangles | Hulls | Size (m) | Findings |", "|---|---|---:|---:|---|---|"]
    for a in rep["assets"]:
        fnd = "<br>".join(f"{c['level']} `{c['check']}`: {c['reason']}".replace("|", "\\|") for c in a["checks"] if c["level"] in ("WARN", "FAIL"))
        d = " x ".join(f"{x:.2f}" for x in a["dimensions_m"]) if a.get("dimensions_m") else ""
        L.append(f"| {a['name']} | {a['result']} | {a.get('triangles', '')} | {a.get('ucx_hulls', '')} | {d} | {fnd} |")
    L += ["", "## Batch-level", ""] + [f"- {c['level']} `{c['check']}`: {c['reason']}" for c in rep["batch_checks"] if c["level"] != "SKIP"]
    with open(f"{out}/validation_report.md", "w", encoding="utf-8", newline="\n") as f: f.write("\n".join(L) + "\n")


def main(argv):
    ap = argparse.ArgumentParser(prog="orra_validate.py", description="Read-only FBX batch validator")
    ap.add_argument("batch_dir"); ap.add_argument("--only", help="comma-separated asset IDs or names"); ap.add_argument("--out"); ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--label", help="free text printed at the top of the reports, e.g. 'synthetic test data'")
    a = ap.parse_args(argv); batch = os.path.abspath(a.batch_dir); mp = os.path.join(batch, "manifest.json")
    if not os.path.isfile(mp): print(f"no manifest.json in {batch}", file=sys.stderr); return 2
    man = json.loads(open_text(mp)); mats = {m["name"]: m for m in man.get("materials", [])}; assets = man["assets"]
    if a.only:
        ks = [k.strip() for k in a.only.split(",")]; assets = [x for x in assets if x.get("asset_id") in ks or x.get("name") in ks]
        if not assets: print(f"--only {a.only} matches nothing", file=sys.stderr); return 2
    man_sha = sha256(mp); bc = validate_batch_level(batch, man, bool(a.only)); res = []
    for x in assets:
        r = validate_asset(batch, x, mats, (man.get("vertex_color") or {}).get("name")); r["result"] = r["checks"].worst(); res.append(r)
        if not a.quiet:
            print(f"[{r['result']}] {r['name']}  {r.get('triangles', '-')} tris  {r['seconds']} s", flush=True)
            for c in r["checks"]:
                if c["level"] in ("WARN", "FAIL"): print(f"    {c['level']} {c['check']}: {c['reason']}")
    cnt = {k: sum(r["result"] == k for r in res) for k in ("PASS", "WARN", "FAIL")}
    rep = dict(schema=REPORT_SCHEMA, tool=TOOL, version=VERSION, label=a.label, batch=man.get("batch") or os.path.basename(batch), blender=bpy.app.version_string, partial=bool(a.only),
               manifest_sha256=man_sha, thresholds=T, scope="File-level checks in Blender only. Not tested in Unreal.", batch_result=bc.worst(), summary=dict(assets=len(res), **cnt), batch_checks=bc, assets=res)
    if sha256(mp) != man_sha: print("manifest changed while validating", file=sys.stderr); return 2
    write_reports(a.out or os.path.join(batch, "validation"), rep)
    fail = cnt["FAIL"] > 0 or bc.worst() == "FAIL"
    for c in bc:
        if c["level"] in ("WARN", "FAIL") and not a.quiet: print(f"batch {c['level']} {c['check']}: {c['reason']}")
    print(f"{rep['batch']}: {cnt['PASS']} PASS, {cnt['WARN']} WARN, {cnt['FAIL']} FAIL; batch checks {bc.worst()}")
    return 1 if fail else 0


if __name__ == "__main__":
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    code = main(argv)
    sys.stdout.flush(); sys.exit(code)
