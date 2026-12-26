#!/usr/bin/env python3
"""Assembly pictures of Batch_038.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_038.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Euler, Matrix, Vector
import generator as G, orra_core as core
from food_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_038.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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
    for d, p, y in (getattr(G, "PARTS", {}).get(desc, ()) if parts else ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ Matrix.Translation(p) @ Euler([math.radians(q) for q in (y if isinstance(y, tuple) else (0, 0, y))]).to_matrix().to_4x4()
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
def beam_line(x0, x1, y, z):
    """Stand-in roof beam."""
    b = PBuf(); beam(b, (x0, y, z), (x1, y, z), .14, .16, TIMBER, 31, r=.008, step=(.5, .08, .08), amp=.002); link("SceneBeam%g_%g" % (x0, y), b)

def doorstep():
    """Selling from the doorstep: two boxes, trug, pannier, creels, smoked fish on the wall, herbs under the eaves beam."""
    start(samples=48); paving(-3.2, 3.4, -4.6, 0); wall(-3.2, 3.4, 0, 3.2); side_wall(-3.2, -4.6, 0, 3.2, 1); beam_line(-3.2, 3.4, -.62, 2.92)
    put("DoorstepCrates_Apples", (-1.55, -.42, 0), 4); put("FishPegboard_Wall", (-.05, 0, 1.52)); put("HerbHoop_Hanging", (1.30, -.62, 2.83), 12); put("Creels_Stacked", (.02, -.62, 0), -14); put("BackPannier_Roots", (.80, -.48, 0), 10); put("SplintTrug_Fruit", (-.80, -.95, 0), 18); put("PedlarPottery_Cloth", (1.70, -1.55, 0), -14)
    soft((2.6, -4.4, 3.0), (-.2, -.8, .6), 60, 2.6); shot("doorstep", (.95, -5.1, 1.62), (.02, -.55, .92), 27, None)
def pedlars():
    """Pedlars on a small square: cloth frame, grain bench, oil jars, dried fruit, flour, one table under an umbrella."""
    start(samples=48); paving(-6.0, 4.6, -5.6, 1.2); wall(-6.0, 4.6, 1.2, 3.6); put("UmbrellaTray_Produce", (-1.55, -.55, 0), 6); put("ClothPedlar_PackFrame", (.05, -.10, 0), -8); put("StringStar_Stand", (1.05, -.25, 0)); put("FlourKeg_Stool", (2.05, .10, 0), -12); put("GrainBench_Sacks", (1.75, -1.35, 0), -10); put("OilCarrier_FourJars", (.35, -1.20, 0), 12); put("BreadTray_FoldingStand", (-2.95, -.25, 0), 14)
    shot("pedlars", (.65, -5.5, 1.62), (-.32, -.5, .92), 26, (-.72, .42, 0))
def counter():
    """Table goods on a stand-in bench: steelyard, cheese stand with its bell, belt till, placards."""
    start(samples=64); dim(.85); boards_floor(-1.8, 1.8, -2.4, 0); wall(-1.8, 1.8, 0, 2.4); bench(-1.35, 1.35, -.48, .78, .74); put("Steelyard_Stand", (-.75, -.44, .78), -6); put("CheeseStand_Turned", (.02, -.42, .78)); put("BeltTill_Box", (.52, -.62, .78), 10); put("StickPlacards_Block", (.72, -.26, .78), -6)
    soft((1.6, -2.7, 2.2), (0, -.4, .9), 48, 1.6); shot("counter", (.40, -2.55, 1.55), (-.02, -.42, 1.02), 34, None)
def nightfall():
    """After hours: covered table, closed double stall, the hand truck of Batch_024 with its rain hood."""
    start(samples=48); dim(.55); paving(-4.6, 4.6, -5.4, 2.2); wall(-4.6, 4.6, 2.2, 3.8); put("DoubleStall_Closed", (-.75, .55, 0)); put("CoveredTrestle_Night", (2.85, -.45, 0), -16)
    if borrow("Batch_024", "ORRA-0901_HandTruck_ToePlate"): put("HandTruck_ToePlate", (1.55, -2.15, 0), -152); a = math.radians(-152); p = G.HOODT["p"]; put("HandTruck_RainHood", (1.55 + p[0] * math.cos(a), -2.15 + p[0] * math.sin(a), p[2]), -152)
    shot("nightfall", (1.60, -7.2, 1.70), (.10, -.3, 1.05), 25, None)
def greenmarket():
    """Vegetable market: butterfly stall, terrace, basket rack, root hamper, price board."""
    start(samples=40); paving(-7.2, 7.2, -7.2, 4.4); put("ButterflyStall_LongTable", (-3.1, .60, 0), 8); put("ProduceTerrace_TwoSided", (1.35, .45, 0), -8); put("BasketRack_GreenIron", (4.25, 1.55, 0), -20); put("RootHamper_Trolley", (.05, -2.05, 0), 18); put("PriceBoard_TwelveSlates", (-.25, 3.1, 0))
    shot("greenmarket", (1.15, -7.6, 1.78), (.25, .3, 1.16), 23, (-1.35, -1.25, 0))
def fishquay():
    """Fish side of the market: herring baskets, press stack of dried fish, platform scale."""
    start(samples=48); paving(-4.2, 4.4, -5.2, 1.0); wall(-4.2, 4.4, 1.0, 3.6); put("HerringBaskets_Skid", (-1.55, -.55, 0), 6); put("FishPress_Stack", (1.75, -.35, 0), -8); put("PlatformScale_Body", (.05, -1.35, 0), 12)
    shot("fishquay", (.95, -5.4, 1.66), (.05, -.6, .62), 26, (-.05, -.25, 0))
def drystore():
    """Dry goods hall: sacks, oil cradles, flour cask, garlands, the herb grid under the ceiling."""
    start(samples=56); dim(.72); paving(-5.2, 5.2, -6.4, 0); wall(-5.2, 5.2, 0, 4.0); side_wall(-5.2, -6.4, 0, 4.0, 1); ceiling(-5.2, 5.2, -6.4, 0, 3.55); put("SackStore_Stack", (-3.55, -.62, 0), 6); put("OilCradles_Stand", (-.95, -.75, 0)); put("FlourCask_SlideGate", (1.20, -1.30, 0), -6); put("FruitGarlands_Stand", (3.45, -1.15, 0), -14); put("HerbGrid_Ceiling", (-1.6, -2.55, 3.55), 6)
    soft((4.6, -6.0, 3.1), (-.4, -1.4, 1.), 330, 3.4); shot("drystore", (1.55, -7.6, 1.80), (-.15, -1.2, 1.38), 23, (.15, -2.05, 0))
def craftrow():
    """Household goods and food: pottery stand, cloth gantry, cheese wall, bread cart, pay desk."""
    start(samples=48); paving(-6.4, 6.4, -6.6, 1.6); wall(-6.4, 6.4, 1.6, 3.9); put("CheeseWall_Table", (-3.95, .95, 0), 4); put("PotteryRack_TwoSided", (-1.05, .55, 0), 6); put("ClothGantry_GreenIron", (2.05, .45, 0), -8); put("CashDesk_Grille", (4.55, .10, 0), -24); put("BreadCart_Steps", (.15, -1.95, 0), 8)
    shot("craftrow", (1.05, -7.4, 1.74), (.10, -.2, 1.08), 23, (2.25, -1.55, 0))
def cartstall():
    """The long dray of Batch_024 as a stall: canopy with its wing out, two boxes on the bed."""
    start(samples=48); paving(-4.0, 4.0, -5.2, 2.0); wall(-4.0, 4.0, 2.0, 3.6)
    if borrow("Batch_024", "ORRA-1401_LongDray_FourPerson"): put("LongDray_FourPerson", (0, 0, 0), 0)
    put("DrayCanopy_FoldingWing", (0, 0, .86)); put("SplintTrug_Fruit", (-.30, -.05, .86), 12); put("DoorstepCrates_Apples", (.38, .02, .86), -4); put("CashDesk_Grille", (2.75, -.35, 0), -20)
    shot("cartstall", (1.15, -6.2, 1.70), (.25, -.2, 1.22), 26, (-1.05, -1.55, 0))
if __name__ == "__main__":
    for f in (doorstep, pedlars, counter, nightfall, greenmarket, fishquay, drystore, craftrow, cartstall):
        if not PICK or f.__name__ in PICK: f()
