# Validation: Batch_045

81 assets re-imported in Blender 5.2.6 LTS: **67 pass, 14 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1521_ClayGableRoof_YardCatslide4m | PASS | 59966 | 6 | 4.05 x 10.92 x 6.63 |  |
| ORRA-1521_ClayGableRoof_YardCatslideEnd | PASS | 9856 | 6 | 0.57 x 10.91 x 4.27 |  |
| ORRA-1522_SeamMetalRoof_YardVeranda4m | PASS | 14738 | 7 | 4.00 x 3.38 x 4.42 |  |
| ORRA-1523_ShallowHipRoof_CloisterCorner | PASS | 16534 | 8 | 6.61 x 6.61 x 1.39 |  |
| ORRA-1523_ShallowHipRoof_CloisterMid3m | PASS | 6254 | 4 | 3.03 x 5.15 x 1.23 |  |
| ORRA-1524_SawtoothRoof_YardShed4m | PASS | 19592 | 5 | 4.11 x 4.64 x 5.26 |  |
| ORRA-1524_SawtoothRoof_YardShedEnd | WARN | 1638 | 2 | 1.11 x 4.16 x 3.39 | WARN `pivot`: origin is 3.182 m outside the bounds |
| ORRA-1525_FlatParapetRoof_LightWell4m | PASS | 39538 | 21 | 4.06 x 8.04 x 1.89 |  |
| ORRA-1526_CurvedSlateRoof_YardExedra | PASS | 17616 | 6 | 6.02 x 6.03 x 2.04 |  |
| ORRA-1526_CurvedSlateRoof_ExedraStraight2m | PASS | 3374 | 1 | 2.01 x 3.43 x 2.04 |  |
| ORRA-1527_RidgeCap_YardPent2m | PASS | 2132 | 1 | 2.03 x 0.35 x 0.43 |  |
| ORRA-1527_RidgeCap_YardPentEnd | PASS | 1052 | 1 | 0.38 x 0.34 x 0.57 |  |
| ORRA-1528_RainGutter_YardClay2m | PASS | 1984 | 1 | 2.00 x 0.18 x 0.13 |  |
| ORRA-1528_RainGutter_YardClayOutlet | PASS | 1106 | 2 | 0.50 x 0.18 x 0.23 |  |
| ORRA-1528_RainGutter_YardClayStop | PASS | 404 | 1 | 0.27 x 0.20 x 0.13 |  |
| ORRA-1529_RainGutter_YardClayCatchCorner | PASS | 1564 | 4 | 0.58 x 0.58 x 0.35 |  |
| ORRA-1530_Downspout_RainChainBasin | WARN | 11118 | 2 | 0.70 x 0.98 x 2.83 | WARN `pivot`: origin is 0.099 m outside the bounds |
| ORRA-1531_TimberTruss_YardHalfTruss4m | WARN | 3802 | 6 | 0.35 x 3.97 x 3.69 | WARN `pivot`: origin is 0.050 m outside the bounds |
| ORRA-1532_RoofLantern_GreenVault | PASS | 7148 | 4 | 1.87 x 3.37 x 1.33 |  |
| ORRA-1533_ChimneyStack_YardHearth | PASS | 19480 | 8 | 1.72 x 1.12 x 6.03 |  |
| ORRA-1534_RoofCowl_LouvredCupola | PASS | 8136 | 2 | 1.16 x 1.21 x 2.78 |  |
| ORRA-1534_RoofCowl_CupolaVane | PASS | 252 | 2 | 0.91 x 0.05 x 0.50 |  |
| ORRA-1535_TimberBalcony_YardInnerCorner | PASS | 33766 | 13 | 3.26 x 3.26 x 2.55 |  |
| ORRA-1536_StoneCorbelBalcony_PlantedParapet | PASS | 29032 | 11 | 2.66 x 1.19 x 2.23 |  |
| ORRA-1537_TimberGallery_YardTwoStorey4m | PASS | 32242 | 7 | 4.01 x 2.36 x 6.85 |  |
| ORRA-1537_TimberGallery_YardTwoStoreyEnd | PASS | 9872 | 7 | 1.02 x 2.36 x 6.85 |  |
| ORRA-1537_TimberGallery_YardTwoStoreyCorner | PASS | 23994 | 9 | 3.03 x 3.02 x 6.85 |  |
| ORRA-1538_GalleryScreen_VineTrellis | PASS | 17942 | 2 | 1.98 x 0.42 x 2.27 |  |
| ORRA-1539_TimberStair_CoveredFlight | PASS | 25637 | 15 | 6.70 x 1.49 x 6.14 |  |
| ORRA-1540_StoneStair_YardCornerTurn | PASS | 20556 | 14 | 5.90 x 3.00 x 4.37 |  |
| ORRA-2021_ClayGableRoof_StormParapet4m | PASS | 45844 | 4 | 4.05 x 8.59 x 3.33 |  |
| ORRA-2021_ClayGableRoof_StormGableEnd | PASS | 6526 | 4 | 0.47 x 8.21 x 3.69 |  |
| ORRA-2022_SeamMetalRoof_ValleyDrain4m | PASS | 14796 | 5 | 4.00 x 8.11 x 1.23 |  |
| ORRA-2023_ShallowHipRoof_PolygonEnd | PASS | 16228 | 10 | 5.52 x 9.32 x 2.35 |  |
| ORRA-2024_SawtoothRoof_CurvedCopper4m | PASS | 23740 | 8 | 4.37 x 8.92 x 2.22 |  |
| ORRA-2025_FlatParapetRoof_ScupperDeck4m | WARN | 13844 | 8 | 4.00 x 8.31 x 2.49 | WARN `seam_x`: all 426 open seam vertices lie within 1 mm of the opposite edge; 3 of 43 capped seam vertices are more than 1 mm from the opposite edge (worst 94.3 mm): ends are closed, so a visible step, not a hole |
| ORRA-2026_CurvedSlateRoof_SweptEave4m | PASS | 22048 | 12 | 4.02 x 9.67 x 3.77 |  |
| ORRA-2026_CurvedSlateRoof_SweptGableEnd | PASS | 6102 | 24 | 0.44 x 9.67 x 3.69 |  |
| ORRA-2027_RidgeCap_StoneSaddle2m | PASS | 1052 | 1 | 2.00 x 0.44 x 0.27 |  |
| ORRA-2027_RidgeCap_StoneSaddleEnd | PASS | 282 | 2 | 0.45 x 0.41 x 0.66 |  |
| ORRA-2028_RainGutter_CastOgeeOverflow2m | PASS | 2302 | 1 | 2.00 x 0.23 x 0.29 |  |
| ORRA-2028_RainGutter_CastOgeeOutlet | PASS | 1400 | 2 | 0.50 x 0.19 x 0.31 |  |
| ORRA-2028_RainGutter_CastOgeeStop | PASS | 511 | 1 | 0.27 x 0.23 x 0.29 |  |
| ORRA-2029_RainGutter_OgeeCornerSpitter | PASS | 1568 | 3 | 1.01 x 1.01 x 0.39 |  |
| ORRA-2030_Downspout_TwinYBranch | PASS | 5402 | 9 | 1.06 x 0.99 x 2.83 |  |
| ORRA-2031_TimberTruss_ScissorHoldDown8m | WARN | 4954 | 7 | 0.43 x 7.97 x 3.86 | WARN `pivot`: origin is 0.017 m outside the bounds |
| ORRA-2032_RoofLantern_StormDome | PASS | 11392 | 3 | 2.82 x 2.82 x 1.60 |  |
| ORRA-2033_ChimneyStack_StormRound | PASS | 4940 | 3 | 3.00 x 1.32 x 3.21 |  |
| ORRA-2034_RoofCowl_HPipeStorm | PASS | 3344 | 5 | 0.89 x 0.85 x 1.80 |  |
| ORRA-2035_TimberBalcony_RodHung | WARN | 14842 | 4 | 3.01 x 1.37 x 2.71 | WARN `texel_density`: M_BM_RopeFibre: 2.73x the density its 0.125 m tile implies |
| ORRA-2036_StoneCorbelBalcony_LookoutBox | PASS | 3804 | 11 | 2.71 x 1.54 x 2.09 |  |
| ORRA-2037_TimberGallery_StormBoarded4m | PASS | 13700 | 10 | 4.00 x 2.31 x 3.84 |  |
| ORRA-2037_TimberGallery_StormBoardedEnd | PASS | 5804 | 4 | 0.52 x 2.35 x 3.84 |  |
| ORRA-2038_GalleryScreen_TopHungStorm | PASS | 2030 | 4 | 1.89 x 0.17 x 2.39 |  |
| ORRA-2038_GalleryScreen_StormLeaf | PASS | 1560 | 1 | 1.60 x 0.10 x 1.43 |  |
| ORRA-2039_TimberStair_DogLegTower | PASS | 17193 | 15 | 4.59 x 2.34 x 4.51 |  |
| ORRA-2040_StoneStair_CurvedRunnel | PASS | 13504 | 28 | 5.24 x 4.21 x 4.37 |  |
| ORRA-2521_ClayGableRoof_SaggingRepair4m | PASS | 54879 | 4 | 4.05 x 8.92 x 3.72 |  |
| ORRA-2521_ClayGableRoof_SaggingRepairEnd | PASS | 8802 | 6 | 2.38 x 8.92 x 6.65 |  |
| ORRA-2522_SeamMetalRoof_SteppedPatch4m | PASS | 11904 | 3 | 4.02 x 3.36 x 4.16 |  |
| ORRA-2523_ShallowHipRoof_HalfHipRepair | PASS | 25348 | 10 | 4.52 x 9.15 x 2.20 |  |
| ORRA-2524_SawtoothRoof_OddTeeth4m | PASS | 29190 | 11 | 4.12 x 8.23 x 5.33 |  |
| ORRA-2525_FlatParapetRoof_RebuiltCorner4m | PASS | 17722 | 16 | 4.00 x 8.35 x 1.39 |  |
| ORRA-2525_FlatParapetRoof_HatchLid | PASS | 1732 | 1 | 1.23 x 1.44 x 0.16 |  |
| ORRA-2526_CurvedSlateRoof_ScarfedBow4m | WARN | 19834 | 6 | 4.04 x 8.95 x 4.06 | WARN `seam_x`: 7 of 1313 open seam vertices are more than 1 mm from the opposite edge (worst 60.7 mm) |
| ORRA-2526_CurvedSlateRoof_ScarfedBowEnd | PASS | 5962 | 16 | 0.50 x 8.95 x 4.07 |  |
| ORRA-2527_RidgeCap_MixedRepair2m | PASS | 3004 | 1 | 2.00 x 1.02 x 0.44 |  |
| ORRA-2528_RainGutter_SplicedPatch2m | PASS | 1456 | 1 | 2.00 x 0.19 x 0.33 |  |
| ORRA-2528_RainGutter_SplicedLogSpout | PASS | 590 | 1 | 1.04 x 0.19 x 0.18 |  |
| ORRA-2529_RainGutter_DropBoxCorner | PASS | 2000 | 3 | 0.72 x 0.83 x 0.69 |  |
| ORRA-2530_Downspout_PatchedBarrel | WARN | 6748 | 4 | 1.11 x 0.84 x 2.87 | WARN `texel_density`: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies |
| ORRA-2531_TimberTruss_ScarfedPropped8m | WARN | 6596 | 6 | 0.45 x 7.96 x 5.87 | WARN `pivot`: origin is 0.020 m outside the bounds |
| ORRA-2532_RoofLantern_ReclaimedSash | PASS | 6180 | 1 | 2.21 x 1.68 x 1.16 |  |
| ORRA-2533_ChimneyStack_LeaningRebuilt | PASS | 18622 | 3 | 2.86 x 0.95 x 3.26 |  |
| ORRA-2534_RoofCowl_HalfBarrelVent | WARN | 7216 | 2 | 1.32 x 1.01 x 1.61 | WARN `texel_density`: M_BM_RopeFibre: 2.26x the density its 0.125 m tile implies |
| ORRA-2535_TimberBalcony_ExtendedProp | WARN | 10930 | 10 | 3.36 x 1.73 x 4.37 | WARN `texel_density`: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies |
| ORRA-2536_StoneCorbelBalcony_BrokenSlab | WARN | 6894 | 8 | 2.57 x 1.33 x 2.23 | WARN `texel_density`: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies |
| ORRA-2537_TimberGallery_ProppedBay4m | WARN | 15850 | 8 | 4.02 x 2.36 x 3.85 | WARN `texel_density`: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies |
| ORRA-2538_GalleryScreen_PatchworkShutters | PASS | 4304 | 1 | 1.89 x 0.21 x 2.25 |  |
| ORRA-2539_TimberStair_SplintedSteep | WARN | 13358 | 13 | 1.78 x 5.33 x 4.33 | WARN `texel_density`: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies |
| ORRA-2540_StoneStair_BridgedGap | PASS | 17160 | 12 | 6.34 x 1.25 x 4.38 |  |

## Batch-level

- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrickFace_Replaced`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile_Replaced`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GardenLeaf`: BC, N, ORM at 512 px
- PASS `textures:M_BM_GardenLeaf_Bloom`: BC, N, ORM at 512 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Fresh`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate_Replaced`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RubbleMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas_Tarred`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TernePlate`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Tarred`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
