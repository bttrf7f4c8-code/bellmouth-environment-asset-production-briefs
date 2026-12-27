# Validation: Batch_073

23 assets re-imported in Blender 5.2.6 LTS: **16 pass, 7 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1260_PumpHall_SeaBase_Bay4m | WARN | 14204 | 1 | 4.00 x 1.03 x 4.40 | WARN `pivot`: origin is 6.094 m outside the bounds |
| ORRA-1260_PumpHall_SeaBase_CulvertBay4m | WARN | 10412 | 5 | 4.00 x 1.73 x 4.40 | WARN `pivot`: origin is 5.396 m outside the bounds |
| ORRA-1260_PumpHall_SeaBase_End | PASS | 45364 | 3 | 1.32 x 13.86 x 4.41 |  |
| ORRA-1260_PumpHall_OutfallPipe_Open | PASS | 9954 | 8 | 1.23 x 1.88 x 2.24 |  |
| ORRA-1260_PumpHall_OutfallPipe_Drowned | PASS | 17978 | 9 | 1.23 x 1.88 x 4.33 |  |
| ORRA-1260_PumpHall_OutfallWater | PASS | 12476 | 1 | 0.91 x 0.87 x 2.30 |  |
| ORRA-1260_PumpHall_BoilerStack | PASS | 26058 | 5 | 3.22 x 3.21 x 18.07 |  |
| ORRA-1117_PipeBridge_Long_Deck8m | PASS | 28000 | 4 | 8.00 x 4.14 x 2.07 |  |
| ORRA-1117_PipeBridge_Long_Cables_1of3 | WARN | 6784 | 8 | 8.04 x 3.75 x 7.72 | WARN `pivot`: origin is 0.077 m outside the bounds |
| ORRA-1117_PipeBridge_Long_Cables_2of3 | WARN | 6784 | 8 | 8.02 x 3.25 x 4.25 | WARN `pivot`: origin is 0.078 m outside the bounds |
| ORRA-1117_PipeBridge_Long_Cables_3of3 | WARN | 6784 | 8 | 8.01 x 2.96 x 2.17 | WARN `pivot`: origin is 0.078 m outside the bounds |
| ORRA-1117_PipeBridge_Long_Tower | PASS | 38538 | 10 | 2.44 x 6.27 x 11.76 |  |
| ORRA-1117_PipeBridge_Long_TowerFarBank | PASS | 39166 | 10 | 2.45 x 6.27 x 11.76 |  |
| ORRA-1117_PipeBridge_Long_PierFoot4m | WARN | 20442 | 1 | 1.97 x 6.16 x 4.00 | WARN `pivot`: origin is 2.998 m outside the bounds |
| ORRA-1117_PipeBridge_Long_BackStay16m | WARN | 2688 | 2 | 15.29 x 4.05 x 6.99 | WARN `pivot`: origin is 0.915 m outside the bounds |
| ORRA-1117_PipeBridge_Long_Anchor | PASS | 30612 | 7 | 4.26 x 6.13 x 3.77 |  |
| ORRA-1117_PipeBridge_Long_AnchorFarBank | PASS | 30590 | 7 | 4.26 x 6.13 x 3.77 |  |
| ORRA-1117_PipeBridge_Long_Approach8m | PASS | 33986 | 14 | 8.06 x 4.77 x 4.68 |  |
| ORRA-1153_SpringPlatform_StartBay3m | PASS | 16518 | 13 | 3.00 x 2.69 x 2.72 |  |
| ORRA-1153_SpringPlatform_Bay3m | PASS | 15362 | 11 | 3.00 x 2.69 x 2.71 |  |
| ORRA-1153_SpringPlatform_StairBay3m | PASS | 17500 | 17 | 3.00 x 3.56 x 2.71 |  |
| ORRA-1153_SpringPlatform_Landing | PASS | 6834 | 4 | 1.50 x 2.91 x 2.56 |  |
| ORRA-1153_SpringPlatform_SampleCase | PASS | 6272 | 2 | 0.57 x 0.39 x 0.48 |  |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FallingWater`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborWeed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_MainPipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
