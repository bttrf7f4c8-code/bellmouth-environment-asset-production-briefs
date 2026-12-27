# Validation: Batch_074

40 assets re-imported in Blender 5.2.6 LTS: **24 pass, 16 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0311_WindowSeat_Bench1m6 | PASS | 24536 | 2 | 1.63 x 0.57 x 0.55 |  |
| ORRA-0311_WindowSeat_CushionPair | PASS | 14400 | 1 | 0.38 x 0.74 x 0.45 |  |
| ORRA-0091_NetMending_NetAndShuttle | WARN | 19024 | 1 | 0.77 x 0.49 x 0.04 | WARN `texel_density`: M_BM_RopeFibre: 5.3x the density its 0.125 m tile implies<br>WARN `duplicate_faces`: 20 triangles duplicate another one in the same place |
| ORRA-0091_NetMending_TwineBall | WARN | 11510 | 1 | 0.36 x 0.16 x 0.11 | WARN `texel_density`: M_BM_RopeFibre: 5.02x the density its 0.125 m tile implies |
| ORRA-0294_Mug_BlueGlazeRun | PASS | 5192 | 2 | 0.12 x 0.09 x 0.10 |  |
| ORRA-0288_BreadBoard_TornLoaf | WARN | 3866 | 2 | 0.43 x 0.29 x 0.12 | WARN `normals`: 0 zero-length/non-finite, 1.23% of corners oppose their face |
| ORRA-0317_Jar_DriedLavender | PASS | 9626 | 1 | 0.26 x 0.33 x 0.44 |  |
| ORRA-0319_Boots_WorkPairLaced | PASS | 26008 | 1 | 0.28 x 0.36 x 0.25 |  |
| ORRA-0310_ChairBack_CoatAndScarf | WARN | 12656 | 1 | 0.70 x 0.21 x 0.65 | WARN `pivot`: origin is 0.327 m outside the bounds |
| ORRA-0036_BalconyRailing_Iron2m | PASS | 11548 | 1 | 2.00 x 0.09 x 0.95 |  |
| ORRA-0091_BalconyRailing_NetsDrying | WARN | 50820 | 2 | 1.57 x 0.18 x 0.73 | WARN `pivot`: origin is 0.248 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.53x the density its 0.125 m tile implies |
| ORRA-0314_Curtain_LinenInTheWind | WARN | 23772 | 0 | 1.70 x 0.48 x 1.91 | WARN `pivot`: origin is 0.367 m outside the bounds |
| ORRA-0273_ShelfPot_TrailingHeartLeaf | PASS | 6543 | 1 | 0.36 x 0.43 x 1.14 |  |
| ORRA-0298_WallShelf_KitchenWare | WARN | 15932 | 4 | 1.10 x 0.24 x 0.87 | WARN `texel_density`: M_BM_FoodSkins: 7.7x the density its 1.0 m tile implies |
| ORRA-0362_FishCounter_MackerelOnIce | WARN | 75304 | 1 | 1.54 x 1.07 x 0.93 | WARN `texel_density`: M_BM_SkinMackerel: 4.56x the density its 1.0 m tile implies |
| ORRA-0363_HangingScale_PanWithFish | WARN | 24548 | 2 | 0.44 x 0.36 x 1.02 | WARN `texel_density`: M_BM_SkinMackerel: 4.83x the density its 1.0 m tile implies |
| ORRA-0264_MarketLamp_WireCage | PASS | 8492 | 1 | 0.30 x 0.30 x 0.45 |  |
| ORRA-0361_PearCrate_Heaped | PASS | 31386 | 2 | 0.64 x 0.48 x 0.37 |  |
| ORRA-0362_IceTub_Zinc | PASS | 8540 | 1 | 0.66 x 0.60 x 0.29 |  |
| ORRA-0363_CounterSet_WeightsAndBags | WARN | 8480 | 3 | 0.54 x 0.46 x 0.25 | WARN `texel_density`: M_BM_RopeFibre: 4.98x the density its 0.125 m tile implies |
| ORRA-0379_StallFrame_LashedPoles | WARN | 51394 | 6 | 3.80 x 3.27 x 2.78 | WARN `texel_density`: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies |
| ORRA-0379_StallCloth_StripedInTheWind | WARN | 20372 | 0 | 3.57 x 3.64 x 1.13 | WARN `pivot`: origin is 2.218 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.54x the density its 0.125 m tile implies |
| ORRA-0166_FigTree_OldLeaning | WARN | 100904 | 3 | 5.79 x 5.26 x 4.74 | WARN `texel_density`: M_BM_FoodSkins: 3.04x the density its 1.0 m tile implies |
| ORRA-0175_FigBough_OverTheGate | WARN | 17415 | 2 | 3.22 x 1.54 x 1.11 | WARN `texel_density`: M_BM_FoodSkins: 3x the density its 1.0 m tile implies |
| ORRA-0194_LavenderClump_InFlower | PASS | 50372 | 0 | 1.64 x 1.66 x 0.98 |  |
| ORRA-0188_RosemaryShrub_Upright | PASS | 50198 | 0 | 1.19 x 1.25 x 1.00 |  |
| ORRA-0271_GardenTable_Planks1m8 | PASS | 13460 | 5 | 1.80 x 0.84 x 0.75 |  |
| ORRA-0317_EnamelJug_GardenSprigs | PASS | 9204 | 2 | 0.38 x 0.30 x 0.48 |  |
| ORRA-0299_TeaTowel_OverTableEdge | PASS | 21696 | 0 | 0.48 x 0.38 x 0.33 |  |
| ORRA-0401_HandcartLoad_Melons | WARN | 31208 | 3 | 1.51 x 0.78 x 0.64 | WARN `pivot`: origin is 0.573 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.16x the density its 0.125 m tile implies |
| ORRA-0364_Melon_CutOnBoard | PASS | 3834 | 3 | 0.48 x 0.34 x 0.25 |  |
| ORRA-0320_WashBasket_HeapedLinen | PASS | 70032 | 1 | 0.62 x 0.58 x 0.48 |  |
| ORRA-0320_WashBasket_FoldedLinen | PASS | 38020 | 2 | 0.70 x 0.48 x 0.36 |  |
| ORRA-0277_WashLine_ThreeSheets | WARN | 43864 | 0 | 2.48 x 0.36 x 1.32 | WARN `texel_density`: M_BM_RopeFibre: 3.38x the density its 0.125 m tile implies |
| ORRA-0311_Cat_AsleepCurled | PASS | 59756 | 1 | 0.32 x 0.37 x 0.15 |  |
| ORRA-0424_Swallow_Gliding | PASS | 30564 | 0 | 0.23 x 0.39 x 0.04 |  |
| ORRA-0424_Swallow_TightTurn | PASS | 30564 | 0 | 0.23 x 0.21 x 0.27 |  |
| ORRA-0424_Swallow_OnTheWire | PASS | 12132 | 1 | 0.13 x 0.04 x 0.16 |  |
| ORRA-0439_SwallowNest_OnTheWall | PASS | 10838 | 1 | 0.16 x 0.11 x 0.11 |  |
| ORRA-0439_SwallowNest_RowOfThree | PASS | 31864 | 1 | 0.57 x 0.09 x 0.14 |  |

## Batch-level

- PASS `textures:M_BM_BarkFig`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BladderWeed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrumb`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStripedYellow`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Enamel`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Enamel_RimBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Eyes`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_GlazeBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_SlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Horn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_IceShards`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenQuilted_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MelonSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinCatTabby`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinMackerel`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinSwallow`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinSwallowAtRest`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_MarketBrown`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WashLinen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WashLinen_Blue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolKnit_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolKnit_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WrapPaper`: BC, N, ORM at 512 px
- PASS `textures:M_BM_ZincSheet`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
