# Validation: Batch_084

27 assets re-imported in Blender 5.2.6 LTS: **22 pass, 5 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1406_CabinBoat11m_GreenHull | WARN | 192305 | 62 | 11.77 x 3.95 x 9.14 | WARN `degenerate_triangles`: 248 of 192305 triangles have (near) zero area |
| ORRA-0085_MooringLine_Slack4m4 | PASS | 27212 | 0 | 4.80 x 0.32 x 0.55 |  |
| ORRA-0085_MooringLine_FallingAway4m | PASS | 25724 | 0 | 4.36 x 0.32 x 0.99 |  |
| ORRA-1216_LongGlasshouse_Bay3m | PASS | 73608 | 12 | 3.04 x 5.83 x 4.91 |  |
| ORRA-1216_LongGlasshouse_VentBay3m | PASS | 89928 | 14 | 3.04 x 5.83 x 5.35 |  |
| ORRA-1216_LongGlasshouse_DoorBay3m | PASS | 70800 | 16 | 3.04 x 5.86 x 4.91 |  |
| ORRA-1216_LongGlasshouse_DoorLeaf | PASS | 11988 | 1 | 1.44 x 0.17 x 2.19 |  |
| ORRA-1216_LongGlasshouse_Gable | PASS | 51168 | 8 | 0.40 x 5.61 x 5.19 |  |
| ORRA-1216_LongGlasshouse_DownPipe | PASS | 6536 | 1 | 0.25 x 0.30 x 2.26 |  |
| ORRA-1260_PumpHall_RibCoverPlates | WARN | 46276 | 12 | 0.36 x 13.10 x 7.48 | WARN `pivot`: origin is 0.994 m outside the bounds |
| ORRA-1249_SluiceStand_BigScrew | PASS | 15148 | 4 | 0.50 x 0.56 x 2.44 |  |
| ORRA-1249_CopperMain_Bay4m | PASS | 6664 | 2 | 4.00 x 0.52 x 0.80 |  |
| ORRA-1249_CopperMain_EndCap | PASS | 708 | 1 | 0.10 x 0.26 x 0.26 |  |
| ORRA-1260_PumpHall_KerbStone_Towel | PASS | 36380 | 1 | 0.79 x 0.83 x 0.70 |  |
| ORRA-1248_MainPipe_CopperBendsOverFlange | PASS | 15388 | 5 | 0.48 x 1.61 x 1.62 |  |
| ORRA-1140_FarHill_RockyScrub260m | PASS | 31532 | 0 | 260.00 x 150.00 x 63.69 |  |
| ORRA-1140_FarHill_RockyRidge380m | PASS | 35297 | 0 | 380.00 x 200.00 x 83.72 |  |
| ORRA-1116_StoneBridge_RiverPier_LowPyramid | PASS | 49124 | 8 | 2.63 x 9.32 x 6.89 |  |
| ORRA-1116_StoneBridge_FloodArch_Wide | PASS | 100750 | 13 | 4.60 x 5.31 x 6.85 |  |
| ORRA-1116_StoneBridge_BatteredAbutment_BronzeDoor | PASS | 122112 | 9 | 6.00 x 7.33 x 6.85 |  |
| ORRA-1116_StoneBridge_PierPipe_OverParapet | WARN | 7304 | 3 | 4.03 x 0.56 x 2.92 | WARN `pivot`: origin is 2.520 m outside the bounds |
| ORRA-1120_LaneSteps_IronRails_2m45 | PASS | 121796 | 20 | 5.48 x 2.47 x 3.47 |  |
| ORRA-1156_RiverStones_LooseSpread4m | PASS | 32970 | 9 | 4.17 x 2.90 x 0.34 |  |
| ORRA-1156_RiverBoulder_WaterWorn | PASS | 22598 | 1 | 1.90 x 1.52 x 0.89 |  |
| ORRA-1156_RiverStones_WaterWornGroup | PASS | 11269 | 3 | 1.60 x 1.16 x 0.52 |  |
| ORRA-1116_StoneBridge_RiverMoss_PierLowPyramid | WARN | 26978 | 0 | 2.63 x 9.24 x 3.09 | WARN `pivot`: origin is 2.232 m outside the bounds |
| ORRA-1116_StoneBridge_RiverMoss_AbutmentBronzeDoor | WARN | 18563 | 0 | 5.99 x 7.17 x 3.91 | WARN `pivot`: origin is 1.424 m outside the bounds |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BronzeVerdigris`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CopperPipe_SheetBrown`: BC, N, ORM at 512 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarRock`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarSlope`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_MainPipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite_BoatGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RiverStone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute_BathBrown`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TreeCards`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
