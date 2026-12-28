# Validation: Batch_053

60 assets re-imported in Blender 5.2.6 LTS: **44 pass, 16 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1681_DrapedGrass_LedgeEdge | WARN | 5103 | 0 | 1.54 x 0.65 x 0.83 | WARN `normals`: 0 zero-length/non-finite, 11.42% of corners oppose their face |
| ORRA-1682_FloatingGrass_StreamTails | PASS | 5132 | 0 | 2.80 x 1.26 x 1.14 |  |
| ORRA-1683_LightSeekingTuft_RockFoot | WARN | 4270 | 1 | 1.21 x 0.94 x 0.67 | WARN `texel_density`: M_BM_LimestoneWeathered: 2.03x the density its 2.0 m tile implies |
| ORRA-1684_WhorlPlant_ThreeStoreys | PASS | 4947 | 0 | 0.88 x 0.92 x 0.78 |  |
| ORRA-1685_FernCurtain_Overhang | PASS | 24194 | 0 | 1.59 x 0.73 x 1.09 |  |
| ORRA-1686_JointedReeds_ShadePool | PASS | 15375 | 0 | 1.05 x 0.85 x 1.29 |  |
| ORRA-1687_PearlStrings_WetLedge | WARN | 20044 | 0 | 0.87 x 0.22 x 0.61 | WARN `texel_density`: M_BM_Moss: 2.08x the density its 1.0 m tile implies |
| ORRA-1688_CreeperOverStone_LargeLeaves | WARN | 17035 | 1 | 1.01 x 0.79 x 0.46 | WARN `texel_density`: M_BM_LimestoneWeathered: 2.06x the density its 2.0 m tile implies |
| ORRA-1689_MossBeard_DrippingLip | PASS | 19010 | 0 | 1.20 x 0.36 x 0.73 |  |
| ORRA-1690_LeafLichen_Trumpets | WARN | 34695 | 0 | 1.13 x 0.84 x 0.30 | WARN `texel_density`: M_BM_Moss: 2.04x the density its 1.0 m tile implies |
| ORRA-1691_WaterDock_UprightLeaves | PASS | 10047 | 0 | 0.97 x 1.03 x 1.76 |  |
| ORRA-1692_RedTrumpets_OneSided | PASS | 4899 | 0 | 0.52 x 0.60 x 0.88 |  |
| ORRA-1693_CreamBells_ArchedStems | PASS | 6316 | 0 | 0.79 x 0.82 x 0.78 |  |
| ORRA-1694_VioletCarpet_MossyRoot | PASS | 12523 | 0 | 1.15 x 0.97 x 0.23 |  |
| ORRA-1695_SpinyEvergreen_LeggyShrub | PASS | 44844 | 1 | 1.48 x 1.43 x 2.15 |  |
| ORRA-1696_IvyRootCurtain_2m | PASS | 16759 | 0 | 1.38 x 0.33 x 2.10 |  |
| ORRA-1697_MossRail_HangingLeaves_2m | WARN | 19097 | 0 | 2.01 x 0.31 x 0.35 | WARN `pivot`: origin is 0.757 m outside the bounds |
| ORRA-1698_SoakedLeafDam_Gutter | PASS | 14333 | 0 | 1.40 x 0.58 x 0.17 |  |
| ORRA-1699_MossedTwigs_RedCups | PASS | 16706 | 0 | 1.26 x 1.13 x 0.11 |  |
| ORRA-1700_CottonFen_ThreePools | PASS | 18866 | 0 | 3.04 x 2.40 x 0.74 |  |
| ORRA-2181_ShelterTail_BehindStone | WARN | 9871 | 1 | 2.00 x 0.69 x 0.52 | WARN `texel_density`: M_BM_LimestoneWeathered: 2.05x the density its 2.0 m tile implies |
| ORRA-2182_FlagPlumes_2m | PASS | 18614 | 0 | 3.09 x 1.62 x 1.74 |  |
| ORRA-2183_TumbleBall_DryGrass | PASS | 13266 | 1 | 0.73 x 0.75 x 0.60 |  |
| ORRA-2184_CompassFan_EdgeToSun | PASS | 2496 | 0 | 0.74 x 0.44 x 0.73 |  |
| ORRA-2185_CliffFern_CrackRow | PASS | 15167 | 0 | 1.04 x 0.33 x 0.27 |  |
| ORRA-2186_LodgedReeds_AfterGale | PASS | 15008 | 0 | 3.24 x 2.15 x 2.22 |  |
| ORRA-2187_CandleSucculent_NineColumns | PASS | 35024 | 0 | 0.60 x 0.54 x 0.51 |  |
| ORRA-2188_CrescentMat_LeeFlowers | PASS | 30524 | 0 | 1.01 x 1.23 x 0.09 |  |
| ORRA-2189_CrackedMoss_27Plates | PASS | 15036 | 0 | 1.15 x 0.94 x 0.08 |  |
| ORRA-2190_BirdStone_OchreCrust | WARN | 18166 | 1 | 0.85 x 0.65 x 0.73 | WARN `texel_density`: M_BM_LimestoneWeathered: 2.02x the density its 2.0 m tile implies |
| ORRA-2191_BowedDock_TornLeaves | PASS | 4675 | 0 | 0.68 x 0.53 x 0.81 |  |
| ORRA-2192_RedDome_StemlessCushion | PASS | 23072 | 0 | 0.55 x 0.51 x 0.23 |  |
| ORRA-2193_SilverMat_PaperyHeads | PASS | 38512 | 0 | 0.80 x 0.67 x 0.20 |  |
| ORRA-2194_SweptSpikes_HalfShrub | PASS | 21789 | 0 | 0.63 x 0.67 x 0.47 |  |
| ORRA-2195_ThornWedge_2m | PASS | 54003 | 2 | 2.08 x 1.27 x 1.14 |  |
| ORRA-2196_TreeIvy_WallTop | PASS | 31626 | 0 | 1.60 x 0.78 x 1.65 |  |
| ORRA-2197_StreamingVine_Railing_2m | WARN | 12218 | 0 | 2.10 x 0.96 x 0.37 | WARN `pivot`: origin is 0.805 m outside the bounds |
| ORRA-2198_LeafRipples_FiveBars | PASS | 17391 | 0 | 1.97 x 1.27 x 0.10 |  |
| ORRA-2199_StrandLine_BleachedSticks_3m | PASS | 12504 | 0 | 3.34 x 0.64 x 0.13 |  |
| ORRA-2200_CliffTurf_WindBars | WARN | 30498 | 0 | 3.33 x 2.66 x 0.21 | WARN `texel_density`: M_BM_Moss: 2.1x the density its 1.0 m tile implies |
| ORRA-2681_StrawStar_NewGreenHeart | WARN | 3085 | 0 | 0.76 x 0.82 x 0.17 | WARN `normals`: 0 zero-length/non-finite, 5.19% of corners oppose their face |
| ORRA-2682_DeadCanes_BrokenStand | WARN | 11282 | 0 | 1.55 x 1.45 x 1.89 | WARN `normals`: 0 zero-length/non-finite, 1.38% of corners oppose their face |
| ORRA-2683_ThatchHat_DroughtTuft | PASS | 10436 | 0 | 1.00 x 0.99 x 0.68 |  |
| ORRA-2684_LimpLeaves_ShutUmbrellas | PASS | 3903 | 0 | 0.69 x 0.64 x 0.39 |  |
| ORRA-2685_BrownFern_NewCoils | PASS | 12271 | 0 | 1.28 x 1.28 x 0.33 |  |
| ORRA-2686_CutReeds_TwoSheaves | PASS | 16280 | 1 | 2.57 x 1.63 x 0.52 |  |
| ORRA-2687_ClosedRosettes_DrySeason | PASS | 15367 | 0 | 0.44 x 0.41 x 0.29 |  |
| ORRA-2688_BareRunners_RedBuds | PASS | 17366 | 0 | 1.16 x 1.13 x 0.07 |  |
| ORRA-2689_PeeledMoss_RolledBack | WARN | 6924 | 0 | 1.16 x 0.72 x 0.16 | WARN `texel_density`: M_BM_Moss: 2.19x the density its 1.0 m tile implies |
| ORRA-2690_LichenGhostRings_Flakes | WARN | 13190 | 0 | 1.21 x 0.95 x 0.23 | WARN `uv_area`: 168 of 13190 triangles (1.27%) have no UV area<br>WARN `texel_density`: M_BM_LimestoneWeathered: 2.16x the density its 2.0 m tile implies |
| ORRA-2691_DockSkeleton_FiveStalks | PASS | 11765 | 0 | 0.63 x 0.61 x 1.21 |  |
| ORRA-2692_SeedUrns_WinterRosette | PASS | 3876 | 0 | 0.39 x 0.40 x 0.47 |  |
| ORRA-2693_UmbelNests_DryStems | PASS | 23878 | 0 | 0.96 x 1.03 x 0.98 |  |
| ORRA-2694_HollowHeather_RustBells | PASS | 32672 | 0 | 1.25 x 1.06 x 0.47 |  |
| ORRA-2695_BareThorn_BirdNest | WARN | 20284 | 1 | 1.22 x 1.34 x 1.52 | WARN `degenerate_triangles`: 36 of 20284 triangles have (near) zero area |
| ORRA-2696_DeadIvyNet_LooseFlap | PASS | 21990 | 0 | 1.57 x 0.50 x 2.03 |  |
| ORRA-2697_PrunedVine_Railing_2m | WARN | 9433 | 0 | 2.00 x 0.13 x 0.21 | WARN `pivot`: origin is 0.859 m outside the bounds |
| ORRA-2698_LeafMould_Skeletons | PASS | 10673 | 0 | 1.23 x 1.01 x 0.13 |  |
| ORRA-2699_WiltedBranch_DryLeaves | PASS | 22783 | 0 | 2.16 x 1.19 x 0.47 |  |
| ORRA-2700_MownMeadow_ThreeSwaths | PASS | 40644 | 0 | 3.31 x 2.55 x 0.24 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
