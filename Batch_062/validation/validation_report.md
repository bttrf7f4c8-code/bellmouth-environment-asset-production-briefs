# Validation: Batch_062

60 assets re-imported in Blender 5.2.6 LTS: **16 pass, 44 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1861_CrossLegTray_FiveRows | WARN | 42674 | 2 | 1.36 x 0.81 x 1.00 | WARN `texel_density`: M_BM_FoodSkins: 2.61x the density its 1.0 m tile implies |
| ORRA-1862_FishStep_FourRoundBaskets | WARN | 59134 | 6 | 1.32 x 1.11 x 0.90 | WARN `texel_density`: M_BM_FishSkins: 4.14x the density its 1.0 m tile implies; M_BM_RopeFibre: 5.16x the density its 0.125 m tile implies |
| ORRA-1863_CounterScale_WeightBlock | WARN | 15216 | 4 | 0.61 x 0.35 x 0.31 | WARN `texel_density`: M_BM_FoodSkins: 2.45x the density its 1.0 m tile implies |
| ORRA-1864_FruitCrown_RoundBasket | WARN | 33782 | 2 | 0.63 x 0.63 x 0.34 | WARN `texel_density`: M_BM_FoodSkins: 2.67x the density its 1.0 m tile implies |
| ORRA-1865_BunchBasket_OnCrate | WARN | 39524 | 2 | 0.81 x 0.59 x 0.60 | WARN `texel_density`: M_BM_RopeFibre: 4.8x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.67x the density its 1.0 m tile implies |
| ORRA-1866_PotterTree_RoundTable | PASS | 42218 | 5 | 1.24 x 1.24 x 1.89 |  |
| ORRA-1867_ClothTrough_TenRolls | PASS | 63576 | 4 | 1.45 x 0.56 x 1.31 |  |
| ORRA-1868_SlantFrame_FiveSacks | PASS | 21546 | 2 | 1.64 x 0.95 x 0.87 |  |
| ORRA-1869_StepBench_SealedJars | WARN | 34470 | 8 | 1.44 x 0.75 x 1.09 | WARN `texel_density`: M_BM_RopeFibre: 3.97x the density its 0.125 m tile implies |
| ORRA-1870_RopeLadder_FreshHerbs | WARN | 40613 | 1 | 1.02 x 0.27 x 1.56 | WARN `texel_density`: M_BM_RopeFibre: 3.79x the density its 0.125 m tile implies |
| ORRA-1871_FishWheel_BarrelTop | WARN | 41226 | 4 | 1.25 x 1.24 x 1.14 | WARN `texel_density`: M_BM_RopeFibre: 3.81x the density its 0.125 m tile implies; M_BM_FishSkins_Smoked: 4.13x the density its 1.0 m tile implies |
| ORRA-1872_ArchFrame_FruitCurtain | WARN | 64348 | 4 | 1.10 x 0.48 x 1.84 | WARN `texel_density`: M_BM_RopeFibre: 5.95x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.68x the density its 1.0 m tile implies |
| ORRA-1873_FlourBarrel_RingShelf | PASS | 23656 | 3 | 1.00 x 1.20 x 1.10 |  |
| ORRA-1874_BreadSteps_ThreeCrates | PASS | 38328 | 3 | 0.86 x 1.12 x 1.16 |  |
| ORRA-1875_TwoFloorStand_WholeCheeses | PASS | 24353 | 3 | 0.70 x 0.70 x 0.55 |  |
| ORRA-1876_SlopingTill_CoinGrooves | WARN | 22596 | 2 | 0.42 x 0.44 x 0.48 | WARN `texel_density`: M_BM_RopeFibre: 5.15x the density its 0.125 m tile implies |
| ORRA-1877_SignPost_SixSawnSigns | WARN | 15588 | 5 | 1.20 x 0.48 x 2.41 | WARN `texel_density`: M_BM_RopeFibre: 4.96x the density its 0.125 m tile implies |
| ORRA-1878_FullTray_RainCloth | WARN | 47236 | 6 | 2.21 x 1.47 x 1.72 | WARN `texel_density`: M_BM_FoodSkins: 2.69x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies |
| ORRA-1879_ClosedStall_BulgingCloth | WARN | 48614 | 2 | 2.28 x 1.16 x 0.96 | WARN `texel_density`: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies |
| ORRA-1880_CartCanopy_HungGoods | WARN | 48822 | 6 | 1.80 x 1.26 x 1.74 | WARN `texel_density`: M_BM_FoodSkins: 4.48x the density its 1.0 m tile implies; M_BM_RopeFibre: 4.21x the density its 0.125 m tile implies |
| ORRA-2361_TippedCrate_FourEmpties | WARN | 14758 | 3 | 0.87 x 0.59 x 0.96 | WARN `texel_density`: M_BM_FoodSkins: 2.51x the density its 1.0 m tile implies |
| ORRA-2362_MeltedIceTub_ThreeFish | WARN | 49808 | 2 | 1.32 x 0.85 x 0.41 | WARN `texel_density`: M_BM_FishSkins: 3.55x the density its 1.0 m tile implies |
| ORRA-2363_BalanceCase_PackedAway | PASS | 12814 | 2 | 0.74 x 0.30 x 0.36 |  |
| ORRA-2364_BasketOnSide_LastFruit | WARN | 18366 | 2 | 0.46 x 0.57 x 0.43 | WARN `texel_density`: M_BM_FoodSkins: 2.52x the density its 1.0 m tile implies |
| ORRA-2365_WillowTrug_LastRoots | WARN | 12874 | 2 | 1.11 x 0.63 x 0.40 | WARN `texel_density`: M_BM_RopeFibre: 4.13x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.29x the density its 1.0 m tile implies |
| ORRA-2366_PotCrate_StrawPacking | WARN | 23196 | 3 | 1.32 x 1.19 x 0.53 | WARN `texel_density`: M_BM_RopeFibre: 2.88x the density its 0.125 m tile implies |
| ORRA-2367_MeasuringTable_ClothRunout | PASS | 40066 | 3 | 1.60 x 1.04 x 0.96 |  |
| ORRA-2368_ThreeSacks_RolledLow | PASS | 29492 | 4 | 1.80 x 0.92 x 0.49 |  |
| ORRA-2369_JarCradle_LastOil | WARN | 14304 | 5 | 1.12 x 1.02 x 0.80 | WARN `texel_density`: M_BM_RopeFibre: 3.01x the density its 0.125 m tile implies |
| ORRA-2370_HerbHorse_EmptyStrings | WARN | 26379 | 2 | 1.09 x 1.19 x 1.47 | WARN `texel_density`: M_BM_RopeFibre: 4.8x the density its 0.125 m tile implies |
| ORRA-2371_ChoppingBlock_LastBundles | WARN | 13102 | 4 | 1.28 x 0.90 x 1.44 | WARN `texel_density`: M_BM_RopeFibre: 3.62x the density its 0.125 m tile implies; M_BM_FishSkins_Smoked: 3.41x the density its 1.0 m tile implies; M_BM_FishSkins: 2.08x the density its 1.0 m tile implies |
| ORRA-2372_StringStand_CutLengths | WARN | 13938 | 3 | 0.67 x 0.63 x 0.67 | WARN `texel_density`: M_BM_RopeFibre: 5.95x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.59x the density its 1.0 m tile implies |
| ORRA-2373_TiltedBarrel_LastFlour | PASS | 15348 | 2 | 1.37 x 1.00 x 0.85 |  |
| ORRA-2374_BreadTray_CrumbsAndRest | PASS | 33046 | 3 | 0.79 x 0.83 x 0.18 |  |
| ORRA-2375_CheeseBoard_CutWheels | PASS | 18684 | 3 | 0.73 x 0.69 x 0.11 |  |
| ORRA-2376_CountingBoard_EmptiedTill | WARN | 21702 | 4 | 0.68 x 0.65 x 0.28 | WARN `texel_density`: M_BM_RopeFibre: 5.15x the density its 0.125 m tile implies |
| ORRA-2377_SlateRack_WipedSlates | WARN | 15688 | 3 | 0.87 x 0.65 x 0.33 | WARN `uv_area`: 120 of 15688 triangles (0.76%) have no UV area |
| ORRA-2378_WoundCover_LastCabbages | WARN | 20056 | 5 | 1.58 x 1.32 x 0.86 | WARN `texel_density`: M_BM_RopeFibre: 3.96x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.04x the density its 1.0 m tile implies |
| ORRA-2379_HalfShutStall_LacedSide | WARN | 59262 | 9 | 2.44 x 1.44 x 2.26 | WARN `texel_density`: M_BM_RopeFibre: 2.16x the density its 0.125 m tile implies; M_BM_NoticePaper: 0.18x the density its 0.6 m tile implies |
| ORRA-2380_SlidingCanopy_PushedBack | WARN | 50960 | 6 | 1.74 x 1.04 x 1.62 | WARN `texel_density`: M_BM_RopeFibre: 3.71x the density its 0.125 m tile implies; M_BM_FoodSkins: 4.3x the density its 1.0 m tile implies |
| ORRA-2861_PropLidCrate_MoneyTin | WARN | 19794 | 3 | 0.98 x 0.86 x 0.83 | WARN `texel_density`: M_BM_FoodSkins: 2.45x the density its 1.0 m tile implies |
| ORRA-2862_NettedBaskets_FourStones | WARN | 83480 | 1 | 0.91 x 0.94 x 0.88 | WARN `texel_density`: M_BM_RopeFibre: 3.75x the density its 0.125 m tile implies |
| ORRA-2863_GlazedScaleHouse_CopperRoof | WARN | 40596 | 2 | 0.78 x 0.71 x 0.79 | WARN `texel_density`: M_BM_FoodSkins: 6.14x the density its 1.0 m tile implies |
| ORRA-2864_HoodedBasket_WaxedCloth | WARN | 41834 | 2 | 0.75 x 0.90 x 0.47 | WARN `texel_density`: M_BM_RopeFibre: 3.18x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.75x the density its 1.0 m tile implies |
| ORRA-2865_StrawNestHamper_WetSack | WARN | 51076 | 2 | 0.98 x 0.89 x 0.53 | WARN `texel_density`: M_BM_FoodSkins: 2.26x the density its 1.0 m tile implies; M_BM_RopeFibre: 4.68x the density its 0.125 m tile implies |
| ORRA-2866_DrainRack_RainBowls | PASS | 19436 | 2 | 1.36 x 1.48 x 1.12 |  |
| ORRA-2867_RidgeTent_ClothRolls | WARN | 25870 | 3 | 2.19 x 1.01 x 1.00 | WARN `texel_density`: M_BM_RopeFibre: 3.8x the density its 0.125 m tile implies |
| ORRA-2868_StaddleDeck_BoardRoof | WARN | 22758 | 7 | 1.76 x 1.57 x 1.85 | WARN `texel_density`: M_BM_RopeFibre: 3.3x the density its 0.125 m tile implies |
| ORRA-2869_WrappedJars_LeadTray | WARN | 52690 | 4 | 1.32 x 0.58 x 0.78 | WARN `texel_density`: M_BM_RopeFibre: 4.75x the density its 0.125 m tile implies |
| ORRA-2870_RoundShakeRoof_HerbRing | WARN | 44594 | 4 | 1.26 x 1.26 x 2.23 | WARN `texel_density`: M_BM_RopeFibre: 4.35x the density its 0.125 m tile implies |
| ORRA-2871_GableRack_BirdNets | WARN | 48148 | 2 | 1.54 x 1.27 x 1.94 | WARN `texel_density`: M_BM_RopeFibre: 4.1x the density its 0.125 m tile implies; M_BM_FishSkins_Smoked: 3.41x the density its 1.0 m tile implies |
| ORRA-2872_GauzeCase_SixStrings | WARN | 42014 | 2 | 0.93 x 1.11 x 0.91 | WARN `texel_density`: M_BM_RopeFibre: 5.95x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.68x the density its 1.0 m tile implies |
| ORRA-2873_ConeLidBarrel_WaxedSkirt | WARN | 22864 | 2 | 1.03 x 0.79 x 1.30 | WARN `texel_density`: M_BM_RopeFibre: 3.18x the density its 0.125 m tile implies |
| ORRA-2874_BreadHutch_CanvasBlind | WARN | 29070 | 3 | 1.28 x 0.92 x 1.60 | WARN `texel_density`: M_BM_RopeFibre: 3.84x the density its 0.125 m tile implies |
| ORRA-2875_CheeseSafe_LeadRoof | PASS | 39532 | 3 | 0.96 x 0.95 x 1.24 |  |
| ORRA-2876_PostTill_CopperRoof | PASS | 31362 | 4 | 0.66 x 0.60 x 1.71 |  |
| ORRA-2877_RoofedPriceBoard_RunChalk | PASS | 39484 | 6 | 1.58 x 1.10 x 2.19 |  |
| ORRA-2878_GutterTray_RainTub | WARN | 48644 | 7 | 2.05 x 1.53 x 2.15 | WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies |
| ORRA-2879_StormStall_LashedNet | WARN | 54222 | 2 | 2.60 x 2.13 x 1.33 | WARN `texel_density`: M_BM_RopeFibre: 2.16x the density its 0.125 m tile implies |
| ORRA-2880_CurtainCanopy_LacedCorner | WARN | 56970 | 7 | 1.82 x 1.15 x 1.85 | WARN `texel_density`: M_BM_FoodSkins: 3.02x the density its 1.0 m tile implies |

## Batch-level

- PASS `textures:M_BM_AwningStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrumb`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CheeseAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStripedYellow`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CrushedIce`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FishSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FishSkins_Smoked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FlourHeap`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic_LeafGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_SlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_White`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap_Green`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap_Red`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap_White`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Clay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Washed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenSprig`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper_Buff`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper_Rose`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick_Sooted`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedBlue`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedOchre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_DyedRed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_Tarred`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RushCord`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas_Tarred`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Charred`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TrackBallast`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolCheck`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
