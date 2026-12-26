#!/usr/bin/env python3
"""Assembly pictures of Batch_031.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The plants come from source/Batch_031.blend. Ground, water, walls, steps, rails and paving are stand-ins made for the picture; some plants between them are from Batch_007 and
are left out if that .blend is not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
from tree_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_031.blend"); GRASS = os.path.join(HERE, "..", "Batch_007", "source", "Batch_007.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK")
def mat(name, c0, c1, scale, rough=.95, bump=.4):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; p = next(n for n in T.nodes if n.type == "BSDF_PRINCIPLED"); c = T.nodes.new("ShaderNodeTexCoord"); t = T.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 8.; r = T.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .38, .62; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*c0, 1), (*c1, 1); u = T.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; L = T.links
    L.new(c.outputs["Object"], t.inputs["Vector"]); L.new(t.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs["Base Color"]); L.new(t.outputs[0], u.inputs["Height"]); L.new(u.outputs["Normal"], p.inputs["Normal"]); p.inputs["Roughness"].default_value = rough; return m
def start(w=1280, h=720, samples=16, threads=2):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    if os.path.exists(GRASS):
        with bpy.data.libraries.load(GRASS, link=False) as (a, b): b.meshes = [n for n in a.meshes if any(f"-{k}_" in n for k in ("0181", "0182", "0183", "0184", "0185", "0186", "0193", "0194")) and not n.startswith("UCX")]
        for m in b.meshes: ME["g" + m.name.split("-")[1][:4]] = m
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name[5:9]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 6, threads) if QUICK else (w, h, samples, threads))); s = bpy.context.scene; s.view_settings.exposure = .35; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    ME["earth"] = mat("SceneEarth", (.045, .052, .022), (.105, .100, .050), 1.6); ME["dry"] = mat("SceneDry", (.12, .095, .055), (.21, .175, .11), 1.8); ME["path"] = mat("ScenePath", (.16, .125, .085), (.24, .195, .14), 2.4); ME["wall"] = mat("SceneWall", (.30, .26, .20), (.42, .36, .28), 3., .9, .25); ME["pave"] = mat("ScenePave", (.17, .16, .145), (.27, .25, .22), 2., .8, .2); ME["water"] = mat("SceneWater", (.020, .034, .036), (.024, .040, .042), 1.3, .07, .05); ME["iron"] = mat("SceneIron", (.03, .05, .04), (.05, .07, .055), 6., .5, .1); ME["bark"] = mat("SceneBark", (.07, .05, .035), (.14, .10, .07), 5., .9, .5)
def obj(name, me): o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def ground(fn, x0, x1, y0, y1, step=.4, m="earth"):
    xs, ys = np.arange(x0, x1 + step, step), np.arange(y0, y1 + step, step); U, W = np.meshgrid(xs, ys, indexing="ij"); V = np.stack([U, W, fn(U, W) + 0 * U], -1).reshape(-1, 3); I = np.arange(U.size).reshape(U.shape); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4); me = bpy.data.meshes.new("SceneGround"); me.from_pydata(V.tolist(), [], F.tolist()); me.materials.append(ME[m]); me.polygons.foreach_set("use_smooth", [True] * len(F)); return obj("SceneGround", me)
def slab(x0, x1, y0, y1, z0, z1, m): P = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; me = bpy.data.meshes.new("SceneBox"); me.from_pydata(P, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (1, 5, 7, 3), (0, 2, 6, 4)]); me.materials.append(ME[m]); return obj("SceneBox", me)
def post(x, y, z0, z1, r, m, r1=None): n = 20; P = [(x + q * math.cos(2 * math.pi * k / n), y + q * math.sin(2 * math.pi * k / n), z) for q, z in ((r, z0), (r1 or r, z1)) for k in range(n)]; me = bpy.data.meshes.new("ScenePost"); me.from_pydata(P, [], [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)] + [tuple(range(n, 2 * n))]); me.materials.append(ME[m]); return obj("ScenePost", me)
def courses(x0, x1, yf, z0, z1, h, seed, m="wall", d=.5):
    """Wall of loose blocks as a backdrop; front face at y = yf facing -Y."""
    g = np.random.default_rng(seed); z = z0
    while z < z1 - .02:
        x = x0 - g.uniform(0, .3); hh = min(h * g.uniform(.85, 1.15), z1 - z)
        while x < x1: w = g.uniform(.28, .62); slab(max(x, x0) + .004, min(x + w, x1) - .004, yf + g.uniform(0, .012), yf + d, z + .004, z + hh - .004, m); x += w
        z += hh
def put(k, x, y, z=0., yaw=0., s=1.): o = obj("S_" + k, ME[k]); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Scale(s, 4); return o
def lay(k, x, y, fn, yaw=0., sink=.02):
    """Like put, but tilted with the ground."""
    e = .3; n = Vector((float(fn(x - e, y) - fn(x + e, y)), float(fn(x, y - e) - fn(x, y + e)), 2 * e)).normalized(); o = obj("S_" + k, ME[k]); o.matrix_world = Matrix.Translation(Vector((x, y, float(fn(x, y)))) - n * sink) @ Vector((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4() @ Matrix.Rotation(math.radians(yaw), 4, "Z"); return o
def scatter(keys, n, box, fn, seed, keep=lambda x, y: True, s=(.8, 1.25)):
    g = np.random.default_rng(seed); keys = [k for k in keys if k in ME]
    for _ in range(n if keys else 0):
        x, y = g.uniform(box[0], box[1]), g.uniform(box[2], box[3])
        if keep(x, y): put(keys[g.integers(len(keys))], x, y, float(fn(x, y)) - .02, g.uniform(0, 360), g.uniform(*s))
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 900; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
hill = lambda k, A_=.35: (lambda x, y: A_ * np.sin(np.asarray(x) * .5 + k) * np.cos(np.asarray(y) * .4 + k * 2) + .3 * A_ * np.sin(np.asarray(x) * 1.7 + k) * np.sin(np.asarray(y) * 2.1))

def wall():
    """Yard corner: old climbers on the wall, young ones in joints and steps."""
    start(); g = np.random.default_rng(3); y = -5.
    while y < 2.0:
        x = -5. - g.uniform(0, .5); d = .52
        while x < 6: w = g.uniform(.5, .95); slab(x + .012, min(x + w, 6) - .012, y + .012, y + d - .012, -.2, g.uniform(-.006, .004), "pave"); x += w
        y += d
    slab(-5, 6, -5, 2.0, -.3, -.02, "earth"); courses(-5, 1.4, 2.0, 0, 3.3, .26, 1); courses(1.4, 6, 2.0, 0, 1.05, .24, 2, d=1.6); slab(1.4, 6, 1.94, 2.6, 1.05, 1.15, "pave"); ground(lambda x, y: 1.08 + 0 * x, 1.4, 6, 2.6, 6)
    put("1196", -2.6, 2.0); put("1188", 3.0, 1.94, 1.15); put("0696", .55, 2.0); put("0685", 1.9, 2.0, .70); put("0685", 5.0, 2.0, .52, 0, .8); put("0690", 5.4, 2.0, .74, 0, .9); put("1198", -.2, 2.0, 0)
    slab(4.2, 6, 1.0, 2.0, 0, .18, "pave"); slab(4.6, 6, 1.45, 2.0, .18, .36, "pave"); put("0681", 3.0, -1.36, 0, 0); put("0681", .4, -.32, 0, 180); put("0689", 1.6, -.84, 0, 0); put("0689", -1.9, -1.36, 0, 180); put("0691", 2.6, 1.55, 0, 40); put("0698", -1.4, .2, 0, 20); put("0687", 5.4, 1.75, .36, 10, .8); put("0681", -3.6, .20, 0, 0)
    post(3.6, .55, 0, 2.6, .06, "iron"); put("0697", 3.6, .55); scatter(("g0181", "g0193"), 26, (1.6, 6, 3.0, 4.6), lambda x, y: 1.1, 5); shot("wall", (.9, -4.3, 1.55), (.6, 2, 1.15), 27, (-.9, .75, 0))
def bank():
    f0 = hill(1.3, .10); f = lambda x, y: f0(x, y) + .22 * core.sstep(-.6, 1.6, y) - .95 * core.sstep(.4, -1.8, y); start(); ground(f, -14, 14, -9, 18, .3); slab(-40, 40, -40, 2, -.9, -.34, "water")
    for i in range(3): put("1186", 3.3 + 2 * i, -.95, -.34)
    for k, x, y, r, z in (("0686", -.6, -1.15, 0, -.34), ("0686", 1.3, -1.35, 120, -.34), ("0686", -2.0, -.95, 60, -.34), ("0682", -.2, -.35, 70, 0), ("0682", -2.8, -.30, 110, 0), ("1182", -4.4, 1.0, 0, 0), ("1182", 5.0, 1.6, 90, 0), ("1184", 1.6, 2.0, 20, 0), ("1184", -2.4, 3.8, 200, 0), ("1200", -1.2, 1.3, 0, 0), ("1200", -.2, 3.2, 90, 0), ("1200", 3.8, 3.6, 200, 0), ("0684", 2.9, .8, 0, 0), ("1193", -3.4, 2.2, 0, 0)): put(k, x, y, float(f(x, y)) + z * (z > -.3) if z > -.3 else z, r)
    lay("0700", .6, 1.0, f, 0, .045); scatter(("g0182",), 16, (-7, 9, -.3, .9), f, 4, lambda x, y: x < -3.2 or x > 4.6); scatter(("g0181", "g0193", "g0181"), 120, (-7, 8, .1, 2.4), f, 14, lambda x, y: math.hypot(x - .6, y - .9) > .8); scatter(("g0181", "g0193", "g0185"), 170, (-7, 9, 2.2, 9), f, 6); shot("bank", (-.4, -5.4, 1.25), (.3, 1.4, .55), 28, (-.55, 5.2, float(f(-.55, 5.2))))
def gully():
    f0 = hill(4.1, .16); f = lambda x, y: f0(x, y) + .10 * np.clip(np.abs(np.asarray(x) - .3) - .7, 0, 9) ** 1.6; start(); ground(f, -9, 9, -7, 18, .3)
    for x, y, r in ((-2.9, 2.6, .30), (3.2, 4.6, .42), (-1.9, 7.2, .36), (2.5, 9.0, .30), (-4.6, 6.0, .4), (4.9, 1.8, .34), (-.4, 12., .38)): post(x, y, -.5, 9, r, "bark", r * .75); put("0696", x, y - r * .9, float(f(x, y)))
    for k, x, y, r in (("1185", -1.9, 1.0, 0), ("1185", 2.3, 2.9, 130), ("1185", -2.6, 5.4, 60), ("1184", 2.9, .4, 160), ("1189", -.9, -.7, 0), ("1189", 1.6, 1.2, 100), ("1189", -1.0, 3.4, 200), ("1199", 1.0, 4.6, 24), ("0684", -2.8, -.4, 0), ("0684", 1.3, -.8, 120), ("0699", .5, .6, 0), ("0699", -.2, 2.2, 80), ("0700", 1.6, -.1, 40), ("1190", -3.0, 0.9, 0), ("0691", .2, -1.6, 0)): put(k, x, y, float(f(x, y)) - .01, r)
    scatter(("g0185", "g0185", "g0184"), 95, (-6, 6, .5, 12), f, 8, lambda x, y: abs(x - .3) > 1.0); shot("gully", (.3, -4.7, 1.5), (.0, 3, .95), 28, (.4, 6.4, float(f(.4, 6.4))))
def slope():
    f0 = hill(2.6, .14); f = lambda x, y: f0(x, y) + .16 * np.clip(np.asarray(y), -4, 12) ; start(); ground(f, -14, 14, -6, 18, .3, "dry")
    for k, x, y, r in (("1194", -1.2, .7, 0), ("1194", .4, 1.5, 70), ("1194", -2.6, 2.0, 140), ("1194", 2.9, 3.1, 30), ("1194", -.6, 3.4, 220), ("1190", 2.4, .9, 0), ("1190", -3.6, 3.9, 80), ("1183", 1.1, -.3, 0), ("1183", -2.6, -.2, 90), ("1181", 4.0, 1.6, 0), ("1181", -4.4, 1.6, 60), ("1181", 1.7, 4.6, 120), ("1181", -1.9, 5.6, 200), ("0683", .2, -.5, 0), ("0683", -1.9, .5, 90), ("0683", 2.8, -.5, 30), ("0694", .1, .4, 0), ("0694", 1.6, .6, 0), ("0694", -3.4, .6, 0), ("0694", 3.2, 2.0, 0), ("1195", 4.2, 5.4, 10), ("0695", 2.6, 5.4, 200)): put(k, x, y, float(f(x, y)) - .02, r)
    for k, x, y, r, q in (("1187", 1.9, -.9, 0, .05), ("1187", -.6, -1.1, 60, .05), ("0687", .7, -1.3, 0, 0), ("0687", -1.6, -1.2, 0, 0)): lay(k, x, y, f, r, q)
    scatter(("g0183", "g0183", "g0181"), 190, (-7, 8, 1.2, 11), f, 12); scatter(("0683",), 26, (-4, 5, -2, 3), f, 13); shot("slope", (.2, -4.9, 1.0), (.3, 1.6, .55), 28, (.6, 6.6, float(f(.6, 6.6))))
def meadow():
    f = hill(7.2, .07); start(); ground(f, -16, 16, -8, 26, .4); px = lambda y: .2 + .9 * np.sin(.23 * np.asarray(y) - .2); I_ = ground(lambda x, y: 0 * x, -.8, .8, -8, 26, .16, "path"); [setattr(v, "co", (v.co.x + float(px(v.co.y)), v.co.y, float(f(v.co.x + float(px(v.co.y)), v.co.y)) + .035 - .05 * (abs(v.co.x) / .75) ** 4)) for v in I_.data.vertices]; g = np.random.default_rng(14)
    for i in range(26): y = -.6 + i * .62; x = g.uniform(1.9, 6.5) * [-1, 1][i % 2] + float(px(y)); put("1200", x, y, float(f(x, y)), g.uniform(0, 360))
    for k, x, y, r in (("0695", -1.5, .3, 200), ("1192", 1.55, -.1, 0), ("1192", -1.6, 2.7, 10), ("1192", 1.7, 3.6, -10), ("1193", 2.6, 1.3, 0), ("1191", -2.9, 1.6, 0), ("0693", 1.15, -1.3, 0), ("0693", -.95, -.9, 0), ("0693", 1.3, 1.3, 0), ("0693", -1.0, 1.5, 0), ("0692", 1.75, -1.2, 0), ("0692", -1.5, -1.2, 0), ("0691", -.85, -1.9, 0), ("0691", 1.2, .5, 30), ("1195", -3.4, -.2, 80), ("1191", 3.8, -.3, 0)): put(k, x, y, float(f(x, y)) - .01, r)
    for i in range(3): put("1197", 1.6 + 2 * i, 14.2, 0)
    slab(-9.5, -1.6, 14.18, 14.22, .88, .95, "iron"); slab(1.4, 8, 14.18, 14.22, .88, .95, "iron")
    for i in range(5): post(-9.5 + 1.95 * i, 14.2, 0, .95, .035, "iron"); post(1.42 + 1.64 * i, 14.2, 0, .95, .035, "iron")
    scatter(("g0181", "g0193", "g0181"), 620, (-8, 8, -2.8, 13), f, 15, lambda x, y: abs(x - float(px(y))) > .85); shot("meadow", (.1, -5.2, 1.45), (.3, 2.2, .75), 28, (.25, 5.0, .03))
SCENES = dict(wall=wall, bank=bank, gully=gully, slope=slope, meadow=meadow)
if __name__ == "__main__":
    for n in PICK or SCENES: SCENES[n]()
