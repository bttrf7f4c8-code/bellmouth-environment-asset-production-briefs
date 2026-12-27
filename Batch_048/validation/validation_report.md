# Validation: Batch_048

83 assets re-imported in Blender 5.2.6 LTS: **59 pass, 24 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1601_SeaRoad_DiagonalGutter | PASS | 47530 | 5 | 4.00 x 4.00 x 0.19 |  |
| ORRA-1602_FlagWalk_PiercedSpine | PASS | 13258 | 3 | 2.00 x 2.00 x 0.15 |  |
| ORRA-1603_WetCrossing_DryTable | PASS | 38284 | 5 | 4.00 x 4.00 x 0.29 |  |
| ORRA-1604_GravelLane_RubbleDrain | PASS | 44316 | 2 | 4.00 x 4.13 x 0.46 |  |
| ORRA-1604_GravelLane_RubbleDrain_End | PASS | 39084 | 4 | 4.00 x 4.17 x 0.54 |  |
| ORRA-1605_EarthPath_FascineBank | PASS | 17058 | 3 | 2.29 x 3.11 x 0.90 |  |
| ORRA-1606_WetSteps_SideRunnel | WARN | 51909 | 4 | 3.33 x 2.56 x 2.73 | WARN `texel_density`: M_BM_BarkFissured: 3.01x the density its 1.0 m tile implies |
| ORRA-1607_KerbCurve_ScupperR3 | PASS | 3860 | 16 | 2.47 x 1.37 x 0.34 |  |
| ORRA-1607_ScupperKerb_Straight2m | PASS | 2988 | 4 | 2.00 x 0.50 x 0.34 |  |
| ORRA-1608_CornerKerb_GullyMouth | PASS | 3004 | 8 | 1.56 x 1.56 x 0.77 |  |
| ORRA-1609_CurbCut_BridgedGutter | PASS | 15510 | 12 | 2.40 x 1.70 x 0.35 |  |
| ORRA-1610_VeeChannel_SiltPot | PASS | 8626 | 10 | 2.00 x 1.28 x 0.34 |  |
| ORRA-1610_VeeChannel_Plain2m | PASS | 6069 | 4 | 2.00 x 1.31 x 0.35 |  |
| ORRA-1611_DrainGrate_DomeGully | PASS | 5000 | 2 | 0.75 x 0.75 x 0.27 |  |
| ORRA-1612_Outfall_TideFlap | WARN | 52362 | 8 | 3.85 x 2.79 x 3.14 | WARN `texel_density`: M_BM_BarkFissured: 2.96x the density its 1.0 m tile implies |
| ORRA-1612_Outfall_TideFlap_Flap | PASS | 4056 | 1 | 0.97 x 0.18 x 1.07 |  |
| ORRA-1612_Outfall_TideFlap_Chain | PASS | 6720 | 1 | 0.05 x 0.41 x 1.63 |  |
| ORRA-1613_SeaWall_CurledCoping | PASS | 9840 | 4 | 2.00 x 1.14 x 1.60 |  |
| ORRA-1613_SeaWall_EndPier | PASS | 17184 | 3 | 1.13 x 1.36 x 2.22 |  |
| ORRA-1614_HarbourWall_WaterStair | WARN | 53960 | 12 | 4.05 x 2.69 x 3.51 | WARN `texel_density`: M_BM_BarkFissured: 2.97x the density its 1.0 m tile implies<br>WARN `seam_x`: 4 of 673 capped seam vertices are more than 1 mm from the opposite edge (worst 141.7 mm): ends are closed, so a visible step, not a hole |
| ORRA-1614_HarbourWall_Plain2m | WARN | 22152 | 3 | 2.04 x 1.62 x 3.51 | WARN `texel_density`: M_BM_BarkFissured: 2.8x the density its 1.0 m tile implies<br>WARN `seam_x`: all 3 open seam vertices lie within 1 mm of the opposite edge; 4 of 821 capped seam vertices are more than 1 mm from the opposite edge (worst 97.1 mm): ends are closed, so a visible step, not a hole |
| ORRA-1615_SplashWalk_LongSlats | WARN | 19916 | 3 | 2.00 x 2.34 x 3.15 | WARN `seam_x`: all 30 open seam vertices lie within 1 mm of the opposite edge; 13 of 31 capped seam vertices are more than 1 mm from the opposite edge (worst 145.6 mm): ends are closed, so a visible step, not a hole |
| ORRA-1616_TideCauseway_ThreeMouths | PASS | 85306 | 19 | 6.04 x 3.49 x 3.40 |  |
| ORRA-1617_ChainBridge_GratingDeck | PASS | 56368 | 33 | 12.90 x 2.69 x 3.83 |  |
| ORRA-1618_StormPorch_BarrelRoof | PASS | 47892 | 6 | 2.42 x 3.49 x 3.81 |  |
| ORRA-1618_StormPorch_BarrelBay2m | WARN | 20392 | 4 | 2.00 x 3.39 x 3.52 | WARN `seam_x`: all 24 open seam vertices lie within 1 mm of the opposite edge; 73 of 335 capped seam vertices are more than 1 mm from the opposite edge (worst 442.6 mm): ends are closed, so a visible step, not a hole |
| ORRA-1619_Hairpin_RockGutter | WARN | 85751 | 20 | 5.62 x 4.85 x 2.93 | WARN `texel_density`: M_BM_BarkFissured: 2.96x the density its 1.0 m tile implies |
| ORRA-1620_HarbourStair_LandingDrain | PASS | 76214 | 8 | 4.33 x 4.34 x 3.26 |  |
| ORRA-2101_BendRoad_R6_Left | PASS | 15438 | 6 | 4.00 x 4.54 x 0.47 |  |
| ORRA-2101_BendRoad_R6_Right | PASS | 15438 | 6 | 4.00 x 4.54 x 0.47 |  |
| ORRA-2101_SlopeRoad_Foot2m | PASS | 9934 | 3 | 2.00 x 4.00 x 0.30 |  |
| ORRA-2101_SlopeRoad_Crest2m | PASS | 9934 | 3 | 2.00 x 4.00 x 0.30 |  |
| ORRA-2102_LapFlags_Grade10 | PASS | 5610 | 2 | 2.00 x 1.49 x 0.46 |  |
| ORRA-2103_SlopeCrossing_LevelTable | PASS | 33918 | 5 | 4.00 x 4.00 x 0.41 |  |
| ORRA-2104_SidehillLane_CutAndFill | WARN | 41724 | 6 | 4.00 x 5.85 x 3.12 | WARN `texel_density`: M_BM_BarkFissured: 2.71x the density its 1.0 m tile implies |
| ORRA-2105_FootPath_RootLadder | PASS | 14084 | 2 | 2.47 x 3.29 x 1.33 |  |
| ORRA-2106_QuarterTurn_WindingSteps | WARN | 33504 | 14 | 3.80 x 3.88 x 2.62 | WARN `texel_density`: M_BM_BarkFissured: 2.72x the density its 1.0 m tile implies |
| ORRA-2107_KerbCurve_RisingInner | PASS | 1472 | 4 | 2.07 x 0.69 x 0.57 |  |
| ORRA-2107_KerbCurve_RisingOuter | PASS | 2756 | 6 | 3.99 x 1.20 x 0.57 |  |
| ORRA-2108_CornerKerb_FanSteps | PASS | 6828 | 5 | 2.26 x 2.26 x 0.73 |  |
| ORRA-2108_HighKerb_Straight2m | PASS | 3600 | 1 | 2.00 x 0.23 x 0.66 |  |
| ORRA-2108_HighKerb_RunOut | PASS | 7456 | 1 | 4.50 x 0.23 x 0.66 |  |
| ORRA-2109_CurbCut_AlongTheKerb | PASS | 19874 | 4 | 4.00 x 1.36 x 0.43 |  |
| ORRA-2110_StepChannel_Cascade | PASS | 11573 | 3 | 2.00 x 0.61 x 0.54 |  |
| ORRA-2111_CrossGrate_FullWidth | PASS | 17292 | 1 | 0.60 x 4.00 x 0.46 |  |
| ORRA-2112_Culvert_DropInlet | WARN | 47956 | 10 | 3.18 x 3.78 x 2.29 | WARN `texel_density`: M_BM_BarkFissured: 3.04x the density its 1.0 m tile implies |
| ORRA-2113_RakeWall_SteppedCoping | WARN | 10876 | 3 | 2.05 x 0.58 x 1.41 | WARN `texel_density`: M_BM_BarkFissured: 3.72x the density its 1.0 m tile implies |
| ORRA-2113_RakeWall_EndPillar | PASS | 8856 | 2 | 0.75 x 0.75 x 2.14 |  |
| ORRA-2114_TerraceWall_ThreeBeds | PASS | 60276 | 15 | 4.00 x 2.67 x 3.49 |  |
| ORRA-2115_TrestleRamp_Cleated | PASS | 17916 | 3 | 3.00 x 2.60 x 1.74 |  |
| ORRA-2115_TrestleRamp_Bent | WARN | 4976 | 1 | 0.47 x 2.89 x 2.52 | WARN `pivot`: origin is 0.215 m outside the bounds |
| ORRA-2116_RampantBridge_Steps | WARN | 94751 | 21 | 6.05 x 2.94 x 4.07 | WARN `texel_density`: M_BM_BarkFissured: 3.26x the density its 1.0 m tile implies |
| ORRA-2117_SlopeBridge_RungDeck | PASS | 46236 | 37 | 13.07 x 2.71 x 4.97 |  |
| ORRA-2118_HillGate_SteppedRoofs | PASS | 77490 | 14 | 3.15 x 3.44 x 4.27 |  |
| ORRA-2118_HillGate_Bay | PASS | 25312 | 5 | 1.39 x 3.04 x 3.67 |  |
| ORRA-2119_Hairpin_Bastion | PASS | 81461 | 30 | 3.89 x 5.19 x 3.89 |  |
| ORRA-2120_ForkStair_TwinFlights | WARN | 93134 | 13 | 4.27 x 8.36 x 3.40 | WARN `texel_density`: M_BM_BarkFissured: 2.55x the density its 1.0 m tile implies |
| ORRA-2601_CobbleRoad_TrenchAndPatch | WARN | 56699 | 1 | 4.00 x 4.00 x 0.09 | WARN `seam_y`: 2 of 584 open seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm); 1 of 19 capped seam vertices are more than 1 mm from the opposite edge (worst 2.2 mm): ends are closed, so a visible step, not a hole |
| ORRA-2601_CobbleRoad_LooseSetts | PASS | 9288 | 1 | 1.67 x 1.34 x 0.48 |  |
| ORRA-2602_FlagPath_CrampedFlags | PASS | 14612 | 1 | 2.00 x 2.00 x 0.09 |  |
| ORRA-2602_FlagPath_SpareFlags | PASS | 5568 | 2 | 1.53 x 1.09 x 0.52 |  |
| ORRA-2603_SettCrossing_FilledRails | PASS | 35859 | 1 | 4.00 x 4.00 x 0.14 |  |
| ORRA-2604_GravelLane_FilledHoles | PASS | 42151 | 1 | 4.14 x 4.00 x 0.24 |  |
| ORRA-2605_EarthPath_BoardedMud | WARN | 17324 | 2 | 2.00 x 2.00 x 0.28 | WARN `seam_x`: 1 of 163 open seam vertices are more than 1 mm from the opposite edge (worst 2.0 mm); all 9 capped seam vertices lie within 1 mm of the opposite edge |
| ORRA-2606_MendedSteps_OddTreads | PASS | 35577 | 4 | 2.15 x 2.46 x 1.23 |  |
| ORRA-2607_KerbCurve_OddStonesR2 | PASS | 6880 | 4 | 1.53 x 0.74 x 0.34 |  |
| ORRA-2607_KerbRun_OddStones2m | PASS | 4352 | 1 | 2.00 x 0.18 x 0.33 |  |
| ORRA-2608_CornerKerb_StrappedQuoin | PASS | 5384 | 3 | 1.18 x 1.18 x 0.32 |  |
| ORRA-2609_CurbCut_PlatedRamp | PASS | 22188 | 2 | 2.40 x 1.94 x 0.32 |  |
| ORRA-2610_Channel_PipeSplice | PASS | 11851 | 6 | 2.00 x 0.51 x 0.19 |  |
| ORRA-2611_DrainGrate_RivetedHalf | PASS | 8624 | 1 | 0.82 x 0.50 x 0.35 |  |
| ORRA-2612_Culvert_ProppedArch | WARN | 70363 | 8 | 4.22 x 3.55 x 2.66 | WARN `texel_density`: M_BM_BarkFissured: 3.22x the density its 1.0 m tile implies |
| ORRA-2613_LowWall_BrickBreach | WARN | 15784 | 1 | 2.00 x 0.53 x 1.09 | WARN `texel_density`: M_BM_BarkFissured: 3.65x the density its 1.0 m tile implies |
| ORRA-2614_TerraceWall_TiePlates | WARN | 36099 | 3 | 4.00 x 1.44 x 3.53 | WARN `texel_density`: M_BM_BarkFissured: 2.72x the density its 1.0 m tile implies |
| ORRA-2614_TerraceWall_RakingShore | PASS | 5532 | 1 | 0.53 x 2.13 x 2.95 |  |
| ORRA-2615_Boardwalk_OddBoards | WARN | 19978 | 5 | 2.00 x 2.10 x 2.80 | WARN `seam_x`: 11 of 27 capped seam vertices are more than 1 mm from the opposite edge (worst 130.9 mm): ends are closed, so a visible step, not a hole |
| ORRA-2615_Boardwalk_BoardStack | PASS | 6576 | 2 | 2.15 x 0.94 x 0.35 |  |
| ORRA-2616_Footbridge_IronMiddle | WARN | 93965 | 13 | 6.05 x 3.06 x 3.03 | WARN `texel_density`: M_BM_BarkFissured: 3.01x the density its 1.0 m tile implies |
| ORRA-2617_RopeDeck_ProppedSpan | PASS | 77100 | 27 | 11.63 x 3.01 x 4.25 |  |
| ORRA-2618_CoveredBridge_HalfReroofed | PASS | 63268 | 11 | 2.88 x 5.73 x 5.38 |  |
| ORRA-2618_CoveredBridge_ReroofedBay2m | WARN | 52064 | 9 | 2.00 x 4.75 x 5.37 | WARN `seam_x`: 77 of 77 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole |
| ORRA-2619_Hairpin_SlumpCrib | WARN | 86950 | 18 | 4.33 x 4.24 x 3.36 | WARN `texel_density`: M_BM_BarkFissured: 2.9x the density its 1.0 m tile implies |
| ORRA-2620_StairLanding_TimberFlight | WARN | 64999 | 12 | 4.43 x 3.18 x 2.59 | WARN `texel_density`: M_BM_BarkFissured: 3.09x the density its 1.0 m tile implies |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointCalm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_GreyBed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_OtherQuarry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick_Weathered`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw_Seasoned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SettCalm`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SettCalm_Renewed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
