# Validation: Batch_051

119 assets re-imported in Blender 5.2.6 LTS: **46 pass, 73 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1641_StreamHigh_DrownedBanks | PASS | 51433 | 30 | 4.00 x 3.22 x 0.92 |  |
| ORRA-1641_StreamHigh_WaterSurface | WARN | 8968 | 0 | 4.00 x 2.85 x 0.02 | WARN `pivot`: origin is 0.039 m outside the bounds |
| ORRA-1641_StreamHigh_StepDownSheet | WARN | 8182 | 0 | 4.00 x 2.80 x 0.15 | WARN `pivot`: origin is 0.040 m outside the bounds |
| ORRA-1642_BendHigh_Overbank | PASS | 58508 | 30 | 5.30 x 4.36 x 0.92 |  |
| ORRA-1642_BendHigh_WaterSurface | WARN | 10708 | 0 | 5.23 x 4.15 x 0.02 | WARN `pivot`: origin is 0.039 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1643_DitchHigh_BrimFull | PASS | 64106 | 3 | 4.09 x 2.34 x 1.18 |  |
| ORRA-1643_DitchHigh_WaterSurface | WARN | 7552 | 0 | 4.00 x 1.82 x 0.02 | WARN `pivot`: origin is 0.138 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1644_PondHigh_OverflowLip | PASS | 113078 | 31 | 4.47 x 4.47 x 1.13 |  |
| ORRA-1644_PondHigh_WaterSurface | WARN | 17692 | 0 | 4.40 x 4.40 x 0.59 | WARN `pivot`: origin is 0.015 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1645_CisternHigh_PoolSurface | WARN | 8752 | 0 | 5.83 x 2.59 x 0.25 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1645_CisternHigh_Basin | PASS | 166296 | 18 | 6.20 x 3.40 x 3.16 |  |
| ORRA-1646_HarborHigh_WallSurge | WARN | 21504 | 0 | 8.00 x 8.00 x 0.78 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1646_HarborHigh_InnerCorner | WARN | 24576 | 0 | 8.00 x 8.00 x 0.61 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1647_TidePoolHigh_Awash | WARN | 73308 | 13 | 4.21 x 3.76 x 0.90 | WARN `degenerate_triangles`: 200 of 73308 triangles have (near) zero area |
| ORRA-1647_TidePoolHigh_WaterSurface | WARN | 18912 | 0 | 4.22 x 3.68 x 0.01 | WARN `pivot`: origin is 0.123 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1648_FoamHigh_WrackBand | WARN | 6656 | 0 | 4.00 x 1.94 x 0.09 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1649_SandHigh_SwashTop | PASS | 46269 | 17 | 4.00 x 4.00 x 0.72 |  |
| ORRA-1649_SandHigh_WaterSurface | WARN | 14322 | 0 | 4.00 x 3.35 x 0.03 | WARN `pivot`: origin is 0.074 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1650_PathHigh_FullFlood | PASS | 52436 | 8 | 4.01 x 4.12 x 0.46 |  |
| ORRA-1650_PathHigh_WaterSurface | WARN | 13080 | 0 | 4.00 x 2.88 x 0.00 | WARN `pivot`: origin is 0.029 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1651_PuddleHigh_JoinedPools | WARN | 8466 | 0 | 4.18 x 2.16 x 0.01 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1652_ChuteHigh_Torrent | PASS | 53372 | 4 | 4.00 x 1.60 x 1.37 |  |
| ORRA-1652_ChuteHigh_WaterSurface | WARN | 5120 | 0 | 4.00 x 0.64 x 0.80 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1653_SpringHigh_ThreeSpouts | PASS | 80282 | 13 | 4.82 x 3.61 x 2.00 |  |
| ORRA-1653_SpringHigh_WaterSurface | WARN | 4500 | 0 | 2.40 x 2.40 x 1.00 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1654_FordHigh_AwashStones | WARN | 57395 | 12 | 4.05 x 3.20 x 1.71 | WARN `texel_density`: M_BM_RopeFibre: 0.455x the density its 0.125 m tile implies |
| ORRA-1654_FordHigh_WaterSurface | WARN | 8814 | 0 | 4.00 x 2.85 x 0.02 | WARN `pivot`: origin is 0.040 m outside the bounds |
| ORRA-1655_MarshHigh_DrownedReeds | PASS | 59472 | 3 | 4.07 x 4.41 x 2.23 |  |
| ORRA-1655_MarshHigh_WaterSurface | WARN | 12780 | 0 | 4.00 x 3.95 x 0.00 | WARN `pivot`: origin is 0.019 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1656_GravelHigh_ScouredLag | WARN | 168762 | 7 | 4.00 x 4.00 x 0.53 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']<br>WARN `seam_x`: all 183 open seam vertices lie within 1 mm of the opposite edge; 1 of 1129 capped seam vertices are more than 1 mm from the opposite edge (worst 3.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-1656_GravelHigh_WaterSurface | WARN | 20000 | 0 | 4.00 x 4.00 x 0.08 | WARN `pivot`: origin is 0.087 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1657_CanalHigh_OverflowWeir | PASS | 93191 | 10 | 4.00 x 2.40 x 2.35 |  |
| ORRA-1657_CanalHigh_WaterSurface | WARN | 4420 | 0 | 4.00 x 3.20 x 0.05 | WARN `pivot`: origin is 0.116 m outside the bounds |
| ORRA-1658_FallHigh_FullSpate | PASS | 88865 | 5 | 4.40 x 5.45 x 4.59 |  |
| ORRA-1658_FallHigh_WaterSheets | WARN | 19936 | 0 | 4.20 x 5.20 x 3.66 | WARN `pivot`: origin is 0.047 m outside the bounds |
| ORRA-1659_MillraceHigh_SpillGate | PASS | 92766 | 15 | 4.00 x 2.19 x 2.67 |  |
| ORRA-1659_MillraceHigh_WaterSurface | WARN | 5156 | 0 | 4.00 x 1.80 x 0.37 | WARN `pivot`: origin is 0.079 m outside the bounds |
| ORRA-1660_WeirHigh_Drowned | PASS | 85864 | 6 | 4.00 x 4.80 x 1.63 |  |
| ORRA-1660_WeirHigh_WaterSheet | WARN | 12384 | 0 | 4.00 x 4.80 x 0.79 | WARN `pivot`: origin is 0.050 m outside the bounds |
| ORRA-2141_StreamLow_GravelBars | PASS | 52926 | 30 | 4.03 x 3.24 x 0.80 |  |
| ORRA-2141_StreamLow_WaterSurface | WARN | 3820 | 0 | 4.00 x 1.60 x 0.01 | WARN `pivot`: origin is 0.367 m outside the bounds |
| ORRA-2141_StreamLow_StepDownSheet | WARN | 5598 | 0 | 4.00 x 2.20 x 0.20 | WARN `pivot`: origin is 0.176 m outside the bounds |
| ORRA-2142_BendLow_PointBar | PASS | 59501 | 30 | 5.34 x 4.40 x 0.84 |  |
| ORRA-2142_BendLow_WaterSurface | WARN | 6554 | 0 | 4.80 x 3.10 x 0.01 | WARN `pivot`: origin is 0.368 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2143_DitchLow_SiltedUp | PASS | 63983 | 3 | 4.01 x 2.36 x 1.21 |  |
| ORRA-2143_DitchLow_WaterSurface | WARN | 5604 | 0 | 3.40 x 0.45 x 0.00 | WARN `pivot`: origin is 0.655 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2144_PondLow_EmptyBasin | PASS | 105478 | 34 | 3.76 x 3.76 x 1.20 |  |
| ORRA-2144_PondLow_WaterSurface | WARN | 13458 | 0 | 1.45 x 1.40 x 0.00 | WARN `pivot`: origin is 0.262 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2145_CisternLow_PoolSurface | WARN | 14598 | 0 | 3.99 x 2.59 x 0.00 | WARN `pivot`: origin is 1.380 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2145_CisternLow_Basin | PASS | 150742 | 14 | 4.72 x 3.40 x 2.16 |  |
| ORRA-2146_HarborLow_MudEdge | WARN | 28394 | 0 | 8.00 x 7.31 x 0.15 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2146_HarborLow_MudApron | WARN | 79222 | 3 | 8.00 x 3.45 x 1.60 | WARN `pivot`: origin is 0.550 m outside the bounds<br>WARN `seam_x`: all 323 open seam vertices lie within 1 mm of the opposite edge; 1 of 11 capped seam vertices are more than 1 mm from the opposite edge (worst 1.1 mm): ends are closed, so a visible step, not a hole |
| ORRA-2147_TidePoolLow_Drained | WARN | 93138 | 13 | 4.51 x 3.18 x 1.01 | WARN `degenerate_triangles`: 200 of 93138 triangles have (near) zero area |
| ORRA-2147_TidePoolLow_WaterSurface | WARN | 10094 | 0 | 2.06 x 1.48 x 0.00 | WARN `pivot`: origin is 0.220 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2148_FoamLow_DriedLace | WARN | 15360 | 0 | 4.00 x 1.50 x 0.24 | WARN `pivot`: origin is 0.250 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2149_SandLow_RippleFlats | PASS | 46114 | 2 | 4.00 x 4.00 x 0.56 |  |
| ORRA-2149_SandLow_WaterSurface | WARN | 7178 | 0 | 4.00 x 2.98 x 0.41 | WARN `pivot`: origin is 0.094 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2150_PathLow_MudCracks | PASS | 58314 | 4 | 4.00 x 4.13 x 0.38 |  |
| ORRA-2150_PathLow_WaterSurface | WARN | 2686 | 0 | 2.88 x 1.57 x 0.00 | WARN `pivot`: origin is 0.105 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2151_PuddleLow_DryingRim | WARN | 7676 | 0 | 1.63 x 1.07 x 0.00 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2151_PuddleLow_MudPatch | PASS | 28023 | 0 | 3.02 x 2.00 x 0.16 |  |
| ORRA-2152_ChuteLow_SiltSteps | PASS | 54514 | 3 | 4.03 x 1.60 x 1.18 |  |
| ORRA-2152_ChuteLow_WaterSurface | WARN | 384 | 0 | 4.00 x 0.13 x 0.80 | WARN `pivot`: origin is 0.118 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2153_SpringLow_DripBasin | PASS | 89523 | 13 | 4.82 x 3.61 x 2.01 |  |
| ORRA-2153_SpringLow_WaterSurface | WARN | 13020 | 0 | 2.42 x 1.26 x 0.22 | WARN `pivot`: origin is 0.022 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2154_FordLow_GravelCrossing | PASS | 80742 | 37 | 4.00 x 3.29 x 1.25 |  |
| ORRA-2154_FordLow_WaterSurface | WARN | 3868 | 0 | 4.00 x 1.70 x 0.01 | WARN `pivot`: origin is 0.367 m outside the bounds |
| ORRA-2155_MarshLow_MudFlat | PASS | 72480 | 3 | 4.01 x 4.07 x 2.13 |  |
| ORRA-2155_MarshLow_WaterSurface | WARN | 7782 | 0 | 4.00 x 1.92 x 0.00 | WARN `pivot`: origin is 0.400 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2156_GravelLow_BraidedBars | WARN | 108857 | 24 | 4.00 x 4.00 x 0.47 | WARN `seam_x`: all 202 open seam vertices lie within 1 mm of the opposite edge; 10 of 450 capped seam vertices are more than 1 mm from the opposite edge (worst 12.0 mm): ends are closed, so a visible step, not a hole |
| ORRA-2156_GravelLow_WaterSurface | WARN | 33104 | 0 | 4.00 x 4.00 x 0.00 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2157_CanalLow_ExposedFooting | PASS | 117221 | 6 | 4.00 x 2.40 x 1.94 |  |
| ORRA-2157_CanalLow_WaterSurface | WARN | 3694 | 0 | 4.00 x 2.02 x 0.00 | WARN `pivot`: origin is 1.349 m outside the bounds |
| ORRA-2158_FallLow_ThreadOnRock | PASS | 104188 | 5 | 4.30 x 5.20 x 4.62 |  |
| ORRA-2158_FallLow_WaterThreads | WARN | 13950 | 0 | 3.68 x 5.00 x 3.58 | WARN `pivot`: origin is 0.370 m outside the bounds |
| ORRA-2159_MillraceLow_DryRepair | PASS | 93267 | 13 | 4.00 x 1.78 x 2.67 |  |
| ORRA-2159_MillraceLow_WaterSurface | WARN | 6920 | 0 | 3.99 x 0.90 x 0.53 | WARN `pivot`: origin is 0.260 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']<br>WARN `texel_density`: M_BM_WaterfallSheet: 3.48x the density its 2.0 m tile implies |
| ORRA-2159_MillraceLow_GateLeaf | PASS | 4496 | 1 | 0.59 x 0.88 x 0.07 |  |
| ORRA-2160_WeirLow_DryCrest | PASS | 87972 | 6 | 4.00 x 4.80 x 1.61 |  |
| ORRA-2160_WeirLow_WaterSheet | WARN | 24794 | 0 | 4.00 x 4.80 x 0.92 | WARN `pivot`: origin is 0.359 m outside the bounds |
| ORRA-2641_StreamGreen_SedgeBanks | PASS | 73043 | 22 | 4.24 x 3.37 x 1.31 |  |
| ORRA-2641_StreamGreen_WaterSurface | WARN | 6282 | 0 | 4.00 x 2.20 x 0.01 | WARN `pivot`: origin is 0.176 m outside the bounds |
| ORRA-2642_BendGreen_UndercutRoots | PASS | 71179 | 30 | 5.35 x 4.42 x 1.59 |  |
| ORRA-2642_BendGreen_WaterSurface | WARN | 10702 | 0 | 5.01 x 3.64 x 0.01 | WARN `pivot`: origin is 0.176 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2643_DitchGreen_FernedSides | PASS | 77441 | 3 | 4.07 x 2.42 x 1.23 |  |
| ORRA-2643_DitchGreen_WaterSurface | WARN | 5908 | 0 | 4.00 x 0.66 x 0.01 | WARN `pivot`: origin is 0.631 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2644_PondGreen_LilyBasin | PASS | 113288 | 34 | 4.01 x 3.96 x 1.13 |  |
| ORRA-2644_PondGreen_WaterSurface | WARN | 9120 | 0 | 3.18 x 3.18 x 0.00 | WARN `pivot`: origin is 0.220 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2645_CisternGreen_PoolSurface | WARN | 32364 | 0 | 4.03 x 2.60 x 0.05 | WARN `pivot`: origin is 0.569 m outside the bounds |
| ORRA-2645_CisternGreen_Basin | PASS | 180645 | 12 | 4.92 x 3.95 x 3.26 |  |
| ORRA-2646_HarborGreen_WeedEdge | WARN | 30656 | 0 | 8.00 x 8.00 x 0.15 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2646_HarborGreen_WallFringe | WARN | 87712 | 0 | 7.61 x 1.00 x 0.84 | WARN `pivot`: origin is 3.025 m outside the bounds |
| ORRA-2647_TidePoolGreen_KelpRim | WARN | 107637 | 13 | 3.81 x 3.52 x 1.20 | WARN `degenerate_triangles`: 200 of 107637 triangles have (near) zero area |
| ORRA-2647_TidePoolGreen_WaterSurface | WARN | 11072 | 0 | 2.12 x 1.89 x 0.00 | WARN `pivot`: origin is 0.050 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2648_FoamGreen_WeedLine | WARN | 15360 | 0 | 4.00 x 1.50 x 0.17 | WARN `pivot`: origin is 0.115 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2649_SandGreen_DuneEdge | PASS | 70765 | 15 | 4.06 x 4.25 x 1.27 |  |
| ORRA-2649_SandGreen_WaterSurface | WARN | 7216 | 0 | 4.00 x 1.86 x 0.01 | WARN `pivot`: origin is 0.295 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2650_PathGreen_RushMargins | PASS | 54866 | 4 | 4.03 x 4.19 x 0.88 |  |
| ORRA-2650_PathGreen_WaterSurface | WARN | 8318 | 0 | 4.00 x 2.27 x 0.00 | WARN `pivot`: origin is 0.045 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2651_PuddleGreen_GrassEdge | WARN | 7196 | 0 | 1.81 x 1.18 x 0.00 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2651_PuddleGreen_TurfRing | PASS | 27390 | 0 | 3.66 x 2.38 x 0.39 |  |
| ORRA-2652_ChuteGreen_RootLifted | PASS | 76888 | 3 | 4.06 x 1.95 x 1.33 |  |
| ORRA-2652_ChuteGreen_WaterSurface | WARN | 1540 | 0 | 4.00 x 0.63 x 0.83 | WARN `pivot`: origin is 0.069 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2653_SpringGreen_MossGrotto | PASS | 137517 | 13 | 4.82 x 3.61 x 3.11 |  |
| ORRA-2653_SpringGreen_WaterSurface | WARN | 4876 | 0 | 2.40 x 2.30 x 0.47 | WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']<br>WARN `texel_density`: M_BM_WaterfallSheet: 4.04x the density its 2.0 m tile implies |
| ORRA-2654_FordGreen_TussockStones | PASS | 87148 | 19 | 4.02 x 3.35 x 1.30 |  |
| ORRA-2654_FordGreen_WaterSurface | WARN | 6920 | 0 | 4.00 x 2.20 x 0.01 | WARN `pivot`: origin is 0.176 m outside the bounds |
| ORRA-2655_MarshGreen_SedgeCarr | PASS | 107464 | 14 | 5.05 x 4.38 x 2.52 |  |
| ORRA-2655_MarshGreen_WaterSurface | WARN | 11074 | 0 | 4.00 x 2.58 x 0.00 | WARN `pivot`: origin is 0.159 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind']<br>WARN `seam_x`: 1 of 117 open seam vertices are more than 1 mm from the opposite edge (worst 39.7 mm) |
| ORRA-2656_GravelGreen_WillowherbBar | WARN | 135896 | 8 | 4.00 x 4.00 x 1.19 | WARN `seam_y`: all 180 open seam vertices lie within 1 mm of the opposite edge; 7 of 701 capped seam vertices are more than 1 mm from the opposite edge (worst 9.4 mm): ends are closed, so a visible step, not a hole |
| ORRA-2656_GravelGreen_WaterSurface | WARN | 21118 | 0 | 4.00 x 4.00 x 0.01 | WARN `pivot`: origin is 0.030 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-2657_CanalGreen_TurfBank | PASS | 91808 | 8 | 4.00 x 2.47 x 3.34 |  |
| ORRA-2657_CanalGreen_WaterSurface | WARN | 4716 | 0 | 4.00 x 2.27 x 0.00 | WARN `pivot`: origin is 0.499 m outside the bounds |
| ORRA-2658_FallGreen_FernCliff | PASS | 147195 | 5 | 4.88 x 5.20 x 6.55 |  |
| ORRA-2658_FallGreen_WaterSheets | WARN | 19854 | 0 | 4.20 x 5.20 x 3.52 | WARN `pivot`: origin is 0.179 m outside the bounds |
| ORRA-2659_MillraceGreen_Abandoned | PASS | 109792 | 13 | 4.03 x 2.44 x 2.71 |  |
| ORRA-2659_MillraceGreen_WaterSurface | WARN | 5830 | 0 | 4.00 x 0.90 x 0.15 | WARN `pivot`: origin is 0.470 m outside the bounds |
| ORRA-2660_WeirGreen_BreachedMossy | WARN | 137058 | 8 | 4.45 x 4.80 x 2.05 | WARN `seam_x`: 4 of 874 open seam vertices are more than 1 mm from the opposite edge (worst 37.6 mm); all 23 capped seam vertices lie within 1 mm of the opposite edge |
| ORRA-2660_WeirGreen_WaterSheet | WARN | 19788 | 0 | 4.00 x 4.80 x 0.86 | WARN `pivot`: origin is 0.265 m outside the bounds<br>WARN `seam_x`: 2 of 258 open seam vertices are more than 1 mm from the opposite edge (worst 40.9 mm) |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BarkPale`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_EarthPacked_Peat`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoamLace`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoamWrack`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GrassSoil`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GravelCompacted_ShellSand`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ReedBlade`: BC, N, ORM at 512 px
- PASS `textures:M_BM_ReedBlade_Dead`: BC, N, ORM at 512 px
- PASS `textures:M_BM_ReedBlade_Kelp`: BC, N, ORM at 512 px
- PASS `textures:M_BM_ReedBlade_Redweed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_ReedBlade_SeaLettuce`: BC, N, ORM at 512 px
- PASS `textures:M_BM_ReedBlade_Waterweed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_ReedBlade_Weed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RiverPebbles`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RiverStone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_ShoreRock`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SiltDark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SiltDark_Wet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TufaCrust`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WeedLine`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WetSand`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WetSilt_Dry`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
