# Validation: Batch_023

65 assets re-imported in Blender 5.2.6 LTS: **59 pass, 6 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0741_WallSpout_ShellBasin | PASS | 5554 | 2 | 0.60 x 0.33 x 1.54 |  |
| ORRA-0742_SinkPump_StoneSink | PASS | 4158 | 2 | 0.93 x 0.53 x 1.21 |  |
| ORRA-0742_SinkPump_Lever | PASS | 680 | 0 | 0.44 x 0.04 x 0.28 |  |
| ORRA-1241_WashFountain_TwinBasin6m | PASS | 39626 | 7 | 6.04 x 2.14 x 2.34 |  |
| ORRA-1241_WashFountain_ArcadeBay | PASS | 1680 | 10 | 3.43 x 0.65 x 4.18 |  |
| ORRA-1241_WashFountain_ArcadeEnd | PASS | 1296 | 2 | 0.71 x 0.65 x 4.18 |  |
| ORRA-1242_FlywheelPump_CastHouse | PASS | 4694 | 5 | 1.69 x 1.46 x 2.30 |  |
| ORRA-1242_FlywheelPump_Wheel | PASS | 2224 | 1 | 0.29 x 1.14 x 1.14 |  |
| ORRA-0743_YardWell_CurbAndLid | WARN | 8626 | 9 | 2.12 x 2.13 x 2.34 | WARN `texel_density`: M_BM_RopeFibre: 2.34x the density its 0.125 m tile implies |
| ORRA-1243_WellHouse_Octagon | WARN | 93348 | 21 | 5.48 x 5.48 x 6.82 | WARN `texel_density`: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies |
| ORRA-0744_FilterJar_TwoStage | PASS | 11330 | 2 | 0.47 x 0.59 x 1.47 |  |
| ORRA-1244_JarBench_FourTaps | PASS | 34434 | 7 | 3.64 x 1.55 x 2.74 |  |
| ORRA-0745_CisternVault_Yard | PASS | 18618 | 2 | 2.58 x 2.04 x 1.74 |  |
| ORRA-1245_CisternDrum_DomeStair | PASS | 30848 | 33 | 8.02 x 8.13 x 7.10 |  |
| ORRA-0746_HeaderTank_FourPost | PASS | 9046 | 6 | 1.87 x 1.36 x 3.66 |  |
| ORRA-1246_WaterTower_RivetedIron | PASS | 54300 | 44 | 5.90 x 5.15 x 13.07 |  |
| ORRA-0750_RainKeg_WallBracket | WARN | 7412 | 3 | 0.85 x 0.78 x 1.51 | WARN `pivot`: origin is 0.040 m outside the bounds |
| ORRA-1250_RainVats_TwinTrough | PASS | 15322 | 4 | 3.60 x 1.88 x 2.79 |  |
| ORRA-0751_CatchTrough_ForkedPosts | WARN | 12788 | 4 | 2.89 x 0.62 x 2.13 | WARN `texel_density`: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies |
| ORRA-1251_Flume_TrestleBay3m | PASS | 3728 | 3 | 3.00 x 1.43 x 3.13 |  |
| ORRA-1251_Flume_SpoutEnd | PASS | 1690 | 3 | 1.00 x 0.99 x 3.11 |  |
| ORRA-0759_WallScupper_ClayPipe | PASS | 2608 | 2 | 0.63 x 0.85 x 0.94 |  |
| ORRA-1259_SluiceOutfall_TwoGates | PASS | 74492 | 18 | 6.64 x 1.98 x 5.37 |  |
| ORRA-0752_CupRotor_WallBracket | PASS | 2030 | 1 | 0.18 x 0.53 x 0.86 |  |
| ORRA-0752_CupRotor_Cups | PASS | 4436 | 1 | 1.03 x 1.03 x 0.20 |  |
| ORRA-1252_FanRotor_GableFrame | PASS | 3264 | 4 | 1.41 x 1.41 x 2.49 |  |
| ORRA-1252_FanRotor_Head | PASS | 1352 | 2 | 0.25 x 2.45 x 0.94 |  |
| ORRA-1252_FanRotor_Wheel | PASS | 3408 | 1 | 2.62 x 0.15 x 2.60 |  |
| ORRA-0753_MastGenerator_Yard | PASS | 8082 | 6 | 3.56 x 3.14 x 5.12 |  |
| ORRA-0753_MastGenerator_Head | PASS | 1088 | 2 | 0.24 x 1.58 x 0.46 |  |
| ORRA-0753_MastGenerator_Rotor | WARN | 1312 | 1 | 1.50 x 0.15 x 1.30 | WARN `uv_area`: 15 of 1312 triangles (1.14%) have no UV area<br>WARN `ucx_size`: UCX_ORRA-0753_MastGenerator_Rotor_00 sticks out 0.419 m past the render mesh |
| ORRA-1253_TowerMill_Stone | PASS | 30364 | 3 | 5.40 x 5.87 x 7.35 |  |
| ORRA-1253_TowerMill_Cap | PASS | 30664 | 4 | 4.24 x 6.42 x 7.41 |  |
| ORRA-1253_TowerMill_Sails | PASS | 16276 | 1 | 7.92 x 0.52 x 7.92 |  |
| ORRA-0754_SolarBox_BalconyTank | PASS | 3668 | 2 | 0.65 x 0.92 x 1.69 |  |
| ORRA-1254_SolarTrough_MirrorRow | PASS | 8424 | 3 | 1.27 x 4.20 x 2.45 |  |
| ORRA-0755_GardenLamp_TimberPost | PASS | 2604 | 2 | 0.35 x 0.74 x 2.54 |  |
| ORRA-1255_LampStandard_TwinArm | PASS | 8006 | 4 | 2.00 x 0.60 x 4.62 |  |
| ORRA-0756_CageLamp_Bulkhead | PASS | 3398 | 1 | 0.17 x 0.26 x 0.68 |  |
| ORRA-1256_HoodedLantern_ScrollArm | PASS | 4825 | 3 | 0.48 x 1.25 x 1.14 |  |
| ORRA-0757_MeterBox_Wall | PASS | 3266 | 1 | 0.45 x 0.22 x 1.22 |  |
| ORRA-1257_SwitchKiosk_RoundIron | PASS | 7336 | 3 | 1.76 x 1.76 x 3.37 |  |
| ORRA-0758_PostBin_WillowBasket | PASS | 15442 | 3 | 0.38 x 0.55 x 1.26 |  |
| ORRA-1258_SortingStation_ThreeBins | PASS | 9092 | 4 | 2.74 x 1.24 x 2.49 |  |
| ORRA-0760_SandFilter_YardHut | WARN | 18374 | 2 | 3.41 x 1.56 x 2.26 | WARN `duplicate_faces`: 36 triangles duplicate another one in the same place |
| ORRA-1260_PumpHall_ArchedBay | PASS | 44262 | 14 | 4.00 x 13.22 x 9.06 |  |
| ORRA-1260_PumpHall_EntranceGable | PASS | 59960 | 9 | 1.95 x 13.13 x 8.67 |  |
| ORRA-1260_PumpHall_EndWall | PASS | 61432 | 2 | 1.37 x 13.13 x 8.54 |  |
| ORRA-1260_PumpHall_WalkBay | PASS | 19338 | 5 | 4.00 x 2.31 x 2.66 |  |
| ORRA-1260_PumpHall_WeirBay | PASS | 15667 | 7 | 4.00 x 2.89 x 3.05 |  |
| ORRA-1260_PumpHall_PumpSet | PASS | 8060 | 5 | 1.81 x 1.01 x 2.64 |  |
| ORRA-1260_PumpHall_MainInlet | PASS | 10662 | 5 | 1.57 x 1.70 x 1.62 |  |
| ORRA-1260_PumpHall_FloorBay | PASS | 18916 | 11 | 4.04 x 12.16 x 2.71 |  |
| ORRA-1260_PumpHall_PendantLamp | PASS | 3412 | 1 | 0.61 x 0.61 x 1.92 |  |
| ORRA-0747_HousePipe_Straight1m | PASS | 2920 | 1 | 1.00 x 0.07 x 0.17 |  |
| ORRA-0747_HousePipe_TapBranch | PASS | 4188 | 2 | 0.50 x 0.18 x 0.48 |  |
| ORRA-0748_HousePipe_Elbow90 | PASS | 2252 | 1 | 0.30 x 0.07 x 0.30 |  |
| ORRA-0749_HousePipe_StopcockBox | PASS | 2000 | 1 | 0.55 x 0.45 x 0.40 |  |
| ORRA-1247_MainPipe_Straight3m | PASS | 4064 | 1 | 3.00 x 1.04 x 1.04 |  |
| ORRA-1247_MainPipe_Saddle | PASS | 746 | 2 | 0.71 x 1.25 x 1.40 |  |
| ORRA-1247_MainPipe_WallBracket | PASS | 1450 | 1 | 0.37 x 1.08 x 1.79 |  |
| ORRA-1247_MainPipe_BlankCover | PASS | 1784 | 1 | 0.18 x 1.04 x 1.04 |  |
| ORRA-1248_MainPipe_Elbow90 | PASS | 5520 | 5 | 1.47 x 1.47 x 1.04 |  |
| ORRA-1248_MainPipe_Outfall | PASS | 9352 | 3 | 1.38 x 1.95 x 2.62 |  |
| ORRA-1249_MainPipe_SluiceValve | PASS | 8546 | 4 | 1.20 x 1.25 x 2.10 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FallingWater`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborTimberBleached`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborWeed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_MainPipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_MirrorSilvered`: BC, N, ORM at 512 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SignalRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
