#!/usr/bin/env python3
"""Assembly pictures of Batch_059.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_059.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Floors, plain walls,
windows and benches are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from ws_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_059.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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

def joiner():
    """V4: a joiner's shop at work, with the clearances of the notes."""
    room(6.8, 5.8); put("ShadowBoard_ThreeOut", (1.55, 0, .95)); put("BenchInUse_PlaningStop", (1.55, -1.50, 0)); put("ToolTrolley_FiveDrawers", (3.25, -.55, 0)); put("SlopedBins_SortingBoard", (4.35, 0, 0)); opening(5.75, .95, 1.1, 1.25); put("ClampBench_BoatRib", (5.15, -2.35, 0), 90); put("OffcutSling_RopeHandles", (.45, -2.6, 0), 60)
    put("FootClampSawbuck_LogInWork", (2.55, -3.70, 0), 20); soft((3.4, -5.7, 2.5), (3, -1, .9), 190, 2.6); shot("joiner", *EYE)
def pottery():
    """V4: a pottery with the climbing kiln behind it, in the open."""
    start(samples=56); bank(-9, 13, -11, 9, lambda x, y: -.012 + .010 * np.sin(1.3 * x) * np.cos(1.1 * y)); wall(-3.2, 9.5, 3.6, 3.1); put("StepKiln_TwoChambers", (5.6, .9, 0)); put("WareBoardRack_HalfFilled", (1.6, 3.10, 0)); put("IronWheel_ThrowingBowl", (1.2, -.55, 0), -25); put("BottleKiln_GlazeRuns", (-1.6, 1.4, 0)); lamp((3.05, .9, .45), 14, .08)
    shot("pottery", (2.6, -6.4, 1.75), (2.6, .8, 1.05), 22, (3.0, -2.2, 0))
def sailloft():
    """V4 and V5: a sail loft."""
    room(8.0, 6.2, 3.1); put("LowCuttingTable_PanelLaid", (2.55, -2.95, 0)); put("OpenBolt_OnHorse", (1.35, -.75, 0)); put("RollerFrame_PatchHalfSewn", (4.05, -.75, 0)); put("TornPanel_SaltLines", (6.55, -.60, 2.42)); put("NeedleTable_WaxAndCuts", (6.55, -2.75, 0), 90); put("MuddyRoll_FourLashings", (6.0, -4.95, 0), 8); soft((4, -6.1, 2.7), (4, -1, .9), 260, 3.0)
    lamp((2.6, -1.4, 2.6), 30, .1); shot("sailloft", (4.0, -7.6, 1.75), (4.0, -1.2, .95), 21)
def smithy():
    """V5: a repair shop after many years."""
    room(6.8, 5.6, planks=False, sun=.55); put("GreasyRail_SmithTools", (1.35, 0, 1.0)); put("AnvilTable_LegVise", (1.35, -1.55, 0)); put("GreasyHood_CopperPatch", (3.70, -.72, 2.05)); put("ScuffedLocker_DentedDoors", (5.55, 0, 0)); put("IronDrawers_OneMissing", (6.8, -2.0, 0), -90); put("CagedHandLamp_LongCable", (1.75, -1.55, 2.74)); put("BatteredBench_SawnEdge", (3.70, -.80, 0)); put("KickedOffcuts_BrokenCrate", (4.6, -3.2, 0), 15)
    lights("CagedHandLamp_LongCable", (1.75, -1.55, 2.74), 26); soft((3.4, -5.5, 2.4), (3, -1, .9), 150, 2.4); shot("smithy", *EYE)
def oldpottery():
    """V5 and V6: old pottery yard."""
    start(samples=56); bank(-9, 13, -11, 9, lambda x, y: -.012 + .010 * np.sin(1.1 * x) * np.cos(1.4 * y)); wall(-3.2, 9.5, 3.4, 3.1); put("BandedKiln_PatchedVault", (5.2, .7, 0)); put("PegLadderRack_NewPegs", (1.0, 2.95, 0)); put("TreadleWheel_NewFlywheel", (1.15, .10, 0), 12); put("ClayCakedRack_BoardSlipped", (3.0, 3.0, 0)); put("WiredFaggots_OnCradle", (7.4, .5, 0), 90); put("CoveredStack_SailAndStones", (-1.7, 1.1, 0), 78); lamp((5.2, .85, .30), 10, .06)
    shot("oldpottery", (2.8, -6.0, 1.75), (2.8, .8, 1.0), 22, (3.35, -1.6, 0))
def mended_shop():
    """V6: a workshop that has been kept going by repair."""
    room(6.8, 5.6); put("FiveBoardToolWall_LeatherLoops", (1.35, 0, .98)); put("KeyedBench_NewViseJaw", (1.35, -1.15, 0)); put("WallCabinet_NewBackAndDoor", (3.45, 0, 1.0)); put("ClampRackBench_LeatherPads", (5.30, -.55, 0)); put("MixedDrawers_JarRail", (0, -2.9, .92), 90); put("BoltedSawbuck_NewArm", (4.6, -3.0, 0), 16); put("SplintedLamp_ClothFlex", (2.10, -1.43, .86)); lights("SplintedLamp_ClothFlex", (2.10, -1.43, .86), 7)
    soft((3.4, -5.5, 2.4), (3, -1, .9), 170, 2.4); shot("mended_shop", *EYE)
def weavers():
    """V4 to V6: cloth trades in one room."""
    room(7.6, 5.6); put("RollerLoom_NewLowerBeam", (1.45, -.75, 0)); put("UprightLoom_HalfRug", (4.05, -.55, 0)); put("StoneLoom_WarpWeights", (6.35, -.08, 0)); put("SpoolBoard_CarvedPegs", (2.75, 0, 1.45)); put("RecoveredForm_CrateFoot", (.70, -2.9, 0), 30); put("FormAtWork_PinnedCoat", (6.55, -2.75, 0), -30); bench(2.9, 4.9, -3.35, .76, .7); put("SpoolTray_HandWinder", (3.45, -3.35, .76)); put("DentedTin_TangledSpools", (4.35, -3.30, .76), 15)
    soft((3.8, -5.5, 2.4), (3.6, -1, .9), 200, 2.6); shot("weavers", (3.8, -6.6, 1.70), (3.8, -.9, 1.0), 20)
SCENES = [joiner, pottery, sailloft, smithy, oldpottery, mended_shop, weavers]
for f in SCENES:
    if not PICK or f.__name__ in PICK: f()
