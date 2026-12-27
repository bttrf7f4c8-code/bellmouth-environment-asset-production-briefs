#!/usr/bin/env python3
"""Assembly pictures of Batch_054.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_054.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Water, paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from util_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_054.blend"); OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []; K = [0]
def start(water=None, w=1280, h=720, samples=32, threads=2, exposure=.35):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear(); K[0] = 0
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 8, threads) if QUICK else (w, h, samples, threads))); bpy.context.scene.view_settings.exposure = exposure; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    m = bpy.data.materials.new("SceneWater"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.020, .034, .036, 1); p.inputs["Roughness"].default_value = .07; t = m.node_tree.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.3; t.inputs["Detail"].default_value = 4; c = m.node_tree.nodes.new("ShaderNodeTexCoord"); u = m.node_tree.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .35; u.inputs["Distance"].default_value = .06
    l = m.node_tree.links; l.new(c.outputs["Object"], t.inputs["Vector"]); l.new(t.outputs[0], u.inputs["Height"]); l.new(u.outputs["Normal"], p.inputs["Normal"]); WATERMAT.clear(); WATERMAT.append(m)
    if water is not None: plane("SceneWater", (-160, 160, -200, 60), water, m)
def link(name, b): K[0] += 1; o = bpy.data.objects.new(name, core.to_mesh(f"{name}{K[0]}", b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o); return o
def plane(name, r, z, mat): me = bpy.data.meshes.new(name); me.from_pydata([(r[0], r[2], z), (r[1], r[2], z), (r[1], r[3], z), (r[0], r[3], z)], [], [(0, 1, 2, 3)]); me.materials.append(mat); bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me))
def paving(x0, x1, y0, y1, z=0., mat=LIME, d=.62, lo=.8, hi=1.6):
    """Stand-in floor of flat stone courses, top at z."""
    ctx = Ctx(5); b = ctx.b; y = y0; j = 0
    while y < y1 - .01:
        e = min(d, y1 - y)
        for a, c, _, _, sid in courses(x1 - x0, [.2], lo, hi, 7100 + j, 0, 0., False, 0.): bx(b, FL, x0 + a + .005, x0 + c - .005, y + .005, y + e - .005, z - .10, z - .002 - .002 * (sid % 4), mat, sid, r=.006, grime=.6)
        y += e; j += 1
    bx(b, FL, x0, x1, y0, y1, z - .12, z - .02, GRIT, 3, r=0, grime=.8); link("ScenePaving", b)
def soil(x0, x1, y0, y1, fn, mat=None, step=.35):
    """Stand-in ground."""
    b = core.Buf(); core.field(b, x0, x1, y0, y1, step, fn, mat or GRAVEL); link("SceneSoil", b)
def put(desc, at=(0, 0, 0), yaw=0., parts=True, turn=None):
    """Mesh at a place; its moving parts follow on their connection points. turn = {part: (axis, degrees)}."""
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z"); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); ax, dg = (turn or {}).get(d, ("Z", y)); c.matrix_world = M @ Matrix.Translation(p) @ Matrix.Rotation(math.radians(dg), 4, ax)
def shot(name, eye, look, lens=30, figure=None, shift=0.):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = 0; cam.data.shift_y = shift; cam.data.clip_end = 600; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    os.makedirs(OUT, exist_ok=True); s.render.filepath = f"{OUT}/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
def wall(x0, x1, y, h, base=.55, mat=PLASTER, t=.45, z=0., yaw=None):
    """Stand-in house wall, face at y looking towards -Y, body behind it."""
    ctx = Ctx(9); b = ctx.b; bx(b, FL, x0, x1, y, y + t, z, z + h, mat, 1, r=0, grime=.35); core.wall_face(b, frame((x0, y, z), (0, -1, 0)), courses(x1 - x0, [.28, .27], .6, 1., 11, 0, 0, False, 0.), depth=.10, joint=.010, rr=.018, dome=.012, amp=.005, spacing=.10, moss=.2) if base else None; tb(b, FL, x0 - .1, x1 + .1, y - .12, y + t, z + h, z + h + .10, LIME, 3, checks=0); o = link("SceneWall", b)
    if yaw: o.matrix_world = Matrix.Translation(yaw[0]) @ Matrix.Rotation(math.radians(yaw[1]), 4, "Z")
def lamp(p, watt, r=.06, color=(1., .62, .30)): l = bpy.data.lights.new("SceneLamp", "POINT"); l.energy = watt; l.color = color; l.shadow_soft_size = r; o = bpy.data.objects.new("SceneLamp", l); o.location = p; bpy.context.scene.collection.objects.link(o)

def rain_court():
    """Roofed pieces in a small court: jar rack, meter niche, lantern and rain barrel on the wall, pump and lamp in front."""
    start(); paving(-6.5, 7.5, -6.5, 1.0); wall(-6.5, 7.5, 0, 4.2); put("JarRack_TiledHood", (-3.9, 0, 0)); put("MeterAlcove_TiledPent", (-1.2, 0, 0)); put("PenticeLantern_ShingleHood", (1.0, 0, 2.05)); lamp((1.0, -.29, 2.22), 14); put("RainButt_SlattedBooth", (2.7, 0, 0)); [put("CoveredGutter_LeafGuard2m", (x, -.13, 4.10)) for x in (-6.4, -4.4, -2.4, -.4, 1.6, 3.6)]; put("SunBench_GlazedLeanTo", (5.2, 0, 0))
    put("PumpShelter_LeanTo", (-2.6, -3.1, 0)); put("CanopyLamp_TwinEave", (4.2, -3.2, 0)); lamp((3.74, -3.2, 2.7), 16); lamp((4.66, -3.2, 2.7), 16); put("SwingBin_CopperHood", (3.4, -.6, 0)); shot("rain_court", (-7.2, -10.6, 1.75), (.6, -1.1, 1.75), 29, (1.0, -2.4, 0))
def spring_houses():
    """Fountain niche, closed well and cistern house around a paved place."""
    start(); paving(-9, 9, -7, 6); put("AlcoveFountain_SlateHood", (-4.6, .8, 0)); put("WellHouse_HatchGable", (.4, -1.6, 0), -14); put("CisternHouse_TapPorch", (5.2, 1.2, 0), -8); put("CanopyLamp_TwinEave", (-1.9, 1.6, 0), 15); put("SwingBin_CopperHood", (2.7, .7, 0)); shot("spring_houses", (-6.8, -9.4, 1.75), (1.2, -.2, 1.45), 29, (-2.7, -1.8, 0))
def rain_works():
    """Boarded tower, wind turret and filter house, joined by the cased main with valve kiosk and bends."""
    start(); soil(-16, 18, -10, 16, lambda X, Y: -.02 + .03 * np.sin(X * .6) * np.cos(Y * .7)); put("FilterShed_Verandah", (4.6, 1.4, 0)); put("WaterTower_BoardedIn", (-3.2, 2.0, 0)); put("WindTurret_LouvredHouse", (10.2, 4.6, 0), 0, turn={"WindTurret_Drum": ("Z", 25)}); z = .245; y = -1.4; [put("CasedPipe_Straight2m", (x, y, z)) for x in (-7, -5, -3, -1, 2, 4)]; put("CasedPipe_ValveKiosk", (1, y, z)); put("CasedPipe_Elbow90", (6, y, z)); put("CasedPipe_Straight2m", (6.3, y + .3, z), 90)
    shot("rain_works", (-7.4, -9.2, 1.9), (2.6, 1.2, 2.25), 26, (2.4, -2.9, 0))
def quay_side():
    """Coastal pieces on a quay: fountain block, pump, chest, lamp, bin and the hose tank."""
    start(water=-1.6); paving(-9, 10, -3.6, 6, d=.8, lo=1., hi=1.9); b = core.Buf(); core.wall_face(b, frame((-9, -3.6, -4.), (0, -1, 0)), courses(19, [.5] * 8, .9, 1.7, 21, 0, 0, False, 0.), depth=.3, joint=.012, rr=.03, dome=.02, amp=.01, spacing=.14, moss=.3); link("SceneQuay", b); wall(-9, 10, 3.6, 4.4, mat=PLASTER)
    put("QuayFountain_WaveWornBlock", (-4.9, 1.7, 0)); put("QuayPump_StoneJacket", (-1.5, 1.0, 0)); put("QuaySwitchChest_OnPiers", (1.4, 3.6, 0)); put("LeeLantern_WindShield", (3.1, 3.6, 2.1)); lamp((3.1, 3.3, 2.3), 14); put("QuayLamp_FenderPost", (-3.1, -2.2, 0)); lamp((-3.1, -2.86, 2.74), 25); put("NetBin_StoneFoot", (3.0, 2.8, 0)); put("QuayTank_HoseArm", (5.6, -1.9, 0)); put("LashedCask_CanvasFunnel", (7.0, 3.6, 0)); [put("DugoutGutter_2m", (x, 3.46, 4.3)) for x in (-6, -4, -2, 0, 2, 4)]; put("DugoutGutter_EndSpout", (6, 3.46, 4.3))
    shot("quay_side", (-9.6, -7.0, 1.95), (1.2, .7, 1.25), 27, (.7, -.6, 0))
def headland():
    """Dune well, slab cistern, drum turbine, sun frame and jar on open ground, with the stave pipe."""
    start(water=-2.6); h = lambda X, Y: .10 * np.sin(X * .5 + .6) * np.cos(Y * .45) * core.sstep(2.2, 5., np.abs(Y)) - 3.4 * core.sstep(-5.5, -12., Y); soil(-20, 22, -14, 20, h); put("DuneWell_WindWall", (-5.4, .4, 0), 12); put("HeadlandCistern_SlabDome", (1.2, 2.3, 0)); put("DrumTurbine_StoneBase", (6.2, 1.2, 0), 0, turn={"DrumTurbine_Rotor": ("Z", 20)}); put("SaltGlassFrame_StoneWeights", (4.0, -2.2, 0), 8); put("NettedJar_StoneCradle", (-2.4, 1.2, 0)); z = .30; [put("StavePipe_Straight2m", (x, -2.6, z)) for x in (-9, -7, -5, -3)]; put("TideValve_Chest", (-1, -2.6, z)); put("StavePipe_ThrustBend90", (0, -2.6, z)); put("StavePipe_Straight2m", (.3, -2.3, z), 90); put("NettedJar_StoneCradle", (9.0, 2.6, 0), 40)
    shot("headland", (-8.6, -8.6, 2.3), (1.4, .4, .95), 27, (-3.6, -1.0, 0))
def sea_wall():
    """Sea outfall with its flap at low water, filter shed with the roped roof behind."""
    start(water=-.78); b = core.Buf(); [core.wall_face(b, frame((x, -.0, -.9), (0, -1, 0)), courses(l, [.42, .40, .40, .40, .38, .40], .7, 1.4, 31 + int(x), 0, 0, False, 0.), depth=.3, joint=.012, rr=.03, dome=.02, amp=.01, spacing=.10, moss=.4) for x, l in ((-9.5, 8.0), (1.42, 9.))]; link("SceneSeaWall", b); paving(-9.5, 10.4, .02, 8., 1.52, d=.8, lo=1., hi=1.9); put("SeaOutfall_FlapGate", (0, 0, 0), turn={"SeaOutfall_Flap": ("X", -24)}); put("TarredFilterShed_RopedRoof", (3.9, 2.4, 1.52)); put("QuayLamp_FenderPost", (-3.4, 1.6, 1.52)); put("NetBin_StoneFoot", (-.9, 1.3, 1.52)); soil(-9.5, 10.4, -9, .1, lambda X, Y: -.86 + .10 * core.sstep(-3, -.2, Y) + .06 * np.sin(X * 1.3) * np.cos(Y * 1.1) - .25 * np.exp(-(X / .9) ** 2), None, .25)
    shot("sea_wall", (-5.8, -7.4, .95), (1.1, 1.0, 1.35), 28, (1.4, 1.5, 1.52))
def old_square():
    """Repaired pieces in a square: hexagonal fountain, mended lamp, cabinet, lantern, barrel, bin, pump."""
    start(); paving(-8, 9, -7, 3.4); wall(-8, 9, 3.4, 4.4); put("HexFountain_TwoNewSlabs", (0, -.6, 0)); put("SleevedLamp_NewShaft", (-3.2, .6, 0)); lamp((-3.2, .6, 3.17), 25); put("BrickCabinet_OddDoors", (2.6, 3.4, 0)); put("OldLantern_NewPanels", (4.6, 3.4, 2.1)); lamp((4.6, 3.06, 2.32), 14); put("OldBarrel_NewHoops", (6.4, 3.4, 0)); put("OldBin_NewSlats", (4.3, 2.2, 0)); put("BoardedPump_NewCheeks", (5.4, -1.2, 0), -20); [put("MendedGutter_ThreeLengths2m", (x, 3.27, 4.3)) for x in (-6, -4, -2, 0, 2, 4)]; put("StapledJar_IronCradle", (-.6, 2.7, 0)); shot("old_square", (-7.4, -7.8, 1.75), (1.6, .6, 1.45), 28, (2.6, -.6, 0))
def old_works():
    """Repaired tank tower, post mill, filter shed, cistern and well with the mended main."""
    start(); soil(-18, 22, -12, 18, lambda X, Y: -.02 + .03 * np.sin(X * .6) * np.cos(Y * .7)); put("OldTank_NewStaves", (-3.6, 1.6, 0)); put("OldFilterShed_NewPanels", (3.0, .8, 0)); put("PostMill_NewWeatherboards", (9.6, 5.2, 0), 0, turn={"PostMill_Sails": ("Y", 17)}); put("OldCistern_RebuiltCorner", (-9.4, 4.0, 0), 10); put("OldWell_SplicedPosts", (6.6, -2.4, 0), 12); y, z = -1.9, .21; [put("MendedPipe_SleeveStraight2m", (x, y, z)) for x in (-7, -5, -3, 0)]; put("MendedPipe_ValveBypass", (-1, y, z)); put("MendedPipe_RivetedElbow90", (2, y, z)); put("MendedPipe_SleeveStraight2m", (2.3, y + .3, z), 90); put("OldSunFrame_OddPanes", (-.4, 3.4, 0)); shot("old_works", (-8.4, -9.4, 1.9), (2.2, 1.2, 2.2), 26, (.6, -3.2, 0))
def rotors():
    """The wall rotors side by side on a gable wall, with the mended outfall below."""
    start(); paving(-6, 7, -6, .5); wall(-6, 7, 0, 5.4); put("ShroudRotor_GableHood", (-3.6, 0, 3.6), 0, turn={"ShroudRotor_Fan": ("Y", 12)}); put("ReefedRotor_WallSpar", (-.4, 0, 3.4), 0, turn={"ReefedRotor_Sails": ("Y", 20)}); put("OddBladeRotor_Yoke", (2.8, 0, 3.5), 0, turn={"OddBladeRotor_Wheel": ("Y", 8)}); put("CoveredGutter_SettlingBox", (4.6, -.13, 3.0)); put("DugoutGutter_EndSpout", (-6.0, -.13, 2.2)); put("BrickCabinet_OddDoors", (-1.9, 0, 0)); shot("rotors", (-3.6, -7.6, 1.8), (.3, 0, 2.55), 27, (1.0, -1.2, 0))
def drains():
    """Covered channel mouth and mended drain mouth in one bank."""
    start(); soil(-9, 9, .3, 9, lambda X, Y: 1.55 + .5 * core.sstep(-5, -1.5, X) * core.sstep(1.6, -1.2, X) * core.sstep(.4, .8, Y) + .12 * np.sin(X * .7) * np.cos(Y * .6)); soil(-9, 9, -8, .5, lambda X, Y: -.02 + .04 * np.sin(X * .9) * np.cos(Y * .8)); b = core.Buf(); [core.wall_face(b, frame((x, .05, -.1), (0, -1, 0)), courses(l, [.42] * 4, .7, 1.4, 41 + i, 0, 0, False, 0.), depth=.3, joint=.012, rr=.03, dome=.02, amp=.01, spacing=.10, moss=.4) for i, (x, l) in enumerate(((-9, 5.95), (-.05, 1.8), (4.25, 4.75)))]; link("SceneBankWall", b); put("CulvertMouth_CoveredChannel", (-1.55, 0, 0)); put("OldOutfall_NewLintel", (3.0, 0, 0)); shot("drains", (-4.4, -6.6, 2.1), (1.0, -.5, .7), 27, (.9, -2.6, 0))
ALL = [rain_court, spring_houses, rain_works, quay_side, headland, sea_wall, old_square, old_works, rotors, drains]
for f in ALL:
    if not PICK or f.__name__ in PICK: f()
