# Validation: Batch_035

46 assets re-imported in Blender 5.2.6 LTS: **28 pass, 18 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0801_CaptainBed_ThreeDrawers | PASS | 16162 | 4 | 2.00 x 1.04 x 1.03 |  |
| ORRA-0801_CaptainBed_Bedding | WARN | 14848 | 1 | 1.84 x 0.85 x 0.27 | WARN `uv_area`: 288 of 14848 triangles (1.94%) have no UV area |
| ORRA-0802_LoftBed_Ladder | PASS | 14948 | 10 | 2.13 x 2.06 x 2.49 |  |
| ORRA-0802_LoftBed_Bedding | WARN | 22476 | 1 | 1.94 x 1.39 x 0.30 | WARN `uv_area`: 352 of 22476 triangles (1.57%) have no UV area |
| ORRA-0803_UprightMat_ShoulderStrap | PASS | 8296 | 1 | 0.31 x 0.34 x 0.64 |  |
| ORRA-0804_BlanketLadder_TwoThrows | WARN | 7468 | 1 | 0.49 x 0.39 x 1.54 | WARN `pivot`: origin is 0.014 m outside the bounds |
| ORRA-0805_NeckRoll_TiedEnds | PASS | 8524 | 1 | 0.62 x 0.18 x 0.17 |  |
| ORRA-0806_CornerWardrobe_LouvredDoor | PASS | 6960 | 1 | 0.86 x 0.86 x 1.96 |  |
| ORRA-0807_TallChest_SixDrawers | PASS | 13016 | 1 | 0.52 x 0.54 x 1.35 |  |
| ORRA-0808_WallTable_FoldingLeaf | WARN | 2652 | 2 | 0.80 x 0.41 x 0.50 | WARN `pivot`: origin is 0.244 m outside the bounds |
| ORRA-0809_FoldingStool_LeatherStraps | PASS | 7428 | 1 | 0.40 x 0.37 x 0.44 |  |
| ORRA-0810_SpindleChair_ThreeLegs | PASS | 2912 | 2 | 0.44 x 0.53 x 0.89 |  |
| ORRA-0811_RoundSeatPad_TieOn | WARN | 6388 | 1 | 0.41 x 0.50 x 0.05 | WARN `uv_area`: 128 of 6372 triangles (2.01%) have no UV area<br>WARN `degenerate_triangles`: 16 of 6388 triangles have (near) zero area |
| ORRA-0812_HangingShelf_CurvedSides | WARN | 6052 | 1 | 0.68 x 0.20 x 0.62 | WARN `degenerate_triangles`: 4 of 6052 triangles have (near) zero area |
| ORRA-0813_ReedScreen_TwoLeaves | PASS | 25352 | 2 | 1.19 x 0.35 x 1.56 |  |
| ORRA-0814_HalfCurtain_BrassRod | PASS | 22352 | 0 | 1.10 x 0.08 x 0.66 |  |
| ORRA-0815_BeadStrips_NarrowDoor | WARN | 83704 | 0 | 0.94 x 0.06 x 1.93 | WARN `pivot`: origin is 0.160 m outside the bounds<br>WARN `uv_area`: 2820 of 83704 triangles (3.37%) have no UV area |
| ORRA-0816_RoundRug_BraidedCoil | WARN | 6828 | 0 | 1.11 x 1.10 x 0.02 | WARN `uv_area`: 192 of 6828 triangles (2.81%) have no UV area |
| ORRA-0817_WallVase_DriedTeasels | PASS | 8012 | 0 | 0.32 x 0.16 x 0.62 |  |
| ORRA-0818_SmallPictures_GroupOfFour | WARN | 2412 | 0 | 0.62 x 0.03 x 0.69 | WARN `uv_area`: 104 of 2412 triangles (4.31%) have no UV area |
| ORRA-0819_HookBoard_HatAndBag | PASS | 7098 | 0 | 0.68 x 0.16 x 0.81 |  |
| ORRA-0820_WallSack_IronHoop | PASS | 20640 | 0 | 0.42 x 0.43 x 0.71 |  |
| ORRA-1301_BunkBed_TwoBerths | PASS | 16426 | 6 | 2.02 x 0.96 x 1.86 |  |
| ORRA-1301_BunkBed_Bedding | WARN | 14272 | 1 | 1.85 x 0.84 x 0.25 | WARN `uv_area`: 272 of 14272 triangles (1.91%) have no UV area |
| ORRA-1302_FamilyBed_CurtainPosts | WARN | 48974 | 8 | 2.21 x 1.93 x 2.27 | WARN `texel_density`: M_BM_RopeFibre: 2.46x the density its 0.125 m tile implies |
| ORRA-1302_FamilyBed_Bedding | WARN | 34736 | 1 | 1.96 x 1.71 x 0.40 | WARN `uv_area`: 440 of 34736 triangles (1.27%) have no UV area |
| ORRA-1303_MatRack_FiveRolls | PASS | 32484 | 2 | 1.00 x 0.45 x 1.48 |  |
| ORRA-1304_BlanketCrate_TwoStacks | WARN | 28324 | 1 | 1.07 x 0.58 x 0.49 | WARN `texel_density`: M_BM_RopeFibre: 2.6x the density its 0.125 m tile implies |
| ORRA-1305_FloorCushions_PileOfThree | PASS | 16464 | 1 | 0.87 x 0.84 x 0.46 |  |
| ORRA-1306_FamilyWardrobe_ThreeBays | PASS | 76756 | 6 | 2.16 x 0.78 x 2.22 |  |
| ORRA-1306_FamilyWardrobe_Door | WARN | 2318 | 1 | 0.65 x 0.10 x 1.83 | WARN `texel_density`: M_BM_RopeFibre: 4.71x the density its 0.125 m tile implies |
| ORRA-1307_LowChest_NineDrawers | PASS | 22384 | 1 | 1.57 x 0.64 x 0.82 |  |
| ORRA-1308_LongSideTable_LowerShelf | PASS | 58696 | 2 | 1.72 x 0.47 x 0.80 |  |
| ORRA-1309_RushBench_TwoSeats | PASS | 28552 | 1 | 1.01 x 0.41 x 0.46 |  |
| ORRA-1310_RockingChair_LadderBack | PASS | 26920 | 3 | 0.64 x 0.97 x 1.17 |  |
| ORRA-1311_SettleCushions_SeatAndBack | PASS | 22716 | 2 | 1.52 x 0.53 x 0.63 |  |
| ORRA-1312_LibraryWall_ThreeBays | PASS | 40152 | 2 | 2.62 x 0.44 x 2.42 |  |
| ORRA-1312_LibraryWall_RollingLadder | PASS | 4356 | 1 | 0.49 x 0.59 x 2.24 |  |
| ORRA-1313_FiveLeafScreen_PaintedMarsh | PASS | 9442 | 5 | 2.40 x 0.28 x 1.78 |  |
| ORRA-1314_WideCurtain_Pelmet | PASS | 43552 | 0 | 2.77 x 0.22 x 2.53 |  |
| ORRA-1315_DoublePortiere_TiedBack | WARN | 36084 | 0 | 2.22 x 0.17 x 2.29 | WARN `texel_density`: M_BM_RopeFibre: 2.23x the density its 0.125 m tile implies |
| ORRA-1316_HallRug_ShellPattern | WARN | 22908 | 0 | 3.37 x 2.31 x 0.03 | WARN `uv_area`: 448 of 22908 triangles (1.96%) have no UV area |
| ORRA-1317_FloorJar_Branches | PASS | 7523 | 1 | 0.78 x 0.71 x 1.65 |  |
| ORRA-1318_Triptych_HarbourPanorama | WARN | 3576 | 0 | 2.73 x 0.04 x 0.97 | WARN `uv_area`: 24 of 3576 triangles (0.67%) have no UV area |
| ORRA-1319_HallStand_BenchAndHooks | PASS | 51324 | 5 | 1.41 x 0.44 x 2.19 |  |
| ORRA-1320_HamperTrolley_ThreeSacks | WARN | 63180 | 1 | 1.20 x 0.54 x 0.92 | WARN `texel_density`: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedPanorama`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedScreen`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedSmall`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_QuiltPatch`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RugBraided`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RugShells`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RushCord`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked_Reed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolCheck`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
