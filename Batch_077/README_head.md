# Batch_077 - Near pieces of the concept pictures

38 meshes for things that stand close to the camera in the concept pictures and were still missing: a walkable **fishing trawler**, a wide **balcony door**, a **boiler range** with copper tank, thin **copper wall pipes** with a hand wheel, a round **ship's lamp**, two **cypresses**, a **plane-tree bough**, **wisteria** for walls and pergolas, **baskets, fenders** and a **searchlight** for the quay.

**These are not new catalogue rows.** All 3,000 rows were already made. Each mesh is a companion piece and carries the number of the row it belongs to (trawler 1406, wall pipes 0247 to 0249, wisteria 0197 and so on).

Staging only. Nothing here touches the live Orra project. Everything was checked in Blender only; **nothing has been opened in Unreal**. The concept pictures were used for look and proportion; they are not part of this folder, and no picture was traced or used as a texture. The round emblem of the pictures is on none of the pieces.

Yaw is given for Blender; **in Unreal it has the opposite sign**. Whoever uses a piece stands at -Y (Unreal: +Y). The bow of the trawler points to +X, z = 0 is the water line.

## 1. Trawler
`Trawler14m_GreenHull` is 15 m long over all, 4.8 m wide and reaches 1.6 m below the water. Main deck at 0.62 m, foredeck at 1.30 m with one step between them. The floor of the wheelhouse is the deck; its door is 0.90 m wide with a low sill. Under the hatch there is a hold 1 m deep, for the eye only.

| Loose part | Goes on the point | Turn |
|---|---|---|
| `Trawler14m_WheelhouseDoor` | `wheelhouse door` | slides: 0 shut, 0.92 m towards -X open |
| `Trawler14m_HatchCover` | `hatch cover` | none |
| `Trawler14m_GateBoards` | `gate starboard` or `gate port`, only at sea | 180 or 0 |
| `Trawler14m_TrawlBoard` (use it twice) | `trawl board starboard`, `trawl board port` | -16, 196 |
| `TrawlNet_HeapWithFloats` | `net on deck` | 90 |
| `Searchlight_Swivel`, then `Searchlight_Head` on its point `lamp axis` | `searchlight` | free; the head tilts about its own axis |
| `BoatFender_CorkInNet` or `BoatFender_ServedRope` | `fender starboard 1` to `4`, `fender port 1` to `4` | 0 at starboard, 180 at port |

**At a quay** (`QuayWall` 0082, edge at y = 0, water at -Y): with the water 0.90 m below the quay (high water) put the boat 2.77 m in front of the edge; then a cork fender touches the wall. `Riverboat_BoardingPlank` (1907, Batch_065) goes through the gate, foot on the deck 2.18 m in front of the edge, tilted by 7.4 degrees, rollers on the quay. The gate in the bulwark is 0.90 m wide, its middle lies 0.60 m behind the origin. At mean water the deck lies 0.98 m below the quay: too steep for this plank; I have not tried a longer one.

## 2. Kitchen and balcony door
1. `DoorwayWall_WideOpening_4m` takes the place of two walls of the construction kit (Batch_018, 0.16 m thick). On its point `opening` goes `BalconyDoor_Frame2m`. The frame also fits every finished opening of 2.00 x 2.50 m.
2. `BalconyDoor_LeafLeft` on `leaf left`, `BalconyDoor_LeafRight` on `leaf right`. They open **into the room**: left 0 to +150 degrees, right 0 to -150 degrees in a wall of 0.16 m; in a thicker wall about 90.
3. `BoilerRange_CopperTank` stands against a wall at least 2.65 m high. `BoilerRange_FireDoor` on `fire door` (0 to -120 degrees), `BoilerRange_OvenDoor` on `oven door` (0 to +110 degrees).
4. The embers have a slot of their own, `M_BM_EmberGlow`. Put a weak orange light (about 1900 K) 0.10 m above them.

## 3. Copper wall pipes and lamp
All pipes are 54 mm thick; their axis runs 75 mm in front of the wall. The origin lies **on the wall**, the points `start`, `end` and `branch` lie on the axis of the pipe.

| Piece | Length along the run |
|---|---|
| `WallPipe_Straight1m`, `WallPipe_Straight25cm` | 1.00 m, 0.25 m |
| `WallPipe_Elbow90` | goes 0.125 m along and 0.165 m up |
| `WallPipe_Tee` | 0.26 m, branch 0.13 m |
| `WallPipe_ValveHandWheel` | 0.30 m |
| `WallPipe_IntoWall` | 0.095 m; begins or ends every run |
| `WallPipe_Clip` | about one per metre |

For an upright run turn the pieces by 90 degrees about Y. `validation/scenes/kitchen/placements.csv` has a finished run with all seven pieces. The house pipes of 0747 to 0749 and the mains of 0247 to 0249 have other sizes and do not join these.

`BulkheadLamp_RoundCage`: light on the point `light`, 2700 K, small radius.

## 4. Trees and wisteria
* `Cypress_SlimColumn` and `Cypress_OldTwinTop` are for the near view, `PlaneBough_TopEdge` hangs into the picture from above: cut end on a stem, in a wall or outside the frame.
* Wisteria on a wall: `Wisteria_TrunkFoot` on the ground; `Wisteria_Run2m` 2.40 m above it, repeated every 2 m; `Wisteria_OuterCorner` round the corner, the next run turned by +90 degrees. `Wisteria_HangingFlowers` fills gaps and hangs from beams.
* Wisteria on a pergola: `Wisteria_PergolaTop_2m` lies on the rafters and repeats every 2 m; made for `FlatParapetRoof_TerracePergola` (1025, Batch_020): 2.87 m above the terrace.

## 5. Quay
`FishCreel_LiddedHip`, `EelBasket_TwoThroats`, `CrabPot_WickerDome`, `QuayFender_RopeRoll2m` (origin on the coping edge) and `PuntPole_ForkedShoe`, 4.3 m, a loose pole for `CanopyPunt_CrateLoad` (0907, Batch_024).
