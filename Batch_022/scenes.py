#!/usr/bin/env python3
"""Assembly pictures of Batch_022: the finished doors, windows and shutters in walls built with the wall code of Batch_005.     python scenes.py [name,name]      Needs bpy.

The walls, floors and the paving in these pictures are stand-ins made for the picture; they are not part of the delivery. The meshes come from source/Batch_022.blend and, for the
tiled roof, from source/Batch_008.blend; moving parts sit on the connection points of the manifest. Writes previews/_assembly_<name>.png."""
import atexit, math, os, shutil, sys, tempfile
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector, Matrix, Euler
import generator as G, orra_core as core
from orra_arch_parts import Ctx, wall, surround, key_seed, PLASTER
from orra_fittings import FR, frame, bx, FL, TIMBER, LIME, GRIT
ME = {}; Z = (0, 0, 1); X = (1, 0, 0); TEX = tempfile.mkdtemp(); atexit.register(shutil.rmtree, TEX, True)      # textures of this batch, and those of the stand-in walls from Batch_005
for d in (f"{HERE}/textures", f"{os.path.dirname(HERE)}/Batch_005/textures"):
    for q in os.listdir(d): os.path.exists(f"{TEX}/{q}") or os.symlink(f"{d}/{q}", f"{TEX}/{q}")
def load(batch, names=None):
    """Meshes of a finished batch, by their name without the row number."""
    have = set(bpy.data.objects)
    with bpy.data.libraries.load(f"{os.path.dirname(HERE)}/{batch}/source/{batch}.blend", link=False) as (src, dst): dst.objects = [n for n in src.objects if n.startswith("ORRA-") and (names is None or n.split("_", 1)[1] in names)]
    for o in dst.objects:
        if o is not None and o.type == "MESH": ME[o.name.split("_", 1)[1].split(".")[0]] = o.data
    for o in [q for q in bpy.data.objects if q not in have]: bpy.data.objects.remove(o)
def start(w=1280, h=720, samples=16, threads=2, more=(), ground=-.15):
    bpy.ops.wm.open_mainfile(filepath=f"{HERE}/source/Batch_022.blend"); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    for batch, names in more: load(batch, names)
    core.setup_render(w, h, samples, threads); s = bpy.context.scene; s.view_settings.exposure = .25; bpy.data.objects["PV_Ground"].location.z = ground; [setattr(bpy.data.objects[n], "hide_render", n != "PV_Figure") for n in ("PV_Figure", "PV_Cube1m")]; start.z = ground
def angle(y): return Euler([math.radians(v) for v in y]).to_matrix().to_4x4() if isinstance(y, tuple) else Matrix.Rotation(math.radians(y), 4, "Z")
def put(desc, at=(0, 0, 0), yaw=0., parts=True, turn=None, base=None):
    """One mesh with its moving parts. turn = {part or (part, number): (axis, degrees)} replaces the pose of the previews."""
    M = (base or Matrix.Identity(4)) @ Matrix.Translation(at) @ angle(yaw); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M; seen = {}
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()):
        k = seen.get(d, 0); seen[d] = k + 1; q = (turn or {}).get((d, k), (turn or {}).get(d)); c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ Matrix.Translation(p) @ (Matrix.Rotation(math.radians(q[1]), 4, Vector(q[0])) if q else angle(y))
        for d2, p2, y2 in G.PARTS.get(d, ()): e = bpy.data.objects.new("S_" + d2, ME[d2]); bpy.context.scene.collection.objects.link(e); e.matrix_world = c.matrix_world @ Matrix.Translation(p2) @ angle(y2)
def mesh(ctx, name): o = bpy.data.objects.new(name, core.to_mesh(name, ctx.b, TEX)); bpy.context.scene.collection.objects.link(o)
def op(x, w, h, kind="window", sill=0., rise=0., trim="stone"): d = dict(type=kind, x0=x - w / 2, x1=x + w / 2, z0=sill, z1=sill + h, trim=trim); d.update({"arch": rise} if rise else {}); return d
def facade(name, L, H, ops, style="plaster", v0=-.15, at=(0, 0, 0), normal=(0, -1, 0)):
    ctx = Ctx(key_seed("scene", name)); fr = frame(at, normal); wall(ctx, fr, L, v0, H, style, ops, hulls=False)
    for o in ops: surround(ctx, fr, o, o["trim"]) if o["trim"] != "none" else None
    mesh(ctx, "W_" + name)
def inside(L, H, d=2.6, z=0.):                             # floor, back wall, ceiling and ends behind the openings
    ctx = Ctx(3); bx(ctx.b, FL, .02, L - .02, .30, d, z - .2, z, GRIT, 3, r=0); bx(ctx.b, FL, .0, L, d, d + .1, z, H, PLASTER, 4, r=0); bx(ctx.b, FL, .0, L, .30, d, H - .05, H - .01, PLASTER, 5, r=0); [bx(ctx.b, FL, a, a + .05, .30, d, z, H, PLASTER, 6, r=0) for a in (.0, L - .05)]; mesh(ctx, "Inside")
def paving(x0, x1, y0, y1, holes=(), z=-.15):              # flags round the cellar hatches
    ctx = Ctx(9); b = ctx.b; xs = sorted({x0, x1, *[q for h in holes for q in h[:2]]}); ys = sorted({y0, y1, *[q for h in holes for q in h[2:]]})
    for a, c in zip(xs[:-1], xs[1:]):
        for d, e in zip(ys[:-1], ys[1:]):
            if any(h[0] <= (a + c) / 2 <= h[1] and h[2] <= (d + e) / 2 <= h[3] for h in holes): continue
            nx, ny = max(1, round((c - a) / .62)), max(1, round((e - d) / .48)); [bx(b, FL, a + (c - a) * i / nx + .004, a + (c - a) * (i + 1) / nx - .004, d + (e - d) * j / ny + .004, d + (e - d) * (j + 1) / ny - .004, z - .10, z, LIME, key_seed("pv", a, d, i, j), r=.008) for i in range(nx) for j in range(ny)]
    mesh(ctx, "Paving")
def shot(name, eye, look, lens=30, figure=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = (*figure, start.z)
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
W, D, DD = "window", "door", "double_door"
def lane():                                                # narrow town house: V2 rows on two floors
    start(); L = 7.4; lo = [op(1.05, 1.12, 2.20, D), op(2.75, .80, .70, W, 1.15), op(4.55, 1.15, 2.45, D, 0, .20), op(6.35, .55, 1.90, W, .55, .275)]; up = [op(1.05, .90, 1.10, W, .85), op(2.75, .90, 1.10, W, .85), op(4.55, .90, 1.10, W, .85), op(6.35, .90, 1.10, W, .85)]
    facade("la", L, 3., lo); facade("lb", L, 2.7, up, v0=0, at=(0, 0, 3.)); inside(L, 3.); inside(L, 5.7, z=3.); pin = lambda x, w: (x - w / 2 - G.HGX, G.HGY, 3.85 + G.HGZ)
    put("PivotDoor_Stops", (1.05, 0, 0), turn={"PivotDoor_Leaf": (Z, 38), "PivotDoor_SpeakSlide": None}, parts=False); put("PivotDoor_Leaf", (1.05 + G.PDX, G.PDY, .006), 38); put("SlideKitchenWindow_Frame", (2.75, 0, 1.15)); put("FrenchDoor_ArchedFrame", (4.55, 0, 0), turn={"FrenchDoor_LeafLeft": (Z, 55)}); put("SlimClerestory_Frame", (6.35, 0, .55))
    for x in (1.05, 2.75, 4.55, 6.35): put("BoxSashWindow_Frame", (x, 0, 3.85), turn={"BoxSashWindow_Lower": (Z, 0)})
    put("FoldShutter_LeftFirst", pin(1.05, .9)); put("IronShutter_Left", pin(2.75, .9)); put("FinBlind_Frame", (4.55, 0, 3.85)); put("TwistGrille", (6.35, 0, 3.85)); put("PlanterBasket", (1.05, 0, 3.79)); shot("lane", (1.6, -8.6, 1.6), (3.7, 0, 2.75), 25, (5.75, -1.6))
def square():                                              # wide town house: V3 rows on two floors
    start(); L = 10.6; lo = [op(1.45, 1.50, 2.20, DD), op(3.65, 1.10, 1.20, W, .95), op(6.10, 1.90, 2.70, DD, 0, .40), op(9.0, 1.40, 1.30, W, .90)]; up = [op(1.45, 1.40, 1.30, W, .85), op(3.65, 1.40, 1.30, W, .85), op(6.10, 1.40, 1.30, W, .85), op(9.0, 1.40, 1.30, W, .85)]
    facade("sa", L, 3.2, lo, "plaster"); facade("sb", L, 2.8, up, v0=0, at=(0, 0, 3.2)); inside(L, 3.2); inside(L, 6., z=3.2); pin = lambda x, z: (x - .70 - G.HGX, G.HGY, z + G.HGZ)
    put("SideLightDoor_Frame", (1.45, 0, 0), turn={"SideLightDoor_Leaf": (Z, -62)}); put("OffsetKitchenWindow_Frame", (3.65, 0, .95)); put("FanLightDoor_Frame", (6.10, 0, 0)); put("PostHoodFrame", (6.10, 0, 0)) if False else None
    for x, z in ((9., .90), (1.45, 4.05), (3.65, 4.05), (6.10, 4.05), (9., 4.05)): put("TripleCasement_Frame", (x, 0, z), turn={"TripleCasement_LeafLeft": (Z, -70)} if x == 6.10 else None)
    put("FlapShutter_Left", pin(9., .90)); put("FlapShutter_Right", (9. + .70 + G.HGX, G.HGY, .90 + G.HGZ)); put("QuarterShutter_LowerLeft", pin(1.45, 4.05)); put("SlatRoller_Head", (3.65, 0, 5.35)); put("Balconet", (6.10, 0, 4.05)); put("StepLedge", (9., 0, 3.75)); shot("square", (3.0, -10.4, 1.6), (5.3, 0, 2.95), 25, (3.9, -1.9))
def shops():                                               # shop windows and the transoms over doors
    start(); L = 9.6; ops = [op(1.75, 2.30, 1.95, W, .50, 0, "none"), op(3.85, 1.12, 2.20, D, 0, 0, "none"), op(3.85, 1.12, .30, W, 2.35, 0, "none"), op(6.10, 2.60, 1.95, W, .55, 0, "none"), op(8.45, .90, 1.10, W, 1.0, 0, "stone")]; facade("sh", L, 3.4, ops); inside(L, 3.4)
    put("ArchedDisplayWindow", (1.75, 0, .50)); put("PivotDoor_Stops", (3.85, 0, 0)); put("RowTransom_Frame", (3.85, 0, 2.35), turn={"RowTransom_Sash": (X, -25)}); put("FlatCarvedFrame", (3.85, 0, 0)); put("GlassCaseWindow", (6.10, 0, .55)); put("BoxSashWindow_Frame", (8.45, 0, 1.0)); put("PlanterBasket", (8.45, 0, .94)); shot("shops", (5.4, -8.6, 1.6), (4.85, 0, 1.6), 27, (4.75, -2.6))
def yard():                                                # workshop yard: sliding doors, cart door, both cellar hatches
    start(ground=-.40); start.z = -.15; L = 13.; ops = [op(1.55, 1.80, 2.20, DD, 0, 0, "none"), op(6.6, 2.50, 2.75, DD, 0, 0, "none"), op(11.1, 2.50, 2.75, DD)]; facade("ya", L, 3.6, ops, "rubble"); inside(L, 3.6); paving(-.6, 13.6, -4.6, -.012, holes=((3.29, 4.51, -2.11, -.89), (7.75, 9.95, -3.10, -1.30)))
    put("TelescopeDoor_Track", (1.55, 0, 0)); put("PartingDoor_Rail", (6.6, 0, 0)); put("CartDoor_Frame", (11.1, 0, 0), turn={"CartDoor_LeafLeft": (Z, -58)}); put("FlushHatch_Rim", (3.9, -1.5, -.15)); put("BarrelHatch_Kerb", (8.85, -2.2, -.15)); shot("yard", (4.3, -10.2, 2.6), (6.7, 0, .95), 25, (6.0, -2.0))
def hall():                                                # tall windows of the hall and the chapel, round windows, stone door places
    start(); L = 13.2; ops = [op(1.55, 1.50, 2.75, DD, 0, .45, "none"), op(3.65, .75, 2.10, W, .95, .375), op(5.85, 1.40, 2.50, W, .75, .50), op(8.15, 1.30, 2.30, W, .85, .45), op(11.1, 2.50, 2.95, DD, 0, .35, "none")]; facade("ha", L, 4., ops, "rubble"); inside(L, 4.)
    put("ShoulderedStoneFrame", (1.55, 0, 0)); put("PivotDoor_Stops", (1.55, .02, 0)); put("TallLeadedWindow", (3.65, 0, .95)); put("SunriseLeadedWindow", (5.85, 0, .75)); put("BroadClerestory_Frame", (8.15, 0, .85)); put("SeatPortal", (11.1, 0, 0)); put("PivotDoor_Stops", (11.1, .091, 0), turn={"PivotDoor_Leaf": (Z, 62)}); shot("hall", (6.6, -9.6, 1.6), (6.7, 0, 1.8), 24, (9.65, -1.3))
def porch():                                               # post hood over a wide door place, iron warehouse door; the street lies 0.15 m below the floor
    start(); L = 6.6; ops = [op(1.9, 1.90, 2.35, DD, 0, 0, "none"), op(5.0, 1.70, 2.18, DD)]; facade("po", L, 4.0, ops, "plaster"); inside(L, 4.); put("PostHoodFrame", (1.9, 0, 0)); put("IronWarehouseDoor_Frame", (5.0, 0, 0)); shot("porch", (1.0, -7.6, 1.6), (3.2, 0, 1.75), 27, (3.45, -1.0))
def roofs():                                               # roof light on the clay roof of Batch_008, vented glass field on a lean-to
    start(more=[("Batch_008", ("ClayGableRoof_Bay4m", "ClayGableRoof_GableEnd"))]); facade("ro", 8., 2.6, [op(1.6, .90, 1.10, W, .8), op(5.2, 1.40, 1.30, W, .8)]); inside(8., 2.6)
    put("BoxSashWindow_Frame", (1.6, 0, .8)); put("TripleCasement_Frame", (5.2, 0, .8)); [put("ClayGableRoof_Bay4m", (4 * k, 0, 2.6)) for k in (0, 1)]; put("ClayGableRoof_GableEnd", (0, 0, 2.6)); put("ClayGableRoof_GableEnd", (8, 8, 2.6), 180); roofs.place(); shot("roofs", (-2.6, -8.0, 4.4), (3.6, .6, 2.9), 27, (-.4, -1.6))
def _place():
    """Finds the slope of the clay roof by rays from above and lays the roof light on it."""
    dg = bpy.context.evaluated_depsgraph_get(); s = bpy.context.scene; P = []
    for y in np.linspace(1.2, 2.6, 15):
        for x in np.linspace(2.2, 2.9, 8): h = s.ray_cast(dg, Vector((x, y, 9.)), Vector((0, 0, -1))); P.append((x, y, h[1].z)) if h[0] else None
    P = np.array(P); k, m = np.polyfit(P[:, 1], P[:, 2], 1); up = (P[:, 2] - k * P[:, 1] - m).max(); a = math.degrees(math.atan(k)); print("roof pitch", round(a, 1), "bumps", round(float(up), 3)); y0 = 1.35; put("RoofLight_Kerb", (2.3, y0, k * y0 + m + up * .6), (a, 0, 0), base=None); put("RoofLight_Kerb", (5.3, y0, k * y0 + m + up * .6), (a, 0, 0), turn={"RoofLight_Sash": (X, 0)})
roofs.place = _place
def glasshouse():                                          # lean-to glass roof from three vented fields
    start(ground=0.); a = 24.; facade("gl", 6., 3.4, [op(3., 1.12, 2.20, D)], "brick", v0=0.); ctx = Ctx(5); b = ctx.b; c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a)); zt, y1 = 2.85, -.02; y0 = y1 - 2 * c; z0 = zt - 2 * s_
    for x in (0., 2., 4., 6.): bx(b, FL, x - .045, x + .045, y0 + .02, y0 + .11, 0, z0 - .13, TIMBER, 3, "w", r=.006)
    bx(b, FL, -.045, 6.045, y0 + .01, y0 + .12, z0 - .13, z0 - .02, TIMBER, 4, "u", r=.006); bx(b, FL, -.045, 6.045, -.09, -.001, zt - .20, zt - .09, TIMBER, 5, "u", r=.006); mesh(ctx, "Posts"); put("PivotDoor_Stops", (3., 0, 0))
    for k in range(3): put("GlassRoofField_Vented", (2 * k, y0, z0), (a, 0, 0), turn={"GlassRoofField_VentFlap": (X, (0, -30, -15)[k])})
    shot("glasshouse", (-2.4, -7.2, 1.9), (2.8, -.6, 1.75), 28, (4.4, -3.0))
SCENES = dict(lane=lane, square=square, shops=shops, yard=yard, hall=hall, porch=porch, roofs=roofs, glasshouse=glasshouse)
if __name__ == "__main__":
    for n in PICK or SCENES: SCENES[n]()
