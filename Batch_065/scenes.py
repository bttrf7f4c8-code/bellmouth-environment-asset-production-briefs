#!/usr/bin/env python3
"""Assembly pictures of Batch_065.     python scenes.py [name,name]      Needs bpy and the .blend of a full build.

The meshes come from source/Batch_065.blend and stand on the connection points of the manifest, so the pictures also show how the parts go together. Plain track and plain platform
modules are borrowed from Batch_015 (ORRA-0412 and 0413), so that the joints to them can be seen. Ground, quay edge, water and loose grass are stand-ins made for the picture; they
are not part of the delivery. Writes previews/_assembly_<name>.png."""
import json, math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import bpy
from mathutils import Euler, Matrix, Vector
import generator as G, orra_core as core
from trav_base import *
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_065.blend"); ME = {}; QUICK = os.environ.get("ORRA_QUICK"); WATERMAT = []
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
def borrow(batch, name):
    """Mesh of an earlier batch, for the picture only."""
    k = f"{batch}/{name}"
    if k not in ME:
        with bpy.data.libraries.load(f"{HERE}/../{batch}/source/{batch}.blend", link=False) as (src, dst): dst.objects = [n for n in src.objects if n == name]
        o = dst.objects[0]; ME[k] = o.data; bpy.data.objects.remove(o)
    return k
def quay(*runs, depth=1.6, seed=5):
    """Stand-in quay edges: (x0, y0, x1, y1), water on the right-hand side of the direction."""
    b = PBuf()
    for i, (x0, y0, x1, y1) in enumerate(runs):
        p, q = A([x0, y0, 0.]), A([x1, y1, 0.]); d = unit(q - p); n = A([d[1], -d[0], 0.]); L = float(np.linalg.norm(q - p)); ledge(b, p - n * .25, q - n * .25, .50, .20, key_seed(seed, i), .8, 1.4, wet=.2); coursed(b, (p - n * .03, np.stack([d, Z, n], 1)), 0, L, [.36] * int(depth / .36), .5, 1.1, key_seed(seed, "f", i), -.20 - .36 * int(depth / .36), us=1, depth=.20, spacing=.10, mat=LIME, wet=.35, moss=.3)
    link("SceneQuay", b)
def track(x0, x1, y=-2.5): k = borrow("Batch_015", "ORRA-0413_RailStraight"); [put(k, (x, y, 0), parts=False) for x in np.arange(x0, x1 - .1, 4.)]
def plain(*xs, y=0.): k = borrow("Batch_015", "ORRA-0412_StationPlatform"); [put(k, (x, y, 0), parts=False) for x in xs]
def ferry_landing():
    """Version 4: rope ferry with its ramp on the landing, rope and shore post, riverboat with boarding plank, rowboat on davits, skiff on trestles, wagon, oars, rudder."""
    w = -.40; start(w, samples=36); put("PassengerFerry_RopeHauled", (6.40, 0, w), 180); put("PassengerFerry_RopeHauled_ShorePost", (-5.20, 2.03, 0)); [put("PassengerFerry_RopeHauled_Rope6m", (x, 2.03, 1.12 + w)) for x in (-4.20, 11.0, 17.0, 23.0)]
    put("HarborRowboat_Davits", (3.0, 5.62, 0)); put("Riverboat_LanternRoof", (13.5, 3.5, w), 180, parts=False); put("Riverboat_BoardingPlank", (9.88, 4.190, w + .932), 90, 11.8); put("FishingSkiff_OnTrestles", (-2.4, -6.1, 0), 9); put("FreightWagon_LowBed_RampDown", (-4.6, -.6, 0), 3); put("OarSet_RingStand", (-1.7, 4.3, 0)); put("Rudder_OnSheerLegs", (-6.4, 6.4, 0), 12); put("CargoPallet_CollarsJars", (.6, 7.2, 0), 16); put("Wheelbarrow_WickerTub", (-2.6, 1.0, 0), 150)
    f = bumps(.02, -.03); shore(lambda X_, Y_: np.where((X_ < -.4) | (Y_ > 5.9), f(X_, Y_), -1.9), (-22, 40, -14, 30), .25, grass=((-60, 60, -60, 5.5), (-3, 20, 5, 8.6), (-8, 1, 0, 8))); quay((0, -14, 0, 5.5), (0, 5.5, 34, 5.5)); shot("ferry_landing", (-9.6, -7.2, 2.75), (3.4, 2.0, .35), 25, (-1.1, -1.5, 0))
def halt_waiting():
    """Version 4: platform with the stair in its back between plain modules of ORRA-0412, kiosk pavilion, roller-blind timetable, trolley, louvred van with loading plate, end stop and switch."""
    start(samples=36); plain(-8, -4, 4); put("StationPlatform_BackStair", (0, 0, 0)); track(-8, 8); put("RailStraight_EndStop", (8, -2.5, 0)); put("RailSwitch_BranchLamp", (-14, -2.5, 0)); put("StationPavilion_KioskHalf", (-4, 0, .80)); put("StationTimetable_RollerBlinds", (2.9, 1.05, .80)); put("LuggageTrolley_BrassHoops", (1.4, -.45, .80), 14); put("RailCarriage_LouvredVan", (4.4, -2.5, 0), 180)
    put("PushCart_CopperUrn", (-5.6, -6.3, 0), -14); put("Handcart_MarketStand", (-1.4, -6.6, 0), 8); shore(bumps(.02, -.02), (-24, 26, -14, 22), .3, grass=((-15, 13, -7.6, 3.2),)); shot("halt_waiting", (-8.4, -9.8, 2.7), (.3, -1.0, 1.15), 27, (-1.9, -.3, .80))
def trail_market():
    """Version 4: market carts in front of the shelter with one mast, on the coast path; foot crossing over the curved track."""
    start(samples=36); put("TrailShelter_SingleMast", (3.6, 4.4, 0)); put("Handcart_MarketStand", (-1.0, .6, 0), 12); put("PushCart_CopperUrn", (3.0, .2, 0), -10); put("Wheelbarrow_WickerTub", (.9, -1.0, 0), 35); put("FreightWagon_LowBed_RampDown", (-3.4, 5.4, 0), 12); put("CargoPallet_CollarsJars", (6.6, 1.0, 0), -20); put("RailCurve_FootCrossing", (-9.4, 9.0, 0), -8)
    shore(bumps(.02, -.02), (-18, 24, -9, 30), .3, grass=((-3, 8, -2.2, 7), (-6.5, .5, 3.8, 7), (-10, -4, 7, 11))); shot("trail_market", (-3.8, -5.6, 1.8), (1.6, 2.6, 1.0), 27, (1.4, .75, 0))
def harbour_rain():
    """Version 5: storm ferry, riverboat with rain curtains and hooded skiff at the quay; oar rack, upturned rowboat, rudder, sheeted wagon and pallet on it."""
    w = -.55; start(w, samples=36); put("PassengerFerry_StormCabin", (6.6, -2.55, w)); put("Riverboat_RainCurtains", (-6.2, -1.55, w)); put("FishingSkiff_SprayHood", (-2.4, -5.2, w), 12); put("OarRack_Roofed", (-1.6, 3.4, 0)); put("HarborRowboat_KeelUp", (2.6, 3.0, 0), 4); put("Rudder_CopperDropBlade", (-4.6, 2.0, 0), -30); put("FreightWagon_SheetedLoad", (9.6, 4.8, 0), 4); put("CargoPallet_SheetedRaised", (6.2, 2.4, 0), 8); put("Wheelbarrow_IronPan", (.2, 1.6, 0), 200); put("CargoPallet_SheetedRaised", (-7.6, 3.4, 0), -12)
    f = bumps(.02, -.03); shore(lambda X_, Y_: np.where(Y_ > .4, f(X_, Y_), -1.9), (-34, 40, -8, 30), .25, moss=.75, grass=((-60, 60, -60, 5.6),)); quay((-34, 0, 40, 0)); shot("harbour_rain", (-9.8, -13.2, 2.7), (.9, .2, .85), 27, (4.4, 1.5, 0))
def halt_rain():
    """Version 5: platforms with weather wall, glass pavilion, timetable pillar, sheeted rail wagon, hooded trolley, drain under the track and hooded switch lever; carts for wet days in front."""
    start(samples=36); plain(-8, -4); put("StationPlatform_WeatherWall", (0, 0, 0)); put("StationPlatform_WeatherWall", (4, 0, 0)); track(-8, -4); put("RailStraight_CrossDrain", (-4, -2.5, 0)); track(0, 12); put("RailSwitch_HoodedLever", (-14, -2.5, 0)); put("StationPavilion_RainGlass", (-4, 0, .80)); put("StationTimetable_HoodedPillar", (-.9, .25, .80)); put("LuggageTrolley_FoldingHood", (1.5, -.1, .80), 168); put("RailCarriage_SheetedWagon", (5.2, -2.5, 0)); put("TrailShelter_CrossWall", (-11.4, 4.2, 0), 8)
    put("PushCart_GlassCase", (-5.3, -6.4, 0), -12); put("Handcart_LiddedBox", (-.6, -6.7, 0), 8); shore(bumps(.02, -.02), (-26, 28, -14, 24), .3, moss=.8, grass=((-15, 13, -7.6, 3.2), (-14, -9, 2, 7))); shot("halt_rain", (-8.6, -10.0, 2.8), (.2, -1.0, 1.15), 27, (-2.7, -.6, .80))
def halt_old():
    """Version 6: platform with a timber infill, propped pavilion, timetable on a door, slatted van, trolley with odd wheels, short rails, shored curve and stub switch; old wagon and carts in front."""
    start(samples=36); plain(-8, -4, 4); put("StationPlatform_TimberInfill", (0, 0, 0)); track(-8, -4); put("RailStraight_ShortRails", (-4, -2.5, 0)); put("RailStraight_ShortRails", (0, -2.5, 0)); track(4, 8); put("RailCurve_ShoredRail", (8, -2.5, 0)); put("RailSwitch_OldStub", (-14, -2.5, 0)); put("StationPavilion_ProppedShakes", (-4.3, 0, .80)); put("StationTimetable_OldDoor", (2.9, .9, .80)); put("LuggageTrolley_OddWheels", (.6, -.3, .80), 12); put("RailCarriage_SlattedVan", (4.8, -2.5, 0)); put("FreightWagon_LadderSides", (-4.0, -6.6, 0), 6); put("Handcart_SpindleSides", (.6, -6.3, 0), -14)
    shore(bumps(.03, -.03), (-26, 28, -14, 24), .3, moss=.7, grass=((-15, 13.5, -7.8, 3.2),)); shot("halt_old", (-8.8, -10.6, 2.9), (.2, -1.0, 1.15), 27, (-1.6, -.2, .80))
def shore_old():
    """Version 6: sailing ferry, patchwork riverboat and splinted rowboat afloat; skiff on legs, oar bench, rudder in its frame, mended pallets, barrow, stall and the shelter under an old boat."""
    w = -.45; start(w, samples=36); put("PassengerFerry_PatchedSail", (10.5, -6.8, w), 158); put("Riverboat_PatchworkTunnel", (-3.6, -4.4, w), 14); put("HarborRowboat_Splinted", (2.6, -2.5, w), 200); put("FishingSkiff_OnLegs", (-3.4, 2.4, 0), 14); put("OarSet_MendingBench", (1.6, 5.0, 0), -6); put("Rudder_RepairFrame", (4.6, 3.6, 0), 10); put("CargoPallet_MendedStack", (7.6, 4.6, 0), -14); put("Wheelbarrow_MendedPlank", (1.6, 1.7, 0), 40); put("PushCart_CrutchLeg", (10.6, 5.4, 0), -6); put("TrailShelter_BoatRoof", (-5.4, 7.6, 0), 8)
    f = bumps(.03, -.03); shore(lambda X_, Y_: f(X_, Y_) - 1.6 * sstep(1.3, -4.6, Y_), (-34, 44, -16, 34), .25, moss=.55, grass=((-60, 60, -60, 1.6), (-7, 9.6, 0, 6.4), (-9, -2, 5, 9.4))); shot("shore_old", (-9.4, -10.8, 2.5), (2.0, .4, 1.25), 26, (3.1, 1.9, 0))
if __name__ == "__main__":
    for f in (ferry_landing, halt_waiting, trail_market, harbour_rain, halt_rain, halt_old, shore_old):
        if not PICK or f.__name__ in PICK: f()
