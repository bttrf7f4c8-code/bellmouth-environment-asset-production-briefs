# Validation: Batch_039

40 assets re-imported in Blender 5.2.6 LTS: **16 pass, 24 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0881_PostBox_SlidingLid | WARN | 6002 | 1 | 0.45 x 0.21 x 0.32 | WARN `texel_density`: M_BM_RopeFibre: 3x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-0882_BracedCrate_TwoPoles | PASS | 13608 | 3 | 1.74 x 0.66 x 0.64 |  |
| ORRA-0883_BottleCrate_TwelveCells | PASS | 5364 | 5 | 0.46 x 0.36 x 0.27 |  |
| ORRA-0884_BurstBox_OnStone | PASS | 9770 | 1 | 0.92 x 0.71 x 0.43 |  |
| ORRA-0885_ShoulderKeg_BrassTap | WARN | 7278 | 2 | 0.37 x 0.27 x 0.43 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-0886_SupplyKeg_ScrewLid | WARN | 10038 | 2 | 0.37 x 0.32 x 0.58 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-0887_BackTub_ShoulderStraps | PASS | 16740 | 9 | 0.50 x 0.44 x 0.60 |  |
| ORRA-0888_CrockStack_IronCarrier | PASS | 11580 | 2 | 0.20 x 0.18 x 0.44 |  |
| ORRA-0889_HandAmphora_RopeNet | WARN | 13396 | 1 | 0.24 x 0.24 x 0.51 | WARN `texel_density`: M_BM_RopeFibre: 4.77x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-0890_PackBasket_BlanketRoll | PASS | 42688 | 2 | 0.45 x 0.45 x 0.59 |  |
| ORRA-0891_FloatPouch_BrassEyelets | WARN | 14334 | 1 | 0.39 x 0.31 x 0.31 | WARN `texel_density`: M_BM_RopeFibre: 3.97x the density its 0.125 m tile implies |
| ORRA-0892_LetterBundle_WaxSeals | WARN | 10276 | 1 | 0.38 x 0.31 x 0.08 | WARN `texel_density`: M_BM_RopeFibre: 5.77x the density its 0.125 m tile implies |
| ORRA-0893_BedRoll_ShoulderSling | WARN | 9898 | 1 | 0.57 x 0.29 x 0.35 | WARN `texel_density`: M_BM_RopeFibre: 4.93x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-0894_NailTote_SixCells | WARN | 14548 | 2 | 0.40 x 0.29 x 0.23 | WARN `uv_area`: 250 of 14548 triangles (1.72%) have no UV area<br>WARN `texel_density`: M_BM_BrassAged: 8.89x the density its 0.5 m tile implies |
| ORRA-0895_BeltPouch_Notebook | WARN | 9528 | 2 | 0.33 x 0.26 x 0.16 | WARN `texel_density`: M_BM_LeatherTan: 2.58x the density its 0.5 m tile implies; M_BM_LeatherTan_Dark: 2.6x the density its 0.5 m tile implies; M_BM_RopeFibre: 7.29x the density its 0.125 m tile implies |
| ORRA-0896_SurveyCase_OpenLid | PASS | 8864 | 2 | 0.39 x 0.38 x 0.36 |  |
| ORRA-0897_VialRack_SixSamples | PASS | 10844 | 2 | 0.34 x 0.08 x 0.23 |  |
| ORRA-0898_PocketCabinet_TwentyStones | PASS | 5596 | 2 | 0.30 x 0.45 x 0.08 |  |
| ORRA-0899_ClothBolts_StrapPair | WARN | 10956 | 1 | 0.69 x 0.24 x 0.21 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-0900_PartsTub_WireTags | WARN | 11398 | 1 | 0.44 x 0.31 x 0.42 | WARN `texel_density`: M_BM_NoticePaper: 0.179x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-1381_CratePallet_RopeNet | WARN | 50214 | 2 | 1.20 x 0.82 x 1.23 | WARN `texel_density`: M_BM_RopeFibre: 2.66x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1382_MachineCrate_ChainSling | PASS | 57708 | 2 | 2.70 x 1.82 x 1.78 |  |
| ORRA-1383_BulkBin_DropSide | PASS | 18512 | 6 | 1.61 x 1.19 x 1.12 |  |
| ORRA-1384_BurstFreightCrate_Field | PASS | 34450 | 4 | 3.75 x 3.01 x 1.09 |  |
| ORRA-1385_CaskPyramid_SixOnDunnage | WARN | 37078 | 2 | 2.36 x 0.94 x 1.98 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-1386_CageTank_BottomValve | PASS | 27824 | 7 | 1.46 x 1.43 x 1.63 |  |
| ORRA-1387_BrineVat_LiftingBeam | PASS | 13012 | 12 | 1.88 x 1.47 x 1.11 |  |
| ORRA-1388_JarFreight_StrawCrate | WARN | 40058 | 3 | 1.73 x 1.28 x 0.88 | WARN `texel_density`: M_BM_RopeFibre: 4.02x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1389_AmphoraRack_TwelvePlaces | WARN | 41614 | 2 | 2.35 x 0.97 x 1.18 | WARN `texel_density`: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1390_FreightHamper_OnWheels | WARN | 97890 | 5 | 1.29 x 0.86 x 0.82 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1391_BulkSack_FourLoops | WARN | 33180 | 2 | 1.10 x 1.03 x 1.39 | WARN `texel_density`: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies |
| ORRA-1392_PanelFreight_AFrame | PASS | 11200 | 4 | 2.10 x 1.04 x 1.50 |  |
| ORRA-1393_BlanketBale_IronBands | WARN | 42506 | 1 | 1.20 x 0.83 x 0.92 | WARN `texel_density`: M_BM_RopeFibre: 2.66x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1394_SiteToolCart_TwoWheels | WARN | 19924 | 9 | 1.64 x 0.93 x 1.83 | WARN `uv_area`: 160 of 19924 triangles (0.80%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 2.17x the density its 0.125 m tile implies |
| ORRA-1395_PostPanniers_OnSaddleFrame | WARN | 21238 | 4 | 0.80 x 0.90 x 1.18 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |
| ORRA-1396_ExpeditionCase_PressureValve | PASS | 25140 | 2 | 1.57 x 0.90 x 0.85 |  |
| ORRA-1397_GreatJar_TransportCage | WARN | 18794 | 1 | 0.78 x 0.72 x 1.08 | WARN `texel_density`: M_BM_RopeFibre: 2.16x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1398_CoreTrays_FiveHigh | WARN | 22050 | 1 | 1.21 x 0.48 x 0.52 | WARN `texel_density`: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies |
| ORRA-1399_SailclothRolls_ThreeOnSkid | WARN | 31382 | 2 | 2.56 x 0.84 x 0.80 | WARN `texel_density`: M_BM_RopeFibre: 2.95x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-1400_SalvageSkip_LiftingLugs | WARN | 40356 | 2 | 2.32 x 1.67 x 1.26 | WARN `texel_density`: M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies; M_BM_RopeFibre: 6.67x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MineralAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaperPlain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RailIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WetClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolCheck`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WrapPaper`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
