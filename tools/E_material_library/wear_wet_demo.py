"""Tool E, part 5: pictures of the shared shader inputs. Eight materials of the batches on one test shape, dry to tide-wet and new to worn, and the masks alone.

    python tools/E_material_library/wear_wet_demo.py [--out tools/E_material_library/previews] [--only wetness,wear,masks] [--width 1600] [--samples 40]

The formulas are those of surface_state.py, translated into Blender shader nodes. Textures and tile sizes come from library/materials.json. Needs bpy.
"""
import argparse, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, "tools"), os.path.join(ROOT, "tools", "A_building_generator")]
import bpy, bmesh
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFont
import orra_core as K
import surface_state as W
from small_previews import small

MATERIALS = [("LimestoneTooled", "limestone"), ("LimePlaster_Ochre", "lime plaster"), ("BrickCoursed", "brick"), ("ClayPlainTiles", "clay tiles"), ("TimberWeathered", "bare timber"), ("PaintedTimber_DeepGreen", "painted timber"), ("IronPaintGreen", "painted iron"), ("HarborCopperPatina", "copper sheet")]
STEP, TOP = 1.05, 96.                                                                # spacing of the shapes in metres; height of the ledge in cm
WET = [("dry", {}), ("damp  RainWetness 0.5", dict(RainWetness=.5)), ("soaked  RainWetness 1", dict(RainWetness=1.)), ("after high water  TideLevelZ 25 cm, TideBand 60 cm", dict(TideExposed=1., TideLevelZ=25., TideBand=60.))]
WEAR = [("new", dict(GrimeAmount=0., MossAmount=0.)), ("used  UseAmount 0.6, EdgeWear 0.55, SunBleach 0.4, DripAmount 0.4", dict(UseAmount=.6, EdgeWear=.55, SunBleach=.4, DripAmount=.4, GrimeAmount=.55, MossAmount=.55)), ("worn  UseAmount 1, EdgeWear 1, SunBleach 0.9, DripAmount 0.9", dict(UseAmount=1., EdgeWear=1., SunBleach=.9, DripAmount=.9, GrimeAmount=.9, MossAmount=1.))]
SHOWN = [("Rain", dict(RainWetness=1.), "RainWetness"), ("Tide", dict(TideExposed=1., TideLevelZ=25., TideBand=60.), "Tide"), ("Drip", dict(DripAmount=1.), "DripAmount"), ("Use", dict(UseAmount=1.), "Use: hands"), ("Use", dict(UseAmount=1., UseByFeet=1., UseRange=24.), "Use: feet"), ("Edge", dict(EdgeWear=1.), "EdgeWear"), ("Sun", dict(SunBleach=1.), "SunBleach"), ("Moss", {}, "Moss (vertex G)")]


def shape():
    """Foot slab, shaft with rounded edges, cap with an overhang. True sizes in metres, UVs in metres, vertex colours painted from position."""
    bm = bmesh.new()
    for (x, y, z), (sx, sy, sz), r in (((0, 0, .09), (.84, .74, .18), .018), ((0, .02, .57), (.56, .44, .80), .020), ((0, .02, 1.03), (.72, .60, .14), .016)):
        t = bmesh.new(); bmesh.ops.create_cube(t, size=1.); bmesh.ops.scale(t, vec=(sx, sy, sz), verts=t.verts[:]); bmesh.ops.bevel(t, geom=t.edges[:], offset=r, segments=4, profile=.5, affect="EDGES")
        for ax, s in ((0, sx), (1, sy), (2, sz)):
            for q in np.arange(-s / 2 + r + .03, s / 2 - r - .01, .04): n = [0, 0, 0]; n[ax] = 1; c = [0, 0, 0]; c[ax] = q; bmesh.ops.bisect_plane(t, geom=t.verts[:] + t.edges[:] + t.faces[:], plane_co=c, plane_no=n, dist=1e-6)
        bmesh.ops.translate(t, vec=(x, y, z), verts=t.verts[:]); m = bpy.data.meshes.new("t"); t.to_mesh(m); t.free(); bm.from_mesh(m); bpy.data.meshes.remove(m)
    bm.normal_update(); N = np.zeros((len(bm.verts), 3)); bm.verts.ensure_lookup_table(); bm.verts.index_update()
    for f in bm.faces:
        a = f.calc_area() ** 2
        for v in f.verts: N[v.index] += np.array(f.normal) * a
    N /= np.linalg.norm(N, axis=1)[:, None]; P = np.array([v.co for v in bm.verts]); cur = [max(np.linalg.norm(N[e.verts[0].index] - N[e.verts[1].index]) / max((e.verts[0].co - e.verts[1].co).length * 100, 1e-6) for e in f.edges) for f in bm.faces]; uvl = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        n = np.abs(np.array(f.normal)); ax = int(np.argmax(n * (1, 1.001, 1.002)))
        for l in f.loops: x, y, z = l.vert.co; l[uvl].uv = (x, y) if ax == 2 else (x + .37, z) if ax == 1 else (y + .11, z)
    me = bpy.data.meshes.new("shape"); bm.to_mesh(me); bm.free(); me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool)); me.normals_split_custom_set_from_vertices(N.tolist())
    z, up = P[:, 2], N[:, 2]; near = lambda a, w: np.clip(1 - np.abs(z - a) / w, 0, 1); shaft = (np.abs(P[:, 0]) < .29) & (np.abs(P[:, 1] - .02) < .23); under = np.clip((z - .86) / .10, 0, 1) * (z < .97) * shaft; foot = np.clip(1 - (z - .18) / .07, 0, 1) * (z > .17) * shaft; ledge = (up > .8) * (z > .17) * (z < .2) * (np.maximum(np.abs(P[:, 0]) - .28, np.abs(P[:, 1] - .02) - .22) < .05)
    C = np.zeros((len(P), 4)); C[:, 0] = np.clip(1 - z / .06, 0, 1) * .5; C[:, 1] = np.clip(.62 * np.clip(1 - z / .20, 0, 1) + .55 * ledge + .32 * (up > .8) * (z > 1.) * (P[:, 1] > .1), 0, 1); C[:, 2] = np.clip(np.maximum(np.maximum(under, foot), ledge) * .95, 0, 1); C[:, 3] = .52
    me.color_attributes.new("Col", "FLOAT_COLOR", "POINT").data.foreach_set("color", C.astype(np.float32).ravel()); me.attributes.new("Curv", "FLOAT", "FACE").data.foreach_set("value", np.array(cur, np.float32)); return me


def material(name, row, p, show=None):
    """Blender material that runs surface_state.shade() on the textures of one index row. show = name of a mask to see instead of the surface."""
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; W.S.T = T; N, L = T.nodes, T.links; P = next(n for n in N if n.type == "BSDF_PRINCIPLED"); uv = N.new("ShaderNodeUVMap"); uv.uv_map = "UVMap"; k = 1 / (row["tile_size_m"] or 1.)
    def scaled(src, v): s = N.new("ShaderNodeVectorMath"); s.operation = "MULTIPLY"; s.inputs[1].default_value = v; L.new(src, s.inputs[0]); return s.outputs[0]
    def img(rel, srgb, co): n = N.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(os.path.join(ROOT, rel), check_existing=True); n.image.colorspace_settings.name = "sRGB" if srgb else "Non-Color"; L.new(co, n.inputs[0]); return n
    def split(sock): s = N.new("ShaderNodeSeparateColor"); L.new(sock, s.inputs[0]); return tuple(W.S(o) for o in s.outputs)
    def xyz(sock): s = N.new("ShaderNodeSeparateXYZ"); L.new(sock, s.inputs[0]); return tuple(W.S(o) for o in s.outputs)
    co = scaled(uv.outputs[0], (k, k, k)); f = row["textures"]; bc, nm, orm = (split(img(f[c]["file"], c == "BC", co).outputs[0]) for c in ("BC", "N", "ORM")); geo, ob, vc, cu = N.new("ShaderNodeNewGeometry"), N.new("ShaderNodeTexCoord"), N.new("ShaderNodeVertexColor"), N.new("ShaderNodeAttribute"); vc.layer_name = "Col"; cu.attribute_name = "Curv"
    ms = split(img(MOSS, True, scaled(uv.outputs[0], (2, 2, 2))).outputs[0]); st = N.new("ShaderNodeCombineXYZ"); w = xyz(geo.outputs["Position"]); L.new((w[0] * .8 + w[1] * .8).sock, st.inputs[0]); L.new((w[2] * .10).sock, st.inputs[1]); streak = W.smooth(.030, .075, W.lum(split(img(MOSS, True, st.outputs[0]).outputs[0]))); at = xyz(ob.outputs["Object"])
    I = dict(BC=bc, ORM=orm, MossBC=ms, VC=(*split(vc.outputs[0]), W.S(vc.outputs[1])), N=xyz(geo.outputs["Normal"]), P=tuple(q * 100. for q in at), Z=w[2] * 100., Curv=W.S(cu.outputs["Fac"]), Streak=streak); C, R, M, flat, masks = W.shade(I, p)
    if show: e = N.new("ShaderNodeEmission"); L.new((masks[show] * .95 + .05).sock, e.inputs[0]); L.new(e.outputs[0], next(n for n in N if n.type == "OUTPUT_MATERIAL").inputs[0]); return m
    c = N.new("ShaderNodeCombineColor"); [L.new(q.sock, c.inputs[i]) for i, q in enumerate(C)]; ao = W.lerp(1., orm[0], .7); a = N.new("ShaderNodeMix"); a.data_type = "RGBA"; a.blend_type = "MULTIPLY"; a.inputs[0].default_value = 1.; g = N.new("ShaderNodeCombineColor"); [L.new(ao.sock, g.inputs[i]) for i in range(3)]; L.new(c.outputs[0], a.inputs[6]); L.new(g.outputs[0], a.inputs[7]); L.new(a.outputs[2], P.inputs["Base Color"]); L.new(R.sock, P.inputs["Roughness"]); L.new(M.sock, P.inputs["Metallic"])
    q = N.new("ShaderNodeCombineColor"); L.new(nm[0].sock, q.inputs[0]); L.new((1. - nm[1]).sock, q.inputs[1]); L.new(nm[2].sock, q.inputs[2]); n = N.new("ShaderNodeNormalMap"); n.uv_map = "UVMap"; L.new(q.outputs[0], n.inputs["Color"]); L.new(flat.sock, n.inputs["Strength"]); L.new(n.outputs[0], P.inputs["Normal"]); return m


def rows_picture(path, me, rows, a, emission=False):
    """rows = [(label, [(material name in the scene, index row, inputs, mask), ...], [captions])]: one strip per row, put together with labels."""
    s = bpy.context.scene; strips = []; n = max(len(r[1]) for r in rows); w, h = a.width, round(a.width * (.23 if n > 5 else .375))
    for i, (label, items, caps) in enumerate(rows):
        obs = []
        for j, (nm, row, p, show) in enumerate(items): o = bpy.data.objects.new("T%d" % j, me.copy()); o.data.materials.append(material(nm, row, p, show)); o.location = (j * STEP, 0, 0); s.collection.objects.link(o); obs.append(o)
        for o in s.objects:
            if o.type == "MESH" and o not in obs: o.hide_render = o.name not in (("PV_Ground", "PV_Figure") if not emission else ("PV_Figure",))
        bpy.data.objects["PV_Figure"].location = (-.86, .1, 0); bpy.data.objects["PV_Ground"].location = (0, 0, 0); s.render.resolution_x, s.render.resolution_y = w, h; cam = bpy.data.objects["PV_Cam"]; cam.data.type = "ORTHO"; cam.data.ortho_scale = STEP * n + .95; c = Vector(((n - 1) * STEP / 2 - .42, 0, .80)); d = Vector((.0, -1., .36)).normalized(); cam.location = c + d * 20; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); f = path + ".tmp%d.png" % i; s.render.filepath = f; bpy.ops.render.render(write_still=True)
        with Image.open(f) as im: strips.append((label, caps, im.convert("RGB")))
        os.remove(f)
        for o in obs: d_ = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(d_)
    bar, ft = round(w * .018), ImageFont.load_default(size=round(w * .0115)); out = Image.new("RGB", (w, sum(im.size[1] + bar for *_, im in strips) + bar), (24, 26, 27)); D = ImageDraw.Draw(out); y = 0; unit = w / (STEP * n + .95); x0 = w / 2 - ((n - 1) * STEP / 2 - .42) * unit
    for j, c in enumerate(strips[0][1]): D.text((x0 + j * STEP * unit, bar / 2), c, fill=(225, 225, 218), font=ft, anchor="mm")
    y = bar
    for label, _, im in strips: D.text((8, y + bar / 2), label, fill=(240, 205, 140), font=ft, anchor="lm"); out.paste(im, (0, y + bar)); y += im.size[1] + bar
    small(out).save(path, optimize=True)


def main(argv=None):
    global MOSS
    q = argparse.ArgumentParser(description=__doc__.split("\n")[0]); q.add_argument("--out", default=os.path.join(HERE, "previews")); q.add_argument("--only", default="wetness,wear,masks"); q.add_argument("--width", type=int, default=1600); q.add_argument("--samples", type=int, default=40); q.add_argument("--threads", type=int, default=2); a = q.parse_args(argv); os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(HERE, "library", "materials.json"), encoding="utf-8") as f: index = {m["name"][5:]: m for m in json.load(f)["materials"]}
    MOSS = index["Moss"]["textures"]["BC"]["file"]; bpy.ops.wm.read_factory_settings(use_empty=True); me = shape(); K.setup_render(a.width, 400, a.samples, a.threads); base = dict(UseHeight=76., UseRange=20., DripTop=TOP, DripLength=70., SunDirection=(.667, -.592, .452))
    def one(row, st): name = row[0]; t = index[name]["tint"]; p = W.params(index[name]["shader_class"], **{**base, **st}); p.update(dict(Tint=tuple(t["multiply_linear_rgb"]), TintOnlyPaint=float(t["only_painted_area"])) if t else {}); p["MetallicFromORM"] = float(index[name]["metallic_from_orm"]); return name, index[name], p, None
    calm = dict(GrimeAmount=.45, MossAmount=.5)
    for part, M in (("1", MATERIALS[:4]), ("2", MATERIALS[4:])):
        for what, states, more in (("wetness", WET, calm), ("wear", WEAR, {})):
            if what in a.only: rows_picture(os.path.join(a.out, "%s_%s.png" % (what, part)), me, [(l, [one(m, {**more, **s}) for m in M], [m[1] for m in M]) for l, s in states], a)
    if "masks" in a.only: bpy.context.scene.view_settings.view_transform = "Standard"; bpy.context.scene.view_settings.look = "None"; bpy.context.scene.view_settings.exposure = 0.; rows_picture(os.path.join(a.out, "masks.png"), me, [("the masks alone: white = full effect", [(k, index["LimestoneTooled"], W.params("stone", **{**base, **s}), k) for k, s, _ in SHOWN], [c for *_, c in SHOWN])], a, True)


if __name__ == "__main__": main()
