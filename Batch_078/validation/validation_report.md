# Validation: Batch_078

28 assets re-imported in Blender 5.2.6 LTS: **18 pass, 10 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1121_Gorge_Wall16m_Buttress | PASS | 247778 | 18 | 16.00 x 9.67 x 17.98 |  |
| ORRA-1121_Gorge_Wall16m_Pillar | PASS | 256080 | 18 | 16.00 x 10.34 x 17.98 |  |
| ORRA-1121_Gorge_Wall16m_Cleft | PASS | 263852 | 18 | 16.00 x 9.56 x 17.98 |  |
| ORRA-1121_Gorge_WallBend45_Inner | PASS | 107206 | 9 | 6.75 x 8.84 x 17.98 |  |
| ORRA-1121_Gorge_WallBend45_Outer | PASS | 234844 | 18 | 19.09 x 13.95 x 17.98 |  |
| ORRA-1121_Gorge_WallEnd_Right | PASS | 163472 | 12 | 12.42 x 9.00 x 17.98 |  |
| ORRA-1121_Gorge_WallEnd_Left | PASS | 159596 | 12 | 12.68 x 8.77 x 17.98 |  |
| ORRA-1141_Gorge_Rapids8m_Run | PASS | 77165 | 61 | 8.00 x 10.31 x 1.91 |  |
| ORRA-1141_Gorge_Rapids8m_Run_Water | WARN | 33112 | 0 | 8.00 x 8.38 x 0.60 | WARN `pivot`: origin is 0.230 m outside the bounds |
| ORRA-1141_Gorge_Rapids8m_BlockBar | PASS | 78227 | 61 | 8.00 x 10.19 x 2.72 |  |
| ORRA-1141_Gorge_Rapids8m_BlockBar_Water | WARN | 32670 | 0 | 8.00 x 8.56 x 0.97 | WARN `pivot`: origin is 0.217 m outside the bounds |
| ORRA-1130_Gorge_Hillside16m_Meadow | WARN | 200090 | 28 | 16.00 x 24.20 x 10.37 | WARN `pivot`: origin is 12.200 m outside the bounds |
| ORRA-1130_Gorge_Hillside16m_Outcrops | WARN | 201188 | 28 | 16.00 x 24.20 x 11.28 | WARN `pivot`: origin is 12.200 m outside the bounds |
| ORRA-1130_Gorge_HillsideBend45_Outer | WARN | 271097 | 42 | 36.06 x 32.05 x 11.01 | WARN `pivot`: origin is 12.200 m outside the bounds |
| ORRA-1130_Gorge_HillsideSpur_Right | WARN | 167500 | 23 | 16.50 x 24.20 x 11.00 | WARN `pivot`: origin is 12.200 m outside the bounds |
| ORRA-1130_Gorge_HillsideSpur_Left | WARN | 164281 | 23 | 16.50 x 24.20 x 10.19 | WARN `pivot`: origin is 12.200 m outside the bounds |
| ORRA-1123_Gorge_FallenBlock_Single | PASS | 35576 | 1 | 4.83 x 4.00 x 3.27 |  |
| ORRA-1123_Gorge_FallenBlock_Split | PASS | 61176 | 3 | 5.00 x 4.95 x 3.19 |  |
| ORRA-1123_Gorge_FallenBlocks_Heap | PASS | 99882 | 6 | 7.70 x 6.34 x 3.85 |  |
| ORRA-1125_Gorge_ScreeFan9m | WARN | 171713 | 9 | 10.31 x 5.81 x 3.91 | WARN `degenerate_triangles`: 14 of 171713 triangles have (near) zero area |
| ORRA-1117_Gorge_BridgeLanding | WARN | 86580 | 1 | 3.41 x 2.62 x 1.62 | WARN `pivot`: origin is 21.400 m outside the bounds |
| ORRA-1117_Gorge_BridgeLanding_FarBank | WARN | 85644 | 1 | 3.41 x 2.62 x 1.62 | WARN `pivot`: origin is 21.398 m outside the bounds |
| ORRA-1247_Gorge_MainPipe_Straight8m | PASS | 19016 | 4 | 8.00 x 1.04 x 1.04 |  |
| ORRA-1247_Gorge_MainPipe_IronStand | PASS | 7928 | 5 | 0.46 x 1.78 x 1.66 |  |
| ORRA-1248_Gorge_MainPipe_Curve11_R41 | PASS | 8080 | 6 | 8.17 x 1.82 x 1.04 |  |
| ORRA-1248_Gorge_MainPipe_Bend45 | PASS | 13232 | 4 | 4.58 x 2.63 x 1.04 |  |
| ORRA-1248_Gorge_MainPipe_ThrustBlock | PASS | 38312 | 2 | 2.25 x 1.80 x 1.73 |  |
| ORRA-1249_Gorge_MainPipe_AirValve | PASS | 8136 | 5 | 0.44 x 0.97 x 1.57 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GrassSoil`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GrassSoil_Dry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_MainPipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Sun`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RiverPebbles`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RiverStone`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
