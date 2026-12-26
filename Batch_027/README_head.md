# Batch_027 - Roads, stairs and bridges: narrow footpath and wide service versions

Catalog rows **ORRA-0601 to ORRA-0620** (variant V2, narrow pedestrian path) and **ORRA-1102 to ORRA-1120** (variant V3, wider service route). The rows 0602, 0610 and 1101 were made for the
measured Bellmouth streets and are in Batch_011; this batch closes the rest: 37 rows, 49 meshes with companion pieces.

None is a scaled copy of the first set (`ORRA-0101` to `0120`). The narrow pieces are for one person on foot, the wide ones for a hand cart, a tram street or a pipe beside the path.
Two groups follow the project owner's concept pictures: the **stone bridge over the river** (big arch, pier with a round nose under a cone, small flood arch, round green iron door, clamped
green pipe) and the **pipe bridge over the gorge** (stone pylons with green iron heads, thick laid cables, rod hangers, timber deck, water main along one side, copper pipes, caged lamp).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Heights and directions
* **z = 0 is the walking surface**, or the road at a kerb. Pavement level is z = 0.12, kerb profile as in `ORRA-0107` (0.16 m wide); the heavy kerb of `1107` and `1108` is 0.30 m wide and equally high.
* **+X is the direction of the run.** `start` and `end` points in the manifest (`snap.connections`) say where the next piece goes.
* Paths, roads, kerbs, walls and boardwalks with a `module` repeat without a gap along X.

## Bridges
| Bridge | Pieces, in this order | Pivot of each piece on the X axis |
|---|---|---|
| Stone bridge `1116` | flood arch (turned by 180 degrees), pier, span, pier, flood arch | flood arch at 0 (turned), pier 0, span 2, pier 11, flood arch 13 |
| ... longer | add `RiverPier` + `RiverSpan9m` | every 11 m |
| Clamped pipe `1116` | same pivot height as the bridge; its drop ends above the cone of a pier | 2.36 m before the pivot of that pier |
| Pipe bridge `1117` | approach, tower, span 1, 2, 3, tower, approach | 0, 8, 9.6, 17.6, 25.6, 33.6, 35.2 |
| Covered cart bridge `1118` | gate, bays, gate (turned by 180 degrees) | gate 0, bays from 2.45 every 3 m |
| Covered foot bridge `0618` | entrance, bays, entrance (turned) | entrance 0, bays from 1.8 every 2 m |
| Clapper bridge `0616`, wire bridge `0617` | one piece | |

* **Water under the stone bridge** stands at z = -5.0, 4.2 m below the crown of the big arch.
* **Second approach of the pipe bridge:** the main must stay on the +Y side, so the approach cannot simply be turned round. Mirror it (scale Y = -1 after turning by 180 degrees), or end the path at the second tower.
* **The turned flood arch** has its iron door on the other side of the bridge. That is intended.

## Sizes
| Row | Narrow (V2) | Wide (V3) |
|---|---|---|
| 01 Cobbles | lane with middle gutter, 1.6 m | Batch_011 |
| 02 Flags | Batch_011 | cart tracks of dark granite, 4 m |
| 03 Crossing | three stepping stones | flagged walk over a tram street, 4 m |
| 04 Gravel | garden walk with boards, 1.2 m | road with grass centre and ditch, 3.6 m |
| 05 Earth | trodden line in grass | farm track with log gutters, 3 m |
| 06 Steps | seven garden slabs | stepped street with cart ramps, 3.2 m |
| 07 Kerb | garden edging, bend of 1 m | iron-shod heavy kerb, bend of 6 m |
| 08 Corner | guard stone | quarter circle with three chained bollards |
| 09 Dropped kerb | one grooved ramp stone, 1 m | cart entry, 2.7 m |
| 10 Channel | Batch_011 | deep channel with stone covers |
| 11 Drain | stone rosette | twin cast grate |
| 12 Culvert | one stone slab over a ditch | two arches with debris rack |
| 13 Low wall | dry wall with leaning coping | piers and green pipe rails |
| 14 Terrace wall | steps that stick out of the wall | blind arch with seat, 4.3 m high |
| 15 Boardwalk | two planks and one rail | iron frame with trolley rails, 4 m |
| 16 Stone bridge | clapper bridge, three slabs | arch bridge, span 8 m |
| 17 Hanging bridge | wire bridge for one person, 10 m | pipe bridge, 24 m |
| 18 Covered bridge | board gable, 1.5 m clear | stone gate and lattice walls, 3 m clear |
| 19 Hairpin | log steps round a post | cart turn round a planted wall end |
| 20 Stair landing | seat in a wall niche | lamp pillars and planted urns |

