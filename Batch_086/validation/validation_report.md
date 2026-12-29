# Validation: Batch_086

29 assets re-imported in Blender 5.2.6 LTS: **20 pass, 9 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1213_FieldWall_MossBoulders4m | PASS | 31090 | 1 | 4.33 x 1.47 x 1.18 |  |
| ORRA-1211_BoulderChannel_Bank4m | PASS | 19249 | 1 | 4.24 x 1.34 x 1.46 |  |
| ORRA-1211_BoulderChannel_BendOuterBank | PASS | 21613 | 4 | 5.51 x 2.66 x 1.46 |  |
| ORRA-1211_BoulderChannel_BendInnerBank | WARN | 18817 | 4 | 3.80 x 2.04 x 1.41 | WARN `pivot`: origin is 0.031 m outside the bounds |
| ORRA-1211_BoulderChannel_Bed4m | WARN | 7500 | 1 | 4.00 x 1.48 x 0.23 | WARN `pivot`: origin is 0.828 m outside the bounds |
| ORRA-1211_BoulderChannel_Water4m | WARN | 4800 | 0 | 4.00 x 1.52 x 0.02 | WARN `pivot`: origin is 0.540 m outside the bounds |
| ORRA-1211_BoulderChannel_BendBed | WARN | 8920 | 4 | 4.69 x 2.77 x 0.24 | WARN `pivot`: origin is 0.814 m outside the bounds |
| ORRA-1211_BoulderChannel_BendWater | WARN | 5460 | 0 | 4.71 x 2.82 x 0.02 | WARN `pivot`: origin is 0.540 m outside the bounds |
| ORRA-1207_ChardPlant_RedRibs | PASS | 6795 | 0 | 1.01 x 1.10 x 0.65 |  |
| ORRA-1207_ChardPlant_BroadGreen | PASS | 6965 | 0 | 1.10 x 1.17 x 0.77 |  |
| ORRA-1207_ChardRow_RuffledMix4m | PASS | 30006 | 0 | 4.64 x 1.19 x 0.79 |  |
| ORRA-1207_BushBeanRow_InFlower4m | PASS | 14902 | 0 | 4.30 x 0.83 x 0.59 |  |
| ORRA-1209_CaneRow_SplitStakesDense4m | PASS | 17542 | 1 | 4.24 x 0.99 x 1.96 |  |
| ORRA-1208_BeanRow_GlasshouseDense3m | PASS | 27536 | 1 | 3.23 x 0.75 x 2.46 |  |
| ORRA-1216_LongGlasshouse_PottingBench | PASS | 56910 | 2 | 2.48 x 0.67 x 1.33 |  |
| ORRA-1361_FieldCrate_YoungGreens | PASS | 13056 | 1 | 0.91 x 0.68 x 0.36 |  |
| ORRA-1361_FieldCrate_YoungGreensOnTop | PASS | 24652 | 1 | 0.86 x 0.69 x 0.63 |  |
| ORRA-1210_FieldStake_SplitChestnut | PASS | 272 | 1 | 0.13 x 0.07 x 1.70 |  |
| ORRA-1193_PurpleSpikes_BankClump | PASS | 6047 | 0 | 0.68 x 0.74 x 1.21 |  |
| ORRA-1211_BoulderChannel_SluiceGate | PASS | 42955 | 6 | 0.65 x 2.47 x 2.24 |  |
| ORRA-1211_BoulderChannel_SluiceWater | WARN | 10552 | 0 | 2.32 x 1.48 x 0.49 | WARN `pivot`: origin is 0.319 m outside the bounds |
| ORRA-1378_MarketTent_PitchedCream | WARN | 26868 | 6 | 5.00 x 4.51 x 3.02 | WARN `texel_density`: M_BM_RopeFibre: 2.83x the density its 0.125 m tile implies |
| ORRA-1378_MarketTent_LeanToCream | WARN | 16204 | 6 | 4.19 x 3.29 x 2.71 | WARN `texel_density`: M_BM_RopeFibre: 2.83x the density its 0.125 m tile implies |
| ORRA-1009_RiverHouse_ShutteredLoft | PASS | 108745 | 31 | 12.15 x 10.68 x 13.53 |  |
| ORRA-1007_RiverHouse_ClayGable | PASS | 105294 | 24 | 11.81 x 10.07 x 9.51 |  |
| ORRA-1009_RiverHouse_PaleTall | PASS | 82778 | 13 | 6.99 x 9.43 x 12.14 |  |
| ORRA-1007_RiverHouse_LeanToShop | PASS | 72996 | 23 | 9.65 x 9.61 x 9.03 |  |
| ORRA-1008_RiverHouse_TwoRoofs | PASS | 112468 | 25 | 12.59 x 9.13 x 11.03 |  |
| ORRA-0166_PearTree_LongLimb | WARN | 158452 | 2 | 4.73 x 3.34 x 4.81 | WARN `normals`: 0 zero-length/non-finite, 1.09% of corners oppose their face |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron_RustBrown`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ChardLeaf`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GrassSoil`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_FieldStone`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_TownTeal`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RiverStone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas_MarketCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_BenchGrey`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_PoleBrown`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_WetDark`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TownMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TownStone`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
