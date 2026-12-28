# Validation: Batch_082

39 assets re-imported in Blender 5.2.6 LTS: **27 pass, 12 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0162_TreePicture_BroadOak | PASS | 8 | 0 | 12.81 x 12.36 x 11.59 |  |
| ORRA-0168_TreePicture_LowSpreading | PASS | 8 | 0 | 9.51 x 8.52 x 4.69 |  |
| ORRA-0173_TreePicture_PaleShadeTree | PASS | 8 | 0 | 4.45 x 4.33 x 8.51 |  |
| ORRA-0662_TreePicture_SlimYoungOak | PASS | 8 | 0 | 3.69 x 3.56 x 6.73 |  |
| ORRA-1164_TreePicture_RockPine | PASS | 8 | 0 | 11.06 x 7.85 x 10.78 |  |
| ORRA-0164_TreePicture_SaltPine | PASS | 8 | 0 | 5.40 x 4.69 x 6.09 |  |
| ORRA-0165_TreePicture_Cypress | PASS | 8 | 0 | 1.98 x 1.95 x 10.24 |  |
| ORRA-0171_TreePicture_WetlandShrub | PASS | 8 | 0 | 2.18 x 2.42 x 2.19 |  |
| ORRA-1162_FarWood_Patch44m | PASS | 344 | 0 | 46.19 x 33.97 x 14.06 |  |
| ORRA-1162_FarWood_Edge60m | PASS | 248 | 0 | 66.83 x 20.38 x 12.49 |  |
| ORRA-1140_FarHill_WoodedTrees300m | PASS | 5290 | 0 | 300.00 x 130.00 x 75.80 |  |
| ORRA-1140_FarHill_WoodedRidge420m | PASS | 11026 | 0 | 420.00 x 170.00 x 95.85 |  |
| ORRA-1140_FarHill_ValleySide160m | PASS | 7746 | 0 | 171.19 x 100.48 x 62.45 |  |
| ORRA-1010_FarTown_LooseHillside176m | PASS | 20436 | 0 | 176.00 x 138.74 x 59.98 |  |
| ORRA-1010_FarTown_LowShore200m | WARN | 18470 | 0 | 200.48 x 77.37 x 35.33 | WARN `pivot`: origin is 1.800 m outside the bounds |
| ORRA-1010_FarTown_FlatQuarter190m | PASS | 23763 | 0 | 190.00 x 104.19 x 24.19 |  |
| ORRA-1063_BakeryFront_AwningFullWidth | PASS | 23840 | 1 | 6.82 x 1.62 x 1.01 |  |
| ORRA-0110_DrainageChannel_RunningWater2m | WARN | 8880 | 0 | 2.00 x 0.27 x 0.01 | WARN `pivot`: origin is 0.035 m outside the bounds |
| ORRA-0110_DrainageChannel_RunningWater_IntoGrate | WARN | 5100 | 0 | 0.60 x 0.27 x 0.12 | WARN `pivot`: origin is 0.035 m outside the bounds |
| ORRA-0101_PaleSettRoad_4m_A | PASS | 39048 | 1 | 4.14 x 4.00 x 0.06 |  |
| ORRA-0101_PaleSettRoad_4m_B | PASS | 40344 | 1 | 4.14 x 4.00 x 0.07 |  |
| ORRA-0641_GardenStream_StoneKerb_Straight2m | WARN | 38890 | 3 | 2.00 x 1.54 x 0.72 | WARN `pivot`: origin is 1.008 m outside the bounds |
| ORRA-0641_GardenStream_StoneKerb_CurveR4_22 | WARN | 27823 | 6 | 1.15 x 1.65 x 0.68 | WARN `pivot`: origin is 1.011 m outside the bounds |
| ORRA-1260_PumpHall_OutfallCascade | PASS | 27952 | 0 | 5.20 x 5.20 x 0.96 |  |
| ORRA-0091_NetGallery_Bay3m | WARN | 7770 | 4 | 3.11 x 2.96 x 3.97 | WARN `texel_density`: M_BM_RopeFibre: 2.42x the density its 0.125 m tile implies |
| ORRA-0091_NetGallery_EndPost | WARN | 3734 | 2 | 0.47 x 2.89 x 3.97 | WARN `pivot`: origin is 0.043 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.42x the density its 0.125 m tile implies |
| ORRA-0091_NetGallery_Cloth3m | WARN | 18116 | 1 | 3.02 x 2.81 x 0.87 | WARN `pivot`: origin is 2.949 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 3.4x the density its 0.125 m tile implies |
| ORRA-0091_NetGallery_HangingNetPale | WARN | 34816 | 1 | 2.57 x 0.23 x 2.25 | WARN `texel_density`: M_BM_RopeFibre: 3.65x the density its 0.125 m tile implies |
| ORRA-0091_NetGallery_HangingNetRed | WARN | 19872 | 1 | 1.37 x 0.19 x 1.48 | WARN `texel_density`: M_BM_RopeFibre: 3.14x the density its 0.125 m tile implies |
| ORRA-0379_MarketCloth_TornCream | WARN | 40040 | 0 | 4.26 x 3.11 x 0.76 | WARN `pivot`: origin is 2.451 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.88x the density its 0.125 m tile implies |
| ORRA-1260_PumpHall_WideBasin_CurtainBay | PASS | 34656 | 6 | 4.02 x 2.88 x 2.77 |  |
| ORRA-1260_PumpHall_WideBasin_MainBay | PASS | 41558 | 12 | 4.02 x 3.92 x 3.61 |  |
| ORRA-1260_PumpHall_WalkBay_OpenStart | PASS | 18892 | 5 | 4.01 x 3.18 x 2.66 |  |
| ORRA-1260_PumpHall_WideBasin_EndWall | PASS | 4648 | 1 | 2.91 x 0.34 x 1.84 |  |
| ORRA-1260_PumpHall_BellLamp_GreenCage | PASS | 6780 | 1 | 0.61 x 0.61 x 1.83 |  |
| ORRA-0271_TableCloth_BlueStripes_OverTheEdge | PASS | 23000 | 2 | 0.60 x 0.41 x 0.38 |  |
| ORRA-0362_FishCounter_SilverMackerelInLumpIce | PASS | 132344 | 1 | 1.54 x 1.05 x 0.93 |  |
| ORRA-0362_LumpIce_Heap | PASS | 23760 | 0 | 0.62 x 0.63 x 0.15 |  |
| ORRA-1241_WashFountain_ArcadeStart | WARN | 540 | 1 | 0.33 x 0.63 x 1.99 | WARN `pivot`: origin is 2.180 m outside the bounds |

## Batch-level

- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BladderWeed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_EarthPacked`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_FarPaint`: BC, N, ORM at 512 px
- PASS `textures:M_BM_FarSlope`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FarTown`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IceSlush`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_MainPipe`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_BlueGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_SignalRed`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RiverPebbles`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_RiverStone`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_RopeFibre_Tanned`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas_StripeBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SkinMackerelSilver`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_MarketBrown`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TreeCards`: BC, N, ORM at 2048 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
