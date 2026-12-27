# Validation: Batch_044

62 assets re-imported in Blender 5.2.6 LTS: **52 pass, 10 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1501_LimestoneWallQuay | WARN | 28446 | 12 | 4.00 x 2.98 x 4.30 | WARN `seam_x`: all 34 open seam vertices lie within 1 mm of the opposite edge; 49 of 626 capped seam vertices are more than 1 mm from the opposite edge (worst 334.3 mm): ends are closed, so a visible step, not a hole |
| ORRA-1502_PlasterWallQuay | WARN | 13668 | 16 | 4.00 x 4.04 x 4.33 | WARN `seam_x`: all 60 open seam vertices lie within 1 mm of the opposite edge; 43 of 56 capped seam vertices are more than 1 mm from the opposite edge (worst 227.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-1503_TimberFrameQuay | WARN | 10232 | 12 | 4.00 x 2.80 x 4.30 | WARN `seam_x`: all 64 open seam vertices lie within 1 mm of the opposite edge; 18 of 50 capped seam vertices are more than 1 mm from the opposite edge (worst 227.1 mm): ends are closed, so a visible step, not a hole |
| ORRA-1504_BrickFoundationQuay | WARN | 20296 | 4 | 4.00 x 0.54 x 2.61 | WARN `seam_x`: all 12 open seam vertices lie within 1 mm of the opposite edge; 15 of 317 capped seam vertices are more than 1 mm from the opposite edge (worst 184.9 mm): ends are closed, so a visible step, not a hole |
| ORRA-1505_CurvedCornerQuay | PASS | 23210 | 10 | 2.72 x 2.72 x 4.30 |  |
| ORRA-1506_ChamferedCornerQuay | PASS | 28158 | 21 | 5.53 x 5.52 x 7.31 |  |
| ORRA-1507_RowhouseQuay | WARN | 28706 | 31 | 4.62 x 10.92 x 5.31 | WARN `duplicate_faces`: 8 triangles duplicate another one in the same place |
| ORRA-1508_FishermansHouseQuay | PASS | 114976 | 60 | 10.89 x 10.07 x 10.87 |  |
| ORRA-1509_MerchantHouseQuay | PASS | 214002 | 58 | 11.31 x 14.06 x 16.28 |  |
| ORRA-1510_HillsideCottageQuay | PASS | 93670 | 91 | 11.26 x 7.90 x 7.77 |  |
| ORRA-1511_ChapelQuay | PASS | 119053 | 53 | 7.63 x 14.25 x 11.27 |  |
| ORRA-1512_CouncilHallQuay | PASS | 180095 | 61 | 15.69 x 12.98 x 15.90 |  |
| ORRA-1513_WarehouseQuay | PASS | 184884 | 71 | 14.73 x 18.61 x 12.21 |  |
| ORRA-1514_GranaryQuay | PASS | 43906 | 34 | 7.07 x 9.43 x 7.82 |  |
| ORRA-1515_PierDwellingQuay | PASS | 62286 | 48 | 12.90 x 8.97 x 8.60 |  |
| ORRA-1516_ApartmentsQuay | PASS | 224054 | 106 | 14.49 x 9.59 x 12.41 |  |
| ORRA-1517_ArcadeBayQuay | PASS | 19212 | 17 | 4.00 x 4.32 x 5.26 |  |
| ORRA-1518_WaterGateQuay | PASS | 30574 | 18 | 4.55 x 2.21 x 5.19 |  |
| ORRA-1519_StairTowerQuay | PASS | 45774 | 48 | 4.48 x 5.93 x 12.31 |  |
| ORRA-1520_MarketHallQuay | PASS | 101442 | 68 | 14.54 x 14.59 x 10.05 |  |
| ORRA-2001_LimestoneWallHill | PASS | 30462 | 14 | 6.25 x 2.45 x 4.95 |  |
| ORRA-2002_PlasterWallHill | WARN | 14236 | 10 | 4.00 x 3.41 x 5.65 | WARN `seam_x`: all 66 open seam vertices lie within 1 mm of the opposite edge; 125 of 135 capped seam vertices are more than 1 mm from the opposite edge (worst 2447.1 mm): ends are closed, so a visible step, not a hole |
| ORRA-2003_TimberFrameHill | WARN | 8176 | 8 | 4.00 x 3.06 x 3.55 | WARN `seam_x`: all 60 open seam vertices lie within 1 mm of the opposite edge; 30 of 46 capped seam vertices are more than 1 mm from the opposite edge (worst 101.3 mm): ends are closed, so a visible step, not a hole |
| ORRA-2004_BrickFoundationHill | PASS | 27155 | 9 | 6.21 x 2.39 x 2.90 |  |
| ORRA-2005_CurvedCornerHill | PASS | 26210 | 12 | 2.40 x 4.39 x 4.95 |  |
| ORRA-2006_ChamferedCornerHill | PASS | 27348 | 19 | 4.71 x 6.61 x 7.96 |  |
| ORRA-2007_RowhouseHill | PASS | 23568 | 26 | 4.01 x 11.54 x 5.46 |  |
| ORRA-2008_FishermansHouseHill | PASS | 76674 | 34 | 13.50 x 7.79 x 10.32 |  |
| ORRA-2009_MerchantHouseHill | PASS | 172260 | 43 | 16.10 x 11.11 x 14.40 |  |
| ORRA-2010_HillsideCottageCross | PASS | 118068 | 81 | 12.43 x 10.66 x 9.48 |  |
| ORRA-2011_ChapelHill | PASS | 133693 | 68 | 11.28 x 13.48 x 12.91 |  |
| ORRA-2012_CouncilHallHill | PASS | 171327 | 57 | 23.70 x 11.49 x 15.03 |  |
| ORRA-2013_WarehouseHill | PASS | 159420 | 38 | 17.50 x 14.50 x 11.32 |  |
| ORRA-2014_GranaryHill | PASS | 41180 | 31 | 6.20 x 11.45 x 7.99 |  |
| ORRA-2015_PierDwellingHill | PASS | 63480 | 38 | 12.17 x 8.92 x 9.05 |  |
| ORRA-2016_ApartmentsHill_Lower | PASS | 87300 | 52 | 5.73 x 7.69 x 12.97 |  |
| ORRA-2016_ApartmentsHill_Middle | PASS | 64182 | 38 | 5.47 x 7.69 x 12.97 |  |
| ORRA-2016_ApartmentsHill_Upper | PASS | 66628 | 32 | 6.06 x 7.69 x 10.07 |  |
| ORRA-2017_ArcadeBayHill | PASS | 18994 | 18 | 4.00 x 3.11 x 4.51 |  |
| ORRA-2018_StairArchHill | PASS | 30352 | 23 | 7.70 x 2.78 x 5.78 |  |
| ORRA-2019_StairTowerHill | PASS | 43814 | 50 | 7.28 x 4.83 x 12.17 |  |
| ORRA-2020_MarketHallHill | PASS | 93938 | 58 | 14.90 x 17.17 x 9.92 |  |
| ORRA-2501_LimestoneWallRepaired | WARN | 25076 | 4 | 4.00 x 1.28 x 3.55 | WARN `seam_x`: all 44 open seam vertices lie within 1 mm of the opposite edge; 136 of 646 capped seam vertices are more than 1 mm from the opposite edge (worst 333.8 mm): ends are closed, so a visible step, not a hole |
| ORRA-2502_PlasterWallRepaired | WARN | 10454 | 2 | 4.00 x 0.47 x 3.55 | WARN `uv_area`: 224 of 10454 triangles (2.14%) have no UV area<br>WARN `seam_x`: all 60 open seam vertices lie within 1 mm of the opposite edge; 6 of 6 capped seam vertices are more than 1 mm from the opposite edge (worst 150.2 mm): ends are closed, so a visible step, not a hole |
| ORRA-2503_TimberFrameRepaired | WARN | 10450 | 4 | 4.00 x 1.17 x 3.55 | WARN `seam_x`: all 62 open seam vertices lie within 1 mm of the opposite edge; 16 of 45 capped seam vertices are more than 1 mm from the opposite edge (worst 229.9 mm): ends are closed, so a visible step, not a hole |
| ORRA-2504_BrickFoundationRepaired | PASS | 19038 | 2 | 4.00 x 0.77 x 1.29 |  |
| ORRA-2505_CurvedCornerRepaired | PASS | 24562 | 9 | 2.06 x 2.06 x 3.25 |  |
| ORRA-2506_ChamferedCornerRepaired | PASS | 26236 | 12 | 6.32 x 4.27 x 6.51 |  |
| ORRA-2507_RowhouseRepaired | PASS | 23868 | 18 | 4.01 x 8.16 x 4.56 |  |
| ORRA-2508_FishermansHouseRepaired | PASS | 78818 | 34 | 11.65 x 6.76 x 9.94 |  |
| ORRA-2509_MerchantHouseRepaired | PASS | 184970 | 36 | 11.47 x 10.60 x 13.85 |  |
| ORRA-2510_HillsideCottageRepaired | PASS | 78466 | 26 | 9.39 x 7.11 x 7.64 |  |
| ORRA-2511_ChapelRepaired | PASS | 95949 | 24 | 9.01 x 9.48 x 11.01 |  |
| ORRA-2512_CouncilHallRepaired | PASS | 221445 | 46 | 15.27 x 10.49 x 14.38 |  |
| ORRA-2513_WarehouseRepaired | PASS | 154504 | 35 | 11.72 x 14.46 x 11.20 |  |
| ORRA-2514_GranaryRepaired | PASS | 49840 | 27 | 7.55 x 9.24 x 6.91 |  |
| ORRA-2515_PierDwellingRepaired | PASS | 40958 | 45 | 9.86 x 11.30 x 8.11 |  |
| ORRA-2516_ApartmentsRepaired | PASS | 191468 | 65 | 15.57 x 8.15 x 11.41 |  |
| ORRA-2517_ArcadeBayRepaired | PASS | 39330 | 40 | 4.00 x 3.10 x 4.51 |  |
| ORRA-2518_ArchwayRepaired | PASS | 47796 | 13 | 4.18 x 1.19 x 5.02 |  |
| ORRA-2519_StairTowerRepaired | PASS | 46376 | 38 | 4.23 x 4.35 x 11.23 |  |
| ORRA-2520_MarketHallRepaired | PASS | 149306 | 49 | 14.47 x 14.83 x 9.00 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrickFace_Replaced`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile_Replaced`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Fresh`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Ochre`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Rose`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_SeaGrey`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate_Replaced`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RubbleMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Tarred`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
