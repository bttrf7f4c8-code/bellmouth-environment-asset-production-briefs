# Validation: Batch_090

31 assets re-imported in Blender 5.2.6 LTS: **29 pass, 2 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1412_OldHangar_Bay4m | PASS | 28892 | 15 | 15.57 x 4.00 x 8.10 |  |
| ORRA-1412_OldHangar_BayRoofGlass4m | PASS | 29932 | 15 | 15.57 x 4.00 x 8.10 |  |
| ORRA-1412_OldHangar_Front | PASS | 15752 | 14 | 15.56 x 1.29 x 8.09 |  |
| ORRA-1412_OldHangar_DoorLeaf | PASS | 5764 | 1 | 2.62 x 0.16 x 4.91 |  |
| ORRA-1412_OldHangar_Back | PASS | 38132 | 12 | 15.56 x 0.46 x 8.09 |  |
| ORRA-1412_MailPlane_Body | PASS | 92572 | 12 | 8.47 x 3.48 x 2.90 |  |
| ORRA-1412_MailPlane_Wing | PASS | 15596 | 6 | 1.67 x 11.39 x 1.60 |  |
| ORRA-1412_MailPlane_Propeller | PASS | 1568 | 2 | 0.30 x 1.01 x 1.72 |  |
| ORRA-1412_PilotView_BronzeBoard | PASS | 87348 | 2 | 3.05 x 1.61 x 1.09 |  |
| ORRA-1101_Runway15_Strip20m | PASS | 3229 | 1 | 20.29 x 16.90 x 0.73 |  |
| ORRA-1101_Runway15_Strip20mPatched | PASS | 3838 | 1 | 20.14 x 16.92 x 0.73 |  |
| ORRA-1101_Runway15_Threshold10m | PASS | 1725 | 1 | 10.26 x 16.90 x 0.73 |  |
| ORRA-1101_Runway15_BrokenEnd | PASS | 4004 | 1 | 7.11 x 16.90 x 0.80 |  |
| ORRA-1105_GravelYard_24x18m | PASS | 5580 | 0 | 25.94 x 20.15 x 0.66 |  |
| ORRA-1105_GravelYard_14x10m | PASS | 4552 | 0 | 15.85 x 12.21 x 0.65 |  |
| ORRA-1105_GravelTrack_12m | PASS | 2296 | 0 | 12.19 x 6.11 x 0.52 |  |
| ORRA-1412_Windsock_TimberPole | PASS | 7830 | 2 | 1.65 x 1.71 x 10.08 |  |
| ORRA-1412_Windsock_SteadyWind | PASS | 10952 | 0 | 3.49 x 0.71 x 1.12 |  |
| ORRA-0200_FieldGrass_Turf6m6 | PASS | 920 | 0 | 6.49 x 6.23 x 0.77 |  |
| ORRA-0200_FieldGrass_Seeding6m6 | PASS | 688 | 0 | 6.67 x 6.45 x 0.94 |  |
| ORRA-0200_FieldGrass_WhiteUmbels6m6 | PASS | 684 | 0 | 6.60 x 6.47 x 0.94 |  |
| ORRA-0200_FieldGrass_Lupins6m6 | PASS | 688 | 0 | 6.24 x 6.76 x 0.95 |  |
| ORRA-0200_FieldGrass_DaisiesButtercups6m6 | PASS | 824 | 0 | 6.22 x 6.69 x 0.87 |  |
| ORRA-0402_AirFreight_TrolleyTenCrates | WARN | 28846 | 3 | 2.79 x 1.12 x 1.23 | WARN `texel_density`: M_BM_RopeFibre: 2.53x the density its 0.125 m tile implies |
| ORRA-1382_AirFreight_CrateStackAtWall | PASS | 15692 | 5 | 3.02 x 1.47 x 1.77 |  |
| ORRA-1382_AirFreight_CratesSetDown | WARN | 5112 | 4 | 1.97 x 1.47 x 1.07 | WARN `texel_density`: M_BM_RopeFibre: 2.02x the density its 0.125 m tile implies |
| ORRA-1010_FarTown_LowSeaside240m | PASS | 18866 | 0 | 241.43 x 120.92 x 23.78 |  |
| ORRA-1010_FarTown_LowSeaside120m | PASS | 6156 | 0 | 124.42 x 85.68 x 19.67 |  |
| ORRA-1140_FarRidge_LimestoneHeadland460m | PASS | 46277 | 0 | 460.00 x 210.00 x 115.14 |  |
| ORRA-1140_FarHill_ScrubFoothill220m | PASS | 15178 | 0 | 220.00 x 110.00 x 38.42 |  |
| ORRA-1141_FarRiver_WindingReach250m | PASS | 26170 | 0 | 261.96 x 102.98 x 15.33 |  |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned_BoardBronze`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FarPaint`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FarRiver`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarRock`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarSlope`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarTown`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FieldGrass`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GravelCompacted`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HangarSheet`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintRusted`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_OldRunwayPaint`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OldRunwaySlab`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_OldRunwaySlab_TarJoint`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintBoneWhite_AirframeWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite_CowlSage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw_FreightBatten`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw_FreightBoard`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas_SockOrange`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas_SockWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered_Silver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TreeCards`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TyreRubber`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
