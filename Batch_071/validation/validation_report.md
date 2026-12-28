# Validation: Batch_071

16 assets re-imported in Blender 5.2.6 LTS: **9 pass, 7 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1405_CargoSteamer | PASS | 288970 | 59 | 47.49 x 8.12 x 20.86 |  |
| ORRA-1405_CargoSteamer_Lifeboat | PASS | 16908 | 12 | 5.71 x 1.79 x 1.13 |  |
| ORRA-1090_Stocks_TimberHull | WARN | 57940 | 22 | 22.22 x 6.41 x 4.99 | WARN `pivot`: origin is 0.999 m outside the bounds |
| ORRA-1090_Stocks_KeelBlocks | PASS | 6556 | 3 | 0.41 x 1.47 x 1.01 |  |
| ORRA-1090_Stocks_BilgeShore | WARN | 3224 | 2 | 0.34 x 2.09 x 2.68 | WARN `texel_density`: M_BM_RopeFibre: 2.46x the density its 0.125 m tile implies |
| ORRA-1090_Stocks_SteamBox | PASS | 46500 | 8 | 8.78 x 1.00 x 2.90 |  |
| ORRA-1090_Scaffold_Bay3m | WARN | 21224 | 6 | 3.27 x 1.80 x 5.45 | WARN `texel_density`: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies |
| ORRA-1090_Scaffold_End | WARN | 3488 | 4 | 0.34 x 1.80 x 5.45 | WARN `texel_density`: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies |
| ORRA-1090_Scaffold_StairBay | WARN | 60356 | 21 | 4.44 x 2.86 x 5.45 | WARN `texel_density`: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies |
| ORRA-1412_Plane_Body | WARN | 90442 | 13 | 8.82 x 3.84 x 2.84 | WARN `texel_density`: M_BM_RopeFibre: 2.95x the density its 0.125 m tile implies |
| ORRA-1412_Plane_WingLeft | PASS | 3988 | 5 | 2.06 x 5.88 x 1.78 |  |
| ORRA-1412_Plane_WingRight | PASS | 3892 | 5 | 1.75 x 5.88 x 1.78 |  |
| ORRA-1412_Plane_Propeller | PASS | 2452 | 2 | 0.16 x 0.21 x 2.20 |  |
| ORRA-1412_Plane_CockpitFront | PASS | 57628 | 2 | 2.47 x 1.53 x 1.22 |  |
| ORRA-1412_Plane_WheelChocks | WARN | 1960 | 2 | 0.79 x 0.47 x 0.14 | WARN `texel_density`: M_BM_RopeFibre: 2.37x the density its 0.125 m tile implies |
| ORRA-1412_Plane_BoardingSteps | PASS | 8686 | 3 | 0.94 x 1.08 x 1.64 |  |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DopedLinen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullBlack`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TyreRubber`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
