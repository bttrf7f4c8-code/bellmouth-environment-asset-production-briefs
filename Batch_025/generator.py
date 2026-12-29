#!/usr/bin/env python3
"""ORRA Batch_025 - Farms, orchards and gardens, household and communal versions: ORRA-0701 to 0720 (V2) and ORRA-1201 to 1220 (V3).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 701,1216  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from farm_base import *
MODS = ["farm_small", "farm_large", "farm_glass"]
for m_ in MODS:
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
import orra_core, orra_dock, dock_list
orra_dock.named(orra_core, dock_list.PARTS)          # parts that hung in the air (named one by one in dock_list.py)
B = FBatch("Batch_025", CAT + ", household and communal versions", __file__, grid=.5)
NAMES = ["Raised timber vegetable bed", "Raised stone herb bed", "Long furrowed field strip", "Harvested stubble field patch", "Mature grain row", "Young grain row", "Leafy vegetable row", "Climbing bean trellis", "Berry cane row", "Orchard support stake",
         "Primitive irrigation channel", "Watering trough garden", "Low orchard fence", "Woven field fence", "Farm field gate", "Small seedling greenhouse", "Compost bin module", "Farm tool shelter", "Fruit harvest basket", "Stacked hay bales"]
def add(num, desc, fn, role="primary", **kw):
    if fn in globals(): B.add(num, desc, NAMES[(num - 201) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
add(701, "PlanterTable_Yard", "planter_table")
add(702, "HerbSpiral_FieldStone", "herb_spiral")
add(703, "KitchenPlot_FourRidges", "kitchen_plot")
add(704, "StubblePatch_Stook", "stubble_stook")
add(705, "GrainClump_Flowers", "grain_clump")
add(706, "SeedPatch_BirdStrings", "seed_patch")
add(707, "ClocheRow_GlassBells", "cloche_row")
add(708, "BeanWigwam_SevenPoles", "bean_wigwam")
add(709, "BerryBush_HoopRing", "berry_bush")
add(710, "TreeGuard_WickerStake", "tree_guard")
add(711, "ClayGutter_StoneBed", "clay_gutter")
add(711, "ClayGutter_StoneBed_Water", "clay_gutter_water", role="companion")
add(712, "DipBarrel_BoardLid", "dip_barrel")
add(713, "HoopEdging_BentWillow", "hoop_edging")
add(714, "ReedScreen_Movable", "reed_screen")
add(715, "GardenGateway_StonePiers", "garden_gate")
add(715, "GardenGateway_GreenLeaf", "garden_gate_leaf", role="companion")
add(716, "LeanToFrame_WallGlass", "lean_to_glass")
add(717, "CompostBasket_Wattle", "compost_basket")
add(718, "ToolCupboard_TwoDoors", "tool_cupboard")
add(719, "GatheringTrug_Vegetables", "trug")
add(720, "HayCock_ThreePoles", "hay_cock")
add(1201, "TierBed_LongTwoLevel", "tier_bed")
add(1202, "HerbCircle_DippingBasin", "herb_circle")
add(1203, "ContourField_Bend22", "contour_field")
add(1204, "StubbleField_CartRuts", "stubble_field")
add(1205, "GrainBlock_TroddenLane", "grain_block")
add(1206, "YoungGrain_DrilledBlock", "drill_block")
add(1207, "VegetableField_ChardRows", "veg_block")
add(1208, "BeanTunnel_WalkThrough", "bean_tunnel")
add(1209, "CaneRow_TPosts", "cane_row")
add(1210, "Espalier_TwoTrees", "espalier")
add(1211, "SluiceChannel_HandWheel", "sluice_channel")
add(1211, "SluiceChannel_HandWheel_Water", "channel_water", role="companion")
add(1211, "SluiceChannel_Straight", "channel_plain", role="companion")
add(1211, "SluiceChannel_Straight_Water", "channel_water_flat", role="companion")
add(1212, "StepTanks_HandPump", "step_tanks")
add(1213, "FieldWall_DryStoneRail", "drywall_rail")
add(1214, "HighWattle_Braced", "high_wattle")
add(1215, "WagonGateway_ThreePiers", "wagon_gateway")
add(1215, "WagonGateway_WagonLeaf", "wagon_leaf", role="companion")
add(1215, "WagonGateway_SideLeaf", "side_leaf", role="companion")
add(1216, "GlassHall_Bay", "glass_bay")
add(1216, "GlassHall_DoorBay", "glass_door_bay", role="companion")
add(1216, "GlassHall_DoorLeaf", "glass_leaf", role="companion")
add(1216, "GlassHall_Gable", "glass_gable", role="companion")
add(1216, "GlassHall_Staging", "staging", role="companion")
add(1216, "GlassHall_VineRow", "vine_row", role="companion")
add(1217, "CompostRow_ThreeBays", "compost_row")
add(1218, "CartBarn_HayLoft", "cart_barn")
add(1219, "HarvestStand_TwelveCrates", "harvest_stand")
add(1220, "HayRick_StaddleStones", "thatched_rick")
def main(): return B.run()
if __name__ == "__main__": main()
