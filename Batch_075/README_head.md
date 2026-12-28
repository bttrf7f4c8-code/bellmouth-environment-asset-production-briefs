# Batch_075 - Construction kit completions

21 meshes that the settlement construction kit (`ORRA-0221` to `0240` and their versions, Batch_018, 034 and 055) lacked for two kinds of real houses: **L-shaped houses**, which need a valley in the roof, and **hipped houses**, which have no gables. With them come roofs for the cut-off corners, inner walls with a door, a floor with an opening for a stair one can walk up, and two end rails with a way through.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the kit piece it belongs to.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

All pieces stand on the grid of the kit: 2.00 m in plan, 3.00 m from floor to floor, roof 3 up on 4 along, turns in steps of 90 degrees. Yaw is given for Blender; **in Unreal it has the opposite sign**. "Mirror" means Scale X = -1.

## 1. Hip and valley (`0231`, `0232`)
Put all pieces of one hip or valley at the grid point of the wall corner, at the height of the wall head.

| Piece | For | Place (corner of the house at 0, 0; walls along +x and +y) |
|---|---|---|
| `RoofPanel_HipLeft` | half panel, hip on its left side | (0, 0), yaw 0 |
| `RoofPanel_HipRight` | half panel, hip on its right side | (0, 2), yaw -90 |
| `RidgeJoint_Hip` | hip rafter below, cap boards, log and yokes above | (0, 0), yaw 0 |
| `EaveExtension_HipCorner` | corner of the eave with a strut | (0, 0), yaw 0 |

| Piece | For | Place (inner corner at 0, 0; one wall comes from -x, the other goes to -y) |
|---|---|---|
| `RoofPanel_ValleyRight` | half panel, valley on its right side | (0, 0), yaw 0 |
| `RoofPanel_ValleyLeft` | half panel, valley on its left side | (0, 2), yaw -90 |
| `RoofPanel_ValleyGutter` | valley rafter and lead gutter | (0, 0), yaw 0 |
| `EaveExtension_ValleyCorner_2m` | eave of both walls, 2.00 m on each side | (0, 0), yaw 0 |

* **Left and right are seen from outside, from the eave.** Do not mirror roof panels: every second course of shakes sticks out 5 cm and fits only into the true neighbour.
* Where a hip or valley ends, `RidgeJoint_2m` begins at the same point. No extra piece is needed where two hips and a ridge, or a hip, a valley and two ridges meet.
* For a house 8 m deep set a second row of the same pieces 2.00 m further in and 1.50 m higher.
* At the inner corner of the walls stands the ordinary `CornerPost_3m`, at the grid point, yaw 0.

## 2. Roofs over cut corners (`0730`, `0230`, `1230`)
`RoofCorner_Cut1m`, `RoofCorner_Cut2m`, `RoofCorner_Cut4m`: place them at the origin and with the yaw of the angled corner below, one storey higher. Each brings its eave, its hips and its caps with it. The slope over the slanting wall is steeper (46.7 degrees) so that eave and ridge stay level.

| Piece | Fills | Next to it |
|---|---|---|
| `RoofCorner_Cut1m` | 2 x 2 m | ordinary panels from the next grid line; `RidgeJoint_Hip` and hip panels one row up |
| `RoofCorner_Cut2m` | 2 x 2 m | the same |
| `RoofCorner_Cut4m` | 4 x 4 m, 3.00 m high | two rows of panels; a house 8 m deep. The eave leaves room for the bay window of `1230` |

These corners belong to **hipped roofs**. Under a gable they do not fit.

## 3. Inner walls (`0225`, `0228`)
| Piece | Length | From |
|---|---|---|
| `InnerWall_184`, `InnerDoorWall_184` | 0.16 to 2.00 m | a timber outer wall |
| `InnerWall_170`, `InnerDoorWall_170` | 0.30 to 2.00 m | a stone outer wall |
| `InnerWall_200` | 0 to 2.00 m | another inner wall |
| `InnerDoorLeaf` | 0.90 x 2.07 m | hangs on the point `hinge` of a door wall |

* **The middle of the wall lies on the grid line**, not its face as with outer walls. The wall is 0.16 m thick and finished on both sides.
* A house 4 m deep takes two pieces, the second one mirrored. 6 m and more: `InnerWall_200` in between.
* The wall is 2.95 m high, the plate on top goes just under the floor boards of the next storey.
* The door opens towards -Y of the wall (Blender axes), 0 to 165 degrees. It is 0.86 m wide in the clear when open. Turn the wall by 180 degrees, not the leaf, if it has to open the other way. In a mirrored wall mirror the leaf as well.
* Keep the door away from a stair foot and from the swing of an outer door.

## 4. Stair well (`0221`)
`FloorPanel_StairWell_Long`: floor of 2 x 4 m with an opening of 1.19 x 3.50 m, and `FloorPanel_StairWell_LongGuard`, a rail round three sides, at the same origin. The stair is made of pieces the kit already has, measured from the origin of the floor:

| Piece | Place | Yaw |
|---|---|---|
| `StairModule_2m`, first flight | (0.50, 0, -3.00) | 0 |
| `StairModule_2m`, second flight | (0.50, 2.00, -1.50) | 0 |
| `StairModule_Rail`, left | as each flight | 0 |
| `StairModule_Rail`, right, mirrored | x = 1.50, else as each flight | 0 |

The stair arrives at the edge y = 4.00: an ordinary floor panel has to follow there. The older `FloorPanel_StairWell_4m` (`1221`) stays the piece for the steep ship's stair.

## 5. End rails with a way through (`0234`, `1234`)
`BalconyModule_EndRailOpen` for the timber balcony 1.50 m deep, `BalconyModule_GalleryEndOpen` for the iron gallery 2.00 m deep. The way through is 1.00 m wide and lies next to the wall, as wide as `StairModule_2m`. Left end as built, right end mirrored.

