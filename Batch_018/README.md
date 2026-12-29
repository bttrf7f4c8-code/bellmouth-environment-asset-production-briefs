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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0061_SailMerchant_Front | primary | 4 x 1.24 x 3.3 | 4 x 0 x 3 | 18,888 | 9 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0061_SailMerchant_Glass | companion | 3.01 x 0.01 x 1.68 | one-off | 228 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0061_SailMerchant_DoorLeaf | companion | 1.12 x 0.17 x 2.09 | one-off | 2,816 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-0062_ProvisionsStore_Front | primary | 4 x 1.59 x 3.3 | 4 x 0 x 3 | 21,334 | 10 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0062_ProvisionsStore_Glass | companion | 3.21 x 0.95 x 1.72 | one-off | 432 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0062_ProvisionsStore_DoorLeft | companion | 0.56 x 0.17 x 2.09 | one-off | 2,084 | 1 | hinge line at floor level |
| ORRA-0062_ProvisionsStore_DoorRight | companion | 0.54 x 0.17 x 2.09 | one-off | 1,968 | 1 | hinge line at floor level |
| ORRA-0063_BakerWindow_Hatch | primary | 1.96 x 1.07 x 2.25 | one-off | 10,280 | 5 | middle of the opening width on the outer wall face, z = 0 on the sill (0.95 m above the floor) |
| ORRA-0063_BakerWindow_Sash | companion | 0.94 x 0.06 x 0.64 | one-off | 928 | 1 | middle of the lower edge, street face of the sash |
| ORRA-0064_Apothecary_Front | primary | 4 x 0.79 x 3.3 | 4 x 0 x 3 | 24,804 | 12 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0064_Apothecary_Glass | companion | 3.01 x 0.48 x 1.82 | one-off | 492 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0064_Apothecary_DoorLeaf | companion | 0.87 x 0.18 x 2.03 | one-off | 5,190 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-0065_Tailor_Front | primary | 4 x 1.14 x 3.3 | 4 x 0 x 3 | 18,700 | 9 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0065_Tailor_Glass | companion | 3.09 x 0.01 x 1.82 | one-off | 336 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0065_Tailor_DoorLeaf | companion | 1 x 0.17 x 1.9 | one-off | 3,900 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-0066_FishStall_Front | primary | 4 x 0.89 x 3.3 | 4 x 0 x 3 | 14,030 | 7 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0066_FishStall_Flap | companion | 0.64 x 0.1 x 1.33 | one-off | 1,568 | 1 | hinge line, middle of the upper edge, modelled hanging shut |
| ORRA-0066_FishStall_FlapStay | companion | 0.01 x 0.03 x 1.02 | one-off | 212 | 0 | eye at the lower end |
| ORRA-0067_TeaHouse_Front | primary | 4.01 x 1.43 x 3.31 | 4 x 0 x 3 | 19,474 | 17 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0067_TeaHouse_Screen | companion | 0.72 x 0.04 x 2.18 | one-off | 2,340 | 1 | middle of the screen, floor level, on the line of the track |
| ORRA-0068_PotteryShop_Front | primary | 4 x 0.97 x 3.3 | 4 x 0 x 3 | 25,378 | 11 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0069_ToolKiosk_Body | primary | 2.69 x 2 x 3.31 | one-off | 21,120 | 8 | middle of the front, ground level (z = 0 is the street here) |
| ORRA-0069_ToolKiosk_Flap | companion | 1.38 x 0.08 x 0.89 | one-off | 2,120 | 1 | hinge line, middle of the upper edge, modelled hanging shut |
| ORRA-0069_ToolKiosk_FlapStay | companion | 0.01 x 0.03 x 0.89 | one-off | 212 | 0 | eye at the lower end |
| ORRA-0070_CarpenterShop_Front | primary | 4 x 0.91 x 3.31 | 4 x 0 x 3 | 6,702 | 6 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0070_CarpenterShop_LeftFirst | companion | 0.78 x 0.05 x 2.4 | one-off | 3,512 | 1 | hinge line at floor level, on the street side of the leaf |
| ORRA-0070_CarpenterShop_LeftSecond | companion | 0.79 x 0.08 x 2.4 | one-off | 3,970 | 1 | hinge line at floor level, on the room side of the leaf |
| ORRA-0070_CarpenterShop_RightFirst | companion | 0.78 x 0.05 x 2.4 | one-off | 3,536 | 1 | hinge line at floor level, on the street side of the leaf |
| ORRA-0070_CarpenterShop_RightSecond | companion | 0.78 x 0.08 x 2.4 | one-off | 3,890 | 1 | hinge line at floor level, on the room side of the leaf |
| ORRA-0071_CoopCounter_Body | primary | 3.13 x 0.83 x 2.3 | one-off | 15,012 | 5 | middle of the customer side, floor level |
| ORRA-0071_CoopCounter_Flap | companion | 0.69 x 0.6 x 0.09 | one-off | 992 | 1 | hinge line on the top of the counter, middle of the flap |
| ORRA-0072_VendorBooth_Hooped | primary | 2.63 x 1.69 x 2.6 | one-off | 21,382 | 12 | middle of the front, ground level |
| ORRA-0073_RetractAwning_Box | primary | 3.06 x 0.24 x 1.61 | one-off | 3,010 | 1 | middle of the wall board on the wall face, height of the roller; place it 2.85 m above the floor |
| ORRA-0073_RetractAwning_Arms | companion | 2.98 x 0.05 x 1.12 | one-off | 800 | 1 | axis of the arm pivots, middle |
| ORRA-0073_RetractAwning_ClothOut | companion | 2.76 x 0.88 x 0.72 | one-off | 3,444 | 0 | same origin as RetractAwning_Box |
| ORRA-0073_RetractAwning_Valance | companion | 2.76 x 0.04 x 0.2 | one-off | 3,488 | 0 | axis of the front bar, middle |
| ORRA-0074_StripedAwning_Dome | primary | 2.65 x 0.89 x 1.04 | one-off | 11,982 | 1 | middle of the lower edge on the wall face |
| ORRA-0075_SignBracket_Timber | primary | 0.19 x 1.21 x 1.2 | one-off | 2,306 | 3 | lower end of the wall post, on the wall face |
| ORRA-0075_SignBracket_Board | companion | 0.04 x 0.76 x 0.64 | one-off | 1,548 | 1 | swing axis between the two rings of the bracket |
| ORRA-0076_StonePilaster_Mid | primary | 0.6 x 0.17 x 3.3 | one-off | 1,632 | 3 | middle of the pilaster on the wall face, floor level; street 0.15 m lower |
| ORRA-0076_StonePilaster_Corner | companion | 0.51 x 0.51 x 3.3 | one-off | 1,208 | 2 | outer corner of the building (walls along +x and +y), floor level |
| ORRA-0077_TileBorder_1m | primary | 1.01 x 0.03 x 0.26 | 1 x 0 x 0.26 | 4,244 | 1 | lower left corner on the wall face |
| ORRA-0077_TileBorder_Corner | companion | 0.26 x 0.03 x 0.26 | 0.26 x 0 x 0.26 | 1,450 | 1 | lower left corner on the wall face |
| ORRA-0077_TileBorder_End | companion | 0.24 x 0.03 x 0.26 | one-off | 1,416 | 1 | lower left corner on the wall face |
| ORRA-0078_NumberPlaque_Relief | primary | 0.42 x 0.06 x 0.32 | one-off | 2,580 | 1 | middle of the back, on the wall face |
| ORRA-0078_NumberPlaque_Blank | companion | 0.42 x 0.06 x 0.32 | one-off | 552 | 1 | middle of the back, on the wall face |
| ORRA-0079_DisplayShelf_Case | primary | 1.06 x 0.34 x 1.33 | one-off | 3,056 | 1 | middle of the opening on the outer wall face, lower edge of the opening |
| ORRA-0079_DisplayShelf_Door | companion | 0.85 x 0.09 x 1.15 | one-off | 1,196 | 1 | hinge line, lower edge of the leaf |
| ORRA-0079_DisplayShelf_Goods | companion | 0.83 x 0.16 x 1.04 | one-off | 5,562 | 0 | same origin as DisplayShelf_Case |
| ORRA-0080_ShiftIndicator_Box | primary | 0.3 x 0.14 x 0.49 | one-off | 2,200 | 1 | middle of the back board, on the wall face |
| ORRA-0080_ShiftIndicator_Blind | companion | 0.16 x 0.07 x 0.13 | one-off | 560 | 0 | middle of the plate, in the slide |
| ORRA-0221_FloorPanel_2m | primary | 2 x 2 x 0.19 | 2 x 2 x 3 | 6,912 | 1 | corner of the panel, walking surface |
| ORRA-0221_FloorPanel_Footing | companion | 0.45 x 0.43 x 0.92 | one-off | 328 | 2 | grid point at floor level; its top is 0.19 m lower |
| ORRA-0222_FoundationTile_4m | primary | 4 x 4 x 1.01 | 4 x 4 x 3 | 17,508 | 1 | corner of the tile, walking surface |
| ORRA-0223_FoundationRamp_2m | primary | 1.98 x 2 x 0.65 | 2 x 2 x 0.5 | 8,462 | 3 | left end of the upper edge, level with the floor it leads to |
| ORRA-0224_HalfWall_2m | primary | 2 x 0.21 x 1.51 | 2 x 0 x 1.5 | 5,459 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-0225_FullWall_2m | primary | 2 x 0.18 x 3 | 2 x 0 x 3 | 7,982 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-0225_CornerPost_3m | companion | 0.22 x 0.22 x 3 | one-off | 448 | 1 | grid point, floor level |
| ORRA-0225_CornerPost_1m5 | companion | 0.22 x 0.22 x 1.5 | one-off | 378 | 1 | grid point, floor level |
| ORRA-0226_StoneWall_2m | primary | 2.01 x 0.32 x 3 | 2 x 0 x 3 | 16,486 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-0226_StoneWall_CornerPier | companion | 0.36 x 0.36 x 3 | one-off | 2,172 | 1 | grid point, floor level |
| ORRA-0227_WindowWall_2m | primary | 2 x 0.28 x 3 | 2 x 0 x 3 | 8,876 | 4 | outer wall face on the grid line, left end, floor level |
| ORRA-0227_WindowWall_SlideShutter | companion | 0.51 x 0.09 x 1.39 | one-off | 1,132 | 1 | middle of the lower edge |
| ORRA-0228_DoorwayWall_2m | primary | 2 x 0.33 x 3 | 2 x 0 x 3 | 8,296 | 3 | outer wall face on the grid line, left end, floor level |
| ORRA-0228_DoorwayWall_LowerLeaf | companion | 1.26 x 0.08 x 1.1 | one-off | 1,832 | 1 | hinge line on the left, lower edge; the leaf runs along +X when closed |
| ORRA-0228_DoorwayWall_UpperLeaf | companion | 1.21 x 0.06 x 1.15 | one-off | 2,172 | 1 | hinge line on the left, lower edge; the leaf runs along +X when closed |
| ORRA-0229_GablePanel_2m | primary | 2.07 x 0.19 x 1.58 | 2 x 0 x 1.5 | 1,250 | 1 | outer wall face, lower left corner, on the wall head |
| ORRA-0230_AngledCorner_Wall | primary | 2.21 x 2.22 x 3 | 2 x 2 x 3 | 11,892 | 1 | grid point of the outer corner that is cut off, floor level |
| ORRA-0230_AngledCorner_Floor | companion | 2 x 2 x 0.19 | 2 x 2 x 3 | 808 | 1 | grid point of the cut-off corner, walking surface |
| ORRA-0231_EaveExtension_2m | primary | 2.1 x 0.89 x 1.11 | 2 x 0 x 0 | 2,814 | 1 | outer edge of the wall head, left end |
| ORRA-0231_RoofPanel_2m | companion | 2.1 x 2.1 x 1.63 | 2 x 2 x 1.5 | 4,272 | 1 | outer edge of the wall head, left end |
| ORRA-0231_RoofVerge_Left | companion | 0.53 x 2.12 x 1.65 | 0 x 2 x 1.5 | 1,806 | 1 | outer edge of the wall head at the gable wall |
| ORRA-0231_RoofVerge_Right | companion | 0.53 x 2.12 x 1.65 | 0 x 2 x 1.5 | 1,782 | 1 | outer edge of the wall head at the gable wall |
| ORRA-0231_RoofVerge_LeftEave | companion | 0.52 x 0.62 x 0.52 | 0 x 0 x 0 | 736 | 1 | outer edge of the wall head at the gable wall |
| ORRA-0231_RoofVerge_RightEave | companion | 0.52 x 0.62 x 0.52 | 0 x 0 x 0 | 732 | 1 | outer edge of the wall head at the gable wall |
| ORRA-0232_RidgeJoint_2m | primary | 2 x 0.65 x 0.61 | 2 x 0 x 0 | 2,894 | 1 | ridge line where the undersides of both roof planes meet |
| ORRA-0232_RidgeJoint_End | companion | 0.34 x 0.7 x 0.95 | one-off | 775 | 1 | ridge line at the gable wall |
| ORRA-0233_StairModule_2m | primary | 1.02 x 2.03 x 1.8 | 1 x 2 x 1.5 | 1,772 | 1 | left end of the foot, lower floor |
| ORRA-0233_StairModule_Rail | companion | 0.09 x 2.04 x 2.48 | 0 x 2 x 1.5 | 1,196 | 1 | left end of the foot of the stair, lower floor |
| ORRA-0233_StairModule_Landing | companion | 1.99 x 0.99 x 1.5 | 2 x 1 x 1.5 | 3,982 | 5 | front left corner, walking surface |
| ORRA-0234_BalconyModule_2m | primary | 2 x 1.65 x 2.51 | 2 x 0 x 3 | 7,374 | 4 | wall face at the grid point, walking surface level with the floor behind |
| ORRA-0234_BalconyModule_EndRail | companion | 0.09 x 1.39 x 1.09 | one-off | 1,091 | 1 | wall face at the grid point, walking surface |
| ORRA-0235_FenceSection_2m | primary | 2.18 x 0.16 x 2.06 | 2 x 0 x 0 | 4,852 | 1 | middle of the first post, ground level |
| ORRA-0235_FenceSection_EndPost | companion | 0.16 x 0.16 x 2.06 | one-off | 204 | 1 | middle of the post, ground level |
| ORRA-0236_PerimeterWall_2m | primary | 2.01 x 0.47 x 1.82 | 2 x 0 x 0 | 10,920 | 1 | middle of the wall on the ground line, left end |
| ORRA-0236_PerimeterWall_EndPier | companion | 0.7 x 0.71 x 2.06 | one-off | 3,252 | 2 | middle of the pier on the ground line |
| ORRA-0237_SettlementGate_4m | primary | 4.9 x 2.07 x 4.29 | 4 x 0 x 0 | 8,856 | 7 | ground level, left grid point of the opening |
| ORRA-0238_WorkspaceBay_4m | primary | 4.13 x 3.89 x 3.96 | 4 x 0 x 0 | 28,314 | 10 | ground level, front left corner of the plan |
| ORRA-0239_LeanToStore_2m | primary | 2 x 1.84 x 2.98 | 2 x 0 x 0 | 10,999 | 5 | wall face at the grid point, ground level |
| ORRA-0239_LeanToStore_Side | companion | 0.07 x 1.49 x 2.51 | one-off | 4,552 | 1 | wall face at the grid point, ground level |
| ORRA-0239_LeanToStore_Firewood | companion | 1.64 x 0.37 x 0.83 | one-off | 8,061 | 1 | middle of the back, lower edge |
| ORRA-0240_LookoutDeck_2m | primary | 2.2 x 2.26 x 4.59 | 2 x 2 x 3 | 13,588 | 10 | ground level, front left corner of the plan |
| ORRA-0240_LookoutDeck_StairTrestle | companion | 1.18 x 0.31 x 1.63 | one-off | 990 | 1 | grid point under the joint of two stair flights, ground level |
| ORRA-0240_LookoutDeck_Ladder | companion | 0.5 x 1.04 x 3.91 | one-off | 2,048 | 1 | middle of the deck edge, on the ground below it |

### Notes per asset

* **ORRA-0061_SailMerchant_Front**: Shop bay for sailcloth and canvas: a yard with a furled sail over the front, halyard and cleat, wide shop light, bolts of cloth on a bench behind it. Door on the left, clear width 1.12 m.
* **ORRA-0061_SailMerchant_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0061_SailMerchant_DoorLeaf**: Half-glazed leaf with a crossed lower panel. Opens outwards by up to 110 degrees about Z.
* **ORRA-0062_ProvisionsStore_Front**: Shop bay with a recessed entrance: two splayed display windows lead to a pair of doors 1.0 m behind the front, slanted racks for crates outside. The entrance porch reaches 1.09 m into the room. Pair of leaves, 1.07 m clear.
* **ORRA-0062_ProvisionsStore_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0062_ProvisionsStore_DoorLeft**: Left leaf with the cover strip, opens first. Opens outwards into the porch by up to 75 degrees about Z.
* **ORRA-0062_ProvisionsStore_DoorRight**: Right leaf. Opens outwards into the porch by up to 75 degrees about Z.
* **ORRA-0063_BakerWindow_Hatch**: Serving hatch for an opening of 1.60 x 1.30 m, sill 0.95 m above the floor. Fixed bread case on the left, hatch 0.95 m wide on the right, stone counter with a brass rail, tiled hood and a warm-air grille. Needs 0.45 m of free wall above the opening.
* **ORRA-0063_BakerWindow_Sash**: Vertical sash, slides straight up by 0 to 0.54 m behind the fixed light.
* **ORRA-0064_Apothecary_Front**: Shop bay with a bow window on a curved stone base, four shelves of jars, copper roof and a blank frieze for the name. Round-arched door on the right, 0.87 m clear. The hanging sign is a copper mortar and pestle, clear height 2.6 m.
* **ORRA-0064_Apothecary_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0064_Apothecary_DoorLeaf**: Solid panelled leaf with a barred night hatch (fixed shut), letter plate and brass knobs. Opens outwards by up to 100 degrees about Z.
* **ORRA-0065_Tailor_Front**: Shop bay with a timber arcade of three round arches, linen half curtains on brass rails, blue sign field and a hanging thread spool with its needle, clear height 2.2 m. Door in the middle, 1.0 m clear.
* **ORRA-0065_Tailor_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0065_Tailor_DoorLeaf**: Tall glazed leaf with a brass push bar. Opens outwards by up to 100 degrees about Z.
* **ORRA-0066_FishStall_Front**: Open shop front without glass: tiled counter with sloping stone slabs, lead spouts and gutter for melt water, hook rail, three top-hung flaps. The slab is empty and takes baskets such as ORRA-0362. The passage on the left is 1.12 x 2.24 m and takes ORRA-0041.
* **ORRA-0066_FishStall_Flap**: Turns about the X axis: 0 = shut, 96 degrees (Blender: -96) = open as a small roof over the slab. Two FishStall_FlapStay carry each open flap.
* **ORRA-0066_FishStall_FlapStay**: Loose iron stay, 0.98 m: the eye hangs on a pin of the post, the hook takes the pin on the raised flap. Two for each flap.
* **ORRA-0067_TeaHouse_Front**: Tea house front on a low timber platform under a copper roof: two wall benches with cup ledges and slatted wind screens, copper kettle as the sign, sliding screens inside. Timber frame wall 0.20 m thick. Platform 0.98 m deep, way in 1.30 m wide between the inner posts, free height 2.34 m. The kettle hangs beside the way in with 2.0 m free below it.
* **ORRA-0067_TeaHouse_Screen**: Slides along X inside the room, 0 to 0.66 m to its own side (left screen to the left, right one to the right).
* **ORRA-0068_PotteryShop_Front**: Shop bay with twelve brick-arched niches of pots, two brick display steps and a frieze of potsherds in a wave pattern. All ware is part of the mesh. The round-arched doorway on the right is 1.20 x 2.40 m and takes ORRA-0043.
* **ORRA-0069_ToolKiosk_Body**: Free-standing kiosk of 2.0 x 1.5 m for tool repairs: serving hatch with a ledge, tools on the back board, grindstone on the right side, door on the left (fixed shut), stove pipe. Closed shell, not enterable; the inside is only 0.7 m deep. Finished on all four sides.
* **ORRA-0069_ToolKiosk_Flap**: Turns about the X axis: 0 = shut, 100 degrees (Blender: -100) = open as a canopy, held by two ToolKiosk_FlapStay.
* **ORRA-0069_ToolKiosk_FlapStay**: Iron stay, 0.85 m, from the pin in the hatch jamb to the pin on the raised flap; hangs down inside when the hatch is shut.
* **ORRA-0070_CarpenterShop_Front**: Workshop front in timber framing: opening 3.12 x 2.42 m behind two pairs of folding doors, a lintel joined by a keyed scarf and a plank rack above it. Wall 0.20 m thick.
* **ORRA-0070_CarpenterShop_LeftFirst**: First leaf, hangs on the wall and turns outwards by 0 to 84 degrees; the second turns back by twice that angle. Left pair.
* **ORRA-0070_CarpenterShop_LeftSecond**: Second leaf, hangs on the `next_leaf` point of the first. Left pair.
* **ORRA-0070_CarpenterShop_RightFirst**: First leaf, hangs on the wall and turns outwards by 0 to 84 degrees; the second turns back by twice that angle. Right pair.
* **ORRA-0070_CarpenterShop_RightSecond**: Second leaf, hangs on the `next_leaf` point of the first. Right pair.
* **ORRA-0071_CoopCounter_Body**: Free-standing counter, 3.0 x 0.8 m, 1.00 m high, for inside a shop or under the market hall roof: panelled front, rope fender, brass metre let into the oiled top, hook beam with scoops, blank slate. Keeper's side with four drawers and four bins. The way through on the right is 0.70 m wide under the lift-up flap.
* **ORRA-0071_CoopCounter_Flap**: Turns about the Y axis: 0 = level, 100 degrees (Blender: -100) = up, leaning past the hinge.
* **ORRA-0072_VendorBooth_Hooped**: Free-standing booth, 2.6 x 1.6 m, 2.6 m high, that can be taken apart: posts on loose stones, bent hoops lashed to the plates, one canvas. Counter in front and on the left, way in from the right side, back wall with two shelves. Headroom inside 1.98 m at the plates, 2.4 m in the middle.
* **ORRA-0073_RetractAwning_Box**: Roller box of a wind-out awning, 3.0 m wide, with worm gear and hanging crank. The arms, the cloth and the valance are separate meshes. Out: arms at 62 degrees, cloth visible, reaches 1.00 m from the wall. In: arms at 0 degrees, RetractAwning_ClothOut hidden. Needs a flat wall 3.1 m wide with nothing in front of it from 0.8 m below to 0.2 m above the pivot; the README lists the fronts it fits.
* **ORRA-0073_RetractAwning_Arms**: Turns about the X axis: 0 = wound in, 62 degrees = out. Do not turn it further than 65.
* **ORRA-0073_RetractAwning_ClothOut**: Shown only while the awning is out. Cloth is modelled with thickness, both sides visible.
* **ORRA-0073_RetractAwning_Valance**: Hangs on the front bar and stays upright: follow the bar with its position only, do not turn it with the arms.
* **ORRA-0074_StripedAwning_Dome**: Fixed dome awning, 2.62 m wide, 0.87 m deep, 0.80 m high, striped cloth over an iron frame. Lower edge at least 2.35 m above the street. No moving parts; for a roller awning see ORRA-0073.
* **ORRA-0075_SignBracket_Timber**: Oak bracket for a hanging sign: wall post 1.12 m, arm 1.14 m, naturally grown brace, lead roof. Lower edge of a hanging board at least 2.2 m above the street. The board is separate and swings.
* **ORRA-0075_SignBracket_Board**: Swings about the Y axis (away from the wall), at most 12 degrees to each side. Both faces are blank for a painted sign or a decal.
* **ORRA-0076_StonePilaster_Mid**: Limestone pilaster, 0.41 m wide and 3.0 m high, with a sunk field. Place it on the joint of two shop bays (x = 0 of the next bay); the eight 4 m shop bays of this batch leave that strip free of doors and windows. The base covers the end of the wall base down to 0.30 m under the floor.
* **ORRA-0076_StonePilaster_Corner**: Corner form of the same order for the left end of a street front, 0.25 m along both walls. For the right end turn it by 90 degrees.
* **ORRA-0077_TileBorder_1m**: Border strip of four relief tiles between glazed edging, 1.00 x 0.26 m, 25 mm thick. The wave has a period of 0.50 m and runs through from strip to strip. For flat tiled walls use the material of ORRA-0466.
* **ORRA-0077_TileBorder_Corner**: Corner for an upper right corner of a frame; turn it in steps of 90 degrees for the others.
* **ORRA-0077_TileBorder_End**: End of a strip, right side; turn it by 180 degrees for the left side. The wave line rolls up into a curl.
* **ORRA-0078_NumberPlaque_Relief**: Stone frame, 0.42 x 0.32 m, with a domed glazed plaque set 3 cm deep: number 24 in raised lines. For other numbers use NumberPlaque_Blank with the loose number tiles of ORRA-0487.
* **ORRA-0078_NumberPlaque_Blank**: Same frame with a square sunk field, 19.7 x 15.7 cm inside the blue edging: room for two loose number tiles of ORRA-0487 (9.4 x 15 cm each).
* **ORRA-0079_DisplayShelf_Case**: Show case for the standard window opening of 1.00 x 1.30 m (sill 0.90 m) in any wall of 0.30 m: closed back, four stepped shelves, small lamp. Its glazed door and the goods are separate. For a projecting display window see ORRA-0049.
* **ORRA-0079_DisplayShelf_Door**: Opens to the street, 0 to 110 degrees (Blender: negative). Clear glass, Nanite off.
* **ORRA-0079_DisplayShelf_Goods**: Loose goods for the four shelves as one mesh: candlesticks, dish, cups, folded cloth, caskets, small jars. Leave it out for an empty case.
* **ORRA-0080_ShiftIndicator_Box**: Lamp box beside a shop door: the amber lens shows while the night shift is open, the sliding blind covers it by day. Put a small point light at the connection `light` when the blind is down. Fix it 1.70 m above the floor.
* **ORRA-0080_ShiftIndicator_Blind**: Slides along Z in the brass guides, 0.146 m from day (up, over the lens) to night (down).
* **ORRA-0221_FloorPanel_2m**: Floor panel 2 x 2 m, 0.19 m thick, for the ground floor on footings and for every upper storey. Its edge beams disappear in the wall plates of the storey below. Turn neighbours by 90 degrees to break up the boards: then the pivot moves to the next corner.
* **ORRA-0221_FloorPanel_Footing**: Footing for a raised timber floor: oak block on two stones, one under every grid point. Reaches 1.10 m below the floor, for ground 0.45 to 0.95 m lower.
* **ORRA-0222_FoundationTile_4m**: Stone plinth 4 x 4 m, 1.00 m deep, paved on top: finished floor and base for walls of this kit and of Batch_005 in one. All four sides are faced, so any side can lie open. Sink it until 0.15 to 0.6 m shows.
* **ORRA-0223_FoundationRamp_2m**: Ramp from the ground up to a floor 0.50 m higher: 2.00 m long, 2.00 m wide, slope 1 : 4 (14 degrees). Grip battens and wheel kerbs, 1.83 m clear between the kerbs. Two ramps side by side serve a gate of 4 m.
* **ORRA-0224_HalfWall_2m**: Half storey, 1.50 m high, weatherboarded, with a broad rail on top: pen, veranda parapet or the lower half of an open workshop front. Two of them make a full storey; one under a gable panel raises a roof by one step of the kit.
* **ORRA-0225_FullWall_2m**: Full storey, 3.00 m: upright boards with battens outside, open frame with girt and grown knee braces inside. Boards and battens run on from panel to panel. Put a CornerPost on corners, T joints and free ends.
* **ORRA-0225_CornerPost_3m**: Post 0.21 m square for the outer corner of two walls, for T joints and for the free end of a wall. It takes in the ends of both walls. Outer corners: as built for walls along +x and +y; turn it in steps of 90 degrees for the others.
* **ORRA-0225_CornerPost_1m5**: Post 0.21 m square for the outer corner of two walls, for T joints and for the free end of a wall. It takes in the ends of both walls. Outer corners: as built for walls along +x and +y; turn it in steps of 90 degrees for the others. Half storey, 1.50 m.
* **ORRA-0226_StoneWall_2m**: Full storey of field stone, 0.30 m thick, both faces laid stone by stone, with two courses of bond stones that go right through and double timber plates on top. Takes the same floors, gables and roofs as the timber walls. Close corners and free ends with StoneWall_CornerPier.
* **ORRA-0226_StoneWall_CornerPier**: Pier of dressed quoins, 0.35 m square, for corners, T joints and free ends of the stone wall. Also takes in the end of a timber wall that meets the stone wall.
* **ORRA-0227_WindowWall_2m**: Full storey with a window opening of 1.00 x 1.30 m, sill 0.90 m, the standard size of Batch_005: it takes the frames ORRA-0053, 0056, 0079. Two WindowWall_SlideShutter run in wooden rails outside and close it without glass; they stand far enough out to pass in front of a corner post. With ORRA-0053 leave the shutters off or its casements shut.
* **ORRA-0227_WindowWall_SlideShutter**: Sliding shutter leaf, 0.515 x 1.39 m. Two for each window: place them on slide_left and slide_right (closed) and push them 0.48 m outwards to open.
* **ORRA-0228_DoorwayWall_2m**: Full storey with a doorway of 1.12 x 2.24 m, the standard size of Batch_005. It takes the frame and leaf of ORRA-0041, or the two half leaves of this row, which hang outside on four pintles. Do not use both.
* **ORRA-0228_DoorwayWall_LowerLeaf**: Lower half of a stable door, hangs outside in front of the opening. Opens outwards by 0 to 170 degrees, with or without the upper half.
* **ORRA-0228_DoorwayWall_UpperLeaf**: Upper half of a stable door, hangs outside in front of the opening. Opens outwards by 0 to 170 degrees, alone for light and air.
* **ORRA-0229_GablePanel_2m**: Left half of a gable, 2.00 m long and 1.50 m high, slope 3 : 4 like the roof of this kit. The right half is the same piece mirrored (scale X = -1). Two halves close a house 4 m deep; for 8 m put HalfWall panels under the inner halves. The boards end in points that hang 8 cm over the wall below.
* **ORRA-0230_AngledCorner_Wall**: Diagonal wall over one grid square, 2.83 m long, with the two posts that turn the corner by 45 degrees each. Replaces the square corner of a house: the walls along x start at x = 2, those along y at y = 2. Floor of the cut square: AngledCorner_Floor.
* **ORRA-0230_AngledCorner_Floor**: Triangular floor for the square behind the angled wall. Also serves as the ceiling and as the floor above.
* **ORRA-0231_EaveExtension_2m**: Carries the roof 0.50 m out over the wall, with rafter tails, eave board and two curved struts that rest on the wall 0.80 m below the wall head. Lowest point 0.42 m below the wall head. Goes on every panel of an eave wall; the shakes run on into RoofPanel_2m.
* **ORRA-0231_RoofPanel_2m**: Roof panel over one grid square: 2.00 m along the eave, 2.00 m of depth, 1.50 m of rise. Rafters, boarding and split shakes. Repeats along the eave and up the slope. The other side of the roof is the same piece turned by 180 degrees. Every second course sticks out 5 cm and fits into the neighbour; close free ends with RoofVerge_Left and RoofVerge_Right.
* **ORRA-0231_RoofVerge_Left**: Overhang of the roof over the gable, 0.25 m, with a barge board: closes the left end of a row of RoofPanel_2m, as seen from the eave. Turned by 180 degrees it serves the back slope at the other end. Do not mirror it: the shakes would not fit into the panel.
* **ORRA-0231_RoofVerge_Right**: Overhang of the roof over the gable, 0.25 m, with a barge board: closes the right end of a row of RoofPanel_2m, as seen from the eave. Turned by 180 degrees it serves the back slope at the other end. Do not mirror it: the shakes would not fit into the panel.
* **ORRA-0231_RoofVerge_LeftEave**: The overhang beside EaveExtension_2m: closes the lower left corner of the roof. Turned by 180 degrees it serves the back.
* **ORRA-0231_RoofVerge_RightEave**: The overhang beside EaveExtension_2m: closes the lower right corner of the roof. Turned by 180 degrees it serves the back.
* **ORRA-0232_RidgeJoint_2m**: Joins two RoofPanel_2m at the ridge: ridge beam with a pegged halved joint under the rafters, filling between the decks, cap boards over the shakes, half-round log and yokes. Place it 1.50 m above the wall head for a house 4 m deep, 3.00 m for 8 m.
* **ORRA-0232_RidgeJoint_End**: Left end of the ridge over the gable overhang: cap, crossing barge boards and a post with a turned knob. Turn it by 180 degrees for the right end.
* **ORRA-0233_StairModule_2m**: Straight flight over one grid square: 2.00 m long, 1.00 m wide, 1.50 m of rise in nine steps of 16.7 cm, going 22.2 cm. The last step is level with the upper floor or with the foot of the next module: two modules climb a full storey over 4 m. The collision is a ramp.
* **ORRA-0233_StairModule_Rail**: Rail for the left side of StairModule_2m, hand height 1.07 m above the line of the steps; it stands outside the string. For the right side mirror it (scale X = -1) and place it at x = 1.00. Rails of stacked flights meet end to end.
* **ORRA-0233_StairModule_Landing**: Landing 2 x 1 m, half a storey high, for turning stairs: one flight arrives on the left half, the next leaves from the right half (turned by 180 degrees). Four posts of 1.50 m stand on the lower floor.
* **ORRA-0234_BalconyModule_2m**: Balcony over one grid length, 1.50 m deep, on three joists that run into the wall and two curved struts; repeats along the wall. Close the ends with BalconyModule_EndRail. Headroom under the struts 2.3 m at 1.0 m from the wall when the storey is 3.00 m.
* **ORRA-0234_BalconyModule_EndRail**: Side railing for the left end of a balcony. For the right end mirror it (scale X = -1) at x = 2.00 of the last module.
* **ORRA-0235_FenceSection_2m**: Board fence, 1.50 m high, 2.00 m from post to post. Boards alternate on both sides of the rails: it hides the yard and lets the wind through, and both sides look alike. Every section brings the post at its start; its rails go through the next post and are wedged there. End a run with FenceSection_EndPost. Posts reach 0.45 m into the ground.
* **ORRA-0235_FenceSection_EndPost**: Last post of a fence run and corner post: sections may start from it in any direction.
* **ORRA-0236_PerimeterWall_2m**: Free-standing dry stone wall, 1.50 m high, 0.46 m thick at the foot, both sides faced: two leaning faces, a row of bond stones, cover slabs and a coping of stones on edge. Goes 0.30 m into the ground. Ends and corners: PerimeterWall_EndPier.
* **ORRA-0236_PerimeterWall_EndPier**: Pier 0.58 m square, 1.75 m high, for ends and corners of the yard wall. Walls start and stop at its middle.
* **ORRA-0237_SettlementGate_4m**: Open gate for a yard or settlement: two shored posts, a cambered beam, a small shake roof and a blank name board. Takes two grid lengths (4.00 m) in a run of FenceSection or PerimeterWall; clear way 3.38 m wide and 2.65 m high under the board. No leaves on purpose.
* **ORRA-0238_WorkspaceBay_4m**: Roofed place for outdoor work, 4 x 3 m, open on three sides: work bench 3.5 m long with a leg vise and bench dogs, tool shelf below, peg rail and shelf on the back boards, duckboard, chopping block. Free height 2.3 m under the plates, 1.8 m beside the braces. Several bays stand in a row every 4 m. The rail and the shelf are empty for tools of Batch_012.
* **ORRA-0239_LeanToStore_2m**: Store against a wall, 2.00 m long and 1.50 m deep, 2.55 m high at the wall and 1.94 m under the front plate: raised slatted floor, shelf at 1.17 m, double plank roof with a lead flashing. Repeats every 2 m along the wall. The front hangs on two stone pads; the wall can be any wall of this kit or of Batch_005, 2.80 m of it must be free of windows above.
* **ORRA-0239_LeanToStore_Side**: Boarded left side of the store. For the right side mirror it (scale X = -1) at the end of the last bay.
* **ORRA-0239_LeanToStore_Firewood**: Stack of split logs with their bark for the lean-to store, 1.70 m wide, 0.36 m deep and about 0.85 m high. Fits on the slatted floor under the shelf, two deep.
* **ORRA-0240_LookoutDeck_2m**: Lookout over one grid square with its deck at 3.00 m, one storey: four posts on stones, cross braces on three sides, railing 1.05 m, an iron fork for a spyglass. The opening in front is 0.95 m wide. Way up: two StairModule_2m with LookoutDeck_StairTrestle, or LookoutDeck_Ladder. The ground square stays free to walk under, 2.79 m high.
* **ORRA-0240_LookoutDeck_StairTrestle**: Trestle under the joint of two free-standing StairModule_2m: place it 2.00 m from the foot of the lower flight.
* **ORRA-0240_LookoutDeck_Ladder**: Rung ladder, 76 degrees steep, stands 0.75 m in front of the deck and reaches 0.87 m above it as a hand hold. The game needs its own climbing code; without it use the stair.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BarkFissured | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimePlaster_Ochre | 4.0 | 2048 px | 0.9 x 0.72 x 0.5, everywhere |
| M_BM_LimePlaster_Rose | 4.0 | 2048 px | 0.86 x 0.64 x 0.56, everywhere |
| M_BM_LimePlaster_SeaGrey | 4.0 | 2048 px | 0.68 x 0.77 x 0.79, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RubbleMasonry | 4.0 | 2048 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_TernePlate | 2.0 | 2048 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 71 passed clean, 23 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0061_SailMerchant_Front: texel_density: M_BM_RopeFibre: 2.64x the density its 0.125 m tile implies
* ORRA-0061_SailMerchant_Glass: pivot: origin is 0.680 m outside the bounds
* ORRA-0062_ProvisionsStore_Glass: pivot: origin is 0.635 m outside the bounds
* ORRA-0064_Apothecary_Glass: pivot: origin is 0.740 m outside the bounds
* ORRA-0065_Tailor_Glass: pivot: origin is 0.630 m outside the bounds
* ORRA-0067_TeaHouse_Front: texel_density: M_BM_RopeFibre: 3.23x the density its 0.125 m tile implies
* ORRA-0067_TeaHouse_Screen: pivot: origin is 0.012 m outside the bounds
* ORRA-0070_CarpenterShop_LeftFirst: pivot: origin is 0.012 m outside the bounds
* ORRA-0070_CarpenterShop_LeftSecond: pivot: origin is 0.012 m outside the bounds
* ORRA-0070_CarpenterShop_RightFirst: pivot: origin is 0.012 m outside the bounds
* ORRA-0070_CarpenterShop_RightSecond: pivot: origin is 0.012 m outside the bounds
* ORRA-0071_CoopCounter_Body: texel_density: M_BM_TimberEndGrain: 0.377x the density its 0.5 m tile implies
* ORRA-0072_VendorBooth_Hooped: texel_density: M_BM_RopeFibre: 3.15x the density its 0.125 m tile implies
* ORRA-0073_RetractAwning_ClothOut: pivot: origin is 0.131 m outside the bounds
* ORRA-0074_StripedAwning_Dome: texel_density: M_BM_RopeFibre: 3.42x the density its 0.125 m tile implies
* ORRA-0079_DisplayShelf_Goods: pivot: origin is 0.142 m outside the bounds
* ORRA-0221_FloorPanel_Footing: pivot: origin is 0.187 m outside the bounds
* ORRA-0225_FullWall_2m: seam_x: all 14 open seam vertices lie within 1 mm of the opposite edge; 3 of 85 capped seam vertices are more than 1 mm from the opposite edge (worst 1146.9 mm): ends are closed, so a visible step, not a hole
* ORRA-0228_DoorwayWall_2m: seam_x: all 8 open seam vertices lie within 1 mm of the opposite edge; 3 of 79 capped seam vertices are more than 1 mm from the opposite edge (worst 718.8 mm): ends are closed, so a visible step, not a hole
* ORRA-0230_AngledCorner_Floor: pivot: origin is 0.015 m outside the bounds
* ORRA-0231_RoofPanel_2m: pivot: origin is 0.010 m outside the bounds
* ORRA-0233_StairModule_Rail: pivot: origin is 0.076 m outside the bounds
* ORRA-0239_LeanToStore_Side: pivot: origin is 0.060 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Tests of the finished FBX files

The tests are part of the folder and can be repeated: `python fit_test.py`, `python snap_test.py`, `python kit_test.py` (they need `bpy`, Batch_008 and `tools/` beside this folder). Reports:
`validation/fit_report.json`, `validation/snap_report.json`, `validation/kit_report.json`.

### Shopfronts

* **Moving parts:** all 23 movements of the table above run free of the fixed part. Some ranges are shorter than you might expect because the longer way hits something; the table shows the tested range.
* **Shop bays:** every bay lies between x = 0 and 4.00 m and ends at a wall head of 2.991 to 3.002 m.
* **Doors of Batch_008:** 0041 in the doorway of 0066 and 0043 in 0068 fit, and both leaves swing free from 0 to 100 degrees.
* **Show case 0079 in a window opening of Batch_005:** 4 mm of play left and right, 15 mm above, bedded 3.5 mm into the sill. **0063** overlaps the wall face by design and hides the edge of the opening.
* **Pilasters** meet only the wall base, the ends of cornices and the canopy of the tea house, as described above.
* **Faces turned the wrong way:** none, by the orientation test.
* **Loose parts** (`loose_parts.py`): what it still names is meant to be so: joints up to 6 mm between boards and stones, the vent grille and the flashing of 0063 and the arm pivots of 0073,
  which sit on the house wall, goods that stand on shelves, and panes in their rebates.
* **Walking** (`validation/walk_report.json`): 0067 passes. **0062 is marked FAIL.** The tool wants at least 0.60 m2 of floor that a body 0.72 m wide can cover. The porch is only 1 m deep and narrows
  towards the doors. On the visible mesh the body covers 0.62 m2, on the collision hulls 0.57 m2. It gets right up to the doors on both. The threshold was not changed to make the test pass.
* **Light through joints:** a scan with straight rays found bright slits of 1 to 7 mm between boards and frames of 25 meshes. They now have thin tongues inside the joint, put in by `seal` in
  `kit_shop.py`. Seen at a slant, joints may still show a point of light. Gaps left on purpose: under the curtain and the counters, and between hood and wall lead of 0063.

### Construction kit, tested as assembled buildings

The three buildings of the pictures `_assembly_kit_house`, `_assembly_kit_upper` and `_assembly_kit_yard` (180 pieces) are put together from the finished files and tested as a whole:

* **Joints:** the ends of timber walls, balconies, store and ridge lie exactly on the grid, floor panels 0.6 mm inside it, stones within 6 mm. Wall heads stop 4 to 5 mm under the next floor. The stair keeps
  9.5 mm of play on each side, and its last step lies 9 mm under the floor above.
* **Flicker:** no two visible faces of neighbouring pieces lie in one plane (limit 0.4 mm).
* **Light:** 12,000 rays from inside each of the two houses: none gets out except through windows and doors.
* **Doors and shutters** move through their range without touching the wall. The only contact is the bolt in its keeper.
* **Walking,** with the doors open: up the ramp into the house (15.1 of 24 m2 reached, 14.5 on the hulls), up two stair modules to the balcony and into the upper storey (9.2 and 8.7 of 16 m2), through the
  gate, into the work bay, and up to the lookout deck. The body is 0.72 m wide, so it never covers the strip along the walls.

## Known weak points

* Nothing here has been seen in Unreal.
* The kit has no inner walls, no ceiling lining and no chimney. Walls show their frame on the inside.
* The kit roofs in this folder work with gables only. Hip, valley and the roofs over the cut corners 0730, 0230 and 1230 are in Batch_075.
* The kit repeats every 2 m. Two equal panels side by side show the same boards; turn or mix panel types on long walls.
* Several rows of the kit need a companion to look finished: corner posts at the wall ends, verges and `RidgeJoint_End` at the gables, end posts at fences and yard walls.
* 0238 and 0239 are open to the weather side. 0239 stands against a wall and has no back.
* There is no room behind the shop windows. See "Glass and light".
* 0062: the doors stop at 75 degrees, because the porch windows stand close to them.
* 0066: the open flaps reach 1.35 m out over the street, with their lower edge 2.16 m above the shop floor (2.31 m above the street).
* 0073: the arms turn about their lower end, the cloth is one flat sheet. Rolling in needs an animation or a switch between `ClothOut` shown and hidden.
* 0074 cannot be folded in. The seams run over the hoops, but the cloth has no wrinkles.
* 0078 always shows 24. Use the blank form with loose numbers for other houses.
* Goods in windows and on shelves are part of the front and always the same. Two shops of the same kind in one street will look alike.
* The collision of the fronts is made of boxes. It does not follow mouldings, brackets or goods.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* `0061`, `0064`, `0065` (fronts), `0068_PotteryShop_Front` (back of the brick arch), `0069_ToolKiosk_Body` (feet and ends of the metal roof rolls, stove pipe) and `0226_StoneWall_CornerPier`: open ends closed, faces in one plane separated. Sizes of 0064 change by less than 1 mm; origin, connection points, collision and material names are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0077_TileBorder_End`, `0227_WindowWall_SlideShutter`, both leaves of `0228_DoorwayWall` and `0230_AngledCorner_Floor`: faces that lay in the same plane and could flicker are now 0.5 to 2 mm apart. `0232_RidgeJoint_2m` and `0232_RidgeJoint_End`: on the two ridge boards, the grain of the wood now runs along the board, before it ran across it. Origin, connection points, collision and material names are unchanged.
* Parts that hung free in the air now touch what carries them: three shelves of `0062_ProvisionsStore_Front` (14 and 24 mm) and the wall plate of `0239_LeanToStore_2m`; its lead flashing follows the wall down to the roof. Origin, module size, connection points, collision and material names are unchanged.
