# Validation: Batch_076

29 assets re-imported in Blender 5.2.6 LTS: **25 pass, 4 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1009_FarTown_QuayRow72m | PASS | 4001 | 0 | 72.44 x 22.12 x 23.11 |  |
| ORRA-1010_FarTown_HillBlock_Dense | PASS | 6630 | 0 | 60.00 x 48.51 x 33.87 |  |
| ORRA-1010_FarTown_HillBlock_Square | PASS | 5097 | 0 | 60.00 x 48.55 x 33.93 |  |
| ORRA-1010_FarTown_HillBlock_Gardens | PASS | 4457 | 0 | 60.00 x 49.03 x 31.22 |  |
| ORRA-1010_FarTown_HillEdge_Right | WARN | 3707 | 0 | 44.00 x 48.06 x 37.23 | WARN `uv_area`: 33 of 3707 triangles (0.89%) have no UV area |
| ORRA-1010_FarTown_HillEdge_Left | WARN | 3981 | 0 | 44.00 x 48.06 x 37.01 | WARN `uv_area`: 33 of 3981 triangles (0.83%) have no UV area |
| ORRA-1013_FarTown_Warehouses54m | PASS | 853 | 0 | 54.00 x 34.12 x 21.16 |  |
| ORRA-1012_FarTown_CouncilHall | PASS | 996 | 0 | 46.70 x 26.20 x 31.60 |  |
| ORRA-1014_FarTown_Farm | PASS | 2324 | 0 | 52.00 x 41.00 x 13.18 |  |
| ORRA-1093_FarHarbour_Crane_JibUp | PASS | 642 | 0 | 15.93 x 11.94 x 29.26 |  |
| ORRA-1093_FarHarbour_Crane_JibOut | PASS | 642 | 0 | 14.04 x 24.20 x 21.81 |  |
| ORRA-1260_FarHarbour_EngineHall | WARN | 3492 | 0 | 60.00 x 38.25 x 35.50 | WARN `texel_density`: M_BM_LampGlow: 0.299x the density its 1.0 m tile implies |
| ORRA-1094_FarHarbour_ShipHall | PASS | 1744 | 0 | 26.60 x 75.01 x 23.43 |  |
| ORRA-1405_FarHarbour_Steamer | PASS | 558 | 0 | 50.37 x 8.00 x 20.40 |  |
| ORRA-1406_FarHarbour_FishingFleet | PASS | 1948 | 0 | 37.90 x 16.83 x 11.51 |  |
| ORRA-1406_FarHarbour_BoatUnderSail | PASS | 318 | 0 | 12.07 x 3.49 x 11.57 |  |
| ORRA-1098_FarHarbour_Mole72m | PASS | 1194 | 0 | 74.06 x 17.94 x 19.05 |  |
| ORRA-1280_FarLandmark_ClockTower | PASS | 940 | 0 | 8.26 x 8.26 x 39.70 |  |
| ORRA-1096_FarLandmark_HeadlandBell | PASS | 1066 | 0 | 40.00 x 36.00 x 21.66 |  |
| ORRA-1116_FarBridge_StoneFiveArches | PASS | 1608 | 0 | 63.00 x 10.20 x 11.45 |  |
| ORRA-1116_FarBridge_IronArch | WARN | 2714 | 0 | 58.00 x 9.70 x 24.00 | WARN `texel_density`: M_BM_LampGlow: 3.09x the density its 1.0 m tile implies |
| ORRA-1117_FarBridge_PipeSuspension | PASS | 2216 | 0 | 83.20 x 6.80 x 16.71 |  |
| ORRA-1162_FarTrees_BroadGroup | PASS | 3550 | 0 | 43.64 x 29.11 x 11.73 |  |
| ORRA-1165_FarTrees_NarrowRow48m | PASS | 1050 | 0 | 48.31 x 2.20 x 14.73 |  |
| ORRA-1140_FarHill_Wooded300m | PASS | 26560 | 0 | 300.00 x 130.56 x 78.52 |  |
| ORRA-1140_FarHill_Fields280m | PASS | 6388 | 0 | 280.00 x 150.00 x 45.96 |  |
| ORRA-1207_FarFields_Terraces64m | PASS | 2106 | 0 | 64.00 x 45.00 x 26.48 |  |
| ORRA-1216_FarFields_Glasshouses | PASS | 192 | 0 | 31.20 x 26.00 x 7.16 |  |
| ORRA-1260_FarSmoke_Stack30m | PASS | 4 | 0 | 29.11 x 12.27 x 30.00 |  |

## Batch-level

- PASS `textures:M_BM_FarLeaves`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarPaint`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FarSlope`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarSmoke`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarTown`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
