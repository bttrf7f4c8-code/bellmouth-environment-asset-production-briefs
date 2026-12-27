# Validation: Batch_036

42 assets re-imported in Blender 5.2.6 LTS: **24 pass, 18 pass with warnings, 0 fail**. Batch-level checks: PASS.

This covers the files only. Nothing here was tested in Unreal.

**Corrected on 2026-12-27, after this check:**

- `T_BM_RopeFibre_BC.png`: the tone of the three strands made a step at every repeat of the picture along the rope; it now runs on without a step.

Only these pictures and the code that draws them were exchanged. Meshes, results and previews are unchanged; the previews still show the old pictures.

| Asset | Result | Triangles | Hulls | Size (m) | Findings |
|---|---|---:|---:|---|---|
| ORRA-0821_BenchCupboard_FrontVise | PASS | 15124 | 2 | 1.19 x 1.00 x 0.95 |  |
| ORRA-0822_ToolChest_OpenLid | WARN | 15714 | 4 | 1.03 x 0.66 x 0.99 | WARN `texel_density`: M_BM_RopeFibre: 2.1x the density its 0.125 m tile implies |
| ORRA-0823_NarrowToolRack_DoorSide | WARN | 10194 | 1 | 0.42 x 0.21 x 1.36 | WARN `texel_density`: M_BM_RopeFibre: 3.55x the density its 0.125 m tile implies |
| ORRA-0824_FoldingSawbuck_ThinLogs | WARN | 8381 | 3 | 1.44 x 1.15 x 1.03 | WARN `texel_density`: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies |
| ORRA-0825_BoardRack_Upright | WARN | 5648 | 3 | 0.92 x 0.48 x 2.59 | WARN `texel_density`: M_BM_RopeFibre: 2.43x the density its 0.125 m tile implies |
| ORRA-0826_OffcutTub_Staves | WARN | 7090 | 2 | 0.66 x 0.61 x 0.95 | WARN `texel_density`: M_BM_RopeFibre: 2.37x the density its 0.125 m tile implies |
| ORRA-0827_TopKiln_LidRaised | PASS | 17704 | 4 | 1.01 x 1.13 x 1.82 |  |
| ORRA-0828_TreadleWheel_StandUp | PASS | 9742 | 6 | 0.66 x 0.80 x 1.13 |  |
| ORRA-0829_WareBoards_WallBrackets | PASS | 19236 | 3 | 1.11 x 0.34 x 1.03 |  |
| ORRA-0830_SailmakersBench_ToolTray | WARN | 11048 | 3 | 2.01 x 0.85 x 0.69 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.33x the density its 1.0 m tile implies; M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies |
| ORRA-0831_FoldedJib_TwoTies | WARN | 16540 | 1 | 1.20 x 0.49 x 0.18 | WARN `texel_density`: M_BM_RopeFibre: 2.4x the density its 0.125 m tile implies |
| ORRA-0832_SmallJib_OneHook | WARN | 12516 | 0 | 0.99 x 0.13 x 1.81 | WARN `texel_density`: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies |
| ORRA-0833_BenchForm_Waistcoat | PASS | 18265 | 3 | 0.25 x 0.24 x 0.81 |  |
| ORRA-0834_TableLoom_FourLevers | WARN | 15108 | 3 | 0.80 x 0.72 x 1.37 | WARN `texel_density`: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies; M_BM_DyedClothAtlas: 4.2x the density its 1.0 m tile implies |
| ORRA-0835_SewingBox_FoldOutTrays | WARN | 33586 | 2 | 0.46 x 0.66 x 0.35 | WARN `texel_density`: M_BM_DyedClothAtlas: 4.46x the density its 1.0 m tile implies |
| ORRA-0836_FleshingBeam_RawHide | PASS | 12772 | 3 | 0.99 x 1.52 x 1.01 |  |
| ORRA-0837_ViseStand_CastFoot | PASS | 9368 | 4 | 0.54 x 0.55 x 1.17 |  |
| ORRA-0838_TiltBins_WallRack | PASS | 20860 | 2 | 0.68 x 0.29 x 0.72 |  |
| ORRA-0839_ClampLamp_BendableNeck | PASS | 14152 | 3 | 0.14 x 0.43 x 0.66 |  |
| ORRA-0840_FumeArm_SwingFunnel | PASS | 11856 | 4 | 0.97 x 1.33 x 1.07 |  |
| ORRA-1321_JoinersIsland_FourVises | PASS | 62936 | 5 | 2.60 x 1.79 x 1.11 |  |
| ORRA-1322_ToolStore_GlazedDoors | PASS | 63800 | 2 | 2.43 x 0.77 x 2.21 |  |
| ORRA-1323_ToolWall_LongSaws | WARN | 44016 | 2 | 3.33 x 0.21 x 1.56 | WARN `texel_density`: M_BM_RopeFibre: 3.26x the density its 0.125 m tile implies |
| ORRA-1324_LogCradle_ChainDogs | PASS | 27033 | 3 | 3.84 x 1.74 x 1.31 |  |
| ORRA-1325_TimberRack_ThreeTiers | WARN | 21656 | 9 | 3.74 x 1.21 x 2.32 | WARN `texel_density`: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies |
| ORRA-1326_OffcutBay_FourStalls | PASS | 34350 | 11 | 2.18 x 0.83 x 1.69 |  |
| ORRA-1327_CarKiln_ArchDoor | PASS | 69408 | 10 | 2.96 x 5.68 x 4.79 |  |
| ORRA-1327_CarKiln_WareCar | WARN | 54890 | 3 | 1.20 x 2.08 x 1.50 | WARN `pivot`: origin is 0.060 m outside the bounds |
| ORRA-1327_CarKiln_HingedDoor | WARN | 5934 | 2 | 1.57 x 0.18 x 1.66 | WARN `pivot`: origin is 0.095 m outside the bounds<br>WARN `degenerate_triangles`: 4 of 5934 triangles have (near) zero area |
| ORRA-1328_TwinWheels_BeltDrive | PASS | 32686 | 4 | 2.30 x 1.38 x 2.68 |  |
| ORRA-1329_WareTrolley_SixTiers | PASS | 70312 | 1 | 1.97 x 0.84 x 2.03 |  |
| ORRA-1330_LoftTable_SewingMachine | WARN | 69608 | 7 | 3.84 x 1.87 x 1.22 | WARN `texel_density`: M_BM_DyedClothAtlas: 2.63x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.46x the density its 0.125 m tile implies |
| ORRA-1331_ClothRack_FiveBolts | WARN | 44590 | 3 | 1.94 x 0.96 x 1.84 | WARN `texel_density`: M_BM_RopeFibre: 2.44x the density its 0.125 m tile implies |
| ORRA-1332_WholeSail_RepairHoist | WARN | 48920 | 1 | 3.49 x 0.67 x 4.20 | WARN `pivot`: origin is 0.659 m outside the bounds<br>WARN `texel_density`: M_BM_RopeFibre: 2.6x the density its 0.125 m tile implies |
| ORRA-1333_FittingForms_CoatAndSmock | PASS | 54444 | 4 | 2.24 x 0.86 x 1.75 |  |
| ORRA-1334_BroadLoom_OverheadBeater | WARN | 34592 | 6 | 2.49 x 2.15 x 2.02 | WARN `texel_density`: M_BM_RopeFibre: 3.95x the density its 0.125 m tile implies |
| ORRA-1335_SpoolCreel_FortyEight | PASS | 63008 | 4 | 1.94 x 1.75 x 1.88 |  |
| ORRA-1336_TannersTable_StoneTrough | PASS | 39282 | 4 | 3.53 x 1.10 x 1.98 |  |
| ORRA-1337_MachineBench_PillarDrill | PASS | 29878 | 5 | 2.60 x 0.98 x 1.82 |  |
| ORRA-1338_RevolvingPartsCabinet_EightSides | PASS | 92704 | 2 | 0.97 x 1.08 x 1.81 |  |
| ORRA-1339_RiseFallLamp_ThreeShades | PASS | 28260 | 6 | 1.77 x 0.35 x 1.58 |  |
| ORRA-1340_ForgeHood_FanDrum | PASS | 18236 | 8 | 2.57 x 1.23 x 1.90 |  |

## Batch-level

- PASS `textures:M_BM_BarkFissured`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_BrassAged`: BC, N, ORM at 512 px
- PASS `textures:M_BM_CandleWax`: BC, N, ORM at 256 px
- PASS `textures:M_BM_CastIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_ClothStriped`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_DyedClothAtlas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCeramic`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_GlazedCream`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_HarborCopperPatina`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_IronPaintGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_JointGrit`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenCopper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_KitchenTimber`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Dark`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LeatherTan_Raw`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LimePlaster`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LimestoneWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_LinenClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Ochre`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Sage`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_LinenOat_Slate`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_NoticePaper`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_OvenBrick`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintRedClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSageGreen`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_PaintSlateBlue`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RailIron`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_RopeFibre`: BC, N, ORM at 512 px
- PASS `textures:M_BM_SailCanvas`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SailTanned`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_SteelWorn`: BC, N, ORM at 512 px
- PASS `textures:M_BM_StrawPacked`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_Terracotta`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_TimberWeathered`: BC, N, ORM at 2048 px
- PASS `textures:M_BM_WetClay`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WillowRod`: BC, N, ORM at 512 px
- PASS `textures:M_BM_WoolBlanket`: BC, N, ORM at 1024 px
- PASS `textures:M_BM_WoolCheck`: BC, N, ORM at 1024 px
- PASS `reference_cube`: re-imports as [1.0, 1.0, 1.0] m; raw FBX is in centimetres (UnitScaleFactor 1): right size with or without unit conversion
