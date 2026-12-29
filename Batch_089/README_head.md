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

