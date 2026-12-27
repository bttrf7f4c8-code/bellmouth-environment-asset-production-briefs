# Validation: Batch_013

41 assets re-imported in Blender 5.2.6 LTS: **20 pass, 21 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0341_SchoolDesk | PASS | 7460 | 3 | 1.12 x 0.50 x 0.74 |  |
| ORRA-0342_ClassroomChair | PASS | 3016 | 2 | 0.41 x 0.45 x 0.71 |  |
| ORRA-0343_TeachersDesk | PASS | 12180 | 4 | 1.46 x 0.74 x 0.95 |  |
| ORRA-0344_SlateBoard | PASS | 6308 | 5 | 1.90 x 0.73 x 1.85 |  |
| ORRA-0345_SchoolBookCubby | PASS | 29036 | 1 | 1.56 x 0.40 x 1.39 |  |
| ORRA-0346_SchoolBell | WARN | 6672 | 3 | 0.85 x 0.54 x 1.60 | WARN `texel_density`: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies |
| ORRA-0347_SchoolCoatRack | PASS | 37210 | 3 | 1.70 x 0.38 x 1.49 |  |
| ORRA-0348_InkpotQuill | PASS | 4292 | 1 | 0.36 x 0.18 x 0.28 |  |
| ORRA-0349_StudyGlobe | PASS | 6420 | 2 | 0.51 x 0.51 x 0.55 |  |
| ORRA-0350_PupilSlate | WARN | 2160 | 1 | 0.33 x 0.29 x 0.21 | WARN `uv_area`: 18 of 2160 triangles (0.83%) have no UV area<br>WARN `texel_density`: M_BM_SchoolSlate: 2.6x the density its 1.6 m tile implies; M_BM_RopeFibre: 5.76x the density its 0.125 m tile implies |
| ORRA-0351_ClinicCounter | PASS | 29686 | 4 | 2.12 x 0.68 x 1.63 |  |
| ORRA-0352_ExaminationCot | PASS | 44256 | 4 | 1.99 x 1.04 x 1.01 |  |
| ORRA-0353_PrivacyCurtain | PASS | 21776 | 4 | 2.00 x 1.07 x 1.84 |  |
| ORRA-0354_ClinicWallCabinet | PASS | 20480 | 1 | 0.98 x 0.64 x 1.36 |  |
| ORRA-0355_MedicineBottles | PASS | 10636 | 3 | 0.53 x 0.39 x 0.26 |  |
| ORRA-0356_ClinicWashbasin | PASS | 7168 | 3 | 0.81 x 0.49 x 1.26 |  |
| ORRA-0357_AssemblyLectern | PASS | 9668 | 3 | 0.80 x 0.96 x 1.44 |  |
| ORRA-0358_FoldingBench | WARN | 4032 | 3 | 1.60 x 0.33 x 0.45 | WARN `uv_area`: 24 of 4032 triangles (0.60%) have no UV area |
| ORRA-0359_BulletinBoard | WARN | 7444 | 1 | 1.63 x 0.12 x 1.25 | WARN `uv_area`: 59 of 7444 triangles (0.79%) have no UV area |
| ORRA-0360_LibraryReadingDesk | PASS | 16180 | 4 | 2.00 x 1.10 x 1.32 |  |
| ORRA-0358_FoldingBench_Folded | WARN | 3712 | 1 | 1.60 x 0.09 x 0.33 | WARN `uv_area`: 24 of 3712 triangles (0.65%) have no UV area |
| ORRA-0361_ProduceCrate | WARN | 36122 | 2 | 1.28 x 0.78 x 0.89 | WARN `texel_density`: M_BM_FoodSkins: 2.27x the density its 1.0 m tile implies |
| ORRA-0362_FishBaskets | WARN | 40080 | 1 | 0.79 x 0.49 x 0.46 | WARN `texel_density`: M_BM_FishSkins: 3.94x the density its 1.0 m tile implies |
| ORRA-0363_WeighingScale | WARN | 22448 | 2 | 0.64 x 0.23 x 0.61 | WARN `texel_density`: M_BM_FoodSkins: 3.37x the density its 1.0 m tile implies |
| ORRA-0364_FruitBasket | WARN | 31710 | 1 | 0.59 x 0.39 x 0.36 | WARN `texel_density`: M_BM_FoodSkins: 2.34x the density its 1.0 m tile implies |
| ORRA-0365_RootsBasket | WARN | 43261 | 1 | 0.70 x 0.59 x 0.52 | WARN `texel_density`: M_BM_RopeFibre: 3.97x the density its 0.125 m tile implies |
| ORRA-0366_PotteryStand | PASS | 37956 | 3 | 1.50 x 0.81 x 1.11 |  |
| ORRA-0367_ClothPile | PASS | 56408 | 3 | 1.50 x 0.76 x 0.87 |  |
| ORRA-0368_SackStack | WARN | 15310 | 4 | 1.24 x 1.41 x 0.67 | WARN `texel_density`: M_BM_RopeFibre: 3.16x the density its 0.125 m tile implies |
| ORRA-0369_OilJars | PASS | 19468 | 2 | 1.39 x 0.50 x 1.12 |  |
| ORRA-0370_HerbBundles | WARN | 31800 | 0 | 1.50 x 0.26 x 1.06 | WARN `texel_density`: M_BM_RopeFibre: 3.91x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.89x the density its 1.0 m tile implies |
| ORRA-0371_CuredFish | WARN | 33156 | 1 | 1.42 x 0.63 x 1.63 | WARN `texel_density`: M_BM_RopeFibre: 3.89x the density its 0.125 m tile implies; M_BM_FishSkins: 3.36x the density its 1.0 m tile implies |
| ORRA-0372_DriedFruitStrings | WARN | 34896 | 2 | 0.98 x 0.24 x 0.95 | WARN `texel_density`: M_BM_RopeFibre: 6.16x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.52x the density its 1.0 m tile implies |
| ORRA-0373_FlourBarrel | WARN | 9310 | 2 | 0.75 x 0.85 x 0.88 | WARN `texel_density`: M_BM_RopeFibre: 4.67x the density its 0.125 m tile implies |
| ORRA-0374_BreadCrate | PASS | 34756 | 1 | 0.72 x 0.49 x 0.25 |  |
| ORRA-0375_CheeseDisplay | WARN | 11744 | 4 | 0.92 x 0.44 x 0.34 | WARN `uv_area`: 132 of 11744 triangles (1.12%) have no UV area |
| ORRA-0376_TillBox | WARN | 24814 | 2 | 0.39 x 0.50 x 0.42 | WARN `texel_density`: M_BM_RopeFibre: 5.06x the density its 0.125 m tile implies |
| ORRA-0377_PricePlacards | WARN | 9616 | 2 | 0.71 x 0.55 x 1.57 | WARN `uv_area`: 90 of 9616 triangles (0.94%) have no UV area |
| ORRA-0378_RainCoveredTray | WARN | 24594 | 3 | 1.42 x 0.83 x 1.24 | WARN `texel_density`: M_BM_RopeFibre: 3.97x the density its 0.125 m tile implies |
| ORRA-0379_ClosedStallCover | WARN | 52136 | 2 | 3.00 x 1.77 x 2.17 | WARN `texel_density`: M_BM_RopeFibre: 2.3x the density its 0.125 m tile implies |
| ORRA-0380_HandcartCanopy | WARN | 20640 | 5 | 1.80 x 1.00 x 1.70 | WARN `texel_density`: M_BM_RopeFibre: 3.98x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CheeseAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FishSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FlourHeap`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RushCord`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SchoolSlate`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StudyGlobe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
