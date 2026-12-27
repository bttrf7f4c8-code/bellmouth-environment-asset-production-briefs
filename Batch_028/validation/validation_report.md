# Validation: Batch_028

41 assets re-imported in Blender 5.2.6 LTS: **28 pass, 13 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0781_CornerStove_ArchedDoor | PASS | 9706 | 2 | 0.64 x 0.54 x 2.42 |  |
| ORRA-0782_OvenBulge_SlateCone | PASS | 11448 | 2 | 2.13 x 0.99 x 2.58 |  |
| ORRA-0782_OvenBulge_MouthFront | WARN | 5320 | 2 | 1.24 x 0.34 x 0.85 | WARN `pivot`: origin is 0.696 m outside the bounds |
| ORRA-0783_TiledArch_FireBasket | PASS | 15964 | 3 | 1.14 x 0.35 x 1.16 |  |
| ORRA-0784_GreenCupboard_KneadingSlide | PASS | 7364 | 2 | 1.03 x 0.74 x 0.90 |  |
| ORRA-0785_WallSlab_IronBrackets | WARN | 10268 | 4 | 1.10 x 0.50 x 0.94 | WARN `pivot`: origin is 0.094 m outside the bounds |
| ORRA-0786_RoundBoard_RimAndScraper | WARN | 1636 | 1 | 0.46 x 0.58 x 0.08 | WARN `texel_density`: M_BM_RopeFibre: 4.17x the density its 0.125 m tile implies |
| ORRA-0787_TaperedPin_LeatherLoop | PASS | 3600 | 1 | 0.52 x 0.06 x 0.04 |  |
| ORRA-0788_CutLoaf_SmallBoard | PASS | 8292 | 2 | 0.57 x 0.50 x 0.18 |  |
| ORRA-0789_PegRail_NarrowShelf | PASS | 14012 | 2 | 0.82 x 0.15 x 0.56 |  |
| ORRA-0790_SmallPot_BailHandle | PASS | 3876 | 1 | 0.23 x 0.23 x 0.19 |  |
| ORRA-0791_OneCupKettle_SideGrip | PASS | 3568 | 3 | 0.26 x 0.21 x 0.15 |  |
| ORRA-0792_HandMortar_PouringLip | WARN | 2478 | 1 | 0.18 x 0.16 x 0.08 | WARN `uv_area`: 54 of 2478 triangles (2.18%) have no UV area |
| ORRA-0793_BatterBowl_LoopHandle | WARN | 6488 | 2 | 0.29 x 0.25 x 0.18 | WARN `texel_density`: M_BM_RopeFibre: 6.32x the density its 0.125 m tile implies |
| ORRA-0794_ShellDish_FlutedRim | PASS | 2944 | 1 | 0.21 x 0.21 x 0.05 |  |
| ORRA-0795_TastingSpoon_HookEnd | PASS | 1856 | 2 | 0.22 x 0.04 x 0.03 |  |
| ORRA-0796_HerbBoard_RockerKnife | WARN | 4905 | 2 | 0.41 x 0.23 x 0.05 | WARN `texel_density`: M_BM_BarkFissured: 4.45x the density its 1.0 m tile implies |
| ORRA-0797_HangingSafe_LatticeDoor | WARN | 13416 | 1 | 0.69 x 0.36 x 0.80 | WARN `texel_density`: M_BM_FoodSkins: 2.99x the density its 1.0 m tile implies |
| ORRA-0798_BracketShelves_SpiceJars | WARN | 26099 | 2 | 1.06 x 0.31 x 0.85 | WARN `texel_density`: M_BM_FoodSkins: 5.48x the density its 1.0 m tile implies; M_BM_BarkFissured: 2.11x the density its 1.0 m tile implies |
| ORRA-0799_DropLeafTable_GateLeg | PASS | 6036 | 5 | 1.02 x 0.73 x 0.75 |  |
| ORRA-0800_WallBasin_CopperBowl | WARN | 8492 | 3 | 0.66 x 0.44 x 1.44 | WARN `pivot`: origin is 0.282 m outside the bounds |
| ORRA-1281_BakeryRange_CopperHood | PASS | 32290 | 6 | 2.72 x 1.06 x 3.03 |  |
| ORRA-1282_TownOven_TwoMouths | PASS | 56938 | 5 | 4.48 x 4.31 x 4.05 |  |
| ORRA-1283_HallHearth_CeramicColumns | PASS | 28676 | 5 | 3.07 x 0.92 x 3.01 |  |
| ORRA-1284_BakeryBench_DoughTroughs | WARN | 64000 | 8 | 3.71 x 0.94 x 2.03 | WARN `texel_density`: M_BM_RopeFibre: 4.95x the density its 0.125 m tile implies |
| ORRA-1285_StoneIsland_FourPiers | PASS | 24964 | 6 | 2.81 x 1.25 x 0.92 |  |
| ORRA-1286_LongBoard_ThreeRims | PASS | 4420 | 2 | 1.80 x 0.68 x 0.16 |  |
| ORRA-1287_DoughRoller_OnCradle | PASS | 3712 | 4 | 1.03 x 0.23 x 0.18 |  |
| ORRA-1288_CarryBoard_SixteenLoaves | PASS | 30324 | 2 | 2.33 x 0.53 x 0.28 |  |
| ORRA-1289_OvalRack_CeilingChains | WARN | 36784 | 2 | 1.60 x 0.71 x 1.53 | WARN `texel_density`: M_BM_FoodSkins: 3.03x the density its 1.0 m tile implies |
| ORRA-1290_StockCauldron_IronStand | PASS | 9364 | 2 | 0.82 x 0.92 x 1.02 |  |
| ORRA-1291_TeaUrn_TwoTaps | PASS | 9548 | 3 | 0.41 x 0.50 x 0.64 |  |
| ORRA-1292_FloorMortar_GuidedPestle | PASS | 20296 | 6 | 0.86 x 0.89 x 2.01 |  |
| ORRA-1293_DoughBasin_TwoLugs | PASS | 7852 | 4 | 0.70 x 0.59 x 0.25 |  |
| ORRA-1294_FishPlatter_OvalLugs | PASS | 6564 | 1 | 0.76 x 0.41 x 0.06 |  |
| ORRA-1295_StirPaddle_BrassShoe | WARN | 4512 | 2 | 1.46 x 0.13 x 0.05 | WARN `uv_area`: 144 of 4512 triangles (3.19%) have no UV area |
| ORRA-1296_BreadBoard_CrumbTrough | PASS | 7904 | 2 | 0.89 x 0.50 x 0.19 |  |
| ORRA-1297_PantryWall_ThreeBays | WARN | 106730 | 2 | 2.77 x 0.55 x 2.34 | WARN `texel_density`: M_BM_FoodSkins: 4.02x the density its 1.0 m tile implies |
| ORRA-1298_SpiceWall_DrawersAndJars | PASS | 48712 | 2 | 1.84 x 0.23 x 1.40 |  |
| ORRA-1299_HallTable_EighteenSeats | PASS | 6204 | 5 | 4.80 x 0.96 x 0.76 |  |
| ORRA-1300_WashTrough_CopperPipe | PASS | 22566 | 6 | 2.78 x 0.64 x 2.30 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrumb`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CheeseAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FlourHeap`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
