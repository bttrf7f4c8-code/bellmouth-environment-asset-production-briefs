#!/usr/bin/env python3
"""ORRA Batch_043 - Wayfinding and civic identity: small footpath signs (V2, ORRA-0981 to 1000) and large signs for squares, roads and the harbour (V3, ORRA-1481 to 1500).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 981,1481  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sign_base import *
for m_ in ("sign_small", "sign_large"): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
B = FBatch("Batch_043", CAT + ", small and large signs", __file__, grid=.25)
NAMES = ["Bellmouth district welcome sign", "Harbor cooperative signboard", "Town market direction sign", "River crossing direction marker", "Farm route marker", "Mountain trail marker", "Residential lane number sign", "Town map board with replaceable insert", "Dock berth number plate",
         "Ferry timetable board with blank fields", "Clinic opening-hours sign", "School entrance sign", "Public library sign", "Crafts cooperative doorway emblem", "Public water source marker", "Protected planted verge marker", "Closed maintenance gate sign", "Settlement plot marker",
         "Meridian research trail sign", "Original civic flag and mounting pole"]
def add(num, desc, fn, role="primary", **kw): B.add(num, desc, NAMES[(num - 481) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
C_ = dict(role="companion")
# ---------------------------------------------------------------- V2, small signs
add(981, "BoundaryStone_NameTiles", "boundary_stone"); add(981, "BoundaryStone_Blank", "boundary_stone", blank=True, **C_)
add(982, "CooperativeFish_Bracket", "fish_sign"); add(982, "CooperativeFish_Blank", "fish_sign", blank=True, **C_)
add(983, "MarketPost_Basket", "market_post"); add(983, "MarketPost_Blank", "market_post", blank=True, **C_)
add(984, "CrossingPost_HandRope", "crossing_post"); add(984, "CrossingPost_RopeEnd", "crossing_post", rope=False, **C_)
add(985, "FarmStake_PlowShare", "farm_share")
add(986, "TrailSlab_PaintBand", "trail_slab")
add(987, "DoorNumber_OvalPlate", "door_number"); add(987, "DoorNumber_Empty", "door_number", blank=True, **C_)
add(988, "PathMap_StoneDesk", "path_map"); add(988, "PathMap_Empty", "path_map", insert=False, **C_); add(988, "PathMap_Plate", "path_map", frame=False, **C_)
add(989, "BerthFloat_RopeHung", "berth_float"); add(989, "BerthFloat_Blank", "berth_float", blank=True, **C_)
add(990, "FerryPegs_LandingBoard", "ferry_pegs")
add(991, "ClinicTag_SlideOpen", "clinic_tag"); add(991, "ClinicTag_SlideClosed", "clinic_tag", state="CLOSED", **C_)
add(992, "SchoolPickets_Bell", "school_pickets"); add(992, "SchoolPickets_Blank", "school_pickets", blank=True, **C_)
add(993, "LibraryShelf_FiveBooks", "library_spines"); add(993, "LibraryShelf_Blank", "library_spines", blank=True, **C_)
add(994, "CraftsSeal_DoorRing", "crafts_seal")
add(995, "WaterPlate_CupChain", "water_plate")
add(996, "VergeLeaf_WillowHoops", "verge_leaf")
add(997, "ChainClosure_RedDisc", "chain_closure"); add(997, "ChainClosure_Blank", "chain_closure", blank=True, **C_)
add(998, "PlotPegs_String", "plot_peg"); add(998, "PlotPegs_Blank", "plot_peg", blank=True, **C_)
add(999, "MeridianStud_SplitStone", "meridian_stud"); add(999, "MeridianStud_Blank", "meridian_stud", blank=True, **C_)
add(1000, "DoorFlag_AngledStaff", "door_flag"); add(1000, "DoorFlag_EmptyStaff", "door_flag", flag=False, **C_); add(1000, "DoorFlag_Cloth", "door_flag", pole=False, **C_)
# ---------------------------------------------------------------- V3, large signs
add(1481, "WelcomeGantry_StonePiers", "welcome_gantry"); add(1481, "WelcomeGantry_Blank", "welcome_gantry", blank=True, **C_)
add(1482, "CooperativeRoofSign_8m", "roof_sign"); add(1482, "CooperativeRoofSign_Blank", "roof_sign", blank=True, **C_)
add(1483, "MarketMast_BasketUp", "market_mast"); add(1483, "MarketMast_Closed", "market_mast", basket=False, **C_); add(1483, "MarketMast_Basket", "market_mast", mast=False, **C_); add(1483, "MarketMast_Blank", "market_mast", blank=True, **C_)
add(1484, "CrossingBeacon_Diamond", "crossing_beacon"); add(1484, "CrossingBeacon_Blank", "crossing_beacon", blank=True, **C_)
add(1485, "FarmWheel_FiveBoards", "farm_wheel"); add(1485, "FarmWheel_Blank", "farm_wheel", blank=True, **C_)
add(1486, "TrailBeacon_CairnDrum", "trail_beacon"); add(1486, "TrailBeacon_Blank", "trail_beacon", blank=True, **C_)
add(1487, "QuarterColumn_FourFaces", "quarter_column"); add(1487, "QuarterColumn_Blank", "quarter_column", blank=True, **C_)
for d_ in "0123456789": add(1487, f"NumberPlate_{d_}", "number_plate", ch=d_, **C_)
add(1488, "MapWall_ThreeBays", "map_hall"); add(1488, "MapWall_Empty", "map_hall", insert=False, **C_); add(1488, "MapWall_Sheet", "map_hall", frame=False, **C_)
add(1489, "BerthVee_TwoBoards", "berth_vee"); add(1489, "BerthVee_Blank", "berth_vee", blank=True, **C_)
add(1490, "FerryBoard_GlassHood", "ferry_hall")
add(1491, "ClinicLantern_Open", "clinic_pylon"); add(1491, "ClinicLantern_Closed", "clinic_pylon", state="CLOSED", **C_); add(1491, "ClinicLantern_NoWord", "clinic_pylon", blank=True, **C_)
add(1492, "SchoolArch_ThreeHoops", "school_arch"); add(1492, "SchoolArch_Blank", "school_arch", blank=True, **C_)
add(1493, "LibraryBlade_OpenBook", "library_blade"); add(1493, "LibraryBlade_Blank", "library_blade", blank=True, **C_)
add(1494, "CraftsTympanum_CogRing", "crafts_tympanum")
add(1495, "WaterBeacon_CopperDrop", "water_beacon")
add(1496, "VergeRail_ThreeLeaves", "verge_rail")
add(1497, "ClosedBarrier_TwoLamps", "closed_barrier"); add(1497, "ClosedBarrier_Blank", "closed_barrier", blank=True, **C_)
add(1498, "PlotBoard_MeasuringStaff", "plot_board"); add(1498, "PlotBoard_Blank", "plot_board", blank=True, **C_)
add(1499, "MeridianPylon_ThreeRings", "meridian_pylon"); add(1499, "MeridianPylon_Blank", "meridian_pylon", blank=True, **C_)
add(1500, "HarborMast_YardFlags", "harbor_mast"); add(1500, "HarborMast_Bare", "harbor_mast", flags=False, **C_); add(1500, "HarborMast_FlagFlat", "harbor_mast", cloth="flag", **C_)
def main(): return B.run()
if __name__ == "__main__": main()
