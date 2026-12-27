# Validation: Batch_003

37 assets re-imported in Blender 5.2.6 LTS: **20 pass, 17 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0141_StreamBedStraight | PASS | 75521 | 3 | 4.00 x 3.00 x 0.63 |  |
| ORRA-0141_StreamBed_WaterSurface | WARN | 4604 | 0 | 4.00 x 2.25 x 0.01 | WARN `pivot`: origin is 0.176 m outside the bounds |
| ORRA-0142_RiverBend45 | PASS | 99675 | 15 | 5.30 x 4.32 x 0.71 |  |
| ORRA-0142_RiverBend45_WaterSurface | WARN | 5468 | 0 | 5.04 x 3.88 x 0.01 | WARN `pivot`: origin is 0.175 m outside the bounds |
| ORRA-0143_RockLinedDitch | PASS | 58886 | 3 | 4.00 x 2.12 x 1.00 |  |
| ORRA-0143_Ditch_WaterSurface | WARN | 2560 | 0 | 4.00 x 0.68 x 0.00 | WARN `pivot`: origin is 0.638 m outside the bounds |
| ORRA-0144_OrnamentalPondBasin | PASS | 85125 | 30 | 3.77 x 3.76 x 1.13 |  |
| ORRA-0144_Pond_WaterSurface | WARN | 4480 | 0 | 3.22 x 3.22 x 0.00 | WARN `pivot`: origin is 0.218 m outside the bounds |
| ORRA-0145_CisternPoolSurface | PASS | 7958 | 0 | 3.95 x 2.55 x 0.45 |  |
| ORRA-0145_CisternBasin | PASS | 130700 | 12 | 4.72 x 3.40 x 1.94 |  |
| ORRA-0146_HarborWaterEdge | PASS | 8192 | 0 | 8.00 x 8.00 x 0.15 |  |
| ORRA-0146_HarborWaterOpen | PASS | 8192 | 0 | 8.00 x 8.00 x 0.15 |  |
| ORRA-0147_TidalPoolRim | PASS | 66957 | 13 | 3.76 x 3.71 x 0.88 |  |
| ORRA-0147_TidalPool_WaterSurface | WARN | 8156 | 0 | 2.15 x 2.26 x 0.00 | WARN `pivot`: origin is 0.049 m outside the bounds |
| ORRA-0148_FoamEdgeDecalCard | WARN | 2560 | 0 | 4.00 x 1.32 x 0.10 | WARN `pivot`: origin is 0.187 m outside the bounds |
| ORRA-0149_WetShoreSand | PASS | 43369 | 3 | 4.00 x 4.00 x 0.56 |  |
| ORRA-0149_WetShoreSand_WaterSurface | WARN | 7308 | 0 | 4.00 x 1.90 x 0.02 | WARN `pivot`: origin is 0.291 m outside the bounds |
| ORRA-0150_FloodedPath | PASS | 46666 | 1 | 4.00 x 4.00 x 0.33 |  |
| ORRA-0150_FloodedPath_WaterSurface | WARN | 4920 | 0 | 4.00 x 2.39 x 0.00 | WARN `pivot`: origin is 0.044 m outside the bounds |
| ORRA-0151_PuddleRipplePlane | PASS | 9520 | 0 | 2.50 x 1.47 x 0.01 |  |
| ORRA-0152_RunoffChute | PASS | 43535 | 3 | 4.00 x 1.60 x 1.19 |  |
| ORRA-0152_RunoffChute_WaterSurface | WARN | 1320 | 0 | 4.00 x 0.64 x 0.80 | WARN `pivot`: origin is 0.070 m outside the bounds |
| ORRA-0153_SpringSurround | PASS | 82481 | 13 | 4.82 x 3.61 x 1.99 |  |
| ORRA-0153_SpringSurround_WaterSurface | PASS | 2268 | 0 | 2.40 x 2.80 x 0.56 |  |
| ORRA-0154_RiverFordStones | PASS | 76066 | 7 | 4.00 x 3.00 x 0.58 |  |
| ORRA-0154_RiverFord_WaterSurface | WARN | 6912 | 0 | 4.00 x 2.35 x 0.02 | WARN `pivot`: origin is 0.171 m outside the bounds |
| ORRA-0155_ReedMarshEdge | PASS | 57510 | 3 | 4.00 x 4.10 x 2.07 |  |
| ORRA-0155_ReedMarsh_WaterSurface | WARN | 8198 | 0 | 4.00 x 2.65 x 0.00 | WARN `pivot`: origin is 0.159 m outside the bounds |
| ORRA-0156_StreamGravelBed | WARN | 150806 | 1 | 4.00 x 4.00 x 0.28 | WARN `seam_y`: all 188 open seam vertices lie within 1 mm of the opposite edge; 10 of 1107 capped seam vertices are more than 1 mm from the opposite edge (worst 4.9 mm): ends are closed, so a visible step, not a hole |
| ORRA-0157_CanalEdge | PASS | 76525 | 4 | 4.00 x 2.40 x 1.93 |  |
| ORRA-0157_CanalEdge_WaterSurface | WARN | 4096 | 0 | 4.00 x 2.02 x 0.01 | WARN `pivot`: origin is 0.497 m outside the bounds |
| ORRA-0158_WaterfallSpill | WARN | 13076 | 0 | 4.20 x 4.20 x 3.57 | WARN `pivot`: origin is 0.177 m outside the bounds |
| ORRA-0158_CliffRock | PASS | 104093 | 4 | 4.20 x 5.20 x 4.51 |  |
| ORRA-0159_MillraceSection | PASS | 89160 | 11 | 4.00 x 1.68 x 2.67 |  |
| ORRA-0159_Millrace_WaterSurface | WARN | 2560 | 0 | 4.00 x 0.91 x 0.46 | WARN `pivot`: origin is 0.198 m outside the bounds |
| ORRA-0160_WeirCrest | WARN | 106008 | 6 | 4.00 x 4.80 x 1.33 | WARN `pivot`: origin is 0.272 m outside the bounds<br>WARN `loose_geometry`: 8 loose vertices, 0 loose edges |
| ORRA-0160_WeirCrest_WaterSurface | WARN | 9504 | 0 | 4.00 x 4.80 x 0.95 | WARN `pivot`: origin is 0.178 m outside the bounds |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoamEdge`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ReedBlade`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RiverPebbles`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RiverStone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ShoreRock`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SiltDark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WetSand`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
