#!/usr/bin/env python3
"""Assembly pictures of Batch_062.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_062.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls,
windows and tables are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from mk_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_062.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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
    o = bpy.data.objects.new("SceneFrame", core.to_mesh("SceneFrame", b, TEX)); o.matrix_world = M; bpy.context.scene.collection.objects.link(o)
def pair(desc, child, cname, at, yaw=0., turn=0.):
    """A piece with its companion on the connection point `cname`."""
    put(desc, at, yaw); p = conn(desc, cname); a = math.radians(yaw); put(child, (at[0] + p[0] * math.cos(a) - p[1] * math.sin(a), at[1] + p[0] * math.sin(a) + p[1] * math.cos(a), at[2] + p[2]), yaw + turn)
def room(w, d, h=2.75, planks=True, sun=.66):
    start(samples=56); dim(sun); boards_floor(0, w, -d, 0) if planks else paving(0, w, -d, 0); wall(0, w, 0, h); side_wall(0, -d, 0, h, 1); side_wall(w, -d, 0, h, -1)
EYE = ((3.4, -6.6, 1.65), (3.4, -.9, 1.0), 20)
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
def square(x0=-4.6, x1=4.6, yw=1.7, sun=1., samples=52, h=3.6):
    """Paved place in front of a plain house wall."""
    start(samples=samples); dim(sun); paving(x0, x1, -6.4, yw); wall(x0, x1, yw, h)
def hook_arm(x, y, z, l=.95):
    """Stand-in beam that comes out of the wall at y; returns the point below its end."""
    b = PBuf(); beam(b, (x, y + .05, z + .075), (x, y - l, z + .075), .09, .12, OILED, 301, **OK); beam(b, (x, y + .02, z - .50), (x, y - .52, z + .02), .06, .07, OILED, 302, **OK); link("SceneArm%g" % x, b); return (x, y - l + .10, z)
def wet(spots):
    """Stand-in puddles."""
    b = PBuf(); [stain(b, (x, y, .0008), rx, ry, 400 + i, WATER, .0014, 60) for i, (x, y, rx, ry) in enumerate(spots)]; link("ScenePuddles", b)

def morning_square():
    """V4: food side of the square just after the stalls were filled."""
    square(-5.0, 5.0); opening(-2.9, .92, 1.05, 1.30, 1.7, .4); opening(2.2, 1.0, 1.1, 1.3, 1.7, .5); put("CrossLegTray_FiveRows", (-1.75, -.65, 0), 4); put("FishStep_FourRoundBaskets", (.15, -.75, 0), -3); put("SlantFrame_FiveSacks", (2.25, -.55, 0), -8); put("SignPost_SixSawnSigns", (-3.35, -.95, 0), 18); put("BunchBasket_OnCrate", (-2.55, -2.10, 0), 10); put("FishWheel_BarrelTop", (3.75, -1.55, 0)); put("FlourBarrel_RingShelf", (1.35, .85, 0), -20)
    shot("morning_square", (.25, -6.6, 1.72), (.20, -.3, 1.02), 20.5, (.95, -2.25, 0))
def morning_counter():
    """V4: a counter with the small full pieces, bread beside it, herbs on the wall beam."""
    square(-3.4, 3.4); bench(-1.75, 1.55, -.35, .82, .74); put("CounterScale_WeightBlock", (-1.25, -.35, .82)); put("FruitCrown_RoundBasket", (-.45, -.33, .82)); put("TwoFloorStand_WholeCheeses", (.40, -.34, .82)); put("SlopingTill_CoinGrooves", (1.20, -.36, .82), -6); put("BreadSteps_ThreeCrates", (2.35, -.55, 0), -14); put("RopeLadder_FreshHerbs", hook_arm(-2.35, 1.7, 2.5), 0); opening(.3, 1.35, 1.2, 1.2, 1.7, .5)
    shot("morning_counter", (.35, -3.75, 1.62), (.10, -.2, 1.06), 22)
def morning_crafts():
    """V4: potter, cloth dealer, oil seller and dried fruit."""
    square(-4.6, 4.6); opening(0, .92, 1.05, 1.30, 1.7, .4); put("PotterTree_RoundTable", (-2.55, -.85, 0)); put("ClothTrough_TenRolls", (-.65, -.35, 0), 4); put("StepBench_SealedJars", (1.25, -.45, 0), -5); put("ArchFrame_FruitCurtain", (3.05, -.55, 0), -12); shot("morning_crafts", (.30, -5.7, 1.68), (.22, -.3, .98), 23, (.30, -2.0, 0))
def evening_square():
    """V5: the same square in the evening."""
    square(-5.0, 5.0, sun=.72); opening(-2.9, .92, 1.05, 1.30, 1.7, 1.2); opening(2.2, 1.0, 1.1, 1.3, 1.7, 1.6); put("TippedCrate_FourEmpties", (-2.05, -.95, 0), 6); put("MeltedIceTub_ThreeFish", (-.55, -1.35, 0)); put("HalfShutStall_LacedSide", (1.35, -.35, 0)); put("ThreeSacks_RolledLow", (-3.65, -.35, 0), 12); put("ChoppingBlock_LastBundles", (3.55, -.75, 0), -14); put("WillowTrug_LastRoots", (.55, -2.45, 0), 14); put("BasketOnSide_LastFruit", (-2.55, -2.35, 0), -10)
    shot("evening_square", (.05, -6.6, 1.72), (.0, -.3, 1.0), 22, (2.85, -2.05, 0))
def evening_counter():
    """V5: the counter at closing time, money counted, scale packed."""
    square(-3.4, 3.4, sun=.62); bench(-1.95, 1.95, -.35, .82, .84); put("BreadTray_CrumbsAndRest", (-1.42, -.30, .82), 3); put("CheeseBoard_CutWheels", (-.52, -.33, .82), -4); put("CountingBoard_EmptiedTill", (.38, -.38, .82), 4); put("BalanceCase_PackedAway", (1.32, -.34, .82), -10); bench(-3.30, -2.40, -.10, .82, .62); put("StringStand_CutLengths", (-2.85, -.10, .82), 8); opening(.3, 1.35, 1.2, 1.2, 1.7, 2.2); soft((-.3, -2.6, 2.7), (0, -.3, .8), 60, 1.4)
    shot("evening_counter", (-.15, -3.55, 1.66), (-.25, -.25, .98), 21)
def evening_crafts():
    """V5: potter, cloth, oil, herbs and flour while they are packed up."""
    square(-5.0, 5.0, sun=.72); opening(0, .92, 1.05, 1.30, 1.7, 1.4); put("PotCrate_StrawPacking", (-3.35, -.95, 0), 8); put("MeasuringTable_ClothRunout", (-1.35, -.55, 0), 4); put("JarCradle_LastOil", (.70, -.95, 0), -4); put("HerbHorse_EmptyStrings", (2.35, -.45, 0), -8); put("TiltedBarrel_LastFlour", (3.95, -1.15, 0), -16); shot("evening_crafts", (.10, -6.2, 1.68), (.15, -.3, .92), 19.5, (-.25, -2.35, 0))
def rain_square():
    """V6: food side of the square on a rainy day."""
    square(-5.0, 5.0, sun=.55); wet(((-1.0, -3.0, .9, .35), (1.9, -3.6, 1.1, .30), (-3.2, -2.6, .5, .25), (3.6, -2.4, .6, .2))); opening(-2.9, .92, 1.05, 1.30, 1.7, 1.0); opening(2.2, 1.0, 1.1, 1.3, 1.7, 1.2); put("GutterTray_RainTub", (-.55, -.35, 0), 3); put("StaddleDeck_BoardRoof", (2.35, -.35, 0), -5); put("PropLidCrate_MoneyTin", (-2.65, -1.05, 0), 12); put("NettedBaskets_FourStones", (.95, -1.95, 0)); put("RoofedPriceBoard_RunChalk", (-3.95, -.35, 0), 16); put("StrawNestHamper_WetSack", (-1.35, -2.45, 0), 10); put("RoundShakeRoof_HerbRing", (4.10, -1.45, 0))
    shot("rain_square", (.15, -6.8, 1.72), (.1, -.3, 1.05), 20, (3.05, -2.35, 0))
def rain_row():
    """V6: fish, bread, cheese, flour and the till, each under its own small roof."""
    square(-5.0, 5.0, sun=.55); wet(((-.4, -2.8, 1.1, .3), (2.7, -2.9, .7, .25))); opening(-.2, .92, 1.05, 1.30, 1.7, 1.0); put("GableRack_BirdNets", (-3.35, -.45, 0), 8); put("BreadHutch_CanvasBlind", (-1.55, -.25, 0), 3); put("CheeseSafe_LeadRoof", (.15, -.55, 0)); put("PostTill_CopperRoof", (1.45, -1.05, 0), -6); put("ConeLidBarrel_WaxedSkirt", (2.55, -.85, 0), -10); put("WrappedJars_LeadTray", (3.85, -.75, 0), -14); shot("rain_row", (.25, -6.2, 1.70), (.25, -.3, 1.0), 22, (.80, -2.35, 0))
def rain_crafts():
    """V6: potter and cloth dealer, and a table with the small covered pieces."""
    square(-4.6, 4.6, sun=.58); opening(-.2, .92, 1.05, 1.30, 1.7, 1.0); wet(((.2, -2.7, .9, .25),)); put("DrainRack_RainBowls", (-2.85, -.65, 0), 8); put("RidgeTent_ClothRolls", (-.55, -.85, 0)); bench(1.35, 3.95, -.55, .82, .70); put("GlazedScaleHouse_CopperRoof", (1.75, -.55, .82), 4); put("HoodedBasket_WaxedCloth", (2.60, -.55, .82), -4); put("GauzeCase_SixStrings", (3.42, -.50, .82), -4); shot("rain_crafts", (.45, -5.7, 1.68), (.45, -.3, 1.02), 22)
def before_the_storm():
    """V4 and V6: the same place, stall covered for the night and stall lashed for a storm."""
    square(-4.2, 4.2, sun=.48); put("ClosedStall_BulgingCloth", (-1.75, -.55, 0), 5); put("StormStall_LashedNet", (1.75, -.65, 0), -6); wet(((.1, -2.6, 1.0, .3),)); shot("before_the_storm", (.25, -5.6, 1.72), (.0, -.4, .72), 24, (-.05, -1.15, 0))
def carts():
    """The three canopies on the vendor's handcart of Batch_015, and the rain cloth tray."""
    square(-4.8, 4.8)
    if borrow("Batch_015", "ORRA-0401_Handcart"): [put("Handcart", (x, y, 0), a) for x, y, a in ((-2.75, -.9, 8), (-.05, -.7, 4), (2.75, -.9, -4))]
    put("CartCanopy_HungGoods", (-2.75, -.9, .9), 8); put("SlidingCanopy_PushedBack", (-.05, -.7, .9), 4); put("CurtainCanopy_LacedCorner", (2.75, -.9, .9), -4); shot("carts", (.1, -6.5, 1.72), (.05, -.6, 1.25), 23, (1.45, -2.4, 0))
def tray_pair():
    """V4 and V5: the same tray full in the morning and nearly empty after the shower."""
    square(-3.4, 3.4); put("FullTray_RainCloth", (-1.35, -.45, 0), 4); put("WoundCover_LastCabbages", (1.45, -.55, 0), -5); put("SlateRack_WipedSlates", (.10, -.10, .55)); seat(-.45, .65, -.35, .15, .55); shot("tray_pair", (.1, -4.7, 1.66), (.05, -.3, .85), 24)
SCENES = [morning_square, morning_counter, morning_crafts, evening_square, evening_counter, evening_crafts, rain_square, rain_row, rain_crafts, before_the_storm, carts, tray_pair]
for f in SCENES:
    if not PICK or f.__name__ in PICK: f()
