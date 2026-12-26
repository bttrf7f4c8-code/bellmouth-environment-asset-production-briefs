#!/usr/bin/env python3
"""Batch_030 - Trees and woody vegetation, young/compact forms (ORRA-0661 to 0680) and old/broad forms (ORRA-1161 to 1180).

    python generator.py [--only 661,1170] [--skip-textures] [--previews]        needs: pip install bpy==5.2.6 numpy
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tree_base import *
import trees_young as TY, trees_old as TO

TREE = "Trees and woody vegetation"
NANITE = "Nanite on with Preserve Area for the foliage slot; no manual LODs. Far field (over about 150 m): impostor or HLOD"
B = FBatch("Batch_030", "Trees and woody vegetation: young and old forms", __file__, grid=.5)
ITEMS = [
    (661, "LowWindOak", "Wind-shaped coastal oak", TY.y_coastal_oak),
    (662, "SlimYoungOak", "Mature broad-canopy oak", TY.y_broad_oak),
    (663, "PlantedOak_WovenGuard", "Young oak sapling", TY.y_sapling),
    (664, "DunePine_GreenToGround", "Twisted salt-tolerant pine", TY.y_salt_pine),
    (665, "ConeSpruce_4m", "Tall narrow spruce analogue", TY.y_spruce),
    (666, "EspalierFruit_FourTiers", "Broadleaf orchard tree", TY.espalier),
    (667, "StakedStreetTree", "Pollarded street tree", TY.y_pollard),
    (668, "ThreeStemUmbrella", "Low spreading deciduous tree", TY.y_low_spreader),
    (669, "SnappedTrunk_NestHole", "Long-dead standing snag", TY.y_snag),
    (670, "UprightWillow", "Leaning river willow", TY.y_willow),
    (671, "SiltWillow_SixStems", "Multi-stem wetland shrub", TY.y_wetland),
    (672, "CushionConifer", "Dwarf hillside conifer", TY.y_dwarf),
    (673, "TwinPaleTree", "Shade-side pale-bark tree", TY.y_pale),
    (674, "LightSeeker_SlimTrunk", "Sunward asymmetrical canopy tree", TY.y_sunward),
    (675, "FruitSpur_FiveFruits", "Fruit-bearing branch cluster", TY.y_fruit_spur),
    (676, "PaleTrunk_BrokenInTwo", "Fallen decaying tree trunk", TY.y_fallen),
    (677, "BankRoots_Hanging", "Exposed root network", TY.y_roots),
    (678, "CoppiceStump_NewShoots", "Old stump with shelf fungi", TY.y_stump),
    (679, "ThreeStemBirch", "Sparse thin birch analogue", TY.y_birch),
    (680, "LowGardenHedge_2m", "Dense windbreak hedge module", TY.low_hedge),
    (1161, "LyingCoastOak", "Wind-shaped coastal oak", TO.o_coastal_oak),
    (1162, "HollowGiantOak", "Mature broad-canopy oak", TO.o_broad_oak),
    (1163, "OpenGrownOak_LowFork", "Young oak sapling", TO.o_sapling),
    (1164, "RockPine_EightPads", "Twisted salt-tolerant pine", TO.o_salt_pine),
    (1165, "RidgeSpruce_TwoTops", "Tall narrow spruce analogue", TO.o_spruce),
    (1166, "OldFruitTree_TimberProps", "Broadleaf orchard tree", TO.o_orchard),
    (1167, "GiantKnuckleTree", "Pollarded street tree", TO.o_pollard),
    (1168, "MeetingTree_FlatRoof", "Low spreading deciduous tree", TO.o_low_spreader),
    (1169, "ForkedDeadGiant", "Long-dead standing snag", TO.o_snag),
    (1170, "SplitWillow_LeafRoom", "Leaning river willow", TO.o_willow),
    (1171, "ThicketRing_27Stems", "Multi-stem wetland shrub", TO.o_wetland),
    (1172, "CreepingConifer_DeadArms", "Dwarf hillside conifer", TO.o_dwarf),
    (1173, "SevenLayerPaleTree", "Shade-side pale-bark tree", TO.o_pale),
    (1174, "ProppedLightSeeker", "Sunward asymmetrical canopy tree", TO.o_sunward),
    (1175, "BroadFruitBough", "Fruit-bearing branch cluster", TO.o_bough),
    (1176, "UprootedGiant", "Fallen decaying tree trunk", TO.o_fallen),
    (1177, "StiltRoots_1m5", "Exposed root network", TO.o_roots),
    (1178, "HollowStump_Ferns", "Old stump with shelf fungi", TO.o_stump),
    (1179, "TwinHangingBirch", "Sparse thin birch analogue", TO.o_birch),
    (1180, "LaidFieldHedge_2m", "Dense windbreak hedge module", TO.o_hedge),
]
def main():
    for n, d, nm, f in ITEMS: B.add(n, d, nm, TREE, f, lod=NANITE, priority="P1_Map_Core" if n <= 1000 else "P2_Map_Variation")
    return B.run()

if __name__ == "__main__": main()
