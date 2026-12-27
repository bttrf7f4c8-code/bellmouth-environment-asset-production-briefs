# Batch_070 - Landmarks of the concept pictures

25 meshes for four places that the concept pictures show and the catalogue does not have: the **horned clock tower**, the **iron arch bridge** between two stone towers, the **open shipyard hall** and the **airfield** with hangar, runway and windsock.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row that lies closest to it: `1280` (street clock), `1116` (bridge), `1094` (boathouse), `1412` (platform module), `1246` (tank).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept pictures were used for look and proportion; they are not part of this folder, and no picture was traced or used as a texture.

Yaw is given for Blender; **in Unreal it has the opposite sign**. The pieces of a building share one centre line, so every joint is a plain offset.

## 1. Clock tower (`1280`), 35.6 m with three middle storeys
Stack the pieces on the same centre, yaw 0:

| Piece | z of its origin | Remark |
|---|---:|---|
| `ClockTower_Base` | 0 | gate on -Y with closed door leaves |
| `ClockTower_Shaft46` | 5.96, then +4.60 each | one to four of them; the tower in the test has three |
| `ClockTower_ClockStorey` | on top of the last shaft | four dials |
| `ClockTower_HornCrown` | clock storey + 5.64 | two bent horns of green copper sheet, bell beam |
| `ClockTower_Bell` | crown + 4.54 | swings round local X |
| `ClockTower_HandHour`, `HandMinute` | clock storey + 2.60, 3.56 m out on each side | turn round local Y; both point to the top mark at 0 degrees |

* The hands are separate, so the time can be set or driven. The dials have twelve strokes and no figures. **Whether Orra divides its day into twelve is for you to decide**; the strokes are part of the clock storey.
* The tower is closed: no stairs, no inside.

## 2. Iron arch bridge (`1116`), 24 m clear span
* Road level is z = 0 for all bridge pieces. It lies **8 m above the quay** (quay = -8.0, mean water = -9.6).
* `ArchBridge_Span24`: origin in the middle, ends at x = -12 and +12. Riveted arch ribs, plank road 4 m wide, a raised plank footway of 0.8 m on each side, railing, lamps.
* `ArchBridge_TowerHead` stands above the road, `ArchBridge_TowerFoot` below it, on the same origin. Their centre lies 2.5 m behind the end of the span. The right side uses the same meshes turned by 180 degrees.
* `ArchBridge_LandArch8m`: stone approach, 8 m per piece, as many as needed. Its foot stands on the harbour bed; weed and barnacles sit between high and low water.

## 3. Shipyard hall (`1094`), 24 m wide, 17 m high
* `YardHall_Bay6`: 6 m of hall with its front frame. Put as many behind each other along +Y as the ship is long. `YardHall_Portal` closes the open front, `YardHall_GlassGable` the back.
* The front stays open: a hull 21 m long and 6 m wide with scaffolding fits into four bays. The timber hull itself comes with Batch_071.
* Lamp point: 14.48 m above the floor in the middle of a bay.

## 4. Airfield (`1412`, `1246`)
* **Hangar:** `Hangar_Front`, then `Hangar_Bay5` (5 m each) along +Y, then `Hangar_Back`. Four `Hangar_DoorLeaf` hang on the rail at the points `door leaf 1` to `4`, two on each track; slide them along local X. Fully open the doorway is about 4.4 m wide with the leaves on the front, or 8.7 m with the leaves taken off.
* **Runway:** slabs of 5 x 5 m, surface at z = 0, origin in the middle of the edge x = 0. `SlabThreshold` carries the white bars, `SlabEdgeLine` one white line on its -Y side, `SlabCracked` a broken corner. **No numbers and no letters** are painted.
* **Windsock:** `Windsock_Sock` hangs on the point `sock` of the mast, 6.90 m up. It turns round local Z; the cloth points to +X. It is static, a cloth simulation or a slow turn has to be added.
* `Hangar_CopperTank` stands beside the hangar as in the concept picture. What it holds is open: the mesh carries no sign.

