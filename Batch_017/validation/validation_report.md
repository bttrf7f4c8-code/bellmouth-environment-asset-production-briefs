# Validation: Batch_017

53 assets re-imported in Blender 5.2.6 LTS: **43 pass, 10 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.
- `T_BM_ClamShell_BC.png`, `T_BM_ClamShell_N.png`, `T_BM_ClamShell_ORM.png`: invalid values in a few pixels at the hinge had left black pixels in BC and N and turned the occlusion channel of the whole picture black, so that shells came out far too dark; repaired, and the hinge edge now meets the rim edge.
- `T_BM_Anemone_BC.png`: feeler tips that run over the edge of the picture ended in a hard dark spot; the upper and lower edge now meet.
- `T_BM_DragonflyWing_BC.png`, `T_BM_DragonflyWing_N.png`, `T_BM_DragonflyWing_ORM.png`: wing tips and hinges that run over the edge of the picture; the upper and lower edge of both wings now meet.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0421_Shorebird | PASS | 32924 | 1 | 0.25 x 0.09 x 0.12 |  |
| ORRA-0422_MarshBird | PASS | 27474 | 1 | 0.62 x 0.17 x 0.87 |  |
| ORRA-0423_RiverDuck | PASS | 33652 | 1 | 0.49 x 0.20 x 0.27 |  |
| ORRA-0424_Songbird | PASS | 19848 | 1 | 0.12 x 0.30 x 0.12 |  |
| ORRA-0425_Moth | WARN | 13674 | 1 | 0.06 x 0.09 x 0.02 | WARN `texel_density`: M_BM_Eyes: 2.95x the density its 0.02 m tile implies |
| ORRA-0426_TwilightButterfly | WARN | 11860 | 1 | 0.08 x 0.12 x 0.06 | WARN `texel_density`: M_BM_Eyes: 2.44x the density its 0.02 m tile implies |
| ORRA-0427_Dragonfly | PASS | 10000 | 1 | 0.25 x 0.09 x 0.03 |  |
| ORRA-0428_CoastalCrab | WARN | 23792 | 1 | 0.19 x 0.22 x 0.06 | WARN `degenerate_triangles`: 6 of 23792 triangles have (near) zero area |
| ORRA-0429_RiverFish | PASS | 15796 | 1 | 0.37 x 0.10 x 0.15 |  |
| ORRA-0430_SmallFishSchool | PASS | 32552 | 1 | 1.14 x 0.64 x 0.31 |  |
| ORRA-0431_SnailShells | PASS | 20800 | 1 | 0.12 x 0.08 x 0.03 |  |
| ORRA-0432_Lizard | PASS | 28300 | 1 | 0.38 x 0.14 x 0.05 |  |
| ORRA-0433_Hare | WARN | 44396 | 1 | 0.47 x 0.22 x 0.49 | WARN `texel_density`: M_BM_Eyes: 0.453x the density its 0.02 m tile implies |
| ORRA-0434_SmallFox | WARN | 63120 | 1 | 0.99 x 0.23 x 0.54 | WARN `texel_density`: M_BM_SkinFox: 0.292x the density its 1.3293 m tile implies |
| ORRA-0435_GrazingGoat | WARN | 97980 | 1 | 1.25 x 0.40 x 0.81 | WARN `texel_density`: M_BM_SkinGoat: 0.277x the density its 1.9427 m tile implies; M_BM_Eyes: 0.334x the density its 0.02 m tile implies |
| ORRA-0436_PackAnimal | WARN | 106292 | 1 | 2.18 x 0.64 x 1.57 | WARN `texel_density`: M_BM_SkinPackBeast: 0.282x the density its 3.6696 m tile implies; M_BM_Eyes: 0.214x the density its 0.02 m tile implies |
| ORRA-0437_TidepoolAnemone | PASS | 18060 | 1 | 0.20 x 0.17 x 0.07 |  |
| ORRA-0438_ClamPair | PASS | 3996 | 1 | 0.06 x 0.08 x 0.06 |  |
| ORRA-0439_BirdNest | PASS | 23786 | 1 | 0.28 x 0.29 x 0.10 |  |
| ORRA-0440_BurrowEntrance | PASS | 61404 | 2 | 1.26 x 1.74 x 0.62 |  |
| ORRA-0441_ReliefPlaque | PASS | 67116 | 1 | 1.12 x 0.10 x 0.82 |  |
| ORRA-0442_SkyMosaic | PASS | 30292 | 1 | 2.72 x 0.11 x 1.92 |  |
| ORRA-0443_MeridianPillar | PASS | 75922 | 4 | 3.17 x 2.01 x 1.88 |  |
| ORRA-0449_InstrumentCasing | PASS | 12122 | 4 | 1.20 x 0.87 x 1.88 |  |
| ORRA-0451_FallenStatue | PASS | 33870 | 2 | 2.21 x 1.26 x 0.67 |  |
| ORRA-0452_SurveyMarker | PASS | 34444 | 1 | 0.64 x 0.69 x 0.85 |  |
| ORRA-0455_SealedArchiveDoor | PASS | 53110 | 5 | 2.93 x 0.93 x 2.96 |  |
| ORRA-0456_GlyphPanel | PASS | 123278 | 2 | 1.58 x 0.80 x 1.70 |  |
| ORRA-0457_RelicFragments | PASS | 10968 | 1 | 1.01 x 0.94 x 0.47 |  |
| ORRA-0458_MemorialStair | PASS | 176116 | 8 | 3.98 x 3.27 x 1.71 |  |
| ORRA-0444_ObservationShelter | PASS | 198386 | 28 | 4.74 x 5.13 x 3.83 |  |
| ORRA-0448_SolarCollector | PASS | 34836 | 3 | 4.60 x 4.17 x 2.18 |  |
| ORRA-0450_UndergroundEntrance | PASS | 162400 | 11 | 6.22 x 4.84 x 4.05 |  |
| ORRA-0453_ObservatoryDome | PASS | 291210 | 39 | 8.00 x 6.71 x 5.60 |  |
| ORRA-0454_SignalTower | WARN | 405302 | 32 | 5.40 x 8.86 x 7.67 | WARN `duplicate_faces`: 18 triangles duplicate another one in the same place |
| ORRA-0459_ResearchAnnex | PASS | 434524 | 9 | 9.30 x 5.92 x 6.07 |  |
| ORRA-0445_HouseShell | PASS | 340054 | 22 | 8.83 x 6.54 x 5.03 |  |
| ORRA-0446_RubbleKit_Heap | PASS | 41106 | 3 | 3.35 x 2.60 x 1.22 |  |
| ORRA-0447_BrokenArch | PASS | 71712 | 9 | 6.05 x 2.30 x 4.79 |  |
| ORRA-0460_BuriedFoundation | PASS | 50244 | 6 | 6.80 x 5.20 x 1.26 |  |
| ORRA-0436_PackAnimal_Saddle | WARN | 16448 | 3 | 1.59 x 0.68 x 0.97 | WARN `pivot`: origin is 0.656 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.39x the density its 0.125 m tile implies |
| ORRA-0424_Songbird_NoTwig | PASS | 19760 | 1 | 0.12 x 0.05 x 0.12 |  |
| ORRA-0426_TwilightButterfly_Closed | WARN | 11860 | 1 | 0.08 x 0.03 x 0.09 | WARN `texel_density`: M_BM_Eyes: 2.44x the density its 0.02 m tile implies |
| ORRA-0427_Dragonfly_NoReed | PASS | 9616 | 1 | 0.08 x 0.09 x 0.02 |  |
| ORRA-0430_SmallFish_Single | PASS | 1252 | 1 | 0.08 x 0.01 x 0.03 |  |
| ORRA-0438_ClamHalf | PASS | 1968 | 1 | 0.04 x 0.08 x 0.02 |  |
| ORRA-0439_BirdNest_Empty | PASS | 22070 | 1 | 0.29 x 0.28 x 0.11 |  |
| ORRA-0441_ReliefPlaque_Blank | PASS | 62564 | 1 | 1.12 x 0.10 x 0.82 |  |
| ORRA-0451_FallenStatue_Plinth | PASS | 39904 | 3 | 1.59 x 1.57 x 1.50 |  |
| ORRA-0446_RubbleKit_WallStump | PASS | 11508 | 3 | 2.62 x 1.31 x 1.44 |  |
| ORRA-0446_RubbleKit_CornerStump | PASS | 20638 | 4 | 2.23 x 2.50 x 1.72 |  |
| ORRA-0446_RubbleKit_Scatter | PASS | 7190 | 0 | 2.86 x 2.01 x 0.29 |  |
| ORRA-0446_RubbleKit_SlopeAgainstWall | PASS | 34170 | 1 | 3.46 x 1.56 x 1.43 |  |

## Batch-level

- PASS `textures:M_BM_Anemone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPlated`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClamShell`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DragonflyWing`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_EggShell`: BC, N, ORM at 512 px
- PASS `textures:M_BM_Eyes`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Horn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_OldLimestone`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedRelicWare`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RushCord`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SignPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinButterfly`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinCrab`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinDragonfly`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinFox`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinGoat`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinHare`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinLizard`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinMarshBird`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinMoth`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinPackBeast`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkinRiverDuck`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinRiverFish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinShorebird`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinSmallFish`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SkinSongbird`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkyMosaic`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SnailShell`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
