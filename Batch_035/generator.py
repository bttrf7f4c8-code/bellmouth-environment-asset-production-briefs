#!/usr/bin/env python3
"""ORRA Batch_035 - Homes, textiles and interiors, compact and larger versions: ORRA-0801 to 0820 (V2) and ORRA-1301 to 1320 (V3).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 801,1320  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from home_base import *
MODS = ["home_small", "home_large"]
for m_ in MODS:
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
B = FBatch("Batch_035", CAT + ", compact and larger versions", __file__, grid=.5)
NAMES = ['Wooden single bed frame', 'Double bed frame', 'Rolled sleeping mat', 'Layered woven blanket', 'Simple pillow model', 'Traditional wooden wardrobe', 'Drawer chest', 'Small side table', 'Low woven stool', 'Dining chair', 'Upholstered bench cushion', 'Bookshelf with mixed books', 'Small folding screen', 'Curtain rail with draped curtain', 'Doorway hanging textile', 'Handwoven floor rug', 'Practical ceramic vase', 'Framed landscape picture model', 'Wooden coat hooks', 'Laundry hamper']
def add(num, desc, fn, role="primary", **kw):
    if fn in globals(): B.add(num, desc, NAMES[(num - 301) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
add(801, "CaptainBed_ThreeDrawers", "captain_bed")
add(801, "CaptainBed_Bedding", "captain_bedding", role="companion")
add(802, "LoftBed_Ladder", "loft_bed")
add(802, "LoftBed_Bedding", "loft_bedding", role="companion")
add(803, "UprightMat_ShoulderStrap", "upright_mat")
add(804, "BlanketLadder_TwoThrows", "blanket_ladder")
add(805, "NeckRoll_TiedEnds", "neck_roll")
add(806, "CornerWardrobe_LouvredDoor", "corner_wardrobe")
add(807, "TallChest_SixDrawers", "tall_chest")
add(808, "WallTable_FoldingLeaf", "wall_table")
add(809, "FoldingStool_LeatherStraps", "folding_stool")
add(810, "SpindleChair_ThreeLegs", "three_leg_chair")
add(811, "RoundSeatPad_TieOn", "seat_pad")
add(812, "HangingShelf_CurvedSides", "hanging_shelf")
add(813, "ReedScreen_TwoLeaves", "reed_screen")
add(814, "HalfCurtain_BrassRod", "half_curtain")
add(815, "BeadStrips_NarrowDoor", "bead_strips")
add(816, "RoundRug_BraidedCoil", "round_rug")
add(817, "WallVase_DriedTeasels", "wall_vase")
add(818, "SmallPictures_GroupOfFour", "small_frames")
add(819, "HookBoard_HatAndBag", "hook_board")
add(820, "WallSack_IronHoop", "wall_hamper")
add(1301, "BunkBed_TwoBerths", "bunk_bed")
add(1301, "BunkBed_Bedding", "bunk_bedding", role="companion")
add(1302, "FamilyBed_CurtainPosts", "family_bed")
add(1302, "FamilyBed_Bedding", "family_bedding", role="companion")
add(1303, "MatRack_FiveRolls", "mat_rack")
add(1304, "BlanketCrate_TwoStacks", "blanket_crate")
add(1305, "FloorCushions_PileOfThree", "floor_cushions")
add(1306, "FamilyWardrobe_ThreeBays", "family_wardrobe")
add(1306, "FamilyWardrobe_Door", "family_wardrobe_door", role="companion")
add(1307, "LowChest_NineDrawers", "low_chest")
add(1308, "LongSideTable_LowerShelf", "long_side_table")
add(1309, "RushBench_TwoSeats", "rush_bench")
add(1310, "RockingChair_LadderBack", "rocking_chair")
add(1311, "SettleCushions_SeatAndBack", "settle_cushions")
add(1312, "LibraryWall_ThreeBays", "library_wall")
add(1312, "LibraryWall_RollingLadder", "library_ladder", role="companion")
add(1313, "FiveLeafScreen_PaintedMarsh", "five_leaf_screen")
add(1314, "WideCurtain_Pelmet", "wide_curtain")
add(1315, "DoublePortiere_TiedBack", "double_portiere")
add(1316, "HallRug_ShellPattern", "hall_rug")
add(1317, "FloorJar_Branches", "floor_jar")
add(1318, "Triptych_HarbourPanorama", "triptych")
add(1319, "HallStand_BenchAndHooks", "hall_stand")
add(1320, "HamperTrolley_ThreeSacks", "hamper_trolley")
def main(): return B.run()
if __name__ == "__main__": main()
