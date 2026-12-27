#!/usr/bin/env python3
"""Assembly pictures of Batch_050.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The terrain pieces come from source/Batch_050.blend. Flat ground and water are stand-ins made for the picture. Modules of Batch_002 and plants of Batch_007 fill the gaps and
are left out if those .blend files are not there. Writes previews/_assembly_<name>.png (or to ORRA_SCENE_DIR)."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
import numpy as np
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_050.blend"); GRASS = os.path.join(HERE, "..", "Batch_007", "source", "Batch_007.blend"); OLD = os.path.join(HERE, "..", "Batch_002", "source", "Batch_002.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); OUT = os.environ.get("ORRA_SCENE_DIR", f"{HERE}/previews")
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
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name[5:9] + (o.name[-1] if "_Block" in o.name else "")] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 6, threads) if QUICK else (w, h, samples, threads))); s = bpy.context.scene; s.view_settings.exposure = .35; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    ME["earth"] = mat("SceneEarth", (.045, .052, .022), (.105, .100, .050), 1.6); ME["dry"] = mat("SceneDry", (.062, .066, .024), (.150, .138, .060), 1.7); ME["path"] = mat("ScenePath", (.16, .125, .085), (.24, .195, .14), 2.4); ME["wall"] = mat("SceneWall", (.30, .26, .20), (.42, .36, .28), 3., .9, .25); ME["pave"] = mat("ScenePave", (.17, .16, .145), (.27, .25, .22), 2., .8, .2); ME["water"] = mat("SceneWater", (.020, .034, .036), (.024, .040, .042), 1.3, .07, .05); ME["iron"] = mat("SceneIron", (.03, .05, .04), (.05, .07, .055), 6., .5, .1); ME["bark"] = mat("SceneBark", (.07, .05, .035), (.14, .10, .07), 5., .9, .5)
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
    s.render.filepath = f"{OUT}/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
hill = lambda k, A_=.35: (lambda x, y: A_ * np.sin(np.asarray(x) * .5 + k) * np.cos(np.asarray(y) * .4 + k * 2) + .3 * A_ * np.sin(np.asarray(x) * 1.7 + k) * np.sin(np.asarray(y) * 2.1))

G_ = ("g0181", "g0181", "g0183", "g0193"); WET = ("g0185", "g0185", "g0181", "g0182"); DRY = ("g0183", "g0183", "g0193")
def away(P): return lambda x, y: all((x - a) ** 2 + (y - b) ** 2 > r * r for a, b, r in P)
def floor(k=0., A_=.10): return lambda x, y: A_ * np.sin(np.asarray(x) * .5 + k) * np.sin(np.asarray(y) * .6 + 1) * core.sstep(-1.5, -4., y) - .02
def wetcliff():
    """Shaded cliff: seep face, cave with the spring; dripping stones and a tufa ledge in front."""
    f = floor(); start(); ground(f, -30, 34, -16, 8, .4)
    for k, x in (("0121", -16), ("0121", -8), ("1628", 0), ("1621", 8), ("0121", 16)): put(k, x, 0)
    P = [("1623", -1.6, -5.6, 20), ("1622", -6.6, -3.0, 0), ("1624", 6.4, -3.6, 25), ("1625A", 9.6, -1.6, 30), ("1625B", 11.2, -2.6, 0), ("1625C", 5.4, -5.0, 0)]
    for k, x, y, r in P: put(k, x, y, float(f(x, y)) - .02, r)
    scatter(WET, 330, (-13, 17, -9, -1.2), f, 3, away([(-1.6, -5.6, 2.3), (-6.6, -2.6, 3.3), (6.4, -3.6, 1.5), (3.6, -2.0, 1.6), (9.6, -1.6, .8), (11.2, -2.6, .7)])); shot("wetcliff", (10.2, -14.2, 1.9), (3.4, 0, 2.3), 25, (3.4, -2.2, 0))
def drycliff():
    """Sun side: honeycomb rock, window cave, hollow boulder, table rock, split stones, gravel chute."""
    f = floor(2.); start(); ground(f, -30, 36, -18, 8, .4, "dry")
    for k, x in (("0121", -16), ("0121", -8), ("2121", 0), ("2128", 8), ("0121", 16), ("0121", 24)): put(k, x, 0)
    P = [("2127", -1.6, -6.0, -20), ("2123", 6.2, -6.6, 15), ("2124", 3.0, -3.4, 0), ("2122", -8.6, -4.4, 0), ("2125A", 10.6, -4.8, 0), ("2125B", 11.8, -3.9, 40), ("2125C", 9.6, -5.6, 0)]
    for k, x, y, r in P: put(k, x, y, float(f(x, y)) - .02, r)
    scatter(DRY, 460, (-13, 22, -11, -1.2), f, 4, away([(-1.6, -6., 2.6), (6.2, -6.6, 2.1), (3.0, -3.4, 1.2), (-8.6, -4.4, 2.8), (10.6, -4.8, .9), (11.8, -3.9, .7)])); shot("drycliff", (-5.4, -16.2, 1.9), (5.2, 0, 2.2), 25, (4.6, -4.7, 0))
def rockfall():
    """Fresh breaks: scar with the leaning pillar, cave with a fallen roof, blocks at the foot."""
    f = floor(1.); start(); ground(f, -30, 36, -18, 8, .4)
    for k, x in (("0121", -16), ("0121", -8), ("2621", 0), ("2628", 8), ("0121", 16), ("0121", 24)): put(k, x, 0)
    P = [("2623", 5.6, -7.0, 10), ("2622", -5.0, -4.6, 0), ("2624", 1.2, -6.8, 0), ("2625A", 8.6, -3.4, 0), ("2625B", 9.9, -4.4, 60), ("2625C", 7.7, -4.6, 0)]
    for k, x, y, r in P: put(k, x, y, float(f(x, y)) - .02, r)
    scatter(G_, 230, (-13, 22, -11, -1.6), f, 5, away([(5.6, -7., 2.6), (-5., -5., 4.2), (1.2, -6.8, 1.6), (4., -2., 3.4), (8.6, -3.4, 1.), (9.9, -4.4, .9), (11.4, -2., 2.)])); shot("rockfall", (15.4, -14.2, 1.9), (5.4, 0, 2.2), 24, (10.9, -3.6, 0))
def shelters():
    """Three roofs of rock along one path: weeping, arched, half fallen; the ramp slab at the end."""
    f = floor(.6, .06); start(); ground(f, -34, 38, -16, 14, .4)
    for k, x, y, r in (("1629", -9.0, 0, 4), ("2129", 0, 0, 0), ("2629", 9.2, .2, -4), ("2627", 17.6, .6, 0), ("1627", -17.0, 0, 0)): put(k, x, y, -.02, r)
    ground(lambda x, y: f(x, y) + .02, -30, 32, -4.6, -2.7, .4, "path"); scatter(G_, 330, (-22, 24, -9, -.9), f, 6, lambda x, y: not -5. < y < -2.4); scatter(("g0193", "g0185", "g0181"), 80, (-22, 24, 4.6, 8), f, 7); shot("shelters", (13.6, -12.6, 2.0), (1.6, .8, 1.3), 24, (3.4, -3.6, 0))
def shore():
    """Tidal shelf with undercut pools, salt pans and the fault; behind it the shingle bank with spring, sand fan and breach."""
    start(); slab(-900, 900, -900, 1400, -9, -1.16, "water"); land = lambda x, y: -.02 + .10 * core.sstep(9.2, 14., y) + .05 * np.sin(np.asarray(x) * .5) * core.sstep(9.4, 12, y); ground(land, -60, 70, 8.9, 60, .8)
    for i, k in enumerate(("0137", "1637", "2137", "2637", "0137", "0137")): put(k, 8 * i - 16, 0); put(("0133", "1633", "2133", "2633", "0133", "0133")[i], 8 * i - 16, 5.0)
    put("2640", 900, 1150, -1.16, -38); put("2126", 20, 13.6, .06); put("0126", 14, 13.6, .06); put("0126", 26, 13.6, .06); scatter(("g0181", "g0183"), 300, (-16, 32, 9.4, 13), land, 4); shot("shore", (-6.4, -7.0, 1.9), (7.4, 5.2, -.5), 25, (6.6, 4.4, .02))
def banks():
    """River bank: spring line, nest holes, slumped turf; roots and clay below."""
    start(); f = lambda x, y: 2.36 + .05 * np.sin(np.asarray(x) * .8); slab(-60, 60, -60, 40, -2, -.19, "water"); ground(f, -12, 23.9, 2.5, 30, .6)
    for k, x in (("0126", -12), ("0126", -6), ("1626", 0), ("2126", 6), ("2626", 12), ("0126", 18)): put(k, x, 0)
    for k, x, y in (("1635", 3.0, -3.7), ("2135", 7.0, -3.7), ("2635", 11.0, -3.7)): put(k, x, y, -.12)
    scatter(("g0182", "g0186"), 26, (-9, 1, -2.2, -1.0), lambda x, y: -.2, 9); scatter(G_, 200, (-12, 24, 1.2, 8), f, 10); shot("banks", (-1.6, -10.0, 2.2), (9.6, .2, .8), 25, (9.2, -3.2, -.08))
def terraces():
    """Terraces: soaked, with a zigzag track, breached; stream end, rock rib and natural stair."""
    start(); f = lambda x, y: .06 * np.sin(np.asarray(x) * .6) * np.sin(np.asarray(y) * .5) - .01; ground(f, -30, 60, -16, 2, .5); ground(lambda x, y: 4 + .1 * np.sin(np.asarray(x) * .4), -16, 60, 7.9, 30, .8)
    for k, x, y, z in (("0130", -16, 0, 0), ("2130", -8, 0, 0), ("2630", 0, 0, 0), ("1630", 8, 0, 0), ("2639", 16, 0, 0), ("0130", -16, 4, 2), ("0130", -8, 4, 2), ("0130", 0, 4, 2), ("2139", 8, 4, 2)): put(k, x, y, z)
    ground(lambda x, y: np.clip(np.asarray(y) * .5, 0, 4) + .02 * np.sin(np.asarray(x)), 21.98, 50, -.2, 9, .5); ground(lambda x, y: np.clip(np.asarray(y) * .5, 0, 4) + 0 * x, 13.9, 22.4, 3.98, 8.4, .4)
    scatter(G_, 320, (-14, 30, -7, -.4), f, 7, lambda x, y: not 2.4 < x < 5.6); scatter(G_, 120, (14.4, 30, 4.2, 9), lambda x, y: np.clip(y * .5, 0, 4), 8); shot("terraces", (15.4, -11.4, 2.7), (6.4, 2.2, 1.4), 24, (3.95, .9, .47))
def gullies():
    """Gully walls: notch with the seep, cap stones, landslip tongue."""
    start(); f = lambda x, y: -.05 + .03 * np.sin(np.asarray(x) * 2.) * np.sin(np.asarray(y) * 1.7); ground(f, -30, 40, -30, 1.5, .4); ground(lambda x, y: f(x, y) + .02, -30, 40, -4.3, -2.2, .4, "path")
    put("1638", 0, 0); put("2138", 12.0, 0, 0, 0, 1, "x"); put("2638", 12.0, 0); ground(lambda x, y: 1.05 + 2.35 * core.sstep(.2, 5.8, np.where(np.asarray(x) < 6., x, np.where(np.asarray(x) < 12., 12.0 - x, x - 12.))), -.1, 18.0, 3.9, 14, .3)
    for k, x, y, r in (("0124", 7.0, -2.6, 0), ("0124_A", 1.1, -1.9, 0), ("0124_C", 12.4, -1.8, 0)): put(k, x, y, 0, r)
    scatter(("g0181", "g0185"), 40, (-6, 22, -6, -1.0), f, 5, lambda x, y: abs(y + 3.2) > 1.3); scatter(G_, 420, (-8, 26, -11, -.9), f, 15, lambda x, y: abs(y + 3.2) > 1.2); shot("gullies", (2.4, -10.4, 1.8), (10.2, 0, 1.4), 24, (10.0, -3.1, 0))
def hollows():
    """Mounds and hollows: soaked, dry and fallen in; three slabs of bedrock between them."""
    H = [("1636", -8.2, 0), ("2136", 0, 0), ("2636", 8.2, 0)]; f0 = lambda x, y: .10 * np.sin(np.asarray(x) * .4 + 1) * np.sin(np.asarray(y) * .5) * core.sstep(4.1, 6.5, np.abs(y))
    def f(x, y): return f0(x, y) - 2.4 * np.any([(np.abs(np.asarray(x) - a) < 3.42) & (np.abs(np.asarray(y) - b) < 3.42) for _, a, b in H], axis=0)
    start(); ground(f, -34, 34, -18, 26, .12); [put(k, x, y) for k, x, y in H]
    for k, x, y, r in (("1631", -8.6, 8.4, 0), ("2131", .4, 8.8, 0), ("2631", 9.4, 8.2, 0), ("1632", -11.6, -5.6, 0), ("2132", -3.6, -6.2, 10), ("2632", 5.4, -6.0, 0)): put(k, x, y, -.02, r)
    scatter(G_, 420, (-18, 18, -8, 13), f0, 12, lambda x, y: all(max(abs(x - a), abs(y - b)) > 3.6 for _, a, b in H) and away([(-8.6, 8.4, 3.9), (.4, 8.8, 3.9), (9.4, 8.2, 3.9), (-11.6, -5.6, 3.), (-3.6, -6.2, 3.6), (5.4, -6., 3.4)])(x, y)); shot("hollows", (15.0, -14.6, 6.6), (1.4, 1.2, -.2), 27, (3.9, -2.8, 0))
SCENES = dict(wetcliff=wetcliff, drycliff=drycliff, rockfall=rockfall, shelters=shelters, shore=shore, banks=banks, terraces=terraces, gullies=gullies, hollows=hollows)
if __name__ == "__main__":
    for n in PICK or SCENES: SCENES[n]()
