# Validation: Batch_012

42 assets re-imported in Blender 5.2.6 LTS: **29 pass, 13 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0301_SingleBedFrame | PASS | 8180 | 3 | 2.02 x 0.94 x 1.06 |  |
| ORRA-0302_DoubleBedFrame | PASS | 9134 | 3 | 2.15 x 1.54 x 1.25 |  |
| ORRA-0303_RolledSleepingMat | PASS | 14604 | 1 | 0.79 x 0.26 x 0.31 |  |
| ORRA-0304_LayeredBlanket | PASS | 6952 | 1 | 0.57 x 0.44 x 0.15 |  |
| ORRA-0305_Pillow | PASS | 5140 | 1 | 0.62 x 0.49 x 0.14 |  |
| ORRA-0306_Wardrobe | PASS | 10288 | 1 | 1.35 x 0.64 x 2.02 |  |
| ORRA-0307_DrawerChest | PASS | 8508 | 1 | 1.01 x 0.53 x 0.92 |  |
| ORRA-0308_SideTable | PASS | 3276 | 3 | 0.47 x 0.48 x 0.57 |  |
| ORRA-0309_WovenStool | PASS | 7464 | 1 | 0.38 x 0.38 x 0.42 |  |
| ORRA-0310_DiningChair | PASS | 3968 | 2 | 0.45 x 0.53 x 0.95 |  |
| ORRA-0311_BenchCushion | PASS | 12180 | 1 | 1.20 x 0.49 x 0.09 |  |
| ORRA-0312_Bookshelf | PASS | 15796 | 1 | 1.02 x 0.35 x 1.88 |  |
| ORRA-0313_FoldingScreen | PASS | 9708 | 3 | 1.59 x 0.25 x 1.62 |  |
| ORRA-0314_CurtainRail | WARN | 25856 | 0 | 1.97 x 0.16 x 2.21 | WARN `pivot`: origin is 0.020 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.35x the density its 0.125 m tile implies |
| ORRA-0315_DoorHanging | WARN | 8224 | 0 | 1.29 x 0.09 x 1.97 | WARN `pivot`: origin is 0.183 m outside the bounds |
| ORRA-0316_HandwovenRug | PASS | 11164 | 0 | 2.19 x 1.37 x 0.03 |  |
| ORRA-0317_CeramicVase | PASS | 6928 | 1 | 0.46 x 0.36 x 0.89 |  |
| ORRA-0318_FramedCoastPicture | PASS | 720 | 0 | 0.72 x 0.03 x 0.68 |  |
| ORRA-0319_CoatHooks | PASS | 6852 | 1 | 0.96 x 0.17 x 0.88 |  |
| ORRA-0320_LaundryHamper | PASS | 38296 | 1 | 0.50 x 0.50 x 0.72 |  |
| ORRA-0301_SingleBed_Mattress | PASS | 9876 | 1 | 1.90 x 0.84 x 0.17 |  |
| ORRA-0302_DoubleBed_Mattress | PASS | 9876 | 1 | 1.94 x 1.38 x 0.19 |  |
| ORRA-0321_CarpenterWorkbench | PASS | 17912 | 7 | 2.13 x 0.95 x 1.01 |  |
| ORRA-0322_ToolCabinet | PASS | 20320 | 7 | 1.30 x 0.86 x 1.79 |  |
| ORRA-0323_ToolPegboard | WARN | 22308 | 1 | 1.50 x 0.13 x 0.92 | WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies; M_BM_DyedClothAtlas: 2.37x the density its 1.0 m tile implies |
| ORRA-0324_Sawbuck | WARN | 5949 | 3 | 1.99 x 1.15 x 1.22 | WARN `texel_density`: M_BM_RopeFibre: 3.84x the density its 0.125 m tile implies |
| ORRA-0325_PlankStack | WARN | 11752 | 5 | 3.11 x 1.18 x 0.54 | WARN `texel_density`: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies |
| ORRA-0326_OffcutBundle | WARN | 6312 | 2 | 1.35 x 0.48 x 0.28 | WARN `texel_density`: M_BM_RopeFibre: 2.61x the density its 0.125 m tile implies |
| ORRA-0327_CeramicKiln | PASS | 28704 | 7 | 2.72 x 2.59 x 3.06 |  |
| ORRA-0328_PottersWheel | PASS | 12336 | 8 | 1.12 x 1.15 x 1.03 |  |
| ORRA-0329_PotteryDryingRack | PASS | 36500 | 8 | 1.59 x 0.46 x 1.80 |  |
| ORRA-0330_SailCuttingTable | WARN | 20652 | 5 | 2.60 x 1.19 x 1.00 | WARN `texel_density`: M_BM_RopeFibre: 6.16x the density its 0.125 m tile implies |
| ORRA-0331_SailclothRoll | WARN | 26376 | 1 | 2.38 x 0.40 x 0.33 | WARN `texel_density`: M_BM_RopeFibre: 2.62x the density its 0.125 m tile implies |
| ORRA-0332_SailRepairPanel | WARN | 25524 | 0 | 2.04 x 0.32 x 2.23 | WARN `pivot`: origin is 0.131 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.45x the density its 0.125 m tile implies |
| ORRA-0333_TailorsForm | PASS | 14136 | 3 | 0.48 x 0.42 x 1.72 |  |
| ORRA-0334_FloorLoom | WARN | 18320 | 2 | 1.31 x 1.10 x 1.56 | WARN `texel_density`: M_BM_RopeFibre: 4.07x the density its 0.125 m tile implies; M_BM_DyedClothAtlas: 3.86x the density its 1.0 m tile implies |
| ORRA-0335_ThreadSpools | WARN | 22372 | 1 | 0.46 x 0.42 x 0.24 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.85x the density its 1.0 m tile implies |
| ORRA-0336_TannerWorktable | WARN | 26808 | 4 | 1.86 x 0.92 x 1.05 | WARN `texel_density`: M_BM_RopeFibre: 4.57x the density its 0.125 m tile implies |
| ORRA-0337_ClampBench | WARN | 12518 | 8 | 1.40 x 0.77 x 1.11 | WARN `texel_density`: M_BM_RopeFibre: 3.22x the density its 0.125 m tile implies |
| ORRA-0338_SmallPartsCabinet | PASS | 22800 | 2 | 1.00 x 0.41 x 1.18 |  |
| ORRA-0339_TaskLamp | PASS | 5596 | 4 | 0.59 x 0.21 x 0.65 |  |
| ORRA-0340_VentHood | PASS | 11342 | 5 | 1.52 x 0.85 x 1.63 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedCoast`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RugTideLines`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RushCord`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WetClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
