# Batch_025 - Farms, fields and gardens: household and communal versions

Catalog rows **ORRA-0701 to ORRA-0720** (variant V2, compact household garden scale) and **ORRA-1201 to ORRA-1220** (variant V3, larger communal farm scale): 40 assets and
12 companion pieces. They are the small and the large sister of the farm set `ORRA-0201` to `0220` (Batch_009).

Each has its own structure, none is a scaled copy: the small raised bed is a planter table, the large one a two-level stone bed with steps; the small bean support is a wigwam of poles, the
large one an arch to walk through. The set follows the project owner's concept picture of the farm: green iron greenhouse with a curved glass roof and open ridge vents, stone-lined channel
with a sluice gate and hand wheel, rows of red-stalked chard, copper downpipe, green garden gate between stone piers.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## How the pieces fit
* **z = 0 is the ground.** Fronts look to -Y (Unreal: +Y). Rows, walls, fences and channels run along +X; the next piece goes on the `end` point.
* **Fields** (`0203`, `1203`, `1204`, `1206`, `1207`): z = 0 is the *mean* ground level, furrows lie a few centimetres lower. Lay the landscape 5 to 8 cm lower under them.
  Ridges are 0.60 m apart in all pieces. `1204`, `1206` and `1207` repeat in both directions. `1203` turns by 22.5 degrees on a radius of 12 m.
* **Garden plots** (`0703`, `0704`, `0706`) run out flat at their edges and can lie on any even ground.
* **Grain** `1205` has no soil of its own; put it on a field or on brown ground.
* **Channel** `1211`: needs a slot in the landscape, 1.6 m wide and 0.8 m deep, or a bank on both sides. Water is a separate mesh; behind a gate it lies 0.14 m lower.
* **Gates:** the leaves stand on the `hinge...` points of the fixed part and open towards -Y. The wagon gateway takes `WagonLeaf` twice, the right one mirrored (scale X = -1).
* **Against a wall** (back at y = 0): lean-to frame `0716`, tool cupboard `0718`.

## The large greenhouse, ORRA-1216
A row of pieces along X, 3 m each, 6.2 m wide, 4.6 m high. The shortest house is `Gable` + `DoorBay` + `Gable`; the picture shows six bays.
| Step | Piece | Place (bay number k = 0, 1, 2 ...) |
|---|---|---|
| 1 | `GlassHall_Bay` or `GlassHall_DoorBay` | x = 3 k, turned by 0 |
| 2 | `GlassHall_Gable` | x = 0, turned by 0, and once more at the end of the last bay, turned by 180 |
| 3 | `GlassHall_DoorLeaf` | `door_hinge` point of the door bay; turns outwards (towards -Y) |
| 4 | `GlassHall_VineRow` | on the beds, z = 0.05: y = 1.15 and 1.80, or -1.15 and -1.80, one per bay |
| 5 | `GlassHall_Staging` | on the flagged side of the door bay or along the path |

The door bay keeps its path side free for walking. Glass has the slot `M_BM_PaneGlass`: use a translucent material and switch Nanite off for this slot (see `UNREAL_IMPORT.md`).

## Sizes
| Row | Household (V2) | Communal (V3) |
|---|---|---|
| 01 Raised bed | planter table, 1.4 m | two-level stone bed with steps, 4.8 m |
| 02 Herb garden | spiral of field stone, 1.8 m | round garden with a basin, 5 m |
| 03 Ploughed field | dug plot with kneeling boards | ridges on a curve, 12 m radius |
| 04 Harvested field | small patch with one stook | 6 x 6 m with cart ruts, three stooks |
| 05 Tall grain | clump with flowers | block with a trodden lane, 4 x 3 m |
| 06 Young grain | sown square with bird strings | drilled block, 4 x 3 m |
| 07 Vegetable row | glass bells over single plants | field with chard, cabbage, leek and beans |
| 08 Bean trellis | wigwam of seven poles | arch to walk through, 4 m |
| 09 Berry row | one bush in willow hoops | double row of canes on T-posts |
| 10 Orchard support | willow collar for one tree | two trees trained flat on wires |
| 11 Irrigation channel | clay gutter on stones | stone channel with sluice gate |
| 12 Trough and tap | dip barrel | three stepped tanks with a pump |
| 13 Fence | bent willow edging | dry-stone wall with a rail |
| 14 Windbreak | movable reed screen | high woven fence with braces |
| 15 Gate | garden gate between piers | wagon gateway with a side gate |
| 16 Greenhouse | cold frame on a house wall | iron greenhouse in 3 m bays |
| 17 Compost | round willow basket | three bays under a roof |
| 18 Tool shelter | cupboard with two doors | open barn with a hay loft, 6 m |
| 19 Harvest crates | gathering trug | sorting stand with twelve crates |
| 20 Hay | hay on three poles | thatched rick on staddle stones |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0701_PlanterTable_Yard | primary | 1.41 x 0.75 x 1.03 | one-off | 20,468 | 3 | centre of the base at ground level |
| ORRA-0702_HerbSpiral_FieldStone | primary | 1.4 x 1.61 x 1.13 | one-off | 51,494 | 2 | centre on the ground |
| ORRA-0703_KitchenPlot_FourRidges | primary | 2.4 x 2.4 x 1.11 | 2.4 x 2.4 x 0 | 13,352 | 1 | middle of the start edge, on the ground |
| ORRA-0704_StubblePatch_Stook | primary | 2.01 x 2 x 1.23 | 2 x 2 x 0 | 68,528 | 1 | middle of the start edge, on the ground |
| ORRA-0705_GrainClump_Flowers | primary | 1.4 x 1.15 x 1.18 | one-off | 18,262 | 0 | centre of the clump on the ground |
| ORRA-0706_SeedPatch_BirdStrings | primary | 1.41 x 1.41 x 0.76 | one-off | 9,569 | 0 | centre on the ground |
| ORRA-0707_ClocheRow_GlassBells | primary | 1.89 x 0.75 x 0.44 | 2 x 0 x 0 | 6,078 | 3 | start of the row at ground level |
| ORRA-0708_BeanWigwam_SevenPoles | primary | 1 x 1.08 x 2.4 | one-off | 13,422 | 1 | centre on the ground |
| ORRA-0709_BerryBush_HoopRing | primary | 1.3 x 1.21 x 1.31 | one-off | 25,790 | 1 | centre of the bush on the ground |
| ORRA-0710_TreeGuard_WickerStake | primary | 0.83 x 0.68 x 2.02 | one-off | 38,512 | 2 | where the tree stem stands, at ground level |
| ORRA-0711_ClayGutter_StoneBed | primary | 2.08 x 0.54 x 0.36 | 2 x 0 x -0.04 | 3,110 | 1 | start of the channel, ground level below its centre line |
| ORRA-0711_ClayGutter_StoneBed_Water | companion | 2 x 0.14 x 0.04 | 2 x 0 x -0.04 | 330 | 0 | same as ORRA-0711_ClayGutter |
| ORRA-0712_DipBarrel_BoardLid | primary | 1.64 x 1.3 x 1 | one-off | 10,300 | 1 | centre of the barrel on the ground |
| ORRA-0713_HoopEdging_BentWillow | primary | 2.08 x 0.06 x 0.51 | 2 x 0 x 0 | 4,950 | 1 | start of the fence line at ground level |
| ORRA-0714_ReedScreen_Movable | primary | 1.42 x 0.68 x 1.64 | one-off | 26,776 | 3 | centre between the feet on the ground |
| ORRA-0715_GardenGateway_StonePiers | primary | 2.25 x 0.64 x 1.59 | one-off | 9,824 | 2 | middle of the opening on the ground |
| ORRA-0715_GardenGateway_GreenLeaf | companion | 1.01 x 0.08 x 1.31 | one-off | 3,560 | 1 | hinge axis at ground level; the leaf points to +X |
| ORRA-0716_LeanToFrame_WallGlass | primary | 2.13 x 1.32 x 1.58 | one-off | 23,186 | 2 | on the ground at the wall, middle; the back stands against a wall at y = 0 |
| ORRA-0717_CompostBasket_Wattle | primary | 1.08 x 1.08 x 1.88 | one-off | 41,038 | 1 | centre on the ground |
| ORRA-0718_ToolCupboard_TwoDoors | primary | 1.31 x 0.96 x 2.1 | one-off | 13,200 | 1 | on the ground at the back, middle; the back stands against a wall at y = 0 |
| ORRA-0719_GatheringTrug_Vegetables | primary | 0.58 x 0.38 x 0.41 | one-off | 10,912 | 1 | centre of the underside |
| ORRA-0720_HayCock_ThreePoles | primary | 1.94 x 1.95 x 1.76 | one-off | 22,280 | 1 | centre on the ground |
| ORRA-1201_TierBed_LongTwoLevel | primary | 4.85 x 1.95 x 1.72 | one-off | 56,540 | 6 | centre on the ground, steps at the front |
| ORRA-1202_HerbCircle_DippingBasin | primary | 5.15 x 5.15 x 1.09 | one-off | 151,900 | 17 | centre on the ground |
| ORRA-1203_ContourField_Bend22 | primary | 5.28 x 4.38 x 0.23 | 4.59 x 0.91 x 0 | 8,250 | 0 | middle of the start edge, at mean ground level |
| ORRA-1204_StubbleField_CartRuts | primary | 6.04 x 6 x 1.28 | 6 x 6 x 0 | 188,448 | 3 | middle of the start edge, at mean ground level |
| ORRA-1205_GrainBlock_TroddenLane | primary | 4.89 x 3.61 x 1.28 | 4 x 3 x 0 | 83,398 | 0 | middle of the start edge on the ground |
| ORRA-1206_YoungGrain_DrilledBlock | primary | 4.21 x 3.05 x 0.26 | 4 x 3 x 0 | 13,039 | 0 | middle of the start edge, at mean ground level |
| ORRA-1207_VegetableField_ChardRows | primary | 4.33 x 3.18 x 1.83 | 4 x 3 x 0 | 26,793 | 0 | middle of the start edge, at mean ground level |
| ORRA-1208_BeanTunnel_WalkThrough | primary | 4.13 x 2.44 x 2.74 | 4 x 0 x 0 | 71,601 | 2 | start of the walk on its centre line, ground level |
| ORRA-1209_CaneRow_TPosts | primary | 4.8 x 1.48 x 2.35 | 4.8 x 0 x 0 | 60,786 | 1 | start of the row at ground level |
| ORRA-1210_Espalier_TwoTrees | primary | 4.04 x 0.28 x 2.56 | 4 x 0 x 0 | 45,830 | 1 | start of the frame line at ground level |
| ORRA-1211_SluiceChannel_HandWheel | primary | 4.01 x 2.09 x 2.53 | 4 x 0 x 0 | 19,796 | 8 | start of the channel on its centre line, z = 0 at ground level; the bed lies at -0.72 |
| ORRA-1211_SluiceChannel_HandWheel_Water | companion | 4 x 0.96 x 0.16 | 4 x 0 x -0.14 | 768 | 0 | same as ORRA-1211_SluiceChannel_HandWheel |
| ORRA-1211_SluiceChannel_Straight | companion | 4 x 2.11 x 0.99 | 4 x 0 x 0 | 10,088 | 3 | start of the channel on its centre line, z = 0 at ground level; the bed lies at -0.72 |
| ORRA-1211_SluiceChannel_Straight_Water | companion | 4 x 0.96 x 0.01 | 4 x 0 x 0 | 528 | 0 | same as ORRA-1211_SluiceChannel_Straight |
| ORRA-1212_StepTanks_HandPump | primary | 5.55 x 2.12 x 1.82 | one-off | 25,020 | 5 | centre of the middle tank on the ground; flow runs along +X |
| ORRA-1213_FieldWall_DryStoneRail | primary | 4.07 x 1.21 x 2.07 | 4 x 0 x 0 | 32,366 | 4 | start of the wall on its centre line at ground level |
| ORRA-1214_HighWattle_Braced | primary | 4.05 x 0.91 x 2.38 | 4 x 0 x 0 | 51,216 | 3 | start of the fence line at ground level |
| ORRA-1215_WagonGateway_ThreePiers | primary | 7.39 x 1.18 x 2.14 | one-off | 12,748 | 4 | middle of the wagon opening on the ground |
| ORRA-1215_WagonGateway_WagonLeaf | companion | 2 x 0.16 x 1.42 | one-off | 3,966 | 1 | hinge axis at ground level; the leaf points to +X |
| ORRA-1215_WagonGateway_SideLeaf | companion | 0.92 x 0.1 x 1.18 | one-off | 2,824 | 1 | hinge axis at ground level; the leaf points to +X |
| ORRA-1216_GlassHall_Bay | primary | 3.03 x 6.42 x 4.64 | 3 x 0 x 0 | 42,194 | 11 | start of the bay on the centre line, z = 0 at floor level; the house runs along X |
| ORRA-1216_GlassHall_DoorBay | companion | 3.03 x 6.54 x 4.64 | 3 x 0 x 0 | 43,556 | 17 | start of the bay on the centre line, z = 0 at floor level; the house runs along X |
| ORRA-1216_GlassHall_DoorLeaf | companion | 0.91 x 0.18 x 2.15 | one-off | 8,100 | 1 | hinge axis at floor level; the leaf points to +X |
| ORRA-1216_GlassHall_Gable | companion | 0.75 x 6.41 x 4.88 | one-off | 27,074 | 2 | on the centre line, z = 0 at floor level; the house starts at x = 0 and runs to +X |
| ORRA-1216_GlassHall_Staging | companion | 2.6 x 0.8 x 1.23 | one-off | 43,976 | 1 | centre on the floor, work side to -Y |
| ORRA-1216_GlassHall_VineRow | companion | 2.93 x 0.7 x 2.35 | 2.8 x 0 x 0 | 11,772 | 0 | start of the row at soil level; the wire at 2.35 m hangs under the purlins |
| ORRA-1217_CompostRow_ThreeBays | primary | 4.9 x 2.31 x 2.25 | one-off | 28,572 | 9 | centre on the ground, open fronts to -Y |
| ORRA-1218_CartBarn_HayLoft | primary | 6.64 x 4.93 x 4.29 | one-off | 90,696 | 12 | centre on the ground, open front to -Y |
| ORRA-1219_HarvestStand_TwelveCrates | primary | 3.52 x 1.65 x 1.37 | one-off | 125,777 | 3 | centre on the ground, front to -Y |
| ORRA-1220_HayRick_StaddleStones | primary | 4.42 x 4.34 x 4.45 | one-off | 69,698 | 3 | centre on the ground |

### Notes per asset

* **ORRA-0701_PlanterTable_Yard**: Planter table for a yard or a roof terrace, 1.36 x 0.62 m, 0.84 m high, so nobody has to bend: three lettuces, carrots, grey sage and a trailing plant with red flowers. Pots and a copper can stand on the shelf below.
* **ORRA-0702_HerbSpiral_FieldStone**: Herb spiral of field stone, 1.8 m across, rising from 0.24 to 0.85 m: damp-loving herbs at the low end, dry ones on top. Twelve plants of six kinds: mint, sage, thyme, chives, a needle herb and a purple spike.
* **ORRA-0703_KitchenPlot_FourRidges**: Kitchen plot dug by hand, 2.4 x 2.4 m, four narrow ridges with kneeling boards between them: seedlings, young leeks, lettuces, and a last ridge that is being laid out along a string. A spade stands in the soil. The edges run out flat onto the ground around it.
* **ORRA-0704_StubblePatch_Stook**: Small harvested patch of 2 x 2 m with six sheaves set up to dry, 1.05 m high. The edges run out flat, so it stands alone in a garden; for a whole field use the repeating patch ORRA-0204.
* **ORRA-0705_GrainClump_Flowers**: Round clump of ripe grain, 0.9 m across, up to 1 m high, with a few red and purple flowers. For garden corners, field edges and gaps between rows ORRA-0205. No collision.
* **ORRA-0706_SeedPatch_BirdStrings**: Square of young grain sown by hand, 1.4 x 1.4 m, blades up to 0.2 m, with four rods and strings of rags against birds. The edges run out flat onto the ground. No collision.
* **ORRA-0707_ClocheRow_GlassBells**: Four planting spots in a 2 m row, 0.5 m apart, under blown glass bells: two closed, one propped open on a stick, the last plant already uncovered. Fits the ridges of ORRA-0203 and the plot ORRA-0703. The glass needs the translucent material.
* **ORRA-0708_BeanWigwam_SevenPoles**: Bean wigwam: seven bark poles in a ring of 1 m, tied at 2 m, with climbing beans, pods and small red flowers. For one bed or a large pot. Blocks the player.
* **ORRA-0709_BerryBush_HoopRing**: Single berry bush, 1.1 m high and 1.2 m wide, held together by two willow hoops on four stakes, with hanging strings of red berries. For a house garden; the long row is ORRA-0209.
* **ORRA-0710_TreeGuard_WickerStake**: Guard for one young fruit tree in a garden: woven willow collar 1.15 m high against animals and one slanting stake with a rope tie. The stem (up to 6 cm, for example ORRA-0163) goes through the middle; the tree is not included.
* **ORRA-0711_ClayGutter_StoneBed**: Garden gutter of half-round clay pieces laid on stones, 2 m long, falls 4 cm along +X (1:50), with a small lifted board that closes it. Place the next one at (2, 0, -0.04). Water comes as a separate mesh. The player can step over it.
* **ORRA-0711_ClayGutter_StoneBed_Water**: Water ribbon for the clay gutter. Same position and rotation. Flow runs along +X.
* **ORRA-0712_DipBarrel_BoardLid**: Dip barrel for a small garden, 0.8 m across, 0.77 m high, half covered with a board lid; a long-handled scoop hangs over the edge, a copper can and stepping stones in front. The water surface is its own material slot.
* **ORRA-0713_HoopEdging_BentWillow**: Low bed edging of bent willow hoops, 2 m module along X, 0.36 m high. Keeps feet out of a bed or a tree strip; a character steps over it. The last hoop reaches 12 cm into the next module, so rows close by themselves.
* **ORRA-0714_ReedScreen_Movable**: Loose windbreak of upright willow rods, 1.4 x 1.6 m, on two feet, so it can be moved to where young plants need it. Set several at an angle. Unlike the hurdle ORRA-0214 the rods run upright through four rails.
* **ORRA-0715_GardenGateway_StonePiers**: Garden gateway between two stone piers, 1.55 m high, 1.02 m between them, with a stone sill and some ivy. The leaf is a separate mesh; put it on the `hinge` point.
* **ORRA-0715_GardenGateway_GreenLeaf**: Dark green garden gate of boards with a brace and an iron ring latch, 0.94 x 1.36 m, after the garden picture. Turns round local Z, opens towards -Y (Unreal: +Y) by up to 100 degrees.
* **ORRA-0716_LeanToFrame_WallGlass**: Cold frame that leans on a house wall, 2.1 x 0.92 m, 0.62 m high in front and 1.55 m at the wall: low stone base, cream frame, three glass lights with brass hinges, two of them propped open, nine clay pots inside. It is worked from outside; the walk-in greenhouses are ORRA-0216 and 1216.
* **ORRA-0717_CompostBasket_Wattle**: Round compost basket for one household, 1.05 m across, 0.9 m high, woven of willow round thirteen stakes, filled with leaves, peelings and old fruit. A fork stands in it. Lift the basket off to use the compost.
* **ORRA-0718_ToolCupboard_TwoDoors**: Tool cupboard for a small garden, 1.06 x 0.46 m, 2.1 m high, with a shake lid and two green doors standing open: spade, rake, hoe, fork, pail and rope. Stands against a wall or a fence. The doors are part of the mesh.
* **ORRA-0719_GatheringTrug_Vegetables**: Gathering trug of thin willow boards with a bent handle, 0.57 x 0.34 m, 0.35 m high, with carrots, two lettuces and beans: one day's vegetables for a household. Contents are part of the mesh.
* **ORRA-0720_HayCock_ThreePoles**: Hay cock on three poles, 1.7 m high, 1.4 m across: hay of a small meadow, hung up clear of the damp ground. Air passes underneath. For stacked bales use ORRA-0220.
* **ORRA-1201_TierBed_LongTwoLevel**: Communal bed on two levels, 4.8 x 1.9 m, 0.40 and 0.82 m high, with three stone steps in the middle to reach the upper level. Chard and cabbages in front, herbs, leeks and four bean stakes behind. The rims serve as seats.
* **ORRA-1202_HerbCircle_DippingBasin**: Round herb garden, 5 m across: four beds between crossing paths, 0.7 m wide, and an eight-sided basin with two brass spouts in the middle. 48 plants of seven kinds. Water surface and jets use the water slot.
* **ORRA-1203_ContourField_Bend22**: Ploughed ground that follows a hillside curve: six ridges 0.6 m apart on a bend of 12 m radius, 22.5 degrees per piece (4.7 m along the middle). Place the next piece at the `end` point turned by 22.5 degrees. The straight field ORRA-0203 has the same ridges and joins at both ends with a shift of 0.3 m.
* **ORRA-1204_StubbleField_CartRuts**: Harvested field, 6 x 6 m, repeats in both directions: stubble in drilled rows, two cart ruts 1.36 m apart along X (the gauge of the farm carts) and three stooks of six sheaves. Turn every second piece by 180 degrees so the stooks do not line up.
* **ORRA-1205_GrainBlock_TroddenLane**: Block of ripe grain, 4 x 3 m, about 1.1 m high, with a trodden lane 0.65 m wide along X that lines up from piece to piece. Closes a big field with few pieces; use rows ORRA-0205 and clumps ORRA-0705 for its edges. No ground, no collision.
* **ORRA-1206_YoungGrain_DrilledBlock**: Drilled field of young grain, 4 x 3 m with its soil, twelve rows 0.25 m apart along X, blades 12 to 25 cm. Repeats in both directions. No collision.
* **ORRA-1207_VegetableField_ChardRows**: Vegetable field, 4 x 3 m with its soil: two rows of red-stalked chard, cabbages, leeks and staked beans on ridges 0.6 m apart along X, with wooden row markers, after the farm picture. The ridges line up from piece to piece. No collision; a character walks through the furrows.
* **ORRA-1208_BeanTunnel_WalkThrough**: Walk-through bean arch, 4 m long: seven bent willow hoops with 1.6 m clear width and 2.3 m headroom, covered with climbing beans, pods and red flowers. Pieces join along X.
* **ORRA-1209_CaneRow_TPosts**: Fruiting canes in a double row on T-shaped posts, 4.8 m long, 1.9 m high, with ropes that hold the canes apart. 34 canes with red berries. Leave 1.6 m between rows for a barrow.
* **ORRA-1210_Espalier_TwoTrees**: Two fruit trees trained flat along wires, 4 m long, 2.1 m high, four storeys of arms, red and yellow fruit. Stands free as a living fence or 0.15 m in front of a warm wall. Front looks to -Y.
* **ORRA-1211_SluiceChannel_HandWheel**: Stone-lined irrigation channel, 4 m long, 0.9 m wide, 0.72 m deep, with a timber sluice gate between two stone posts: brass screw and a rusty iron hand wheel at 1.56 m, after the farm picture. The gate stands half open and is part of the mesh. The ground needs a slot 1.6 m wide and 0.8 m deep. Water is a separate mesh with a step at the gate.
* **ORRA-1211_SluiceChannel_HandWheel_Water**: Water for the piece with the gate: surface at -0.22 above the gate, -0.36 below it. Flow runs along +X.
* **ORRA-1211_SluiceChannel_Straight**: Straight run for the channel with the sluice gate, same section. A plank ORRA-0106 or the cart track crosses it.
* **ORRA-1211_SluiceChannel_Straight_Water**: Water for a straight channel piece, surface at -0.22. Lower it by 0.14 m below a gate.
* **ORRA-1212_StepTanks_HandPump**: Three stone tanks in steps, 1.02, 0.76 and 0.50 m high, 4.7 m long: a green cast pump fills the first, copper lips lead the overflow into the next. High one for cans, low one for animals. Water surfaces and jets use the water slot.
* **ORRA-1213_FieldWall_DryStoneRail**: Dry-stone field wall, 4 m long, 0.6 m thick at the foot, 1.1 m high with upright coping, and a rail at 1.5 m on the far side against larger animals. The pasture is on the +Y side.
* **ORRA-1214_HighWattle_Braced**: High windbreak woven from thick willow round oak posts, 4 m long, 1.65 m high, braced on the +Y side. For the weather side of a communal field; blocks the view of a standing character. Every rod is modelled.
* **ORRA-1215_WagonGateway_ThreePiers**: Field entrance for wagons: three stone piers, wagon opening 4.1 m, side opening 0.89 m for people, kerb stones against wheels, a stop stone in the middle. The leaves are separate meshes: WagonLeaf on hinge_left, the same mesh mirrored by scale X = -1 on hinge_right, SideLeaf on hinge_side.
* **ORRA-1215_WagonGateway_WagonLeaf**: Six-bar field gate leaf, 2 x 1.4 m, with a drop bolt that falls into the stop stone. Turns round local Z, opens towards -Y (Unreal: +Y).
* **ORRA-1215_WagonGateway_SideLeaf**: Small five-bar leaf with a ring latch for people on foot, 0.85 x 1.2 m. Turns round local Z.
* **ORRA-1216_GlassHall_Bay**: Repeating bay of the large greenhouse, 3 m long, 6.2 m wide, 4.6 m high: green iron on low stone walls, curved glass, ridge lights standing open, flagged path 1.45 m wide between two planting beds. Place the next bay at x = 3. Close both ends with the Gable piece.
* **ORRA-1216_GlassHall_DoorBay**: Bay with the entrance on the front (-Y): opening 1.82 m, the right leaf is fixed shut, the left one is the separate DoorLeaf on the `door_hinge` point (0.88 m clear). Copper downpipe from the gutter, flagged floor in front for staging. Same size and roof as Bay.
* **ORRA-1216_GlassHall_DoorLeaf**: Door leaf of the greenhouse, 0.9 x 2.17 m, green iron, glass above, boards below, brass handles. Turns round local Z.
* **ORRA-1216_GlassHall_Gable**: End wall of the large greenhouse: stone base, glazed iron frame with a rosette. Use it as it is at the start; turn it 180 degrees and place it at the end of the last bay for the other side.
* **ORRA-1216_GlassHall_Staging**: Greenhouse staging, 2.6 x 0.78 m, 0.85 m high: green iron legs, slatted top with five seed trays and eight clay pots, spare pots and a copper can on the shelf. Fits the flagged side of the DoorBay or any wall.
* **ORRA-1216_GlassHall_VineRow**: Row of climbing fruit plants on strings, 2.8 m long, 2.35 m high, red and yellow fruit in trusses. Two rows fit each bed of the greenhouse bay, 0.6 m apart. No collision.
* **ORRA-1217_CompostRow_ThreeBays**: Compost row for a shared farm: three slatted bays of 1.4 x 1.4 m under one shake roof, from fresh green waste (left) to ready compost (right). The front boards slide out. Fork and spade stand by.
* **ORRA-1218_CartBarn_HayLoft**: Open barn on six oak posts, 6 x 3.6 m, 4.1 m high: the left bay (2.7 m clear, 2.5 m high) takes a cart, the right one has a loft at 2.0 m with seven bales, a ladder and a tool rack. Shake roof. No floor: set it on packed earth or paving.
* **ORRA-1219_HarvestStand_TwelveCrates**: Sorting stand for a shared harvest: three leaning shelves with twelve crates (apples, pears, beets, cabbages, lettuces, leeks, carrots, chard) and two tall fruit hampers, 3.4 m wide in all, 1.3 m high. Contents are part of the mesh.
* **ORRA-1220_HayRick_StaddleStones**: Round hay rick for the whole settlement, 3.6 m wide, 4.4 m high, on eight mushroom-shaped staddle stones that keep out damp and mice. Thatched cap with ropes and hanging stones against the sea wind, ladder and fork beside it.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_CopperBrowned | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 25 passed clean, 27 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0703_KitchenPlot_FourRidges: texel_density: M_BM_RopeFibre: 4.52x the density its 0.125 m tile implies
* ORRA-0704_StubblePatch_Stook: texel_density: M_BM_RopeFibre: 2.99x the density its 0.125 m tile implies
* ORRA-0706_SeedPatch_BirdStrings: texel_density: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies
* ORRA-0707_ClocheRow_GlassBells: pivot: origin is 0.060 m outside the bounds
* ORRA-0708_BeanWigwam_SevenPoles: texel_density: M_BM_RopeFibre: 4.19x the density its 0.125 m tile implies
* ORRA-0709_BerryBush_HoopRing: uv_area: 372 of 25790 triangles (1.44%) have no UV area
* ORRA-0709_BerryBush_HoopRing: texel_density: M_BM_RopeFibre: 4.51x the density its 0.125 m tile implies
* ORRA-0709_BerryBush_HoopRing: normals: 0 zero-length/non-finite, 1.95% of corners oppose their face
* ORRA-0710_TreeGuard_WickerStake: texel_density: M_BM_RopeFibre: 2.57x the density its 0.125 m tile implies
* ORRA-0711_ClayGutter_StoneBed_Water: pivot: origin is 0.108 m outside the bounds
* ORRA-0713_HoopEdging_BentWillow: texel_density: M_BM_RopeFibre: 4.68x the density its 0.125 m tile implies
* ORRA-0714_ReedScreen_Movable: texel_density: M_BM_RopeFibre: 3.25x the density its 0.125 m tile implies
* ORRA-0715_GardenGateway_GreenLeaf: pivot: origin is 0.060 m outside the bounds
* ORRA-0718_ToolCupboard_TwoDoors: texel_density: M_BM_RopeFibre: 2.98x the density its 0.125 m tile implies
* ORRA-0720_HayCock_ThreePoles: texel_density: M_BM_RopeFibre: 2.97x the density its 0.125 m tile implies
* ORRA-1204_StubbleField_CartRuts: texel_density: M_BM_RopeFibre: 2.99x the density its 0.125 m tile implies
* ORRA-1208_BeanTunnel_WalkThrough: texel_density: M_BM_RopeFibre: 4.21x the density its 0.125 m tile implies
* ORRA-1209_CaneRow_TPosts: uv_area: 1168 of 60786 triangles (1.92%) have no UV area
* ORRA-1209_CaneRow_TPosts: texel_density: M_BM_RopeFibre: 4.71x the density its 0.125 m tile implies
* ORRA-1210_Espalier_TwoTrees: uv_area: 232 of 45830 triangles (0.51%) have no UV area
* ORRA-1210_Espalier_TwoTrees: texel_density: M_BM_RopeFibre: 4.71x the density its 0.125 m tile implies
* ORRA-1211_SluiceChannel_HandWheel_Water: pivot: origin is 0.216 m outside the bounds
* ORRA-1211_SluiceChannel_Straight_Water: pivot: origin is 0.216 m outside the bounds
* ORRA-1213_FieldWall_DryStoneRail: texel_density: M_BM_RopeFibre: 2.78x the density its 0.125 m tile implies
* ORRA-1214_HighWattle_Braced: texel_density: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies
* ORRA-1215_WagonGateway_WagonLeaf: pivot: origin is 0.020 m outside the bounds
* ORRA-1215_WagonGateway_SideLeaf: pivot: origin is 0.099 m outside the bounds
* ORRA-1216_GlassHall_DoorLeaf: pivot: origin is 0.025 m outside the bounds
* ORRA-1216_GlassHall_VineRow: pivot: origin is 0.019 m outside the bounds
* ORRA-1216_GlassHall_VineRow: uv_area: 288 of 11772 triangles (2.45%) have no UV area
* ORRA-1216_GlassHall_VineRow: texel_density: M_BM_RopeFibre: 4.92x the density its 0.125 m tile implies
* ORRA-1218_CartBarn_HayLoft: texel_density: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies
* ORRA-1219_HarvestStand_TwelveCrates: uv_area: 900 of 125777 triangles (0.72%) have no UV area

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_PaneGlass` (greenhouse, lean-to frame, glass bells): no texture, needs a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Water** slots: `M_BM_WaterFilm` has no texture. Use the water material of the project.
* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The vertex colours carry the wind data as in Batch_009: see `UNREAL_IMPORT.md`.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes
by their connection points; the ground, paths, plain walls and water outside the channel are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Re-import:** all 52 FBX files were loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Orientation and faces:** every mesh was checked for surfaces that are turned inside out or missing from behind.
* **Walking test** with a body of 0.36 m radius and 1.92 m height, with the collision hulls and with the visible mesh: the herb circle `1202`, the bean tunnel `1208`, the wagon gateway `1215`, both
  glass hall bays `1216` and the cart barn `1218` pass, 6 of 6. This is a geometric check in Blender, not a walk in Unreal.

## Decisions for the project
* **Crops:** the set shows chard, cabbage, lettuce, leek, carrot, beet, beans, berries, apples, pears and grain, because the brief and the pictures show such plants. No new kinds were invented.
* **What pulls the carts and which animals live on the farm** is not in the brief. `1213` only assumes something larger than a sheep.
* **Hay lofts and ricks** assume winter or dry stores. If Orra has no seasons, treat them as stores against long rain.

## Known weak points
* Nothing here has been seen in Unreal.
* **Everything is static.** Gates and doors are separate meshes and can be turned; the sluice, pump and hand wheel are part of their mesh. No growth stages, no harvest logic.
* **Contents are part of the mesh:** crates, trug, cupboard and stand always hold the same goods.
* **Water is flat.** Jets, overflow and the step at the sluice are simple surfaces without foam or movement.
* **Plants have no collision,** except where the frame blocks the way. A character walks through grain and chard without moving them.
* **Fields repeat.** Turn or mix pieces; `1204` shows its three stooks at the same place in every piece.
* **Greenhouse:** ridge vents and roof vents are fixed. The glass has no thickness effect and no condensation. The path and the beds are part of each bay, so the house needs a level site.
* **Triangle counts** above 90,000: see the table below. They count on Nanite; pieces with glass need the split described above, plants may be cheaper as normal meshes with LODs.
* Thin parts (strings, wires, glazing bars, grain stems) may shimmer in the distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0718_ToolCupboard_TwoDoors`: loose tongues close the open joints in the back and the sides. Origin, size, connection points, collision and material names are unchanged.
* `0716_LeanToFrame_WallGlass`: the bottom rail of the front was there twice in one place and is now single. Origin, size, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: weed and hoops in `0716_LeanToFrame_WallGlass`, `1216_GlassHall_Gable` and `1216_GlassHall_Staging` (11 to 22 mm), the cord of `0718_ToolCupboard_TwoDoors`, hay, boards and irons of `1218_CartBarn_HayLoft` (11 to 37 mm) and the loose straw of `1220_HayRick_StaddleStones`, which lies on the rick again. The glazing bars in the lantern of `1216_GlassHall_Gable` reach the beam above them (they ended 15 mm below it). The low stone wall of `1216_GlassHall_Gable` has a core now; one could look through its joints. Origin, module size, connection points, collision and material names are unchanged.
