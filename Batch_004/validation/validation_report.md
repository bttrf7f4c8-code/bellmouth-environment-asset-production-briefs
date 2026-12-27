# Validation: Batch_004

23 assets re-imported in Blender 5.2.6 LTS: **17 pass, 6 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0081_TimberWharfDeck | PASS | 26684 | 3 | 4.00 x 4.00 x 0.53 |  |
| ORRA-0081_TimberWharfDeck_PileBent | WARN | 15172 | 2 | 2.47 x 0.46 x 5.70 | WARN `pivot`: origin is 0.300 m outside the bounds |
| ORRA-0082_QuayWall | PASS | 51460 | 1 | 4.00 x 1.04 x 4.00 |  |
| ORRA-0083_MooringPost | PASS | 18302 | 1 | 0.52 x 0.51 x 6.97 |  |
| ORRA-0084_MooringRing | PASS | 7800 | 1 | 0.57 x 0.38 x 0.81 |  |
| ORRA-0085_TimberBollard | PASS | 9252 | 2 | 0.69 x 0.59 x 0.77 |  |
| ORRA-0086_AccessGangway | PASS | 48532 | 4 | 12.12 x 1.69 x 2.25 |  |
| ORRA-0087_ServiceStaircase | PASS | 54650 | 5 | 4.08 x 1.56 x 5.03 |  |
| ORRA-0088_FloatingPontoon | PASS | 73336 | 3 | 4.00 x 3.70 x 0.97 |  |
| ORRA-0089_SlipwayRamp_Upper | WARN | 45086 | 3 | 4.00 x 4.00 x 1.82 | WARN `seam_x`: 32 of 478 capped seam vertices are more than 1 mm from the opposite edge (worst 1.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-0089_SlipwayRamp_Tidal | WARN | 54954 | 3 | 4.00 x 4.12 x 1.82 | WARN `seam_x`: 32 of 478 capped seam vertices are more than 1 mm from the opposite edge (worst 1.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-0090_BoatCradle | PASS | 23636 | 8 | 3.07 x 1.96 x 0.98 |  |
| ORRA-0091_NetDryingRack | WARN | 44848 | 6 | 4.08 x 1.95 x 2.78 | WARN `texel_density`: M_BM_RopeFibre: 4.11x the density its 0.125 m tile implies |
| ORRA-0092_CargoWinch | PASS | 30168 | 2 | 1.79 x 1.33 x 1.03 |  |
| ORRA-0093_CraneLatticeFrame | PASS | 38536 | 5 | 8.49 x 3.91 x 8.18 |  |
| ORRA-0094_StorageShed | PASS | 59516 | 9 | 4.29 x 4.94 x 4.44 |  |
| ORRA-0095_FerryShelter | PASS | 49706 | 13 | 5.11 x 2.69 x 3.63 |  |
| ORRA-0096_NavigationMarker | PASS | 32672 | 6 | 2.10 x 2.10 x 5.91 |  |
| ORRA-0096_NavigationMarker_LampGlass | WARN | 1512 | 0 | 0.36 x 0.36 x 0.47 | WARN `pivot`: origin is 4.890 m outside the bounds |
| ORRA-0097_PierRailing | PASS | 9240 | 1 | 2.00 x 0.15 x 1.05 |  |
| ORRA-0098_BreakwaterSegment | WARN | 54988 | 3 | 5.74 x 10.80 x 6.04 | WARN `seam_x`: 3 of 3 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole |
| ORRA-0099_ObservationPlatform | PASS | 41664 | 13 | 7.02 x 3.00 x 3.88 |  |
| ORRA-0100_FishCleaningStation | PASS | 47328 | 3 | 2.14 x 1.30 x 1.84 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborPaintRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborTimberBleached`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborWeed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
