#!/usr/bin/env python3
"""Group pictures of Batch_040.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The animals come from source/Batch_040.blend. Ground, water, walls and rails are stand-ins made for the picture. Relatives from Batch_017 and plants, hedges, boulders and reed of other batches
stand around them and are left out if those .blend files are not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
import numpy as np
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_040.blend"); QUICK = os.environ.get("ORRA_QUICK"); ME = {}; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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
def put(k, x, y, z=0., yaw=0., s=1., tilt=0., roll=0.):
    """Places the piece k, a row number or a full name; tilt = nose up, roll = to its right, in degrees."""
    if k in ME: o = obj("S_" + k, ME[k]); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(-math.radians(tilt), 4, "Y") @ Matrix.Rotation(math.radians(roll), 4, "X") @ Matrix.Scale(s, 4)
def scatter(keys, n, box, fn, seed, keep=lambda x, y: True, s=(.8, 1.25)):
    g = np.random.default_rng(seed); keys = [k for k in keys if k in ME]
    for _ in range(n if keys else 0):
        x, y = g.uniform(box[0], box[1]), g.uniform(box[2], box[3])
        if keep(x, y): o = obj("S_g", ME[keys[g.integers(len(keys))]]); o.matrix_world = Matrix.Translation((x, y, float(fn(np.float64(x), np.float64(y))) - .02)) @ Matrix.Rotation(g.uniform(0, 6.28), 4, "Z") @ Matrix.Scale(g.uniform(*s), 4)
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_start = .02; cam.data.clip_end = 4000; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{OUT}/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
G_ = ("g0181", "g0181", "g0183", "g0193"); PLANTS = ("030", ("1180", "0661", "1166")), ("031", ("1181", "0683", "0686", "1186", "0693", "1194", "1189", "0681", "1200", "0689", "0690", "0692")), ("032", ("0623", "0624")), ("033", ("0647", "1147")); OLD = ("017", ("0421", "0422", "0423", "0424", "0433", "0434", "0435", "0436", "0428", "0431"))
wave = lambda k: (lambda x, y: k * (np.sin(np.asarray(x) * .9) * np.sin(np.asarray(y) * .7) + .5 * np.sin(np.asarray(x) * 2.1 + 1) * np.sin(np.asarray(y) * 1.7)))
def pasture():
    """Goats and pack animals of both batches on a pasture."""
    start(libs=(OLD,) + PLANTS); under(-1.); f = wave(.03); ground(f, -30, 30, -10, 40, .4); [put("1180", 2. * i - 12, 8.4, .0) for i in range(14)]; at = lambda k, x, y, w: put(k, x, y, float(f(x, y)) + .004, w)
    at("1436_PackAnimal_Large", 1.7, 3.0, 212); at("1436_PackAnimal_Large_Saddle", 1.7, 3.0, 212); at("0936_PackAnimal_Foal", -.35, 1.75, 196); at("1435_Goat_Billy", -2.4, 2.7, -38); at("0935_GoatKid", -1.55, .75, -20); at("0935_GoatKid", -2.75, 1.15, 40); at("0435", -3.9, 3.9, 10); at("0436_PackAnimal", 4.6, 5.0, 170); at("0436_PackAnimal_Saddle", 4.6, 5.0, 170)
    clear = ((1.7, 3., 1.2), (-.35, 1.75, .5), (-2.4, 2.7, .6), (-1.55, .75, .4), (-2.75, 1.15, .4)); far = lambda x, y: all((x - a) ** 2 + (y - b) ** 2 > (r * .8) ** 2 for a, b, r in clear); scatter(G_, 900, (-9, 9, -1.2, 8), f, 3, far, (.45, .85)); scatter(("0693",), 16, (-6, 6, 0, 6), f, 4, far); shot("pasture", (-.9, -4.6, 1.35), (-.15, 2.2, .66), 28, (4.0, 2.2, 0))
def marsh():
    """Marsh birds, ducks and shorebirds at the edge of a pool, with the stick nest."""
    start(libs=(OLD,) + PLANTS); under(-2.); f = lambda x, y: np.interp(np.asarray(y) + .35 * np.sin(np.asarray(x) * 1.1), [-3., -.8, .1, .9, 6, 12], [-.45, -.30, -.10, .02, .16, .6]) + .012 * np.sin(np.asarray(x) * 3) * np.sin(np.asarray(y) * 2.6); ground(f, -14, 16, -10, 22, .12); slab(-60, 60, -60, 3, -.16, -.075, "sea"); at = lambda k, x, y, w, dz=0.: put(k, x, y, float(f(x, y)) + dz, w)
    put("1422_MarshBird_Stalking", .30, -.05, float(f(.3, -.05)) - .01, 172); at("0922_MarshBird_Young", 1.25, 1.25, 215); at("1439_StickNest_Large", 2.0, 2.1, 20, -.01); at("0422", 3.1, 2.9, 200); at("1423_Drake_Standing", -1.05, 1.0, -28); put("0423", -1.25, -.75, -.135, 6); [put("0923_Duckling", -1.75 - .24 * i, -.72 + .10 * (-1) ** i, -.093, 8 * (-1) ** i) for i in range(4)]; at("1421_Shorebird_Asleep", -.30, .72, 200); at("0421", -2.05, .95, 330); [at("0921_ShorebirdChick", x, y, w) for x, y, w in ((-.12, .42, 160), (-.62, .50, -60), (.10, .66, 250))]
    [at("1186", x, y, w, -.05) for x, y, w in ((-3.4, 2.7, 10), (-1.3, 3.2, 170), (.6, 3.5, 5), (4.6, 2.9, 12), (3.0, 4.3, 0))]; [at("0686", x, y, w, -.05) for x, y, w in ((2.6, -.6, 0), (-3.4, -.3, 60), (3.7, .5, 30))]; scatter(G_, 300, (-6, 7, 1.4, 7), f, 5, lambda x, y: (x - 2.0) ** 2 + (y - 2.1) ** 2 > .5, (.4, .8)); scatter(("0689", "0681"), 16, (-3, 3, .7, 1.6), f, 6); shot("marsh", (-1.55, -3.0, .62), (.15, .9, .30), 28)
def tideline():
    """Crabs, shells, clams and anemones between the stones of the tide line."""
    start(libs=(OLD,) + PLANTS); under(-1.); f = wave(.010); ground(f, -4, 4, -2, 6, .06, "sand"); at = lambda k, x, y, w, dz=0.: put(k, x, y, float(f(x, y)) + dz, w); at("1428_CoastalCrab_ClawsUp", .10, .24, -118); [at("0928_CoastalCrab_Young", x, y, w) for x, y, w in ((-.17, -.12, -70), (-.27, .04, 20), (.27, -.10, 150))]; at("1437_Anemone_Large", -.38, .42, 30, -.02); at("0937_Anemones_Young", -.42, .08, 70, -.006); at("1431_SnailShells_Large", .36, .10, 20); at("0931_SnailShells_Tiny", .04, -.16, 40); at("1438_Clam_LargeOld", .50, .42, -20); at("0938_Clams_Small", -.06, -.03, 10); at("0428", .02, .78, 200)
    [at(k, x, y, w, -.05) for k, x, y, w in (("0624", -.2, 1.35, 5), ("0623", 1.5, 1.5, 100), ("0624", 1.4, 1.9, 0), ("0623", -1.5, 1.4, 20))]; shot("tideline", (.02, -.78, .40), (.04, .22, .06), 32)
def bank():
    """Fox with a cub before the bank, hare and leveret in the meadow."""
    start(libs=(OLD,) + PLANTS); under(-1.); f = lambda x, y: wave(.02)(x, y) + .10 * np.maximum(np.asarray(y) - 2.6, 0) ** 1.1; ground(f, -14, 14, -8, 24, .3); put("1440_Burrow_TwoEntrances", .5, 1.6, -.03, 0); at = lambda k, x, y, w, dz=0.: put(k, x, y, float(f(x, y)) + dz, w); at("1434_Fox_Resting", -1.35, -.55, -62, .004); at("0934_FoxCub_Sitting", .42, .02, -100, .11); at("0934_FoxCub_Sitting", -.55, -.95, 160, .004); at("0940_Burrow_UnderStone", 3.1, .5, 20, -.02); at("1433_Hare_Standing", 3.7, -.35, 205, .004); at("0933_Leveret", 2.75, -.75, 200, .002)
    ok = lambda x, y: not (-1.4 < x < 2.4 and .3 < y < 2.9) and min((x + 1.35) ** 2 + (y + .55) ** 2, (x - .42) ** 2 + y ** 2, (x + .55) ** 2 + (y + .95) ** 2, (x - 3.7) ** 2 + (y + .35) ** 2, (x - 2.75) ** 2 + (y + .75) ** 2) > .20 and (x - 3.1) ** 2 + (y - .5) ** 2 > .12; scatter(G_, 620, (-6, 7, -1.5, 7), f, 8, ok, (.4, .8)); scatter(("0692", "0693", "1194"), 14, (-5, 6, .2, 5), f, 9, ok); shot("bank", (.35, -4.5, 1.0), (.75, .4, .32), 27)
def gardenwall():
    """Wall top and rail in the evening sun: lizards, butterflies, moths, dragonfly, songbirds, nest."""
    start(libs=(OLD,) + PLANTS); under(-2.); ground(lambda x, y: -1.0 + 0 * x, -12, 12, -8, 20, .5); blocks(-3, 3, .0, -1.0, -.06, .20, 5, d=.42); slab(-3, -.42, -.03, .45, -.06, .0, "wall"); slab(-.414, .52, -.03, .45, -.06, .0, "wall"); slab(.526, 3, -.03, .45, -.06, .0, "wall"); slab(-3, 3, .70, .717, .235, .2525, "path"); [slab(x, x + .05, .69, .74, -1., .30, "path") for x in (-1.1, .35, 1.6)]
    put("1432_Lizard_Basking", .02, .22, 0, -152); put("0932_Lizard_Hatchling", -.36, .07, 0, -60); put("1426_TwilightButterfly_Basking", .37, .09, .001, -100); put("1425_Moth_EyeSpots", .63, .20, .001, -70); put("0925_Moth_RoofWinged", .22, .02, .0, -40); put("1424_Songbird_Singing_NoBranch", -.30, .7085, .2525, -150); put("0924_Fledgling_NoTwig", -.10, .7085, .2525, -60); put("0924_Fledgling_NoTwig", -.02, .7085, .2525, -120); put("0939_NestInFork_Hatchlings", -.66, .20, .10, 10)
    [put("1180", 2. * i - 5, 3.6, -1.) for i in range(6)]; shot("gardenwall", (.05, -.92, .34), (.03, .25, .07), 32)
SC = {f.__name__: f for f in (pasture, marsh, tideline, bank, gardenwall)}
if __name__ == "__main__":
    for n in PICK or SC: SC[n]()
