#!/usr/bin/env python3
"""
Builds two tiny SYNTHETIC batches for testing orra_validate.py:
    <out>/clean/    5 assets, no defects: must validate with no WARN and no FAIL
    <out>/flawed/   one asset per deliberate defect; `expected.json` names the check that must catch it
None of these meshes are Bellmouth assets. They use catalog IDs only because the validator wants an ID.

    python make_fixtures.py [out_dir]        (default: ./fixtures)
"""
import bpy, bmesh, sys, os, json, zlib, struct, math
import numpy as np

EXPORT = dict(object_types={"MESH"}, use_triangles=True, mesh_smooth_type="FACE", colors_type="LINEAR", bake_anim=False, add_leaf_bones=False, use_selection=False, bake_space_transform=True)   # same profile as the Orra batches
NODE = dict(bake_space_transform=False)
MATS = {"M_BM_TestStone": 2.0, "M_BM_TestSoil": 1.0}


def dump(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f: f.write(text)


def png(path, w, h, rgb):
    raw = b"".join(b"\0" + bytes(rgb) * w for _ in range(h))
    ch = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + ch(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)) + ch(b"IDAT", zlib.compress(raw)) + ch(b"IEND", b""))


def tile(period=2.0, n=16, phase_break=False):
    """2 x 2 m periodic ground patch: matches itself across x and y."""
    xs = np.linspace(-1, 1, n + 1); V, F = [], []
    for y in xs:
        for x in xs:
            z = .02 * math.sin(math.pi * x + .4) * math.cos(math.pi * y) + .01 * math.sin(2 * math.pi * y)
            if phase_break and x > .999: z += .015
            V.append((x, y, z))
    for j in range(n):
        for i in range(n):
            a = j * (n + 1) + i; F.append((a, a + 1, a + n + 2, a + n + 1))
    return V, F


def box(c, s):
    V = [(c[0] + s[0] * x / 2, c[1] + s[1] * y / 2, c[2] + s[2] * z / 2) for z in (-1, 1) for y in (-1, 1) for x in (-1, 1)]
    return V, [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]


def make(name, parts, uv=True, uv_scale=1.0, uv_flat=False, col="Col", col_mul=1.0, slots=None):
    """parts = [(V, F, slot)]"""
    me = bpy.data.meshes.new(name); V, F, S = [], [], []
    for v, f, s in parts:
        o = len(V); V += v; F += [tuple(i + o for i in q) for q in f]; S += [s] * len(f)
    me.from_pydata(V, [], F); me.polygons.foreach_set("material_index", S)
    slots = list(MATS) if slots is None else slots
    for m in slots: me.materials.append(bpy.data.materials.get(m) or bpy.data.materials.new(m))
    if uv:
        u = me.uv_layers.new(name="UVMap")
        for p in me.polygons:
            t = MATS.get(slots[p.material_index], 1.0) if slots and p.material_index < len(slots) else 1.0
            n = p.normal; k = int(np.argmax(np.abs(n))); ax = [(1, 2), (0, 2), (0, 1)][k]
            for li in p.loop_indices:
                co = me.vertices[me.loops[li].vertex_index].co
                u.data[li].uv = (0.5, 0.5) if uv_flat else [float(np.nan_to_num(co[j])) / t * uv_scale for j in ax]
    if col:
        c = me.color_attributes.new(name=col, type="FLOAT_COLOR", domain="CORNER"); r = np.random.default_rng(7)
        c.data.foreach_set("color", (r.random((len(me.loops), 4)) * col_mul).astype("f").ravel())
    ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); return ob


def hull(name, i, V, F=None):
    me = bpy.data.meshes.new(f"UCX_{name}_{i:02d}")
    if F is None:
        bm = bmesh.new(); [bm.verts.new(v) for v in V]; r = bmesh.ops.convex_hull(bm, input=bm.verts); bm.to_mesh(me); bm.free()
    else: me.from_pydata(V, [], F)
    ob = bpy.data.objects.new(me.name, me); bpy.context.scene.collection.objects.link(ob); return ob


def entry(ob, aid, hulls, tiles=(), module=(2, 2, 0), **over):
    me = ob.data; me.calc_loop_triangles(); W = np.array(ob.matrix_world); v = np.array([v.co for v in me.vertices]) @ W[:3, :3].T + W[:3, 3]
    v = np.nan_to_num(v); lo, hi = v.min(0), v.max(0); n = int(aid[-4:])
    a = dict(asset_id=aid, family_id=f"F{(n - 1) % 500 + 1:03d}", variant_id=f"V{(n - 1) // 500 + 1}", role="primary", name=ob.name, asset_name="SYNTHETIC TEST FIXTURE", category="test", priority="test",
             kind="static_mesh", files=dict(fbx=f"meshes/{ob.name}.fbx", blend="source/fixtures.blend", preview="previews/none.png"), dimensions_m=[round(float(x), 6) for x in hi - lo],
             bounds_min_m=[round(float(x), 6) for x in lo], bounds_max_m=[round(float(x), 6) for x in hi], snap=dict(grid_m=1.0, module_m=list(module), tiles_along=list(tiles), connections=[]),
             pivot="fixture", material_slots=[m.name for m in me.materials], uv_sets=["UVMap"], triangles=len(me.loop_triangles), vertices=len(me.vertices),
             collision=dict(type="UCX" if hulls else "none", hulls=hulls), lod="none", provenance="synthetic test data", seed=0, status="generated", unverified=[], notes="fixture")
    a.update(over); return a


class Batch:
    def __init__(s, out, title):
        s.out, s.title, s.assets, s.expected = out, title, [], {}
        for d in ("meshes", "textures", "source", "previews", "licences"): os.makedirs(f"{out}/{d}", exist_ok=True)
        for m in MATS:
            for k, c in (("BC", (128, 120, 110)), ("N", (128, 128, 255)), ("ORM", (255, 200, 0))): png(f"{out}/textures/T_{m[2:]}_{k}.png", 64, 64, c)
        png(f"{out}/previews/none.png", 4, 4, (0, 0, 0)); open(f"{out}/source/fixtures.blend", "wb").close()
        dump(f"{out}/licences/PROVENANCE.md", "Synthetic test data generated by make_fixtures.py.\n"); dump(f"{out}/README.md", "Synthetic test data.\n")
        s.mats = [dict(name=m, tile_size_m=t, texture_px=64, textures={k: f"textures/T_{m[2:]}_{k}.png" for k in ("BC", "N", "ORM")}, notes="flat test colour") for m, t in MATS.items()]
        s.new(); make("ORRA_REF_Cube1m", [(*box((0, 0, .5), (1, 1, 1)), 0)], slots=["M_BM_TestStone"]); bpy.ops.export_scene.fbx(filepath=f"{out}/meshes/ORRA_REF_Cube1m.fbx", **EXPORT); s.new()

    def new(s): bpy.ops.wm.read_factory_settings(use_empty=True)

    def save(s, a, expect=None, level="FAIL", write=True, fname=None, **kw):
        if write: bpy.ops.export_scene.fbx(filepath=f"{s.out}/meshes/{fname or a['name']}.fbx", **{**EXPORT, **kw})
        s.assets.append(a)
        if expect: s.expected[a["name"]] = dict(check=expect, level=level)
        s.new()

    def finish(s):
        man = dict(schema="orra-batch-manifest/1", batch=os.path.basename(s.out), title=s.title, generator=dict(file="make_fixtures.py", version="1", blender=bpy.app.version_string, command=""), units="m",
                   axes="+X travel, +Z up", vertex_color=dict(name="Col", R="wetness", G="moss/organic", B="grime/cavity", A="per-piece random"), materials=s.mats, assets=s.assets)
        dump(f"{s.out}/manifest.json", json.dumps(man, indent=1))
        if s.expected: dump(f"{s.out}/expected.json", json.dumps(s.expected, indent=1))


def zero_normals(path):
    """Blender never writes zero normals, so rewrite the file: parse, blank the first 30 corners, encode again."""
    from io_scene_fbx import parse_fbx, encode_bin
    root, ver = parse_fbx.parse(path)
    kinds = {parse_fbx.data_types.INT8: "add_int8", parse_fbx.data_types.INT16: "add_int16", parse_fbx.data_types.BOOL: "add_bool", parse_fbx.data_types.CHAR: "add_char", parse_fbx.data_types.INT32: "add_int32",
             parse_fbx.data_types.FLOAT32: "add_float32", parse_fbx.data_types.FLOAT64: "add_float64", parse_fbx.data_types.INT64: "add_int64", parse_fbx.data_types.BYTES: "add_bytes", parse_fbx.data_types.STRING: "add_string",
             parse_fbx.data_types.FLOAT32_ARRAY: "add_float32_array", parse_fbx.data_types.FLOAT64_ARRAY: "add_float64_array", parse_fbx.data_types.INT32_ARRAY: "add_int32_array", parse_fbx.data_types.INT64_ARRAY: "add_int64_array",
             parse_fbx.data_types.BOOL_ARRAY: "add_bool_array", parse_fbx.data_types.BYTE_ARRAY: "add_byte_array"}
    def conv(e):
        x = encode_bin.FBXElem(e.id)
        for t, v in zip(e.props_type, e.props):
            if e.id == b"Normals" and len(v) > 300: v[:90] = type(v)(v.typecode, [0.0] * 90)
            getattr(x, kinds[t])(v)
        x.elems = [conv(c) for c in e.elems]; return x
    encode_bin.write(path, conv(root), ver)


def good_parts(**k): return [(*tile(**k), 1), (*box((0, 0, .1), (.5, .3, .3)), 0)]


def build(root):
    # ---- clean ------------------------------------------------------------------------------
    b = Batch(f"{root}/clean", "SYNTHETIC clean fixture")
    for i, (n, kw) in enumerate((("CleanA", {}), ("CleanB", {}))):
        n = f"ORRA-{i + 1:04d}_{n}"; o = make(n, good_parts()); hull(n, 0, box((0, 0, -.1), (2, 2, .2))[0]); hull(n, 1, box((0, 0, .1), (.5, .3, .3))[0])
        b.save(entry(o, n[:9], 2, "xy"), **kw)
    n = "ORRA-0003_CleanClimbing"; P = [([(x, y, z + .25 * (x + 1)) for x, y, z in v], q, s) for v, q, s in good_parts()]
    o = make(n, P); hull(n, 0, [(x, y, z) for x, t in ((-1, 0), (1, .5)) for y in (-1, 1) for z in (-.05, t)]); b.save(entry(o, n[:9], 1, "x", (2, 2, .5)))
    # one side has extra vertices along a straight edge (T-junctions): watertight, must not be reported
    n = "ORRA-0004_CleanTJunction"; o = make(n, [([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0), (-1, .3, 0), (-1, -.4, 0)], [(0, 1, 2, 3, 4, 5)], 1), (*box((0, 0, .1), (.5, .3, .3)), 0)]); hull(n, 0, box((0, 0, -.1), (2, 2, .2))[0]); b.save(entry(o, n[:9], 1, "xy"))
    # closed beam whose two ends match
    n = "ORRA-0005_CleanCappedEnds"; o = make(n, [(*box((1, 0, .2), (2, .3, .4)), 0)], slots=["M_BM_TestStone"]); hull(n, 0, box((1, 0, .2), (2, .3, .4))[0]); b.save(entry(o, n[:9], 1, "x", (2, 1, 0)))
    b.finish()

    # ---- flawed -----------------------------------------------------------------------------
    f = Batch(f"{root}/flawed", "SYNTHETIC deliberately broken fixtures"); k = [0]
    def nm(s): k[0] += 1; return f"ORRA-{k[0]:04d}_{s}"
    def std(s, parts=None, ucx=True, **mk):
        n = nm(s); o = make(n, parts or good_parts(), **mk)
        if ucx: hull(n, 0, box((0, 0, -.1), (2, 2, .2))[0])
        return o, n[:9], int(ucx)

    o, a, h = std("WrongScale"); f.save(entry(o, a, h), "unit_scale", global_scale=.01)
    o, a, h = std("UnitOnlyInHeader"); f.save(entry(o, a, h), "unit_scale", "WARN", apply_scale_options="FBX_SCALE_UNITS")
    o, a, h = std("ConversionOnNode"); f.save(entry(o, a, h), "transforms", "WARN", **NODE)
    v, q = box((0, 0, .1), (.5, .3, .3)); o, a, h = std("FlippedShell", [(*tile(), 1), (v, [x[::-1] for x in q], 0)]); f.save(entry(o, a, h), "winding")
    o, a, h = std("MixedWinding", [(*tile(), 1), (v, [q[0][::-1]] + q[1:], 0)]); f.save(entry(o, a, h), "winding")
    o, a, h = std("MissingUV", uv=False); f.save(entry(o, a, h, uv_sets=["UVMap"]), "uv_layer")
    o, a, h = std("CollapsedUV", uv_flat=True); f.save(entry(o, a, h), "uv_area")
    o, a, h = std("WrongTexelDensity", uv_scale=5.0); f.save(entry(o, a, h), "texel_density", "WARN")
    o, a, h = std("MissingMaterial", [(*tile(), 0)], slots=[]); f.save(entry(o, a, h, material_slots=["M_BM_TestStone"]), "material_slots")
    o, a, h = std("UnusedSlot", [(*tile(), 1)]); f.save(entry(o, a, h), "material_slots")
    o, a, h = std("MissingColours", col=None); f.save(entry(o, a, h), "vertex_colors")
    o, a, h = std("ColourOutOfRange", col_mul=2.5); f.save(entry(o, a, h), "vertex_colors")
    o, a, h = std("NonConvexUCX", ucx=False); v, q = box((0, 0, 0), (2, 2, .4)); v[7] = (.0, .0, .0); hull(o.name, 0, v, q); f.save(entry(o, a, 1), "ucx_convex")
    o, a, h = std("InsideOutUCX", ucx=False); v, q = box((0, 0, -.1), (2, 2, .2)); hull(o.name, 0, v, [x[::-1] for x in q]); f.save(entry(o, a, 1), "ucx_closed")
    o, a, h = std("OversizeUCX", ucx=False); hull(o.name, 0, box((0, 0, 2), (6, 6, 5))[0]); f.save(entry(o, a, 1), "ucx_size")
    o, a, h = std("MissingUCX", ucx=False); f.save(entry(o, a, 1), "ucx_count")
    o, a, h = std("WrongBounds"); e = entry(o, a, h); e["bounds_max_m"][2] += .05; f.save(e, "bounds")
    o, a, h = std("NameMismatch"); e = entry(o, a, h); o.name = "SM_SomethingElse"; f.save(e, "object_names")
    o, a, h = std("WrongTriangleCount"); f.save(entry(o, a, h, triangles=9999), "counts")
    v, q = tile(); w = len(v); o, a, h = std("DegenerateTris", [(v + [(0, 0, .3), (.1, 0, .3), (.2, 0, .3)] * 6, q + [(w + 3 * i, w + 3 * i + 1, w + 3 * i + 2) for i in range(6)], 1), (*box((0, 0, .1), (.5, .3, .3)), 0)])
    f.save(entry(o, a, h), "degenerate_triangles")
    o, a, h = std("DuplicateFaces", good_parts() + good_parts()); f.save(entry(o, a, h), "duplicate_faces")
    v, q = tile(); o, a, h = std("LooseVertex", [(v + [(0, 0, .2)], q, 1), (*box((0, 0, .1), (.5, .3, .3)), 0)]); f.save(entry(o, a, h), "loose_geometry", "WARN")
    o, a, h = std("BrokenSeam", good_parts(phase_break=True)); f.save(entry(o, a, h, "xy"), "seam_x")
    v, q = box((1, 0, .2), (2, .3, .4)); v = [(x, y, z + .03 * (x > 1 and z > .2)) for x, y, z in v]; n = nm("SteppedCappedEnds"); o = make(n, [(v, q, 0)], slots=["M_BM_TestStone"]); hull(n, 0, box((1, 0, .2), (2, .3, .4))[0]); f.save(entry(o, n[:9], 1, "x", (2, 1, 0)), "seam_x", "WARN")
    # tube whose two ends differ: closed 4 mm behind the end (a step), and closed only 20 mm behind it (you look into the rim)
    for name, back, lv in (("SteppedRecessedCaps", .004, "WARN"), ("DeepRecessedCaps", .02, "FAIL")):
        v, q = box((1, 0, .2), (2, .3, .4)); v = [(x, y, z + .03 * (x > 1 and z > .2)) for x, y, z in v]; sides = [c for c in q if len({round(v[a][0], 6) for a in c}) > 1]; caps = [c for c in q if c not in sides]
        P = [(v, sides, 0)] + [([(abs(v[a][0] - back), v[a][1], v[a][2]) for a in c], [(0, 1, 2, 3)], 0) for c in caps]; n = nm(name); o = make(n, P, slots=["M_BM_TestStone"]); hull(n, 0, box((1, 0, .2), (2, .3, .4))[0]); f.save(entry(o, n[:9], 1, "x", (2, 1, 0)), "seam_x", lv)
    v, q = tile(); v[40] = (float("nan"), v[40][1], v[40][2]); o, a, h = std("NaNVertex", [(v, q, 1), (*box((0, 0, .1), (.5, .3, .3)), 0)]); f.save(entry(o, a, h), "finite_coords")
    o, a, h = std("OffsetNode"); e = entry(o, a, h); o.location = (.5, 0, 0); f.save(e, "transforms")
    P = [([(x + 30, y, z) for x, y, z in v], q, s) for v, q, s in good_parts()]; o, a, h = std("FarPivot", P, ucx=False); hull(o.name, 0, box((30, 0, -.1), (2, 2, .2))[0]); f.save(entry(o, a, 1), "pivot", "WARN")
    o, a, h = std("MissingFile"); f.save(entry(o, a, h), "file_present", write=False)
    o, a, h = std("ZeroNormals"); e = entry(o, a, h); f.save(e, "normals"); zero_normals(f"{f.out}/meshes/{e['name']}.fbx")
    # batch-level: one missing texture, one non-power-of-two texture, one FBX nobody listed
    f.finish(); os.remove(f"{f.out}/textures/T_BM_TestSoil_N.png"); png(f"{f.out}/textures/T_BM_TestStone_ORM.png", 60, 64, (255, 200, 0))
    make("Stray", [(*box((0, 0, 0), (1, 1, 1)), 0)], slots=["M_BM_TestStone"]); bpy.ops.export_scene.fbx(filepath=f"{f.out}/meshes/Stray.fbx", **EXPORT)


if __name__ == "__main__":
    av = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    build(os.path.abspath(av[0] if av else os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")))
