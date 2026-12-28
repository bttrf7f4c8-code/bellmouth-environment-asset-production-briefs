# Validation: Batch_032

40 assets re-imported in Blender 5.2.6 LTS: **32 pass, 8 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0621_LowCliff_4m | PASS | 60306 | 6 | 4.00 x 2.22 x 3.45 |  |
| ORRA-0622_BasaltSteps_ThreeRises | PASS | 13513 | 5 | 3.18 x 2.17 x 1.42 |  |
| ORRA-0623_SeatStone_FlatTop | PASS | 35344 | 1 | 1.49 x 0.70 x 0.68 |  |
| ORRA-0624_EdgeStones_2mRow | PASS | 17574 | 6 | 2.02 x 0.78 x 0.36 |  |
| ORRA-0625_ScreeTongue_NarrowFan | PASS | 62344 | 6 | 3.40 x 2.42 x 1.63 |  |
| ORRA-0626_TurfBank_3m | PASS | 38542 | 2 | 3.00 x 1.52 x 1.40 |  |
| ORRA-0627_DripLedge_OverPath | PASS | 74422 | 10 | 4.00 x 2.85 x 3.46 |  |
| ORRA-0628_CaveCell_LowCliff | PASS | 103974 | 11 | 4.00 x 3.57 x 3.45 |  |
| ORRA-0629_LeaningSlab_ForOne | PASS | 34796 | 8 | 3.02 x 2.26 x 2.20 |  |
| ORRA-0630_TurfSteps_ThreeLedges | WARN | 41256 | 3 | 4.00 x 1.91 x 1.40 | WARN `pivot`: origin is 0.065 m outside the bounds |
| ORRA-0631_Hummocks_WithTrack | PASS | 27604 | 4 | 3.80 x 3.00 x 0.72 |  |
| ORRA-0632_PathSlab_Polished | PASS | 46132 | 1 | 2.77 x 2.04 x 0.29 |  |
| ORRA-0633_ShingleWedge_WallFoot | WARN | 49046 | 1 | 2.00 x 1.16 x 0.64 | WARN `loose_geometry`: 6 loose vertices, 0 loose edges |
| ORRA-0634_RootSteps_SmallBank | PASS | 26818 | 5 | 2.30 x 2.10 x 1.00 |  |
| ORRA-0635_ClayPan_DriedPuddle | PASS | 39702 | 1 | 2.50 x 2.50 x 0.24 |  |
| ORRA-0636_RutHollow_CartTrack | PASS | 34856 | 1 | 2.60 x 3.20 x 0.28 |  |
| ORRA-0637_ShelfSteps_Landing | PASS | 40752 | 3 | 4.00 x 2.81 x 0.91 |  |
| ORRA-0638_CutBank_SunkenPath | PASS | 34255 | 3 | 3.00 x 1.86 x 1.72 |  |
| ORRA-0639_TurfSteps_SlopeEnd | WARN | 25969 | 4 | 2.00 x 2.07 x 1.40 | WARN `loose_geometry`: 1 loose vertices, 0 loose edges |
| ORRA-0640_ArchHeadland_120m | PASS | 33722 | 0 | 124.51 x 33.56 x 28.73 |  |
| ORRA-1121_LongCliff_16m_Buttress | PASS | 202734 | 16 | 16.00 x 5.71 x 7.33 |  |
| ORRA-1122_BasaltCauseway_Broad | PASS | 133468 | 41 | 8.90 x 10.03 x 2.70 |  |
| ORRA-1123_SplitGiant_WalkThrough | PASS | 99490 | 2 | 5.89 x 3.93 x 3.20 |  |
| ORRA-1124_BoulderField_WithTrack | PASS | 104074 | 15 | 9.07 x 6.29 x 1.17 |  |
| ORRA-1125_ScreeApron_8m_Path | WARN | 181006 | 2 | 8.00 x 6.85 x 4.13 | WARN `duplicate_faces`: 1 triangles duplicate another one in the same place |
| ORRA-1126_RiverBluff_Bend45 | PASS | 100340 | 16 | 12.20 x 7.88 x 2.85 |  |
| ORRA-1127_LongLedge_9m_Gallery | PASS | 131302 | 6 | 9.64 x 5.79 x 4.00 |  |
| ORRA-1128_TwinCave_OneHall | WARN | 177186 | 12 | 8.00 x 7.37 x 6.49 | WARN `loose_geometry`: 2 loose vertices, 0 loose edges |
| ORRA-1129_LongShelter_NaturalPier | PASS | 177884 | 9 | 11.86 x 6.57 x 4.07 |  |
| ORRA-1130_TerraceSlope_ZigzagPath | PASS | 99821 | 16 | 8.00 x 8.20 x 4.42 |  |
| ORRA-1131_GrassRidge_14m | PASS | 67206 | 11 | 14.00 x 6.00 x 1.81 |  |
| ORRA-1132_PavementField_ThreeSteps | PASS | 137956 | 9 | 9.19 x 6.89 x 1.10 |  |
| ORRA-1133_StormBeach_ThreeRidges | WARN | 167809 | 16 | 8.00 x 9.00 x 2.57 | WARN `loose_geometry`: 1 loose vertices, 0 loose edges<br>WARN `seam_x`: all 42 open seam vertices lie within 1 mm of the opposite edge; 1 of 1623 capped seam vertices are more than 1 mm from the opposite edge (worst 1.3 mm): ends are closed, so a visible step, not a hole |
| ORRA-1134_RootBank_10m_TwoTrees | PASS | 91144 | 5 | 9.99 x 3.36 x 2.20 |  |
| ORRA-1135_MudFlat_8m_Channel | WARN | 115231 | 17 | 8.00 x 8.00 x 0.70 | WARN `degenerate_triangles`: 27 of 115231 triangles have (near) zero area<br>WARN `loose_geometry`: 13 loose vertices, 0 loose edges |
| ORRA-1136_WetHollow_TwoIslands | PASS | 57210 | 15 | 10.00 x 7.50 x 1.06 |  |
| ORRA-1137_TidalPlatform_SurgeGullies | PASS | 74430 | 14 | 8.00 x 10.98 x 2.15 |  |
| ORRA-1138_GullyHead_WithChute | PASS | 90316 | 7 | 5.68 x 11.42 x 3.86 |  |
| ORRA-1139_TerraceNose_90deg | WARN | 45735 | 2 | 3.91 x 3.92 x 2.41 | WARN `pivot`: origin is 0.080 m outside the bounds<br>WARN `degenerate_triangles`: 1 of 45735 triangles have (near) zero area |
| ORRA-1140_CoastRange_900m | PASS | 25908 | 0 | 900.00 x 461.62 x 107.67 |  |

## Batch-level

- PASS `textures:M_BM_BasaltRock`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_ClayCrust`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CliffStrata`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_CoastalShingle`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_DistantRidge`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GrassSoil`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WetSilt`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
