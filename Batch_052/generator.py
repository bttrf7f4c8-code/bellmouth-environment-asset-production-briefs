#!/usr/bin/env python3
"""Batch_052 - Trees and woody vegetation: wind-shaped leeward canopies (ORRA-1661 to 1680), growth at the water's edge (ORRA-2161 to 2180),
and sparse, damaged but living forms (ORRA-2661 to 2680).

    python generator.py [--only 1661,2170] [--skip-textures] [--previews]        needs: pip install bpy==5.2.6 numpy
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tree_base import *
import trees_wind as TW, trees_water as TA, trees_hurt as TH

TREE = "Trees and woody vegetation"
NANITE = "Nanite on with Preserve Area for the foliage slot; no manual LODs. Far field (over about 150 m): impostor or HLOD"
NAMES = ["Wind-shaped coastal oak", "Mature broad-canopy oak", "Young oak sapling", "Twisted salt-tolerant pine", "Tall narrow spruce analogue", "Broadleaf orchard tree", "Pollarded street tree", "Low spreading deciduous tree", "Long-dead standing snag", "Leaning river willow",
         "Multi-stem wetland shrub", "Dwarf hillside conifer", "Shade-side pale-bark tree", "Sunward asymmetrical canopy tree", "Fruit-bearing branch cluster", "Fallen decaying tree trunk", "Exposed root network", "Old stump with shelf fungi", "Sparse thin birch analogue", "Dense windbreak hedge module"]
B = FBatch("Batch_052", "Trees and woody vegetation: wind-shaped, water-edge and damaged forms", __file__, grid=.5)
WIND = [("WaveOak_PathArch", TW.w_coast_oak), ("HalfCrownOak_StubSide", TW.w_broad_oak), ("BentSapling_PegRope", TW.w_sapling), ("CreepingPine_6m", TW.w_pine), ("FlagSpruce_Skirt", TW.w_spruce), ("FruitTree_StoneRing", TW.w_orchard), ("StayedPollard_IronBand", TW.w_pollard),
        ("ShornDropTree", TW.w_low_spreader), ("CombedSnag_SpiralGrain", TW.w_snag), ("StreamingWillow", TW.w_willow), ("LaidShrub_ThreeStools", TW.w_wetland), ("KrummholzMat_4m", TW.w_dwarf), ("ZigzagPaleTree", TW.w_pale), ("OneWingTree", TW.w_sunward),
        ("StreamingFruitBranch", TW.w_fruit_twig), ("SnappedOak_OnStump", TW.w_fallen), ("CableRoots_Windward", TW.w_roots), ("RibbedStump_LeeFerns", TW.w_stump), ("BowedBirch_Arch", TW.w_birch), ("WedgeHedge_2m", TW.w_hedge)]
WATER = [("BankOak_WaterArm", TA.a_coast_oak), ("ButtressOak_FloodLine", TA.a_broad_oak), ("DriftlogNursery", TA.a_sapling), ("StiltPine_TideEdge", TA.a_pine), ("BogSprucePair", TA.a_spruce), ("BasinFruitTree_Post", TA.a_orchard), ("CanalPollard_WallRoots", TA.a_pollard),
         ("SkimmingTree", TA.a_low_spreader), ("DrownedSnag", TA.a_snag), ("LyingWillow_ShootRow", TA.a_willow), ("RedRootThicket", TA.a_wetland), ("HangingConifer_WetRock", TA.a_dwarf), ("KneeRootTree", TA.a_pale), ("LevelTrunk_OverWater", TA.a_sunward),
         ("DroopingFruitBough", TA.a_bough), ("TrunkBridge", TA.a_fallen), ("RootWeir", TA.a_roots), ("DrownedStump_SedgeIsland", TA.a_stump), ("HummockBirch", TA.a_birch), ("LivingWillowSpiling_2m", TA.a_hedge)]
HURT = [("SplitCoastOak_OneArm", TH.h_coast_oak), ("StagheadOak_CableBrace", TH.h_broad_oak), ("GnawedSapling_Splint", TH.h_sapling), ("LivingStripPine", TH.h_pine), ("BrokenTopSpruce", TH.h_spruce), ("BoltedFruitTree", TH.h_orchard), ("StoneFilledPollard", TH.h_pollard),
        ("LostLimbTree", TH.h_low_spreader), ("SnagWithLastShoot", TH.h_snag), ("WillowShell", TH.h_willow), ("BrokenShrub_NewShoots", TH.h_wetland), ("HalfBrownConifer", TH.h_dwarf), ("WoundedPaleTree", TH.h_pale), ("SecondCrownTree", TH.h_sunward),
        ("TornFruitTwig", TH.h_twig), ("FallenTree_StillGreen", TH.h_fallen), ("WornPathRoots", TH.h_roots), ("LivingRimStump", TH.h_stump), ("HangingTopBirch", TH.h_birch), ("GappyHedge_Wattle_2m", TH.h_hedge)]
def main():
    for n0, L in ((1661, WIND), (2161, WATER), (2661, HURT)):
        for i, (nm, f) in enumerate(L): B.add(n0 + i, nm, NAMES[i], TREE, f, lod=NANITE, priority="P2_Map_Variation")
    return B.run()

if __name__ == "__main__": main()
