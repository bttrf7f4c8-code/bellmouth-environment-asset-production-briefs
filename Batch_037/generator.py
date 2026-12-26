#!/usr/bin/env python3
"""ORRA Batch_037 - Education, medicine and community, compact and larger versions: ORRA-0841 to 0860 (V2) and ORRA-1341 to 1360 (V3).

    python generator.py --previews --closeups                        # bpy as a module
    blender -b --factory-startup -P generator.py -- --previews       # or inside Blender 5.2 LTS
Options: --only 841,1360  --skip-textures  --detail 0.5  --samples 40  --threads 2  --out DIR
"""
import importlib, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from civic_base import *
MODS = ["civic_small", "civic_large", "civic_hall"]
for m_ in MODS:
    if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m_ + ".py")): globals().update({k: v for k, v in vars(importlib.import_module(m_)).items() if not k.startswith("_")})
B = FBatch("Batch_037", CAT + ", compact and larger versions", __file__, grid=.5)
NAMES = ['School classroom desk', 'Small classroom chair', "Teacher's desk", 'Classroom slate board', 'School book storage cubby', 'School bell housing', 'School coat rack', 'Desk inkpot and quill model', 'Model planet geography globe', "Children's chalkboard slate", 'Clinic reception counter', 'Examination cot', 'Medical privacy curtain', 'Clinic wall cabinet', 'Ceramic medicine bottle set', 'Clinic washbasin', 'Public assembly lectern', 'Community hall folding bench', 'Community bulletin board', 'Public library reading desk']
def add(num, desc, fn, role="primary", **kw):
    if fn in globals(): B.add(num, desc, NAMES[(num - 341) % 500], CAT, globals()[fn], role=role, priority="P2_Settlement_Detail", **kw)
add(841, "PupilDesk_TipSeat", "pupil_desk")
add(842, "StackedChairs_Four", "chair_stack")
add(843, "DropFrontBureau_Open", "drop_bureau")
add(844, "FoldingBoard_TwoLeaves", "folding_board")
add(845, "BookPockets_WallCloth", "book_pockets")
add(846, "HandBell_WallBoard", "hand_bell")
add(847, "CoatTree_NinePegs", "coat_tree")
add(848, "WritingBox_LeatherSlope", "writing_box")
add(849, "CaseGlobe_ReadingGlass", "case_globe")
add(850, "SlateBook_TwoLeaves", "slate_book")
add(851, "StandingDesk_Register", "intake_desk")
add(852, "FoldingCouch_CanvasLaced", "field_couch")
add(853, "FoldingScreen_ThreeLeaves", "fold_screen")
add(854, "FirstAidBox_LeafDoor", "aid_box")
add(855, "HealersCase_FiveBottles", "healer_case")
add(856, "CornerBasin_CopperTank", "corner_basin")
add(857, "TableLectern_LampArm", "table_lectern")
add(858, "HallStool_Slatted", "hall_stool")
add(858, "HallStool_Folded", "hall_stool_folded", role="companion")
add(859, "NoticeCase_GlassDoor", "notice_case")
add(860, "ReadingCarrel_SideScreens", "carrel")
add(1341, "BenchDesk_FivePlaces", "bench_desk")
add(1342, "LectureRow_WritingArms", "lecture_row")
add(1343, "DemonstrationDesk_WaveTrough", "demo_desk")
add(1344, "SlidingBoards_IronFrame", "sliding_boards")
add(1345, "BookIsland_EndSeats", "book_island")
add(1346, "YardBell_TwoHorns", "yard_bell")
add(1347, "HallCoatStand_TwoSides", "hall_coats")
add(1348, "InkTray_TwentyFourWells", "ink_tray")
add(1349, "FloorGlobe_SunLamp", "floor_globe")
add(1350, "SlateTrolley_ClassSet", "slate_rack")
add(1351, "ReceptionCounter_TwoPlaces", "reception")
add(1352, "ExaminationTable_HandWheel", "exam_table")
add(1353, "CurtainCubicle_CeilingRail", "cubicle")
add(1354, "DispensaryCabinet_ThreeBays", "dispensary")
add(1355, "DrugJars_SteppedStand", "drug_jars")
add(1356, "WashTrough_ThreePlaces", "scrub_trough")
add(1357, "SpeakersPlatform_Railing", "rostrum")
add(1358, "TipSeatRow_Four", "tip_seats")
add(1359, "NoticeWall_ThreeBays", "notice_wall")
add(1360, "ReadingTable_EightPlaces", "reading_table")
def main(): return B.run()
if __name__ == "__main__": main()
