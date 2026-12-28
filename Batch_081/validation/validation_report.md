# Validation: Batch_081

82 assets re-imported in Blender 5.2.6 LTS: **65 pass, 17 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0161_WindShapedOak_LOD1 | PASS | 30312 | 0 | 6.31 x 4.63 x 4.38 |  |
| ORRA-0161_WindShapedOak_LOD2 | PASS | 9767 | 0 | 6.27 x 4.72 x 4.43 |  |
| ORRA-0162_MatureBroadOak_LOD1 | PASS | 64909 | 0 | 12.49 x 12.21 x 11.54 |  |
| ORRA-0162_MatureBroadOak_LOD2 | PASS | 21061 | 0 | 12.43 x 12.28 x 11.50 |  |
| ORRA-0164_TwistedSaltPine_LOD1 | PASS | 24838 | 0 | 5.25 x 4.51 x 6.23 |  |
| ORRA-0164_TwistedSaltPine_LOD2 | PASS | 7817 | 0 | 5.26 x 4.64 x 6.25 |  |
| ORRA-0165_TallNarrowSpruce_LOD1 | PASS | 49796 | 0 | 3.20 x 3.28 x 12.07 |  |
| ORRA-0165_TallNarrowSpruce_LOD2 | PASS | 15740 | 0 | 3.18 x 3.31 x 12.00 |  |
| ORRA-0166_OrchardTree_LOD1 | WARN | 22900 | 0 | 4.06 x 4.14 x 4.38 | WARN `uv_area`: 140 of 22900 triangles (0.61%) have no UV area |
| ORRA-0166_OrchardTree_LOD2 | PASS | 6948 | 0 | 4.06 x 4.06 x 4.40 |  |
| ORRA-0167_PollardStreetTree_LOD1 | PASS | 12704 | 0 | 4.12 x 4.35 x 5.53 |  |
| ORRA-0167_PollardStreetTree_LOD2 | PASS | 4118 | 0 | 4.09 x 4.28 x 5.52 |  |
| ORRA-0168_LowSpreadingTree_LOD1 | PASS | 41491 | 0 | 9.35 x 8.41 x 4.77 |  |
| ORRA-0168_LowSpreadingTree_LOD2 | PASS | 13570 | 0 | 9.46 x 8.40 x 4.83 |  |
| ORRA-0170_LeaningWillow_LOD1 | PASS | 27987 | 0 | 6.39 x 5.94 x 7.01 |  |
| ORRA-0170_LeaningWillow_LOD2 | WARN | 7870 | 0 | 6.30 x 5.60 x 7.03 | WARN `normals`: 0 zero-length/non-finite, 1.15% of corners oppose their face |
| ORRA-0171_WetlandShrub_LOD1 | WARN | 6932 | 0 | 2.13 x 2.34 x 2.25 | WARN `normals`: 0 zero-length/non-finite, 2.34% of corners oppose their face |
| ORRA-0171_WetlandShrub_LOD2 | WARN | 1916 | 0 | 2.19 x 2.36 x 2.25 | WARN `normals`: 0 zero-length/non-finite, 2.80% of corners oppose their face |
| ORRA-0173_PaleShadeTree_LOD1 | WARN | 22778 | 0 | 4.32 x 4.25 x 8.50 | WARN `normals`: 0 zero-length/non-finite, 1.01% of corners oppose their face |
| ORRA-0173_PaleShadeTree_LOD2 | PASS | 4380 | 0 | 4.38 x 4.37 x 8.52 |  |
| ORRA-0174_SunwardTree_LOD1 | WARN | 36620 | 0 | 6.36 x 5.63 x 7.51 | WARN `normals`: 0 zero-length/non-finite, 1.54% of corners oppose their face |
| ORRA-0174_SunwardTree_LOD2 | WARN | 11789 | 0 | 6.34 x 5.56 x 7.44 | WARN `normals`: 0 zero-length/non-finite, 1.63% of corners oppose their face |
| ORRA-0179_ThinBirch_LOD1 | PASS | 11341 | 0 | 2.96 x 3.02 x 8.61 |  |
| ORRA-0179_ThinBirch_LOD2 | PASS | 4038 | 0 | 3.04 x 2.95 x 8.63 |  |
| ORRA-0180_WindbreakHedge_2m_LOD1 | PASS | 18729 | 0 | 2.26 x 1.24 x 2.07 |  |
| ORRA-0180_WindbreakHedge_2m_LOD2 | PASS | 6198 | 0 | 2.32 x 1.29 x 2.09 |  |
| ORRA-0661_LowWindOak_LOD1 | WARN | 11536 | 0 | 3.02 x 2.31 x 1.95 | WARN `normals`: 0 zero-length/non-finite, 1.12% of corners oppose their face |
| ORRA-0661_LowWindOak_LOD2 | WARN | 3888 | 0 | 2.90 x 2.37 x 1.96 | WARN `normals`: 0 zero-length/non-finite, 1.06% of corners oppose their face |
| ORRA-0662_SlimYoungOak_LOD1 | WARN | 19224 | 0 | 3.64 x 3.55 x 6.81 | WARN `normals`: 0 zero-length/non-finite, 1.27% of corners oppose their face |
| ORRA-0662_SlimYoungOak_LOD2 | PASS | 6193 | 0 | 3.63 x 3.52 x 6.79 |  |
| ORRA-0679_ThreeStemBirch_LOD1 | PASS | 11545 | 0 | 2.64 x 2.50 x 5.66 |  |
| ORRA-0679_ThreeStemBirch_LOD2 | PASS | 3832 | 0 | 2.62 x 2.58 x 5.61 |  |
| ORRA-1161_LyingCoastOak_LOD1 | PASS | 46059 | 0 | 9.85 x 8.43 x 6.19 |  |
| ORRA-1161_LyingCoastOak_LOD2 | PASS | 14593 | 0 | 9.86 x 8.39 x 6.07 |  |
| ORRA-1162_HollowGiantOak_LOD1 | PASS | 75019 | 0 | 15.44 x 14.28 x 12.06 |  |
| ORRA-1162_HollowGiantOak_LOD2 | PASS | 23658 | 0 | 15.36 x 14.29 x 11.86 |  |
| ORRA-1164_RockPine_EightPads_LOD1 | PASS | 37845 | 0 | 10.82 x 7.69 x 10.92 |  |
| ORRA-1164_RockPine_EightPads_LOD2 | PASS | 11763 | 0 | 10.73 x 7.75 x 10.82 |  |
| ORRA-1165_RidgeSpruce_TwoTops_LOD1 | PASS | 41173 | 0 | 6.05 x 5.76 x 16.29 |  |
| ORRA-1165_RidgeSpruce_TwoTops_LOD2 | PASS | 12509 | 0 | 6.09 x 5.73 x 16.33 |  |
| ORRA-1168_MeetingTree_FlatRoof_LOD1 | PASS | 55622 | 0 | 13.97 x 12.66 x 5.20 |  |
| ORRA-1168_MeetingTree_FlatRoof_LOD2 | PASS | 18317 | 0 | 13.86 x 12.64 x 5.29 |  |
| ORRA-1170_SplitWillow_LeafRoom_LOD1 | PASS | 51078 | 0 | 8.73 x 8.35 x 8.10 |  |
| ORRA-1170_SplitWillow_LeafRoom_LOD2 | WARN | 12740 | 0 | 8.61 x 8.12 x 7.90 | WARN `normals`: 0 zero-length/non-finite, 1.72% of corners oppose their face |
| ORRA-1173_SevenLayerPaleTree_LOD1 | PASS | 28934 | 0 | 8.17 x 8.66 x 13.54 |  |
| ORRA-1173_SevenLayerPaleTree_LOD2 | PASS | 9558 | 0 | 8.34 x 8.70 x 13.60 |  |
| ORRA-1179_TwinHangingBirch_LOD1 | PASS | 31718 | 0 | 6.80 x 5.44 x 12.82 |  |
| ORRA-1179_TwinHangingBirch_LOD2 | PASS | 11451 | 0 | 6.81 x 5.39 x 12.85 |  |
| ORRA-1180_LaidFieldHedge_2m_LOD1 | PASS | 26463 | 0 | 2.40 x 2.16 x 3.84 |  |
| ORRA-1180_LaidFieldHedge_2m_LOD2 | PASS | 8015 | 0 | 2.52 x 2.22 x 3.95 |  |
| ORRA-1186_ReedWall_2m_LOD1 | PASS | 5697 | 0 | 2.51 x 1.42 x 3.08 |  |
| ORRA-1186_ReedWall_2m_LOD2 | PASS | 2443 | 0 | 2.66 x 1.66 x 3.09 |  |
| ORRA-1195_ThornThicket_2m6_LOD1 | WARN | 17413 | 0 | 3.03 x 2.15 x 1.66 | WARN `normals`: 0 zero-length/non-finite, 1.05% of corners oppose their face |
| ORRA-1195_ThornThicket_2m6_LOD2 | WARN | 4979 | 0 | 3.06 x 2.19 x 1.69 | WARN `normals`: 0 zero-length/non-finite, 1.53% of corners oppose their face |
| ORRA-1200_FullMeadow_3m_LOD1 | PASS | 15132 | 0 | 3.50 x 3.45 x 1.23 |  |
| ORRA-1200_FullMeadow_3m_LOD2 | PASS | 2835 | 0 | 3.27 x 3.14 x 1.23 |  |
| ORRA-1662_HalfCrownOak_StubSide_LOD1 | PASS | 52353 | 0 | 8.76 x 7.68 x 9.44 |  |
| ORRA-1662_HalfCrownOak_StubSide_LOD2 | PASS | 15978 | 0 | 8.76 x 7.63 x 9.40 |  |
| ORRA-2161_BankOak_WaterArm_LOD1 | WARN | 38497 | 0 | 4.72 x 9.22 x 7.08 | WARN `normals`: 0 zero-length/non-finite, 1.60% of corners oppose their face |
| ORRA-2161_BankOak_WaterArm_LOD2 | WARN | 12255 | 0 | 4.76 x 9.30 x 6.97 | WARN `normals`: 0 zero-length/non-finite, 1.57% of corners oppose their face |
| ORRA-0165_Cypress_SlimColumn_LOD1 | PASS | 72312 | 0 | 1.91 x 1.87 x 10.16 |  |
| ORRA-0165_Cypress_SlimColumn_LOD2 | PASS | 22937 | 0 | 1.91 x 1.85 x 10.12 |  |
| ORRA-0197_Wisteria_Run2m_LOD1 | PASS | 27665 | 0 | 2.50 x 0.50 x 1.16 |  |
| ORRA-0197_Wisteria_Run2m_LOD2 | PASS | 5609 | 0 | 2.28 x 0.55 x 1.15 |  |
| ORRA-1181_GreenTurf_Plain_LOD1 | PASS | 20035 | 0 | 3.09 x 3.09 x 0.13 |  |
| ORRA-1181_GreenTurf_Plain_LOD2 | PASS | 5484 | 0 | 3.09 x 3.04 x 0.22 |  |
| ORRA-1181_GreenTurf_Daisies_LOD1 | PASS | 21273 | 0 | 3.06 x 3.04 x 0.17 |  |
| ORRA-1181_GreenTurf_Daisies_LOD2 | PASS | 5819 | 0 | 3.07 x 3.04 x 0.18 |  |
| ORRA-1194_FlowerVerge_2m_LOD1 | PASS | 20096 | 0 | 2.68 x 1.27 x 1.06 |  |
| ORRA-1194_FlowerVerge_2m_LOD2 | PASS | 4735 | 0 | 2.74 x 1.47 x 1.08 |  |
| ORRA-1200_GreenMeadow_WhiteUmbels_LOD1 | PASS | 33288 | 0 | 3.34 x 3.43 x 1.03 |  |
| ORRA-1200_GreenMeadow_WhiteUmbels_LOD2 | PASS | 7194 | 0 | 3.23 x 3.58 x 1.04 |  |
| ORRA-1200_GreenMeadow_VioletSpikes_LOD1 | PASS | 25885 | 0 | 3.28 x 3.31 x 0.59 |  |
| ORRA-1200_GreenMeadow_VioletSpikes_LOD2 | PASS | 6054 | 0 | 3.16 x 3.51 x 0.69 |  |
| ORRA-1207_ChardRow_FullGrown2m_LOD1 | WARN | 8571 | 0 | 2.42 x 0.94 x 0.70 | WARN `texel_density`: M_BM_EarthPacked: 2.97x the density its 2.0 m tile implies |
| ORRA-1207_ChardRow_FullGrown2m_LOD2 | WARN | 1759 | 0 | 2.33 x 1.07 x 0.66 | WARN `texel_density`: M_BM_EarthPacked: 2.95x the density its 2.0 m tile implies |
| ORRA-0194_Lavender_MoundFullBloom_LOD1 | PASS | 19394 | 0 | 1.38 x 1.38 x 0.77 |  |
| ORRA-0194_Lavender_MoundFullBloom_LOD2 | PASS | 4650 | 0 | 1.36 x 1.39 x 0.76 |  |
| ORRA-1702_LavenderHedge_FullBloom2m_LOD1 | PASS | 52334 | 0 | 2.87 x 1.38 x 0.80 |  |
| ORRA-1702_LavenderHedge_FullBloom2m_LOD2 | PASS | 12422 | 0 | 2.86 x 1.40 x 0.80 |  |
| ORRA-1162_FarTrees_LeafyGroup_LOD1 | PASS | 28257 | 0 | 23.80 x 22.37 x 13.18 |  |
| ORRA-1162_FarTrees_LeafyGroup_LOD2 | PASS | 8703 | 0 | 23.43 x 21.95 x 13.18 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPlated`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas_LavenderBlue`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas_WisteriaLilac`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
