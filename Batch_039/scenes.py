#!/usr/bin/env python3
"""Assembly pictures of Batch_039.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_039.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from civ_base import *
from kit_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_039.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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

def quay():
    """Freight on the quay: machine crate, crates under a net, casks, tank in its cage."""
    start(samples=48); paving(-7.5, 7.5, -6.5, 4.5); put("MachineCrate_ChainSling", (-1.55, .35, 0), 8); put("CratePallet_RopeNet", (.95, -.75, 0), -10); put("CaskPyramid_SixOnDunnage", (3.15, 1.05, 0), -14); put("CageTank_BottomValve", (-3.95, -.55, 0), 12); put("BulkSack_FourLoops", (2.65, -1.35, 0), 5); put("BulkSack_FourLoops", (-4.85, 1.75, 0), -20); put("SailclothRolls_ThreeOnSkid", (.95, 2.75, 0), 4)
    shot("quay", (.85, -7.6, 1.95), (-.35, 0, .82), 26, (-.35, -1.55, 0))
def warehouse():
    """Store behind the quay: amphorae, jars in straw, flat freight, hamper, bales."""
    start(samples=56); dim(.72); paving(-4.8, 4.8, -6.4, 0); wall(-4.8, 4.8, 0, 3.7); side_wall(-4.8, -6.4, 0, 3.7, 1); ceiling(-4.8, 4.8, -6.4, 0, 3.45); put("AmphoraRack_TwelvePlaces", (-.35, -.62, 0)); put("PanelFreight_AFrame", (2.55, -.90, 0), -8); put("JarFreight_StrawCrate", (-2.95, -2.15, 0), 62); put("FreightHamper_OnWheels", (1.35, -2.75, 0), 14); put("BlanketBale_IronBands", (-3.55, -.62, 0), 2); put("BlanketBale_IronBands", (-3.52, -.60, .928), -3); put("SupplyKeg_ScrewLid", (-1.00, -2.20, 0), 20)
    soft((4.3, -5.7, 3.0), (-.8, -1.4, .9), 330, 3.4); shot("warehouse", (1.75, -7.2, 1.90), (-.30, -.9, 1.02), 24, None)
def posthouse():
    """Post room: panniers on their trestle, post box, letters, belt pouch and cloth bolts on a table."""
    start(samples=60); dim(.78); boards_floor(-2.6, 2.6, -4.0, 0); wall(-2.6, 2.6, 0, 2.7); side_wall(-2.6, -4.0, 0, 2.7, 1); bench(-.55, 2.05, -.52, .86, .82); put("PostPanniers_OnSaddleFrame", (-1.55, -1.30, 0), 64); put("PostBox_SlidingLid", (.05, -.46, .86), 8); put("LetterBundle_WaxSeals", (.55, -.62, .86), -12); put("BeltPouch_Notebook", (.98, -.52, .86), 10); put("ClothBolts_StrapPair", (1.58, -.42, .86), 4); put("ShoulderKeg_BrassTap", (1.30, -1.45, 0), -22); put("BedRoll_ShoulderSling", (.35, -1.62, 0), 12)
    soft((2.3, -3.6, 2.3), (-.3, -.9, .8), 120, 2.4); shot("posthouse", (1.05, -4.35, 1.68), (-.10, -.6, .80), 25, None)
def fieldlab():
    """Room for samples: large jar, core trays, expedition case, tubes, stones, survey case."""
    start(samples=60); dim(.78); boards_floor(-2.8, 2.8, -4.2, 0); wall(-2.8, 2.8, 0, 2.8); side_wall(-2.8, -4.2, 0, 2.8, 1); bench(-.95, 1.75, -.50, .80, .82); put("GreatJar_TransportCage", (-1.80, -.75, 0), 14); put("CoreTrays_FiveHigh", (-1.15, -2.15, 0), 24); put("ExpeditionCase_PressureValve", (1.35, -1.85, 0), -12); put("VialRack_SixSamples", (-.55, -.42, .80), 6); put("PocketCabinet_TwentyStones", (.12, -.50, .80), -8); put("SurveyCase_OpenLid", (.92, -.50, .80), 6)
    soft((2.5, -3.7, 2.4), (-.3, -.9, .8), 130, 2.4); shot("fieldlab", (1.05, -4.75, 1.72), (-.10, -.6, .82), 25, None)
def porters():
    """Porters' corner: everything that is carried on a back, a shoulder or two poles."""
    start(samples=56); paving(-3.6, 3.6, -5.0, 0); wall(-3.6, 3.6, 0, 3.0); bench(-2.25, -.15, -.46, .46, .62); put("PackBasket_BlanketRoll", (-1.75, -.46, .46), 10); put("CrockStack_IronCarrier", (-1.12, -.46, .46), -14); put("HandAmphora_RopeNet", (-.62, -.44, .46), 20); put("BackTub_ShoulderStraps", (.45, -.55, 0), 160); put("BracedCrate_TwoPoles", (-.75, -1.75, 0), 14); put("BottleCrate_TwelveCells", (1.30, -.52, 0), -6); put("FloatPouch_BrassEyelets", (1.95, -.62, 0), 0); put("SupplyKeg_ScrewLid", (1.65, -1.40, 0), 12); put("ShoulderKeg_BrassTap", (.80, -1.30, 0), -18)
    shot("porters", (1.05, -4.70, 1.42), (-.18, -.6, .52), 27, None)
def breakers():
    """Yard where old parts are sorted: skip, tool cart, bin, tub, box of nails, burst crate."""
    start(samples=48); paving(-7.0, 7.0, -6.5, 4.5); put("SalvageSkip_LiftingLugs", (.55, .65, 0), -9); put("SiteToolCart_TwoWheels", (-1.90, -1.05, 0), 158); put("BulkBin_DropSide", (-3.55, 1.35, 0), 12); put("BurstFreightCrate_Field", (4.05, 1.35, 0), 18); put("BrineVat_LiftingBeam", (-1.65, 2.35, 0), 0); put("PartsTub_WireTags", (.35, -1.35, 0), 12); put("NailTote_SixCells", (.98, -1.62, 0), -16); put("BurstBox_OnStone", (2.35, -1.75, 0), 24)
    shot("breakers", (1.05, -6.6, 1.90), (-.05, 0, .72), 27, (2.05, -.75, 0))
if __name__ == "__main__":
    for f in (quay, warehouse, posthouse, fieldlab, porters, breakers):
        if not PICK or f.__name__ in PICK: f()
