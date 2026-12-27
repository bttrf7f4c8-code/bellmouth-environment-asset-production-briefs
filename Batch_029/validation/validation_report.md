# Validation: Batch_029

143 assets re-imported in Blender 5.2.6 LTS: **86 pass, 57 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0561_SailLane_Front | PASS | 12538 | 8 | 3.00 x 0.81 x 3.30 |  |
| ORRA-0561_SailLane_Glass | WARN | 72 | 0 | 0.67 x 0.01 x 1.06 | WARN `pivot`: origin is 1.854 m outside the bounds |
| ORRA-0561_SailLane_DoorLower | WARN | 1778 | 2 | 0.94 x 0.23 x 1.06 | WARN `pivot`: origin is 0.010 m outside the bounds |
| ORRA-0561_SailLane_DoorUpper | WARN | 1656 | 1 | 0.94 x 0.09 x 1.01 | WARN `pivot`: origin is 1.054 m outside the bounds |
| ORRA-0561_SailLane_Davit | WARN | 2212 | 2 | 1.16 x 0.18 x 0.68 | WARN `texel_density`: M_BM_RopeFibre: 2.79x the density its 0.125 m tile implies |
| ORRA-0562_PantryLane_Front | PASS | 15036 | 8 | 3.00 x 0.93 x 3.30 |  |
| ORRA-0562_PantryLane_Glass | WARN | 144 | 0 | 2.05 x 0.01 x 1.05 | WARN `pivot`: origin is 1.030 m outside the bounds |
| ORRA-0562_PantryLane_DoorLeaf | PASS | 2792 | 1 | 0.92 x 0.17 x 2.08 |  |
| ORRA-0563_BreadHatch_Frame | PASS | 10438 | 5 | 1.59 x 1.41 x 2.20 |  |
| ORRA-0563_BreadHatch_LeafLeft | WARN | 1428 | 1 | 0.49 x 0.10 x 1.19 | WARN `pivot`: origin is 0.030 m outside the bounds |
| ORRA-0563_BreadHatch_LeafRight | WARN | 1332 | 1 | 0.48 x 0.10 x 1.19 | WARN `pivot`: origin is 0.030 m outside the bounds |
| ORRA-0563_BreadHatch_Flap | PASS | 1010 | 1 | 1.09 x 0.06 x 0.44 |  |
| ORRA-0563_BreadHatch_GateBracket | PASS | 368 | 1 | 0.34 x 0.01 x 0.25 |  |
| ORRA-0564_HerbLane_Front | PASS | 13588 | 8 | 3.00 x 0.53 x 3.30 |  |
| ORRA-0564_HerbLane_Glass | WARN | 1268 | 0 | 1.99 x 0.25 x 1.64 | WARN `pivot`: origin is 0.945 m outside the bounds |
| ORRA-0564_HerbLane_DoorLeaf | PASS | 1864 | 1 | 0.88 x 0.17 x 1.98 |  |
| ORRA-0565_TailorLane_Front | PASS | 18952 | 13 | 3.00 x 1.24 x 3.30 |  |
| ORRA-0565_TailorLane_Glass | WARN | 72 | 0 | 1.05 x 0.81 x 1.45 | WARN `pivot`: origin is 0.612 m outside the bounds |
| ORRA-0565_TailorLane_DoorLeaf | PASS | 1836 | 1 | 0.90 x 0.17 x 2.08 |  |
| ORRA-0566_FishNiche_Front | WARN | 21016 | 7 | 3.00 x 1.37 x 3.30 | WARN `texel_density`: M_BM_FishSkins: 3.86x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies |
| ORRA-0566_FishNiche_RisingBoard | PASS | 1346 | 1 | 2.10 x 0.03 x 0.67 |  |
| ORRA-0566_FishNiche_Catch | WARN | 7172 | 1 | 1.79 x 0.50 x 0.16 | WARN `pivot`: origin is 0.037 m outside the bounds<br>WARN `texel_density`: M_BM_FishSkins: 2.88x the density its 1.0 m tile implies |
| ORRA-0567_TeaLane_Front | PASS | 11330 | 11 | 3.00 x 1.28 x 3.30 |  |
| ORRA-0567_TeaLane_Glass | WARN | 72 | 0 | 0.54 x 0.01 x 0.54 | WARN `pivot`: origin is 1.840 m outside the bounds |
| ORRA-0567_TeaLane_DoorLeaf | PASS | 3414 | 1 | 0.88 x 0.17 x 2.05 |  |
| ORRA-0568_PotteryLane_Front | PASS | 13392 | 11 | 3.00 x 0.78 x 3.30 |  |
| ORRA-0568_PotteryLane_Glass | WARN | 48 | 0 | 0.83 x 0.00 x 0.35 | WARN `pivot`: origin is 1.783 m outside the bounds |
| ORRA-0568_PotteryLane_DoorLeaf | WARN | 1928 | 1 | 0.88 x 0.09 x 2.01 | WARN `pivot`: origin is 0.011 m outside the bounds |
| ORRA-0569_GrinderCabin_Body | PASS | 12108 | 8 | 1.66 x 0.98 x 2.60 |  |
| ORRA-0569_GrinderCabin_DoorLeft | WARN | 3090 | 1 | 0.77 x 0.18 x 1.82 | WARN `pivot`: origin is 0.155 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 4.26x the density its 0.125 m tile implies |
| ORRA-0569_GrinderCabin_DoorRight | WARN | 3356 | 1 | 0.75 x 0.09 x 1.82 | WARN `pivot`: origin is 0.155 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.72x the density its 0.125 m tile implies |
| ORRA-0570_JoinerLane_Front | PASS | 8286 | 7 | 3.00 x 0.37 x 3.31 |  |
| ORRA-0570_JoinerLane_Glass | WARN | 72 | 0 | 2.04 x 0.01 x 0.32 | WARN `pivot`: origin is 2.459 m outside the bounds |
| ORRA-0570_JoinerLane_SlidingLeaf | WARN | 2024 | 1 | 1.28 x 0.07 x 2.29 | WARN `pivot`: origin is 0.044 m outside the bounds |
| ORRA-0571_CoopHutch_Counter | PASS | 8972 | 4 | 1.93 x 0.75 x 2.07 |  |
| ORRA-0571_CoopHutch_Tambour | PASS | 1670 | 1 | 1.67 x 0.04 x 0.47 |  |
| ORRA-0572_LeanBooth_Frame | WARN | 6920 | 6 | 2.36 x 1.35 x 2.94 | WARN `texel_density`: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies |
| ORRA-0572_LeanBooth_Cloth | WARN | 7260 | 1 | 2.41 x 1.36 x 0.54 | WARN `pivot`: origin is 2.275 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies |
| ORRA-0572_LeanBooth_Goods | WARN | 14258 | 3 | 1.79 x 0.42 x 0.27 | WARN `pivot`: origin is 0.028 m outside the bounds |
| ORRA-0573_LatticeAwning_Box | PASS | 1584 | 3 | 2.04 x 0.18 x 0.68 |  |
| ORRA-0573_LatticeAwning_ArmsIn | WARN | 4996 | 3 | 1.95 x 0.35 x 0.60 | WARN `pivot`: origin is 0.014 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies |
| ORRA-0573_LatticeAwning_ArmsOut | WARN | 2648 | 3 | 1.95 x 1.16 x 0.56 | WARN `pivot`: origin is 0.061 m outside the bounds |
| ORRA-0573_LatticeAwning_ClothOut | WARN | 3392 | 1 | 1.87 x 1.13 x 0.55 | WARN `pivot`: origin is 0.104 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies |
| ORRA-0574_WedgeAwning_Striped | WARN | 6104 | 1 | 1.56 x 0.83 x 0.83 | WARN `texel_density`: M_BM_RopeFibre: 3.46x the density its 0.125 m tile implies |
| ORRA-0575_BladeSign_Upright | PASS | 2440 | 3 | 0.07 x 0.56 x 1.01 |  |
| ORRA-0576_RoundPilaster_Mid | PASS | 2562 | 3 | 0.58 x 0.29 x 3.30 |  |
| ORRA-0576_RoundPilaster_Corner | PASS | 3172 | 6 | 0.58 x 0.59 x 3.30 |  |
| ORRA-0577_TileBand_1m | PASS | 1716 | 1 | 1.00 x 0.03 x 0.13 |  |
| ORRA-0577_TileBand_Corner | PASS | 340 | 2 | 0.13 x 0.13 x 0.13 |  |
| ORRA-0577_TileBand_End | PASS | 156 | 1 | 0.04 x 0.02 x 0.13 |  |
| ORRA-0578_NichePlaque_Seven | PASS | 1112 | 1 | 0.30 x 0.08 x 0.42 |  |
| ORRA-0578_NichePlaque_Blank | PASS | 820 | 1 | 0.30 x 0.08 x 0.42 |  |
| ORRA-0579_LiftCase_Case | PASS | 3178 | 6 | 0.69 x 0.28 x 1.88 |  |
| ORRA-0579_LiftCase_Sash | PASS | 964 | 1 | 0.54 x 0.04 x 0.73 |  |
| ORRA-0579_LiftCase_Goods | WARN | 4128 | 2 | 0.45 x 0.13 x 1.33 | WARN `pivot`: origin is 0.030 m outside the bounds |
| ORRA-0580_TurnShade_Lamp | PASS | 2034 | 2 | 0.21 x 0.27 x 0.42 |  |
| ORRA-0580_TurnShade_Shade | PASS | 1232 | 3 | 0.22 x 0.11 x 0.21 |  |
| ORRA-1061_SailMarket_Front | PASS | 29898 | 14 | 7.00 x 1.06 x 3.30 |  |
| ORRA-1061_SailMarket_Glass | WARN | 456 | 0 | 5.55 x 0.04 x 1.89 | WARN `pivot`: origin is 0.853 m outside the bounds |
| ORRA-1061_SailMarket_DoorLeft | PASS | 2408 | 1 | 0.74 x 0.17 x 1.98 |  |
| ORRA-1061_SailMarket_DoorRight | PASS | 2296 | 1 | 0.72 x 0.17 x 1.98 |  |
| ORRA-1061_SailMarket_Mast | WARN | 2020 | 2 | 0.42 x 0.43 x 3.51 | WARN `texel_density`: M_BM_RopeFibre: 3.08x the density its 0.125 m tile implies |
| ORRA-1061_SailMarket_SunSails | WARN | 3984 | 2 | 6.09 x 2.50 x 0.34 | WARN `pivot`: origin is 2.626 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.73x the density its 0.125 m tile implies |
| ORRA-1062_MarketStore_Front | PASS | 21744 | 14 | 7.00 x 0.55 x 3.30 |  |
| ORRA-1062_MarketStore_Glass | WARN | 396 | 0 | 5.86 x 0.02 x 1.35 | WARN `pivot`: origin is 1.034 m outside the bounds |
| ORRA-1062_MarketStore_DoorLeaf | PASS | 2180 | 1 | 0.85 x 0.17 x 2.03 |  |
| ORRA-1062_MarketStore_Canopy | WARN | 21494 | 10 | 6.49 x 2.16 x 3.29 | WARN `pivot`: origin is 0.257 m outside the bounds |
| ORRA-1062_MarketStore_Stand | WARN | 3114 | 6 | 2.87 x 0.89 x 1.02 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-1062_MarketStore_Produce | WARN | 22934 | 3 | 2.59 x 0.86 x 0.95 | WARN `pivot`: origin is 0.115 m outside the bounds |
| ORRA-1063_BakeryFront_Front | PASS | 26960 | 16 | 7.00 x 0.77 x 3.30 |  |
| ORRA-1063_BakeryFront_Glass | WARN | 336 | 0 | 6.00 x 0.01 x 1.35 | WARN `pivot`: origin is 0.909 m outside the bounds |
| ORRA-1063_BakeryFront_DoorLeaf | PASS | 3316 | 1 | 0.90 x 0.17 x 2.04 |  |
| ORRA-1063_BakeryFront_Awning | PASS | 5840 | 1 | 2.89 x 1.23 x 0.75 |  |
| ORRA-1063_BakeryFront_Bread | PASS | 6732 | 2 | 2.33 x 0.38 x 0.24 |  |
| ORRA-1063_BakeryFront_OvenWall | PASS | 14586 | 3 | 3.20 x 1.45 x 2.46 |  |
| ORRA-1063_BakeryFront_NightBoard | PASS | 1028 | 1 | 0.64 x 0.06 x 1.27 |  |
| ORRA-1064_Dispensary_Front | PASS | 27078 | 16 | 7.00 x 0.87 x 3.30 |  |
| ORRA-1064_Dispensary_Glass | WARN | 2404 | 0 | 5.97 x 0.60 x 1.74 | WARN `pivot`: origin is 0.620 m outside the bounds |
| ORRA-1064_Dispensary_DoorLeaf | PASS | 2976 | 1 | 0.89 x 0.17 x 2.03 |  |
| ORRA-1065_Drapery_Front | PASS | 53822 | 18 | 7.00 x 1.73 x 3.30 |  |
| ORRA-1065_Drapery_Glass | WARN | 384 | 0 | 6.08 x 1.40 x 1.68 | WARN `pivot`: origin is 0.562 m outside the bounds |
| ORRA-1065_Drapery_DoorLeft | PASS | 2160 | 1 | 0.90 x 0.17 x 2.08 |  |
| ORRA-1065_Drapery_DoorRight | PASS | 2160 | 1 | 0.90 x 0.17 x 2.08 |  |
| ORRA-1066_FishHall_Front | WARN | 44728 | 12 | 7.00 x 0.97 x 3.30 | WARN `texel_density`: M_BM_FishSkins: 3.87x the density its 1.0 m tile implies |
| ORRA-1066_FishHall_Awning | WARN | 13396 | 1 | 6.35 x 1.54 x 0.63 | WARN `pivot`: origin is 2.268 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies |
| ORRA-1066_FishHall_Catch | WARN | 7004 | 1 | 1.75 x 0.74 x 0.17 | WARN `pivot`: origin is 0.048 m outside the bounds<br>WARN `texel_density`: M_BM_FishSkins: 2.21x the density its 1.0 m tile implies |
| ORRA-1066_FishHall_Lamp | PASS | 910 | 1 | 0.34 x 0.34 x 0.32 |  |
| ORRA-1066_FishHall_Scale | WARN | 4412 | 1 | 0.76 x 0.25 x 1.06 | WARN `texel_density`: M_BM_FishSkins: 6.7x the density its 1.0 m tile implies |
| ORRA-1067_TeaConservatory_Wall | PASS | 6286 | 11 | 7.00 x 0.33 x 3.30 |  |
| ORRA-1067_TeaConservatory_WinterGarden | WARN | 24226 | 11 | 6.34 x 1.54 x 3.27 | WARN `pivot`: origin is 0.331 m outside the bounds |
| ORRA-1067_TeaConservatory_Glass | WARN | 672 | 0 | 6.15 x 1.37 x 2.39 | WARN `pivot`: origin is 0.480 m outside the bounds |
| ORRA-1067_TeaConservatory_DoorLeft | PASS | 2132 | 1 | 0.52 x 0.16 x 2.10 |  |
| ORRA-1067_TeaConservatory_DoorRight | PASS | 2004 | 1 | 0.51 x 0.16 x 2.10 |  |
| ORRA-1067_TeaConservatory_Seat | WARN | 4428 | 3 | 1.30 x 1.06 x 0.88 | WARN `pivot`: origin is 0.011 m outside the bounds |
| ORRA-1068_PotteryYard_Front | PASS | 32186 | 12 | 7.00 x 1.55 x 3.30 |  |
| ORRA-1068_PotteryYard_Glass | WARN | 96 | 0 | 0.96 x 0.01 x 0.98 | WARN `pivot`: origin is 5.319 m outside the bounds |
| ORRA-1068_PotteryYard_GateLeft | WARN | 2516 | 1 | 0.76 x 0.08 x 2.06 | WARN `pivot`: origin is 0.030 m outside the bounds |
| ORRA-1068_PotteryYard_GateRight | WARN | 2388 | 1 | 0.76 x 0.08 x 2.06 | WARN `pivot`: origin is 0.030 m outside the bounds |
| ORRA-1068_PotteryYard_Jars | PASS | 3516 | 5 | 2.04 x 0.47 x 0.97 |  |
| ORRA-1069_RepairPavilion_Body | PASS | 34648 | 17 | 4.35 x 2.60 x 3.28 |  |
| ORRA-1069_RepairPavilion_Flap | PASS | 2624 | 1 | 1.73 x 0.07 x 1.09 |  |
| ORRA-1069_RepairPavilion_Stay | PASS | 376 | 1 | 0.01 x 0.03 x 1.11 |  |
| ORRA-1069_RepairPavilion_DoorLeaf | PASS | 2356 | 1 | 0.85 x 0.09 x 1.96 |  |
| ORRA-1070_JoineryYard_Front | PASS | 16154 | 14 | 7.01 x 1.65 x 3.31 |  |
| ORRA-1070_JoineryYard_Flap | PASS | 2124 | 1 | 1.61 x 0.09 x 1.14 |  |
| ORRA-1070_JoineryYard_Prop | PASS | 160 | 1 | 0.03 x 0.03 x 1.26 |  |
| ORRA-1070_JoineryYard_GateLeaf | WARN | 2184 | 1 | 1.00 x 0.09 x 2.14 | WARN `pivot`: origin is 0.011 m outside the bounds |
| ORRA-1070_JoineryYard_Hoist | WARN | 1356 | 1 | 0.09 x 0.18 x 1.37 | WARN `texel_density`: M_BM_RopeFibre: 2.39x the density its 0.125 m tile implies |
| ORRA-1071_SupplyHall_Counter | PASS | 15450 | 7 | 5.55 x 0.78 x 1.97 |  |
| ORRA-1071_SupplyHall_TopFlap | PASS | 592 | 1 | 0.65 x 0.78 x 0.07 |  |
| ORRA-1071_SupplyHall_Gate | WARN | 1268 | 1 | 0.70 x 0.10 x 0.74 | WARN `pivot`: origin is 0.100 m outside the bounds |
| ORRA-1071_SupplyHall_Scale | PASS | 2400 | 1 | 0.61 x 0.34 x 0.31 |  |
| ORRA-1071_SupplyHall_LockerWall | PASS | 20258 | 1 | 3.08 x 0.45 x 2.16 |  |
| ORRA-1071_SupplyHall_QueueRail | PASS | 3028 | 8 | 2.81 x 0.31 x 0.97 |  |
| ORRA-1072_LashedBooth_Frame | WARN | 28154 | 8 | 5.40 x 2.72 x 3.41 | WARN `texel_density`: M_BM_RopeFibre: 2.94x the density its 0.125 m tile implies |
| ORRA-1072_LashedBooth_Cloth | WARN | 23556 | 2 | 5.29 x 2.93 x 0.99 | WARN `pivot`: origin is 2.264 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies |
| ORRA-1072_LashedBooth_Counter | WARN | 12192 | 2 | 2.22 x 0.83 x 1.03 | WARN `texel_density`: M_BM_RopeFibre: 2.94x the density its 0.125 m tile implies |
| ORRA-1072_LashedBooth_Goods | PASS | 14414 | 2 | 1.95 x 0.69 x 0.28 |  |
| ORRA-1073_ShaftAwning_Rail | PASS | 10128 | 9 | 6.25 x 0.28 x 1.64 |  |
| ORRA-1073_ShaftAwning_UpperArm | PASS | 584 | 1 | 0.78 x 0.05 x 0.09 |  |
| ORRA-1073_ShaftAwning_ForeArm | PASS | 464 | 1 | 0.78 x 0.05 x 0.05 |  |
| ORRA-1073_ShaftAwning_FrontBar | WARN | 6934 | 1 | 5.94 x 0.10 x 0.21 | WARN `texel_density`: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies |
| ORRA-1073_ShaftAwning_ClothOut | WARN | 3208 | 1 | 5.80 x 1.36 x 0.44 | WARN `pivot`: origin is 0.099 m outside the bounds |
| ORRA-1073_ShaftAwning_ClothIn | WARN | 1164 | 1 | 5.80 x 0.21 x 0.15 | WARN `pivot`: origin is 0.098 m outside the bounds |
| ORRA-1074_GabletAwning_Frame | PASS | 13431 | 10 | 6.23 x 1.78 x 3.27 |  |
| ORRA-1074_GabletAwning_Cloth | WARN | 14670 | 3 | 6.14 x 1.74 x 0.81 | WARN `pivot`: origin is 2.232 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies |
| ORRA-1075_GallowsSign_Post | PASS | 2100 | 3 | 0.47 x 1.77 x 4.12 |  |
| ORRA-1075_GallowsSign_Boards | PASS | 5524 | 3 | 0.06 x 0.92 x 0.94 |  |
| ORRA-1076_PanelPier_Mid | PASS | 3600 | 4 | 0.60 x 0.32 x 3.30 |  |
| ORRA-1076_PanelPier_Corner | PASS | 5140 | 7 | 0.62 x 0.62 x 3.30 |  |
| ORRA-1077_TileFrieze_1m | PASS | 3252 | 1 | 1.00 x 0.05 x 0.52 |  |
| ORRA-1077_TileFrieze_Corner | PASS | 1808 | 2 | 0.30 x 0.30 x 0.52 |  |
| ORRA-1077_TileFrieze_EndRight | PASS | 300 | 1 | 0.07 x 0.05 x 0.52 |  |
| ORRA-1077_TileFrieze_EndLeft | PASS | 300 | 1 | 0.07 x 0.05 x 0.52 |  |
| ORRA-1078_HoodPlaque_136 | PASS | 3996 | 2 | 0.77 x 0.16 x 0.47 |  |
| ORRA-1078_HoodPlaque_Blank | PASS | 1988 | 2 | 0.77 x 0.16 x 0.47 |  |
| ORRA-1079_StepVitrine_Cabinet | PASS | 9736 | 6 | 2.80 x 0.68 x 2.47 |  |
| ORRA-1079_StepVitrine_PaneLeft | PASS | 492 | 1 | 1.27 x 0.02 x 1.16 |  |
| ORRA-1079_StepVitrine_PaneRight | PASS | 492 | 1 | 1.27 x 0.02 x 1.16 |  |
| ORRA-1079_StepVitrine_Drawer | PASS | 1028 | 1 | 0.78 x 0.43 x 0.38 |  |
| ORRA-1079_StepVitrine_Goods | WARN | 9448 | 1 | 2.38 x 0.38 x 0.80 | WARN `pivot`: origin is 0.060 m outside the bounds |
| ORRA-1080_TripleShift_Lamp | PASS | 2664 | 2 | 0.77 x 0.23 x 0.40 |  |
| ORRA-1080_TripleShift_Flap | PASS | 726 | 1 | 0.16 x 0.05 x 0.17 |  |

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
- PASS `textures:M_BM_CrushedIce`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FishSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Ochre`: BC, N, ORM at 2048 px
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
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
