# Batch_058 - Homes, textiles and interiors: softer, in daily use, and repaired

Catalog rows **ORRA-1801 to 1820** (variant V4, softer textiles or joinery for a sheltered room), **ORRA-2301 to 2320** (V5, daily-use arrangement with believable wear) and **ORRA-2801 to 2820** (V6, older
repaired crafted version): 60 assets and 9 companion pieces, 69 meshes. They continue the home set `ORRA-0301` to `0320` (Batch_012) and its compact and larger versions (Batch_035).

None is a recoloured copy of an earlier piece. The three groups tell who lives in a room:
* **V4, sheltered and warm:** rounded joinery, padding, quilting, gathered cloth, printed curtains. Sage, clay, oat and ochre.
* **V5, people have just been here:** a bed slept in, drawers not quite shut, coats on the hooks, a rug worn along the path. Dents, folds and hollows are modelled, not painted on.
* **V6, old and mended:** splints, butterfly keys, iron corners, patches, darned holes, one new board among old ones. Every repair answers a break that can be seen.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Where the pivot is
* **Furniture:** on the floor, z = 0. The front looks to -Y in Blender (Unreal: +Y). Free pieces have the pivot in the middle, so against a wall they need half their depth as a distance; bookcases (`1812`, `2312`, `2812`), the box bed and all curtains have it on the wall face (y = 0).
* **Beds:** in the middle of the bed on the floor, head end on -X.
* **On a wall:**

| Piece | Height of the pivot |
|---|---|
| `1818` woven picture, `2818` old picture | 1.55 m |
| `1819` peg rail | 1.70 m |
| `2318` picture ledge | 1.35 m |
| `2319` hook board | 1.65 m |
| `2819` old peg board | 1.60 m |
| `2314`, `2814` curtains | height of the rod: about 2.1 to 2.25 m |

* `1814`, `1815`, `2315` and `2815` hang from the floor level of the wall: put the pivot on the floor in the middle of the window or doorway.
* **Small pieces** (pillows, blankets, bowls, jugs, cushions): centre of the underside.

## Pieces that go together
* **Beds and bedding are separate**, so a bed can stand empty or with other bedding. The bed has the point `bedding`; put the companion there. Pairs: `1801`, `1802`, `2301`, `2302`, `2801`, `2802`.
* **Doors that can move:** the right door of `1812` on `door hinge`, of `2306` on `right door hinge`, of `2806` on `odd_door`. All other doors and drawers are part of their piece.
* `1811` lies on the seat of a bay window or a built-in bench, `2311` and `2811` on any bench of 0.5 m depth.

## Sizes
| Row | Softer (V4) | In use (V5) | Repaired (V6) |
|---|---|---|---|
| 01 Single bed | box bed with curtains, 2.12 x 1.00 m | slept in, blanket over the rail, 2.05 x 0.96 m | rope-laced, one new foot, 2.04 x 0.94 m |
| 02 Double bed | padded round headboard, 2.10 x 1.56 m | cap for books, bench at the foot, 2.50 x 1.59 m | wide boards, eight iron corners, 2.09 x 1.49 m |
| 03 Sleeping mat | folded in three, tied | laid out and slept in | half unrolled, patched |
| 04 Blankets | three on a stand | heap after a cold night | darned, with the darning egg |
| 05 Pillow | two with frills | dented, half out of its case | ticking with patches |
| 06 Wardrobe | curtains instead of doors, 2.10 m | open, clothes inside, 1.96 m | planks, one door from elsewhere, 1.86 m |
| 07 Chest | curved front, swing mirror | five drawers, three ajar | rope handles, one new drawer |
| 08 Small table | round, cloth to the floor | bedside, lamp and book | splinted leg, keyed top |
| 09 Low stool | plaited wool seat, no legs | sagged rush seat | rewoven with two cords |
| 10 Dining chair | padded balloon back | bow back, apron thrown over | ladder back, one new leg |
| 11 Bench cushion | bay window, two bolsters | two hollows, knitting | four pieces of cloth and leather |
| 12 Bookshelf | lattice doors below, 1.91 m | goes down in steps, 1.43 m | propped and doubled, 1.75 m |
| 13 Screen | bent frames, gathered linen | louvres, clothes thrown over | one leaf of old sail |
| 14 Window curtain | three layers, swag | pushed aside, rod bent | made longer twice |
| 15 Door curtain | quilted, on a swinging arm | corner hooked aside | three lengths of old sail |
| 16 Rug | half round, deep pile | worn path, curled corner | new binding, patches |
| 17 Vase | low bowl, round bunch | jug, fallen petals | riveted, dry seed heads |
| 18 Wall picture | woven, round frame | ledge with four pictures | old oil picture, mended frame |
| 19 Peg board | padded hangers, shelf | coats of a family | five hooks of five kinds |
| 20 Laundry basket | lined, padded lid | heaped full | front woven anew |

