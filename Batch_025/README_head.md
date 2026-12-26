# Batch_025 - Farms, fields and gardens: household and communal versions

Catalog rows **ORRA-0701 to ORRA-0720** (variant V2, compact household garden scale) and **ORRA-1201 to ORRA-1220** (variant V3, larger communal farm scale): 40 assets and
12 companion pieces. They are the small and the large sister of the farm set `ORRA-0201` to `0220` (Batch_009).

Each has its own structure, none is a scaled copy: the small raised bed is a planter table, the large one a two-level stone bed with steps; the small bean support is a wigwam of poles, the
large one an arch to walk through. The set follows the project owner's concept picture of the farm: green iron greenhouse with a curved glass roof and open ridge vents, stone-lined channel
with a sluice gate and hand wheel, rows of red-stalked chard, copper downpipe, green garden gate between stone piers.

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**.

## How the pieces fit
* **z = 0 is the ground.** Fronts look to -Y (Unreal: +Y). Rows, walls, fences and channels run along +X; the next piece goes on the `end` point.
* **Fields** (`0203`, `1203`, `1204`, `1206`, `1207`): z = 0 is the *mean* ground level, furrows lie a few centimetres lower. Lay the landscape 5 to 8 cm lower under them.
  Ridges are 0.60 m apart in all pieces. `1204`, `1206` and `1207` repeat in both directions. `1203` turns by 22.5 degrees on a radius of 12 m.
* **Garden plots** (`0703`, `0704`, `0706`) run out flat at their edges and can lie on any even ground.
* **Grain** `1205` has no soil of its own; put it on a field or on brown ground.
* **Channel** `1211`: needs a slot in the landscape, 1.6 m wide and 0.8 m deep, or a bank on both sides. Water is a separate mesh; behind a gate it lies 0.14 m lower.
* **Gates:** the leaves stand on the `hinge...` points of the fixed part and open towards -Y. The wagon gateway takes `WagonLeaf` twice, the right one mirrored (scale X = -1).
* **Against a wall** (back at y = 0): lean-to frame `0716`, tool cupboard `0718`.

## The large greenhouse, ORRA-1216
A row of pieces along X, 3 m each, 6.2 m wide, 4.6 m high. The shortest house is `Gable` + `DoorBay` + `Gable`; the picture shows six bays.
| Step | Piece | Place (bay number k = 0, 1, 2 ...) |
|---|---|---|
| 1 | `GlassHall_Bay` or `GlassHall_DoorBay` | x = 3 k, turned by 0 |
| 2 | `GlassHall_Gable` | x = 0, turned by 0, and once more at the end of the last bay, turned by 180 |
| 3 | `GlassHall_DoorLeaf` | `door_hinge` point of the door bay; turns outwards (towards -Y) |
| 4 | `GlassHall_VineRow` | on the beds, z = 0.05: y = 1.15 and 1.80, or -1.15 and -1.80, one per bay |
| 5 | `GlassHall_Staging` | on the flagged side of the door bay or along the path |

The door bay keeps its path side free for walking. Glass has the slot `M_BM_PaneGlass`: use a translucent material and switch Nanite off for this slot (see `UNREAL_IMPORT.md`).

## Sizes
| Row | Household (V2) | Communal (V3) |
|---|---|---|
| 01 Raised bed | planter table, 1.4 m | two-level stone bed with steps, 4.8 m |
| 02 Herb garden | spiral of field stone, 1.8 m | round garden with a basin, 5 m |
| 03 Ploughed field | dug plot with kneeling boards | ridges on a curve, 12 m radius |
| 04 Harvested field | small patch with one stook | 6 x 6 m with cart ruts, three stooks |
| 05 Tall grain | clump with flowers | block with a trodden lane, 4 x 3 m |
| 06 Young grain | sown square with bird strings | drilled block, 4 x 3 m |
| 07 Vegetable row | glass bells over single plants | field with chard, cabbage, leek and beans |
| 08 Bean trellis | wigwam of seven poles | arch to walk through, 4 m |
| 09 Berry row | one bush in willow hoops | double row of canes on T-posts |
| 10 Orchard support | willow collar for one tree | two trees trained flat on wires |
| 11 Irrigation channel | clay gutter on stones | stone channel with sluice gate |
| 12 Trough and tap | dip barrel | three stepped tanks with a pump |
| 13 Fence | bent willow edging | dry-stone wall with a rail |
| 14 Windbreak | movable reed screen | high woven fence with braces |
| 15 Gate | garden gate between piers | wagon gateway with a side gate |
| 16 Greenhouse | cold frame on a house wall | iron greenhouse in 3 m bays |
| 17 Compost | round willow basket | three bays under a roof |
| 18 Tool shelter | cupboard with two doors | open barn with a hay loft, 6 m |
| 19 Harvest crates | gathering trug | sorting stand with twelve crates |
| 20 Hay | hay on three poles | thatched rick on staddle stones |

