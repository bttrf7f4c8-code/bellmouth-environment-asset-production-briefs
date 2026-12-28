# Validation: Batch_079

30 assets re-imported in Blender 5.2.6 LTS: **21 pass, 9 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1127_SpringGrotto_Overhang | PASS | 291483 | 8 | 18.88 x 9.20 x 9.49 |  |
| ORRA-1153_SpringGrotto_ThreeArchFront | WARN | 89890 | 13 | 4.43 x 2.61 x 5.58 | WARN `pivot`: origin is 0.553 m outside the bounds |
| ORRA-1158_SpringGrotto_TorrentBed | PASS | 73148 | 30 | 7.51 x 7.75 x 3.81 |  |
| ORRA-1158_SpringGrotto_TorrentWater | PASS | 19040 | 0 | 6.23 x 6.95 x 4.16 |  |
| ORRA-1145_SpringGrotto_PoolBasin | PASS | 131558 | 63 | 18.24 x 12.80 x 3.53 |  |
| ORRA-1145_SpringGrotto_PoolWater | WARN | 39348 | 0 | 14.33 x 12.50 x 0.08 | WARN `pivot`: origin is 0.524 m outside the bounds |
| ORRA-1116_StoneBridge_ClampedPipe_LeftHand | WARN | 10844 | 4 | 4.58 x 0.62 x 3.94 | WARN `pivot`: origin is 2.420 m outside the bounds |
| ORRA-1038_LouvredScreen_FourPanels | PASS | 68624 | 6 | 6.28 x 0.71 x 2.19 |  |
| ORRA-1038_LouvredScreen_TwoPanels | PASS | 35296 | 4 | 3.28 x 1.45 x 2.19 |  |
| ORRA-0085_MooringLine_Taut | WARN | 23948 | 0 | 4.00 x 0.32 x 0.59 | WARN `pivot`: origin is 0.151 m outside the bounds |
| ORRA-0085_MooringLine_Slack6m | PASS | 33884 | 0 | 6.40 x 0.32 x 0.99 |  |
| ORRA-1181_GreenTurf_Plain | PASS | 52620 | 0 | 3.09 x 3.10 x 0.14 |  |
| ORRA-1181_GreenTurf_Daisies | PASS | 55864 | 0 | 3.06 x 3.04 x 0.18 |  |
| ORRA-1200_GreenMeadow_WhiteUmbels | PASS | 87662 | 0 | 3.42 x 3.47 x 1.03 |  |
| ORRA-1200_GreenMeadow_VioletSpikes | PASS | 66733 | 0 | 3.37 x 3.37 x 0.60 |  |
| ORRA-1194_FlowerVerge_2m | PASS | 52309 | 0 | 2.71 x 1.39 x 1.06 |  |
| ORRA-1211_FieldChannel_DryStone4m | PASS | 97372 | 8 | 4.00 x 2.95 x 1.22 |  |
| ORRA-1211_FieldChannel_DryStone4mWater | WARN | 3840 | 0 | 4.00 x 1.12 x 0.01 | WARN `pivot`: origin is 0.477 m outside the bounds |
| ORRA-1211_FieldChannel_SluiceDrop | PASS | 120938 | 13 | 4.01 x 2.93 x 2.73 |  |
| ORRA-1211_FieldChannel_SluiceDropWater | WARN | 5280 | 0 | 4.00 x 1.12 x 0.45 | WARN `pivot`: origin is 0.475 m outside the bounds |
| ORRA-1096_HeadlandBell_RockyPoint | PASS | 257503 | 15 | 31.29 x 25.46 x 10.15 |  |
| ORRA-1124_ShoreRocks_Group | PASS | 35808 | 4 | 8.02 x 4.71 x 3.26 |  |
| ORRA-1137_ShoreRocks_Skerry | PASS | 39790 | 5 | 12.16 x 4.04 x 2.62 |  |
| ORRA-0362_FishBox_Mackerel | WARN | 52040 | 1 | 0.66 x 0.51 x 0.28 | WARN `uv_area`: 768 of 52040 triangles (1.48%) have no UV area<br>WARN `texel_density`: M_BM_SkinMackerel: 4.91x the density its 1.0 m tile implies |
| ORRA-0362_FishBoxes_StackOfTwo | WARN | 84440 | 2 | 0.80 x 0.52 x 0.47 | WARN `uv_area`: 1200 of 84440 triangles (1.42%) have no UV area<br>WARN `texel_density`: M_BM_SkinMackerel: 4.87x the density its 1.0 m tile implies |
| ORRA-1207_ChardRow_FullGrown2m | WARN | 20634 | 0 | 2.37 x 0.93 x 0.66 | WARN `texel_density`: M_BM_EarthPacked: 2.98x the density its 2.0 m tile implies |
| ORRA-1140_FarSky_TwilightDome | PASS | 13952 | 0 | 1200.00 x 1200.00 x 724.75 |  |
| ORRA-0175_PearBough_FromTheStem | PASS | 26960 | 1 | 3.01 x 0.93 x 0.88 |  |
| ORRA-1127_SpringGrotto_MossCurtain_2m | PASS | 58171 | 0 | 2.22 x 0.62 x 1.74 |  |
| ORRA-1127_SpringGrotto_MossCurtain_1m | PASS | 24565 | 0 | 1.12 x 0.65 x 1.11 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GrassSoil`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GrassSoil_Dry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_IceShards`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_MainPipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Golden`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Ochre`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Sun`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RiverPebbles`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RiverStone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_ShoreRock`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinMackerel`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
