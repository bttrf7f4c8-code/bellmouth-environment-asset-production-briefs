#!/usr/bin/env python3
"""Pictures of a finished layout:   python tools/placement/layout_view.py <layout folder> [--only camera] [--size 1280x720] [--samples 16]

Cameras, water and stand-in ground come from "view" in layout.json:
  {"water": -1.6, "ground": [{"points": [[x, y], ...], "z": 0, "kind": "paving"}], "cameras": [{"name": "quay", "eye": [..], "look": [..], "lens": 28, "shift": -0.1, "figure": [..], "hide": ["ceiling"], "hide_ids": [12, 13], "exposure": 0}],
"lamps": [{"at": [x, y, z], "watt": 35, "colour": [1, .68, .38], "size": .09, "ball": false}], "haze": {"start": 30, "depth": 1500, "colour": [.62, .53, .47]},
"sky": {"image": "../../textures/T_BM_SkyTwilight_BC.png", "sun": [azimuth, elevation]}, "swell": .25, "water_colour": [r, g, b], "water_clear": {"ripple": [1.2, 5, .012], "tint": [.42, .40, .22], "depth": 1}, "tint": [{"asset": "0301_Name", "material": "M_BM_X", "rgb": [1.2, 1, .8]}]}
sky: equirectangular panorama with the sun in the middle, turned so that it stands at the azimuth (degrees, 0 = +X, 90 = +Y); the sun lamp goes to the same place. swell: long waves in metres. lamps: the light itself is not seen by the camera, only its glow; "ball": true shows it as a ball. "reflect": false keeps it out of mirrors and water. tint: "light" = share of the emission that stays (instead of rgb). water_clear: shallow water through which the bed shows, see through(). water_gloss: share of the mirror on open sea, see water(). far: how far land and sea reach (900 m); from high up the sea needs 10 km or more, or it ends below the horizon. water_colour, tint: linear colours; tint multiplies the base colour of one material on one piece, "water" = {"swell", "colour", "clear"} instead of rgb gives the sheet of a pool the clear stand-in water; a stand-in for a material instance in Unreal.
kind: paving, earth, grass, meadow, field (darker long grass), turf, forest, mud, floor, bed, or the name of a batch material such as M_BM_GrassSoil. Pieces of the batch "generated" come from the folder of the layout. hide: groups that are left out of this picture (cutaways). Meshes come from the .blend of their batch if it is there, else from the FBX (then without textures). Water, ground, haze (distance at which everything has turned into the colour; the sky stays) and sky are stand-ins for the picture only.
Rendered in Blender, not in Unreal. Needs bpy."""
import argparse, glob, json, math, os, sys
import bpy
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path[:0] = [HERE, os.path.join(ROOT, "shared")]; sys.dont_write_bytecode = True
import orra_core as core, orra_place as O
KIND = dict(paving=((.20, .18, .15), (.30, .27, .22), 1.4), earth=((.055, .045, .030), (.115, .090, .060), 1.1), grass=((.040, .052, .020), (.095, .100, .045), 1.5), floor=((.17, .11, .065), (.23, .155, .095), .8), bed=((.030, .035, .028), (.06, .065, .05), .7), mud=((.028, .024, .017), (.060, .050, .036), .8), forest=((.026, .022, .013), (.072, .058, .034), 1.3), turf=((.034, .046, .016), (.098, .098, .040), .16), meadow=((.040, .072, .018), (.125, .155, .042), .35), field=((.024, .040, .011), (.066, .084, .026), .55))

REAL = dict(paving=("M_BM_FlagstonePathLarge", 4.), grass=("M_BM_GrassSoil", 2.), earth=("M_BM_EarthPacked", 2.), mud=("M_BM_SiltDark", 1.), M_BM_SiltDark=("M_BM_SiltDark", 1.))          # surfaces of the batches for the stand-in ground: name, metres per tile

def mat(name, c0, c1, scale, rough=.92, bump=.25):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == "BSDF_PRINCIPLED"); g, t, r, u = N.new("ShaderNodeNewGeometry"), N.new("ShaderNodeTexNoise"), N.new("ShaderNodeValToRGB"), N.new("ShaderNodeBump"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 8
    r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .36, .66; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*c0, 1), (*c1, 1); u.inputs["Strength"].default_value = bump; u.inputs["Distance"].default_value = .03; b.inputs["Roughness"].default_value = rough
    L.new(g.outputs["Position"], t.inputs["Vector"]); L.new(t.outputs["Fac"], r.inputs["Fac"]); L.new(r.outputs["Color"], b.inputs["Base Color"]); L.new(t.outputs["Fac"], u.inputs["Height"]); L.new(u.outputs["Normal"], b.inputs["Normal"]); return m


def water(swell=0., colour=None, clear=None, gloss=None):
    """Stand-in water; swell = height of long waves in metres (open sea), colour = its own colour (R, G, B, linear), clear = see through() for shallow clear water, gloss = share of the mirror (0 to 1): waves on the open sea mirror much less of the low sky than a flat sheet does, so a far sea needs about .3."""
    c = colour or (.013, .027, .029); m = mat("ViewWater", tuple(.8 * x for x in c), tuple(1.2 * x for x in c), .9, .09, .35)
    if swell:
        N, L = m.node_tree.nodes, m.node_tree.links; g = N.new("ShaderNodeNewGeometry"); u = next(n for n in N if n.type == "BUMP"); last = None
        for sc, h in ((.035, 1.), (.16, .35), (.6, .12)):
            t, b = N.new("ShaderNodeTexNoise"), N.new("ShaderNodeBump"); t.inputs["Scale"].default_value = sc; t.inputs["Detail"].default_value = 4; b.inputs["Strength"].default_value = 1.; b.inputs["Distance"].default_value = swell * h; L.new(g.outputs["Position"], t.inputs["Vector"]); L.new(t.outputs["Fac"], b.inputs["Height"])
            if last: L.new(last.outputs["Normal"], b.inputs["Normal"])
            last = b
        L.new(last.outputs["Normal"], u.inputs["Normal"])
    if gloss is not None:
        N, L = m.node_tree.nodes, m.node_tree.links; out, b = (next(n for n in N if n.type == t) for t in ("OUTPUT_MATERIAL", "BSDF_PRINCIPLED")); d, x = N.new("ShaderNodeBsdfDiffuse"), N.new("ShaderNodeMixShader"); d.inputs["Color"].default_value = (*c, 1); x.inputs[0].default_value = gloss; L.new(d.outputs[0], x.inputs[1]); L.new(b.outputs[0], x.inputs[2]); L.new(x.outputs[0], out.inputs[0])
    return through(m, clear) if clear else m


def through(m, q):
    """Makes the water clear: a mirror by the angle, below it the bed, darker and more coloured with depth. q: ripple = [waves per metre along X, along Y, height in metres], tint = colour that is left after one metre, depth = metres after which a third of the light is left, glow = light (R, G, B) that the water scatters back per metre, the stand-in for the scattering of a Single Layer Water material."""
    N, L = m.node_tree.nodes, m.node_tree.links; out = next(n for n in N if n.type == "OUTPUT_MATERIAL"); u = next(n for n in N if n.type == "BUMP" and n.outputs[0].links and n.outputs[0].links[0].to_node.type == "BSDF_PRINCIPLED"); nrm = u.outputs["Normal"]
    if q.get("ripple"):
        a, b, h = q["ripple"]; g = N.new("ShaderNodeNewGeometry"); prev = u.inputs["Normal"].links[0].from_socket if u.inputs["Normal"].links else None
        for k, s in ((1., 1.), (2.7, .35)):
            v, t, e = N.new("ShaderNodeVectorMath"), N.new("ShaderNodeTexNoise"), N.new("ShaderNodeBump"); v.operation = "MULTIPLY"; v.inputs[1].default_value = (a * k, b * k, 1.); t.inputs["Scale"].default_value = 1.; t.inputs["Detail"].default_value = 2.; t.inputs["Distortion"].default_value = .6; e.inputs["Strength"].default_value = 1.; e.inputs["Distance"].default_value = h * s; L.new(g.outputs["Position"], v.inputs[0]); L.new(v.outputs[0], t.inputs["Vector"]); L.new(t.outputs["Fac"], e.inputs["Height"])
            if prev: L.new(prev, e.inputs["Normal"])
            prev = e.outputs["Normal"]
        nrm = prev
    f, g, c, x, v = N.new("ShaderNodeFresnel"), N.new("ShaderNodeBsdfGlossy"), N.new("ShaderNodeBsdfTransparent"), N.new("ShaderNodeMixShader"), N.new("ShaderNodeVolumeAbsorption"); f.inputs["IOR"].default_value = 1.33; g.inputs["Roughness"].default_value = .03; v.inputs["Color"].default_value = (*q.get("tint", (.42, .40, .22)), 1); v.inputs["Density"].default_value = 1. / q.get("depth", 1.)
    L.new(nrm, f.inputs["Normal"]); L.new(nrm, g.inputs["Normal"]); L.new(f.outputs[0], x.inputs[0]); L.new(c.outputs[0], x.inputs[1]); L.new(g.outputs[0], x.inputs[2]); L.new(x.outputs[0], out.inputs[0]); 
    if q.get("glow"):                                                               # light that the water itself scatters back, per metre of the way through it
        e, k = N.new("ShaderNodeEmission"), N.new("ShaderNodeAddShader"); e.inputs[0].default_value = (*q["glow"], 1); e.inputs[1].default_value = 1.; L.new(v.outputs[0], k.inputs[0]); L.new(e.outputs[0], k.inputs[1]); L.new(k.outputs[0], out.inputs[1])
    else: L.new(v.outputs[0], out.inputs[1])
    return m


def sward(m, straw, amount):
    """Short grown turf for the stand-in ground: blades as fine grain in colour and relief, straw-coloured and bare patches between them."""
    N, L = m.node_tree.nodes, m.node_tree.links; b = next(n for n in N if n.type == "BSDF_PRINCIPLED"); src, nor = b.inputs["Base Color"].links[0].from_socket, b.inputs["Normal"].links[0].from_socket; g = N.new("ShaderNodeNewGeometry"); fac = []
    for scale, detail, lo, hi, a, c in ((42., 6., .34, .68, .45, 1.55), (.75, 5., .47, .66, 0., amount)):
        t, r = N.new("ShaderNodeTexNoise"), N.new("ShaderNodeMapRange"); t.inputs["Scale"].default_value, t.inputs["Detail"].default_value, t.inputs["Roughness"].default_value = scale, detail, .68; [setattr(r.inputs[i], "default_value", v) for i, v in zip((1, 2, 3, 4), (lo, hi, a, c))]; L.new(g.outputs["Position"], t.inputs["Vector"]); L.new(t.outputs["Fac"], r.inputs[0]); fac.append((t, r))
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[7].default_value = (*straw, 1); L.new(fac[1][1].outputs[0], mx.inputs[0]); L.new(src, mx.inputs[6]); sc = N.new("ShaderNodeVectorMath"); sc.operation = "SCALE"; L.new(mx.outputs[2], sc.inputs[0]); L.new(fac[0][1].outputs[0], sc.inputs[3]); L.new(sc.outputs[0], b.inputs["Base Color"])
    u = N.new("ShaderNodeBump"); u.inputs["Strength"].default_value, u.inputs["Distance"].default_value = .9, .045; L.new(fac[0][0].outputs["Fac"], u.inputs["Height"]); L.new(nor, u.inputs["Normal"]); L.new(u.outputs["Normal"], b.inputs["Normal"])


def ground(kind):
    """Material of a kind of ground and the metres of one tile."""
    n, tile = REAL.get(kind, (kind, 2.)); m = textured(n) if n.startswith("M_BM_") else None
    if m is None:
        m = mat("View_" + kind, *KIND.get(kind, KIND["earth"]))
        if kind in ("meadow", "field", "turf", "forest"): next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Specular IOR Level"].default_value = 0.          # blades shade each other: a meadow has no gloss, not even against a low sun
        if kind in ("meadow", "turf"): sward(m, (.150, .118, .052), .55)
    return m, tile


def flat(points, z, m, tile=2.):
    me = bpy.data.meshes.new("ViewGround"); n = len(points); a = sum(points[i][0] * points[(i + 1) % n][1] - points[(i + 1) % n][0] * points[i][1] for i in range(n)); P = points if a > 0 else points[::-1]; me.from_pydata([(x, y, z) for x, y in P], [], [tuple(range(n))]); me.materials.append(m); me.uv_layers.new(name="UVMap").data.foreach_set("uv", [c / tile for x, y in P for c in (x, y)]); me.color_attributes.new("Col", "FLOAT_COLOR", "CORNER").data.foreach_set("color", [0., .12, .3, .5] * n); o = bpy.data.objects.new("ViewGround", me); bpy.context.scene.collection.objects.link(o)


def haze(s, q):
    """Air between the camera and far things: every surface turns towards one colour by distance, 1 - e^-3d at the given depth, also in the mirror image on water; the sky keeps its own colour.
    It sits in the materials, so that glass, leaves and smoke with a soft edge keep their edge."""
    s.cycles.transparent_max_bounces = 64
    for m in [m for m in bpy.data.materials if m.node_tree]:
        N, K = m.node_tree.nodes, m.node_tree.links; out = next((n for n in N if n.type == "OUTPUT_MATERIAL" and n.is_active_output), None)
        if out is None or not out.inputs[0].links: continue
        def f(op, a, b=None, clamp=False):
            n = N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
            for i, x in enumerate((a, b)):
                if x is not None: K.new(x, n.inputs[i]) if hasattr(x, "links") else setattr(n.inputs[i], "default_value", x)
            return n.outputs[0]
        src, cam, ray = out.inputs[0].links[0].from_socket, N.new("ShaderNodeCameraData"), N.new("ShaderNodeLightPath"); far = f("MAXIMUM", f("SUBTRACT", cam.outputs["View Distance"], float(q.get("start", 0))), 0.)
        k = f("MULTIPLY", f("SUBTRACT", 1., f("EXPONENT", f("MULTIPLY", far, -3. / q["depth"]))), f("ADD", ray.outputs["Is Camera Ray"], ray.outputs["Is Glossy Ray"], True)); air = N.new("ShaderNodeEmission"); air.inputs[0].default_value = (*q["colour"], 1); mix = N.new("ShaderNodeMixShader"); K.new(k, mix.inputs[0]); K.new(src, mix.inputs[1]); K.new(air.outputs[0], mix.inputs[2]); top = mix.outputs[0]
        if src.node.type == "MIX_SHADER" and src.node.inputs[1].links and src.node.inputs[1].links[0].from_node.type == "BSDF_TRANSPARENT":          # cut-out leaves and tree pictures: air only where there is something, not on the holes
            cut = src.node; K.new(cut.inputs[2].links[0].from_socket, mix.inputs[1]); K.new(mix.outputs[0], cut.inputs[2]); continue
        b = src.node; a = b.inputs.get("Alpha") if b.type == "BSDF_PRINCIPLED" else None
        if a is not None and a.links:          # cut-outs and smoke: the air belongs to the visible part only
            w, t, c = a.links[0].from_socket, N.new("ShaderNodeBsdfTransparent"), N.new("ShaderNodeMixShader"); K.remove(a.links[0]); a.default_value = 1.; K.new(w, c.inputs[0]); K.new(t.outputs[0], c.inputs[1]); K.new(top, c.inputs[2]); top = c.outputs[0]
        K.new(top, out.inputs[0])

def around(box, far):
    """The stand-in sea: everything, or everything round a box that has its own water."""
    if not box: return [[(-far, -far), (far, -far), (far, far), (-far, far)]]
    a, b, c, d = box; return [[(-far, -far), (far, -far), (far, b), (-far, b)], [(-far, d), (far, d), (far, far), (-far, far)], [(-far, b), (a, b), (a, d), (-far, d)], [(c, b), (far, b), (far, d), (c, d)]]


def textured(name):
    """A material of the batches with its textures, by name: one that is already loaded, else out of the first batch that has it."""
    q = [m for m in bpy.data.materials if m.name.split(".")[0] == name and m.node_tree and any(n.type == "TEX_IMAGE" for n in m.node_tree.nodes)]
    if q: return q[0]
    for f in sorted(glob.glob(os.path.join(ROOT, "Batch_*", "source", "Batch_*.blend"))):
        with bpy.data.libraries.load(f, link=False) as (s, d): d.materials = [name] if name in s.materials else []
        if d.materials and d.materials[0]:
            for n in d.materials[0].node_tree.nodes:
                if n.type == "TEX_IMAGE" and n.image and not n.image.packed_file: t = os.path.basename(n.image.filepath.replace("\\", "/")); w = sorted(glob.glob(os.path.join(ROOT, "Batch_*", "textures", t))); n.image.filepath = w[0] if w else n.image.filepath
            return d.materials[0]
    return None


def meshes(R, folder):
    ME = {}; by = {}; [by.setdefault(r["batch"], set()).add(r["asset"]) for r in R]
    for b, names in sorted(by.items(), key=lambda q: (q[0] == "generated", q[0])):                       # generated pieces last: they borrow the materials of the batches
        f = os.path.join(ROOT, b, "source", b + ".blend")
        if os.path.exists(f):
            old = set(bpy.data.images)
            with bpy.data.libraries.load(f, link=False) as (s, d): d.objects = [n for n in s.objects if n in names]
            for i in set(bpy.data.images) - old:
                if i.packed_file: continue
                t = os.path.basename(i.filepath.replace("\\", "/")); w = [q for q in [os.path.join(ROOT, b, "textures", t)] + sorted(glob.glob(os.path.join(ROOT, "Batch_*", "textures", t))) if os.path.exists(q)]        # the same name has the same content in every batch
                if w: i.filepath = w[0]
                elif i.users: print("texture not found:", t)
            for o in d.objects: ME[o.name.split(".")[0]] = o.data
        for n in names - set(ME):
            old = set(bpy.data.objects); own = b == "generated"; bpy.ops.import_scene.fbx(filepath=os.path.join(folder, "generated", n + ".fbx") if own else os.path.join(ROOT, b, "meshes", n + ".fbx"), colors_type="LINEAR")
            for o in set(bpy.data.objects) - old:
                if o.type == "MESH" and not o.name.startswith("UCX"):
                    o.data.transform(o.matrix_world); ME[n] = o.data
                    for i, m in enumerate(o.data.materials if own else []): o.data.materials[i] = textured(m.name.split(".")[0]) or m
                bpy.data.objects.remove(o)
    return ME


def sky(s, q, folder):
    """Sky panorama (equirectangular, sun in the middle of the picture) and the sun lamp in the same place: image, sun = [azimuth, elevation] in degrees, strength, energy, fill (light of the sky on matt surfaces; without it the same as strength), fill_tint (colour multiplier of that light only), tint (multiplies the colours of the panorama, less and less towards the bright sun)."""
    az, el = (math.radians(v) for v in q.get("sun", (-41.6, 9.))); nt = s.world.node_tree; N, L = nt.nodes, nt.links; e = N.new("ShaderNodeTexEnvironment"); e.image = bpy.data.images.load(os.path.normpath(os.path.join(folder, q["image"]))); c, m, b = N.new("ShaderNodeTexCoord"), N.new("ShaderNodeMapping"), next(n for n in N if n.type == "BACKGROUND")
    m.inputs["Scale"].default_value = (1, -1, 1); m.inputs["Rotation"].default_value = (0, 0, az); L.new(c.outputs["Generated"], m.inputs["Vector"]); L.new(m.outputs["Vector"], e.inputs["Vector"]); L.new(e.outputs["Color"], b.inputs["Color"]); b.inputs["Strength"].default_value = q.get("strength", 1.)
    if q.get("tint"): tm = N.new("ShaderNodeMix"); tm.data_type, tm.blend_type = "RGBA", "MULTIPLY"; tm.inputs[0].default_value = 1.; tm.inputs[7].default_value = (*q["tint"], 1); L.new(e.outputs["Color"], tm.inputs[6]); L.new(tm.outputs[2], b.inputs["Color"]); bw, mr = N.new("ShaderNodeRGBToBW"), N.new("ShaderNodeMapRange"); L.new(e.outputs["Color"], bw.inputs[0]); L.new(bw.outputs[0], mr.inputs["Value"]); mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value, mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = .45, .85, 1., 0.; L.new(mr.outputs[0], tm.inputs[0])      # e.g. a bluer hour with the same clouds; the sun keeps its own colour
    if q.get("fill"):                                                                        # light of the sky on matt surfaces, apart from the brightness of the sky in the picture and in mirrors
        lp, mx = N.new("ShaderNodeLightPath"), N.new("ShaderNodeMix"); mx.data_type = "FLOAT"; mx.inputs[2].default_value, mx.inputs[3].default_value = q.get("strength", 1.), q["fill"]; L.new(lp.outputs["Is Diffuse Ray"], mx.inputs[0]); L.new(mx.outputs[0], b.inputs["Strength"])
        if q.get("fill_tint"): fm = N.new("ShaderNodeMix"); fm.data_type, fm.blend_type = "RGBA", "MULTIPLY"; fm.inputs[7].default_value = (*q["fill_tint"], 1); L.new(lp.outputs["Is Diffuse Ray"], fm.inputs[0]); L.new(b.inputs["Color"].links[0].from_socket, fm.inputs[6]); L.new(fm.outputs[2], b.inputs["Color"])
    o = bpy.data.objects["PV_Sun"]; o.rotation_euler = Vector((-math.cos(el) * math.cos(az), -math.cos(el) * math.sin(az), -math.sin(el))).to_track_quat("-Z", "Y").to_euler(); o.data.energy = q.get("energy", 6.); o.data.color = q.get("colour", (1., .60, .32)); o.data.angle = math.radians(1.2)


def daylight_glass():
    """Window glass that lets the sun through: the renderer has no caustics, so clear glass would throw the shadow of a wall."""
    for m in bpy.data.materials:
        if not m.node_tree: continue
        N, L = m.node_tree.nodes, m.node_tree.links; b = next((n for n in N if n.type == "BSDF_PRINCIPLED"), None); out = next((n for n in N if n.type == "OUTPUT_MATERIAL"), None)
        if b is None or out is None or not ("Glass" in m.name or b.inputs["Transmission Weight"].default_value > .3) or not out.inputs["Surface"].links: continue
        t, p, x = N.new("ShaderNodeBsdfTransparent"), N.new("ShaderNodeLightPath"), N.new("ShaderNodeMixShader"); t.inputs[0].default_value = (.82, .84, .80, 1); L.new(p.outputs["Is Shadow Ray"], x.inputs[0]); L.new(out.inputs["Surface"].links[0].from_socket, x.inputs[1]); L.new(t.outputs[0], x.inputs[2]); L.new(x.outputs[0], out.inputs["Surface"])


def tint(ME, t):
    """Stand-in for a material instance: colour multiplier on one material of the pieces whose name contains `asset`."""
    for name, me in ME.items():
        if t["asset"] not in name: continue
        for k, m in enumerate(me.materials):
            if m is None or m.name.split(".")[0] != t["material"]: continue
            if t.get("water") is not None: me.materials[k] = water(t["water"].get("swell", 0.), t["water"].get("colour"), t["water"].get("clear")); continue      # the sheet of a pool takes the stand-in water
            m = m.copy(); me.materials[k] = m; N, L = m.node_tree.nodes, m.node_tree.links
            for x in [x for x in N if x.type == "VALTORGB" and t["material"].startswith("M_BM_Water")]:      # water has no colour map: its depth ramp takes the colour, more with depth; "scatter" = light coming back out of deep water
                for e in x.color_ramp.elements: e.color = [c * r ** min(1., e.position * 1.6) for c, r in zip(e.color[:3], t["rgb"])] + [1.]
                if not t.get("scatter"): continue
                tr = next(l.to_node for l in x.outputs[0].links if l.to_node.type == "BSDF_TRANSPARENT"); to = [l.to_socket for l in tr.outputs[0].links]; d, x2, f = N.new("ShaderNodeBsdfDiffuse"), N.new("ShaderNodeMixShader"), N.new("ShaderNodeMath"); f.operation = "MULTIPLY"; f.inputs[1].default_value = t.get("amount", .5); L.new(x.inputs[0].links[0].from_socket, f.inputs[0]); d.inputs[0].default_value = (*t["scatter"], 1.)
                L.new(f.outputs[0], x2.inputs[0]); L.new(tr.outputs[0], x2.inputs[1]); L.new(d.outputs[0], x2.inputs[2]); [L.new(x2.outputs[0], q) for q in to]
            if "light" in t:                                                             # share of the glow that stays: a lamp-lit window seen against a lit sky
                for x in [x for x in N if x.type == "BSDF_PRINCIPLED"]: x.inputs["Emission Strength"].default_value *= t["light"]
                if "rgb" not in t: continue
            if "shine" in t:                                                             # share of the gloss that stays: dark paint in a low sun shows little else
                for x in [x for x in N if x.type == "BSDF_PRINCIPLED"]: x.inputs["Specular IOR Level"].default_value *= t["shine"]
            if t.get("clear"):                                                           # glass with less haze in it: share of the light that goes straight through
                o_ = next(x for x in N if x.type == "OUTPUT_MATERIAL"); tr, x2 = N.new("ShaderNodeBsdfTransparent"), N.new("ShaderNodeMixShader"); tr.inputs[0].default_value = (.93, .96, .94, 1); x2.inputs[0].default_value = t["clear"]; L.new(o_.inputs["Surface"].links[0].from_socket, x2.inputs[1]); L.new(tr.outputs[0], x2.inputs[2]); L.new(x2.outputs[0], o_.inputs["Surface"])
            for x in [x for x in N if x.type == "TEX_IMAGE" and x.image and "_BC" in x.image.name]:
                to = [l.to_socket for l in x.outputs[0].links]; q = N.new("ShaderNodeMix"); q.data_type = "RGBA"; q.blend_type = "MULTIPLY"; q.inputs[0].default_value = 1.; q.inputs[7].default_value = (*t["rgb"], 1)
                for d in to: L.new(q.outputs[2], d)
                L.new(x.outputs[0], q.inputs[6])


def paint(q, folder, i):
    """A flat picture with clear parts (sign, notice): image, at = its middle, yaw, size in metres; it faces -Y before turning."""
    w, h = q["size"][0] / 2, q["size"][1] / 2; me = bpy.data.meshes.new("Paint%d" % i); me.from_pydata([(-w, 0, -h), (w, 0, -h), (w, 0, h), (-w, 0, h)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(name="UV0"); [setattr(uv.data[k], "uv", c) for k, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)])]
    m = bpy.data.materials.new(me.name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.normpath(os.path.join(folder, q["image"]))); t.extension = "EXTEND"; b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = .55; L.new(t.outputs["Color"], b.inputs["Base Color"]); L.new(t.outputs["Alpha"], b.inputs["Alpha"]); me.materials.append(m)
    o = bpy.data.objects.new(me.name, me); o.location = q["at"]; o.rotation_euler = (0, 0, math.radians(q.get("yaw", 0.))); bpy.context.scene.collection.objects.link(o)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("folder"); p.add_argument("--only"); p.add_argument("--size", default="1280x720"); p.add_argument("--samples", type=int, default=16); p.add_argument("--threads", type=int, default=2); p.add_argument("--exposure", type=float, default=.35); a = p.parse_args()
    D = json.load(open(os.path.join(a.folder, "layout.json"), encoding="utf-8")); V = D.get("view", {}); bpy.ops.wm.read_factory_settings(use_empty=True); ME = meshes(D["placements"], a.folder); w, h = (int(v) for v in a.size.split("x")); core.setup_render(w, h, a.samples, a.threads); s = bpy.context.scene; s.view_settings.exposure = a.exposure
    for n in ("PV_Ground", "PV_Cube1m"): bpy.data.objects[n].hide_render = True
    G = []
    for r in D["placements"]:
        o = bpy.data.objects.new("P%04d" % r["id"], ME[r["asset"]]); s.collection.objects.link(o); G.append((r["group"], o)); o.matrix_world = Matrix.Translation((r["x_m"], r["y_m"], r["z_m"])) @ Matrix.Rotation(math.radians(r["yaw_deg"]), 4, "Z") @ Matrix.Rotation(-math.radians(r["pitch_deg"]), 4, "Y") @ Matrix.Rotation(math.radians(r["roll_deg"]), 4, "X") @ Matrix.Scale(r["scale"], 4)
    for t in V.get("tint", []): tint(ME, t)
    lo, hi = D["bounds_min_m"], D["bounds_max_m"]; K = {}; far = float(V.get("far", 900.))
    for g in V.get("ground", []): k = g.get("kind", "earth"); K[k] = K.get(k) or ground(k); flat(g["points"], g.get("z", 0.), *K[k])
    GV, GF, GK = O.ground_file(a.folder, V)
    if GV:
        me = bpy.data.meshes.new("ViewLand"); me.from_pydata(GV, [], GF); names = sorted(set(GK)); [K.setdefault(k, ground(k)) for k in names if k not in K]; [me.materials.append(K[k][0]) for k in names]; me.polygons.foreach_set("material_index", [names.index(k) for k in GK]); uv = me.uv_layers.new(name="UVMap"); co = [GV[i][:2] for f in GF for i in f]; uv.data.foreach_set("uv", [c / K[k][1] for f, k in zip(GF, GK) for i in f for c in GV[i][:2]]); vc = me.color_attributes.new("Col", "FLOAT_COLOR", "CORNER"); vc.data.foreach_set("color", [0., .12, .3, .5] * len(co)); me.polygons.foreach_set("use_smooth", [True] * len(GF)); s.collection.objects.link(bpy.data.objects.new("ViewLand", me))
    if len(ME) > 60: s.render.use_simplify = True; s.cycles.texture_limit_render = "512"          # many different pieces: smaller textures, or the memory runs out
    if V.get("water") is not None: sea = water(V.get("swell", 0.), V.get("water_colour"), V.get("water_clear"), V.get("water_gloss")); [flat(q, V["water"], sea) for q in around(V.get("water_box"), far)]; flat([(-far, -far), (far, -far), (far, far), (-far, far)], V["water"] - 2.4 if V.get("bed") is None else V["bed"], mat("View_bed", *KIND["bed"]))
    elif V.get("land", True): flat([(-far, -far), (far, -far), (far, far), (-far, far)], V["land_z"] if V.get("land_z") is not None else min([g.get("z", 0.) for g in V.get("ground", [])] or [0.]) - .02, mat("View_land", *KIND["grass"]))
    for i, q in enumerate(V.get("paint", [])): paint(q, a.folder, i)
    daylight_glass()
    if V.get("sky"): sky(s, V["sky"], a.folder)
    if V.get("haze"): haze(s, V["haze"])
    for i, q in enumerate(V.get("lamps", [])): l = bpy.data.lights.new("Lamp%d" % i, "POINT"); l.energy = q.get("watt", 35); l.color = q.get("colour", (1., .68, .38)); l.shadow_soft_size = q.get("size", .09); o = bpy.data.objects.new(l.name, l); o.location = q["at"]; o.visible_camera = o.visible_transmission = q.get("ball", False); o.visible_glossy = q.get("reflect", True); s.collection.objects.link(o); G.append((q.get("group", "light"), o))
    c, L = [(l + q) / 2 for l, q in zip(lo, hi)], max(hi[0] - lo[0], hi[1] - lo[1]); cams = V.get("cameras") or [dict(name="overview", eye=[c[0] - .75 * L, c[1] - 1.05 * L, .62 * L + 2], look=[c[0], c[1], 0], lens=32)]; cam, f = bpy.data.objects["PV_Cam"], bpy.data.objects["PV_Figure"]; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_start, cam.data.clip_end = .03, max(4000., 1.5 * far)
    for q in cams:
        if a.only and q["name"] != a.only: continue
        cam.location = q["eye"]; cam.data.lens = q.get("lens", 28); cam.data.shift_y = q.get("shift", 0.); cam.rotation_euler = (Vector(q["look"]) - Vector(q["eye"])).to_track_quat("-Z", "Y").to_euler(); f.hide_render = "figure" not in q; s.view_settings.exposure = a.exposure + q.get("exposure", 0.)
        if "figure" in q: f.location = q["figure"]
        gone = set(q.get("hide_ids", []))
        for g, o in G: o.hide_render = (o.type == "MESH" and int(o.name[1:].split('.')[0]) in gone) or any(g == h or g.startswith(h + " ") for h in q.get("hide", []))
        s.render.filepath = os.path.join(os.path.abspath(a.folder), "view_%s.png" % q["name"]); bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("picture", q["name"], flush=True)


if __name__ == "__main__": main()
