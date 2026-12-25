# Validation: Batch_002

25 assets re-imported in Blender 5.2.6 LTS: **23 pass, 2 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0121_SandstoneCliff | PASS | 157216 | 16 | 8.00 x 4.11 x 6.46 |  |
| ORRA-0122_BasaltOutcrop | PASS | 52240 | 8 | 6.13 x 4.75 x 3.36 |  |
| ORRA-0123_LimestoneBoulder | PASS | 35392 | 1 | 1.80 x 1.38 x 1.27 |  |
| ORRA-0124_AngularRockCluster | PASS | 14884 | 5 | 1.76 x 1.45 x 0.59 |  |
| ORRA-0124_AngularRock_A | PASS | 4300 | 1 | 0.51 x 0.61 x 0.46 |  |
| ORRA-0124_AngularRock_B | PASS | 2352 | 1 | 0.39 x 0.47 x 0.37 |  |
| ORRA-0124_AngularRock_C | PASS | 1920 | 1 | 0.48 x 0.39 x 0.16 |  |
| ORRA-0125_TalusSlope | PASS | 83328 | 5 | 7.58 x 5.04 x 3.24 |  |
| ORRA-0125_TalusBlock_A | PASS | 4830 | 1 | 1.48 x 1.50 x 1.00 |  |
| ORRA-0125_TalusBlock_B | PASS | 3490 | 1 | 1.28 x 1.50 x 0.45 |  |
| ORRA-0126_RiverbankBluff | PASS | 107486 | 9 | 6.00 x 4.00 x 2.84 |  |
| ORRA-0127_OverhangingLedge | PASS | 167334 | 3 | 5.93 x 5.12 x 3.91 |  |
| ORRA-0128_CliffCaveMouth | PASS | 213881 | 19 | 8.00 x 6.65 x 6.46 |  |
| ORRA-0129_RockShelter | PASS | 158088 | 7 | 7.92 x 5.28 x 3.96 |  |
| ORRA-0130_HillsideTerrace | PASS | 82008 | 4 | 8.00 x 4.18 x 2.42 |  |
| ORRA-0131_GrassyMound | WARN | 39324 | 3 | 6.00 x 5.00 x 1.16 | WARN `duplicate_faces`: 3 triangles duplicate another one in the same place |
| ORRA-0132_BedrockPavement | PASS | 154428 | 3 | 5.40 x 3.78 x 0.77 |  |
| ORRA-0133_ShingleBank | WARN | 161852 | 4 | 8.00 x 4.00 x 1.28 | WARN `seam_x`: all 1164 open seam vertices lie within 1 mm of the opposite edge; 2 of 35 capped seam vertices are more than 1 mm from the opposite edge (worst 1.9 mm): ends are closed, so a visible step, not a hole |
| ORRA-0134_SiltBankRoots | PASS | 77900 | 4 | 6.48 x 2.78 x 1.94 |  |
| ORRA-0135_CrackedClayTile | PASS | 92738 | 1 | 4.00 x 4.00 x 0.21 |  |
| ORRA-0136_DampDepression | PASS | 44092 | 9 | 4.00 x 4.00 x 0.48 |  |
| ORRA-0137_TidalRockShelf | PASS | 86356 | 4 | 8.00 x 5.04 x 1.34 |  |
| ORRA-0138_GullyWall | PASS | 89964 | 4 | 6.00 x 4.79 x 3.83 |  |
| ORRA-0139_TerraceEndTransition | PASS | 43551 | 4 | 4.00 x 4.12 x 2.42 |  |
| ORRA-0140_FarCoastalRidge | PASS | 9568 | 0 | 400.00 x 87.22 x 50.04 |  |

## Batch-level

- PASS `textures:M_BM_BasaltRock`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_ClayCrust`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CliffStrata`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_CoastalShingle`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_DistantRidge`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GrassSoil`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WetSilt`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
