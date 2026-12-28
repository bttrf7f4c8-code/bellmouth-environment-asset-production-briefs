# Validation: Batch_075

21 assets re-imported in Blender 5.2.6 LTS: **12 pass, 9 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0231_RoofPanel_HipLeft | PASS | 2738 | 1 | 2.05 x 2.03 x 1.62 |  |
| ORRA-0231_RoofPanel_HipRight | PASS | 2812 | 1 | 2.05 x 2.03 x 1.62 |  |
| ORRA-0231_RoofPanel_ValleyLeft | WARN | 2544 | 1 | 1.89 x 1.92 x 1.42 | WARN `pivot`: origin is 0.213 m outside the bounds |
| ORRA-0231_RoofPanel_ValleyRight | WARN | 2576 | 1 | 1.90 x 1.96 x 1.42 | WARN `pivot`: origin is 0.216 m outside the bounds |
| ORRA-0231_RoofPanel_ValleyGutter | PASS | 1218 | 1 | 2.26 x 2.26 x 1.88 |  |
| ORRA-0231_EaveExtension_HipCorner | PASS | 2174 | 1 | 0.99 x 0.98 x 1.19 |  |
| ORRA-0231_EaveExtension_ValleyCorner_2m | PASS | 5278 | 2 | 2.33 x 2.33 x 1.11 |  |
| ORRA-0232_RidgeJoint_Hip | PASS | 1140 | 1 | 2.36 x 2.36 x 1.97 |  |
| ORRA-0730_RoofCorner_Cut1m | PASS | 13666 | 3 | 2.80 x 2.80 x 2.63 |  |
| ORRA-0230_RoofCorner_Cut2m | PASS | 9436 | 1 | 2.86 x 2.86 x 2.63 |  |
| ORRA-1230_RoofCorner_Cut4m | PASS | 21319 | 1 | 4.86 x 4.86 x 4.13 |  |
| ORRA-0225_InnerWall_200 | PASS | 2230 | 2 | 2.00 x 0.22 x 2.96 |  |
| ORRA-0225_InnerWall_184 | WARN | 2324 | 2 | 1.84 x 0.22 x 2.96 | WARN `pivot`: origin is 0.157 m outside the bounds |
| ORRA-0225_InnerWall_170 | WARN | 2258 | 2 | 1.71 x 0.22 x 2.96 | WARN `pivot`: origin is 0.291 m outside the bounds |
| ORRA-0228_InnerDoorWall_184 | WARN | 2916 | 4 | 1.84 x 0.22 x 2.96 | WARN `pivot`: origin is 0.157 m outside the bounds |
| ORRA-0228_InnerDoorWall_170 | WARN | 3012 | 4 | 1.71 x 0.22 x 2.96 | WARN `pivot`: origin is 0.292 m outside the bounds |
| ORRA-0228_InnerDoorLeaf | PASS | 3864 | 1 | 0.92 x 0.17 x 2.07 |  |
| ORRA-0221_FloorPanel_StairWell_Long | PASS | 6794 | 3 | 2.00 x 4.00 x 0.26 |  |
| ORRA-0221_FloorPanel_StairWell_LongGuard | WARN | 6352 | 3 | 1.35 x 3.56 x 1.10 | WARN `pivot`: origin is 0.419 m outside the bounds |
| ORRA-0234_BalconyModule_EndRailOpen | WARN | 607 | 1 | 0.09 x 0.39 x 1.15 | WARN `pivot`: origin is 1.002 m outside the bounds |
| ORRA-1234_BalconyModule_GalleryEndOpen | WARN | 2338 | 1 | 0.09 x 0.98 x 1.19 | WARN `pivot`: origin is 0.971 m outside the bounds |

## Batch-level

- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
