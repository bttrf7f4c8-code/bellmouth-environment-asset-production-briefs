# Validation: Batch_088

43 assets re-imported in Blender 5.2.6 LTS: **26 pass, 17 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0216_GardenLoggia_GlazedBay | PASS | 51798 | 13 | 2.89 x 3.14 x 5.56 |  |
| ORRA-0216_GardenLoggia_DoorBay | PASS | 44540 | 14 | 2.82 x 3.14 x 5.56 |  |
| ORRA-0216_GardenLoggia_DoorLeaf | PASS | 6128 | 1 | 0.92 x 0.18 x 2.33 |  |
| ORRA-0216_GardenLoggia_StartFrame | PASS | 16688 | 2 | 0.37 x 3.13 x 5.54 |  |
| ORRA-0216_GardenLoggia_EndColumn | PASS | 17468 | 5 | 0.49 x 3.13 x 5.54 |  |
| ORRA-0216_GardenLoggia_Steps | PASS | 5880 | 1 | 1.90 x 1.03 x 0.56 |  |
| ORRA-0216_GardenRoom_ClayBay4m8 | WARN | 96984 | 6 | 4.86 x 4.02 x 7.32 | WARN `pivot`: origin is 2.521 m outside the bounds |
| ORRA-0216_GardenRoom_EndWall | WARN | 46070 | 1 | 0.41 x 3.84 x 7.33 | WARN `pivot`: origin is 2.588 m outside the bounds |
| ORRA-0216_GardenRoom_StartWall | WARN | 46474 | 1 | 0.41 x 3.85 x 7.33 | WARN `pivot`: origin is 2.587 m outside the bounds |
| ORRA-0008_GardenHouse_StoneClayHip | PASS | 174924 | 23 | 13.59 x 8.99 x 10.37 |  |
| ORRA-0038_ShutterRow_FourLouvred | PASS | 34296 | 1 | 9.76 x 0.18 x 2.79 |  |
| ORRA-0239_LeanToPorch_ClayBraced | PASS | 76632 | 5 | 8.71 x 3.01 x 4.01 |  |
| ORRA-0277_PorchWashLine_FiveCloths | WARN | 20140 | 0 | 5.65 x 0.27 x 1.69 | WARN `texel_density`: M_BM_RopeFibre: 3.4x the density its 0.125 m tile implies |
| ORRA-0102_GardenFlags_Straight4m | PASS | 3737 | 1 | 4.00 x 2.00 x 0.27 |  |
| ORRA-0102_GardenFlags_BendLeft30 | PASS | 3109 | 5 | 4.00 x 2.80 x 0.27 |  |
| ORRA-0102_GardenFlags_Court4x4 | PASS | 8319 | 1 | 4.00 x 4.00 x 0.27 |  |
| ORRA-0102_GardenFlags_CourtFiller30 | WARN | 1526 | 5 | 4.00 x 1.07 x 0.22 | WARN `pivot`: origin is 0.928 m outside the bounds |
| ORRA-0102_GardenFlags_CourtWedge30 | PASS | 2330 | 1 | 4.00 x 2.00 x 0.22 |  |
| ORRA-0107_MossyKerb_Straight4m | PASS | 6124 | 1 | 3.99 x 0.33 x 0.47 |  |
| ORRA-0107_MossyKerb_BendLeft30 | PASS | 4840 | 5 | 2.97 x 0.99 x 0.46 |  |
| ORRA-0141_GardenRill_Straight4m | WARN | 18272 | 3 | 4.11 x 1.16 x 0.51 | WARN `pivot`: origin is 0.173 m outside the bounds |
| ORRA-0141_GardenRill_BendLeft30 | WARN | 14556 | 10 | 2.90 x 1.75 x 0.45 | WARN `pivot`: origin is 0.176 m outside the bounds |
| ORRA-0141_GardenRill_Falls4m | WARN | 29571 | 9 | 4.03 x 1.13 x 0.75 | WARN `pivot`: origin is 0.171 m outside the bounds |
| ORRA-0141_GardenRill_Water4m | WARN | 3648 | 0 | 4.00 x 0.57 x 0.02 | WARN `pivot`: origin is 0.260 m outside the bounds |
| ORRA-0141_GardenRill_WaterBend30 | WARN | 2848 | 0 | 2.87 x 1.26 x 0.02 | WARN `pivot`: origin is 0.260 m outside the bounds |
| ORRA-0141_GardenRill_WaterFalls4m | WARN | 5120 | 0 | 4.00 x 0.57 x 0.33 | WARN `pivot`: origin is 0.260 m outside the bounds |
| ORRA-0141_GardenRill_CulvertMouth | WARN | 11130 | 1 | 0.94 x 1.15 x 0.79 | WARN `pivot`: origin is 0.198 m outside the bounds |
| ORRA-0202_PlanterWall_Straight2m4 | PASS | 30600 | 1 | 2.41 x 0.38 x 0.72 |  |
| ORRA-0202_PlanterWall_Curve90 | PASS | 31232 | 5 | 1.61 x 1.61 x 0.72 |  |
| ORRA-0202_PlanterBed_Soil2m4 | WARN | 1012 | 1 | 2.40 x 1.33 x 0.18 | WARN `pivot`: origin is 0.270 m outside the bounds |
| ORRA-0202_PlanterBed_SoilQuarter | WARN | 718 | 1 | 1.33 x 1.33 x 0.19 | WARN `pivot`: origin is 0.270 m outside the bounds |
| ORRA-0166_FigTree_BroadLeavesOverPath | PASS | 102480 | 12 | 5.73 x 4.11 x 5.19 |  |
| ORRA-0197_WhiteClimber_HouseCorner | PASS | 134855 | 0 | 2.69 x 1.76 x 4.99 |  |
| ORRA-0188_Rosemary_TallPaleBlue | PASS | 62304 | 0 | 1.23 x 1.28 x 1.38 |  |
| ORRA-0193_WhiteFlowers_Cushion | PASS | 11385 | 0 | 0.89 x 0.82 x 0.39 |  |
| ORRA-0171_GardenShrub_FreshGreen | WARN | 24990 | 0 | 1.91 x 2.08 x 1.65 | WARN `normals`: 0 zero-length/non-finite, 2.52% of corners oppose their face |
| ORRA-0166_CitrusTree_ClayPot | WARN | 18443 | 2 | 1.06 x 1.07 x 1.86 | WARN `normals`: 0 zero-length/non-finite, 1.07% of corners oppose their face |
| ORRA-0215_GardenGate_HeavyRingLatch | WARN | 19828 | 1 | 1.38 x 0.17 x 2.15 | WARN `pivot`: origin is 0.029 m outside the bounds |
| ORRA-0215_GardenPier_RoughBlocks | PASS | 35232 | 1 | 0.73 x 0.74 x 2.83 |  |
| ORRA-0271_GardenTable_EndBoards2m | PASS | 25976 | 5 | 2.00 x 0.92 x 0.76 |  |
| ORRA-0310_GardenChair_SlatBack | PASS | 14664 | 2 | 0.49 x 0.57 x 0.94 |  |
| ORRA-0280_BracketClock_RoundEars | PASS | 13820 | 2 | 0.16 x 0.84 x 0.60 |  |
| ORRA-0141_StreamBoulder_MossCap | PASS | 6720 | 2 | 1.11 x 0.82 x 0.79 |  |

## Batch-level

- PASS `textures:M_BM_BarkFig_FigSkin`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkFig_OldBrown`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FigLeaf`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas_CitrusSkin`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas_LeafFresh`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas_NeedleGreyGreen`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas_PetalPaleBlue`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas_PetalWhite`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointCalm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimePlaster_OldMortar`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_GateBlueGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_TownTeal`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RiverPebbles`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RiverStone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_TableSilver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TownMasonry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TownStone`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WashLinen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WornSlab`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
