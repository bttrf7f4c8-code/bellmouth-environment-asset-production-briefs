#!/usr/bin/env python3
"""Assembly pictures of Batch_033.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The water pieces come from source/Batch_033.blend. Flat ground, hills and far water are stand-ins made for the picture. Grass and trees of Batch_007 and terrain of Batch_002 and Batch_032 fill
the gaps and are left out if those .blend files are not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
import numpy as np
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_033.blend"); QUICK = os.environ.get("ORRA_QUICK"); ME = {}; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
def other(n): return os.path.join(HERE, "..", f"Batch_{n}", "source", f"Batch_{n}.blend")
def mat(name, c0, c1, scale, rough=.95, bump=.4):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; p = next(n for n in T.nodes if n.type == "BSDF_PRINCIPLED"); c = T.nodes.new("ShaderNodeTexCoord"); t = T.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = 8.; r = T.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[1].position = .68; r.color_ramp.elements[0].color = (*c0, 1); r.color_ramp.elements[1].color = (*c1, 1); u = T.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; u.inputs["Distance"].default_value = .05; L = T.links
    L.new(c.outputs["Object"], t.inputs["Vector"]); L.new(t.outputs[0], r.inputs[0]); L.new(r.outputs[0], p.inputs["Base Color"]); L.new(t.outputs[0], u.inputs["Height"]); L.new(u.outputs["Normal"], p.inputs["Normal"]); p.inputs["Roughness"].default_value = rough; return m
def lib(n, keys, pre):
    if not os.path.exists(other(n)): return
    with bpy.data.libraries.load(other(n), link=False) as (a, b): b.meshes = [m for m in a.meshes if m.startswith("ORRA-") and m[5:9] in keys]
    for m in b.meshes: ME.setdefault(pre + m.name[5:9], m)
def start(libs=(), w=1280, h=720, samples=16, threads=2, exposure=.35):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear(); lib("007", ("0181", "0182", "0183", "0185", "0186", "0193"), "g")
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
STR = (4., 0., 0., 0.); G_ = ("g0181", "g0181", "g0183", "g0193"); B45 = (14 * math.sin(math.pi / 4), 14 - 14 * math.cos(math.pi / 4), 0., 45.)

def rill():
    """Narrow family in a row: spring, turf banks, bend, ford, riffle, cascade."""
    start(); under(-4.2); chain((("0653", (0, 0, 0, 0)), ("0641", STR), ("0654", STR), ("0656", STR), ("0658", (4, 0, -2, 0)), ("0660", (4, 0, -.35, 0)), ("0641", STR)))
    lv = lambda x: np.interp(x, [-30, 0, 12.5, 13.6, 15, 16, 18, 20, 30], [1.6, 0, 0, -.45, -1.6, -2., -2.05, -2.35, -2.5]); f = lambda x, y: lv(x) + .10 * np.sin(x * .8) * np.sin(y * .7) * core.sstep(.9, 2.5, np.abs(y)) + .10 * np.maximum(np.abs(y) - 1.5, 0) ** 1.2 * core.sstep(1.5, 4., np.abs(y)) + .02 * np.abs(y)
    g = lambda x, y: f(x, y) - .03 * core.sstep(1.6, .9, np.abs(y)); ground(g, -16, 26, -12, 14, .125, hole=lambda x, y: ((x > -2.9) & (x < 24) & (np.abs(y) < np.interp(x, [12.1, 12.7, 13.1, 15.0, 15.4, 15.9], [.72, .78, 1.12, 1.12, .78, .72])))); scatter(G_, 700, (-8, 24, -5, 6), f, 3, lambda x, y: abs(y) > 1.45); scatter(("g0185",), 14, (-6, 22, -3, 3), f, 4, lambda x, y: abs(y) > 1.6); shot("rill", (19.4, -4.4, .2), (8.6, .5, -.55), 26, (9.6, -1.35, .02))
def valley():
    """Wide family: straight reach, bend, wagon ford, gravel island, weir with chute."""
    start(); under(-4.5); e = chain((("1141", (8, 0, 0, 0)), ("1154", (8, 0, 0, 0)), ("1142", B45), ("1156", (8, 0, 0, 0)), ("1160", (8, 0, -1.2, 0)), ("1141", (8, 0, 0, 0)))); c = math.sqrt(.5); ex, ey = 16 + B45[0], B45[1]
    def st(x, y): u, v = (x - ex) * c + (y - ey) * c, -(x - ex) * c + (y - ey) * c; r = np.hypot(x - 16, y - 14); an = np.arctan2(x - 16, 14 - y); return np.where(x < 16, np.abs(y), np.where((an < math.pi / 4) & (an > 0), np.abs(14 - r), np.abs(v))), u
    def f(x, y): d, u = st(np.asarray(x, float), np.asarray(y, float)); return -1.2 * core.sstep(10.6, 14.4, u) + .012 * np.maximum(d - 5, 0) ** 1.6 + .10 * np.sin(np.asarray(x) * .5) * np.sin(np.asarray(y) * .6) * core.sstep(5.5, 8., d)
    g = lambda x, y: f(x, y) - .035 * core.sstep(5.6, 4.9, st(np.asarray(x, float), np.asarray(y, float))[0]); ground(g, -14, 60, -26, 50, .2, hole=lambda x, y: (st(x, y)[0] < 4.86) & (x > 0) & (st(x, y)[1] < 31.9)); scatter(G_, 900, (4, 40, -10, 26), f, 3, lambda x, y: 5.3 < float(st(x, y)[0]) < 12); shot("valley", (10.4, -9.6, 5.0), (21.5, 4.5, -.4), 24, (19.6, -5.05, .02))
def falls():
    """River fall between straight reaches."""
    start(); under(-8.); chain((("1141", (8, 0, 0, 0)), ("1158", (8, 0, -4.5, 0)), ("1156", (8, 0, 0, 0)), ("1141", (8, 0, 0, 0)))); lv = lambda x: np.interp(x, [0, 10.8, 11.8, 13.4, 15.2, 16], [0, 0, -.9, -2.6, -4.3, -4.5]); f = lambda x, y: lv(x) + .16 * np.maximum(np.abs(y) - 5.2, 0) ** 1.15 + .12 * np.sin(x * .7) * np.sin(y * .6) * core.sstep(5.5, 7.5, np.abs(y))
    g = lambda x, y: f(x, y) - .035 * core.sstep(5.7, 5., np.abs(y)); ground(g, -12, 40, -22, 22, .2, hole=lambda x, y: (x > 0) & (np.abs(y) < np.where((x > 9.6) & (x < 14.8), 5.30, 4.86))); scatter(G_, 700, (4, 32, -11, 11), f, 5, lambda x, y: abs(y) > 5.7); scatter(("g0185",), 40, (9, 24, -8, 8), f, 6, lambda x, y: abs(y) > 5.8); shot("falls", (24.6, -4.7, -2.6), (11.5, .4, -2.3), 26, (17.2, -5.5, -4.47))
def spring():
    """Spring house after the owner's concept picture, with the first metres of the rill."""
    start(); under(-4.); put("1153", 0, 0); put("0641", 0, -5.4, 0, -90); f = lambda x, y: .14 * np.maximum(np.abs(x) - 5, 0) ** 1.2 + np.where(np.asarray(y) > .2, .9 * core.sstep(.2, 3.5, y) * core.sstep(4.6, 7.5, np.abs(x)) + 4.0 * core.sstep(2.4, 4.2, y), 0) + .05 * np.sin(x * .9) * np.sin(y * .8)
    ground(lambda x, y: f(x, y) - .03 * core.sstep(5.6, 4.9, np.abs(x)) * (np.asarray(y) < .3), -20, 20, -20, 16, .125, hole=lambda x, y: ((np.abs(x) < 4.86) & (y > -5.38) & (y < 2.8)) | ((np.abs(x) < .74) & (y <= -5.38) & (y > -9.4))); scatter(G_, 420, (-10, 10, -11, 0), f, 5, lambda x, y: (abs(x) > 5.2 or y < -5.7) and abs(x) > 1.1); scatter(("g0185",), 26, (-9, 9, 2.8, 5), f, 6); shot("spring", (-1.4, -7.4, 1.5), (.5, 0., 1.35), 24, (2.0, -.72, 0.))
def beach():
    """Cusp beach, surf, breaker row and the open harbour sheet."""
    start(libs=(("032", ("1137", "1122")),)); [put("1149", 12 * i, 0) for i in (-2, -1, 0, 1, 2)]; [put("1148_SurfFoam_16m", 16 * i - 6, -.95, -.885) for i in (-1, 0, 1)]; [put("1148_BreakerRow_16m", 16 * i, -5.6, -.95) for i in (-2, -1, 0, 1, 2)]; [put("1146_HarbourWater_Swell32m", 32 * i - 16, -5.75 - 32 * (j + 1), -.925) for i in (-2, -1, 0, 1, 2) for j in (0, 1, 2)]; [put("0147", x, 3.2, .0) for x in ()]
    slab(-900, 900, -7.5, -2.96, -1.5, -.962, "sea"); [put("1149_CuspBeach_WaterSurface", 12 * i + 12, -6.45, -.003, 180) for i in range(-3, 5)]                          # calm water up to the breaker row; the swell sheet begins under the breaker
    slab(-900, 900, -900, -101.6, -4.2, -.95, "sea"); slab(-900, 900, -900, -3.3, -4.6, -4.2, "deep"); ground(lambda x, y: np.interp(y, [-26, -3.4], [-4.1, -1.62]), -60, 80, -26, -3.4, 1., "sand"); ground(lambda x, y: -.03 + .05 * core.sstep(3.3, 4., y) + .22 * np.maximum(y - 3.5, 0) ** .9 + .10 * np.sin(x * .5) * np.sin(y * .7) * core.sstep(3.6, 5, y), -40, 50, 3.30, 26, .2); scatter(G_, 420, (-12, 26, 3.7, 9), lambda x, y: .02 + .22 * max(y - 3.5, 0) ** .9, 7); shot("beach", (-6.2, .9, 1.25), (6.5, -2.2, -.55), 25, (3.4, .4, -.55))
def works():
    """Mill race with rack gates, the launder over it, the spillway behind."""
    start(); under(-4.); put("1159", 0, 0); slab(-9, 0, -1.62, 1.62, -1.6, -1.36, "deep"); slab(-9, 0, -1.55, 1.55, -1.3, -.35, "sea"); slab(6, 16, -1.55, 1.55, -1.7, -.96, "sea"); [slab(a, c, s * 1.55, s * 2.35, -1.7, .004, "wall") for a, c in ((-9, 0), (6, 16)) for s in (-1, 1)]
    [put("0659_MillLaunder_" + k, x, 3.6) for x, k in ((-4., "Trestle"), (-4., "WaterSurface"), (0., "Trestle"), (0., "WaterSurface"), (4., "GateSpout"), (4., "SpoutWater"))]; put("0652", 1.2, -3.1)
    f = lambda x, y: .03 * np.sin(x * .9) * np.sin(y * .8) * core.sstep(2.2, 3.4, np.abs(y)) + .10 * np.maximum(np.asarray(y) - 6, 0); ground(f, -14, 18, -14, 24, .2, "path", hole=lambda x, y: (np.abs(y) < 1.72) & (x > -9)); scatter(G_, 260, (-8, 14, 5.2, 11), f, 9); scatter(G_, 40, (-6, 12, -7.5, -5), f, 10); blocks(7.2, 14.5, 5.4, 0, 4.6, .34, 5)
    shot("works", (8.9, -5.6, 2.15), (2.4, .9, .75), 25, (3.31, -.95, .10))
def square():
    """Civic basin on a square with the seat-step drain and the yard puddle."""
    start(); put("1144", 0, 0); [put("1143", -10 + 4 * i, -8.4) for i in range(6)]; put("1151_YardPuddle_Islands", 7.4, 1.4, .004, 20); ground(lambda x, y: 0 * x, -30, 30, -24, 9, .5, "pave", hole=lambda x, y: (np.abs(y + 8.4) < 3.3) & (x > -10) & (x < 14)); slab(-10.3, -10, -11.8, -5, -1.8, -.01, "wall"); slab(14, 14.3, -11.8, -5, -1.8, -.01, "wall")
    blocks(-16, 18, 9, 0, 4.2, .34, 4); shot("square", (-6.8, -11.0, 1.75), (1.4, 0, .5), 25, (2.4, -3.6, 0))
def cistern():
    """Under the arcade of the water hall."""
    start(exposure=.5); put("1145", 0, 0); g = [(-9, -4.4, -7, 7), (4.4, 9, -7, 7), (-4.4, 4.4, -7, -3.1), (-4.4, 4.4, 3.1, 7)]; [slab(a, c, p, q, -.2, -.006, "pave") for a, c, p, q in g]; blocks(-9, 9, 5.2, 0, 4.2, .36, 6); [slab(x, x + .22, -3.4, 5.4, 3.41, 3.63, "path") for x in np.arange(-4.3, 4.4, 1.05)]; shot("cistern", (-3.9, -4.3, 1.75), (.7, .4, .55), 21, (3.7, 3.4, 0))
def canal():
    """Canal wall with the mooring stair, the timber edge opposite and a reed bank."""
    start(); under(-3.); [put("1157", 8 * i, 0) for i in (-1, 0, 1, 2, 3)]; slab(32, 60, -2.99, 1.5, -2.2, -.505, "far"); slab(-60, 60, -12, -2.98, -2.2, -.505, "far"); [put("0657", 4 * i + 4, -7.0, 0, 180) for i in range(-3, 8)]; ground(lambda x, y: 0 * x, -30, 40, 1.5, 12, .5, "pave"); ground(lambda x, y: .04 * np.sin(x) * np.sin(y * .8), -30, 40, -24, -8.2, .4); scatter(G_, 300, (-12, 22, -16, -8.6), lambda x, y: 0., 5); blocks(-20, 40, 7.5, 0, 3.6, .34, 8); shot("canal", (-1.6, -5.4, 1.35), (5.0, .4, -.15), 26, (3.4, .55, -.36))
def marsh():
    """Reed marsh modules with the flooded causeway through them."""
    start(); under(-1.4); [put("1155", 8 * i, 5.12) for i in (-2, -1, 0, 1, 2)]; [put("1155", 8 * i + 3, -5.12) for i in (-2, -1, 0, 1, 2)]; put("1150", 0, 0); f = lambda x, y: 0 * x; ground(f, -26, 0, -2.6, 2.6, .4); ground(f, 8, 34, -2.6, 2.6, .4); ground(lambda x, y: .03 * (np.abs(y) - 8.12) + .05 * np.sin(x), -30, 40, 8.10, 26, .4); ground(lambda x, y: .03 * (np.abs(y) - 8.12), -30, 40, -26, -8.10, .4); scatter(G_, 300, (-10, 20, 8.2, 14), lambda x, y: 0., 5); shot("marsh", (-4.6, -1.5, 1.8), (5.6, .7, -.1), 25, (1.0, .6, -.03))
SC = {f.__name__: f for f in (spring, falls, valley, rill, beach, works, square, cistern, canal, marsh)}
if __name__ == "__main__":
    for n in PICK or SC: SC[n]()
