# Validation: Batch_002

25 assets re-imported in Blender 5.2.6 LTS: **21 pass, 4 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0121_SandstoneCliff | PASS | 160582 | 48 | 8.00 x 4.11 x 6.46 |  |
| ORRA-0122_BasaltOutcrop | PASS | 57397 | 8 | 6.13 x 4.75 x 3.36 |  |
| ORRA-0123_LimestoneBoulder | PASS | 35392 | 1 | 1.80 x 1.38 x 1.27 |  |
| ORRA-0124_AngularRockCluster | PASS | 19804 | 5 | 1.76 x 1.44 x 0.57 |  |
| ORRA-0124_AngularRock_A | PASS | 3656 | 1 | 0.50 x 0.60 x 0.45 |  |
| ORRA-0124_AngularRock_B | PASS | 2344 | 1 | 0.38 x 0.46 x 0.37 |  |
| ORRA-0124_AngularRock_C | PASS | 2182 | 1 | 0.48 x 0.39 x 0.15 |  |
| ORRA-0125_TalusSlope | PASS | 125557 | 40 | 7.58 x 5.04 x 3.24 |  |
| ORRA-0125_TalusBlock_A | PASS | 4958 | 1 | 1.45 x 1.48 x 1.00 |  |
| ORRA-0125_TalusBlock_B | PASS | 4036 | 1 | 1.27 x 1.49 x 0.45 |  |
| ORRA-0126_RiverbankBluff | PASS | 107104 | 9 | 6.00 x 4.00 x 2.84 |  |
| ORRA-0127_OverhangingLedge | PASS | 170156 | 3 | 5.93 x 5.10 x 3.91 |  |
| ORRA-0128_CliffCaveMouth | WARN | 219624 | 19 | 8.00 x 6.64 x 6.46 | WARN `seam_x`: all 4 open seam vertices lie within 1 mm of the opposite edge; 33 of 976 capped seam vertices are more than 1 mm from the opposite edge (worst 69.3 mm): ends are closed, so a visible step, not a hole |
| ORRA-0129_RockShelter | PASS | 162124 | 7 | 7.92 x 5.27 x 3.96 |  |
| ORRA-0130_HillsideTerrace | PASS | 86780 | 4 | 8.00 x 4.17 x 2.42 |  |
| ORRA-0131_GrassyMound | PASS | 38698 | 16 | 6.00 x 5.00 x 1.16 |  |
| ORRA-0132_BedrockPavement | PASS | 154428 | 3 | 5.40 x 3.78 x 0.77 |  |
| ORRA-0133_ShingleBank | WARN | 162562 | 12 | 8.00 x 4.00 x 1.28 | WARN `loose_geometry`: 3 loose vertices, 0 loose edges<br>WARN `seam_x`: all 30 open seam vertices lie within 1 mm of the opposite edge; 2 of 1193 capped seam vertices are more than 1 mm from the opposite edge (worst 1.9 mm): ends are closed, so a visible step, not a hole |
| ORRA-0134_SiltBankRoots | PASS | 77900 | 4 | 6.48 x 2.78 x 1.94 |  |
| ORRA-0135_CrackedClayTile | WARN | 101748 | 1 | 4.00 x 4.00 x 0.21 | WARN `loose_geometry`: 10 loose vertices, 0 loose edges<br>WARN `seam_x`: 1 of 1377 capped seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm): ends are closed, so a visible step, not a hole |
| ORRA-0136_DampDepression | PASS | 44092 | 9 | 4.00 x 4.00 x 0.48 |  |
| ORRA-0137_TidalRockShelf | WARN | 86642 | 18 | 8.00 x 5.04 x 1.34 | WARN `loose_geometry`: 7 loose vertices, 0 loose edges |
| ORRA-0138_GullyWall | PASS | 93627 | 20 | 6.00 x 4.79 x 3.83 |  |
| ORRA-0139_TerraceEndTransition | PASS | 45859 | 18 | 4.00 x 4.12 x 2.42 |  |
| ORRA-0140_FarCoastalRidge | PASS | 10096 | 0 | 400.00 x 87.17 x 50.04 |  |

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
