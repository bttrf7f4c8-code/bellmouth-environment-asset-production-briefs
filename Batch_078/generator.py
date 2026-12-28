#!/usr/bin/env python3
"""ORRA Batch_078 - the gorge: crag walls, white-water river, slopes with a bench, fallen blocks, town main round the hillside. After the concept picture of the pipe bridge.

    python generator.py --previews --closeups              full rebuild: textures, FBX, .blend, manifest, previews
    python generator.py --skip-textures --only Gorge_Wall16m_Buttress --previews
    python scenes.py                                       assembly pictures (needs the .blend of a full build)
"""
import csv, importlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from go_base import *
_c = f"{HERE}/../catalog/Orra_Bellmouth_3000_Asset_Catalog.csv"; ROWS = {int(q["asset_id"][-4:]): (q["asset_name"], q["category"], q["priority"]) for q in csv.DictReader(open(_c, encoding="utf-8-sig"))} if os.path.exists(_c) else {}
B = WaterBatch("Batch_078", "The gorge: crag walls, white-water river, slopes, fallen blocks, town main round the hillside", __file__, grid=.5)
def main():
    for m, items in (("go_wall", ((1121, "Gorge_Wall16m_Buttress", "wall_a"), (1121, "Gorge_Wall16m_Pillar", "wall_b"), (1121, "Gorge_Wall16m_Cleft", "wall_c"), (1121, "Gorge_WallBend45_Inner", "wall_in"), (1121, "Gorge_WallBend45_Outer", "wall_out"), (1121, "Gorge_WallEnd_Right", "end_r"), (1121, "Gorge_WallEnd_Left", "end_l"))),
                     ("go_river", ((1141, "Gorge_Rapids8m_Run", "rapid_a"), (1141, "Gorge_Rapids8m_Run_Water", "water_a", "Gorge_Rapids8m_Run"), (1141, "Gorge_Rapids8m_BlockBar", "rapid_b"), (1141, "Gorge_Rapids8m_BlockBar_Water", "water_b", "Gorge_Rapids8m_BlockBar"))),
                     ("go_land", ((1130, "Gorge_Hillside16m_Meadow", "slope_a"), (1130, "Gorge_Hillside16m_Outcrops", "slope_b"), (1130, "Gorge_HillsideBend45_Outer", "slope_out"), (1130, "Gorge_HillsideSpur_Right", "slope_in_r"), (1130, "Gorge_HillsideSpur_Left", "slope_in_l"), (1123, "Gorge_FallenBlock_Single", "block_a"), (1123, "Gorge_FallenBlock_Split", "block_b"), (1123, "Gorge_FallenBlocks_Heap", "block_pile"), (1125, "Gorge_ScreeFan9m", "scree"), (1117, "Gorge_BridgeLanding", "landing"), (1117, "Gorge_BridgeLanding_FarBank", "landing_far"))),
                     ("go_pipe", ((1247, "Gorge_MainPipe_Straight8m", "straight8"), (1247, "Gorge_MainPipe_IronStand", "stand"), (1248, "Gorge_MainPipe_Curve11_R41", "curve_out"), (1248, "Gorge_MainPipe_Bend45", "bend45"), (1248, "Gorge_MainPipe_ThrustBlock", "thrust"), (1249, "Gorge_MainPipe_AirValve", "airvalve")))):
        M = importlib.import_module(m)
        for num, desc, fn, *mate in items:
            t, c, p = ROWS.get(num, (desc, "Terrain", "P2_Map_Variation")); B.add(num, desc, t, c, getattr(M, fn), role="companion", priority=p)
            if mate: B.pairs[desc] = mate[0]
    return B.run()
if __name__ == "__main__": main()
