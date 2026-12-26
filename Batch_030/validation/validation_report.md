# Validation: Batch_030

40 assets re-imported in Blender 5.2.6 LTS: **27 pass, 13 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0661_LowWindOak | WARN | 30828 | 1 | 2.99 x 2.28 x 1.94 | WARN `normals`: 0 zero-length/non-finite, 1.16% of corners oppose their face |
| ORRA-0662_SlimYoungOak | WARN | 50599 | 2 | 3.61 x 3.49 x 6.79 | WARN `normals`: 0 zero-length/non-finite, 1.22% of corners oppose their face |
| ORRA-0663_PlantedOak_WovenGuard | PASS | 14280 | 1 | 0.65 x 0.64 x 1.59 |  |
| ORRA-0664_DunePine_GreenToGround | PASS | 26067 | 1 | 2.10 x 1.81 x 3.20 |  |
| ORRA-0665_ConeSpruce_4m | PASS | 42180 | 1 | 2.10 x 2.16 x 4.35 |  |
| ORRA-0666_EspalierFruit_FourTiers | WARN | 21353 | 1 | 4.06 x 0.46 x 2.61 | WARN `uv_area`: 136 of 21353 triangles (0.64%) have no UV area |
| ORRA-0667_StakedStreetTree | WARN | 6939 | 2 | 1.90 x 1.65 x 4.13 | WARN `normals`: 0 zero-length/non-finite, 1.15% of corners oppose their face |
| ORRA-0668_ThreeStemUmbrella | PASS | 51648 | 1 | 4.64 x 4.43 x 3.13 |  |
| ORRA-0669_SnappedTrunk_NestHole | PASS | 6436 | 2 | 1.47 x 1.61 x 3.44 |  |
| ORRA-0670_UprightWillow | WARN | 27625 | 2 | 2.86 x 2.50 x 4.10 | WARN `normals`: 0 zero-length/non-finite, 1.88% of corners oppose their face |
| ORRA-0671_SiltWillow_SixStems | WARN | 5833 | 0 | 1.20 x 1.24 x 1.41 | WARN `normals`: 0 zero-length/non-finite, 2.00% of corners oppose their face |
| ORRA-0672_CushionConifer | PASS | 24541 | 1 | 0.90 x 0.83 x 0.65 |  |
| ORRA-0673_TwinPaleTree | WARN | 41982 | 1 | 2.99 x 2.73 x 5.27 | WARN `normals`: 0 zero-length/non-finite, 1.03% of corners oppose their face |
| ORRA-0674_LightSeeker_SlimTrunk | PASS | 32953 | 2 | 3.01 x 2.52 x 4.23 |  |
| ORRA-0675_FruitSpur_FiveFruits | WARN | 2369 | 0 | 0.65 x 0.42 x 0.46 | WARN `uv_area`: 75 of 2369 triangles (3.17%) have no UV area |
| ORRA-0676_PaleTrunk_BrokenInTwo | PASS | 5595 | 3 | 4.54 x 0.87 x 0.71 |  |
| ORRA-0677_BankRoots_Hanging | PASS | 6603 | 9 | 2.98 x 0.99 x 1.76 |  |
| ORRA-0678_CoppiceStump_NewShoots | PASS | 10086 | 1 | 1.55 x 1.21 x 1.86 |  |
| ORRA-0679_ThreeStemBirch | PASS | 29532 | 1 | 2.61 x 2.56 x 5.68 |  |
| ORRA-0680_LowGardenHedge_2m | PASS | 28340 | 1 | 2.14 x 0.67 x 1.04 |  |
| ORRA-1161_LyingCoastOak | PASS | 122607 | 5 | 9.83 x 8.41 x 6.19 |  |
| ORRA-1162_HollowGiantOak | PASS | 202791 | 6 | 15.35 x 14.18 x 12.06 |  |
| ORRA-1163_OpenGrownOak_LowFork | PASS | 67645 | 1 | 3.53 x 3.05 x 4.61 |  |
| ORRA-1164_RockPine_EightPads | PASS | 101620 | 10 | 10.84 x 7.70 x 10.92 |  |
| ORRA-1165_RidgeSpruce_TwoTops | PASS | 110962 | 5 | 6.05 x 5.79 x 16.30 |  |
| ORRA-1166_OldFruitTree_TimberProps | WARN | 89221 | 5 | 6.62 x 6.04 x 5.04 | WARN `uv_area`: 548 of 89221 triangles (0.61%) have no UV area |
| ORRA-1167_GiantKnuckleTree | WARN | 46554 | 2 | 7.20 x 6.45 x 7.22 | WARN `normals`: 0 zero-length/non-finite, 2.53% of corners oppose their face |
| ORRA-1168_MeetingTree_FlatRoof | PASS | 148618 | 5 | 13.88 x 12.59 x 5.22 |  |
| ORRA-1169_ForkedDeadGiant | PASS | 23565 | 11 | 6.54 x 4.65 x 9.73 |  |
| ORRA-1170_SplitWillow_LeafRoom | PASS | 135990 | 6 | 8.76 x 8.38 x 8.10 |  |
| ORRA-1171_ThicketRing_27Stems | WARN | 73966 | 1 | 4.40 x 4.45 x 3.80 | WARN `normals`: 0 zero-length/non-finite, 1.43% of corners oppose their face |
| ORRA-1172_CreepingConifer_DeadArms | PASS | 69270 | 1 | 3.82 x 3.55 x 1.87 |  |
| ORRA-1173_SevenLayerPaleTree | PASS | 78254 | 11 | 8.23 x 8.61 x 13.50 |  |
| ORRA-1174_ProppedLightSeeker | WARN | 138646 | 8 | 11.04 x 8.70 x 8.81 | WARN `normals`: 0 zero-length/non-finite, 1.02% of corners oppose their face |
| ORRA-1175_BroadFruitBough | WARN | 14356 | 0 | 2.94 x 2.63 x 0.71 | WARN `uv_area`: 316 of 14356 triangles (2.20%) have no UV area |
| ORRA-1176_UprootedGiant | PASS | 33419 | 7 | 11.65 x 3.36 x 3.05 |  |
| ORRA-1177_StiltRoots_1m5 | PASS | 30508 | 34 | 8.81 x 8.94 x 1.83 |  |
| ORRA-1178_HollowStump_Ferns | PASS | 30350 | 8 | 3.31 x 3.26 x 1.50 |  |
| ORRA-1179_TwinHangingBirch | PASS | 82897 | 17 | 6.78 x 5.51 x 12.81 |  |
| ORRA-1180_LaidFieldHedge_2m | PASS | 70057 | 1 | 2.41 x 2.12 x 3.83 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPlated`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
