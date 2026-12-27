#!/usr/bin/env python3
"""Assembly pictures of Batch_052.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The trees come from source/Batch_052.blend. Ground, water, walls and paving are stand-ins made for the picture; the grass between the trees is from Batch_007 and the filler trees are from
Batch_030; both are left out if those .blend files are not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
from tree_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_052.blend"); GRASS = os.path.join(HERE, "..", "Batch_007", "source", "Batch_007.blend"); B30 = os.path.join(HERE, "..", "Batch_030", "source", "Batch_030.blend"); OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews"); ME = {}; QUICK = os.environ.get("ORRA_QUICK")
def mat(name, c0, c1, scale, rough=.95, bump=.4):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; p = next(n for n in T.nodes if n.type == "BSDF_PRINCIPLED"); c = T.nodes.new("ShaderNodeTexCoord"); t = T.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 8.; r = T.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .38, .62; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*c0, 1), (*c1, 1); u = T.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; L = T.links
    L.new(c.outputs["Object"], t.inputs["Vector"]); L.new(t.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs["Base Color"]); L.new(t.outputs[0], u.inputs["Height"]); L.new(u.outputs["Normal"], p.inputs["Normal"]); p.inputs["Roughness"].default_value = rough; return m
def start(more=(), w=1280, h=720, samples=16, threads=2):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    if os.path.exists(GRASS):
        with bpy.data.libraries.load(GRASS, link=False) as (a, b): b.meshes = [n for n in a.meshes if any(k in n for k in ("0181_CoastalGrass", "0183_DryGrassTuft", "0185_WoodlandFern", "0182_RiverGrass", "0186_ReedCluster", "0194_PurpleHill", "0193_Cream")) and not n.startswith("UCX")]
        for m in b.meshes: ME["g" + m.name.split("-")[1][:4]] = m
    if more and os.path.exists(B30):
        with bpy.data.libraries.load(B30, link=False) as (a, b): b.meshes = [n for n in a.meshes if any(k in n for k in more) and not n.startswith("UCX")]
        for m in b.meshes: ME[m.name.split("-")[1][:4]] = m
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name[5:9]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 6, threads) if QUICK else (w, h, samples, threads))); s = bpy.context.scene; s.view_settings.exposure = .35; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    ME["earth"] = mat("SceneEarth", (.045, .052, .022), (.105, .100, .050), 1.6); ME["path"] = mat("ScenePath", (.16, .125, .085), (.24, .195, .14), 2.4); ME["wall"] = mat("SceneWall", (.36, .30, .23), (.47, .40, .31), 3., .9, .25); ME["pave"] = mat("ScenePave", (.17, .16, .145), (.27, .25, .22), 2., .8, .2); ME["water"] = mat("SceneWater", (.020, .034, .036), (.024, .040, .042), 1.3, .07, .05)
def obj(name, me): o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def ground(fn, x0, x1, y0, y1, step=.8, m="earth"):
    xs, ys = np.arange(x0, x1 + step, step), np.arange(y0, y1 + step, step); U, W = np.meshgrid(xs, ys, indexing="ij"); V = np.stack([U, W, fn(U, W)], -1).reshape(-1, 3); I = np.arange(U.size).reshape(U.shape); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); me = bpy.data.meshes.new("SceneGround"); me.from_pydata(V.tolist(), [], F.tolist()); me.materials.append(ME[m]); me.polygons.foreach_set("use_smooth", [True] * len(F)); return obj("SceneGround", me)
def slab(x0, x1, y0, y1, z0, z1, m): P = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; me = bpy.data.meshes.new("SceneBox"); me.from_pydata(P, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (1, 5, 7, 3), (0, 2, 6, 4)]); me.materials.append(ME[m]); return obj("SceneBox", me)
def put(k, x, y, z=0., yaw=0., s=1.):
    if k not in ME: print('missing', k); return
    o = obj("S_" + k, ME[k]); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Scale(s, 4); return o
def scatter(keys, n, box, fn, seed, keep=lambda x, y: True, s=(.8, 1.4)):
    g = np.random.default_rng(seed); keys = [k for k in keys if k in ME]
    for _ in range(n if keys else 0):
        x, y = g.uniform(box[0], box[1]), g.uniform(box[2], box[3])
        if keep(x, y): put(keys[g.integers(len(keys))], x, y, float(fn(x, y)) - .02, g.uniform(0, 360), g.uniform(*s))
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 900; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{OUT}/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
hill = lambda k, A_=.35: (lambda x, y: A_ * np.sin(np.asarray(x) * .23 + k) * np.cos(np.asarray(y) * .19 + k * 2) + .10 * np.sin(np.asarray(x) * .9 + k) * np.sin(np.asarray(y) * 1.1))

def gale():
    """Ridge over the sea: everything leans to +X."""
    f0 = hill(1.3, .45); f = lambda x, y: f0(x, y) - np.where(np.asarray(y) > 11, (np.asarray(y) - 11) * .5, 0); start(("0664", "0672")); ground(f, -60, 60, -20, 36, .8); slab(-400, 400, 22, 900, -7.4, -7.2, "water")
    ground(lambda x, y: f(x + 3.4 + .05 * (y - 2), y) + .03, -1.1, 1.1, -19, 11, .55, "path").location = (3.4, 0, 0)
    for k, x, y, r in (("1661", 0, 2.0, 0), ("1662", -7.5, 7.5, 6), ("1664", -4.2, -1.2, -6), ("1672", 7.0, -2.6, 8), ("1672", 6.0, .9, -10), ("1665", 9.5, 8.0, 4), ("1665", 12.0, 9.2, -8), ("1665", 14.4, 7.4, 12), ("1674", 12.6, 2.6, -8), ("1677", -4.6, 2.9, 0), ("1663", 1.0, -4.0, 0), ("1678", -8.4, -.8, 0), ("0672", -2.2, 4.8, 0)): put(k, x, y, float(f(x, y)) - .05, r)
    scatter(("g0181", "g0183", "g0181", "g0194"), 520, (-14, 19, -8, 10.5), f, 5, lambda x, y: abs(x - 3.4 - .05 * (y - 2)) > 1.3); shot("gale", (2.6, -14.5, 2.5), (2.6, 6, 2.6), 27, (3.6, 1.2, float(f(3.6, 1.2)) + .03))
def leegarden():
    """Fruit trees behind their stone rings, a wedge hedge as windbreak, a stayed pollard."""
    f = hill(2., .10); start(("0663",)); ground(f, -40, 50, -16, 44, .8)
    for i in range(11): put("1680", -9.2, -5 + 2 * i, .0, 90, 1.)
    for i, (x, y) in enumerate(((-4.0, .8), (1.0, 1.6), (6.0, 1.0), (-3.4, 7.6), (1.8, 8.2), (7.0, 7.6))): put("1666", x, y, float(f(x, y)) - .03, (i * 7) % 15 - 7)
    put("1668", 14, 11, 0, 0); put("1662", -15, 15, 0, 0); put("1669", 11.8, 4.5, 0, 0); put("1663", 3.6, -2.6, 0, 0); scatter(("g0181", "g0193", "g0181"), 460, (-8, 13, -6, 13), f, 6); shot("leegarden", (3.2, -9.6, 2.5), (.8, 5, 1.3), 27, (-1.5, 3.6, float(f(-1.5, 3.6))))
def riverbank():
    f0 = hill(4., .10); bank = lambda x, y: np.where(np.asarray(y) < 0, -1.15 * sstep(.0, -.35, np.asarray(y)) - .5 * sstep(-.3, -3, np.asarray(y)) + 1.75 * sstep(-10.5, -13, np.asarray(y)), 0); f = lambda x, y: f0(x, np.maximum(y, 0)) * sstep(.6, 3, np.asarray(y)) + bank(x, y); start(("0670", "0671")); ground(f, -50, 50, -24, 40, .3); slab(-60, 60, -12.4, .1, -1.3, -.38, "water")
    for k, x, y, r in (("2161", -6.6, 0, 0), ("2174", 6.0, 0, 0), ("2171", -1.6, 0, 0), ("2171", 1.9, 0, 0), ("2168", 15.5, 0, 0), ("2170", -15.0, 0, 0), ("2162", 3.0, 9.0, 40), ("2163", -3.4, 2.4, 25), ("2173", 10.8, 6.5, 0), ("0670", -11, 6, 60)): put(k, x, y, 0, r)
    for i in range(4): put("2180", 7.4 + 2 * i - .4, 0, 0, 0)
    scatter(("g0186",), 30, (-14, 14, -1.0, -.45), lambda x, y: -.42, 7, lambda x, y: x < -9 or 3.6 < x < 5); scatter(("g0181", "g0193", "g0182"), 420, (-16, 18, .5, 10), f, 8); shot("riverbank", (1.6, -11.2, 1.3), (.2, 4, 1.8), 25, (1.0, 2.3, float(f(1.0, 2.3))))
def drowned():
    """Mill pond and bog behind it."""
    f0 = hill(3., .12); r = lambda x, y: np.hypot((np.asarray(x) - 0) / 1.5, np.asarray(y) - 3); f = lambda x, y: f0(x, y) * sstep(7, 9, r(x, y)) - 1.0 * sstep(7.2, 5.4, r(x, y)) + .25; start(("0679", "0671")); ground(f, -50, 50, -22, 46, .45); slab(-60, 60, -30, 60, -.30, .0, "water")
    for k, x, y, z, w, s in (("2169", -3.8, 4.4, -1.0, 0, 1.), ("2169", 1.6, 7.0, -1.0, 130, .86), ("2169", 5.4, 3.4, -1.0, 250, 1.06), ("2178", -.6, 1.4, 0., 0, 1.), ("2178", 4.0, -.2, 0., 130, .8), ("2165", -9.6, 11.5, .25, 20, 1.), ("2165", 9.4, 13.0, .25, 160, 1.), ("2173", -12.5, 5.0, .25, 0, 1.), ("2173", 13.0, 7.5, .25, 90, 1.), ("2179", -6.6, -4.6, .18, 0, 1.), ("2179", -4.4, -5.9, .18, 140, .9), ("2179", 6.8, -4.4, .18, 220, 1.05), ("2164", 12.0, .5, .0, 0, 1.)): put(k, x, y, z, w, s)
    scatter(("g0182", "g0186", "g0182"), 210, (-14, 14, -7, 13), f, 9, lambda x, y: 6.4 < float(r(x, y)) < 8.0); scatter(("g0182", "g0181"), 260, (-16, 16, -9, 16), f, 10, lambda x, y: float(r(x, y)) > 8.0); shot("drowned", (.6, -11.8, 1.9), (.4, 4, 1.7), 27, (-2.6, -6.0, .25))
def canal():
    """Two rows of pollards: on the canal wall and along the street."""
    start(("0667",)); slab(-60, 60, 0.02, 60, -2.2, .06, "pave"); slab(-60, 60, -40, -7.0, -2.2, .06, "pave"); slab(-60, 60, -7.0, .02, -2.4, -.62, "water"); slab(-60, 60, 8.2, 14, 0, 6.2, "wall"); slab(-60, -14, 14, 40, 0, 8, "wall"); slab(18, 60, 14, 40, 0, 7, "wall")
    for i in range(5): put("2167", -9 + 6 * i, 0, 0, 0)
    put("2667", -6, 5.6, .06, 0); put("0667", 0, 5.6, .06, 80); put("0667", 6, 5.6, .06, 200); put("1667", 12, 5.6, .06, 0); put("2166", -15.5, 0, .06, 0); put("2175", -15.5, 0, -9); shot("canal", (-11.5, -6.2, 1.45), (4, 3.4, 1.7), 27, (-1.2, 2.9, .06))
def oldwood():
    f = hill(5., .30); start(("0679", "0678")); ground(f, -40, 40, -18, 44, .7); ground(lambda x, y: f(x, y) + .02, -1.0, 1.0, -17, 26, .5, "path")
    for k, x, y, r in (("2662", -5.4, 7.5, 0), ("2669", 4.2, 3.4, 0), ("2665", 8.6, 9.5, 0), ("2665", 11.4, 13.5, 130), ("2676", 5.2, -1.6, 12), ("2673", -9.8, 3.0, 40), ("2673", -11.6, 8.2, 200), ("2678", -3.2, -.6, 20), ("2674", 7.6, 17.0, 0), ("2679", 1.9, 12.4, 0), ("2679", -1.9, 17.5, 200), ("0679", -4.0, 15.5, 0), ("2664", -12.8, -1.2, 0)): put(k, x, y, float(f(x, y)) - .05, r)
    put("2677", 0, 5.6, float(f(0, 5.6)) + .0, 90); scatter(("g0185", "g0185", "g0181"), 330, (-14, 14, -7, 17), f, 11, lambda x, y: abs(x) > 1.4); shot("oldwood", (.9, -12.2, 2.0), (-.2, 8, 2.8), 26, (.1, 1.6, float(f(.1, 1.6)) + .02))
def afterstorm():
    f = hill(6., .10); start(("0680",)); ground(f, -40, 40, -16, 44, .8); ground(lambda x, y: f(x, y) + .02, -12, 14, -3.2, -1.2, .5, "path")
    for i in range(9): put("2680" if i in (2, 6) else ("0680" if i % 2 else "0680"), -9 + 2 * i, -.4, float(f(-9 + 2 * i, -.4)) - .03, 0)
    for k, x, y, r in (("2668", -3.2, 5.6, 0), ("2661", 7.6, 6.2, 0), ("1676", -11.5, 10.5, 20), ("2666", 2.8, 9.8, 0), ("2672", 5.4, -4.2, 0), ("2672", 7.4, -5.2, 100), ("2670", 13.4, 11.5, 0), ("2663", -6.2, -4.4, 0), ("2671", -9.4, -5.0, 0)): put(k, x, y, float(f(x, y)) - .04, r)
    scatter(("g0181", "g0193", "g0181"), 420, (-13, 15, -7, 13), f, 12, lambda x, y: not -3.4 < y < -1.0); shot("afterstorm", (.8, -13.0, 2.9), (.4, 4, 1.5), 27, (-.6, -2.2, float(f(-.6, -2.2)) + .02))
ALL = dict(gale=gale, leegarden=leegarden, riverbank=riverbank, drowned=drowned, canal=canal, oldwood=oldwood, afterstorm=afterstorm)
if __name__ == "__main__":
    for n in (PICK or ALL): ALL[n]()
