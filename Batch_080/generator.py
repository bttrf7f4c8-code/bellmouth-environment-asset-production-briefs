#!/usr/bin/env python3
"""ORRA Batch_080 - details of the twelve concept pictures that the layouts of Batch_079 still lacked.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only GullStanding --previews
"""
import csv, importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from go_base import *
import orra_core as core
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
_settle = core.settle; core.settle = lambda buf, log=None, **k: buf if log and "Gull" in log else _settle(buf, log=log, **k)          # feathers are loose blades: nothing to settle
B = WaterBatch("Batch_080", "Details of the concept pictures: what the twelve layouts still lacked", __file__, grid=.5)
SETS = (("dt_gull", ((421, "Gull_Standing", "standing_piece"), (421, "Gull_Resting", "resting_piece"), (421, "Gull_Gliding", "gliding_piece"))),
        ("dt_water", ((1260, "PumpHall_WeirFullFlow", "weir_full"), (1241, "WashFountain_TapStream", "tap_stream"), (241, "WallSpout_Stream72cm", "spout_stream"))),
        ("dt_surf", ((1124, "ShoreRocks_Group_Surf", "surf_a"), (1137, "ShoreRocks_Skerry_Surf", "surf_b"))),
        ("dt_garden", ((215, "GardenGate_BracedLeaf_Green", "gate_leaf"), (215, "GardenGate_PostPair_Green", "post_pair"), (102, "FlagPath_CurveR4_22", "path_curve"))),
        ("dt_tiles", ((231, "RoofPanel_ClayTile_2m", "panel"), (231, "EaveExtension_ClayTile_2m", "eaves"), (1231, "EaveExtension_ClayTileVeranda_4m", "veranda"), (231, "RoofVerge_ClayTile_Left", "verge_l"), (231, "RoofVerge_ClayTile_LeftEave", "verge_le"), (231, "RoofVerge_ClayTile_Right", "verge_rt"), (231, "RoofVerge_ClayTile_RightEave", "verge_re"), (232, "RidgeJoint_ClayTile_2m", "ridge_joint"), (232, "RidgeJoint_ClayTile_End", "ridge_end"))),
        ("dt_woods", ((1162, "FarTrees_LeafyGroup", "group"), (1162, "FarTrees_LeafySlope60m", "slope"))),
        ("dt_slab", ((1412, "Runway_SlabTarredJoints", "tarred"), (1412, "Runway_SlabPatched", "patched"))),
        ("dt_lodge", ((1117, "PipeBridge_Long_ValveLodge", "lodge"),)),
        ("dt_still", ((311, "SeatCushion_MadderRed", "seat_cushion"), (311, "SeatPad_MadderRed", "seat_pad"), (293, "GlazedBowl_Quinces", "quince_bowl"), (300, "ZincPail_WashCloth", "pail"), (300, "StoneBlock_LinenCloth", "cloth_block"))),
        ("dt_brick", ((225, "BrickWall_2m", "full"), (227, "BrickWindowWall_2m", "window"), (225, "BrickWall_PlasterRemains_2m", "full_plaster"), (227, "BrickWindowWall_PlasterRemains_2m", "window_plaster"), (225, "BrickWall_CornerQuoins", "corner"), (228, "BrickDoorwayWall_2m", "door"), (229, "BrickGable_LeftHalf_2m", "gable_l"), (229, "BrickGable_RightHalf_2m", "gable_r"), (229, "GablePanel_RightHalf_2m", "timber_r"))),
        ("dt_bloom", ((194, "Lavender_MoundFullBloom", "mound"), (1702, "LavenderHedge_FullBloom2m", "hedge"))))
def main():
    for m, items in SETS:
        M = importlib.import_module(m)
        for num, desc, fn, *mate in items:
            t, c, p = ROWS.get(num, (desc, "Terrain", "P2_Map_Variation")); B.add(num, desc, t, c, getattr(M, fn), role="companion", priority=p)
            if mate: B.pairs[desc] = mate[0]
    fit = core.frame_preview; core.frame_preview = lambda objs, path, fill=1., **k: fit(objs, path, fill=max(fill, 1.), **k)          # the whole piece belongs in its picture
    return B.run()
if __name__ == "__main__": main()
