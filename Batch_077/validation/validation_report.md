# Validation: Batch_077

38 assets re-imported in Blender 5.2.6 LTS: **22 pass, 16 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1406_Trawler14m_GreenHull | PASS | 180446 | 59 | 15.02 x 4.80 x 10.38 |  |
| ORRA-1406_Trawler14m_WheelhouseDoor | PASS | 4540 | 1 | 0.96 x 0.10 x 1.98 |  |
| ORRA-1406_Trawler14m_HatchCover | PASS | 9112 | 1 | 1.00 x 1.19 x 0.17 |  |
| ORRA-1406_Trawler14m_GateBoards | WARN | 3280 | 1 | 0.71 x 0.12 x 0.57 | WARN `texel_density`: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies |
| ORRA-1406_Trawler14m_TrawlBoard | PASS | 13848 | 1 | 1.49 x 0.42 x 1.77 |  |
| ORRA-0091_TrawlNet_HeapWithFloats | WARN | 93298 | 1 | 2.22 x 1.89 x 0.50 | WARN `texel_density`: M_BM_RopeFibre: 3.3x the density its 0.125 m tile implies |
| ORRA-1406_Searchlight_Swivel | PASS | 1548 | 2 | 0.16 x 0.37 x 0.35 |  |
| ORRA-1406_Searchlight_Head | PASS | 3756 | 1 | 0.33 x 0.43 x 0.38 |  |
| ORRA-0862_FishCreel_LiddedHip | PASS | 50044 | 1 | 0.59 x 0.41 x 0.33 |  |
| ORRA-0862_EelBasket_TwoThroats | WARN | 48620 | 2 | 1.52 x 0.65 x 0.41 | WARN `texel_density`: M_BM_RopeFibre: 3.05x the density its 0.125 m tile implies |
| ORRA-0862_CrabPot_WickerDome | WARN | 35984 | 1 | 0.71 x 0.83 x 0.36 | WARN `texel_density`: M_BM_RopeFibre: 2.81x the density its 0.125 m tile implies |
| ORRA-0909_BoatFender_CorkInNet | WARN | 14062 | 1 | 0.33 x 0.33 x 1.16 | WARN `texel_density`: M_BM_RopeFibre: 2.81x the density its 0.125 m tile implies |
| ORRA-0909_BoatFender_ServedRope | WARN | 20664 | 1 | 0.20 x 0.20 x 1.42 | WARN `texel_density`: M_BM_RopeFibre: 2.14x the density its 0.125 m tile implies |
| ORRA-0585_QuayFender_RopeRoll2m | WARN | 50196 | 1 | 2.12 x 0.43 x 1.03 | WARN `pivot`: origin is 0.050 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 0.491x the density its 0.125 m tile implies |
| ORRA-0909_PuntPole_ForkedShoe | WARN | 4058 | 1 | 0.08 x 0.07 x 4.30 | WARN `texel_density`: M_BM_RopeFibre: 3.49x the density its 0.125 m tile implies |
| ORRA-0281_BoilerRange_CopperTank | WARN | 65478 | 4 | 1.58 x 0.83 x 2.64 | WARN `duplicate_faces`: 1 triangles duplicate another one in the same place |
| ORRA-0281_BoilerRange_FireDoor | PASS | 3868 | 1 | 0.39 x 0.07 x 0.28 |  |
| ORRA-0281_BoilerRange_OvenDoor | PASS | 7864 | 1 | 0.55 x 0.08 x 0.49 |  |
| ORRA-0543_BalconyDoor_Frame2m | PASS | 10156 | 4 | 2.00 x 0.21 x 2.56 |  |
| ORRA-0543_BalconyDoor_LeafLeft | PASS | 8840 | 1 | 0.97 x 0.17 x 2.04 |  |
| ORRA-0543_BalconyDoor_LeafRight | PASS | 8388 | 1 | 0.94 x 0.08 x 2.04 |  |
| ORRA-0228_DoorwayWall_WideOpening_4m | PASS | 21508 | 3 | 4.00 x 0.19 x 3.00 |  |
| ORRA-0247_WallPipe_Straight1m | WARN | 1696 | 1 | 1.00 x 0.07 x 0.07 | WARN `pivot`: origin is 0.039 m outside the bounds |
| ORRA-0247_WallPipe_Straight25cm | WARN | 844 | 1 | 0.25 x 0.07 x 0.07 | WARN `pivot`: origin is 0.040 m outside the bounds |
| ORRA-0248_WallPipe_Elbow90 | WARN | 1372 | 2 | 0.16 x 0.07 x 0.20 | WARN `pivot`: origin is 0.039 m outside the bounds |
| ORRA-0248_WallPipe_Tee | WARN | 1704 | 2 | 0.26 x 0.07 x 0.17 | WARN `pivot`: origin is 0.039 m outside the bounds |
| ORRA-0248_WallPipe_IntoWall | PASS | 1264 | 1 | 0.16 x 0.11 x 0.12 |  |
| ORRA-0249_WallPipe_ValveHandWheel | WARN | 3750 | 3 | 0.30 x 0.22 x 0.17 | WARN `pivot`: origin is 0.031 m outside the bounds |
| ORRA-0247_WallPipe_Clip | PASS | 836 | 1 | 0.04 x 0.11 x 0.15 |  |
| ORRA-0756_BulkheadLamp_RoundCage | PASS | 5312 | 1 | 0.28 x 0.17 x 0.55 |  |
| ORRA-0165_Cypress_SlimColumn | PASS | 189321 | 3 | 1.95 x 1.91 x 10.17 |  |
| ORRA-0165_Cypress_OldTwinTop | PASS | 177532 | 5 | 2.22 x 2.05 x 7.51 |  |
| ORRA-0175_PlaneBough_TopEdge | WARN | 23391 | 3 | 4.13 x 2.02 x 1.24 | WARN `degenerate_triangles`: 5 of 23391 triangles have (near) zero area<br>WARN `normals`: 0 zero-length/non-finite, 5.33% of corners oppose their face |
| ORRA-0197_Wisteria_TrunkFoot | WARN | 16928 | 1 | 1.15 x 0.87 x 2.79 | WARN `texel_density`: M_BM_RopeFibre: 3.89x the density its 0.125 m tile implies |
| ORRA-0197_Wisteria_Run2m | PASS | 72528 | 1 | 2.45 x 0.49 x 1.15 |  |
| ORRA-0197_Wisteria_OuterCorner | PASS | 56467 | 2 | 1.41 x 1.32 x 0.97 |  |
| ORRA-0197_Wisteria_HangingFlowers | PASS | 48717 | 0 | 0.99 x 0.61 x 0.89 |  |
| ORRA-0197_Wisteria_PergolaTop_2m | PASS | 121710 | 0 | 2.24 x 3.11 x 0.90 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale_Cork`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas_WisteriaLilac`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkFig`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
