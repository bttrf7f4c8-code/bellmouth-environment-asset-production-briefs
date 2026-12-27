#!/usr/bin/env python3
"""Assembly pictures of Batch_049: shops under a deep arcade, on the quay and in an old repaired row.     python scenes.py [name,name]      Needs bpy.

The upper walls, the rooms behind the fronts, the plain walls behind the fittings and the paving in these pictures are stand-ins made for the picture; they are not part of the
delivery. The meshes come from source/Batch_049.blend; moving parts sit where the generator lists them. Writes previews/_assembly_<name>.png."""
import atexit, math, os, shutil, sys, tempfile
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector, Matrix, Euler
import generator as G, orra_core as core
from orra_arch_parts import Ctx, wall, key_seed, PLASTER
from orra_fittings import FR, frame, bx, FL, TIMBER, LIME, GRIT
ME = {}; Z = (0, 0, 1); X = (1, 0, 0); TEX = tempfile.mkdtemp(); atexit.register(shutil.rmtree, TEX, True)
for d in (f"{HERE}/textures",):
    for q in os.listdir(d): os.path.exists(f"{TEX}/{q}") or os.symlink(f"{d}/{q}", f"{TEX}/{q}")
QUICK = bool(os.environ.get("ORRA_QUICK")); OUT = os.environ.get("ORRA_SCENE_DIR", f"{HERE}/previews")
def start(w=1280, h=720, samples=16, threads=2, ground=-.40, street=-.15):
    if QUICK: w, h, samples = 800, 450, 6
    bpy.ops.wm.open_mainfile(filepath=f"{HERE}/source/Batch_049.blend"); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(w, h, samples, threads); s = bpy.context.scene; s.view_settings.exposure = .25; bpy.data.objects["PV_Ground"].location.z = ground; [setattr(bpy.data.objects[n], "hide_render", n != "PV_Figure") for n in ("PV_Figure", "PV_Cube1m")]; start.z = street
def angle(y): return Euler([math.radians(v) for v in y]).to_matrix().to_4x4() if isinstance(y, tuple) else Matrix.Rotation(math.radians(y), 4, "Z")
def one(desc, M): o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
def put(desc, at=(0, 0, 0), yaw=0., parts=True, turn=None, skip=()):
    """One mesh with its parts. turn = {part or (part, number): (axis, degrees)} replaces the pose of the previews; skip = parts to leave out."""
    M = Matrix.Translation(at) @ angle(yaw); one(desc, M); seen = {}
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()):
        k = seen.get(d, 0); seen[d] = k + 1; q = (turn or {}).get((d, k), (turn or {}).get(d))
        if d not in skip: one(d, M @ Matrix.Translation(p) @ (Matrix.Rotation(math.radians(q[1]), 4, Vector(q[0])) if q else angle(y)))
def mesh(ctx, name): o = bpy.data.objects.new(name, core.to_mesh(name, ctx.b, TEX)); bpy.context.scene.collection.objects.link(o)
def upper(L, H, style="plaster", at=(0, 0, 3.), v0=0.): ctx = Ctx(key_seed("upper", L, style)); wall(ctx, frame(at, (0, -1, 0)), L, v0, H, style, [], hulls=False); mesh(ctx, "Upper")
def inside(x0, x1, H=3., d=3.2, y0=.42):                    # plain rooms behind the fronts
    ctx = Ctx(3); b = ctx.b; bx(b, FL, x0 + .02, x1 - .02, y0, d, -.2, -.004, GRIT, 3, r=0); bx(b, FL, x0, x1, d, d + .1, 0, H, PLASTER, 4, r=0); bx(b, FL, x0, x1, .30, d, H - .05, H - .01, PLASTER, 5, r=0); [bx(b, FL, a, a + .05, y0, d, 0, H, PLASTER, 6, r=0) for a in (x0, x1 - .05)]; mesh(ctx, "Room%.1f" % x0)
def paving(x0, x1, y0, y1, z=-.15):
    ctx = Ctx(9); b = ctx.b; nx, ny = round((x1 - x0) / .62), round((y1 - y0) / .48); [bx(b, FL, x0 + (x1 - x0) * i / nx + .004, x0 + (x1 - x0) * (i + 1) / nx - .004, y0 + (y1 - y0) * j / ny + .004, y0 + (y1 - y0) * (j + 1) / ny - .004, z - .26, z, LIME, key_seed("pv", i, j), r=0) for i in range(nx) for j in range(ny)]; mesh(ctx, "Paving")
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = (*figure, start.z)
    s.render.filepath = f"{OUT}/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
def wall_with(L, H, style, opens=(), at=(0, 0, 0), v0=-.15): ctx = Ctx(key_seed("plain", L, style)); wall(ctx, frame(at, (0, -1, 0)), L, v0, H, style, list(opens), hulls=False); mesh(ctx, "Plain")
def warm(at, watt=45., r=.12): l = bpy.data.lights.new("Warm", "POINT"); l.energy, l.color, l.shadow_soft_size = watt, (1., .66, .36), r; o = bpy.data.objects.new("Warm", l); o.location = at; bpy.context.scene.collection.objects.link(o)          # lamp light, only for the picture
DEEP = {"JoinerArcade_Front": 1.75, "PantryArcade_Front": 2.1, "FishQuay_Front": .9, "StoreQuay_Front": .9, "FishMended_Front": .95}
def arcade(slices, fronts, turns=None, skip=(), up=1.0):
    """V4 fronts of 4 m with one arcade slice each, responds at the joints, a plain upper wall over the arcade."""
    for k, (a, n) in enumerate(zip(slices, fronts)): x = 4. * k; put(n, (x, 0, 0), turn=(turns or {}).get(n), skip=skip); put(a, (x, 0, 0)); inside(x, x + 4., y0=DEEP.get(n, .46), d=max(3.4, DEEP.get(n, 0) + 1.5)); put("ArcadePier_Respond", (x, 0, 0))
    L = 4. * len(fronts); put("ArcadePier_Respond", (L, 0, 0)); upper(L, up, "plaster", (0, -2.40, 3.)); paving(-1.2, L + 1.2, -7.0, -2.47); return L
def quay(names, turns=None, skip=()):
    """V5 fronts of 5 m with a pier of 0.50 m on either side of each: they follow each other every 5.50 m."""
    put("QuayPier_Battered", (.25, 0, 0)); x = .5
    for n in names: put(n, (x, 0, 0), turn=(turns or {}).get(n), skip=skip); inside(x, x + 5., y0=DEEP.get(n, .46), d=3.4); put("QuayPier_Battered", (x + 5.25, 0, 0)); x += 5.5
    upper(x, .9, "rubble"); paving(-1.2, x + 1.2, -4.6, -.05); return x
def mended(names, turns=None, skip=()):
    """V6 fronts of 4 m, brick and banded pilasters in turn."""
    for k, n in enumerate(names): x = 4. * k; put(n, (x, 0, 0), turn=(turns or {}).get(n), skip=skip); inside(x, x + 4., y0=DEEP.get(n, .46), d=3.4)
    for k in range(len(names) + 1): put(("MendedPilaster_Brick", "MendedPilaster_Banded")[k % 2], (4. * k, 0, 0))
    L = 4. * len(names); upper(L, .9, "plaster"); paving(-1.2, L + 1.2, -4.6, -.05); return L
def arcade_walk():
    start(); arcade(["ArcadeStone_4m"] * 4, ["SailArcade_Front", "HerbArcade_Front", "TeaArcade_Front", "TailorArcade_Front"]); put("CeilingSign_Yoke", (5.0, -1.0, 2.72), 90); put("CeilingSign_Yoke", (12.6, -1.0, 2.72), 90, parts=False); one("CeilingSign_BoardShaped", Matrix.Translation((12.6, -1.0, 2.57)) @ angle(90.)); put("BellLamp_Lantern", (2.6, -1.0, 2.72)); put("BellLamp_Lantern", (9.0, -1.0, 2.72)); [warm((x, -1.0, 2.2), 12., .05) for x in (2.6, 9.0)]
    put("SailArcade_CeilingRolls", (1.2, -.9, 2.72)); [put("TeaArcade_Stool", p) for p in ((8.75, -.55, 0), (9.75, -.62, 0))]; shot("arcade_walk", (-.9, -1.30, 1.55), (8.5, -.72, 1.40), 23, (7.2, -1.35))
def arcade_street():
    start(); arcade(["ArcadeIron_4m", "ArcadeIron_4m", "ArcadeTimber_4m", "ArcadeTimber_4m"], ["FishArcade_Front", "PantryArcade_Front", "PotteryArcade_Front", "JoinerArcade_Front"]); one("FishArcade_Catch", Matrix.Identity(4)); one("PantryArcade_GoodsWall", Matrix.Translation((4., 0, 0))); put("PotteryArcade_Ware", (8. + 2.70, 0, 0))
    put("JoinerArcade_PlankRack", (14., -1.1, 2.72)); shot("arcade_street", (-2.2, -8.8, 1.7), (7.2, -1.0, 1.45), 26, (6.2, -4.0))
def arcade_corner():                                       # brick and stone slices: tea room, bread case, cabin, booth between the piers
    start(); L = 16.; op = [dict(type="window", x0=1.25, x1=2.75, z0=.88, z1=2.18)]; wall_with(8., 3., "plaster", op); inside(0., 4.); put("BreadCase_Bench", (2., 0, 0)); put("RepairCabin_Body", (6., 0, 0)); [put("ArcadeBrick_4m", (4. * k, 0, 0)) for k in (0, 1)]; [put("ArcadeStone_4m", (4. * k, 0, 0)) for k in (2, 3)]; [put("RingDado_1m", (3. + k, 0, 0)) for k in range(1)]
    put("HerbArcade_Front", (8., 0, 0)); put("TailorArcade_Front", (12., 0, 0)); [inside(x, x + 4.) for x in (8., 12.)]; [put("ArcadePier_Respond", (x, 0, 0)) for x in (0., 8., 12., 16.)]; upper(L, 1.0, "brick", (0, -2.40, 3.)); paving(-1.2, L + 1.2, -7.0, -2.47); put("ArchFan_Awning", (14., -2.40, 1.77)); put("KeystoneNumber_52", (10., -2.40, 2.76)); put("KeystoneNumber_Blank", (14., -2.40, 2.76)); put("ArcadeBlind_Head", (10., -1.80, 2.72))
    shot("arcade_corner", (-1.8, -8.0, 1.65), (7.0, -1.2, 1.45), 26, (5.9, -3.7))
def quay_a(): start(); quay(["SailQuay_Front", "StoreQuay_Front", "HerbQuay_Front"]); shot("quay_a", (-2.4, -8.6, 1.7), (7.6, 0, 1.5), 26, (6.4, -2.6))
def quay_b(): start(); quay(["TailorQuay_Front", "FishQuay_Front", "TeaQuay_Front"], skip=("FishQuay_StormDoor",)); one("FishQuay_Catch", Matrix.Translation((6. + 1.32, .40, .905)) @ angle((8, 0, 0))); shot("quay_b", (18.6, -8.4, 1.7), (9.0, 0, 1.5), 26, (9.4, -2.8))
def quay_c():
    start(); quay(["PotteryQuay_Front", "JoinerQuay_Front"]); put("SignalBall_Iron", (5.75, -.31, 2.62)); shot("quay_c", (-1.6, -7.6, 1.6), (5.8, 0, 1.55), 25, (4.6, -2.4))
def mended_a(): start(); mended(["SailMended_Front", "StoreMended_Front", "HerbMended_Front", "TailorMended_Front"], {"HerbMended_Front": {"HerbMended_DoorLeaf": (Z, -72)}}); shot("mended_a", (-1.8, -7.6, 1.7), (6.8, 0, 1.45), 26, (6.4, -2.2))
def mended_b(): start(); mended(["FishMended_Front", "TeaMended_Front", "PotteryMended_Front", "JoinerMended_Front"]); put("PotteryMended_Ware", (11.9, -.75, -.15)); shot("mended_b", (17.6, -7.6, 1.7), (9.0, 0, 1.45), 26, (7.4, -2.3))
def landing():                                             # free-standing pieces on the quay
    start(street=0., ground=0.); put("RepairDeckhouse_Body", (0, 0, 0)); put("HalfBoat_Booth", (3.1, .5, 0), 12); put("CoopQuay_Counter", (6.2, .4, 0)); wall_with(5.2, 3.2, "rubble", (), (4.6, 1.8, 0), 0.); put("SeaCase_Body", (8.8, 1.8, .95)); put("PortholeNumber_9", (9.4, 1.8, 2.25)); put("RepairWagon_Body", (-4.2, 1.4, 0), 14); shot("landing", (-3.4, -7.4, 1.7), (2.4, .4, 1.15), 27, (1.6, -1.5))
def awnings():
    start(); L = 16.; op = [dict(type="window", x0=1.0, x1=3.6, z0=.9, z1=2.5), dict(type="window", x0=5.2, x1=7.8, z0=.9, z1=2.5), dict(type="window", x0=9.35, x1=11.05, z0=.8, z1=2.1), dict(type="window", x0=12.7, x1=15.3, z0=.9, z1=2.5)]; wall_with(L, 3.7, "plaster", op); inside(0., 8.); inside(8., 16.); paving(-1.2, L + 1.2, -4.6, -.05)
    put("SlideShade_Frame", (2.3, 0, 2.85)); put("TinStripe_Awning", (6.5, 0, 2.75)); put("FoldHood_Irons", (10.2, 0, 2.22)); put("MendedStripes_Awning", (14.0, 0, 2.80)); shot("awnings", (-1.6, -7.0, 1.55), (7.2, 0, 1.75), 26, (8.6, -1.9))
def fittings():
    start(); L = 12.; op = [dict(type="window", x0=1.28, x1=2.72, z0=.98, z1=2.14), dict(type="opening", x0=9.48, x1=10.52, z0=0., z1=2.16)]; wall_with(L, 3.5, "plaster", op); inside(0., 6.); inside(6., 12.); paving(-1.2, L + 1.2, -4.6, -.05); put("BreadStorm_Frame", (2., 0, 0)); put("BreadMended_Frame", (10., 0, 0)); put("SparSign_Bracket", (3.7, 0, 2.95)); put("KneeSign_Bracket", (8.7, 0, 2.35)); [put("ScaleTiles_1m", (x, 0, .30)) for x in (3.4, 4.4)]
    put("PortholeNumber_9", (4.15, 0, 1.75)); put("SeaCase_Body", (5.35, 0, .95)); put("RackCase_Body", (7.1, 0, -.15)); [put("ChevronTiles_" + k, (x, 0, .30)) for k, x in (("A1m", 7.9), ("B1m", 11.0))]; put("PatchedNumber_48", (8.35, 0, 1.70)); put("SignalArm_Lamp", (11.3, 0, 2.25)); put("SignalBall_Iron", (.75, 0, 2.30)); shot("fittings", (2.0, -6.9, 1.55), (6.0, 0, 1.5), 24, (6.35, -1.6))
def hall():                                                # inside the supply cooperative: bins under the counter, the counter made of three others, shelves of crates
    start(street=0., ground=0.); ctx = Ctx(5); b = ctx.b; bx(b, FL, -4.6, 6.6, 1.9, 2.0, 0, 3.4, PLASTER, 5, r=0); bx(b, FL, -4.6, -4.5, -5., 1.9, 0, 3.4, PLASTER, 6, r=0); mesh(ctx, "Hall"); put("CoopArcade_Counter", (-2.2, 0, 0)); put("CoopMended_Counter", (3.0, -.2, 0)); put("CoopMended_CrateShelf", (2.6, 1.9, 0)); put("ArcadeBooth_Screen", (-2.4, 1.75, 0), parts=False); shot("hall", (-3.2, -4.6, 1.65), (1.2, .3, .95), 25, (.6, -.9))
SCENES = dict(arcade_walk=arcade_walk, arcade_street=arcade_street, arcade_corner=arcade_corner, quay_a=quay_a, quay_b=quay_b, quay_c=quay_c, mended_a=mended_a, mended_b=mended_b, landing=landing, awnings=awnings, fittings=fittings, hall=hall)
if __name__ == "__main__":
    for n in PICK or SCENES: SCENES[n]()
