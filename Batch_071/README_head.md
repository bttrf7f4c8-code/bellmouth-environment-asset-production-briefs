# Batch_071 - Ship, shipyard and aeroplane of the concept pictures

16 meshes: a **cargo steamer** with a loose lifeboat, a **timber ship on the stocks** with keel blocks, shores, steam box and scaffolding, and a **high-wing aeroplane** with wings that fold back, plus a **cockpit front** for the view from the pilot's seat.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row that lies closest to it: `1405` (ferry), `1090` (boat cradle), `1412` (platform module, with the airfield of Batch_070).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept pictures were used for look and proportion; they are not part of this folder, and no picture was traced or used as a texture. Ship and aeroplane are my own designs, not copies of real types.

Axes: +X is the bow or the nose, +Y the left (port) side. Yaw is given for Blender; **in Unreal it has the opposite sign**.

## 1. Steamer (`1405`)
* `CargoSteamer`: 47.5 m over all, 8 m wide, 18.4 m to the masthead. **Origin on the waterline amidships.** Put it at the height of the water: -0.9 at high, -1.6 at mean water of the harbour datum.
* **She draws 2.5 m.** At low water (-2.4) she needs a bed of -5.0 or deeper. The harbour datum of the earlier batches has -4.0: dredge a berth, or let her lie at high and mean water only.
* A gate in the bulwark on each side (`gate port`, `gate starboard`), deck 2.18 m above the water. At high water the finished boarding plank `0586` reaches from the gate to the quay.
* `funnel mouth`: start of a smoke effect. No smoke is included.
* Cabins are closed; doors and hatches do not open. The decks can be walked.
* `CargoSteamer_Lifeboat`: open boat with oars, 5.4 m, for the quay or the water. The two boats on the ship are covered and part of the ship.

## 2. Timber ship on the stocks (`1090`)
* `Stocks_TimberHull`: 21 x 5.8 m, planked to two thirds, frames above, one plank being bent on at the starboard bow. Origin on the ground; the keel lies at 1.00 m.
* Under it: `Stocks_KeelBlocks` on the points `keel block 1` to `11`, `Stocks_BilgeShore` on `shore starboard 1` to `5` (yaw of the hull) and `shore port 1` to `5` (yaw + 180).
* `Stocks_SteamBox`: 6.3 m box in which planks are steamed, with boiler and fire box. No steam or fire is included.
* **Scaffolding**, two floors at 2.10 and 4.20 m, 1.5 m wide. The ship lies on its +Y side, that side has no rail. A run is `Scaffold_StairBay` first, then any number of `Scaffold_Bay3m`, then `Scaffold_End`. The stair piece has two flights side by side (1.10 and 0.94 m wide) with a landing at each turn; it stands 1.1 m further out than the bays and needs 1.5 m of free ground in front. The stairs climb at 42 degrees; Unreal's default limit is about 45.
* Distance to the ship: put the inner edge of the scaffold 3.3 m from the middle of the keel. Its frames must miss the shores; the test layout `shipyard` shows a spacing that works.
* It all fits into the hall `1094_YardHall` of Batch_070 with four bays.

## 3. Aeroplane (`1412`)
| Piece | Goes on | Remark |
|---|---|---|
| `Plane_Body` | ground | origin between the main wheels, she stands level |
| `Plane_WingLeft`, `Plane_WingRight` | `left wing`, `right wing` | origin on the hinge at the rear spar |
| `Plane_Propeller` | `propeller` | turns about X |
| `Plane_WheelChocks` | `chocks left`, `chocks right` | |
| `Plane_BoardingSteps` | `steps, left door` (yaw + 180) | stand in front of the wheel, a landing reaches back to the door; for the left door only |

* 13.1 m span, 9.0 m long with propeller. **To fold the wings** turn the left one by +90 and the right one by -90 degrees in Blender (Unreal: -90 and +90). Hinge and strut foot lie on one vertical line, so the struts swing along. Folded she passes the 8.7 m doorway of the hangar; with spread wings she does not.
* Doors, rudders and ailerons are modelled in their rest position and do not move by themselves. Two seats, a simple panel and three crates are inside.
* `Plane_CockpitFront` is a separate piece for the view of the concept picture. **Its origin is the pilot's eye: put it at the camera.** It has no back sides, no glass and no floor and is not meant to be seen from outside. Its engine cowl is flatter than the one on `Plane_Body`, so that the runway stays in view. The hands of the dials are fixed.
* No letters, figures or signs are on ship, aeroplane or dials.

