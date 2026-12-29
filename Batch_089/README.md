# Batch_089 - The kitchen above the roofs

Pieces for the kitchen concept picture: a room of old ochre plaster and dark posts, tall folding glass doors on an iron balcony, a cast stove with its fire, shelves full of glazed ware and trailing plants, a plank table with bread and netting, a window seat, and two slate-roofed houses to look down on. **43 meshes.**

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. Yaw is given for Blender; **in Unreal it has the opposite sign**, and +Y points the other way.

## 1. The room
Same grid as the construction kit: 2 m raster, rooms 2.95 m high. In the frame of the door wall the room lies at +Y and the balcony at -Y.

| Piece | Place at | Use |
|---|---|---|
| `0228_KitchenDoorWall_DarkPosts4m` | 0, 0, 0 | outer wall, 0.30 m thick, opening 1.84 x 2.45 m from x = 1.08 to 2.92, dark posts and lintel inside, stone surround outside |
| `0225_KitchenWall_OchreLimewash2m`, `_1m` | on the grid line | room walls, 0.22 m thick, skirting on both sides |
| `0221_KitchenFloor_DarkBoards2m` | 2 m raster, z = 0 | floor; put a second layer at z = 3.14 as the ceiling |
| `0543_FoldingDoor_Frame` | (2, 0, 0) | frame with an oak threshold 0.10 m high |
| `0543_FoldingDoor_GlazedLeaf` | `leaf left`, `leaf right`, then `next leaf` | four leaves, two hinged together on each side |

## 2. Balcony
All pieces share one origin: middle of the opening on the outer wall face, floor of the room at z = 0. Put them at (2, 0, 0) in the frame of the door wall.

| Piece | Use |
|---|---|
| `0536_KitchenBalcony_WornBoards` | deck 2.60 x 0.92 m on two iron brackets, 0.10 m above the floor of the room |
| `0536_KitchenBalcony_Railing` | black iron railing on three sides, 0.98 m above the deck |
| `0091_BalconyNets_SkeinsAndBag` | three skeins, a hanging net and a float on the rail |
| `0862_LobsterPot_TwoStorey`, `0274_TallLavenderPot_InFlower` | stand on the deck, z = 0.10 |

## 3. Stove, cupboard, shelves
Origin on the wall face, front towards -Y.

| Piece | Use |
|---|---|
| `0281_KitchenStove_ArchedFireDoor` | cast stove with burning logs behind an arched glass door; the copper flue ends at 2.93 m |
| `0284_KitchenCupboard_SeaGreenStoneTop` | cupboard 1.25 m wide, stone top at 0.92 m, closed |
| `0298_KitchenShelf_DarkBoard1m3`, `_DarkBoard0m75` | shelves; z = 0 is the top of the board |

## 4. Ware and plants
Origin under the piece: they stand on tables and shelves without an offset.

`0298_KitchenCrock_RustSpeckled`, `0317_KitchenJug_InkBlue`, `0298_PreserveJar_GoldenFruit`, `0298_SmallPot_BrownGlazeLid`, `0290_CopperPot_LidTwoEars`, `0292_MortarPestle_DarkStone`, `0317_Mug_BlueBreakingOverCream`, `0317_LavenderJar_DarkRuns`, `0274_RosemaryPot_Kitchen`; bowls with blue lines: `0293_BlueLineBowls_StackOfTwo`, `0293_BlueLineBowl_Small`, `0293_FruitBowl_GoldenFruit`.

`0273_HeartLeaf_BigTrailingPot` and `_SmallTrailingPot` stand at the front edge of a shelf and hang down; `_HangingShoots` hangs from the edge of a lintel.

## 5. Table, chair, window seat, curtain
| Piece | Use |
|---|---|
| `0299_KitchenTable_ThickPlanks` | 1.60 x 0.98 m, top at 0.765 m |
| `0288_BreadBoard_TornFarmLoaf`, `0091_NettingShuttle_BoatShaped`, `0091_NetHeap_ThrownOnTable` | things on the table |
| `0310_KitchenChair_BroadRail`, `0310_ChairCoat_TealAndRust` | chair, and the coat and scarf over its back: **same place, same yaw**. On another chair the coat does not fit |
| `0311_WindowSeat_GreenBoards`, `0301_SeatMattress_Ticking` | seat 2.42 m long and its mattress: same place, same yaw |
| `0305_Pillow_TickingLeaning`, `0305_Pillow_DeepRedWool` | lean on a wall behind the seat |
| `0314_BlownCurtain_LooseLinen` | curtain on a rail, lifted into the room by the wind |

The drapes of coat, scarf, net and curtain were computed once with Blender's cloth simulation (`kt_drape_sim.py`, result in `drapes.npz`). In the game they are still meshes.

## 6. Harbour houses
`1008_HarbourHouse_LongSlateRoof` and `1008_HarbourHouse_TwoSlateGables`: closed shells, **not enterable**, made to be looked down on, with slates laid one by one and rows of clay pots on the chimneys.

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-1008_HarbourHouse_LongSlateRoof | companion | 14.49 x 8.69 x 9.92 | one-off | 82,723 | 22 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-1008_HarbourHouse_TwoSlateGables | companion | 11.95 x 9.27 x 12.86 | one-off | 91,314 | 24 | front-left corner of the footprint, front face y = 0 (faces -Y), z = 0 = finished ground floor; street grade is below, see notes |
| ORRA-0225_KitchenWall_OchreLimewash2m | companion | 2 x 0.27 x 2.95 | 2 x 0 x 0 | 5,420 | 1 | grid point, middle of the wall's thickness, floor level |
| ORRA-0225_KitchenWall_OchreLimewash1m | companion | 1 x 0.27 x 2.95 | 1 x 0 x 0 | 3,356 | 1 | grid point, middle of the wall's thickness, floor level |
| ORRA-0228_KitchenDoorWall_DarkPosts4m | companion | 4 x 0.55 x 2.95 | 4 x 0 x 0 | 25,292 | 7 | outer wall face on the grid line, left end as seen from outside, floor level; the room is at +Y (Unreal: -Y) |
| ORRA-0221_KitchenFloor_DarkBoards2m | companion | 2.01 x 2 x 0.19 | 2 x 2 x 0 | 25,884 | 1 | corner of the panel, walking surface |
| ORRA-0543_FoldingDoor_Frame | companion | 1.84 x 0.36 x 2.45 | one-off | 7,032 | 4 | middle of the opening on the outer wall face, floor level; the room is at +Y (Unreal: -Y) |
| ORRA-0543_FoldingDoor_GlazedLeaf | companion | 0.45 x 0.13 x 2.28 | one-off | 6,372 | 1 | hinge edge at the foot of the leaf, middle of its thickness; the leaf runs along +X |
| ORRA-0536_KitchenBalcony_WornBoards | companion | 2.61 x 0.94 x 0.9 | one-off | 17,732 | 4 | middle of the opening on the outer wall face, level with the floor of the room (the deck lies 0.10 m higher); the balcony is at -Y (Unreal: +Y) |
| ORRA-0536_KitchenBalcony_Railing | companion | 2.59 x 0.92 x 0.98 | one-off | 20,664 | 3 | same as the balcony: middle of the opening on the outer wall face, floor level of the room |
| ORRA-0091_BalconyNets_SkeinsAndBag | companion | 1.24 x 0.24 x 0.92 | one-off | 49,888 | 2 | same as the balcony and its railing: middle of the opening on the outer wall face, floor level of the room |
| ORRA-0862_LobsterPot_TwoStorey | companion | 0.7 x 0.54 x 0.49 | one-off | 33,908 | 3 | centre of the base on the ground |
| ORRA-0281_KitchenStove_ArchedFireDoor | companion | 0.68 x 0.62 x 2.94 | one-off | 22,988 | 3 | on the floor at the wall face (y = 0), middle; the fire door looks to -Y (Unreal: +Y); the body stands 0.10 m off the wall |
| ORRA-0284_KitchenCupboard_SeaGreenStoneTop | companion | 1.25 x 0.53 x 0.92 | one-off | 24,728 | 2 | on the floor at the wall face (y = 0), middle; the front looks to -Y (Unreal: +Y) |
| ORRA-0298_KitchenShelf_DarkBoard1m3 | companion | 1.3 x 0.26 x 0.27 | one-off | 2,736 | 3 | on the wall face (y = 0), top of the board, middle of its length; the room is at -Y (Unreal: +Y) |
| ORRA-0298_KitchenShelf_DarkBoard0m75 | companion | 0.75 x 0.24 x 0.27 | one-off | 2,736 | 3 | on the wall face (y = 0), top of the board, middle of its length; the room is at -Y (Unreal: +Y) |
| ORRA-0298_KitchenCrock_RustSpeckled | companion | 0.19 x 0.19 x 0.29 | one-off | 3,488 | 2 | centre of the base, resting on a table or shelf |
| ORRA-0317_KitchenJug_InkBlue | companion | 0.21 x 0.17 x 0.26 | one-off | 2,644 | 3 | centre of the base, resting on a table or shelf; the lip points to +X, the handle to -X |
| ORRA-0298_PreserveJar_GoldenFruit | companion | 0.1 x 0.1 x 0.17 | one-off | 4,714 | 1 | centre of the base, resting on a table or shelf |
| ORRA-0293_BlueLineBowls_StackOfTwo | companion | 0.22 x 0.22 x 0.09 | one-off | 6,368 | 1 | centre of the base, resting on a table or shelf |
| ORRA-0293_BlueLineBowl_Small | companion | 0.13 x 0.13 x 0.05 | one-off | 3,184 | 1 | centre of the base, resting on a table or shelf |
| ORRA-0298_SmallPot_BrownGlazeLid | companion | 0.11 x 0.11 x 0.12 | one-off | 2,480 | 1 | centre of the base, resting on a table or shelf |
| ORRA-0290_CopperPot_LidTwoEars | companion | 0.25 x 0.18 x 0.15 | one-off | 3,296 | 1 | centre of the base, resting on a table or shelf |
| ORRA-0293_FruitBowl_GoldenFruit | companion | 0.25 x 0.25 x 0.18 | one-off | 8,728 | 2 | centre of the base, resting on a table or shelf |
| ORRA-0292_MortarPestle_DarkStone | companion | 0.14 x 0.14 x 0.18 | one-off | 1,536 | 2 | centre of the base, resting on a table or shelf |
| ORRA-0317_Mug_BlueBreakingOverCream | companion | 0.14 x 0.1 x 0.1 | one-off | 2,236 | 2 | centre of the base, resting on a table or shelf; the handle points to +X |
| ORRA-0317_LavenderJar_DarkRuns | companion | 0.3 x 0.31 x 0.54 | one-off | 11,164 | 1 | centre of the base, resting on a table or shelf |
| ORRA-0273_HeartLeaf_BigTrailingPot | companion | 0.78 x 0.66 x 1.28 | one-off | 22,832 | 1 | under the pot, 0.13 m behind the front edge of the shelf; the shoots fall down to 0.95 m below it at -Y (Unreal: +Y) |
| ORRA-0273_HeartLeaf_SmallTrailingPot | companion | 0.45 x 0.35 x 0.74 | one-off | 9,788 | 1 | under the pot, 0.09 m behind the front edge of the shelf; the shoots fall down to 0.5 m below it at -Y (Unreal: +Y) |
| ORRA-0273_HeartLeaf_HangingShoots | companion | 0.87 x 0.2 x 0.6 | one-off | 6,016 | 0 | on the lower front edge of a lintel or eave, middle; the shoots hang down in front of it at -Y (Unreal: +Y), the woody stem lies on top of the ledge |
| ORRA-0274_RosemaryPot_Kitchen | companion | 0.34 x 0.34 x 0.43 | one-off | 44,968 | 2 | centre of the base, resting on a table or shelf |
| ORRA-0274_TallLavenderPot_InFlower | companion | 0.62 x 0.61 x 0.89 | one-off | 18,646 | 2 | centre of the base on the ground |
| ORRA-0299_KitchenTable_ThickPlanks | companion | 1.6 x 0.98 x 0.77 | one-off | 21,496 | 6 | middle of the table on the floor |
| ORRA-0288_BreadBoard_TornFarmLoaf | companion | 0.52 x 0.35 x 0.14 | one-off | 11,548 | 2 | middle of the board, resting on a table, z = 0 is the table top |
| ORRA-0310_KitchenChair_BroadRail | companion | 0.43 x 0.56 x 0.91 | one-off | 10,740 | 2 | middle of the seat on the floor; the back is at +Y (Unreal: -Y) |
| ORRA-0310_ChairCoat_TealAndRust | companion | 0.44 x 0.29 x 0.76 | one-off | 24,062 | 2 | same as ORRA-0310_KitchenChair_BroadRail (middle of the seat on the floor): put both at one place with one yaw |
| ORRA-0091_NettingShuttle_BoatShaped | companion | 0.37 x 0.1 x 0.04 | one-off | 7,614 | 1 | middle of the shuttle, resting on a table, z = 0 is the table top |
| ORRA-0091_NetHeap_ThrownOnTable | companion | 0.6 x 0.47 x 0.1 | one-off | 26,480 | 1 | middle of the heap, resting on a table, z = 0 is the table top |
| ORRA-0314_BlownCurtain_LooseLinen | companion | 1.07 x 1.37 x 1.82 | one-off | 44,506 | 0 | under the rail in the middle, at the upper edge of the cloth; the wall lies 260 mm behind it at +Y (Unreal: -Y) |
| ORRA-0311_WindowSeat_GreenBoards | companion | 2.43 x 0.67 x 0.42 | one-off | 19,980 | 1 | on the floor at the wall, middle of the long side; the room lies at -Y (Unreal: +Y) |
| ORRA-0301_SeatMattress_Ticking | companion | 2.38 x 0.64 x 0.15 | one-off | 22,904 | 1 | same as ORRA-0311_WindowSeat_GreenBoards: on the floor at the wall; the mattress lies 0.415 m above it |
| ORRA-0305_Pillow_TickingLeaning | companion | 0.51 x 0.21 x 0.4 | one-off | 9,856 | 1 | on the seat at the wall, middle of the pillow; the wall is the plane y = 0, the room lies at -Y (Unreal: +Y) |
| ORRA-0305_Pillow_DeepRedWool | companion | 0.61 x 0.23 x 0.48 | one-off | 9,856 | 1 | on the seat at the wall, middle of the pillow; the wall is the plane y = 0, the room lies at -Y (Unreal: +Y) |

### Notes per asset

* **ORRA-1008_HarbourHouse_LongSlateRoof**: Closed shell, NOT enterable. Two storeys, pale plaster over stone, long slate roof with three broad chimneys, low slate shed at the right end. Made to be looked down on: the roofs are laid slate by slate, the chimneys carry rows of clay pots. Pivot: left front corner, z = 0 at the ground floor; the ground in front lies 0.18 m lower.
* **ORRA-1008_HarbourHouse_TwoSlateGables**: Closed shell, NOT enterable. Three storeys with a steep slate gable to the street, lower part on the right with its own slate roof, three chimneys. Made to be looked down on: the roofs are laid slate by slate, the chimneys carry rows of clay pots. Pivot: left front corner, z = 0 at the ground floor; the ground in front lies 0.18 m lower.
* **ORRA-0225_KitchenWall_OchreLimewash2m**: Room wall of old ochre limewash with a dark skirting board on both sides, 2 m long, 0.22 m thick, 2.95 m high; same grid and height as ORRA-0225_InnerWall_200. No posts and no braces.
* **ORRA-0225_KitchenWall_OchreLimewash1m**: Room wall of old ochre limewash with a dark skirting board on both sides, 1 m long, 0.22 m thick, 2.95 m high; same grid and height as ORRA-0225_InnerWall_200. No posts and no braces.
* **ORRA-0228_KitchenDoorWall_DarkPosts4m**: Kitchen wall, 4 m long, with an opening of 1.84 x 2.60 m between dark posts under a heavy lintel on brackets; dark panelling beside it on the room side, ochre limewash above; plain lime plaster and stone jambs outside. For ORRA-0543_FoldingDoor_Frame and four ORRA-0543_FoldingDoor_GlazedLeaf.
* **ORRA-0221_KitchenFloor_DarkBoards2m**: Floor panel, 2 x 2 m, dark worn boards along Y on joists; walking surface at z = 0, 0.19 m deep like ORRA-0221_FloorPanel_2m. Seen from below it serves as the ceiling of the room under it: put it at z = 2.95 + 0.19 m.
* **ORRA-0543_FoldingDoor_Frame**: Frame for the opening of ORRA-0228_KitchenDoorWall_DarkPosts4m, sea-green paint worn at the edges, with a dark oak threshold 0.10 m high: the balcony lies 0.10 m above the room. Four leaves hang in pairs on the connection points.
* **ORRA-0543_FoldingDoor_GlazedLeaf**: Leaf of the folding doors, 0.433 x 2.28 m, glass in ten panes over a panel, brass lever and hinges, worn sea-green paint. Both faces are alike: one mesh serves left and right. Two leaves hinged together close one half of the opening.
* **ORRA-0536_KitchenBalcony_WornBoards**: Balcony, 2.6 x 0.92 m: worn grey boards on joists, carried by two forged iron brackets on the wall. The deck lies 0.10 m above the kitchen floor, level with the threshold of ORRA-0543_FoldingDoor_Frame.
* **ORRA-0536_KitchenBalcony_Railing**: Balcony railing of black-painted iron on three sides, 0.98 m above the deck, for ORRA-0536_KitchenBalcony_WornBoards: flat handrail, square bars with collars, 0.13 m apart; feet on the deck and plates on the wall.
* **ORRA-0091_BalconyNets_SkeinsAndBag**: Nets drying on the balcony rail: three skeins of net rope, a net with real knotted meshes that hangs in one bag from two ties down to the deck, a red and cream float. Made for ORRA-0536_KitchenBalcony_Railing (handrail 52 mm wide, 1.08 m above the room's floor).
* **ORRA-0862_LobsterPot_TwoStorey**: Wicker lobster pot in two storeys, 0.53 m wide and 0.48 m high, open throat at the top, a tail of rope. Every rod is modelled; no alpha cards.
* **ORRA-0281_KitchenStove_ArchedFireDoor**: Cast stove, 0.64 x 0.50 m, hob at 0.91 m, cut corners, arched glazed door with tracery, burning logs, copper flue of 0.19 m to 2.93 m for rooms with the 2.95 m ceiling. The fire is a still mesh with two glowing slots (M_BM_WoodFlame, M_BM_EmberGlow); put a flickering point light on the connection point "fire".
* **ORRA-0284_KitchenCupboard_SeaGreenStoneTop**: Kitchen cupboard, 1.25 x 0.52 m, worktop at 0.92 m: sea-green paint worn to the timber, one wide drawer with two brass cup pulls, two doors with key and knob, worn stone top. Closed and fixed.
* **ORRA-0298_KitchenShelf_DarkBoard1m3**: Shelf of one thick dark board, 1.3 x 0.255 m, with a hand-worked front edge, on forged iron brackets. z = 0 is the top of the board: things stand on it without any offset.
* **ORRA-0298_KitchenShelf_DarkBoard0m75**: Shelf of one thick dark board, 0.75 x 0.235 m, with a hand-worked front edge, on forged iron brackets. z = 0 is the top of the board: things stand on it without any offset.
* **ORRA-0298_KitchenCrock_RustSpeckled**: Storage crock with lid, cream glaze with rust specks and worn brown edges. 0.29 m high, 0.19 m across. The lid is part of the mesh.
* **ORRA-0317_KitchenJug_InkBlue**: Tall bellied jug in ink-blue glaze with ochre runs, pulled lip and strap handle. 0.26 m high.
* **ORRA-0298_PreserveJar_GoldenFruit**: Preserving jar with golden fruit, zinc lid. 0.17 m high. The glass and the fruit are separate slots; there is no juice mesh.
* **ORRA-0293_BlueLineBowls_StackOfTwo**: Two cream bowls with blue lines, one set into the other. 0.22 m across.
* **ORRA-0293_BlueLineBowl_Small**: Small cream bowl with blue lines, 0.12 m across.
* **ORRA-0298_SmallPot_BrownGlazeLid**: Small pot with lid in brown salt glaze, 0.11 m high. The lid is part of the mesh.
* **ORRA-0290_CopperPot_LidTwoEars**: Copper pot with lid and two ears, 0.17 m across, 0.15 m high. The lid is part of the mesh.
* **ORRA-0293_FruitBowl_GoldenFruit**: Bowl with nine golden fruit, 0.25 m across. The fruit are the quinces of the market batches.
* **ORRA-0292_MortarPestle_DarkStone**: Mortar of dark stone with a foot and a stone pestle leaning in it. 0.14 m across, 0.19 m high with the pestle.
* **ORRA-0317_Mug_BlueBreakingOverCream**: Straight stoneware mug, blue glaze that breaks up into spots over the pale body. 0.10 m high.
* **ORRA-0317_LavenderJar_DarkRuns**: Shouldered stoneware jar, dark glaze run down over a cream body, with a loose bunch of lavender. 0.21 m high, about 0.55 m with the flowers.
* **ORRA-0273_HeartLeaf_BigTrailingPot**: Large trailing plant with waxy heart-shaped leaves, 0.6 m wide, shoots up to 1 m long. The leaves are cut out as geometry; two slots: grown leaves and young light ones. Give both the shading model Two Sided Foliage.
* **ORRA-0273_HeartLeaf_SmallTrailingPot**: Small trailing plant with heart-shaped leaves for a narrow shelf.
* **ORRA-0273_HeartLeaf_HangingShoots**: Hanging shoots of a climber with heart-shaped leaves, 0.7 m wide, up to 0.55 m long, for the upper edge of a door or window opening. No collision.
* **ORRA-0274_RosemaryPot_Kitchen**: Rosemary in a clay pot with saucer, 0.42 m high. Needles are single leaves of the foliage atlas.
* **ORRA-0274_TallLavenderPot_InFlower**: Tall lavender in full flower in a clay pot, a light green creeper falling over the rim at -X. 0.95 m high.
* **ORRA-0299_KitchenTable_ThickPlanks**: Kitchen table of five thick planks, 1.60 x 0.98 m, 0.765 m high: worn edges, rounded corners, square legs with stretchers.
* **ORRA-0288_BreadBoard_TornFarmLoaf**: Half a farm loaf, torn by hand, on a thick board with rounded corners; crumbs on the board and on the table. The left third of the board is free for a mug.
* **ORRA-0310_KitchenChair_BroadRail**: Plain kitchen chair of honey-brown wood with a broad curved top rail, 0.90 m high, seat at 0.45 m. ORRA-0310_ChairCoat_TealAndRust hangs over its back: same place, same yaw.
* **ORRA-0310_ChairCoat_TealAndRust**: Dark teal wool coat with horn buttons and a rust-red scarf, hung over the back of ORRA-0310_KitchenChair_BroadRail. The drape was computed on that chair; on another chair it does not fit.
* **ORRA-0091_NettingShuttle_BoatShaped**: Netting shuttle in the shape of a small boat, cut from one piece of wood, 0.36 m long, twine wound on an iron pin.
* **ORRA-0091_NetHeap_ThrownOnTable**: Fine fishing net thrown down in folds: real knotted meshes of about 40 mm. For a table, a quay wall or a boat; it does not move.
* **ORRA-0314_BlownCurtain_LooseLinen**: Curtain of loosely woven linen on an iron rail with ten rings and two braced brackets, which hold it 260 mm off the wall so that the folded leaves of a door find room behind it; it is lifted by the wind into the room (towards -Y). The rail is 1.02 m long, the cloth hangs 1.74 m down and comes 1.11 m out from the wall. Computed drape, still mesh; shading model Two Sided Foliage so that light comes through. No collision.
* **ORRA-0311_WindowSeat_GreenBoards**: Window seat of upright boards in worn sea-green paint with a dark plank top, 2.42 x 0.67 m, 0.415 m high. ORRA-0301_SeatMattress_Ticking lies on it at the same place.
* **ORRA-0301_SeatMattress_Ticking**: Mattress in grey-striped ticking for the window seat, 2.34 x 0.62 x 0.13 m, sunk in at two places, tufted. Its top lies at 0.55 m; the sleeping cat ORRA-0311_Cat_AsleepCurled goes on it.
* **ORRA-0305_Pillow_TickingLeaning**: Pillow in grey-striped ticking, 0.50 x 0.44 m, standing on its edge and leaning back.
* **ORRA-0305_Pillow_DeepRedWool**: Large pillow of deep red wool, 0.60 x 0.52 m, standing on its edge and leaning back.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_EmberGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_FarmCrust | 0.25 | 1024 px |  |
| M_BM_FoliageAtlas | 1.0 | 2048 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_GlazedCream_BlueLine | 0.5 | 1024 px | 0.1 x 0.2 x 0.42, everywhere |
| M_BM_GlazedCream_BrownSalt | 0.5 | 1024 px | 0.3 x 0.145 x 0.08, everywhere |
| M_BM_HeartLeaf | 1.0 | 1024 px |  |
| M_BM_HeartLeaf_Young | 1.0 | 1024 px | 1.62 x 1.36 x 0.82, everywhere |
| M_BM_IronPaintGreen_Black | 1.0 | 1024 px | 0.52 x 0.4 x 0.42, everywhere |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_KitchenCopper | 0.5 | 1024 px |  |
| M_BM_KitchenCopper_OldFlue | 0.5 | 1024 px | 0.6 x 0.54 x 0.56, everywhere |
| M_BM_KitchenGlazes | 1.0 | 2048 px |  |
| M_BM_KitchenTimber_BoardBrown | 1.0 | 1024 px | 0.66 x 0.56 x 0.48, everywhere |
| M_BM_KitchenTimber_ChairHoney | 1.0 | 1024 px | 0.86 x 0.74 x 0.62, everywhere |
| M_BM_KitchenTimber_HornButton | 1.0 | 1024 px | 1.05 x 0.95 x 0.8, everywhere |
| M_BM_LampGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_MarketCanvas | 1.0 | 1024 px |  |
| M_BM_OchreLimewash | 3.0 | 2048 px |  |
| M_BM_OpenCrumb | 0.25 | 1024 px |  |
| M_BM_OvenBrick | 0.5 | 1024 px |  |
| M_BM_PaintBoneWhite | 1.0 | 1024 px |  |
| M_BM_PaintRedClay | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_DoorSeaGreen | 1.0 | 1024 px | 0.075 x 0.15 x 0.13, painted area only (ORM blue) |
| M_BM_PaintedTimber_TownTeal | 1.0 | 1024 px | 0.05 x 0.15 x 0.145, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_SlubLinen | 0.5 | 2048 px |  |
| M_BM_SoilTilled | 1.0 | 1024 px |  |
| M_BM_StovePolish | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TickingGrey | 0.64 | 2048 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_TimberWeathered_BalconyGrey | 2.0 | 2048 px | 0.88 x 0.82 x 0.76, everywhere |
| M_BM_TimberWeathered_FloorDark | 2.0 | 2048 px | 0.42 x 0.285 x 0.215, everywhere |
| M_BM_TimberWeathered_KitchenDark | 2.0 | 2048 px | 0.33 x 0.235 x 0.18, everywhere |
| M_BM_TimberWeathered_TableBrown | 2.0 | 2048 px | 0.66 x 0.51 x 0.4, everywhere |
| M_BM_TownMasonry | 4.0 | 2048 px |  |
| M_BM_TownStone | 2.0 | 2048 px |  |
| M_BM_WillowRod | 0.25 | 512 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_WoodFlame | 0.25 | 512 px |  |
| M_BM_WoolTwill_DeepRed | 0.4 | 1024 px | 0.43 x 0.095 x 0.07, everywhere |
| M_BM_WoolTwill_Rust | 0.4 | 1024 px | 0.5 x 0.125 x 0.045, everywhere |
| M_BM_WoolTwill_Teal | 0.4 | 1024 px | 0.052 x 0.105 x 0.12, everywhere |
| M_BM_WornSlab_MortarDark | 2.0 | 2048 px | 0.34 x 0.33 x 0.33, everywhere |
| M_BM_WornSlab_WorktopSlate | 2.0 | 2048 px | 0.6 x 0.52 x 0.47, everywhere |
| M_BM_ZincSheet | 0.5 | 1024 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 30 passed clean, 13 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0225_KitchenWall_OchreLimewash2m: seam_x: 26 of 132 capped seam vertices are more than 1 mm from the opposite edge (worst 218.5 mm): ends are closed, so a visible step, not a hole
* ORRA-0225_KitchenWall_OchreLimewash1m: seam_x: 134 of 134 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole
* ORRA-0221_KitchenFloor_DarkBoards2m: seam_x: 10 of 10 capped seam vertices are more than 1 mm from the opposite edge (worst inf mm): ends are closed, so a visible step, not a hole
* ORRA-0221_KitchenFloor_DarkBoards2m: seam_y: 351 of 443 capped seam vertices are more than 1 mm from the opposite edge (worst 65.0 mm): ends are closed, so a visible step, not a hole
* ORRA-0536_KitchenBalcony_Railing: pivot: origin is 0.100 m outside the bounds
* ORRA-0091_BalconyNets_SkeinsAndBag: pivot: origin is 0.700 m outside the bounds
* ORRA-0091_BalconyNets_SkeinsAndBag: texel_density: M_BM_RopeFibre: 3.19x the density its 0.125 m tile implies
* ORRA-0862_LobsterPot_TwoStorey: texel_density: M_BM_RopeFibre: 3.21x the density its 0.125 m tile implies
* ORRA-0298_PreserveJar_GoldenFruit: texel_density: M_BM_FoodSkins: 5.14x the density its 1.0 m tile implies
* ORRA-0293_FruitBowl_GoldenFruit: texel_density: M_BM_FoodSkins: 2.78x the density its 1.0 m tile implies
* ORRA-0317_Mug_BlueBreakingOverCream: texel_density: M_BM_KitchenGlazes: 2.02x the density its 1.0 m tile implies
* ORRA-0310_ChairCoat_TealAndRust: pivot: origin is 0.208 m outside the bounds
* ORRA-0091_NettingShuttle_BoatShaped: texel_density: M_BM_RopeFibre: 5.51x the density its 0.125 m tile implies
* ORRA-0091_NetHeap_ThrownOnTable: texel_density: M_BM_RopeFibre: 4.62x the density its 0.125 m tile implies
* ORRA-0301_SeatMattress_Ticking: pivot: origin is 0.415 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Materials to set up by hand
* `M_BM_WoodFlame` (emissive, translucent, about 1800 K) and `M_BM_EmberGlow` (emissive): the fire in the stove. Add a small warm point light in front of the fire door.
* `M_BM_LampGlass`, `M_BM_PaneGlass`, `M_BM_WindowGlass`: see-through glass of the earlier batches.
* `M_BM_HeartLeaf`, `M_BM_HeartLeaf_Young`, `M_BM_FoliageAtlas` and `M_BM_SlubLinen` (curtain): shading model Two Sided Foliage, so that the low sun shines through.
* New textures: `OchreLimewash`, `KitchenGlazes`, `HeartLeaf`, `FarmCrust`, `OpenCrumb`, `WoolTwill`, `SlubLinen`, `TickingGrey`, `WoodFlame`.
* New tints, that is the plain material times a colour: `M_BM_TimberWeathered_KitchenDark`, `_FloorDark`, `_BalconyGrey`, `_TableBrown`, `M_BM_KitchenCopper_OldFlue`, `M_BM_KitchenTimber_ChairHoney`, `_BoardBrown`, `_HornButton`, `M_BM_PaintedTimber_DoorSeaGreen`, `M_BM_WoolTwill_Teal`, `_Rust`, `_DeepRed`, `M_BM_GlazedCream_BlueLine`, `_BrownSalt`, `M_BM_WornSlab_WorktopSlate`, `_MortarDark`, `M_BM_HeartLeaf_Young`. The values are in `shared/MATERIAL_TINTS.csv`.
* All other materials are the same as in the earlier batches: import each texture name once into one shared folder.

## 7. The layout
`validation/scenes/kitchen/` holds the kitchen of the concept picture as a layout file with the positions of all 1,937 pieces (16,580,814 triangles); `previews/_assembly_kitchen_*.png` are its pictures. It replaces the kitchen of Batch_080. What still differs from the concept picture:

* in the pictures the curtain looks like thick linen; in the concept picture it is thin and the sun shines through it (the Two Sided Foliage material described under *Materials* will make it lighter in Unreal, which I could not check);
* coat and scarf hang stiffer over the chair than in the concept picture;
* the stove stands further to the left, so that the picture cuts it at the edge (it is whole in `_assembly_kitchen_hearth.png`);
* the salt pans in the bay are seen from lower down and look smaller, and the sky is pinker;
* the pictures use a slightly tinted sky and one extra lamp in the room (listed in `layout.json` under `view`), because the fixed low sun alone leaves the back of the room almost black. In Unreal, Lumen will spread the light differently.

## Pictures
`previews/<name>.png` shows each piece, `<name>_detail.png` a close view. The grey figure is 1.75 m tall, the cube 1 m. `_assembly_kitchen_*.png` are Blender renders with stand-in water, haze and open ground; the game will look different.

## Tests

All tests ran on the finished files in Blender and Python. **Nothing has been opened in Unreal.**

* **Files:** 43 files imported again into an empty scene: 30 without a remark, 13 with a notice, 0 failures. The notices: four pieces carry the origin of the piece they belong to, so it lies outside their own body (balcony nets 0.70 m, mattress 0.42 m, coat 0.21 m, balcony railing 0.10 m); seven pieces have a finer texture than the usual range (2 to 5.5 times); at the two kitchen walls and the floor the seam test finds no matching points on the opposite end, because the ends are closed.
* **Direction of the faces:** 43 of 43 as meant.
* **Faces in the same plane:** one place of 31 cm² on `1008_HarbourHouse_LongSlateRoof`, below the ground; left as it is.
* **Looking in from outside:** 39 of 43 closed. The three pots of heart leaf (13 to 23 % of the view rays) and the tall lavender pot (4 %) have single, two-sided leaves.
* **Wrong corners in flat faces:** none in the 113 faces that the tool could judge.
* **Grain across the wood:** the tool judged only 6 long boards in this batch; none has the grain across.
* **Loose parts:** `loose_air.py` looked for parts that hang 8 mm or more away from everything else: 8 small parts on 4 pieces (single leaves, a loop of net); you have to look for them to see them, so they stay.
* **The layout:** 1,937 pieces with 967 collision bodies: no two pieces stand in each other except the 164 pairs where it is meant (the list `MEANT` in `scenes.py` names them). `tools/placement/ground_check.py` compared 1,844 plants and stones with the ground: none hangs free or is buried.

## Known weak points

* **The picture is still not the concept picture.** Section 7 says where it differs.
* The cupboard is closed and fixed; the stove door does not open.
* Coat, curtain and nets do not move. For a moving curtain use the cloth tool of the game.
* The two houses are closed shells; their walls carry the stone as a texture, not as blocks.
* Nobody has walked through the layout, and nobody has measured what it costs in the game. There are no lighter levels yet; the rosemary (44,968 triangles) and the hanging net (49,888) are the heaviest small things.

## Rebuild
`python generator.py --previews --closeups` rebuilds the meshes in this folder. `python kt_drape_sim.py` computes the drapes anew (a few minutes; the result differs a little from run to run). `python scenes.py` places, checks and renders the layout; it needs the whole repository.
