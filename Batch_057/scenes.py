#!/usr/bin/env python3
"""Assembly pictures of Batch_057.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_057.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from kv_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_057.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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
HOLES = []; MAN = json.load(open(f"{HERE}/manifest.json"))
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
    s.render.filepath = os.path.join(OUT, f"_assembly_{name}.png"); bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)

def wall(x0, x1, y, h, t=.45):
    """Stand-in house wall, face at y, on a stone foot."""
    m = bpy.data.materials.new("ScenePlaster"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.56, .47, .36, 1); p.inputs["Roughness"].default_value = .9; me = bpy.data.meshes.new("SceneWallFace"); me.from_pydata([(x0, y, 0), (x1, y, 0), (x1, y, h), (x0, y, h), (x0, y + t, 0), (x1, y + t, 0), (x1, y + t, h), (x0, y + t, h)], [], [(0, 1, 2, 3), (3, 2, 6, 7), (4, 7, 6, 5), (0, 3, 7, 4), (1, 5, 6, 2)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneWallFace", me))
    b = PBuf(); coursed(b, (A([0, y - .03, 0]), np.stack([X, Z, -Y], 1)), x0, x1 - x0, [.28, .27], .6, 1., 11, 0., depth=.10, spacing=.12); link("SceneWall%g" % x0, b)
def conn(desc, name): return next(c["pos_m"] for a in MAN["assets"] if a["name"].endswith("_" + desc) for c in a["snap"]["connections"] if c["name"] == name)
def side_wall(x, y0, y1, h, sgn):
    """Stand-in house wall along Y; its face looks to sgn * X."""
    m = bpy.data.materials.get("ScenePlaster") or bpy.data.materials.new("ScenePlaster"); me = bpy.data.meshes.new("SceneSideWall"); t = -sgn * .45; me.from_pydata([(x, y0, 0), (x, y1, 0), (x, y1, h), (x, y0, h), (x + t, y0, 0), (x + t, y1, 0), (x + t, y1, h), (x + t, y0, h)], [], [(0, 1, 2, 3), (4, 5, 6, 7), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneSideWall", me))
def lamp(p, watt, r=.06, color=(1., .62, .30)): l = bpy.data.lights.new("SceneLamp", "POINT"); l.energy = watt; l.color = color; l.shadow_soft_size = r; o = bpy.data.objects.new("SceneLamp", l); o.location = p; bpy.context.scene.collection.objects.link(o)


def lights(desc, at, watt, yaw=0., only=None):
    """Point lights on the light points of a mesh."""
    a = math.radians(yaw)
    for c in next(q for q in MAN["assets"] if q["name"].endswith("_" + desc))["snap"]["connections"]:
        if c["name"].startswith("light") and (only is None or c["name"] in only): p = c["pos_m"]; lamp((at[0] + p[0] * math.cos(a) - p[1] * math.sin(a), at[1] + p[0] * math.sin(a) + p[1] * math.cos(a), at[2] + p[2]), watt, .05)
def dim(k):
    """Turn the sun and the sky down for an evening picture."""
    for o in bpy.data.objects:
        if o.type == "LIGHT" and o.data.type == "SUN": o.data.energy *= k
    for n in bpy.context.scene.world.node_tree.nodes:
        if n.type == "BACKGROUND": n.inputs["Strength"].default_value *= k


def soft(p, look, watt, size=2.4, color=(1., .86, .70)):
    """Large soft light, as if from a window or an open door."""
    l = bpy.data.lights.new("SceneSoft", "AREA"); l.energy = watt; l.size = size; l.color = color; o = bpy.data.objects.new("SceneSoft", l); o.location = p; o.rotation_euler = (Vector(look) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); bpy.context.scene.collection.objects.link(o)
def boards_floor(x0, x1, y0, y1):
    """Stand-in floor of planks along X."""
    b = PBuf(); g = np.random.default_rng(5); y = y0; k = 0
    while y < y1 - .01: w = min(g.uniform(.16, .21), y1 - y); beam(b, (x0, y + w / 2, -.020), (x1, y + w / 2, -.020), w - .003, .036, TIMBER, 40 + k, r=.003, step=(.5, .06, .03), amp=.0008, grime=.5); y += w; k += 1
    link("SceneBoards", b)
def bench(x0, x1, y, z, d=.6):
    """Stand-in table top."""
    b = PBuf(); top_boards(b, x0, x1, y - d / 2, y + d / 2, z, .05, 4, 77); [beam(b, (x, y + s * (d / 2 - .06), 0), (x, y + s * (d / 2 - .06), z - .05), .07, .07, OILED, 78, up=X, **OK) for x in (x0 + .1, x1 - .1) for s in (-1, 1)]; link("SceneBench", b)


def supper():
    """A kitchen in the middle of the evening: range, hearth, corner worktop and larder, the table laid."""
    start(samples=56); dim(.62); boards_floor(0, 6.1, -6.4, 0); wall(0, 6.1, 0, 2.9); side_wall(0, -6.4, 0, 2.9, 1); side_wall(6.1, -6.4, 0, 2.9, -1); put("CornerTop_Preserving", (0, 0, 0), 90); put("DinnerRange_LidUp", (2.72, 0, 0)); put("CraneHearth_PotOverFire", (4.32, 0, 0)); put("CornerLarder_OpenDoors", (6.1, 0, 0))
    put("SupperTable_LaidForSix", (3.1, -2.75, 0)); put("LadderRack_OnRopes", (3.1, -2.75, 2.95)); put("DishStand_TwoTubs", (.05, -2.55, 0), 90); lamp((2.55, -.55, .55), 5); lamp((4.32, -.30, .45), 14, .10); lamp((3.1, -2.75, 1.10), 5, .03); soft((3.4, -6.0, 2.6), (3, -1, .9), 120, 2.6); shot("supper", (3.05, -6.15, 1.66), (3.02, -.8, 1.02), 21)
def washed():
    """The same kind of room, washed and put away."""
    start(samples=56); dim(.80); paving(0, 6.4, -6.2, 0); wall(0, 6.4, 0, 2.9); side_wall(0, -6.2, 0, 2.9, 1); side_wall(6.4, -6.2, 0, 2.9, -1); put("PorcelainSink_CastLegs", (.95, 0, 0)); put("ScrubbedCounter_TinTop", (2.40, 0, 0)); put("BrightRange_BrassRail", (4.02, 0, 0)); put("HonedTop_DrainGrooves", (5.62, 0, 0)); put("CopperRail_SevenPans", (5.50, 0, 1.92)); put("PinCradle_ThreePins", (2.40, 0, 1.30))
    put("TiledFender_WaveRoundel", (0, -2.75, 0), 90); put("GlazedLarder_InOrder", (6.4, -1.75, 0), -90); put("ScrubbedTable_BenchesUp", (3.35, -2.85, 0), 6); soft((3.6, -5.9, 2.6), (3, -1, .9), 190, 2.8); shot("washed", (3.6, -6.0, 1.66), (3.05, -.8, 1.05), 21)
def worn():
    """An old kitchen where nothing is thrown away."""
    start(samples=56); dim(.62); boards_floor(0, 6.6, -6.2, 0); wall(0, 6.6, 0, 2.8); side_wall(0, -6.2, 0, 2.8, 1); side_wall(6.6, -6.2, 0, 2.8, -1); put("ProppedHearth_OddTiles", (1.25, 0, 0)); put("StrappedRange_BrickFoot", (3.02, 0, 0)); put("TiedSlab_IronBand", (4.42, 0, 0)); put("ProppedSink_LeadPatch", (5.85, 0, 0)); put("NailBeam_PatchedPans", (4.46, 0, 1.95)); put("CrateRack_OddJars", (5.85, 0, 1.35))
    put("HollowedCounter_CrateDrawer", (0, -2.7, 0), 90); put("PatchedLarder_ClothDoor", (6.6, -1.75, 0), -90); put("RingedTable_OddSeats", (3.25, -2.95, 0), -5); lamp((1.25, -.25, .30), 9, .09); lamp((3.25, -3.0, 2.3), 12, .06); soft((3.4, -5.9, 2.5), (3, -1, .9), 120, 2.6); shot("worn", (3.3, -6.0, 1.66), (3.2, -.8, 1.0), 21)
def ovens():
    """The three yard ovens in the evening."""
    start(samples=48); paving(-9, 9, -7, 3.4); wall(-9, 9, 3.4, 4.2); put("GardenOven_FireLit", (-3.0, .3, 0), 10); lamp((-2.85, -.75, 1.15), 9, .08); put("CubeOven_PantileRoof", (.2, .6, 0)); put("BandedOven_RubbleDrum", (3.3, .2, 0), -10); shot("ovens", (.6, -6.8, 1.72), (.12, .3, 1.02), 27, (1.75, -.6, 0))
def bakehouse():
    """Bread on its way: dough on the table, loaves cooling behind it."""
    start(samples=56); dim(.75); paving(-3.6, 3.6, -5, 0); wall(-3.6, 3.6, 0, 2.9); put("BakerTable_ProofingCloth", (-.45, -1.75, 0), 4); bench(-2.6, 1.6, -.36, .86, .60); put("CoolingTower_FourTiers", (-1.95, -.36, .86)); put("LoafBasket_ClothLined", (-1.05, -.36, .86), 10); put("BoardsRack_FourBoards", (-.25, -.36, .86)); put("TinSteps_EighteenTins", (.62, -.30, .86)); put("AshBreads_BurntPeel", (1.18, -.42, .86), 60); put("PinCradle_ThreePins", (-.25, 0, 1.55)); put("GlazedLarder_InOrder", (2.5, 0, 0))
    soft((2.6, -4.6, 2.5), (-.4, -1, .9), 130, 2.4); shot("bakehouse", (1.35, -4.75, 1.66), (-.22, -.7, 1.0), 26, (-2.35, -1.55, 0))
def small(name, rows, tops=.80):
    start(samples=56); wall(-3, 3, .55, 2.6); paving(-3, 3, -3, .55); bench(-1.35, 1.35, 0, tops, .92); [put(d, (x, y, tops), a) for d, x, y, a in rows]; soft((2.4, -2.4, 2.4), (0, 0, .8), 60, 1.6); shot(name, (-.35, -2.10, 1.85), (0, -.02, .84), 34, None)
def table_used():
    """Small pieces in use."""
    small("table_used", (("StewPot_LidAside", -1.05, .20, 10), ("TeaKettle_OnWarmer", -.55, .20, 0), ("BatterRing_WhiskAndEggs", -.02, .18, 0), ("SpiceWheel_Turning", .52, .20, 0), ("HerbMortar_Square", 1.05, .20, 0), ("PieBoard_CutPastry", -.90, -.24, 6), ("SupperPlate_FishAndGreens", -.22, -.24, 0), ("SpoonRest_SauceDrip", .14, -.30, 10), ("CheeseBoard_KnifeAndRind", .58, -.24, -6), ("PinOnDough", 1.06, -.22, 12)))
def table_clean():
    """Small pieces washed and put in order."""
    small("table_clean", (("EnamelCasserole_Oval", -1.02, .20, 8), ("GooseKettle_SideGrip", -.52, .22, 160), ("NestedBowls_FiveSizes", .05, .16, 0), ("PlateStand_SixPlates", .62, .20, 14), ("FootedMortar_White", 1.08, .20, 0), ("BoardStand_Drying", -.85, -.24, 8), ("ServerSet_PiercedAndLadle", -.20, -.26, 0), ("TinSteps_EighteenTins", .45, -.24, 0), ("BoardsRack_FourBoards", 1.05, -.24, -12)))
def table_worn():
    """Small pieces that were mended instead of replaced."""
    small("table_worn", (("RivetedPot_BoardLid", -1.05, .20, 10), ("TinSpoutKettle_Dented", -.52, .22, 170), ("StapledBowl_Onions", -.02, .20, 0), ("StapledPlate_OnWireStand", .45, .22, 165), ("HoopedMortar_ScrewLock", .92, .20, 0), ("KeyedBoard_BurntRings", -.92, -.22, 5), ("HollowedBoard_WireLoops", -.25, -.24, -6), ("WornSpoon_SplicedHandle", .20, -.28, 12), ("BoundPin_WhittledPeg", .62, -.24, 20), ("AshBreads_BurntPeel", 1.05, -.12, 80)))

if __name__ == "__main__":
    for f in (supper, washed, worn, ovens, bakehouse, table_used, table_clean, table_worn):
        if not PICK or f.__name__ in PICK: f()
