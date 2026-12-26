#!/usr/bin/env python3
"""Assembly pictures of Batch_028.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_028.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from civ_base import *
from kit_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_028.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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
    block(b, (x1 - x0, y1 - y0, .05), ((x0 + x1) / 2, (y0 + y1) / 2, z - .095), mat=GRIT, seed=3, r=.004, step=2., amp=0., grime=1.)      # bed under the joints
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
def conn(desc, name): return next(c["pos_m"] for a in MAN["assets"] if a["name"].endswith("_" + desc) for c in a["snap"]["connections"] if c["name"] == name)
def side_wall(x, y0, y1, h, sgn):
    """Stand-in house wall along Y; its face looks to sgn * X."""
    m = bpy.data.materials.get("ScenePlaster") or bpy.data.materials.new("ScenePlaster"); me = bpy.data.meshes.new("SceneSideWall"); t = -sgn * .45; me.from_pydata([(x, y0, 0), (x, y1, 0), (x, y1, h), (x, y0, h), (x + t, y0, 0), (x + t, y1, 0), (x + t, y1, h), (x + t, y0, h)], [], [(0, 1, 2, 3), (4, 5, 6, 7), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneSideWall", me))
def lamp(p, watt, r=.06, color=(1., .62, .30)): l = bpy.data.lights.new("SceneLamp", "POINT"); l.energy = watt; l.color = color; l.shadow_soft_size = r; o = bpy.data.objects.new("SceneLamp", l); o.location = p; bpy.context.scene.collection.objects.link(o)


def lights(desc, at, watt, yaw=0., only=None):
    """Point lights on the light points of a mesh."""
    a = math.radians(yaw)
    for c in next(q for q in MAN["assets"] if q["name"].endswith("_" + desc))["snap"]["connections"]:
        if c["name"].startswith(("light", "fire")) and (only is None or c["name"] in only): p = c["pos_m"]; lamp((at[0] + p[0] * math.cos(a) - p[1] * math.sin(a), at[1] + p[0] * math.sin(a) + p[1] * math.cos(a), at[2] + p[2]), watt, .05)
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

def cottage():
    """One cottage room after the kitchen picture: stove, green cupboard, shelves, gate-leg table."""
    start(samples=56); dim(.75); boards_floor(-2.6, 3.4, -4.2, 0); wall(-2.6, 3.4, 0, 2.7); side_wall(-2.6, -4.2, 0, 2.7, 1)
    put("CornerStove_ArchedDoor", (-1.95, -.42, 0)); lights("CornerStove_ArchedDoor", (-1.95, -.42, 0), 5); put("GreenCupboard_KneadingSlide", (-.62, -.26, 0)); put("BracketShelves_SpiceJars", (-.62, 0, 1.42)); put("PegRail_NarrowShelf", (.62, 0, 1.65)); put("WallSlab_IronBrackets", (.66, 0, 0)); put("WallBasin_CopperBowl", (1.80, 0, 0)); put("HangingSafe_LatticeDoor", (2.75, 0, 1.05))
    put("DropLeafTable_GateLeg", (.10, -2.15, 0), 8); put("CutLoaf_SmallBoard", (-.10, -2.22, .75), 14); put("ShellDish_FlutedRim", (.38, -2.12, .75)); put("OneCupKettle_SideGrip", (-1.95, -.42, .765), 30); put("SmallPot_BailHandle", (.40, -.27, .90)); put("BatterBowl_LoopHandle", (.92, -.28, .90), 200); put("HandMortar_PouringLip", (-.95, -.30, .90)); soft((3.0, -3.6, 2.3), (0, -.6, .9), 120); shot("cottage", (1.55, -4.7, 1.62), (-.25, -.5, 1.12), 26, None)
def parlour():
    """The tiled chimney front and the inside of the small bread oven."""
    start(samples=56); dim(.75); boards_floor(-3, 3.4, -4, 0); wall(-3, 3.4, 0, 2.7); put("TiledArch_FireBasket", (-1.35, 0, 0)); lamp((-1.35, -.12, .32), 6); put("OvenBulge_MouthFront", (1.15, 0, 0)); put("PegRail_NarrowShelf", (-.02, 0, 1.6)); soft((3.0, -3.4, 2.2), (0, -.3, .9), 110); shot("parlour", (.9, -4.0, 1.55), (-.10, 0, 1.0), 27, (2.75, -.9, 0))
def bakery():
    """A bakery: range with hood, island under the ceiling rack, bench with troughs, pantry wall."""
    start(samples=56); dim(.8); paving(-5, 6, -6.4, 0); wall(-5, 6, 0, 3.4); side_wall(-5, -6.4, 0, 3.4, 1); put("BakeryRange_CopperHood", (-2.7, -.47, 0)); lights("BakeryRange_CopperHood", (-2.7, -.47, 0), 5); put("PantryWall_ThreeBays", (.55, 0, 0)); put("SpiceWall_DrawersAndJars", (3.2, 0, .85)); put("StoneIsland_FourPiers", (-1.6, -2.75, 0)); put("OvalRack_CeilingChains", (-1.6, -2.75, 3.4))
    put("BakeryBench_DoughTroughs", (2.6, -2.9, 0), 180); put("LongBoard_ThreeRims", (2.5, -2.86, .90), 180); put("DoughBasin_TwoLugs", (-2.35, -2.75, .92), 30); put("DoughRoller_OnCradle", (-1.2, -2.70, .92), 12); put("TeaUrn_TwoTaps", (4.6, -.30, .9)); bench(4.1, 5.1, -.32, .9, .6); soft((4.6, -6.0, 2.8), (-1, -1.2, 1), 260, 3.4); shot("bakery", (.35, -6.7, 1.72), (-.35, -.8, 1.28), 23, (-3.35, -2.3, 0))
def dining():
    """The hall fireplace and the long table."""
    start(samples=56); dim(.45); paving(-5, 6, -7, 0); wall(-5, 6, 0, 4.2); put("HallHearth_CeramicColumns", (0, 0, 0)); lamp((0, -.25, .55), 26, .16); put("HallTable_EighteenSeats", (.4, -3.3, 0), 4); put("FishPlatter_OvalLugs", (.1, -3.35, .76), 6); put("BreadBoard_CrumbTrough", (1.4, -3.2, .76), 12); put("TeaUrn_TwoTaps", (-1.2, -3.45, .76)); put("StockCauldron_IronStand", (-3.1, -1.5, 0), 20); lights("StockCauldron_IronStand", (-3.1, -1.5, 0), 4); [lamp((x, -3.3, 2.7), 24, .12) for x in (-1.6, 2.4)]; shot("dining", (-4.0, -6.7, 1.75), (.15, -1.6, 1.05), 25, (2.7, -1.3, 0))
def yard():
    """The town oven with loaves on a carry board, the wash trough on the house wall, the oven bulge."""
    start(samples=48); paving(-9, 9, -8, 3.4); wall(-9, 9, 3.4, 5); put("TownOven_TwoMouths", (-2.6, .2, 0)); lamp((-3.58, -.85, 1.25), 14, .12); put("WashTrough_CopperPipe", (3.3, 3.4, 0)); put("OvenBulge_SlateCone", (6.4, 3.4, 0)); bench(.2, 2.3, -1.9, .78, .55); put("CarryBoard_SixteenLoaves", (1.25, -1.9, .78)); put("FloorMortar_GuidedPestle", (3.4, -.5, 0), -12); shot("yard", (5.2, -7.4, 1.75), (.15, .6, 1.45), 24, (2.6, -1.0, 0))
def table():
    """The small hand-held pieces side by side on one table."""
    start(samples=56); wall(-3, 3, .55, 2.6); paving(-3, 3, -3, .55); bench(-1.35, 1.35, 0, .80, .92)
    for d, x, y, a in (("SmallPot_BailHandle", -1.08, .20, 20), ("OneCupKettle_SideGrip", -.72, .22, 150), ("BatterBowl_LoopHandle", -.32, .20, 200), ("DoughBasin_TwoLugs", .28, .12, 25), ("BreadBoard_CrumbTrough", .90, .10, -8), ("HandMortar_PouringLip", -1.06, -.18, 0), ("RoundBoard_RimAndScraper", -.62, -.16, 0), ("HerbBoard_RockerKnife", -.12, -.24, 8), ("ShellDish_FlutedRim", .30, -.30, 0), ("TaperedPin_LeatherLoop", -.62, -.10, 12), ("TastingSpoon_HookEnd", .52, -.34, 20), ("CutLoaf_SmallBoard", .92, -.32, -10)): put(d, (x, y, .80 + (.075 if d.startswith("Tapered") else 0)), a)
    soft((2.4, -2.4, 2.4), (0, 0, .8), 60, 1.6); shot("table", (-.35, -2.10, 1.85), (0, -.02, .82), 34, None)

if __name__ == "__main__":
    for f in (cottage, parlour, bakery, dining, yard, table):
        if not PICK or f.__name__ in PICK: f()
