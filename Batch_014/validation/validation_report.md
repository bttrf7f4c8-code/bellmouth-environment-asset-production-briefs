# Validation: Batch_014

20 assets re-imported in Blender 5.2.6 LTS: **7 pass, 13 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0381_SmallCrate | WARN | 6582 | 1 | 0.61 x 0.37 x 0.36 | WARN `texel_density`: M_BM_RopeFibre: 2.62x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-0382_ShippingCrate | PASS | 26736 | 1 | 1.62 x 1.08 x 1.13 |  |
| ORRA-0383_OpenCrate | WARN | 7828 | 5 | 0.82 x 0.52 x 0.47 | WARN `texel_density`: M_BM_RopeFibre: 2.54x the density its 0.125 m tile implies |
| ORRA-0384_CrateDebris | PASS | 15538 | 2 | 1.56 x 1.16 x 0.47 |  |
| ORRA-0385_LyingCask | PASS | 7444 | 2 | 0.99 x 0.67 x 0.76 |  |
| ORRA-0386_BandedBarrel | WARN | 9658 | 1 | 0.61 x 0.57 x 0.88 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-0387_OpenBarrel | PASS | 6632 | 12 | 0.82 x 0.91 x 0.74 |  |
| ORRA-0388_StackingJars | WARN | 32956 | 4 | 0.65 x 0.83 x 0.79 | WARN `texel_density`: M_BM_RopeFibre: 4.75x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.179x the density its 0.6 m tile implies |
| ORRA-0389_ClayAmphora | WARN | 10902 | 2 | 0.46 x 0.46 x 1.02 | WARN `texel_density`: M_BM_RopeFibre: 4.96x the density its 0.125 m tile implies |
| ORRA-0390_WickerHamper | WARN | 40338 | 1 | 0.73 x 0.48 x 0.43 | WARN `texel_density`: M_BM_RopeFibre: 4.82x the density its 0.125 m tile implies |
| ORRA-0391_DrawstringSack | WARN | 7244 | 1 | 0.47 x 0.39 x 0.78 | WARN `texel_density`: M_BM_RopeFibre: 3.3x the density its 0.125 m tile implies |
| ORRA-0392_SealedParcel | WARN | 7692 | 1 | 0.44 x 0.32 x 0.10 | WARN `texel_density`: M_BM_RopeFibre: 5.26x the density its 0.125 m tile implies |
| ORRA-0393_BlanketBundle | WARN | 17806 | 2 | 0.92 x 0.43 x 0.41 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-0394_ToolCaddy | WARN | 7092 | 2 | 0.58 x 0.27 x 0.32 | WARN `uv_area`: 52 of 7092 triangles (0.73%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 4.53x the density its 0.125 m tile implies |
| ORRA-0395_LeatherSatchel | PASS | 9304 | 1 | 0.37 x 0.17 x 0.43 |  |
| ORRA-0396_EquipmentCase | PASS | 13308 | 1 | 0.81 x 0.45 x 0.31 |  |
| ORRA-0397_SpecimenJar | WARN | 3674 | 1 | 0.14 x 0.13 x 0.29 | WARN `texel_density`: M_BM_RopeFibre: 5.49x the density its 0.125 m tile implies |
| ORRA-0398_MineralTray | PASS | 7046 | 1 | 0.60 x 0.51 x 0.09 |  |
| ORRA-0399_SupplyRoll | WARN | 9234 | 1 | 0.97 x 0.27 x 0.30 | WARN `texel_density`: M_BM_RopeFibre: 3.42x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.179x the density its 0.6 m tile implies |
| ORRA-0400_SalvageBin | WARN | 14528 | 2 | 0.95 x 0.58 x 0.58 | WARN `uv_area`: 124 of 14528 triangles (0.85%) have no UV area<br>WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MineralAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WrapPaper`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
