# Validation: Batch_089

43 assets re-imported in Blender 5.2.6 LTS: **30 pass, 13 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1008_HarbourHouse_LongSlateRoof | PASS | 82723 | 22 | 14.49 x 8.69 x 9.92 |  |
| ORRA-1008_HarbourHouse_TwoSlateGables | PASS | 91314 | 24 | 11.95 x 9.27 x 12.86 |  |
| ORRA-0225_KitchenWall_OchreLimewash2m | WARN | 5420 | 1 | 2.00 x 0.27 x 2.95 | WARN `seam_x`: 26 of 132 capped seam vertices are more than 1 mm from the opposite edge (worst 218.5 mm): ends are closed, so a visible step, not a hole |
| ORRA-0225_KitchenWall_OchreLimewash1m | WARN | 3356 | 1 | 1.00 x 0.27 x 2.95 | WARN `seam_x`: 134 of 134 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole |
| ORRA-0228_KitchenDoorWall_DarkPosts4m | PASS | 25292 | 7 | 4.00 x 0.55 x 2.95 |  |
| ORRA-0221_KitchenFloor_DarkBoards2m | WARN | 25884 | 1 | 2.01 x 2.00 x 0.19 | WARN `seam_x`: 10 of 10 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole<br>WARN `seam_y`: 351 of 443 capped seam vertices are more than 1 mm from the opposite edge (worst 65.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-0543_FoldingDoor_Frame | PASS | 7032 | 4 | 1.84 x 0.36 x 2.45 |  |
| ORRA-0543_FoldingDoor_GlazedLeaf | PASS | 6372 | 1 | 0.45 x 0.13 x 2.28 |  |
| ORRA-0536_KitchenBalcony_WornBoards | PASS | 17732 | 4 | 2.61 x 0.94 x 0.90 |  |
| ORRA-0536_KitchenBalcony_Railing | WARN | 20664 | 3 | 2.59 x 0.92 x 0.98 | WARN `pivot`: origin is 0.100 m outside the bounds |
| ORRA-0091_BalconyNets_SkeinsAndBag | WARN | 49888 | 2 | 1.24 x 0.24 x 0.92 | WARN `pivot`: origin is 0.700 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.19x the density its 0.125 m tile implies |
| ORRA-0862_LobsterPot_TwoStorey | WARN | 33908 | 3 | 0.70 x 0.54 x 0.49 | WARN `texel_density`: M_BM_RopeFibre: 3.21x the density its 0.125 m tile implies |
| ORRA-0281_KitchenStove_ArchedFireDoor | PASS | 22988 | 3 | 0.68 x 0.62 x 2.94 |  |
| ORRA-0284_KitchenCupboard_SeaGreenStoneTop | PASS | 24728 | 2 | 1.25 x 0.53 x 0.92 |  |
| ORRA-0298_KitchenShelf_DarkBoard1m3 | PASS | 2736 | 3 | 1.30 x 0.26 x 0.27 |  |
| ORRA-0298_KitchenShelf_DarkBoard0m75 | PASS | 2736 | 3 | 0.75 x 0.24 x 0.27 |  |
| ORRA-0298_KitchenCrock_RustSpeckled | PASS | 3488 | 2 | 0.19 x 0.19 x 0.29 |  |
| ORRA-0317_KitchenJug_InkBlue | PASS | 2644 | 3 | 0.21 x 0.17 x 0.26 |  |
| ORRA-0298_PreserveJar_GoldenFruit | WARN | 4714 | 1 | 0.10 x 0.10 x 0.17 | WARN `texel_density`: M_BM_FoodSkins: 5.14x the density its 1.0 m tile implies |
| ORRA-0293_BlueLineBowls_StackOfTwo | PASS | 6368 | 1 | 0.22 x 0.22 x 0.09 |  |
| ORRA-0293_BlueLineBowl_Small | PASS | 3184 | 1 | 0.13 x 0.13 x 0.05 |  |
| ORRA-0298_SmallPot_BrownGlazeLid | PASS | 2480 | 1 | 0.11 x 0.11 x 0.12 |  |
| ORRA-0290_CopperPot_LidTwoEars | PASS | 3296 | 1 | 0.25 x 0.18 x 0.15 |  |
| ORRA-0293_FruitBowl_GoldenFruit | WARN | 8728 | 2 | 0.25 x 0.25 x 0.18 | WARN `texel_density`: M_BM_FoodSkins: 2.78x the density its 1.0 m tile implies |
| ORRA-0292_MortarPestle_DarkStone | PASS | 1536 | 2 | 0.14 x 0.14 x 0.18 |  |
| ORRA-0317_Mug_BlueBreakingOverCream | WARN | 2236 | 2 | 0.14 x 0.10 x 0.10 | WARN `texel_density`: M_BM_KitchenGlazes: 2.02x the density its 1.0 m tile implies |
| ORRA-0317_LavenderJar_DarkRuns | PASS | 11164 | 1 | 0.30 x 0.31 x 0.54 |  |
| ORRA-0273_HeartLeaf_BigTrailingPot | PASS | 22832 | 1 | 0.78 x 0.66 x 1.28 |  |
| ORRA-0273_HeartLeaf_SmallTrailingPot | PASS | 9788 | 1 | 0.45 x 0.35 x 0.74 |  |
| ORRA-0273_HeartLeaf_HangingShoots | PASS | 6016 | 0 | 0.87 x 0.20 x 0.60 |  |
| ORRA-0274_RosemaryPot_Kitchen | PASS | 44968 | 2 | 0.34 x 0.34 x 0.43 |  |
| ORRA-0274_TallLavenderPot_InFlower | PASS | 18646 | 2 | 0.62 x 0.61 x 0.89 |  |
| ORRA-0299_KitchenTable_ThickPlanks | PASS | 21496 | 6 | 1.60 x 0.98 x 0.77 |  |
| ORRA-0288_BreadBoard_TornFarmLoaf | PASS | 11548 | 2 | 0.52 x 0.35 x 0.14 |  |
| ORRA-0310_KitchenChair_BroadRail | PASS | 10740 | 2 | 0.43 x 0.56 x 0.91 |  |
| ORRA-0310_ChairCoat_TealAndRust | WARN | 24062 | 2 | 0.44 x 0.30 x 0.76 | WARN `pivot`: origin is 0.208 m outside the bounds |
| ORRA-0091_NettingShuttle_BoatShaped | WARN | 7614 | 1 | 0.37 x 0.10 x 0.04 | WARN `texel_density`: M_BM_RopeFibre: 5.51x the density its 0.125 m tile implies |
| ORRA-0091_NetHeap_ThrownOnTable | WARN | 26480 | 1 | 0.60 x 0.47 x 0.10 | WARN `texel_density`: M_BM_RopeFibre: 4.62x the density its 0.125 m tile implies |
| ORRA-0314_BlownCurtain_LooseLinen | PASS | 44506 | 0 | 1.07 x 1.37 x 1.82 |  |
| ORRA-0311_WindowSeat_GreenBoards | PASS | 19980 | 1 | 2.43 x 0.67 x 0.42 |  |
| ORRA-0301_SeatMattress_Ticking | WARN | 22904 | 1 | 2.38 x 0.64 x 0.15 | WARN `pivot`: origin is 0.415 m outside the bounds |
| ORRA-0305_Pillow_TickingLeaning | PASS | 9856 | 1 | 0.51 x 0.21 x 0.40 |  |
| ORRA-0305_Pillow_DeepRedWool | PASS | 9856 | 1 | 0.61 x 0.23 x 0.48 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarmCrust`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_BlueLine`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_BrownSalt`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HeartLeaf`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HeartLeaf_Young`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper_OldFlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenGlazes`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_KitchenTimber_BoardBrown`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber_ChairHoney`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber_HornButton`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_MarketCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OchreLimewash`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_OpenCrumb`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DoorSeaGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_TownTeal`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SlubLinen`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TickingGrey`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_BalconyGrey`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_FloorDark`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_KitchenDark`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_TableBrown`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TownMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TownStone`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoodFlame`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolTwill_DeepRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolTwill_Rust`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolTwill_Teal`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WornSlab_MortarDark`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WornSlab_WorktopSlate`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_ZincSheet`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
