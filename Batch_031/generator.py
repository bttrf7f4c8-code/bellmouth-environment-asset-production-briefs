#!/usr/bin/env python3
"""Batch_031 - Understory and ground cover, young/sparse forms (ORRA-0681 to 0700) and dense/mature forms (ORRA-1181 to 1200).

    python generator.py [--only 681,1190] [--skip-textures] [--previews]        needs: pip install bpy==5.2.6 numpy
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under_base import *
import under_young as UY, under_full as UF

COVER = "Understory and ground cover"
SMALL = "Nanite on with Preserve Area; place with the foliage tool or PCG, cull at 40 to 60 m. Without Nanite: LOD1 50 % at 12 m, LOD2 20 % at 25 m"
BIG = "Nanite on with Preserve Area; single placement, cull at 120 m. Without Nanite: LOD1 50 % at 20 m, LOD2 20 % at 45 m"
B = FBatch("Batch_031", "Understory and ground cover: young and full-grown forms", __file__, grid=.5)
N_ = ["Low coastal grass clump", "Tall river grass clump", "Dry sun-facing grass tuft", "Broadleaf shade plant", "Feathery woodland fern", "Clustered wetland reeds", "Low salt-tolerant succulent", "Flowering creeping ground cover", "Moss cushion cluster", "Lichen-covered rock overlay", "Broad-leaf dock plant", "Small red wildflower cluster", "Cream flower meadow tuft", "Purple hillside flower cluster", "Spiny shrub silhouette", "Trailing wall ivy strand", "Railing climbing vine", "Leaf litter scatter patch", "Broken twig scatter set", "Mixed wet meadow vegetation patch"]
YOUNG = [("JointGrass_80cm", UY.joint_grass), ("RunnerShoots_SevenStems", UY.runner_shoots), ("CurledHairGrass_ThreeTufts", UY.curled_grass), ("HeartLeaf_FiveLeaves", UY.heart_plant), ("WallFern_NineFronds", UY.wall_fern), ("ReedShoots_OpenWater", UY.reed_shoots), ("PupRosettes_OnRunners", UY.pup_rosettes), ("BellCreeper_InnerCorner", UY.bell_creeper), ("JointMoss_TShape", UY.joint_moss), ("LichenPlate_ForWalls", UY.lichen_plate),
         ("DockSeedling_FlatRosette", UY.dock_seedling), ("RedBells_ThreeStems", UY.red_bells), ("CreamDaisies_FiveHeads", UY.daisies), ("PurpleGlobes_SevenStems", UY.purple_globes), ("ThornCanes_FourArches", UY.thorn_canes), ("ClimbingIvy_OneRunner", UY.climbing_runner), ("PostVine_TwoTurns", UY.post_vine), ("CoinLeaves_ThinScatter", UY.coin_leaves), ("SpruceTwigs_FiveCones", UY.conifer_bits), ("SeepPatch_RushesMoss", UY.seep_patch)]
FULL = [("TussockGrass_OldFoot", UF.tussock), ("PlumeGrass_24Plumes", UF.plume_grass), ("RingGrass_BareMiddle", UF.ring_grass), ("GiantLeaves_NineLeaves", UF.giant_leaves), ("TrunkFern_17Fronds", UF.trunk_fern), ("ReedWall_2m", UF.reed_wall), ("SucculentCarpet_RedStalks", UF.succulent_carpet), ("FlowerCascade_WallTop", UF.flower_cascade), ("MossCarpet_Hummocks", UF.moss_carpet), ("LichenBoulder_Shell", UF.lichen_boulder),
        ("DockThicket_NineStalks", UF.dock_thicket), ("RedFlowerBush_55Flowers", UF.red_bush), ("CreamUmbels_Tall", UF.cream_umbels), ("HeatherCushion_Woody", UF.heather), ("ThornThicket_2m6", UF.thorn_thicket), ("IvyWall_OldStems", UF.ivy_wall), ("Wisteria_Railing_2m", UF.wisteria), ("LeafDrift_WallFoot", UF.leaf_drift), ("StormWood_Heap", UF.storm_wood), ("FullMeadow_3m", UF.full_meadow)]
ITEMS = [(681 + i, d, N_[i], f, SMALL) for i, (d, f) in enumerate(YOUNG)] + [(1181 + i, d, N_[i], f, BIG) for i, (d, f) in enumerate(FULL)]
def main():
    for n, d, nm, f, l in ITEMS: B.add(n, d, nm, COVER, f, lod=l, priority="P1_Map_Core" if n <= 1000 else "P2_Map_Variation")
    return B.run()

if __name__ == "__main__": main()
