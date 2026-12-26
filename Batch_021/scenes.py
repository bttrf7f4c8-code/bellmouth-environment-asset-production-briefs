#!/usr/bin/env python3
"""Assembly pictures of Batch_021.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_021.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Water, quay paving and
the ground behind are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from harbor_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_021.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK")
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
def bank(x0, x1, y0, y1, fn):
    """Stand-in shore."""
    b = core.Buf(); core.field(b, x0, x1, y0, y1, .5, fn, core.EARTH); o = bpy.data.objects.new("SceneBank", core.to_mesh("SceneBank", b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
def put(desc, at=(0, 0, 0), yaw=0., pitch=0., mirror=False, parts=True):
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(math.radians(pitch), 4, "Y") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ Matrix.Translation(p) @ Matrix.Rotation(math.radians(y), 4, "Z")
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.data.clip_end = 600; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = figure
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)

def cargo_quay():
    """Deep quay, slewing crane, transit shed of four bays, capstan, bitts and pipe railing."""
    start(); [put("QuayWall_DeepBattered6m", (6 * k, 0, 0)) for k in range(-1, 5)]; paving(-6, 30, 1.50, 19); put("CraneLatticeFrame_QuayJib", (6.0, 3.0, 0)); put("CargoWinch_QuayCapstan", (19.5, 4.4, 0)); [put("TimberBollard_TwinBitts", (x, 1.35, 0)) for x in (-1.5, 12.5, 25.)]
    for k in range(4):
        put("StorageShed_TransitBay", (2 + 5 * k, 8.5, 0), parts=False)
        if k != 1: put("StorageShed_TransitDoor", (2 + 5 * k + (0 if k % 2 else 2.52), 8.48, 0))
    put("StorageShed_TransitEnd", (2, 8.5, 0)); put("StorageShed_TransitEnd", (22, 17.5, 0), 180); [put("PierRailing_PipeRail3m", (x, .10, 0)) for x in (15.5, 21.5)]; put("PierRailing_CargoGate", (18.5, .10, 0)); shot("cargo_quay", (-9.5, -21., 5.4), (9.6, 3.0, 5.0), 24, (9.6, 5.2, 0))
def linkspan():
    """Cargo bridge standing on the float at mean water, beside the cargo wharf on piles."""
    start(); [put("QuayWall_DeepBattered6m", (6 * k, 0, 0)) for k in range(-2, 4)]; paving(-12, 24, 1.50, 9); put("Gangway_CargoBridge12m", (9, -.02, 0), -90); put("FloatingPontoon_CargoFloat", (9, -15.72, MEAN), -90); put("WharfDeck_CargoTrack6m", (-6, 0, 0)); put("WharfDeck_CargoTrack6m", (0, 0, 0)); put("MooringPost_Dolphin", (-3, -13, 0)); put("FerryShelter_IronHall", (15.5, 5.2, 0)); shot("cargo_bridge", (-8., -22.5, 5.6), (6.8, -5.5, -.2), 28, (7.2, 1.0, 0))
def boat_basin():
    """Small basin: low landing, finger jetty, raft with boarding plank, davit, tackle store."""
    start(); [put("QuayWall_LowLanding", (3 * k, 0, 0)) for k in range(-2, 6)]; paving(-6, 18, 1.52, 8, mat=LIME); [put("WharfDeck_FingerJetty", (3., -.02 - 3 * k, 0), -90) for k in range(3)]; put("MooringPost_BoatStake", (6.6, -3.3, 0)); put("Gangway_BoardingPlank", (8.2, .02, 0), -90); put("FloatingPontoon_SkiffRaft", (8.2, -4.25, MEAN), -90)
    put("CraneLatticeFrame_DavitJib", (12., 2.2, 0)); put("StorageShed_TackleStore", (13.6, 5.2, 0)); put("NetDryingRack_TwoPost", (6.4, 5.4, 0), 12); put("FishCleaningStation_FoldingBoard", (9.6, 3.5, 0), -8); put("CargoWinch_LogWindlass", (3., 4.6, 0)); [put("TimberBollard_Kevel", (x, 1.9, 0)) for x in (-1.5, 5.)]; put("FerryShelter_WindHood", (-.6, 5.6, 0)); shot("boat_basin", (-4.2, -10.5, 3.2), (6.6, .4, -.1), 27, (7.6, 2.6, 0))
def mole():
    """Harbour mole with the beacon tower at its end."""
    start(); [put("BreakwaterSegment_Mole8m", (8 * k, 0, 0)) for k in range(4)]; put("NavigationMarker_BeaconTower", (28.6, .75, 0), 180); put("NavigationMarker_WithyPerch", (40, -6, 0)); shot("mole", (-7.5, -15.5, 5.0), (17., -1.2, .8), 26, (12., .6, 0))
def slipway():
    """Slip railway with the hauling carriage, hand launch beside it."""
    start(-2.0); K = 1 / 10; [put("SlipwayRamp_RailIncline" if k < 2 else "SlipwayRamp_RailInclineTidal", (6 * k, 0, -.6 * k)) for k in range(5)]; put("BoatCradle_RailCarriage", (8.6, 0, -.86 + .078), 180, -math.degrees(math.atan(K))); [put("SlipwayRamp_HandLaunch" if k < 2 else "SlipwayRamp_HandLaunchTidal", (3 * k, -6.2, -.5 * k)) for k in range(5)]
    put("BoatCradle_LaunchTrolley", (2.6, -6.2, -.43), 180, -math.degrees(math.atan(1 / 6))); paving(-9, 0, -9, 7); put("NetDryingRack_DryingHall", (-8.4, 4.4, 0)); bank(-14, 34, -24, 16, lambda X, Y: np.where(X < 0, -.14, 0) - .22 * (X >= 0) - np.maximum(X, 0) * (.1 + .0667 * np.clip((-3. - Y) / 2., 0, 1)) + .05 * np.sin(X * 1.7 + Y) * np.sin(Y * 1.3) - .04 * np.maximum(Y - 6, 0)); shot("slipway", (17.5, -17.5, 5.2), (4.4, -1.8, -.4), 28, (-1.2, -3.4, 0))
if __name__ == "__main__":
    for f in (cargo_quay, linkspan, boat_basin, mole, slipway):
        if not PICK or f.__name__ in PICK: f()
