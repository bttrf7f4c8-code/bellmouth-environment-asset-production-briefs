# Validation: Batch_041

44 assets re-imported in Blender 5.2.6 LTS: **39 pass, 5 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0941_ReliefPlaque_LeftHalf | PASS | 55108 | 2 | 1.50 x 1.12 x 0.45 |  |
| ORRA-0942_SkyMosaic_Stump | PASS | 43992 | 4 | 2.27 x 1.51 x 1.22 |  |
| ORRA-0943_MeridianPillar_Head | PASS | 27344 | 1 | 1.91 x 1.27 x 0.78 |  |
| ORRA-0944_ObservationShelter_SlitWall | WARN | 47462 | 11 | 2.30 x 4.13 x 2.61 | WARN `pivot`: origin is 0.031 m outside the bounds |
| ORRA-0945_HouseShell_Gable | PASS | 136708 | 12 | 3.62 x 4.27 x 4.93 |  |
| ORRA-0946_RubbleKit_SmallHeap | PASS | 16140 | 2 | 1.76 x 1.49 x 0.52 |  |
| ORRA-0947_BrokenArch_FallenRing | PASS | 10388 | 1 | 3.01 x 2.28 x 1.40 |  |
| ORRA-0948_SolarCollector_Loose | PASS | 12368 | 2 | 2.31 x 2.60 x 1.64 |  |
| ORRA-0949_InstrumentCasing_TubeInGrass | PASS | 7980 | 1 | 1.86 x 1.49 x 0.65 |  |
| ORRA-0950_UndergroundEntrance_Crawl | PASS | 51670 | 8 | 3.05 x 2.74 x 2.22 |  |
| ORRA-0951_FallenStatue_Head | PASS | 53608 | 2 | 1.25 x 1.07 x 0.47 |  |
| ORRA-0952_SurveyMarker_GroundMark | PASS | 38036 | 2 | 1.13 x 0.86 x 0.48 |  |
| ORRA-0953_ObservatoryDome_Segment | PASS | 6448 | 3 | 3.07 x 2.83 x 0.62 |  |
| ORRA-0954_SignalTower_BaseStump | PASS | 139302 | 11 | 4.37 x 4.32 x 3.74 |  |
| ORRA-0955_SealedDoor_Narrow | PASS | 43272 | 8 | 2.38 x 1.11 x 2.36 |  |
| ORRA-0956_GlyphPanel_Corner | PASS | 52220 | 2 | 1.39 x 1.13 x 0.86 |  |
| ORRA-0957_RelicFragments_HalfBowl | PASS | 5792 | 1 | 0.59 x 0.53 x 0.32 |  |
| ORRA-0958_MemorialStair_Foot | PASS | 51714 | 5 | 3.20 x 2.15 x 1.00 |  |
| ORRA-0959_ResearchAnnex_InstrumentHut | PASS | 146620 | 3 | 3.73 x 3.30 x 3.40 |  |
| ORRA-0960_BuriedFoundation_Corner | PASS | 16528 | 4 | 3.00 x 2.50 x 1.00 |  |
| ORRA-1441_ReliefFrieze_4m | PASS | 171238 | 4 | 4.14 x 0.98 x 1.55 |  |
| ORRA-1442_SkyMosaic_Long | PASS | 48160 | 1 | 5.16 x 0.11 x 2.16 |  |
| ORRA-1443_MeridianPillar_Pair | WARN | 149440 | 8 | 5.57 x 2.52 x 3.53 | WARN `degenerate_triangles`: 1 of 149440 triangles have (near) zero area |
| ORRA-1444_ObservationShelter_Court | PASS | 265324 | 23 | 7.45 x 8.70 x 2.86 |  |
| ORRA-1445_HouseShell_Longhouse | PASS | 492538 | 36 | 14.05 x 6.90 x 4.04 |  |
| ORRA-1446_RubbleKit_FallenWall | PASS | 82600 | 7 | 6.78 x 4.67 x 1.44 |  |
| ORRA-1447_BrokenArch_Arcade | PASS | 177978 | 23 | 11.43 x 2.55 x 5.03 |  |
| ORRA-1448_SolarCollector_Field | PASS | 124846 | 8 | 8.98 x 5.64 x 2.14 |  |
| ORRA-1449_InstrumentCasing_GreatTube | PASS | 48396 | 6 | 3.27 x 3.04 x 3.51 |  |
| ORRA-1450_UndergroundEntrance_TripleGate | PASS | 363676 | 22 | 12.27 x 6.44 x 4.92 |  |
| ORRA-1451_FallenStatue_Colossus | PASS | 119498 | 5 | 6.58 x 2.39 x 1.32 |  |
| ORRA-1452_SurveyMarker_Beacon | WARN | 68564 | 7 | 3.31 x 3.44 x 5.11 | WARN `degenerate_triangles`: 4 of 68564 triangles have (near) zero area |
| ORRA-1453_ObservatoryDome_Great | PASS | 395560 | 53 | 10.19 x 10.51 x 6.90 |  |
| ORRA-1454_SignalTower_LongCabin | PASS | 644406 | 28 | 13.50 x 5.73 x 6.79 |  |
| ORRA-1455_SealedArchiveDoor_FourLeaves | PASS | 146460 | 7 | 5.79 x 1.47 x 4.34 |  |
| ORRA-1456_GlyphPanel_ThreeSlabs | PASS | 290178 | 6 | 5.23 x 1.50 x 1.98 |  |
| ORRA-1457_RelicFragments_StoreRow | WARN | 60170 | 11 | 5.50 x 3.10 x 1.11 | WARN `texel_density`: M_BM_PaintedRelicWare: 0.456x the density its 0.9 m tile implies; M_BM_Terracotta: 0.488x the density its 0.5 m tile implies |
| ORRA-1458_MemorialStair_Wide | PASS | 305228 | 22 | 7.63 x 6.34 x 2.24 |  |
| ORRA-1459_ResearchAnnex_Portico | PASS | 675236 | 22 | 15.03 x 9.16 x 4.55 |  |
| ORRA-1460_BuriedFoundation_Excavation | WARN | 156840 | 22 | 11.00 x 8.00 x 1.68 | WARN `texel_density`: M_BM_RopeFibre: 3.4x the density its 0.125 m tile implies<br>WARN `duplicate_faces`: 336 triangles duplicate another one in the same place |
| ORRA-0946_RubbleKit_CornicePiece | PASS | 42628 | 1 | 1.61 x 1.09 x 0.65 |  |
| ORRA-0946_RubbleKit_DressedCorner | PASS | 25348 | 1 | 1.09 x 1.05 x 0.56 |  |
| ORRA-0954_SignalPost_Lattice | PASS | 33236 | 3 | 2.00 x 1.34 x 5.81 |  |
| ORRA-1446_RubbleKit_WallCore_2m | PASS | 111820 | 3 | 2.88 x 1.82 x 2.04 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_OldLimestone`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedRelicWare`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SignPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkyMosaic`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SkyMosaicLong`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
