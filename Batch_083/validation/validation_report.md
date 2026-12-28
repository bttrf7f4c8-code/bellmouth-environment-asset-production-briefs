# Validation: Batch_083

152 assets re-imported in Blender 5.2.6 LTS: **111 pass, 41 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0172_DwarfConifer_LOD1 | PASS | 11058 | 0 | 1.90 x 1.78 x 1.39 |  |
| ORRA-0172_DwarfConifer_LOD2 | PASS | 2762 | 0 | 1.91 x 1.78 x 1.39 |  |
| ORRA-0664_DunePine_GreenToGround_LOD1 | PASS | 9947 | 0 | 2.09 x 1.79 x 3.20 |  |
| ORRA-0664_DunePine_GreenToGround_LOD2 | PASS | 3203 | 0 | 2.13 x 1.88 x 3.21 |  |
| ORRA-0665_ConeSpruce_4m_LOD1 | PASS | 15774 | 0 | 2.08 x 2.13 x 4.26 |  |
| ORRA-0665_ConeSpruce_4m_LOD2 | PASS | 4969 | 0 | 2.11 x 2.14 x 4.29 |  |
| ORRA-0666_EspalierFruit_FourTiers_LOD1 | WARN | 8062 | 0 | 4.06 x 0.51 x 2.65 | WARN `uv_area`: 64 of 8062 triangles (0.79%) have no UV area |
| ORRA-0666_EspalierFruit_FourTiers_LOD2 | PASS | 1439 | 0 | 4.06 x 0.50 x 2.64 |  |
| ORRA-0668_ThreeStemUmbrella_LOD1 | PASS | 19651 | 0 | 4.71 x 4.46 x 3.14 |  |
| ORRA-0668_ThreeStemUmbrella_LOD2 | PASS | 6981 | 0 | 4.67 x 4.52 x 3.18 |  |
| ORRA-0670_UprightWillow_LOD1 | PASS | 10531 | 0 | 2.86 x 2.35 x 4.07 |  |
| ORRA-0670_UprightWillow_LOD2 | WARN | 2884 | 0 | 2.80 x 2.55 x 4.06 | WARN `normals`: 0 zero-length/non-finite, 1.43% of corners oppose their face |
| ORRA-0672_CushionConifer_LOD1 | PASS | 9996 | 0 | 0.90 x 0.81 x 0.65 |  |
| ORRA-0672_CushionConifer_LOD2 | PASS | 2143 | 0 | 0.90 x 0.82 x 0.65 |  |
| ORRA-0673_TwinPaleTree_LOD1 | PASS | 15721 | 0 | 2.95 x 2.67 x 5.30 |  |
| ORRA-0673_TwinPaleTree_LOD2 | PASS | 2980 | 0 | 2.82 x 2.73 x 5.34 |  |
| ORRA-0674_LightSeeker_SlimTrunk_LOD1 | WARN | 12804 | 0 | 3.02 x 2.48 x 4.21 | WARN `normals`: 0 zero-length/non-finite, 1.01% of corners oppose their face |
| ORRA-0674_LightSeeker_SlimTrunk_LOD2 | PASS | 4050 | 0 | 2.98 x 2.55 x 4.24 |  |
| ORRA-0680_LowGardenHedge_2m_LOD1 | PASS | 11805 | 0 | 2.15 x 0.68 x 1.04 |  |
| ORRA-0680_LowGardenHedge_2m_LOD2 | WARN | 5539 | 0 | 2.18 x 0.71 x 1.06 | WARN `uv_area`: 30 of 5539 triangles (0.54%) have no UV area |
| ORRA-1163_OpenGrownOak_LowFork_LOD1 | PASS | 26522 | 0 | 3.49 x 3.01 x 4.62 |  |
| ORRA-1163_OpenGrownOak_LowFork_LOD2 | PASS | 4256 | 0 | 3.63 x 2.99 x 4.71 |  |
| ORRA-1166_OldFruitTree_TimberProps_LOD1 | WARN | 33615 | 0 | 6.61 x 6.07 x 5.05 | WARN `uv_area`: 208 of 33615 triangles (0.62%) have no UV area |
| ORRA-1166_OldFruitTree_TimberProps_LOD2 | PASS | 10392 | 0 | 6.65 x 5.98 x 5.11 |  |
| ORRA-1167_GiantKnuckleTree_LOD1 | WARN | 17083 | 0 | 7.25 x 6.47 x 7.26 | WARN `normals`: 0 zero-length/non-finite, 2.55% of corners oppose their face |
| ORRA-1167_GiantKnuckleTree_LOD2 | WARN | 5198 | 0 | 7.23 x 6.48 x 7.27 | WARN `normals`: 0 zero-length/non-finite, 3.01% of corners oppose their face |
| ORRA-1169_ForkedDeadGiant_LOD1 | PASS | 8875 | 0 | 6.54 x 4.65 x 9.73 |  |
| ORRA-1169_ForkedDeadGiant_LOD2 | PASS | 2276 | 0 | 6.40 x 4.66 x 9.73 |  |
| ORRA-1171_ThicketRing_27Stems_LOD1 | WARN | 27084 | 0 | 4.42 x 4.47 x 3.80 | WARN `normals`: 0 zero-length/non-finite, 1.51% of corners oppose their face |
| ORRA-1171_ThicketRing_27Stems_LOD2 | WARN | 8225 | 0 | 4.36 x 4.58 x 3.80 | WARN `normals`: 0 zero-length/non-finite, 1.65% of corners oppose their face |
| ORRA-1172_CreepingConifer_DeadArms_LOD1 | PASS | 25901 | 0 | 3.81 x 3.54 x 1.87 |  |
| ORRA-1172_CreepingConifer_DeadArms_LOD2 | PASS | 6410 | 0 | 3.76 x 3.52 x 1.84 |  |
| ORRA-1174_ProppedLightSeeker_LOD1 | WARN | 51786 | 0 | 11.05 x 8.78 x 8.81 | WARN `normals`: 0 zero-length/non-finite, 1.09% of corners oppose their face |
| ORRA-1174_ProppedLightSeeker_LOD2 | PASS | 16322 | 0 | 11.13 x 8.79 x 8.82 |  |
| ORRA-1176_UprootedGiant_LOD1 | PASS | 11852 | 0 | 11.65 x 3.36 x 3.05 |  |
| ORRA-1176_UprootedGiant_LOD2 | PASS | 2871 | 0 | 11.61 x 3.36 x 3.06 |  |
| ORRA-1177_StiltRoots_1m5_LOD1 | PASS | 10698 | 0 | 8.81 x 8.93 x 1.83 |  |
| ORRA-1177_StiltRoots_1m5_LOD2 | PASS | 3101 | 0 | 8.81 x 8.94 x 1.83 |  |
| ORRA-1178_HollowStump_Ferns_LOD1 | WARN | 10763 | 0 | 3.31 x 3.26 x 1.51 | WARN `uv_area`: 56 of 10763 triangles (0.52%) have no UV area |
| ORRA-1178_HollowStump_Ferns_LOD2 | WARN | 1920 | 0 | 3.36 x 3.28 x 1.42 | WARN `uv_area`: 56 of 1920 triangles (2.92%) have no UV area |
| ORRA-1661_WaveOak_PathArch_LOD1 | PASS | 41995 | 0 | 8.89 x 5.75 x 5.30 |  |
| ORRA-1661_WaveOak_PathArch_LOD2 | PASS | 12973 | 0 | 8.90 x 5.73 x 5.32 |  |
| ORRA-1664_CreepingPine_6m_LOD1 | PASS | 26675 | 0 | 6.88 x 3.14 x 2.69 |  |
| ORRA-1664_CreepingPine_6m_LOD2 | PASS | 8163 | 0 | 6.96 x 3.14 x 2.72 |  |
| ORRA-1665_FlagSpruce_Skirt_LOD1 | PASS | 23314 | 0 | 5.15 x 3.12 x 9.54 |  |
| ORRA-1665_FlagSpruce_Skirt_LOD2 | PASS | 6842 | 0 | 5.16 x 3.09 x 9.57 |  |
| ORRA-1666_FruitTree_StoneRing_LOD1 | PASS | 38595 | 0 | 5.16 x 4.08 x 3.15 |  |
| ORRA-1666_FruitTree_StoneRing_LOD2 | PASS | 11738 | 0 | 5.15 x 4.11 x 3.18 |  |
| ORRA-1667_StayedPollard_IronBand_LOD1 | WARN | 11557 | 0 | 5.42 x 4.23 x 5.08 | WARN `normals`: 0 zero-length/non-finite, 1.34% of corners oppose their face |
| ORRA-1667_StayedPollard_IronBand_LOD2 | PASS | 3970 | 0 | 5.39 x 4.23 x 5.10 |  |
| ORRA-1668_ShornDropTree_LOD1 | WARN | 45035 | 0 | 7.45 x 4.80 x 3.53 | WARN `normals`: 0 zero-length/non-finite, 1.18% of corners oppose their face |
| ORRA-1668_ShornDropTree_LOD2 | WARN | 14233 | 0 | 7.51 x 4.78 x 3.50 | WARN `normals`: 0 zero-length/non-finite, 1.07% of corners oppose their face |
| ORRA-1669_CombedSnag_SpiralGrain_LOD1 | PASS | 9130 | 0 | 4.69 x 2.62 x 6.37 |  |
| ORRA-1669_CombedSnag_SpiralGrain_LOD2 | PASS | 1742 | 0 | 4.60 x 2.62 x 6.36 |  |
| ORRA-1670_StreamingWillow_LOD1 | PASS | 43614 | 0 | 6.97 x 4.98 x 5.90 |  |
| ORRA-1670_StreamingWillow_LOD2 | WARN | 15533 | 0 | 6.96 x 5.00 x 5.90 | WARN `normals`: 0 zero-length/non-finite, 1.75% of corners oppose their face |
| ORRA-1671_LaidShrub_ThreeStools_LOD1 | WARN | 12202 | 0 | 4.93 x 2.07 x 2.20 | WARN `normals`: 0 zero-length/non-finite, 2.50% of corners oppose their face |
| ORRA-1671_LaidShrub_ThreeStools_LOD2 | WARN | 3313 | 0 | 5.00 x 1.99 x 2.23 | WARN `normals`: 0 zero-length/non-finite, 2.45% of corners oppose their face |
| ORRA-1672_KrummholzMat_4m_LOD1 | PASS | 34028 | 0 | 4.35 x 4.04 x 0.91 |  |
| ORRA-1672_KrummholzMat_4m_LOD2 | PASS | 8396 | 0 | 4.37 x 4.04 x 0.91 |  |
| ORRA-1673_ZigzagPaleTree_LOD1 | WARN | 16599 | 0 | 5.03 x 3.94 x 8.92 | WARN `normals`: 0 zero-length/non-finite, 1.48% of corners oppose their face |
| ORRA-1673_ZigzagPaleTree_LOD2 | WARN | 5673 | 0 | 5.15 x 4.06 x 8.88 | WARN `normals`: 0 zero-length/non-finite, 1.48% of corners oppose their face |
| ORRA-1674_OneWingTree_LOD1 | WARN | 35840 | 0 | 10.08 x 5.75 x 6.29 | WARN `normals`: 0 zero-length/non-finite, 1.67% of corners oppose their face |
| ORRA-1674_OneWingTree_LOD2 | WARN | 11365 | 0 | 10.11 x 5.69 x 6.26 | WARN `normals`: 0 zero-length/non-finite, 1.78% of corners oppose their face |
| ORRA-1676_SnappedOak_OnStump_LOD1 | PASS | 13346 | 0 | 9.73 x 3.76 x 2.43 |  |
| ORRA-1676_SnappedOak_OnStump_LOD2 | PASS | 3015 | 0 | 9.62 x 3.60 x 2.44 |  |
| ORRA-1677_CableRoots_Windward_LOD1 | PASS | 7905 | 0 | 7.13 x 8.44 x 1.19 |  |
| ORRA-1677_CableRoots_Windward_LOD2 | PASS | 2283 | 0 | 7.11 x 8.44 x 1.18 |  |
| ORRA-1678_RibbedStump_LeeFerns_LOD1 | PASS | 9416 | 0 | 3.18 x 2.54 x 1.38 |  |
| ORRA-1678_RibbedStump_LeeFerns_LOD2 | PASS | 1941 | 0 | 3.16 x 2.54 x 1.35 |  |
| ORRA-1679_BowedBirch_Arch_LOD1 | PASS | 12084 | 0 | 5.79 x 2.34 x 6.37 |  |
| ORRA-1679_BowedBirch_Arch_LOD2 | PASS | 4717 | 0 | 5.70 x 2.42 x 6.39 |  |
| ORRA-1680_WedgeHedge_2m_LOD1 | WARN | 26467 | 0 | 2.35 x 1.54 x 3.13 | WARN `normals`: 0 zero-length/non-finite, 1.13% of corners oppose their face |
| ORRA-1680_WedgeHedge_2m_LOD2 | WARN | 12249 | 0 | 2.31 x 1.57 x 3.15 | WARN `normals`: 0 zero-length/non-finite, 1.14% of corners oppose their face |
| ORRA-2162_ButtressOak_FloodLine_LOD1 | PASS | 55157 | 0 | 9.74 x 9.17 x 10.14 |  |
| ORRA-2162_ButtressOak_FloodLine_LOD2 | PASS | 18146 | 0 | 9.79 x 9.04 x 10.23 |  |
| ORRA-2164_StiltPine_TideEdge_LOD1 | PASS | 22726 | 0 | 4.02 x 4.68 x 7.09 |  |
| ORRA-2164_StiltPine_TideEdge_LOD2 | PASS | 7079 | 0 | 4.07 x 4.74 x 7.13 |  |
| ORRA-2165_BogSprucePair_LOD1 | PASS | 18401 | 0 | 3.10 x 2.46 x 7.81 |  |
| ORRA-2165_BogSprucePair_LOD2 | PASS | 5573 | 0 | 3.16 x 2.44 x 7.80 |  |
| ORRA-2166_BasinFruitTree_Post_LOD1 | PASS | 26443 | 0 | 3.91 x 5.09 x 4.55 |  |
| ORRA-2166_BasinFruitTree_Post_LOD2 | PASS | 7986 | 0 | 3.95 x 5.08 x 4.65 |  |
| ORRA-2167_CanalPollard_WallRoots_LOD1 | WARN | 20186 | 0 | 5.45 x 5.35 x 6.48 | WARN `normals`: 0 zero-length/non-finite, 2.30% of corners oppose their face |
| ORRA-2167_CanalPollard_WallRoots_LOD2 | WARN | 5573 | 0 | 5.47 x 5.32 x 6.44 | WARN `normals`: 0 zero-length/non-finite, 2.67% of corners oppose their face |
| ORRA-2168_SkimmingTree_LOD1 | WARN | 43264 | 0 | 6.28 x 6.70 x 3.80 | WARN `normals`: 0 zero-length/non-finite, 1.32% of corners oppose their face |
| ORRA-2168_SkimmingTree_LOD2 | WARN | 13687 | 0 | 6.27 x 6.75 x 3.72 | WARN `normals`: 0 zero-length/non-finite, 1.29% of corners oppose their face |
| ORRA-2169_DrownedSnag_LOD1 | PASS | 8159 | 0 | 3.16 x 3.02 x 7.49 |  |
| ORRA-2169_DrownedSnag_LOD2 | PASS | 1870 | 0 | 3.04 x 2.94 x 7.49 |  |
| ORRA-2170_LyingWillow_ShootRow_LOD1 | PASS | 13090 | 0 | 2.52 x 7.56 x 5.36 |  |
| ORRA-2170_LyingWillow_ShootRow_LOD2 | PASS | 3411 | 0 | 2.52 x 7.56 x 5.39 |  |
| ORRA-2171_RedRootThicket_LOD1 | PASS | 23106 | 0 | 3.84 x 1.98 x 2.66 |  |
| ORRA-2171_RedRootThicket_LOD2 | WARN | 4699 | 0 | 3.93 x 2.10 x 2.62 | WARN `normals`: 0 zero-length/non-finite, 2.94% of corners oppose their face |
| ORRA-2172_HangingConifer_WetRock_LOD1 | PASS | 36276 | 0 | 3.16 x 1.37 x 3.09 |  |
| ORRA-2172_HangingConifer_WetRock_LOD2 | PASS | 9336 | 0 | 3.21 x 1.40 x 3.09 |  |
| ORRA-2173_KneeRootTree_LOD1 | PASS | 18916 | 0 | 4.82 x 5.00 x 7.96 |  |
| ORRA-2173_KneeRootTree_LOD2 | PASS | 6828 | 0 | 4.83 x 5.11 x 8.00 |  |
| ORRA-2174_LevelTrunk_OverWater_LOD1 | PASS | 37651 | 0 | 6.42 x 10.00 x 6.06 |  |
| ORRA-2174_LevelTrunk_OverWater_LOD2 | PASS | 10740 | 0 | 6.33 x 9.98 x 6.09 |  |
| ORRA-2175_DroopingFruitBough_LOD1 | PASS | 9734 | 0 | 1.99 x 1.67 x 1.38 |  |
| ORRA-2175_DroopingFruitBough_LOD2 | PASS | 1381 | 0 | 1.98 x 1.68 x 1.39 |  |
| ORRA-2176_TrunkBridge_LOD1 | PASS | 9514 | 0 | 7.26 x 2.45 x 1.45 |  |
| ORRA-2176_TrunkBridge_LOD2 | PASS | 2191 | 0 | 7.25 x 2.45 x 1.45 |  |
| ORRA-2178_DrownedStump_SedgeIsland_LOD1 | PASS | 9998 | 0 | 3.38 x 2.87 x 2.14 |  |
| ORRA-2178_DrownedStump_SedgeIsland_LOD2 | PASS | 2383 | 0 | 3.39 x 2.87 x 2.18 |  |
| ORRA-2179_HummockBirch_LOD1 | PASS | 15850 | 0 | 2.50 x 2.76 x 4.71 |  |
| ORRA-2179_HummockBirch_LOD2 | PASS | 5693 | 0 | 2.46 x 2.60 x 4.72 |  |
| ORRA-2180_LivingWillowSpiling_2m_LOD1 | PASS | 20732 | 0 | 2.36 x 0.81 x 2.98 |  |
| ORRA-2180_LivingWillowSpiling_2m_LOD2 | PASS | 5668 | 0 | 2.40 x 0.92 x 3.00 |  |
| ORRA-2661_SplitCoastOak_OneArm_LOD1 | PASS | 22197 | 0 | 9.44 x 4.02 x 5.48 |  |
| ORRA-2661_SplitCoastOak_OneArm_LOD2 | PASS | 6030 | 0 | 9.42 x 4.08 x 5.50 |  |
| ORRA-2662_StagheadOak_CableBrace_LOD1 | WARN | 37885 | 0 | 8.35 x 6.19 x 10.02 | WARN `normals`: 0 zero-length/non-finite, 1.46% of corners oppose their face |
| ORRA-2662_StagheadOak_CableBrace_LOD2 | WARN | 9523 | 0 | 8.28 x 6.22 x 9.94 | WARN `normals`: 0 zero-length/non-finite, 1.75% of corners oppose their face |
| ORRA-2664_LivingStripPine_LOD1 | PASS | 17636 | 0 | 4.40 x 2.96 x 5.91 |  |
| ORRA-2664_LivingStripPine_LOD2 | PASS | 4118 | 0 | 4.38 x 2.80 x 5.96 |  |
| ORRA-2665_BrokenTopSpruce_LOD1 | PASS | 25697 | 0 | 4.25 x 3.20 x 8.36 |  |
| ORRA-2665_BrokenTopSpruce_LOD2 | PASS | 6876 | 0 | 4.22 x 3.20 x 8.37 |  |
| ORRA-2666_BoltedFruitTree_LOD1 | WARN | 19224 | 0 | 5.04 x 3.00 x 3.94 | WARN `normals`: 0 zero-length/non-finite, 1.41% of corners oppose their face |
| ORRA-2666_BoltedFruitTree_LOD2 | WARN | 5542 | 0 | 5.11 x 3.09 x 3.84 | WARN `normals`: 0 zero-length/non-finite, 1.80% of corners oppose their face |
| ORRA-2667_StoneFilledPollard_LOD1 | PASS | 12789 | 0 | 3.56 x 3.37 x 5.01 |  |
| ORRA-2667_StoneFilledPollard_LOD2 | PASS | 2990 | 0 | 3.63 x 3.37 x 5.01 |  |
| ORRA-2668_LostLimbTree_LOD1 | PASS | 35650 | 0 | 8.23 x 7.01 x 4.73 |  |
| ORRA-2668_LostLimbTree_LOD2 | PASS | 9989 | 0 | 8.16 x 7.03 x 4.80 |  |
| ORRA-2669_SnagWithLastShoot_LOD1 | WARN | 12813 | 0 | 3.34 x 2.44 x 5.91 | WARN `normals`: 0 zero-length/non-finite, 1.00% of corners oppose their face |
| ORRA-2669_SnagWithLastShoot_LOD2 | PASS | 3749 | 0 | 3.31 x 2.44 x 5.92 |  |
| ORRA-2670_WillowShell_LOD1 | PASS | 31800 | 0 | 5.84 x 4.42 x 5.31 |  |
| ORRA-2670_WillowShell_LOD2 | WARN | 8836 | 0 | 5.88 x 4.45 x 5.37 | WARN `normals`: 0 zero-length/non-finite, 1.22% of corners oppose their face |
| ORRA-2671_BrokenShrub_NewShoots_LOD1 | PASS | 12669 | 0 | 3.11 x 3.25 x 1.41 |  |
| ORRA-2671_BrokenShrub_NewShoots_LOD2 | WARN | 2496 | 0 | 3.07 x 3.08 x 1.45 | WARN `normals`: 0 zero-length/non-finite, 1.31% of corners oppose their face |
| ORRA-2672_HalfBrownConifer_LOD1 | PASS | 15224 | 0 | 3.02 x 3.36 x 0.98 |  |
| ORRA-2672_HalfBrownConifer_LOD2 | PASS | 3293 | 0 | 3.06 x 3.23 x 1.02 |  |
| ORRA-2673_WoundedPaleTree_LOD1 | PASS | 13486 | 0 | 3.97 x 3.90 x 9.23 |  |
| ORRA-2673_WoundedPaleTree_LOD2 | PASS | 3789 | 0 | 3.92 x 3.95 x 9.06 |  |
| ORRA-2674_SecondCrownTree_LOD1 | PASS | 22173 | 0 | 5.57 x 3.83 x 7.06 |  |
| ORRA-2674_SecondCrownTree_LOD2 | PASS | 6042 | 0 | 5.49 x 3.93 x 7.11 |  |
| ORRA-2676_FallenTree_StillGreen_LOD1 | WARN | 36116 | 0 | 8.52 x 4.42 x 4.16 | WARN `normals`: 0 zero-length/non-finite, 2.03% of corners oppose their face |
| ORRA-2676_FallenTree_StillGreen_LOD2 | WARN | 10829 | 0 | 8.51 x 4.45 x 4.14 | WARN `normals`: 0 zero-length/non-finite, 2.02% of corners oppose their face |
| ORRA-2677_WornPathRoots_LOD1 | PASS | 7988 | 0 | 6.13 x 5.01 x 0.60 |  |
| ORRA-2677_WornPathRoots_LOD2 | PASS | 2316 | 0 | 6.14 x 5.01 x 0.60 |  |
| ORRA-2679_HangingTopBirch_LOD1 | PASS | 19335 | 0 | 3.48 x 3.37 x 6.67 |  |
| ORRA-2679_HangingTopBirch_LOD2 | PASS | 5468 | 0 | 3.40 x 3.40 x 6.67 |  |
| ORRA-2680_GappyHedge_Wattle_2m_LOD1 | PASS | 39575 | 0 | 2.33 x 1.63 x 2.95 |  |
| ORRA-2680_GappyHedge_Wattle_2m_LOD2 | PASS | 17269 | 0 | 2.36 x 1.65 x 2.90 |  |
| ORRA-0166_FigTree_OldLeaning_LOD1 | WARN | 38301 | 0 | 5.82 x 5.31 x 4.75 | WARN `texel_density`: M_BM_FoodSkins: 2.62x the density its 1.0 m tile implies |
| ORRA-0166_FigTree_OldLeaning_LOD2 | WARN | 6180 | 0 | 5.78 x 5.56 x 4.82 | WARN `texel_density`: M_BM_FoodSkins: 2.56x the density its 1.0 m tile implies |
| ORRA-0165_Cypress_OldTwinTop_LOD1 | PASS | 66387 | 0 | 2.17 x 2.01 x 7.49 |  |
| ORRA-0165_Cypress_OldTwinTop_LOD2 | PASS | 20935 | 0 | 2.21 x 2.00 x 7.54 |  |
| ORRA-0175_PlaneBough_TopEdge_LOD1 | WARN | 8640 | 0 | 4.15 x 2.09 x 1.28 | WARN `degenerate_triangles`: 2 of 8640 triangles have (near) zero area<br>WARN `normals`: 0 zero-length/non-finite, 5.52% of corners oppose their face |
| ORRA-0175_PlaneBough_TopEdge_LOD2 | PASS | 1397 | 0 | 3.98 x 2.15 x 1.28 |  |
| ORRA-0175_PearBough_FromTheStem_LOD1 | PASS | 9957 | 0 | 2.98 x 0.83 x 0.86 |  |
| ORRA-0175_PearBough_FromTheStem_LOD2 | PASS | 1751 | 0 | 2.94 x 0.82 x 0.80 |  |
| ORRA-1162_FarTrees_LeafySlope60m_LOD1 | PASS | 38627 | 0 | 68.25 x 29.73 x 21.16 |  |
| ORRA-1162_FarTrees_LeafySlope60m_LOD2 | PASS | 11745 | 0 | 68.73 x 29.58 x 21.25 |  |

## Batch-level

- PASS `textures:M_BM_BarkFig`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPlated`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
