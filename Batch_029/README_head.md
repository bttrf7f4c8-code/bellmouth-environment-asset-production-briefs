# Batch_029 - Shop fronts and shop fittings, lane and market versions

40 catalog rows, each with its own construction:

* **ORRA-0561 to 0580**, V2 "compact lane frontage with narrow bay": fronts **3.00 m** wide, and small fittings for lanes.
* **ORRA-1061 to 1080**, V3 "wide market frontage with expanded display": fronts **7.00 m** wide, and the larger fittings of a market street.

The V1 pieces are in Batch_018 (0061 to 0080, bays of 4.00 m). No piece here is a V1 piece at another size; the table "What is different from V1" says what was changed for every row.

Doors, flaps, shutters, awnings, glass and goods are separate companion meshes. Moving parts have the pivot on their hinge or slide line. Staging only. Nothing here touches the live Orra project.

## Look

Pale limestone, plaster and brick, deep green and muted painted joinery, green cast iron with rivets and arched brackets, copper roofs, brass handles, cream and striped cloth, varnished or bare timber.
All sign fields are blank. The same material name means the same texture as in the earlier batches.

## Rules for this set

* **Fronts face -Y** (Unreal: +Y). x runs along the wall, y = 0 is the wall face, the wall body lies behind it (0.30 m thick, 0.20 m for the timber fronts 0570 and 1070).
* **z = 0 is the finished floor, the street lies at z = -0.15 m.** Fronts and everything that stands on the street reach down to z = -0.30 m. The wall head is flat at z = 3.00 m.
* **Pieces with their own zero on the street:** 0569, 0572, 1068_Jars, 1069, 1072, 1074, 1075. They reach 0.15 m below their zero. Set them at z = -0.15 m beside a front.
* A turn of +90 degrees in Blender is **-90 degrees of yaw in Unreal**. The angles below are Blender angles.
* The point where a part belongs is in `manifest.json` under `snap.connections` of the fixed part, with the axis.
* All moving parts are modelled closed. Awnings that roll or fold have separate meshes for "in" and "out": show one of them.

## Joins to V1 and to each other

| Join | How |
|---|---|
| Front to front | origin is the left end on the wall face; the next front starts at x = 3.00, 4.00 (V1) or 7.00 m. One V1 bay and one lane front together are as wide as one market front |
| Wall, floor, base, head | same planes as in Batch_018: y = 0, z = 0, base to -0.30 m, head 3.00 m |
| Joint between two fronts | put a pilaster on it: ORRA-0076, 0576 or 1076, `_Mid` on a joint, `_Corner` on a free left end, the same mesh turned by +90 degrees on a free right end |
| Free strip | Batch_018 keeps 0.24 m at both ends free. Here **projecting** parts start 0.30 m from the ends, because foot and head of the pilasters are 0.60 m wide. Only the cover board of 0570 starts at 0.285 m. Jamb stones that lie flush in the wall may reach into the strip; they disappear in the pilaster |
| Tile bands | 0577: 0.13 m high, 1.00 m long, repeats every 0.20 m. 1077: 0.52 m high, repeats every 0.50 m. Both take 45-degree corners and closed ends |
| Awnings on plain wall | clear wall needed: 0573 2.05 m, 0574 1.56 m, 1073 6.25 m with its crank, 1074 6.25 m and room for four columns 1.6 m in front of the wall |

## Doors and heights

Clear width between the stop strips, measured in the finished files.

| Front | Door, clear width x height | Lowest point over the walkway, above the street |
|---|---|---|
| 0561 SailLane | 0.91 x 2.08 m, stable door | load of the davit 2.39 m |
| 0562 PantryLane | 0.89 x 2.10 m | slate pent roof 2.63 m |
| 0564 HerbLane | 0.85 x 2.01 m | no roof |
| 0565 TailorLane | 0.87 x 2.10 m | no roof |
| 0567 TeaLane | 0.85 x 2.07 m | copper hood 2.55 m |
| 0568 PotteryLane | 0.85 x 2.03 m | no roof |
| 0570 JoinerLane | 0.97 m, sliding leaf | no roof |
| 1061 SailMarket | 1.41 m double door, 2.00 m under the arch at 0.30 m from the middle | sun sails 2.78 m |
| 1062 MarketStore | two doors of 0.82 x 2.05 m | canopy 2.53 m |
| 1063 BakeryFront | 0.87 x 2.06 m | awning 2.20 m |
| 1064 Dispensary | 0.86 x 2.05 m | stone hood 2.85 m |
| 1065 Drapery | two doors of 0.87 x 2.10 m | no roof |
| 1066 FishHall | open passage, 1.65 m | awning 2.42 m |
| 1067 TeaConservatory | 0.98 x 2.12 m, double door | cornice of the winter garden, 1.34 m deep |
| 1068 PotteryYard | gate 1.48 x 2.10 m | clay pent roof 2.49 m |
| 1070 JoineryYard | gate 0.97 x 2.15 m | shingle hood 2.52 m |

## What is different from V1

| Subject | V1, Batch_018, 4.00 m | V2, lane, 3.00 m | V3, market, 7.00 m |
|---|---|---|---|
| Sailmaker | 0061: door on the left, wide shop light, furled sail on a yard | 0561: stone front with a stable door, small window with standing rolls, rail with cloth samples, swinging davit with a bundle of canvas | 1061: double door under a stone arch, glazed loggia under a riveted girder with one cast column, mast with two sun sails |
| Provisions | 0062: recessed porch, canted windows, two doors | 0562: door in the middle, a slim window on either side over slanted store bins, slate pent roof on three brackets | 1062: an entrance at either end, window of 3.04 m between them, copper canopy on four cast columns, stepped stand with produce |
| Bakery | 0063: sliding sash, stone counter, tiled hood | 0563: serving window for any wall: two casements, fold-down counter board on gate brackets, cloth on a fixed frame | 1063: whole front of joinery: bread window, open counter of 2.60 m under a cream awning, door, jar window; brick oven wall behind |
| Apothecary | 0064: curved bow window and arched door in rubble | 0564: one wide stone arch holds door and window, fan light of clear and coloured panes | 1064: stone portal with consoles in the middle, two canted bay windows with copper hip roofs |
| Tailor | 0065: three equal arches, door in the middle | 0565: show window slants back to a door 0.98 m behind the wall face, dry corner in front of it | 1065: tiled lobby 1.46 m deep, two show windows, free-standing glass case, two doors behind it |
| Fishmonger | 0066: tiled counter with three top-hung flaps | 0566: one opening with a sloping slab, no door; two boards rise from behind the slab and shut it | 1066: open hall: girder on two cast columns, tiled piers, two ice counters with a passage between them |
| Tea house | 0067: timber front with platform and sliding screens | 0567: door under a copper hood, arched nook with a bench | 1067: winter garden of green iron and glass in front of the wall |
| Pottery | 0068: ochre plaster, brick arch, niches and steps | 0568: brick, twelve clay pipes walled in as pigeonholes, strip window above, plank door | 1068: open rack and slatted gate under a clay pent roof, workshop window |
| Tool repair | 0069: closed red kiosk with a hatch flap | 0569: cupboard shop against a wall, two tool doors fold out as side walls | 1069: free-standing pavilion with counters on three sides and four flaps, door at the back |
| Joinery | 0070: four-leaf folding doors | 0570: boarded front, one wide herringbone door that slides along the wall, strip window above | 1070: open rack of planks, gate under a shingled gable with hoist, two flap windows |
| Co-op counter | 0071: counter with a flap on a frame | 0571: one-clerk hutch with pigeonholes; a slatted tambour closes the hatch | 1071: indoor counter of three heights with grille, passage flap and gate, wall of lockers, queue rail |
| Canvas booth | 0072: hooped tunnel | 0572: leans on the wall, two posts, sloping cloth | 1072: poles tied with rope, crossed gables, ridge, two trestle counters |
| Awning | 0073: roller box with falling arms | 0573: roller box with lattice arms | 1073: 6 m awning on a line shaft with worm gear, crank and four elbow arms |
| Awning | 0074: striped dome | 0574: fixed wedge with a hollow curve | 1074: three gablets on four cast columns in front of a wall plate |
| Hanging sign | 0075: timber bracket with one swinging board | 0575: narrow upright board fixed between two forged arms | 1075: free-standing gallows with three boards under each other |
| Pilaster | 0076: coursed blocks | 0576: half-round shaft of drums | 1076: broad stone pier with sunk panels, niche and guard stone |
| Tile band | 0077: relief of waves, 0.26 m | 0577: slim band, 0.13 m: raised lozenges and bowls between two nosings | 1077: frieze, 0.52 m: two rows of relief tiles with leaf sprigs and bowls between moulded strips |
| House number | 0078: stone block with 24 | 0578: upright stone with an arched niche and one figure, 7 | 1078: wide stone under a hood on consoles, three tiles, 136 |
| Show case | 0079: wall case | 0579: narrow case with a sash that lifts | 1079: cabinet on the street with stepped shelves, two sliding panes, three drawers |
| Night-shift light | 0080: box with a sliding blind | 0580: round lamp behind a half shade that turns | 1080: three lamps in one box, each with its own flap |

## Overlap with other batches

| Piece here | Nearest existing piece | Difference |
|---|---|---|
| 1062_Canopy, 1066_Awning, 0573, 1073, 1074 | 0278 courtyard shade, 0380 handcart canopy (Batch_013), 0904 tray cart shade and 1404 stall wagon awning (Batch_024) | those are sails on poles or tops of carts; these are fixed to a shop wall or stand in front of it |
| 0574 WedgeAwning | 0778 DoorShade_StripedCloth (Batch_026) | 0778 is a small door shade among the street furniture; 0574 has a hollow curve, closed cheeks and 0.83 m reach |
| 0572, 1072 booths | 0377, 0379 (Batch_013), 1278 MarketTent (Batch_026) | 0379 is a stall shut for the night, 1278 a tent on one middle mast; 0572 leans on a wall, 1072 is tied together from poles |
| 0575, 1075 signs | 0482 cooperative signboard (Batch_016) | 0482 lies flat on the wall with raised letters; here all boards are blank and stand out over the street |
| 0577, 1077 tiles | 0466 glazed tile material (Batch_016) | 0466 is a flat tiling material; these are relief strips with corners and ends |
| 0578, 1078 plaques | 0487 lane number (Batch_016) | 0487 is an iron frame; the blank forms here take its loose number tiles |
| 1063_OvenWall | 0782, 1282 ovens (Batch_028) | those are ovens to work at; this is a flat back wall that is seen through the serving opening |
| 1071_LockerWall | 1297, 1298 pantry and spice walls (Batch_028) | food shelves there, closed goods lockers here |
| 1067 winter garden | greenhouse pieces of Batch_025 | a shop front with a tiled floor and seats, 1.34 m deep |

## Moving parts

All parts are modelled at 0. Tested ranges:

| Part | Movement | Range |
|---|---|---|
| SailLane_DoorLower, _DoorUpper (0561) | about Z | 0 to -85, 0 to -100 degrees; the upper leaf may open alone |
| SailLane_Davit (0561) | about Z | -10 to -170; -90 is straight out over the street. At 0 and -180 the load would touch the wall |
| PantryLane_DoorLeaf (0562) | about Z | 0 to -85 |
| BreadHatch_LeafLeft, _LeafRight (0563) | about Z, left leaf first | 0 to -110, 0 to +110 |
| BreadHatch_Flap, two _GateBracket (0563) | flap about X; brackets about Z | first both brackets to -90, then the flap 0 to +90. Folded brackets: left one at 0, right one at -180 |
| HerbLane_DoorLeaf (0564), TailorLane_DoorLeaf (0565) | about Z, hinged on the right | 0 to +90, 0 to +84 |
| FishNiche_RisingBoard (0566), two pieces | upwards | front board 0 to 0.70 m, rear board 0 to 1.355 m |
| TeaLane_DoorLeaf (0567), PotteryLane_DoorLeaf (0568) | about Z | 0 to -100, 0 to -110 |
| GrinderCabin_DoorLeft, _DoorRight (0569) | about Z | 0 to -105, 0 to +105; at 90 degrees they are side walls |
| JoinerLane_SlidingLeaf (0570) | along +X | 0 to 1.04 m |
| CoopHutch_Tambour (0571) | upwards | 0 to 0.465 m |
| LiftCase_Sash (0579) | upwards | 0 to 0.66 m |
| TurnShade_Shade (0580) | about Z | 0 (lamp free) to 180 (lamp covered) |
| SailMarket_DoorLeft, _DoorRight (1061) | about Z, left leaf first | 0 to -85, 0 to +85 |
| MarketStore_DoorLeaf (1062), both doors | about Z | 0 to -85 |
| BakeryFront_DoorLeaf (1063), Dispensary_DoorLeaf (1064) | about Z | 0 to -100, 0 to -85 |
| BakeryFront_NightBoard (1063), four pieces | loose | stand at y = 0.245 behind the groove strips, 0.65 m apart |
| Drapery_DoorLeft, _DoorRight (1065) | about Z | 0 to -85, 0 to +85 |
| TeaConservatory_DoorLeft, _DoorRight (1067) | about Z | 0 to -100, 0 to +100 |
| PotteryYard_GateLeft, _GateRight (1068) | about Z, left leaf first | 0 to -100, 0 to +100 |
| RepairPavilion_DoorLeaf (1069) | about Z | 180 (closed) to 10 |
| RepairPavilion_Flap (1069), four pieces | about its own X | 0 to -78, held by two `Stay` each, which lean out by 32.5 degrees about X |
| JoineryYard_Flap (1070), two pieces | about X | 0 to -68, held by two `Prop` each at 53.0 degrees about X |
| JoineryYard_GateLeaf (1070) | about Z | 0 to -80 |
| SupplyHall_TopFlap, _Gate (1071) | flap about Y, gate about Z | 0 to +90, 0 to +85 (towards the customers); flap first |
| GallowsSign_Boards (1075) | about Y, all boards together | 6 degrees to each side |
| StepVitrine_PaneLeft, _PaneRight, _Drawer (1079) | sideways; forwards | +1.20 m, -1.20 m; drawer 0 to 0.34 m along -Y |
| TripleShift_Flap (1080), three pieces | about X, each by itself | 0 (covered) to -100 (free) |

### Awnings with two states

* **0573:** open = `Box` + `ArmsOut` + `ClothOut`. Closed = `Box` + `ArmsIn` (the short end of the cloth is in that mesh).
* **1073:** open = `Rail` + `FrontBar` + `ClothOut` + eight arms; closed = `Rail` + `FrontBar` + `ClothIn` + the same eight arms at other angles. The front bar only moves, it does not turn:
  (0, -1.4444, -0.4077) open, (0, -0.2946, -0.1210) closed. The arms (metres from the origin of the rail, Blender Euler angles XYZ in degrees):

| Arm piece | Open: place | Open: angles | Closed: place | Closed: angles |
|---|---|---|---|---|
| UpperArm 1 | -2.5500, -0.1500, -0.0850 | 6.80, 12.27, -60.72 | same | 13.96, 1.08, -4.32 |
| ForeArm 1 | -2.1963, -0.7807, -0.2422 | -6.80, 12.27, -119.28 | -1.8122, -0.2058, -0.0989 | -13.96, 1.08, -175.68 |
| UpperArm 2 | -0.7500, -0.1500, -0.0850 | -6.80, 12.27, -119.28 | same | -13.96, 1.08, -175.68 |
| ForeArm 2 | -1.1037, -0.7807, -0.2422 | 6.80, 12.27, -60.72 | -1.4878, -0.2058, -0.0989 | 13.96, 1.08, -4.32 |
| UpperArm 3 | 0.7500, -0.1500, -0.0850 | 6.80, 12.27, -60.72 | same | 13.96, 1.08, -4.32 |
| ForeArm 3 | 1.1037, -0.7807, -0.2422 | -6.80, 12.27, -119.28 | 1.4878, -0.2058, -0.0989 | -13.96, 1.08, -175.68 |
| UpperArm 4 | 2.5500, -0.1500, -0.0850 | -6.80, 12.27, -119.28 | same | -13.96, 1.08, -175.68 |
| ForeArm 4 | 2.1963, -0.7807, -0.2422 | 6.80, 12.27, -60.72 | 1.8122, -0.2058, -0.0989 | 13.96, 1.08, -4.32 |

Mounting heights above the street: 0573 roller axis 2.70 m (cloth edge then 2.19 m, arms 2.08 m close to the wall), 0574 zero line at 2.30 m or higher (edge 2.16 m), 1063_Awning as placed on its front (cloth 2.20 m),
1073 zero line 2.85 m (lowest point 2.26 m open), 0575 middle of the board 2.75 m or higher.

## Glass and light

* Panes are their own meshes (`..._Glass`), same origin as the front. Follow `UNREAL_IMPORT.md`, section 4c: Nanite off and see-through while the shop is open to view; with a closed shop use the opaque dark glass.
* The show windows hold goods, but there is no room behind any front. Only 1063 has a back wall of its own.
* `M_BM_LampGlow` is a separate, emissive slot: 0580, 1080, 1063_OvenWall (fire), 1066_Lamp, 1069_Body (lamp). It gives no light by itself; put a point light at the connection `light` or `fire_light`.
