# Validation: clean

**SYNTHETIC TEST DATA - not Bellmouth assets**

5 assets re-imported in Blender 5.2.6 LTS: **5 pass, 0 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0001_CleanA | PASS | 524 | 2 | 2.00 x 2.00 x 0.30 |  |
| ORRA-0002_CleanB | PASS | 524 | 2 | 2.00 x 2.00 x 0.30 |  |
| ORRA-0003_CleanClimbing | PASS | 524 | 1 | 2.00 x 2.00 x 0.58 |  |
| ORRA-0004_CleanTJunction | PASS | 16 | 1 | 2.00 x 2.00 x 0.30 |  |
| ORRA-0005_CleanCappedEnds | PASS | 12 | 1 | 2.00 x 0.30 x 0.40 |  |

## Batch-level

- PASS `textures:M_BM_TestStone`: BC, N, ORM at 64 px
- PASS `textures:M_BM_TestSoil`: BC, N, ORM at 64 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
