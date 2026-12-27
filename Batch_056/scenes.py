#!/usr/bin/env python3
"""Assembly pictures of Batch_056.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_056.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Paving, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from sf_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_056.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []; OUT = os.environ.get("ORRA_OUT", f"{HERE}/previews")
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


def beam_(p0, p1, w, h, mat=TIMBER, seed=5): b = PBuf(); beam(b, p0, p1, w, h, mat, seed, up=Z if abs(p0[2] - p1[2]) < .1 else Y); link("SceneBeam%d" % len(bpy.data.objects), b)
def arcade():
    """Dry corner of a square: lamps, settle, tiled half tub, folding board, tea table."""
    start(samples=36); paving(-7, 9, -7, 4); wall(-7, 9, 4., 4.4); [beam_((x, -.4, 0), (x, -.4, 3.25), .22, .22, TIMBER, 5 + i) for i, x in enumerate((-4.6, -.6, 3.4, 7.4))]; beam_((-7, -.4, 3.36), (9, -.4, 3.36), .22, .24); [beam_((x, -.6, 3.56), (x, 4.0, 3.56), .12, .16, TIMBER, 20 + i) for i, x in enumerate(np.arange(-6.6, 9, .8))]
    put("ArcadeSettle_PanelBack", (-2.6, 3.97, 0)); put("TileShield_TwoGlasses", (-.3, 3.97, 1.55)); put("HalfTub_TiledFerns", (1.4, 3.97, 0)); put("FoldingBoard_ThreeLeaves", (4.8, 2.7, 0), -14); put("PorchLanterns_ThreeOnYoke", (1.4, 1.6, 3.48)); put("BowlLamp_MilkGlass", (-2.6, 1.6, 3.48)); put("RingTable_FourBenches", (1.2, -3.4, 0), 20); put("TeaLamp_PleatedShade", (1.2, -3.4, .757)); put("ArcadeLamp_TwoBaskets", (-4.0, 1.3, 0), 30); put("FootedUrn_HangingIvy", (3.4, .5, 0)); put("UrnStand_CupRail", (6.6, 2.4, 0), -20); lights("BowlLamp_MilkGlass", (-2.6, 1.6, 3.48), 18); lights("PorchLanterns_ThreeOnYoke", (1.4, 1.6, 3.48), 7); shot("arcade", (-5.4, -6.4, 1.7), (.9, 1.4, 1.5), 25, (-1.1, 1.9, 0))
def covered_square():
    """Tram stop with glass roof, clock, tablets, half ring, bollards."""
    start(samples=36); paving(-12, 12, -9, 9); wall(-12, 12, 9, 6.5); put("GlassStop_BothSides", (-3.2, 1.2, 0)); put("PillarClock_TwoFaces", (.9, 1.0, 0)); put("RingPost_SixTablets", (3.6, -1.6, 0), 15); put("HalfRing_HighBack", (6.2, 4.6, 0)); [put("BollardLight_IronLattice", (x, -3.6, 0), 45) for x in (-6.4, -3.6, -.8)]; put("WaveCanopy_SlidingCloth", (-8.6, 4.8, 0)); put("YarnRack_DyedHanks", (-8.6, 5.2, 0)); lights("GlassStop_BothSides", (-3.2, 1.2, 0), 12); shot("covered_square", (-6.9, -7.6, 1.7), (.2, 1.6, 1.75), 24, (-.9, -1.0, 0))
def rainy_quay():
    """Open quay: hut, rain-hat lamps, canopy, storm bell, stone signpost, S-bench."""
    start(water=-1.6, samples=36); paving(-14, 15, -6, 10, mat=BASALT); bank(-14, 15, 9.9, 24, lambda x, y: .1 + .10 * (y - 10) + .25 * np.sin(x * .3), GRIT); put("WaitingHut_StoneSlate", (-3.8, 6.0, 0)); put("RainHatLamp_FourLegs", (-1.0, 3.2, 0), 20); put("RainHatLamp_FourLegs", (8.6, 3.4, 0), 50); put("FunnelCanopy_RainColumn", (3.6, 5.6, 0)); put("StoneTable_SlateTop", (3.6, 3.5, 0), 8); put("DeckLantern_Weighted", (3.3, 3.5, .767)); put("StormBell_LouvreTurret", (6.4, .2, 0), -20); a = math.radians(-20); put("StormBell_Bell", (6.4, .2, conn("StormBell_LouvreTurret", "bell")[2]), -20); put("SerpentineBench_DrainSlots", (.2, -2.6, 0), 6); put("StonePillar_CopperArrows", (-5.8, 1.0, 0), 25); [put("LouvreBollard_Stone", (x, -5.2, 0)) for x in (-4.6, -1., 2.6, 6.2)]; put("RainPlanter_SpillSpout", (-7.6, 5.6, 0)); put("CupHutch_DripGutter", (-6.4, 5.8, 0)); lights("WaitingHut_StoneSlate", (-3.8, 6.0, 0), 8); shot("rainy_quay", (-7.6, -7.4, 1.75), (.6, 2.2, 1.45), 24, (-2.0, 1.2, 0))
def beach():
    """Shore: kelp rack, triangle line, log bench."""
    start(water=-.35, samples=36); f = lambda x, y: .10 * np.clip(y + 3, -3, 30) - .30 + .06 * np.sin(x * .7) * np.sin(y * .5); g_ = lambda x, y: float(f(np.array([[x]]), np.array([[y]]))[0, 0]); bank(-22, 22, -9, 26, f, LIME, .5); put("KelpRack_Trestles", (-1.8, 4.2, g_(-1.8, 4.2) + .02), 12); put("SilverPosts_TriangleLine", (4.2, 7.6, g_(4.2, 7.6)), 20); put("LogBench_DrainCut", (2.0, 1.8, g_(2., 1.8)), -8); put("TowerPot_SaltGlaze", (-5.2, 7.4, g_(-5.2, 7.4))); shot("beach", (-5.6, -3.4, 1.55), (.8, 4.6, 1.1), 28, (.4, 3.6, g_(.4, 3.6)))
def old_lane():
    """Old lane with the repaired pieces."""
    start(samples=36); paving(-6, 12, -4.5, 3.5); wall(-6, 12, 3.5, 5.4); put("OldLamp_SleevedPost", (-1.6, 2.4, 0), -60); put("SlatBench_OddEnds", (.6, 2.9, 0)); put("RivetedShield_NewArm", (2.2, 3.47, 1.55)); put("StapledJar_CopperBand", (2.5, 2.9, 0)); put("PumpStand_CrampedBowl", (4.6, 2.8, 0)); put("StrappedTrough_OakEnd", (-3.4, 3.0, 0)); put("NoticeFrame_ShoedPosts", (7.2, 2.7, 0)); put("OldBollard_NewHead", (-.4, -1.6, 0)); put("OldBollard_NewHead", (3.0, -1.6, 0), 90); put("SplintedPost_MixedArms", (6.4, -1.2, 0), 20); lights("OldLamp_SleevedPost", (-1.6, 2.4, 0), 10, -60); shot("old_lane", (-4.9, -3.7, 1.65), (2.3, 1.7, 1.35), 24, (3.4, .9, 0))
def old_court():
    """Old court: shelter, sail, trestle table, wheel rack, lines, bell pier, arc bench."""
    start(samples=36); bank(-20, 20, -10, 22, lambda x, y: .02 * np.sin(x * .8) * np.sin(y * .6) - .015, GRIT); put("OldShelter_PartNewTiles", (-5.6, 5.2, 0), 14); put("PatchedSail_OldMasts", (1.4, 4.8, 0)); put("OldTrestles_NewBoards", (1.4, 4.7, 0), 6); put("MendedLamp_NewTank", (1.2, 4.7, .747)); put("StapledSaucer_Candle", (1.9, 4.75, .747)); put("CartwheelRack_Hanging", (5.8, 3.0, 0), 160); put("OldPosts_SplicedRope", (4.8, 8.4, 0)); put("OldPier_IronBellFrame", (-2.4, 1.6, 0), 10); put("OldPier_Bell", (-2.4, 1.6, conn("OldPier_IronBellFrame", "bell")[2]), 10); put("CrampedArc_BrickLeg", (3.2, -.2, 0), -150); shot("old_court", (-5.6, -5.4, 1.7), (.9, 3.4, 1.35), 24, (-.8, 2.4, 0))
def lamps():
    """All lamps on tables, walls and hooks in dim light."""
    start(samples=64); dim(.07); paving(-5, 6, -4, 2.6); wall(-5, 6, 2.6, 3.4); beam_((-5, 1.2, 3.0), (6, 1.2, 3.0), .16, .18); beam_((-3.2, 1.7, .74), (4.4, 1.7, .74), .62, .05, TIMBER, 8); [beam_((x, 1.7, 0), (x, 1.7, .72), .10, .10, TIMBER, 9 + i) for i, x in enumerate((-2.9, .6, 4.1))]
    for i, (n, x) in enumerate((("TeaLamp_PleatedShade", -2.7), ("MirrorCandle_TurnedPosts", -1.7), ("DeckLantern_Weighted", -.7), ("SillHouse_OutdoorCandle", .3), ("StapledSaucer_Candle", 1.4), ("MendedLamp_NewTank", 2.4))): put(n, (x, 1.62, .765)); lights(n, (x, 1.62, .765), 1.6)
    for n, x, z in (("TileShield_TwoGlasses", -3.8, 1.55), ("QuarterHood_DripLip", 3.4, 1.55), ("RivetedShield_NewArm", 4.6, 1.55), ("GooseNeck_ReflectorHat", .9, 2.4)): put(n, (x, 2.57, z)); lights(n, (x, 2.57, z), 4)
    for n, x in (("StormLantern_BellHood", -3.0), ("PatchedLantern_TinPane", -1.5), ("LeadedPendant_MixedPanes", 3.0)): put(n, (x, 1.2, 2.91)); lights(n, (x, 1.2, 2.91), 5)
    put("LouvreBollard_Stone", (-3.6, -.6, 0)); put("BollardLight_IronLattice", (4.6, -.4, 0)); put("OldBollard_NewHead", (3.4, -1.0, 0)); [lights(n, (x, y, 0), 6) for n, x, y in (("LouvreBollard_Stone", -3.6, -.6), ("BollardLight_IronLattice", 4.6, -.4), ("OldBollard_NewHead", 3.4, -1.0))]; shot("lamps", (-2.7, -3.6, 1.6), (.7, 1.6, 1.35), 25, (.2, -.2, 0))
if __name__ == "__main__":
    for f in (arcade, covered_square, rainy_quay, beach, old_lane, old_court, lamps):
        if not PICK or f.__name__ in PICK: f()
