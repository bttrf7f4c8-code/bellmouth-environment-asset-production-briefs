# Validation: Batch_020

67 assets re-imported in Blender 5.2.6 LTS: **56 pass, 11 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0521_ClayGableRoof_SteepBay | WARN | 16800 | 4 | 2.41 x 3.00 x 1.97 | WARN `seam_x`: 8 of 872 open seam vertices are more than 1 mm from the opposite edge (worst 19.7 mm); 6 of 22 capped seam vertices are more than 1 mm from the opposite edge (worst 100.6 mm): ends are closed, so a visible step, not a hole |
| ORRA-0521_ClayGableRoof_SteepGable | PASS | 5680 | 7 | 1.48 x 3.11 x 2.18 |  |
| ORRA-0521_ClayGableRoof_KneeWall3x9 | PASS | 4410 | 4 | 3.01 x 9.65 x 1.51 |  |
| ORRA-0522_SeamMetalRoof_BracketCanopy | PASS | 4491 | 6 | 2.00 x 1.37 x 1.41 |  |
| ORRA-0523_ShallowHipRoof_Pavilion4x4 | PASS | 19976 | 4 | 5.27 x 5.27 x 2.05 |  |
| ORRA-0524_SawtoothRoof_NarrowBay2m5 | PASS | 22302 | 5 | 2.65 x 6.26 x 1.81 |  |
| ORRA-0524_SawtoothRoof_NarrowEndEave | WARN | 1358 | 1 | 0.15 x 6.20 x 0.22 | WARN `pivot`: origin is 2.384 m outside the bounds |
| ORRA-0525_FlatParapetRoof_TerraceHood | PASS | 30114 | 15 | 3.10 x 9.76 x 2.58 |  |
| ORRA-0525_FlatParapetRoof_HoodDoor | PASS | 1278 | 1 | 0.73 x 0.08 x 1.83 |  |
| ORRA-0526_CurvedSlateRoof_PointedBay2m | PASS | 8566 | 12 | 2.04 x 4.56 x 3.57 |  |
| ORRA-0526_CurvedSlateRoof_PointedGable | PASS | 4996 | 2 | 0.49 x 4.55 x 3.58 |  |
| ORRA-0527_RidgeCap_NarrowComb2m | PASS | 2816 | 1 | 2.03 x 0.34 x 0.34 |  |
| ORRA-0527_RidgeCap_NarrowSpike | PASS | 2316 | 2 | 0.33 x 0.33 x 0.90 |  |
| ORRA-0528_RainGutter_TimberTrough2m | PASS | 1060 | 1 | 2.00 x 0.14 x 0.17 |  |
| ORRA-0528_RainGutter_TroughOutlet | PASS | 852 | 1 | 0.50 x 0.14 x 0.24 |  |
| ORRA-0528_RainGutter_TroughStop | PASS | 268 | 1 | 0.14 x 0.14 x 0.17 |  |
| ORRA-0529_RainGutter_TroughOutsideCorner | PASS | 568 | 2 | 0.57 x 0.57 x 0.17 |  |
| ORRA-0529_RainGutter_TroughInsideCorner | PASS | 568 | 2 | 0.57 x 0.57 x 0.17 |  |
| ORRA-0530_Downspout_SquareLeadShoe | PASS | 610 | 2 | 0.23 x 0.80 x 1.68 |  |
| ORRA-0530_Downspout_SquareNeck | PASS | 512 | 3 | 0.23 x 0.49 x 1.07 |  |
| ORRA-0530_Downspout_SquarePipe3m | WARN | 760 | 1 | 0.22 x 0.11 x 3.00 | WARN `seam_z`: all 32 open seam vertices lie within 1 mm of the opposite edge; 4 of 4 capped seam vertices are more than 1 mm from the opposite edge (worst 6.5 mm): ends are closed, so a visible step, not a hole |
| ORRA-0531_TimberTruss_KingPost5m | WARN | 3488 | 4 | 0.29 x 4.91 x 1.77 | WARN `pivot`: origin is 0.047 m outside the bounds |
| ORRA-0532_RoofLantern_Hexagon | WARN | 5010 | 2 | 1.45 x 1.26 x 2.01 | WARN `pivot`: origin is 0.011 m outside the bounds |
| ORRA-0533_ChimneyStack_SlimBrick | PASS | 12066 | 3 | 0.69 x 0.75 x 3.06 |  |
| ORRA-0534_RoofCowl_RoundNeck | PASS | 2012 | 2 | 0.64 x 0.65 x 1.28 |  |
| ORRA-0534_RoofCowl_ElbowHood | PASS | 2804 | 2 | 0.73 x 0.34 x 0.53 |  |
| ORRA-0535_TimberBalcony_NarrowBoarded | PASS | 8312 | 5 | 1.60 x 0.99 x 1.61 |  |
| ORRA-0536_StoneCorbelBalcony_BowFront | PASS | 10381 | 10 | 1.67 x 0.89 x 1.96 |  |
| ORRA-0537_TimberGallery_NarrowBay2m5 | PASS | 10695 | 5 | 2.50 x 1.67 x 3.36 |  |
| ORRA-0537_TimberGallery_NarrowEnd | PASS | 3840 | 4 | 0.34 x 1.67 x 3.36 |  |
| ORRA-0538_GalleryScreen_FoldingLeaf | WARN | 3724 | 1 | 0.56 x 0.05 x 1.99 | WARN `pivot`: origin is 0.035 m outside the bounds |
| ORRA-0538_GalleryScreen_FoldingOuterLeaf | WARN | 3928 | 1 | 0.56 x 0.06 x 1.99 | WARN `pivot`: origin is 0.035 m outside the bounds |
| ORRA-0539_TimberStair_Winding | PASS | 15384 | 42 | 2.57 x 2.58 x 4.42 |  |
| ORRA-0540_StoneStair_WallTreads | PASS | 7552 | 24 | 6.15 x 1.41 x 4.16 |  |
| ORRA-1021_ClayGableRoof_ShedDormer7m | PASS | 85622 | 9 | 7.05 x 9.02 x 3.73 |  |
| ORRA-1021_ClayGableRoof_KneeWall7x8 | PASS | 7510 | 4 | 7.01 x 8.15 x 1.11 |  |
| ORRA-1022_SeamMetalRoof_ClearSpan6m | PASS | 11270 | 4 | 6.00 x 5.44 x 1.79 |  |
| ORRA-1022_SeamMetalRoof_ClearSpanEnd | PASS | 3282 | 2 | 0.45 x 5.46 x 1.03 |  |
| ORRA-1023_ShallowHipRoof_GabletEnd10m | PASS | 18808 | 6 | 5.91 x 11.74 x 2.86 |  |
| ORRA-1023_ShallowHipRoof_GabletMid5m | PASS | 13460 | 4 | 5.06 x 11.66 x 2.87 |  |
| ORRA-1024_SawtoothRoof_WideBay6m | PASS | 41438 | 5 | 6.09 x 12.23 x 3.40 |  |
| ORRA-1024_SawtoothRoof_WideEndEave | WARN | 2010 | 1 | 0.15 x 12.20 x 0.22 | WARN `pivot`: origin is 5.883 m outside the bounds |
| ORRA-1025_FlatParapetRoof_TerracePergola | PASS | 26860 | 26 | 7.12 x 8.33 x 2.87 |  |
| ORRA-1026_CurvedSlateRoof_SegmentBay5m | PASS | 22616 | 14 | 5.02 x 10.88 x 2.70 |  |
| ORRA-1026_CurvedSlateRoof_SegmentGable | PASS | 8956 | 2 | 0.53 x 10.86 x 2.72 |  |
| ORRA-1027_RidgeCap_VentRidge3m | PASS | 2354 | 1 | 3.00 x 0.75 x 0.48 |  |
| ORRA-1027_RidgeCap_VentEndCap | PASS | 1038 | 2 | 0.48 x 0.88 x 0.79 |  |
| ORRA-1028_RainGutter_LeadBox3m | PASS | 562 | 3 | 3.00 x 0.30 x 0.55 |  |
| ORRA-1028_RainGutter_BoxOutlet | PASS | 820 | 2 | 0.60 x 0.28 x 0.36 |  |
| ORRA-1028_RainGutter_BoxStop | PASS | 148 | 1 | 0.23 x 0.28 x 0.23 |  |
| ORRA-1029_RainGutter_BoxOutsideCorner | PASS | 438 | 2 | 0.98 x 0.98 x 0.55 |  |
| ORRA-1029_RainGutter_BoxInsideCorner | PASS | 462 | 2 | 0.82 x 0.82 x 0.60 |  |
| ORRA-1030_Downspout_CastBootDrain | PASS | 2504 | 3 | 0.84 x 0.84 x 1.70 |  |
| ORRA-1030_Downspout_HopperHead | PASS | 1080 | 3 | 0.48 x 0.57 x 1.03 |  |
| ORRA-1030_Downspout_CastPipe3m | PASS | 900 | 1 | 0.38 x 0.18 x 3.00 |  |
| ORRA-1031_TimberTruss_RodTied12m | WARN | 7372 | 5 | 0.43 x 11.81 x 3.05 | WARN `pivot`: origin is 0.097 m outside the bounds |
| ORRA-1032_RoofLantern_Monitor2x4 | WARN | 16492 | 4 | 2.99 x 5.05 x 1.90 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-1033_ChimneyStack_PartyWallSix | PASS | 11220 | 3 | 0.80 x 2.84 x 3.27 |  |
| ORRA-1034_RoofCowl_RidgeVent | PASS | 7448 | 2 | 3.10 x 1.22 x 1.68 |  |
| ORRA-1035_TimberBalcony_Wide5m | PASS | 21924 | 13 | 5.02 x 1.77 x 3.27 |  |
| ORRA-1036_StoneCorbelBalcony_Balustrade | PASS | 30740 | 9 | 4.23 x 1.27 x 2.28 |  |
| ORRA-1037_TimberGallery_WideBay5m | PASS | 27616 | 6 | 5.03 x 3.41 x 4.26 |  |
| ORRA-1037_TimberGallery_WideEnd | PASS | 7040 | 6 | 1.41 x 3.42 x 4.26 |  |
| ORRA-1038_GalleryScreen_SlidingTrack | PASS | 4933 | 3 | 4.75 x 0.23 x 2.43 |  |
| ORRA-1038_GalleryScreen_SlidingLeaf | WARN | 2020 | 1 | 1.62 x 0.10 x 2.34 | WARN `pivot`: origin is 0.075 m outside the bounds |
| ORRA-1039_TimberStair_DoubleFlight | PASS | 32874 | 20 | 12.96 x 1.92 x 4.58 |  |
| ORRA-1040_StoneStair_BroadLanding | PASS | 21288 | 39 | 4.80 x 8.29 x 4.37 |  |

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
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RubbleMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TernePlate`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
