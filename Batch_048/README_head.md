# Batch_048 - Roads, stairs and bridges: wet coast, hillside and mended versions

60 catalog rows, each with its own construction, and 23 companion pieces (83 meshes):

* **ORRA-1601 to 1620**, V4 "wet coastal drainage": every piece does something with water. Falls, gutters, slotted stones, open gratings, weep holes, a sea wall that throws waves back.
* **ORRA-2101 to 2120**, V5 "sloped / hillside": the climb is built in. Bends that rise, tables that lie level in a steep street, stepped channels, bridges between banks of different height.
* **ORRA-2601 to 2620**, V6 "worn and repaired": every repair has a cause that can be seen. A trench, lost rails, a broken step, a washed-out wall, an arch that fell in.

**13 rows were already filled** by the measured street pieces of Batch_006 (1607, 1609, 1610, 1611, 2101, 2102, 2103, 2115) and Batch_011 (1602, 2107, 2109, 2110, 2111). Here they get a second, different
construction. These 13 meshes carry `role: "alternate"` in the manifest, so the rows are not counted twice; the other 47 are `primary`.

V1 of the same twenty subjects is in Batch_001 and Batch_006, V2 and V3 in Batch_011 and Batch_027.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Heights and directions

* **z = 0 is the walking surface**, or the road at a kerb. Pavement level is z = 0.12, kerb profile as in `ORRA-0107` (0.16 x 0.12 m, back edge on y = 0, road on -Y).
* **+X is the direction of the run**, fronts face -Y (Unreal: +Y). `start` and `end` in the manifest (`snap.connections`) say where the next piece goes.
* A turn of +90 degrees in Blender is **-90 degrees of yaw in Unreal**. The angles below are Blender angles.
* **Pieces with a climb must not be pitched.** Their joints are upright, the next piece starts at the `end` point, which lies higher. Their `module_m` has the climb as the third number.
* Mirroring with scale Y = -1 gives the other hand where the notes say so.
* **Lips made on purpose:** 2102 (16 mm between the lapped courses), 2110 (the edge of every pool), 2615 (up to 20 mm, single boards), 2609 (10 mm at the road, 14 mm at the pavement). At all other joints of walked
  surfaces the two sides differ by less than 1 cm in the middle value; single cobbles by up to 2 cm. The middle row of 1602 lies up to 18 mm lower than ORRA-0102 where the two meet.

## Joints to the older batches

| Piece | Goes on with |
|---|---|
| 1601, 1603, 2603, both ends of 2103, `SlopeRoad` ends | ORRA-0101, ORRA-2101_PitchRoad (Batch_006), all 4 m wide |
| 2601, 2602 | replace one tile of ORRA-0101_CobbleRoad_Calm and ORRA-0102, same stones on all edges |
| 1602 | ORRA-0102 |
| 2604, `1604 ..._End` | ORRA-0104 |
| 1605, 2105, 2605 | ORRA-0105 |
| 1608, 2107, 2109, 2607, 2608, low end of `2108 ..._RunOut` | ORRA-0107 |
| 1607, 1609 | ORRA-1610_KerbDrain (Batch_006) |
| 2610, 2611 | ORRA-0110 |
| 2606; 2620; 2616; 2619 | same size and levels as ORRA-0106; 0120; 0116; 0119 |
| 2613 | ORRA-0113 |
| 1615, 2115, 2615 | ORRA-0115 and ORRA-2115_Boardwalk (Batch_006), deck 2 m wide |
| 2618 | bays of ORRA-0118 |

**No direct joint to the measured streets of Batch_011.** `RiseStreet` is 4.88 m wide with pavements 65 mm high, `QuayStreet` falls to one side; the pieces here are made for the 4 m road with a kerb of 0.12 m.
Let one set end before the other begins, for example at a side street. No joint to Batch_011 was measured.

## The climbing road set

8 cm per metre. In this order, each on the `end` point of the one before:

| Piece | Turn at its end | Climb |
|---|---|---|
| `SlopeRoad_Foot2m` | 0 | 0.08 m |
| `BendRoad_R6_Left` / `_Right` | +30 / -30 degrees | 0.2513 m |
| `ORRA-2101_PitchRoad_1m_*` (Batch_006), pitched by 4.57 degrees | 0 | 0.08 m per metre |
| `SlopeCrossing_LevelTable` | 0 | 0.32 m |
| `SlopeRoad_Crest2m` | 0 | 0.08 m |

Kerbs of the left bend: `KerbCurve_RisingInner` at (0, 2, 0) of the bend, `KerbCurve_RisingOuter` at (4.0, -0.928, 0.2513) turned by 210 degrees. For the right bend mirror both.

## What is different

| Subject | V4, wet coast | V5, hillside | V6, repaired |
|---|---|---|---|
| 01 Cobbles | 1601: stone gutter runs slantwise across the road | 2101: bend that climbs, with foot and crest | 2601: closed trench, brown patch, hole with rubble |
| 02 Flags | 1602: falls to a middle row of pierced stones | 2102: five courses lap like shingles, 10 per cent | 2602: broken flags in iron cramps, brick patch |
| 03 Crossing | 1603: raised dry table between two slotted drains | 2103: level table in a street of 8 per cent | 2603: old rail slots filled with wooden blocks |
| 04 Gravel | 1604: one-sided fall, rills, trench of washed stone | 2104: cut into the hill, bank above, bank below | 2604: three holes, filled, bridged and open |
| 05 Earth | 1605: bank of brushwood bundles over marsh | 2105: roots make the steps | 2605: old plank door over a mud hollow |
| 06 Steps | 1606: water runs down a stepped runnel beside the feet | 2106: winding quarter turn round a drum | 2606: every tread from another material |
| 07 Kerb bend | 1607: mouths through the kerb | 2107: rises with the bend | 2607: brick, brown and strapped stones |
| 08 Corner | 1608: cast hood over a gully mouth | 2108: three fan steps to a high pavement | 2608: split stone in iron bands |
| 09 Dropped kerb | 1609: slotted plates over the running gutter | 2109: the whole pavement dips along the kerb | 2609: hinged iron plate on wedges |
| 10 Channel | 1610: open V of slabs with a silt pot | 2110: four pools, each with a lip | 2610: iron pipe spliced into the lost middle |
| 11 Grate | 1611: domed grate in dished stones | 2111: across the whole street | 2611: half old grate, half riveted plate |
| 12 Culvert | 1612: tidal outfall with flap and winch | 2112: stepped drop inlet with a bar hood | 2612: sunk arch on timber centrings |
| 13 Low wall | 1613: sea wall with a curled top | 2113: raking wall, stepped coping | 2613: breach closed with brick |
| 14 Terrace wall | 1614: water stair in a harbour wall | 2114: three planted beds, stepped at small buttresses | 2614: tie rods, wall plates, raking shore |
| 15 Boardwalk | 1615: slats along the run, wave screen | 2115: ramp with cleats and trestle | 2615: boards of all kinds, spliced pile |
| 16 Stone bridge | 1616: tide causeway with three mouths | 2116: skew arch between uneven banks, steps | 2616: iron girders where the arch fell in |
| 17 Hanging bridge | 1617: eye bar chains, open iron deck | 2117: hangs on a slope, rungs on the deck | 2617: trestle under the middle |
| 18 Covered bridge | 1618: copper barrel roof, louvres to the sea | 2118: covered stair, roofs step up | 2618: half new boards, half old shakes with a hole |
| 19 Hairpin | 1619: seeping rock, gutter on the inside | 2119: round bastion on a dry wall | 2619: slumped side on a log crib |
| 20 Stair landing | 1620: drained landing, quarter turn, spout | 2120: stair that forks in front of a niche | 2620: timber flight over the broken one |

