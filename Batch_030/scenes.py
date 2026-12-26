#!/usr/bin/env python3
"""Assembly pictures of Batch_030.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The trees come from source/Batch_030.blend. Ground, water, walls and paving are stand-ins made for the picture; the grass between the trees is from Batch_007 and is left out
if that .blend is not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
from tree_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_030.blend"); GRASS = os.path.join(HERE, "..", "Batch_007", "source", "Batch_007.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK")
def mat(name, c0, c1, scale, rough=.95, bump=.4):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; p = next(n for n in T.nodes if n.type == "BSDF_PRINCIPLED"); c = T.nodes.new("ShaderNodeTexCoord"); t = T.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 8.; r = T.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .38, .62; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*c0, 1), (*c1, 1); u = T.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; L = T.links
    L.new(c.outputs["Object"], t.inputs["Vector"]); L.new(t.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs["Base Color"]); L.new(t.outputs[0], u.inputs["Height"]); L.new(u.outputs["Normal"], p.inputs["Normal"]); p.inputs["Roughness"].default_value = rough; return m
def start(w=1280, h=720, samples=16, threads=2):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    if os.path.exists(GRASS):
        with bpy.data.libraries.load(GRASS, link=False) as (a, b): b.meshes = [n for n in a.meshes if any(k in n for k in ("0181_CoastalGrass", "0183_DryGrassTuft", "0185_WoodlandFern", "0182_RiverGrass", "0186_ReedCluster", "0194_PurpleHill", "0193_Cream")) and not n.startswith("UCX")]
        for m in b.meshes: ME["g" + m.name.split("-")[1][:4]] = m
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name[5:9]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 6, threads) if QUICK else (w, h, samples, threads))); s = bpy.context.scene; s.view_settings.exposure = .35; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    ME["earth"] = mat("SceneEarth", (.045, .052, .022), (.105, .100, .050), 1.6); ME["path"] = mat("ScenePath", (.16, .125, .085), (.24, .195, .14), 2.4); ME["wall"] = mat("SceneWall", (.36, .30, .23), (.47, .40, .31), 3., .9, .25); ME["pave"] = mat("ScenePave", (.17, .16, .145), (.27, .25, .22), 2., .8, .2); ME["water"] = mat("SceneWater", (.020, .034, .036), (.024, .040, .042), 1.3, .07, .05)
def obj(name, me): o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def ground(fn, x0, x1, y0, y1, step=.8, m="earth"):
    xs, ys = np.arange(x0, x1 + step, step), np.arange(y0, y1 + step, step); U, W = np.meshgrid(xs, ys, indexing="ij"); V = np.stack([U, W, fn(U, W)], -1).reshape(-1, 3); I = np.arange(U.size).reshape(U.shape); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); me = bpy.data.meshes.new("SceneGround"); me.from_pydata(V.tolist(), [], F.tolist()); me.materials.append(ME[m]); me.polygons.foreach_set("use_smooth", [True] * len(F)); return obj("SceneGround", me)
def slab(x0, x1, y0, y1, z0, z1, m): P = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; me = bpy.data.meshes.new("SceneBox"); me.from_pydata(P, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (1, 5, 7, 3), (0, 2, 6, 4)]); me.materials.append(ME[m]); return obj("SceneBox", me)
def put(k, x, y, z=0., yaw=0., s=1.): o = obj("S_" + k, ME[k]); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Scale(s, 4); return o
def scatter(keys, n, box, fn, seed, keep=lambda x, y: True, s=(.8, 1.4)):
    g = np.random.default_rng(seed); keys = [k for k in keys if k in ME]
    for _ in range(n if keys else 0):
        x, y = g.uniform(box[0], box[1]), g.uniform(box[2], box[3])
        if keep(x, y): put(keys[g.integers(len(keys))], x, y, float(fn(x, y)) - .02, g.uniform(0, 360), g.uniform(*s))
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 900; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
hill = lambda k, A_=.35: (lambda x, y: A_ * np.sin(np.asarray(x) * .23 + k) * np.cos(np.asarray(y) * .19 + k * 2) + .10 * np.sin(np.asarray(x) * .9 + k) * np.sin(np.asarray(y) * 1.1))

def coast():
    f0 = hill(1.); f = lambda x, y: f0(x, y) + np.where(np.asarray(y) > 9, -(np.asarray(y) - 9) * .55, 0) + np.clip(np.asarray(x) * .02, -1, 1); start(); ground(f, -60, 60, -20, 34, .8); slab(-400, 400, 20, 900, -7.2, -7.0, "water")
    for k, x, y, r in (("1161", -7.5, 5.0, 8), ("1164", 7.5, 7.2, -10), ("0661", -1.2, 3.4, -4), ("0661", 1.6, 1.9, 12), ("0664", 3.6, 5.4, 40), ("0664", 12.5, 3.8, 200), ("0661", 11.0, 1.5, 5), ("1172", 4.8, 1.0, 60), ("0672", 2.4, -.4, 0), ("0672", 6.6, -.6, 90)): put(k, x, y, float(f(x, y)) - .05, r)
    scatter(("g0181", "g0183", "g0181", "g0194"), 420, (-14, 18, -7, 9.5), f, 5); shot("coast", (3.0, -11.5, 2.3), (1.6, 6, 2.4), 28, (.2, .2, float(f(.2, .2))))
def orchard():
    f = hill(2., .08); start(); ground(f, -40, 40, -14, 40, .8); slab(-9, 9, 9.0, 9.5, -.3, 2.7, "wall"); slab(-9.1, 9.1, 8.92, 9.58, 2.7, 2.82, "pave"); slab(-.9, .9, -14, 9, -.4, .10, "path")
    for x in (-6.4, -2.6, 2.6, 6.4): put("0666", x, 8.55, .06)
    for k, x, y, r in (("1166", -5.6, 3.2, 20), ("1166", 6.0, 1.2, 160), ("1163", 6.4, 5.6, 0), ("0663", 2.1, 4.8, 0)): put(k, x, y, 0, r)
    for i in range(5): put("0680", 1.15, -4 + i * 2, .02, 90); put("0680", -1.15, -4 + i * 2, .02, 90) if i > 0 else None
    for i in range(3): put("1180", -11 , -2 + 2 * i, 0, 90)
    scatter(("g0181", "g0193"), 260, (-10, 11, -6, 8.4), f, 6, lambda x, y: abs(x) > 1.6); shot("orchard", (.3, -9.0, 2.0), (.2, 6, 1.9), 28, (.3, 2.6, .10))
def street():
    start(); slab(-40, 40, -60, 60, -.4, 0, "pave"); slab(-40, -5.2, -30, 24, 0, 5.6, "wall"); slab(5.4, 40, -30, 24, 0, 6.2, "wall"); slab(-14, 14, 34, 40, 0, 7, "wall")
    for i in range(6): put("0667", -3.4, -5 + i * 5, 0, i * 77); put("0667", 3.6, -3 + i * 5, 0, i * 50 + 30)
    put("1167", 0, 27, 0, 30); shot("street", (.6, -11.5, 1.75), (-.2, 14, 2.5), 32, (1.2, -.5, 0))
def river():
    f0 = hill(4., .15); f = lambda x, y: f0(x, y) - 1.6 * core.sstep(.5, -2.6, np.asarray(y) - .5 * np.sin(np.asarray(x) * .3)) + 1.9 * core.sstep(-9., -13., np.asarray(y)) * 0; start(); ground(f, -50, 50, -22, 50, .6); slab(-60, 60, -40, 5, -1.2, -.42, "water")
    for k, x, y, r, z in (("1170", -4.8, 4.0, 0, 0), ("0670", 3.0, 3.0, 40, 0), ("0670", 6.4, 5.6, 140, 0), ("1171", 10.4, 3.2, 0, 0), ("0671", .6, 1.0, 0, 0), ("0671", 1.9, .9, 100, 0), ("0671", -9.0, 1.0, 200, 0), ("0677", 6.4, 1.1, 0, .1), ("1179", 13.5, 9.5, 0, 0), ("0679", -.5, 9, 0, 0), ("0679", 9, 11, 90, 0)): put(k, x, y, float(f(x, y)) + z, r)
    scatter(("g0186",), 34, (-13, 15, -.95, -.35), lambda x, y: -.42, 7, lambda x, y: abs(x - 2.5) > 2.2); scatter(("g0182", "g0181"), 60, (-13, 15, -.2, 1.0), f, 17); scatter(("g0181", "g0193"), 240, (-13, 15, 1.4, 9), f, 8); shot("river", (2.0, -9.5, 1.5), (1.4, 5, 2.4), 28, (-.8, 3.0, float(f(-.8, 3.))))
def wood():
    f = hill(6., .30); start(); ground(f, -50, 50, -16, 70, .7); g = np.random.default_rng(4)
    for k, x, y, r in (("1176", .5, 5.0, 8), ("1178", -4.2, 1.6, 0), ("0676", 3.6, .8, 24), ("1165", -7.5, 9.5, 0), ("1165", 6.8, 13, 70), ("0665", -2.6, 9.4, 0), ("0665", 9.0, 7.2, 40), ("1173", 2.0, 11.5, 0), ("0673", -9.5, 4.6, 30), ("0673", 8.4, 3.4, 0), ("1169", -14, 17, 0), ("0669", -6.6, 5.2, -20), ("0678", 6.0, 1.9, 0), ("0665", -5.0, 14, 90), ("1173", -10, 19, 100), ("1165", 1.0, 21, 200), ("1165", 13, 19, 20), ("0673", 11.5, 10, 160)): put(k, x, y, float(f(x, y)) - .04, r)
    scatter(("g0185", "g0185", "g0181"), 230, (-12, 13, -4, 12), f, 9); shot("wood", (.6, -8.2, 1.75), (-.2, 6, 2.5), 28, (.9, 1.6, float(f(.9, 1.6))))
def meeting():
    f = hill(8., .10); start(); ground(f, -60, 60, -30, 60, 1.); slab(-60, 60, -30, -6.4, -.3, .06, "path"); put("1168", 0, 4, -.03, 20); put("1162", -17, 22, -.05, 0); put("0662", 14, 14, 0, 0); put("0662", 19, 11, 0, 80); put("0668", 11, 1.5, 0, 0); put("1174", 21, 24, 0, 0)
    for i in range(9): put("1180", -9 + 2 * i, 31, 0, 0)
    scatter(("g0181", "g0183", "g0193", "g0194"), 420, (-15, 18, -5.2, 13), f, 11, lambda x, y: x * x + (y - 4) ** 2 > 9); shot("meeting", (-1.0, -14.5, 1.9), (.8, 6, 2.6), 28, (2.7, .9, .05))
SCENES = dict(coast=coast, orchard=orchard, street=street, river=river, wood=wood, meeting=meeting)
if __name__ == "__main__":
    for n in PICK or SCENES: SCENES[n]()
