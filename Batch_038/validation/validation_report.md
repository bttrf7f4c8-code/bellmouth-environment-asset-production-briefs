# Validation: Batch_038

47 assets re-imported in Blender 5.2.6 LTS: **19 pass, 28 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0861_DoorstepCrates_Apples | WARN | 16914 | 2 | 0.62 x 0.40 x 0.58 | WARN `texel_density`: M_BM_FoodSkins: 2.33x the density its 1.0 m tile implies; M_BM_RopeFibre: 2.89x the density its 0.125 m tile implies |
| ORRA-0862_Creels_Stacked | WARN | 33718 | 3 | 0.58 x 0.54 x 0.76 | WARN `texel_density`: M_BM_FishSkins: 6.24x the density its 1.0 m tile implies |
| ORRA-0863_Steelyard_Stand | PASS | 6412 | 3 | 0.43 x 0.25 x 0.57 |  |
| ORRA-0863_Steelyard_Beam | WARN | 14008 | 3 | 0.61 x 0.23 x 0.36 | WARN `texel_density`: M_BM_RopeFibre: 5.71x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.18x the density its 1.0 m tile implies |
| ORRA-0864_SplintTrug_Fruit | WARN | 15860 | 2 | 0.54 x 0.36 x 0.35 | WARN `texel_density`: M_BM_FoodSkins: 3.39x the density its 1.0 m tile implies |
| ORRA-0865_BackPannier_Roots | WARN | 26919 | 3 | 0.79 x 0.44 x 0.91 | WARN `texel_density`: M_BM_FoodSkins: 2.14x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.86x the density its 0.125 m tile implies |
| ORRA-0866_PedlarPottery_Cloth | PASS | 27828 | 4 | 1.21 x 0.81 x 0.27 |  |
| ORRA-0867_ClothPedlar_PackFrame | PASS | 35936 | 4 | 0.48 x 0.42 x 1.06 |  |
| ORRA-0868_GrainBench_Sacks | WARN | 14714 | 6 | 1.07 x 0.73 x 0.49 | WARN `texel_density`: M_BM_RopeFibre: 3.16x the density its 0.125 m tile implies |
| ORRA-0869_OilCarrier_FourJars | WARN | 11558 | 3 | 0.47 x 0.30 x 0.39 | WARN `texel_density`: M_BM_RopeFibre: 5.48x the density its 0.125 m tile implies |
| ORRA-0870_HerbHoop_Hanging | WARN | 20882 | 1 | 0.68 x 0.68 x 0.91 | WARN `texel_density`: M_BM_RopeFibre: 4.36x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.89x the density its 1.0 m tile implies |
| ORRA-0871_FishPegboard_Wall | WARN | 10052 | 4 | 0.86 x 0.15 x 0.51 | WARN `texel_density`: M_BM_RopeFibre: 3.97x the density its 0.125 m tile implies; M_BM_FishSkins_Smoked: 3.44x the density its 1.0 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-0872_StringStar_Stand | PASS | 1404 | 2 | 0.27 x 0.27 x 0.69 |  |
| ORRA-0872_StringStar_Star | WARN | 21196 | 2 | 0.51 x 0.49 x 0.36 | WARN `texel_density`: M_BM_RopeFibre: 6.16x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.61x the density its 1.0 m tile implies |
| ORRA-0873_FlourKeg_Stool | PASS | 10368 | 5 | 0.56 x 0.47 x 0.88 |  |
| ORRA-0874_BreadTray_FoldingStand | WARN | 18638 | 2 | 0.64 x 0.44 x 0.91 | WARN `texel_density`: M_BM_RopeFibre: 5.81x the density its 0.125 m tile implies |
| ORRA-0875_CheeseStand_Turned | PASS | 3112 | 4 | 0.40 x 0.44 x 0.22 |  |
| ORRA-0875_CheeseStand_Bell | PASS | 3800 | 3 | 0.35 x 0.35 x 0.20 |  |
| ORRA-0876_BeltTill_Box | PASS | 9908 | 1 | 0.42 x 0.25 x 0.08 |  |
| ORRA-0876_BeltTill_Lid | PASS | 492 | 1 | 0.24 x 0.14 x 0.01 |  |
| ORRA-0877_StickPlacards_Block | PASS | 9508 | 2 | 0.57 x 0.20 x 0.43 |  |
| ORRA-0878_UmbrellaTray_Produce | WARN | 28596 | 5 | 1.87 x 1.87 x 2.60 | WARN `texel_density`: M_BM_FoodSkins: 2.94x the density its 1.0 m tile implies; M_BM_RopeFibre: 5.79x the density its 0.125 m tile implies |
| ORRA-0879_CoveredTrestle_Night | WARN | 24954 | 3 | 1.80 x 1.07 x 0.99 | WARN `texel_density`: M_BM_RopeFibre: 3.2x the density its 0.125 m tile implies |
| ORRA-0880_HandTruck_RainHood | WARN | 8816 | 4 | 0.54 x 0.55 x 0.50 | WARN `texel_density`: M_BM_RopeFibre: 3.74x the density its 0.125 m tile implies |
| ORRA-1361_ProduceTerrace_TwoSided | WARN | 97910 | 5 | 2.44 x 1.47 x 2.35 | WARN `texel_density`: M_BM_FoodSkins: 2.22x the density its 1.0 m tile implies |
| ORRA-1362_HerringBaskets_Skid | WARN | 71564 | 5 | 1.60 x 1.29 x 0.92 | WARN `texel_density`: M_BM_RopeFibre: 2.6x the density its 0.125 m tile implies; M_BM_FishSkins: 4.45x the density its 1.0 m tile implies |
| ORRA-1363_PlatformScale_Body | PASS | 14460 | 3 | 1.02 x 1.03 x 1.28 |  |
| ORRA-1363_PlatformScale_Arm | PASS | 4780 | 4 | 0.77 x 0.10 x 1.05 |  |
| ORRA-1364_BasketRack_GreenIron | WARN | 77338 | 4 | 2.14 x 1.02 x 1.71 | WARN `texel_density`: M_BM_FoodSkins: 2.39x the density its 1.0 m tile implies; M_BM_RopeFibre: 5.16x the density its 0.125 m tile implies |
| ORRA-1365_RootHamper_Trolley | WARN | 42632 | 6 | 1.41 x 1.00 x 1.08 | WARN `texel_density`: M_BM_RopeFibre: 2.34x the density its 0.125 m tile implies |
| ORRA-1366_PotteryRack_TwoSided | PASS | 71168 | 1 | 2.32 x 0.65 x 2.00 |  |
| ORRA-1367_ClothGantry_GreenIron | PASS | 53304 | 4 | 2.79 x 1.11 x 2.43 |  |
| ORRA-1368_SackStore_Stack | WARN | 37930 | 4 | 1.87 x 1.45 x 1.28 | WARN `texel_density`: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies |
| ORRA-1369_OilCradles_Stand | PASS | 13660 | 7 | 2.26 x 0.92 x 0.73 |  |
| ORRA-1369_OilCradles_Jar | WARN | 4880 | 5 | 0.78 x 0.49 x 0.75 | WARN `texel_density`: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies |
| ORRA-1370_HerbGrid_Ceiling | WARN | 67269 | 3 | 2.11 x 1.22 x 1.22 | WARN `texel_density`: M_BM_RopeFibre: 4.32x the density its 0.125 m tile implies; M_BM_FoodSkins: 3x the density its 1.0 m tile implies |
| ORRA-1371_FishPress_Stack | WARN | 38820 | 4 | 2.24 x 1.12 x 0.98 | WARN `texel_density`: M_BM_RopeFibre: 3.01x the density its 0.125 m tile implies |
| ORRA-1372_FruitGarlands_Stand | WARN | 86434 | 4 | 2.46 x 1.00 x 2.12 | WARN `texel_density`: M_BM_RopeFibre: 5.43x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.58x the density its 1.0 m tile implies |
| ORRA-1373_FlourCask_SlideGate | PASS | 17194 | 10 | 0.94 x 1.57 x 1.92 |  |
| ORRA-1374_BreadCart_Steps | PASS | 47192 | 7 | 2.27 x 1.21 x 1.58 |  |
| ORRA-1375_CheeseWall_Table | WARN | 63680 | 4 | 2.10 x 1.23 x 1.94 | WARN `texel_density`: M_BM_RopeFibre: 4.71x the density its 0.125 m tile implies |
| ORRA-1376_CashDesk_Grille | PASS | 26558 | 3 | 1.25 x 0.76 x 1.63 |  |
| ORRA-1376_CashDesk_Drawer | WARN | 9776 | 4 | 0.46 x 0.44 x 0.12 | WARN `texel_density`: M_BM_RopeFibre: 5.27x the density its 0.125 m tile implies |
| ORRA-1377_PriceBoard_TwelveSlates | PASS | 34472 | 5 | 2.46 x 1.10 x 2.56 |  |
| ORRA-1378_ButterflyStall_LongTable | WARN | 98948 | 10 | 4.11 x 2.64 x 2.63 | WARN `texel_density`: M_BM_RopeFibre: 4.45x the density its 0.125 m tile implies |
| ORRA-1379_DoubleStall_Closed | WARN | 62330 | 2 | 5.32 x 2.49 x 2.99 | WARN `texel_density`: M_BM_RopeFibre: 3x the density its 0.125 m tile implies |
| ORRA-1380_DrayCanopy_FoldingWing | WARN | 25032 | 8 | 2.71 x 2.02 x 1.80 | WARN `texel_density`: M_BM_RopeFibre: 3.11x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CheeseAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStripedYellow`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CrushedIce`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FishSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FishSkins_Smoked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FlourHeap`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap_Green`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap_Red`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WrapPaper`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
