# Validation: Batch_057

60 assets re-imported in Blender 5.2.6 LTS: **30 pass, 30 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1781_DinnerRange_LidUp | WARN | 26728 | 7 | 1.56 x 0.83 x 2.30 | WARN `pivot`: origin is 0.058 m outside the bounds<br>WARN `uv_area`: 336 of 26728 triangles (1.26%) have no UV area<br>WARN `texel_density`: M_BM_FoodSkins: 3.22x the density its 1.0 m tile implies |
| ORRA-1782_GardenOven_FireLit | PASS | 30128 | 9 | 1.65 x 1.78 x 1.98 |  |
| ORRA-1783_CraneHearth_PotOverFire | PASS | 24492 | 7 | 1.72 x 0.86 x 1.59 |  |
| ORRA-1784_BakerTable_ProofingCloth | WARN | 42958 | 7 | 1.75 x 0.86 x 1.14 | WARN `texel_density`: M_BM_FoodSkins: 2.1x the density its 1.0 m tile implies |
| ORRA-1785_CornerTop_Preserving | WARN | 24632 | 8 | 1.80 x 1.39 x 1.20 | WARN `uv_area`: 420 of 24632 triangles (1.71%) have no UV area<br>WARN `texel_density`: M_BM_FishSkins: 3.53x the density its 1.0 m tile implies; M_BM_FoodSkins: 2.16x the density its 1.0 m tile implies |
| ORRA-1786_PieBoard_CutPastry | WARN | 7196 | 2 | 0.80 x 0.55 x 0.09 | WARN `texel_density`: M_BM_FoodSkins: 4.75x the density its 1.0 m tile implies |
| ORRA-1787_PinOnDough | PASS | 8700 | 3 | 0.63 x 0.40 x 0.07 |  |
| ORRA-1788_LoafBasket_ClothLined | PASS | 31808 | 4 | 0.52 x 0.43 x 0.53 |  |
| ORRA-1789_LadderRack_OnRopes | WARN | 51010 | 4 | 1.64 x 0.57 x 1.14 | WARN `texel_density`: M_BM_RopeFibre: 3.08x the density its 0.125 m tile implies; M_BM_BarkFissured: 3.84x the density its 1.0 m tile implies; M_BM_FoodSkins: 2.73x the density its 1.0 m tile implies |
| ORRA-1790_StewPot_LidAside | WARN | 5612 | 3 | 0.40 x 0.41 x 0.37 | WARN `uv_area`: 112 of 5612 triangles (2.00%) have no UV area<br>WARN `texel_density`: M_BM_FoodSkins: 5.56x the density its 1.0 m tile implies |
| ORRA-1791_TeaKettle_OnWarmer | PASS | 8128 | 4 | 0.41 x 0.39 x 0.28 |  |
| ORRA-1792_HerbMortar_Square | WARN | 5742 | 4 | 0.40 x 0.35 x 0.24 | WARN `texel_density`: M_BM_FoodSkins: 3.03x the density its 1.0 m tile implies; M_BM_BarkFissured: 4.63x the density its 1.0 m tile implies |
| ORRA-1793_BatterRing_WhiskAndEggs | WARN | 9582 | 4 | 0.43 x 0.30 x 0.28 | WARN `texel_density`: M_BM_RopeFibre: 4.94x the density its 0.125 m tile implies |
| ORRA-1794_SupperPlate_FishAndGreens | WARN | 5580 | 2 | 0.30 x 0.30 x 0.04 | WARN `uv_area`: 252 of 5580 triangles (4.52%) have no UV area<br>WARN `texel_density`: M_BM_FishSkins: 6.53x the density its 1.0 m tile implies; M_BM_FoodSkins: 3.63x the density its 1.0 m tile implies |
| ORRA-1795_SpoonRest_SauceDrip | PASS | 2366 | 2 | 0.31 x 0.11 x 0.03 |  |
| ORRA-1796_CheeseBoard_KnifeAndRind | WARN | 5604 | 3 | 0.59 x 0.32 x 0.13 | WARN `texel_density`: M_BM_FoodSkins: 2.25x the density its 1.0 m tile implies |
| ORRA-1797_CornerLarder_OpenDoors | WARN | 50428 | 3 | 1.14 x 1.09 x 1.98 | WARN `texel_density`: M_BM_FoodSkins: 5.25x the density its 1.0 m tile implies |
| ORRA-1798_SpiceWheel_Turning | WARN | 16046 | 4 | 0.30 x 0.45 x 0.36 | WARN `uv_area`: 90 of 16046 triangles (0.56%) have no UV area |
| ORRA-1799_SupperTable_LaidForSix | PASS | 45744 | 7 | 1.98 x 1.62 x 1.10 |  |
| ORRA-1800_DishStand_TwoTubs | PASS | 27984 | 9 | 1.30 x 0.60 x 1.02 |  |
| ORRA-2281_BrightRange_BrassRail | PASS | 27850 | 6 | 1.50 x 0.75 x 2.32 |  |
| ORRA-2282_CubeOven_PantileRoof | PASS | 21156 | 7 | 1.73 x 1.83 x 2.63 |  |
| ORRA-2283_TiledFender_WaveRoundel | WARN | 19196 | 9 | 1.62 x 0.75 x 1.45 | WARN `uv_area`: 222 of 19196 triangles (1.16%) have no UV area |
| ORRA-2284_ScrubbedCounter_TinTop | PASS | 27550 | 2 | 1.51 x 0.64 x 1.16 |  |
| ORRA-2285_HonedTop_DrainGrooves | WARN | 27726 | 2 | 1.40 x 0.67 x 1.12 | WARN `texel_density`: M_BM_FoodSkins: 2.87x the density its 1.0 m tile implies |
| ORRA-2286_BoardStand_Drying | WARN | 2736 | 3 | 0.62 x 0.26 x 0.47 | WARN `texel_density`: M_BM_RopeFibre: 5.47x the density its 0.125 m tile implies |
| ORRA-2287_PinCradle_ThreePins | PASS | 3476 | 4 | 0.60 x 0.12 x 0.36 |  |
| ORRA-2288_CoolingTower_FourTiers | PASS | 25528 | 1 | 0.56 x 0.38 x 0.70 |  |
| ORRA-2289_CopperRail_SevenPans | WARN | 15512 | 3 | 1.65 x 0.12 x 0.60 | WARN `pivot`: origin is 0.052 m outside the bounds |
| ORRA-2290_EnamelCasserole_Oval | PASS | 3864 | 3 | 0.42 x 0.25 x 0.20 |  |
| ORRA-2291_GooseKettle_SideGrip | PASS | 4996 | 4 | 0.36 x 0.18 x 0.24 |  |
| ORRA-2292_FootedMortar_White | PASS | 5188 | 3 | 0.23 x 0.19 x 0.20 |  |
| ORRA-2293_NestedBowls_FiveSizes | PASS | 11616 | 3 | 0.48 x 0.33 x 0.17 |  |
| ORRA-2294_PlateStand_SixPlates | PASS | 13736 | 2 | 0.33 x 0.26 x 0.27 |  |
| ORRA-2295_ServerSet_PiercedAndLadle | PASS | 6464 | 2 | 0.37 x 0.17 x 0.05 |  |
| ORRA-2296_BoardsRack_FourBoards | PASS | 2664 | 2 | 0.31 x 0.35 x 0.35 |  |
| ORRA-2297_GlazedLarder_InOrder | PASS | 65252 | 2 | 0.99 x 0.47 x 2.10 |  |
| ORRA-2298_TinSteps_EighteenTins | PASS | 12632 | 3 | 0.59 x 0.35 x 0.29 |  |
| ORRA-2299_ScrubbedTable_BenchesUp | PASS | 10324 | 11 | 2.20 x 0.84 x 1.21 |  |
| ORRA-2300_PorcelainSink_CastLegs | PASS | 16588 | 4 | 1.10 x 0.57 x 1.38 |  |
| ORRA-2781_StrappedRange_BrickFoot | WARN | 14772 | 7 | 1.11 x 0.65 x 2.28 | WARN `pivot`: origin is 0.074 m outside the bounds |
| ORRA-2782_BandedOven_RubbleDrum | PASS | 24204 | 5 | 1.89 x 2.07 x 1.39 |  |
| ORRA-2783_ProppedHearth_OddTiles | PASS | 25364 | 7 | 1.90 x 0.84 x 1.69 |  |
| ORRA-2784_HollowedCounter_CrateDrawer | WARN | 14658 | 7 | 1.59 x 0.74 x 0.94 | WARN `texel_density`: M_BM_RopeFibre: 3.38x the density its 0.125 m tile implies |
| ORRA-2785_TiedSlab_IronBand | WARN | 15592 | 6 | 1.48 x 0.62 x 1.04 | WARN `texel_density`: M_BM_FoodSkins: 2.5x the density its 1.0 m tile implies |
| ORRA-2786_KeyedBoard_BurntRings | PASS | 4660 | 2 | 0.68 x 0.46 x 0.08 |  |
| ORRA-2787_BoundPin_WhittledPeg | WARN | 6868 | 2 | 0.54 x 0.15 x 0.07 | WARN `texel_density`: M_BM_RopeFibre: 6.57x the density its 0.125 m tile implies |
| ORRA-2788_AshBreads_BurntPeel | WARN | 5509 | 3 | 0.84 x 0.37 x 0.12 | WARN `uv_area`: 90 of 5509 triangles (1.63%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 4.93x the density its 0.125 m tile implies |
| ORRA-2789_NailBeam_PatchedPans | WARN | 13952 | 3 | 1.70 x 0.31 x 0.72 | WARN `pivot`: origin is 0.146 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 5.19x the density its 0.125 m tile implies; M_BM_FoodSkins: 2.82x the density its 1.0 m tile implies |
| ORRA-2790_RivetedPot_BoardLid | PASS | 7400 | 3 | 0.32 x 0.32 x 0.39 |  |
| ORRA-2791_TinSpoutKettle_Dented | WARN | 7438 | 4 | 0.31 x 0.21 x 0.28 | WARN `texel_density`: M_BM_RopeFibre: 4.34x the density its 0.125 m tile implies |
| ORRA-2792_HoopedMortar_ScrewLock | WARN | 5894 | 3 | 0.23 x 0.24 x 0.24 | WARN `texel_density`: M_BM_RopeFibre: 5.82x the density its 0.125 m tile implies |
| ORRA-2793_StapledBowl_Onions | WARN | 4596 | 2 | 0.30 x 0.30 x 0.10 | WARN `texel_density`: M_BM_FoodSkins: 2.39x the density its 1.0 m tile implies |
| ORRA-2794_StapledPlate_OnWireStand | PASS | 10432 | 2 | 0.26 x 0.13 x 0.27 |  |
| ORRA-2795_WornSpoon_SplicedHandle | WARN | 3348 | 2 | 0.44 x 0.11 x 0.04 | WARN `texel_density`: M_BM_RopeFibre: 7.01x the density its 0.125 m tile implies |
| ORRA-2796_HollowedBoard_WireLoops | WARN | 7946 | 2 | 0.44 x 0.28 x 0.05 | WARN `uv_area`: 140 of 7946 triangles (1.76%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 7.72x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.22x the density its 1.0 m tile implies |
| ORRA-2797_PatchedLarder_ClothDoor | WARN | 23668 | 4 | 1.08 x 0.54 x 1.98 | WARN `texel_density`: M_BM_RopeFibre: 3.23x the density its 0.125 m tile implies |
| ORRA-2798_CrateRack_OddJars | WARN | 18132 | 1 | 0.63 x 0.14 x 0.64 | WARN `texel_density`: M_BM_RopeFibre: 5.8x the density its 0.125 m tile implies; M_BM_FoodSkins: 3.46x the density its 1.0 m tile implies |
| ORRA-2799_RingedTable_OddSeats | WARN | 24566 | 9 | 1.93 x 1.65 x 0.97 | WARN `texel_density`: M_BM_RopeFibre: 3.46x the density its 0.125 m tile implies |
| ORRA-2800_ProppedSink_LeadPatch | PASS | 12396 | 5 | 1.06 x 0.59 x 1.21 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrumb`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadDough`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CheeseAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CopperPipe_Smoked`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FishSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FlourHeap`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoodSkins`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic_LeafGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_SlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream_White`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrainHeap`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintRusted`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber_Scrubbed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Limewash`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick_Sooted`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Charred`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
