# Validation: Batch_067

63 assets re-imported in Blender 5.2.6 LTS: **52 pass, 11 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1941_ReliefPlaque_HoneycombedBoulder | PASS | 166534 | 2 | 3.59 x 3.16 x 1.76 |  |
| ORRA-1942_SkyMosaic_CurvedNiche | PASS | 150972 | 7 | 4.76 x 4.30 x 3.24 |  |
| ORRA-1943_MeridianPillar_WindScoured | PASS | 102124 | 3 | 3.96 x 3.25 x 3.47 |  |
| ORRA-1944_ObservationShelter_DuneHalf | PASS | 155420 | 26 | 8.50 x 7.70 x 3.34 |  |
| ORRA-1945_HouseShell_CliffEdge | PASS | 241924 | 14 | 7.70 x 6.74 x 6.08 |  |
| ORRA-1946_RubbleKit_TideRolled | PASS | 47520 | 1 | 4.81 x 2.63 x 0.88 |  |
| ORRA-1946_RubbleKit_UndercutStump | PASS | 40240 | 3 | 3.19 x 2.46 x 1.63 |  |
| ORRA-1947_BrokenArch_TideGate | PASS | 121260 | 11 | 6.99 x 3.53 x 4.02 |  |
| ORRA-1948_SolarCollector_SaltEaten | PASS | 32600 | 3 | 5.47 x 4.58 x 2.12 |  |
| ORRA-1949_InstrumentCasing_GreenBinnacle | PASS | 23328 | 5 | 1.99 x 2.15 x 2.04 |  |
| ORRA-1950_UndergroundEntrance_SeaSteps | PASS | 152826 | 17 | 6.86 x 4.89 x 3.50 |  |
| ORRA-1951_FallenStatue_ShingleBed | PASS | 75588 | 2 | 4.58 x 3.08 x 1.21 |  |
| ORRA-1952_SurveyMarker_SeaPost | PASS | 105178 | 2 | 2.72 x 2.75 x 2.52 |  |
| ORRA-1953_ObservatoryDome_SkeletonOnPoint | PASS | 131312 | 30 | 7.03 x 6.95 x 3.93 |  |
| ORRA-1954_SignalTower_BareFrame | PASS | 73652 | 10 | 4.94 x 4.30 x 6.85 |  |
| ORRA-1955_SealedArchiveDoor_RoundHatch | PASS | 108996 | 5 | 5.83 x 3.60 x 3.08 |  |
| ORRA-1956_GlyphPanel_SplitStele | PASS | 130572 | 3 | 3.47 x 2.42 x 2.18 |  |
| ORRA-1957_RelicFragments_BeachSherds | PASS | 24312 | 1 | 1.79 x 1.39 x 0.47 |  |
| ORRA-1958_MemorialStair_ToTheSea | PASS | 226148 | 10 | 5.13 x 5.77 x 2.07 |  |
| ORRA-1959_ResearchAnnex_SaltShell | PASS | 180932 | 11 | 8.30 x 5.98 x 4.31 |  |
| ORRA-1960_BuriedFoundation_CliffSection | PASS | 133040 | 3 | 5.54 x 4.26 x 2.44 |  |
| ORRA-2441_ReliefPlaque_IvyWall | PASS | 151672 | 3 | 4.01 x 2.74 x 2.29 |  |
| ORRA-2442_SkyMosaic_RootSplit | PASS | 98091 | 2 | 4.53 x 4.27 x 0.82 |  |
| ORRA-2443_MeridianPillar_RootClasp | WARN | 80188 | 4 | 3.44 x 3.08 x 5.14 | WARN `texel_density`: M_BM_Moss: 2.07x the density its 1.0 m tile implies |
| ORRA-2444_ObservationShelter_MossDome | PASS | 356603 | 29 | 6.71 x 5.72 x 3.99 |  |
| ORRA-2445_HouseShell_TreeInside | WARN | 353064 | 14 | 7.82 x 6.08 x 6.73 | WARN `texel_density`: M_BM_Moss: 2.05x the density its 1.0 m tile implies |
| ORRA-2446_RubbleKit_MossMound | PASS | 56828 | 1 | 4.03 x 3.31 x 2.61 |  |
| ORRA-2446_RubbleKit_RootedStump | WARN | 44584 | 3 | 3.23 x 2.37 x 1.57 | WARN `texel_density`: M_BM_Moss: 2.03x the density its 1.0 m tile implies |
| ORRA-2447_BrokenArch_IvyGate | PASS | 188868 | 9 | 5.57 x 3.20 x 4.19 |  |
| ORRA-2448_SolarCollector_BrambleFrame | PASS | 102177 | 2 | 5.08 x 4.15 x 2.41 |  |
| ORRA-2449_InstrumentCasing_FernNest | PASS | 61786 | 4 | 3.03 x 3.53 x 2.68 |  |
| ORRA-2450_UndergroundEntrance_HillPortal | PASS | 261347 | 20 | 7.80 x 6.65 x 3.69 |  |
| ORRA-2451_FallenStatue_OpenHand | PASS | 60787 | 1 | 4.06 x 2.93 x 0.75 |  |
| ORRA-2452_SurveyMarker_MossCone | PASS | 101215 | 2 | 3.23 x 3.55 x 1.83 |  |
| ORRA-2453_ObservatoryDome_TreeThroughRibs | PASS | 371753 | 29 | 8.03 x 7.59 x 6.53 |  |
| ORRA-2454_SignalTower_IvyTower | PASS | 424150 | 11 | 5.89 x 7.04 x 7.51 |  |
| ORRA-2455_SealedArchiveDoor_RootBound | PASS | 241495 | 10 | 6.00 x 4.84 x 5.45 |  |
| ORRA-2456_GlyphPanel_MossLetters | WARN | 161197 | 1 | 3.42 x 2.92 x 0.62 | WARN `degenerate_triangles`: 2 of 161197 triangles have (near) zero area |
| ORRA-2457_RelicFragments_RootPot | PASS | 31358 | 1 | 1.59 x 1.55 x 1.51 |  |
| ORRA-2458_MemorialStair_RootHeaved | WARN | 265669 | 10 | 6.93 x 5.35 x 6.22 | WARN `degenerate_triangles`: 1 of 265669 triangles have (near) zero area |
| ORRA-2459_ResearchAnnex_GlasshouseWing | PASS | 268255 | 11 | 6.87 x 4.79 x 4.39 |  |
| ORRA-2460_BuriedFoundation_ForestFloor | PASS | 179548 | 12 | 8.36 x 6.33 x 6.08 |  |
| ORRA-2941_ReliefPlaque_PinnedPieces | WARN | 81274 | 7 | 2.08 x 1.78 x 1.87 | WARN `texel_density`: M_BM_RopeFibre: 2.54x the density its 0.125 m tile implies |
| ORRA-2942_SkyMosaic_LiftedPanels | WARN | 119112 | 8 | 4.18 x 2.38 x 3.03 | WARN `texel_density`: M_BM_LimePlaster_OldRepair: 2.04x the density its 4.0 m tile implies |
| ORRA-2943_MeridianPillar_BandedUpright | PASS | 86136 | 17 | 2.98 x 2.98 x 3.28 |  |
| ORRA-2944_ObservationShelter_TimberCap | PASS | 201248 | 23 | 5.91 x 5.91 x 4.14 |  |
| ORRA-2945_HouseShell_ShoredWalls | PASS | 247228 | 19 | 9.94 x 8.18 x 4.15 |  |
| ORRA-2946_RubbleKit_SortedStacks | PASS | 76864 | 5 | 3.98 x 2.38 x 0.99 |  |
| ORRA-2946_RubbleKit_ConsolidatedStump | PASS | 20216 | 3 | 2.78 x 1.32 x 1.65 |  |
| ORRA-2947_BrokenArch_CentredRing | PASS | 120336 | 16 | 8.02 x 4.93 x 4.63 |  |
| ORRA-2948_SolarCollector_RestoredBay | PASS | 51750 | 6 | 4.18 x 2.68 x 3.15 |  |
| ORRA-2949_InstrumentCasing_UnderGlass | PASS | 54260 | 9 | 3.55 x 3.48 x 3.65 |  |
| ORRA-2950_UndergroundEntrance_GatedPortal | PASS | 231436 | 18 | 6.57 x 7.56 x 3.67 |  |
| ORRA-2951_FallenStatue_Armature | WARN | 102128 | 9 | 2.98 x 2.78 x 2.52 | WARN `texel_density`: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies |
| ORRA-2952_SurveyMarker_RailedPoint | PASS | 56312 | 12 | 3.53 x 3.45 x 3.16 |  |
| ORRA-2953_ObservatoryDome_CanvasCover | WARN | 340444 | 32 | 9.65 x 9.45 x 5.13 | WARN `texel_density`: M_BM_RopeFibre: 2.25x the density its 0.125 m tile implies |
| ORRA-2954_SignalTower_Scaffolded | WARN | 344212 | 22 | 9.72 x 8.57 x 8.05 | WARN `texel_density`: M_BM_RopeFibre: 2.96x the density its 0.125 m tile implies |
| ORRA-2955_SealedArchiveDoor_NewSeals | PASS | 72316 | 7 | 3.08 x 1.81 x 2.99 |  |
| ORRA-2956_GlyphPanel_TableBed | PASS | 77008 | 3 | 2.38 x 1.98 x 2.13 |  |
| ORRA-2957_RelicFragments_MendedJar | PASS | 39752 | 3 | 1.04 x 0.66 x 0.58 |  |
| ORRA-2958_MemorialStair_TimberOverlay | PASS | 151530 | 8 | 3.81 x 4.19 x 2.11 |  |
| ORRA-2959_ResearchAnnex_BoardedAndBraced | PASS | 380578 | 6 | 10.29 x 7.46 x 4.53 |  |
| ORRA-2960_BuriedFoundation_CoveredTrench | WARN | 96522 | 13 | 7.43 x 6.03 x 3.56 | WARN `texel_density`: M_BM_RopeFibre: 2.71x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CopperPipe_SheetBrown`: BC, N, ORM at 512 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborWeed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_OldRepair`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OldLimestone`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_OldLimestone_Renewed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedRelicWare`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedRed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas_Tarred`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SandDry`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SignPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkyMosaic`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
