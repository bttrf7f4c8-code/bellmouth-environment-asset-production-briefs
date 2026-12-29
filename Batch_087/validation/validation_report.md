# Validation: Batch_087

26 assets re-imported in Blender 5.2.6 LTS: **17 pass, 9 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1115_OldPier_Span5m | PASS | 48008 | 3 | 5.00 x 3.55 x 1.62 |  |
| ORRA-1115_OldPier_Span5mMended | WARN | 51992 | 3 | 5.00 x 3.56 x 1.59 | WARN `texel_density`: M_BM_RopeFibre: 2.42x the density its 0.125 m tile implies |
| ORRA-1115_OldPier_BentWeedPiles | WARN | 30808 | 6 | 0.63 x 4.34 x 4.88 | WARN `pivot`: origin is 0.325 m outside the bounds |
| ORRA-1115_OldPier_BentRakedStruts | WARN | 43200 | 12 | 3.84 x 4.34 x 4.88 | WARN `pivot`: origin is 0.325 m outside the bounds |
| ORRA-1115_OldPier_PileStumps | WARN | 22524 | 4 | 3.21 x 0.77 x 3.35 | WARN `pivot`: origin is 0.850 m outside the bounds |
| ORRA-0379_LashedStall_Frame | WARN | 53610 | 9 | 5.17 x 3.28 x 2.99 | WARN `texel_density`: M_BM_RopeFibre: 2.11x the density its 0.125 m tile implies |
| ORRA-0379_LashedStall_BillowingCloth | WARN | 27080 | 0 | 5.67 x 3.80 x 0.66 | WARN `pivot`: origin is 2.219 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.41x the density its 0.125 m tile implies |
| ORRA-0379_CanvasSwags_Cream5m | WARN | 17724 | 0 | 5.47 x 3.04 x 0.63 | WARN `texel_density`: M_BM_RopeFibre: 3.55x the density its 0.125 m tile implies |
| ORRA-0379_CornerSail_TwoPosts | WARN | 22408 | 2 | 4.05 x 4.98 x 4.71 | WARN `texel_density`: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies |
| ORRA-0264_MarketLamp_PrismGlass | PASS | 9660 | 2 | 0.36 x 0.36 x 0.38 |  |
| ORRA-1378_MarketRow_Behind6m | PASS | 75802 | 9 | 6.80 x 2.99 x 2.78 |  |
| ORRA-0362_FishBin_BigMackerel | PASS | 132040 | 1 | 1.62 x 1.03 x 0.91 |  |
| ORRA-0362_Mackerel_BigSingle | PASS | 1588 | 1 | 0.54 x 0.13 x 0.06 |  |
| ORRA-0361_PearCrate_LargePears | PASS | 34272 | 2 | 0.76 x 0.50 x 0.45 |  |
| ORRA-0364_PearBasket_Willow | PASS | 31190 | 1 | 0.56 x 0.44 x 0.37 |  |
| ORRA-0364_LettuceBasket_Willow | WARN | 53859 | 1 | 0.79 x 0.56 x 0.42 | WARN `texel_density`: M_BM_ChardLeaf_Lettuce: 4.13x the density its 1.0 m tile implies |
| ORRA-0368_PaperBag_BrownOpen | PASS | 18372 | 1 | 0.34 x 0.25 x 0.37 |  |
| ORRA-0363_ChainScale_WideBrassPan | PASS | 21168 | 2 | 0.53 x 0.48 x 1.34 |  |
| ORRA-0363_BrassWeight_OnBlock | PASS | 2324 | 2 | 0.17 x 0.13 x 0.17 |  |
| ORRA-0386_StavePail_Small | PASS | 4052 | 1 | 0.21 x 0.21 x 0.17 |  |
| ORRA-0147_WeedRocks_LongBoulder | PASS | 26597 | 2 | 4.65 x 2.91 x 1.30 |  |
| ORRA-0147_WeedRocks_Cluster | PASS | 30158 | 6 | 4.33 x 2.73 x 1.16 |  |
| ORRA-0147_WeedRocks_FlatLedge | PASS | 43217 | 2 | 5.11 x 3.01 x 0.61 |  |
| ORRA-0149_LowTideSandBank_17m | PASS | 20930 | 7 | 17.00 x 7.20 x 0.71 |  |
| ORRA-1140_NearHeadland_MeadowPoint200m | PASS | 48340 | 0 | 202.75 x 118.00 x 32.33 |  |
| ORRA-1216_ShoreGlasshouse_14m | PASS | 1566 | 1 | 14.26 x 6.86 x 6.05 |  |

## Batch-level

- PASS `textures:M_BM_BagPaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BladderWeed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BladderWeed_Olive`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ChardLeaf_Lettuce`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStripesOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarGlassPanes`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarRock`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarSlope_MeadowGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IceSlush`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_FarPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_MarketCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RiverPebbles`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ShoreRock`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinMackerelBlue`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinMackerelSilver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinPearGolden`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_CrateGrey`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_PierGrey`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_PileDark`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_PostBrown`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TreeCards`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WetSand`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
