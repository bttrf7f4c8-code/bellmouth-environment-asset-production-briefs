#!/usr/bin/env python3
"""Assembly pictures of Batch_020.     python scenes.py [name,name]      Needs bpy, and Batch_019 and Batch_008 beside this folder with their .blend files.

The meshes come from source/*.blend and sit on the connection points of the manifests, so the pictures also show how the parts go together. Plain walls and boxes in
the pictures are stand-ins made for the picture; they are not part of the delivery. Writes previews/_assembly_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; sys.argv = sys.argv[:1]; HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Matrix, Vector
import generator as G, orra_core as core
from orra_arch_parts import Ctx, wall, surround, key_seed, PLASTER
from orra_fittings import frame, bx, FL, GRIT
SRC = os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_020.blend"); ME = {}; ZS = G.ZS
def start(w=1280, h=720, samples=24, threads=2, ground=ZS, others=()):
    bpy.ops.wm.open_mainfile(filepath=SRC); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        bpy.data.objects.remove(o)
    for batch, names in others:
        p = f"{ROOT}/{batch}/source/{batch}.blend"
        with bpy.data.libraries.load(p) as (a, b): b.objects = [n for n in a.objects if n.startswith("ORRA-") and n.split("_", 1)[1] in names]
        for o in b.objects: ME[o.name.split("_", 1)[1]] = o.data
    q = os.environ.get('ORRA_QUICK'); core.setup_render(*((960, 540, 8, threads) if q else (w, h, samples, threads))); s = bpy.context.scene; s.view_settings.exposure = .25; bpy.data.objects["PV_Ground"].location.z = ground; [setattr(bpy.data.objects[n], "hide_render", True) for n in ("PV_Figure", "PV_Cube1m")]
def put(desc, at=(0, 0, 0), yaw=0., mirror=False, parts=True):
    M = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ (Matrix.Scale(-1, 4, (1, 0, 0)) if mirror else Matrix.Identity(4)); o = bpy.data.objects.new("S_" + desc, ME[desc]); bpy.context.scene.collection.objects.link(o); o.matrix_world = M
    for d, p, y in (G.PARTS.get(desc, ()) if parts else ()): c = bpy.data.objects.new("S_" + d, ME[d]); bpy.context.scene.collection.objects.link(c); c.matrix_world = M @ Matrix.Translation(p) @ Matrix.Rotation(math.radians(y), 4, "Z")
def mesh(ctx, name): o = bpy.data.objects.new(name, core.to_mesh(name, ctx.b, f"{HERE}/textures")); bpy.context.scene.collection.objects.link(o)
def op(x, w, h, kind="window", sill=0., rise=0.): d = dict(type=kind, x0=x - w / 2, x1=x + w / 2, z0=sill, z1=sill + h); d.update({"arch": rise} if rise else {}); return d
def facade(name, L, H, ops=(), style="plaster", v0=ZS, at=(0, 0, 0), normal=(0, -1, 0), trims=()):
    ctx = Ctx(key_seed("scene", name)); fr = frame(at, normal); wall(ctx, fr, L, v0, H, style, list(ops), hulls=False); [surround(ctx, fr, o, t) for o, t in zip(ops, trims) if t != "none"]; mesh(ctx, "W_" + name)
def box_house(name, x0, x1, y0, y1, H, style="plaster", ops=(), trims=(), z0=ZS): facade(name + "f", x1 - x0, H, ops, style, z0, (x0, y0, 0), (0, -1, 0), trims); facade(name + "r", y1 - y0, H, (), style, z0, (x1, y0, 0), (1, 0, 0)); facade(name + "l", y1 - y0, H, (), style, z0, (x0, y1, 0), (-1, 0, 0)); facade(name + "b", x1 - x0, H, (), style, z0, (x1, y1, 0), (0, 1, 0))
def slab(x0, x1, y0, y1, z=0.): ctx = Ctx(3); bx(ctx.b, FL, x0, x1, y0, y1, z - .1, z, GRIT, 3, r=0); mesh(ctx, "F_%g_%g" % (x0, z))
def shot(name, eye, look, lens=30, figure=None, fz=None):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); f = bpy.data.objects["PV_Figure"]; f.hide_render = figure is None
    if figure: f.location = (*figure, ZS if fz is None else fz)
    s.render.filepath = f"{HERE}/previews/_assembly_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)

def narrow_house(x, z=3.0):
    """ORRA-0507 with wall ring, four roof bays and two gables."""
    kn = z + G.KN; put("Rowhouse3m", (x, 0, 0)); put("ClayGableRoof_KneeWall3x9", (x, 0, z)); [put("ClayGableRoof_SteepBay", (x + 3, 2.375 * k, kn), 90) for k in range(4)]; put("ClayGableRoof_SteepGable", (x + 3, 0, kn), 90); put("ClayGableRoof_SteepGable", (x, 9.5, kn), 270); r = kn + G.NRIDGE
    put("ChimneyStack_SlimBrick", (x + 1.5, 5.6, r), 90); put("RoofCowl_RoundNeck", (x + 1.5, 3.2, r), 90)
def lane():
    start(others=[("Batch_019", ("Rowhouse3m",))]); narrow_house(0); narrow_house(6); put("Rowhouse3m", (3, 0, 0)); put("FlatParapetRoof_TerraceHood", (3, 0, 3.)); shot("lane", (-3.2, -13.5, 4.6), (4.3, 1.5, 3.9), 30, (5.2, -1.6))
def townhouse():
    start(others=[("Batch_019", ("RowhouseCartPassage",)), ("Batch_008", ("ClayGableRoof_GableEnd",))]); K = 3. + G.KW
    put("RowhouseCartPassage"); put("ClayGableRoof_KneeWall7x8", (0, 0, 3.)); put("ClayGableRoof_ShedDormer7m", (0, 0, K)); put("ClayGableRoof_GableEnd", (0, 0, K)); put("ClayGableRoof_GableEnd", (7, 8, K), 180); put("ChimneyStack_PartyWallSix", (6.4, 4, K + G.RIDGE38)); put("RoofCowl_RidgeVent", (3., 4, K + G.RIDGE38))
    [put("RainGutter_LeadBox3m", (q, -G.GUT_Y, K + G.GUT_Z)) for q in (0, 3)]
    put("RowhouseCartPassage", (7, 0, 0)); put("FlatParapetRoof_TerracePergola", (7, 0, 3.)); shot("townhouse", (17.5, -15.5, 8.2), (6.6, 2., 3.6), 30, (9.2, -2.2))
def workshops():
    start(1280, 720, others=()); box_house("w1", 0, 7.5, 0, 6, 3.0, "brick", [op(1.4, 1., 1.3, sill=1.0), op(3.6, 1., 1.3, sill=1.0), op(5.9, 1.1, 2.2, "door")], ("stone",) * 3); [put("SawtoothRoof_NarrowBay2m5", (2.5 * k, 0, 3.)) for k in range(3)]; put("SawtoothRoof_NarrowEndEave", (5., 0, 3.))
    box_house("w2", 10, 22, -2, 10, 4.2, "rubble", [op(3., 2., 2.8, "double_door"), op(8.5, 1.4, 1.5, sill=1.6)], ("stone",) * 2); [put("SawtoothRoof_WideBay6m", (10 + 6 * k, -2, 4.2)) for k in range(2)]; put("SawtoothRoof_WideEndEave", (16, -2, 4.2)); shot("workshops", (-5.5, -15., 7.4), (9.6, 1.5, 2.7), 28, (8.4, -2.4))
def bowroofs():
    start(); box_house("b1", 0, 6, 0, 4, 2.7, "rubble", [op(1.6, 1.1, 2.2, "door"), op(4.2, 1., 1.2, sill=1.)], ("stone",) * 2); [put("CurvedSlateRoof_PointedBay2m", (2 * k, 0, 2.7)) for k in range(3)]; put("CurvedSlateRoof_PointedGable", (0, 0, 2.7)); put("CurvedSlateRoof_PointedGable", (6, 4, 2.7), 180)
    box_house("b2", 9.5, 19.5, -2, 8, 3.6, "plaster", [op(2.5, 2.2, 2.8, "double_door"), op(7.2, 1.5, 1.6, sill=1.2)], ("stone",) * 2); [put("CurvedSlateRoof_SegmentBay5m", (9.5 + 5 * k, -2, 3.6)) for k in range(2)]; put("CurvedSlateRoof_SegmentGable", (9.5, -2, 3.6)); put("CurvedSlateRoof_SegmentGable", (19.5, 8, 3.6), 180); shot("curved_roofs", (-5.2, -14., 4.6), (8.4, .6, 2.9), 28, (7.7, -2.2))
def galleries():
    start(); facade("g1", 18.5, 5.0, [op(2., 1.1, 2.2, "door"), op(5., 1.3, 1.4, sill=.95), op(8.2, 1.1, 2.2, "door"), op(12.3, 2., 2.5, "double_door"), op(16., 1.5, 1.5, sill=.95)], trims=("stone",) * 5); slab(0, 18.5, .28, 4); ctx = Ctx(3); bx(ctx.b, FL, 0, 18.5, 4, 4.1, 0, 5, PLASTER, 4, r=0); mesh(ctx, "Back")
    [put("TimberGallery_NarrowBay2m5", (.5 + 2.5 * k, 0, 0)) for k in range(3)]; put("TimberGallery_NarrowEnd", (.5, 0, 0)); put("TimberGallery_NarrowEnd", (8., 0, 0), mirror=True); put("GalleryScreen_FoldingLeaf", (.5 + 5 + .625 + .071, G.NGY, 0), 0)
    [put("TimberGallery_WideBay5m", (9.3 + 5 * k, 0, 0)) for k in range(2)]; put("TimberGallery_WideEnd", (9.3, 0, 0)); put("TimberGallery_WideEnd", (19.3, 0, 0), mirror=True); put("GalleryScreen_SlidingTrack", (9.3 + 5., G.WGY, 0)); shot("galleries", (5.6, -15.5, 2.6), (9.6, -.8, 1.9), 27, (9., -4.1))
def balconies():
    start(1280, 720, ground=-3.15); d = lambda x, w=1.0: op(x, w, 2.2, "door"); facade("h", 15.5, 3.0, [d(1.7, .9), d(5.5, 1.1), d(9.6, .9), d(13., 1.5)], v0=-3.15, trims=("stone",) * 4); slab(0, 15.5, .28, 4); ctx = Ctx(3); bx(ctx.b, FL, 0, 15.5, 4, 4.1, 0, 3, PLASTER, 4, r=0); mesh(ctx, "Back")
    put("TimberBalcony_NarrowBoarded", (1.7, 0, 0)); put("TimberBalcony_Wide5m", (5.5, 0, 0)); put("StoneCorbelBalcony_BowFront", (9.6, 0, 0)); put("StoneCorbelBalcony_Balustrade", (13., 0, 0)); shot("balconies", (4.2, -13., -1.3), (7.9, 0, -.2), 30, (8.6, -2.), -3.15)
def stairs():
    start(); d = lambda x: op(x, 1., 2.2, "door", 3.); facade("s", 27., 6.4, [d(2.4), d(10.), op(19.5, 1., 2.2, "door", 3.), op(19.5, 1.1, 2.2, "door")], "rubble", trims=("stone",) * 4); slab(0, 27., .28, 4, 3.); slab(0, 27, .28, 4); ctx = Ctx(3); bx(ctx.b, FL, 0, 27., 4, 4.1, 0, 6.3, PLASTER, 4, r=0); mesh(ctx, "Back")
    put("TimberStair_Winding", (2.4, 0, 0)); put("StoneStair_WallTreads", (10., 0, 0)); put("TimberStair_DoubleFlight", (19.5, 0, 0)); shot("stairs", (9.8, -19.5, 3.4), (13., 0, 2.4), 27, (13., -2.))
SCENES = dict(lane=lane, townhouse=townhouse, workshops=workshops, curved_roofs=bowroofs, galleries=galleries, balconies=balconies, stairs=stairs)
if __name__ == "__main__": [f() for n, f in SCENES.items() if not PICK or n in PICK]
