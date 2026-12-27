# Validation: Batch_019

44 assets re-imported in Blender 5.2.6 LTS: **41 pass, 3 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0501_LimestoneWallSlit | PASS | 16058 | 1 | 2.00 x 0.38 x 3.00 |  |
| ORRA-0502_PlasterWallNiche | PASS | 4292 | 3 | 2.00 x 0.43 x 3.00 |  |
| ORRA-0503_TimberFrameClose | PASS | 2682 | 1 | 2.00 x 0.55 x 3.00 |  |
| ORRA-0504_BrickFoundationCellar | PASS | 6630 | 1 | 2.00 x 0.40 x 1.00 |  |
| ORRA-0504_BrickFoundationCellar_Curve1m | PASS | 6642 | 4 | 1.05 x 1.05 x 1.00 |  |
| ORRA-0504_BrickFoundationCellar_Curve2m | PASS | 12892 | 6 | 2.06 x 2.06 x 1.00 |  |
| ORRA-0505_CurvedCornerCorbelled | PASS | 6492 | 6 | 1.05 x 1.04 x 3.25 |  |
| ORRA-0506_ChamferedCornerSmall | PASS | 9688 | 11 | 2.24 x 2.24 x 6.51 |  |
| ORRA-0507_Rowhouse3m | PASS | 16634 | 22 | 3.01 x 10.21 x 4.56 |  |
| ORRA-0508_FishermansHouseGable | PASS | 65144 | 39 | 5.03 x 11.33 x 9.61 |  |
| ORRA-0509_MerchantHouseNarrow | PASS | 107536 | 33 | 5.75 x 11.69 x 13.52 |  |
| ORRA-0510_HillsideHouseSplit | PASS | 65530 | 31 | 5.60 x 8.20 x 9.80 |  |
| ORRA-0511_ChapelOratory | WARN | 67747 | 33 | 5.13 x 9.31 x 9.51 | WARN `pivot`: origin is 0.258 m outside the bounds |
| ORRA-0512_CouncilHouseNarrow | PASS | 131521 | 42 | 9.29 x 11.60 x 17.46 |  |
| ORRA-0513_WarehouseTall | PASS | 106368 | 43 | 6.54 x 16.09 x 13.06 |  |
| ORRA-0514_GranarySmall | PASS | 20100 | 20 | 3.88 x 6.20 x 6.30 |  |
| ORRA-0515_PierCabin | PASS | 49344 | 39 | 5.98 x 13.54 x 8.71 |  |
| ORRA-0516_ApartmentsNarrow | PASS | 110918 | 80 | 8.66 x 8.03 x 14.99 |  |
| ORRA-0517_ArcadeBayColumns | PASS | 10208 | 15 | 2.00 x 3.10 x 4.51 |  |
| ORRA-0517_ArcadeBayColumns_EndPier | PASS | 1524 | 1 | 0.60 x 0.67 x 4.51 |  |
| ORRA-0518_FootGateway | PASS | 15580 | 13 | 2.18 x 0.79 x 3.87 |  |
| ORRA-0519_StairTowerStraight | PASS | 30716 | 25 | 2.99 x 7.83 x 7.58 |  |
| ORRA-0520_MarketHallNarrow | PASS | 76518 | 45 | 9.79 x 16.83 x 8.86 |  |
| ORRA-1001_LimestoneWallWide | PASS | 59017 | 1 | 8.00 x 0.39 x 3.00 |  |
| ORRA-1002_PlasterWallBays | WARN | 14766 | 2 | 8.00 x 0.39 x 3.00 | WARN `seam_x`: all 66 open seam vertices lie within 1 mm of the opposite edge; 33 of 203 capped seam vertices are more than 1 mm from the opposite edge (worst 30.1 mm): ends are closed, so a visible step, not a hole |
| ORRA-1003_TimberFrameBand | WARN | 5198 | 1 | 8.00 x 0.28 x 3.00 | WARN `seam_x`: all 54 open seam vertices lie within 1 mm of the opposite edge; 8 of 16 capped seam vertices are more than 1 mm from the opposite edge (worst 47.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-1004_BrickFoundationArches | PASS | 19098 | 1 | 8.00 x 0.40 x 1.00 |  |
| ORRA-1004_BrickFoundationArches_Curve4m | PASS | 25416 | 8 | 4.05 x 4.06 x 1.00 |  |
| ORRA-1005_CurvedCornerBow | PASS | 29568 | 13 | 4.05 x 4.04 x 3.00 |  |
| ORRA-1006_ChamferedCornerLarge | PASS | 30072 | 18 | 6.68 x 6.68 x 6.51 |  |
| ORRA-1007_RowhouseCartPassage | PASS | 27674 | 25 | 7.01 x 8.81 x 4.56 |  |
| ORRA-1008_FishermansHouseBoatshed | PASS | 118510 | 54 | 14.36 x 7.96 x 9.81 |  |
| ORRA-1009_MerchantHouseArcade | PASS | 224542 | 66 | 14.49 x 10.84 x 15.78 |  |
| ORRA-1010_HillsideHouseWide | PASS | 84750 | 43 | 13.88 x 7.80 x 7.82 |  |
| ORRA-1011_ChapelTransept | PASS | 118767 | 45 | 12.27 x 12.48 x 10.95 |  |
| ORRA-1012_CouncilHallPavilions | PASS | 168736 | 63 | 21.18 x 10.49 x 14.67 |  |
| ORRA-1013_WarehouseTwinGable | PASS | 232360 | 53 | 16.89 x 14.46 x 10.86 |  |
| ORRA-1014_GranaryLong | PASS | 56964 | 37 | 10.03 x 7.73 x 7.57 |  |
| ORRA-1015_PierHouseDouble | PASS | 44584 | 50 | 12.06 x 11.50 x 8.23 |  |
| ORRA-1016_ApartmentsCorner | PASS | 263104 | 97 | 18.88 x 12.91 x 12.20 |  |
| ORRA-1017_ArcadeBayWide | PASS | 22850 | 14 | 6.00 x 3.10 x 4.51 |  |
| ORRA-1018_GatehouseArch | PASS | 56204 | 17 | 6.55 x 3.42 x 6.33 |  |
| ORRA-1019_StairTowerLookout | PASS | 63026 | 48 | 5.72 x 6.39 x 12.86 |  |
| ORRA-1020_MarketHallWide | PASS | 143050 | 37 | 19.79 x 12.83 x 9.84 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Ochre`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Rose`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_SeaGrey`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RubbleMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
