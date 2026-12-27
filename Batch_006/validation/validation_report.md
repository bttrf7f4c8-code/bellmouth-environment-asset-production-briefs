# Validation: Batch_006

30 assets re-imported in Blender 5.2.6 LTS: **24 pass, 6 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-2101_PitchRoad_1m_A | PASS | 16548 | 1 | 1.00 x 4.00 x 0.24 |  |
| ORRA-2101_PitchRoad_1m_B | PASS | 16548 | 1 | 1.00 x 4.00 x 0.24 |  |
| ORRA-2101_PitchRoad_1m_C | PASS | 16548 | 1 | 1.00 x 4.00 x 0.24 |  |
| ORRA-2101_PitchRoad_1m_W2_A | PASS | 7912 | 1 | 1.00 x 2.00 x 0.24 |  |
| ORRA-2101_PitchRoad_1m_W2_B | PASS | 7912 | 1 | 1.00 x 2.00 x 0.24 |  |
| ORRA-2102_PitchPave_1m_A | PASS | 4712 | 1 | 1.00 x 2.00 x 0.27 |  |
| ORRA-2102_PitchPave_1m_B | PASS | 4640 | 1 | 1.00 x 2.00 x 0.26 |  |
| ORRA-2103_CrossingRoad_Walk1m | PASS | 9840 | 1 | 1.00 x 4.00 x 0.24 |  |
| ORRA-2103_CrossingRoad_Edge1m | PASS | 15120 | 1 | 1.00 x 4.00 x 0.24 |  |
| ORRA-2103_CrossingRoad_Walk1m_W2 | PASS | 4672 | 1 | 1.00 x 2.00 x 0.24 |  |
| ORRA-2103_CrossingRoad_Edge1m_W2 | PASS | 7272 | 1 | 1.00 x 2.00 x 0.24 |  |
| ORRA-1609_CrossingRamp_Mid1m | PASS | 15016 | 3 | 1.00 x 2.50 x 0.35 |  |
| ORRA-1609_CrossingRamp_FlareL | PASS | 8454 | 6 | 1.00 x 2.50 x 0.35 |  |
| ORRA-1609_CrossingRamp_FlareR | PASS | 8424 | 6 | 1.00 x 2.50 x 0.34 |  |
| ORRA-1610_KerbDrain_1m_A | PASS | 2832 | 4 | 1.00 x 0.50 x 0.34 |  |
| ORRA-1610_KerbDrain_1m_B | PASS | 2542 | 4 | 1.00 x 0.50 x 0.34 |  |
| ORRA-1611_KerbDrain_Grate1m | PASS | 10056 | 4 | 1.00 x 0.50 x 0.34 |  |
| ORRA-1607_KerbDrain_CurveR2 | PASS | 5438 | 16 | 1.76 x 1.08 x 0.34 |  |
| ORRA-2115_Boardwalk_Deck1m | WARN | 8916 | 3 | 1.00 x 2.01 x 0.39 | WARN `seam_x`: 6 of 6 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole |
| ORRA-2115_Boardwalk_Deck2m | WARN | 16636 | 3 | 2.00 x 2.03 x 0.39 | WARN `seam_x`: 6 of 6 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole |
| ORRA-2115_Boardwalk_PileBent3m | WARN | 1684 | 3 | 0.27 x 2.04 x 2.79 | WARN `pivot`: origin is 0.216 m outside the bounds |
| ORRA-2115_Boardwalk_PileBent6m | WARN | 3956 | 3 | 0.35 x 2.04 x 5.79 | WARN `pivot`: origin is 0.216 m outside the bounds |
| ORRA-2115_Boardwalk_Pile6m | PASS | 480 | 1 | 0.27 x 0.26 x 6.00 |  |
| ORRA-0101_CobbleRoad_Calm_A | WARN | 65824 | 1 | 4.00 x 4.00 x 0.12 | WARN `seam_y`: 2 of 810 open seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm); 3 of 45 capped seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm): ends are closed, so a visible step, not a hole |
| ORRA-0101_CobbleRoad_Calm_B | WARN | 65824 | 1 | 4.00 x 4.00 x 0.12 | WARN `seam_y`: 2 of 810 open seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm); 3 of 45 capped seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm): ends are closed, so a visible step, not a hole |
| ORRA-0106_MossySteps_Light | PASS | 21068 | 1 | 2.36 x 2.51 x 1.23 |  |
| ORRA-0116_StoneFootbridge_Light | PASS | 77246 | 26 | 6.00 x 2.78 x 3.03 |  |
| ORRA-0117_RopeDeck_Span8m_Light | PASS | 54922 | 30 | 10.80 x 2.13 x 2.12 |  |
| ORRA-0118_CoveredBridgePortal_Light | PASS | 56940 | 10 | 2.48 x 4.79 x 5.37 |  |
| ORRA-0120_StairRestLanding_Light | PASS | 57306 | 12 | 4.43 x 3.18 x 2.34 |  |

## Batch-level

- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_JointCalm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SettCalm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
