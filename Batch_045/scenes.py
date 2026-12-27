#!/usr/bin/env python3
"""Assembly pictures of Batch_045.     python scenes.py [name,name]      Needs bpy and source/Batch_045.blend from a full build.

The meshes come from the .blend and sit on the connection points of the manifest, so the pictures also show how the parts go together. Plain walls, floors and posts in
the pictures are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from orra_arch_parts import Ctx, wall, surround, key_seed, PLASTER, LIME
from orra_fittings import frame, bx, FL, GRIT
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_045.blend"); ME = {}; ZS = G.ZS
def start(w=1280, h=720, samples=24, threads=2, ground=ZS):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    q = os.environ.get("ORRA_QUICK"); core.setup_render(*((960, 540, 8, threads) if q else (w, h, samples, threads))); s = bpy.context.scene; s.view_settings.exposure = .25; bpy.data.objects["PV_Ground"].location.z = ground; [setattr(bpy.data.objects[n], "hide_render", True) for n in ("PV_Figure", "PV_Cube1m")]
def put(desc, at=(0, 0, 0), yaw=0., mirror=False):
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in G.PARTS.get(desc, ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ G.place(p, y)
def mesh(ctx, name): o = bpy.data.objects.new(name, core.to_mesh(name, ctx.b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
def block(name, *boxes):
    """Plain boxes (x0, x1, y0, y1, z0, z1, material)."""
    ctx = Ctx(3); [bx(ctx.b, FL, *q[:6], q[6], 3 + k, r=0, grime=.4) for k, q in enumerate(boxes)]; mesh(ctx, "F_" + name)
def op(x, w, h, kind="window", sill=0., rise=0.): d = dict(type=kind, x0=x - w / 2, x1=x + w / 2, z0=sill, z1=sill + h); d.update({"arch": rise} if rise else {}); return d
def door(x, sill=0., w=1.): return op(x, w, 2.2, "door", sill)
def facade(name, L, H, ops=(), style="plaster", v0=ZS, at=(0, 0, 0), normal=(0, -1, 0), trim="stone"):
    ctx = Ctx(key_seed("scene", name)); fr = frame(at, normal); wall(ctx, fr, L, v0, H, style, list(ops), hulls=False); [surround(ctx, fr, o, trim) for o in ops if trim]; mesh(ctx, "W_" + name)
def house(name, x0, x1, y0, y1, H, style="plaster", ops=(), z0=ZS, side=()):
    """Four walls; ops on the front, side = openings of the right-hand wall."""
    facade(name + "f", x1 - x0, H, ops, style, z0, (x0, y0, 0)); facade(name + "r", y1 - y0, H, side, style, z0, (x1, y0, 0), (1, 0, 0)); facade(name + "l", y1 - y0, H, (), style, z0, (x0, y1, 0), (-1, 0, 0)); facade(name + "b", x1 - x0, H, (), style, z0, (x1, y1, 0), (0, 1, 0))
def shot(name, eye, look, lens=30, figure=None, fz=ZS):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = (*figure, fz)
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)

def yard():
    """Two-storey galleries round a yard corner (1537), trellis (1538), hearth (1533), catslide roof of the low house on the right (1521)."""
    start(); facade("n", 15., 6.7, [door(1.6), op(5., 1.2, 1.4, sill=.95), door(9.), op(1.6, 1., 2.2, "door", 3.), op(5., 1.1, 1.4, sill=3.95), op(9., 1., 2.2, "door", 3.)]); facade("w", 11., 6.7, [op(2., 1.2, 1.4, sill=.95), op(6., 1., 2.2, "door"), op(4., 1.1, 1.4, sill=3.95)], at=(0, -11., 0), normal=(1, 0, 0)); block("back", (0, 15, .30, 3.5, 0, .02, GRIT), (0, 15, .30, 3.5, 2.9, 3., GRIT), (-3.5, 15, 3.5, 3.6, 0, 6.6, PLASTER), (-3.5, -.30, -11, 0, 0, .02, GRIT), (-3.6, -3.5, -11, 3.5, 0, 6.6, PLASTER), (-3.5, -.3, -11, 0, 2.9, 3., GRIT))
    put("TimberGallery_YardTwoStoreyCorner"); [put("TimberGallery_YardTwoStorey4m", (3 + 4 * k, 0, 0)) for k in range(2)]; put("TimberGallery_YardTwoStoreyEnd", (11., 0, 0), mirror=True); [put("TimberGallery_YardTwoStorey4m", (0, -7 - 4 * k, 0), 90) for k in range(2)]; put("GalleryScreen_VineTrellis", (5., G.GPY, 0)); put("GalleryScreen_VineTrellis", (-G.GPY, -5., 0), 90); put("ChimneyStack_YardHearth", (13.2, 0, 0))
    X = 17.6; house("e", X, X + 8, -9.5, -1.5, 3.); put("ClayGableRoof_YardCatslide4m", (X, -1.5, 3.), -90); put("ClayGableRoof_YardCatslide4m", (X, -5.5, 3.), -90); put("ClayGableRoof_YardCatslideEnd", (X, -1.5, 3.), -90); put("ClayGableRoof_YardCatslideEnd", (X, -9.5, 3.), -90, mirror=True); block("walk", (X - 2.2, X, -9.5, -1.5, ZS - .1, 0, LIME)); put("RoofCowl_LouvredCupola", (X + 4, -5.5, 3. + G.RIDGE38), -90)
    shot("yard", (9.4, -21.5, 8.6), (10.7, -3.0, 2.8), 23.5, (7.2, -6.2))
def cloister():
    """Low yard: hipped wings with valley corners (1523), rain chain (1530)."""
    start(); H = 3.0; arc = lambda L_, n: [op(L_ * (k + .5) / n, 1.6, 2.3, "arch_open", 0., .55) for k in range(n)]
    facade("c1", 10., H, arc(10., 4), at=(4, 10, 0), trim=None); facade("c2", 14., H, arc(14., 6), at=(4, -4, 0), normal=(1, 0, 0), trim=None); facade("c3", 14., H, arc(14., 6), at=(14, 10, 0), normal=(-1, 0, 0), trim=None); block("cw", (0, 18, 13.7, 14, ZS, H, PLASTER), (0, .3, -4, 13.7, ZS, H, PLASTER), (17.7, 18, -4, 13.7, ZS, H, PLASTER), (.3, 17.7, 10, 13.7, ZS, 0, LIME), (.3, 4, -4, 10, ZS, 0, LIME), (14, 17.7, -4, 10, ZS, 0, LIME))
    put("ShallowHipRoof_CloisterCorner", (0, 14, H), -90); put("ShallowHipRoof_CloisterCorner", (18, 14, H), 180); [put("ShallowHipRoof_CloisterMid3m", (6 + 3 * k, 10, H)) for k in range(2)]; [(put("ShallowHipRoof_CloisterMid3m", (4, 5 - 3 * k, H), 90), put("ShallowHipRoof_CloisterMid3m", (14, 8 - 3 * k, H), -90)) for k in range(4)]
    put("Downspout_RainChainBasin", (9., 10., 0)); shot("cloister", (10.6, -3.4, 5.9), (8.6, 9., 1.6), 23, (11.2, 6.2))
def windward():
    """Salt side: roof with parapets (2021), round stack (2033), H pipe (2034), hung balcony (2035), stone box (2036), tower stair (2039), swept slate roof (2026)."""
    start(); H = 6.0; house("s", -.32, 12.32, 0, 8, H, "plaster", [door(2.32), op(6.2, 1.2, 1.3, sill=.95), door(10.), door(2.32, 3.), door(6.2, 3.), door(9.9, 3.)]); [put("ClayGableRoof_StormParapet4m", (4 * k, 0, H)) for k in range(3)]; put("ClayGableRoof_StormGableEnd", (-.32, 0, H)); put("ClayGableRoof_StormGableEnd", (12.32, 8, H), 180); put("ChimneyStack_StormRound", (4., 4., H + G.RIDGE38)); put("RoofCowl_HPipeStorm", (8.6, 4., H + G.RIDGE38))
    put("TimberBalcony_RodHung", (9.58, 0, 3.)); put("StoneCorbelBalcony_LookoutBox", (5.88, 0, 3.)); put("TimberStair_DogLegTower", (2., 0, 0)); house("t", 12.6, 20.6, 1.2, 9.2, 3., "rubble", [door(2.), op(6., 1.4, 1.3, sill=.95)]); [put("CurvedSlateRoof_SweptEave4m", (12.6 + 4 * k, 1.2, 3.)) for k in range(2)]; put("CurvedSlateRoof_SweptGableEnd", (12.6, 1.2, 3.)); put("CurvedSlateRoof_SweptGableEnd", (20.6, 9.2, 3.), 180)
    shot("windward", (20.6, -17.5, 5.6), (9.6, 1.2, 4.0), 29, (8.2, -4.2))
def galleries():
    """The two single-storey galleries, windward and repaired, with their screens."""
    start(); facade("g", 21., 4.6, [door(2.), op(6., 1.3, 1.4, sill=.95), door(9.), op(13.6, 1.3, 1.4, sill=.95), door(17.6), op(20., 1., 1.4, sill=.95)]); block("g", (0, 21, .30, 4, 0, .02, GRIT), (0, 21, 4, 4.1, 0, 4.5, PLASTER), (0, 21, .30, 4, 4.4, 4.5, GRIT)); [put("TimberGallery_StormBoarded4m", (.8 + 4 * k, 0, 0)) for k in range(2)]; put("TimberGallery_StormBoardedEnd", (.8, 0, 0)); put("TimberGallery_StormBoardedEnd", (8.8, 0, 0), mirror=True); put("GalleryScreen_TopHungStorm", (4.8, G.GPY, 0))
    [put("TimberGallery_ProppedBay4m", (11.4 + 4 * k, 0, 0)) for k in range(2)]; put("GalleryScreen_PatchworkShutters", (15.4, G.GPY, 0)); shot("galleries", (6.8, -14.6, 3.2), (9.6, -.8, 1.7), 24, (10.1, -3.4))
def mended():
    """Repaired houses: sagging roof with shored gable (2521), stack and vent (2533, 2534), spliced gutter and barrel (2528, 2530), half-hipped roof (2523), added balcony (2535), steep stair (2539)."""
    start(); H = 3.0; house("m", 0, 8, 0, 8, H, "plaster", [door(1.6), op(4.4, 1.2, 1.3, sill=.95)]); [put("ClayGableRoof_SaggingRepair4m", (4 * k, 0, H)) for k in range(2)]; put("ClayGableRoof_SaggingRepairEnd", (0, 0, H)); put("ChimneyStack_LeaningRebuilt", (4., 4., H + G.RIDGE38)); put("RoofCowl_HalfBarrelVent", (6.9, 4., H + G.RIDGE38)); [put("RainGutter_SplicedPatch2m", (2 * k, -G.GUT_Y, H + G.GUT_Z)) for k in range(4)]; put("Downspout_PatchedBarrel", (6.6, 0, 0))
    house("n", 8.3, 16.3, 0, 8, 6., "rubble", [door(1.9), op(5.4, 1.3, 1.3, sill=.95), door(1.9, 3.), door(5.1, 3.)]); put("ShallowHipRoof_HalfHipRepair", (8.3, 0, 6.)); put("ShallowHipRoof_HalfHipRepair", (16.3, 8, 6.), 180); put("TimberStair_SplintedSteep", (10.2, 0, 0)); put("TimberBalcony_ExtendedProp", (14.3, 0, 3.)); shot("mended", (1.0, -18.5, 5.8), (7.6, 1., 3.3), 28, (7.4, -4.6))
def decks():
    """Roofs with a walkable or draining top, seen from above: light well (1525), valley roof (2022), lead deck (2025), rebuilt corner (2525), sawteeth (1524, 2024, 2524)."""
    start(); H = 3.2; x = 0
    for k, d in enumerate(("FlatParapetRoof_LightWell4m", "FlatParapetRoof_ScupperDeck4m", "FlatParapetRoof_RebuiltCorner4m")): put(d, (4.35 * k, 0, H)); house("d%d" % k, 4.35 * k, 4.35 * k + 4, 0, 8, H, ("plaster", "rubble", "plaster")[k], [door(1.2), op(2.9, 1., 1.3, sill=.95)])
    x = 14.4; house("v", x, x + 8, -1, 7, H, "plaster", [door(2.), op(5.6, 1.4, 1.3, sill=.95)]); [put("SeamMetalRoof_ValleyDrain4m", (x + 4 * k, -1, H)) for k in range(2)]; x = 1.; house("w", x, x + 8, 12, 20, H + .6, "rubble"); [put("SawtoothRoof_CurvedCopper4m", (x + 4 * k, 12, H + .6)) for k in range(2)]; x = 11.; house("o", x, x + 8, 12, 20, H + .6, "plaster"); [put("SawtoothRoof_OddTeeth4m", (x + 4 * k, 12, H + .6)) for k in range(2)]
    shot("decks", (-5.5, -12.5, 13.6), (9.6, 7.2, 2.4), 28)
SCENES = dict(yard=yard, cloister=cloister, windward=windward, galleries=galleries, mended=mended, decks=decks)
if __name__ == "__main__": [f() for n, f in SCENES.items() if not PICK or n in PICK]
