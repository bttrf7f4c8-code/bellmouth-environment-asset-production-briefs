#!/usr/bin/env python3
"""Group pictures of Batch_044: quayside, hillside and repaired pieces side by side on simple ground.     python scenes.py [name,name]      Needs bpy.

Buildings and walls are the delivered meshes from source/Batch_044.blend. Ground, water and the figure are stand-ins made here; they are not part of the batch.
ORRA_QUICK=1 makes small test pictures, ORRA_OUT=<folder> writes them somewhere else, ORRA_BLEND=<file> reads another .blend. Writes previews/scene_<name>.png."""
import math, os, sys
PICK = [q for a in sys.argv[1:] for q in a.split(",")]; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import numpy as np, bpy
from mathutils import Vector, Matrix
import orra_core as core
QUICK, OUT, BLEND = bool(os.environ.get("ORRA_QUICK")), os.environ.get("ORRA_OUT", f"{HERE}/previews"), os.environ.get("ORRA_BLEND", f"{HERE}/source/Batch_044.blend"); ME = {}
def mat(name, rgb, rough):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = (*rgb, 1); p.inputs["Roughness"].default_value = rough; return m
def start(w=1280, h=720, samples=20, threads=2):
    bpy.ops.wm.open_mainfile(filepath=BLEND); ME.clear()
    for o in list(bpy.data.objects):
        if o.type == "MESH" and o.name.startswith("ORRA-"): ME[o.name.split("_", 1)[1]] = o.data
        if not o.name.startswith("PV_"): bpy.data.objects.remove(o)
    core.setup_render(*((800, 450, 6) if QUICK else (w, h, samples)), threads); bpy.context.scene.view_settings.exposure = .2; [setattr(bpy.data.objects[n], "hide_render", n != "PV_Figure") for n in ("PV_Figure", "PV_Cube1m", "PV_Ground")]
    ME["_g"] = mat("S_Ground", (.17, .165, .15), .95); ME["_u"] = mat("S_Bank", (.10, .115, .07), .95); ME["_w"] = mat("S_Water", (.012, .022, .026), .08)
def put(name, at=(0, 0, 0), yaw=0.):
    o = bpy.data.objects.new("S_" + name, ME[name]); o.matrix_world = Matrix.Translation(at) @ Matrix.Rotation(math.radians(yaw), 4, "Z"); bpy.context.scene.collection.objects.link(o)
def slab(x0, x1, y0, y1, z, m="_g", z1=None, deep=6.):
    """Block of ground with its top at z (z1 = height at the x1 end)."""
    z1 = z if z1 is None else z1; V = [(x0, y0, z), (x1, y0, z1), (x1, y1, z1), (x0, y1, z)]; V += [(x, y, min(z, z1) - deep) for x, y, _ in V]; me = bpy.data.meshes.new("S_slab"); me.from_pydata(V, [], [(0, 1, 2, 3), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]); me.materials.append(ME[m]); o = bpy.data.objects.new("S_slab", me); bpy.context.scene.collection.objects.link(o)
def shot(name, eye, look, lens=28, figure=(0, 0, 0)):
    s = bpy.context.scene; cam = bpy.data.objects["PV_Cam"]; cam.data.lens = lens; cam.data.shift_x = cam.data.shift_y = 0; cam.location = eye; cam.rotation_euler = (Vector(look) - Vector(eye)).to_track_quat("-Z", "Y").to_euler(); bpy.data.objects["PV_Figure"].location = figure
    s.render.filepath = f"{OUT}/scene_{name}.png"; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True); print("scene", name, flush=True)
FAR = 160.
# ---------------------------------------------------------------- the pictures; every piece is lifted so that its own ground height meets the paving at z = 0
def quay():
    start(); slab(-FAR, FAR, -9.0, FAR, 0.); slab(-FAR, FAR, -FAR, -9.0, -1.9, "_w")
    put("MerchantHouseQuay", (0, 0, 1.20)); put("WaterGateQuay", (9.6, .6, 0)); put("FishermansHouseQuay", (14.6, 0, 1.05)); put("WarehouseQuay", (26.5, 0, 1.10)); put("StairTowerQuay", (-4.4, 0, .90)); put("ApartmentsQuay", (-19., 0, .95)); shot("quay", (30.5, -20.5, 3.4), (12.5, 1.5, 3.6), 24, (16.5, -5.6, 0))
def quay_corner():
    start(); slab(-FAR, FAR, -7.0, FAR, -.90); slab(-FAR, FAR, -FAR, -7.0, -2.8, "_w"); put("TimberFrameQuay", (0, 0, 0)); put("LimestoneWallQuay", (4, 0, 0)); put("CurvedCornerQuay", (8, 0, 0)); put("PlasterWallQuay", (10, 2, 0), 90); put("LimestoneWallQuay", (10, 6, 0), 90); put("PlasterWallQuay", (-4, 0, 0)); put("ArcadeBayQuay", (-8.4, 0, 0)); shot("quay_corner", (15.6, -10.6, 1.4), (6.3, 1., .9), 28, (12.4, -2.6, -.90))
def terrace():
    start(); r = .95 / 5.4; X0 = -26.; slab(X0, 30., -40., 0.2, -1.15 + X0 * r, z1=-1.15 + 30. * r); slab(X0, 30., 0.2, FAR, -1. + X0 * r, "_u", z1=-1. + 30. * r); slab(-FAR, X0, -40., FAR, -1.15 + X0 * r)
    for i, n in enumerate(("Lower", "Middle", "Middle", "Upper")): put("ApartmentsHill_" + n, (5.4 * i, 0, .95 * i))
    put("StairArchHill", (-6.6, 1.2, -2.0)); shot("terrace", (15.5, -17., 3.0), (7.4, 0, 4.1), 24, (9.5, -4.2, -1.15 + 9.5 * r))
def two_streets():
    start(); slab(-FAR, FAR, -FAR, 3.0, -.15); lots = (("FishermansHouseHill", 0., 7.6, 4.75, 2.75), ("MerchantHouseHill", 8.6, 19.6, 5.75, 2.95), ("CouncilHallHill", 20.6, 38.6, 7.15, 3.55))
    for n, x0, x1, y, z in lots: put(n, (x0, 0, 0)); slab(x0 - (90 if x0 == 0 else .5), x1 + (90 if x0 > 20 else .5), y, FAR, z, "_u"); slab(x0 - .5, x1 + .5, 2.9, y + .1, -.15)
    shot("two_streets", (36.5, -19., 2.6), (18.2, 2.5, 4.2), 24, (21.0, -4.4, -.15))
def old_lane():
    start(); slab(-FAR, FAR, -FAR, FAR, -.15); put("ApartmentsRepaired", (-13.2, 0, 0)); put("MerchantHouseRepaired", (0, 0, 0)); put("ArchwayRepaired", (9.0, 1.2, -.15)); put("FishermansHouseRepaired", (13.6, 0, 0)); put("WarehouseRepaired", (24.0, -1.0, 0)); shot("old_lane", (27.0, -15.5, 1.8), (9.8, 1., 3.4), 24, (15.6, -4.2, -.15))
def old_square():
    start(); slab(-FAR, FAR, -FAR, FAR, -.15); put("MarketHallRepaired", (0, 0, 0)); [put("ArcadeBayRepaired" if i == 1 else "ArcadeBayQuay", (14.5 + 4 * i, 16.5, 0 if i == 1 else 0)) for i in (1,)]; put("ChapelRepaired", (25.5, 9.0, .18)); put("CouncilHallRepaired", (-1.0, 22.5, 0)); put("ChamferedCornerRepaired", (14.0, 21.0, 0)); shot("old_square", (22.0, -9.5, 1.8), (10.5, 9.5, 3.3), 24, (15.4, 1.6, -.15))
SCENES = [quay, quay_corner, terrace, two_streets, old_lane, old_square]
if __name__ == "__main__":
    for f in SCENES:
        if not PICK or f.__name__ in PICK: f()
