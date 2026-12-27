# Validation: Batch_026

42 assets re-imported in Blender 5.2.6 LTS: **30 pass, 12 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0761_LaneCrook_HookLamp | PASS | 4736 | 2 | 0.35 x 0.81 x 2.65 |  |
| ORRA-0762_DoorstepLight_StoneNiche | PASS | 2468 | 1 | 0.40 x 0.33 x 0.51 |  |
| ORRA-0763_PorchLantern_PulleyBracket | WARN | 5084 | 1 | 0.19 x 0.55 x 1.10 | WARN `texel_density`: M_BM_RopeFibre: 3.86x the density its 0.125 m tile implies |
| ORRA-0764_PassagePendant_BellGlass | PASS | 4108 | 1 | 0.33 x 0.33 x 0.51 |  |
| ORRA-0765_NightLamp_FingerLoop | PASS | 6464 | 1 | 0.16 x 0.12 x 0.18 |  |
| ORRA-0766_CornerSconce_CopperLeaves | WARN | 2020 | 1 | 0.16 x 0.16 x 0.47 | WARN `texel_density`: M_BM_BrassAged: 0.485x the density its 0.5 m tile implies |
| ORRA-0767_WindowJar_WireHanger | PASS | 4092 | 1 | 0.10 x 0.10 x 0.41 |  |
| ORRA-0768_WallBench_FoldDown | WARN | 3348 | 2 | 1.12 x 0.39 x 0.84 | WARN `pivot`: origin is 0.100 m outside the bounds |
| ORRA-0769_CornerSeat_QuarterStone | PASS | 3506 | 4 | 0.76 x 0.80 x 0.50 |  |
| ORRA-0770_WallSeat_ShakeHood | PASS | 8124 | 4 | 1.58 x 1.10 x 2.57 |  |
| ORRA-0771_LaneTable_TwoStools | PASS | 5452 | 5 | 1.53 x 0.87 x 0.74 |  |
| ORRA-0772_CupShelf_WallTap | PASS | 5062 | 3 | 0.43 x 0.22 x 1.50 |  |
| ORRA-0773_DoorstepTrough_FoldedCopper | PASS | 9080 | 1 | 0.86 x 0.41 x 0.60 |  |
| ORRA-0774_ClayPot_DoorShrub | PASS | 17250 | 2 | 0.89 x 0.84 x 1.29 |  |
| ORRA-0775_NoticeCase_WallGlass | PASS | 3364 | 1 | 0.73 x 0.15 x 0.89 |  |
| ORRA-0776_CornerFingers_TwoBoards | PASS | 2490 | 3 | 0.75 x 0.75 x 0.53 |  |
| ORRA-0777_LaneLine_WallPulleys | WARN | 13360 | 0 | 3.20 x 0.06 x 1.11 | WARN `texel_density`: M_BM_RopeFibre: 3.7x the density its 0.125 m tile implies |
| ORRA-0778_DoorShade_StripedCloth | WARN | 4684 | 2 | 2.88 x 2.05 x 2.70 | WARN `texel_density`: M_BM_RopeFibre: 3.26x the density its 0.125 m tile implies |
| ORRA-0779_SwingRods_WallRack | WARN | 22716 | 1 | 1.31 x 0.74 x 0.67 | WARN `texel_density`: M_BM_RopeFibre: 5.55x the density its 0.125 m tile implies |
| ORRA-0780_BellClock_WallCase | PASS | 13452 | 2 | 0.52 x 0.26 x 1.25 |  |
| ORRA-1261_SquareLamp_FiveLanterns | PASS | 18340 | 5 | 1.79 x 1.79 x 5.74 |  |
| ORRA-1262_DrumLight_StoneSeat | PASS | 4952 | 1 | 1.20 x 1.20 x 0.61 |  |
| ORRA-1263_LanternLine_SevenLights | PASS | 17484 | 0 | 8.03 x 0.25 x 0.94 |  |
| ORRA-1263_LanternLine_Mast | PASS | 2808 | 2 | 0.54 x 0.54 x 4.89 |  |
| ORRA-1264_GlobeRing_NineLights | PASS | 45084 | 1 | 1.90 x 1.93 x 1.33 |  |
| ORRA-1265_StormLamp_Tripod | PASS | 13528 | 2 | 0.91 x 0.79 x 1.98 |  |
| ORRA-1266_FacadeLight_ThreeBowls | PASS | 7900 | 2 | 0.91 x 0.38 x 1.07 |  |
| ORRA-1267_SillTray_ElevenGlasses | PASS | 6996 | 1 | 1.36 x 0.18 x 0.17 |  |
| ORRA-1268_DoubleBench_IronFrames | PASS | 21732 | 5 | 3.20 x 1.29 x 1.01 |  |
| ORRA-1269_SeatTiers_ArcOf30 | PASS | 11600 | 12 | 3.35 x 2.38 x 1.28 |  |
| ORRA-1270_VineArbour_LongBench | WARN | 72808 | 9 | 6.33 x 4.65 x 3.13 | WARN `uv_area`: 810 of 72808 triangles (1.11%) have no UV area |
| ORRA-1271_LongTable_FourBenches | PASS | 18196 | 6 | 5.00 x 1.98 x 0.96 |  |
| ORRA-1272_CupFountain_FourSides | PASS | 34156 | 7 | 2.04 x 2.04 x 2.81 |  |
| ORRA-1273_TreePlanter_SeatRim | PASS | 51475 | 2 | 2.79 x 2.79 x 3.20 |  |
| ORRA-1274_GiantJar_SmallTree | WARN | 49013 | 3 | 1.40 x 1.33 x 3.73 | WARN `normals`: 0 zero-length/non-finite, 4.60% of corners oppose their face |
| ORRA-1275_NoticeDrum_CopperDome | WARN | 12562 | 3 | 1.72 x 1.72 x 3.70 | WARN `texel_density`: M_BM_BrassAged: 0.485x the density its 0.5 m tile implies |
| ORRA-1276_SquareSignpost_EightBoards | PASS | 17032 | 4 | 1.94 x 1.67 x 4.79 |  |
| ORRA-1277_SheetLines_ThreeFrames | WARN | 64572 | 8 | 11.29 x 2.44 x 2.97 | WARN `texel_density`: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies |
| ORRA-1278_MarketTent_MiddleMast | WARN | 24584 | 10 | 9.96 x 9.96 x 5.10 | WARN `texel_density`: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies |
| ORRA-1279_DryingStand_SixTrays | WARN | 77736 | 9 | 4.34 x 3.05 x 3.05 | WARN `uv_area`: 1000 of 77736 triangles (1.29%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 5.54x the density its 0.125 m tile implies |
| ORRA-1280_HornClock_FourDials | PASS | 32108 | 8 | 3.10 x 3.10 x 7.26 |  |
| ORRA-1280_HornClock_Bell | PASS | 7992 | 1 | 0.67 x 0.61 x 0.74 |  |

## Batch-level

- PASS `textures:M_BM_AwningStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
