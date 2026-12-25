# Validation: Batch_007

42 assets re-imported in Blender 5.2.6 LTS: **32 pass, 10 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0161_WindShapedOak | PASS | 80320 | 4 | 6.28 x 4.60 x 4.39 |  |
| ORRA-0162_MatureBroadOak | PASS | 174722 | 7 | 12.56 x 12.12 x 11.50 |  |
| ORRA-0163_OakSapling | WARN | 18935 | 0 | 1.32 x 1.26 x 2.76 | WARN `normals`: 0 zero-length/non-finite, 2.43% of corners oppose their face |
| ORRA-0164_TwistedSaltPine | PASS | 65811 | 6 | 5.29 x 4.59 x 6.24 |  |
| ORRA-0165_TallNarrowSpruce | PASS | 132733 | 4 | 3.22 x 3.28 x 12.07 |  |
| ORRA-0166_OrchardTree | WARN | 60145 | 2 | 4.04 x 4.13 x 4.38 | WARN `uv_area`: 368 of 60145 triangles (0.61%) have no UV area |
| ORRA-0167_PollardStreetTree | PASS | 34180 | 2 | 4.10 x 4.29 x 5.50 |  |
| ORRA-0168_LowSpreadingTree | PASS | 109269 | 3 | 9.33 x 8.35 x 4.77 |  |
| ORRA-0169_StandingSnag | PASS | 11140 | 4 | 3.52 x 3.78 x 7.40 |  |
| ORRA-0170_LeaningWillow | PASS | 74298 | 5 | 6.38 x 6.05 x 7.10 |  |
| ORRA-0171_WetlandShrub | WARN | 18776 | 0 | 2.14 x 2.37 x 2.23 | WARN `normals`: 0 zero-length/non-finite, 2.24% of corners oppose their face |
| ORRA-0172_DwarfConifer | PASS | 28827 | 0 | 1.94 x 1.79 x 1.39 |  |
| ORRA-0173_PaleShadeTree | WARN | 63029 | 7 | 4.36 x 4.25 x 8.51 | WARN `normals`: 0 zero-length/non-finite, 1.10% of corners oppose their face |
| ORRA-0174_SunwardTree | WARN | 97167 | 5 | 6.31 x 5.61 x 7.48 | WARN `normals`: 0 zero-length/non-finite, 1.52% of corners oppose their face |
| ORRA-0175_FruitBranch | WARN | 9215 | 0 | 1.53 x 0.77 x 0.43 | WARN `uv_area`: 315 of 9215 triangles (3.42%) have no UV area |
| ORRA-0176_FallenLog | PASS | 11776 | 4 | 5.97 x 1.02 x 1.09 |  |
| ORRA-0177_RootNetwork | PASS | 14411 | 20 | 4.42 x 4.50 x 0.59 |  |
| ORRA-0178_StumpFungi | PASS | 9370 | 1 | 1.73 x 1.86 x 0.89 |  |
| ORRA-0179_ThinBirch | PASS | 29737 | 4 | 3.00 x 2.99 x 8.59 |  |
| ORRA-0180_WindbreakHedge_2m | PASS | 49746 | 1 | 2.25 x 1.23 x 2.05 |  |
| ORRA-0181_CoastalGrass | PASS | 1050 | 0 | 0.76 x 0.68 x 0.39 |  |
| ORRA-0182_RiverGrass | PASS | 2496 | 0 | 1.68 x 1.69 x 1.66 |  |
| ORRA-0183_DryGrassTuft | WARN | 1254 | 0 | 0.86 x 0.89 x 0.68 | WARN `normals`: 0 zero-length/non-finite, 2.15% of corners oppose their face |
| ORRA-0184_BroadleafShade | PASS | 700 | 0 | 0.77 x 0.80 x 0.35 |  |
| ORRA-0185_WoodlandFern | PASS | 9945 | 0 | 1.26 x 1.34 x 0.62 |  |
| ORRA-0186_ReedCluster | PASS | 4354 | 0 | 1.28 x 1.34 x 2.59 |  |
| ORRA-0187_SaltSucculent | PASS | 11762 | 0 | 0.38 x 0.42 x 0.07 |  |
| ORRA-0188_FloweringCreeper | WARN | 6143 | 0 | 0.95 x 0.91 x 0.07 | WARN `uv_area`: 52 of 6143 triangles (0.85%) have no UV area |
| ORRA-0189_MossCushions | PASS | 8015 | 0 | 0.76 x 0.69 x 0.15 |  |
| ORRA-0190_LichenOverlay | PASS | 3330 | 0 | 1.34 x 0.89 x 0.25 |  |
| ORRA-0191_DockPlant | PASS | 3891 | 0 | 0.71 x 0.83 x 0.88 |  |
| ORRA-0192_RedWildflowers | WARN | 1895 | 0 | 0.45 x 0.47 x 0.41 | WARN `uv_area`: 26 of 1895 triangles (1.37%) have no UV area |
| ORRA-0193_CreamMeadowTuft | PASS | 4397 | 0 | 0.64 x 0.60 x 0.63 |  |
| ORRA-0194_PurpleHillFlowers | PASS | 4072 | 0 | 0.37 x 0.43 x 0.45 |  |
| ORRA-0195_SpinyShrub | PASS | 5923 | 1 | 1.34 x 1.34 x 1.24 |  |
| ORRA-0196_WallIvyStrand | PASS | 7835 | 0 | 1.01 x 0.20 x 2.08 |  |
| ORRA-0197_RailingVine_2m | WARN | 7302 | 0 | 2.05 x 0.21 x 0.63 | WARN `pivot`: origin is 0.397 m outside the bounds |
| ORRA-0198_LeafLitterPatch | PASS | 4042 | 0 | 1.32 x 1.27 x 0.06 |  |
| ORRA-0199_TwigScatter | PASS | 3450 | 0 | 1.58 x 1.18 x 0.06 |  |
| ORRA-0199_TwigScatter_Stick70 | PASS | 369 | 0 | 0.71 x 0.26 x 0.05 |  |
| ORRA-0199_TwigScatter_Stick40 | PASS | 197 | 0 | 0.40 x 0.16 x 0.04 |  |
| ORRA-0200_WetMeadowPatch | PASS | 9410 | 0 | 2.11 x 2.05 x 0.92 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPlated`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
