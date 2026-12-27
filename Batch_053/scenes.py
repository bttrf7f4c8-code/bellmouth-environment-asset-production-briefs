#!/usr/bin/env python3
"""Assembly pictures of Batch_053.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The plants come from source/Batch_053.blend. Ground, water, rock ledges, walls, rails and paving are stand-ins made for the picture; some plants between them are from Batch_007 and
are left out if that .blend is not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
from tree_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_053.blend"); GRASS = os.path.join(HERE, "..", "Batch_007", "source", "Batch_007.blend"); OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews"); ME = {}; QUICK = os.environ.get("ORRA_QUICK")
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
    ME["earth"] = mat("SceneEarth", (.045, .052, .022), (.105, .100, .050), 1.6); ME["dry"] = mat("SceneDry", (.052, .054, .024), (.120, .100, .050), 1.8); ME["path"] = mat("ScenePath", (.16, .125, .085), (.24, .195, .14), 2.4); ME["wall"] = mat("SceneWall", (.30, .26, .20), (.42, .36, .28), 3., .9, .25); ME["pave"] = mat("ScenePave", (.17, .16, .145), (.27, .25, .22), 2., .8, .2); ME["water"] = mat("SceneWater", (.020, .034, .036), (.024, .040, .042), 1.3, .07, .05); ME["iron"] = mat("SceneIron", (.03, .05, .04), (.05, .07, .055), 6., .5, .1); ME["rock"] = mat("SceneRock", (.20, .175, .135), (.34, .295, .225), 1.7, .85, .5); ME["sand"] = mat("SceneSand", (.200, .182, .150), (.285, .258, .210), 2.2, .95, .25); ME["bark"] = mat("SceneBark", (.07, .05, .035), (.14, .10, .07), 5., .9, .5)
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
    s.render.filepath = f"{OUT}/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
hill = lambda k, A_=.35: (lambda x, y: A_ * np.sin(np.asarray(x) * .5 + k) * np.cos(np.asarray(y) * .4 + k * 2) + .3 * A_ * np.sin(np.asarray(x) * 1.7 + k) * np.sin(np.asarray(y) * 2.1))

def ledges(x0, x1, tops, seed, y0=0., d=2.6, z0=-.4):
    """Stepped rock: tops = [(front y, z), ...] from low to high; every step is a row of irregular blocks with its front at y."""
    g = np.random.default_rng(seed); lo = z0
    for y, z in tops:
        x = x0 - g.uniform(0, .5)
        while x < x1: w = g.uniform(.7, 1.9); slab(x + .006, x + w - .006, y + g.uniform(0, .03), y + d, lo, z + g.uniform(-.004, .002), "rock"); x += w
        lo = z - .3
def rail(x0, x1, y, z0=0., posts=True):
    me = post(0, 0, 0, x1 - x0, .030, "iron"); me.matrix_world = Matrix.Translation((x0, y, z0 + .95)) @ Matrix.Rotation(math.pi / 2, 4, "Y"); me2 = post(0, 0, 0, x1 - x0, .018, "iron"); me2.matrix_world = Matrix.Translation((x0, y, z0 + .45)) @ Matrix.Rotation(math.pi / 2, 4, "Y")
    for x in np.arange(x0, x1 + .1, 2.): post(float(x), y, z0, z0 + .95, .028, "iron", .024)

def drip():
    """Wet rock face: everything that hangs from ledges, in steps of rock with a pool at the foot."""
    start(); f = lambda x, y: .05 * np.sin(np.asarray(x) * 1.3) * np.sin(np.asarray(y) * 1.1) - .30 * core.sstep(.2, -.6, np.asarray(y) + 2.2) ; ground(f, -9, 9, -9, 1.2, .2); slab(-9, 9, -9, -2.2, -.5, -.12, "water"); ledges(-6, 6.5, ((.0, .55), (.55, 1.35), (1.05, 2.45), (1.45, 3.6)), 5)
    slab(-1.6, 2.6, .10, 1.6, 2.45, 2.75, "rock")                                                                                                    # overhanging slab for the fern curtain
    for k, x, y, z, r in (("1689", -3.6, .55, 1.35, 0), ("1681", -2.0, 1.05, 2.45, 0), ("1687", 1.2, .55, 1.35, 0), ("1681", 3.6, .55, 1.35, 0), ("1689", -.9, .0, .55, 0), ("1687", -4.4, .0, .55, 0), ("1689", 4.7, 1.05, 2.45, 0), ("1688", 2.5, -.75, 0, 0), ("1684", -2.3, -.75, 0, 20), ("1684", 3.7, -.65, 0, 160), ("1692", -.2, -.8, 0, 0), ("1694", -1.3, -1.0, 0, 0), ("1693", .9, -.65, 0, 0), ("1691", -3.4, -2.1, -.02, 30), ("1682", 1.6, -3.4, -.12, 0), ("1686", -4.6, -2.7, -.12, 0), ("1686", 4.4, -2.8, -.12, 90)): put(k, x, y, z + (float(f(x, y)) if z == 0 else 0), r)
    put("1685", .5, .10, 2.45); put("1690", 5.2, .30, .56, 0); scatter(("g0185", "g0184", "g0185"), 34, (-5.5, 5.5, -1.7, -.35), f, 5, lambda x, y: all(math.hypot(x - a, y - c) > .8 for a, c in ((2.5, -.75), (-2.3, -.75), (-.2, -.8), (.9, -.65), (-1.3, -1.), (-3.4, -2.1)))); scatter(("g0185", "g0181"), 30, (-5.5, 6, 1.7, 3.2), lambda x, y: 3.6, 6); shot("drip", (.4, -6.2, 1.55), (.25, 1, 1.15), 28, (2.0, -1.75, float(f(2.0, -1.75))))
def shade():
    f0 = hill(4.4, .14); f = lambda x, y: f0(x, y) + .09 * np.clip(np.abs(np.asarray(x) - .2) - .8, 0, 9) ** 1.5; start(); ground(f, -9, 9, -7, 18, .3)
    for x, y, r in ((-3.1, 3.0, .32), (3.4, 4.4, .40), (-2.0, 7.4, .34), (2.6, 8.8, .30), (-4.8, 6.4, .4), (5.0, 2.0, .34), (.2, 12., .38)): post(x, y, -.5, 9, r, "bark", r * .75)
    for k, x, y, r in (("1695", -2.7, 1.3, 0), ("1695", 3.6, 2.2, 140), ("1684", -1.4, .2, 0), ("1684", 1.9, 1.2, 80), ("1684", -1.9, 4.6, 200), ("1692", 1.5, -.5, 0), ("1692", -.9, 2.0, 0), ("1692", 2.2, 3.6, 0), ("1693", -2.2, -.7, 0), ("1693", 1.0, 2.9, 0), ("1694", .3, -.9, 0), ("1694", 2.9, .2, 0), ("1699", -.5, .7, 30), ("1683", 2.9, -1.0, 0), ("1688", -3.4, -.4, 0), ("2685", -1.0, 3.4, 0), ("2684", 1.6, 4.9, 0), ("1691", .2, 1.6, 0)): put(k, x, y, float(f(x, y)) - .01, r)
    scatter(("g0185", "g0185", "g0184"), 85, (-6, 6, .8, 12), f, 8, lambda x, y: abs(x - .2) > 1.5); shot("shade", (.3, -4.6, 1.3), (.1, 3, .75), 28, (.5, 6.2, float(f(.5, 6.2))))
def fen():
    f = lambda x, y: -.02 - .28 * core.sstep(.4, -1.6, np.asarray(y) + .5 * np.sin(np.asarray(x) * .6)) + .30 * core.sstep(2.5, 7, y); start(); ground(f, -14, 14, -9, 20, .25); slab(-40, 40, -40, 6, -.6, .012, "water")
    for i, (x, y, r) in enumerate(((-2.4, 1.6, 0), (.6, 2.2, 90), (3.4, 1.4, 180), (-.9, 4.4, 200), (2.3, 4.6, 30), (-4.6, 3.8, 120), (5.4, 3.9, 60))): put("1700", x, y, float(f(x, y)), r)
    for k, x, y, r in (("1686", -3.6, -.6, 0), ("1686", -4.9, .1, 90), ("1686", 3.9, -.9, 40), ("1686", 5.2, -.2, 170), ("1691", -1.7, -.4, 0), ("1691", 2.2, -.2, 140), ("2186", 6.6, .9, 0), ("2682", -6.6, 1.4, 0), ("1682", .2, -1.9, 0)): put(k, x, y, .012, r)
    scatter(("g0182", "g0181"), 150, (-9, 9, 5.6, 12), f, 7); shot("fen", (.3, -5.2, 1.35), (.3, 2.6, .35), 27, (-1.4, 6.6, float(f(-1.4, 6.6))))
def rails():
    """Quay railing with the three vines, wall top with the tree ivy, gutter with leaf dam, leaf ripples on the paving."""
    start(); g = np.random.default_rng(3); y = -3.
    while y < 2.9:
        x = -7. - g.uniform(0, .5); d = .52
        while x < 8: w = g.uniform(.5, .95); (slab(x + .012, min(x + w, 8) - .012, y + .012, y + d - .012, -.2, g.uniform(-.004, .002), "pave") if not 1.55 < y + .2 < 2.05 else None); x += w
        y += d
    slab(-7, 8, -3, 3, -.3, -.03, "earth"); courses(-7, 8, 3., 0, 2.1, .25, 1, d=.45); slab(-7, 8, 2.95, 3.5, 2.1, 2.2, "pave"); slab(-3.6, -1.6, 2.45, 3.0, 0, 1.0, "pave"); put("2196", -2.6, 2.45, 1.0); put("2696", 2.6, 3.0, 0); put("1696", 6.0, 3.0, 2.1); put("2187", .4, 3.15, 2.2)
    rail(-6, 6, -.2); [put(k, x, -.2, 0) for k, x in (("1697", -6), ("1697", -4), ("2197", 2), ("2197", 4), ("2697", -2), ("2697", 0))]; put("2198", 1.4, .9, 0); put("1698", -2.4, 1.78, -.10); put("2698", -5.0, 2.6, 0); shot("rails", (-.9, -4.6, 1.7), (.0, 1, .95), 27, (-3.6, .8, 0))
def headland():
    """Cliff top over the sea; the wind comes from -X."""
    f0 = hill(1.9, .15); f = lambda x, y: f0(x, y) - np.where(np.asarray(y) > 7.5, (np.asarray(y) - 7.5) * 1.2, 0); start(); ground(f, -14, 16, -7, 20, .3, "dry"); slab(-300, 300, 14, 700, -9.2, -9., "water")
    for k, x, y, r in (("2181", -2.2, -.4, 0), ("2181", 3.7, 2.4, 5), ("2183", 1.1, -1.4, 40), ("2184", -.6, 1.0, 0), ("2184", 2.6, 3.9, 8), ("2188", 1.6, .6, 0), ("2191", -3.6, 1.7, 0), ("2191", 4.8, .6, 0), ("2192", .3, -.6, 0), ("2193", -1.5, -1.5, 0), ("2193", 3.2, -.7, 0), ("2194", -1.7, 2.9, 0), ("2194", .9, 2.7, 0), ("2194", 4.6, 3.6, 0), ("2195", -4.6, 5.2, 0), ("2195", 5.6, 5.6, 0), ("2200", .4, 5.4, 0), ("2200", -2.6, 5.7, 0), ("2200", 3.4, 6.0, 0), ("2190", -4.9, .2, 0), ("2189", 2.6, 1.2, 0), ("2193", -.4, 3.9, 0)): put(k, x, y, float(f(x, y)) - .015, r)
    scatter(("g0183",), 60, (-7, 8, 1.5, 7.2), f, 12); shot("headland", (.3, -5.6, 1.35), (.4, 2, .45), 27, (.2, 7.0, float(f(.2, 7.0))))
def beach():
    f = lambda x, y: .10 * np.clip(np.asarray(y), -6, 5) + .03 * np.sin(np.asarray(x) * 1.1) * np.sin(np.asarray(y) * .9) + .5 * core.sstep(4, 6.5, y); start(); ground(f, -14, 14, -8, 20, .25, "sand"); slab(-40, 40, -40, -1.9, -1., -.21, "water")
    for i in range(3): lay("2199", -4.4 + 3.1 * i, .1, f, 0, .005)
    for i in range(5): put("2182", -5. + 2 * i, 6.0, float(f(-5 + 2 * i, 6.)), 0)
    for k, x, y, r in (("2186", 4.9, -2.1, 0), ("2186", 6.2, -1.7, 20), ("2181", -2.7, 3.6, 0), ("2181", 2.4, 4.2, 6), ("2183", 1.2, 1.7, 0), ("2191", 4.4, 3.4, 0), ("2193", -.5, 4.6, 0), ("2187", -4.8, 3.2, 0)): put(k, x, y, float(f(x, y)) if k != "2186" else -.21, r)
    scatter(("g0181", "g0183"), 90, (-9, 9, 6.4, 11), f, 9); shot("beach", (.0, -4.6, 1.4), (.2, 2.6, .5), 27, (-1.0, 2.3, float(f(-1.0, 2.3))))
def dryslope():
    """The same slope out of season."""
    f0 = hill(2.6, .14); f = lambda x, y: f0(x, y) + .16 * np.clip(np.asarray(y), -4, 12); start(); ground(f, -14, 14, -6, 18, .3, "dry")
    for k, x, y, r in (("2694", -1.6, 1.3, 0), ("2694", 1.4, 2.2, 90), ("2694", -3.4, 3.2, 200), ("2694", 3.6, 3.7, 40), ("2695", 3.6, 1.2, 0), ("2695", -3.8, 5.6, 120), ("2683", .1, .2, 0), ("2683", -2.8, .3, 90), ("2683", 2.3, .2, 200), ("2683", -.4, 3.2, 60), ("2681", 1.1, -.6, 0), ("2681", -1.3, -.4, 90), ("2681", 2.9, 5.2, 30), ("2691", -.5, 2.0, 0), ("2691", 2.6, 3.0, 120), ("2692", -.1, -.9, 0), ("2692", -2.1, 2.5, 80), ("2693", .4, 4.4, 0), ("2693", -1.4, 4.6, 100), ("2690", 2.0, -.8, 0), ("2688", -2.2, -1.1, 0)): put(k, x, y, float(f(x, y)) - .02, r)
    lay("2687", .7, -1.35, f, 0, 0); lay("2689", -.9, -1.5, f, 0, .005); scatter(("g0183", "2683", "2681"), 150, (-8, 9, 3.0, 12), f, 12); shot("dryslope", (.2, -4.9, 1.05), (.3, 1.6, .60), 28, (.7, 7.0, float(f(.7, 7.0))))
def harvest():
    """Mown meadow, cut reed bed and the wood edge with a fallen branch."""
    f = lambda x, y: .02 * np.sin(np.asarray(x)) * np.sin(np.asarray(y)) - .25 * core.sstep(-1.9, -3.0, np.asarray(y)); start(); ground(f, -16, 16, -9, 26, .3); slab(-40, 40, -40, -2.3, -.6, -.14, "water")
    for i in range(4):
        for j in range(3): put("2700", -4.4 + 2.8 * i, 1.2 + 2.34 * j, float(f(-4.4 + 2.8 * i, 1.2 + 2.34 * j)), 0)
    for x, r in ((-3.4, 0), (-1.4, 0), (.6, 0)): put("2686", x, -1.75, -.10, r)
    for k, x, y, r in (("2682", 3.6, -2.3, 0), ("2682", 4.9, -1.9, 100), ("2682", -5.8, -2.2, 60), ("2699", 2.9, -.75, 15), ("2698", 5.2, .2, 0), ("2684", 4.6, -.7, 0), ("2685", 5.9, 1.2, 0)): put(k, x, y, (-.14 if k == "2682" else float(f(x, y))), r)
    scatter(("g0182", "g0193", "g0181"), 260, (-10, 10, 7.6, 13), f, 5); shot("harvest", (.4, -6.0, 1.7), (.3, 2, .3), 27, (1.4, 3.9, float(f(1.4, 3.9))))
ALL = dict(drip=drip, shade=shade, fen=fen, rails=rails, headland=headland, beach=beach, dryslope=dryslope, harvest=harvest)
if __name__ == "__main__":
    for n in (PICK or ALL): ALL[n]()
