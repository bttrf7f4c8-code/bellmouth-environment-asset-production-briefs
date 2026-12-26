#!/usr/bin/env python3
"""Assembly pictures of Batch_036.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_036.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from civ_base import *
from kit_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_036.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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
def all_textures():
    """Folder of links: this batch first, then the other batches of the repository (the stand-ins use a few of their textures)."""
    import glob, tempfile
    d = tempfile.mkdtemp(prefix="orra_tex_")
    for f in sorted(glob.glob(f"{HERE}/textures/*.png")) + sorted(glob.glob(f"{HERE}/../Batch_*/textures/*.png"), reverse=True):
        q = os.path.join(d, os.path.basename(f))
        if not os.path.exists(q): os.symlink(os.path.abspath(f), q)
    return d
TEX = all_textures()
def link(name, b): o = bpy.data.objects.new(name, core.to_mesh(name, b, TEX)); bpy.context.scene.collection.objects.link(o)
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
    m = bpy.data.materials.new("ScenePlaster"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.56, .47, .36, 1); p.inputs["Roughness"].default_value = .9; me = bpy.data.meshes.new("SceneWallFace"); me.from_pydata([(x0, y, -.2), (x1, y, -.2), (x1, y, h), (x0, y, h), (x0, y + t, -.2), (x1, y + t, -.2), (x1, y + t, h), (x0, y + t, h)], [], [(0, 1, 2, 3), (3, 2, 6, 7), (4, 7, 6, 5), (0, 3, 7, 4), (1, 5, 6, 2)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneWallFace", me))
    b = PBuf(); coursed(b, (A([0, y - .03, 0]), np.stack([X, Z, -Y], 1)), x0, x1 - x0, [.28, .27], .6, 1., 11, 0., depth=.10, spacing=.12); link("SceneWall%g" % x0, b)
def conn(desc, name): return next(c["pos_m"] for a in MAN["assets"] if a["name"].endswith("_" + desc) for c in a["snap"]["connections"] if c["name"] == name)
def side_wall(x, y0, y1, h, sgn):
    """Stand-in house wall along Y; its face looks to sgn * X."""
    m = bpy.data.materials.get("ScenePlaster") or bpy.data.materials.new("ScenePlaster"); me = bpy.data.meshes.new("SceneSideWall"); t = -sgn * .45; me.from_pydata([(x, y0, -.2), (x, y1, -.2), (x, y1, h), (x, y0, h), (x + t, y0, -.2), (x + t, y1, -.2), (x + t, y1, h), (x + t, y0, h)], [], [(0, 1, 2, 3), (4, 5, 6, 7), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneSideWall", me))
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

def hearth(x, y):
    """Stand-in brick forge."""
    b = PBuf(); bricks(b, (x - .45, y - .42, 0), X, Z, .90, .76, 3); [bricks(b, (x + s * .45, y + (-.42 if s > 0 else .42), 0), Y * s, Z, .84, .76, 4 + s) for s in (-1, 1)]; block(b, (.94, .88, .05), (x, y, .785), mat=IRON, seed=6, r=.006, step=.1, amp=.001); g = np.random.default_rng(int(x * 10) + 50)
    [blob(b, (x + g.normal(0, .13), y + g.normal(0, .12), .82 + g.uniform(0, .04)), (.035, .03, .026), GRIT, 60 + i, 2, .2, 3.) for i in range(46)]; link("SceneHearth%g" % x, b); lamp((x, y - .05, .92), 26, .10, (1., .42, .14))
def ceiling(x0, x1, y0, y1, z):
    """Stand-in roof beams along Y."""
    b = PBuf(); [beam(b, (x, y0, z + .09), (x, y1, z + .09), .14, .18, TIMBER, 300 + i, r=.008, step=(.5, .08, .08), amp=.002) for i, x in enumerate(np.arange(x0 + .5, x1, 1.1))]; link("SceneBeams", b)

def joinery():
    """Joiner's shop: island bench under the lamp, glazed tool store, tool chest, boards by the wall, tub of offcuts."""
    start(samples=56); dim(.75); boards_floor(-3.6, 3.6, -5.2, 0); wall(-3.6, 3.6, 0, 3.4); side_wall(-3.6, -5.2, 0, 3.4, 1); ceiling(-3.6, 3.6, -5.2, 0, 3.25); put("ToolStore_GlazedDoors", (.35, -.27, 0)); put("JoinersIsland_FourVises", (-.35, -2.35, 0)); put("RiseFallLamp_ThreeShades", (-.35, -2.35, 3.25)); lights("RiseFallLamp_ThreeShades", (-.35, -2.35, 3.25), 22); put("NarrowToolRack_DoorSide", (-1.35, 0, .45)); put("BoardRack_Upright", (-2.55, 0, 0)); put("ToolChest_OpenLid", (2.35, -.42, 0), -8); put("OffcutTub_Staves", (-3.15, -1.45, 0)); put("BenchCupboard_FrontVise", (-3.30, -2.75, 0), 90); put("ClampLamp_BendableNeck", (-3.02, -3.15, .88), 90)
    soft((3.3, -4.6, 2.7), (-.6, -1.6, 1.), 170, 3.); shot("joinery", (2.35, -6.1, 1.72), (-.35, -1.0, 1.12), 24, None)
def kilnyard():
    """Yard of the pottery: kiln with its door open, the loaded car on the rails, drying trolley, small kiln, firewood."""
    start(samples=48); paving(-4.6, 4.6, -5.6, 3.6, z=-.165); y0 = -.6; put("CarKiln_ArchDoor", (-.6, y0, 0)); q = conn("CarKiln_ArchDoor", "door hinge"); put("CarKiln_HingedDoor", (-.6 + q[0], y0 + q[1], 0), -104); put("CarKiln_WareCar", (-.6, y0 - 2.55, 0)); put("WareTrolley_SixTiers", (2.35, -1.25, -.165), -18); put("TopKiln_LidRaised", (2.75, .65, -.165), -20); put("OffcutBay_FourStalls", (-3.7, 1.55, -.165), 38)
    shot("kilnyard", (3.55, -7.3, 1.70), (-.25, -1.0, 1.25), 25, (1.15, -3.25, -.165))
def pottery():
    """Throwing room: two driven wheels, treadle wheel, ware boards on the wall, small parts of the trade."""
    start(samples=56); dim(.75); paving(-3.2, 3.2, -4.6, 0); wall(-3.2, 3.2, 0, 3.1); side_wall(-3.2, -4.6, 0, 3.1, 1); put("TwinWheels_BeltDrive", (-1.15, -.72, 0)); put("WareBoards_WallBrackets", (1.05, 0, .85)); put("TreadleWheel_StandUp", (1.05, -1.0, 0), 12); put("WareTrolley_SixTiers", (-2.72, -2.35, 0), 90); put("OffcutTub_Staves", (2.35, -.42, 0)); put("TopKiln_LidRaised", (2.60, -1.75, 0), -40)
    soft((3.0, -4.2, 2.5), (-.6, -.8, .9), 150, 3.); shot("pottery", (1.70, -5.3, 1.66), (-.15, -.6, 1.05), 24, None)
def sailloft():
    """Sail loft: long table with the machine, a whole sail on the hoist, cloth rack, bench of the sailmaker."""
    start(samples=56); dim(.8); boards_floor(-4.2, 4.2, -6.2, 0); wall(-4.2, 4.2, 0, 5.0); side_wall(-4.2, -6.2, 0, 5.0, 1); ceiling(-4.2, 4.2, -6.2, 0, 4.86); put("WholeSail_RepairHoist", (-.95, -.85, 0)); put("LoftTable_SewingMachine", (.25, -2.85, 0)); put("ClothRack_FiveBolts", (2.85, -.62, 0)); put("SailmakersBench_ToolTray", (-2.75, -3.1, 0), 72); put("FoldedJib_TwoTies", (-2.9, -1.55, 0), 25); put("SmallJib_OneHook", (1.45, 0, 2.2))
    soft((3.8, -5.6, 3.6), (-.8, -1.4, 1.6), 330, 3.6); shot("sailloft", (2.75, -7.9, 1.72), (-.10, -1.4, 1.72), 23, None)
def weaving():
    """Weaving and tailoring room: broad loom, creel, fitting platform, table loom, sewing box."""
    start(samples=56); dim(.75); boards_floor(-4.0, 4.0, -5.8, 0); wall(-4.0, 4.0, 0, 3.2); side_wall(-4.0, -5.8, 0, 3.2, 1); put("BroadLoom_OverheadBeater", (-1.75, -1.35, 0)); put("SpoolCreel_FortyEight", (1.10, -.42, 0)); put("FittingForms_CoatAndSmock", (2.95, -1.95, 0), -58); put("TableLoom_FourLevers", (-3.35, -3.45, 0), 78); bench(.35, 1.75, -3.35, .74, .62); put("SewingBox_FoldOutTrays", (.75, -3.35, .74), 8); put("BenchForm_Waistcoat", (1.42, -3.30, .74), -12)
    soft((3.6, -5.2, 2.6), (-.8, -1.4, 1.), 230, 3.); shot("weaving", (1.55, -6.7, 1.70), (-.35, -1.0, 1.08), 23, None)
def metal():
    """Smithy and fitter's shop: hood over two forges, machine bench, vise stand, parts cabinet, wall bins, swinging funnel."""
    start(samples=56); dim(.62); paving(-4.0, 4.0, -5.6, 0); wall(-4.0, 4.0, 0, 3.9); side_wall(-4.0, -5.6, 0, 3.9, 1); hearth(-2.52, -.95); hearth(-1.28, -.95); put("ForgeHood_FanDrum", (-1.90, -.95, 1.95)); put("MachineBench_PillarDrill", (1.55, -.42, 0)); put("TiltBins_WallRack", (2.55, 0, 1.15)); put("FumeArm_SwingFunnel", (.55, 0, 2.35)); put("RevolvingPartsCabinet_EightSides", (3.35, -1.75, 0), 12); put("ViseStand_CastFoot", (.15, -2.10, 0), -18); put("ToolWall_LongSaws", (-4.0, -2.95, .75), 90)
    soft((3.6, -5.0, 3.0), (-.6, -.8, 1.), 210, 3.); shot("metal", (1.35, -6.6, 1.72), (-.35, -.6, 1.32), 23, None)
def woodyard():
    """Timber yard: rack, log cradle, offcut bay, folding sawbuck."""
    start(samples=48); paving(-4.8, 4.8, -5.6, .6); wall(-4.8, 4.8, .45, 3.4); put("TimberRack_ThreeTiers", (-1.85, .0, 0)); put("OffcutBay_FourStalls", (2.25, .42, 0)); put("LogCradle_ChainDogs", (-.55, -2.65, 0), 7); put("FoldingSawbuck_ThinLogs", (2.75, -1.75, 0), -24); put("OffcutTub_Staves", (.72, -.05, 0))
    shot("woodyard", (3.1, -7.2, 1.72), (.0, -.9, .92), 25, (3.75, -.75, 0))
def tannery():
    """Tannery corner: trough and table, beam for one hide."""
    start(samples=48); paving(-3.4, 3.4, -4.6, 0); wall(-3.4, 3.4, 0, 3.0); put("TannersTable_StoneTrough", (-.75, -.72, 0)); put("FleshingBeam_RawHide", (2.10, -1.35, 0), 28)
    shot("tannery", (1.5, -5.0, 1.68), (.05, -.6, .92), 26, (-3.0, -1.2, 0))
def window(x, w, z0, z1):
    """Stand-in window: a pale evening pane with bars, just in front of the wall face."""
    m = bpy.data.materials.new("SceneSky"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Emission Color"].default_value = (.95, .70, .45, 1); p.inputs["Emission Strength"].default_value = 1.1; me = bpy.data.meshes.new("SceneSky"); me.from_pydata([(x - w / 2, -.004, z0), (x + w / 2, -.004, z0), (x + w / 2, -.004, z1), (x - w / 2, -.004, z1)], [], [(0, 1, 2, 3)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneSky", me)); b = PBuf()
    for k in (-1, -.33, .33, 1): beam(b, (x + k * w / 2, -.015, z0), (x + k * w / 2, -.015, z1), .03, .045 if abs(k) < 1 else .07, GREEN, 5, up=X, **CK)
    for z in (z0, (z0 * 2 + z1) / 3, (z0 + z1 * 2) / 3, z1): beam(b, (x - w / 2, -.015, z), (x + w / 2, -.015, z), .03, .045 if z0 < z < z1 else .07, GREEN, 6, **CK)
    link("SceneWindow", b)
def wall_gap(x0, x1, h, d0, d1, dh):
    """Stand-in wall with one doorway from d0 to d1, dh high."""
    m = bpy.data.materials.get("ScenePlaster") or bpy.data.materials.new("ScenePlaster"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.56, .47, .36, 1); p.inputs["Roughness"].default_value = .9
    for i, (a, b_, z0, z1) in enumerate(((x0, d0, -.2, h), (d1, x1, -.2, h), (d0, d1, dh, h))): me = bpy.data.meshes.new("SceneW%d" % i); t = .30; me.from_pydata([(a, 0, z0), (b_, 0, z0), (b_, 0, z1), (a, 0, z1), (a, t, z0), (b_, t, z0), (b_, t, z1), (a, t, z1)], [], [(0, 1, 2, 3), (5, 4, 7, 6), (1, 5, 6, 2), (4, 0, 3, 7), (3, 2, 6, 7), (0, 4, 5, 1)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneW%d" % i, me))
    me = bpy.data.meshes.new("SceneBack"); me.from_pydata([(d0 - 1.5, 1.6, 0), (d1 + 1.5, 1.6, 0), (d1 + 1.5, 1.6, h), (d0 - 1.5, 1.6, h)], [], [(0, 1, 2, 3)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneBack", me)); lamp(((d0 + d1) / 2, .9, 1.9), 14, .15)
if __name__ == "__main__":
    for f in (joinery, kilnyard, pottery, sailloft, weaving, metal, woodyard, tannery):
        if not PICK or f.__name__ in PICK: f()
