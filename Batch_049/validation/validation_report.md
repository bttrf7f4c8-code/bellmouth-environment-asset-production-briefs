# Validation: Batch_049

177 assets re-imported in Blender 5.2.6 LTS: **92 pass, 85 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1561_SailArcade_Front | WARN | 12186 | 8 | 4.00 x 0.92 x 3.30 | WARN `texel_density`: M_BM_RopeFibre: 2.74x the density its 0.125 m tile implies |
| ORRA-1561_SailArcade_Glass | WARN | 436 | 0 | 2.63 x 0.01 x 1.45 | WARN `pivot`: origin is 0.887 m outside the bounds |
| ORRA-1561_SailArcade_DoorLeaf | PASS | 2228 | 1 | 0.90 x 0.17 x 1.98 |  |
| ORRA-1561_SailArcade_CeilingRolls | WARN | 2364 | 1 | 2.44 x 0.55 x 0.37 | WARN `texel_density`: M_BM_RopeFibre: 2.56x the density its 0.125 m tile implies |
| ORRA-1561_ArcadeStone_4m | WARN | 8976 | 6 | 4.01 x 2.46 x 3.30 | WARN `seam_x`: all 494 open seam vertices lie within 1 mm of the opposite edge; 6 of 19 capped seam vertices are more than 1 mm from the opposite edge (worst 41.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-1562_PantryArcade_Front | WARN | 24262 | 9 | 4.00 x 0.62 x 3.30 | WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.26x the density its 1.0 m tile implies; M_BM_FishSkins: 4.14x the density its 1.0 m tile implies |
| ORRA-1562_PantryArcade_Wicket | WARN | 1254 | 1 | 0.80 x 0.09 x 0.88 | WARN `pivot`: origin is 0.060 m outside the bounds |
| ORRA-1562_PantryArcade_NightBoard | PASS | 604 | 1 | 0.45 x 0.07 x 1.23 |  |
| ORRA-1562_PantryArcade_GoodsWall | WARN | 38960 | 1 | 3.96 x 0.40 x 2.70 | WARN `pivot`: origin is 1.642 m outside the bounds |
| ORRA-1562_ArcadeTimber_4m | PASS | 8608 | 4 | 4.00 x 2.45 x 3.30 |  |
| ORRA-1563_BreadCase_Bench | PASS | 6336 | 5 | 1.95 x 0.85 x 2.72 |  |
| ORRA-1563_BreadCase_Glass | WARN | 48 | 0 | 1.54 x 0.32 x 1.25 | WARN `pivot`: origin is 0.910 m outside the bounds |
| ORRA-1563_BreadCase_SlidingPane | PASS | 368 | 1 | 0.78 x 0.07 x 1.27 |  |
| ORRA-1563_BreadCase_Bread | WARN | 7200 | 1 | 1.48 x 0.42 x 0.94 | WARN `pivot`: origin is 0.013 m outside the bounds |
| ORRA-1564_HerbArcade_Front | PASS | 17960 | 8 | 4.00 x 0.63 x 3.30 |  |
| ORRA-1564_HerbArcade_Glass | WARN | 460 | 0 | 3.06 x 0.01 x 1.80 | WARN `pivot`: origin is 0.650 m outside the bounds |
| ORRA-1564_HerbArcade_DoorLeaf | PASS | 2560 | 1 | 0.90 x 0.17 x 2.04 |  |
| ORRA-1564_ArcadeBrick_4m | WARN | 7722 | 9 | 4.01 x 2.45 x 3.30 | WARN `seam_x`: all 494 open seam vertices lie within 1 mm of the opposite edge; 3 of 3 capped seam vertices are more than 1 mm from the opposite edge (worst 38.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-1565_TailorArcade_Front | PASS | 12830 | 10 | 4.00 x 1.13 x 3.30 |  |
| ORRA-1565_TailorArcade_Glass | WARN | 264 | 0 | 3.16 x 0.86 x 1.92 | WARN `pivot`: origin is 0.450 m outside the bounds |
| ORRA-1565_TailorArcade_DoorLeaf | PASS | 1836 | 1 | 0.88 x 0.17 x 2.06 |  |
| ORRA-1565_ArcadeIron_4m | PASS | 14522 | 4 | 4.00 x 2.45 x 3.30 |  |
| ORRA-1566_FishArcade_Front | WARN | 14522 | 12 | 4.00 x 1.14 x 3.30 | WARN `texel_density`: M_BM_FishSkins: 2.83x the density its 1.0 m tile implies |
| ORRA-1566_FishArcade_Catch | WARN | 19056 | 1 | 1.85 x 0.97 x 0.57 | WARN `pivot`: origin is 1.750 m outside the bounds<br>WARN `texel_density`: M_BM_FishSkins: 4.98x the density its 1.0 m tile implies |
| ORRA-1567_TeaArcade_Front | PASS | 11344 | 10 | 4.00 x 0.90 x 3.30 |  |
| ORRA-1567_TeaArcade_Glass | WARN | 96 | 0 | 3.00 x 0.02 x 0.59 | WARN `pivot`: origin is 1.817 m outside the bounds |
| ORRA-1567_TeaArcade_DoorLeaf | PASS | 2528 | 1 | 0.88 x 0.17 x 2.02 |  |
| ORRA-1567_TeaArcade_Sash | PASS | 992 | 1 | 0.95 x 0.04 x 0.73 |  |
| ORRA-1567_TeaArcade_Stool | PASS | 876 | 1 | 0.33 x 0.34 x 0.72 |  |
| ORRA-1568_PotteryArcade_Front | PASS | 27752 | 11 | 4.00 x 1.24 x 3.30 |  |
| ORRA-1568_PotteryArcade_Glass | WARN | 144 | 0 | 0.88 x 0.00 x 0.30 | WARN `pivot`: origin is 2.061 m outside the bounds |
| ORRA-1568_PotteryArcade_DoorLeaf | WARN | 2046 | 1 | 0.90 x 0.09 x 1.98 | WARN `pivot`: origin is 0.010 m outside the bounds |
| ORRA-1568_PotteryArcade_Ware | WARN | 8008 | 1 | 1.59 x 0.81 x 0.78 | WARN `pivot`: origin is 0.300 m outside the bounds |
| ORRA-1569_RepairCabin_Body | WARN | 16238 | 8 | 2.28 x 1.12 x 2.61 | WARN `texel_density`: M_BM_RopeFibre: 2.78x the density its 0.125 m tile implies |
| ORRA-1569_RepairCabin_Glass | WARN | 216 | 0 | 1.92 x 0.76 x 1.11 | WARN `pivot`: origin is 0.998 m outside the bounds |
| ORRA-1569_RepairCabin_DropSash | PASS | 1348 | 1 | 0.96 x 0.04 x 1.21 |  |
| ORRA-1570_JoinerArcade_Front | PASS | 6278 | 8 | 4.00 x 1.68 x 3.30 |  |
| ORRA-1570_JoinerArcade_TurnPanel | PASS | 5027 | 1 | 1.43 x 0.09 x 2.31 |  |
| ORRA-1570_JoinerArcade_PlankRack | PASS | 3806 | 1 | 3.47 x 0.68 x 0.44 |  |
| ORRA-1571_CoopArcade_Counter | WARN | 17078 | 5 | 3.09 x 0.95 x 1.06 | WARN `texel_density`: M_BM_FoodSkins: 2.17x the density its 1.0 m tile implies |
| ORRA-1571_CoopArcade_BinLid | PASS | 536 | 1 | 0.55 x 0.29 x 0.06 |  |
| ORRA-1571_CoopArcade_BeamScale | PASS | 1996 | 1 | 0.65 x 0.21 x 0.57 |  |
| ORRA-1572_ArcadeBooth_Screen | PASS | 7472 | 3 | 2.90 x 0.38 x 1.86 |  |
| ORRA-1572_ArcadeBooth_Counter | WARN | 11068 | 4 | 2.20 x 0.73 x 1.03 | WARN `texel_density`: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies |
| ORRA-1572_ArcadeBooth_Goods | WARN | 16456 | 1 | 1.94 x 0.64 x 0.62 | WARN `texel_density`: M_BM_FoodSkins: 3.26x the density its 1.0 m tile implies |
| ORRA-1573_ArcadeBlind_Head | WARN | 2232 | 1 | 3.20 x 0.15 x 1.56 | WARN `texel_density`: M_BM_RopeFibre: 2.83x the density its 0.125 m tile implies |
| ORRA-1573_ArcadeBlind_ClothDown | WARN | 4928 | 1 | 2.97 x 0.05 x 2.36 | WARN `pivot`: origin is 0.074 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.65x the density its 0.125 m tile implies |
| ORRA-1573_ArcadeBlind_ClothUp | WARN | 3688 | 1 | 3.02 x 0.16 x 0.25 | WARN `pivot`: origin is 0.111 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.84x the density its 0.125 m tile implies |
| ORRA-1574_ArchFan_Awning | WARN | 7824 | 2 | 3.27 x 0.10 x 0.98 | WARN `texel_density`: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies |
| ORRA-1575_CeilingSign_Yoke | PASS | 1782 | 1 | 0.97 x 0.11 x 0.17 |  |
| ORRA-1575_CeilingSign_BoardOval | PASS | 1960 | 1 | 0.80 x 0.06 x 0.45 |  |
| ORRA-1575_CeilingSign_BoardShaped | PASS | 1432 | 1 | 0.86 x 0.06 x 0.44 |  |
| ORRA-1576_ArcadePier_Free | PASS | 1116 | 3 | 0.63 x 0.63 x 2.91 |  |
| ORRA-1576_ArcadePier_Respond | PASS | 972 | 3 | 0.62 x 0.31 x 2.91 |  |
| ORRA-1577_RingDado_1m | PASS | 5220 | 1 | 1.00 x 0.05 x 0.98 |  |
| ORRA-1577_RingDado_Corner | PASS | 2936 | 2 | 0.30 x 0.30 x 0.98 |  |
| ORRA-1577_RingDado_EndRight | PASS | 1424 | 1 | 0.29 x 0.05 x 0.98 |  |
| ORRA-1577_RingDado_EndLeft | PASS | 1424 | 1 | 0.29 x 0.05 x 0.98 |  |
| ORRA-1578_KeystoneNumber_52 | PASS | 2800 | 1 | 0.35 x 0.10 x 0.50 |  |
| ORRA-1578_KeystoneNumber_Blank | PASS | 976 | 1 | 0.35 x 0.10 x 0.50 |  |
| ORRA-1579_PierCase_Cabinet | WARN | 12284 | 4 | 1.18 x 1.18 x 1.85 | WARN `pivot`: origin is 0.162 m outside the bounds |
| ORRA-1579_PierCase_Glass | WARN | 192 | 0 | 0.99 x 0.99 x 1.08 | WARN `pivot`: origin is 0.753 m outside the bounds |
| ORRA-1579_PierCase_Goods | PASS | 18740 | 2 | 0.87 x 0.87 x 0.93 |  |
| ORRA-1580_BellLamp_Lantern | WARN | 2725 | 1 | 0.30 x 0.27 x 0.84 | WARN `texel_density`: M_BM_RopeFibre: 4.31x the density its 0.125 m tile implies |
| ORRA-1580_BellLamp_CopperBell | WARN | 1892 | 1 | 0.24 x 0.25 x 0.30 | WARN `pivot`: origin is 0.088 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 4.31x the density its 0.125 m tile implies |
| ORRA-2061_SailQuay_Front | WARN | 23178 | 11 | 5.01 x 1.91 x 3.30 | WARN `uv_area`: 306 of 23178 triangles (1.32%) have no UV area |
| ORRA-2061_SailQuay_Glass | WARN | 168 | 0 | 2.59 x 1.11 x 1.04 | WARN `pivot`: origin is 1.927 m outside the bounds |
| ORRA-2061_SailQuay_DoorLeaf | PASS | 2012 | 1 | 0.90 x 0.17 x 1.97 |  |
| ORRA-2061_SailQuay_StormBoard | WARN | 924 | 1 | 1.18 x 0.08 x 1.08 | WARN `texel_density`: M_BM_RopeFibre: 2.27x the density its 0.125 m tile implies |
| ORRA-2062_StoreQuay_Front | WARN | 34406 | 11 | 5.00 x 2.11 x 3.30 | WARN `texel_density`: M_BM_FoodSkins: 2.15x the density its 1.0 m tile implies |
| ORRA-2062_StoreQuay_Glass | WARN | 24 | 0 | 0.87 x 0.00 x 0.07 | WARN `pivot`: origin is 2.123 m outside the bounds |
| ORRA-2062_StoreQuay_DoorLeaf | PASS | 1900 | 1 | 0.86 x 0.17 x 1.98 |  |
| ORRA-2062_StoreQuay_Flap | PASS | 2056 | 1 | 1.40 x 0.07 x 1.28 |  |
| ORRA-2062_StoreQuay_Strut | PASS | 486 | 1 | 0.02 x 0.08 x 1.12 |  |
| ORRA-2063_BreadStorm_Frame | WARN | 9020 | 5 | 1.79 x 0.95 x 2.19 | WARN `pivot`: origin is 0.260 m outside the bounds |
| ORRA-2063_BreadStorm_Glass | WARN | 72 | 0 | 0.51 x 0.00 x 1.00 | WARN `pivot`: origin is 1.057 m outside the bounds |
| ORRA-2063_BreadStorm_Leaf | PASS | 772 | 1 | 0.39 x 0.05 x 1.06 |  |
| ORRA-2064_HerbQuay_Front | PASS | 25714 | 8 | 5.00 x 1.67 x 3.30 |  |
| ORRA-2064_HerbQuay_Glass | WARN | 276 | 0 | 2.52 x 0.01 x 0.56 | WARN `pivot`: origin is 1.220 m outside the bounds |
| ORRA-2064_HerbQuay_DoorLeaf | PASS | 3598 | 1 | 0.88 x 0.13 x 2.01 |  |
| ORRA-2065_TailorQuay_Front | PASS | 29262 | 10 | 5.00 x 1.91 x 3.31 |  |
| ORRA-2065_TailorQuay_Glass | WARN | 180 | 0 | 4.21 x 0.36 x 1.50 | WARN `pivot`: origin is 0.750 m outside the bounds |
| ORRA-2065_TailorQuay_DoorLeaf | PASS | 2436 | 1 | 0.88 x 0.17 x 2.01 |  |
| ORRA-2066_FishQuay_Front | WARN | 25009 | 11 | 5.00 x 2.11 x 3.30 | WARN `texel_density`: M_BM_FishSkins: 3.06x the density its 1.0 m tile implies |
| ORRA-2066_FishQuay_StormDoor | PASS | 4454 | 1 | 2.24 x 0.08 x 2.27 |  |
| ORRA-2066_FishQuay_Catch | WARN | 9056 | 1 | 1.38 x 0.73 x 0.07 | WARN `texel_density`: M_BM_FishSkins: 2.8x the density its 1.0 m tile implies |
| ORRA-2067_TeaQuay_Front | PASS | 30702 | 13 | 5.01 x 1.56 x 3.30 |  |
| ORRA-2067_TeaQuay_Glass | WARN | 420 | 0 | 4.27 x 1.09 x 1.21 | WARN `pivot`: origin is 0.980 m outside the bounds |
| ORRA-2067_TeaQuay_DoorLeaf | PASS | 2296 | 1 | 0.84 x 0.17 x 2.01 |  |
| ORRA-2068_PotteryQuay_Front | WARN | 46960 | 13 | 5.00 x 1.66 x 3.30 | WARN `texel_density`: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies |
| ORRA-2068_PotteryQuay_Glass | WARN | 36 | 0 | 0.91 x 0.00 x 0.09 | WARN `pivot`: origin is 2.083 m outside the bounds |
| ORRA-2068_PotteryQuay_DoorLeaf | WARN | 2090 | 1 | 0.90 x 0.09 x 1.97 | WARN `pivot`: origin is 0.010 m outside the bounds |
| ORRA-2069_RepairDeckhouse_Body | PASS | 22432 | 7 | 2.54 x 1.87 x 2.63 |  |
| ORRA-2069_RepairDeckhouse_Glass | WARN | 184 | 0 | 2.10 x 0.38 x 0.38 | WARN `pivot`: origin is 1.270 m outside the bounds |
| ORRA-2069_RepairDeckhouse_Flap | PASS | 1792 | 1 | 1.61 x 0.06 x 0.98 |  |
| ORRA-2070_JoinerQuay_Front | WARN | 14640 | 9 | 5.01 x 1.56 x 3.31 | WARN `uv_area`: 216 of 14640 triangles (1.48%) have no UV area |
| ORRA-2070_JoinerQuay_GateLeft | WARN | 2074 | 1 | 0.81 x 0.10 x 2.23 | WARN `pivot`: origin is 0.015 m outside the bounds |
| ORRA-2070_JoinerQuay_GateRight | WARN | 1750 | 1 | 0.81 x 0.07 x 2.22 | WARN `pivot`: origin is 0.015 m outside the bounds |
| ORRA-2071_CoopQuay_Counter | WARN | 14563 | 2 | 2.87 x 0.82 x 1.47 | WARN `texel_density`: M_BM_FoodSkins: 2.68x the density its 1.0 m tile implies |
| ORRA-2071_CoopQuay_StormLid | WARN | 2764 | 1 | 2.89 x 0.95 x 0.15 | WARN `texel_density`: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies |
| ORRA-2072_HalfBoat_Booth | WARN | 22950 | 7 | 1.69 x 1.38 x 2.72 | WARN `texel_density`: M_BM_RopeFibre: 2.27x the density its 0.125 m tile implies |
| ORRA-2073_SlideShade_Frame | WARN | 4488 | 4 | 3.20 x 1.65 x 1.52 | WARN `texel_density`: M_BM_RopeFibre: 3x the density its 0.125 m tile implies |
| ORRA-2073_SlideShade_ClothOut | WARN | 13480 | 1 | 2.97 x 1.51 x 0.64 | WARN `pivot`: origin is 0.124 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies |
| ORRA-2073_SlideShade_ClothIn | WARN | 13480 | 1 | 2.97 x 0.25 x 0.29 | WARN `pivot`: origin is 0.101 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies |
| ORRA-2074_TinStripe_Awning | PASS | 10324 | 1 | 3.02 x 1.11 x 1.08 |  |
| ORRA-2075_SparSign_Bracket | WARN | 4830 | 2 | 0.15 x 1.14 x 1.19 | WARN `texel_density`: M_BM_RopeFibre: 3.16x the density its 0.125 m tile implies |
| ORRA-2075_SparSign_BoardRound | PASS | 3272 | 1 | 0.12 x 0.63 x 0.75 |  |
| ORRA-2075_SparSign_BoardTail | PASS | 2108 | 1 | 0.05 x 0.90 x 0.50 |  |
| ORRA-2076_QuayPier_Battered | PASS | 3352 | 5 | 0.50 x 0.72 x 3.30 |  |
| ORRA-2077_ScaleTiles_1m | PASS | 5636 | 1 | 1.00 x 0.04 x 0.35 |  |
| ORRA-2077_ScaleTiles_Corner | PASS | 2772 | 2 | 0.29 x 0.29 x 0.36 |  |
| ORRA-2077_ScaleTiles_End | PASS | 86 | 1 | 0.04 x 0.06 x 0.37 |  |
| ORRA-2078_PortholeNumber_9 | PASS | 3128 | 1 | 0.45 x 0.09 x 0.42 |  |
| ORRA-2078_PortholeNumber_Blank | PASS | 1864 | 1 | 0.45 x 0.09 x 0.42 |  |
| ORRA-2079_SeaCase_Body | PASS | 4608 | 2 | 1.41 x 0.38 x 1.38 |  |
| ORRA-2079_SeaCase_Glass | WARN | 48 | 0 | 1.27 x 0.26 x 0.77 | WARN `pivot`: origin is 0.076 m outside the bounds |
| ORRA-2079_SeaCase_Shutter | PASS | 1216 | 1 | 0.67 x 0.06 x 0.88 |  |
| ORRA-2079_SeaCase_Goods | WARN | 9458 | 1 | 1.18 x 0.16 x 0.85 | WARN `pivot`: origin is 0.069 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.06x the density its 0.125 m tile implies |
| ORRA-2080_SignalBall_Iron | WARN | 2732 | 3 | 0.15 x 0.59 x 1.84 | WARN `texel_density`: M_BM_RopeFibre: 3.52x the density its 0.125 m tile implies |
| ORRA-2080_SignalBall_Ball | PASS | 2396 | 1 | 0.28 x 0.31 x 0.28 |  |
| ORRA-2080_SignalBall_Lantern | PASS | 2144 | 1 | 0.18 x 0.18 x 0.34 |  |
| ORRA-2561_SailMended_Front | PASS | 18729 | 8 | 4.00 x 0.93 x 3.30 |  |
| ORRA-2561_SailMended_Glass | WARN | 60 | 0 | 1.32 x 0.00 x 0.87 | WARN `pivot`: origin is 1.491 m outside the bounds |
| ORRA-2561_SailMended_DoorLeaf | PASS | 2884 | 1 | 0.87 x 0.17 x 2.00 |  |
| ORRA-2562_StoreMended_Front | WARN | 25776 | 9 | 4.00 x 0.80 x 3.30 | WARN `texel_density`: M_BM_FoodSkins: 2.01x the density its 1.0 m tile implies |
| ORRA-2562_StoreMended_Glass | WARN | 96 | 0 | 2.15 x 0.04 x 0.89 | WARN `pivot`: origin is 1.301 m outside the bounds |
| ORRA-2562_StoreMended_DoorLeaf | WARN | 2510 | 1 | 0.88 x 0.09 x 2.02 | WARN `pivot`: origin is 0.010 m outside the bounds |
| ORRA-2563_BreadMended_Frame | WARN | 10686 | 5 | 1.40 x 0.86 x 2.74 | WARN `texel_density`: M_BM_RopeFibre: 3.64x the density its 0.125 m tile implies |
| ORRA-2563_BreadMended_Glass | WARN | 36 | 0 | 0.33 x 0.00 x 1.07 | WARN `pivot`: origin is 1.003 m outside the bounds |
| ORRA-2563_BreadMended_Leaf | PASS | 1580 | 1 | 1.12 x 0.07 x 1.17 |  |
| ORRA-2564_HerbMended_Front | PASS | 24869 | 8 | 4.00 x 0.66 x 3.30 |  |
| ORRA-2564_HerbMended_Glass | WARN | 228 | 0 | 3.06 x 0.01 x 1.40 | WARN `pivot`: origin is 0.791 m outside the bounds |
| ORRA-2564_HerbMended_DoorLeaf | PASS | 2884 | 1 | 0.86 x 0.17 x 2.02 |  |
| ORRA-2565_TailorMended_Front | PASS | 16536 | 8 | 4.01 x 0.93 x 3.30 |  |
| ORRA-2565_TailorMended_Glass | WARN | 276 | 0 | 3.29 x 0.03 x 1.55 | WARN `pivot`: origin is 0.646 m outside the bounds |
| ORRA-2565_TailorMended_DoorLeaf | PASS | 3344 | 1 | 0.84 x 0.17 x 2.02 |  |
| ORRA-2566_FishMended_Front | WARN | 14936 | 8 | 4.00 x 1.00 x 3.30 | WARN `texel_density`: M_BM_RopeFibre: 3.51x the density its 0.125 m tile implies; M_BM_FishSkins: 3.1x the density its 1.0 m tile implies |
| ORRA-2566_FishMended_Gate | WARN | 1734 | 1 | 0.86 x 0.09 x 0.98 | WARN `pivot`: origin is 0.050 m outside the bounds |
| ORRA-2566_FishMended_Catch | WARN | 5556 | 1 | 0.98 x 0.64 x 0.07 | WARN `texel_density`: M_BM_FishSkins: 2.96x the density its 1.0 m tile implies |
| ORRA-2567_TeaMended_Front | PASS | 14698 | 8 | 4.00 x 0.83 x 3.30 |  |
| ORRA-2567_TeaMended_Glass | WARN | 288 | 0 | 3.31 x 0.02 x 1.21 | WARN `pivot`: origin is 0.951 m outside the bounds |
| ORRA-2567_TeaMended_DoorLeaf | PASS | 2594 | 1 | 0.82 x 0.17 x 2.00 |  |
| ORRA-2567_TeaMended_DoorBench | WARN | 1763 | 1 | 1.96 x 0.46 x 0.52 | WARN `pivot`: origin is 0.041 m outside the bounds |
| ORRA-2568_PotteryMended_Front | PASS | 21798 | 10 | 4.00 x 1.21 x 3.30 |  |
| ORRA-2568_PotteryMended_Glass | WARN | 168 | 0 | 3.05 x 0.02 x 1.07 | WARN `pivot`: origin is 1.071 m outside the bounds |
| ORRA-2568_PotteryMended_DoorLeaf | WARN | 2374 | 1 | 0.84 x 0.09 x 2.00 | WARN `pivot`: origin is 0.010 m outside the bounds |
| ORRA-2568_PotteryMended_Ware | PASS | 4736 | 2 | 1.00 x 0.76 x 0.38 |  |
| ORRA-2569_RepairWagon_Body | WARN | 28654 | 11 | 3.50 x 1.97 x 2.67 | WARN `texel_density`: M_BM_RopeFibre: 2.78x the density its 0.125 m tile implies |
| ORRA-2569_RepairWagon_Glass | WARN | 48 | 0 | 0.72 x 0.00 x 0.67 | WARN `pivot`: origin is 1.265 m outside the bounds |
| ORRA-2569_RepairWagon_Flap | PASS | 1600 | 1 | 1.23 x 0.06 x 0.93 |  |
| ORRA-2570_JoinerMended_Front | PASS | 9579 | 8 | 4.00 x 1.55 x 3.34 |  |
| ORRA-2570_JoinerMended_GateLeaf | PASS | 3484 | 1 | 1.52 x 0.14 x 2.40 |  |
| ORRA-2571_CoopMended_Counter | PASS | 13550 | 2 | 3.74 x 0.68 x 1.24 |  |
| ORRA-2571_CoopMended_Flap | PASS | 768 | 1 | 0.66 x 0.50 x 0.07 |  |
| ORRA-2571_CoopMended_CrateShelf | WARN | 34938 | 1 | 2.40 x 0.34 x 1.52 | WARN `texel_density`: M_BM_FoodSkins: 2.04x the density its 1.0 m tile implies |
| ORRA-2572_PatchBooth | WARN | 18252 | 7 | 2.61 x 1.92 x 2.49 | WARN `texel_density`: M_BM_RopeFibre: 3.13x the density its 0.125 m tile implies |
| ORRA-2572_PatchBooth_Goods | WARN | 11438 | 1 | 1.89 x 0.34 x 0.20 | WARN `texel_density`: M_BM_FoodSkins: 2.33x the density its 1.0 m tile implies |
| ORRA-2573_FoldHood_Irons | PASS | 1498 | 3 | 2.32 x 0.11 x 1.15 |  |
| ORRA-2573_FoldHood_ClothOut | WARN | 14068 | 4 | 2.21 x 1.02 x 1.21 | WARN `pivot`: origin is 0.032 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.76x the density its 0.125 m tile implies |
| ORRA-2573_FoldHood_ClothIn | WARN | 12868 | 1 | 2.21 x 0.34 x 1.04 | WARN `pivot`: origin is 0.029 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.6x the density its 0.125 m tile implies |
| ORRA-2574_MendedStripes_Awning | WARN | 12805 | 2 | 3.08 x 1.09 x 0.99 | WARN `texel_density`: M_BM_RopeFibre: 2.39x the density its 0.125 m tile implies |
| ORRA-2575_KneeSign_Bracket | PASS | 2438 | 2 | 0.15 x 0.95 x 1.03 |  |
| ORRA-2575_KneeSign_BoardCask | PASS | 2852 | 1 | 0.15 x 0.55 x 0.63 |  |
| ORRA-2575_KneeSign_BoardKeys | PASS | 1824 | 1 | 0.04 x 0.72 x 0.55 |  |
| ORRA-2576_MendedPilaster_Brick | PASS | 2212 | 3 | 0.58 x 0.19 x 3.31 |  |
| ORRA-2576_MendedPilaster_Banded | PASS | 2392 | 3 | 0.57 x 0.19 x 3.30 |  |
| ORRA-2577_ChevronTiles_A1m | PASS | 1172 | 1 | 1.00 x 0.03 x 0.28 |  |
| ORRA-2577_ChevronTiles_B1m | PASS | 1444 | 1 | 1.00 x 0.03 x 0.28 |  |
| ORRA-2577_ChevronTiles_C1m | PASS | 1216 | 1 | 1.00 x 0.03 x 0.28 |  |
| ORRA-2577_ChevronTiles_Corner | PASS | 940 | 2 | 0.37 x 0.37 x 0.29 |  |
| ORRA-2578_PatchedNumber_48 | PASS | 3196 | 1 | 0.40 x 0.08 x 0.30 |  |
| ORRA-2578_PatchedNumber_Blank | PASS | 576 | 1 | 0.40 x 0.08 x 0.30 |  |
| ORRA-2579_RackCase_Body | PASS | 5204 | 5 | 1.21 x 0.44 x 1.69 |  |
| ORRA-2579_RackCase_Glass | WARN | 48 | 0 | 1.06 x 0.36 x 0.98 | WARN `pivot`: origin is 0.646 m outside the bounds |
| ORRA-2579_RackCase_Goods | WARN | 7324 | 1 | 0.85 x 0.26 x 0.90 | WARN `pivot`: origin is 0.600 m outside the bounds |
| ORRA-2580_SignalArm_Lamp | PASS | 2044 | 2 | 0.20 x 0.28 x 0.66 |  |
| ORRA-2580_SignalArm_Arm | PASS | 1238 | 2 | 0.92 x 0.05 x 0.48 |  |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStripedYellow`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperSheetSea`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CrushedIce`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FishSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborTimberBleached`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Ochre`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Rose`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_SeaGrey`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_BlueGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DarkPlum`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Mustard`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RubbleMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Fresh`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
