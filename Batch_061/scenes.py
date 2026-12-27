#!/usr/bin/env python3
"""Assembly pictures of Batch_061.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_061.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Floors, plain walls,
windows and benches are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from sc_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_061.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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


def seat(x0, x1, y0, y1, h):
    """Stand-in built-in bench."""
    b = PBuf(); block(b, (x1 - x0, y1 - y0, h - .03), ((x0 + x1) / 2, (y0 + y1) / 2, (h - .03) / 2), np.eye(3), OILED, 91, r=.004, step=(.6, .3, .3), amp=0.); block(b, (x1 - x0 + .03, y1 - y0 + .03, .03), ((x0 + x1) / 2, (y0 + y1) / 2, h - .015), np.eye(3), TIMBER, 92, r=.004, step=(.3, .3, .03), amp=.0006, grime=.4); link("SceneSeat%g" % x0, b)
def opening(x, z0, w, h, y=0., bright=1.6, yaw=0.):
    """Stand-in window (z0 > 0) or doorway: a pale or dark panel in a wooden frame on the wall face."""
    m = bpy.data.materials.new("SceneSky"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.03, .03, .035, 1); p.inputs["Emission Color"].default_value = (1., .80, .58, 1); p.inputs["Emission Strength"].default_value = bright
    M = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(yaw), 4, "Z"); me = bpy.data.meshes.new("SceneOpening"); me.from_pydata([(-w / 2, -.004, z0), (w / 2, -.004, z0), (w / 2, -.004, z0 + h), (-w / 2, -.004, z0 + h)], [], [(0, 1, 2, 3)]); me.materials.append(m); o = bpy.data.objects.new("SceneOpening", me); o.matrix_world = M; bpy.context.scene.collection.objects.link(o)
    b = PBuf(); k = .07; [beam(b, (s * (w / 2 + k / 2), -.012, z0 - (k if z0 else 0)), (s * (w / 2 + k / 2), -.012, z0 + h + k), k, .024, CREAM, 60 + s, up=-Y) for s in (-1, 1)]; [beam(b, (-w / 2, -.012, z), (w / 2, -.012, z), k, .024, CREAM, 63, up=-Y) for z in ([z0 - k / 2] if z0 else []) + [z0 + h + k / 2]]
    if z0: beam(b, (0, -.010, z0), (0, -.010, z0 + h), .035, .020, CREAM, 66, up=-Y); beam(b, (-w / 2, -.009, z0 + h * .62), (w / 2, -.009, z0 + h * .62), .030, .018, CREAM, 67, up=-Y)
    o = bpy.data.objects.new("SceneFrame", core.to_mesh("SceneFrame", b, f"{HERE}/textures")); o.matrix_world = M; bpy.context.scene.collection.objects.link(o)
def pair(desc, child, cname, at, yaw=0., turn=0.):
    """A piece with its companion on the connection point `cname`."""
    put(desc, at, yaw); p = conn(desc, cname); a = math.radians(yaw); put(child, (at[0] + p[0] * math.cos(a) - p[1] * math.sin(a), at[1] + p[0] * math.sin(a) + p[1] * math.cos(a), at[2] + p[2]), yaw + turn)
def room(w, d, h=2.75, planks=True, sun=.66):
    start(samples=56); dim(sun); boards_floor(0, w, -d, 0) if planks else paving(0, w, -d, 0); wall(0, w, 0, h); side_wall(0, -d, 0, h, 1); side_wall(w, -d, 0, h, -1)
EYE = ((3.4, -6.6, 1.65), (3.4, -.9, 1.0), 20)

def lesson():
    """V4: a class room in the middle of a lesson; the board is on the back wall."""
    room(7.2, 6.2); put("WallBoard_LessonAndChart", (2.75, 0, .85)); put("SortingCubby_BookTrolley", (5.75, 0, 0)); put("MarkingDesk_SideReturn", (5.35, -2.45, 0), 180); put("FacingDesks_SharedTrough", (1.45, -2.55, 0)); put("FacingDesks_SharedTrough", (3.35, -3.55, 0), 90); put("ChairPair_JacketAndBooks", (1.35, -4.35, 0), 12); put("RouteGlobe_PinsAndThread", (5.55, -2.62, .7605), 160)
    soft((3.6, -6.0, 2.6), (3.4, -1, .9), 220, 2.8); shot("lesson", (3.6, -7.1, 1.75), (3.5, -.9, .95), 20)
def cloakroom():
    """V4 to V6: hall of a school with three ways to hang up coats."""
    room(7.4, 4.6); put("PictureHookRail_SixPlaces", (1.15, 0, 1.05)); put("OddPegBoard_NewThird", (3.35, 0, 1.40)); put("WetDayRack_DripTray", (5.80, -.75, 0)); put("MendedBench_OddHinges", (3.35, -.55, 0)); put("PatchworkBoard_ThreeWoods", (0, -2.1, .90), 90); soft((3.7, -4.5, 2.5), (3.7, -.6, 1.), 150, 2.4); shot("cloakroom", (3.7, -5.0, 1.6), (3.7, -.6, 1.12), 22)
def head_office():
    """V5: a well-kept school: office and class room in one picture."""
    room(7.4, 6.0); put("RollTopDesk_HalfOpen", (1.30, -.41, 0)); put("FloorGlobe_BrassMeridian", (2.75, -.75, 0)); put("SteppedCubby_BrassLabels", (4.35, 0, 0)); put("ClothLoopBoard_CrankStand", (6.05, -1.05, 0), -25); [put("PedestalDesk_SwingSeat", (x, -3.0, 0)) for x in (3.1, 4.35, 5.6)]; put("BentHoopChair_KnittedPad", (1.62, -1.45, 0), 160); soft((3.7, -5.8, 2.6), (3.6, -1, .9), 210, 2.8); shot("head_office", (3.6, -6.3, 1.75), (3.7, -.9, .88), 22)
def yard():
    """V4 and V5: school yard with bell post, notice board and bench."""
    start(samples=56); bank(-9, 14, -12, 9, lambda x, y: -.012 + .008 * np.sin(1.3 * x) * np.cos(1.1 * y)); wall(-4, 10, 3.0, 3.4); opening(1.2, 0, 1.2, 2.2, 3.0, .4); opening(3.6, 1.0, 1.1, 1.3, 3.0, .5); opening(-1.6, 1.0, 1.1, 1.3, 3.0, .5); put("BellHouse_OnIronPost", (-.4, -.2, 0)); put("RoofedNoticeBoard_TwoPosts", (2.9, .9, 0), 6); put("BackrestBench_IronCross", (5.75, 1.6, 0), -8)
    shot("yard", (2.4, -6.2, 1.70), (2.4, 1.0, 1.55), 24, (1.25, -.6, 0))
def turret():
    """V5: the bell turret on a stand-in roof with the slope 3:4, ridge along X; z = 0 is the top of the ridge."""
    start(samples=56); b = PBuf(); [sheet(b, A([[(x, sg * y, -.75 * y) for y in np.linspace(0, 3.2, 9)[::sg]] for x in np.linspace(-3.4, 3.4, 18)]), SLATER, 5 + sg, .05) for sg in (-1, 1)]; link("SceneRoof", b)
    put("BellTurret_CopperDome", (0, 0, 0)); shot("turret", (2.9, -5.6, .9), (0, 0, .55), 34)
def clinic():
    """V4: a town clinic on a working day."""
    room(8.2, 5.6, 2.9); put("AdmissionCounter_QueueRail", (1.75, -2.9, 0), 90); put("DispensingCabinet_FlapDown", (2.05, 0, .55)); put("WashStand_TankAndTowels", (3.65, -.30, 0)); put("WallArmCurtain_HalfDrawn", (5.05, 0, 0)); put("MadeCot_TrolleyAndStool", (6.95, -.85, 0)); bench(3.0, 4.4, -2.75, .76, .6); put("DoseTray_FourCups", (3.65, -2.75, .76)); soft((4.1, -5.4, 2.6), (4.1, -1, .9), 210, 2.8); shot("clinic", (4.1, -6.6, 1.75), (4.2, -1.0, .95), 19)
def treatment():
    """V5: a treatment room and the reception of a well-kept clinic."""
    room(8.4, 6.0, 2.9); put("RoundCounter_CreamTiles", (1.75, -2.2, 0)); put("PedalBasin_CopperPipes", (3.85, 0, 0)); put("MirrorCabinet_GlassShelf", (3.85, 0, 1.52)); put("LeatherCouch_HeadRoll", (6.55, -.70, 0)); put("HalfRoundScreen_BrassRail", (6.2, -3.05, 0), 25); bench(4.55, 5.25, -.35, .76, .55); put("BottleRack_EightHoles", (4.85, -.36, .76)); soft((4.2, -5.8, 2.6), (4.2, -1, .9), 230, 2.8); shot("treatment", (4.2, -7.0, 1.75), (4.2, -1.0, .95), 19)
def library():
    """V4 and V5: public library with round table, chart table and lectern."""
    room(9.0, 6.6, 3.1); put("RotundaTable_BookcaseCentre", (2.25, -2.6, 0)); lights("RotundaTable_BookcaseCentre", (2.25, -2.6, 0), 4); put("ChartTable_DrawerOpen", (5.65, -3.3, 0)); put("TownBoard_FourColumns", (5.75, 0, .85)); put("ColumnLectern_BrassRail", (7.85, -1.6, 0), 180); put("WingLectern_NotesAndWater", (.95, -.75, 0), 180); put("BenchTrolley_SixFolded", (3.25, -.55, 0)); soft((4.5, -6.4, 2.8), (4.5, -1, .9), 260, 3.0); shot("library", (4.5, -7.8, 1.85), (4.5, -1.0, 1.0), 19)
def village_school():
    """V6: an old village school kept going by repair."""
    room(7.4, 6.2); put("PatchedBoard_ThreeSlates", (2.15, 0, .95)); put("CrateCubby_Bolted", (4.55, 0, 0)); put("HighDesk_MendedLid", (6.55, -1.75, 0), 150); put("PlankDesk_NewSeatBoard", (1.55, -3.15, 0)); put("PlankDesk_NewSeatBoard", (4.0, -3.35, 0), 4); put("LadderChair_StrapSeat", (5.65, -3.6, 0), -35); put("SplitGlobe_LeatherSeam", (4.95, -.17, .842)); soft((3.7, -6.0, 2.6), (3.6, -1, .9), 220, 2.8); shot("village_school", (3.7, -7.1, 1.75), (3.7, -.9, .95), 20)
def bell_wall():
    """V6: the mended bell bracket on a yard wall, post foot 2.0 m above the ground."""
    start(samples=56); bank(-8, 10, -11, 7, lambda x, y: -.012 + .008 * np.sin(1.3 * x) * np.cos(1.1 * y)); wall(-4, 6, 1.2, 4.0); opening(2.6, 0, 1.2, 2.2, 1.2, .4); put("BellBracket_SplicedBeam", (.4, 1.2, 2.0)); put("PatchworkBoard_ThreeWoods", (-1.7, 1.2, .90)); shot("bell_wall", (2.9, -4.2, 1.70), (.35, .9, 1.85), 26, (1.2, .1, 0))
def village_clinic():
    """V6: a village clinic made from what was there."""
    room(8.2, 5.8, 2.9); put("JoinedCounter_ThreeDoors", (1.95, -2.75, 0)); put("WillowCase_OddStoppers", (2.55, -2.72, 1.0205)); put("TwoPartCabinet_BoardedDoor", (1.35, 0, 0)); put("PatchedTrough_CordBoundPipe", (3.45, 0, 0)); put("TrestleCot_TwoLacings", (6.55, -.75, 0)); put("RopeCurtain_LetDownCloth", (6.15, -2.35, 0), 12); soft((4.1, -5.6, 2.6), (4.1, -1, .9), 220, 2.8); shot("village_clinic", (4.1, -6.8, 1.75), (4.1, -1.0, .95), 19)
def village_hall():
    """V6: reading corner of an old hall."""
    room(7.4, 5.8); put("LibraryDesk_BootedLegs", (2.35, -2.0, 0)); lights("LibraryDesk_BootedLegs", (2.35, -2.0, 0), 6); put("OldLectern_NewSlope", (5.75, -1.3, 0), 180); [put("MendedBench_OddHinges", (x, y, 0), a) for x, y, a in ((2.2, -3.1, 0), (5.0, -3.4, 4))]; put("PatchworkBoard_ThreeWoods", (4.1, 0, .9)); soft((3.7, -5.6, 2.6), (3.6, -1, .9), 200, 2.8); shot("village_hall", (3.7, -6.7, 1.70), (3.7, -1.0, .95), 20)
def small_pieces():
    """The nine table pieces on two benches."""
    room(4.6, 3.0); bench(.25, 4.35, -.62, .76, .72); [put(n, (x, y, .7605), a) for n, x, y, a in (("SlateBox_FiveSlates", .75, -.62, 10), ("CopyPlace_HalfFilledSheet", 1.55, -.66, -4), ("BrassInkstand_GlassWells", 2.10, -.62, 8), ("BeadSlate_BrassCorners", 2.62, -.56, -8), ("MendedInkpot_BoundQuill", 3.12, -.55, 6), ("SewnSlate_BranchFrame", 3.60, -.62, -6), ("SplitGlobe_LeatherSeam", 4.08, -.60, 0))]; soft((2.3, -2.9, 2.2), (2.3, -.6, .8), 90, 1.8); shot("small_pieces", (2.3, -3.05, 1.55), (2.3, -.6, .93), 22)
SCENES = [lesson, cloakroom, head_office, yard, turret, clinic, treatment, library, village_school, bell_wall, village_clinic, village_hall, small_pieces]
for f in SCENES:
    if not PICK or f.__name__ in PICK: f()
