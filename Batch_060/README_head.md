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

