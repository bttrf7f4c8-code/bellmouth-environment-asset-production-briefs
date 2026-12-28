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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0721_FloorPanel_Hatch_1m | primary | 1 x 1.99 x 0.19 | 1 x 2 x 3 | 3,742 | 4 | corner of the panel, walking surface |
| ORRA-0721_FloorPanel_HatchLid | companion | 0.61 x 0.63 x 0.08 | one-off | 1,970 | 1 | middle of the hinge edge, walking surface |
| ORRA-0722_FoundationTile_2m | primary | 2 x 2 x 1.01 | 2 x 2 x 3 | 9,844 | 1 | corner of the tile, walking surface |
| ORRA-0723_BarrowRamp_1m | primary | 0.95 x 2.08 x 1.55 | 1 x 2 x 0.5 | 3,810 | 2 | left end of the upper edge, level with the floor it leads to |
| ORRA-0724_HalfWall_Lattice_1m | primary | 1 x 0.21 x 1.51 | 1 x 0 x 1.5 | 2,304 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-0725_FullWall_Diagonal_1m | primary | 1 x 0.17 x 3 | 1 x 0 x 3 | 3,270 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-0726_StoneWall_LampNiche_1m | primary | 1.01 x 0.34 x 3 | 1 x 0 x 3 | 9,064 | 5 | outer wall face on the grid line, left end, floor level |
| ORRA-0727_SlitWindowWall_1m | primary | 1 x 0.3 x 3 | 1 x 0 x 3 | 9,332 | 4 | outer wall face on the grid line, left end, floor level |
| ORRA-0727_SlitWindowWall_Leaf | companion | 0.47 x 0.07 x 1.29 | one-off | 2,508 | 1 | hinge line on the left, lower edge |
| ORRA-0728_DoorwayWall_1m | primary | 1 x 0.17 x 3 | 1 x 0 x 3 | 1,850 | 3 | outer wall face on the grid line, left end, floor level |
| ORRA-0728_DoorwayWall_Leaf_1m | companion | 0.81 x 0.09 x 2.1 | one-off | 2,124 | 1 | hinge line on the left, lower edge |
| ORRA-0729_GableTip_1m | primary | 1 x 0.15 x 0.8 | 1 x 0 x 0.75 | 356 | 1 | outer wall face, lower left corner, on the wall head |
| ORRA-0729_GableUpper_1m | companion | 1 x 0.18 x 1.55 | 1 x 0 x 1.5 | 1,334 | 1 | outer wall face, lower left corner, on the wall head |
| ORRA-0730_AngledCorner_Small | primary | 1.22 x 1.21 x 3 | 1 x 1 x 3 | 4,184 | 1 | grid point of the outer corner that is cut off, floor level |
| ORRA-0730_AngledCorner_SmallFloor | companion | 1 x 1 x 0.19 | 1 x 1 x 3 | 396 | 1 | grid point of the cut-off corner, walking surface |
| ORRA-0731_EaveExtension_Boxed_1m | primary | 1.1 x 0.89 x 1.24 | 1 x 0 x 0 | 1,714 | 1 | outer edge of the wall head, left end |
| ORRA-0731_RoofPanel_1m | companion | 1.1 x 2.1 x 1.62 | 1 x 2 x 1.5 | 2,736 | 1 | outer edge of the wall head, left end |
| ORRA-0732_RidgeJoint_SmokeVent_1m | primary | 1 x 0.68 x 0.9 | 1 x 0 x 0 | 2,788 | 2 | ridge line where the undersides of both roof planes meet |
| ORRA-0733_StairModule_Steep_1m | primary | 0.84 x 2.03 x 3.98 | 1 x 2 x 3 | 4,194 | 14 | left end of the foot, lower floor |
| ORRA-0734_BalconyModule_Iron_1m | primary | 1 x 0.9 x 1.98 | 1 x 0 x 3 | 9,510 | 6 | wall face at the grid point, walking surface level with the floor behind |
| ORRA-0735_FenceSection_GardenGate_1m | primary | 1.17 x 0.35 x 2.7 | 1 x 0 x 0 | 2,108 | 3 | middle of the first post, ground level |
| ORRA-0735_FenceSection_GardenGateLeaf | companion | 0.87 x 0.07 x 1.35 | one-off | 1,148 | 1 | hinge line on the left, at the lower hinge |
| ORRA-0736_PerimeterWall_Stile_1m | primary | 1.01 x 1.17 x 2.46 | 1 x 0 x 0 | 5,276 | 5 | middle of the wall on the ground line, left end |
| ORRA-0737_SettlementGate_Lych_2m | primary | 2.57 x 2.08 x 3.74 | 2 x 0 x 0 | 11,556 | 10 | ground level, left grid point of the opening |
| ORRA-0738_WorkspaceBay_Stall_2m | primary | 2.24 x 2.58 x 3.08 | 2 x 0 x 0 | 11,470 | 8 | ground level, front left corner of the plan |
| ORRA-0739_ToolCloset_1m | primary | 1.13 x 0.96 x 2.54 | 1 x 0 x 0 | 4,954 | 6 | wall face at the grid point, ground level |
| ORRA-0739_ToolCloset_Leaf | companion | 0.43 x 0.08 x 1.86 | one-off | 1,252 | 1 | hinge line on the left, lower edge |
| ORRA-0740_LookoutDeck_Mast_1m | primary | 1.29 x 1.29 x 5.56 | 1 x 1 x 3 | 9,200 | 9 | ground level, front left corner of the plan |
| ORRA-1221_FloorPanel_StairWell_4m | primary | 4 x 3.99 x 0.26 | 4 x 4 x 3 | 16,630 | 4 | corner of the panel, walking surface |
| ORRA-1221_FloorPanel_StairWellGuard | companion | 1.16 x 2.06 x 1.1 | one-off | 4,046 | 3 | same corner as FloorPanel_StairWell_4m |
| ORRA-1222_FoundationTile_Cellar_8m | primary | 8.02 x 4.11 x 1.04 | 8 x 4 x 3 | 32,692 | 4 | corner of the tile, walking surface |
| ORRA-1222_FoundationTile_CellarDoor | companion | 0.55 x 0.09 x 0.59 | one-off | 1,036 | 1 | hinge line on the left, lower edge |
| ORRA-1223_CartRamp_4m | primary | 4 x 4.01 x 1 | 4 x 4 x 0.5 | 66,012 | 5 | left end of the upper edge, level with the floor it leads to |
| ORRA-1224_HalfWall_Bench_4m | primary | 4.01 x 0.7 x 1.51 | 4 x 0 x 1.5 | 12,108 | 3 | outer wall face on the grid line, left end, floor level |
| ORRA-1225_FullWall_Frame_4m | primary | 4 x 0.17 x 3 | 4 x 0 x 3 | 4,680 | 1 | outer wall face on the grid line, left end, floor level |
| ORRA-1226_StoneWall_Arch_4m | primary | 4.01 x 0.71 x 3 | 4 x 0 x 3 | 25,728 | 3 | outer wall face on the grid line, left end, floor level |
| ORRA-1227_IronWindowWall_4m | primary | 4 x 0.24 x 3 | 4 x 0 x 3 | 26,912 | 7 | outer wall face on the grid line, left end, floor level |
| ORRA-1227_IronWindowWall_Glass | companion | 3.73 x 0.01 x 1.76 | one-off | 480 | 1 | same origin as IronWindowWall_4m |
| ORRA-1227_IronWindowWall_Sash | companion | 0.84 x 0.07 x 1.02 | one-off | 864 | 1 | hinge line on the left, lower edge |
| ORRA-1228_DoorwayWall_Sliding_4m | primary | 4 x 0.36 x 3 | 4 x 0 x 3 | 5,627 | 4 | outer wall face on the grid line, left end, floor level |
| ORRA-1228_DoorwayWall_SlidingLeaf | companion | 1.15 x 0.1 x 2.62 | one-off | 2,476 | 1 | lower left corner of the wheels' path: top edge of the rail, left edge of the leaf |
| ORRA-1229_GablePanel_Loft_4m | primary | 4 x 1.33 x 1.59 | 4 x 0 x 1.5 | 4,044 | 3 | outer wall face, lower left corner, on the wall head |
| ORRA-1229_GablePanel_LoftDoor | companion | 0.78 x 0.08 x 0.92 | one-off | 1,292 | 1 | hinge line on the left, lower edge |
| ORRA-1230_AngledCorner_BayWindow | primary | 4.21 x 4.22 x 3 | 4 x 4 x 3 | 12,854 | 6 | grid point of the outer corner that is cut off, floor level |
| ORRA-1230_AngledCorner_BayGlass | companion | 1.37 x 1.37 x 1.42 | one-off | 288 | 1 | same origin as AngledCorner_BayWindow |
| ORRA-1230_AngledCorner_BayFloor | companion | 4 x 4 x 0.22 | 4 x 4 x 3 | 1,526 | 1 | grid point of the cut-off corner, walking surface |
| ORRA-1231_EaveExtension_Veranda_4m | primary | 4.1 x 1.5 x 1.73 | 4 x 0 x 0 | 9,468 | 4 | outer edge of the wall head, left end |
| ORRA-1231_RoofPanel_Skylight_4m | companion | 4.1 x 2.1 x 1.63 | 4 x 2 x 1.5 | 10,472 | 2 | outer edge of the wall head, left end |
| ORRA-1232_RidgeJoint_Lantern_4m | primary | 4 x 1.34 x 1.44 | 4 x 0 x 0 | 8,036 | 2 | ridge line where the undersides of both roof planes meet |
| ORRA-1233_StairModule_Wide_2m | primary | 2.01 x 2.09 x 2.8 | 2 x 2 x 1.5 | 10,032 | 8 | left end of the foot, lower floor |
| ORRA-1233_StairModule_WideBase | companion | 2.04 x 2 x 1.62 | 2 x 2 x 1.5 | 12,780 | 5 | left end of the foot, ground level |
| ORRA-1234_BalconyModule_Gallery_4m | primary | 4.12 x 2 x 4.2 | 4 x 0 x 3 | 19,324 | 4 | wall face at the grid point, walking surface level with the floor behind |
| ORRA-1234_BalconyModule_GalleryEnd | companion | 0.06 x 1.95 x 1.05 | one-off | 4,176 | 1 | wall face at the end of the gallery, walking surface |
| ORRA-1234_BalconyModule_GalleryPost | companion | 0.23 x 0.28 x 4.2 | one-off | 832 | 1 | foot of the post |
| ORRA-1235_FenceSection_Wattle_4m | primary | 4.06 x 0.9 x 1.79 | 4 x 0 x 0 | 36,764 | 3 | middle of the first post, ground level |
| ORRA-1236_PerimeterWall_Railing_4m | primary | 4.01 x 0.59 x 2.35 | 4 x 0 x 0 | 17,820 | 7 | middle of the wall on the ground line, left end |
| ORRA-1237_SettlementGate_Truss_8m | primary | 8.43 x 1.77 x 6.33 | 8 x 0 x 0 | 39,760 | 9 | ground level, left grid point of the opening |
| ORRA-1238_WorkspaceBay_Hall_8m | primary | 8.23 x 4.94 x 5.51 | 8 x 0 x 0 | 56,362 | 12 | ground level, front left corner of the plan |
| ORRA-1238_WorkspaceBay_HallVerge | companion | 0.25 x 4.96 x 2.41 | one-off | 2,948 | 2 | same origin as WorkspaceBay_Hall_8m |
| ORRA-1238_WorkspaceBay_CraneTrolley | companion | 0.26 x 0.19 x 2.2 | one-off | 14,376 | 2 | middle of the lower flange of the crane rail |
| ORRA-1239_CartShed_4m | primary | 4.09 x 2.96 x 3.79 | 4 x 0 x 0 | 31,113 | 6 | wall face at the grid point, ground level |
| ORRA-1240_LookoutDeck_Roofed_4m | primary | 4.98 x 4.98 x 9.08 | 4 x 4 x 3 | 48,796 | 12 | ground level, front left corner of the plan |

### Notes per asset

* **ORRA-0721_FloorPanel_Hatch_1m**: Floor panel 1 x 2 m with a hatch of 0.62 x 0.64 m for goods, cable or a rope ladder. Two of them take the place of one FloorPanel_2m. Same thickness and edge beams. Without the lid a player cannot fall through: the hole is narrower than the capsule.
* **ORRA-0721_FloorPanel_HatchLid**: Lid of the hatch, flush with the boards, with a ring that lies in a plate. Place it on hatch; it opens upwards round X by 0 to -100 degrees.
* **ORRA-0722_FoundationTile_2m**: Plinth of one grid square, 1.00 m deep, for porches, stair feet and single posts. Kerb of limestone, brick in basket weave inside, two iron air grilles (front and left side). Same kerb and courses as FoundationTile_4m.
* **ORRA-0723_BarrowRamp_1m**: Ramp for one person with a barrow: three planks along the run on bearers and four posts, 0.79 m clear, a green pipe rail on the left (mirror it for the right). Height 0.50 m over 2.00 m like FoundationRamp_2m.
* **ORRA-0724_HalfWall_Lattice_1m**: Half storey, 1.00 m long: boards below, crossed laths above. Lets light and wind through, carries climbers. Same broad rail as HalfWall_2m, so both run in one line.
* **ORRA-0725_FullWall_Diagonal_1m**: Full storey, 1.00 m long. The boards lie at 45 degrees in two fields and stiffen the wall, so the panel goes well at the end of a run and beside doors.
* **ORRA-0726_StoneWall_LampNiche_1m**: Stone wall, 1.00 m long, with a dressed niche of 0.40 x 0.52 m and 0.20 m depth at eye height for a lamp or a small thing. Inside the wall is whole. Courses and wall plates run on into StoneWall_2m.
* **ORRA-0727_SlitWindowWall_1m**: Weatherboarded storey, 1.00 m long, with a tall slit window of 0.44 x 1.30 m, sill at 0.90 m like WindowWall_2m. Goes with the louvred leaf of this row.
* **ORRA-0727_SlitWindowWall_Leaf**: Louvred leaf in the green of the concept pictures, 0.46 x 1.29 m. Place it on hinge of the wall; it opens outwards by 0 to 170 degrees.
* **ORRA-0728_DoorwayWall_1m**: Doorway over half a grid length: clear 0.80 x 2.15 m between two posts under a bent lintel, laths above for light. One person at a time; no carts. The leaf of this row hangs on the left post.
* **ORRA-0728_DoorwayWall_Leaf_1m**: Plank door 0.79 x 2.10 m on two long strap hinges. Opens outwards by 0 to 120 degrees.
* **ORRA-0729_GableTip_1m**: The low outer metre of a gable, 1.00 m long and 0.75 m high, slope 3 : 4. Two of them, one mirrored, close a roof over a house 2 m deep. With GableUpper_1m behind it, it makes the half gable of GablePanel_2m in weatherboards.
* **ORRA-0729_GableUpper_1m**: The upper metre of a half gable: 0.75 m high on the left, 1.50 m at the ridge, with a round air hole behind slats. Place it at x = 1.00 of the tip.
* **ORRA-0730_AngledCorner_Small**: Corner of a house cut off by one metre, 1.41 m wide, so that carts get round it: stone up to 0.96 m, timber above, an iron arm for a lamp. The walls along x start at x = 1, those along y at y = 1.
* **ORRA-0730_AngledCorner_SmallFloor**: Triangular floor of 1 m behind the small angled corner.
* **ORRA-0731_EaveExtension_Boxed_1m**: Eave of 0.50 m over one metre of wall: boxed in underneath, toothed eave board, one sawn bracket that reaches 0.93 m down the wall. The shakes run on into RoofPanel_1m, RoofPanel_2m and EaveExtension_2m.
* **ORRA-0731_RoofPanel_1m**: Roof panel over half a grid length: 1.00 m along the eave, 2.00 m of depth, 1.50 m of rise, on two rafters and two purlins. Shakes interlock with RoofPanel_2m on both sides.
* **ORRA-0732_RidgeJoint_SmokeVent_1m**: One metre of ridge with a smoke vent: slats on both sides under a small shake roof, 0.67 m above the ridge line. For workshops, kitchens and smokehouses. Ends like RidgeJoint_2m; use it between two of those, not at a gable.
* **ORRA-0733_StairModule_Steep_1m**: Steep ship's stair: a whole storey of 3.00 m over one grid square of 2.00 m, twelve treads of 0.25 m rise, 0.75 m wide, open risers, green pipe rails on both sides. 56 degrees: treat it like a ladder (climbing code or a ladder volume); a character that only walks will probably not get up. The collision is one block for each step. For lofts, decks and back rooms; use StairModule_2m where people meet.
* **ORRA-0734_BalconyModule_Iron_1m**: Balcony for one person in front of DoorwayWall_1m: 1.00 m wide, 0.90 m deep, green iron with railing on three sides and plank floor. Stands alone, does not repeat. The brackets reach 0.86 m down the wall.
* **ORRA-0735_FenceSection_GardenGate_1m**: Garden gate for a run of FenceSection: two tall posts 1.00 m apart, hoops with laths above for climbers, threshold stone, clear 0.87 x 2.1 m. Its second post takes in the first post of the next section; the first one takes in the last post of the run before.
* **ORRA-0735_FenceSection_GardenGateLeaf**: Leaf of the garden gate: seven pickets with a round top, iron latch. Opens towards the front (-Y) by 0 to -100 degrees.
* **ORRA-0736_PerimeterWall_Stile_1m**: One metre of yard wall that people can climb over and sheep cannot: three through stones make steps of 0.28 m on both sides, a slab at 1.14 m to stand on, a post to hold on to. The coping of PerimeterWall_2m stops at its ends, so put it between two of those.
* **ORRA-0737_SettlementGate_Lych_2m**: Roofed gate for people on foot, one grid length wide: clear 1.48 m, 2.30 m high, 1.7 m deep, with a bench on both sides and a hook for a lamp. The ridge runs with the path, so its gable faces the street. Fits between PerimeterWall and FenceSection.
* **ORRA-0738_WorkspaceBay_Stall_2m**: Workplace for one, one grid square: bench to stand at (0.965 m high), tool rack on the back boards, grindstone in front. Lean roof of sheet lead, 2.6 m high in front, 2.1 m at the back. Bays stand side by side every 2 m and in line with WorkshopBay_4m.
* **ORRA-0739_ToolCloset_1m**: Closet against a wall for tools or lamps: 1.00 m wide, 0.80 m deep, 2.42 m high at the wall, raised floor, three shelves, lead roof. With the two leaves of this row it can be shut. Any wall of the kit behind it.
* **ORRA-0739_ToolCloset_Leaf**: Left leaf of the closet, 0.42 x 1.86 m. For the right one mirror it (scale X = -1) at hinge_right. Opens by 0 to -155 degrees.
* **ORRA-0740_LookoutDeck_Mast_1m**: Look-out for one watcher on a plan of 1 x 1 m: mast of 0.25 m, four struts, a deck of 1.17 m at 3.00 m around the mast, hoop rail, iron rungs. The rungs need climbing code; without it reach the deck from a floor at 3.00 m or with LookoutDeck_Ladder. The ring at the top is for a signal line. The deck is 0.42 m wide beside the mast.
* **ORRA-1221_FloorPanel_StairWell_4m**: Floor of 4 x 4 m with an opening of 1.00 x 2.00 m for StairModule_Steep_1m (put its foot at (2, 1, -3)); the stair arrives on the edge at y = 3. Takes the place of four FloorPanel_2m; deeper beams, because it spans 4 m. Use the guard rail of this row on the other three sides.
* **ORRA-1221_FloorPanel_StairWellGuard**: Guard rail for the stair opening, 1.05 m high, open on the side where the stair arrives. Place it at the origin of the floor.
* **ORRA-1222_FoundationTile_Cellar_8m**: Plinth for a hall, 8 x 4 m, paved, 1.00 m deep, with a cellar hatchway of 1.10 x 0.72 m on the long side and seven barred air holes. Where the ground lies 0.97 m lower the hatchway is at ground level; on flat ground it is buried. The hatchway is 0.45 m deep and closed behind.
* **ORRA-1222_FoundationTile_CellarDoor**: Left leaf of the cellar hatchway, 0.54 x 0.59 m. For the right leaf mirror it (scale X = -1). Opens by 0 to -80 degrees.
* **ORRA-1223_CartRamp_4m**: Ramp for carts and animals: 4.00 m wide with side walls (3.29 m clear), 0.50 m of rise over 4.00 m, 7 degrees. Two tracks of slabs for the wheels, setts between them with raised courses for the hooves. Same level difference as FoundationRamp_2m, twice as long and less steep.
* **ORRA-1224_HalfWall_Bench_4m**: Parapet for a veranda or terrace, 4.00 m long, 1.50 m high like HalfWall_2m: 1.03 m of stone, an open timber rail above, and on the inner side a bench on stone corbels, seat at 0.48 m.
* **ORRA-1225_FullWall_Frame_4m**: Full storey, 4.00 m long: oak frame that shows outside, bays of 1.00 m, curved braces like a tree in the middle, plaster between. For upper floors and for houses that stand dry; near the ground set it on HalfWall_Bench_4m or a plinth.
* **ORRA-1226_StoneWall_Arch_4m**: Stone storey, 4.00 m long, with a blind arch of 1.90 m filled with herringbone brick, as if an old opening had been walled up, and a stepped buttress that stands out 0.40 m. Goes with StoneWall_2m on both sides.
* **ORRA-1227_IronWindowWall_4m**: Window wall for workshops and winter gardens after the owner's pictures: green iron posts and riveted head beam on a brick sill wall, four bays of 1.00 m with arched bars in the top lights. The two middle bays take the opening sash of this row, the panes are a mesh of their own.
* **ORRA-1227_IronWindowWall_Glass**: Fixed panes of the window wall. Translucent material; place at the origin of the wall.
* **ORRA-1227_IronWindowWall_Sash**: Glazed iron sash, 0.83 x 1.02 m, brass handle. Opens outwards by 0 to 90 degrees.
* **ORRA-1228_DoorwayWall_Sliding_4m**: Doorway for carts and boats, 4.00 m long, clear 2.24 x 2.42 m, with a green iron rail above it for the two sliding leaves of this row. When open they stand in front of the boarded sides; keep the wall beside it free for 0.35 m (each leaf is 1.16 m wide, the side is 0.88 m).
* **ORRA-1228_DoorwayWall_SlidingLeaf**: Left sliding leaf, 1.16 x 2.36 m, hangs from the rail on two wheels. Slides by -0.85 m to open. For the right leaf mirror it (scale X = -1) at leaf_right.
* **ORRA-1229_GablePanel_Loft_4m**: Whole gable over a house 4 m deep: loft door of 0.80 x 0.93 m, hoist beam with a ring for the tackle of the harbour sets. Same slope as GablePanel_2m; the boards end in points over the storey below.
* **ORRA-1229_GablePanel_LoftDoor**: Loft door, 0.77 x 0.92 m. Opens outwards by 0 to -100 degrees.
* **ORRA-1230_AngledCorner_BayWindow**: Corner of a house cut off over 4 x 4 m, 5.66 m long: oak frame with plaster and a glazed bay window in the middle that looks down both streets. Walls along x start at x = 4, those along y at y = 4. The bay stands 0.52 m out; its collision is closed, nobody walks into it.
* **ORRA-1230_AngledCorner_BayGlass**: Panes of the bay window. Translucent material; place at the origin of the corner.
* **ORRA-1230_AngledCorner_BayFloor**: Triangular floor of 4 m behind the wide corner.
* **ORRA-1231_EaveExtension_Veranda_4m**: Deep eave for a shop front or a veranda: carries the roof 1.00 m out over 4.00 m of wall on three arms with big curved struts, copper gutter along the edge. Brackets reach 1.42 m down the wall; free height below the arms 2.4 m on a 3 m storey. The gutter has the section of the rainwater set in Batch_020, so its outlets and end caps fit.
* **ORRA-1231_RoofPanel_Skylight_4m**: Roof panel of 4.00 m along the eave, 2.00 m deep, with a skylight of 1.20 x 1.04 m in green iron on a lead-flashed upstand. Takes the place of two RoofPanel_2m, the shakes run on.
* **ORRA-1232_RidgeJoint_Lantern_4m**: Four metres of ridge with a green iron lantern light, 2.9 m long and 0.84 m wide, for halls and workshops. The light falls through only where the boarding below is left out: put it over RoofPanel_2m for the look from outside, or leave a gap of 0.4 m at the ridge. Ends like RidgeJoint_2m.
* **ORRA-1233_StairModule_Wide_2m**: Stair for public buildings and landings, 2.00 m wide with a rail in the middle: two lanes of 0.76 m between stone cheeks, half a storey (1.50 m) over one grid square, nine steps of 0.167 m like StairModule_2m. Two in line with a landing make a whole storey.
* **ORRA-1233_StairModule_WideBase**: Goes under the second StairModule_Wide_2m of a flight that climbs a whole storey: a stone block of 2 x 2 x 1.5 m with a passage of 1.20 m width and 1.12 m height through it, for storage, a dog or a drain. Put the flight on top at z = 1.50.
* **ORRA-1234_BalconyModule_Gallery_4m**: Gallery in front of an upper storey, 4.00 m long, 2.00 m deep, on green cast posts with arched brackets, after the winter garden in the owner's pictures. Makes a covered way below: 2.77 m clear under the beams, 2.0 m at the feet of the arches. Repeats along the wall; close the ends with GalleryEnd and set one GalleryPost at the last end.
* **ORRA-1234_BalconyModule_GalleryEnd**: End rail of the gallery, stands inside the grid line. At the right end turn it by mirroring (scale X = -1).
* **ORRA-1234_BalconyModule_GalleryPost**: Last post of a row of galleries with its rail post; place it at post_end.
* **ORRA-1235_FenceSection_Wattle_4m**: Field fence, 4.00 m long and 1.25 m high, woven from hazel rods between cleft posts: keeps sheep in and wind out. Two stays at the back. Ends with FenceSection_EndPost or runs into FenceSection_2m.
* **ORRA-1236_PerimeterWall_Railing_4m**: Front garden wall, 4.00 m: end piers as high as PerimeterWall_2m, a low wall with a green railing between them, and a niche with a small bowl in the middle pier. Lets people look in from the street. The ends butt against PerimeterWall_2m.
* **ORRA-1237_SettlementGate_Truss_8m**: Main gate of a settlement or a boat yard, four grid lengths wide: 6.35 m clear between the piers, 4.20 m high under the beam (3.62 m under the name board), so loaded carts, the tram and boats on trailers pass. Two trussed beams under a clay tile roof. The name board is blank; text comes as a decal.
* **ORRA-1238_WorkspaceBay_Hall_8m**: Work hall for boat builders, wagon makers or a market, 8 x 4 m, open in front and at the ends: green cast posts with arched brackets, iron roof trusses under slates, a crane rail under the ridge with the trolley of this row, plank rack and tool shelf at the back. 3.28 m clear under the front beam. Bays stand in a row every 8 m; the crane rail runs on. Close both outer ends of the row with WorkspaceBay_HallVerge.
* **ORRA-1238_WorkspaceBay_HallVerge**: Finishes the left end of a row of hall bays: barge boards with lead on top, finial, and the stop for the crane trolley, a small iron block that hangs under the crane beam of the hall and is therefore loose in this mesh. For the right end place it at (8, 4, 0) of the last bay, turned by 180 degrees.
* **ORRA-1238_WorkspaceBay_CraneTrolley**: Chain hoist on a trolley for the crane rail of the hall. Slides along X from 0.3 to 7.7 m; the hook hangs 1.8 m below the rail.
* **ORRA-1239_CartShed_4m**: Cart shed against a wall, 4.00 m wide and 2.60 m deep, with two arched bays of 1.76 m clear, 2.2 m high in the middle: room for the hand carts, barrows and boats on trolleys of the vehicle sets. Pantile roof, brick floor, poles on the tie beams, pegs along the wall. Needs a wall of 3.60 m height behind it, or two storeys of the kit.
* **ORRA-1240_LookoutDeck_Roofed_4m**: Watch house over a yard or a quay: deck of 4 x 4 m at 3.00 m with railing, bench and a hipped slate roof, 2.3 m of headroom, crossed iron rods between the posts on three sides, open passage in front, 2.67 m clear below. Way up through the gap in front: two StairModule_2m with a landing, StairModule_Steep_1m or the ladder of LookoutDeck_2m. Signal arms on the mast.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BasaltSett | 1.0 | 1024 px |  |
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |
| M_BM_WindowGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 49 passed clean, 13 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0723_BarrowRamp_1m: pivot: origin is 0.025 m outside the bounds
* ORRA-0728_DoorwayWall_1m: seam_x: all 4 open seam vertices lie within 1 mm of the opposite edge; 3 of 47 capped seam vertices are more than 1 mm from the opposite edge (worst 2401.4 mm): ends are closed, so a visible step, not a hole
* ORRA-0730_AngledCorner_SmallFloor: pivot: origin is 0.015 m outside the bounds
* ORRA-0733_StairModule_Steep_1m: pivot: origin is 0.078 m outside the bounds
* ORRA-1221_FloorPanel_StairWellGuard: pivot: origin is 1.919 m outside the bounds
* ORRA-1227_IronWindowWall_Glass: pivot: origin is 0.930 m outside the bounds
* ORRA-1230_AngledCorner_BayWindow: uv_area: 192 of 12854 triangles (1.49%) have no UV area
* ORRA-1230_AngledCorner_BayGlass: pivot: origin is 1.277 m outside the bounds
* ORRA-1230_AngledCorner_BayFloor: pivot: origin is 0.014 m outside the bounds
* ORRA-1232_RidgeJoint_Lantern_4m: texel_density: M_BM_TimberEndGrain: 0.43x the density its 0.5 m tile implies
* ORRA-1234_BalconyModule_GalleryEnd: pivot: origin is 0.010 m outside the bounds
* ORRA-1235_FenceSection_Wattle_4m: texel_density: M_BM_RopeFibre: 2.63x the density its 0.125 m tile implies
* ORRA-1238_WorkspaceBay_HallVerge: pivot: origin is 3.176 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Rebuild
`python generator.py --previews --closeups` rebuilds everything in this folder, `python scenes.py` the assembly pictures, `python kit_test.py` the kit tests (needs `bpy`, Batch_018 and `tools/` beside this folder).

## Tests
* **Re-import:** every FBX file was loaded into an empty Blender scene; names, scale, materials, collision hulls and pivots were compared with the manifest (`validation/`).
* **Faces:** every surface was checked for parts that are turned inside out.
* **Kit test** (`python kit_test.py`, numbers in `validation/kit_report.json`): six small buildings and yards put together from this batch and Batch_018.
  * *Joints:* timber and plaster walls and gables end on the grid line within 1 mm, walls and foundations of stone within 8 mm (hewn edges). Roofs and eaves reach 5 cm past the line on both sides, so neighbours overlap like laid tiles; posts of fences, gates, galleries and sheds stand on the line and are shared.
  * *Moving parts:* doors, leaves, hatch, sash, sliding door and crane trolley were moved through the ranges in the table above without hitting their frames. The garden gate leaf touches its stop by 1 mm when shut.
  * *Surfaces in the same plane (flicker):* one spot of 4 cm² where two `FullWall_Frame_4m` meet in an inner corner. Nothing else.
  * *Light:* 12 000 lines were shot from inside each of three closed rooms. 284 to 369 went out through windows and lattices, none through a joint.
  * *Walking* (body 0.36 m radius, 1.92 m high, step 0.45 m; once on the visible mesh, once on the UCX hulls): all twelve floors are reached, among them the cart ramp, the barrow ramp, the outside stair up to gallery and upper storey, the covered lookout, hall and cart shed. On the iron balcony of `0734` there is room for one person to stand, at the bench of `0738` for 0.6 m² of standing room.

## Known weak points
* **Nothing has been seen in Unreal.**
* **No roof over the bay-window corner `1230`:** this folder has gables only. Close the corner with a floor above, as in `_assembly_inn.png`, or use the roof `RoofCorner_Cut4m` of Batch_075, which also holds hips and valleys.
* **`0733` is a ship's stair of 56 degrees.** The 0.36 m body of my walking test does not get up it, and a standard Unreal character probably will not either. Treat it like a ladder (climbing code or a ladder volume). For normal walking use `StairModule_2m` or `1233`.
* **`0740` has rungs only.** Without climbing code its deck is reached from a floor beside it.
* **`1238`:** the crane rail hangs from the trusses; hook and chain are one stiff mesh, they do not hang or turn by themselves.
* Glass sits in separate meshes for `1227` and `1230`; sashes, the rooflight of `1231` and the lantern `1232` carry their panes in the same mesh, so switch Nanite off for those if the glass should be see-through.
* Two equal panels side by side show the same boards and stones. Mix panel types on long walls.

## Corrections to joints and ends

The pieces named here were built again; import them again if you already have them.

* 22 pieces built again: `0724` lattice, `0726` lamp niche, `0728` doorway, `0729` gable tip and upper gable, `0731` eave and roof panel, `0732`, `0733` steep stair, `0734`, `0737`, `1227` wall, `1228` leaf, `1229`, `1231` eave and skylight panel, `1232`, `1233` wide base, `1237`, `1238` trolley, `1239`, `1240`. Sawn ends are closed, faces in one plane are separated, two `1239` in a row and `1229` on its neighbours no longer share faces.
* `0737_SettlementGate_Lych_2m`: the four struts of the roof frame stopped 5 cm short of the rafters and now run into them. `1233_StairModule_WideBase`: source and mesh agree again.
* The outline of the two `0729` gables moves by about 1 mm; all other sizes, and origin, connection points, collision and material names of all pieces, are unchanged.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `1228_DoorwayWall_Sliding_4m`: on the board under the rail, the grain of the wood now runs along the board, before it ran across it. Origin, size, connection points, collision and material names are unchanged.
