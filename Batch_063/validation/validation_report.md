# Validation: Batch_063

60 assets re-imported in Blender 5.2.6 LTS: **14 pass, 46 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1881_DropFrontCrate_LampGlasses | WARN | 19058 | 3 | 0.73 x 0.73 x 0.74 | WARN `texel_density`: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1882_OpenSideCrate_GreenPump | PASS | 29160 | 2 | 2.44 x 1.48 x 1.22 |  |
| ORRA-1883_CrateShelf_ThreeOnSide | PASS | 9648 | 2 | 1.27 x 0.36 x 0.86 |  |
| ORRA-1884_SortedBoards_NailTin | WARN | 13474 | 2 | 1.71 x 0.88 x 0.12 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-1885_CutawayCask_StavesShown | WARN | 11718 | 2 | 1.24 x 1.04 x 0.97 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-1886_DoorBarrel_HarborStore | WARN | 36568 | 2 | 0.71 x 1.03 x 1.16 | WARN `texel_density`: M_BM_RopeFibre: 2.79x the density its 0.125 m tile implies |
| ORRA-1887_ToolBarrel_EightHandles | WARN | 12880 | 2 | 1.07 x 1.29 x 1.65 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-1888_TiltedJars_StepRack | PASS | 27906 | 1 | 1.15 x 0.80 x 0.92 |  |
| ORRA-1889_PouringStand_TippedAmphora | WARN | 9776 | 3 | 0.72 x 0.98 x 1.12 | WARN `texel_density`: M_BM_RopeFibre: 3.26x the density its 0.125 m tile implies |
| ORRA-1890_FittedHamper_PlatesInLid | WARN | 52590 | 2 | 0.80 x 0.61 x 0.77 | WARN `texel_density`: M_BM_RopeFibre: 3.84x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.08x the density its 1.0 m tile implies |
| ORRA-1891_TripodSack_RopeCoils | WARN | 29886 | 2 | 0.75 x 0.79 x 1.00 | WARN `texel_density`: M_BM_RopeFibre: 2.62x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1892_ParcelRack_SevenParcels | WARN | 17002 | 1 | 0.99 x 0.38 x 0.58 | WARN `texel_density`: M_BM_RopeFibre: 5.29x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1893_BlanketCradle_SixRolls | WARN | 24206 | 2 | 1.20 x 0.52 x 0.95 | WARN `texel_density`: M_BM_RopeFibre: 3.59x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1894_FoldOutCaddy_FourTrays | WARN | 23360 | 2 | 0.73 x 0.78 x 0.46 | WARN `texel_density`: M_BM_DyedClothAtlas: 5.72x the density its 1.0 m tile implies |
| ORRA-1895_OpenSatchel_BooksPapers | PASS | 25976 | 1 | 0.55 x 0.39 x 0.29 |  |
| ORRA-1896_InstrumentCase_TwoDoors | PASS | 16352 | 3 | 0.71 x 0.49 x 0.69 |  |
| ORRA-1897_SpecimenStep_FiveJars | WARN | 25374 | 3 | 0.62 x 0.32 x 0.35 | WARN `texel_density`: M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies<br>WARN `degenerate_triangles`: 4 of 25374 triangles have (near) zero area |
| ORRA-1898_MineralCase_RaisedLid | PASS | 10022 | 2 | 0.80 x 0.64 x 0.52 |  |
| ORRA-1899_SpindleStand_ThreeRolls | WARN | 22560 | 1 | 1.32 x 0.54 x 1.33 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-1900_TiltedBins_SalvagedParts | WARN | 39948 | 1 | 1.15 x 0.63 x 0.99 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies; M_BM_NoticePaper_Buff: 0.18x the density its 0.6 m tile implies; M_BM_NoticePaper_Sage: 0.18x the density its 0.6 m tile implies; M_BM_NoticePaper_Rose: 0.18x the density its 0.6 m tile implies |
| ORRA-2381_PriedCrate_HalfStraw | PASS | 16830 | 1 | 1.03 x 0.69 x 0.37 |  |
| ORRA-2382_HalfUnpackedCrate_JarsOut | PASS | 66580 | 7 | 2.45 x 1.71 x 1.13 |  |
| ORRA-2383_LunchCrate_Upturned | WARN | 12160 | 2 | 0.69 x 0.97 x 0.60 | WARN `texel_density`: M_BM_FoodSkins: 2.61x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.16x the density its 0.125 m tile implies |
| ORRA-2384_KindlingBlock_CrateBoards | WARN | 10530 | 3 | 1.25 x 1.01 x 0.53 | WARN `texel_density`: M_BM_RopeFibre: 3.97x the density its 0.125 m tile implies |
| ORRA-2385_DripCask_LastLitres | WARN | 8466 | 2 | 0.60 x 0.84 x 0.66 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-2386_BiscuitBarrel_HalfEaten | WARN | 54346 | 2 | 0.92 x 0.98 x 0.75 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-2387_BrineTub_LastPickles | WARN | 11652 | 3 | 1.08 x 0.89 x 0.64 | WARN `texel_density`: M_BM_FoodSkins: 2.95x the density its 1.0 m tile implies |
| ORRA-2388_WinterJars_OneTipped | PASS | 13614 | 4 | 0.93 x 0.82 x 0.63 |  |
| ORRA-2389_SandBoxAmphora_Dipper | WARN | 8880 | 2 | 0.56 x 0.76 x 0.90 | WARN `texel_density`: M_BM_RopeFibre: 4.36x the density its 0.125 m tile implies |
| ORRA-2390_CoiledBasket_LastCandles | PASS | 51296 | 1 | 0.44 x 0.64 x 0.32 |  |
| ORRA-2391_SlumpedSack_BeansSpilled | WARN | 13672 | 1 | 0.69 x 0.60 x 0.43 | WARN `texel_density`: M_BM_RopeFibre: 4.36x the density its 0.125 m tile implies |
| ORRA-2392_OpenedParcel_TornPaper | WARN | 21504 | 1 | 0.72 x 0.73 x 0.09 | WARN `texel_density`: M_BM_PaintedCoast: 8.28x the density its 0.6 m tile implies; M_BM_RopeFibre: 5.16x the density its 0.125 m tile implies |
| ORRA-2393_OpenedBundle_OneTaken | WARN | 25782 | 1 | 0.95 x 1.57 x 0.21 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-2394_PaintCaddy_FourPots | WARN | 18908 | 2 | 0.51 x 0.39 x 0.34 | WARN `texel_density`: M_BM_RopeFibre: 3.99x the density its 0.125 m tile implies |
| ORRA-2395_SlouchedSatchel_SheetsOut | PASS | 12564 | 1 | 0.76 x 0.47 x 0.25 |  |
| ORRA-2396_DressingCase_PartlyUsed | PASS | 31452 | 2 | 0.44 x 0.64 x 0.41 |  |
| ORRA-2397_OpenedSpecimen_ShellDrawing | WARN | 20416 | 1 | 0.65 x 0.31 x 0.17 | WARN `degenerate_triangles`: 4 of 20416 triangles have (near) zero area<br>WARN `normals`: 0 zero-length/non-finite, 1.02% of corners oppose their face |
| ORRA-2398_SortingTray_HalfFilled | PASS | 11350 | 2 | 0.87 x 0.57 x 0.15 |  |
| ORRA-2399_ThinRoll_CutOffcuts | WARN | 16078 | 1 | 1.36 x 0.65 x 0.07 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-2400_PickedSalvageBin_FrontOut | WARN | 11484 | 5 | 0.98 x 0.84 x 0.41 | WARN `texel_density`: M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-2881_TinCornerCrate_Roped | WARN | 6406 | 1 | 0.54 x 0.38 x 0.37 | WARN `texel_density`: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies; M_BM_NoticePaper_Buff: 0.18x the density its 0.6 m tile implies |
| ORRA-2882_RollerCrate_TinPatch | PASS | 23800 | 3 | 2.41 x 1.39 x 1.21 |  |
| ORRA-2883_WiredCrate_NewEnd | WARN | 7146 | 5 | 0.67 x 0.41 x 0.24 | WARN `texel_density`: M_BM_RopeFibre: 3.65x the density its 0.125 m tile implies |
| ORRA-2884_RebuiltCrate_CordClamp | WARN | 11060 | 5 | 0.94 x 0.80 x 0.29 | WARN `texel_density`: M_BM_RopeFibre: 3.52x the density its 0.125 m tile implies |
| ORRA-2885_SledgeCask_RopeHoops | WARN | 21212 | 3 | 1.65 x 0.53 x 0.70 | WARN `texel_density`: M_BM_RopeFibre: 2.92x the density its 0.125 m tile implies |
| ORRA-2886_TruckBarrel_TinPatches | WARN | 18876 | 3 | 0.57 x 0.76 x 1.27 | WARN `texel_density`: M_BM_NoticePaper_Buff: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-2887_PoleTub_TarredCover | WARN | 17398 | 2 | 1.70 x 0.50 x 0.51 | WARN `texel_density`: M_BM_RopeFibre: 4.12x the density its 0.125 m tile implies |
| ORRA-2888_RivetedJars_SlattedBox | WARN | 13518 | 3 | 0.67 x 0.47 x 0.39 | WARN `texel_density`: M_BM_RopeFibre: 4.48x the density its 0.125 m tile implies |
| ORRA-2889_FrameAmphora_RivetedShoulder | WARN | 19614 | 3 | 0.39 x 0.53 x 0.98 | WARN `texel_density`: M_BM_RopeFibre: 3.1x the density its 0.125 m tile implies |
| ORRA-2890_MendedPannier_LeatherFoot | WARN | 40958 | 2 | 0.62 x 0.43 x 0.47 | WARN `texel_density`: M_BM_RopeFibre: 2.38x the density its 0.125 m tile implies |
| ORRA-2891_SeaBag_SevenPatches | WARN | 39566 | 2 | 0.36 x 0.39 x 0.81 | WARN `texel_density`: M_BM_RopeFibre: 2.77x the density its 0.125 m tile implies; M_BM_NoticePaper_Buff: 0.179x the density its 0.6 m tile implies |
| ORRA-2892_SplintParcel_NewSeals | WARN | 7228 | 1 | 0.45 x 0.42 x 0.11 | WARN `texel_density`: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies |
| ORRA-2893_BoardBale_PatchedTarp | WARN | 22946 | 1 | 0.84 x 0.51 x 0.50 | WARN `texel_density`: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-2894_BranchCaddy_ToolsInUse | WARN | 12562 | 2 | 0.63 x 0.26 x 0.34 | WARN `texel_density`: M_BM_TimberWeathered_Replaced: 2x the density its 2.0 m tile implies; M_BM_RopeFibre: 4.21x the density its 0.125 m tile implies; M_BM_DyedClothAtlas: 4.17x the density its 1.0 m tile implies |
| ORRA-2895_RopeSatchel_ToggleFlap | WARN | 18096 | 1 | 0.46 x 0.37 x 0.30 | WARN `texel_density`: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies |
| ORRA-2896_DentedCase_LashedLid | WARN | 31548 | 1 | 0.55 x 0.42 x 0.32 | WARN `texel_density`: M_BM_RopeFibre: 3.08x the density its 0.125 m tile implies |
| ORRA-2897_WiredJar_PaddedBox | WARN | 14022 | 2 | 0.31 x 0.22 x 0.29 | WARN `texel_density`: M_BM_RopeFibre: 3.06x the density its 0.125 m tile implies |
| ORRA-2898_LashedTrays_SlattedLid | WARN | 17720 | 1 | 0.51 x 0.36 x 0.24 | WARN `texel_density`: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies |
| ORRA-2899_PoleRoll_PatchedSail | WARN | 32164 | 5 | 2.07 x 0.27 x 0.27 | WARN `texel_density`: M_BM_RopeFibre: 3.2x the density its 0.125 m tile implies; M_BM_NoticePaper_Buff: 0.18x the density its 0.6 m tile implies |
| ORRA-2900_PartsBin_FourOddWheels | WARN | 27296 | 3 | 1.05 x 0.72 x 0.91 | WARN `texel_density`: M_BM_RopeFibre: 3.96x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_NoticePaper_Buff: 0.18x the density its 0.6 m tile implies; M_BM_NoticePaper_Sage: 0.18x the density its 0.6 m tile implies |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale_Cork`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPlated`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrumb`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CheeseAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FlourHeap`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic_LeafGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_SlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_White`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap_Green`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap_Red`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap_White`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintRusted`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Raw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Washed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MineralAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper_Buff`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper_Rose`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedCoast`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RailIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedBlue`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedOchre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedRed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_Tarred`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas_Tarred`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SandDry`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Charred`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Tarred`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WillowRod_Peeled`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolCheck`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WrapPaper`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
