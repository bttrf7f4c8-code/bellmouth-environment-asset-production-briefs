# Batch_018 - Shopfronts, facade details and the settlement construction kit

Two sets in one folder, 40 catalog rows, each with its own model:

* **ORRA-0061 to 0080** (`P2_Settlement_Detail`): shop bays, kiosk, counter, booth, awnings, signs and wall details for the houses of Batch_005 with the doors, windows and roofs of Batch_008.
* **ORRA-0221 to 0240** (`P1_Map_Core`): a construction kit on a 2 m grid, floors to ridge, stair, balcony, fence, gate, work bay, store and lookout.

Glass, doors, flaps, screens, shutters, awning arms and other moving parts are separate companion meshes. All rows are variant V1.

Staging only. Nothing here touches the live Orra project.

# Shopfronts and facade details (ORRA-0061 to 0080)

## Rules for this set

* **Fronts face -Y** (Unreal: +Y). x runs along the wall, y = 0 is the outer wall face, the wall body lies behind it.
* **Shop bays** (0061, 0062, 0064 to 0068, 0070): z = 0 is the shop floor, x = 0 the left end of the bay. They replace a ground floor wall of 4 m, foundation strip included.
* **Wall fittings** (0063, 0079): z = 0 is the sill of the opening, x = 0 its middle, like the windows of Batch_008. The other wall parts (0073 to 0078, 0080): see the pivot column.
* **Free-standing pieces:** 0069 and 0072 stand on the street (z = 0). 0071 stands on a floor.
* A turn of +90 degrees in Blender is **-90 degrees of yaw in Unreal**.
* Moving parts have their pivot on the hinge or slide line. The point where they belong is in `manifest.json` under `snap.connections` of the fixed part.
* **All leaves open outwards**, towards the street. The hinge line lies 6 mm in front of the leaf.
* Sign fields, boards and slates are blank on purpose. Nothing in this batch carries a word. The only figure is the 24 on 0078.

## Interfaces

| What | Value | Where it comes from |
|---|---|---|
| Storey, floor above the street | 3.00 m, 0.15 m | Batch_005 |
| Shop bay | 4.00 m wide, 3.00 m high, base down to 0.30 m under the floor; no ORRA-0004 needed | Batch_005 bay, base chosen here |
| Wall thickness | 0.30 m; 0067 and 0070 are timber frames of 0.20 m | Batch_005 |
| Wall head | flat bed at z = 3.00 for the next storey, a gallery or a roof of Batch_008 | Batch_005 |
| Free strip at both ends of a bay | 0.24 m without doors or windows, covered by the pilaster 0076 | chosen here |
| Open doorway in 0066 | 1.12 x 2.24 m, middle at x = 0.92: takes ORRA-0041 | Batch_005 |
| Open doorway in 0068 | 1.20 x 2.40 m with a round arch, middle at x = 2.91: takes ORRA-0043 | Batch_008 |
| Serving hatch 0063 | opening of 1.60 x 1.30 m, sill 0.95 m, 0.45 m of free wall above | chosen here |
| Show case 0079 | window opening of 1.00 x 1.30 m, sill 0.90 m | Batch_005 |
| Roller awning 0073 | 3.0 m wide, pivot 2.85 to 2.95 m above the floor, reaches 1.00 m | chosen here |
| Dome awning 0074 | 2.62 m wide, 0.87 m deep, pivot 2.62 m above the floor over a door of 2.24 m | chosen here |
| Sign bracket 0075 | arm 1.14 m, board hangs 0.72 m in front of the wall | chosen here |
| Tile border 0077 | strips of 1.00 x 0.26 m, 25 mm thick, wave period 0.50 m | chosen here |

## How the pieces go together

* **A street of shops:** put bays side by side every 4 m, `StonePilaster_Mid` on every joint, `StonePilaster_Corner` on the left end and the same mesh turned by 90 degrees on the right end.
  Any upper storey of Batch_005 or roof of Batch_008 goes on z = 3.00.
* The pilaster is broader at foot and head (0.60 m) than the free strip. It takes in the ends of the wall base and, at the very top, the end of the cornice. That is meant.
  Beside the tea house 0067 its head runs into the canopy; leave the pilaster off there if you want to see the canopy from the side.
* **Where the roller awning fits:** on any plain wall, over windows and shop windows, and on 0068. On 0066 only while the flaps are shut. **Not** on 0061, 0062, 0064, 0065, 0067 and 0070:
  their signs, cornices and canopies stand in its way. A door under it must be lower than 2.0 m or stay shut: a taller leaf hits the cloth.
* **The dome awning** goes over single doors, for example on 0068 or over ORRA-0041 in a plain wall.
* **0077** makes strips: any number of 1 m pieces, `TileBorder_End` on the right, the same mesh turned upside down on the left. `TileBorder_Corner` makes frames.
* **Number plaque:** `NumberPlaque_Relief` always shows 24. For other numbers use `NumberPlaque_Blank` with two loose number tiles of ORRA-0487.

## Relation to pieces that already exist

| Here | Existing piece | Difference |
|---|---|---|
| 0061 to 0070, shop bays | shopfront of the building generator, ORRA-0009 merchant house, ORRA-0017 arcade | Those are parts of whole houses with one plain window type. These are single bays with their own plan (porch, bow, arcade, open counter, folding doors) and trade fittings. |
| 0063 serving hatch | ORRA-0048 kitchen window | 0048 is a small window with shutters; 0063 has a sliding sash, a bread case, a counter and a hood. |
| 0064 bow window, 0079 show case | ORRA-0049 canted display window | 0049 projects with three flat sides and is empty. 0064 is part of a bay and curved. 0079 lies flush in a normal window opening, is closed at the back and has shelves. |
| 0067 tea house | ORRA-0037 timber gallery | 0037 is a covered walk along a house. 0067 is a front with a sitting platform and sliding screens. |
| 0069 kiosk | ORRA-0218 tool shelter | 0218 is an open lean-to for garden tools. 0069 is a closed kiosk with a serving hatch, finished on all sides. |
| 0072 vendor booth | ORRA-0379 closed stall cover | 0379 is a stall shut for the night, wrapped in cloth and rope. 0072 is an open booth with a round canvas roof, counters on two sides, shelves and a way in. |
| 0073, 0074 | ORRA-0278 courtyard shade, ORRA-0380 handcart canopy | 0278 is a sail on poles, 0380 a canopy for a handcart. These two are fixed to a wall. |
| 0075 sign bracket | ORRA-0482 cooperative signboard, Batch_016 | 0482 is a 3.1 m long sign flat on the wall with raised letters. 0075 is a bracket that holds a blank swinging board out over the street. |
| 0077 tile border | ORRA-0466 glazed tile material | 0466 is a flat tiling material. 0077 is a relief border for edges. |
| 0078 plaque | ORRA-0487 lane number sign | 0487 is a forged frame on the wall with the number 12. 0078 is a stone block with a sunk field; its blank form takes the same loose tiles. |

## Moving parts

| Part | Axis | Range (tested) |
|---|---|---|
| SailMerchant_DoorLeaf (0061) | vertical, left | 0 to 110 degrees outwards |
| ProvisionsStore_DoorLeft and DoorRight (0062) | vertical | 0 to 75, then they meet the sills of the porch windows |
| Apothecary_DoorLeaf (0064), Tailor_DoorLeaf (0065) | vertical, left | 0 to 100 |
| DisplayShelf_Door (0079) | vertical, left | 0 to 110 |
| BakerWindow_Sash (0063) | slides up | 0 to 0.54 m |
| FishStall_Flap (0066), three pieces | horizontal, top edge | 0 to 96, with two `FishStall_FlapStay` each at 46 degrees |
| ToolKiosk_Flap (0069) | horizontal, top edge | 0 to 100, with two `ToolKiosk_FlapStay` at 50.8 degrees |
| TeaHouse_Screen (0067), two pieces | slides sideways | 0 to 0.66 m, each to its own side |
| CarpenterShop leaves (0070) | vertical, folding | first leaf 0 to 84, second leaf back by twice that angle |
| CoopCounter_Flap (0071) | horizontal | 0 to 100 |
| RetractAwning_Arms (0073) | horizontal | 0 in, 62 out. Show `RetractAwning_ClothOut` only when out. The valance follows the bar without turning. |
| SignBracket_Board (0075) | horizontal, across the arm | 12 to each side |
| ShiftIndicator_Blind (0080) | slides up and down | 0.146 m |

## Glass and light

* Follow `UNREAL_IMPORT.md`, section 4c. Panes use `M_BM_PaneGlass`. The panes of the shop windows are separate meshes (`..._Glass`) with the same origin as the front, so the front can keep
  Nanite on. The goods behind the glass are part of the fronts: with see-through glass (Nanite off, two automatic LODs) they show, with the opaque dark glass the shop looks shut.
* Doors, sashes and the hatch 0063 carry their panes in the same mesh. If those should be see-through, turn Nanite off for these meshes.
* Behind the windows there is a bench or a shelf, but no room. Close the back with a wall about 1 m behind the front, or build a room.
* 0080 has a lens that glows (`M_BM_LampGlow`). It gives no light by itself: put a small point light at the connection `light`.
* No slot in this batch has to be two-sided.


# The settlement construction kit (ORRA-0221 to 0240)

## Grid

| What | Value |
|---|---|
| Grid in plan | 2.00 m. Every piece starts on a grid point. |
| Storey, half storey | 3.00 m, 1.50 m |
| Outer wall face | on the grid line, y = 0 of the wall piece; the wall body lies behind it. Timber 0.16 m thick, stone 0.30 m |
| Battens, rails, posts in front of the grid line | up to 26 mm (rail of 0224, corner posts) |
| Wall bodies | from the floor to 2.995 m; the next storey starts at 3.00 m |
| Floors | walking surface at z = 0, body down to -0.19 m: it vanishes into the wall plates of the storey below |
| Roof pitch | 3 : 4 (36.9 degrees). One grid square of depth climbs exactly 1.50 m, the same as a half wall, a gable panel and a stair module |
| Ground | 0.50 m below the floor on footings (0221); 0 with the foundation tile (0222), which reaches 1.00 m down |
| Stair | 1.00 m wide, nine steps of 16.7 x 22.2 cm for 1.50 m; two modules make a storey over 4.00 m |
| Doorway | 1.12 x 2.24 m, the size of Batch_005: takes the frame and leaf of ORRA-0041 |
| Window opening | 1.00 x 1.30 m, sill 0.90 m, the size of Batch_005: takes the casement and shutters of Batch_008 or the show case ORRA-0079 |

## Building with it

* **Turning:** front pieces face -Y. For the right wall turn by +90 degrees, back 180, left -90 (Unreal yaw with the opposite sign). The piece then runs from its grid point along the wall, always
  from left to right as seen from outside.
* **Mirrored pieces:** right half of a gable, stair rail on the right, right end of a balcony or store: scale X = -1. Unreal turns the faces round by itself.
* **Corners:** `CornerPost_3m` (timber) or `StoneWall_CornerPier` (stone) on every corner, T joint and free end. They cover the joint of the two wall bodies.
* **Order for a small house 4 m deep:** footings and floor panels, walls and corner posts, two gable halves on both ends, `RoofPanel_2m` on both sides, `EaveExtension_2m` under them, `RidgeJoint_2m`
  1.50 m above the wall head, then `RoofVerge_Left`, `_Right`, `_LeftEave`, `_RightEave` and `RidgeJoint_End` on the gable ends. The picture `_assembly_kit_house.png` shows exactly that.
* **Upper storey:** floor panels at z = 3.00, walls on top. `_assembly_kit_upper.png` shows stone below and timber above, balcony, outside stair and the cut corner.
* **Deeper houses:** 8 m need a wall or posts under the ridge purlins and `HalfWall_2m` under the inner gable halves.

## Kit pieces and what already exists

| Here | Existing piece | Difference |
|---|---|---|
| 0221 to 0232 | building generator and roofs 0021 to 0034 (Batch_005, Batch_008) | Those are finished town houses in 4 m bays with a tile roof of 38 degrees. The kit is a 2 m grid of single panels with a pitch of 3 : 4, seen from both sides, for buildings that grow in the game. Roof pieces of the two systems do not fit each other. |
| 0233 stair module | ORRA-0039 quarter-turn stair, ORRA-0040 stone flight | Those are complete stairs with a platform at 3.15 m. 0233 is a half-storey flight that can be stacked and turned. |
| 0234 balcony | ORRA-0035 (3.0 x 1.2 m), ORRA-0036 (stone) | 0234 repeats every 2 m, is 1.50 m deep and stands on curved struts. |
| 0235 fence | ORRA-0213 pale fence, ORRA-0214 wattle | 0235 is a closed board fence with boards on both sides. |
| 0236 yard wall | ORRA-0113 retaining wall | 0113 has one face and holds back earth. 0236 stands free with two faces. |
| 0237 gate | ORRA-0215 field gate, ORRA-0518 and 1018 gateways | 0215 is two posts and a leaf for a field, 0518 and 1018 are stone passages. 0237 is an open timber frame with a roof and a name board for a cart road. |
| 0238 work bay | benches ORRA-0321 and ORRA-0337 | Those are loose benches full of tools for a room. 0238 is a roofed outdoor place of 4 x 3 m with a long bench built in, empty on purpose. |
| 0239 store | ORRA-0022 lean-to roof, ORRA-0218 tool shelter, ORRA-0420 waystation | 0022 is only a roof, 0218 holds garden tools, 0420 is a stone shelter for travellers. 0239 is a store with raised floor, shelf and sides that repeats along a wall. |
| 0240 lookout | ORRA-0099 lookout platform | 0099 is 3 x 3 m at 2.5 m with its own stair. 0240 is one grid square at 3.0 m and takes the stair of the kit. |

## Moving parts of the kit

| Part | Axis | Range (tested) |
|---|---|---|
| WindowWall_SlideShutter (0227), two pieces | slides sideways | 0 to 0.48 m, each to its own side, in front of the corner posts |
| DoorwayWall_LowerLeaf, _UpperLeaf (0228) | vertical, left | 0 to 170 degrees outwards, each leaf alone. The bolt of the lower leaf sits in its keeper while the door is shut |

The doorway of 0228 is made for its own two half leaves. Without them it takes a whole door, ORRA-0041.
