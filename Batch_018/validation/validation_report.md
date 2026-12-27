# Validation: Batch_018

94 assets re-imported in Blender 5.2.6 LTS: **71 pass, 23 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0061_SailMerchant_Front | WARN | 18888 | 9 | 4.00 x 1.24 x 3.30 | WARN `texel_density`: M_BM_RopeFibre: 2.64x the density its 0.125 m tile implies |
| ORRA-0061_SailMerchant_Glass | WARN | 228 | 0 | 3.01 x 0.01 x 1.68 | WARN `pivot`: origin is 0.680 m outside the bounds |
| ORRA-0061_SailMerchant_DoorLeaf | PASS | 2816 | 1 | 1.12 x 0.17 x 2.09 |  |
| ORRA-0062_ProvisionsStore_Front | PASS | 21334 | 10 | 4.00 x 1.59 x 3.30 |  |
| ORRA-0062_ProvisionsStore_Glass | WARN | 432 | 0 | 3.21 x 0.95 x 1.72 | WARN `pivot`: origin is 0.635 m outside the bounds |
| ORRA-0062_ProvisionsStore_DoorLeft | PASS | 2084 | 1 | 0.56 x 0.17 x 2.09 |  |
| ORRA-0062_ProvisionsStore_DoorRight | PASS | 1968 | 1 | 0.54 x 0.17 x 2.09 |  |
| ORRA-0063_BakerWindow_Hatch | PASS | 10280 | 5 | 1.96 x 1.07 x 2.25 |  |
| ORRA-0063_BakerWindow_Sash | PASS | 928 | 1 | 0.94 x 0.06 x 0.64 |  |
| ORRA-0064_Apothecary_Front | PASS | 24804 | 12 | 4.00 x 0.79 x 3.30 |  |
| ORRA-0064_Apothecary_Glass | WARN | 492 | 0 | 3.01 x 0.48 x 1.82 | WARN `pivot`: origin is 0.740 m outside the bounds |
| ORRA-0064_Apothecary_DoorLeaf | PASS | 5190 | 1 | 0.87 x 0.18 x 2.03 |  |
| ORRA-0065_Tailor_Front | PASS | 18700 | 9 | 4.00 x 1.14 x 3.30 |  |
| ORRA-0065_Tailor_Glass | WARN | 336 | 0 | 3.09 x 0.01 x 1.82 | WARN `pivot`: origin is 0.630 m outside the bounds |
| ORRA-0065_Tailor_DoorLeaf | PASS | 3900 | 1 | 1.00 x 0.17 x 1.90 |  |
| ORRA-0066_FishStall_Front | PASS | 14030 | 7 | 4.00 x 0.89 x 3.30 |  |
| ORRA-0066_FishStall_Flap | PASS | 1568 | 1 | 0.64 x 0.10 x 1.33 |  |
| ORRA-0066_FishStall_FlapStay | PASS | 212 | 0 | 0.01 x 0.03 x 1.02 |  |
| ORRA-0067_TeaHouse_Front | WARN | 19474 | 17 | 4.01 x 1.43 x 3.31 | WARN `texel_density`: M_BM_RopeFibre: 3.23x the density its 0.125 m tile implies |
| ORRA-0067_TeaHouse_Screen | WARN | 2340 | 1 | 0.72 x 0.04 x 2.18 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-0068_PotteryShop_Front | PASS | 25328 | 11 | 4.00 x 0.97 x 3.30 |  |
| ORRA-0069_ToolKiosk_Body | PASS | 20852 | 8 | 2.69 x 2.00 x 3.31 |  |
| ORRA-0069_ToolKiosk_Flap | PASS | 2120 | 1 | 1.38 x 0.08 x 0.89 |  |
| ORRA-0069_ToolKiosk_FlapStay | PASS | 212 | 0 | 0.01 x 0.03 x 0.89 |  |
| ORRA-0070_CarpenterShop_Front | PASS | 6702 | 6 | 4.01 x 0.91 x 3.31 |  |
| ORRA-0070_CarpenterShop_LeftFirst | WARN | 3512 | 1 | 0.78 x 0.05 x 2.40 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-0070_CarpenterShop_LeftSecond | WARN | 3970 | 1 | 0.79 x 0.08 x 2.40 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-0070_CarpenterShop_RightFirst | WARN | 3536 | 1 | 0.78 x 0.05 x 2.40 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-0070_CarpenterShop_RightSecond | WARN | 3890 | 1 | 0.78 x 0.08 x 2.40 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-0071_CoopCounter_Body | WARN | 15012 | 5 | 3.13 x 0.83 x 2.30 | WARN `texel_density`: M_BM_TimberEndGrain: 0.377x the density its 0.5 m tile implies |
| ORRA-0071_CoopCounter_Flap | PASS | 992 | 1 | 0.69 x 0.60 x 0.09 |  |
| ORRA-0072_VendorBooth_Hooped | WARN | 21382 | 12 | 2.63 x 1.69 x 2.60 | WARN `texel_density`: M_BM_RopeFibre: 3.15x the density its 0.125 m tile implies |
| ORRA-0073_RetractAwning_Box | PASS | 3010 | 1 | 3.06 x 0.24 x 1.61 |  |
| ORRA-0073_RetractAwning_Arms | PASS | 800 | 1 | 2.98 x 0.05 x 1.12 |  |
| ORRA-0073_RetractAwning_ClothOut | WARN | 3444 | 0 | 2.76 x 0.88 x 0.72 | WARN `pivot`: origin is 0.131 m outside the bounds |
| ORRA-0073_RetractAwning_Valance | PASS | 3488 | 0 | 2.76 x 0.04 x 0.20 |  |
| ORRA-0074_StripedAwning_Dome | WARN | 11982 | 1 | 2.65 x 0.89 x 1.04 | WARN `texel_density`: M_BM_RopeFibre: 3.42x the density its 0.125 m tile implies |
| ORRA-0075_SignBracket_Timber | PASS | 2306 | 3 | 0.19 x 1.21 x 1.20 |  |
| ORRA-0075_SignBracket_Board | PASS | 1548 | 1 | 0.04 x 0.76 x 0.64 |  |
| ORRA-0076_StonePilaster_Mid | PASS | 1632 | 3 | 0.60 x 0.17 x 3.30 |  |
| ORRA-0076_StonePilaster_Corner | PASS | 1208 | 2 | 0.51 x 0.51 x 3.30 |  |
| ORRA-0077_TileBorder_1m | PASS | 4244 | 1 | 1.01 x 0.03 x 0.26 |  |
| ORRA-0077_TileBorder_Corner | PASS | 1450 | 1 | 0.26 x 0.03 x 0.26 |  |
| ORRA-0077_TileBorder_End | PASS | 1416 | 1 | 0.24 x 0.03 x 0.26 |  |
| ORRA-0078_NumberPlaque_Relief | PASS | 2580 | 1 | 0.42 x 0.06 x 0.32 |  |
| ORRA-0078_NumberPlaque_Blank | PASS | 552 | 1 | 0.42 x 0.06 x 0.32 |  |
| ORRA-0079_DisplayShelf_Case | PASS | 3056 | 1 | 1.06 x 0.34 x 1.33 |  |
| ORRA-0079_DisplayShelf_Door | PASS | 1196 | 1 | 0.85 x 0.09 x 1.15 |  |
| ORRA-0079_DisplayShelf_Goods | WARN | 5562 | 0 | 0.83 x 0.16 x 1.04 | WARN `pivot`: origin is 0.142 m outside the bounds |
| ORRA-0080_ShiftIndicator_Box | PASS | 2200 | 1 | 0.30 x 0.14 x 0.49 |  |
| ORRA-0080_ShiftIndicator_Blind | PASS | 560 | 0 | 0.16 x 0.07 x 0.13 |  |
| ORRA-0221_FloorPanel_2m | PASS | 6912 | 1 | 2.00 x 2.00 x 0.19 |  |
| ORRA-0221_FloorPanel_Footing | WARN | 328 | 2 | 0.45 x 0.43 x 0.92 | WARN `pivot`: origin is 0.187 m outside the bounds |
| ORRA-0222_FoundationTile_4m | PASS | 17508 | 1 | 4.00 x 4.00 x 1.01 |  |
| ORRA-0223_FoundationRamp_2m | PASS | 8462 | 3 | 1.98 x 2.00 x 0.65 |  |
| ORRA-0224_HalfWall_2m | PASS | 5459 | 1 | 2.00 x 0.21 x 1.51 |  |
| ORRA-0225_FullWall_2m | WARN | 7982 | 1 | 2.00 x 0.18 x 3.00 | WARN `seam_x`: all 88 open seam vertices lie within 1 mm of the opposite edge; 3 of 3 capped seam vertices are more than 1 mm from the opposite edge (worst 1146.9 mm): ends are closed, so a visible step, not a hole |
| ORRA-0225_CornerPost_3m | PASS | 448 | 1 | 0.22 x 0.22 x 3.00 |  |
| ORRA-0225_CornerPost_1m5 | PASS | 378 | 1 | 0.22 x 0.22 x 1.50 |  |
| ORRA-0226_StoneWall_2m | PASS | 16486 | 1 | 2.01 x 0.31 x 3.00 |  |
| ORRA-0226_StoneWall_CornerPier | PASS | 2172 | 1 | 0.36 x 0.36 x 3.00 |  |
| ORRA-0227_WindowWall_2m | PASS | 8876 | 4 | 2.00 x 0.28 x 3.00 |  |
| ORRA-0227_WindowWall_SlideShutter | PASS | 1132 | 1 | 0.51 x 0.09 x 1.39 |  |
| ORRA-0228_DoorwayWall_2m | WARN | 8296 | 3 | 2.00 x 0.33 x 3.00 | WARN `seam_x`: all 76 open seam vertices lie within 1 mm of the opposite edge; 3 of 3 capped seam vertices are more than 1 mm from the opposite edge (worst 718.8 mm): ends are closed, so a visible step, not a hole |
| ORRA-0228_DoorwayWall_LowerLeaf | PASS | 1832 | 1 | 1.26 x 0.08 x 1.10 |  |
| ORRA-0228_DoorwayWall_UpperLeaf | PASS | 2172 | 1 | 1.21 x 0.06 x 1.15 |  |
| ORRA-0229_GablePanel_2m | PASS | 1250 | 1 | 2.07 x 0.19 x 1.58 |  |
| ORRA-0230_AngledCorner_Wall | PASS | 11892 | 1 | 2.21 x 2.22 x 3.00 |  |
| ORRA-0230_AngledCorner_Floor | WARN | 808 | 1 | 2.00 x 2.00 x 0.19 | WARN `pivot`: origin is 0.015 m outside the bounds |
| ORRA-0231_EaveExtension_2m | PASS | 2814 | 1 | 2.10 x 0.89 x 1.11 |  |
| ORRA-0231_RoofPanel_2m | WARN | 4272 | 1 | 2.10 x 2.10 x 1.63 | WARN `pivot`: origin is 0.010 m outside the bounds |
| ORRA-0231_RoofVerge_Left | PASS | 1806 | 1 | 0.53 x 2.12 x 1.65 |  |
| ORRA-0231_RoofVerge_Right | PASS | 1782 | 1 | 0.53 x 2.12 x 1.65 |  |
| ORRA-0231_RoofVerge_LeftEave | PASS | 736 | 1 | 0.52 x 0.62 x 0.52 |  |
| ORRA-0231_RoofVerge_RightEave | PASS | 732 | 1 | 0.52 x 0.62 x 0.52 |  |
| ORRA-0232_RidgeJoint_2m | PASS | 2894 | 1 | 2.00 x 0.65 x 0.61 |  |
| ORRA-0232_RidgeJoint_End | PASS | 775 | 1 | 0.34 x 0.70 x 0.95 |  |
| ORRA-0233_StairModule_2m | PASS | 1772 | 1 | 1.02 x 2.03 x 1.80 |  |
| ORRA-0233_StairModule_Rail | WARN | 1196 | 1 | 0.09 x 2.04 x 2.48 | WARN `pivot`: origin is 0.076 m outside the bounds |
| ORRA-0233_StairModule_Landing | PASS | 3982 | 5 | 1.99 x 0.99 x 1.50 |  |
| ORRA-0234_BalconyModule_2m | PASS | 7374 | 4 | 2.00 x 1.65 x 2.51 |  |
| ORRA-0234_BalconyModule_EndRail | PASS | 1091 | 1 | 0.09 x 1.39 x 1.09 |  |
| ORRA-0235_FenceSection_2m | PASS | 4852 | 1 | 2.18 x 0.16 x 2.06 |  |
| ORRA-0235_FenceSection_EndPost | PASS | 204 | 1 | 0.16 x 0.16 x 2.06 |  |
| ORRA-0236_PerimeterWall_2m | PASS | 10920 | 1 | 2.01 x 0.47 x 1.82 |  |
| ORRA-0236_PerimeterWall_EndPier | PASS | 3252 | 2 | 0.70 x 0.71 x 2.06 |  |
| ORRA-0237_SettlementGate_4m | PASS | 8856 | 7 | 4.90 x 2.07 x 4.29 |  |
| ORRA-0238_WorkspaceBay_4m | PASS | 28314 | 10 | 4.13 x 3.89 x 3.96 |  |
| ORRA-0239_LeanToStore_2m | PASS | 10999 | 5 | 2.00 x 1.84 x 2.98 |  |
| ORRA-0239_LeanToStore_Side | WARN | 4552 | 1 | 0.07 x 1.49 x 2.51 | WARN `pivot`: origin is 0.060 m outside the bounds |
| ORRA-0239_LeanToStore_Firewood | PASS | 8061 | 1 | 1.64 x 0.37 x 0.83 |  |
| ORRA-0240_LookoutDeck_2m | PASS | 13588 | 10 | 2.20 x 2.26 x 4.59 |  |
| ORRA-0240_LookoutDeck_StairTrestle | PASS | 990 | 1 | 1.18 x 0.31 x 1.63 |  |
| ORRA-0240_LookoutDeck_Ladder | PASS | 2048 | 1 | 0.50 x 1.04 x 3.91 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Ochre`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Rose`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_SeaGrey`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RubbleMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TernePlate`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
