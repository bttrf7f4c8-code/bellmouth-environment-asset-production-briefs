# Validation: Batch_043

87 assets re-imported in Blender 5.2.6 LTS: **72 pass, 15 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0981_BoundaryStone_NameTiles | PASS | 14856 | 1 | 1.49 x 0.74 x 0.96 |  |
| ORRA-0981_BoundaryStone_Blank | PASS | 12192 | 1 | 1.56 x 0.85 x 0.95 |  |
| ORRA-0982_CooperativeFish_Bracket | PASS | 10168 | 2 | 0.07 x 0.80 x 0.62 |  |
| ORRA-0982_CooperativeFish_Blank | PASS | 7272 | 2 | 0.07 x 0.80 x 0.62 |  |
| ORRA-0983_MarketPost_Basket | PASS | 22948 | 4 | 0.79 x 0.51 x 1.84 |  |
| ORRA-0983_MarketPost_Blank | PASS | 21088 | 4 | 0.82 x 0.46 x 1.84 |  |
| ORRA-0984_CrossingPost_HandRope | PASS | 10274 | 1 | 2.48 x 0.64 x 1.37 |  |
| ORRA-0984_CrossingPost_RopeEnd | PASS | 7930 | 1 | 0.67 x 0.65 x 1.37 |  |
| ORRA-0985_FarmStake_PlowShare | WARN | 10988 | 2 | 0.77 x 0.64 x 1.28 | WARN `texel_density`: M_BM_RopeFibre: 3.6x the density its 0.125 m tile implies |
| ORRA-0986_TrailSlab_PaintBand | PASS | 11058 | 2 | 1.03 x 0.79 x 0.97 |  |
| ORRA-0987_DoorNumber_OvalPlate | PASS | 2480 | 1 | 0.19 x 0.03 x 0.31 |  |
| ORRA-0987_DoorNumber_Empty | PASS | 2016 | 1 | 0.19 x 0.03 x 0.31 |  |
| ORRA-0988_PathMap_StoneDesk | PASS | 3330 | 3 | 0.76 x 0.58 x 1.05 |  |
| ORRA-0988_PathMap_Empty | PASS | 3318 | 3 | 0.77 x 0.54 x 1.05 |  |
| ORRA-0988_PathMap_Plate | WARN | 12 | 0 | 0.47 x 0.28 x 0.15 | WARN `pivot`: origin is 0.862 m outside the bounds |
| ORRA-0989_BerthFloat_RopeHung | WARN | 5456 | 1 | 0.39 x 0.06 x 0.41 | WARN `texel_density`: M_BM_RopeFibre: 2.9x the density its 0.125 m tile implies |
| ORRA-0989_BerthFloat_Blank | WARN | 5048 | 1 | 0.39 x 0.06 x 0.41 | WARN `texel_density`: M_BM_RopeFibre: 2.9x the density its 0.125 m tile implies |
| ORRA-0990_FerryPegs_LandingBoard | PASS | 9992 | 1 | 0.61 x 0.12 x 0.77 |  |
| ORRA-0991_ClinicTag_SlideOpen | PASS | 7188 | 1 | 0.24 x 0.06 x 0.40 |  |
| ORRA-0991_ClinicTag_SlideClosed | PASS | 7188 | 1 | 0.24 x 0.06 x 0.40 |  |
| ORRA-0992_SchoolPickets_Bell | WARN | 9284 | 1 | 1.13 x 0.42 x 1.39 | WARN `texel_density`: M_BM_RopeFibre: 3.9x the density its 0.125 m tile implies |
| ORRA-0992_SchoolPickets_Blank | WARN | 7368 | 1 | 1.12 x 0.41 x 1.39 | WARN `texel_density`: M_BM_RopeFibre: 3.9x the density its 0.125 m tile implies |
| ORRA-0993_LibraryShelf_FiveBooks | PASS | 7428 | 1 | 0.57 x 0.16 x 0.51 |  |
| ORRA-0993_LibraryShelf_Blank | PASS | 5340 | 1 | 0.57 x 0.16 x 0.51 |  |
| ORRA-0994_CraftsSeal_DoorRing | PASS | 2820 | 1 | 0.29 x 0.06 x 0.36 |  |
| ORRA-0995_WaterPlate_CupChain | PASS | 6248 | 1 | 0.38 x 0.10 x 0.40 |  |
| ORRA-0996_VergeLeaf_WillowHoops | WARN | 4976 | 1 | 1.07 x 0.35 x 0.56 | WARN `texel_density`: M_BM_RopeFibre: 4.47x the density its 0.125 m tile implies |
| ORRA-0997_ChainClosure_RedDisc | PASS | 14440 | 1 | 1.57 x 0.04 x 0.47 |  |
| ORRA-0997_ChainClosure_Blank | PASS | 10656 | 1 | 1.57 x 0.04 x 0.47 |  |
| ORRA-0998_PlotPegs_String | PASS | 7360 | 2 | 1.39 x 0.36 x 0.61 |  |
| ORRA-0998_PlotPegs_Blank | PASS | 6900 | 2 | 1.38 x 0.37 x 0.61 |  |
| ORRA-0999_MeridianStud_SplitStone | PASS | 11888 | 3 | 0.99 x 0.94 x 0.74 |  |
| ORRA-0999_MeridianStud_Blank | PASS | 8608 | 3 | 1.01 x 0.92 x 0.74 |  |
| ORRA-1000_DoorFlag_AngledStaff | PASS | 4288 | 2 | 0.12 x 1.25 x 1.21 |  |
| ORRA-1000_DoorFlag_EmptyStaff | PASS | 1832 | 2 | 0.09 x 1.25 x 1.07 |  |
| ORRA-1000_DoorFlag_Cloth | PASS | 1736 | 0 | 0.84 x 0.00 x 0.56 |  |
| ORRA-1481_WelcomeGantry_StonePiers | PASS | 56472 | 5 | 7.65 x 0.95 x 5.52 |  |
| ORRA-1481_WelcomeGantry_Blank | PASS | 45344 | 5 | 7.65 x 0.95 x 5.52 |  |
| ORRA-1482_CooperativeRoofSign_8m | PASS | 24632 | 2 | 8.46 x 1.99 x 3.19 |  |
| ORRA-1482_CooperativeRoofSign_Blank | PASS | 19192 | 2 | 8.46 x 1.99 x 3.19 |  |
| ORRA-1483_MarketMast_BasketUp | WARN | 44622 | 5 | 2.96 x 1.72 x 7.01 | WARN `texel_density`: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies |
| ORRA-1483_MarketMast_Closed | WARN | 15780 | 5 | 2.96 x 1.72 x 7.01 | WARN `texel_density`: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies |
| ORRA-1483_MarketMast_Basket | WARN | 28842 | 1 | 0.76 x 0.77 x 0.98 | WARN `texel_density`: M_BM_RopeFibre: 2.85x the density its 0.125 m tile implies |
| ORRA-1483_MarketMast_Blank | WARN | 40902 | 5 | 2.96 x 1.72 x 7.01 | WARN `texel_density`: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies |
| ORRA-1484_CrossingBeacon_Diamond | PASS | 13500 | 5 | 3.19 x 2.39 x 5.65 |  |
| ORRA-1484_CrossingBeacon_Blank | PASS | 9464 | 5 | 3.15 x 2.45 x 5.65 |  |
| ORRA-1485_FarmWheel_FiveBoards | WARN | 28984 | 5 | 3.28 x 0.97 x 4.90 | WARN `texel_density`: M_BM_RopeFibre: 2.6x the density its 0.125 m tile implies |
| ORRA-1485_FarmWheel_Blank | WARN | 27280 | 5 | 3.20 x 1.00 x 4.90 | WARN `texel_density`: M_BM_RopeFibre: 2.6x the density its 0.125 m tile implies |
| ORRA-1486_TrailBeacon_CairnDrum | PASS | 100102 | 4 | 2.90 x 2.85 x 5.83 |  |
| ORRA-1486_TrailBeacon_Blank | PASS | 96990 | 4 | 2.90 x 2.93 x 5.83 |  |
| ORRA-1487_QuarterColumn_FourFaces | PASS | 10944 | 5 | 1.12 x 1.12 x 4.38 |  |
| ORRA-1487_QuarterColumn_Blank | PASS | 7584 | 5 | 1.12 x 1.12 x 4.38 |  |
| ORRA-1487_NumberPlate_0 | PASS | 1220 | 1 | 0.24 x 0.02 x 0.36 |  |
| ORRA-1487_NumberPlate_1 | PASS | 1024 | 1 | 0.24 x 0.02 x 0.36 |  |
| ORRA-1487_NumberPlate_2 | PASS | 1120 | 1 | 0.24 x 0.02 x 0.36 |  |
| ORRA-1487_NumberPlate_3 | PASS | 1248 | 1 | 0.24 x 0.02 x 0.36 |  |
| ORRA-1487_NumberPlate_4 | PASS | 1116 | 1 | 0.24 x 0.02 x 0.36 |  |
| ORRA-1487_NumberPlate_5 | PASS | 1260 | 1 | 0.24 x 0.02 x 0.36 |  |
| ORRA-1487_NumberPlate_6 | PASS | 1376 | 1 | 0.24 x 0.02 x 0.36 |  |
| ORRA-1487_NumberPlate_7 | PASS | 1024 | 1 | 0.24 x 0.02 x 0.36 |  |
| ORRA-1487_NumberPlate_8 | PASS | 1504 | 1 | 0.24 x 0.02 x 0.36 |  |
| ORRA-1487_NumberPlate_9 | PASS | 1392 | 1 | 0.24 x 0.02 x 0.36 |  |
| ORRA-1488_MapWall_ThreeBays | PASS | 41496 | 3 | 5.00 x 1.28 x 3.05 |  |
| ORRA-1488_MapWall_Empty | PASS | 41484 | 3 | 5.00 x 1.28 x 3.05 |  |
| ORRA-1488_MapWall_Sheet | WARN | 12 | 0 | 1.94 x 0.01 x 1.29 | WARN `pivot`: origin is 0.875 m outside the bounds |
| ORRA-1489_BerthVee_TwoBoards | PASS | 26200 | 4 | 2.63 x 1.13 x 4.80 |  |
| ORRA-1489_BerthVee_Blank | PASS | 25832 | 4 | 2.63 x 1.13 x 4.80 |  |
| ORRA-1490_FerryBoard_GlassHood | PASS | 41904 | 5 | 5.15 x 1.38 x 3.70 |  |
| ORRA-1491_ClinicLantern_Open | PASS | 24768 | 4 | 1.20 x 1.20 x 4.30 |  |
| ORRA-1491_ClinicLantern_Closed | PASS | 25848 | 4 | 1.20 x 1.20 x 4.30 |  |
| ORRA-1491_ClinicLantern_NoWord | PASS | 20304 | 4 | 1.20 x 1.20 x 4.30 |  |
| ORRA-1492_SchoolArch_ThreeHoops | PASS | 24806 | 13 | 5.32 x 0.79 x 4.76 |  |
| ORRA-1492_SchoolArch_Blank | PASS | 20974 | 13 | 5.28 x 0.77 x 4.76 |  |
| ORRA-1493_LibraryBlade_OpenBook | PASS | 13160 | 2 | 0.89 x 0.87 x 4.95 |  |
| ORRA-1493_LibraryBlade_Blank | PASS | 8984 | 2 | 0.89 x 0.87 x 4.95 |  |
| ORRA-1494_CraftsTympanum_CogRing | PASS | 8980 | 2 | 3.20 x 0.37 x 1.98 |  |
| ORRA-1495_WaterBeacon_CopperDrop | PASS | 16684 | 6 | 1.64 x 1.64 x 4.39 |  |
| ORRA-1496_VergeRail_ThreeLeaves | PASS | 19118 | 4 | 4.11 x 0.61 x 1.82 |  |
| ORRA-1497_ClosedBarrier_TwoLamps | PASS | 18316 | 2 | 3.00 x 0.90 x 1.93 |  |
| ORRA-1497_ClosedBarrier_Blank | PASS | 16424 | 2 | 3.00 x 0.90 x 1.93 |  |
| ORRA-1498_PlotBoard_MeasuringStaff | PASS | 21790 | 4 | 3.88 x 1.35 x 3.50 |  |
| ORRA-1498_PlotBoard_Blank | PASS | 19794 | 4 | 3.84 x 1.34 x 3.50 |  |
| ORRA-1499_MeridianPylon_ThreeRings | PASS | 17270 | 5 | 2.43 x 2.20 x 5.44 |  |
| ORRA-1499_MeridianPylon_Blank | PASS | 13990 | 5 | 2.51 x 2.20 x 5.44 |  |
| ORRA-1500_HarborMast_YardFlags | PASS | 21304 | 7 | 6.20 x 2.60 x 13.41 |  |
| ORRA-1500_HarborMast_Bare | WARN | 13736 | 7 | 4.72 x 2.60 x 13.41 | WARN `uv_area`: 96 of 13736 triangles (0.70%) have no UV area |
| ORRA-1500_HarborMast_FlagFlat | PASS | 5296 | 0 | 3.90 x 0.00 x 2.60 |  |

## Batch-level

- PASS `textures:M_BM_AwningStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CivicFlag`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MapSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SignField`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SignPaintBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SignPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
