# Validation: Batch_021

49 assets re-imported in Blender 5.2.6 LTS: **34 pass, 15 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0581_WharfDeck_FingerJetty | PASS | 5138 | 3 | 3.00 x 1.44 x 0.23 |  |
| ORRA-0581_WharfDeck_PoleBent | PASS | 11428 | 2 | 0.32 x 2.21 x 5.56 |  |
| ORRA-0582_QuayWall_LowLanding | PASS | 15132 | 5 | 3.00 x 1.72 x 4.21 |  |
| ORRA-0583_MooringPost_BoatStake | PASS | 5268 | 1 | 0.41 x 0.42 x 5.25 |  |
| ORRA-0584_MooringRing_TideRod | WARN | 3244 | 1 | 0.31 x 0.61 x 2.72 | WARN `pivot`: origin is 0.060 m outside the bounds |
| ORRA-0585_TimberBollard_Kevel | PASS | 1876 | 3 | 0.94 x 0.54 x 0.40 |  |
| ORRA-0586_Gangway_BoardingPlank | PASS | 6372 | 2 | 4.12 x 0.70 x 2.22 |  |
| ORRA-0587_ServiceStair_QuayLadder | PASS | 4540 | 1 | 0.81 x 1.88 x 3.98 |  |
| ORRA-0588_FloatingPontoon_SkiffRaft | PASS | 19132 | 3 | 3.06 x 1.82 x 0.70 |  |
| ORRA-0589_SlipwayRamp_HandLaunch | PASS | 21326 | 3 | 3.00 x 1.91 x 1.18 |  |
| ORRA-0589_SlipwayRamp_HandLaunchTidal | PASS | 27094 | 3 | 3.00 x 2.02 x 1.18 |  |
| ORRA-1081_WharfDeck_CargoTrack6m | PASS | 8078 | 4 | 6.00 x 6.00 x 1.14 |  |
| ORRA-1081_WharfDeck_CargoBent | WARN | 31006 | 4 | 0.63 x 6.72 x 6.62 | WARN `pivot`: origin is 0.550 m outside the bounds |
| ORRA-1082_QuayWall_DeepBattered6m | PASS | 61104 | 5 | 6.00 x 2.05 x 7.76 |  |
| ORRA-1083_MooringPost_Dolphin | PASS | 46364 | 7 | 3.03 x 2.95 x 8.72 |  |
| ORRA-1084_MooringRing_ChainPocket | WARN | 5054 | 2 | 1.50 x 0.77 x 1.91 | WARN `pivot`: origin is 0.500 m outside the bounds |
| ORRA-1085_TimberBollard_TwinBitts | PASS | 4966 | 3 | 2.50 x 1.25 x 1.06 |  |
| ORRA-1086_Gangway_CargoBridge12m | PASS | 34602 | 4 | 15.01 x 3.16 x 2.24 |  |
| ORRA-1087_ServiceStair_GrandLanding6m | PASS | 54846 | 21 | 6.03 x 5.24 x 4.96 |  |
| ORRA-1088_FloatingPontoon_CargoFloat | PASS | 50158 | 9 | 9.31 x 5.63 x 2.10 |  |
| ORRA-1089_SlipwayRamp_RailIncline | PASS | 42962 | 5 | 6.00 x 5.81 x 1.96 |  |
| ORRA-1089_SlipwayRamp_RailInclineTidal | PASS | 55282 | 5 | 6.00 x 5.92 x 1.96 |  |
| ORRA-0590_BoatCradle_LaunchTrolley | PASS | 11724 | 6 | 2.85 x 1.21 x 0.81 |  |
| ORRA-0591_NetDryingRack_TwoPost | WARN | 22488 | 4 | 2.54 x 1.59 x 2.84 | WARN `texel_density`: M_BM_RopeFibre: 2.34x the density its 0.125 m tile implies |
| ORRA-0592_CargoWinch_LogWindlass | PASS | 6952 | 3 | 1.60 x 2.32 x 1.45 |  |
| ORRA-0593_CraneLatticeFrame_DavitJib | WARN | 37130 | 3 | 0.89 x 3.03 x 2.59 | WARN `pivot`: origin is 0.965 m outside the bounds |
| ORRA-0593_CraneLatticeFrame_DavitFoot | PASS | 1592 | 2 | 0.93 x 0.93 x 2.66 |  |
| ORRA-1090_BoatCradle_RailCarriage | PASS | 38532 | 16 | 8.81 x 4.10 x 2.60 |  |
| ORRA-1091_NetDryingRack_DryingHall | WARN | 131486 | 15 | 9.68 x 4.06 x 4.74 | WARN `texel_density`: M_BM_RopeFibre: 3.92x the density its 0.125 m tile implies |
| ORRA-1092_CargoWinch_QuayCapstan | PASS | 8028 | 9 | 4.33 x 4.52 x 1.30 |  |
| ORRA-1093_CraneLatticeFrame_Pedestal | PASS | 11408 | 3 | 3.59 x 3.57 x 3.26 |  |
| ORRA-1093_CraneLatticeFrame_QuayJib | WARN | 26644 | 7 | 2.60 x 10.20 x 10.89 | WARN `pivot`: origin is 2.480 m outside the bounds |
| ORRA-0594_StorageShed_TackleStore | WARN | 17142 | 3 | 2.68 x 2.55 x 3.10 | WARN `texel_density`: M_BM_RopeFibre: 2.04x the density its 0.125 m tile implies |
| ORRA-0595_FerryShelter_WindHood | PASS | 12852 | 13 | 2.52 x 1.35 x 3.41 |  |
| ORRA-0600_FishCleaningStation_FoldingBoard | WARN | 4184 | 2 | 1.57 x 0.74 x 1.04 | WARN `texel_density`: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies |
| ORRA-1094_StorageShed_TransitBay | PASS | 92192 | 22 | 5.00 x 9.36 x 6.24 |  |
| ORRA-1094_StorageShed_TransitDoor | WARN | 3510 | 1 | 2.46 x 0.22 x 3.48 | WARN `pivot`: origin is 0.050 m outside the bounds |
| ORRA-1094_StorageShed_TransitEnd | PASS | 38716 | 3 | 0.41 x 9.00 x 6.06 |  |
| ORRA-1095_FerryShelter_IronHall | PASS | 99462 | 20 | 9.68 x 5.04 x 4.87 |  |
| ORRA-1100_FishCleaningStation_CoveredRow | PASS | 29164 | 17 | 6.68 x 4.05 x 3.56 |  |
| ORRA-0596_NavigationMarker_WithyPerch | WARN | 29000 | 2 | 1.90 x 1.76 x 7.04 | WARN `texel_density`: M_BM_RopeFibre: 2.3x the density its 0.125 m tile implies |
| ORRA-0597_PierRailing_RopeStanchion | WARN | 3680 | 3 | 2.00 x 0.12 x 1.07 | WARN `pivot`: origin is 0.018 m outside the bounds |
| ORRA-0598_BreakwaterSegment_TimberGroyne | WARN | 71728 | 11 | 3.99 x 2.90 x 5.92 | WARN `pivot`: origin is 0.080 m outside the bounds |
| ORRA-0599_ObservationPlatform_CrowsNest | WARN | 42624 | 9 | 2.53 x 2.92 x 6.11 | WARN `texel_density`: M_BM_RopeFibre: 2.66x the density its 0.125 m tile implies |
| ORRA-1096_NavigationMarker_BeaconTower | PASS | 30794 | 13 | 3.67 x 3.67 x 8.85 |  |
| ORRA-1097_PierRailing_PipeRail3m | WARN | 3504 | 2 | 3.00 x 0.37 x 1.24 | WARN `pivot`: origin is 0.015 m outside the bounds |
| ORRA-1097_PierRailing_CargoGate | PASS | 6336 | 5 | 3.01 x 0.41 x 1.54 |  |
| ORRA-1098_BreakwaterSegment_Mole8m | PASS | 132074 | 7 | 9.65 x 13.02 x 7.37 |  |
| ORRA-1099_ObservationPlatform_StoneDrum | PASS | 28818 | 39 | 6.43 x 6.49 x 3.86 |  |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina_Downpipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborPaintRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborTimberBleached`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborWeed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RoofSlate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_Tanned`: BC, N, ORM at 512 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion

**Corrected on 2026-12-27, before this check:**

- `ORRA-1098_BreakwaterSegment_Mole8m`: a plinth course closes the slit that could be seen under the crown wall. Size, joints and pivot are unchanged.
- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step. The previews of pieces with rope still show the old picture.
