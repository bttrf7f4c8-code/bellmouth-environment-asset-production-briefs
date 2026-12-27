#!/usr/bin/env python3
"""Group pictures of Batch_068.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The animals come from source/Batch_068.blend. Ground, water, walls and rails are stand-ins made for the picture. Plants, hedges, boulders and reed of other batches
stand around them and are left out if those .blend files are not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
import numpy as np
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_068.blend"); QUICK = os.environ.get("ORRA_QUICK"); ME = {}; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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
G_ = ("g0181", "g0181", "g0183", "g0193"); PLANTS = ("030", ("1180", "0661", "1166")), ("031", ("1181", "0683", "0686", "1186", "0693", "1194", "1189", "0681", "1200", "0689", "0690", "0692")), ("032", ("0623", "0624")), ("033", ("0647", "1147"))
wave = lambda k: (lambda x, y: k * (np.sin(np.asarray(x) * .9) * np.sin(np.asarray(y) * .7) + .5 * np.sin(np.asarray(x) * 2.1 + 1) * np.sin(np.asarray(y) * 1.7)))
def on(f): return lambda k, x, y, w=0., dz=0., **q: put(k, x, y, float(f(np.float64(x), np.float64(y))) + dz, w, **q)
def out(*spots): return lambda x, y: all((x - a) ** 2 + (y - b) ** 2 > r * r for a, b, r in spots)
def pasture():
    """Goats and pack animals at rest on a windy pasture."""
    start(libs=PLANTS); under(-1.); f = lambda x, y: wave(.03)(x, y) + .05 * np.maximum(np.asarray(y) - 5., 0); ground(f, -30, 30, -10, 40, .4); [on(f)("1180", 2. * i - 13, 8.8, 0, -.32) for i in range(15)]; at = on(f)
    at("1935_Goat_LyingDown", -1.55, .55, -28, .02); at("2935_Goat_GrazingOnKnees", -.15, 1.75, 205, .01); at("2435_Goat_ForefeetOnLedge", -3.1, 2.7, -20); at("1936_PackAnimal_TailToTheWind", 2.35, 3.2, 200, .004); at("2936_PackAnimal_AsleepHeadBack", 1.75, .35, 158, .05)
    ok = out((-1.55, .55, .62), (-.15, 1.75, .60), (-2.9, 2.7, .75), (2.35, 3.2, .8), (1.75, .35, 1.0)); scatter(G_, 1000, (-9, 9, -1.4, 8), f, 3, ok, (.42, .8)); scatter(("0693",), 18, (-6, 6, -.4, 6), f, 4, ok); shot("pasture", (-.5, -4.4, 1.45), (-.1, 2.0, .58), 28, (3.9, 4.4, 0))
def marsh():
    """Marsh birds, ducks, shorebirds and the floating nest at the edge of a pool; a pack animal wades in to drink."""
    start(libs=PLANTS); under(-2.); f = lambda x, y: np.interp(np.asarray(y) + .35 * np.sin(np.asarray(x) * 1.1) - 1.2 * sstep_(2.6, 4.2, x), [-4., -.8, .1, .9, 6, 12], [-.62, -.32, -.10, .02, .16, .6]) + .010 * np.sin(np.asarray(x) * 3) * np.sin(np.asarray(y) * 2.6); ground(f, -14, 18, -10, 22, .12); w = -.055; slab(-60, 60, -60, 3.2, w - .08, w, "sea"); at = on(f)
    put("2422_MarshBird_FishingLunge", .55, -.32, float(f(.55, -.32)) + .01, 196); at("1922_MarshBird_Hunched", 1.45, 1.35, 214); at("2922_MarshBird_Preening", -.35, 1.35, -30); put("2436_PackAnimal_WadingToDrink", 4.1, 1.35, w, 214); put("2439_FloatingNest_InTheReed", -1.65, -.15, w, 20)
    put("2423_RiverDuck_Dabbling", -.75, -1.05, w, 24); at("1923_RiverDuck_AsleepInABall", -1.15, 1.02, -40); at("2923_RiverDuck_ScratchingCheek", .55, .92, 210); at("1921_Shorebird_BehindStone", -2.35, 1.02, -52); at("2421_Shorebird_LongBillProbing", -.35, .42, 200, -.012); at("2921_Shorebird_WingLegStretch", .12, .62, 160)
    [at("1186", x, y, a, -.05) for x, y, a in ((-3.6, 2.7, 10), (-1.6, 3.2, 170), (.6, 3.6, 5), (3.2, 3.9, 0))]; [at("0686", x, y, a, -.05) for x, y, a in ((2.4, -.7, 0), (-3.4, -.5, 60))]; ok = out((4.1, 1.35, 1.1), (1.45, 1.35, .3), (-.35, 1.35, .3), (-2.35, 1.02, .4)); scatter(G_, 320, (-6, 8, 1.5, 7), f, 5, ok, (.4, .8)); shot("marsh", (-1.05, -3.15, .72), (.35, .7, .26), 28)
def sstep_(a, b, x): t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def tideline():
    """Fox and hare on the salt shore; crab, clams, shells and anemones between the stones."""
    start(libs=PLANTS); under(-1.); f = lambda x, y: wave(.008)(x, y) + .10 * np.maximum(np.asarray(y) - 1.1, 0) - .05 * np.maximum(-np.asarray(y) - .25, 0); ground(f, -7, 7, -3, 9, .06, "sand"); at = on(f); at("2434_Fox_NoseToTheSand", .55, 1.05, 208, .002)
    at("1928_Crab_UnderALedge", -.62, .10, -62, .002); at("1938_Clams_HalfBuriedInSand", .02, -.42, -80, .002); at("2938_Clams_UnequalPairBored", .30, -.30, 200, .002); at("2437_Anemones_ShutAtLowTide", .72, .12, -20, -.005); at("2431_WinklesAndLimpets_TideStone", .34, .10, 20, -.004); at("2928_Crab_ClawGrowingBack", -.16, .02, -110, .002)
    [at(k, x, y, a, -.06) for k, x, y, a in (("0624", -.9, 2.1, 5), ("0623", 1.9, 1.9, 100), ("0624", 2.2, 2.6, 0), ("0623", -2.1, 1.7, 20))]; shot("tideline", (-.10, -1.55, .56), (.10, .40, .12), 30)
def bank():
    """Fox and hare at the edge of the wood, with two burrows."""
    start(libs=PLANTS); under(-1.); f = lambda x, y: wave(.02)(x, y) + .10 * np.maximum(np.asarray(y) - 2.6, 0) ** 1.1; ground(f, -14, 14, -8, 24, .3); at = on(f); at("1940_Burrow_UnderARoot", .35, 1.55, -8, -.03); at("2940_Burrow_RoofFallenIn", 2.75, 1.25, 12, -.03); at("1934_Fox_CurledAsleep", -.55, .10, -100, .012); at("2934_Fox_Stretching", -1.75, .85, -42, .006); at("2933_Hare_WashingAnEar", 1.75, -.35, 220, .008); at("1933_Hare_InItsForm", .55, -.75, -35, -.004)
    ok = out((-.55, .10, .34), (-1.75, .85, .62), (1.75, -.35, .30), (.55, -.75, .48), (.35, 1.4, 1.0), (2.75, 1.1, 1.05), (.35, .45, .5), (1.1, -1.6, .5)); scatter(G_, 640, (-6, 7, -1.7, 7), f, 8, ok, (.38, .75)); scatter(("0692", "0693", "1194"), 16, (-5, 6, .2, 5), f, 9, ok); shot("bank", (.15, -4.0, 1.10), (.35, .45, .22), 27)
def stream():
    """Bank of a stream: entrance above the water, water lizard on a stranded trunk, stream bird, mussels and the dark-winged dragonfly."""
    start(libs=PLANTS); under(-2.); f = lambda x, y: np.interp(np.asarray(y) + .16 * np.sin(np.asarray(x) * 1.7), [-3, -.5, .15, .7, .95, 6], [-.34, -.20, -.03, .06, .30, .75]) + .006 * np.sin(np.asarray(x) * 7) * np.sin(np.asarray(y) * 6); ground(f, -9, 9, -5, 12, .08, "path", lambda x, y: (np.abs(x - .55) < .80) & (y > .72) & (y < 1.5)); slab(-40, 40, -40, .7, -.075, -.045, "sea"); at = on(f); put("2440_Burrow_RiverBankSlide", .55, .98, -.03, 0); put("2432_WaterLizard_OnDriftwood", -.42, -.05, -.05, -24); put("2424_Streambird_WetStone", .72, -.28, .045, 200); at("2438_RiverMussels_MotherOfPearl", .22, .02, 30, .012); put("2427_DarkWinged_AtTheStream", -1.02, .32, .20, -30); at("2937_Anemones_InTheCurrent", 9, 9)
    ok = lambda x, y: y > 1.05 and not (-.3 < x < 1.4 and y < 1.9); scatter(G_, 420, (-4, 5, 1.0, 5), f, 5, ok, (.38, .75)); [at("0686", x, y, a, -.05) for x, y, a in ((-1.5, .35, 0), (1.75, .15, 40))]; scatter(("0689", "0681"), 16, (-2.6, 3, 1.7, 2.8), f, 6, ok); [at(k, x, y, a, -.04, s=.35) for k, x, y, a in (("0624", 1.25, -.10, 30), ("0623", -1.35, -.25, 80), ("0624", -.34, .74, 60), ("0623", 1.42, .80, 10))]; shot("stream", (-.35, -1.95, .52), (.12, .35, .13), 28)
def gardenwall():
    """Old wall in the evening sun: lizard in its hollow, moss nest under a ledge, sleeping snails, butterflies, moths and songbirds."""
    start(libs=PLANTS); under(-2.); ground(lambda x, y: -1.0 + 0 * x, -12, 12, -8, 20, .5); blocks(-3, 3, .0, -1.0, -.06, .20, 5, d=.62); [slab(a, b, -.03, .66, -.06, .0, "wall") for a, b in ((-3, -.52), (-.514, .30), (.306, 3))]; put("1932_Lizard_CurledInAHollow", -.02, .30, .0, -35); put("1939_DomedNest_UnderALedge", -.56, .36, .0, 14); put("1931_SnailShells_SealedInACleft", .42, .34, .0, -14); put("2932_Lizard_RegrownTail", .20, .10, .001, 160); put("2925_Moth_TornWing", -.24, .08, .001, -70); put("1926_Butterfly_WingsShut_NoLeaf", .40, .205, .165, 40); put("2931_SnailShells_BrokenOpen", .52, .10, .001, 200); put("2927_Dragonfly_TailRaised_OnStone", -.36, .10, .0, -40)
    [put("1180", 2. * i - 5, 3.6, -1.) for i in range(6)]; shot("gardenwall", (.02, -1.02, .44), (-.03, .28, .09), 31)
def underwater():
    """Fish, swimming crab and anemones seen in clear shallow water; the water itself is left out."""
    start(libs=PLANTS, exposure=.2); under(-1.); f = lambda x, y: wave(.012)(x, y) + .10 * np.maximum(np.asarray(y) - 1.2, 0); ground(f, -8, 8, -3, 12, .08, "sand"); at = on(f); at("1929_Fish_RestingOnTheBottom", -.42, .10, -58, .012); at("2929_Fish_ScarredRubbing", .42, .18, 200, .004); at("2429_Fish_SeaRunSilver", .30, .85, 172, .42); at("1930_SmallFish_InTheLeeOfAStone", -.70, 1.05, 12, .26); at("2430_SilverRibbon_AlongTheShore", .55, 2.3, 170, .62); at("2930_LooseRing_WithStragglers", -1.6, 3.4, 0, .62); at("2428_Crab_Swimming", .05, .42, -130, .20, tilt=12); at("2937_Anemones_InTheCurrent", -.02, -.10, 10, -.004); at("1937_Anemones_ShadedNook", .92, .55, 14, -.01)
    [at(k, x, y, a, -.08, s=s_) for k, x, y, a, s_ in (("0624", -1.25, 1.35, 5, .7), ("0623", 1.8, 1.9, 100, .8), ("0624", 2.4, 3.4, 0, 1.), ("0623", -2.6, 2.6, 20, 1.))]; shot("underwater", (.02, -1.45, .46), (.02, .75, .24), 28)
SC = {f.__name__: f for f in (pasture, marsh, tideline, bank, stream, gardenwall, underwater)}
if __name__ == "__main__":
    for n in PICK or SC: SC[n]()
