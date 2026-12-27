#!/usr/bin/env python3
"""Assembly pictures of Batch_058.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_058.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Floors, plain walls,
windows and benches are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from hv_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_058.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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
    """Stand-in house wall, face at y, with a skirting board."""
    m = bpy.data.materials.new("ScenePlaster"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.56, .47, .36, 1); p.inputs["Roughness"].default_value = .9; me = bpy.data.meshes.new("SceneWallFace"); me.from_pydata([(x0, y, 0), (x1, y, 0), (x1, y, h), (x0, y, h), (x0, y + t, 0), (x1, y + t, 0), (x1, y + t, h), (x0, y + t, h)], [], [(0, 1, 2, 3), (3, 2, 6, 7), (4, 7, 6, 5), (0, 3, 7, 4), (1, 5, 6, 2)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneWallFace", me))
    b = PBuf(); beam(b, (x0, y - .011, .065), (x1, y - .011, .065), .022, .13, CREAM, 11, up=Z); link("SceneWall%g" % x0, b)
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
EYE = ((3.1, -6.1, 1.62), (3.1, -.8, 1.0), 21)

def soft_bedroom():
    """V4: a sheltered bedroom with the box bed."""
    room(6.2, 5.4); pair("BoxBed_SageCurtain", "BoxBed_Bedding", "bedding", (1.10, 0, 0)); put("HalfMoonRug_DeepPile", (1.10, -1.06, 0)); put("BowChest_LinenRunner", (2.95, -.30, 0)); opening(4.85, .95, 1.10, 1.25); put("LayeredCurtain_ScallopedSwag", (4.85, 0, 0)); put("CurtainWardrobe_ArchedTop", (5.88, -1.75, 0), -90); put("RoundTable_ClothToFloor", (3.75, -2.45, 0)); put("PosyBowl_SoftFlowers", (3.70, -2.42, .722)); put("PaddedChair_BalloonBack", (2.98, -2.65, 0), 76); put("Hassock_PlaitedWool", (4.62, -2.95, 0), 20)
    put("QuiltStand_ThreeThrows", (.34, -2.35, 0), 90); put("PegRail_PaddedHangers", (0, -2.35, 1.72), 90); put("LinedHamper_PaddedLid", (5.75, -3.05, 0), -90); soft((3.4, -5.6, 2.4), (3, -1, .9), 150, 2.6); lamp((1.10, -.40, 1.72), 4, .05); shot("soft_bedroom", *EYE)
def soft_parlour():
    """V4: bed, book corner and bay seat of a sheltered house."""
    room(6.4, 5.4); pair("PaddedBed_RoundHead", "PaddedBed_Bedding", "bedding", (1.10, -1.02, 0)); put("WovenView_LinenMount", (0, -1.02, 1.66), 90); pair("CurtainedBookcase_LatticeDoors", "CurtainedBookcase_Door", "door hinge", (3.05, 0, 0), 0, 0); seat(4.02, 5.72, -.52, 0, .42); opening(4.87, .62, 1.12, 1.35); put("BayCushion_TwoBolsters", (4.87, -.50, .42)); opening(6.4, 0, 1.10, 2.20, y=-3.5, bright=.05, yaw=-90); put("QuiltedDoorCurtain_SwingArm", (6.4, -3.5, 0), -90)
    put("ClothScreen_ArchedLeaves", (5.55, -2.25, 0), -62); put("FoldedMat_PillowTied", (3.55, -2.75, 0), 24); put("Hassock_PlaitedWool", (2.70, -2.95, 0)); soft((3.4, -5.6, 2.4), (3, -1, .9), 160, 2.6); shot("soft_parlour", (3.2, -6.1, 1.62), (3.2, -.8, .98), 21)
def morning():
    """V5: a bedroom in the morning."""
    room(6.4, 5.4); pair("SleptBed_BedsideRail", "SleptBed_Bedding", "bedding", (1.06, -.52, 0)); put("NightTable_LampAndBook", (.21, -1.42, 0), 90); lamp((.21, -1.42, .84), 3, .03); opening(1.70, 1.02, 1.00, 1.10); put("HalfDrawnCurtain_BentRod", (1.70, 0, 2.20)); pair("OpenWardrobe_ClothesHung", "OpenWardrobe_Door", "right door hinge", (3.60, -.31, 0), 0, -104); put("UsedChest_ThreeAjar", (5.30, -.27, 0)); put("LedgePictures_PostcardsTucked", (5.30, 0, 1.52)); put("LoadedHooks_CoatsAndUmbrella", (6.4, -1.85, 1.66), -90)
    put("FullHamper_LidLeaning", (5.80, -2.95, 0), -20); put("WornRug_CurledCorner", (3.05, -2.35, 0), 4); put("PushedChair_ApronOnBack", (3.95, -2.75, 0), 38); put("StepShelf_DailyBooks", (0, -2.95, 0), 90); soft((3.4, -5.6, 2.4), (3, -1, .9), 160, 2.6); shot("morning", (3.2, -6.1, 1.62), (3.2, -.8, .98), 21)
def guest_night():
    """V5: the shared bed, and a guest who slept on the floor."""
    room(6.4, 5.4); pair("SharedBed_BenchAtFoot", "SharedBed_Bedding", "bedding", (1.10, -1.02, 0)); put("DressingScreen_ClothesOver", (3.55, -.80, 0), 6); opening(5.35, 0, 1.12, 2.22, bright=.05); put("HookedDoorCloth_PaintedEdge", (5.35, 0, 0)); put("MatOnFloor_SleptIn", (4.05, -2.55, 0), 7); put("SaggedStool_PolishedRungs", (5.62, -2.35, 0), 25); put("BlanketPile_Rumpled", (.85, -2.35, 0), 80); soft((3.4, -5.6, 2.4), (3, -1, .9), 160, 2.6); lamp((3.2, -2.05, .30), 1.2, .02); shot("guest_night", (3.2, -6.1, 1.62), (3.2, -.8, .92), 21)
def old_room():
    """V6: a room in which everything has been mended."""
    room(6.4, 5.4); pair("SplicedBed_RopeLaced", "SplicedBed_Bedding", "bedding", (1.06, -.52, 0)); opening(1.60, 1.02, 1.00, 1.10); put("LetDownCurtain_BranchPole", (1.60, 0, 2.24)); pair("PlankWardrobe_OddDoor", "PlankWardrobe_Door", "odd_door", (3.45, -.30, 0), 0, -38); put("RopePullChest_NewDrawer", (5.20, -.29, 0)); put("OldView_MendedFrame", (5.20, 0, 1.62)); put("ProppedShelf_SisteredBoards", (6.4, -1.85, 0), -90); put("SplintedTable_KeyedTop", (3.85, -2.45, 0), 6); put("RivetedVase_SeedHeads", (3.98, -2.38, .736)); put("BracketedChair_NewBackLeg", (3.02, -2.60, 0), 82); put("RewovenStool_TwoCords", (4.75, -2.85, 0), 15)
    put("CanePatchedHamper_LeatherHinge", (.34, -2.55, 0), 90); put("OldPegBoard_MixedHooks", (0, -2.55, 1.62), 90); soft((3.4, -5.6, 2.4), (3, -1, .9), 160, 2.6); shot("old_room", (3.2, -6.1, 1.62), (3.2, -.8, .98), 21)
def old_loft():
    """V6: a second old room with the wide bed, the sail curtain and the mended rug."""
    room(6.4, 5.4); pair("FourBoardBed_IronCorners", "FourBoardBed_Bedding", "bedding", (1.08, -.95, 0)); opening(3.35, 0, 1.10, 2.20, bright=.05); put("SailclothDoor_Rehung", (3.35, 0, 0)); put("PatchedScreen_SailclothLeaf", (5.15, -.85, 0), -8); put("PatchedRug_NewBinding", (3.55, -2.05, 0), -4); put("PatchedMat_CordBound", (2.75, -3.45, 0), 5); seat(5.86, 6.4, -3.3, -1.9, .42); put("PiecedCushion_LeatherEnds", (6.13, -2.60, .42), -90); put("DarnedBlankets_PatchedFold", (.52, -2.45, 0), 90); soft((3.4, -5.6, 2.4), (3, -1, .9), 160, 2.6); shot("old_loft", (3.2, -6.9, 1.80), (3.2, -1.2, .62), 22)
def small_pieces():
    """The small pieces of all three groups on one long bench."""
    start(samples=56); wall(-3, 3, .55, 2.6); boards_floor(-3, 3, -3, .55); bench(-1.95, 1.95, 0, .62, 1.05); [put(d, (x, y, .62), a) for d, x, y, a in (("PillowPair_Frilled", -1.48, .16, 8), ("DentedPillow_SlippedCase", -.62, .20, -6), ("TickingPillow_SquarePatch", .20, .20, 10), ("DarnedBlankets_PatchedFold", 1.38, .16, -6), ("PosyBowl_SoftFlowers", .72, -.06, 0), ("RivetedVase_SeedHeads", .78, .33, 0), ("JugVase_FallenPetals", -1.05, -.26, 0), ("SatInCushion_TwoHollows", .06, -.26, 0))]; put("LedgePictures_PostcardsTucked", (-.6, .55, 1.42)); put("WovenView_LinenMount", (.42, .55, 1.62)); put("OldView_MendedFrame", (1.45, .55, 1.62)); soft((2.4, -2.4, 2.4), (0, 0, .8), 70, 1.6); shot("small_pieces", (-.30, -3.0, 1.72), (0, 0, .95), 30)

if __name__ == "__main__":
    for f in (soft_bedroom, soft_parlour, morning, guest_night, old_room, old_loft, small_pieces):
        if not PICK or f.__name__ in PICK: f()
