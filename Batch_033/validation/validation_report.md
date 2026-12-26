# Validation: Batch_033

81 assets re-imported in Blender 5.2.6 LTS: **0 pass, 81 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0641_Rill_TurfBanks | WARN | 39965 | 5 | 4.00 x 1.87 x 0.51 | WARN `preview_present`: missing: previews/ORRA-0641_Rill_TurfBanks.png |
| ORRA-0641_Rill_WaterSurface | WARN | 3578 | 0 | 4.00 x 1.12 x 0.01 | WARN `preview_present`: missing: previews/ORRA-0641_Rill_TurfBanks.png<br>WARN `pivot`: origin is 0.136 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0642_RillBend_S | WARN | 53672 | 30 | 4.00 x 3.10 x 0.60 | WARN `preview_present`: missing: previews/ORRA-0642_RillBend_S.png |
| ORRA-0642_RillBend_WaterSurface | WARN | 3986 | 0 | 4.00 x 2.38 x 0.01 | WARN `preview_present`: missing: previews/ORRA-0642_RillBend_S.png<br>WARN `pivot`: origin is 0.137 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0643_SideDrain_CoverSlabs | WARN | 56254 | 6 | 4.00 x 1.75 x 0.77 | WARN `preview_present`: missing: previews/ORRA-0643_SideDrain_CoverSlabs.png<br>WARN `degenerate_triangles`: 3 of 56254 triangles have (near) zero area |
| ORRA-0643_SideDrain_WaterSurface | WARN | 1600 | 0 | 4.00 x 0.40 x 0.00 | WARN `preview_present`: missing: previews/ORRA-0643_SideDrain_CoverSlabs.png<br>WARN `pivot`: origin is 0.429 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0644_CourtPond_SunkOctagon | WARN | 25300 | 10 | 2.17 x 2.17 x 1.28 | WARN `preview_present`: missing: previews/ORRA-0644_CourtPond_SunkOctagon.png<br>WARN `degenerate_triangles`: 98 of 25300 triangles have (near) zero area |
| ORRA-0644_CourtPond_WaterSurface | WARN | 3584 | 0 | 1.66 x 1.66 x 0.16 | WARN `preview_present`: missing: previews/ORRA-0644_CourtPond_SunkOctagon.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0645_StepWell_PoolSurface | WARN | 3168 | 0 | 1.62 x 1.62 x 0.01 | WARN `preview_present`: missing: previews/ORRA-0645_StepWell_PoolSurface.png<br>WARN `pivot`: origin is 0.916 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0645_StepWell_Court | WARN | 114909 | 29 | 3.05 x 4.30 x 2.68 | WARN `preview_present`: missing: previews/ORRA-0645_StepWell_PoolSurface.png<br>WARN `degenerate_triangles`: 40 of 114909 triangles have (near) zero area |
| ORRA-0646_InletWater_TwoWalls | WARN | 9216 | 0 | 8.00 x 4.00 x 0.06 | WARN `preview_present`: missing: previews/ORRA-0646_InletWater_TwoWalls.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0646_InletWater_HarbourMouth | WARN | 9216 | 0 | 8.00 x 4.00 x 0.11 | WARN `preview_present`: missing: previews/ORRA-0646_InletWater_HarbourMouth.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0647_RockPools_TwoLevels | WARN | 75184 | 22 | 3.36 x 2.07 x 0.98 | WARN `preview_present`: missing: previews/ORRA-0647_RockPools_TwoLevels.png |
| ORRA-0647_RockPools_WaterSurface | WARN | 3384 | 0 | 2.48 x 1.09 x 0.26 | WARN `preview_present`: missing: previews/ORRA-0647_RockPools_TwoLevels.png<br>WARN `pivot`: origin is 0.098 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0648_FoamInletHead_HalfRound | WARN | 3072 | 0 | 3.75 x 1.90 x 0.06 | WARN `preview_present`: missing: previews/ORRA-0648_FoamInletHead_HalfRound.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0649_PocketBeach_WallFoot | WARN | 59030 | 3 | 4.00 x 2.42 x 0.66 | WARN `preview_present`: missing: previews/ORRA-0649_PocketBeach_WallFoot.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0649_PocketBeach_WaterSurface | WARN | 4692 | 0 | 4.00 x 1.33 x 0.01 | WARN `preview_present`: missing: previews/ORRA-0649_PocketBeach_WallFoot.png<br>WARN `pivot`: origin is 0.295 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0650_FloodedFootpath_Planks | WARN | 23823 | 2 | 4.00 x 1.89 x 0.35 | WARN `preview_present`: missing: previews/ORRA-0650_FloodedFootpath_Planks.png |
| ORRA-0650_FloodedFootpath_WaterSurface | WARN | 4496 | 0 | 3.30 x 1.12 x 0.00 | WARN `preview_present`: missing: previews/ORRA-0650_FloodedFootpath_Planks.png<br>WARN `pivot`: origin is 0.350 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0651_KerbPuddle_Long | WARN | 3600 | 0 | 2.60 x 0.40 x 0.00 | WARN `preview_present`: missing: previews/ORRA-0651_KerbPuddle_Long.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0651_StepPuddles_Three | WARN | 8424 | 0 | 1.33 x 0.28 x 0.00 | WARN `preview_present`: missing: previews/ORRA-0651_StepPuddles_Three.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0652_StepGutter_CutStone | WARN | 21104 | 9 | 2.03 x 0.80 x 0.51 | WARN `preview_present`: missing: previews/ORRA-0652_StepGutter_CutStone.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0652_StepGutter_WaterSurface | WARN | 352 | 0 | 2.00 x 0.24 x 0.21 | WARN `preview_present`: missing: previews/ORRA-0652_StepGutter_CutStone.png<br>WARN `pivot`: origin is 0.068 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0653_SpringHead_SlabLintel | WARN | 52891 | 8 | 2.91 x 2.55 x 1.64 | WARN `preview_present`: missing: previews/ORRA-0653_SpringHead_SlabLintel.png |
| ORRA-0653_SpringHead_WaterSurface | WARN | 3244 | 0 | 1.19 x 0.91 x 0.64 | WARN `preview_present`: missing: previews/ORRA-0653_SpringHead_SlabLintel.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0654_RillFord_WornBanks | WARN | 47926 | 17 | 4.00 x 1.85 x 0.55 | WARN `preview_present`: missing: previews/ORRA-0654_RillFord_WornBanks.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0654_RillFord_WaterSurface | WARN | 3808 | 0 | 4.00 x 1.12 x 0.01 | WARN `preview_present`: missing: previews/ORRA-0654_RillFord_WornBanks.png<br>WARN `pivot`: origin is 0.135 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0655_ReedFringe_LaneSide | WARN | 31025 | 3 | 4.05 x 1.77 x 2.10 | WARN `preview_present`: missing: previews/ORRA-0655_ReedFringe_LaneSide.png |
| ORRA-0655_ReedFringe_WaterSurface | WARN | 3684 | 0 | 4.00 x 1.04 x 0.00 | WARN `preview_present`: missing: previews/ORRA-0655_ReedFringe_LaneSide.png<br>WARN `pivot`: origin is 0.560 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0656_RillRiffle_GravelBar | WARN | 77418 | 6 | 4.00 x 1.79 x 0.48 | WARN `preview_present`: missing: previews/ORRA-0656_RillRiffle_GravelBar.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0656_RillRiffle_WaterSurface | WARN | 5572 | 0 | 4.00 x 0.90 x 0.01 | WARN `preview_present`: missing: previews/ORRA-0656_RillRiffle_GravelBar.png<br>WARN `pivot`: origin is 0.134 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0657_TimberEdge_Wattle | WARN | 46435 | 2 | 4.04 x 1.87 x 2.11 | WARN `preview_present`: missing: previews/ORRA-0657_TimberEdge_Wattle.png<br>WARN `seam_x`: 2 of 566 open seam vertices are more than 1 mm from the opposite edge (worst 1.2 mm) |
| ORRA-0657_TimberEdge_WaterSurface | WARN | 3952 | 0 | 4.00 x 0.99 x 0.00 | WARN `preview_present`: missing: previews/ORRA-0657_TimberEdge_Wattle.png<br>WARN `pivot`: origin is 0.499 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0658_RillCascade_TwoDrops | WARN | 7426 | 0 | 4.00 x 1.56 x 2.00 | WARN `preview_present`: missing: previews/ORRA-0658_RillCascade_TwoDrops.png<br>WARN `pivot`: origin is 0.138 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0658_RillCascade_Rock | WARN | 70394 | 12 | 4.00 x 2.71 x 3.10 | WARN `preview_present`: missing: previews/ORRA-0658_RillCascade_TwoDrops.png |
| ORRA-0659_MillLaunder_Trestle | WARN | 48608 | 11 | 4.00 x 1.88 x 2.47 | WARN `preview_present`: missing: previews/ORRA-0659_MillLaunder_Trestle.png |
| ORRA-0659_MillLaunder_WaterSurface | WARN | 1920 | 0 | 4.00 x 0.51 x 0.01 | WARN `preview_present`: missing: previews/ORRA-0659_MillLaunder_Trestle.png<br>WARN `pivot`: origin is 2.097 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0659_MillLaunder_GateSpout | WARN | 28644 | 10 | 1.78 x 1.88 x 3.39 | WARN `preview_present`: missing: previews/ORRA-0659_MillLaunder_GateSpout.png |
| ORRA-0659_MillLaunder_SpoutWater | WARN | 600 | 0 | 2.12 x 0.60 x 0.89 | WARN `preview_present`: missing: previews/ORRA-0659_MillLaunder_GateSpout.png<br>WARN `pivot`: origin is 1.220 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-0660_BoardWeir_Notch | WARN | 47877 | 13 | 4.00 x 1.84 x 1.05 | WARN `preview_present`: missing: previews/ORRA-0660_BoardWeir_Notch.png |
| ORRA-0660_BoardWeir_WaterSurface | WARN | 4934 | 0 | 4.00 x 0.87 x 0.35 | WARN `preview_present`: missing: previews/ORRA-0660_BoardWeir_Notch.png<br>WARN `pivot`: origin is 0.139 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1141_River_Shallows | WARN | 54125 | 8 | 8.00 x 10.26 x 1.39 | WARN `preview_present`: missing: previews/ORRA-1141_River_Shallows.png<br>WARN `seam_x`: 3 of 1251 open seam vertices are more than 1 mm from the opposite edge (worst 27.9 mm); all 27 capped seam vertices lie within 1 mm of the opposite edge |
| ORRA-1141_River_WaterSurface | WARN | 17380 | 0 | 8.00 x 8.57 x 0.02 | WARN `preview_present`: missing: previews/ORRA-1141_River_Shallows.png<br>WARN `pivot`: origin is 0.288 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1142_RiverBend45_FallenTree | WARN | 81196 | 35 | 13.44 x 12.64 x 2.22 | WARN `preview_present`: missing: previews/ORRA-1142_RiverBend45_FallenTree.png |
| ORRA-1142_RiverBend45_WaterSurface | WARN | 17414 | 0 | 12.83 x 11.41 x 0.02 | WARN `preview_present`: missing: previews/ORRA-1142_RiverBend45_FallenTree.png<br>WARN `pivot`: origin is 0.291 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1143_FloodDrain_SeatSteps | WARN | 86640 | 12 | 4.00 x 7.20 x 1.73 | WARN `preview_present`: missing: previews/ORRA-1143_FloodDrain_SeatSteps.png<br>WARN `seam_x`: 4 of 884 open seam vertices are more than 1 mm from the opposite edge (worst 29.2 mm) |
| ORRA-1143_FloodDrain_WaterSurface | WARN | 3200 | 0 | 4.00 x 1.27 x 0.00 | WARN `preview_present`: missing: previews/ORRA-1143_FloodDrain_SeatSteps.png<br>WARN `pivot`: origin is 1.418 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1144_CivicBasin_IronFountain | WARN | 64808 | 45 | 9.23 x 5.24 x 2.63 | WARN `preview_present`: missing: previews/ORRA-1144_CivicBasin_IronFountain.png |
| ORRA-1144_CivicBasin_WaterSurface | WARN | 9144 | 0 | 8.02 x 4.02 x 1.76 | WARN `preview_present`: missing: previews/ORRA-1144_CivicBasin_IronFountain.png<br>WARN `pivot`: origin is 0.231 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1145_CisternHall_PoolSurface | WARN | 18888 | 0 | 6.42 x 4.02 x 0.01 | WARN `preview_present`: missing: previews/ORRA-1145_CisternHall_PoolSurface.png<br>WARN `pivot`: origin is 1.045 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1145_CisternHall_Arcades | WARN | 188036 | 62 | 8.80 x 6.20 x 5.92 | WARN `preview_present`: missing: previews/ORRA-1145_CisternHall_PoolSurface.png |
| ORRA-1146_HarbourWater_Swell32m | WARN | 32768 | 0 | 32.00 x 32.00 x 0.41 | WARN `preview_present`: missing: previews/ORRA-1146_HarbourWater_Swell32m.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1146_HarbourWater_QuayCorner | WARN | 6270 | 0 | 8.00 x 8.00 x 0.15 | WARN `preview_present`: missing: previews/ORRA-1146_HarbourWater_QuayCorner.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1147_RockShelf_ThreePools | WARN | 95111 | 39 | 9.32 x 5.50 x 1.88 | WARN `preview_present`: missing: previews/ORRA-1147_RockShelf_ThreePools.png |
| ORRA-1147_RockShelf_WaterSurface | WARN | 8004 | 0 | 7.19 x 2.68 x 0.62 | WARN `preview_present`: missing: previews/ORRA-1147_RockShelf_ThreePools.png<br>WARN `pivot`: origin is 0.118 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1148_SurfFoam_16m | WARN | 6912 | 0 | 16.00 x 4.04 x 0.09 | WARN `preview_present`: missing: previews/ORRA-1148_SurfFoam_16m.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1148_BreakerRow_16m | WARN | 8320 | 0 | 16.00 x 4.21 x 0.55 | WARN `preview_present`: missing: previews/ORRA-1148_BreakerRow_16m.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1149_CuspBeach_12m | WARN | 66807 | 5 | 12.00 x 7.15 x 2.07 | WARN `preview_present`: missing: previews/ORRA-1149_CuspBeach_12m.png<br>WARN `seam_x`: all 402 open seam vertices lie within 1 mm of the opposite edge; 1 of 33 capped seam vertices are more than 1 mm from the opposite edge (worst 1.2 mm): ends are closed, so a visible step, not a hole |
| ORRA-1149_CuspBeach_WaterSurface | WARN | 11740 | 0 | 12.00 x 3.74 x 0.09 | WARN `preview_present`: missing: previews/ORRA-1149_CuspBeach_12m.png<br>WARN `pivot`: origin is 0.880 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1150_CausewayFlooded_DepthPosts | WARN | 75066 | 13 | 8.20 x 5.91 x 2.05 | WARN `preview_present`: missing: previews/ORRA-1150_CausewayFlooded_DepthPosts.png |
| ORRA-1150_CausewayFlooded_WaterSurface | WARN | 17498 | 0 | 7.50 x 5.20 x 0.01 | WARN `preview_present`: missing: previews/ORRA-1150_CausewayFlooded_DepthPosts.png<br>WARN `pivot`: origin is 0.250 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1151_YardPuddle_Islands | WARN | 8790 | 0 | 6.83 x 4.98 x 0.00 | WARN `preview_present`: missing: previews/ORRA-1151_YardPuddle_Islands.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1151_RutPuddles_Pair | WARN | 5892 | 0 | 5.80 x 2.03 x 0.00 | WARN `preview_present`: missing: previews/ORRA-1151_RutPuddles_Pair.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1152_Spillway_BaffleBlocks | WARN | 65653 | 24 | 6.02 x 3.80 x 2.70 | WARN `preview_present`: missing: previews/ORRA-1152_Spillway_BaffleBlocks.png |
| ORRA-1152_Spillway_WaterSheet | WARN | 8924 | 0 | 6.00 x 2.99 x 1.50 | WARN `preview_present`: missing: previews/ORRA-1152_Spillway_BaffleBlocks.png<br>WARN `pivot`: origin is 0.160 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1153_SpringHouse_ThreeArches | WARN | 186917 | 25 | 10.06 x 8.43 x 5.98 | WARN `preview_present`: missing: previews/ORRA-1153_SpringHouse_ThreeArches.png |
| ORRA-1153_SpringHouse_WaterSurface | WARN | 15056 | 0 | 8.91 x 6.90 x 1.97 | WARN `preview_present`: missing: previews/ORRA-1153_SpringHouse_ThreeArches.png<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1154_WagonFord_Slabs | WARN | 82911 | 25 | 8.00 x 10.16 x 2.59 | WARN `preview_present`: missing: previews/ORRA-1154_WagonFord_Slabs.png |
| ORRA-1154_WagonFord_WaterSurface | WARN | 21686 | 0 | 8.00 x 8.33 x 0.04 | WARN `preview_present`: missing: previews/ORRA-1154_WagonFord_Slabs.png<br>WARN `pivot`: origin is 0.286 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1155_ReedMarsh_WindingChannel | WARN | 56635 | 3 | 8.14 x 6.32 x 2.91 | WARN `preview_present`: missing: previews/ORRA-1155_ReedMarsh_WindingChannel.png |
| ORRA-1155_ReedMarsh_WaterSurface | WARN | 14258 | 0 | 8.00 x 5.30 x 0.00 | WARN `preview_present`: missing: previews/ORRA-1155_ReedMarsh_WindingChannel.png<br>WARN `pivot`: origin is 0.139 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1156_RiverIsland_Gravel | WARN | 70820 | 10 | 8.00 x 10.26 x 2.14 | WARN `preview_present`: missing: previews/ORRA-1156_RiverIsland_Gravel.png |
| ORRA-1156_RiverIsland_WaterSurface | WARN | 20834 | 0 | 8.00 x 8.33 x 0.02 | WARN `preview_present`: missing: previews/ORRA-1156_RiverIsland_Gravel.png<br>WARN `pivot`: origin is 0.291 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1157_CanalWall_StairLadder | WARN | 52844 | 14 | 8.00 x 4.55 x 2.83 | WARN `preview_present`: missing: previews/ORRA-1157_CanalWall_StairLadder.png |
| ORRA-1157_CanalWall_WaterSurface | WARN | 10478 | 0 | 8.00 x 4.10 x 0.00 | WARN `preview_present`: missing: previews/ORRA-1157_CanalWall_StairLadder.png<br>WARN `pivot`: origin is 0.498 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1158_RiverFall_TwoCurtains | WARN | 23598 | 0 | 8.00 x 8.29 x 4.52 | WARN `preview_present`: missing: previews/ORRA-1158_RiverFall_TwoCurtains.png<br>WARN `pivot`: origin is 0.292 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1158_RiverFall_RockFace | WARN | 83182 | 25 | 8.00 x 11.70 x 7.00 | WARN `preview_present`: missing: previews/ORRA-1158_RiverFall_TwoCurtains.png |
| ORRA-1159_MillraceTwin_RackGates | WARN | 142954 | 17 | 6.00 x 3.90 x 3.48 | WARN `preview_present`: missing: previews/ORRA-1159_MillraceTwin_RackGates.png |
| ORRA-1159_MillraceTwin_WaterSurface | WARN | 10184 | 0 | 6.00 x 2.89 x 0.61 | WARN `preview_present`: missing: previews/ORRA-1159_MillraceTwin_RackGates.png<br>WARN `pivot`: origin is 0.349 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |
| ORRA-1160_RiverWeir_StepsChute | WARN | 108606 | 45 | 8.00 x 10.35 x 2.92 | WARN `preview_present`: missing: previews/ORRA-1160_RiverWeir_StepsChute.png |
| ORRA-1160_RiverWeir_WaterSurface | WARN | 22456 | 0 | 8.00 x 8.60 x 1.21 | WARN `preview_present`: missing: previews/ORRA-1160_RiverWeir_StepsChute.png<br>WARN `pivot`: origin is 0.296 m outside the bounds<br>WARN `uv_layer`: UV sets ['UVMap'] differ from manifest ['UVMap', 'Wind'] |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CoastalShingle`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoamEdge`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GrassSoil`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ReedBlade`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RiverPebbles`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RiverStone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_ShoreRock`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_SiltDark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WetSand`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
