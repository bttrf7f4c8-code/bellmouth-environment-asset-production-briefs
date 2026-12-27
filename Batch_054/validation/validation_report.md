# Validation: Batch_054

74 assets re-imported in Blender 5.2.6 LTS: **65 pass, 9 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1741_AlcoveFountain_SlateHood | PASS | 46028 | 8 | 3.00 x 2.08 x 3.56 |  |
| ORRA-1742_PumpShelter_LeanTo | PASS | 13340 | 10 | 2.24 x 2.22 x 2.67 |  |
| ORRA-1742_PumpShelter_Lever | PASS | 880 | 0 | 0.04 x 0.89 x 0.63 |  |
| ORRA-1743_WellHouse_HatchGable | PASS | 42622 | 10 | 2.50 x 2.65 x 2.91 |  |
| ORRA-1744_JarRack_TiledHood | PASS | 16880 | 7 | 1.79 x 0.84 x 2.24 |  |
| ORRA-1745_CisternHouse_TapPorch | PASS | 62264 | 8 | 4.14 x 4.09 x 3.61 |  |
| ORRA-1746_WaterTower_BoardedIn | PASS | 27088 | 4 | 3.37 x 3.41 x 6.14 |  |
| ORRA-1747_CasedPipe_Straight2m | PASS | 14798 | 2 | 2.00 x 0.47 x 0.63 |  |
| ORRA-1748_CasedPipe_Elbow90 | PASS | 4460 | 4 | 0.59 x 0.59 x 0.69 |  |
| ORRA-1749_CasedPipe_ValveKiosk | PASS | 9032 | 7 | 1.00 x 1.34 x 1.38 |  |
| ORRA-1750_RainButt_SlattedBooth | PASS | 11094 | 4 | 1.22 x 1.26 x 2.67 |  |
| ORRA-1751_CoveredGutter_LeafGuard2m | PASS | 2796 | 0 | 2.00 x 0.24 x 0.28 |  |
| ORRA-1751_CoveredGutter_SettlingBox | PASS | 4536 | 0 | 0.63 x 0.34 x 1.43 |  |
| ORRA-1752_ShroudRotor_GableHood | PASS | 8694 | 2 | 1.90 x 0.70 x 2.21 |  |
| ORRA-1752_ShroudRotor_Fan | PASS | 2866 | 0 | 1.16 x 0.19 x 1.16 |  |
| ORRA-1753_WindTurret_LouvredHouse | PASS | 41558 | 12 | 2.76 x 3.02 x 6.22 |  |
| ORRA-1753_WindTurret_Drum | PASS | 3904 | 0 | 1.71 x 1.71 x 1.72 |  |
| ORRA-1754_SunBench_GlazedLeanTo | PASS | 14352 | 1 | 2.33 x 1.33 x 2.14 |  |
| ORRA-1755_CanopyLamp_TwinEave | PASS | 5222 | 3 | 1.70 x 1.01 x 3.67 |  |
| ORRA-1756_PenticeLantern_ShingleHood | PASS | 3934 | 3 | 1.08 x 0.70 x 1.16 |  |
| ORRA-1757_MeterAlcove_TiledPent | PASS | 21926 | 7 | 2.24 x 0.90 x 2.62 |  |
| ORRA-1758_SwingBin_CopperHood | PASS | 3804 | 2 | 0.68 x 0.57 x 1.26 |  |
| ORRA-1758_SwingBin_Flap | PASS | 302 | 0 | 0.43 x 0.04 x 0.12 |  |
| ORRA-1759_CulvertMouth_CoveredChannel | PASS | 25360 | 18 | 3.02 x 3.59 x 2.27 |  |
| ORRA-1760_FilterShed_Verandah | PASS | 39516 | 12 | 4.95 x 4.68 x 4.10 |  |
| ORRA-2241_QuayFountain_WaveWornBlock | PASS | 24260 | 4 | 2.50 x 1.98 x 1.90 |  |
| ORRA-2242_QuayPump_StoneJacket | PASS | 23530 | 9 | 2.20 x 1.82 x 1.84 |  |
| ORRA-2242_QuayPump_Lever | WARN | 2224 | 0 | 0.06 x 0.99 x 0.30 | WARN `texel_density`: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies |
| ORRA-2243_DuneWell_WindWall | WARN | 40888 | 7 | 2.93 x 2.78 x 2.05 | WARN `texel_density`: M_BM_RopeFibre: 2.84x the density its 0.125 m tile implies |
| ORRA-2244_NettedJar_StoneCradle | WARN | 19554 | 2 | 1.35 x 1.42 x 1.60 | WARN `texel_density`: M_BM_RopeFibre: 2.89x the density its 0.125 m tile implies |
| ORRA-2245_HeadlandCistern_SlabDome | PASS | 25534 | 3 | 3.95 x 4.14 x 2.46 |  |
| ORRA-2246_QuayTank_HoseArm | PASS | 11290 | 5 | 3.10 x 2.10 x 2.69 |  |
| ORRA-2246_QuayTank_Arm | PASS | 3722 | 0 | 0.20 x 1.98 x 1.64 |  |
| ORRA-2247_StavePipe_Straight2m | PASS | 12532 | 4 | 2.00 x 0.53 x 0.45 |  |
| ORRA-2248_StavePipe_ThrustBend90 | PASS | 5960 | 2 | 0.82 x 0.82 x 0.61 |  |
| ORRA-2249_TideValve_Chest | PASS | 7295 | 3 | 1.03 x 0.60 x 0.69 |  |
| ORRA-2250_LashedCask_CanvasFunnel | WARN | 16014 | 3 | 2.69 x 1.91 x 2.56 | WARN `texel_density`: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies |
| ORRA-2251_DugoutGutter_2m | PASS | 3202 | 0 | 2.00 x 0.27 x 0.21 |  |
| ORRA-2251_DugoutGutter_EndSpout | PASS | 6650 | 0 | 1.03 x 0.27 x 1.33 |  |
| ORRA-2252_ReefedRotor_WallSpar | WARN | 5170 | 2 | 1.24 x 0.60 x 2.10 | WARN `texel_density`: M_BM_RopeFibre: 2.25x the density its 0.125 m tile implies |
| ORRA-2252_ReefedRotor_Sails | WARN | 12212 | 0 | 1.96 x 0.45 x 2.01 | WARN `texel_density`: M_BM_RopeFibre: 3.39x the density its 0.125 m tile implies |
| ORRA-2253_DrumTurbine_StoneBase | PASS | 9080 | 7 | 1.65 x 1.76 x 2.11 |  |
| ORRA-2253_DrumTurbine_Rotor | PASS | 4352 | 0 | 1.24 x 1.24 x 1.45 |  |
| ORRA-2254_SaltGlassFrame_StoneWeights | PASS | 12454 | 5 | 2.46 x 1.69 x 1.06 |  |
| ORRA-2255_QuayLamp_FenderPost | PASS | 8336 | 5 | 1.41 x 1.78 x 3.46 |  |
| ORRA-2256_LeeLantern_WindShield | PASS | 4644 | 1 | 0.59 x 0.59 x 1.02 |  |
| ORRA-2257_QuaySwitchChest_OnPiers | PASS | 10126 | 3 | 1.77 x 0.79 x 1.37 |  |
| ORRA-2258_NetBin_StoneFoot | WARN | 15712 | 3 | 0.64 x 0.75 x 1.48 | WARN `texel_density`: M_BM_RopeFibre: 3.64x the density its 0.125 m tile implies |
| ORRA-2259_SeaOutfall_FlapGate | PASS | 42388 | 6 | 2.82 x 2.25 x 2.43 |  |
| ORRA-2259_SeaOutfall_Flap | PASS | 4310 | 0 | 0.74 x 0.16 x 0.92 |  |
| ORRA-2260_TarredFilterShed_RopedRoof | PASS | 41026 | 17 | 3.35 x 3.34 x 3.42 |  |
| ORRA-2741_HexFountain_TwoNewSlabs | PASS | 7056 | 8 | 3.57 x 3.13 x 2.20 |  |
| ORRA-2742_BoardedPump_NewCheeks | PASS | 4826 | 3 | 1.24 x 1.62 x 1.65 |  |
| ORRA-2742_BoardedPump_Lever | PASS | 1496 | 0 | 0.22 x 1.14 x 0.38 |  |
| ORRA-2743_OldWell_SplicedPosts | PASS | 20898 | 13 | 2.75 x 2.50 x 3.07 |  |
| ORRA-2744_StapledJar_IronCradle | PASS | 11120 | 3 | 1.11 x 1.11 x 1.72 |  |
| ORRA-2745_OldCistern_RebuiltCorner | PASS | 32856 | 3 | 3.33 x 2.90 x 1.97 |  |
| ORRA-2746_OldTank_NewStaves | PASS | 17314 | 10 | 3.89 x 3.23 x 4.59 |  |
| ORRA-2747_MendedPipe_SleeveStraight2m | PASS | 4510 | 2 | 2.00 x 0.24 x 0.31 |  |
| ORRA-2748_MendedPipe_RivetedElbow90 | PASS | 3406 | 2 | 0.40 x 0.40 x 0.31 |  |
| ORRA-2749_MendedPipe_ValveBypass | PASS | 6486 | 4 | 1.00 x 0.46 x 0.57 |  |
| ORRA-2750_OldBarrel_NewHoops | PASS | 10466 | 2 | 0.91 x 1.28 x 2.34 |  |
| ORRA-2751_MendedGutter_ThreeLengths2m | PASS | 5042 | 0 | 2.00 x 0.21 x 0.24 |  |
| ORRA-2752_OddBladeRotor_Yoke | PASS | 2868 | 2 | 0.68 x 0.40 x 1.62 |  |
| ORRA-2752_OddBladeRotor_Wheel | PASS | 4227 | 0 | 1.56 x 0.17 x 1.56 |  |
| ORRA-2753_PostMill_NewWeatherboards | PASS | 36296 | 15 | 3.23 x 5.02 x 5.98 |  |
| ORRA-2753_PostMill_Sails | WARN | 6296 | 0 | 4.43 x 0.46 x 4.43 | WARN `texel_density`: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies |
| ORRA-2754_OldSunFrame_OddPanes | PASS | 4508 | 3 | 2.08 x 1.59 x 2.01 |  |
| ORRA-2755_SleevedLamp_NewShaft | PASS | 6008 | 4 | 0.73 x 0.57 x 4.07 |  |
| ORRA-2756_OldLantern_NewPanels | WARN | 3526 | 2 | 0.34 x 0.51 x 0.73 | WARN `pivot`: origin is 0.088 m outside the bounds |
| ORRA-2757_BrickCabinet_OddDoors | PASS | 9058 | 2 | 1.96 x 0.72 x 2.07 |  |
| ORRA-2758_OldBin_NewSlats | PASS | 6830 | 4 | 0.68 x 0.69 x 1.45 |  |
| ORRA-2759_OldOutfall_NewLintel | PASS | 22200 | 10 | 2.60 x 2.59 x 1.77 |  |
| ORRA-2760_OldFilterShed_NewPanels | PASS | 41090 | 7 | 4.34 x 3.22 x 3.28 |  |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BrickCoursed`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BrickFace`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrickFace_Replaced`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CopperPipe_Replaced`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FallingWater`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborTimberBleached`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborWeed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SignalRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Replaced`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Tarred`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
