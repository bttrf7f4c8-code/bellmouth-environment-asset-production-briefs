# Validation: Batch_055

74 assets re-imported in Blender 5.2.6 LTS: **63 pass, 11 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1721_FloorPanel_PoleFoot_2m | PASS | 7454 | 3 | 2.00 x 2.00 x 1.50 |  |
| ORRA-1721_FloorPanel_PoleExtension | PASS | 1744 | 1 | 0.44 x 0.44 x 1.50 |  |
| ORRA-1721_FloorPanel_PoleStone | PASS | 3116 | 2 | 1.04 x 1.00 x 0.72 |  |
| ORRA-1722_FoundationTile_HillVault_4m | PASS | 45264 | 9 | 4.05 x 4.05 x 2.51 |  |
| ORRA-1723_FoundationRamp_Trestle_4m | PASS | 13986 | 7 | 1.98 x 4.07 x 2.35 |  |
| ORRA-1724_HalfWall_SlopeBase_2m | PASS | 11491 | 2 | 2.01 x 0.35 x 2.46 |  |
| ORRA-1725_FullWall_HillSide_2m | WARN | 17580 | 2 | 2.01 x 0.37 x 3.62 | WARN `seam_x`: 2 of 570 open seam vertices are more than 1 mm from the opposite edge (worst 4.8 mm) |
| ORRA-1726_StoneWall_Battered_2m | PASS | 22552 | 2 | 2.01 x 0.83 x 4.80 |  |
| ORRA-1726_StoneWall_BatteredPier | PASS | 3588 | 2 | 0.91 x 0.91 x 4.80 |  |
| ORRA-1727_WindowWall_HighBand_2m | PASS | 14654 | 2 | 2.01 x 0.50 x 3.62 |  |
| ORRA-1728_DoorwayWall_HillSteps_2m | PASS | 12794 | 7 | 2.00 x 1.78 x 4.00 |  |
| ORRA-1728_DoorwayWall_HillLeaf | PASS | 3148 | 1 | 1.10 x 0.12 x 2.21 |  |
| ORRA-1729_GablePanel_RaisedHeel_2m | PASS | 2334 | 1 | 2.00 x 0.17 x 3.00 |  |
| ORRA-1730_AngledCorner_Bastion | PASS | 20430 | 2 | 2.58 x 2.58 x 4.80 |  |
| ORRA-1731_EaveExtension_LogGutter_2m | PASS | 3162 | 2 | 2.10 x 1.07 x 1.15 |  |
| ORRA-1731_RoofPanel_StepCheek | PASS | 852 | 1 | 0.08 x 2.52 x 2.36 |  |
| ORRA-1732_RidgeJoint_StepEnd_2m | PASS | 1992 | 2 | 2.14 x 0.92 x 1.07 |  |
| ORRA-1733_StairModule_Terrace_2m | PASS | 15924 | 3 | 2.00 x 2.04 x 1.05 |  |
| ORRA-1734_BalconyModule_HillBridge_2m | WARN | 6880 | 3 | 1.96 x 2.00 x 1.43 | WARN `pivot`: origin is 0.020 m outside the bounds |
| ORRA-1734_BalconyModule_HillAbutment | PASS | 4548 | 2 | 2.77 x 0.80 x 1.46 |  |
| ORRA-1735_FenceSection_RakedRails_2m | PASS | 858 | 1 | 2.14 x 0.14 x 1.90 |  |
| ORRA-1735_FenceSection_RakedEndPost | PASS | 404 | 1 | 0.16 x 0.88 x 1.90 |  |
| ORRA-1736_PerimeterWall_Stepped_2m | PASS | 13368 | 2 | 2.01 x 0.54 x 2.17 |  |
| ORRA-1737_SettlementGate_HoopOnSteps_4m | PASS | 12792 | 15 | 4.01 x 1.37 x 4.57 |  |
| ORRA-1738_WorkspaceBay_StiltDeck_4m | PASS | 32162 | 18 | 4.46 x 3.84 x 5.08 |  |
| ORRA-1739_LeanToStore_TwoTier_2m | PASS | 11256 | 9 | 2.01 x 1.86 x 4.62 |  |
| ORRA-1739_LeanToStore_TierLeaf | PASS | 2228 | 1 | 0.85 x 0.06 x 1.79 |  |
| ORRA-1740_LookoutDeck_HillCantilever | PASS | 14912 | 10 | 2.21 x 3.28 x 5.28 |  |
| ORRA-2221_FloorPanel_SpacedDeck_2m | PASS | 12562 | 1 | 1.99 x 1.98 x 0.19 |  |
| ORRA-2222_FoundationTile_SeaPlinth_4m | PASS | 75952 | 1 | 4.11 x 4.11 x 1.01 |  |
| ORRA-2223_FoundationRamp_BoatSkids_2m | PASS | 22344 | 3 | 2.08 x 2.01 x 0.70 |  |
| ORRA-2223_FoundationRamp_SkidRoller | WARN | 576 | 1 | 1.60 x 0.10 x 0.10 | WARN `pivot`: origin is 0.030 m outside the bounds |
| ORRA-2224_HalfWall_BoatPlank_2m | PASS | 5922 | 2 | 2.00 x 0.24 x 1.50 |  |
| ORRA-2225_FullWall_SilverShingle_2m | PASS | 5470 | 1 | 2.00 x 0.21 x 3.00 |  |
| ORRA-2226_StoneWall_SeaCobble_2m | PASS | 45600 | 1 | 2.00 x 0.30 x 3.00 |  |
| ORRA-2226_StoneWall_SeaCobblePier | PASS | 6876 | 1 | 0.35 x 0.35 x 2.99 |  |
| ORRA-2227_WindowWall_StormShutter_2m | PASS | 9108 | 4 | 2.00 x 0.27 x 3.00 |  |
| ORRA-2227_WindowWall_StormFlap | PASS | 2526 | 1 | 1.15 x 0.09 x 1.38 |  |
| ORRA-2228_DoorwayWall_FloodBoard_2m | PASS | 5452 | 4 | 2.00 x 0.57 x 3.30 |  |
| ORRA-2228_DoorwayWall_FloodBoards | WARN | 1288 | 1 | 1.18 x 0.09 x 0.87 | WARN `pivot`: origin is 0.016 m outside the bounds |
| ORRA-2229_GablePanel_LouvreEye_2m | PASS | 3442 | 1 | 2.12 x 0.19 x 1.63 |  |
| ORRA-2230_AngledCorner_WindFacets | PASS | 10088 | 8 | 2.16 x 2.16 x 3.00 |  |
| ORRA-2230_AngledCorner_WindFloor | PASS | 1254 | 1 | 2.00 x 2.00 x 0.19 |  |
| ORRA-2231_EaveExtension_StoneWeights_2m | PASS | 8190 | 6 | 2.10 x 0.99 x 1.11 |  |
| ORRA-2232_RidgeJoint_RopeNet_2m | PASS | 7574 | 1 | 2.00 x 1.14 x 0.54 |  |
| ORRA-2233_StairModule_RopeRail | PASS | 6996 | 10 | 1.10 x 2.03 x 2.53 |  |
| ORRA-2234_BalconyModule_NetLoft_2m | WARN | 22322 | 6 | 2.04 x 1.68 x 3.68 | WARN `texel_density`: M_BM_RopeFibre: 4.28x the density its 0.125 m tile implies |
| ORRA-2235_FenceSection_SandFence_2m | WARN | 12964 | 2 | 2.01 x 2.10 x 1.85 | WARN `texel_density`: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies |
| ORRA-2236_PerimeterWall_SeaWall_2m | PASS | 28172 | 2 | 2.01 x 0.82 x 2.32 |  |
| ORRA-2237_SettlementGate_ShipRibs_4m | PASS | 8292 | 19 | 4.30 x 1.38 x 4.61 |  |
| ORRA-2238_WorkspaceBay_SailRoof_4m | WARN | 37968 | 10 | 4.45 x 4.03 x 3.81 | WARN `texel_density`: M_BM_RopeFibre: 2.05x the density its 0.125 m tile implies |
| ORRA-2239_LeanToStore_HalfBoat_2m | WARN | 14402 | 5 | 1.60 x 0.80 x 2.76 | WARN `pivot`: origin is 0.200 m outside the bounds |
| ORRA-2240_LookoutDeck_MastTop | PASS | 19242 | 12 | 3.47 x 3.29 x 6.05 |  |
| ORRA-2721_FloorPanel_Patched_2m | PASS | 10414 | 1 | 2.00 x 2.00 x 0.20 |  |
| ORRA-2722_FoundationTile_Underpinned_4m | PASS | 27194 | 1 | 4.01 x 4.04 x 1.01 |  |
| ORRA-2723_FoundationRamp_IronTracks_2m | WARN | 9944 | 3 | 1.97 x 2.01 x 0.73 | WARN `pivot`: origin is 0.013 m outside the bounds |
| ORRA-2724_HalfWall_OldDoors_2m | PASS | 4202 | 1 | 2.00 x 0.24 x 1.50 |  |
| ORRA-2725_FullWall_ScarfedFeet_2m | PASS | 11914 | 1 | 2.00 x 0.22 x 3.00 |  |
| ORRA-2726_StoneWall_BrickRepair_2m | PASS | 27652 | 1 | 2.01 x 0.45 x 3.00 |  |
| ORRA-2727_WindowWall_TwoSashes_2m | PASS | 7100 | 9 | 2.00 x 0.19 x 3.00 |  |
| ORRA-2728_DoorwayWall_ClosedCartDoor_2m | PASS | 8514 | 4 | 2.01 x 0.37 x 3.16 |  |
| ORRA-2728_DoorwayWall_PatchedLeaf | PASS | 3148 | 1 | 1.10 x 0.10 x 2.21 |  |
| ORRA-2729_GablePanel_StrappedRafter_2m | WARN | 2439 | 1 | 2.03 x 0.26 x 1.57 | WARN `pivot`: origin is 0.039 m outside the bounds |
| ORRA-2730_AngledCorner_GuardStone | PASS | 18700 | 2 | 2.23 x 2.23 x 3.36 |  |
| ORRA-2731_EaveExtension_SplicedTails_2m | PASS | 5332 | 2 | 2.10 x 1.18 x 1.11 |  |
| ORRA-2732_RidgeJoint_CopperWrap_2m | PASS | 7478 | 1 | 2.00 x 0.70 x 0.55 |  |
| ORRA-2733_StairModule_NewNosings | PASS | 3407 | 1 | 1.03 x 2.03 x 1.80 |  |
| ORRA-2734_BalconyModule_IronBrackets_2m | PASS | 8748 | 4 | 2.00 x 1.67 x 2.15 |  |
| ORRA-2735_FenceSection_Mended_2m | WARN | 16100 | 1 | 2.18 x 0.25 x 2.16 | WARN `texel_density`: M_BM_RopeFibre: 3.14x the density its 0.125 m tile implies |
| ORRA-2736_PerimeterWall_Rebuilt_2m | PASS | 14188 | 1 | 2.01 x 0.47 x 1.82 |  |
| ORRA-2737_SettlementGate_StonePier_4m | PASS | 17409 | 5 | 4.91 x 2.07 x 4.30 |  |
| ORRA-2738_WorkspaceBay_PatchedRoof_4m | PASS | 30114 | 8 | 4.13 x 3.90 x 4.05 |  |
| ORRA-2739_LeanToStore_OldSashes_2m | PASS | 14581 | 7 | 2.00 x 1.84 x 3.02 |  |
| ORRA-2740_LookoutDeck_SplicedLegs | PASS | 15202 | 10 | 2.20 x 2.20 x 4.50 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrickFace_Replaced`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe_SheetBrown`: BC, N, ORM at 512 px
- PASS `textures:M_BM_GravelCompacted_ShellGrit`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborPaintRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborTimberBleached`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborWeed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Tarred`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
