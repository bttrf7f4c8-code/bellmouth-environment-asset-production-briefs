#!/usr/bin/env python3
"""Assembly pictures of Batch_018: the finished meshes in walls built with the wall code of Batch_005.     python scenes.py [name,name]      Needs bpy.

Upper walls, floors and side walls in these pictures are stand-ins made for the picture; they are not part of the delivery. The meshes come from the source .blend files of this
batch and of Batch_008 (doors, windows, roof) and sit on the connection points of the manifest. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
import generator as G, orra_core as core
from orra_arch_parts import Ctx, wall, surround, key_seed, PLASTER
from orra_fittings import FR, frame, bx, FL, I3, TIMBER, LIME, GRIT
ME = {}
def load(batch, names=None):
    """Meshes of a finished batch, by their name without the row number."""
    have = set(bpy.data.objects)
    with bpy.data.libraries.load(f"{os.path.dirname(HERE)}/{batch}/source/{batch}.blend", link=False) as (src, dst): dst.objects = [n for n in src.objects if n.startswith("ORRA-") and (names is None or n.split("_", 1)[1] in names)]
    for o in dst.objects:
        if o is not None and o.type == "MESH": ME[o.name.split("_", 1)[1].split(".")[0]] = o.data
    for o in [q for q in bpy.data.objects if q not in have]: bpy.data.objects.remove(o)
def start(w=1280, h=720, samples=16, threads=2, more=()):
    bpy.ops.wm.open_mainfile(filepath=f"{HERE}/source/Batch_018.blend"); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    for batch, names in more: load(batch, names)
    core.setup_render(w, h, samples, threads); s = bpy.context.scene; s.view_settings.exposure = .25; bpy.data.objects["PV_Ground"].location.z = G.ZS; [setattr(bpy.data.objects[n], "hide_render", n != "PV_Figure") for n in ("PV_Figure", "PV_Cube1m")]
def put(desc, at=(0, 0, 0), yaw=0., parts=True, turn=None, mirror=False, roll=0.):
    """One mesh and its moving parts. turn = {part: extra (axis, degrees)}; mirror = scale X -1."""
    from mathutils import Matrix, Euler
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(math.radians(roll), 4, "Y") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()):
        q = (turn or {}).get(d); L = Matrix.Translation(p) @ (Euler([math.radians(v) for v in y]).to_matrix().to_4x4() if isinstance(y, tuple) else Matrix.Rotation(math.radians(y), 4, "Z"))
        if q: L = Matrix.Translation(p) @ Matrix.Rotation(math.radians(q[1]), 4, Vector(q[0]))
        c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ L
def mesh(ctx, name): o = bpy.data.objects.new(name, core.to_mesh(name, ctx.b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
def op(x, w, h, kind="window", sill=0., rise=0.): d = dict(type=kind, x0=x - w / 2, x1=x + w / 2, z0=sill, z1=sill + h); d.update({"arch": rise} if rise else {}); return d
def facade(name, L, H, ops, style="plaster", v0=-.15, at=(0, 0, 0), normal=(0, -1, 0), trims=(), ztop=None):
    ctx = Ctx(key_seed("scene", name)); fr = frame(at, normal); wall(ctx, fr, L, v0, H, style, ops, ztop=ztop, hulls=False)
    for o, t in zip(ops, trims): surround(ctx, fr, o, t) if t != "none" else None
    mesh(ctx, "W_" + name)
def box_house(name, x0, x1, y0, y1, H, style="plaster", ops=(), trims=(), z0=-.15, floor=True):
    facade(name + "f", x1 - x0, H, list(ops), style, z0, (x0, y0, 0), (0, -1, 0), trims); facade(name + "r", y1 - y0, H, [], style, z0, (x1, y0, 0), (1, 0, 0)); facade(name + "l", y1 - y0, H, [], style, z0, (x0, y1, 0), (-1, 0, 0)); facade(name + "b", x1 - x0, H, [], style, z0, (x1, y1, 0), (0, 1, 0))
    if floor: ctx = Ctx(3); bx(ctx.b, FL, x0 + .1, x1 - .1, y0 + .1, y1 - .1, z0 - .05, 0, GRIT, 3, r=0); mesh(ctx, "F_" + name)
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = (*figure, G.ZS)
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
Z = (0, 0, 1); X = (1, 0, 0); WIN = ("CasementWindow_Frame", "CasementWindow_LeafLeft", "CasementWindow_LeafRight", "PlankDoor_Frame", "PlankDoor_Leaf", "ClayGableRoof_Bay4m", "ClayGableRoof_GableEnd", "TownDoor_ArchedFrame", "TownDoor_Leaf", "RidgeCap_CrestedStrip2m", "RidgeCap_EndFinial")
def parts8():                                              # moving parts of Batch_008 pieces, placed by the connection points in its manifest
    import json
    for a in json.load(open(f"{os.path.dirname(HERE)}/Batch_008/manifest.json"))["assets"]:
        n = a["name"].split("_", 1)[1]; c = {q["name"]: q["pos_m"] for q in a["snap"]["connections"]}
        if n == "CasementWindow_Frame": G.PARTS[n] = [("CasementWindow_LeafLeft", c["hinge_left"], 0), ("CasementWindow_LeafRight", c["hinge_right"], 0)]
        if n in ("PlankDoor_Frame", "TownDoor_ArchedFrame"): G.PARTS[n] = [(n.split("_")[0] + "_Leaf", c["hinge"], 0)]
def inside(L, d=3.2, H=3.0):                               # floor, back wall and ceiling behind the shop bays
    ctx = Ctx(3); bx(ctx.b, FL, .02, L - .02, .30, d, -.2, 0, GRIT, 3, r=0); bx(ctx.b, FL, .0, L, d, d + .1, 0, H, PLASTER, 4, r=0); bx(ctx.b, FL, .0, L, .30, d, H - .05, H - .01, PLASTER, 5, r=0); mesh(ctx, "Inside")
def upper(L, style="plaster", H=2.7, roof=True):           # upper storey with Batch_008 windows, side walls and clay roof
    n = int(L // 4); ops = [op(4 * k + q, 1., 1.3, "window", .9) for k in range(n) for q in (1.1, 2.9)]; facade("up", L, H, ops, style, 0., (0, 0, 3.), trims=("stone",) * len(ops)); facade("upr", 8., 3. + H, [], style, -.15, (L, 0, 0), (1, 0, 0)); facade("upl", 8., 3. + H, [], style, -.15, (0, 8., 0), (-1, 0, 0))
    for o in ops: put("CasementWindow_Frame", ((o["x0"] + o["x1"]) / 2, 0, 3.9))
    if roof: [put("ClayGableRoof_Bay4m", (4 * k, 0, 3. + H)) for k in range(n)]; put("ClayGableRoof_GableEnd", (0, 0, 3. + H)); put("ClayGableRoof_GableEnd", (L, 8, 3. + H), 180)
def bays(names, corner=True):
    for k, n in enumerate(names): put(n, (4 * k, 0, 0), turn=OPEN.get(n))
    [put("StonePilaster_Mid", (4 * k, 0, 0)) for k in range(1, len(names))]
    if corner: put("StonePilaster_Corner", (0, 0, 0)); put("StonePilaster_Corner", (4 * len(names), 0, 0), 90)
OPEN = dict(SailMerchant_Front=dict(SailMerchant_DoorLeaf=(Z, -70)), Apothecary_Front=dict(Apothecary_DoorLeaf=(Z, -40)), Tailor_Front=dict(Tailor_DoorLeaf=(Z, -25)))
def street_a():
    start(more=[("Batch_008", WIN)]); parts8(); bays(("SailMerchant_Front", "ProvisionsStore_Front", "Apothecary_Front")); upper(12.); inside(12.); shot("street_a", (2.2, -10.5, 1.6), (6.0, 0, 2.6), 26, (7.2, -1.9))
def street_b():
    start(more=[("Batch_008", WIN)]); parts8(); bays(("Tailor_Front", "TeaHouse_Front", "PotteryShop_Front")); put("TownDoor_ArchedFrame", (10.91, 0, 0)); upper(12., "rubble"); inside(12.); shot("street_b", (10.4, -10.5, 1.6), (6.0, 0, 2.5), 26, (3.9, -2.2))
def workshops():
    start(more=[("Batch_008", WIN)]); parts8(); bays(("CarpenterShop_Front", "FishStall_Front")); put("PlankDoor_Frame", (4.92, 0, 0)); upper(8.); inside(8.); put("ToolKiosk_Body", (10.6, .6, G.ZS)); shot("workshops", (1.6, -9.4, 1.6), (5.6, 0, 2.1), 27, (6.9, -1.5))
def wall_parts():
    start(more=[("Batch_008", WIN)]); parts8(); ops = [op(1.9, 1.6, 1.3, "window", .95), op(5.0, 1.0, 1.3, "window", .9), op(7.9, 1.12, 2.24, "door")]; facade("parts", 9.4, 3.6, ops, "plaster", trims=("none", "none", "stone")); inside(9.4, H=3.6)
    put("BakerWindow_Hatch", (1.9, 0, .95)); put("DisplayShelf_Case", (5., 0, .9)); put("PlankDoor_Frame", (7.9, 0, 0)); put("ShiftIndicator_Box", (6.95, 0, 1.95)); put("NumberPlaque_Relief", (8.95, 0, 1.75)); put("SignBracket_Timber", (3.62, 0, 2.15)); [put("TileBorder_1m", (4. + k, 0, 2.42)) for k in range(2)]; put("TileBorder_End", (6., 0, 2.42)); put("TileBorder_End", (4., 0, 2.68), roll=180); put("StripedAwning_Dome", (7.9, 0, 2.46)); shot("wall_parts", (3.2, -7.6, 1.6), (4.75, 0, 1.55), 27, (6.3, -1.0))
def awning():
    start(more=[("Batch_008", WIN)]); parts8(); ops = [op(1.1, 1., 1.3, "window", .9), op(2.9, 1., 1.3, "window", .9), op(5.4, 1.12, 2.24, "door")]; facade("aw", 7., 3.7, ops, "brick", trims=("stone",) * 3); inside(7., H=3.7)
    [put("CasementWindow_Frame", (x, 0, .9), turn=dict(CasementWindow_LeafLeft=(Z, -80)) if x < 2 else None) for x in (1.1, 2.9)]; put("PlankDoor_Frame", (5.4, 0, 0)); put("RetractAwning_Box", (2., 0, 2.95)); put("StripedAwning_Dome", (5.4, 0, 2.62)); put("NumberPlaque_Blank", (6.4, 0, 1.7)); put("SignBracket_Timber", (4.25, 0, 2.3)); shot("awning", (6.1, -6.4, 1.6), (3.3, 0, 1.7), 27, (3.9, -1.5))
def market():
    start(more=[("Batch_008", WIN)]); parts8(); facade("mk", 9., 3.4, [], "rubble"); put("VendorBooth_Hooped", (1.9, -2.3, G.ZS)); put("ToolKiosk_Body", (5.0, -2.6, G.ZS)); put("CoopCounter_Body", (8.1, -1.8, G.ZS)); shot("market", (4.6, -9.4, 1.6), (4.9, -1.6, 1.1), 28, (3.5, -3.2))
# ---------------------------------------------------------------- the construction kit (0221 to 0240): nothing in these pictures but delivered meshes and the ground
def run(names, at, yaw, z=0.):                             # panels side by side along a wall; yaw 0 front, 90 right, 180 back, -90 left
    a = math.radians(yaw); [put(n, (at[0] + 2 * k * math.cos(a), at[1] + 2 * k * math.sin(a), z), yaw) for k, n in enumerate(names) if n]
def kit_roof(nx, z=3., x0=0., y0=0., eaves=True):          # gable roof over a house 4 m deep: gables, panels, eaves, verges and ridge
    L = 2 * nx
    for x, m in ((x0, False), (x0 + L, True)):             # left and right gable, two halves each, the second one mirrored; verges
        put("GablePanel_2m", (x, y0 + (0 if m else 4), z), 90 if m else -90); put("GablePanel_2m", (x, y0 + (4 if m else 0), z), 90 if m else -90, mirror=True)
        for n in ("", "Eave"): put("RoofVerge_" + ("Right" if m else "Left") + n, (x, y0, z)); put("RoofVerge_" + ("Left" if m else "Right") + n, (x, y0 + 4, z), 180)
        put("RidgeJoint_End", (x, y0 + 2, z + 1.5), 180 if m else 0)
    for k in range(nx):
        for n in ("RoofPanel_2m", "EaveExtension_2m"): put(n, (x0 + 2 * k, y0, z)); put(n, (x0 + 2 * k + 2, y0 + 4, z), 180)
        put("RidgeJoint_2m", (x0 + 2 * k, y0 + 2, z + 1.5))
def posts(pts, z=0., name="CornerPost_3m"): [put(name, (x, y, z), w) for x, y, w in pts]
def ground(z): bpy.data.objects["PV_Ground"].location.z = z; bpy.data.objects["PV_Figure"].location.z = z; G.ZS = z
def house_4x6():                                           # house 6 x 4 m on a raised timber floor
    [put("FloorPanel_2m", (2 * i, 2 * j, 0)) for i in range(3) for j in range(2)]; [put("FloorPanel_Footing", (2 * i, 2 * j, 0)) for i in range(4) for j in range(3)]; run(["WindowWall_2m", "DoorwayWall_2m", "WindowWall_2m"], (0, 0), 0); run(["FullWall_2m", "WindowWall_2m"], (6, 0), 90)
    run(["FullWall_2m"] * 3, (6, 4), 180); run(["WindowWall_2m", "FullWall_2m"], (0, 4), -90); posts([(0, 0, 0), (6, 0, 90), (6, 4, 180), (0, 4, -90)]); put("FoundationRamp_2m", (2, 0, 0)); kit_roof(3)
def kit_house(): start(); ground(-.5); house_4x6(); shot("kit_house", (-3.8, -8.4, 1.5), (2.7, 1.2, 1.75), 28, (5.3, -2.2))
def kit_upper():                                           # stone ground floor, timber storey with balcony, outside stair, workshop with a cut corner
    start(); ground(-.01); put("FoundationTile_4m", (0, 0, 0)); run(["StoneWall_2m", "StoneWall_2m"], (0, 0), 0); run(["StoneWall_2m"] * 2, (4, 0), 90); run(["StoneWall_2m"] * 2, (4, 4), 180); run(["StoneWall_2m"] * 2, (0, 4), -90); posts([(0, 0, 0), (4, 0, 90), (4, 4, 180), (0, 4, -90)], name="StoneWall_CornerPier")
    [put("FloorPanel_2m", (2 * i, 2 * j, 3.)) for i in range(2) for j in range(2)]; run(["DoorwayWall_2m", "WindowWall_2m"], (0, 0), 0, 3.); run(["FullWall_2m", "WindowWall_2m"], (4, 0), 90, 3.); run(["FullWall_2m"] * 2, (4, 4), 180, 3.); run(["FullWall_2m"] * 2, (0, 4), -90, 3.); posts([(0, 0, 0), (4, 0, 90), (4, 4, 180), (0, 4, -90)], 3.); kit_roof(2, 6.)
    put("BalconyModule_2m", (0, 0, 3.), parts=False); put("BalconyModule_2m", (2, 0, 3.), parts=False); put("BalconyModule_EndRail", (4, 0, 3.), mirror=True); [put("StairModule_2m", (-4 + 2 * k, 0, 1.5 * k), -90, parts=False) for k in (0, 1)]; [put("StairModule_Rail", (-4 + 2 * k, -1., 1.5 * k), -90, mirror=True) for k in (0, 1)]
    x = 4.; put("AngledCorner_Wall", (x + 4, 0, 0), 90); put("FloorPanel_2m", (x, 0, 3.)); put("AngledCorner_Floor", (x + 4, 0, 3.), 90); [put("FloorPanel_2m", (x + 2 * i, 2, 3.)) for i in (0, 1)]; run(["DoorwayWall_2m"], (x, 0), 0); run(["WindowWall_2m"], (x + 4, 2), 90); run(["FullWall_2m"] * 2, (x + 4, 4), 180)
    shot("kit_upper", (-2.2, -11.8, 1.7), (2.7, 0, 3.15), 25, (4.6, -3.2))
def kit_yard():                                            # yard with gate, fence, stone wall, work bay, store and lookout
    start(); ground(0.); put("SettlementGate_4m", (0, 0, 0)); [put("FenceSection_2m", (-2 * k - 2, 0, 0), parts=False) for k in range(3)]; put("FenceSection_EndPost", (0, 0, 0)); [put("PerimeterWall_2m", (4 + 2 * k, 0, 0)) for k in range(4)]; [put("PerimeterWall_EndPier", (x, 0, 0)) for x in (4.3, 12.)]
    put("WorkspaceBay_4m", (5.2, 4.2, 0)); put("LookoutDeck_2m", (-5.4, 5.2, 0)); [put("StairModule_2m", (-5.4 + .5, 1.2 + 2 * k, 1.5 * k), parts=False) for k in (0, 1)]; [(put("StairModule_Rail", (-4.9, 1.2 + 2 * k, 1.5 * k)), put("StairModule_Rail", (-3.9, 1.2 + 2 * k, 1.5 * k), mirror=True)) for k in (0, 1)]; put("LookoutDeck_StairTrestle", (-4.9, 3.2, 0))
    run(["FullWall_2m", "FullWall_2m"], (-.6, 8.), 0); [put("LeanToStore_2m", (-.6 + 2 * k, 8., 0), parts=False) for k in (0, 1)]; put("LeanToStore_Side", (-.6, 8., 0)); put("LeanToStore_Side", (3.4, 8., 0), mirror=True); put("LeanToStore_Firewood", (.4, 7.6, .147)); put("LeanToStore_Firewood", (2.4, 7.6, .147), mirror=True)
    shot("kit_yard", (1.2, -8.2, 2.9), (1.9, 3.5, 1.5), 24, (2.6, -1.6))
SCENES = dict(street_a=street_a, street_b=street_b, workshops=workshops, wall_parts=wall_parts, awning=awning, market=market, kit_house=kit_house, kit_upper=kit_upper, kit_yard=kit_yard)
if __name__ == "__main__":
    for n in PICK or SCENES: SCENES[n]()
