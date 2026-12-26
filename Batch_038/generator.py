#!/usr/bin/env python3
"""ORRA-0861..0880 (V2, what one household sells) and ORRA-1361..1380 (V3, large communal stands) - Bellmouth markets and food supplies.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only 861,1363 --previews
Table goods have the origin in the middle of the underside, everything else at floor level, hanging pieces at the hook. Moving parts are separate meshes with the origin on the pin, hinge or slide;
PARTS lists where they sit on the fixed part.
"""
import importlib, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from food_base import *
for m_ in ("food_small_a", "food_small_b", "food_large_a", "food_large_b"):
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("__")})
B = FBatch("Batch_038", CAT + ", household and communal versions", __file__, grid=.5)
NAMES = ["Produce market display crate", "Stack of fish baskets", "Wooden weighing scale model", "Market basket of fruit", "Market basket of root vegetables", "Pottery vendor display", "Textile vendor cloth pile", "Dry goods sack stack", "Ceramic oil jar set", "Hanging dried herb bundles",
         "Bundles of cured fish model", "Hanging dried fruit strings", "Wooden flour barrel", "Crate with bread assortment", "Cheese wheel display model", "Small merchant till box", "Market price placard stand", "Rain-covered produce tray", "Closed stall canvas cover", "Vendor handcart canopy"]
PARTS = {}                                                 # fixed mesh -> [(moving part, position, yaw or (x, y, z) angles in degrees)] for previews and scenes
def add(num, desc, fn, role="primary", parts=(), **kw):
    if fn not in globals(): return
    B.add(num, desc, NAMES[(num - 861) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
    if parts: PARTS[desc] = list(parts)
# ---------------------------------------------------------------- V2, one household
add(861, "DoorstepCrates_Apples", "step_crates")
add(862, "Creels_Stacked", "creel_stack")
add(863, "Steelyard_Stand", "steelyard_stand", parts=[("Steelyard_Beam", (STEEL["x"], STEEL["y"], STEEL["z"]), 0)])
add(863, "Steelyard_Beam", "steelyard_beam", role="companion")
add(864, "SplintTrug_Fruit", "splint_trug")
add(865, "BackPannier_Roots", "back_pannier")
add(866, "PedlarPottery_Cloth", "pedlar_pots")
add(867, "ClothPedlar_PackFrame", "cloth_packframe")
add(868, "GrainBench_Sacks", "grain_bench")
add(869, "OilCarrier_FourJars", "oil_carrier")
add(870, "HerbHoop_Hanging", "herb_hoop")
add(871, "FishPegboard_Wall", "fish_pegboard")
add(872, "StringStar_Stand", "star_stand", parts=[("StringStar_Star", (0, 0, STAR["z"]), 12)])
add(872, "StringStar_Star", "star_strings", role="companion")
add(873, "FlourKeg_Stool", "flour_keg")
add(874, "BreadTray_FoldingStand", "bread_tray")
add(875, "CheeseStand_Turned", "cheese_stand", parts=[("CheeseStand_Bell", (0, 0, CHS["z"]), 0)])
add(875, "CheeseStand_Bell", "cheese_bell", role="companion")
add(876, "BeltTill_Box", "belt_till", parts=[("BeltTill_Lid", (.170, 0, TILL["z"] - .0025), 0)])
add(876, "BeltTill_Lid", "belt_till_lid", role="companion")
add(877, "StickPlacards_Block", "stick_placards")
add(878, "UmbrellaTray_Produce", "umbrella_tray")
add(879, "CoveredTrestle_Night", "covered_trestle")
add(880, "HandTruck_RainHood", "truck_hood")
# ---------------------------------------------------------------- V3, the whole town
add(1361, "ProduceTerrace_TwoSided", "terrace")
add(1362, "HerringBaskets_Skid", "cran_stack")
add(1363, "PlatformScale_Body", "platform_scale", parts=[("PlatformScale_Arm", PSC["p"], 0)])
add(1363, "PlatformScale_Arm", "platform_arm", role="companion")
add(1364, "BasketRack_GreenIron", "basket_rack")
add(1365, "RootHamper_Trolley", "root_hamper")
add(1366, "PotteryRack_TwoSided", "pottery_rack")
add(1367, "ClothGantry_GreenIron", "cloth_gantry")
add(1368, "SackStore_Stack", "sack_store")
add(1369, "OilCradles_Stand", "oil_cradles", parts=[("OilCradles_Jar", (x, 0, JAR["z"]), (a, 0, 0)) for x, a in zip(JAR["x"], (0, 28, 0))])
add(1369, "OilCradles_Jar", "oil_jar", role="companion")
add(1370, "HerbGrid_Ceiling", "herb_grid")
add(1371, "FishPress_Stack", "fish_press")
add(1372, "FruitGarlands_Stand", "fruit_garlands")
add(1373, "FlourCask_SlideGate", "flour_cask")
add(1374, "BreadCart_Steps", "bread_cart")
add(1375, "CheeseWall_Table", "cheese_wall")
add(1376, "CashDesk_Grille", "cash_desk", parts=[("CashDesk_Drawer", (0, DESK["y"], DESK["z"]), 0)])
add(1376, "CashDesk_Drawer", "cash_drawer", role="companion")
add(1377, "PriceBoard_TwelveSlates", "price_board")
add(1378, "ButterflyStall_LongTable", "butterfly_stall")
add(1379, "DoubleStall_Closed", "double_stall")
add(1380, "DrayCanopy_FoldingWing", "dray_canopy")
def _parts(obj):
    """Copies of the moving parts at their place on the fixed part, for the pictures only."""
    import bpy; from mathutils import Matrix, Euler
    out = []; by = {o.name.split("_", 1)[1]: o for o in bpy.data.objects if o.name.startswith("ORRA-")}
    for d, p, y in PARTS.get(obj.name.split("_", 1)[1], ()):
        if d in by: c = bpy.data.objects.new("PVP_" + d, by[d].data); bpy.context.scene.collection.objects.link(c); c.matrix_world = obj.matrix_world @ Matrix.Translation(p) @ Euler([math.radians(q) for q in (y if isinstance(y, tuple) else (0, 0, y))]).to_matrix().to_4x4(); out.append(c)
    bpy.context.view_layer.update(); return out
def _with_parts():
    """Previews of a fixed part show it with its moving parts in place."""
    import bpy
    fp, cu = core.frame_preview, core.closeup
    def preview(objs, path, **k): c = _parts(objs[0]); fp(list(objs) + c, path, **k); [bpy.data.objects.remove(o) for o in c]
    def close(obj, path, **k):
        c = _parts(obj)
        if c:                                              # one joined copy, because closeup() shows a single object
            q = obj.copy(); q.data = obj.data.copy(); bpy.context.scene.collection.objects.link(q)
            for o in c: o.data = o.data.copy()
            bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in [q] + c]; bpy.context.view_layer.objects.active = q; bpy.ops.object.join(); q.data.update(); cu(q, path, **k); bpy.data.objects.remove(q)
        else: cu(obj, path, **k)
    core.frame_preview, core.closeup = preview, close
def main():
    _with_parts(); _sr = core.setup_render; core.setup_render = lambda w=960, h=600, samples=24, threads=2: _sr(w, h, samples, threads); return B.run()
if __name__ == "__main__": main()
