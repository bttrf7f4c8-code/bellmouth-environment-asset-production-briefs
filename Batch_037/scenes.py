#!/usr/bin/env python3
"""Assembly pictures of Batch_037.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_037.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from civ_base import *
from kit_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_037.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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

def ceiling(x0, x1, y0, y1, z):
    """Stand-in roof beams along Y."""
    b = PBuf(); [beam(b, (x, y0, z + .09), (x, y1, z + .09), .14, .18, TIMBER, 300 + i, r=.008, step=(.5, .08, .08), amp=.002) for i, x in enumerate(np.arange(x0 + .5, x1, 1.1))]; link("SceneBeams", b)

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
def slab_ceiling(x0, x1, y0, y1, z):
    """Stand-in flat ceiling."""
    m = bpy.data.materials.get("ScenePlaster"); me = bpy.data.meshes.new("SceneCeiling"); me.from_pydata([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [], [(0, 3, 2, 1)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneCeiling", me))
def borrow(batch, full):
    """One mesh of an earlier batch, for company only. Needs source/<batch>.blend of that batch."""
    key = full.split("_", 1)[1]
    if key in ME: return True
    f = f"{HERE}/../{batch}/source/{batch}.blend"
    if not os.path.exists(f): return False
    with bpy.data.libraries.load(f, link=False) as (src, dst): dst.objects = [n for n in src.objects if n == full]
    for o in dst.objects: ME[key] = o.data; bpy.data.objects.remove(o)
    for im in bpy.data.images:
        q = os.path.join(TEX, os.path.basename(im.filepath.replace("\\", "/")))
        if im.filepath and os.path.exists(q): im.filepath = q
    return key in ME
def chairs(spots, key="ORRA-0342_ClassroomChair", batch="Batch_013"):
    """Chairs of an earlier batch: (x, y, yaw)."""
    if borrow(batch, key): [put(key.split("_", 1)[1], (x, y, 0), yaw) for x, y, yaw in spots]

def classroom():
    """Upper class: sliding boards, demonstration desk, two rows of bench desks, floor globe, slate trolley."""
    start(samples=56); dim(.72); boards_floor(-4.2, 4.2, -7.2, 0); wall(-4.2, 4.2, 0, 3.8); side_wall(-4.2, -7.2, 0, 3.8, 1); ceiling(-4.2, 4.2, -7.2, 0, 3.55); put("SlidingBoards_IronFrame", (-.75, -.52, 0)); put("DemonstrationDesk_WaveTrough", (-.55, -1.95, 0)); put("BenchDesk_FivePlaces", (-1.75, -4.15, 0)); put("BenchDesk_FivePlaces", (1.25, -4.15, 0)); put("FloorGlobe_SunLamp", (2.65, -1.15, 0), -14); lights("FloorGlobe_SunLamp", (2.65, -1.15, 0), 18, -14); put("SlateTrolley_ClassSet", (-3.55, -1.55, 0), 78)
    soft((3.9, -5.6, 3.1), (-.8, -2.2, 1.), 330, 3.4); shot("classroom", (2.65, -7.9, 2.05), (-.40, -1.5, 1.18), 24, None)
def smallclass():
    """Village school in one room: double board, four pupil desks, book pockets, writing cabinet, coat tree, stacked chairs."""
    start(samples=56); dim(.75); boards_floor(-3.0, 3.0, -5.2, 0); wall(-3.0, 3.0, 0, 3.0); side_wall(-3.0, -5.2, 0, 3.0, 1); put("FoldingBoard_TwoLeaves", (-.15, 0, .98)); [put("PupilDesk_TipSeat", (x, y, 0)) for x in (-.62, .42) for y in (-1.75, -2.95)]; put("DropFrontBureau_Open", (2.05, -.30, 0)); put("BookPockets_WallCloth", (-1.85, 0, .72)); put("HandBell_WallBoard", (1.20, 0, 1.30)); put("CoatTree_NinePegs", (-2.55, -.95, 0)); put("StackedChairs_Four", (-2.62, -2.05, 0), 90)
    soft((2.7, -4.6, 2.5), (-.5, -1.4, .9), 170, 3.); shot("smallclass", (1.85, -5.7, 1.72), (-.15, -.7, .98), 24, None)
def cloakroom():
    """Entrance hall: coat stand, notice wall, slate trolley on its way to class."""
    start(samples=56); dim(.75); paving(-3.8, 3.8, -5.4, 0); wall(-3.8, 3.8, 0, 3.5); side_wall(-3.8, -5.4, 0, 3.5, 1); put("HallCoatStand_TwoSides", (-1.75, -1.55, 0), 6); put("NoticeWall_ThreeBays", (1.95, -1.05, 0), -8); lights("NoticeWall_ThreeBays", (1.95, -1.05, 0), 7, -8, ("light 1", "light 3", "light 5")); put("SlateTrolley_ClassSet", (.35, -2.65, 0), 24)
    soft((3.4, -4.9, 2.9), (-.6, -1.4, 1.), 210, 3.); shot("cloakroom", (1.35, -6.4, 1.72), (.0, -.8, 1.15), 25, None)
def schoolyard():
    """School yard: the bell between its two horns, the notice case beside the door."""
    start(samples=48); paving(-4.6, 4.6, -6.0, 1.5, z=-.012); wall_gap(-4.6, 4.6, 3.6, .95, 2.15, 2.35); put("NoticeCase_GlassDoor", (.25, 0, 1.05)); put("YardBell_TwoHorns", (-1.55, -1.85, 0), 10)
    shot("schoolyard", (1.65, -7.0, 1.70), (-.35, -.8, 1.32), 27, (2.75, -1.35, 0))
def reception():
    """Clinic: counter with two places, medicine cabinet on the wall behind it, stand with jars on a side table."""
    start(samples=56); dim(.72); paving(-3.8, 3.8, -5.4, 0); wall(-3.8, 3.8, 0, 3.4); side_wall(-3.8, -5.4, 0, 3.4, 1); put("ReceptionCounter_TwoPlaces", (-1.15, -2.05, 0)); lights("ReceptionCounter_TwoPlaces", (-1.15, -2.05, 0), 9); put("DispensaryCabinet_ThreeBays", (-1.35, 0, 1.42)); bench(1.45, 3.15, -.42, .86, .66); put("DrugJars_SteppedStand", (2.30, -.42, .86)); put("FirstAidBox_LeafDoor", (.85, 0, 1.45))
    soft((3.4, -4.9, 2.7), (-.6, -1.2, 1.1), 200, 3.); shot("reception", (1.75, -6.2, 1.74), (.05, -.9, 1.15), 25, None)
def ward():
    """Treatment room: curtain place with the examination table, wash trough for three."""
    start(samples=56); dim(.72); paving(-3.8, 3.8, -5.6, 0); wall(-3.8, 3.8, 0, 2.62); side_wall(-3.8, -5.6, 0, 2.62, 1); slab_ceiling(-3.8, 3.8, -5.6, 0, 2.60); put("CurtainCubicle_CeilingRail", (-1.55, 0, 0)); put("ExaminationTable_HandWheel", (.10, -2.30, 0), -24); put("WashTrough_ThreePlaces", (2.05, 0, 0))
    soft((3.2, -5.0, 2.2), (-.8, -1., .9), 230, 2.6); shot("ward", (1.70, -6.3, 1.85), (.05, -.6, .98), 25, None)
def smallclinic():
    """Village healer's room: corner basin, folding couch and screen, standing desk, first-aid cupboard, healer's case."""
    start(samples=56); dim(.75); boards_floor(-2.8, 2.8, -4.6, 0); wall(-2.8, 2.8, 0, 2.9); side_wall(-2.8, -4.6, 0, 2.9, 1); put("CornerBasin_CopperTank", (-2.8, 0, 0)); put("FoldingCouch_CanvasLaced", (-.55, -1.55, 0)); put("FoldingScreen_ThreeLeaves", (-.75, -.72, 0)); put("StandingDesk_Register", (2.05, -.30, 0)); put("FirstAidBox_LeafDoor", (.95, 0, 1.40)); bench(1.05, 2.15, -2.20, .74, .55); put("HealersCase_FiveBottles", (1.45, -2.20, .74), -10)
    soft((2.5, -4.1, 2.4), (-.5, -1.2, .8), 150, 2.8); shot("smallclinic", (1.35, -5.4, 1.70), (-.20, -.7, .92), 25, None)
def meeting():
    """Community hall: platform with the speaker's desk, rows of tip-up seats, folding stools at the end of the rows."""
    start(samples=56); dim(.70); boards_floor(-4.4, 4.4, -7.4, 0); wall(-4.4, 4.4, 0, 4.0); side_wall(-4.4, -7.4, 0, 4.0, 1); ceiling(-4.4, 4.4, -7.4, 0, 3.75); put("SpeakersPlatform_Railing", (-.35, -1.75, 0)); lights("SpeakersPlatform_Railing", (-.35, -1.75, 0), 9); [put("TipSeatRow_Four", (x, y, 0), 180) for x in (-1.75, 1.05) for y in (-3.75, -4.80)]; [put("HallStool_Slatted", (2.62, y, 0), a) for y, a in ((-3.78, 6), (-4.84, -9))]; put("NoticeWall_ThreeBays", (-3.72, -3.0, 0), 90); [put("HallStool_Folded", (x, -.10, 0), 0, -4) for x in (2.6, 3.0, 3.4)]
    soft((4.0, -6.2, 3.3), (-.8, -2.0, 1.), 340, 3.6); shot("meeting", (2.75, -7.9, 2.15), (-.45, -1.6, 1.10), 24, None)
def library():
    """Reading room: long table with four lamps, book island, two reading places on the wall. The chairs belong to Batch_013."""
    start(samples=56); dim(.62); boards_floor(-4.2, 4.2, -6.6, 0); wall(-4.2, 4.2, 0, 3.6); side_wall(-4.2, -6.6, 0, 3.6, 1); ceiling(-4.2, 4.2, -6.6, 0, 3.35); put("ReadingTable_EightPlaces", (1.25, -2.95, 0)); lights("ReadingTable_EightPlaces", (1.25, -2.95, 0), 8); put("BookIsland_EndSeats", (-2.35, -2.75, 0), 90); [put("ReadingCarrel_SideScreens", (x, -.36, 0)) for x in (.75, 1.72)]; lights("ReadingCarrel_SideScreens", (.75, -.36, 0), 4); lights("ReadingCarrel_SideScreens", (1.72, -.36, 0), 4)
    chairs([(1.25 + x, -2.95 - .74, 180 + a) for x, a in ((-1.1, 5), (-.36, -4), (.38, 12), (1.1, -3))] + [(1.25 + x, -2.95 + .74, a) for x, a in ((-1.1, -6), (.36, 4), (1.1, 0))] + [(1.72, -1.02, 172)])
    soft((3.8, -6.0, 2.9), (-.8, -2.4, 1.), 190, 3.2); shot("library", (1.05, -7.5, 1.90), (-.10, -1.7, .98), 24, None)
def desk_things():
    """Small things on a stand-in table: lectern, writing box, travelling globe, slate book, ink for the class."""
    start(samples=64); dim(.85); boards_floor(-1.6, 1.6, -2.2, 0); wall(-1.6, 1.6, 0, 2.2); bench(-1.20, 1.20, -.46, .76, .78); put("TableLectern_LampArm", (-.82, -.38, .76), 14); lights("TableLectern_LampArm", (-.82, -.38, .76), 2.5, 14); put("InkTray_TwentyFourWells", (.62, -.30, .76), -4); put("CaseGlobe_ReadingGlass", (-.28, -.34, .76), 8); put("WritingBox_LeatherSlope", (.02, -.64, .76), -8); put("SlateBook_TwoLeaves", (.52, -.68, .76), 12)
    soft((1.5, -2.6, 2.1), (0, -.4, .9), 45, 1.6); shot("desk_things", (.42, -2.35, 1.52), (-.08, -.40, .90), 34, None)
if __name__ == "__main__":
    for f in (classroom, smallclass, cloakroom, schoolyard, reception, ward, smallclinic, meeting, library, desk_things):
        if not PICK or f.__name__ in PICK: f()
