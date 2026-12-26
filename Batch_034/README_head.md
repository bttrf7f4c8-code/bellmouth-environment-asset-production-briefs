# Batch_034 - Settlement construction kit: half-bay and double-width pieces

Catalog rows **ORRA-0721 to ORRA-0740** (variant V2, half-bay compact) and **ORRA-1221 to ORRA-1240** (variant V3, double-width): 40 rows, 62 meshes. They extend the 2 m kit `ORRA-0221` to `0240` (Batch_018) and
stand on the same grid. With them a wall can have any length in whole metres, and long walls need fewer pieces.

No piece is a stretched copy of a 2 m piece. The half-bay set answers "what fits in one metre": a slit window, a lamp niche, a steep ship's stair, a one-person balcony, a stile over the yard wall, a mast lookout. The
double-width set answers "what does a workshop town need four or eight metres for": a green iron window wall, a sliding door for carts, a relieving arch, a bay-window corner, a gallery on posts, a hall with a crane rail.
The green iron, the cast posts with arched brackets and the pale limestone follow the project owner's concept pictures.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## Grid (same as Batch_018)
| What | Value |
|---|---|
| Grid in plan | 2.00 m; half-bay pieces take 1.00 m, double-width pieces 4.00 or 8.00 m. `1` to `4` metres can follow each other in any order |
| Storey, half storey | 3.00 m, 1.50 m |
| Outer wall face | on the grid line, y = 0 of the piece; the body lies behind it (timber 0.16 m, stone 0.30 m, iron 0.18 m) |
| Floors | walking surface at z = 0, body down to -0.19 m (`1221`: -0.25 m under the trimmers) |
| Roof pitch | 3 : 4. One grid square of depth climbs 1.50 m |
| Ground | 0.50 m below the floor on footings and beside ramps; 1.00 m below on the cellar plinth `1222`; 0 beside foundation tiles set flush |
| Front | -Y (Unreal +Y). Right wall: turn by +90 degrees, back 180, left -90; in Unreal with the opposite sign |

## Which piece replaces what
| Row | Width | Goes in place of | What is different |
|---|---|---|---|
| `0721` hatch floor, `1221` stairwell floor | 1 x 2 m, 4 x 4 m | half a `FloorPanel_2m`, four of them | hatch 0.62 x 0.64 m with lid; stairwell of 1 x 2 m with a guard rail |
| `0722`, `1222` plinths | 2 x 2 m, 8 x 4 m | `FoundationTile_4m` | air grilles; cellar windows and a cellar door |
| `0723`, `1223` ramps | 1 m, 4 m | `FoundationRamp_2m` | planks with a pipe rail; cobbles with two wheel tracks. Both go down 0.50 m |
| `0724`, `1224` half walls | 1 m, 4 m | `HalfWall_2m` | crossed laths; stone wall with a bench on the inside |
| `0725`, `1225` full walls | 1 m, 4 m | `FullWall_2m` | diagonal boards; timber frame with plaster fields |
| `0726`, `1226` stone walls | 1 m, 4 m | `StoneWall_2m` | lamp niche; relieving arch with herringbone brick and a buttress |
| `0727`, `1227` window walls | 1 m, 4 m | `WindowWall_2m` | slit window with one shutter; green iron and glass on a brick base |
| `0728`, `1228` door walls | 1 m, 4 m | `DoorwayWall_2m` | door 0.80 x 2.10 m; sliding doors 2.24 x 2.42 m |
| `0729`, `1229` gables | 1 m, 4 m | `GablePanel_2m` | two pieces of 1 m make one half; the whole gable in one piece with loft door and hoist beam |
| `0730`, `1230` cut corners | 1 x 1 m, 4 x 4 m | `AngledCorner_Wall` | small bevel; diagonal wall with a bay window |
| `0731`, `1231` eaves and roof | 1 m, 4 m | `EaveExtension_2m`, `RoofPanel_2m` | boxed eave with bracket; veranda roof with copper gutter; roof panel with rooflight |
| `0732`, `1232` ridges | 1 m, 4 m | `RidgeJoint_2m` | smoke vent; glazed lantern |
| `0733`, `1233` stairs | 1 m, 2 m | `StairModule_2m` | steep ship's stair for a whole storey; wide stone stair, 1.50 m high |
| `0734`, `1234` balconies | 1 m, 4 m | `BalconyModule_2m` | one-person iron balcony; gallery 2 m deep on posts |
| `0735`, `1235` fences | 1 m, 4 m | `FenceSection_2m` | garden gate with hoop; woven wattle with a bench-high prop |
| `0736`, `1236` yard walls | 1 m, 4 m | `PerimeterWall_2m` | stile; low wall with green iron railing |
| `0737`, `1237` gates | 2 m, 8 m | `SettlementGate_4m` | roofed gate for people; truss gate 6.35 x 4.20 m clear |
| `0738`, `1238` work bays | 2 m, 8 m | `WorkspaceBay_4m` | one workplace with grindstone; hall with cast posts, crane rail and trolley |
| `0739`, `1239` stores | 1 m, 4 m | `LeanToStore_2m` | tool closet with leaves; cart shed with two arches |
| `0740`, `1240` lookouts | 1 x 1 m, 4 x 4 m | `LookoutDeck_2m` | mast lookout; watch house with a hipped roof |

## Building with it
* **Corners, verges, gable ends** still come from Batch_018: `CornerPost_3m`, `StoneWall_CornerPier`, `RoofVerge_*`, `RidgeJoint_End`.
* **A house of odd length** (`previews/_assembly_cottage.png`): 2 + 2 + 1 m floors, walls, roof panels and eaves, with `RidgeJoint_SmokeVent_1m` between two `RidgeJoint_2m`.
* **Half gable from 1 m pieces:** `GableTip_1m` at the eave, `GableUpper_1m` one metre further; mirror both (scale X = -1) for the other half.
* **`1228` sliding leaves** need 0.35 m of free wall beside the piece when open.
* **`1231` veranda roof** goes in place of an eave, not over one. Its ends are finished, so ordinary eaves can follow on both sides.
* **`1234` gallery:** the piece brings the post at its start; add `BalconyModule_GalleryPost` at the end of the last one and `BalconyModule_GalleryEnd` where the gallery stops.
* **`1233` wide stair:** two flights make a storey; put `StairModule_WideBase` under the second one, a stone block with a passage.
* **`1238` hall bays** end exactly on the grid, so the roof runs on. Finish both ends of the row with `WorkspaceBay_HallVerge` (left end at the origin of the first bay, right end at (8, 4, 0) of the last one, turned by 180 degrees).
* **`1239` cart shed** is 3.57 m high at the back: put it against two storeys or a gable.

## Moving parts
| Part | Axis | Range |
|---|---|---|
| `FloorPanel_HatchLid` | X, along the hinge edge | 0 to -100 degrees |
| `SlitWindowWall_Leaf`, `GablePanel_LoftDoor`, `FenceSection_GardenGateLeaf` | vertical, left | 0 to -100 |
| `FoundationTile_CellarDoor` | vertical, left | 0 to -80 (at 85 degrees it rubs on the stone of the hatchway) |
| `DoorwayWall_Leaf_1m` | vertical, left | 0 to -120 |
| `ToolCloset_Leaf` | vertical, left | 0 to -155 |
| `IronWindowWall_Sash` | vertical, left | 0 to -80 |
| `DoorwayWall_SlidingLeaf`, two pieces (second mirrored) | slides along X | 0 to 0.97 m, up to the stop on the rail |
| `WorkspaceBay_CraneTrolley` | slides along X | 0.3 to 7.7 m, across bays without a stop |
