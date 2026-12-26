# Validation: Batch_040

50 assets re-imported in Blender 5.2.6 LTS: **18 pass, 32 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0921_ShorebirdChick | WARN | 29868 | 1 | 0.09 x 0.06 x 0.09 | WARN `texel_density`: M_BM_SkinShoreChick: 0.288x the density its 0.1429 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 8.91% of corners oppose their face |
| ORRA-0922_MarshBird_Young | WARN | 31864 | 1 | 0.33 x 0.13 x 0.51 | WARN `normals`: 0 zero-length/non-finite, 10.46% of corners oppose their face |
| ORRA-0923_Duckling | WARN | 34654 | 1 | 0.17 x 0.09 x 0.10 | WARN `texel_density`: M_BM_SkinDuckling: 0.293x the density its 0.2368 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 8.92% of corners oppose their face |
| ORRA-0924_Fledgling | WARN | 25003 | 1 | 0.12 x 0.22 x 0.11 | WARN `normals`: 0 zero-length/non-finite, 6.16% of corners oppose their face |
| ORRA-0925_Moth_RoofWinged | WARN | 9836 | 1 | 0.03 x 0.02 x 0.01 | WARN `texel_density`: M_BM_Eyes: 4.59x the density its 0.02 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 3.05% of corners oppose their face |
| ORRA-0926_Butterfly_FreshFromChrysalis | WARN | 12689 | 1 | 0.08 x 0.18 x 0.12 | WARN `texel_density`: M_BM_Eyes: 3.3x the density its 0.02 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 2.01% of corners oppose their face |
| ORRA-0927_Dragonfly_FreshOnReed | WARN | 11300 | 1 | 0.09 x 0.12 x 0.26 | WARN `texel_density`: M_BM_DragonflyWing: 2.41x the density its 0.06 m tile implies; M_BM_Eyes: 2.01x the density its 0.02 m tile implies |
| ORRA-0928_CoastalCrab_Young | WARN | 21352 | 1 | 0.06 x 0.06 x 0.02 | WARN `texel_density`: M_BM_Eyes: 3.16x the density its 0.02 m tile implies |
| ORRA-0929_RiverFish_Young | PASS | 10712 | 1 | 0.13 x 0.04 x 0.04 |  |
| ORRA-0930_FrySchool | PASS | 62208 | 1 | 0.42 x 0.29 x 0.15 |  |
| ORRA-0931_SnailShells_Tiny | WARN | 39834 | 1 | 0.09 x 0.09 x 0.02 | WARN `texel_density`: M_BM_SnailShell: 3.79x the density its 0.04 m tile implies |
| ORRA-0932_Lizard_Hatchling | PASS | 28356 | 1 | 0.13 x 0.07 x 0.03 |  |
| ORRA-0933_Leveret | WARN | 43768 | 1 | 0.26 x 0.16 x 0.13 | WARN `texel_density`: M_BM_SkinLeveret: 0.29x the density its 0.4806 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 10.06% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat) |
| ORRA-0934_FoxCub_Sitting | WARN | 59176 | 1 | 0.36 x 0.26 x 0.39 | WARN `texel_density`: M_BM_SkinFoxCub: 0.289x the density its 1.1245 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 10.18% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat) |
| ORRA-0935_GoatKid | WARN | 46680 | 1 | 0.57 x 0.19 x 0.59 | WARN `texel_density`: M_BM_Eyes: 0.395x the density its 0.02 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 10.63% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat) |
| ORRA-0936_PackAnimal_Foal | WARN | 97322 | 1 | 1.07 x 0.34 x 1.12 | WARN `texel_density`: M_BM_SkinPackFoal: 0.287x the density its 3.0648 m tile implies; M_BM_Eyes: 0.274x the density its 0.02 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 19.88% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat) |
| ORRA-0937_Anemones_Young | WARN | 22736 | 1 | 0.12 x 0.09 x 0.05 | WARN `texel_density`: M_BM_Anemone: 6.38x the density its 0.1 m tile implies |
| ORRA-0938_Clams_Small | WARN | 23916 | 1 | 0.09 x 0.08 x 0.02 | WARN `texel_density`: M_BM_ClamShell: 2.68x the density its 0.1 m tile implies |
| ORRA-0939_NestInFork_Hatchlings | PASS | 91842 | 1 | 0.42 x 0.28 x 0.20 |  |
| ORRA-0940_Burrow_UnderStone | PASS | 40684 | 2 | 0.64 x 0.73 x 0.25 |  |
| ORRA-1421_Shorebird_Asleep | WARN | 40782 | 1 | 0.23 x 0.11 x 0.22 | WARN `normals`: 0 zero-length/non-finite, 1.10% of corners oppose their face |
| ORRA-1422_MarshBird_Stalking | WARN | 31152 | 1 | 0.99 x 0.23 x 1.08 | WARN `normals`: 0 zero-length/non-finite, 3.09% of corners oppose their face |
| ORRA-1423_Drake_Standing | PASS | 36988 | 1 | 0.57 x 0.22 x 0.44 |  |
| ORRA-1424_Songbird_Singing | PASS | 22067 | 1 | 0.18 x 0.40 x 0.16 |  |
| ORRA-1425_Moth_EyeSpots | WARN | 18820 | 1 | 0.10 x 0.18 x 0.03 | WARN `normals`: 0 zero-length/non-finite, 6.18% of corners oppose their face |
| ORRA-1426_TwilightButterfly_Basking | WARN | 14040 | 1 | 0.14 x 0.21 x 0.05 | WARN `normals`: 0 zero-length/non-finite, 3.03% of corners oppose their face |
| ORRA-1427_Dragonfly_OnStickTip | PASS | 15169 | 1 | 0.20 x 0.13 x 0.16 |  |
| ORRA-1428_CoastalCrab_ClawsUp | PASS | 32212 | 1 | 0.37 x 0.46 x 0.29 |  |
| ORRA-1429_RiverFish_Old | WARN | 18348 | 1 | 0.68 x 0.23 x 0.28 | WARN `texel_density`: M_BM_Eyes: 0.396x the density its 0.02 m tile implies |
| ORRA-1430_Shoal_TurningFish | PASS | 67528 | 1 | 1.67 x 1.58 x 0.63 |  |
| ORRA-1431_SnailShells_Large | WARN | 30548 | 1 | 0.23 x 0.20 x 0.07 | WARN `texel_density`: M_BM_SnailShell: 0.325x the density its 0.04 m tile implies |
| ORRA-1432_Lizard_Basking | WARN | 40132 | 1 | 0.64 x 0.25 x 0.14 | WARN `degenerate_triangles`: 1 of 40132 triangles have (near) zero area |
| ORRA-1433_Hare_Standing | WARN | 58104 | 1 | 0.39 x 0.30 x 0.77 | WARN `texel_density`: M_BM_SkinHareBig: 0.299x the density its 1.1989 m tile implies; M_BM_Eyes: 0.423x the density its 0.02 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 11.02% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat) |
| ORRA-1434_Fox_Resting | WARN | 78076 | 1 | 0.91 x 0.52 x 0.47 | WARN `texel_density`: M_BM_SkinFoxOld: 0.276x the density its 1.9939 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 12.30% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat) |
| ORRA-1435_Goat_Billy | WARN | 124088 | 1 | 1.43 x 0.58 x 1.56 | WARN `texel_density`: M_BM_SkinGoatBilly: 0.271x the density its 3.2963 m tile implies; M_BM_Eyes: 0.278x the density its 0.02 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 21.20% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat) |
| ORRA-1436_PackAnimal_Large | WARN | 126776 | 1 | 2.58 x 0.86 x 1.61 | WARN `texel_density`: M_BM_SkinPackOx: 0.275x the density its 5.0633 m tile implies; M_BM_Eyes: 0.189x the density its 0.02 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 19.26% of corners oppose their face (declared: undersides of the hair locks use the normal of the coat) |
| ORRA-1437_Anemone_Large | PASS | 27236 | 1 | 0.31 x 0.25 x 0.18 |  |
| ORRA-1438_Clam_LargeOld | WARN | 15976 | 1 | 0.20 x 0.19 x 0.10 | WARN `texel_density`: M_BM_ClamShell: 0.348x the density its 0.1 m tile implies |
| ORRA-1439_StickNest_Large | WARN | 53934 | 1 | 1.03 x 1.12 x 0.25 | WARN `texel_density`: M_BM_EggShell: 0.272x the density its 0.03 m tile implies |
| ORRA-1440_Burrow_TwoEntrances | PASS | 90451 | 3 | 3.47 x 2.60 x 1.13 |  |
| ORRA-0924_Fledgling_NoTwig | WARN | 24890 | 1 | 0.08 x 0.06 x 0.11 | WARN `normals`: 0 zero-length/non-finite, 6.18% of corners oppose their face |
| ORRA-1424_Songbird_Singing_NoBranch | PASS | 21876 | 1 | 0.12 x 0.06 x 0.16 |  |
| ORRA-0926_Butterfly_Fresh_NoTwig | WARN | 12612 | 1 | 0.05 x 0.02 x 0.07 | WARN `texel_density`: M_BM_Eyes: 3.3x the density its 0.02 m tile implies<br>WARN `normals`: 0 zero-length/non-finite, 2.02% of corners oppose their face |
| ORRA-1427_Dragonfly_Large_NoStick | PASS | 15112 | 1 | 0.12 x 0.13 x 0.03 |  |
| ORRA-0930_Fry_Single | PASS | 972 | 1 | 0.04 x 0.01 x 0.01 |  |
| ORRA-1430_ShoalFish_Single | PASS | 1468 | 1 | 0.17 x 0.04 x 0.07 |  |
| ORRA-1438_Clam_LargeHalf | WARN | 9176 | 1 | 0.11 x 0.19 x 0.06 | WARN `texel_density`: M_BM_ClamShell: 0.346x the density its 0.1 m tile implies |
| ORRA-0939_NestInFork_Empty | PASS | 29386 | 1 | 0.43 x 0.27 x 0.20 |  |
| ORRA-1439_StickNest_Large_Empty | PASS | 52861 | 1 | 1.15 x 1.13 x 0.25 |  |
| ORRA-1436_PackAnimal_Large_Saddle | WARN | 16448 | 3 | 2.11 x 0.80 x 1.14 | WARN `pivot`: origin is 0.731 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.1x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_Anemone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPlated`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClamShell`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DragonflyWing`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_EggShell`: BC, N, ORM at 512 px
- PASS `textures:M_BM_Eyes`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Horn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_InsectHusk`: BC, N, ORM at 512 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RushCord`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinButterflyFresh`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinButterflyLarge`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinCrabOld`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinCrabYoung`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinDragonflyLarge`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinDragonflyYoung`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinDrakeStanding`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinDuckling`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinFledgling`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinFoxCub`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinFoxOld`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinFry`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SkinGoatBilly`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinGoatKid`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinHareBig`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinHatchling`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SkinLeveret`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinLizardOld`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinLizardYoung`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinMarshBirdOld`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinMarshBirdYoung`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinMothLarge`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinMothSmall`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinPackFoal`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinPackOx`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinRiverFishOld`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinRiverFishYoung`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinShoalFish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinShoreChick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinShorebirdRoost`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinSongbirdSinging`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SnailShell`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
