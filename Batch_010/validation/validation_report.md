# Validation: Batch_010

44 assets re-imported in Blender 5.2.6 LTS: **38 pass, 6 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0241_PublicFountain | PASS | 11996 | 4 | 1.70 x 1.24 x 2.18 |  |
| ORRA-0242_HandPump | PASS | 7850 | 2 | 1.06 x 1.35 x 1.67 |  |
| ORRA-0243_CoveredWell | PASS | 25586 | 12 | 2.24 x 1.82 x 2.79 |  |
| ORRA-0244_CeramicWaterJar | PASS | 11176 | 1 | 0.69 x 0.75 x 1.28 |  |
| ORRA-0245_CisternHouse | PASS | 41080 | 3 | 3.50 x 3.08 x 2.53 |  |
| ORRA-0246_TimberWaterTower | PASS | 34572 | 8 | 3.07 x 2.84 x 6.14 |  |
| ORRA-0247_CopperPipe_Straight2m | PASS | 4388 | 1 | 2.00 x 0.20 x 0.31 |  |
| ORRA-0248_CopperPipe_Elbow90 | PASS | 3816 | 1 | 0.40 x 0.40 x 0.31 |  |
| ORRA-0249_PipeValve | PASS | 5720 | 3 | 0.40 x 0.34 x 0.83 |  |
| ORRA-0250_RainBarrel | PASS | 7920 | 2 | 0.95 x 0.85 x 2.08 |  |
| ORRA-0251_RoofGutter_2m | PASS | 3338 | 0 | 2.00 x 0.21 x 0.17 |  |
| ORRA-0252_WallRotorBracket | PASS | 3616 | 1 | 0.92 x 0.62 x 1.49 |  |
| ORRA-0253_WindHouse | PASS | 33056 | 3 | 3.04 x 2.81 x 6.12 |  |
| ORRA-0254_SolarWaterFrame | PASS | 4952 | 2 | 1.23 x 2.25 x 1.78 |  |
| ORRA-0255_LampPostFluted | PASS | 4704 | 3 | 0.46 x 0.65 x 3.35 |  |
| ORRA-0256_HoodedWallLantern | PASS | 5296 | 1 | 0.31 x 0.48 x 0.54 |  |
| ORRA-0257_UtilityCabinet | PASS | 10148 | 1 | 1.26 x 0.64 x 1.83 |  |
| ORRA-0258_SlattedWasteBin | PASS | 9580 | 1 | 0.63 x 0.62 x 1.22 |  |
| ORRA-0259_StormDrainOutlet | WARN | 18876 | 9 | 2.71 x 2.75 x 1.84 | WARN `degenerate_triangles`: 16 of 18876 triangles have (near) zero area |
| ORRA-0260_WaterTreatmentShed | PASS | 47762 | 5 | 4.68 x 5.28 x 3.75 |  |
| ORRA-0242_HandPump_Lever | PASS | 648 | 0 | 0.11 x 0.70 x 0.83 |  |
| ORRA-0251_RoofGutter_Outlet | PASS | 2360 | 0 | 0.30 x 0.20 x 1.06 |  |
| ORRA-0252_WallRotor_Sails | WARN | 17168 | 0 | 1.96 x 0.56 x 1.99 | WARN `texel_density`: M_BM_RopeFibre: 3.37x the density its 0.125 m tile implies |
| ORRA-0253_WindHouse_Sails | WARN | 22792 | 0 | 0.52 x 3.10 x 3.10 | WARN `texel_density`: M_BM_RopeFibre: 3.35x the density its 0.125 m tile implies |
| ORRA-0281_CastIronRange | PASS | 14986 | 3 | 1.50 x 0.89 x 2.21 |  |
| ORRA-0282_BreadOven | PASS | 18826 | 4 | 2.01 x 2.00 x 2.15 |  |
| ORRA-0283_TiledHearthSurround | PASS | 9728 | 5 | 1.84 x 0.83 x 1.27 |  |
| ORRA-0284_BakerPrepCounter | WARN | 10734 | 3 | 1.90 x 0.74 x 1.05 | WARN `texel_density`: M_BM_RopeFibre: 3.29x the density its 0.125 m tile implies |
| ORRA-0285_StoneWorktop | PASS | 15740 | 6 | 1.80 x 0.66 x 1.06 |  |
| ORRA-0286_KneadingBoard | WARN | 4064 | 2 | 0.72 x 0.50 x 0.13 | WARN `texel_density`: M_BM_CandleWax: 8.04x the density its 0.25 m tile implies |
| ORRA-0287_RollingPin | PASS | 1744 | 1 | 0.45 x 0.07 x 0.07 |  |
| ORRA-0288_BreadLoafStack | PASS | 13180 | 3 | 0.60 x 0.43 x 0.24 |  |
| ORRA-0289_CookwareWallRack | PASS | 8888 | 1 | 1.13 x 0.30 x 0.78 |  |
| ORRA-0290_CastPotLidded | PASS | 4880 | 2 | 0.34 x 0.28 x 0.25 |  |
| ORRA-0291_CopperKettle | PASS | 4456 | 3 | 0.31 x 0.22 x 0.28 |  |
| ORRA-0292_StoneMortar | WARN | 2696 | 1 | 0.28 x 0.24 x 0.23 | WARN `uv_area`: 36 of 2696 triangles (1.34%) have no UV area |
| ORRA-0293_MixingBowl | PASS | 4160 | 1 | 0.41 x 0.34 x 0.19 |  |
| ORRA-0294_ServingPlate | PASS | 3840 | 1 | 0.30 x 0.30 x 0.03 |  |
| ORRA-0295_ServingSpoon | PASS | 2202 | 2 | 0.29 x 0.06 x 0.03 |  |
| ORRA-0296_CuttingBoard | PASS | 2814 | 2 | 0.57 x 0.26 x 0.08 |  |
| ORRA-0297_PantryCabinet | PASS | 18704 | 1 | 1.30 x 0.57 x 2.03 |  |
| ORRA-0298_SpiceRack | PASS | 11464 | 1 | 0.68 x 0.11 x 0.61 |  |
| ORRA-0299_CommunalTable | PASS | 6956 | 4 | 2.60 x 0.92 x 0.76 |  |
| ORRA-0300_StoneWashBasin | PASS | 9752 | 7 | 1.02 x 0.61 x 1.21 |  |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
