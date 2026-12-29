# Validation: Batch_085

22 assets re-imported in Blender 5.2.6 LTS: **18 pass, 4 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1063_BakeryHouse_StoneBrick | PASS | 163420 | 22 | 8.27 x 9.37 x 10.38 |  |
| ORRA-1008_OldCornerHouse_BalconyClayHip | PASS | 139638 | 23 | 9.96 x 8.81 x 9.53 |  |
| ORRA-1007_OldNarrowHouse_SlateHip | PASS | 103438 | 23 | 6.39 x 9.57 x 9.40 |  |
| ORRA-1009_OldGableHouse_ThreeStorey | PASS | 163450 | 14 | 8.29 x 9.59 x 11.68 |  |
| ORRA-0101_WornSlabs_Street4x4 | PASS | 15663 | 1 | 4.66 x 4.00 x 0.28 |  |
| ORRA-0601_WornSlabs_Street4x4_SettMend | PASS | 23507 | 1 | 4.66 x 4.00 x 0.28 |  |
| ORRA-0102_WornFootway_RoundedKerb4m | PASS | 7480 | 1 | 5.32 x 1.70 x 0.40 |  |
| ORRA-0110_WornRunnel_4m | PASS | 4388 | 1 | 4.75 x 0.84 x 0.30 |  |
| ORRA-0110_WornRunnel_Water4m | WARN | 17216 | 0 | 4.00 x 0.59 x 0.01 | WARN `pivot`: origin is 0.124 m outside the bounds |
| ORRA-1103_WornSlabs_TramTrack4m | PASS | 5192 | 1 | 5.08 x 2.40 x 0.27 |  |
| ORRA-1063_BakeryFront_TealOven | PASS | 100704 | 10 | 6.47 x 3.44 x 3.67 |  |
| ORRA-1073_BakeryAwning_SaggingCanvas | PASS | 16788 | 1 | 4.87 x 1.47 x 1.16 |  |
| ORRA-1288_BakeryLoaves_FlouredRow | PASS | 15630 | 1 | 1.83 x 0.68 x 0.21 |  |
| ORRA-1284_BakeryTowel_BlueStripes | PASS | 3516 | 0 | 0.44 x 0.29 x 0.57 |  |
| ORRA-1241_WashArcade_TwoArches | PASS | 40430 | 17 | 7.69 x 0.81 x 4.78 |  |
| ORRA-1241_WashArcade_Parapet | WARN | 3240 | 1 | 2.43 x 0.47 x 1.41 | WARN `pivot`: origin is 0.066 m outside the bounds |
| ORRA-1241_WashTrough_6m | PASS | 22756 | 5 | 6.01 x 1.71 x 0.95 |  |
| ORRA-1241_WashTrough_Water6m | WARN | 18480 | 0 | 5.38 x 1.11 x 0.02 | WARN `pivot`: origin is 0.494 m outside the bounds |
| ORRA-1241_WashRiser_RedWheel | PASS | 19696 | 5 | 1.71 x 0.57 x 3.71 |  |
| ORRA-1241_WashRiser_Streams | WARN | 4712 | 0 | 0.84 x 0.13 x 0.42 | WARN `pivot`: origin is 0.587 m outside the bounds |
| ORRA-0401_MelonCart_DarkPlanks | PASS | 40044 | 10 | 2.10 x 1.37 x 1.06 |  |
| ORRA-1120_LaneSteps_NarrowBlackRails_1m9 | PASS | 82646 | 17 | 4.33 x 1.63 x 3.38 |  |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe_SheetBrown`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CountryLoaves`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FlouredCrust`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_ValveRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointCalm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_OldMortar`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_TownTeal`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RailIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SettCalm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StripedTowel`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_OldDark`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TownMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TownStone`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WornSlab`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
