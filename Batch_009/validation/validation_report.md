# Validation: Batch_009

45 assets re-imported in Blender 5.2.6 LTS: **28 pass, 17 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0201_TimberVegetableBed | PASS | 23776 | 1 | 2.40 x 1.32 x 0.87 |  |
| ORRA-0202_StoneHerbBed | PASS | 39777 | 1 | 2.33 x 1.49 x 0.94 |  |
| ORRA-0203_FurrowedField | PASS | 16104 | 0 | 4.00 x 3.60 x 0.20 |  |
| ORRA-0204_StubbleField | PASS | 35672 | 0 | 3.05 x 3.00 x 0.18 |  |
| ORRA-0205_MatureGrainRow | PASS | 38961 | 0 | 2.58 x 0.86 x 1.24 |  |
| ORRA-0206_YoungGrainRow | PASS | 3640 | 0 | 2.31 x 0.53 x 0.32 |  |
| ORRA-0207_LeafyVegetableRow | PASS | 4416 | 0 | 2.14 x 0.40 x 0.56 |  |
| ORRA-0208_BeanTrellis | WARN | 27212 | 1 | 2.06 x 0.87 x 2.41 | WARN `texel_density`: M_BM_RopeFibre: 3.83x the density its 0.125 m tile implies |
| ORRA-0209_BerryCaneRow | WARN | 20956 | 1 | 2.28 x 1.55 x 2.03 | WARN `pivot`: origin is 0.059 m outside the bounds<br>WARN `uv_area`: 432 of 20956 triangles (2.06%) have no UV area<br>WARN `normals`: 0 zero-length/non-finite, 1.53% of corners oppose their face |
| ORRA-0210_OrchardStake | WARN | 2948 | 3 | 0.90 x 0.19 x 1.96 | WARN `texel_density`: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies |
| ORRA-0211_LogFlume | WARN | 3442 | 3 | 3.12 x 0.98 x 1.35 | WARN `texel_density`: M_BM_RopeFibre: 2.57x the density its 0.125 m tile implies |
| ORRA-0212_WateringTrough | PASS | 7857 | 2 | 2.51 x 1.38 x 1.26 |  |
| ORRA-0213_PaleOrchardFence | PASS | 8724 | 1 | 2.05 x 0.11 x 1.38 |  |
| ORRA-0214_WattleFence | PASS | 26056 | 1 | 2.08 x 0.08 x 1.43 |  |
| ORRA-0215_FieldGatePosts | PASS | 1704 | 2 | 4.42 x 0.19 x 2.02 |  |
| ORRA-0216_SeedlingGreenhouse | PASS | 37514 | 9 | 3.50 x 2.04 x 2.33 |  |
| ORRA-0217_CompostBin | PASS | 9184 | 1 | 1.25 x 1.95 x 1.45 |  |
| ORRA-0218_ToolShelter | WARN | 18674 | 4 | 2.66 x 1.59 x 2.48 | WARN `texel_density`: M_BM_RopeFibre: 4.24x the density its 0.125 m tile implies |
| ORRA-0219_FruitBasket | WARN | 25679 | 1 | 0.51 x 0.46 x 0.36 | WARN `uv_area`: 148 of 25679 triangles (0.58%) have no UV area |
| ORRA-0220_StackedHayBales | WARN | 32616 | 3 | 2.30 x 1.74 x 1.20 | WARN `texel_density`: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies |
| ORRA-0211_LogFlume_Water | WARN | 468 | 0 | 3.12 x 0.22 x 0.07 | WARN `pivot`: origin is 0.786 m outside the bounds |
| ORRA-0215_FieldGateLeaf | WARN | 3690 | 1 | 2.83 x 0.09 x 1.17 | WARN `pivot`: origin is 0.070 m outside the bounds |
| ORRA-0220_HayBaleSingle | WARN | 4916 | 1 | 1.02 x 0.56 x 0.45 | WARN `texel_density`: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies |
| ORRA-0261_WroughtStreetLamp | PASS | 14852 | 2 | 0.52 x 0.96 x 3.44 |  |
| ORRA-0262_CourtyardBollardLight | PASS | 2328 | 1 | 0.42 x 0.42 x 1.05 |  |
| ORRA-0263_SuspendedLantern | PASS | 5200 | 1 | 0.16 x 0.19 x 0.63 |  |
| ORRA-0264_GlassPendantLamp | WARN | 5492 | 1 | 0.33 x 0.33 x 1.16 | WARN `texel_density`: M_BM_RopeFibre: 3.54x the density its 0.125 m tile implies |
| ORRA-0265_OilTableLantern | PASS | 4084 | 1 | 0.16 x 0.17 x 0.35 |  |
| ORRA-0266_ShieldWallSconce | PASS | 3126 | 1 | 0.23 x 0.21 x 0.56 |  |
| ORRA-0267_WindowCandleHolder | PASS | 2172 | 1 | 0.24 x 0.16 x 0.16 |  |
| ORRA-0268_PublicTimberBench | PASS | 7756 | 2 | 1.87 x 0.60 x 0.87 |  |
| ORRA-0269_CurvedStoneBench | PASS | 6228 | 4 | 2.94 x 0.95 x 0.52 |  |
| ORRA-0270_CoveredWaitingBench | PASS | 21726 | 5 | 3.18 x 1.98 x 2.72 |  |
| ORRA-0271_CourtyardPicnicTable | PASS | 5452 | 5 | 1.91 x 1.72 x 0.78 |  |
| ORRA-0272_DrinkingCupStand | PASS | 10196 | 3 | 0.63 x 0.60 x 1.35 |  |
| ORRA-0273_LowStonePlanter | PASS | 16384 | 1 | 1.32 x 0.62 x 0.81 |  |
| ORRA-0274_TallGlazedPlanter | PASS | 14369 | 1 | 0.66 x 0.65 x 1.38 |  |
| ORRA-0275_CityNoticeboard | WARN | 9576 | 4 | 1.98 x 1.13 x 2.79 | WARN `texel_density`: M_BM_BrassAged: 0.485x the density its 0.5 m tile implies |
| ORRA-0276_DirectionalSignpost | PASS | 5764 | 2 | 1.60 x 1.47 x 3.05 |  |
| ORRA-0277_RopeClothesline | WARN | 25860 | 2 | 4.26 x 1.04 x 2.62 | WARN `texel_density`: M_BM_RopeFibre: 3.11x the density its 0.125 m tile implies |
| ORRA-0278_CourtyardShadeCanopy | WARN | 17318 | 4 | 4.93 x 4.94 x 3.60 | WARN `texel_density`: M_BM_RopeFibre: 2.27x the density its 0.125 m tile implies |
| ORRA-0279_OutdoorDryingRack | WARN | 74573 | 1 | 2.20 x 1.10 x 1.96 | WARN `texel_density`: M_BM_RopeFibre: 3.15x the density its 0.125 m tile implies |
| ORRA-0280_ShiftBellHousing | PASS | 15432 | 4 | 1.39 x 1.06 x 3.14 |  |
| ORRA-0277_RopeClothesline_Empty | WARN | 7220 | 2 | 4.27 x 1.04 x 2.62 | WARN `texel_density`: M_BM_RopeFibre: 3.11x the density its 0.125 m tile implies |
| ORRA-0280_ShiftBell | WARN | 6422 | 1 | 0.62 x 0.51 x 1.09 | WARN `texel_density`: M_BM_RopeFibre: 2.41x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
