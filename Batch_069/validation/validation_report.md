# Validation: Batch_069

23 assets re-imported in Blender 5.2.6 LTS: **22 pass, 1 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0082_QuayWall_OuterCorner90 | PASS | 44244 | 2 | 2.02 x 2.04 x 4.01 |  |
| ORRA-0082_QuayWall_OuterCorner45 | PASS | 43790 | 2 | 3.41 x 2.14 x 4.00 |  |
| ORRA-0082_QuayWall_OuterCornerRound | PASS | 53218 | 3 | 2.02 x 2.01 x 4.00 |  |
| ORRA-0082_QuayWall_InnerCorner90 | PASS | 55960 | 2 | 3.00 x 3.00 x 4.00 |  |
| ORRA-0082_QuayWall_InnerCorner45 | PASS | 54120 | 2 | 4.12 x 2.41 x 4.00 |  |
| ORRA-0082_QuayWall_Length2m | PASS | 28432 | 1 | 2.00 x 1.02 x 4.00 |  |
| ORRA-0082_QuayWall_RunOutRight | PASS | 44382 | 10 | 6.68 x 1.99 x 4.15 |  |
| ORRA-0082_QuayWall_RunOutLeft | PASS | 45550 | 10 | 6.73 x 1.90 x 4.15 |  |
| ORRA-0082_QuayWall_JointPier | PASS | 17064 | 2 | 1.59 x 1.66 x 7.98 |  |
| ORRA-0098_BreakwaterSegment_RoundHead | PASS | 134352 | 4 | 6.25 x 10.68 x 5.95 |  |
| ORRA-1098_BreakwaterSegment_MoleHead | PASS | 250438 | 34 | 15.07 x 16.85 x 8.29 |  |
| ORRA-0085_TimberBollard_IronMushroom | PASS | 2502 | 2 | 0.79 x 1.05 x 0.82 |  |
| ORRA-0085_TimberBollard_IronPair | PASS | 4528 | 3 | 1.57 x 0.75 x 0.85 |  |
| ORRA-0088_FloatingPontoon_CrossFloat | PASS | 45880 | 3 | 2.99 x 2.99 x 0.97 |  |
| ORRA-0088_FloatingPontoon_LinkPlate | PASS | 5600 | 1 | 0.54 x 2.15 x 0.07 |  |
| ORRA-0097_PierRailing_OuterCorner90 | PASS | 2578 | 2 | 0.51 x 0.51 x 1.05 |  |
| ORRA-0097_PierRailing_InnerCorner90 | PASS | 2548 | 2 | 0.66 x 0.66 x 1.05 |  |
| ORRA-0097_PierRailing_EndPost | PASS | 4759 | 1 | 0.53 x 0.17 x 1.05 |  |
| ORRA-1602_QuayStreet_BendLeft90 | PASS | 24540 | 1 | 4.00 x 4.00 x 0.18 |  |
| ORRA-1602_QuayStreet_BendRight90 | PASS | 28428 | 5 | 4.00 x 4.00 x 0.17 |  |
| ORRA-1602_QuayStreet_BendLeft45 | PASS | 10700 | 1 | 2.83 x 4.00 x 0.18 |  |
| ORRA-1602_QuayStreet_BendRight45 | PASS | 11992 | 5 | 2.83 x 4.00 x 0.17 |  |
| ORRA-0102_FlagPath_Wedge45 | WARN | 7371 | 1 | 1.41 x 2.00 x 0.11 | WARN `loose_geometry`: 1 loose vertices, 0 loose edges |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborTimberBleached`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborWeed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_JointCalm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
