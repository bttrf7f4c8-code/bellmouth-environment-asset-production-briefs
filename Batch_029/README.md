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

## Assets

| Name | Role | Size x/y/z (m) | Snap module (m) | Triangles | Hulls | Pivot |
|---|---|---|---|---|---|---|
| ORRA-0561_SailLane_Front | primary | 3 x 0.81 x 3.3 | 3 x 0 x 3 | 12,538 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0561_SailLane_Glass | companion | 0.67 x 0.01 x 1.06 | one-off | 72 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0561_SailLane_DoorLower | companion | 0.94 x 0.23 x 1.06 | one-off | 1,778 | 2 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-0561_SailLane_DoorUpper | companion | 0.94 x 0.09 x 1.01 | one-off | 1,656 | 1 | hinge line at floor level, same origin as the lower leaf |
| ORRA-0561_SailLane_Davit | companion | 1.16 x 0.18 x 0.68 | one-off | 2,212 | 2 | vertical axis at the foot bearing (2.40 m above the floor) |
| ORRA-0562_PantryLane_Front | primary | 3 x 0.93 x 3.3 | 3 x 0 x 3 | 15,036 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0562_PantryLane_Glass | companion | 2.05 x 0.01 x 1.05 | one-off | 144 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0562_PantryLane_DoorLeaf | companion | 0.92 x 0.17 x 2.08 | one-off | 2,792 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-0563_BreadHatch_Frame | primary | 1.59 x 1.41 x 2.2 | one-off | 10,438 | 5 | middle of the opening width on the outer wall face, z = 0 on the sill (0.95 m above the floor) |
| ORRA-0563_BreadHatch_LeafLeft | companion | 0.49 x 0.1 x 1.19 | one-off | 1,428 | 1 | hinge line, z = 0 on the sill |
| ORRA-0563_BreadHatch_LeafRight | companion | 0.48 x 0.1 x 1.19 | one-off | 1,332 | 1 | hinge line, z = 0 on the sill |
| ORRA-0563_BreadHatch_Flap | companion | 1.09 x 0.06 x 0.44 | one-off | 1,010 | 1 | hinge line at the lower edge, middle; the board stands upright when closed |
| ORRA-0563_BreadHatch_GateBracket | companion | 0.34 x 0.01 x 0.25 | one-off | 368 | 1 | vertical axis on the wall, middle of the height |
| ORRA-0564_HerbLane_Front | primary | 3 x 0.53 x 3.3 | 3 x 0 x 3 | 13,588 | 8 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0564_HerbLane_Glass | companion | 1.99 x 0.25 x 1.64 | one-off | 1,268 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0564_HerbLane_DoorLeaf | companion | 0.88 x 0.17 x 1.98 | one-off | 1,864 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-0565_TailorLane_Front | primary | 3 x 1.24 x 3.3 | 3 x 0 x 3 | 18,952 | 13 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0565_TailorLane_Glass | companion | 1.05 x 0.81 x 1.45 | one-off | 72 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0565_TailorLane_DoorLeaf | companion | 0.9 x 0.17 x 2.08 | one-off | 1,836 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-0566_FishNiche_Front | primary | 3 x 1.37 x 3.3 | 3 x 0 x 3 | 21,016 | 7 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0566_FishNiche_RisingBoard | companion | 2.1 x 0.03 x 0.67 | one-off | 1,346 | 1 | middle of the lower edge on the front face |
| ORRA-0566_FishNiche_Catch | companion | 1.79 x 0.5 x 0.16 | one-off | 7,172 | 1 | middle of the front edge of the slab; the slope of 11.3 degrees is in the mesh |
| ORRA-0567_TeaLane_Front | primary | 3 x 1.28 x 3.3 | 3 x 0 x 3 | 11,330 | 11 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0567_TeaLane_Glass | companion | 0.54 x 0.01 x 0.54 | one-off | 72 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0567_TeaLane_DoorLeaf | companion | 0.88 x 0.17 x 2.05 | one-off | 3,414 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-0568_PotteryLane_Front | primary | 3 x 0.78 x 3.3 | 3 x 0 x 3 | 13,392 | 11 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0568_PotteryLane_Glass | companion | 0.83 x 0 x 0.35 | one-off | 48 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0568_PotteryLane_DoorLeaf | companion | 0.88 x 0.09 x 2.01 | one-off | 1,928 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-0569_GrinderCabin_Body | primary | 1.66 x 0.98 x 2.6 | one-off | 12,108 | 8 | middle of the back on the wall face, z = 0 on the street |
| ORRA-0569_GrinderCabin_DoorLeft | companion | 0.77 x 0.18 x 1.82 | one-off | 3,090 | 1 | hinge line, z = 0 on the street |
| ORRA-0569_GrinderCabin_DoorRight | companion | 0.75 x 0.09 x 1.82 | one-off | 3,356 | 1 | hinge line, z = 0 on the street |
| ORRA-0570_JoinerLane_Front | primary | 3 x 0.37 x 3.31 | 3 x 0 x 3 | 8,286 | 7 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0570_JoinerLane_Glass | companion | 2.04 x 0.01 x 0.32 | one-off | 72 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-0570_JoinerLane_SlidingLeaf | companion | 1.28 x 0.07 x 2.29 | one-off | 2,024 | 1 | middle of the closed leaf on the wall face, z = 0 on the floor |
| ORRA-0571_CoopHutch_Counter | primary | 1.93 x 0.75 x 2.07 | one-off | 8,972 | 4 | middle of the clerk's side, on the floor |
| ORRA-0571_CoopHutch_Tambour | companion | 1.67 x 0.04 x 0.47 | one-off | 1,670 | 1 | middle of the lower edge |
| ORRA-0572_LeanBooth_Frame | primary | 2.36 x 1.35 x 2.94 | one-off | 6,920 | 6 | middle of the back on the wall face, z = 0 on the street |
| ORRA-0572_LeanBooth_Cloth | companion | 2.41 x 1.35 x 0.54 | one-off | 7,260 | 1 | same origin as the frame |
| ORRA-0572_LeanBooth_Goods | companion | 1.79 x 0.42 x 0.27 | one-off | 14,258 | 3 | middle of the front edge of the counter top |
| ORRA-0573_LatticeAwning_Box | primary | 2.04 x 0.18 x 0.68 | one-off | 1,584 | 3 | middle of the width on the wall face, z = 0 at the roller axis (mount 2.65 to 2.90 m above the street) |
| ORRA-0573_LatticeAwning_ArmsIn | companion | 1.95 x 0.35 x 0.6 | one-off | 4,996 | 3 | same origin as the roller box |
| ORRA-0573_LatticeAwning_ArmsOut | companion | 1.95 x 1.16 x 0.56 | one-off | 2,648 | 3 | same origin as the roller box |
| ORRA-0573_LatticeAwning_ClothOut | companion | 1.87 x 1.13 x 0.55 | one-off | 3,392 | 1 | same origin as the roller box |
| ORRA-0574_WedgeAwning_Striped | primary | 1.56 x 0.83 x 0.83 | one-off | 6,104 | 1 | middle of the width on the wall face, z = 0 at the lower frame line (mount at least 2.30 m above the ground) |
| ORRA-0575_BladeSign_Upright | primary | 0.07 x 0.56 x 1.01 | one-off | 2,440 | 3 | middle of the height on the wall face |
| ORRA-0576_RoundPilaster_Mid | primary | 0.58 x 0.29 x 3.3 | one-off | 2,562 | 3 | on the joint between two bays, wall face, floor level |
| ORRA-0576_RoundPilaster_Corner | companion | 0.58 x 0.59 x 3.3 | one-off | 3,172 | 6 | outer corner of the wall, floor level |
| ORRA-0577_TileBand_1m | primary | 1 x 0.03 x 0.13 | 1 x 0 x 0.13 | 1,716 | 1 | lower left corner on the wall face |
| ORRA-0577_TileBand_Corner | companion | 0.13 x 0.13 x 0.13 | one-off | 340 | 2 | outer corner of the wall, lower edge |
| ORRA-0577_TileBand_End | companion | 0.04 x 0.02 x 0.13 | one-off | 156 | 1 | lower corner on the wall face, joins the end of a run |
| ORRA-0578_NichePlaque_Seven | primary | 0.3 x 0.08 x 0.42 | one-off | 1,112 | 1 | middle of the back, on the wall face |
| ORRA-0578_NichePlaque_Blank | companion | 0.3 x 0.08 x 0.42 | one-off | 820 | 1 | middle of the back, on the wall face |
| ORRA-0579_LiftCase_Case | primary | 0.69 x 0.28 x 1.88 | one-off | 3,178 | 6 | middle of the width on the wall face, z = 0 at the lower edge (mount 0.75 m above the floor) |
| ORRA-0579_LiftCase_Sash | companion | 0.54 x 0.04 x 0.73 | one-off | 964 | 1 | middle of the lower edge on the front face |
| ORRA-0579_LiftCase_Goods | companion | 0.45 x 0.13 x 1.33 | one-off | 4,128 | 2 | same origin as the case |
| ORRA-0580_TurnShade_Lamp | primary | 0.21 x 0.27 x 0.42 | one-off | 2,034 | 2 | wall face at the middle of the lamp (mount 2.0 to 2.3 m above the floor) |
| ORRA-0580_TurnShade_Shade | companion | 0.22 x 0.11 x 0.21 | one-off | 1,232 | 3 | vertical axis of the lamp, middle of the height |
| ORRA-1061_SailMarket_Front | primary | 7 x 1.06 x 3.3 | 7 x 0 x 3 | 29,898 | 14 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1061_SailMarket_Glass | companion | 5.55 x 0.04 x 1.89 | one-off | 456 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1061_SailMarket_DoorLeft | companion | 0.74 x 0.17 x 1.98 | one-off | 2,408 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1061_SailMarket_DoorRight | companion | 0.72 x 0.17 x 1.98 | one-off | 2,296 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-1061_SailMarket_Mast | companion | 0.42 x 0.43 x 3.51 | one-off | 2,020 | 2 | axis of the mast, z = 0 at floor level (street -0.15) |
| ORRA-1061_SailMarket_SunSails | companion | 6.09 x 2.5 x 0.34 | one-off | 3,984 | 2 | same origin as the front |
| ORRA-1062_MarketStore_Front | primary | 7 x 0.55 x 3.3 | 7 x 0 x 3 | 21,744 | 14 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1062_MarketStore_Glass | companion | 5.86 x 0.02 x 1.35 | one-off | 396 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1062_MarketStore_DoorLeaf | companion | 0.85 x 0.17 x 2.03 | one-off | 2,180 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1062_MarketStore_Canopy | companion | 6.49 x 2.16 x 3.29 | one-off | 21,494 | 10 | same origin as the front |
| ORRA-1062_MarketStore_Stand | companion | 2.87 x 0.89 x 1.02 | one-off | 3,114 | 6 | middle of the back on the wall face, z = 0 at floor level (street -0.15) |
| ORRA-1062_MarketStore_Produce | companion | 2.59 x 0.86 x 0.95 | one-off | 22,934 | 3 | same origin as the stand |
| ORRA-1063_BakeryFront_Front | primary | 7 x 0.77 x 3.3 | 7 x 0 x 3 | 26,960 | 16 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1063_BakeryFront_Glass | companion | 6 x 0.01 x 1.35 | one-off | 336 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1063_BakeryFront_DoorLeaf | companion | 0.9 x 0.17 x 2.04 | one-off | 3,316 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1063_BakeryFront_Awning | companion | 2.89 x 1.23 x 0.75 | one-off | 5,840 | 1 | middle of the width on the wall face, z = 0 at the roller axis (2.44 m above the floor) |
| ORRA-1063_BakeryFront_Bread | companion | 2.33 x 0.38 x 0.24 | one-off | 6,732 | 2 | middle of the counter, on its top |
| ORRA-1063_BakeryFront_OvenWall | companion | 3.2 x 1.45 x 2.46 | one-off | 14,586 | 3 | middle of the front face on the floor |
| ORRA-1063_BakeryFront_NightBoard | companion | 0.64 x 0.06 x 1.27 | one-off | 1,028 | 1 | middle of the lower edge on the front face |
| ORRA-1064_Dispensary_Front | primary | 7 x 0.87 x 3.3 | 7 x 0 x 3 | 27,078 | 16 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1064_Dispensary_Glass | companion | 5.97 x 0.6 x 1.74 | one-off | 2,404 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1064_Dispensary_DoorLeaf | companion | 0.89 x 0.17 x 2.03 | one-off | 2,976 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1065_Drapery_Front | primary | 7 x 1.73 x 3.3 | 7 x 0 x 3 | 53,822 | 18 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1065_Drapery_Glass | companion | 6.08 x 1.4 x 1.68 | one-off | 384 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1065_Drapery_DoorLeft | companion | 0.9 x 0.17 x 2.08 | one-off | 2,160 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1065_Drapery_DoorRight | companion | 0.9 x 0.17 x 2.08 | one-off | 2,160 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-1066_FishHall_Front | primary | 7 x 0.97 x 3.3 | 7 x 0 x 3 | 44,728 | 12 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1066_FishHall_Awning | companion | 6.35 x 1.54 x 0.63 | one-off | 13,396 | 1 | same origin as the front |
| ORRA-1066_FishHall_Catch | companion | 1.75 x 0.74 x 0.17 | one-off | 7,004 | 1 | middle of the front edge of the counter slab; the slope of 8 degrees is in the mesh |
| ORRA-1066_FishHall_Lamp | companion | 0.34 x 0.34 x 0.32 | one-off | 910 | 1 | upper end, fixed under the girder |
| ORRA-1066_FishHall_Scale | companion | 0.76 x 0.25 x 1.06 | one-off | 4,412 | 1 | upper end, fixed under the girder |
| ORRA-1067_TeaConservatory_Wall | primary | 7 x 0.33 x 3.3 | 7 x 0 x 3 | 6,286 | 11 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1067_TeaConservatory_WinterGarden | companion | 6.34 x 1.54 x 3.27 | one-off | 24,226 | 11 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1067_TeaConservatory_Glass | companion | 6.15 x 1.37 x 2.39 | one-off | 672 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1067_TeaConservatory_DoorLeft | companion | 0.52 x 0.16 x 2.1 | one-off | 2,132 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1067_TeaConservatory_DoorRight | companion | 0.51 x 0.16 x 2.1 | one-off | 2,004 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-1067_TeaConservatory_Seat | companion | 1.3 x 1.06 x 0.88 | one-off | 4,428 | 3 | middle of the back edge of the bench on the floor |
| ORRA-1068_PotteryYard_Front | primary | 7 x 1.55 x 3.3 | 7 x 0 x 3 | 32,186 | 12 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1068_PotteryYard_Glass | companion | 0.96 x 0.01 x 0.98 | one-off | 96 | 0 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1068_PotteryYard_GateLeft | companion | 0.76 x 0.08 x 2.06 | one-off | 2,516 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1068_PotteryYard_GateRight | companion | 0.76 x 0.08 x 2.06 | one-off | 2,388 | 1 | hinge line at floor level, leaf runs along -X when closed |
| ORRA-1068_PotteryYard_Jars | companion | 2.04 x 0.47 x 0.97 | one-off | 3,516 | 5 | middle of the frame on the street (z = 0 = street) |
| ORRA-1069_RepairPavilion_Body | primary | 4.35 x 2.6 x 3.28 | one-off | 34,648 | 17 | middle of the plan, z = 0 on the street |
| ORRA-1069_RepairPavilion_Flap | companion | 1.73 x 0.07 x 1.09 | one-off | 2,624 | 1 | middle of the hinge line at the upper edge, outside at -Y |
| ORRA-1069_RepairPavilion_Stay | companion | 0.01 x 0.03 x 1.11 | one-off | 376 | 1 | lower eye |
| ORRA-1069_RepairPavilion_DoorLeaf | companion | 0.85 x 0.09 x 1.96 | one-off | 2,356 | 1 | hinge line at the floor of the pavilion, leaf runs along +X when closed, outside at -Y |
| ORRA-1070_JoineryYard_Front | primary | 7 x 1.65 x 3.31 | 7 x 0 x 3 | 16,154 | 14 | start of the bay (x = 0) on the outer wall face, floor level; street 0.15 m lower |
| ORRA-1070_JoineryYard_Flap | companion | 1.61 x 0.09 x 1.15 | one-off | 2,124 | 1 | middle of the hinge line at the upper edge, outside at -Y |
| ORRA-1070_JoineryYard_Prop | companion | 0.03 x 0.03 x 1.26 | one-off | 160 | 1 | foot, on the sill board |
| ORRA-1070_JoineryYard_GateLeaf | companion | 1 x 0.09 x 2.14 | one-off | 2,184 | 1 | hinge line at floor level, leaf runs along +X when closed |
| ORRA-1070_JoineryYard_Hoist | companion | 0.09 x 0.18 x 1.37 | one-off | 1,356 | 1 | hanging point under the hoist beam |
| ORRA-1071_SupplyHall_Counter | primary | 5.55 x 0.78 x 1.97 | one-off | 15,450 | 7 | middle of the length on the floor |
| ORRA-1071_SupplyHall_TopFlap | companion | 0.65 x 0.78 x 0.07 | one-off | 592 | 1 | hinge line on the end post, flap runs along -X |
| ORRA-1071_SupplyHall_Gate | companion | 0.7 x 0.1 x 0.74 | one-off | 1,268 | 1 | hinge line on the end post at floor level, leaf runs along -X when closed |
| ORRA-1071_SupplyHall_Scale | companion | 0.61 x 0.34 x 0.31 | one-off | 2,400 | 1 | middle of the base |
| ORRA-1071_SupplyHall_LockerWall | companion | 3.08 x 0.45 x 2.16 | one-off | 20,258 | 1 | middle of the back on the wall, floor level |
| ORRA-1071_SupplyHall_QueueRail | companion | 2.81 x 0.31 x 0.97 | one-off | 3,028 | 8 | foot of the first post |
| ORRA-1072_LashedBooth_Frame | primary | 5.4 x 2.72 x 3.41 | one-off | 28,154 | 8 | middle of the plan, z = 0 on the street |
| ORRA-1072_LashedBooth_Cloth | companion | 5.29 x 2.93 x 0.99 | one-off | 23,556 | 2 | same origin as the frame |
| ORRA-1072_LashedBooth_Counter | companion | 2.22 x 0.82 x 1.03 | one-off | 12,192 | 2 | middle of the counter, z = 0 on the street |
| ORRA-1072_LashedBooth_Goods | companion | 1.95 x 0.69 x 0.28 | one-off | 14,414 | 2 | on the counter top, middle |
| ORRA-1073_ShaftAwning_Rail | primary | 6.25 x 0.28 x 1.64 | one-off | 10,128 | 9 | middle of the width on the wall face, z = 0 at the roller axis (mount 2.70 m above the floor, 2.85 m above the street) |
| ORRA-1073_ShaftAwning_UpperArm | companion | 0.78 x 0.05 x 0.09 | one-off | 584 | 1 | pin at the shoulder, arm runs along +X, turns about Z |
| ORRA-1073_ShaftAwning_ForeArm | companion | 0.78 x 0.05 x 0.05 | one-off | 464 | 1 | pin at the elbow, arm runs along +X, turns about Z |
| ORRA-1073_ShaftAwning_FrontBar | companion | 5.94 x 0.1 x 0.21 | one-off | 6,934 | 1 | axis of the bar, middle |
| ORRA-1073_ShaftAwning_ClothOut | companion | 5.8 x 1.36 x 0.44 | one-off | 3,208 | 1 | same origin as the rail |
| ORRA-1073_ShaftAwning_ClothIn | companion | 5.8 x 0.21 x 0.15 | one-off | 1,164 | 1 | same origin as the rail |
| ORRA-1074_GabletAwning_Frame | primary | 6.23 x 1.78 x 3.27 | one-off | 13,431 | 10 | middle of the width on the wall face, z = 0 on the street |
| ORRA-1074_GabletAwning_Cloth | companion | 6.14 x 1.74 x 0.81 | one-off | 14,670 | 3 | same origin as the frame |
| ORRA-1075_GallowsSign_Post | primary | 0.47 x 1.77 x 4.12 | one-off | 2,100 | 3 | axis of the post, z = 0 on the street |
| ORRA-1075_GallowsSign_Boards | companion | 0.06 x 0.92 x 0.94 | one-off | 5,524 | 3 | hanging line under the arm, middle between the rings |
| ORRA-1076_PanelPier_Mid | primary | 0.6 x 0.32 x 3.3 | one-off | 3,600 | 4 | on the joint between two bays, wall face, floor level |
| ORRA-1076_PanelPier_Corner | companion | 0.62 x 0.62 x 3.3 | one-off | 5,140 | 7 | outer corner of the wall, floor level |
| ORRA-1077_TileFrieze_1m | primary | 1 x 0.05 x 0.52 | 1 x 0 x 0.52 | 3,252 | 1 | lower left corner on the wall face |
| ORRA-1077_TileFrieze_Corner | companion | 0.3 x 0.3 x 0.52 | one-off | 1,808 | 2 | outer corner of the wall, lower edge |
| ORRA-1077_TileFrieze_EndRight | companion | 0.07 x 0.05 x 0.52 | one-off | 300 | 1 | lower corner on the wall face, joins the end of a run |
| ORRA-1077_TileFrieze_EndLeft | companion | 0.07 x 0.05 x 0.52 | one-off | 300 | 1 | lower corner on the wall face, joins the start of a run |
| ORRA-1078_HoodPlaque_136 | primary | 0.77 x 0.16 x 0.47 | one-off | 3,996 | 2 | middle of the back, on the wall face |
| ORRA-1078_HoodPlaque_Blank | companion | 0.77 x 0.16 x 0.47 | one-off | 1,988 | 2 | middle of the back, on the wall face |
| ORRA-1079_StepVitrine_Cabinet | primary | 2.8 x 0.68 x 2.47 | one-off | 9,736 | 6 | middle of the back on the wall face, z = 0 at floor level (street -0.15) |
| ORRA-1079_StepVitrine_PaneLeft | companion | 1.27 x 0.02 x 1.16 | one-off | 492 | 1 | middle of the cabinet, lower edge, in its groove |
| ORRA-1079_StepVitrine_PaneRight | companion | 1.27 x 0.02 x 1.16 | one-off | 492 | 1 | middle of the cabinet, lower edge, in its groove |
| ORRA-1079_StepVitrine_Drawer | companion | 0.78 x 0.43 x 0.38 | one-off | 1,028 | 1 | middle of the lower edge on the front face |
| ORRA-1079_StepVitrine_Goods | companion | 2.38 x 0.38 x 0.8 | one-off | 9,448 | 1 | as the cabinet, z = 0 at the floor of the glazed part |
| ORRA-1080_TripleShift_Lamp | primary | 0.77 x 0.23 x 0.4 | one-off | 2,664 | 2 | middle of the back on the wall face (mount 2.1 to 2.5 m above the floor) |
| ORRA-1080_TripleShift_Flap | companion | 0.16 x 0.05 x 0.17 | one-off | 726 | 1 | hinge line above the lens |

### Notes per asset

* **ORRA-0561_SailLane_Front**: Lane front of a sailcloth merchant, 3.00 m: stone wall with a stable door, a small window with standing rolls, a rail with cloth samples under the sill and wall irons for a swinging davit. Door 0.91 m clear between the stop strips.
* **ORRA-0561_SailLane_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0561_SailLane_DoorLower**: Lower half of the stable door with a ledge for measuring cloth. Opens outwards by up to 85 degrees about Z.
* **ORRA-0561_SailLane_DoorUpper**: Upper half of the stable door. Opens outwards by up to 100 degrees about Z, alone or with the lower half.
* **ORRA-0561_SailLane_Davit**: Swinging davit with a bundle of canvas. Turns about Z; -90 degrees = straight out over the street. Lowest point of the load 2.24 m above the floor, 2.39 m above the street.
* **ORRA-0562_PantryLane_Front**: Lane front of a provisions store, 3.00 m: door in the middle, a slim window on either side over two slanted store bins with brass handles, slate pent roof on three brackets. The bins are fixed. Door 0.89 m clear between the stop strips.
* **ORRA-0562_PantryLane_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0562_PantryLane_DoorLeaf**: Glazed leaf over two low panels. Opens outwards by up to 85 degrees about Z, then it meets the sill beside it.
* **ORRA-0563_BreadHatch_Frame**: Compact serving window for an opening of 1.10 x 1.30 m, sill 0.95 m above the floor. Two glazed leaves, three bread shelves, a fold-down counter on two gate brackets and a cream cloth on a fixed iron frame. Needs 0.60 m of free wall above the opening. Lower edge of the cloth 2.42 m above the street.
* **ORRA-0563_BreadHatch_LeafLeft**: Left leaf with the cover strip, opens first. Opens outwards by up to 110 degrees about Z, above the counter flap.
* **ORRA-0563_BreadHatch_LeafRight**: Right leaf. Opens outwards by up to 110 degrees about Z, above the counter flap.
* **ORRA-0563_BreadHatch_Flap**: Counter board. Closed: upright in front of the lower panes. Open: turned by +90 degrees about X, lying on the two gate brackets.
* **ORRA-0563_BreadHatch_GateBracket**: Gate bracket under the counter flap, two pieces. 0 or 180 degrees = folded against the wall, -90 = straight out under the open flap.
* **ORRA-0564_HerbLane_Front**: Lane front of an apothecary, 3.00 m: one wide stone arch holds the door, the window with a carved herb panel and a fan light of clear, sea-green and amber panes. Two show bottles of coloured glass stand in the window. Door 0.85 m clear between the stop strips, hinged on the right.
* **ORRA-0564_HerbLane_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0564_HerbLane_DoorLeaf**: Leaf with two panes over one panel, hinged on the right. Opens outwards by up to 90 degrees about Z (positive direction).
* **ORRA-0565_TailorLane_Front**: Lane front of a tailor, 3.00 m: the shop window slants back from the left corner to a door set 0.98 m behind the wall face, so that the narrow lane gets a dry corner in front of the door. Tiled floor, panelled side wall with hooks, a tailor's figure with an unfinished coat. Door 0.87 m clear between the stop strips, hinged on the right.
* **ORRA-0565_TailorLane_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0565_TailorLane_DoorLeaf**: Leaf with one tall pane over one panel, hinged on the right. Opens outwards into the lobby by up to 84 degrees about Z (positive direction).
* **ORRA-0566_FishNiche_Front**: Lane front of a fish stall, 3.00 m, served through one opening: sloping stone slab with a drain and copper outlet pipe on a tiled base, tiled reveals, brass hook rail with dried fish, cold-water pipe with a red wheel, fixed yellow and white cloth. Lower edge of the cloth 2.42 m above the street. Fish and ice are the separate mesh FishNiche_Catch.
* **ORRA-0566_FishNiche_RisingBoard**: Rising board, two pieces. Open: both stand behind the slab at z = 0.285, one behind the other. Closed: the front one is raised by 0.70 m, the rear one by 1.355 m, they overlap by 1.5 cm.
* **ORRA-0566_FishNiche_Catch**: Crushed ice with seven fish of three kinds, sea weed and two blank tags for the slab of FishNiche_Front.
* **ORRA-0567_TeaLane_Front**: Lane front of a tea house, 3.00 m: door under a copper hood, beside it an arched nook with a bench for waiting guests, cushions, a small curtained window to the tea room and a shelf with bowls. Seat 0.48 m above the floor. Door 0.85 m clear between the stop strips.
* **ORRA-0567_TeaLane_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0567_TeaLane_DoorLeaf**: Varnished leaf with twelve small panes over boards. Opens outwards by up to 100 degrees about Z.
* **ORRA-0568_PotteryLane_Front**: Lane front of a pottery shop, 3.00 m, brick: twelve clay pipes walled in as pigeonholes for small ware, a stone step with three large jars on the street, a low strip window above, plank door under a flat brick arch. Door 0.85 m clear between the stop strips.
* **ORRA-0568_PotteryLane_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0568_PotteryLane_DoorLeaf**: Plank leaf with strap hinges. Opens outwards by up to 110 degrees about Z.
* **ORRA-0569_GrinderCabin_Body**: Lane version of the tool repair kiosk: a cupboard 1.50 m wide and 0.80 m deep that stands on the street against a wall. Inside a bench with a vice, two shelves and a treadle grindstone. The two doors carry tools and fold back to become side walls. Feet reach 0.15 m below the street.
* **ORRA-0569_GrinderCabin_DoorLeft**: Left door with tools on the inner side. Closed at 0 degrees; opens outwards to 90 degrees as a side wall and further to 160 degrees.
* **ORRA-0569_GrinderCabin_DoorRight**: Right door with tools on the inner side. Closed at 0 degrees; opens outwards to 90 degrees as a side wall and further to 160 degrees.
* **ORRA-0570_JoinerLane_Front**: Lane front of a joiner, 3.00 m, boarded: one wide herringbone door hangs on an outside rail behind a cover board with a carved leaf row, a strip window above gives light to the bench. The door runs along the wall and never blocks the lane. Clear width 0.97 m when open.
* **ORRA-0570_JoinerLane_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-0570_JoinerLane_SlidingLeaf**: Sliding leaf, 1.28 x 2.13 m. Closed at x = 0, open at x = +1.04 m.
* **ORRA-0571_CoopHutch_Counter**: Small supply counter for one clerk: panelled cabinet with a 1.93 m top, a hatch 0.48 m high and eighteen pigeonholes with blank label holders. The hatch closes with a slatted tambour that runs up behind the pigeonholes. Indoor piece.
* **ORRA-0571_CoopHutch_Tambour**: Tambour of the hatch. Closed at 0, open when raised by 0.465 m.
* **ORRA-0572_LeanBooth_Frame**: Lean-to booth for a lane, 2.36 x 1.36 m: two posts, a wall plate, a boarded counter with a low shelf. The seller stands between counter and wall (0.66 m). Feet reach 0.15 m below the street. Clear height under the cloth 2.27 m.
* **ORRA-0572_LeanBooth_Cloth**: Yellow and white cloth with a scalloped edge on three sides.
* **ORRA-0572_LeanBooth_Goods**: Three tilted crates with pears, onions and beets and blank price boards.
* **ORRA-0573_LatticeAwning_Box**: Copper-covered roller box with slotted side plates for an awning of 1.90 m on lattice arms. With the roller axis 2.70 m above the street the cloth edge hangs 2.19 m and the arms close to the wall 2.08 m above it.
* **ORRA-0573_LatticeAwning_ArmsIn**: Lattice arms folded, reach 0.33 m, with the short end of the cloth. Exchange for ArmsOut and ClothOut when the awning is open.
* **ORRA-0573_LatticeAwning_ArmsOut**: Lattice arms pushed out, reach 1.20 m. Use with LatticeAwning_ClothOut.
* **ORRA-0573_LatticeAwning_ClothOut**: Cloth of the open awning with a scalloped edge.
* **ORRA-0574_WedgeAwning_Striped**: Fixed striped awning over a single door or small window: hollow curve, closed cheeks, reach 0.80 m. The scalloped edge hangs 0.13 m below z = 0.
* **ORRA-0575_BladeSign_Upright**: Upright board, 0.43 x 1.00 m, held between two short forged arms: for lanes where a hanging board would be too wide. Both faces are blank. Copper strip on the shaped head. Mount the middle at 2.75 m or higher.
* **ORRA-0576_RoundPilaster_Mid**: Half-round stone pilaster, shaft 0.40 m, foot and head 0.57 m broad, 3.00 m high with a foot to 0.30 m below the floor. Covers the joint between two bays.
* **ORRA-0576_RoundPilaster_Corner**: Three-quarter round pilaster for the end of a row; wraps the corner and covers the end of a 0.30 m wall.
* **ORRA-0577_TileBand_1m**: Slim glazed band, 0.13 m high and 26 mm thick: raised lozenges and round bowls in turn between two rounded nosings. Repeats every 0.20 m, tiles in x.
* **ORRA-0577_TileBand_Corner**: Outer corner, 0.10 m on either wall, with a rounded edge tile.
* **ORRA-0577_TileBand_End**: End piece, 4.5 cm. Turn it by 180 degrees about Y for the left end.
* **ORRA-0578_NichePlaque_Seven**: Upright stone, 0.30 x 0.42 m, with an arched niche 4 cm deep, a small ledge and one figure in raised glaze: number 7. NichePlaque_Blank takes one loose number tile of ORRA-0487.
* **ORRA-0578_NichePlaque_Blank**: Same stone with an empty glazed edging, 10.3 x 15.3 cm inside, for one loose number tile of ORRA-0487 (9.4 x 15 cm).
* **ORRA-0579_LiftCase_Case**: Tall slim wall case, 0.60 x 1.50 m, 0.22 m deep, on two scrolled brackets under a small copper roof. The lower sash lifts behind the fixed upper light. Four shelf levels.
* **ORRA-0579_LiftCase_Sash**: Lower sash. Slides up by up to 0.66 m behind the fixed light.
* **ORRA-0579_LiftCase_Goods**: Pottery and folded cloth for the four levels of the case.
* **ORRA-0580_TurnShade_Lamp**: Small wall lamp that shows whether a shop works at night. The burning glass is its own slot (M_BM_LampGlow, emissive). Place a point light at the connection 'light' and switch it with the shade.
* **ORRA-0580_TurnShade_Shade**: Turning half shade with a small lever. 0 degrees = lamp open to the street (night shift works), 180 degrees about Z = lamp covered.
* **ORRA-1061_SailMarket_Front**: Market front of a sailcloth merchant, 7.00 m: double door under a stone arch and a glazed loggia of 3.48 m under a riveted girder with one cast column. Rolls of cloth, a small sail and a coil of rope on show. Four wall eyes carry the sun sails. Door 1.41 m clear.
* **ORRA-1061_SailMarket_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1061_SailMarket_DoorLeft**: Left leaf with the cover strip, opens first. Opens outwards by up to 85 degrees about Z.
* **ORRA-1061_SailMarket_DoorRight**: Right leaf. Opens outwards by up to 85 degrees about Z.
* **ORRA-1061_SailMarket_Mast**: Timber mast in an iron shoe on a stone block for the two sun sails. Stands 2.60 m in front of the wall. The block reaches 0.30 m below the floor.
* **ORRA-1061_SailMarket_SunSails**: Two three-cornered sun sails, one plain and one yellow and white, between four wall eyes and the mast. Lowest point 2.63 m above the floor.
* **ORRA-1062_MarketStore_Front**: Market front of a provisions store, 7.00 m: one entrance at either end, a window of 3.04 m with three shelves between them. Doors 0.82 m clear between the stop strips. The canopy, the stepped stand and the produce are separate meshes.
* **ORRA-1062_MarketStore_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1062_MarketStore_DoorLeaf**: Glazed leaf over a cross-braced lower half, used in both entrances. Opens outwards by up to 85 degrees about Z.
* **ORRA-1062_MarketStore_Canopy**: Copper canopy, 6.42 x 1.95 m, on a riveted girder and four cast-iron columns on stone blocks. Clear height 2.38 m above the floor, 2.53 m above the street. Gutter with one downpipe on the right column.
* **ORRA-1062_MarketStore_Stand**: Stepped display stand, 2.84 m wide, three steps. Feet reach 0.15 m below the street.
* **ORRA-1062_MarketStore_Produce**: Fruit, roots, squash and jars for the stepped stand, with blank price boards.
* **ORRA-1063_BakeryFront_Front**: Market front of a bakery, 7.00 m of blue-green joinery in a brick wall: window with bread shelves, open serving counter 2.60 m wide, door, narrow jar window, blank fascia. Door 0.87 m clear between the stop strips. Awning, bread, oven wall and night boards are separate meshes.
* **ORRA-1063_BakeryFront_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1063_BakeryFront_DoorLeaf**: Glazed leaf with nine panes over two panels. Opens outwards by up to 100 degrees about Z.
* **ORRA-1063_BakeryFront_Awning**: Cream awning over the serving counter on two drop arms, 2.80 m wide, reach 1.16 m, shown open. Lower edge of the cloth 2.05 m above the floor, 2.20 m above the street.
* **ORRA-1063_BakeryFront_Bread**: Bread on two boards, rolls in a bowl and a crock for the serving counter.
* **ORRA-1063_BakeryFront_OvenWall**: Back wall of the bakery, 3.20 x 2.46 m: brick oven with a stone hearth, embers and flames in their own slot (M_BM_LampGlow, emissive), bread shelves on iron brackets and a peel. Stands 1.60 m behind the wall face, seen through the serving opening. Place a warm point light at 'fire_light'.
* **ORRA-1063_BakeryFront_NightBoard**: Loose night board, four pieces close the serving opening: they stand side by side behind the groove strips at y = 0.245, 0.65 m apart. Lift out by hand.
* **ORRA-1064_Dispensary_Front**: Market front of an apothecary, 7.00 m: a stone portal with consoles and hood in the middle, on either side a canted bay window with a copper hip roof, four show bottles of coloured glass and rows of jars. The bays stand 0.48 m in front of the wall on stone foundations. Door 0.86 m clear between the stop strips.
* **ORRA-1064_Dispensary_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1064_Dispensary_DoorLeaf**: Glazed leaf over two panels. Opens outwards by up to 85 degrees about Z.
* **ORRA-1065_Drapery_Front**: Market front of a draper, 7.00 m: a tiled lobby 1.46 m deep between two show windows with glazed returns, a free-standing glass case in the middle and two doors behind it. Passage on either side of the case 0.98 m between the sills. Doors 0.87 m clear between the stop strips.
* **ORRA-1065_Drapery_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1065_Drapery_DoorLeft**: Left door, tall glass over a low panel, hinged on the outer side. Opens outwards into the lobby by up to 85 degrees about Z; it clears the glass case.
* **ORRA-1065_Drapery_DoorRight**: Right door, tall glass over a low panel, hinged on the outer side. Opens outwards into the lobby by up to 85 degrees about Z; it clears the glass case.
* **ORRA-1066_FishHall_Front**: Market front of a fish stall, 7.00 m, open: a riveted girder on two cast columns with tiled piers, two sloping ice counters with drains and copper outlet pipes, a passage 1.65 m wide between the piers, hook rails with dried fish. Awning, ice with fish, lamps and scale are separate meshes.
* **ORRA-1066_FishHall_Awning**: Yellow and white cloth over the whole front on six iron brackets, 6.31 m wide, reach 1.50 m. Lower edge 2.27 m above the floor, 2.42 m above the street.
* **ORRA-1066_FishHall_Catch**: Ice with seven larger fish, sea weed and three blank tags, for either counter of FishHall_Front.
* **ORRA-1066_FishHall_Lamp**: Enamelled hanging lamp with a ribbed glass bell. The bulb is its own slot (M_BM_LampGlow, emissive); place a point light at 'light'.
* **ORRA-1066_FishHall_Scale**: Brass beam scale with two pans on a chain, one weight and a small fish. Lowest point 1.37 m above the floor over the counter.
* **ORRA-1067_TeaConservatory_Wall**: House wall behind the winter garden, 7.00 m: a wide opening on four timber posts with curved braces, low panelled screens left and right, a passage of 1.48 m in the middle.
* **ORRA-1067_TeaConservatory_WinterGarden**: Winter garden of green iron and glass on a stone base, 6.28 x 1.34 m, tiled floor at shop level, one step above the street. Clear height 2.12 m in the doorway, 2.2 to 2.8 m inside. The foundation reaches 0.30 m below the floor.
* **ORRA-1067_TeaConservatory_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1067_TeaConservatory_DoorLeft**: Left leaf of the winter garden, slender iron frame with three panes. Opens outwards by up to 100 degrees about Z. Door 0.98 m clear between the stop strips.
* **ORRA-1067_TeaConservatory_DoorRight**: Right leaf of the winter garden, slender iron frame with three panes. Opens outwards by up to 100 degrees about Z. Door 0.98 m clear between the stop strips.
* **ORRA-1067_TeaConservatory_Seat**: Bench for two with a cushion and a small round table with a tea pot and two bowls. For the winter garden; stands with its back to the glass.
* **ORRA-1068_PotteryYard_Front**: Market front of a pottery, 7.00 m, brick: an open shelf niche 2.16 m wide with twenty-seven vessels, a slatted gate to the yard, a workshop window, all under one clay-tiled pent roof on four braced brackets. Gate 1.48 m clear. Clear height under the eaves 2.34 m above the floor.
* **ORRA-1068_PotteryYard_Glass**: Panes of the front, same origin. Clear glass, Nanite off; for closed shops give it the opaque dark glass instead (UNREAL_IMPORT.md, 4c).
* **ORRA-1068_PotteryYard_GateLeft**: Left gate leaf with the cover strip, opens first. Boards below, open slats above. Opens outwards by up to 100 degrees about Z.
* **ORRA-1068_PotteryYard_GateRight**: Right gate leaf. Boards below, open slats above. Opens outwards by up to 100 degrees about Z.
* **ORRA-1068_PotteryYard_Jars**: Four large storage jars on a low timber frame, 2.04 x 0.48 m. The bearers reach 0.15 m below the street.
* **ORRA-1069_RepairPavilion_Body**: Free-standing repair pavilion, 3.60 x 1.85 m: green iron frame on a stone plinth, timber counters on three sides, copper hip roof 4.32 x 2.57 m, a tool wall with bench, vice and lamp inside, a door at the back. Four equal flaps close the counters. The plinth reaches 0.15 m below the street. Lamp bulb = own emissive slot (M_BM_LampGlow).
* **ORRA-1069_RepairPavilion_Flap**: Flap for all four openings of the pavilion, 1.67 x 1.08 m. Closed at 0, open at -78 degrees about X (lower edge outwards and up); two stays hold it.
* **ORRA-1069_RepairPavilion_Stay**: Iron stay with a hook. Stands upright on the post when not in use (0 degrees), leans out by 32.5 degrees about X under an open flap.
* **ORRA-1069_RepairPavilion_DoorLeaf**: Louvred door for the back of the pavilion (turn it by 180 degrees). Opens outwards by up to 170 degrees about Z. Clear width 0.82 m.
* **ORRA-1070_JoineryYard_Front**: Market front of a joinery, 7.00 m, timber frame with plaster: an open rack with planks on end, a gate under a small shingled gable with a hoist beam, on either side a wide window opening closed by a top-hung board flap. Gate 0.97 m clear, 2.16 m high; hood 2.37 m above the floor.
* **ORRA-1070_JoineryYard_Flap**: Board flap for both window openings, 1.61 x 1.13 m. Closed at 0, open at -68 degrees about X, held by two props.
* **ORRA-1070_JoineryYard_Prop**: Loose prop with an iron pin for the rings of the board flap. Leans out by 53.0 degrees about X from the sill.
* **ORRA-1070_JoineryYard_GateLeaf**: Ledged board leaf on three strap hinges. Opens outwards by up to 80 degrees about Z.
* **ORRA-1070_JoineryYard_Hoist**: Rope block with a hook for the hoist beam. The hook hangs 1.69 m above the street, the rope end 1.38 m; hang it higher where people walk.
* **ORRA-1071_SupplyHall_Counter**: Supply counter of a co-operative, 5.50 m long: three cabinets, the outer ones 0.98 m high, the middle one 0.74 m high for seated people and children, a brass grille with two trays, a glazed case, and a passage of 0.70 m that a top flap and a low gate close. Indoor piece.
* **ORRA-1071_SupplyHall_TopFlap**: Top flap over the passage, 0.65 m. Closed at 0, open at 90 degrees about Y.
* **ORRA-1071_SupplyHall_Gate**: Low gate under the top flap. Swings outwards by up to 85 degrees about Z.
* **ORRA-1071_SupplyHall_Scale**: Counter scale of iron and brass with seven weights.
* **ORRA-1071_SupplyHall_LockerWall**: Locker wall, 3.00 x 2.16 m: thirty compartments, twenty-three with closed doors and blank label holders, seven open with goods. The doors are fixed.
* **ORRA-1071_SupplyHall_QueueRail**: Queue rail: three iron posts and two padded ropes, 2.50 m.
* **ORRA-1072_LashedBooth_Frame**: Frame of a market booth, 4.80 x 2.24 m between the posts: six round posts, crossed gable poles and a ridge pole, all joints tied with rope. The posts reach 0.15 m below the street. Ridge 3.17 m, eaves 2.42 m.
* **ORRA-1072_LashedBooth_Cloth**: Pitched cloth, striped in front, plain at the back, with scalloped edges on all sides. Clear height 2.26 m at the eaves.
* **ORRA-1072_LashedBooth_Counter**: Trestle counter of tied poles, 2.22 x 0.80 m, with a skirt of rust-red cloth and a shelf. Feet reach 0.15 m below the street.
* **ORRA-1072_LashedBooth_Goods**: Three rope baskets with apples, plums and small squash, a crate of pears, three jars and blank price boards.
* **ORRA-1073_ShaftAwning_Rail**: Wall rail of a wide awning, 6.00 m: cloth roller and line shaft in five bearings under a copper hood, a hand gear at the right end with a crank 1.28 m above the floor. Four shoulders carry the elbow arms.
* **ORRA-1073_ShaftAwning_UpperArm**: Upper arm with a fork at the elbow. Used four times; the plane of the arms is tilted by 14 degrees. Angles for open and closed: README.
* **ORRA-1073_ShaftAwning_ForeArm**: Fore arm. Used four times; the plane of the arms is tilted by 14 degrees. Angles for open and closed: README.
* **ORRA-1073_ShaftAwning_FrontBar**: Front bar with four wrist forks and the scalloped edge.
* **ORRA-1073_ShaftAwning_ClothOut**: Cloth of the open awning, blue and cream.
* **ORRA-1073_ShaftAwning_ClothIn**: Cloth of the closed (short end between roller and bar) awning, blue and cream.
* **ORRA-1074_GabletAwning_Frame**: Iron frame of an awning with three gablets, 5.90 x 1.62 m: four cast columns on stone blocks that reach 0.15 m below the street, a front beam, ridge and valley rods to a wall plate 2.50 m above the street.
* **ORRA-1074_GabletAwning_Cloth**: Blue and cream cloth over three gablets with a scalloped edge on three sides. Lowest point 2.23 m above the street.
* **ORRA-1075_GallowsSign_Post**: Free-standing gallows of timber on a stone block, 3.96 m high, arm 1.46 m with two tie rods. For a passage with several shops. The block reaches 0.15 m below the street.
* **ORRA-1075_GallowsSign_Boards**: Three boards one below the other, 0.92 x 0.24 m each, blank on both faces. The set swings about Y as one piece, by up to 6 degrees. Lowest edge 2.39 m above the street.
* **ORRA-1076_PanelPier_Mid**: Broad ashlar pier with sunk panels, an arched niche with a ledge and a guard stone at the foot. Shaft 0.54 m, foot and head 0.60 m, 0.19 m deep, guard stone to 0.32 m in front of the wall, 3.00 m high with a foot to 0.30 m below the floor.
* **ORRA-1076_PanelPier_Corner**: Corner pier for the left end of a row: long and short stones round the corner, panels on both faces, a high guard stone in the angle. Covers 0.30 m of the front and the end of a 0.30 m wall. Turn it by 90 degrees about Z for the right end.
* **ORRA-1077_TileFrieze_1m**: Glazed frieze, 0.52 m high, up to 46 mm deep: two rows of relief tiles of 0.25 x 0.21 m, leaf sprigs and round bowls in turn, between moulded strips. Repeats every 0.50 m, tiles in x.
* **ORRA-1077_TileFrieze_Corner**: Outer corner, 0.25 m on either wall, with a rounded red edge bar and mitred strips.
* **ORRA-1077_TileFrieze_EndRight**: End piece for the right end, 7 cm.
* **ORRA-1077_TileFrieze_EndLeft**: End piece for the left end, 7 cm.
* **ORRA-1078_HoodPlaque_136**: Wide stone plaque, 0.66 x 0.34 m, under a hood on two small consoles, with three glazed tiles: number 136, figures in relief. HoodPlaque_Blank takes three loose number tiles of ORRA-0487.
* **ORRA-1078_HoodPlaque_Blank**: Same stone with three empty glazed edgings, 10.3 x 15.3 cm inside, for loose number tiles of ORRA-0487 (9.4 x 15 cm).
* **ORRA-1079_StepVitrine_Cabinet**: Wide show cabinet that stands on the street in front of a wall, 2.60 x 0.50 m, 2.09 m high above the floor: stepped shelves behind two sliding panes, glazed ends, three drawers below, copper roof. The stone foot reaches 0.30 m below the floor.
* **ORRA-1079_StepVitrine_PaneLeft**: Left pane, rear groove. Slides by +1.20 m.
* **ORRA-1079_StepVitrine_PaneRight**: Right pane, front groove. Slides by -1.20 m.
* **ORRA-1079_StepVitrine_Drawer**: Drawer, used three times. Slides out by up to 0.34 m along -Y.
* **ORRA-1079_StepVitrine_Goods**: Pottery, bowls, small rolls of cloth and trays with brass handles for the stepped shelves.
* **ORRA-1080_TripleShift_Lamp**: Lamp box with three lenses in a row for a market front, 0.71 m wide, under a copper roof. Each lens can be shown or covered, so a hall can tell how many of its counters work at night. The lenses are their own slot (M_BM_LampGlow, emissive). Place one point light at 'light'.
* **ORRA-1080_TripleShift_Flap**: Round flap, used three times. Closed at 0 (lens covered), open at -100 degrees about X (lens free). Each flap moves by itself.

## Materials

Tint = factor on the base colour in linear RGB (UNREAL_IMPORT.md, 4d).

| Slot | Tile (m) | Map size | Tint |
|---|---|---|---|
| M_BM_BrassAged | 0.5 | 512 px |  |
| M_BM_BreadCrust | 0.25 | 512 px |  |
| M_BM_BrickCoursed | 2.0 | 2048 px |  |
| M_BM_BrickFace | 1.0 | 1024 px |  |
| M_BM_CastIron | 1.0 | 1024 px |  |
| M_BM_ClayRoofTile | 1.0 | 1024 px |  |
| M_BM_ClothStriped | 1.0 | 1024 px |  |
| M_BM_ClothStripedYellow | 1.0 | 1024 px |  |
| M_BM_CopperPatina | 1.0 | 1024 px |  |
| M_BM_CopperPatina_Downpipe | 1.0 | 1024 px | 0.44 x 0.31 x 0.235, everywhere |
| M_BM_CrushedIce | 0.5 | 1024 px |  |
| M_BM_FishSkins | 1.0 | 1024 px |  |
| M_BM_FoodSkins | 1.0 | 1024 px |  |
| M_BM_GlassAmber | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_GlassSeaGreen | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_GlazedCeramic | 0.5 | 1024 px |  |
| M_BM_GlazedCream | 0.5 | 1024 px |  |
| M_BM_IronPaintGreen | 1.0 | 1024 px |  |
| M_BM_JointGrit | 1.0 | 1024 px |  |
| M_BM_LampGlow | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_LeadSheet | 1.0 | 1024 px |  |
| M_BM_LimePlaster | 4.0 | 2048 px |  |
| M_BM_LimePlaster_Ochre | 4.0 | 2048 px | 0.9 x 0.72 x 0.5, everywhere |
| M_BM_LimePlaster_SeaGrey | 4.0 | 2048 px | 0.68 x 0.77 x 0.79, everywhere |
| M_BM_LimestoneWeathered | 2.0 | 2048 px |  |
| M_BM_LinenClay | 1.0 | 1024 px |  |
| M_BM_Moss | 1.0 | 1024 px |  |
| M_BM_PaintedTimber_BlueGreen | 1.0 | 1024 px | 0.07 x 0.145 x 0.15, painted area only (ORM blue) |
| M_BM_PaintedTimber_Cream | 1.0 | 1024 px | 0.8 x 0.72 x 0.55, painted area only (ORM blue) |
| M_BM_PaintedTimber_DarkPlum | 1.0 | 1024 px | 0.15 x 0.078 x 0.098, painted area only (ORM blue) |
| M_BM_PaintedTimber_DeepGreen | 1.0 | 1024 px | 0.095 x 0.15 x 0.118, painted area only (ORM blue) |
| M_BM_PaintedTimber_HarborBlue | 1.0 | 1024 px | 0.115 x 0.2 x 0.27, painted area only (ORM blue) |
| M_BM_PaintedTimber_Mustard | 1.0 | 1024 px | 0.42 x 0.285 x 0.105, painted area only (ORM blue) |
| M_BM_PaintedTimber_OxideRed | 1.0 | 1024 px | 0.255 x 0.082 x 0.058, painted area only (ORM blue) |
| M_BM_PaintedTimber_SageGreen | 1.0 | 1024 px | 0.2 x 0.27 x 0.17, painted area only (ORM blue) |
| M_BM_PaneGlass | 1.0 | no textures, see UNREAL_IMPORT.md / notes |  |
| M_BM_RoofSlate | 1.0 | 1024 px |  |
| M_BM_RopeFibre | 0.125 | 512 px |  |
| M_BM_RubbleMasonry | 4.0 | 2048 px |  |
| M_BM_SailCanvas | 1.0 | 1024 px |  |
| M_BM_Terracotta | 0.5 | 1024 px |  |
| M_BM_TimberEndGrain | 0.5 | 1024 px |  |
| M_BM_TimberWeathered | 2.0 | 2048 px |  |

## What was checked

Every FBX was re-imported into an empty Blender 5.2.6 LTS scene by Tool M: 86 passed clean, 57 passed with warnings, 0 failed, 0 not run. Details: `validation/validation_report.md`.

Warnings:

* ORRA-0561_SailLane_Glass: pivot: origin is 1.854 m outside the bounds
* ORRA-0561_SailLane_DoorLower: pivot: origin is 0.010 m outside the bounds
* ORRA-0561_SailLane_DoorUpper: pivot: origin is 1.054 m outside the bounds
* ORRA-0561_SailLane_Davit: texel_density: M_BM_RopeFibre: 2.79x the density its 0.125 m tile implies
* ORRA-0562_PantryLane_Glass: pivot: origin is 1.030 m outside the bounds
* ORRA-0563_BreadHatch_LeafLeft: pivot: origin is 0.030 m outside the bounds
* ORRA-0563_BreadHatch_LeafRight: pivot: origin is 0.030 m outside the bounds
* ORRA-0564_HerbLane_Glass: pivot: origin is 0.945 m outside the bounds
* ORRA-0565_TailorLane_Glass: pivot: origin is 0.612 m outside the bounds
* ORRA-0566_FishNiche_Front: texel_density: M_BM_FishSkins: 3.86x the density its 1.0 m tile implies; M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies
* ORRA-0566_FishNiche_Catch: pivot: origin is 0.037 m outside the bounds
* ORRA-0566_FishNiche_Catch: texel_density: M_BM_FishSkins: 2.88x the density its 1.0 m tile implies
* ORRA-0567_TeaLane_Glass: pivot: origin is 1.840 m outside the bounds
* ORRA-0568_PotteryLane_Glass: pivot: origin is 1.783 m outside the bounds
* ORRA-0568_PotteryLane_DoorLeaf: pivot: origin is 0.011 m outside the bounds
* ORRA-0569_GrinderCabin_DoorLeft: pivot: origin is 0.155 m outside the bounds
* ORRA-0569_GrinderCabin_DoorLeft: texel_density: M_BM_RopeFibre: 4.26x the density its 0.125 m tile implies
* ORRA-0569_GrinderCabin_DoorRight: pivot: origin is 0.155 m outside the bounds
* ORRA-0569_GrinderCabin_DoorRight: texel_density: M_BM_RopeFibre: 2.72x the density its 0.125 m tile implies
* ORRA-0570_JoinerLane_Glass: pivot: origin is 2.459 m outside the bounds
* ORRA-0570_JoinerLane_SlidingLeaf: pivot: origin is 0.044 m outside the bounds
* ORRA-0572_LeanBooth_Frame: texel_density: M_BM_RopeFibre: 2.55x the density its 0.125 m tile implies
* ORRA-0572_LeanBooth_Cloth: pivot: origin is 2.275 m outside the bounds
* ORRA-0572_LeanBooth_Cloth: texel_density: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies
* ORRA-0572_LeanBooth_Goods: pivot: origin is 0.028 m outside the bounds
* ORRA-0573_LatticeAwning_ArmsIn: pivot: origin is 0.014 m outside the bounds
* ORRA-0573_LatticeAwning_ArmsIn: texel_density: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies
* ORRA-0573_LatticeAwning_ArmsOut: pivot: origin is 0.061 m outside the bounds
* ORRA-0573_LatticeAwning_ClothOut: pivot: origin is 0.104 m outside the bounds
* ORRA-0573_LatticeAwning_ClothOut: texel_density: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies
* ORRA-0574_WedgeAwning_Striped: texel_density: M_BM_RopeFibre: 3.46x the density its 0.125 m tile implies
* ORRA-0579_LiftCase_Goods: pivot: origin is 0.030 m outside the bounds
* ORRA-1061_SailMarket_Glass: pivot: origin is 0.853 m outside the bounds
* ORRA-1061_SailMarket_Mast: texel_density: M_BM_RopeFibre: 3.08x the density its 0.125 m tile implies
* ORRA-1061_SailMarket_SunSails: pivot: origin is 2.626 m outside the bounds
* ORRA-1061_SailMarket_SunSails: texel_density: M_BM_RopeFibre: 2.73x the density its 0.125 m tile implies
* ORRA-1062_MarketStore_Glass: pivot: origin is 1.034 m outside the bounds
* ORRA-1062_MarketStore_Canopy: pivot: origin is 0.257 m outside the bounds
* ORRA-1062_MarketStore_Stand: pivot: origin is 0.012 m outside the bounds
* ORRA-1062_MarketStore_Produce: pivot: origin is 0.115 m outside the bounds
* ORRA-1063_BakeryFront_Glass: pivot: origin is 0.909 m outside the bounds
* ORRA-1064_Dispensary_Glass: pivot: origin is 0.620 m outside the bounds
* ORRA-1065_Drapery_Glass: pivot: origin is 0.562 m outside the bounds
* ORRA-1066_FishHall_Front: texel_density: M_BM_FishSkins: 3.87x the density its 1.0 m tile implies
* ORRA-1066_FishHall_Awning: pivot: origin is 2.268 m outside the bounds
* ORRA-1066_FishHall_Awning: texel_density: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies
* ORRA-1066_FishHall_Catch: pivot: origin is 0.048 m outside the bounds
* ORRA-1066_FishHall_Catch: texel_density: M_BM_FishSkins: 2.21x the density its 1.0 m tile implies
* ORRA-1066_FishHall_Scale: texel_density: M_BM_FishSkins: 6.7x the density its 1.0 m tile implies
* ORRA-1067_TeaConservatory_WinterGarden: pivot: origin is 0.331 m outside the bounds
* ORRA-1067_TeaConservatory_Glass: pivot: origin is 0.480 m outside the bounds
* ORRA-1067_TeaConservatory_Seat: pivot: origin is 0.011 m outside the bounds
* ORRA-1068_PotteryYard_Glass: pivot: origin is 5.319 m outside the bounds
* ORRA-1068_PotteryYard_GateLeft: pivot: origin is 0.030 m outside the bounds
* ORRA-1068_PotteryYard_GateRight: pivot: origin is 0.030 m outside the bounds
* ORRA-1070_JoineryYard_GateLeaf: pivot: origin is 0.011 m outside the bounds
* ORRA-1070_JoineryYard_Hoist: texel_density: M_BM_RopeFibre: 2.39x the density its 0.125 m tile implies
* ORRA-1071_SupplyHall_Gate: pivot: origin is 0.100 m outside the bounds
* ORRA-1072_LashedBooth_Frame: texel_density: M_BM_RopeFibre: 2.94x the density its 0.125 m tile implies
* ORRA-1072_LashedBooth_Cloth: pivot: origin is 2.264 m outside the bounds
* ORRA-1072_LashedBooth_Cloth: texel_density: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies
* ORRA-1072_LashedBooth_Counter: texel_density: M_BM_RopeFibre: 2.94x the density its 0.125 m tile implies
* ORRA-1073_ShaftAwning_FrontBar: texel_density: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies
* ORRA-1073_ShaftAwning_ClothOut: pivot: origin is 0.099 m outside the bounds
* ORRA-1073_ShaftAwning_ClothIn: pivot: origin is 0.098 m outside the bounds
* ORRA-1074_GabletAwning_Cloth: pivot: origin is 2.232 m outside the bounds
* ORRA-1074_GabletAwning_Cloth: texel_density: M_BM_RopeFibre: 3.45x the density its 0.125 m tile implies
* ORRA-1079_StepVitrine_Goods: pivot: origin is 0.060 m outside the bounds

## Not verified

* Unreal results reported by the project team so far: the 1 m reference cube measures 100 x 100 x 100 cm, and a first walking test on the roads (Batch_001) passed. Everything else about this batch in Unreal is untested: Nanite build, collision details, materials, lighting and frame cost.
* Previews are Blender Cycles renders, not in-engine captures. Grey figure = 1.75 m, grey cube = 1 m.

## Tests of the finished FBX files

`python fit_test.py` loads the finished files, sets every front together with its parts and with the pilasters 0076, 0576 and 1076, and moves the parts; it needs `bpy`, `Batch_018` and `tools/` beside this folder.
Report: `validation/fit_report.json`. `python Batch_029/loose_parts.py` (run from the folder above) lists parts that touch nothing.

* **Moving parts:** 47 movements, no contact outside the hinges over the ranges in the table.
* **Stays, props, awning arms:** all touch what they hold; the feet of the pavilion stays end 1.6 mm in front of the post. The arms of 1073 do not cut the cloth, open or closed.
* **Pilasters:** 0076, 0576 and 1076 on both ends of all 17 fronts (51 cases): no projecting part is cut.
* **Way in:** a body of 0.68 x 1.92 m gets from the street at z = -0.15 m through the open doors to a floor behind 16 of 17 fronts, against the collision hulls and against the visible faces. 0566 has no door.
  The tool `walk_check.py` adds the pieces with an own floor: 0565, 1065, the winter garden of 1067 and 1069 (`walk_floors.json`).
* **Light:** straight rays through every closed front, 12 mm apart. What is left are the gaps of about 12 mm under the doors and single points at the corners of mouldings. Open on purpose: 0566, 1066 and the
  slatted gate of 1068.
* **Faces turned the wrong way:** none, by the orientation test.
* **Goods in crates:** measured in 1062, 0572 and 1072: nothing reaches through the floor boards or the sides.
* **Loose parts:** what the script still names are goods on shelves and trestles, panes of glass, wall brackets of pieces without a wall (0563), the end post of the counter 1071, and joints of up to 9 mm.
  1066_Front is left out of this test, it has too many separate tiles.
* **Validator warnings:** 86 meshes pass, 57 have warnings, none fails. 46 meshes have their pivot outside their own bounds, because glass and doors share the origin of the front or hang beside their hinge line. 22 meshes have uneven
  texture density: thin ropes and the fish. Neither is a fault.

## Known weak points

* Nothing here has been seen in Unreal.
* There are no rooms behind the fronts. Put a floor at z = 0 and walls behind them before the player can enter. With see-through glass and no room you look into nothing.
* The market fronts are single meshes of up to 54,000 triangles (1065). Fronts stay under 60,000. Seven companions are above 15,000: canopy and produce of 1062, winter garden of 1067, counter and lockers of
  1071, frame and cloth of 1072.
* Goods are part of a mesh and always the same: produce of 1062, bread of 1063, jars in 1064, clothes in 1065, fish in 0566 and 1066. Leave out or mix the companion meshes on long streets. The goods in the show
  windows of 1064 and 1065 belong to the front and cannot be removed.
* 1065: beside the glass case the lobby is 0.98 m wide, and an open door takes part of it. A character capsule wider than 0.70 m will catch there.
* 0561: do not turn the davit against the wall (0 or -180 degrees): the canvas bundle would touch it.
* 0573 and 1073 have two states and no rolling movement. The eight arms of 1073 are posed one by one; for a moving awning they need a rig.
* The cloth of awnings and sails is stiff. There is no wind.
* The flames of 1063_OvenWall are fixed small shapes. Cover them with a fire effect, or leave out the light if the oven is meant to be cold.
* 1062 and 1074: the columns stand 1.6 to 1.7 m in front of the wall on the street. Check carts and gutters.
* 1071 is an indoor piece without feet below z = 0.
* 1070: the hook of the hoist hangs 1.69 m above the street and the end of its rope 1.38 m, both in front of the gate. Hang the block higher, or leave it out, where people walk.
* The room lamp in the picture `_assembly_bakery.png` is not part of the batch.

## Further corrections

The pieces named here were built again; import them again if you already have them.

* `0579_LiftCase_Case`: the case now rests on its two brackets, and the joints between sides and front frame are closed. Origin, size, connection points, collision and material names are unchanged.
