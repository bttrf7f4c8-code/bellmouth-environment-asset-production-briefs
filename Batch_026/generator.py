#!/usr/bin/env python3
"""ORRA Batch_026 - Lighting and street furniture, lane and square versions: ORRA-0761 to 0780 (V2) and ORRA-1261 to 1280 (V3).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 761,1280  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from civ_base import *
MODS = ["civ_lane", "civ_square"]
for m_ in MODS:
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
B = FBatch("Batch_026", CAT + ", lane and square versions", __file__, grid=.5)
NAMES = ["Freestanding wrought street lamp", "Low courtyard bollard light", "Small suspended lantern", "Hanging glass pendant lamp", "Oil-style table lantern", "Wall sconce with shield", "Window candle holder", "Public wooden bench", "Curved stone bench",
         "Covered bus-style waiting bench", "Courtyard picnic table", "Street drinking cup stand", "Low decorative planter", "Tall ceramic street planter", "City noticeboard frame", "Town directional signpost", "Rope clothesline between posts",
         "Courtyard shade canopy", "Outdoor drying rack", "Street clock or shift bell housing"]
def add(num, desc, fn, role="primary", **kw):
    B.add(num, desc, NAMES[(num - 261) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
add(761, "LaneCrook_HookLamp", "lane_crook")
add(762, "DoorstepLight_StoneNiche", "doorstep_light")
add(763, "PorchLantern_PulleyBracket", "porch_lantern")
add(764, "PassagePendant_BellGlass", "passage_pendant")
add(765, "NightLamp_FingerLoop", "night_lamp")
add(766, "CornerSconce_CopperLeaves", "corner_sconce")
add(767, "WindowJar_WireHanger", "window_jar")
add(768, "WallBench_FoldDown", "fold_bench")
add(769, "CornerSeat_QuarterStone", "corner_seat")
add(770, "WallSeat_ShakeHood", "shed_seat")
add(771, "LaneTable_TwoStools", "lane_table")
add(772, "CupShelf_WallTap", "cup_shelf")
add(773, "DoorstepTrough_FoldedCopper", "copper_trough")
add(774, "ClayPot_DoorShrub", "clay_pot_shrub")
add(775, "NoticeCase_WallGlass", "wall_case")
add(776, "CornerFingers_TwoBoards", "corner_fingers")
add(777, "LaneLine_WallPulleys", "lane_line")
add(778, "DoorShade_StripedCloth", "door_shade")
add(779, "SwingRods_WallRack", "swing_rods")
add(780, "BellClock_WallCase", "bell_clock")
add(1261, "SquareLamp_FiveLanterns", "square_lamp")
add(1262, "DrumLight_StoneSeat", "drum_light")
add(1263, "LanternLine_SevenLights", "lantern_line")
add(1263, "LanternLine_Mast", "lantern_mast", role="companion")
add(1264, "GlobeRing_NineLights", "globe_ring")
add(1265, "StormLamp_Tripod", "storm_stand")
add(1266, "FacadeLight_ThreeBowls", "facade_sconce")
add(1267, "SillTray_ElevenGlasses", "sill_tray")
add(1268, "DoubleBench_IronFrames", "double_bench")
add(1269, "SeatTiers_ArcOf30", "curved_tiers")
add(1270, "VineArbour_LongBench", "vine_arbour")
add(1271, "LongTable_FourBenches", "long_table")
add(1272, "CupFountain_FourSides", "cup_fountain")
add(1273, "TreePlanter_SeatRim", "seat_planter")
add(1274, "GiantJar_SmallTree", "giant_jar")
add(1275, "NoticeDrum_CopperDome", "notice_drum")
add(1276, "SquareSignpost_EightBoards", "square_signpost")
add(1277, "SheetLines_ThreeFrames", "sheet_lines")
add(1278, "MarketTent_MiddleMast", "market_tent")
add(1279, "DryingStand_SixTrays", "drying_house")
add(1280, "HornClock_FourDials", "horn_clock")
add(1280, "HornClock_Bell", "horn_bell", role="companion")
def main(): return B.run()
if __name__ == "__main__": main()
