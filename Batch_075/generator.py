#!/usr/bin/env python3
"""ORRA Batch_075 - construction kit completions: hips, valleys, roofs over cut corners, inner walls, a stair well for a walkable stair, end rails with an opening.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only RoofPanel_HipLeft --previews
    python scenes.py                                       assembly pictures and checks (needs the whole repository)
"""
import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from kc_base import *
for _m in ("kc_roof", "kc_corner", "kc_inside"):
    if os.path.exists(f"{HERE}/{_m}.py"): exec(f"from {_m} import *")
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
B = Batch("Batch_075", "Construction kit completions: hips, valleys, roofs over cut corners, inner walls, stair well, end rails with an opening", __file__)
def add(num, desc, fn, **kw):
    if fn in globals(): t, c, p = ROWS.get(num, (desc, "Player settlement construction kit", "P1_Map_Core")); B.add(num, desc, t, c, globals()[fn], role="companion", priority=p, **kw)
add(231, "RoofPanel_HipLeft", "hip_left")
add(231, "RoofPanel_HipRight", "hip_right")
add(231, "RoofPanel_ValleyLeft", "valley_left")
add(231, "RoofPanel_ValleyRight", "valley_right")
add(231, "RoofPanel_ValleyGutter", "valley_gutter")
add(231, "EaveExtension_HipCorner", "eave_hip")
add(231, "EaveExtension_ValleyCorner_2m", "eave_valley")
add(232, "RidgeJoint_Hip", "hip_joint")
add(730, "RoofCorner_Cut1m", "cut_1m")
add(230, "RoofCorner_Cut2m", "cut_2m")
add(1230, "RoofCorner_Cut4m", "cut_4m")
add(225, "InnerWall_200", "inner_200")
add(225, "InnerWall_184", "inner_184")
add(225, "InnerWall_170", "inner_170")
add(228, "InnerDoorWall_184", "inner_door_184")
add(228, "InnerDoorWall_170", "inner_door_170")
add(228, "InnerDoorLeaf", "inner_leaf")
add(221, "FloorPanel_StairWell_Long", "well_long")
add(221, "FloorPanel_StairWell_LongGuard", "well_long_guard")
add(234, "BalconyModule_EndRailOpen", "end_open")
add(1234, "BalconyModule_GalleryEndOpen", "gallery_end_open")
if __name__ == "__main__": B.run()
