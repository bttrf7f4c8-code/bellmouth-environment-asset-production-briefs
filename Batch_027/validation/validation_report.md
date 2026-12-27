# Validation: Batch_027

49 assets re-imported in Blender 5.2.6 LTS: **33 pass, 16 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0601_LaneCobble_CentreGutter | PASS | 13488 | 3 | 2.00 x 1.60 x 0.22 |  |
| ORRA-0603_SteppingStones_LaneCrossing | PASS | 15788 | 4 | 2.00 x 2.40 x 0.35 |  |
| ORRA-0604_GravelWalk_BoardEdge | PASS | 14269 | 1 | 2.04 x 1.63 x 0.41 |  |
| ORRA-0605_GrassPath_TroddenLine | WARN | 12803 | 1 | 2.12 x 1.94 x 0.32 | WARN `texel_density`: M_BM_BarkFissured: 4.74x the density its 1.0 m tile implies |
| ORRA-0606_GardenSteps_SingleSlabs | WARN | 46538 | 1 | 2.61 x 1.76 x 1.72 | WARN `texel_density`: M_BM_BarkFissured: 2.63x the density its 1.0 m tile implies |
| ORRA-0607_EdgeStones_CurveR1 | PASS | 1300 | 3 | 0.73 x 0.35 x 0.34 |  |
| ORRA-0607_EdgeStones_Straight1m | PASS | 1660 | 3 | 0.99 x 0.07 x 0.35 |  |
| ORRA-0608_CornerCurb_GuardStone | PASS | 2200 | 3 | 1.20 x 1.19 x 0.87 |  |
| ORRA-0609_CurbCut_GroovedSlab | PASS | 6624 | 3 | 1.60 x 0.79 x 0.31 |  |
| ORRA-0611_DrainGrate_StoneRosette | PASS | 4360 | 1 | 0.45 x 0.45 x 0.32 |  |
| ORRA-0612_Culvert_SlabCrossing | WARN | 30850 | 4 | 2.09 x 2.84 x 1.07 | WARN `texel_density`: M_BM_BarkFissured: 2.77x the density its 1.0 m tile implies |
| ORRA-0613_DryWall_LeaningCoping | WARN | 23660 | 1 | 2.00 x 0.48 x 1.05 | WARN `seam_x`: 7 of 650 capped seam vertices are more than 1 mm from the opposite edge (worst 43.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-0614_TerraceWall_FlyingSteps | WARN | 32752 | 2 | 3.06 x 1.23 x 2.09 | WARN `texel_density`: M_BM_BarkFissured: 3.23x the density its 1.0 m tile implies |
| ORRA-0615_PlankWalk_OneRail | WARN | 4614 | 2 | 2.00 x 0.95 x 1.85 | WARN `texel_density`: M_BM_RopeFibre: 2.74x the density its 0.125 m tile implies |
| ORRA-0616_ClapperBridge_ThreeSlabs | PASS | 18084 | 5 | 5.99 x 1.81 x 1.51 |  |
| ORRA-0617_WireBridge_Span10m | WARN | 17444 | 25 | 14.08 x 1.78 x 2.40 | WARN `uv_area`: 132 of 17444 triangles (0.76%) have no UV area |
| ORRA-0618_CoveredWalk_Entrance | PASS | 23104 | 9 | 2.16 x 2.92 x 3.51 |  |
| ORRA-0618_CoveredWalk_Bay2m | WARN | 19180 | 6 | 2.00 x 2.76 x 3.38 | WARN `seam_x`: 21 of 21 capped seam vertices are more than 1 mm from the opposite edge (worst 1380.5 mm): ends are closed, so a visible step, not a hole |
| ORRA-0619_PathHairpin_LogSteps | WARN | 25031 | 15 | 3.03 x 3.82 x 2.11 | WARN `texel_density`: M_BM_BarkFissured: 2.64x the density its 1.0 m tile implies |
| ORRA-0620_LaneStair_SeatNiche | WARN | 51228 | 10 | 4.17 x 1.94 x 2.50 | WARN `texel_density`: M_BM_BarkFissured: 3.57x the density its 1.0 m tile implies |
| ORRA-1102_FlagRoad_CartTracks | PASS | 31034 | 1 | 4.00 x 4.00 x 0.24 |  |
| ORRA-1103_TramCrossing_FlaggedWalk | PASS | 32784 | 1 | 4.00 x 4.00 x 0.18 |  |
| ORRA-1104_GravelRoad_GrassCentre | WARN | 41446 | 2 | 4.09 x 4.57 x 0.63 | WARN `seam_x`: 1 of 169 open seam vertices are more than 1 mm from the opposite edge (worst 2.8 mm); all 9 capped seam vertices lie within 1 mm of the opposite edge |
| ORRA-1105_EarthTrack_LogGutters | PASS | 21018 | 1 | 4.15 x 3.19 x 0.57 |  |
| ORRA-1106_SteppedStreet_CartRamps | PASS | 50277 | 3 | 3.88 x 3.66 x 1.25 |  |
| ORRA-1107_HeavyKerb_CurveR6 | PASS | 2308 | 4 | 2.41 x 0.76 x 0.36 |  |
| ORRA-1107_HeavyKerb_Straight2m | PASS | 1888 | 4 | 2.00 x 0.31 x 0.36 |  |
| ORRA-1108_CornerKerb_ThreeBollards | PASS | 15168 | 9 | 2.31 x 2.31 x 1.21 |  |
| ORRA-1109_CurbCut_CartEntry | PASS | 20022 | 7 | 4.40 x 1.26 x 0.94 |  |
| ORRA-1110_DeepChannel_StoneCovers | WARN | 12378 | 4 | 2.00 x 0.81 x 0.68 | WARN `seam_x`: all 86 open seam vertices lie within 1 mm of the opposite edge; 11 of 389 capped seam vertices are more than 1 mm from the opposite edge (worst 101.9 mm): ends are closed, so a visible step, not a hole |
| ORRA-1110_DeepChannel_Open | WARN | 9976 | 3 | 2.00 x 0.81 x 0.56 | WARN `seam_x`: all 84 open seam vertices lie within 1 mm of the opposite edge; 12 of 381 capped seam vertices are more than 1 mm from the opposite edge (worst 101.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-1111_DrainGrate_TwinFrame | PASS | 8584 | 1 | 1.64 x 0.94 x 0.62 |  |
| ORRA-1112_Culvert_TwinArch | PASS | 87482 | 9 | 8.40 x 4.13 x 3.25 |  |
| ORRA-1113_PromenadeWall_PierAndRails | PASS | 16392 | 3 | 3.10 x 0.60 x 1.50 |  |
| ORRA-1114_TerraceWall_BlindArch | PASS | 80721 | 7 | 4.03 x 1.24 x 4.77 |  |
| ORRA-1115_CargoBoardwalk_IronFrame | PASS | 21252 | 6 | 3.00 x 4.02 x 4.40 |  |
| ORRA-1116_StoneBridge_RiverSpan9m | PASS | 155590 | 13 | 9.00 x 5.31 x 6.85 |  |
| ORRA-1116_StoneBridge_RiverPier | PASS | 72158 | 8 | 3.00 x 7.86 x 6.85 |  |
| ORRA-1116_StoneBridge_FloodArch_RoundDoor | PASS | 165112 | 8 | 6.50 x 6.47 x 7.12 |  |
| ORRA-1116_StoneBridge_ClampedPipe | WARN | 7254 | 3 | 3.62 x 0.53 x 2.51 | WARN `pivot`: origin is 2.520 m outside the bounds |
| ORRA-1117_PipeBridge_Span_1of3 | PASS | 46700 | 4 | 8.03 x 3.89 x 5.82 |  |
| ORRA-1117_PipeBridge_Span_2of3 | PASS | 46772 | 4 | 8.02 x 3.80 x 2.60 |  |
| ORRA-1117_PipeBridge_Span_3of3 | PASS | 46772 | 4 | 8.03 x 3.90 x 5.82 |  |
| ORRA-1117_PipeBridge_Tower | PASS | 58334 | 6 | 1.74 x 5.07 x 6.88 |  |
| ORRA-1117_PipeBridge_Approach_Anchors | WARN | 56948 | 6 | 8.13 x 5.01 x 5.98 | WARN `normals`: 0 zero-length/non-finite, 1.46% of corners oppose their face |
| ORRA-1118_CoveredCartBridge_StoneGate | PASS | 104028 | 17 | 3.26 x 6.52 x 5.82 |  |
| ORRA-1118_CoveredCartBridge_LatticeBay3m | WARN | 35252 | 5 | 3.00 x 4.57 x 5.35 | WARN `seam_x`: all 112 open seam vertices lie within 1 mm of the opposite edge; 240 of 240 capped seam vertices are more than 1 mm from the opposite edge (worst 61.5 mm): ends are closed, so a visible step, not a hole |
| ORRA-1119_HairpinLanding_CartTurn | PASS | 67999 | 28 | 7.84 x 9.39 x 2.31 |  |
| ORRA-1120_StairLanding_LampPillars | PASS | 83384 | 17 | 5.55 x 5.24 x 3.45 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_MainPipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointCalm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RailIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SettCalm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
