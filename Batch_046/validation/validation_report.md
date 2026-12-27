# Validation: Batch_046

61 assets re-imported in Blender 5.2.6 LTS: **46 pass, 15 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1581_WharfDeck_HalfTideLanding | WARN | 15225 | 4 | 3.00 x 2.45 x 3.45 | WARN `pivot`: origin is 1.149 m outside the bounds |
| ORRA-1582_QuayWall_Scoured4m | PASS | 72122 | 5 | 4.00 x 2.27 x 4.10 |  |
| ORRA-1583_MooringPost_TideNecked | PASS | 12360 | 2 | 0.60 x 0.49 x 6.89 |  |
| ORRA-1584_MooringRing_RopeWornEdge | PASS | 8414 | 2 | 0.99 x 0.57 x 0.98 |  |
| ORRA-1585_TimberBollard_SaltSplit | PASS | 6424 | 2 | 0.94 x 0.90 x 1.09 |  |
| ORRA-1586_Gangway_TidalGrating | PASS | 18402 | 2 | 8.11 x 1.47 x 2.34 |  |
| ORRA-1587_ServiceStair_WornWallSteps | PASS | 29004 | 8 | 3.02 x 1.34 x 2.43 |  |
| ORRA-1588_FloatingPontoon_IronTanks | PASS | 30528 | 3 | 4.00 x 3.60 x 1.18 |  |
| ORRA-1589_SlipwayRamp_WashedOut | PASS | 62044 | 3 | 4.00 x 4.14 x 1.88 |  |
| ORRA-1590_BoatCradle_ScrubbingGrid | PASS | 19036 | 11 | 6.20 x 4.64 x 4.71 |  |
| ORRA-1591_NetDryingRack_WindScreen | WARN | 76348 | 9 | 4.30 x 1.85 x 2.84 | WARN `texel_density`: M_BM_RopeFibre: 4.1x the density its 0.125 m tile implies |
| ORRA-1592_CargoWinch_HoodedCrab | PASS | 19870 | 6 | 1.81 x 1.68 x 2.05 |  |
| ORRA-1593_CraneLatticeFrame_SheerLegs | PASS | 33432 | 9 | 8.86 x 5.40 x 9.78 |  |
| ORRA-1594_StorageShed_PiledStore | WARN | 66412 | 24 | 4.02 x 4.84 x 9.97 | WARN `texel_density`: M_BM_RopeFibre: 2.02x the density its 0.125 m tile implies |
| ORRA-1595_FerryShelter_SprayWall | PASS | 12152 | 8 | 4.44 x 2.53 x 2.82 |  |
| ORRA-1596_NavigationMarker_TideStaff | PASS | 19236 | 5 | 2.17 x 1.94 x 6.81 |  |
| ORRA-1597_PierRailing_StoneChain | WARN | 10680 | 3 | 2.05 x 0.22 x 1.37 | WARN `pivot`: origin is 0.049 m outside the bounds |
| ORRA-1598_BreakwaterSegment_Slumped | PASS | 167144 | 5 | 9.37 x 12.41 x 6.01 |  |
| ORRA-1599_ObservationPlatform_RockLedge | PASS | 111872 | 33 | 8.63 x 5.85 x 3.67 |  |
| ORRA-1600_FishCleaningStation_TideBasins | PASS | 12840 | 13 | 3.85 x 1.08 x 1.12 |  |
| ORRA-2081_WharfDeck_Patched4m | PASS | 11820 | 3 | 3.99 x 4.00 x 0.58 |  |
| ORRA-2081_WharfDeck_SplicedBent | WARN | 11898 | 3 | 2.63 x 0.50 x 5.49 | WARN `pivot`: origin is 0.513 m outside the bounds |
| ORRA-2082_QuayWall_BrickPatched4m | PASS | 38928 | 1 | 4.00 x 1.08 x 4.02 |  |
| ORRA-2083_MooringPost_ScarfedHead | PASS | 9924 | 2 | 0.65 x 0.55 x 7.10 |  |
| ORRA-2084_MooringRing_CrampedStone | WARN | 1916 | 2 | 1.05 x 0.57 x 1.33 | WARN `pivot`: origin is 0.245 m outside the bounds |
| ORRA-2085_TimberBollard_IronSleeve | PASS | 6124 | 3 | 0.72 x 0.72 x 1.13 |  |
| ORRA-2086_Gangway_TrussRodRepair | PASS | 22768 | 4 | 9.12 x 1.45 x 2.38 |  |
| ORRA-2087_ServiceStair_TimberOverStone | PASS | 15124 | 24 | 4.09 x 1.58 x 4.89 |  |
| ORRA-2088_FloatingPontoon_OddFloats | PASS | 31572 | 3 | 4.00 x 3.77 x 1.07 |  |
| ORRA-2089_SlipwayRamp_Relaid | PASS | 53583 | 3 | 4.00 x 4.02 x 1.87 |  |
| ORRA-2090_BoatCradle_KeelBlocksShores | PASS | 11566 | 9 | 6.06 x 3.79 x 1.47 |  |
| ORRA-2091_NetDryingRack_OldSpars | WARN | 63210 | 7 | 5.25 x 2.61 x 3.14 | WARN `texel_density`: M_BM_RopeFibre: 4.05x the density its 0.125 m tile implies |
| ORRA-2092_CargoWinch_RebuiltFrame | PASS | 17574 | 5 | 1.81 x 1.85 x 1.34 |  |
| ORRA-2093_CraneLatticeFrame_TimberDerrick | PASS | 22202 | 6 | 5.71 x 1.91 x 6.78 |  |
| ORRA-2094_StorageShed_MixedRepairs | PASS | 53498 | 17 | 5.71 x 5.10 x 4.33 |  |
| ORRA-2095_FerryShelter_OldWheelhouse | PASS | 13642 | 16 | 3.24 x 3.07 x 3.33 |  |
| ORRA-2096_NavigationMarker_ShipsMast | PASS | 26848 | 5 | 5.08 x 4.72 x 7.42 |  |
| ORRA-2097_PierRailing_MixedLengths | WARN | 4056 | 1 | 2.00 x 0.16 x 1.14 | WARN `pivot`: origin is 0.020 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.21x the density its 0.125 m tile implies |
| ORRA-2098_BreakwaterSegment_CribRepair | PASS | 110342 | 3 | 4.90 x 6.96 x 4.85 |  |
| ORRA-2099_ObservationPlatform_OldPier | PASS | 22666 | 24 | 6.75 x 3.44 x 3.50 |  |
| ORRA-2100_FishCleaningStation_HatchTable | WARN | 14446 | 5 | 2.43 x 0.99 x 1.77 | WARN `texel_density`: M_BM_RopeFibre: 2.27x the density its 0.125 m tile implies |
| ORRA-2581_WharfDeck_InletLanding | PASS | 11658 | 6 | 3.60 x 2.44 x 4.05 |  |
| ORRA-2582_QuayWall_DryStoneBank4m | PASS | 33104 | 5 | 4.00 x 2.02 x 2.86 |  |
| ORRA-2583_MooringPost_PaintedInlet | PASS | 7112 | 1 | 0.53 x 0.35 x 4.87 |  |
| ORRA-2584_MooringRing_StandingStone | PASS | 3484 | 1 | 0.81 x 0.64 x 1.09 |  |
| ORRA-2585_TimberBollard_SeatStump | PASS | 6156 | 2 | 0.84 x 0.84 x 0.57 |  |
| ORRA-2586_Gangway_CamberedBridge | PASS | 16970 | 18 | 5.02 x 1.56 x 1.75 |  |
| ORRA-2587_ServiceStair_WaterSteps | PASS | 24624 | 16 | 2.88 x 3.46 x 4.18 |  |
| ORRA-2588_FloatingPontoon_RowboatDock | PASS | 25926 | 3 | 4.27 x 3.50 x 1.14 |  |
| ORRA-2589_SlipwayRamp_LogRollers | PASS | 6716 | 2 | 3.00 x 1.93 x 0.99 |  |
| ORRA-2590_BoatCradle_TwoTierRack | PASS | 24148 | 9 | 3.18 x 2.68 x 2.82 |  |
| ORRA-2591_NetDryingRack_LeanTo | WARN | 29238 | 5 | 2.99 x 1.61 x 2.92 | WARN `texel_density`: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies |
| ORRA-2592_CargoWinch_PostWinch | WARN | 5658 | 3 | 0.87 x 2.38 x 1.65 | WARN `texel_density`: M_BM_RopeFibre: 2.02x the density its 0.125 m tile implies |
| ORRA-2593_CraneLatticeFrame_SlipGantry | PASS | 26396 | 10 | 2.76 x 3.57 x 3.35 |  |
| ORRA-2594_StorageShed_Boathouse | WARN | 121670 | 17 | 4.64 x 8.41 x 7.29 | WARN `texel_density`: M_BM_RopeFibre: 2.02x the density its 0.125 m tile implies |
| ORRA-2595_FerryShelter_CallPavilion | WARN | 28164 | 21 | 4.42 x 3.85 x 4.72 | WARN `texel_density`: M_BM_RopeFibre: 2.53x the density its 0.125 m tile implies |
| ORRA-2596_NavigationMarker_InletLantern | WARN | 7635 | 3 | 1.00 x 0.93 x 5.60 | WARN `texel_density`: M_BM_RopeFibre: 2.53x the density its 0.125 m tile implies |
| ORRA-2597_PierRailing_BenchRail | PASS | 3180 | 2 | 2.00 x 0.61 x 1.07 |  |
| ORRA-2598_BreakwaterSegment_LogBoom | PASS | 22298 | 3 | 6.19 x 1.28 x 1.45 |  |
| ORRA-2599_ObservationPlatform_ReedLookout | WARN | 50980 | 20 | 4.98 x 3.78 x 3.51 | WARN `texel_density`: M_BM_RopeFibre: 3.22x the density its 0.125 m tile implies |
| ORRA-2600_FishCleaningStation_GabledSink | PASS | 13606 | 10 | 2.49 x 2.18 x 3.01 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborPaintRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborTimberBleached`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborTimberBleached_Reed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborWeed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_Tanned`: BC, N, ORM at 512 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Fresh`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
