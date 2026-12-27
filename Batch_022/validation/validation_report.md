# Validation: Batch_022

90 assets re-imported in Blender 5.2.6 LTS: **63 pass, 27 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0541_PivotDoor_Stops | PASS | 1934 | 3 | 1.12 x 0.30 x 2.31 |  |
| ORRA-0541_PivotDoor_Leaf | PASS | 3576 | 2 | 1.06 x 0.13 x 2.10 |  |
| ORRA-0541_PivotDoor_SpeakSlide | PASS | 144 | 1 | 0.25 x 0.04 x 0.21 |  |
| ORRA-0542_IronWarehouseDoor_Frame | PASS | 2086 | 3 | 1.70 x 0.30 x 2.29 |  |
| ORRA-0542_IronWarehouseDoor_LeafWide | PASS | 3545 | 1 | 1.03 x 0.16 x 2.09 |  |
| ORRA-0542_IronWarehouseDoor_LeafNarrow | PASS | 2865 | 1 | 0.57 x 0.10 x 2.09 |  |
| ORRA-0543_FrenchDoor_ArchedFrame | PASS | 1170 | 4 | 1.15 x 0.30 x 2.56 |  |
| ORRA-0543_FrenchDoor_LeafLeft | WARN | 3152 | 1 | 0.50 x 0.15 x 2.35 | WARN `pivot`: origin is 0.017 m outside the bounds |
| ORRA-0543_FrenchDoor_LeafRight | WARN | 2740 | 1 | 0.52 x 0.08 x 2.35 | WARN `pivot`: origin is 0.016 m outside the bounds |
| ORRA-0544_FlushHatch_Rim | PASS | 3914 | 4 | 1.20 x 1.20 x 0.65 |  |
| ORRA-0544_FlushHatch_Flap | PASS | 2866 | 1 | 0.89 x 0.90 x 0.09 |  |
| ORRA-0544_FlushHatch_Prop | PASS | 136 | 1 | 0.01 x 0.51 x 0.03 |  |
| ORRA-0545_TelescopeDoor_Track | PASS | 3718 | 1 | 3.00 x 0.37 x 2.83 |  |
| ORRA-0545_TelescopeDoor_Leaf | WARN | 3034 | 1 | 0.96 x 0.05 x 2.34 | WARN `pivot`: origin is 0.014 m outside the bounds |
| ORRA-0546_ShoulderedStoneFrame | PASS | 4840 | 6 | 1.51 x 0.33 x 2.76 |  |
| ORRA-0547_FlatCarvedFrame | PASS | 6756 | 3 | 1.39 x 0.06 x 2.60 |  |
| ORRA-0548_SlideKitchenWindow_Frame | PASS | 1716 | 1 | 0.88 x 0.29 x 0.80 |  |
| ORRA-0548_SlideKitchenWindow_Sash | WARN | 492 | 1 | 0.35 x 0.04 x 0.55 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-0548_SlideKitchenWindow_AwningShutter | PASS | 1444 | 1 | 0.90 x 0.05 x 0.73 |  |
| ORRA-0548_SlideKitchenWindow_Stay | PASS | 164 | 1 | 0.01 x 0.58 x 0.03 |  |
| ORRA-0549_ArchedDisplayWindow | WARN | 8440 | 2 | 2.30 x 0.54 x 2.07 | WARN `pivot`: origin is 0.015 m outside the bounds |
| ORRA-0550_SlimClerestory_Frame | WARN | 1102 | 2 | 0.55 x 0.15 x 1.90 | WARN `pivot`: origin is 0.040 m outside the bounds |
| ORRA-0550_SlimClerestory_TurnSash | PASS | 524 | 1 | 0.42 x 0.06 x 0.69 |  |
| ORRA-0551_PortLight_Ring | WARN | 1274 | 14 | 0.71 x 0.09 x 0.71 | WARN `pivot`: origin is 0.098 m outside the bounds |
| ORRA-0551_PortLight_Leaf | PASS | 2252 | 1 | 0.60 x 0.04 x 0.58 |  |
| ORRA-0552_TallLeadedWindow | WARN | 4504 | 2 | 0.75 x 0.18 x 2.10 | WARN `pivot`: origin is 0.035 m outside the bounds |
| ORRA-0553_BoxSashWindow_Frame | WARN | 1052 | 1 | 0.90 x 0.20 x 1.10 | WARN `pivot`: origin is 0.045 m outside the bounds |
| ORRA-0553_BoxSashWindow_Upper | PASS | 808 | 1 | 0.74 x 0.03 x 0.54 |  |
| ORRA-0553_BoxSashWindow_Lower | PASS | 590 | 1 | 0.74 x 0.07 x 0.51 |  |
| ORRA-0554_FoldShutter_LeftFirst | PASS | 2052 | 1 | 0.24 x 0.05 x 1.07 |  |
| ORRA-0554_FoldShutter_LeftSecond | PASS | 1661 | 1 | 0.23 x 0.05 x 1.07 |  |
| ORRA-0554_FoldShutter_RightFirst | PASS | 2052 | 1 | 0.24 x 0.05 x 1.07 |  |
| ORRA-0554_FoldShutter_RightSecond | PASS | 1661 | 1 | 0.23 x 0.05 x 1.07 |  |
| ORRA-0554_FoldShutter_WallPin | PASS | 246 | 1 | 0.04 x 0.06 x 0.12 |  |
| ORRA-0555_IronShutter_Left | PASS | 1456 | 1 | 0.49 x 0.02 x 1.07 |  |
| ORRA-0555_IronShutter_Right | PASS | 1614 | 1 | 0.46 x 0.04 x 1.10 |  |
| ORRA-0556_FinBlind_Frame | WARN | 1180 | 4 | 0.87 x 0.09 x 1.07 | WARN `pivot`: origin is 0.015 m outside the bounds |
| ORRA-0556_FinBlind_Fin | PASS | 316 | 1 | 0.10 x 0.04 x 0.95 |  |
| ORRA-0556_FinBlind_LinkBar | PASS | 416 | 1 | 0.69 x 0.02 x 0.03 |  |
| ORRA-0557_PlanterBasket | PASS | 6144 | 1 | 0.70 x 0.35 x 0.44 |  |
| ORRA-0558_RoofLight_Kerb | PASS | 1892 | 4 | 0.91 x 1.43 x 0.27 |  |
| ORRA-0558_RoofLight_Sash | PASS | 1215 | 1 | 0.61 x 1.10 x 0.46 |  |
| ORRA-0559_TwistGrille | WARN | 6336 | 1 | 0.93 x 0.04 x 1.08 | WARN `pivot`: origin is 0.034 m outside the bounds |
| ORRA-0560_RowTransom_Frame | WARN | 560 | 1 | 1.12 x 0.12 x 0.30 | WARN `pivot`: origin is 0.086 m outside the bounds |
| ORRA-0560_RowTransom_Sash | PASS | 1042 | 1 | 1.00 x 0.17 x 0.19 |  |
| ORRA-1041_SideLightDoor_Frame | PASS | 2624 | 3 | 1.50 x 0.30 x 2.31 |  |
| ORRA-1041_SideLightDoor_Leaf | WARN | 6320 | 1 | 0.87 x 0.17 x 2.09 | WARN `pivot`: origin is 0.018 m outside the bounds |
| ORRA-1042_CartDoor_Frame | PASS | 2878 | 5 | 3.03 x 0.49 x 3.05 |  |
| ORRA-1042_CartDoor_LeafLeft | PASS | 3958 | 1 | 1.18 x 0.10 x 2.61 |  |
| ORRA-1042_CartDoor_LeafRight | PASS | 2054 | 4 | 1.15 x 0.11 x 2.61 |  |
| ORRA-1042_CartDoor_Wicket | PASS | 1832 | 1 | 0.75 x 0.10 x 1.79 |  |
| ORRA-1043_FanLightDoor_Frame | PASS | 4556 | 4 | 1.90 x 0.31 x 2.81 |  |
| ORRA-1043_FanLightDoor_Leaf | WARN | 3660 | 1 | 0.96 x 0.16 x 2.05 | WARN `pivot`: origin is 0.017 m outside the bounds |
| ORRA-1044_BarrelHatch_Kerb | PASS | 6676 | 5 | 2.17 x 1.61 x 1.07 |  |
| ORRA-1044_BarrelHatch_Lid | PASS | 2696 | 2 | 1.40 x 1.59 x 0.11 |  |
| ORRA-1045_PartingDoor_Rail | PASS | 2952 | 1 | 5.34 x 0.22 x 3.36 |  |
| ORRA-1045_PartingDoor_LeafLeft | WARN | 5882 | 1 | 1.34 x 0.10 x 3.13 | WARN `pivot`: origin is 0.016 m outside the bounds |
| ORRA-1045_PartingDoor_LeafRight | WARN | 5690 | 1 | 1.31 x 0.10 x 3.13 | WARN `pivot`: origin is 0.016 m outside the bounds |
| ORRA-1046_SeatPortal | PASS | 10544 | 14 | 2.50 x 0.52 x 3.25 |  |
| ORRA-1047_PostHoodFrame | PASS | 5488 | 9 | 2.60 x 0.65 x 3.74 |  |
| ORRA-1048_OffsetKitchenWindow_Frame | PASS | 1912 | 1 | 1.18 x 0.27 x 1.20 |  |
| ORRA-1048_OffsetKitchenWindow_Casement | WARN | 932 | 1 | 0.30 x 0.08 x 1.06 | WARN `pivot`: origin is 0.072 m outside the bounds |
| ORRA-1048_OffsetKitchenWindow_ShutterLeft | PASS | 3024 | 1 | 0.70 x 0.05 x 1.17 |  |
| ORRA-1048_OffsetKitchenWindow_ShutterRight | PASS | 1752 | 1 | 0.44 x 0.06 x 1.17 |  |
| ORRA-1049_GlassCaseWindow | PASS | 10124 | 6 | 2.82 x 0.78 x 2.69 |  |
| ORRA-1050_BroadClerestory_Frame | WARN | 2854 | 2 | 1.30 x 0.15 x 2.30 | WARN `pivot`: origin is 0.040 m outside the bounds |
| ORRA-1050_BroadClerestory_Vent | PASS | 614 | 1 | 0.38 x 0.09 x 0.44 |  |
| ORRA-1051_HalfRoundWindow_Frame | WARN | 1376 | 15 | 0.91 x 0.08 x 0.91 | WARN `pivot`: origin is 0.116 m outside the bounds |
| ORRA-1051_HalfRoundWindow_LeafLeft | PASS | 934 | 1 | 0.35 x 0.08 x 0.74 |  |
| ORRA-1051_HalfRoundWindow_LeafRight | PASS | 934 | 1 | 0.35 x 0.08 x 0.74 |  |
| ORRA-1052_SunriseLeadedWindow | WARN | 14438 | 2 | 1.40 x 0.19 x 2.50 | WARN `pivot`: origin is 0.035 m outside the bounds |
| ORRA-1053_TripleCasement_Frame | WARN | 2668 | 1 | 1.40 x 0.16 x 1.30 | WARN `pivot`: origin is 0.045 m outside the bounds |
| ORRA-1053_TripleCasement_LeafLeft | WARN | 792 | 1 | 0.35 x 0.08 x 0.85 | WARN `pivot`: origin is 0.074 m outside the bounds |
| ORRA-1053_TripleCasement_LeafRight | WARN | 792 | 1 | 0.35 x 0.08 x 0.85 | WARN `pivot`: origin is 0.074 m outside the bounds |
| ORRA-1054_FlapShutter_Left | PASS | 2206 | 4 | 0.71 x 0.05 x 1.27 |  |
| ORRA-1054_FlapShutter_Right | PASS | 2206 | 4 | 0.71 x 0.05 x 1.27 |  |
| ORRA-1054_FlapShutter_PushFlap | PASS | 877 | 1 | 0.56 x 0.06 x 0.45 |  |
| ORRA-1055_QuarterShutter_UpperLeft | PASS | 2044 | 1 | 0.74 x 0.05 x 0.71 |  |
| ORRA-1055_QuarterShutter_UpperRight | PASS | 2188 | 1 | 0.71 x 0.10 x 0.71 |  |
| ORRA-1055_QuarterShutter_LowerLeft | PASS | 1332 | 1 | 0.73 x 0.05 x 0.57 |  |
| ORRA-1055_QuarterShutter_LowerRight | PASS | 1492 | 1 | 0.71 x 0.10 x 0.57 |  |
| ORRA-1056_SlatRoller_Head | WARN | 1696 | 1 | 1.43 x 0.18 x 1.08 | WARN `texel_density`: M_BM_RopeFibre: 4.03x the density its 0.125 m tile implies |
| ORRA-1056_SlatRoller_Down | WARN | 1956 | 1 | 1.35 x 0.03 x 1.38 | WARN `texel_density`: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies |
| ORRA-1056_SlatRoller_Up | WARN | 2052 | 1 | 1.35 x 0.15 x 0.17 | WARN `texel_density`: M_BM_RopeFibre: 4.66x the density its 0.125 m tile implies |
| ORRA-1057_StepLedge | PASS | 17059 | 6 | 1.63 x 0.39 x 0.89 |  |
| ORRA-1058_GlassRoofField_Vented | PASS | 4422 | 1 | 2.00 x 2.01 x 0.21 |  |
| ORRA-1058_GlassRoofField_VentFlap | PASS | 1844 | 1 | 1.05 x 0.70 x 0.42 |  |
| ORRA-1059_Balconet | PASS | 8712 | 3 | 1.67 x 0.20 x 0.97 |  |
| ORRA-1060_RayTransom_Frame | WARN | 2182 | 1 | 1.90 x 0.13 x 0.60 | WARN `pivot`: origin is 0.090 m outside the bounds |
| ORRA-1060_RayTransom_Sash | PASS | 407 | 1 | 0.20 x 0.05 x 0.33 |  |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
