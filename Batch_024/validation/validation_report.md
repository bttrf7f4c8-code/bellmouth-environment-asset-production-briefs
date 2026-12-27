# Validation: Batch_024

42 assets re-imported in Blender 5.2.6 LTS: **25 pass, 17 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0901_HandTruck_ToePlate | WARN | 7712 | 5 | 0.54 x 0.59 x 1.32 | WARN `texel_density`: M_BM_RopeFibre: 2.41x the density its 0.125 m tile implies |
| ORRA-0902_PullWagon_RedWheels | WARN | 14980 | 4 | 1.59 x 0.80 x 0.74 | WARN `texel_density`: M_BM_RopeFibre: 4.95x the density its 0.125 m tile implies |
| ORRA-0903_SlabBarrow_PlankWheel | PASS | 7112 | 5 | 1.81 x 0.59 x 0.64 |  |
| ORRA-0904_TrayCart_StripedShade | WARN | 22532 | 7 | 1.43 x 0.88 x 2.14 | WARN `uv_area`: 160 of 22532 triangles (0.71%) have no UV area |
| ORRA-0911_HalfPallet_RopeGrips | PASS | 15140 | 3 | 0.95 x 0.60 x 0.58 |  |
| ORRA-0919_PortersBarrow_TwoWheel | WARN | 12996 | 8 | 2.10 x 0.83 x 0.80 | WARN `texel_density`: M_BM_RopeFibre: 2.58x the density its 0.125 m tile implies |
| ORRA-1401_LongDray_FourPerson | WARN | 40012 | 11 | 4.70 x 1.69 x 1.44 | WARN `uv_area`: 224 of 40012 triangles (0.56%) have no UV area |
| ORRA-1402_TiltWagon_CanvasHoops | WARN | 58600 | 9 | 5.51 x 2.35 x 2.46 | WARN `uv_area`: 434 of 58600 triangles (0.74%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 2.29x the density its 0.125 m tile implies |
| ORRA-1403_HayBarrow_StaveRacks | WARN | 24360 | 7 | 2.30 x 1.48 x 1.45 | WARN `uv_area`: 340 of 24360 triangles (1.40%) have no UV area |
| ORRA-1404_StallWagon_CounterAwning | PASS | 108688 | 14 | 4.40 x 2.21 x 2.70 |  |
| ORRA-1411_CraneTray_FourChains | WARN | 53672 | 3 | 1.83 x 1.31 x 2.18 | WARN `texel_density`: M_BM_RopeFibre: 4.93x the density its 0.125 m tile implies |
| ORRA-1419_PlatformTrolley_Long | WARN | 29244 | 9 | 3.38 x 1.10 x 1.37 | WARN `texel_density`: M_BM_RopeFibre: 4.93x the density its 0.125 m tile implies |
| ORRA-0905_FerryLaunch_GreenHull | PASS | 75186 | 22 | 9.60 x 3.19 x 6.80 |  |
| ORRA-0906_Dory_FlatBottom | WARN | 22676 | 12 | 4.36 x 1.42 x 0.88 | WARN `texel_density`: M_BM_RopeFibre: 2.3x the density its 0.125 m tile implies |
| ORRA-0907_CanopyPunt_CrateLoad | WARN | 70104 | 17 | 6.23 x 1.61 x 2.24 | WARN `texel_density`: M_BM_RopeFibre: 2.57x the density its 0.125 m tile implies |
| ORRA-0908_PramTender_TwoTransoms | WARN | 17892 | 9 | 2.66 x 1.30 x 0.72 | WARN `texel_density`: M_BM_RopeFibre: 2.66x the density its 0.125 m tile implies |
| ORRA-0909_PaddleRack_WallMounted | WARN | 7548 | 1 | 1.04 x 0.14 x 1.57 | WARN `pivot`: origin is 0.240 m outside the bounds |
| ORRA-0910_YokeRudder_LiftOut | WARN | 4272 | 2 | 0.55 x 0.52 x 0.84 | WARN `texel_density`: M_BM_RopeFibre: 3.07x the density its 0.125 m tile implies |
| ORRA-1405_SteamFerry_TwoDecks | PASS | 180464 | 18 | 23.38 x 5.80 x 9.40 |  |
| ORRA-1406_Workboat_LoadingBoom | PASS | 89268 | 15 | 11.88 x 3.87 x 7.70 |  |
| ORRA-1407_CargoBarge_HoopedCover | PASS | 117736 | 26 | 16.71 x 4.02 x 3.20 |  |
| ORRA-1408_PullingGig_SixOars | WARN | 48736 | 18 | 8.77 x 1.66 x 1.19 | WARN `texel_density`: M_BM_RopeFibre: 2.1x the density its 0.125 m tile implies |
| ORRA-1409_SweepTrestle_TenOars | PASS | 20736 | 5 | 4.55 x 1.17 x 1.44 |  |
| ORRA-1410_ShipRudder_OnBaulks | PASS | 12012 | 5 | 4.16 x 2.00 x 0.50 |  |
| ORRA-0913_StreetTrack_InSetts | PASS | 21560 | 1 | 4.00 x 2.00 x 0.17 |  |
| ORRA-0914_StreetTrack_Curve12m | PASS | 25464 | 5 | 4.97 x 2.84 x 0.17 |  |
| ORRA-0915_StreetPoint_OneTongue | PASS | 57108 | 4 | 6.01 x 3.32 x 0.17 |  |
| ORRA-1413_StreetTrack_Double | PASS | 50192 | 1 | 4.00 x 4.60 x 0.17 |  |
| ORRA-1414_StreetTrack_DoubleCurve | PASS | 72660 | 6 | 5.97 x 5.44 x 0.17 |  |
| ORRA-1415_StreetCrossover_TwoLevers | PASS | 199744 | 3 | 12.00 x 4.60 x 1.20 |  |
| ORRA-0918_TipWagon_StoneLoad | WARN | 25436 | 2 | 2.08 x 1.36 x 1.16 | WARN `pivot`: origin is 0.257 m outside the bounds |
| ORRA-1418_StreetTram_GreenCream | WARN | 103380 | 4 | 8.53 x 2.16 x 4.95 | WARN `pivot`: origin is 0.257 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies |
| ORRA-0912_TramStopIsland | PASS | 8856 | 2 | 4.00 x 1.60 x 1.35 |  |
| ORRA-0912_TramStopIsland_RampEnd | PASS | 12128 | 3 | 2.40 x 1.60 x 1.38 |  |
| ORRA-1412_CargoPlatform | PASS | 43536 | 3 | 6.00 x 4.16 x 1.42 |  |
| ORRA-1412_CargoPlatform_CartRamp | PASS | 61158 | 5 | 7.13 x 4.45 x 1.17 |  |
| ORRA-0916_TramShelter_GlassRoof | PASS | 30336 | 7 | 3.36 x 1.85 x 2.80 |  |
| ORRA-1416_StationCanopy_Butterfly | PASS | 95148 | 7 | 11.04 x 5.06 x 3.90 |  |
| ORRA-0917_TramStopPole | PASS | 7972 | 3 | 0.43 x 0.93 x 3.36 |  |
| ORRA-1417_LineBoard_TwoSided | PASS | 66680 | 3 | 5.26 x 1.08 x 3.06 |  |
| ORRA-0920_RainNiche_DryStone | PASS | 64670 | 10 | 2.35 x 2.58 x 2.93 |  |
| ORRA-1420_TrailHut_Veranda | PASS | 130434 | 23 | 6.22 x 5.57 x 3.92 |  |

## Batch-level

- PASS `textures:M_BM_AwningStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullBlack`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RailIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TrackBallast`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
