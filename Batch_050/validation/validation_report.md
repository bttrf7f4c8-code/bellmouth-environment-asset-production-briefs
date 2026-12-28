# Validation: Batch_050

69 assets re-imported in Blender 5.2.6 LTS: **57 pass, 12 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1621_SeepCliff_8m | PASS | 325971 | 18 | 8.00 x 4.17 x 6.46 |  |
| ORRA-1622_DripBasalt_HangingColumns | PASS | 249402 | 5 | 6.66 x 4.70 x 3.94 |  |
| ORRA-1623_DripBoulder_Undercut | PASS | 119494 | 2 | 4.30 x 3.40 x 1.88 |  |
| ORRA-1624_TrickleStones_HalfSunk | PASS | 88544 | 6 | 2.70 x 2.00 x 0.46 |  |
| ORRA-1625_MossTalus_ToeSpring | PASS | 211760 | 17 | 9.52 x 6.16 x 3.43 |  |
| ORRA-1625_MossTalus_BlockA | PASS | 18461 | 1 | 1.16 x 1.35 x 1.03 |  |
| ORRA-1625_MossTalus_BlockB | PASS | 11351 | 1 | 1.06 x 1.06 x 0.71 |  |
| ORRA-1625_MossTalus_BlockC | PASS | 4356 | 1 | 0.59 x 0.64 x 0.42 |  |
| ORRA-1626_SlumpedBank_6m | PASS | 113522 | 64 | 6.00 x 4.00 x 2.83 |  |
| ORRA-1627_TufaLedge_CurtainAndPillar | PASS | 317034 | 80 | 6.59 x 5.44 x 3.97 |  |
| ORRA-1628_SpringCave_DryStep | PASS | 283894 | 85 | 8.00 x 7.49 x 6.46 |  |
| ORRA-1629_WeepShelter_FourBasins | PASS | 215382 | 70 | 7.62 x 5.37 x 3.89 |  |
| ORRA-1630_SoakedTerrace_8m | WARN | 152761 | 52 | 8.00 x 4.56 x 2.47 | WARN `seam_x`: all 48 open seam vertices lie within 1 mm of the opposite edge; 1 of 595 capped seam vertices are more than 1 mm from the opposite edge (worst 10.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-1631_BogMound_PeatHags | PASS | 153298 | 56 | 7.98 x 6.95 x 1.30 |  |
| ORRA-1632_WetSlab_Runnels | PASS | 88514 | 45 | 5.51 x 4.79 x 1.48 |  |
| ORRA-1633_SeepShingle_8m | WARN | 192690 | 56 | 8.00 x 4.00 x 0.89 | WARN `loose_geometry`: 6 loose vertices, 0 loose edges |
| ORRA-1634_PipedBank_RootCurtain | PASS | 122898 | 4 | 6.00 x 3.91 x 1.88 |  |
| ORRA-1635_PittedClay_4m | PASS | 137952 | 1 | 4.00 x 4.00 x 0.15 |  |
| ORRA-1636_SpringMarsh_SedgeHumps | PASS | 204402 | 56 | 6.95 x 6.96 x 0.73 |  |
| ORRA-1637_UndercutShelf_PoolRow | WARN | 123118 | 56 | 8.00 x 5.04 x 1.34 | WARN `loose_geometry`: 2 loose vertices, 0 loose edges |
| ORRA-1638_SeepGully_SteppedNotch | PASS | 147009 | 56 | 6.00 x 4.79 x 3.85 |  |
| ORRA-1639_TerraceStream_FiveSills | PASS | 105658 | 75 | 6.00 x 4.13 x 2.42 |  |
| ORRA-1640_HangingValley_600m | PASS | 24736 | 0 | 600.00 x 409.03 x 121.73 |  |
| ORRA-2121_HoneycombCliff_8m | PASS | 200266 | 16 | 8.00 x 4.16 x 6.46 |  |
| ORRA-2122_OnionBasalt_ShellCores | PASS | 217302 | 8 | 4.91 x 3.65 x 2.43 |  |
| ORRA-2123_HollowBoulder_SeatNiche | PASS | 94426 | 5 | 3.56 x 2.86 x 2.61 |  |
| ORRA-2124_SplitStones_SunCracked | PASS | 115309 | 10 | 1.95 x 1.63 x 0.71 |  |
| ORRA-2125_GravelChute_AnimalTracks | PASS | 145192 | 60 | 6.61 x 5.80 x 4.47 |  |
| ORRA-2125_GravelChute_BlockA | PASS | 13436 | 1 | 1.00 x 1.26 x 0.65 |  |
| ORRA-2125_GravelChute_BlockB | PASS | 7564 | 1 | 0.86 x 0.79 x 0.38 |  |
| ORRA-2125_GravelChute_BlockC | PASS | 5542 | 1 | 0.55 x 0.51 x 0.23 |  |
| ORRA-2126_NestHoleBank_6m | PASS | 137730 | 44 | 6.00 x 4.00 x 2.84 |  |
| ORRA-2127_TableRock_OnStem | PASS | 126442 | 4 | 4.61 x 3.66 x 3.56 |  |
| ORRA-2128_WindowCave_RaisedChamber | PASS | 223082 | 79 | 8.00 x 6.04 x 6.46 |  |
| ORRA-2129_ArchShelter_RockBench | PASS | 221040 | 67 | 9.03 x 5.68 x 4.16 |  |
| ORRA-2130_TrackTerrace_Zigzag | WARN | 106086 | 53 | 8.00 x 4.53 x 2.44 | WARN `seam_x`: all 48 open seam vertices lie within 1 mm of the opposite edge; 1 of 595 capped seam vertices are more than 1 mm from the opposite edge (worst 10.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-2131_BareMound_StoneStripes | PASS | 123436 | 56 | 8.00 x 6.96 x 1.38 |  |
| ORRA-2132_SheetSlab_PeelingDome | WARN | 177058 | 45 | 6.60 x 5.19 x 1.27 | WARN `degenerate_triangles`: 3 of 177058 triangles have (near) zero area<br>WARN `loose_geometry`: 40 loose vertices, 0 loose edges<br>WARN `duplicate_faces`: 2 triangles duplicate another one in the same place |
| ORRA-2133_HighShingle_SandFan | WARN | 140627 | 56 | 8.00 x 4.00 x 1.32 | WARN `loose_geometry`: 6 loose vertices, 0 loose edges |
| ORRA-2134_CrustedBank_RootArches | PASS | 103166 | 4 | 6.01 x 3.90 x 2.41 |  |
| ORRA-2135_CurledClay_4m | WARN | 83615 | 1 | 4.00 x 4.00 x 0.31 | WARN `seam_x`: all 625 open seam vertices lie within 1 mm of the opposite edge; 1 of 581 capped seam vertices are more than 1 mm from the opposite edge (worst 1.5 mm): ends are closed, so a visible step, not a hole<br>WARN `seam_y`: all 592 open seam vertices lie within 1 mm of the opposite edge; 1 of 579 capped seam vertices are more than 1 mm from the opposite edge (worst 4.2 mm): ends are closed, so a visible step, not a hole |
| ORRA-2136_DriedHollow_FiveRings | PASS | 122392 | 56 | 7.00 x 7.00 x 1.01 |  |
| ORRA-2137_SaltPanShelf_8m | WARN | 100936 | 56 | 8.00 x 5.03 x 1.35 | WARN `loose_geometry`: 2 loose vertices, 0 loose edges |
| ORRA-2138_CapStoneGully_FourPillars | PASS | 127624 | 12 | 6.00 x 4.79 x 3.83 |  |
| ORRA-2139_RockRibTerrace_End | PASS | 76884 | 69 | 6.00 x 4.12 x 3.42 |  |
| ORRA-2140_SunlitRidge_FourStacks | PASS | 24960 | 0 | 600.00 x 453.75 x 127.32 |  |
| ORRA-2621_ScarCliff_LeaningPillar | PASS | 235752 | 18 | 8.00 x 4.60 x 6.46 |  |
| ORRA-2622_ToppledColumns_Domino | PASS | 46558 | 45 | 6.16 x 6.69 x 2.47 |  |
| ORRA-2623_BoulderInThree_Fitting | PASS | 93060 | 3 | 4.12 x 3.50 x 2.21 |  |
| ORRA-2624_BurstStone_NineShards | PASS | 150894 | 9 | 2.34 x 2.01 x 0.78 |  |
| ORRA-2625_Rockfall_SplitBlock | PASS | 177704 | 12 | 7.60 x 7.66 x 3.66 |  |
| ORRA-2625_Rockfall_BlockA | PASS | 27032 | 1 | 1.52 x 1.62 x 0.84 |  |
| ORRA-2625_Rockfall_BlockB | PASS | 23330 | 1 | 1.10 x 0.97 x 0.55 |  |
| ORRA-2625_Rockfall_BlockC | PASS | 20408 | 1 | 0.56 x 0.62 x 0.31 |  |
| ORRA-2626_SlumpBank_TurfBlocks | PASS | 145182 | 56 | 6.00 x 4.00 x 2.85 |  |
| ORRA-2627_FallenLedge_Ramp | PASS | 195314 | 70 | 8.03 x 6.13 x 2.36 |  |
| ORRA-2628_RoofFallCave_Skylight | PASS | 299417 | 80 | 8.00 x 5.93 x 6.47 |  |
| ORRA-2629_HalfDownShelter_RoofSlab | PASS | 217810 | 71 | 7.91 x 5.28 x 3.33 |  |
| ORRA-2630_BreachedTerrace_StoneRamp | WARN | 124422 | 73 | 8.00 x 4.36 x 2.42 | WARN `seam_x`: all 48 open seam vertices lie within 1 mm of the opposite edge; 1 of 595 capped seam vertices are more than 1 mm from the opposite edge (worst 10.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-2631_SlippedMound_TurfRafts | PASS | 140958 | 56 | 7.96 x 6.98 x 1.55 |  |
| ORRA-2632_TiltedPlates_BrokenSlab | PASS | 169378 | 8 | 7.20 x 5.80 x 1.05 |  |
| ORRA-2633_WashoverShingle_Breach | WARN | 159859 | 56 | 8.00 x 4.00 x 0.89 | WARN `loose_geometry`: 9 loose vertices, 0 loose edges |
| ORRA-2634_UpturnedRootPlate_Crater | PASS | 123456 | 7 | 6.29 x 4.80 x 3.56 |  |
| ORRA-2635_PushedClay_Ridges_4m | WARN | 112114 | 56 | 4.00 x 4.00 x 0.50 | WARN `seam_x`: 1 of 1788 capped seam vertices are more than 1 mm from the opposite edge (worst 19.1 mm): ends are closed, so a visible step, not a hole<br>WARN `seam_y`: 2 of 1735 capped seam vertices are more than 1 mm from the opposite edge (worst 1.7 mm): ends are closed, so a visible step, not a hole |
| ORRA-2636_CollapseHole_TurfRim | PASS | 150254 | 56 | 6.96 x 6.96 x 1.90 |  |
| ORRA-2637_FaultShelf_8m | PASS | 122838 | 56 | 8.00 x 5.02 x 1.41 |  |
| ORRA-2638_SlipGully_Tongue | PASS | 136700 | 56 | 6.00 x 4.89 x 3.83 |  |
| ORRA-2639_NaturalStair_TerraceEnd | WARN | 95130 | 3 | 6.00 x 4.12 x 2.41 | WARN `degenerate_triangles`: 1 of 95130 triangles have (near) zero area |
| ORRA-2640_BrokenHeadland_FallenArch | PASS | 26106 | 0 | 600.00 x 321.42 x 79.94 |  |

## Batch-level

- PASS `textures:M_BM_BasaltRock`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_BasaltRock_Rust`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_ClayCrust`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CliffStrata`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_CliffStrata_Scar`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_CoastalShingle`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_DistantRidge`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DistantRidge_Sun`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_EarthPacked_Dry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_EarthPacked_Peat`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FreshBreak`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GrassSoil`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GrassSoil_Dry`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted_ShellSand`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered_Sun`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Moss_Wrack`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SaltCrust`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TufaCrust`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WetSilt`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WetSilt_Dry`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
