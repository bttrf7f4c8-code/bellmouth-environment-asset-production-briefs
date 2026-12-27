# Batch_074 - Still life of the concept pictures

40 meshes for five places of the concept pictures: the **kitchen window**, the **fish market**, the **garden table**, the **washing arcade** and the **arch of the stone bridge** with its swallows.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to (window seat 0311, fish 0362, washing line 0277 and so on).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept pictures were used for look and proportion; they are not part of this folder, and no picture was traced or used as a texture.

Yaw is given for Blender; **in Unreal it has the opposite sign**. Whoever uses a piece stands at -Y (Unreal: +Y).

## 1. Kitchen window
| Piece | Goes on | Remark |
|---|---|---|
| `WindowSeat_Bench1m6` | wall face, on the floor | 1.62 m wide, seat with a striped cushion |
| `WindowSeat_CushionPair` | seat; the plane x = 0 is the wall they lean against | |
| `Cat_AsleepCurled` | seat | still animal, no skeleton. Hide the collision if she is to be petted |
| `ChairBack_CoatAndScarf` | same origin and yaw as `DiningChair` (0310) | the chair is not included |
| `WallShelf_KitchenWare` | wall face, 1.35 m above the floor | the ware is part of the mesh |
| `ShelfPot_TrailingHeartLeaf` | shelf or sill, 0.10 m behind its front edge | shoots hang 0.8 m down |
| `Curtain_LinenInTheWind` | floor under the rail, the wall 85 mm behind it | rail 2.25 m high, for an opening up to 1.1 m wide |
| `BalconyRailing_Iron2m`, `BalconyRailing_NetsDrying` | same origin and yaw | between two walls or piers 2.0 m apart |
| `Mug_BlueGlazeRun`, `BreadBoard_TornLoaf`, `Jar_DriedLavender`, `NetMending_NetAndShuttle`, `NetMending_TwineBall`, `Boots_WorkPairLaced` | table or floor | |

## 2. Fish market
1. `StallFrame_LashedPoles` on the ground: posts 3.2 x 2.4 m apart. `StallCloth_StripedInTheWind` on the same origin and yaw.
2. The points `ring_1` to `ring_4` of the front pole carry `MarketLamp_WireCage` and `HangingScale_PanWithFish` (its pan hangs 1.02 m lower, about 1.48 m above the ground).
3. `FishCounter_MackerelOnIce`, `PearCrate_Heaped`, `IceTub_Zinc`, `CounterSet_WeightsAndBags` below, as you like.

Put a point light of about 2700 K on `light` of the lamp.

## 3. Garden table
`FigTree_OldLeaning` (101,000 triangles, leans towards +X), `FigBough_OverTheGate` (cut end goes 10 cm into a wall or stem), `LavenderClump_InFlower` every 0.9 m along a path, `RosemaryShrub_Upright`, `GardenTable_Planks1m8`, `EnamelJug_GardenSprigs`, `TeaTowel_OverTableEdge` (its origin is the top edge of the table, the table lies at +Y).

## 4. Washing arcade
`WashLine_ThreeSheets` fits between two walls 2.48 m apart: that is the clear width of an arch of `WashFountain_ArcadeBay` (1241, Batch_023). Origin 0.26 m beside the middle of the left pier, 0.27 m behind the front face, 2.34 m high. `WashBasket_HeapedLinen`, `WashBasket_FoldedLinen`, `Melon_CutOnBoard`; `HandcartLoad_Melons` on the origin and yaw of `Handcart` (0401).

## 5. Bridge arch
`SwallowNest_OnTheWall` and `SwallowNest_RowOfThree`: the wall lies at +Y and the nests reach 12 mm into it. `Swallow_Gliding`, `Swallow_TightTurn` and `Swallow_OnTheWire` are still poses without a skeleton; move the flying ones along a spline.
