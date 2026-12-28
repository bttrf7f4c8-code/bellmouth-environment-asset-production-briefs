# Validation: Batch_008

79 assets re-imported in Blender 5.2.6 LTS: **60 pass, 19 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0021_ClayGableRoof_Bay4m | PASS | 47002 | 2 | 4.06 x 9.02 x 3.73 |  |
| ORRA-0021_ClayGableRoof_GableEnd | PASS | 9266 | 4 | 0.59 x 9.02 x 3.77 |  |
| ORRA-0021_ClayGableRoof_AtticWall4x8 | PASS | 2232 | 4 | 4.01 x 8.09 x 0.76 |  |
| ORRA-0022_SeamMetalRoof_LeanTo4m | PASS | 8674 | 1 | 4.00 x 3.37 x 1.17 |  |
| ORRA-0022_SeamMetalRoof_EndInfill | WARN | 2128 | 1 | 0.07 x 2.80 x 0.70 | WARN `pivot`: origin is 0.190 m outside the bounds |
| ORRA-0023_ShallowHipRoof_End | PASS | 16005 | 6 | 4.69 x 9.22 x 2.05 |  |
| ORRA-0023_ShallowHipRoof_Mid4m | PASS | 12120 | 4 | 4.02 x 9.15 x 2.04 |  |
| ORRA-0024_SawtoothRoof_Bay4m | PASS | 13920 | 5 | 4.09 x 8.22 x 2.64 |  |
| ORRA-0024_SawtoothRoof_VentSash | PASS | 384 | 1 | 0.29 x 0.71 x 0.80 |  |
| ORRA-0024_SawtoothRoof_EndEave | WARN | 1214 | 1 | 0.15 x 8.20 x 0.22 | WARN `pivot`: origin is 3.884 m outside the bounds |
| ORRA-0025_FlatParapetRoof_Bay4m | PASS | 19410 | 4 | 4.00 x 8.36 x 1.24 |  |
| ORRA-0025_FlatParapetRoof_SideParapet | PASS | 1644 | 1 | 0.42 x 8.00 x 1.00 |  |
| ORRA-0025_FlatParapetRoof_LanternBay4m | PASS | 19474 | 5 | 4.00 x 8.36 x 1.25 |  |
| ORRA-0026_CurvedSlateRoof_Bay4m | PASS | 26188 | 10 | 4.01 x 8.97 x 3.98 |  |
| ORRA-0026_CurvedSlateRoof_GableEnd | PASS | 4940 | 2 | 0.50 x 8.96 x 3.99 |  |
| ORRA-0027_RidgeCap_CrestedStrip2m | PASS | 3260 | 1 | 2.04 x 0.52 x 0.46 |  |
| ORRA-0027_RidgeCap_EndFinial | PASS | 3588 | 2 | 0.41 x 0.51 x 0.65 |  |
| ORRA-0028_RainGutter_Straight2m | PASS | 1038 | 1 | 2.00 x 0.16 x 0.12 |  |
| ORRA-0028_RainGutter_Outlet | PASS | 799 | 2 | 0.50 x 0.16 x 0.22 |  |
| ORRA-0028_RainGutter_StopEnd | PASS | 276 | 1 | 0.11 x 0.15 x 0.09 |  |
| ORRA-0029_RainGutter_OutsideCorner | PASS | 690 | 2 | 0.58 x 0.58 x 0.12 |  |
| ORRA-0029_RainGutter_InsideCorner | PASS | 714 | 2 | 0.57 x 0.57 x 0.19 |  |
| ORRA-0030_Downspout_DrainShoe | PASS | 2220 | 2 | 0.48 x 0.71 x 1.71 |  |
| ORRA-0030_Downspout_SwanNeck | PASS | 928 | 3 | 0.15 x 0.50 x 1.07 |  |
| ORRA-0030_Downspout_Pipe3m | PASS | 1088 | 1 | 0.15 x 0.12 x 3.00 |  |
| ORRA-0031_TimberTruss_QueenPost8m | WARN | 5448 | 6 | 0.35 x 7.90 x 3.03 | WARN `pivot`: origin is 0.050 m outside the bounds |
| ORRA-0032_RoofLantern | WARN | 9360 | 2 | 1.83 x 2.45 x 1.61 | WARN `pivot`: origin is 0.011 m outside the bounds |
| ORRA-0032_RoofLantern_VentSash | PASS | 444 | 1 | 0.21 x 0.59 x 0.49 |  |
| ORRA-0033_ChimneyStack_Ridge | WARN | 13838 | 3 | 1.18 x 0.95 x 2.59 | WARN `texel_density`: M_BM_LimePlaster: 4x the density its 4.0 m tile implies |
| ORRA-0034_RoofCowl_Base | PASS | 3996 | 2 | 0.78 x 0.86 x 1.58 |  |
| ORRA-0034_RoofCowl_Hood | PASS | 1158 | 2 | 0.86 x 0.39 x 0.66 |  |
| ORRA-0035_TimberBalcony_3m | PASS | 14043 | 8 | 3.00 x 1.48 x 2.37 |  |
| ORRA-0036_StoneCorbelBalcony | PASS | 5072 | 8 | 2.53 x 1.03 x 1.86 |  |
| ORRA-0037_TimberGallery_Bay4m | WARN | 21725 | 5 | 4.01 x 2.36 x 3.71 | WARN `seam_x`: all 142 open seam vertices lie within 1 mm of the opposite edge; 3 of 597 capped seam vertices are more than 1 mm from the opposite edge (worst 65.7 mm): ends are closed, so a visible step, not a hole |
| ORRA-0037_TimberGallery_End | PASS | 3778 | 4 | 0.82 x 2.37 x 3.71 |  |
| ORRA-0038_GalleryScreen_Louvered | WARN | 4328 | 1 | 1.89 x 0.06 x 1.82 | WARN `pivot`: origin is 0.035 m outside the bounds |
| ORRA-0039_TimberStair_QuarterTurn | PASS | 22301 | 17 | 4.99 x 3.59 x 4.37 |  |
| ORRA-0040_StoneStair_WallFlight | PASS | 9786 | 11 | 6.35 x 1.29 x 4.15 |  |
| ORRA-0041_PlankDoor_Frame | WARN | 1680 | 3 | 1.12 x 0.18 x 2.24 | WARN `pivot`: origin is 0.050 m outside the bounds |
| ORRA-0041_PlankDoor_Leaf | WARN | 3110 | 1 | 0.94 x 0.11 x 2.12 | WARN `pivot`: origin is 0.021 m outside the bounds |
| ORRA-0042_WarehouseDoor_Frame | PASS | 2932 | 3 | 2.00 x 0.35 x 2.61 |  |
| ORRA-0042_WarehouseDoor_LeafLeft | WARN | 3798 | 1 | 0.94 x 0.11 x 2.36 | WARN `pivot`: origin is 0.018 m outside the bounds |
| ORRA-0042_WarehouseDoor_LeafRight | WARN | 3552 | 1 | 0.90 x 0.11 x 2.36 | WARN `pivot`: origin is 0.018 m outside the bounds |
| ORRA-0043_TownDoor_ArchedFrame | WARN | 2474 | 4 | 1.20 x 0.19 x 2.40 | WARN `pivot`: origin is 0.050 m outside the bounds |
| ORRA-0043_TownDoor_Leaf | WARN | 3532 | 1 | 1.01 x 0.12 x 1.77 | WARN `pivot`: origin is 0.020 m outside the bounds |
| ORRA-0044_CellarHatch_Kerb | PASS | 1940 | 3 | 1.45 x 1.50 x 1.47 |  |
| ORRA-0044_CellarHatch_LeafLeft | PASS | 2940 | 1 | 0.60 x 1.31 x 0.38 |  |
| ORRA-0044_CellarHatch_LeafRight | PASS | 3111 | 1 | 0.56 x 1.31 x 0.38 |  |
| ORRA-0045_SlidingDoor_Track | PASS | 3946 | 1 | 4.80 x 0.26 x 2.94 |  |
| ORRA-0045_SlidingDoor_Leaf | PASS | 7334 | 1 | 2.24 x 0.12 x 2.72 |  |
| ORRA-0046_StoneDoorFrame_Recessed | PASS | 9208 | 3 | 2.00 x 0.37 x 2.61 |  |
| ORRA-0047_CarvedDoorFrame | PASS | 7084 | 3 | 1.63 x 0.14 x 2.58 |  |
| ORRA-0048_KitchenWindow | PASS | 1568 | 1 | 0.88 x 0.26 x 0.80 |  |
| ORRA-0048_KitchenWindow_ShutterLeft | PASS | 644 | 1 | 0.41 x 0.05 x 0.78 |  |
| ORRA-0048_KitchenWindow_ShutterRight | PASS | 644 | 1 | 0.41 x 0.05 x 0.78 |  |
| ORRA-0049_DisplayWindow_Canted | PASS | 7866 | 1 | 2.57 x 0.67 x 2.83 |  |
| ORRA-0050_ClerestoryWindow | WARN | 1664 | 1 | 0.60 x 0.16 x 2.20 | WARN `pivot`: origin is 0.046 m outside the bounds |
| ORRA-0050_ClerestoryWindow_Vent | PASS | 728 | 1 | 0.45 x 0.08 x 0.45 |  |
| ORRA-0051_RoundWindow_Frame | WARN | 1200 | 12 | 0.81 x 0.09 x 0.81 | WARN `pivot`: origin is 0.104 m outside the bounds |
| ORRA-0051_RoundWindow_Sash | PASS | 1256 | 1 | 0.68 x 0.10 x 0.65 |  |
| ORRA-0052_ArchedLeadedWindow | WARN | 3874 | 2 | 1.10 x 0.18 x 1.70 | WARN `pivot`: origin is 0.035 m outside the bounds |
| ORRA-0053_CasementWindow_Frame | WARN | 1056 | 1 | 1.00 x 0.16 x 1.30 | WARN `pivot`: origin is 0.045 m outside the bounds |
| ORRA-0053_CasementWindow_LeafLeft | PASS | 880 | 1 | 0.44 x 0.09 x 1.16 |  |
| ORRA-0053_CasementWindow_LeafRight | PASS | 644 | 1 | 0.43 x 0.06 x 1.16 |  |
| ORRA-0054_LouveredShutter_OpenLeft | PASS | 2060 | 1 | 0.51 x 0.05 x 1.28 |  |
| ORRA-0054_LouveredShutter_OpenRight | PASS | 2060 | 1 | 0.51 x 0.05 x 1.28 |  |
| ORRA-0054_LouveredShutter_Holdback | PASS | 400 | 1 | 0.05 x 0.16 x 0.18 |  |
| ORRA-0054_Shutter_Pintle | PASS | 206 | 1 | 0.03 x 0.11 x 0.08 |  |
| ORRA-0055_PlankShutter_ClosedLeft | PASS | 1276 | 1 | 0.54 x 0.07 x 1.27 |  |
| ORRA-0055_PlankShutter_ClosedRight | PASS | 1136 | 1 | 0.51 x 0.07 x 1.27 |  |
| ORRA-0055_PlankShutter_Bar | PASS | 200 | 1 | 0.87 x 0.02 x 0.06 |  |
| ORRA-0056_LouverBlind_Frame | WARN | 1868 | 4 | 0.96 x 0.05 x 1.27 | WARN `pivot`: origin is 0.015 m outside the bounds |
| ORRA-0056_LouverBlind_Blade | PASS | 212 | 1 | 0.87 x 0.07 x 0.05 |  |
| ORRA-0056_LouverBlind_TiltRod | PASS | 1496 | 1 | 0.02 x 0.03 x 1.15 |  |
| ORRA-0057_WindowPlanterLedge | PASS | 7306 | 1 | 1.10 x 0.37 x 0.57 |  |
| ORRA-0058_GlassRoofPanel_1x2m | PASS | 1836 | 1 | 1.00 x 2.03 x 0.08 |  |
| ORRA-0059_WindowGrille_Bellied | PASS | 5006 | 2 | 1.20 x 0.28 x 1.64 |  |
| ORRA-0060_TransomWindow_Frame | WARN | 1184 | 1 | 1.12 x 0.12 x 0.45 | WARN `pivot`: origin is 0.090 m outside the bounds |
| ORRA-0060_TransomWindow_Sash | PASS | 640 | 1 | 0.40 x 0.06 x 0.32 |  |

## Batch-level

- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RubbleMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TernePlate`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
