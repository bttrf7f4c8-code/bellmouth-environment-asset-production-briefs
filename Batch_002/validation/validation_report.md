# Validation: Batch_002

25 assets re-imported in Blender 5.2.6 LTS: **0 pass, 25 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0121_SandstoneCliff | WARN | 156720 | 16 | 8.00 x 4.11 x 6.46 | WARN `preview_present`: missing: previews/ORRA-0121_SandstoneCliff.png |
| ORRA-0122_BasaltOutcrop | WARN | 52240 | 8 | 6.13 x 4.75 x 3.36 | WARN `preview_present`: missing: previews/ORRA-0122_BasaltOutcrop.png |
| ORRA-0123_LimestoneBoulder | WARN | 35392 | 1 | 1.80 x 1.38 x 1.27 | WARN `preview_present`: missing: previews/ORRA-0123_LimestoneBoulder.png |
| ORRA-0124_AngularRockCluster | WARN | 14884 | 5 | 1.76 x 1.45 x 0.59 | WARN `preview_present`: missing: previews/ORRA-0124_AngularRockCluster.png |
| ORRA-0124_AngularRock_A | WARN | 4300 | 1 | 0.51 x 0.61 x 0.46 | WARN `preview_present`: missing: previews/ORRA-0124_AngularRock_A.png |
| ORRA-0124_AngularRock_B | WARN | 2352 | 1 | 0.39 x 0.47 x 0.37 | WARN `preview_present`: missing: previews/ORRA-0124_AngularRock_B.png |
| ORRA-0124_AngularRock_C | WARN | 1920 | 1 | 0.48 x 0.39 x 0.16 | WARN `preview_present`: missing: previews/ORRA-0124_AngularRock_C.png |
| ORRA-0125_TalusSlope | WARN | 83328 | 5 | 7.58 x 5.04 x 3.24 | WARN `preview_present`: missing: previews/ORRA-0125_TalusSlope.png |
| ORRA-0125_TalusBlock_A | WARN | 4830 | 1 | 1.48 x 1.50 x 1.00 | WARN `preview_present`: missing: previews/ORRA-0125_TalusBlock_A.png |
| ORRA-0125_TalusBlock_B | WARN | 3490 | 1 | 1.28 x 1.50 x 0.45 | WARN `preview_present`: missing: previews/ORRA-0125_TalusBlock_B.png |
| ORRA-0126_RiverbankBluff | WARN | 107114 | 9 | 6.00 x 4.00 x 2.84 | WARN `preview_present`: missing: previews/ORRA-0126_RiverbankBluff.png |
| ORRA-0127_OverhangingLedge | WARN | 167334 | 3 | 5.93 x 5.12 x 3.91 | WARN `preview_present`: missing: previews/ORRA-0127_OverhangingLedge.png |
| ORRA-0128_CliffCaveMouth | WARN | 213385 | 19 | 8.00 x 6.65 x 6.46 | WARN `preview_present`: missing: previews/ORRA-0128_CliffCaveMouth.png |
| ORRA-0129_RockShelter | WARN | 158088 | 7 | 7.92 x 5.28 x 3.96 | WARN `preview_present`: missing: previews/ORRA-0129_RockShelter.png |
| ORRA-0130_HillsideTerrace | WARN | 81696 | 4 | 8.00 x 4.18 x 2.42 | WARN `preview_present`: missing: previews/ORRA-0130_HillsideTerrace.png |
| ORRA-0131_GrassyMound | WARN | 38348 | 3 | 6.00 x 5.00 x 1.16 | WARN `preview_present`: missing: previews/ORRA-0131_GrassyMound.png<br>WARN `duplicate_faces`: 3 triangles duplicate another one in the same place |
| ORRA-0132_BedrockPavement | WARN | 154428 | 3 | 5.40 x 3.78 x 0.77 | WARN `preview_present`: missing: previews/ORRA-0132_BedrockPavement.png |
| ORRA-0133_ShingleBank | WARN | 161852 | 4 | 8.00 x 4.00 x 1.28 | WARN `preview_present`: missing: previews/ORRA-0133_ShingleBank.png<br>WARN `seam_x`: all 1164 open seam vertices lie within 1 mm of the opposite edge; 2 of 35 capped seam vertices are more than 1 mm from the opposite edge (worst 1.9 mm): ends are closed, so a visible step, not a hole |
| ORRA-0134_SiltBankRoots | WARN | 77900 | 4 | 6.48 x 2.78 x 1.94 | WARN `preview_present`: missing: previews/ORRA-0134_SiltBankRoots.png |
| ORRA-0135_CrackedClayTile | WARN | 92388 | 1 | 4.00 x 4.00 x 0.22 | WARN `preview_present`: missing: previews/ORRA-0135_CrackedClayTile.png<br>WARN `seam_x`: 1 of 1060 open seam vertices are more than 1 mm from the opposite edge (worst 1.8 mm); 1 of 31 capped seam vertices are more than 1 mm from the opposite edge (worst 1.8 mm): ends are closed, so a visible step, not a hole |
| ORRA-0136_DampDepression | WARN | 43148 | 9 | 4.00 x 4.00 x 0.48 | WARN `preview_present`: missing: previews/ORRA-0136_DampDepression.png |
| ORRA-0137_TidalRockShelf | WARN | 86164 | 4 | 8.00 x 5.04 x 1.31 | WARN `preview_present`: missing: previews/ORRA-0137_TidalRockShelf.png |
| ORRA-0138_GullyWall | WARN | 89612 | 4 | 6.00 x 4.77 x 3.83 | WARN `preview_present`: missing: previews/ORRA-0138_GullyWall.png |
| ORRA-0139_TerraceEndTransition | WARN | 43239 | 4 | 4.00 x 4.12 x 2.42 | WARN `preview_present`: missing: previews/ORRA-0139_TerraceEndTransition.png |
| ORRA-0140_FarCoastalRidge | WARN | 9568 | 0 | 400.00 x 87.22 x 50.04 | WARN `preview_present`: missing: previews/ORRA-0140_FarCoastalRidge.png |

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
