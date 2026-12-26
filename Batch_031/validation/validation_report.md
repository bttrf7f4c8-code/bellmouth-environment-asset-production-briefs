# Validation: Batch_031

40 assets re-imported in Blender 5.2.6 LTS: **28 pass, 12 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0681_JointGrass_80cm | PASS | 737 | 0 | 0.85 x 0.16 x 0.13 |  |
| ORRA-0682_RunnerShoots_SevenStems | PASS | 984 | 0 | 1.33 x 0.66 x 0.64 |  |
| ORRA-0683_CurledHairGrass_ThreeTufts | WARN | 2331 | 0 | 0.47 x 0.42 x 0.19 | WARN `normals`: 0 zero-length/non-finite, 8.74% of corners oppose their face |
| ORRA-0684_HeartLeaf_FiveLeaves | PASS | 1760 | 0 | 0.62 x 0.49 x 0.40 |  |
| ORRA-0685_WallFern_NineFronds | PASS | 4935 | 0 | 0.44 x 0.29 x 0.18 |  |
| ORRA-0686_ReedShoots_OpenWater | PASS | 961 | 0 | 1.38 x 0.86 x 1.77 |  |
| ORRA-0687_PupRosettes_OnRunners | PASS | 4932 | 0 | 0.48 x 0.37 x 0.05 |  |
| ORRA-0688_BellCreeper_InnerCorner | WARN | 6567 | 0 | 0.41 x 0.49 x 0.28 | WARN `uv_area`: 40 of 6567 triangles (0.61%) have no UV area |
| ORRA-0689_JointMoss_TShape | PASS | 3333 | 0 | 1.04 x 0.79 x 0.04 |  |
| ORRA-0690_LichenPlate_ForWalls | WARN | 4272 | 0 | 0.54 x 0.07 x 0.38 | WARN `texel_density`: M_BM_LimestoneWeathered: 3.91x the density its 2.0 m tile implies |
| ORRA-0691_DockSeedling_FlatRosette | PASS | 768 | 0 | 0.32 x 0.33 x 0.14 |  |
| ORRA-0692_RedBells_ThreeStems | WARN | 1417 | 0 | 0.41 x 0.31 x 0.42 | WARN `uv_area`: 30 of 1417 triangles (2.12%) have no UV area |
| ORRA-0693_CreamDaisies_FiveHeads | WARN | 1318 | 0 | 0.30 x 0.36 x 0.32 | WARN `uv_area`: 12 of 1318 triangles (0.91%) have no UV area |
| ORRA-0694_PurpleGlobes_SevenStems | WARN | 2481 | 0 | 0.36 x 0.41 x 0.42 | WARN `uv_area`: 14 of 2481 triangles (0.56%) have no UV area |
| ORRA-0695_ThornCanes_FourArches | WARN | 4308 | 0 | 1.95 x 1.57 x 0.61 | WARN `uv_area`: 144 of 4308 triangles (3.34%) have no UV area |
| ORRA-0696_ClimbingIvy_OneRunner | PASS | 4978 | 0 | 1.15 x 0.08 x 2.14 |  |
| ORRA-0697_PostVine_TwoTurns | PASS | 1242 | 0 | 0.40 x 0.38 x 1.41 |  |
| ORRA-0698_CoinLeaves_ThinScatter | PASS | 1740 | 0 | 1.58 x 1.12 x 0.02 |  |
| ORRA-0699_SpruceTwigs_FiveCones | PASS | 3014 | 0 | 0.99 x 0.98 x 0.05 |  |
| ORRA-0700_SeepPatch_RushesMoss | WARN | 4103 | 0 | 0.94 x 0.57 x 0.60 | WARN `texel_density`: M_BM_Moss: 2.38x the density its 1.0 m tile implies |
| ORRA-1181_TussockGrass_OldFoot | PASS | 11411 | 1 | 1.39 x 1.42 x 1.19 |  |
| ORRA-1182_PlumeGrass_24Plumes | PASS | 18148 | 0 | 2.38 x 2.43 x 2.39 |  |
| ORRA-1183_RingGrass_BareMiddle | WARN | 7596 | 0 | 1.55 x 1.48 x 0.70 | WARN `normals`: 0 zero-length/non-finite, 2.13% of corners oppose their face |
| ORRA-1184_GiantLeaves_NineLeaves | PASS | 20896 | 1 | 2.52 x 2.55 x 1.86 |  |
| ORRA-1185_TrunkFern_17Fronds | PASS | 23241 | 1 | 2.17 x 2.10 x 1.84 |  |
| ORRA-1186_ReedWall_2m | PASS | 14904 | 0 | 2.51 x 1.48 x 3.00 |  |
| ORRA-1187_SucculentCarpet_RedStalks | WARN | 23000 | 0 | 1.19 x 0.84 x 0.41 | WARN `texel_density`: M_BM_Moss: 2.18x the density its 1.0 m tile implies |
| ORRA-1188_FlowerCascade_WallTop | WARN | 36650 | 0 | 1.82 x 0.54 x 1.15 | WARN `uv_area`: 460 of 36650 triangles (1.26%) have no UV area |
| ORRA-1189_MossCarpet_Hummocks | PASS | 32973 | 0 | 1.58 x 1.32 x 0.29 |  |
| ORRA-1190_LichenBoulder_Shell | PASS | 23381 | 1 | 1.43 x 1.17 x 0.77 |  |
| ORRA-1191_DockThicket_NineStalks | PASS | 22692 | 0 | 1.76 x 1.59 x 1.53 |  |
| ORRA-1192_RedFlowerBush_55Flowers | PASS | 41252 | 0 | 1.03 x 1.02 x 0.64 |  |
| ORRA-1193_CreamUmbels_Tall | PASS | 42127 | 0 | 1.31 x 1.13 x 1.55 |  |
| ORRA-1194_HeatherCushion_Woody | PASS | 44566 | 0 | 1.27 x 0.97 x 0.51 |  |
| ORRA-1195_ThornThicket_2m6 | WARN | 46975 | 1 | 3.01 x 2.12 x 1.71 | WARN `normals`: 0 zero-length/non-finite, 1.04% of corners oppose their face |
| ORRA-1196_IvyWall_OldStems | PASS | 86332 | 0 | 2.37 x 0.24 x 2.84 |  |
| ORRA-1197_Wisteria_Railing_2m | PASS | 46289 | 1 | 2.24 x 0.57 x 1.38 |  |
| ORRA-1198_LeafDrift_WallFoot | PASS | 29320 | 0 | 2.48 x 0.88 x 0.37 |  |
| ORRA-1199_StormWood_Heap | PASS | 16154 | 1 | 1.91 x 1.80 x 0.55 |  |
| ORRA-1200_FullMeadow_3m | PASS | 39947 | 0 | 3.40 x 3.46 x 1.24 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
