# Validation: Batch_060

80 assets re-imported in Blender 5.2.6 LTS: **34 pass, 46 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1701_LogCribBed_SquashRamp | WARN | 19379 | 4 | 2.77 x 2.13 x 2.30 | WARN `uv_area`: 133 of 19379 triangles (0.69%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 3.48x the density its 0.125 m tile implies |
| ORRA-1702_LavenderWall_Curve45 | PASS | 52810 | 6 | 2.51 x 1.58 x 0.83 |  |
| ORRA-1702_LavenderWall_Straight2m | PASS | 38796 | 2 | 2.47 x 0.99 x 0.83 |  |
| ORRA-1703_RidgeStrip_PotatoBloom | WARN | 44647 | 0 | 4.29 x 3.60 x 0.76 | WARN `uv_area`: 474 of 44647 triangles (1.06%) have no UV area |
| ORRA-1704_GrainEdge_ScytheSwath | PASS | 59637 | 0 | 3.37 x 3.50 x 1.20 |  |
| ORRA-1705_MaizeRow_RipeCobs | WARN | 8496 | 0 | 2.71 x 1.27 x 2.22 | WARN `uv_area`: 88 of 8496 triangles (1.04%) have no UV area |
| ORRA-1706_YoungGrain_WheelHoe | PASS | 8612 | 2 | 2.54 x 0.93 x 0.98 |  |
| ORRA-1706_YoungGrain_KneeHighPair | PASS | 5024 | 0 | 2.49 x 0.99 x 0.46 |  |
| ORRA-1707_KaleRow_TallStems | PASS | 7260 | 0 | 2.10 x 0.80 x 0.97 |  |
| ORRA-1708_BeanStrings_HighMasts | WARN | 56451 | 5 | 6.25 x 1.89 x 3.70 | WARN `texel_density`: M_BM_RopeFibre: 4.36x the density its 0.125 m tile implies |
| ORRA-1709_BerryCage_Netted | WARN | 43192 | 9 | 2.75 x 2.05 x 2.26 | WARN `uv_area`: 660 of 43192 triangles (1.53%) have no UV area |
| ORRA-1710_PearBough_ForkedProps | WARN | 30599 | 4 | 2.46 x 2.41 x 3.26 | WARN `uv_area`: 280 of 30599 triangles (0.92%) have no UV area |
| ORRA-1711_BoardChannel_ThreeShutters | WARN | 9456 | 4 | 3.04 x 0.96 x 1.18 | WARN `texel_density`: M_BM_RopeFibre: 4.61x the density its 0.125 m tile implies |
| ORRA-1711_BoardChannel_ThreeShutters_Water | WARN | 1188 | 0 | 3.00 x 0.71 x 0.39 | WARN `pivot`: origin is 0.044 m outside the bounds |
| ORRA-1712_IronTank_CanRail | PASS | 23226 | 3 | 3.06 x 1.25 x 1.57 |  |
| ORRA-1713_RailFence_StepStile | PASS | 4500 | 5 | 2.01 x 2.06 x 2.24 |  |
| ORRA-1713_RailFence_Plain2m | PASS | 1904 | 2 | 2.01 x 0.12 x 1.66 |  |
| ORRA-1714_LivingWillow_Lattice | WARN | 24454 | 1 | 2.18 x 0.56 x 2.18 | WARN `texel_density`: M_BM_RopeFibre: 3.8x the density its 0.125 m tile implies |
| ORRA-1715_PoleGate_Posts | WARN | 4352 | 5 | 4.20 x 0.93 x 1.79 | WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies |
| ORRA-1715_PoleGate_Pole | WARN | 5558 | 3 | 4.61 x 0.48 x 0.92 | WARN `texel_density`: M_BM_RopeFibre: 3.39x the density its 0.125 m tile implies |
| ORRA-1716_SeedHouse_Octagon | PASS | 44660 | 29 | 2.71 x 2.71 x 4.04 |  |
| ORRA-1716_SeedHouse_Octagon_DoorLeaf | WARN | 3852 | 1 | 1.00 x 0.16 x 2.09 | WARN `pivot`: origin is 0.012 m outside the bounds |
| ORRA-1717_CompostDrum_Trestle | PASS | 10117 | 4 | 1.52 x 1.11 x 1.38 |  |
| ORRA-1718_FieldHut_OnWheels | PASS | 48946 | 18 | 3.39 x 2.34 x 3.32 |  |
| ORRA-1719_BackBasket_Pears | PASS | 41436 | 2 | 0.69 x 0.49 x 0.72 |  |
| ORRA-1720_HaySledge_RopedLoad | WARN | 27992 | 3 | 3.25 x 2.00 x 1.58 | WARN `texel_density`: M_BM_RopeFibre: 2.4x the density its 0.125 m tile implies |
| ORRA-2201_PlankBed_RainHood | WARN | 23321 | 3 | 2.84 x 2.00 x 1.51 | WARN `texel_density`: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies |
| ORRA-2202_HerbFan_PebbleSplash | PASS | 33611 | 8 | 2.88 x 2.06 x 0.93 |  |
| ORRA-2203_RidgeStrip_StandingWater | PASS | 16450 | 0 | 4.28 x 3.60 x 1.17 |  |
| ORRA-2203_RidgeStrip_StandingWater_Water | WARN | 2604 | 0 | 4.00 x 3.60 x 0.00 | WARN `pivot`: origin is 0.040 m outside the bounds |
| ORRA-2204_StubblePatch_StrawCauseway | PASS | 45828 | 0 | 3.06 x 3.00 x 0.28 |  |
| ORRA-2204_StubblePatch_StrawCauseway_Water | WARN | 1424 | 0 | 2.70 x 2.36 x 0.00 | WARN `pivot`: origin is 0.150 m outside the bounds |
| ORRA-2205_GrainRow_StormLaid | PASS | 47006 | 0 | 2.85 x 1.26 x 1.00 |  |
| ORRA-2206_YoungGrain_CrownedBeds | PASS | 28940 | 0 | 3.24 x 3.60 x 0.43 |  |
| ORRA-2206_YoungGrain_CrownedBeds_Water | WARN | 1200 | 0 | 3.00 x 3.60 x 0.00 | WARN `pivot`: origin is 0.075 m outside the bounds |
| ORRA-2207_LettuceRow_WaxedTunnel | WARN | 17778 | 1 | 2.01 x 1.12 x 0.65 | WARN `texel_density`: M_BM_RopeFibre: 3.93x the density its 0.125 m tile implies |
| ORRA-2207_LettuceRow_WaxedTunnel_End | WARN | 2200 | 1 | 0.87 x 1.02 x 0.70 | WARN `texel_density`: M_BM_RopeFibre: 3.33x the density its 0.125 m tile implies |
| ORRA-2208_BeanRack_SlantedRoof | WARN | 52316 | 6 | 2.92 x 2.29 x 2.74 | WARN `texel_density`: M_BM_RopeFibre: 3.49x the density its 0.125 m tile implies |
| ORRA-2209_CaneRow_RainCanopy | WARN | 21253 | 3 | 2.44 x 1.90 x 2.61 | WARN `uv_area`: 182 of 21253 triangles (0.86%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies |
| ORRA-2209_CaneRow_RainCanopy_End | WARN | 2072 | 2 | 1.29 x 1.12 x 2.60 | WARN `texel_density`: M_BM_RopeFibre: 3.11x the density its 0.125 m tile implies |
| ORRA-2210_YoungTree_StormGuys | WARN | 20687 | 5 | 3.56 x 3.19 x 2.83 | WARN `texel_density`: M_BM_RopeFibre: 2.9x the density its 0.125 m tile implies |
| ORRA-2211_RubbleChannel_Spillway | WARN | 24148 | 6 | 3.42 x 1.86 x 0.52 | WARN `texel_density`: M_BM_BarkFissured: 2.89x the density its 1.0 m tile implies |
| ORRA-2211_RubbleChannel_Spillway_Water | PASS | 1728 | 0 | 3.00 x 1.29 x 0.26 |  |
| ORRA-2212_RainCatcher_ShakeRoof | WARN | 44280 | 7 | 2.80 x 2.42 x 2.44 | WARN `texel_density`: M_BM_BarkFissured: 2.69x the density its 1.0 m tile implies |
| ORRA-2213_CrossRail_StoneFeet | PASS | 6269 | 4 | 2.17 x 1.24 x 1.25 |  |
| ORRA-2213_CrossRail_StoneFeet_End | PASS | 2280 | 1 | 0.33 x 1.24 x 1.25 |  |
| ORRA-2214_WattleFence_ThatchCap | PASS | 48444 | 3 | 2.10 x 1.22 x 1.33 |  |
| ORRA-2215_SillGate_StonePosts | WARN | 8179 | 3 | 3.90 x 1.02 x 1.93 | WARN `texel_density`: M_BM_BarkFissured: 3.12x the density its 1.0 m tile implies |
| ORRA-2215_SillGate_Leaf | WARN | 9114 | 1 | 2.88 x 0.18 x 1.20 | WARN `pivot`: origin is 0.020 m outside the bounds |
| ORRA-2216_SeedHouse_HalfBoarded | PASS | 83232 | 18 | 3.46 x 2.40 x 2.91 |  |
| ORRA-2216_SeedHouse_HalfBoarded_DoorLeaf | WARN | 4514 | 1 | 0.91 x 0.15 x 2.09 | WARN `pivot`: origin is 0.011 m outside the bounds |
| ORRA-2217_CompostBox_SlopedLid | PASS | 20256 | 2 | 2.13 x 1.55 x 2.05 |  |
| ORRA-2218_ToolShelter_TurfRoof | WARN | 78653 | 9 | 3.61 x 2.69 x 2.80 | WARN `texel_density`: M_BM_RopeFibre: 2.33x the density its 0.125 m tile implies; M_BM_BarkFissured: 2.67x the density its 1.0 m tile implies |
| ORRA-2219_FruitHamper_WaxedCover | WARN | 39256 | 2 | 1.16 x 0.68 x 0.61 | WARN `texel_density`: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies |
| ORRA-2220_BaleStack_Tarpaulin | WARN | 77760 | 6 | 2.69 x 2.41 x 1.36 | WARN `texel_density`: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies |
| ORRA-2701_KeyholeBed_NewBoards | PASS | 26619 | 3 | 3.21 x 2.33 x 1.61 |  |
| ORRA-2702_HerbBed_DryingRail | WARN | 60748 | 4 | 1.96 x 1.70 x 2.03 | WARN `texel_density`: M_BM_RopeFibre: 4.16x the density its 0.125 m tile implies |
| ORRA-2703_RidgeStrip_PotatoesLifted | WARN | 53270 | 3 | 4.25 x 3.60 x 1.17 | WARN `texel_density`: M_BM_RopeFibre: 4.93x the density its 0.125 m tile implies |
| ORRA-2704_StubbleField_HalfPloughed | PASS | 32612 | 0 | 3.05 x 3.00 x 0.24 |  |
| ORRA-2704_StubbleField_HandPlough | PASS | 5216 | 3 | 2.80 x 0.65 x 0.95 |  |
| ORRA-2705_GrainRow_LastSheaves | WARN | 50764 | 1 | 3.14 x 1.51 x 1.21 | WARN `texel_density`: M_BM_RopeFibre: 3.01x the density its 0.125 m tile implies<br>WARN `degenerate_triangles`: 2 of 50764 triangles have (near) zero area |
| ORRA-2706_YoungGrain_NettedGap | PASS | 15340 | 0 | 2.62 x 0.94 x 1.08 |  |
| ORRA-2707_CabbageRow_CutHeads | WARN | 17319 | 1 | 2.13 x 1.61 x 0.54 | WARN `uv_area`: 196 of 17319 triangles (1.13%) have no UV area |
| ORRA-2708_BeanRail_DryBunches | WARN | 38166 | 4 | 3.03 x 1.56 x 2.15 | WARN `texel_density`: M_BM_RopeFibre: 3.57x the density its 0.125 m tile implies |
| ORRA-2709_CaneRow_PrunedFans | WARN | 39052 | 5 | 3.02 x 1.56 x 1.98 | WARN `texel_density`: M_BM_RopeFibre: 3.18x the density its 0.125 m tile implies |
| ORRA-2710_OldTree_BoltedSplints | PASS | 16879 | 5 | 2.66 x 1.83 x 3.32 |  |
| ORRA-2711_LogFlume_BoxedRepair | WARN | 25000 | 5 | 3.12 x 0.99 x 1.26 | WARN `texel_density`: M_BM_Moss: 0.463x the density its 1.0 m tile implies; M_BM_BarkFissured: 3.14x the density its 1.0 m tile implies |
| ORRA-2711_LogFlume_BoxedRepair_Water | WARN | 480 | 0 | 3.12 x 0.37 x 0.07 | WARN `pivot`: origin is 0.786 m outside the bounds<br>WARN `texel_density`: M_BM_WaterFilm: 2.98x the density its 1.0 m tile implies |
| ORRA-2712_TroughPlanted_NewSpout | WARN | 26337 | 3 | 3.18 x 1.15 x 1.18 | WARN `texel_density`: M_BM_BarkFissured: 3.05x the density its 1.0 m tile implies |
| ORRA-2713_ZigzagRails_NewLengths | PASS | 8215 | 2 | 3.80 x 1.08 x 1.64 |  |
| ORRA-2713_ZigzagRails_NewLengths_End | WARN | 2141 | 1 | 0.54 x 0.58 x 1.64 | WARN `pivot`: origin is 0.131 m outside the bounds |
| ORRA-2714_WattleFence_PeeledPatch | WARN | 34273 | 2 | 2.00 x 1.34 x 1.51 | WARN `texel_density`: M_BM_RopeFibre: 3.69x the density its 0.125 m tile implies |
| ORRA-2715_BattenGate_Posts | PASS | 4822 | 3 | 4.09 x 0.99 x 2.60 |  |
| ORRA-2715_BattenGate_Leaf | PASS | 10724 | 3 | 2.85 x 0.19 x 1.74 |  |
| ORRA-2716_PitGlass_SashesOff | WARN | 69481 | 8 | 4.32 x 2.51 x 1.83 | WARN `texel_density`: M_BM_BarkFissured: 3.07x the density its 1.0 m tile implies |
| ORRA-2717_CompostBay_SieveHeap | WARN | 33416 | 5 | 3.14 x 3.59 x 1.33 | WARN `texel_density`: M_BM_BarkFissured: 2.76x the density its 1.0 m tile implies |
| ORRA-2717_CompostBay_Barrow | PASS | 6840 | 4 | 1.90 x 0.82 x 1.42 |  |
| ORRA-2718_ToolStore_AFrame | WARN | 47228 | 6 | 3.70 x 2.50 x 2.65 | WARN `texel_density`: M_BM_RopeFibre: 2.46x the density its 0.125 m tile implies; M_BM_BarkFissured: 2.86x the density its 1.0 m tile implies |
| ORRA-2719_BasketStack_Mended | PASS | 85808 | 5 | 2.12 x 1.21 x 1.41 |  |
| ORRA-2720_HayRolls_PoleBed | WARN | 51320 | 4 | 4.45 x 2.06 x 2.61 | WARN `texel_density`: M_BM_RopeFibre: 3.11x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_OtherQuarry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Tuber`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick_Weathered`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw_Seasoned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas_DyedRust`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas_Oiled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked_GreenHusk`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WillowRod_Living`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
