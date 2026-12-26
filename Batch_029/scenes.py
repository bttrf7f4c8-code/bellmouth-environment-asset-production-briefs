#!/usr/bin/env python3
"""Assembly pictures of Batch_029: the shop fronts in rows with pilasters, together with fronts of Batch_018.     python scenes.py [name,name]      Needs bpy.

The upper walls, the floors and rooms behind the fronts and the paving in these pictures are stand-ins made for the picture; they are not part of the delivery. The meshes come from
source/Batch_029.blend and source/Batch_018.blend of the neighbour folder; moving parts sit where the generator lists them. Writes previews/_assembly_<name>.png."""
import atexit, math, os, shutil, sys, tempfile
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector, Matrix, Euler
import generator as G, orra_core as core
from orra_arch_parts import Ctx, wall, key_seed, PLASTER
from orra_fittings import FR, frame, bx, FL, TIMBER, LIME, GRIT
ME = {}; Z = (0, 0, 1); X = (1, 0, 0); TEX = tempfile.mkdtemp(); atexit.register(shutil.rmtree, TEX, True)
for d in (f"{HERE}/textures", f"{os.path.dirname(HERE)}/Batch_018/textures"):
    for q in os.listdir(d): os.path.exists(f"{TEX}/{q}") or os.symlink(f"{d}/{q}", f"{TEX}/{q}")
def load(batch, names=None):
    """Meshes of a finished batch, by their name without the row number."""
    have = set(bpy.data.objects)
    with bpy.data.libraries.load(f"{os.path.dirname(HERE)}/{batch}/source/{batch}.blend", link=False) as (src, dst): dst.objects = [n for n in src.objects if n.startswith("ORRA-") and (names is None or n.split("_", 1)[1] in names)]
    for o in dst.objects:
        if o is not None and o.type == "MESH": ME[o.name.split("_", 1)[1].split(".")[0]] = o.data
    for o in [q for q in bpy.data.objects if q not in have]: bpy.data.objects.remove(o)
def start(w=1280, h=720, samples=16, threads=2, more=(), ground=-.40, street=-.15):
    bpy.ops.wm.open_mainfile(filepath=f"{HERE}/source/Batch_029.blend"); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    for batch, names in more: load(batch, names)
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
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
def row(names, post="RoundPilaster", turns=None, skip=(), up=.9, style="plaster"):
    """Fronts side by side (3, 4 or 7 m), a pilaster on every joint, corner pieces at both ends, a plain wall above. Returns the total length."""
    x = 0.; turns = turns or {}; put(post + "_Corner", (0, 0, 0))
    for n in names:
        L = 7. if n in WIDE else 3. if n in NARROW else 4.; put(n, (x, 0, 0), turn=turns.get(n), skip=skip); inside(x, x + L, y0=1.7 if n in DEEP else .46, d=3.4); x += L; put(post + ("_Mid" if n is not names[-1] else "_Corner"), (x, 0, 0), 0 if n is not names[-1] else 90)
    upper(x, up, style); paving(-1.2, x + 1.2, -4.2, -.05); return x
WIDE = {"SailMarket_Front", "MarketStore_Front", "BakeryFront_Front", "Dispensary_Front", "Drapery_Front", "FishHall_Front", "TeaConservatory_Wall", "PotteryYard_Front", "JoineryYard_Front"}
NARROW = {"SailLane_Front", "PantryLane_Front", "HerbLane_Front", "TailorLane_Front", "FishNiche_Front", "TeaLane_Front", "PotteryLane_Front", "JoinerLane_Front"}; DEEP = {"Drapery_Front", "TailorLane_Front"}
def lane_a(): start(); row(["PantryLane_Front", "SailLane_Front", "TailorLane_Front", "HerbLane_Front"]); shot("lane_a", (-1.4, -6.4, 1.6), (5.4, 0, 1.45), 26, (3.4, -1.5))
def lane_b(): start(); row(["TeaLane_Front", "FishNiche_Front", "PotteryLane_Front", "JoinerLane_Front"], turns={"PotteryLane_Front": {"PotteryLane_DoorLeaf": (Z, -70)}}); shot("lane_b", (13.4, -6.4, 1.6), (6.6, 0, 1.45), 26, (8.6, -1.6))
def market_a(): start(); row(["MarketStore_Front", "SailMarket_Front"], "PanelPier"); shot("market_a", (-1.8, -8.6, 1.7), (6.6, 0, 1.5), 26, (7.4, -2.4))
def market_b(): start(); row(["Dispensary_Front", "BakeryFront_Front"], "PanelPier", turns={"BakeryFront_Front": {"BakeryFront_DoorLeaf": (Z, -60)}}); shot("market_b", (15.6, -8.2, 1.7), (7.4, 0, 1.5), 26, (6.9, -2.2))
def market_c(): start(); row(["Drapery_Front", "FishHall_Front"], "PanelPier"); shot("market_c", (-1.6, -8.4, 1.7), (6.8, 0, 1.5), 26, (6.6, -2.4))
def market_d(): start(); row(["PotteryYard_Front", "TeaConservatory_Wall"], "PanelPier"); shot("market_d", (15.4, -8.6, 1.8), (7.2, 0, 1.5), 26, (7.0, -2.6))
def warm(at, watt=45., r=.12): l = bpy.data.lights.new("Warm", "POINT"); l.energy, l.color, l.shadow_soft_size = watt, (1., .66, .36), r; o = bpy.data.objects.new("Warm", l); o.location = at; bpy.context.scene.collection.objects.link(o)          # room lamp behind a front, only for the picture
def bakery(): start(); row(["BakeryFront_Front"], "RoundPilaster"); warm((2.9, 1.0, 2.35)); warm((3.42, 2.05, 1.15), 6., .05); shot("bakery", (1.7, -3.7, 1.55), (3.7, .6, 1.30), 24, None)
def family():                                              # the same trade three times: 0562 (3 m), 0062 of Batch_018 (4 m), 1062 (7 m)
    start(more=[("Batch_018", None)]); n = "ProvisionsStore_"; G.PARTS[n + "Front"] = [(n + "Glass", (0, 0, 0), 0), (n + "DoorLeft", (1.462, .994, 0), 0), (n + "DoorRight", (2.538, .994, 0), 0)]; DEEP.add(n + "Front"); row(["PantryLane_Front", n + "Front", "MarketStore_Front"], "StonePilaster"); shot("family", (-1.0, -8.6, 1.7), (6.6, 0, 1.45), 25, (6.2, -2.4))
def square():
    start(street=0., ground=0.); put("RepairPavilion_Body", (0, 0, 0)); put("LashedBooth_Frame", (-5.4, 1.2, 0)); put("GallowsSign_Post", (2.9, -1.9, 0), -20); put("LeanBooth_Frame", (6.2, 2.4, 0)); put("GrinderCabin_Body", (8.7, 2.4, 0)); upper(6.6, 3.4, "rubble", (4.4, 2.4, 0.), -.15); shot("square", (-3.6, -8.2, 1.7), (1.4, 0, 1.45), 26, (-2.6, -1.6))
def fittings():                                            # small wall pieces of both versions on a plain wall
    start(); L = 11.; upper(L, 3.6, "plaster", (0, 0, 0), -.15); paving(-1.2, L + 1.2, -4.2, -.05)
    put("LatticeAwning_Box", (1.35, 0, 2.70)); put("WedgeAwning_Striped", (3.55, 0, 2.55)); put("LiftCase_Case", (3.0, 0, .75)); put("BladeSign_Upright", (4.75, 0, 2.75)); put("TurnShade_Lamp", (2.45, 0, 2.1)); put("NichePlaque_Seven", (4.05, 0, 1.75)); [put("TileBand_1m", (x, 0, .72)) for x in (.4, 1.4)]
    put("StepVitrine_Cabinet", (7.2, 0, 0)); put("HoodPlaque_136", (9.62, 0, 2.05)); put("TripleShift_Lamp", (10.50, 0, 2.15)); [put("TileFrieze_1m", (8.7 + k, 0, .55)) for k in (0, 1)]; put("TileFrieze_EndLeft", (8.7, 0, .55)); put("TileFrieze_EndRight", (10.7, 0, .55)); shot("fittings", (2.6, -6.6, 1.55), (5.5, 0, 1.5), 25, (5.5, -1.4))
def awnings():                                             # wide awnings: elbow arms and gablets
    start(); L = 14.; upper(L, 3.8, "brick", (0, 0, 0), -.15); paving(-1.2, L + 1.2, -4.6, -.05); put("ShaftAwning_Rail", (3.4, 0, 2.70)); put("GabletAwning_Frame", (10.3, 0, -.15)); shot("awnings", (-1.2, -6.6, 1.5), (6.2, 0, 1.9), 25, (5.9, -2.4))
def hall():                                                # supply hall inside: counter, lockers, queue rail; small lane counter
    start(street=0., ground=0.); ctx = Ctx(5); b = ctx.b; bx(b, FL, -4.6, 6.4, 1.9, 2.0, 0, 3.4, PLASTER, 5, r=0); bx(b, FL, -4.6, -4.5, -5., 1.9, 0, 3.4, PLASTER, 6, r=0); mesh(ctx, "Hall"); put("SupplyHall_Counter", (0, 0, 0)); put("SupplyHall_LockerWall", (-1.2, 1.9, 0)); put("SupplyHall_QueueRail", (-.6, -1.6, 0)); put("CoopHutch_Counter", (4.7, .5, 0)); shot("hall", (3.6, -5.2, 1.7), (.6, .2, .95), 25, (2.9, -1.5))
SCENES = dict(lane_a=lane_a, lane_b=lane_b, market_a=market_a, market_b=market_b, market_c=market_c, market_d=market_d, bakery=bakery, family=family, square=square, fittings=fittings, awnings=awnings, hall=hall)
if __name__ == "__main__":
    for n in PICK or SCENES: SCENES[n]()
