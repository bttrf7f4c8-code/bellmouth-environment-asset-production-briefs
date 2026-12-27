# Validation: Batch_047

119 assets re-imported in Blender 5.2.6 LTS: **96 pass, 23 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1541_CourtDoor_Frame | PASS | 2440 | 5 | 1.47 x 0.33 x 2.50 |  |
| ORRA-1541_CourtDoor_LowerLeaf | WARN | 2478 | 1 | 0.99 x 0.14 x 1.08 | WARN `pivot`: origin is 0.028 m outside the bounds |
| ORRA-1541_CourtDoor_UpperLeaf | WARN | 2112 | 1 | 0.98 x 0.15 x 1.05 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-1542_SlattedYardDoor_Frame | PASS | 1736 | 6 | 2.37 x 0.44 x 2.89 |  |
| ORRA-1542_SlattedYardDoor_LeafLeft | WARN | 2444 | 1 | 0.94 x 0.09 x 2.51 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-1542_SlattedYardDoor_LeafRight | WARN | 2434 | 1 | 0.92 x 0.11 x 2.50 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-1543_TiledArchDoor_Frame | PASS | 2238 | 6 | 1.64 x 0.33 x 2.71 |  |
| ORRA-1543_TiledArchDoor_Leaf | WARN | 4076 | 2 | 1.08 x 0.17 x 2.34 | WARN `pivot`: origin is 0.016 m outside the bounds |
| ORRA-1544_BenchHatch_Box | PASS | 3564 | 5 | 1.64 x 0.87 x 2.33 |  |
| ORRA-1544_BenchHatch_Lid | PASS | 1590 | 1 | 0.80 x 0.84 x 0.08 |  |
| ORRA-1545_GlazedSlidingDoor_Frame | PASS | 1732 | 3 | 2.48 x 0.34 x 2.75 |  |
| ORRA-1545_GlazedSlidingDoor_Leaf | PASS | 4328 | 1 | 1.06 x 0.05 x 2.35 |  |
| ORRA-1546_NichePortal | PASS | 3772 | 4 | 2.11 x 0.48 x 2.79 |  |
| ORRA-1547_TrellisFrame | PASS | 18830 | 4 | 2.50 x 0.30 x 2.72 |  |
| ORRA-1548_ServingWindow_Frame | PASS | 7784 | 2 | 1.15 x 0.39 x 1.24 |  |
| ORRA-1548_ServingWindow_Counter | PASS | 4872 | 1 | 1.04 x 0.47 x 0.50 |  |
| ORRA-1548_ServingWindow_ShutterLeft | PASS | 1170 | 1 | 0.48 x 0.05 x 0.38 |  |
| ORRA-1548_ServingWindow_ShutterRight | PASS | 1170 | 1 | 0.48 x 0.05 x 0.38 |  |
| ORRA-1549_FoldingShopWindow_Frame | PASS | 3500 | 5 | 2.78 x 0.41 x 2.91 |  |
| ORRA-1549_FoldingShopWindow_FirstLeaf | PASS | 800 | 1 | 0.57 x 0.06 x 1.95 |  |
| ORRA-1549_FoldingShopWindow_SecondLeaf | PASS | 1464 | 1 | 0.56 x 0.17 x 1.96 |  |
| ORRA-1550_LatticeClerestory | PASS | 14120 | 1 | 0.85 x 0.24 x 2.45 |  |
| ORRA-1551_PetalWindow | PASS | 5472 | 2 | 1.06 x 0.20 x 1.06 |  |
| ORRA-1552_BranchLeadedWindow | PASS | 18778 | 2 | 1.38 x 0.24 x 1.86 |  |
| ORRA-1553_InwardCasement_Frame | PASS | 6264 | 1 | 1.19 x 0.25 x 1.46 |  |
| ORRA-1553_InwardCasement_LeafLeft | PASS | 1500 | 1 | 0.47 x 0.12 x 0.92 |  |
| ORRA-1553_InwardCasement_LeafRight | PASS | 1184 | 1 | 0.45 x 0.07 x 0.92 |  |
| ORRA-1554_ArchedLouverPair_Left | PASS | 2837 | 1 | 0.53 x 0.05 x 1.42 |  |
| ORRA-1554_ArchedLouverPair_Right | PASS | 2837 | 1 | 0.53 x 0.05 x 1.41 |  |
| ORRA-1554_ArchedLouverPair_LeafCatch | PASS | 252 | 1 | 0.06 x 0.10 x 0.12 |  |
| ORRA-1555_PiercedShutter_Left | PASS | 1248 | 1 | 0.50 x 0.07 x 1.21 |  |
| ORRA-1555_PiercedShutter_Right | PASS | 1308 | 1 | 0.48 x 0.07 x 1.21 |  |
| ORRA-1556_PushOutLouver_Head | PASS | 1216 | 1 | 1.10 x 0.09 x 1.40 |  |
| ORRA-1556_PushOutLouver_Screen | PASS | 5388 | 1 | 1.02 x 0.06 x 1.20 |  |
| ORRA-1556_PushOutLouver_Prop | PASS | 236 | 1 | 0.02 x 0.03 x 0.51 |  |
| ORRA-1557_TileTroughLedge | PASS | 11780 | 3 | 1.28 x 0.44 x 0.90 |  |
| ORRA-1558_RoofLantern_Body | PASS | 4656 | 2 | 1.40 x 1.40 x 1.33 |  |
| ORRA-1558_RoofLantern_Flap | PASS | 772 | 1 | 0.59 x 0.34 x 0.30 |  |
| ORRA-1559_ClimberGrille | PASS | 5032 | 1 | 1.25 x 0.10 x 1.52 |  |
| ORRA-1560_FretTransom_Frame | WARN | 3968 | 1 | 1.16 x 0.12 x 0.46 | WARN `pivot`: origin is 0.084 m outside the bounds |
| ORRA-1560_FretTransom_TurnPanel | PASS | 2026 | 1 | 0.37 x 0.05 x 0.34 |  |
| ORRA-2041_StormDoor_Frame | WARN | 2502 | 4 | 1.53 x 0.57 x 2.62 | WARN `texel_density`: M_BM_RopeFibre: 2.39x the density its 0.125 m tile implies |
| ORRA-2041_StormDoor_Leaf | WARN | 3066 | 1 | 0.99 x 0.16 x 2.11 | WARN `pivot`: origin is 0.028 m outside the bounds |
| ORRA-2042_SeaGateDoors_Frame | WARN | 3558 | 6 | 2.79 x 0.50 x 3.31 | WARN `texel_density`: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies |
| ORRA-2042_SeaGateDoors_LeafLeft | WARN | 5118 | 1 | 1.07 x 0.18 x 2.65 | WARN `pivot`: origin is 0.016 m outside the bounds |
| ORRA-2042_SeaGateDoors_LeafRight | WARN | 5072 | 1 | 1.04 x 0.18 x 2.65 | WARN `pivot`: origin is 0.017 m outside the bounds |
| ORRA-2042_SeaGateDoors_FloodBoard | WARN | 850 | 1 | 2.44 x 0.09 x 0.30 | WARN `texel_density`: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies |
| ORRA-2042_SeaGateDoors_Bar | PASS | 452 | 1 | 1.72 x 0.06 x 0.15 |  |
| ORRA-2043_SprayArchDoor_Frame | PASS | 2020 | 6 | 1.33 x 0.42 x 2.61 |  |
| ORRA-2043_SprayArchDoor_Leaf | WARN | 3944 | 2 | 0.92 x 0.16 x 2.24 | WARN `pivot`: origin is 0.018 m outside the bounds |
| ORRA-2044_BattenedHatch_Coaming | PASS | 3584 | 8 | 1.68 x 1.37 x 1.14 |  |
| ORRA-2044_BattenedHatch_Cover | PASS | 764 | 1 | 0.60 x 0.89 x 0.08 |  |
| ORRA-2044_BattenedHatch_Tarpaulin | PASS | 6532 | 1 | 1.47 x 1.17 x 0.21 |  |
| ORRA-2045_ClinkerSlider_Track | PASS | 4216 | 1 | 3.19 x 0.51 x 2.99 |  |
| ORRA-2045_ClinkerSlider_Leaf | WARN | 4702 | 1 | 1.49 x 0.14 x 2.67 | WARN `pivot`: origin is 0.020 m outside the bounds |
| ORRA-2046_SaltWornPortal | PASS | 4468 | 4 | 2.31 x 0.47 x 2.82 |  |
| ORRA-2047_RopeCarvedFrame | PASS | 13858 | 3 | 1.64 x 0.14 x 2.51 |  |
| ORRA-2048_HauledShutter_Window | WARN | 3620 | 4 | 1.11 x 0.39 x 2.38 | WARN `texel_density`: M_BM_RopeFibre: 3.08x the density its 0.125 m tile implies<br>WARN `duplicate_faces`: 18 triangles duplicate another one in the same place |
| ORRA-2048_HauledShutter_Leaf | WARN | 2148 | 1 | 0.89 x 0.09 x 1.04 | WARN `texel_density`: M_BM_RopeFibre: 2.34x the density its 0.125 m tile implies |
| ORRA-2049_StormBoardShop_Window | PASS | 5456 | 5 | 2.97 x 0.66 x 2.39 |  |
| ORRA-2049_StormBoardShop_Board | PASS | 1090 | 1 | 2.60 x 0.07 x 0.64 |  |
| ORRA-2049_StormBoardShop_Bar | PASS | 344 | 1 | 2.86 x 0.02 x 0.12 |  |
| ORRA-2050_FinnedClerestory | PASS | 3504 | 7 | 1.08 x 0.48 x 2.56 |  |
| ORRA-2051_DeadlightWindow_Ring | PASS | 3080 | 1 | 0.80 x 0.23 x 0.78 |  |
| ORRA-2051_DeadlightWindow_Lid | PASS | 2076 | 1 | 0.79 x 0.09 x 0.70 |  |
| ORRA-2052_GuardedLeadedWindow | PASS | 25268 | 2 | 1.01 x 0.21 x 1.70 |  |
| ORRA-2053_StormCasement_Window | PASS | 4392 | 1 | 1.26 x 0.34 x 1.69 |  |
| ORRA-2053_StormCasement_StormSash | PASS | 1704 | 1 | 1.03 x 0.09 x 1.46 |  |
| ORRA-2054_StormShutterPair_Left | PASS | 1872 | 1 | 0.51 x 0.08 x 1.37 |  |
| ORRA-2054_StormShutterPair_Right | PASS | 1872 | 1 | 0.51 x 0.08 x 1.37 |  |
| ORRA-2054_StormShutterPair_WindHook | PASS | 602 | 1 | 0.29 x 0.05 x 0.09 |  |
| ORRA-2055_BarredShutter_Left | PASS | 1444 | 1 | 0.53 x 0.07 x 1.27 |  |
| ORRA-2055_BarredShutter_Right | PASS | 1356 | 1 | 0.51 x 0.07 x 1.27 |  |
| ORRA-2055_BarredShutter_Bar | PASS | 316 | 1 | 0.72 x 0.03 x 0.09 |  |
| ORRA-2056_CopperLouver_Frame | PASS | 2152 | 4 | 1.09 x 0.29 x 1.32 |  |
| ORRA-2056_CopperLouver_Blade | PASS | 552 | 1 | 0.88 x 0.05 x 0.19 |  |
| ORRA-2056_CopperLouver_Link | PASS | 584 | 1 | 0.03 x 0.04 x 0.93 |  |
| ORRA-2057_WindbreakLedge | PASS | 10016 | 5 | 1.38 x 0.32 x 1.07 |  |
| ORRA-2058_StormGlassPanel | PASS | 9414 | 1 | 1.00 x 2.03 x 0.11 |  |
| ORRA-2059_BasketGrille | PASS | 7688 | 1 | 1.28 x 0.22 x 1.49 |  |
| ORRA-2060_HoodedTransom_Frame | WARN | 1588 | 1 | 1.41 x 0.52 x 0.69 | WARN `texel_density`: M_BM_RopeFibre: 3.06x the density its 0.125 m tile implies |
| ORRA-2060_HoodedTransom_Flap | PASS | 1084 | 1 | 1.05 x 0.08 x 0.31 |  |
| ORRA-2541_PatchedPlankDoor_Frame | PASS | 1372 | 3 | 1.12 x 0.33 x 2.35 |  |
| ORRA-2541_PatchedPlankDoor_Leaf | WARN | 3900 | 1 | 0.94 x 0.13 x 2.11 | WARN `pivot`: origin is 0.028 m outside the bounds |
| ORRA-2542_MendedWarehouseDoor_Frame | PASS | 2733 | 4 | 2.41 x 0.47 x 2.94 |  |
| ORRA-2542_MendedWarehouseDoor_LeafLeft | WARN | 3976 | 1 | 0.92 x 0.11 x 2.34 | WARN `pivot`: origin is 0.016 m outside the bounds |
| ORRA-2542_MendedWarehouseDoor_LeafRight | WARN | 3517 | 1 | 0.89 x 0.11 x 2.34 | WARN `pivot`: origin is 0.016 m outside the bounds |
| ORRA-2543_RestoredArchDoor_Frame | PASS | 1444 | 6 | 1.20 x 0.33 x 2.51 |  |
| ORRA-2543_RestoredArchDoor_Leaf | WARN | 4452 | 2 | 1.03 x 0.16 x 2.29 | WARN `pivot`: origin is 0.024 m outside the bounds |
| ORRA-2544_ReboardedHatch_Kerb | PASS | 1946 | 4 | 1.50 x 1.31 x 1.00 |  |
| ORRA-2544_ReboardedHatch_LeafLeft | PASS | 2288 | 1 | 0.61 x 1.03 x 0.08 |  |
| ORRA-2544_ReboardedHatch_LeafRight | PASS | 1634 | 1 | 0.59 x 1.03 x 0.07 |  |
| ORRA-2545_HalfRebuiltSlider_Track | PASS | 4545 | 1 | 4.58 x 0.49 x 3.16 |  |
| ORRA-2545_HalfRebuiltSlider_Leaf | WARN | 8619 | 1 | 2.20 x 0.15 x 2.85 | WARN `pivot`: origin is 0.030 m outside the bounds |
| ORRA-2546_PiecedPortal | PASS | 4768 | 3 | 2.24 x 0.47 x 2.79 |  |
| ORRA-2547_SplicedCarvedFrame | PASS | 3472 | 3 | 1.61 x 0.13 x 2.47 |  |
| ORRA-2548_ResizedKitchenWindow_Frame | PASS | 2198 | 2 | 1.09 x 0.28 x 1.45 |  |
| ORRA-2548_ResizedKitchenWindow_LeafOld | PASS | 1070 | 1 | 0.36 x 0.08 x 0.76 |  |
| ORRA-2548_ResizedKitchenWindow_LeafNew | PASS | 684 | 1 | 0.36 x 0.08 x 0.76 |  |
| ORRA-2549_ReglazedDisplay | PASS | 7400 | 4 | 2.87 x 0.41 x 2.35 |  |
| ORRA-2550_SplintedClerestory | PASS | 6746 | 2 | 0.91 x 0.63 x 2.74 |  |
| ORRA-2551_SegmentedRoundWindow | PASS | 2161 | 1 | 0.97 x 0.19 x 0.98 |  |
| ORRA-2552_MixedLeadedWindow | PASS | 8074 | 3 | 1.40 x 0.30 x 1.79 |  |
| ORRA-2553_MendedCasement_Frame | PASS | 2092 | 1 | 1.29 x 0.29 x 1.56 |  |
| ORRA-2553_MendedCasement_LeafOld | PASS | 1380 | 1 | 0.47 x 0.08 x 1.20 |  |
| ORRA-2553_MendedCasement_LeafOther | PASS | 978 | 1 | 0.45 x 0.08 x 1.20 |  |
| ORRA-2554_OddShutterPair_Left | PASS | 2416 | 1 | 0.51 x 0.06 x 1.27 |  |
| ORRA-2554_OddShutterPair_Right | PASS | 1986 | 1 | 0.51 x 0.07 x 1.27 |  |
| ORRA-2555_SplintedShutterPair_Left | PASS | 2156 | 1 | 0.54 x 0.10 x 1.37 |  |
| ORRA-2555_SplintedShutterPair_Right | PASS | 2012 | 1 | 0.51 x 0.10 x 1.37 |  |
| ORRA-2555_SplintedShutterPair_Bar | WARN | 722 | 1 | 0.75 x 0.06 x 0.20 | WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies |
| ORRA-2556_MendedBlind_Frame | PASS | 2978 | 4 | 1.00 x 0.07 x 1.30 |  |
| ORRA-2556_MendedBlind_BladeOld | PASS | 220 | 1 | 0.89 x 0.01 x 0.08 |  |
| ORRA-2556_MendedBlind_BladeNew | PASS | 272 | 1 | 0.89 x 0.02 x 0.08 |  |
| ORRA-2557_StrappedLedge | PASS | 7532 | 3 | 1.21 x 0.40 x 0.69 |  |
| ORRA-2558_MixedGlassPanel | PASS | 1779 | 1 | 1.00 x 2.03 x 0.07 |  |
| ORRA-2559_CollaredGrille | PASS | 5366 | 1 | 1.24 x 0.09 x 1.51 |  |
| ORRA-2560_RehungTransom_Frame | PASS | 1488 | 1 | 1.39 x 0.26 x 0.62 |  |
| ORRA-2560_RehungTransom_Sash | PASS | 1172 | 1 | 1.05 x 0.11 x 0.32 |  |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperSheetSea`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborTimberBleached`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Wisteria`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Fresh`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
