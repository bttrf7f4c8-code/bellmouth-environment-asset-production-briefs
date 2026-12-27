# Validation: Batch_061

60 assets re-imported in Blender 5.2.6 LTS: **41 pass, 19 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1841_FacingDesks_SharedTrough | PASS | 26512 | 5 | 1.35 x 1.17 x 0.94 |  |
| ORRA-1842_ChairPair_JacketAndBooks | WARN | 19110 | 5 | 1.15 x 0.60 x 0.78 | WARN `texel_density`: M_BM_FoodSkins: 2.69x the density its 1.0 m tile implies |
| ORRA-1843_MarkingDesk_SideReturn | WARN | 56458 | 8 | 2.02 x 1.41 x 1.19 | WARN `texel_density`: M_BM_FoodSkins: 2.54x the density its 1.0 m tile implies |
| ORRA-1844_WallBoard_LessonAndChart | WARN | 13276 | 3 | 2.60 x 0.12 x 1.22 | WARN `texel_density`: M_BM_SlateLessons: 0.373x the density its 1.8 m tile implies |
| ORRA-1845_SortingCubby_BookTrolley | WARN | 75481 | 2 | 1.35 x 1.24 x 1.45 | WARN `uv_area`: 404 of 75481 triangles (0.54%) have no UV area<br>WARN `texel_density`: M_BM_NoticePaper_Sage: 8.69x the density its 0.6 m tile implies |
| ORRA-1846_BellHouse_OnIronPost | WARN | 16620 | 5 | 0.66 x 0.66 x 3.72 | WARN `texel_density`: M_BM_RopeFibre: 2.91x the density its 0.125 m tile implies |
| ORRA-1847_WetDayRack_DripTray | PASS | 56436 | 3 | 1.97 x 0.67 x 1.70 |  |
| ORRA-1848_CopyPlace_HalfFilledSheet | PASS | 4134 | 4 | 0.58 x 0.45 x 0.08 |  |
| ORRA-1849_RouteGlobe_PinsAndThread | WARN | 9396 | 3 | 0.70 x 0.43 x 0.37 | WARN `texel_density`: M_BM_NoticePaper: 2.56x the density its 0.6 m tile implies; M_BM_DyedClothAtlas: 5.72x the density its 1.0 m tile implies |
| ORRA-1850_SlateBox_FiveSlates | PASS | 19784 | 4 | 0.72 x 0.41 x 0.31 |  |
| ORRA-1851_AdmissionCounter_QueueRail | PASS | 50100 | 5 | 2.25 x 1.55 x 1.17 |  |
| ORRA-1852_MadeCot_TrolleyAndStool | PASS | 84032 | 5 | 2.28 x 1.40 x 0.96 |  |
| ORRA-1853_WallArmCurtain_HalfDrawn | PASS | 44956 | 2 | 1.02 x 1.77 x 2.15 |  |
| ORRA-1854_DispensingCabinet_FlapDown | PASS | 59358 | 2 | 1.48 x 0.73 x 1.18 |  |
| ORRA-1855_DoseTray_FourCups | WARN | 10864 | 2 | 0.57 x 0.37 x 0.19 | WARN `texel_density`: M_BM_NoticePaper_Sage: 3.51x the density its 0.6 m tile implies; M_BM_NoticePaper_Buff: 3.51x the density its 0.6 m tile implies; M_BM_NoticePaper_Rose: 3.51x the density its 0.6 m tile implies |
| ORRA-1856_WashStand_TankAndTowels | PASS | 36872 | 6 | 0.83 x 0.51 x 1.46 |  |
| ORRA-1857_WingLectern_NotesAndWater | PASS | 27564 | 4 | 1.24 x 0.94 x 1.54 |  |
| ORRA-1858_BenchTrolley_SixFolded | PASS | 50404 | 5 | 1.77 x 1.62 x 0.99 |  |
| ORRA-1859_TownBoard_FourColumns | PASS | 20220 | 3 | 2.36 x 0.13 x 1.52 |  |
| ORRA-1860_ChartTable_DrawerOpen | PASS | 43664 | 5 | 1.68 x 1.68 x 1.39 |  |
| ORRA-2341_PedestalDesk_SwingSeat | WARN | 12088 | 4 | 0.96 x 0.89 x 0.91 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.09x the density its 1.0 m tile implies |
| ORRA-2342_BentHoopChair_KnittedPad | PASS | 10296 | 2 | 0.40 x 0.45 x 0.79 |  |
| ORRA-2343_RollTopDesk_HalfOpen | WARN | 49052 | 4 | 1.42 x 0.76 x 1.40 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.21x the density its 1.0 m tile implies; M_BM_StudyGlobe: 3.44x the density its 1.1 m tile implies |
| ORRA-2344_ClothLoopBoard_CrankStand | PASS | 15796 | 6 | 1.81 x 0.77 x 2.09 |  |
| ORRA-2345_SteppedCubby_BrassLabels | PASS | 54165 | 3 | 1.53 x 0.38 x 1.46 |  |
| ORRA-2346_BellTurret_CopperDome | PASS | 26156 | 3 | 1.12 x 1.18 x 2.47 |  |
| ORRA-2347_PictureHookRail_SixPlaces | PASS | 57516 | 3 | 1.72 x 0.24 x 1.10 |  |
| ORRA-2348_BrassInkstand_GlassWells | PASS | 5960 | 4 | 0.30 x 0.18 x 0.11 |  |
| ORRA-2349_FloorGlobe_BrassMeridian | PASS | 15976 | 4 | 0.64 x 0.65 x 1.23 |  |
| ORRA-2350_BeadSlate_BrassCorners | PASS | 12656 | 2 | 0.45 x 0.27 x 0.37 |  |
| ORRA-2351_RoundCounter_CreamTiles | PASS | 68062 | 14 | 2.65 x 1.19 x 1.46 |  |
| ORRA-2352_LeatherCouch_HeadRoll | PASS | 42208 | 3 | 2.01 x 1.11 x 0.69 |  |
| ORRA-2353_HalfRoundScreen_BrassRail | PASS | 31120 | 9 | 2.41 x 1.78 x 2.08 |  |
| ORRA-2354_MirrorCabinet_GlassShelf | PASS | 13996 | 1 | 0.68 x 0.23 x 1.29 |  |
| ORRA-2355_BottleRack_EightHoles | PASS | 16744 | 2 | 0.64 x 0.20 x 0.34 |  |
| ORRA-2356_PedalBasin_CopperPipes | PASS | 14004 | 4 | 0.84 x 0.53 x 1.27 |  |
| ORRA-2357_ColumnLectern_BrassRail | PASS | 9184 | 4 | 0.66 x 0.66 x 1.23 |  |
| ORRA-2358_BackrestBench_IronCross | PASS | 27096 | 4 | 1.60 x 0.95 x 0.91 |  |
| ORRA-2359_RoofedNoticeBoard_TwoPosts | PASS | 25384 | 4 | 2.28 x 0.87 x 2.48 |  |
| ORRA-2360_RotundaTable_BookcaseCentre | PASS | 23176 | 5 | 2.11 x 2.12 x 1.46 |  |
| ORRA-2841_PlankDesk_NewSeatBoard | PASS | 29188 | 5 | 1.85 x 0.96 x 0.72 |  |
| ORRA-2842_LadderChair_StrapSeat | WARN | 12610 | 2 | 0.44 x 0.44 x 0.88 | WARN `texel_density`: M_BM_BrassAged: 0.485x the density its 0.5 m tile implies |
| ORRA-2843_HighDesk_MendedLid | PASS | 24472 | 3 | 0.94 x 1.08 x 1.23 |  |
| ORRA-2844_PatchedBoard_ThreeSlates | WARN | 16236 | 2 | 1.92 x 0.13 x 1.35 | WARN `texel_density`: M_BM_SlateLessons: 0.435x the density its 1.8 m tile implies; M_BM_RopeFibre: 3.05x the density its 0.125 m tile implies |
| ORRA-2845_CrateCubby_Bolted | WARN | 75080 | 2 | 1.74 x 0.36 x 1.13 | WARN `texel_density`: M_BM_FoodSkins: 2.69x the density its 1.0 m tile implies |
| ORRA-2846_BellBracket_SplicedBeam | WARN | 33980 | 4 | 0.72 x 0.92 x 1.68 | WARN `texel_density`: M_BM_RopeFibre: 2.79x the density its 0.125 m tile implies |
| ORRA-2847_OddPegBoard_NewThird | WARN | 16412 | 3 | 1.72 x 0.22 x 0.84 | WARN `texel_density`: M_BM_RopeFibre: 3.59x the density its 0.125 m tile implies |
| ORRA-2848_MendedInkpot_BoundQuill | PASS | 11176 | 3 | 0.38 x 0.38 x 0.13 |  |
| ORRA-2849_SplitGlobe_LeatherSeam | PASS | 10782 | 2 | 0.31 x 0.34 x 0.41 |  |
| ORRA-2850_SewnSlate_BranchFrame | PASS | 7828 | 2 | 0.41 x 0.32 x 0.36 |  |
| ORRA-2851_JoinedCounter_ThreeDoors | PASS | 55408 | 5 | 2.50 x 0.59 x 1.18 |  |
| ORRA-2852_TrestleCot_TwoLacings | WARN | 38566 | 3 | 1.96 x 0.76 x 0.57 | WARN `texel_density`: M_BM_RopeFibre: 4.15x the density its 0.125 m tile implies |
| ORRA-2853_RopeCurtain_LetDownCloth | WARN | 22496 | 5 | 2.38 x 0.72 x 2.03 | WARN `texel_density`: M_BM_RopeFibre: 3.05x the density its 0.125 m tile implies |
| ORRA-2854_TwoPartCabinet_BoardedDoor | PASS | 41384 | 2 | 0.96 x 0.54 x 1.82 |  |
| ORRA-2855_WillowCase_OddStoppers | WARN | 28890 | 2 | 0.45 x 0.23 x 0.44 | WARN `texel_density`: M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-2856_PatchedTrough_CordBoundPipe | PASS | 30492 | 8 | 1.74 x 0.58 x 1.43 |  |
| ORRA-2857_OldLectern_NewSlope | PASS | 10508 | 4 | 0.73 x 0.66 x 1.20 |  |
| ORRA-2858_MendedBench_OddHinges | WARN | 20252 | 3 | 1.62 x 0.31 x 0.51 | WARN `texel_density`: M_BM_RopeFibre: 3.15x the density its 0.125 m tile implies |
| ORRA-2859_PatchworkBoard_ThreeWoods | WARN | 10834 | 2 | 1.62 x 0.12 x 1.09 | WARN `texel_density`: M_BM_PrintedCharts: 2.36x the density its 1.2 m tile implies; M_BM_RopeFibre: 4.31x the density its 0.125 m tile implies |
| ORRA-2860_LibraryDesk_BootedLegs | PASS | 28408 | 7 | 2.31 x 0.90 x 1.20 |  |

## Batch-level

- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CopperPipe_SheetBrown`: BC, N, ORM at 512 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FlourHeap`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic_LeafGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_White`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Raw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Washed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MirrorSilvered`: BC, N, ORM at 512 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper_Buff`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper_Rose`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PrintedCharts`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedGreen`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedRed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_Tarred`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SlateLessons`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StudyGlobe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Charred`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolCheck`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Slate`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
