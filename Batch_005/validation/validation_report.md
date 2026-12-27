# Validation: Batch_005

20 assets re-imported in Blender 5.2.6 LTS: **20 pass, 0 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0001_RoughLimestoneWall | PASS | 30121 | 1 | 4.00 x 0.34 x 3.00 |  |
| ORRA-0002_LimePlasterWall | PASS | 12720 | 2 | 4.00 x 0.38 x 3.00 |  |
| ORRA-0003_TimberFrameWall | PASS | 2807 | 1 | 4.00 x 0.23 x 3.00 |  |
| ORRA-0004_BrickFoundationWall | PASS | 15476 | 1 | 4.00 x 0.40 x 1.00 |  |
| ORRA-0005_CurvedCorner | PASS | 16358 | 11 | 2.05 x 2.04 x 3.25 |  |
| ORRA-0006_ChamferedCorner | PASS | 23472 | 18 | 4.61 x 4.61 x 6.51 |  |
| ORRA-0007_NarrowRowhouse | PASS | 17768 | 21 | 4.01 x 8.77 x 4.56 |  |
| ORRA-0008_FishermansHouse | PASS | 63810 | 36 | 9.99 x 6.66 x 10.10 |  |
| ORRA-0009_MerchantHouse | PASS | 156380 | 56 | 10.01 x 10.74 x 15.09 |  |
| ORRA-0010_HillsideCottage | PASS | 80714 | 31 | 10.93 x 7.72 x 7.88 |  |
| ORRA-0011_StoneChapel | PASS | 91901 | 36 | 7.37 x 12.28 x 10.82 |  |
| ORRA-0012_CouncilHall | PASS | 120481 | 47 | 13.59 x 10.59 x 14.38 |  |
| ORRA-0013_HarborWarehouse | PASS | 128564 | 37 | 10.99 x 16.50 x 11.20 |  |
| ORRA-0014_RaisedGranary | PASS | 40236 | 25 | 6.45 x 9.15 x 7.01 |  |
| ORRA-0015_PierDwelling | PASS | 35116 | 39 | 8.22 x 11.30 x 8.00 |  |
| ORRA-0016_CourtyardApartments | PASS | 178584 | 83 | 14.88 x 8.33 x 12.05 |  |
| ORRA-0017_ArcadeBay | PASS | 16678 | 14 | 4.00 x 3.10 x 4.51 |  |
| ORRA-0018_MasonryArchway | PASS | 32468 | 15 | 4.18 x 1.39 x 5.02 |  |
| ORRA-0019_StairTower | PASS | 39494 | 42 | 4.14 x 4.70 x 11.82 |  |
| ORRA-0020_MarketHall | PASS | 142214 | 45 | 13.79 x 16.83 x 9.00 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Ochre`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_Rose`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_SeaGrey`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_HarborBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_OxideRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RubbleMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
