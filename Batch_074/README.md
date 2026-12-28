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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0311_WindowSeat_Bench1m6 | companion | 1.63 x 0.57 x 0.55 | one-off | 24,536 | 2 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-0311_WindowSeat_CushionPair | companion | 0.38 x 0.74 x 0.45 | one-off | 14,400 | 1 | on the seat in the corner: the side wall is the plane x = 0 at +X, the cushions lean against it |
| ORRA-0091_NetMending_NetAndShuttle | companion | 0.77 x 0.49 x 0.04 | one-off | 19,024 | 1 | centre of the base, resting on a table or shelf; the net spreads over 0.55 x 0.42 m |
| ORRA-0091_NetMending_TwineBall | companion | 0.36 x 0.16 x 0.11 | one-off | 11,510 | 1 | under the ball, resting on a table; the loose end runs 0.30 m to +X |
| ORRA-0294_Mug_BlueGlazeRun | companion | 0.12 x 0.09 x 0.1 | one-off | 5,192 | 2 | centre of the base, resting on a table or shelf |
| ORRA-0288_BreadBoard_TornLoaf | companion | 0.43 x 0.29 x 0.12 | one-off | 3,866 | 2 | centre of the base, resting on a table or shelf |
| ORRA-0317_Jar_DriedLavender | companion | 0.26 x 0.33 x 0.44 | one-off | 9,626 | 1 | centre of the base, resting on a table or shelf |
| ORRA-0319_Boots_WorkPairLaced | companion | 0.28 x 0.36 x 0.25 | one-off | 26,008 | 1 | between the heels on the floor, toes towards -Y (Unreal: +Y) |
| ORRA-0310_ChairBack_CoatAndScarf | companion | 0.7 x 0.21 x 0.65 | one-off | 12,656 | 1 | same as the dining chair ORRA-0310 (centre of its seat at floor level): put both at one place with one yaw |
| ORRA-0036_BalconyRailing_Iron2m | companion | 2 x 0.09 x 0.95 | one-off | 11,548 | 1 | middle of the opening at floor level, on the line of the railing; outside is +Y (Unreal: -Y) |
| ORRA-0091_BalconyRailing_NetsDrying | companion | 1.57 x 0.18 x 0.73 | one-off | 50,820 | 2 | same as the balcony railing: middle of the opening at floor level, on the line of the railing. The nets hang on the room side (-Y) |
| ORRA-0314_Curtain_LinenInTheWind | companion | 1.7 x 0.48 x 1.91 | one-off | 23,772 | 0 | on the floor under the curtain rail, middle; the wall lies 85 mm behind it at +Y, the wind blows the cloth into the room towards -Y and -X |
| ORRA-0273_ShelfPot_TrailingHeartLeaf | companion | 0.36 x 0.43 x 1.14 | one-off | 6,543 | 1 | under the pot, 0.10 m behind the front edge of the shelf; the shoots hang down to 0.85 m below it at -Y (Unreal: +Y) |
| ORRA-0298_WallShelf_KitchenWare | companion | 1.1 x 0.24 x 0.87 | one-off | 15,932 | 4 | at the wall face (y = 0), middle, top of the lower board; hang it 1.35 m above the floor. The front looks to -Y (Unreal: +Y) |
| ORRA-0362_FishCounter_MackerelOnIce | companion | 1.54 x 1.07 x 0.93 | one-off | 75,304 | 1 | centre of the base at ground level |
| ORRA-0363_HangingScale_PanWithFish | companion | 0.44 x 0.36 x 1.02 | one-off | 24,548 | 2 | top of the upper ring: hang it on a hook or a pole; the pan hangs 1.02 m below |
| ORRA-0264_MarketLamp_WireCage | companion | 0.3 x 0.3 x 0.45 | one-off | 8,492 | 1 | top of the ring; the lamp hangs from a hook or a chain |
| ORRA-0361_PearCrate_Heaped | companion | 0.64 x 0.48 x 0.37 | one-off | 31,386 | 2 | centre of the base at ground level |
| ORRA-0362_IceTub_Zinc | companion | 0.66 x 0.6 x 0.29 | one-off | 8,540 | 1 | centre of the base at ground level |
| ORRA-0363_CounterSet_WeightsAndBags | companion | 0.55 x 0.46 x 0.25 | one-off | 8,480 | 3 | centre of the base, resting on a table |
| ORRA-0379_StallFrame_LashedPoles | companion | 3.8 x 3.27 x 2.78 | one-off | 51,394 | 6 | middle of the footprint on the ground; the customer stands at -Y (Unreal: +Y) |
| ORRA-0379_StallCloth_StripedInTheWind | companion | 3.57 x 3.64 x 1.13 | one-off | 20,372 | 0 | same as the frame StallFrame_LashedPoles: put both at one place with one yaw |
| ORRA-0166_FigTree_OldLeaning | companion | 5.79 x 5.26 x 4.74 | one-off | 100,904 | 3 | centre of the trunk at ground level (z = 0); the stem goes 0.3 m below ground; the crown leans towards +X |
| ORRA-0175_FigBough_OverTheGate | companion | 3.22 x 1.54 x 1.11 | one-off | 17,415 | 2 | cut end of the bough, 10 cm inside the wall or stem it grows from; it reaches 2.6 m towards +X |
| ORRA-0194_LavenderClump_InFlower | companion | 1.64 x 1.66 x 0.98 | one-off | 50,372 | 0 | middle of the clump at ground level |
| ORRA-0188_RosemaryShrub_Upright | companion | 1.19 x 1.25 x 1 | one-off | 50,198 | 0 | middle of the shrub at ground level |
| ORRA-0271_GardenTable_Planks1m8 | companion | 1.8 x 0.84 x 0.75 | one-off | 13,460 | 5 | centre of the base at ground level |
| ORRA-0317_EnamelJug_GardenSprigs | companion | 0.38 x 0.3 x 0.48 | one-off | 9,204 | 2 | centre of the base, resting on a table; the spout points to -X, the handle to +X |
| ORRA-0299_TeaTowel_OverTableEdge | companion | 0.48 x 0.38 x 0.33 | one-off | 21,696 | 0 | on the top edge of the table: y = 0 is the edge, the table lies at +Y, the towel hangs down at -Y (Unreal: +Y) |
| ORRA-0401_HandcartLoad_Melons | companion | 1.51 x 0.78 x 0.64 | one-off | 31,210 | 3 | same as the handcart ORRA-0401 (on the ground under the axle): put both at one place with one yaw |
| ORRA-0364_Melon_CutOnBoard | companion | 0.48 x 0.34 x 0.25 | one-off | 3,834 | 3 | centre of the base, resting on a table |
| ORRA-0320_WashBasket_HeapedLinen | companion | 0.62 x 0.58 x 0.48 | one-off | 70,032 | 1 | middle of the bottom, on the ground |
| ORRA-0320_WashBasket_FoldedLinen | companion | 0.7 x 0.48 x 0.36 | one-off | 38,020 | 2 | middle of the bottom, on the ground |
| ORRA-0277_WashLine_ThreeSheets | companion | 2.48 x 0.36 x 1.32 | one-off | 43,864 | 0 | wall plate at the left end of the line (x = 0), the wall looks to +X; the other plate sits at x = 2.48 |
| ORRA-0311_Cat_AsleepCurled | companion | 0.32 x 0.37 x 0.15 | one-off | 59,756 | 1 | centre of the curled body on the seat, 4 mm below the coat so that it sinks into a cushion; head at -X -Y (Unreal: -X +Y) |
| ORRA-0424_Swallow_Gliding | companion | 0.23 x 0.39 x 0.04 | one-off | 30,564 | 0 | middle of the body, flying towards +X |
| ORRA-0424_Swallow_TightTurn | companion | 0.23 x 0.21 x 0.27 | one-off | 30,564 | 0 | middle of the body, flying towards +X and turning to the right |
| ORRA-0424_Swallow_OnTheWire | companion | 0.13 x 0.04 x 0.16 | one-off | 12,132 | 1 | top of the wire or ledge under the feet; looks along +X, the wire runs along Y |
| ORRA-0439_SwallowNest_OnTheWall | companion | 0.16 x 0.11 x 0.11 | one-off | 10,838 | 1 | middle of the rim on the wall; the wall lies at +Y, the nest reaches 12 mm into it |
| ORRA-0439_SwallowNest_RowOfThree | companion | 0.57 x 0.09 x 0.14 | one-off | 31,864 | 1 | middle of the rim of the middle nest on the wall; the nests reach 12 mm into it |

### Notes per asset

* **ORRA-0311_WindowSeat_Bench1m6**: Window seat: panelled front in green paint worn to the timber, three boards on top, striped mattress. 1.62 x 0.57 m, seat 0.53 m high. The cat, the cushions and a person's things go on z = 0.535.
* **ORRA-0311_WindowSeat_CushionPair**: Two loose cushions leaning in the corner of the window seat, one in striped cloth, one quilted in red clay. They sink 3 mm into the seat.
* **ORRA-0091_NetMending_NetAndShuttle**: Net being mended: real knotted meshes of 42 mm in soft folds, wooden netting shuttle wound with twine. Lies on any table.
* **ORRA-0091_NetMending_TwineBall**: Ball of net twine, 104 mm across, wound in changing directions, with a loose end on the table.
* **ORRA-0294_Mug_BlueGlazeRun**: Stoneware mug, blue glaze that ran down over the pale body. 98 mm high, 0.3 litres.
* **ORRA-0288_BreadBoard_TornLoaf**: Half a loaf, torn, not cut, on a board with a handle; crumbs on the board and on the table.
* **ORRA-0317_Jar_DriedLavender**: Stoneware jar with runs of blue glaze, filled with dried lavender. 0.17 m high, 0.45 m with the flowers.
* **ORRA-0319_Boots_WorkPairLaced**: Pair of worn brown work boots with laces, put down as they were taken off. 0.25 m high, 0.28 m long.
* **ORRA-0310_ChairBack_CoatAndScarf**: Slate-blue knitted coat hung over the back of the dining chair ORRA-0310, with a red clay scarf on top. The cloth is shaped round that chair; other chairs need their own fit.
* **ORRA-0036_BalconyRailing_Iron2m**: Balcony railing of green iron for an opening of 2.00 m: fixed to both reveals and on two feet. 0.95 m high, gaps of 0.10 m between the bars.
* **ORRA-0091_BalconyRailing_NetsDrying**: Fishing nets hung over the balcony railing to dry: three skeins of net twine, a net with real meshes tied up at four places, two floats. Fits any rail up to 45 mm wide whose top lies at 0.95 m.
* **ORRA-0314_Curtain_LinenInTheWind**: Thin linen curtain in the wind on a brass rail with rings and two brackets. Rail 1.24 m, cloth 0.92 m wide and 1.98 m long. Still mesh; for movement use a wind function in the material or cloth simulation.
* **ORRA-0273_ShelfPot_TrailingHeartLeaf**: Trailing plant with heart-shaped leaves in a clay pot for a wall shelf. The shoots reach forward over the shelf edge and hang up to 0.85 m down.
* **ORRA-0298_WallShelf_KitchenWare**: Two wall shelves on iron brackets with the ware of the kitchen: lidded jar, blue jug, glass of olives, stacked bowls, clay pot, copper pot. The left end of both boards is free for the trailing plant.
* **ORRA-0362_FishCounter_MackerelOnIce**: Counter-high timber bin with broken ice, twelve mackerel and bladder weed over the edges. 1.50 x 0.92 m, 0.88 m high. Customers stand at -Y (Unreal: +Y).
* **ORRA-0363_HangingScale_PanWithFish**: Hanging scale: chain, brass spring balance with a pointer over plain marks, three chains and a beaten brass pan with a mackerel in it. 1.02 m long, pan 0.36 m wide. For a swinging scale rotate it about the pivot.
* **ORRA-0264_MarketLamp_WireCage**: Market lamp with green enamel shade, ribbed glass and wire cage, on a short chain. 0.45 m long. Put a point light of about 2700 K at the connection point `light`.
* **ORRA-0361_PearCrate_Heaped**: Slatted crate heaped with ripe pears, leaves between them. 0.62 x 0.44 m.
* **ORRA-0362_IceTub_Zinc**: Zinc tub with two drop handles, heaped with broken ice. 0.60 m across, 0.30 m high with the ice. Stands beside the fish or under the counter.
* **ORRA-0363_CounterSet_WeightsAndBags**: For the counter: four brass weights on a small board, a filled paper bag with twisted mouth, a pile of wrapping paper and string.
* **ORRA-0379_StallFrame_LashedPoles**: Market frame of rough poles, held together by rope lashings. Posts 3.20 x 2.40 m apart, clear height 2.40 m in front and 2.10 m behind. Four iron rings hang from the front pole (connection points ring_1 to ring_4) for lamp, scale or baskets.
* **ORRA-0379_StallCloth_StripedInTheWind**: Yellow-striped market cloth over the frame of poles; its front edge blows up in the wind. 3.44 m wide, 0.9 m free in front of the pole. Still mesh without collision; for movement use a wind function on the free edge.
* **ORRA-0166_FigTree_OldLeaning**: Old fig tree with a leaning stem and a wide low crown, lobed leaves and 62 figs. 5.6 m wide, 4.2 m high, clear height under the crown about 1.4 m.
* **ORRA-0175_FigBough_OverTheGate**: Fig bough that hangs into the picture over a gate or a wall: finely cut leaves for close view and 21 figs. 2.8 m long, 1.7 m wide. Set it 2.2 to 2.6 m above the path.
* **ORRA-0194_LavenderClump_InFlower**: Full lavender clump with 300 flower spikes, 1.3 m wide, 0.8 m high. Grey-green foliage. Repeat with different turns along walls and paths, 0.9 m apart.
* **ORRA-0188_RosemaryShrub_Upright**: Rosemary shrub: 46 woody stems with upright shoots, needles and a few small flowers. About 1.2 m wide, 0.95 m high.
* **ORRA-0271_GardenTable_Planks1m8**: Plank table that lives outdoors: six weathered boards, legs with stretchers. 1.80 x 0.84 m, 0.745 m high.
* **ORRA-0317_EnamelJug_GardenSprigs**: Tall enamel jug, cream with blue rim, foot and handle, with a few flowering sprigs. 0.32 m high, about 4 litres.
* **ORRA-0299_TeaTowel_OverTableEdge**: Linen tea towel with slate-blue stripes, folded once, half on the table, half over its edge. 0.46 m wide, hangs 0.30 m. For any table with a straight edge.
* **ORRA-0401_HandcartLoad_Melons**: Load for the handcart ORRA-0401: 21 striped melons, one cut in half, a wedge and a jute sack. Made to lie on the floor of that cart (z = 0.575 m).
* **ORRA-0364_Melon_CutOnBoard**: Melon cut open on a board: one half and a wedge, with a knife and a few seeds. For a stall or a kitchen table.
* **ORRA-0320_WashBasket_HeapedLinen**: Round washing basket with two twisted handles, heaped with clean linen; a blue cloth hangs over the rim. 0.60 m across, 0.47 m high.
* **ORRA-0320_WashBasket_FoldedLinen**: Oval washing basket with folded linen, white, slate blue and striped, ready to be carried home. 0.68 x 0.46 m.
* **ORRA-0277_WashLine_ThreeSheets**: Washing line between two walls 2.48 m apart: that is the clear width of the arcade ORRA-1241. Two white sheets and a blue cloth, held by six pegs, blown a little to one side. Hang it at 2.1 to 2.4 m. No collision; people walk through.
* **ORRA-0311_Cat_AsleepCurled**: Tabby cat asleep, rolled up on its side, chin on the forepaws, tail laid round the front. 0.32 x 0.36 m, 0.14 m high. Still mesh with short fur locks; joint points are in rig_joints.json. Lies on WindowSeat_Bench1m6.
* **ORRA-0424_Swallow_Gliding**: Swallow in a glide, wings open, forked tail closed. Span 0.39 m, 0.23 m long. Slate-blue back, clay-red throat, pale belly. Move it along a spline; the wings do not beat.
* **ORRA-0424_Swallow_TightTurn**: The same species in a steep turn: wings drawn back, body rolled to the side, tail feathers spread. For the inside of a curve in the flight path.
* **ORRA-0424_Swallow_OnTheWire**: Swallow at rest, wings folded over the root of the forked tail. 0.10 m above the wire, tail 0.07 m below it. The toes close round a wire of 10 mm; on a flat ledge they sink in by 5 mm.
* **ORRA-0439_SwallowNest_OnTheWall**: Mud nest of a swallow: half a bowl of pellets with straw, stuck to a wall under an overhang. 0.15 m wide, 0.10 m deep.
* **ORRA-0439_SwallowNest_RowOfThree**: Three mud nests of different age side by side and the first pellets of a fourth. 0.55 m wide. Set it into the shoulder of a bridge arch or under a beam.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFig | 0.8 | 1024 px |  |
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BladderWeed | 0.2 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrumb | 0.25 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_ClothStripedYellow | 1.0 | 1024 px |  |
| M_BM_CopperPipe | 0.5 | 512 px |  |
| M_BM_EarthPacked | 2.0 | 2048 px |  |
| M_BM_Enamel | 0.4 | 1024 px |  |
| M_BM_Enamel_RimBlue | 0.4 | 1024 px | 0.17 x 0.3 x 0.5, everywhere |
| M_BM_Eyes | 0.02 | 512 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GlazedCream_GlazeBlue | 0.5 | 1024 px | 0.22 x 0.37 x 0.64, everywhere |
| M_BM_GlazedCream_SlateBlue | 0.5 | 1024 px | 0.3 x 0.43 x 0.56, everywhere |
| M_BM_Horn | 0.1 | 512 px |  |
| M_BM_IceShards | 0.3 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan_Dark | 0.5 | 1024 px | 0.62 x 0.52 x 0.46, everywhere |
| M_BM_LinenOat | 1.0 | 1024 px |  |
| M_BM_LinenOat_Slate | 1.0 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_LinenQuilted_Clay | 0.36 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_MelonSkins | 1.0 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SkinCatTabby | 0.753 | 2048 px |  |
| M_BM_SkinMackerel | 1.0 | 2048 px |  |
| M_BM_SkinSwallow | 0.3062 | 1024 px |  |
| M_BM_SkinSwallowAtRest | 0.1667 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_MarketBrown | 2.0 | 2048 px | 0.7 x 0.54 x 0.41, everywhere |
| M_BM_WashLinen | 0.4 | 1024 px |  |
| M_BM_WashLinen_Blue | 0.4 | 1024 px | 0.4 x 0.53 x 0.7, everywhere |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolKnit_Clay | 0.24 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_WoolKnit_Slate | 0.24 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_WrapPaper | 0.5 | 512 px |  |
| M_BM_ZincSheet | 0.5 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 24 passed clean, 16 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0091_NetMending_NetAndShuttle: texel_density: M_BM_RopeFibre: 5.3x the density its 0.125 m tile implies
* ORRA-0091_NetMending_NetAndShuttle: duplicate_faces: 20 triangles duplicate another one in the same place
* ORRA-0091_NetMending_TwineBall: texel_density: M_BM_RopeFibre: 5.02x the density its 0.125 m tile implies
* ORRA-0288_BreadBoard_TornLoaf: normals: 0 zero-length/non-finite, 1.23% of corners oppose their face
* ORRA-0310_ChairBack_CoatAndScarf: pivot: origin is 0.327 m outside the bounds
* ORRA-0091_BalconyRailing_NetsDrying: pivot: origin is 0.248 m outside the bounds
* ORRA-0091_BalconyRailing_NetsDrying: texel_density: M_BM_RopeFibre: 3.53x the density its 0.125 m tile implies
* ORRA-0314_Curtain_LinenInTheWind: pivot: origin is 0.367 m outside the bounds
* ORRA-0298_WallShelf_KitchenWare: texel_density: M_BM_FoodSkins: 7.7x the density its 1.0 m tile implies
* ORRA-0362_FishCounter_MackerelOnIce: texel_density: M_BM_SkinMackerel: 4.56x the density its 1.0 m tile implies
* ORRA-0363_HangingScale_PanWithFish: texel_density: M_BM_SkinMackerel: 4.83x the density its 1.0 m tile implies
* ORRA-0363_CounterSet_WeightsAndBags: texel_density: M_BM_RopeFibre: 4.98x the density its 0.125 m tile implies
* ORRA-0379_StallFrame_LashedPoles: texel_density: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies
* ORRA-0379_StallCloth_StripedInTheWind: pivot: origin is 2.218 m outside the bounds
* ORRA-0379_StallCloth_StripedInTheWind: texel_density: M_BM_RopeFibre: 3.54x the density its 0.125 m tile implies
* ORRA-0166_FigTree_OldLeaning: texel_density: M_BM_FoodSkins: 3.04x the density its 1.0 m tile implies
* ORRA-0175_FigBough_OverTheGate: texel_density: M_BM_FoodSkins: 3x the density its 1.0 m tile implies
* ORRA-0401_HandcartLoad_Melons: pivot: origin is 0.573 m outside the bounds
* ORRA-0401_HandcartLoad_Melons: texel_density: M_BM_RopeFibre: 3.16x the density its 0.125 m tile implies
* ORRA-0277_WashLine_ThreeSheets: texel_density: M_BM_RopeFibre: 3.38x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.


## Materials to set up by hand
* **Translucent:** `M_BM_LampGlass` (lamp, storage jar). **Emissive** without textures: `M_BM_LampGlow` (bulb).
* `M_BM_FoliageAtlas` (tree, bough, shrubs, lavender, sprigs, pot plant) is **two-sided**. The leaves are modelled, so no opacity mask is needed.
* Painted skins: `M_BM_SkinMackerel`, `M_BM_SkinCatTabby`, `M_BM_SkinSwallow`, `M_BM_SkinSwallowAtRest` belong to these meshes only.
* New surfaces that can be reused: `M_BM_IceShards`, `M_BM_BladderWeed`, `M_BM_WashLinen`, `M_BM_Enamel`, `M_BM_ZincSheet`, `M_BM_BarkFig`, `M_BM_MelonSkins`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures show the pieces with finished ones of earlier batches (construction kit, range, chair, wash fountain, handcart, stone bridge, punt and others). Water, ground and the figure are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder. `python scenes.py` places and checks the assemblies and renders their pictures; it needs the whole repository. The placements are in `validation/scenes/<name>/placements.csv` with Unreal values.

## Tests
* **Overlaps:** in five assembled places (kitchen, market, garden, washing arcade, bridge arch) every pair of collision bodies was compared. No two pieces stand in each other by accident; twelve pairs overlap on purpose: walls that meet in a corner, window sashes in their frame, the coat on its chair, the nets on their railing, the arcade on the wash trough and its neighbour, and the two parts of the bridge.
* **Faces in the same plane:** none between two neighbouring pieces. Inside a piece the check found 3 cm² under one foot of the window bench and 26 cm² at the sack on the melon cart.
* **Walking:** a body of the player's size (0.36 m radius, 1.92 m tall) reaches all 11 targets in kitchen, market, garden and washing arcade. The bridge arch stands in water and has no walking target. This is a geometric check with a stand-in for the character, not a walk in Unreal.
* **Direction of the faces:** 40 of 40 pieces face outward.
* **Files:** every FBX was imported again into an empty Blender scene: 40 files, no failure. 16 files carry a notice: finer or coarser texture detail than the usual value on small parts (13), origin outside the body on purpose because the piece hangs on another one (5), faces lying on each other where threads of the net cross (1), one hint about face directions at the crumb of the loaf (1). Results per piece are in `validation/`.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Curtain, stall cloth, sheets and birds are frozen in one pose. For movement use a wind function in the material or cloth simulation.
* **The ice is opaque and looks a little like paper scraps close up.** You cannot look into the splinters. Translucent splinters would cost a lot of drawing time with more than 600 pieces in one bin.
* **Goods are part of the mesh.** Fish, pears, melons, shelf ware and linen cannot be picked up one by one.
* **Thin parts** (cat's whiskers, net, twine, lavender stalks) may shimmer in the distance. Check them with temporal anti-aliasing.
* **Open on the hidden side, on purpose:** the swallow nests (side that sits on the wall) and the fig bough (cut end that goes into a limb of the tree). Do not hang them free in the air.
* **The swallow nests look a little woven.** The mud pellets lie in regular rows; real nests are more irregular.
* **Heavy pieces:** see the triangle column. They are meant for Nanite; without it use the reduced levels from tool O.
* **My reading of the pictures:** back sides, undersides and everything outside the frame of the picture are my own additions.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0401_HandcartLoad_Melons`: the neck of the tied sack is closed. Origin, size, connection points, collision and material names are unchanged.
