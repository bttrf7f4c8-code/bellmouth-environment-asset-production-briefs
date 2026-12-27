# Validation: Batch_001

29 assets re-imported in Blender 5.2.6 LTS: **19 pass, 10 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0101_CobbleRoad_A | WARN | 164012 | 1 | 4.00 x 4.00 x 0.14 | WARN `seam_x`: 2 of 1372 open seam vertices are more than 1 mm from the opposite edge (worst 6.8 mm); 1 of 35 capped seam vertices are more than 1 mm from the opposite edge (worst 6.8 mm): ends are closed, so a visible step, not a hole<br>WARN `seam_y`: 7 of 1294 open seam vertices are more than 1 mm from the opposite edge (worst 18.7 mm); 7 of 73 capped seam vertices are more than 1 mm from the opposite edge (worst 18.7 mm): ends are closed, so a visible step, not a hole |
| ORRA-0101_CobbleRoad_B | WARN | 167204 | 1 | 4.00 x 4.00 x 0.14 | WARN `seam_x`: 2 of 1372 open seam vertices are more than 1 mm from the opposite edge (worst 6.8 mm); 1 of 35 capped seam vertices are more than 1 mm from the opposite edge (worst 6.8 mm): ends are closed, so a visible step, not a hole<br>WARN `seam_y`: 7 of 1294 open seam vertices are more than 1 mm from the opposite edge (worst 18.7 mm); 7 of 73 capped seam vertices are more than 1 mm from the opposite edge (worst 18.7 mm): ends are closed, so a visible step, not a hole |
| ORRA-0102_FlagPath_A | PASS | 17172 | 1 | 2.00 x 2.00 x 0.11 |  |
| ORRA-0102_FlagPath_B | PASS | 17148 | 1 | 2.00 x 2.00 x 0.11 |  |
| ORRA-0102_FlagPath_QuarterR2 | PASS | 12545 | 1 | 2.00 x 2.00 x 0.08 |  |
| ORRA-0103_WetSettsCrossing | PASS | 129019 | 1 | 4.00 x 4.00 x 0.12 |  |
| ORRA-0103_WetSettsCrossing_Puddles | PASS | 1290 | 0 | 3.29 x 2.71 x 0.00 |  |
| ORRA-0104_GravelLane | PASS | 65716 | 1 | 4.00 x 4.00 x 0.17 |  |
| ORRA-0105_EarthPath_A | WARN | 23991 | 1 | 2.00 x 2.00 x 0.19 | WARN `seam_x`: 1 of 563 open seam vertices are more than 1 mm from the opposite edge (worst 2.0 mm); all 9 capped seam vertices lie within 1 mm of the opposite edge |
| ORRA-0105_EarthPath_B_Roots | WARN | 26983 | 1 | 2.00 x 2.00 x 0.19 | WARN `seam_x`: 1 of 563 open seam vertices are more than 1 mm from the opposite edge (worst 2.0 mm); all 9 capped seam vertices lie within 1 mm of the opposite edge |
| ORRA-0106_MossySteps | PASS | 94305 | 1 | 2.36 x 2.52 x 1.23 |  |
| ORRA-0107_CurvedCurb_R2Outer | PASS | 3992 | 4 | 1.52 x 0.74 x 0.31 |  |
| ORRA-0107_CurvedCurb_R4Inner | PASS | 7644 | 4 | 2.82 x 1.28 x 0.31 |  |
| ORRA-0107_CurbStraight_2m | WARN | 4604 | 1 | 1.99 x 0.17 x 0.31 | WARN `seam_x`: 3 of 3 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole |
| ORRA-0108_CornerCurb | PASS | 5496 | 3 | 1.16 x 1.16 x 0.31 |  |
| ORRA-0109_CurbCutRamp | PASS | 51152 | 7 | 4.00 x 2.17 x 0.31 |  |
| ORRA-0110_DrainageChannel | PASS | 12552 | 6 | 2.00 x 0.50 x 0.19 |  |
| ORRA-0111_DrainGrate | WARN | 7680 | 1 | 0.50 x 0.34 x 0.12 | WARN `pivot`: origin is 0.011 m outside the bounds |
| ORRA-0112_CulvertEntrance | PASS | 182808 | 11 | 5.80 x 4.24 x 2.56 |  |
| ORRA-0113_LowRetainingWall_A | WARN | 16680 | 1 | 2.00 x 0.46 x 1.08 | WARN `seam_x`: 6 of 514 capped seam vertices are more than 1 mm from the opposite edge (worst 110.8 mm): ends are closed, so a visible step, not a hole |
| ORRA-0113_LowRetainingWall_B | WARN | 16620 | 1 | 2.00 x 0.46 x 1.09 | WARN `seam_x`: 6 of 514 capped seam vertices are more than 1 mm from the opposite edge (worst 110.8 mm): ends are closed, so a visible step, not a hole |
| ORRA-0114_TerracedWall | PASS | 81362 | 3 | 4.00 x 1.66 x 2.66 |  |
| ORRA-0115_TimberBoardwalk | WARN | 32988 | 3 | 2.00 x 2.03 x 1.67 | WARN `seam_x`: 18 of 42 capped seam vertices are more than 1 mm from the opposite edge (worst 94.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-0116_StoneFootbridge | PASS | 269946 | 26 | 6.00 x 2.79 x 3.03 |  |
| ORRA-0117_RopeDeck_Bay2m | WARN | 19808 | 6 | 2.00 x 1.42 x 1.14 | WARN `texel_density`: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies |
| ORRA-0117_RopeDeck_Span8m | PASS | 93090 | 30 | 10.81 x 2.13 x 2.12 |  |
| ORRA-0118_CoveredBridgePortal | PASS | 126570 | 10 | 2.48 x 4.79 x 5.37 |  |
| ORRA-0119_SwitchbackLanding | PASS | 103679 | 11 | 4.00 x 4.00 x 2.21 |  |
| ORRA-0120_StairRestLanding | PASS | 162512 | 12 | 4.43 x 3.18 x 2.34 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
