# Validation: Batch_052

60 assets re-imported in Blender 5.2.6 LTS: **43 pass, 17 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1661_WaveOak_PathArch | PASS | 113207 | 6 | 8.86 x 5.71 x 5.27 |  |
| ORRA-1662_HalfCrownOak_StubSide | PASS | 141575 | 7 | 8.72 x 7.77 x 9.40 |  |
| ORRA-1663_BentSapling_PegRope | WARN | 10703 | 1 | 2.22 x 0.58 x 1.73 | WARN `normals`: 0 zero-length/non-finite, 1.25% of corners oppose their face |
| ORRA-1664_CreepingPine_6m | PASS | 71048 | 6 | 6.90 x 3.14 x 2.69 |  |
| ORRA-1665_FlagSpruce_Skirt | PASS | 62701 | 4 | 5.17 x 3.13 x 9.67 |  |
| ORRA-1666_FruitTree_StoneRing | PASS | 104850 | 8 | 5.14 x 4.05 x 3.15 |  |
| ORRA-1667_StayedPollard_IronBand | WARN | 31516 | 3 | 5.42 x 4.19 x 5.05 | WARN `normals`: 0 zero-length/non-finite, 1.28% of corners oppose their face |
| ORRA-1668_ShornDropTree | WARN | 120055 | 3 | 7.50 x 4.75 x 3.50 | WARN `normals`: 0 zero-length/non-finite, 1.13% of corners oppose their face |
| ORRA-1669_CombedSnag_SpiralGrain | PASS | 25508 | 10 | 4.69 x 2.62 x 6.37 |  |
| ORRA-1670_StreamingWillow | PASS | 81475 | 4 | 6.97 x 4.99 x 5.90 |  |
| ORRA-1671_LaidShrub_ThreeStools | WARN | 33172 | 1 | 4.92 x 2.03 x 2.18 | WARN `normals`: 0 zero-length/non-finite, 2.38% of corners oppose their face |
| ORRA-1672_KrummholzMat_4m | PASS | 91889 | 1 | 4.36 x 4.04 x 0.90 |  |
| ORRA-1673_ZigzagPaleTree | WARN | 44872 | 7 | 5.10 x 4.07 x 8.95 | WARN `normals`: 0 zero-length/non-finite, 1.42% of corners oppose their face |
| ORRA-1674_OneWingTree | WARN | 96095 | 6 | 10.11 x 5.69 x 6.27 | WARN `normals`: 0 zero-length/non-finite, 1.62% of corners oppose their face |
| ORRA-1675_StreamingFruitBranch | WARN | 10864 | 0 | 1.70 x 0.91 x 0.34 | WARN `uv_area`: 140 of 10864 triangles (1.29%) have no UV area |
| ORRA-1676_SnappedOak_OnStump | PASS | 35186 | 7 | 9.73 x 3.76 x 2.43 |  |
| ORRA-1677_CableRoots_Windward | PASS | 22526 | 30 | 7.13 x 8.44 x 1.18 |  |
| ORRA-1678_RibbedStump_LeeFerns | PASS | 25713 | 1 | 3.17 x 2.54 x 1.37 |  |
| ORRA-1679_BowedBirch_Arch | PASS | 30907 | 5 | 5.77 x 2.37 x 6.37 |  |
| ORRA-1680_WedgeHedge_2m | WARN | 63763 | 1 | 2.31 x 1.50 x 3.12 | WARN `normals`: 0 zero-length/non-finite, 1.08% of corners oppose their face |
| ORRA-2161_BankOak_WaterArm | WARN | 103991 | 15 | 4.78 x 9.20 x 7.07 | WARN `normals`: 0 zero-length/non-finite, 1.51% of corners oppose their face |
| ORRA-2162_ButtressOak_FloodLine | PASS | 148995 | 12 | 9.73 x 9.10 x 10.14 |  |
| ORRA-2163_DriftlogNursery | PASS | 17103 | 3 | 3.37 x 0.80 x 1.81 |  |
| ORRA-2164_StiltPine_TideEdge | PASS | 60826 | 32 | 4.02 x 4.69 x 7.13 |  |
| ORRA-2165_BogSprucePair | PASS | 49920 | 6 | 3.14 x 2.46 x 7.82 |  |
| ORRA-2166_BasinFruitTree_Post | PASS | 70358 | 5 | 3.91 x 5.06 x 4.57 |  |
| ORRA-2167_CanalPollard_WallRoots | WARN | 54691 | 8 | 5.41 x 5.36 x 6.47 | WARN `normals`: 0 zero-length/non-finite, 2.31% of corners oppose their face |
| ORRA-2168_SkimmingTree | WARN | 115821 | 7 | 6.29 x 6.75 x 3.77 | WARN `normals`: 0 zero-length/non-finite, 1.23% of corners oppose their face |
| ORRA-2169_DrownedSnag | PASS | 22823 | 11 | 3.16 x 3.02 x 7.50 |  |
| ORRA-2170_LyingWillow_ShootRow | PASS | 36530 | 13 | 2.52 x 7.56 x 5.38 |  |
| ORRA-2171_RedRootThicket | PASS | 62278 | 1 | 3.86 x 1.96 x 2.67 |  |
| ORRA-2172_HangingConifer_WetRock | PASS | 97099 | 1 | 3.20 x 1.37 x 3.11 |  |
| ORRA-2173_KneeRootTree | PASS | 51163 | 19 | 4.82 x 5.00 x 7.96 |  |
| ORRA-2174_LevelTrunk_OverWater | PASS | 100958 | 17 | 6.39 x 9.98 x 6.03 |  |
| ORRA-2175_DroopingFruitBough | WARN | 26924 | 0 | 1.96 x 1.66 x 1.38 | WARN `uv_area`: 380 of 26924 triangles (1.41%) have no UV area |
| ORRA-2176_TrunkBridge | PASS | 25618 | 4 | 7.26 x 2.45 x 1.45 |  |
| ORRA-2177_RootWeir | PASS | 18997 | 35 | 4.58 x 0.85 x 1.62 |  |
| ORRA-2178_DrownedStump_SedgeIsland | PASS | 26272 | 1 | 3.38 x 2.87 x 2.12 |  |
| ORRA-2179_HummockBirch | WARN | 38166 | 1 | 2.51 x 2.72 x 4.72 | WARN `normals`: 0 zero-length/non-finite, 1.03% of corners oppose their face |
| ORRA-2180_LivingWillowSpiling_2m | PASS | 57389 | 1 | 2.38 x 0.82 x 2.99 |  |
| ORRA-2661_SplitCoastOak_OneArm | PASS | 60752 | 8 | 9.45 x 4.08 x 5.49 |  |
| ORRA-2662_StagheadOak_CableBrace | WARN | 102181 | 22 | 8.32 x 6.17 x 10.02 | WARN `normals`: 0 zero-length/non-finite, 1.39% of corners oppose their face |
| ORRA-2663_GnawedSapling_Splint | PASS | 7976 | 0 | 0.79 x 0.74 x 2.15 |  |
| ORRA-2664_LivingStripPine | PASS | 48170 | 11 | 4.40 x 2.97 x 5.91 |  |
| ORRA-2665_BrokenTopSpruce | PASS | 69449 | 4 | 4.28 x 3.22 x 8.36 |  |
| ORRA-2666_BoltedFruitTree | WARN | 50615 | 5 | 5.10 x 2.96 x 3.94 | WARN `normals`: 0 zero-length/non-finite, 1.56% of corners oppose their face |
| ORRA-2667_StoneFilledPollard | PASS | 35497 | 2 | 3.54 x 3.37 x 5.01 |  |
| ORRA-2668_LostLimbTree | PASS | 96478 | 6 | 8.21 x 6.98 x 4.74 |  |
| ORRA-2669_SnagWithLastShoot | PASS | 34853 | 3 | 3.32 x 2.44 x 5.91 |  |
| ORRA-2670_WillowShell | PASS | 87753 | 9 | 5.92 x 4.41 x 5.30 |  |
| ORRA-2671_BrokenShrub_NewShoots | PASS | 34753 | 0 | 3.12 x 3.25 x 1.41 |  |
| ORRA-2672_HalfBrownConifer | PASS | 40155 | 1 | 3.08 x 3.36 x 0.98 |  |
| ORRA-2673_WoundedPaleTree | PASS | 36206 | 6 | 3.92 x 3.90 x 9.23 |  |
| ORRA-2674_SecondCrownTree | PASS | 59754 | 9 | 5.57 x 3.81 x 7.05 |  |
| ORRA-2675_TornFruitTwig | WARN | 3584 | 0 | 0.61 x 0.47 x 1.16 | WARN `uv_area`: 30 of 3584 triangles (0.84%) have no UV area |
| ORRA-2676_FallenTree_StillGreen | WARN | 97922 | 10 | 8.49 x 4.39 x 4.13 | WARN `normals`: 0 zero-length/non-finite, 1.99% of corners oppose their face |
| ORRA-2677_WornPathRoots | PASS | 22735 | 13 | 6.13 x 5.01 x 0.60 |  |
| ORRA-2678_LivingRimStump | PASS | 13799 | 1 | 1.80 x 2.19 x 2.00 |  |
| ORRA-2679_HangingTopBirch | PASS | 51134 | 3 | 3.47 x 3.38 x 6.69 |  |
| ORRA-2680_GappyHedge_Wattle_2m | PASS | 97619 | 3 | 2.34 x 1.59 x 2.94 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPlated`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
