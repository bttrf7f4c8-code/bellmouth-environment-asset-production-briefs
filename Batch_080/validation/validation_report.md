# Validation: Batch_080

41 assets re-imported in Blender 5.2.6 LTS: **39 pass, 2 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0421_Gull_Standing | PASS | 39556 | 1 | 0.54 x 0.16 x 0.35 |  |
| ORRA-0421_Gull_Resting | PASS | 33412 | 1 | 0.50 x 0.16 x 0.20 |  |
| ORRA-0421_Gull_Gliding | PASS | 61488 | 1 | 0.55 x 1.41 x 0.18 |  |
| ORRA-1260_PumpHall_WeirFullFlow | WARN | 22336 | 0 | 3.73 x 1.52 x 0.67 | WARN `pivot`: origin is 0.135 m outside the bounds |
| ORRA-1241_WashFountain_TapStream | PASS | 2476 | 0 | 0.34 x 0.34 x 0.31 |  |
| ORRA-0241_WallSpout_Stream72cm | PASS | 3800 | 0 | 0.60 x 0.67 x 0.78 |  |
| ORRA-1124_ShoreRocks_Group_Surf | PASS | 16322 | 0 | 10.41 x 6.58 x 0.48 |  |
| ORRA-1137_ShoreRocks_Skerry_Surf | PASS | 21046 | 0 | 14.43 x 5.61 x 0.53 |  |
| ORRA-0215_GardenGate_BracedLeaf_Green | PASS | 14164 | 1 | 1.14 x 0.11 x 1.78 |  |
| ORRA-0215_GardenGate_PostPair_Green | PASS | 4848 | 3 | 1.47 x 0.31 x 2.39 |  |
| ORRA-0102_FlagPath_CurveR4_22 | PASS | 12532 | 2 | 1.91 x 2.23 x 0.11 |  |
| ORRA-0231_RoofPanel_ClayTile_2m | PASS | 4112 | 1 | 2.04 x 2.13 x 1.65 |  |
| ORRA-0231_EaveExtension_ClayTile_2m | PASS | 3198 | 1 | 2.03 x 0.93 x 1.11 |  |
| ORRA-1231_EaveExtension_ClayTileVeranda_4m | PASS | 10716 | 4 | 4.03 x 1.50 x 1.73 |  |
| ORRA-0231_RoofVerge_ClayTile_Left | PASS | 1934 | 1 | 0.54 x 2.15 x 1.68 |  |
| ORRA-0231_RoofVerge_ClayTile_LeftEave | PASS | 764 | 1 | 0.53 x 0.65 x 0.55 |  |
| ORRA-0231_RoofVerge_ClayTile_Right | PASS | 1934 | 1 | 0.54 x 2.15 x 1.68 |  |
| ORRA-0231_RoofVerge_ClayTile_RightEave | PASS | 836 | 1 | 0.54 x 0.65 x 0.55 |  |
| ORRA-0232_RidgeJoint_ClayTile_2m | PASS | 3162 | 1 | 2.03 x 0.31 x 0.56 |  |
| ORRA-0232_RidgeJoint_ClayTile_End | PASS | 645 | 1 | 0.37 x 0.70 x 0.95 |  |
| ORRA-1162_FarTrees_LeafyGroup | PASS | 76001 | 9 | 23.74 x 22.36 x 13.16 |  |
| ORRA-1162_FarTrees_LeafySlope60m | PASS | 105065 | 0 | 68.38 x 29.64 x 21.18 |  |
| ORRA-1412_Runway_SlabTarredJoints | PASS | 3559 | 1 | 4.98 x 4.98 x 0.23 |  |
| ORRA-1412_Runway_SlabPatched | PASS | 2185 | 1 | 4.98 x 4.98 x 0.23 |  |
| ORRA-1117_PipeBridge_Long_ValveLodge | WARN | 66400 | 4 | 3.11 x 2.96 x 6.37 | WARN `degenerate_triangles`: 16 of 66400 triangles have (near) zero area |
| ORRA-0311_SeatCushion_MadderRed | PASS | 5546 | 1 | 0.46 x 0.44 x 0.14 |  |
| ORRA-0311_SeatPad_MadderRed | PASS | 15724 | 2 | 1.25 x 0.47 x 0.45 |  |
| ORRA-0293_GlazedBowl_Quinces | PASS | 14718 | 2 | 0.34 x 0.34 x 0.21 |  |
| ORRA-0300_ZincPail_WashCloth | PASS | 4026 | 1 | 0.33 x 0.35 x 0.29 |  |
| ORRA-0300_StoneBlock_LinenCloth | PASS | 34940 | 1 | 1.42 x 0.80 x 0.64 |  |
| ORRA-0225_BrickWall_2m | PASS | 542 | 1 | 2.00 x 0.23 x 3.00 |  |
| ORRA-0227_BrickWindowWall_2m | PASS | 1296 | 1 | 2.00 x 0.28 x 3.00 |  |
| ORRA-0225_BrickWall_PlasterRemains_2m | PASS | 17206 | 1 | 2.00 x 0.23 x 3.00 |  |
| ORRA-0227_BrickWindowWall_PlasterRemains_2m | PASS | 13429 | 1 | 2.00 x 0.28 x 3.00 |  |
| ORRA-0225_BrickWall_CornerQuoins | PASS | 1188 | 1 | 0.52 x 0.52 x 3.00 |  |
| ORRA-0228_BrickDoorwayWall_2m | PASS | 1228 | 3 | 2.00 x 0.25 x 3.09 |  |
| ORRA-0229_BrickGable_LeftHalf_2m | PASS | 90 | 1 | 2.00 x 0.20 x 1.49 |  |
| ORRA-0229_BrickGable_RightHalf_2m | PASS | 90 | 1 | 2.00 x 0.20 x 1.49 |  |
| ORRA-0229_GablePanel_RightHalf_2m | PASS | 1250 | 1 | 2.07 x 0.19 x 1.58 |  |
| ORRA-0194_Lavender_MoundFullBloom | PASS | 51216 | 0 | 1.38 x 1.38 x 0.77 |  |
| ORRA-1702_LavenderHedge_FullBloom2m | PASS | 138028 | 0 | 2.87 x 1.38 x 0.80 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Eyes`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas_LavenderBlue`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCream_GlazeSage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_MainPipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_QuinceSkin`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RunwayConcrete`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RunwayConcrete_Fresh`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RunwayConcrete_Tar`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinGullGliding`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinGullResting`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinGullStanding`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WashLinen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WashLinen_Madder`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WashLinen_MadderCord`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ZincSheet`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
