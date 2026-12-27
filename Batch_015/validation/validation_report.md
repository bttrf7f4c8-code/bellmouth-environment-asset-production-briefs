# Validation: Batch_015

24 assets re-imported in Blender 5.2.6 LTS: **10 pass, 14 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0401_Handcart | WARN | 18912 | 9 | 2.47 x 1.33 x 0.90 | WARN `uv_area`: 198 of 18912 triangles (1.05%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 2.44x the density its 0.125 m tile implies |
| ORRA-0402_FreightWagon | WARN | 49044 | 11 | 4.97 x 1.84 x 1.70 | WARN `uv_area`: 422 of 49044 triangles (0.86%) have no UV area |
| ORRA-0403_Wheelbarrow | WARN | 10036 | 4 | 1.79 x 0.68 x 1.51 | WARN `uv_area`: 76 of 10036 triangles (0.76%) have no UV area |
| ORRA-0404_MarketPushcart | WARN | 54832 | 9 | 1.74 x 1.24 x 2.25 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.72x the density its 1.0 m tile implies |
| ORRA-0406_FishingSkiff | WARN | 41960 | 18 | 5.94 x 2.08 x 1.37 | WARN `degenerate_triangles`: 162 of 41960 triangles have (near) zero area |
| ORRA-0408_HarborRowboat | WARN | 33056 | 15 | 4.01 x 1.44 x 0.94 | WARN `texel_density`: M_BM_RopeFibre: 2.44x the density its 0.125 m tile implies |
| ORRA-0409_OarSet | PASS | 7096 | 3 | 2.60 x 1.13 x 0.57 |  |
| ORRA-0410_BoatRudder | PASS | 5840 | 3 | 1.61 x 0.92 x 2.23 |  |
| ORRA-0405_PassengerFerry | PASS | 110580 | 26 | 15.22 x 4.61 x 7.00 |  |
| ORRA-0407_CoveredRiverboat | PASS | 60404 | 21 | 11.98 x 2.55 x 2.85 |  |
| ORRA-0412_StationPlatform | PASS | 15750 | 1 | 4.00 x 3.08 x 0.80 |  |
| ORRA-0413_RailStraight | WARN | 22426 | 3 | 4.00 x 2.30 x 0.28 | WARN `degenerate_triangles`: 4 of 22426 triangles have (near) zero area |
| ORRA-0414_RailCurve | WARN | 25978 | 7 | 5.03 x 3.13 x 0.28 | WARN `degenerate_triangles`: 4 of 25978 triangles have (near) zero area |
| ORRA-0415_RailSwitch | WARN | 53970 | 6 | 6.01 x 3.97 x 1.18 | WARN `degenerate_triangles`: 4 of 53970 triangles have (near) zero area |
| ORRA-0411_CargoPallet | PASS | 5544 | 1 | 1.21 x 0.99 x 0.15 |  |
| ORRA-0416_WaitingPavilion | PASS | 69916 | 7 | 5.69 x 3.35 x 3.50 |  |
| ORRA-0417_TimetableBoard | PASS | 34172 | 3 | 2.12 x 0.68 x 2.47 |  |
| ORRA-0418_FreightCarriage | WARN | 58762 | 5 | 4.33 x 1.96 x 2.78 | WARN `pivot`: origin is 0.257 m outside the bounds |
| ORRA-0419_LuggageTrolley | WARN | 18946 | 6 | 2.04 x 0.81 x 1.02 | WARN `texel_density`: M_BM_RopeFibre: 4.23x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-0420_TrailWaystation | WARN | 67286 | 8 | 4.26 x 3.23 x 2.87 | WARN `texel_density`: M_BM_RopeFibre: 2.67x the density its 0.125 m tile implies |
| ORRA-0405_PassengerFerry_Funnel | PASS | 4056 | 1 | 1.35 x 1.36 x 1.61 |  |
| ORRA-0412_StationPlatform_Steps | PASS | 5988 | 4 | 1.40 x 3.03 x 1.61 |  |
| ORRA-0413_RailStraight_2m | WARN | 13474 | 3 | 2.00 x 2.30 x 0.28 | WARN `degenerate_triangles`: 4 of 13474 triangles have (near) zero area |
| ORRA-0411_CargoPallet_Sacks | WARN | 21876 | 2 | 1.21 x 0.99 x 0.68 | WARN `texel_density`: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RailIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TrackBallast`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
