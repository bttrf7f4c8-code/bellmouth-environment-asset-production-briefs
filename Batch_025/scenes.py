#!/usr/bin/env python3
"""Assembly pictures of Batch_025.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_025.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Water, paving, quay, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from farm_glass import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_025.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
def start(water=None, w=1280, h=720, samples=24, threads=2):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 8, threads) if QUICK else (w, h, samples // 2 + 4, threads))); bpy.context.scene.view_settings.exposure = .35; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    m = bpy.data.materials.new("SceneWater"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.020, .034, .036, 1); p.inputs["Roughness"].default_value = .07; t = m.node_tree.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.3; t.inputs["Detail"].default_value = 4; c = m.node_tree.nodes.new("ShaderNodeTexCoord"); u = m.node_tree.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .22; u.inputs["Distance"].default_value = .12
    l = m.node_tree.links; l.new(c.outputs["Object"], t.inputs["Vector"]); l.new(t.outputs[0], u.inputs["Height"]); l.new(u.outputs["Normal"], p.inputs["Normal"]); WATERMAT.clear(); WATERMAT.append(m)
    if water is not None: plane("SceneWater", (-160, 160, -200, 60), water, m)
def plane(name, r, z, mat): me = bpy.data.meshes.new(name); me.from_pydata([(r[0], r[2], z), (r[1], r[2], z), (r[1], r[3], z), (r[0], r[3], z)], [], [(0, 1, 2, 3)]); me.materials.append(mat); bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me))
def link(name, b): o = bpy.data.objects.new(name, core.to_mesh(name, b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
HOLES = []
def paving(x0, x1, y0, y1, z=-.012, mat=LIME, d=.62):
    """Stand-in street floor of flat slabs, left open where HOLES (x0, x1, y0, y1) hold track."""
    b = PBuf(); y = y0; j = 0
    while y < y1 - .01:
        e = min(d, y1 - y); x = x0
        for l in split_len(x1 - x0, .8, 1.6, np.random.default_rng(7100 + j)):
            if not any(h[0] < x + l - .02 and h[1] > x + .02 and h[2] < y + e - .02 and h[3] > y + .02 for h in HOLES): block(b, (l - .010, e - .010, .10), (x + l / 2, y + e / 2, z - .05 - .002 * (j % 3)), mat=mat, seed=j * 91 + abs(int(x * 7)), r=.008, step=.3, amp=.002, grime=.6)
            x += l
        y += e; j += 1
    link("ScenePaving%g_%g" % (x0, y0), b)
def bank(x0, x1, y0, y1, fn, mat=GRIT, step=.5):
    """Stand-in ground."""
    b = core.Buf(); core.field(b, x0, x1, y0, y1, step, fn, mat); link("SceneBank", b)
def put(desc, at=(0, 0, 0), yaw=0., pitch=0., mirror=False, parts=True):
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(math.radians(pitch), 4, "Y") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (getattr(G, "PARTS", {}).get(desc, ()) if parts else ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ Matrix.Translation(p) @ Matrix.Rotation(math.radians(y), 4, "Z")
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 600; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)

def wall(x0, x1, y, h, t=.45):
    """Stand-in house wall, face at y, on a stone foot."""
    m = bpy.data.materials.new("ScenePlaster"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.56, .47, .36, 1); p.inputs["Roughness"].default_value = .9; me = bpy.data.meshes.new("SceneWallFace"); me.from_pydata([(x0, y, 0), (x1, y, 0), (x1, y, h), (x0, y, h), (x0, y + t, 0), (x1, y + t, 0), (x1, y + t, h), (x0, y + t, h)], [], [(0, 1, 2, 3), (3, 2, 6, 7), (4, 7, 6, 5), (0, 3, 7, 4), (1, 5, 6, 2)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneWallFace", me))
    b = PBuf(); coursed(b, (A([0, y - .03, 0]), np.stack([X, Z, -Y], 1)), x0, x1 - x0, [.28, .27], .6, 1., 11, 0., depth=.10, spacing=.12); link("SceneWall%g" % x0, b)
def lamp(p, watt, r=.06, color=(1., .62, .30)): l = bpy.data.lights.new("SceneLamp", "POINT"); l.energy = watt; l.color = color; l.shadow_soft_size = r; o = bpy.data.objects.new("SceneLamp", l); o.location = p; bpy.context.scene.collection.objects.link(o)

def ground(fn, r=(-46, 60, -40, 70)):
    """Stand-in meadow: ground with short grass near the camera."""
    bank(*r, fn, SOIL, .5)
def grass(c, r, n, fn, seed, keep=lambda x, y: True, size=(.10, .24)):
    b = PBuf(); g = np.random.default_rng(seed); p = np.c_[g.uniform(c[0] - r[0], c[0] + r[0], n), g.uniform(c[1] - r[1], c[1] + r[1], n)]; p = p[[keep(*q) for q in p]]; z = fn(p[:, 0], p[:, 1]); m = len(p); blades(b, np.c_[p, z - .01], g.uniform(0, 6.28, m), g.uniform(.1, .5, m), g.uniform(.3, 1.2, m), g.uniform(*size, m), .010, CELL["grass_river"], seed, 3); link("SceneGrass%d" % seed, b)
def pathway(x0, x1, y0, y1, z=.0): b = PBuf(); field(b, x0, x1, y0, y1, .12, lambda x, y: z + .02 * np.sin(x * 1.3) * np.sin(y * 2.1) + .018 * noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * 3, 3).reshape(x.shape), GRIT, lambda x, y, z: np.broadcast_to([.3, .1, .4, .5], x.shape + (4,))); link("ScenePath%g_%g" % (x0, y0), b)

def farm():
    """The communal farm after the farm picture: greenhouse, chard field, sluice channel, wagon path."""
    f = lambda x, y: np.where((np.abs(y + 4.6) < .72) & (x > -13) & (x < 15), -.86, -.07 + .06 * np.sin(x * .23) * np.sin(y * .31) * sstep(9, 16, np.hypot(x, y)) + .22 * sstep(9, 30, y) * (y - 9) * .3); start(samples=40)
    b = core.Buf(); core.field(b, -40, 60, -34, 70, .24, f, SOIL); link("SceneBank", b)
    for k in range(6): put("GlassHall_DoorBay" if k == 1 else "GlassHall_Bay", (3 * k, 4.4, 0)); [put("GlassHall_VineRow", (3 * k + .1, 4.4 + y, .05)) for y in ((1.15, 1.8) if k == 1 else (-1.8, -1.15, 1.15, 1.8))]
    put("GlassHall_Gable", (0, 4.4, 0)); put("GlassHall_Gable", (18, 4.4, 0), 180); put("GlassHall_DoorLeaf", (3 + .588, 1.4, 0), -98)
    [put("VegetableField_ChardRows", (-1.5 + 4 * k, -1.35, 0)) for k in range(5)]; pathway(-12, 20, .3, 1.25, -.02); put("SluiceChannel_HandWheel", (-4.5, -4.6, 0)); put("SluiceChannel_HandWheel_Water", (-4.5, -4.6, 0)); put("SluiceChannel_Straight", (-8.5, -4.6, 0)); put("SluiceChannel_Straight_Water", (-8.5, -4.6, 0)); [(put("SluiceChannel_Straight", (-.5 + 4 * k, -4.6, 0)), put("SluiceChannel_Straight_Water", (-.5 + 4 * k, -4.6, -.14))) for k in range(3)]
    put("HarvestStand_TwelveCrates", (-3.2, 3.2, 0), 12); grass((-4, -6.6), (9, 1.25), 5200, f, 1); grass((3, -3.6), (13, .32), 2400, f, 2); grass((-6, 5), (4.6, 3.2), 3000, f, 3, lambda x, y: not (abs(x + 3.2) < 1.9 and abs(y - 3.2) < 1)); shot("farm", (-8.6, -7.4, 1.75), (2.6, .2, 1.25), 27, (4.2, .75, 0))
def greenhouse():
    """Inside the greenhouse: path, staging, plants."""
    start(samples=48)
    for k in range(6): put("GlassHall_DoorBay" if k == 2 else "GlassHall_Bay", (3 * k, 0, 0)); [put("GlassHall_VineRow", (3 * k + .1, y, .05)) for y in ((1.15, 1.8) if k == 2 else (-1.8, -1.15, 1.15, 1.8))]
    put("GlassHall_Gable", (0, 0, 0)); put("GlassHall_Gable", (18, 0, 0), 180); put("GlassHall_DoorLeaf", (6 + .588, -3, 0), -80); put("GlassHall_Staging", (7.6, -1.25, 0), 180); put("GatheringTrug_Vegetables", (6.6, -1.2, .853), 20); plane("SceneGround", (-60, 60, -60, 60), -.06, bpy.data.materials.get("M_BM_Soil") or bpy.data.materials[0]); shot("greenhouse", (1.2, -.35, 1.62), (9.0, .05, 1.75), 22, (9.7, .25, 0))
def fields():
    """How the field pieces join: ridges, bend, stubble, young and ripe grain."""
    start(samples=32); T = math.radians(22.5); plane("SceneGround", (-90, 90, -90, 90), -.10, bpy.data.materials.get("M_BM_Soil") or bpy.data.materials[0]); [put("VegetableField_ChardRows", (4 * k, 0, 0)) for k in range(2)]; put("ContourField_Bend22", (8, 0, 0)); x, y = 8 + 12 * math.sin(T), 12 * (1 - math.cos(T)); put("ContourField_Bend22", (x, y, 0), 22.5); [put("YoungGrain_DrilledBlock", (4 * k, 3.4, 0)) for k in range(2)]; [put("GrainBlock_TroddenLane", (4 * k - 2, 7.0 + 3 * j, -.05)) for k in range(3) for j in range(2)]; [put("StubbleField_CartRuts", (-7.6 + 0 * k, .9 + 6 * k, 0), 180 * k) if k == 0 else put("StubbleField_CartRuts", (-1.6, .9 + 6 * k, 0), 180) for k in range(2)]; shot("fields", (-10.5, -8.5, 4.6), (2.4, 2.6, 0), 27, (-1.0, 1.75, 0))
def garden():
    """A household garden behind a house."""
    f = lambda x, y: -.02 + .05 * np.sin(x * .7) * np.sin(y * .6); start(samples=40); ground(f, (-30, 34, -26, 30)); wall(-9, 9, 5.2, 5.4); pathway(-.6, .6, -4.8, 5.0, .0); put("LeanToFrame_WallGlass", (3.0, 5.2, 0)); put("ToolCupboard_TwoDoors", (-1.7, 5.2, 0)); put("PlanterTable_Yard", (5.7, 4.5, 0)); put("GardenGateway_StonePiers", (0, -4.6, 0)); put("GardenGateway_GreenLeaf", (-.51 + .0, -4.6, 0), -70)
    put("HerbSpiral_FieldStone", (-3.0, .1, 0)); put("KitchenPlot_FourRidges", (1.5, -1.4, .0)); put("BeanWigwam_SevenPoles", (2.5, 2.1, 0)); put("BerryBush_HoopRing", (-3.7, 2.7, 0)); put("CompostBasket_Wattle", (-5.4, 4.2, 0)); put("DipBarrel_BoardLid", (1.15, 4.4, 0)); put("ClocheRow_GlassBells", (4.6, -.4, 0)); [put("HoopEdging_BentWillow", (1.4 + 2 * k, -3.0, 0)) for k in range(2)]; [put("ReedScreen_Movable", (-6.2 + 1.5 * k, -2.2 - .2 * k, 0), 10 - 20 * k) for k in range(2)]; put("GatheringTrug_Vegetables", (.85, -.2, 0), 30); [put("ClayGutter_StoneBed", (-6 + 2 * k, -3.6, .12 - .04 * k)) for k in range(2)]; [put("ClayGutter_StoneBed_Water", (-6 + 2 * k, -3.6, .12 - .04 * k)) for k in range(2)]
    grass((0, -.5), (8, 5.4), 9000, f, 5, lambda x, y: abs(x) > .65 and not (1.4 < x < 4.1 and -2.7 < y < -.1) and math.hypot(x + 3, y - .1) > 1.0, (.06, .15)); shot("garden", (-4.4, -8.6, 2.5), (.5, .6, .75), 26, (.1, 1.4, 0))
def stores():
    """Barn, compost row, rick, gateway and field wall of the communal farm."""
    f = lambda x, y: -.02 + .06 * np.sin(x * .3) * np.sin(y * .35) + .08 * sstep(8, 30, y) * (y - 8) * .5; start(samples=36); ground(f); put("CartBarn_HayLoft", (2.5, 5.2, 0)); put("CompostRow_ThreeBays", (9.6, 4.4, 0), -12); put("HayRick_StaddleStones", (-4.4, 6.4, 0)); put("WagonGateway_ThreePiers", (0, -4.0, 0)); put("WagonGateway_WagonLeaf", (-2.05, -4.0, 0), -78); put("WagonGateway_WagonLeaf", (2.05, -4.0, 0), 66, mirror=True); put("StepTanks_HandPump", (-7.2, 1.2, 0), 72)
    [put("FieldWall_DryStoneRail", (3.9 + 4 * k, -4.0, 0)) for k in range(3)]; [put("FieldWall_DryStoneRail", (-6.9 - 4 * k, -4.0, 0)) for k in range(3)]; put("HarvestStand_TwelveCrates", (6.4, .3, 0), -20); grass((-1, -3.5), (10, 4.5), 9000, f, 6, lambda x, y: abs(x) > 1.9 and abs(y + 4) > .35, (.08, .2)); shot("stores", (-5.6, -11.0, 1.9), (1.0, 1.4, 1.35), 27, (.6, -1.0, 0))
def orchard():
    """Trained trees, canes and the bean arch, with the two-level bed."""
    f = lambda x, y: -.02 + .04 * np.sin(x * .5) * np.sin(y * .45); start(samples=36); ground(f, (-30, 40, -26, 40)); wall(-10, 14, 6.4, 3.0); [put("Espalier_TwoTrees", (-6 + 4 * k, 6.2, 0)) for k in range(4)]; [put("BeanTunnel_WalkThrough", (4 * k, 1.2, 0)) for k in range(2)]; [put("CaneRow_TPosts", (-1 + 4.8 * k, 4.0, 0)) for k in range(2)]; pathway(-9, 9, .75, 1.65, .0); put("TierBed_LongTwoLevel", (-4.6, 4.0, 0)); put("HerbCircle_DippingBasin", (-4.6, -2.0, 0)); grass((0, 0), (10, 6.0), 9000, f, 7, lambda x, y: math.hypot(x + 4.6, y + 2) > 2.7 and not .7 < y < 1.7 and not (abs(x + 4.6) < 2.6 and 2.9 < y < 5.1), (.06, .16)); shot("orchard", (-9.8, -6.8, 2.7), (.6, 2.0, .8), 26, (-1.4, 1.1, 0))

if __name__ == "__main__":
    for f in (farm, greenhouse, fields, garden, stores, orchard):
        if not PICK or f.__name__ in PICK: HOLES.clear(); f()
