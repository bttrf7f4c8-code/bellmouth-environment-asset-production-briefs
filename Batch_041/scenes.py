#!/usr/bin/env python3
"""Group pictures of Batch_041.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The ruins come from source/Batch_041.blend. Ground, banks, rails and sea are stand-ins made for the picture. Relatives from Batch_017 and plants, trees and boulders of other batches
stand around them and are left out if those .blend files are not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
import numpy as np
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_041.blend"); QUICK = os.environ.get("ORRA_QUICK"); ME = {}; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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
G_ = ("g0181", "g0181", "g0183", "g0193"); PLANTS = ("030", ("1180", "0661", "1166", "1161", "1165")), ("031", ("1181", "0683", "0686", "1186", "0693", "1194", "1189", "0681", "0689", "0692")), ("032", ("0623", "0624")); OLD = ("017", ("0443", "0444", "0449", "0452", "0457", "0441")), ("015", ("0413",))
wave = lambda k: (lambda x, y: k * (np.sin(np.asarray(x) * .55) * np.sin(np.asarray(y) * .45) + .5 * np.sin(np.asarray(x) * 1.7 + 1) * np.sin(np.asarray(y) * 1.4)))
def flat(f, *spots):
    """Ground that is level (z = 0) round the given places (x, y, radius)."""
    def h(x, y): k = 1.; x, y = np.asarray(x), np.asarray(y); k = np.minimum.reduce([np.clip((np.hypot(x - a, y - b) - r) / 2.2, 0, 1) for a, b, r in spots]); return f(x, y) * k * k * (3 - 2 * k) - .012
    return h
def out(*spots): return lambda x, y: all((x - a) ** 2 + (y - b) ** 2 > r * r for a, b, r in spots)
def trees(*T): [put(k, x, y, z, w, s) for k, x, y, z, w, s in T]
def meridian():
    """Sight court, great observatory and the pair of pillars on one line towards the low sun, on a hill above the sea."""
    start(libs=OLD + PLANTS); sp = ((0, 0, 4.2), (-11.5, 1.0, 5.), (8.2, 0, 3.), (5.2, -5.6, 1.9), (-4.9, -5.4, 1.3)); f = flat(lambda x, y: wave(.10)(x, y) - .035 * np.maximum(np.asarray(y) - 6, 0) ** 1.4, *sp); under(-12.); ground(f, -40, 45, -14, 46, .5); slab(-400, 400, 60, 900, -9.4, -9.2, "sea"); put("1444_ObservationShelter_Court", 0, 0); put("1453_ObservatoryDome_Great", -11.5, 1.0, 0, 12); put("1443_MeridianPillar_Pair", 8.2, 0); put("1449_InstrumentCasing_GreatTube", 5.2, -5.6, 0, 24); put("0943_MeridianPillar_Head", -3.0, -7.2, 0, 40); put("0952_SurveyMarker_GroundMark", 1.6, -7.4, 0, 20); put("1452_SurveyMarker_Beacon", 13.5, 7.5, float(f(13.5, 7.5)))
    ok = out((0, 0, 3.7), (-11.5, 1., 4.4), (8.2, 0, 1.7), (6.7, 0, 1.5), (9.8, 0, 1.5), (0, -4.2, 1.), (5.2, -5.6, 1.2)); scatter(G_, 2400, (-18, 18, -11, 14), f, 3, ok, (.5, .95)); scatter(("0693", "0692", "1194"), 40, (-16, 16, -9, 12), f, 4, ok); trees(("1166", -21, 13, -.6, 30, 1.), ("0661", 16.5, 14, -1., 100, 1.)); shot("meridian", (6.2, -15.5, 3.7), (-1.6, 0, 1.7), 27, (.8, -5.4, 0))
def farm():
    """Long house, gable and toppled wall of an old farm."""
    start(libs=OLD + PLANTS); sp = ((0, 0, 7.4), (-11.5, 2.5, 3.4), (8.8, -3.6, 4.), (-3.6, -8.2, 1.2)); f = flat(wave(.12), *sp); under(-2.); ground(f, -40, 40, -16, 46, .5); put("1445_HouseShell_Longhouse", 0, 0); put("0945_HouseShell_Gable", -11.8, 2.6, 0, -58); put("1446_RubbleKit_FallenWall", 9.8, -4.4, 0, -14); put("1446_RubbleKit_WallCore_2m", 14.2, -3.2, 0, 8); put("0946_RubbleKit_SmallHeap", 5.2, -6.0, 0, 40); put("0946_RubbleKit_DressedCorner", -3.3, -5.6, 0, 20); put("0946_RubbleKit_CornicePiece", 2.6, -6.6, 0, -15)
    ok = lambda x, y: not (abs(x) < 6.7 and abs(y) < 3.1) and out((-11.6, 2.6, 2.2), (9.8, -5.4, 2.0), (8.3, -4.8, 1.6), (11.5, -5.5, 1.6), (-2.2, -4.2, .9), (-2.2, -6.4, .8), (3.3, -4., .8))(x, y); scatter(G_, 2400, (-17, 17, -11, 13), f, 5, ok, (.5, 1.)); scatter(("0693", "1194", "0692"), 40, (-15, 15, -9, 10), f, 6, ok); [put("1180", 2. * i - 19, 12.5, float(f(2. * i - 19, 12.5)) - .03) for i in range(20)]; trees(("1161", -7.5, 8.0, 0, 30, 1.), ("1165", 10.5, 7.5, 0, 200, 1.), ("0661", -16, 7.5, 0, 90, 1.)); shot("farm", (8.5, -14.5, 5.4), (-1.6, -.4, 1.0), 29, (-1.9, -5.9, 0))
def gate():
    """Arcade at the head of the memorial stair with the fallen figure."""
    start(libs=OLD + PLANTS); up = lambda y: np.interp(np.asarray(y), [-6.0, -.1, .25, 40], [0, 0, 1.6, 1.9]); f = lambda x, y: np.where((np.abs(np.asarray(x)) < 3.5) & (np.asarray(y) < .1), -.01, up(y) * 1. + wave(.05)(x, y) * (np.asarray(y) > 9)); side = lambda x, y: np.where((np.abs(np.asarray(x)) > 3.35) & (np.asarray(y) < .3), np.clip((np.asarray(y) + 5.6) / 5.7, 0, 1) * 1.6, 0.); h = lambda x, y: np.maximum(f(x, y), side(x, y)) - .015; under(-2.); ground(h, -34, 34, -16, 44, .25); put("1458_MemorialStair_Wide", 0, 0); put("1447_BrokenArch_Arcade", -.4, 3.4, 1.60, 0); put("1451_FallenStatue_Colossus", 7.4, -7.6, .0, 14); put("0951_FallenStatue_Head", -4.7, -7.4, 0, 30); put("0947_BrokenArch_FallenRing", -8.0, -6.4, 0, 20); put("0958_MemorialStair_Foot", -7.4, -1.9, float(h(-7.4, -2.4)) - .02, 0); put("0941_ReliefPlaque_LeftHalf", 4.5, -5.6, float(h(4.5, -5.6)), -20)
    ok = lambda x, y: not (abs(x) < 3.9 and -6.8 < y < 1.6) and not (abs(x + .4) < 6 and 2.5 < y < 4.4) and out((7.4, -7.6, 2.0), (5.4, -8., 1.6), (9.2, -7.2, 1.6), (-8, -6.4, 1.2), (-4.7, -7.4, .5), (-7.4, -2.4, 1.6), (4.5, -5.6, .6))(x, y); scatter(G_, 2200, (-15, 15, -12, 12), h, 7, ok, (.5, .95)); scatter(("0693", "0692"), 30, (-13, 13, -10, 10), h, 8, ok); trees(("1166", 11, 7.5, 1.6, 10, 1.), ("1161", -13, 8.5, 1.6, 80, 1.)); shot("gate", (-4.4, -14.8, 2.3), (.7, 0, 2.15), 28, (.9, -7.2, 0))
def railway():
    """Long signal box, lattice post and burnt-out base in front of the triple tunnel head."""
    start(libs=OLD + PLANTS); f = lambda x, y: np.where((np.abs(np.asarray(x) - 0) < 5.95) & (np.asarray(y) > 8.4) & (np.asarray(y) < 13.2), -.03, np.interp(np.asarray(y) + .5 * np.sin(np.asarray(x) * .4), [-60, 9.3, 9.9, 13, 60], [0, 0, 3.1, 4.6, 9.]) + wave(.05)(x, y) * (np.asarray(y) < 7)) - .02; under(-2.); ground(f, -40, 40, -14, 60, .3, hole=lambda x, y: (np.abs(x) < 5.6) & (y > 9.2) & (y < 12.9)); put("1450_UndergroundEntrance_TripleGate", 0, 9.6)
    q = [(x, yy) for x in (-.72, .72) for yy in (0,)]; [slab(x - .035, x + .035, -14, 9.5, .10, .22, "wall") for x, _ in q]; [slab(-1.2, 1.2, y, y + .22, -.02, .10, "path") for y in np.arange(-13.6, 9.0, .62)]; put("1454_SignalTower_LongCabin", -8.4, .6, 0, 62); put("0954_SignalPost_Lattice", 2.6, 1.2, 0, 180); put("0954_SignalTower_BaseStump", 9.4, 3.0, 0, 20); put("0950_UndergroundEntrance_Crawl", 14.4, 9.75, 0)
    ok = lambda x, y: abs(x) > 1.35 and out((-8.4, .6, 5.6), (9.4, 3., 2.8), (2.6, 1.2, .5))(x, y) and y < 8.6; scatter(G_, 1500, (-15, 15, -10, 9), f, 9, ok, (.5, .95)); scatter(G_, 900, (-18, 18, 10.4, 20), f, 10, lambda x, y: True, (.7, 1.2)); scatter(("0686", "0693", "0692"), 40, (-18, 18, 11, 20), f, 11); trees(("1165", 9, 19, 4.6, 0, 1.), ("1161", -9.5, 18, 4.6, 0, 1.), ("0661", 16, 14, 4., 50, 1.)); shot("railway", (5.6, -12.6, 3.2), (-1.3, 4.6, 2.6), 27, (-2.3, -1.5, 0))
def research():
    """Measuring house with its porch, the instrument hut and the old heating field."""
    start(libs=OLD + PLANTS); sp = ((0, 0, 8.6), (12.6, -4.6, 5.4), (-9.8, -5.4, 2.6)); f = flat(wave(.12), *sp); under(-2.); ground(f, -40, 40, -16, 46, .5); put("1459_ResearchAnnex_Portico", 0, 0); put("1448_SolarCollector_Field", 12.8, -3.4, 0, -12); put("0948_SolarCollector_Loose", 7.6, -7.4, 0, 14); put("0959_ResearchAnnex_InstrumentHut", -10.0, -5.0, 0, 34); put("0949_InstrumentCasing_TubeInGrass", -6.2, -7.8, 0, 28)
    ok = lambda x, y: not (abs(x) < 7.2 and -5.2 < y < 3.) and out((12.8, -3.4, 2.4), (10.8, -3.4, 2.2), (15, -3.8, 2.), (-10, -5., 1.7), (7.6, -7.4, 1.), (-6.2, -7.8, .8))(x, y); scatter(G_, 2300, (-16, 19, -11, 11), f, 12, ok, (.5, 1.)); scatter(("0693", "0692", "1194"), 34, (-15, 17, -9, 9), f, 13, ok); trees(("1165", -11, 7, 0, 20, 1.), ("1166", 3.5, 9.5, 0, 0, 1.), ("0661", 16, 8, 0, 0, 1.)); shot("research", (3.8, -16.6, 4.3), (.9, -1.5, 1.4), 27, (1.9, -6.6, 0))
def dig():
    """Excavated ground plan with the store room, sherds and the corner of another wall."""
    start(libs=OLD + PLANTS); f = lambda x, y: np.where((np.abs(np.asarray(x)) < 5.25) & (np.abs(np.asarray(y)) < 3.8), -.35, wave(.03)(x, y) - .02 + np.interp(np.asarray(y), [3.8, 6.5, 30], [0, .55, 2.4])); under(-2.); ground(f, -30, 30, -14, 40, .25); put("1460_BuriedFoundation_Excavation", 0, 0); put("1457_RelicFragments_StoreRow", 7.6, -2.0, 0, 24); put("0957_RelicFragments_HalfBowl", 1.6, -4.7, float(f(1.6, -4.7)), 30); put("0457", 3.4, -4.9, float(f(3.4, -4.9)), 60); put("0960_BuriedFoundation_Corner", -8.0, 1.6, 0, -10); put("0956_GlyphPanel_Corner", -2.6, -4.9, float(f(-2.6, -4.9)), 12); put("0942_SkyMosaic_Stump", -5.9, -4.0, float(f(-5.9, -4.0)), 24)
    ok = lambda x, y: not (abs(x) < 5.3 and abs(y) < 3.9) and out((7.6, -2., 2.2), (-8, 1.6, 1.3), (1.6, -4.7, .5), (3.4, -4.9, .8), (-2.6, -4.9, .7), (-5.9, -4., 1.2))(x, y); scatter(G_, 2000, (-13, 13, -9, 12), f, 14, ok, (.45, .9)); scatter(("0693", "0692"), 30, (-12, 12, -7, 10), f, 15, ok); [put("1180", 2. * i - 17, 11.5, float(f(0, 11.5))) for i in range(18)]; trees(("1161", 10.5, 8.5, 1.0, 0, 1.)); shot("dig", (2.6, -10.8, 4.1), (.3, -.9, .2), 28, (2.9, -6.6, 0))
SCENES = dict(meridian=meridian, farm=farm, gate=gate, railway=railway, research=research, dig=dig)
if __name__ == "__main__": [fn() for n, fn in SCENES.items() if not PICK or n in PICK]
