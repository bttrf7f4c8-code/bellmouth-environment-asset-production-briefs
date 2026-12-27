# Validation: Batch_025

52 assets re-imported in Blender 5.2.6 LTS: **25 pass, 27 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0701_PlanterTable_Yard | PASS | 20468 | 3 | 1.41 x 0.75 x 1.03 |  |
| ORRA-0702_HerbSpiral_FieldStone | PASS | 51494 | 2 | 1.40 x 1.61 x 1.13 |  |
| ORRA-0703_KitchenPlot_FourRidges | WARN | 13352 | 1 | 2.40 x 2.40 x 1.11 | WARN `texel_density`: M_BM_RopeFibre: 4.52x the density its 0.125 m tile implies |
| ORRA-0704_StubblePatch_Stook | WARN | 68528 | 1 | 2.01 x 2.00 x 1.23 | WARN `texel_density`: M_BM_RopeFibre: 2.99x the density its 0.125 m tile implies |
| ORRA-0705_GrainClump_Flowers | PASS | 18262 | 0 | 1.40 x 1.15 x 1.18 |  |
| ORRA-0706_SeedPatch_BirdStrings | WARN | 9569 | 0 | 1.41 x 1.41 x 0.76 | WARN `texel_density`: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies |
| ORRA-0707_ClocheRow_GlassBells | WARN | 6078 | 3 | 1.89 x 0.75 x 0.44 | WARN `pivot`: origin is 0.060 m outside the bounds |
| ORRA-0708_BeanWigwam_SevenPoles | WARN | 13422 | 1 | 1.00 x 1.08 x 2.40 | WARN `texel_density`: M_BM_RopeFibre: 4.19x the density its 0.125 m tile implies |
| ORRA-0709_BerryBush_HoopRing | WARN | 25790 | 1 | 1.30 x 1.21 x 1.31 | WARN `uv_area`: 372 of 25790 triangles (1.44%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 4.51x the density its 0.125 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 1.95% of corners oppose their face |
| ORRA-0710_TreeGuard_WickerStake | WARN | 38512 | 2 | 0.83 x 0.68 x 2.02 | WARN `texel_density`: M_BM_RopeFibre: 2.57x the density its 0.125 m tile implies |
| ORRA-0711_ClayGutter_StoneBed | PASS | 3110 | 1 | 2.08 x 0.54 x 0.36 |  |
| ORRA-0711_ClayGutter_StoneBed_Water | WARN | 330 | 0 | 2.00 x 0.14 x 0.04 | WARN `pivot`: origin is 0.108 m outside the bounds |
| ORRA-0712_DipBarrel_BoardLid | PASS | 10300 | 1 | 1.64 x 1.30 x 1.00 |  |
| ORRA-0713_HoopEdging_BentWillow | WARN | 4950 | 1 | 2.08 x 0.06 x 0.51 | WARN `texel_density`: M_BM_RopeFibre: 4.68x the density its 0.125 m tile implies |
| ORRA-0714_ReedScreen_Movable | WARN | 26776 | 3 | 1.42 x 0.68 x 1.64 | WARN `texel_density`: M_BM_RopeFibre: 3.25x the density its 0.125 m tile implies |
| ORRA-0715_GardenGateway_StonePiers | PASS | 9824 | 2 | 2.25 x 0.64 x 1.59 |  |
| ORRA-0715_GardenGateway_GreenLeaf | WARN | 3560 | 1 | 1.01 x 0.08 x 1.31 | WARN `pivot`: origin is 0.060 m outside the bounds |
| ORRA-0716_LeanToFrame_WallGlass | PASS | 23390 | 2 | 2.13 x 1.32 x 1.58 |  |
| ORRA-0717_CompostBasket_Wattle | PASS | 41038 | 1 | 1.08 x 1.08 x 1.88 |  |
| ORRA-0718_ToolCupboard_TwoDoors | WARN | 13080 | 1 | 1.31 x 0.96 x 2.10 | WARN `texel_density`: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies |
| ORRA-0719_GatheringTrug_Vegetables | PASS | 10912 | 1 | 0.58 x 0.38 x 0.41 |  |
| ORRA-0720_HayCock_ThreePoles | WARN | 22280 | 1 | 1.94 x 1.95 x 1.76 | WARN `texel_density`: M_BM_RopeFibre: 2.97x the density its 0.125 m tile implies |
| ORRA-1201_TierBed_LongTwoLevel | PASS | 56540 | 6 | 4.85 x 1.95 x 1.72 |  |
| ORRA-1202_HerbCircle_DippingBasin | PASS | 151900 | 17 | 5.15 x 5.15 x 1.09 |  |
| ORRA-1203_ContourField_Bend22 | PASS | 8250 | 0 | 5.28 x 4.38 x 0.23 |  |
| ORRA-1204_StubbleField_CartRuts | WARN | 188448 | 3 | 6.04 x 6.00 x 1.28 | WARN `texel_density`: M_BM_RopeFibre: 2.99x the density its 0.125 m tile implies |
| ORRA-1205_GrainBlock_TroddenLane | PASS | 83398 | 0 | 4.89 x 3.61 x 1.28 |  |
| ORRA-1206_YoungGrain_DrilledBlock | PASS | 13039 | 0 | 4.21 x 3.05 x 0.26 |  |
| ORRA-1207_VegetableField_ChardRows | PASS | 26793 | 0 | 4.33 x 3.18 x 1.83 |  |
| ORRA-1208_BeanTunnel_WalkThrough | WARN | 71601 | 2 | 4.13 x 2.44 x 2.74 | WARN `texel_density`: M_BM_RopeFibre: 4.21x the density its 0.125 m tile implies |
| ORRA-1209_CaneRow_TPosts | WARN | 60786 | 1 | 4.80 x 1.48 x 2.35 | WARN `uv_area`: 1168 of 60786 triangles (1.92%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 4.71x the density its 0.125 m tile implies |
| ORRA-1210_Espalier_TwoTrees | WARN | 45830 | 1 | 4.04 x 0.28 x 2.56 | WARN `uv_area`: 232 of 45830 triangles (0.51%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 4.71x the density its 0.125 m tile implies |
| ORRA-1211_SluiceChannel_HandWheel | PASS | 19796 | 8 | 4.01 x 2.09 x 2.53 |  |
| ORRA-1211_SluiceChannel_HandWheel_Water | WARN | 768 | 0 | 4.00 x 0.96 x 0.16 | WARN `pivot`: origin is 0.216 m outside the bounds |
| ORRA-1211_SluiceChannel_Straight | PASS | 10088 | 3 | 4.00 x 2.11 x 0.99 |  |
| ORRA-1211_SluiceChannel_Straight_Water | WARN | 528 | 0 | 4.00 x 0.96 x 0.01 | WARN `pivot`: origin is 0.216 m outside the bounds |
| ORRA-1212_StepTanks_HandPump | PASS | 25020 | 5 | 5.55 x 2.12 x 1.82 |  |
| ORRA-1213_FieldWall_DryStoneRail | WARN | 32366 | 4 | 4.07 x 1.21 x 2.07 | WARN `texel_density`: M_BM_RopeFibre: 2.78x the density its 0.125 m tile implies |
| ORRA-1214_HighWattle_Braced | WARN | 51216 | 3 | 4.05 x 0.91 x 2.38 | WARN `texel_density`: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies |
| ORRA-1215_WagonGateway_ThreePiers | PASS | 12748 | 4 | 7.39 x 1.18 x 2.14 |  |
| ORRA-1215_WagonGateway_WagonLeaf | WARN | 3966 | 1 | 2.00 x 0.16 x 1.42 | WARN `pivot`: origin is 0.020 m outside the bounds |
| ORRA-1215_WagonGateway_SideLeaf | WARN | 2824 | 1 | 0.92 x 0.10 x 1.18 | WARN `pivot`: origin is 0.099 m outside the bounds |
| ORRA-1216_GlassHall_Bay | PASS | 42194 | 11 | 3.03 x 6.42 x 4.64 |  |
| ORRA-1216_GlassHall_DoorBay | PASS | 43556 | 17 | 3.03 x 6.54 x 4.64 |  |
| ORRA-1216_GlassHall_DoorLeaf | WARN | 8100 | 1 | 0.91 x 0.18 x 2.15 | WARN `pivot`: origin is 0.025 m outside the bounds |
| ORRA-1216_GlassHall_Gable | PASS | 26870 | 2 | 0.75 x 6.41 x 4.88 |  |
| ORRA-1216_GlassHall_Staging | PASS | 43976 | 1 | 2.60 x 0.80 x 1.23 |  |
| ORRA-1216_GlassHall_VineRow | WARN | 11772 | 0 | 2.93 x 0.70 x 2.35 | WARN `pivot`: origin is 0.019 m outside the bounds<br>WARN `uv_area`: 288 of 11772 triangles (2.45%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies |
| ORRA-1217_CompostRow_ThreeBays | PASS | 28572 | 9 | 4.90 x 2.31 x 2.25 |  |
| ORRA-1218_CartBarn_HayLoft | WARN | 90696 | 12 | 6.64 x 4.93 x 4.29 | WARN `texel_density`: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies |
| ORRA-1219_HarvestStand_TwelveCrates | WARN | 125777 | 3 | 3.52 x 1.65 x 1.37 | WARN `uv_area`: 900 of 125777 triangles (0.72%) have no UV area |
| ORRA-1220_HayRick_StaddleStones | PASS | 69698 | 3 | 4.42 x 4.34 x 4.45 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
