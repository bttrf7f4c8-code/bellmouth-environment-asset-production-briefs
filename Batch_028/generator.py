#!/usr/bin/env python3
"""ORRA Batch_028 - Kitchen, bakery and dining, cottage and bakery versions: ORRA-0781 to 0800 (V2) and ORRA-1281 to 1300 (V3).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 781,1300  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit_base import *
MODS = ["kit_home", "kit_bakery"]
for m_ in MODS:
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
B = FBatch("Batch_028", CAT + ", cottage and bakery versions", __file__, grid=.5)
NAMES = ["Cast iron cooking range", "Masonry bread oven exterior", "Ceramic hearth surround", "Wooden baker prep counter", "Stone kitchen worktop", "Wooden kneading board", "Rolling pin model", "Stacked bread loaves", "Hanging cookware rack", "Cast cooking pot with lid",
         "Copper kettle", "Stone mortar and pestle", "Ceramic mixing bowl", "Glazed serving plate", "Serving spoon mesh", "Cutting board model", "Wooden pantry cabinet", "Open spice jar rack", "Communal wooden dining table", "Kitchen washing basin"]
def add(num, desc, fn, role="primary", **kw):
    if fn in globals(): B.add(num, desc, NAMES[(num - 281) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
add(781, "CornerStove_ArchedDoor", "corner_stove")
add(782, "OvenBulge_SlateCone", "oven_bulge")
add(782, "OvenBulge_MouthFront", "oven_mouth", role="companion")
add(783, "TiledArch_FireBasket", "tiled_arch")
add(784, "GreenCupboard_KneadingSlide", "green_cupboard")
add(785, "WallSlab_IronBrackets", "wall_slab")
add(786, "RoundBoard_RimAndScraper", "round_board")
add(787, "TaperedPin_LeatherLoop", "tapered_pin")
add(788, "CutLoaf_SmallBoard", "cut_loaf")
add(789, "PegRail_NarrowShelf", "peg_rail")
add(790, "SmallPot_BailHandle", "small_pot")
add(791, "OneCupKettle_SideGrip", "side_kettle")
add(792, "HandMortar_PouringLip", "hand_mortar")
add(793, "BatterBowl_LoopHandle", "batter_bowl")
add(794, "ShellDish_FlutedRim", "shell_dish")
add(795, "TastingSpoon_HookEnd", "tasting_spoon")
add(796, "HerbBoard_RockerKnife", "herb_board")
add(797, "HangingSafe_LatticeDoor", "hanging_safe")
add(798, "BracketShelves_SpiceJars", "bracket_shelves")
add(799, "DropLeafTable_GateLeg", "drop_leaf_table")
add(800, "WallBasin_CopperBowl", "wall_basin")
add(1281, "BakeryRange_CopperHood", "bakery_range")
add(1282, "TownOven_TwoMouths", "town_oven")
add(1283, "HallHearth_CeramicColumns", "hall_hearth")
add(1284, "BakeryBench_DoughTroughs", "bakery_bench")
add(1285, "StoneIsland_FourPiers", "stone_island")
add(1286, "LongBoard_ThreeRims", "long_board")
add(1287, "DoughRoller_OnCradle", "dough_roller")
add(1288, "CarryBoard_SixteenLoaves", "carry_board")
add(1289, "OvalRack_CeilingChains", "oval_rack")
add(1290, "StockCauldron_IronStand", "stock_cauldron")
add(1291, "TeaUrn_TwoTaps", "tea_urn")
add(1292, "FloorMortar_GuidedPestle", "floor_mortar")
add(1293, "DoughBasin_TwoLugs", "dough_basin")
add(1294, "FishPlatter_OvalLugs", "fish_platter")
add(1295, "StirPaddle_BrassShoe", "stir_paddle")
add(1296, "BreadBoard_CrumbTrough", "bread_board")
add(1297, "PantryWall_ThreeBays", "pantry_wall")
add(1298, "SpiceWall_DrawersAndJars", "spice_wall")
add(1299, "HallTable_EighteenSeats", "hall_table")
add(1300, "WashTrough_CopperPipe", "wash_trough")
def main(): return B.run()
if __name__ == "__main__": main()
