# Validation: Batch_056

62 assets re-imported in Blender 5.2.6 LTS: **46 pass, 16 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1761_ArcadeLamp_TwoBaskets | PASS | 11540 | 4 | 0.84 x 0.60 x 2.56 |  |
| ORRA-1762_BollardLight_IronLattice | PASS | 5258 | 3 | 0.38 x 0.38 x 0.89 |  |
| ORRA-1763_PorchLanterns_ThreeOnYoke | WARN | 9566 | 1 | 0.92 x 0.18 x 1.02 | WARN `texel_density`: M_BM_RopeFibre: 3.03x the density its 0.125 m tile implies |
| ORRA-1764_BowlLamp_MilkGlass | PASS | 16556 | 2 | 0.62 x 0.63 x 0.97 |  |
| ORRA-1765_TeaLamp_PleatedShade | PASS | 6384 | 2 | 0.27 x 0.27 x 0.40 |  |
| ORRA-1766_TileShield_TwoGlasses | PASS | 3076 | 2 | 0.33 x 0.17 x 0.47 |  |
| ORRA-1767_MirrorCandle_TurnedPosts | PASS | 3024 | 3 | 0.26 x 0.17 x 0.29 |  |
| ORRA-1768_ArcadeSettle_PanelBack | PASS | 9960 | 4 | 2.53 x 0.59 x 1.37 |  |
| ORRA-1769_HalfRing_HighBack | PASS | 19340 | 20 | 4.65 x 2.25 x 1.03 |  |
| ORRA-1770_GlassStop_BothSides | PASS | 56032 | 8 | 3.94 x 2.55 x 3.05 |  |
| ORRA-1771_RingTable_FourBenches | PASS | 9840 | 15 | 2.46 x 2.46 x 0.76 |  |
| ORRA-1772_UrnStand_CupRail | PASS | 14828 | 5 | 0.86 x 0.86 x 1.65 |  |
| ORRA-1773_HalfTub_TiledFerns | PASS | 35375 | 1 | 1.19 x 0.65 x 0.89 |  |
| ORRA-1774_FootedUrn_HangingIvy | PASS | 26787 | 5 | 0.96 x 0.84 x 1.43 |  |
| ORRA-1775_FoldingBoard_ThreeLeaves | PASS | 10626 | 3 | 2.03 x 0.33 x 1.67 |  |
| ORRA-1776_RingPost_SixTablets | WARN | 12152 | 4 | 1.31 x 1.32 x 3.13 | WARN `uv_area`: 72 of 12152 triangles (0.59%) have no UV area |
| ORRA-1777_CrankLine_CastPosts | WARN | 25512 | 7 | 4.17 x 1.06 x 2.44 | WARN `texel_density`: M_BM_RopeFibre: 3.4x the density its 0.125 m tile implies |
| ORRA-1778_WaveCanopy_SlidingCloth | WARN | 20478 | 10 | 4.59 x 3.39 x 3.09 | WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies |
| ORRA-1779_YarnRack_DyedHanks | WARN | 91316 | 1 | 2.50 x 0.91 x 1.96 | WARN `texel_density`: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies |
| ORRA-1780_PillarClock_TwoFaces | PASS | 12348 | 6 | 0.84 x 0.84 x 4.06 |  |
| ORRA-2261_RainHatLamp_FourLegs | PASS | 7072 | 7 | 0.92 x 0.92 x 3.65 |  |
| ORRA-2262_LouvreBollard_Stone | PASS | 4480 | 3 | 0.43 x 0.43 x 1.09 |  |
| ORRA-2263_StormLantern_BellHood | PASS | 7780 | 3 | 0.34 x 0.34 x 0.74 |  |
| ORRA-2264_GooseNeck_ReflectorHat | PASS | 6808 | 4 | 0.45 x 0.96 x 0.45 |  |
| ORRA-2265_DeckLantern_Weighted | PASS | 4632 | 3 | 0.23 x 0.23 x 0.42 |  |
| ORRA-2266_QuarterHood_DripLip | PASS | 2120 | 2 | 0.35 x 0.24 x 0.54 |  |
| ORRA-2267_SillHouse_OutdoorCandle | PASS | 3344 | 3 | 0.23 x 0.20 x 0.29 |  |
| ORRA-2268_LogBench_DrainCut | PASS | 4498 | 3 | 2.07 x 0.55 x 0.56 |  |
| ORRA-2269_SerpentineBench_DrainSlots | PASS | 15864 | 29 | 5.74 x 2.24 x 0.61 |  |
| ORRA-2270_WaitingHut_StoneSlate | PASS | 52420 | 7 | 3.34 x 2.47 x 3.20 |  |
| ORRA-2271_StoneTable_SlateTop | PASS | 11124 | 11 | 1.89 x 1.99 x 0.81 |  |
| ORRA-2272_CupHutch_DripGutter | PASS | 13880 | 7 | 0.98 x 0.79 x 2.11 |  |
| ORRA-2273_RainPlanter_SpillSpout | PASS | 13356 | 5 | 2.01 x 1.41 x 1.46 |  |
| ORRA-2274_TowerPot_SaltGlaze | PASS | 16012 | 4 | 0.73 x 0.68 x 1.52 |  |
| ORRA-2275_NoticeCase_CopperHood | PASS | 9384 | 7 | 2.00 x 0.62 x 2.43 |  |
| ORRA-2276_StonePillar_CopperArrows | PASS | 11384 | 11 | 1.46 x 1.09 x 2.90 |  |
| ORRA-2277_SilverPosts_TriangleLine | WARN | 18294 | 6 | 3.40 x 2.98 x 2.41 | WARN `texel_density`: M_BM_RopeFibre: 3.23x the density its 0.125 m tile implies |
| ORRA-2278_FunnelCanopy_RainColumn | PASS | 16804 | 6 | 3.25 x 3.25 x 3.12 |  |
| ORRA-2279_KelpRack_Trestles | WARN | 49746 | 6 | 2.76 x 1.74 x 1.69 | WARN `texel_density`: M_BM_RopeFibre: 3.43x the density its 0.125 m tile implies |
| ORRA-2280_StormBell_LouvreTurret | WARN | 22030 | 3 | 1.64 x 1.64 x 4.51 | WARN `texel_density`: M_BM_RopeFibre: 2.83x the density its 0.125 m tile implies |
| ORRA-2280_StormBell_Bell | PASS | 5248 | 1 | 0.35 x 0.35 x 0.32 |  |
| ORRA-2761_OldLamp_SleevedPost | PASS | 7248 | 5 | 1.13 x 0.84 x 3.60 |  |
| ORRA-2762_OldBollard_NewHead | PASS | 5592 | 2 | 0.49 x 0.49 x 1.11 |  |
| ORRA-2763_PatchedLantern_TinPane | WARN | 6248 | 3 | 0.26 x 0.26 x 0.57 | WARN `texel_density`: M_BM_RopeFibre: 2.97x the density its 0.125 m tile implies<br>WARN `degenerate_triangles`: 4 of 6248 triangles have (near) zero area |
| ORRA-2764_LeadedPendant_MixedPanes | WARN | 6124 | 2 | 0.39 x 0.39 x 0.78 | WARN `uv_area`: 192 of 6124 triangles (3.14%) have no UV area |
| ORRA-2765_MendedLamp_NewTank | PASS | 6020 | 4 | 0.16 x 0.15 x 0.34 |  |
| ORRA-2766_RivetedShield_NewArm | PASS | 2080 | 2 | 0.31 x 0.22 x 0.50 |  |
| ORRA-2767_StapledSaucer_Candle | PASS | 2382 | 3 | 0.20 x 0.16 x 0.12 |  |
| ORRA-2768_SlatBench_OddEnds | PASS | 8172 | 4 | 1.86 x 0.63 x 0.85 |  |
| ORRA-2769_CrampedArc_BrickLeg | PASS | 7884 | 9 | 3.00 x 0.92 x 0.56 |  |
| ORRA-2770_OldShelter_PartNewTiles | PASS | 36404 | 15 | 3.70 x 1.97 x 3.12 |  |
| ORRA-2771_OldTrestles_NewBoards | PASS | 7128 | 7 | 2.12 x 1.73 x 0.77 |  |
| ORRA-2772_PumpStand_CrampedBowl | PASS | 8888 | 6 | 1.37 x 0.87 x 1.57 |  |
| ORRA-2773_StrappedTrough_OakEnd | PASS | 15422 | 3 | 1.50 x 0.62 x 0.84 |  |
| ORRA-2774_StapledJar_CopperBand | PASS | 19814 | 4 | 0.62 x 0.62 x 1.40 |  |
| ORRA-2775_NoticeFrame_ShoedPosts | WARN | 13618 | 6 | 1.89 x 0.96 x 2.32 | WARN `texel_density`: M_BM_BrassAged: 0.485x the density its 0.5 m tile implies |
| ORRA-2776_SplintedPost_MixedArms | WARN | 6742 | 7 | 1.41 x 1.27 x 2.90 | WARN `texel_density`: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies |
| ORRA-2777_OldPosts_SplicedRope | WARN | 24492 | 5 | 5.41 x 0.80 x 2.33 | WARN `texel_density`: M_BM_RopeFibre: 3.17x the density its 0.125 m tile implies |
| ORRA-2778_PatchedSail_OldMasts | WARN | 17948 | 12 | 5.28 x 4.12 x 3.40 | WARN `texel_density`: M_BM_RopeFibre: 2.9x the density its 0.125 m tile implies |
| ORRA-2779_CartwheelRack_Hanging | WARN | 17278 | 4 | 1.57 x 1.13 x 2.51 | WARN `texel_density`: M_BM_RopeFibre: 3.17x the density its 0.125 m tile implies |
| ORRA-2780_OldPier_IronBellFrame | WARN | 20148 | 5 | 0.96 x 0.72 x 3.08 | WARN `texel_density`: M_BM_RopeFibre: 2.9x the density its 0.125 m tile implies |
| ORRA-2780_OldPier_Bell | PASS | 5336 | 1 | 0.30 x 0.30 x 0.36 |  |

## Batch-level

- PASS `textures:M_BM_AwningStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile_Replaced`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CopperPipe_SheetBrown`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic_LeafGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintRusted`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Kelp`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_MirrorSilvered`: BC, N, ORM at 512 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullBlack`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedBlue`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedGreen`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedOchre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedRed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WetClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
