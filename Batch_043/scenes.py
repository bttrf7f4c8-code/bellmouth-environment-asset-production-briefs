#!/usr/bin/env python3
"""Assembly pictures of Batch_043.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_043.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from sign_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_043.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)

def wall(x0, x1, y, h, t=.45, gaps=()):
    """Stand-in house wall, face at y, on a stone foot."""
    m = bpy.data.materials.new("ScenePlaster"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.56, .47, .36, 1); p.inputs["Roughness"].default_value = .9; me = bpy.data.meshes.new("SceneWallFace"); me.from_pydata([(x0, y, 0), (x1, y, 0), (x1, y, h), (x0, y, h), (x0, y + t, 0), (x1, y + t, 0), (x1, y + t, h), (x0, y + t, h)], [], [(0, 1, 2, 3), (3, 2, 6, 7), (4, 7, 6, 5), (0, 3, 7, 4), (1, 5, 6, 2)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneWallFace", me))
    b = PBuf(); E_ = [x0] + [v for g, w in gaps for v in (g - w / 2 - .14, g + w / 2 + .14)] + [x1]
    for k in range(0, len(E_), 2): coursed(b, (A([0, y - .03, 0]), np.stack([X, Z, -Y], 1)), E_[k], E_[k + 1] - E_[k], [.28, .27], .6, 1., 11 + k, 0., depth=.10, spacing=.12)          # the stone foot stops at the doors
    link("SceneWall%g" % x0, b)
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

def slab_(name, x0, x1, y0, y1, z0, z1, mat, seed=3): b = PBuf(); block(b, (x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), mat=mat, seed=seed, r=.03, step=.6, amp=.004, grime=.4); link(name, b)
def house(name, x0, x1, y0, y1, z0, z1):
    """Stand-in house body, plain plaster."""
    m = bpy.data.materials.get("ScenePlaster")
    if m is None: m = bpy.data.materials.new("ScenePlaster"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.56, .47, .36, 1); p.inputs["Roughness"].default_value = .9
    v = [(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; me = bpy.data.meshes.new(name); me.from_pydata(v, [], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)]); me.materials.append(m); bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me))
def door(x, y, w=1.1, h=2.2, mat=SGREEN, seed=5):
    """Stand-in door in a wall that looks to -Y."""
    b = PBuf(); planks(b, w, h, (x, y - .02, h / 2), 6, seed, mat, .04, .004, "z"); [beam(b, (x + s * (w / 2 + .07), y - .03, 0), (x + s * (w / 2 + .07), y - .03, h + .14), .14, .10, LIME, seed + s, up=Y, r=.012, step=.2, amp=.003) for s in (-1, 1)]; beam(b, (x - w / 2 - .14, y - .03, h + .07), (x + w / 2 + .14, y - .03, h + .07), .10, .14, LIME, seed + 4, r=.012, step=.2, amp=.003); link("SceneDoor%g" % x, b)
def rock_ground(x0, x1, y0, y1, fn, step=.4, mat=None):
    b = core.Buf(); core.field(b, x0, x1, y0, y1, step, fn, mat or GRIT); link("SceneGround%g" % x0, b)
def grass(fn, box, n, seed, h=.30):
    b = PBuf(); g = np.random.default_rng(seed); P = [(float(x), float(y)) for x, y in zip(g.uniform(box[0], box[1], n), g.uniform(box[2], box[3], n))]
    for i, (x, y) in enumerate(P): q = PBuf(); grass_tufts(q, key_seed(seed, i), [(0., 0.)], h * (.7 + .6 * g.random()), cell="grass_dry" if i % 3 == 0 else "grass_river"); b.merge(q.xform(t=(x, y, float(fn(np.array([x]), np.array([y]))[0]))))
    link("SceneGrass%d" % seed, b)

def gate():
    """The road into town: gantry, boundary stone, crossing beacon and farm board outside, quarter column inside."""
    start(samples=36); f = lambda x, y: .0 * x + .35 * core.sstep(3.6, 9., np.abs(x)) + .03 * np.sin(x * .9) * np.sin(y * .7); paving(-2.9, 2.9, -16, 18, mat=LIME, d=.52); rock_ground(-40, -2.9, -20, 40, f); rock_ground(2.9, 40, -20, 40, f)
    put("WelcomeGantry_StonePiers"); put("BoundaryStone_NameTiles", (-4.0, -5.6, .0), 14); put("QuarterColumn_FourFaces", (4.3, 9.5, .1), 20); put("FarmWheel_FiveBoards", (6.2, -3.6, .12), -14); put("MarketMast_BasketUp", (-5.4, 12., .1), 0); [house("SceneHouse%g" % x, x, x + 7, 17, 24, 0, 6.5) for x in (-13, 6)]
    grass(f, (-9, -3.2, -9, 3), 90, 11); grass(f, (3.4, 9, -8, 3), 90, 12); shot("gate", (-3.6, -13.2, 1.7), (.7, 0, 2.75), 27, (1.1, -3.2, 0))
def square():
    """Market square: mast with basket, map wall, clinic lantern, library sign and the carved half round on the houses."""
    start(samples=36); paving(-13, 13, -9, 8); wall(-13, 13, 8, 8., gaps=[(-5.2, 2.3)]); put("MarketMast_BasketUp", (-3.4, .6, 0), -8); put("MapWall_ThreeBays", (5.4, 5.6, 0), -12); put("ClinicLantern_Open", (1.6, 1.9, 0)); put("LibraryBlade_OpenBook", (1.9, 8, 5.2)); door(-5.2, 8, 2.3, 2.6, OILED, 9); put("CraftsTympanum_CogRing", (-5.2, 7.98, 2.86)); put("WaterBeacon_CopperDrop", (-8.8, 3.4, 0))
    shot("square", (-1.4, -9.4, 1.7), (.2, 4.2, 2.65), 26, (.1, -.4, 0))
def quay():
    """Harbour edge: mast with flags, berth sign, ferry board, closed barrier."""
    start(water=-1.6, samples=36); paving(-16, 18, 0, 13); slab_("SceneQuayWall", -16, 18, -.35, -.002, -3.2, -.012, LIME); put("HarborMast_YardFlags", (3.6, 8.2, 0), 0); put("BerthVee_TwoBoards", (-4.8, 1.35, 0)); put("FerryBoard_GlassHood", (9.0, 6.4, 0), -28); put("ClosedBarrier_TwoLamps", (1.9, 1.2, 0), -8); put("CooperativeRoofSign_8m", (-9.5, 15., 5.0)); [house("SceneShed", -15.5, -3.0, 14.2, 22, 0, 5.0)]; b = PBuf(); [lathe(b, [(0, -.1), (.17, -.1), (.17, .05), (.11, .12), (.10, .30), (.17, .36), (.18, .42), (.12, .47), (0, .48)], (x, .45, 0), n=26, mat=IRON, seed=3, closed=False) for x in (-1.6, 5.4)]; link("SceneBollard", b); put("BerthFloat_RopeHung", (-1.6, .24, .12))
    shot("quay", (-8.4, -5.4, 1.9), (.9, 5.4, 3.5), 24, (-2.4, 2.9, 0))
def trail():
    """Hill path: beacon on the saddle, paint slab, station of the Meridian trail."""
    start(samples=36); f = lambda x, y: 2.1 * core.sstep(2., 22., np.asarray(y) + .25 * np.asarray(x)) + .16 * np.sin(np.asarray(x) * .55 + 1) * np.sin(np.asarray(y) * .45) + .05 * np.sin(np.asarray(x) * 1.9) * np.sin(np.asarray(y) * 1.6); z = lambda x, y: float(f(np.array([x]), np.array([y]))[0])
    rock_ground(-40, 45, -14, 70, f, .5); put("MeridianPylon_ThreeRings", (2.9, 1.0, z(2.9, 1.0) - .04), -16); put("TrailBeacon_CairnDrum", (-4.6, 14.5, z(-4.6, 14.5) - .08), -20); put("TrailSlab_PaintBand", (-2.5, -.8, z(-2.5, -.8)), 12); put("MeridianStud_SplitStone", (.0, -4.1, z(0., -4.1)), 10); put("PathMap_StoneDesk", (-4.6, -1.9, z(-4.6, -1.9)), 25); grass(f, (-12, 12, -7, 12), 420, 21, .28); shot("trail", (-1.9, -9.2, 1.75), (-.5, 4., 2.25), 27, (-.7, .6, z(-.7, .6)))
def lane():
    """House fronts with the small wall signs."""
    start(samples=44); paving(-5, 9, -5, 3); wall(-5, 9, 3, 6.5, gaps=[(-2.6, 1.1), (1.4, 1.1), (5.4, 1.1)]); door(-2.6, 3, mat=RED, seed=4); door(1.4, 3, mat=SBLUE, seed=6); door(5.4, 3, mat=SGREEN, seed=8); W = 2.965
    put("DoorNumber_OvalPlate", (-1.72, W, 1.62)); put("DoorFlag_AngledStaff", (-3.9, W, 2.75)); put("CooperativeFish_Bracket", (-.6, W, 2.9)); put("ClinicTag_SlideOpen", (.55, W, 1.55)); put("LibraryShelf_FiveBooks", (1.4, W, 2.75)); put("WaterPlate_CupChain", (2.8, W, 1.35)); put("CraftsSeal_DoorRing", (5.4, W - .05, 1.55)); put("FerryPegs_LandingBoard", (3.75, W, 1.55)); put("SchoolPickets_Bell", (6.9, 2.1, 0)); shot("lane", (-3.9, -2.9, 1.65), (1.2, 2.6, 1.85), 25, (.1, 1.2, 0))
def school():
    """Garden and school entrance: arch, flower rail, plot board, small garden signs."""
    start(samples=36); f = lambda x, y: .02 * np.sin(np.asarray(x) * .9) * np.sin(np.asarray(y) * .8) - .02; paving(-1.7, 1.7, -8, 9, d=.5); rock_ground(-30, -1.7, -14, 30, f); rock_ground(1.7, 30, -14, 30, f); put("SchoolArch_ThreeHoops"); put("VergeRail_ThreeLeaves", (-6.5, -1.4, 0)); put("PlotBoard_MeasuringStaff", (6.6, 1.6, 0), -16); put("PlotPegs_String", (4.0, -2.2, 0), 10); put("VergeLeaf_WillowHoops", (-2.4, -3.1, 0)); put("SchoolPickets_Bell", (2.35, -3.4, 0), -6); [house("SceneSchool", -8, 8, 12, 20, 0, 5.2)]; door(0., 12, 1.6, 2.5, SBLUE, 3)
    grass(f, (-9, -2.2, -5, 6), 160, 31); grass(f, (2.4, 10, -5, 6), 160, 32); shot("school", (-1.0, -9.0, 1.7), (.4, 0, 1.9), 26, (.55, 1.9, 0))
SCENES = dict(gate=gate, square=square, quay=quay, trail=trail, lane=lane, school=school)
if __name__ == "__main__": [SCENES[k]() for k in (PICK or SCENES)]
