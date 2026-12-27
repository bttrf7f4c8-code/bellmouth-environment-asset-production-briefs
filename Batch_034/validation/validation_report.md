# Validation: Batch_034

62 assets re-imported in Blender 5.2.6 LTS: **49 pass, 13 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0721_FloorPanel_Hatch_1m | PASS | 3742 | 4 | 1.00 x 1.99 x 0.19 |  |
| ORRA-0721_FloorPanel_HatchLid | PASS | 1970 | 1 | 0.61 x 0.63 x 0.08 |  |
| ORRA-0722_FoundationTile_2m | PASS | 9844 | 1 | 2.00 x 2.00 x 1.01 |  |
| ORRA-0723_BarrowRamp_1m | WARN | 3810 | 2 | 0.95 x 2.08 x 1.55 | WARN `pivot`: origin is 0.025 m outside the bounds |
| ORRA-0724_HalfWall_Lattice_1m | PASS | 2304 | 1 | 1.00 x 0.21 x 1.51 |  |
| ORRA-0725_FullWall_Diagonal_1m | PASS | 3270 | 1 | 1.00 x 0.17 x 3.00 |  |
| ORRA-0726_StoneWall_LampNiche_1m | PASS | 9064 | 5 | 1.01 x 0.34 x 3.00 |  |
| ORRA-0727_SlitWindowWall_1m | PASS | 9332 | 4 | 1.00 x 0.30 x 3.00 |  |
| ORRA-0727_SlitWindowWall_Leaf | PASS | 2508 | 1 | 0.47 x 0.07 x 1.29 |  |
| ORRA-0728_DoorwayWall_1m | WARN | 1850 | 3 | 1.00 x 0.17 x 3.00 | WARN `seam_x`: all 44 open seam vertices lie within 1 mm of the opposite edge; 3 of 3 capped seam vertices are more than 1 mm from the opposite edge (worst 2401.4 mm): ends are closed, so a visible step, not a hole |
| ORRA-0728_DoorwayWall_Leaf_1m | PASS | 2124 | 1 | 0.81 x 0.09 x 2.10 |  |
| ORRA-0729_GableTip_1m | PASS | 356 | 1 | 1.00 x 0.15 x 0.80 |  |
| ORRA-0729_GableUpper_1m | PASS | 1334 | 1 | 1.00 x 0.18 x 1.55 |  |
| ORRA-0730_AngledCorner_Small | PASS | 4184 | 1 | 1.22 x 1.21 x 3.00 |  |
| ORRA-0730_AngledCorner_SmallFloor | WARN | 396 | 1 | 1.00 x 1.00 x 0.19 | WARN `pivot`: origin is 0.015 m outside the bounds |
| ORRA-0731_EaveExtension_Boxed_1m | PASS | 1714 | 1 | 1.10 x 0.89 x 1.24 |  |
| ORRA-0731_RoofPanel_1m | PASS | 2736 | 1 | 1.10 x 2.10 x 1.62 |  |
| ORRA-0732_RidgeJoint_SmokeVent_1m | PASS | 2788 | 2 | 1.00 x 0.68 x 0.90 |  |
| ORRA-0733_StairModule_Steep_1m | WARN | 3994 | 14 | 0.84 x 2.03 x 3.98 | WARN `pivot`: origin is 0.078 m outside the bounds |
| ORRA-0734_BalconyModule_Iron_1m | PASS | 9510 | 6 | 1.00 x 0.90 x 1.98 |  |
| ORRA-0735_FenceSection_GardenGate_1m | PASS | 2108 | 3 | 1.17 x 0.35 x 2.70 |  |
| ORRA-0735_FenceSection_GardenGateLeaf | PASS | 1148 | 1 | 0.87 x 0.07 x 1.35 |  |
| ORRA-0736_PerimeterWall_Stile_1m | PASS | 5276 | 5 | 1.01 x 1.17 x 2.46 |  |
| ORRA-0737_SettlementGate_Lych_2m | PASS | 11556 | 10 | 2.57 x 2.08 x 3.74 |  |
| ORRA-0738_WorkspaceBay_Stall_2m | PASS | 11470 | 8 | 2.24 x 2.58 x 3.08 |  |
| ORRA-0739_ToolCloset_1m | PASS | 4954 | 6 | 1.13 x 0.96 x 2.54 |  |
| ORRA-0739_ToolCloset_Leaf | PASS | 1252 | 1 | 0.43 x 0.08 x 1.86 |  |
| ORRA-0740_LookoutDeck_Mast_1m | PASS | 9200 | 9 | 1.29 x 1.29 x 5.56 |  |
| ORRA-1221_FloorPanel_StairWell_4m | PASS | 16630 | 4 | 4.00 x 3.99 x 0.26 |  |
| ORRA-1221_FloorPanel_StairWellGuard | WARN | 4046 | 3 | 1.16 x 2.06 x 1.10 | WARN `pivot`: origin is 1.919 m outside the bounds |
| ORRA-1222_FoundationTile_Cellar_8m | PASS | 32692 | 4 | 8.02 x 4.11 x 1.04 |  |
| ORRA-1222_FoundationTile_CellarDoor | PASS | 1036 | 1 | 0.55 x 0.09 x 0.59 |  |
| ORRA-1223_CartRamp_4m | PASS | 66012 | 5 | 4.00 x 4.01 x 1.00 |  |
| ORRA-1224_HalfWall_Bench_4m | PASS | 12108 | 3 | 4.01 x 0.70 x 1.51 |  |
| ORRA-1225_FullWall_Frame_4m | PASS | 4680 | 1 | 4.00 x 0.17 x 3.00 |  |
| ORRA-1226_StoneWall_Arch_4m | PASS | 25728 | 3 | 4.01 x 0.71 x 3.00 |  |
| ORRA-1227_IronWindowWall_4m | PASS | 26912 | 7 | 4.00 x 0.24 x 3.00 |  |
| ORRA-1227_IronWindowWall_Glass | WARN | 480 | 1 | 3.73 x 0.01 x 1.76 | WARN `pivot`: origin is 0.930 m outside the bounds |
| ORRA-1227_IronWindowWall_Sash | PASS | 864 | 1 | 0.84 x 0.07 x 1.02 |  |
| ORRA-1228_DoorwayWall_Sliding_4m | PASS | 5627 | 4 | 4.00 x 0.36 x 3.00 |  |
| ORRA-1228_DoorwayWall_SlidingLeaf | PASS | 2476 | 1 | 1.15 x 0.10 x 2.62 |  |
| ORRA-1229_GablePanel_Loft_4m | PASS | 4044 | 3 | 4.00 x 1.33 x 1.59 |  |
| ORRA-1229_GablePanel_LoftDoor | PASS | 1292 | 1 | 0.78 x 0.08 x 0.92 |  |
| ORRA-1230_AngledCorner_BayWindow | WARN | 12458 | 6 | 4.21 x 4.22 x 3.00 | WARN `uv_area`: 192 of 12458 triangles (1.54%) have no UV area |
| ORRA-1230_AngledCorner_BayGlass | WARN | 288 | 1 | 1.37 x 1.37 x 1.42 | WARN `pivot`: origin is 1.277 m outside the bounds |
| ORRA-1230_AngledCorner_BayFloor | WARN | 1526 | 1 | 4.00 x 4.00 x 0.22 | WARN `pivot`: origin is 0.014 m outside the bounds |
| ORRA-1231_EaveExtension_Veranda_4m | PASS | 9468 | 4 | 4.10 x 1.50 x 1.73 |  |
| ORRA-1231_RoofPanel_Skylight_4m | PASS | 10472 | 2 | 4.10 x 2.10 x 1.63 |  |
| ORRA-1232_RidgeJoint_Lantern_4m | WARN | 8036 | 2 | 4.00 x 1.34 x 1.44 | WARN `texel_density`: M_BM_TimberEndGrain: 0.43x the density its 0.5 m tile implies |
| ORRA-1233_StairModule_Wide_2m | PASS | 10032 | 8 | 2.01 x 2.09 x 2.80 |  |
| ORRA-1233_StairModule_WideBase | PASS | 12780 | 5 | 2.04 x 2.00 x 1.62 |  |
| ORRA-1234_BalconyModule_Gallery_4m | PASS | 19324 | 4 | 4.11 x 2.00 x 4.20 |  |
| ORRA-1234_BalconyModule_GalleryEnd | WARN | 4176 | 1 | 0.06 x 1.95 x 1.05 | WARN `pivot`: origin is 0.010 m outside the bounds |
| ORRA-1234_BalconyModule_GalleryPost | PASS | 832 | 1 | 0.23 x 0.28 x 4.20 |  |
| ORRA-1235_FenceSection_Wattle_4m | WARN | 36764 | 3 | 4.06 x 0.90 x 1.79 | WARN `texel_density`: M_BM_RopeFibre: 2.63x the density its 0.125 m tile implies |
| ORRA-1236_PerimeterWall_Railing_4m | PASS | 17820 | 7 | 4.01 x 0.59 x 2.35 |  |
| ORRA-1237_SettlementGate_Truss_8m | PASS | 39760 | 9 | 8.43 x 1.77 x 6.33 |  |
| ORRA-1238_WorkspaceBay_Hall_8m | PASS | 56362 | 12 | 8.23 x 4.94 x 5.51 |  |
| ORRA-1238_WorkspaceBay_HallVerge | WARN | 2948 | 2 | 0.25 x 4.96 x 2.41 | WARN `pivot`: origin is 3.176 m outside the bounds |
| ORRA-1238_WorkspaceBay_CraneTrolley | PASS | 14376 | 2 | 0.26 x 0.19 x 2.20 |  |
| ORRA-1239_CartShed_4m | PASS | 31113 | 6 | 4.09 x 2.96 x 3.79 |  |
| ORRA-1240_LookoutDeck_Roofed_4m | PASS | 48796 | 12 | 4.98 x 4.98 x 9.08 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
