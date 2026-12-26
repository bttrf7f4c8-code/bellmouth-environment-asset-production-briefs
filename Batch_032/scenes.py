#!/usr/bin/env python3
"""Assembly pictures of Batch_032.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The terrain pieces come from source/Batch_032.blend. Flat ground and water are stand-ins made for the picture. Modules of Batch_002 and plants of Batch_007 fill the gaps and
are left out if those .blend files are not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
import numpy as np
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_032.blend"); GRASS = os.path.join(HERE, "..", "Batch_007", "source", "Batch_007.blend"); OLD = os.path.join(HERE, "..", "Batch_002", "source", "Batch_002.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK")
def mat(name, c0, c1, scale, rough=.95, bump=.4):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; p = next(n for n in T.nodes if n.type == "BSDF_PRINCIPLED"); c = T.nodes.new("ShaderNodeTexCoord"); t = T.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 8.; r = T.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .38, .62; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*c0, 1), (*c1, 1); u = T.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; L = T.links
    L.new(c.outputs["Object"], t.inputs["Vector"]); L.new(t.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs["Base Color"]); L.new(t.outputs[0], u.inputs["Height"]); L.new(u.outputs["Normal"], p.inputs["Normal"]); p.inputs["Roughness"].default_value = rough; return m
def start(w=1280, h=720, samples=16, threads=2):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    if os.path.exists(GRASS):
        with bpy.data.libraries.load(GRASS, link=False) as (a, b): b.meshes = [n for n in a.meshes if any(f"-{k}_" in n for k in ("0181", "0182", "0183", "0184", "0185", "0186", "0193", "0194")) and not n.startswith("UCX")]
        for m in b.meshes: ME["g" + m.name.split("-")[1][:4]] = m
    if os.path.exists(OLD):
        with bpy.data.libraries.load(OLD, link=False) as (a, b): b.meshes = [n for n in a.meshes if n.startswith("ORRA-")]
        for m in b.meshes: ME[m.name[5:9] + ("" if m.name[10:].count("_") == 0 else m.name[-2:])] = m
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
def put(k, x, y, z=0., yaw=0., s=1., flip=None):
    if k not in ME: return None
    o = obj("S_" + k, ME[k]); M = Matrix.Diagonal((-1 if flip == "x" else 1, -1 if flip == "y" else 1, 1, 1)); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Scale(s, 4) @ M; return o
def lay(k, x, y, fn, yaw=0., sink=.02):
    """Like put, but tilted with the ground."""
    e = .3; n = Vector((float(fn(x - e, y) - fn(x + e, y)), float(fn(x, y - e) - fn(x, y + e)), 2 * e)).normalized(); o = obj("S_" + k, ME[k]); o.matrix_world = Matrix.Translation(Vector((x, y, float(fn(x, y)))) - n * sink) @ Vector((0, 0, 1)).rotation_difference(n).to_matrix().to_4x4() @ Matrix.Rotation(math.radians(yaw), 4, "Z"); return o
def scatter(keys, n, box, fn, seed, keep=lambda x, y: True, s=(.8, 1.25)):
    g = np.random.default_rng(seed); keys = [k for k in keys if k in ME]
    for _ in range(n if keys else 0):
        x, y = g.uniform(box[0], box[1]), g.uniform(box[2], box[3])
        if keep(x, y): put(keys[g.integers(len(keys))], x, y, float(fn(x, y)) - .02, g.uniform(0, 360), g.uniform(*s))
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 4000; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
hill = lambda k, A_=.35: (lambda x, y: A_ * np.sin(np.asarray(x) * .5 + k) * np.cos(np.asarray(y) * .4 + k * 2) + .3 * A_ * np.sin(np.asarray(x) * 1.7 + k) * np.sin(np.asarray(y) * 2.1))

G_ = ("g0181", "g0181", "g0183", "g0193")
def cliffs():
    """One 6 m cliff: straight, long with buttress, twin cave; in front of it boulders, a slab and a seat."""
    f = lambda x, y: .10 * np.sin(np.asarray(x) * .5) * np.sin(np.asarray(y) * .6 + 1) * core.sstep(-1.5, -4., y) - .02; start(); ground(f, -30, 34, -16, 8, .4)
    for k, x in (("0121", -16), ("1121", -8), ("1128", 8), ("0121", 16), ("0121", 24)): put(k, x, 0)
    for k, x, y, r in (("1123", -5.4, -5.4, 0), ("1124", 5.2, -5.0, 90), ("0623", 9.2, -3.2, 10), ("0629", -.6, -4.6, 15), ("0125_A", 1.9, -2.2, 40), ("0622", -11.4, -1.7, 0), ("0124", 14.2, -2.0, 0), ("0123", 15.5, -3.6, 70)): put(k, x, y, float(f(x, y)) - .03, r)
    scatter(G_, 300, (-16, 18, -9, -1.8), f, 3, lambda x, y: not (abs(x + 5.4) < 3.2 and abs(y + 5.4) < 2.4) and not (abs(x - 5.2) < 3 and abs(y + 5) < 4)); shot("cliffs", (6.5, -17.5, 2.6), (2.2, 0, 2.6), 24, (10.2, -2.6, 0))
def shore():
    """Tidal platform at half tide, storm beach, causeway of basalt, long headland far away."""
    start(); slab(-900, 900, -900, 1400, -9, -1.42, "water"); ground(lambda x, y: .93 + .05 * np.sin(np.asarray(x) * .7) + .02 * np.asarray(y - 20.), -40, 48, 19.8, 60, .8)
    for i in range(-2, 4): put("1137", 8 * i, 0); put("1133", 8 * i, 10.9)
    put("1122", 4.0, -2.5, -1.75, 200); put("0121", 24, 21, .9); put("1121", 8, 21, .9); put("0121", 0, 21, .9); put("0121", -8, 21, .9); put("0121", -16, 21, .9); put("0121", 32, 21, .9)
    put("1140", 1250, 1150, -1.42, -47); scatter(("g0181", "g0183"), 260, (-14, 24, 19.6, 26), lambda x, y: .93, 4, lambda x, y: x < 8 or y < 20.8); shot("shore", (-5.5, -6.5, 1.5), (6, 9, -.4), 26, (7.0, 9.2, -.36))
def gully():
    """Two gully walls meet in the closed head with its water chute."""
    start(); f = lambda x, y: -.05 + .03 * np.sin(np.asarray(x) * 2.) * np.sin(np.asarray(y) * 1.7); ground(f, -14, 9, -6, 3, .3, "path"); ground(lambda x, y: 0 * x, -40, -6.5, -20, 16, 1.); put("0138", 0, 0); put("0138", 0, -3.4, 0, 0, 1, "y"); put("1138", 6, 0); [slab(x0, x1, y0, y1, -.4, 1.9, "earth") for x0, x1 in ((-.2, .5), (5.5, 6.5)) for y0, y1 in ((1.9, 3.9), (-7.3, -5.3))]
    for k, x, y, r in (("0124", 1.2, -.7, 0), ("0124_A", 3.1, -2.7, 0), ("0124_B", .2, -2.2, 60), ("0124_C", 2.4, -1.0, 0), ("0632", -1.6, -1.8, 10)): put(k, x, y, 0, r)
    for x, y, z, s in ((1.0, .55, .55, .8), (4.2, .75, .7, 1.), (2.6, -4.05, .5, .9), (5.2, -4.1, .6, .8), (-.6, -2.6, 0, .8), (-1.4, -.4, 0, 1.)): put("g0185", x, y, z, x * 90, s)
    scatter(("g0181", "g0185"), 40, (-6, 0, -5.4, 2.2), f, 5, lambda x, y: abs(y + 1.7) > 1.1); shot("gully", (-1.3, -1.95, 1.7), (5, -1.6, 1.30), 22, (4.4, -1.35, 0))
def terraces():
    """Four terraces with the zigzag path, a corner module and the plain terraces around the spur."""
    start(); f = lambda x, y: .06 * np.sin(np.asarray(x) * .6) * np.sin(np.asarray(y) * .5); ground(f, -30, 48, -16, 34, .5); ground(lambda x, y: 4 + .1 * np.sin(np.asarray(x) * .4), -16, 16.1, 7.9, 30, .8); put("1130", 0, 0); put("0130", -8, 0); put("0130", -8, 4, 2); put("0130", -16, 0); put("0130", -16, 4, 2)
    put("0130", 8, 0); put("0130", 16, 0); put("1139", 24, 0); put("0130", 28, 4, 0, 90); put("0130", 28, 12, 0, 90); put("0130", 8, 4, 2); put("1139", 16, 4, 2); put("0130", 20, 8, 2, 90); put("0130", 20, 16, 2, 90); ground(lambda x, y: 1.99 + 0 * x, 19., 24.3, 3.9, 30, .8)
    put("0630", -4.6, -4.6, 0, 0); put("0639", -1.6, -4.6); put("0639", -4.6, -4.6, 0, 0, 1, "x"); put("0624", 1.6, -1.4, 0, 20); put("0624", 3.6, -1.0, 0, 5)
    scatter(G_, 460, (-10, 34, -8, -.4), f, 7, lambda x, y: not (-6.8 < x < .6 and y < -2.2) and not (1.0 < x < 2.4 and y > -2)); scatter(("g0181", "g0193"), 90, (-14, 15, 8.3, 12), lambda x, y: 4., 8); shot("terraces", (25.5, -10.5, 3.6), (14.0, 2.6, 1.3), 25, (4.6, 1.15, .72))
def river():
    """Straight bank, bend, bank with two root plates; mud flat in the bed."""
    start(); c = math.sqrt(.5); f = lambda x, y: 2.36 + .05 * np.sin(np.asarray(x) * .8); slab(-60, 60, -60, 40, -2, -.19, "water"); put("0126", -6, 0); put("0126", -12, 0); put("1126", 0, 0); ex, ey = 10.80, -3.86; o = (ex - .62 * c, ey - .62 * c); put("0126", o[0], o[1], 0, -45); put("0126", o[0] + 6 * c, o[1] - 6 * c, 0, -45); ground(f, -30, 3, 2.5, 30, .6)
    I_ = ground(lambda x, y: 0 * x, -30, 60, 0, 40, .8); [setattr(v, "co", (lambda p: (p[0], p[1], 2.36 if (p[0] * c + p[1] * c) > (o[0] + o[1]) * c + 2.55 and p[1] > 2.5 - max(0, p[0] - 2) * .30 else -3.))((v.co.x, v.co.y - 14)))  for v in I_.data.vertices]
    put("1135", -3.2, -5.6, -.12, 0); put("1135", -11.2, -5.6, -.12, 0); scatter(("g0182", "g0186"), 30, (-10, 6, -2.2, -1.0), lambda x, y: -.2, 9); scatter(G_, 200, (-14, 10, 1.1, 8), f, 10, lambda x, y: y > 1.3 - max(0, x - 2) * .1); shot("river", (-7.0, -9.4, 2.3), (4.4, -.6, .7), 25, (-3.0, -4.6, -.1))
def path():
    """Compact pieces along one path: two cheeks of a sunken path, polished slab, edge stones, seat; a wet hollow beside it."""
    top = lambda y: .42 + .95 * core.sstep(2.2, 5.2, y); low = lambda y: 1.37 * core.sstep(4.6, 10.5, y)
    def f(x, y):
        x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); d = np.abs(x + 2.55); out = np.where(d < 1.25, low(y), top(y) * core.sstep(1.6, 2.3, y)); out = np.where((y > 2.) & (y < 5.3) & (d > .95) & (d < 2.6), 0, out); bl = core.sstep(1.0, 2.2, d); out = np.where(y >= 5.3, low(y) + (1.37 - low(y)) * bl, out); out = out * core.sstep(1.4, -1.5, x); return out + .03 * np.sin(x * 1.3) * np.sin(y * 1.1) * (d > 1.4) - .9 * ((np.abs(x - 6.6) < 4.75) & (np.abs(y - 4.6) < 3.5))
    start(); ground(f, -30, 30, -14, 30, .125); put("1136", 6.6, 4.6); slab(2.4, 10.6, 2.0, 7.2, -.6, -.42, "water"); put("0638", -3.6, 2.2, 0, 90); put("0638", -1.5, 2.2, 0, -90, 1., "x"); put("0632", -2.5, .1, 0, 80); put("0624", -1.1, -1.9, 0, 82); put("0624", -4.0, -1.8, 0, 97); put("0623", .4, .7, 0, 150); put("0123", -5.6, .6, -.03, 40); put("0124", -.3, 1.7, 0, 10)
    ground(lambda x, y: f(x, y) + .012, -3.55, -1.55, -14, 14, .25, "path"); ok = lambda x, y: abs(x + 2.55) > 1.45 and not (1.4 < x < 11.8 and .7 < y < 8.5) and not (abs(x + 2.55) < 3.0 and 1.9 < y < 5.4)
    scatter(G_, 460, (-12, 12, -5, 13), f, 12, ok); scatter(("g0185",), 34, (-5.6, .4, 5.2, 9.5), f, 13, ok); [put("g0185", x, y, z, 50 * x, .7) for x, y, z in ((-1.35, 2.7, .30), (-3.75, 3.6, .25), (-1.3, 4.6, .55))]; shot("path", (-.9, -6.6, 1.75), (-1.2, 4, .55), 25, (-2.7, 1.9, .02))
SCENES = dict(cliffs=cliffs, shore=shore, gully=gully, terraces=terraces, river=river, path=path)
if __name__ == "__main__":
    for n in PICK or SCENES: SCENES[n]()
