# Validation: Batch_016

69 assets re-imported in Blender 5.2.6 LTS: **52 pass, 17 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0461_LimestoneMasonry | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0462_PlasterDamp | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0463_TimberPaintChipped | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0464_CopperSheetPatina | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0465_IronPanelRusted | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0466_GlazedWallTile | PASS | 12 | 1 | 1.00 x 0.04 x 1.00 |  |
| ORRA-0467_ClayRoofWave | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0468_SailclothRough | PASS | 12 | 1 | 0.50 x 0.04 x 0.50 |  |
| ORRA-0469_RopeMat | PASS | 12 | 1 | 0.25 x 0.04 x 0.25 |  |
| ORRA-0470_RiverSedimentDark | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0471_FarmSoilPacked | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0472_CobbleWet | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0473_DryStonePath | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0474_TimberPlanksOld | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0475_ShingleBeach | PASS | 12 | 1 | 2.00 x 0.04 x 2.00 |  |
| ORRA-0476_CliffThinBeds | PASS | 12 | 1 | 3.00 x 0.04 x 3.00 |  |
| ORRA-0477_DecalMoss | PASS | 2 | 0 | 1.00 x 1.00 x 0.00 |  |
| ORRA-0478_DecalDampStreaks | PASS | 2 | 0 | 1.00 x 0.00 x 1.00 |  |
| ORRA-0479_DecalDirtBoots | PASS | 2 | 0 | 1.00 x 1.00 x 0.00 |  |
| ORRA-0480_DecalPlasterCracks | PASS | 2 | 0 | 1.00 x 0.00 x 1.00 |  |
| ORRA-0481_WelcomeSign | PASS | 36940 | 4 | 3.31 x 0.91 x 2.33 |  |
| ORRA-0482_CooperativeSignboard | WARN | 16904 | 1 | 3.12 x 0.16 x 0.63 | WARN `degenerate_triangles`: 6 of 16904 triangles have (near) zero area |
| ORRA-0483_MarketDirectionSign | PASS | 10356 | 3 | 1.35 x 0.36 x 2.88 |  |
| ORRA-0484_RiverCrossingMarker | PASS | 12366 | 2 | 1.52 x 0.89 x 1.87 |  |
| ORRA-0485_FarmRouteMarker | WARN | 9388 | 2 | 1.04 x 0.74 x 2.01 | WARN `texel_density`: M_BM_RopeFibre: 3.14x the density its 0.125 m tile implies |
| ORRA-0486_MountainTrailMarker | WARN | 23712 | 4 | 1.36 x 1.05 x 2.02 | WARN `texel_density`: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies |
| ORRA-0487_LaneNumberSign | PASS | 4192 | 1 | 0.35 x 0.05 x 0.27 |  |
| ORRA-0488_TownMapBoard | PASS | 13172 | 4 | 1.82 x 1.26 x 2.42 |  |
| ORRA-0489_BerthNumberPlate | PASS | 2860 | 2 | 0.40 x 0.06 x 0.54 |  |
| ORRA-0490_FerryTimetableBoard | WARN | 24472 | 4 | 2.36 x 0.48 x 2.87 | WARN `texel_density`: M_BM_RopeFibre: 2.24x the density its 0.125 m tile implies; M_BM_SignField: 4.87x the density its 1.0 m tile implies |
| ORRA-0491_ClinicHoursSign | PASS | 9400 | 2 | 0.56 x 0.10 x 1.02 |  |
| ORRA-0492_SchoolEntranceSign | PASS | 18692 | 4 | 2.16 x 0.33 x 2.38 |  |
| ORRA-0493_LibrarySign | WARN | 11424 | 3 | 0.06 x 1.04 x 0.84 | WARN `uv_area`: 88 of 11424 triangles (0.77%) have no UV area |
| ORRA-0494_CraftsEmblem | WARN | 5920 | 2 | 0.91 x 0.16 x 1.08 | WARN `texel_density`: M_BM_CastIron: 0.5x the density its 1.0 m tile implies |
| ORRA-0495_WaterSourceMarker | PASS | 5836 | 3 | 0.40 x 0.40 x 1.36 |  |
| ORRA-0496_VergeMarker | PASS | 3612 | 2 | 1.34 x 0.37 x 0.87 |  |
| ORRA-0497_ClosedGateSign | PASS | 9448 | 1 | 0.86 x 0.04 x 0.74 |  |
| ORRA-0498_PlotMarker | WARN | 3882 | 2 | 0.71 x 0.48 x 1.35 | WARN `texel_density`: M_BM_RopeFibre: 4.01x the density its 0.125 m tile implies |
| ORRA-0499_MeridianTrailSign | WARN | 8176 | 5 | 0.94 x 0.94 x 2.40 | WARN `texel_density`: M_BM_SignField: 2.97x the density its 1.0 m tile implies |
| ORRA-0500_CivicFlag | WARN | 11208 | 5 | 2.84 x 1.48 x 7.45 | WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies |
| ORRA-0481_WelcomeSign_Blank | PASS | 31444 | 4 | 3.30 x 0.91 x 2.33 |  |
| ORRA-0482_CooperativeSignboard_Blank | WARN | 11464 | 1 | 3.12 x 0.16 x 0.63 | WARN `degenerate_triangles`: 6 of 11464 triangles have (near) zero area |
| ORRA-0483_MarketDirectionSign_Blank | PASS | 6636 | 3 | 1.35 x 0.37 x 2.88 |  |
| ORRA-0484_RiverCrossingMarker_Blank | PASS | 8330 | 2 | 1.58 x 0.83 x 1.87 |  |
| ORRA-0485_FarmRouteMarker_Blank | WARN | 7684 | 2 | 0.99 x 0.85 x 2.01 | WARN `texel_density`: M_BM_RopeFibre: 3.14x the density its 0.125 m tile implies |
| ORRA-0486_MountainTrailMarker_Blank | WARN | 22588 | 4 | 1.34 x 1.00 x 2.02 | WARN `texel_density`: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies |
| ORRA-0487_LaneNumberSign_Blank | PASS | 3352 | 1 | 0.35 x 0.05 x 0.27 |  |
| ORRA-0489_BerthNumberPlate_Blank | PASS | 2676 | 2 | 0.40 x 0.06 x 0.54 |  |
| ORRA-0491_ClinicHoursSign_Blank | PASS | 6932 | 2 | 0.56 x 0.10 x 1.02 |  |
| ORRA-0492_SchoolEntranceSign_Blank | PASS | 14860 | 4 | 2.16 x 0.32 x 2.38 |  |
| ORRA-0493_LibrarySign_Blank | WARN | 7248 | 3 | 0.06 x 1.04 x 0.84 | WARN `uv_area`: 88 of 7248 triangles (1.21%) have no UV area |
| ORRA-0497_ClosedGateSign_Blank | PASS | 5664 | 1 | 0.86 x 0.04 x 0.74 |  |
| ORRA-0498_PlotMarker_Blank | WARN | 3422 | 2 | 0.72 x 0.51 x 1.35 | WARN `texel_density`: M_BM_RopeFibre: 4.01x the density its 0.125 m tile implies |
| ORRA-0499_MeridianTrailSign_Blank | WARN | 4896 | 5 | 0.94 x 0.94 x 2.40 | WARN `texel_density`: M_BM_SignField: 2.97x the density its 1.0 m tile implies |
| ORRA-0491_ClinicHoursSign_Closed | PASS | 9940 | 2 | 0.56 x 0.10 x 1.02 |  |
| ORRA-0488_TownMapBoard_Empty | PASS | 13160 | 4 | 1.82 x 1.26 x 2.42 |  |
| ORRA-0488_TownMapBoard_MapSheet | WARN | 12 | 0 | 1.11 x 0.58 x 0.46 | WARN `pivot`: origin is 0.794 m outside the bounds |
| ORRA-0500_CivicFlag_Pole | WARN | 7808 | 5 | 1.48 x 1.48 x 7.45 | WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies |
| ORRA-0500_CivicFlag_Cloth | PASS | 2920 | 0 | 2.10 x 0.00 x 1.40 |  |
| ORRA-0487_LaneNumberSign_Tile0 | PASS | 904 | 1 | 0.09 x 0.02 x 0.15 |  |
| ORRA-0487_LaneNumberSign_Tile1 | PASS | 708 | 1 | 0.09 x 0.02 x 0.15 |  |
| ORRA-0487_LaneNumberSign_Tile2 | PASS | 804 | 1 | 0.09 x 0.02 x 0.15 |  |
| ORRA-0487_LaneNumberSign_Tile3 | PASS | 932 | 1 | 0.09 x 0.02 x 0.15 |  |
| ORRA-0487_LaneNumberSign_Tile4 | PASS | 800 | 1 | 0.09 x 0.02 x 0.15 |  |
| ORRA-0487_LaneNumberSign_Tile5 | PASS | 944 | 1 | 0.09 x 0.02 x 0.15 |  |
| ORRA-0487_LaneNumberSign_Tile6 | PASS | 936 | 1 | 0.09 x 0.02 x 0.15 |  |
| ORRA-0487_LaneNumberSign_Tile7 | PASS | 708 | 1 | 0.09 x 0.02 x 0.15 |  |
| ORRA-0487_LaneNumberSign_Tile8 | PASS | 1188 | 1 | 0.09 x 0.02 x 0.15 |  |
| ORRA-0487_LaneNumberSign_Tile9 | PASS | 936 | 1 | 0.09 x 0.02 x 0.15 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CivicFlag`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofWave`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_CliffThinBeds`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_CobbleWet`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_CopperSheetPatina`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_DecalDampStreaks`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DecalDirtBoots`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DecalMoss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DecalPlasterCracks`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DryStonePath`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FarmSoilPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedWallTile`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPanelRusted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MapSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PlasterDamp`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RiverSedimentDark`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeMat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailclothRough`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ShingleBeach`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SignField`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SignPaintBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SignPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberPaintChipped`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberPlanksOld`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
