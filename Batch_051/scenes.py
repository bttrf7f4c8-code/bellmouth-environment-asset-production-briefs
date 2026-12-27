#!/usr/bin/env python3
"""Assembly pictures of Batch_051.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The water pieces come from source/Batch_051.blend. Ground, hills, paving and far water are stand-ins made for the picture. Grass and trees of Batch_007, the ordinary water set of Batch_003 and quay walls of
Batch_046 fill the gaps and are left out if those .blend files are not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
import numpy as np
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_051.blend"); QUICK = os.environ.get("ORRA_QUICK"); ME = {}; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
def other(n): return os.path.join(HERE, "..", f"Batch_{n}", "source", f"Batch_{n}.blend")
def mat(name, c0, c1, scale, rough=.95, bump=.4):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; p = next(n for n in T.nodes if n.type == "BSDF_PRINCIPLED"); c = T.nodes.new("ShaderNodeTexCoord"); t = T.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 8.; r = T.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .68; r.color_ramp.elements[0].color = (*c0, 1); r.color_ramp.elements[1].color = (*c1, 1); u = T.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; u.inputs["Distance"].default_value = .05; L = T.links
    L.new(c.outputs["Object"], t.inputs["Vector"]); L.new(t.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs["Base Color"]); L.new(t.outputs[0], u.inputs["Height"]); L.new(u.outputs["Normal"], p.inputs["Normal"]); p.inputs["Roughness"].default_value = rough; return m
def lib(n, keys, pre):
    if not os.path.exists(other(n)): return
    with bpy.data.libraries.load(other(n), link=False) as (a, b): b.meshes = [m for m in a.meshes if m.startswith("ORRA-") and m[5:9] in keys]
    for m in b.meshes: ME.setdefault(pre + m.name[5:9], m); pre or ME.setdefault(m.name[5:], m)
def start(libs=(), w=1280, h=720, samples=16, threads=2, exposure=.35):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear(); lib("007", ("0181", "0182", "0183", "0185", "0186", "0193"), "g"); lib("003", ("0141", "0146", "0147", "0157", "0159"), "")
    for n, keys in libs: lib(n, keys, "")
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name[5:]] = o.data; ME.setdefault(o.name[5:9], o.data)
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 6, threads) if QUICK else (w, h, samples, threads))); s = bpy.context.scene; s.view_settings.exposure = exposure; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    ME["earth"] = mat("SceneEarth", (.045, .052, .022), (.105, .100, .050), 1.6); ME["path"] = mat("ScenePath", (.16, .125, .085), (.24, .195, .14), 2.4); ME["wall"] = mat("SceneWall", (.30, .26, .20), (.42, .36, .28), 3., .9, .25); ME["pave"] = mat("ScenePave", (.20, .18, .15), (.30, .27, .22), 2.2, .85, .25); ME["far"] = mat("SceneFar", (.05, .06, .035), (.10, .10, .06), .15, 1., .2); ME["deep"] = mat("SceneDeep", (.018, .016, .012), (.030, .027, .020), 1.2); ME["sea"] = mat("SceneSea", (.022, .034, .036), (.040, .056, .056), .5, .16, .35); ME["sand"] = mat("SceneSand", (.20, .16, .11), (.27, .22, .155), 1.2)
def under(z=-9.): slab(-90, 90, -90, 90, z - .3, z, "deep")      # dark soil far below: small gaps between stand-in ground and pieces stay dark
def obj(name, me): o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
def ground(fn, x0, x1, y0, y1, step=.4, m="earth", hole=None):
    """Height-field ground; hole(x, y) = True leaves the cell out."""
    xs, ys = np.linspace(x0, x1, int(round((x1 - x0) / step)) + 1), np.linspace(y0, y1, int(round((y1 - y0) / step)) + 1); U, W = np.meshgrid(xs, ys, indexing="ij"); V = np.stack([U, W, fn(U, W) + 0 * U], -1).reshape(-1, 3); I = np.arange(U.size).reshape(U.shape); F = np.stack([I[:-1, :-1], I[1:, :-1], I[1:, 1:], I[:-1, 1:]], -1).reshape(-1, 4)
    if hole is not None: c = V[F].mean(1); F = F[~hole(c[:, 0], c[:, 1])]
    me = bpy.data.meshes.new("SceneGround"); me.from_pydata(V.tolist(), [], F.tolist()); me.materials.append(ME[m]); me.shade_smooth(); return obj("SceneGround", me)
def slab(x0, x1, y0, y1, z0, z1, m): P = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; me = bpy.data.meshes.new("SceneBox"); me.from_pydata(P, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (1, 5, 7, 3), (0, 2, 6, 4)]); me.materials.append(ME[m]); return obj("SceneBox", me)
def blocks(x0, x1, yf, z0, z1, h, seed, m="wall", d=.5):
    """Wall of loose blocks as a backdrop; front face at y = yf facing -Y."""
    g = np.random.default_rng(seed); z = z0
    while z < z1 - .02:
        x = x0 - g.uniform(0, .3); hh = min(h * g.uniform(.85, 1.15), z1 - z)
        while x < x1: w = g.uniform(.28, .62); slab(max(x, x0) + .004, min(x + w, x1) - .004, yf + g.uniform(0, .012), yf + d, z + .004, z + hh - .004, m); x += w
        z += hh
def put(k, x, y, z=0., yaw=0., s=1.):
    """Places the piece k; "1141" takes every mesh of that row (bed and water together)."""
    for n in ([q for q in ME if q.startswith(k + "_")] or [k]) if len(k) == 4 else [k]:
        if n in ME: o = obj("S_" + n, ME[n]); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Scale(s, 4)
def chain(keys, x=0., y=0., z=0., yaw=0.):
    """Rows of one family in a line, each on the downstream connection of the one before. keys = (row, (dx, dy, dz, turn in degrees))."""
    for k, (dx, dy, dz, turn) in keys: put(k, x, y, z, yaw); a = math.radians(yaw); x, y, z, yaw = x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a), z + dz, yaw + turn
    return x, y, z, yaw
def scatter(keys, n, box, fn, seed, keep=lambda x, y: True, s=(.8, 1.25)):
    g = np.random.default_rng(seed); keys = [k for k in keys if k in ME]
    for _ in range(n if keys else 0):
        x, y = g.uniform(box[0], box[1]), g.uniform(box[2], box[3])
        if keep(x, y): o = obj("S_g", ME[keys[g.integers(len(keys))]]); o.matrix_world = Matrix.Translation((x, y, float(fn(np.float64(x), np.float64(y))) - .02)) @ Matrix.Rotation(g.uniform(0, 6.28), 4, "Z") @ Matrix.Scale(g.uniform(*s), 4)
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 4000; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{OUT}/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
STR = (4., 0., 0., 0.); FALL = (4.2, 0., -3.52, 0.); BEND = (4.2426, 1.7574, 0., 45.); G_ = ("g0181", "g0181", "g0183", "g0193"); wav = lambda x, y, a=.10: a * np.sin(np.asarray(x) * .8 + .4) * np.sin(np.asarray(y) * .7)
def stream_land(xf, x1, bend=None, rise=.10):
    """Ground beside a stream along +X that drops 3.52 m at the lip xf (None = level); returns height and hole functions."""
    def f(x, y): y = np.asarray(y, float); lv = 0. if xf is None else np.interp(x, [xf + .2, xf + .9, xf + 1.3, xf + 1.9, xf + 4.2], [0, -.3, -2.2, -3.3, -3.52]); return lv + wav(x, y) * core.sstep(1.6, 3.4, np.abs(y)) + rise * np.maximum(np.abs(y) - 1.6, 0) ** 1.2
    w = lambda x: 1.40 if xf is None else np.where((x > xf + .10) & (x < xf + 4.1), 2.48, 1.40); return f, (lambda x, y: (np.abs(y) < w(x)) & (x > 0) & (x < x1))
def spate():
    """High water: stream bank-full, ford awash, fall in full flow."""
    start(); under(-9); chain((("1641", STR), ("1641", STR), ("1654", STR), ("1658", FALL), ("1641", STR), ("1641", STR))); f, h = stream_land(12, 24.2); g = lambda x, y: f(x, y) - .035 * core.sstep(1.75, 1.45, np.abs(y)); ground(g, -14, 36, -16, 18, .1, hole=h); scatter(G_, 640, (-4, 24, -5.5, 6), f, 3, lambda x, y: abs(y) > 1.75 and not 11.6 < x < 14.6); scatter(("g0185",), 26, (0, 22, -3.6, 3.6), f, 4, lambda x, y: abs(y) > 1.9 and not 11.6 < x < 14.6); shot("spate", (21.4, -3.9, -1.9), (12.4, .5, -1.7), 25, (17.6, -2.2, -3.46))
def drought():
    """Low water: gravel bars, point bar, the sunk ford."""
    start(); under(-6); x = 0.; put("2141_StreamLow_GravelBars", 0, 0); put("2141_StreamLow_WaterSurface", 0, 0); put("2154", 4, 0); put("2141_StreamLow_GravelBars", 8, 0); put("2141_StreamLow_WaterSurface", 8, 0); put("2142", 12, 0); c = math.sqrt(.5); [(put("2141_StreamLow_GravelBars", 16.2426 + 4 * i * c, 1.7574 + 4 * i * c, 0, 45), put("2141_StreamLow_WaterSurface", 16.2426 + 4 * i * c, 1.7574 + 4 * i * c, 0, 45)) for i in (0, 1)]
    def d_(x, y): x, y = np.asarray(x, float), np.asarray(y, float); v = -(x - 16.2426) * c + (y - 1.7574) * c; r = np.hypot(x - 12, y - 6); return np.where(x < 12, np.abs(y), np.where((x - 16.2426) * c + (y - 1.7574) * c > 0, np.abs(v), np.abs(r - 6)))
    f = lambda x, y: wav(x, y) * core.sstep(1.6, 3.4, d_(x, y)) + .07 * np.maximum(d_(x, y) - 1.8, 0) ** 1.2; g = lambda x, y: f(x, y) - .035 * core.sstep(1.75, 1.45, d_(x, y)); ground(g, -14, 34, -16, 22, .1, hole=lambda x, y: (d_(x, y) < 1.38) & (x > 0) & ((x - 16.2426) * c + (y - 1.7574) * c < 7.9)); scatter(G_, 520, (-4, 24, -5.5, 9), f, 13, lambda x, y: float(d_(x, y)) > 1.8); shot("drought", (.6, -4.2, 2.5), (9.6, .5, -.5), 27, (6.0, 2.2, .06))
def ferncliff():
    """Overgrown: tussock ford, fern cliff, sedge banks below."""
    start(); under(-9); chain((("2641", STR), ("2654", STR), ("2641", STR), ("2658", FALL), ("2641", STR), ("2654", STR))); f, h = stream_land(12, 24.2); g = lambda x, y: f(x, y) - .035 * core.sstep(1.75, 1.45, np.abs(y)); ground(g, -14, 36, -16, 18, .1, hole=h); scatter(G_, 760, (-4, 24, -5.5, 6), f, 23, lambda x, y: abs(y) > 1.7 and not 11.6 < x < 14.6 and not (x > 18.5 and -4.6 < y < -1.7 and abs(y + 3.6 + (22.6 - x) * -.4) < .9)); scatter(("g0185", "g0186"), 40, (0, 24, -4., 4.), f, 24, lambda x, y: abs(y) > 1.9 and not 11.6 < x < 14.6 and (x < 13 or y > 1.2)); [slab(12.0, 13.1, *sorted((k * 2.05, k * 2.60)), -4.4, -.30, "earth") for k in (-1, 1)]; shot("ferncliff", (22.6, -2.6, -2.0), (12.6, .3, -2.0), 27, (16.6, -3.0, float(f(16.6, -3.0)) - .02))
def quay(keys, n, x0): [put(keys[i % len(keys)], x0 + 4 * i, 0) for i in range(n)]; slab(x0 - 30, x0 + 4 * n + 30, .55, 14, -.3, -.012, "pave"); blocks(x0 - 6, x0 + 4 * n + 6, 7.5, 0, 4.4, .36, 6)
Q46 = (("046", ("1582", "2082", "2582", "1583", "1587")),)
def low_tide():
    """Foreshore at the foot of the quay at low water (2.4 m below the quay)."""
    start(Q46); under(-6); quay(("1582", "2082"), 7, -8); [put("2146", 8 * i, -4., -2.4) for i in (-1, 0, 1, 2)]; [put("0146_HarborWaterOpen", 8 * i, -4 - 8 * j, -2.4) for i in (-1, 0, 1, 2) for j in (1, 2, 3)]; slab(-400, 400, -400, -36, -3.2, -2.41, "sea"); slab(-60, 60, -36, 0, -5, -3.6, "deep"); shot("low_tide", (-5.6, -6.2, -.5), (3.4, -1.2, -1.75), 26, (3.6, .9, 0.))
def weed_quay():
    """Still corner of the harbour at mean water (1.6 m below the quay): weed on the wall and afloat."""
    start(Q46); under(-6); quay(("2082", "1582"), 7, -8); [put("2646", 8 * i, -4., -1.6) for i in (-1, 0, 1, 2)]; [put("0146_HarborWaterOpen", 8 * i, -4 - 8 * j, -1.6) for i in (-1, 0, 1, 2) for j in (1, 2, 3)]; slab(-400, 400, -400, -36, -3.2, -1.61, "sea"); slab(-60, 60, -36, 0, -5, -3.8, "deep"); shot("weed_quay", (-4.6, -5.0, .1), (3.0, -.6, -1.25), 26, (3.4, .9, 0.))
def shore(k, wl): [put(k, 4 * i, 0) for i in range(-5, 8)]; [put("0146_HarborWaterOpen", 8 * i, -6 - 8 * j, wl - .03) for i in range(-3, 6) for j in range(4)]; slab(-400, 400, -400, -33.9, -2., wl - .05, "sea"); ground(lambda x, y: -.012 + .05 * np.maximum(y - 2, 0) ** 1.3 + .05 * np.sin(x * .5) * np.sin(y * .7) * core.sstep(2.2, 4, y), -40, 50, 1.99, 24, .2, "sand")
def ebb():
    """Beach at the ebb: rippled flat, drying foam lines, a drained tide pool."""
    start(); under(-4); shore("2149", -.50); [put("2148", 4 * i, 0) for i in range(-5, 8)]; put("2147", 6.2, 1.3, -.02, 20); put("0147_TidalPoolRim", -3.2, 2.6, -.02, 110); put("0147_TidalPool_WaterSurface", -3.2, 2.6, -.02, 110); scatter(G_, 260, (-14, 24, 5.2, 11), lambda x, y: .05 * max(y - 2, 0) ** 1.3, 7); shot("ebb", (-3.0, -2.6, 1.25), (6.0, .8, -.35), 26, (3.2, .2, -.10))
def dune():
    """Dune foot with marram, the weed line and a tide pool full of kelp."""
    start(); under(-4); shore("2649", -.30); [put("2648", 4 * i, 0) for i in range(-5, 8)]; put("2647", 7.4, -.9, -.05, 35); scatter(G_, 620, (-14, 26, 2.3, 9), lambda x, y: .05 * max(y - 2, 0) ** 1.3, 7); shot("dune", (-2.6, -2.7, 1.2), (6.0, .6, -.1), 27, (2.8, -.35, -.28))
def slip():
    """Canal whose wall has slumped, between whole lengths of the ordinary canal edge."""
    start(); under(-4); [put("2657" if i in (0, 3) else "0157", 4 * i, 0) for i in range(-3, 7)]; [put("0157" if i != 1 else "2657", 4 * i + 4, -8.2, 0, 180) for i in range(-3, 7)]; slab(-60, 60, -6.2, -1.99, -1.9, -1.7, "deep"); [put("0157_CanalEdge_WaterSurface", 4 * i, -2.0 - 2.0 * j) for i in range(-3, 7) for j in (1, 2)]; ground(lambda x, y: -.014 + 0 * x, -30, 40, 1.19, 12, .5, "path"); ground(lambda x, y: -.014 + .03 * np.maximum(-y - 9.6, 0) + .04 * np.sin(x) * np.sin(y), -30, 40, -24, -9.38, .3); scatter(G_, 420, (-12, 22, -14, -9.6), lambda x, y: 0., 5); scatter(G_, 90, (-8, 18, 1.3, 2.0), lambda x, y: -.02, 6); blocks(-16, 30, 6.2, 0, 3.4, .34, 8); shot("slip", (-1.4, -4.6, 1.1), (3.6, .5, -.25), 27, (5.2, .62, 0.))
def old_mill():
    """Abandoned millrace beside its old wall."""
    start(); under(-4); put("2659", 0, 0); [put("0159_Millrace_WaterSurface", 0, 40)]; slab(-9, 0, -.86, .86, -1.3, -.83, "deep"); slab(4, 14, -.86, .86, -1.3, -.84, "deep"); slab(-9, 0, -.45, .45, -1., -.472, "sea"); slab(4, 14, -.45, .45, -1., -.622, "sea"); [slab(a, c, s * .45, s * .84, -1.2, -.004, "wall") for a, c in ((-9, 0), (4, 14)) for s in (-1, 1)]; f = lambda x, y: -.012 + .03 * np.sin(x * .9) * np.sin(y * .8) * core.sstep(1., 2.4, np.abs(y)) + .05 * np.maximum(-y - 3, 0); ground(f, -12, 18, -14, 14, .1, hole=lambda x, y: (np.abs(y) < .81) & (x > -9) & (x < 14)); scatter(G_, 420, (-6, 12, -6.5, -1.0), f, 9); scatter(G_, 120, (-6, 12, .95, 2.0), f, 10); blocks(-3.4, 9.5, 2.1, 0, 4.0, .34, 5); shot("old_mill", (5.9, -3.4, 1.7), (2.1, .1, .1), 26, (-.8, -1.6, 0.))
def grotto():
    """Moss grotto with its runnel, the lily pond in front, a turf puddle."""
    start(); under(-4); put("2653", 0, 0); put("2641", 0, 40); put("2644", 3.6, -3.4); put("2651_PuddleGreen_TurfRing", -3.0, -3.6, 0, 20); put("2651_PuddleGreen_GrassEdge", -3.0, -3.6, .012, 20)
    f = lambda x, y: 1.0 * core.sstep(.6, 2.2, y) * core.sstep(1.6, 2.6, np.hypot(x, np.asarray(y))) + .5 * core.sstep(2.2, 6, y) + .05 * wav(x, y, 1.) * core.sstep(-1, 1.5, y) + .03 * np.maximum(np.abs(x) - 5, 0); g = lambda x, y: f(x, y) - .012 - .25 * core.sstep(2.35, 1.6, np.hypot(x, y)) * (np.asarray(y) > .1); ground(g, -16, 16, -14, 16, .1, hole=lambda x, y: ((np.hypot(x, y) < 1.62) & (y > -.35)) | ((np.abs(x) < .34) & (y > -1.2) & (y < .2)) | (np.hypot(x - 3.6, y + 3.4) < 1.60)); slab(-.4, .4, -9, -1.2, -.4, -.12, "deep"); scatter(G_, 520, (-8, 8, -8, 5), f, 5, lambda x, y: math.hypot(x, y) > 2.4 and math.hypot(x - 3.6, y + 3.4) > 2.05 and not (abs(x) < .55 and y < 0) and math.hypot(x + 3, y + 3.6) > 1.6); shot("grotto", (-2.6, -6.6, 1.6), (.8, -.4, .45), 25, (1.3, -1.9, 0.))
SC = {f.__name__: f for f in (ferncliff, spate, drought, low_tide, weed_quay, ebb, dune, slip, old_mill, grotto)}
if __name__ == "__main__":
    for n in PICK or SC: SC[n]()
