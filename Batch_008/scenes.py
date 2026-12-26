#!/usr/bin/env python3
"""Assembly pictures of Batch_008: the finished meshes in walls built with the wall code of Batch_005.     python scenes.py [name,name]      Needs bpy.

Walls, floors and openings in these pictures are stand-ins made for the picture; they are not part of the delivery. The meshes come from source/Batch_008.blend and sit on
the connection points of the manifest, so the pictures also show how the parts go together. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector
import generator as G, orra_core as core
from orra_arch_parts import Ctx, wall, surround, key_seed, PLASTER
from orra_fittings import FR, frame, bx, FL, I3, TIMBER, LIME, GRIT
ME = {}
def start(w=1280, h=720, samples=16, threads=2):
    bpy.ops.wm.open_mainfile(filepath=f"{HERE}/source/Batch_008.blend"); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    core.setup_render(w, h, samples, threads); s = bpy.context.scene; s.view_settings.exposure = .25; bpy.data.objects["PV_Ground"].location.z = G.ZS; [setattr(bpy.data.objects[n], "hide_render", n != "PV_Figure") for n in ("PV_Figure", "PV_Cube1m")]
def put(desc, at=(0, 0, 0), yaw=0., parts=True, turn=None, mirror=False):
    """One mesh and its moving parts. turn = {part: extra (axis, degrees)}; mirror = scale X -1."""
    from mathutils import Matrix
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()):
        q = (turn or {}).get(d); L = Matrix.Translation(p) @ Matrix.Rotation(math.radians(y), 4, "Z")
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
Z = (0, 0, 1); X = (1, 0, 0)
DOOR = dict(PlankDoor_Leaf=(Z, -70))
def doors():
    start(); ops = [op(1.7, 1.12, 2.24, "door"), op(4.7, 1.2, 2.4, "door", 0, .6), op(8.0, 2.0, 2.5, "double_door")]; facade("doors", 9.8, 3.2, ops, "plaster", trims=("none", "stone", "none")); mesh_floor(9.8)
    put("CarvedDoorFrame", (1.7, 0, 0)); put("PlankDoor_Frame", (1.7, 0, 0), turn=DOOR); put("TownDoor_ArchedFrame", (4.7, 0, 0)); put("StoneDoorFrame_Recessed", (8., 0, 0)); put("PlankDoor_Frame", (8., .065, 0)); shot("doors", (1.6, -7.4, 1.6), (4.9, 0, 1.4), 30, (6.3, -.8))
def mesh_floor(L, d=3.): ctx = Ctx(3); bx(ctx.b, FL, 0, L, .28, d, -.2, 0, GRIT, 3, r=0); bx(ctx.b, FL, 0, L, d, d + .1, 0, 3.2, PLASTER, 4, r=0); mesh(ctx, "Floor")
def workshop():
    start(); ops = [op(1.9, 2., 2.5, "double_door"), op(6.2, 2., 2.5, "double_door")]; facade("work", 10.2, 3.4, ops, "rubble", trims=("stone", "none")); mesh_floor(10.2)
    put("WarehouseDoor_Frame", (1.9, 0, 0), turn=dict(WarehouseDoor_LeafLeft=(Z, -85), WarehouseDoor_LeafRight=(Z, 20))); put("SlidingDoor_Track", (6.2, 0, 0), parts=False); put("SlidingDoor_Leaf", (6.2 + 1.35, -.067, G.SLZ)); put("CellarHatch_Kerb", (4.1, 0, 0), turn=dict(CellarHatch_LeafLeft=((0, -.966, -.257), 100)))
    shot("workshop", (2.2, -7.2, 1.6), (4.9, 0, 1.25), 30, (8.6, -1.2))
def windows():
    start(); s9 = .9; ops = [op(1.1, .8, .8, "window", 1.1), op(3.1, 1., 1.3, "window", s9), op(5.6, 1., 1.3, "window", s9), op(7.5, 1., 1.3, "window", s9), op(9.5, 1., 1.3, "window", s9)]; facade("win", 10.8, 3.2, ops, "plaster", trims=("stone",) * 5); mesh_floor(10.8); hx = G.CSW / 2 + G.HGX
    put("KitchenWindow", (1.1, 0, 1.1)); put("CasementWindow_Frame", (3.1, 0, s9), turn=dict(CasementWindow_LeafLeft=(Z, -60))); put("LouveredShutter_OpenLeft", (3.1 - hx, G.HGY, s9 + G.HGZ)); put("WindowPlanterLedge", (3.1, 0, s9 - .30)); put("CasementWindow_Frame", (5.6, 0, s9)); put("PlankShutter_ClosedLeft", (5.6 - hx, G.HGY, s9 + G.HGZ))
    put("CasementWindow_Frame", (7.5, 0, s9)); put("LouverBlind_Frame", (7.5, 0, s9)); put("CasementWindow_Frame", (9.5, 0, s9)); put("WindowGrille_Bellied", (9.5, 0, s9)); shot("windows", (2.3, -8.2, 1.6), (4.85, 0, 1.45), 28, (6.55, -.7))
def glazing():
    start(); ops = [op(1.0, .6, 2.2, "window", .6), op(3.0, 1.1, 1.7, "window", .9, .55), op(5.9, 2.4, 2.15, "shopfront", .55), op(8.7, 1.12, 2.24, "door"), op(8.7, 1.12, .45, "window", 2.42)]; facade("glz", 9.9, 3.3, ops, "plaster", trims=("stone", "stone", "none", "none", "none")); mesh_floor(9.9)
    put("ClerestoryWindow", (1., 0, .6), turn=dict(ClerestoryWindow_Vent=(X, -25))); put("ArchedLeadedWindow", (3., 0, .9)); put("DisplayWindow_Canted", (5.9, 0, .55)); put("PlankDoor_Frame", (8.7, 0, 0)); put("TransomWindow_Frame", (8.7, 0, 2.42), turn=dict(TransomWindow_Sash=(X, -30))); shot("glazing", (1.9, -7.9, 1.6), (4.7, 0, 1.5), 28, (7.7, -.8))
def clay_house(x=0., z=3.):
    [put("ClayGableRoof_Bay4m", (x + 4 * k, 0, z)) for k in range(2)]; put("ClayGableRoof_GableEnd", (x, 0, z)); put("ClayGableRoof_GableEnd", (x + 8, 8, z), 180); put("RoundWindow_Frame", (x, 4, z + 1.45), -90, turn=dict(RoundWindow_Sash=(X, -35))); r = z + 3.205
    [put("RidgeCap_CrestedStrip2m", (x + 2 * k, 4, r)) for k in range(4)]; put("RidgeCap_EndFinial", (x - .38, 4, r)); put("RidgeCap_EndFinial", (x + 8.38, 4, r), 180); put("ChimneyStack_Ridge", (x + 2.6, 4, r)); put("RoofCowl_Base", (x + 6., 4, r)); g = z - .282; y = -.448
    [put("RainGutter_Straight2m", (x + 2 * k, y, g)) for k in range(3)]; put("RainGutter_Outlet", (x + 6, y, g)); put("RainGutter_Straight2m", (x + 6.5, y, g)); put("RainGutter_StopEnd", (x + 8.5, y, g))
def roofs_a():
    start(); box_house("A", 0, 8, 0, 8, 3.); clay_house(); box_house("B", 9.5, 17.5, 0, 8, 3., "brick"); put("FlatParapetRoof_Bay4m", (9.5, 0, 3)); put("FlatParapetRoof_LanternBay4m", (13.5, 0, 3), parts=False); put("RoofLantern", (13.5 + G.LTX, G.LTY, 3.145)); put("FlatParapetRoof_SideParapet", (9.5, 0, 3)); put("FlatParapetRoof_SideParapet", (17.5, 8, 3), 180)
    put("Downspout_DrainShoe", (6.25, 0, 0)); put("Downspout_SwanNeck", (6.25, 0, 1.5)); shot("roofs_clay_flat", (-5.0, -13.0, 8.0), (8.2, 3.0, 3.2), 29, (4., -1.6)); shot("eaves_street", (.8, -4.6, 1.6), (5.2, 0, 2.6), 26)
def roofs_b():
    start(); box_house("C", 0, 8, 0, 8, 3., "brick"); [put("CurvedSlateRoof_Bay4m", (4 * k, 0, 3)) for k in range(2)]; put("CurvedSlateRoof_GableEnd", (0, 0, 3)); put("CurvedSlateRoof_GableEnd", (8, 8, 3), 180); box_house("D", 10, 18, 0, 8, 3., "rubble"); [put("SawtoothRoof_Bay4m", (10 + 4 * k, 0, 3)) for k in range(2)]; put("SawtoothRoof_EndEave", (14, 0, 3))
    [put("SawtoothRoof_VentSash", (10 + 4 * k + .791, y, 4.699)) for k in range(2) for y in (2.025, 5.975)]; shot("roofs_slate_sawtooth", (-5.0, -11.5, 8.0), (8.0, 3.2, 3.6), 30, (9., -1.6))
def roofs_c():
    start(); box_house("E", 0, 12, 0, 8, 4.); put("ShallowHipRoof_End", (0, 0, 4)); put("ShallowHipRoof_Mid4m", (4, 0, 4)); put("ShallowHipRoof_End", (12, 8, 4), 180); box_house("F", 2, 10, -3., 0, 2.2, "rubble"); [put("SeamMetalRoof_LeanTo4m", (2 + 4 * k, -3, 2.2)) for k in range(2)]; [put("SeamMetalRoof_EndInfill", (x, -3, 2.2)) for x in (2.05, 9.95)]
    y0 = -.4; [put("GlassRoofPanel_1x2m", (13.0 + k, -1.93 + y0, 2.0)) for k in range(4)]
    for o in bpy.data.objects:
        if o.name.startswith("S_GlassRoofPanel"): o.rotation_euler = (math.radians(25), 0, 0)
    ctx = Ctx(4); [bx(ctx.b, FL, 13.0 + a, 13.0 + a + .1, y0 - 2 + .1 * 0, y0 - 1.9, -.15, 1.97, TIMBER, 5) for a in (0, 1.95, 3.9)]; [bx(ctx.b, FL, 13.0 + a, 13.0 + a + .1, y0 - .15, y0 - .05, -.15, 2.80, TIMBER, 6) for a in (0, 1.95, 3.9)]; bx(ctx.b, FL, 12.9, 17.1, y0 - 2., y0 - 1.9, 1.86, 1.97, TIMBER, 7); bx(ctx.b, FL, 12.9, 17.1, y0 - .15, y0 - .05, 2.66, 2.78, TIMBER, 8); mesh(ctx, "Purlins"); shot("roofs_hip_leanto_glass", (-3.0, -14.5, 7.8), (8.0, 1.2, 2.8), 28, (11.4, -4.2))
def attic():
    start(); box_house("G", 0, 8, 0, 8, 3.); clay_house(); [put("TimberTruss_QueenPost8m", (x, 0, 3)) for x in (4., 8.)]; sc = bpy.context.scene
    for k, (at, e) in enumerate((((6.6, 4., 5.2), 90), ((2.2, 4., 4.9), 60), ((5., 1.9, 3.6), 40))): l = bpy.data.lights.new(f"PV_Fill{k}", "POINT"); l.energy = e; l.shadow_soft_size = .4; o = bpy.data.objects.new(f"PV_Fill{k}", l); sc.collection.objects.link(o); o.location = at
    ctx = Ctx(5); bx(ctx.b, FL, .3, 7.7, .3, 7.7, 2.6, 2.75, TIMBER, 5, r=0); mesh(ctx, "Loft"); shot("attic", (7.7, 3.1, 4.5), (1.0, 4.4, 4.1), 19)
def yard():
    start(); ops = [op(5.6, 1.12, 2.24, "door", 3.0), op(15.6, 1.12, 2.24, "door", 3.0)]; facade("yard", 17., 6.2, ops, "plaster", trims=("stone", "stone")); put("TimberStair_QuarterTurn", (5.6, 0, 0)); put("PlankDoor_Frame", (5.6, 0, 3), mirror=True); put("StoneStair_WallFlight", (15.6, 0, 0)); put("PlankDoor_Frame", (15.6, 0, 3), mirror=True); shot("stairs", (6.6, -13.6, 2.4), (8.6, 0, 2.6), 27, (8.2, -2.4))
def gallery():
    start(); ops = [op(2., 1.12, 2.24, "door"), op(6., 1., 1.3, "window", .9), op(11.2, 1.12, 2.24, "door", 3.05), op(15., 1.12, 2.24, "door", 3.05)]; facade("gal", 17., 6.4, ops, "plaster", trims=("stone",) * 4); [put("TimberGallery_Bay4m", (4 * k, 0, 0)) for k in range(2)]; put("TimberGallery_End", (0, 0, 0)); put("TimberGallery_End", (8, 0, 0), mirror=True); [put("GalleryScreen_Louvered", (x, -1.86, 0)) for x in (4., 6.)]
    put("PlankDoor_Frame", (2., 0, 0)); put("CasementWindow_Frame", (6., 0, .9)); put("TimberBalcony_3m", (11.2, 0, 3.05)); put("StoneCorbelBalcony", (15., 0, 3.05)); [put("PlankDoor_Frame", (x, 0, 3.05)) for x in (11.2, 15.)]; shot("gallery_balconies", (5.2, -13.2, 1.8), (8.3, 0, 2.7), 27, (9.6, -2.2))
SCENES = dict(doors=doors, workshop=workshop, windows=windows, glazing=glazing, roofs_a=roofs_a, roofs_b=roofs_b, roofs_c=roofs_c, attic=attic, stairs=yard, gallery=gallery)
if __name__ == "__main__": [f() for k, f in SCENES.items() if not PICK or k in PICK]
