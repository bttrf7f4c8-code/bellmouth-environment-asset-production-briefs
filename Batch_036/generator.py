#!/usr/bin/env python3
"""ORRA Batch_036 - Workshop and trades, compact and expanded versions: ORRA-0821 to 0840 (V2) and ORRA-1321 to 1340 (V3).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 821,1340  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from trade_base import *
MODS = ["trade_small", "trade_large", "trade_heavy"]
for m_ in MODS:
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
B = FBatch("Batch_036", CAT + ", compact and expanded versions", __file__, grid=.5)
NAMES = ['Carpenter workbench', 'Woodworker tool cabinet', 'Hand-tool wall pegboard', 'Wooden sawbuck', 'Finished timber plank stack', 'Weathered lumber offcut bundle', 'Ceramic kiln exterior', "Potter's wheel model", 'Pottery drying rack', 'Sailmaker cutting table', 'Rolled sailcloth bundle', 'Hanging sail repair panel', "Tailor's mannequin torso", 'Loom frame model', 'Coil of thread spools', 'Tanner worktable exterior', 'General repair clamp bench', 'Small parts drawer cabinet', 'Workbench task lamp', 'Workshop ventilation hood']
def add(num, desc, fn, role="primary", **kw):
    if fn in globals(): B.add(num, desc, NAMES[(num - 321) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
add(821, "BenchCupboard_FrontVise", "bench_cupboard")
add(822, "ToolChest_OpenLid", "tool_chest")
add(823, "NarrowToolRack_DoorSide", "narrow_rack")
add(824, "FoldingSawbuck_ThinLogs", "folding_sawbuck")
add(825, "BoardRack_Upright", "standing_boards")
add(826, "OffcutTub_Staves", "offcut_tub")
add(827, "TopKiln_LidRaised", "top_kiln")
add(828, "TreadleWheel_StandUp", "treadle_wheel")
add(829, "WareBoards_WallBrackets", "ware_boards")
add(830, "SailmakersBench_ToolTray", "sailmakers_bench")
add(831, "FoldedJib_TwoTies", "folded_jib")
add(832, "SmallJib_OneHook", "hung_jib")
add(833, "BenchForm_Waistcoat", "bench_form")
add(834, "TableLoom_FourLevers", "table_loom")
add(835, "SewingBox_FoldOutTrays", "sewing_box")
add(836, "FleshingBeam_RawHide", "fleshing_beam")
add(837, "ViseStand_CastFoot", "vise_stand")
add(838, "TiltBins_WallRack", "tilt_bins")
add(839, "ClampLamp_BendableNeck", "clamp_lamp")
add(840, "FumeArm_SwingFunnel", "fume_arm")
add(1321, "JoinersIsland_FourVises", "joiners_island")
add(1322, "ToolStore_GlazedDoors", "tool_store")
add(1323, "ToolWall_LongSaws", "tool_wall")
add(1324, "LogCradle_ChainDogs", "log_cradle")
add(1325, "TimberRack_ThreeTiers", "timber_rack")
add(1326, "OffcutBay_FourStalls", "offcut_bay")
add(1327, "CarKiln_ArchDoor", "car_kiln")
add(1327, "CarKiln_WareCar", "kiln_car", role="companion")
add(1327, "CarKiln_HingedDoor", "kiln_door", role="companion")
add(1328, "TwinWheels_BeltDrive", "twin_wheels")
add(1329, "WareTrolley_SixTiers", "ware_trolley")
add(1330, "LoftTable_SewingMachine", "loft_table")
add(1331, "ClothRack_FiveBolts", "cloth_rack")
add(1332, "WholeSail_RepairHoist", "whole_sail")
add(1333, "FittingForms_CoatAndSmock", "fitting_forms")
add(1334, "BroadLoom_OverheadBeater", "broad_loom")
add(1335, "SpoolCreel_FortyEight", "spool_creel")
add(1336, "TannersTable_StoneTrough", "tanners_table")
add(1337, "MachineBench_PillarDrill", "machine_bench")
add(1338, "RevolvingPartsCabinet_EightSides", "parts_tower")
add(1339, "RiseFallLamp_ThreeShades", "rise_fall_lamp")
add(1340, "ForgeHood_FanDrum", "forge_hood")
def main(): return B.run()
if __name__ == "__main__": main()
