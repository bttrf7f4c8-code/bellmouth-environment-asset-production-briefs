# Validation: Batch_059

60 assets re-imported in Blender 5.2.6 LTS: **29 pass, 31 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1821_BenchInUse_PlaningStop | PASS | 36812 | 5 | 2.30 x 1.54 x 1.04 |  |
| ORRA-1822_ToolTrolley_FiveDrawers | PASS | 43788 | 3 | 0.91 x 0.73 x 0.99 |  |
| ORRA-1823_ShadowBoard_ThreeOut | WARN | 37872 | 2 | 1.52 x 0.11 x 1.23 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.84x the density its 1.0 m tile implies |
| ORRA-1824_FootClampSawbuck_LogInWork | WARN | 13186 | 4 | 1.77 x 1.06 x 1.18 | WARN `texel_density`: M_BM_RopeFibre: 2.81x the density its 0.125 m tile implies |
| ORRA-1825_StickeredStack_TwoBoardsMarked | PASS | 44770 | 4 | 2.76 x 1.98 x 0.55 |  |
| ORRA-1826_OffcutSling_RopeHandles | WARN | 13444 | 1 | 0.98 x 0.53 x 0.37 | WARN `texel_density`: M_BM_RopeFibre: 2.16x the density its 0.125 m tile implies |
| ORRA-1827_StepKiln_TwoChambers | PASS | 20314 | 5 | 4.52 x 2.76 x 2.68 |  |
| ORRA-1828_IronWheel_ThrowingBowl | PASS | 12634 | 5 | 1.14 x 1.27 x 0.84 |  |
| ORRA-1829_WareBoardRack_HalfFilled | PASS | 51084 | 4 | 1.77 x 0.79 x 1.65 |  |
| ORRA-1830_LowCuttingTable_PanelLaid | PASS | 44348 | 9 | 3.60 x 2.01 x 0.66 |  |
| ORRA-1831_OpenBolt_OnHorse | WARN | 22660 | 4 | 1.89 x 0.96 x 1.00 | WARN `texel_density`: M_BM_RopeFibre: 4.29x the density its 0.125 m tile implies |
| ORRA-1832_RollerFrame_PatchHalfSewn | WARN | 43408 | 5 | 1.80 x 1.02 x 1.86 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.64x the density its 1.0 m tile implies |
| ORRA-1833_FormAtWork_PinnedCoat | WARN | 34232 | 3 | 1.37 x 0.57 x 1.70 | WARN `texel_density`: M_BM_DyedClothAtlas: 3.94x the density its 1.0 m tile implies |
| ORRA-1834_UprightLoom_HalfRug | WARN | 46098 | 5 | 2.03 x 1.18 x 1.96 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.56x the density its 1.0 m tile implies |
| ORRA-1835_SpoolTray_HandWinder | WARN | 16560 | 4 | 0.72 x 0.40 x 0.19 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.17x the density its 1.0 m tile implies |
| ORRA-1836_HideTable_ClampedHide | PASS | 43876 | 6 | 1.85 x 1.54 x 0.95 |  |
| ORRA-1837_ClampBench_BoatRib | PASS | 27026 | 5 | 2.00 x 0.85 x 1.03 |  |
| ORRA-1838_SlopedBins_SortingBoard | WARN | 42236 | 3 | 1.09 x 0.58 x 1.30 | WARN `uv_area`: 330 of 42236 triangles (0.78%) have no UV area |
| ORRA-1839_RailLamp_TwoJoints | WARN | 12504 | 2 | 1.25 x 0.75 x 0.42 | WARN `texel_density`: M_BM_RopeFibre: 3.77x the density its 0.125 m tile implies |
| ORRA-1840_BenchHood_GlassSides | PASS | 12984 | 5 | 1.39 x 0.71 x 1.19 |  |
| ORRA-2321_BatteredBench_SawnEdge | PASS | 22358 | 5 | 2.01 x 0.97 x 0.99 |  |
| ORRA-2322_ScuffedLocker_DentedDoors | PASS | 43848 | 3 | 0.93 x 0.94 x 2.12 |  |
| ORRA-2323_GreasyRail_SmithTools | PASS | 25096 | 3 | 1.62 x 0.21 x 1.26 |  |
| ORRA-2324_HackedSawbuck_ThreeCrosses | PASS | 16972 | 3 | 2.27 x 1.07 x 0.98 |  |
| ORRA-2325_UsedBoards_NailsStanding | WARN | 21654 | 2 | 2.59 x 1.16 x 0.44 | WARN `texel_density`: M_BM_RopeFibre: 2.53x the density its 0.125 m tile implies |
| ORRA-2326_KickedOffcuts_BrokenCrate | PASS | 20712 | 2 | 1.41 x 0.90 x 0.33 |  |
| ORRA-2327_BottleKiln_GlazeRuns | WARN | 67590 | 4 | 3.17 x 2.59 x 3.17 | WARN `texel_density`: M_BM_LimestoneWeathered: 4.77x the density its 2.0 m tile implies |
| ORRA-2328_KickWheel_MudSplashed | PASS | 24980 | 9 | 1.43 x 1.19 x 0.94 |  |
| ORRA-2329_ClayCakedRack_BoardSlipped | PASS | 44744 | 2 | 1.84 x 1.14 x 1.88 |  |
| ORRA-2330_NeedleTable_WaxAndCuts | WARN | 34962 | 4 | 2.50 x 1.59 x 0.89 | WARN `texel_density`: M_BM_OvenBrick_Sooted: 0.5x the density its 0.5 m tile implies; M_BM_DyedClothAtlas: 3.22x the density its 1.0 m tile implies<br>WARN `degenerate_triangles`: 52 of 34962 triangles have (near) zero area |
| ORRA-2331_MuddyRoll_FourLashings | WARN | 29080 | 2 | 3.24 x 0.54 x 0.57 | WARN `texel_density`: M_BM_RopeFibre: 2.61x the density its 0.125 m tile implies |
| ORRA-2332_TornPanel_SaltLines | WARN | 59232 | 0 | 2.44 x 0.13 x 2.51 | WARN `uv_area`: 648 of 59232 triangles (1.09%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 3.35x the density its 0.125 m tile implies |
| ORRA-2333_BurstForm_StrawOut | PASS | 17716 | 3 | 0.73 x 0.67 x 1.70 |  |
| ORRA-2334_StoneLoom_WarpWeights | WARN | 28592 | 4 | 1.94 x 0.61 x 1.99 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.15x the density its 1.0 m tile implies |
| ORRA-2335_DentedTin_TangledSpools | WARN | 24716 | 2 | 0.58 x 0.50 x 0.21 | WARN `texel_density`: M_BM_DyedClothAtlas: 3.9x the density its 1.0 m tile implies |
| ORRA-2336_DrainingTable_LeadGutter | WARN | 43594 | 5 | 2.33 x 1.32 x 1.13 | WARN `texel_density`: M_BM_LeatherTan_Raw: 0.497x the density its 0.5 m tile implies |
| ORRA-2337_AnvilTable_LegVise | PASS | 30164 | 6 | 1.64 x 1.03 x 0.89 |  |
| ORRA-2338_IronDrawers_OneMissing | PASS | 62488 | 2 | 0.80 x 0.69 x 1.18 |  |
| ORRA-2339_CagedHandLamp_LongCable | PASS | 10004 | 1 | 0.37 x 0.22 x 0.82 |  |
| ORRA-2340_GreasyHood_CopperPatch | PASS | 56458 | 5 | 1.93 x 1.11 x 1.82 |  |
| ORRA-2821_KeyedBench_NewViseJaw | WARN | 28400 | 5 | 2.03 x 1.00 x 0.99 | WARN `texel_density`: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies |
| ORRA-2822_WallCabinet_NewBackAndDoor | PASS | 34676 | 1 | 1.40 x 0.77 x 0.93 |  |
| ORRA-2823_FiveBoardToolWall_LeatherLoops | WARN | 26078 | 1 | 1.72 x 0.19 x 1.12 | WARN `texel_density`: M_BM_RopeFibre: 2.7x the density its 0.125 m tile implies |
| ORRA-2824_BoltedSawbuck_NewArm | WARN | 12074 | 2 | 1.87 x 1.95 x 1.06 | WARN `texel_density`: M_BM_RopeFibre: 3.25x the density its 0.125 m tile implies |
| ORRA-2825_CoveredStack_SailAndStones | WARN | 74000 | 1 | 3.15 x 1.07 x 0.63 | WARN `texel_density`: M_BM_RopeFibre: 2.99x the density its 0.125 m tile implies |
| ORRA-2826_WiredFaggots_OnCradle | PASS | 51636 | 2 | 0.91 x 1.04 x 0.84 |  |
| ORRA-2827_BandedKiln_PatchedVault | PASS | 27518 | 3 | 2.70 x 2.69 x 2.83 |  |
| ORRA-2828_TreadleWheel_NewFlywheel | PASS | 26514 | 8 | 1.14 x 1.54 x 0.95 |  |
| ORRA-2829_PegLadderRack_NewPegs | PASS | 44322 | 4 | 1.85 x 0.59 x 1.92 |  |
| ORRA-2830_TrestleTable_HingedLeaf | WARN | 53532 | 5 | 2.55 x 0.92 x 0.88 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.56x the density its 1.0 m tile implies |
| ORRA-2831_MendedBundle_SpareStrips | WARN | 29496 | 4 | 2.28 x 0.60 x 0.63 | WARN `texel_density`: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies |
| ORRA-2832_PatchworkPanel_Reefed | WARN | 64886 | 2 | 2.62 x 0.18 x 2.24 | WARN `texel_density`: M_BM_RopeFibre: 3.39x the density its 0.125 m tile implies |
| ORRA-2833_RecoveredForm_CrateFoot | WARN | 61916 | 3 | 0.48 x 0.48 x 1.70 | WARN `texel_density`: M_BM_RopeFibre: 3.7x the density its 0.125 m tile implies |
| ORRA-2834_RollerLoom_NewLowerBeam | WARN | 41900 | 4 | 1.82 x 1.27 x 1.86 | WARN `texel_density`: M_BM_RopeFibre: 3.86x the density its 0.125 m tile implies; M_BM_DyedClothAtlas: 2.56x the density its 1.0 m tile implies |
| ORRA-2835_SpoolBoard_CarvedPegs | WARN | 28128 | 1 | 0.98 x 0.15 x 0.68 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.71x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.42x the density its 0.125 m tile implies |
| ORRA-2836_LeadTopTable_SolderedPatches | WARN | 43776 | 4 | 2.06 x 0.90 x 0.91 | WARN `texel_density`: M_BM_CopperPipe: 0.485x the density its 0.5 m tile implies; M_BM_LeatherTan_Raw: 0.499x the density its 0.5 m tile implies |
| ORRA-2837_ClampRackBench_LeatherPads | PASS | 52060 | 7 | 1.70 x 0.85 x 1.63 |  |
| ORRA-2838_MixedDrawers_JarRail | WARN | 31414 | 2 | 0.89 x 0.38 x 0.80 | WARN `pivot`: origin is 0.110 m outside the bounds |
| ORRA-2839_SplintedLamp_ClothFlex | WARN | 22460 | 4 | 0.50 x 0.37 x 0.80 | WARN `texel_density`: M_BM_RopeFibre: 4.88x the density its 0.125 m tile implies |
| ORRA-2840_PatchedHood_NewDuct | PASS | 36972 | 3 | 1.54 x 0.84 x 1.76 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPlated`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile_Replaced`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CopperPipe_SheetBrown`: BC, N, ORM at 512 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FlourHeap_Sawdust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic_LeafGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_SlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_White`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Raw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Greyed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_TeaStain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Washed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick_Sooted`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedBlue`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedGreen`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedOchre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedRed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_Tarred`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RugWalked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned_Salted`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Charred`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WetClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolKnit_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Slate`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
