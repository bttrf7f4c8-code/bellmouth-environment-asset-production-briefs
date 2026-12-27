# Validation: Batch_066

114 assets re-imported in Blender 5.2.6 LTS: **91 pass, 23 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1981_WelcomeBench_ShakeRoof | PASS | 30974 | 5 | 3.43 x 1.81 x 2.92 |  |
| ORRA-1981_WelcomeBench_Blank | PASS | 25410 | 5 | 3.36 x 1.81 x 2.92 |  |
| ORRA-1982_CooperativeHanger_BrassLetters | PASS | 20800 | 1 | 2.56 x 0.08 x 0.84 |  |
| ORRA-1982_CooperativeHanger_Blank | PASS | 9920 | 1 | 2.56 x 0.08 x 0.84 |  |
| ORRA-1983_MarketArrow_StripedAwning | PASS | 7456 | 2 | 1.38 x 0.48 x 0.76 |  |
| ORRA-1983_MarketArrow_Blank | PASS | 5596 | 2 | 1.38 x 0.48 x 0.76 |  |
| ORRA-1984_CrossingNiche_GlazedBridge | PASS | 21428 | 5 | 1.69 x 1.01 x 1.91 |  |
| ORRA-1984_CrossingNiche_Blank | PASS | 17392 | 5 | 1.69 x 1.01 x 1.91 |  |
| ORRA-1985_FarmPost_ThatchedHat | WARN | 16476 | 4 | 1.16 x 1.01 x 2.70 | WARN `texel_density`: M_BM_RopeFibre: 3.02x the density its 0.125 m tile implies |
| ORRA-1986_TrailTent_ShakeSides | WARN | 14796 | 4 | 2.29 x 1.12 x 2.45 | WARN `texel_density`: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies |
| ORRA-1987_LanternNumber_StoneShelf | PASS | 4848 | 4 | 0.66 x 0.37 x 0.56 |  |
| ORRA-1987_LanternNumber_Blank | PASS | 4384 | 4 | 0.66 x 0.37 x 0.56 |  |
| ORRA-1988_MapCabinet_TwoDoors | PASS | 24788 | 3 | 1.89 x 0.70 x 1.05 |  |
| ORRA-1988_MapCabinet_Empty | PASS | 24776 | 3 | 1.89 x 0.70 x 1.05 |  |
| ORRA-1988_MapCabinet_MapSheet | WARN | 12 | 0 | 1.10 x 0.01 x 0.70 | WARN `pivot`: origin is 0.020 m outside the bounds |
| ORRA-1989_BerthRoundel_PipeHung | PASS | 21860 | 2 | 0.56 x 0.59 x 1.07 |  |
| ORRA-1989_BerthRoundel_Blank | PASS | 21020 | 2 | 0.56 x 0.59 x 1.07 |  |
| ORRA-1990_FerryCase_SlidingGlass | PASS | 19872 | 3 | 1.68 x 0.19 x 1.32 |  |
| ORRA-1991_ClinicShell_CopperHood | PASS | 19044 | 2 | 0.87 x 0.41 x 1.11 |  |
| ORRA-1991_ClinicShell_Blank | PASS | 16576 | 2 | 0.87 x 0.41 x 1.11 |  |
| ORRA-1992_SchoolPorch_LetterBlocks | PASS | 20846 | 5 | 2.74 x 0.98 x 1.67 |  |
| ORRA-1992_SchoolPorch_Blank | PASS | 18930 | 5 | 2.75 x 0.98 x 1.67 |  |
| ORRA-1993_LibraryFanlight_GiltLetters | PASS | 11636 | 1 | 1.44 x 0.12 x 0.72 |  |
| ORRA-1993_LibraryFanlight_Blank | PASS | 9548 | 1 | 1.44 x 0.12 x 0.72 |  |
| ORRA-1994_CraftsShadowBox_RealTools | WARN | 8952 | 2 | 0.93 x 0.25 x 1.06 | WARN `texel_density`: M_BM_DyedClothAtlas: 4.32x the density its 1.0 m tile implies |
| ORRA-1995_WaterNiche_CopperDrop | PASS | 16612 | 5 | 0.83 x 0.47 x 1.27 |  |
| ORRA-1996_VergeHurdle_WovenArc | WARN | 33040 | 4 | 2.17 x 0.70 x 1.19 | WARN `texel_density`: M_BM_RopeFibre: 3.84x the density its 0.125 m tile implies |
| ORRA-1997_ClosureRoller_ThreeSided | PASS | 7104 | 2 | 0.88 x 0.48 x 0.52 |  |
| ORRA-1997_ClosureRoller_Housing | PASS | 3216 | 2 | 0.84 x 0.48 x 0.52 |  |
| ORRA-1997_ClosureRoller_Board | WARN | 3888 | 1 | 0.83 x 0.18 x 0.20 | WARN `pivot`: origin is 0.047 m outside the bounds |
| ORRA-1997_ClosureRoller_BoardBlank | WARN | 1996 | 1 | 0.83 x 0.17 x 0.20 | WARN `pivot`: origin is 0.047 m outside the bounds |
| ORRA-1998_PlotDesk_CopperLid | PASS | 7082 | 4 | 0.84 x 0.74 x 1.63 |  |
| ORRA-1998_PlotDesk_Blank | PASS | 6618 | 4 | 0.85 x 0.64 x 1.63 |  |
| ORRA-1999_MeridianVault_AngleInstrument | WARN | 14932 | 4 | 1.05 x 0.78 x 1.92 | WARN `degenerate_triangles`: 2 of 14932 triangles have (near) zero area |
| ORRA-1999_MeridianVault_Blank | WARN | 11652 | 4 | 1.01 x 0.74 x 1.91 | WARN `degenerate_triangles`: 2 of 11652 triangles have (near) zero area |
| ORRA-2000_HallBanner_Crossbar | PASS | 15382 | 2 | 2.10 x 0.21 x 1.34 |  |
| ORRA-2000_HallBanner_BracketOnly | PASS | 4496 | 1 | 2.10 x 0.21 x 0.74 |  |
| ORRA-2000_HallBanner_FlatCloth | PASS | 4136 | 0 | 1.65 x 0.00 x 1.10 |  |
| ORRA-2481_WelcomeWall_OpenLetters | WARN | 20724 | 2 | 3.84 x 1.09 x 1.36 | WARN `texel_density`: M_BM_JointGrit: 0.333x the density its 1.0 m tile implies |
| ORRA-2481_WelcomeWall_Blank | WARN | 15912 | 1 | 3.77 x 1.04 x 1.00 | WARN `texel_density`: M_BM_JointGrit: 0.333x the density its 1.0 m tile implies |
| ORRA-2482_CooperativeSlats_IronFish | PASS | 11232 | 2 | 1.72 x 0.15 x 0.86 |  |
| ORRA-2482_CooperativeSlats_Blank | PASS | 5792 | 2 | 1.72 x 0.15 x 0.86 |  |
| ORRA-2483_MarketBars_OpenArrow | PASS | 10262 | 5 | 1.63 x 0.73 x 3.09 |  |
| ORRA-2483_MarketBars_Blank | PASS | 7918 | 5 | 1.64 x 0.66 x 3.09 |  |
| ORRA-2484_CrossingCutwater_LevelMarks | PASS | 17170 | 1 | 1.29 x 1.40 x 1.31 |  |
| ORRA-2484_CrossingCutwater_Blank | PASS | 13134 | 1 | 1.24 x 1.39 x 1.31 |  |
| ORRA-2485_FarmHoleStone_IronArrows | PASS | 7840 | 2 | 1.13 x 0.89 x 1.32 |  |
| ORRA-2486_TrailTripod_SlungStone | PASS | 13430 | 5 | 2.12 x 1.70 x 2.62 |  |
| ORRA-2487_LaneCornerStone_LeadPlates | PASS | 5934 | 1 | 0.69 x 0.67 x 1.23 |  |
| ORRA-2487_LaneCornerStone_Blank | PASS | 5014 | 1 | 0.70 x 0.68 x 1.23 |  |
| ORRA-2488_ReliefTable_CastCoast | PASS | 16664 | 3 | 1.17 x 1.20 x 1.02 |  |
| ORRA-2488_ReliefTable_WithoutPlate | PASS | 5124 | 3 | 1.18 x 1.22 x 0.94 |  |
| ORRA-2488_ReliefTable_Plate | PASS | 11204 | 1 | 1.04 x 1.04 x 0.08 |  |
| ORRA-2489_BerthPileCap_FourNumbers | PASS | 8230 | 3 | 0.42 x 0.46 x 1.93 |  |
| ORRA-2489_BerthPileCap_Blank | PASS | 5574 | 3 | 0.42 x 0.46 x 1.93 |  |
| ORRA-2490_FerrySlates_WiredFrame | PASS | 12842 | 4 | 1.38 x 0.79 x 2.04 |  |
| ORRA-2491_ClinicSpringStand_Enamel | PASS | 11772 | 2 | 0.78 x 0.48 x 1.15 |  |
| ORRA-2491_ClinicSpringStand_Blank | PASS | 9540 | 2 | 0.78 x 0.48 x 1.15 |  |
| ORRA-2492_SchoolPinwheel_BlockPost | PASS | 15246 | 4 | 0.78 x 0.70 x 2.83 |  |
| ORRA-2492_SchoolPinwheel_Post | PASS | 11470 | 3 | 0.85 x 0.74 x 2.71 |  |
| ORRA-2492_SchoolPinwheel_PostBlank | PASS | 7638 | 3 | 0.89 x 0.75 x 2.71 |  |
| ORRA-2492_SchoolPinwheel_Wheel | PASS | 3776 | 1 | 0.62 x 0.05 x 0.62 |  |
| ORRA-2493_LibraryStoneBook_LeadLines | PASS | 12222 | 3 | 1.35 x 0.87 x 0.99 |  |
| ORRA-2493_LibraryStoneBook_Blank | PASS | 10134 | 3 | 1.25 x 0.84 x 0.99 |  |
| ORRA-2494_CraftsOpenWheel_WallBolts | PASS | 5040 | 5 | 0.98 x 0.14 x 0.97 |  |
| ORRA-2495_WaterPavingMark_BronzeDrop | PASS | 7046 | 1 | 1.12 x 1.12 x 0.16 |  |
| ORRA-2496_VergeChain_BronzeLeaf | PASS | 12240 | 5 | 3.24 x 1.16 x 0.72 |  |
| ORRA-2497_ClosureGrid_Sandbags | WARN | 29412 | 3 | 2.19 x 0.85 x 1.28 | WARN `texel_density`: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies |
| ORRA-2497_ClosureGrid_NoEntry | WARN | 28024 | 3 | 2.19 x 0.85 x 1.28 | WARN `texel_density`: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies |
| ORRA-2498_PlotCairn_RedPennant | PASS | 12364 | 4 | 1.21 x 1.19 x 1.94 |  |
| ORRA-2498_PlotCairn_Blank | PASS | 11900 | 4 | 1.19 x 1.21 x 1.94 |  |
| ORRA-2499_MeridianMast_WindCups | WARN | 14510 | 6 | 2.69 x 2.51 x 3.67 | WARN `degenerate_triangles`: 2 of 14510 triangles have (near) zero area |
| ORRA-2499_MeridianMast_WithoutCups | WARN | 11534 | 6 | 2.67 x 2.51 x 3.62 | WARN `degenerate_triangles`: 2 of 11534 triangles have (near) zero area |
| ORRA-2499_MeridianMast_WithoutCupsBlank | WARN | 9378 | 6 | 2.67 x 2.52 x 3.62 | WARN `degenerate_triangles`: 2 of 9378 triangles have (near) zero area |
| ORRA-2499_MeridianMast_Cups | PASS | 2976 | 1 | 0.40 x 0.44 x 0.11 |  |
| ORRA-2500_QuayFlag_TornEdge | WARN | 15148 | 6 | 3.63 x 3.19 x 6.62 | WARN `texel_density`: M_BM_RopeFibre: 3.23x the density its 0.125 m tile implies |
| ORRA-2500_QuayFlag_PoleOnly | WARN | 7912 | 6 | 2.66 x 3.19 x 6.61 | WARN `texel_density`: M_BM_RopeFibre: 3.23x the density its 0.125 m tile implies |
| ORRA-2500_QuayFlag_TornCloth | PASS | 6596 | 0 | 2.11 x 0.07 x 1.40 |  |
| ORRA-2981_WelcomeStele_RenewedCourse | PASS | 17706 | 3 | 2.21 x 1.31 x 2.13 |  |
| ORRA-2981_WelcomeStele_Blank | PASS | 12142 | 3 | 2.22 x 1.25 x 2.13 |  |
| ORRA-2982_CooperativeTransom_NewPlank | PASS | 17092 | 1 | 2.15 x 0.13 x 0.97 |  |
| ORRA-2982_CooperativeTransom_Blank | PASS | 11652 | 1 | 2.15 x 0.13 x 0.97 |  |
| ORRA-2983_MarketPost_ScarfedFoot | PASS | 10162 | 3 | 1.77 x 0.74 x 2.87 |  |
| ORRA-2983_MarketPost_Blank | PASS | 6442 | 3 | 1.72 x 0.72 x 2.87 |  |
| ORRA-2984_CrossingStone_CrampedBreak | PASS | 11462 | 2 | 1.59 x 0.87 x 1.40 |  |
| ORRA-2984_CrossingStone_Blank | PASS | 7426 | 2 | 1.64 x 0.90 x 1.39 |  |
| ORRA-2985_FarmGatepost_NewBoards | PASS | 7034 | 2 | 1.26 x 1.03 x 1.86 |  |
| ORRA-2986_TrailPost_OldPaintBands | PASS | 13190 | 2 | 0.82 x 0.83 x 1.64 |  |
| ORRA-2987_LaneTiles_OddPair | PASS | 7948 | 1 | 0.42 x 0.04 x 0.36 |  |
| ORRA-2987_LaneTiles_Blank | PASS | 7484 | 1 | 0.42 x 0.04 x 0.36 |  |
| ORRA-2988_MapStand_PatchedRoof | PASS | 12890 | 4 | 2.29 x 1.39 x 2.46 |  |
| ORRA-2988_MapStand_WithoutSheet | PASS | 12878 | 4 | 2.30 x 1.40 x 2.46 |  |
| ORRA-2989_BerthPlanks_Renumbered | PASS | 5460 | 1 | 0.94 x 0.09 x 0.56 |  |
| ORRA-2989_BerthPlanks_Blank | PASS | 4628 | 1 | 0.94 x 0.09 x 0.56 |  |
| ORRA-2990_FerryStand_RenewedFields | PASS | 18290 | 4 | 1.78 x 0.66 x 2.54 |  |
| ORRA-2990_FerryStand_Blank | PASS | 15174 | 4 | 1.83 x 0.68 x 2.54 |  |
| ORRA-2991_ClinicShutter_HoursPanel | PASS | 6524 | 1 | 0.61 x 0.08 x 1.36 |  |
| ORRA-2991_ClinicShutter_Blank | PASS | 5408 | 1 | 0.61 x 0.08 x 1.36 |  |
| ORRA-2992_SchoolLetters_SixMaterials | PASS | 6326 | 1 | 2.30 x 0.08 x 0.74 |  |
| ORRA-2992_SchoolLetters_Blank | PASS | 4356 | 1 | 2.30 x 0.06 x 0.73 |  |
| ORRA-2993_LibraryBook_KeyedBoard | PASS | 12592 | 3 | 0.07 x 1.17 x 0.96 |  |
| ORRA-2993_LibraryBook_Blank | PASS | 8416 | 3 | 0.07 x 1.17 x 0.96 |  |
| ORRA-2994_CraftsWheel_RecastSegment | PASS | 3952 | 1 | 0.93 x 0.17 x 0.93 |  |
| ORRA-2995_WaterDrop_PatchedCopper | PASS | 15046 | 3 | 0.96 x 0.85 x 2.15 |  |
| ORRA-2996_VergeHoops_SplicedWillow | WARN | 10734 | 2 | 2.18 x 0.53 x 0.80 | WARN `texel_density`: M_BM_RopeFibre: 4.49x the density its 0.125 m tile implies |
| ORRA-2997_ClosureDoor_LeaningLeaf | PASS | 8444 | 2 | 0.93 x 0.92 x 1.77 |  |
| ORRA-2997_ClosureDoor_NoEntry | PASS | 7056 | 2 | 0.93 x 0.92 x 1.78 |  |
| ORRA-2998_PlotStone_NewNumberPlate | PASS | 7288 | 2 | 1.10 x 1.00 x 1.13 |  |
| ORRA-2998_PlotStone_Blank | PASS | 5776 | 2 | 1.14 x 0.90 x 1.13 |  |
| ORRA-2999_MeridianPillar_BronzeCollar | WARN | 11874 | 3 | 1.58 x 1.54 x 2.31 | WARN `degenerate_triangles`: 2 of 11874 triangles have (near) zero area |
| ORRA-2999_MeridianPillar_Blank | WARN | 9718 | 3 | 1.56 x 1.55 x 2.31 | WARN `degenerate_triangles`: 2 of 9718 triangles have (near) zero area |
| ORRA-3000_PatchedFlag_ScarfedPole | WARN | 24692 | 3 | 2.10 x 0.92 x 4.89 | WARN `texel_density`: M_BM_RopeFibre: 3.52x the density its 0.125 m tile implies |
| ORRA-3000_PatchedFlag_PoleOnly | WARN | 4732 | 3 | 1.00 x 0.88 x 4.89 | WARN `texel_density`: M_BM_RopeFibre: 3.52x the density its 0.125 m tile implies |
| ORRA-3000_PatchedFlag_ClothOnly | PASS | 19480 | 0 | 1.65 x 0.01 x 1.10 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CivicFlag`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStripedYellow`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic_LeafGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_SlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_White`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintRusted`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Washed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MapSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedOchre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedRed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_Tarred`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SignField`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SignPaintBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SignPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
