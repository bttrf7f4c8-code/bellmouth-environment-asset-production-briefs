# Batch_043 - Wayfinding and civic identity: footpath and large versions

Catalog rows **ORRA-0981 to ORRA-1000** (variant V2, compact pedestrian-scale marker) and **ORRA-1481 to ORRA-1500** (variant V3, large civic or distant-readable marker): 40 assets and
47 companion pieces. They are the small and the large sister of the sign set `ORRA-0481` to `0500` (Batch_016) and use the same letters, pictures and paint.

None is a scaled copy. The small signs are read from two to five metres and stand low, hang from a wall or lie in the path; the large ones work by their outline first (a wheel, a drop of
light, a diamond, a drum, a mast with a basket) and only then by their words.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Standing signs:** on the ground, z = 0. The front looks to -Y (Unreal: +Y); arrows point along +X unless the note says otherwise.
* **On a wall:** the pivot is on the wall face, y = 0, and the sign stands out to -Y. Fixing heights that fit the 1.75 m figure:

| Piece | Height of the pivot |
|---|---|
| `0982` fish on a bracket | 2.75 m |
| `0987` door number | 1.7 m, beside the door |
| `0991` clinic slide board | 1.5 m |
| `0993` library shelf sign | 2.6 m |
| `0994` crafts seal | 1.9 m, over a door knocker, or 2.4 m over a door |
| `0995` water plate | 1.35 m |
| `1000` door flag | 2.7 m |
| `1493` library blade | 5.2 m |
| `1494` crafts half round | lower edge at the top of the gate opening; the two supports hang 0.44 m lower beside it |

* **On a roof:** `1482` stands on a flat roof or on a level row of sleepers.
* **Hanging free:** `0989` berth float hangs from a bollard or a ring; `0997` chain hangs between two posts.

## Pieces with words, and the same pieces without
Letters are raised, painted strokes that belong to the mesh. Every sign with a word or a number has a sister `..._Blank` (or `_Empty`, `_NoWord`) on which the space is free, so that a different name, another language or
your own lettering can go there. The only exception is the clinic tag `0991`: its words are fixed, the slide shows OPEN or CLOSED. Words used: WELCOME TO, BELLMOUTH, HARBOR, COOPERATIVE, MARKET, RIVER CROSSING, FARMS, TRAIL, OPEN, CLOSED, CLINIC, SCHOOL, LIBRARY, PLOT, MERIDIAN. Spelling follows the catalog.

## Pieces that go together
* **Path map** `0988`: stone desk with map, desk without map and the loose plate share one origin. The same is true for the map wall `1488`.
* **Crossing posts** `0984`: 2.10 m apart along +X, the last one is `CrossingPost_RopeEnd`.
* **Market mast** `1483`: `MarketMast_Closed` has no basket; hang `MarketMast_Basket` on the point `basket`, or stand it at the foot.
* **Quarter column** `1487`: shows 12. For other numbers take `QuarterColumn_Blank` and the ten loose plates; the points `plate 1a` to `plate 4b` give place and direction.
* **Harbour mast** `1500` and **door flag** `1000`: pole and cloth are available separately. The flat cloths are meant for simulation or a wind material.
* **Verge rail** `1496`: lengths join every 4.0 m.

## Sizes
| Row | Footpath (V2) | Large (V3) |
|---|---|---|
| 81 Welcome | boundary stone with name tiles, 0.75 m | gantry over the road, 7.6 x 5.4 m |
| 82 Cooperative | carved fish on a bracket | roof sign, 8.5 m wide |
| 83 Market | post with basket and arrow, 1.8 m | mast with hoisted basket, 6.8 m |
| 84 Crossing | hand-rope post, 1.0 m | three-legged day mark, 5.3 m |
| 85 Farms | plough share on a stake | cart wheel over five boards, 4.4 m |
| 86 Trail | slab with paint band | cairn with open drum, 5.6 m |
| 87 Number | oval door plate | column with four faces, 4.1 m |
| 88 Map | knee-high stone desk | wall with three bays, 5 m |
| 89 Berth | cork float on a rope | two boards in a wedge, 4.6 m |
| 90 Timetable | board with pegs | departure board with glass hood, 5.1 m |
| 91 Clinic | slide board | lantern post, 4.1 m |
| 92 School | painted pickets with a bell | arch of three hoops, 4.9 m wide |
| 93 Library | five book spines | upright letters, 4.9 m |
| 94 Crafts | bronze ring seal | carved half round, 3.2 m |
| 95 Water | plate with cup | lit copper drop, 4.1 m |
| 96 Verge | willow hoops with a leaf | 4 m iron rail with three leaves |
| 97 Closed | chain with a red disc | barrier with two lamps, 3 m |
| 98 Plot | two pegs with string | board with a plan, 2.7 m |
| 99 Meridian | split stone with a stud | pylon with three rings, 5.2 m |
| 100 Flag | short staff on a wall | harbour mast, 13.3 m |

