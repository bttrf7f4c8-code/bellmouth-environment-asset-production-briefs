# Validation: Batch_037

41 assets re-imported in Blender 5.2.6 LTS: **27 pass, 14 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0841_PupilDesk_TipSeat | WARN | 9040 | 4 | 0.60 x 0.94 x 0.73 | WARN `texel_density`: M_BM_SchoolSlate: 2.79x the density its 1.6 m tile implies |
| ORRA-0842_StackedChairs_Four | PASS | 9840 | 2 | 0.40 x 0.57 x 0.90 |  |
| ORRA-0843_DropFrontBureau_Open | PASS | 15576 | 2 | 0.84 x 0.89 x 1.37 |  |
| ORRA-0844_FoldingBoard_TwoLeaves | PASS | 4604 | 3 | 1.78 x 0.33 x 1.18 |  |
| ORRA-0845_BookPockets_WallCloth | WARN | 9250 | 1 | 0.95 x 0.07 x 1.15 | WARN `texel_density`: M_BM_SchoolSlate: 2.36x the density its 1.6 m tile implies |
| ORRA-0846_HandBell_WallBoard | WARN | 8600 | 1 | 0.26 x 0.14 x 0.37 | WARN `texel_density`: M_BM_RopeFibre: 4.71x the density its 0.125 m tile implies |
| ORRA-0847_CoatTree_NinePegs | PASS | 23380 | 3 | 0.61 x 0.61 x 1.48 |  |
| ORRA-0848_WritingBox_LeatherSlope | PASS | 3020 | 2 | 0.38 x 0.25 x 0.30 |  |
| ORRA-0849_CaseGlobe_ReadingGlass | WARN | 8008 | 3 | 0.27 x 0.21 x 0.24 | WARN `texel_density`: M_BM_StudyGlobe: 4.24x the density its 1.1 m tile implies |
| ORRA-0850_SlateBook_TwoLeaves | WARN | 6424 | 2 | 0.34 x 0.19 x 0.09 | WARN `texel_density`: M_BM_SchoolSlate: 3.71x the density its 1.6 m tile implies |
| ORRA-0851_StandingDesk_Register | PASS | 21380 | 2 | 0.78 x 0.81 x 1.23 |  |
| ORRA-0852_FoldingCouch_CanvasLaced | PASS | 23432 | 2 | 1.98 x 0.73 x 0.71 |  |
| ORRA-0853_FoldingScreen_ThreeLeaves | PASS | 19064 | 3 | 1.60 x 0.20 x 1.50 |  |
| ORRA-0854_FirstAidBox_LeafDoor | PASS | 19684 | 2 | 0.56 x 0.54 x 0.47 |  |
| ORRA-0855_HealersCase_FiveBottles | PASS | 16232 | 2 | 0.36 x 0.18 x 0.27 |  |
| ORRA-0856_CornerBasin_CopperTank | WARN | 14704 | 4 | 0.44 x 0.58 x 1.43 | WARN `pivot`: origin is 0.390 m outside the bounds |
| ORRA-0857_TableLectern_LampArm | WARN | 2956 | 2 | 0.48 x 0.34 x 0.45 | WARN `uv_area`: 16 of 2956 triangles (0.54%) have no UV area |
| ORRA-0858_HallStool_Slatted | PASS | 2776 | 2 | 0.36 x 0.36 x 0.46 |  |
| ORRA-0858_HallStool_Folded | WARN | 2480 | 1 | 0.37 x 0.09 x 0.57 | WARN `pivot`: origin is 0.011 m outside the bounds |
| ORRA-0859_NoticeCase_GlassDoor | PASS | 4530 | 2 | 0.62 x 0.32 x 0.83 |  |
| ORRA-0860_ReadingCarrel_SideScreens | PASS | 12784 | 5 | 0.88 x 0.62 x 1.32 |  |
| ORRA-1341_BenchDesk_FivePlaces | WARN | 14600 | 4 | 2.60 x 1.08 x 0.87 | WARN `texel_density`: M_BM_SchoolSlate: 2.6x the density its 1.6 m tile implies |
| ORRA-1342_LectureRow_WritingArms | PASS | 11704 | 5 | 1.87 x 0.69 x 0.83 |  |
| ORRA-1343_DemonstrationDesk_WaveTrough | PASS | 29366 | 2 | 2.49 x 0.82 x 1.32 |  |
| ORRA-1344_SlidingBoards_IronFrame | WARN | 16484 | 5 | 2.91 x 0.92 x 2.94 | WARN `texel_density`: M_BM_SchoolSlate: 0.49x the density its 1.6 m tile implies; M_BM_RopeFibre: 4.08x the density its 0.125 m tile implies |
| ORRA-1345_BookIsland_EndSeats | PASS | 54304 | 3 | 2.53 x 0.83 x 1.24 |  |
| ORRA-1346_YardBell_TwoHorns | WARN | 17682 | 7 | 1.32 x 0.96 x 2.78 | WARN `texel_density`: M_BM_RopeFibre: 2.66x the density its 0.125 m tile implies |
| ORRA-1347_HallCoatStand_TwoSides | PASS | 84100 | 3 | 2.53 x 0.84 x 1.83 |  |
| ORRA-1348_InkTray_TwentyFourWells | PASS | 23800 | 4 | 0.94 x 0.34 x 0.27 |  |
| ORRA-1349_FloorGlobe_SunLamp | PASS | 29268 | 5 | 1.83 x 1.21 x 1.54 |  |
| ORRA-1350_SlateTrolley_ClassSet | WARN | 23360 | 2 | 1.03 x 0.40 x 0.73 | WARN `texel_density`: M_BM_SchoolSlate: 2.27x the density its 1.6 m tile implies |
| ORRA-1351_ReceptionCounter_TwoPlaces | PASS | 64752 | 5 | 2.96 x 1.63 x 1.66 |  |
| ORRA-1352_ExaminationTable_HandWheel | PASS | 44706 | 5 | 1.80 x 1.36 x 1.18 |  |
| ORRA-1353_CurtainCubicle_CeilingRail | WARN | 40636 | 3 | 2.32 x 2.12 x 2.47 | WARN `pivot`: origin is 0.132 m outside the bounds |
| ORRA-1354_DispensaryCabinet_ThreeBays | PASS | 52002 | 2 | 2.38 x 0.98 x 1.65 |  |
| ORRA-1355_DrugJars_SteppedStand | PASS | 34752 | 3 | 1.36 x 0.63 x 0.76 |  |
| ORRA-1356_WashTrough_ThreePlaces | WARN | 25032 | 5 | 2.50 x 0.55 x 1.31 | WARN `pivot`: origin is 0.220 m outside the bounds |
| ORRA-1357_SpeakersPlatform_Railing | PASS | 35194 | 8 | 2.40 x 2.18 x 1.75 |  |
| ORRA-1358_TipSeatRow_Four | PASS | 27264 | 7 | 2.25 x 0.65 x 0.95 |  |
| ORRA-1359_NoticeWall_ThreeBays | PASS | 72250 | 6 | 2.98 x 0.80 x 2.25 |  |
| ORRA-1360_ReadingTable_EightPlaces | PASS | 36488 | 6 | 3.70 x 1.36 x 1.39 |  |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SchoolSlate`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StudyGlobe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
