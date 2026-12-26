#!/usr/bin/env python3
"""Assembly pictures of Batch_026.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_026.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from civ_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_026.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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

def square():
    """The main square: clock pillar, lamp, kiosk, arbour, benches, jars."""
    start(samples=36); paving(-15, 15, -11, 9); wall(-15, 15, 9, 7.); put("HornClock_FourDials"); put("HornClock_Bell", conn("HornClock_FourDials", "bell_axle")); put("VineArbour_LongBench", (5.6, 6.2, 0)); put("SquareLamp_FiveLanterns", (-5.0, 1.8, 0)); put("NoticeDrum_CopperDome", (4.6, -1.0, 0), 20); put("DoubleBench_IronFrames", (-3.4, -3.4, 0), 24); [put("GiantJar_SmallTree", (x, 7.6, 0), 40 * x) for x in (-7.6, -2.6)]; put("DrumLight_StoneSeat", (1.9, -4.4, 0)); put("CupFountain_FourSides", (-8.6, -2.6, 0), 10); put("FacadeLight_ThreeBowls", (-5.1, 8.97, 3.2)); put("SquareSignpost_EightBoards", (9.2, 1.6, 0), 15); lights("SquareLamp_FiveLanterns", (-5.0, 1.8, 0), 14); lights("FacadeLight_ThreeBowls", (-5.1, 8.97, 3.2), 9); shot("square", (-7.4, -12.6, 1.75), (.2, 1.6, 2.9), 25, (-1.2, -5.6, 0))
def lane():
    """A lane 3.2 m wide with the small pieces on both walls."""
    start(samples=40); paving(-3.6, 11., -.2, 3.4); wall(-3.6, 11., 3.2, 6.); wall(5.2, 11., -.45, 6.); W = 3.17
    put("LaneLine_WallPulleys", (6.2, .02, 3.7), 90); put("BellClock_WallCase", (3.4, W, 2.95)); put("PorchLantern_PulleyBracket", (-.5, W, 2.7)); put("ClayPot_DoorShrub", (-1.6, 2.86, 0)); put("NoticeCase_WallGlass", (.55, W, 1.55)); put("CupShelf_WallTap", (1.8, W, 0)); put("WallBench_FoldDown", (3.4, W, 0)); put("DoorstepTrough_FoldedCopper", (4.9, 3.0, 0)); put("DoorstepLight_StoneNiche", (-2.7, W, 0)); put("SwingRods_WallRack", (5.6, W, 2.05)); put("LaneTable_TwoStools", (1.3, .9, 0), 20); lights("PorchLantern_PulleyBracket", (-.5, W, 2.7), 7); lights("DoorstepLight_StoneNiche", (-2.7, W, 0), 2); shot("lane", (-4.4, -1.1, 1.65), (2.0, 2.4, 1.62), 24, (2.55, 1.9, 0))
def evening():
    """Seat steps, lantern lines and storm lamp in the evening."""
    start(samples=56); dim(.16); paving(-11, 11, -11, 7); R = 5.
    for k in range(-3, 3): a = -30. * k; t = math.radians(30. * k); put("SeatTiers_ArcOf30", (R * math.sin(t), R * math.cos(t) , 0), a)
    M = [(-8.17 / 2, -1.6), (8.17 / 2, -1.6)]; [put("LanternLine_Mast", (*p, 0)) for p in M]; p = conn("LanternLine_Mast", "line 1"); at = (M[0][0] + p[0], M[0][1] + p[1], p[2]); put("LanternLine_SevenLights", at); lights("LanternLine_SevenLights", at, 16); put("StormLamp_Tripod", (1.3, .6, 0)); lights("StormLamp_Tripod", (1.3, .6, 0), 30); put("DrumLight_StoneSeat", (-2.2, -.4, 0)); lights("DrumLight_StoneSeat", (-2.2, -.4, 0), 14); shot("evening", (-5.6, -9.2, 1.75), (.5, 1.4, 1.55), 25, (.2, .9, 0))
def market():
    """Shared meal, tent, drying stand and washing lines."""
    start(samples=36); paving(-14, 16, -9, 12); put("MarketTent_MiddleMast", (6.2, 4.8, 0)); put("LongTable_FourBenches", (-1.2, -2.2, 0), 8); put("DryingStand_SixTrays", (-6.4, 3.2, 0), -14); put("SheetLines_ThreeFrames", (-9.5, 10.2, 0)); put("TreePlanter_SeatRim", (3.9, -4.6, 0)); put("StormLamp_Tripod", (2.6, -.6, 0)); shot("market", (-9.4, -9.6, 1.8), (.6, 1.5, 1.6), 25, (-4.6, -3.2, 0))
def hall():
    """Ring lamp over the long table, shield lights on the wall."""
    start(samples=56); dim(.10); paving(-7, 7, -5, 4.2); wall(-7, 7, 4.2, 4.6); put("LongTable_FourBenches", (0, .4, 0)); put("GlobeRing_NineLights", (0, .4, 4.3)); lights("GlobeRing_NineLights", (0, .4, 4.3), 11); [(put("FacadeLight_ThreeBowls", (x, 4.17, 2.7)), lights("FacadeLight_ThreeBowls", (x, 4.17, 2.7), 7)) for x in (-3.2, 3.2)]; put("NoticeCase_WallGlass", (0, 4.17, 1.6)); shot("hall", (-4.9, -4.9, 1.7), (.2, 1.2, 1.75), 25, (3.4, -1.0, 0))
if __name__ == "__main__":
    for f in (square, lane, evening, market, hall):
        if not PICK or f.__name__ in PICK: f()
