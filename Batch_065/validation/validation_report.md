# Validation: Batch_065

67 assets re-imported in Blender 5.2.6 LTS: **30 pass, 37 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1901_Handcart_MarketStand | PASS | 58728 | 13 | 2.66 x 1.50 x 2.34 |  |
| ORRA-1902_FreightWagon_LowBed_RampDown | WARN | 69096 | 15 | 6.62 x 1.90 x 1.34 | WARN `uv_area`: 384 of 69096 triangles (0.56%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 4.94x the density its 0.125 m tile implies |
| ORRA-1903_Wheelbarrow_WickerTub | PASS | 32962 | 5 | 1.91 x 0.67 x 0.98 |  |
| ORRA-1904_PushCart_CopperUrn | WARN | 32034 | 8 | 2.72 x 2.38 x 2.56 | WARN `uv_area`: 208 of 32034 triangles (0.65%) have no UV area |
| ORRA-1909_OarSet_RingStand | WARN | 16800 | 4 | 1.00 x 0.91 x 2.83 | WARN `texel_density`: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies |
| ORRA-1910_Rudder_OnSheerLegs | WARN | 9500 | 5 | 2.21 x 2.14 x 3.23 | WARN `texel_density`: M_BM_RopeFibre: 2.37x the density its 0.125 m tile implies |
| ORRA-1905_PassengerFerry_RopeHauled | PASS | 83572 | 13 | 9.20 x 4.25 x 3.47 |  |
| ORRA-1905_PassengerFerry_RopeHauled_Ramp | PASS | 10292 | 1 | 1.95 x 2.70 x 0.15 |  |
| ORRA-1905_PassengerFerry_RopeHauled_Rope6m | PASS | 574 | 0 | 6.00 x 0.03 x 0.08 |  |
| ORRA-1905_PassengerFerry_RopeHauled_ShorePost | PASS | 11072 | 3 | 1.95 x 1.09 x 1.23 |  |
| ORRA-1906_FishingSkiff_OnTrestles | PASS | 52912 | 9 | 5.94 x 2.38 x 1.89 |  |
| ORRA-1907_Riverboat_LanternRoof | PASS | 88416 | 41 | 10.26 x 2.64 x 4.01 |  |
| ORRA-1907_Riverboat_BoardingPlank | PASS | 5144 | 2 | 2.60 x 0.85 x 1.05 |  |
| ORRA-1908_HarborRowboat_Ready | WARN | 30716 | 15 | 4.01 x 1.46 x 1.04 | WARN `texel_density`: M_BM_RopeFibre: 2.63x the density its 0.125 m tile implies |
| ORRA-1908_HarborRowboat_Davits | WARN | 13480 | 6 | 3.10 x 1.28 x 2.48 | WARN `texel_density`: M_BM_RopeFibre: 2.4x the density its 0.125 m tile implies |
| ORRA-1913_RailStraight_EndStop | WARN | 36032 | 6 | 4.03 x 2.30 x 1.97 | WARN `degenerate_triangles`: 4 of 36032 triangles have (near) zero area |
| ORRA-1914_RailCurve_FootCrossing | WARN | 37622 | 17 | 5.03 x 4.32 x 1.12 | WARN `degenerate_triangles`: 4 of 37622 triangles have (near) zero area |
| ORRA-1915_RailSwitch_BranchLamp | WARN | 60678 | 9 | 6.03 x 4.58 x 1.99 | WARN `degenerate_triangles`: 4 of 60678 triangles have (near) zero area |
| ORRA-2413_RailStraight_CrossDrain | WARN | 30528 | 5 | 4.00 x 3.18 x 0.42 | WARN `degenerate_triangles`: 4 of 30528 triangles have (near) zero area |
| ORRA-2414_RailCurve_CheckRailGutter | WARN | 32916 | 9 | 5.16 x 3.65 x 0.40 | WARN `degenerate_triangles`: 4 of 32916 triangles have (near) zero area |
| ORRA-2415_RailSwitch_HoodedLever | WARN | 60302 | 8 | 6.06 x 4.35 x 1.43 | WARN `degenerate_triangles`: 4 of 60302 triangles have (near) zero area |
| ORRA-2913_RailStraight_ShortRails | WARN | 28628 | 4 | 4.00 x 2.65 x 0.29 | WARN `degenerate_triangles`: 4 of 28628 triangles have (near) zero area |
| ORRA-2914_RailCurve_ShoredRail | WARN | 33667 | 9 | 5.03 x 3.13 x 0.47 | WARN `degenerate_triangles`: 4 of 33667 triangles have (near) zero area |
| ORRA-2915_RailSwitch_OldStub | WARN | 54557 | 6 | 6.01 x 4.47 x 1.50 | WARN `degenerate_triangles`: 4 of 54557 triangles have (near) zero area |
| ORRA-1911_CargoPallet_CollarsJars | WARN | 30876 | 3 | 1.83 x 1.43 x 1.16 | WARN `texel_density`: M_BM_RopeFibre: 3.06x the density its 0.125 m tile implies |
| ORRA-1912_StationPlatform_BackStair | WARN | 40058 | 15 | 4.00 x 3.07 x 3.34 | WARN `texel_density`: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies |
| ORRA-1916_StationPavilion_KioskHalf | PASS | 84228 | 10 | 5.59 x 2.72 x 3.63 |  |
| ORRA-1917_StationTimetable_RollerBlinds | PASS | 18694 | 4 | 1.54 x 0.62 x 2.81 |  |
| ORRA-1918_RailCarriage_LouvredVan | WARN | 87440 | 15 | 4.33 x 1.94 x 2.77 | WARN `pivot`: origin is 0.257 m outside the bounds<br>WARN `uv_area`: 790 of 87440 triangles (0.90%) have no UV area |
| ORRA-1918_RailCarriage_LoadingPlate | PASS | 3996 | 1 | 1.14 x 0.93 x 0.14 |  |
| ORRA-1919_LuggageTrolley_BrassHoops | PASS | 24192 | 10 | 1.71 x 0.86 x 1.89 |  |
| ORRA-1920_TrailShelter_SingleMast | PASS | 59784 | 7 | 4.01 x 4.02 x 3.67 |  |
| ORRA-2401_Handcart_LiddedBox | WARN | 39510 | 7 | 2.59 x 1.34 x 1.67 | WARN `uv_area`: 198 of 39510 triangles (0.50%) have no UV area |
| ORRA-2402_FreightWagon_SheetedLoad | WARN | 65684 | 10 | 4.94 x 1.85 x 1.76 | WARN `texel_density`: M_BM_RopeFibre: 2.44x the density its 0.125 m tile implies |
| ORRA-2403_Wheelbarrow_IronPan | WARN | 13516 | 5 | 1.91 x 0.69 x 0.82 | WARN `texel_density`: M_BM_RopeFibre: 3.61x the density its 0.125 m tile implies |
| ORRA-2404_PushCart_GlassCase | PASS | 35244 | 12 | 1.81 x 1.44 x 2.40 |  |
| ORRA-2405_PassengerFerry_StormCabin | PASS | 83932 | 26 | 15.19 x 4.56 x 5.70 |  |
| ORRA-2405_PassengerFerry_StormDoor | PASS | 3500 | 1 | 0.98 x 0.18 x 2.10 |  |
| ORRA-2406_FishingSkiff_SprayHood | PASS | 41510 | 22 | 5.94 x 2.12 x 1.76 |  |
| ORRA-2407_Riverboat_RainCurtains | PASS | 52404 | 37 | 9.76 x 2.78 x 2.83 |  |
| ORRA-2408_HarborRowboat_KeelUp | WARN | 24736 | 7 | 4.01 x 1.88 x 1.04 | WARN `texel_density`: M_BM_RopeFibre: 2.3x the density its 0.125 m tile implies |
| ORRA-2409_OarRack_Roofed | WARN | 41251 | 9 | 3.12 x 1.27 x 2.40 | WARN `texel_density`: M_BM_RopeFibre: 2.46x the density its 0.125 m tile implies |
| ORRA-2410_Rudder_CopperDropBlade | WARN | 13752 | 5 | 2.08 x 0.96 x 2.35 | WARN `texel_density`: M_BM_RopeFibre: 2.64x the density its 0.125 m tile implies |
| ORRA-2411_CargoPallet_SheetedRaised | WARN | 32213 | 4 | 1.51 x 1.27 x 1.09 | WARN `texel_density`: M_BM_RopeFibre: 2.44x the density its 0.125 m tile implies |
| ORRA-2412_StationPlatform_WeatherWall | PASS | 42776 | 5 | 4.00 x 3.61 x 3.21 |  |
| ORRA-2416_StationPavilion_RainGlass | PASS | 48488 | 13 | 5.54 x 2.39 x 3.01 |  |
| ORRA-2417_StationTimetable_HoodedPillar | PASS | 39098 | 4 | 1.52 x 1.52 x 2.94 |  |
| ORRA-2418_RailCarriage_SheetedWagon | WARN | 85128 | 14 | 4.33 x 1.85 x 1.80 | WARN `pivot`: origin is 0.257 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies |
| ORRA-2419_LuggageTrolley_FoldingHood | WARN | 30952 | 9 | 2.14 x 1.08 x 1.61 | WARN `uv_area`: 312 of 30946 triangles (1.01%) have no UV area<br>WARN `degenerate_triangles`: 6 of 30952 triangles have (near) zero area |
| ORRA-2420_TrailShelter_CrossWall | PASS | 47979 | 8 | 4.12 x 4.12 x 3.61 |  |
| ORRA-2901_Handcart_SpindleSides | WARN | 42179 | 10 | 2.46 x 1.34 x 0.97 | WARN `uv_area`: 518 of 42179 triangles (1.23%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 2.45x the density its 0.125 m tile implies |
| ORRA-2902_FreightWagon_LadderSides | WARN | 77960 | 13 | 5.43 x 1.85 x 1.91 | WARN `uv_area`: 508 of 77960 triangles (0.65%) have no UV area<br>WARN `texel_density`: M_BM_RopeFibre: 2.94x the density its 0.125 m tile implies |
| ORRA-2903_Wheelbarrow_MendedPlank | WARN | 11372 | 4 | 1.84 x 0.83 x 0.81 | WARN `texel_density`: M_BM_RopeFibre: 3.5x the density its 0.125 m tile implies |
| ORRA-2904_PushCart_CrutchLeg | PASS | 61314 | 12 | 1.94 x 1.18 x 2.19 |  |
| ORRA-2905_PassengerFerry_PatchedSail | PASS | 89706 | 29 | 15.26 x 4.68 x 9.95 |  |
| ORRA-2906_FishingSkiff_OnLegs | WARN | 60454 | 21 | 5.94 x 2.87 x 1.50 | WARN `texel_density`: M_BM_RopeFibre: 2.39x the density its 0.125 m tile implies |
| ORRA-2907_Riverboat_PatchworkTunnel | PASS | 84090 | 34 | 10.08 x 2.57 x 2.71 |  |
| ORRA-2908_HarborRowboat_Splinted | PASS | 31494 | 15 | 4.08 x 1.47 x 0.97 |  |
| ORRA-2909_OarSet_MendingBench | WARN | 21724 | 9 | 2.90 x 1.48 x 2.32 | WARN `texel_density`: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies |
| ORRA-2910_Rudder_RepairFrame | PASS | 10384 | 7 | 1.34 x 1.55 x 2.19 |  |
| ORRA-2911_CargoPallet_MendedStack | PASS | 25064 | 4 | 2.10 x 1.38 x 0.91 |  |
| ORRA-2912_StationPlatform_TimberInfill | WARN | 30799 | 4 | 4.03 x 3.28 x 1.87 | WARN `texel_density`: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies |
| ORRA-2916_StationPavilion_ProppedShakes | PASS | 88486 | 12 | 6.06 x 2.62 x 3.33 |  |
| ORRA-2917_StationTimetable_OldDoor | WARN | 24107 | 6 | 1.77 x 1.15 x 2.97 | WARN `uv_area`: 144 of 24107 triangles (0.60%) have no UV area |
| ORRA-2918_RailCarriage_SlattedVan | WARN | 81928 | 16 | 4.33 x 2.03 x 2.68 | WARN `pivot`: origin is 0.257 m outside the bounds |
| ORRA-2919_LuggageTrolley_OddWheels | WARN | 34522 | 8 | 2.41 x 1.02 x 1.23 | WARN `texel_density`: M_BM_RopeFibre: 2.65x the density its 0.125 m tile implies |
| ORRA-2920_TrailShelter_BoatRoof | WARN | 76866 | 20 | 6.14 x 2.85 x 3.34 | WARN `texel_density`: M_BM_RopeFibre: 2.48x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_AwningStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BasaltSett`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BreadCrust`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperBrowned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_FoliageAtlas`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenClay_CarpetGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Moss`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintBoneWhite`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullBlack`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintHullGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintOchre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PineRaw_Seasoned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RailIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SackJute`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailCanvas_Oiled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned_NewPatch`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SoilTilled`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StovePolish`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberVarnished`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberWeathered_Tarred`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TrackBallast`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WaxedCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WaxedCanvas_Tarred`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
