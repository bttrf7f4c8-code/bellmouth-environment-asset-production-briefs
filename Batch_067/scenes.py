#!/usr/bin/env python3
"""Group pictures of Batch_067.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The ruins come from source/Batch_067.blend. Ground, banks, wall fillers and sea are stand-ins made for the picture. Plants, trees and boulders of other batches
stand around them and are left out if those .blend files are not there. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import orra_core as core
import numpy as np
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_067.blend"); QUICK = os.environ.get("ORRA_QUICK"); ME = {}; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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
def far(z=-.12): [ground(lambda x, y: z + 0. * x, *q, 3., "earth") for q in ((-90, -39, -30, 90), (39, 90, -30, 90), (-40, 40, 45, 90))]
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
    if k not in ME: print("not there:", k); return
    o = obj("S_" + k, ME[k]); o.matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(-math.radians(tilt), 4, "Y") @ Matrix.Rotation(math.radians(roll), 4, "X") @ Matrix.Scale(s, 4)
def scatter(keys, n, box, fn, seed, keep=lambda x, y: True, s=(.8, 1.25)):
    g = np.random.default_rng(seed); keys = [k for k in keys if k in ME]
    for _ in range(n if keys else 0):
        x, y = g.uniform(box[0], box[1]), g.uniform(box[2], box[3])
        if keep(x, y): o = obj("S_g", ME[keys[g.integers(len(keys))]]); o.matrix_world = Matrix.Translation((x, y, float(fn(np.float64(x), np.float64(y))) - .02)) @ Matrix.Rotation(g.uniform(0, 6.28), 4, "Z") @ Matrix.Scale(g.uniform(*s), 4)
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_start = .02; cam.data.clip_end = 4000; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{OUT}/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
G_ = ("g0181", "g0181", "g0183", "g0193"); PLANTS = ("030", ("1180", "0661", "1166", "1161", "1165")), ("031", ("1181", "0683", "0686", "1186", "0693", "1194", "1189", "0681", "0689", "0692")), ("032", ("0623", "0624"))
wave = lambda k: (lambda x, y: k * (np.sin(np.asarray(x) * .55) * np.sin(np.asarray(y) * .45) + .5 * np.sin(np.asarray(x) * 1.7 + 1) * np.sin(np.asarray(y) * 1.4)))
def flat(f, *spots):
    """Ground that is level (z = 0) round the given places (x, y, radius)."""
    def h(x, y): k = 1.; x, y = np.asarray(x), np.asarray(y); k = np.minimum.reduce([np.clip((np.hypot(x - a, y - b) - r) / 2.2, 0, 1) for a, b, r in spots]); return f(x, y) * k * k * (3 - 2 * k) - .012
    return h
def out(*spots): return lambda x, y: all((x - a) ** 2 + (y - b) ** 2 > r * r for a, b, r in spots)
def trees(*T): [put(k, x, y, z, w, s) for k, x, y, z, w, s in T]
def at(h, x, y, up=0.): return float(np.asarray(h(np.float64(x), np.float64(y)))) + up
def cut(*boxes): return lambda x, y: np.logical_or.reduce([(x > a) & (x < b) & (y > c) & (y < d) for a, b, c, d in boxes])
def free(*boxes): return lambda x, y: not any(a < x < b and c < y < d for a, b, c, d in boxes)
def both(*fs): return lambda x, y: all(f(x, y) for f in fs)
def rise(*zy):
    """Ground that follows (y, z) pairs, with a little unevenness."""
    ys, zs = [q[0] for q in zy], [q[1] for q in zy]; return lambda x, y: np.interp(np.asarray(y) + .22 * np.sin(np.asarray(x) * .9) + .12 * np.sin(np.asarray(x) * 2.3), ys, zs) + wave(.03)(x, y)
ROCKS = ("0623", "0624")
def shore():
    """Beach below the sea wall at low water: steps under the promenade, rolled stones, the washed figure."""
    start(libs=PLANTS); h = rise((-40, -3.), (-14, -1.05), (-6, -.34), (.8, 0), (9, 0)); slab(-300, 300, -400, 2, -.62, -.52, "sea"); ground(h, -40, 40, -34, 3.2, .35, "path"); blocks(-22, -3.35, 2.62, -.1, 3.12, .40, 3); blocks(3.20, 22, 2.62, -.1, 3.12, .40, 4); blocks(-3.45, -1.35, 3.35, -.1, 3.12, .40, 5); blocks(1.35, 3.30, 3.35, -.1, 3.12, .40, 6); slab(-40, 40, 5.2, 60, 2.6, 3.10, "earth"); slab(-40, -3.3, 2.9, 5.3, 2.6, 3.10, "pave"); slab(3.2, 40, 2.9, 5.3, 2.6, 3.10, "pave")
    put("1950_UndergroundEntrance_SeaSteps", 0, 3.0); put("1946_RubbleKit_TideRolled", -5.9, 1.0, 0, 4); put("1946_RubbleKit_UndercutStump", 6.6, .7, 0, 8); put("1951_FallenStatue_ShingleBed", 4.4, -3.4, at(h, 4.4, -3.4), 24); put("1941_ReliefPlaque_HoneycombedBoulder", -3.7, -3.6, at(h, -3.7, -3.6), 16); put("1957_RelicFragments_BeachSherds", .7, -5.6, at(h, .7, -5.6), 10); put("1952_SurveyMarker_SeaPost", -9.6, -8.6, at(h, -9.6, -8.6) + .1)
    scatter(ROCKS, 26, (-16, 16, -9, 2), h, 5, out((0, 0, 2.6), (4.4, -3.4, 2.8), (-3.7, -3.6, 2.3), (.7, -5.6, 1.4), (2.6, -9, 2.4)), (.12, .3)); trees(("1166", -9, 9, 3.05, 0, 1.), ("0661", 8, 11, 3.05, 40, 1.)); shot("shore", (5.4, -13.4, 2.5), (-.7, 0, 1.05), 27, (1.7, -1.7, -.06))
def landing():
    """Old landing place: stair to the beach, tide gate in the terrace wall, split stone and the curved niche above."""
    start(libs=PLANTS); h = lambda x, y: np.where((np.abs(np.asarray(x) + 8.0) < 1.32), -.75, rise((-40, -3.2), (-15, -1.2), (-4.6, -.05), (.4, 0), (9, 0))(x, y)); slab(-300, 300, -400, 40, -.52, -.42, "sea"); ground(h, -40, 40, -34, .3, .22, "path"); T = lambda x, y: 1.27 + wave(.04)(x, y); ground(T, -40, -9.35, .25, 50, .5); ground(T, -6.65, 40, .25, 50, .5); slab(-6.75, -6.6, .2, 50, -.8, 1.2, "wall"); slab(-9.4, -9.25, .2, 50, -.8, 1.2, "wall"); blocks(-22, -11.5, 0, -.15, 1.27, .36, 5); blocks(-4.75, -1.85, 0, -.15, 1.27, .36, 6); blocks(1.85, 22, 0, -.15, 1.27, .36, 7); blocks(-11.6, -10.3, .42, -.15, 1.27, .36, 12); blocks(-5.6, -4.7, .42, -.15, 1.27, .36, 13)
    put("1958_MemorialStair_ToTheSea", 0, 0); put("1947_BrokenArch_TideGate", -8.0, .5, -.45); put("1956_GlyphPanel_SplitStele", 4.3, 2.3, 1.26, -14); put("1942_SkyMosaic_CurvedNiche", 9.4, 3.6, 1.26, -18); put("1943_MeridianPillar_WindScoured", 8.2, -6.0, at(h, 8.2, -6.0), 20)
    scatter(G_, 900, (-18, 18, .6, 13), T, 8, both(out((4.3, 2.3, 1.6), (9.4, 3.6, 2.2), (0, 1.6, 1.8)), free((-10, -6, -9, 90))), (.5, .95)); scatter(ROCKS, 22, (-15, 15, -10, -1), h, 9, both(out((0, -3, 3.4), (8.2, -6, 2.3), (4.2, -11, 3.4)), free((-10.5, -5.5, -90, 9))), (.12, .3)); trees(("0661", 1.5, 11, 1.2, 0, 1.), ("1166", -3.4, 13, 1.2, 90, 1.)); shot("landing", (6.6, -14.6, 3.2), (-1.1, 0, 1.25), 26, (2.9, -6.0, -.1))
def point():
    """Open headland with what the wind has left of the measuring place."""
    start(libs=PLANTS); sp = ((0, 0, 4.4), (-9.6, 3.2, 3.), (9.6, 1.8, 4.6), (4.2, -5.0, 1.4), (-4.9, -4.9, 2.3), (9.8, -5.6, 2.6)); f = flat(lambda x, y: wave(.10)(x, y) - .04 * np.maximum(np.asarray(y) - 7, 0) ** 1.4, *sp); under(-12.); ground(f, -45, 48, -16, 46, .5); slab(-500, 500, 50, 1200, -9.4, -9.2, "sea")
    put("1953_ObservatoryDome_SkeletonOnPoint", 0, 0); put("1954_SignalTower_BareFrame", -9.6, 3.2, 0, 22); put("1944_ObservationShelter_DuneHalf", 9.8, 2.2, 0, 0); put("1949_InstrumentCasing_GreenBinnacle", 4.2, -5.0, 0, 20); put("1943_MeridianPillar_WindScoured", -4.9, -4.9, 0, 0); put("1948_SolarCollector_SaltEaten", 9.8, -5.6, 0, -16)
    ok = out((0, 0, 4.1), (-9.6, 3.2, 2.5), (9.6, 1.8, 4.2), (4.2, -5., 1.1), (-4.9, -4.9, 2.), (9.8, -5.6, 2.7), (.3, -4.8, 1.0)); scatter(G_, 2300, (-18, 20, -12, 13), f, 3, ok, (.45, .85)); scatter(("0693", "0692"), 24, (-16, 18, -9, 11), f, 4, ok); shot("point", (3.6, -16.8, 3.5), (.2, -.6, 1.65), 26, (.9, -6.4, 0))
def cliff():
    """Low cliff that has reached the old town: house on the edge, foundation in section, bronze hatch."""
    start(libs=PLANTS); edge = lambda x: np.where((np.asarray(x) > .1) & (np.asarray(x) < 5.1), 1.35, np.where((np.asarray(x) > 6.3) & (np.asarray(x) < 11.6), 1.55, np.where((np.asarray(x) < -1.9) & (np.asarray(x) > -9.3), 1.45, -.2 + .35 * np.sin(np.asarray(x) * 1.3)))); h = lambda x, y: np.interp(np.asarray(y) - edge(x), [-40, -14, -7, 0, .45, 1.1, 40], [-3.6, -1.0, -.3, 0, 1.25, 2.06, 2.3]) + wave(.06)(x, y) + .10 * np.sin(np.asarray(x) * 3.1) * np.sin(np.asarray(y) * 4.3) * ((np.asarray(y) - edge(x) > 0) & (np.asarray(y) - edge(x) < .9)) + .36 * ((np.asarray(x) < -1.9) & (np.asarray(x) > -9.3)) * np.clip((np.asarray(y) + .9) / .8, 0, 1) * np.clip((1.95 - np.asarray(y)) / .4, 0, 1)
    slab(-300, 300, -400, 0, -.76, -.66, "sea"); ground(h, -40, 40, -36, .0, .3, "path"); ground(h, -40, 40, .0, 46, .22, "earth", hole=cut((-8.6, -2.6, 2.1, 7.2))); slab(-8.7, -2.5, 1.95, 7.5, -.5, 1.98, "earth"); ground(lambda x, y: 1.99 + 0 * x, -15, 1, 2.65, 14, .3, "earth")
    put("1945_HouseShell_CliffEdge", -5.6, 3.9, 2.06, -90); put("1960_BuriedFoundation_CliffSection", 2.6, .4, 0, 0); put("1955_SealedArchiveDoor_RoundHatch", 8.9, .5, 0, 0); put("1946_RubbleKit_TideRolled", -5.2, -2.3, -.08, 6); put("1951_FallenStatue_ShingleBed", 5.6, -4.6, at(h, 5.6, -4.6), 160); put("1959_ResearchAnnex_SaltShell", 3.4, 7.0, 2.16, -8)
    scatter(G_, 1500, (-18, 18, 1.7, 14), h, 6, both(free((-9.2, -2., 0, 7.9)), lambda x, y: y > float(edge(x)) + 1.25, out((3.4, 7., 4.4))), (.5, .95)); scatter(ROCKS, 24, (-15, 15, -9, -.6), h, 7, out((-5.2, -2.3, 2.8), (2.6, -.8, 3.), (8.9, -.6, 3.), (5.6, -4.6, 2.8), (2.4, -9.4, 2.4)), (.12, .32)); trees(("0661", 5.6, 8.5, 2.1, 0, 1.), ("1166", .4, 10, 2.1, 50, 1.)); shot("cliff", (5.2, -14.4, 3.3), (-.3, .8, 1.75), 26, (.4, -4.2, -.12))
def wood():
    """The farm that became a wood: a birch in the house, moss on the heap, a plan in the ferns."""
    start(libs=PLANTS); sp = ((0, 0, 4.4), (10.2, .6, 4.6), (-7.2, -2.4, 2.2), (4.6, -5.4, 1.6), (1.0, -5.9, .8), (-8.6, 4.0, 4.0), (9.2, -5.6, 2.2)); f = flat(wave(.16), *sp); under(-2.); far(); ground(f, -40, 40, -18, 46, .45)
    put("2445_HouseShell_TreeInside", 0, 0); put("2460_BuriedFoundation_ForestFloor", 10.2, .6, 0, 14); put("2446_RubbleKit_MossMound", -7.2, -2.4, 0, 10); put("2446_RubbleKit_RootedStump", 4.6, -5.4, 0, 16); put("2457_RelicFragments_RootPot", .9, -6.0, 0, 0); put("2459_ResearchAnnex_GlasshouseWing", -8.6, 4.6, 0, 16); put("2448_SolarCollector_BrambleFrame", 9.2, -5.6, 0, -10)
    ok = out((0, 0, 4.0), (0, -3.6, 1.2), (10.2, .6, 4.3), (-7.2, -2.4, 2.0), (4.6, -5.4, 1.5), (.9, -6., .8), (-8.6, 4., 3.6), (9.2, -5.6, 1.9)); scatter(G_, 1500, (-17, 17, -12, 14), f, 11, ok, (.45, .9)); scatter(("g0185", "0693", "0692", "g0185"), 80, (-16, 16, -10, 13), f, 12, ok); trees(("1161", -12.5, 9, 0, 0, 1.), ("1165", 6, 11.5, 0, 70, 1.), ("0661", -3, 12, 0, 0, 1.), ("1166", 15.5, 9, 0, 0, 1.), ("0661", -14, 1, 0, 0, 1.)); shot("wood", (5.8, -15.4, 3.6), (.9, -.4, 1.7), 26, (-2.2, -5.2, 0))
def greengate():
    """Forgotten memorial place in the wood: stair under the oak, green gate, bound door, open hand."""
    start(libs=PLANTS); hump = lambda x: np.clip((-np.asarray(x) - 4.6) / 1.4, 0, 1); h = lambda x, y: np.where(np.abs(np.asarray(x)) < 2.3, np.interp(np.asarray(y), [-.2, .5, 40], [-.02, 1.10, 1.5]), np.interp(np.asarray(y) - 1.0 * hump(x), [-6., -.9, .6, 40], [0, .10, 1.10, 1.6]) + 1.9 * hump(x) * np.clip((np.asarray(y) - 1.35) / .8, 0, 1)) + wave(.05)(x, y) * (np.abs(np.asarray(x)) > 2.6) - .015
    under(-2.); ground(h, -36, 36, -18, 46, .24); put("2458_MemorialStair_RootHeaved", 0, 0); put("2447_BrokenArch_IvyGate", -.1, 4.2, 1.10, 0); put("2455_SealedArchiveDoor_RootBound", -8.0, 1.2); put("2451_FallenStatue_OpenHand", 5.6, -5.2, 0, 24); put("2456_GlyphPanel_MossLetters", -4.6, -5.2, 0, 16); put("2441_ReliefPlaque_IvyWall", 6.7, 2.7, at(h, 6.7, 2.2) - .06, -8)
    ok = both(free((-2.7, 2.7, -4.4, 1.4), (-1.3, 1.3, -20, 6), (-11.2, -4.9, -1.2, 4.2)), out((-.1, 4.2, 3.5), (5.6, -5.2, 2.0), (-4.6, -5.2, 1.7), (6.7, 2.7, 2.0))); scatter(G_, 1300, (-15, 15, -12, 13), h, 13, ok, (.45, .9)); scatter(("g0185", "0693", "0692", "g0185"), 90, (-15, 15, -10, 13), h, 14, ok); trees(("1165", 9.5, 8, 1.3, 0, 1.), ("1161", -4.5, 11, 1.4, 60, 1.), ("0661", 4.2, 12.5, 1.4, 0, 1.), ("1166", -13, 6, 3., 0, 1.)); shot("greengate", (4.8, -14.6, 3.0), (-.9, -.2, 1.75), 26, (-1.0, -5.6, 0))
def hill():
    """Green meridian line: dome, sight hut, pillar, cairn and tower under the trees."""
    start(libs=PLANTS); sp = ((-1.6, 1.4, 4.5), (-10.2, 6.0, 3.8), (8.4, 1.6, 4.0), (3.4, -4.4, 2.0), (-5.2, -4.6, 1.4), (8.6, -5.6, 1.9), (-.9, -7.2, 2.4)); f = flat(wave(.14), *sp); under(-2.); far(); ground(f, -40, 40, -18, 46, .4, hole=lambda x, y: np.hypot(x + .9, y + 7.2) < 1.5)
    put("2453_ObservatoryDome_TreeThroughRibs", -1.6, 1.4); put("2454_SignalTower_IvyTower", -10.2, 6.0, 0, 14); put("2444_ObservationShelter_MossDome", 8.4, 1.6, 0, 0); put("2443_MeridianPillar_RootClasp", 3.4, -4.4); put("2449_InstrumentCasing_FernNest", -5.2, -4.6, 0, 18); put("2452_SurveyMarker_MossCone", 8.6, -5.6, 0, 10); put("2442_SkyMosaic_RootSplit", -.9, -7.2, .02, 12)
    ok = out((-1.6, 1.4, 4.1), (-10.2, 6., 3.4), (8.4, 1.6, 3.5), (3.4, -4.4, 1.7), (-5.2, -4.6, 1.2), (8.6, -5.6, 1.7), (-.9, -7.2, 2.3)); scatter(G_, 1500, (-17, 17, -13, 14), f, 15, ok, (.45, .85)); scatter(("0693", "0692", "g0185"), 60, (-16, 16, -10, 13), f, 16, ok); trees(("1165", 4.5, 11, 0, 0, 1.), ("1161", 14, 8, 0, 60, 1.), ("1166", -4.5, 13, 0, 0, 1.)); shot("hill", (4.4, -17.2, 4.4), (-.6, -.6, 1.7), 26, (1.5, -7.6, 0))
def care():
    """Site under care: shored house, roofed dig, sorted stones, mosaic and plaque on their stands."""
    start(libs=PLANTS); sp = ((-5.6, 1.6, 5.8), (5.8, 1.8, 5.2), (0.2, -4.7, 2.4), (-4.4, -6.4, 1.8), (10.8, -4.4, 2.6), (4.9, -6.0, 3.0)); f = flat(wave(.10), *sp); under(-2.); far(); ground(f, -40, 40, -18, 46, .45); slab(6.35, 7.55, -6.6, -5.85, .72, .77, "wall"); [slab(x, x + .07, y, y + .07, 0, .72, "wall") for x in (6.42, 7.41) for y in (-6.54, -5.98)]
    put("2945_HouseShell_ShoredWalls", -5.6, 1.6); put("2960_BuriedFoundation_CoveredTrench", 5.8, 1.8); put("2946_RubbleKit_SortedStacks", .1, -4.8, 0, 6); put("2946_RubbleKit_ConsolidatedStump", -4.4, -6.4, 0, 10); put("2942_SkyMosaic_LiftedPanels", 11.2, -4.0, 0, -28); put("2941_ReliefPlaque_PinnedPieces", 4.0, -6.0, 0, 8); put("2957_RelicFragments_MendedJar", 6.95, -6.2, .77, 0)
    ok = both(free((-11, -.4, -2.8, 6), (.6, 11, -2.2, 5.8)), out((.1, -4.8, 2.3), (-4.4, -6.4, 1.6), (11.2, -4., 2.6), (4., -6., 1.3), (6.95, -6.2, 1.2), (-2.1, -4.6, 1.))); scatter(G_, 1400, (-17, 17, -12, 13), f, 17, ok, (.4, .7)); trees(("1165", -12, 10, 0, 0, 1.), ("0661", 1.2, 11, 0, 60, 1.), ("1166", 13.5, 8.5, 0, 0, 1.)); shot("care", (4.4, -17.0, 4.8), (.1, -.8, 1.35), 26, (-1.9, -5.9, 0))
def works():
    """Measuring place in use again: braced annex, collectors, instrument under glass, dome and tower under repair."""
    start(libs=PLANTS); sp = ((8.4, 2.6, 5.4), (-2.2, 2.0, 5.2), (-11.6, 5.6, 4.6), (2.0, -5.4, 2.3), (-6.6, -4.6, 2.2), (8.6, -5.2, 2.6), (-12.2, -2.4, 1.7)); f = flat(wave(.10), *sp); under(-2.); far(); ground(f, -42, 42, -18, 46, .45)
    put("2959_ResearchAnnex_BoardedAndBraced", 8.6, 2.8, 0, -10); put("2953_ObservatoryDome_CanvasCover", -2.2, 2.0); put("2954_SignalTower_Scaffolded", -11.6, 5.6, 0, 16); put("2949_InstrumentCasing_UnderGlass", 2.0, -5.4, 0, 12); put("2952_SurveyMarker_RailedPoint", -6.6, -4.8, 0, 10); put("2943_MeridianPillar_BandedUpright", -12.2, -2.4); put("2948_SolarCollector_RestoredBay", 8.4, -5.2, 0, -14)
    ok = out((8.6, 2.8, 5.0), (-2.2, 2., 4.9), (-11.6, 5.6, 4.0), (2., -5.4, 1.9), (-6.6, -4.8, 1.8), (8.4, -5.2, 2.3), (-1.6, -5.4, 1.), (-12.2, -2.4, 1.7)); scatter(G_, 1500, (-18, 18, -12, 13), f, 18, ok, (.4, .7)); trees(("1165", 3.2, 12, 0, 0, 1.), ("0661", 15.5, 8.5, 0, 60, 1.)); shot("works", (4.2, -17.8, 4.6), (-.7, -.4, 1.95), 26, (-1.6, -5.8, 0))
def portal():
    """Old way into the hill, made safe: gated tunnel front, sealed door, timber steps to the arch on its centre."""
    start(libs=PLANTS); h = lambda x, y: np.interp(np.asarray(y), [-20, .0, .5, 6, 40], [0, 0, 3.0, 3.5, 5.5]) * np.clip((4.4 - np.asarray(x)) / .8, 0, 1) + np.interp(np.asarray(y), [-20, -.05, .3, 40], [0, 0, .94, 1.5]) * np.clip((np.asarray(x) - 3.6) / .8, 0, 1) + wave(.05)(x, y) * (np.asarray(y) > 1.5) - .015
    under(-2.); far(); ground(h, -38, 38, -18, 46, .24, hole=cut((-3.0, 3.0, .1, 5.0))); blocks(-22, -9.72, -.05, 0, 3.0, .40, 8); blocks(-6.68, -3.2, -.05, 0, 3.0, .40, 9); blocks(8.9, 24, -.02, 0, .94, .32, 10); blocks(3.2, 5.4, -.02, 0, .94, .32, 11); slab(-3.2, 3.2, .06, 5.3, 2.68, 3.05, "earth"); ground(lambda x, y: h(x, y) - .02, -3.5, 3.5, .55, 5.6, .24); slab(-3.2, -1.3, .04, 5.3, 0, 2.7, "earth"); slab(1.3, 3.2, .04, 5.3, 0, 2.7, "earth"); put("2950_UndergroundEntrance_GatedPortal", 0, 0); put("2955_SealedArchiveDoor_NewSeals", -8.2, 0); put("2958_MemorialStair_TimberOverlay", 7.1, 0); put("2947_BrokenArch_CentredRing", 7.1, 4.4, at(h, 7.1, 4.4), 0); put("2951_FallenStatue_Armature", -4.5, -4.4, 0, 14); put("2956_GlyphPanel_TableBed", 3.4, -4.8, 0, -12); put("2944_ObservationShelter_TimberCap", 13.4, 6.4, 1.05, 0)
    ok = both(free((-3.4, 3.4, -3.2, 5.6), (-11.4, -5., -3, 1.4), (5.2, 9, -3.4, 7.2), (-1.4, 1.4, -20, 0)), out((-4.5, -4.4, 1.3), (3.4, -4.8, 1.3), (13.4, 6.4, 3.4))); scatter(G_, 1300, (-16, 18, -12, 13), h, 19, ok, (.4, .75)); trees(("1165", -8, 9, 3.7, 0, 1.), ("0661", 1, 11, 3.8, 60, 1.), ("1166", 5.0, 13, 1.3, 0, 1.)); shot("portal", (5.6, -14.8, 3.4), (.2, 0, 1.65), 26, (.9, -3.9, 0))
SCENES = dict(shore=shore, landing=landing, point=point, cliff=cliff, wood=wood, greengate=greengate, hill=hill, care=care, works=works, portal=portal)
if __name__ == "__main__": [fn() for n, fn in SCENES.items() if not PICK or n in PICK]
