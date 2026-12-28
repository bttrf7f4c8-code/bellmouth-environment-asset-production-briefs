# Batch_060 - Farms, orchards and gardens: in use, in wet weather, after the harvest

60 catalog rows, each with its own construction, and 20 companion pieces (80 meshes):

* **ORRA-1701 to 1720**, V4 "maturing crop or used in the field": crops stand ripe, tools and baskets are where they are needed. Squash climbs a ramp, the scythe has begun, the gate is balanced by two stones.
* **ORRA-2201 to 2220**, V5 "wet-weather site adaptation": every piece keeps water off, leads it away or stands clear of it. Hoods, straw paths, crowned beds, waxed covers, stone feet, a spillway.
* **ORRA-2701 to 2720**, V6 "harvested, maintained or repaired": beds are dug over, crops lifted, cut and hung up; new pale wood shows where something was mended.

None of these 60 rows was counted as finished in the tracker before this batch, so all 60 are `role: "primary"`. V1 of the same twenty subjects is in Batch_009, V2 and V3 in Batch_025.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Heights and directions

* **z = 0 is the ground.** Fronts look to -Y (Unreal: +Y). Rows, fences, channels and field strips run along **+X**; the next piece goes on the `end` point (`snap.connections` in the manifest).
* A turn of +90 degrees in Blender is **-90 degrees of yaw in Unreal**. The angles below are Blender angles.
* **Field pieces** (1703, 1704, 2203, 2204, 2206, 2703, 2704): z = 0 is the *mean* ground level, furrows, ruts and ditches lie lower. Lay the landscape 10 cm lower under them, 20 cm under 2203 and 2204.
* **Channels fall along +X** and have upright joints; the third number of `module_m` is the fall: 3 cm per piece for 1711 and 2211, 6 cm for 2711. Do not pitch them.
* Rows without soil (1705, 1706, 1707, 2205, 2705, 2707) stand on a field or on brown ground.

## Joints

| Pieces | Go on with |
|---|---|
| 1703, 2203, 2703, along X | each other and ORRA-0203_FurrowedField, ridges 0.6 m apart |
| 1704 (only the -Y side), 2204 and 2704 (both sides) | ORRA-0204_StubbleField, rows 0.2 m apart; all three repeat along X |
| 2711 and its water | ORRA-0211_LogFlume, same ends, height and fall |
| 1702 | straight piece and 45 degree bend, front face on a radius of 3 m |
| 1713, 1714, 2214, 2714 (2 m), 2713 (3.4 m) | themselves; put different fences next to each other only at a post or corner |
| 2207, 2209, 2213, 2713 | themselves; the last piece needs its `_End` on the `end` point |

## Loose parts

| Part | Goes on the point | Movement |
|---|---|---|
| `1715 PoleGate_Pole` | `pole_axis` of the posts | about Y, the free end upwards |
| `1716 SeedHouse_Octagon_DoorLeaf`, `2216 SeedHouse_HalfBoarded_DoorLeaf` | `door_hinge` | about Z, outwards |
| `2215 SillGate_Leaf`, `2715 BattenGate_Leaf` | `hinge` | about Z |
| `..._Water` of 1711, 2203, 2204, 2206, 2211, 2711 | same place as the piece | none, for a water material |
| `2704 StubbleField_HandPlough` | in the open furrow, y = 0.15 of `2704 ..._HalfPloughed` | none |
| `2717 CompostBay_Barrow` | anywhere | none |

## What is different

| Subject | V4, in use | V5, wet weather | V6, harvested or repaired |
|---|---|---|---|
| 01 Timber bed | 1701: log crib, squash on a ramp | 2201: plank bed under a bent hood, slatted step | 2701: bed with a kneeling bay, one arm re-boarded |
| 02 Herb bed | 1702: lavender on a wall that follows the path | 2202: fan of beds round a spout, pebble drain | 2702: drying rail over a bed with a brick corner |
| 03 Field strip | 1703: potatoes in flower | 2203: leeks between flooded furrows | 2703: potatoes lifted, sacks and basket |
| 04 Stubble | 1704: mowing edge with swaths | 2204: straw path between two ruts | 2704: half turned under, with a hand plough |
| 05 Ripe grain | 1705: maize with ripe cobs | 2205: laid flat by a storm | 2705: last metre standing, sheaves set up |
| 06 Young grain | 1706: knee high, wheel hoe | 2206: crowned beds with ditches | 2706: bare gap sown again under a net |
| 07 Leafy row | 1707: kale on bare stems | 2207: lettuce in a waxed tunnel | 2707: cabbages cut, crate and knife |
| 08 Beans | 1708: strings on two masts, picking ladder | 2208: slanted rack under a shake roof | 2708: frame cleared, dry plants hung up |
| 09 Berries | 1709: net cage with a rolled front | 2209: cane row under a cloth ridge | 2709: canes pruned, tied in fans |
| 10 Tree support | 1710: pear on three forked props | 2210: young tree on guys, drained mound | 2710: old tree, bolted, splinted, propped |
| 11 Channel | 1711: boards, three shutters | 2211: rubble walls, stepped spillway | 2711: log channel with a boxed length |
| 12 Watering place | 1712: riveted tank, rail of cans | 2212: roof that catches rain for a trough | 2712: cracked trough planted, new spout |
| 13 Orchard fence | 1713: cleft rails, step stile | 2213: crossed timbers on stone feet | 2713: zigzag of split rails |
| 14 Woven fence | 1714: living willow lattice | 2214: panels on a sill, straw cap | 2714: sagging wattle with a peeled patch |
| 15 Field gate | 1715: pole with stone counterweight | 2215: stone posts, sill, boarded leaf | 2715: battens, iron stay, small wheel |
| 16 Seed house | 1716: eight-sided iron and glass | 2216: glass front, boarded weather side | 2716: low glass pit, sashes off |
| 17 Compost | 1717: turning drum on a trestle | 2217: box with sloping lids, copper gutter | 2717: dry-stone bay, standing sieve |
| 18 Tool shelter | 1718: hut on iron wheels | 2218: stone walls, living turf roof | 2718: tent-shaped store, half re-boarded |
| 19 Fruit basket | 1719: back basket with pears | 2219: hamper under waxed cloth | 2719: baskets being mended |
| 20 Hay | 1720: sledge with a roped load | 2220: bales under a tarpaulin | 2720: hand-made rolls on a pole bed |

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1701_LogCribBed_SquashRamp | primary | 2.77 x 2.13 x 2.3 | one-off | 19,379 | 4 | front left corner of the crib at ground level |
| ORRA-1702_LavenderWall_Curve45 | primary | 2.51 x 1.58 x 0.83 | 2.12 x 0.88 x 0 | 52,810 | 6 | start of the front face at ground level |
| ORRA-1702_LavenderWall_Straight2m | companion | 2.47 x 0.99 x 0.83 | 2 x 0 x 0 | 38,796 | 2 | start of the front face at ground level |
| ORRA-1703_RidgeStrip_PotatoBloom | primary | 4.29 x 3.6 x 0.76 | 4 x 3.6 x 0 | 44,647 | 0 | middle of the start edge, at mean ground level |
| ORRA-1704_GrainEdge_ScytheSwath | primary | 3.37 x 3.5 x 1.2 | 3 x 3 x 0 | 59,637 | 0 | middle of the start edge, at mean ground level |
| ORRA-1705_MaizeRow_RipeCobs | primary | 2.71 x 1.27 x 2.22 | 2 x 0 x 0 | 8,496 | 0 | start of the row at ground level |
| ORRA-1706_YoungGrain_WheelHoe | primary | 2.54 x 0.93 x 0.98 | one-off | 8,612 | 2 | middle between the two rows, at ground level |
| ORRA-1706_YoungGrain_KneeHighPair | companion | 2.49 x 0.99 x 0.46 | 2 x 0 x 0 | 5,024 | 0 | middle between the two rows, at ground level |
| ORRA-1707_KaleRow_TallStems | primary | 2.1 x 0.8 x 0.97 | 2 x 0 x 0 | 7,260 | 0 | start of the row at ground level |
| ORRA-1708_BeanStrings_HighMasts | primary | 6.25 x 1.89 x 3.7 | one-off | 56,451 | 5 | foot of the first mast at ground level |
| ORRA-1709_BerryCage_Netted | primary | 2.75 x 2.05 x 2.26 | one-off | 43,192 | 9 | front left corner line of the cage, middle of its depth, at ground level |
| ORRA-1710_PearBough_ForkedProps | primary | 2.46 x 2.41 x 3.26 | one-off | 30,599 | 4 | foot of the trunk at ground level |
| ORRA-1711_BoardChannel_ThreeShutters | primary | 3.04 x 0.96 x 1.18 | 3 x 0 x -0.03 | 9,456 | 4 | start of the channel, ground level below its centre line |
| ORRA-1711_BoardChannel_ThreeShutters_Water | companion | 3 x 0.71 x 0.39 | 3 x 0 x -0.03 | 1,188 | 0 | same as ORRA-1711_BoardChannel_ThreeShutters |
| ORRA-1712_IronTank_CanRail | primary | 3.06 x 1.25 x 1.57 | one-off | 23,226 | 3 | front left corner line of the tank, middle of its depth, at ground level |
| ORRA-1713_RailFence_StepStile | primary | 2.01 x 2.06 x 2.24 | 2 x 0 x 0 | 4,500 | 5 | foot of the first post at ground level |
| ORRA-1713_RailFence_Plain2m | companion | 2.01 x 0.12 x 1.66 | 2 x 0 x 0 | 1,904 | 2 | foot of the first post at ground level |
| ORRA-1714_LivingWillow_Lattice | primary | 2.18 x 0.56 x 2.18 | 2 x 0 x 0 | 24,454 | 1 | start of the fence line at ground level |
| ORRA-1715_PoleGate_Posts | primary | 4.2 x 0.93 x 1.79 | one-off | 4,352 | 5 | middle below the pole axis, at ground level |
| ORRA-1715_PoleGate_Pole | companion | 4.61 x 0.48 x 0.92 | one-off | 5,558 | 3 | pole axis; the pole points to +X |
| ORRA-1716_SeedHouse_Octagon | primary | 2.71 x 2.71 x 4.04 | one-off | 44,660 | 29 | centre of the floor at ground level |
| ORRA-1716_SeedHouse_Octagon_DoorLeaf | companion | 1 x 0.16 x 2.09 | one-off | 3,852 | 1 | hinge axis at floor level; the leaf points to +X |
| ORRA-1717_CompostDrum_Trestle | primary | 1.52 x 1.11 x 1.38 | one-off | 10,117 | 4 | centre of the trestle at ground level |
| ORRA-1718_FieldHut_OnWheels | primary | 3.39 x 2.34 x 3.32 | one-off | 48,946 | 18 | front left corner of the hut at ground level |
| ORRA-1719_BackBasket_Pears | primary | 0.69 x 0.49 x 0.72 | one-off | 41,436 | 2 | centre of the bottom of the basket |
| ORRA-1720_HaySledge_RopedLoad | primary | 3.25 x 2 x 1.58 | one-off | 27,992 | 3 | centre of the sledge at ground level |
| ORRA-2201_PlankBed_RainHood | primary | 2.84 x 2 x 1.51 | one-off | 23,321 | 3 | front left corner of the bed at ground level |
| ORRA-2202_HerbFan_PebbleSplash | primary | 2.88 x 2.06 x 0.93 | one-off | 33,611 | 8 | centre of the fan at the foot of the pillar, ground level |
| ORRA-2203_RidgeStrip_StandingWater | primary | 4.28 x 3.6 x 1.17 | 4 x 3.6 x 0 | 16,450 | 0 | middle of the start edge, at mean ground level |
| ORRA-2203_RidgeStrip_StandingWater_Water | companion | 4 x 3.6 x 0 | 4 x 3.6 x 0 | 2,604 | 0 | same as ORRA-2203_RidgeStrip_StandingWater |
| ORRA-2204_StubblePatch_StrawCauseway | primary | 3.06 x 3 x 0.28 | 3 x 3 x 0 | 45,828 | 0 | middle of the start edge, at mean ground level |
| ORRA-2204_StubblePatch_StrawCauseway_Water | companion | 2.7 x 2.36 x 0 | 3 x 3 x 0 | 1,424 | 0 | same as ORRA-2204_StubblePatch_StrawCauseway |
| ORRA-2205_GrainRow_StormLaid | primary | 2.85 x 1.26 x 0.99 | 2 x 0 x 0 | 47,006 | 0 | start of the row at ground level |
| ORRA-2206_YoungGrain_CrownedBeds | primary | 3.24 x 3.6 x 0.43 | 3 x 3.6 x 0 | 28,940 | 0 | middle of the start edge, at mean ground level |
| ORRA-2206_YoungGrain_CrownedBeds_Water | companion | 3 x 3.6 x 0 | 3 x 3.6 x 0 | 1,200 | 0 | same as ORRA-2206_YoungGrain_CrownedBeds |
| ORRA-2207_LettuceRow_WaxedTunnel | primary | 2.01 x 1.12 x 0.65 | 2 x 0 x 0 | 17,778 | 1 | start of the row, middle of the bed, at ground level |
| ORRA-2207_LettuceRow_WaxedTunnel_End | companion | 0.87 x 1.02 x 0.69 | one-off | 2,200 | 1 | end of the row, middle of the bed, at ground level |
| ORRA-2208_BeanRack_SlantedRoof | primary | 2.92 x 2.29 x 2.74 | one-off | 52,316 | 6 | front left corner line, foot of the front posts at ground level |
| ORRA-2209_CaneRow_RainCanopy | primary | 2.44 x 1.9 x 2.61 | 2.4 x 0 x 0 | 21,253 | 3 | foot of the first post at ground level |
| ORRA-2209_CaneRow_RainCanopy_End | companion | 1.29 x 1.12 x 2.6 | one-off | 2,072 | 2 | foot of the post at ground level |
| ORRA-2210_YoungTree_StormGuys | primary | 3.56 x 3.19 x 2.83 | one-off | 20,687 | 5 | foot of the trunk at ground level |
| ORRA-2211_RubbleChannel_Spillway | primary | 3.42 x 1.86 x 0.52 | 3 x 0 x -0.03 | 24,148 | 6 | start of the channel, ground level below its centre line |
| ORRA-2211_RubbleChannel_Spillway_Water | companion | 3 x 1.29 x 0.26 | 3 x 0 x -0.03 | 1,728 | 0 | same as ORRA-2211_RubbleChannel_Spillway |
| ORRA-2212_RainCatcher_ShakeRoof | primary | 2.8 x 2.42 x 2.44 | one-off | 44,280 | 7 | front left corner line, foot of the front posts at ground level |
| ORRA-2213_CrossRail_StoneFeet | primary | 2.17 x 1.24 x 1.25 | 2 x 0 x 0 | 6,269 | 4 | fence line under the first pair of crossed timbers, at ground level |
| ORRA-2213_CrossRail_StoneFeet_End | companion | 0.33 x 1.24 x 1.25 | one-off | 2,280 | 1 | fence line under the crossed timbers, at ground level |
| ORRA-2214_WattleFence_ThatchCap | primary | 2.1 x 1.22 x 1.33 | 2 x 0 x 0 | 48,444 | 3 | fence line at the first post, ground level |
| ORRA-2215_SillGate_StonePosts | primary | 3.9 x 1.02 x 1.93 | one-off | 8,179 | 3 | hinge line at ground level; the opening runs to +X |
| ORRA-2215_SillGate_Leaf | companion | 2.88 x 0.18 x 1.2 | one-off | 9,114 | 1 | hinge axis, 0.15 m above the ground; the leaf points to +X |
| ORRA-2216_SeedHouse_HalfBoarded | primary | 3.46 x 2.4 x 2.91 | one-off | 83,232 | 18 | front left corner of the plinth at ground level |
| ORRA-2216_SeedHouse_HalfBoarded_DoorLeaf | companion | 0.91 x 0.15 x 2.09 | one-off | 4,514 | 1 | hinge axis at floor level; the leaf points to +X |
| ORRA-2217_CompostBox_SlopedLid | primary | 2.13 x 1.55 x 2.05 | one-off | 20,256 | 2 | front left corner of the box at ground level |
| ORRA-2218_ToolShelter_TurfRoof | primary | 3.61 x 2.69 x 2.8 | one-off | 78,653 | 9 | front left corner of the side wall at ground level |
| ORRA-2219_FruitHamper_WaxedCover | primary | 1.16 x 0.68 x 0.61 | one-off | 39,256 | 2 | centre of the duckboard at ground level |
| ORRA-2220_BaleStack_Tarpaulin | primary | 2.69 x 2.41 x 1.36 | one-off | 77,760 | 6 | centre of the stack at ground level |
| ORRA-2701_KeyholeBed_NewBoards | primary | 3.21 x 2.33 x 1.61 | one-off | 26,619 | 3 | front left corner of the bed at ground level |
| ORRA-2702_HerbBed_DryingRail | primary | 1.96 x 1.7 x 2.03 | one-off | 60,748 | 4 | front left corner of the bed at ground level |
| ORRA-2703_RidgeStrip_PotatoesLifted | primary | 4.25 x 3.6 x 1.17 | 4 x 3.6 x 0 | 53,270 | 3 | middle of the start edge, at mean ground level |
| ORRA-2704_StubbleField_HalfPloughed | primary | 3.05 x 3 x 0.24 | 3 x 3 x 0 | 32,612 | 0 | middle of the start edge, at mean ground level |
| ORRA-2704_StubbleField_HandPlough | companion | 2.8 x 0.65 x 0.95 | one-off | 5,216 | 3 | sole of the plough under its beam, at the ground it runs on; it moves to +X |
| ORRA-2705_GrainRow_LastSheaves | primary | 3.14 x 1.51 x 1.21 | 3 x 0 x 0 | 50,764 | 1 | start of the row at ground level |
| ORRA-2706_YoungGrain_NettedGap | primary | 2.62 x 0.94 x 1.08 | 2 x 0 x 0 | 15,340 | 0 | middle between the two rows, at ground level |
| ORRA-2707_CabbageRow_CutHeads | primary | 2.13 x 1.61 x 0.54 | 2 x 0 x 0 | 17,319 | 1 | start of the row at ground level |
| ORRA-2708_BeanRail_DryBunches | primary | 3.03 x 1.56 x 2.15 | one-off | 38,166 | 4 | ridge line at the first pair of poles, at ground level |
| ORRA-2709_CaneRow_PrunedFans | primary | 3.02 x 1.56 x 1.98 | one-off | 39,052 | 5 | foot of the first post at ground level |
| ORRA-2710_OldTree_BoltedSplints | primary | 2.66 x 1.83 x 3.32 | one-off | 16,879 | 5 | middle of the trunk at ground level |
| ORRA-2711_LogFlume_BoxedRepair | primary | 3.12 x 0.99 x 1.26 | 3 x 0 x -0.06 | 25,000 | 5 | start of the channel, ground level below its centre line |
| ORRA-2711_LogFlume_BoxedRepair_Water | companion | 3.12 x 0.37 x 0.07 | 3 x 0 x -0.06 | 480 | 0 | same as ORRA-2711_LogFlume_BoxedRepair |
| ORRA-2712_TroughPlanted_NewSpout | primary | 3.18 x 1.15 x 1.18 | one-off | 26,337 | 3 | left end of the old trough, middle of its depth, at ground level |
| ORRA-2713_ZigzagRails_NewLengths | primary | 3.8 x 1.08 x 1.64 | 3.4 x 0 x 0 | 8,215 | 2 | centre line of the zigzag at the first corner, at ground level |
| ORRA-2713_ZigzagRails_NewLengths_End | companion | 0.54 x 0.58 x 1.64 | one-off | 2,141 | 1 | centre line of the zigzag at the last corner, at ground level |
| ORRA-2714_WattleFence_PeeledPatch | primary | 2 x 1.34 x 1.51 | 2 x 0 x 0 | 34,273 | 2 | fence line at the start, ground level |
| ORRA-2715_BattenGate_Posts | primary | 4.09 x 0.99 x 2.6 | one-off | 4,810 | 3 | fence line at the hinge post, ground level; the opening runs to +X |
| ORRA-2715_BattenGate_Leaf | companion | 2.85 x 0.19 x 1.74 | one-off | 10,724 | 3 | hinge axis at ground level; the leaf points to +X |
| ORRA-2716_PitGlass_SashesOff | primary | 4.32 x 2.51 x 1.83 | one-off | 69,481 | 8 | front left corner of the wall at ground level |
| ORRA-2717_CompostBay_SieveHeap | primary | 3.14 x 3.59 x 1.33 | one-off | 33,416 | 5 | front left corner of the side wall at ground level |
| ORRA-2717_CompostBay_Barrow | companion | 1.9 x 0.82 x 1.42 | one-off | 6,840 | 4 | ground below the middle of the box; the wheel points to +X |
| ORRA-2718_ToolStore_AFrame | primary | 3.7 x 2.5 x 2.65 | one-off | 47,228 | 6 | middle of the open gable at ground level; opens to -Y |
| ORRA-2719_BasketStack_Mended | primary | 2.12 x 1.21 x 1.41 | one-off | 85,808 | 5 | middle of the bench at ground level |
| ORRA-2720_HayRolls_PoleBed | primary | 4.45 x 2.06 x 2.61 | one-off | 51,320 | 4 | middle of the pole bed at ground level |

### Notes per asset

* **ORRA-1701_LogCribBed_SquashRamp**: Bed of notched round logs, 2.4 x 1.3 m and 0.48 m high, seven log rounds. A lattice of poles leans from the soil over the back edge and carries four squash plants; the fruit hangs below it, where it can be cut standing behind the bed. Leaves carry wind data.
* **ORRA-1702_LavenderWall_Curve45**: Low limestone wall that follows a garden path round a bend: 45 degrees, front face on a radius of 3 m, turning left. Lavender in flower behind the coping; a cutting basket and shears lie on the wall. The end is turned 45 degrees; the straight piece continues both ends.
* **ORRA-1702_LavenderWall_Straight2m**: Straight piece of the lavender wall, 2 m long and 0.95 m deep; the wall is 0.46 m high. Same section as the curved piece ORRA-1702.
* **ORRA-1703_RidgeStrip_PotatoBloom**: Earthed-up potatoes in flower: five planted ridges, 4 x 3.6 m. Ridge spacing 0.6 m and both end profiles are those of ORRA-0203, so the strips join along X. No collision: use the landscape below it.
* **ORRA-1704_GrainEdge_ScytheSwath**: Edge of the mowing, 3 x 3 m: standing grain on the +Y side, fresh stubble with two swaths on the -Y side, all ears laid towards -Y. Repeats along X; the stubble side meets ORRA-0204, whose ground and row spacing it keeps. No collision.
* **ORRA-1705_MaizeRow_RipeCobs**: Tall broad-leaved grain with ripe cobs, seven plants in a 2 m row, about 2.2 m high. The lowest leaves are dry. Stands on the `ridge` points of ORRA-0203 or on any ground; the row spacing should be 0.6 m or more. Leaves carry wind data. No collision.
* **ORRA-1706_YoungGrain_WheelHoe**: Two rows of knee-high young grain, 0.3 m apart, 2 m long, with an iron-wheeled hand hoe standing between them. Use it once per field and the plain pair for the rest of the rows.
* **ORRA-1706_YoungGrain_KneeHighPair**: Two rows of knee-high young grain, 0.3 m apart, 2 m long and up to 0.48 m high. Repeat along X. No collision.
* **ORRA-1707_KaleRow_TallStems**: Tall kale picked from below for weeks: five bare scarred stems with leafy crowns, 2 m row, about 1 m high. Stands on the `ridge` points of ORRA-0203. Leaves carry wind data. No collision.
* **ORRA-1708_BeanStrings_HighMasts**: Runner beans on strings, two masts 3.35 m high and 4 m apart with a tight upper and lower line, guyed to pegs. Thirteen strings carry the plants. A three-legged picking ladder and a basket stand on the -Y side. Leaves carry wind data; the leaf wall has one thin collision hull.
* **ORRA-1709_BerryCage_Netted**: Fruit cage 2.4 x 1.5 m and 1.95 m high: timber frame under a cord net with a mesh of 11.5 cm. The front net is rolled up under the rail for picking; two red-berried bushes stand inside, a full basket in front. The cords are geometry, no masked texture.
* **ORRA-1710_PearBough_ForkedProps**: Young pear tree in full crop, about 3.1 m high and 2.5 m wide. Three natural forked poles with sacking pads hold up the heaviest boughs. Leaves carry wind data; collision covers trunk and props only.
* **ORRA-1711_BoardChannel_ThreeShutters**: Board channel on low trestles, 3 m long, clear width 0.34 m, falls 3 cm along +X. Three sliding shutters let the water out on the -Y side: the first is up, the second shut (new board), the third a crack open. Place the next one at (3, 0, -0.03); its first collar covers the joint. Connection height = channel floor. Water comes as a separate mesh.
* **ORRA-1711_BoardChannel_ThreeShutters_Water**: Water for the board channel: level 0.13 m above the floor, a stream through the open shutter and a trickle through the third. Same position and rotation as the channel. Flow runs along +X.
* **ORRA-1712_IronTank_CanRail**: Garden filling place: riveted green tank 1.5 x 0.66 m on stone piers, copper feed pipe, two brass taps, half cover of boards, and a rail with hanging watering cans. The open half shows water at the brim.
* **ORRA-1713_RailFence_StepStile**: Rail fence with a stile: two broad step boards run through the fence at 0.28 and 0.58 m, with a tall hand post beside them. Module 2 m, joins the plain length. People can climb over in both directions, animals cannot.
* **ORRA-1713_RailFence_Plain2m**: Plain length of the rail fence: one mortised post and three cleft rails, module 2 m, 1.2 m high. The rails end inside the post of the next piece.
* **ORRA-1714_LivingWillow_Lattice**: Fence of living willow: sixteen rods planted at a slant in both directions, tied where they cross, bound along the top and shooting into leaf. Lattice 1.46 m high, shoots up to 1.9 m, module 2 m; the pattern repeats without a post. Leaves carry wind data.
* **ORRA-1715_PoleGate_Posts**: Fixed part of the counterweighted field gate: a braced double post with the axis and a forked rest post 3.35 m along +X; clear way 3.2 m. Put the pole (separate mesh) on the point `pole_axis`, 1.06 m high. Shown here with the pole down.
* **ORRA-1715_PoleGate_Pole**: Pole of the field gate with two stone weights and a light hurdle under it. Turns round local Y: positive angles in Unreal terms lift the free end; it opens to about 75 degrees. The light end weighs down gently, a rope hangs from the tip.
* **ORRA-1716_SeedHouse_Octagon**: Eight-sided green house for seedlings, 2.8 m across the corners, eaves at 2.2 m, top of the finial 3.9 m. Limestone plinth, green iron frame, a vented lantern with copper cap. Staging with seed trays along five sides leaves a standing circle inside. Door opening 1.0 m wide and 2.1 m high on the -Y side; the leaf is a separate mesh for the point `door_hinge`. Glass is its own material slot.
* **ORRA-1716_SeedHouse_Octagon_DoorLeaf**: Door leaf of the eight-sided seed house, 0.99 x 2.1 m: green iron, glass above, plate with three scrolls below, brass handles. Turns round local Z and opens outwards.
* **ORRA-1717_CompostDrum_Trestle**: Compost barrel on a trestle: a staved drum 0.92 m long turns on an iron axle with a crank on the +X side; the strapped hatch faces -Y, finished compost lies under it. 1.35 m high. The drum is part of the mesh.
* **ORRA-1718_FieldHut_OnWheels**: Tool hut on four iron wheels, 2.5 x 1.6 m, floor at 0.67 m, roof 2.75 m high under four lapped copper sheets. The lower half of the split door is shut, the upper half is folded back; two hanging steps, shelves, pots and tools inside. A drawbar points to +X. The wheels are part of the mesh; the lower door half blocks the way in.
* **ORRA-1719_BackBasket_Pears**: Tall basket for the back, 0.62 m high, round towards the picker's hands and flat on the side that lies against the back (+Y), with two leather shoulder straps. Heaped with ripe pears; two have rolled out beside it.
* **ORRA-1720_HaySledge_RopedLoad**: Hay sledge for wet meadows: two shod runners, cross pieces and four stakes, 2.5 m long, loaded 1.45 m high with loose hay under two ropes. The draw rope lies in front (+X), a wooden rake leans on the load. The sledge and its load are one mesh.
* **ORRA-2201_PlankBed_RainHood**: Vegetable bed for the rainy season, 2.4 x 1.1 m, 0.53 m high: double board walls on stone feet in a gravel strip, copper drain spouts, and a waxed hood on bent ribs that is open to the front. A duckboard lies along the -Y side.
* **ORRA-2202_HerbFan_PebbleSplash**: Fan-shaped herb bed for wet ground, radius 1.55 m, opening to -Y. Five wedges fall outwards between stones on edge, so rain never stands. Water from the wall behind enters the pillar, leaves by the stone spout and seeps away in a bowl of pebbles. The falling water is part of the mesh (own material slot).
* **ORRA-2203_RidgeStrip_StandingWater**: Leek ridges after heavy rain, 4 x 3.6 m: washed ridges, a drain cut across them and boards laid in one furrow (top at 0.08 m). End profiles are those of ORRA-0203, so the strips join along X. The standing water is a separate mesh. No collision: use the landscape below it.
* **ORRA-2203_RidgeStrip_StandingWater_Water**: Standing water for the wet ridges, level 4 cm below the pivot, following furrows and cross drain. Same position and rotation as the ground piece.
* **ORRA-2204_StubblePatch_StrawCauseway**: Stubble in the wet season, 3 x 3 m: a path of straw over brushwood runs along X between two deep wheel ruts. Repeats along X; both sides keep the ground and rows of ORRA-0204. The water in the ruts is a separate mesh. No collision.
* **ORRA-2204_StubblePatch_StrawCauseway_Water**: Puddles for the two wheel ruts, level 4 cm below the pivot. Same position and rotation as the ground piece.
* **ORRA-2205_GrainRow_StormLaid**: Ripe grain laid flat by wind and rain, one 2 m row falling towards -Y, 0.3 to 0.7 m high with weeds coming through. Rows 0.3 m apart cover each other. Stands on any ground. No collision.
* **ORRA-2206_YoungGrain_CrownedBeds**: Winter grain on three crowned beds, 3 x 3.6 m: each bed is 0.9 m wide, rises 6 cm in the middle and sheds rain into deep water furrows 1.2 m apart. Repeats in both directions. Its profile differs from the 0.6 m ridges of ORRA-0203: leave a headland between them. The water is a separate mesh. No collision.
* **ORRA-2206_YoungGrain_CrownedBeds_Water**: Water in the furrows between the crowned beds, level 7.5 cm below the pivot. Same position and rotation as the ground piece; repeats in both directions.
* **ORRA-2207_LettuceRow_WaxedTunnel**: Three rows of lettuce on a low bed under a waxed tunnel, 2 m long, 1 m wide and 0.54 m high. The sheet is held down by stones at the back and rolled up on the -Y side for picking. Repeats along X; close the ends with ORRA-2207 End.
* **ORRA-2207_LettuceRow_WaxedTunnel_End**: End of the waxed tunnel: the sheet is drawn together and tied to a peg. Goes to the +X end of a row; turned by 180 degrees it would put the rolled side at the back, so mirror it (scale Y by -1) for the start of a row.
* **ORRA-2208_BeanRack_SlantedRoof**: Beans in a wet summer: eight poles lean outwards under a shake roof, 2.6 x 1.2 m and 2.4 m high, so the pods hang free and dry. The roof falls to the back and drips on a row of flat stones. Leaves carry wind data; the leaning plants have one collision hull.
* **ORRA-2209_CaneRow_RainCanopy**: Red-berried canes on an earth ridge with a ditch on both sides, under a ridge-shaped waxed cloth on T-posts. Module 2.4 m along X with one post per piece; finish the row with one more post of ORRA-2209 End. 2.2 m high, cloth edge at 1.7 m. Leaves carry wind data.
* **ORRA-2209_CaneRow_RainCanopy_End**: Last post of the covered cane row, with a guy rope to a peg 1.15 m further along +X.
* **ORRA-2210_YoungTree_StormGuys**: Young orchard tree in an exposed place, 2.7 m high, leaning and combed by the wind towards +X. It stands on a mound with a ring of stones and a drain round it; a leather collar and three ropes with wooden tighteners run to pegs 1.72 m away. Leaves carry wind data.
* **ORRA-2211_RubbleChannel_Spillway**: Rubble channel for storm water, 3 m long, above ground between two dry walls: clear width 0.42 m, floor at 0.10 m, falls 3 cm along +X. In the middle of the -Y side the wall drops to a low sill, and three broad steps carry the overflow down. Place the next one at (3, 0, -0.03). Connection height = channel floor. Water comes as a separate mesh.
* **ORRA-2211_RubbleChannel_Spillway_Water**: High water for the rubble channel, 0.13 m above its floor, with the overflow running down the three steps. Same position and rotation as the channel. Flow runs along +X and over the sill.
* **ORRA-2212_RainCatcher_ShakeRoof**: Rain roof for a garden without a spring, 2.3 x 1.35 m: shakes fall to a copper gutter, a rain chain leads the water into a trough cut from one trunk, and the overflow seeps into a patch of pebbles. Clear height 1.75 m at the front, 2.1 m at the back. Water in the trough is part of the mesh (own material slot).
* **ORRA-2213_CrossRail_StoneFeet**: Fence for soft, wet ground: nothing is dug in. Crossed timbers stand on stones every metre and carry a rail with a small pitched cover, 1.2 m high, module 2 m. Rails stop at x = 0 and 2 m; the last piece needs ORRA-2213 End.
* **ORRA-2213_CrossRail_StoneFeet_End**: Last pair of crossed timbers with the rail ends; closes the fence on stone feet at its +X end.
* **ORRA-2214_WattleFence_ThatchCap**: Woven fence for rainy places, 1.3 m high, module 2 m: the willow panels stand on a sill beam on stones, clear of the mud, under a small ridge of thatch. One raking prop per piece on the +Y side. A post with corner stop of any other fence can close the +X end.
* **ORRA-2215_SillGate_StonePosts**: Gateway for a track that is often under water: two rough stone posts, 3.0 m apart, and a sill of flags with drain slots, crowned in the middle and less than 2 cm above the ground. The leaf is a separate mesh for the point `hinge`.
* **ORRA-2215_SillGate_Leaf**: Closely boarded gate leaf, 2.8 x 1.1 m, that hangs 15 cm above a wet sill, with a drip board along the top, long strap hinges and a sliding bolt. Goes on the point `hinge` of ORRA-2215. Turns round local Z.
* **ORRA-2216_SeedHouse_HalfBoarded**: Seedling house for a windy, wet place, 2.7 x 1.9 m, ridge 2.8 m: glass only to the front, boards and shakes on the weather side. The uneven roof rises over the door on the +X side; rain runs through a copper gutter and pipe into a barrel. Bench with pots and trays inside, headroom 2.1 m from the door to the back wall. The door leaf is a separate mesh for the point `door_hinge`; opening 0.90 x 2.16 m. It turns outwards by up to 90 degrees.
* **ORRA-2216_SeedHouse_HalfBoarded_DoorLeaf**: Board door of the seedling house with a four-pane light and a weather board, 0.9 x 2.1 m. Turns round local Z and opens outwards.
* **ORRA-2217_CompostBox_SlopedLid**: Compost box for rainy months, two chambers, 1.8 x 1.05 m on stone feet: sloping lids with cover strips keep the rain out, one is propped open and two front boards are out. A copper gutter under the slatted floor leads the brown water into a glazed jar let into the ground.
* **ORRA-2218_ToolShelter_TurfRoof**: Tool shelter for a hillside or coast garden, 3.0 x 1.75 m: three dry-stone walls, round timber posts and a roof of living turf that falls to the back. Tools stand dry at a peg rail; a drip gutter of flat stones runs along the front. Headroom 2.05 m under the front beam and 1.8 m at the back wall. Grass carries wind data.
* **ORRA-2219_FruitHamper_WaxedCover**: Oblong willow hamper full of apples, 0.78 x 0.50 m, standing on a duckboard clear of the wet grass. A waxed cloth is tied over one half and folded back over the other. 0.55 m high.
* **ORRA-2220_BaleStack_Tarpaulin**: Sixteen hay bales on a raised slatted floor under a waxed tarpaulin, 2.1 x 1.9 m and 1.35 m high. The sheet is held by two ropes with hanging stones; one corner has come loose and shows the bales.
* **ORRA-2701_KeyholeBed_NewBoards**: Raised bed with a 0.9 m wide bay for kneeling, 2.7 x 2.2 m, 0.48 m high. The front left arm has pale new boards and one new post; its soil is dug over with the fork still in it, the middle carries cut stumps, the right arm the last leeks under straw. Iron straps hold the corners; two rotten boards lie beside it.
* **ORRA-2702_HerbBed_DryingRail**: Herb bed after the cut, 1.9 x 1.15 m: plants clipped to short stubs, bunches drying on a three-bar rail 2 m high. The front right corner has been built up again in brick with new coping stones, joined to the old ones by iron cramps.
* **ORRA-2703_RidgeStrip_PotatoesLifted**: Potato harvest on a 4 x 3.6 m strip: two ridges on the -Y side still carry dead stems, the others are opened and the crop lies on top. Two full sacks, a willow basket and a digging fork. Both end profiles are those of ORRA-0203, so the strips join along X. Sacks and basket have collision; use the landscape for the ground.
* **ORRA-2704_StubbleField_HalfPloughed**: Stubble with the first five furrows turned, 3 x 3 m. Both long edges and the stubble rows keep the ground of ORRA-0204, so it can lie between such patches; repeats along X. The hand plough is a separate mesh and stands in the open furrow at y = 0.15. No collision.
* **ORRA-2704_StubbleField_HandPlough**: Light wooden plough for one person with a pulling rope: iron share, coulter and mouldboard, depth wheel in front, two bent handles. 2.8 m long, handles 0.95 m high. Turns the soil to its right (-Y).
* **ORRA-2705_GrainRow_LastSheaves**: Last metre of standing grain on a 3 m row; the rest is cut to stubble and bound into a stook of five sheaves, a sixth lies ready. Sickle and water jug left on the ground. Ears carry wind data; only the stook has collision.
* **ORRA-2706_YoungGrain_NettedGap**: Two rows of young grain, 0.3 m apart, with a bare metre in the middle that has been sown again: fresh soil, first shoots, a cord net over three willow hoops and strips of cloth on a line against birds. 2 m long. Blades carry wind data. No collision.
* **ORRA-2707_CabbageRow_CutHeads**: Cabbage row at harvest, 2 m: four clean-cut stalks with their outer leaves, one head still standing, nine heads in a crate on the -Y side with a knife beside it. Plants 0.4 m apart as in the older rows, so they stand on the ridges of ORRA-0203; put the crate on level ground. Only the crate has collision.
* **ORRA-2708_BeanRail_DryBunches**: Bean frame after the harvest, 2.6 m long and 2 m high: the dry plants hang head down from the ridge pole with their pods, the eighteen climbing poles lie tied on two bearers in front, a basket holds the dry pods. Leaves carry wind data.
* **ORRA-2709_CaneRow_PrunedFans**: Berry row after pruning, 2.7 m between the posts: three plants with seven young canes each, spread in a fan and tied to three wires, old canes cut off low and bound into two faggots. The first post has a new top bolted to its old foot. Straw covers the soil.
* **ORRA-2710_OldTree_BoltedSplints**: Old fruit tree kept alive, about 3.1 m high: the fork is pulled together with a threaded iron rod, the cracked limb is splinted with two boards and iron straps, a yoked prop on a stone carries the other. Branches are cut back, old wounds sealed dark, new shoots carry the first leaves (wind data).
* **ORRA-2711_LogFlume_BoxedRepair**: Log channel on stone piers, 3 m long, falls 6 cm along +X. A rotten metre in the middle has been replaced by a box of new boards, caulked with moss, and a split is covered with a copper sheet. Ends, height and fall are those of ORRA-0211_LogFlume; pieces overlap by 12 cm. Water comes as a separate mesh.
* **ORRA-2711_LogFlume_BoxedRepair_Water**: Water for the repaired log channel, wider inside the box. Same position and rotation; the ends match the water of ORRA-0211. Flow runs along +X.
* **ORRA-2712_TroughPlanted_NewSpout**: Old stone trough that cracked in two: iron bands hold it and it now carries herbs and flowers. Beside it stands the new filling place: a short pillar of pale stone with a brass tap, a half barrel below it (water is its own material slot) and a green can. 2.9 m wide in all.
* **ORRA-2713_ZigzagRails_NewLengths**: Fence without posts or nails: split rails laid in a zigzag, five to a panel, crossing at the corners between two stakes. Three rails are new and pale. Two panels per piece, module 3.4 m, 1.25 m high, 0.9 m deep. Pieces interlock at the corners along X; close the last corner with ORRA-2713 End.
* **ORRA-2713_ZigzagRails_NewLengths_End**: Closing corner of the zigzag fence: short rail ends fill the gaps between the rails of the last panel. Place it on the `end` point of the last piece.
* **ORRA-2714_WattleFence_PeeledPatch**: Old willow fence, 2 m long and 1.15 m high, sagging in the middle: a hole has been closed with pale peeled rods and four new stakes, a forked prop holds it up from the +Y side, the rest of the rods lies in front. Height and line at both ends are straight, so it joins plain wattle pieces.
* **ORRA-2715_BattenGate_Posts**: Posts of a farm gate after repair, clear width 2.93 m: a tall braced hinge post and a catch post whose rotten foot carries a new top between bolted cheeks. Hinge line and catch have the spacing of ORRA-0215. The leaf is a separate mesh for the point `hinge`.
* **ORRA-2715_BattenGate_Leaf**: Gate leaf of narrow battens, 2.8 m wide and 1.28 m high, mended several times: three new battens, a doubled rail, one batten still missing. An iron stay with a turnbuckle and a small wheel at the free end keep it from sagging. Goes on the point `hinge` of ORRA-2715; turns round local Z.
* **ORRA-2716_PitGlass_SashesOff**: Low glass pit, 3.24 x 1.9 m: field-stone walls, 0.55 m in front and 0.92 m behind, with a sloping timber curb. The season is over, so two of the three sashes are off and lean on the end wall; the third has two panes replaced by boards. Raked soil, a last patch of lettuce, clay pots stacked beside it. Nobody walks inside; ground inside is 0.22 m.
* **ORRA-2717_CompostBay_SieveHeap**: Compost bay of dry stone, open to the front, 2.7 x 1.75 m and 0.95 m high, half emptied. A standing sieve with iron wire leans in front of it on two props; fine compost lies in a heap below, spade and fork are left in the work. The field barrow is a separate mesh.
* **ORRA-2717_CompostBay_Barrow**: Wooden field barrow with an iron wheel, 1.9 m long, loaded with sieved compost and a spade on top. One side board has been replaced. Belongs to ORRA-2717 but is useful in any garden.
* **ORRA-2718_ToolStore_AFrame**: Tool store in the shape of a tent, 2.5 x 2.1 m, 2.5 m high: rafters stand on two sills, the lapped boards reach to the ground. The right side is being re-boarded: six new boards are up, one gap is open, three boards wait inside. Hoes, spade, rope and a tool box in the dry, a grindstone in a water trough outside on the right. Stooping height inside, about 1.4 m clear below the collars.
* **ORRA-2719_BasketStack_Mended**: Harvest baskets being mended: four nested ones and a large one with a fresh grip on a low bench, another on its side with a new bottom. The new parts are woven in pale peeled willow. Rods soak in a tub of water beside the bench (own material slot for the water).
* **ORRA-2720_HayRolls_PoleBed**: Hay rolled up by hand and stacked three, two, one on a bed of round poles, held by wedges and short stakes; a seventh, smaller roll lies beside it. Rolls are 0.84 m thick and 0.92 m long, the stack is 2.5 m high. Two cords on every roll.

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
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GravelCompacted | 2.0 | 2048 px |  |
| M_BM_HarborCopperPatina | 1.0 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LimestoneWeathered_OtherQuarry | 2.0 | 2048 px | 0.98 x 0.8 x 0.6, everywhere |
| M_BM_LimestoneWeathered_Tuber | 2.0 | 2048 px | 0.92 x 0.62 x 0.38, everywhere |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_OvenBrick_Weathered | 0.5 | 1024 px | 0.74 x 1.16 x 1.42, everywhere |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintHullGreen | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_PineRaw_Seasoned | 1.0 | 1024 px | 0.76 x 0.84 x 1, everywhere |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailCanvas_DyedRust | 1.0 | 1024 px | 0.72 x 0.36 x 0.24, everywhere |
| M_BM_SailCanvas_Oiled | 1.0 | 1024 px | 0.84 x 0.77 x 0.6, everywhere |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_StrawPacked_GreenHusk | 0.5 | 1024 px | 0.72 x 0.86 x 0.5, everywhere |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WillowRod_Living | 0.25 | 512 px | 0.62 x 0.74 x 0.46, everywhere |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 34 passed clean, 46 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1701_LogCribBed_SquashRamp: uv_area: 133 of 19379 triangles (0.69%) have no UV area
* ORRA-1701_LogCribBed_SquashRamp: texel_density: M_BM_RopeFibre: 3.48x the density its 0.125 m tile implies
* ORRA-1703_RidgeStrip_PotatoBloom: uv_area: 474 of 44647 triangles (1.06%) have no UV area
* ORRA-1705_MaizeRow_RipeCobs: uv_area: 88 of 8496 triangles (1.04%) have no UV area
* ORRA-1708_BeanStrings_HighMasts: texel_density: M_BM_RopeFibre: 4.36x the density its 0.125 m tile implies
* ORRA-1709_BerryCage_Netted: uv_area: 660 of 43192 triangles (1.53%) have no UV area
* ORRA-1710_PearBough_ForkedProps: uv_area: 280 of 30599 triangles (0.92%) have no UV area
* ORRA-1711_BoardChannel_ThreeShutters: texel_density: M_BM_RopeFibre: 4.61x the density its 0.125 m tile implies
* ORRA-1711_BoardChannel_ThreeShutters_Water: pivot: origin is 0.044 m outside the bounds
* ORRA-1714_LivingWillow_Lattice: texel_density: M_BM_RopeFibre: 3.8x the density its 0.125 m tile implies
* ORRA-1715_PoleGate_Posts: texel_density: M_BM_RopeFibre: 3.44x the density its 0.125 m tile implies
* ORRA-1715_PoleGate_Pole: texel_density: M_BM_RopeFibre: 3.39x the density its 0.125 m tile implies
* ORRA-1716_SeedHouse_Octagon_DoorLeaf: pivot: origin is 0.012 m outside the bounds
* ORRA-1720_HaySledge_RopedLoad: texel_density: M_BM_RopeFibre: 2.4x the density its 0.125 m tile implies
* ORRA-2201_PlankBed_RainHood: texel_density: M_BM_RopeFibre: 2.76x the density its 0.125 m tile implies
* ORRA-2203_RidgeStrip_StandingWater_Water: pivot: origin is 0.040 m outside the bounds
* ORRA-2204_StubblePatch_StrawCauseway_Water: pivot: origin is 0.150 m outside the bounds
* ORRA-2206_YoungGrain_CrownedBeds_Water: pivot: origin is 0.075 m outside the bounds
* ORRA-2207_LettuceRow_WaxedTunnel: texel_density: M_BM_RopeFibre: 3.93x the density its 0.125 m tile implies
* ORRA-2207_LettuceRow_WaxedTunnel_End: texel_density: M_BM_RopeFibre: 3.33x the density its 0.125 m tile implies
* ORRA-2208_BeanRack_SlantedRoof: texel_density: M_BM_RopeFibre: 3.49x the density its 0.125 m tile implies
* ORRA-2209_CaneRow_RainCanopy: uv_area: 182 of 21253 triangles (0.86%) have no UV area
* ORRA-2209_CaneRow_RainCanopy: texel_density: M_BM_RopeFibre: 2.86x the density its 0.125 m tile implies
* ORRA-2209_CaneRow_RainCanopy_End: texel_density: M_BM_RopeFibre: 3.11x the density its 0.125 m tile implies
* ORRA-2210_YoungTree_StormGuys: texel_density: M_BM_RopeFibre: 2.9x the density its 0.125 m tile implies
* ORRA-2211_RubbleChannel_Spillway: texel_density: M_BM_BarkFissured: 2.89x the density its 1.0 m tile implies
* ORRA-2212_RainCatcher_ShakeRoof: texel_density: M_BM_BarkFissured: 2.69x the density its 1.0 m tile implies
* ORRA-2215_SillGate_StonePosts: texel_density: M_BM_BarkFissured: 3.12x the density its 1.0 m tile implies
* ORRA-2215_SillGate_Leaf: pivot: origin is 0.020 m outside the bounds
* ORRA-2216_SeedHouse_HalfBoarded_DoorLeaf: pivot: origin is 0.011 m outside the bounds
* ORRA-2218_ToolShelter_TurfRoof: texel_density: M_BM_RopeFibre: 2.33x the density its 0.125 m tile implies; M_BM_BarkFissured: 2.67x the density its 1.0 m tile implies
* ORRA-2219_FruitHamper_WaxedCover: texel_density: M_BM_RopeFibre: 2.93x the density its 0.125 m tile implies
* ORRA-2220_BaleStack_Tarpaulin: texel_density: M_BM_RopeFibre: 3.56x the density its 0.125 m tile implies
* ORRA-2702_HerbBed_DryingRail: texel_density: M_BM_RopeFibre: 4.16x the density its 0.125 m tile implies
* ORRA-2703_RidgeStrip_PotatoesLifted: texel_density: M_BM_RopeFibre: 4.93x the density its 0.125 m tile implies
* ORRA-2705_GrainRow_LastSheaves: texel_density: M_BM_RopeFibre: 3.01x the density its 0.125 m tile implies
* ORRA-2705_GrainRow_LastSheaves: degenerate_triangles: 2 of 50764 triangles have (near) zero area
* ORRA-2707_CabbageRow_CutHeads: uv_area: 196 of 17319 triangles (1.13%) have no UV area
* ORRA-2708_BeanRail_DryBunches: texel_density: M_BM_RopeFibre: 3.57x the density its 0.125 m tile implies
* ORRA-2709_CaneRow_PrunedFans: texel_density: M_BM_RopeFibre: 3.18x the density its 0.125 m tile implies
* ORRA-2711_LogFlume_BoxedRepair: texel_density: M_BM_Moss: 0.463x the density its 1.0 m tile implies; M_BM_BarkFissured: 3.14x the density its 1.0 m tile implies
* ORRA-2711_LogFlume_BoxedRepair_Water: pivot: origin is 0.786 m outside the bounds
* ORRA-2711_LogFlume_BoxedRepair_Water: texel_density: M_BM_WaterFilm: 2.98x the density its 1.0 m tile implies
* ORRA-2712_TroughPlanted_NewSpout: texel_density: M_BM_BarkFissured: 3.05x the density its 1.0 m tile implies
* ORRA-2713_ZigzagRails_NewLengths_End: pivot: origin is 0.131 m outside the bounds
* ORRA-2714_WattleFence_PeeledPatch: texel_density: M_BM_RopeFibre: 3.69x the density its 0.125 m tile implies
* ORRA-2716_PitGlass_SashesOff: texel_density: M_BM_BarkFissured: 3.07x the density its 1.0 m tile implies
* ORRA-2717_CompostBay_SieveHeap: texel_density: M_BM_BarkFissured: 2.76x the density its 1.0 m tile implies
* ORRA-2718_ToolStore_AFrame: texel_density: M_BM_RopeFibre: 2.46x the density its 0.125 m tile implies; M_BM_BarkFissured: 2.86x the density its 1.0 m tile implies
* ORRA-2720_HayRolls_PoleBed: texel_density: M_BM_RopeFibre: 3.11x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Moving parts

Everything else is static. Angles are Blender angles; the part was turned in steps of 5 degrees and compared with the fixed mesh.

| Part | Movement | Free range |
|---|---|---|
| `1715 PoleGate_Pole` on `pole_axis` | about Y, free end upwards | 0 (closed) to -50 degrees |
| `1716 SeedHouse_Octagon_DoorLeaf` on `door_hinge` | about Z, outwards | 0 to -110 degrees |
| `2216 SeedHouse_HalfBoarded_DoorLeaf` on `door_hinge` | about Z, outwards | 0 to -120 degrees |
| `2215 SillGate_Leaf` on `hinge` | about Z, both ways | 0 to 90 degrees either way |
| `2715 BattenGate_Leaf` on `hinge` | about Z, outwards | 0 to -100 degrees; the little wheel runs on the ground |

The drum of 1717, the sluice boards of 1711, the taps, the plough, the barrow and the wheels of 1718 do not move; they are part of their meshes or loose static pieces.

## Materials to set up by hand

* **Tinted instances.** These use the textures of another material with the colour multiplied (linear). Make each a Material Instance with one colour parameter:

| Instance | Textures of | Multiply by | Used for |
|---|---|---|---|
| `M_BM_LimestoneWeathered_OtherQuarry` | `M_BM_LimestoneWeathered` | 0.98 / 0.80 / 0.60 | stone of repairs |
| `M_BM_OvenBrick_Weathered` | `M_BM_OvenBrick` | 0.74 / 1.16 / 1.42 | old brick |
| `M_BM_PineRaw_Seasoned` | `M_BM_PineRaw` | 0.76 / 0.84 / 1.00 | new boards |
| `M_BM_LimestoneWeathered_Tuber` | `M_BM_LimestoneWeathered` | 0.92 / 0.62 / 0.38 | potatoes |
| `M_BM_SailCanvas_Oiled` | `M_BM_SailCanvas` | 0.84 / 0.77 / 0.60 | waxed light cloth |
| `M_BM_StrawPacked_GreenHusk` | `M_BM_StrawPacked` | 0.72 / 0.86 / 0.50 | maize husks |
| `M_BM_WillowRod_Living` | `M_BM_WillowRod` | 0.62 / 0.74 / 0.46 | green willow |
| `M_BM_SailCanvas_DyedRust` | `M_BM_SailCanvas` | 0.72 / 0.36 / 0.24 | cloth strips |

* **Plants** use the shared leaf atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed). The second UV set `Wind` carries the wind data as in the earlier batches: see `UNREAL_IMPORT.md`.
* **Water** has its own slot `M_BM_WaterFilm`, partly as separate `..._Water` meshes, partly inside troughs, tubs and tanks. **Glass** has the slot `M_BM_PaneGlass`: use a translucent material and switch Nanite off for this slot.
* **Wet places** are painted in the red channel of the vertex colour (green moss, blue grime, alpha random). Without the wetness function of `UNREAL_IMPORT.md` the V5 pieces look drier than meant.

## Pictures

`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. The `_assembly_*.png` pictures join the finished meshes; the ground and the loose
grass on it are stand-ins and not part of the delivery. They were rendered one build before the last one; since then only hidden faces and joints of 1716, 2711, 2716, 2218 and the door latch of 2216 changed by a few millimetres.

## Rebuild

`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests

All in Blender, on the finished FBX files unless said otherwise. `tools/` is the folder beside the batches.

* **Re-import:** 80 files read back and compared with the manifest, 0 errors (`validation/validation_report.md`). The warnings that remain are listed below.
* **Orientation:** 80 of 80 meshes face outwards.
* **Faces in the same plane:** none larger than 3 cm2 (five places, straw, iron clamps and stones against each other).
* **Joints:** `joints.json` lists 25 joints between the pieces and to ORRA-0203, 0204 and 0211 of Batch_009; all outlines meet within 10 mm. Fences, 1711, 2211 and 2209 have no common outline (single posts, stones, collars) and were only
  looked at.
* **Walking test** with a body of 0.36 m radius and 1.92 m height, on the collision hulls and on the visible mesh: it reaches the floor of 1716, 2216 and 2218, passes 2215 and 2715 and climbs the stile 1713 (`walk_floors.json`). The doors and
  leaves are separate meshes and were not in the way. The test has no slope limit and does not replace a walk in Unreal.
* **Moving parts:** turned in steps of 5 degrees against the fixed mesh, see "Moving parts".
* **Loose parts:** `python Batch_060/loose_parts.py` lists every part that touches nothing. What is left are leaves, straw, clods, pebbles, stones with an open joint, and tools, tubs and baskets that stand on the ground on purpose.
* **Thresholds** of 1716 and 2216: level with the floor. The open joint the tool reports lies 2 to 9 cm below the threshold, in the ground.
* **Collision hulls:** 144, none with an inward corner. **Wood grain:** one board with the grain at 45 degrees, on purpose: the triangular cheek beside the dormer of 2216, whose boards stand upright.

Warnings that remain on purpose:

* Thin cords and thin bark have 2 to 5 times the normal texel density.
* Open edges of soil sheets (1703, 2203, 2206, 2703) show their back at the outer border. The next piece or the landscape covers them.
* The pivot of the water meshes, of the two door leaves, of `2215 SillGate_Leaf` and of `2713 ..._End` lies outside their own bounds: it is the pivot or hinge of the main piece.
* About 1 % of the leaf triangles (tips) have no area in the texture.

## Known weak points

* Nothing here has been seen in Unreal: scale, collision, Nanite, wind, wetness, plants and frame cost are untested there.
* **Many leaf cards.** Field strips, lavender, beans and hay are made of single cards and straws. 1703, 1704, 1708 and 2205 are meant for the foreground; use the simpler V1 fields of Batch_009 for the distance.
* **Heavy pieces:** 2719 (86,000 triangles), 2216 (83,000), 2218 (79,000), 2220 (78,000), 2716 (69,000), 2702 (61,000). Use Nanite; as ordinary static meshes they need reduced LODs.
* **Many materials:** 2218, 2216, 2212, 2716 and 2712 have 11 to 13 slots. Do not scatter them.
* **Field pieces, crop rows and young grain have no collision.** Use the landscape below them.
* **V6 pieces are recognisable.** Each repair is a single event (brick corner, boxed length, peeled patch): at most one of a kind in a view, between plain pieces.
* Plant pieces always carry the same plants. Turn or mix them. The rows of a field strip must not be mirrored in Y next to each other without looking at the ends.
* Props, splints, hinges and roofs were sized by eye. They are looks, not calculations.
* The A-shaped store (2718) can only be entered stooping; the door of the wheeled hut (1718) is half shut. Neither is meant to be walked into.
* Thin parts (nets, strings, wires, chains) may shimmer in the distance.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `2715_BattenGate_Posts`: the copper cap now has four sides like the post; before, it had six. Origin, size, connection points, collision and material names are unchanged.
