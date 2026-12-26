#!/usr/bin/env python3
"""Assembly pictures of Batch_035.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_035.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from civ_base import *
from kit_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_035.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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

def bed(desc, bedding, at, yaw=0., points=("bedding",)):
    """A bed with its bedding on the connection points of the manifest."""
    put(desc, at, yaw); a = math.radians(yaw)
    for p in points: q = conn(desc, p); put(bedding, (at[0] + q[0] * math.cos(a) - q[1] * math.sin(a), at[1] + q[0] * math.sin(a) + q[1] * math.cos(a), at[2] + q[2]), yaw)

def bedroom():
    """Small bedroom: captain's bed along the wall, corner wardrobe, tall chest, half-round table."""
    start(samples=56); dim(.75); boards_floor(-2.7, 2.3, -4.2, 0); wall(-2.7, 2.3, 0, 2.7); side_wall(-2.7, -4.2, 0, 2.7, 1); bed("CaptainBed_ThreeDrawers", "CaptainBed_Bedding", (.12, -.48, 0)); put("CornerWardrobe_LouvredDoor", (-2.7, 0, 0)); put("TallChest_SixDrawers", (1.65, -.215, 0)); put("HangingShelf_CurvedSides", (.15, 0, 1.32)); put("SmallPictures_GroupOfFour", (1.62, 0, 1.78)); put("RoundRug_BraidedCoil", (.0, -1.85, 0), 20); put("SpindleChair_ThreeLegs", (1.45, -1.35, 0), -28); put("RoundSeatPad_TieOn", (1.45, -1.35, .446), -28); put("BlanketLadder_TwoThrows", (-2.70, -1.55, 0), 90); put("NeckRoll_TiedEnds", (.55, -.50, .36 + .155), 78)
    soft((2.2, -3.6, 2.3), (-.4, -.6, .8), 110); shot("bedroom", (1.75, -4.75, 1.58), (-.42, -.4, .98), 25, None)
def loft():
    """Loft bed with a wash and dressing corner under it."""
    start(samples=56); dim(.75); boards_floor(-2.3, 3.0, -4.6, 0); wall(-2.3, 3.0, 0, 3.05); side_wall(-2.3, -4.6, 0, 3.05, 1); bed("LoftBed_Ladder", "LoftBed_Bedding", (-1.20, -.79, 0)); put("WallTable_FoldingLeaf", (.75, 0, 0)); put("FoldingStool_LeatherStraps", (.70, -.80, 0), 12); put("WallVase_DriedTeasels", (.75, 0, 1.36)); put("HookBoard_HatAndBag", (1.75, 0, 1.72)); put("WallSack_IronHoop", (2.55, 0, .98)); put("UprightMat_ShoulderStrap", (-1.95, -.32, 0), 30); put("MatRack_FiveRolls", (-1.35, -.45, 0)); put("ReedScreen_TwoLeaves", (1.95, -1.55, 0), -20)
    soft((2.8, -4.0, 2.5), (-.6, -.6, 1.), 120); shot("loft", (1.25, -5.1, 1.62), (-.05, -.3, 1.28), 24, None)
def family():
    """Family room: library wall with ladder, sofa table, rocking chair, floor cushions, shell rug."""
    start(samples=56); dim(.75); boards_floor(-3.6, 3.6, -5.4, 0); wall(-3.6, 3.6, 0, 3.0); side_wall(-3.6, -5.4, 0, 3.0, 1); put("LibraryWall_ThreeBays", (-1.95, 0, 0)); q = conn("LibraryWall_ThreeBays", "ladder rail left end"); put("LibraryWall_RollingLadder", (-1.95 + .30, q[1], 0)); put("WideCurtain_Pelmet", (1.35, 0, 0)); window(1.35, 1.44, .85, 2.36); put("HallRug_ShellPattern", (-.3, -2.35, 0)); put("RockingChair_LadderBack", (-1.35, -1.75, .017), 38); put("FloorCushions_PileOfThree", (.95, -2.35, .017), 20); put("LongSideTable_LowerShelf", (1.35, -.26, 0)); put("RushBench_TwoSeats", (-.35, -3.05, .017), 8); put("FloorJar_Branches", (3.15, -.42, 0), 40); put("BlanketCrate_TwoStacks", (2.85, -1.70, 0), -80)
    soft((3.3, -4.8, 2.6), (-.6, -.8, 1.), 190, 3.); shot("family", (1.75, -6.0, 1.66), (-.25, -.6, 1.08), 24, None)
def parents():
    """Family bedroom: curtained bed, three-bay wardrobe with its door open, low chest, painted screen."""
    start(samples=56); dim(.75); boards_floor(-3.6, 3.7, -5.2, 0); wall(-3.6, 3.7, 0, 3.0); side_wall(-3.6, -5.2, 0, 3.0, 1); bed("FamilyBed_CurtainPosts", "FamilyBed_Bedding", (-2.42, -1.75, 0)); put("FamilyWardrobe_ThreeBays", (.55, -.305, 0)); q = conn("FamilyWardrobe_ThreeBays", "right door hinge"); put("FamilyWardrobe_Door", (.55 + q[0], -.305 + q[1], q[2]), 98); put("LowChest_NineDrawers", (2.75, -.245, 0)); put("FiveLeafScreen_PaintedMarsh", (2.35, -2.45, 0), -62); put("RoundRug_BraidedCoil", (-.35, -2.25, 0)); put("FloorCushions_PileOfThree", (.55, -1.75, 0), 15)
    soft((3.4, -4.8, 2.6), (-.8, -.8, 1.), 190, 3.); shot("parents", (1.45, -5.9, 1.66), (-.35, -.6, 1.10), 24, None)
def hall():
    """Entrance hall: hall stand, picture in three panels, tied curtains in the doorway."""
    start(samples=56); dim(.75); paving(-3.6, 3.7, -4.6, 1.6); wall_gap(-3.6, 3.7, 3.0, 1.55, 2.95, 2.18); put("HallStand_BenchAndHooks", (-2.55, 0, 0)); put("Triptych_HarbourPanorama", (-.15, 0, 1.62)); put("LongSideTable_LowerShelf", (-.15, -.20, 0)); put("DoublePortiere_TiedBack", (2.25, 0, 0)); put("HamperTrolley_ThreeSacks", (.1, -2.0, 0), 24); put("FloorJar_Branches", (1.02, -.45, 0), 200)
    soft((3.4, -4.4, 2.6), (-.8, -.5, 1.), 170, 3.); shot("hall", (.95, -5.6, 1.66), (-.10, 0, 1.15), 24, (2.35, 1.0, 0))
def bunks():
    """Shared room: bunk bed, rack of mats, settle cushions on a plain bench, bead strips in the door."""
    start(samples=56); dim(.75); boards_floor(-3.0, 3.2, -4.6, 1.2); wall_gap(-3.0, 3.2, 2.8, 1.95, 2.75, 2.03); side_wall(-3.0, -4.6, 0, 2.8, 1); bed("BunkBed_TwoBerths", "BunkBed_Bedding", (-1.95, -.49, 0), 0., ("lower bedding", "upper bedding")); put("MatRack_FiveRolls", (-.39, -.30, 0)); put("BeadStrips_NarrowDoor", (2.35, 0, 0)); settle(1.03, -.02, 1.62); put("SettleCushions_SeatAndBack", (1.03, -.10, .42)); put("RoundRug_BraidedCoil", (-.6, -1.9, 0)); put("FloorCushions_PileOfThree", (1.45, -1.55, 0), 30); put("BlanketCrate_TwoStacks", (-2.45, -2.1, 0), 82)
    soft((2.9, -4.2, 2.4), (-.8, -.5, 1.), 150, 2.8); shot("bunks", (1.35, -5.3, 1.62), (-.28, -.3, 1.05), 24, None)
def window(x, w, z0, z1):
    """Stand-in window: a pale evening pane with bars, just in front of the wall face."""
    m = bpy.data.materials.new("SceneSky"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Emission Color"].default_value = (.95, .70, .45, 1); p.inputs["Emission Strength"].default_value = 1.1; me = bpy.data.meshes.new("SceneSky"); me.from_pydata([(x - w / 2, -.004, z0), (x + w / 2, -.004, z0), (x + w / 2, -.004, z1), (x - w / 2, -.004, z1)], [], [(0, 1, 2, 3)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneSky", me)); b = PBuf()
    for k in (-1, -.33, .33, 1): beam(b, (x + k * w / 2, -.015, z0), (x + k * w / 2, -.015, z1), .03, .045 if abs(k) < 1 else .07, GREEN, 5, up=X, **CK)
    for z in (z0, (z0 * 2 + z1) / 3, (z0 + z1 * 2) / 3, z1): beam(b, (x - w / 2, -.015, z), (x + w / 2, -.015, z), .03, .045 if z0 < z < z1 else .07, GREEN, 6, **CK)
    link("SceneWindow", b)
def wall_gap(x0, x1, h, d0, d1, dh):
    """Stand-in wall with one doorway from d0 to d1, dh high."""
    m = bpy.data.materials.get("ScenePlaster") or bpy.data.materials.new("ScenePlaster"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.56, .47, .36, 1); p.inputs["Roughness"].default_value = .9
    for i, (a, b_, z0, z1) in enumerate(((x0, d0, 0, h), (d1, x1, 0, h), (d0, d1, dh, h))): me = bpy.data.meshes.new("SceneW%d" % i); t = .30; me.from_pydata([(a, 0, z0), (b_, 0, z0), (b_, 0, z1), (a, 0, z1), (a, t, z0), (b_, t, z0), (b_, t, z1), (a, t, z1)], [], [(0, 1, 2, 3), (5, 4, 7, 6), (1, 5, 6, 2), (4, 0, 3, 7), (3, 2, 6, 7), (0, 4, 5, 1)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneW%d" % i, me))
    me = bpy.data.meshes.new("SceneBack"); me.from_pydata([(d0 - 1.5, 1.6, 0), (d1 + 1.5, 1.6, 0), (d1 + 1.5, 1.6, h), (d0 - 1.5, 1.6, h)], [], [(0, 1, 2, 3)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneBack", me)); lamp(((d0 + d1) / 2, .9, 1.9), 14, .15)
def settle(x, y, L):
    """Stand-in plain bench with a back."""
    b = PBuf(); top_boards(b, x - L / 2, x + L / 2, -.62, -.08, .42, .04, 3, 12); [beam(b, (x + s * (L / 2 - .05), yy, 0), (x + s * (L / 2 - .05), yy, .38 if yy < -.2 else 1.0), .06, .06, OILED, 13, up=X, **OK) for s in (-1, 1) for yy in (-.56, -.06)]; [beam(b, (x - L / 2 + .06, -.05 + .03 * k, .62 + .16 * k), (x + L / 2 - .06, -.05 + .03 * k, .62 + .16 * k), .022, .11, OILED, 14 + k, **OK) for k in range(3)]; link("SceneSettle", b)

if __name__ == "__main__":
    for f in (bedroom, loft, family, parents, hall, bunks):
        if not PICK or f.__name__ in PICK: f()
