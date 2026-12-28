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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1801_BoxBed_SageCurtain | primary | 2.23 x 1.05 x 2.12 | one-off | 32,616 | 8 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-1801_BoxBed_Bedding | companion | 1.92 x 0.88 x 0.37 | one-off | 27,436 | 1 | centre of the underside; the pillow is on -X |
| ORRA-1802_PaddedBed_RoundHead | primary | 2.09 x 1.56 x 1.2 | one-off | 25,904 | 4 | centre at floor level; the head end is on -X |
| ORRA-1802_PaddedBed_Bedding | companion | 2 x 1.57 x 0.54 | one-off | 59,900 | 1 | centre of the underside; the pillows are on -X |
| ORRA-1803_FoldedMat_PillowTied | primary | 0.76 x 0.74 x 0.41 | one-off | 20,456 | 2 | centre of the underside; it lies on a bed, a shelf or the floor |
| ORRA-1804_QuiltStand_ThreeThrows | primary | 0.89 x 0.39 x 0.98 | one-off | 13,056 | 3 | centre at floor level; both long sides can be seen |
| ORRA-1805_PillowPair_Frilled | primary | 0.79 x 0.56 x 0.31 | one-off | 20,120 | 2 | centre of the underside; it lies on a bed, a shelf or the floor |
| ORRA-1806_CurtainWardrobe_ArchedTop | primary | 1.2 x 0.65 x 2.11 | one-off | 55,340 | 2 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-1807_BowChest_LinenRunner | primary | 1.09 x 0.67 x 1.22 | one-off | 20,536 | 2 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-1808_RoundTable_ClothToFloor | primary | 0.92 x 0.91 x 0.7 | one-off | 44,620 | 1 | centre at floor level |
| ORRA-1809_Hassock_PlaitedWool | primary | 0.45 x 0.47 x 0.39 | one-off | 39,596 | 1 | centre at floor level |
| ORRA-1810_PaddedChair_BalloonBack | primary | 0.51 x 0.58 x 0.95 | one-off | 22,428 | 3 | centre on the floor; the front looks to -Y (Unreal: +Y) |
| ORRA-1811_BayCushion_TwoBolsters | primary | 1.6 x 0.5 x 0.47 | one-off | 35,688 | 2 | on the seat of a bay window, in the middle of the front edge; the window side is +Y (Unreal: -Y) |
| ORRA-1812_CurtainedBookcase_LatticeDoors | primary | 1.02 x 0.37 x 1.94 | one-off | 39,920 | 2 | wall plane at floor level, middle of the unit; it opens to -Y (Unreal: +Y) |
| ORRA-1812_CurtainedBookcase_Door | companion | 0.44 x 0.05 x 0.62 | one-off | 8,196 | 1 | hinge line at the lower edge; the leaf runs to -X and opens towards -Y (Unreal: turn yaw 0 to -110) |
| ORRA-1813_ClothScreen_ArchedLeaves | primary | 1.48 x 0.33 x 1.74 | one-off | 28,788 | 3 | floor level in the middle of the screen |
| ORRA-1814_LayeredCurtain_ScallopedSwag | primary | 1.97 x 0.18 x 2.46 | one-off | 60,124 | 1 | wall plane at floor level, middle of the window |
| ORRA-1815_QuiltedDoorCurtain_SwingArm | primary | 1.32 x 0.14 x 2.39 | one-off | 29,378 | 0 | wall plane at floor level, middle of the doorway; the arm turns about the line x = -0.63, y = -0.085 |
| ORRA-1816_HalfMoonRug_DeepPile | primary | 1.35 x 0.68 x 0.03 | one-off | 11,880 | 0 | on the floor, middle of the straight side; put that side against a door, a bed or a hearth |
| ORRA-1817_PosyBowl_SoftFlowers | primary | 0.33 x 0.33 x 0.26 | one-off | 5,734 | 1 | centre of the underside |
| ORRA-1818_WovenView_LinenMount | primary | 0.63 x 0.04 x 0.76 | one-off | 8,572 | 0 | wall plane in the middle of the picture, which faces -Y (Unreal: +Y); hang it at 1.55 m |
| ORRA-1819_PegRail_PaddedHangers | primary | 1.61 x 0.13 x 0.89 | one-off | 18,278 | 1 | wall plane at the middle of the board, which faces -Y (Unreal: +Y); hang it at 1.70 m |
| ORRA-1820_LinedHamper_PaddedLid | primary | 0.62 x 0.74 x 1.05 | one-off | 64,848 | 2 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-2301_SleptBed_BedsideRail | primary | 2.06 x 1.16 x 0.98 | one-off | 15,406 | 3 | centre at floor level; the head end is on -X, the open side on -Y (Unreal: +Y) |
| ORRA-2301_SleptBed_Bedding | companion | 1.91 x 1 x 0.32 | one-off | 46,836 | 1 | centre of the underside; the pillow is on -X |
| ORRA-2302_SharedBed_BenchAtFoot | primary | 2.53 x 1.59 x 1.31 | one-off | 23,668 | 5 | centre of the bed at floor level; the head end is on -X, the bench on +X |
| ORRA-2302_SharedBed_Bedding | companion | 1.97 x 1.62 x 0.37 | one-off | 74,292 | 1 | centre of the underside; the pillows are on -X |
| ORRA-2303_MatOnFloor_SleptIn | primary | 1.9 x 1.53 x 0.23 | one-off | 46,936 | 1 | centre of the mattress on the floor; the pillow is on -X |
| ORRA-2304_BlanketPile_Rumpled | primary | 0.91 x 0.74 x 0.36 | one-off | 22,064 | 2 | centre of the underside; it lies on a bed, a shelf or the floor |
| ORRA-2305_DentedPillow_SlippedCase | primary | 0.86 x 0.58 x 0.17 | one-off | 23,020 | 1 | centre of the underside; it lies on a bed, a shelf or the floor |
| ORRA-2306_OpenWardrobe_ClothesHung | primary | 1.14 x 1.03 x 2.15 | one-off | 29,216 | 6 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-2306_OpenWardrobe_Door | companion | 0.47 x 0.08 x 1.5 | one-off | 1,148 | 1 | hinge line at the lower edge; the leaf runs to -X and opens towards -Y (Unreal: turn yaw 0 to -110) |
| ORRA-2307_UsedChest_ThreeAjar | primary | 0.95 x 0.67 x 1.18 | one-off | 22,904 | 2 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-2308_NightTable_LampAndBook | primary | 0.44 x 0.56 x 0.95 | one-off | 10,394 | 2 | centre at floor level; it opens to -Y (Unreal: +Y) |
| ORRA-2309_SaggedStool_PolishedRungs | primary | 0.42 x 0.35 x 0.46 | one-off | 19,074 | 1 | centre at floor level |
| ORRA-2310_PushedChair_ApronOnBack | primary | 0.58 x 0.51 x 0.78 | one-off | 19,568 | 4 | centre on the floor; the front looks to -Y (Unreal: +Y) |
| ORRA-2311_SatInCushion_TwoHollows | primary | 1.45 x 0.5 x 0.29 | one-off | 23,260 | 1 | centre of the underside, on the seat of a bench; the back is on +Y (Unreal: -Y) |
| ORRA-2312_StepShelf_DailyBooks | primary | 1.14 x 0.32 x 1.63 | one-off | 19,301 | 3 | wall plane at floor level, middle of the unit; it faces -Y (Unreal: +Y) |
| ORRA-2313_DressingScreen_ClothesOver | primary | 1.4 x 0.31 x 1.67 | one-off | 31,720 | 3 | floor level in the middle of the screen |
| ORRA-2314_HalfDrawnCurtain_BentRod | primary | 1.39 x 0.12 x 1.52 | one-off | 16,712 | 0 | wall plane at the height of the rod, middle of the window; the cloth hangs 1.47 m below it |
| ORRA-2315_HookedDoorCloth_PaintedEdge | primary | 1.36 x 0.12 x 2.32 | one-off | 40,422 | 0 | wall plane at floor level, middle of the doorway |
| ORRA-2316_WornRug_CurledCorner | primary | 2.03 x 1.21 x 0.14 | one-off | 17,158 | 0 | centre on the floor; the short ends with fringes are on the X axis |
| ORRA-2317_JugVase_FallenPetals | primary | 0.41 x 0.4 x 0.46 | one-off | 5,796 | 1 | on the table top, under the middle of the jug |
| ORRA-2318_LedgePictures_PostcardsTucked | primary | 0.92 x 0.11 x 0.41 | one-off | 3,128 | 1 | wall plane at the upper side of the ledge, which faces -Y (Unreal: +Y); hang it at 1.35 m |
| ORRA-2319_LoadedHooks_CoatsAndUmbrella | primary | 1.7 x 0.24 x 1.08 | one-off | 26,800 | 1 | wall plane at the middle of the board, which faces -Y (Unreal: +Y); hang it at 1.65 m |
| ORRA-2320_FullHamper_LidLeaning | primary | 0.96 x 0.61 x 0.72 | one-off | 80,512 | 1 | centre of the basket at floor level; the lid leans on its +X side |
| ORRA-2801_SplicedBed_RopeLaced | primary | 2.04 x 0.96 x 0.99 | one-off | 18,790 | 3 | centre at floor level; the head end is on -X, the open side on -Y (Unreal: +Y) |
| ORRA-2801_SplicedBed_Bedding | companion | 1.89 x 0.91 x 0.31 | one-off | 56,248 | 1 | on the ropes of the bed, in the middle |
| ORRA-2802_FourBoardBed_IronCorners | primary | 2.1 x 1.5 x 0.88 | one-off | 12,700 | 3 | centre at floor level; the head end is on -X |
| ORRA-2802_FourBoardBed_Bedding | companion | 2 x 1.53 x 0.33 | one-off | 72,388 | 1 | on the slats of the bed, in the middle |
| ORRA-2803_PatchedMat_CordBound | primary | 1.59 x 0.83 x 0.2 | one-off | 29,620 | 1 | floor level, near the middle; the rolled end is on +X |
| ORRA-2804_DarnedBlankets_PatchedFold | primary | 0.81 x 0.58 x 0.33 | one-off | 24,232 | 1 | centre of the underside; it lies on a bed, a shelf or the floor |
| ORRA-2805_TickingPillow_SquarePatch | primary | 0.64 x 0.5 x 0.18 | one-off | 12,736 | 1 | centre of the underside; it lies on a bed, a shelf or the floor |
| ORRA-2806_PlankWardrobe_OddDoor | primary | 1.18 x 0.56 x 1.86 | one-off | 22,736 | 5 | floor level in the middle; it faces -Y (Unreal: +Y) |
| ORRA-2806_PlankWardrobe_Door | companion | 0.48 x 0.09 x 1.53 | one-off | 2,000 | 1 | foot of the hinge line, front face; the door hangs on its right side and runs along -X |
| ORRA-2807_RopePullChest_NewDrawer | primary | 1 x 0.65 x 1.06 | one-off | 13,424 | 1 | floor level in the middle; it faces -Y (Unreal: +Y) |
| ORRA-2808_SplintedTable_KeyedTop | primary | 0.85 x 0.49 x 0.74 | one-off | 5,284 | 5 | floor level in the middle; the splinted leg is at +X, -Y (Unreal: +X, +Y) |
| ORRA-2809_RewovenStool_TwoCords | primary | 0.46 x 0.43 x 0.47 | one-off | 61,378 | 1 | floor level in the middle |
| ORRA-2810_BracketedChair_NewBackLeg | primary | 0.46 x 0.54 x 0.92 | one-off | 6,206 | 2 | floor level under the middle of the seat; it faces -Y (Unreal: +Y) |
| ORRA-2811_PiecedCushion_LeatherEnds | primary | 1.24 x 0.6 x 0.11 | one-off | 24,410 | 1 | centre of the underside, on the seat of a bench; the ties are on +Y (Unreal: -Y) |
| ORRA-2812_ProppedShelf_SisteredBoards | primary | 1.11 x 0.29 x 1.75 | one-off | 46,636 | 8 | wall plane at floor level, middle of the unit; it faces -Y (Unreal: +Y) |
| ORRA-2813_PatchedScreen_SailclothLeaf | primary | 1.42 x 0.28 x 1.62 | one-off | 19,280 | 3 | floor level in the middle of the screen |
| ORRA-2814_LetDownCurtain_BranchPole | primary | 1.56 x 0.13 x 1.63 | one-off | 28,188 | 0 | wall plane at the height of the branch, middle of the window; the cloth hangs 1.58 m below it |
| ORRA-2815_SailclothDoor_Rehung | primary | 1.26 x 0.1 x 2.31 | one-off | 44,656 | 1 | wall plane at floor level, middle of the doorway |
| ORRA-2816_PatchedRug_NewBinding | primary | 1.93 x 1.29 x 0.02 | one-off | 46,672 | 0 | centre on the floor |
| ORRA-2817_RivetedVase_SeedHeads | primary | 0.23 x 0.23 x 0.63 | one-off | 6,425 | 1 | foot of the vase, on a shelf or table |
| ORRA-2818_OldView_MendedFrame | primary | 0.74 x 0.05 x 0.73 | one-off | 1,196 | 0 | wall plane, middle of the picture; hang it with its middle at about 1.55 m |
| ORRA-2819_OldPegBoard_MixedHooks | primary | 1.16 x 0.12 x 0.63 | one-off | 9,686 | 0 | wall plane at the middle of the board, which faces -Y (Unreal: +Y); hang it at 1.6 m |
| ORRA-2820_CanePatchedHamper_LeatherHinge | primary | 0.72 x 0.47 x 0.61 | one-off | 82,900 | 1 | floor level under the middle; the hinges are on +Y (Unreal: -Y) |

### Notes per asset

* **ORRA-1801_BoxBed_SageCurtain**: Bed in a cupboard of its own for a sheltered room, 2.12 x 1.00 m, 2.12 m high: boarded all round, a rounded opening 1.60 m wide, printed curtains tied back on a brass rod, a shelf for a candle at the head end (-X). The curtains are part of the mesh.
* **ORRA-1801_BoxBed_Bedding**: Mattress, washed linen and a thick quilted sage eiderdown with pillow and roll, 1.92 x 0.85 m, for the box bed.
* **ORRA-1802_PaddedBed_RoundHead**: Double bed with a rounded headboard padded in sage linen and buttoned in diamonds, soft rounded rails and turned feet, 2.10 x 1.56 m, headboard 1.20 m high. The bedding is a separate mesh.
* **ORRA-1802_PaddedBed_Bedding**: Mattress, washed linen, a thick ochre quilt with large puffs, two pillows, two cushions and a knitted throw at the foot, 2.0 x 1.55 m, for the padded bed.
* **ORRA-1803_FoldedMat_PillowTied**: Guest mat, 1.9 m long and 8 cm thick when open, quilted linen folded in three, with a printed pillow on top and a cloth band with a bow. One mesh, it does not unfold.
* **ORRA-1804_QuiltStand_ThreeThrows**: Wooden stand with shaped ends for the blankets of a room: a thick knitted throw, a check blanket and a quilted one over three rails. 0.90 x 0.39 m, 0.99 m high; about 11 cm stay free under the lowest hem.
* **ORRA-1805_PillowPair_Frilled**: Large washed-linen pillow, 0.70 x 0.46 m, with a small printed one on top, both with a gathered frill. One mesh.
* **ORRA-1806_CurtainWardrobe_ArchedTop**: Wardrobe without doors for a sheltered bedroom: rounded corner posts, an arched head with a carved leaf, printed curtains on a brass rod, the right one tied back in front of shelves with folded linen. 1.20 x 0.61 m, 2.10 m high, one drawer. Curtains and drawer are part of the mesh.
* **ORRA-1807_BowChest_LinenRunner**: Chest with a softly curved front, 1.04 x 0.57 m, 0.86 m high, with brass knobs, a linen runner and a small oval swing mirror. The third drawer stands open with folded linen. Set the mirror slot to a reflective material if the project has one.
* **ORRA-1808_RoundTable_ClothToFloor**: Small round table, 0.72 m across and 0.71 m high, under a sage cloth that reaches the floor and a square linen cloth with fringes. The table itself is there under the cloth. The top is free for a lamp or a bowl.
* **ORRA-1809_Hassock_PlaitedWool**: Soft woven seat of thick plaited wool wound round a stuffed core, 0.45 m across, 0.37 m high, with a leather handle. Takes the place of the wooden stool in a sheltered room.
* **ORRA-1810_PaddedChair_BalloonBack**: Dining chair with a rounded back, padded and buttoned in sage linen, 0.51 m wide, 0.95 m high, seat at 0.50 m. Fits tables of 0.75 m.
* **ORRA-1811_BayCushion_TwoBolsters**: Buttoned seat cushion for a bay window, 1.60 m wide in front, 1.10 m at the window, 0.50 m deep, with two bolsters along the slanting sides and three loose cushions. The loose cushions lean on a window sill or wall behind them.
* **ORRA-1812_CurtainedBookcase_LatticeDoors**: Bookcase in sage paint with an arched head, 1.02 x 0.36 m, 1.91 m high: three open shelves above, below them a cupboard whose doors are brass lattice with gathered printed cloth behind. The left door is part of the mesh, the right one is a separate mesh at 'door hinge'.
* **ORRA-1812_CurtainedBookcase_Door**: Right door of the bookcase, 0.44 x 0.62 m, brass lattice in a painted frame with gathered cloth behind.
* **ORRA-1813_ClothScreen_ArchedLeaves**: Three-leaf screen of bent wooden frames with gathered linen inside, 1.50 m wide as it stands, 1.72 m high in the middle, laced with leather. Light shines through the cloth if its material is set to two-sided foliage or subsurface. The leaves are one mesh in this position.
* **ORRA-1814_LayeredCurtain_ScallopedSwag**: Curtains in three layers for a sheltered room: light linen in front of the glass, heavy sage curtains tied back, a scalloped swag with fringe over a wooden pole. For a window up to 1.3 m wide, 1.96 m between the knobs, pole at 2.42 m, cloth to the floor. The cloth does not move; collision only at the pole.
* **ORRA-1815_QuiltedDoorCurtain_SwingArm**: Thick quilted curtain against draughts, 1.17 m wide, on an iron arm that swings away from the door together with the cloth. For doorways up to 1.12 x 2.24 m. To open it, turn the whole mesh about the point 'arm hinge'; its wall plate would turn with it, so keep the turn for a fade or hide the plate in a recess. No collision.
* **ORRA-1816_HalfMoonRug_DeepPile**: Half-round rug with a deep pile, 1.34 m wide with its fringe and 0.67 m deep, 2.4 cm thick, in oat, clay and sage. For a doorway, a bedside or a hearth. No collision.
* **ORRA-1817_PosyBowl_SoftFlowers**: Low glazed bowl, 0.20 m across, with a round bunch of garden flowers in cream, red and violet, 0.25 m high in all. Collision only for the bowl.
* **ORRA-1818_WovenView_LinenMount**: Small woven picture of a bay with a hill and a low sun, mounted on linen in a round wooden frame, 0.63 m across, on a cord with a bow. Designed for this set. No collision.
* **ORRA-1819_PegRail_PaddedHangers**: Peg rail with six turned pegs and a narrow shelf, 1.57 m wide: three hangers padded with cloth and tied with a bow, a knitted jacket, a linen bag, two cloth-covered boxes and a folded blanket. The clothes are part of the mesh.
* **ORRA-1820_LinedHamper_PaddedLid**: Round willow hamper with a striped linen lining tied with bows, filled with washing; the quilted lid stands open, held by leather hinges and two cloth bands. 0.55 m across, 0.52 m high, 1.05 m with the open lid.
* **ORRA-2301_SleptBed_BedsideRail**: Single bed with turned posts and spindles in slate-blue paint, 2.05 x 0.96 m, headboard 0.98 m high, as somebody left it: a check blanket over the foot rail, a cloth pocket with a book on the side rail, slippers on the floor. The bedding is a separate mesh.
* **ORRA-2301_SleptBed_Bedding**: Mattress, rumpled sheet, a quilted slate cover thrown back, a pillow with a dent and a crumpled nightshirt, 1.9 x 0.85 m, for the slept-in bed.
* **ORRA-2302_SharedBed_BenchAtFoot**: Double bed with a wide cap on the headboard for books, a lamp and a cup, and a bench at its foot with a folded blanket, a jumper and two pairs of boots under it. 2.50 x 1.59 m with the bench, headboard 1.06 m high. The bedding is a separate mesh; the bench is part of this one.
* **ORRA-2302_SharedBed_Bedding**: Bedding for two, 1.95 x 1.45 m: one side turned back, the other still smooth with a book left face down, two pillows with different dents.
* **ORRA-2303_MatOnFloor_SleptIn**: Guest mattress laid out on the floor and slept in: striped tick 1.90 x 0.80 m, 9 cm thick, crumpled sheet, a wool blanket thrown back that runs out on the floor, a dented pillow, a tray with a candle and a cup, a book. Collision only for the mattress, 10 cm high, so the player can step on it.
* **ORRA-2304_BlanketPile_Rumpled**: Blankets as they are left after a cold night: two folded in haste, a check one thrown on top, a knitted one slipping off. 0.85 x 0.65 m, about 0.35 m high. For a bed, a bench or a chest.
* **ORRA-2305_DentedPillow_SlippedCase**: Pillow with a striped tick that has half slipped out of its linen case, with the hollow of a head in the middle and three buttons on the open end, a handkerchief beside it. 0.72 x 0.50 m. One mesh.
* **ORRA-2306_OpenWardrobe_ClothesHung**: Oak wardrobe standing open in the morning: seven garments and an empty hanger, boots and a hat box inside, the drawer pulled out a little, a suitcase on top, two scarves on the inside of the left door. 1.09 x 0.59 m, 1.96 m high without the suitcase; the open left door reaches 0.47 m into the room. The right door is a separate mesh.
* **ORRA-2306_OpenWardrobe_Door**: Right door of the wardrobe, 0.47 x 1.50 m, two panels, brass knob, a tie rail inside. Hinge on the point 'right door hinge'.
* **ORRA-2307_UsedChest_ThreeAjar**: Painted chest with five drawers, three of them not quite shut and clothes hanging out, 0.95 x 0.49 m, 1.00 m high. On its top a bowl with small things, a hand mirror, a brush and a jug. The drawers are part of the mesh.
* **ORRA-2308_NightTable_LampAndBook**: Bedside table at night: a burning brass oil lamp, an open book with spectacles on it, a glass of water, a pocket watch, books and a folded jumper on the shelf below, the drawer a hand's width open. 0.44 x 0.37 m, top at 0.62 m. The lamp has no light source of its own: set a small warm point light at 0.84 m. Glass and flame are separate material slots.
* **ORRA-2309_SaggedStool_PolishedRungs**: Low rush stool in everyday use: the seat has sagged 3 cm, the rungs are rubbed flat and pale where feet rest, a few strands hang down below. 0.44 x 0.37 m, seat at 0.42 m.
* **ORRA-2310_PushedChair_ApronOnBack**: Low-backed kitchen armchair with a turned bow, a flat check cushion with two hollows and an apron thrown over the back. 0.58 x 0.52 m, 0.77 m high, seat at 0.47 m. Turn it 20 to 40 degrees away from the table to show that somebody has just got up.
* **ORRA-2311_SatInCushion_TwoHollows**: Bench cushion that two people sit on every day: two hollows, an old check cushion pushed into the corner, a piece of knitting with its ball of wool. 1.36 x 0.50 m, 13 cm thick. One mesh.
* **ORRA-2312_StepShelf_DailyBooks**: Bookshelf that goes down in steps, for a wall under a slope or beside a stair: 1.07 x 0.30 m, 1.43 m at its high end. Books standing, leaning and in piles, one left open, spectacles, a cup, a plant and folded linen.
* **ORRA-2313_DressingScreen_ClothesOver**: Three-leaf screen with louvres above and panels below in dark green paint, 1.45 m wide as it stands, 1.66 m high, with the clothes of the day thrown over it: a dress, a shirt, a scarf, a jumper and a belt. The leaves and the clothes are one mesh in this position.
* **ORRA-2314_HalfDrawnCurtain_BentRod**: Striped curtain pushed to one side of a window: thin iron rod, bent down in the middle, eleven or so brass rings of which two have lost their hooks, so the cloth hangs through there. Rod 1.36 m, cloth 1.45 m long. Set the pivot at the head of a window of up to 1.2 m. No collision.
* **ORRA-2315_HookedDoorCloth_PaintedEdge**: Linen cloth in a doorway of up to 1.12 x 2.24 m, its lower corner carried across to a hook on the left, which leaves the right part of the doorway open. A border of slate-blue waves is sewn on above the hem. The cloth does not move; no collision.
* **ORRA-2316_WornRug_CurledCorner**: Rug of 1.90 x 1.20 m that is walked on every day: pile worn thin along the path, a ruck across it, one corner curled up 13 cm, gaps in the fringes. One texture shows the whole rug; do not tile it. No collision.
* **ORRA-2317_JugVase_FallenPetals**: Cream jug with garden flowers a few days old: a third of them hang their heads, petals lie on the small cloth and on the table. 0.45 m high. Collision only for the jug.
* **ORRA-2318_LedgePictures_PostcardsTucked**: Narrow shelf with four pictures that lean against the wall, three postcards, two of them tucked into a frame, a shell and a small vase. 0.92 x 0.11 m. The pictures were painted for this project.
* **ORRA-2319_LoadedHooks_CoatsAndUmbrella**: Hook board of a family that has just come in: two coats, a child's jacket, a scarf, a cap, a rolled umbrella and a striped bag on six iron hooks. Board 1.52 m wide, clothes down to 1.0 m below it. One mesh.
* **ORRA-2320_FullHamper_LidLeaning**: Oval willow basket on washing day: heaped higher than its rim, a shirt, a towel and a stocking hanging out, a piece dropped on the floor, the lid leaning beside it. 0.57 x 0.40 m, 0.56 m high, about 0.70 m with the washing. The hull is round and covers the basket only.
* **ORRA-2801_SplicedBed_RopeLaced**: Old single bed laced with rope instead of slats, 2.04 x 0.94 m. One foot has been cut off and replaced with new wood behind two bolted iron plates, the cracked side rail is splinted, one head board and one of the ropes are newer. The bedding is a separate mesh.
* **ORRA-2801_SplicedBed_Bedding**: Bedding for ORRA-2801_SplicedBed_RopeLaced: straw tick of sacking, sheet, striped pillow, a slate blanket with three patches and two darned holes. 1.89 x 0.86 m, laid between the side rails.
* **ORRA-2802_FourBoardBed_IronCorners**: Double bed nailed together from wide boards, its corners held by eight flat irons. One side board and three slats are new, one slat is doubled. 2.09 x 1.49 m, head 0.88 m high. The bedding is a separate mesh.
* **ORRA-2802_FourBoardBed_Bedding**: Bedding for ORRA-2802_FourBoardBed_IronCorners: mattress, sheet, two old pillows and a patchwork quilt on which four worn squares have been covered with other cloth. 1.99 x 1.46 m.
* **ORRA-2803_PatchedMat_CordBound**: Straw sleeping mat, half unrolled: 1.58 m lie flat, the rest is still rolled up. Three patches, one length of new edge cloth, the end bound with cord. 0.80 m wide. The hull covers the roll only, so people can step on the mat.
* **ORRA-2804_DarnedBlankets_PatchedFold**: Three folded blankets with the mending still on top: two patches, three darned holes, a wooden darning egg, yarn with its needle. 0.80 x 0.54 m, 0.27 m high without the egg. For a chest, a bench or a bed.
* **ORRA-2805_TickingPillow_SquarePatch**: Striped ticking pillow with a square check patch, a slate one and a darn; the burst seam is sewn up with clay-coloured thread. 0.65 x 0.51 m, 0.18 m thick. One mesh, can lie either way round.
* **ORRA-2806_PlankWardrobe_OddDoor**: Plank wardrobe, 1.18 x 0.55 m, 1.86 m high. One foot, one rail and one top board are new; the left door still has its slate-blue paint and is shut. The right door is a separate mesh. Inside: a work coat, boots, a folded blanket, a sack.
* **ORRA-2806_PlankWardrobe_Door**: Right door for ORRA-2806_PlankWardrobe_OddDoor, at the connection odd_door: a sage-green panelled door from another cupboard, too short by 6 cm, so a strip of new wood has been added on top. It opens outwards with a positive angle about Z in Blender (negative yaw in Unreal), up to 100 degrees.
* **ORRA-2807_RopePullChest_NewDrawer**: Chest of four plank drawers with rope loops for handles, 1.00 x 0.51 m, 0.88 m high. One drawer front and one foot are new wood, the joint of the top is held by three butterfly keys, the right corner by irons, a wedge keeps it from rocking. The top drawer is open 13 cm with linen in it. One mesh.
* **ORRA-2808_SplintedTable_KeyedTop**: Side table that has been mended several times: a cracked leg splinted with two laths and cord, butterfly keys across the open joints of the top, one corner iron, one new stretcher. 0.84 x 0.48 m, 0.735 m high. The top is empty.
* **ORRA-2809_RewovenStool_TwoCords**: Old turned stool whose seat has been woven anew with natural and dyed cord, over and under in blocks of four; one rung is new, one leg bound with cord. 0.46 x 0.43 m, seat 0.45 m high.
* **ORRA-2810_BracketedChair_NewBackLeg**: Kitchen chair with a ladder back. The right back leg is new, still pale, and held by a flat iron bracket; the seat boards are keyed together, the other back post is bound with cord. 0.46 x 0.55 m, seat 0.445 m, back 0.92 m high.
* **ORRA-2811_PiecedCushion_LeatherEnds**: Bench cushion sewn together from what was left: old leather at both ends, slate linen and quilted clay cloth between, the seams piped and sewn over, one patch, one darn. 1.24 x 0.46 m, 0.11 m thick. One mesh.
* **ORRA-2812_ProppedShelf_SisteredBoards**: Old plank shelf, 1.10 x 0.28 m, 1.75 m high, kept standing with new wood: a second board bolted beside the cracked upright, a post under the shelf that has bent, a lath under another, one new shelf, two laths across the back. Crocks, baskets, cloth and a few books are part of the mesh.
* **ORRA-2813_PatchedScreen_SailclothLeaf**: Three-leaf screen, 1.62 m high, 1.42 m wide as it stands: two leaves still have their painted marsh, one with a patch over a tear; the third has a new frame with a piece of old sail laced into it. Leather hinges in place of the iron ones. The leaves are one mesh in this position.
* **ORRA-2814_LetDownCurtain_BranchPole**: Curtain that has been made longer twice: the old hem let down (paler cloth, the old line of stitches still shows), then a strip of check cloth added. It hangs by cloth loops from a peeled branch on two forked pieces of wood. Branch 1.56 m, cloth 1.24 m wide. No collision.
* **ORRA-2815_SailclothDoor_Rehung**: Door curtain of old tanned sailcloth for a doorway of up to 1.12 x 2.24 m: three lengths sewn together, five patches, two of the corners reinforced with leather, two cord loops newer than the others, the foot clamped between two laths. It hangs closed and has a hull; leave the hull out where people should walk through.
* **ORRA-2816_PatchedRug_NewBinding**: Old rug with tide lines, 1.93 x 1.29 m, whose fringes were cut off and whose edges have been bound anew with three kinds of cloth and a length of leather. Three patches, two darns. One texture shows the whole rug; do not tile it. No collision.
* **ORRA-2817_RivetedVase_SeedHeads**: Slate-blue glazed vase, 0.29 m high, that has been broken: two cracks held by seven brass rivets, wire round the neck, a chip out of the rim. Dry poppy heads and grass, 0.6 m in all. It holds no water any more. Collision only for the vase.
* **ORRA-2818_OldView_MendedFrame**: Old oil picture of a mill beside a causeway, the varnish brown and cracked, in a heavy moulded frame. The top side of the frame is a plain new strip, held by brass corner plates. 0.74 x 0.58 m, hung on a wire from one nail. The picture was painted for this project. No collision.
* **ORRA-2819_OldPegBoard_MixedHooks**: Weathered board with a new end strapped on, and five hooks of five kinds: a turned peg, a wrought hook, a forked twig held with wire, the spout of an old tap, a small cleat. An apron, a key on a red cord, a coil of cord. 1.16 m wide. No collision.
* **ORRA-2820_CanePatchedHamper_LeatherHinge**: Willow hamper with a lid whose broken front has been woven anew with thinner, paler cane. Leather hinges, one handle replaced by rope, a cord with a toggle. 0.60 x 0.41 m, 0.58 m high, closed. One mesh.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CandleWax | 0.25 | 256 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_DyedClothAtlas | 1.0 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_GlazedCeramic_LeafGreen | 0.5 | 1024 px | 0.8 x 1.02 x 0.58, everywhere |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GlazedCream_SlateBlue | 0.5 | 1024 px | 0.3 x 0.43 x 0.56, everywhere |
| M_BM_KitchenTimber | 1.0 | 1024 px |  |
| M_BM_KitchenTimber_Scrubbed | 1.0 | 1024 px | 1.42 x 1.46 x 1.44, everywhere |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeatherTan | 0.5 | 1024 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_LinenOat | 1.0 | 1024 px |  |
| M_BM_LinenOat_Clay | 1.0 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_LinenOat_Ochre | 1.0 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenOat_Sage | 1.0 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_LinenOat_Slate | 1.0 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_LinenOat_Washed | 1.0 | 1024 px | 1.1 x 1.14 x 1.18, everywhere |
| M_BM_LinenQuilted | 0.36 | 1024 px |  |
| M_BM_LinenQuilted_Clay | 0.36 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_LinenQuilted_Ochre | 0.36 | 1024 px | 0.9 x 0.62 x 0.3, everywhere |
| M_BM_LinenQuilted_Sage | 0.36 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_LinenQuilted_Slate | 0.36 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_LinenSprig | 0.6 | 1024 px |  |
| M_BM_MirrorSilvered | 1.0 | 512 px |  |
| M_BM_NoticePaper | 0.6 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintSageGreen | 1.0 | 1024 px |  |
| M_BM_PaintSlateBlue | 1.0 | 1024 px |  |
| M_BM_PaintedCoast | 0.6 | 1024 px |  |
| M_BM_PaintedOld | 0.62 | 1024 px |  |
| M_BM_PaintedScreen | 1.8 | 2048 px |  |
| M_BM_PaintedSmall | 0.6 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_PineRaw | 1.0 | 1024 px |  |
| M_BM_QuiltPatch | 0.9 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RopeFibre_DyedBlue | 0.125 | 512 px | 0.3 x 0.46 x 0.62, everywhere |
| M_BM_RopeFibre_DyedOchre | 0.125 | 512 px | 1.3 x 0.82 x 0.3, everywhere |
| M_BM_RopeFibre_DyedRed | 0.125 | 512 px | 1.05 x 0.3 x 0.22, everywhere |
| M_BM_RugPile | 0.5 | 1024 px |  |
| M_BM_RugPile_Clay | 0.5 | 1024 px | 0.66 x 0.34 x 0.25, everywhere |
| M_BM_RugPile_Sage | 0.5 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_RugTideLines | 1.65 | 2048 px |  |
| M_BM_RugWalked | 1.5 | 2048 px |  |
| M_BM_RushCord | 0.25 | 512 px |  |
| M_BM_SackJute | 0.4 | 1024 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_SailTanned | 1.0 | 1024 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_SteelWorn | 0.25 | 512 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_StrawPacked | 0.5 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberVarnished | 1.0 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_Replaced | 2.0 | 2048 px | 1.62 x 1.34 x 0.98, everywhere |
| M_BM_TimberWeathered_Silver | 2.0 | 2048 px | 1.55 x 1.62 x 1.72, everywhere |
| M_BM_WaterFilm | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WaxedCanvas | 1.0 | 1024 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WoolBlanket | 1.0 | 1024 px |  |
| M_BM_WoolCheck | 1.0 | 1024 px |  |
| M_BM_WoolKnit | 0.24 | 1024 px |  |
| M_BM_WoolKnit_Sage | 0.24 | 1024 px | 0.49 x 0.6 x 0.63, everywhere |
| M_BM_WoolKnit_Slate | 0.24 | 1024 px | 0.34 x 0.47 x 0.56, everywhere |
| M_BM_WovenView | 0.44 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 42 passed clean, 27 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-1801_BoxBed_SageCurtain: texel_density: M_BM_RopeFibre: 3.18x the density its 0.125 m tile implies
* ORRA-1801_BoxBed_Bedding: uv_area: 288 of 27436 triangles (1.05%) have no UV area
* ORRA-1802_PaddedBed_Bedding: uv_area: 976 of 59900 triangles (1.63%) have no UV area
* ORRA-1806_CurtainWardrobe_ArchedTop: texel_density: M_BM_RopeFibre: 2.99x the density its 0.125 m tile implies
* ORRA-1807_BowChest_LinenRunner: texel_density: M_BM_MirrorSilvered: 4.54x the density its 1.0 m tile implies
* ORRA-1812_CurtainedBookcase_LatticeDoors: texel_density: M_BM_BarkFissured: 2.71x the density its 1.0 m tile implies
* ORRA-1814_LayeredCurtain_ScallopedSwag: pivot: origin is 0.024 m outside the bounds
* ORRA-1814_LayeredCurtain_ScallopedSwag: texel_density: M_BM_RopeFibre: 2.92x the density its 0.125 m tile implies
* ORRA-1815_QuiltedDoorCurtain_SwingArm: pivot: origin is 0.012 m outside the bounds
* ORRA-1817_PosyBowl_SoftFlowers: uv_area: 110 of 5734 triangles (1.92%) have no UV area
* ORRA-1818_WovenView_LinenMount: uv_area: 272 of 8572 triangles (3.17%) have no UV area
* ORRA-1818_WovenView_LinenMount: texel_density: M_BM_LinenOat: 2.16x the density its 1.0 m tile implies
* ORRA-2306_OpenWardrobe_Door: uv_area: 6 of 1148 triangles (0.52%) have no UV area
* ORRA-2307_UsedChest_ThreeAjar: texel_density: M_BM_MirrorSilvered: 8.82x the density its 1.0 m tile implies
* ORRA-2312_StepShelf_DailyBooks: texel_density: M_BM_BarkFissured: 2.5x the density its 1.0 m tile implies
* ORRA-2315_HookedDoorCloth_PaintedEdge: pivot: origin is 0.029 m outside the bounds
* ORRA-2315_HookedDoorCloth_PaintedEdge: texel_density: M_BM_RopeFibre: 3.63x the density its 0.125 m tile implies
* ORRA-2317_JugVase_FallenPetals: uv_area: 30 of 5796 triangles (0.52%) have no UV area
* ORRA-2318_LedgePictures_PostcardsTucked: uv_area: 80 of 3128 triangles (2.56%) have no UV area
* ORRA-2801_SplicedBed_RopeLaced: texel_density: M_BM_RopeFibre: 3.08x the density its 0.125 m tile implies
* ORRA-2803_PatchedMat_CordBound: texel_density: M_BM_RopeFibre: 3.28x the density its 0.125 m tile implies
* ORRA-2807_RopePullChest_NewDrawer: texel_density: M_BM_RopeFibre: 3.05x the density its 0.125 m tile implies
* ORRA-2808_SplintedTable_KeyedTop: texel_density: M_BM_RopeFibre: 4.52x the density its 0.125 m tile implies
* ORRA-2809_RewovenStool_TwoCords: texel_density: M_BM_RopeFibre: 3.85x the density its 0.125 m tile implies
* ORRA-2810_BracketedChair_NewBackLeg: texel_density: M_BM_RopeFibre: 4.52x the density its 0.125 m tile implies
* ORRA-2813_PatchedScreen_SailclothLeaf: texel_density: M_BM_RopeFibre: 3.21x the density its 0.125 m tile implies
* ORRA-2813_PatchedScreen_SailclothLeaf: normals: 0 zero-length/non-finite, 1.53% of corners oppose their face
* ORRA-2815_SailclothDoor_Rehung: pivot: origin is 0.038 m outside the bounds
* ORRA-2815_SailclothDoor_Rehung: texel_density: M_BM_RopeFibre: 2.72x the density its 0.125 m tile implies
* ORRA-2818_OldView_MendedFrame: uv_area: 8 of 1196 triangles (0.67%) have no UV area
* ORRA-2819_OldPegBoard_MixedHooks: texel_density: M_BM_RopeFibre: 3.48x the density its 0.125 m tile implies
* ORRA-2820_CanePatchedHamper_LeatherHinge: texel_density: M_BM_RopeFibre: 2.48x the density its 0.125 m tile implies

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* **Mirror** slots (`M_BM_MirrorSilvered`, on ORRA-1807 and ORRA-2307): a plain grey metal here; use a reflective material or a planar capture if the project has one.
* **Glass** slots (`M_BM_LampGlass`, `M_BM_PaneGlass`) have no texture and need a translucent material. Nanite does not render translucent sections: switch it off for these meshes or split the glass off.
* **Glow:** `M_BM_LampGlow` (lamp and candle flames) is emissive. Only `2308` burns; it has no light source of its own.
* **Thin cloth** (`1813`, `1814`, `2315`): a Two Sided Foliage or Subsurface material lets the window light through. As delivered the cloth is opaque.
* **Leaves and flowers** use the shared atlas `M_BM_FoliageAtlas`: Opaque, Two Sided Foliage (the leaves are real shapes, the atlas has no alpha channel, so no opacity mask is needed).
* Slots ending in `_Sage`, `_Slate`, `_Ochre`, `_Clay`, `_Washed`, `_Replaced` and similar are tints of one texture set each; a material instance with another colour is enough.
* **Whole pictures:** the rugs `2316` and `2816`, the woven picture `1818` and the painted screens and pictures use a texture once over the whole piece. Do not tile them.

## Pictures
`previews/<name>.png` shows each piece from its better side, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m; very small pieces are shown without them. The `_assembly_*.png`
pictures join the finished meshes; plain walls, floors, windows and built-in benches are stand-ins and not part of the delivery.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures.

## Tests
* **Files:** every FBX was imported again into an empty Blender scene: 69 files, no failure; 27 files carry a notice (texture finer or coarser than the nominal tile on a small part (19), uv area (8), pivot outside the body, on purpose (4), normals (1)). Results per piece are in `validation/`.
* **Direction of the faces:** 69 of 69 (`validation/orientation_report.json`).

## Known weak points
* Nothing here has been seen in Unreal.
* **Cloth does not move.** Curtains, blankets and clothes are fixed shapes without wind or cloth simulation. Curtains and wall pictures have no collision; `2815` hangs closed and has a hull.
* **Clothes, books and small things on the V5 pieces are part of the mesh.** Used twice in one street, the same coat hangs in both houses: use each V5 piece once per place.
* **Heavy pieces:** no mesh has more than 90,000 triangles; the heaviest are ORRA-2820 (82,900), ORRA-2320 (80,512) and ORRA-2302 (74,292). Woven baskets, knitted cloth and fringes make them heavy; they count on Nanite.
* The rug patterns, pictures and carvings were drawn for this project: waves, leaves, boats and hills. They stand for no group or belief in the story. If the project has its own signs, tell us and they change.
