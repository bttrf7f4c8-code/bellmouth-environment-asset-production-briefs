#!/usr/bin/env python3
"""Assembly pictures of Batch_023.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_023.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Water, paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from util_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_023.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
def start(water=None, w=1280, h=720, samples=24, threads=2):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 8, threads) if QUICK else (w, h, samples, threads))); bpy.context.scene.view_settings.exposure = .35; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    m = bpy.data.materials.new("SceneWater"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.020, .034, .036, 1); p.inputs["Roughness"].default_value = .07; t = m.node_tree.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.3; t.inputs["Detail"].default_value = 4; c = m.node_tree.nodes.new("ShaderNodeTexCoord"); u = m.node_tree.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .22; u.inputs["Distance"].default_value = .12
    l = m.node_tree.links; l.new(c.outputs["Object"], t.inputs["Vector"]); l.new(t.outputs[0], u.inputs["Height"]); l.new(u.outputs["Normal"], p.inputs["Normal"]); WATERMAT.clear(); WATERMAT.append(m)
    if water is not None: plane("SceneWater", (-160, 160, -200, 60), water, m)
def plane(name, r, z, mat): me = bpy.data.meshes.new(name); me.from_pydata([(r[0], r[2], z), (r[1], r[2], z), (r[1], r[3], z), (r[0], r[3], z)], [], [(0, 1, 2, 3)]); me.materials.append(mat); bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me))
def paving(x0, x1, y0, y1, z=-.012, mat=LIME):
    """Stand-in quay floor: flat stone courses."""
    ctx = Ctx(5); b = ctx.b; y = y0; j = 0
    while y < y1 - .01:
        d = min(.62, y1 - y)
        for a, c, _, _, sid in courses(x1 - x0, [.2], .8, 1.6, 7100 + j, 0, 0., False, 0.): bx(b, FL, x0 + a + .005, x0 + c - .005, y + .005, y + d - .005, z - .10, z - .002 * (sid % 4), mat, sid, r=.006, grime=.6)
        y += d; j += 1
    bx(b, FL, x0, x1, y0, y1, z - .12, z - .02, GRIT, 3, r=0, grime=.8); o = bpy.data.objects.new("ScenePaving", core.to_mesh("ScenePaving%g" % x0, b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
def bank(x0, x1, y0, y1, fn):
    """Stand-in shore."""
    b = core.Buf(); core.field(b, x0, x1, y0, y1, .5, fn, GRIT); o = bpy.data.objects.new("SceneBank", core.to_mesh("SceneBank", b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
def put(desc, at=(0, 0, 0), yaw=0., pitch=0., mirror=False, parts=True):
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(math.radians(pitch), 4, "Y") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ Matrix.Translation(p) @ Matrix.Rotation(math.radians(y), 4, "Z")
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 600; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)

def wall(x0, x1, y, h, base=.55, mat=PLASTER, t=.45):
    """Stand-in house wall, face at y, body behind it."""
    ctx = Ctx(9); b = ctx.b; bx(b, FL, x0, x1, y, y + t, 0, h, mat, 1, r=0, grime=.35); core.wall_face(b, frame((x0, y, 0), (0, -1, 0)), courses(x1 - x0, [.28, .27], .6, 1., 11, 0, 0, False, 0.), depth=.10, joint=.010, rr=.018, dome=.012, amp=.005, spacing=.10, moss=.2) if base else None; o = bpy.data.objects.new("SceneWall", core.to_mesh("SceneWall%g" % x0, b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o); return o
def lamp(p, watt, r=.06, color=(1., .62, .30)): l = bpy.data.lights.new("SceneLamp", "POINT"); l.energy = watt; l.color = color; l.shadow_soft_size = r; o = bpy.data.objects.new("SceneLamp", l); o.location = p; bpy.context.scene.collection.objects.link(o)
def ground(): paving(-30, 30, -20, 20)
N = 4                                                                          # bays with a basin in the picture of the hall
def hall(glass=True):
    X = 4 * (N + 2); [put("PumpHall_ArchedBay", (4 * k, 0, 0)) for k in range(N + 2)]; put("PumpHall_EntranceGable"); put("PumpHall_EndWall", (X, 0, 0)); put("PumpHall_FloorBay"); put("PumpHall_FloorBay", (X, 0, 0), 180); plane("SceneFloor", (0, X, -6.08, 6.08), -1.37, bpy.data.materials.get("M_BM_LimestoneAshlar") or WATERMAT[0]); w = bpy.data.materials.new("SceneBasin"); w.use_nodes = True; p = next(n for n in w.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.035, .16, .15, 1); p.inputs["Roughness"].default_value = .06
    nt = w.node_tree; src = WATERMAT[0].node_tree; t = nt.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 2.4; c = nt.nodes.new("ShaderNodeTexCoord"); u = nt.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .25; u.inputs["Distance"].default_value = .05; nt.links.new(c.outputs["Object"], t.inputs["Vector"]); nt.links.new(t.outputs[0], u.inputs["Height"]); nt.links.new(u.outputs["Normal"], p.inputs["Normal"])
    for e in (-1, 1): plane("SceneBasin%d" % e, (4, X - 4, *sorted((e * 1.1, e * 3.4))), -.45, w)
    for k in range(1, N + 1):
        put("PumpHall_WalkBay", (4 * k, 0, 0)); put("PumpHall_WeirBay", (4 * k, 3.35, 0)); put("PumpHall_WeirBay", (4 * k + 4, -3.35, 0), 180)
        for e in (-1, 1): put(*(("PumpHall_PumpSet", (4 * k + 2, e * 5.55, .35)) if k % 2 else ("PumpHall_MainInlet", (4 * k + 2, e * 5.10, .35))), 0 if e > 0 else 180)
    for k in range(N + 2): put("PumpHall_PendantLamp", (4 * k + 2, 0, 8.40)); lamp((4 * k + 2, 0, 6.55), 160)
def pump_hall():
    """The hall seen from the entrance bay: walk, basins, weirs, pumps, mains."""
    start(samples=48); hall(); bpy.context.scene.view_settings.exposure = .75; shot("pump_hall", (2.2, -.25, 1.72), (14., .35, 2.35), 21, (12.2, .2, 0))
def pump_house():
    """The hall from outside with the main, the tower and the switch house."""
    start(samples=32); ground(); hall(); [put("MainPipe_Straight3m", (1.0 + 3 * k, -8.2, .90)) for k in range(6)]; [put("MainPipe_Saddle", (1.5 + 3 * k, -8.2, 0)) for k in range(6)]; put("MainPipe_SluiceValve", (19.0, -8.2, .90)); put("MainPipe_Elbow90", (1.0, -8.2, .90), 180); put("WaterTower_RivetedIron", (-7.5, 9.5, 0)); put("SwitchKiosk_RoundIron", (-3.6, 3.6, 0), -55); put("LampStandard_TwinArm", (-4.2, -2.6, 0), 90); shot("pump_house", (-15.5, -13.0, 2.1), (2.5, .6, 4.3), 25, (-2.6, .6, 0))
def wash_place():
    """Wash place of a street as in the concept picture: basin, arcade, taps, lanterns."""
    start(samples=32); ground(); wall(-2, 14, 0, 6.2); put("WashFountain_TwinBasin6m", (0, 0, 0)); put("WashFountain_TwinBasin6m", (6, 0, 0)); [put("WashFountain_ArcadeBay", (3 * k, -2.05, 0)) for k in range(4)]; put("WashFountain_ArcadeEnd", (12, -2.05, 0)); put("HoodedLantern_ScrollArm", (-1.1, 0, 3.6)); lamp((-1.1, -.98, 3.42), 35); put("MeterBox_Wall", (13.2, 0, 1.5)); put("PostBin_WillowBasket", (-1.5, -.6, 0), 10); put("LampStandard_TwinArm", (4.4, -6.2, 0), 20); put("FlywheelPump_CastHouse", (9.6, -6.0, 0), 30); shot("wash_place", (-5.2, -8.8, 1.75), (4.4, -1.6, 1.75), 25, (2.6, -3.4, 0))
def yard():
    """What one household needs: rain, well, sink, pipes, warm water, light."""
    start(samples=32); ground(); wall(-6, 7.5, 0, 3.6); put("RainKeg_WallBracket", (-3.6, 0, 0)); put("SinkPump_StoneSink", (-2.4, 0, 0)); put("MeterBox_Wall", (-4.7, 0, 1.5)); [put("HousePipe_Straight1m", (x, 0, 2.35)) for x in (-1.0, .5)]; put("HousePipe_TapBranch", (0, 0, 2.35)); put("CageLamp_Bulkhead", (-.35, 0, 2.05)); lamp((-.35, -.2, 1.8), 12); put("WallScupper_ClayPipe", (6.6, 0, 0)); put("FilterJar_TwoStage", (1.0, -.42, 0)); put("SandFilter_YardHut", (2.4, 0, 0)); put("YardWell_CurbAndLid", (-4.2, -3.6, 0)); put("CisternVault_Yard", (2.6, -5.4, 0), 12); put("HeaderTank_FourPost", (6.9, -3.4, 0)); put("SolarBox_BalconyTank", (-.9, -2.9, 0), -60); put("GardenLamp_TimberPost", (.9, -4.2, 0), 60); put("PostBin_WillowBasket", (-6.4, -2.2, 0), 40); shot("yard", (-7.6, -10.6, 2.6), (.9, -1.4, .95), 26, (-1.6, -3.9, 0))
def high_ground():
    """Water and wind above the town: mill, cistern, trestle channel, wind machines, mirrors."""
    start(samples=32); f = lambda X, Y: -.05 + .10 * np.sin(X * .31 + 1) * np.sin(Y * .27) - .0009 * np.maximum(0, -Y - 8) ** 2 * 2; b = core.Buf(); core.field(b, -40, 50, -26, 60, 1., f, GRIT); o = bpy.data.objects.new("SceneBank", core.to_mesh("SceneBank", b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
    put("TowerMill_Stone", (15.5, 9.5, 0), -20); put("CisternDrum_DomeStair", (4.6, 3.8, 0), -14); [put("Flume_TrestleBay3m", (-15.5 + 3 * k, 3.6, 0)) for k in range(5)]; put("Flume_SpoutEnd", (-.5, 3.6, 0)); put("MastGenerator_Yard", (-6.6, -3.0, 0), -25); put("FanRotor_GableFrame", (9.6, -4.2, 0), -35); [put("SolarTrough_MirrorRow", (-1.5 + 2.6 * k, -7.8, 0), -65) for k in range(2)]; put("JarBench_FourTaps", (4.0, -1.2, 0)) ; put("WellHouse_Octagon", (-11.5, -2.6, 0)); shot("high_ground", (-13.5, -20.5, 3.4), (3.2, 2.0, 3.6), 25, (2.2, -4.6, 0))
def water_edge():
    """Outlet of the town water at the shore."""
    start(.10, samples=32); put("SluiceOutfall_TwoGates", (0, 0, 0)); shot("water_edge", (-5.4, -7.2, 1.7), (.0, .4, .9), 28, None)

if __name__ == "__main__":
    for f in (pump_hall, pump_house, wash_place, yard, high_ground, water_edge):
        if not PICK or f.__name__ in PICK: f()
