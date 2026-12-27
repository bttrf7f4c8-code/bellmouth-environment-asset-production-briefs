# Validation: Batch_058

69 assets re-imported in Blender 5.2.6 LTS: **42 pass, 27 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1801_BoxBed_SageCurtain | WARN | 32616 | 8 | 2.23 x 1.05 x 2.12 | WARN `texel_density`: M_BM_RopeFibre: 3.18x the density its 0.125 m tile implies |
| ORRA-1801_BoxBed_Bedding | WARN | 27436 | 1 | 1.92 x 0.88 x 0.37 | WARN `uv_area`: 288 of 27436 triangles (1.05%) have no UV area |
| ORRA-1802_PaddedBed_RoundHead | PASS | 25904 | 4 | 2.09 x 1.56 x 1.20 |  |
| ORRA-1802_PaddedBed_Bedding | WARN | 59900 | 1 | 2.00 x 1.57 x 0.54 | WARN `uv_area`: 976 of 59900 triangles (1.63%) have no UV area |
| ORRA-1803_FoldedMat_PillowTied | PASS | 20456 | 2 | 0.76 x 0.74 x 0.41 |  |
| ORRA-1804_QuiltStand_ThreeThrows | PASS | 13056 | 3 | 0.89 x 0.39 x 0.98 |  |
| ORRA-1805_PillowPair_Frilled | PASS | 20120 | 2 | 0.79 x 0.56 x 0.31 |  |
| ORRA-1806_CurtainWardrobe_ArchedTop | WARN | 55340 | 2 | 1.20 x 0.65 x 2.11 | WARN `texel_density`: M_BM_RopeFibre: 2.99x the density its 0.125 m tile implies |
| ORRA-1807_BowChest_LinenRunner | WARN | 20536 | 2 | 1.09 x 0.67 x 1.22 | WARN `texel_density`: M_BM_MirrorSilvered: 4.54x the density its 1.0 m tile implies |
| ORRA-1808_RoundTable_ClothToFloor | PASS | 44620 | 1 | 0.92 x 0.91 x 0.70 |  |
| ORRA-1809_Hassock_PlaitedWool | PASS | 39596 | 1 | 0.45 x 0.47 x 0.39 |  |
| ORRA-1810_PaddedChair_BalloonBack | PASS | 22428 | 3 | 0.51 x 0.58 x 0.95 |  |
| ORRA-1811_BayCushion_TwoBolsters | PASS | 35688 | 2 | 1.60 x 0.50 x 0.47 |  |
| ORRA-1812_CurtainedBookcase_LatticeDoors | WARN | 39920 | 2 | 1.02 x 0.37 x 1.94 | WARN `texel_density`: M_BM_BarkFissured: 2.71x the density its 1.0 m tile implies |
| ORRA-1812_CurtainedBookcase_Door | PASS | 8196 | 1 | 0.44 x 0.05 x 0.62 |  |
| ORRA-1813_ClothScreen_ArchedLeaves | PASS | 28788 | 3 | 1.48 x 0.33 x 1.74 |  |
| ORRA-1814_LayeredCurtain_ScallopedSwag | WARN | 60124 | 1 | 1.97 x 0.18 x 2.46 | WARN `pivot`: origin is 0.024 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.92x the density its 0.125 m tile implies |
| ORRA-1815_QuiltedDoorCurtain_SwingArm | WARN | 29378 | 0 | 1.32 x 0.14 x 2.39 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-1816_HalfMoonRug_DeepPile | PASS | 11880 | 0 | 1.35 x 0.68 x 0.03 |  |
| ORRA-1817_PosyBowl_SoftFlowers | WARN | 5734 | 1 | 0.33 x 0.33 x 0.26 | WARN `uv_area`: 110 of 5734 triangles (1.92%) have no UV area |
| ORRA-1818_WovenView_LinenMount | WARN | 8572 | 0 | 0.63 x 0.04 x 0.76 | WARN `uv_area`: 272 of 8572 triangles (3.17%) have no UV area<br>WARN `texel_density`: M_BM_LinenOat: 2.16x the density its 1.0 m tile implies |
| ORRA-1819_PegRail_PaddedHangers | PASS | 18278 | 1 | 1.61 x 0.13 x 0.89 |  |
| ORRA-1820_LinedHamper_PaddedLid | PASS | 64848 | 2 | 0.62 x 0.74 x 1.05 |  |
| ORRA-2301_SleptBed_BedsideRail | PASS | 15406 | 3 | 2.06 x 1.16 x 0.98 |  |
| ORRA-2301_SleptBed_Bedding | PASS | 46836 | 1 | 1.91 x 1.00 x 0.32 |  |
| ORRA-2302_SharedBed_BenchAtFoot | PASS | 23668 | 5 | 2.53 x 1.59 x 1.31 |  |
| ORRA-2302_SharedBed_Bedding | PASS | 74292 | 1 | 1.97 x 1.62 x 0.37 |  |
| ORRA-2303_MatOnFloor_SleptIn | PASS | 46936 | 1 | 1.90 x 1.53 x 0.23 |  |
| ORRA-2304_BlanketPile_Rumpled | PASS | 22064 | 2 | 0.91 x 0.74 x 0.36 |  |
| ORRA-2305_DentedPillow_SlippedCase | PASS | 23020 | 1 | 0.86 x 0.58 x 0.17 |  |
| ORRA-2306_OpenWardrobe_ClothesHung | PASS | 29216 | 6 | 1.14 x 1.03 x 2.15 |  |
| ORRA-2306_OpenWardrobe_Door | WARN | 1148 | 1 | 0.47 x 0.08 x 1.50 | WARN `uv_area`: 6 of 1148 triangles (0.52%) have no UV area |
| ORRA-2307_UsedChest_ThreeAjar | WARN | 22904 | 2 | 0.95 x 0.67 x 1.18 | WARN `texel_density`: M_BM_MirrorSilvered: 8.82x the density its 1.0 m tile implies |
| ORRA-2308_NightTable_LampAndBook | PASS | 10394 | 2 | 0.44 x 0.56 x 0.95 |  |
| ORRA-2309_SaggedStool_PolishedRungs | PASS | 19074 | 1 | 0.42 x 0.35 x 0.46 |  |
| ORRA-2310_PushedChair_ApronOnBack | PASS | 19568 | 4 | 0.58 x 0.51 x 0.78 |  |
| ORRA-2311_SatInCushion_TwoHollows | PASS | 23260 | 1 | 1.45 x 0.50 x 0.29 |  |
| ORRA-2312_StepShelf_DailyBooks | WARN | 19301 | 3 | 1.14 x 0.32 x 1.63 | WARN `texel_density`: M_BM_BarkFissured: 2.5x the density its 1.0 m tile implies |
| ORRA-2313_DressingScreen_ClothesOver | PASS | 31720 | 3 | 1.40 x 0.31 x 1.67 |  |
| ORRA-2314_HalfDrawnCurtain_BentRod | PASS | 16712 | 0 | 1.39 x 0.12 x 1.52 |  |
| ORRA-2315_HookedDoorCloth_PaintedEdge | WARN | 40422 | 0 | 1.36 x 0.12 x 2.32 | WARN `pivot`: origin is 0.029 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.63x the density its 0.125 m tile implies |
| ORRA-2316_WornRug_CurledCorner | PASS | 17158 | 0 | 2.03 x 1.21 x 0.14 |  |
| ORRA-2317_JugVase_FallenPetals | WARN | 5796 | 1 | 0.41 x 0.40 x 0.46 | WARN `uv_area`: 30 of 5796 triangles (0.52%) have no UV area |
| ORRA-2318_LedgePictures_PostcardsTucked | WARN | 3128 | 1 | 0.92 x 0.11 x 0.41 | WARN `uv_area`: 80 of 3128 triangles (2.56%) have no UV area |
| ORRA-2319_LoadedHooks_CoatsAndUmbrella | PASS | 26800 | 1 | 1.70 x 0.24 x 1.08 |  |
| ORRA-2320_FullHamper_LidLeaning | PASS | 80512 | 1 | 0.96 x 0.61 x 0.72 |  |
| ORRA-2801_SplicedBed_RopeLaced | WARN | 18790 | 3 | 2.04 x 0.96 x 0.99 | WARN `texel_density`: M_BM_RopeFibre: 3.08x the density its 0.125 m tile implies |
| ORRA-2801_SplicedBed_Bedding | PASS | 56248 | 1 | 1.89 x 0.91 x 0.31 |  |
| ORRA-2802_FourBoardBed_IronCorners | PASS | 12700 | 3 | 2.10 x 1.50 x 0.88 |  |
| ORRA-2802_FourBoardBed_Bedding | PASS | 72388 | 1 | 2.00 x 1.53 x 0.33 |  |
| ORRA-2803_PatchedMat_CordBound | WARN | 29620 | 1 | 1.59 x 0.83 x 0.20 | WARN `texel_density`: M_BM_RopeFibre: 3.28x the density its 0.125 m tile implies |
| ORRA-2804_DarnedBlankets_PatchedFold | PASS | 24232 | 1 | 0.81 x 0.58 x 0.33 |  |
| ORRA-2805_TickingPillow_SquarePatch | PASS | 12736 | 1 | 0.64 x 0.50 x 0.18 |  |
| ORRA-2806_PlankWardrobe_OddDoor | PASS | 22736 | 5 | 1.18 x 0.56 x 1.86 |  |
| ORRA-2806_PlankWardrobe_Door | PASS | 2000 | 1 | 0.48 x 0.09 x 1.53 |  |
| ORRA-2807_RopePullChest_NewDrawer | WARN | 13424 | 1 | 1.00 x 0.65 x 1.06 | WARN `texel_density`: M_BM_RopeFibre: 3.05x the density its 0.125 m tile implies |
| ORRA-2808_SplintedTable_KeyedTop | WARN | 5284 | 5 | 0.85 x 0.49 x 0.74 | WARN `texel_density`: M_BM_RopeFibre: 4.52x the density its 0.125 m tile implies |
| ORRA-2809_RewovenStool_TwoCords | WARN | 61378 | 1 | 0.46 x 0.43 x 0.47 | WARN `texel_density`: M_BM_RopeFibre: 3.85x the density its 0.125 m tile implies |
| ORRA-2810_BracketedChair_NewBackLeg | WARN | 6206 | 2 | 0.46 x 0.54 x 0.92 | WARN `texel_density`: M_BM_RopeFibre: 4.52x the density its 0.125 m tile implies |
| ORRA-2811_PiecedCushion_LeatherEnds | PASS | 24410 | 1 | 1.24 x 0.60 x 0.11 |  |
| ORRA-2812_ProppedShelf_SisteredBoards | PASS | 46636 | 8 | 1.11 x 0.29 x 1.75 |  |
| ORRA-2813_PatchedScreen_SailclothLeaf | WARN | 19280 | 3 | 1.42 x 0.28 x 1.62 | WARN `texel_density`: M_BM_RopeFibre: 3.21x the density its 0.125 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 1.53% of corners oppose their face |
| ORRA-2814_LetDownCurtain_BranchPole | PASS | 28188 | 0 | 1.56 x 0.13 x 1.63 |  |
| ORRA-2815_SailclothDoor_Rehung | WARN | 44656 | 1 | 1.26 x 0.10 x 2.31 | WARN `pivot`: origin is 0.038 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.72x the density its 0.125 m tile implies |
| ORRA-2816_PatchedRug_NewBinding | PASS | 46672 | 0 | 1.93 x 1.29 x 0.02 |  |
| ORRA-2817_RivetedVase_SeedHeads | PASS | 6425 | 1 | 0.23 x 0.23 x 0.63 |  |
| ORRA-2818_OldView_MendedFrame | WARN | 1196 | 0 | 0.74 x 0.05 x 0.73 | WARN `uv_area`: 8 of 1196 triangles (0.67%) have no UV area |
| ORRA-2819_OldPegBoard_MixedHooks | WARN | 9686 | 0 | 1.16 x 0.12 x 0.63 | WARN `texel_density`: M_BM_RopeFibre: 3.48x the density its 0.125 m tile implies |
| ORRA-2820_CanePatchedHamper_LeatherHinge | WARN | 82900 | 1 | 0.72 x 0.47 x 0.61 | WARN `texel_density`: M_BM_RopeFibre: 2.48x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic_LeafGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_SlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber_Scrubbed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Washed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenSprig`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MirrorSilvered`: BC, N, ORM at 512 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedCoast`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedOld`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedScreen`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedSmall`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_QuiltPatch`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedBlue`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedOchre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedRed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RugPile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RugPile_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RugPile_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RugTideLines`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RugWalked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RushCord`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolCheck`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WovenView`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
