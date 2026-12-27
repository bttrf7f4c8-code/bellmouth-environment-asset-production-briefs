#!/usr/bin/env python3
"""Assembly pictures of Batch_060.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_060.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. The ground and the
loose grass on it are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Euler, Matrix, Vector
import generator as G, orra_core as core
from agri_base import *
from agri_wet import _crown
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_060.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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
MAN = json.load(open(f"{HERE}/manifest.json"))
def put(desc, at=(0, 0, 0), yaw=0., pitch=0., mirror=False, parts=True):
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(math.radians(pitch), 4, "Y") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (getattr(G, "PARTS", {}).get(desc, ()) if parts else ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ Matrix.Translation(p) @ Euler([math.radians(q) for q in y]).to_matrix().to_4x4()
def shot(name, eye, look, lens=30, figure=None, sun=None):
    s = bpy.context.scene
    if sun: bpy.data.objects["PV_Sun"].rotation_euler = Vector(sun).to_track_quat("-Z", "Y").to_euler()          # direction of the light, for scenes that face away from the usual one
    cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 600; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
def conn(desc, name): return next(c["pos_m"] for a in MAN["assets"] if a["name"].endswith("_" + desc) for c in a["snap"]["connections"] if c["name"] == name)

def on(p, yaw, q):
    """Point q of a piece that stands at p and is turned by yaw."""
    a = math.radians(yaw); return (p[0] + q[0] * math.cos(a) - q[1] * math.sin(a), p[1] + q[0] * math.sin(a) + q[1] * math.cos(a), p[2] + q[2])
def row(desc, n, p=(0, 0, 0), yaw=0., d=None):
    """n copies in a run; d = step (x, y, z) in the axes of the piece, taken from the module if left out."""
    d = d or next(a["snap"]["module_m"] for a in MAN["assets"] if a["name"].endswith("_" + desc))
    for i in range(n): put(desc, on(p, yaw, [q * i for q in (d[0], 0, d[2])]), yaw)
    return on(p, yaw, [q * n for q in (d[0], 0, d[2])])
def shore(fn, r, step=.3, mat=None, moss=.55, grass=(), seed=1, n=1500):
    """Stand-in ground with patches of moss colour and loose grass; no grass inside the boxes `grass` (x0, x1, y0, y1)."""
    b = core.Buf(); core.field(b, *r, step, fn, mat or SOIL, lambda X_, Y_, Z_: np.stack([.1 + 0 * X_, 1.1 * np.clip(moss + noise3(np.stack([X_.ravel() * .6, Y_.ravel() * .6, 0 * X_.ravel()], 1), 17).reshape(X_.shape), 0, 1), .3 + 0 * X_, .5 + 0 * X_], -1)); link("SceneBank", b)
    g = np.random.default_rng(seed); P = np.c_[g.uniform(r[0], r[1], n), g.uniform(r[2], r[3], n)]; P = P[[not any(q[0] < x < q[1] and q[2] < y < q[3] for q in grass) for x, y in P]]; b = PBuf(); tufts(b, [(x, y, float(fn(A([[x]]), A([[y]]))[0, 0]) - .01) for x, y in P], seed, (.10, .30), n=(6, 12)); link("SceneGrass", b)
bumps = lambda a=.03, z=-.02, k=.7: lambda X_, Y_: z + a * noise3(np.stack([X_.ravel() * k, Y_.ravel() * k, 0 * X_.ravel()], 1), 5).reshape(X_.shape)
def harvest_garden():
    """Version 6: garden after the harvest, with the mended bed, herb rail, glass pit, tent-shaped store and compost bay."""
    start(samples=36); put("KeyholeBed_NewBoards", (0, 0, 0)); put("HerbBed_DryingRail", (4.1, .2, 0), -4); put("PitGlass_SashesOff", (-5.4, 2.6, 0), 6); put("ToolStore_AFrame", (1.4, 4.6, 0), 4); put("CompostBay_SieveHeap", (5.0, 4.7, 0), -6); put("CompostBay_Barrow", (4.3, 3.0, 0), 205); put("BasketStack_Mended", (7.6, 1.5, 0), -24); put("CabbageRow_CutHeads", (-3.6, -1.2, 0)); put("BeanRail_DryBunches", (-3.2, 6.4, 0), 8); put("YoungGrain_NettedGap", (-3.6, .3, 0)); e = row("ZigzagRails_NewLengths", 5, (-7.2, 8.6, 0)); put("ZigzagRails_NewLengths_End", e)
    shore(bumps(.02, -.015), (-16, 22, -9, 24), grass=((-4, 10, -2.6, 8), (-6, -1, 1, 5))); shot("harvest_garden", (-2.2, -5.4, 1.85), (2.2, 2.4, .75), 27, (3.35, 2.5, 0))
def rain_garden():
    """Version 5: garden in a wet month: half-boarded seed house, rain roof, spillway channel, covered beds and turf shelter."""
    start(samples=36); row("RubbleChannel_Spillway", 5, (-7.0, -1.0, .10)); put("SeedHouse_HalfBoarded", (-.6, 2.0, 0)); put("RainCatcher_ShakeRoof", (3.6, 2.6, 0), -5); e = row("LettuceRow_WaxedTunnel", 2, (-5.6, 1.2, 0)); put("LettuceRow_WaxedTunnel_End", e); put("CompostBox_SlopedLid", (-4.8, 3.6, 0), 5); put("ToolShelter_TurfRoof", (7.2, 3.8, 0), -14); put("HerbFan_PebbleSplash", (7.3, 1.4, 0)); put("PlankBed_RainHood", (-3.2, 6.0, 0)); put("FruitHamper_WaxedCover", (2.7, .9, 0), 20); e = row("CrossRail_StoneFeet", 9, (-8, 8.6, 0)); put("CrossRail_StoneFeet_End", e)
    shore(bumps(.02, -.02), (-16, 22, -9, 24), .3, moss=.75, grass=((-1, 6.5, .2, 5), (-8, 9, -1.7, -.3), (-6, 0, .6, 8), (7, 11, 1, 6))); shot("rain_garden", (-3.6, -5.6, 1.9), (2.3, 2.2, .85), 27, (1.0, .7, 0))
def harvest_field():
    """Mowing edge, straw path between flooded ruts and half-ploughed stubble side by side, with plough, sledge, hay rolls and the mended gate."""
    start(samples=36); row("GrainEdge_ScytheSwath", 4, (-6, 4.5, 0)); row("StubblePatch_StrawCauseway", 4, (-6, 1.5, 0)); row("StubbleField_HalfPloughed", 4, (-6, -1.5, 0)); put("StubbleField_HandPlough", (.6, -1.35, -.05)); put("HaySledge_RopedLoad", (2.0, 1.5, .10)); put("HayRolls_PoleBed", (9.6, 4.6, 0), 62); put("BaleStack_Tarpaulin", (9.4, 8.2, 0), 80); put("GrainRow_LastSheaves", (-5.6, -3.9, 0)); put("BattenGate_Posts", (6.7, -3.2, 0), 90); [put("RailFence_Plain2m", (6.7, .04 + 2 * i, 0), 90) for i in range(5)]
    f = bumps(.015, .010); shore(lambda X_, Y_: f(X_, Y_) - .26 * ((X_ > -5.8) & (X_ < 5.8) & (Y_ > -2.8) & (Y_ < 5.8)), (-18, 24, -11, 26), .2, grass=((-6.2, 6.2, -5, 6.2),)); shot("harvest_field", (-6.6, -6.2, 2.1), (2.4, 1.6, .45), 26, (3.6, -2.2, .0))
def seedhouse_yard():
    """Version 4: eight-sided seed house, iron tank with cans, lavender wall, log bed, beans on high strings and berry cage."""
    start(samples=36); put("SeedHouse_Octagon", (0, 3.0, 0)); put("IronTank_CanRail", (2.6, 3.4, 0), -8); put("LavenderWall_Straight2m", (-5.4, .3, 0)); put("LavenderWall_Curve45", (-3.4, .3, 0)); put("LogCribBed_SquashRamp", (-4.9, 3.6, 0)); put("CompostDrum_Trestle", (6.6, 1.4, 0), -35); put("BeanStrings_HighMasts", (-1.2, 7.8, 0)); put("BerryCage_Netted", (5.6, 6.2, 0)); put("BackBasket_Pears", (2.3, 1.3, 0)); row("KaleRow_TallStems", 2, (2.2, -.6, 0)); row("MaizeRow_RipeCobs", 2, (-8.6, 6.5, 0)); row("LivingWillow_Lattice", 8, (-6, 11.5, 0))
    shore(bumps(.02, -.015), (-16, 22, -9, 26), grass=((-2, 7.5, -.2, 5.2), (-6, -1, 0, 6))); shot("seedhouse_yard", (-3.4, -4.8, 1.75), (1.0, 3.3, 1.25), 26, (1.7, .4, 0))
def orchard():
    """Old tree with splints, pear on forked props and a young tree on guys, behind rail fence, stile and counterweight gate; field hut at the back."""
    start(samples=36); put("OldTree_BoltedSplints", (-.6, 4.2, 0)); put("PearBough_ForkedProps", (4.6, 4.8, 0), 40); put("YoungTree_StormGuys", (-5.4, 5.6, 0)); put("PearBough_ForkedProps", (9.4, 8.8, 0), 150); put("FieldHut_OnWheels", (3.6, 9.2, 0), -14); put("FruitHamper_WaxedCover", (2.7, 3.2, 0), -30); put("BackBasket_Pears", (3.5, 3.0, 0)); row("RailFence_Plain2m", 3, (-7.0, 0, 0)); put("RailFence_StepStile", (-1.0, 0, 0)); put("RailFence_Plain2m", (1.0, 0, 0)); put("PoleGate_Posts", (3.05, 0, 0)); row("WattleFence_PeeledPatch", 3, (6.4, 0, 0)); row("WattleFence_ThatchCap", 6, (-9.5, 13.2, 0))
    shore(bumps(.05, -.03), (-18, 24, -9, 30), moss=.85, grass=((-1.4, .4, 3.4, 5), (-6.4, -4.4, 4.5, 6.6)), n=1500); shot("orchard", (-4.6, -5.0, 1.75), (1.9, 3.6, 1.1), 27, (1.7, 1.3, 0))
def water_strips():
    """Field strips of ORRA-0203 width in a run, fed by the board channel; log channel with boxed length, covered canes and young grain beyond."""
    start(samples=36); [put(d, (-8 + 4 * i, 2.9, 0)) for i, d in enumerate(("RidgeStrip_PotatoBloom", "RidgeStrip_PotatoBloom", "RidgeStrip_StandingWater", "RidgeStrip_PotatoesLifted"))]; row("BoardChannel_ThreeShutters", 4, (-6, -.1, .06)); row("LogFlume_BoxedRepair", 4, (-6, 5.6, .12)); e = row("CaneRow_RainCanopy", 4, (-6.5, 8.0, 0)); put("CaneRow_RainCanopy_End", e); put("CaneRow_PrunedFans", (4.6, 8.0, 0)); put("TroughPlanted_NewSpout", (7.6, -.4, 0), 50); [put("YoungGrain_WheelHoe" if (i, j) == (1, 0) else "YoungGrain_KneeHighPair", (-7 + 2 * i, -2.1 - .7 * j, 0)) for i in range(4) for j in range(2)]; put("YoungGrain_CrownedBeds", (2.2, -2.6, 0)); put("GrainRow_StormLaid", (-6.5, 10.6, 0)); row("MaizeRow_RipeCobs", 5, (-4, 11.6, 0)); put("BeanRack_SlantedRoof", (9.4, 4.4, 0), 90); put("SillGate_StonePosts", (12.4, 1.2, 0), 90)
    f = bumps(.02, -.02); shore(lambda X_, Y_: f(X_, Y_) - .20 * ((X_ > -7.8) & (X_ < 7.8) & (Y_ > 1.3) & (Y_ < 4.5)) + (_crown(np.clip(X_ - 2.2, 0, 3), np.clip(Y_ + 2.6, -1.8, 1.8)) + .010) * sstep(.9, .12, np.maximum(np.abs(X_ - 3.7) - 1.5, np.abs(Y_ + 2.6) - 1.8)) - .16 * ((X_ > 2.5) & (X_ < 4.9) & (Y_ > -4.2) & (Y_ < -1.0)), (-18, 24, -11, 28), .2, grass=((-8.2, 8.2, -4.4, 4.9),)); shot("water_strips", (-7.0, -6.4, 2.3), (2.2, 2.4, .5), 26, (5.6, .75, 0))
if __name__ == "__main__":
    for f in (harvest_garden, rain_garden, harvest_field, seedhouse_yard, orchard, water_strips):
        if not PICK or f.__name__ in PICK: f()
