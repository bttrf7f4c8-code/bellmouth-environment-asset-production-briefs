# Validation: Batch_072

37 assets re-imported in Blender 5.2.6 LTS: **26 pass, 11 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-1413_Overhead_MastOneTrack | PASS | 3952 | 4 | 0.68 x 3.25 x 7.09 |  |
| ORRA-1413_Overhead_MastTwoTracks | PASS | 4604 | 4 | 0.67 x 5.85 x 7.49 |  |
| ORRA-1413_Overhead_MastPull | PASS | 4164 | 5 | 0.67 x 3.09 x 6.89 |  |
| ORRA-1413_Overhead_WallRosette | PASS | 1160 | 1 | 0.34 x 0.22 x 0.34 |  |
| ORRA-1413_Overhead_SpanWire8m | WARN | 2592 | 2 | 0.17 x 8.01 x 0.84 | WARN `pivot`: origin is 4.909 m outside the bounds |
| ORRA-1413_Overhead_SpanWire11m | WARN | 3076 | 2 | 0.17 x 11.01 x 0.84 | WARN `pivot`: origin is 4.909 m outside the bounds |
| ORRA-1413_Overhead_ContactWire20m | WARN | 336 | 1 | 20.00 x 0.01 x 0.07 | WARN `pivot`: origin is 4.831 m outside the bounds |
| ORRA-1414_Overhead_ContactWire_Curve | WARN | 1508 | 3 | 4.60 x 3.83 x 0.84 | WARN `pivot`: origin is 4.881 m outside the bounds |
| ORRA-1413_Overhead_EndTension4m | WARN | 1576 | 1 | 4.01 x 0.12 x 0.86 | WARN `pivot`: origin is 4.886 m outside the bounds |
| ORRA-1413_Overhead_SwitchPillar | PASS | 2072 | 2 | 0.87 x 0.69 x 2.20 |  |
| ORRA-1401_Bicycle_TwoCrates | PASS | 18740 | 6 | 1.87 x 0.58 x 1.09 |  |
| ORRA-1401_Bicycle_StepThrough | WARN | 25956 | 5 | 1.87 x 0.58 x 1.12 | WARN `texel_density`: M_BM_RopeFibre: 6.4x the density its 0.125 m tile implies |
| ORRA-1404_CargoTricycle_BoxFront | PASS | 17764 | 7 | 2.19 x 0.99 x 1.06 |  |
| ORRA-1401_Bicycle_Stand5 | PASS | 4384 | 4 | 2.47 x 0.63 x 0.60 |  |
| ORRA-1150_SaltPan_Brine | PASS | 10920 | 5 | 8.00 x 6.00 x 0.33 |  |
| ORRA-1150_SaltPan_Raked | PASS | 38216 | 12 | 8.00 x 6.00 x 0.70 |  |
| ORRA-1152_SaltPan_Channel4m | PASS | 2344 | 3 | 4.00 x 1.01 x 0.54 |  |
| ORRA-1152_SaltPan_ChannelGate | PASS | 3702 | 7 | 4.00 x 1.33 x 1.18 |  |
| ORRA-1239_SaltShed_Bay4m | PASS | 62868 | 6 | 4.00 x 7.00 x 4.86 |  |
| ORRA-1239_SaltShed_End | PASS | 54092 | 3 | 0.66 x 7.00 x 4.86 |  |
| ORRA-1239_SaltShed_Heap | PASS | 8594 | 3 | 4.08 x 4.14 x 1.58 |  |
| ORRA-1239_SaltShed_ToolRack | WARN | 10434 | 5 | 2.26 x 1.43 x 2.47 | WARN `pivot`: origin is 0.011 m outside the bounds |
| ORRA-1216_Conservatory_Bay4m | PASS | 35942 | 16 | 4.00 x 4.87 x 6.34 |  |
| ORRA-1216_Conservatory_DoorBay4m | PASS | 33718 | 14 | 4.00 x 4.87 x 6.34 |  |
| ORRA-1216_Conservatory_DoorLeaf | PASS | 1684 | 1 | 0.96 x 0.16 x 2.36 |  |
| ORRA-1216_Conservatory_EndWall | PASS | 14238 | 5 | 0.27 x 4.86 x 6.19 |  |
| ORRA-1216_Conservatory_Steps | PASS | 876 | 5 | 2.63 x 1.19 x 0.87 |  |
| ORRA-1216_Conservatory_GardenChair | PASS | 3244 | 4 | 0.62 x 0.73 x 0.96 |  |
| ORRA-1280_BracketClock_TwoHorns | WARN | 6036 | 2 | 0.21 x 0.88 x 0.86 | WARN `normals`: 0 zero-length/non-finite, 1.07% of corners oppose their face |
| ORRA-1115_TrestleWalk_Span5m | PASS | 11666 | 5 | 5.00 x 3.48 x 1.60 |  |
| ORRA-1115_TrestleWalk_Bent | WARN | 15364 | 6 | 0.52 x 4.15 x 4.89 | WARN `pivot`: origin is 0.325 m outside the bounds |
| ORRA-1115_TrestleWalk_BentBraced | WARN | 21930 | 15 | 3.64 x 4.34 x 4.89 | WARN `pivot`: origin is 0.324 m outside the bounds |
| ORRA-1115_TrestleWalk_LookoutBay5m | PASS | 28230 | 17 | 5.00 x 5.43 x 6.46 |  |
| ORRA-1115_TrestleWalk_Landing | PASS | 34950 | 6 | 2.84 x 4.29 x 5.99 |  |
| ORRA-1096_HeadlandBell_Drum | PASS | 23256 | 9 | 7.28 x 7.32 x 4.50 |  |
| ORRA-1096_HeadlandBell_Horns | PASS | 30716 | 13 | 5.28 x 2.05 x 10.44 |  |
| ORRA-1096_HeadlandBell_Bell | WARN | 5100 | 2 | 0.92 x 1.03 x 2.86 | WARN `texel_density`: M_BM_RopeFibre: 2.03x the density its 0.125 m tile implies |

## Batch-level

- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_BrinePan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClayRoofTile`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_CopperPipe`: BC, N, ORM at 512 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborTimberBleached`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_HarborWeed`: BC, N, ORM at 512 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen_Black`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeadSheet`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_PaintedTimber_Cream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintedTimber_DeepGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SeaSalt`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TernePlate`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TimberEndGrain`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_TyreRubber`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
