#!/usr/bin/env python3
"""Assembly pictures of Batch_024.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_024.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Water, paving, quay, plain walls and
the ground are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from veh_trail import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_024.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
def start(water=None, w=1280, h=720, samples=24, threads=2):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(*((960, 540, 8, threads) if QUICK else (w, h, samples, threads))); bpy.context.scene.view_settings.exposure = .35; bpy.data.objects["PV_Ground"].hide_render = True; bpy.data.objects["PV_Cube1m"].hide_render = True
    m = bpy.data.materials.new("SceneWater"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.020, .034, .036, 1); p.inputs["Roughness"].default_value = .07; t = m.node_tree.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.3; t.inputs["Detail"].default_value = 4; c = m.node_tree.nodes.new("ShaderNodeTexCoord"); u = m.node_tree.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .22; u.inputs["Distance"].default_value = .12
    l = m.node_tree.links; l.new(c.outputs["Object"], t.inputs["Vector"]); l.new(t.outputs[0], u.inputs["Height"]); l.new(u.outputs["Normal"], p.inputs["Normal"]); WATERMAT.clear(); WATERMAT.append(m)
    if water is not None: plane("SceneWater", (-160, 160, -200, 60), water, m)
def plane(name, r, z, mat): me = bpy.data.meshes.new(name); me.from_pydata([(r[0], r[2], z), (r[1], r[2], z), (r[1], r[3], z), (r[0], r[3], z)], [], [(0, 1, 2, 3)]); me.materials.append(mat); bpy.context.scene.collection.objects.link(bpy.data.objects.new(name, me))
def link(name, b): o = bpy.data.objects.new(name, core.to_mesh(name, b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
HOLES = []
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
def quay(x0, x1, y, z=0., zb=-3.):
    """Stand-in quay: stone face towards -Y, slabs on top."""
    b = PBuf(); coursed(b, (A([0, y, 0]), np.stack([X, Z, -Y], 1)), x0, x1 - x0, [.42] * int((z - zb - .3) / .42), .8, 1.5, 21, zb, depth=.30, spacing=.14, moss=.3); prism(b, [(x0, zb), (x1, zb), (x1, z - .1), (x0, z - .1)], (A([0, y + .2, 0]), XZY), .5, GRIT, 3); ledge(b, (x0, y + .25, z), (x1, y + .25, z), .60, .30, 22, .9, 1.5); link("SceneQuay", b)
def lamp(p, watt, r=.06, color=(1., .62, .30)): l = bpy.data.lights.new("SceneLamp", "POINT"); l.energy = watt; l.color = color; l.shadow_soft_size = r; o = bpy.data.objects.new("SceneLamp", l); o.location = p; bpy.context.scene.collection.objects.link(o)

def earth():
    m = bpy.data.materials.new("SceneEarth"); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (.16, .135, .105, 1); p.inputs["Roughness"].default_value = .95; return m

def street_stop():
    """The tram at a stop in the middle of the street, as in the street picture."""
    start(samples=40); paving(-24, 26, -9, -1.0); paving(-24, 26, 1.0, 7.2); paving(-24, -14, -1.0, 1.0); paving(14, 26, -1.0, 1.0); wall(-24, 26, 7.2, 6.5); [put("StreetTrack_InSetts", (-14 + 4 * k, 0, 0)) for k in range(7)]; put("StreetTram_GreenCream", (.6, 0, -.28)); [put("TramStopIsland", (-2 + 4 * k, 2.0, 0)) for k in range(2)]; put("TramStopIsland_RampEnd", (4, 2.0, 0)); put("TramStopIsland_RampEnd", (-4, 2.0, 0), 180); put("TramStopPole", (-4.2, -2.6, 0), 180); put("TramShelter_GlassRoof", (6.4, 5.4, 0)); put("PortersBarrow_TwoWheel", (-7.8, -3.0, 0), 20); put("TrayCart_StripedShade", (-9.4, 5.6, 0)); lamp((-4.2, -1.98, 2.5), 8); shot("street_stop", (-9.6, -6.4, 1.7), (1.2, .6, 1.55), 27, (-5.8, 2.0, .10))
def harbour():
    """Small and large boats at a quay."""
    start(-1.2, samples=40); quay(-30, 34, 0); paving(-30, 34, .55, 12); put("SteamFerry_TwoDecks", (7.5, -4.2, -1.2)); put("FerryLaunch_GreenHull", (-7.8, -2.3, -1.2), 180); put("Workboat_LoadingBoom", (-3.5, -9.5, -1.2), 14); put("Dory_FlatBottom", (-10.8, -6.6, -1.2), 35); put("PramTender_TwoTransoms", (-7.6, -6.2, -1.2), -25); put("CraneTray_FourChains", (-9.5, 2.2, 0), 12); put("PlatformTrolley_Long", (-4.6, 2.4, 0), 6); shot("harbour", (-17.5, -11.0, 1.1), (1.5, -3.6, 1.5), 25, (-6.6, 1.5, 0))
def river():
    """Barge, punt and gig on still water."""
    start(0., samples=32); bank(-40, 40, 3.2, 30, lambda x, y: -.7 + .55 * np.minimum(3.2, np.maximum(0, y - 3.2)) + .12 * np.sin(x * .6) + .08 * np.sin(y * .9 + x * .3)); put("CargoBarge_HoopedCover", (4.5, .6, 0), 178); put("CanopyPunt_CrateLoad", (-4.4, -3.4, 0), 12); put("PullingGig_SixOars", (3.0, -6.0, 0), 4); shot("river", (-10.5, -8.6, 1.5), (1.4, -1.6, .7), 27, None)
def cargo_yard():
    """Cargo platform beside a street track: tip wagons, crane tray, trolley, dray."""
    start(samples=36); paving(-26, 26, -12, -4.0); paving(-26, -18, -4.0, -2.0); paving(18, 26, -4.0, -2.0); paving(-26, 26, -2.0, 9); [put("StreetTrack_InSetts", (-18 + 4 * k, -3.0, 0)) for k in range(9)]; [put("CargoPlatform", (-3 + 6 * k, 0, 0)) for k in range(2)]; put("CargoPlatform_CartRamp", (6, 0, 0)); put("CargoPlatform_CartRamp", (-6, 0, 0), 180); [put("TipWagon_StoneLoad", (-3.4 + 2.10 * k, -3.0, -.28)) for k in range(3)]; put("CraneTray_FourChains", (3.6, .5, 1.12), 5); put("PlatformTrolley_Long", (-.6, .7, 1.0), 172); put("LongDray_FourPerson", (-12.6, .3, 0), 8); put("HandTruck_ToePlate", (-3.6, .9, 1.0), -70); put("TiltWagon_CanvasHoops", (3.4, -6.7, 0), 172); shot("cargo_yard", (-14.8, -9.4, 2.5), (-.4, -.8, .9), 27, (1.6, -.6, 1.0))
def tracks():
    """How the street track pieces join: point, curves, double track and crossover."""
    start(samples=32); T = math.radians(22.5); put("StreetCrossover_TwoLevers", (0, 0, 0)); [put("StreetTrack_Double", (-4 * (k + 1), 0, 0)) for k in range(1)]; put("StreetTrack_DoubleCurve", (12, 0, 0)); xo, yo = 14.6 * math.sin(T), 14.6 * (1 - math.cos(T)); put("StreetTrack_Double", (12 + xo, yo, 0), 22.5); put("StreetPoint_OneTongue", (-10, 0, 0)); put("StreetTrack_InSetts", (-10, 2.6, 0)); put("StreetTram_GreenCream", (6.8, 0, -.28)); plane("SceneGround", (-60, 60, -60, 60), -.165, earth()); shot("tracks", (-14.5, -9.5, 8.2), (3.4, 2.2, 0), 26, None)
def terminus():
    """End of the line: canopy, line board, luggage."""
    start(samples=36); [put("StreetTrack_Double", (-16 + 4 * k, -4.6, 0)) for k in range(8)]; paving(-26, 26, -12, -5.6); paving(-26, 26, -1.0, 9); paving(-26, -16, -5.6, -1.0); paving(16, 26, -5.6, -1.0); put("StationCanopy_Butterfly", (0, 2.1, 0)); put("LineBoard_TwoSided", (-7.6, 3.4, 0), 24); put("StreetTram_GreenCream", (3.4, -2.0, -.28)); put("PlatformTrolley_Long", (-3.0, .2, 0), 184); put("PullWagon_RedWheels", (-5.6, .4, 0), 30); [lamp((x, 2.1 + d * .4, 2.2), 14) for x in (-2, 2) for d in (-1, 1)]; shot("terminus", (-10.8, -3.4, 1.7), (1.0, 1.7, 1.75), 24, (-4.4, 2.6, 0))
def coast_path():
    """The two shelters of the coast path."""
    f = lambda x, y: -.03 + .45 * core.sstep(4, 16, y) + .10 * np.sin(x * .33 + 1) * np.sin(y * .29) * core.sstep(3.6, 7, np.hypot(x - 3.0, y - .5)) * core.sstep(1.6, 3.4, np.hypot(x + 4.4, y + 1.2)); start(samples=32); bank(-40, 44, -26, 60, f); put("TrailHut_Veranda", (3.0, .5, 0), 12); put("RainNiche_DryStone", (-4.4, -1.2, 0), -18); put("HayBarrow_StaveRacks", (8.2, -2.4, 0), 40); lamp((3.4, -1.9, 2.0), 10); shot("coast_path", (-6.8, -8.0, 1.65), (1.0, .2, 1.45), 26, (-1.4, -2.4, 0))
def lane():
    """Carts of a market lane."""
    HOLES[:] = []; start(samples=36); paving(-16, 18, -8, 2.4); wall(-16, 18, 2.4, 6); put("StallWagon_CounterAwning", (1.6, .6, 0)); put("TrayCart_StripedShade", (-2.4, .9, 0)); put("PullWagon_RedWheels", (-3.6, -1.6, 0), 150); put("SlabBarrow_PlankWheel", (4.4, -2.6, 0), 200); put("HandTruck_ToePlate", (5.4, 1.4, 0), -110); put("HalfPallet_RopeGrips", (6.3, 1.2, 0), 10); shot("lane", (-6.6, -5.0, 1.65), (1.0, .4, 1.15), 28, (-.2, -1.0, 0))

if __name__ == "__main__":
    for f in (street_stop, harbour, river, cargo_yard, tracks, terminus, coast_path, lane):
        if not PICK or f.__name__ in PICK: HOLES.clear(); f()
