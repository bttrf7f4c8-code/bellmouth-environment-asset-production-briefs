#!/usr/bin/env python3
"""Assembly pictures of Batch_046.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_046.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Water, quay paving and
the ground behind are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from hc_base import *
from hc_base import planks
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_046.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK")
def start(water=MEAN, w=1280, h=720, samples=24, threads=2):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 8, threads) if QUICK else (w, h, samples, threads))); bpy.context.scene.view_settings.exposure = .35; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    m = bpy.data.materials.new("SceneWater"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.020, .034, .036, 1); p.inputs["Roughness"].default_value = .07; t = m.node_tree.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.3; t.inputs["Detail"].default_value = 4; c = m.node_tree.nodes.new("ShaderNodeTexCoord"); u = m.node_tree.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .22; u.inputs["Distance"].default_value = .12
    l = m.node_tree.links; l.new(c.outputs["Object"], t.inputs["Vector"]); l.new(t.outputs[0], u.inputs["Height"]); l.new(u.outputs["Normal"], p.inputs["Normal"]); plane("SceneWater", (-160, 160, -200, 60), water, m)
def plane(name, r, z, mat): me = bpy.data.meshes.new(name); me.from_pydata([(r[0], r[2], z), (r[1], r[2], z), (r[1], r[3], z), (r[0], r[3], z)], [], [(0, 1, 2, 3)]); me.materials.append(mat); bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me))
def paving(x0, x1, y0, y1, z=-.012, mat=LIME):
    """Stand-in quay floor: flat stone courses."""
    ctx = Ctx(5); b = ctx.b; y = y0; j = 0
    while y < y1 - .01:
        d = min(.62, y1 - y)
        for a, c, _, _, sid in courses(x1 - x0, [.2], .8, 1.6, 7100 + j, 0, 0., False, 0.): bx(b, FL, x0 + a + .005, x0 + c - .005, y + .005, y + d - .005, z - .10, z - .002 * (sid % 4), mat, sid, r=.006, grime=.6)
        y += d; j += 1
    bx(b, FL, x0, x1, y0, y1, z - .12, z - .02, GRIT, 3, r=0, grime=.8); o = bpy.data.objects.new("ScenePaving", core.to_mesh("ScenePaving%g" % x0, b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
def bank(x0, x1, y0, y1, fn, mat=None, stones=0, seed=5, keep=lambda x, y: True, step=.5):
    """Stand-in shore."""
    b = core.Buf(); green = lambda X, Y, Z: np.stack([sstep(-.9, -1.7, Z), np.clip((.62 + .9 * core.noise3(np.stack([X, Y, 0 * X], -1).reshape(-1, 3) * .7, 3).reshape(X.shape)) * sstep(-1.2, -.4, Z), 0, 1), 0 * X + .3, 0 * X + .5], -1)
    core.field(b, x0, x1, y0, y1, step, fn, mat or core.EARTH, None if mat else green); r = np.random.default_rng(seed); P = [(x, y) for x, y in zip(r.uniform(x0, x1, stones), r.uniform(y0, y1, stones)) if keep(x, y)]; [armour(b, (x, y, float(np.ravel(fn(np.array([[x]]), np.array([[y]])))[0]) + w * .10), (w * 1.3, w, w * .7), rot('z', x * 7), LIME if i % 4 else BASALT, i, moss=.2, step=.1 if w < .5 else .16) for i, (x, y) in enumerate(P) for w in (r.choice((.22, .30, .42, .75), p=(.4, .3, .2, .1)),)]; o = bpy.data.objects.new("SceneBank", core.to_mesh("SceneBank", b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
def put(desc, at=(0, 0, 0), yaw=0., pitch=0., mirror=False, parts=True):
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(math.radians(pitch), 4, "Y") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ Matrix.Translation(p) @ Matrix.Rotation(math.radians(y), 4, "Z")
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 600; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)

def boat(L=5.2, W=1.7, D=.62, col=None):
    """Stand-in boat for the pictures only (plain shell, not part of the delivery)."""
    n, m = 25, 13; t = np.linspace(0, 1, n); u = np.linspace(-1, 1, m); hw = W / 2 * np.clip(1 - np.abs(2 * t - .92) ** 2.6, .02, 1) ** .7; keel = .10 * (2 * t - 1) ** 4 + .02; top = D + .16 * (2 * t - 1) ** 2; V_ = []
    for s in (1., .965):
        for i in range(n): V_ += [((t[i] - .5) * L * (s if s < 1 else 1), hw[i] * s * math.copysign(abs(q) ** .62, q), (keel[i] + (1 - s) * .8) + (top[i] - keel[i] - (1 - s) * .8) * abs(q) ** 2.4) for q in u]
    F = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n - 1) for j in range(m - 1)]; F += [tuple(q + n * m for q in f[::-1]) for f in F]; F += [((i * m + j), ((i + 1) * m + j), ((i + 1) * m + j + n * m), (i * m + j + n * m)) for i in range(n - 1) for j in (0, m - 1)]
    b = core.Buf(); V_, F = np.array(V_), np.array(F); b.add(V_, F, V_[F][..., [0, 2]] * .7, np.tile([0, 0, .5, .4], (len(V_), 1)), P_DEEP); ctx = Ctx(3)
    for x, w in ((-1.2, .74), (.1, .84), (1.3, .72)): bx(ctx.b, FL, x - .13, x + .13, -W / 2 * w, W / 2 * w, D * .62, D * .62 + .03, BLEACH, 5, r=.004)
    b.merge(ctx.b); return core.to_mesh("SceneBoat", b, f"{HERE}/textures")
def row(at, yaw=0., pitch=0.): o = bpy.data.objects.new("SceneBoat", boat()); bpy.context.scene.collection.objects.link(o); o.matrix_world = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(math.radians(pitch), 4, "Y"); [setattr(p, "use_smooth", True) for p in o.data.polygons]
def corner(wall, k0, k1, side=-8., n=3):
    """Quay along X with a second one running out to the sea at x = side."""
    [put(wall, (4 * k, 0, 0)) for k in range(k0, k1)]; [put(wall, (side, -4 * n + 4 * k, 0), 90) for k in range(n)]; paving(side - 9, side - .98, -4 * n, 0); paving(side - 9, 4 * k1, 1.0, 11)

def worn_quay():
    """Quay worn by the tides: half-tide landings, wall steps, splash gangway, sheer legs, piled store, stone chain railing."""
    start(); corner("QuayWall_Scoured4m", -2, 6); put("WharfDeck_HalfTideLanding", (-.35, 0, 0)); put("Gangway_TidalGrating", (-8, -1.25, 0)); put("WharfDeck_HalfTideLanding", (7.1, 0, 0)); put("ServiceStair_WornWallSteps", (4.3, 0, 0)); put("MooringPost_TideNecked", (3.4, -4.2, 0)); put("MooringPost_TideNecked", (10.6, -4.2, 0), 140)
    put("FloatingPontoon_IronTanks", (7., -5.95, MEAN)); [put("PierRailing_StoneChain", (x, 0, 0)) for x in (-6.6, -4.6, -2.6)]; put("CraneLatticeFrame_SheerLegs", (14.2, 0, 0), -90); put("CargoWinch_HoodedCrab", (14.2, 7.6, -.10), 0); put("StorageShed_PiledStore", (20.6, 0, 0)); [put("TimberBollard_SaltSplit", (x, .75, 0), 40 * x) for x in (2.6, 11.2)]
    put("FerryShelter_SprayWall", (-3.6, 4.4, 0)); put("NavigationMarker_TideStaff", (24.4, -1.0, 0)); put("MooringRing_RopeWornEdge", (1.6, -.015, 0)); row((7., -8.6, MEAN - .22), 4); shot("worn_quay", (-7.3, -17.2, 4.7), (8.2, -.6, .5), 27, (4.0, 1.4, 0))
def scrubbing_beach():
    """Beach at low water: scrubbing grid beside a groyne of old blocks, washed slipway, wind screen, tide basins."""
    start(LOW + .02); K = 1 / 8; [put("SlipwayRamp_WashedOut", (4 * k, 0, -.5 * k)) for k in range(5)]; bank(-14, 40, -34, 26, lambda x, y: np.where(x < 0, -.10, np.maximum(-.13 - x / 8., -2.42 - .012 * np.maximum(x - 19, 0))) - .05 * core.noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * .35, 4).reshape(np.shape(x)), GRAVEL, 260, 5, lambda x, y: not (x > -.5 and abs(y) < 2.4) and not (13.6 < x < 21.6 and -10.5 < y < -4.4) and not (7 < x < 11.4 and 3 < y < 5.4) and not (x < 0 and (abs(y - 6.2) < 1.8 or abs(y + 6.2) < 2.6)))
    put("BoatCradle_ScrubbingGrid", (17.6, -7.6, -2.42), 8); row((17.6, -7.6, -1.93), 8); put("NetDryingRack_WindScreen", (-3.2, 6.2, 0), 25); put("FishCleaningStation_TideBasins", (9.2, 4.2, -1.32), 180); put("FerryShelter_SprayWall", (-5.6, -6.2, 0), 70); put("TimberBollard_SaltSplit", (-1.2, 3.1, 0)); shot("scrubbing_beach", (27.5, -17.5, 2.0), (7.6, -1.0, -1.1), 30, (13.2, -4.6, -1.78))
def mended_quay():
    """Quay kept going with what was at hand: patched wharf deck, trussed gangway on the odd float, derrick, mixed shed, wheelhouse shelter."""
    start(); corner("QuayWall_BrickPatched4m", -2, 6, -8., 3); [put("WharfDeck_Patched4m", (4 * k, 0, 0)) for k in (0, 1)]; [put("WharfDeck_SplicedBent", (4 * k + 2, y, 0)) for k in (0, 1) for y in (-1., -3.)]; [put("PierRailing_MixedLengths", (x, -3.98, 0)) for x in (0, 2, 6)]
    put("Gangway_TrussRodRepair", (-8, -7.4, 0)); put("FloatingPontoon_OddFloats", (1.5, -7.4, MEAN)); [put("MooringPost_ScarfedHead", (1.5 + x, -5.59, 0), 30 * x) for x in (-1.35, 1.35)]; put("CraneLatticeFrame_TimberDerrick", (10.6, 2.4, 0), -62); put("ServiceStair_TimberOverStone", (11.8, 0, 0)); put("StorageShed_MixedRepairs", (1.2, 5.0, 0)); put("FerryShelter_OldWheelhouse", (-3.4, 4.2, 0)); put("CargoWinch_RebuiltFrame", (15.4, 4.6, .24), 160)
    put("FishCleaningStation_HatchTable", (7.2, 3.4, 0), 170); [put("TimberBollard_IronSleeve", (x, .8, 0)) for x in (-1.2, 18.2)]; put("MooringRing_CrampedStone", (-2.6, -.02, 0)); row((1.4, -10.0, MEAN - .22), 176); shot("mended_quay", (-7.6, -19.0, 4.8), (5.4, -.4, .3), 27, (5.0, -2.2, 0))
def boatyard():
    """Relaid slipway with keel blocks, net rack of old spars and the derrick."""
    start(); [put("SlipwayRamp_Relaid", (4 * k, 0, -.5 * k)) for k in range(5)]; bank(-30, -.2, -26, 22, lambda x, y: 0 * x - .16); paving(-14, 0, -8, 9, 0.); bank(-.2, 30, -26, 22, lambda x, y: np.where(np.abs(y) < 2.1, -.6 - x / 8., np.maximum(-.16 - x / 8., -4.)) - .05 * core.noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * .4, 6).reshape(np.shape(x)))
    put("BoatCradle_KeelBlocksShores", (-5.4, -3.0, 0), 4); row((-5.4, -3.0, .555), 4); put("NetDryingRack_OldSpars", (-5.0, 5.2, 0), 12); put("CargoWinch_RebuiltFrame", (-3.2, .1, .24), 90); put("StorageShed_MixedRepairs", (-13.6, 3.4, 0), 0); put("CraneLatticeFrame_TimberDerrick", (-10.6, -6.6, 0), 48); put("FishCleaningStation_HatchTable", (-8.8, 2.4, 0), 200); shot("boatyard", (8.6, -13.4, 2.9), (-4.6, .4, .8), 29, (-2.4, 1.9, 0))
def inlet():
    """Calm inlet: dry-stone bank, boathouse with its slip, landing, water steps, berth, lantern post, log boom outside."""
    start(); bank(-26, 44, 1.0, 40, lambda x, y: -.035 + .05 * np.clip(y - 6, 0, 30) + .06 * core.noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * .3, 8).reshape(np.shape(x))); [put("QuayWall_DryStoneBank4m", (4 * k, 0, 0)) for k in range(-3, 9) if k not in (2, 3)]
    put("StorageShed_Boathouse", (12, 3.6, 0)); bank(8.0, 9.7, -.2, 1.4, lambda x, y: 0 * x - .05); bank(14.3, 16.0, -.2, 1.4, lambda x, y: 0 * x - .05); put("WharfDeck_InletLanding", (1.4, 0, 0)); put("ServiceStair_WaterSteps", (-2.6, 0, 0)); put("FloatingPontoon_RowboatDock", (6.4, -4.6, MEAN), -90); [put("MooringPost_PaintedInlet", (6.4 + x, -2.47, 0), 180) for x in (-.95, .95)]; row((6.4, -5.2, MEAN - .2), -90)
    put("FerryShelter_CallPavilion", (-1.4, 4.6, 0)); put("NavigationMarker_InletLantern", (18.0, -1.9, 0)); [put("PierRailing_BenchRail", (x, .25, 0)) for x in (18.6, 20.6)]; [put("BreakwaterSegment_LogBoom", (6 * k + 6, -15.0, MEAN)) for k in range(4)]; put("MooringRing_StandingStone", (-4.6, .9, 0), 20); put("TimberBollard_SeatStump", (.6, 1.5, 0)); put("TimberBollard_SeatStump", (5.6, 1.6, 0)); put("BoatCradle_TwoTierRack", (21.8, 5.0, 0), 0); row((21.8, 5.0, .47), 0)
    shot("inlet", (-7.4, -14.6, 2.6), (8.8, .6, .6), 28, (3.2, -1.2, -.45))
def reeds(P, h, seed):
    """Stand-in reeds for the picture only."""
    import hc_marks; b = core.Buf(); r = np.random.default_rng(seed)
    for i, (x, y, z) in enumerate(P): d = r.normal(0, .10, 2); k = h * r.uniform(.7, 1.15); tube(b, [(x, y, z), (x + d[0] * .4, y + d[1] * .4, z + k * .6), (x + d[0] * 1.6, y + d[1] * 1.6, z + k)], [.008, .007, .003], hc_marks.REED, 3, i, grime=r.uniform(.2, .8))
    bpy.context.scene.collection.objects.link(bpy.data.objects.new("SceneReeds", core.to_mesh("SceneReeds", b, f"{HERE}/textures")))
def reed_bank():
    """Upper end of the inlet: garden slip with gantry and post winch, arched footbridge over a side channel, lookout in the reeds, gabled sink, boat rack."""
    start(); sh = lambda x, y: np.maximum(np.minimum(-.03, .30 * (y - .15) - .03), -2.6); ch = lambda x, y: np.clip((np.abs(x - 4.5 - .35 * np.sin(y * .35)) - 1.35) * 2.2 - 2.1, -2.1, 9); slip = lambda x, y: np.where(y < .1, np.maximum(y / 6 - .10 - 1.6 * np.maximum(np.abs(x + 3.2) - .95, 0), -2.6) - .9 * np.maximum(-y - 6.0, 0), -9.); ground = lambda x, y: np.maximum(np.minimum(sh(x, y), ch(x, y)), slip(x, y)) + (np.abs(x + 3.2) > 1.1) * .04 * core.noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * .6, 9).reshape(np.shape(x)); bank(-24, 32, -14, 26, ground, step=.25)
    [put("SlipwayRamp_LogRollers", (-3.2, -.05 - 3 * k, -.5 * k), -90) for k in range(2)]; put("CraneLatticeFrame_SlipGantry", (-3.2, 2.0, 0), 90); row((-3.2, 2.0, .16), 90); put("CargoWinch_PostWinch", (-3.2, 6.2, 0)); put("Gangway_CamberedBridge", (2.0, 1.7, 0)); put("ObservationPlatform_ReedLookout", (11.0, -2.4, 0), -90); put("FishCleaningStation_GabledSink", (-7.6, 3.2, 0), 14); put("BoatCradle_TwoTierRack", (-11.4, 4.6, 0), 20); put("TimberBollard_SeatStump", (-.6, 1.2, 0)); put("MooringRing_StandingStone", (.6, .5, 0)); put("NavigationMarker_InletLantern", (7.6, -3.4, 0))
    r = np.random.default_rng(4); x, y = r.uniform(7.6, 19, 2600), r.uniform(-7.5, -.4, 2600); ok = (np.hypot(x - 11, y + 2.4) > 2.05) & ~((np.abs(x - 11) < .9) & (y > -.6)) & (np.sin(x * 1.3) + np.sin(y * 1.9 + 1) + r.uniform(-1, 1, 2600) > -.7) & ~((x < 9.0) & (y < -2.0)) & ~((x < 12.4) & (y < -4.7)); z = ground(x[None, ok], y[None, ok])[0]; reeds(np.c_[x[ok], y[ok], z][z > -1.9], 1.9, 3)
    shot("reed_bank", (-2.4, -16.8, 2.3), (2.4, .8, .55), 27, (3.4, 1.75, .25))
def breach():
    """Broken breakwater with the timber crib beside it, the daymark mast on the crib end and the rock lookout on the headland."""
    start(); [put("BreakwaterSegment_Slumped", (0, 0, 0))]; [put("BreakwaterSegment_CribRepair", (7.7 + 4 * k, .0, 0)) for k in range(4)]; bank(23.0, 60, -22, 30, lambda x, y: np.minimum(.30, -4.0 + 1.1 * np.maximum(x - 22 - .10 * np.abs(y) - 1.2 * np.sin(y * .5), 0)) + .10 * core.noise3(np.stack([x, y, 0 * x], -1).reshape(-1, 3) * .4, 3).reshape(np.shape(x))); put("NavigationMarker_ShipsMast", (28.6, 4.8, .35), 30); put("ObservationPlatform_RockLedge", (33.2, -2.2, .25), 0); shot("breach", (-3.6, -17.5, 4.2), (14.5, -.6, .2), 28, (15.0, 0, .355))
def old_pier():
    """Lookout on the stump of the old round pier, chain railing and ring stones at the harbour mouth."""
    start(); [put("QuayWall_Scoured4m" if k % 2 else "QuayWall_BrickPatched4m", (4 * k, 0, 0)) for k in range(-3, 4)]; paving(-12, 16, 1.0, 12); put("ObservationPlatform_OldPier", (6.4, 4.2, 0)); [put("PierRailing_StoneChain", (x, 0, 0)) for x in (4.0, 6.0, 8.0, 10.0)]; put("NavigationMarker_TideStaff", (13.2, -.62, 0)); put("CargoWinch_HoodedCrab", (-3.4, 2.4, -.10), 180); [put("MooringRing_RopeWornEdge" if x < 0 else "MooringRing_CrampedStone", (x, -.02, 0)) for x in (-2., 2.)]; put("FerryShelter_OldWheelhouse", (-7.2, 5.4, 0)); shot("old_pier", (-6.2, -9.0, 2.7), (4.8, 2.4, .9), 27, (1.4, 3.0, 0))
if __name__ == "__main__":
    for f in (worn_quay, scrubbing_beach, mended_quay, boatyard, inlet, reed_bank, breach, old_pier):
        if not PICK or f.__name__ in PICK: f()
