#!/usr/bin/env python3
"""Batch_053 - Understory and ground cover: wet shaded growth (ORRA-1681 to 1700), sunward and wind-exposed forms (ORRA-2181 to 2200),
and dormant or naturally wilted forms (ORRA-2681 to 2700).

    python generator.py [--only 1681,2190] [--skip-textures] [--previews]        needs: pip install bpy==5.2.6 numpy
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from under_base import *
import under_wet as UW, under_wind as UI, under_dormant as UD

COVER = "Understory and ground cover"
SMALL = "Nanite on with Preserve Area; place with the foliage tool or PCG, cull at 40 to 60 m. Without Nanite: LOD1 50 % at 12 m, LOD2 20 % at 25 m"
BIG = "Nanite on with Preserve Area; single placement, cull at 120 m. Without Nanite: LOD1 50 % at 20 m, LOD2 20 % at 45 m"
B = FBatch("Batch_053", "Understory and ground cover: wet-shade, wind-swept and dormant forms", __file__, grid=.5)
N_ = ["Low coastal grass clump", "Tall river grass clump", "Dry sun-facing grass tuft", "Broadleaf shade plant", "Feathery woodland fern", "Clustered wetland reeds", "Low salt-tolerant succulent", "Flowering creeping ground cover", "Moss cushion cluster", "Lichen-covered rock overlay", "Broad-leaf dock plant", "Small red wildflower cluster", "Cream flower meadow tuft", "Purple hillside flower cluster", "Spiny shrub silhouette", "Trailing wall ivy strand", "Railing climbing vine", "Leaf litter scatter patch", "Broken twig scatter set", "Mixed wet meadow vegetation patch"]
WET = [("DrapedGrass_LedgeEdge", UW.draped_grass), ("FloatingGrass_StreamTails", UW.floating_grass), ("LightSeekingTuft_RockFoot", UW.light_seeker), ("WhorlPlant_ThreeStoreys", UW.whorl_plant), ("FernCurtain_Overhang", UW.fern_curtain), ("JointedReeds_ShadePool", UW.jointed_reeds), ("PearlStrings_WetLedge", UW.pearl_strings), ("CreeperOverStone_LargeLeaves", UW.creeper_stone), ("MossBeard_DrippingLip", UW.moss_beard), ("LeafLichen_Trumpets", UW.leaf_lichen),
       ("WaterDock_UprightLeaves", UW.water_dock), ("RedTrumpets_OneSided", UW.red_trumpets), ("CreamBells_ArchedStems", UW.cream_arches), ("VioletCarpet_MossyRoot", UW.violet_carpet), ("SpinyEvergreen_LeggyShrub", UW.spiny_evergreen), ("IvyRootCurtain_2m", UW.ivy_roots), ("MossRail_HangingLeaves_2m", UW.moss_rail), ("SoakedLeafDam_Gutter", UW.leaf_dam), ("MossedTwigs_RedCups", UW.rotten_twigs), ("CottonFen_ThreePools", UW.cotton_fen)]
WINDY = [("ShelterTail_BehindStone", UI.shelter_tail), ("FlagPlumes_2m", UI.flag_plumes), ("TumbleBall_DryGrass", UI.tumble_ball), ("CompassFan_EdgeToSun", UI.compass_fan), ("CliffFern_CrackRow", UI.cliff_fern), ("LodgedReeds_AfterGale", UI.lodged_reeds), ("CandleSucculent_NineColumns", UI.candle_succulent), ("CrescentMat_LeeFlowers", UI.crescent_mat), ("CrackedMoss_27Plates", UI.cracked_moss), ("BirdStone_OchreCrust", UI.bird_stone),
         ("BowedDock_TornLeaves", UI.bowed_dock), ("RedDome_StemlessCushion", UI.red_dome), ("SilverMat_PaperyHeads", UI.silver_mat), ("SweptSpikes_HalfShrub", UI.swept_spikes), ("ThornWedge_2m", UI.thorn_wedge), ("TreeIvy_WallTop", UI.tree_ivy), ("StreamingVine_Railing_2m", UI.streaming_vine), ("LeafRipples_FiveBars", UI.leaf_ripples), ("StrandLine_BleachedSticks_3m", UI.strand_line), ("CliffTurf_WindBars", UI.cliff_turf)]
REST = [("StrawStar_NewGreenHeart", UD.star_grass), ("DeadCanes_BrokenStand", UD.broken_canes), ("ThatchHat_DroughtTuft", UD.thatch_hat), ("LimpLeaves_ShutUmbrellas", UD.limp_leaves), ("BrownFern_NewCoils", UD.brown_fern), ("CutReeds_TwoSheaves", UD.cut_reeds), ("ClosedRosettes_DrySeason", UD.closed_rosettes), ("BareRunners_RedBuds", UD.bare_runners), ("PeeledMoss_RolledBack", UD.peeled_moss), ("LichenGhostRings_Flakes", UD.lichen_ghosts),
        ("DockSkeleton_FiveStalks", UD.dock_skeleton), ("SeedUrns_WinterRosette", UD.seed_urns), ("UmbelNests_DryStems", UD.umbel_nests), ("HollowHeather_RustBells", UD.hollow_heather), ("BareThorn_BirdNest", UD.bare_thorn), ("DeadIvyNet_LooseFlap", UD.dead_ivy), ("PrunedVine_Railing_2m", UD.pruned_vine), ("LeafMould_Skeletons", UD.leaf_mould), ("WiltedBranch_DryLeaves", UD.wilted_branch), ("MownMeadow_ThreeSwaths", UD.hay_meadow)]
LARGE = {2, 5, 6, 15, 16, 17, 20}
def main():
    for n0, L in ((1681, WET), (2181, WINDY), (2681, REST)):
        for i, (nm, f) in enumerate(L): B.add(n0 + i, nm, N_[i], COVER, f, lod=BIG if i + 1 in LARGE else SMALL, priority="P2_Map_Variation")
    return B.run()

if __name__ == "__main__": main()
